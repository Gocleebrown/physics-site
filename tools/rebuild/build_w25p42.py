##v1  A2 9702/42 Oct/Nov 2025 (w25) -- unattended run, built from the real QP + MS (not the model answer).
#   python3 build_w25p42.py out.json      (rows for the questions that fit; held questions are listed at the bottom)
#   Every keyword comes from a mark-scheme line (MS ref in the comment above each part). Nothing here is copied from the CIE images.
import json, sys
sys.path.insert(0, '.')
from rowlib import *
from jshelpers import GSVG

LV = 'A2'; PAPER = '9702_w25_p42'
def lab(s): return '<b>' + s + '</b> '
def kwv(*alts): return '|'.join(dict.fromkeys(alts))

SF = "(x,n)=>String(+x.toPrecision(n))"
EX = "(x,d)=>x.toExponential(d).replace('e+','e')"
US = "(n)=>String(n).replace(/-/g,'⁻').replace(/[0-9]/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d])"
SCI = "(x,d)=>{const p=x.toExponential(d).split('e');return p[0]+' × 10'+us(+p[1])}"
PF = "(x,n)=>{const s=x.toPrecision(n);return /e/.test(s)?String(+s):s}"   # keeps trailing zeros (8.0 stays 2 s.f.)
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
    # four options; the correct one ('ok') sits at index ci, the three wrong kinds fill the other places
    return "(()=>{const a=[];let j=0;for(let q=0;q<4;q++)a.push(q===%s?%s('ok'):%s(%s[j++]));return a})()" % (ci, mk, mk, ks)

ALL = []
HELD = [
 ('9702_w25_p42_q1','Q1 Circular motion of a student in Cambridge (latitude 52.2 deg): radius, speed, resultant force, arrow direction on Fig 1.2, labelled force arrows on Fig 1.3 (9 marks)',
  'Parts (b)(ii) and (b)(iii) ask the student to draw an arrow and labelled force arrows (weight, normal contact force) on a diagram. A pick-one-of-4 stand-in needs four clean force diagrams with directions that differ by only a few degrees at 52 deg latitude, so I could not be sure the options are clearly different and unambiguous. Not built, to be safe.',
  'Approve a 4-option force-arrow diagram design (e.g. options differing in which arrows are drawn), or leave Q1 for a later run.'),
 ('9702_w25_p42_q4','Q4 First law and internal energy of an ideal gas from p-V (Fig 4.1) and U-t (Fig 4.2) graphs; derive U = 3/2 pV, U = 3/2 NkT; work done expressions in X and Y; net Q for a cycle (10 marks)',
  'Answers are algebraic expressions in X and Y (e.g. 8XY, -4XY) and symbolic statements (U = 3pV/2, U = 3/2 NkT) with explanation marks. The engine matches numbers/keywords, not algebra, and the two figures cannot be randomised safely. Risk of wrong-form answers being credited or correct ones refused, so held.',
  'Decide whether symbolic-expression answers can be marked by keyword (e.g. accept "3/2 pV", "1.5pV") or whether this question should be left out.'),
 ('9702_w25_p42_q8','Q8 Hydrogen emission spectrum: photon model explanation, ground-state energy in J, show 10.2 eV, complete Table 8.1 of energy levels n = 1 to 4 (10 marks)',
  'Table 8.1 is a table the student has to complete (8 cells, 4 marks). The engine has no table-entry part type, and the three fixed spectrum frequencies would make the energy differences non-random anyway. Not built.',
  'Decide whether to ask for the four energy differences as separate numeric parts (a rewording of the original), or hold for a table-entry feature.'),
]

# =====================================================================================================
# Q2  Gravitation and the kinetic theory of gases      MS 2(a) B1 B1 | (b) B2 (any two of four) | (c)(i) C1 A1 | (ii) C1 A1 | (d)(i) C1 A1 | (ii) B1  = 11
# =====================================================================================================
G2 = G_('pf', 'sf', 'ex', 'us', 'sci',
  mm='3.34e-27', V='Vp*1e-4', p='nm*8.31*T/V', pe='ex(p,2)', pe3='ex(p,3)', ps='sci(p,2)',
  N='nm*6.02e23', Ns='ex(N,2)', d='Math.cbrt(V/N)', d2='+d.toPrecision(2)', de2='ex(d,1)', de1='ex(d,0)', dd='ex(d,2)', ds='sci(d2,1)',
  F='6.67e-11*mm*mm/(d2*d2)', Fe='ex(F,1)', Fs='sci(F,1)', Fx='6.67e-11*mm*mm/(d*d)', Fxe='ex(Fx,1)',
  F1='6.67e-11*mm*mm/(Math.pow(+de1,2))', F1e='ex(F1,1)',
  W='mm*9.81', We2='ex(W,1)', We1='ex(W,0)', Ws='sci(W,2)', ratio='W/F', rats='sci(ratio,0)')
P2 = {'nm': [0.0120, 0.0200], 'T': [265, 315], 'Vp': [1.60, 2.40]}
parts = []
parts.append(dict(pi=0, type='definition',    # MS 2(a): B1 force proportional to the product of the masses ; B1 force inversely proportional to the square of the separation
 K=lab('(a)') + 'State Newton’s law of gravitation.',
 B=andor(['force', 'attraction', 'attractive'], ['proportional', '∝'], ['product of the masses', 'product of masses', 'product of their masses', 'product of the two masses', 'product of the mass', 'product of mass', 'product of the point masses', 'm1m2', 'm1 m2', 'm1×m2', 'm1xm2', 'm1 x m2', 'multiplied masses', 'masses multiplied', 'mass multiplied by mass', 'mass×mass', 'massxmass'], ['not:inversely proportional to the product']),
 B2=andor(['force', 'attraction', 'attractive'], ['inversely proportional to the square', 'inversely proportional to square', 'inverse square', 'inversely proportional to the distance squared', 'inversely proportional to distance squared', 'inversely proportional to the separation squared', 'inversely proportional to separation squared', 'inversely proportional to r^2', 'inversely proportional to r²', 'proportional to 1/r^2', 'proportional to 1/(r^2)', 'proportional to 1/distance^2', 'proportional to 1/separation^2', '∝1/r^2', '∝ 1/r^2', 'inversely proportional to the square of the distance', 'inversely proportional to the square of the separation', 'inversely proportional to the square of their separation', 'inversely proportional to the square of the distance between'], ['not:inversely proportional to the cube']),
 U='The (gravitational) force between two point masses is directly proportional to the product of their masses and inversely proportional to the square of their separation.',
 V='Newton’s law of gravitation: F ∝ m₁m₂/r², which becomes F = Gm₁m₂/r² with the gravitational constant G.'))
parts.append(dict(pi=1, type='conceptual',    # MS 2(b): any two points from four  (B x4, maxMarks 2)
 K=lab('(b)') + 'One of the basic assumptions of the kinetic theory of gases is that there are no forces exerted between the molecules of the gas except during collisions.<br><br>State two other basic assumptions of the kinetic theory of gases.',
 B=andor(['random'], ['motion', 'movement', 'moving', 'move', 'moves']),
 B2=andor(['negligible', 'insignificant', 'very small', 'tiny', 'much smaller'], ['volume', 'size']),
 B3=andor(['elastic'], ['not:inelastic', 'not:not elastic', 'not:non-elastic', 'not:non elastic', 'not:are not perfectly elastic']),
 B4=andor(['instantaneous', 'negligible time', 'negligible duration', 'negligible length of time', 'zero time', 'time of collision is negligible', 'time of a collision is negligible', 'collision time is negligible', 'duration of collisions is negligible', 'duration of a collision is negligible', 'time of the collisions is negligible', 'collisions take negligible time', 'collision takes negligible time', 'time for a collision is negligible', 'time of collisions is negligible']),
 maxMarks='2',
 U='1. The molecules are in continuous random motion.  2. The molecules have negligible volume compared with the volume of the gas.  (Also credited: the collisions are perfectly elastic; the collisions are instantaneous / of negligible duration.)',
 V='Any two of: continuous random motion; negligible volume of the molecules compared with the volume of the gas; perfectly elastic collisions; collisions of negligible duration.'))
parts.append(dict(pi=2, type='calculation',   # MS 2(c)(i): C1 pV = nRT ; A1 p = 2.01e5 Pa
 K=lab('(c)(i)') + 'Molecules of hydrogen gas each have a mass of 3.34 × 10<sup>−27</sup> kg. Hydrogen may be treated as an ideal gas.<br><br>A balloon contains ${nm} mol of hydrogen gas at a temperature of ${T} K. At this temperature the volume of the gas in the balloon is ${Vp} × 10<sup>−4</sup> m<sup>3</sup>.<br><br>Determine the pressure of the gas.',
 C1=kwv('pV=nRT', 'pv=nrt', 'pV = nRT', 'p=nRT/V', 'p = nRT/V', 'nRT/V', 'nrt/v', 'nRT÷V', 'p=nrt÷v', '${nm}×8.31×${T}', '${nm}x8.31x${T}', '${nm}*8.31*${T}', '8.31×${nm}×${T}', '8.31x${nm}x${T}', '${nm}×${T}×8.31', '${nm}x${T}x8.31'),
 A='${pe}|${pe3}', tolerance='1',
 U='p = nRT / V = (${nm} × 8.31 × ${T}) / (${Vp} × 10⁻⁴) = ${ps} Pa',
 V='Ideal gas equation pV = nRT with R = 8.31 J K⁻¹ mol⁻¹. The volume must be in m³: ${Vp} × 10⁻⁴ m³.'))
parts.append(dict(pi=3, type='calculation',   # MS 2(c)(ii): C1 N = n x NA ; A1 separation = cube root(V / N) = 2.7e-9 m (allow any answer 3e-9 m to 1 s.f.)
 K=lab('(c)(ii)') + 'Estimate the average separation of the hydrogen molecules in the gas.',
 C1=kwv('${nm}×6.02e23', '${nm}x6.02e23', '${nm}*6.02e23', '${nm}×6.02×10^23', '${nm}x6.02x10^23', '${nm}×6.02×10²³', '6.02e23×${nm}', '6.02×10^23×${nm}', '6.02x10^23x${nm}', '${Ns}', 'n×na', 'n x na', 'nna', 'n*na'),
 A='${de1}|${de2}',
 U='number of molecules N = n N_A = ${nm} × 6.02 × 10²³ = ${Ns};  volume per molecule = V / N;  separation = ∛(V / N) = ∛[(${Vp} × 10⁻⁴) / ${Ns}] = ${de2} m (to 1 s.f. ${de1} m)',
 V='Each molecule is taken to have a cube of volume V/N to itself, so the average separation is the cube root of V/N, with N = nN_A. The mark scheme accepts any answer that rounds to the 1 s.f. value.'))
