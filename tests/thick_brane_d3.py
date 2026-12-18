"""D3: 1+1D thick-wall collision PDE solver for Candidate A (v2/10_thick_brane.md §3, §5).

Computes two-wall collisions from approach through separation for three canonical scalar
potentials on the menu:
  1. Sine-Gordon (integrable control): U(W) = 1 - cos(W). Verifies numerical accuracy
     (bulk radiation loss < 1%, energy conservation < 1e-4).
  2. Symmetric phi^4 double-well (Option 2a / equal tensions): U(W) = (1/2)(1 - W^2)^2.
     Kink-antikink collisions across v_in in [0.20, 0.70].
  3. Asymmetric 3-vacuum phi^6 double-kink (Option 2b / unequal positive tensions):
     U(W) = (1/2)(1 - W^2)^2 (W - W_m)^2 with W_m in {0.0, 0.2, 0.35}.
     Wall 1 (-1 -> W_m, tension sigma_1) and Wall 2 (W_m -> +1, tension sigma_2 < sigma_1)
     collide in the center-of-momentum frame across relative velocities v_rel.

Outputs measured after separation:
  - Total energy conservation |Delta E / E_0|
  - Outgoing wall excitation energies Delta E_1 = E_1 - sigma_1, Delta E_2 = E_2 - sigma_2
  - Outgoing energy split f = Delta E_2 / Delta E_1 and implied T_2 / T_1 = f^(1/4)
  - Outgoing bulk radiation fraction f_bulk = E_bulk / E_kin_in and epsilon = E_bulk / Delta E_1

Evaluates kill criteria TK2 (Delta N_eff) and TK3 (incoming-state dependence) from
v2/10_thick_brane.md §5.

Requires numpy, scipy. Run: python3 tests/thick_brane_d3.py
"""
from __future__ import annotations

import math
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
    # 2nd-order near boundary (radiation never reaches boundary)
    d2[1] = (W[0] - 2.0 * W[1] + W[2]) / (dy * dy)
    d2[-2] = (W[-3] - 2.0 * W[-2] + W[-1]) / (dy * dy)
    return d2


def energy_density(W: np.ndarray, Wt: np.ndarray, dy: float, U_fn) -> np.ndarray:
    Wy = np.gradient(W, dy, edge_order=2)
    return 0.5 * Wt * Wt + 0.5 * Wy * Wy + U_fn(W)


def evolve_verlet(W0: np.ndarray, Wt0: np.ndarray, dy: float, dt: float, n_steps: int, dUdW_fn):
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


# --- Model 1: Sine-Gordon (integrable control) ---------------------------------------
def run_sine_gordon(v: float = 0.5):
    L, dy, dt = 45.0, 0.08, 0.03
    y = np.arange(-L, L + 0.5 * dy, dy)
    y0 = 10.0
    gam = 1.0 / math.sqrt(1.0 - v * v)
    t_end = 2.0 * y0 / v + 12.0
    n_steps = int(round(t_end / dt))

    # Kink (0 -> 2pi) at -y0 moving +v, antikink (2pi -> 0) at +y0 moving -v
    def W_init(t: float) -> np.ndarray:
        wk = 4.0 * np.arctan(np.exp(gam * (y + y0 - v * t)))
        wak = 4.0 * np.arctan(np.exp(-gam * (y - y0 + v * t)))
        return wk + wak - 2.0 * math.pi

    W0 = W_init(0.0)
    Wt0 = (W_init(1e-5) - W_init(-1e-5)) / 2e-5
    U_fn = lambda w: 1.0 - np.cos(w)
    dU_fn = lambda w: np.sin(w)

    E0 = float(np.trapezoid(energy_density(W0, Wt0, dy, U_fn), y))
    W, Wt = evolve_verlet(W0, Wt0, dy, dt, n_steps, dU_fn)
    e_end = energy_density(W, Wt, dy, U_fn)
    E_end = float(np.trapezoid(e_end, y))
    rel_E = abs(E_end - E0) / E0

    # Bulk radiation = energy outside wall windows (walls passed through to +/- (v*t_end - y0))
    y_exp = v * (n_steps * dt) - y0
    mask_walls = (np.abs(y - y_exp) < 8.0) | (np.abs(y + y_exp) < 8.0)
    E_bulk = float(np.trapezoid(np.where(mask_walls, 0.0, e_end), y))
    E_kin_in = E0 - 16.0  # rest mass of kink + antikink = 8 + 8 = 16
    f_bulk = E_bulk / E_kin_in
    return rel_E, f_bulk


