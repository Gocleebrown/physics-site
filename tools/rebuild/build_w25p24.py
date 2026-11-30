##v1  AS 9702/24 Oct/Nov 2025 (w25) -- unattended dry run, built from the real QP + MS (not the model answer).
#   python3 build_w25p24.py out.json      (rows for the questions that fit; Q2 is held, see WORK_ORDER)
#   Every keyword comes from a mark-scheme line (MS ref in the comment above each part). Nothing here is copied from the CIE images.
import json, sys
sys.path.insert(0, '.')
from rowlib import *
from jshelpers import GSVG

LV = 'AS'; PAPER = '9702_w25_p24'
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
    return "(()=>{const a=[];let j=0;for(let q=0;q<4;q++)a.push(q===%s?%s('ok'):%s(%s[j++]));return a})()" % (ci, mk, mk, ks)

ALL = []

# =====================================================================================================
# Q1  Projectile: components, graphs, momentum        MS 1(a)(i) A1 A1 | (ii) A1 | (iii) B1 | (iv) B1 B1 B1 | (b)(i) B1 | (ii) C1 A1 | (iii) A1  = 11
# =====================================================================================================
# velocity-time sketch for the four-picture answers.  o = {Y: axis half-range, T: end time, pts: [[t,v],...]}
VT = r"""(o)=>{const W=300,H=250,L=54,R=14,T=14,B=40,pw=W-L-R,ph=H-T-B,Y=o.Y,Tm=o.T;
const sx=t=>L+pw*t/Tm,sy=v=>T+ph/2-(ph/2)*v/Y;
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" font-family="Arial,sans-serif" font-size="12"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
for(let v=-Y;v<=Y;v+=10){s+='<line x1="'+L+'" y1="'+sy(v)+'" x2="'+(L+pw)+'" y2="'+sy(v)+'" stroke="#ddd"/><text x="'+(L-6)+'" y="'+(sy(v)+4)+'" text-anchor="end">'+v+'</text>';}
for(let i=0;i<=4;i++){const t=Tm*i/4;s+='<line x1="'+sx(t)+'" y1="'+T+'" x2="'+sx(t)+'" y2="'+(T+ph)+'" stroke="#ddd"/><text x="'+sx(t)+'" y="'+(T+ph+15)+'" text-anchor="middle">'+(+t.toFixed(2))+'</text>';}
s+='<line x1="'+L+'" y1="'+T+'" x2="'+L+'" y2="'+(T+ph)+'" stroke="#000" stroke-width="1.4"/><line x1="'+L+'" y1="'+sy(0)+'" x2="'+(L+pw)+'" y2="'+sy(0)+'" stroke="#000" stroke-width="1.4"/>';
s+='<text x="'+(L+pw/2)+'" y="'+(H-6)+'" text-anchor="middle">t / s</text><text transform="translate(12,'+(T+ph/2)+') rotate(-90)" text-anchor="middle">velocity / m s<tspan dy="-4" font-size="9">−1</tspan></text>';
s+='<polyline fill="none" stroke="#000" stroke-width="2.4" points="'+o.pts.map(p=>sx(p[0]).toFixed(1)+','+sy(p[1]).toFixed(1)).join(' ')+'"/></svg>';
return s;}"""
# kinds for part (a)(iii) (v_H): ok, neg, lvl, slope ; part (a)(iv) (v_V): ok, dec0, up, par
VKIND = r"""(p,k0)=>{const k=p+'_'+k0;const par=[];for(let i=0;i<=40;i++){const u=i/40;par.push([Tf*u,vV*4*u*(1-u)]);}
const m={H_ok:[[0,vH],[Tf,vH]],H_neg:[[0,-vH],[Tf,-vH]],H_lvl:[[0,vV],[Tf,vV]],H_slope:[[0,vH],[Tf,0]],
V_ok:[[0,vV],[Tf,-vV]],V_dec0:[[0,vV],[Tf,0]],V_up:[[0,-vV],[Tf,vV]],V_par:par};
return vt({Y:Yax,T:Tf,pts:m[k]});}"""
G1 = G_('pf', 'sf', 'ex', 'us', 'sci', vt=VT,
  v='Math.round(vp)', th='Math.round(thp)', vH='v*Math.cos(th*Math.PI/180)', vV='v*Math.sin(th*Math.PI/180)',
  vHs='pf(vH,2)', vVs='pf(vV,2)', tt='Math.round(vV/9.81*10)/10', tts='tt.toFixed(1)', Tf='2*tt', Tfs='Tf.toFixed(1)',
  Yax='Math.ceil(Math.max(vH,vV)/10)*10',
  m='+mp.toFixed(2)', Dp='2*m*vV', Dps='pf(Dp,2)', Dpn='+Dp.toPrecision(2)',
  F='Dpn/Tf', Fs='pf(F,2)', Fd='pf(F,3)', m1='Dpn/(2*vV)', m2='F/9.81', m1s='pf(m1,2)', m2s='pf(m2,2)',
  vk='VKIND', ci1='Math.floor(cip1)', ci2='Math.floor(cip2)')
# vk must be built from vt, so define it as a real function string
G1['vk'] = VKIND
G1['vkH'] = "(k)=>vk('H',k)"; G1['vkV'] = "(k)=>vk('V',k)"
G1['kH'] = "['neg','lvl','slope']"; G1['kV'] = "['dec0','up','par']"
G1['oH'] = optsjs('vkH', 'kH', 'ci1'); G1['oV'] = optsjs('vkV', 'kV', 'ci2')
G1['h0'] = 'oH[0]'; G1['h1'] = 'oH[1]'; G1['h2'] = 'oH[2]'; G1['h3'] = 'oH[3]'
G1['w0'] = 'oV[0]'; G1['w1'] = 'oV[1]'; G1['w2'] = 'oV[2]'; G1['w3'] = 'oV[3]'
P1 = {'vp': [26, 34], 'thp': [28, 40], 'mp': [0.50, 0.80], 'cip1': [0, 3.99], 'cip2': [0, 3.99]}
parts = []
parts.append(dict(pi=0, type='calculation',   # MS 1(a)(i): vH = v cos(theta) A1 ; vV = v sin(theta) A1
 K=lab('(a)(i)') + 'A child kicks a ball so that it leaves horizontal ground with a velocity of ${v} m s<sup>−1</sup> at an angle of ${th}° to the horizontal. Air resistance is negligible. The ball leaves the ground at time <i>t</i> = 0.<br><br>Calculate the horizontal component <i>v</i><sub>H</sub> and the vertical component <i>v</i><sub>V</sub> of the velocity of the ball immediately after it has left the ground.',
 A='${vHs}', B='${vVs}',
 U='v_H = ${v} cos ${th}° = ${vHs} m s⁻¹;  v_V = ${v} sin ${th}° = ${vVs} m s⁻¹',
 V='Resolve the velocity: horizontal component = v cosθ, vertical component = v sinθ.'))
