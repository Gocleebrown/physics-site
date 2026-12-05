##v1  A2 9702/44 May/June 2025 (s25) part 2 -- Q4, Q6, Q8 (28 of 100 marks): the three figure questions. Built in chat.
#   python3 build_s25p44b.py out.csv     Needs engine ##v11.
#   Stand-ins (agreed approach): Q6(a)(iii) sketch -> pick the correct graph of 4; Q8(a) complete the circuit -> pick the correct circuit of 4;
#   Q8(b)(i) draw the smoothed line -> pick the correct line of 4.  Q8(b)(ii) shows the correct line (Fig. 8.3) so the time constant can be read from it.
import json, sys, csv
sys.path.insert(0, '/home/claude/gocleebrown/physics-site/tools/rebuild')
from rowlib import *
import figs_s25 as F

LV = 'A2'; PAPER = '9702_s25_p44'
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
GRIDN = r"""(o)=>{const W=o.W||380,H=o.H||290,L=64,R=16,T=14,B=52,pw=W-L-R,ph=H-T-B;
const sx=v=>L+(v-o.x0)/(o.x1-o.x0)*pw,sy=v=>T+ph-(v-o.y0)/(o.y1-o.y0)*ph,f=v=>String(Math.abs(v)<1e-9?0:+(+v).toPrecision(4)),r1=v=>v.toFixed(1);
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" style="max-width:'+W+'px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="12"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
const nx=Math.round((o.x1-o.x0)/o.xs)*o.xn,ny=Math.round((o.y1-o.y0)/o.ys)*o.yn;
for(let i=0;i<=nx;i++){const v=o.x0+i*(o.x1-o.x0)/nx,mj=i%o.xn===0;s+='<line x1="'+r1(sx(v))+'" y1="'+T+'" x2="'+r1(sx(v))+'" y2="'+(T+ph)+'" stroke="'+(mj?'#9a9a9a':'#dcdcdc')+'" stroke-width="'+(mj?1:0.7)+'"/>';if(mj&&!o.nox)s+='<text x="'+r1(sx(v))+'" y="'+(T+ph+17)+'" text-anchor="middle">'+f(v)+'</text>';}
for(let i=0;i<=ny;i++){const v=o.y0+i*(o.y1-o.y0)/ny,mj=i%o.yn===0;s+='<line x1="'+L+'" y1="'+r1(sy(v))+'" x2="'+(L+pw)+'" y2="'+r1(sy(v))+'" stroke="'+(mj?'#9a9a9a':'#dcdcdc')+'" stroke-width="'+(mj?1:0.7)+'"/>';if(mj)s+='<text x="'+(L-7)+'" y="'+r1(sy(v)+4)+'" text-anchor="end">'+f(v)+'</text>';}
if(o.y0<0&&o.y1>0)s+='<line x1="'+L+'" y1="'+r1(sy(0))+'" x2="'+(L+pw)+'" y2="'+r1(sy(0))+'" stroke="#000" stroke-width="1.4"/>';
s+='<rect x="'+L+'" y="'+T+'" width="'+pw+'" height="'+ph+'" fill="none" stroke="#000"/>';
s+='<text x="'+(L+pw/2)+'" y="'+(H-8)+'" text-anchor="middle" font-size="13">'+o.xl+'</text><text transform="translate(14,'+(T+ph/2)+') rotate(-90)" text-anchor="middle" font-size="13">'+o.yl+'</text>';
(o.series||[]).forEach(se=>{s+='<polyline fill="none" stroke="#000" stroke-width="'+(se.w||2.2)+'"'+(se.dash?' stroke-dasharray="'+se.dash+'"':'')+' points="'+se.pts.map(p=>r1(sx(p[0]))+','+r1(sy(p[1]))).join(' ')+'"/>';});
(o.labels||[]).forEach(l=>{s+='<text x="'+r1(sx(l.x))+'" y="'+r1(sy(l.y))+'" font-size="13">'+l.t+'</text>';});
return s+'</svg>';}"""


