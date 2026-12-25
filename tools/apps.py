#!/usr/bin/env python3
"""Build the app table: one row per app that has a technical summary in raw/apps/.

    python3 tools/apps.py                       # rewrite apps.csv and wiki/app-table.md
    python3 tools/apps.py --netlify sites.json  # also match Netlify sites by exact name

Writes apps.csv (repository root) and wiki/app-table.md. Never edit either by hand.

One row per app, grouped as tools/manifest.py groups summaries (the `app` column of
raw/MANIFEST.csv). The current summary is the newest by date and version, the same
order manifest.py uses. Every value comes from that summary's front matter or body,
except a live address found in Bob's Netlify site list:

- live_url_from = "summary": the Netlify address on the summary's own `links:` line.
- live_url_from = "Netlify list, exact name": a site whose name equals the app's key
  exactly (no fuzzy matching). The list is not in this repository (Bob's site list
  holds personal sites too), so only matched addresses of apps that already have a
  public summary are written, and they are kept from the previous apps.csv when the
  list is not given.

Standard library only.
"""
import csv, datetime, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, RAW, WIKI, read, front_matter, rel
from manifest import app_key

MAN = os.path.join(RAW, 'MANIFEST.csv')
CSV_OUT = os.path.join(ROOT, 'apps.csv')
PAGE = os.path.join(WIKI, 'app-table.md')
FIELDS = ['app_id', 'app_name', 'canonical_version', 'date', 'summaries', 'current_summary', 'source_page',
          'live_url', 'live_url_from', 'repo', 'artifact', 'engines', 'stack', 'checks_section',
          'limits_section', 'ai_use_section']
LIST_FROM = 'Netlify list, exact name'


def fm_block(text):
    text = text.lstrip()
    if not text.startswith('---'):
        return ''
    end = text.find('\n---', 3)
    return text[3:end] if end > 0 else ''


def link(links, key):
    m = re.search(r'\b' + key + r':\s*"?(https?://[^\s,}"\']+|github\.com/[^\s,}"\']+)', links)
    return re.sub(r'^github', 'https://github', m.group(1)).rstrip('/') if m else ''


def val(s, key):
    m = re.search(r'\b' + key + r':\s*("([^"]*)"|[^,}]+)', s)
    if not m:
        return ''
    return (m.group(2) if m.group(2) is not None else m.group(1)).strip()


def engines(block):
    """'EPA SWMM 5.2.4; OpenSWMM 6.0.0-alpha.4' from the engines: list, or its one-line value."""
    m = re.search(r'^engines:[ \t]*(.*)$', block, re.M)
    if not m:
        return ''
    if m.group(1).strip():
        v = m.group(1).strip()
        return 'none' if v in ('[]',) or v.lower().startswith('none') else v.strip('"\'')[:120]
    out = []
    for line in block[m.end():].split('\n')[1:]:
        if not line.strip():
            continue
        if not line.startswith((' ', '\t', '-')):
            break
        if line.lstrip().startswith('- '):
            name, ver = val(line, 'name'), val(line, 'version')
            if name:
                out.append((name + ' ' + ver).strip())
    return '; '.join(dict.fromkeys(out))


def one_line(block, key, most=160):
    m = re.search(r'^' + key + r':[ \t]*(.+)$', block, re.M)
    return m.group(1).strip().strip('"\'')[:most] if m else ''