parts.append(dict(pi=1, type='calculation',   # MS 1(a)(ii): time = 16/9.81 = 1.6 s  A1
 K=lab('(a)(ii)') + 'Show that the ball reaches its maximum height at time <i>t</i> = ${tts} s.',
 A=andor(['${tts}'], ['9.81', '9.8', 'v=u+at', 'v = u + at', 'vv/g', '/g', '÷g', '0=vsin', 'vsinθ/g', 'v sin θ / g']), tolerance='3',
 U='At the maximum height the vertical velocity is zero: 0 = v_V − g t, so t = v_V / g = ${vVs} / 9.81 = ${tts} s',
 V='At maximum height v_V = 0. Use v = u + at with u = v_V (from (a)(i)) and a = −g = −9.81 m s⁻²: t = v_V / 9.81.'))
parts.append(dict(pi=2, type='imageChoice',   # MS 1(a)(iii): horizontal straight line at vH from 0 to T  B1
 K=lab('(a)(iii)') + 'Which graph shows the variation of <i>v</i><sub>H</sub> with time <i>t</i> between <i>t</i> = 0 and <i>t</i> = ${Tfs} s?',
 U='A horizontal straight line at v = ${vHs} m s⁻¹ from t = 0 to t = ${Tfs} s.',
 V='There is no horizontal force (air resistance is negligible), so the horizontal velocity stays constant at ${vHs} m s⁻¹.',
 **choice('h', 'ci1', 1)))
parts.append(dict(pi=3, type='imageChoice',   # MS 1(a)(iv): B1 diagonal line from +vV crossing the axis; B1 starts at vV and ends at -vV; B1 passes through 0 at T/2   = 3
 K=lab('(a)(iv)') + 'Assume that velocity in the upward direction is positive. Which graph shows the variation of <i>v</i><sub>V</sub> with time <i>t</i> between <i>t</i> = 0 and <i>t</i> = ${Tfs} s?',
 U='A straight line starting at +${vVs} m s⁻¹, crossing the time axis at t = ${tts} s and ending at −${vVs} m s⁻¹ at t = ${Tfs} s.',
 V='The vertical acceleration is constant (−g), so the graph is a straight line sloping down. It starts at +${vVs} m s⁻¹, is zero at the top of the flight (t = ${tts} s) and ends at −${vVs} m s⁻¹ when the ball lands.',
 **choice('w', 'ci2', 3)))
parts.append(dict(pi=4, type='definition',    # MS 1(b)(i): product of mass and velocity B1
 K=lab('(b)(i)') + 'Define momentum.',
 B=kwv('product of mass and velocity', 'mass×velocity', 'mass x velocity', 'mass times velocity', 'mass multiplied by velocity', 'mass*velocity', 'mass . velocity', 'm×v', 'm x v', 'm*v', 'p=mv', 'p = mv', 'momentum=mv', 'momentum = mv', 'velocity×mass', 'velocity x mass', 'velocity times mass', 'velocity multiplied by mass', 'product of velocity and mass', 'mass × velocity'),
 U='Momentum is the product of mass and velocity.',
 V='Momentum p = mv. It is a vector quantity, in the direction of the velocity.'))
parts.append(dict(pi=5, type='calculation',   # MS 1(b)(ii): F = p/t C1 ; 13/3.2 = 4.1 N A1
 K=lab('(b)(ii)') + 'The total change in momentum of the ball between leaving the ground at <i>t</i> = 0 and landing on the ground at <i>t</i> = ${Tfs} s is ${Dps} kg m s<sup>−1</sup>.<br><br>Calculate the force that acts on the ball while it is in the air.',
 C1=kwv('F=p/t', 'F = p/t', 'f=δp/δt', 'f=δp/t', 'f=Δp/Δt', 'f=Δp/t', 'force=change in momentum/time', 'force = change in momentum / time', 'force=rate of change of momentum', 'rate of change of momentum', 'p/t', 'Δp/t', 'δp/t', '${Dps}/${Tfs}', '${Dps}÷${Tfs}'),
 A='${Fs}|${Fd}', tolerance='1',
 U='F = Δp / t = ${Dps} / ${Tfs} = ${Fs} N',
 V='Force is the rate of change of momentum: F = Δp/Δt, with Δp = ${Dps} kg m s⁻¹ and Δt = ${Tfs} s.'))
parts.append(dict(pi=6, type='calculation',   # MS 1(b)(iii): m = p/(2 vV) = 0.41 kg  or m = F/g  A1
 K=lab('(b)(iii)') + 'Determine the mass of the ball.',
 A=kwv('${m1s}', '${m2s}'), tolerance='4',
 U='m = Δp / (2 v_V) = ${Dps} / (2 × ${vVs}) = ${m1s} kg   (or m = F / g = ${Fs} / 9.81 = ${m2s} kg)',
 V='The vertical velocity changes from +v_V to −v_V, so the change in momentum is 2mv_V and m = Δp / (2v_V). Alternatively the only force is the weight: m = F / g.'))
ALL += question(LV, '9702_w25_p24_q1', PAPER, 'calculation', 'Kinematics,Dynamics', P1, G1, 'Projectile motion: velocity components, graphs and momentum', parts)

