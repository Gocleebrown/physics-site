##v1  A2 9702/43 May/June 2025 (s25) -- built from the real QP + MS. Every number a parameter. Questions built: 1,2,3,8,9,10 (62 of 100 marks).
#   python3 build_s25p43.py out.csv
import json, sys, csv
sys.path.insert(0, '/home/claude/gocleebrown/physics-site/tools/rebuild')
from rowlib import *
import figs_s25 as F

LV = 'A2'; PAPER = '9702_s25_p43'
def lab(s): return '<b>' + s + '</b> '
def dedupe(l): return list(dict.fromkeys(l))
def AO(*groups):
    """AND of ORs as JSON; groups whose items all start with not: are veto groups"""
    out = []
    for g in groups:
        g = dedupe(g)
        for e in g: assert "'" not in e, e
        out.append(g)
    return json.dumps(out, ensure_ascii=False)
def V(*a): return ['not:' + x for x in a]
def prods(*f):
    from itertools import permutations
    out = []
    for p in permutations(f):
        for sep in ('×', 'x', '*'):
            out.append(sep.join(p))
    return out
def dashes(a, b): return [a + d + b for d in ('-', '−', '–')]
CHOICE = dict(answerType='imageChoice', imageOptions='["${o0}","${o1}","${o2}","${o3}"]', correctImageIndex='${ci}')
def choice(marks): d = dict(CHOICE); d['imageChoiceMarks'] = str(marks); return d
def G_(*names, **more):
    g = {n: F.BASE[n] for n in names}
    g.update(more)
    return g
ALL = []
# vetoes commonly needed
NEG_UNIT_LEAK = V('kjkg', 'mjkg', 'gjkg', 'μjkg', 'ujkg')

# ====================================================================== Q1  Satellite in orbit around Mars
G1 = G_('sf', 'ex',
  R='+Rp.toFixed(1)', h1='+h1p.toFixed(1)', h2='+(4*h1).toFixed(1)', r1='+(R+h1).toFixed(1)', r2='+(R+h2).toFixed(1)',
  m='Math.round(mp)', dE='+dEp.toFixed(1)', Gc='6.67e-11',
  M='dE*1e8/(Gc*m*(1/(r1*1e6)-1/(r2*1e6)))', Mm='(M/1e23).toPrecision(2)', Mr='Number(Mm)*1e23', Mk='ex(Mr,1)',
  Rk='ex(R*1e6,1)', r1k='ex(r1*1e6,2).replace(/\\.?0+e/,"e")', r2k='ex(r2*1e6,2).replace(/\\.?0+e/,"e")',
  h1k='ex(h1*1e6,1)', h2k='ex(h2*1e6,1)',
  phi='Gc*Mr/(R*1e6)', phik='"-"+ex(phi,2)', phik1='"-"+ex(phi,1)', phis='"−"+sci(phi,2)' if False else '"-"+ex(phi,2)',
  T='Math.round(Tp)', phit='"−"+ex(phi,2).replace("e","×10^")')
# Mr is printed 2 s.f.; phi uses it (as the mark scheme does)
G1['phik'] = '"-"+ex(phi,2)'
G1['phi2'] = '"-"+ex(phi,1)'
G1['phimag'] = 'ex(phi,2)'
G1.pop('phit'); G1.pop('phis', None)
G1['sci'] = F.BASE['sci']; G1['us'] = F.BASE['us']
G1['phit'] = '"−"+sci(phi,1)'
P1 = {'Rp': [3.0, 3.8], 'h1p': [1.2, 2.0], 'mp': [100, 150], 'dEp': [4.0, 6.0], 'Tp': [22, 30]}
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + 'Define gravitational potential at a point.',
 B=AO(['work done', 'work required', 'work needed', 'work is done', 'work must be done', 'work has to be done', 'work done by', 'work done on', 'amount of work', 'work per'],
      ['per unit mass', 'per kg', 'per mass', '/unit mass', 'each unit mass', 'each kg', 'for unit mass', 'per kilogram', 'per 1 kg', 'per one kg', 'per unit of mass', 'unit mass', 'per m'] if False else
      ['per unit mass', 'per kg', 'per mass', '/unit mass', 'each unit mass', 'each kg', 'for unit mass', 'per kilogram', 'per 1 kg', 'per one kg', 'per unit of mass', 'for each kg', 'for each unit mass', 'for 1 kg', 'for a unit mass', 'for one kg', '/kg', 'of unit mass', 'on unit mass', 'on a unit mass']
      , V('potential energy per unit mass', 'energy per unit mass', 'potential energy per kg', 'work done per unit mass is not', 'not work done per unit mass')),
 B2=AO(['from infinity', 'from an infinite distance', 'from infinite distance', 'from infinite', 'infinity to', 'infinity, to', 'from a point at infinity', 'from far away'],
       ['mass', 'unit', 'kg', 'object', 'body', 'particle'],
       V('from the point to infinity', 'point to infinity', 'to infinity', 'toinfinity', 'not from infinity', 'at infinity is not', 'potential at infinity is')),
 U='The gravitational potential at a point is the work done per unit mass in moving a (small) mass from infinity to that point.',
 V='Gravitational potential φ = work done per unit mass in bringing a small mass from infinity to the point. It is negative because gravity is attractive and the potential at infinity is zero.'))
parts.append(dict(pi=1, type='calculation',
 K=lab('(b)') + 'Mars is a planet that may be considered to be an isolated uniform sphere of radius ${R} × 10<sup>6</sup> m.<br><br>A satellite of mass ${m} kg is in orbit around Mars at a constant height of ${h1} × 10<sup>6</sup> m above the surface of the planet.<br><br>The height of the orbit is increased to ${h2} × 10<sup>6</sup> m above the surface. This increases the gravitational potential energy of the satellite by ${dE} × 10<sup>8</sup> J.<br><br>(i) Show that the mass of Mars is ${Mm} × 10<sup>23</sup> kg.',
 C1=AO(['${r1k}', '${r2k}']),
 C2=AO(['gmm/', 'gmm /', 'gm×${m}', 'gmx${m}', 'gm*${m}', 'g×m×${m}', 'gxmx${m}', 'gm${m}', '6.67e-11'], ['${r1k}', '${r2k}']),
 A=AO(['${Mk}'], ['6.67e-11'], ['${r1k}', '${r2k}']),
 U='6.67 × 10⁻¹¹ × M × ${m} × [(${r1} × 10⁶)⁻¹ − (${r2} × 10⁶)⁻¹] = ${dE} × 10⁸, so M = ${Mm} × 10²³ kg',
 V='The satellite’s distance from the centre of Mars is the radius plus the height: r₁ = ${R} × 10⁶ + ${h1} × 10⁶ = ${r1} × 10⁶ m and r₂ = ${R} × 10⁶ + ${h2} × 10⁶ = ${r2} × 10⁶ m. The gain in potential energy is ΔE = GMm(1/r₁ − 1/r₂). Rearranging gives M = ΔE / [Gm(1/r₁ − 1/r₂)].'))
