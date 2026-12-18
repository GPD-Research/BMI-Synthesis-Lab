"""Symbolic and numerical verification of Candidate A (Option 2: two thick positive-tension walls)
deliverables D1 and D2 (see v2/10_thick_brane.md §2c, §3, §5 and v0/candidate_a_d1_d2.md).

D1 (static flat canonical-scalar solution in D = 6, metric e^{2A(y)} (eta_mn dx^m dx^n + dz^2) + dy^2):
  1. Superpotential formalism in D = 6:
       A'(y) = -P(W),   W'(y) = 4 M_6^4 P_W,   U(W) = 8 M_6^8 P_W^2 - 10 M_6^4 P^2
     satisfies the NEC (A'' = -W'^2/(4 M_6^4) <= 0), the (y,y) Einstein equation
     (10 M_6^4 A'^2 = W'^2/2 - U), and the scalar EOM (W'' + 5 A' W' = dU/dW) identically.
  2. Option 2a (symmetric, flat core):
       A'(y) = -(1/(2 l)) [tanh((y + y0)/w) + tanh((y - y0)/w)].
     Both walls have positive tension 4 M_6^4 / l (total 8 M_6^4 / l); U -> -10 M_6^4 / l^2
     at y -> +/- inf and U -> 0 in the flat core |y| << y0 (for y0 >> w).
  3. Option 2b (asymmetric, warped core, 1/l_mid < 1/l_+):
       A'(y) = c0 - c1 tanh((y + y0)/w) - c2 tanh((y - y0)/w)
     with c1 = (1/l_- + 1/l_mid)/2 > 0, c2 = (1/l_+ - 1/l_mid)/2 > 0, c0 = (1/l_- - 1/l_+)/2.
     W'^2 = -4 M_6^4 A'' > 0 everywhere; both walls have strictly positive tension:
       sigma_1 = 4 M_6^4 (1/l_- + 1/l_mid) > 0,   sigma_2 = 4 M_6^4 (1/l_+ - 1/l_mid) > 0.

D2 (gravity localization, GR + LCDM limit, Cassini and LLR):
  4. 4D Planck mass M_Pl^2 = M_5^3 int_{-inf}^{inf} e^{3 A(y)} dy converges for both 2a and 2b.
     In the thin-wall limit (d = 2 y0 >> w):
       - Option 2b: M_Pl^2(d) = (M_5^3 / 3) [ (l_- + l_mid) - (l_mid - l_+) e^{-3 d / l_mid} ].
       - Option 2a (l_mid -> inf, l_- = l_+ = l): M_Pl^2(d) = M_5^3 (d + 2 l / 3).
  5. Moduli-approximation Brans-Dicke parameter omega_BD(d) on Wall 1 (Kanno-Soda / Brax et al.):
       - Option 2b: Psi = 1 - eta Omega^3 with eta = (l_mid - l_+) / (l_- + l_mid) in (0, 1),
         Omega = e^{-d / l_mid}, and
             omega_BD(d) = (4/3) (e^{3 d / l_mid} / eta - 1).
         Recovers v2 RS1 for eta -> 1; passes Cassini (omega_BD > 4e4) for d / l_mid > 3.0-3.4.
       - Option 2a (l_mid -> inf): omega_BD -> 0 strictly -- FAILS Cassini for an unstabilized
         separation modulus (requires m_d >= 4.5 meV and Eot-Wash KK cap d <= 100 um).
  6. LLR bound (Kill 2) on Option 2b: |Gdot/G| = 3 eta Omega^3 / (1 - eta Omega^3) * |d_dot / l_mid|;
     at Cassini saturation, |Gdot/G| < 7.1e-14 yr^-1 holds for |d_dot / l_mid| < 7e-10 yr^-1 (~ 10 H_0).

Requires sympy, numpy, scipy. Run: python3 tests/thick_brane_d1_d2.py
"""
from __future__ import annotations

import math
import sys

import numpy as np
import scipy.integrate as integrate
import sympy as sp

failures: list[str] = []


def check(name: str, cond: bool) -> None:
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        failures.append(name)


# --- D1.1: D=6 superpotential identity ------------------------------------------------
y = sp.Symbol("y", real=True)
M = sp.Symbol("M", positive=True)
W = sp.Function("W")(y)
P = sp.Function("P")(W)
Pw = sp.diff(P, W)
Pww = sp.diff(P, W, 2)

Ap_sup = -P
Wp_sup = 4 * M**4 * Pw
U_sup = 8 * M**8 * Pw**2 - 10 * M**4 * P**2