# =====================================================================================================
# Q3  Bungee jumper: Hooke's law, tension graph, energy      MS 3(a) B1 | (b)(i) A1 | (b)(ii) C1 A1 | (c)(i) C1 A1 | (c)(ii) C1 A1 | (d) B1 B1 = 10
# =====================================================================================================
G3 = G_('pf', 'sf', 'ex', 'us', 'sci', gsvg=GSVG,
  m='Math.round(mp)', L0='Math.round(L0p)', H='Math.round(Hp)', x='H-L0',
  Eg='m*9.81*H/1000', E2='Math.round(Eg)', EJ='E2*1000', EJs='ex(EJ,1)', EJd='ex(EJ,2)',
  T='(()=>{const t0=Math.round(2*E2*1000/x/10)*10;for(const d of [0,10,-10,20,-20,30,-30,40,-40]){if(Math.round(0.5*(t0+d)*x/1000)===E2)return t0+d;}return t0;})()',
  k0='T/x', ks='pf(k0,2)', kd='pf(k0,3)', GJ='sf(m*9.81*H,3)', Gk='sf(Eg,3)', Ek='sf(0.5*T*x/1000,3)',
  X1='Math.ceil((H+1)/20)*20', Y1='Math.ceil((T+1)/500)*500',
  f31="gsvg({x0:0,x1:X1,y0:0,y1:Y1,mx:5,my:100,Mx:20,My:500,xl:'h / m',yl:'T / N',pts:[[0,0],[L0,0],[H,T]],cap:'Figure 3.1',W:520,H:380})")
# ranges keep H, H-L0 and T clear of 100-109 / 10xx: the engine reads a typed 'x 105' as x10^5
P3 = {'mp': [50, 70], 'L0p': [35, 45], 'Hp': [110, 130]}
parts = []
parts.append(dict(pi=0, type='definition',    # MS 3(a): force is proportional to extension B1
 K=lab('(a)') + 'A bungee jumper of mass ${m} kg secures one end of an elastic rope to a bridge. The other end is attached to the bungee jumper. The jumper falls from rest from the bridge and descends into the valley below. The rope obeys Hooke’s law.<br><br>State Hooke’s law.',
 B=andor(['force', 'load', 'tension', 'stretching force', 'applied force'], ['proportional', '∝', 'directly proportional', 'not:inversely'], ['extension', 'elongation', 'stretch', 'change in length']),
 U='The force (tension) is proportional to the extension (of the rope).',
 V='Hooke’s law: the extension of a spring or wire is directly proportional to the force applied, provided the limit of proportionality is not exceeded. F = kx.'))
parts.append(dict(pi=1, type='calculation',   # MS 3(b)(i): length = 37 m  A1 (read from graph)
 K=lab('(b)(i)') + 'Figure 3.1 shows the variation of the tension <i>T</i> in the rope with the vertical distance <i>h</i> of the jumper below the level of the bridge.${f31}Determine the unstretched length of the rope.',
 A='${L0}', tolerance='3',
 U='The tension is zero until h = ${L0} m, so the unstretched length is ${L0} m.',
 V='The rope only exerts a force once it is stretched. The graph shows T = 0 up to h = ${L0} m, so that is the unstretched length.'))
parts.append(dict(pi=2, type='calculation',   # MS 3(b)(ii): k = F/x C1 ; 1800/(120-37) = 22 N/m A1
 K=lab('(b)(ii)') + 'Determine the spring constant <i>k</i> of the rope.',
 C1=kwv('k=F/x', 'k = F/x', 'F=kx', 'F = kx', 'k=T/x', 'k = T/x', 'T=kx', 'k=force/extension', 'k = force / extension', 'spring constant=force/extension', 'force/extension', 'force per unit extension', 'gradient', 'F/x', 'T/x', 'T/(h-${L0})', '${T}/${x}', '${T}÷${x}'),
 A='${ks}|${kd}', tolerance='3',
 U='k = F / x = ${T} / (${H} − ${L0}) = ${ks} N m⁻¹',
 V='Use the end of the graph: the rope has been stretched by x = ${H} − ${L0} = ${x} m and the tension there is read from the graph. k = tension ÷ extension. (Equivalently, k is the gradient of the straight part of the graph.)'))
parts.append(dict(pi=3, type='calculation',   # MS 3(c)(i): C1 E = mg h ; A1 = 64 x 9.81 x 120 = 75 kJ  (show that: working evidence = 9.81 or mgh)
 K=lab('(c)(i)') + 'For the position of the bungee jumper at a distance of ${H} m below the bridge, show that the loss of gravitational potential energy since leaving the bridge is ${E2} kJ.',
 C1=kwv('mgh', 'mgδh', 'mgΔh', 'm g h', 'ΔE=mgΔh', 'gpe=mgh', 'ep=mgh', 'e=mgh', 'mass×g×height', 'mass x g x height', 'mass×g×h', '${m}×9.81', '${m}x9.81', '${m}*9.81'),
 A=andor(['${E2}', '${EJ}', '${EJs}', '${EJd}'], ['9.81', '9.8', 'mgh', 'mgδh', 'mgΔh', 'm×g×h', 'mxgxh']), tolerance='1',
 U='loss of gravitational potential energy = mgΔh = ${m} × 9.81 × ${H} = ${GJ} J = ${Gk} kJ ≈ ${E2} kJ',
 V='The jumper has fallen a vertical distance ${H} m, so the loss of gravitational potential energy is mgΔh with g = 9.81 m s⁻².'))
