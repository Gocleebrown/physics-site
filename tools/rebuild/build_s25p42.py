##v1  A2 9702/42 May/June 2025 (s25) -- unattended run, built from the real QP + MS (not the model answer).
#   python3 build_s25p42.py out.json      (rows for the questions that fit; held questions are listed at the bottom)
#   Every keyword comes from a mark-scheme line (MS ref in the comment above each part). Nothing is copied from the CIE images.
#   Lessons from the earlier checks (check tab) are applied: show-that A marks need the substitution, no short substring
#   keywords, vetoes for reversed statements, MS substitution lines are reachable, no unit-less wrong units, no unevaluated ${f..} figure functions.
import json, sys, itertools
sys.path.insert(0, '.')
from rowlib import *
from jshelpers import GSVG

LV = 'A2'; PAPER = '9702_s25_p42'
def lab(s): return '<b>' + s + '</b> '
def kwv(*alts): return '|'.join(dict.fromkeys(alts))
def uniq(xs): return list(dict.fromkeys(xs))
def vet(*xs): return ['not:' + x for x in xs]

SF = "(x,n)=>String(+x.toPrecision(n))"
EX = "(x,d)=>x.toExponential(d).replace('e+','e')"
US = "(n)=>String(n).replace(/-/g,'⁻').replace(/[0-9]/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d])"
SCI = "(x,d)=>{const p=x.toExponential(d).split('e');return p[0]+' × 10'+us(+p[1])}"
PF = "(x,n)=>{const s=x.toPrecision(n);return /e/.test(s)?String(+s):s}"   # keeps trailing zeros (8.0 stays 2 s.f.)
TX = "(x,d)=>{const p=x.toExponential(d).split('e');return p[0]+'×10^'+(+p[1])}"    # 4.38×10^6
XX = "(x,d)=>{const p=x.toExponential(d).split('e');return p[0]+'x10^'+(+p[1])}"    # 4.38x10^6
BASE = {'pf': PF, 'sf': SF, 'ex': EX, 'us': US, 'sci': SCI, 'tx': TX, 'xx': XX}
def G_(*names, **more):
    g = {n: BASE[n] for n in names}
    g.update(more)
    return g

CHOICE = dict(answerType='imageChoice')
def choice(opt, ci, marks):
    d = dict(CHOICE)
    d['imageOptions'] = '["${%s0}","${%s1}","${%s2}","${%s3}"]' % ((opt,) * 4)
    d['correctImageIndex'] = '${%s}' % ci
    d['imageChoiceMarks'] = str(marks)
    return d
def optsjs(mk, ks, ci):
    # four options; the correct one ('ok') sits at index ci, the three wrong kinds fill the other places
    return "(()=>{const a=[];let j=0;for(let q=0;q<4;q++)a.push(q===%s?%s('ok'):%s(%s[j++]));return a})()" % (ci, mk, mk, ks)

def typed_units_jkgk():
    """J kg^-1 K^-1 typed in many ways (spaces are ignored by the matcher, so none are listed)"""
    out = []
    for t in ['k', 'c', '°c']:
        for sep in ['', '·', '.', '*', 'x']:
            for ex in ['-1', '^-1']:
                out.append('j' + sep + 'kg' + ex + sep + t + ex)
                out.append('j' + sep + t + ex + sep + 'kg' + ex)
        for s in ['j/kg' + t, 'j/(kg' + t + ')', 'j/(kg·' + t + ')', 'j/(kg.' + t + ')', 'j/kg/' + t, 'j/(kg*' + t + ')', 'j/kg·' + t, 'j/kg.' + t, 'j/kg*' + t]:
            out.append(s)
    out += ['jperkgperk', 'joulesperkilogramperkelvin', 'joule per kilogram per kelvin', 'joules per kilogram per kelvin', 'joule per kilogram per degree', 'joules per kilogram per degree', 'joule per kilogram per °c', 'joules per kilogram per °c', 'j per kg per k', 'j per kg per °c', 'j per kg per c']
    return uniq(out)

ALL = []
HELD = [
 ('9702_s25_p42_q4', 'Q4 Kinetic theory of gases: pVA = NBT (meaning of T, identify B), pV = 1/3 Nm<c^2> (meanings of m and <c^2>), derive E_K in terms of A, B and T, sketch r.m.s. speed against T (8 marks)',
  'Part (b)(ii) is a derivation whose answer is an algebraic expression in the symbols A, B and T (E_K = 3BT/2A) with a method mark for the intermediate step NBT/A = 1/3 N m<c^2>. The engine matches numbers and keywords, not algebra, so correct forms (3BT/2A, 3BT/(2A), (3/2)BT/A, 1.5BT/A) would have to be listed one by one and wrong forms could be credited. Same reason w25 p42 q4 and w25 p43 q1 were held.',
  'Decide whether symbolic-expression answers can be marked by keyword (accepting 3BT/2A and its typed variants), or leave Q4 out.'),
 ('9702_s25_p42_q5', 'Q5 Simple harmonic motion of a block on a spring: definition, period and amplitude from v = 0.56 cos 16t, equation for v in terms of x, sketch v against x (Fig 5.1) (9 marks)',
  'Part (b)(iii) asks for the equation v = ±16 sqrt(0.035^2 - x^2), an algebraic expression with numbers and the symbol x. Typed forms (16*sqrt(0.035^2-x^2), 16√(0.001225-x²), ω√(x0²-x²) with values) cannot be matched reliably by keyword, and the sign and the square-root form are easy to credit wrongly. Same reason as s25 p42 q4. The sketch (b)(iv) would be a pick-one-of-4 ellipse and was not the problem.',
  'Decide whether symbolic-expression answers can be marked by keyword, or leave Q5 out. If approved, the other parts are straightforward.'),
 ('9702_s25_p42_q9', 'Q9 Photoelectric effect: statement of the effect, explanation with photons of why the stopping voltage depends on frequency, three quantitative conclusions from Fig 9.2 (I against V) and Fig 9.3 (V_S against f) (8 marks)',
  'Part (b)(ii) is "any three of six" quantitative conclusions read from two graphs (threshold frequency, threshold wavelength, work function, Planck constant, photon rate, power) written in one box. The engine matches numbers anywhere in the answer, so it cannot tie each value to its quantity (a swapped value would be credited), and strict word-and-number pairing would refuse correct typed forms. Same reason as w25 p44 q4. It also needs two figures drawn from parameters with a gradient and an intercept to read.',
  'Decide whether Q9(b)(ii) may be split into separate boxes (one per quantity), or accept loose number matching, or leave Q9 out.'),
 ('9702_s25_p42_q10', 'Q10 Radioactive decay: meaning of spontaneous, complete Table 10.1 (half-life, decay constant, initial activity, initial number of nuclei for X and Y) from Fig 10.1, time at which the activities are equal, count rate less than activity (9 marks)',
  'Table 10.1 is a table of algebraic expressions in A and T (2T, ln2/2T, 8AT/ln2, 3AT/ln2, ...). The engine has no algebra matching, the table cells would have to list every typed form of each expression, and a symbolic table cannot be randomised in any useful way. The activity-time figure (Fig 10.1) would also have to be redrawn. Same reason as w25 p43 q1. Whole question held.',
  'Decide whether a table of expressions may be marked by listed typed forms, or whether to replace the table by numeric parts (a rewording), or leave Q10 out.'),
]

# =====================================================================================================
# Q1  Bicycle: radian, angular speed, period, chain geometry     MS 1(a) B1 | (b)(i) C1 A1 | (ii) C1 A1 | (iii) A1 | (iv) C1 A1 | (c) B1 B1  = 10
# =====================================================================================================
G1 = G_('pf', 'sf', 'ex',
  rs='Math.round(rsp)/1000', rL='Math.round(rLp)/100', rw='Math.round(rwp)/100', v='Math.round(vp)',
  rs2='pf(rs,2)', rL2='pf(rL,2)', rw2='pf(rw,2)', rs76='pf(2*rs,2)',
  w='v/rw', ws='pf(w,2)', w3='pf(w,3)',
  T='2*Math.PI/w', Ts='pf(T,2)', T3='pf(T,3)', Tr='2*Math.PI/(+ws)', Trs='pf(Tr,2)',
  d='2*Math.PI*rs', ds='pf(d,2)', d3='pf(d,3)',
  an='(+ds)/rL', ans='pf(an,2)', ae='d/rL', aes='pf(ae,2)', an3='pf(an,3)')
P1 = {'rsp': [31.5, 46.5], 'rLp': [11.5, 18.5], 'rwp': [39.5, 51.5], 'vp': [11.5, 20.5]}
parts = []
parts.append(dict(pi=0, type='definition',    # MS 1(a): B1 angle (subtended at centre of a circle) when arc (length) = radius
 K=lab('(a)') + 'Define the radian.',
 B=andor(['angle'], ['arc'], ['radius'], ['equal', 'same'] , vet('arc/radius', 'arc length/radius', 'arc length divided by', 'arc divided by', 'arc length over', 'arc over the radius', 'length/radius', 'length divided by the radius', 'length divided by radius', 's/r', 'arc length ÷', 'arc ÷', 'circumference', 'diameter', 'twice the radius', '2 x radius', 'arc length = 2')),
 U='One radian is the angle subtended at the centre of a circle by an arc whose length is equal to the radius of the circle.',
 V='The radian is the angle (subtended at the centre of a circle) when the arc length equals the radius, so angle in radians = arc length / radius.'))
parts.append(dict(pi=1, type='calculation',   # MS 1(b)(i): C1 v = r w ; A1 w = 17/0.46 = 37 rad s-1
 K=lab('(b)(i)') + 'The rear wheel of a bicycle has radius ${rw2} m. The wheel is connected to the pedals by a chain that passes around two cogs (toothed wheels). The small cog has radius ${rs2} m and is fixed to the rear wheel so that it rotates with the wheel. The large cog has radius ${rL2} m and is fixed to the pedals so that it rotates with them.<br><br>The bicycle is pedalled so that it moves in a straight line at a constant speed of ${v} m s<sup>−1</sup>.<br><br>Calculate the angular speed of the rear wheel.',
 C1=kwv('v=rω', 'v=ωr', 'ω=v/r', 'ω=v÷r', 'v=rw', 'v=wr', 'w=v/r', 'v/r', 'v÷r', 'v=r*ω', 'v=ω*r', 'v=rxω', 'v=ωxr', 'v=omegar', 'v=romega', 'omega=v/r', 'v=r*omega', 'v=omega*r',
        '${v}/${rw2}', '${v}÷${rw2}', '${v}/${rw}', '${v}÷${rw}', '${v}/(${rw2})', 'v/${rw2}', '${v}/r'),
 A='${ws}|${w3}', tolerance='1',
 U='ω = v / r = ${v} / ${rw2} = ${ws} rad s⁻¹',
 V='The rear wheel rolls without slipping, so the speed of the bicycle is the speed of the rim: v = rω. The wheel radius is ${rw2} m (not the cog radius).'))
parts.append(dict(pi=2, type='calculation',   # MS 1(b)(ii): C1 T = 2 pi r / v or T = 2 pi / w ; A1 0.17 s
 K=lab('(b)(ii)') + 'Calculate the period of rotation of the small cog.',
 C1=kwv('T=2πr/v', 'T=2πr÷v', 'T=2π/ω', 'T=2π÷ω', 'T=2pir/v', 'T=2pi/w', 'T=2pi/omega', 'T=2pi r/v', '2πr/v', '2π/ω', '2π÷ω', '2pi/w', '2π/${ws}', '2π÷${ws}', '2pi/${ws}', '2x π/${ws}', '2xπ/${ws}', '2xπ÷${ws}', '2*π/${ws}', '2×π/${ws}',
        '2π×${rw2}/${v}', '2πx${rw2}/${v}', '2π*${rw2}/${v}', '2π${rw2}/${v}', '2×π×${rw2}/${v}', '2xπx${rw2}/${v}', '2*π*${rw2}/${v}', '2pi×${rw2}/${v}', '2pix${rw2}/${v}', '2pi*${rw2}/${v}', '2π/${w3}', '2×π/${w3}', '2xπ/${w3}', 't=1/f', 't=2π/ω'),
 A='${Ts}|${T3}|${Trs}', tolerance='2',
 U='T = 2π / ω = 2π / ${ws} = ${Trs} s   (or T = 2πr / v = 2π × ${rw2} / ${v} = ${Ts} s)',
 V='One rotation turns through 2π rad, so T = 2π/ω; equivalently T = 2πr/v with the radius of the wheel. The small cog is fixed to the wheel, so it has the same period.'))
