#!/usr/bin/env python3
"""Which source pages cite a repository commit that upstream has since moved past.

  python3 tools/drift.py              check every commit the source pages record
  python3 tools/drift.py --csv out.csv
  python3 tools/drift.py --offline    list what would be checked, no network

A source page records a commit in its text ("commit 3c30f1e6", a github.com/.../tree/<sha>
link) or, where Bob has agreed to the field, as `source_repo:` and `source_commit:` in its
front matter. The repository is taken from the front matter, a github.com link, or the nearest
OWNER/REPO named before the commit on the same page. Each pair is compared with the default
branch on GitHub (gh api, REST): how many commits upstream is ahead, and the date of its head.

It works through git, not the GitHub API: each repository is cloned once, commits only
(`--filter=tree:0`), into ~/.cache/swmm-second-brain/drift, and fetched on later runs.
Public repositories need no sign-in; private ones need git credentials for GitHub.

When the default branch does not hold the commit, the branch is the one the page names near
the commit, else swmm6_rel, develop, main or master, else the branch that moved last. A commit
that a tag points at (v5.2.4) is a pinned build and is listed apart.

A page that is behind is not wrong. It says what the repository held at that commit. The list
says which pages to reread when the work they describe has moved on.
"""
import csv, json, os, re, subprocess, sys
from common import WIKI, read, walk, rel, front_matter

args = sys.argv[1:]
offline = '--offline' in args
out_csv = None
if '--csv' in args:
    i = args.index('--csv'); out_csv = args[i + 1]

OWNERS = ('dickinsonre', 'SWMMBobSWMM6', 'SWMMEnablement', 'HydroCouple', 'USEPA', 'OpenWaterAnalytics',
          'CIMM-ORG', 'Robert-Dickinson-NS-Apps', 'scott-jeffers', 'ehsanMa86', 'pyswmm', 'barneydobson',
          'farcasterxyz', 'InnovyzeLegacy', 'Innovyze')
REPO = re.compile(r'(?:github\.com/)?\b(%s)/([A-Za-z0-9_.-]+[A-Za-z0-9_])' % '|'.join(map(re.escape, OWNERS)))
ANY = re.compile(r'(?:github\.com/)?\b([A-Za-z0-9][A-Za-z0-9-]{1,38})/([A-Za-z0-9_.-]*[A-Za-z0-9_])\s+(?:at\s+)?commit\b')
# Repositories the pages name without their owner (only names whose owner is certain)
BARE = [('Open Water Analytics', 'OpenWaterAnalytics/Stormwater-Management-Model'),
        ('USEPA', 'USEPA/Stormwater-Management-Model'), ('v5.2.4', 'USEPA/Stormwater-Management-Model'),
        ('openswmm.engine', 'HydroCouple/openswmm.engine'), ('swmm6_rel', 'HydroCouple/openswmm.engine'),
        ('OpenSWMM 6', 'HydroCouple/openswmm.engine'), ('SWMM6 develop', 'HydroCouple/openswmm.engine'),
        ('OpenSWMMCore', 'HydroCouple/OpenSWMMCore'), ('swmm-nrtestsuite', 'OpenWaterAnalytics/swmm-nrtestsuite'),
        ('1729 corpus', 'SWMMBobSWMM6/1729-SWMM5-Models-2030'), ('swmm5-infosewer', 'SWMMBobSWMM6/swmm5-infosewer'),
        ('PySWMM', 'pyswmm/pyswmm'), ('pdfcraft', 'storytold/pdfcraft')]
SHA = re.compile(r'(?:\bcommit\s+`?|/(?:tree|blob)/)([0-9a-f]{7,40})\b')


def find_repo(text, pos, prev_end=0):
    near = text[max(0, pos - 60, prev_end):pos + 12]
    m = ANY.search(near)
    if m:
        return '%s/%s' % (m.group(1), m.group(2))
    window = text[max(0, pos - 300, prev_end):pos]
    best, at = None, -1
    for m in REPO.finditer(window):
        best, at = '%s/%s' % (m.group(1), m.group(2)), m.start()
    for name, full in BARE:
        i = window.rfind(name)
        if i > at:
            best, at = full, i
    return best


