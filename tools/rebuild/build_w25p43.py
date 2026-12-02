##v1  A2 9702/43 Oct/Nov 2025 (w25) -- unattended run, built from the real QP + MS (not the model answer).
#   python3 build_w25p43.py out.json      (rows for the questions that fit; held questions are listed in HELD)
#   Every keyword comes from a mark-scheme line (MS ref in the comment above each part).
#   G values that draw figures are CALLED (IIFE) so ${fig} never prints function source (bug seen in p42 q3/q10).
import json, sys, itertools
sys.path.insert(0, '.')
from rowlib import *

LV = 'A2'; PAPER = '9702_w25_p43'
def lab(s): return '<b>' + s + '</b> '
def kwv(*alts): return '|'.join(dict.fromkeys(alts))
def prod(subjs, preds): return [s + ' ' + p for s in subjs for p in preds]

SF = "(x,n)=>String(+x.toPrecision(n))"
EX = "(x,d)=>x.toExponential(d).replace('e+','e')"
US = "(n)=>String(n).replace(/-/g,'⁻').replace(/[0-9]/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d])"
SCI = "(x,d)=>{const p=x.toExponential(d).split('e');return p[0]+' × 10'+us(+p[1])}"
PF = "(x,n)=>{const s=x.toPrecision(n);return /e/.test(s)?String(+s):s}"
BASE = {'pf': PF, 'sf': SF, 'ex': EX, 'us': US, 'sci': SCI}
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
    return "(()=>{const a=[];let j=0;for(let q=0;q<4;q++)a.push(q===%s?%s('ok'):%s(%s[j++]));return a})()" % (ci, mk, mk, ks)

ALL = []
HELD = [
 ('9702_w25_p43_q1', 'Q1 Circular motion and the shadow of a ball (SHM): v = R omega, a = v omega, x = R sin theta, show x = R sin omega t, amplitude, period, max acceleration, mark the shadow position on Fig 1.1 (15 marks)',
  'Parts (b)(i), (b)(ii), (c)(i), (c)(ii), (c)(iii) (6 of 15 marks) are answers that are algebraic expressions (R omega, omega squared R, R sin theta, omega t) or a symbol substitution. The engine matches numbers and keywords, not algebra, so correct forms (for example omega^2 R, R w^2, v^2/R) would be refused or wrong forms credited. Same reason p42 q4 was held. Part (e) also needs a drawn position on Fig 1.1.',
  'Decide whether symbolic-expression answers may be marked by keyword (accepting omega R, R omega, R*omega and so on), or leave Q1 out.'),
 ('9702_w25_p43_q9', 'Q9 Wien displacement law; three conclusions about star X from Fig 9.1 (F against d^-2) and Fig 9.2 (emission-rate curves of star X and the Sun) (7 marks)',
  'Part (b) is three conclusions read from two figures: the temperature of star X from the peak wavelength, the luminosity from the gradient of Fig 9.1, and the radius from the Stefan-Boltzmann law. It needs two black-body curves drawn from parameters plus a gradient reading and a chain of derived values, and it is an any-three-of-four mark with qualitative and quantitative options. I could not make every mark reachable and checkable with confidence, so the whole question is held.',
  'Decide whether to allow a hand-built black-body figure for this question (new SVG design), or leave Q9 out.'),
]

# =====================================================================================================
# Q2  First law of thermodynamics   MS 2(a) B1 B1 | (b)(i) B1 B1 B1 | (b)(ii) B1 B1 B1 = 8   (all written; no numbers to randomise)
# =====================================================================================================
KE_S = ['kinetic energy', 'kinetic energy of the molecules', 'kinetic energy of the water molecules', 'kinetic energy of the particles', 'k.e.', 'ke']
KE_P = ['stays the same', 'remains the same', 'stays constant', 'remains constant', 'is constant', 'is the same', 'does not change', 'doesnt change', 'unchanged', 'does not increase', 'doesnt increase', 'is not increased', 'is not changing', 'does not rise']
KE_OK = prod(KE_S, KE_P) + ['no change in kinetic energy', 'no change in the kinetic energy', 'no increase in kinetic energy', 'no increase in the kinetic energy', 'no change in the average kinetic energy', 'no change in average kinetic energy']
PE_OK = ['potential energy increases', 'potential energy of the molecules increases', 'potential energy of molecules increases', 'potential energy of the water molecules increases', 'potential energy rises', 'potential energy increase', 'increase in potential energy', 'increase in the potential energy', 'increases the potential energy', 'increase the potential energy', 'increases potential energy', 'increase potential energy', 'potential energy is increased', 'potential energy gained', 'gain potential energy', 'gains potential energy', 'potential energy goes up', 'potential energy of the molecules increase', 'potential energy of the molecules rises', 'molecular potential energy increases', 'intermolecular potential energy increases', 'rise in potential energy', 'rise in the potential energy', 'increases the molecular potential energy']
SEP_OK = ['separation increases', 'separation of the molecules increases', 'separation of molecules increases', 'separation between the molecules increases', 'separation between molecules increases', 'molecular separation increases', 'intermolecular separation increases', 'increase in separation', 'increase in the separation', 'increase in molecular separation', 'increase in the molecular separation', 'increases the separation', 'increases the molecular separation', 'increase the separation', 'molecules move further apart', 'molecules get further apart', 'molecules are further apart', 'molecules move apart', 'molecules are pulled apart', 'molecules are moved further apart', 'molecules become further apart', 'distance between the molecules increases', 'distance between molecules increases', 'distance between the molecules gets larger', 'spacing between the molecules increases', 'spacing between molecules increases', 'molecules move farther apart', 'molecules get farther apart', 'increases the distance between the molecules', 'increases the distance between molecules', 'molecules separate further', 'separation gets larger', 'separation gets bigger', 'separation becomes larger', 'separation is larger', 'greater separation', 'larger separation']
parts = []
parts.append(dict(pi=0, type='explain',       # MS 2(a): B1 work done on / by system ; B1 thermal energy supplied to / removed from system
 K=lab('(a)') + 'State two ways in which the first law of thermodynamics describes that the internal energy of a system may be changed.',
 B=andor(['work done', 'work is done', 'doing work', 'does work', 'do work', 'work being done', 'work on the', 'work by the', 'by work', 'through work', 'work input', 'work output']),
 B2=andor(['thermal energy', 'heat', 'heating', 'thermal transfer', 'energy transferred thermally', 'thermal energy transfer', 'thermal transfer of energy']),
 U='1. Work is done on (or by) the system.  2. Thermal energy is supplied to (or removed from) the system.',
 V='The first law is ΔU = Q + W (in the form used in this course, ΔU = Q + W with W the work done on the system): the internal energy changes through thermal energy transferred to or from the system, and through work done on or by the system.'))
parts.append(dict(pi=1, type='explain',       # MS 2(b)(i): B1 no thermal energy transferred (lack of time) ; B1 work done on the gas to compress it ; B1 internal energy increases so temperature increases
 K=lab('(b)(i)') + 'Use the first law of thermodynamics to explain why a bicycle pump gets hot when it is used to pump up a tyre quickly.',
 B=andor(['no thermal energy', 'no heat', 'no thermal transfer', 'no transfer of thermal energy', 'no transfer of heat', 'no energy transferred as heat', 'no energy is transferred as heat', 'no time for heat', 'no time for thermal', 'no time for energy to', 'not enough time for heat', 'not enough time for thermal', 'insufficient time for heat', 'insufficient time for thermal', 'heat does not have time', 'heat doesnt have time', 'thermal energy does not have time', 'thermal energy doesnt have time', 'adiabatic', 'q = 0', 'q=0', 'no heat is lost', 'no heat is transferred', 'no thermal energy is transferred', 'no thermal energy is lost', 'no heat escapes', 'no thermal energy escapes', 'negligible heat', 'negligible thermal energy transfer', 'negligible transfer of thermal energy', 'negligible transfer of heat', 'no heat flow', 'no heat transfer', 'no heat exchange', 'no thermal energy flow', 'no thermal energy exchange', 'heat cannot escape', 'thermal energy cannot escape', 'no heat is exchanged']),
 B2=andor(['work done on the gas', 'work is done on the gas', 'work done on the air', 'work is done on the air', 'work done on the system', 'work is done on the system', 'work being done on the gas', 'work being done on the air', 'work being done on the system', 'doing work on the gas', 'doing work on the air', 'do work on the gas', 'do work on the air', 'does work on the gas', 'does work on the air', 'work done to compress', 'work is done to compress', 'work done in compressing', 'work is done in compressing', 'work done compressing', 'work done when compressing', 'work is done when compressing', 'work done on compressing', 'work is done compressing', 'work is done in compress', 'work done by the pump on the', 'positive work done on', 'work is done on it', 'work done on it', 'work is being done on', 'work done on the molecules', 'work is done on the molecules', 'work done on the trapped', 'work is done on the trapped'], ['not:work done by the gas', 'not:work is done by the gas', 'not:work done by the air', 'not:work is done by the air', 'not:gas does work', 'not:air does work', 'not:work done by the system', 'not:work is done by the system', 'not:system does work']),
 B3=andor(['internal energy increases', 'internal energy of the gas increases', 'internal energy of the air increases', 'internal energy of the system increases', 'internal energy rises', 'internal energy of the gas rises', 'internal energy of the air rises', 'internal energy goes up', 'increase in internal energy', 'increase in the internal energy', 'increases the internal energy', 'increase the internal energy', 'internal energy is increased', 'rise in internal energy', 'rise in the internal energy', 'gains internal energy', 'gain in internal energy', 'internal energy of the gas increase', 'internal energy of the air increase', 'internal energy of the system increase', 'internal energy increase'], ['not:internal energy does not increase', 'not:internal energy doesnt increase', 'not:internal energy decreases', 'not:no increase in internal energy', 'not:temperature decreases', 'not:temperature does not increase', 'not:temperature does not rise', 'not:temperature goes down', 'not:temperature falls']),
 U='The pump is used quickly, so there is no time for thermal energy to be transferred to or from the gas (Q = 0). Work is done on the air to compress it (its volume decreases). By the first law, the internal energy of the air increases, so its temperature increases and the pump gets hot.',
 V='ΔU = Q + W: with Q ≈ 0 (not enough time for heat to leave) and positive work W done on the gas, ΔU is positive. The internal energy (mostly random kinetic energy of the molecules) rises, so the temperature rises.'))