parts.append(dict(pi=3, type='calculation',   # MS 1(b)(iii): A1 distance = 2 pi x 0.038 = 0.24 m  (show that: the substitution is needed)
 K=lab('(b)(iii)') + 'Show that the distance moved by a point X on the chain during one full rotation of the small cog is ${ds} m.',
 A=andor(['${ds}', '${d3}'],
         ['2π', '2×π', '2xπ', '2*π', '2pi', '2×3.14', '2x3.14', '2*3.14', '6.28', 'π×${rs76}', 'πx${rs76}', 'π*${rs76}', '${rs76}π', '${rs76}×π', '${rs76}xπ', '${rs76}*π', '${rs76}pi', 'πd', 'π×d', 'pi×${rs76}', 'pix${rs76}'],
         ['${rs2}', '${rs76}']),
 U='distance = circumference of the small cog = 2πr = 2π × ${rs2} = ${ds} m',
 V='Point X on the chain moves through one circumference of the small cog in one rotation: 2π × ${rs2} m = ${d3} m, which is ${ds} m to 2 s.f. The substitution of the radius into 2πr has to be shown.'))
parts.append(dict(pi=4, type='calculation',   # MS 1(b)(iv): C1 angle = arc length / radius ; A1 = 0.24/0.15 = 1.6 rad
 K=lab('(b)(iv)') + 'The chain does not slip. Determine the angle, in rad, through which the large cog rotates while the small cog makes one full rotation.',
 C1=kwv('θ=s/r', 'θ=l/r', 'θ=arc/r', 'angle=s/r', 'angle=arc/r', 'angle=arclength/radius', 'angle=arclength/r', 'angle=l/r', 'θ=arclength/radius', 'θ=arc length/radius', 's=rθ', 'l=rθ', 'arc=rθ', 'arclength=rθ', 's=θr', 'arc=θr',
        'angle=arc length÷radius', 'θ=s÷r', '${ds}/${rL2}', '${ds}÷${rL2}', '${d3}/${rL2}', '${d3}÷${rL2}', '${ds}/(${rL2})', 'd/${rL2}', '${ds}/r', '${d}/${rL2}', '2π×${rs2}/${rL2}', '2πx${rs2}/${rL2}', '2π*${rs2}/${rL2}', '${rs2}/${rL2}', '${rs2}÷${rL2}'),
 A='${ans}|${aes}|${an3}', tolerance='3',
 U='angle = arc length / radius = ${ds} / ${rL2} = ${ans} rad',
 V='The chain moves ${ds} m over the large cog as well, so the angle turned is arc length / radius = ${ds} / ${rL2}.'))
parts.append(dict(pi=5, type='explain',       # MS 1(c): B1 X moves through a smaller distance in the same time / linear speed of chain decreases ; B1 angular speed (of pedals) decreases
 K=lab('(c)') + 'The chain of the bicycle in (b) is moved onto a smaller cog fixed to the rear wheel. The speed of the bicycle does not change.<br><br>Explain, without calculation, the effect of this change on the angular speed of the pedals.',
 B=kwv('smaller distance in the same time', 'smaller distance in same time', 'smaller distance in a given time', 'smaller distance each second', 'smaller distance per second', 'smaller distance in one second', 'shorter distance in the same time', 'shorter distance in same time', 'shorter distance in a given time', 'less distance in the same time', 'less distance in same time', 'less distance in a given time', 'less distance each second', 'less distance per second', 'shorter distance per second', 'shorter distance each second',
       'linear speed of the chain decreases', 'linear speed of the chain is lower', 'linear speed of the chain is smaller', 'linear speed of the chain is less', 'linear speed of the chain reduces', 'linear speed of the chain is reduced', 'linear speed of the chain is slower', 'linear speed of the chain decreased',
       'speed of the chain decreases', 'speed of chain decreases', 'speed of the chain is lower', 'speed of the chain is smaller', 'speed of the chain is less', 'speed of the chain reduces', 'speed of the chain is reduced', 'speed of the chain is slower', 'chain speed decreases', 'chain speed is lower', 'chain speed is smaller', 'chain speed is less', 'chain speed reduces', 'chain speed is reduced',
       'speed of point x decreases', 'speed of x decreases', 'linear speed of point x decreases', 'linear speed of x decreases', 'speed of point x is lower', 'speed of point x is smaller', 'speed of x is lower', 'speed of x is smaller', 'linear speed decreases', 'linear speed is lower', 'linear speed is smaller', 'linear speed reduces',
       'speed of the cogs decreases', 'speed of both cogs decreases', 'speed of the cog decreases', 'linear speed of the cogs decreases', 'linear speed of both cogs decreases', 'linear speed of the cog decreases', 'speed of the circumference of both cogs decreases', 'speed of the circumference of the cogs decreases', 'linear speed of the circumference of both cogs decreases', 'linear speed of the circumference of the cogs decreases', 'linear speed of the circumference of the smaller cog is lower', 'speed of the circumference decreases',
       'chain moves slower', 'chain moves more slowly', 'chain moves at a slower', 'chain moves at a lower', 'chain travels slower', 'chain travels more slowly', 'chain slows down', 'chain slows', 'chain moves with a lower', 'chain moves with a smaller'),
 B2=andor(['angular speed', 'angular velocity', 'angular frequency', 'rotational speed', 'rate of rotation', 'rotation rate', 'rotate slower', 'rotates slower', 'rotate more slowly', 'rotates more slowly', 'pedals turn slower', 'pedals turn more slowly', 'pedals rotate slower', 'pedals rotate more slowly', 'pedals slow'], ['decreas', 'reduc', 'smaller', 'lower', 'less', 'slower', 'slow down', 'slows'],
          vet('angular speed increases', 'angular speed of the pedals increases', 'angular speed of pedals increases', 'angular speed of the pedal increases', 'increase in angular speed', 'angular speed is larger', 'angular speed gets bigger', 'angular speed is greater', 'angular speed goes up', 'angular speed is higher', 'angular speed will increase', 'angular speed would increase', 'angular speed is increased', 'pedals rotate faster', 'pedals turn faster', 'pedals spin faster', 'pedals rotate more quickly', 'pedals turn more quickly', 'pedals move faster', 'pedals go faster', 'angular speed doubles')),
 U='The chain moves more slowly (point X moves through a smaller distance in the same time, because the linear speed of the circumference of the smaller cog is lower for the same wheel rotation), so the angular speed of the pedals decreases.',
 V='Linear speed of the chain = (angular speed of the rear wheel) × (radius of the rear cog). The wheel turns at the same rate, so a smaller rear cog gives a smaller chain speed; the chain speed is also the radius of the large cog times the angular speed of the pedals, so the pedals turn more slowly.'))
ALL += question(LV, '9702_s25_p42_q1', PAPER, 'calculation', 'Circular motion', P1, G1, 'Bicycle gears and angular speed', parts)

# =====================================================================================================
# Q2  Gravitational and magnetic fields of the Earth     MS 2(a)(i) B1 B1 | (ii) B1 B1 | (b)(i) B1 | (ii) B1 B1 | (c)(i) B1 B1 | (ii) B3 = 12
# =====================================================================================================
ER = r"""(kind)=>{const W=300,H=300,cx=150,cy=150,R=40;
const t=(mir?-1:1)*tilt*Math.PI/180,ux=Math.sin(t),uy=-Math.cos(t),wx=Math.cos(t),wy=Math.sin(t),f=v=>v.toFixed(1);
const ln=(a,b,c,d,w,da)=>'<line x1="'+f(a)+'" y1="'+f(b)+'" x2="'+f(c)+'" y2="'+f(d)+'" stroke="#000" stroke-width="'+(w||1.5)+'"'+(da?' stroke-dasharray="'+da+'"':'')+'/>';
const ar=(x,y,a)=>{const L=11,w=4.5,bx=x-L*Math.cos(a),by=y-L*Math.sin(a);return '<polygon points="'+f(x)+','+f(y)+' '+f(bx+w*Math.sin(a))+','+f(by-w*Math.cos(a))+' '+f(bx-w*Math.sin(a))+','+f(by+w*Math.cos(a))+'" fill="#000"/>';};
const pl=p=>'<polyline fill="none" stroke="#000" stroke-width="1.5" points="'+p.map(q=>f(q[0])+','+f(q[1])).join(' ')+'"/>';
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" style="max-width:100%;height:auto" font-family="Arial,sans-serif" font-size="16"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
const earth='<circle cx="'+cx+'" cy="'+cy+'" r="'+R+'" fill="#eef3f8" stroke="#000" stroke-width="2"/>';
const bar=()=>{const a=0.93*R,b=5,k=[[a,b],[a,-b],[-a,-b],[-a,b]].map(q=>[cx+q[0]*ux+q[1]*wx,cy+q[0]*uy+q[1]*wy]);return '<polygon points="'+k.map(q=>f(q[0])+','+f(q[1])).join(' ')+'" fill="#fff" stroke="#000" stroke-width="1.6"/><circle cx="'+f(cx+R*ux)+'" cy="'+f(cy+R*uy)+'" r="3" fill="#000"/><circle cx="'+f(cx-R*ux)+'" cy="'+f(cy-R*uy)+'" r="3" fill="#000"/>';};
const axl=()=>ln(cx+R*ux,cy+R*uy,cx+135*ux,cy+135*uy)+ar(cx+(R+4)*ux+0.0,cy+(R+4)*uy,Math.atan2(-uy,-ux))+ln(cx-R*ux,cy-R*uy,cx-135*ux,cy-135*uy)+ar(cx-125*ux,cy-125*uy,Math.atan2(-uy,-ux));
const dip=(L,side)=>{const p=[],pm=Math.asin(Math.sqrt(R/L));for(let i=0;i<=60;i++){const ph=pm+(Math.PI-2*pm)*i/60,r=L*Math.sin(ph)*Math.sin(ph);p.push([cx+r*(Math.cos(ph)*ux+Math.sin(ph)*side*wx),cy+r*(Math.cos(ph)*uy+Math.sin(ph)*side*wy)]);}return p;};
const mid=p=>{const a=p[31],b=p[29];return ar(p[30][0]+(b[0]-a[0])*0.5,p[30][1]+(b[1]-a[1])*0.5,Math.atan2(b[1]-a[1],b[0]-a[0]));};
if(kind==='gok'||kind==='gout'){for(let i=0;i<8;i++){const a=i*Math.PI/4,c=Math.cos(a),n=Math.sin(a);s+=ln(cx+R*c,cy+R*n,cx+138*c,cy+138*n);s+=kind==='gok'?ar(cx+96*c,cy+96*n,a+Math.PI):ar(cx+110*c,cy+110*n,a);}s+=earth;}
else if(kind==='gcirc'){[62,92,124].forEach(r=>{s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+r+'" fill="none" stroke="#000" stroke-width="1.5"/>'+ar(cx+r,cy,Math.PI/2)+ar(cx-r,cy,-Math.PI/2);});s+=earth;}
else if(kind==='gpar'){for(let x=22;x<=280;x+=43){s+=ln(x,8,x,292)+ar(x,70,Math.PI/2)+ar(x,250,Math.PI/2);}s+=earth;}
else{
 if(kind==='bok'){[1.15,1.5,2.2,3.4].forEach(m=>{const L=m*R;[1,-1].forEach(sd=>{const p=dip(L,sd);s+=pl(p)+mid(p);});});s+=axl();}
 else if(kind==='brad'){[-48,-24,24,48].forEach(d=>{const a=d*Math.PI/180;[1,-1].forEach(sg=>{const vx=sg*(ux*Math.cos(a)+wx*Math.sin(a)),vy=sg*(uy*Math.cos(a)+wy*Math.sin(a));s+=ln(cx+R*vx,cy+R*vy,cx+135*vx,cy+135*vy)+(sg>0?ar(cx+(R+14)*vx,cy+(R+14)*vy,Math.atan2(-vy,-vx)):ar(cx+120*vx,cy+120*vy,Math.atan2(vy,vx)));});});s+=axl();}
 else if(kind==='bcirc'){[62,92,124].forEach(r=>{s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+r+'" fill="none" stroke="#000" stroke-width="1.5"/>'+ar(cx+r,cy,Math.PI/2)+ar(cx-r,cy,-Math.PI/2);});}
 else if(kind==='bpar'){[-96,-64,-32,32,64,96].forEach(o=>{const x0=cx+o*wx-140*ux,y0=cy+o*wy-140*uy,x1=cx+o*wx+140*ux,y1=cy+o*wy+140*uy;s+=ln(x0,y0,x1,y1)+ar(cx+o*wx-50*ux,cy+o*wy-50*uy,Math.atan2(-uy,-ux))+ar(cx+o*wx+70*ux,cy+o*wy+70*uy,Math.atan2(-uy,-ux));});}
 s+=earth;
 s+=bar();
 if(kind==='base'||kind==='lsn'||kind==='lns'||kind==='lnn'||kind==='lss'){s+=ln(cx-R,cy,cx+R,cy,1.2,'6,4')+ln(cx,cy-R-22,cx,cy-R,1.2,'2,3')+ln(cx,cy+R,cx,cy+R+22,1.2,'2,3');s+=axl();if(kind==='base')s+='<text x="'+(cx+R+8)+'" y="'+(cy+4)+'" font-size="12">Equator</text><text x="'+(cx+10)+'" y="'+(cy-R-28)+'" font-size="12">axis of rotation</text>';}
 const lt=(k)=>{const top=k[0],bot=k[1];return '<text x="'+f(cx+(R+16)*ux+14)+'" y="'+f(cy+(R+16)*uy+5)+'" font-weight="bold">'+top+'</text><text x="'+f(cx-(R+16)*ux+14)+'" y="'+f(cy-(R+16)*uy+5)+'" font-weight="bold">'+bot+'</text>';};
 if(kind==='lsn')s+=lt('SN');if(kind==='lns')s+=lt('NS');if(kind==='lnn')s+=lt('NN');if(kind==='lss')s+=lt('SS');
}
return s+'</svg>';}"""
G2 = G_('pf', 'sf', 'ex', tilt='Math.round(tp)', mir='Math.floor(mp)', er=ER,
  ci1='Math.floor(c1)', ci2='Math.floor(c2)', ci3='Math.floor(c3)',
  fb="er('base')",
  k1="['gout','gcirc','gpar']", opts1=optsjs('er', 'k1', 'ci1').replace("('ok')", "('gok')"), g10='opts1[0]', g11='opts1[1]', g12='opts1[2]', g13='opts1[3]',
  k2="['lns','lnn','lss']", opts2=optsjs('er', 'k2', 'ci2').replace("('ok')", "('lsn')"), l0='opts2[0]', l1='opts2[1]', l2='opts2[2]', l3='opts2[3]',
  k3="['brad','bcirc','bpar']", opts3=optsjs('er', 'k3', 'ci3').replace("('ok')", "('bok')"), m0='opts3[0]', m1='opts3[1]', m2='opts3[2]', m3='opts3[3]')
