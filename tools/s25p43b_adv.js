// ##v1 adversarial probes for 9702_s25_p43 part 2 (Q4-Q7), built by /tmp/s25p43b/build_s25p43b.py
const A=require('./adv_lib.js')(process.argv[2]||'/tmp/s25p43b/new2.csv');const t=A.t;
const Q=n=>'9702_s25_p43_q'+n;
// blank / bluff answers must score zero on every part
for(const [n,k,lbl] of [[4,0,'4a(i)'],[4,1,'4a(ii)'],[4,2,'4b(i)'],[4,3,'4b(ii)'],[4,4,'4b(iii)'],[4,5,'4b(iv)'],[5,0,'5a(i)'],[5,1,'5a(ii)'],[5,2,'5b(i)'],[5,3,'5b(ii)'],[5,4,'5b(iii)'],[6,0,'6a(i)'],[6,1,'6a(ii)'],[6,2,'6b(i)'],[6,3,'6b(ii)'],[6,5,'6b(iv)'],[6,6,'6c'],[7,0,'7a'],[7,1,'7b(i)'],[7,4,'7c(i)'],[7,5,'7c(ii)']]){
 t(Q(n),k,()=>'','zero',lbl+' blank');t(Q(n),k,()=>'Yes','zero',lbl+' Yes');t(Q(n),k,()=>'I do not know','zero',lbl+' idk');}
// ---- Q4
t(Q(4),0,m=>m,'full','4a(i) model');
t(Q(4),0,()=>'the sum of the potential energy and the kinetic energy of the particles, which is the total energy of their random motion','full','4a(i) MS both');
t(Q(4),0,()=>'the sum of the kinetic energy and potential energy of the molecules','notfull','4a(i) KE+PE only');
t(Q(4),0,()=>'the total energy of the random motion of the particles','notfull','4a(i) random only');
t(Q(4),0,()=>'the heat energy stored in the system','zero','4a(i) heat');
t(Q(4),0,()=>'the kinetic energy of the particles moving in an ordered way','notfull','4a(i) ordered');
t(Q(4),1,m=>m,'full','4a(ii) model');
t(Q(4),1,()=>'the potential energy of an ideal gas is zero so internal energy is the kinetic energy. The kinetic energy is proportional to the thermodynamic temperature','full','4a(ii) MS');
t(Q(4),1,()=>'there is no potential energy so the internal energy is just the kinetic energy of the molecules','notfull','4a(ii) first half only');
t(Q(4),1,()=>'the kinetic energy of the molecules is directly proportional to the temperature','notfull','4a(ii) second half only');
t(Q(4),1,()=>'the potential energy is large so the internal energy is inversely proportional to the temperature','zero','4a(ii) wrong');
const n1=m=>m.match(/\+(\d)U/)[1], n2=m=>m.match(/−(\d)U/)[1];
t(Q(4),2,m=>m,'full','4b(i) model');
for(const f of [n=>n+'U',n=>'+'+n+'U',n=>'U × '+n,n=>n+'×U',n=>n+' U',n=>'Delta U = '+n+'U',n=>n+'u',n=>'increase = '+n+'*U',n=>'U x '+n,n=>'U+'+(n-1)+'U'])
 t(Q(4),2,m=>f(+n1(m)),'full','4b(i) form '+f(2));
for(const f of [n=>(+n+1)+'U',n=>(n-1)+'U',n=>'-'+n+'U',n=>n+'T',n=>n+'',n=>n+'W',n=>'U',n=>n+'U − W',n=>n+'/U'])
 t(Q(4),2,m=>f(+n1(m)),'zero','4b(i) wrong '+f(2));
t(Q(4),3,m=>m,'full','4b(ii) model');
for(const a of ['0','zero','0 J','none','no work is done','nil','W = 0','the work done is zero']) t(Q(4),3,()=>a,'full','4b(ii) '+a);
for(const a of ['W','U','not zero','the work done is not zero','non-zero','-W','2U','10','T']) t(Q(4),3,()=>a,'zero','4b(ii) wrong '+a);
t(Q(4),4,m=>m,'full','4b(iii) model');
for(const f of [n=>'-'+n+'U',n=>'−'+n+'U',n=>'–'+n+'U',n=>'- '+n+' U',n=>'-U × '+n,n=>'U×(-'+n+')',n=>'ΔU = -'+n+'U'])
 t(Q(4),4,m=>f(+n2(m)),'full','4b(iii) form '+f(1));
