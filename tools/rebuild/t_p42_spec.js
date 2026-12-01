// ##v1 test specs for 9702_w25_p42 (see t_p42.js)
const S = {};
module.exports = S;
// number typed in standard form in several ways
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

S['9702_w25_p42_q2'] = {
  0: { full: [() => 'The force between two point masses is directly proportional to the product of their masses and inversely proportional to the square of their separation.',
                () => 'Gravitational force is proportional to the product of the masses and is inversely proportional to the distance squared between them',
                () => 'force is proportional to m1m2 and inversely proportional to r^2'],
       notfull: [() => 'The force is proportional to the product of the masses', () => 'The force is inversely proportional to the square of the distance'],
       zero: [() => 'force is proportional to the square of the distance', () => 'gravity pulls objects towards the earth', () => 'The force is proportional to the sum of the masses and inversely proportional to the distance',
              () => 'force is inversely proportional to the product of the masses'],
       max: [[() => 'force is proportional to the product of masses', 1]] },
  1: { full: [() => 'molecules are in continuous random motion; collisions are perfectly elastic',
                () => 'The molecules have negligible volume compared with the volume of the gas and collisions are instantaneous',
                () => '1 random motion 2 elastic collisions', () => 'they move randomly in random motion and the time of collision is negligible'],
       zero: [() => 'the molecules attract each other', () => 'collisions are inelastic', () => 'the gas has a large volume', () => 'The molecules have negligible mass'],
       notfull: [() => 'random motion', () => 'random motion and moving randomly']},
  2: { full: [v => `pV = nRT so p = nRT/V = ${v.nm}×8.31×${v.T}/(${v.Vp}×10^-4) = ${T.e(v.p, 2)} Pa`, v => forms(v.p, 2)[1] + ' Pa', v => forms(v.p, 2)[3], v => String(Math.round(v.p)) + ' Pa', v => T.e(v.p, 3)],
       zero: [v => T.e(v.p * 1e4, 2), v => T.e(v.p / 10, 2), v => T.e(v.p * 1e-4, 2), v => T.e(v.p * 1.06, 2)],
       notfull: [v => 'pV = nRT, p = nRT/V = ' + T.e(v.p * 1e4, 2)],
       paper: { nm: 0.0160, T: 282, Vp: 1.87 }, paperFull: ['pV = nRT p = (0.0160 x 8.31 x 282)/(1.87 x 10^-4) = 2.01 x 10^5 Pa', '2.01e5', '2.0e5', '201000'] },
  3: { full: [v => `N = ${v.nm}×6.02e23, d = cube root(V/N) = ${T.e(v.d, 1)} m`, v => T.e(v.d, 1), v => T.times(v.d, 2), v => T.e(+v.de1, 0), v => T.sup(v.d, 2)],
       zero: [v => T.e(v.V / v.N, 2), v => T.e(v.d * 10, 1), v => T.e(Math.sqrt(v.V / v.N), 1), v => T.e(v.d * 1.9, 1)],
       paper: { nm: 0.0160, T: 282, Vp: 1.87 }, paperFull: ['2.7e-9 m', '2.7 x 10^-9 m', '3e-9 m', '3 x 10^-9'] },
  4: { full: [v => `F = Gm^2/d^2 = ${T.e(v.F, 1)} N`, v => T.e(v.Fxe ? +v.Fxe : v.Fx, 2), v => T.times(+v.F1e, 1), v => T.e(v.F, 2)],
       zero: [v => T.e(v.F * 1e10, 1), v => T.e(v.F * Math.pow(v.d2, 2) / v.d2, 1), v => T.e(6.67e-11 * 3.34e-27 / (v.d2 * v.d2), 1)],
       paper: { nm: 0.0160, T: 282, Vp: 1.87 }, paperFull: ['1.0 x 10^-46 N', '1.0e-46', '1e-46'] },
  5: { full: [v => `weight = mg = ${T.e(v.W, 1)} N which is much larger than the force ${T.e(v.F, 1)} N so the force is negligible and the assumption is supported`,
                v => `mg = ${T.e(v.W, 2)} N, the gravitational force is far smaller than this so it is consistent with the assumption`],
       zero: [v => `weight is ${T.e(v.W, 1)} N and the force is ${T.e(v.F, 1)} N`, v => 'the gravitational force is negligible so it is consistent', v => `weight ${T.e(v.W, 1)} N, force is much smaller so it is inconsistent with the assumption`,
              v => `weight ${T.e(v.W, 1)} N much bigger but this is not consistent`] },
};