parts.append(dict(pi=4, type='calculation',   # MS 3(c)(ii): C1 E = 1/2 F x (or 1/2 k x^2, F^2/2k, area) ; A1 = 1/2 x 1800 x (120-37) = 75 kJ  (evidence: 1/2 and the stretch)
 K=lab('(c)(ii)') + 'For the same position, show that the elastic potential energy in the rope is ${E2} kJ.',
 C1=kwv('½Fx', '½kx²', '½ k x²', '1/2Fx', '1/2kx^2', '0.5Fx', '0.5kx^2', 'F²/2k', 'F^2/2k', 'F^2/(2k)', '½Tx', '1/2Tx', '0.5Tx', 'E=½', 'E=1/2', 'E=0.5', 'area under graph', 'area under the graph', 'area under the line', 'area of triangle', 'area of the triangle', 'area under', 'work done=average force', 'average force×extension', 'average force x extension', 'half×force×extension', 'half x force x extension'),
 A=andor(['${E2}', '${EJ}', '${EJs}', '${EJd}'], ['½', '1/2', '0.5', '/2', '÷2', 'half', 'area under', 'area of the triangle', 'area of triangle']), tolerance='1',
 U='elastic potential energy = ½Fx = ½ × ${T} × (${H} − ${L0}) = ${sf(0.5*T*x,3)} J = ${Ek} kJ ≈ ${E2} kJ   (or ½kx² = ½ × ${ks} × ${x}²)',
 V='The energy stored equals the area under the tension–extension graph, ½ × force × extension, where the extension is ${H} − ${L0} = ${x} m and the tension at that point is read from the graph (or use ½kx² with k from (b)(ii)).'))
parts.append(dict(pi=5, type='explain',       # MS 3(d): B1 all GPE converted to / equal to elastic PE (so no KE) ; B1 KE is zero so speed is zero
 K=lab('(d)') + 'Explain what can be deduced from the information in (c) about the speed of the bungee jumper when at a distance of ${H} m below the bridge.',
 B=andor(['gravitational', 'gpe', 'gravitational potential', 'gravitational pe'], ['elastic', 'strain'], ['converted', 'transferred', 'transformed', 'equal', 'same', 'all', 'changed into', 'turned into']),
 B2=kwv('speed is zero', 'speed = zero', 'speed=0', 'speed is 0', 'speed equals zero', 'zero speed', 'velocity is zero', 'velocity=0', 'velocity = 0', 'zero velocity', 'stationary', 'at rest', 'not moving', 'momentarily at rest', 'momentarily stationary', 'instantaneously at rest', 'speed of zero', 'speed is momentarily zero', 'speed = 0', 'kinetic energy is zero so speed is zero', 'ke is zero so speed is zero', 'no kinetic energy so speed is zero', 'ke=0 so speed=0'),
 U='All the gravitational potential energy lost has been converted to elastic potential energy (${E2} kJ each), so none is left as kinetic energy. The kinetic energy is zero, so the speed is zero (the jumper is momentarily at rest).',
 V='Energy is conserved. The loss of gravitational potential energy equals the gain in elastic potential energy, so the kinetic energy is zero and the jumper is momentarily stationary at the lowest point.'))
ALL += question(LV, '9702_w25_p24_q3', PAPER, 'calculation', 'Deformation of solids,Energy', P3, G3, 'Bungee jumper: tension graph and energy', parts)

# =====================================================================================================
# Q4  Superposition and a stationary wave     MS 4(a) M1 A1 | (b)(i) B1 B1 B1 | (ii) C1 A1 | (iii) B1 | (iv) A1  = 9
# =====================================================================================================
G4 = G_('sf', 'ex', 'us', 'sci',
  n='Math.floor(np)', lam='+(n*0.002).toFixed(3)', lam3='lam.toFixed(3)', ls='String(lam)',
  f='3.00e8/lam', fe='ex(f,1)', fd='ex(f,2)', L4='lam/4', L4a='ex(L4,1)', L4b='ex(L4,2)', L4c='ex(L4,3)')
P4 = {'np': [9, 22.99]}
parts = []
parts.append(dict(pi=0, type='definition',    # MS 4(a): M1 when two (or more) waves meet ; A1 (resultant) displacement equals the sum of the displacements
 K=lab('(a)') + 'State the principle of superposition.',
 M=kwv('waves meet', 'waves overlap', 'two waves meet', 'when waves meet', 'when two or more waves meet', 'when two waves overlap', 'waves meeting', 'waves that meet', 'waves which meet', 'two or more waves', 'two waves', 'waves overlapping', 'when waves overlap'),
 A=andor(['sum', 'added', 'adding', 'add up', 'adds', 'total', 'addition'], ['displacement']),
 U='When two (or more) waves meet at a point, the resultant displacement is the sum of the displacements of the individual waves at that point.',
 V='Superposition: the resultant displacement at a point where waves meet is the vector sum of the displacements that each wave would cause at that point.'))
parts.append(dict(pi=1, type='explain',       # MS 4(b)(i): B1 incident and reflected waves superpose ; B1 amplitude max at antinode ; B1 amplitude min/zero at node
 K=lab('(b)(i)') + 'An electromagnetic wave of wavelength ${lam3} m in free space is emitted by a transmitter and is incident normally on a metal sheet. The wave reflects at the sheet and a stationary wave is formed in the region between the transmitter and the sheet.<br><br>Explain how the stationary wave, including its nodes and antinodes, is formed.',
 B=andor(['incident'], ['reflected'], ['superpos', 'superimpos', 'overlap']),
 B2=andor(['antinode', 'anti-node', 'anti node'], ['maximum', 'max', 'largest', 'greatest', 'biggest', 'highest'], ['amplitude'], ['not:antinode has minimum', 'not:antinode has zero', 'not:antinode is zero', 'not:antinode is minimum', 'not:antinode has the minimum', 'not:antinodes have minimum', 'not:antinodes have zero', 'not:minimum at an antinode', 'not:zero at an antinode', 'not:minimum at antinode', 'not:zero at antinode', 'not:minimum amplitude at an antinode', 'not:minimum amplitude at antinode', 'not:zero amplitude at an antinode', 'not:zero amplitude at antinode']),
 B3=andor(['node'], ['minimum', 'zero', 'smallest', 'no amplitude', 'lowest', 'min'], ['amplitude'], ['not:node has maximum', 'not:node has the maximum', 'not:node is maximum', 'not:nodes have maximum', 'not:node has max', 'not:node has largest', 'not:node has the largest', 'not:maximum at a node', 'not:maximum at node', 'not:maximum amplitude at a node', 'not:maximum amplitude at node', 'not:largest at a node']),
 U='The incident wave and the reflected wave superpose. The resultant amplitude is a maximum at an antinode and the resultant amplitude is a minimum (zero) at a node.',
 V='Superposition of the incident and reflected waves (same frequency and speed, travelling in opposite directions) gives fixed positions of zero (or minimum) amplitude, the nodes, and maximum amplitude, the antinodes.'))
