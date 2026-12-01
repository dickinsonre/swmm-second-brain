#!/usr/bin/env python3
"""Build the Brain Board's data: board.json at the repository root.

    python3 tools/board.py                 # writes board.json
    python3 tools/board.py --today 2026-12-01
    python3 tools/board.py --html          # also writes build/brain-board.html and build/brain-board-artifact.html

Four places feed the board, and nothing is typed twice:
  tasks/*.md                 tasks the agent files when Bob asks (front matter: list, area, waiting_on, ...)
  wiki/open-questions.md     every unticked question; those that name Bob wait on him
  wiki/ pages                pages with changed_after_review wait on Bob's read
  raw/MANIFEST.csv           queued sources, one ingest item per kind
Run it after every ingest, query, lint or task change. Standard library only.
"""
import csv, datetime, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, RAW, WIKI, read, front_matter, walk, rel, wiki_pages

TASKS = os.path.join(ROOT, 'tasks')
LISTS = ['critical', 'should', 'nice', 'unsorted', 'done']
WEIGHT = {'critical': 300, 'should': 200, 'nice': 100, 'unsorted': 50, 'done': 0}
STALE_DAYS = 7
MONTHS = {m: i + 1 for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July',
                                          'August', 'September', 'October', 'November', 'December'])}
BOB = re.compile(r"\bBob to\b|\bfrom Bob\b|\bBob's (say|read|call|decision|answer|word)|waits? for (his|Bob)|"
                 r"\bif Bob (remembers|likes|wants)|\bBob (should|must|needs to) ")


def iso(d):
    return d.isoformat()


def dates_in(text):
    out = [datetime.date.fromisoformat(x) for x in re.findall(r'\b(20\d\d-\d\d-\d\d)\b', text)]
    for d, m, y in re.findall(r'\b(\d{1,2}) (%s) (20\d\d)\b' % '|'.join(MONTHS), text):
        out.append(datetime.date(int(y), MONTHS[m], int(d)))
    for m, d, y in re.findall(r'\b(\d{1,2})/(\d{1,2})/(20\d\d)\b', text):
        out.append(datetime.date(int(y), int(m), int(d)))
    return out


def plain(md):
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', md)
    s = re.sub(r'[*`_]{1,2}', '', s)
    return re.sub(r'\s+', ' ', s).strip()


def first_sentence(s, n=150):
    m = re.match(r'(.+?[.?!])(\s|$)', s)
    t = m.group(1) if m else s
    return t if len(t) <= n else t[:n - 1].rsplit(' ', 1)[0] + '…'


def item(**k):
    k.setdefault('links', [])
    k.setdefault('body', '')
    return k


def load_tasks():
    out = []
    for p in walk(TASKS, ('.md',)):
        if os.path.basename(p).upper() == 'README.MD':
            continue
        fm, body = front_matter(read(p))
        lst = fm.get('list', 'unsorted')
        if lst not in LISTS:
            lst = 'unsorted'
        links = fm.get('links') or []
        if isinstance(links, str):
            links = [links] if links else []
        tid = os.path.basename(p).split('-')[0]
        out.append(item(id=tid, kind='task', title=fm.get('title', tid), list=lst, area=fm.get('area', 'Not sorted'),
                        added=fm.get('added', ''), updated=fm.get('updated') or fm.get('added', ''),
                        waiting_on=fm.get('waiting_on', 'none'), question=fm.get('question', ''),
                        done=fm.get('done', ''), links=[rel(p)] + links, body=body.strip()))
    return out


def load_questions():
    out, section = [], ''
    for line in front_matter(read(os.path.join(WIKI, 'open-questions.md')))[1].split('\n'):
        if line.startswith('## '):
            section = line[3:].strip()
        m = re.match(r'^- \[( |x)\] (Q\d+) \(([\d-]+)\):\s*(.*)$', line)
        if not m or m.group(1) == 'x':
            continue
        text = plain(m.group(4))
        found = datetime.date.fromisoformat(m.group(3))
        last = max([found] + [d for d in dates_in(text) if d >= found])
        out.append(item(id=m.group(2), kind='question', title='%s: %s' % (m.group(2), first_sentence(text)),
                        list='unsorted', area='Open questions: ' + section, added=iso(found), updated=iso(last),
                        waiting_on='bob' if BOB.search(text) else 'agent', links=['wiki/open-questions.md'],
                        body=text))
    return out


