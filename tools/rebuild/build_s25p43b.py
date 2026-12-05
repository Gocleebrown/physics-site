##v1  A2 9702/43 May/June 2025 (s25) part 2 -- Q4, Q5, Q6, Q7 (38 of 100 marks). Needs engine ##v11 (expr: keywords) for Q4(b)(iv), Q7(c)(ii).
#   python3 build_s25p43b.py out.csv
import json, sys, csv
sys.path.insert(0, '/home/claude/gocleebrown/physics-site/tools/rebuild')
from rowlib import *
import figs_s25 as F

LV = 'A2'; PAPER = '9702_s25_p43'
def lab(s): return '<b>' + s + '</b> '
def dedupe(l): return list(dict.fromkeys(l))
def AO(*groups):
    out = []
    for g in groups:
        g = dedupe(g)
        for e in g: assert "'" not in e, e
        out.append(g)
    return json.dumps(out, ensure_ascii=False)
def V(*a): return ['not:' + x for x in a]
CHOICE = dict(answerType='imageChoice')
def choice(marks, keys, ci):
    d = dict(CHOICE); d['imageChoiceMarks'] = str(marks)
    d['imageOptions'] = '["${%s0}","${%s1}","${%s2}","${%s3}"]' % ((keys,) * 4)
    d['correctImageIndex'] = '${%s}' % ci
    return d
def G_(*names, **more):
    g = {n: F.BASE[n] for n in names}
    g.update(more)
    return g
ALL = []

# ---------------------------------------------------------------- shared drawing helpers (JS source strings)
GRID = r"""(o)=>{const W=o.W||380,H=o.H||290,L=64,R=16,T=14,B=52,pw=W-L-R,ph=H-T-B;
const sx=v=>L+(v-o.x0)/(o.x1-o.x0)*pw,sy=v=>T+ph-(v-o.y0)/(o.y1-o.y0)*ph,f=v=>String(+(+v).toPrecision(4)),r1=v=>v.toFixed(1);
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" style="max-width:'+W+'px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="12"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
const nx=Math.round((o.x1-o.x0)/o.xs)*o.xn,ny=Math.round((o.y1-o.y0)/o.ys)*o.yn;
for(let i=0;i<=nx;i++){const v=o.x0+i*(o.x1-o.x0)/nx,mj=i%o.xn===0;s+='<line x1="'+r1(sx(v))+'" y1="'+T+'" x2="'+r1(sx(v))+'" y2="'+(T+ph)+'" stroke="'+(mj?'#9a9a9a':'#dcdcdc')+'" stroke-width="'+(mj?1:0.7)+'"/>';if(mj)s+='<text x="'+r1(sx(v))+'" y="'+(T+ph+17)+'" text-anchor="middle">'+f(v)+'</text>';}
for(let i=0;i<=ny;i++){const v=o.y0+i*(o.y1-o.y0)/ny,mj=i%o.yn===0;s+='<line x1="'+L+'" y1="'+r1(sy(v))+'" x2="'+(L+pw)+'" y2="'+r1(sy(v))+'" stroke="'+(mj?'#9a9a9a':'#dcdcdc')+'" stroke-width="'+(mj?1:0.7)+'"/>';if(mj)s+='<text x="'+(L-7)+'" y="'+r1(sy(v)+4)+'" text-anchor="end">'+f(v)+'</text>';}
if(o.y0<0&&o.y1>0)s+='<line x1="'+L+'" y1="'+r1(sy(0))+'" x2="'+(L+pw)+'" y2="'+r1(sy(0))+'" stroke="#000" stroke-width="1.4"/>';
s+='<rect x="'+L+'" y="'+T+'" width="'+pw+'" height="'+ph+'" fill="none" stroke="#000"/>';
s+='<text x="'+(L+pw/2)+'" y="'+(H-8)+'" text-anchor="middle" font-size="13">'+o.xl+'</text><text transform="translate(14,'+(T+ph/2)+') rotate(-90)" text-anchor="middle" font-size="13">'+o.yl+'</text>';
(o.series||[]).forEach(se=>{s+='<polyline fill="none" stroke="#000" stroke-width="'+(se.w||2.2)+'"'+(se.dash?' stroke-dasharray="'+se.dash+'"':'')+' points="'+se.pts.map(p=>r1(sx(p[0]))+','+r1(sy(p[1]))).join(' ')+'"/>';});
(o.labels||[]).forEach(l=>{s+='<text x="'+r1(sx(l.x))+'" y="'+r1(sy(l.y))+'" font-size="13">'+l.t+'</text>';});
return s+'</svg>';}"""

F51 = r"""()=>'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 190" style="max-width:300px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="14"><rect x="10" y="90" width="280" height="90" fill="#dbe9f7" stroke="#000" stroke-width="1.4"/><rect x="100" y="30" width="100" height="110" fill="#e8e8e8" stroke="#000" stroke-width="1.6"/><line x1="10" y1="90" x2="290" y2="90" stroke="#000" stroke-width="1.6"/><defs><marker id="ah5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs><line x1="235" y1="92" x2="235" y2="138" stroke="#000" stroke-width="1.4" marker-start="url(#ah5)" marker-end="url(#ah5)"/><text x="243" y="120"><tspan font-style="italic">h</tspan></text><text x="55" y="84" text-anchor="middle" font-size="12">liquid surface</text><text x="150" y="62" text-anchor="middle">block</text></svg>'"""

