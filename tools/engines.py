#!/usr/bin/env python3
"""Build the WASM engine register: every WebAssembly engine, where it lives, and the apps that use it.

    python3 tools/engines.py            # rewrite engines.csv and the two wiki pages, no network
    python3 tools/engines.py --scan     # look at GitHub first, print what changed, then rewrite

Writes engines.csv (repository root), wiki/engine-register.md and wiki/engine-repositories.md.
Never edit those by hand. It reads:

- tools/engine_scan.json, which only --scan writes: the WebAssembly files on the default branch of
  every public repository of OWNERS, each with its SHA-256; the engine repositories that hold none;
  and how far HydroCouple/openswmm.engine has moved past the commits the apps name.
- the `engines:` lines of the current app summaries (apps.csv; run tools/apps.py first).
- tools/engine_links.tsv, kept by hand: an app that names its engine in words and not by hash. Every
  row quotes the raw file, and the script stops if the quotation is not there. Where the quotation
  gives only the engine's origin, the evidence column says what was hashed there.
- tools/engine_notes.tsv, kept by hand: a name for a file no app names, and what a check found, with
  its source page.

One row is one compiled file, known by the first eight characters of its SHA-256. Some apps record
the hash of the script the engine is packed in and not of the .wasm; the row says which. Two rows
may therefore hold the same engine. --scan also opens the .html files in Bob's own accounts and hashes the engines packed inside them.

--scan needs git and an authenticated `gh`. It downloads only .wasm and .html files, keeps its copies in
~/.cache/swmm-second-brain/engines, and looks again only at repositories pushed since the last scan.
Private repositories are never listed. Standard library only.
"""
import base64, concurrent.futures, csv, datetime, gzip, hashlib, json, os, re, subprocess, sys, urllib.request, zlib
from collections import defaultdict
from urllib.parse import quote
from common import ROOT, WIKI, read

OWNERS = ('dickinsonre', 'SWMMBobSWMM6', 'SWMMEnablement', 'Robert-Dickinson-NS-Apps', 'HydroCouple', 'CIMM-ORG')
SCAN = os.path.join(ROOT, 'tools', 'engine_scan.json')
LINKS = os.path.join(ROOT, 'tools', 'engine_links.tsv')
NOTES = os.path.join(ROOT, 'tools', 'engine_notes.tsv')
OUT = os.path.join(ROOT, 'engines.csv')
PAGE = os.path.join(WIKI, 'engine-register.md')
REPOS = os.path.join(WIKI, 'engine-repositories.md')
CACHE = os.path.join(os.path.expanduser('~'), '.cache', 'swmm-second-brain', 'engines')
UPSTREAM = 'HydroCouple/openswmm.engine'
FIELDS = ['engine_id', 'sha256', 'hash_of', 'family', 'engine', 'commit', 'behind', 'bytes', 'build', 'files',
          'apps', 'check', 'check_source']
# WebAssembly that is not an engine: packages, compiler leftovers, a database library, a mesh tool
NOT_PAGES = ('HydroCouple', 'CIMM-ORG')      # their .html files are generated documentation
NOT_ENGINE = re.compile(r'(^|/)(node_modules|target)/|sql-wasm|meshkit', re.I)
ENGINE_REPO = re.compile(r'^(swmm\d|openswmm|open-swmm|extran|epanet|hecras|itm_|stormwater-management|swmm-?engine)', re.I)
WASM = re.compile(r'wasm|webassembly|emscripten', re.I)
HASH = re.compile(r'(\w*sha-?256\w*)[^0-9a-f\n]{0,14}([0-9a-f]{8,64})(?![0-9a-f])|'
                  r'(\w*sha-?256\w*) beginning ([0-9a-f]{8,64})', re.I)
FAMILIES = ['EPA SWMM 5, no change named', 'SWMM 5 with changes', 'SWMM 5, source not stated', 'SWMM 5 in other languages', 'OpenSWMM 6',
            'OpenSWMM legacy 5.3', 'Older SWMM', 'EPANET', 'Other']


# ---------------------------------------------------------------- scan

