#!/usr/bin/env python3
"""Read the OpenSWMM full-text export, which is kept OUTSIDE this repository.

Bob's choice (23 December 2026): the export holds the full text of other people's
forum posts as well as his own, so the CSV stays off the public repository and the
wiki gets digests with links to openswmm.org. raw/openswmm/full-text-export-2026-11-05.held-out.md
records the file's size, SHA-256 and counts; this tool checks the file against it.

Give the CSV with --file PATH or the environment variable OPENSWMM_CSV.

  stats                       counts for the whole file, and the check against the stub
  list [--year 1997] [--to 1997] [--tag N] [--unread] [--started]
                              one line per thread: id, date, posts, Bob's posts, characters, title
  show ID [ID ...]            the full text of threads, for the agent to read before a digest
  grep PATTERN [--bob]        threads whose posts match a regular expression (ids and counts only)

--unread leaves out threads already listed in `read:` on the export's source page.
--tag N keeps threads carrying problem N of raw/openswmm/top25-forum-problems.json.
Nothing here writes into the repository. Standard library only.
"""
import argparse, collections, csv, hashlib, json, os, re, sys
from common import ROOT, WIKI, read, front_matter, walk

STUB = os.path.join(ROOT, 'raw', 'openswmm', 'full-text-export-2026-11-05.held-out.md')
TOP25 = os.path.join(ROOT, 'raw', 'openswmm', 'top25-forum-problems.json')
EMPTY = 'page shows no posts'


def load(path):
    csv.field_size_limit(10 ** 9)                    # 41 posts run past Excel's 32,767-character cell
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    threads = collections.OrderedDict()
    for r in rows:
        threads.setdefault(r['thread_id'], []).append(r)
    return rows, threads


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def stub_value(key):
    if not os.path.exists(STUB):
        return ''
    fm, _ = front_matter(read(STUB))
    return str(fm.get(key, '')).strip()


def read_ids():
    """Thread ids listed in `read:` on the source page whose raw: is the stub."""
    ids = set()
    for p in walk(os.path.join(WIKI, 'sources'), ('.md',)):
        text = read(p)
        fm, _ = front_matter(text)
        if fm.get('raw', '').endswith('held-out.md') and 'openswmm' in fm.get('raw', ''):
            m = re.search(r'^read:\s*\[(.*?)\]\s*$', text, re.M | re.S)
            if m:
                ids.update(re.findall(r'\d+', m.group(1)))
    return ids


def is_bob(r):
    return r['is_robert_dickinson'] == 'Yes'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['stats', 'list', 'show', 'grep'])
    ap.add_argument('args', nargs='*')
    ap.add_argument('--file', default=os.environ.get('OPENSWMM_CSV', ''))
    ap.add_argument('--year'); ap.add_argument('--to'); ap.add_argument('--tag', type=int)
    ap.add_argument('--unread', action='store_true'); ap.add_argument('--started', action='store_true')
    ap.add_argument('--bob', action='store_true')
    a = ap.parse_args()
    if not a.file or not os.path.exists(a.file):
        sys.exit('The export is not in this repository. Give it with --file PATH or OPENSWMM_CSV=PATH.')
    want, got = stub_value('sha256'), sha(a.file)
    if want and want != got:
        print('NOTE: this file is not the one the stub records.\n  stub %s\n  file %s' % (want, got), file=sys.stderr)
    rows, threads = load(a.file)

    if a.cmd == 'stats':
        bob = [r for r in rows if is_bob(r)]
        empty = [k for k, v in threads.items() if EMPTY in v[0]['post_text']]
        years = collections.Counter(v[0]['thread_date'][:4] for v in threads.values())
        print('bytes %d\nsha256 %s%s' % (os.path.getsize(a.file), got, '' if not want else ('  (matches the stub)' if want == got else '  (DIFFERS from the stub)')))
        print('rows %d\nthreads %d\nthreads with no posts on the page %d' % (len(rows), len(threads), len(empty)))
        print('posts %d\nBob\'s posts %d\nother people\'s posts %d' % (len(rows) - len(empty), len(bob), len(rows) - len(empty) - len(bob)))
        print('characters of post text %d\ncharacters in Bob\'s posts %d' % (sum(len(r['post_text']) for r in rows), sum(len(r['post_text']) for r in bob)))
        print('posts over 32,767 characters %d' % sum(len(r['post_text']) > 32767 for r in rows))
        print('threads Bob started %d' % sum(v[0]['my_role_in_thread'] == 'Started thread' for v in threads.values()))
        print('first thread date %s\nlast thread date %s' % (min(v[0]['thread_date'] for v in threads.values()), max(v[0]['thread_date'] for v in threads.values())))
        print('threads by year ' + ' '.join('%s:%d' % kv for kv in sorted(years.items())))
        done = read_ids()
        print('threads read in full so far %d of %d' % (len(done & set(threads)), len(threads)))
        return

    tags = json.load(open(TOP25, encoding='utf-8'))['tags_by_topic_id'] if os.path.exists(TOP25) else {}
    done = read_ids() if a.unread else set()

    if a.cmd == 'list':
        n = chars = 0
        for k, v in threads.items():
            y = v[0]['thread_date'][:4]
            if a.year and y < a.year: continue
            if (a.to or a.year) and y > (a.to or a.year): continue
            if a.tag and a.tag not in tags.get(k, []): continue
            if a.unread and k in done: continue
            if a.started and v[0]['my_role_in_thread'] != 'Started thread': continue
            c = sum(len(p['post_text']) for p in v)
            n += 1; chars += c
            print('%6s %s posts %3d bob %2d chars %7d tags %-10s %s' % (k, v[0]['thread_date'], len(v), sum(map(is_bob, v)), c, ','.join(map(str, tags.get(k, []))), v[0]['thread_title'][:70]))
        print('%d threads, %d characters' % (n, chars))
    elif a.cmd == 'show':
        for k in a.args:
            v = threads.get(k)
            if not v:
                print('no thread %s' % k); continue
            print('=' * 100)
            print('THREAD %s | %s | %s | %s | %s' % (k, v[0]['thread_date'], v[0]['thread_title'], v[0]['thread_url'], v[0]['my_role_in_thread']))
            for p in v:
                print('--- post %s | %s%s | %s' % (p['post_number'], p['author'], ' (BOB)' if is_bob(p) else '', p['post_type']))
                print(p['post_text'].strip())
    else:
        if not a.args:
            sys.exit('grep needs a pattern')
        rx = re.compile(a.args[0], re.I)
        n = 0
        for k, v in threads.items():
            hits = sum(1 for p in v if (is_bob(p) or not a.bob) and rx.search(p['post_text']))
            if hits:
                n += 1
                print('%6s %s hits %2d of %2d posts  %s' % (k, v[0]['thread_date'], hits, len(v), v[0]['thread_title'][:70]))
        print('%d threads' % n)


if __name__ == '__main__':
    main()