F61 = r"""()=>'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 200" style="max-width:380px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="14"><rect x="100" y="30" width="110" height="130" fill="#fff" stroke="#000" stroke-width="1.6"/><text x="155" y="92" text-anchor="middle" font-size="12">rectification</text><text x="155" y="108" text-anchor="middle" font-size="12">circuit</text><circle cx="100" cy="55" r="4"/><circle cx="100" cy="135" r="4"/><circle cx="210" cy="55" r="4"/><circle cx="210" cy="135" r="4"/><text x="86" y="52" text-anchor="end">W</text><text x="86" y="152" text-anchor="end">X</text><text x="224" y="52">Y</text><text x="224" y="152">Z</text><text x="20" y="100" font-size="13"><tspan font-style="italic">V</tspan><tspan font-size="10" dy="4">IN</tspan></text><path d="M96,55 L40,55 L40,85 M40,115 L40,135 L96,135" fill="none" stroke="#000" stroke-width="1.4"/><path d="M214,55 L300,55 L300,70 M300,70 L300,125 M300,125 L300,135 L214,135" fill="none" stroke="#000" stroke-width="1.4"/><path d="M265,55 L265,75 M250,75 L280,75 M250,83 L280,83 M265,83 L265,135" fill="none" stroke="#000" stroke-width="1.4"/><text x="288" y="82" font-size="13"><tspan font-style="italic">C</tspan></text><rect x="294" y="86" width="12" height="30" fill="#fff" stroke="#000" stroke-width="1.4" transform="translate(0,0)"/><text x="316" y="106" font-size="13"><tspan font-style="italic">R</tspan></text><text x="305" y="170" font-size="13" text-anchor="middle"><tspan font-style="italic">V</tspan><tspan font-size="10" dy="4">OUT</tspan></text></svg>'"""

# ====================================================================== Q4  Internal energy
G4 = G_('sf', 'ex',
  a='Math.floor(ap)', c1='a-1', c2='a-2')
P4 = {'ap': [3, 5.99]}
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + '(i) State what is meant by the internal energy of a system.',
 B=AO(['kinetic'], ['potential'], ['sum', 'total', 'and', 'plus', 'both', '+', 'combin']),
 B2=AO(['random', 'randomly'], ['energy', 'motion', 'molecule', 'particle', 'atom'],
       V('not random', 'non-random', 'ordered motion', 'bulk motion', 'not the random')),
 U='The sum of the potential energy and the kinetic energy of the particles of the system; it is the (total) energy of the random motion of the particles.',
 V='Internal energy is the sum of the random distribution of kinetic and potential energies of the particles (atoms or molecules) of the system.',
 maxMarks='2'))
parts.append(dict(pi=1, type='explain',
 K=lab('(a)') + '(ii) Explain why the internal energy of an ideal gas is directly proportional to the thermodynamic temperature of the gas.',
 B=AO(['potential'], ['zero', 'no ', 'none', 'negligible', 'ignored', 'not any', 'neglig', 'there is no', 'nothing', 'absent'], ['kinetic', 'internal energy is', 'only', 'just', 'equal', 'equals', 'total'],
      V('potential energy is not zero', 'potential energy is non-zero', 'potential energy is high', 'not zero')),
 B2=AO(['kinetic'], ['proportional', 'directly', '∝', 'prop'], ['temperature', 'kelvin', 'thermodynamic', 'temp'],
       V('inversely', 'inverse', 'not proportional', 'is not proportional')),
 U='The potential energy of the molecules of an ideal gas is zero, so the internal energy is equal to the total kinetic energy of the molecules. The kinetic energy of the molecules is proportional to the thermodynamic temperature, so the internal energy is proportional to the temperature.',
 V='In an ideal gas there are no intermolecular forces, so no intermolecular potential energy: the internal energy is only the random kinetic energy of the molecules. The mean kinetic energy per molecule is (3/2)kT, so U is proportional to T.',
 maxMarks='2'))
INTRO4 = 'A sample of an ideal gas at thermodynamic temperature <i>T</i> has internal energy <i>U</i>.<br><br>The gas is compressed so that its temperature increases to ${a}<i>T</i>. During this compression, work <i>W</i> is done on the gas.<br><br>The gas is then cooled at constant volume so that its temperature decreases to 2<i>T</i>.<br><br>'
parts.append(dict(pi=2, type='calculation',
 K=lab('(b)') + INTRO4 + '(i) State, in terms of <i>U</i>, the increase in internal energy of the gas during the compression. Write your answer as an expression.',
 A=AO(['expr:${c1}u']),
 U='increase in internal energy = +${c1}U',
 V='The internal energy of an ideal gas is proportional to its thermodynamic temperature. The temperature rises from <i>T</i> to ${a}<i>T</i>, so the internal energy rises from <i>U</i> to ${a}<i>U</i>, an increase of ${c1}<i>U</i>.'))
parts.append(dict(pi=3, type='calculation',
 K=lab('(b)') + '(ii) State the work done on the gas during the cooling at constant volume.',
 A=AO(['0', 'zero', 'none', 'nil', 'no work', 'expr:0'], V('not zero', 'non-zero', 'nonzero', 'not 0', 'not equal to zero', 'isnt zero', 'is not zero', 'not equal to 0')),
 U='work done on the gas = 0',
 V='The volume does not change, so the gas does not expand or get compressed (work done = pΔV = 0).'))