parts.append(dict(pi=2, type='calculation',   # MS 4(b)(ii): C1 c = f lambda ; A1 f = 3.00e8 / 0.026 = 1.2e10 Hz
 K=lab('(b)(ii)') + 'Calculate the frequency of the electromagnetic wave.',
 C1=kwv('c=fλ', 'c = fλ', 'c = f λ', 'v=fλ', 'v = fλ', 'f=c/λ', 'f = c/λ', 'f = c / λ', 'c/λ', 'c÷λ', 'c=fl', 'f=v/λ', '3.00e8/${ls}', '3e8/${ls}', '3.00×10^8/${ls}', '3×10^8/${ls}', '3.0×10^8/${ls}', '3.00×10^8/${lam3}', '3×10^8/${lam3}', '3.00e8/${lam3}', '3e8/${lam3}', '3.00x10^8/${ls}', '3x10^8/${ls}', '3.00x10^8/${lam3}', '3x10^8/${lam3}'),
 A='${fe}|${fd}', tolerance='3',
 U='f = c / λ = (3.00 × 10⁸) / ${lam3} = ${fe} Hz',
 V='All electromagnetic waves travel at c = 3.00 × 10⁸ m s⁻¹ in free space, and c = fλ.'))
parts.append(dict(pi=3, type='definition',    # MS 4(b)(iii): microwave B1
 K=lab('(b)(iii)') + 'State the principal region of the electromagnetic spectrum to which the wave belongs.',
 B=kwv('microwave', 'micro-wave', 'micro wave', 'microwaves', 'micro-waves'),
 U='Microwave.',
 V='A wavelength of a few centimetres (frequency of the order of 10¹⁰ Hz) is in the microwave region.'))
parts.append(dict(pi=4, type='calculation',   # MS 4(b)(iv): distance = lambda / 4 = 6.5e-3 m  A1
 K=lab('(b)(iv)') + 'Determine the distance between a node and an adjacent antinode.',
 A='${L4a}|${L4b}|${L4c}', tolerance='3',
 U='distance = λ / 4 = ${lam3} / 4 = ${L4b} m',
 V='Adjacent nodes are λ/2 apart, and an antinode is midway between two nodes, so a node and the adjacent antinode are λ/4 apart.'))
ALL += question(LV, '9702_w25_p24_q4', PAPER, 'calculation', 'Waves,Superposition', P4, G4, 'Superposition and a stationary wave', parts)


# =====================================================================================================
# Q5  Resistivity of a nichrome wire    MS 5(a)(i) B1 | (ii) B1 B1 | (b)(i) A1 | (ii) C1 C1 A1 | (iii) C1 A1 | (iv) A1  = 10
# =====================================================================================================
CK = r"""(kind)=>{const W=300,H=262;
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" font-family="Arial,sans-serif" font-size="13"><rect width="'+W+'" height="'+H+'" fill="#fff"/>';
const ln=(a,b,c,d)=>'<line x1="'+a+'" y1="'+b+'" x2="'+c+'" y2="'+d+'" stroke="#000" stroke-width="1.6"/>';
const dot=(x,y)=>'<circle cx="'+x+'" cy="'+y+'" r="3.2" fill="#000"/>';
const circ=(x,y,t)=>'<circle cx="'+x+'" cy="'+y+'" r="16" fill="#fff" stroke="#000" stroke-width="1.6"/><text x="'+x+'" y="'+(y+5)+'" text-anchor="middle" font-weight="bold">'+t+'</text>';
const c={ok:{tp:'V',bs:['A'],bp:''},vamm:{tp:'',bs:['A'],bp:'V'},swap:{tp:'A',bs:['V'],bp:''},vser:{tp:'',bs:['A','V'],bp:''}}[kind];
const LX=40,RX=260,TY=84,BY=190;
s+=ln(LX,TY,RX,TY)+ln(RX,TY,RX,BY)+ln(RX,BY,LX,BY)+ln(LX,TY,LX,118)+ln(LX,128,LX,BY);
s+=ln(LX-15,118,LX+15,118)+'<line x1="'+(LX-8)+'" y1="128" x2="'+(LX+8)+'" y2="128" stroke="#000" stroke-width="4.5"/>';
s+='<rect x="120" y="'+(TY-10)+'" width="60" height="20" fill="#fff" stroke="#000" stroke-width="1.6"/><text x="150" y="'+(TY+32)+'" text-anchor="middle" font-size="12">nichrome wire</text>';
if(c.tp){s+=ln(100,TY,100,36)+ln(100,36,200,36)+ln(200,36,200,TY)+dot(100,TY)+dot(200,TY)+circ(150,36,c.tp);}
if(c.bp){s+=ln(100,BY,100,236)+ln(100,236,200,236)+ln(200,236,200,BY)+dot(100,BY)+dot(200,BY)+circ(150,236,c.bp);}
const xs=c.bs.length===1?[150]:[110,190];c.bs.forEach((t,i)=>{s+=circ(xs[i],BY,t);});
return s+'</svg>';}"""
G5 = G_('pf', 'sf', 'ex', 'us', 'sci', ck=CK,
  L='+Lp.toFixed(3)', d='+dp.toFixed(3)', V='+Vp.toFixed(2)', I='+Ip.toFixed(3)',
  Ls='L.toFixed(3)', ds='d.toFixed(3)', Vs='V.toFixed(2)', Is='I.toFixed(3)',
  R='V/I', Rd='R.toPrecision(3)', Rv='+Rd',
  dms='String(+(d/1000).toPrecision(3))', Aa='Math.PI*d*d*1e-6/4', Aas='ex(Aa,3)', Aas2='ex(Aa,2)',
  rhoE='R*Aa/L', rho='Rv*Aa/L', rho3='+rho.toPrecision(3)', rhos='ex(rho3,2)', rhoEs='ex(rhoE,2)', rhoT='sci(rho3,2)',
  pct='(0.001/L+2*0.002/d+0.02/V+0.001/I)*100', pctd='pf(pct,2)', pct2='+pct.toPrecision(2)',
  ab1='pct2/100*rho3', ab2='pct/100*rhoE', a1='ex(ab1,0)', a2='ex(ab2,0)', a1T='sci(ab1,0)',
  kc="['swap','vser','vamm']", ci='Math.floor(cip)', opts=optsjs('ck', 'kc', 'ci'),
  q0='opts[0]', q1='opts[1]', q2='opts[2]', q3='opts[3]')