# --- Model 2: Symmetric phi^4 kink-antikink ------------------------------------------
def run_phi4(v: float):
    L, dy, dt = 55.0, 0.08, 0.03
    y = np.arange(-L, L + 0.5 * dy, dy)
    y0 = 10.0
    gam = 1.0 / math.sqrt(1.0 - v * v)
    t_end = 2.0 * y0 / v + 18.0
    n_steps = int(round(t_end / dt))

    def W_init(t: float) -> np.ndarray:
        return np.tanh(gam * (y + y0 - v * t)) - np.tanh(gam * (y - y0 + v * t)) - 1.0

    W0 = W_init(0.0)
    Wt0 = (W_init(1e-5) - W_init(-1e-5)) / 2e-5
    U_fn = lambda w: 0.5 * (1.0 - w * w) ** 2
    dU_fn = lambda w: -2.0 * w * (1.0 - w * w)

    sigma = 4.0 / 3.0
    E0 = float(np.trapezoid(energy_density(W0, Wt0, dy, U_fn), y))
    W, Wt = evolve_verlet(W0, Wt0, dy, dt, n_steps, dU_fn)
    e_end = energy_density(W, Wt, dy, U_fn)
    E_end = float(np.trapezoid(e_end, y))
    rel_E = abs(E_end - E0) / E0

    # Check if walls escaped or captured into a bion at y = 0
    # Split into left (y < 0) and right (y > 0) halves
    E_left = float(np.trapezoid(e_end[y <= 0], y[y <= 0]))
    E_right = float(np.trapezoid(e_end[y >= 0], y[y >= 0]))
    # Find peak energy position on left and right
    idx_L = int(np.argmax(e_end * (y < -2.0)))
    idx_R = int(np.argmax(e_end * (y > 2.0)))
    escaped = bool(e_end[idx_L] > 0.2 and e_end[idx_R] > 0.2 and abs(y[idx_R] - y[idx_L]) > 6.0)
    if escaped:
        yL, yR = y[idx_L], y[idx_R]
        mL = np.abs(y - yL) < 5.0
        mR = np.abs(y - yR) < 5.0
        E1 = float(np.trapezoid(np.where(mL, e_end, 0.0), y))
        E2 = float(np.trapezoid(np.where(mR, e_end, 0.0), y))
        E_bulk = max(0.0, E_end - E1 - E2)
        dE1, dE2 = max(1e-9, E1 - sigma), max(1e-9, E2 - sigma)
        f_split = dE2 / dE1
        eps = E_bulk / dE1
    else:
        E_bulk = E_end
        f_split = 1.0
        eps = float("inf")
    sym_ratio = E_right / E_left
    return rel_E, escaped, sym_ratio, f_split, eps