parts.append(dict(pi=4, type='calculation',
 K=lab('(b)') + '(iii) State, in terms of <i>U</i>, the increase in internal energy of the gas during the cooling. Write your answer as an expression.',
 A=AO(['expr:-${c2}u']),
 U='increase in internal energy = −${c2}U',
 V='The temperature falls from ${a}<i>T</i> to 2<i>T</i>, so the internal energy falls from ${a}<i>U</i> to 2<i>U</i>. The increase is 2<i>U</i> − ${a}<i>U</i> = −${c2}<i>U</i> (a decrease).'))
parts.append(dict(pi=5, type='calculation',
 K=lab('(b)') + '(iv) State, in terms of some or all of <i>W</i> and <i>U</i>, the thermal energy supplied to the gas (a) during the compression and (b) during the cooling. Write your two answers as expressions, for example &ldquo;(a) = ...; (b) = ...&rdquo;.',
 A=AO(['expr:${c1}u-w'], ['expr:-${c2}u']),
 U='compression: thermal energy supplied = ${c1}U − W; cooling: thermal energy supplied = −${c2}U',
 V='The first law: increase in internal energy = thermal energy supplied + work done on the gas. During the compression ${c1}U = Q + W, so Q = ${c1}U − W. During the cooling no work is done, so Q = −${c2}U.'))
ALL += question(LV, '9702_s25_p43_q4', PAPER, 'definition', 'Thermal physics', P4, G4, 'Internal energy and the first law for an ideal gas.', parts)

# ====================================================================== Q5  Floating block (SHM)
def pick_y():
    return ("(()=>{const t=[[2,0.5,5],[4,1,5],[5,1,5],[6,1,5],[8,2,2],[10,2,2],[12,2,2],[16,4,2],[20,4,2],[25,5,5]];"
            "for(const r of t)if(r[0]>=1.08*E0)return r;return t[t.length-1]})()")
G5 = G_('sf', 'ex', 'us',
  GRID=GRID, F51=F51,
  h0='Math.round(h0p*10)/10', A='[0.4,0.6,0.7][Math.floor(Ap)]', w='Math.round(wp*10)/10', E0='Math.floor(E0p)+0.5',
  lo='+(h0-A).toFixed(1)', hi='+(h0+A).toFixed(1)',
  amax='w*w*A', vmax='w*A',
  ya='Math.max(0.5,Math.ceil(amax/0.5-1e-9)*0.5)',
  yk=pick_y(), ye='yk[0]', ys='yk[1]', yn='yk[2]',
  fig51='F51()',
  fig52="GRID({x0:0,x1:2.4,xs:0.8,xn:4,y0:-ya,y1:ya,ys:0.5,yn:5,xl:'h / m',yl:'a / m s<tspan font-size=\"9\" dy=\"-5\">−2</tspan>',series:[{pts:[[lo,amax],[hi,-amax]]}]})",
  pk="(f)=>{const p=[];for(let i=0;i<=40;i++){const h=lo+(hi-lo)*i/40;p.push([h,f(h)])}return p}",
  fig53="GRID({x0:0,x1:2.4,xs:0.8,xn:4,y0:0,y1:ye,ys:ys,yn:yn,xl:'h / m',yl:'E<tspan font-size=\"9\" dy=\"4\">K</tspan><tspan dy=\"-4\"> / J</tspan>',series:[{pts:pk(h=>E0*(1-((h-h0)/A)*((h-h0)/A)))}]})",
  mk="(kind)=>{let f;if(kind==='ok')f=h=>E0*((h-h0)/A)*((h-h0)/A);else if(kind==='inv')f=h=>E0*(1-((h-h0)/A)*((h-h0)/A));else if(kind==='shift')f=h=>E0*((h-(h0-A/2))/(1.5*A))*((h-(h0-A/2))/(1.5*A));else f=h=>0.5*E0*((h-h0)/A)*((h-h0)/A);"
     "return GRID({x0:0,x1:2.4,xs:0.8,xn:4,y0:0,y1:ye,ys:ys,yn:yn,xl:'h / m',yl:'E<tspan font-size=\"9\" dy=\"4\">P</tspan><tspan dy=\"-4\"> / J</tspan>',series:[{pts:pk(f)}]});}",
  ks="['inv','shift','half']", ci='Math.floor(cip)',
  opts="(()=>{const a=[];let j=0;for(let q=0;q<4;q++)a.push(q===ci?mk('ok'):mk(ks[j++]));return a})()",
  o0='opts[0]', o1='opts[1]', o2='opts[2]', o3='opts[3]',
  Ak='ex(A,1)', h0k='ex(h0,2)', E0k='ex(E0,2)', vk='ex(vmax,2)',
  amaxs='sf(amax,2)', vs='sf(vmax,2)', E0s='String(E0)')