parts.append(dict(pi=2, type='explain',       # MS 2(b)(ii): B1 separation increases ; B1 potential energy increases ; B1 kinetic energy unchanged so temperature unchanged
 K=lab('(b)(ii)') + 'With reference to molecular energies, explain why the temperature of water remains at 100 °C when it vaporises in a kettle, even though it is being heated.',
 B=andor(SEP_OK, ['not:separation decreases', 'not:separation does not increase', 'not:separation stays', 'not:separation remains', 'not:separation is the same', 'not:closer together']),
 B2=andor(PE_OK, ['not:potential energy decreases', 'not:potential energy does not increase', 'not:potential energy stays', 'not:potential energy remains', 'not:potential energy is constant', 'not:potential energy is the same', 'not:no increase in potential energy', 'not:potential energy is unchanged']),
 B3=andor(KE_OK, ['not:kinetic energy increases', 'not:kinetic energy of the molecules increases', 'not:kinetic energy rises', 'not:kinetic energy decreases', 'not:increase in kinetic energy', 'not:kinetic energy goes up', 'not:increases the kinetic energy', 'not:increase the kinetic energy', 'not:kinetic energy increase']),
 U='During vaporisation the molecular separation increases. The energy supplied increases the potential energy of the molecules. The kinetic energy of the molecules stays the same, so the temperature stays the same.',
 V='Temperature is a measure of the average random kinetic energy of the molecules. During a change of state the thermal energy supplied does work against the intermolecular forces (the separation increases, so the potential energy rises) while the average kinetic energy, and so the temperature, is unchanged.'))
ALL += question(LV, '9702_w25_p43_q2', PAPER, 'explain', 'Thermal physics', {}, {}, 'First law of thermodynamics and molecular energies', parts)

# ---- generic sketch-graph drawer (used by Q3(c) and Q5(b)(iv)); each G that uses it carries its own copy ----
SKG = r"""(o)=>{const W=330,H=270,L=58,R=14,T=14,B=46,pw=W-L-R,ph=H-T-B;
const sx=u=>L+pw*u,sy=v=>T+ph/2-(ph/2)*v;
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" font-family="Arial,sans-serif" font-size="12"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
for(let i=0;i<=10;i++){s+='<line x1="'+sx(i/10)+'" y1="'+T+'" x2="'+sx(i/10)+'" y2="'+(T+ph)+'" stroke="#e6e6e6"/>';}
for(let i=-5;i<=5;i++){s+='<line x1="'+L+'" y1="'+sy(i/5)+'" x2="'+(L+pw)+'" y2="'+sy(i/5)+'" stroke="#e6e6e6"/>';}
o.yt.forEach(a=>{s+='<line x1="'+L+'" y1="'+sy(a[0])+'" x2="'+(L+pw)+'" y2="'+sy(a[0])+'" stroke="#bbb"/><text x="'+(L-6)+'" y="'+(sy(a[0])+4)+'" text-anchor="end">'+a[1]+'</text>';});
o.xt.forEach(a=>{s+='<line x1="'+sx(a[0])+'" y1="'+T+'" x2="'+sx(a[0])+'" y2="'+(T+ph)+'" stroke="#bbb"/><text x="'+sx(a[0])+'" y="'+(T+ph+16)+'" text-anchor="middle">'+a[1]+'</text>';});
s+='<rect x="'+L+'" y="'+T+'" width="'+pw+'" height="'+ph+'" fill="none" stroke="#000" stroke-width="1.2"/><line x1="'+L+'" y1="'+sy(0)+'" x2="'+(L+pw)+'" y2="'+sy(0)+'" stroke="#000" stroke-width="1.4"/>';
s+='<text x="'+(L+pw/2)+'" y="'+(H-6)+'" text-anchor="middle">'+o.xl+'</text><text transform="translate(13,'+(T+ph/2)+') rotate(-90)" text-anchor="middle">'+o.yl+'</text>';
const pts=[];for(let i=0;i<=120;i++){const u=i/120;pts.push(sx(u).toFixed(1)+','+sy(Math.max(-1.05,Math.min(1.05,o.f(u)))).toFixed(1));}
return s+'<polyline fill="none" stroke="#000" stroke-width="2.4" points="'+pts.join(' ')+'"/></svg>';}"""

# =====================================================================================================
# Q3  Gravitational fields    MS 3(a) B1 | (b)(i) C1 A1 | (ii) B1 | (iii) B1 B1 | (c) B1 B1 B1 = 9
# =====================================================================================================
ARW = r"""(kind0)=>{const kind=kind0==='ok'?'tow':kind0;const W=330,H=140;const f=mi?-1:1,cx=mi?255:75,px=mi?95:255;
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" font-family="Arial,sans-serif" font-size="13"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
s+='<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>';
s+='<circle cx="'+cx+'" cy="62" r="17" fill="#cfd8e3" stroke="#000" stroke-width="1.5"/><text x="'+cx+'" y="67" text-anchor="middle">M</text>';
s+='<circle cx="'+px+'" cy="62" r="4" fill="#000"/><text x="'+px+'" y="46" text-anchor="middle">P</text>';
s+='<line x1="'+(cx+f*20)+'" y1="106" x2="'+(px-f*5)+'" y2="106" stroke="#000" stroke-width="1"/><text x="'+((cx+px)/2)+'" y="124" text-anchor="middle"><tspan font-style="italic">x</tspan></text>';
const dx={tow:-f*46,away:f*46,up:0,down:0}[kind],dy={tow:0,away:0,up:-40,down:40}[kind];
s+='<line x1="'+px+'" y1="62" x2="'+(px+dx)+'" y2="'+(62+dy)+'" stroke="#000" stroke-width="2.4" marker-end="url(#ar)"/>';
return s+'</svg>';}"""
G3 = G_('pf', 'sf', 'ex', 'us', 'sci', skg=SKG,
  rho='Math.round(rop*10)/10', rhos='rho.toFixed(1)', k='Math.floor(kp)', n='k*k', nw="['','','four','nine','sixteen'][k]", mi='Math.floor(mip)',
  arw=ARW, ci='Math.floor(cip)', ks="['away','up','down']", opts=optsjs('arw', 'ks', 'ci'), a0='opts[0]', a1='opts[1]', a2='opts[2]', a3='opts[3]',
  raw='(x)=>-1/(x*x)+1/((rho-x)*(rho-x))', fok='(u)=>raw(1+u*(rho-2))/Math.abs(raw(1))',
  fk="{ok:fok,neg:(u)=>-fok(u),inv:(u)=>-Math.cos(Math.PI*u),one:(u)=>-1/Math.pow(1+u*(rho-2),2),lin:(u)=>2*u-1}",
  mkg="(kind)=>skg({f:fk[kind],xt:[[0,'R'],[0.5,'L/2'],[1,'L − R']],yt:[[1,'g₀'],[0.5,'½g₀'],[0,'0'],[-0.5,'−½g₀'],[-1,'−g₀']],xl:'x',yl:'g'})",
  cj='Math.floor(cjp)', kg="['neg','inv','one']", optg=optsjs('mkg', 'kg', 'cj'), g0='optg[0]', g1='optg[1]', g2='optg[2]', g3='optg[3]')
P3 = {'rop': [4.0, 8.0], 'kp': [2, 4.99], 'mip': [0, 1.99], 'cip': [0, 3.99], 'cjp': [0, 3.99]}
FWORD = ['larger', 'longer']
parts = []
parts.append(dict(pi=0, type='definition',    # MS 3(a): B1 force per unit mass
 K=lab('(a)') + 'Define gravitational field at a point.',
 B=andor(['force per unit mass', 'force per unit of mass', 'force per kg', 'force per kilogram', 'force on a unit mass', 'force acting per unit mass', 'force exerted per unit mass', 'force acting on unit mass', 'force exerted on unit mass', 'force on unit mass', 'force on 1 kg', 'force on a mass of 1 kg', 'force per 1 kg', 'force experienced per unit mass', 'force experienced by unit mass', 'force experienced by a unit mass', 'force that a unit mass experiences', 'force per mass', 'force divided by mass', 'force/mass', 'force per unit mass placed'], ['not:per unit charge', 'not:unit charge', 'not:positive charge', 'not:per charge']),
 U='The gravitational field at a point is the force per unit mass acting on a small test mass placed at that point.',
 V='Gravitational field strength g = F/m: the force acting on a small mass placed at the point, divided by that mass (units N kg⁻¹).'))
FM = ['gmm/x^2', 'gmm/x2', 'gmm/(x^2)', 'gmm/(x2)', 'gmm/x**2', 'g*m*m/x^2', 'gxmxm/x^2', 'gmm/xx', 'gmm/x*x', 'g m m / x ^ 2', 'gmm/x²', 'gmm/(x²)']
GM = ['gm/x^2', 'gm/x2', 'gm/(x^2)', 'gm/(x2)', 'gm/x**2', 'g*m/x^2', 'gxm/x^2', 'gm/xx', 'gm/x²', 'gm/(x²)', 'g*m/(x*x)', 'gm/(x*x)']
GCON = ['gravitational constant', 'universal gravitational constant', 'newtons gravitational constant', 'g is the gravitational', 'g = gravitational', 'g=gravitational', 'constant of gravitation', 'gravitational constant g', 'g is the universal gravitational', 'g is the newtonian gravitational']
parts.append(dict(pi=1, type='explain',       # MS 3(b)(i): C1 F = GMm/x^2 ; A1 g = F/m = GM/x^2 and G = gravitational constant
 K=lab('(b)(i)') + 'An isolated point mass has mass M. Point P is at distance <i>x</i> from the point mass.<br><br>By considering the force exerted by the point mass on a test mass of mass <i>m</i> placed at P, derive an equation for the gravitational field strength <i>g</i> at P, in terms of M and <i>x</i>. Identify any other symbols you use.',
 C1=kwv(*FM),
 A=andor(['g=gm/x^2', 'g = gm/x^2', 'gm/x^2', 'gm/x2', 'gm/(x^2)', 'gm/(x2)', 'gm/x**2', 'g*m/x^2', 'gxm/x^2', 'gm/xx', 'gm/x²', 'gm/(x²)', 'g*m/(x*x)', 'gm/(x*x)', 'gmm/mx^2', 'gmm/(mx^2)', 'gmm/(m x^2)'], GCON),
 U='Force on the test mass F = GMm / x², where G is the gravitational constant. g = F / m = (GMm / x²) / m = GM / x².',
 V='Newton’s law of gravitation gives F = GMm/x² for the force on the test mass m (G is the gravitational constant). The field strength is the force per unit mass, g = F/m, so m cancels and g = GM/x².'))
parts.append(dict(pi=2, type='imageChoice',   # MS 3(b)(ii): B1 arrow at P pointing directly towards the point mass
 K=lab('(b)(ii)') + 'The diagram shows the point mass M and the point P. Which diagram shows an arrow at P that indicates the direction of the gravitational field at P?',
 U='The arrow drawn at P points directly towards the point mass M.',
 V='The gravitational field at a point is directed towards the mass that produces it, along the line joining P to the mass.',
 **choice('a', 'ci', 1)))
