#!/usr/bin/env python3
"""Make a rebuild pack: one file holding what another AI needs to rebuild one app.

    python3 tools/pack.py kleinian-swmm          # by app id (the app_id column of apps.csv)
    python3 tools/pack.py "qa report"            # or any part of the id or name
    python3 tools/pack.py --list                 # every app id with its name and version

Writes build/packs/<app_id>.md (build/ is not committed). The pack holds, in order:
the task for the reader, the house rules (BUILD.md, whole), the app's row from apps.csv,
its versions, its current technical summary (verbatim), an acceptance list built from the
summary's Checks and How to reproduce sections, the input files those checks name, open
questions that cite the app's source page, and where the source and engines are.

Nothing is invented: every line comes from a file in this repository. What the pack
cannot hold (the app's own code, its test models, the engine binaries) it names and
says where to get. Run tools/apps.py first so apps.csv is current. Standard library only.
"""
import csv, datetime, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, WIKI, read

APPS = os.path.join(ROOT, 'apps.csv')
MAN = os.path.join(ROOT, 'raw', 'MANIFEST.csv')
BUILD = os.path.join(ROOT, 'BUILD.md')
OUT = os.path.join(ROOT, 'build', 'packs')
CHECK_HEADS = r'(Checks|Verification|Tests|Test results|How to reproduce|Reproduce)'
FILE_RE = re.compile(r'(?<![\w/.*-])([\w*][\w*./-]*\.(?:inp|rpt|out|csv|dat|json|ini|hsf|txt|js|py|sh|wasm))\b', re.I)