P5 = {'h0p': [1.1, 1.44], 'Ap': [0, 2.99], 'wp': [1.1, 1.44], 'E0p': [3.0, 19.9], 'cip': [0, 3.9]}
Q5INTRO = 'A cuboidal block floats in a liquid with its base horizontal, as shown in Fig. 5.1.${fig51}The base of the block is at a depth <i>h</i> below the surface of the liquid.<br><br>The block is displaced downwards by a small distance and then released so that it oscillates.<br><br>Fig. 5.2 shows the variation with <i>h</i> of the acceleration <i>a</i> of the block.${fig52}Fig. 5.3 shows the variation with <i>h</i> of the kinetic energy <i>E</i><sub>K</sub> of the block.${fig53}'
parts = []
parts.append(dict(pi=0, type='calculation',
 K=lab('(a)') + Q5INTRO + '(i) Determine the amplitude of the oscillations.',
 A=AO(['${Ak}']), tolerance='',
 U='amplitude = (${hi} − ${lo}) / 2 = ${A} m',
 V='The kinetic energy is zero at the two ends of the oscillation, at h = ${lo} m and h = ${hi} m (Fig. 5.3). The amplitude is half the distance between them.'))
parts.append(dict(pi=1, type='explain',
 K=lab('(a)') + '(ii) State what the line in Fig. 5.2 shows about the nature of the oscillations.',
 B=AO(['simple harmonic', 'shm', 's.h.m', 'simple-harmonic', 'acceleration is proportional', 'acceleration is directly proportional', 'acceleration proportional', 'proportional to the displacement', 'proportional to displacement'], V('not simple harmonic', 'not shm', 'isnt simple harmonic', 'is not simple harmonic', 'not s.h.m', 'not proportional', 'not directly proportional', 'inversely', 'is not')),
 U='The oscillations are simple harmonic.',
 V='The acceleration is directly proportional to the displacement from the equilibrium position and is always directed towards it (a straight line through zero at h = ${h0} m with negative gradient), which is the definition of simple harmonic motion.'))
parts.append(dict(pi=2, type='calculation',
 K=lab('(b)') + 'Use Fig. 5.2 and Fig. 5.3 to determine, for the block and its oscillations:<br><br>(i) the value of <i>h</i> at the equilibrium (mean) position of the block.',
 A=AO(['${h0k}']), tolerance='',
 U='equilibrium position at h = ${h0} m',
 V='At the equilibrium position the acceleration is zero (Fig. 5.2 crosses zero) and the kinetic energy is a maximum (the peak of Fig. 5.3).'))
parts.append(dict(pi=3, type='calculation',
 K=lab('(b)') + '(ii) the total energy of the oscillations.',
 A=AO(['${E0k}']), tolerance='3',
 U='total energy = maximum kinetic energy = ${E0s} J',
 V='The total energy of the oscillations is constant and equal to the maximum kinetic energy, which is the peak of Fig. 5.3 (where the potential energy is zero).'))
parts.append(dict(pi=4, type='calculation',
 K=lab('(b)') + '(iii) the maximum speed of the block.',
 A=AO(['${vk}']), tolerance='4',
 U='ω² = a / (h − ${h0}) = ${amaxs} / ${A} so ω = ${w} rad s⁻¹; maximum speed = ωA = ${w} × ${A} = ${vs} m s⁻¹',
 V='In simple harmonic motion a = −ω²x, so ω² is the gradient magnitude of the line in Fig. 5.2: ω² = (acceleration at one end) / (amplitude). The maximum speed is v₀ = ωA.'))
parts.append(dict(pi=5, type='explain',
 K=lab('(c)') + 'Which graph shows the variation with <i>h</i> of the potential energy <i>E</i><sub>P</sub> of the oscillations? The axes use the same scales as Fig. 5.3.',
 U='A U-shaped curve with its minimum (E_P = 0) at h = ${h0} m, rising to E_P = ${E0s} J at the two ends h = ${lo} m and h = ${hi} m.',
 V='The potential energy is zero at the equilibrium position and rises to the total energy ${E0s} J at the ends of the oscillation, where the kinetic energy is zero. E_P + E_K = ${E0s} J at every h, so the curve is the U-shaped mirror image of Fig. 5.3.',
 **choice(3, 'o', 'ci')))
ALL += question(LV, '9702_s25_p43_q5', PAPER, 'calculation', 'Oscillations', P5, G5, 'A cuboidal block oscillating in a liquid (simple harmonic motion).', parts)

