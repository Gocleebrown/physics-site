// ##v1  Student-simulation tests for 9702_w25_p44 (real builder + applyCieMarking).  node t44.js <rows.json> [loads]
// full = MS-style / typed answers that must score full marks; at = [text, exact score]; max = [text, highest allowed score].
const fs = require('fs'), path = require('path');
const h = require('../harness.js')(path.join(__dirname, '..', '..', 'scripts'));
h.run("var __orig=computeValues; var __last=null; computeValues=function(p,f){const r=__orig(p,f); __last=Object.assign({},p,r); return r;}");
const rows = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const LOADS = +process.argv[3] || 200;
const spec = require('./t44_spec.js');
const fails = {}; let checks = 0; const note = (k, m) => { fails[k] = fails[k] || { n: 0, ex: m }; fails[k].n++; };
for (const id of [...new Set(rows.map(r => r.id))]) {
  const g = rows.filter(r => r.id === id);
  for (let it = 0; it < LOADS; it++) {
    const q = h.win.genericBuilder({ id, type: 'x', params: JSON.parse(g[0].params || '{}'), parts: g.map(r => Object.assign({}, r)) });
    const v = h.run('__last') || {};
    q.parts.forEach((p, i) => {
      const key = id.slice(-3) + ' pi' + i; const all = JSON.stringify([p.partText, p.modelAnswer, p.explanation, p.imageOptions || '']);
      if (/\bundefined\b|NaN|\$\{|=>|function\s*\(|\bnull\b/.test(decodeURIComponent(all.replace(/%(?![0-9A-F]{2})/g, '%25')))) note(key + ' TEXT', (decodeURIComponent(all.replace(/%(?![0-9A-F]{2})/g, '%25')).match(/.{40}(\bundefined\b|NaN|\$\{|=>|function\s*\(|\bnull\b).{40}/)||['?'])[0]);
      p.marks.forEach(m => (m.keywords || []).forEach(gr => { if (!gr.length || gr.some(e => e === '' || /\$\{/.test(e))) note(key + ' KW', 'empty keyword'); }));
      if (p.answerType === 'imageChoice') return;
      const sc = t => { p.marks.forEach(m => m.awarded = false); h.win.currentParts = q.parts; h.win.applyCieMarking(p.marks, t); const tot = p.marks.cap || p.marks.length; return [Math.min(tot, p.marks.filter(m => m.awarded).length), tot]; };
      for (const x of ['', 'Yes', 'I do not know']) { checks++; if (sc(x)[0]) note(key + ' BLANK', x); }
      const s = (spec[id.split('_').pop()] || {})[i]; if (!s) { note(key + ' NOSPEC', 'no spec'); return; }
      (s.full || []).forEach((f, k) => { const a = f(v); checks++; const [x, t] = sc(a); if (x !== t) note(key + ' FULL#' + k, x + '/' + t + ' :: ' + a); });
      (s.at || []).forEach((f, k) => { const a = f[0](v); checks++; const [x] = sc(a); if (x !== f[1]) note(key + ' AT#' + k, x + ' not ' + f[1] + ' :: ' + a); });
      (s.max || []).forEach((f, k) => { const a = f[0](v); checks++; const [x] = sc(a); if (x > f[1]) note(key + ' MAX#' + k, x + ' > ' + f[1] + ' :: ' + a); });
    });
  }
}
console.log('checks', checks, 'failing kinds', Object.keys(fails).length);
for (const k in fails) console.log(' ', k, 'x' + fails[k].n, fails[k].ex);
process.exit(Object.keys(fails).length ? 1 : 0);
