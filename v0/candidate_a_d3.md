# Candidate A — D3: 1+1D Thick-Wall Collision PDE & TK2–TK3 Evaluation

> Executes **D3** of `v2/10_thick_brane.md` (Option 2: two thick positive-tension walls) and evaluates kill tests **TK2** ($\Delta N_{\text{eff}}$ / $\epsilon$ vs $f$) and **TK3** (whether the collision fixes $T_2/T_1$, $\epsilon$, and $f$ from the action alone or leaves them controlled by the incoming state).
> Every numerical result below is verified by `tests/thick_brane_d3.py`.

---

## 1. Verdict

**TK3 FIRES — the thick-brane fork is PAUSED, not admitted to the ledger.**

1. **Incoming-state dependence (TK3):** Across every wall potential on the `v2/10_thick_brane.md` menu (sine-Gordon, $\phi^4$, and asymmetric 3-vacuum $\phi^6$), the outgoing energy split $f = \Delta E_2 / \Delta E_1$ and bulk radiation fraction $f_{\text{bulk}}$ depend strongly on the incoming velocities $(v_1, v_2)$ and reference frame — varying by $>2.6\times$ between COM and equal-speed frames at fixed $(W_m, v_{\text{rel}})$, and switching qualitatively between capture/bion annihilation, fractal resonance windows, and escape in $\phi^4$. The collision **fixes 0 of the 9 ledger parameters**.
2. **Wrong sign for $T_2/T_1$ in Option 2b (asymmetric positive-tension walls):** In D1–D2, Option 2b passed Cassini only because Wall 2 is strictly lighter than Wall 1 ($\sigma_2 < \sigma_1$, $\ell_+ < \ell_{\text{mid}}$). In a center-of-momentum bounce ($p_1 = p_2$), momentum conservation forces the **lighter wall ($\Sigma_2$) to carry MORE kinetic/excitation energy** than Wall 1:
   $$f = \frac{\Delta E_2}{\Delta E_1} > 1 \quad \Longrightarrow \quad \frac{T_2}{T_1} = f^{1/4} \approx 1.3\text{–}3.3 > 1.$$
   BMI requires the opposite sign ($T_2/T_1 < 0.45$, i.e. $f < 0.04$) to satisfy the CMB $\Delta N_{\text{eff}}$ bound (**TK2**).
3. **Negligible bulk radiation in Option 2b ($\epsilon \ll f$):** In the topological 3-vacuum double-kink bounce ($W: -1 \to W_m \to +1$), the walls repel without annihilating, radiating $< 10^{-3}$ of their kinetic energy into the bulk ($\epsilon \lesssim 2 \times 10^{-3} \ll f$). That violates the Schwarzschild–AdS existence condition $\epsilon \ge f$ of `v2/04c_approach.md` unless a separate dissipative/gravitational-backreaction channel dominates.
4. **Symmetric Option 2a ($\phi^4$) forces $T_2/T_1 = 1$:** By exact left–right symmetry, equal-tension walls always split outgoing energy equally ($E_R/E_L = 1.000000$, $T_2/T_1 = 1$), violating $\Delta N_{\text{eff}} < 0.3$ (TK2) unless an external asymmetry or warp is added — and below $v_c \approx 0.26$ (outside narrow 2-bounce resonance windows such as $v \approx 0.20$) the walls annihilate into a decaying bion instead of separating.

---

## 2. Numerical Method

We integrate the canonical 1+1D scalar field equation in the flat-space $(t, y)$ probe limit (the standard Takamizu–Maeda / Campbell–Schonfeld–Wingate collision slice):
$$\partial_t^2 W = \partial_y^2 W - \frac{dU}{dW},$$
using a 4th-order central spatial Laplacian and a symplectic velocity-Verlet time integrator on a causally isolated domain (boundaries never reached by any signal before $t_{\text{end}}$). Total energy $E = \int \left(\frac{1}{2}W_t^2 + \frac{1}{2}W_y^2 + U(W)\right) dy$ is conserved to $|\Delta E / E_0| \sim 10^{-8}\text{–}10^{-4}$ across all runs.

Three potentials from the `v2/10_thick_brane.md` §3 menu are evolved:
1. **Sine-Gordon control:** $U(W) = 1 - \cos W$ (integrable; must give zero bulk radiation).
2. **Option 2a (symmetric $\phi^4$):** $U(W) = \frac{1}{2}(1 - W^2)^2$, kink–antikink collision at $v \in \{0.15, 0.35, 0.55\}$.
3. **Option 2b (asymmetric 3-vacuum $\phi^6$):** $U(W) = \frac{1}{2}(1 - W^2)^2 (W - W_m)^2$, with three degenerate vacua at $W \in \{-1, W_m, +1\}$ and two strictly positive-tension BPS walls:
   - Wall 1 ($-1 \to W_m$): $\sigma_1 = \frac{(W_m + 1)^3 (3 - W_m)}{12}$
   - Wall 2 ($W_m \to +1$): $\sigma_2 = \frac{(1 - W_m)^3 (3 + W_m)}{12}$
   For $W_m > 0$, $\sigma_2 < \sigma_1$, matching Option 2b's $\ell_+ < \ell_{\text{mid}}$ hierarchy.

---

## 3. Collision Sweep Results (`tests/thick_brane_d3.py`)

### 3.1 Integrable control & Option 2a ($\phi^4$)

