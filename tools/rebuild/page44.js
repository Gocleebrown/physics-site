// ##v1 write one built version of every question as an HTML page.  node page44.js <rows.json> <out.html> [overrides]
const fs = require('fs'), path = require('path');
const h = require('../harness.js')(path.join(__dirname, '..', '..', 'scripts'));
const rows = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const over = process.argv[4] ? JSON.parse(process.argv[4]) : {};
let out = '<meta charset="utf-8"><body style="font-family:Arial;width:760px;margin:10px">';
for (const id of [...new Set(rows.map(r => r.id))]) {
  const g = rows.filter(r => r.id === id);
  const params = Object.assign(JSON.parse(g[0].params || '{}'), over[id] || {});
  const q = h.win.genericBuilder({ id, type: 'x', params, parts: g.map(r => Object.assign({}, r)) });
  out += `<h3>${id}: ${q.mainText}</h3>`;
  for (const p of q.parts) {
    out += `<div style="margin:12px 0">${p.partText}</div>`;
    if (p.imageOptions) out += '<div>' + p.imageOptions.map((s, i) => `<img src="${s}" style="width:180px;border:${i === p.correctImageIndex ? '3px solid green' : '1px solid #ccc'}">`).join('') + '</div>';
    out += `<div style="color:#055;font-size:12px">[${p.marks.cap || p.marks.length}] ${p.modelAnswer}<br><i>${p.explanation}</i></div>`;
  }
}
fs.writeFileSync(process.argv[3], out);