parts.append(dict(pi=2, type='calculation',
 K=lab('(b)') + '(ii) Calculate the gravitational potential φ at the surface of Mars. Give a unit with your answer.',
 C1=AO(['6.67e-11'], ['${Rk}']),
 A=AO(['${phik}', '${phi2}'], ['jkg-1', 'jkg^-1', 'jkg⁻¹', 'jkg−1', 'jkg–1', 'j/kg', 'jperkg', 'jkg^−1', 'jkg^–1', 'jkg(-1)', 'jkg^(-1)', 'm2s-2', 'm^2s^-2', 'm2s^-2', 'm²s⁻²', 'm2s−2', 'm^2/s^2', 'm2/s2'], NEG_UNIT_LEAK + V('nkg-1', 'nkg^-1', 'n/kg', 'nkg⁻¹')),
 tolerance='2',
 U='φ = −GM/R = −(6.67 × 10⁻¹¹ × ${Mm} × 10²³) / (${R} × 10⁶) = ${phit} J kg⁻¹',
 V='At the surface the distance from the centre is the radius of Mars, R = ${R} × 10⁶ m. φ = −GM/R, using the mass ${Mm} × 10²³ kg from (i). The potential is negative. The unit is J kg⁻¹ (work per unit mass).'))
parts.append(dict(pi=3, type='explain',
 K=lab('(c)') + 'The satellite in (b) is moved to an orbit in which the satellite remains at the same point above the surface of Mars.<br><br>(i) The orbit has a period of ${T} hours.<br>State what can be deduced from this about the rotation of Mars on its axis.',
 B=AO(['${T}'], ['rotat', 'spin', 'turn', 'revolv', 'one day', 'a day', 'its day', 'day'], V('satellite rotates', 'satellite spins', 'satellite takes', 'orbit rotates', 'satellite turns', 'does not rotate', 'doesnt rotate', 'not rotate', 'no rotation')),
 U='Mars rotates once on its axis in about ${T} hours (its rotation period is about ${T} hours).',
 V='The satellite stays above the same point on the surface, so it must travel round Mars with the same period as the rotation of the planet. The rotation period of Mars is therefore about ${T} hours.'))
parts.append(dict(pi=4, type='explain',
 K=lab('(c)') + '(ii) State one other feature of this orbit.',
 B=AO(['equatorial', 'equator', 'in the plane of the equator', 'same direction as the rotation', 'same direction as rotation', 'same direction as mars', 'same direction as the spin', 'same direction as its rotation', 'same direction of rotation', 'same direction as the planet', 'same direction as the mars', 'rotating in the same direction', 'same sense as the rotation', 'same sense as rotation'],
      V('not equatorial', 'not an equatorial', 'not above the equator', 'not over the equator', 'polar orbit', 'opposite direction', 'opposite to the rotation', 'opposite to rotation', 'opposite to mars', 'opposite sense')),
 U='The orbit is equatorial (above the equator), or the satellite moves in the same direction as the rotation of Mars.',
 V='To stay above one point on the surface the satellite must orbit in the plane of the equator and travel in the same direction as the rotation of the planet (either feature earns the mark).'))
ALL += question(LV, '9702_s25_p43_q1', PAPER, 'definition', 'Gravitational fields', P1, G1, 'A satellite in orbit around Mars.', parts)

# ====================================================================== Q2  Helium atom model
G2 = G_('sf', 'ex', 'sci', 'us',
  r='Math.round(rp)', rm='r*1e-12', rk='ex(rm,2).replace(/\\.?0+e/,"e")', r2k='ex(2*rm,2).replace(/\\.?0+e/,"e")',
  e='1.60e-19', eps='8.85e-12', me='9.11e-31',
  F='2*e*e/(4*Math.PI*eps*rm*rm)', Fp='+F.toPrecision(2)', Fk='ex(Fp,1)', Fk2='ex(F,2)',
  v='Math.sqrt(Fp*rm/me)', vk1='ex(v,1)', vk2='ex(v,2)', vs='sci(v,1)',
  T='2*Math.PI*rm/v', Tk1='ex(T,1)', Tk2='ex(T,2)', Ts='sci(T,1)', Fs='sci(Fp,1)',
  rat='0.125', ratk='ex(0.13,1)')
P2 = {'rp': [130, 220]}
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + 'A helium atom may be modelled as a nucleus surrounded by two electrons in diametrically opposite circular orbits, each of radius ${r} pm.<br><br>State Coulomb’s law.',
 B=AO(['proportional', '∝', 'proportion'], ['product', 'q1q2', 'q1×q2', 'q1xq2', 'q1*q2', 'q1 q2', 'q1.q2', 'multiplied', 'qq', 'q×q'],
      V('inversely proportional to the product', 'inversely proportional to product', 'inversely proportional to the charges', 'inversely proportional to charges', 'not proportional', 'product of the masses', 'product of masses', 'product of the mass', 'product of mass')),
 B2=AO(['inversely', 'inverse square', 'inverse-square', '1/r^2', '1/r2', '1/r²', '1/d^2', '1/d2', '1/d²', '1/x^2', '1/x²', 'proportional to 1/', 'inverse'],
       ['square', '^2', '²', 'squared', 'r2', 'd2', '1/r', 'x2'],
       V('directly proportional to the square', 'proportional to the square of the separation and', 'inversely proportional to the separation', 'inverse of the separation')) if False else
       AO(['inversely', 'inverse square', 'inverse-square', '1/r^2', '1/r2', '1/r²', '1/d^2', '1/d2', '1/d²', '1/x^2', '1/x²', 'proportional to 1/', 'inverse'],
       ['square', '^2', '²', 'squared', 'r2', 'd2', 'x2'],
       V('inversely proportional to the separation', 'inversely proportional to separation', 'inversely proportional to the distance', 'inversely proportional to distance', 'directly proportional to the square', 'and proportional to the square', 'and directly proportional to the square', 'but proportional to the square', 'but directly proportional to the square', 'and is proportional to the square', 'and varies as the square', 'proportional to the square of the separation and inversely', 'proportional to the square of the distance and inversely')) ,
 U='The (electric) force between two point charges is directly proportional to the product of the charges and inversely proportional to the square of their separation.',
 V='Coulomb’s law: F ∝ Q₁Q₂ / r² for two point charges, where r is their separation.'))
parts.append(dict(pi=1, type='calculation',
 K=lab('(b)') + '(i) State the charge on the nucleus, in terms of the elementary charge <i>e</i>.',
 A='2', tolerance='',
 U='charge = +2 e',
 V='A helium nucleus has two protons, so its charge is +2e. It balances the two electrons of the neutral atom.'))
parts.append(dict(pi=2, type='calculation',
 K=lab('(b)') + '(ii) Show that the electric force between the nucleus and one of the electrons is ${Fs} N.',
 A=AO(['${Fk}', '${Fk2}'], ['8.85e-12', '8.99e9'], ['${rk}'], ['1.6e-19', '3.2e-19', '2.56e-38', '5.12e-38']),
 U='F = 2 × (1.60 × 10⁻¹⁹)² / [4π × 8.85 × 10⁻¹² × (${r} × 10⁻¹²)²] = ${Fs} N',
 V='The nucleus has charge +2e and the electron has charge −e. Both are treated as point charges separated by the orbit radius ${r} pm = ${r} × 10⁻¹² m. Coulomb’s law: F = (2e)(e) / (4πε₀r²).'))