parts.append(dict(pi=4, type='calculation',   # MS 2(d)(i): C1 F = G m^2 / r^2 with r = separation ; A1 1.0e-46 N
 K=lab('(d)(i)') + 'Use your answer in (c)(ii) to calculate the average gravitational force between adjacent molecules in hydrogen gas.',
 C1=kwv('Gm1m2/r²', 'Gm1m2/r^2', 'Gm²/r²', 'Gm^2/r^2', 'f=gm1m2/r^2', 'gmm/r^2', 'gm1m2/r^2', '6.67e-11×(3.34e-27)^2', '6.67e-11x(3.34e-27)^2', '6.67×10^-11×(3.34×10^-27)^2', '6.67x10^-11x(3.34x10^-27)^2', '6.67e-11*(3.34e-27)^2', '6.67e-11×3.34e-27×3.34e-27', '6.67e-11x3.34e-27x3.34e-27', '6.67×10^-11×3.34×10^-27×3.34×10^-27'),
 A='${Fe}|${Fxe}|${F1e}', tolerance='3',
 U='F = G m² / r² = (6.67 × 10⁻¹¹ × (3.34 × 10⁻²⁷)²) / (${ds})² = ${Fs} N   (follow through from (c)(ii))',
 V='Both molecules have mass m = 3.34 × 10⁻²⁷ kg and their separation is the value found in (c)(ii). Follow through from your own (c)(ii).'))
parts.append(dict(pi=5, type='explain',       # MS 2(d)(ii): B1 numerical comparison of F (10^-46 N) with the weight (10^-26 N) leading to the conclusion that the assumption is supported
 K=lab('(d)(ii)') + 'By considering the weight of a molecule, suggest with a reason whether your answer in (d)(i) is consistent with the assumption of the kinetic theory of gases that there are no forces exerted between molecules.',
 B=andor(['${We2}', '${We1}', '1e-26', '1×10^-26', '1x10^-26'], ['smaller', 'less', 'weaker', 'negligible', 'insignificant', 'tiny', 'much'], ['consistent', 'supports', 'supported', 'agrees', 'valid', 'is true', 'can be ignored', 'ignore', 'negligible', 'insignificant', 'no significant', 'does not exert', 'justified'], ['not:inconsistent', 'not:not consistent', 'not:not supported', 'not:does not support', 'not:is not negligible', 'not:not negligible']),
 U='The weight of a molecule = mg = 3.34 × 10⁻²⁷ × 9.81 = ${Ws} N. The gravitational force between molecules (${Fs} N) is about ${rats} times smaller than the weight, so it is negligible: this is consistent with the assumption that there are no forces between molecules (other than in collisions).',
 V='Compare F with the weight of a molecule, mg. A force that is some twenty orders of magnitude smaller than the weight is negligible, so the assumption is supported.'))
ALL += question(LV, '9702_w25_p42_q2', PAPER, 'conceptual', 'Gravitational fields,Thermal physics', P2, G2, 'Gravitation and the kinetic theory of gases', parts)

# =====================================================================================================
# Q3  Thermal equilibrium and a constant volume gas thermometer    MS 3(a) B1 B1 | (b)(i) B1 | (ii) B2 (any two) | (iii) B1 | (iv) C1 C1 A1 = 9
# =====================================================================================================
THERMO = r"""()=>{const W=420,H=330;
const ln=(a,b,c,d,w,col,da)=>'<line x1="'+a+'" y1="'+b+'" x2="'+c+'" y2="'+d+'" stroke="'+(col||'#000')+'" stroke-width="'+(w||1.4)+'"'+(da?' stroke-dasharray="'+da+'"':'')+'/>';
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" style="max-width:'+W+'px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="13">';
s+='<defs><marker id="th" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>';
s+='<circle cx="62" cy="86" r="32" fill="#eef3f8" stroke="#000" stroke-width="1.6"/><text x="62" y="90" text-anchor="middle">gas</text><text x="62" y="140" text-anchor="middle">glass bulb</text>';
s+=ln(94,86,150,86,9,'#9ab')+ln(150,86,150,250,9,'#9ab');
s+=ln(250,96,250,250,9,'#9ab')+'<path d="M150,250 Q200,312 250,250" fill="none" stroke="#9ab" stroke-width="9"/>';
s+=ln(150,150,150,250,5,'#2a7')+ln(250,112,250,250,5,'#2a7')+'<path d="M150,250 Q200,312 250,250" fill="none" stroke="#2a7" stroke-width="5"/>';
s+=ln(138,150,162,150,1.8)+'<text x="128" y="154" text-anchor="end">X</text>';
s+=ln(238,112,262,112,1.8)+'<text x="272" y="116">Y</text>'+ln(162,150,238,150,1,'#000','4,3');
s+=ln(310,112,310,150,1.2)+ln(262,112,316,112,1,'#000','4,3')+ln(316,150,238,150,1,'#000','4,3');
s+='<line x1="306" y1="112" x2="306" y2="150" stroke="#000" stroke-width="1.2" marker-start="url(#th)" marker-end="url(#th)"/><text x="318" y="136">&#916;h</text>';
s+='<text x="250" y="80" text-anchor="middle">vacuum</text>';
s+='<text x="120" y="198" text-anchor="end">fixed glass</text><text x="120" y="213" text-anchor="end">tube</text>';
s+='<text x="276" y="198">movable</text><text x="276" y="213">glass tube</text><text x="200" y="326" text-anchor="middle">rubber tube</text><text x="186" y="236" text-anchor="middle">liquid</text>';
s+='<rect x="340" y="96" width="14" height="160" fill="#fff" stroke="#000"/><text x="347" y="276" text-anchor="middle">scale</text>';
s+='<text x="'+(W-8)+'" y="20" text-anchor="end">not to scale</text></svg>';
return s+'<p style="text-align:center;margin:0 0 10px"><b>Figure 3.1</b></p>';}"""
G3 = G_('pf', 'sf', 'ex', 'us', 'sci', f31=THERMO,
  X='+Xp.toFixed(2)', H0='+h0p.toFixed(2)', Hh='+hp.toFixed(2)', xs='X.toFixed(2)', h0s='H0.toFixed(2)', hs='Hh.toFixed(2)',
  d1='+(Hh-X).toFixed(2)', d2='+(H0-X).toFixed(2)', d1s='d1.toFixed(2)', d2s='d2.toFixed(2)',
  Tk='273*d1/d2', Tks='sf(Tk,3)', th='Tk-273', ths='pf(th,2)', thm='ths.replace(/-/g,"−")')
P3 = {'Xp': [2.00, 3.00], 'h0p': [8.20, 9.20], 'hp': [7.40, 8.10]}
parts = []
parts.append(dict(pi=0, type='definition',    # MS 3(a): B1 same temperature ; B1 no net transfer of thermal energy (between them)
 K=lab('(a)') + 'State what is meant by two objects being in thermal equilibrium.',
 B=kwv('same temperature', 'equal temperature', 'equal temperatures', 'temperatures are equal', 'temperature is the same', 'temperatures are the same', 'at the same temperature', 'have the same temp', 'same temp', 'both at the same temperature'),
 B2=andor(['no net'], ['transfer', 'flow', 'exchange'], ['energy', 'heat', 'thermal']),
 U='The two objects are at the same temperature, so there is no net transfer of thermal energy between them.',
 V='Thermal equilibrium: no net flow of thermal energy between the objects, because they are at the same temperature.'))
parts.append(dict(pi=1, type='explain',       # MS 3(b)(i): density B1
 K=lab('(b)(i)') + 'A constant volume gas thermometer is used to determine the thermodynamic temperature <i>T</i> of a gas in a glass bulb, as shown in Figure 3.1.${f31}The glass bulb is immersed in the environment for which the temperature is to be measured. The height of the movable glass tube is adjusted so that the level of the liquid in the fixed glass tube is at the reference line X. The reference line Y is marked on the side of the movable glass tube, where the level of the liquid is higher than at X because of the pressure of the gas in the bulb. The difference in height Δ<i>h</i> between X and Y is measured with the scale. The thermodynamic temperature <i>T</i> of the gas is directly proportional to the pressure of the gas, and this pressure is directly proportional to Δ<i>h</i>.<br><br>The value of Δ<i>h</i> can be used to calculate the pressure of the gas. In order to do this, the gravitational field strength is used, along with a property of the liquid.<br><br>State the property of the liquid that is used to calculate the pressure.',
 B=kwv('density', 'the density of the liquid', 'liquid density'),
 U='The density of the liquid.',
 V='The pressure due to a column of liquid is Δp = ρgΔh, so the density ρ of the liquid is needed along with g and Δh.'))