parts.append(dict(pi=3, type='explain',       # MS 3(b)(iii): B1 fields in opposite directions ; B1 field at Q is n times field at P  (Q at x/k on the other side)
 K=lab('(b)(iii)') + 'Point Q is at distance <i>x</i>/${k} from the point mass, on the opposite side of the mass from P.<br><br>Compare the gravitational field at Q with that at P.',
 B=andor(['opposite direction', 'opposite directions', 'directions are opposite', 'direction is opposite', 'opposite way', 'opposite to', 'opposite in direction', 'in opposite directions', 'reverse direction', 'reversed direction', 'directed oppositely', 'antiparallel', 'anti-parallel', 'pointing in the opposite', 'points in the opposite', 'opposite sign', 'opposing direction', 'opposite directions to each other'], ['not:same direction', 'not:not opposite', 'not:not in opposite', 'not:in the same direction', 'not:are the same direction']),
 B2=andor(['${n} times', '${nw} times', '${n}x', 'x${n}', '${n} x', '${n}-fold', '${n} fold', '${nw} fold', '${nw}-fold', 'factor of ${n}', 'factor ${n}', 'multiplied by ${n}', 'times ${n}', '${n} times as', 'quadruple', '${n}g', 'g${n}', '${n} multiplied', 'g*${n}', 'gq=${n}', 'gq = ${n}'], ['not:smaller', 'not:less', 'not:weaker', 'not:lower', 'not:1/${n}', 'not:one ${nw}th', 'not:quarter', 'not:fraction']),
 U='The fields are in opposite directions. The field strength at Q is ${n} times the field strength at P.',
 V='g = GM/x², so g is inversely proportional to the square of the distance. Q is ${k} times closer to the mass, so its field is ${k}² = ${n} times larger. P and Q are on opposite sides of the mass, so the two fields point in opposite directions (each towards the mass).'))
parts.append(dict(pi=4, type='imageChoice',   # MS 3(c): B1 starts (R,-g0), ends (L-R,+g0) ; B1 through (L/2,0) ; B1 shallower to L/2 then steeper
 K=lab('(c)') + 'Two identical isolated uniform spheres X and Y each have radius R. The centres of the spheres are separated by distance L = ${rhos}R. Point P lies on the line joining the centres of X and Y, and is at a variable displacement <i>x</i> from the centre of sphere X. Fields directed towards Y are positive.<br><br>The gravitational field strength at the surface of each sphere is g₀.<br><br>Which graph shows the variation with <i>x</i> of the gravitational field <i>g</i> at point P between <i>x</i> = R and <i>x</i> = L − R?',
 U='The curve starts at (R, −g₀), passes through (L/2, 0) and ends at (L − R, +g₀); it becomes shallower from R to L/2 and then steeper from L/2 to L − R.',
 V='Near sphere X its field dominates and points towards X (negative), with magnitude g₀ at its surface. Halfway the two fields cancel (g = 0). Near Y the field points towards Y (positive). The field changes fastest near each sphere (inverse-square) and slowest in the middle.',
 **choice('g', 'cj', 3)))
ALL += question(LV, '9702_w25_p43_q3', PAPER, 'explain', 'Gravitational fields', P3, G3, 'Gravitational field of point masses and spheres', parts)

# =====================================================================================================
# Q4  Absolute zero, ideal gas from a pV-kT graph    MS 4(a)(i) A1 | (ii) A1 | (b)(i) B1 | (ii) C1 A1 | (iii) A1 | (c) C1 C1 C1 A1 = 10
# =====================================================================================================
from jshelpers import GSVG
G4 = G_('pf', 'sf', 'ex', 'us', 'sci', gsvg=GSVG,
  a='2+0.5*Math.floor(ap)', kx='Math.floor(xp)', cc='Math.round(cp/10)*10', N='a*1e22', Ne='ex(N,1)', Ns='sci(N,1)',
  Y='10*a*kx', Y2='80*a', kT='kx*1e-21', kTs='kx.toFixed(1)',
  fig="gsvg({x0:0,x1:8,y0:0,y1:300,mx:0.2,my:10,Mx:2,My:100,xl:'kT / 10⁻²¹ J',yl:'pV / J',pts:[[0,0],[8,80*a]],cap:'Figure 4.1',W:520,H:400})",
  n='N/6.02e23', n2='pf(n,2)', n3='pf(n,3)', ns='sf(n,2)',
  mkg='3*kT/(cc*cc)', mke='ex(mkg,2)', mu='mkg/1.66e-27', mu2='pf(mu,2)', mu3='pf(mu,3)', mus='sf(mu,2)', kTe='ex(kT,1)')
P4 = {'ap': [0, 3.99], 'xp': [4, 8.99], 'cp': [450, 550]}
EXK = ['exact:0k', 'exact:0kelvin', 'exact:0kelvins', 'exact:zerok', 'exact:zerokelvin', 'exact:zerokelvins', 'exact:t=0k', 'exact:temperature=0k', 'exact:absolutezero=0k', 'exact:absolutezerois0k', 'exact:absolutezeroiszerok', 'exact:absolutezeroiszerokelvin', 'exact:itis0k', 'exact:temperatureis0k', 'exact:t=0kelvin', 'exact:temperature=0kelvin', '0 kelvin', 'zero kelvin', '0 kelvins', 'zero kelvins', 'is 0 kelvin', '= 0 kelvin']
parts = []
parts.append(dict(pi=0, type='numeric',       # MS 4(a)(i): A1 -273.15 degC
 K=lab('(a)(i)') + 'State the value of absolute zero on the Celsius temperature scale.',
 A=andor(['-273.15']),
 U='−273.15 °C', V='Absolute zero is the lowest possible temperature, 0 K, which corresponds to −273.15 °C.'))
parts.append(dict(pi=1, type='numeric',       # MS 4(a)(ii): A1 0 K
 K=lab('(a)(ii)') + 'State the value of absolute zero on the thermodynamic temperature scale. Give a unit with your answer.',
 A=andor(EXK),
 U='0 K', V='The thermodynamic (kelvin) scale starts at absolute zero, 0 K. The unit is the kelvin (K).'))
parts.append(dict(pi=2, type='explain',       # MS 4(b)(i): B1 gas is ideal
 K=lab('(b)(i)') + 'A sample contains a fixed amount of gas. The gas has pressure <i>p</i>, volume <i>V</i> and thermodynamic temperature <i>T</i>.<br><br>Figure 4.1 shows the variation of <i>pV</i> with <i>kT</i> for the sample, where <i>k</i> is the Boltzmann constant.${fig}State what is indicated about the nature of the gas from the variation shown in Figure 4.1.',
 B=andor(['ideal'], ['not:not ideal', 'not:non-ideal', 'not:non ideal', 'not:isnt ideal', 'not:is not ideal', 'not:not an ideal', 'not:real gas', 'not:not a ideal', 'not:nonideal']),
 U='The gas is an ideal gas.', V='pV is directly proportional to kT (a straight line through the origin): pV = NkT, the equation of state of an ideal gas.'))
parts.append(dict(pi=3, type='calculation',   # MS 4(b)(ii): C1 pV = NkT ; A1 N = 3.4e22 (read from graph)
 K=lab('(b)(ii)') + 'Determine the number <i>N</i> of molecules of the gas in the sample.',
 C1=kwv('pV=NkT', 'pv=nkt', 'pV = NkT', 'N=pV/kT', 'n=pv/kt', 'N = pV/kT', 'pV/kT', 'pv/kt', 'n=pv/(kt)', 'N = pV/(kT)', 'N=pV/(kT)', 'gradient=N', 'gradient = N', 'gradient is N', 'gradient=n', 'gradient of the graph'),
 A='${Ne}', tolerance='3',
 U='pV = NkT, so N = gradient of the graph = pV / kT. At kT = 8.0 × 10⁻²¹ J, pV = ${Y2} J, so N = ${Ns}',
 V='pV = NkT, so the gradient of pV against kT is N. Read a point on the line (for example kT = 8.0 × 10⁻²¹ J, pV = ${Y2} J) and divide pV by kT.'))
parts.append(dict(pi=4, type='calculation',   # MS 4(b)(iii): A1 n = N / NA  (ECF)
 K=lab('(b)(iii)') + 'Use your answer in (b)(ii) to determine the amount <i>n</i> of gas in the sample.',
 A='${n2}|${n3}', tolerance='4',
 U='n = N / N_A = ${Ns} / (6.02 × 10²³) = ${ns} mol', V='The amount of gas is the number of molecules divided by the Avogadro constant, n = N/N_A. Follow through from your own (b)(ii).'))
parts.append(dict(pi=5, type='calculation',   # MS 4(c): C1 1/2 m<c^2> = 3/2 kT ; C1 substitution (m in kg) ; C1 conversion to u ; A1
 K=lab('(c)') + 'The root-mean-square (r.m.s.) speed of the molecules of the gas is ${cc} m s<sup>−1</sup> when <i>pV</i> is equal to ${Y} J.<br><br>Determine the mass, in u, of one molecule of the gas, where u is the unified atomic mass unit.',
 C3=andor(['${mke}'], ['1.66e-27']),
 C2=kwv('${mke}', '1.5×${kTe}', '1.5x${kTe}', '1.5*${kTe}', '3/2×${kTe}', '3/2x${kTe}', '3/2*${kTe}', '1.5×${kT}', '1.5x${kT}'),
 C1=kwv('½m<c2>=3/2kT', '1/2m<c2>=3/2kT', '½m<c^2>=3/2kT', '1/2m<c^2>=3/2kT', '1/2mc^2=3/2kT', '1/2mc2=3/2kT', '½mc²=3/2kT', '½mc2=3/2kT', '1/2mc^2=1.5kT', '1/2mc2=1.5kT', '½mc²=1.5kT', '½mc2=1.5kT', '1/2m<c2>=1.5kT', '1/2m<c^2>=1.5kT', '½m<c²>=1.5kT', 'mc^2=3kT', 'mc2=3kT', 'm<c^2>=3kT', 'm<c2>=3kT', '<c^2>=3kT/m', '<c2>=3kT/m', 'c^2=3kT/m', 'c2=3kT/m', 'm=3kT/c^2', 'm=3kT/c2', 'm=3kT/<c^2>', 'm=3kT/<c2>', 'pV=1/3Nm<c^2>', 'pV=1/3Nm<c2>', 'pV=⅓Nm<c^2>', 'pV=1/3Nmc^2', 'pV=1/3Nmc2', 'm=3pV/Nc^2', 'm=3pV/(Nc^2)', 'm=3pV/N<c^2>', 'm=3pV/(N<c^2>)', 'm=3pV/Nc2', 'm=3pV/(Nc2)', '3pV/(Nc2)', '3pV/(Nc^2)'),
 A='${mu2}|${mu3}', tolerance='3',
 U='½m⟨c²⟩ = (3/2)kT with kT = pV/N = ${Y} / ${Ns} = ${kTe} J: m = 3kT / c² = 3 × ${kTe} / ${cc}² = ${mke} kg; m = ${mke} / (1.66 × 10⁻²⁷) = ${mus} u',
 V='From the kinetic theory ½m⟨c²⟩ = (3/2)kT (or pV = ⅓Nm⟨c²⟩). Here kT = pV/N = ${kTe} J, so m = 3kT/⟨c²⟩ in kg; divide by 1.66 × 10⁻²⁷ kg to convert to u.'))