# ====================================================================== Q6  Rectification
def bridge_js():
    return r"""(kind)=>{const W=380,H=250;let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" style="max-width:'+W+'px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="15"><rect x="70" y="20" width="240" height="210" fill="none" stroke="#000" stroke-dasharray="5,4"/>';
const Wp=[70,60],Xp=[70,190],Yp=[310,60],Zp=[310,190];
const ln=(a,b)=>'<line x1="'+a[0]+'" y1="'+a[1]+'" x2="'+b[0]+'" y2="'+b[1]+'" stroke="#000" stroke-width="1.6"/>';
const D=(a,b,t,rev)=>{const x=a[0]+(b[0]-a[0])*t,y=a[1]+(b[1]-a[1])*t;let ang=Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI;if(rev)ang+=180;
 return '<g transform="translate('+x.toFixed(1)+','+y.toFixed(1)+') rotate('+ang.toFixed(1)+')"><rect x="-14" y="-11" width="28" height="22" fill="#fff" stroke="none"/><polygon points="-9,-10 -9,10 9,0" fill="#fff" stroke="#000" stroke-width="1.6"/><line x1="9" y1="-10" x2="9" y2="10" stroke="#000" stroke-width="2.2"/></g>';};
if(kind==='ok'||kind==='rev'){const r=kind==='rev';s+=ln(Wp,Yp)+ln(Zp,Xp)+ln(Xp,Yp)+ln(Zp,Wp)+D(Wp,Yp,0.5,r)+D(Zp,Xp,0.5,r)+D(Xp,Yp,0.28,false)+D(Zp,Wp,0.72,false);}
else if(kind==='half'){s+=ln(Wp,Yp)+ln(Xp,Zp)+D(Wp,Yp,0.5,false);}
else {s+=ln(Wp,Yp)+ln(Xp,Yp)+D(Wp,Yp,0.5,false)+D(Xp,Yp,0.28,false);}
[[Wp,'W',-9,-6,'end'],[Xp,'X',-9,16,'end'],[Yp,'Y',9,-6,'start'],[Zp,'Z',9,16,'start']].forEach(q=>{s+='<circle cx="'+q[0][0]+'" cy="'+q[0][1]+'" r="4.5" fill="#000"/><text x="'+(q[0][0]+q[2])+'" y="'+(q[0][1]+q[3])+'" text-anchor="'+q[4]+'">'+q[1]+'</text>';});
return s+'</svg>';}"""
def vout_js():
    return ("""(()=>{const p=[],pk=(t)=>Math.floor(t/(T/2)+1e-9)*(T/2);for(let i=0;i<=400;i++){const t=0.1*i,vi=Math.abs(A*Math.cos(2*Math.PI*t/T)),d=A*Math.exp(-(t-pk(t))/tau);p.push([t,Math.max(vi,d)])}return p})()""")
G6 = G_('sf', 'ex', 'sci', 'us', GRID=GRID, F61=F61, BR=bridge_js(),
  A='Math.round(Ap)', T='2*Math.round(Tp/2)', Vm='Math.round(A*rr)', Cu='Math.round(Cp/10)*10',
  Bk_='2*Math.PI/(T*1e-3)', B='Bk_', Bk='ex(B,1)',
  tr='(Math.PI-Math.acos(Vm/A))/(2*Math.PI/T)', tau='tr/Math.log(A/Vm)', taus='sf(tau*1e-3,2)', tauk='ex(tau*1e-3,1)', tauk2='ex(tau*1e-3,2)',
  trs='sf(tr,2)', Rr='tau*1e-3/(Cu*1e-6)', Rk='ex(Rr,1)', Rk2='ex(Rr,2)', Rs='sf(Rr,2)', Bs='sf(B,2)', lnr='sf(Math.log(A/Vm),3)',
  ym='Math.ceil((A+1)/4)*4',
  vin="(()=>{const p=[];for(let i=0;i<=400;i++){const t=0.1*i;p.push([t,A*Math.cos(2*Math.PI*t/T)])}return p})()",
  vout=vout_js(),
  fig61='F61()',
  fig62="GRID({x0:0,x1:40,xs:10,xn:5,y0:-ym,y1:ym,ys:4,yn:2,xl:'t / ms',yl:'p.d. / V',series:[{pts:vin,w:1.8},{pts:vout,w:2.4}],labels:[{x:0.6,y:-ym+1.6,t:'V<tspan font-size=\"9\" dy=\"3\">IN</tspan>'},{x:T*0.5+0.5,y:ym-1.6,t:'V<tspan font-size=\"9\" dy=\"3\">OUT</tspan>'}]})",
  ks="['half','two','rev']", ci='Math.floor(cip)',
  opts="(()=>{const a=[];let j=0;for(let q=0;q<4;q++)a.push(q===ci?BR('ok'):BR(ks[j++]));return a})()",
  b0='opts[0]', b1='opts[1]', b2='opts[2]', b3='opts[3]')
P6 = {'Ap': [10, 14.4], 'Tp': [16, 24.9], 'rr': [0.55, 0.74], 'Cp': [400, 900], 'cip': [0, 3.9]}
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + '(i) State what is meant by rectification.',
 B=AO(['a.c.', 'ac', 'alternating'], ['d.c.', 'dc', 'direct', 'one direction', 'unidirectional', 'one way', 'one-way', 'single direction', 'same direction'],
      V('d.c. to a.c.', 'dc to ac', 'direct to alternating', 'direct current to alternating', 'from d.c.', 'from dc')),
 U='Conversion of a.c. to d.c.',
 V='Rectification changes an alternating current (which reverses direction) into a direct current (which flows in one direction only), using diodes.'))
parts.append(dict(pi=1, type='definition',
 K=lab('(a)') + '(ii) State the purpose of capacitor <i>C</i>.',
 B=AO(['smooth', 'ripple', 'even out', 'level out', 'steady', 'reduce the variation', 'reduce variation', 'reduce fluctuation', 'reduce the fluctuation', 'constant', 'flatten', 'reduce the fall', 'reduce the drop'],
      V('to rectify', 'to convert', 'to change a.c.', 'to change ac', 'block d.c.', 'block dc', 'to amplify', 'to increase the voltage', 'to step up')),
 U='Smoothing (of the output voltage).',
 V='The capacitor charges when the rectified voltage rises and discharges through R when it falls, so the output voltage stays close to its peak value rather than dropping to zero each half-cycle.'))
