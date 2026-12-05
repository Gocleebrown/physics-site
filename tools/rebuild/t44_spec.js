// ##v1 specs for t44.js. v = params + computed values of the version just built.
const sup = n => String(n).replace(/-/g, '⁻').replace(/[0-9]/g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
const parts = (x, d) => { const e = Math.floor(Math.log10(Math.abs(x))); return [(x / 10 ** e).toFixed(d), e]; };
const F = [(m, e) => m + 'e' + e, (m, e) => m + ' x 10^' + e, (m, e) => m + '×10^' + e, (m, e) => m + ' × 10' + sup(e), (m, e) => m + '*10^' + e];
const forms = (x, d, pre = '', post = '') => F.map(f => () => 0).map((_, i) => v => { const X = typeof x === 'function' ? x(v) : x; const [m, e] = parts(X, d); return pre + F[i](m, e) + post; });
const t = s => () => s;
const S = {}; module.exports = S;
const yes = (arr) => arr.map(a => typeof a === 'function' ? a : t(a));
const F1 = v => 6.67e-11 * v.ma * 1e30 * v.mb * 1e30 / (v.d * 1e12) ** 2;
const a1 = v => F1(v) / (v.ma * 1e30), r1 = v => v.d * 1e12 / (v.nr + 1), T1 = v => 2 * Math.PI * Math.sqrt(r1(v) / a1(v));
const T1r = v => 2 * Math.PI * Math.sqrt(+r1(v).toPrecision(2) / +a1(v).toPrecision(2));
const sub1 = v => `F = (6.67 × 10⁻¹¹ × ${v.mas} × 10³⁰ × ${v.mbs} × 10³⁰) / (${v.ds} × 10¹²)²`;
S.q1 = {
  0: { full: yes(['(gravitational) force is (directly) proportional to product of masses; force (between point masses) is inversely proportional to the square of their separation', 'The force between two point masses is proportional to the product of their masses and inversely proportional to the square of the distance between them']),
    max: [[t('force is proportional to the sum of the masses and inversely proportional to the separation'), 0], [t('force is inversely proportional to the product of masses and proportional to the square of separation'), 0], [t('F = GMm/r^2'), 0], [t('force is proportional to product of masses and inversely proportional to the square root of separation'), 1], [t('force is proportional to product of masses'), 1]] },
  1: { full: [...forms(F1, 1), ...forms(F1, 2)],
    at: [[sub1, 1], [v => `6.67e-11 x ${v.mas}e30 x ${v.mbs}e30 / (${v.ds}e12)^2`, 1], [v => `6.67e-11*${v.mas}e30*${v.mbs}e30/(${v.ds}e12)^2`, 1]],
    max: [[v => `6.67e-11 x ${v.mas}e30 x ${v.mbs}e30 / (${v.ds}e12) = ${(F1(v) * v.d * 1e12).toExponential(1)}`, 0], [v => { const [m, e] = parts(F1(v) * 10, 1); return m + 'e' + e; }, 0], [v => 'F = ' + (F1(v) * (v.nr + 1) ** 2).toExponential(1), 0]] },
  2: { full: [...forms(a1, 1), ...forms(a1, 2), v => (+F1(v).toPrecision(2) / (v.ma * 1e30)).toExponential(1)], max: [[v => (F1(v) / (v.mb * 1e30)).toExponential(1), 0], [v => (a1(v) * 10).toExponential(1), 0]] },
  3: { full: [...forms(T1, 1), ...forms(T1, 2), ...forms(T1r, 1)],
    at: [[v => 'a = rω^2 and ω = 2π/T', 1], [v => 'a = v^2/r and v = 2πr/T', 1], [v => `r = ${v.ds}e12/${v.n1}`, 1], [v => `a = rω^2, ω = 2π/T, r = ${v.ds} × 10¹² / ${v.n1}`, 2], [v => `a = 4π^2r/T^2 with r = ${r1(v).toExponential(2)}`, 2], [v => 'a = rω^2', 0]],
    max: [[v => (T1(v) * Math.sqrt(v.nr + 1)).toExponential(1), 0], [v => (T1(v) * Math.sqrt(v.nr)).toExponential(1), 0], [v => (T1(v) / (2 * Math.PI)).toExponential(1), 0]] },
  4: { full: yes(['greater than', 'B greater than A', 'greater', 'it is larger']), max: [[t('less than'), 0], [t('equal to'), 0], [t('A is greater than B'), 0], [t('not greater'), 0], [t('greater than B'), 0]] },
  5: { full: yes(['greater than', 'B is greater than A', 'higher']), max: [[t('less than'), 0], [t('the same'), 0], [t('A is greater'), 0]] },
  6: { full: yes(['equal to', 'B equal to A', 'the same', 'they are identical']), max: [[t('greater than'), 0], [t('less than'), 0], [t('not equal'), 0], [t('unequal'), 0]] },
};
const rat = v => Math.sqrt(v.an);
S.q2 = {
  0: { full: yes(['p = pressure (of gas), V = volume (of gas) and k = Boltzmann constant', 'p: pressure, V: volume, k: the Boltzmann constant', 'p is pressure, v is volume, k is boltzmann constant']),
    max: [[t('p = volume, V = pressure, k = Boltzmann constant'), 0], [t('p is volume, v is pressure, k is the Boltzmann constant'), 0], [t('pressure and volume'), 0], [t('p pressure v volume k Stefan Boltzmann constant'), 0], [t('k = pressure, p = Boltzmann constant, V = volume'), 0]] },
  1: { full: yes(['number of molecules (in the gas)', 'the number of particles']), max: [[t('number of moles'), 0], [t('Avogadro number'), 0], [t('number of molecules per unit volume'), 0]] },
  2: { full: yes(['thermodynamic temperature (of gas)', 'absolute temperature']), max: [[t('temperature'), 0], [t('temperature in Celsius'), 0]] },
  3: { full: yes(['(pV =) NkT = ⅓Nm<c2> EK = ½m<c2> = ½ × 3kT = (3 / 2)kT', 'pV = NkT = 1/3 Nm<c^2> so m<c^2> = 3kT and Ek = 3/2 kT', 'NkT = (1/3)Nm⟨c²⟩, EK = 1.5kT', 'nkt=1/3nmc^2, ek = 3kT/2']),
    at: [[t('NkT = 1/3 Nm<c^2>'), 1], [t('Ek = 3/2 kT'), 0]], max: [[t('NkT = 1/3 Nm<c^2> so Ek = 3/2 kT/N'), 1], [t('NkT = 1/3 Nm<c^2> so Ek = 3/2 NkT'), 1], [t('pV = NkT, Ek = 1/2 m v^2'), 0]] },
  4: { full: [v => rat(v).toFixed(1), v => rat(v).toFixed(2), v => `√(${v.mm} / 2) = ${rat(v).toFixed(1)}`],
    at: [[t('(½)m<c2> must be same for both gases'), 1], [v => `sqrt(${v.an}/1)`, 1]], max: [[v => String(v.an), 0], [v => (1 / rat(v)).toFixed(2), 0], [v => `√(2/${v.mm})`, 0], [t('they are at the same kelvin temperature'), 0]] },
};
const U3 = v => 1.5 * v.pa * 1e5 * v.va;
S.q3 = {
  0: { full: yes(['total kinetic energy associated with random motion of molecules; potential energy of molecules is zero', 'The sum of the random kinetic energies of the molecules. There is no potential energy.']),
    max: [[t('sum of the kinetic and potential energies of the molecules'), 0], [t('total kinetic energy of random motion and potential energy of molecules'), 1], [t('potential energy is not zero'), 0], [t('kinetic energy is zero and potential energy is random total'), 1]] },
  1: { full: [v => String(U3(v).toFixed(0)), v => `U = (3 / 2)pV = (3 / 2) × ${v.pas} × 10⁵ × ${v.vas} = ${U3(v).toFixed(0)} J`, ...forms(U3, 1)],
    at: [[t('U = 3/2 pV'), 1], [t('pV = NkT and U = (3/2)NkT'), 1], [v => `(3/2) x ${v.pas}e5 x ${v.vas}`, 1], [v => `1.5 × ${v.pas} × 10^5 × ${v.vas}`, 1]],
    max: [[t('U = 3/2 NkT'), 0], [t('pV = NkT'), 0], [v => String((v.pa * 1e5 * v.va).toFixed(0)), 0], [v => (U3(v) * 10).toFixed(0), 0], [v => `pV = ${v.pas}e5 x ${v.vas}`, 0]] },
  2: { full: [v => String(v.TB), v => `T = ${v.TB} K`], max: [[v => String(v.TA), 0], [v => (v.TA / v.kk).toFixed(0), 0]] },
  3: { full: [v => v.vc.toFixed(3), v => v.vc.toFixed(4), v => v.vc.toExponential(1) + ' m^3'], max: [[v => v.vas, 0], [v => (v.va / v.kk).toFixed(4), 0], [v => (v.vc + 0.002).toFixed(3), 0]] },
};
const E5 = v => -(1.6e-19 ** 2) / (4 * Math.PI * 8.85e-12 * v.rr * 1e-11);
S.q5 = {
  0: { full: yes(['potential is (defined as) zero at infinity; proton has a positive charge and so repels another positive charge; work is done on two (positive) charges to move them towards each other', 'Potential at infinity is zero. The proton is positive so it repels a positive test charge. Work is done by the two positive charges as they move apart from each other.', 'V = 0 at infinity, potential is zero at infinity, positive charges repel, work must be done to bring a positive charge from infinity']),
    max: [[t('the proton is positive'), 0], [t('the proton attracts the charge and no work is done'), 0], [t('work is done by the charges as they move together'), 0], [t('work is done on the charges as they move apart'), 0], [t('the electric field is zero at infinity'), 0]] },
  3: { full: [...forms(E5, 1), ...forms(E5, 2)], at: [[v => `EP = – (1.60 × 10⁻¹⁹)² / [4π × 8.85 × 10⁻¹² × (${v.rs} × 10⁻¹¹)]`, 1], [v => `-(1.6e-19)^2/(4 pi x 8.85e-12 x ${v.rs}e-11)`, 1]],
    max: [[v => (-E5(v)).toExponential(1), 0], [v => (E5(v) * 10).toExponential(1), 0], [v => `-(1.6e-19)^2/(4π x 8.85e-12 x (${v.rs}e-11)^2)`, 0], [v => `1.6e-19/(4π x 8.85e-12 x ${v.rs}e-11)`, 0]] },
};
const T6 = v => 2 * Math.PI / v.w, vr = v => v.V0 / Math.SQRT2, tau = v => v.Rk * v.Cu * 1e-3, vm = v => v.V0 * Math.exp(-v.td / tau(v));
S.q6 = {
  0: { full: yes(['conversion of a.c. to d.c.', 'changing alternating current into direct current']), max: [[t('conversion of d.c. to a.c.'), 0], [t('smoothing the voltage'), 0]] },
  1: { full: yes(['full-wave (rectification)', 'full wave']), max: [[t('half-wave'), 0]] },
  3: { full: [v => `ω = ${v.w} T = 2π / ${v.w} = ${v.Ts} s`, v => `2pi/${v.w} = ${v.Ts}`, v => `T=2×π/${v.w}=${T6(v).toFixed(3)}`, v => `f = ${v.w}/(2π), T = 1/f = ${v.Ts}`],
    at: [[v => `ω = ${v.w}`, 1], [v => `T = 2π/${v.w}`, 1]], max: [[v => v.Ts, 0], [v => `T = ${v.Ts} s`, 0], [v => `T = 2π/ω = ${v.Ts}`, 0], [v => `${v.V0} ${v.w} ${v.Ts}`, 0], [v => `V = ${v.V0} sin ${v.w}t so period is ${v.Ts} s`, 0]] },
  4: { full: [v => vr(v).toFixed(0), v => vr(v).toFixed(1), v => `${v.V0}/√2 = ${vr(v).toFixed(1)} V`], max: [[v => String(v.V0), 0], [v => (v.V0 / 2).toFixed(1), 0], [v => (v.V0 * Math.SQRT2).toFixed(0), 0]] },
  7: { full: [v => tau(v).toFixed(2), v => tau(v).toPrecision(2) + ' s', v => `${v.Rk} × 10³ × ${v.Cu} × 10⁻⁶ = ${tau(v).toPrecision(3)}`],
    at: [[t('time constant = RC'), 1], [t('τ = R × C'), 1], [v => `${v.Rk}e3 x ${v.Cu}e-6`, 1]], max: [[v => (tau(v) * 1000).toFixed(0), 0], [v => (tau(v) / 1000).toExponential(1), 0], [t('R/C'), 0]] },
  8: { full: [v => vm(v).toFixed(1), v => vm(v).toFixed(0), v => (v.V0 * Math.exp(-v.td / +tau(v).toPrecision(2))).toFixed(0)],
    at: [[v => `Vmin = ${v.V0} exp (–${v.td} / ${tau(v).toPrecision(2)})`, 1], [v => `${v.V0}e^(-${v.td}/${tau(v).toPrecision(2)})`, 1]],
    max: [[v => (v.V0 * Math.exp(v.td / tau(v))).toFixed(1), 0], [v => (v.V0 * (1 - Math.exp(-v.td / tau(v)))).toFixed(1), 0], [t('V = V0 e^(-t/RC)'), 0]] },
};
const phi = v => +v.Bm * 1e-3 * Math.PI * v.L * v.L, em = v => phi(v) * +v.f;
S.q7 = {
  0: { full: yes(['direction of induced e.m.f. such as to (produce effects that) oppose the change that caused it', 'The direction of the induced emf is such that it opposes the change producing it']),
    max: [[t('the induced emf is proportional to the rate of change of flux'), 0], [t('the direction of the induced emf does not oppose the change'), 1], [t('it opposes the change that caused it'), 0]] },
  1: { full: [...forms(phi, 1, '', ' Wb'), v => phi(v).toPrecision(3) + ' weber', v => (phi(v) * 1000).toFixed(1) + ' mWb', v => `Φ = BA = ${v.Bm} × 10⁻³ × π × ${v.L}² = ${phi(v).toPrecision(2)} Wb`],
    at: [[t('Φ = BA'), 1], [v => `${v.Bm} × 10⁻³ × π × ${v.L}²`, 2], [v => phi(v).toPrecision(2), 0]],
    max: [[v => phi(v).toPrecision(2) + ' T', 0], [v => phi(v).toPrecision(2) + ' Wb s^-1', 0], [v => (phi(v) * 1000).toPrecision(2) + ' Wb', 0], [v => `${v.Bm}e-3 x π x ${v.L} = ${(phi(v) / v.L).toPrecision(2)} Wb`, 0]] },
  2: { full: [v => em(v).toPrecision(2), v => (+phi(v).toPrecision(2) * +v.f).toPrecision(2) + ' V', v => `${phi(v).toPrecision(2)} / (1 / ${v.f}) = ${em(v).toPrecision(3)}`],
    at: [[t('e.m.f. = flux cut / time'), 1], [t('e.m.f. = Φf'), 1], [t('use the flux Φ found above'), 0], [v => `${phi(v).toPrecision(2)} / (1 / ${v.f})`, 1]], max: [[v => (phi(v) / +v.f).toPrecision(2), 0], [v => (em(v) * 2 * Math.PI).toPrecision(2), 0], [v => (em(v) * 4).toPrecision(2), 0]] },
  3: { full: yes(['force (due to current) causes anticlockwise moment (to oppose rotation); (from the LH rule) current is from O to X, so X is at the higher potential', 'The force on the rotor must oppose the motion. Current flows from O to X so X is at a higher potential']),
    max: [[t('force causes a clockwise moment, current is from X to O so O is at the higher potential'), 0], [t('X is at higher potential'), 0], [t('the force is anticlockwise. current from X to O so X is higher'), 1], [t('current from O to X so O is higher'), 0]] },
};
const lam = v => Math.LN2 / (+v.hl * 60), rate = v => lam(v) * +v.ms * 1e-6 / (v.A * 1.66e-27);
S.q8 = {
  0: { full: yes(['(radioactive) substance introduced into the body; substance absorbed by the tissues being studied', 'A radioactive chemical injected into the patient which is taken up by the organ being investigated']), max: [[t('a radioactive substance'), 0], [t('it is injected into the body'), 0], [t('a substance that traces things'), 0]] },
  1: { full: [v => `P = ${v.A}, R = 0, Q = ${v.Zm}, S = +1`, v => `P=${v.A} Q=${v.Zm} R=0 S=1`], at: [[v => `P = ${v.A} and R = 0`, 1], [v => `Q = ${v.Zm} and S = 1`, 1]], max: [[v => `P = ${v.A}, R = 1, Q = ${v.Z}, S = 0`, 0], [v => `P = ${v.A}, R = 0, Q = ${v.Z + 1}, S = -1`, 1]] },
  2: { full: yes(['(electron) neutrino', 'a neutrino']), max: [[t('antineutrino'), 0], [t('an electron anti-neutrino'), 0], [t('neutron'), 0]] },
  3: { full: yes(['number of nuclear disintegrations per unit time', 'the number of nuclei decaying per unit time']), max: [[t('the probability of decay per unit time'), 0], [t('how radioactive it is'), 0], [t('decay constant'), 0]] },
  4: { full: [...forms(lam, 2, '', ' s^-1'), v => `decay constant = ln 2 / (${v.hl} × 60) = ${lam(v).toExponential(2)} s⁻¹`, v => lam(v).toExponential(3) + ' /s'],
    at: [[v => `ln 2 / (${v.hl} × 60)`, 1], [v => lam(v).toExponential(2), 0]], max: [[v => (Math.LN2 / +v.hl).toPrecision(3) + ' s^-1', 0], [v => (lam(v) * 60).toPrecision(3) + ' min^-1', 0], [v => lam(v).toExponential(2) + ' min^-1', 0]] },
  5: { full: [...forms(rate, 2), v => `rate = (${lam(v).toExponential(2)}) × (${v.ms} × 10⁻⁶) / (${v.A} × 1.66 × 10⁻²⁷) = ${rate(v).toExponential(2)}`],
    at: [[v => `N = (${v.ms} × 10⁻⁶) / (${v.A} × 1.66 × 10⁻²⁷)`, 1], [t('A = λN'), 1], [v => `N = ${v.ms}e-6/(${v.A} x 1.66e-27), A = λN`, 2], [v => `(${lam(v).toExponential(2)}) × (${v.ms} × 10⁻⁶) / (${v.A} × 1.66 × 10⁻²⁷)`, 3]],
    max: [[v => (rate(v) * v.A).toExponential(2), 0], [v => (rate(v) / lam(v)).toExponential(2), 0], [v => (rate(v) * 60).toExponential(2), 0]] },
  6: { full: yes(['gamma photons', 'γ-photons']), max: [[t('beta particles'), 0], [t('electrons'), 0]], at: [[t('gamma photons produced when a positron meets an electron'), 1]] },
  7: { full: yes(['positron collides with electron (in body); annihilation results in their masses becoming photon energy', 'The positron meets an electron and they annihilate. Their mass is converted into two gamma photons.']), max: [[t('the positron decays'), 0], [t('a positron collides with an electron'), 1]] },
};
const k = v => v.kk;
S.q9 = {
  0: { full: yes(['emission of electrons (from a metal surface) when electromagnetic radiation is incident (on surface)', 'Electrons are emitted from a metal when em radiation shines on it']), max: [[t('electromagnetic radiation is emitted when electrons hit a metal'), 0], [t('emission of electrons when a metal is heated'), 1], [t('light hits a metal'), 0]] },
  1: { full: [v => `${k(v)}F`, v => `f = ${k(v)} F`, v => `threshold frequency = ${k(v)}F`, v => `${k(v)} × F`], max: [[v => 'F', 0], [v => `F/${k(v)}`, 0], [v => `${k(v)}Φ`, 0], [v => `1${k(v)}F`, 0], [v => `${k(v)}F/h`, 0]] },
  2: { full: yes(['Φ/F', 'h = Φ / F', 'Φ ÷ F', 'Planck constant = Φ/F']), max: [[t('F/Φ'), 0], [t('ΦF'), 0], [t('E/f'), 0], [t('Φ/2F'), 0], [t('2Φ/F'), 0]] },
};
S.q10 = {
  0: { full: yes(['recession of galaxy (from observer) causes emitted light to have increase in observed wavelength', 'light from a galaxy moving away has a decreased observed frequency']), max: [[t('a galaxy moving towards us has a shorter wavelength'), 0], [t('light turns red'), 0]] },
  1: { full: yes(['(distant) galaxies show redshift so galaxies are moving apart; galaxies moving apart means universe must be expanding']), max: [[t('the universe is big'), 0], [t('galaxies show blue shift so they are moving towards us and the universe is contracting'), 0]] },
  2: { full: yes(['the speed of recession is proportional to the distance of the galaxies from each other', 'more distant galaxies are receding faster']), max: [[t('speed is inversely proportional to distance'), 0], [t('galaxies are distant'), 0], [t('more distant galaxies are slower'), 0]] },
  3: { full: yes(['more distant galaxies represent further back in time; a long time ago, all matter in the universe must have been very close together', 'a long time ago all matter was close together and was moving apart very fast', 'a long time ago, all matter in the universe must have been moving apart very fast. more distant galaxies are further back in time']),
    at: [[t('a long time ago, all matter in the universe must have been very close together'), 1]], max: [[t('the universe started with a big bang'), 0]] },
};