P2 = {'tp': [10.5, 22.5], 'mp': [0, 1.99], 'c1': [0, 3.99], 'c2': [0, 3.99], 'c3': [0, 3.99]}
def combos(adjs, preps, places):
    return uniq([a + ' ' + p + ' ' + c for a in adjs for p in preps for c in places])
POLES = ['poles', 'pole', 'magnetic poles', 'magnetic pole']
EQ = ['equator', 'magnetic equator']
STRONG = ['strongest', 'stronger', 'greatest', 'largest', 'highest', 'maximum', 'biggest', 'strong', 'greater', 'larger', 'higher', 'bigger']
WEAK = ['weakest', 'weaker', 'smallest', 'lowest', 'least', 'minimum', 'weak', 'smaller', 'lower']
PREP_AT = ['at the', 'at', 'near the', 'near', 'close to the', 'close to']
PREP_V = ['at the', 'at', 'near the', 'near']
bad_pole_strong = vet(*(combos(WEAK[:7], PREP_V, POLES) + combos(STRONG[:7], PREP_V, EQ)))
bad_eq_weak = vet(*(combos(STRONG[:7], PREP_V, EQ) + combos(WEAK[:7], PREP_V, POLES)))
parts = []
parts.append(dict(pi=0, type='definition',    # MS 2(a)(i): B1 direction of force ; B1 force acting on a (test) mass
 K=lab('(a)(i)') + 'State what is represented by a gravitational field line.',
 B=kwv('direction of force', 'direction of the force', 'direction of the gravitational force', 'direction of gravitational force', 'direction of the resultant force', 'direction in which the force', 'direction in which force', 'direction that the force', 'direction of the force on', 'direction of force on', 'direction of the force that', 'direction of force that', 'direction of the force acting', 'direction of force acting', 'direction the force', *vet('charge', 'electric', 'magnetic')),
 B2=kwv('force on a mass', 'force on any mass', 'force on the mass', 'force on a test mass', 'force on a point mass', 'force on a small mass', 'force on a unit mass', 'force on 1 kg', 'force on a particle of mass', 'force on a body of mass',
        'force acting on a mass', 'force acting on any mass', 'force acting on a test mass', 'force acting on a point mass', 'force acting on a small mass', 'force acting on a unit mass', 'force acting on the mass', 'force exerted on a mass', 'force exerted on any mass', 'force exerted on a test mass', 'force exerted on a small mass', 'force experienced by a mass', 'force experienced by any mass', 'force experienced by a test mass', 'force experienced by a small mass', 'force felt by a mass', 'force felt by a test mass', 'force a mass would', 'force that a mass', 'force that a test mass', 'force that a small mass', 'force which a mass', 'force which acts on a mass', 'force that acts on a mass', 'force that acts on a test mass', 'force the mass', *vet('charge', 'electric', 'magnetic')),
 U='A gravitational field line shows the direction of the gravitational force acting on a test mass placed at that point in the field.',
 V='The tangent to a field line gives the direction of the force that acts on a (small test) mass at that point.'))
parts.append(dict(pi=1, type='imageChoice',   # MS 2(a)(ii): B1 at least four radial lines, equally spaced ; B1 arrows towards the Earth  = 2
 K=lab('(a)(ii)') + 'The Earth may be considered as a uniform sphere.<br><br>Which diagram shows field lines that represent the gravitational field of the Earth outside the Earth?',
 U='At least four radial lines, equally spaced around the Earth, with arrows pointing towards the Earth.',
 V='The field of a uniform sphere outside it is radial (as if all the mass were at the centre). Gravity is attractive, so the arrows point towards the Earth. The lines are equally spaced, so the field has the same strength all around the surface.',
 **choice('g1', 'ci1', 2)))
parts.append(dict(pi=2, type='imageChoice',   # MS 2(b)(i): B1 top pole labelled S and bottom pole labelled N
 K=lab('(b)(i)') + 'The Earth’s magnetic field may be considered as being due to the Earth acting as a long solenoid. The magnetic poles do not align with the geographic poles, which are on the axis of rotation. The diagram shows the solenoid inside the Earth and two magnetic field lines outside it.${fb}Which diagram labels the magnetic poles with the letters N and S to indicate which one is the magnetic N pole and which one is the magnetic S pole?',
 U='The pole at the top (where the field lines enter the Earth) is labelled S and the pole at the bottom (where the field lines leave the Earth) is labelled N.',
 V='Magnetic field lines leave a magnetic N pole and enter a magnetic S pole. The field lines shown enter the Earth at the top and leave it at the bottom, so the top pole is the magnetic S pole and the bottom pole is the magnetic N pole.',
 **choice('l', 'ci2', 1)))
parts.append(dict(pi=3, type='imageChoice',   # MS 2(b)(ii): B1 field pattern at the poles ; B1 field pattern above the equator  = 2
 K=lab('(b)(ii)') + 'Which diagram shows field lines that represent the Earth’s magnetic field outside the Earth?',
 U='The field is like that of a solenoid or a bar magnet: lines leave the surface near the poles approximately perpendicularly, close together, and curve away from the axis; other lines pass above the equator approximately parallel to the surface.',
 V='A solenoid or bar magnet has a dipole field. Near the poles the lines are close together and nearly perpendicular to the surface; above the equator they run roughly parallel to the surface, linking the two hemispheres.',
 **choice('m', 'ci3', 2)))
parts.append(dict(pi=4, type='explain',       # MS 2(c)(i): B1 (around the surface) lines are evenly spaced ; B1 all lines perpendicular to surface or pointing down towards surface
 K=lab('(c)(i)') + 'An observer moves around the surface of the Earth.<br><br>Use your answer in (a)(ii) to explain why the observed gravitational field of the Earth does not vary around the surface.',
 B=kwv('evenly spaced', 'equally spaced', 'even spacing', 'equal spacing', 'uniformly spaced', 'uniform spacing', 'same spacing', 'equal distance apart', 'same distance apart', 'equidistant', 'evenly distributed', 'spaced equally', 'spaced evenly', 'spaced uniformly', 'evenly separated', 'equally separated', 'evenly placed',
       *vet('not evenly', 'not equally', 'unevenly', 'unequally', 'not uniformly', 'not equidistant', 'not the same spacing', 'not spaced equally', 'not spaced evenly', 'not equal spacing', 'not even spacing')),
 B2=kwv('perpendicular to the surface', 'perpendicular to the earth', 'perpendicular at the surface', 'perpendicular to surface', 'normal to the surface', 'normal to surface', 'at right angles to the surface', 'at right angles to surface', 'at 90° to the surface', 'at 90 degrees to the surface', 'lines are perpendicular', 'lines are all perpendicular', 'all perpendicular', 'pointing down towards the surface', 'pointing towards the surface', 'pointing toward the surface', 'pointing to the surface', 'pointing down to the surface', 'pointing down towards the earth', 'pointing towards the earth', 'pointing toward the earth', 'point towards the surface', 'point down towards the surface', 'point towards the earth', 'directed towards the surface', 'directed towards the earth', 'directed down towards the surface', 'pointing down at all', 'pointing downwards at all', 'pointing down at every', 'pointing downwards at every',
        *vet('not perpendicular', 'not at right angles', 'not normal', 'not at 90', 'not all perpendicular', 'not pointing', 'not directed')),
 U='Around the surface the field lines are equally spaced, and all the lines are perpendicular to the surface, pointing down towards the surface, so the field strength is the same everywhere.',
 V='Field lines drawn equally spaced mean that the gravitational field strength has the same value at every point of the surface; the lines being perpendicular to the surface (pointing towards the centre) means that its direction is always downwards.'))
