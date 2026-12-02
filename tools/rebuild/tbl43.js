const fs=require('fs');const load=require('../harness.js');const h=load('../../scripts');
const rows=JSON.parse(fs.readFileSync(process.argv[2],'utf8')).filter(r=>r.id==='9702_w25_p43_q6');
let bad=0,leak=0;const seen={};
for(let it=0;it<200;it++){
 const q=h.win.genericBuilder({id:'9702_w25_p43_q6',type:'x',params:JSON.parse(rows[0].params||'{}'),parts:rows.map(r=>Object.assign({},r))});
 const p=q.parts[0];const K=p.tableCellKeywords,A=p.tableCellAnswers;
 if(it===0)console.log(JSON.stringify(p.tableRowLabels),JSON.stringify(p.tableColLabels),JSON.stringify(A));
 K.forEach((rw,r)=>rw.forEach((kw,c)=>{
  if(!h.win.matchesKeywordGroups(kw,String(A[r][c]))){bad++;seen['ok'+r+c]=A[r][c]}
  K.forEach((rw2,r2)=>rw2.forEach((kw2,c2)=>{ if((r2!==r||c2!==c)&&String(A[r2][c2])!==String(A[r][c])&&h.win.matchesKeywordGroups(kw,String(A[r2][c2]))){leak++;seen['lk'+r+c+'<-'+r2+c2]=A[r2][c2]+' vs '+A[r][c]}}));
  for(const w of ['','0','1','yes','2','10'])if(w&&h.win.matchesKeywordGroups(kw,w)){leak++;seen['w'+r+c+w]=w}
 }));
}
console.log('bad',bad,'leak',leak,JSON.stringify(seen).slice(0,800));
