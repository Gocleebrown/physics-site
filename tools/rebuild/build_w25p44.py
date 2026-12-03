##v1  A2 9702/44 Oct/Nov 2025 (w25) -- unattended run, built from the real QP + MS (not the model answer).
#   python3 build_w25p44.py out.json out.csv     (rows for the questions that fit; held questions are in HELD)
#   Every keyword comes from a mark-scheme line (MS ref in the comment above each part).
#   G values that draw figures are CALLED (IIFE) so ${fig} never prints function source.
#   Independent C marks (MS has two C1 lines): the higher level needs BOTH, C1 accepts EITHER
#   (written as AND-of-ORs by distributivity), so one equation alone earns exactly one mark.
import json, sys, csv, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rowlib import HDR, KW, andor, question, write_json, to_values

LV = 'A2'; PAPER = '9702_w25_p44'
def lab(s): return '<b>' + s + '</b> '
def kw(*a):
    for e in a: assert '|' not in e, e
    return '|'.join(dict.fromkeys(a))
def AO(*groups): return andor(*[list(dict.fromkeys(g)) for g in groups])
def nots(*a): return ['not:' + x for x in a]

# ---- JS helpers carried in G ----
EX = "(x,d)=>x.toExponential(d).replace('e+','e')"
US = "(n)=>String(n).replace(/-/g,'⁻').replace(/[0-9]/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d])"
SCI = "(x,d)=>{const p=x.toExponential(d).split('e');return p[0]+' × 10'+us(+p[1])}"
BASE = [('ex', EX), ('us', US), ('sci', SCI)]
# tiny SVG toolkit: H(w,h) header, L line, T text, A arrow, C circle, P polyline
SK = ("(()=>{const o={};o.H=(w,h)=>'<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 '+w+' '+h+'\" width=\"'+w+'\" height=\"'+h+'\" font-family=\"Arial,sans-serif\" font-size=\"13\" style=\"max-width:100%;height:auto\"><rect width=\"'+w+'\" height=\"'+h+'\" fill=\"#fff\"/>';"
      "o.L=(a,b,c,d,w,col,dash)=>'<line x1=\"'+a+'\" y1=\"'+b+'\" x2=\"'+c+'\" y2=\"'+d+'\" stroke=\"'+(col||'#000')+'\" stroke-width=\"'+(w||1.5)+'\"'+(dash?' stroke-dasharray=\"'+dash+'\"':'')+'/>';"
      "o.T=(x,y,s,anc,sz)=>'<text x=\"'+x+'\" y=\"'+y+'\" text-anchor=\"'+(anc||'middle')+'\"'+(sz?' font-size=\"'+sz+'\"':'')+'>'+s+'</text>';"
      "o.C=(x,y,r,fill,dash)=>'<circle cx=\"'+x+'\" cy=\"'+y+'\" r=\"'+r+'\" fill=\"'+(fill||'none')+'\" stroke=\"#000\" stroke-width=\"1.4\"'+(dash?' stroke-dasharray=\"'+dash+'\"':'')+'/>';"
      "o.P=(pts,w,col,dash)=>'<polyline fill=\"none\" stroke=\"'+(col||'#000')+'\" stroke-width=\"'+(w||2.4)+'\"'+(dash?' stroke-dasharray=\"'+dash+'\"':'')+' points=\"'+pts.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' ')+'\"/>';"
      "o.A=(a,b,c,d,w)=>{const t=Math.atan2(d-b,c-a),s=9;return o.L(a,b,c,d,w||1.8)+'<polygon points=\"'+c+','+d+' '+(c-s*Math.cos(t-0.4)).toFixed(1)+','+(d-s*Math.sin(t-0.4)).toFixed(1)+' '+(c-s*Math.cos(t+0.4)).toFixed(1)+','+(d-s*Math.sin(t+0.4)).toFixed(1)+'\"/>'};"
      "return o})()")
def G_(*pairs, draw=False):
    g = dict(BASE)
    if draw: g['sk'] = SK
    for k, v in pairs: g[k] = v
    return g
def opts(prefix, ci, kinds, maker):
    """G entries <prefix>0..3: correct drawing at index ci, the three wrong kinds elsewhere"""
    arr = "(()=>{const w=%s;const a=[];let j=0;for(let q=0;q<4;q++)a.push(q===%s?%s('ok'):%s(w[j++]));return a})()" % (json.dumps(kinds), ci, maker, maker)
    return [(prefix + 'all', arr)] + [(prefix + str(i), '%sall[%d]' % (prefix, i)) for i in range(4)]
def choice(prefix, ci, marks):
    return dict(answerType='imageChoice', imageOptions=json.dumps(['${%s%d}' % (prefix, i) for i in range(4)]),
                correctImageIndex='${%s}' % ci, imageChoiceMarks=str(marks), type='imageChoice')

ALL = []
HELD = [
 ('9702_w25_p44_q4', 'Q4 (10 marks), whole question held: frequency definition; simple harmonic motion from Fig 4.1 (a against x) and Fig 4.2 (kinetic energy against t); period explanation; angular frequency; any three other conclusions; interchange of kinetic and potential energy',
  'Part (b)(iii) is any three of six conclusions (SHM, amplitude, maximum speed, total energy, mass, maximum momentum) written in one box. The engine matches numbers anywhere in the answer, so it cannot tie each value to its quantity: swapped values (for example amplitude given as the speed value) would be credited, and strict word-and-number pairing would refuse correct typed forms. Whole question held.',
  'Decide whether Q4(b)(iii) may be split into separate boxes (for example pick three quantities, one box each), or accept loose number matching, or leave Q4 out.'),
]

# =====================================================================================================
# Q1  Binary star   MS 1(a) B1 B1 | (b)(i) C1 A1 | (ii) A1 | (iii) C1 C1 A1 | (iv) B1 B1 B1 = 11
# =====================================================================================================
BIN = ("(()=>{const sub=t=>'<tspan font-size=\"9\" dy=\"3\">'+t+'</tspan>';const W=420,H=330,cx=200,cy=165,rb=135,ra=rb/nr,xa=cx-ra,xb=cx+rb;let s=sk.H(W,H);"
       "s+=sk.C(cx,cy,ra,'none','4 3')+sk.C(cx,cy,rb,'none','4 3');s+=sk.C(xa,cy,13,'#bbb')+sk.C(xb,cy,8,'#bbb');s+=sk.C(cx,cy,2.5,'#000');"
       "s+=sk.T(cx,cy-9,'X');s+=sk.L(xa,cy,xa,cy-52,1,'#000','3 3')+sk.L(xb,cy,xb,cy-52,1,'#000','3 3')+sk.A((xa+xb)/2,cy-46,xa,cy-46,1)+sk.A((xa+xb)/2,cy-46,xb,cy-46,1);"
       "s+=sk.T((xa+xb)/2,cy-52,ds+' × 10¹² m');s+=sk.L(xa,cy,xa,cy+44,1,'#000','3 3')+sk.L(cx,cy,cx,cy+44,1,'#000','3 3')+sk.L(xb,cy,xb,cy+44,1,'#000','3 3');"
       "s+=sk.L(xa,cy+38,xb,cy+38,1)+sk.T((xa+cx)/2,cy+55,'R'+sub('A'))+sk.T((cx+xb)/2,cy+55,'R'+sub('B'));s+=sk.T(xa-18,cy+4,'star A','end')+sk.T(xb+14,cy+4,'star B','start');"
       "s+=sk.T(cx,cy+rb-8,'orbit of B','middle',11)+sk.T(cx+34,cy+88,'orbit of A','middle',11)+sk.L(cx+ra*0.45,cy+ra*0.89,cx+30,cy+76,0.8);s+=sk.T(W-8,H-8,'Figure 1.1 (not to scale)','end',11);return s+'</svg>'})()")
G1 = G_(('nr', 'Math.round(nrp)'), ('nw', "({2:'double',3:'three times',4:'four times'})[nr]"), ('n1', 'nr+1'),
  ('mb', '+mbp.toPrecision(2)'), ('ma', '+(nr*mb).toPrecision(3)'), ('mbs', 'mb.toFixed(1)'), ('mas', 'ma.toFixed(1)'),
  ('d', '+dp.toPrecision(2)'), ('ds', 'd.toFixed(1)'),
  ('F', '6.67e-11*ma*1e30*mb*1e30/Math.pow(d*1e12,2)'), ('Fk', 'ex(F,1)'), ('Fsh', 'sci(F,1)'),
  ('ac', 'F/(ma*1e30)'), ('ak', 'ex(ac,1)'), ('ac2', 'Number(F.toPrecision(2))/(ma*1e30)'), ('ak2', 'ex(ac2,1)'), ('ash', 'sci(ac,1)'),
  ('r', 'd*1e12/n1'), ('rk', 'ex(r,1)'), ('rsh', 'sci(r,2)'),
  ('T', '2*Math.PI*Math.sqrt(r/ac)'), ('Tk', 'ex(T,1)'), ('Tk2', 'ex(2*Math.PI*Math.sqrt(r/Number(ak)),1)'), ('Tk3', 'ex(2*Math.PI*Math.sqrt(Number(rk)/Number(ak)),1)'), ('Tk4', 'ex(2*Math.PI*Math.sqrt(r/Number(ak2)),1)'), ('Tk5', 'ex(2*Math.PI*Math.sqrt(Number(rk)/Number(ak2)),1)'), ('Tsh', 'sci(T,1)'), ('d2k', 'ex(d*d*1e24,2)'),
  ('fig', BIN), draw=True)
P1 = {'mbp': [1.0, 3.0], 'nrp': [1.5, 4.49], 'dp': [2.0, 5.0]}
AEQ = ['a=rω^2', 'rω^2', 'ω^2r', 'ω^2xr', 'rxω^2', 'ω^2*r', 'r*ω^2', 'rw^2', 'w^2r', 'w^2xr', 'rxw^2', 'omega^2r', 'romega^2', 'omega^2xr', 'rxomega^2', 'v^2/r', '4π^2r/t^2', '4pi^2r/t^2', '(2π/t)^2', '(2pi/t)^2', '2π√(r/a)', '2π√r/a', '2πsqrt(r/a)', '2pisqrt(r/a)']
BEQ = ['2π/t', '2pi/t', '2xπ/t', '2*π/t', '2πr/t', '2pir/t', '2xπxr/t', '2*π*r/t', '2π/ω', '2pi/w', '2π/w', '2pi/omega', '4π^2r/t^2', '4pi^2r/t^2', '2π√(r/a)', '2π√r/a', '2πsqrt(r/a)', '2pisqrt(r/a)']
RAD = ['${rk}', 'd/${n1}', 'e12/${n1}', 'e12)/${n1}', '10^12/${n1}', '10^12)/${n1}', '${ds}/${n1}']
parts = []
parts.append(dict(pi=0, type='definition',   # MS 1(a): B1 force proportional to product of masses ; B1 inversely proportional to square of separation
 K=lab('(a)') + 'State Newton’s law of gravitation.',
 B=AO(['proportional to product of masses', 'proportional to product of two masses', 'proportional to product of their masses', 'proportional to product of both masses', 'proportional to product of point masses', 'proportional to product of two point masses', 'proportional to product of mass', 'proportional to masses multiplied'], nots('inversely proportional to product', 'not proportional', 'proportional to sum')),
 B2=AO(['inversely proportional to square of separation', 'inversely proportional to square of their separation', 'inversely proportional to square of distance', 'inversely proportional to square of their distance', 'inversely proportional to separation squared', 'inversely proportional to their separation squared', 'inversely proportional to distance squared', 'inversely proportional to distance between them squared', 'inversely proportional to square of separation between', 'inversely proportional to distance between them squared', 'inversely proportional to square of centre to centre distance'], nots('not inversely', 'square root')),
 U='The gravitational force between two point masses is directly proportional to the product of the masses and inversely proportional to the square of their separation.',
 V='Two points are needed: the force is proportional to the product of the masses, and inversely proportional to the square of the separation of the point masses.'))