parts.append(dict(pi=3, type='calculation',
 K=lab('(c)') + 'Assume that the force in (b)(ii) is the only force on the electrons.<br><br>(i) Calculate the speed of the orbiting electrons. Give your answer in m s<sup>−1</sup>.',
 C1=AO(['mv^2/r', 'mv²/r', 'mv2/r', 'mv^2/(r', 'mv²/(r', 'mxv^2/r', 'm×v^2/r', 'm×v²/r', 'mxv²/r', 'mv^2÷r', 'mv²÷r', 'mrω²', 'mrw^2', 'mω²r', 'mw^2r', 'v^2=fr/m', 'v²=fr/m', 'v2=fr/m', 'v=√(fr/m)', 'v=sqrt(fr/m)', 'v=(fr/m)^0.5', 'v=√(f×r/m)', 'v=√(fxr/m)', '9.11e-31']),
 A=AO(['${vk1}', '${vk2}']), tolerance='2',
 U='F = mv²/r so v = √(Fr/m) = √(${Fs} × ${r} × 10⁻¹² / 9.11 × 10⁻³¹) = ${vs} m s⁻¹',
 V='The electrostatic force provides the centripetal force: F = mv²/r. Rearranging, v = √(Fr/m), with F from (b)(ii) (${Fs} N), r = ${r} × 10⁻¹² m and the mass of an electron 9.11 × 10⁻³¹ kg.'))
parts.append(dict(pi=4, type='calculation',
 K=lab('(c)') + '(ii) Calculate the period of the orbit of the electrons.',
 C1=AO(['4π²mr/t²', '4pi^2mr/t^2', '4π²mr/t^2', '4π^2mr/t^2', 'mrω²', 'mrw^2', 'mω²r', 'ω=2π/t', 'w=2pi/t', 'ω=2pi/t', 'v=2πr/t', 'v=2pir/t', '2πr/v', '2pir/v', '2πr/t', '2*pi*r/t', 't=2πr/v', 't=2pir/v', '2π×r/v', '2π×${r}', '2πx${r}', '2pi×${r}', '2pix${r}', '2π*${r}', '2*π*${r}', 't=2π√', 't=2pi√', 't=2π(', 't=2π×√', '2πr/', '2π r/', 'ω=v/r', 'w=v/r', 't=2π/ω', 't=2pi/w']),
 A=AO(['${Tk1}', '${Tk2}']), tolerance='2',
 U='T = 2πr / v = 2π × ${r} × 10⁻¹² / ${vs} = ${Ts} s',
 V='In one period the electron travels once round the orbit, a distance 2πr, at speed v from (c)(i): T = 2πr/v. (Equivalently use F = mrω² with ω = 2π/T.)'))
parts.append(dict(pi=5, type='calculation',
 K=lab('(d)') + 'In practice, the orbit of each electron is affected by the presence of the other electron.<br><br>(i) For the position of one of the electrons, determine the ratio<br><i>electric field strength due to the other electron ÷ electric field strength due to the nucleus</i>.',
 C1=AO(['q/r^2', 'q/r²', 'q/r2', 'q/d²', 'q/d^2', 'kq/r²', 'kq/r^2', 'e∝q/r', 'e∝q/d', 'e proportional to q/r', 'e=q/4πε0r', 'e=q/(4πε0', 'e=kq/r', 'e=q/4pie0r', 'e=q/(4pie0', '3.2e-19', '${r2k}', '2r', '(2r)', '4r²', '4r^2', '4r2']),
 A=AO(['0.13', '0.125', '1/8', '0.1250', '0.12', '0.13']) if False else AO(['0.13', '0.125', '1/8', '0.1250']), tolerance='',
 U='ratio = [1.60 × 10⁻¹⁹ / (2 × ${r} × 10⁻¹²)²] / [3.20 × 10⁻¹⁹ / (${r} × 10⁻¹²)²] = 0.13 (= 1/8)',
 V='The other electron has charge −e and is a distance 2r away (the orbit is a diameter), so its field at the electron is proportional to e/(2r)². The nucleus has charge 2e at distance r, so its field is proportional to 2e/r². The ratio is [e/(4r²)] / [2e/r²] = 1/8 = 0.125.'))
parts.append(dict(pi=6, type='explain',
 K=lab('(d)') + '(ii) Use your answer in (d)(i) to suggest and explain how the orbit of the electron is affected by the presence of the other electron.',
 B=AO(['resultant force', 'net force', 'force', 'attract', 'inward force', 'centripetal'], ['less', 'smaller', 'reduc', 'decreas', 'lower', 'weaker', 'lessen', 'slightly less', 'diminish', 'drops', 'falls'], ['speed', 'velocity', 'period', 'orbit', 'slower', 'slows'],
      V('force is greater', 'force is larger', 'force increases', 'force is bigger', 'force is stronger', 'force would be greater', 'force would increase', 'speed is greater', 'speed is higher', 'speed increases', 'speed would increase', 'speed is faster', 'faster', 'speed would be greater', 'speed would be higher', 'period decreases', 'period is smaller', 'period is shorter', 'period is less', 'period is lower', 'period would decrease', 'period would be shorter', 'period would be smaller', 'period would be less', 'period gets shorter', 'period gets smaller', 'orbit radius decreases', 'force is not less', 'force does not decrease', 'force is not smaller', 'force doesnt decrease', 'speed is not lower', 'speed does not decrease', 'speed is not less', 'speed is not smaller')),
 U='The resultant (attractive) force on the electron is slightly less than the force in (b)(ii), so its speed is lower (the period is greater).',
 V='The other electron repels this electron, so the resultant inward force is slightly smaller (the ratio 0.13 shows the repulsion is about 13% of the nuclear attraction). With a smaller centripetal force the speed is slightly lower, or equivalently the period is slightly greater.'))
ALL += question(LV, '9702_s25_p43_q2', PAPER, 'definition', 'Electric fields', P2, G2, 'A helium atom is modelled as a nucleus with two electrons in circular orbits.', parts)

# ====================================================================== Q3  Specific latent heat
G3 = G_('sf', 'ex',
  c='4.18', L0='335', m1='(()=>{let x=+m1p.toFixed(1);if(x%1===0)x=+(x+0.1).toFixed(1);return x})()', m2='Math.round(m2p)', T2='(()=>{const f=x=>+((m2*c*x-m1*L0)/((m1+m2)*c)).toFixed(1);let t=+T2p.toFixed(1);for(let i=0;i<12;i++){if(t%1===0||f(t)%1===0||Math.abs(t-2*f(t))<1.2)t=+(t+0.7).toFixed(1);else break}return t})()',
  Tf='+((m2*c*T2-m1*L0)/((m1+m2)*c)).toFixed(1)', dT='+(T2-Tf).toFixed(1)',
  L='(m2*c*dT-m1*c*Tf)/m1', L3='Math.round(L)', Lk='String(L3)', Lk1='ex(L,2)', dTk='dT.toFixed(1)', dTs='String(dT)', Q2='m2*c*dT')