def rows():
    with open(APPS, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def find(query, table):
    q = query.lower().strip()
    exact = [r for r in table if r['app_id'].lower() == q]
    if exact:
        return exact
    return [r for r in table if q in r['app_id'].lower() or q in r['app_name'].lower()]


def sections(body):
    """[(heading, text)] for the ## sections of a summary body."""
    parts = re.split(r'^(##\s+.+)$', body, flags=re.M)
    out = []
    for i in range(1, len(parts) - 1, 2):
        out.append((parts[i].lstrip('#').strip(), parts[i + 1].strip('\n')))
    return out


def acceptance(secs):
    """Items from the check sections that carry a number: a line, or a whole table kept with its header."""
    items = []
    for head, text in secs:
        if not re.match(CHECK_HEADS, head, re.I):
            continue
        table = []
        for line in text.split('\n') + ['']:
            s = line.strip()
            if s.startswith('|'):
                table.append(s)
                continue
            if table:
                if any(re.search(r'\d', r) for r in table[2:]):
                    items.append((head, 'table:\n\n' + '\n'.join(table)))
                table = []
            if not s or s.startswith('```'):
                continue
            if re.search(r'\d', s) and len(s) > 12:
                items.append((head, re.sub(r'^[-*]\s+|^\d+\.\s+', '', s)))
    return items


def git_head():
    try:
        return subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT,
                              capture_output=True, text=True).stdout.strip()
    except OSError:
        return 'unknown'


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    table = rows()
    if sys.argv[1] == '--list':
        for r in table:
            print('%-45s %s %s' % (r['app_id'], r['canonical_version'], r['app_name']))
        return
    hits = find(' '.join(sys.argv[1:]), table)
    if len(hits) != 1:
        print('%d apps match; give one of these ids:' % len(hits) if hits else 'No app matches. Try --list.')
        for r in hits[:40]:
            print('  %-45s %s' % (r['app_id'], r['app_name']))
        sys.exit(1)
    app = hits[0]

    with open(MAN, newline='', encoding='utf-8') as f:
        versions = [r for r in csv.DictReader(f) if r['app'] == app['app_id'] and r['path'].startswith('raw/apps/')]
    summary_path = os.path.join(ROOT, app['current_summary'])
    summary = read(summary_path)
    body = summary.split('\n---', 2)[-1] if summary.lstrip().startswith('---') else summary
    secs = sections(body)
    accept = acceptance(secs)
    named = sorted({m.group(1).strip() for m in FILE_RE.finditer(body)
                    if not m.group(1).lower().endswith(('.md',))})

    src_pages = [r['source_page'] for r in versions if r['source_page']]
    doubts = []
    oq = read(os.path.join(WIKI, 'open-questions.md'))
    for line in oq.split('\n'):
        if line.startswith('- [ ]') and any(os.path.basename(p) in line for p in src_pages):
            doubts.append(line[6:].strip())
    citing = []
    if src_pages:
        names = [os.path.basename(p) for p in src_pages]
        for d in ('concepts', 'entities'):
            for fn in sorted(os.listdir(os.path.join(WIKI, d))):
                if fn.endswith('.md') and any(n in read(os.path.join(WIKI, d, fn)) for n in names):
                    citing.append('wiki/%s/%s' % (d, fn))

    shas = sorted(set(re.findall(r'sha-?256[^\n]{0,20}?([0-9a-f]{64})', summary, re.I)))
    today = datetime.date.today().isoformat()
    L = []
    L += ['# Rebuild pack: %s %s' % (app['app_name'], app['canonical_version']), '',
          'Made by `tools/pack.py` on %s from the swmm-second-brain repository (commit %s). '
          'Hand this whole file to the AI doing the rebuild.' % (today, git_head()), '',
          '## 0. The task', '',
          'You are asked to rebuild or change the app described in Part B. Follow Part A, the house rules. '
          'Part C lists the checks with their expected numbers: the rebuild is done when it reproduces them, '
          'or says which ones it cannot reproduce and why. Part D says where the original source, test models '
          'and engines are. Do not invent numbers or features. Where this pack lacks something you need, '
          'say so and ask.', '',
          '## Part A. House rules (BUILD.md, whole)', '']
    build = read(BUILD)
    L += [re.sub(r'^(#+)', r'#\1', ln) for ln in build.rstrip('\n').split('\n')] + ['']
    L += ['## Part B. The app', '', '### Row from apps.csv', '']
    for k, v in app.items():
        if v:
            L.append('- `%s`: %s' % (k, v))
    L += ['', '### Versions with a summary in this repository', '']
    for r in versions:
        L.append('- %s, version %s, %s, status %s%s' % (r['path'], r['version'] or '?', r['date'], r['status'],
                                                     ', source page ' + r['source_page'] if r['source_page'] else ''))
    L += ['', '### Current technical summary, verbatim (%s)' % app['current_summary'], '',
          '<!-- BEGIN %s -->' % app['current_summary'], summary.rstrip('\n'), '<!-- END %s -->' % app['current_summary'], '']
    L += ['## Part C. Acceptance list', '',
          'Every line below comes from the summary\'s check sections and carries a number. '
          'A rebuild reproduces each one or reports the difference.', '']
    if accept:
        for i, (head, s) in enumerate(accept, 1):
            L.append('C%d. (%s) %s' % (i, head, s))
            if s.startswith('table:'):
                L.append('')
    else:
        L.append('The summary has no numbered checks. Ask Bob for test cases before rebuilding.')
    L += ['', '### Files the checks and summary name (not in this pack)', '']
    L += ['- ' + n for n in named] if named else ['None named.']
    L += ['', 'Attach these, or the expected numbers cannot be checked.', '']
    if doubts:
        L += ['### Open questions in the wiki that cite this app', ''] + ['- ' + d for d in doubts] + ['']
    L += ['## Part D. Where the source and engines are', '']
    L.append('- Live app: %s%s' % (app['live_url'] or 'none known',
                                  ' (matched by site name, not opened to check)' if app['live_url_from'].startswith('Netlify list') else ''))
    L.append('- Claude artifact (Bob\'s, private): %s' % (app['artifact'] or 'none named'))
    L.append('- Repository: %s' % (app['repo'] or 'none named'))
    L.append('- Engines: %s' % (app['engines'] or 'none named'))
    if app['stack']:
        L.append('- Stack: %s' % app['stack'])
    for s in shas:
        L.append('- SHA-256 named in the summary: `%s`' % s)
    L += ['', 'The app\'s own code is not in this repository. For a Netlify app, take the files from the '
          'site\'s deploy file browser, not a saved web page. For an engine, take the prebuilt build named '
          'above and check its hash; do not rewrite the engine.', '']
    if citing:
        L += ['### Wiki pages that cite this app\'s source pages', ''] + ['- ' + c for c in citing] + ['']

    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, app['app_id'] + '.md')
    text = '\n'.join(L) + '\n'
    with open(out, 'w', encoding='utf-8') as f:
        f.write(text)
    words = len(text.split())
    print('pack: %s -> %s; %d words (about %d tokens), %d acceptance lines, %d files named, %d open questions'
          % (app['app_id'], os.path.relpath(out, ROOT), words, int(words * 1.4), len(accept), len(named), len(doubts)))


if __name__ == '__main__':
    main()
