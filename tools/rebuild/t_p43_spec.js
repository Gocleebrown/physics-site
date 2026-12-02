// ##v1 test specs for 9702_w25_p43 (see t_p43.js). v = params + computed values of the version just built.
const S = {}; module.exports = S;
const mant = (x, d) => { const e = Math.floor(Math.log10(Math.abs(x))); return [(x / Math.pow(10, e)).toFixed(d), e]; };
const T = {
  e: (x, d) => { const [m, e] = mant(x, d); return m + 'e' + e; },
  x10: (x, d) => { const [m, e] = mant(x, d); return m + ' x 10^' + e; },
  times: (x, d) => { const [m, e] = mant(x, d); return m + '×10^' + e; },
  sup: (x, d) => { const [m, e] = mant(x, d); return m + ' × 10' + String(e).replace('-', '⁻').replace(/[0-9]/g, c => '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]); },
  star: (x, d) => { const [m, e] = mant(x, d); return m + '*10^' + e; },
};
S.T = T;
const forms = (x, d) => Object.values(T).map(f => f(x, d));

S['9702_w25_p43_q2'] = {
  0: { full: [() => 'Work is done on the system and thermal energy is supplied to the system', () => 'work done on or by the system; heat transferred to or from the system', () => '1 work done by the system 2 heating the system'],
       notfull: [() => 'work is done on the system', () => 'thermal energy is supplied'],
       zero: [() => 'the volume of the gas changes', () => 'the temperature changes', () => 'the internal energy changes', () => 'the pressure increases'] },
  1: { full: [() => 'No thermal energy is transferred because there is no time. Work is done on the gas to compress it. So the internal energy increases and the temperature increases.',
                () => 'adiabatic so Q = 0; work is done on the air; the internal energy of the air rises so it gets hot', () => 'no heat is lost as it is done quickly. Work done on the gas. Increase in internal energy so temperature rises'],
       notfull: [() => 'work is done on the gas', () => 'no heat is transferred, work is done by the gas, internal energy increases', () => 'the internal energy increases'],
       zero: [() => 'friction in the pump makes it hot', () => 'work is done by the gas, internal energy decreases and temperature falls', () => 'the gas is compressed'],
       max: [[() => 'work is done on the gas and the internal energy increases', 2]] },
  2: { full: [() => 'The molecular separation increases. The potential energy of the molecules increases. The kinetic energy stays the same so the temperature does not change.',
                () => 'molecules move further apart; increase in potential energy; average kinetic energy is constant', () => 'distance between the molecules increases, potential energy rises and there is no change in kinetic energy'],
       notfull: [() => 'potential energy increases', () => 'the separation increases and the potential energy increases'],
       zero: [() => 'kinetic energy increases and potential energy stays constant', () => 'the molecules move faster', () => 'the temperature stays at 100 because it is boiling'],
       max: [[() => 'potential energy increases and kinetic energy increases', 1], [() => 'kinetic energy increases while the potential energy remains the same and the separation decreases', 0]] },
};

S['9702_w25_p43_q3'] = {
  0: { full: [() => 'force per unit mass', () => 'The force acting per unit mass on a small mass at that point', () => 'the force on a mass of 1 kg'],
       zero: [() => 'force per unit charge', () => 'force per unit positive charge', () => 'the gravitational force', () => 'mass per unit force'] },
  1: { full: [() => 'F = GMm/x² so g = F/m = GM/x² where G is the gravitational constant', () => 'F = GMm/x^2; g = F/m = GM/x^2; G = gravitational constant', () => 'F=GMm/x2 then g=F/m=GM/x2, G is the universal gravitational constant'],
       notfull: [() => 'F = GMm/x^2', () => 'g = GM/x^2', () => 'g = GM/x^2 and G is a constant'],
       zero: [() => 'g = F/m', () => 'g = GM/x', () => 'gravitational constant', () => 'it is inversely proportional to x'] },
  3: { full: [v => `The fields are in opposite directions and the field at Q is ${v.n} times the field at P`, v => `opposite direction; ${v.nw} times stronger`, v => `field at Q is ${v.n}x that at P and points the other way, opposite directions`],
       notfull: [v => `the field at Q is ${v.n} times the field at P`, () => 'the fields are in opposite directions', v => `opposite directions, ${v.k} times smaller`, v => `same direction and ${v.n} times larger`],
       zero: [v => `the fields are in the same direction and the field at Q is ${v.n} times smaller`, () => 'Q is closer so the field is bigger'] },
};

S['9702_w25_p43_q4'] = {
  0: { full: [() => '-273.15', () => '−273.15 °C', () => 'absolute zero is -273.15 °C', () => '-273.15 C'],
       zero: [() => '273.15', () => '-273', () => '0', () => '-273.1', () => '273'] },
  1: { full: [() => '0 K', () => '0K', () => '0 kelvin', () => 'zero kelvin', () => 'absolute zero is 0 K', () => 'T = 0 K'],
       zero: [() => '0', () => '-273.15 K', () => '0 °C', () => '273 K', () => 'zero', () => '0 C'] },
  2: { full: [() => 'ideal gas', () => 'it is an ideal gas', () => 'the gas is ideal'],
       zero: [() => 'real gas', () => 'non-ideal', () => 'the gas is not ideal', () => 'it is not an ideal gas', () => 'a gas'] },
  3: { full: [v => `pV = NkT, N = pV/kT = ${v.Y2}/8.0e-21 = ${T.e(v.N, 1)}`, v => forms(v.N, 1)[1], v => forms(v.N, 1)[2], v => forms(v.N, 1)[3], v => forms(v.N, 1)[4], v => T.e(v.N * 1.02, 2), v => T.e(v.N * 0.98, 2)],
       notfull: [() => 'pV = NkT', () => 'N = pV/kT'],
       zero: [v => T.e(v.N * 1.06, 2), v => T.e(v.N * 1e-2, 1), v => T.e(v.N * 0.9, 1), v => `${v.Y2}`] },
  4: { full: [v => `n = N/NA = ${v.n2}`, v => `${v.n3} mol`, v => `${(v.n * 1.02).toPrecision(2)}`, v => `n = ${T.e(v.N, 1)}/6.02e23 = ${v.n2}`],
       zero: [v => `${(v.n * 10).toPrecision(2)}`, v => `${(v.n / 10).toPrecision(2)}`, v => `${T.e(v.N, 1)}`] },
  5: { full: [v => `${v.mu2}`, v => `${v.mu3} u`, v => `½ m <c²> = 3/2 kT, m = 3kT/c^2 = 3 × ${v.kTe}/${v.cc}^2 = ${v.mke} kg, m = ${v.mke}/1.66e-27 = ${v.mu2} u`, v => `1/2 m <c2> = 3/2 kT; ${v.mke} kg; ${v.mke} / 1.66 x 10^-27 = ${v.mu2}`],
       notfull: [v => `m = ${v.mke} kg`, v => `m = ${v.mke} u`, v => `1/2 m <c^2> = 3/2 kT`, v => `m = ${v.mke} kg = ${v.mke}/1.66e-27`.replace(/= .*/, '')],
       zero: [v => `${(v.mu * 2).toPrecision(2)}`, v => `${(v.mu * 1.5).toPrecision(2)}`, () => '1.66e-27', v => `${(v.mu / 10).toPrecision(2)}`] },
};

S['9702_w25_p43_q5'] = {
  0: { full: [() => 'The work done per unit positive charge in moving a small positive charge from infinity to that point', () => 'work done per unit charge to bring a positive test charge from infinity to the point'],
       notfull: [() => 'work done per unit charge', () => 'from infinity, positive'],
       zero: [() => 'force per unit charge', () => 'energy per unit mass', () => 'the potential energy'] },
  1: { full: [v => `V = (1.60e-19/(4π×8.85e-12)) × (1/(${v.x1}e-12) − 1/(${v.xr}e-12)) = ${v.V1s} V`, v => `V = 1.60 × 10^-19/(4π × 8.85 × 10^-12 × ${v.x1} × 10^-12) − 1.60 × 10^-19/(4π × 8.85 × 10^-12 × ${v.xr} × 10^-12) = ${v.V1s} V`, v => `kq/r: 8.99e9 × 1.60e-19 × (1/${v.x1}e-12 − 1/${v.xr}e-12) = ${v.V1s}`],
       notfull: [v => `V = (1.60e-19/(4π×8.85e-12)) × (1/(${v.x1}e-12) − 1/(${v.xr}e-12))`],
       zero: [v => `${v.V1s}`, v => `${v.V1s} V`, v => `${v.V1s}, ${v.dd} pm, ${v.x1} pm`, () => '1.60e-19 and 8.85e-12', v => `${v.V1s} 8.85e-12 1.60e-19`, v => `V = Q/4πε0r = ${v.V1s}`, v => `${(v.V1 * 2).toPrecision(2)} 8.85e-12 1.60e-19 ${v.x1}e-12`] },
  2: { full: [v => `V = 1.60e-19/(4π×8.85e-12) × (1/${v.x2}e-12 − 1/${v.xr2}e-12) = ${v.V2s} V`, v => `${v.V2s}`, v => `${v.V23}`],
       notfull: [() => 'V = Q/4πε0r'],
       zero: [v => `${(v.V2 * 2).toPrecision(2)}`, v => `${(v.V2 / 2).toPrecision(2)}`, v => `${v.V1s}`] },
};

S['9702_w25_p43_q6'] = {
  1: { full: [v => `E = 1/2 C V^2, V = sqrt(2E/C) = ${v.Vs} V`, v => v.Vs, v => v.V3 + ' V'],
       notfull: [() => 'E = 1/2 C V^2'],
       zero: [v => (v.V * 2).toPrecision(2), v => (v.V / 2).toPrecision(2), v => (v.V * v.V).toPrecision(2)] },
  2: { full: [v => v.Qe2, v => `Q = CV = ${v.C}e-6 × ${v.Vs} = ${v.Qe3} C`, v => forms(v.Q, 1)[1], v => forms(v.Q, 1)[2], v => forms(v.Q, 1)[3], v => forms(v.Qb, 2)[4]],
       notfull: [() => 'Q = CV'],
       zero: [v => T.e(v.Q * 10, 1), v => T.e(v.Q * 1.5, 1), v => T.e(v.Q / 1000, 1)] },
  3: { full: [v => v.EAl[0], v => `Q is unchanged. C = ${v.C} + ${v.C2} = ${v.Ct} μF. E = Q²/2C = ${v.EAl[1]} mJ`, v => `${v.EAl[0]} mJ`, v => `${v.EAl[v.EAl.length - 1]}`, v => `E = (${v.Qe3})^2/(2 × ${v.Ct}e-6) = ${v.EAl[1]} mJ`],
       notfull: [() => 'total charge is unchanged', v => `C = ${v.Ct} μF`, v => `total charge unchanged and total capacitance ${v.Ct} μF`],
       zero: [v => `${(v.Et * 2).toPrecision(2)}`, v => `${v.E}`, v => `${(v.Et / 2).toPrecision(2)}`, v => `${(v.Et * 10).toPrecision(2)}`] },
};

S['9702_w25_p43_q7'] = {
  0: { full: [() => 'The induced e.m.f. is directly proportional to the rate of change of magnetic flux linkage', () => 'emf proportional to rate of change of flux'],
       notfull: [() => 'induced e.m.f. is proportional to the magnetic flux', () => 'rate of change of flux'],
       zero: [() => 'force on a current in a magnetic field', () => 'the emf opposes the change', () => 'current proportional to resistance'] },
  1: { full: [v => `flux = e.m.f. × time = ${v.em} × ${v.t} = ${v.Ph2} Wb`, v => `${v.Ph3} Wb`],
       notfull: [v => `flux = emf x time = ${v.em} x ${v.t}`, v => `${v.Ph2}`],
       zero: [() => 'Wb', v => `${(v.Ph * 2).toPrecision(2)} Wb`, v => `${(v.Ph / 10).toPrecision(2)} Wb`] },
  2: { full: [v => `${v.Ae2}`, v => `A = ${v.Ph2}/${v.B}e-6 = ${v.Aes} m^2`],
       notfull: [() => 'A = flux / B'],
       zero: [v => `${(v.Ae * 2).toPrecision(2)}`, v => `${(v.Ae * 10).toPrecision(2)}`, ] , },
  3: { full: [v => `${v.v2}`, v => `v = ${v.Aes}/(${v.t}×${v.w}) = ${v.vs} m/s`],
       notfull: [() => 'v = A / (t w)'],
       zero: [v => `${(v.v * 2).toPrecision(2)}`, v => `${(v.v / 10).toPrecision(2)}` ] },
  4: { full: [v => `The force on the current opposes the motion so it is backwards. By Fleming's left-hand rule the current flows from ${v.lo} to ${v.hi} in the wings. The wings act like a source so the current inside goes from negative to positive: ${v.hi} is at the higher potential.`],
       notfull: [() => 'the force opposes the motion', v => `current flows from ${v.lo} to ${v.hi}`],
       zero: [v => `current flows from ${v.hi} to ${v.lo}`, v => `${v.hi} is higher`, () => 'the aircraft is flying fast'] },
};

S['9702_w25_p43_q8'] = {
  0: { full: [() => 'A photon is a packet (quantum) of energy of electromagnetic radiation'],
       notfull: [() => 'a quantum of electromagnetic radiation', () => 'a packet of energy', () => 'electromagnetic radiation'],
       zero: [() => 'a particle with mass', () => 'a charged particle', () => 'a nucleus'] },
  1: { full: [v => `${v.m5a}`, v => `${v.m5b}`],
       notfull: [() => 'E = mc^2'],
       zero: [v => `${(v.dm * 2).toPrecision(2)}`, v => `${(v.dm / 10).toPrecision(2)}` ] },
  2: { full: [v => `${v.lam2}`, v => `${v.lam3}`],
       notfull: [],
       zero: [v => `${(v.lam * 2).toPrecision(2)}`, v => `${(v.lam / 10).toPrecision(2)}`, () => 'lambda = hc/E'] },
  3: { full: [() => 'The gamma photon has less energy than calculated because the thorium has kinetic energy, so the true wavelength is larger (longer)'],
       notfull: [],
       zero: [() => 'the true wavelength is smaller', () => 'the thorium nucleus is heavy', () => 'the wavelength is the same'] },
  4: { full: [() => 'An antineutrino is emitted in beta decay and shares the energy with the beta particle, so the beta energy varies; the gamma has a single energy so only one wavelength'],
       notfull: [() => 'a neutrino is emitted', () => 'the energy varies'],
       zero: [() => 'no neutrino is emitted', () => 'a proton is emitted', () => 'the gamma radiation varies'] },
};

S['9702_w25_p43_q10'] = {
  0: { full: [() => 'The product of density and speed of sound (ultrasound) in the medium', () => 'density multiplied by the speed of ultrasound'],
       notfull: [() => 'density', () => 'speed of sound'],
       zero: [() => 'pressure divided by speed', () => 'the intensity of the wave', () => 'the loudness'] },
  1: { full: [() => 'The ultrasound waves cause the crystal to vibrate; the vibrations induce an e.m.f. (potential difference) across the crystal'],
       notfull: [() => 'the crystal vibrates', () => 'a potential difference is produced'],
       zero: [() => 'the crystal emits light', () => 'ultrasound is reflected'] },
  2: { full: [v => `${v.ir2}`, v => `${v.ir3}`],
       notfull: [],
       zero: [v => `${(v.IR * 2).toPrecision(2)}`, v => `${(v.IR / 10).toPrecision(2)}`, () => '(Z1 - Z2)^2/(Z1 + Z2)^2'] },
  3: { full: [() => 'The impedances (Z values) of tissue and water are similar so most of the ultrasound is transmitted and little is reflected'],
       notfull: [() => 'the impedances are similar', () => 'most of the ultrasound is transmitted'],
       zero: [() => 'most is reflected', () => 'the impedances are very different', () => 'all of it is absorbed'] },
};