S['9702_w25_p42_q3'] = {
  0: { full: [() => 'They are at the same temperature so there is no net transfer of thermal energy between them', () => 'same temperature and no net heat flow between them', () => 'the objects have the same temperature; there is no net flow of energy'],
       notfull: [() => 'They are at the same temperature', () => 'there is no net transfer of thermal energy'],
       zero: [() => 'they have different temperatures', () => 'they are touching each other', () => 'there is no net force on them'] },
  1: { full: [() => 'density', () => 'The density of the liquid', () => 'the liquid density is used with g and h'],
       zero: [() => 'viscosity', () => 'the specific heat capacity', () => 'the volume of the liquid'] },
  2: { full: [() => 'It has a large response time and it is bulky', () => 'it takes a long time to reach equilibrium and it changes the temperature of the environment',
                () => 'cannot measure rapidly changing temperatures; cannot measure the temperature of small objects', () => 'bulky and difficult to read; slow to respond'],
       max: [[() => 'it is slow to respond and takes a long time to reach equilibrium', 1], [() => 'bulky, awkward, cumbersome and heavy', 1]],
       zero: [() => 'it is very accurate', () => 'it is expensive and made of glass', () => 'the gas is hot', () => 'it uses mercury']},
  3: { full: [() => 'to calibrate other thermometers', () => 'for a temperature that is constant over time', () => 'measuring a substance with a large mass'],
       zero: [() => 'measuring the temperature of a small insect', () => 'when the temperature changes rapidly', () => 'in a freezer']},
  4: { full: [v => `T = 273 × ${v.d1s}/${v.d2s} = ${v.Tks} K, θ = ${v.Tks} − 273 = ${v.thm} °C`, v => `${v.ths}`, v => `θ = ${v.ths} °C`, v => `${(v.th).toFixed(1)}`, v => `${v.th.toFixed(2)} °C`, v => `${(273.15*v.d1/v.d2-273.15).toFixed(1)}`],
       zero: [v => `${(-v.th).toFixed(0)}`, v => `${(v.th/10).toFixed(1)}`, v => `${(v.th*2).toFixed(0)}`],
       notfull: [v => `θ = ${(v.Tks)} °C`, v => `T = 273 × ${v.d1s}/${v.d2s} = ${v.Tks} K`, v => `0 °C = 273 K, so θ = ${(v.th*1.4).toFixed(0)}`],
       paper: { Xp: 2.31, h0p: 8.69, hp: 7.83 }, paperFull: ['T = 273 x (7.83 - 2.31)/(8.69 - 2.31) = 236 K, theta = 236 - 273 = -37 C', '-37', '−37 °C', '-36.8'] },
};

