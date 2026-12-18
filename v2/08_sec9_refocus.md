# 08 — Refocus checks (§9 of `STATUS.md`): $\Delta N_{\text{eff}}$, Hubble tension, and DM second handle

> Closes the three zero-parameter items in `v2/STATUS.md` §9 on the frozen 9-parameter ledger.
> No parameters are added. Every number below is verified by `tests/sec9_checks.py`.

| item | verdict | status |
|---|---|---|
| **$\Delta N_{\text{eff}}$ as a number** | **No non-zero lower bound follows.** Allowed range is $0 \le \Delta N_{\text{eff}} < 0.30$ (Planck 95% CL); along Cassini ($\epsilon \approx f$) $\Delta N_{\text{eff}} \approx 10.26\,f$, tightening $x = T_2/T_1 < 0.413$ (full SM; $< 0.424$ across cooler collisions). LSR bulk-graviton emission is bounded above by $\Delta N_{\text{eff}} \le 0.0192$ ($0.0136$ at the high-$T_R$ fixed point; still below CMB-S4's $0.03$ target) and vanishes as $\ell \to 0$. | closed (§1) |
| **Hubble tension** | **Cannot ease the tension.** LSR emission shifts $H_0$ by $\le 0.12$ km/s/Mpc; free $(\epsilon, f)$ is generic free-streaming radiation capped by Planck at $\Delta H_0 \lesssim 1.86$ km/s/Mpc (vs $5.6$ needed); the radion cannot act as early dark energy ($\epsilon_\chi \ge 2.0\times 10^4$, potential fraction $< 1.2\times 10^{-9}$ at $z = 1100$). | closed (§2) |
| **Dark matter, second handle** | **No cosmological second handle exists** on the 9-parameter ledger. $\Delta N_{\text{eff}}$ (via $T_R < T_o$) and $\beta_{\text{iso}}$ give upper bounds / kill tests (K2, K4), not predicted signals; mean $\langle\chi^2\rangle$ shift in $\alpha$ is $\sim 10^{-63}$ today ($\sim 10^{-34}$ at BBN); $\tau \sim 8.6\times 10^{39}\,\mathrm{yr}$. **P1 remains the sole positive handle.** | closed (§3) |

---

## 1. $\Delta N_{\text{eff}}$ range from $(\epsilon, f)$

In the exact two-brane Schwarzschild–AdS solution (`04c_approach.md`), the frozen separation satisfies $\Omega_0^3 = (\epsilon - f)/(1 + \epsilon)$ with existence requiring $\epsilon \ge f$ and Cassini ($\Omega_0 < 0.032$) forcing
$$
0 \le \epsilon - f < 3.3\times 10^{-5}\,(1 + \epsilon).
$$

At the CMB, the mirror sector ($f = x^4$ with $x = T_2/T_1$) and the bulk Weyl dark radiation ($\epsilon = \rho_E/\rho_1$) enter with **different** coefficients because mirror species undergo their own $e^\pm$/QCD annihilations (conserving mirror entropy separately), whereas $\rho_E \propto a^{-4}$ is pure conformal radiation diluted by $(g_*(T_0)/g_*(T_R))^{4/3}$:
$$
\Delta N_{\text{eff}}(\mathrm{CMB}) = 7.404\,f + 2.858\,\epsilon \approx 10.262\,f \qquad (g_*(T_R) = 106.75,\ \epsilon \approx f).
$$

Consequences (`tests/sec9_checks.py` §1):

- **Upper bound (Planck $\Delta N_{\text{eff}} < 0.30$, 95% CL):** For full-SM reheating ($g_* = 106.75$ in both sectors, matching `04_impact.md` §2), including the mandatory Weyl partner $\epsilon \ge f$ tightens the mirror-temperature bound from $x < 0.45$ to **$x < 0.413$** ($f < 0.0292$). For cooler collisions ($T_R \in [1\,\mathrm{MeV}, 1\,\mathrm{TeV}]$) where the two sectors start with different relativistic particle counts, $f = (g_*^{(2)}/g_*^{(1)})\,x^4$ and separate entropy dilution shift the upper bound on $x$ across $[0.278, 0.424]$ (relaxing slightly to $x < 0.424$ near $T_R \approx 0.45\,\mathrm{GeV}$, still below $0.45$).
- **CMB-S4 detection band ($\Delta N_{\text{eff}} \gtrsim 0.03$):** Reached only if the collision deposits $f > 0.0029$ ($x > 0.233$).
- **Lower bound (LSR bulk-graviton emission):** With circle-modulus DM (`05_dark_sector.md`) forcing $T_R < T_o \approx 2.44\,\mathrm{TeV}\,(\ell_z^{-1}/10\,\mathrm{TeV})$ (including the canonical $\sqrt{2/3}$ factor in $m_\chi$, `06_predictions.md` §1) and the 5D tension transition $T_t \approx 5.30\,\mathrm{TeV}\,(10\,\mu\mathrm{m}/\ell)^{1/2}$:
  - At $\ell = 10\,\mu\mathrm{m}$ and the P1 long edge $\ell_z^{-1} = 13.2\,\mathrm{TeV}$ ($T_o = 3.22\,\mathrm{TeV}$): $\Delta N_{\text{eff}}^{\mathrm{Weyl}} < 0.0071$.
  - Even at the supremum of the piecewise LSR formula ($T_R \to T_t^-$, $\epsilon_W = \alpha/(2\sqrt{2}) = 6.72\times 10^{-3}$; high-$T_R$ fixed point $\alpha/4 = 4.75\times 10^{-3}$): $\Delta N_{\text{eff}}^{\mathrm{Weyl}}(\mathrm{CMB}) \le 0.0192$ ($0.0136$ at the fixed point), still below CMB-S4's $0.03$ target.
  - Because `06_predictions.md` §4a establishes that v2 has **no lower bound on $\ell$**, $\ell \to 0$ drives $T_t \to \infty$ and $\epsilon_W \propto \ell \to 0$ (e.g. at $\ell = 0.01\,\mu\mathrm{m}$, $\Delta N_{\text{eff}}^{\mathrm{Weyl}} \approx 6.2\times 10^{-5}$).

**Verdict:** No non-zero lower bound follows from the 9-parameter action. The allowed range is $0 \le \Delta N_{\text{eff}} < 0.30$: $\Delta N_{\text{eff}}$ remains a **bound, not a prediction**.

---

## 2. Hubble tension

Raising $H_0$ from $67.4$ to $73.0$ km/s/Mpc ($\Delta H_0 \approx 5.6$ km/s/Mpc) via pre-recombination energy requires either $\Delta N_{\text{eff}} \sim 0.4\text{–}0.8$ or an early dark energy (EDE) fraction $\sim 0.10$ near $z \sim 3000$. Neither mechanism works in v2 (`tests/sec9_checks.py` §2):

1. **LSR dark radiation ($\epsilon_W$):** $\Delta N_{\text{eff}} \le 0.0192$ ($0.0136$ at the fixed point) gives $\Delta H_0 \le 0.12$ km/s/Mpc — more than $45\times$ too small.
2. **Free collision radiation ($\epsilon + f$):** Both $\rho_E$ and mirror $\gamma + \nu$ (after mirror $e^\pm$ annihilation at $T_1 \gtrsim 14\,\mathrm{keV} \gg 0.26\,\mathrm{eV}$) are standard free-streaming relativistic species at recombination. Planck CMB damping-tail + BAO bounds cap them identically to generic $\Delta N_{\text{eff}} < 0.30$, limiting $\Delta H_0 \lesssim 1.86$ km/s/Mpc (at fixed acoustic scale; full damping-tail fits worsen when pushed higher).
3. **Radion ($\phi$) as early dark energy:** Ruled out on three grounds:
   - **No slow-roll (`03_background.md` §1):** $\epsilon_\chi = 2/(3\Omega_0^3) \ge 2.0\times 10^4$ for $\Omega_0 < 0.032$; the radion cannot sit on an EDE plateau.
   - **No independent kinetic mode (`04c_approach.md`):** In the exact Schwarzschild–AdS bulk, the separation freezes monotonically right after the collision; any early kination ($\propto a^{-6}$) decays $30+$ e-folds before recombination.
   - **Negligible potential fraction at recombination:** Even if $V_{\text{rad}} = \delta\sigma_2\,\Omega_0^4$ saturated $100\%$ of today's dark energy (which LLR forbids), its energy fraction at $z = 1100$ would be $< 1.2\times 10^{-9}$, eight orders of magnitude below the $\sim 0.10$ needed for EDE.

**Verdict:** v2 **cannot ease the Hubble tension** via $\epsilon + f$ or the radion.

---

## 3. Circle-modulus dark matter: cosmological second-handle audit

Circle-modulus DM (`05_dark_sector.md`, parameter #9 = $\delta_z$) has laboratory handle **P1** ($\alpha_Y \approx 120\text{–}140$, $\lambda < 13\,\mu\mathrm{m}$). Checking every candidate cosmological second handle (`tests/sec9_checks.py` §3):

- **$\Delta N_{\text{eff}}$ via $T_R < T_o$:** Forces a ceiling on LSR emission ($\Delta N_{\text{eff}} \le 0.0192$), not a positive signal, and is masked by the free parameter $f$. Useful only as kill test K2 if $T_R > T_o$ is established independently.
- **CDM isocurvature ($\beta_{\text{iso}}$):** $\mathcal S = 2\,\delta(\delta_z)/\delta_z$ is capped at $\delta(\delta_z)/\delta_z < 4.55\times 10^{-6}$ by Planck ($\beta_{\text{iso}} < 0.038$) and $< 2.06\times 10^{-6}$ by CMB-S4 ($\beta_{\text{iso}} \sim 0.008$). Because v2 has no primordial perturbation generator (`04_impact.md` §6), it predicts no non-zero floor: $\beta_{\text{iso}}$ is kill test K4, not a positive prediction.
- **Mean $\alpha$ shift from $\langle\chi^2\rangle$:** $\Delta\alpha/\alpha \sim \frac{1}{2}\langle\sigma^2\rangle \approx 2.7\times 10^{-63}$ today and $1.7\times 10^{-34}$ at BBN ($z \sim 4\times 10^9$); completely unobservable (matching the $10^{-31}$ oscillation amplitude at $2.5\,\mathrm{THz}$ of `05_dark_sector.md` §4).
- **Structure & stability:** Jeans length $4\times 10^{-6}\,\mathrm{pc}$ (pure CDM on all observed scales); decay lifetime $\chi \to \gamma\gamma$ at the P1 edge ($m_\chi \approx 0.014\,\mathrm{eV}$) is $\tau \approx 8.6\times 10^{39}\,\mathrm{yr}$.

**Verdict:** **No cosmological second handle exists** on the frozen 9-parameter ledger. **P1** remains the sole positive experimental test of v2.