parts.append(dict(pi=1, type='calculation',  # MS 1(b)(i): C1 substitution ; A1 force
 K=lab('(b)') + 'Star A, of mass ${mas} × 10³⁰ kg, and star B, of mass ${mbs} × 10³⁰ kg, form a binary system. The distance between their centres is ${ds} × 10¹² m. Each star moves in a circle about the common centre of gravity X, as shown in Figure 1.1. The orbital radius R<sub>B</sub> of star B is ${nw} the orbital radius R<sub>A</sub> of star A.<br>${fig}<br>' + lab('(b)(i)') + 'Using Newton’s law of gravitation, find the size of the force that each star exerts on the other. Give your answer in N.',
 C1=AO(['6.67e-11'], ['${mas}e30'], ['${mbs}e30'], [')^2', 'e12^2', '10^12^2', ')**2', 'e12**2', '${d2k}']),
 A=AO(['${Fk}']), tolerance='1',
 U='F = G m_A m_B / x² = (6.67 × 10⁻¹¹ × ${mas}e30 × ${mbs}e30) / (${ds}e12)² = ${Fsh} N',
 V='Use F = Gm₁m₂/x² where x is the full separation of the two stars (not an orbital radius): F = ${Fsh} N.'))
parts.append(dict(pi=2, type='calculation',  # MS 1(b)(ii): A1 a = F/m
 K=lab('(b)(ii)') + 'Find the magnitude of the centripetal acceleration of star A, in m s<sup>−2</sup>.',
 A=AO(['${ak}', '${ak2}']), tolerance='1',
 U='a = F / m_A = ${Fsh} / (${mas}e30) = ${ash} m s⁻²',
 V='The gravitational force provides the centripetal force on star A, so a = F/m_A. Follow through from (b)(i).'))
parts.append(dict(pi=3, type='calculation',  # MS 1(b)(iii): C1 a=rω² and ω=2π/T (or v²/r and v=2πr/T) ; C1 r = separation/(n+1) ; A1 T
 K=lab('(b)(iii)') + 'Using your value from (b)(ii), find the time, in s, that star A takes to complete one orbit.',
 C2=AO(AEQ, BEQ, RAD),
 C1=AO(AEQ + RAD, BEQ + RAD),
 A=AO(['${Tk}', '${Tk2}', '${Tk3}', '${Tk4}', '${Tk5}']), tolerance='1',
 U='R_A = ${ds}e12/${n1} = ${rsh} m. a = rω² and ω = 2π/T, so T = 2π√(r/a) = 2π√(${rsh} / ${ash}) = ${Tsh} s',
 V='X is the centre of gravity, so R_A + R_B equals the separation and R_A = separation/${n1}. Then a = 4π²R_A/T² gives T = ${Tsh} s. Follow through from (b)(ii).'))
GT = ['greater', 'larger', 'bigger', 'higher', 'more than']
GTN = nots('less', 'smaller', 'lower', 'equal', 'same', 'not ', 'than b', 'than that of b', 'than star b', 'than that of star b', 'a>b', 'b<a', 'exact:aisgreater', 'exact:aislarger', 'exact:aisbigger', 'exact:agreater', 'exact:staraisgreater')
parts.append(dict(pi=4, type='conceptual',   # MS 1(b)(iv): B1 acceleration B greater than A
 K=lab('(b)(iv)') + 'Compare star B with star A. Write “less than”, “equal to” or “greater than” to complete each statement.<br><br><b>1.</b> The centripetal acceleration of star B is … that of star A.',
 B=AO(GT, GTN), U='greater than',
 V='Both stars feel the same size of force, and star B has the smaller mass, so a = F/m is greater for B.'))
parts.append(dict(pi=5, type='conceptual',   # MS 1(b)(iv): B1 linear speed B greater than A
 K=lab('(b)(iv) 2.') + 'The linear speed of star B is … that of star A.',
 B=AO(GT, GTN), U='greater than',
 V='Both stars have the same angular speed and B has the larger orbital radius, so v = rω is greater for B.'))
parts.append(dict(pi=6, type='conceptual',   # MS 1(b)(iv): B1 period B equal to A
 K=lab('(b)(iv) 3.') + 'The orbital period of star B is … that of star A.',
 B=AO(['equal', 'same', 'identical'], nots('not ', 'greater', 'larger', 'bigger', 'less', 'smaller', 'unequal', 'different')), U='equal to',
 V='The two stars stay on opposite sides of X, so they take the same time for one orbit.'))
ALL += question(LV, '9702_w25_p44_q1', PAPER, 'calculation', 'Gravitational fields,Circular motion', P1, G1, 'A binary star system', parts)

# =====================================================================================================
# Q2  Ideal gas   MS 2(a)(i) B1 B1 B1 | (a)(ii) M1 A1 | (b) C1 A1 = 7
# =====================================================================================================
G2 = G_(('gi', 'Math.floor(gip)'), ('gas', "['nitrogen','oxygen','fluorine','chlorine'][gi]"), ('an', '[14,16,19,35][gi]'), ('mm', '2*an'),
        ('rt', 'Math.sqrt(an)'), ('rts', 'rt.toFixed(1)'))
P2 = {'gip': [0, 3.99]}
swap = []
for s, wrong in (('p', ['volume', 'boltzmann']), ('v', ['pressure', 'boltzmann']), ('k', ['pressure', 'volume'])):
    for w in wrong:
        for j in ('=', ':', 'is', '-', '=the', 'isthe', ':the'):
            swap.append(s + j + w)
parts = []
parts.append(dict(pi=0, type='definition',   # MS 2(a)(i): B1 p = pressure, V = volume, k = Boltzmann constant
 K=lab('(a)') + 'The equation of state for an ideal gas may be written <i>pV</i> = <i>NkT</i>.<br><br>' + lab('(a)(i)') + 'State the meaning of the symbols <i>p</i>, <i>V</i> and <i>k</i> in this equation.',
 B=AO(['pressure'], ['volume'], ['boltzmann'], nots(*swap, 'stefan')),
 U='p is the pressure of the gas, V is the volume of the gas and k is the Boltzmann constant.',
 V='All three are needed: pressure, volume and the Boltzmann constant.'))
parts.append(dict(pi=1, type='definition',   # MS 2(a)(i): B1 N = number of molecules
 K=lab('(a)(i)') + 'State the meaning of the symbol <i>N</i>.',
 B=AO(['number of molecules', 'number of gas molecules', 'number of particles', 'number of gas particles', 'no. of molecules', 'no of molecules'], nots('moles', 'avogadro', 'per unit volume')),
 U='N is the number of molecules in the gas.', V='N counts molecules (not moles).'))
parts.append(dict(pi=2, type='definition',   # MS 2(a)(i): B1 T = thermodynamic temperature
 K=lab('(a)(i)') + 'State the meaning of the symbol <i>T</i>.',
 B=AO(['thermodynamic temperature', 'thermodynamic temp', 'absolute temperature', 'absolute temp'], nots('celsius')),
 U='T is the thermodynamic temperature of the gas.', V='The temperature must be the thermodynamic (absolute) temperature.'))
THIRD = ['1/3nm', '⅓nm', '(1/3)nm', '1/3xnm', '1/3xnxm', '1/3*n*m', 'nm<c^2>/3', 'nmc^2/3', 'nm⟨c^2⟩/3', '1/3m<c', '⅓m<c', '1/3m⟨c', '⅓m⟨c', '1/3mc', '⅓mc', '(1/3)m', 'm<c^2>=3kt', 'm⟨c^2⟩=3kt', 'mc^2=3kt', 'm<c^2>/3', 'm⟨c^2⟩/3', 'mc^2/3']
FIN = ['3/2kt', '(3/2)kt', '1.5kt', '3kt/2', '3/2xkt', '(3/2)xkt', '1.5xkt', '3/2*kt', '1.5*kt', '3/2xkxt', '1.5xkxt', '(3kt)/2', '1.5 k t', '3/2 k t']
parts.append(dict(pi=3, type='explain',      # MS 2(a)(ii): M1 NkT = 1/3 Nm<c2> ; A1 EK = 1/2 m<c2> = 3/2 kT
 K=lab('(a)(ii)') + 'Using the equation of state, derive an expression for the average translational kinetic energy <i>E</i><sub>K</sub> of a particle in the gas in terms of some or all of <i>N</i>, <i>k</i> and <i>T</i>.',
 M=AO(THIRD, ['kt']),
 A=AO(FIN, nots('3/2kt/n', '3/2)kt/n', '1.5kt/n', '3kt/2n', 'ek=3/2nkt', 'ek=(3/2)nkt', 'ek=1.5nkt', 'ek=3nkt/2')),
 U='pV = NkT = ⅓Nm⟨c²⟩, so m⟨c²⟩ = 3kT and E_K = ½m⟨c²⟩ = (3/2)kT',
 V='Set the equation of state equal to the kinetic theory result pV = ⅓Nm⟨c²⟩, cancel N, then use E_K = ½m⟨c²⟩.'))