def sub(n): return '<tspan font-size="9" dy="3">' + str(n) + '</tspan>'
# ---------------------------------------------------------------- Fig 4.1 pendulum
F41 = r"""()=>'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200" style="max-width:300px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="14"><line x1="90" y1="20" x2="210" y2="20" stroke="#000" stroke-width="2"/>'+[0,1,2,3,4,5,6,7,8,9,10,11].map(i=>'<line x1="'+(92+i*10)+'" y1="20" x2="'+(84+i*10)+'" y2="10" stroke="#000"/>').join('')+'<text x="152" y="14" font-size="13" text-anchor="middle">P</text><line x1="150" y1="20" x2="150" y2="150" stroke="#000" stroke-width="1.6"/><line x1="150" y1="20" x2="178" y2="147" stroke="#000" stroke-dasharray="4,3"/><circle cx="150" cy="162" r="12" fill="#fff" stroke="#000" stroke-width="1.6"/><circle cx="180" cy="158" r="12" fill="none" stroke="#000" stroke-dasharray="4,3"/><text x="215" y="90">string</text><line x1="212" y1="86" x2="152" y2="86" stroke="#000" stroke-width="0.8"/><text x="70" y="168" text-anchor="end">sphere</text><line x1="72" y1="164" x2="136" y2="162" stroke="#000" stroke-width="0.8"/></svg>'"""
# ---------------------------------------------------------------- Fig 6.1 end view of coil
F61 = r"""()=>'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 190" style="max-width:330px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="14"><defs><marker id="a61" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>'+[30,70,110,150].map(y=>'<line x1="20" y1="'+y+'" x2="310" y2="'+y+'" stroke="#000" marker-end="url(#a61)"/>').join('')+'<text x="26" y="24">magnetic field</text><line x1="90" y1="140" x2="230" y2="60" stroke="#000" stroke-width="3"/><text x="78" y="156">P</text><text x="234" y="56">Q</text><line x1="90" y1="140" x2="90" y2="96" stroke="#000" stroke-width="1.8" marker-end="url(#a61)"/><text x="30" y="100">force on PS</text><line x1="230" y1="60" x2="230" y2="104" stroke="#000" stroke-width="1.8" marker-end="url(#a61)"/><text x="238" y="100">force on QR</text><path d="M120,140 A30,30 0 0 0 112,122" fill="none" stroke="#000"/><text x="124" y="132" font-size="13">θ</text><text x="165" y="182" text-anchor="middle" font-size="13">END VIEW</text></svg>'"""
# ---------------------------------------------------------------- Fig 8.1 bridge options
BRIDGE = r"""(f)=>{const W=410,H=250;let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" style="max-width:'+W+'px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="15"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
const C=[110,120],T=[190,55],D=[270,120],Bt=[190,185];
const ln=(a,b)=>'<line x1="'+a[0]+'" y1="'+a[1]+'" x2="'+b[0]+'" y2="'+b[1]+'" stroke="#000" stroke-width="1.6"/>';
const dio=(a,b,rev)=>{const x=(a[0]+b[0])/2,y=(a[1]+b[1])/2;let ang=Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI;if(rev)ang+=180;
 return ln(a,b)+'<g transform="translate('+x+','+y+') rotate('+ang.toFixed(1)+')"><rect x="-14" y="-11" width="28" height="22" fill="#fff" stroke="none"/><polygon points="-9,-10 -9,10 9,0" fill="#fff" stroke="#000" stroke-width="1.6"/><line x1="9" y1="-10" x2="9" y2="10" stroke="#000" stroke-width="1.8"/></g>';};
s+=ln([40,95],[40,28])+ln([40,28],[190,28])+ln([190,28],T)+ln([40,145],[40,205])+ln([40,205],[190,205])+ln([190,205],Bt);
s+='<circle cx="40" cy="95" r="3.5" fill="#fff" stroke="#000"/><circle cx="40" cy="145" r="3.5" fill="#fff" stroke="#000"/><text x="34" y="125" font-size="18">~</text>';
s+=dio(C,T,f[0]==='1')+dio(T,D,f[1]==='1')+dio(C,Bt,f[2]==='1')+dio(Bt,D,f[3]==='1');
s+=ln(C,[110,232])+ln([110,232],[320,232])+ln(D,[320,120])+ln([320,120],[320,150])+ln([320,190],[320,232]);
s+='<rect x="310" y="150" width="20" height="40" fill="#fff" stroke="#000" stroke-width="1.6"/><text x="338" y="166" font-size="12">load</text><text x="338" y="180" font-size="12">resistor</text>';
s+='<circle cx="190" cy="55" r="3.5" fill="#000"/><circle cx="190" cy="185" r="3.5" fill="#000"/><circle cx="110" cy="120" r="3.5" fill="#000"/><circle cx="270" cy="120" r="3.5" fill="#000"/>';
s+='<text x="92" y="116">C</text><text x="276" y="116">D</text><text x="300" y="116">A</text><text x="300" y="246">B</text>';
return s+'</svg>';}"""
# ---------------------------------------------------------------- smoothed-curve generator (time in units of T)
CRV = r"""(r,ph)=>{const tau=(0.5-Math.acos(1-r)/(2*Math.PI))/Math.log(1/(1-r));const p=[];for(let i=0;i<=300;i++){const t=0.5+i*1.5/300,u=t+ph,k=Math.floor(u*2+1e-9)/2,vin=Math.abs(Math.cos(2*Math.PI*u)),d=Math.exp(-(u-k)/tau);p.push([t,Math.max(vin,d)])}return p}"""
RECT = r"""(()=>{const p=[];for(let i=0;i<=460;i++){const t=i*0.005;p.push([t,Math.abs(Math.cos(2*Math.PI*t))])}return p})()"""
RECTDOT = "{pts:RECT,w:1.3,dash:'3,3'}"
LABV = "[{x:0.02,y:1.14,t:'V / V0'}]"

