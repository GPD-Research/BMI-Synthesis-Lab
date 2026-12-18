# v2 status — after milestone 7: budget FROZEN at 9

**Decision 2026-09-21.** The parameter budget is frozen at 9 (`ledger.md`). No tenth number,
no new derivation milestone, until one of the two registered predictions is tested: P1 (a
fifth force of strength $\alpha_Y \approx 120$ at range below $13\,\mu$m; strength corrected 2026-11-11) or P2 (thawing dark
energy, $w_a = -1.5(1+w_0)$, $w>-1$) against the DESI DR2 chains. The branch is suspended, not
closed: a confirmation moves the balance to $-8$ and re-opens derivation; a kill goes to
`RETRACTED.md`.

**Freeze lifted for one provisional tenth (2026-11-11, `ledger.md`).** Candidate: inter-brane
energy exchange. Admitted only if it fixes or predicts at least one of the nine; paused (kept, not
assumed, used by nothing) if it fits but connects to none; dead only by a failed kill test. The
budget stays 9 until it is admitted. *Computed 2026-11-11 (`07_exchange.md`): dead by data* — the
circle locks any DM-mass drift to $\mu$ and $\alpha$, capping the exchange at $\lvert\Delta w\rvert < 10^{-8}$.
The freeze is back at 9.

**Thick-brane fork registered 2026-11-23 (`10_thick_brane.md`), not taken.** A saved leap: branes as
walls of a canonical bulk scalar, so the collision can be computed. Forced already: $\Sigma_1$ can be
smooth (the RS tuning moves into the wall potential) but the negative-tension $\Sigma_2$ cannot, so either
$\Sigma_2$ stays thin or the geometry becomes two positive-tension walls. Price at least +1 (the wall
width); computed only if the provisional-tenth slot is reopened for it. P1 is unchanged.

**P2 tested 2026-11-11 (`06_predictions.md` §4c): killed.** Against the DESI DR2 chains the thawing
curve is outside the 95% region for every $c$, for BAO + CMB alone and with each SNe sample (kill
criterion 2; ΛCDM fails it as badly). Recorded as `RETRACTED.md` N4. Confirmed by direct fit without the CPL
projection (§4d: BAO + CMB best thawing $c = 0$, $\Delta\chi^2 = 8.35$ from CPL). Criterion 3 ($>5\sigma$ phantom
crossing) is not established. **Dark-energy branch closed (2026-11-11):** the menu switch
to (a)/(b) is declined (both canonical, `01_action.md` criterion 2). v2 makes no dark-energy
prediction; $c$ is a bounded parameter ($c \lesssim 0.5$, best fit 0). P1 is the only registered prediction left.

One page. What is fixed, what is derived, what is still open, what could kill it next.
Details and derivations live in the numbered files; this only points.

## 1. The Lagrangian (fixed, `01_action.md` §2)

$$
S = \int d^6X \sqrt{-G}\left[\tfrac{M_6^4}{2} R_6 - \Lambda_6 - \tfrac12 (\partial\Phi)^2 - V(\Phi)\right]
+ \sum_{i=1,2} \int_{\Sigma_i} d^5\xi \sqrt{-\gamma_i}\left[-\sigma_i + \mathcal L_{\text{matter},i}\right]
+ M_6^4 \sum_i \int_{\Sigma_i} K_i,
\qquad
V(\Phi) = V_0\, e^{-c\,\Phi/M_6^2}.
$$

Matter on $\Sigma_1$ = Standard Model, on $\Sigma_2$ = mirror Standard Model **[choice]**. No free
functions. Nothing in milestone 3 changed this action; milestone 3 changed the *solution* of it
(background metric, §3 below). A "revised Lagrangian" is therefore not needed — what is still
missing is its *effective 4D form* (§4).

## 2. Parameter budget (9, frozen; `ledger.md`)