parts.append(dict(pi=2, type='explain',       # MS 3(b)(ii): any two of: large response time (cannot measure rapidly changing temperatures) ; requires transfer of energy (changes the temperature of the environment / cannot measure small objects) ; bulky or difficult to set up or read (scale not calibrated / cannot measure solids)
 K=lab('(b)(ii)') + 'Before the measurement of Δ<i>h</i> can be made, the glass bulb needs to reach thermal equilibrium with the environment for which the temperature is to be measured.<br><br>State two disadvantages of using a constant volume gas thermometer to measure temperature.',
 B=kwv('large response time', 'long response time', 'slow response', 'slow to respond', 'slow to reach', 'slow to settle', 'is slow', 'too slow', 'very slow', 'takes a long time', 'take a long time', 'takes long to', 'takes time to reach', 'time to reach equilibrium', 'time to reach thermal equilibrium', 'time to reach the temperature', 'long time to reach', 'cannot measure rapidly changing', 'cannot measure rapid', 'cannot measure quickly changing', 'cannot be used for rapidly changing', 'not suitable for rapidly changing', 'rapidly changing temperature', 'quickly changing temperature', 'fast changing temperature', 'not for rapid'),
 B2=kwv('transfer of energy', 'transfer of thermal energy', 'transfers energy', 'transfers thermal energy', 'transfer energy to', 'change the temperature of the environment', 'changes the temperature of the environment', 'changes the temperature of the object', 'change the temperature of the object', 'changes the temperature of what', 'change the temperature of what', 'alters the temperature of', 'affects the temperature of', 'absorbs energy', 'absorbs thermal energy', 'absorbs heat', 'takes energy from', 'takes thermal energy from', 'small objects', 'small object', 'small sample', 'small volume', 'cannot measure the temperature of small', 'cannot measure small', 'not suitable for small', 'too large for small', 'cools the object', 'heats the object', 'cools the environment', 'heats the environment'),
 B3=kwv('bulky', 'big and', 'large and', 'large apparatus', 'large equipment', 'large size', 'difficult to set up', 'difficult to use', 'difficult to read', 'difficult to take', 'hard to set up', 'hard to use', 'hard to read', 'hard to take', 'not easy to', 'not portable', 'awkward', 'cumbersome', 'heavy', 'takes up a lot of space', 'scale is not calibrated', 'scale not calibrated', 'not calibrated', 'not direct reading', 'not directly read', 'cannot measure the temperature of solid', 'cannot measure solid', 'solid objects', 'cannot be used for solid', 'not suitable for solid', 'complicated', 'complex to set up', 'time consuming to set up', 'many steps'),
 maxMarks='2',
 U='1. It has a large response time (slow to reach thermal equilibrium, so it cannot measure rapidly changing temperatures).  2. It needs a significant transfer of energy to reach equilibrium, so it changes the temperature of the environment (or cannot measure the temperature of a small object).  (Also credited: it is bulky or difficult to set up or to read.)',
 V='Any two of: large response time; requires a significant transfer of energy (so it changes the temperature of what it measures, and cannot be used on small objects); bulky, awkward to set up and to read, scale not calibrated in temperature, cannot be used on solid objects.'))
parts.append(dict(pi=3, type='explain',       # MS 3(b)(iii): substance with large mass OR temperature constant over time OR to calibrate other thermometers  B1
 K=lab('(b)(iii)') + 'Suggest one situation in which a constant volume gas thermometer would be an appropriate type of thermometer to choose for measuring temperature.',
 B=kwv('large mass', 'large object', 'large objects', 'large substance', 'large sample', 'large amount of', 'large volume', 'constant temperature', 'steady temperature', 'temperature that does not change', 'temperature that is constant', 'temperature is constant', 'temperature is not changing', 'temperature not changing', 'temperature remains constant', 'temperature stays constant', 'constant over time', 'does not change with time', 'slowly changing', 'slowly varying', 'calibrate', 'calibrating', 'calibration', 'to calibrate other thermometers', 'calibrate other thermometers', 'calibrating other thermometers'),
 U='To measure the temperature of a substance with a large mass, or a temperature that is constant over time, or to calibrate other thermometers in a laboratory (any one).',
 V='A gas thermometer is accurate but slow, bulky and takes energy from what it measures, so it suits a large body at a steady temperature, or as a standard against which other thermometers are calibrated.'))
parts.append(dict(pi=4, type='calculation',   # MS 3(b)(iv): C1 0 degC = 273 K ; C1 T = 273 x (h - X)/(h0 - X) (= 236 K) ; A1 theta = -37 degC
 K=lab('(b)(iv)') + 'The level of the liquid at X aligns with ${xs} cm on the scale. At 0 °C the level of the liquid at Y aligns with ${h0s} cm. At temperature <i>θ</i> the level of the liquid at Y aligns with ${hs} cm on the scale.<br><br>Determine a value for <i>θ</i> in °C.',
 C1='273|273.15',
 C2=kwv('${Tks}', '${d1s}/${d2s}', '${d1s}÷${d2s}', '${d1s}/ ${d2s}', '(${hs}-${xs})/(${h0s}-${xs})', '(${hs}-${xs})÷(${h0s}-${xs})', '(${hs}−${xs})/(${h0s}−${xs})', '${d1s}x273/${d2s}', '${d1s}×273/${d2s}', '${d1s}*273/${d2s}'),
 A='${ths}', tolerance='1',
 U='T = 273 × (${hs} − ${xs}) / (${h0s} − ${xs}) = 273 × ${d1s} / ${d2s} = ${Tks} K;  θ = ${Tks} − 273 = ${thm} °C',
 V='The pressure (and so the thermodynamic temperature) is proportional to Δh, the height of Y above X. At 0 °C (273 K) the height difference is ${h0s} − ${xs} = ${d2s} cm, and at θ it is ${hs} − ${xs} = ${d1s} cm. So T = 273 × ${d1s}/${d2s}, then subtract 273 to convert to °C.'))
ALL += question(LV, '9702_w25_p42_q3', PAPER, 'conceptual', 'Thermal physics', P3, G3, 'Thermal equilibrium and a constant volume gas thermometer', parts)

# =====================================================================================================
# Q6  Isolated charged sphere: field, potential, capacitance and discharge     MS 6(a) B1 | (b)(i) B1 B1 | (ii) C1 A1 | (iii) C1 A1 | (iv) C1 A1 | (c) C1 A1 = 11
# =====================================================================================================
FL = r"""(kind)=>{const W=300,H=300,cx=150,cy=150,r0=30;
const arrow=(x,y,a)=>{const L=12,w=5,bx=x-L*Math.cos(a),by=y-L*Math.sin(a);return '<polygon points="'+x.toFixed(1)+','+y.toFixed(1)+' '+(bx+w*Math.sin(a)).toFixed(1)+','+(by-w*Math.cos(a)).toFixed(1)+' '+(bx-w*Math.sin(a)).toFixed(1)+','+(by+w*Math.cos(a)).toFixed(1)+'" fill="#000"/>';};
const ln=(a,b,c,d)=>'<line x1="'+a.toFixed(1)+'" y1="'+b.toFixed(1)+'" x2="'+c.toFixed(1)+'" y2="'+d.toFixed(1)+'" stroke="#000" stroke-width="1.6"/>';
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" font-family="Arial,sans-serif" font-size="13"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
if(kind==='par'){for(let y=45;y<=255;y+=42){s+=ln(8,y,292,y)+arrow(292,y,0);}}
if(kind==='ok'||kind==='inw'){for(let i=0;i<8;i++){const a=i*Math.PI/4,c=Math.cos(a),n=Math.sin(a),x2=cx+135*c,y2=cy+135*n;
 s+=ln(cx+r0*c,cy+r0*n,x2,y2);
 if(kind==='ok')s+=arrow(x2,y2,a);else s+=arrow(cx+(r0+1)*c,cy+(r0+1)*n,a+Math.PI);}}
if(kind==='circ'){[52,80,108,136].forEach((r,k)=>{s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+r+'" fill="none" stroke="#000" stroke-width="1.6"/>'+arrow(cx+r,cy,Math.PI/2)+arrow(cx-r,cy,-Math.PI/2);});}
s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+r0+'" fill="#d8d8d8" stroke="#000" stroke-width="2"/><text x="'+cx+'" y="'+(cy+7)+'" text-anchor="middle" font-size="22" font-weight="bold">+</text></svg>';
return s;}"""
G6 = G_('pf', 'sf', 'ex', 'us', 'sci', fl=FL,
  C='Math.round(Cp)', Q='Math.round(Qp)', R='Math.round(Rp)', Qf='Math.round(Qfp)',
  V='Q/C', Vs='pf(V,2)', V3='pf(V,3)', V2n='+Vs',
  r='Q*1e-12/(4*Math.PI*8.85e-12*V)', rs='pf(r,2)', r2n='+rs', r3='pf(r,3)', rb='Q*1e-12/(4*Math.PI*8.85e-12*V2n)', rbs='pf(rb,2)',
  E='Q*1e-12/(4*Math.PI*8.85e-12*r*r)', Es='pf(E,2)', Eb='Q*1e-12/(4*Math.PI*8.85e-12*r2n*r2n)', Ebs='pf(Eb,2)', Ec='V2n/r2n', Ecs='pf(Ec,2)',
  tau='R*1e6*C*1e-12', t='tau*Math.log(Q/Qf)', te='ex(t,1)', te3='ex(t,2)', ts='sci(t,1)', taus='sci(tau,2)', lnr='pf(Math.log(Q/Qf),3)',
  ks="['inw','circ','par']", ci='Math.floor(cip)', opts=optsjs('fl', 'ks', 'ci'), a0='opts[0]', a1='opts[1]', a2='opts[2]', a3='opts[3]')
P6 = {'Cp': [55, 85], 'Qp': [60, 100], 'Rp': [80, 150], 'Qfp': [20, 40], 'cip': [0, 3.99]}
parts = []
parts.append(dict(pi=0, type='definition',    # MS 6(a): force per unit positive charge B1
 K=lab('(a)') + 'Define electric field at a point.',
 B=andor(['force'], ['positive'], ['per unit', 'unit charge', 'unit positive', 'per 1 c', 'per coulomb', 'one coulomb', '1 c ', 'per 1c', 'per charge'], ['not:force per unit mass', 'not:per unit mass']),
 U='The electric field at a point is the force per unit positive charge acting on a small (test) charge placed at that point.',
 V='Electric field strength E = F/q, where F is the force on a small positive test charge q at that point; its direction is the direction of the force on a positive charge.'))
parts.append(dict(pi=1, type='imageChoice',   # MS 6(b)(i): B1 radial lines ; B1 arrows pointing away from the sphere  = 2
 K=lab('(b)(i)') + 'An isolated conducting sphere in a vacuum has a capacitance of ${C} pF. The charge on the sphere is +${Q} pC.<br><br>Which diagram shows the electric field lines outside the sphere due to the charge on the sphere?',
 U='Radial lines, spaced evenly around the sphere, with arrows pointing away from the sphere.',
 V='The sphere is positively charged, so the field lines point away from it. Outside a spherical conductor the field is radial (the same as for a point charge at the centre).',
 **choice('a', 'ci', 2)))
