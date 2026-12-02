const fs=require('fs'),load=require('../harness.js');const h=load('../../scripts');
const rows=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const N=+process.argv[3]||50;
const g={};rows.forEach(r=>(g[r.id]=g[r.id]||[]).push(r));
const clean=s=>String(s).replace(/<sup>(.*?)<\/sup>/g,'^$1').replace(/<sub>(.*?)<\/sub>/g,'$1').replace(/<br\s*\/?>/g,' ').replace(/<[^>]+>/g,'').replace(/&times;/g,'×');
const bad={};const note=(k,m)=>{bad[k]=bad[k]||{n:0,m};bad[k].n++};
for(const id in g){const params=g[id][0].params?JSON.parse(g[id][0].params):{};
 for(let it=0;it<N;it++){let q;try{q=h.win.genericBuilder({id,type:'x',params,parts:g[id].map(r=>Object.assign({},r))});}catch(e){note(id+' BUILD',e.message);break}
  q.parts.forEach((p,i)=>{for(const f of['text','partText','explanation','modelAnswer','mainText'])if(typeof p[f]==='string'&&/\bnull\b|undefined|NaN|\$\{|=>/.test(p[f]))note(id+' p'+i+' '+f,p[f].slice(0,120));
   if(!p.marks||p.answerType==='imageChoice'||p.answerType==='table')return;
   const sc=a=>{const m=p.marks.map(x=>Object.assign(x,{awarded:false}));h.win.currentParts=q.parts;h.win.applyCieMarking(p.marks,a);return Math.min(p.marks.filter(x=>x.awarded).length,p.marks.cap||p.marks.length)};
   const tot=p.marks.cap||p.marks.length;const f=sc(clean(p.modelAnswer));if(f!==tot)note(id+' p'+i+' MODEL '+f+'/'+tot,clean(p.modelAnswer).slice(0,200));
   if(sc('')||sc('Yes'))note(id+' p'+i+' BLANK','')})}}
console.log(Object.keys(bad).length?'':'smoke ok');for(const k in bad)console.log(k,'x'+bad[k].n,bad[k].m);