for(const f of [n=>n+'U',n=>'+'+n+'U',n=>'-'+(+n+1)+'U',n=>'-'+n,n=>'-'+n+'W',n=>'−U−W',n=>'0'])
 t(Q(4),4,m=>f(+n2(m)),'zero','4b(iii) wrong '+f(1));
const q4=m=>{const x=m.match(/= (\d)U − W; cooling: thermal energy supplied = −(\d)U/);return [x[1],x[2]]};
t(Q(4),5,m=>m,'full','4b(iv) model');
for(const f of [(a,b)=>`(a) ${a}U − W (b) −${b}U`,(a,b)=>`(a) = ${a}U - W; (b) = -${b}U`,(a,b)=>`compression: -W + ${a}U, cooling: -${b}U`,(a,b)=>`${a}U − W and −${b}U`,(a,b)=>`Q = ${a}U - W then Q = -${b}U`,(a,b)=>`(a) ${a}U-W\n(b) -${b}U`,(a,b)=>`(a) ${a} U − W, (b) − ${b} U`])
 t(Q(4),5,m=>f(...q4(m)),'full','4b(iv) form '+f(2,1).slice(0,22));
for(const f of [(a,b)=>`(a) ${a}U + W (b) −${b}U`,(a,b)=>`(a) ${a}U − W (b) ${b}U`,(a,b)=>`(a) ${a}U (b) −${b}U`,(a,b)=>`(a) W − ${a}U (b) −${b}U`,(a,b)=>`(a) ${a}U − W`,(a,b)=>`(b) −${b}U`,(a,b)=>`(a) ${a}U − W (b) −W`,(a,b)=>`U and W`,(a,b)=>`(a) ${a}U − W (b) 0`])
 t(Q(4),5,m=>f(...q4(m)),'notfull','4b(iv) wrong '+f(2,1).slice(0,22));