P3 = {'m1p': [30, 45], 'm2p': [190, 230], 'T2p': [24, 31]}
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + 'Define specific latent heat.',
 B=AO(['energy', 'heat', 'thermal'], ['per unit mass', 'per kg', 'per mass', 'for unit mass', 'each kg', 'for each kg', '/kg', '/unit mass', 'unit mass', 'per kilogram', 'for 1 kg', 'per 1 kg', 'one kilogram', 'per unit of mass', 'each unit mass', 'for each unit mass'], V('specific heat capacity is', 'temperature rise per unit mass', 'raise the temperature', 'to raise temperature', 'raise its temperature', 'increase the temperature')),
 B2=AO(['change state', 'changes state', 'change of state', 'change phase', 'phase change', 'changing state', 'changing phase', 'change of phase', 'changes phase', 'change the state', 'change its state', 'change the phase', 'change its phase', 'melt', 'boil', 'vaporis', 'freez', 'condens', 'solid to liquid', 'liquid to gas', 'liquid to solid', 'gas to liquid', 'solid to gas', 'gas to solid'],
       ['constant temperature', 'without a change in temperature', 'no temperature change', 'no change in temperature', 'temperature remains constant', 'temperature stays constant', 'same temperature', 'without change in temperature', 'temperature does not change', 'at constant temp', 'without temperature change', 'temperature is constant', 'without any change in temperature', 'temperature doesnt change', 'temperature remains the same', 'temperature stays the same', 'temperature is unchanged', 'without changing temperature', 'without changing the temperature', 'without a temperature change', 'constant temp', 'fixed temperature', 'temperature unchanged', 'no rise in temperature', 'with no temperature change'],
       V('temperature increases', 'temperature rises', 'temperature changes', 'changes the temperature', 'change in temperature of', 'and the temperature changes', 'temperature does change')),
 U='The specific latent heat is the (thermal) energy required per unit mass to change the state of a substance at constant temperature.',
 V='Specific latent heat L = Q/m: the thermal energy needed per unit mass to change the state (melt or boil) without any change in temperature.'))
parts.append(dict(pi=1, type='explain',
 K=lab('(b)') + 'Explain why, for a substance, the specific latent heat of vaporisation is usually greater than the specific latent heat of fusion.',
 B=AO(['greater', 'larger', 'bigger', 'more', 'increase', 'much further', 'further apart', 'farther apart', 'big change', 'large change'], ['volume', 'separation', 'distance apart', 'spacing', 'further apart', 'farther apart', 'apart', 'distance between'],
      V('fusion involves a greater', 'fusion has a greater', 'fusion greater', 'fusion has larger', 'fusion involves a larger', 'smaller change in volume', 'less change in volume', 'smaller increase in separation', 'less increase in separation', 'little change in volume', 'small change in volume', 'no change in volume', 'volume stays', 'volume remains', 'volume decreases', 'separation decreases')),
 M=AO(['more work', 'greater work', 'larger work', 'work done against', 'work against', 'work has to be done', 'work must be done', 'work is done', 'increase in potential energy', 'increase in the potential energy', 'greater increase in potential', 'increases the potential energy', 'potential energy increases', 'potential energy of the molecules increases', 'potential energy of molecules increases', 'more potential energy', 'greater potential energy', 'larger increase in potential', 'bigger increase in potential', 'increase the potential energy', 'increases potential energy', 'more energy is needed to separate', 'more energy to separate', 'more energy to overcome', 'work to separate', 'work to overcome', 'work done to separate', 'work done to overcome', 'work done by the molecules', 'work done by molecules', 'work done on', 'work needs to be done'],
      V('less work', 'no work', 'little work', 'smaller work', 'less potential', 'smaller increase in potential', 'no increase in potential', 'potential energy decreases', 'potential energy does not increase', 'potential energy stays', 'potential energy remains', 'potential energy is unchanged', 'potential energy unchanged')),
 A=AO(['kinetic energy', 'ke ', 'temperature'], ['unchanged', 'constant', 'same', 'does not change', 'not change', 'stays', 'remains', 'no change', 'doesnt change', 'does not increase', 'doesnt increase', 'not increase', 'not changed', 'isnt changed', 'is not changed'], ['more energy', 'more thermal', 'more heat', 'greater energy', 'larger energy', 'extra energy', 'more is needed', 'more is required', 'more needed', 'more required', 'so more', 'therefore more', 'hence more', 'thus more', 'greater thermal', 'larger thermal', 'bigger', 'higher latent', 'greater latent', 'larger latent', 'more latent'],
      V('kinetic energy increases', 'kinetic energy changes', 'kinetic energy decreases', 'temperature increases', 'temperature rises', 'temperature changes', 'kinetic energy is not constant', 'kinetic energy is not the same', 'kinetic energy is not unchanged', 'less energy', 'less thermal', 'less heat')),
 U='For vaporisation there is a much greater increase in the separation of the molecules (greater change in volume). More work has to be done by the molecules to separate them, so the potential energy of the molecules increases more. The kinetic energy of the molecules is unchanged (constant temperature), so more thermal energy is needed.',
 V='Boiling pushes the molecules from close together to widely separated and the substance expands far more than when it melts. So there is a greater change in volume and a greater increase in the separation of the molecules. More work is done against the forces between the molecules (their potential energy increases more). The temperature is constant, so the kinetic energy is unchanged and the extra energy supplied must be larger.'))
parts.append(dict(pi=2, type='calculation',
 K=lab('(c)') + 'An ice cube of mass ${m1} g at temperature 0.0 °C is placed in a beaker containing water of mass ${m2} g at temperature ${T2} °C.<br><br>When all the ice has melted, and all the water in the beaker has reached thermal equilibrium, the final temperature of all the water is ${Tf} °C.<br><br>The specific heat capacity of water is 4.18 J g<sup>−1</sup> °C<sup>−1</sup>.<br><br>The beaker has negligible specific heat capacity and is perfectly insulated from the surroundings.<br><br>Determine a value, to three significant figures, for the specific latent heat of fusion of water. Answer in J g<sup>−1</sup>.',
 C1=AO(['q=mcδθ', 'q=mc∆θ', 'q=mcδt', 'q=mc∆t', 'q=mcΔθ', 'q=mcΔt', 'mcδθ', 'mc∆θ', 'mcδt', 'mc∆t', 'mcΔθ', 'mcΔT', 'mcθ', 'q=mcθ', 'q=mc'], ['q=ml', 'ml', 'm×l', 'mxl', 'm*l', 'l=q/m', 'l=e/m', 'e=ml', 'm l', 'mL']),
 C2=AO(['${dTk}'] + dashes('${T2}', '${Tf}') + ['${T2} - ${Tf}', '(${T2}-${Tf})', '(${T2}−${Tf})']),
 C3=AO(prods('${m2}', '4.18', '${dTk}') + prods('${m2}', '4.18', '${dTs}') + prods('${m1}', '4.18', '${Tf}')),
 A=AO(['${Lk}']), tolerance='',
 U='(${m1} × L) + (${m1} × 4.18 × ${Tf}) = (${m2} × 4.18 × ${dT}), so L = ${L3} J g⁻¹',
 V='Thermal energy lost by the warm water = m c Δθ = ${m2} × 4.18 × (${T2} − ${Tf}) = ${m2} × 4.18 × ${dT}. This energy melts the ice (m L) and then warms the melted ice from 0.0 °C to ${Tf} °C (m c Δθ = ${m1} × 4.18 × ${Tf}). Equating: ${m1} L + ${m1} × 4.18 × ${Tf} = ${m2} × 4.18 × ${dT}.'))