parts.append(dict(pi=5, type='explain',       # MS 2(c)(ii): any three of: strongest at the poles ; weakest near the equator ; up to two of: perpendicular at the poles, parallel near the equator, angle to the surface increases from equator to poles
 K=lab('(c)(ii)') + 'With reference to your answer in (b)(ii), describe how the observed magnetic field of the Earth varies around the surface.',
 B=kwv(*(combos(STRONG, PREP_AT, POLES) + bad_pole_strong)),
 B2=kwv(*(combos(WEAK, PREP_AT, EQ) + bad_eq_weak)),
 B3=kwv('perpendicular to the surface at the poles', 'perpendicular to the surface at poles', 'perpendicular to the surface near the poles', 'perpendicular to the surface at the magnetic poles', 'perpendicular to the surface at both poles', 'perpendicular at the poles', 'perpendicular at the magnetic poles', 'perpendicular at both poles', 'perpendicular near the poles', 'at right angles to the surface at the poles', 'at right angles to the surface near the poles', 'normal to the surface at the poles', 'vertical at the poles', 'vertical near the poles', 'at 90° to the surface at the poles', 'at 90 degrees to the surface at the poles',
        'at the poles the field is perpendicular', 'at the poles the field lines are perpendicular', 'at the poles it is perpendicular', 'at the poles the field is vertical', 'at the poles the field is at right angles', 'at the poles the field is normal', 'at the poles the lines are perpendicular', 'at the poles, perpendicular', 'at the poles perpendicular', 'near the poles the field is perpendicular', 'near the poles the field lines are perpendicular',
        *vet('parallel to the surface at the poles', 'parallel at the poles', 'parallel to the surface near the poles', 'perpendicular to the surface at the equator', 'perpendicular at the equator', 'perpendicular near the equator', 'perpendicular to the surface near the equator', 'at the equator the field is perpendicular', 'at the equator the field lines are perpendicular', 'vertical at the equator', 'vertical near the equator')),
 B4=kwv('parallel to the surface at the equator', 'parallel to the surface near the equator', 'parallel to the surface around the equator', 'parallel at the equator', 'parallel near the equator', 'parallel with the surface at the equator', 'parallel to the earth at the equator', 'horizontal at the equator', 'horizontal near the equator', 'parallel to the surface at the magnetic equator', 'parallel to the surface close to the equator',
        'at the equator the field is parallel', 'at the equator the field lines are parallel', 'at the equator it is parallel', 'at the equator the field is horizontal', 'at the equator the lines are parallel', 'at the equator, parallel', 'near the equator the field is parallel', 'near the equator the field lines are parallel', 'near the equator the field is horizontal', 'near the equator the lines are parallel',
        *vet('perpendicular at the equator', 'perpendicular to the surface at the equator', 'perpendicular near the equator', 'parallel at the poles', 'parallel to the surface at the poles', 'parallel to the surface near the poles', 'at the poles the field is parallel', 'at the poles the field lines are parallel', 'horizontal at the poles')),
 B5=kwv('angle to the surface increases from the equator to the poles', 'angle to the surface increases towards the poles', 'angle to the surface increases from the equator', 'angle to the surface increases as latitude increases', 'angle to the surface increases with latitude', 'angle to the surface increases away from the equator', 'angle to the surface gets larger towards the poles', 'angle to the surface gets bigger towards the poles', 'angle to the surface gets larger from the equator', 'angle to the surface gets bigger from the equator',
        'angle with the surface increases from the equator to the poles', 'angle with the surface increases towards the poles', 'angle with the surface increases with latitude', 'angle between the field and the surface increases towards the poles', 'angle between the field and the surface increases from the equator to the poles', 'angle between the field and the surface increases with latitude', 'angle between the field lines and the surface increases towards the poles', 'angle between the field lines and the surface increases from the equator to the poles', 'angle of the field to the surface increases from the equator to the poles', 'angle of the field to the surface increases towards the poles',
        'angle increases from the equator to the poles', 'angle increases towards the poles', 'angle increases with latitude', 'angle increases away from the equator', 'angle increases as you move from the equator to the poles', 'angle increases as you move towards the poles', 'angle increases as latitude increases',
        'field becomes steeper towards the poles', 'field becomes more perpendicular towards the poles', 'gets steeper towards the poles', 'steeper towards the poles', 'field lines get steeper towards the poles', 'field lines become steeper towards the poles',
        *vet('angle decreases', 'angle to the surface decreases', 'angle with the surface decreases', 'angle between the field and the surface decreases', 'angle gets smaller towards the poles', 'angle to the surface gets smaller towards the poles', 'steeper towards the equator', 'steeper at the equator', 'steeper near the equator')),
 maxMarks='3',
 U='Any three of: the field is strongest at the poles; the field is weakest near the equator; the field is perpendicular to the surface at the poles; the field is parallel to the surface near the equator; the angle between the field and the surface increases from the equator to the poles.',
 V='The field lines are closest together at the poles and furthest apart near the equator, so the field is strongest at the poles and weakest near the equator. At the poles the lines are perpendicular to the surface, near the equator they are parallel to it, and the angle to the surface increases from the equator towards the poles.'))
ALL += question(LV, '9702_s25_p42_q2', PAPER, 'conceptual', 'Gravitational fields,Magnetic fields', P2, G2, 'Gravitational and magnetic fields of the Earth', parts)

# =====================================================================================================
# Q3  Heating a metal block: first law and specific heat capacity     MS 3(a) B1 B1 | (b)(i) C1 A1 | (ii) A1 | (iii) C1 A1 | (iv) B1 B1 | (v) B1 C1 A1 | (c) B1 = 13
# =====================================================================================================
G3 = G_('pf', 'sf', 'ex', 'us', 'sci', 'tx', 'xx',
  V0='+(Vp+Math.floor(j1)/1000).toPrecision(4)', rho0='+(rp+Math.floor(j2)/1000).toPrecision(4)', rho5='+(rho0*(1-fp)).toPrecision(4)',
  V5='+(V0*rho0/rho5).toPrecision(4)', dV='Number((V5-V0).toFixed(3))', dT='Math.round(Tp/50)*50',
  m='+(rho0*V0).toPrecision(4)', m3='+(rho0*V0).toPrecision(3)', DU='+(cp*rho0*V0*dT/1e6).toPrecision(3)',
  W='+(pp*1e5*dV*1e-3).toPrecision(3)', Wx='pp*1e5*(V0*rho0/rho5-V0)*1e-3',
  V0s='V0.toFixed(3)', rho0s='rho0.toFixed(3)', rho5s='rho5.toFixed(3)', V5s='V5.toFixed(3)', V5A='ex(V5*1e-3,3)', V5B='tx(V5*1e-3,3)', V5C='String(+(V5/1000).toPrecision(4))', dVs='dV.toFixed(3)',
  ms='pf(m,4)', m3s='pf(m,3)', ppS='pf(pp,3)', DUs='pf(DU,3)', Ws='pf(W,3)', Wxs='pf(Wx,3)',
  rA="ex(rho0*1e3,3)", rB="tx(rho0*1e3,3)", rC="String(Math.round(rho0*1e3))", r5A="ex(rho5*1e3,3)", r5B="tx(rho5*1e3,3)", r5C="String(Math.round(rho5*1e3))",
  VA="ex(V0*1e-3,3)", VB="tx(V0*1e-3,3)", VC="String(V0/1000)",
  pA="ex(pp*1e5,2)", pB="tx(pp*1e5,2)", pC="String(Math.round(pp*1e5))", dVA="ex(dV*1e-3,2)", dVC="String(+(dV/1000).toPrecision(3))",
  DUe="ex(DU*1e6,2)", DUt="tx(DU*1e6,2)", DUx="xx(DU*1e6,2)", DUf="String(Math.round(DU*1e6))", DUsci="sci(DU*1e6,2)",
  Qe="ex(DU*1e6+W,5)", Qr="String(Math.round(DU*1e6+W))",
  ck1="pf(DU*1e6/(m3*dT),3)", ck2="pf((DU*1e6+W)/(m*dT),3)", ck3="pf(DU*1e6/(m*dT),3)", ck4="pf((DU*1e6+W)/(m3*dT),3)", cc='DU*1e6/(m3*dT)',
  ccs='pf(cc,3)')
P3 = {'Vp': [3.40, 3.60], 'j1': [0, 9.99], 'rp': [2.50, 2.65], 'j2': [0, 9.99], 'fp': [0.026, 0.034], 'pp': [0.95, 1.07], 'cp': [830, 960], 'Tp': [400, 600]}
def prod(A, B, ops=('x', '*')):
    return uniq([a + o + b for a in A for b in B for o in ops] + [b + o + a for a in A for b in B for o in ops])
UNITS_JKGK = typed_units_jkgk()
SUBST_FORMULA = []
for q in ['q', 'e', 'δu', 'Δu', 'du', 'energy', 'thermal energy', 'heat', 'q=', 'u']:
    pass
CFORM = ['q=mcδθ', 'q=mcΔθ', 'q=mcδt', 'q=mcΔt', 'q=mcdt', 'q=mcdθ', 'q=mcδt', 'e=mcδθ', 'e=mcΔθ', 'e=mcδt', 'e=mcΔt', 'e=mcdt', 'e=mcdθ', 'δu=mcδθ', 'Δu=mcΔθ', 'δu=mcδt', 'Δu=mcΔt', 'du=mcdθ', 'du=mcdt',
         'c=q/mδθ', 'c=q/(mδθ)', 'c=q/(m×δθ)', 'c=q/mΔθ', 'c=q/(mΔθ)', 'c=q/(m×Δθ)', 'c=q/mδt', 'c=q/(mδt)', 'c=q/(m×δt)', 'c=q/mΔt', 'c=q/(mΔt)', 'c=q/(m×Δt)', 'c=q/mdt', 'c=q/(mdt)', 'c=q/mdθ', 'c=q/(mdθ)',
         'c=e/mδθ', 'c=e/(mδθ)', 'c=e/mΔθ', 'c=e/(mΔθ)', 'c=e/mδt', 'c=e/(mδt)', 'c=e/mΔt', 'c=e/(mΔt)', 'c=δu/mδθ', 'c=δu/(mδθ)', 'c=Δu/mΔθ', 'c=Δu/(mΔθ)', 'c=δu/mδt', 'c=Δu/mΔt', 'c=Δu/(mΔt)', 'c=δu/(mδt)',
         'c=energy/mδθ', 'c=energy/(mδθ)', 'c=energy/mΔθ', 'c=energy/(mΔθ)', 'c=energy/(m×Δθ)', 'c=energy/(m×δθ)', 'c=thermalenergy/mδθ', 'c=thermalenergy/(mδθ)', 'c=thermalenergy/mΔθ', 'c=thermalenergy/(mΔθ)', 'c=heat/mδθ', 'c=heat/(mδθ)', 'c=heat/mΔθ', 'c=heat/(mΔθ)',
         'c=q/mδθ', 'specificheatcapacity=energy/mδθ', 'specificheatcapacity=q/mδθ', 'specificheatcapacity=q/(mδθ)', 'specificheatcapacity=q/mΔθ', 'specificheatcapacity=q/(mΔθ)', 'specificheatcapacity=energy/(mass×temperaturechange)', 'specificheatcapacity=energy/massxtemperaturechange', 'specificheatcapacity=energy/(massxtemperaturechange)', 'c=q/mδθ', 'c=q/(m*δθ)', 'c=q/(m*Δθ)', 'c=q/(m*δt)', 'c=q/(m*Δt)']
CNUM = []
for qn in ['${DUt}', '${DUx}', '${DUe}', '${DUf}', '${Qe}', '${Qr}']:
    for mm in ['${m3s}', '${ms}']:
        for dd in ['${dT}']:
            for opn in ['x', '*']:
                for form in ['(%s)/(%s%s%s)', '%s/(%s%s%s)', '(%s)/%s%s%s', '%s/%s%s%s', '(%s)÷(%s%s%s)', '%s÷(%s%s%s)']:
                    CNUM.append(form % (qn, mm, opn, dd))
                    CNUM.append(form % (qn, dd, opn, mm))
parts = []
parts.append(dict(pi=0, type='definition',    # MS 3(a): B1 (thermal) energy per unit mass (to cause temperature change) ; B1 (thermal) energy per unit change in temperature
 K=lab('(a)') + 'Define specific heat capacity.',
 B=andor(['energy', 'heat'], ['per unit mass', 'per kg', 'per 1 kg', 'per kilogram', 'per one kilogram', 'for 1 kg', 'for unit mass', 'per unit of mass', 'for each kg', 'for one kg', 'of unit mass', 'of 1 kg', 'of one kilogram', 'of a unit mass', 'unit mass of', 'mass of 1 kg', 'mass of one kg', 'of 1kg', 'for 1kg', 'per 1kg'], vet('per unit volume', 'per unit area', 'per mole')),
 B2=andor(['energy', 'heat'], ['per unit temperature', 'per unit change in temperature', 'per kelvin', 'per degree', 'per °c', 'per unit rise in temperature', 'per unit temperature rise', 'per unit temperature change', 'for a temperature change of 1', 'for a temperature rise of 1', 'for 1 kelvin', 'for 1 °c', 'for 1 degree', 'per 1 kelvin', 'per 1 °c', 'per 1 degree', 'per one kelvin', 'per one degree', 'by 1 kelvin', 'by one kelvin', 'by 1 k', 'by 1k', 'by 1 °c', 'by 1°c', 'by 1 degree', 'by one degree', 'temperature change of 1', 'temperature rise of 1', 'rise in temperature of 1', 'change in temperature of 1', 'unit rise in temperature', 'unit change in temperature', 'unit temperature rise', 'unit temperature change', 'k-1', 'k^-1', 'per unit temp'], vet('per unit volume', 'per mole')),
 U='The (thermal) energy required per unit mass per unit change in temperature (the energy needed to raise the temperature of 1 kg of the substance by 1 K).',
 V='Specific heat capacity c is defined by E = mcΔθ: the energy per unit mass per unit change in temperature, in J kg⁻¹ K⁻¹.'))
