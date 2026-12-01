/* Figures for the Brain Board's Doc tab and its .docx. One source: the page calls these with its theme
   palette, tools/board_docx.js calls them in Node with a light palette and rasterizes the SVG.
   Every chart reads board.json; nothing is typed in. */
(function (root) {
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const svg = (w, h, body, title, P) =>
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" role="img" aria-label="${esc(title)}" style="max-width:100%;height:auto;font-family:${P.font}"><rect x="0" y="0" width="${w}" height="${h}" fill="${P.face}"/>${body}</svg>`;
  const box = (P, x, y, w, h, o = {}) =>
    `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${o.r ?? 10}" fill="${o.fill || P.field}" stroke="${o.stroke || P.line}" stroke-width="${o.sw || 1.3}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}/>`;
  const txt = (P, x, y, s, o = {}) =>
    `<text x="${x}" y="${y}" fill="${o.fill || P.ink}" font-size="${o.size || 13}" font-weight="${o.w || 400}" text-anchor="${o.anchor || 'start'}"${o.mono ? ` font-family="${P.mono}"` : ''}>${esc(s)}</text>`;
  const arrow = (P, x1, y1, x2, y2, o = {}) => {
    const a = Math.atan2(y2 - y1, x2 - x1), L = 8;
    const p1 = [x2 - L * Math.cos(a - 0.4), y2 - L * Math.sin(a - 0.4)], p2 = [x2 - L * Math.cos(a + 0.4), y2 - L * Math.sin(a + 0.4)];
    const c = o.color || P.dim;
    return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="1.6"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}/><polygon points="${x2},${y2} ${p1[0]},${p1[1]} ${p2[0]},${p2[1]}" fill="${c}"/>`;
  };

  // 1. The mechanism: the loop between Bob, the agent, the files and the page
  function mechanism(P) {
    let b = '';
    const n = [[30, 'Bob', 'says "add a task",', '"Q45 critical", "done"'], [215, 'Claude Code', 'writes tasks/*.md,', 'questions, front matter'],
      [400, 'The repository', 'files + git history', '(public, on GitHub)'], [585, 'tools/board.py', 'reads four sources,', 'writes board.json']];
    n.forEach(([x, a, l1, l2], i) => {
      b += box(P, x, 40, 160, 78, { fill: i === 0 ? P.hibg : P.field, stroke: i === 0 ? P.hi : P.line });
      b += txt(P, x + 80, 66, a, { anchor: 'middle', w: 700, size: 14, fill: i === 0 ? P.hi : P.ink });
      b += txt(P, x + 80, 87, l1, { anchor: 'middle', size: 11.5, fill: P.dim });
      b += txt(P, x + 80, 103, l2, { anchor: 'middle', size: 11.5, fill: P.dim });
      if (i < 3) b += arrow(P, x + 162, 79, x + 213, 79);
    });
    b += box(P, 400, 170, 345, 70, { fill: P.panel, stroke: P.accent });
    b += txt(P, 572, 196, 'Brain Board (one HTML file)', { anchor: 'middle', w: 700, size: 14, fill: P.accent });
    b += txt(P, 572, 217, 'tabs, idle days, stale flags, "waiting on you"', { anchor: 'middle', size: 11.5, fill: P.dim });
    b += arrow(P, 665, 120, 640, 168);
    b += `<path d="M400 205 C 200 205, 110 190, 110 122" fill="none" stroke="${P.hi}" stroke-width="1.6" stroke-dasharray="5 4"/>`;
    b += `<polygon points="110,120 105,131 115,131" fill="${P.hi}"/>`;
    b += txt(P, 150, 232, 'Bob reads the board and answers in words; the page never writes', { size: 11.5, fill: P.hi });
    return svg(775, 260, b, 'The loop: Bob talks, the agent writes files, a script reads them, the page shows them', P);
  }

  // 2. The data path: four sources into one list of items
  function dataPath(P, D) {
    const k = D.counts.by_kind;
    const src = [['tasks/*.md', 'one file per task', k.task + ' open'], ['wiki/open-questions.md', 'unticked - [ ] lines', k.question + ' open'],
      ['changed_after_review:', 'pages Bob has not reread', k.review + ' items'], ['raw/MANIFEST.csv', 'status = queued, by kind', k.ingest + ' items']];
    let b = '';
    src.forEach(([a, l, c], i) => {
      const y = 22 + i * 62;
      b += box(P, 20, y, 230, 50);
      b += txt(P, 32, y + 21, a, { w: 700, size: 12.5, mono: 1 });
      b += txt(P, 32, y + 39, l, { size: 11.5, fill: P.dim });
      b += txt(P, 240, y + 39, c, { size: 11.5, fill: P.accent, anchor: 'end', w: 600 });
      b += arrow(P, 252, y + 25, 330, 140);
    });
    b += box(P, 332, 100, 170, 80, { fill: P.panel, stroke: P.accent });
    b += txt(P, 417, 128, 'board.py', { anchor: 'middle', w: 700, size: 14, mono: 1 });
    b += txt(P, 417, 148, 'list, area, waiting_on,', { anchor: 'middle', size: 11.5, fill: P.dim });
    b += txt(P, 417, 164, 'idle days, stale, score', { anchor: 'middle', size: 11.5, fill: P.dim });
    b += arrow(P, 504, 140, 556, 140);
    const L = [['Critical path', D.counts.critical], ['Should do', D.counts.should], ['Nice to have', D.counts.nice], ['Not sorted', D.counts.unsorted], ['Done archive', D.counts.done]];
    L.forEach(([n, c], i) => {
      const y = 38 + i * 42;
      b += box(P, 558, y, 190, 32, { r: 16 });
      b += txt(P, 574, y + 21, n, { size: 12.5 });
      b += txt(P, 736, y + 21, c, { size: 12.5, anchor: 'end', w: 700, mono: 1, fill: P.accent });
    });
    return svg(770, 270, b, 'Four sources go through one script into five lists', P);
  }

  // 3. The arithmetic: how an item is ranked and when it turns red
  function scoreMath(P, D) {
    const W = D.weights;
    let b = '';
    b += txt(P, 385, 62, 'score  =  W(list)  +  40·[waits on Bob]  +  min(idle, 60)', { anchor: 'middle', size: 20, w: 600, mono: 1 });
    const tags = [[205, 'critical ' + W.critical + ', should ' + W.should + ',', 'nice ' + W.nice + ', not sorted ' + W.unsorted],
      [410, 'Bob is the bottleneck,', 'so his items rise'], [610, 'idle = today − updated,', 'in days; capped at 60']];
    tags.forEach(([x, a, c]) => {
      b += arrow(P, x, 120, x, 78, { color: P.accent });
      b += txt(P, x, 140, a, { anchor: 'middle', size: 12, fill: P.dim });
      b += txt(P, x, 156, c, { anchor: 'middle', size: 12, fill: P.dim });
    });
    b += box(P, 120, 186, 530, 48, { fill: P.warnbg, stroke: P.warn });
    b += txt(P, 385, 215, 'stale  ⇔  waits on Bob  and  idle > ' + D.stale_days + ' days  and  not done', { anchor: 'middle', size: 15, w: 600, mono: 1, fill: P.warn });
    return svg(770, 250, b, 'The ranking rule and the stale rule', P);
  }

  // 4. A real result: open items per list, split by who they wait on
  function perList(P, D) {
    const lists = ['critical', 'should', 'nice', 'unsorted'], names = { critical: 'Critical path', should: 'Should do', nice: 'Nice to have', unsorted: 'Not sorted' };
    const rows = lists.map(l => {
      const it = D.items.filter(i => i.list === l);
      return [names[l], it.filter(i => i.waiting_on === 'bob').length, it.filter(i => i.waiting_on !== 'bob').length];
    });
    const max = Math.max(...rows.map(r => r[1] + r[2]), 1), x0 = 140, w = 470;
    let b = '';
    rows.forEach(([n, bob, ag], i) => {
      const y = 30 + i * 46;
      b += txt(P, x0 - 10, y + 20, n, { anchor: 'end', size: 13 });
      const wb = w * bob / max, wa = w * ag / max;
      b += `<rect x="${x0}" y="${y + 4}" width="${wb}" height="24" fill="${P.hi}"/>`;
      b += `<rect x="${x0 + wb}" y="${y + 4}" width="${wa}" height="24" fill="${P.accent}"/>`;
      b += txt(P, x0 + wb + wa + 8, y + 21, `${bob + ag}  (${bob} on Bob)`, { size: 12, fill: P.dim, mono: 1 });
    });
    b += `<rect x="${x0}" y="218" width="12" height="12" fill="${P.hi}"/>` + txt(P, x0 + 18, 229, 'waits on Bob', { size: 12 });
    b += `<rect x="${x0 + 130}" y="218" width="12" height="12" fill="${P.accent}"/>` + txt(P, x0 + 148, 229, 'waits on the agent or nobody', { size: 12 });
    b += txt(P, 760, 229, 'board.json of ' + D.generated, { anchor: 'end', size: 11, fill: P.faint });
    return svg(770, 245, b, 'Open items per list', P);
  }

  // 5. A comparison: how long items have sat, Bob's against the agent's
  function idleCompare(P, D) {
    const bins = [[0, 3, '0–3'], [4, 7, '4–7'], [8, 14, '8–14'], [15, 21, '15–21'], [22, 9999, '22+']];
    const open = D.items.filter(i => i.list !== 'done' && i.idle !== null && i.idle !== undefined);
    const cnt = who => bins.map(([a, z]) => open.filter(i => (who === 'bob' ? i.waiting_on === 'bob' : i.waiting_on !== 'bob') && i.idle >= a && i.idle <= z).length);
    const B = cnt('bob'), A = cnt('agent'), max = Math.max(...B, ...A, 1);
    const x0 = 70, y0 = 210, H = 170, gw = 130;
    let b = `<line x1="${x0}" y1="${y0}" x2="${x0 + gw * 5}" y2="${y0}" stroke="${P.line}"/>`;
    const stx = x0 + gw * 2;
    b += `<rect x="${stx}" y="${y0 - H - 6}" width="${gw * 3}" height="${H + 6}" fill="${P.warnbg}" opacity="0.55"/>`;
    b += txt(P, stx + 8, y0 - H + 8, 'stale zone for Bob’s items (idle > ' + D.stale_days + ' days)', { size: 11.5, fill: P.warn });
    bins.forEach(([, , l], i) => {
      const x = x0 + i * gw + 25, hb = H * B[i] / max, ha = H * A[i] / max;
      b += `<rect x="${x}" y="${y0 - hb}" width="36" height="${hb}" fill="${P.hi}"/>`;
      b += `<rect x="${x + 42}" y="${y0 - ha}" width="36" height="${ha}" fill="${P.accent}"/>`;
      b += txt(P, x + 18, y0 - hb - 5, B[i], { anchor: 'middle', size: 11.5, mono: 1 });
      b += txt(P, x + 60, y0 - ha - 5, A[i], { anchor: 'middle', size: 11.5, mono: 1 });
      b += txt(P, x + 39, y0 + 18, l + ' days', { anchor: 'middle', size: 12, fill: P.dim });
    });
    b += `<rect x="${x0}" y="242" width="12" height="12" fill="${P.hi}"/>` + txt(P, x0 + 18, 253, 'waits on Bob', { size: 12 });
    b += `<rect x="${x0 + 130}" y="242" width="12" height="12" fill="${P.accent}"/>` + txt(P, x0 + 148, 253, 'waits on the agent', { size: 12 });
    b += txt(P, 740, 253, 'dated items only, board.json of ' + D.generated, { anchor: 'end', size: 11, fill: P.faint });
    return svg(770, 268, b, 'Days idle, Bob against the agent', P);
  }

  // 6. The limits: what the board can and cannot see
  function limits(P) {
    let b = '';
    b += box(P, 20, 20, 360, 210, { fill: P.okbg, stroke: P.ok });
    b += txt(P, 200, 46, 'What the board sees', { anchor: 'middle', w: 700, size: 14, fill: P.ok });
    ['Files in this repository, as last pushed', 'Dates written in front matter and questions', 'Who an item waits on, as the text says',
      'The lists Bob or the agent assigned'].forEach((s, i) => b += txt(P, 38, 80 + i * 34, '✓  ' + s, { size: 12.5 }));
    b += box(P, 395, 20, 360, 210, { fill: P.warnbg, stroke: P.warn, dash: '6 4' });
    b += txt(P, 575, 46, 'What it cannot see', { anchor: 'middle', w: 700, size: 14, fill: P.warn });
    ['Work done but not yet written down', 'Whether a date is the last real activity', 'Questions whose wording hides who must act',
      'Anything private: it reads a public repo'].forEach((s, i) => b += txt(P, 413, 80 + i * 34, '✗  ' + s, { size: 12.5 }));
    return svg(775, 250, b, 'What the board can and cannot see', P);
  }

  const FIGS = { mechanism, dataPath, scoreMath, perList, idleCompare, limits };
  if (typeof module !== 'undefined' && module.exports) module.exports = FIGS; else root.BOARD_FIGS = FIGS;
})(typeof window !== 'undefined' ? window : globalThis);