# --- Model 3: Asymmetric 3-vacuum phi^6 double-kink (Option 2b) ----------------------
def bps_kink_table(W_left: float, W_right: float, Wm: float, xi_max: float = 40.0, n_pts: int = 8001):
    """Solve dW/dxi = (1 - W^2) |W - Wm| centered at midpoint (W_left + W_right)/2."""
    W_mid = 0.5 * (W_left + W_right)
    rhs = lambda xi, w: (1.0 - w * w) * np.abs(w - Wm)
    xi_pos = np.linspace(0.0, xi_max, n_pts // 2 + 1)
    sol_p = solve_ivp(rhs, (0.0, xi_max), [W_mid], t_eval=xi_pos, rtol=1e-11, atol=1e-13)
    sol_m = solve_ivp(rhs, (0.0, -xi_max), [W_mid], t_eval=-xi_pos, rtol=1e-11, atol=1e-13)
    xi_all = np.concatenate((sol_m.t[::-1][:-1], sol_p.t))
    W_all = np.concatenate((sol_m.y[0][::-1][:-1], sol_p.y[0]))
    return xi_all, W_all


def phi6_tensions(Wm: float) -> tuple[float, float]:
    s1 = ((Wm + 1.0) ** 3) * (3.0 - Wm) / 12.0
    s2 = ((1.0 - Wm) ** 3) * (3.0 + Wm) / 12.0
    return s1, s2


def run_phi6_collision(Wm: float, v_rel: float, com_frame: bool = True):
    """Collide Wall 1 (-1 -> Wm, tension sigma_1) and Wall 2 (Wm -> +1, tension sigma_2)."""
    s1, s2 = phi6_tensions(Wm)
    # Center-of-momentum velocities for given relative velocity v_rel = (v1 + v2)/(1 + v1 v2)
    if com_frame:
        # Solve s1 * v1 / sqrt(1 - v1^2) = s2 * v2 / sqrt(1 - v2^2) with v2 = (v_rel - v1)/(1 - v_rel*v1)
        lo, hi = 0.0, v_rel
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            v2_m = (v_rel - mid) / (1.0 - v_rel * mid)
            p1 = s1 * mid / math.sqrt(1.0 - mid * mid)
            p2 = s2 * v2_m / math.sqrt(1.0 - v2_m * v2_m)
            if p1 < p2:
                lo = mid
            else:
                hi = mid
        v1 = 0.5 * (lo + hi)
        v2 = (v_rel - v1) / (1.0 - v_rel * v1)
    else:
        # Equal-speed incoming frame: v1 = v2 = v_in such that 2 v_in / (1 + v_in^2) = v_rel
        v1 = (1.0 - math.sqrt(1.0 - v_rel * v_rel)) / v_rel
        v2 = v1

    gam1 = 1.0 / math.sqrt(1.0 - v1 * v1)
    gam2 = 1.0 / math.sqrt(1.0 - v2 * v2)

    xi1, W1_tab = bps_kink_table(-1.0, Wm, Wm)
    xi2, W2_tab = bps_kink_table(Wm, 1.0, Wm)

    # Initial separation large enough that tails do not overlap
    y0 = 14.0
    t_hit = 2.0 * y0 / (v1 + v2)
    t_end = t_hit + 35.0
    L = max(85.0, y0 + t_end + 10.0)
    dy, dt = 0.10, 0.035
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

    E0 = float(np.trapezoid(energy_density(W0, Wt0, dy, U_fn), y))
    E_kin_in = E0 - (s1 + s2)
    W, Wt = evolve_verlet(W0, Wt0, dy, dt, n_steps, dU_fn)
    e_end = energy_density(W, Wt, dy, U_fn)
    E_end = float(np.trapezoid(e_end, y))
    rel_E = abs(E_end - E0) / E0

    # Locate Wall 1 (W = (-1 + Wm)/2) and Wall 2 (W = (Wm + 1)/2) after bounce
    W1_mid = 0.5 * (-1.0 + Wm)
    W2_mid = 0.5 * (Wm + 1.0)
    y1_pos = float(y[int(np.argmin(np.abs(W - W1_mid)))])
    y2_pos = float(y[int(np.argmin(np.abs(W - W2_mid)))])
    sep = y2_pos - y1_pos
    half_win = min(10.0, 0.48 * max(sep, 2.0))
    m1 = np.abs(y - y1_pos) <= half_win
    m2 = np.abs(y - y2_pos) <= half_win
    E1 = float(np.trapezoid(np.where(m1, e_end, 0.0), y))
    E2 = float(np.trapezoid(np.where(m2, e_end, 0.0), y))
    E_bulk = max(0.0, E_end - E1 - E2)
    # Match window rest energy on static BPS profiles so small Delta E_1 has no tail clipping
    e1_static = (1.0 - W1_tab * W1_tab) ** 2 * (W1_tab - Wm) ** 2
    e2_static = (1.0 - W2_tab * W2_tab) ** 2 * (W2_tab - Wm) ** 2
    s1_win = float(np.trapezoid(np.where(np.abs(xi1) <= half_win, e1_static, 0.0), xi1))
    s2_win = float(np.trapezoid(np.where(np.abs(xi2) <= half_win, e2_static, 0.0), xi2))
    dE1 = max(1e-9, E1 - s1_win)
    dE2 = max(1e-9, E2 - s2_win)
    f_split = dE2 / dE1
    t2_t1 = f_split ** 0.25
    f_bulk = E_bulk / E_kin_in
    eps = E_bulk / dE1
    return {
        "Wm": Wm,
        "v_rel": v_rel,
        "v1": v1,
        "v2": v2,
        "s2_over_s1": s2 / s1,
        "rel_E": rel_E,
        "sep": sep,
        "f_split": f_split,
        "T2_T1": t2_t1,
        "f_bulk": f_bulk,
        "eps": eps,
    }


def main() -> None:
    print("=== 1. Sine-Gordon integrable control (v = 0.5) ===")
    rel_sg, f_bulk_sg = run_sine_gordon(0.5)
    print(f"info Sine-Gordon: |dE/E0| = {rel_sg:.2e}, bulk radiation fraction = {f_bulk_sg:.4f}")
    check("Sine-Gordon energy conserved to < 1e-4", rel_sg < 1e-4)
    check("Sine-Gordon bulk radiation < 1% (integrable control)", f_bulk_sg < 0.01)

    print("\n=== 2. Symmetric phi^4 kink-antikink (Option 2a) ===")
    phi4_results = []
    for v in (0.15, 0.35, 0.55):
        rel_e, escaped, sym_r, f_sp, eps = run_phi4(v)
        phi4_results.append((v, rel_e, escaped, sym_r, f_sp, eps))
        state = "escape" if escaped else "bion/capture"
        print(f"info phi^4 v={v:.2f}: {state:12s} |dE/E0|={rel_e:.2e}, E_R/E_L={sym_r:.6f}, f={f_sp:.4f}, eps={eps:.3f}")
    check("phi^4 energy conserved to < 1e-3 for all runs", all(r[1] < 1e-3 for r in phi4_results))
    check("phi^4 v=0.15 captures into bion (< v_c ~ 0.26); v=0.35,0.55 escape", (not phi4_results[0][2]) and phi4_results[1][2] and phi4_results[2][2])
    check("phi^4 symmetric collision forces T_2/T_1 = 1 (E_R/E_L = 1 to 1e-4)", all(abs(r[3] - 1.0) < 1e-4 for r in phi4_results))

    print("\n=== 3. Asymmetric 3-vacuum phi^6 double-kink (Option 2b, COM frame) ===")
    phi6_rows = []
    for Wm in (0.0, 0.20, 0.35):
        for v_rel in (0.40, 0.55, 0.70):
            res = run_phi6_collision(Wm, v_rel, com_frame=True)
            phi6_rows.append(res)
            print(
                f"info phi^6 Wm={Wm:.2f} (s2/s1={res['s2_over_s1']:.3f}) v_rel={v_rel:.2f}: "
                f"|dE/E0|={res['rel_E']:.2e}, sep={res['sep']:.1f}, "
                f"f=dE2/dE1={res['f_split']:.3f} (T2/T1={res['T2_T1']:.3f}), "
                f"f_bulk={res['f_bulk']:.4f}, eps={res['eps']:.4f}"
            )
    check("phi^6 energy conserved to < 1e-3 for all runs", all(r["rel_E"] < 1e-3 for r in phi6_rows))
    check("phi^6 topological double-kink always bounces and separates (sep > 10)", all(r["sep"] > 10.0 for r in phi6_rows))

    # Compare COM frame vs equal-speed frame at Wm=0.35, v_rel=0.55 to test TK3 directly:
    res_com = [r for r in phi6_rows if abs(r["Wm"] - 0.35) < 1e-9 and abs(r["v_rel"] - 0.55) < 1e-9][0]
    res_eqv = run_phi6_collision(0.35, 0.55, com_frame=False)
    print(
        f"\ninfo TK3 frame check (Wm=0.35, v_rel=0.55): "
        f"COM f={res_com['f_split']:.3f} (T2/T1={res_com['T2_T1']:.3f}, f_bulk={res_com['f_bulk']:.4f})  vs  "
        f"equal-v f={res_eqv['f_split']:.3f} (T2/T1={res_eqv['T2_T1']:.3f}, f_bulk={res_eqv['f_bulk']:.4f})"
    )
    # Key physics checks for TK3:
    # 1) In COM frame, lighter wall (Wall 2, sigma_2 < sigma_1) carries MORE kinetic energy (f > 1, T2/T1 > 1)!
    asym_com = [r for r in phi6_rows if r["Wm"] > 0.1]
    check("Option 2b COM collision puts MORE energy on the lighter wall (f > 1, T2/T1 > 1)", all(r["f_split"] > 1.0 for r in asym_com))
    # 2) Energy split f changes by > 2x when switching incoming frame (COM vs equal-v) -> incoming-state dependent (TK3!)
    ratio_frames = res_com["f_split"] / res_eqv["f_split"]
    check("TK3 check: energy split f depends strongly (>2x) on incoming frame/state", ratio_frames > 2.0 or ratio_frames < 0.5)
    # 3) Bulk radiation fraction f_bulk varies strongly with incoming velocity v_rel at fixed Wm=0.35:
    wm35 = [r for r in phi6_rows if abs(r["Wm"] - 0.35) < 1e-9]
    f_bulk_vals = [r["f_bulk"] for r in wm35]
    check("TK3 check: bulk radiation fraction varies with incoming velocity v_rel", max(f_bulk_vals) / max(min(f_bulk_vals), 1e-9) > 1.5)

    if failures:
        sys.exit(f"{len(failures)} check(s) failed")
    print("\nthick_brane_d3: all checks passed")


if __name__ == "__main__":
    main()
