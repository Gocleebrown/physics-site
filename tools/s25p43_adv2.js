// ##v1 second round for 9702_s25_p43: typed variants of MS-style answers must score full; more reversals/units
const A=require('./adv_lib.js')(process.argv[2]||'/tmp/s25p43/new.csv');const t=A.t;
const Q=n=>'9702_s25_p43_q'+n;
const SUP={'⁻':'-','⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9'};
const conv=s=>s.replace(/ ?× ?10([⁻⁰¹²³⁴-⁹]+)/g,(m,e)=>'e'+[...e].map(c=>SUP[c]).join(''));
const conv2=s=>s.replace(/ ?× ?10([⁻⁰¹²³⁴-⁹]+)/g,(m,e)=>'x10^'+[...e].map(c=>SUP[c]).join(''));
const conv3=s=>s.replace(/ ?× ?10([⁻⁰¹²³⁴-⁹]+)/g,(m,e)=>'×10^'+[...e].map(c=>SUP[c]).join(''));
for(const [nm,f] of [['e',conv],['x10^',conv2],['×10^',conv3]]){
 t(Q(1),1,m=>f(m),'full','1b(i) typed '+nm);
 t(Q(1),2,m=>f(m),'full','1b(ii) typed '+nm);
 t(Q(2),2,m=>f(m).replace('π','pi'),'full','2b(ii) typed '+nm);
 t(Q(2),3,m=>f(m),'full','2c(i) typed '+nm);
 t(Q(2),4,m=>f(m).replace(/π/g,'pi'),'full','2c(ii) typed '+nm);
 t(Q(3),2,m=>f(m),'full','3c typed '+nm);
 t(Q(8),1,m=>f(m),'full','8b typed '+nm);
 t(Q(8),6,m=>f(m).replace('½','1/2'),'full','8d(iv) typed '+nm);
 t(Q(8),7,m=>f(m),'full','8d(v) typed '+nm);
 t(Q(9),2,m=>f(m),'full','9c(i) typed '+nm);
 t(Q(10),2,m=>f(m).replace(/Δλ\/λ/,'dlambda/lambda'),'full','10b(ii) typed '+nm);
 t(Q(10),4,m=>f(m).replace(/H₀/g,'H0'),'full','10c typed '+nm);
}
// more wrong answers
t(Q(1),2,m=>m.replace(/J kg⁻¹/,'J'),'notfull','1b(ii) unit J only');
t(Q(1),2,m=>m.replace(/J kg⁻¹/,'W'),'notfull','1b(ii) unit W');
t(Q(2),3,m=>m.replace(/m s⁻¹/,'m'),'full','2c(i) unit not required');
t(Q(2),6,()=>'the electron is repelled by the other electron so the force is less and the speed is lower','full','2d(ii) repelled');
t(Q(2),6,()=>'the other electron attracts it so the force is less and the speed is lower','full','2d(ii) loose wording still earns (no veto)');
t(Q(3),1,()=>'there is no change in volume when a substance vaporises','notfull','3b no change in volume');
t(Q(3),1,()=>'the kinetic energy increases so more energy is needed','notfull','3b KE increases');
t(Q(8),2,()=>'both are leptons and they have the same charge','notfull','3c same charge claim');
t(Q(8),4,()=>'the electron and positron are destroyed','zero','8d(ii) destroyed only');
t(Q(8),5,()=>'photons go in opposite directions so energy is conserved','zero','8d(iii) opposite, no momentum');
t(Q(9),1,()=>'the number of nuclei halves every half-life','zero','9b half-life statement');
t(Q(9),2,m=>m.replace(/min⁻¹/,'s-1'),'full','9c(i) unit not required');
t(Q(9),3,m=>{const v=+m.match(/= ([\d.]+) min/)[1];return (v*3.1).toPrecision(2)+' min'},'zero','9c(ii) wrong value');
t(Q(10),1,()=>'the light is redshifted because the galaxy is not moving away','notfull','10b(i) not moving away');
t(Q(10),3,()=>'wavelength is inversely proportional to temperature, observed wavelength is longer so temperature is higher','notfull','10b(iii) higher');
t(Q(10),4,m=>'d = '+m.match(/= ([\d.]+ × 10[⁻⁰¹²³⁴-⁹]+) m/)[1].replace(/ × 10/,'e').replace(/[⁰¹²³⁴-⁹⁻]+/,x=>[...x].map(c=>SUP[c]).join(''))+' m','full','10c bare value');
A.done();