parts.append(dict(pi=2, type='calculation',   # MS 6(b)(ii): C1 C = Q/V ; A1 V = 83/69 = 1.2 V
 K=lab('(b)(ii)') + 'Calculate the electric potential at the surface of the sphere.',
 C1=kwv('C=Q/V', 'c = q/v', 'Q=CV', 'q = cv', 'V=Q/C', 'v = q/c', 'Q/C', 'q÷c', 'q/c', '${Q}/${C}', '${Q} / ${C}', '${Q}÷${C}', '${Q}e-12/${C}e-12', '${Q}×10^-12/${C}×10^-12'),
 A='${Vs}|${V3}', tolerance='1',
 U='V = Q / C = ${Q} / ${C} = ${Vs} V',
 V='The capacitance of an isolated sphere is C = Q/V, so V = Q/C. The picofarad and picocoulomb prefixes cancel.'))
parts.append(dict(pi=3, type='calculation',   # MS 6(b)(iii): C1 V = Q / 4 pi eps0 r ; A1 r = 0.62 m
 K=lab('(b)(iii)') + 'Determine the radius of the sphere.',
 C1=kwv('V=Q/4πε0r', 'v = q/4πε0r', 'v=q/(4πε0r)', 'v = q/(4πε0 r)', 'q/4πε0v', 'q/(4πε0v)', 'q/(4πε0 v)', 'r=q/4πε0v', 'r = q/(4πε0 v)', 'c=4πε0r', 'c = 4πε0r', '4πε0r', '4πε0 r', 'v=kq/r', 'v = kq/r', 'v=q/4pie0r', 'kq/v', 'r=kq/v'),
 A='${rs}|${rbs}|${r3}', tolerance='2',
 U='V = Q / (4πε₀r), so r = Q / (4πε₀V) = (${Q} × 10⁻¹²) / (4π × 8.85 × 10⁻¹² × ${Vs}) = ${rs} m',
 V='For a conducting sphere the potential at its surface is that of a point charge at its centre, V = Q/(4πε₀r). Rearrange for r using Q and the V from (b)(ii). (Equivalently r = C/(4πε₀).)'))
parts.append(dict(pi=4, type='calculation',   # MS 6(b)(iv): C1 E = Q / 4 pi eps0 r^2 ; A1 E = 1.9 N C^-1 (a unit is required)
 K=lab('(b)(iv)') + 'Calculate the electric field strength <i>E</i> at the surface of the sphere. Give a unit with your answer.',
 C1=kwv('E=Q/4πε0r²', 'E=Q/4πε0r^2', 'e = q/4πε0r^2', 'e=q/(4πε0r^2)', 'e = q/(4πε0 r^2)', 'q/4πε0r^2', 'q/(4πε0r^2)', 'q/(4πε0 r^2)', 'e=kq/r^2', 'e = kq/r^2', 'kq/r^2', 'e=q/4pie0r^2'),
 A=andor(['${Es}', '${Ebs}', '${Ecs}'], ['N C^-1', 'N C-1', 'NC^-1', 'NC-1', 'N/C', 'N / C', 'V m^-1', 'V m-1', 'Vm^-1', 'Vm-1', 'V/m', 'V / m', 'newton per coulomb', 'newtons per coulomb', 'volt per metre', 'volts per metre', 'volt per meter', 'volts per meter', 'N per C', 'V per m'], ['not:N m', 'not:J C']), tolerance='2',
 U='E = Q / (4πε₀r²) = (${Q} × 10⁻¹²) / (4π × 8.85 × 10⁻¹² × ${rs}²) = ${Es} N C⁻¹',
 V='The field strength at the surface of the sphere is E = Q/(4πε₀r²) using the radius from (b)(iii). The unit is newton per coulomb (N C⁻¹), equivalently V m⁻¹. Follow through from (b)(iii).'))
parts.append(dict(pi=5, type='calculation',   # MS 6(c): C1 Q = Q0 exp(-t/RC) with substitution ; A1 t = 9.6e-3 s
 K=lab('(c)') + 'The sphere is discharged by connecting it to earth (0 V) through a resistor of resistance ${R} MΩ.<br><br>Calculate the time taken, in s, for the charge on the sphere to fall to ${Qf} pC.',
 C1=kwv('x=x0e^-t/rc', 'q=q0e^-t/rc', 'q = q0 e^(-t/rc)', 'q=q0e^(-t/rc)', 'q=q0exp(-t/rc)', 'q = q0 exp(-t/rc)', 'e^-t/rc', 'e^(-t/rc)', 'e^(-t/(rc))', 'exp(-t/rc)', 'exp(-t/(rc))', 't=rcln', 't = rc ln', 't=-rcln', 't = -rc ln', 'rc ln', 'rcln', 'ln(${Q}/${Qf})', 'ln(${Q}÷${Qf})', 'ln(q0/q)', 'ln(${Qf}/${Q})', 'ln(${Q}/${Qf}', '${R}×10^6×${C}×10^-12', '${R}x10^6x${C}x10^-12', '${R}e6×${C}e-12', '${R}e6x${C}e-12'),
 A='${te}|${te3}', tolerance='1',
 U='Q = Q₀ e^(−t/RC):  ${Qf} = ${Q} exp[−t / (${R} × 10⁶ × ${C} × 10⁻¹²)],  t = RC ln(Q₀/Q) = ${taus} × ln(${Q}/${Qf}) = ${ts} s',
 V='The charge on a discharging capacitor decays as Q = Q₀e^(−t/RC), with RC the product of the resistance and the capacitance of the sphere (${C} pF). Rearrange: t = RC ln(Q₀/Q).'))
ALL += question(LV, '9702_w25_p42_q6', PAPER, 'calculation', 'Electric fields,Capacitance', P6, G6, 'Charged conducting sphere: field, potential and discharge', parts)

# =====================================================================================================
# Q9  Mass defect, fusion energy, luminosity of a star, standard candles     MS 9(a) M1 A1 | (b) C1 C1 C1 A1 | (c)(i) C1 A1 | (ii) C1 A1 | (d) B1 B1 B1 = 13
# =====================================================================================================
G9 = G_('pf', 'sf', 'ex', 'us', 'sci',
  nmo='nmp', du='2*2.013553-4.001505', dus='sf(du,4)', dkg='du*1.66e-27', dkge='ex(dkg,2)', E1='dkg*9.00e16', E1e='ex(E1,2)', E1s='sci(E1,2)',
  Et='nmo*E1*6.02e23', Ete='ex(Et,2)', Ets='sci(Et,2)', Et2='nmo*(+E1.toPrecision(3))*6.02e23', Et2e='ex(Et2,2)',
  Rst='Rp*1e9', rate='rp*1e11', L='rate*9.00e16', Le='ex(L,2)', Ls='sci(L,2)', Ld='+L.toPrecision(3)',
  T='Math.pow(Ld/(4*Math.PI*5.67e-8*Rst*Rst),0.25)', Te='ex(T,2)', Tf='ex(T,3)', Tx='Math.pow(L/(4*Math.PI*5.67e-8*Rst*Rst),0.25)', Txe='ex(Tx,2)', Ts='sci(T,2)')
P9 = {'nmp': [0.50, 3.00], 'Rp': [1.00, 1.80], 'rp': [0.80, 2.00]}
TBL9 = ('<table style="border-collapse:collapse;margin:8px 0"><tr><th style="border:1px solid #000;padding:4px 12px">nuclide</th><th style="border:1px solid #000;padding:4px 12px">nuclide mass / u</th></tr>'
        '<tr><td style="border:1px solid #000;padding:4px 12px"><sup>2</sup><sub>1</sub>H</td><td style="border:1px solid #000;padding:4px 12px">2.013 553</td></tr>'
        '<tr><td style="border:1px solid #000;padding:4px 12px"><sup>4</sup><sub>2</sub>He</td><td style="border:1px solid #000;padding:4px 12px">4.001 505</td></tr></table>'
        '<p style="text-align:center;margin:0 0 10px"><b>Table 9.1</b></p>')
UNITW = ['W', 'watt', 'watts', 'J s^-1', 'J s-1', 'J/s', 'Js^-1', 'Js-1', 'joule per second', 'joules per second']
parts = []
parts.append(dict(pi=0, type='definition',    # MS 9(a): M1 difference between mass of nucleus and mass of (constituent) nucleons ; A1 when nucleons are separated to infinity
 K=lab('(a)') + 'State what is meant by the mass defect of a nucleus.',
 M=andor(['difference', 'less than', 'smaller than', 'lower than', 'deficit', 'minus', 'subtract', 'lost', 'loss'], ['nucleus', 'nuclide'], ['nucleons', 'protons and neutrons', 'neutrons and protons', 'constituent', 'individual', 'separate', 'free']),
 A=kwv('infinity', 'infinite', 'infinitely', 'completely separated', 'completely separate', 'fully separated', 'totally separated', 'separated completely', 'completely apart', 'completely free', 'completely isolated', 'fully isolated', 'very far apart', 'far apart from each other', 'infinite distance', 'infinite separation', 'pulled apart completely', 'completely pulled apart'),
 U='The difference between the mass of a nucleus and the total mass of its (constituent) nucleons when the nucleons are separated to infinity (completely separated).',
 V='The nucleons in a nucleus are bound, so work must be done to separate them. By E = mc² the separated nucleons have more mass than the nucleus; the difference is the mass defect.'))
parts.append(dict(pi=1, type='calculation',   # MS 9(b): C1 delta m = 2 x 2.013553 - 4.001505 ; C1 E = c^2 delta m ; C1 energy per nucleus = 0.025601 x 1.66e-27 x c^2 (= 3.82e-12 J) ; A1 x NA x moles = 2.30e12 J
 K=lab('(b)') + 'The nuclear fusion reaction for the formation of helium-4 from deuterium is represented by<br><sup>2</sup><sub>1</sub>H + <sup>2</sup><sub>1</sub>H → <sup>4</sup><sub>2</sub>He.<br>Table 9.1 shows the masses of the nuclides involved in this reaction.' + TBL9 + 'Calculate the energy released in the formation of ${nmo} mol of helium-4.',
 C1=kwv('0.025601', '0.0256', '4.027106-4.001505', '4.027106−4.001505', '2×2.013553-4.001505', '2x2.013553-4.001505', '2*2.013553-4.001505', '(2×2.013553)-4.001505', '(2x2.013553)-4.001505', '(2*2.013553)-4.001505', '${dkge}', '4.25e-29', '4.25×10^-29', '4.25x10^-29'),
 C2=kwv('E=mc^2', 'E = mc²', 'e=mc2', 'E=Δmc²', 'e=δmc^2', 'e=c^2δm', 'e = c²δm', 'e=c^2δm', 'e=c^2m', 'ΔE=Δmc²', 'δe=δmc^2', 'e=m×c^2', 'e=mxc^2', 'energy=mass×c^2', 'energy = mass × speed of light squared', 'energy=mass x c^2', 'energy=massxc^2'),
 C3='${E1e}',
 A='${Ete}|${Et2e}', tolerance='1',
 U='Δm = (2 × 2.013 553) − 4.001 505 = ${dus} u;  E = Δmc² = ${dus} × 1.66 × 10⁻²⁷ × (3.00 × 10⁸)² = ${E1s} J per helium-4 nucleus;  energy for ${nmo} mol = ${nmo} × 6.02 × 10²³ × ${E1s} = ${Ets} J',
 V='The mass decrease Δm in forming one helium-4 nucleus is converted to energy, E = Δmc², with 1 u = 1.66 × 10⁻²⁷ kg. One mole contains 6.02 × 10²³ nuclei, so multiply by ${nmo} × 6.02 × 10²³.'))