# NEC: A'' = -W'^2 / (4 M^4)
App_sup = sp.diff(Ap_sup, y).subs(sp.diff(W, y), Wp_sup)
check("D1 superpotential: NEC A'' = -W'^2 / (4 M^4)", sp.simplify(App_sup + Wp_sup**2 / (4 * M**4)) == 0)

# (y,y) Einstein equation: 10 M^4 A'^2 = W'^2/2 - U
check(
    "D1 superpotential: (y,y) Einstein 10 M^4 A'^2 = W'^2/2 - U",
    sp.simplify(10 * M**4 * Ap_sup**2 - (Wp_sup**2 / 2 - U_sup)) == 0,
)

# Scalar EOM: W'' + 5 A' W' = dU/dW
Wpp_sup = sp.diff(Wp_sup, y).subs(sp.diff(W, y), Wp_sup)
dUdW = sp.diff(U_sup, W)
check(
    "D1 superpotential: scalar EOM W'' + 5 A' W' = dU/dW",
    sp.simplify(Wpp_sup + 5 * Ap_sup * Wp_sup - dUdW) == 0,
)

# --- D1.2: Option 2a (symmetric two positive-tension walls, flat core) ---------------
w, l, y0 = sp.symbols("w ell y_0", positive=True)
Ap_2a = -(sp.tanh((y + y0) / w) + sp.tanh((y - y0) / w)) / (2 * l)
Wp2_2a = sp.simplify(-4 * M**4 * sp.diff(Ap_2a, y))
U_2a = sp.simplify(Wp2_2a / 2 - 10 * M**4 * Ap_2a**2)

Wp2_2a_pos = 2 * M**4 / (l * w) * (1 / sp.cosh((y + y0) / w) ** 2 + 1 / sp.cosh((y - y0) / w) ** 2)
check("Option 2a: W'^2 = (2 M^4/(l w)) [sech^2((y+y0)/w) + sech^2((y-y0)/w)] > 0", sp.simplify(Wp2_2a - Wp2_2a_pos) == 0 and Wp2_2a_pos.is_positive is True)
check("Option 2a: -4 M^4 A' is exact antiderivative of W'^2", sp.simplify(sp.diff(-4 * M**4 * Ap_2a, y) - Wp2_2a) == 0)
sigma_tot_2a = sp.simplify(-4 * M**4 * (sp.limit(Ap_2a, y, sp.oo) - sp.limit(Ap_2a, y, -sp.oo)))
check("Option 2a: total integrated tension = 8 M^4 / l", sp.simplify(sigma_tot_2a - 8 * M**4 / l) == 0)
check("Option 2a: outer bulk U -> -10 M^4 / l^2 (AdS_6)", sp.simplify(sp.limit(U_2a, y, sp.oo) + 10 * M**4 / l**2) == 0)
# Core at y = 0 in the well-separated limit y0 -> oo: A'(0) = 0, U(0) -> 0 (Minkowski_6)
check("Option 2a: core U(0) -> 0 for y0 >> w (flat Minkowski_6 core)", sp.simplify(sp.limit(U_2a.subs(y, 0), y0, sp.oo)) == 0)

# --- D1.3: Option 2b (asymmetric two positive-tension walls, warped core) ------------
lm, lmid, lp = sp.symbols("ell_minus ell_mid ell_plus", positive=True)
# Require l_mid > l_plus (i.e. 1/l_plus > 1/l_mid) so Wall 2 has positive tension:
delta_inv = sp.Symbol("delta_inv", positive=True)  # 1/l_+ - 1/l_mid > 0
c1 = (1 / lm + 1 / lmid) / 2
c2 = delta_inv / 2
c0 = (1 / lm - (1 / lmid + delta_inv)) / 2
Ap_2b = c0 - c1 * sp.tanh((y + y0) / w) - c2 * sp.tanh((y - y0) / w)
Wp2_2b = sp.simplify(-4 * M**4 * sp.diff(Ap_2b, y))
Wp2_2b_pos = 4 * M**4 / w * (c1 / sp.cosh((y + y0) / w) ** 2 + c2 / sp.cosh((y - y0) / w) ** 2)
check("Option 2b: W'^2 > 0 everywhere (both walls strictly positive tension)", sp.simplify(Wp2_2b - Wp2_2b_pos) == 0 and Wp2_2b_pos.is_positive is True)
check("Option 2b: A'(-oo) = +1/l_-", sp.simplify(sp.limit(Ap_2b, y, -sp.oo) - 1 / lm) == 0)
check("Option 2b: A'(+oo) = -1/l_+ = -(1/l_mid + delta_inv)", sp.simplify(sp.limit(Ap_2b, y, sp.oo) + (1 / lmid + delta_inv)) == 0)
check("Option 2b: core A'(0) -> -1/l_mid for y0 >> w", sp.simplify(sp.limit(Ap_2b.subs(y, 0), y0, sp.oo) + 1 / lmid) == 0)
check("Option 2b: -4 M^4 A' is exact antiderivative of W'^2", sp.simplify(sp.diff(-4 * M**4 * Ap_2b, y) - Wp2_2b) == 0)
sigma_tot_2b = sp.simplify(-4 * M**4 * (sp.limit(Ap_2b, y, sp.oo) - sp.limit(Ap_2b, y, -sp.oo)))
check(
    "Option 2b: total integrated tension = 4 M^4 (1/l_- + 1/l_+)",
    sp.simplify(sigma_tot_2b - 4 * M**4 * (1 / lm + 1 / lmid + delta_inv)) == 0,
)