# ====================================================================== Q4  SHM from a v-t graph
G4 = G_('sf', 'ex', 'sci', 'us', GRIDN=GRIDN, F41=F41,
  v0='Math.floor(vp)*0.02', D='+Dp.toFixed(1)', Tp='D/1.25', f='1.25/D', fr='+f.toPrecision(2)', fk1='ex(f,2)', fk2='ex(fr,2)',
  w='2*Math.PI*fr', x0='v0/w', x0k1='ex(x0,2)', x0k2='ex(x0,3)', x0s='sf(x0,2)', ws='sf(w,2)', frs='sf(fr,2)', v0s='sf(v0,2)', v0k='ex(v0,1)', Ts='sf(Tp,2)',
  t1='0.45',
  vt="(()=>{const p=[];for(let i=0;i<=280;i++){const t=i*0.025;p.push([t,-v0*Math.cos(2*Math.PI*(t-t1)/4)])}return p})()",
  tl="[1,2,3,4,5,6,7].map(n=>({x:t1+(n-1)-0.12,y:-0.017,t:'t<tspan font-size=\"9\" dy=\"3\">'+n+'</tspan>'}))",
  fig41='F41()',
  fig42="GRIDN({x0:0,x1:7,xs:1,xn:5,y0:-0.12,y1:0.12,ys:0.04,yn:10,nox:1,xl:'time',yl:'v / m s⁻¹',series:[{pts:vt,w:2.2}],labels:tl})")
P4 = {'vp': [3, 5.99], 'Dp': [1.8, 2.9]}
T1 = lambda n: [('t%d' % n), ('t₁₂₃₄₅₆₇'[n] if False else 't' + '₀₁₂₃₄₅₆₇₈₉'[n]), 't_%d' % n, 't(%d)' % n, 't<sub>%d</sub>' % n]
def tN(n): return ['t%d' % n, 't' + '₀₁₂₃₄₅₆₇₈₉'[n], 't_%d' % n, 't(%d)' % n]
def notT(*ns):
    out = []
    for n in ns: out += tN(n)
    return V(*out)
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + 'State what is meant by simple harmonic motion.',
 B=AO(['acceleration', 'a=', 'a∝', 'a ∝', 'acceleration of'], ['proportional', '∝', 'directly proportional', 'prop to', 'is proportional', 'proportion to', 'proportionate'], ['displacement', 'distance from', 'distance to', 'x', 'displaced', 'from the equilibrium', 'from equilibrium', 'from a fixed point', 'from the centre', 'from the center', 'from the mean', 'from the rest', 'from the origin'],
      V('inversely', 'not proportional', 'velocity is proportional', 'speed is proportional', 'velocity proportional', 'speed proportional', 'a∝1/x', 'a∝1/s', 'acceleration is inversely', 'acceleration inversely')),
 B2=AO(['opposite direction', 'opposite to', 'opposite the', 'oppositely', 'in the opposite', 'towards a fixed point', 'toward a fixed point', 'towards the fixed point', 'towards the equilibrium', 'toward the equilibrium', 'towards equilibrium', 'towards the centre', 'towards the center', 'towards the mean', 'towards the rest', 'towards the origin', 'towards a point', 'towards that point', 'directed towards', 'directed to a fixed', 'directed to the', 'always towards', 'always directed towards', 'towards the middle', 'towards the central', 'against the displacement', 'opposes the displacement', 'opposing the displacement', 'a∝-x', 'a∝−x', 'a=-ω', 'a=−ω', 'a=-(2π', 'a=−(2π', 'a=-kx', 'a=−kx', 'a=-k x', 'a = -', 'a = −', 'a∝-s', 'a∝−s', 'a=-ω2', 'a=−ω2', 'a∝ -x', 'a ∝ -x', 'a ∝ −x', 'a∝ −x', 'minus sign', 'negative sign', 'with a minus', 'with a negative', 'negative of'],
       V('same direction as the displacement', 'same direction as displacement', 'same direction to the displacement', 'in the same direction', 'away from', 'directed away', 'not opposite', 'not towards')),
 U='Simple harmonic motion is motion in which the acceleration is directly proportional to the displacement from a fixed point and is always directed towards that fixed point (opposite in direction to the displacement).',
 V='In SHM a ∝ −x: the acceleration is proportional to the displacement from the equilibrium position, and the minus sign means it is always directed towards the equilibrium position (opposite to the displacement).'))
parts.append(dict(pi=1, type='calculation',
 K=lab('(b)') + 'A small sphere is suspended from a fixed point P by a string of negligible mass, as shown in Fig. 4.1.${fig41}The sphere is given a small horizontal displacement and is then released.<br><br>The variation with time <i>t</i> of the horizontal velocity <i>v</i> of the sphere is shown in Fig. 4.2.${fig42}(i) State two times at which the sphere is passing in the same direction through the equilibrium position. Give your answer in the form &ldquo;t3 and t6&rdquo;.',
 B=AO(tN(1), tN(5), notT(2, 4, 6)),
 B2=AO(tN(3), tN(7), notT(2, 4, 6)),
 U='t₁ and t₅ (or t₃ and t₇)',
 V='The sphere passes through the equilibrium position when its speed is a maximum, that is at the peaks and troughs of the v–t graph. Two times at which the velocity has the same sign (same direction) are t₁ and t₅ (both troughs); t₃ and t₇ (both peaks) is also correct.',
 maxMarks='1'))