ALL += question(LV, '9702_w25_p43_q4', PAPER, 'calculation', 'Thermal physics', P4, G4, 'Absolute zero and an ideal gas from a pV–kT graph', parts)

# =====================================================================================================
# Q5  Electric potential of a hydrogen atom   MS 5(a) B1 B1 | (b)(i) C1 A1 | (ii) C1 A1 | (iii) B1 | (iv) B1 B1 B1 = 10
# =====================================================================================================
XCR = r"""(kind)=>{const W=340,H=130,px=70,ex=250,fr={ok:0.5,p:0.18,e:0.82,out:1.25}[kind],cx=px+fr*(ex-px);
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" font-family="Arial,sans-serif" font-size="13"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
s+='<line x1="30" y1="62" x2="320" y2="62" stroke="#888" stroke-width="1.2"/>';
s+='<circle cx="'+px+'" cy="62" r="11" fill="#f3c4c4" stroke="#000"/><text x="'+px+'" y="67" text-anchor="middle">+</text><text x="'+px+'" y="95" text-anchor="middle">proton</text>';
s+='<circle cx="'+ex+'" cy="62" r="11" fill="#c4d6f3" stroke="#000"/><text x="'+ex+'" y="67" text-anchor="middle">−</text><text x="'+ex+'" y="95" text-anchor="middle">electron</text>';
s+='<line x1="'+(cx-7)+'" y1="55" x2="'+(cx+7)+'" y2="69" stroke="#000" stroke-width="2.6"/><line x1="'+(cx-7)+'" y1="69" x2="'+(cx+7)+'" y2="55" stroke="#000" stroke-width="2.6"/>';
return s+'</svg>';}"""
G5 = G_('pf', 'sf', 'ex', 'us', 'sci', skg=SKG, xcr=XCR,
  dd='10*Math.round(dp/10)', K0='1.60e-19/(4*Math.PI*8.85e-12)*1e12', x1="(()=>{let a=5*Math.round(x1p/5);for(let t=0;t<5;t++){const v1=K0*(1/a-1/(dd-a)),v2=K0*(1/(a+20)-1/(dd-a-20));const n=[dd,a,a+20,dd-a,dd-a-20,v1];if(n.some(m=>Math.abs(v2/m-1)<0.05))a+=5;else break;}return a;})()", x2='x1+20', xr='dd-x1', xr2='dd-x2',
  V1='K0*(1/x1-1/xr)', V1s='pf(V1,2)', V2='K0*(1/x2-1/xr2)', V2s='pf(V2,2)', V23='pf(V2,3)', V1x='V1.toFixed(0)',
  yl='Math.ceil(V1*1.15/20)*20', mn="(v)=>String(v).replace('-','−')",
  raw='(x)=>1/x-1/(dd-x)', fok='(u)=>raw(x1+u*(dd-2*x1))/raw(x1)*V1/yl',
  fk="{ok:fok,neg:(u)=>-fok(u),inv:(u)=>Math.cos(Math.PI*u)*V1/yl,lin:(u)=>(1-2*u)*V1/yl}",
  mkg="(kind)=>skg({f:fk[kind],xt:[[0,x1],[0.5,dd/2],[1,xr]],yt:[[1,mn(yl)],[0.5,mn(yl/2)],[0,'0'],[-0.5,mn(-yl/2)],[-1,mn(-yl)]],xl:'x / pm',yl:'V / V'})",
  cj='Math.floor(cjp)', kg="['lin','inv','neg']", optg=optsjs('mkg', 'kg', 'cj'), g0='optg[0]', g1='optg[1]', g2='optg[2]', g3='optg[3]',
  ci='Math.floor(cip)', kc="['p','e','out']", optc=optsjs('xcr', 'kc', 'ci'), c0='optc[0]', c1='optc[1]', c2='optc[2]', c3='optc[3]')
P5 = {'dp': [100, 140], 'x1p': [10, 20], 'cip': [0, 3.99], 'cjp': [0, 3.99]}
E0K = ['8.85e-12', '8.99e9']; QEK = ['1.60e-19']
DIST = ['${x1}e-12', '${xr}e-12', '${x1}pm', '${xr}pm', '${x1} pm', '${xr} pm', '1/${x1}', '1/${xr}', '${x1}^-1', '${xr}^-1', '${x1}x10^-12', '${xr}x10^-12']
DIST2 = ['${x2}e-12', '${xr2}e-12', '${x2}pm', '${xr2}pm', '${x2} pm', '${xr2} pm', '1/${x2}', '1/${xr2}', '${x2}^-1', '${xr2}^-1']
parts = []
parts.append(dict(pi=0, type='definition',    # MS 5(a): B1 work done per unit charge ; B1 moving positive charge from infinity
 K=lab('(a)') + 'Define electric potential at a point.',
 B=andor(['work done', 'work is done', 'work required', 'work needed', 'the work', 'work'], ['per unit', 'unit charge', 'per coulomb', 'per 1 c', 'per charge', 'divided by charge', 'divided by the charge', 'per unit positive'], ['not:force per', 'not:per unit mass']),
 B2=andor(['from infinity', 'from infinite', 'infinity to', 'from an infinite', 'from very far', 'brought from infinity', 'moving from infinity', 'bringing from infinity', 'from a point at infinity', 'infinite distance away', 'from infinitely far'], ['positive'], ['not:negative charge from']),
 U='The electric potential at a point is the work done per unit (positive) charge in moving a small positive test charge from infinity to that point.',
 V='V = W/q: the work done in bringing a unit positive charge from infinity to the point.'))
parts.append(dict(pi=1, type='calculation',   # MS 5(b)(i): C1 substitution of V = Q/4 pi eps0 r for proton (or electron) ; A1 show V = 130 V
 K=lab('(b)(i)') + 'A hydrogen atom may be considered to consist of a proton and an electron separated by a distance of ${dd} pm. The two particles may be considered as point charges. Point P lies on the line joining the electron and the proton and is at a variable distance <i>x</i> from the proton, between them.<br><br>Show that the electric potential <i>V</i> at point P when <i>x</i> = ${x1} pm is equal to ${V1s} V.',
 C1=andor(E0K, QEK, DIST, ['/', '÷', '×', '*', '(']),
 A=andor(['${V1s}'], E0K, QEK, DIST),
 U='V = [1.60 × 10⁻¹⁹ / (4π × 8.85 × 10⁻¹²)] × [1/(${x1} × 10⁻¹²) − 1/(${xr} × 10⁻¹²)] = ${V1s} V',
 V='Add the potential due to the proton, +e/(4πε₀x), and the potential due to the electron, −e/(4πε₀(d − x)), where d is the separation ${dd} pm. Convert pm to m (× 10⁻¹²).'))
parts.append(dict(pi=2, type='calculation',   # MS 5(b)(ii): C1 substitution ; A1 V = 32 V (2 s.f.)
 K=lab('(b)(ii)') + 'Calculate, to two significant figures, <i>V</i> when <i>x</i> = ${x2} pm.',
 C1=kwv('v=q/4πε0r', 'v=q/(4πε0r)', 'v = q/4πε0r', 'q/4πε0r', 'q/(4πε0r)', 'q/(4πε0×r)', 'v=kq/r', 'kq/r', 'v=q/4pie0r', 'v=q/(4pie0r)', 'v=e/4πε0r', 'v=e/(4πε0r)', 'e/4πε0r', 'e/(4πε0r)', 'v=1/4πε0×q/r', 'v=1/(4πε0)×q/r', 'v=(1/4πε0)(q/r)', 'v=(1/4πε0)×(q/r)', 'q/4πe0r', 'q/(4πe0r)', 'v=q/4πe0r', 'v=q/(4πe0r)', 'e/4πe0r', 'v=ke/r', 'ke/r'),
 A='${V2s}|${V23}', tolerance='1',
 U='V = [1.60 × 10⁻¹⁹ / (4π × 8.85 × 10⁻¹²)] × [1/(${x2} × 10⁻¹²) − 1/(${xr2} × 10⁻¹²)] = ${V2s} V',
 V='Same method as (b)(i), now with x = ${x2} pm for the proton and ${xr2} pm for the electron. Both terms are in m⁻¹ after the conversion from pm.'))
parts.append(dict(pi=3, type='imageChoice',   # MS 5(b)(iii): B1 cross midway between the electron and the proton
 K=lab('(b)(iii)') + 'Which diagram shows a cross (×) at one position, other than infinity, where the electric potential is zero?',
 U='The cross is midway between the electron and the proton.',
 V='The two charges are equal in size and opposite in sign, so the potentials due to them cancel (V = 0) where the distances to the two charges are equal: midway between them.',
 **choice('c', 'ci', 1)))
parts.append(dict(pi=4, type='imageChoice',   # MS 5(b)(iv): B1 line from (x1,+V1) to (d-x1,-V1) ; B1 shallower to midpoint, zero at the midpoint, then steeper ; B1 through the symmetric points
 K=lab('(b)(iv)') + 'Which graph shows the variation of <i>V</i> with <i>x</i> between <i>x</i> = ${x1} pm and <i>x</i> = ${xr} pm?',
 U='The curve starts at (${x1} pm, +${V1x} V), gets shallower until x = ${dd/2} pm where V = 0, and then gets steeper, ending at (${xr} pm, −${V1x} V).',
 V='V falls from the positive value near the proton to the same size of negative value near the electron. The graph is steepest next to each charge and shallowest midway, where V crosses zero. It is point symmetric about the midpoint.',
 **choice('g', 'cj', 3)))
ALL += question(LV, '9702_w25_p43_q5', PAPER, 'calculation', 'Electric fields', P5, G5, 'Electric potential in a hydrogen atom', parts)