parts.append(dict(pi=1, type='calculation',   # MS 3(b)(i): C1 density = mass / volume ; A1 mass = 2.700e3 x 3.612e-3 = 9.752 kg
 K=lab('(b)(i)') + 'A block of a metal has a volume of ${V0s} × 10<sup>−3</sup> m<sup>3</sup> at a temperature of 0 °C. The metal has a density of ${rho0s} × 10<sup>3</sup> kg m<sup>−3</sup> at 0 °C. It has a density of ${rho5s} × 10<sup>3</sup> kg m<sup>−3</sup> at ${dT} °C.<br><br>The block is heated so that its temperature increases from 0 °C to ${dT} °C at an atmospheric pressure of ${ppS} × 10<sup>5</sup> Pa. The increase in internal energy of the block is ${DUs} MJ.<br><br>Calculate the mass of the block.',
 C1=kwv('density=mass/volume', 'density=m/v', 'ρ=m/v', 'ρ=m/V', 'rho=m/v', 'm=ρv', 'm=ρ×v', 'm=ρxv', 'm=ρ*v', 'm=v×ρ', 'm=vxρ', 'm=v*ρ', 'm=rhov', 'm=rho×v', 'm=rhoxv', 'm=rho*v', 'm=v×rho', 'm=vxrho', 'mass=density×volume', 'mass=densityxvolume', 'mass=density*volume', 'mass=volume×density', 'mass=volumexdensity', 'mass=volume*density', 'mass=ρv', 'mass=ρ×v', 'mass=ρxv', 'm=dxv', 'm=d×v', 'density×volume', 'densityxvolume', 'density*volume', 'volume×density', 'volumexdensity', 'volume*density',
        *prod(['${rB}', '${rA}', '${rC}', '${rho0s}x10^3'], ['${VB}', '${VA}', '${VC}', '${V0s}x10^-3', '${V0s}e-3'])),
 A='${ms}|${m3s}',
 U='mass = density × volume = ${rho0s} × 10³ × ${V0s} × 10⁻³ = ${ms} kg',
 V='Use the density and volume of the block at 0 °C (the values for the same temperature): m = ρV.'))
parts.append(dict(pi=2, type='calculation',   # MS 3(b)(ii): A1 volume = 3.612e-3 x (2.700 / 2.620) = 3.722e-3  (show that: the substitution is needed)
 K=lab('(b)(ii)') + 'Show that the volume of the block at ${dT} °C is ${V5s} × 10<sup>−3</sup> m<sup>3</sup>.',
 A=andor(['${V5A}', '${V5B}', '${V5C}', '${V5s}x10^-3', '${V5s}e-3', '${V5s}×10^-3'],
         ['${rho0s}/${rho5s}', '${rho0s}÷${rho5s}', '${rA}/${r5A}', '${rB}/${r5B}', '(${rB})/(${r5B})', '${rC}/${r5C}', '${rA}÷${r5A}', '${rB}÷${r5B}', '${rC}÷${r5C}', '(${rA})/(${r5A})', '${rho0s}e3/${rho5s}e3', '${rho0s}x10^3/${rho5s}x10^3', '${rho0s}*10^3/${rho5s}*10^3', '${rho0s}/${rho5s}x', '(${rho0s}/${rho5s})', '${rho0s}/(${rho5s})',
          '${ms}/${r5C}', '${m3s}/${r5C}', '${ms}/${r5A}', '${m3s}/${r5A}', '${ms}/${r5B}', '${m3s}/${r5B}', '${ms}/(${r5B})', '${m3s}/(${r5B})', '${ms}/(${r5A})', '${m3s}/(${r5A})', '${ms}÷${r5C}', '${m3s}÷${r5C}', '${ms}÷${r5B}', '${m3s}÷${r5B}', '${ms}/(${r5C})', '${ms}/${rho5s}e3', '${ms}/${rho5s}x10^3', '${ms}/(${rho5s}x10^3)', '${m3s}/${rho5s}e3', '${m3s}/${rho5s}x10^3', '${m3s}/(${rho5s}x10^3)', '${ms}/${rho5s}*10^3', '${ms}/(${rho5s}*10^3)']),
 U='V = V₀ × (ρ₀ / ρ) = ${V0s} × 10⁻³ × (${rho0s} / ${rho5s}) = ${V5s} × 10⁻³ m³   (or V = m / ρ = ${ms} / (${rho5s} × 10³) = ${V5s} × 10⁻³ m³)',
 V='The mass of the block does not change on heating, so ρ₀V₀ = ρV and V = V₀ρ₀/ρ. The substitution of the two densities (or of the mass and the new density) has to be shown.'))
parts.append(dict(pi=3, type='calculation',   # MS 3(b)(iii): C1 W = p dV ; A1 W = 1.01e5 x (3.722 - 3.612) x 1e-3 = 11.1 J
 K=lab('(b)(iii)') + 'Use the information in (b)(ii) to determine the magnitude of the work done on the block when its temperature is raised from 0 °C to ${dT} °C.',
 C1=kwv('w=pδv', 'w=pΔv', 'w=pdv', 'w=p×δv', 'w=pxδv', 'w=p*δv', 'w=p×Δv', 'w=pxΔv', 'w=p*Δv', 'w=pv', 'w=p×v', 'w=pxv', 'w=p*v', 'work=pδv', 'work=pΔv', 'work=pv', 'work=p×δv', 'work=p×Δv', 'work=pxδv', 'work=pxΔv', 'work done=pδv', 'work done=pΔv', 'work done=pv', 'workdone=p×δv', 'workdone=p×Δv', 'workdone=pxδv', 'workdone=pxΔv', 'δw=pδv', 'Δw=pΔv', 'w=δv×p', 'w=ΔV×p', 'w=δvxp', 'w=Δvxp', 'w=p(v2-v1)', 'w=p(v₂-v₁)', 'w=p(v-v0)', 'w=p(v1-v2)',
        *prod(['${pA}', '${pB}', '${pC}', '${ppS}x10^5', '${ppS}e5'], ['(${V5s}-${V0s})x10^-3', '(${V5s}-${V0s})e-3', '(${V5s}x10^-3-${V0s}x10^-3)', '(${V5s}e-3-${V0s}e-3)', '${dVs}x10^-3', '${dVs}e-3', '${dVA}', '${dVC}', '(${V5s}-${V0s})x10^−3'])),
 A='${Ws}|${Wxs}', tolerance='2',
 U='W = pΔV = ${ppS} × 10⁵ × (${V5s} − ${V0s}) × 10⁻³ = ${Ws} J',
 V='The work done on or by the block is W = pΔV with the atmospheric pressure and the increase in volume from (b)(ii) (${V5s} × 10⁻³ − ${V0s} × 10⁻³ m³). The question asks for the magnitude, so the answer is positive.'))
parts.append(dict(pi=4, type='explain',       # MS 3(b)(iv): B1 volume (of block) increases ; B1 work is done against the atmosphere so work done (on block) is negative
 K=lab('(b)(iv)') + 'Explain whether the work done on the block is positive or negative.',
 B=kwv('volume increases', 'volume of the block increases', 'volume of block increases', 'volume of the metal increases', 'volume increased', 'volume has increased', 'volume goes up', 'volume gets bigger', 'volume gets larger', 'volume is larger', 'volume is greater', 'volume is bigger', 'volume becomes larger', 'volume becomes bigger', 'volume rises', 'increase in volume', 'increase in the volume', 'increases in volume', 'block expands', 'metal expands', 'block expanded', 'block gets bigger', 'block gets larger', 'block increases in volume', 'block increases in size', 'expansion of the block', 'expansion of the metal', 'thermal expansion', 'it expands', 'the block has expanded',
       *vet('volume decreases', 'volume of the block decreases', 'volume reduces', 'volume gets smaller', 'volume contracts', 'volume falls', 'decrease in volume', 'volume shrinks', 'block contracts', 'block shrinks', 'volume is smaller', 'volume is lower', 'volume of the block reduces', 'volume does not change', 'volume stays the same', 'volume remains constant', 'volume is constant', 'volume is the same')),
 B2=andor(['negative'], ['against the atmosphere', 'against atmosphere', 'against the atmospheric', 'against the surroundings', 'against the air', 'against atmospheric pressure', 'against the external', 'against the pressure', 'pushes the atmosphere', 'pushes back the atmosphere', 'pushes the air', 'pushes against', 'pushing against', 'pushes back the air', 'pushing back', 'does work on the atmosphere', 'does work on the surroundings', 'does work on the air', 'work is done by the block', 'work done by the block', 'block does work', 'on the atmosphere', 'on the surroundings', 'on the air', 'expands against', 'the atmosphere is pushed', 'atmosphere is pushed back', 'work is done on the atmosphere', 'work is done on the surroundings', 'work is done on the air'],
          vet('work done on the block is positive', 'work done on the metal is positive', 'work done on it is positive', 'work done is positive', 'the work is positive', 'work is positive', 'work done on the block is not negative', 'work done is not negative', 'work is not negative', 'positive work is done on the block', 'work done on the block is not negative')),
 U='The volume of the block increases, so the block does work against the atmosphere. Work is done on the atmosphere by the block, so the work done on the block is negative.',
 V='When a gas or a solid expands against atmospheric pressure it pushes the atmosphere back, so energy is transferred from the block to the atmosphere: the work done on the block is negative.'))
parts.append(dict(pi=5, type='calculation',   # MS 3(b)(v): B1 thermal energy = 4.38e6 + 11.1 ; C1 c = (4.38e6)/(9.75 x 500) ; A1 898 J kg-1 degC-1 (unit needed)
 K=lab('(b)(v)') + 'Use the first law of thermodynamics to determine, to three significant figures, a value for the specific heat capacity of the metal. Explain your reasoning. Give a unit with your answer.',
 B=kwv(*uniq(['${DUt}+${Ws}', '${DUx}+${Ws}', '${DUe}+${Ws}', '${DUf}+${Ws}', '(${DUt})+${Ws}', '(${DUx})+${Ws}', '(${DUe})+${Ws}', '${DUt}+(${Ws})', '${DUe}+(${Ws})', '${DUx}+(${Ws})', '${DUf}+(${Ws})', '${DUt}-(-${Ws})', '${DUx}-(-${Ws})', '${DUe}-(-${Ws})', '${DUf}-(-${Ws})', '${DUt}−(−${Ws})', '${Ws}+${DUt}', '${Ws}+${DUx}', '${Ws}+${DUe}', '${Ws}+${DUf}', '${DUt}J+${Ws}', '${DUx}J+${Ws}', '${DUe}J+${Ws}', '${DUs}mj+${Ws}', '${DUs}x10^6+${Ws}', '${DUs}×10^6+${Ws}', '${DUs}e6+${Ws}', '${DUs}x10^6j+${Ws}', '${DUs}x10^6+${Ws}j', '${DUs}mj+${Ws}j', '${Qe}', '${Qr}'])),
 C1=kwv(*uniq(CFORM + CNUM)),
 A=andor(['${ck1}', '${ck2}', '${ck3}', '${ck4}'], UNITS_JKGK), tolerance='1',
 U='From the first law, ΔU = Q + W. The work done on the block is −${Ws} J, so the thermal energy supplied Q = ΔU − W = ${DUsci} + ${Ws} J.  c = Q / (mΔθ) = (${DUsci}) / (${m3s} × ${dT}) = ${ck1} J kg⁻¹ K⁻¹',
 V='First law: ΔU = Q + W with W = −${Ws} J (the block does work on the atmosphere), so the thermal energy supplied is the increase in internal energy plus ${Ws} J. This is only a tiny correction, so c = Q/(mΔθ) = ${ck1} J kg⁻¹ K⁻¹ (to 3 s.f.). The unit may be written J kg⁻¹ K⁻¹ or J kg⁻¹ °C⁻¹.'))
parts.append(dict(pi=6, type='explain',       # MS 3(c): B1 work done is negligible compared with (change in) internal energy so (answer in (b)(v)) unchanged
 K=lab('(c)') + 'Without further calculation, suggest with a reason how doubling the pressure in (b) is likely to affect the answer in (b)(v).',
 B=andor(['work'], ['negligible', 'insignificant', 'very small', 'tiny', 'small compared', 'smaller than', 'still small', 'remains small', 'remain small', 'still much smaller', 'too small', 'small in comparison', 'small relative', 'minute', 'much less than', 'much smaller', 'not significant', 'is small'], ['unchanged', 'not change', 'no change', 'remain the same', 'remains the same', 'stays the same', 'stay the same', 'be the same', 'is the same', 'not be affected', 'not affected', 'little effect', 'no effect', 'no significant', 'not significantly', 'negligible effect', 'barely change', 'hardly change', 'does not alter', 'not alter'],
         vet('capacity increases', 'capacity decreases', 'capacity doubles', 'capacity halves', 'would increase', 'will increase', 'would decrease', 'will decrease', 'is increased', 'is decreased', 'increase significantly', 'decrease significantly')),
 U='The work done on the block is very small compared with the change in internal energy, so doubling the pressure makes a negligible difference and the specific heat capacity is unchanged.',
 V='Doubling the pressure doubles the work term pΔV to about ${Ws} × 2 J, which is still negligible compared with the ${DUsci} J change in internal energy, so the specific heat capacity found in (b)(v) is unchanged.'))
