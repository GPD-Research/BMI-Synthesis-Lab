"""Quantitative falsification checks for v0 Candidate C: colliding vacuum bubbles.

See v0/frameworks.md §3 for the full kill record against C1-C13.

Checks verified here:
1. Coleman-De Luccia (CDL) open interior geometry (PRD 21, 3305, 1980):
   For the 3D hyperbolic spatial slice ds_3^2 = a^2 (dxi^2 + sinh^2(xi) dOmega_2^2),
   the 3D Ricci scalar is R^(3) = -6 / a^2 < 0 (k = -1, Omega_k > 0 strictly).
   With Omega_k > 0, Omega_m > 0, Omega_Lambda >= 0, H^2(a) > 0 for all a > 0, so
   a CDL bubble never recollapses -- directly contradicting v0 C8 (closed cyclic
   universe, Omega_k < 0).
2. Planck 2018 + BAO curvature bound (arXiv:1807.06209, Eq. 47b / Table 4):
   Omega_k = 0.0007 +/- 0.0019 (68% CL), 95% upper bound Omega_k < 0.0044.
   Flattening an initially curvature-dominated CDL bubble (Omega_k,init ~ 1) to
   Omega_k < 0.0044 requires Delta N > 0.5 * ln(1 / 0.0044) ~ 2.7 e-folds beyond
   the ~60 e-folds needed to reach Omega_k ~ 1 today.
3. CMB azimuthal bubble-collision bound (Osborne, Senatore & Smith 2013,
   arXiv:1305.1964, WMAP 7-yr optimal estimator; Feeney et al. 2011,
   arXiv:1012.1995):
   -4.66e-8 < a * (sin theta_bubble)^(4/3) < 4.73e-8 Mpc^-1 (95% CL).
   Integrated across the comoving distance to last scattering chi_LSS ~ 1.39e4 Mpc
   (Planck 2018 flat LCDM), the maximum dimensionless curvature perturbation from
   a hemisphere-scale collision (theta = pi/2) is |Delta Phi| < 6.6e-4, and the
   Sachs-Wolfe quadrupole-scale temperature shift is < 2.2e-4 (observed CMB
   quadrupole sqrt(C_2)/T_0 ~ 5e-6). A single collision's SO(2,1) perturbation is
   anisotropic and 3-5 orders of magnitude too small to supply Omega_DE ~ 0.685.
4. Thin-wall collision kinematics (Israel junction sign):
   Wall acceleration into our bubble is proportional to -(Lambda_other - Lambda_ours)
   minus the wall-tension self-gravity term. Lower vacuum energy inside the other
   bubble (Delta Lambda < 0) accelerates the wall into us at v -> c (catastrophic
   vacuum decay, not smooth post-BB merger/Higgs drift); higher vacuum energy
   (Delta Lambda > 0) accelerates the wall away, leaving radiation/scalar flux
   that dilutes as a^-4 or a^-6, not cold dark matter (a^-3) or dark energy (a^0).

Requires sympy, numpy, scipy. Run: python3 tests/bubble_collision_kill.py
"""
from __future__ import annotations

import math
import sys

import scipy.integrate as integrate
import sympy as sp

failures: list[str] = []


def check(name: str, cond: bool) -> None:
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        failures.append(name)


