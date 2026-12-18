"""v2 STATUS.md §9 refocus checks (zero new parameters).

Computes and verifies the three unchecked items in v2/STATUS.md §9:
  1. Delta N_eff range from (epsilon, f) + Cassini + LSR bulk-graviton emission floor
     (including the exact g_* entropy dilution between Weyl dark radiation and mirror SM).
  2. Hubble tension: Delta H_0 from (epsilon, f) and whether the radion phi can supply
     early dark energy (EDE) before recombination.
  3. Circle-modulus dark matter (chi, delta_z): quantitative check of all candidate
     cosmological second handles (Delta N_eff via T_R < T_o, isocurvature beta_iso,
     mean <chi^2> alpha-drift from BBN to today, Jeans scale, decay lifetime).

Run: python3 tests/sec9_checks.py
"""
from __future__ import annotations

import sys
import numpy as np
from impact import g_of_T

failures: list[str] = []


def check(name: str, cond: bool) -> None:
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        failures.append(name)


# --- Standard cosmological / SM constants (matching tests/impact.py & tests/predictions.py) ---
M_PL_GEV = 2.435e18
G_STAR_RH = 106.75          # full SM above top mass
G_RHO_CMB = 3.363           # gamma + 3 nu (T_nu = (4/11)^{1/3} T_gamma)
G_S_CMB = 3.909
N_EFF_SM = 3.044
RHO_1NU_OVER_GAMMA = (7.0 / 8.0) * (4.0 / 11.0) ** (4.0 / 3.0)   # = 0.22713
ALPHA_LSR = 0.019           # Langlois-Sorbo-Rodriguez-Martinez (2002) eq. 20
OMEGA_0_MAX = 0.032         # Cassini 6D bound (03_background.md)
DN_EFF_PLANCK_95 = 0.30     # Planck 2018 + BAO 95% CL upper limit on extra N_eff
DN_EFF_CMBS4_1SIG = 0.03    # CMB-S4 1-sigma target (0.03 - 0.06 for 1-2 sigma)


def dneff_weyl_per_eps(g_star_rh: float = G_STAR_RH) -> float:
    """Delta N_eff at CMB per unit epsilon = rho_E / rho_1 at reheating.

    Weyl dark radiation scales as a^-4 without species annihilations, so it is diluted
    relative to SM radiation by (g_s(CMB) / g_s(T_R))^{4/3} * (g_*(T_R) / 2) / (rho_1nu/rho_gamma).
    """
    rho_E_over_gamma = (g_star_rh / 2.0) * (G_S_CMB / g_star_rh) ** (4.0 / 3.0)
    return rho_E_over_gamma / RHO_1NU_OVER_GAMMA


def dneff_mirror_per_f() -> float:
    """Delta N_eff at CMB per unit f = x^4 when both sectors start with equal g_* (full SM)."""
    return G_RHO_CMB / (2.0 * RHO_1NU_OVER_GAMMA)


def dneff_total_cassini(x_imp: float, T1_MeV: float, Omega: float) -> tuple[float, float, float]:
    """Total Delta N_eff (mirror + Weyl) along Cassini (eps = f) for general reheating T1_MeV.

    When g_*1(T1) != g_*2(T2_prop), f = (g_rho2 / g_rho1) * x_imp^4 and separate entropy
    conservation gives (T2/T1)_CMB = x_imp * (g_s1 / g_s2)^{1/3}.
    """
    g1_rho, g1_s = g_of_T(T1_MeV)
    g2_rho, g2_s = g_of_T(x_imp * T1_MeV / Omega)
    f = (g2_rho / g1_rho) * x_imp ** 4
    dneff_m = dneff_mirror_per_f() * (x_imp * (g1_s / g2_s) ** (1.0 / 3.0)) ** 4
    dneff_w = dneff_weyl_per_eps(g1_rho) * f
    return dneff_m + dneff_w, f, dneff_m


def transition_temp_TeV(l_um: float, g_star: float = G_STAR_RH) -> float:
    """5D-reduced brane tension transition temperature T_t (04_impact.md §4)."""
    inv_l_GeV = 0.19733e-15 / (l_um * 1e-6)
    lam = 12.0 * M_PL_GEV ** 2 * inv_l_GeV ** 2
    return float((30.0 * lam / (np.pi ** 2 * g_star)) ** 0.25 / 1e3)