parts.append(dict(pi=2, type='calculation',
 K=lab('(b)') + 'Fig. 6.1 shows a circuit that rectifies an alternating input voltage <i>V</i><sub>IN</sub> and produces an output voltage <i>V</i><sub>OUT</sub> across a resistor <i>R</i>.${fig61}The four terminals of the rectification circuit are labelled W, X, Y and Z. A capacitor <i>C</i> is connected in parallel with resistor <i>R</i>.<br><br>Fig. 6.2 shows the variations with time <i>t</i> of the potential differences (p.d.s) <i>V</i><sub>IN</sub> and <i>V</i><sub>OUT</sub>.${fig62}(i) The variation of <i>V</i><sub>IN</sub> with <i>t</i> can be represented by <i>V</i><sub>IN</sub> = <i>A</i> cos <i>Bt</i> where <i>A</i> and <i>B</i> are constants.<br><br>Determine the values of <i>A</i> and <i>B</i>. Give a unit with your answer for <i>A</i>.',
 A=AO(['${A}'], ['volt', 'v']), B=AO(['${Bk}']),
 U='A = ${A} V; B = 2π / T = 2π / (${T} × 10⁻³) = ${Bs} rad s⁻¹',
 V='A is the peak value of V_IN. The period of V_IN is T = ${T} ms (time for one complete cycle), and B = 2π/T = 2πf.'))
parts.append(dict(pi=3, type='explain',
 K=lab('(b)') + '(ii) Determine the type of rectification produced by the circuit in Fig. 6.1.',
 B=AO(['full-wave', 'full wave', 'fullwave', 'full-cycle', 'full cycle'], V('half-wave', 'half wave', 'halfwave', 'not full', 'isnt full', 'is not full', 'not full-wave', 'not full wave')),
 U='Full-wave rectification.',
 V='V_OUT does not fall to zero for the negative half-cycles of V_IN: both half-cycles are used, so the rectification is full-wave (the output peaks twice per cycle of V_IN).'))
parts.append(dict(pi=4, type='explain',
 K=lab('(b)') + '(iii) Which diagram shows the circuit for the components inside the rectification circuit? The terminals are W, X, Y and Z.',
 U='Four diodes connected as a bridge: W to Y, X to Y (both with cathodes at Y), and Z to W and Z to X (anodes at Z).',
 V='A full-wave bridge rectifier needs four diodes. The two diodes connected to terminal Y point towards Y, and the two connected to terminal Z point away from Z, so either input terminal can be positive and the current always flows through R from Y to Z.',
 **choice(2, 'b', 'ci')))
parts.append(dict(pi=5, type='calculation',
 K=lab('(b)') + '(iv) Determine a value for the time constant for the discharge of the capacitor <i>C</i> through the resistor <i>R</i> in Fig. 6.1. Give your answer in s.',
 C1=AO(['v=v0e', 'v=v0exp', 'v0e^', 'v0exp', 'e^(-t', 'e^(−t', 'e^-t', 'e^−t', 'exp(-t', 'exp(−t', 'v=v0', 'v=${A}e', 'v=${A}exp', '${A}e^', '${A}exp', 'e-t/', 'e−t/', 'e^(-', 'e^(−']),
 C2=AO(['ln(${A}/${Vm})', 'ln(${Vm}/${A})', 'ln${A}/${Vm}', 'ln${Vm}/${A}', 'ln(${A}÷${Vm})', 'ln(${Vm}÷${A})', '${Vm}/${A}', '${lnr}', 'exp(-', 'exp(−', 'e^(-', 'e^(−', '${Vm}=${A}e', '${Vm}=${A}exp']),
 A=AO(['${tauk}', '${tauk2}']), tolerance='8',
 U='V = V₀ exp(−t/τ): ${Vm} = ${A} exp(−${trs} × 10⁻³ / τ), so τ = ${trs} × 10⁻³ / ln(${A}/${Vm}) = ${taus} s',
 V='After a peak the capacitor discharges exponentially through R until the rectified V_IN rises above it again. Read the time between the peak (V = ${A} V) and the point where V_OUT rejoins V_IN (V = ${Vm} V) from Fig. 6.2: t ≈ ${trs} ms. Then τ = t / ln(V₀/V).'))
parts.append(dict(pi=6, type='calculation',
 K=lab('(c)') + 'The capacitor <i>C</i> has a capacitance of ${Cu} μF.<br><br>Use your answer in (b)(iv) to determine the resistance of resistor <i>R</i>.',
 C1=AO(['τ=rc', 'tau=rc', 'τ=cr', 't=rc', 'rc=', 'r=τ/c', 'r=tau/c', 'r=t/c', 'r=τ÷c', 'time constant=rc', 'time constant = rc', 'time constant=cr', 'rc=τ']),
 A=AO(['${Rk}', '${Rk2}']), tolerance='10',
 U='time constant = RC, so R = τ / C = ${taus} / (${Cu} × 10⁻⁶) = ${Rs} Ω',
 V='The time constant of an RC discharge is τ = RC, so R = τ / C with C = ${Cu} μF = ${Cu} × 10⁻⁶ F and τ from (b)(iv).'))
ALL += question(LV, '9702_s25_p43_q6', PAPER, 'calculation', 'Alternating currents', P6, G6, 'A rectification circuit with a smoothing capacitor.', parts)