P5 = {'Lp': [0.600, 0.950], 'dp': [0.350, 0.650], 'Vp': [1.20, 1.60], 'Ip': [0.200, 0.350], 'cip': [0, 3.99]}
TBL = ('<table style="border-collapse:collapse;margin:8px 0"><tr><th style="border:1px solid #000;padding:4px 10px">quantity</th><th style="border:1px solid #000;padding:4px 10px">measurement</th></tr>'
       '<tr><td style="border:1px solid #000;padding:4px 10px">length</td><td style="border:1px solid #000;padding:4px 10px">(${Ls} ± 0.001) m</td></tr>'
       '<tr><td style="border:1px solid #000;padding:4px 10px">diameter</td><td style="border:1px solid #000;padding:4px 10px">(${ds} ± 0.002) mm</td></tr>'
       '<tr><td style="border:1px solid #000;padding:4px 10px">voltmeter reading</td><td style="border:1px solid #000;padding:4px 10px">(${Vs} ± 0.02) V</td></tr>'
       '<tr><td style="border:1px solid #000;padding:4px 10px">ammeter reading</td><td style="border:1px solid #000;padding:4px 10px">(${Is} ± 0.001) A</td></tr></table>'
       '<p style="text-align:center;margin:0 0 10px"><b>Table 5.1</b></p>')
parts = []
parts.append(dict(pi=0, type='definition',    # MS 5(a)(i): potential difference per unit current B1
 K=lab('(a)(i)') + 'Define resistance.',
 B=andor(['potential difference', 'p.d.', 'pd', 'potential diff'], ['per unit current', '/current', '/ current', 'divided by current', 'over current', '÷current', '÷ current', 'to current', 'per amp', 'per ampere', 'for unit current', 'by current', 'per 1 a']),
 U='Resistance is the potential difference (across a component) per unit current (through it).',
 V='Resistance R = V / I: the potential difference across a component divided by the current in it.'))
parts.append(dict(pi=1, type='imageChoice',   # MS 5(a)(ii): B1 closed loop with correct symbols ; B1 ammeter in series, voltmeter in parallel with the resistor   = 2
 K=lab('(a)(ii)') + 'A student uses a circuit containing an ammeter, a voltmeter and a cell to take measurements to determine the resistance of a length of nichrome wire. In each diagram the nichrome wire is represented by the symbol for a resistor.<br><br>Which diagram shows how the components should be connected?',
 U='A closed loop of cell, resistor and ammeter in series, with the voltmeter connected in parallel with the resistor only.',
 V='The ammeter must be in series so that it carries the current in the wire; the voltmeter must be in parallel with the wire so that it reads the potential difference across the wire only.',
 **choice('q', 'ci', 2)))
parts.append(dict(pi=2, type='calculation',   # MS 5(b)(i): R = 1.38/0.276 = 5.00 ohm A1 (show that: evidence = V/I or the substitution)
 K=lab('(b)(i)') + 'The student also measures the length and the diameter of the wire. Table 5.1 shows the measurements recorded for each quantity.' + TBL + 'Show that the resistance of the wire is ${Rd} Ω.',
 A=andor(['${Rd}'], ['V/I', 'V÷I', 'R=V/I', 'R = V/I', 'v=ir', 'v = ir', 'V = IR', 'V=IR', '${Vs}/${Is}', '${Vs}÷${Is}', '${Vs} / ${Is}', '${Vs}÷ ${Is}']),
 U='R = V / I = ${Vs} / ${Is} = ${Rd} Ω',
 V='Resistance is the potential difference divided by the current, using the voltmeter and ammeter readings.'))
parts.append(dict(pi=3, type='calculation',   # MS 5(b)(ii): C1 rho = RA/L ; C1 substitution with A = pi d^2/4 ; A1 1.12e-6 ohm m
 K=lab('(b)(ii)') + 'Calculate, to three significant figures, the resistivity <i>ρ</i> of the nichrome.',
 C2=kwv('${Aas}', '${Aas2}', 'π×(${ds}', 'π(${ds}', 'π×${ds}', 'π${ds}', 'π×(${dms}', 'π(${dms}', 'π×${dms}', 'π*(${ds}', 'π*${ds}', 'pi×(${ds}', 'pi(${ds}', 'pi*(${ds}', '(${ds}×10^-3)²', '(${ds}x10^-3)²', '(${ds}e-3)²', '(${ds}×10⁻³)²', '(${ds}×10^-3)^2', '(${ds}x10^-3)^2', '(${ds}*10^-3)^2', '(${ds}/2)²', '(${ds}/2)^2', '(${dms}/2)²', '(${dms}/2)^2', '(${dms})²', '(${dms})^2'),
 C1=kwv('ρ=RA/L', 'ρ = RA/L', 'ρ = R A / L', 'ρ=R×A/L', 'ρ=R x A/L', 'ρ=R*A/L', 'rho=RA/L', 'ρ=(RA)/L', 'ρ=A R/L', 'ρ=AR/L', 'R=ρL/A', 'R = ρL/A', 'R=ρl/A', 'R = ρ L / A', 'RA/L', 'R×A/L', 'RxA/L', 'ρ=RA÷L', 'ρ=R×A÷L'),
 A='${rhos}|${rhoEs}', tolerance='1',
 U='ρ = RA/L = ${Rd} × π × (${ds} × 10⁻³)² / (4 × ${Ls}) = ${rhoT} Ω m',
 V='Resistivity ρ = RA/L. The cross-sectional area of the wire is A = πd²/4 with d converted to metres (d = ${ds} × 10⁻³ m). Use the resistance ${Rd} Ω from (b)(i).'))
