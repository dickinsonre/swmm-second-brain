"""Write build/brain-board.html: the page template with board.json, the essay, the figures, the complexity box
and the technical summary inlined, so the single file works offline and on Netlify. Called by board.py --html."""
import base64, json, os, shutil
from common import ROOT, read

OUT = os.path.join(ROOT, 'build')
T = os.path.dirname(os.path.abspath(__file__))


def js(obj):
    return json.dumps(obj, ensure_ascii=False).replace('</', '<\\/')


def write(data):
    os.makedirs(OUT, exist_ok=True)
    doc = json.loads(read(os.path.join(T, 'board_doc.json')))
    cxp = os.path.join(T, 'board_complexity.json')
    cx = json.loads(read(cxp)) if os.path.exists(cxp) else {
        'sentence': 'Not yet measured.', 'html': '<p>Run node tools/board_complexity.js with the Meter core to measure it.</p>'}
    page = read(os.path.join(T, 'board_template.html'))
    for k, v in (('/*__DATA__*/', js(data)), ('/*__DOC__*/', js(doc)), ('/*__COMPLEXITY__*/', js(cx)),
                 ('/*__APPMD__*/', read(os.path.join(T, 'board_app.md')).replace('</', '<\\/')),
                 ('/*__FIGS__*/', read(os.path.join(T, 'board_figs.js'))),
                 ('/*__SNAP__*/', js(json.loads(read(os.path.join(T, 'board_doc_data.json'))))),
                 ('/*__DOCX__*/', base64.b64encode(open(os.path.join(OUT, 'brain-board-doc.docx'), 'rb').read()).decode())):
        assert k in page, k
        page = page.replace(k, v)
    out = os.path.join(OUT, 'brain-board.html')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(page)
    shutil.copy(os.path.join(T, 'board_app.md'), os.path.join(OUT, 'brain-board.md'))
    print('wrote %s (%.0f KB) and build/brain-board.md' % (os.path.relpath(out, ROOT), len(page.encode()) / 1024))
