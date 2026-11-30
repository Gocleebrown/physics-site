// ##v1
// Usage: node check_staging.js <staging.csv> [renderDir]
// staging.csv = CSV export of the `staging` tab (40 columns, header row first).
// Runs every question through the REAL builder + marking, 200 random versions each.
// Checks: builds; no null/undefined/NaN/${ in text; model answer scores full; blank and "Yes"
// score 0; the numbers printed in the question alone score 0; imageChoice has 4 distinct options
// and a valid correct index. If renderDir is given, one version of every imageChoice question is
// written there as PNG montages (needs rsvg-convert + ImageMagick) so a human can look at them.
// Exit code 1 if any check fails. Failures that are "test-answer coincidence" show as small counts.
const fs = require('fs'), path = require('path'), cp = require('child_process');
const load = require('./harness.js');
const h = load(path.join(__dirname, '..', 'scripts'));
const csv = fs.readFileSync(process.argv[2], 'utf8');
function parseCsv(t) { const rows = []; let r = [], f = '', q = false;
  for (let i = 0; i < t.length; i++) { const c = t[i];
    if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true; else if (c === ',') { r.push(f); f = ''; }
    else if (c === '\n') { r.push(f); rows.push(r); r = []; f = ''; } else if (c !== '\r') f += c; }
  if (f || r.length) { r.push(f); rows.push(r); } return rows; }
const rows = parseCsv(csv); const H = rows[0];
const all = rows.slice(1).filter(r => r[1]).map((r, i) => Object.assign(Object.fromEntries(H.map((k, j) => [k, r[j] || ''])), { _r: i + 2 }));
const strip = s => String(s || '').replace(/<[^>]+>/g, '').replace(/&times;/g, '×').replace(/&nbsp;/g, ' ');
let problems = 0; const say = m => { problems++; console.log('  PROBLEM', m); };
const dec = s => s && s.startsWith('data:image/svg+xml') ? decodeURIComponent(s.split(',', 2)[1] + (s.split(',').slice(2).join(','))) : s;
for (const id of [...new Set(all.map(r => r.id))]) {
  const g = all.filter(r => r.id === id).sort((a, b) => a.partIndex - b.partIndex);
  const params = JSON.parse((g.find(r => r.params) || {}).params || '{}');
  console.log('==', id, g.length, 'parts'); const seen = {};
  for (let it = 0; it < 200; it++) {
    let q; try { q = h.win.genericBuilder({ id, type: 'x', params, parts: g.map(r => Object.assign({}, r)) }); } catch (e) { say('build error: ' + e.message); break; }
    q.parts.forEach((p, k) => {
      const tag = 'part ' + k; const once = (key, msg) => { if (!seen[key]) { seen[key] = 1; say(tag + ' ' + msg); } };
      for (const f of ['text', 'partText', 'explanation', 'modelAnswer']) if (typeof p[f] === 'string' && /\bnull\b|undefined|NaN|\$\{/.test(p[f])) once(f + 'null', f + ' contains null/undefined/NaN/${');
      if (!p.marks) return; const tot = p.marks.length;
      if (p.imageOptions || p.answerType === 'imageChoice') { const o = p.imageOptions || []; if (o.length !== 4) once('n4', 'imageChoice has ' + o.length + ' options'); else if (new Set(o).size !== 4) once('dup', 'imageChoice options not all different'); if (!(p.correctImageIndex >= 0 && p.correctImageIndex < 4)) once('ci', 'bad correctImageIndex');
        if (it === 0 && process.argv[3]) { fs.mkdirSync(process.argv[3], { recursive: true }); o.forEach((s, i) => fs.writeFileSync(path.join(process.argv[3], `${id}_p${k}_opt${i}${i === p.correctImageIndex ? '_CORRECT' : ''}.svg`), dec(s))); } return; }
      const sc = ans => { const m = JSON.parse(JSON.stringify(p.marks)).map(y => Object.assign(y, { awarded: false })); h.win.currentParts = q.parts; h.win.applyCieMarking(m, ans); return m.filter(y => y.awarded).length; };
      const full = sc(strip(p.modelAnswer)); if (full !== tot) once('model', `model answer scores ${full}/${tot}`);
      if (sc('') !== 0) once('blank', 'blank answer scores'); if (sc('Yes') !== 0) once('yes', '"Yes" scores');
      const nums = (strip(p.text || p.partText).match(/\d+\.?\d*/g) || []).join(' '); if (sc(nums) > 0) { seen.num = (seen.num || 0) + 1; if (seen.num === 1) console.log('  note (coincidence, check if frequent): printed numbers alone score at ' + tag + ': ' + nums.slice(0, 50)); }
    });
  }
  if (seen.num > 3) say('printed numbers alone score in ' + seen.num + ' of 200 versions');
}
console.log(problems ? `\n${problems} problem(s) found` : '\nall checks passed'); process.exit(problems ? 1 : 0);
