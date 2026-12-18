# Candidate A (Option 2: Two Thick Positive-Tension Walls) — D1 & D2

**Status (2026-12-17): D1 and D2 complete; TK1 passed via Option 2b (Option 2a fails Cassini for an unstabilized separation modulus).**
Symbolic and numerical checks: `python3 tests/thick_brane_d1_d2.py`.
Nothing here modifies `v2/` or its frozen 9-parameter ledger; this executes steps 1–2 of `v2/10_thick_brane.md` §7 for Candidate A (`v0/frameworks.md`).

| deliverable / kill | Option 2a (symmetric, flat core) | Option 2b (asymmetric, warped core) |
|---|---|---|
| **D1** static flat canonical-scalar solution | **passes** (double-kink, AdS$_6$–Minkowski$_6$–AdS$_6$, $U$ tuned to 3 vacua) | **passes** (double-kink, 3 AdS$_6$ vacua with $\ell_+ < \ell_{\text{mid}}$) |
| **D2a** 4D gravity localization ($M_{Pl}^2 < \infty$) | **passes** ($M_{Pl}^2 = M_5^3(d + 2\ell/3)$) | **passes** ($M_{Pl}^2 = \frac{M_5^3}{3}[(\ell_-+\ell_{\text{mid}}) - (\ell_{\text{mid}}-\ell_+)e^{-3d/\ell_{\text{mid}}}]$) |
| **D2b** Cassini ($\omega_{\text{BD}} > 4\times 10^4$) | **FAILS** ($\omega_{\text{BD}} \to 0$ as $\ell_{\text{mid}} \to \infty$; needs stabilizer $m_d > 4.5\,\text{meV}$ & $d < 138\,\mu\text{m}$) | **passes** ($\omega_{\text{BD}} = \frac{4}{3}(e^{3d/\ell_{\text{mid}}}/\eta - 1) > 4\times 10^4$ for $d/\ell_{\text{mid}} \gtrsim 3.0$ at $\eta = 1/4$) |
| **D2c** LLR ($|\dot G/G| < 7.1\times 10^{-14}\,\text{yr}^{-1}$) | fails without stabilizer | **passes** ($|\dot d/\ell_{\text{mid}}| \lesssim 10\,H_0$ at Cassini saturation) |
| **TK1** (`v2/10_thick_brane.md` §5) | fails for free modulus | **passed** |

---

## 1. D1 — Static flat canonical-scalar solutions in $D = 6$

Action for gravity plus one canonical bulk scalar $W(y)$ in the warped 6D metric
$ds^2 = e^{2A(y)}(\eta_{\mu\nu}dx^\mu dx^\nu + dz^2) + dy^2$ ($z \in S^1/\mathbb{Z}_2$, circumference $2\pi\ell_z$):
$$
S = \int d^6X\sqrt{-G}\left[\frac{M_6^4}{2}R_6 - \frac{1}{2}(\partial W)^2 - U(W)\right].
$$

### 1a. $D = 6$ superpotential reduction
Setting $A'(y) = -P(W(y))$ yields the first-order system (`tests/thick_brane_d1_d2.py`):
$$
W'(y) = 4 M_6^4\, P_W, \qquad U(W) = 8 M_6^8\, P_W^2 - 10 M_6^4\, P^2,
$$
which identically satisfies the null energy condition $A'' = -W'^2/(4M_6^4) \le 0$, the $(y,y)$
Einstein equation $10 M_6^4 A'^2 = W'^2/2 - U$, and the scalar equation $W'' + 5A'W' = dU/dW$.
Because $A'' \le 0$ everywhere, $A'(y)$ is monotonically non-increasing and **every smooth wall has
strictly positive tension**.

### 1b. Two branches of Option 2 (two positive-tension walls at $y = \pm y_0$, separation $d = 2y_0$)

To localize 4D gravity ($\int_{-\infty}^{\infty} e^{3A}\,dy < \infty$), $A'(y)$ must run from
$+1/\ell_- > 0$ at $y \to -\infty$ to $-1/\ell_+ < 0$ at $y \to +\infty$. Between the two walls
($-y_0 < y < +y_0$), $A'(y)$ takes an intermediate plateau $A'_{\text{mid}}$:

1. **Option 2a — Symmetric, flat core ($A'_{\text{mid}} = 0$, $\ell_- = \ell_+ = \ell$):**
   $$
   A'(y) = -\frac{1}{2\ell}\left[\tanh\!\left(\frac{y + y_0}{w}\right) + \tanh\!\left(\frac{y - y_0}{w}\right)\right].
   $$
   $W'^2 = \frac{2M_6^4}{\ell w}[\operatorname{sech}^2\frac{y+y_0}{w} + \operatorname{sech}^2\frac{y-y_0}{w}] > 0$
   everywhere; each wall has positive tension $4M_6^4/\ell$ (total $8M_6^4/\ell$); outer bulk is
   AdS$_6$ ($U \to -10M_6^4/\ell^2$); the core between the walls ($|y| \ll y_0$ for $y_0 \gg w$) is
   flat Minkowski$_6$ ($U \to 0$).

2. **Option 2b — Asymmetric, warped core ($A'_{\text{mid}} = -1/\ell_{\text{mid}}$ with $0 < 1/\ell_{\text{mid}} < 1/\ell_+$):**
   $$
   A'(y) = c_0 - c_1\tanh\!\left(\frac{y+y_0}{w}\right) - c_2\tanh\!\left(\frac{y-y_0}{w}\right),
   $$
   with $c_1 = \frac{1}{2}(\frac{1}{\ell_-} + \frac{1}{\ell_{\text{mid}}}) > 0$,
   $c_2 = \frac{1}{2}(\frac{1}{\ell_+} - \frac{1}{\ell_{\text{mid}}}) > 0$, and
   $c_0 = \frac{1}{2}(\frac{1}{\ell_-} - \frac{1}{\ell_+})$.
   Again $W'^2 > 0$ everywhere, and both walls have strictly positive tension:
   $\sigma_1 = 4M_6^4(\frac{1}{\ell_-} + \frac{1}{\ell_{\text{mid}}}) > 0$ (UV wall at $y = -y_0$) and
   $\sigma_2 = 4M_6^4(\frac{1}{\ell_+} - \frac{1}{\ell_{\text{mid}}}) > 0$ (IR wall at $y = +y_0$).

### 1c. Tuning (TK6)
Neither branch removes the cosmological-constant / RS tuning. In both 2a and 2b, a static flat
two-wall solution exists only because $U(W)$ is tuned to have **three** exact vacua
($U_\pm = -10M_6^4/\ell_\pm^2$ and $U_{\text{mid}} = -10M_6^4/\ell_{\text{mid}}^2$, or $0$ in 2a).
This is recorded as tuning, not a derivation.

---

## 2. D2 — Gravity localization, GR limit, Cassini, and LLR

### 2a. 4D Planck mass ($M_{Pl}^2 = M_5^3 \int_{-\infty}^{\infty} e^{3A(y)}\,dy$, $M_5^3 = \pi\ell_z M_6^4$)
Both smooth profiles converge and match their thin-wall ($d \gg w$) integrals to $\lesssim 1\%$
(`tests/thick_brane_d1_d2.py`):
- **Option 2b (normalized to $A(-y_0) = 0$ on Wall 1):**
  $$
  M_{Pl}^2(d) = \frac{M_5^3}{3}\left[(\ell_- + \ell_{\text{mid}}) - (\ell_{\text{mid}} - \ell_+)\,e^{-3d/\ell_{\text{mid}}}\right].
  $$
- **Option 2a ($\ell_{\text{mid}} \to \infty$ at fixed $\ell_- = \ell_+ = \ell$):**
  $$
  M_{Pl}^2(d) = M_5^3\left(d + \frac{2\ell}{3}\right).
  $$
GR + $\Lambda$CDM is recovered at low energies and $\dot d \to 0$ (**Kill 1 passed**).

### 2b. Moduli-approximation Brans–Dicke parameter (Cassini)
Summing the three bulk regions (left AdS$_6$, middle AdS$_6$ slice, right AdS$_6$) in the Kanno–Soda /
Brax et al. moduli approximation on Wall 1 ($n = 5$ worldvolume, `tests/check_radion.py` method):
$$
S_{\text{eff}} = \frac{M_5^3}{6}\int d^4x\left[(\ell_- + \ell_{\text{mid}})\sqrt{-h}\,R[h] - (\ell_{\text{mid}} - \ell_+)\sqrt{-f}\,R[f]\right],
\qquad f = \Omega^2 h, \quad \Omega = e^{-d/\ell_{\text{mid}}}.
$$
Defining $\eta \equiv \frac{\ell_{\text{mid}} - \ell_+}{\ell_- + \ell_{\text{mid}}} \in (0, 1)$, we have
$\Psi = 1 - \eta\,\Omega^3$ and exact Brans–Dicke parameter:
$$
\omega_{\text{BD}}(d) = \frac{4}{3}\left(\frac{e^{3d/\ell_{\text{mid}}}}{\eta} - 1\right).
$$
Checks:
- **v2 RS1 limit** ($\ell_- = \ell_+ = 0 \implies \eta = 1$): recovers $\omega_{\text{BD}} = \frac{4}{3}(e^{3d/\ell_{\text{mid}}} - 1)$ identically.
- **Option 2b passes Cassini** ($\omega_{\text{BD}} > 4\times 10^4$): at benchmark $\ell_- = \ell_{\text{mid}} = 2\ell_+$ ($\eta = 0.25$),
  requires $d/\ell_{\text{mid}} > 2.97$ ($\Omega < 0.051$).
- **Option 2a fails Cassini** ($\ell_{\text{mid}} \to \infty$ at fixed $d, \ell$):
  $$
  \lim_{\ell_{\text{mid}} \to \infty} \omega_{\text{BD}}(d) = 0 \ll 4\times 10^4.
  $$
  A symmetric flat core has a massless Jordan-frame modulus with $\omega_{\text{BD}} = 0$ and light KK
  box modes ($m_{\text{KK}} \sim \pi/d$). Passing Eöt-Wash ($\lambda < 44\,\mu\text{m}$) forces an
  independent stabilizer of mass $m_d > 4.5\,\text{meV}$ and $d < 138\,\mu\text{m}$, killing any
  light/rolling separation modulus.

### 2c. LLR $\dot G / G$ bound (Kill 2) on Option 2b
$$
\frac{\dot G}{G} = -\frac{d\ln M_{Pl}^2}{dt} = -\frac{3\eta\,\Omega^3}{1 - \eta\,\Omega^3}\frac{\dot d}{\ell_{\text{mid}}}.
$$
At Cassini saturation ($\eta\Omega^3 = 3.33\times 10^{-5}$), the LLR limit
$|\dot G/G| < 7.1\times 10^{-14}\,\text{yr}^{-1}$ allows $|\dot d/\ell_{\text{mid}}| < 7.1\times 10^{-10}\,\text{yr}^{-1} \approx 10.3\,H_0$.
**Kill 2 passed.**

---

## 3. Honest catches before D3

1. **TK1 passes only on Option 2b (asymmetric warped core).** The clean symmetric two-wall picture (2a) fails Cassini unless $d$ is frozen by a heavy stabilizer.
2. **Warped IR returns.** Passing Cassini on Option 2b forces $\Omega = e^{-d/\ell_{\text{mid}}} \lesssim 0.05$, bringing back v2's warped mirror-sector mass suppression (`v2/04_impact.md` §3).
3. **Parameter price.** Option 2b costs at least **+2** over v2's base: wall width $w$ and warp ratio $\ell_{\text{mid}}/\ell_+$ (plus $\ell_-/\ell_+$ unless set equal), on top of a 3-vacuum tuning in $U(W)$.
4. **Static vs. dynamical gap.** The static solution uses a tuned 3-vacuum potential. The actual collision (D3, Takamizu–Maeda 1+1D PDE evolution) uses colliding walls that are *not* static — that calculation is the next step if you want to test whether the collision fixes $T_2/T_1$ or $(\epsilon, f)$ (TK2–TK3).