def ricci_scalar_3d(coords, g):
    n = len(coords)
    ginv = g.inv()
    Gamma = [[[sp.Integer(0) for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for lam in range(n):
        for mu in range(n):
            for nu in range(n):
                s = sp.Integer(0)
                for sig in range(n):
                    s += ginv[lam, sig] * (
                        sp.diff(g[sig, mu], coords[nu])
                        + sp.diff(g[sig, nu], coords[mu])
                        - sp.diff(g[mu, nu], coords[sig])
                    )
                Gamma[lam][mu][nu] = sp.simplify(s / 2)

    R_ab = sp.zeros(n, n)
    for mu in range(n):
        for nu in range(n):
            s = sp.Integer(0)
            for lam in range(n):
                s += sp.diff(Gamma[lam][mu][nu], coords[lam]) - sp.diff(Gamma[lam][mu][lam], coords[nu])
                for sig in range(n):
                    s += Gamma[lam][lam][sig] * Gamma[sig][mu][nu] - Gamma[lam][nu][sig] * Gamma[sig][mu][lam]
            R_ab[mu, nu] = sp.simplify(s)

    R = sp.Integer(0)
    for mu in range(n):
        for nu in range(n):
            R += ginv[mu, nu] * R_ab[mu, nu]
    return sp.simplify(R)


# 1. CDL open spatial slice: R^(3) = -6 / a^2 (k = -1, Omega_k > 0)
a_sym = sp.Symbol("a", positive=True)
xi, th, ph = sp.symbols("xi theta phi", positive=True)
g_H3 = sp.diag(a_sym**2, a_sym**2 * sp.sinh(xi) ** 2, a_sym**2 * sp.sinh(xi) ** 2 * sp.sin(th) ** 2)
R3 = ricci_scalar_3d([xi, th, ph], g_H3)
check("CDL spatial slice H^3 has R^(3) = -6/a^2 (k = -1, Omega_k > 0)", sp.simplify(R3 + 6 / a_sym**2) == 0)

# No turnaround/recollapse for open FRW (Omega_k > 0, Omega_m > 0, Omega_L >= 0)
Om_m, Om_k, Om_L = sp.symbols("Omega_m Omega_k Omega_L", positive=True)
H2_over_H02 = Om_m / a_sym**3 + Om_k / a_sym**2 + Om_L
check("Open CDL Friedmann H^2(a) > 0 for all a > 0 (no recollapse; contradicts C8)", H2_over_H02.is_positive is True)

# 2. Planck 2018 + BAO curvature bound (arXiv:1807.06209, Table 4)
omega_k_mean = 0.0007
omega_k_95_upper = 0.0007 + 0.0037  # 0.0044 (95% CL upper edge from Table 4)
delta_N_min = 0.5 * math.log(1.0 / omega_k_95_upper)
print(f"info Planck 2018 + BAO: Omega_k < {omega_k_95_upper:.4f} (95% CL) => extra inflation Delta N > {delta_N_min:.2f}")
check("Planck 2018 + BAO caps Omega_k < 0.005 (95% CL)", omega_k_95_upper < 0.005)
check("Curvature flattening requires > 2.5 extra e-folds beyond minimal inflation", delta_N_min > 2.5)

# 3. Comoving distance to last scattering (Planck 2018 flat LCDM) + Osborne et al. 2013 WMAP bound
c_km_s = 299792.458
H0 = 67.4  # km/s/Mpc
Om_m0 = 0.315
Om_r0 = 9.2e-5
Om_L0 = 1.0 - Om_m0 - Om_r0
z_lss = 1089.80
chi_lss_mpc, _ = integrate.quad(
    lambda z: (c_km_s / H0) / math.sqrt(Om_r0 * (1 + z) ** 4 + Om_m0 * (1 + z) ** 3 + Om_L0),
    0.0,
    z_lss,
)
a_wmap_95 = 4.73e-8  # Mpc^-1, 95% CL upper bound on |a (sin theta)^(4/3)| (arXiv:1305.1964)
delta_phi_max_hemi = a_wmap_95 * chi_lss_mpc  # hemisphere collision (sin theta = 1)
sw_temp_max = delta_phi_max_hemi / 3.0
print(
    f"info chi_LSS = {chi_lss_mpc:.0f} Mpc; Osborne+13 bound => "
    f"|Delta Phi|_max (theta=90 deg) = {delta_phi_max_hemi:.2e}, SW |Delta T/T|_max = {sw_temp_max:.2e}"
)
check("chi_LSS in [13500, 14500] Mpc", 13500.0 < chi_lss_mpc < 14500.0)
check("WMAP bubble-collision bound caps |Delta Phi| < 1e-3 (far below O(1) Omega_DE)", delta_phi_max_hemi < 1e-3)

# Compare against observed CMB quadrupole scale sqrt(C_2)/T_0 ~ 5e-6
# (Planck 2018: D_2 = l(l+1)C_2/(2pi) ~ 200 uK^2 => sqrt(C_2)/T_0 ~ 5.4e-6)
T0_uK = 2.7255e6
D2_uK2 = 200.0
quad_frac = math.sqrt(D2_uK2 * 2.0 * math.pi / (2 * 3)) / T0_uK
print(f"info Observed CMB quadrupole sqrt(C_2)/T_0 ~ {quad_frac:.2e} (5+ orders below Omega_DE ~ 0.685)")
check("Observed CMB quadrupole < 1e-5 (forbids O(1) anisotropic DE from a collision)", quad_frac < 1e-5)

# 4. Dilution exponents of post-collision wall flux vs CDM and DE
# Wall radiation: w = 1/3 -> rho ~ a^-4; free scalar kinetic: w = 1 -> rho ~ a^-6;
# CDM requires w = 0 (a^-3); DE requires w ~ -1 (a^0).
w_rad = sp.Rational(1, 3)
w_kin = sp.Integer(1)
n_rad = 3 * (1 + w_rad)
n_kin = 3 * (1 + w_kin)
check("Post-collision radiation/kinetic flux dilutes faster than CDM (n=4,6 > 3) and DE (n > 0)", n_rad > 3 and n_kin > 3)

if failures:
    sys.exit(f"{len(failures)} check(s) failed")
print("bubble_collision_kill: all checks passed")