// ---- Q5
const val=(m,re)=>+m.match(re)[1];
t(Q(5),0,m=>m,'full','5a(i) model');
for(const f of [a=>a+' m',a=>'amplitude = '+a,a=>'A = '+a+' m',a=>(+a).toFixed(2),a=>(+a).toFixed(2)+' m']) t(Q(5),0,m=>f(val(m,/= ([\d.]+) m$/)),'full','5a(i) form');
for(const f of [a=>2*a,a=>a+0.3,a=>a/2,a=>a*3]) t(Q(5),0,m=>String(f(val(m,/= ([\d.]+) m$/))),'zero','5a(i) wrong');
t(Q(5),0,(m,q)=>val(q.parts[2].modelAnswer,/= ([\d.]+) m/)+' m','zero','5a(i) gave equilibrium position');
t(Q(5),1,m=>m,'full','5a(ii) model');
for(const a of ['simple harmonic motion','SHM','the oscillations are SHM','acceleration is proportional to the displacement and in the opposite direction']) t(Q(5),1,()=>a,'full','5a(ii) '+a.slice(0,25));
for(const a of ['not simple harmonic','the motion is not SHM','damped','periodic','the acceleration is not proportional to the displacement','it is a straight line','harmonic']) t(Q(5),1,()=>a,'zero','5a(ii) wrong '+a.slice(0,25));
t(Q(5),2,m=>m,'full','5b(i) model');
for(const f of [a=>a+' m',a=>'h = '+a,a=>(+a).toFixed(2),a=>'equilibrium at '+a+' m']) t(Q(5),2,m=>f(val(m,/= ([\d.]+) m$/)),'full','5b(i) form');
for(const f of [a=>a+0.4,a=>a-0.3,a=>a*2,a=>a+0.8]) t(Q(5),2,m=>String(+f(val(m,/= ([\d.]+) m$/)).toFixed(2)),'zero','5b(i) wrong');
t(Q(5),3,m=>m,'full','5b(ii) model');
for(const f of [a=>a+' J',a=>'E = '+a+' J',a=>a*1.02,a=>a*0.98]) t(Q(5),3,m=>String(f(val(m,/= ([\d.]+) J$/))),'full','5b(ii) form');
for(const f of [a=>a*1.1,a=>a*0.9,a=>a*2,a=>a/2]) t(Q(5),3,m=>String(+f(val(m,/= ([\d.]+) J$/)).toPrecision(3)),'zero','5b(ii) wrong');
t(Q(5),4,m=>m,'full','5b(iii) model');
for(const f of [a=>a+' m s-1',a=>'v = '+a+' m/s',a=>a*1.03,a=>a*0.97]) t(Q(5),4,m=>String(f(val(m,/= ([\d.]+) m s⁻¹$/))),'full','5b(iii) form');
for(const f of [a=>a*1.1,a=>a*0.9,a=>a*2,a=>a/2]) t(Q(5),4,m=>String(+f(val(m,/= ([\d.]+) m s⁻¹$/)).toPrecision(3)),'zero','5b(iii) wrong');
t(Q(5),4,m=>'amax = '+m.match(/= ([\d.]+) \/ /)[1],'zero','5b(iii) gave a not v');
t(Q(5),4,m=>'omega = '+m.match(/so ω = ([\d.]+) rad/)[1]+' rad/s','zero','5b(iii) gave omega');
// ---- Q6
t(Q(6),0,m=>m,'full','6a(i) model');
for(const a of ['changing a.c. into d.c.','conversion of alternating current to direct current','converts ac to dc using diodes','AC to DC','turning alternating current into current in one direction only']) t(Q(6),0,()=>a,'full','6a(i) '+a.slice(0,22));
for(const a of ['d.c. to a.c.','conversion of direct current to alternating current','smoothing','making the current bigger','changing voltage','a.c.']) t(Q(6),0,()=>a,'zero','6a(i) wrong '+a.slice(0,22));
t(Q(6),1,m=>m,'full','6a(ii) model');
for(const a of ['to smooth the output','reduces the ripple on the output voltage','smoothing the p.d.','to even out the variation in V','keeps the output steady']) t(Q(6),1,()=>a,'full','6a(ii) '+a.slice(0,22));
for(const a of ['to rectify the voltage','to convert a.c. to d.c.','to block d.c.','to step up the voltage','to store charge','to amplify']) t(Q(6),1,()=>a,'zero','6a(ii) wrong '+a.slice(0,22));
t(Q(6),2,m=>m,'full','6b(i) model');
const AB=m=>[m.match(/A = (\d+) V/)[1],m.match(/= ([\d.]+) rad/)[1]];
for(const f of [(a,b)=>`A = ${a} V, B = ${b} rad s-1`,(a,b)=>`A=${a}V B=${b}`,(a,b)=>`${a} volts and ${b} rad/s`,(a,b)=>`A = ${a} V; B = ${(2*Math.PI/(+b/2/Math.PI*1)).toFixed(0)}`.replace(/B = .*/,'B = '+b),(a,b)=>`A = ${a} V, B = 2π/${(2*Math.PI/+b*1000).toFixed(0)} ms = ${Math.round(+b)}`])
 t(Q(6),2,m=>f(...AB(m)),'full','6b(i) form');
for(const f of [(a,b)=>`A = ${a}, B = ${b}`,(a,b)=>`A = ${a} V`,(a,b)=>`B = ${b} rad s-1`,(a,b)=>`A = ${2*a} V, B = ${b}`,(a,b)=>`A = ${a} V, B = ${b/10}`,(a,b)=>`A = ${a} V, B = 2π/T`,(a,b)=>`A = ${+a-2} V, B = ${(+b*1.5).toFixed(0)}`])
 t(Q(6),2,m=>f(...AB(m)),'notfull','6b(i) wrong');