parts.append(dict(pi=4, type='calculation',  # MS 2(b): C1 (1/2)m<c2> same for both gases ; A1 ratio = sqrt(mO/mH)
 K=lab('(b)') + 'Hydrogen gas has molecules made of two atoms, each of nucleon number 1. In ${gas} gas, each molecule is made of two atoms, each of nucleon number ${an}.<br>Both gases behave as ideal gases, and a sample of each is held at the same temperature.<br><br>Find the value of<br><div style="text-align:center">r.m.s. speed of hydrogen molecules ÷ r.m.s. speed of ${gas} molecules</div>',
 C1=kw('${mm}/2', '${an}/1', 'm<c^2> must be same', 'm<c2> must be same', 'm<c2> must be the same', 'm<c^2> must be the same', 'm<c2> is same', 'm<c2> is the same', 'm<c2> same', 'm⟨c^2⟩ must be same', 'm⟨c^2⟩ must be the same', 'm<c^2> is same', 'm<c^2> same', 'm<c^2> is the same', 'm⟨c^2⟩ is the same', 'm⟨c^2⟩ same', 'mc^2 is same', 'mc^2 is the same', 'mc^2 same', 'm<c^2> is constant', 'mc^2 is constant', 'same kinetic energy', 'same average kinetic energy', 'same mean kinetic energy', 'same translational kinetic energy', 'same average translational kinetic energy', 'kinetic energies are equal', 'kinetic energies are the same', 'kinetic energy is the same', 'equal kinetic energy', 'equal average kinetic energy', 'exact:sameke', 'ke is the same', 'same mean ke', 'same average ke', '1/√m', 'inversely proportional to √m', 'inversely proportional to square root of mass'),
 A=AO(['${rts}']),
 U='Same temperature, so ½m⟨c²⟩ is the same for both. ratio = √(m_${gas} / m_H) = √(${mm} / 2) = ${rts}',
 V='At the same temperature the molecules have the same average kinetic energy, so c_rms is proportional to 1/√m.'))
ALL += question(LV, '9702_w25_p44_q2', PAPER, 'calculation', 'Thermal physics', P2, G2, 'The ideal gas equation and molecular speeds', parts)

# =====================================================================================================
# Q3  Internal energy and p-V changes   MS 3(a) B1 B1 | (b)(i) C1 A1 | (ii) A1 | (iii) A1 | (iv) B1 B1 B1 = 9
# =====================================================================================================
PVG = ("(kind)=>{const W=380,H=290,x0=62,y0=245,gw=290,gh=220,X=v=>x0+v/0.04*gw,Y=p=>y0-p/6*gh;let s=sk.H(W,H);"
       "for(let i=0;i<=40;i++)s+=sk.L(X(i/1000),Y(0),X(i/1000),Y(6),i%5?0.5:1,i%10?'#ddd':'#999');for(let j=0;j<=30;j++)s+=sk.L(X(0),Y(j/5),X(0.04),Y(j/5),0.5,j%5?'#ddd':'#999');"
       "s+=sk.L(x0,y0,x0+gw,y0,1.5)+sk.L(x0,y0,x0,y0-gh,1.5);for(const v of [0,0.01,0.02,0.03,0.04])s+=sk.T(X(v),y0+16,String(v));for(const p of [0,2,4,6])s+=sk.T(x0-8,Y(p)+4,String(p),'end');"
       "s+=sk.T(x0+gw/2,y0+34,'volume / m³')+sk.T(14,Y(3),'p / 10⁵ Pa','middle').replace('<text ','<text transform=\"rotate(-90 14 '+Y(3)+')\" ');"
       "const A=[X(va),Y(pa)];s+=sk.C(A[0],A[1],3.5,'#000')+sk.T(A[0]-9,A[1]+15,'A');"
       "if(kind){const slant=kind==='slant',B=[slant?X(va+0.004):X(va),Y(pb)];const ve=(kind==='ok'||kind==='line')?vc:v2,v1=slant?va+0.004:va;"
       "s+=sk.P([A,B],2.6,'#c00')+sk.T((A[0]+B[0])/2-10,(A[1]+B[1])/2+4,'X');const pts=[];for(let i=0;i<=60;i++){const u=i/60,v=v1+(ve-v1)*u;let p;"
       "if(kind==='line')p=pb+(pa-pb)*u;else if(kind==='bulge')p=pb-(pb-pa)*u*u;else{const c=(pa*ve-pb*v1)/(pb-pa),k=pb*(v1+c);p=k/(v+c)}pts.push([X(v),Y(p)])}"
       "s+=sk.P(pts,2.6,'#06c')+sk.T(pts[28][0]+11,pts[28][1]-7,'Y')}return s+'</svg>'}")
G3 = G_(('pa', '(10+2*Math.floor(pap))/10'), ('va', '(8+2*Math.floor(vap))/1000'), ('kk', "[2,2.5][Math.floor(kp)]"),
  ('pb', '+(pa*kk).toFixed(2)'), ('vc', '+(va*kk).toFixed(4)'), ('v2', '+(vc+0.008).toFixed(4)'), ('TA', '10*Math.round(tap/10)'), ('TB', '(TA*kk).toFixed(0)'),
  ('pas', 'pa.toFixed(1)'), ('pbs', 'pb.toFixed(1)'), ('vas', 'va.toFixed(3)'), ('U', '1.5*pa*1e5*va'), ('Uk', 'ex(U,1)'), ('Ush', 'U.toFixed(0)'),
  ('vck', 'ex(vc,2)'), ('vcs', 'vc.toFixed(3)'),
  ('pv', PVG), ('fig', 'pv(null)'), ('cv', 'Math.floor(cvp)'), *opts('o', 'cv', ['line', 'bulge', 'slant'], 'pv'), draw=True)
P3 = {'pap': [0, 4.99], 'vap': [0, 2.99], 'kp': [0, 1.99], 'tap': [250, 450], 'cvp': [0, 3.99]}
U32 = ['3/2pv', '(3/2)pv', '1.5pv', '3pv/2', '3/2xpv', '(3/2)xpv', '1.5xpv', '3/2xpxv', '1.5xpxv', '3/2*p*v', '1.5*p*v']
parts = []
parts.append(dict(pi=0, type='definition',   # MS 3(a): B1 total KE associated with random motion of molecules ; B1 PE is zero
 K=lab('(a)') + 'With reference to molecular kinetic energy and molecular potential energy, explain what is meant by the internal energy of an ideal gas.',
 B=AO(['kinetic energ'], ['random'], ['total', 'sum'], nots('not random')),
 B2=AO(['potential energy is zero', 'potential energy of molecules is zero', 'potential energy of particles is zero', 'potential energy is 0', 'potential energy = 0', 'potential energy equals zero', 'potential energy of molecules is 0', 'potential energy of molecules equals zero', 'potential energies are zero', 'potential energies of molecules are zero', 'no potential energy', 'no molecular potential energy', 'zero potential energy', 'zero molecular potential energy', 'molecular potential energy is zero', 'potential energy being zero', 'pe is zero', 'pe=0', 'pe = 0', 'ep=0', 'ep is zero'], nots('potential energy is not zero', 'kinetic energy is zero')),
 U='The total kinetic energy associated with the random motion of the molecules; the potential energy of the molecules is zero.',
 V='An ideal gas has no intermolecular forces, so its molecular potential energy is zero and the internal energy is just the total kinetic energy of random motion.'))
parts.append(dict(pi=1, type='calculation',  # MS 3(b)(i): C1 pV = NkT and U = 3/2 NkT ; A1 U = 3/2 pV
 K=lab('(b)') + 'An ideal gas starts in state A, where its pressure is ${pas} × 10⁵ Pa, its volume is ${vas} m<sup>3</sup> and its temperature is ${TA} K, as shown in Figure 3.1.<br>${fig}<br>Two changes then take place, one after the other.<br>Change X: the gas is heated at constant volume until its pressure is ${pbs} × 10⁵ Pa. It is then in state B.<br>Change Y: the gas then expands at constant temperature until it is back at its first pressure. It is then in state C.<br><br>' + lab('(b)(i)') + 'Find the internal energy of the gas in state A, in J.',
 C1=AO(U32 + ['3/2nkt', '(3/2)nkt', '1.5nkt', '3nkt/2', '1.5', '3/2'], U32 + ['pv=nkt', '${pas}e5'], U32 + ['pv=nkt', '${vas}']),
 A=AO(['${Uk}']), tolerance='0',
 U='U = (3/2)NkT and pV = NkT, so U = (3/2)pV = 1.5 × ${pas}e5 × ${vas} = ${Ush} J',
 V='For an ideal gas U = (3/2)NkT = (3/2)pV.'))
parts.append(dict(pi=2, type='numeric',      # MS 3(b)(ii): A1 temperature
 K=lab('(b)(ii)') + 'Find the thermodynamic temperature of the gas in state B, in K.',
 A=AO(['${TB}']),
 U='At constant volume p is proportional to T: T_B = ${TA} × ${pbs}/${pas} = ${TB} K',
 V='Volume and amount of gas are fixed, so p/T is constant.'))
parts.append(dict(pi=3, type='numeric',      # MS 3(b)(iii): A1 volume
 K=lab('(b)(iii)') + 'Find the volume of the gas in state C, in m<sup>3</sup>.',
 A=AO(['${vck}']),
 U='At constant temperature pV is constant: V_C = ${pbs} × ${vas} / ${pas} = ${vcs} m³',
 V='Change Y is isothermal, so p_B V_B = p_C V_C and p_C equals the first pressure.'))
parts.append(dict(pi=4, **choice('o', 'cv', 3),   # MS 3(b)(iv): B1 vertical X ; B1 curve from B, decreasing negative gradient ; B1 Y ends at (VC, pA)
 K=lab('(b)(iv)') + 'Which graph correctly shows change X (red line labelled X) and change Y (blue line labelled Y)?',
 U='X is a vertical straight line up from A to B. Y is a curve from B with a negative gradient of decreasing size, ending at C, at the first pressure and the volume found in (b)(iii).',
 V='Constant volume gives a vertical line. At constant temperature p is proportional to 1/V, a curve that flattens as V increases and passes through B and C.'))
ALL += question(LV, '9702_w25_p44_q3', PAPER, 'calculation', 'Thermal physics', P3, G3, 'Internal energy and changes of state of an ideal gas', parts)

# =====================================================================================================
# Q5  Electric potential and field   MS 5(a) B1 B1 B1 | (b)(i) B1 | (b)(ii) B1 B1 B1 | (c) C1 A1 = 9
# =====================================================================================================
SPH = ("(()=>{const W=420,H=270,cx=210,cy=115,R=78,a=qa*Math.PI/180;const qx=cx+135*Math.cos(a),qy=cy-135*Math.sin(a)*0.8;let s=sk.H(W,H);"
       "s+=sk.C(cx,cy,R);for(let i=0;i<10;i++){const t=(i*36+18)*Math.PI/180;s+=sk.T(cx+(R-10)*Math.cos(t),cy-(R-10)*Math.sin(t)+5,'+')}"
       "s+=sk.L(30,cy,400,cy,1,'#000','4 3')+sk.T(18,cy+5,'X')+sk.T(410,cy+5,'Y');s+=sk.A(cx,cy,cx+R*0.6,cy-R*0.8,1)+sk.T(cx+14,cy-32,'R');"
       "s+=sk.C(355,cy,3,'#000')+sk.T(355,cy-9,'P')+sk.L(cx,cy,cx,235,1,'#000','4 3')+sk.L(355,cy,355,235,1,'#000','4 3')+sk.A(cx,228,355,228,1)+sk.T(282,222,'x');"
       "s+=sk.C(qx,qy,3,'#000')+sk.T(qx,qy+(qa>180?18:-9),'Q');s+=sk.T(W-6,H-6,'Figure 5.1','end',11);return s+'</svg>'})()")
