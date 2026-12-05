// ##v1  Student-simulation tests for 9702_s25_p42.   node t_s25p42.js <scriptsDir> <rows.json> [loads]
// Uses the REAL builder + applyCieMarking. Each question has a spec in t_s25p42_spec.js:
//   spec[id][partIndex] = { full:[v=>text,..], zero:[..], notfull:[..], paper:{params}, paperFull:[..] }
// v = the computed values (params + G) of the version that was just built.
const fs = require('fs'), path = require('path');
const load = require('../harness.js');
const h = load(process.argv[2]);
h.run("var __orig=computeValues; var __last=null; computeValues=function(p,f){const r=__orig(p,f); __last=Object.assign({},p,r); return r;}");
const rows = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const LOADS = +process.argv[4] || 200;
const spec = require('./t_s25p42_spec.js');
const only = process.argv[5];
const groups = {}; rows.forEach(r => (groups[r.id] = groups[r.id] || []).push(r));
const clean = s => String(s).replace(/<sup>(.*?)<\/sup>/g, '^$1').replace(/<sub>(.*?)<\/sub>/g, '$1').replace(/<br\s*\/?>/g, ' ').replace(/<[^>]+>/g, '').replace(/&times;/g, '×');
const fails = {}; let checks = 0;
const note = (k, msg) => { fails[k] = fails[k] || { n: 0, ex: msg }; fails[k].n++; };
function build(id, paramsOverride) {
  const g = groups[id]; const params = Object.assign({}, g[0].params ? JSON.parse(g[0].params) : {}, paramsOverride || {});
  const q = h.win.genericBuilder({ id, type: 'x', params, parts: g.map(r => Object.assign({}, r)) });
  const v = h.run('__last'); return { q, v, sorted: g.slice().sort((a, b) => +a.partIndex - +b.partIndex) };
}
const score = (q, i, txt) => { const p = q.parts[i]; p.marks.forEach(m => m.awarded = false); h.win.currentParts = q.parts; h.win.applyCieMarking(p.marks, txt);
  const tot = p.marks.cap || p.marks.length; return [Math.min(p.marks.filter(m => m.awarded).length, tot), tot]; };
for (const id in spec) {
  if (!groups[id] || (only && id !== only)) continue;
  for (let it = 0; it < LOADS; it++) {
    const { q, v, sorted } = build(id);
    sorted.forEach((row, i) => {
      const s = spec[id][+row.partIndex]; if (!s) return;
      const key = id + ' pi' + row.partIndex;
      const p = q.parts[i];
      if (p.answerType !== 'imageChoice') {
        const [f, t] = score(q, i, clean(p.modelAnswer)); checks++; if (f !== t) note(key + ' MODEL', 'model answer scores ' + f + '/' + t + ' :: ' + clean(p.modelAnswer).slice(0, 160));
        for (const x of ['', 'Yes', 'I do not know']) { checks++; if (score(q, i, x)[0] !== 0) note(key + ' BLANK', JSON.stringify(x)); }
      }
      (s.full || []).forEach((fn, k) => { const a = fn(v); checks++; const [f, t] = score(q, i, a); if (f !== t) note(key + ' FULL#' + k, f + '/' + t + ' :: ' + a); });
      (s.zero || []).forEach((fn, k) => { const a = fn(v); checks++; const [f] = score(q, i, a); if (f !== 0) note(key + ' ZERO#' + k, f + ' :: ' + a); });
      (s.notfull || []).forEach((fn, k) => { const a = fn(v); checks++; const [f, t] = score(q, i, a); if (f === t) note(key + ' NOTFULL#' + k, f + '/' + t + ' :: ' + a); });
      (s.max || []).forEach((m, k) => { const a = m[0](v); checks++; const [f] = score(q, i, a); if (f > m[1]) note(key + ' MAX#' + k, f + ' > ' + m[1] + ' :: ' + a); });
    });
  }
  // paper values (all parameters fixed to the real paper's numbers)
  for (const pi in spec[id]) { const s = spec[id][pi]; if (!s.paperFull) continue;
    const fixed = {}; for (const k in s.paper) fixed[k] = [s.paper[k], s.paper[k]];
    const { q, v, sorted } = build(id, fixed); const i = sorted.findIndex(r => +r.partIndex === +pi);
    s.paperFull.forEach((a, k) => { checks++; const [f, t] = score(q, i, a); if (f !== t) note(id + ' pi' + pi + ' PAPER#' + k, f + '/' + t + ' :: ' + a); });
  }
}
console.log('checks', checks, 'failing kinds', Object.keys(fails).length);
for (const k in fails) console.log(' ', k, 'x' + fails[k].n, fails[k].ex);
process.exit(Object.keys(fails).length ? 1 : 0);