parts.append(dict(pi=4, type='calculation',   # MS 5(b)(iii): C1 a fractional/percentage uncertainty in one quantity ; A1 percentage uncertainty = sum (diameter counted twice)
 K=lab('(b)(iii)') + 'Calculate the percentage uncertainty in <i>ρ</i>.',
 C1=kwv('0.001/${Ls}', '0.001÷${Ls}', '0.002/${ds}', '0.002÷${ds}', '0.02/${Vs}', '0.02÷${Vs}', '0.001/${Is}', '0.001÷${Is}', '2×0.002/${ds}', '2x0.002/${ds}', '(2×0.002)/${ds}'),
 A='${pctd}', tolerance='3',
 U='percentage uncertainty = [(0.001/${Ls}) + (2 × 0.002/${ds}) + (0.02/${Vs}) + (0.001/${Is})] × 100 = ${pctd}%',
 V='Percentage uncertainties are added. The diameter appears squared in the area, so its percentage uncertainty is counted twice: ΔL/L + 2Δd/d + ΔV/V + ΔI/I.'))
parts.append(dict(pi=5, type='calculation',   # MS 5(b)(iv): absolute uncertainty = 0.03 x 1.12e-6 = 3e-8 ohm m  (1 s.f. rule: maxsf)
 K=lab('(b)(iv)') + 'Determine the absolute uncertainty in <i>ρ</i>.',
 A='maxsf:1:${a1}|maxsf:1:${a2}',
 U='absolute uncertainty = (${pctd} / 100) × ${rhoT} = ${a1T} Ω m',
 V='Absolute uncertainty = fractional uncertainty × value, using the percentage uncertainty from (b)(iii) and ρ from (b)(ii). An absolute uncertainty is given to 1 significant figure.'))
ALL += question(LV, '9702_w25_p24_q5', PAPER, 'calculation', 'Electricity,D.C. circuits,Measurement', P5, G5, 'Resistivity of a nichrome wire: measurement and uncertainty', parts)

# =====================================================================================================
# Q6  Alpha scattering and quarks       MS 6(a)(i) B1 B1 B1 | (ii) B1 | (iii) B1 | (b) A1 A1 | (c)(i) B1 | (c)(ii) C1 A1   = 10
# =====================================================================================================
SIM = r"""(y0,k)=>{const P=[];let x=-5,y=y0,vx=1,vy=0,on=false;const dt=0.004;
for(let i=0;i<9000;i++){const r2=x*x+y*y,r=Math.sqrt(r2),a=k/(r2*r);vx+=a*x*dt;vy+=a*y*dt;x+=vx*dt;y+=vy*dt;
const sx=CX+x*Sc,sy=CY+y*Sc;if(sx>=30)on=true;if(on&&(i%4===0))P.push([x,y]);if(on&&(sx>Wd-3||sx<3||sy>Hd-3||sy<3))break;}
return P;}"""
MK6 = r"""(kind)=>{const pts=a=>a.map(p=>(CX+p[0]*Sc).toFixed(1)+','+(CY+p[1]*Sc).toFixed(1)).join(' ');
const pl=(a,c)=>'<polyline fill="none" stroke="'+c+'" stroke-width="2.2" points="'+pts(a)+'"/>';
let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+Wd+' '+Hd+'" width="'+Wd+'" height="'+Hd+'" font-family="Arial,sans-serif" font-size="14"><rect width="'+Wd+'" height="'+Hd+'" fill="#fff"/>';
const X=sim(bX,k0),Z=sim(bZ,k0);
s+=pl(X,'#333')+pl(Z,'#333');
if(kind!=='base'){let Wp=X.map(p=>[p[0],-p[1]]),Yp=sim(bY,k0);
 if(kind==='wsame')Wp=X.map(p=>[p[0],p[1]-2*bX]);
 if(kind==='yup')Yp=sim(bY,-k0);
 if(kind==='ysame')Yp=X.map(p=>[p[0],p[1]+(bY-bX)]);
 s+=pl(Wp,'#1a56c4')+pl(Yp,'#1a56c4');}
s+='<circle cx="'+CX+'" cy="'+CY+'" r="8" fill="#555"/><text x="'+CX+'" y="'+(CY-14)+'" text-anchor="middle" font-size="12">'+mn+' nucleus</text>';
[['W',-bX],['X',bX],['Y',bY],['Z',bZ]].forEach(t=>{s+='<text x="4" y="'+(CY+t[1]*Sc+5)+'" font-weight="bold">'+t[0]+'</text>';});
return s+'</svg>';}"""
G6 = G_(
  MET="['gold','silver','platinum']", mi='Math.floor(mip)', mn='MET[mi]',
  Wd='520', Hd='330', Sc='140', CX='255', CY='105', k0='0.2',
  bX='+bXp.toFixed(3)', bY='+bYp.toFixed(3)', bZ='+bZp.toFixed(3)',
  sim=SIM, mk6=MK6, f61="mk6('base')+'<p style=\"text-align:center;margin:0 0 10px\"><b>Figure 6.1</b> (not to scale)</p>'",
  ks="['wsame','yup','ysame']", ci='Math.floor(cip)', opts=optsjs('mk6', 'ks', 'ci'),
  r0='opts[0]', r1='opts[1]', r2='opts[2]', r3='opts[3]')
P6 = {'mip': [0, 2.99], 'bXp': [0.10, 0.14], 'bYp': [0.28, 0.36], 'bZp': [0.70, 0.85], 'cip': [0, 3.99]}
parts = []
parts.append(dict(pi=0, type='imageChoice',   # MS 6(a)(i): B1 W deflects upwards ; B1 W is the mirror image of X ; B1 Y deflects downwards less than X (or parallel to Z)  = 3
 K=lab('(a)(i)') + 'Figure 6.1 shows four alpha particles W, X, Y and Z moving towards a ${mn} nucleus that is in thin ${mn} foil. The paths of particles X and Z are shown.${f61}Which diagram shows possible paths for particles W and Y as well?',
 U='W is deflected upwards along a path that is the mirror image of the path of X; Y is deflected downwards by a smaller angle than X.',
 V='The nucleus is positively charged, so every alpha particle is repelled. W starts as far above the nucleus as X is below it, so its path is the mirror image of X. Y starts further from the nucleus than X, so it is deflected downwards, but through a smaller angle.',
 **choice('r', 'ci', 3)))