ARW = ("(kind)=>{const W=300,H=220,cx=150,cy=110,R=45,a=qa*Math.PI/180,qx=cx+85*Math.cos(a),qy=cy-85*Math.sin(a);let s=sk.H(W,H);"
       "s+=sk.C(cx,cy,R)+sk.T(cx,cy-R+16,'+')+sk.T(cx-R+11,cy+5,'+')+sk.T(cx+R-11,cy+5,'+')+sk.T(cx,cy+R-8,'+');s+=sk.L(20,cy,280,cy,1,'#000','4 3')+sk.C(cx,cy,2,'#000')+sk.C(qx,qy,3.5,'#000');"
       "let dx,dy;if(kind==='ok'){dx=Math.cos(a);dy=-Math.sin(a)}else if(kind==='in'){dx=-Math.cos(a);dy=Math.sin(a)}else if(kind==='par'){dx=Math.cos(a)>0?1:-1;dy=0}else{dx=0;dy=-Math.sin(a)>0?1:-1}"
       "const len=kind==='in'?34:44;s+=sk.A(qx,qy,qx+len*dx,qy+len*dy,2.4);s+=sk.T(qx+(Math.cos(a)>0?-12:12),qy+(Math.sin(a)>0?-8:16),'Q');return s+'</svg>'}")
EG = ("(kind)=>{const W=380,H=270,cx=200,cy=135,sx=52,sy=105,X=x=>cx+x*sx,Y=e=>cy-e*sy;let s=sk.H(W,H);"
      "for(const v of [-3,-2,-1,1,2,3])s+=sk.L(X(v),Y(1),X(v),Y(-1),0.6,'#ccc');for(const e of [-1,-0.5,-0.25,0.25,0.5,1])s+=sk.L(X(-3),Y(e),X(3),Y(e),0.6,'#ccc');"
      "s+=sk.L(X(-3),cy,X(3),cy,1.4)+sk.L(cx,Y(1.12),cx,Y(-1.12),1.4);const lb={'-3':'−3R','-2':'−2R','-1':'−R','1':'R','2':'2R','3':'3R'};for(const k in lb)s+=sk.T(X(+k),cy+(+k<0?-5:15),lb[k],'middle',11);"
      "for(const p of [[1,'E₀'],[0.5,'½E₀'],[0.25,'¼E₀'],[-0.25,'−¼E₀'],[-0.5,'−½E₀'],[-1,'−E₀']])s+=sk.T(cx+(p[0]>0?-5:5),Y(p[0])+4,p[1],p[0]>0?'end':'start',11);"
      "s+=sk.T(cx+8,14,'E','start')+sk.T(X(3)+12,cy+4,'x');for(const side of [1,-1]){const pts=[];for(let i=0;i<=60;i++){const r=1+2*i/60;let e;"
      "if(kind==='inv')e=1/r;else if(kind==='lin')e=(3-r)/2;else e=1/(r*r);if(side<0&&kind!=='even')e=-e;pts.push([X(side*r),Y(e)])}s+=sk.P(pts,2.6,'#06c')}return s+'</svg>'}")
G5 = G_(('qa', '[212,148,328,32][Math.floor(qp)]'), ('arw', ARW), ('eg', EG), ('fig', SPH),
  ('ca', 'Math.floor(cap)'), ('ce', 'Math.floor(cep)'), *opts('a', 'ca', ['in', 'par', 'vert'], 'arw'), *opts('e', 'ce', ['even', 'inv', 'lin'], 'eg'),
  ('rr', '+rp.toPrecision(2)'), ('rs', 'rr.toFixed(1)'), ('EP', '-Math.pow(1.60e-19,2)/(4*Math.PI*8.85e-12*rr*1e-11)'), ('Ek', 'ex(EP,1)'), ('Esh', 'sci(EP,1)'), draw=True)
P5 = {'qp': [0, 3.99], 'cap': [0, 3.99], 'cep': [0, 3.99], 'rp': [3.0, 9.0]}
OB = ['work is done on', 'work done on', 'work is done to', 'work done to', 'work must be done', 'work has to be done', 'work needs to be done', 'work is needed', 'work is required', 'work required', 'work needed', 'positive work', 'work is done in', 'work done in', 'requires work', 'needs work', 'must do work']
BY = ['work is done by', 'work done by', 'charges do work', 'charge does work', 'protons do work', 'proton does work', 'they do work']
TO = ['towards', 'toward', 'closer', 'together', 'from infinity', 'nearer', 'approach', 'bring', 'brought', 'near']
AP = ['apart', 'away from each other', 'separate', 'further from each other', 'to infinity']
parts = []
parts.append(dict(pi=0, type='explain',      # MS 5(a): B1 potential zero at infinity ; B1 proton positive so repels positive ; B1 work done on charges moving together / by charges moving apart
 K=lab('(a)') + 'Explain why the electric potential near an isolated proton is positive.',
 B=AO(['zero at infinity', 'zero potential at infinity', 'potential at infinity is zero', 'potential is zero at infinity', 'potential at infinity = 0', 'potential at infinity is 0', 'potential is 0 at infinity', 'infinity is zero', 'infinity potential is zero', 'zero at an infinite distance', 'zero at infinite distance', 'infinity where potential is zero', 'infinity, where potential is zero', 'infinity the potential is zero', 'at infinity potential is zero'], nots('not zero', 'field is zero at infinity', 'field strength is zero at infinity')),
 B2=AO(['repel', 'repuls'], ['positive', '+'], nots('not repel', 'repels negative', 'repel negative')),
 B3=AO(OB + BY, TO + AP, OB + AP, TO + BY, nots('no work', 'not work', 'work done is negative', 'negative work')),
 U='Electric potential is defined as zero at infinity. A proton is positively charged, so it repels another positive charge. So work is done on the two positive charges to move them towards each other.',
 V='Potential is zero at infinity; like charges repel; so positive work is needed to bring a positive test charge from infinity.'))
parts.append(dict(pi=1, **choice('a', 'ca', 1),   # MS 5(b)(i): B1 arrow through Q directly away from centre
 K=lab('(b)') + 'An isolated, positively charged metal sphere has radius <i>R</i>, as shown in Figure 5.1. The line XY passes through the centre of the sphere. Point P is on XY at a variable displacement <i>x</i> from the centre. Point Q is fixed and is not on XY. The electric field strength at the surface of the sphere is <i>E</i><sub>0</sub>.<br>${fig}<br>' + lab('(b)(i)') + 'Which diagram shows the direction of the electric field at point Q?',
 U='The arrow at Q points directly away from the centre of the sphere.', V='The field of a positively charged sphere is radial and directed outwards.'))
parts.append(dict(pi=2, **choice('e', 'ce', 3),   # MS 5(b)(ii): B1 through (R,E0),(2R,E0/4) ; B1 gradients ; B1 top right and bottom left
 K=lab('(b)(ii)') + 'Which graph shows the variation of the electric field strength <i>E</i> at point P with <i>x</i>, from <i>x</i> = −3<i>R</i> to <i>x</i> = 3<i>R</i>, outside the sphere? Take the direction from X to Y as positive.',
 U='Two curves: for x from R to 3R, E falls from E₀ through ¼E₀ at 2R with a gradient of decreasing size; for x from −3R to −R, E is negative, reaching −E₀ at −R.',
 V='Outside the sphere E is proportional to 1/x² and points away from the centre, so it is positive for positive x and negative for negative x.'))
parts.append(dict(pi=3, type='calculation',  # MS 5(c): C1 substitution ; A1 -4.3e-18 J (negative)
 K=lab('(c)') + 'In a model of a hydrogen atom, the electron is ${rs} × 10<sup>−11</sup> m from the proton. Find the electric potential energy of this proton–electron pair, in J.',
 C1=AO(['1.60e-19', '2.56e-38'], ['8.85e-12', '8.99e9', '8.988e9', '9.0e9'], ['${rs}e-11'], ['^2', 'x1.6', '*1.6', '2.56e-38'], nots('e-11)^2', '10^-11)^2', 'e-11^2', '10^-11^2', '/r^2')),
 A=AO(['${Ek}']), tolerance='1',
 U='E_P = Qq/(4πε₀r) = −(1.60e-19)² / (4π × 8.85e-12 × ${rs}e-11) = ${Esh} J',
 V='The two charges have opposite signs, so the potential energy is negative.'))
ALL += question(LV, '9702_w25_p44_q5', PAPER, 'calculation', 'Electric fields', P5, G5, 'Electric potential, field and potential energy', parts)

# =====================================================================================================
# Q6  Rectification and smoothing   MS 6(a) B1 | B1 | B1 B1 | (b)(i) C1 A1 | (ii) A1 | (iii) B1 B1 B1 | (c)(i) B1 | (ii) C1 A1 | (iii) C1 A1 = 15
# =====================================================================================================
# diode glyph centred at (x,y), horizontal, dir = +1 pointing right, -1 pointing left
DIO = ("(x,y,d)=>'<polygon points=\"'+(x-7*d)+','+(y-8)+' '+(x-7*d)+','+(y+8)+' '+(x+7*d)+','+y+'\" fill=\"#fff\" stroke=\"#000\" stroke-width=\"1.5\"/>'+sk.L(x+7*d,y-8,x+7*d,y+8,1.8)")
BRG = ("(kind)=>{const W=300,H=230;let s=sk.H(W,H);const xl=40,xm=150,xr=260,yt=22,ym=72,yb=190;"
       "s+=sk.L(xl,yt,135,yt)+sk.L(165,yt,xr,yt)+sk.C(135,yt,3,'#fff')+sk.C(165,yt,3,'#fff')+sk.T(150,yt+5,'~','middle',18)+sk.T(150,12,'V<tspan font-size=\"9\" dy=\"3\">IN</tspan>');"
       "s+=sk.L(xl,yt,xl,yb)+sk.L(xr,yt,xr,yb)+sk.L(xl,ym,xr,ym)+sk.L(xl,yb,xr,yb)+sk.L(xm,ym,xm,yb);"
       "s+='<rect x=\"143\" y=\"108\" width=\"14\" height=\"46\" fill=\"#fff\" stroke=\"#000\" stroke-width=\"1.5\"/>'+sk.T(168,136,'R')+sk.T(122,136,'V<tspan font-size=\"8\" dy=\"3\">OUT</tspan>','middle',11);"
       "for(const n of [[xm,ym],[xm,yb],[xl,ym],[xr,ym]])s+=sk.C(n[0],n[1],3,'#000');"
       "s+=dio(205,ym,g);"
       "if(!kind){for(const q of [[95,ym],[95,yb],[205,yb]])s+=sk.C(q[0],q[1],19,'#fff','4 3')}else{"
       "const t={ok:[-1,1,-1],same:[1,1,1],swap:[-1,-1,1],mix:[1,-1,-1]}[kind];s+=dio(95,ym,t[0]*g)+dio(95,yb,t[1]*g)+dio(205,yb,t[2]*g)}"
       "return s+'</svg>'}")
