// ##v1 test specs for 9702_s25_p42 (see t_s25p42.js)
const S = {};
module.exports = S;
const mant = (x, d) => { const e = Math.floor(Math.log10(Math.abs(x))); return [(x / Math.pow(10, e)).toFixed(d), e]; };
const T = {
  e: (x, d) => { const [m, e] = mant(x, d); return m + 'e' + e; },
  x10: (x, d) => { const [m, e] = mant(x, d); return m + ' x 10^' + e; },
  times: (x, d) => { const [m, e] = mant(x, d); return m + '×10^' + e; },
  sup: (x, d) => { const [m, e] = mant(x, d); return m + ' × 10' + String(e).replace('-', '⁻').replace(/[0-9]/g, c => '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]); },
};
S.T = T;
const pf = (x, d) => String(+Number(x).toPrecision(d));

S['9702_s25_p42_q1'] = {
  0: { full: [() => 'The angle subtended at the centre of a circle by an arc equal in length to the radius', () => 'angle at the centre when arc length is the same as the radius of the circle'],
       zero: [() => 'angle = arc length / radius', () => 'the angle in a circle', () => 'angle when the arc is twice the radius', () => 'arc length divided by radius'],
       notfull: [() => 'the angle'] },
  1: { full: [v => `v = rω so ω = v/r = ${v.v}/${v.rw2} = ${v.ws} rad s-1`, v => `${v.ws}`, v => `${v.w3} rad/s`, v => `${v.ws} rad s^-1`],
       zero: [v => pf(v.v / v.rs, 2), v => pf(v.v * v.rw, 2), v => pf(v.v / v.rL, 2), () => 'Yes'],
       notfull: [v => `ω = v/r = ${pf(v.v / v.rs, 2)}`] },
  2: { full: [v => `T = 2π/ω = 2π/${v.ws} = ${v.Trs} s`, v => `${v.Ts} s`, v => `T = 2πr/v = 2π×${v.rw2}/${v.v} = ${v.Ts}`],
       zero: [v => pf(v.T * 10, 2), v => pf(v.T / 2, 2), v => pf(2 * Math.PI * v.rs / v.v, 2) ] },
  3: { full: [v => `distance = 2πr = 2π × ${v.rs2} = ${v.ds} m`, v => `2 × 3.14 × ${v.rs2} = ${v.ds}`, v => `circumference = 2π×${v.rs2} = ${v.d3} = ${v.ds} m`, v => `π × ${v.rs76} = ${v.ds}`],
       zero: [v => `${v.ds}`, v => `${v.ds} m`, v => `the distance is ${v.ds} m`, v => `${v.ds} and ${v.rs2}`, v => `${v.ds} ${v.rL2} ${v.rw2} ${v.v}`, v => `2πr`, v => `distance = circumference`, v => `${v.ds}, circumference of the cog`, () => 'Yes', v => `${v.rs2}`],
       notfull: [] },
  4: { full: [v => `angle = arc/radius = ${v.ds}/${v.rL2} = ${v.ans} rad`, v => `${v.ans}`, v => `${v.an3} rad`],
       zero: [v => pf(v.an * 2, 2), v => pf(v.d / v.rs, 2), v => pf(v.an / 3, 2)] },
  5: { full: [() => 'The linear speed of the chain decreases so the angular speed of the pedals decreases', () => 'chain moves more slowly so the pedals have a smaller angular speed', () => 'X moves a smaller distance in the same time so the angular speed is lower'],
       zero: [() => 'The angular speed of the pedals increases', () => 'the chain moves faster so angular speed increases', () => 'the angular speed stays the same', () => 'angular speed'],
       notfull: [() => 'the chain moves slower', () => 'the angular speed decreases'] },
};

S['9702_s25_p42_q3'] = {
  0: { full: [() => 'The thermal energy required per unit mass per unit change in temperature', () => 'energy per kg per kelvin to raise the temperature', () => 'heat needed per unit mass for a unit temperature rise'],
       zero: [() => 'the temperature of a substance', () => 'heat'],
       notfull: [() => 'energy per unit mass', () => 'energy per unit temperature'] },
  1: { full: [v => `m = ρV = ${v.rho0s}×10^3 × ${v.V0s}×10^-3 = ${v.ms} kg`, v => `${v.ms}`, v => `${v.m3s} kg`],
       zero: [v => pf(v.m * 1000, 3), v => pf(v.m / 3, 3), v => pf(v.rho0s * v.V5s, 3)] },
  2: { full: [v => `V = V0 × ρ0/ρ = ${v.V0s}×10^-3 × ${v.rho0s}/${v.rho5s} = ${v.V5s}×10^-3 m3`, v => `${v.ms}/(${v.rho5s}×10^3) = ${v.V5s}e-3`, v => `${v.V0s}e-3 × (${v.rho0s}/${v.rho5s}) = ${v.V5s}e-3`],
       zero: [v => `${v.V5s}×10^-3`, v => `${v.V5s}e-3 m3`, v => `V = ${v.V5s}×10^-3 m^3 and density ${v.rho5s}`, v => `${v.V5s}×10^-3 ${v.V0s}×10^-3 ${v.rho0s} ${v.rho5s}`, v => `volume at ${v.dT} is ${v.V5s}`, v => `V = m/ρ = ${v.V5s}e-3`, v => `the volume increases to ${v.V5s}×10^-3 because of expansion`, v => `${v.rho0s}/${v.rho5s}`, () => 'Yes'] },
  3: { full: [v => `W = pΔV = ${v.ppS}×10^5 × (${v.V5s}-${v.V0s})×10^-3 = ${v.Ws} J`, v => `${v.Ws}`, v => `${v.Ws} J`],
       zero: [v => pf(v.W * 1000, 3), v => pf(v.W / 10, 3), v => pf(v.W * 2, 3)] },
  4: { full: [() => 'The volume of the block increases so work is done against the atmosphere; the work done on the block is negative', () => 'the block expands and pushes back the atmosphere so the work done on it is negative'],
       zero: [() => 'negative', () => 'the block gets hot'],
       notfull: [() => 'the volume increases', () => 'the work done is negative', () => 'the work done on the block is positive because the volume increases', () => 'The volume decreases so the work done is negative against the atmosphere'] },
  5: { full: [v => `ΔU = Q + W so Q = ${v.DUe} + ${v.Ws} J, c = Q/mΔθ = ${v.ck1} J kg-1 K-1`, v => `${v.ck1} J kg^-1 K^-1 Q = ${v.DUe} + ${v.Ws} J, c = Q/mΔθ`, v => `${v.ck2} J kg⁻¹ °C⁻¹ Q = ${v.DUe} + ${v.Ws} J, c = Q/mΔθ`, v => `${v.ck1} J/kg/K Q = ${v.DUe} + ${v.Ws} J, c = Q/mΔθ`, v => `${v.ck1} J kg-1 °C-1 Q = ${v.DUe} + ${v.Ws} J, c = Q/mΔθ`],
       zero: [v => `${v.ck1}`, v => `${v.ck1} J`, v => `${v.ck1} kg`, v => `${v.ck1} J kg`, v => `${v.ck1} W`, v => `${pf(v.ck1 * 1.2, 3)} J kg-1 K-1`, v => `${v.ck1} J K^-1`, v => `${v.ck1} J kg^-1`],
       notfull: [] },
  6: { full: [() => 'The work done is negligible compared with the change in internal energy so the answer is unchanged', () => 'the work is very small compared with internal energy so no change in the specific heat capacity'],
       zero: [() => 'the answer will increase', () => 'unchanged', () => 'the specific heat capacity doubles because the work doubles'] },
};

S['9702_s25_p42_q6'] = {
  1: { full: [v => `E = V/d = ${v.V}×10^3/${v.dd2} = ${v.Es1} N C-1`, v => `${v.Ee1} N/C`, v => `${v.Ee2} V m-1`, v => `${v.Es1} N C^-1`],
       zero: [v => `${v.Ee2}`, v => `${v.Ee2} N`, v => `${v.Ee2} J C^-1`, v => `${v.Ee2} N m`, v => `${v.Ee2} V`, v => `${v.Ee2} C`, v => `${v.Ee2} V/m^2`],
       notfull: [] },
  2: { full: [v => `a = eE/m = 1.60e-19 × ${v.Es1} / 9.11e-31 = ${v.as_} m s-2`, v => `${v.a2} m/s^2`, v => `${v.a1}`],
       zero: [v => T.e(v.av * 10, 1), v => T.e(v.av / 10, 1), v => T.e(v.av * 1e12, 1)] },
  3: { full: [v => `eV = hc/λ so λ = 6.63e-34 × 3.00e8/(1.60e-19 × ${v.V}e3) = ${v.lam2s} m = ${v.lampm3} pm`, v => `eV = hc/λ, (1.60×10^-19 × ${v.V}×10^3) = (6.63×10^-34 × 3.00×10^8)/λ, λ = ${v.lam2} m = ${v.lampm} pm`],
       zero: [v => `${v.lampm} pm`, v => `${v.lampm}`, v => `λ = ${v.lampm} pm`, v => `${v.lam2} m`, v => `the wavelength is ${v.lampm} pm and the energy is ${v.V} keV`, v => `${v.lampm} ${v.V} ${v.dd2}`, () => 'Yes', v => `${v.lampm} pm, ${v.lam1} m`],
       notfull: [v => `eV = hc/λ, so λ = hc/eV = ${v.lampm} pm`, v => `eV = hc/λ`] },
  4: { full: [() => 'X-rays', () => 'x ray region'], zero: [() => 'gamma rays', () => 'ultraviolet', () => 'infrared'] },
  5: { full: [() => 'The X-rays are transmitted through the body and detected; different tissues absorb different amounts so the intensity differs and forms an image'],
       zero: [() => 'they are bright', () => 'X-rays are used'] },
};

S['9702_s25_p42_q7'] = {
  0: { full: [() => 'The p.d. across the capacitor is equal to the p.d. across the resistor', () => 'V_C = V_R'],
       zero: [() => 'VR', () => 'VC = 5 V', () => 'The p.d. across the capacitor is greater than the p.d. across the resistor', () => 'the capacitor is charged', () => 'the p.d. is zero'] },
  1: { full: [v => `C = Q/V = ${v.Qs}×10^-3/${v.v0} = ${v.Cs} μF`, v => `${v.Cs} μF`, v => `${v.CF} F`],
       zero: [v => pf(v.Cu * 1000, 3), v => pf(v.Cu / 10, 3), v => pf(v.Cu * 2, 3)] },
  2: { full: [v => `R = V/I = ${v.v0}/(${v.Is}×10^-3) = ${v.Rs} kΩ`, v => `${v.Rs} kΩ`, v => `${v.RO} Ω`],
       zero: [v => pf(v.Rk / 1000, 3), v => pf(v.Rk / 10, 3), v => pf(v.Rk * 2, 3)] },
  3: { full: [v => `τ = RC = ${v.Rs}×10^3 × ${v.Cs}×10^-6 = ${v.ts} s`, v => `${v.ts} s`],
       zero: [v => pf(v.tau * 1000, 3), v => pf(v.tau / 10, 3), v => pf(v.tau * 2, 3)] },
};

S['9702_s25_p42_q8'] = {
  0: { full: [() => 'half-wave rectification', () => 'half wave'], zero: [() => 'full-wave rectification', () => 'it is rectified', () => 'not half-wave but full-wave'] },
  1: { full: [v => `V0 = √2 × ${v.Vrs} = ${v.V0s} V`, v => `${v.V0s}`, v => `${v.V03} V`],
       zero: [v => pf(v.V0 * 2, 3), v => pf(v.V0 / 2, 3), v => pf(v.Vr, 3)] },
  2: { full: [v => `P = V²/R = ${v.V0s}²/${v.R} = ${v.P0s} W`, v => `${v.P0s}`, v => `${v.P03} W`],
       zero: [v => pf(v.P0 * 2, 3), v => pf(v.P0 / 2, 3), v => pf(v.V0 / v.R, 3)] },
  5: { full: [v => `P = V²/R so V = √(${v.P0s}/4 × ${v.R}) = ${v.Vobs} V`, v => `${v.Vos}`, v => `${v.Vo3} V`],
       zero: [v => pf(v.Vo * 2, 3), v => pf(v.Vo * 4, 3), v => pf(v.V0, 3)] },
};