$M_5,\ \ell,\ \phi_0,\ \sigma_2,\ V_0,\ c,\ T_2/T_1,\ \delta_1,\ \delta_z$. Balance $0 - 9 = -9$: no
un-fitted number has been confirmed yet (two are registered, §6b). The dark-radiation constant $\mathcal C$ is collision data
bounded below by the $\Sigma_2$ energy (milestone 5c), not a parameter; $\phi_0$ is fixed by
the collision data $(\epsilon, f)$ (`04c_approach.md`), with `r_b` of milestone 5 as its
moduli-approximation shadow;
$T_2/T_1$ is not derivable from the action (its $\mathbb Z_2$-symmetric null value 1 is
excluded) and stays a parameter, bounded $< 0.45$.

## 3. Derived so far (`02_effective_4d.md`)

| item | status |
|---|---|
| background metric $ds^2 = e^{-2y/\ell}(\eta_{\mu\nu}dx^\mu dx^\nu + dz^2) + dy^2$, $\ell^{-2} = -\Lambda_6/10M_6^4$ | verified symbolically (`tests/check_background.py`) |
| brane tensions $\sigma_1 = 4M_6^4/\ell = -\sigma_2$ (one-sided; corrected 2026-11-21 from the two-sided $8M_6^4/\ell$, `02_effective_4d.md` §1) | verified |
| $M_{Pl}^2(\phi) = \tfrac13 M_5^3 \ell\,(1 - e^{-3\phi/\ell})$ | verified |
| $\dot G/G \approx -(3\dot\phi/\ell)\,e^{-3\phi/\ell}$ | derived; $\lesssim 3\times10^{-16}\,\mathrm{yr}^{-1}$ once the DM-mass drift bound is imposed — **kill criterion 2 passed**. *2026-11-11: that bound was mirror-DM and is void (`03` §3.1a); LLR still passes, now saturable* |
| brane field equation $G_{\mu\nu} = 8\pi G_N T_{\mu\nu} + (8\pi G_N/\sigma_1)\hat\pi_{\mu\nu} - E_{\mu\nu} + \Theta_{\mu\nu}$ | derived; $D=6$ coefficients of $\hat\pi$ and $G_5$ computed 2026-11-21 (`tests/check_brane_eq.py`); $\sigma_1^{(5)} = 12M_{Pl}^2/\ell^2$ |
| GR + ΛCDM recovered for $\dot\phi \to 0$, low energy | yes — **kill criterion 1 passed** |
| Brans–Dicke $\omega = \tfrac43(e^{3\phi/\ell}-1)$; Cassini: $\phi_0/\ell \gtrsim 3.4$, $\Omega_0 \lesssim 0.032$ | derived in 6D (`03_background.md` §1, `tests/check_radion.py`) |
| radion $K(\phi) = 12M_{Pl}^2\Omega^3/\ell^2$, canonical $\chi \propto \Omega^{3/2}$, $\epsilon_\chi = 2/3\Omega^3$ | derived: the radion never slow-rolls |
| bulk scalar: no static profile; rolling zero mode is canonical quintessence $V_* e^{-c\Phi_4/M_{Pl}}$ with slope exactly $c$ | derived (`03_background.md` §2) |
| thawing $w(z)$ family in $c$; $w>-1$, $w_a<0$; $w_a \approx -1.5(1+w_0)$ | computed (`tests/background_frw.py`) |

Two errors in `01_action.md` were found and corrected in place (unwarped circle was not a
vacuum solution; $M_{Pl}$ exponent was the 5D one). Both are recorded in `02_effective_4d.md` §0.

## 4. The effective 4D Lagrangian (now closed, `03_background.md`)

$$
S_{\text{eff}} = \int d^4x\sqrt{-g}\left[\tfrac{M_{Pl}^2(\phi)}{2}R - \tfrac{K(\phi)}{2}(\partial\phi)^2 - \delta\sigma_2^{(5)}\Omega^4
 - \tfrac12(\partial\Phi_4)^2 - V_* e^{-c\Phi_4/M_{Pl}}\right] + S_{SM}[g] + S_{\text{mirror}}[\Omega^2 g]
$$