ALL += question(LV, '9702_s25_p43_q3', PAPER, 'definition', 'Thermal physics', P3, G3, 'Specific latent heat of fusion and vaporisation, and mixing ice with warm water.', parts)

# ====================================================================== Q8  Electron and positron
G8 = G_('sf', 'ex', 'sci', 'us',
  h='6.63e-34', me='9.11e-31', c='3.00e8',
  v='vp.toPrecision(2)', vn='Number(v)',
  lam='h/(me*vn*1e7)', lamk='ex(lam,1)', lamk2='ex(lam,2)', lams='sci(lam,2)',
  KE='0.5*me*(vn*1e7)*(vn*1e7)', KEp='+KE.toPrecision(2)', KEk='ex(KEp,1)', KEk2='ex(KE,2)', KEs='sci(KEp,1)',
  mc2='me*c*c', mc2k='ex(mc2,2)', mc2k1='ex(mc2,1)',
  lam2='h*c/(KEp+mc2)', lam2e='h*c/(KE+mc2)', l2k='ex(lam2,2)', l2k2='ex(lam2e,2)', l2s='sci(lam2,2)')
P8 = {'vp': [3.0, 5.5]}
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + 'State what is meant by the de Broglie wavelength.',
 B=AO(['wavelength'], ['moving particle', 'particle', 'moving', 'matter', 'associated with a particle', 'associated with a moving', 'momentum', 'electron', 'object', 'body'], V('photon', 'electromagnetic', 'wavelength of light', 'wavelength of the light', 'light wave')),
 U='The wavelength associated with a moving particle.',
 V='de Broglie suggested that every moving particle has a wave associated with it; its wavelength is λ = h/p, where p = mv is the momentum of the particle.'))
parts.append(dict(pi=1, type='calculation',
 K=lab('(b)') + 'Calculate the de Broglie wavelength of an electron moving at a speed of ${v} × 10<sup>7</sup> m s<sup>−1</sup>.',
 C1=AO(['λ=h/p', 'λ=h/mv', 'λ=h/(mv)', 'h/p', 'h/mv', 'h/(mv)', 'h÷p', 'h÷mv', 'lambda=h/p', 'lambda=h/mv', 'lambda=h/(mv)', '6.63e-34/', '6.63e-34÷', '9.11e-31×', '9.11e-31x', '9.11e-31*', '6.63e-34', '9.11e-31']),
 A=AO(['${lamk}', '${lamk2}']),
 U='λ = h/(mv) = 6.63 × 10⁻³⁴ / (9.11 × 10⁻³¹ × ${v} × 10⁷) = ${lams} m',
 V='The de Broglie wavelength is λ = h/p with momentum p = mv. For an electron m = 9.11 × 10⁻³¹ kg and v = ${v} × 10⁷ m s⁻¹.'))
parts.append(dict(pi=2, type='explain',
 K=lab('(c)') + 'State one similarity and one difference between an electron and a positron.',
 B=AO(['same mass', 'equal mass', 'identical mass', 'same magnitude of charge', 'same charge magnitude', 'equal magnitude of charge', 'same size of charge', 'same amount of charge', 'equal charge magnitude', 'both leptons', 'both are leptons', 'are leptons', 'same rest mass', 'same mass as', 'same magnitude charge', 'same size charge', 'equal size of charge', 'same amount charge', 'same numerical charge', 'same charge in magnitude', 'masses are the same', 'masses are equal', 'mass is the same', 'mass is equal', 'same lepton', 'both lepton', 'same size charge', 'charges have the same magnitude', 'charge has the same magnitude', 'charges are equal in magnitude'],
      V('same charge sign', 'same sign of charge', 'same sign charge', 'same charge and', 'both negative', 'both positive', 'same mass as a proton', 'same mass as proton', 'same mass as the proton', 'different mass', 'masses are different', 'mass is different', 'not the same mass', 'not equal mass', 'not the same magnitude', 'different magnitude')),
 B2=AO(['opposite charge', 'opposite sign', 'opposite in charge', 'oppositely charged', 'electron is negative', 'electron has negative charge', 'electron negative', 'positron is positive', 'positron has positive charge', 'positron positive', 'positron is the antiparticle', 'positron is an antiparticle', 'positron is anti', 'positron is the anti', 'electron is a particle', 'electron is particle', 'different charge', 'charges are opposite', 'charge is opposite', 'charge of opposite sign', 'opposite charges', 'electron is the particle', 'positron is antimatter', 'positron is the antimatter', 'positron is an anti-particle', 'positron is the anti-particle', 'positron is an anti particle', 'electron has a negative', 'positron has a positive', 'electron is negatively', 'positron is positively', 'electron is -', 'electron has -'],
       V('same charge sign', 'same sign of charge', 'same sign charge', 'both negative', 'both positive', 'electron is positive', 'electron has positive charge', 'positron is negative', 'positron has negative charge', 'electron is the antiparticle', 'electron is an antiparticle', 'electron is anti', 'electron is antimatter', 'electron has a positive', 'positron has a negative', 'positron is a particle', 'positron is particle', 'positron is the particle')),
 U='Similarity: same mass (or same magnitude of charge, or both leptons). Difference: the electron has negative charge and the positron has positive charge (or the positron is the antiparticle of the electron).',
 V='An electron and a positron have identical rest mass and charges of the same size, and both are leptons. They differ in the sign of the charge (the electron is negative, the positron positive); the positron is the antiparticle of the electron.',
 maxMarks='2'))
parts.append(dict(pi=3, type='definition',
 K=lab('(d)') + 'An electron moving at a speed of ${v} × 10<sup>7</sup> m s<sup>−1</sup> collides with a positron that is travelling at the same speed in the opposite direction. As a result of the collision, two gamma-ray photons are produced.<br><br>(i) State the name of this type of reaction.',
 B=AO(['annihilat'], V('not annihilat', 'is not annihilat', 'isnt annihilat', 'not an annihilat', 'not pair annihilat', 'pair production', 'pair-production')),
 U='(Pair) annihilation',
 V='A particle and its antiparticle meet and their mass is converted into energy: this is annihilation.'))
parts.append(dict(pi=4, type='explain',
 K=lab('(d)') + '(ii) State what happens to the electron and to the positron.',
 B=AO(['mass'], ['convert', 'becom', 'transform', 'turn', 'chang', 'transferr', 'released as', 'turned'], ['energy'], V('energy is converted into mass', 'energy into mass', 'energy becomes mass', 'energy is converted to mass', 'energy is changed into mass', 'energy is transformed into mass', 'energy to mass', 'mass is not converted', 'mass does not become', 'mass is not changed', 'mass doesnt', 'mass isnt')),
 B2=AO(['photon', 'gamma', 'γ', 'radiation'], ['energy'], ['becom', 'equal', 'give', 'produc', 'conver', 'carr', 'transfer', 'provid', 'is the energy', 'form', 'turn', 'is released as', 'released as', 'chang'], V('energy of the photons is not', 'photons are not', 'photon energy is not', 'energy is not converted to photons', 'no energy')),
 U='Their mass is converted into energy, and (their mass-energy) becomes the energy of the gamma photons.',
 V='The electron and the positron both disappear (annihilate). Their rest mass is converted into energy, which appears as the energy of the two gamma-ray photons produced.',
 maxMarks='2'))