def load_reviews():
    out = []
    for p in wiki_pages():
        fm, _ = front_matter(read(p))
        c = fm.get('changed_after_review')
        if not c:
            continue
        ds = dates_in(c)
        out.append(item(id='R:' + os.path.splitext(os.path.basename(p))[0], kind='review',
                        title='Read what changed on "%s"' % fm.get('title', rel(p)), list='should', area='Review',
                        added=iso(min(ds)) if ds else '', updated=iso(max(ds)) if ds else '', waiting_on='bob',
                        links=[rel(p)], body=plain(c)))
    unread = [rel(p) for p in wiki_pages() if front_matter(read(p))[0].get('reviewed') == 'no']
    if unread:
        out.append(item(id='R:unread', kind='review', title='Read the %d wiki pages you have never reviewed' % len(unread),
                        list='nice', area='Review', added='', updated='', waiting_on='bob', links=unread[:12],
                        body='Pages with reviewed: no. ' + ', '.join(unread)))
    return out


def load_ingest():
    rows = list(csv.DictReader(open(os.path.join(RAW, 'MANIFEST.csv'), encoding='utf-8')))
    kinds = {}
    for r in rows:
        if r['status'] == 'queued':
            kinds.setdefault(r['kind'], []).append(r)
    out = []
    for k, rs in sorted(kinds.items(), key=lambda kv: -len(kv[1])):
        out.append(item(id='I:' + k, kind='ingest', title='Ingest the %d queued %s source%s' % (len(rs), k, '' if len(rs) == 1 else 's'),
                        list='nice', area='Ingest backlog', added='', updated='', waiting_on='agent',
                        links=['raw/MANIFEST.csv', 'raw/' + k], body='Say "ingest the next batch" to start. Queued: ' +
                        '; '.join(r['title'] or os.path.basename(r['path']) for r in rs[:8]) + ('; …' if len(rs) > 8 else '')))
    status = {}
    for r in rows:
        status[r['status']] = status.get(r['status'], 0) + 1
    return out, status


def build(today):
    tasks = load_tasks()
    carried = {t['question'] for t in tasks if t.get('question')}
    qs = [q for q in load_questions() if q['id'] not in carried]
    reviews = load_reviews()
    ingest, status = load_ingest()
    items = tasks + qs + reviews + ingest
    for it in items:
        d = it['updated'] or it['added']
        it['idle'] = (today - datetime.date.fromisoformat(d)).days if d else None
        it['stale'] = bool(it['list'] != 'done' and it['waiting_on'] == 'bob' and it['idle'] is not None and it['idle'] > STALE_DAYS)
        it['score'] = 0 if it['list'] == 'done' else (WEIGHT[it['list']] + (40 if it['waiting_on'] == 'bob' else 0) +
                                                      min(it['idle'] or 0, 60))
    counts = {l: sum(1 for i in items if i['list'] == l) for l in LISTS}
    counts['ranked'] = sum(1 for i in items if i['list'] != 'done')
    counts['waiting_bob'] = sum(1 for i in items if i['list'] != 'done' and i['waiting_on'] == 'bob')
    counts['stale'] = sum(1 for i in items if i['stale'])
    counts['by_kind'] = {k: sum(1 for i in items if i['kind'] == k and i['list'] != 'done') for k in ('task', 'question', 'review', 'ingest')}
    counts['manifest'] = status
    return {'generated': iso(today), 'repo': 'https://github.com/dickinsonre/swmm-second-brain', 'stale_days': STALE_DAYS,
            'weights': WEIGHT, 'lists': LISTS, 'counts': counts, 'items': items}


def main():
    a = sys.argv[1:]
    today = datetime.date.fromisoformat(a[a.index('--today') + 1]) if '--today' in a else datetime.date.today()
    data = build(today)
    with open(os.path.join(ROOT, 'board.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write('\n')
    c = data['counts']
    print('board.json: %d open (critical %d, should %d, nice %d, not sorted %d), done %d; waiting on Bob %d, stale %d' %
          (c['ranked'], c['critical'], c['should'], c['nice'], c['unsorted'], c['done'], c['waiting_bob'], c['stale']))
    if '--html' in a:
        import board_html
        board_html.write(data)


if __name__ == '__main__':
    main()