with $M_{Pl}^2(\phi) = \tfrac13 M_5^3\ell(1-\Omega^3)$, $K = 12M_{Pl}^2\Omega^3/\ell^2$,
$V_* = \pi\ell_z\ell V_0/5$, $\Omega = e^{-\phi/\ell}$. Two scalars, not one: the radion $\phi$
(merger) and the bulk scalar $\Phi_4$ (dark energy). Outside it: $E_{\mu\nu} = \mathcal C/a^4$
with $\mathcal C$ collision data — at least the emission fixed point $\rho_E/\rho_{\text{rad}} \approx 5\times10^{-3}$
(`04_impact.md` §4) and at least the $\Sigma_2$ energy, $\epsilon \ge f$ (`04c_approach.md` §3) —
and the order-$\ell^2 R^2$ corrections.

**Background result.** The CMB bound on mirror-DM mass drift forces the radion's energy
fraction today to $f_{\text{rad}} < 5\times10^{-6}$: the merger is a spectator, dark energy is
the bulk scalar alone, and "dark energy = inter-brane potential" (v1 Ch 7.4) is dead
(`03_background.md` §4).

## 5. Forced consequence found (the first real kill risk)

$\Sigma_2$ sits at the IR end of the warp, so every mirror-sector mass is
$\Omega\, m$ with $\Omega = e^{-\phi/\ell} \lesssim 0.032$:

- mirror proton $\lesssim 30$ MeV, mirror electron $\lesssim 16$ keV;
- $\Omega_{DM}/\Omega_b = 5.3$ then requires $n_2/n_1 \gtrsim 165$ — the impact must
  deposit far more baryon number on $\Sigma_2$ than on $\Sigma_1$;
- DM masses drift with $\phi(t)$; CMB requires $|\Delta\phi| \lesssim 0.03\,\ell$ since
  recombination, i.e. the merger is essentially stalled over the last 13.8 Gyr —
  milestone 4 shows the action *can* satisfy this (radion spectator, §4) but it does not
  *predict* it: $|\delta\sigma_2|$ small enough is a condition on parameter #4.

This is not generic mirror-matter phenomenology; it is what BMI + Fork 1 forces. **Milestone 5
result: it fails.** With $T_2/T_1 < 0.45$ (CMB $N_{\text{eff}}$; the warped mirror $e^\pm$ stay
relativistic through BBN) and separate entropy histories,
$\Omega_{DM}/\Omega_b \approx 0.10\,\Omega_0\,\eta_2/\eta_1$, so the observed 5.3 needs a
mirror baryon asymmetry $\eta_2/\eta_1 \gtrsim 1600$ that nothing in the action produces
(`04_impact.md` §3). The mirror SM is not the dark matter. The pre-registered fallback
(higher-dimensional $\Sigma_2$) does not fix it — the missing factor is $\Omega_0$ in the
mass, not the equation of state. Exits with their prices are tabulated in `04_impact.md` §3;
the two honest ones are (c) a collision-driven asymmetry (a mechanism the action lacks;
proposed milestone 5b) or (e) BMI is silent on dark matter. **Decision pending.**

**Milestone 5b (initial-condition scan, `04b_initial_conditions.md`).** The action is
$\mathbb Z_2$-symmetric at the impact, so the two manifolds' pre-collision content passes through
as initial data (`r_b`, `f_2`, `\eta_1`, `\eta_2` or `P_relic`); those were scanned and scored
against Cassini, BBN/CMB $N_{\text{eff}}$ and $\Omega_{DM}/\Omega_b$. The action's null
configuration is dead. Viable families: (i) mirror SM pre-loaded with
$\eta_2 \approx (2\text{–}20)\times10^3\,\eta_1$ and $< 4\%$ of the impact energy — the
"pre-loaded manifold" picture, viable but tuned to a thin band and delivering dissipative 30 MeV
mirror-atom DM (milestone 6 risk); (ii) a cold non-thermal relic on $\Sigma_2$ — viable, generic;
(iii) no mirror DM (empty $\Sigma_2$ or RS2 overshoot) — viable, silent. Every mirror-DM survivor
costs one number the action does not produce (+1 parameter if taken). None adopted.