parts.append(dict(pi=5, type='explain',
 K=lab('(d)') + '(iii) Explain why two gamma-ray photons are produced, rather than just one.',
 B=AO(['momentum'], ['opposite', 'different direction', 'back to back', 'back-to-back', 'cancel', 'sum to zero', 'total momentum is zero', 'net momentum', 'zero', 'both directions', 'two directions', 'opposite directions'], V('momentum is not conserved', 'momentum not conserved', 'momentum is not zero', 'momentum isnt conserved', 'energy is not conserved', 'same direction', 'one photon is enough')),
 U='The two photons travel in opposite directions to conserve momentum.',
 V='Before the collision the electron and positron have equal speeds in opposite directions, so the total momentum is zero. After the collision the total momentum must still be zero, which needs two photons moving in opposite directions (a single photon would carry momentum).'))
parts.append(dict(pi=6, type='calculation',
 K=lab('(d)') + '(iv) Show that the kinetic energy of the electron before the collision is ${KEs} J.',
 A=AO(['${KEk}', '${KEk2}'], ['9.11e-31'], ['½', '1/2', '0.5', '/2', '×0.5', 'x0.5', '*0.5', 'half', '÷2'], ['^2', '²', 'v2', 'squared', 'x${v}', '×${v}', '*${v}', ')2'] if False else ['^2', '²', 'v2', 'squared', ')2', ')^2', ')²', 'x v', '×v', 'xv', '*v', 'v×v', 'vxv']),
 U='kinetic energy = ½ × 9.11 × 10⁻³¹ × (${v} × 10⁷)² = ${KEs} J',
 V='The speed ${v} × 10⁷ m s⁻¹ is a small fraction of the speed of light, so the non-relativistic formula can be used: E_K = ½mv² with m = 9.11 × 10⁻³¹ kg.'))
parts.append(dict(pi=7, type='calculation',
 K=lab('(d)') + '(v) Use the information in (d)(iv) to determine, to three significant figures, the wavelength associated with the gamma radiation emitted in the collision.',
 C1=AO(['e=mc^2', 'e=mc²', 'mc^2', 'mc²', 'mc2', 'm×c²', 'mxc²', 'm×c^2', 'mxc^2', '9.11e-31×(3', '9.11e-31x(3', '9.11e-31×c', '9.11e-31xc', '${mc2k}', '${mc2k1}', 'e=mc2']),
 C2=AO(['hc/λ', 'hc/lambda', 'e=hf', 'hf', 'c=fλ', 'c=flambda', 'hc/', 'h c /', 'e=hc', 'λ=hc/e', 'lambda=hc/e', 'λ=hc/(', 'lambda=hc/(', 'λ=h×c/', 'λ=hxc/', '6.63e-34×3', '6.63e-34x3', '6.63e-34*3', '1.99e-25', '1.989e-25']),
 A=AO(['${l2k}', '${l2k2}']), tolerance='',
 U='(${KEs}) + (9.11 × 10⁻³¹ × (3.00 × 10⁸)²) = (6.63 × 10⁻³⁴ × 3.00 × 10⁸) / λ, so λ = ${l2s} m',
 V='Each photon carries the kinetic energy of one particle plus its rest energy: E = E_K + mc². Using E = hf and c = fλ, E = hc/λ. Solving gives λ = hc / (E_K + mc²).'))
ALL += question(LV, '9702_s25_p43_q8', PAPER, 'definition', 'Quantum physics,Nuclear physics', P8, G8, 'De Broglie wavelength, and annihilation of an electron and a positron.', parts)

# ====================================================================== Q9  Radioactive decay
G9 = G_('sf', 'ex', 'plot'.replace('plot', 'sf'),
  PLOT=F.PLOT,
  A0='Math.round(A0p)', rr='+rp.toFixed(2)', A1='Math.round(A0*rr)', tm='+tmp.toFixed(1)',
  lam='Math.log(A0/A1)/tm', lamk='ex(lam,1)', lamk2='ex(lam,2)', lams='+lam.toPrecision(2)',
  lamr='+lam.toPrecision(2)', th='Math.LN2/lam', thr='Math.LN2/lamr', thk='ex(th,1)', thk2='ex(thr,1)', ths='sf(th,2)',
  lnk='ex(Math.log(A0/A1),2)', rk='sf(A1/A0,2)',
  ym='Math.ceil(A0/40)*40',
  mk="(kind)=>{const pts=[];for(let i=0;i<=48;i++){const t=24*i/48;let y;"
     "if(kind==='ok')y=A0*Math.exp(-lam*t);"
     "else if(kind==='lin')y=Math.max(0,A0*(1-(1-A1/A0)*t/tm));"
     "else if(kind==='conc'){const s=(1-A1/A0)/(tm*tm);y=Math.max(0,A0*(1-s*t*t));}"
     "else y=A0*Math.exp(-2.5*lam*t);pts.push([t,y]);}"
     "return PLOT({xm:24,ym:ym,xl:'t / min',yl:'A / Bq',pts:pts});}",
  ks="['lin','conc','fast']", ci='Math.floor(cip)',
  opts="(()=>{const a=[];let j=0;for(let q=0;q<4;q++)a.push(q===ci?mk('ok'):mk(ks[j++]));return a})()",
  o0='opts[0]', o1='opts[1]', o2='opts[2]', o3='opts[3]')
P9 = {'A0p': [150, 220], 'rp': [0.55, 0.80], 'tmp': [6.0, 12.0], 'cip': [0, 3.9]}
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + 'Define activity of a radioactive sample.',
 B=AO(['per unit time', 'per second', 'each second', 'a second', 'per s', 'in unit time', 'every second', 'in one second', 'in 1 s', 'rate of', 'per sec', '/s', 'in a second', 'in each second', 'in every second'], ['disintegrat', 'decay', 'nuclei', 'nuclear', 'atoms that', 'particles'],
      V('probability', 'decay constant', 'half-life', 'halflife', 'half life', 'time for', 'time taken', 'undecayed nuclei per', 'number of undecayed')),
 U='The number of nuclear disintegrations (decays) per unit time.',
 V='Activity A = −dN/dt: the rate at which nuclei of the sample disintegrate. Its SI unit is the becquerel (Bq), one disintegration per second.'))