# =====================================================================================================
# Q6  Capacitors    MS 6(a) 4 x B (table) | (b)(i) C1 A1 | (ii) C1 A1 | (iii) C1 C1 A1 = 11
# =====================================================================================================
G6 = G_('pf', 'sf', 'ex', 'us', 'sci',
  C='10*Math.round(Cp/10)', E='Math.round(Ep)', C2='10*Math.round(C2p/10)', Ct='C+C2',
  V='Math.sqrt(2*E*1e-3/(C*1e-6))', Vs='pf(V,2)', V3='pf(V,3)', Vr='+Vs',
  Q='C*1e-6*V', Qb='C*1e-6*Vr', Qe2='ex(Q,1)', Qe3='ex(Q,2)', Qb2='ex(Qb,1)', Qb3='ex(Qb,2)', Qs2='sci(Q,1)',
  Qv='[Q,Qb,+Q.toPrecision(2),+Qb.toPrecision(2),+Q.toPrecision(3)]',
  EAl='Qv.map(q=>q*q/(2*Ct*1e-6)*1e3).reduce((a,e)=>a.concat([pf(e,2),pf(e,3)]),[]).filter((x,i,a)=>a.indexOf(x)===i)', EA='EAl.join("|")',
  Et='Q*Q/(2*Ct*1e-6)*1e3', Et2='pf(Et,2)', Vsn='V.toFixed(1)')
P6 = {'Cp': [300, 700], 'Ep': [12, 30], 'C2p': [100, 300]}
TS = ['qs=q1=q2', 'q1=q2=qs', 'q1=qs=q2', 'q2=q1=qs', 'q2=qs=q1', 'qs=q2=q1', 'q=q1=q2', 'same charge', 'charge is the same', 'charge same on both', 'charge is equal', 'equal charge', 'charges are equal', 'charges are the same', 'the charges are the same', 'charge on each is the same', 'all charges equal', 'all the charges are equal', 'charges equal', 'charge is same', 'charge same', 'charge on each capacitor is the same', 'same charge on each']
TSP = ['vs=v1+v2', 'v1+v2=vs', 'vs=v2+v1', 'v2+v1=vs', 'v1+v2', 'v2+v1', 'sum of the p.d.s', 'sum of the pds', 'sum of the voltages', 'sum of the potential differences', 'p.d.s add', 'pds add', 'p.d.s add up', 'pds add up', 'voltages add', 'voltages add up', 'p.d. is shared', 'pd is shared', 'p.d. is split', 'pd is split', 'voltage is shared', 'voltage is split', 'p.d.s are added', 'pds are added', 'p.d. adds', 'pd adds', 'p.d.s sum', 'p.d.s are summed', 'total of the p.d.s', 'add up to']
TPQ = ['qs=q1+q2', 'q1+q2=qs', 'qs=q2+q1', 'q2+q1=qs', 'q1+q2', 'q2+q1', 'charges add', 'charges add up', 'charge adds', 'charges are added', 'sum of the charges', 'sum of charges', 'charges sum', 'charge is shared', 'charge splits', 'charges share', 'charge is split', 'total of the charges', 'charges are summed', 'add up to']
TPV = ['vs=v1=v2', 'v1=v2=vs', 'vs=v2=v1', 'v2=v1=vs', 'v1=vs=v2', 'v2=vs=v1', 'v1=v2', 'same p.d.', 'same pd', 'same potential difference', 'same voltage', 'p.d. is the same', 'pd is the same', 'potential difference is the same', 'voltage is the same', 'equal p.d.', 'p.d.s are equal', 'pds are equal', 'p.d.s are the same', 'pds are the same', 'equal voltage', 'voltages are equal', 'voltages are the same', 'p.d.s equal', 'the p.d.s are the same', 'same across each', 'p.d. across each is the same', 'p.d. is equal', 'p.d. is same', 'pd is equal', 'voltage is equal', 'p.d. same', 'pd same', 'voltage same']
parts = []
parts.append(dict(pi=0, type='table',         # MS 6(a): series QS=Q1=Q2 ; VS=V1+V2 ; parallel QS=Q1+Q2 ; VS=V1=V2  (one mark per cell)
 K=lab('(a)') + 'Two parallel plate capacitors C₁ and C₂ are connected to a supply that has a potential difference (p.d.) V_S. The capacitors may be connected in series or in parallel. The supply provides charge Q_S and the plates of the two capacitors acquire charges Q₁ and Q₂ respectively. The p.d.s across the plates of the capacitors are V₁ and V₂ respectively.<br><br>Complete the table to indicate how Q_S, Q₁ and Q₂ relate to each other, and how V_S, V₁ and V₂ relate to each other, for series and parallel connections of the capacitors to the supply.',
 U='see table', V='Series: the same charge flows on to each capacitor (Q_S = Q₁ = Q₂) and the p.d.s add (V_S = V₁ + V₂). Parallel: the charges add (Q_S = Q₁ + Q₂) and each capacitor has the supply p.d. (V_S = V₁ = V₂).',
 answerType='table', tableRowLabels='["series","parallel"]', tableColLabels='["relationship between charges","relationship between p.d.s"]',
 tableCellKeywords=json.dumps([[TS, TSP], [TPQ, TPV]]), tableCellAnswers='[["Q_S = Q_1 = Q_2","V_S = V_1 + V_2"],["Q_S = Q_1 + Q_2","V_S = V_1 = V_2"]]'))
FE = ['e=1/2cv^2', 'e=1/2cv2', 'e=½cv²', 'e=½cv2', '1/2cv^2', '1/2cv2', '½cv²', '½cv2', '0.5cv^2', '0.5cv2', 'e=0.5cv^2', 'e=0.5cv2', 'v=√(2e/c)', 'v=sqrt(2e/c)', 'v=(2e/c)^0.5', 'v=(2e/c)^1/2', 'v^2=2e/c', 'v2=2e/c', 'v²=2e/c', '2e/c', '2xe/c', 'v=√(2xe/c)', 'u=1/2cv^2', 'w=1/2cv^2', 'w=½cv²', 'u=½cv²', 'u=1/2cv2', 'w=1/2cv2', 'e=cv^2/2', 'e=cv2/2']
parts.append(dict(pi=1, type='calculation',   # MS 6(b)(i): C1 E = 1/2 C V^2 ; A1 V = 9.0 V
 K=lab('(b)(i)') + 'An isolated capacitor of capacitance ${C} μF stores ${E} mJ of energy.<br><br>Calculate the p.d. across the capacitor.',
 C1=kwv(*FE), A='${Vs}|${V3}', tolerance='1',
 U='E = ½CV², so V = √(2E/C) = √(2 × ${E} × 10⁻³ / (${C} × 10⁻⁶)) = ${Vs} V',
 V='The energy stored in a capacitor is E = ½CV². Rearrange for V and convert mJ and μF to J and F.'))
FQ = ['e=q^2/2c', 'e=q2/2c', 'e=q²/2c', 'e=q^2/(2c)', 'e=q2/(2c)', 'e=½q²/c', 'e=1/2q^2/c', 'e=1/2q2/c', 'c=q/v', 'q=cv', 'q=c×v', 'q=cxv', 'q=c*v', 'v=q/c', 'q/v', 'q=√(2ec)', 'q=sqrt(2ec)', 'q^2=2ec', 'q2=2ec', 'q²=2ec', 'q=(2ec)^0.5', 'e=1/2qv', 'e=½qv', 'e=qv/2', 'e=0.5qv', 'w=1/2qv', 'w=½qv', '1/2qv', '½qv', 'q=√(2xexc)', 'q=sqrt(2xexc)']
parts.append(dict(pi=2, type='calculation',   # MS 6(b)(ii): C1 E = Q^2/2C or C = Q/V ; A1 Q = 4.2e-3 C
 K=lab('(b)(ii)') + 'Calculate the charge on the capacitor.',
 C1=kwv(*FQ), A='${Qe2}|${Qe3}|${Qb2}|${Qb3}', tolerance='1',
 U='Q = CV = ${C} × 10⁻⁶ × ${Vs} = ${Qs2} C  (or Q = √(2EC) = ${Qe3} C)',
 V='Use C = Q/V with your p.d. from (b)(i), or E = Q²/2C directly. Follow through from (b)(i).'))
parts.append(dict(pi=3, type='calculation',   # MS 6(b)(iii): C1 charge unchanged ; C1 total capacitance 650 uF ; A1 E = Q^2/2C = 14 mJ  (B,B2 also accept the final answer: AFC)
 K=lab('(b)(iii)') + 'The capacitor is now connected in parallel with a capacitor of capacitance ${C2} μF that is initially uncharged.<br><br>Determine the total energy, in mJ, now stored in the two capacitors.',
 B=kwv('charge is conserved', 'charge conserved', 'total charge is unchanged', 'total charge unchanged', 'total charge is the same', 'total charge stays', 'charge is unchanged', 'charge stays the same', 'charge remains', 'total charge remains', 'q is the same', 'q is unchanged', 'q is constant', 'charge is constant', 'conservation of charge', '${Qe2}', '${Qe3}', '${Qb2}', '${Qb3}', '${EA}'),
 B2=kwv('${Ct}e-6', '${Ct}uf', '${Ct} uf', '${Ct}μf', '${Ct} μf', '${Ct}microf', 'c1+c2', 'c=c1+c2', 'c1 + c2', 'capacitances add', 'capacitance adds', 'capacitances are added', 'sum of the capacitances', '${EA}'),
 A='${EA}', tolerance='1',
 U='The total charge is unchanged, Q = ${Qs2} C. The total capacitance is ${C} + ${C2} = ${Ct} μF. E = Q²/2C = (${Qe3})² / (2 × ${Ct} × 10⁻⁶) = ${Et2} mJ',
 V='Charge is conserved when the capacitors are connected, so the same charge Q now sits on a capacitance C₁ + C₂ (parallel). E = Q²/(2C_total) is less than the original ${E} mJ; the rest is dissipated as thermal energy in the connecting wires.'))
ALL += question(LV, '9702_w25_p43_q6', PAPER, 'calculation', 'Capacitance', P6, G6, 'Capacitors in series and parallel, and stored energy', parts)

