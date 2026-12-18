# Candidate A — D3: 1+1D Thick-Wall Collision PDE & TK2–TK3 Evaluation

> Executes **D3** of `v2/10_thick_brane.md` (Option 2: two thick positive-tension walls) and evaluates kill tests **TK2** ($\Delta N_{\text{eff}}$ / $\epsilon$ vs $f$) and **TK3** (whether the collision fixes $T_2/T_1$, $\epsilon$, and $f$ from the action alone or leaves them controlled by the incoming state).
> Every numerical result below is verified by `tests/thick_brane_d3.py`.

---

## 1. Verdict

**TK3 FIRES — the thick-brane fork is PAUSED, not admitted to the ledger.**

1. **Incoming-velocity dependence (TK3, Lorentz-invariant):** At fixed action parameters, varying the physical Lorentz-invariant incoming relative velocity $v_{\text{rel}}$ controls the outgoing reheating and radiation across every potential on the `v2/10_thick_brane.md` menu:
   - In **Option 2a ($\phi^4$)**: changing $v$ switches qualitatively between bion capture/annihilation ($v = 0.15$) and escape ($v = 0.35, 0.55$), drops the internal reheating fraction $f_{\text{heat}}$ from $59.4\%$ to $33.4\%$, and doubles $\epsilon_{\text{int}} = E_{\text{bulk}} / \Delta M_1$ from $0.136$ to $0.273$.
   - In **Option 2b ($\phi^6$, $W_m = 0.35$)**: increasing $v_{\text{rel}}$ from $0.40 \to 0.55 \to 0.70$ raises the internal reheating fraction $f_{\text{heat}}$ from $< 10^{-4}$ to $2.0 \times 10^{-4}$ to $3.3 \times 10^{-3}$ ($>15\times$ jump from $0.55$ to $0.70$).
   D3 therefore **fixes 0 of the 9 ledger parameters** and does not pay for the +2 parameter cost ($w, \ell_{\text{mid}}/\ell_+$) from D1–D2.
2. **Quasi-elastic bounce in Option 2b ($\phi^6$):** Once cold translational recoil ($E_{\text{kin},i} = E_i - M_i^{\text{out}}$) is separated from Lorentz-invariant internal wall reheating ($\Delta M_i = \sqrt{E_i^2 - P_i^2} - M_i^{\text{in}}$), the topological 3-vacuum double-kink bounce ($W: -1 \to W_m \to +1$) is **$>99.6\%$ elastic** across all tested speeds ($f_{\text{heat}} < 0.35\%$, $f_{\text{bulk}} < 0.05\%$). Topological protection prevents annihilation, so the bounce barely reheats either brane and produces negligible bulk radiation ($\epsilon \ll 1$).
3. **Wrong sign for $T_2/T_1$ in both options (TK2):**
   - In **Option 2a ($\phi^4$)**: exact left–right symmetry forces $\Delta M_2 = \Delta M_1$ ($T_2 / T_1 = 1$), violating the CMB $\Delta N_{\text{eff}} < 0.3$ bound ($T_2/T_1 < 0.45$).
   - In **Option 2b ($\phi^6$)**: even for the tiny internal excitation at $W_m = 0.35, v_{\text{rel}} = 0.70$, the lighter Wall 2 absorbs more internal heat than Wall 1 ($\Delta M_2 = 8.63 \times 10^{-5} \gg \Delta M_1 = 5.17 \times 10^{-7}$), and in COM recoil Wall 2 also carries $\sim \sigma_1/\sigma_2 \approx 6.2\text{–}6.8\times$ more kinetic energy — the opposite sign from the cold $\Sigma_2$ required by $\Delta N_{\text{eff}}$.

---

## 2. Numerical Method & Lorentz-Invariant Diagnostics

We integrate the canonical 1+1D scalar field equation in the flat-space $(t, y)$ probe limit:
$$\partial_t^2 W = \partial_y^2 W - \frac{dU}{dW},$$
using a 4th-order central spatial Laplacian and symplectic velocity-Verlet time-stepping on a causally isolated domain (boundaries never reached before $t_{\text{end}}$). Total energy is conserved to $|\Delta E / E_0| \sim 10^{-8}\text{–}10^{-4}$.

To avoid counting cold translational motion as reheating and to eliminate $O(\Delta y^2)$ grid-mismatch bias, each wall's rest mass is computed from the **Lorentz-invariant** energy–momentum norm on the **same simulation grid**:
$$M_i = \sqrt{E_i^2 - P_i^2}, \qquad P_i = -\int_{\text{win}_i} W_t W_y \, dy,$$
giving:
- **Internal reheating (frame-invariant):** $\Delta M_i = M_i^{\text{out}} - M_i^{\text{in}}$, with $f_{\text{heat}} = (\Delta M_1 + \Delta M_2) / E_{\text{kin,CM}}$.
- **Cold translational recoil:** $E_{\text{kin},i} = E_i^{\text{out}} - M_i^{\text{out}}$.
- **Bulk radiation fraction:** $f_{\text{bulk}} = E_{\text{bulk}} / E_{\text{kin,CM}}$.

