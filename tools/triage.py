#!/usr/bin/env python3
"""Rank queued raw files by what ingesting them would add (standard library).

  python3 tools/triage.py                 top 25 queued files
  python3 tools/triage.py -n 60           top 60
  python3 tools/triage.py --csv out.csv   every queued file, to a CSV

For each queued file in raw/MANIFEST.csv:
  Q     open questions in wiki/open-questions.md that name the file, or share at least three,
        and at least a fifth, of their rare words with the file (rare: on five
        wiki pages or fewer and in fifteen raw files or fewer)
  new   words used twice or more in the file, on no wiki page and in eight raw
        files or fewer (or holding a digit or underscore): new names, codes,
        programs and places
  near  the ingested source page whose words overlap most with the file, and
        the overlap (cosine of tf-idf, 0 to 1); high means a likely restatement
  nums  numbers with a unit (ft, cfs, m3/s, %, models, runs, ...): files that
        report runs and comparisons, which CLAUDE.md puts first in a theme

score = 3*Q + min(new, 20)/2 + min(nums per 1,000 words, 40)/4 - 10*near
Files over 15,000 words are listed separately: they are read a chapter at a
time (CLAUDE.md, Long documents).

The score picks a batch to read; it is not a verdict. Read the whole file
before ingesting it (CLAUDE.md, Ingest step 2).
"""
import csv, math, os, re, sys
from collections import Counter
from common import ROOT, RAW, WIKI, read, walk, rel, front_matter

args = sys.argv[1:]
n = 25
if '-n' in args:
    i = args.index('-n'); n = int(args[i + 1]); del args[i:i + 2]
out_csv = None
if '--csv' in args:
    i = args.index('--csv'); out_csv = args[i + 1]; del args[i:i + 2]

STOP = set('''about above after again against also among another because been before being below between
both cannot could does doing down during each even every from further have having here into itself just
like made make many more most much must only other over same should since some such than that their them
then there these they this those through under until upon very were what when where which while will
with within without would your yours what shall also each into onto than that this from have will been
used uses using user users file files page pages model models wiki source sources raw also
http https www com org html linkedin dickinson robert bob swmm'''.split())

URL = re.compile(r'https?://\S+|\((?:\.\./)?(?:sources|concepts|entities)/[^)]*\)|<[^>]{1,200}>')
tok = lambda s: [w for w in re.findall(r'[a-z][a-z0-9_]{3,}', URL.sub(' ', s.lower())) if w not in STOP]
UNIT = re.compile(r'\b\d[\d,]*(?:\.\d+)?\s*(?:cfs|cms|m3/s|m³/s|l/s|lps|mgd|gpm|ft|feet|mm|cm|in|inches|m|km|'
                  r'%|percent|s|sec|seconds|min|minutes|h|hr|hours|days|acres|ha|models|runs|nodes|links|'
                  r'junctions|conduits|decks|theorems|lines|cards|values)\b', re.I)


def body_of(path):
    fm, body = front_matter(read(path))
    return fm, body


# Wiki vocabulary and document frequency
wiki = walk(WIKI, ('.md',))
wiki_tokens = {}
df = Counter()
for p in wiki:
    t = set(tok(body_of(p)[1]))
    wiki_tokens[p] = t
    df.update(t)
vocab = set(df)
N = len(wiki)

# Ingested source pages, as tf-idf vectors, for the restatement check
def vec(words):
    c = Counter(words)
    v = {w: (1 + math.log(f)) * math.log(1 + N / (1 + df.get(w, 0))) for w, f in c.items()}
    norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
    return {w: x / norm for w, x in v.items()}

src = {}
for p in walk(os.path.join(WIKI, 'sources'), ('.md',)):
    fm, body = body_of(p)
    m = re.match(r'(S\d+)', os.path.basename(p))
    if m:
        src[m.group(1)] = (rel(p), vec(tok(body)))

# How many raw files use each word: a word absent from the wiki but common in
# raw/ is ordinary English, not a new subject.
raw_df = Counter()
for p in walk(RAW, ('.md', '.txt', '.json')):
    raw_df.update(set(tok(read(p))))
is_new = lambda w, c: c >= 2 and w not in vocab and not w.isdigit() and (
    raw_df[w] <= 8 or re.search(r'[0-9_]', w))
LONG = 15000  # words; CLAUDE.md reads these a chapter at a time

# Open questions and their rare words
oq = read(os.path.join(WIKI, 'open-questions.md'))
questions = []
for line in oq.split('\n'):
    m = re.match(r'^- \[ \] (Q\d+)\b(.*)$', line)
    if not m:
        continue
    words = {w for w in tok(re.sub(r'\[S\d+\]', ' ', m.group(2)))
             if df.get(w, 0) <= 5 and raw_df[w] <= 15 and not w.isdigit()}
    questions.append((m.group(1), words, line))

# Queued files
rows = []
with open(os.path.join(RAW, 'MANIFEST.csv'), newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if r.get('status') != 'queued':
            continue
        path = os.path.join(ROOT, r['path'])
        if not os.path.exists(path):
            continue
        fm, body = body_of(path)
        words = tok(body)
        ws = set(words)
        qhits = [q for q, rare, line in questions
                 if r['path'].split('/', 1)[-1] in line
                 or (len(rare & ws) >= 3 and len(rare & ws) >= 0.2 * len(rare))]
        cnt = Counter(words)
        new = sorted((w for w, c in cnt.items() if is_new(w, c)), key=lambda w: (-cnt[w], w))
        v = vec(words)
        best, near = '', 0.0
        for sid, (sp, sv) in src.items():
            s = sum(x * sv.get(w, 0.0) for w, x in v.items())
            if s > near:
                best, near = sid, s
        nums = len(UNIT.findall(body))
        nw = max(len(words), 1)
        density = 1000.0 * nums / nw  # numbers with units per 1,000 words
        score = 3 * len(qhits) + min(len(new), 20) / 2 + min(density, 40) / 4 - 10 * near
        long_doc = int(r.get('words') or 0) > LONG
        rows.append(dict(score=round(score, 2), path=r['path'], kind=r.get('kind', ''), date=r.get('date', ''),
                         words=r.get('words', ''), title=r.get('title', '')[:90], q=' '.join(qhits),
                         new=' '.join(new[:6]), n_new=len(new), near=best, overlap=round(near, 2), nums=nums,
                         long=long_doc))

rows.sort(key=lambda d: -d['score'])
if out_csv:
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print('wrote %d rows to %s' % (len(rows), out_csv))
short = [d for d in rows if not d['long']]
long_ = [d for d in rows if d['long']]
print('%d queued files (%d long documents listed last); %d open questions'
      % (len(rows), len(long_), len(questions)))
for d in short[:n]:
    print('%6.2f  %s  [%s, %s, %s words]' % (d['score'], d['path'], d['kind'], d['date'], d['words']))
    print('        Q: %s | new (%d): %s | near %s %.2f | nums %d' % (
        d['q'] or '-', d['n_new'], d['new'] or '-', d['near'] or '-', d['overlap'], d['nums']))
if long_:
    print('-- long documents (over %d words), to be read a chapter at a time --' % LONG)
    for d in long_:
        print('%6.2f  %s  [%s words] Q: %s' % (d['score'], d['path'], d['words'], d['q'] or '-'))