parts.append(dict(pi=2, type='calculation',
 K=lab('(b)') + '(ii) The time interval between t1 and t6 is ${D} s.<br><br>Calculate the frequency of oscillation of the sphere.',
 C1=AO(['f=1/t', 'f=1÷t', '1/t', '1/period', 'f=1/period', 'period=1/f', 't=1/f', 't=${D}/1.25', '${D}/1.25', '${D}÷1.25', 'f=1.25/${D}', '1.25/${D}', '1.25÷${D}', '1.25', '5/4', '1¼', '1 1/4', '1.25t', '1.25periods', '1.25 periods', '1.25cycles', '1.25 cycles', '5t/4', '5/4t', '1/4t', 't+1/4t', 'one and a quarter', 'one and quarter', 'a period and a quarter', '1 and a quarter', '1 and 1/4', '1 and ¼']),
 A=AO(['${fk1}', '${fk2}']), tolerance='1',
 U='t₁ to t₆ is 1.25 periods, so T = ${D} / 1.25 = ${Ts} s and f = 1/T = ${frs} Hz',
 V='From a trough (t₁) to the zero at t₆ is 1¼ cycles, so ${D} s = 1.25 T. Then T = ${D} / 1.25 = ${Ts} s and f = 1/T = 1.25 / ${D} = ${frs} Hz.'))
parts.append(dict(pi=3, type='calculation',
 K=lab('(c)') + 'The sphere in (b) is undergoing simple harmonic motion.<br><br>Use your answer in (b)(ii) and data from Fig. 4.2 to determine the maximum displacement of the sphere from its equilibrium position.',
 C1=AO(['v0=ωx0', 'v0=ωx', 'v0=ω×x', 'v0=2πfx', 'v0=2π', 'v=ωx', 'v=2πfx', 'x0=v0/ω', 'x0=v/ω', 'x0=v0/2π', 'x0=v0/(2π', 'x0=v/2π', 'x0=v/(2π', 'v0=ω', 'v0 = ω', 'v=ω', 'v max=ω', 'vmax=ω', 'v(max)=ω', 'v0/ω', 'v0÷ω', 'v/ω', 'v÷ω', 'v0/2π', 'v0/(2π', 'v0÷2π', 'v0÷(2π', 'v/2π', 'v/(2π', 'v0=2π', 'v=2π', 'v=ωx0', 'vmax=2πf', 'vmax=ωx', 'x0=v0/', 'x0=vmax/', 'x0=vmax÷', 'v0=ω x', 'v0 = 2π', 'v0 = ωx', 'v0=ω x0']),
 C2=AO(['${v0k}', '${v0s}'], ['2π', '2×π', '2xπ', '2*π', '2pi', '2×pi', '2xpi', '2*pi', '6.28', '6.3', 'ω', '2π', '2 π', '2 pi', '2(π', '2(3.14', '2×3.14', '2x3.14', '2*3.14', '2 × 3.14', '2 x 3.14']),
 A=AO(['${x0k1}', '${x0k2}']), tolerance='4',
 U='v₀ = ωx₀ with ω = 2πf = 2π × ${frs} = ${ws} rad s⁻¹ and v₀ = ${v0s} m s⁻¹ (the peak of Fig. 4.2): x₀ = ${v0s} / ${ws} = ${x0s} m',
 V='For SHM the maximum speed is v₀ = ωx₀. Read v₀ = ${v0s} m s⁻¹ from the peaks of Fig. 4.2, and ω = 2πf = 2π × ${frs} = ${ws} rad s⁻¹ using f from (b)(ii). Then x₀ = v₀/ω = ${v0s} / ${ws} = ${x0s} m.'))
ALL += question(LV, '9702_s25_p44_q4', PAPER, 'definition', 'Oscillations', P4, G4, 'Simple harmonic motion of a suspended sphere, from a velocity–time graph.', parts)

# ====================================================================== Q6  Coil in a magnetic field
G6 = G_('sf', 'ex', 'sci', 'us', GRID=GRID, F61=F61,
  B='+Bp.toFixed(1)', I='+Ip.toFixed(1)', L='+Lp.toFixed(1)', w='+wp.toFixed(1)', N='Math.round(Np/10)*10',
  Lm='L*1e-2', wm='w*1e-2', Fo='B*1e-3*I*Lm*N', Bk='ex(B*1e-3,2)', Fk1='ex(Fo,1)', Fk2='ex(Fo,2)', Fs='sf(Fo,2)', Fv='+Fo.toPrecision(2)',
  tau='Fv*wm', ta='+(tau*1e3).toPrecision(2)', tas='sf(tau*1e3,2)', wmk='ex(wm,2)', wmk1='ex(wm,1)',
  ym='Math.ceil(ta*1.35)',
  cs="(a,ph)=>{const p=[];for(let d=0;d<=360;d+=5)p.push([d,ph?Math.abs(a*Math.cos(d*Math.PI/180)):a*Math.cos(d*Math.PI/180)]);return p}",
  sn="(a)=>{const p=[];for(let d=0;d<=360;d+=5)p.push([d,a*Math.sin(d*Math.PI/180)]);return p}",
  gr="(se)=>GRID({W:320,H:250,x0:0,x1:360,xs:90,xn:3,y0:-ym,y1:ym,ys:1,yn:5,xl:'θ / °',yl:'τ / 10⁻³ N m',series:[{pts:se,w:2.4}]})",
  ks="['sin','half','abs']", ci='Math.floor(cip)',
  opts="(()=>{const a=[];let j=0;for(let q=0;q<4;q++){if(q===ci)a.push(gr(cs(ta,false)));else{const k=ks[j++];a.push(gr(k==='sin'?sn(ta):k==='half'?cs(ta*0.5,false):cs(ta,true)))}}return a})()",
  b0='opts[0]', b1='opts[1]', b2='opts[2]', b3='opts[3]',
  fig61='F61()')