VOG = ("(kind)=>{const W=380,H=262,x0=60,cy=130,gw=290,sy=100,tm=1.15*Tn,X=t=>x0+t/tm*gw,Y=v=>cy-v/40*sy;let s=sk.H(W,H);"
       "for(const v of [-40,-30,-20,-10,10,20,30,40])s+=sk.L(x0,Y(v),x0+gw,Y(v),0.5,'#ddd');for(const t of [Tn/4,Tn/2,3*Tn/4,Tn])s+=sk.L(X(t),Y(40),X(t),Y(-40),0.6,'#ccc');"
       "s+=sk.L(x0,Y(40),x0,Y(-40),1.4)+sk.L(x0,cy,x0+gw,cy,1.4);for(const v of [-40,0,40])s+=sk.T(x0-6,Y(v)+4,String(v),'end');s+=sk.T(X(Tn/2),Y(-40)+14,(Tn/2).toFixed(3))+sk.T(X(Tn),Y(-40)+14,Tn.toFixed(2))+sk.T(x0+gw/2,H-4,'t / s');"
       "for(const v of [-30,-20,-10,10,20,30])s+=sk.T(x0-6,Y(v)+4,String(v),'end',10);s+=sk.L(x0,Y(V0),x0+gw,Y(V0),0.8,'#888','3 3')+sk.T(x0+gw+4,Y(V0)+4,String(V0),'start',11);s+=sk.T(8,15,'V<tspan font-size=\"8\" dy=\"3\">OUT</tspan><tspan dy=\"-3\"> / V</tspan>','start',11);"
       "const pts=[];for(let i=0;i<=240;i++){const t=Tn*i/240,ph=Math.sin(2*Math.PI*t/Tn);let v;if(kind==='ok')v=V0*Math.abs(ph);else if(kind==='sine')v=V0*ph;else if(kind==='half')v=V0*Math.max(ph,0);else v=V0/2*Math.abs(ph);pts.push([X(t),Y(v)])}"
       "return s+sk.P(pts,2.6,'#06c')+'</svg>'}")
CAPS = ("(kind)=>{const W=300,H=200;let s=sk.H(W,H);s+='<rect x=\"90\" y=\"62\" width=\"90\" height=\"76\" fill=\"#eee\" stroke=\"#000\" stroke-width=\"1.5\"/>'+sk.T(135,97,'four-diode')+sk.T(135,114,'bridge');"
        "const cap=(x,y,hz)=>hz?sk.L(x-4,y-13,x-4,y+13,2.4)+sk.L(x+4,y-13,x+4,y+13,2.4):sk.L(x-13,y-4,x+13,y-4,2.4)+sk.L(x-13,y+4,x+13,y+4,2.4);"
        "const gap=(a,b,c,d)=>sk.L(a,b,c,d,1.5);"
        "s+=sk.C(20,75,3,'#fff')+sk.C(20,125,3,'#fff')+sk.T(20,104,'V<tspan font-size=\"9\" dy=\"3\">IN</tspan>','middle',11);"
        "if(kind==='serin'){s+=gap(23,75,51,75)+cap(55,75,1)+gap(59,75,90,75)+sk.T(55,54,'C')}else s+=gap(23,75,90,75);s+=gap(23,125,90,125);"
        "if(kind==='input'){s+=gap(55,75,55,96)+cap(55,100,0)+gap(55,104,55,125)+sk.T(73,104,'C','middle')}"
        "const rx=255;if(kind==='serout'){s+=gap(180,75,206,75)+cap(210,75,1)+gap(214,75,rx,75)+sk.T(210,54,'C')}else s+=gap(180,75,rx,75);s+=gap(180,125,rx,125);"
        "s+=gap(rx,75,rx,82)+gap(rx,118,rx,125)+'<rect x=\"248\" y=\"82\" width=\"14\" height=\"36\" fill=\"#fff\" stroke=\"#000\" stroke-width=\"1.5\"/>'+sk.T(278,104,'R');"
        "if(kind==='ok'){s+=gap(218,75,218,96)+cap(218,100,0)+gap(218,104,218,125)+sk.T(199,104,'C')}"
        "return s+'</svg>'}")
G6 = G_(('V0', 'Math.round(v0p)'), ('w', 'Math.round(wp)'), ('Rk', 'Math.round(rkp)'), ('Cu', 'Math.round(cup)'),
  ('Tn', '2*Math.PI/w'), ('Ts', 'Tn.toPrecision(2)'), ('vr', 'V0/Math.SQRT2'), ('vrk', 'ex(vr,1)'), ('vrs', 'vr.toPrecision(2)'),
  ('tau', 'Rk*Cu*1e-3'), ('tauk', 'ex(tau,1)'), ('taus', 'tau.toPrecision(2)'), ('td', '(fp*Math.PI/w).toFixed(2)'),
  ('vm', 'V0*Math.exp(-Number(td)/tau)'), ('vmk', 'ex(vm,1)'), ('vmk2', 'ex(V0*Math.exp(-Number(td)/Number(taus)),1)'), ('vms', 'vm.toPrecision(2)'),
  ('g', 'Math.floor(gp)===0?1:-1'), ('dio', DIO), ('brg', BRG), ('vog', VOG), ('caps', CAPS), ('fig', 'brg(null)'),
  ('cd', 'Math.floor(cdp)'), ('cw', 'Math.floor(cwp)'), ('cc', 'Math.floor(ccp)'),
  *opts('d', 'cd', ['same', 'swap', 'mix'], 'brg'), *opts('w_', 'cw', ['sine', 'half', 'low'], 'vog'), *opts('c', 'cc', ['serout', 'input', 'serin'], 'caps'), draw=True)
P6 = {'v0p': [31, 38], 'wp': [12, 20], 'rkp': [45, 80], 'cup': [12, 20], 'fp': [0.75, 0.85], 'gp': [0, 1.99], 'cdp': [0, 3.99], 'cwp': [0, 3.99], 'ccp': [0, 3.99]}
SUBT = ['2π/${w}', '2pi/${w}', '2*π/${w}', '2xπ/${w}', '2*pi/${w}', '2xpi/${w}', '(2π)/${w}', '(2pi)/${w}', '(2xπ)/${w}', '(2*π)/${w}', '(2*pi)/${w}', '2π÷${w}', '2pi÷${w}', '6.28/${w}', '6.283/${w}', '2x3.14/${w}', '2x3.142/${w}', '2*3.14/${w}', '(2x3.14)/${w}', '${w}/2π', '${w}/(2π)', '${w}/(2xπ)', '${w}/2pi', '${w}/(2pi)', '${w}/(2*pi)', '${w}t=2π', '${w}t=2pi']
parts = []
parts.append(dict(pi=0, type='definition',   # MS 6(a)(i): B1 conversion of a.c. to d.c.
 K='Figure 6.1 shows part of a bridge rectifier circuit used to rectify an alternating input voltage <i>V</i><sub>IN</sub>. The circuit contains four diodes, only one of which is shown. The rectified output voltage <i>V</i><sub>OUT</sub> is across the load resistor R.<br>${fig}<br>' + lab('(a)(i)') + 'State what is meant by rectification.',
 B=AO(['ac to dc', 'a.c. to d.c', 'a.c to d.c', 'ac into dc', 'a.c. into d.c', 'alternating current to direct current', 'alternating current into direct current', 'alternating voltage to direct voltage', 'alternating voltage into direct voltage', 'alternating to direct', 'alternating into direct', 'ac current to dc', 'ac voltage to dc', 'ac voltage into dc', 'ac current into dc'], nots('dc to ac', 'd.c. to a.c', 'direct current to alternating', 'direct to alternating')),
 U='The conversion of a.c. to d.c.', V='Rectification converts an alternating current or voltage into a direct one.'))
parts.append(dict(pi=1, type='definition',   # MS 6(a)(ii): B1 full-wave
 K=lab('(a)(ii)') + 'State the name of the type of rectification produced by a bridge rectifier circuit.',
 B=AO(['full wave', 'full-wave', 'fullwave'], nots('half')), U='Full-wave rectification', V='Both halves of each input cycle drive current the same way through R.'))
parts.append(dict(pi=2, **choice('d', 'cd', 2),   # MS 6(a)(iii): B1 three diodes correct symbols ; B1 directions
 K=lab('(a)(iii)') + 'Which circuit shows the three missing diodes of Figure 6.1 connected correctly?',
 U='Both diodes on the middle wire point the same way relative to R (both away from, or both towards, the junction above R), and both diodes on the bottom wire do the opposite relative to the junction below R.',
 V='The two diodes joined to one end of R must both lead current away from it, and the two joined to the other end must both lead current into it, so the current in R is always in the same direction.'))
parts.append(dict(pi=3, type='calculation',  # MS 6(b)(i): C1 omega = value ; A1 T = 2pi/omega
 K=lab('(b)') + 'The input voltage varies with time <i>t</i> according to<br><div style="text-align:center"><i>V</i><sub>IN</sub> = ${V0} sin ${w}<i>t</i></div>where <i>V</i><sub>IN</sub> is in V and <i>t</i> is in s.<br><br>' + lab('(b)(i)') + 'Show that the period of the input voltage is ${Ts} s.',
 C1=kw('ω=${w}', 'w=${w}', 'omega=${w}', 'ω is ${w}', 'omega is ${w}', 'angular frequency is ${w}', 'angular frequency = ${w}', *SUBT),
 A=AO(['${Ts}'], SUBT),
 U='ω = ${w} rad s⁻¹, so T = 2π/ω = 2π/${w} = ${Ts} s', V='Compare with V = V₀ sin ωt to read ω, then T = 2π/ω. The substitution must be shown.'))
parts.append(dict(pi=4, type='numeric',      # MS 6(b)(ii): A1 Vrms = V0/root2
 K=lab('(b)(ii)') + 'Find the root-mean-square (r.m.s.) value of the input voltage, in V.',
 A=AO(['${vrk}']), U='V_rms = ${V0}/√2 = ${vrs} V', V='For a sinusoidal voltage V_rms = V₀/√2.'))
parts.append(dict(pi=5, **choice('w_', 'cw', 3),   # MS 6(b)(iii): B1 humps same sign, min zero ; B1 peak = V0 ; B1 two humps zero at 0, T/2, T
 K=lab('(b)(iii)') + 'Which graph shows the variation of <i>V</i><sub>OUT</sub> with <i>t</i> from <i>t</i> = 0 to <i>t</i> = ${Ts} s, with no capacitor in the circuit? Assume the diodes are ideal.',
 U='Two sinusoidal humps, both positive, each of peak ${V0} V, with V_OUT zero at the start, middle and end of the period.',
 V='Full-wave rectification inverts the negative half-cycle. The peak stays at the input peak (not the r.m.s. value).'))
