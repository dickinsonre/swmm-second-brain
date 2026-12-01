// Build build/brain-board-doc.docx from the same essay source as the Doc tab (tools/board_doc.json),
// the same figures (tools/board_figs.js, light palette, rasterized with rsvg-convert) and board.json.
//   node tools/board_docx.js
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const { Document, Packer, Paragraph, TextRun, HeadingLevel, ImageRun, ExternalHyperlink, Table, TableRow, TableCell,
  WidthType, ShadingType, AlignmentType, LevelFormat, BorderStyle } = require('docx');
const ROOT = path.join(__dirname, '..'), OUT = path.join(ROOT, 'build');
const DOC = JSON.parse(fs.readFileSync(path.join(__dirname, 'board_doc.json'), 'utf8'));
// The essay's figures use the first run's board.json (1 December 2026), so they match the essay's numbers.
const DATA = JSON.parse(fs.readFileSync(path.join(__dirname, 'board_doc_data.json'), 'utf8'));
const CX = JSON.parse(fs.readFileSync(path.join(__dirname, 'board_complexity.json'), 'utf8'));
const FIGS = require('./board_figs.js');
const P = { face: '#ffffff', ink: '#1f2937', dim: '#4b5563', faint: '#6b7280', line: '#d1d5db', field: '#f9fafb', panel: '#eff6ff',
  accent: '#2563eb', hi: '#c2410c', hibg: '#fff7ed', warn: '#991b1b', warnbg: '#fef2f2', ok: '#166534', okbg: '#f0fdf4',
  font: 'Liberation Sans, Arial, sans-serif', mono: 'Liberation Mono, Courier New, monospace' };
fs.mkdirSync(OUT, { recursive: true });
DATA.items.forEach(i => { i.idleNow = i.idle; });

function png(name) {
  const svg = FIGS[name](P, DATA), w = +svg.match(/viewBox="0 0 (\d+) (\d+)"/)[1], h = +svg.match(/viewBox="0 0 (\d+) (\d+)"/)[2];
  const f = path.join(OUT, 'fig-' + name);
  fs.writeFileSync(f + '.svg', svg);
  execFileSync('rsvg-convert', ['-w', String(w * 2), '-o', f + '.png', f + '.svg']);
  const W = 620;
  return new ImageRun({ type: 'png', data: fs.readFileSync(f + '.png'), transformation: { width: W, height: Math.round(W * h / w) } });
}
function runs(s, o = {}) {
  return String(s).split(/(`[^`]+`)/).filter(Boolean).map(t => t.startsWith('`')
    ? new TextRun({ text: t.slice(1, -1), font: 'Liberation Mono', size: 20, ...o })
    : new TextRun({ text: t, ...o }));
}
const para = (s, o = {}) => new Paragraph({ children: runs(s, o.run || {}), spacing: { after: 140 }, ...(o.p || {}) });
const head = (s, l = HeadingLevel.HEADING_1) => new Paragraph({ heading: l, children: [new TextRun(s)], spacing: { before: 280, after: 80 } });
const one = s => new Paragraph({ children: [new TextRun({ text: s, italics: true, color: '4B5563' })], spacing: { after: 140 } });
const figure = (name, cap) => [new Paragraph({ children: [png(name)], alignment: AlignmentType.CENTER, spacing: { before: 120 } }),
  new Paragraph({ children: [new TextRun({ text: cap, italics: true, size: 19, color: '4B5563' })], spacing: { after: 200 } })];
const border = { style: BorderStyle.SINGLE, size: 4, color: 'D1D5DB' };
function table(rows, widths) {
  return new Table({ columnWidths: widths, width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA },
    rows: rows.map((r, k) => new TableRow({ children: r.map((c, j) => new TableCell({ width: { size: widths[j], type: WidthType.DXA },
      borders: { top: border, bottom: border, left: border, right: border },
      shading: k === 0 ? { type: ShadingType.CLEAR, color: 'auto', fill: 'EFF6FF' } : undefined,
      children: [new Paragraph({ children: [new TextRun({ text: String(c), bold: k === 0, size: 20 })] })] })) })) });
}

const S = DOC.summaries, img = S.one_page_image, kids = [];
kids.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun(DOC.title)] }));
kids.push(para(DOC.byline, { run: { color: '6B7280', size: 20 } }));
kids.push(head('What is unique about this app'), para(DOC.unique));
kids.push(head('In one sentence', HeadingLevel.HEADING_2), para(S.one_sentence));
kids.push(head('In one paragraph', HeadingLevel.HEADING_2), para(S.one_paragraph));
kids.push(head(DOC.questions.length + ' questions to answer before you read on', HeadingLevel.HEADING_2));
kids.push(one('Try to answer each before reading on; working out an answer yourself helps you remember it. The answers are at the end.'));
DOC.questions.forEach(q => kids.push(new Paragraph({ numbering: { reference: 'qTop', level: 0 }, children: runs(q.q), spacing: { after: 80 } })));
kids.push(head('In one page', HeadingLevel.HEADING_2));
S.one_page.forEach((p, k) => { kids.push(para(p)); if (k === img.after) kids.push(...figure(img.figure, img.caption)); });
DOC.sections.forEach(s => { kids.push(head(s.h), one(s.s)); s.p.forEach(p => kids.push(para(p))); if (s.fig) kids.push(...figure(s.fig, s.cap)); });
kids.push(head('Related topics'), one("Five of Bob's other apps that ask the same question another way or take the next step."));
DOC.related.forEach(r => kids.push(new Paragraph({ bullet: { level: 0 }, spacing: { after: 80 }, children: [
  new ExternalHyperlink({ link: r.url, children: [new TextRun({ text: r.name, style: 'Hyperlink' })] }),
  new TextRun(': ' + r.why + ' ' + r.url)] })));
kids.push(head('AI use'), one('Claude wrote the code, the figures and this essay; Bob asked for it and chose to keep it public.'), para(DOC.ai_use));
kids.push(head('Answers to the opening questions'), one('Each answer rests on the numbers above.'));
DOC.questions.forEach(q => kids.push(new Paragraph({ spacing: { after: 140 }, children: [...runs(q.q, { bold: true }), new TextRun(' '), ...runs(q.a)] })));
kids.push(head('How complex is this app'), one(CX.sentence));
kids.push(table(CX.scores, [2600, 2000, 2200, 2560]));
kids.push(new Paragraph({ spacing: { after: 120 } }));
kids.push(table(CX.carries, [4680, 4680]));
CX.paras.forEach(p => kids.push(para(p)));

const doc = new Document({
  styles: { default: { document: { run: { font: 'Liberation Serif', size: 23 } } },
    paragraphStyles: [{ id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', run: { font: 'Liberation Sans', size: 30, bold: true, color: '1E3A5F' } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', run: { font: 'Liberation Sans', size: 25, bold: true, color: '1E3A5F' } },
      { id: 'Title', name: 'Title', basedOn: 'Normal', run: { font: 'Liberation Sans', size: 40, bold: true, color: '1E3A5F' } }] },
  numbering: { config: [{ reference: 'qTop', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1300, bottom: 1300, left: 1440, right: 1440 } } }, children: kids }]
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(path.join(OUT, 'brain-board-doc.docx'), b); console.log('wrote build/brain-board-doc.docx', b.length, 'bytes'); });