## 5c. The impact (`04_impact.md`)

| quantity | result |
|---|---|
| $\mathcal C$ | **re-opened (milestone 5c), collision data**: bounded below by $f$ ($\epsilon \ge f$, `04c_approach.md` §3), so $\Delta N_{\text{eff}}$ from $\rho_E$ is at least the mirror sector's; above by $N_{\text{eff}}$. The emission fixed point $\rho_E/\rho_{\text{rad}} \to \alpha/4 \approx 5\times10^{-3}$ (Langlois–Sorbo–Rodríguez-Martínez; $\propto (T_{RH}/T_t)^2$ below $T_t \approx 6$ TeV, $\ell = 10\,\mu$m) is only a floor; the earlier "$\Delta N_{\text{eff}} \lesssim 0.03$" assumed emission alone |
| $\phi_0$ | $\Omega_0 = [1 - \tfrac{3}{2\sqrt2}\mathrm{asinh}\sqrt{r_b}]^{2/3}$; Cassini needs $r_b$ within 1.5% of the overshoot value $r_c = 1.186$ (coincidence problem); overshoot $\Rightarrow$ RS2, no mirror sector, also allowed by data |
| $T_2/T_1$ | not derivable ($\mathbb Z_2$-symmetric collision); null $x=1$ gives $\Delta N_{\text{eff}} \approx 6$, excluded; $x < 0.45$; possible floor $x \gtrsim 0.1$–0.26 from graviton transfer to $\Sigma_2$ [verify] |
| $n_2/n_1$ | needs $\eta_2/\eta_1 \gtrsim 1600$: mirror-DM branch closed |
| sign $\delta\sigma_2$ | not fixed ($\lvert V_{\text{rad}}\rvert \lesssim 10^{-36}$ of the impact energy); if attractive at its bound, earliest second impact $\gtrsim 200$ Gyr |
| $(n_s, r)$ | not produced: bulk scalar gives $r = 8c^2 \ge 0.28$; radion is not ekpyrotic; $n_s$, `A_s` stay borrowed |

## 5d. The approach to $\Omega = 1$ without the moduli approximation (`04c_approach.md`)

| result | status |
|---|---|
| bulk between the branes is static Schwarzschild–AdS (Birkhoff); each brane's motion fixed by its own content; no independent radion | derived |
| $\Omega_\infty^3 = (\epsilon - f)/(1+\epsilon)$, $f$ = $\Sigma_2$/$\Sigma_1$ radiation, $\epsilon$ = dark radiation/$\Sigma_1$ radiation, both at coincidence | derived, checked to 5% (`tests/approach.py`) |
| `r_b` does not exist as a datum: the three of 5b collapse to two | derived |
| $\epsilon \ge f$ or $\Sigma_2$ has no trajectory: dark radiation $\ge$ mirror energy, $N_{\text{eff}}$ budget doubled; $\mathcal C$ re-opened as collision data | derived |
| Cassini: $\epsilon - f \lesssim 3\times10^{-5}$ — the 1.5% coincidence becomes 0.1–0.3% of $f$; generic collision gives no $\Sigma_2$ or $\Omega_0 \sim 0.1$–1 | derived; "no mirror DM" is now the generic family |
| $\rho \gtrsim \sigma_1$ at coincidence: branes cross, Fork 1 lost; scope is $h \lesssim 1$ | numerical |
| **circle radius $\ell_z$ is an unstabilized modulus** coupled to $\alpha$; the fixed circle of `01_action.md` is not a solution; stabilizer fork owed (≥ +1) | gap; kill risk |
| pre-action layer (independent universes, arrows of time, crystallization) recorded in `00_axiom.md` as hypothesis; unified-sector fork pre-registered in `ledger.md` | not derived, not used |

## 5e. The circle (`04d_circle.md`)