# =====================================================================================================
# Q7  Electromagnetic induction in an aircraft    MS 7(a) M1 A1 | (b)(i) C1 A1 | (ii) C1 A1 | (iii) C1 A1 | (iv) B1 B1 B1 = 11
# =====================================================================================================
PLANE = r"""(()=>{const W=420,H=250;
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" font-family="Arial,sans-serif" font-size="13"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
s+='<defs><marker id="pa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>';
for(let i=0;i<5;i++)for(let j=0;j<4;j++){s+='<text x="'+(60+i*78)+'" y="'+(38+j*62)+'" text-anchor="middle" font-size="15">×</text>';}
s+='<path d="M120,125 L215,125 L170,52 L200,52 L270,125 L300,125 Q330,125 335,120 L300,115 L270,115 L200,198 L170,198 L215,125 Z" fill="#e8e8e8" stroke="#000" stroke-width="1.6" transform="translate(0,0)"/>';
s+='<path d="M215,120 L330,120 Q350,125 330,130 L215,130 Z" fill="#e8e8e8" stroke="#000" stroke-width="1.4"/>';
s+='<line x1="352" y1="125" x2="402" y2="125" stroke="#000" stroke-width="1.8" marker-end="url(#pa)"/><text x="392" y="115"><tspan font-style="italic">v</tspan></text>';
s+='<text x="178" y="44" text-anchor="middle">'+tl+'</text><text x="178" y="216" text-anchor="middle">'+bl+'</text>';
s+='<line x1="120" y1="52" x2="120" y2="198" stroke="#000" marker-start="url(#pa)" marker-end="url(#pa)"/><text x="112" y="130" text-anchor="end">'+w+' m</text>';
s+='<line x1="124" y1="52" x2="170" y2="52" stroke="#000" stroke-dasharray="4,3"/><line x1="124" y1="198" x2="170" y2="198" stroke="#000" stroke-dasharray="4,3"/>';
s+='<text x="20" y="20">view from above; vertical field into the page, '+B+' μT</text></svg>';
return s;})()"""
G7 = G_('pf', 'sf', 'ex', 'us', 'sci',
  em='+emp.toPrecision(2)', t='Math.round(tp)', B='Math.round(Bp)', w='Math.round(wp)', sw='Math.floor(swp)',
  tl="sw?'Q':'P'", bl="sw?'P':'Q'", hi='tl', lo='bl', fig=PLANE,
  Ph='em*t', Ph2='pf(Ph,2)', Ph3='pf(Ph,3)', Ae='Ph/(B*1e-6)', Ae2='ex(Ae,1)', Ae3='ex(Ae,2)', Ab='+Ph2/(B*1e-6)', Ab2='ex(Ab,1)', Ab3='ex(Ab,2)', Aes='sci(Ae,1)',
  v='Ae/(t*w)', v2='pf(v,2)', v3='pf(v,3)', vb='+Ae2/(t*w)', vb2='pf(vb,2)', vb3='pf(vb,3)', vs='pf(v,2)')
P7 = {'emp': [0.30, 0.90], 'tp': [10, 20], 'Bp': [30, 50], 'wp': [50, 80], 'swp': [0, 1.99]}
UN = ['wb', 'weber', 'webers', 't m^2', 't m2', 'tm^2', 'tm2', 't m²', 'tm²', 'v s', 'vs', 'volt second', 'volt seconds', 'volt-second', 'volt-seconds']
parts = []
parts.append(dict(pi=0, type='definition',    # MS 7(a): M1 e.m.f. proportional to rate ; A1 of change of (magnetic) flux (linkage)
 K=lab('(a)') + 'State Faraday’s law of electromagnetic induction.',
 M=andor(['e.m.f', 'emf', 'electromotive force'], ['proportional', 'directly proportional', '∝'], ['rate of change', 'rate of cutting', 'rate at which', 'change in flux per', 'change of flux per', 'change in magnetic flux per', 'flux change per']),
 A=andor(['magnetic flux', 'flux linkage', 'flux', 'linkage'], ['not:flux density']),
 U='The magnitude of the induced e.m.f. is directly proportional to the rate of change of magnetic flux (linkage).',
 V='Faraday’s law: ε ∝ dΦ/dt (or ε = −d(NΦ)/dt). The induced e.m.f. depends on how fast the magnetic flux linking the circuit changes.'))
parts.append(dict(pi=1, type='calculation',   # MS 7(b)(i): C1 flux = e.m.f. x time ; A1 8.1 Wb (unit needed)
 K=lab('(b)(i)') + 'An aircraft is flying horizontally at constant speed <i>v</i> through the Earth’s magnetic field. At the location of the aircraft, the vertical component of the Earth’s magnetic field is ${B} μT towards the ground. The distance between the wingtips P and Q of the aircraft is ${w} m. As the aircraft moves through the magnetic field, an electromotive force (e.m.f.) of ${em} V is induced between the wingtips P and Q.${fig}Calculate the magnetic flux cut by the wings of the aircraft in a time of ${t} s. Give a unit with your answer.',
 C1=kwv('flux=emf×time', 'flux=emfxtime', 'flux=e×t', 'flux=ext', 'φ=et', 'φ=εt', 'φ=exT', 'e=φ/t', 'e=δφ/δt', 'ε=δφ/δt', 'emf=dφ/dt', 'e=dφ/dt', 'emf=φ/t', 'emf=flux/t', 'flux=emf*time', 'flux=e.m.f.xtime', 'flux=e.m.f.×time', 'flux=e.m.f.*time', 'δφ=εδt', 'δφ=eδt', 'flux=et', 'flux=εt', 'emf=rate of change of flux', 'e=rate of change of flux', 'φ=e*t', 'φ=εxt', 'e=δφ/t', 'e=Δφ/Δt'),
 A=andor(['${Ph2}', '${Ph3}'], UN), tolerance='1',
 U='flux = e.m.f. × time = ${em} × ${t} = ${Ph2} Wb',
 V='Faraday’s law: e.m.f. = rate of change of flux (the flux cut per second), so the flux cut in time t is e.m.f. × t. The unit of magnetic flux is the weber, Wb (T m², or V s).'))
parts.append(dict(pi=2, type='calculation',   # MS 7(b)(ii): C1 flux = BA ; A1 area = 2.1e5 m^2
 K=lab('(b)(ii)') + 'Determine the area of flux cut by the wings in a time of ${t} s.',
 C1=kwv('φ=ba', 'φ=bxa', 'φ=b×a', 'φ=b*a', 'flux=ba', 'flux=bxa', 'flux=b×a', 'flux=b*a', 'a=φ/b', 'a=flux/b', 'φ/b', 'flux/b', 'flux = b a', 'a=φ÷b', 'area=φ/b', 'area=flux/b', 'φ=bã', 'φ=nba', 'φ=bacosθ', 'φ=bacos0', 'φ=bacosθ'),
 A='${Ae2}|${Ae3}|${Ab2}|${Ab3}', tolerance='1',
 U='Φ = BA, so A = Φ / B = ${Ph2} / (${B} × 10⁻⁶) = ${Aes} m²',
 V='The flux cut equals the vertical field times the area swept out by the wings, Φ = BA, so A = Φ/B with B in tesla (${B} μT = ${B} × 10⁻⁶ T). Follow through from (b)(i).'))
parts.append(dict(pi=3, type='calculation',   # MS 7(b)(iii): C1 area = speed x time x width ; A1 v = 210 m/s
 K=lab('(b)(iii)') + 'Use your answer in (b)(ii) to determine the speed <i>v</i> of the aircraft.',
 C1=kwv('area=speed×time×width', 'area=speedxtimexwidth', 'area=speed x time x width', 'area=v×t×w', 'area=vtw', 'a=vtw', 'a=v×t×w', 'a=vxtxw', 'area=v*t*w', 'v=a/tw', 'v=a/(tw)', 'v=area/(tw)', 'v=area/(t×w)', 'v=a/(t×w)', 'v=a/(txw)', 'v=area/(txw)', 'v=area/time/width', 'v=a/t/w', 'e=bvl', 'e=blv', 'emf=blv', 'emf=bvl', 'v=e/bl', 'v=e/(bl)', 'v=emf/bl', 'v=emf/(bl)', 'v=e/(bw)', 'v=emf/(bw)', 'e=bvw', 'e=bwv', 'emf=bvw', 'l=vt', 'x=vt', 'd=vt', 'distance=speed×time', 'distance=speed x time', 'a=l×vt', 'a=lvt', 'a=wvt', 'a=wxvxt', 'a=vt×w'),
 A='${v2}|${v3}|${vb2}|${vb3}', tolerance='1',
 U='area = speed × time × width, so v = ${Aes} / (${t} × ${w}) = ${vs} m s⁻¹',
 V='In ${t} s the wings sweep an area equal to (distance flown) × (wingspan) = v t × ${w} m. Divide the area from (b)(ii) by t × ${w}. Follow through from (b)(ii).'))
HIK = ['${hi} is at the higher potential', '${hi} is at higher potential', '${hi} has the higher potential', '${hi} has higher potential', '${hi} is the higher potential', '${hi} is higher', '${hi} is positive', '${hi} is the positive', '${hi} is at a higher potential', '${hi} is at the positive', '${hi} positive', '${hi} is more positive', 'potential at ${hi} is higher', 'higher potential at ${hi}', 'higher potential is ${hi}', '${hi} is at the higher', '${hi} is at a higher', 'wingtip ${hi} is at the higher', '${hi} will be at the higher', '${hi} would be at the higher', '${hi} is higher in potential', '${hi} is the positive terminal', '${hi} is positive terminal']
LOV = ['not:${lo} is at the higher', 'not:${lo} is at higher', 'not:${lo} has the higher', 'not:${lo} has higher', 'not:${lo} is higher', 'not:${lo} is positive', 'not:${lo} positive', 'not:higher potential at ${lo}', 'not:${lo} is at a higher', 'not:${lo} is more positive', 'not:${lo} is the positive', 'not:${lo} is at the positive', 'not:higher potential is ${lo}']
parts.append(dict(pi=4, type='explain',       # MS 7(b)(iv): B1 opposing force backwards ; B1 Fleming left-hand rule current from lo to hi ; B1 current - to + inside an e.m.f. source so hi higher
 K=lab('(b)(iv)') + 'Use Lenz’s law of electromagnetic induction to explain which of the wingtips P and Q is at the higher induced potential.',
 B=andor(['opposes the motion', 'opposes the movement', 'opposes motion', 'opposite to the motion', 'opposite to the direction of motion', 'opposite direction to the motion', 'opposite to the velocity', 'opposite to v', 'opposite direction to v', 'force is backwards', 'backwards force', 'force acts backwards', 'force backwards', 'backward force', 'force acts backward', 'acts backwards', 'opposing force', 'force opposes the motion', 'force opposes', 'drag force', 'braking force', 'decelerating force', 'slows the aircraft', 'slows the plane', 'force to the left', 'force acts to the left', 'force towards the left', 'force opposes the aircraft', 'opposes the movement of the aircraft', 'opposite to the direction of the aircraft', 'opposite to the aircrafts motion', 'force in the opposite direction to the motion', 'force in the opposite direction to v']),
 B2=andor(['${lo} to ${hi}', '${lo} towards ${hi}', 'from ${lo} to ${hi}', '${lo}→${hi}', '${lo} -> ${hi}', '${lo}->${hi}', 'flows from ${lo}', 'flowing from ${lo}', 'current from ${lo}'], ['not:${hi} to ${lo}', 'not:from ${hi} to ${lo}', 'not:${hi}→${lo}', 'not:${hi} -> ${lo}', 'not:${hi}->${lo}', 'not:${hi} towards ${lo}', 'not:current from ${hi}']),
 B3=andor(['negative to positive', '- to +', 'from negative to positive', 'negative terminal to positive', 'from low to high potential', 'negative to the positive', '-ve to +ve', 'from - to +', 'low potential to high potential', 'lower potential to higher potential', 'lower to higher potential', 'minus to plus', 'source', 'battery', 'positive terminal', 'negative terminal', 'positive end', 'acts like', 'acts as', 'behaves like', 'like a battery', 'like a cell'], HIK, LOV),
 U='By Lenz’s law the force on the induced current in the wings opposes the motion, so it is backwards. By Fleming’s left-hand rule the current in the wings is from ${lo} to ${hi}. Current flows from negative to positive inside an e.m.f. source, so ${hi} is at the higher potential.',
 V='The induced current must produce a force that opposes the change causing it, which is the motion of the aircraft, so the force on the wings is backwards. Fleming’s left-hand rule (field into the page, force backwards) gives conventional current from ${lo} to ${hi}. Inside a source the current flows from the negative to the positive terminal, so wingtip ${hi} is at the higher potential.'))
