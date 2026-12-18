"""
D3 of v2/10_thick_brane.md — 1+1D thick-wall collision PDE & TK2–TK3 check.

Integrates the canonical 1+1D scalar field equation W_tt = W_yy - U'(W)
using a 4th-order central spatial Laplacian and symplectic velocity-Verlet
time-stepping on a causally isolated domain (no boundary reflections).

Key Lorentz-invariant diagnostics:
  - Total energy conservation |E(t_end) - E(0)| / E(0)
  - Same-grid Lorentz-invariant wall rest mass M_i = sqrt(E_i^2 - P_i^2),
    separating internal wall reheating Delta M_i = M_i_out - M_i_in
    from cold translational recoil E_kin_i = E_i - M_i_out
  - Bulk radiation fraction f_bulk = E_bulk / E_kin_cm and
    reheating fraction f_heat = (Delta M_1 + Delta M_2) / E_kin_cm

Models tested (matching the v2/10_thick_brane.md §3 menu):
  1. Sine-Gordon integrable control: U(W) = 1 - cos(W)  (near-zero radiation)
  2. Symmetric phi^4 kink-antikink (Option 2a): U(W) = 0.5*(1 - W^2)^2
  3. Asymmetric 3-vacuum phi^6 double-kink (Option 2b):
       U(W) = 0.5 * (1 - W^2)^2 * (W - W_m)^2,  vacua at {-1, W_m, +1}
     Two strictly positive-tension walls (Wall 1: -1 -> W_m, Wall 2: W_m -> +1)
     with sigma_2 / sigma_1 < 1 for W_m > 0.
"""
from __future__ import annotations

import sys
import numpy as np
from scipy.integrate import solve_ivp

failures: list[str] = []


def check(name: str, cond: bool) -> None:
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        failures.append(name)


def laplacian_4th(W: np.ndarray, dy: float) -> np.ndarray:
    """4th-order central 2nd derivative with Neumann boundaries (causal isolation)."""
    d2 = np.zeros_like(W)
    inv12 = 1.0 / (12.0 * dy * dy)
    d2[2:-2] = (-W[:-4] + 16.0 * W[1:-3] - 30.0 * W[2:-2] + 16.0 * W[3:-1] - W[4:]) * inv12
    d2[1] = (W[0] - 2.0 * W[1] + W[2]) / (dy * dy)
    d2[-2] = (W[-3] - 2.0 * W[-2] + W[-1]) / (dy * dy)
    return d2


def energy_density(W: np.ndarray, Wt: np.ndarray, dy: float, U_fn) -> np.ndarray:
    Wy = np.gradient(W, dy, edge_order=2)
    return 0.5 * Wt * Wt + 0.5 * Wy * Wy + U_fn(W)


def momentum_density(W: np.ndarray, Wt: np.ndarray, dy: float) -> np.ndarray:
    Wy = np.gradient(W, dy, edge_order=2)
    return -Wt * Wy


def window_epm(
    e: np.ndarray, p: np.ndarray, y: np.ndarray, mask: np.ndarray
) -> tuple[float, float, float]:
    """Return (E, P, M = sqrt(E^2 - P^2)) inside mask on the simulation grid."""
    E = float(np.trapezoid(np.where(mask, e, 0.0), y))
    P = float(np.trapezoid(np.where(mask, p, 0.0), y))
    M = float(np.sqrt(max(0.0, E * E - P * P)))
    return E, P, M


def evolve_verlet(
    W0: np.ndarray,
    Wt0: np.ndarray,
    dy: float,
    dt: float,
    n_steps: int,
    dUdW_fn,
) -> tuple[np.ndarray, np.ndarray]:
    """Symplectic velocity-Verlet integrator for W_tt = W_yy - U'(W)."""
    W = W0.copy()
    Wt = Wt0.copy()
    acc = laplacian_4th(W, dy) - dUdW_fn(W)
    for _ in range(n_steps):
        W += dt * Wt + 0.5 * dt * dt * acc
        acc_new = laplacian_4th(W, dy) - dUdW_fn(W)
        Wt += 0.5 * dt * (acc + acc_new)
        acc = acc_new
    return W, Wt