| Model | $v$ | Outcome | $|\Delta E / E_0|$ | $E_R / E_L$ | $f = \Delta E_2 / \Delta E_1$ | $\epsilon = E_{\text{bulk}} / \Delta E_1$ |
|---|---:|---|---:|---:|---:|---:|
| Sine-Gordon | 0.50 | pass-through | $1.36 \times 10^{-8}$ | — | — | $0.0000$ |
| $\phi^4$ (2a) | 0.15 | **bion / capture** | $2.39 \times 10^{-4}$ | 1.000000 | 1.0000 | $\infty$ (no escape) |
| $\phi^4$ (2a) | 0.35 | escape | $4.74 \times 10^{-4}$ | 1.000000 | 1.0000 | 0.155 |
| $\phi^4$ (2a) | 0.55 | escape | $2.01 \times 10^{-4}$ | 1.000000 | 1.0000 | 0.143 |

*(Note: $v = 0.20$ lies inside the known Campbell–Schonfeld–Wingate 2-bounce resonance window and escapes with $\epsilon \approx 0.99$, further illustrating the fractal sensitivity of $\phi^4$ collisions to incoming velocity.)*

### 3.2 Option 2b (asymmetric 3-vacuum $\phi^6$, COM frame)

| $W_m$ | $\sigma_2 / \sigma_1$ | $v_{\text{rel}}$ | $|\Delta E / E_0|$ | Sep | $f = \Delta E_2 / \Delta E_1$ | $T_2 / T_1 = f^{1/4}$ | $f_{\text{bulk}}$ | $\epsilon$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.00 | 1.000 | 0.40 | $6.07 \times 10^{-8}$ | 20.0 | 1.000 | 1.000 | 0.0000 | 0.0000 |
| 0.00 | 1.000 | 0.55 | $1.92 \times 10^{-7}$ | 25.0 | 0.999 | 1.000 | 0.0000 | 0.0000 |
| 0.00 | 1.000 | 0.70 | $2.05 \times 10^{-7}$ | 31.4 | 1.001 | 1.000 | 0.0000 | 0.0000 |
| 0.20 | 0.339 | 0.40 | $3.72 \times 10^{-8}$ | 20.2 | **3.523** | **1.370** | 0.0000 | 0.0000 |
| 0.20 | 0.339 | 0.55 | $5.02 \times 10^{-7}$ | 24.8 | **3.076** | **1.324** | 0.0000 | 0.0001 |
| 0.20 | 0.339 | 0.70 | $4.31 \times 10^{-6}$ | 30.5 | **2.825** | **1.296** | 0.0005 | 0.0018 |
| 0.35 | 0.141 | 0.40 | $1.80 \times 10^{-7}$ | 20.9 | **116.449** | **3.285** | 0.0000 | 0.0004 |
| 0.35 | 0.141 | 0.55 | $3.48 \times 10^{-7}$ | 25.0 | **11.494** | **1.841** | 0.0000 | 0.0002 |
| 0.35 | 0.141 | 0.70 | $7.70 \times 10^{-6}$ | 29.8 | **7.794** | **1.671** | 0.0002 | 0.0019 |

### 3.3 Direct TK3 incoming-frame test ($W_m = 0.35, v_{\text{rel}} = 0.55$)

| Incoming state | $f = \Delta E_2 / \Delta E_1$ | $T_2 / T_1 = f^{1/4}$ | $f_{\text{bulk}}$ |
|---|---:|---:|---:|
| Center-of-momentum ($p_1 = p_2$) | **11.494** | **1.841** | 0.0000 |
| Equal-speed ($v_1 = v_2$) | **4.420** | **1.450** | 0.0000 |

At identical action parameters $(W_m, w)$ and identical relative speed $v_{\text{rel}}$, changing the incoming frame shifts $f$ by **$2.60\times$** (and varying $v_{\text{rel}}$ from $0.40$ to $0.70$ at $W_m = 0.35$ shifts $f$ by **$14.9\times$**).

---

## 4. Caveats & What Full 5D/6D Gravity Could Still Change

This D3 calculation is the flat-space 1+1D scalar probe limit (no dynamical bulk metric $A(t,y)$). Including full 5D/6D Einstein–scalar backreaction (Takamizu–Maeda with dynamical $A(t,y)$) would add gravitational radiation and warp-factor redshift between $\Sigma_1$ and $\Sigma_2$. However:
- A static warp factor $\Omega = e^{-d/\ell_{\text{mid}}}$ redshifts *energies* measured on $\Sigma_2$ by $\Omega$, which could reduce $T_2/T_1$ only if the observer's brane is Wall 1 ($\Sigma_1$, UV) and the bulk radiation stays suppressed — which still **does not** remove TK3's incoming-velocity dependence ($v_1, v_2$ remain free initial data).
- Therefore, **D3 does not pay for the +2 parameter cost** ($w$ and $\ell_{\text{mid}}/\ell_+$) identified in D1–D2. Under `v2/10_thick_brane.md` §5 (**TK3**), the thick-brane fork stays **paused** rather than admitted to the parameter ledger.

---

## 5. Next Options

1. **Follow Option 2a's Casimir-stabilized path (as noted):** Accept that late-time dark energy is killed ($d < 138\,\mu\text{m}$, $m_d > 4.5\,\text{meV}$), and check whether a Casimir-stabilized symmetric two-wall core gives a clean, falsifiable fifth-force / KK prediction without needing Option 2b's warped IR hierarchy.
2. **Return to `v2/` §9 (zero new parameters):** Complete the three unchecked items on the frozen 9-parameter ledger ($\Delta N_{\text{eff}}$ range from $\epsilon + f$, Hubble-tension check, and a cosmological second handle for circle-modulus DM).
3. **Full 5D Einstein–scalar collision (beyond flat probe):** Only warranted if a specific dynamical mechanism fixes $(v_1, v_2)$ before collision (e.g. from an explicit pre-collision potential), otherwise TK3 still applies.