pairs = []  # (page, repo, sha)
for p in walk(os.path.join(WIKI, 'sources'), ('.md',)):
    t = read(p)
    fm, body = front_matter(t)
    seen = set()
    if fm.get('source_repo') and fm.get('source_commit'):
        key = (fm['source_repo'], fm['source_commit'])
        seen.add(key); pairs.append((rel(p), key[0], key[1], fm.get('source_branch', '')))
    prev_end = 0
    for m in SHA.finditer(t):
        repo = find_repo(t, m.start(), prev_end)
        prev_end = m.end()
        key = (repo, m.group(1))
        if key in seen:
            continue
        seen.add(key)
        pairs.append((rel(p), repo, m.group(1), t[max(0, m.start() - 300):m.end() + 100]))


CACHE = os.path.join(os.path.expanduser('~'), '.cache', 'swmm-second-brain', 'drift')


def git(*a, cwd=None):
    r = subprocess.run(['git'] + list(a), cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def mirror(repo):
    d = os.path.join(CACHE, repo.replace('/', '__') + '.git')
    if os.path.isdir(d):
        code, _, err = git('fetch', '--quiet', '--tags', '--filter=tree:0', 'origin', '+refs/heads/*:refs/heads/*', cwd=d)
    else:
        os.makedirs(CACHE, exist_ok=True)
        code, _, err = git('clone', '--quiet', '--bare', '--filter=tree:0', 'https://github.com/%s.git' % repo, d)
    return (d, None) if code == 0 else (None, (err.splitlines() or ['git failed'])[-1][:90])


heads = {}
rows = []
for page, repo, sha, ctx in pairs:
    row = dict(page=page, repo=repo or '', commit=sha, branch='', ahead='', head='', head_date='', note='')
    if not repo:
        row['note'] = 'repository not named near the commit'
    elif offline:
        row['note'] = 'not checked (--offline)'
    else:
        if repo not in heads:
            heads[repo] = mirror(repo)
        d, err = heads[repo]
        if err:
            row['note'] = 'could not fetch: ' + err
        else:
            if git('cat-file', '-e', sha + '^{commit}', cwd=d)[0] != 0:
                row['note'] = 'commit not found upstream'
            else:
                # the default branch if it holds the commit, else the branch that does
                _, default, _ = git('symbolic-ref', '--short', 'HEAD', cwd=d)
                br = default
                if git('merge-base', '--is-ancestor', sha, default, cwd=d)[0] != 0:
                    # the branch the page names, else a release branch, else the most recently moved one
                    _, out, _ = git('for-each-ref', '--sort=-committerdate', '--format=%(refname:short)',
                                    '--contains', sha, 'refs/heads', cwd=d)
                    holders = out.split()
                    named = [b for b in holders if re.search(r'(?<![\w/-])%s(?![\w-])' % re.escape(b), ctx)]
                    pref = [b for b in ('swmm6_rel', 'develop', 'main', 'master') if b in holders]
                    br = (named or pref or holders or [''])[0]
                tags = git('tag', '--points-at', sha, cwd=d)[1].split()
                if not br:
                    row['note'] = 'commit is on no branch upstream'
                else:
                    row['branch'] = br
                    _, row['head'], _ = git('rev-parse', '--short=10', br, cwd=d)
                    _, row['head_date'], _ = git('log', '-1', '--format=%cs', br, cwd=d)
                    row['ahead'] = int(git('rev-list', '--count', sha + '..' + br, cwd=d)[1] or 0)
                if tags:
                    row['note'] = 'tagged release %s: a pinned build, not drift' % ','.join(tags[:2])
    rows.append(row)

if out_csv:
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

pages = sorted({r['page'] for r in rows})
tagged = [r for r in rows if r['note'].startswith('tagged')]
behind = [r for r in rows if isinstance(r['ahead'], int) and r['ahead'] > 0 and r not in tagged]
current = [r for r in rows if r['ahead'] == 0 and r not in tagged]
other = [r for r in rows if r['note'] and r not in tagged]
print('%d commits recorded on %d source pages: %d current, %d behind upstream, %d tagged releases, %d not checked'
      % (len(rows), len(pages), len(current), len(behind), len(tagged), len(other)))
for r in sorted(behind, key=lambda r: -r['ahead']):
    print('  %-50s %-36s %s  +%-5s %s at %s (%s)' % (r['page'][13:63], r['repo'][:36], r['commit'][:8],
                                                   r['ahead'], r['branch'][:12], r['head'][:8], r['head_date']))
if other:
    print('not checked:')
    for r in other:
        print('  %-58s %-30s %s  %s' % (r['page'][13:71], r['repo'][:30], r['commit'][:8], r['note']))