def t_osc_TeV(inv_lz_TeV: float) -> float:
    """Modulus oscillation temperature T_o (H = m_chi) including canonical sqrt(2/3) from 06_predictions.md §1."""
    # From 05_dark_sector.md §1: T_o = 2.7 TeV * (l_z^{-1} / 10 TeV) before sqrt(2/3);
    # 06_predictions.md §1: m_chi shrinks by sqrt(2/3), so T_o ~ sqrt(m_chi) shrinks by (2/3)^{1/4} = 0.9036.
    return 2.7 * (2.0 / 3.0) ** 0.25 * (inv_lz_TeV / 10.0)


def eps_weyl_lsr(T_R_TeV: float, T_t_TeV: float) -> float:
    """LSR bulk-graviton emission ratio epsilon_W (04_impact.md §4)."""
    if T_R_TeV >= T_t_TeV:
        return ALPHA_LSR / 4.0
    return (ALPHA_LSR / (2.0 * np.sqrt(2.0))) * (T_R_TeV / T_t_TeV) ** 2


def main() -> None:
    # =========================================================================
    # 1. Delta N_eff as a number (epsilon + f, Cassini, LSR emission floor)
    # =========================================================================
    print("=== 1. Delta N_eff range from (epsilon, f) ===")
    c_weyl = dneff_weyl_per_eps(G_STAR_RH)
    c_mirr = dneff_mirror_per_f()
    c_tot = c_weyl + c_mirr   # full-SM reheating (g_*1 = g_*2 = 106.75) along Cassini (eps ~ f)
    f_max_sm = DN_EFF_PLANCK_95 / c_tot
    x_max_sm = f_max_sm ** 0.25
    f_s4 = DN_EFF_CMBS4_1SIG / c_tot
    x_s4 = f_s4 ** 0.25

    # General reheating scan (1 MeV <= T_R <= 1 TeV, Omega in {0.003, 0.01, 0.032, 1.0}):
    # cooler collisions have g_*1(T_R) != g_*2(T_2^prop), so f = (g_*2/g_*1) x^4.
    x_max_general = 0.0
    x_min_bound = 1.0
    for T1_MeV in np.logspace(0.0, 6.0, 120):
        for Om in (0.003, 0.01, 0.032, 1.0):
            # Bisect for x where dneff_total_cassini(x, T1_MeV, Om) = DN_EFF_PLANCK_95
            lo, hi = 0.05, 0.8
            for _ in range(30):
                mid = 0.5 * (lo + hi)
                if dneff_total_cassini(mid, float(T1_MeV), Om)[0] <= DN_EFF_PLANCK_95:
                    lo = mid
                else:
                    hi = mid
            x_max_general = max(x_max_general, lo)
            x_min_bound = min(x_min_bound, lo)

    T_t_10um = transition_temp_TeV(10.0)
    T_o_13 = t_osc_TeV(13.2)   # P1 long-range edge (Eot-Wash 2020)
    T_o_39 = t_osc_TeV(39.0)   # P1 short-range edge at l = 10 um (|delta_1| < sigma_1)

    eps_w_13 = eps_weyl_lsr(T_o_13, T_t_10um)
    eps_w_fp = ALPHA_LSR / 4.0
    # The piecewise LSR formula (04_impact.md §4 / tests/impact.py) peaks at alpha/(2*sqrt(2))
    # as T_R -> T_t^-, which is attainable within the allowed circle-modulus window (e.g. T_o(39 TeV)=9.5 TeV > T_t(10 um)=5.30 TeV).
    eps_w_max = max(eps_w_fp, ALPHA_LSR / (2.0 * np.sqrt(2.0)))
    eps_w_grid_max = max(eps_weyl_lsr(r * T_t_10um, T_t_10um) for r in np.linspace(0.01, 5.0, 1000))
    dneff_w_13 = c_weyl * eps_w_13
    dneff_w_fp = c_weyl * eps_w_fp
    dneff_w_max = c_weyl * eps_w_max
    # Even at l = 0.01 um (still far above 10^-20 m EFT floor):
    T_t_001um = transition_temp_TeV(0.01)
    dneff_w_small_l = c_weyl * eps_weyl_lsr(T_o_39, T_t_001um)

    print(f"info CMB coefficients: c_mirror = {c_mirr:.3f}, c_weyl(g*=106.75) = {c_weyl:.3f}, c_tot = {c_tot:.3f}")
    print(f"info Planck (<0.30) full-SM (g_*1=g_*2=106.75) along Cassini: f < {f_max_sm:.4f}, x = T_2/T_1 < {x_max_sm:.3f}")
    print(f"info Planck (<0.30) general T_R in [1 MeV, 1 TeV]: x_max ranges over [{x_min_bound:.3f}, {x_max_general:.3f}]")
    print(f"info CMB-S4 (>0.03) full-SM detection band: f > {f_s4:.4f}, x > {x_s4:.3f}")
    print(f"info LSR emission at l=10 um (T_t={T_t_10um:.2f} TeV): T_o(13.2 TeV)={T_o_13:.2f} TeV => dN_eff_W < {dneff_w_13:.4f}")
    print(f"info LSR high-T fixed point (T_R >= T_t): eps_W = {eps_w_fp:.4e} => dN_eff_W(CMB) = {dneff_w_fp:.4f}")
    print(f"info LSR piecewise supremum (T_R -> T_t^-): eps_W = {eps_w_max:.4e} => dN_eff_W(CMB) = {dneff_w_max:.4f}")
    print(f"info LSR emission at l=0.01 um (T_t={T_t_001um:.1f} TeV, T_o=9.5 TeV): dN_eff_W = {dneff_w_small_l:.2e}")

    check("Weyl dark radiation is diluted relative to mirror SM (c_weyl ~ 2.87 < c_mirror ~ 7.40)", 2.7 < c_weyl < 3.1 and 7.2 < c_mirr < 7.6)
    check("Full-SM Cassini (eps ~ f) tightens x = T_2/T_1 bound from 0.45 to ~0.413", 0.40 < x_max_sm < 0.425)
    check("General cooler-collision envelope relaxes x_max only slightly to ~0.424 (< 0.45)", x_max_sm < x_max_general < 0.435)
    check("LSR piecewise supremum bounds all T_R > 0 and stays below CMB-S4 0.03 target", eps_w_grid_max <= eps_w_max + 1e-12 and dneff_w_max < 0.025)
    check("No non-zero lower bound on Delta N_eff (l -> 0 drives emission < 1e-4; f free down to 0)", dneff_w_small_l < 1e-4)

    # =========================================================================
    # 2. Hubble tension: epsilon + f and radion EDE
    # =========================================================================
    print("\n=== 2. Hubble tension (epsilon + f and radion) ===")
    # Standard CMB+BAO response at fixed theta_s: dH_0 / dN_eff ~ 6.2 km/s/Mpc (upper end; full damping-tail fit ~ 3.5-5.5)
    dH0_per_dNeff = 6.2
    dH0_target = 73.0 - 67.4   # 5.6 km/s/Mpc (SH0ES vs Planck)
    dH0_lsr_max = dH0_per_dNeff * dneff_w_max
    dH0_planck_cap = dH0_per_dNeff * DN_EFF_PLANCK_95

    # Radion slow-roll parameter at Cassini bound (03_background.md §1): eps_chi = 2 / (3 * Omega^3)
    eps_chi_min = 2.0 / (3.0 * OMEGA_0_MAX ** 3)
    # Radion potential fraction at recombination (z_rec = 1100): V_rad = delta_sigma * Omega^4 is constant
    # while rho_rad(z_rec) / rho_0 ~ Omega_r * (1 + z_rec)^4 ~ 1.35e8.
    # Even if V_rad today saturated 100% of dark energy (it cannot: LLR caps |dot G/G| < 7.1e-14/yr),
    # f_rad(z_rec) <= 0.685 / (9.2e-5 * 1101^4) ~ 5e-9!
    rho_rec_over_rho0 = 0.315 * 1101.0 ** 3 + 9.2e-5 * 1101.0 ** 4
    f_rad_rec_abs_max = 0.685 / rho_rec_over_rho0

    print(f"info Target Hubble shift: Delta H_0 ~ {dH0_target:.1f} km/s/Mpc")
    print(f"info Max Delta H_0 from LSR emission (dN_eff <= {dneff_w_max:.4f}): {dH0_lsr_max:.3f} km/s/Mpc")
    print(f"info Max Delta H_0 from free (eps+f) within Planck <0.30: <= {dH0_planck_cap:.2f} km/s/Mpc (generic free-streaming)")
    print(f"info Radion slow-roll parameter at Omega < 0.032: eps_chi >= {eps_chi_min:.1f} (never slow-rolls)")
    print(f"info Radion potential fraction at z_rec=1100: f_rad(z_rec) <= {f_rad_rec_abs_max:.2e} (needs ~0.10 for EDE)")

    check("LSR emission shifts H_0 by < 0.15 km/s/Mpc (>45x too small for Hubble tension)", dH0_lsr_max < 0.15)
    check("Free (eps+f) within Planck bound shifts H_0 by < 2.0 km/s/Mpc (cannot close 5.6 km/s/Mpc gap)", dH0_planck_cap < 2.0)
    check("Radion cannot act as EDE: eps_chi > 1e4 and f_rad(z_rec) < 1e-8 (vs ~0.10 needed)", eps_chi_min > 1e4 and f_rad_rec_abs_max < 1e-8)

    # =========================================================================
    # 3. Circle-modulus DM (chi, delta_z): cosmological second-handle audit
    # =========================================================================
    print("\n=== 3. Circle-modulus DM: cosmological second-handle audit ===")
    # 3a. Isocurvature bound: S = 2 * delta(delta_z) / delta_z, beta_iso = S^2 / (A_s + S^2)
    A_s = 2.1e-9
    beta_planck = 0.038
    beta_cmbs4 = 0.008
    frac_dz_planck = 0.5 * np.sqrt(A_s * beta_planck / (1.0 - beta_planck))
    frac_dz_cmbs4 = 0.5 * np.sqrt(A_s * beta_cmbs4 / (1.0 - beta_cmbs4))

    # 3b. Mean alpha shift from <sigma^2> = 2 * rho_DM / (3 * m_chi^2 * M_Pl^2) at BBN (z ~ 1e9) and today
    # At P1 long edge (l_z^{-1} = 13.2 TeV): m_chi = sqrt(2/3) * 1e-2 eV * (1.32)^2 = 1.42e-2 eV = 1.42e-11 GeV
    m_chi_GeV = np.sqrt(2.0 / 3.0) * 1e-11 * (13.2 / 10.0) ** 2
    rho_dm_today_GeV4 = 0.265 * 3.0 * (1.44e-42) ** 2 * M_PL_GEV ** 2   # H_0 = 1.44e-42 GeV
    sigma2_today = 2.0 * rho_dm_today_GeV4 / (3.0 * m_chi_GeV ** 2 * M_PL_GEV ** 2)
    # At BBN (T ~ 1 MeV, z ~ 4e9): rho_DM ~ rho_DM_today * (4e9)^3
    sigma2_bbn = sigma2_today * (4.0e9) ** 3
    dalpha_over_alpha_today = 0.5 * sigma2_today
    dalpha_over_alpha_bbn = 0.5 * sigma2_bbn

    # 3c. Decay lifetime chi -> gamma gamma: Gamma ~ m_chi^3 / (64 pi M_Pl^2)
    gamma_GeV = m_chi_GeV ** 3 / (64.0 * np.pi * M_PL_GEV ** 2)
    hbar_GeV_s = 6.582e-25
    tau_yr = (hbar_GeV_s / gamma_GeV) / (3.156e7)

    print(f"info Isocurvature cap on delta(delta_z)/delta_z: Planck < {frac_dz_planck:.2e}, CMB-S4 < {frac_dz_cmbs4:.2e} (no predicted floor)")
    print(f"info Mean |Delta alpha / alpha| from <chi^2>: today ~ {dalpha_over_alpha_today:.2e}, BBN ~ {dalpha_over_alpha_bbn:.2e}")
    print(f"info Decay lifetime chi -> gamma gamma (m_chi={m_chi_GeV*1e9:.3f} eV): tau ~ {tau_yr:.2e} yr")

    check("Isocurvature cap matches 05_dark_sector.md (~4.6e-6 for Planck; ~2.1e-6 for CMB-S4)", 4.0e-6 < frac_dz_planck < 5.2e-6 and 1.8e-6 < frac_dz_cmbs4 < 2.4e-6)
    check("Mean <chi^2> alpha shift is completely unobservable (< 1e-30 even at BBN)", dalpha_over_alpha_bbn < 1e-30)
    check("Circle modulus is cosmologically stable (tau > 1e35 yr)", tau_yr > 1e35)

    if failures:
        sys.exit(f"{len(failures)} check(s) failed")
    print("\nsec9_checks: all checks passed")


if __name__ == "__main__":
    main()