S['9702_w25_p42_q6'] = {
  0: { full: [() => 'The force per unit positive charge', () => 'force per unit positive charge at that point', () => 'force acting on a unit positive charge'],
       zero: [() => 'force per unit mass', () => 'force per unit charge', () => 'the force on a positive mass', () => 'the region where a charge feels a force'] },
  2: { full: [v => `C = Q/V so V = Q/C = ${v.Q}/${v.C} = ${v.Vs} V`, v => `${v.Vs}`, v => `${v.V3} V`, v => `${v.V.toFixed(4)}`],
       zero: [v => `${(v.V * 10).toPrecision(2)}`, v => `${(v.V * 7).toPrecision(2)}`, v => `${(v.V * 1e3).toPrecision(2)}`],
       notfull: [v => `V = Q/C = ${(v.V * 1.3).toPrecision(2)}`],
       paper: { Cp: 69, Qp: 83 }, paperFull: ['V = Q/C = 83/69 = 1.2 V', '1.2'] },
  3: { full: [v => `V = Q/4πε0r so r = ${v.Q}e-12/(4π×8.85e-12×${v.Vs}) = ${v.rs} m`, v => `${v.rs} m`, v => `${v.rbs}`, v => `r = ${v.r3} m`, v => `${v.r.toFixed(4)}`],
       zero: [v => `${(v.r * 10).toPrecision(2)}`, v => `${(v.r / 10).toPrecision(2)}`, v => `${(v.r * 1.5).toPrecision(2)}`, v => `${(v.r * 1e12).toPrecision(2)}`],
       notfull: [v => `V = Q/4πε0r so r = ${(v.r * 1.5).toPrecision(2)} m`],
       paper: { Cp: 69, Qp: 83 }, paperFull: ['r = 83e-12/(4π x 8.85e-12 x 1.2) = 0.62 m', '0.62 m', '0.620'] },
  4: { full: [v => `E = Q/4πε0r^2 = ${v.Es} N C^-1`, v => `${v.Es} N/C`, v => `${v.Es} V m-1`, v => `${v.Ebs} N C⁻¹`, v => `${v.Ecs} V/m`, v => `${v.Es} newton per coulomb`],
       zero: [v => `${v.Es}`, v => `${v.Es} N m`, v => `${(v.E * 10).toPrecision(2)} N C^-1`, v => `${(v.E * 0.1).toPrecision(2)} N/C`, v => `${v.Es} J C^-1`],
       notfull: [v => `E = Q/4πε0r^2 = ${(v.E * 1.5).toPrecision(2)} N C^-1`],
       paper: { Cp: 69, Qp: 83 }, paperFull: ['E = Q/4πε0r^2 = 1.9 N C-1', '1.9 N/C', '1.9 V/m', '1.94 N C^-1'] },
  5: { full: [v => `Q = Q0 e^(-t/RC), t = RC ln(${v.Q}/${v.Qf}) = ${T.e(v.t, 1)} s`, v => `${T.e(v.t, 1)} s`, v => `${T.times(v.t, 1)}`, v => `${T.x10(v.t, 2)} s`, v => `${T.sup(v.t, 1)} s`, v => `${v.t.toFixed(5)}`],
       zero: [v => `${(v.t * 1e3).toPrecision(2)}`, v => `${T.e(v.t * 10, 1)}`, v => `${T.e(v.t / 10, 1)}`, v => `${T.e(v.tau * 3.3, 1)}`, v => `${T.e(v.tau * Math.log(v.Qf / v.Q) * 1.9, 1)}`],
       notfull: [v => `t = RC ln(Q0/Q) = ${T.e(v.t * 2, 1)} s`],
       paper: { Cp: 69, Qp: 83, Rp: 120, Qfp: 26 }, paperFull: ['t = RC ln(Q0/Q) = 120e6 x 69e-12 x ln(83/26) = 9.6 x 10^-3 s', '9.6e-3', '9.6×10⁻³ s', '0.0096'] },
};