P6 = {'Bp': [4.2, 6.4], 'Ip': [1.0, 1.9], 'Lp': [4.6, 6.2], 'wp': [2.0, 3.4], 'Np': [150, 230], 'cip': [0, 3.9]}
parts = []
parts.append(dict(pi=0, type='calculation',
 K=lab('(a)') + 'A rectangular coil PQRS of wire is free to rotate about its axis XY.${fig61}The coil has length QR of ${L} cm, width PQ of ${w} cm and has ${N} turns of wire. The plane of the coil is at an angle θ to a uniform magnetic field of flux density ${B} × 10<sup>−3</sup> T. The axis XY of the coil is normal to the field. The current in the coil is ${I} A.<br><br>(i) Calculate the magnitude of the force on side QR of the coil.',
 C1=AO(['f=bil', 'f=bqil', 'f=bilen', 'bil', 'b×i×l', 'bxixl', 'b*i*l', 'f=bi', 'f=b×i', 'f=bxi', 'f=b*i', 'bilN', 'f=nbil', 'f=n×b×i×l', 'f=nxbxixl', 'f=n*b*i*l', 'nbil', 'bnil', 'bilen', 'f=bqv', 'force=bil', 'force = bil', 'force=b×i×l', 'f = bil', 'f = nbil']),
 C2=AO(['${Bk}'], ['${I}'], ['${N}'], ['${Lm}']),
 A=AO(['${Fk1}', '${Fk2}']), tolerance='1',
 U='F = BILN = ${B} × 10⁻³ × ${I} × (${L} × 10⁻²) × ${N} = ${Fs} N',
 V='The force on one side of one turn is BIL, and the coil has N turns: F = BILN = ${B} × 10⁻³ × ${I} × ${Lm} × ${N} = ${Fs} N.'))
parts.append(dict(pi=1, type='calculation',
 K=lab('(a)') + '(ii) Use your answer in (a)(i) to show that the torque τ on the coil is given by<br><br>τ = ${tas} × 10<sup>−3</sup> cos θ N m.',
 B=AO(['torque=f×d', 'torque=fd', 'torque=force×', 'torque=force x', 'torque=force*', 'torque = force', 'τ=fd', 'τ=f×d', 'τ=fxd', 'τ=f*d', 'τ=f×', 'τ=fx', 'τ=force', 'τ = force', 'moment=f', 'moment=force', 'torque of a couple', 'force × perpendicular distance', 'force x perpendicular distance', 'force*perpendicular distance', 'force × distance', 'force x distance', 'force*distance', 'force times distance', 'force times perpendicular', 'force multiplied by', 'force × the perpendicular', 'force x the perpendicular', 'force×perp', 'force x perp', 'fxd', 'f×d', 'fd', 'f×w', 'fxw', 'f*w', 'fw', 'f×pq', 'fxpq', 'f×width', 'fxwidth', 'force×width', 'force x width', 'force×pq', 'force x pq', 'τ=f×w', 'τ=fxw', 'τ=fw', 'τ=f*w', 'τ=force×w', 'τ=force x w', 'τ=force×width', 'τ=force x width', 'τ=force×pq']),
 A=AO(['${Fk1}', '${Fk2}'], ['${wmk}', '${wmk1}', '${w}'], ['cos', 'cosθ', 'cos θ', 'cos(θ', 'cos(theta', 'costheta', 'cos theta']),
 U='torque = force × perpendicular distance between the forces = ${Fs} × (${w} × 10⁻²) cos θ = ${tas} × 10⁻³ cos θ N m',
 V='The two forces (on QR and PS) are equal and opposite, so they form a couple. torque = force × perpendicular distance between the forces. That distance is the width PQ multiplied by cos θ: τ = ${Fs} × ${wm} × cos θ = ${tas} × 10⁻³ cos θ N m.'))
parts.append(dict(pi=2, type='explain',
 K=lab('(a)') + '(iii) Using the expression in (a)(ii), which graph correctly shows the variation of the torque τ with angle θ for values of θ between 0 and 360°?',
 U='One complete cycle of a cosine curve between 0 and 360°, with maximum torque +${tas} × 10⁻³ N m at 0° and 360°, zero at 90° and 270° and minimum −${tas} × 10⁻³ N m at 180°.',
 V='τ = ${tas} × 10⁻³ cos θ: a cosine curve with amplitude ${tas} × 10⁻³ N m. It starts at the maximum at θ = 0°, is zero at 90°, is at its minimum (−${tas} × 10⁻³ N m) at 180°, is zero again at 270° and returns to the maximum at 360°.',
 **choice(3, 'b', 'ci')))