def run(*a, cwd=None, timeout=300):
    try:
        r = subprocess.run(a, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 1, ''
    return r.returncode, r.stdout.strip()


def list_repos():
    """{full name: pushed_at} of the public repositories."""
    out = {}
    for owner in OWNERS:
        page = 1
        while True:
            code, text = run('gh', 'api', '-X', 'GET', 'search/repositories', '-f', 'q=user:%s fork:true' % owner,
                             '-f', 'per_page=100', '-f', 'page=%d' % page)
            if code:
                sys.exit('engines: could not list the repositories of %s (is gh signed in?)' % owner)
            items = json.loads(text)['items']
            out.update({i['full_name']: i['pushed_at'] for i in items if not i['private']})
            if len(items) < 100:
                break
            page += 1
    return out


def packed(page):
    """The .wasm files an HTML page carries as base64 text, plain or compressed, in page order."""
    out = []
    for m in re.finditer(rb'[A-Za-z0-9+/]{4000,}={0,2}', page):
        text = m.group(0)
        text = text[max(0, text.find(b'AGFzbQE')):]
        try:
            data = base64.b64decode(text[:len(text) // 4 * 4])
        except ValueError:
            continue
        for unpack in (bytes, gzip.decompress, zlib.decompress, lambda x: zlib.decompress(x, -15)):
            try:
                wasm = unpack(data)
            except (OSError, EOFError, zlib.error):
                continue
            if wasm[:4] == b'\0asm':
                if wasm not in out:
                    out.append(wasm)
                break
    return out


def look(repo, pushed):
    """What one repository holds: head, build files, .wasm files. Cached until the next push."""
    keep = os.path.join(CACHE, repo.replace('/', '__') + '.json')
    if os.path.exists(keep):
        old = json.loads(read(keep))
        if old['pushed'] == pushed and old.get('reads_pages'):
            return old
    d = os.path.join(CACHE, repo.replace('/', '__') + '.git')
    run('rm', '-rf', d)
    code, _ = run('git', 'clone', '-q', '--bare', '--depth', '1', '--filter=blob:none', 'https://github.com/%s.git' % repo, d)
    if code:
        return {'pushed': pushed, 'error': 'could not clone'}
    code, head = run('git', 'rev-parse', '--verify', '-q', 'HEAD', cwd=d)
    res = {'pushed': pushed, 'head': head if not code else '', 'files': [], 'builds_wasm': False, 'reads_pages': True}
    if head and not code:
        for line in run('git', '-c', 'core.quotepath=off', 'ls-tree', '-r', 'HEAD', cwd=d)[1].split('\n'):
            meta, _, path = line.partition('\t')
            if NOT_ENGINE.search(path):
                continue
            if re.search(r'wasm[^/]*\.(sh|py|yml|c)$|(^|/)wasm/.*\.(sh|py|c)$|emscripten', path, re.I):
                res['builds_wasm'] = True
            page = path.lower().endswith('.html') and repo.split('/')[0] not in NOT_PAGES
            if path.lower().endswith('.wasm') or page:
                url = 'https://raw.githubusercontent.com/%s/%s/%s' % (repo, head, quote(path))
                try:
                    data = urllib.request.urlopen(url, timeout=90).read()
                except OSError as e:
                    return {'pushed': pushed, 'error': 'could not fetch %s: %s' % (path, e)}
                for wasm in packed(data) if page else [data]:
                    text = wasm.decode('latin-1')
                    v = (re.search(r'\b6\.0\.0-(?:alpha|beta)\.\d+', text) or re.search(r'Build (5\.[0-3]\.\d+)', text))
                    if page and not v:       # some other module: a compression or a drawing library
                        continue
                    res['files'].append({'path': path, 'blob': meta.split()[2], 'bytes': len(wasm),
                                         'sha256': hashlib.sha256(wasm).hexdigest(), 'in_page': page,
                                         'reports': v.group(v.lastindex or 0) if v else ''})
    with open(keep, 'w', encoding='utf-8') as f:
        json.dump(res, f)
    return res


def older_copies(repos):
    """A file whose name another repository also uses, and whose bytes are an earlier version of that one."""
    byname = defaultdict(list)
    for repo, r in repos.items():
        for f in r['files']:
            if f.get('in_page'):
                continue
            byname[os.path.basename(f['path'])].append((repo, f))
    out = []
    for name, items in sorted(byname.items()):
        if len({f['blob'] for _, f in items}) < 2 or len({repo for repo, _ in items}) < 2:
            continue
        for repo, f in items:
            d = os.path.join(CACHE, 'history__' + repo.replace('/', '__') + '.git')
            if not os.path.isdir(d):
                run('git', 'clone', '-q', '--bare', '--filter=blob:none', 'https://github.com/%s.git' % repo, d)
            else:
                run('git', 'fetch', '-q', '--filter=blob:none', 'origin', '+refs/heads/*:refs/heads/*', cwd=d)
            log = run('git', 'log', '--format=@%cs', '--raw', '--no-abbrev', '--', f['path'], cwd=d)[1]
            replaced, day = {}, ''
            for line in log.split('\n'):
                if line.startswith('@'):
                    day = line[1:]
                elif line.startswith(':'):
                    replaced[line.split()[2]] = day
            for other, g in items:
                if other != repo and g['blob'] != f['blob'] and g['blob'] in replaced:
                    out.append({'repo': other, 'path': g['path'], 'current_in': repo, 'replaced': replaced[g['blob']]})
    return out


def upstream(commits):
    """How many commits OpenSWMM's release branch is past each commit."""
    d = os.path.join(CACHE, 'upstream.git')
    if os.path.isdir(d):
        code, _ = run('git', 'fetch', '-q', '--filter=tree:0', 'origin', '+refs/heads/*:refs/heads/*', cwd=d)
    else:
        code, _ = run('git', 'clone', '-q', '--bare', '--filter=tree:0', 'https://github.com/%s.git' % UPSTREAM, d)
    if code:
        sys.exit('engines: could not read ' + UPSTREAM)
    head, day = run('git', 'log', '-1', '--format=%h %cs', 'swmm6_rel', cwd=d)[1].split()
    behind = {}
    for c in sorted(commits):
        if run('git', 'merge-base', '--is-ancestor', c, 'swmm6_rel', cwd=d)[0] == 0:
            behind[c] = int(run('git', 'rev-list', '--count', c + '..swmm6_rel', cwd=d)[1])
        else:
            behind[c] = 'not on the release branch now'
    return {'head': head, 'date': day, 'behind': behind}


def scan(commits):
    os.makedirs(CACHE, exist_ok=True)
    names = list_repos()
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        found = dict(zip(names, ex.map(lambda n: look(n, names[n]), names)))
    failed = sorted(n for n, r in found.items() if r.get('error'))
    if failed:       # a partial scan would read as files taken away
        sys.exit('engines: nothing written; these repositories could not be read: '
                 + '; '.join('%s (%s)' % (n, found[n]['error']) for n in failed))
    empty = sorted(n for n, r in found.items() if not r['head'] and ENGINE_REPO.search(n.split('/')[1]))
    repos = {n: r for n, r in sorted(found.items()) if r['head'] and (r['files'] or ENGINE_REPO.search(n.split('/')[1]))}
    new = {'scanned': datetime.date.today().isoformat(), 'repositories_read': len(found), 'empty': empty,
           'repos': repos, 'older_copies': older_copies({n: r for n, r in repos.items() if r['files']}),
           'upstream': upstream(commits)}
    old = json.loads(read(SCAN)) if os.path.exists(SCAN) else {'repos': {}}
    def named(repos):
        """A page can carry several engines, so each file is named by its path and its place on the page."""
        out = {}
        for n, r in repos.items():
            for f in r['files']:
                i = sum(k[:2] == (n, f['path']) for k in out)
                out[n, f['path'], i] = f['sha256']
        return out

    a, b = named(old['repos']), named(repos)
    print('scan: %d public repositories, %d WebAssembly files, %d of them inside a page'
          % (len(found), len(b), sum(bool(f.get('in_page')) for r in repos.values() for f in r['files'])))
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            word = 'new' if k not in a else 'gone' if k not in b else 'replaced'
            print('  %-8s %s %s  %s' % (word, k[0], k[1], b.get(k, a.get(k, ''))[:8]))
    with open(SCAN, 'w', encoding='utf-8') as f:
        json.dump(new, f, indent=1, sort_keys=True)
        f.write('\n')


# ---------------------------------------------------------------- read

def rows(path):
    with open(path, newline='', encoding='utf-8') as f:
        lines = [x for x in f if x.strip() and not x.startswith('#')]
    return list(csv.DictReader(lines, delimiter='\t', quoting=csv.QUOTE_NONE))


def header(text):
    text = text.lstrip()
    end = text.find('\n---', 3)
    return text[:end] if text.startswith('---') and end > 0 else ''


def entries(text):
    """The items of the `engines:` list, one string each."""
    m = re.search(r'^engines:[ \t]*\n((?:[ \t]+.*\n|-.*\n)+)', header(text) + '\n', re.M)
    return [x.strip() for x in re.split(r'^[ \t]*- ', m.group(1), flags=re.M) if x.strip()] if m else []


def value(entry, key):
    m = re.search(r'(?:^|[{,\s])' + key + r':\s*("([^"]*)"|[^,}\n]+)', entry)
    return ((m.group(2) if m.group(2) is not None else m.group(1)).strip()) if m else ''


def hash_in(entry):
    m = HASH.search(entry)
    if not m:
        return None
    key, h = (m.group(1), m.group(2)) if m.group(2) else (m.group(3), m.group(4))
    packed = re.search('glue|script', key, re.I) or re.search(r'single[- _]file', entry, re.I)
    return h.lower(), 'script' if packed else 'wasm'


def commit_in(entry):
    """An OpenSWMM commit only: that is the engine that moves."""
    entry = re.sub(r'SWMMBobSWMM6/[\w.-]+|swmm6-\w+.*', '', entry)       # Bob's account name, and the translations
    if not re.search('openswmm|swmm6', entry, re.I) or re.search('legacy', entry, re.I):
        return ''
    m = re.search(r'\bcommit:\s*"?([0-9a-f]{7,40})\b', entry) or re.search(r'(?:swmm6_rel|alpha\.\d)@([0-9a-f]{7,40})\b', entry)
    return m.group(1)[:8] if m else ''


def family(name):
    if re.search(r'openswmm.*(legacy|5\.3)|legacy.*5\.3', name, re.I):
        return 'OpenSWMM legacy 5.3'
    if re.search(r'openswmm|swmm6|\b6\.0\.0', name, re.I):
        return 'OpenSWMM 6'
    if re.search('epanet', name, re.I):
        return 'EPANET'
    if re.search(r'extran|swmm (1|3|4)\b|swmm 4\.|version (1|iii)\b', name, re.I):
        return 'Older SWMM'
    if re.search(r'swmm5-(rust|cplus|rs)\b', name, re.I):
        return 'SWMM 5 in other languages'
    if re.search(r'^EPA SWMM( \(.*control.*\))? 5\.\d\.\d+( \((stock|reports \d+)\))?$', name):
        return 'EPA SWMM 5, no change named'
    return 'SWMM 5 with changes' if re.search('swmm', name, re.I) else 'Other'


def load_apps():
    with open(os.path.join(ROOT, 'apps.csv'), newline='', encoding='utf-8') as f:
        return {r['app_id']: dict(r, text=read(os.path.join(ROOT, r['current_summary']))) for r in csv.DictReader(f)}


# ---------------------------------------------------------------- join

def build(apps, data):
    eng = {}

    def get(h, hash_of='wasm'):
        e = eng.setdefault(h[:8], {'sha256': h, 'hash_of': hash_of, 'names': [], 'commit': '', 'bytes': '', 'build': '',
                                   'files': [], 'apps': {}, 'own': {}, 'reports': ''})
        if len(h) > len(e['sha256']):
            e['sha256'] = h
        if not e['sha256'].startswith(h):
            sys.exit('engines: two hashes share the prefix ' + h[:8])
        return e

    for repo, r in data['repos'].items():
        for f in r['files']:
            e = get(f['sha256'])
            e['files'].append((repo, r['head'], f['path']))
            e['bytes'], e['reports'] = f['bytes'], f['reports']

    for app, r in apps.items():
        for x in entries(r['text']):
            h = hash_in(x)
            if not h:
                continue
            e = get(*h)
            e['apps'][app] = 'hash'
            name = (value(x, 'name') + ' ' + (value(x, 'version') or value(x, 'declared_version'))).strip()
            if value(x, 'base'):
                name += ', on ' + value(x, 'base')
            if re.search(r'KW/SF|\.patch\b|\bbuild: fast\b', x) and not re.search('kw|fix', name, re.I):
                name += ' + ' + (re.search(r'[\w-]+\.patch|KW/SF \w+', x).group(0))
            e['names'].append(name)
            e['commit'] = e['commit'] or commit_in(x)
            m = re.search(r'\bbytes: (\d+)|([\d,]{6,}) bytes', x)
            if m and not e['bytes']:
                e['bytes'] = int((m.group(1) or m.group(2)).replace(',', ''))
            m = re.search(r'(Emscripten(?: \d[\d.]*\d)?|zig(?: cc)? \d[\d.]*\d|clang(?: \d[\d.]*)?|wasi-sdk[- ]\d+)', x, re.I)
            e['build'] = e['build'] or (m.group(1).rstrip('.') if m else '')

    own = {}
    for r in rows(LINKS):
        if r['app_id'] not in apps:
            sys.exit('engine_links.tsv: no app named ' + r['app_id'])
        if r['quote'] not in read(os.path.join(ROOT, r['file'])):
            sys.exit('engine_links.tsv: %s does not say "%s"' % (r['file'], r['quote']))
        if r['engine_id'].startswith('repo:'):
            own[r['app_id']] = r['engine_id'][5:]
        elif r['engine_id'] != 'none':
            m = re.search(re.escape(r['engine_id']) + r'[0-9a-f]{56}\b', r['quote'])
            get(m.group(0) if m else r['engine_id'], 'wasm' if r['evidence'] or '.wasm' in r['quote'] else 'script')['apps'].setdefault(
                r['app_id'], 'evidence' if r['evidence'] else 'words')

    # an app whose own repository holds engine files, and that names none of them by hash
    matched = {a for e in eng.values() for a in e['apps']}
    for app, r in apps.items():
        m = re.search(r'\brepo:\s*"?(?:https?://)?github\.com/([\w-]+/[\w.-]+)', header(r['text']))
        name = own.get(app) or (m.group(1) if m else '')
        if name and app not in matched:
            for e in eng.values():
                if any(repo.lower() == name.lower() and 'backup' not in path and not path.endswith('.html') for repo, _, path in e['files']):
                    e['apps'][app] = 'repository'
                    e['own'][app] = name.lower()

    notes = {}
    for r in rows(NOTES):
        if r['engine_id'] not in eng:
            sys.exit('engine_notes.tsv: no engine %s in the register' % r['engine_id'])
        notes[r['engine_id']] = r
        if r['source'] and not source_page(r['source']):
            sys.exit('engine_notes.tsv: no source page ' + r['source'])

    out = []
    for k, e in eng.items():
        n = notes.get(k, {})
        name = n.get('engine') or (e['names'][0] if e['names'] else
                                   'reports %s' % e['reports'] if e['reports'] else 'not identified')
        fam = n.get('family') or ('Other' if name == 'not identified' else 'OpenSWMM 6' if name.startswith('reports 6')
                                  else 'SWMM 5, source not stated' if name.startswith('reports') else family(name))
        if fam not in FAMILIES:
            sys.exit('engine_notes.tsv: unknown family ' + fam)
        commit = n.get('commit') or e['commit']
        out.append(dict(engine_id=k, sha256=e['sha256'], hash_of=e['hash_of'], family=fam, engine=name, commit=commit,
                        behind=data['upstream']['behind'].get(commit, ''), bytes=n.get('bytes') or e['bytes'],
                        build=n.get('build') or e['build'],
                        files=e['files'], apps=e['apps'], own=e['own'], check=n.get('check', ''), check_source=n.get('source', '')))
    out.sort(key=lambda r: (FAMILIES.index(r['family']), -len(r['apps']), r['engine'].lower(), r['engine_id']))
    return out


def gaps(apps, eng):
    """Apps whose engines: lines speak of WebAssembly and that no row holds by hash or by quotation."""
    sure = {a for e in eng for a, how in e['apps'].items() if how != 'repository'}
    skip = {r['app_id'] for r in rows(LINKS) if r['engine_id'] == 'none'}
    out = []
    for app, r in apps.items():
        said = [x for x in entries(r['text']) if WASM.search(x)]
        whole = re.search(r'^(build|stack|toolchain):.*', header(r['text']), re.M)
        if app in sure or app in skip or not (said or (entries(r['text']) and whole and WASM.search(whole.group(0)))):
            continue
        name = '; '.join(dict.fromkeys((value(x, 'name') + ' ' + value(x, 'version')).strip() for x in said or entries(r['text'])))
        out.append((app, name))
    return out


# ---------------------------------------------------------------- write

_src = {}


def source_page(sid):
    if not _src:
        for fn in os.listdir(os.path.join(WIKI, 'sources')):
            _src[fn.split('-')[0]] = 'sources/' + fn
    return _src.get(sid)


def cell(s):
    return str(s).replace('|', '/').replace('—', ':').replace('\n', ' ')


def write(apps, data, eng):
    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction='ignore')
        w.writeheader()
        for e in eng:
            w.writerow(dict(e, files='; '.join('%s@%s:%s' % (r, h[:8], p) for r, h, p in e['files']),
                            apps='; '.join('%s (%s)' % kv for kv in sorted(e['apps'].items()))))

    def app_link(a, how=''):
        r = apps[a]
        page = os.path.relpath(os.path.join(ROOT, r['source_page'] or r['current_summary']), WIKI).replace(os.sep, '/')
        return '[%s](%s)%s' % (cell(r['app_name']), quote(page), {'repository': ' (its repository)', 'evidence': ' (worked out)'}.get(how, ''))

    def one_each(files):
        """One file per repository: the .wasm before a page that carries it."""
        out = {}
        for f in sorted(files, key=lambda f: (f[2].endswith('.html'), f[2])):
            out.setdefault(f[0], f)
        return [out[k] for k in sorted(out, key=str.lower)]

    def file_link(repo, head, path):
        return '[%s](https://github.com/%s/blob/%s/%s)' % (repo, repo, head, quote(path))

    today = datetime.date.today().isoformat()
    head = lambda title: ['---', 'title: ' + title, 'type: synthesis', 'updated: ' + today, 'reviewed: no', '---']
    held = [e for e in eng if e['files']]
    used = [e for e in eng if e['apps']]
    shared = [e for e in eng if len(e['apps']) > 1]
    missing = gaps(apps, eng)
    behind = [e for e in eng if e['behind'] != '']
    up = data['upstream']
    L = head('WASM engine register') + [
        'Every WebAssembly engine this wiki or a public repository holds, one row per compiled file. Written by '
        '`tools/engines.py`; never edited by hand. The same rows, with the full hashes and file paths, are in '
        '[engines.csv](../engines.csv). The same engines by repository: [Engine repositories](engine-repositories.md).', '',
        '**Counts.** %d compiled files: %d sit in a public repository and %d are tied to an app. %d are used by more than one app. '
        '%d apps speak of a WebAssembly engine without saying which file it is. GitHub was read on %s.'
        % (len(eng), len(held), len(used), len(shared), len(missing), data['scanned']), '',
        '**How to read it.** The fingerprint is the first eight characters of the SHA-256. "(script)" means the source gives '
        'the hash of the script the engine is packed in, not of the .wasm inside, so a (script) row and another row can be the '
        'same engine. "(its repository)" after an app means the file is in that app\'s repository but its summary does not name '
        'the file. "(worked out)" means the summary says where the engine came from and the file there was hashed; the '
        'evidence is in `tools/engine_links.tsv`. "Reports" is the version text found inside a file that no source names. "No change named" means the source names no change '
        'to EPA\'s solver; it is not a finding that there is none. A check is quoted from its source '
        'and was not rerun. What the checks mean: [WebAssembly builds against native builds](concepts/wasm-against-native-builds.md).', '']
    old = {}
    for c in data['older_copies']:
        old.setdefault((c['repo'], c['current_in'], c['replaced']), []).append('`%s`' % c['path'])
    alerts = ['- %s holds %s, a version that %s replaced in its own copy on %s.' % (repo, ', '.join(paths), cur, day)
              for (repo, cur, day), paths in old.items()]
    if behind:
        alerts.append('- OpenSWMM 6 moves daily. On %s its release branch `swmm6_rel` stood at `%s`; the "behind" figures '
                      'count its commits since each build.' % (up['date'], up['head']))
    if alerts:
        L += ['**To look at.**', ''] + alerts + ['']
    for fam in FAMILIES:
        part = [e for e in eng if e['family'] == fam]
        if not part:
            continue
        L += ['## ' + fam, '', '| Fingerprint | Engine | Built with | Repository | Apps | Check on record |', '|---|---|---|---|---|---|']
        for e in part:
            name = e['engine']
            if e['commit'] and fam == 'OpenSWMM 6':
                name += ', commit `%s`' % e['commit']
                if e['behind'] != '':
                    name += ' (%s)' % ('%d behind' % e['behind'] if isinstance(e['behind'], int) else e['behind'])
            check = cell(e['check']) + (' [%s](%s)' % (e['check_source'], source_page(e['check_source'])) if e['check_source'] else '')
            L.append('| `%s`%s | %s | %s | %s | %s | %s |' % (
                e['engine_id'], ' (script)' if e['hash_of'] == 'script' else '', cell(name), cell(e['build']),
                ', '.join(file_link(*f) for f in one_each(e['files'])),
                ', '.join(app_link(a, how) for a, how in sorted(e['apps'].items())), check))
        L.append('')
    L += ['## Apps that do not say which file they run', '',
          'Each speaks of a WebAssembly engine in its header and gives no fingerprint. A new version of the summary with '
          '`wasm_sha256:` on the engine line moves the app into the tables above.', '', '| App | Engine as the summary names it |', '|---|---|']
    L += ['| %s | %s |' % (app_link(a), cell(n)) for a, n in sorted(missing, key=lambda x: apps[x[0]]['app_name'].lower())]
    with open(PAGE, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')

    byrepo = defaultdict(list)
    for e in eng:
        for repo, h, path in e['files']:
            byrepo[repo].append((path, h, e))
    R = head('Engine repositories') + [
        'The public repositories connected to an engine: first those that hold a WebAssembly file, then those that hold engine '
        'source and no such file. Written by `tools/engines.py`; never edited by hand. The engines themselves: '
        '[WASM engine register](engine-register.md). Repositories of every other kind: '
        "[Bob's GitHub repositories](entities/bobs-github-repositories.md).", '',
        '**Counts.** %d public repositories were read on %s, default branch only, under %s. %d hold a WebAssembly engine; %d more '
        'are engine repositories by name.' % (data['repositories_read'], data['scanned'], ', '.join(OWNERS), len(byrepo),
                                              len(data['repos']) - len(byrepo)), '',
        '**What it does not see.** Private repositories, other branches, and pages that are published but not in a repository.', '',
        '## Repositories that hold a WebAssembly engine', '', '| Repository | Last push | Engine files | Apps that use them |', '|---|---|---|---|']
    for repo in sorted(byrepo, key=str.lower):
        items = sorted(byrepo[repo], key=lambda x: x[0])
        users = {}
        for _, _, e in items:
            for a, how in e['apps'].items():
                if how == 'repository' and e['own'][a] != repo.lower():
                    continue
                users[a] = how if users.get(a, 'repository') == 'repository' else users[a]
        R.append('| [%s](https://github.com/%s) | %s | %s | %s |' % (
            repo, repo, data['repos'][repo]['pushed'][:10],
            '; '.join('`%s` `%s` %s' % (p, e['engine_id'], cell(e['engine'])) for p, _, e in items),
            ', '.join(app_link(a, how) for a, how in sorted(users.items()))))
    rest = [n for n in sorted(data['repos'], key=str.lower) if n not in byrepo]
    R += ['', '## Engine repositories with no WebAssembly file', '',
          '"Builds WebAssembly" means the repository has a script or source file for it, though no compiled file is committed.', '',
          '| Repository | Last push | Builds WebAssembly |', '|---|---|---|']
    R += ['| [%s](https://github.com/%s) | %s | %s |' % (n, n, data['repos'][n]['pushed'][:10],
                                                       'yes' if data['repos'][n]['builds_wasm'] else '') for n in rest]
    if data['empty']:
        R += ['', 'Empty on GitHub at the scan: ' + ', '.join(data['empty']) + '.']
    with open(REPOS, 'w', encoding='utf-8') as f:
        f.write('\n'.join(R) + '\n')
    print('engines: %d files -> engines.csv, wiki/engine-register.md, wiki/engine-repositories.md; %d in repositories, '
          '%d tied to an app, %d shared; %d apps do not say which file' % (len(eng), len(held), len(used), len(shared), len(missing)))


def main():
    apps = load_apps()
    if '--scan' in sys.argv:
        commits = {c for r in apps.values() for c in map(commit_in, entries(r['text'])) if c}
        commits |= {r['commit'] for r in rows(NOTES) if r['commit']}
        scan(commits)
    if not os.path.exists(SCAN):
        sys.exit('engines: no tools/engine_scan.json yet; run python3 tools/engines.py --scan')
    data = json.loads(read(SCAN))
    write(apps, data, build(apps, data))


if __name__ == '__main__':
    main()
