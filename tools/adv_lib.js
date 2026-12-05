// ##v1 helper for adversarial probes: const A=require('./adv_lib.js')(csv); A.t(id,part,(modelAnswer,q,p)=>answer,'full'|'notfull'|'zero',label)
module.exports=function(csv){const P=require('./probe.js')(csv);let bad=0,n=0;
 const E={full:(a,t)=>a===t,notfull:(a,t)=>a<t,zero:(a,t)=>a===0};
 return {P,t(id,k,mk,exp,label,iters=25){let fails=0,ex='';for(let i=0;i<iters;i++){const q=P.build(id);const p=q.parts[k];const ans=mk(P.strip(p.modelAnswer),q,p);const got=P.score(q,k,ans);const [a,t]=got.split('/').map(Number);if(!E[exp](a,t)){fails++;ex=ex||got+' <- '+ans.slice(0,150)}}
  n++;if(fails){bad++;console.log('FAIL',id.slice(10),'p'+k,label,fails+'/'+iters,ex)}else console.log('ok  ',id.slice(10),'p'+k,label)},
  done(){console.log(`\n${bad} of ${n} probes failed`)}}}