parts.append(dict(pi=3, type='explain',
 K=lab('(b)') + 'The coil is now replaced by an identical coil wound on a ferrous core.<br><br>Suggest, with a reason, how the torque on this coil compares with the torque on the original coil.',
 B=AO(['flux density', 'magnetic field', 'field strength', 'magnetic flux', 'flux', 'b-field', 'b field', 'b is', 'b increases', 'field increases', 'field is stronger', 'stronger field', 'stronger magnetic', 'greater field', 'larger field', 'greater magnetic', 'larger magnetic', 'field is greater', 'field is larger', 'field is increased', 'increased field', 'field becomes', 'strengthens', 'strengthen', 'magnetised', 'magnetized', 'magnetise', 'magnetize', 'magnetic', 'magnet'],
      ['increase', 'greater', 'larger', 'stronger', 'higher', 'bigger', 'more', 'strengthen', 'rise', 'amplif', 'multipl', 'enhanc', 'concentrat', 'boost', 'magnetised', 'magnetized', 'magnetise', 'magnetize'],
      V('flux density decreases', 'flux density is lower', 'flux density is smaller', 'flux density is reduced', 'field decreases', 'field is lower', 'field is smaller', 'field is weaker', 'weaker field', 'smaller field', 'lower field', 'field is reduced', 'reduced field', 'shields', 'shielding', 'screens', 'screening')),
 B2=AO(['torque', 'τ', 'turning effect', 'moment', 'couple', 'amplitude', 'maximum torque', 'force'], ['increase', 'greater', 'larger', 'higher', 'bigger', 'more', 'stronger', 'rise', 'amplif', 'multipl', 'bigger', 'large'],
       V('torque decreases', 'torque is lower', 'torque is smaller', 'torque is reduced', 'torque is less', 'less torque', 'smaller torque', 'lower torque', 'reduced torque', 'torque decrease', 'torque would decrease', 'torque will decrease', 'torque stays the same', 'torque is the same', 'torque remains the same', 'torque is unchanged', 'torque unchanged', 'no change in torque', 'no change to torque', 'torque does not change', 'torque doesnt change', 'same torque', 'torque would be the same', 'torque will be the same', 'torque is constant', 'torque is zero', 'torque would be zero', 'no torque', 'torque is less', 'amplitude decreases', 'amplitude is lower', 'amplitude is smaller', 'amplitude is reduced', 'amplitude is less')),
 U='The ferrous core increases the magnetic flux density (field strength) in the coil, so the amplitude of the torque (torque for a given angle) increases.',
 V='A ferrous (iron) core becomes magnetised and concentrates the magnetic flux, so the magnetic flux density at the coil is larger. The force on the sides of the coil (F = BILN) is then larger, so the torque at every angle, and the amplitude of the torque, increases.'))
ALL += question(LV, '9702_s25_p44_q6', PAPER, 'calculation', 'Magnetic fields', P6, G6, 'Force and torque on a current-carrying coil in a uniform magnetic field.', parts)

# ====================================================================== Q8  Bridge rectifier and smoothing
G8 = G_('sf', 'ex', 'sci', 'us', GRID=GRID, BRIDGE=BRIDGE, CRV=CRV, RECT=RECT,
  r='+rp.toFixed(2)', pc='Math.round(r*100)', mn='1-r',
  tauT='(0.5-Math.acos(1-r)/(2*Math.PI))/Math.log(1/(1-r))', Td='0.5-Math.acos(1-r)/(2*Math.PI)',
  Tdk1='ex(Td,2)', Tdk2='ex(Td,1)', Tds='sf(Td,2)', tk1='ex(tauT,2)', tk2='ex(tauT,3)', ts='sf(tauT,2)', mns='sf(mn,2)', lnr='sf(Math.log(1/(1-r)),3)', mnk='ex(mn,2)',
  fa="['0000','1111','1010','1000']",
  cia='Math.floor(cipa)', ca="(()=>{const a=[];let j=0;const bad=['1111','1010','1000'];for(let q=0;q<4;q++)a.push(BRIDGE(q===cia?'0000':bad[j++]));return a})()",
  ba0='ca[0]', ba1='ca[1]', ba2='ca[2]', ba3='ca[3]',
  gr="(se)=>GRID({W:380,H:270,x0:0,x1:2.5,xs:0.5,xn:10,y0:0,y1:1.2,ys:0.2,yn:5,xl:'t / T',yl:'V / V0',series:[{pts:RECT,w:1.3,dash:'3,3'}].concat(se)})",
  cib='Math.floor(cipb)',
  cb="(()=>{const a=[];const bad=[CRV(Math.min(0.85,2*r),0),CRV(r*0.4,0),CRV(r,0.25)];let j=0;for(let q=0;q<4;q++)a.push(gr([{pts:q===cib?CRV(r,0):bad[j++],w:2.4}]));return a})()",
  bb0='cb[0]', bb1='cb[1]', bb2='cb[2]', bb3='cb[3]',
  fig82="GRID({W:380,H:270,x0:0,x1:2.5,xs:0.5,xn:10,y0:0,y1:1.2,ys:0.2,yn:5,xl:'t / T',yl:'V / V0',series:[{pts:RECT,w:1.3,dash:'3,3'}]})",
  fig83="GRID({W:380,H:270,x0:0,x1:2.5,xs:0.5,xn:10,y0:0,y1:1.2,ys:0.2,yn:5,xl:'t / T',yl:'V / V0',series:[{pts:RECT,w:1.3,dash:'3,3'},{pts:CRV(r,0),w:2.4}]})")