parts.append(dict(pi=6, **choice('c', 'cc', 1),    # MS 6(c)(i): B1 correct symbol, parallel with resistor
 K=lab('(c)') + 'The resistance of R is ${Rk} kΩ. A capacitor C of capacitance ${Cu} μF is added to the circuit to smooth the output voltage.<br><br>' + lab('(c)(i)') + 'Which diagram shows the capacitor correctly connected? (The diodes are drawn as one block.)',
 U='The capacitor is connected in parallel with the load resistor R.', V='In parallel with R the capacitor charges near each peak and discharges through R between peaks.'))
parts.append(dict(pi=7, type='calculation',  # MS 6(c)(ii): C1 time constant = RC ; A1
 K=lab('(c)(ii)') + 'Find the time constant of the smoothing circuit, in s.',
 C1=kw('rxc', '=rc', '=cr', 'r*c', 'cxr', '${Rk}e3x${Cu}e-6', '${Rk}x10^3x${Cu}x10^-6', '${Rk}000x${Cu}x10^-6', '${Rk}000x${Cu}e-6', '${Rk}e3*${Cu}e-6', '${Rk}x10^3*${Cu}x10^-6', '${Cu}e-6x${Rk}e3', '${Cu}x10^-6x${Rk}x10^3', '(${Rk}e3)x(${Cu}e-6)', '(${Rk}x10^3)x(${Cu}x10^-6)', '${Rk}x${Cu}'),
 A=AO(['${tauk}']), tolerance='1',
 U='time constant = RC = ${Rk}e3 × ${Cu}e-6 = ${taus} s', V='τ = RC with R in ohms and C in farads.'))
parts.append(dict(pi=8, type='calculation',  # MS 6(c)(iii): C1 Vmin = V0 exp(-t/tau) substitution ; A1
 K=lab('(c)(iii)') + 'In each cycle the capacitor discharges for ${td} s. Find the minimum value of the smoothed output voltage, in V.',
 C1=AO(['exp(-', 'exp -', 'exp-', 'e^-', 'e^(-', 'e^{-', 'ln('], ['${td}', '-${td}'], ['${V0}']),
 A=AO(['${vmk}', '${vmk2}']), tolerance='1',
 U='V_min = ${V0} exp(−${td}/${taus}) = ${vms} V', V='The capacitor discharges exponentially from the peak voltage: V = V₀ e^(−t/RC). Follow through from (c)(ii).'))
ALL += question(LV, '9702_w25_p44_q6', PAPER, 'calculation', 'Alternating currents,Capacitance', P6, G6, 'A bridge rectifier with smoothing', parts)

# =====================================================================================================
# Q7  Lenz law and a helicopter rotor   MS 7(a) M1 A1 | (b)(i) C1 C1 A1 | (ii) C1 A1 | (iii) B1 B1 = 9
# =====================================================================================================
HEL = ("(()=>{const W=420,H=300,cx=210,cy=160;let s=sk.H(W,H);s+='<ellipse cx=\"235\" cy=\"160\" rx=\"62\" ry=\"27\" fill=\"#eee\" stroke=\"#000\"/>'+sk.L(173,160,52,160,6,'#999')+sk.L(60,140,60,180,5,'#999');"
       "for(const a of [155,65,-25,-115]){const t=a*Math.PI/180;s+=sk.L(cx,cy,cx+118*Math.cos(t),cy-118*Math.sin(t),9,'#000')+sk.L(cx,cy,cx+116*Math.cos(t),cy-116*Math.sin(t),6,'#fff')}"
       "const t=155*Math.PI/180;s+=sk.C(cx,cy,5,'#000')+sk.T(cx+2,cy+24,'O')+sk.T(cx+134*Math.cos(t),cy-134*Math.sin(t),'X');"
       "const p=[];for(let a=118;a>=70;a-=4){const u=a*Math.PI/180;p.push([cx+135*Math.cos(u),cy-135*Math.sin(u)])}s+=sk.P(p.slice(0,-1),1.8)+sk.A(p[p.length-2][0],p[p.length-2][1],p[p.length-1][0],p[p.length-1][1],1.8)+sk.T(215,14,'direction of rotation','middle',12);"
       "s+=sk.T(330,262,'length of each rotor = '+L+' m','middle',12)+sk.T(8,H-8,'Figure 7.1 (view from above)','start',11);return s+'</svg>'})()")
G7 = G_(('Bm', '(+bp.toPrecision(2)).toFixed(3)'), ('L', 'Math.round(lp)'), ('L2', 'String(L*L)'), ('f', '(+fqp.toPrecision(2)).toFixed(1)'),
  ('phi', 'Number(Bm)*1e-3*Math.PI*L*L'), ('phik', 'ex(phi,1)'), ('phimk', 'ex(phi*1000,1)'), ('phis', 'phi.toPrecision(2)'), ('phi3', 'phi.toPrecision(3)'),
  ('em', 'phi*Number(f)'), ('emk', 'ex(em,1)'), ('emk2', 'ex(Number(phi.toPrecision(2))*Number(f),1)'), ('ems', 'em.toPrecision(2)'), ('fig', HEL), draw=True)
P7 = {'bp': [0.040, 0.060], 'lp': [5, 12], 'fqp': [4.0, 9.0]}
UNIT = ['wb', 'weber', 'tm^2', 't m^2', 'tm2']
parts = []
parts.append(dict(pi=0, type='definition',   # MS 7(a): M1 direction of induced emf ; A1 such as to oppose the change that caused it
 K=lab('(a)') + 'State Lenz’s law of electromagnetic induction.',
 M=AO(['direction'], ['induced emf', 'induced e.m.f', 'induced electromotive force', 'emf induced', 'e.m.f. induced', 'electromotive force induced']),
 A=AO(['oppose', 'opposing', 'opposes'], ['change', 'producing it', 'produces it', 'produced it', 'causing it', 'causes it', 'caused it'], nots('not oppose', 'magnitude of induced', 'does not')),
 U='The direction of the induced e.m.f. is such as to produce effects that oppose the change that caused it.',
 V='Lenz’s law is about direction: the induced e.m.f. acts to oppose the change producing it.'))
parts.append(dict(pi=1, type='calculation',  # MS 7(b)(i): C1 flux = BA ; C1 substitution ; A1 value (with unit Wb)
 K=lab('(b)') + 'A helicopter hovers at rest. It has four rotors, each of length ${L} m, as shown in Figure 7.1. The vertical component of the Earth’s magnetic field at the helicopter has flux density ${Bm} mT and acts downwards. Each rotor turns in a horizontal plane, in the direction shown, with a frequency of ${f} Hz.<br>${fig}<br>' + lab('(b)(i)') + 'Find the magnetic flux Φ cut by rotor OX in one complete revolution. Give a unit with your answer.',
 C2=AO(['${Bm}e-3', '${Bm}x10^-3'], ['π', 'pi', '3.14'], ['${L}^2', '${L})^2', '${L}x${L}', '${L}*${L}', '${L}.0^2', 'x${L2}']),
 C1=kw('φ=ba', '=ba', 'bxa', 'b*a', 'bπr^2', 'bπl^2', 'bxπr^2', 'bxπxr^2', 'bxπxl^2', 'bpir^2', 'fluxdensityxarea', 'flux density x area', 'flux density times area', 'b x area', 'bxarea'),
 A=AO(['${phik}', '${phimk}'], ['${phik}', 'mwb'], UNIT, nots('wbs^', 'wb s^', 'wbs-', 'wb s-', 'wb/s', 'wbm^', 'wb m^', 'wbm-', 'wb m-', 'wb/m')), tolerance='1',
 U='Φ = BA = ${Bm}e-3 × π × ${L}² = ${phis} Wb',
 V='In one revolution the rotor sweeps a circle of radius equal to its length, so the area is πL².'))
parts.append(dict(pi=2, type='calculation',  # MS 7(b)(ii): C1 emf = flux cut / time ; A1 = flux / (1/f)
 K=lab('(b)(ii)') + 'Find the magnitude of the e.m.f. induced between the ends of rotor OX, in V.',
 C1=kw('flux/time', 'flux cut/time', 'flux cut / time', 'flux cut per unit time', 'flux/ time', 'φ/t', 'δφ/δt', 'δφ/t', 'dφ/dt', 'rate of change of flux', 'rate of cutting flux', 'rate of flux cut', '=φf', '=fφ', 'fxφ', 'φxf', 'bπr^2f', 'bπl^2f', '=baf', '=bfa', '/(1/${f})', '/(1/f)', '${phis}x${f}', '${phi3}x${f}', '${phis}*${f}', '${phi3}*${f}', '${f}x${phis}', '${f}x${phi3}'),
 A=AO(['${emk}', '${emk2}']), tolerance='1',
 U='e.m.f. = flux cut / time = Φf = ${phis} × ${f} = ${ems} V', V='One revolution takes 1/f, so the e.m.f. is Φ ÷ (1/f). Follow through from (b)(i).'))
parts.append(dict(pi=3, type='explain',      # MS 7(b)(iii): B1 force gives anticlockwise moment ; B1 current from O to X so X at higher potential
 K=lab('(b)(iii)') + 'Use Lenz’s law to explain whether end O or end X of the rotor is at the higher potential.',
 B=AO(['force', 'moment', 'torque'], ['anticlockwise', 'anti-clockwise', 'anti clockwise', 'counterclockwise', 'counter-clockwise', 'counter clockwise', 'opposite to rotation', 'opposite to direction of rotation', 'opposite direction to rotation', 'opposite direction to motion', 'opposite to motion', 'oppose rotation', 'opposes rotation', 'oppose motion', 'opposes motion', 'opposing rotation', 'opposing motion', 'against rotation', 'against motion', 'oppose the rotation', 'opposes the rotation'], nots('force is clockwise', 'moment is clockwise', 'torque is clockwise', 'does not oppose')),
 B2=AO(['o to x', 'o towards x', 'o->x', 'o → x'], ['x is at higher potential', 'x is higher', 'x at higher potential', 'x has higher potential', 'x is at higher', 'x higher potential', 'higher potential at x', 'higher potential is x', 'x has a higher', 'x is at a higher', 'x will be at higher potential', 'x will be higher'], nots('x to o', 'x towards o', 'o is higher', 'o is the higher', 'o at higher', 'o is at higher', 'o is at a higher', 'o has higher', 'o has a higher', 'higher potential at o')),
 U='The force due to the induced current must give an anticlockwise moment, to oppose the rotation. By the left-hand rule the current is from O to X, so X is at the higher potential.',
 V='The rotor turns clockwise seen from above, so the motor-effect force must oppose this. With B downwards this needs current from O to X inside the rotor, which acts as the source, so X is at the higher potential.'))
ALL += question(LV, '9702_w25_p44_q7', PAPER, 'calculation', 'Electromagnetic induction', P7, G7, 'Lenz’s law and a rotating helicopter blade', parts)