parts.append(dict(pi=1, type='explain',       # MS 6(a)(ii): nucleus has most of the mass OR nucleus is charged  B1
 K=lab('(a)(ii)') + 'Describe what may be inferred about the structure of an atom from the path of particle X.',
 B=kwv('nucleus has most of the mass', 'nucleus has most of the atoms mass', 'nucleus contains most of the mass', 'most of the mass is in the nucleus', 'most of the mass of the atom is in the nucleus', 'most of the mass is concentrated in the nucleus', 'mass is concentrated in the nucleus', 'nucleus has nearly all the mass', 'nucleus has almost all the mass', 'nucleus is charged', 'nucleus is positively charged', 'nucleus is positive', 'nucleus has a positive charge', 'nucleus has positive charge', 'nucleus has charge', 'nucleus carries a positive charge', 'nucleus carries positive charge', 'nucleus contains positive charge', 'nucleus has a charge', 'nucleus is charged positively', 'nucleus is massive and charged'),
 U='The nucleus has most of the mass of the atom (and the nucleus is charged).',
 V='Particle X is deflected through a large angle, so it is repelled by a small, massive, charged object: the nucleus is charged and contains most of the mass of the atom.'))
parts.append(dict(pi=2, type='explain',       # MS 6(a)(iii): atom is mostly empty space OR nucleus occupies a very small proportion of the space in the atom  B1
 K=lab('(a)(iii)') + 'When a beam containing many alpha particles is incident on thin ${mn} foil, nearly all of the alpha particles follow paths that are similar to the path of particle Z.<br><br>Describe what may be inferred from this about the structure of an atom.',
 B=kwv('atom is mostly empty space', 'atom is mostly empty', 'atoms are mostly empty space', 'mostly empty space', 'mainly empty space', 'largely empty space', 'mostly space', 'nucleus occupies a very small proportion', 'nucleus occupies a small proportion', 'nucleus occupies a very small fraction', 'nucleus occupies a very small volume', 'nucleus occupies a very small part', 'nucleus takes up a very small', 'nucleus is very small compared', 'nucleus is very small in comparison', 'nucleus is very small compared to the atom', 'nucleus is tiny compared', 'nucleus is much smaller than the atom', 'nucleus is a very small part of the atom', 'nucleus is very small compared with the atom', 'atom is mainly empty', 'atom is largely empty'),
 U='An atom is mostly empty space (the nucleus occupies a very small proportion of the space in the atom).',
 V='Nearly all the alpha particles pass through almost undeflected, so most of the atom must be empty space; only the tiny nucleus deflects the few that pass close to it.'))
parts.append(dict(pi=3, type='calculation',   # MS 6(b): mass = 4 u A1 ; charge = (+)2e A1
 K=lab('(b)') + 'State the mass and the charge, in terms of the atomic mass unit u and the elementary charge <i>e</i>, of an alpha particle.',
 A='4u|4 u|mass=4u|mass = 4u|mass of 4u|4 atomic mass units|4 atomic mass unit', B='2e|+2e|charge=+2e|charge = 2e|charge of 2e|charge of +2e|2 e',
 U='mass = 4u; charge = +2e',
 V='An alpha particle is a helium nucleus: two protons and two neutrons, so mass 4 u and charge +2e.'))
parts.append(dict(pi=4, type='definition',    # MS 6(c)(i): baryon B1
 K=lab('(c)(i)') + 'There are two types of hadron. The hadrons that are in alpha particles are each composed of three quarks.<br><br>State the name of this type of hadron.',
 B=kwv('baryon', 'baryons'),
 U='Baryon.',
 V='Hadrons made of three quarks are baryons; the other type of hadron, made of a quark and an antiquark, is a meson.'))
parts.append(dict(pi=5, type='calculation',   # MS 6(c)(ii): C1 up = +2/3 e, down = -1/3 e ; A1 proton uud and neutron udd with the arithmetic   (show that)
 K=lab('(c)(ii)') + 'Show, by reference to their constituent quarks, that the hadrons in an alpha particle have charges of either zero or +1<i>e</i>.',
 C1=andor(['2/3', '+2/3', '⅔', '0.67', '0.666', '0.667'], ['1/3', '−1/3', '-1/3', '⅓', '0.33', '0.333']),
 A=andor(['uud', 'up up down', 'up, up, down', '2 up and 1 down', 'two up and one down', '2 up quarks and 1 down', 'two up quarks and one down', '2 up 1 down', 'two up and a down', 'u u d'],
         ['udd', 'up down down', 'up, down, down', '1 up and 2 down', 'one up and two down', '1 up 2 down', 'two down quarks and one up', '2 down and 1 up', 'two down and one up', 'one up quark and two down', 'two down and an up', 'u d d'],
         ['=+1', '= +1', '=1', '= 1', '+1e', '1e', 'charge of +1', 'charge +1', 'is +1', 'equals +1', 'equals 1', 'total of +1', 'total +1'],
         ['=0', '= 0', 'zero', '0e', 'neutral', 'no charge', 'charge of 0', 'is 0', 'equals 0', 'total of 0', 'total 0']),
 U='charge on an up quark = +2/3 e and charge on a down quark = −1/3 e. A proton is up up down: 2 × (2/3)e − (1/3)e = +1e. A neutron is up down down: (2/3)e − 2 × (1/3)e = 0.',
 V='The hadrons in an alpha particle are protons and neutrons. Add the quark charges: uud gives +2/3 + 2/3 − 1/3 = +1; udd gives +2/3 − 1/3 − 1/3 = 0.'))
ALL += question(LV, '9702_w25_p24_q6', PAPER, 'conceptual', 'Particle physics', P6, G6, 'Alpha particles: scattering and quark structure', parts)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out24.json'
    write_json(ALL, out, start=2)
    print('rows', len(ALL), 'ids', len({r['id'] for r in ALL}))