const Wk = ['W', ' watts', ' J s-1', ' J/s'];
S['9702_w25_p42_q9'] = {
  0: { full: [() => 'The difference between the mass of the nucleus and the mass of its constituent nucleons when they are separated to infinity',
                () => 'The mass of the individual nucleons separated completely minus the mass of the nucleus', () => 'mass of the nucleus is less than the mass of the nucleons when completely separated, the difference is the mass defect'],
       notfull: [() => 'The difference between the mass of the nucleus and the mass of the nucleons'],
       zero: [() => 'The energy released when a nucleus is formed', () => 'the mass of the nucleus', () => 'when nucleons are separated to infinity', () => 'the total mass of the nuclei'] },
  1: { full: [v => `Δm = 2×2.013553 − 4.001505 = 0.025601 u; E = Δm c² = 0.025601×1.66e-27×(3.00e8)^2 = ${T.e(v.E1, 2)} J; total ${T.e(v.Et, 2)} J`, v => T.e(v.Et, 2) + ' J', v => T.times(v.Et, 2), v => T.sup(v.Et, 2) + ' J', v => T.e(v.Et2, 2),
                v => T.e(v.Et, 3)],
       zero: [v => T.e(v.Et * 1e3, 2), v => T.e(v.Et / 6.02e23 * 0.2, 2), v => T.e(v.Et * 2, 2), v => T.e(v.Et / 1.66e-27, 2)],
       notfull: [v => T.e(v.E1, 2) + ' J', v => `Δm = 0.025601 u so E = mc^2 = ${T.e(v.E1 * 1.5, 2)} J`, v => 'Δm = 0.025601'],
       paper: { nmp: 1.00 }, paperFull: ['2.30e12 J', '2.30 x 10^12 J', 'm = 2x2.013553 - 4.001505 = 0.025601 u; E = c^2 m = 0.025601 x 1.66e-27 x (3.00e8)^2 = 3.82e-12 J; x 6.02e23 = 2.30e12 J'] },
  2: { full: [v => `L = c^2 dm/dt = ${v.rp}e11×(3.00e8)^2 = ${T.e(v.L, 2)} W`, v => `${T.e(v.L, 2)} W`, v => `${T.times(v.L, 2)} J/s`, v => `${T.sup(v.L, 2)} W`, v => T.e(v.L, 3) + 'W', v => `${T.e(v.L, 2)} J s-1`],
       zero: [v => `${T.e(v.L, 2)}`, v => `${T.e(v.L, 2)} N`, v => `${T.e(v.L * 1e3, 2)} W`, v => `${T.e(v.L / 3e8, 2)} W`, v => `${T.e(v.L, 2)} kW`, v => `${T.e(v.L, 2)} MW`],
       notfull: [v => `L = c^2 dm/dt = ${T.e(v.L / 3, 2)} W`],
       paper: { rp: 1.09 }, paperFull: ['9.81e27 W', '9.81 x 10^27 W', 'L = 1.09e11 x (3.00e8)^2 = 9.81 x 10^27 W'] },
  3: { full: [v => `L = 4πr²σT^4 so T = ${T.e(v.T, 2)} K`, v => `${Math.round(v.T)} K`, v => `T = ${T.e(v.Tx, 3)} K`, v => `${T.e(v.T, 2)}`],
       zero: [v => `${T.e(v.T * 100, 2)}`, v => `${T.e(Math.pow(v.T, 4), 2)}`, v => `${T.e(v.T / 10, 2)}`, v => `${T.e(Math.sqrt(v.T), 2)}`],
       notfull: [v => `L = 4πr²σT⁴ so T = ${T.e(v.T * 1.5, 2)} K`],
       paper: { Rp: 1.19, rp: 1.09 }, paperFull: ['T = 9930 K', '9.93e3 K', '9.93 x 10^3', 'L = 4πr^2σT^4; 9.81e27 = 4π x 5.67e-8 x (1.19e9)^2 x T^4; T = 9930 K'] },
  4: { full: [() => 'Standard candles have a known luminosity. The radiant flux intensity from the candle is measured on the Earth. The distance is found from F = L/(4πd^2).',
                () => 'The luminosity of a standard candle is known, the intensity received at Earth is measured and the inverse square law gives the distance'],
       notfull: [() => 'standard candles have known luminosity', () => 'the intensity measured on Earth is used with the inverse square law'],
       zero: [() => 'standard candles are stars of unknown luminosity', () => 'the luminosity is not known but the redshift is measured', () => 'they are very bright', () => 'the galaxy moves away from us']}
};
const P10v = v => ({});
S['9702_w25_p42_q10'] = {
  0: { full: [() => 'the difference in degrees of blackening', () => 'The difference in blackening between different parts of the image', () => 'difference between the degrees of blackening on the image'],
       zero: [() => 'how dark the image is', () => 'the sharpness of the image', () => 'the degree of blackening', () => 'the intensity of the X-rays'] },
  1: { full: [v => `I = I0 exp(-μx) = I0 exp(-${v.xts}×${v.mus}) = ${v.IBd} I0`, v => `I = I0 e^(-${v.mus} x ${v.xts}) = ${v.IBd} I0`, v => `μx = ${v.prods}, I/I0 = e^-${v.prods} = ${v.IBd}`, v => `${v.mus}*${v.xts} = ${v.prods}, so I = ${v.IBd} I0`],
       zero: [v => `${v.IBd}`, v => `${v.IBd} I0`, v => `I = I0 exp(−μx) = ${v.IBd}I0`, v => `The intensity in B is ${v.IBd} I0 as it only passes through P of thickness ${v.xts} cm and μ = ${v.mus}`, v => `${v.IBd} ${v.xts} ${v.mus} ${v.IAd}`, v => `I = I0 e^(−μx) so I = ${v.IBd} I0`],
       paper: { mupp: 0.35, dmup: 0.43, xtp: 5.8, xQp: 2.1 }, paperFull: ['I = I0 exp(-5.8 x 0.35) = 0.13 I0', 'exp(-2.03) = 0.13 I0', '0.35 x 5.8 = 2.03 so 0.13 I0'] },
  2: { full: [v => `${v.IAd} = exp{-[(${v.mus}×${v.xPs}) + ${v.xQs} μ]}; ln(1/${v.IAd}) = ${v.lnAs}; μ = ${v.muAs} cm-1`, v => `${v.muAs}`, v => `${v.muAs} cm^-1`, v => `${v.muA3}`],
       zero: [v => `${(v.muA * 2).toPrecision(2)}`, v => `${(v.muA / 2).toPrecision(2)}`, v => `${(v.muA * 10).toPrecision(2)}`, v => `${v.muQ}`.replace(/^/, '') && `${(v.muA * 1.3).toPrecision(2)}`],
       notfull: [v => `${v.IAd} = exp{-[(${v.mus}×${v.xPs}) + ${v.xQs} μ]} so μ = ${(v.muA * 1.5).toPrecision(2)}`, v => `ln(${v.IAd}) = -${v.lnAs}`],
       paper: { mupp: 0.35, dmup: 0.43, xtp: 5.8, xQp: 2.1 }, paperFull: ['0.78', '0.053 = exp{-[(0.35 x 3.7) + 2.1 mu]}, mu = 0.78 cm^-1'] },
  3: { full: [v => `the intensities differ by a factor of only ${v.rats}, so the contrast is poor`, v => `${v.IBd}/${v.IAd} = ${v.rats} which is small so there is little difference in blackening`, v => `ratio of intensities is only ${v.rat3}`],
       zero: [v => 'the difference between the intensities is large', () => 'the X-rays are absorbed by the structure', v => `the factor is ${v.rats}`, v => `the intensities differ by a factor of ${v.rats} so the contrast is high`, v => `the difference is ${v.rats} so it is a large difference`] },
  4: { full: [() => 'The structure is scanned in thin slices. Many scans of each slice are taken from different angles. This is repeated for all the slices and a computer compiles the data into a 3D image.',
                () => 'thin sections are scanned from different directions; the scans are repeated for every section and combined to give a three-dimensional image'],
       max: [[() => 'thin slices, slices, sections, layers', 1], [() => 'from different angles around the patient, many angles, different directions', 1], [() => 'repeated for each slice and then combined by a computer into a 3D image', 2]],
       zero: [() => 'X-rays pass through the body', () => 'the X-rays are absorbed by dense materials', () => 'contrast medium is injected']},
};