# ====================================================================== Q7  Charged particle in a magnetic field
def fig7_js():
    return r"""(o)=>{const W=370,H=240;let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" style="max-width:'+W+'px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="14"><defs><marker id="ah7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>';
s+='<rect x="150" y="30" width="160" height="180" fill="#f1f4fb" stroke="#000" stroke-width="1.4"/>';
for(let i=0;i<4;i++)for(let j=0;j<4;j++){const x=175+i*38,y=55+j*45;
 if(o.f==='in')s+='<path d="M'+(x-5)+','+(y-5)+' L'+(x+5)+','+(y+5)+' M'+(x+5)+','+(y-5)+' L'+(x-5)+','+(y+5)+'" stroke="#555" stroke-width="1.3"/>';
 else s+='<circle cx="'+x+'" cy="'+y+'" r="5.5" fill="none" stroke="#555" stroke-width="1.3"/><circle cx="'+x+'" cy="'+y+'" r="1.8" fill="#555"/>';}
s+='<circle cx="50" cy="120" r="10" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="50" y="125" text-anchor="middle" font-size="15">+</text>';
s+='<line x1="61" y1="120" x2="150" y2="120" stroke="#000" stroke-width="1.6" marker-end="url(#ah7)"/>';
s+='<text x="22" y="104" font-size="11">path of particle</text><text x="318" y="46" font-size="13">B</text>';
s+='<circle cx="150" cy="120" r="3.5"/><text x="136" y="140" text-anchor="end">Y</text><circle cx="345" cy="120" r="3.5"/><text x="345" y="140" text-anchor="middle">Z</text>';
const ar=(x2,y2)=>'<line x1="150" y1="120" x2="'+x2+'" y2="'+y2+'" stroke="#000" stroke-width="2.2" marker-end="url(#ah7)"/>';
if(o.arrow==='u')s+=ar(150,66);else if(o.arrow==='d')s+=ar(150,174);else if(o.arrow==='r')s+=ar(204,120);else if(o.arrow==='l')s+=ar(96,120);
if(o.path==='up')s+='<path d="M150,120 A90,90 0 0 0 234.6,60.8" fill="none" stroke="#000" stroke-width="2.2"/>';
else if(o.path==='down')s+='<path d="M150,120 A90,90 0 0 1 234.6,179.2" fill="none" stroke="#000" stroke-width="2.2"/>';
else if(o.path==='straight')s+='<line x1="150" y1="120" x2="310" y2="120" stroke="#000" stroke-width="2.2"/>';
else if(o.path==='wave')s+='<path d="M150,120 Q175,80 200,120 T250,120 T300,120" fill="none" stroke="#000" stroke-width="2.2"/>';
return s+'</svg>';}"""
def eqforms():
    from itertools import permutations
    L = ['e', 'q']; R = ['b', 'q', 'v']
    def side(f):
        out = []
        for p in permutations(f):
            for sep in ('', '×', 'x', '*'):
                out.append(sep.join(p))
        return out
    out = []
    for l in side(L):
        for r in side(R):
            out.append(l + '=' + r); out.append(r + '=' + l)
    out += ['electricforce=magneticforce', 'magneticforce=electricforce', 'fe=fb', 'fb=fe', 'fe=fm', 'fm=fe', 'qe=qvb', 'bqv=qe']
    return dedupe(out)
G7 = G_('sf', 'ex', FIG7=fig7_js(),
  fl='Math.floor(flp)', fin='fl===0', fw='fin?"into":"out of"',
  fu='fin?"u":"d"', fpath='fin?"up":"down"',
  ci='Math.floor(cip)', cj='Math.floor(cjp)',
  ar_wrong="['r','l',(fin?'d':'u')]", pa_wrong="['straight','wave',(fin?'down':'up')]",
  aopts="(()=>{const a=[];let j=0;for(let q=0;q<4;q++)a.push(FIG7({f:fl===0?'in':'out',arrow:q===ci?fu:ar_wrong[j++]}));return a})()",
  popts="(()=>{const a=[];let j=0;for(let q=0;q<4;q++)a.push(FIG7({f:fl===0?'in':'out',path:q===cj?fpath:pa_wrong[j++]}));return a})()",
  a0='aopts[0]', a1='aopts[1]', a2='aopts[2]', a3='aopts[3]',
  q0='popts[0]', q1='popts[1]', q2='popts[2]', q3='popts[3]',
  fig71="FIG7({f:fl===0?'in':'out'})",
  edir='fin?"downwards":"upwards"', mdir='fin?"upwards":"downwards"',
  edA='fin?"downward":"upward"', edB='fin?"downwards":"upwards"', edC='fin?"vertically down":"vertically up"', edD='fin?"directed down":"directed up"',
  edE='fin?"down":"pointing up"', edF='fin?"points down":"points up"',
  vA='fin?"field up":"field down"', vB='fin?"upward field":"downward field"', vC='fin?"field is up":"field is down"', vD='fin?"field vertically up":"field vertically down"', vE='fin?"field upward":"field downward"')