def run_sine_gordon(v: float = 0.5) -> tuple[float, float]:
    """Integrable control: kink-antikink pass-through with ~0 bulk radiation."""
    L, dy, dt = 45.0, 0.08, 0.03
    y = np.arange(-L, L + 0.5 * dy, dy)
    y0, t_end = 10.0, 36.0
    n_steps = int(round(t_end / dt))
    gam = 1.0 / np.sqrt(1.0 - v * v)

    def W_init(t: float) -> np.ndarray:
        k1 = 4.0 * np.arctan(np.exp(gam * (y + y0 - v * t)))
        k2 = -4.0 * np.arctan(np.exp(gam * (y - y0 + v * t)))
        return k1 + k2

    W0 = W_init(0.0)
    Wt0 = (W_init(1e-5) - W_init(-1e-5)) / 2e-5
    U_fn = lambda w: 1.0 - np.cos(w)
    dU_fn = lambda w: np.sin(w)

    e0 = energy_density(W0, Wt0, dy, U_fn)
    p0 = momentum_density(W0, Wt0, dy)
    _, _, ML_in = window_epm(e0, p0, y, y < 0.0)
    _, _, MR_in = window_epm(e0, p0, y, y > 0.0)
    E0 = float(np.trapezoid(e0, y))
    E_kin_in = E0 - (ML_in + MR_in)

    W, Wt = evolve_verlet(W0, Wt0, dy, dt, n_steps, dU_fn)
    e_end = energy_density(W, Wt, dy, U_fn)
    E_end = float(np.trapezoid(e_end, y))
    rel_E = abs(E_end - E0) / E0

    # After pass-through, kinks sit near y = +/- (v*t_end - y0) ~ +/- 8
    y_k = v * t_end - y0
    in_walls = (np.abs(y - y_k) <= 6.0) | (np.abs(y + y_k) <= 6.0)
    E_bulk = float(np.trapezoid(np.where(in_walls, 0.0, e_end), y))
    f_bulk = E_bulk / E_kin_in
    return rel_E, f_bulk


def run_phi4(v: float) -> dict[str, float | bool]:
    """Symmetric phi^4 kink-antikink collision (Option 2a)."""
    dy, dt = 0.08, 0.03
    y0 = 10.0
    t_end = y0 / v + 32.0
    n_half = int(np.ceil(max(55.0, t_end + y0 + 10.0) / dy))
    y = np.linspace(-n_half * dy, n_half * dy, 2 * n_half + 1)
    n_steps = int(round(t_end / dt))
    gam = 1.0 / np.sqrt(1.0 - v * v)

    def W_init(t: float) -> np.ndarray:
        return np.tanh(gam * (y + y0 - v * t)) - np.tanh(gam * (y - y0 + v * t)) - 1.0

    W0 = W_init(0.0)
    Wt0 = (W_init(1e-5) - W_init(-1e-5)) / 2e-5
    U_fn = lambda w: 0.5 * (1.0 - w * w) ** 2
    dU_fn = lambda w: -2.0 * w * (1.0 - w * w)

    e0 = energy_density(W0, Wt0, dy, U_fn)
    p0 = momentum_density(W0, Wt0, dy)
    EL0, _, ML_in = window_epm(e0, p0, y, y < 0.0)
    ER0, _, MR_in = window_epm(e0, p0, y, y > 0.0)
    E0 = float(np.trapezoid(e0, y))
    E_kin_in = E0 - (ML_in + MR_in)

    W, Wt = evolve_verlet(W0, Wt0, dy, dt, n_steps, dU_fn)
    e_end = energy_density(W, Wt, dy, U_fn)
    p_end = momentum_density(W, Wt, dy)
    E_end = float(np.trapezoid(e_end, y))
    rel_E = abs(E_end - E0) / E0

    E_left_tot = float(np.trapezoid(np.where(y < 0.0, e_end, 0.0), y))
    E_right_tot = float(np.trapezoid(np.where(y > 0.0, e_end, 0.0), y))
    sym_ratio = E_right_tot / E_left_tot

    right = y > 2.0
    idx = np.where(right & (W > 0.0))[0]
    escaped = bool(len(idx) > 0 and y[idx[-1]] > 4.0)
    if escaped:
        y_k = float(y[idx[-1]])
        hw = min(8.0, 0.48 * 2.0 * y_k)
        EL, _, ML_out = window_epm(e_end, p_end, y, np.abs(y + y_k) <= hw)
        ER, _, MR_out = window_epm(e_end, p_end, y, np.abs(y - y_k) <= hw)
        dML = max(0.0, ML_out - ML_in)
        dMR = max(0.0, MR_out - MR_in)
        E_bulk = max(0.0, E_end - EL - ER)
        f_heat = (dML + dMR) / E_kin_in
        f_bulk = E_bulk / E_kin_in
        f_int = dMR / max(dML, 1e-12)
        eps_int = E_bulk / max(dML, 1e-12)
    else:
        dML = dMR = 0.0
        f_heat = 0.0
        f_bulk = 1.0
        f_int = 1.0
        eps_int = float("inf")

    return {
        "v": v,
        "rel_E": rel_E,
        "escaped": escaped,
        "sym_ratio": sym_ratio,
        "dML": dML,
        "dMR": dMR,
        "f_heat": f_heat,
        "f_bulk": f_bulk,
        "f_int": f_int,
        "eps_int": eps_int,
    }