S['9702_w25_p42_q5'] = {
  0: { full: [() => 'The graph is a straight line through the origin so a is proportional to x. The gradient is negative so a is always in the opposite direction to x.',
                () => 'straight line through the origin shows acceleration is directly proportional to displacement; negative gradient shows acceleration is opposite to the displacement'],
       notfull: [() => 'The graph is a straight line through the origin so a is proportional to x', () => 'negative gradient so a is opposite to x'],
       zero: [() => 'the graph is a curve', () => 'acceleration is constant', () => 'the line goes up', () => 'it is a sine wave'] },
  1: { full: [v => `a0 = ω²x0 so ω² = ${v.a0}/${v.x0}; T = 2π/ω = ${v.Ts} s`, v => `${v.Ts}`, v => `T = ${v.T3} s`, v => `${v.T.toFixed(3)} s`, v => `ω = sqrt(${v.a0}/${v.x0}) = ${v.oms}, T = 2π/ω = ${v.Ts}`],
       zero: [v => `${(v.T * 2).toPrecision(2)}`, v => `${(v.T / 2).toPrecision(2)}`, v => `${(1 / v.T).toPrecision(2)} s`, v => `${(2 * Math.PI * Math.sqrt(v.a0 / v.x0)).toPrecision(2)}`, v => `${(v.T / 6.283).toPrecision(2)}`],
       notfull: [v => `a = ω²x so ω² = a/x`, v => `T = ${(v.T * 1.43).toPrecision(2)} s`],
       paper: { x0p: 1.2, a0p: 13 }, paperFull: ['T = 2π sqrt(1.2/13) = 1.9 s', '1.9', '1.91 s'] },
  2: { full: [() => 'Damping is the loss of energy of the oscillations due to resistive forces', () => 'energy is dissipated by friction so the amplitude decreases', () => 'A loss of energy from the system because of air resistance'],
       notfull: [() => 'a loss of energy', () => 'due to resistive forces'],
       zero: [() => 'the amplitude gets smaller', () => 'the oscillations stop', () => 'the frequency decreases', () => 'a force that increases the energy'] },
};