ALL += question(LV, '9702_s25_p42_q3', PAPER, 'calculation', 'Thermal physics', P3, G3, 'Heating a metal block: work done and specific heat capacity', parts)


# =====================================================================================================
# Q6  Electron accelerated between parallel plates; X-ray minimum wavelength     MS 6(a) B1 | (b)(i) C1 A1 | (ii) C1 A1 | (c)(i) C1 M1 A1 | (ii) B1 | (iii) B2 = 11
# =====================================================================================================
PLT = r"""(kind)=>{const W=300,H=210,xa=70,xb=230,y1=30,y2=170,yc=100;
const sg={ok:['−','+'],sw:['+','−'],pp:['+','+'],mm:['−','−']}[kind];
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" style="max-width:100%;height:auto" font-family="Arial,sans-serif" font-size="16"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
s+='<rect x="'+(xa-5)+'" y="'+y1+'" width="10" height="'+(y2-y1)+'" fill="#c8c8c8" stroke="#000" stroke-width="1.6"/><rect x="'+(xb-5)+'" y="'+y1+'" width="10" height="'+(y2-y1)+'" fill="#c8c8c8" stroke="#000" stroke-width="1.6"/>';
s+='<text x="'+xa+'" y="'+(y1-8)+'" text-anchor="middle">X</text><text x="'+xb+'" y="'+(y1-8)+'" text-anchor="middle">Y</text>';
[60,100,140].forEach(y=>{s+='<text x="'+(xa-18)+'" y="'+(y+5)+'" text-anchor="middle" font-weight="bold" font-size="20">'+sg[0]+'</text><text x="'+(xb+18)+'" y="'+(y+5)+'" text-anchor="middle" font-weight="bold" font-size="20">'+sg[1]+'</text>';});
s+='<circle cx="'+(xa+11)+'" cy="'+yc+'" r="4.5" fill="#000"/><text x="'+(xa+20)+'" y="'+(yc-9)+'" font-size="12">electron</text>';
s+='<text x="150" y="'+(H-6)+'" text-anchor="middle" font-size="12">vacuum between the plates</text></svg>';
return s;}"""
G6 = G_('pf', 'sf', 'ex', 'us', 'sci', 'tx', 'xx', plt=PLT,
  V='Math.round(Vp)', dd='Math.round(dp)/1000', dd2='pf(dd,2)', E='V*1e3/dd', Eb='+E.toPrecision(3)', Ee1='ex(E,1)', Ee2='ex(E,2)', Es='sci(Eb,2)',
  av='1.60e-19*Eb/9.11e-31', ae='1.60e-19*E/9.11e-31', a1='ex(av,1)', a2='ex(av,2)', a3='ex(ae,1)', a4='ex(ae,2)', as_='sci(av,2)', Es1='sci(E,1)',
  lam='6.63e-34*3.00e8/(1.60e-19*V*1e3)', lampm='pf(lam*1e12,2)', lampm3='pf(lam*1e12,3)', lam1='ex(lam,1)', lam2='ex(lam,2)', lam2s='sci(lam,2)',
  EVe='ex(1.60e-19*V*1e3,3)', HCe='ex(6.63e-34*3.00e8,3)',
  ci1='Math.floor(c1)', k1="['sw','pp','mm']", opts1=optsjs('plt', 'k1', 'ci1'), a0_='opts1[0]', a1_='opts1[1]', a2_='opts1[2]', a3_='opts1[3]')
G6['p0'] = 'opts1[0]'; G6['p1'] = 'opts1[1]'; G6['p2'] = 'opts1[2]'; G6['p3'] = 'opts1[3]'
P6 = {'Vp': [39.5, 70.5], 'dp': [30.5, 50.5], 'c1': [0, 3.99]}
EFORM = ['e=v/d', 'e=v/x', 'e=δv/δx', 'e=v÷d', 'e=v÷x', 'e=ΔV/Δx', 'e=v/s', 'e=v/l', 'e=v/r', 'e=δv/δd', 'e=ΔV/d', 'e=V/d', 'v/d', 'v/x', 'v÷d', 'v÷x', 'v=ed', 'v=ex', 'v=e×d', 'v=exd', 'v=e*d', 'v=e×x', 'v=exx', 'v=e*x', 'e=pd/distance', 'e=pd/separation', 'e=potentialdifference/distance', 'e=potentialdifference/separation', 'e=voltage/distance', 'e=voltage/separation', 'e=v/distance', 'e=v/separation']
EN = []
for v_ in ['${V}e3', '${V}x10^3', '${V}*10^3', '${V}000', '${V}kv', '(${V}e3)', '(${V}x10^3)', '(${V}*10^3)', '(${V}000)', '(${V}kv)']:
    for op in ['/', '÷']:
        EN.append(v_ + op + '${dd2}'); EN.append(v_ + op + '(${dd2})')
UNIT_NC = ['nc^-1', 'nc-1', 'n/c', 'n/ c', 'vm^-1', 'vm-1', 'v/m', 'newtonpercoulomb', 'newton per coulomb', 'newtons per coulomb', 'voltpermetre', 'volt per metre', 'volts per metre', 'volt per meter', 'volts per meter', 'n per c', 'v per m', 'n·c^-1', 'n.c^-1', 'n·c-1', 'n.c-1', 'v·m^-1', 'v.m^-1', 'v·m-1', 'v.m-1', 'n*c^-1', 'n*c-1', 'v*m^-1', 'v*m-1', 'nperc', 'vperm', 'newtoncoulomb^-1', 'newtoncoulomb-1']
parts = []
parts.append(dict(pi=0, type='imageChoice',   # MS 6(a): B1 plate X marked negative and plate Y marked positive
 K=lab('(a)') + 'Two parallel metal plates X and Y are separated by a distance of ${dd2} m in a vacuum. An electron is at rest at the centre of plate X. A potential difference (p.d.) of ${V} kV is applied across the plates. This causes the electron to accelerate towards plate Y.<br><br>Which diagram shows correctly which of the plates X and Y is the positive plate and which is the negative plate?',
 U='Plate X is negative (−) and plate Y is positive (+).',
 V='The electron is negatively charged, so it is attracted to the positive plate and repelled by the negative plate. It accelerates from X to Y, so X is negative and Y is positive.',
 **choice('p', 'ci1', 1)))
parts.append(dict(pi=1, type='calculation',   # MS 6(b)(i): C1 E = V / x ; A1 E = 58e3 / 0.041 = 1.4e6 N C^-1 (unit required)
 K=lab('(b)(i)') + 'Calculate the electric field strength E between the plates. Give a unit with your answer.',
 C1=kwv(*uniq(EFORM + EN)),
 A=andor(['${Ee1}', '${Ee2}'], UNIT_NC, vet('v/m^2', 'v/m2', 'vm^-2', 'vm-2', 'v/m²', 'n/c^2', 'n/c2', 'n/c²', 'nc^-2', 'nc-2', 'v/m/s', 'v/ms', 'vm^-1s', 'n/cm')), tolerance='1',
 U='E = V / d = (${V} × 10³) / ${dd2} = ${Es1} N C⁻¹',
 V='The field between parallel plates is uniform, so E = V/d with the p.d. in volts (${V} × 10³ V) and the separation in metres. The unit is N C⁻¹, which is the same as V m⁻¹.'))
parts.append(dict(pi=2, type='calculation',   # MS 6(b)(ii): C1 ma = eE ; A1 a = 1.60e-19 x 1.41e6 / 9.11e-31 = 2.5e17 m s-2
 K=lab('(b)(ii)') + 'Determine the acceleration of the electron.',
 C1=kwv('ma=ee', 'a=ee/m', 'a=ee÷m', 'f=ee', 'ma=qe', 'a=qe/m', 'f=qe', 'a=f/m,f=ee', 'ma=eE', *prod(['1.60e-19', '1.60x10^-19', '1.6e-19', '1.6x10^-19'], ['${Ee2}', '${Ee1}', '${Eb}e0', '${Es}'] , ops=('x', '*'))),
 A='${a1}|${a2}|${a3}|${a4}', tolerance='2',
 U='ma = eE, so a = eE / m = (1.60 × 10⁻¹⁹ × ${Es}) / (9.11 × 10⁻³¹) = ${as_} m s⁻²',
 V='The force on the electron is F = eE and F = ma, so a = eE/m. Follow through from your own answer in (b)(i).'))
parts.append(dict(pi=3, type='calculation',   # MS 6(c)(i): C1 eV = hc / wavelength ; M1 substitution ; A1 conversion to pm leading to 21 pm (show that: both the substitution and the value in metres are needed)
 K=lab('(c)(i)') + 'Many electrons are now accelerated from rest from plate X to plate Y. When the electrons hit plate Y, the absorption of their kinetic energies results in the emission of electromagnetic waves.<br><br>Show that the minimum wavelength of these electromagnetic waves is ${lampm} pm.',
 C1=kwv('ev=hc/λ', 'ev=hc/lambda', 'ev=hc/wavelength', 'ev=hc÷λ', 'ev=hf', 'ev=hc/l', 'hf=ev', 'hc/λ=ev', 'λ=hc/ev', 'lambda=hc/ev', 'λ=hc÷ev', 'λ=hc/e', 'f=c/λ', 'c=fλ', 'c=f×λ', 'c=fxλ', 'c=f*λ', 'e=hc/λ', 'e=hf', 'ek=hf', 'ek=hc/λ', 'eV=hc/λ', 'energy=hc/λ', 'qv=hf', 'qv=hc/λ', 'eΔv=hf', 'e×v=hf', 'exv=hf', 'e*v=hf', 'λ=c/f', 'λmin=hc/ev', 'λmin=hc/e'),
 M=andor(['1.60e-19', '${EVe}'], ['${V}e3', '${V}', '${EVe}'], ['6.63e-34', '${HCe}'], ['3.00e8', '${HCe}']),
 A=andor(['${lampm}', '${lampm3}'], ['${lam1}', '${lam2}']),
 U='eV = hc / λ, so (1.60 × 10⁻¹⁹ × ${V} × 10³) = (6.63 × 10⁻³⁴ × 3.00 × 10⁸) / λ, giving λ = ${lam2s} m = ${lampm3} pm (${lampm} pm to 2 s.f.)',
 V='The kinetic energy gained by an electron accelerated through ${V} kV is eV. The shortest wavelength corresponds to all of this energy being given to one photon: eV = hf = hc/λ. Convert metres to picometres: 1 pm = 10⁻¹² m.'))
parts.append(dict(pi=4, type='definition',    # MS 6(c)(ii): B1 X-rays
 K=lab('(c)(ii)') + 'State the region of the electromagnetic spectrum that contains these waves.',
 B=kwv('x-ray', 'x ray', 'xray', 'x-rays', 'x rays', 'xrays'),
 U='X-rays.', V='Wavelengths of about 10 pm to 10 nm are X-rays.'))
parts.append(dict(pi=5, type='explain',       # MS 6(c)(iii): any two of 3 points
 K=lab('(c)(iii)') + 'Explain how these electromagnetic waves may be used to form images of internal body structures.',
 B=andor(['transmitted', 'passed through', 'pass through', 'passes through', 'go through', 'goes through', 'passed into', 'pass into', 'passes into', 'directed through', 'directed at the', 'directed into', 'penetrate', 'pass into the body', 'travel through'], ['detect', 'detector', 'detected', 'film', 'photographic', 'sensor', 'plate', 'screen', 'ccd', 'received', 'collected']),
 B2=andor(['different parts', 'different structures', 'different tissues', 'different tissue', 'different materials', 'different organs', 'different densities', 'bone', 'soft tissue', 'different types of', 'some parts', 'some tissues', 'denser', 'dense'], ['absorb', 'absorption', 'absorbs', 'absorbed', 'attenuat'], ['different amount', 'different fraction', 'different proportion', 'different percentage', 'more than', 'less than', 'greater', 'smaller', 'different', 'more energy', 'less energy', 'more of the', 'less of the', 'differently'], vet('not absorb', 'do not absorb', 'does not absorb')),
 B3=andor(['intensit', 'brightness', 'blackening', 'darkness', 'contrast', 'exposure'], ['differences', 'difference', 'variation', 'variations', 'vary', 'varies', 'varying', 'different', 'differ', 'contrast'], ['image', 'picture', 'detected', 'transmitted', 'shadow']),
 maxMarks='2',
 U='The X-rays are passed into the body and the transmitted X-rays are detected. Different parts of the body absorb different fractions of the energy, so the detected (transmitted) intensity differs from place to place; this difference in intensities is used to form the image.',
 V='Any two of: waves are passed into the structure and the transmitted waves are detected; different parts of the structure absorb different fractions of the energy; the differences in the detected (transmitted) intensities are used to form the image.'))