# --- D2.1: Gravity localization (numerical check of smooth integral vs thin-wall) ----
# Smooth A(y) for Option 2a with A(0) = 0:
#   A(y) = -(w/(2 l)) [ ln cosh((y+y0)/w) + ln cosh((y-y0)/w) - 2 ln cosh(y0/w) ]
l_val, w_val, y0_val = 1.0, 0.05, 3.5
d_val = 2.0 * y0_val


def A_2a_num(yy: float) -> float:
    # Numerically stable log(cosh(u)) = |u| + log1p(exp(-2|u|)) - log(2)
    def lcosh(u: float) -> float:
        au = abs(u)
        return au + math.log1p(math.exp(-2.0 * au)) - math.log(2.0)

    return -(w_val / (2.0 * l_val)) * (
        lcosh((yy + y0_val) / w_val) + lcosh((yy - y0_val) / w_val) - 2.0 * lcosh(y0_val / w_val)
    )


I_2a_smooth, _ = integrate.quad(lambda yy: math.exp(3.0 * A_2a_num(yy)), -40.0, 40.0)
I_2a_thin = d_val + 2.0 * l_val / 3.0
rel_err_2a = abs(I_2a_smooth - I_2a_thin) / I_2a_thin
print(f"info Option 2a M_Pl^2 / M_5^3: smooth = {I_2a_smooth:.4f}, thin = {I_2a_thin:.4f} (rel diff {rel_err_2a:.3e})")
check("Option 2a: 4D graviton normalizable and matches thin-wall d + 2l/3 within 2%", rel_err_2a < 0.02)

# Smooth A(y) for Option 2b normalized to A(-y0) = 0 (Wall 1 is our UV brane), thin limit w = 0.01:
lm_v, lmid_v, lp_v, w_thin = 2.0, 2.0, 1.0, 0.01  # l_mid > l_+ => eta = (2-1)/(2+2) = 0.25
c1_v = 0.5 * (1.0 / lm_v + 1.0 / lmid_v)
c2_v = 0.5 * (1.0 / lp_v - 1.0 / lmid_v)
c0_v = 0.5 * (1.0 / lm_v - 1.0 / lp_v)


def A_2b_raw(yy: float) -> float:
    def lcosh(u: float) -> float:
        au = abs(u)
        return au + math.log1p(math.exp(-2.0 * au)) - math.log(2.0)

    return c0_v * yy - c1_v * w_thin * lcosh((yy + y0_val) / w_thin) - c2_v * w_thin * lcosh((yy - y0_val) / w_thin)


A_2b_shift = A_2b_raw(-y0_val)
I_2b_smooth, _ = integrate.quad(lambda yy: math.exp(3.0 * (A_2b_raw(yy) - A_2b_shift)), -40.0, 40.0)
I_2b_thin = ((lm_v + lmid_v) - (lmid_v - lp_v) * math.exp(-3.0 * d_val / lmid_v)) / 3.0
rel_err_2b = abs(I_2b_smooth - I_2b_thin) / I_2b_thin
print(f"info Option 2b M_Pl^2 / M_5^3: smooth (w={w_thin}) = {I_2b_smooth:.4f}, thin = {I_2b_thin:.4f} (rel diff {rel_err_2b:.3e})")
check("Option 2b: 4D graviton normalizable and matches thin-wall formula within 2%", rel_err_2b < 0.02)

