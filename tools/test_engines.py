#!/usr/bin/env python3
"""Checks for tools/engines.py. Run: python3 tools/test_engines.py  (standard library only, no network)."""
import base64, csv, gzip, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engines
from common import ROOT, read

ROWS = list(csv.DictReader(open(os.path.join(ROOT, 'engines.csv'), encoding='utf-8')))
BY_ID = {r['engine_id']: r for r in ROWS}
APPS = list(csv.DictReader(open(os.path.join(ROOT, 'apps.csv'), encoding='utf-8')))
SCAN = read(os.path.join(ROOT, 'tools', 'engine_scan.json'))


def test_one_row_per_file():
    assert len(BY_ID) == len(ROWS)
    assert all(r['sha256'].startswith(r['engine_id']) for r in ROWS)


def test_every_wasm_hash_on_an_engine_line_is_in_the_register():
    for a in APPS:
        for h in re.findall(r'wasm_sha256: "?([0-9a-f]{8})', read(os.path.join(ROOT, a['current_summary']))):
            assert h in BY_ID and a['app_id'] + ' (' in BY_ID[h]['apps'], (a['app_id'], h)


def test_every_scanned_file_is_in_the_register():
    found = set(re.findall(r'"sha256": "([0-9a-f]{64})"', SCAN))
    assert found and found <= {r['sha256'] for r in ROWS}


def test_both_pages_name_every_engine_they_should():
    page = read(os.path.join(ROOT, 'wiki', 'engine-register.md'))
    repos = read(os.path.join(ROOT, 'wiki', 'engine-repositories.md'))
    for r in ROWS:
        assert '`%s`' % r['engine_id'] in page, r['engine_id']
        if r['files']:
            assert '`%s`' % r['engine_id'] in repos, r['engine_id']


def test_engines_are_found_inside_a_page():
    wasm = b'\0asm\1\0\0\0' + bytes(range(256)) * 20
    noisy = wasm + os.urandom(5000)
    page = b'"%s" "%s" "%s"' % tuple(map(base64.b64encode, (wasm, gzip.compress(noisy), os.urandom(5000))))
    assert engines.packed(page) == [wasm, noisy]


def test_checks_name_their_source():
    assert all(r['check_source'] for r in ROWS if r['check'])


if __name__ == '__main__':
    tests = [f for n, f in sorted(globals().items()) if n.startswith('test_')]
    for f in tests:
        f()
        print('ok', f.__name__)
    print('%d passed' % len(tests))