S['9702_w25_p42_q7'] = {
  0: { full: [v => `T = 2π/ω = 2π/(${v.k}π) = ${v.Ts} s`, v => `ω = ${v.k}π so T = 2π/ω = 2/${v.k} = ${v.Ts} s`, v => `f = ${v.fs} Hz, T = 1/f = ${v.Ts} s`, v => `2π/${v.k}π = ${v.Ts}`],
       zero: [v => `${v.Ts}`, v => `${v.Ts} s`, v => `T = ${v.Ts} s`, v => `V = ${v.V0} cos ${v.k}πt so T = ${v.Ts} s`, v => `T = 2π/ω = ${v.Ts}`, v => `T = 1/f = ${v.Ts} s`, v => `ω = ${v.k}π and T = ${v.Ts}`, v => `${v.k}π ${v.V0} ${v.Ts}`],
       paper: { V0p: 18, kp: 1 }, paperFull: ['T = 2π/40π = 0.050 s'] },
  1: { full: [v => `Vrms = V0/√2 = ${v.V0}/√2 = ${v.Vrs} V`, v => `${v.Vrs}`, v => `${v.Vr3} V`],
       zero: [v => `${v.V0}`, v => `${(v.Vr * 2).toPrecision(2)}`, v => `${(v.V0 / 2).toPrecision(2)} V`, v => `${(v.V0 * Math.SQRT2).toPrecision(2)}`, v => `${(v.V0 / 3).toPrecision(2)}`],
       paper: { V0p: 18 }, paperFull: ['18/√2 = 13 V', '13', '12.7 V'] },
  3: { full: [v => `full-wave rectification, mean power = ${v.Pms} W, resistance R = ${v.R} Ω`,
                v => `The mean power is ${v.Pms} W. The resistance of R is ${v.R} ohm. The peak current is ${v.I0s} A.`,
                v => `rectification is full wave; the r.m.s. current is ${v.Irs} A; period of the output is ${v.Toms} ms`,
                v => `average power ${v.Pms} W; frequency of the output is ${v.fos} Hz; resistance = ${v.R} Ω`,
                v => `full-wave; the angular frequency of the output is ${v.wos} rad s-1; the mean power is ${v.Pms} W`,
                v => `peak current ${v.I0s} A, resistance ${v.R} Ω, output period ${v.Tos} s`],
       max: [[v => `full-wave rectification`, 1], [v => `the mean power is ${v.Pms} W`, 1], [v => `the resistance is ${v.R} ohm`, 1],
             [v => `the peak current is ${v.I0s} A and the r.m.s. current is ${v.Irs} A`, 1], [v => `the period is ${v.Toms} ms and the frequency is ${v.fos} Hz`, 1],
             [v => `full-wave rectification, the mean power is ${v.Pms} W, resistance ${v.R} ohm, the peak current is ${v.I0s} A, the period is ${v.Toms} ms`, 3]],
       zero: [v => `the power is always positive`, v => `the peak power is ${v.P0s} W`, v => `half-wave rectification`, v => `${v.Pms} ${v.R} ${v.I0s}`, v => `the power varies with time and has a maximum value`, () => 'the voltage is rectified'],
       notfull: [v => `full-wave rectification and the mean power is ${v.Pms} W`] },
};