t(Q(6),3,m=>m,'full','6b(ii) model');
for(const a of ['full-wave','full wave rectification','it is full wave','both half-cycles are used (full-wave)']) t(Q(6),3,()=>a,'full','6b(ii) '+a.slice(0,20));
for(const a of ['half-wave','half wave rectification','it is not full wave','bridge','centre-tapped','it is half wave rather than full wave']) t(Q(6),3,()=>a,'zero','6b(ii) wrong '+a.slice(0,20));
const TAU=m=>+m.match(/= ([\d.]+) s$/)[1];
t(Q(6),5,m=>m,'full','6b(iv) model');
for(const f of [a=>'τ = '+a+' s',a=>a,a=>(a*1.04)+' s',a=>(a*0.96)+' s',a=>'time constant = '+(a*1000)+' × 10⁻³ s',a=>'tau = '+a.toExponential(1)+' s']) t(Q(6),5,m=>f(TAU(m)),'full','6b(iv) form');
for(const f of [a=>a*1000+' ms',a=>a*2+' s',a=>a/2+' s',a=>a*1.2+' s',a=>a*0.8+' s',a=>'τ = RC']) t(Q(6),5,m=>String(f(TAU(m))),'notfull','6b(iv) wrong');
for(const f of [a=>a*1000+' ms',a=>a*2+' s',a=>a/2+' s',a=>a*1.3+' s',a=>a*0.7+' s']) t(Q(6),5,m=>String(f(TAU(m))),'zero','6b(iv) wrong value');
t(Q(6),5,()=>'V = V0 exp(-t/τ)','notfull','6b(iv) formula only');
t(Q(6),6,m=>m,'full','6c model');
const RR=m=>+m.match(/= ([\d.]+) Ω$/)[1];
for(const f of [a=>'R = '+a+' Ω',a=>a+' ohms',a=>a*1.05,a=>a*0.95]) t(Q(6),6,m=>String(f(RR(m))),'full','6c form');
for(const f of [a=>a*1.3,a=>a*0.7,a=>a*10,a=>a/10,a=>a*1000]) t(Q(6),6,m=>String(f(RR(m))),'notfull','6c wrong');
t(Q(6),6,()=>'R = τ / C','notfull','6c formula only');
// ---- Q7
t(Q(7),0,m=>m,'full','7a model');
for(const a of ['the force per unit length per unit current on a wire perpendicular to the field','force per unit length per unit current, at right angles to the field']) t(Q(7),0,()=>a,'full','7a '+a.slice(0,20));
for(const a of ['the force per unit length on a wire carrying unit current','force per unit length per ampere']) t(Q(7),0,()=>a,'notfull','7a two points -> 1 mark');
for(const a of ['the flux per unit area','force per unit length','magnetic flux per unit area perpendicular to the field','the strength of the magnetic field','force on a charge']) t(Q(7),0,()=>a,'zero','7a wrong '+a.slice(0,20));
t(Q(7),1,m=>m,'full','7b(i) model');
for(const a of ['F = BQv','BQv','F = QvB','F = Bqv','F = BQv sin 90','F = B Q v sinθ','F = v Q B']) t(Q(7),1,()=>a,'full','7b(i) '+a);
for(const a of ['F = mv²/r','F = BQ','F = mBv','F = Bv','F = Q/v','F = B/Qv','F = BIL']) t(Q(7),1,()=>a,'zero','7b(i) wrong '+a);
t(Q(7),4,m=>m,'full','7c(i) model');
const ED=m=>m.match(/applied vertically (\w+)/)[1];
t(Q(7),4,m=>'An electric field is applied vertically '+ED(m)+'. The electric force on the particle is in the opposite direction to the magnetic force and equal in magnitude so the resultant force is zero.','full','7c(i) MS-style');
t(Q(7),4,m=>'electric field '+ED(m)+', its force opposes the magnetic force and the forces are equal','full','7c(i) short');
t(Q(7),4,m=>'electric field vertically '+ED(m),'notfull','7c(i) direction only');
t(Q(7),4,m=>'electric field vertically '+(ED(m)==='downwards'?'upwards':'downwards')+'; forces are opposite and equal','notfull','7c(i) wrong direction');
t(Q(7),4,()=>'the electric force is opposite to the magnetic force','notfull','7c(i) opposite only');
t(Q(7),4,()=>'the forces are equal in magnitude so no resultant force','notfull','7c(i) equal only');
t(Q(7),4,()=>'use a bigger magnetic field so the particle curves more','zero','7c(i) wrong');
t(Q(7),4,()=>'apply a charged plate','zero','7c(i) plate');
t(Q(7),5,m=>m,'full','7c(ii) model');
for(const a of ['EQ = BQv so v = E/B','v = E/B','BQv = EQ, v = E ÷ B','v = E / B','E = Bv','qE = qvB, v = E/B','v=E/B']) t(Q(7),5,()=>a,'full','7c(ii) '+a);
for(const a of ['v = B/E','v = EB','v = E − B','v = E + B','v = E/B²','v = Q E/B','v = BE/Q']) t(Q(7),5,()=>a,'zero','7c(ii) wrong '+a);
t(Q(7),5,()=>'EQ = BQv','notfull','7c(ii) equation only');
A.done();