# =====================================================================================================
# Q8  PET tracer   MS 8(a) B1 B1 | (b)(i) A1 A1 | (ii) B1 | (c)(i) B1 | (ii) C1 A1 | (iii) C1 C1 C1 A1 | (d)(i) B1 | (ii) B1 B1 = 15
# =====================================================================================================
G8 = G_(('ni', 'Math.floor(nip)'), ('nm', "['carbon','nitrogen','oxygen','fluorine'][ni]"), ('Nm', "['Carbon','Nitrogen','Oxygen','Fluorine'][ni]"), ('sy', "['C','N','O','F'][ni]"),
  ('A', '[11,13,15,18][ni]'), ('Z', '[6,7,8,9][ni]'), ('Zm', 'Z-1'), ('hl', "['20.4','9.97','2.04','110'][ni]"),
  ('st', "(a,b)=>'<span style=\"display:inline-flex;flex-direction:column;vertical-align:middle;text-align:right;font-size:0.75em;line-height:1.05;margin-right:1px\"><span>'+a+'</span><span>'+b+'</span></span>'"),
  ('iso', 'st(A,Z)+sy'), ('eqn', "st(A,Z)+sy+' → '+st('P','Q')+'X + '+st('R','S')+'β<sup>+</sup> + Z'"),
  ('Tsec', 'String(+(Number(hl)*60).toPrecision(4))'), ('Tsec3', 'ex(Number(hl)*60,2)'), ('lam', 'Math.LN2/(Number(hl)*60)'), ('lamk', 'ex(lam,2)'), ('lams', 'sci(lam,2)'),
  ('ms', '(+mp.toPrecision(3)).toFixed(2)'), ('rate', 'lam*Number(ms)*1e-6/(A*1.66e-27)'), ('ratek', 'ex(rate,2)'), ('rates', 'sci(rate,2)'))
P8 = {'nip': [0, 3.99], 'mp': [1.50, 4.50]}
LN = ['a=λn', '=λn', 'λn', 'λxn', 'λ*n', 'nxλ', 'a=lambdan', 'lambdan', 'lambda x n', 'lambda*n']
CON = ['1.66e-27', '1.661e-27', '6.02e23', '6.022e23']
NUC = ['${A}x', '${A}*', 'x${A}', '*${A}', '/${A}', '/(${A}', '${A}u', '1.66e-27x${A}', 'x10^-27x${A}']
MASS = ['${ms}e-6', '${ms}e-3']
LNUM = ['${lamk}', 'ln2/', 'ln(2)/', 'ln 2/', '0.693/']
parts = []
parts.append(dict(pi=0, type='definition',   # MS 8(a): B1 substance introduced into body ; B1 absorbed by tissues being studied
 K='${Nm}-${A} (${iso}) is radioactive and has a half-life of ${hl} minutes. It decays by emitting positrons, so it can be used as a tracer in positron emission tomography (PET scanning).<br><br>' + lab('(a)') + 'State what is meant by a tracer.',
 B=AO(['substance', 'compound', 'chemical', 'isotope', 'material', 'nuclide'], ['introduced', 'injected', 'put into', 'placed into', 'placed in', 'enters', 'swallowed', 'inserted', 'ingested', 'taken into', 'administered', 'inhaled'], ['body', 'patient']),
 B2=AO(['absorbed', 'absorb', 'taken up', 'uptake', 'takes up'], ['tissue', 'organ'], ['studied', 'being investigated', 'under investigation', 'examined', 'under study', 'of interest', 'imaged', 'scanned', 'observed', 'targeted', 'being tested'], nots('not absorbed')),
 U='A radioactive substance that is introduced into the body and is absorbed by the tissues being studied.',
 V='Both ideas are needed: introduced into the body, and absorbed by the particular tissue under study.'))
parts.append(dict(pi=1, type='numeric',      # MS 8(b)(i): A1 P and R=0 ; A1 Q and S=1
 K=lab('(b)') + 'The equation for the decay of ${nm}-${A} is<br><div style="text-align:center">${eqn}</div>where X is the nucleus formed and Z is another particle.<br><br>' + lab('(b)(i)') + 'State the values of the integers P, Q, R and S. Write each as, for example, P = … .',
 B=AO(['p=${A}', 'p:${A}', 'p is ${A}', 'p ${A}'], ['r=0', 'r:0', 'r is 0', 'r 0']),
 B2=AO(['q=${Zm}', 'q:${Zm}', 'q is ${Zm}', 'q ${Zm}'], ['s=1', 's=+1', 's:1', 's:+1', 's is 1', 's is +1'], nots('s=-1', 's=10', 's=11')),
 U='P = ${A}, R = 0, Q = ${Zm}, S = 1',
 V='A positron has nucleon number 0 and charge +1. Nucleon number and charge are conserved, so P = ${A} and Q = ${Zm}.'))
parts.append(dict(pi=2, type='definition',   # MS 8(b)(ii): B1 (electron) neutrino
 K=lab('(b)(ii)') + 'State the name of particle Z.',
 B=AO(['neutrino'], nots('antineutrino', 'anti-neutrino', 'anti neutrino')), U='(Electron) neutrino', V='β⁺ decay emits a neutrino.'))
parts.append(dict(pi=3, type='definition',   # MS 8(c)(i): B1 number of nuclear disintegrations per unit time
 K=lab('(c)(i)') + 'Define the activity of a sample.',
 B=AO(['disintegrations per unit time', 'disintegration per unit time', 'decays per unit time', 'nuclear decays per unit time', 'nuclei decaying per unit time', 'nuclei that decay per unit time', 'nuclei which decay per unit time', 'nuclei disintegrating per unit time', 'disintegrations of nuclei per unit time', 'decays of nuclei per unit time', 'rate of decay of nuclei', 'rate of disintegration of nuclei', 'rate of nuclear decay', 'rate of nuclear disintegration', 'disintegrations in unit time'], nots('decay constant', 'probability')),
 U='The number of nuclear disintegrations per unit time.', V='Activity is a rate: nuclear disintegrations per unit time.'))
parts.append(dict(pi=4, type='calculation',  # MS 8(c)(ii): C1 lambda = ln2/(half-life x 60) ; A1 with unit s^-1
 K=lab('(c)(ii)') + 'Find the decay constant of ${nm}-${A} in SI units. Give the unit with your answer.',
 C1=AO(['ln2', 'ln 2', 'ln(2)', '0.693'], ['x60', '*60', '60x', '${Tsec}', '${Tsec3}']),
 A=AO(['${lamk}'], ['s^-1', 's-1', '/s', 'per second'], nots('mins^-1', 'min^-1', 'min-1', '/min')), tolerance='0.3',
 U='λ = ln 2 / t½ = ln 2 / (${hl} × 60) = ${lams} s⁻¹', V='λ = ln 2 / half-life with the half-life in seconds.'))
parts.append(dict(pi=5, type='calculation',  # MS 8(c)(iii): C1 N = m/(A u) ; C1 A = lambda N ; C1 rate substitution ; A1
 K=lab('(c)(iii)') + 'Find the rate at which positrons are produced in a sample of ${nm}-${A} of mass ${ms} × 10<sup>−6</sup> kg. Give your answer in s<sup>−1</sup>.',
 C3=AO(LNUM, CON, NUC, MASS),
 C2=AO(LN + LNUM, CON, NUC, MASS),
 C1=AO(LN + CON, LN + NUC, LN + MASS),
 A=AO(['${ratek}']), tolerance='0.7',
 U='N = ${ms}e-6 / (${A} × 1.66e-27); rate = A = λN = ${lamk} × ${ms}e-6 / (${A} × 1.66e-27) = ${rates} s⁻¹',
 V='Number of nuclei = mass ÷ mass of one nucleus; each decay gives one positron, so rate = λN. Follow through from (c)(ii).'))
parts.append(dict(pi=6, type='definition',   # MS 8(d)(i): B1 gamma photons
 K=lab('(d)') + 'The particles that leave the body and are detected outside it during PET scanning are not positrons.<br><br>' + lab('(d)(i)') + 'State the name of the particles that are detected.',
 B=AO(['gamma', 'γ'], nots('beta', 'neutrino', 'alpha')), U='Gamma (γ) photons', V='The detectors pick up γ photons.'))
parts.append(dict(pi=7, type='explain',      # MS 8(d)(ii): B1 positron collides with electron ; B1 annihilation: masses become photon energy
 K=lab('(d)(ii)') + 'Explain how these particles are formed inside the body.',
 B=AO(['positron', 'β+'], ['electron'], ['collide', 'collides', 'collision', 'meets', 'meet', 'interact', 'annihilat']),
 B2=AO(['mass'], ['photon', 'gamma', 'γ'], ['becom', 'convert', 'chang', 'transform', 'turn'], nots('not converted', 'energy is converted into mass', 'energy into mass')),
 U='A positron collides with an electron in the body. They annihilate, and their masses become the energy of γ photons.',
 V='Annihilation of the positron–electron pair converts their mass into photon energy.'))
ALL += question(LV, '9702_w25_p44_q8', PAPER, 'calculation', 'Nuclear physics,Medical physics', P8, G8, 'A positron-emitting tracer in PET scanning', parts)

# =====================================================================================================
# Q9  Photoelectric effect   MS 9(a) M1 A1 | (b)(i) A1 | (ii) A1 | (c) B1 B1 B1 B1 = 8
# =====================================================================================================
EKG = ("(kind)=>{const W=360,H=270,x0=62,cy=135,fx=88,py=52,X=f=>x0+f*fx,Y=e=>cy-e*py;let s=sk.H(W,H);"
       "for(const e of [-2,-1,1,2])s+=sk.L(X(0),Y(e),X(3),Y(e),0.7,'#bbb','4 3');for(const f of [1,2,3])s+=sk.L(X(f),Y(2),X(f),Y(-2),0.7,'#bbb','4 3');"
       "s+=sk.L(x0,Y(2.2),x0,Y(-2.2),1.4)+sk.L(x0,cy,X(3.1),cy,1.4);for(const p of [[2,'2Φ'],[1,'Φ'],[0,'0'],[-1,'−Φ'],[-2,'−2Φ']])s+=sk.T(x0-7,Y(p[0])+4,p[1],'end');"
       "const half=(kind==='grad'||kind==='neg'&&false);const yf=(kind==='ok'||kind==='neg')?kk:(kind==='grad'||kind==='low'?0.5:kk);"
       "const marks=[1,yf].concat((kind==='ok'||kind==='neg')&&kk===1.5?[2]:(kk===1.5&&yf===0.5?[1.5,2]:[]));if(!marks.includes(2))marks.push(2);"
       "for(const f of marks){if(f!==3)s+=sk.T(X(f)+(f===yf&&kind==='neg'?10:0),cy+15,f===1?'F':f+'F','middle',11)}s+=sk.T(X(3),cy+15,'3F','middle',11);if(yf===1.5)s+=sk.L(X(1.5),cy-4,X(1.5),cy+4,1);if(yf===0.5)s+=sk.L(X(0.5),cy-4,X(0.5),cy+4,1);"
       "s+=sk.T(x0+8,14,'E<tspan font-size=\"9\" dy=\"3\">K</tspan>','start')+sk.T(X(3.15),cy-6,'f');const line=(f0,m,col,n,lift)=>{const f1=Math.min(3,f0+2.2/m);s+=sk.P([[X(f0),Y(0)],[X(f1),Y(m*(f1-f0))]],2.6,col);if(kind==='neg')s+=sk.P([[X(0),Y(-m*f0)],[X(f0),Y(0)]],2.6,col);s+=sk.T(X(f1)+9,Y(m*(f1-f0))+lift,n)};"
       "line(1,1,'#c00','X',4);if(kind==='grad'){line(0.5,0.5,'#06c','Y',4)}else if(kind==='low'){line(0.5,1,'#06c','Y',4)}else line(kk,1,'#06c','Y',4);return s+'</svg>'}")