parts.append(dict(pi=2, type='calculation',   # MS 9(c)(i): C1 L = (dm/dt) c^2 ; A1 9.81e27 W (a unit is required)
 K=lab('(c)(i)') + 'A star has a radius of ${Rp} × 10<sup>9</sup> m and loses mass because of nuclear fusion at a rate of ${rp} × 10<sup>11</sup> kg s<sup>−1</sup>. Assume that the power of the radiation emitted by the star is equal to the power released by this process.<br><br>Determine a value for the luminosity of the star. Give a unit with your answer.',
 C1=kwv('L=c^2dm/dt', 'l = c²dm/dt', 'l=c^2×dm/dt', 'l=mc^2/t', 'l = mc²/t', 'p=mc^2/t', 'p = c²δm/δt', 'p=δmc^2/δt', 'e=mc^2', 'e=δmc^2', 'e = mc²', 'l=e/t', 'p=e/t', '${rp}×10^11×(3.00×10^8)^2', '${rp}x10^11x(3.00x10^8)^2', '${rp}e11×(3.00e8)^2', '${rp}e11x(3.00e8)^2', '${rp}×10^11×(3×10^8)^2', '${rp}x10^11x(3x10^8)^2', '${rp}e11×(3e8)^2', '${rp}e11x(3e8)^2', '${rp}e11*(3.00e8)^2', '${rp}×10^11×9×10^16', '${rp}e11×9e16', '${rp}e11x9e16', '${rp}×10^11×9.00×10^16'),
 A=andor(['${Le}', '${Ls}'], UNITW, ['not:kW', 'not:MW', 'not:GW', 'not:kilowatt', 'not:megawatt', 'not:gigawatt', 'not:mW']), tolerance='1',
 U='L = (dm/dt) c² = ${rp} × 10¹¹ × (3.00 × 10⁸)² = ${Ls} W',
 V='All the power comes from the loss of mass: each second the star loses ${rp} × 10¹¹ kg, which releases energy ${rp} × 10¹¹ × c². The unit of power is the watt (J s⁻¹).'))
parts.append(dict(pi=3, type='calculation',   # MS 9(c)(ii): C1 L = 4 pi r^2 sigma T^4 ; A1 T = 9930 K
 K=lab('(c)(ii)') + 'Use your answer in (c)(i) to determine the surface temperature of the star.',
 C1=kwv('L=4πr²σT⁴', 'l=4πr^2σt^4', 'l = 4πr²σt⁴', 'l=4πσr^2t^4', 'l = 4πσr²t⁴', '4πr^2σt^4', '4πσr^2t^4', '4πr^2 σ t^4', 'l=4πr^2sigmat^4', 'l=4pir^2σt^4', 'l=4pir^2sigmat^4', 'l=σ4πr^2t^4', 'l=σat^4', 'l=σ×4πr^2×t^4', 'l=σx4πr^2xt^4', '4π×5.67e-8', '4πx5.67e-8', '4π*5.67e-8', '4×π×5.67e-8', '4xπx5.67e-8', '4π×5.67×10^-8', '4πx5.67x10^-8', 't^4=l/4πr^2σ', 't^4=l/(4πr^2σ)', 't^4=l/(4πσr^2)'),
 A='${Te}|${Tf}|${Txe}', tolerance='1',
 U='L = 4πr²σT⁴, so T⁴ = L / (4π r² σ) = ${Ls} / (4π × (${Rp} × 10⁹)² × 5.67 × 10⁻⁸) and T = ${Ts} K',
 V='Use the Stefan–Boltzmann law with the luminosity from (c)(i) and the radius of the star (${Rp} × 10⁹ m). Take the fourth root at the end. Follow through from (c)(i).'))
parts.append(dict(pi=4, type='explain',       # MS 9(d): B1 standard candles have known luminosity ; B1 radiant flux intensity measured on the Earth ; B1 distance from F = L / (4 pi d^2)
 K=lab('(d)') + 'Explain how cosmologists use standard candles to estimate the distance of a galaxy from the Earth.',
 B=andor(['luminosity', 'power output', 'intrinsic brightness', 'absolute magnitude', 'power of the star', 'power of the candle', 'power emitted'], ['known', 'is known', 'are known', 'we know', 'they know', 'cosmologists know'], ['not:not known', 'not:unknown', 'not:isnt known', 'not:is not known']),
 B2=andor(['flux', 'radiant flux', 'intensity', 'radiation intensity'], ['measure', 'measured', 'measuring', 'detect', 'detected', 'observe', 'observed', 'receive', 'received', 'arriving', 'on earth', 'from earth', 'at earth', 'at the earth', 'telescope']),
 B3=kwv('f=l/4πd^2', 'f = l/4πd²', 'l/4πd^2', 'l/(4πd^2)', 'f=l/(4πd^2)', 'i=l/4πd^2', 'i = l/(4πd^2)', 'i=p/4πd^2', 'p/4πd^2', 'p/(4πd^2)', 'inverse square', 'inverse-square', 'd=sqrt(l/4πf)', 'd = √(l/(4πf))', 'sqrt(l/4πf)', 'sqrt(l/(4πf))', 'd=√(l/4πf)', '√(l/4πf)', '√(l/(4πf))', 'l/4πf', 'l/(4πf)', 'inversely proportional to the square of the distance', 'inversely proportional to the distance squared', 'inversely proportional to distance squared', 'inversely proportional to d^2', 'proportional to 1/d^2', '∝1/d^2', '∝ 1/d^2'),
 U='Standard candles are objects of known luminosity. The radiant flux intensity F received from a standard candle in the galaxy is measured on the Earth, and the distance d is calculated using F = L / (4πd²).',
 V='Because L is known and F is measured, the inverse square law F = L/(4πd²) gives d = √(L/(4πF)).'))
ALL += question(LV, '9702_w25_p42_q9', PAPER, 'calculation', 'Nuclear physics,Cosmology', P9, G9, 'Mass defect, fusion energy and a star’s luminosity', parts)

# =====================================================================================================
# Q10  X-ray attenuation and CT scanning     MS 10(a) B1 | (b)(i) A1 | (ii) C1 C1 A1 | (iii) B1 | (c) B1 B1 B1 = 9
# =====================================================================================================
FIG101 = r"""()=>{const W=500,H=240;
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" style="max-width:'+W+'px;width:100%;background:#fff;display:block;margin:10px 0" font-family="Arial,sans-serif" font-size="13">';
s+='<defs><marker id="xa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>';
const x0=150,x1=390,xq0=240,xq1=240+(240*xQ/xt),yA=64,yB=150;
s+='<rect x="'+x0+'" y="30" width="'+(x1-x0)+'" height="150" fill="#e6e6e6" stroke="#000" stroke-width="1.6"/>';
s+='<rect x="'+xq0+'" y="30" width="'+(xq1-xq0)+'" height="75" fill="#9a9a9a" stroke="#000" stroke-width="1.6"/>';
s+='<line x1="'+x0+'" y1="105" x2="'+x1+'" y2="105" stroke="#000" stroke-dasharray="5,4"/>';
s+='<text x="'+((x0+xq0)/2)+'" y="'+(yA-20)+'" text-anchor="middle">material P</text><text x="'+((xq0+xq1)/2)+'" y="'+(yA-20)+'" text-anchor="middle">material Q</text>';
s+='<line x1="40" y1="'+yA+'" x2="'+(x0-4)+'" y2="'+yA+'" stroke="#000" stroke-width="1.8" marker-end="url(#xa)"/><line x1="40" y1="'+yB+'" x2="'+(x0-4)+'" y2="'+yB+'" stroke="#000" stroke-width="1.8" marker-end="url(#xa)"/>';
s+='<line x1="'+(x1+4)+'" y1="'+yA+'" x2="'+(x1+70)+'" y2="'+yA+'" stroke="#000" stroke-width="1.8" marker-end="url(#xa)"/><line x1="'+(x1+4)+'" y1="'+yB+'" x2="'+(x1+70)+'" y2="'+yB+'" stroke="#000" stroke-width="1.8" marker-end="url(#xa)"/>';
s+='<text x="'+(x1+78)+'" y="'+(yA+5)+'">A</text><text x="'+(x1+78)+'" y="'+(yB+5)+'">B</text>';
s+='<text x="40" y="'+(yA-8)+'">incident X-rays,</text><text x="40" y="'+(yB-8)+'">intensity I<tspan font-size="10" dy="4">0</tspan></text>';
s+='<line x1="'+xq0+'" y1="196" x2="'+xq1+'" y2="196" stroke="#000" marker-start="url(#xa)" marker-end="url(#xa)"/><text x="'+((xq0+xq1)/2)+'" y="214" text-anchor="middle">'+xQs+' cm</text>';
s+='<line x1="'+x0+'" y1="226" x2="'+x1+'" y2="226" stroke="#000" marker-start="url(#xa)" marker-end="url(#xa)"/><text x="'+((x0+x1)/2)+'" y="'+(224)+'" text-anchor="middle" dy="-4" fill="none"></text>';
s+='<text x="'+(x1+4)+'" y="'+(235)+'" font-size="12">total thickness '+xts+' cm</text>';
s+='<text x="'+(W-8)+'" y="18" text-anchor="end">not to scale</text></svg>';
return s+'<p style="text-align:center;margin:0 0 10px"><b>Figure 10.1</b></p>';}"""
G10 = G_('pf', 'sf', 'ex', 'us', 'sci',
  mup='+mupp.toFixed(2)', mus='mup.toFixed(2)', dmu='+dmup.toFixed(2)', muQ='+(mup+dmu).toFixed(2)', xt='+xtp.toFixed(1)', xts='xt.toFixed(1)', xQ='+xQp.toFixed(1)', xQs='xQ.toFixed(1)', xP='+(xt-xQ).toFixed(1)', xPs='xP.toFixed(1)',
  IB='Math.exp(-mup*xt)', IBd='pf(IB,2)', IBn='+IBd', prod='mup*xt', prods='pf(prod,3)',
  IA='Math.exp(-(mup*xP+muQ*xQ))', IAd='pf(IA,2)', IAn='+IAd', eP='mup*xP', ePs='pf(eP,3)', lnA='-Math.log(IAn)', lnAs='pf(lnA,3)',
  muA='(lnA-eP)/xQ', muAs='pf(muA,2)', muA3='pf(muA,3)', rat='IBn/IAn', rats='pf(rat,2)', rat3='pf(rat,3)', ratx='IB/IA', ratxs='pf(ratx,2)', f101=FIG101)
