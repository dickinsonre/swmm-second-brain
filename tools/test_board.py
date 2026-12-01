#!/usr/bin/env python3
"""Checks for tools/board.py. Run: python3 tools/test_board.py  (standard library only)."""
import datetime, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import board
from common import ROOT, read

D = board.build(datetime.date(2026, 12, 1))
I, C = D['items'], D['counts']


def test_lists_add_up():
    assert sum(C[l] for l in board.LISTS) == len(I)
    assert C['ranked'] == len(I) - C['done']


def test_every_unticked_question_is_on_the_board_once():
    text = read(os.path.join(ROOT, 'wiki', 'open-questions.md'))
    open_q = set(re.findall(r'^- \[ \] (Q\d+) ', text, re.M))
    # A done task may carry a question its work settled; only open tasks must carry open questions.
    carried = {i['question'] for i in I if i['kind'] == 'task' and i.get('question') and i['list'] != 'done'}
    shown = {i['id'] for i in I if i['kind'] == 'question'}
    assert shown == open_q - carried
    assert carried <= open_q


def test_stale_rule():
    for i in I:
        want = i['list'] != 'done' and i['waiting_on'] == 'bob' and i['idle'] is not None and i['idle'] > board.STALE_DAYS
        assert i['stale'] == want, i['id']


def test_score_rule():
    for i in I:
        if i['list'] == 'done':
            assert i['score'] == 0
        else:
            assert i['score'] == board.WEIGHT[i['list']] + (40 if i['waiting_on'] == 'bob' else 0) + min(i['idle'] or 0, 60)


def test_ids_unique_and_waiting_on_known():
    assert len({i['id'] for i in I}) == len(I)
    assert {i['waiting_on'] for i in I} <= {'bob', 'agent', 'none'}


def test_dates_parse():
    assert board.dates_in('Added 16 November 2026, then 2026-11-19 and 12/1/2026') == [
        datetime.date(2026, 11, 19), datetime.date(2026, 11, 16), datetime.date(2026, 12, 1)]


def test_bob_wording():
    assert board.BOB.search('Bob to decide whether the other 67 get run.')
    assert board.BOB.search('One line from Bob would settle the wording.')
    assert not board.BOB.search('Bob says Lew Rossman added the slot.')


if __name__ == '__main__':
    n = 0
    for k, f in list(globals().items()):
        if k.startswith('test_'):
            f(); n += 1
    print('%d checks passed' % n)