P8 = {'cipa': [0, 3.9], 'cipb': [0, 3.9], 'rp': [0.32, 0.45]}
parts = []
parts.append(dict(pi=0, type='explain',
 K=lab('(a)') + 'The circuit diagram of a bridge rectifier has four empty positions for diodes. The input is an alternating supply. The load resistor is connected between A and B.<br><br>Which diagram shows the bridge rectifier correctly completed so that the point A is at a positive potential with respect to point B?',
 U='Four diodes, one in each gap, all pointing in the same direction round the bridge: the diodes joined to C point away from C, and the diodes joined to D point towards D (left to right).',
 V='For A (joined to D) to be positive, current must leave the supply through a diode pointing towards D and return to the supply through a diode pointing away from C (B is joined to C). So every diode points left to right: the two joined to C point away from C and the two joined to D point towards D.',
 **choice(2, 'ba', 'cia')))
parts.append(dict(pi=1, type='explain',
 K=lab('(b)') + 'The variation with time <i>t</i> of the potential difference (p.d.) <i>V</i> across the load resistor is shown in Fig. 8.2.${fig82}A capacitor is now connected between points C and D of the bridge rectifier. This results in smoothing of the p.d. across the load resistor. The difference between the maximum and minimum values of the smoothed p.d. is ${pc}% of the peak p.d. <i>V</i><sub>0</sub>.<br><br>(i) Which graph shows the variation of the potential difference <i>V</i> across the load resistor with time <i>t</i> from <i>t</i> = 0.5<i>T</i> to <i>t</i> = 2.0<i>T</i>? (The dotted line is the p.d. without the capacitor.)',
 U='Exponential decay from each peak (at 0.5T, 1.0T, 1.5T) until the line meets the next rising part of the dotted curve, rising along the dotted line from each minimum to the next peak (at 1.0T, 1.5T, 2.0T); the minimum V is ${mns} V₀.',
 V='The capacitor holds the p.d. up as it discharges exponentially from each peak, until the rectified supply (dotted line) rises above the capacitor p.d. again. The difference between maximum and minimum is ${pc}% of V₀, so the minimum is (1 − ${r}) V₀ = ${mns} V₀. The line then follows the dotted curve up to the next peak.',
 **choice(3, 'bb', 'cib')))
parts.append(dict(pi=2, type='calculation',
 K=lab('(b)') + '(ii) The correct smoothed line from (b)(i) is shown in Fig. 8.3.${fig83}Use the line to determine, in terms of <i>T</i>, the time constant of the smoothing circuit. Give your answer as a number multiplied by T, for example &ldquo;0.5T&rdquo;.',
 C1=AO(['${Tdk1}', '${Tdk2}']),
 C2=AO(['v=v0e', 'v=v0exp', 'v0e^', 'v0exp', 'e^(-t', 'e^(−t', 'e^-t', 'e^−t', 'exp(-t', 'exp(−t', 'e-t/', 'e−t/', 'e^(-', 'e^(−', 'ln(${mnk}', 'ln${mnk}', 'ln(1/${mnk}', 'ln(1/(1-', 'ln(1/(1−', 'ln(1-', 'ln(1−', 'ln${mns}', 'ln(${mns}', 'ln(1/${mns}', 'ln(${mn}', 'ln(1/${mn}', 'ln${mn}', 'v/v0=e', 'v/v0=exp']),
 A=AO(['${tk1}', '${tk2}'], ['t']), tolerance='7',
 U='From the graph, the discharge time (from V₀ to ${mns} V₀) = ${Tds}T. ${mns} V₀ = V₀ exp(−${Tds}T / τ), so ln(${mns}) = −${Tds}T / τ and τ = ${ts}T',
 V='Read the time for the p.d. to fall from its peak V₀ (at 0.5T) to its minimum ${mns} V₀ where it meets the rising curve: about ${Tds}T. Using V = V₀ exp(−t/τ): ${mns} V₀ = V₀ exp(−${Tds}T/τ), so τ = ${Tds}T / ln(1/${mns}) = ${ts}T.'))