P10 = {'mupp': [0.25, 0.45], 'dmup': [0.30, 0.55], 'xtp': [5.0, 7.0], 'xQp': [1.5, 2.5]}
parts = []
parts.append(dict(pi=0, type='definition',    # MS 10(a): difference in degrees of blackening B1
 K=lab('(a)') + 'State what is meant by contrast in an X-ray image.',
 B=kwv('difference in degrees of blackening', 'difference in degree of blackening', 'difference in the degrees of blackening', 'difference in the degree of blackening', 'difference between degrees of blackening', 'difference between the degrees of blackening', 'difference in blackening', 'difference in the blackening', 'differences in blackening', 'differences in degrees of blackening', 'difference between the blackening', 'difference between blackening', 'blackening difference'),
 U='The difference in the degrees of blackening between adjacent regions of the image.',
 V='Contrast is the difference in degree of blackening between different parts of an X-ray image (for example between bone and soft tissue).'))
parts.append(dict(pi=1, type='calculation',   # MS 10(b)(i): I = I0 exp(-mu x) = I0 exp(-5.8 x 0.35) = 0.13 I0  A1 (show that)
 K=lab('(b)(i)') + 'X-rays of intensity <i>I</i><sub>0</sub> are incident normally on a structure, as shown in Figure 10.1. The structure is made of material P, which has a linear attenuation coefficient of ${mus} cm<sup>−1</sup>, and a region of material Q.${f101}The X-rays emerging from the structure in region A have an intensity of ${IAd}<i>I</i><sub>0</sub>.<br><br>Show that the intensity of the X-rays emerging from region B is ${IBd}<i>I</i><sub>0</sub>.',
 A=andor(['${IBd}'], ['${xts}×${mus}', '${xts}x${mus}', '${xts}*${mus}', '${mus}×${xts}', '${mus}x${xts}', '${mus}*${xts}', '${xts}(${mus})', '${mus}(${xts})', '${xts} × ${mus}', '${prods}', '-${prods}', 'e^-(${xts}', 'exp(-${xts}', 'exp(-(${xts}', 'exp(-(${mus}', 'e^(-${mus}', 'e^-(${mus}', 'e^(-(${mus}']), tolerance='2',
 U='I = I₀ exp(−μx) = I₀ exp(−${xts} × ${mus}) = I₀ exp(−${prods}) = ${IBd} I₀',
 V='Region B contains only material P, of thickness ${xts} cm. Use I = I₀e^(−μx) with μ = ${mus} cm⁻¹ and x = ${xts} cm.'))
parts.append(dict(pi=2, type='calculation',   # MS 10(b)(ii): C1 use of exp{-(0.35 x 3.7)} factor ; C1 0.053 I0 = I0 exp{-[(0.35 x 3.7) + 2.1 mu]} ; A1 mu = 0.78 cm^-1
 K=lab('(b)(ii)') + 'The thickness of material Q along the path of the X-rays in region A is ${xQs} cm.<br><br>Determine the linear attenuation coefficient <i>μ</i> of material Q.',
 C1=kwv('${mus}×${xPs}', '${mus}x${xPs}', '${mus}*${xPs}', '${xPs}×${mus}', '${xPs}x${mus}', '${xPs}*${mus}', '${mus}(${xPs})', 'e^-(${mus}×${xPs}', 'exp(-(${mus}×${xPs}', 'exp(-${mus}×${xPs}', 'exp(-${mus}x${xPs}', 'exp(-(${mus}x${xPs}', 'e^-(${mus}x${xPs}'),
 C2=kwv('ln(${IAd})', 'ln ${IAd}', 'ln(1/${IAd})', '-ln(${IAd})', 'ln(${IAd}', '${IAd}=exp', '${IAd} = exp', '${IAd}=e^', '${IAd} = e^', '${IAd}i0=i0exp', '${IAd}i0=i0e^', '${IAd}i0 = i0 exp', '${IAd}i0 = i0 e^'),
 A='${muAs}|${muA3}', tolerance='2',
 U='${IAd} I₀ = I₀ exp{−[(${mus} × ${xPs}) + ${xQs}μ]}:  ln(1/${IAd}) = ${lnAs} = ${ePs} + ${xQs}μ,  so  μ = ${muAs} cm⁻¹',
 V='In region A the X-rays pass through ${xPs} cm of material P and ${xQs} cm of material Q, so the exponent is the sum μ_P x_P + μ_Q x_Q. Use the transmitted fraction ${IAd} given in the question, then take natural logarithms.'))
parts.append(dict(pi=3, type='explain',       # MS 10(b)(iii): factor of only 2.5 between the (detected) intensities (so not good contrast)  B1
 K=lab('(b)(iii)') + 'Use the information in (b)(i) to suggest why the X-rays emerging from the structure form an image that has poor contrast.',
 B=andor(['${rats}', '${rat3}', '${ratxs}'], ['only', 'small', 'similar', 'close', 'low', 'little', 'slight', 'not much', 'not very', 'not a large', 'poor', 'narrow', 'less'], ['not:high contrast', 'not:large difference', 'not:big difference', 'not:very different', 'not:large factor', 'not:big factor']),
 U='The intensities emerging from regions A and B differ by a factor of only ${rats} (${IBd} I₀ compared with ${IAd} I₀), so the difference in blackening is small and the contrast is poor.',
 V='Contrast depends on the ratio of the transmitted intensities. The ratio ${IBd} / ${IAd} = ${rats} is small, so the two regions are blackened to similar degrees.'))
parts.append(dict(pi=4, type='explain',       # MS 10(c): B1 (structure) scanned in thin sections ; B1 many scans of each section from different angles ; B1 repeated for all sections and data compiled to form a 3D image
 K=lab('(c)') + 'Explain how X-rays are used in computed tomography (CT) scanning to produce a three-dimensional image of an internal structure.',
 B=kwv('section', 'slice', 'layer', 'cross-section', 'cross section', 'thin slice', 'thin section', 'thin layer'),
 B2=kwv('different angles', 'many angles', 'various angles', 'multiple angles', 'several angles', 'all angles', 'a number of angles', 'angles around', 'different directions', 'many directions', 'various directions', 'multiple directions', 'different positions around', 'rotates around', 'rotated around', 'rotating around', 'rotates round', 'rotating round', 'different views', 'many views', 'from different angle', 'from many angle', 'from every angle', 'from all around'),
 B3=andor(['repeat', 'repeated', 'repeats', 'repeating', 'each section', 'each slice', 'every section', 'every slice', 'all sections', 'all slices', 'all the sections', 'all the slices', 'other sections', 'other slices', 'further sections', 'further slices', 'next section', 'next slice', 'successive sections', 'successive slices', 'all of the sections', 'all of the slices', 'each layer', 'every layer', 'all layers', 'all the layers'], ['compile', 'compiled', 'combine', 'combined', 'combines', 'stack', 'stacked', 'build up', 'built up', 'builds up', 'assembled', 'assemble', 'put together', '3d', '3-d', 'three-dimensional', 'three dimensional', 'computer', 'joined', 'together', 'reconstruct', 'processed', 'collated', 'collate', 'merged', 'added together', 'summed']),
 U='The structure is scanned in thin sections (slices). Many X-ray scans of each section are taken from different angles. The scanning is repeated for all the sections and a computer compiles the data to form a three-dimensional image.',
 V='A narrow beam of X-rays is rotated around the patient, so each slice is imaged from many directions and detectors measure the transmitted intensity. A computer combines the data from every slice into a 3D image.'))
ALL += question(LV, '9702_w25_p42_q10', PAPER, 'explain', 'Medical physics', P10, G10, 'X-ray attenuation and CT scanning', parts)

