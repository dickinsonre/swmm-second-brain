// Measure the Brain Board on Bob's SWMM App Complexity Meter (HydroCouple = 100) and write tools/board_complexity.json.
//   node tools/board_complexity.js /path/to/meter-core.js /path/to/anchor.json
// meter-core.js is the #sacm-core script of the Meter artifact; anchor.json is its DATA.anchor and DATA.anchorId.
const fs = require('fs'), path = require('path');
const [core, anchorFile] = process.argv.slice(2);
const SACM = require(path.resolve(core)), A = JSON.parse(fs.readFileSync(anchorFile, 'utf8'));
const ROOT = path.join(__dirname, '..');
const FILES = ['tools/board.py', 'tools/board_html.py', 'tools/board_figs.js', 'tools/board_template.html', 'tools/board_docx.js', 'tools/test_board.py'];
const files = FILES.map(p => ({ path: p, text: fs.readFileSync(path.join(ROOT, p), 'utf8') }));
const R = SACM.analyzeSet(files), g = SACM.grade(R.measure, A.anchor, undefined, undefined, 'soft');
const one = SACM.grade(SACM.analyzeSet([{ path: 'brain-board.html', text: fs.readFileSync(path.join(ROOT, 'build/brain-board.html'), 'utf8') }]).measure, A.anchor, undefined, undefined, 'soft');
const f1 = x => x.toFixed(1), row = k => g.rows.find(r => r.key === k), m = R.measure;
const data = JSON.parse(fs.readFileSync(path.join(ROOT, 'board.json'), 'utf8')), doc = JSON.parse(fs.readFileSync(path.join(__dirname, 'board_doc.json'), 'utf8'));
const figs = Object.keys(require('./board_figs.js')).length;
const scores = [['Score', 'Value', 'Counts behind it', 'HydroCouple'],
  ['Complexity index', f1(g.total), '6 source files, ' + m.lines + ' code lines', '100'],
  ['Size', f1(g.groups.size), m.bulk + ' tokens, ' + m.routines + ' routines', A.anchor.bulk + ' tokens, ' + A.anchor.routines + ' routines'],
  ['Structure', f1(g.groups.structure), m.branches + ' decisions; stack ' + m.stack + ', ' + m.dependencies + ' dependencies, ' + m.formats + ' formats',
    A.anchor.branches + ' decisions; ' + A.anchor.dependencies + ' dependencies, ' + A.anchor.formats + ' formats'],
  ['Test evidence', f1(g.groups.tests), m.checks + ' test markers', A.anchor.checks + ' test markers'],
  ['SWMM vocabulary', f1(g.groups.swmm), m.swmm + ' SWMM terms', A.anchor.swmm + ' SWMM terms']];
const carries = [['What the app carries', 'Count'], ['Engines', '0 (it reads files, it simulates nothing)'], ['Sources read by board.py', '4'],
  ['Lists', '5, plus Ranked'], ['Open items on ' + data.generated, String(data.counts.ranked)], ['Figures in the Doc', String(figs)],
  ['Checks in tools/test_board.py', '7']];
const sentence = `The Brain Board scores ${f1(g.total)} where HydroCouple is 100: a small program that reads a wiki, not models, so it carries no SWMM vocabulary.`;
const paras = [`Measured on ${new Date().toISOString().slice(0, 10)} with the SWMM App Complexity Meter, analyzer ${SACM.VERSION}, baseline ${A.anchorId}, on the six hand-written source files: ${FILES.join(', ')}. The shipped brain-board.html alone, with board.json and the essay packed in, scores ${f1(one.total)}.`,
  'Cautions. The index measures how much program there is, not whether it is right. The scale is logarithmic, 25 points per factor of ten. This app reads low on SWMM vocabulary by design, and its test evidence comes from one small check script. Most of its weight is data it reads, which the Meter does not count.'];
const tbl = rows => '<table class="kv">' + rows.map((r, k) => '<tr>' + r.map(c => k ? `<td>${c}</td>` : `<th>${c}</th>`).join('') + '</tr>').join('') + '</table>';
const out = { measured: new Date().toISOString().slice(0, 10), analyzer: SACM.VERSION, baseline: A.anchorId, files: FILES, index: +f1(g.total), shipped_index: +f1(one.total),
  groups: g.groups, measure: { bulk: m.bulk, branches: m.branches, routines: m.routines, checks: m.checks, lines: m.lines },
  sentence, scores, carries, paras, html: tbl(scores) + tbl(carries) + paras.map(p => `<p>${p}</p>`).join('') };
fs.writeFileSync(path.join(__dirname, 'board_complexity.json'), JSON.stringify(out, null, 1) + '\n');
console.log('index', out.index, 'shipped', out.shipped_index, JSON.stringify(g.groups));