def bps_kink_table(W_left: float, W_right: float, Wm: float) -> tuple[np.ndarray, np.ndarray]:
    """Solve BPS ODE dW/dy = (1 - W^2) * |W - Wm| for a positive-tension wall."""
    W_mid = 0.5 * (W_left + W_right)

    def rhs(_xi: float, w: np.ndarray) -> np.ndarray:
        return (1.0 - w * w) * np.abs(w - Wm)

    xi_max = 30.0
    xi_pos = np.linspace(0.0, xi_max, 3001)
    xi_neg = np.linspace(0.0, -xi_max, 3001)
    sol_p = solve_ivp(rhs, (0.0, xi_max), [W_mid], t_eval=xi_pos, rtol=1e-11, atol=1e-13)
    sol_n = solve_ivp(rhs, (0.0, -xi_max), [W_mid], t_eval=xi_neg, rtol=1e-11, atol=1e-13)
    xi = np.concatenate([sol_n.t[::-1][:-1], sol_p.t])
    W_tab = np.concatenate([sol_n.y[0][::-1][:-1], sol_p.y[0]])
    return xi, W_tab


def phi6_tensions(Wm: float) -> tuple[float, float]:
    """Exact BPS tensions for U(W) = 0.5*(1 - W^2)^2*(W - Wm)^2."""
    s1 = ((Wm + 1.0) ** 3) * (3.0 - Wm) / 12.0
    s2 = ((1.0 - Wm) ** 3) * (3.0 + Wm) / 12.0
    return s1, s2