# =====================================================================================================
# Q5  Simple harmonic motion and damping of a steel ball on a string     MS 5(a)(i) B1 B1 | (ii) C1 C1 A1 | (b)(i) B1 B1 | (ii) B1 B1 B1 = 10
# =====================================================================================================
XT = r"""(kind)=>{const W=320,H=260,L=52,R=14,T=14,B=40,pw=W-L-R,ph=H-T-B,Y=ym;
const sx=u=>L+pw*u/2,sy=v=>T+ph/2-(ph/2)*v/Y;
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" font-family="Arial,sans-serif" font-size="12"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
for(let v=-Y;v<=Y+1e-9;v+=0.5){s+='<line x1="'+L+'" y1="'+sy(v)+'" x2="'+(L+pw)+'" y2="'+sy(v)+'" stroke="#ddd"/><text x="'+(L-6)+'" y="'+(sy(v)+4)+'" text-anchor="end">'+(Math.abs(v)<1e-9?'0':v.toFixed(1).replace('-','−'))+'</text>';}
[[0,'0'],[0.5,''],[1,'T'],[1.5,''],[2,'2T']].forEach(a=>{s+='<line x1="'+sx(a[0])+'" y1="'+T+'" x2="'+sx(a[0])+'" y2="'+(T+ph)+'" stroke="#ddd"/><text x="'+sx(a[0])+'" y="'+(T+ph+16)+'" text-anchor="middle">'+a[1]+'</text>';});
s+='<line x1="'+L+'" y1="'+T+'" x2="'+L+'" y2="'+(T+ph)+'" stroke="#000" stroke-width="1.4"/><line x1="'+L+'" y1="'+sy(0)+'" x2="'+(L+pw)+'" y2="'+sy(0)+'" stroke="#000" stroke-width="1.4"/>';
s+='<text x="'+(L+pw/2)+'" y="'+(H-6)+'" text-anchor="middle">t</text><text transform="translate(13,'+(T+ph/2)+') rotate(-90)" text-anchor="middle">x / cm</text>';
const f={ok:u=>x0*Math.exp(-1.96*u),und:u=>x0*Math.cos(2*Math.PI*u),lt:u=>x0*Math.cos(2*Math.PI*u)*Math.exp(-0.7*u),lin:u=>x0*(1-u/2)}[kind];
const pts=[];for(let i=0;i<=200;i++){const u=i/100;pts.push(sx(u).toFixed(1)+','+sy(f(u)).toFixed(1));}
return s+'<polyline fill="none" stroke="#000" stroke-width="2.4" points="'+pts.join(' ')+'"/></svg>';}"""
G5 = G_('pf', 'sf', 'ex', 'us', 'sci', gsvg=GSVG, xt=XT,
  x0r='+x0p.toFixed(1)', a0='Math.round(a0p)', x0='(x0r/a0>0.0955&&x0r/a0<0.1075)?+(x0r+0.3).toFixed(1):x0r', xl='Math.ceil(x0+0.3)', yl='Math.ceil((a0+2)/5)*5', ym='Math.ceil((x0+0.2)/0.5)*0.5',
  om2='a0/x0', om='Math.sqrt(om2)', oms='pf(om,3)', T='2*Math.PI/om', Ts='pf(T,2)', T3='pf(T,3)',
  f52="gsvg({x0:-xl,x1:xl,y0:-yl,y1:yl,mx:0.2,my:1,Mx:1,My:5,xl:'x / cm',yl:'a / cm s⁻²',pts:[[-x0,a0],[x0,-a0]],cap:'Figure 5.2',W:520,H:400})",
  ks="['und','lt','lin']", ci='Math.floor(cip)', opts=optsjs('xt', 'ks', 'ci'), s0='opts[0]', s1='opts[1]', s2='opts[2]', s3='opts[3]')
P5 = {'x0p': [0.8, 1.8], 'a0p': [8, 20], 'cip': [0, 3.99]}
parts = []
parts.append(dict(pi=0, type='explain',       # MS 5(a)(i): B1 straight line through the origin shows a proportional to x ; B1 negative gradient shows a is always opposite in direction to x
 K=lab('(a)(i)') + 'A steel ball on the end of a thin string oscillates with small oscillations. The displacement of the centre of the ball from its equilibrium position is <i>x</i>.<br><br>Figure 5.2 shows the variation with <i>x</i> of the acceleration <i>a</i> of the ball.${f52}Explain how Figure 5.2 shows that the oscillations of the ball are simple harmonic.',
 B=andor(['straight line', 'straight-line', 'linear', 'line is straight'], ['origin', '(0,0)', '(0, 0)', 'through zero', 'through 0', 'through the zero'], ['proportional', '∝', 'directly proportional'], ['not:not a straight line', 'not:not straight', 'not:not linear', 'not:non-linear', 'not:nonlinear', 'not:not proportional', 'not:not directly proportional', 'not:inversely proportional', 'not:isnt a straight', 'not:is not a straight', 'not:does not pass through the origin', 'not:doesnt pass through the origin', 'not:does not go through the origin', 'not:doesnt go through the origin']),
 B2=andor(['negative gradient', 'negative slope', 'gradient is negative', 'slope is negative', 'negative constant', 'minus sign', 'negative sign', 'slopes down', 'sloping down', 'downward slope', 'slopes downward', 'slopes downwards', 'sloping downward', 'decreasing line', 'line decreases'], ['opposite', 'opposed', 'against', 'towards equilibrium', 'towards the equilibrium', 'towards the centre', 'towards the middle', 'towards the origin', 'opposite direction', 'opposite sign', 'always opposite']),
 U='The graph is a straight line through the origin, so the acceleration is proportional to the displacement. The gradient is negative, so the acceleration is always in the opposite direction to the displacement.',
 V='Simple harmonic motion is defined by a ∝ −x: the acceleration is proportional to the displacement and always directed opposite to it, towards the equilibrium position. Both conditions are shown by a straight line through the origin with a negative gradient.'))
parts.append(dict(pi=1, type='calculation',   # MS 5(a)(ii): C1 a0 = omega^2 x0 ; C1 omega = 2 pi / T ; A1 T = 2 pi sqrt(x0/a0) = 1.9 s
 K=lab('(a)(ii)') + 'Determine the period <i>T</i> of the oscillations.',
 C1=kwv('a=ω²x', 'a = ω²x', 'a=-ω^2x', 'a = -ω^2 x', 'a=ω^2x', 'a0=ω^2x0', 'a0 = ω²x0', 'ω^2=a/x', 'ω^2=a0/x0', 'ω² = a0/x0', 'ω^2=${a0}/${x0}', 'ω^2=${a0}÷${x0}', 'ω²=${a0}/${x0}', 'ω=√(a/x)', 'ω=sqrt(a/x)', 'ω=√(a0/x0)', 'ω=sqrt(a0/x0)', 'ω=√(${a0}/${x0})', 'ω=sqrt(${a0}/${x0})', 'a/x=ω^2', 'a0/x0=ω^2', '${a0}/${x0}=ω^2', '${a0}÷${x0}=ω^2', 'gradient=ω^2', 'gradient = ω²'),
 C2=kwv('ω=2π/T', 'ω = 2π/T', 'ω=2π/t', 'ω = 2π/t', 'T=2π/ω', 'T = 2π/ω', 't=2π/ω', 't = 2π/ω', 'ω=2πf', 'ω = 2πf', 'T=2π√(x0/a0)', 'T = 2π√(x0/a0)', 'T=2π√(x/a)', 'T=2π√(${x0}/${a0})', 'T = 2π√(${x0}/${a0})', 'T=2π√(${x0}÷${a0})', 'T=2πsqrt(${x0}/${a0})', 'T = 2π sqrt(${x0}/${a0})', 'T=2π*sqrt(${x0}/${a0})', 'T=2π×√(${x0}/${a0})', '2π√(${x0}/${a0})', '2π/${oms}', '2π÷${oms}', '2π/√(${a0}/${x0})', '2π/sqrt(${a0}/${x0})', '2π/√(${a0}÷${x0})'),
 A='${Ts}|${T3}', tolerance='1',
 U='a₀ = ω²x₀ with the end point of the line (x₀ = ${x0} cm, a₀ = ${a0} cm s⁻²):  ω² = ${a0} / ${x0},  ω = ${oms} rad s⁻¹;  T = 2π / ω = 2π √(${x0} / ${a0}) = ${Ts} s',
 V='Simple harmonic motion has a = −ω²x, so the gradient of the line has magnitude ω². Read a₀ and x₀ from the end of the line, then ω = 2π/T gives T = 2π√(x₀/a₀). The units cm cancel in the ratio.'))
parts.append(dict(pi=2, type='definition',    # MS 5(b)(i): B1 loss of energy of oscillations ; B1 due to resistive force(s)
 K=lab('(b)(i)') + 'At time <i>t</i> = 0, when the displacement of the ball has its maximum value, the ball is immersed in a trough containing thick oil so that the ball is just below the surface of the oil. This results in the subsequent motion of the ball being heavily damped.<br><br>State what is meant by damping.',
 B=kwv('loss of energy', 'energy loss', 'loses energy', 'lost energy', 'energy is lost', 'energy lost', 'energy is dissipated', 'energy dissipated', 'dissipation of energy', 'reduction in energy', 'reduction of energy', 'decrease in energy', 'energy decreases', 'energy is removed', 'removal of energy', 'reduces the energy', 'reduces energy', 'energy of the oscillations is reduced', 'energy is taken', 'energy is transferred to the surroundings', 'energy transferred to the surroundings', 'energy transferred out'),
 B2=kwv('resistive', 'dissipative', 'frictional', 'friction', 'drag', 'air resistance', 'viscous', 'viscosity'),
 U='Damping is the loss of energy of the oscillations because of resistive forces.',
 V='A damped oscillation loses energy (as thermal energy) because resistive forces such as drag or friction do work against the motion, so the amplitude decreases.'))
parts.append(dict(pi=3, type='imageChoice',   # MS 5(b)(ii): B1 starts at x0 at t = 0 ; B1 stays entirely on one side of the t-axis ; B1 curve with magnitude of x and magnitude of gradient continuously decreasing   = 3
 K=lab('(b)(ii)') + 'Which graph shows a possible variation of the displacement <i>x</i> of the ball with time <i>t</i> between <i>t</i> = 0 and <i>t</i> = 2<i>T</i>, where the maximum displacement of the ball at <i>t</i> = 0 is ${x0} cm?',
 U='A curve that starts at x = +${x0} cm at t = 0 and stays above the time axis, with both x and the gradient decreasing in size, approaching zero.',
 V='Heavy damping: the ball does not oscillate. It returns slowly towards the equilibrium position without passing through it, so x stays on one side of zero, falling from ${x0} cm with a gradient that also decreases in magnitude.',
 **choice('s', 'ci', 3)))
ALL += question(LV, '9702_w25_p42_q5', PAPER, 'explain', 'Oscillations', P5, G5, 'Simple harmonic motion and damping', parts)