ALL += question(LV, '9702_s25_p42_q6', PAPER, 'calculation', 'Electric fields,Quantum physics,Medical physics', P6, G6, 'Electron accelerated between charged plates', parts)

# =====================================================================================================
# Q7  Discharge of a capacitor from Q-V and I-V graphs     MS 7(a) B1 | (b)(i) C1 A1 | (ii) C1 A1 | (iii) C1 A1 | (c) B2 B1 = 10
# =====================================================================================================
CIRC = r"""()=>{const W=330,H=170;
const ln=(a,b,c,d,w)=>'<line x1="'+a+'" y1="'+b+'" x2="'+c+'" y2="'+d+'" stroke="#000" stroke-width="'+(w||1.8)+'"/>';
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" style="max-width:'+W+'px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="15">';
s+=ln(50,30,125,30)+'<rect x="125" y="21" width="50" height="18" fill="#fff" stroke="#000" stroke-width="1.8"/>'+ln(175,30,250,30)+ln(250,30,250,62)+ln(250,62,236,96,1.8)+ln(250,100,250,140)+ln(250,140,50,140);
s+=ln(50,30,50,70)+ln(34,70,66,70,2.6)+ln(34,84,66,84,2.6)+ln(50,84,50,140);
s+='<circle cx="250" cy="62" r="3" fill="#000"/><circle cx="250" cy="100" r="3" fill="#000"/>';
s+='<text x="150" y="16" text-anchor="middle">R</text><text x="14" y="82">C</text><text x="262" y="86">switch</text>';
return s+'</svg><p style="text-align:center;margin:0 0 10px"><b>Figure 7.1</b></p>';}"""
G7 = G_('pf', 'sf', 'ex', 'us', 'sci', 'tx', 'xx', gs=GSVG, circ=CIRC,
  v0='Math.round(v0p/4)*4', kq='Math.round(kqp)', ki='Math.round(kip)',
  Qm='+(kq*0.2).toFixed(1)', Im='+(ki*0.1).toFixed(1)', Qs='Qm.toFixed(1)', Is='Im.toFixed(1)',
  Cu='Qm*1000/v0', Rk='v0/Im', tau='Rk*1e3*Cu*1e-6',
  Cs='pf(Cu,3)', Cs2='pf(Cu,2)', CF='ex(Cu*1e-6,2)', Rs='pf(Rk,2)', Rs3='pf(Rk,3)', RO='ex(Rk*1e3,2)', ts='pf(tau,2)', t3='pf(tau,3)',
  Mx='v0===12?4:(v0===8?2:4)', ymq='Math.ceil(Qm/2)*2', ymi='Math.ceil(Im)',
  fc='circ()',
  f72="gs({W:340,H:260,x0:0,x1:v0,y0:0,y1:ymq,mx:1,my:0.2,Mx:Mx,My:2,pts:[[0,0],[v0,Qm]],xl:'VC / V',yl:'Q / mC',cap:'Figure 7.2'})",
  f73="gs({W:340,H:260,x0:0,x1:v0,y0:0,y1:ymi,mx:1,my:0.1,Mx:Mx,My:0.5,pts:[[0,0],[v0,Im]],xl:'VR / V',yl:'I / mA',cap:'Figure 7.3'})")
P7 = {'v0p': [7.5, 16.4], 'kqp': [19.5, 45.4], 'kip': [7.5, 24.4]}
parts = []
parts.append(dict(pi=0, type='definition',    # MS 7(a): B1 VC = VR
 K=lab('(a)') + 'Figure 7.1 shows a circuit containing a capacitor of capacitance C and a resistor of resistance R.${fc}Initially, the switch is open and the potential difference (p.d.) across the capacitor is ${v0} V. The switch is closed at time t = 0 and the capacitor discharges through the resistor.<br><br>Figure 7.2 shows the variation of the charge Q on the capacitor with the p.d. V<sub>C</sub> across the capacitor as the capacitor discharges. Figure 7.3 shows the variation of the current I in the resistor with the p.d. V<sub>R</sub> across the resistor as the capacitor discharges.${f72}${f73}State the relationship between V<sub>C</sub> and V<sub>R</sub>.',
 B=kwv('vc=vr', 'vr=vc', 'vc equals vr', 'vr equals vc', 'vc is equal to vr', 'vr is equal to vc', 'vc and vr are equal', 'vr and vc are equal', 'vc and vr are the same', 'vc is the same as vr', 'vr is the same as vc', 'vc is the same value as vr', 'vc and vr have the same', 'pd across the capacitor is equal to the pd across the resistor', 'pd across the resistor is equal to the pd across the capacitor', 'pd across the capacitor equals the pd across the resistor', 'pd across the resistor equals the pd across the capacitor', 'p.d. across the capacitor is equal to the p.d. across the resistor', 'p.d. across the resistor is equal to the p.d. across the capacitor', 'voltage across the capacitor is equal to the voltage across the resistor', 'voltage across the resistor is equal to the voltage across the capacitor', 'voltage across the capacitor equals the voltage across the resistor', 'voltage across the resistor equals the voltage across the capacitor', 'potential difference across the capacitor is equal to the potential difference across the resistor', 'potential difference across the resistor is equal to the potential difference across the capacitor', 'potential difference across the capacitor equals the potential difference across the resistor', 'potential difference across the resistor equals the potential difference across the capacitor',
       *vet('vc=-vr', 'vr=-vc', 'vc+vr', 'vc=2vr', 'vr=2vc', 'vc=vr/2', 'vc/vr', 'vr/vc', 'not equal', 'not the same', 'vc>vr', 'vc<vr', 'vc is greater', 'vc is larger', 'vc is bigger', 'vr is greater', 'vr is larger', 'vr is bigger')),
 U='V_C = V_R (the p.d. across the capacitor is equal to the p.d. across the resistor).',
 V='The capacitor and the resistor are connected in a single loop with no other source, so the p.d. across the capacitor equals the p.d. across the resistor at every instant.'))
parts.append(dict(pi=1, type='calculation',   # MS 7(b)(i): C1 C = Q / V ; A1 C = 7.2e-3 / 12 = 600 uF
 K=lab('(b)(i)') + 'Determine the capacitance C, in μF.',
 C1=kwv('c=q/v', 'c=q÷v', 'c=δq/δv', 'c=dq/dv', 'c=δq÷δv', 'q=cv', 'v=q/c', 'gradient', 'c=q/vc', 'q/vc', 'q/v', 'q÷v', *prod(['${Qs}'], ['${v0}'], ops=('/', '÷')), '${Qs}e-3/${v0}', '${Qs}x10^-3/${v0}', '${Qs}*10^-3/${v0}', '${Qs}e-3÷${v0}', '${Qs}x10^-3÷${v0}', '${Qs}mc/${v0}', '${Qs}mc÷${v0}', '${Qs}/(${v0})', '${Qs}x10^-3/(${v0})'),
 A='${Cs}|${Cs2}|${CF}', tolerance='2',
 U='C = Q / V = (${Qs} × 10⁻³) / ${v0} = ${Cs} μF',
 V='The line through the origin in Figure 7.2 has gradient Q/V = C. Read a point on the line, e.g. Q = ${Qs} mC at V = ${v0} V, and convert mC to C and F to μF.'))
parts.append(dict(pi=2, type='calculation',   # MS 7(b)(ii): C1 R = V / I ; A1 R = 12 / 1.5e-3 = 8.0 kohm
 K=lab('(b)(ii)') + 'Determine the resistance R, in kΩ.',
 C1=kwv('r=v/i', 'r=v÷i', 'r=δv/δi', 'r=dv/di', 'v=ir', 'i=v/r', 'r=vr/i', 'v/i', 'v÷i', 'r=1/gradient', '1/gradient', 'r=1÷gradient', *prod(['${v0}'], ['${Is}'], ops=('/', '÷')), '${v0}/${Is}e-3', '${v0}/${Is}x10^-3', '${v0}/${Is}*10^-3', '${v0}÷${Is}e-3', '${v0}÷${Is}x10^-3', '${v0}/${Is}ma', '${v0}÷${Is}ma', '${v0}/(${Is}e-3)', '${v0}/(${Is}x10^-3)', '${v0}/(${Is}*10^-3)'),
 A='${Rs}|${Rs3}|${RO}', tolerance='2',
 U='R = V / I = ${v0} / (${Is} × 10⁻³) = ${Rs} kΩ',
 V='The line through the origin in Figure 7.3 has gradient I/V = 1/R. Read a point on the line, e.g. I = ${Is} mA at V = ${v0} V, then R = V/I, converting mA to A and Ω to kΩ.'))
parts.append(dict(pi=3, type='calculation',   # MS 7(b)(iii): C1 tau = RC ; A1 tau = 8000 x 6.0e-4 = 4.8 s
 K=lab('(b)(iii)') + 'Determine the time constant τ of the circuit.',
 C1=kwv('τ=rc', 'τ=r×c', 'τ=rxc', 'τ=r*c', 'τ=cr', 'tau=rc', 'tau=r×c', 'tau=rxc', 'tau=r*c', 't=rc', 't=r×c', 't=rxc', 't=r*c', '=rc', 'rc=', 'r×c', 'rxc', 'r*c', 'resistance×capacitance', 'resistancexcapacitance', 'resistance*capacitance', 'capacitance×resistance', 'capacitancexresistance', 'capacitance*resistance', 'timeconstant=rc', 'time constant=rc', 'c×r', 'cxr', 'c*r', 'τ=c×r', 'τ=cxr', 'τ=c*r'),
 A='${ts}|${t3}', tolerance='2',
 U='τ = RC = (${Rs} × 10³) × (${Cs} × 10⁻⁶) = ${ts} s',
 V='The time constant is the product of the resistance in ohms and the capacitance in farads, using R from (b)(ii) and C from (b)(i). Follow through from your own answers.'))
parts.append(dict(pi=4, type='explain',       # MS 7(c): B2 any two of three, B1 Q proportional to rate of change of Q
 K=lab('(c)') + 'Use Figure 7.2, Figure 7.3 and your answer in (a) to explain why the variation of Q with t is exponential in nature.',
 B=andor(['charge'], ['current'], ['proportional', '∝'], ['voltage', 'p.d', 'pd', 'potential difference', 'vc', 'vr'], vet('inversely proportional to the voltage', 'inversely proportional to the p.d', 'inversely proportional to the pd', 'not proportional')),
 B2=kwv('charge is proportional to current', 'charge is directly proportional to current', 'charge is proportional to the current', 'charge is directly proportional to the current', 'q is proportional to i', 'q is directly proportional to i', 'q∝i', 'i∝q', 'q ∝ i', 'i ∝ q', 'current is proportional to charge', 'current is directly proportional to charge', 'current is proportional to the charge', 'current is directly proportional to the charge', 'charge ∝ current', 'current ∝ charge', 'charge and current are proportional', 'charge and current are directly proportional', 'current and charge are proportional', 'current and charge are directly proportional', 'i is proportional to q', 'i is directly proportional to q', 'charge is proportional to the current flowing', *vet('not proportional', 'inversely proportional to the current', 'inversely proportional to current')),
 B3=kwv('current is the rate of change of charge', 'current is rate of change of charge', 'current is the rate of flow of charge', 'current is rate of flow of charge', 'current is the rate of change of q', 'current = rate of change of charge', 'current is the same as the rate of change of charge', 'current is equal to the rate of change of charge', 'current is the rate at which charge', 'current is charge per unit time', 'current is charge per second', 'i=dq/dt', 'i=δq/δt', 'i = dq/dt', 'i = δq/δt', 'current=rate of change of charge', 'current=rate of flow of charge', 'current is defined as the rate of flow of charge', 'current is defined as the rate of change of charge', 'current is the rate of change of the charge', 'i is the rate of change of charge', 'i is the rate of change of q', 'i is rate of change of charge', 'current is dq/dt', 'current = dq/dt', 'current=dq/dt'),
 B4=andor(['rate of change', 'rate of decrease', 'rate of loss', 'dq/dt', 'δq/δt', 'rate of flow', 'rate of discharge', 'decay rate'], ['proportional to the charge', 'proportional to charge', 'proportional to q', 'proportional to the amount of charge', 'proportional to the charge remaining', 'proportional to the remaining charge', '∝q', '∝ q', '∝ the charge', '∝ charge', 'directly proportional to the charge', 'directly proportional to charge'], vet('inversely proportional to the charge', 'not proportional')),
 maxMarks='3',
 U='Charge and current are both proportional to the p.d., so charge is proportional to current. Current is the rate of change of charge, so the rate of change of charge is proportional to the charge: the charge on the capacitor falls at a rate that is proportional to the charge remaining, which is an exponential variation.',
 V='Any two of: charge and current are both directly proportional to the voltage; charge is directly proportional to current; current is the rate of change of charge. Then: Q is proportional to its own rate of change, which is the defining property of an exponential variation.'))