parts.append(dict(pi=1, type='explain',
 K=lab('(b)') + 'Explain why the variation with time of the activity of a radioactive sample is exponential in nature.',
 B=AO(['activity', 'a ', 'decay rate', 'rate of decay'], ['proportional', '∝', 'directly', 'prop'], ['undecayed', 'number of nuclei', 'number of atoms', 'nuclei present', 'nuclei remaining', 'remaining nuclei', 'radioactive nuclei', 'number of radioactive', 'number of unstable', 'unstable nuclei', 'n'] if False else
      ['undecayed', 'number of nuclei', 'number of atoms', 'nuclei present', 'nuclei remaining', 'remaining nuclei', 'radioactive nuclei', 'number of radioactive', 'number of unstable', 'unstable nuclei', 'number of undecayed'],
      V('inversely', 'inverse', 'not proportional', 'isnt proportional', 'is not proportional', 'not directly proportional', 'proportional to the half-life', 'proportional to half-life', 'proportional to the half life', 'proportional to time', 'proportional to the time', 'proportional to the decay constant', 'proportional to decay constant')),
 B2=AO(['rate of change', 'rate of decrease', 'rate at which the number', 'dn/dt', 'dn/δt', 'dn/∆t', 'δn/δt', '∆n/∆t', '−dn', '-dn', 'change in the number per', 'change in number per', 'decrease in number per', 'decrease in the number per', 'rate of loss', 'rate at which n', 'rate of decay of n', 'rate of decay of the nuclei', 'rate of decay of nuclei', 'gradient of n', 'gradient of the n', 'decay rate of nuclei', 'decrease of n per', 'loss of nuclei per'], ['nuclei', 'number', 'undecayed', 'atoms', 'n'] if False else ['nuclei', 'number', 'undecayed', 'atoms', 'dn'], V('rate of change of activity', 'rate of change of the activity', 'activity is not', 'not the rate of change')),
 B3=AO(['rate of change of n', 'rate of change of the number', 'rate of change of nuclei', 'dn/dt', 'rate of decay of n', 'rate of decrease of n', 'rate of change in n', 'gradient of n', 'gradient of the n', 'rate of change of undecayed', 'rate of change of the undecayed', 'rate of change of number', 'rate of decrease of the number', 'rate of decrease of number', 'dn/δt', 'dn/∆t', 'δn/δt', '∆n/∆t', 'dn dt'], ['proportional', '∝', 'directly proportional', 'prop'], V('inversely', 'not proportional', 'is not proportional', 'isnt proportional', 'not directly proportional')),
 U='The activity is proportional to the number of undecayed nuclei. The activity is also the (negative) rate of change of the number of undecayed nuclei, so N is proportional to the rate of change of N, which gives an exponential variation.',
 V='Each undecayed nucleus has the same constant probability of decaying per unit time, so the activity A is proportional to the number N of undecayed nuclei. Also A = −dN/dt. Therefore dN/dt is proportional to N: the rate of change of a quantity proportional to itself gives an exponential variation.',
 maxMarks='3'))
parts.append(dict(pi=2, type='calculation',
 K=lab('(c)') + 'A sample contains a single radioactive isotope that decays to form a stable isotope.<br><br>The sample has an activity of ${A0} Bq at time <i>t</i> = 0. At a time ${tm} minutes later, the activity is ${A1} Bq.<br><br>(i) Determine the decay constant, in min<sup>−1</sup>, of the radioactive isotope.',
 C1=AO(['${A1}=${A0}e', '${A1}=${A0}exp', '${A0}e^', '${A0}exp', 'a0e^', 'a0exp', 'a=a0e', 'e^-', 'e^−', 'exp(-', 'exp(−', 'ln(${A1}/${A0})', 'ln(${A0}/${A1})', 'ln${A1}/${A0}', 'ln${A0}/${A1}', 'ln(${rk})', 'ln${rk}', '${lnk}', 'ln(${A0}÷${A1})', 'ln(${A1}÷${A0})', 'e-λt', 'e−λt', 'e-λ×', 'e^(-', 'e^(−', 'a=a0', 'e^-λ']),
 A=AO(['${lamk}', '${lamk2}']), tolerance='',
 U='${A1} = ${A0} exp(−λ × ${tm}), so λ = ln(${A0}/${A1}) / ${tm} = ${lams} min⁻¹',
 V='Activity decays exponentially: A = A₀e^(−λt). Substituting A₀ = ${A0} Bq, A = ${A1} Bq and t = ${tm} min gives ${A1}/${A0} = e^(−λ × ${tm}). Take natural logs: λ = ln(${A0}/${A1}) / ${tm}.'))
parts.append(dict(pi=3, type='calculation',
 K=lab('(c)') + '(ii) Use your answer in (c)(i) to determine the half-life, in min, of the radioactive isotope.',
 A=AO(['${thk}', '${thk2}']), tolerance='',
 U='half-life = ln 2 / λ = ln 2 / ${lams} = ${ths} min',
 V='The half-life and the decay constant are related by t½ = ln 2 / λ. Using λ from (c)(i), t½ = 0.693 / λ.'))
parts.append(dict(pi=4, type='explain',
 K=lab('(c)') + '(iii) Which graph shows the variation of the activity <i>A</i> of the sample with time <i>t</i> for values of <i>t</i> between <i>t</i> = 0 and <i>t</i> = 24 min? The activity at <i>t</i> = 0 is ${A0} Bq and at <i>t</i> = ${tm} min it is ${A1} Bq.',
 U='A curve starting at (0, ${A0}) with a negative gradient throughout, passing through (${tm}, ${A1}), whose gradient becomes less steep as t increases.',
 V='The activity decreases exponentially: the curve starts at ${A0} Bq at t = 0, passes through ${A1} Bq at t = ${tm} min, and the negative gradient gets smaller as the activity falls (it passes through ${A0}/2 at the half-life ${ths} min).',
 **choice(3)))
ALL += question(LV, '9702_s25_p43_q9', PAPER, 'definition', 'Nuclear physics', P9, G9, 'Activity and radioactive decay of a sample.', parts)

# ====================================================================== Q10  Hubble
G10 = G_('sf', 'ex', 'sci', 'us',
  c='3.00e8', le='+(lep).toPrecision(3)', zz='zp', lo='+(le*(1+zz)).toPrecision(3)', H0='+H0p.toPrecision(2)',
  dl='lo-le', dlk='ex(dl*1e-7,2)', zk='ex(dl/le,2)', lek='ex(le*1e-7,3)', lok='ex(lo*1e-7,3)',
  v='c*dl/le', vk1='ex(v,1)', vk2='ex(v,2)', vs='sci(v,1)',
  v1='+v.toPrecision(2)', v1s='sci(v1,1)', d1='v1/(H0*1e-18)', d2='v/(H0*1e-18)', dk1='ex(d1,1)', dk2='ex(d2,1)', ds='sci(d1,1)', H0s='H0+" × 10<sup>−18</sup> s<sup>−1</sup>"')
P10 = {'lep': [4.20, 5.20], 'zp': [0.04, 0.08], 'H0p': [2.0, 2.6]}
parts = []
parts.append(dict(pi=0, type='definition',
 K=lab('(a)') + 'State Hubble’s law.',
 M=AO(['speed', 'velocity', 'recession', 'recessional', 'recede', 'receding'], ['proportional', '∝', 'directly', 'prop'], ['distance', 'separation', 'far', 'away'],
      V('inversely', 'inverse', 'wavelength is proportional', 'not proportional', 'is not proportional', 'speed is proportional to the square', 'proportional to the square', 'proportional to distance squared', 'proportional to the distance squared', 'squared', 'square of', '^2', '²', 'square root', 'squareroot')),
 A=AO(['recession', 'recede', 'receding', 'moving away', 'moves away', 'away from', 'speed away', 'move away', 'moving apart'], ['galaxy', 'galaxies', 'star', 'stars'], ['distance', 'from the observer', 'from the earth', 'from earth', 'from us', 'from an observer', 'from the milky way'],
      V('towards', 'toward', 'approach', 'squared', 'square of', '^2', '²', 'inversely', 'inverse')),
 U='The (recession) speed of a galaxy is (directly) proportional to its distance from the observer; the speed is the speed of recession of the galaxy from an observer and the distance is the distance of the galaxy from the observer.',
 V='Hubble’s law: v = H₀d. The speed v with which a distant galaxy recedes from the observer is directly proportional to its distance d from the observer.'))
