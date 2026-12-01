#!/usr/bin/env python3
"""Rebuild raw/MANIFEST.csv: one row per raw file.

Columns: path, kind, date, title, words, sha256, status, source_page, app,
version. status is `ingested` when a page in wiki/sources/ names the file
in its `raw:` front matter, otherwise `queued`, with two exceptions:

  superseded  an app summary in raw/apps/ for which a newer version of the
              same app is also in raw/apps/ (same `file:` in the front
              matter, later `date:` or higher `version:`). Not ingested.
              Summaries that share a `file:` line but differ in `name:` are
              different apps: they are grouped by name and a note is printed.
              Two summaries with the same date and version: the ingested
              one stands and the other is superseded (a SAME VERSION note).
  duplicate   a file whose content is byte-identical to another file. The
              ingested copy is the one kept, else the shortest name.

Run after adding raw files and
after every ingest. `--check` compares hashes with the existing manifest
and reports raw files that changed (raw files are never edited).
"""
import csv, os, re, sys
from common import RAW, WIKI, ROOT, read, front_matter, sha256, walk, rel

MAN = os.path.join(RAW, 'MANIFEST.csv')


def describe(path):
    kind = rel(path).split('/')[1]
    title, date, words = os.path.basename(path), '', ''
    if path.lower().endswith(('.md', '.txt', '.csv', '.json')):
        text = read(path)
        words = len(re.findall(r'\w+', text))
        fm, body = front_matter(text.lstrip())
        title = fm.get('title') or fm.get('name') or ''
        if not title:
            m = re.search(r'^#\s+(.+)$', body, re.M)
            title = m.group(1).strip() if m else next((l.strip() for l in body.split('\n') if l.strip()), os.path.basename(path))[:120]
        date = (fm.get('published') or fm.get('date') or fm.get('created') or '')[:10]
        if not date:
            m = re.search(r'(\d{4}-\d\d-\d\d)', os.path.basename(path))
            date = m.group(1) if m else ''
    return kind, date, title, words


# file: lines that Bob has ruled are one app (raw files are never edited, so the ruling lives here).
# Each entry names the note that records the ruling.
SAME_APP = {
    'epanet-swmm-experts': 'epanet-for-swmm5-experts',   # raw/notes/epanet-for-swmm5-experts-one-app-2026-11-18.md (S376)
}


def app_key(path):
    """(app, name, version, sort key) for a summary under raw/apps/, from its front matter."""
    fm, _ = front_matter(read(path).lstrip())
    app = (fm.get('file') or '').split('#')[0].strip().lower()
    app = re.split(r'\s+\(', app)[0]                 # drop a trailing "(single-page web app)"
    if app in ('', 'index.html', 'index.htm'):       # every Lovable and Replit app is index.html
        app = (fm.get('name') or os.path.basename(path)).strip().lower()
    app = re.sub(r'\.html?$', '', app)
    app = SAME_APP.get(app, app)
    version = (fm.get('version') or '').split('#')[0].strip().strip('"\'')   # '"0.0.0" # where it came from' is 0.0.0
    nums = tuple(int(x) for x in re.findall(r'\d+', version)[:4])
    name = (fm.get('name') or '').strip().lower()
    if app in SAME_APP.values():                     # a ruled group keeps one name
        name = app
    return app, name, version, ((fm.get('date') or '')[:10], nums, rel(path))