# --- D2.2: Brans-Dicke omega_BD(d) for Option 2b and its Option 2a limit -------------
d_sym = sp.Symbol("d", positive=True)
eta_expr = (lmid - lp) / (lm + lmid)
Om_expr = sp.exp(-d_sym / lmid)
# From S_eff = (M_5^3/6) [ (l_- + l_mid) EH(h) - (l_mid - l_+) EH(Om^2 h) ]
# With n = 5 worldvolume (check_radion.py): Psi = 1 - eta Om^3, kin = 12 eta Om (dOm)^2
# dPsi = -3 eta Om^2 dOm => omega/Psi = 12 eta Om / (9 eta^2 Om^4) = 4 / (3 eta Om^3)
omega_2b = sp.simplify(sp.Rational(4, 3) * (1 - eta_expr * Om_expr**3) / (eta_expr * Om_expr**3))
check(
    "Option 2b: omega_BD = (4/3) (e^{3 d / l_mid} / eta - 1)",
    sp.simplify(omega_2b - sp.Rational(4, 3) * (sp.exp(3 * d_sym / lmid) / eta_expr - 1)) == 0,
)
# RS1 v2 limit: l_- -> 0, l_+ -> 0 => eta -> 1
omega_rs1 = sp.simplify(omega_2b.subs({lm: 0, lp: 0}))
check(
    "Option 2b -> v2 RS1 limit (l_- = l_+ = 0): omega_BD = (4/3)(e^{3d/l_mid} - 1)",
    sp.simplify(omega_rs1 - sp.Rational(4, 3) * (sp.exp(3 * d_sym / lmid) - 1)) == 0,
)
# Option 2a flat-core limit: l_mid -> oo at fixed l_- = l_+ = l and fixed d
omega_2a_lim = sp.limit(omega_2b.subs({lm: l, lp: l}), lmid, sp.oo)
check("Option 2a flat-core limit (l_mid -> oo): omega_BD -> 0 (FAILS Cassini!)", omega_2a_lim == 0)

# M_Pl^2(d) flat-core limit matches Option 2a:
MPl2_2b_norm = ((lm + lmid) - (lmid - lp) * Om_expr**3) / 3
MPl2_2a_lim = sp.limit(MPl2_2b_norm.subs({lm: l, lp: l}), lmid, sp.oo)
check("Option 2b M_Pl^2/M_5^3 -> d + 2l/3 as l_mid -> oo (Option 2a)", sp.simplify(MPl2_2a_lim - (d_sym + 2 * l / 3)) == 0)

# --- D2.3: Cassini & LLR numbers for Option 2b ---------------------------------------
omega_C = 4.0e4
eta_bench = 0.25  # l_- = l_mid = 2 l_+
d_over_lmid_min = math.log(eta_bench * (1.0 + 0.75 * omega_C)) / 3.0
Om_max_bench = math.exp(-d_over_lmid_min)
print(
    f"info Option 2b (eta={eta_bench}): Cassini omega > {omega_C:.0e} => "
    f"d/l_mid > {d_over_lmid_min:.2f}, Omega < {Om_max_bench:.4f}"
)
check("Option 2b passes Cassini for d/l_mid > 3.0 (at eta = 0.25)", 2.9 < d_over_lmid_min < 3.1)

# LLR bound: |Gdot/G| < 7.1e-14 yr^-1 (Hofmann & Muller 2018); H_0 ~ 6.9e-11 yr^-1
# At Cassini saturation: eta * Omega^3 = 1 / (1 + 3*omega_C/4) = 3.33e-5
eta_Om3_sat = 1.0 / (1.0 + 0.75 * omega_C)
H0_yr = 6.9e-11  # yr^-1
gdot_llr = 7.1e-14  # yr^-1
max_ddot_over_lmid = gdot_llr / (3.0 * eta_Om3_sat / (1.0 - eta_Om3_sat))
print(
    f"info Option 2b LLR at Cassini saturation: |d_dot/l_mid| < {max_ddot_over_lmid:.2e} yr^-1 "
    f"({max_ddot_over_lmid / H0_yr:.1f} H_0)"
)
check("Option 2b passes LLR for |d_dot/l_mid| up to ~10 H_0 at Cassini saturation", max_ddot_over_lmid / H0_yr > 5.0)

# Option 2a Eot-Wash KK gap bound: lambda_KK = d / pi < 44 um => d < 138 um
d_max_2a_um = 44.0 * math.pi
m_d_min_mev = 197.32698 / 44.0  # hbar*c [MeV*fm = eV*um * 1e-6 -> 0.197327 eV*um -> 197.327 meV*um] / 44 um
print(f"info Option 2a (flat core) Eot-Wash: d < {d_max_2a_um:.0f} um; stabilizer mass m_d > {m_d_min_mev:.1f} meV")
check("Option 2a requires stabilizer mass > 4 meV and d < 150 um", m_d_min_mev > 4.0 and d_max_2a_um < 150.0)

if failures:
    sys.exit(f"{len(failures)} check(s) failed")
print("thick_brane_d1_d2: all checks passed")
