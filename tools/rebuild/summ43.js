const fs=require('fs'),load=require('../harness.js');const h=load('../../scripts');
const rows=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const g={};rows.forEach(r=>(g[r.id]=g[r.id]||[]).push(r));
for(const id in g){const params=g[id][0].params?JSON.parse(g[id][0].params):{};const q=h.win.genericBuilder({id,type:'x',params,parts:g[id].map(r=>Object.assign({},r))});
 let tot=0;const d=q.parts.map(p=>{const t=p.marks?(p.marks.cap||p.marks.length):0;tot+=t;return t+(p.answerType==='imageChoice'?'i':p.answerType==='table'?'t':'')});console.log(id,tot,d.join(','));
 q.parts.forEach((p,i)=>{if(p.answerType==='imageChoice'){const o=p.imageOptions;console.log('   p'+i,'opts',o.length,new Set(o).size,'ci',p.correctImageIndex,String(o[0]).slice(0,30))}})}