ALL += question(LV, '9702_w25_p43_q7', PAPER, 'calculation', 'Electromagnetic induction', P7, G7, 'Electromagnetic induction in an aircraft wing', parts)

# =====================================================================================================
# Q8  Alpha decay of uranium-238, photons    MS 8(a) M1 A1 | (b)(i) C1 C1 A1 | (ii) C1 C1 A1 | (iii) B1 | (c) B1 B1 = 11
# =====================================================================================================
G8 = G_('pf', 'sf', 'ex', 'us', 'sci',
  Ea='+Eap.toFixed(3)', Eg='+(Math.round(Egp)/1000).toFixed(3)', Et='+(Ea+Eg).toFixed(3)', Ets='Et.toFixed(3)', Eas='Ea.toFixed(3)', Egs='Eg.toFixed(3)',
  dm='Et*1.60e-13/(9.00e16*1.66e-27)', dm3='pf(dm,3)', dmn='+dm3', base='233.915174+4.000407',
  m5a='(base+dm).toFixed(5)', m5b='(base+dmn).toFixed(5)', dms='dm.toFixed(5)',
  EgJ='Eg*1.60e-13', EgJs='ex(EgJ,2)', EgJ3='pf(EgJ*1e14,3)+"e-14"', lam='6.63e-34*3.00e8/EgJ', lam2='ex(lam,1)', lam3='ex(lam,2)', lams='sci(lam,1)')
P8 = {'Eap': [4.100, 4.300], 'Egp': [55, 95]}
TB8 = ('<table style="border-collapse:collapse;margin:8px 0"><tr><th style="border:1px solid #000;padding:4px 12px">nuclide</th><th style="border:1px solid #000;padding:4px 12px">nuclide mass / u</th></tr>'
       '<tr><td style="border:1px solid #000;padding:4px 12px"><sup>4</sup><sub>2</sub>α</td><td style="border:1px solid #000;padding:4px 12px">4.000 407</td></tr>'
       '<tr><td style="border:1px solid #000;padding:4px 12px"><sup>234</sup><sub>90</sub>Th</td><td style="border:1px solid #000;padding:4px 12px">233.915 174</td></tr>'
       '<tr><td style="border:1px solid #000;padding:4px 12px"><sup>238</sup><sub>92</sub>U</td><td style="border:1px solid #000;padding:4px 12px">not given</td></tr></table>'
       '<p style="text-align:center;margin:0 0 10px"><b>Table 8.1</b></p>')
LW = ['larger', 'longer', 'greater', 'bigger']
parts = []
parts.append(dict(pi=0, type='definition',    # MS 8(a): M1 packet / quantum of energy ; A1 of electromagnetic radiation
 K=lab('(a)') + 'State what is meant by a photon.',
 M=andor(['packet', 'quantum', 'quanta', 'discrete amount', 'discrete packet', 'discrete quantity', 'fixed amount', 'bundle', 'discrete bundle', 'discrete unit', 'small amount'], ['energy']),
 A=kwv('electromagnetic radiation', 'em radiation', 'e.m. radiation', 'electromagnetic wave', 'electromagnetic energy', 'electromagnetic waves', 'e.m. wave', 'em wave', 'e.m. waves', 'em waves', 'electromagnetic field', 'electromagnetic quantum', 'of electromagnetic', 'quantum of em'),
 U='A photon is a packet (quantum) of energy of electromagnetic radiation.',
 V='Electromagnetic radiation is emitted and absorbed in discrete packets of energy called photons, with energy E = hf.'))
parts.append(dict(pi=1, type='calculation',   # MS 8(b)(i): C1 E = c^2 m ; C1 m in u = E x 1.60e-19 / (1.66e-27 c^2) ; A1 mass of U-238 to 5 d.p.
 K=lab('(b)(i)') + 'A stationary nucleus of uranium-238 (<sup>238</sup><sub>92</sub>U) undergoes alpha decay to produce a nucleus of thorium-234 (<sup>234</sup><sub>90</sub>Th). The kinetic energy of the emitted alpha particle is ${Eas} MeV. A gamma-ray photon is also emitted during the decay. Assume that the rebound kinetic energy of the thorium nucleus is negligible.<br><br>Table 8.1 shows the masses of the nuclides involved in the decay reaction. The mass of the uranium-238 nuclide is missing.' + TB8 + 'The total energy released in the decay of the nucleus of uranium-238 is ${Ets} MeV.<br><br>Calculate the mass, in u, of the uranium-238 nuclide. Give your answer to five decimal places.',
 C1=kwv('e=c^2m', 'e=mc^2', 'e=mc2', 'e=c2m', 'e = c²m', 'e = mc²', 'e=δmc^2', 'e=δmc2', 'm=e/c^2', 'm=e/c2', 'δm=e/c^2', 'δm=e/c2', 'e=c²δm', 'e=c^2δm', 'e=c²m', 'm=e/c²', 'δm=e/c²', 'e=mxc^2', 'e=m×c^2', 'e=m*c^2'),
 C2=kwv('${dm3}', '${dms}'), A='${m5a}|${m5b}',
 U='m = E / c² = (${Ets} × 10⁶ × 1.60 × 10⁻¹⁹) / (1.66 × 10⁻²⁷ × (3.00 × 10⁸)²) = ${dm3} u;  mass of U-238 = 233.915174 + 4.000407 + ${dm3} = ${m5a} u',
 V='The energy released appears as a mass decrease, E = c²Δm. Convert MeV to J (× 1.60 × 10⁻¹³ per MeV) and the mass to u (÷ 1.66 × 10⁻²⁷ kg). The parent mass is the sum of the product masses plus this mass difference.'))
parts.append(dict(pi=2, type='calculation',   # MS 8(b)(ii): C1 E = hc/lambda ; C1 energy of the photon (total - alpha) in J ; A1 lambda = 1.7e-11 m
 K=lab('(b)(ii)') + 'Determine a value for the wavelength of the gamma radiation emitted during the decay of the uranium-238 nucleus.',
 C1=kwv('e=hc/λ', 'e = hc/λ', 'e=hf', 'c=fλ', 'c = fλ', 'λ=hc/e', 'λ = hc/e', 'e=hc/l', 'λ=hc/e', 'e=h×c/λ', 'e=hxc/λ', 'f=c/λ', 'λ=c/f', 'e=hc÷λ', 'λ=hc÷e'),
 C2=kwv('${EgJs}', '${EgJ3}'),
 A='${lam2}|${lam3}', tolerance='2',
 U='E = hc/λ with E = (${Ets} − ${Eas}) MeV = ${Egs} × 1.60 × 10⁻¹³ = ${EgJs} J:  λ = (6.63 × 10⁻³⁴ × 3.00 × 10⁸) / ${EgJs} = ${lams} m',
 V='The gamma photon carries the energy that is left after the alpha particle’s kinetic energy is taken from the total energy released: ${Ets} − ${Eas} = ${Egs} MeV. Then E = hf = hc/λ gives λ.'))
parts.append(dict(pi=3, type='explain',       # MS 8(b)(iii): B1 true energy of the gamma photon is smaller so true wavelength is larger
 K=lab('(b)(iii)') + 'In practice, the rebound kinetic energy of the thorium nucleus is not negligible.<br><br>Explain, without further calculation, how your answer in (b)(ii) compares with the true wavelength of gamma radiation emitted during the decay of the uranium-238 nucleus.',
 B=andor(['true wavelength is larger', 'true wavelength is longer', 'true wavelength is greater', 'true wavelength is bigger', 'true wavelength would be larger', 'true wavelength would be longer', 'true wavelength would be greater', 'true wavelength would be bigger', 'true value is larger', 'true value would be larger', 'true value is greater', 'true value is longer', 'wavelength is longer', 'wavelength is larger', 'wavelength is greater', 'wavelength is bigger', 'longer wavelength', 'larger wavelength', 'greater wavelength', 'wavelength would be larger', 'wavelength would be longer', 'wavelength would be greater', 'wavelength increases', 'wavelength would increase', 'answer is too small', 'calculated value is smaller', 'calculated wavelength is smaller', 'value is smaller than the true', 'my answer is smaller', 'answer is less than the true'], ['not:shorter', 'not:wavelength is smaller', 'not:wavelength is less', 'not:wavelength would be smaller', 'not:smaller wavelength', 'not:lower wavelength', 'not:wavelength is lower', 'not:wavelength would be less', 'not:wavelength would be shorter']),
 U='The energy of the gamma photon is smaller than calculated (some of the energy is the thorium’s kinetic energy), so the true wavelength is larger than my answer.',
 V='E = hc/λ. If the thorium nucleus takes some kinetic energy, the gamma photon has less energy than calculated, so its true wavelength is longer.'))
parts.append(dict(pi=4, type='explain',       # MS 8(c): B1 (anti)neutrinos emitted in beta decay ; B1 particles share varying amounts of energy so the gamma photon energy varies
 K=lab('(c)') + 'Gamma radiation emitted during the decay of a sample of uranium-238 has a single wavelength.<br><br>Nuclei of cobalt-60 (<sup>60</sup><sub>27</sub>Co) decay by beta emission, and also emit gamma radiation in the process.<br><br>Suggest why there is not a single wavelength for the gamma radiation emitted during the decay of a sample of cobalt-60.',
 B=andor(['neutrino', 'neutrinos', 'antineutrino', 'anti-neutrino', 'anti neutrino'], ['not:no neutrino', 'not:no antineutrino', 'not:no anti-neutrino', 'not:neutrino is not', 'not:neutrinos are not', 'not:antineutrino is not', 'not:antineutrinos are not']),
 B2=andor(['energy', 'energies'], ['vary', 'varies', 'varying', 'variable', 'different', 'range', 'not the same', 'not fixed', 'not constant', 'share', 'shared', 'continuous spectrum', 'spread', 'varied'], ['gamma', 'photon'], ['not:same energy', 'not:same amount of energy', 'not:constant energy', 'not:the energy is the same', 'not:energy is constant', 'not:energy is fixed', 'not:fixed energy', 'not:gamma energy is the same', 'not:gamma photons have the same', 'not:gamma has the same']),
 U='An antineutrino is emitted in beta decay. The beta particle and the antineutrino carry away varying amounts of the energy, so the energy of the gamma photon is also variable from decay to decay, and so there is not a single wavelength.',
 V='In beta decay the energy released is shared in varying proportions between the beta particle and the antineutrino, so the daughter nucleus is left with varying energy and the gamma photon emitted from it has varying energy, so a range of wavelengths.'))