parts.append(dict(pi=3, type='explain',
 K=lab('(b)') + '(iii) The capacitor is replaced by a capacitor of larger capacitance. State and explain the effect on (1) the time constant and (2) the minimum value of the smoothed p.d.',
 B=AO(['time constant', 'τ', 'tau', 'rc'], ['increase', 'greater', 'larger', 'longer', 'bigger', 'more', 'higher', 'rise', 'rc is greater', 'rc is larger', 'rc is bigger', 'rc increases', 'rc will increase', 'rc would increase', 'rc gets larger', 'rc gets bigger', 'rc gets greater'],
      V('time constant decreases', 'time constant is lower', 'time constant is smaller', 'time constant is shorter', 'time constant is less', 'time constant is reduced', 'time constant reduces', 'time constant decrease', 'time constant would decrease', 'time constant will decrease', 'time constant gets smaller', 'time constant gets shorter', 'time constant gets lower', 'time constant gets less', 'time constant stays the same', 'time constant is the same', 'time constant remains the same', 'time constant is unchanged', 'time constant unchanged', 'no change in time constant', 'no change to time constant', 'time constant does not change', 'time constant doesnt change', 'time constant is constant', 'τ decreases', 'τ is lower', 'τ is smaller', 'τ is shorter', 'τ is less', 'τ is reduced', 'τ stays the same', 'τ is the same', 'τ remains the same', 'τ is unchanged', 'τ does not change', 'τ doesnt change', 'tau decreases', 'tau is lower', 'tau is smaller', 'tau is shorter', 'tau is less', 'tau is reduced', 'tau stays the same', 'tau is the same', 'tau remains the same', 'tau is unchanged', 'tau does not change', 'tau doesnt change', 'rc decreases', 'rc is lower', 'rc is smaller', 'rc is less', 'rc is reduced', 'rc stays the same', 'rc is the same', 'rc remains the same', 'rc is unchanged', 'rc does not change', 'rc doesnt change')),
 B2=AO(['minimum', 'min', 'lowest', 'ripple', 'difference between', 'variation', 'fluctuation', 'smoother', 'smoothing', 'less variation', 'smaller variation', 'p.d. falls less', 'falls less', 'drops less', 'decreases less', 'discharges less', 'discharges more slowly', 'discharges slower', 'discharge is slower', 'discharge slower', 'falls more slowly', 'falls slower', 'drops more slowly', 'drops slower', 'decays more slowly', 'decays slower', 'decay is slower', 'decay slower', 'slower discharge', 'slower decay', 'slower fall', 'slower drop', 'less discharge', 'less decay', 'less fall', 'less drop', 'flatter', 'higher min', 'larger min', 'greater min', 'bigger min', 'min is higher', 'min is larger', 'min is greater', 'min is bigger', 'minimum is higher', 'minimum is larger', 'minimum is greater', 'minimum is bigger', 'minimum value is higher', 'minimum value is larger', 'minimum value is greater', 'minimum value is bigger', 'minimum increases', 'minimum value increases', 'minimum rises', 'minimum value rises', 'minimum would increase', 'minimum will increase', 'minimum value would increase', 'minimum value will increase'],
       ['larger', 'higher', 'greater', 'bigger', 'increase', 'rise', 'smaller', 'less', 'lower', 'reduce', 'decrease', 'slower', 'slowly', 'flatter', 'smoother', 'closer', 'nearer', 'near', 'peak', 'v0', 'p.d.'],
       V('minimum decreases', 'minimum is lower', 'minimum is reduced', 'minimum reduces', 'minimum would decrease', 'minimum will decrease', 'minimum value decreases', 'minimum value is lower', 'minimum value is reduced', 'minimum value reduces', 'minimum value would decrease', 'minimum value will decrease', 'min decreases', 'min is lower', 'min is reduced', 'min reduces', 'lower minimum', 'smaller minimum', 'reduced minimum', 'lower min', 'smaller min', 'reduced min', 'minimum stays the same', 'minimum is the same', 'minimum remains the same', 'minimum is unchanged', 'minimum unchanged', 'no change in minimum', 'no change to minimum', 'minimum does not change', 'minimum doesnt change', 'minimum is constant', 'more ripple', 'greater ripple', 'larger ripple', 'bigger ripple', 'ripple increases', 'more variation', 'greater variation', 'larger variation', 'bigger variation', 'variation increases', 'more fluctuation', 'greater fluctuation', 'larger fluctuation', 'bigger fluctuation', 'fluctuation increases', 'discharges faster', 'discharges more quickly', 'discharges more rapidly', 'discharge is faster', 'discharge faster', 'falls faster', 'falls more quickly', 'falls more rapidly', 'drops faster', 'drops more quickly', 'drops more rapidly', 'decays faster', 'decays more quickly', 'decays more rapidly', 'decay is faster', 'decay faster', 'faster discharge', 'faster decay', 'faster fall', 'faster drop')),
 U='The time constant increases (τ = RC, C is larger). The p.d. falls more slowly between peaks, so the minimum value is larger (the difference between maximum and minimum is smaller).',
 V='Time constant τ = RC, so a larger C gives a larger τ. The capacitor then discharges more slowly between peaks, so the p.d. falls by less: the minimum value of the smoothed p.d. is larger and the ripple (difference between maximum and minimum) is smaller.'))
ALL += question(LV, '9702_s25_p44_q8', PAPER, 'calculation', 'Alternating currents', P8, G8, 'A bridge rectifier with a smoothing capacitor.', parts)

# ---------------------------------------------------------------- write CSV
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/s25p44/newb.csv'
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(HDR)
    for r in ALL: w.writerow([r[h] for h in HDR])
json.dump(ALL, open(out.replace('.csv', '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(ALL), 'rows ->', out)