P7 = {'flp': [0, 1.99], 'cip': [0, 3.9], 'cjp': [0, 3.9]}
dirs_in = ['downward', 'downwards', 'vertically down', 'directed down', 'pointing down', 'points down', 'field down', 'e down', 'down']
dirs_out = ['upward', 'upwards', 'vertically up', 'directed up', 'pointing up', 'points up', 'field up', 'e up']
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + 'Define magnetic flux density.',
 B=AO(['per unit length', 'per length', 'per metre', 'per meter', 'per m ', 'force/length', 'force / length', 'on unit length', 'on 1 m'], ['unit current', 'per ampere', 'per amp', 'per current', 'current of 1', 'current of one', 'one ampere', 'per i '],
      V('flux per unit area', 'flux per area', 'per unit area', 'weber per')),
 B2=AO(['perpendicular', 'right angles', 'right-angles', 'at 90', 'normal to', 'perpendicularly', 'right angle'], ['force'], V('flux per unit area', 'flux per area', 'per unit area', 'weber per')),
 U='The force per unit length per unit current on a long straight conductor carrying a current perpendicular to the magnetic field.',
 V='B = F / (IL sin θ): the force acting per unit length of a wire carrying unit current, when the wire is at right angles to the field. Its SI unit is the tesla.',
 maxMarks='2'))
parts.append(dict(pi=1, type='calculation',
 K=lab('(b)') + 'A particle of mass <i>m</i> and charge +<i>Q</i> moves at speed <i>v</i> into a region where there is a uniform magnetic field, as shown in Fig. 7.1.${fig71}The uniform magnetic field is ${fw} the page and has flux density <i>B</i>. The particle enters the region of the field at point Y.<br><br>(i) State an expression, in terms of some or all of <i>m</i>, <i>Q</i>, <i>B</i> and <i>v</i>, for the magnetic force <i>F</i> that acts on the particle when it is at point Y.',
 A=AO(['expr:b*q*v', 'bqvsin', 'bvqsin', 'qvbsin', 'qbvsin', 'vbqsin', 'vqbsin']),
 U='F = BQv',
 V='The force on a charge Q moving at speed v perpendicular to a magnetic field B is F = BQv (the mass m is not needed).'))
parts.append(dict(pi=2, type='explain',
 K=lab('(b)') + '(ii) Which diagram shows the arrow drawn at point Y to indicate the direction of the force in (b)(i)?',
 U='An arrow at Y pointing vertically ${mdir}.',
 V='The force on a positive charge is given by Fleming’s left-hand rule (or F = Qv × B). With the field ${fw} the page and the particle moving to the right, the force is vertically ${mdir}, perpendicular to both v and B.',
 **choice(1, 'a', 'ci')))
parts.append(dict(pi=3, type='explain',
 K=lab('(b)') + '(iii) Which diagram shows a possible path for the particle through the region of the magnetic field?',
 U='A circular path deflected ${mdir}.',
 V='The magnetic force is always perpendicular to the velocity, so it changes the direction of the velocity but not the speed: the particle moves along a circular arc, curving ${mdir} (the direction of the force at Y).',
 **choice(1, 'q', 'cj')))
parts.append(dict(pi=4, type='explain',
 K=lab('(c)') + '(i) Explain how an electric field can be used with the magnetic field to ensure that the particle in (b) now passes through point Z.',
 B=AO(['electric', 'e field', 'e-field', 'field'], ['${edA}', '${edB}', '${edC}', '${edD}', '${edE}', '${edF}'], V('${vA}', '${vB}', '${vC}', '${vD}', '${vE}')),
 B2=AO(['opposite', 'against', 'oppose', 'opposes', 'counter', 'other direction', 'opposing'], ['force', 'forces']),
 B3=AO(['equal', 'same magnitude', 'same size', 'cancel', 'balance', 'no resultant', 'zero resultant', 'no net', 'net force is zero', 'resultant force is zero', 'zero net'], ['force', 'forces', 'magnitude', 'magnitudes', 'size']),
 U='An electric field is applied vertically ${edir}, so that the electric force on the particle is in the opposite direction to the magnetic force. The particle passes undeflected through Z when the magnitudes of the electric force and the magnetic force are equal.',
 V='A positive charge is pushed in the direction of the electric field. The magnetic force on the particle is vertically ${mdir}, so the electric field must point vertically ${edir} to give an opposing electric force. When the electric and magnetic forces are equal in magnitude, the resultant force is zero and the particle travels in a straight line through Z.',
 maxMarks='3'))
parts.append(dict(pi=5, type='calculation',
 K=lab('(c)') + '(ii) Derive an expression for <i>v</i> in terms of <i>B</i> and the electric field strength <i>E</i>. Give your answer as an expression.',
 C1=AO(eqforms()),
 A=AO(['expr:e/b', 'expr:b*v']),
 U='EQ = BQv, so v = E / B',
 V='For the particle to pass straight through, the electric force equals the magnetic force: EQ = BQv. The charge Q cancels, so v = E/B.'))
ALL += question(LV, '9702_s25_p43_q7', PAPER, 'definition', 'Magnetic fields', P7, G7, 'A charged particle in magnetic and electric fields.', parts)
# direction keyword groups depend on the field direction: build both variants and choose in G text via two separate columns
# (handled below: the (c)(i) B column uses ${...} placeholders)

out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/s25p43b/new2.csv'
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(HDR)
    for r in ALL: w.writerow([r[h] for h in HDR])
json.dump(ALL, open(out.replace('.csv', '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(ALL), 'rows ->', out)