| result | status |
|---|---|
| SM Casimir energy on the wrapped brane is repulsive (62 more fermionic than bosonic degrees of freedom); the action's own terms give a minimum at $\ell_z^{-1} \approx 7$ meV that tracks dark energy — dead | derived (O(1) coefficient [verify]) |
| stabilizer taken: Casimir + negative detuning $\delta_1$ of $\sigma_1$ (**parameter #8**); flux and Goldberger–Wise not taken (more content, same physics) | derived |
| $m_\chi = 10^{-2}\,\mathrm{eV}\,(\ell_z^{-1}/10\,\mathrm{TeV})^2$; Eöt-Wash and $\lvert\delta_1\rvert < \sigma_1$ give $5.4 < \ell_z^{-1}/\mathrm{TeV} < 39\,(10\,\mu\mathrm m/\ell)^{1/2}$ (upper edge corrected 2026-11-21 from a fixed 29) | derived; upper edge depends on $\ell$ (#2) |
| **P1, pre-registered**: Yukawa force from the modulus; 5d's "gravitational strength, 2–66 μm, composition-dependent" is superseded by milestone 7's computed $\alpha_Y \approx 120$, $\lambda < 13\,\mu$m with a short end $1.6\,\mu\mathrm m\,(\ell/10\,\mu\mathrm m)$, composition-independent (§6b) | falsifiable; open |
| $\alpha$ does not drift (minimum independent of $\phi$, $\Phi$): clock/quasar bounds passed | derived |
| moduli problem: overclosure unless $T_R < T_o$; the oscillating circle is a fourth DM family, BMI-specific | derived; adopted in milestone 6 |

## 6b. Predictions (`06_predictions.md`)

| result | status |
|---|---|
| canonical circle modulus $\chi = \sqrt{3/2}\,M_{Pl}\ln\ell_z$ from the 5D Einstein–Hilbert term; 5d/6 numbers carry an implicit $\sqrt{2/3}$ in $m_\chi$ | derived |
| $d\ln m_N/d\ln\ell_z \approx -9.3$, dominated by QCD running ($1/g_s^2 \propto \ell_z$, through the $t,b,c$ thresholds to $\Lambda_3$, two loops); $\alpha_Y = 2\beta^2 \approx 1.15\times10^2$, composition-independent to $10^{-3}$ | derived; corrected 2026-11-11 from $2.6\times10^2$ (`06` §2a: $b_0 = 7$ had been used down to $\Lambda_{QCD}$); matching scale [verify] |
| **P1 computed**: a segment in the $(\alpha,\lambda)$ plane — $\alpha_Y = 120$–140 (spread 110–155), $1.6\,(\ell/10\,\mu\mathrm m) < \lambda/\mu\mathrm m < 13$ ($13 < \ell_z^{-1}/\mathrm{TeV} < 39\,(10\,\mu\mathrm m/\ell)^{1/2}$; short end corrected 2026-11-21); Eöt-Wash 2020 removed $\lambda > 13\,\mu$m; current limits $1$–$3\times10^3\times$ above the segment | open; a detection on/off the segment confirms/kills; a null result at short range only bounds $\ell$ until $\ell$ is bounded below |
| **P2 registered**: $w_a = -1.5(1+w_0)$, $w > -1$; DESI DR2 proxy: $\Delta\chi^2 = 6.5$–12.7 (ΛCDM 9–20) | superseded by the chain test |
| **P2 vs DESI DR2 chains** (`06` §4c): outside the 95% region for every $c$ — $98.1\%$ (Pantheon+), $>99.8\%$ (Union3, DESY5, no SNe); ΛCDM as far or farther | **killed** (criterion 2); `RETRACTED.md` N4 |
| Cassini–$N_{\text{eff}}$ leaks ($\epsilon + f$ only observable); $\dot G/G$–$w$ different fields; GW/EM distance ratio $1 \pm 10^{-5}$; low-$\ell$ axis not computable without a primordial spectrum | not predictions |
| balance $0 - 9$ unchanged | branch-closure decision owed |

## 6. The dark sector (`05_dark_sector.md`)

| result | status |
|---|---|
| thermal misalignment gives all or nothing: $T_R > T_o \approx 2.7$ TeV overcloses; $T_R < T_o$ excites nothing (adiabatic). The 5d "$T_R$ tuned to 0.4%" is retracted | derived |
| $T_R < T_o$ ⇔ $h < 0.07$ at the impact; $T_o < T_t$, so the standard FRW background holds from reheating | derived |
| mechanism: the impact leaves the circle offset by $\delta_z$ (**parameter #9**); $\Omega_\chi \propto \delta_z^2 (T_o/T_R)^3$; $\delta_z \approx 3\times10^{-6}(T_R/T_o)^{3/2}$; 10% in $\delta_z$ → 3% in $\Omega_{DM}$ | derived; fitted |
| structure: Jeans length $4\times10^{-6}$ pc — CDM everywhere; Bullet/halos/dwarfs pass trivially | derived |
| isocurvature: $\delta_z$ uniform to $5\times10^{-6}$ (Planck $\beta_{\text{iso}}$); same homogeneity debt as the missing inflation | derived |
| signatures: $\alpha$, $G$ oscillate at 2.5 THz, amplitude $10^{-31}$; no direct/indirect detection; the only handle is P1 | derived |
| K1–K4 pre-registered: P1 emptied; $T_R >$ few TeV; any DM self-interaction/particle detection; $\beta_{\text{iso}}$ detection | — |

## 5b. Field content from geometry (`02b_localization.md`)

Forced by the AdS$_6$ background plus the SM's own consistency: gravity/radion/scalars on
$\Sigma_1$; $z \in S^1/\mathbb Z_2$ (chirality); SM gauge fields and charged fermions on
$\Sigma_1$ (a bulk gauge field would charge the mirror sector); only gauge singlets may be
bulk fields; $z$-excitations are heavy and ours, $y$-excitations are light by $\Omega$ and
theirs. **Not forced:** the bulk mass $c$ of a bulk fermion — one dial per species, not
admitted; the only clean option is a universal $c$ (would be parameter #8).

## 6. Kill criteria (`01_action.md` §5)

| # | criterion | status |
|---|---|---|
| 1 | GR + ΛCDM in frozen limit | **passed** (milestone 3) |
| 2 | $\dot G/G$ vs LLR | **passed** (milestone 4): $\lesssim 3\times10^{-16}\,\mathrm{yr}^{-1}$ |
| 3 | $w(z)$ vs DESI | **fired as `01_action.md` §6.2** (2026-11-11, `06_predictions.md` §4c): against the DESI DR2 chains the thawing curve (P2) is outside the 95% region for every $c$, with and without SNe; exponential $V(\Phi)$ dead. Phantom crossing ($>5\sigma$, §6.3) not established |
| 4 | $\Delta N_{\text{eff}}$, $T_2/T_1$ vs BBN/Planck | **fired** (milestone 5): not because the impact gives $T_2/T_1 > 0.5$ (it gives no number) but because no $T_2/T_1 < 0.45$ yields $\Omega_{DM}/\Omega_b = 5.3$ with $\eta_2 = \eta_1$; mirror SM as DM dead |
| 5 | $r > 0.01$ kills the collision origin | **re-labelled** (milestone 5): the action produces no primordial spectrum, so it neither predicts nor is killed by $r$ |
| 6 | $\Omega_{DM}/\Omega_b$, $\sigma/m$ | milestone 6 — only if an exit from §5 is chosen |

## 7. Generic vs BMI-specific (honest split)

Everything in §3 is standard two-brane Randall–Sundrum physics in one more dimension plus
standard exponential quintessence; it earns BMI nothing except consistency. BMI-specific
content so far: the slope of dark energy is the bulk-potential parameter $c$ with no geometric
factor; the radion bound comes from *DM mass drift*; the warped mirror thresholds and the
$\Omega_0$ factor that kill mirror DM; the finite radion range and the overshoot/RS2
alternative. Not yet computed: the low-$\ell$ CMB axis; the matching through the collision.

## 8. Repo state

- PR #1 (freeze v1, retractions, ledger CI) → PR #2 (action) → PR #3 (effective theory) → PR #4 (localization) → PR #5 (background, merged) → PR #6 (impact) → PR #7 (scan) → PR #8 (approach) → PR #9 (circle) → PR #10 (dark sector).
- CI: `tests/check_ledger.py` (undeclared symbols fail the build), `tests/check_background.py` (sympy, background identities), `tests/check_zero_modes.py` (zero-mode profiles per spin), `tests/check_radion.py` (moduli action, quintessence slope), `tests/background_frw.py` (FRW numbers), `tests/impact.py` (freeze-out, $N_{\text{eff}}$, $\mathcal C$, turnaround, inflation numbers).
- `tests/scan_initial_conditions.py`: post-impact initial-data scan and viability map.
- `tests/approach.py`: exact two-brane trajectories in Schwarzschild–AdS, closed-form $\Omega_\infty$, Cassini window in $\epsilon$.
- `tests/circle.py`: Casimir sign, option-0 exclusion, option-A window, modulus mass, moduli abundance, P1 range.
- `tests/dark_sector.py`: thermal-shift overclosure, $T_R < T_o$, $\delta_z(T_R)$, $h$ bound, Jeans length, isocurvature, oscillation signatures.
- `tests/predictions.py`: canonical $\chi$, $\alpha_Y(\ell_z)$, $(\alpha_Y,\lambda)$ segment vs inverse-square-law limits; thawing $(w_0,w_a)(c)$ vs DESI DR2 proxy.
- `tests/p2_chains.py` (+ `tests/data/desi_dr2_w0wa.npz`): thawing curve vs the DESI DR2 $(w_0,w_a)$ chains.
- PR #11 (predictions) merged; PR #12 records the freeze.
- Milestone 7 done; balance −9; **budget frozen at 9**. Next action is a test, not a derivation: P1 (ISL at $3$–$13\,\mu$m) or P2 (DESI DR2 chains).
- P2 tested against the DR2 chains (2026-11-11): killed, `RETRACTED.md` N4. P1 open.

## 9. Refocus todo (2026-11-17; closed in `08_sec9_refocus.md`)

One observable that bears on both the dark sector and the Hubble tension. All of these test
or sharpen the existing 9; none adds a parameter (freeze rules apply).

- [x] **$\Delta N_{\text{eff}}$ as a number (`08_sec9_refocus.md` §1).** Along Cassini ($\epsilon \approx f$),
  $\Delta N_{\text{eff}} \approx 10.26\,f$ (tightening $x = T_2/T_1 < 0.413$ for full SM, $< 0.424$ across cooler collisions); LSR emission is
  $\le 0.0192$ ($0.0136$ at the fixed point; below CMB-S4) and vanishes as $\ell \to 0$. **No non-zero lower bound follows**
  ($0 \le \Delta N_{\text{eff}} < 0.30$; remains a bound, not a prediction).
- [x] **Hubble tension (`08_sec9_refocus.md` §2).** **BMI cannot ease the tension** via $\epsilon + f$
  (LSR $\Delta H_0 \le 0.12$ km/s/Mpc; free $\epsilon+f$ is generic
  free-streaming radiation capped by Planck at $\lesssim 1.86$ km/s/Mpc) or the
  radion ($\epsilon_\chi \ge 2.0\times 10^4$, potential fraction $< 1.2\times 10^{-9}$ at $z = 1100$).
- [x] **Dark matter, second handle (`08_sec9_refocus.md` §3).** **No cosmological second handle
  exists** on the frozen 9-parameter ledger ($\Delta N_{\text{eff}}$ and $\beta_{\text{iso}}$ are
  kill bounds K2/K4 with no predicted floor; $\langle\chi^2\rangle$ shift in $\alpha$ is $< 10^{-34}$
  even at BBN; $\tau \sim 8.6\times 10^{39}\,\mathrm{yr}$). **P1 remains the sole positive handle.**
- Dark energy: branch closed (P2 killed, `RETRACTED.md` N4); re-opens only under the freeze rules.