# =====================================================================================================
# Q7  Alternating voltage and full-wave rectification     MS 7(a)(i) A1 | (ii) A1 | (b) B1 B1 B1 | (c) any three of five (B3)  = 8
# =====================================================================================================
VT7 = r"""(kind)=>{const W=330,H=250,L=52,R=14,T=14,B=40,pw=W-L-R,ph=H-T-B,Y=Yax,Tm=tend;
const sx=t=>L+pw*t/Tm,sy=v=>T+ph/2-(ph/2)*v/Y;
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" font-family="Arial,sans-serif" font-size="12"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
for(let v=-Y;v<=Y+1e-9;v+=Y/2){s+='<line x1="'+L+'" y1="'+sy(v)+'" x2="'+(L+pw)+'" y2="'+sy(v)+'" stroke="#ddd"/><text x="'+(L-6)+'" y="'+(sy(v)+4)+'" text-anchor="end">'+(v<0?'−'+(-v):v)+'</text>';}
for(let i=0;i<=4;i++){const t=Tm*i/4;s+='<line x1="'+sx(t)+'" y1="'+T+'" x2="'+sx(t)+'" y2="'+(T+ph)+'" stroke="#ddd"/><text x="'+sx(t)+'" y="'+(T+ph+16)+'" text-anchor="middle">'+(+t.toFixed(1))+'</text>';}
s+='<line x1="'+L+'" y1="'+T+'" x2="'+L+'" y2="'+(T+ph)+'" stroke="#000" stroke-width="1.4"/><line x1="'+L+'" y1="'+sy(0)+'" x2="'+(L+pw)+'" y2="'+sy(0)+'" stroke="#000" stroke-width="1.4"/>';
s+='<text x="'+(L+pw/2)+'" y="'+(H-6)+'" text-anchor="middle">t / ms</text><text transform="translate(13,'+(T+ph/2)+') rotate(-90)" text-anchor="middle">V / V</text>';
const f={ok:t=>V0*Math.cos(2*Math.PI*t/Tms),sin:t=>V0*Math.sin(2*Math.PI*t/Tms),per:t=>V0*Math.cos(4*Math.PI*t/Tms),rms:t=>V0/Math.SQRT2*Math.cos(2*Math.PI*t/Tms)}[kind];
const pts=[];for(let i=0;i<=400;i++){const t=Tm*i/400;pts.push(sx(t).toFixed(1)+','+sy(f(t)).toFixed(1));}
return s+'<polyline fill="none" stroke="#000" stroke-width="2.4" points="'+pts.join(' ')+'"/></svg>';}"""
def pair(types):
    """types = [(descriptors, values), ...]: AND of (any descriptor) and (any value), with vetoes for a descriptor paired with another type's value"""
    descs = []; vals = []
    for d, v in types:
        descs += [x for x in d if x not in descs]; vals += [x for x in v if x not in vals]
    vet = []
    for i, (di, vi) in enumerate(types):
        for j, (dj, vj) in enumerate(types):
            if i == j: continue
            for d in di:
                if any(d != e and d in e for _, ee in [(0, types[k][0]) for k in range(len(types)) if k != i] for e in ee): continue
                for val in vj:
                    if val in vi: continue
                    for c in ('is', '=', 'of', 'equals'):
                        vet.append('not:' + d + ' ' + c + ' ' + val)
    return andor(descs, vals, vet)
def lst3(*ands):
    """OR of (AND of ORs) as JSON"""
    return json.dumps([[list(g) for g in a] for a in ands], ensure_ascii=False)
G7 = G_('pf', 'sf', 'ex', 'us', 'sci', gsvg=GSVG, vt7=VT7,
  V0='Math.round(V0p)', k='[25,40,50][Math.floor(kp)]', T='2/k', Ts='T.toFixed(3)', Tms='T*1000', Tmss='String(Tms)', tend='2*Tms', tends='String(tend)', f='k/2', fs='String(f)', Yax='Math.ceil((V0+2)/5)*5',
  Vr='V0/Math.SQRT2', Vrs='pf(Vr,2)', Vr3='pf(Vr,3)',
  R='Math.round(Rp)', P0='V0*V0/R', Pm='P0/2', Pms='pf(Pm,2)', P0s='pf(P0,2)', I0='V0/R', I0s='pf(I0,2)', Ir='I0/Math.SQRT2', Irs='pf(Ir,2)',
  To='T/2', Toms='String(To*1000)', Tos='String(To)', fo='2*f', fos='String(fo)', wo='2*Math.PI*fo', wos='pf(wo,3)', wo2='pf(wo,2)',
  ysp='P0<20?5:(P0<60?10:(P0<120?20:50))', ymax='Math.ceil(P0*1.05/ysp)*ysp',
  fpts='(()=>{const a=[];for(let i=0;i<=400;i++){const t=i/400*tend;a.push([t,P0*Math.pow(Math.cos(2*Math.PI*t/Tms),2)]);}return a})()',
  f73="gsvg({x0:0,x1:tend,y0:0,y1:ymax,mx:tend/20,my:ysp/5,Mx:tend/4,My:ysp,xl:'t / ms',yl:'P / W',pts:fpts,cap:'Figure 7.3',W:520,H:380})",
  ks="['sin','per','rms']", ci='Math.floor(cip)', opts=optsjs('vt7', 'ks', 'ci'), g0='opts[0]', g1='opts[1]', g2='opts[2]', g3='opts[3]')
P7 = {'V0p': [12, 30], 'kp': [0, 2.99], 'Rp': [6, 20], 'cip': [0, 3.99]}
parts = []
parts.append(dict(pi=0, type='calculation',   # MS 7(a)(i): T = 2 pi / 40 pi = 0.050 s  A1 (show that)
 K=lab('(a)(i)') + 'An alternating voltage <i>V</i> varies with time <i>t</i> according to<br><i>V</i> = ${V0} cos ${k}π<i>t</i><br>where <i>V</i> is in V and <i>t</i> is in s.<br><br>For this alternating voltage, show that the period is ${Ts} s.',
 A=andor(['${Ts}'], ['2π/${k}π', '2π÷${k}π', '2π/(${k}π)', '(2π)/(${k}π)', '2π / ${k}π', '2π/ ${k}π', '2π/${k} π', '2*π/${k}*π', '2/${k}', '2÷${k}', '1/${fs}', '1÷${fs}', 'f=${fs}', 'f = ${fs}', '2π/${k}pi', '2pi/${k}pi', '2π/(${k}*π)']), tolerance='1',
 U='ω = ${k}π rad s⁻¹ and T = 2π / ω = 2π / (${k}π) = 2 / ${k} = ${Ts} s',
 V='Compare V = V₀ cos ωt with the given equation: ω = ${k}π rad s⁻¹. The period is T = 2π/ω.'))
parts.append(dict(pi=1, type='calculation',   # MS 7(a)(ii): Vrms = V0 / root 2 = 13 V  A1
 K=lab('(a)(ii)') + 'Determine the root-mean-square (r.m.s.) voltage.',
 A='${Vrs}|${Vr3}', tolerance='1',
 U='V_rms = V₀ / √2 = ${V0} / √2 = ${Vrs} V',
 V='For a sinusoidal alternating voltage the r.m.s. value is the peak value divided by √2; here V₀ = ${V0} V.'))
parts.append(dict(pi=2, type='imageChoice',   # MS 7(b): B1 sinusoidal curve of period T from 0 to 2T ; B1 correct phase (maximum at t = 0, T, 2T) ; B1 maximum and minimum voltages V0   = 3
 K=lab('(b)') + 'Which graph shows the variation of <i>V</i> with <i>t</i> for values of <i>t</i> from <i>t</i> = 0 to <i>t</i> = ${tends} ms?',
 U='A cosine curve that starts at its maximum, +${V0} V, at t = 0, with a period of ${Tms} ms (so that it is at +${V0} V again at ${Tms} ms and at ${tends} ms) and a minimum of −${V0} V.',
 V='V = V₀ cos ωt starts at the maximum value V₀ = ${V0} V (not at zero), has period ${Tms} ms and swings between +${V0} V and −${V0} V.',
 **choice('g', 'ci', 3)))
parts.append(dict(pi=3, type='explain',       # MS 7(c): any three of: full-wave rectification ; mean power ; resistance of R ; peak or r.m.s. current in R ; period / frequency / angular frequency of the output
 K=lab('(c)') + 'The alternating voltage is rectified by a rectification circuit to produce an output voltage across a load resistor <i>R</i>.<br><br>Figure 7.3 shows the variation with <i>t</i> of the power <i>P</i> in the load resistor.${f73}State three conclusions that can be drawn from Figure 7.3. The conclusions may be qualitative or quantitative. Use the space for any working.',
 B=kwv('full-wave', 'full wave', 'fullwave', 'both halves', 'both half cycles', 'both half-cycles', 'both half cycle', 'negative half-cycle is inverted', 'negative half cycle is inverted', 'negative half-cycles are inverted', 'negative half cycles are inverted', 'negative half-cycle is flipped', 'negative parts are flipped', 'negative parts are inverted', 'negative part is inverted', 'negative section is inverted', 'negative half is inverted', 'negative half is reversed', 'negative half-cycles are reversed', 'whole cycle is rectified'),
 B2=andor(['mean power', 'average power', 'mean p', 'average p', 'mean value of power', 'mean value of the power', 'average value of power', 'average value of the power', 'power mean', 'power average'], ['${Pms}']),
 B3=andor(['resistance', 'r=', 'r =', 'ohm', 'Ω', 'resistor'], ['${R}']),
 B4=pair([(['peak current', 'maximum current', 'max current', 'i0', 'current amplitude', 'peak value of the current'], ['${I0s}']), (['rms current', 'r.m.s. current', 'r.m.s current', 'root mean square current', 'root-mean-square current', 'irms', 'effective current'], ['${Irs}'])]),
 B5=pair([(['period', 'time period', 'periodic time'], ['${Toms}', '${Tos}']), (['frequency'], ['${fos}']), (['angular frequency', 'ω', 'omega'], ['${wos}', '${wo2}'])]),
 maxMarks='3', tolerance='4',
 U='Any three of: the rectification is full-wave; the mean power is ${Pms} W (half of the peak power ${P0s} W); the resistance of R is ${R} Ω (R = V₀² / P_peak); the peak current in R is ${I0s} A (or the r.m.s. current is ${Irs} A); the period of the output is ${Toms} ms (frequency ${fos} Hz, angular frequency ${wos} rad s⁻¹).',
 V='The power is never negative and has a period of half that of the input, so the rectification is full-wave. The peak power is V₀²/R, so R = V₀²/P_peak; the mean power is half the peak power; I = V/R gives the current; the output frequency is twice the input frequency.'))
ALL += question(LV, '9702_w25_p42_q7', PAPER, 'explain', 'Alternating currents', P7, G7, 'Alternating voltage and rectification', parts)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out42.json'
    write_json(ALL, out, start=2)
    print('rows', len(ALL), 'ids', len({r['id'] for r in ALL}))