def main():
    ingested = {}
    for p in walk(os.path.join(WIKI, 'sources'), ('.md',)):
        fm, _ = front_matter(read(p))
        if fm.get('raw'):
            ingested[fm['raw']] = rel(p)
    old = {}
    if os.path.exists(MAN):
        with open(MAN, newline='', encoding='utf-8') as f:
            old = {r['path']: r for r in csv.DictReader(f)}
    rows, changed = [], []
    for p in walk(RAW):
        r = rel(p)
        if r == 'raw/MANIFEST.csv':
            continue
        kind, date, title, words = describe(p)
        h = sha256(p)
        if r in old and old[r]['sha256'] != h:
            changed.append(r)
        rows.append({'path': r, 'kind': kind, 'date': date, 'title': title, 'words': words, 'sha256': h,
                     'status': 'ingested' if r in ingested else 'queued', 'source_page': ingested.get(r, ''),
                     'app': '', 'version': ''})
    notes = []
    seen = {}
    # byte-identical files: the ingested copy is kept, else the shortest name
    for x in sorted(rows, key=lambda r: (r['status'] != 'ingested', len(r['path']), r['path'])):
        first = seen.setdefault(x['sha256'], x['path'])
        if first != x['path']:
            notes.append('DUPLICATE content: %s is identical to %s' % (x['path'], first))
            if x['status'] == 'queued':
                x['status'] = 'duplicate'
    groups = {}
    for x in rows:                                   # versions of one app
        if x['kind'] == 'apps' and x['path'].endswith('.md') and x['status'] != 'duplicate':
            app, name, version, key = app_key(os.path.join(ROOT, x['path']))
            x['app'], x['version'] = app, version
            groups.setdefault(app, []).append((key, x, name))
    for app in list(groups):                         # one file: line on summaries of different apps
        names = sorted(set(n for _, _, n in groups[app] if n))
        if len(names) > 1:
            notes.append('SAME file: line "%s" on %d different apps (%s); grouped by name instead. Correct file: in the next version of each.'
                         % (app, len(names), '; '.join(names)))
            for key, x, n in groups.pop(app):
                x['app'] = n or app
                groups.setdefault(x['app'], []).append((key, x, n))
    for app, items in groups.items():
        # date, then version; on a tie of both the ingested copy stands (a file name cannot say which
        # upload is newer: swmm-enablement-showcase.md and -v1.0.md, both 1.0 of 2026-11-19)
        items.sort(key=lambda kv: (kv[0][0], kv[0][1], kv[1]['status'] == 'ingested', kv[0][2]))
        for (k1, x1, _), (k2, x2, _) in zip(items, items[1:]):
            if k1[:2] == k2[:2]:
                notes.append('SAME VERSION: %s and %s both say %s of %s; %s' % (
                    x1['path'], x2['path'], x2['version'] or '(none)', k2[0] or '(no date)',
                    'the ingested one stands' if x2['status'] == 'ingested' else 'the later path stands'))
        newest = items[-1][1]
        for _, x, _n in items[:-1]:
            if x['status'] == 'queued':
                x['status'] = 'superseded'
            elif x['status'] == 'ingested' and newest['status'] != 'ingested':
                notes.append('NEWER VERSION waiting: %s %s (%s) follows the ingested %s' % (app, newest['version'], newest['path'], x['version']))
    missing = [r for r in ingested if not os.path.exists(os.path.join(ROOT, r))]
    if '--check' in sys.argv:
        for r in changed:
            print('CHANGED raw file (raw is immutable):', r)
        for r in missing:
            print('MISSING raw file named by a source page:', r)
        new = [x['path'] for x in rows if x['path'] not in old]
        for r in new:
            print('NEW raw file not yet in the manifest:', r)
        sys.exit(1 if (changed or missing) else 0)
    with open(MAN, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['path', 'kind', 'date', 'title', 'words', 'sha256', 'status', 'source_page', 'app', 'version'])
        w.writeheader()
        w.writerows(rows)
    count = {}
    for x in rows:
        count[x['status']] = count.get(x['status'], 0) + 1
    print('manifest: %d raw files, %s' % (len(rows), ', '.join('%d %s' % (count[k], k) for k in ('ingested', 'queued', 'superseded', 'duplicate') if k in count)))
    for n in notes:
        print(n)
    for r in changed:
        print('WARNING changed since last manifest:', r)


if __name__ == '__main__':
    main()