ALL += question(LV, '9702_s25_p42_q7', PAPER, 'calculation', 'Capacitance', P7, G7, 'Discharge of a capacitor', parts)

# =====================================================================================================
# Q8  Half-wave rectification     MS 8(a)(i) B1 | (ii) A1 | (b)(i) C1 A1 | (ii) B1 B1 B1 | (iii) B1 B1 | (iv) A1 = 10
# =====================================================================================================
PTG = r"""(kind)=>{const W=320,H=250,x0=52,y0=205,xw=240,yh=165,P=(a)=>y0-yh*a;
const hump=(a,h,shape)=>{const p=[];for(let i=0;i<=40;i++){const s=i/40;const v=shape==='sq'?1:Math.pow(Math.sin(Math.PI*s),2);p.push([x0+xw*(a+0.25*s*2*0.5*2*0.5/0.5*0.5)/1,0]);}return p;};
const seg=(a,h,sq)=>{const pts=[];for(let i=0;i<=40;i++){const s=i/40,v=sq?(i===0||i===40?0:1):Math.pow(Math.sin(Math.PI*s),2);pts.push((x0+xw*(a+0.25*s)).toFixed(1)+','+(y0-yh*h*v).toFixed(1));}return '<polyline fill="none" stroke="#000" stroke-width="2" points="'+pts.join(' ')+'"/>';};
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" style="max-width:100%;height:auto" font-family="Arial,sans-serif" font-size="14"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
s+='<line x1="'+x0+'" y1="'+y0+'" x2="'+(x0+xw+14)+'" y2="'+y0+'" stroke="#000" stroke-width="1.5"/><line x1="'+x0+'" y1="'+y0+'" x2="'+x0+'" y2="20" stroke="#000" stroke-width="1.5"/>';
s+='<line x1="'+(x0-4)+'" y1="'+P(1)+'" x2="'+(x0+xw)+'" y2="'+P(1)+'" stroke="#999" stroke-dasharray="3,3"/><line x1="'+(x0-4)+'" y1="'+P(0.5)+'" x2="'+(x0+xw)+'" y2="'+P(0.5)+'" stroke="#999" stroke-dasharray="3,3"/>';
s+='<text x="'+(x0-8)+'" y="'+(P(1)+5)+'" text-anchor="end">P₀</text><text x="'+(x0-8)+'" y="'+(P(0.5)+5)+'" text-anchor="end">½P₀</text><text x="'+(x0-8)+'" y="'+(y0+5)+'" text-anchor="end">0</text><text x="'+(x0-30)+'" y="30">P</text>';
[0.5,1].forEach(k=>{s+='<line x1="'+(x0+xw*k)+'" y1="'+y0+'" x2="'+(x0+xw*k)+'" y2="'+(y0+5)+'" stroke="#000"/><text x="'+(x0+xw*k)+'" y="'+(y0+20)+'" text-anchor="middle">'+(k===0.5?'T':'2T')+'</text>';});
s+='<text x="'+(x0+xw+16)+'" y="'+(y0+18)+'">t</text>';
if(kind==='ok'){s+=seg(0,1)+seg(0.5,1);}
else if(kind==='full'){s+=seg(0,1)+seg(0.25,1)+seg(0.5,1)+seg(0.75,1);}
else if(kind==='half'){s+=seg(0,0.5)+seg(0.5,0.5);}
else if(kind==='sq'){s+=seg(0,1,true)+seg(0.5,1,true);}
return s+'</svg>';}"""
G8 = G_('pf', 'sf', 'ex', 'us', 'sci', 'tx', 'xx', pt=PTG,
  Vr='Math.round(vrp*2)/2', R='Math.round(Rp)', Vrs='pf(Vr,2)', V0='Vr*Math.SQRT2', V0s='pf(V0,2)', V03='pf(V0,3)',
  P0='V0*V0/R', P0s='pf(P0,2)', P03='pf(P0,3)', P0b='(+V0s)*(+V0s)/R', P0bs='pf(P0b,2)',
  Vo='V0/2', Vos='pf(Vo,2)', Vo3='pf(Vo,3)', Vob='Math.sqrt((+P0s)/4*R)', Vobs='pf(Vob,2)', P0m='pf(P0/4,2)',
  ci1='Math.floor(c1)', k1="['full','half','sq']", opts1=optsjs('pt', 'k1', 'ci1'), p0='opts1[0]', p1='opts1[1]', p2='opts1[2]', p3='opts1[3]')
P8 = {'vrp': [3.55, 9.95], 'Rp': [30.5, 80.4], 'c1': [0, 3.99]}
PN = lambda *a: list(a)
parts = []
parts.append(dict(pi=0, type='definition',    # MS 8(a)(i): B1 half-wave (rectification)
 K=lab('(a)(i)') + 'A circuit that produces rectification of an alternating input voltage consists of a diode in series with a resistor R. The input voltage V<sub>IN</sub> is sinusoidal with amplitude V<sub>0</sub> and period T. The rectified output voltage V<sub>OUT</sub> is applied across resistor R. The diode conducts only while V<sub>IN</sub> is positive.<br><br>The root-mean-square (r.m.s.) value of V<sub>IN</sub> is ${Vrs} V.<br><br>State the type of rectification produced by this circuit.',
 B=andor(['half-wave', 'half wave', 'halfwave'], vet('not half', 'nothalf', 'isnthalf')),
 U='Half-wave rectification.', V='The diode conducts for only one half of each cycle, so only half of the input waveform appears across the resistor: half-wave rectification.'))
parts.append(dict(pi=1, type='calculation',   # MS 8(a)(ii): A1 V0 = 6.0 x sqrt2 = 8.5 V
 K=lab('(a)(ii)') + 'Calculate V<sub>0</sub>.',
 A='${V0s}|${V03}', tolerance='1',
 U='V₀ = √2 × V<sub>r.m.s.</sub> = √2 × ${Vrs} = ${V0s} V'.replace('<sub>r.m.s.</sub>', 'rms'),
 V='For a sinusoidal voltage the peak value is √2 times the r.m.s. value.'))
parts.append(dict(pi=2, type='calculation',   # MS 8(b)(i): C1 P = V^2/R ; A1 P0 = 8.5^2 / 45 = 1.6 W
 K=lab('(b)(i)') + 'Resistor R has resistance ${R} Ω. Assume that there is no p.d. across the diode when it is conducting.<br><br>Determine the peak power P<sub>0</sub> in the resistor.',
 C1=kwv('p=v²/r', 'p=v^2/r', 'p=v²÷r', 'p=v^2÷r', 'v²/r', 'v^2/r', 'v²÷r', 'v^2÷r', 'p=v×v/r', 'p=vxv/r', 'p=v*v/r', 'p=0v²/r', 'p=v0²/r', 'p=v0^2/r', 'p=vo^2/r', '${V0s}^2/${R}', '(${V0s})^2/${R}', '${V0s}²/${R}', '${V0s}x${V0s}/${R}', '${V0s}*${V0s}/${R}', '${V03}^2/${R}', '(${V03})^2/${R}', '${V03}x${V03}/${R}', '${V0s}^2÷${R}', '(${V0s})^2÷${R}', '${V03}^2÷${R}', '(${V03})^2÷${R}', '2x${Vrs}^2/${R}', '2*${Vrs}^2/${R}', '(${Vrs}x√2)^2/${R}', '(${Vrs}√2)^2/${R}', '(√2x${Vrs})^2/${R}', '(${Vrs}*√2)^2/${R}'),
 A='${P0s}|${P03}|${P0bs}', tolerance='2',
 U='P₀ = V₀² / R = ${V0s}² / ${R} = ${P0s} W',
 V='When the diode conducts, the whole of the peak voltage V₀ is across R, so the peak power is V₀²/R.'))
parts.append(dict(pi=3, type='imageChoice',   # MS 8(b)(ii): B1 two humps of width 0.5T and two sections of zero power ; B1 humps of width 0.5T, minima P = 0, peaks P0 ; B1 sinusoidal shape, smooth troughs on the axis  = 3
 K=lab('(b)(ii)') + 'The power P in the resistor varies with time t. Which graph shows the variation of P with t between t = 0 and t = 2T?',
 U='Two humps, each of width 0.5T, with peaks at P₀ (sin² shape, smooth minima on the t-axis), and two sections of zero power also of width 0.5T.',
 V='P = V²/R. While the diode conducts (the first half of each period) P = P₀ sin²ωt, a smooth hump of width T/2 with its peak at P₀; while the diode does not conduct (the second half of each period) the power is zero.',
 **choice('p', 'ci1', 3)))
parts.append(dict(pi=4, type='explain',       # MS 8(b)(iii): B1 mean power within each hump is P0/2 from the symmetry of the curve ; B1 additional half factor from removal of half of the power in each cycle
 K=lab('(b)(iii)') + 'Use the answer in (b)(ii) to explain why the mean power in the resistor is ¼P<sub>0</sub>.',
 B=andor(['hump', 'half-cycle', 'half cycle', 'half-cycles', 'pulse', 'conducting', 'positive half', 'each peak', 'each half', 'section', 'conduction', 'while the diode conducts', 'when the diode conducts', 'half of each cycle', 'half of the cycle', 'half period'],
         ['½p0', '1/2p0', '0.5p0', 'p0/2', 'p0÷2', 'half p0', 'half of p0', 'half the peak power', 'half of the peak power', 'half the maximum power', 'half of the maximum power', 'half the maximum', 'half of the maximum', 'half the peak', 'half of the peak', '½ the peak', '½ of the peak', '½ the maximum', '½ of the maximum', 'half of the peak value', 'half the peak value', 'half p', 'p0 over 2', 'p0 divided by 2', 'average of p0', 'symmetr']),
 B2=andor(['zero', 'no power', '0 w', 'no current', 'does not conduct', 'not conduct', 'blocked', 'blocks', 'switched off', 'power is 0', 'nothing', 'gaps', 'no p.d.', 'no voltage'],
          ['half the time', 'half of the time', 'half the cycle', 'half of the cycle', 'half of each cycle', 'half of every cycle', 'half the period', 'half of the period', 'other half', 'second half', 'half the power', 'half of the power', '50%', 'for t/2', 'for 0.5t', 'for half'],
          vet('zero for a quarter', 'zero for one quarter', 'zero for 1/4')),
 U='Within each hump the mean power is ½P₀ (from the symmetry of the sin² curve). The power is zero for half of each cycle (the diode blocks), so the mean power over a whole cycle is a further half of this, ¼P₀.',
 V='The average of sin² over one hump is ½, so the mean power while the diode conducts is ½P₀. The diode conducts for only half of each cycle, so the mean power over the whole cycle is half of ½P₀, which is ¼P₀.'))
parts.append(dict(pi=5, type='calculation',   # MS 8(b)(iv): A1 <P> = Vrms^2 / R ; Vrms = sqrt( (1.6/4) x 45 ) = 4.2 V
 K=lab('(b)(iv)') + 'Use the information in (b)(iii) to determine the r.m.s. value of V<sub>OUT</sub>.',
 A='${Vos}|${Vo3}|${Vobs}', tolerance='3',
 U='⟨P⟩ = V<sub>r.m.s.</sub>² / R, so V<sub>r.m.s.</sub> = √[(${P0s} / 4) × ${R}] = ${Vobs} V'.replace('<sub>r.m.s.</sub>', 'rms'),
 V='The mean power is ¼P₀ and ⟨P⟩ = V_rms²/R, so V_rms = √(¼P₀R). (It equals V₀/2, half the peak input voltage.)'))
ALL += question(LV, '9702_s25_p42_q8', PAPER, 'calculation', 'Alternating currents', P8, G8, 'Half-wave rectification', parts)

if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1].endswith('.json'): write_json(ALL, sys.argv[1], start=2)