def main():
    with open(MAN, newline='', encoding='utf-8') as f:
        rows = [r for r in csv.DictReader(f)
                if r['path'].startswith('raw/apps/') and r['path'].endswith('.md') and r['status'] != 'duplicate' and r['app']]
    groups = {}
    for r in rows:
        key = app_key(os.path.join(ROOT, r['path']))[3]
        groups.setdefault(r['app'], []).append(((key[0], key[1], r['status'] == 'ingested', key[2]), r))

    sites = {}
    if '--netlify' in sys.argv:
        d = json.load(open(sys.argv[sys.argv.index('--netlify') + 1], encoding='utf-8'))
        items = d if isinstance(d, list) else d.get('sites', [])
        sites = {s['name'].lower(): s['url'].rstrip('/') for s in items if s.get('name') and s.get('url')}
    previous = {}
    if os.path.exists(CSV_OUT):
        with open(CSV_OUT, newline='', encoding='utf-8') as f:
            previous = {r['app_id']: r for r in csv.DictReader(f)}

    table, skipped = [], []
    for app, items in groups.items():
        items.sort(key=lambda kv: kv[0])
        cur = items[-1][1]
        path = os.path.join(ROOT, cur['path'])
        text = read(path)
        block = fm_block(text)
        if not re.search(r'^(name|file):', block, re.M):
            skipped.append(cur['path'])        # a README or note filed under raw/apps, not an app summary
            continue
        fm, body = front_matter(text.lstrip())
        links = one_line(block, 'links', None)
        live, live_from = link(links, 'netlify'), 'summary' if link(links, 'netlify') else ''
        stem = re.sub(r'[^a-z0-9-]+', '-', app).strip('-')
        if not live and sites.get(stem):
            live, live_from = sites[stem], LIST_FROM
        if not live and not sites and previous.get(app, {}).get('live_url_from') == LIST_FROM:
            live, live_from = previous[app]['live_url'], LIST_FROM
        ingested = [r for _, r in items if r['source_page']]
        src = (cur['source_page'] or (ingested[-1]['source_page'] if ingested else ''))
        table.append({
            'current_source_pages': [cur['source_page']] if cur['source_page'] else [],
            'app_id': app,
            'app_name': (fm.get('name') or app).replace('—', ':').strip(),
            'canonical_version': cur['version'],
            'date': (fm.get('date') or '')[:10],
            'summaries': len(items),
            'current_summary': cur['path'],
            'source_page': src,
            'live_url': live,
            'live_url_from': live_from,
            'repo': link(links, 'repo'),
            'artifact': link(links, 'artifact'),
            'engines': engines(block),
            'stack': one_line(block, 'stack'),
            'checks_section': 'yes' if re.search(r'^##\s+(Checks|Verification|Tests)\b', body, re.M | re.I) else 'no',
            'limits_section': 'yes' if re.search(r'^##\s+What this does not show', body, re.M | re.I) else 'no',
            'ai_use_section': 'yes' if re.search(r'^##\s+AI use', body, re.M | re.I) else 'no',
        })
    table.sort(key=lambda r: r['app_name'].lower())

    with open(CSV_OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction='ignore')
        w.writeheader()
        w.writerows(table)

    n = len(table)
    live = sum(1 for r in table if r['live_url'])
    own = sum(1 for r in table if r['live_url_from'] == 'summary')
    repo = sum(1 for r in table if r['repo'])
    checks = sum(1 for r in table if r['checks_section'] == 'yes')
    limits = sum(1 for r in table if r['limits_section'] == 'yes')
    stack = sum(1 for r in table if r['stack'])
    multi = sum(1 for r in table if r['summaries'] > 1)
    today = datetime.date.today().isoformat()

    def cell(s):
        return str(s).replace('|', '/').replace('—', ':').replace('\n', ' ')

    lines = ['---', 'title: App table', 'type: synthesis', 'updated: ' + today, 'reviewed: no', '---',
             'Every app that has a technical summary in `raw/apps/`, one row each, at its newest version. '
             'Written by `tools/apps.py` from the summaries; never edited by hand. The same rows, with more '
             'columns (artifact, engines, stack, sections present), are in [apps.csv](../apps.csv).', '',
             '**Counts.** %d apps; %d have more than one summary (versions). Live address: %d, of which %d from the '
             "summary's own `links:` line and %d by an exact name match in Bob's Netlify site list. Repository named: %d. "
             'Back end or framework named on a `stack:` line: %d. A Checks section: %d. A "What this does not show" section: %d. '
             'Left out, for want of a `name:` or `file:` line (READMEs and notes filed under `raw/apps/`): %d.'
             % (n, multi, live, own, live - own, repo, stack, checks, limits, len(skipped)), '',
             '**How to read it.** A live address from the Netlify list was matched on the exact site name and not '
             'checked by opening the site. An app with no live address may be deployed under another name, on Replit '
             'or Lovable, or not at all. "Source" is the wiki page of the newest ingested summary; where the newest is '
             'still queued, the raw file is linked instead.', '',
             '| App | Version | Date | Live | Source |', '|---|---|---|---|---|']
    for r in table:
        live_cell = '[%s](%s)%s' % (re.sub(r'^https?://', '', r['live_url']), r['live_url'],
                                     '' if r['live_url_from'] == 'summary' else ' (name match)') if r['live_url'] else ''
        if r['source_page']:
            sid = os.path.basename(r['source_page']).split('-')[0]
            src = '[%s](%s)' % (sid, os.path.relpath(os.path.join(ROOT, r['source_page']), WIKI).replace(os.sep, '/'))
            if r['source_page'] not in r['current_source_pages']:
                src += ' (older version; newest queued)'
        else:
            src = '[raw](%s) (queued)' % os.path.relpath(os.path.join(ROOT, r['current_summary']), WIKI).replace(os.sep, '/')
        lines.append('| %s | %s | %s | %s | %s |' % (cell(r['app_name']), cell(r['canonical_version']), r['date'], live_cell, src))
    with open(PAGE, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('apps: %d rows -> apps.csv, wiki/app-table.md; live %d (%d summary, %d name match); repo %d; checks %d'
          % (n, live, own, live - own, repo, checks))


if __name__ == '__main__':
    main()