parts.append(dict(pi=1, type='explain',
 K=lab('(b)') + 'A star in a distant galaxy emits radiation that has a maximum intensity of emission at a wavelength of ${le} × 10<sup>−7</sup> m. Observations of the galaxy made on the Earth detect the maximum intensity of emission from the star at a wavelength of ${lo} × 10<sup>−7</sup> m.<br><br>(i) Explain why the observed wavelength and the emitted wavelength have different values.',
 B=AO(['receding', 'recede', 'recession', 'moving away', 'moves away', 'moving apart', 'away from the earth', 'away from earth', 'away from us', 'away from the observer', 'speed away', 'moves apart'], V('moving towards', 'towards the earth', 'toward the earth', 'towards us', 'approaching', 'not moving away', 'not receding', 'is not moving away', 'isnt moving away', 'moving closer', 'getting closer', 'coming closer')),
 B2=AO(['redshift', 'red shift', 'red-shift', 'red shifted', 'redshifted', 'red-shifted', 'shifted to longer', 'stretched', 'longer wavelength', 'wavelength is increased', 'wavelength increases', 'increase in wavelength', 'wavelength becomes longer', 'wavelength is longer', 'larger wavelength', 'greater wavelength', 'wavelength has increased', 'shifted towards the red', 'shifted to the red', 'shift towards the red', 'shift to the red', 'shifted to a longer', 'wavelength is greater', 'wavelength is larger', 'wavelength gets longer', 'wavelength gets larger', 'wavelength gets greater', 'wavelength is stretched'], V('blueshift', 'blue shift', 'blue-shift', 'blue shifted', 'blueshifted', 'shorter wavelength', 'wavelength decreases', 'wavelength is decreased', 'wavelength is shorter', 'wavelength is smaller', 'smaller wavelength', 'wavelength has decreased', 'wavelength is reduced')),
 U='The galaxy is receding from the Earth, so the observed wavelength is redshifted (longer) from the emitted wavelength.',
 V='The galaxy is moving away from the Earth. Because of this recession the wavelength we observe is longer than the wavelength emitted: it is redshifted (the Doppler shift).'))
parts.append(dict(pi=2, type='calculation',
 K=lab('(b)') + '(ii) Calculate the speed of the star relative to the Earth.',
 C1=AO(['δλ/λ=v/c', '∆λ/λ=v/c', 'Δλ/λ=v/c', 'δλ/λ', '∆λ/λ', 'Δλ/λ', 'dλ/λ', 'v=c∆λ/λ', 'v=cδλ/λ', 'v=cΔλ/λ', 'v/c=', '(${lo}-${le})/${le}', '(${lo}−${le})/${le}', '(${lo}–${le})/${le}', '${dlk}', '${zk}', '${lo}-${le}', '${lo}−${le}', '${lo}–${le}', 'v=c×', 'v=cx', 'v=c*', 'v=(∆λ', 'v=(δλ', 'v=(Δλ', '∆f/f=v/c', 'δf/f=v/c', 'Δf/f=v/c']),
 A=AO(['${vk1}', '${vk2}']), tolerance='',
 U='Δλ/λ = v/c, so v = 3.00 × 10⁸ × (${lo} − ${le}) / ${le} = ${vs} m s⁻¹',
 V='The Doppler redshift formula: Δλ/λ ≈ v/c. The change in wavelength is ${lo} − ${le} = ${dl} (× 10⁻⁷ m) and the emitted wavelength is ${le} × 10⁻⁷ m, so v = c × Δλ/λ.'))
parts.append(dict(pi=3, type='explain',
 K=lab('(b)') + '(iii) The wavelength of maximum intensity of emission is used to determine a value for the surface temperature of the star.<br><br>Explain how the temperature determined using the observed wavelength compares with the true value of temperature determined using the emitted wavelength.',
 B=AO(['wavelength', 'λ', 'lambda', 'λmax', 'peak', 'maximum intensity'], ['inversely proportional', 'inverse', '∝1/t', 'proportional to 1/t', '1/t', 'constant', 'wien', 'λt', 'lambdat', 'wavelength×temperature', 'product of wavelength and temperature', 'wavelength x temperature', 'λ×t', 'λxt', 'λ*t', 'inversely related'], V('directly proportional', 'wavelength is proportional to temperature', 'wavelength is directly proportional', 'λ is proportional to t', 'λ∝t', 'proportional to temperature')),
 B2=AO(['temperature', 'temp'], ['too low', 'lower', 'smaller', 'less', 'underestimat', 'too small', 'would be lower', 'is lower', 'low', 'cooler', 'decrease', 'reduced', 'under'], V('temperature is too high', 'temperature too high', 'temperature is higher', 'temperature would be higher', 'temperature is greater', 'temperature higher', 'temperature is overestimated', 'overestimat', 'temperature would be too high', 'temperature will be too high', 'temperature will be higher', 'temperature is bigger', 'temperature is larger', 'temperature would be greater', 'temperature would be larger', 'temperature is not lower', 'temperature is not too low', 'temperature would not be lower', 'temperature is the same', 'temperature is unchanged', 'temperature stays the same', 'temperature remains the same', 'no difference', 'no change')),
 U='The wavelength of maximum intensity is inversely proportional to the (thermodynamic) temperature. The observed wavelength is too high (redshifted), so the temperature determined from it is too low.',
 V='Wien’s displacement law: λ_max ∝ 1/T. The observed wavelength is longer than the emitted wavelength because of the redshift, so the temperature calculated from the observed wavelength is lower than the true temperature.',
 maxMarks='2'))
parts.append(dict(pi=4, type='calculation',
 K=lab('(c)') + 'A value for the Hubble constant is ${H0s}.<br><br>Use your answer in (b)(ii) to determine the distance of the star in (b) from the Earth.',
 C1=AO(['v=h0d', 'v=h0×d', 'v=h0xd', 'd=v/h0', 'h0=v/d', 'v/h0', 'v÷h0', 'h0d', 'h0×d', 'h0*d', 'd=v/(h0', 'v=h0*d', 'v = h0 d', 'h0xd', 'v=hd', 'v=h×d', 'v=hxd', 'd=v/h', 'd=v÷h', 'd=speed/', 'd=velocity/']),
 A=AO(['${dk1}', '${dk2}']), tolerance='',
 U='d = v / H₀ = ${v1s} / (${H0} × 10⁻¹⁸) = ${ds} m',
 V='Hubble’s law: v = H₀d, so the distance is d = v / H₀, using the speed from (b)(ii).'))
ALL += question(LV, '9702_s25_p43_q10', PAPER, 'definition', 'Cosmology', P10, G10, 'Redshift and Hubble’s law for a distant star.', parts)

# ---------------------------------------------------------------- write CSV
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/s25p43/new.csv'
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(HDR)
    for r in ALL: w.writerow([r[h] for h in HDR])
json.dump(ALL, open(out.replace('.csv', '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(ALL), 'rows ->', out)