ALL += question(LV, '9702_w25_p43_q8', PAPER, 'calculation', 'Quantum physics,Nuclear physics', P8, G8, 'Alpha decay of uranium-238 and gamma photons', parts)

# =====================================================================================================
# Q10  Ultrasound    MS 10(a) M1 A1 | (b) B1 B1 | (c)(i) C1 A1 | (c)(ii) B1 B1 = 8
# =====================================================================================================
G10 = G_('pf', 'sf', 'ex', 'us', 'sci',
  Zt='+Ztp.toFixed(2)', Zw='+Zwp.toFixed(2)', Zs='+Zsp.toFixed(2)', Zsm='pf(Zs*10,3)',
  IR='Math.pow((Zs*10-Zw)/(Zs*10+Zw),2)', ir2='pf(IR,2)', ir3='pf(IR,3)', irs='pf(IR,2)', Zwm='Zw*1e6', Zsw='Zs*1e7')
P10 = {'Ztp': [1.30, 1.45], 'Zwp': [1.46, 1.54], 'Zsp': [3.80, 4.30]}
TB10 = ('<table style="border-collapse:collapse;margin:8px 0"><tr><th style="border:1px solid #000;padding:4px 12px">material</th><th style="border:1px solid #000;padding:4px 12px">Z / kg m<sup>−2</sup> s<sup>−1</sup></th></tr>'
        '<tr><td style="border:1px solid #000;padding:4px 12px">body tissue</td><td style="border:1px solid #000;padding:4px 12px">${Zt} × 10<sup>6</sup></td></tr>'
        '<tr><td style="border:1px solid #000;padding:4px 12px">water</td><td style="border:1px solid #000;padding:4px 12px">${Zw} × 10<sup>6</sup></td></tr>'
        '<tr><td style="border:1px solid #000;padding:4px 12px">steel</td><td style="border:1px solid #000;padding:4px 12px">${Zs} × 10<sup>7</sup></td></tr></table>'
        '<p style="text-align:center;margin:0 0 10px"><b>Table 10.1</b></p>')
parts = []
parts.append(dict(pi=0, type='definition',    # MS 10(a): M1 product of density and speed ; A1 speed of sound in the medium (and density of the medium)
 K=lab('(a)') + 'Define specific acoustic impedance.',
 M=andor(['density', 'ρ', 'rho'], ['speed', 'velocity'], ['product', 'multiplied', 'multiply', 'multiplying', 'times', '×', 'density x', 'density*', 'ρc', 'ρv', 'ρ×', 'ρx', 'ρ*', 'rho c', 'rho v', 'rho x', 'rho*']),
 A=kwv('speed of sound', 'velocity of sound', 'speed of ultrasound', 'speed of the sound', 'speed of waves', 'speed of the wave', 'speed of the ultrasound', 'sound speed', 'speed in the medium', 'speed in the material', 'speed of sound in', 'speed in that', 'speed of ultrasound in', 'speed of the sound wave', 'speed of the ultrasound wave', 'speed of a sound wave', 'speed of sound waves', 'speed of ultrasound waves', 'speed of an ultrasound wave', 'velocity of the sound', 'velocity of ultrasound', 'velocity of the ultrasound'),
 U='Specific acoustic impedance is the product of the density of a medium and the speed of sound (ultrasound) in that medium.',
 V='Z = ρc, where ρ is the density of the medium and c is the speed of sound in the medium.'))
parts.append(dict(pi=1, type='explain',       # MS 10(b): B1 ultrasound waves cause crystal to vibrate ; B1 vibrations cause induced e.m.f. across crystal
 K=lab('(b)') + 'Explain how ultrasound waves are detected by a piezoelectric crystal.',
 B=andor(['crystal', 'piezo', 'piezoelectric'], ['vibrat', 'oscillat', 'compressed and expanded', 'expands and contracts', 'contracts and expands', 'compresses and expands', 'expanded and compressed']),
 B2=andor(['emf', 'e.m.f', 'voltage', 'p.d', 'potential difference', 'electrical signal', 'electric signal'], ['induced', 'produced', 'generated', 'across', 'created', 'develops', 'creates', 'produces', 'appears', 'gives rise'], ['not:voltage is applied', 'not:voltage applied across', 'not:alternating voltage', 'not:alternating p.d', 'not:a.c. voltage', 'not:applied across the crystal', 'not:p.d. applied', 'not:alternating potential difference', 'not:applying a voltage', 'not:applying a p.d', 'not:p.d. is applied', 'not:potential difference is applied']),
 U='The ultrasound waves cause the crystal to vibrate. The vibrations of the crystal induce an e.m.f. (potential difference) across the crystal.',
 V='A piezoelectric crystal converts mechanical vibrations into an electrical signal: the pressure variations of the incident ultrasound make the crystal vibrate, and the changing strain produces an alternating e.m.f. across its faces that is detected.'))
parts.append(dict(pi=2, type='calculation',   # MS 10(c)(i): C1 substitution into IR/I0 = (Z1-Z2)^2/(Z1+Z2)^2 ; A1 0.86
 K=lab('(c)(i)') + 'Table 10.1 shows the specific acoustic impedance <i>Z</i> for body tissue, water and steel.' + TB10 + 'Calculate the intensity reflection coefficient for ultrasound incident on a water–steel boundary.',
 C1=andor(['^2', '²', 'squared', '**2'], ['${Zw}', '${Zw}e6', '${Zwm}'], ['${Zs}', '${Zs}e7', '${Zsm}', '${Zsm}e6', '${Zsw}']),
 A='${ir2}|${ir3}',
 U='I_R/I₀ = (Z₁ − Z₂)² / (Z₁ + Z₂)² = (${Zsm} − ${Zw})² / (${Zsm} + ${Zw})² = ${irs}  (Z in units of 10⁶ kg m⁻² s⁻¹)',
 V='Use the intensity reflection coefficient formula with the Z values of water and steel. The factor 10⁶ cancels in the ratio, but both values must be in the same units (steel: ${Zs} × 10⁷ = ${Zsm} × 10⁶).'))
parts.append(dict(pi=3, type='explain',       # MS 10(c)(ii): B1 Z values very similar ; B1 (almost) all ultrasound transmitted / almost none reflected
 K=lab('(c)(ii)') + 'Explain, without calculation, what is likely to happen when ultrasound is incident on a body tissue–water boundary.',
 B=andor(['impedance', 'impedances', 'z values', 'z value', 'z-values', 'z-value', 'values of z', 'acoustic'], ['similar', 'close', 'nearly equal', 'almost equal', 'almost the same', 'approximately equal', 'about the same', 'very similar', 'roughly equal', 'small difference', 'not much different', 'little difference', 'similar value', 'nearly the same', 'approximately the same', 'roughly the same', 'equal']),
 B2=andor(['most is transmitted', 'most of the ultrasound is transmitted', 'almost all is transmitted', 'all of the ultrasound is transmitted', 'almost all the ultrasound', 'mostly transmitted', 'little reflection', 'little is reflected', 'almost no reflection', 'very little reflection', 'hardly any reflection', 'not much reflected', 'little reflected', 'small reflection', 'low reflection', 'small amount is reflected', 'very little is reflected', 'only a small', 'small proportion is reflected', 'most of it is transmitted', 'most ultrasound is transmitted', 'most of the waves are transmitted', 'almost none is reflected', 'almost none of the ultrasound is reflected', 'almost all of the ultrasound is transmitted', 'nearly all is transmitted', 'nearly all of the ultrasound is transmitted', 'almost all transmitted', 'most transmitted', 'almost completely transmitted', 'most of the ultrasound passes', 'most of the ultrasound will pass', 'little of the ultrasound is reflected', 'a small fraction is reflected', 'very small reflection', 'hardly any is reflected', 'hardly any of the ultrasound is reflected', 'not much is reflected', 'not much of the ultrasound is reflected'], ['not:most is reflected', 'not:most of the ultrasound is reflected', 'not:large reflection', 'not:high reflection', 'not:strong reflection', 'not:total reflection', 'not:almost all is reflected', 'not:mostly reflected', 'not:a lot is reflected', 'not:large proportion is reflected', 'not:most of it is reflected', 'not:almost all of the ultrasound is reflected', 'not:most of the ultrasound will be reflected', 'not:mostly absorbed', 'not:is not transmitted', 'not:isnt transmitted', 'not:no transmission', 'not:none is transmitted']),
 U='The specific acoustic impedances of body tissue and water are very similar, so almost all of the ultrasound is transmitted and almost none is reflected.',
 V='The fraction reflected depends on (Z₁ − Z₂)²/(Z₁ + Z₂)². When Z₁ and Z₂ are very similar the difference is tiny, so there is very little reflection and almost all the ultrasound passes into the second medium.'))
ALL += question(LV, '9702_w25_p43_q10', PAPER, 'explain', 'Medical physics', P10, G10, 'Ultrasound: impedance, detection and reflection', parts)

def _reduce(lst):
    import re
    def special(e): return e.startswith(('not:', 'exact:', 'maxsf:')) or '${' in e or re.fullmatch(r'[-+0-9.e×^ ]*', e) is not None
    keep = []
    for e in lst:
        if special(e): keep.append(e); continue
        if any((o != e and not special(o) and o in e) for o in lst): continue
        keep.append(e)
    return list(dict.fromkeys(keep))
def reduce_cell(v):
    if v.startswith('[['):
        return json.dumps([_reduce(g) for g in json.loads(v)], ensure_ascii=False)
    if '|' in v and not v.startswith('{'):
        return '|'.join(_reduce(v.split('|')))
    return v

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out_w25p43.json'
    for r in ALL:
        for k in ('A_keywords','C3_keywords','C2_keywords','C1_keywords','M_keywords','B_keywords','B2_keywords','B3_keywords','B4_keywords','B5_keywords','B6_keywords'):
            if r.get(k): r[k] = reduce_cell(r[k])
    for r in ALL:
        for k, v in r.items():
            assert not (isinstance(v, str) and v and v[0] in '+-=@'), (r['id'], r['partIndex'], k, v[:30])
    write_json(ALL, out, start=67)
    print(len(ALL), 'rows ->', out)