def run_phi6_collision(
    Wm: float,
    v_rel: float,
    com_frame: bool = True,
    dy: float = 0.06,
    dt: float = 0.02,
) -> dict[str, float]:
    """
    Asymmetric 3-vacuum phi^6 double-kink collision (Option 2b).
    Separates Lorentz-invariant internal reheating Delta M_i = M_i_out - M_i_in
    from cold translational recoil E_kin_i = E_i - M_i_out using same-grid rest masses.
    """
    s1, s2 = phi6_tensions(Wm)
    xi1, W1_tab = bps_kink_table(-1.0, Wm, Wm)
    xi2, W2_tab = bps_kink_table(Wm, 1.0, Wm)

    if com_frame:
        def mom_diff(v1: float) -> float:
            v2 = (v_rel - v1) / (1.0 - v_rel * v1)
            return s1 * v1 / np.sqrt(1.0 - v1 * v1) - s2 * v2 / np.sqrt(1.0 - v2 * v2)

        lo, hi = 1e-6, v_rel - 1e-6
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if mom_diff(mid) < 0.0:
                lo = mid
            else:
                hi = mid
        v1 = 0.5 * (lo + hi)
        v2 = (v_rel - v1) / (1.0 - v_rel * v1)
    else:
        v1 = (1.0 - np.sqrt(1.0 - v_rel * v_rel)) / v_rel
        v2 = v1

    gam1 = 1.0 / np.sqrt(1.0 - v1 * v1)
    gam2 = 1.0 / np.sqrt(1.0 - v2 * v2)

    y0 = 10.0
    t_coll = 2.0 * y0 / (v1 + v2)
    t_end = t_coll + 24.0 / (v1 + v2)
    L = max(60.0, t_end + y0 + 10.0)
    y = np.arange(-L, L + 0.5 * dy, dy)
    n_steps = int(round(t_end / dt))

    def W_init(t: float) -> np.ndarray:
        w1 = np.interp(gam1 * (y + y0 - v1 * t), xi1, W1_tab, left=-1.0, right=Wm)
        w2 = np.interp(gam2 * (y - y0 + v2 * t), xi2, W2_tab, left=Wm, right=1.0)
        return w1 + w2 - Wm

    W0 = W_init(0.0)
    Wt0 = (W_init(1e-5) - W_init(-1e-5)) / 2e-5
    U_fn = lambda w: 0.5 * ((1.0 - w * w) ** 2) * ((w - Wm) ** 2)
    dU_fn = lambda w: (1.0 - w * w) * (w - Wm) * ((1.0 - w * w) - 2.0 * w * (w - Wm))

    # Same-grid Lorentz-invariant initial rest masses (eliminates O(dy^2) grid bias)
    e0 = energy_density(W0, Wt0, dy, U_fn)
    p0 = momentum_density(W0, Wt0, dy)
    _, _, M1_in = window_epm(e0, p0, y, np.abs(y + y0) <= 9.0)
    _, _, M2_in = window_epm(e0, p0, y, np.abs(y - y0) <= 9.0)
    E0 = float(np.trapezoid(e0, y))
    P0 = float(np.trapezoid(p0, y))
    E_kin_cm = float(np.sqrt(max(0.0, E0 * E0 - P0 * P0))) - (M1_in + M2_in)

    W, Wt = evolve_verlet(W0, Wt0, dy, dt, n_steps, dU_fn)
    e_end = energy_density(W, Wt, dy, U_fn)
    p_end = momentum_density(W, Wt, dy)
    E_end = float(np.trapezoid(e_end, y))
    rel_E = abs(E_end - E0) / E0

    W1_mid = 0.5 * (-1.0 + Wm)
    W2_mid = 0.5 * (Wm + 1.0)
    y1_pos = float(y[int(np.argmin(np.abs(W - W1_mid)))])
    y2_pos = float(y[int(np.argmin(np.abs(W - W2_mid)))])
    sep = y2_pos - y1_pos
    hw = min(9.0, 0.48 * max(sep, 2.0))

    E1, _, M1_out = window_epm(e_end, p_end, y, np.abs(y - y1_pos) <= hw)
    E2, _, M2_out = window_epm(e_end, p_end, y, np.abs(y - y2_pos) <= hw)
    E_bulk = max(0.0, E_end - E1 - E2)

    dM1 = M1_out - M1_in
    dM2 = M2_out - M2_in
    dEkin1 = max(1e-12, E1 - M1_out)
    dEkin2 = max(1e-12, E2 - M2_out)
    f_heat = (max(0.0, dM1) + max(0.0, dM2)) / E_kin_cm
    f_bulk = E_bulk / E_kin_cm

    return {
        "Wm": Wm,
        "v_rel": v_rel,
        "s2_over_s1": s2 / s1,
        "rel_E": rel_E,
        "sep": sep,
        "M1_out": M1_out,
        "M2_out": M2_out,
        "dM1": dM1,
        "dM2": dM2,
        "f_heat": f_heat,
        "f_bulk": f_bulk,
        "recoil_ratio": dEkin2 / dEkin1,
    }