Boost invariance is verified directly by comparing the same $(W_m = 0.35, v_{\text{rel}} = 0.55)$ collision in the COM frame vs. the equal-speed boosted frame: outgoing rest masses $M_1^{\text{out}}, M_2^{\text{out}}$ agree to $< 10^{-4}$.

---

## 3. Collision Sweep Results (`tests/thick_brane_d3.py`)

### 3.1 Integrable control & Option 2a ($\phi^4$)

| Model | $v$ | Outcome | $|\Delta E / E_0|$ | $E_R / E_L$ | $f_{\text{heat}}$ | $f_{\text{bulk}}$ | $\epsilon_{\text{int}} = E_{\text{bulk}} / \Delta M_1$ |
|---|---:|---|---:|---:|---:|---:|---:|
| Sine-Gordon | 0.50 | pass-through | $1.36 \times 10^{-8}$ | — | — | $0.0000$ | — |
| $\phi^4$ (2a) | 0.15 | **bion / capture** | $2.39 \times 10^{-4}$ | 1.000000 | — | — | $\infty$ (no escape) |
| $\phi^4$ (2a) | 0.35 | escape | $4.74 \times 10^{-4}$ | 1.000000 | **0.594** | 0.040 | **0.136** |
| $\phi^4$ (2a) | 0.55 | escape | $2.01 \times 10^{-4}$ | 1.000000 | **0.334** | 0.046 | **0.273** |

### 3.2 Option 2b (asymmetric 3-vacuum $\phi^6$, COM frame)

Potential $U(W) = \frac{1}{2}(1 - W^2)^2(W - W_m)^2$ with exact BPS tensions $\sigma_1 = \frac{(W_m+1)^3(3-W_m)}{12}$ and $\sigma_2 = \frac{(1-W_m)^3(3+W_m)}{12}$ ($\sigma_2 < \sigma_1$ for $W_m > 0$):

| $W_m$ | $\sigma_2 / \sigma_1$ | $v_{\text{rel}}$ | $|\Delta E / E_0|$ | Sep | $\Delta M_1$ | $\Delta M_2$ | $f_{\text{heat}}$ | $f_{\text{bulk}}$ | $E_{\text{kin},2} / E_{\text{kin},1}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.00 | 1.000 | 0.40 | $< 10^{-7}$ | 29.4 | $\sim 0$ | $\sim 0$ | 0.0000 | 0.0000 | 1.000 |
| 0.00 | 1.000 | 0.55 | $< 10^{-6}$ | 28.0 | $\sim 0$ | $\sim 0$ | 0.0000 | 0.0000 | 0.999 |
| 0.00 | 1.000 | 0.70 | $< 10^{-6}$ | 26.7 | $3.2 \times 10^{-7}$ | $3.2 \times 10^{-7}$ | 0.0000 | 0.0000 | 1.000 |
| 0.20 | 0.339 | 0.40 | $< 10^{-7}$ | 29.8 | $\sim 0$ | $\sim 0$ | 0.0000 | 0.0000 | 2.891 |
| 0.20 | 0.339 | 0.55 | $< 10^{-6}$ | 28.3 | $1.6 \times 10^{-8}$ | $1.3 \times 10^{-6}$ | 0.0001 | 0.0000 | 2.822 |
| 0.20 | 0.339 | 0.70 | $< 10^{-5}$ | 27.0 | $1.4 \times 10^{-6}$ | $4.5 \times 10^{-5}$ | 0.0012 | 0.0005 | 2.707 |
| 0.35 | 0.141 | 0.40 | $< 10^{-7}$ | 30.6 | $\sim 0$ | $\sim 0$ | 0.0000 | 0.0000 | 6.821 |
| 0.35 | 0.141 | 0.55 | $< 10^{-6}$ | 28.9 | $\sim 0$ | $2.3 \times 10^{-6}$ | **0.0002** | 0.0000 | 6.583 |
| 0.35 | 0.141 | 0.70 | $< 10^{-5}$ | 27.5 | $5.2 \times 10^{-7}$ | $8.6 \times 10^{-5}$ | **0.0033** | 0.0003 | 6.185 |

---

## 4. Caveats & Next Options

This D3 calculation is the flat-space 1+1D scalar probe limit (no dynamical bulk metric $A(t,y)$). Full 5D/6D Einstein–scalar backreaction (Takamizu–Maeda) would add gravitational radiation and warp redshift, but still leaves the incoming relative speed $v_{\text{rel}}$ as free initial data — so **TK3 still applies**, and D3 does not pay for the +2 parameter cost ($w, \ell_{\text{mid}}/\ell_+$).

Next options:
1. **Follow Option 2a's Casimir-stabilized path (as noted):** Accept that late-time dark energy is killed ($d < 138\,\mu\text{m}$, $m_d > 4.5\,\text{meV}$), and check whether a Casimir-stabilized symmetric two-wall core yields a falsifiable fifth-force / KK prediction without Option 2b's warped IR hierarchy.
2. **Return to `v2/` §9 (zero new parameters):** Complete the three unchecked items on the frozen 9-parameter ledger ($\Delta N_{\text{eff}}$ range from $\epsilon + f$, Hubble-tension check, and a cosmological second handle for circle-modulus DM).