KW1 = ("(()=>{const m=kk===2?['2f','2xf','2*f','fx2','2timesf','twicef','twof','2timesthresholdfrequencyofx']:['1.5f','1.5xf','1.5*f','fx1.5','3f/2','(3/2)f','3/2f','3/2xf','(3f)/2','1.5timesf'];"
       "const pre=['','=','f=','fy=','f0=','fo=','thresholdfrequency=','thresholdfrequencyis','thresholdfrequencyofy=','thresholdfrequencyofyis','thresholdfrequencyofmetaly=','thresholdfrequencyofmetalyis','itis'];"
       "const a=[];for(const p of pre)for(const x of m)a.push('exact:'+p+x);return a.join('|')})()")
KW2 = ("(()=>{const m=['φ/f','(φ)/(f)','(φ/f)','φ/(f)','(φ)/f','φ÷f','φf^-1','phi/f','ø/f','ɸ/f',kk+'φ/'+kk+'f','('+kk+'φ)/('+kk+'f)',kk+'φ/('+kk+'f)'];"
       "const pre=['','=','h=','planckconstant=','planckconstantis','planckconstanth=','itis'];const a=[];for(const p of pre)for(const x of m)a.push('exact:'+p+x);return a.join('|')})()")
G9 = G_(('kk', '[2,1.5][Math.floor(kp)]'), ('ek', EKG), ('c9', 'Math.floor(c9p)'), ('kwf', KW1), ('kwh', KW2),
        *opts('k', 'c9', ['grad', 'neg', 'low'], 'ek'), draw=True)
P9 = {'kp': [0, 1.99], 'c9p': [0, 3.99]}
parts = []
parts.append(dict(pi=0, type='definition',   # MS 9(a): M1 emission of electrons ; A1 when electromagnetic radiation incident
 K=lab('(a)') + 'State what is meant by the photoelectric effect.',
 M=AO(['emission of electrons', 'emission of electron', 'emission of an electron', 'electrons are emitted', 'electron is emitted', 'electrons emitted', 'electrons being emitted', 'emits electrons', 'emit electrons', 'electrons are released', 'release of electrons', 'releases electrons', 'electrons released', 'electrons are ejected', 'ejection of electrons', 'ejects electrons'], nots('not emitted', 'no electrons')),
 A=AO(['electromagnetic radiation', 'electromagnetic wave', 'em radiation', 'e.m. radiation', 'em wave', 'e-m radiation', 'electro-magnetic radiation'], ['incident', 'strikes', 'strike', 'hits', 'falls', 'fall on', 'shines', 'shone', 'illuminat', 'on surface', 'on a surface', 'on metal', 'on a metal', 'absorbed']),
 U='The emission of electrons from a metal surface when electromagnetic radiation is incident on it.',
 V='Both parts: electrons are emitted, and the cause is incident electromagnetic radiation.'))
parts.append(dict(pi=1, type='numeric',      # MS 9(b)(i): A1 threshold frequency = kF
 K=lab('(b)') + 'Two clean metal plates are used to investigate the photoelectric effect. One plate is metal X, with work function energy Φ and threshold frequency <i>F</i>. The other is metal Y, with work function energy ${kk}Φ.<br><br>State expressions, in terms of either or both of Φ and <i>F</i>, for<br>' + lab('(b)(i)') + 'the threshold frequency of metal Y (give the expression only),',
 A='${kwf}', U='${kk}F',
 V='Work function = h × threshold frequency, so threshold frequency is proportional to work function.'))
parts.append(dict(pi=2, type='numeric',      # MS 9(b)(ii): A1 h = phi / F
 K=lab('(b)(ii)') + 'the Planck constant (give the expression only).',
 A='${kwh}', U='Φ/F', V='For metal X, Φ = hF.'))
parts.append(dict(pi=3, **choice('k', 'c9', 4),   # MS 9(c): B1 two lines positive gradient, E_K positive only ; B1 X from (F,0), Y from (kF,0) ; B1 equal gradients ; B1 extrapolate to -phi and -k phi
 K=lab('(c)') + 'The maximum kinetic energy <i>E</i><sub>K</sub> of the photoelectrons is measured for each plate for different frequencies <i>f</i> of the incident radiation. Which graph correctly shows the variation of <i>E</i><sub>K</sub> with <i>f</i> for the two plates?',
 U='Two parallel straight lines of positive gradient, drawn only where E_K is positive: X starts at (F, 0) and Y at (${kk}F, 0). Extended back, they would meet the E_K axis at −Φ and −${kk}Φ.',
 V='E_K = hf − work function: both lines have gradient h, cut the f axis at their threshold frequencies, and E_K cannot be negative.'))
ALL += question(LV, '9702_w25_p44_q9', PAPER, 'definition', 'Quantum physics', P9, G9, 'The photoelectric effect', parts)

# =====================================================================================================
# Q10  Redshift and the Big Bang   MS 10(a) B1 B1 | (b) B1 B1 | (c) B1 + B2 = 7
# =====================================================================================================
PAST = ['past', 'long ago', 'long time ago', 'beginning', 'start', 'once', 'originally', 'initially', 'early', 'earlier', 'billions of years ago']
parts = []
parts.append(dict(pi=0, type='definition',   # MS 10(a): B1 recession of galaxy ; B1 increase in observed wavelength / decrease in observed frequency
 K=lab('(a)') + 'State what is meant by redshift.',
 B=AO(['moving away', 'moves away', 'move away', 'recession', 'receding', 'recede'], nots('moving towards')),
 B2=AO(['increase in wavelength', 'increase in observed wavelength', 'wavelength increases', 'wavelength is increased', 'increased wavelength', 'increasing wavelength', 'longer wavelength', 'wavelength is longer', 'wavelength becomes longer', 'wavelength appears longer', 'greater wavelength', 'wavelength is greater', 'wavelength increase', 'decrease in frequency', 'decrease in observed frequency', 'frequency decreases', 'frequency is decreased', 'decreased frequency', 'decreasing frequency', 'lower frequency', 'frequency is lower', 'smaller frequency', 'frequency is smaller', 'decreased observed frequency', 'increased observed wavelength', 'lower observed frequency', 'longer observed wavelength'], nots('wavelength decreases', 'frequency increases', 'shorter wavelength', 'higher frequency')),
 U='The recession of a galaxy from the observer causes the light it emits to have an increased observed wavelength (decreased frequency).',
 V='Both ideas: the source is receding, and the observed wavelength is longer.'))
parts.append(dict(pi=1, type='explain',      # MS 10(b): B1 galaxies show redshift so moving apart ; B1 moving apart means universe expanding
 K=lab('(b)') + 'Explain how observations of redshift lead to the idea that the universe is expanding.',
 B=AO(['redshift', 'red shift', 'red-shift', 'red shifted'], ['moving apart', 'move apart', 'moving away', 'move away', 'moves away', 'receding', 'recede'], nots('moving towards', 'blue shift')),
 B2=AO(['moving apart', 'move apart', 'moving away', 'move away', 'moves away', 'receding', 'recede', 'recession'], ['expanding', 'expansion', 'expands'], nots('not expanding', 'contract')),
 U='Light from distant galaxies shows redshift, so the galaxies are moving apart. Galaxies moving apart means that the universe must be expanding.',
 V='Redshift implies recession; recession of galaxies in general implies expansion.'))
parts.append(dict(pi=2, type='explain',      # MS 10(c): B1 speed of recession proportional to distance / more distant receding faster
 K=lab('(c)(i)') + 'State what Hubble’s law says about the motion of distant galaxies.',
 B=AO(['proportional to distance', 'proportional to their distance', 'proportional to its distance', 'proportional to separation', 'proportional to their separation', 'distance is proportional to speed', 'distance is proportional to velocity', 'distance is proportional to recession', 'further', 'farther', 'more distant'], ['speed', 'velocity', 'faster', 'quickly'], ['proportional', 'faster', 'greater speed', 'higher speed', 'greater velocity', 'higher velocity', 'more quickly'], nots('inversely', 'slower', 'not proportional', 'distance squared')),
 U='The speed of recession of a galaxy is proportional to its distance (more distant galaxies are receding faster).',
 V='v = H₀d.'))
parts.append(dict(pi=3, type='explain',      # MS 10(c): any two of three B points (B2)
 K=lab('(c)(ii)') + 'Explain how this leads to the Big Bang theory of the origin of the universe. Make two points.',
 B=AO(['distant', 'further', 'farther'], ['back in time', 'further in past', 'further into past', 'in the past', 'earlier time', 'longer ago']),
 B2=AO(['close together', 'closer together', 'single point', 'one point', 'compressed', 'concentrated', 'very small region', 'very small volume', 'very small space'], PAST, nots('not close')),
 B3=AO(['moving apart very fast', 'moving apart fast', 'moving apart very quickly', 'moving apart quickly', 'moving apart rapidly', 'moving apart very rapidly', 'moving apart at high speed', 'moving apart at very high speed', 'moving apart at a high speed', 'moving apart at a very high speed', 'flying apart', 'moved apart very fast', 'moving away from each other very fast', 'moving away from each other very quickly', 'expanding very fast', 'expanding very quickly', 'expanding rapidly', 'expanding very rapidly'], PAST + ['big bang']),
 maxMarks='2',
 U='(Any two) More distant galaxies represent further back in time. A long time ago all the matter in the universe must have been very close together. A long time ago it must have been moving apart very fast.',
 V='Any two of: more distant galaxies are seen further back in time; long ago all matter was very close together; long ago it was moving apart very fast.'))
ALL += question(LV, '9702_w25_p44_q10', PAPER, 'explain', 'Cosmology', None, None, 'Redshift, Hubble’s law and the Big Bang', parts)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out_w25p44.json'
    for r in ALL:
        for k, v in r.items():
            assert not (isinstance(v, str) and v and v[0] in '+-=@'), (r['id'], r['partIndex'], k, v[:30])
        for k in KW.values():
            if r.get(k, '').startswith('['): json.loads(r[k].replace('${', '$ '))
    write_json(ALL, out, start=104)
    if len(sys.argv) > 2:
        with open(sys.argv[2], 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh); w.writerow(HDR); w.writerows(to_values(ALL))
    print(len(ALL), 'rows ->', out)