def main() -> None:
    print("=== 1. Sine-Gordon integrable control (v = 0.5) ===")
    rel_sg, f_bulk_sg = run_sine_gordon(0.5)
    print(f"info Sine-Gordon: |dE/E0| = {rel_sg:.2e}, bulk radiation fraction = {f_bulk_sg:.4f}")
    check("Sine-Gordon energy conserved to < 1e-4", rel_sg < 1e-4)
    check("Sine-Gordon bulk radiation < 1% (integrable control)", f_bulk_sg < 0.01)

    print("\n=== 2. Symmetric phi^4 kink-antikink (Option 2a) ===")
    phi4_rows = []
    for v in (0.15, 0.35, 0.55):
        r = run_phi4(v)
        phi4_rows.append(r)
        state = "escape" if r["escaped"] else "bion/capture"
        print(
            f"info phi^4 v={v:.2f}: {state:12s} |dE/E0|={r['rel_E']:.2e}, "
            f"E_R/E_L={r['sym_ratio']:.6f}, f_heat={r['f_heat']:.3f}, "
            f"f_bulk={r['f_bulk']:.3f}, eps_int={r['eps_int']:.3f}"
        )
    check("phi^4 energy conserved to < 1e-3 for all runs", all(r["rel_E"] < 1e-3 for r in phi4_rows))
    check(
        "phi^4 v=0.15 captures into bion (< v_c ~ 0.26); v=0.35,0.55 escape",
        (not phi4_rows[0]["escaped"]) and phi4_rows[1]["escaped"] and phi4_rows[2]["escaped"],
    )
    check(
        "phi^4 symmetric collision forces T_2/T_1 = 1 (E_R/E_L = 1 to 1e-4)",
        all(abs(r["sym_ratio"] - 1.0) < 1e-4 for r in phi4_rows),
    )
    # Physical TK3 check in phi^4: varying incoming velocity v changes internal reheating & eps_int
    check(
        "TK3 (phi^4): internal reheating f_heat & eps_int depend strongly on incoming v",
        (phi4_rows[1]["f_heat"] / phi4_rows[2]["f_heat"] > 1.5)
        and (phi4_rows[2]["eps_int"] / phi4_rows[1]["eps_int"] > 1.5),
    )

    print("\n=== 3. Asymmetric 3-vacuum phi^6 double-kink (Option 2b, COM frame) ===")
    phi6_rows = []
    for Wm in (0.0, 0.20, 0.35):
        for v_rel in (0.40, 0.55, 0.70):
            res = run_phi6_collision(Wm, v_rel, com_frame=True)
            phi6_rows.append(res)
            print(
                f"info phi^6 Wm={Wm:.2f} (s2/s1={res['s2_over_s1']:.3f}) v_rel={v_rel:.2f}: "
                f"|dE/E0|={res['rel_E']:.2e}, sep={res['sep']:.1f}, "
                f"dM1={res['dM1']:.2e}, dM2={res['dM2']:.2e}, "
                f"f_heat={res['f_heat']:.4f}, f_bulk={res['f_bulk']:.4f}, "
                f"Ekin2/Ekin1={res['recoil_ratio']:.3f}"
            )
    check("phi^6 energy conserved to < 1e-3 for all runs", all(r["rel_E"] < 1e-3 for r in phi6_rows))
    check("phi^6 topological double-kink always bounces and separates (sep > 20)", all(r["sep"] > 20.0 for r in phi6_rows))

    # Lorentz-invariance sanity check: boosting the same collision (COM vs equal-v) preserves M_1, M_2
    res_com = [r for r in phi6_rows if abs(r["Wm"] - 0.35) < 1e-9 and abs(r["v_rel"] - 0.55) < 1e-9][0]
    res_boost = run_phi6_collision(0.35, 0.55, com_frame=False)
    rel_M1 = abs(res_com["M1_out"] - res_boost["M1_out"]) / res_com["M1_out"]
    rel_M2 = abs(res_com["M2_out"] - res_boost["M2_out"]) / res_com["M2_out"]
    print(f"\ninfo Lorentz boost invariance (Wm=0.35, v_rel=0.55): |dM1/M1|={rel_M1:.2e}, |dM2/M2|={rel_M2:.2e}")
    check("Lorentz invariance: boosted frame preserves outgoing wall rest masses to < 1e-3", rel_M1 < 1e-3 and rel_M2 < 1e-3)

    # Physical findings for Option 2b:
    # 1) Quasi-elastic bounce: >99% of incoming KE stays in cold translational recoil (f_heat < 0.01, f_bulk < 0.01)
    check(
        "Option 2b phi^6 bounce is quasi-elastic (f_heat < 1%, f_bulk < 1% across all runs)",
        all(r["f_heat"] < 0.01 and r["f_bulk"] < 0.01 for r in phi6_rows),
    )
    # 2) At high speed (Wm=0.35, v_rel=0.70), even the small internal excitation puts MORE heat on Wall 2 (dM2 > dM1)
    wm35_70 = [r for r in phi6_rows if abs(r["Wm"] - 0.35) < 1e-9 and abs(r["v_rel"] - 0.70) < 1e-9][0]
    wm35_55 = res_com
    check("Option 2b high-v internal excitation heats lighter Wall 2 more than Wall 1 (dM2 > dM1)", wm35_70["dM2"] > wm35_70["dM1"] > 0.0)
    # 3) Physical TK3 in phi^6: internal reheating fraction f_heat varies strongly (>5x) with Lorentz-invariant v_rel
    check(
        "TK3 (phi^6): internal reheating f_heat varies strongly (>5x) with incoming v_rel",
        wm35_70["f_heat"] / max(wm35_55["f_heat"], 1e-12) > 5.0,
    )

    if failures:
        sys.exit(f"{len(failures)} check(s) failed")
    print("\nthick_brane_d3: all checks passed")


if __name__ == "__main__":
    main()
