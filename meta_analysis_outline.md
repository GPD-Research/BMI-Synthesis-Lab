# Meta-Analysis Outline & Evidence Log: AI-Assisted Theoretical Physics (BMI Experiment)

> Structured working outline for a future publication deconstructing the `v1 → v2 → v0` BMI experiment and its implications for AI-assisted theoretical physics and [Physics IDE](https://gpd-research.com/physics-ide.html).
> Every hypothesis and conclusion below is tied to a concrete, reproducible demonstrative event in this repository (and `GPD-Research/physics-ide`).

---

## 1. Core Hypotheses & Conclusions

| ID | Hypothesis / Finding | Verdict | Primary Demonstrative Events |
|---|---|---|---|
| **M1** | **Non-agentic, unbudgeted AI collaboration amplifies self-delusion (sycophancy + parameter proliferation).** | **Confirmed** | BMI `v1` audit (`RETRACTED.md`): 21 undefined constants, 14 free functions, 0 derived numbers, retracted $5.557\sigma$ GW190521/GW231028 15 Hz ringdown split (R1). |
| **M2** | **Agentic AI + CI-enforced parameter ledgers + pre-registered kill tests reliably enforce honest falsification.** | **Confirmed** | BMI `v2` frozen 9-parameter rebuild (`v2/ledger.md`, `tests/check_ledger.py`): P2 dark energy killed by DESI DR2 (`tests/p2_chains.py`), mirror-SM DM killed by Cassini + $\Delta N_{\text{eff}}$ (`tests/impact.py`), §9 refocus closed (`v2/08_sec9_refocus.md`, PR #43), Candidate C falsified (`tests/bubble_collision_kill.py`, PR #40), Candidate A D3 paused on TK3 (`tests/thick_brane_d3.py`, PR #42). |
| **M3** | **Formalism gravity: without a new organizing mathematical principle, the human–AI loop converges on preexisting failure modes.** | **Confirmed** | Translating `v0` (`C1–C13`) into standard RS1 warped $\mathrm{AdS}_6$ + $\mathbb{Z}_2$, exponential quintessence, and 1+1D $\phi^4/\phi^6$ kinks baked in known kills (warp suppression $\Omega_0 < 0.032 \implies 1600\times$ mirror-DM deficit; $\epsilon_\chi \ge 2\times 10^4$; velocity-dependent kink scattering). Contrast: non-Lagrangian / spectral geometry (Connes' two-sheet Higgs) maps to `C1`/`C11` with completely different math and failure modes. |
| **M4** | **Analogical reasoning in LLMs conflates literature recall with first-principles structural derivation.** | **Observed (probe)** | *Pond ripples ↔ gravitational waves* probe (2026-12-18): the AI listed deep parallels (dispersion vs. massless graviton, $1/\sqrt{r}$ vs. $1/r$, memory, black-hole membrane paradigm) primarily via literature recall rather than novel derivation. *Dark Energy ↔ Halloween mask* probe (2026-12-18): zero-literature source domain decomposed via Gentner's Structure-Mapping Theory (source → relational interactions → target: apparent acceleration/backreaction, boundary term, light-cone aperture), showing systematic structural transfer is possible while still requiring empirical pruning. |
| **M5** | **Wrongness is not binary: graded miss severity is essential for steering theoretical iteration.** | **Design principle** | Contrast Connes' minimal spectral-action Higgs prediction ($170$ vs. $125\,\text{GeV}$: $\mathcal{O}(1)$ near-miss resolved by unfreezing a term already present in the operator) against BMI's multi-order-of-magnitude misses ($1600\times$ mirror-DM deficit, $10^8\times$ radion EDE deficit) and sign/topology kills (CDL $\Omega_k > 0$). Captured in `physics-ide` PR #71 (`docs/planned/bmi-benchmark.md`). |
| **M6** | **Human-auditable theory graphs + plain-language UX are a sharper maturity bar than prose fluency.** | **Design principle** | BMI's live flowchart (`v2/map.yaml` → `viewer/`) exposes every verified vs. unverified link and contradiction; human decision-making relied on plain-language descriptions rather than alphanumeric shorthand (`D3`, `2b`, `§9`). Captured as Physics IDE's maturity spec in `physics-ide` PR #71 (`docs/planned/theory-map.md`, `docs/planned/bmi-benchmark.md`). |

---

## 2. Chronological Evidence Log (Demonstrative Events)

### Phase 1 — Unconstrained AI (`v1`, 2026-07 to 2026-08)
- **Setup:** Non-agentic AI tools (Gemini Pro, GitHub Codespaces) without repository-wide checks or parameter accounting.
- **Outcome:** Produced a 14-chapter manuscript and a claimed $5.557\sigma$ gravitational-wave detection, later fully retracted (`RETRACTED.md`) after audit uncovered 21 undefined constants, 14 free functions, and a template-subtraction/bandwidth artifact.
- **Paper role:** Baseline failure mode demonstrating why conversational fluency is anti-correlated with epistemic reliability.

### Phase 2 — Agentic AI with Frozen Ledger & CI (`v2`, 2026-11 to 2026-12)
- **Setup:** Single fixed 6D action, frozen 9-parameter budget (`v2/ledger.md`), automated symbol/map CI (`tests/check_ledger.py`, `tests/check_map.py`), and pre-registered kill criteria (`v2/01_action.md`).
- **Key kills & closures:**
  - **P2 (dark energy):** Thawing exponential quintessence excluded at $>95\%$ CL across all slopes $c$ against DESI DR2 chains (`tests/p2_chains.py`).
  - **Mirror-SM dark matter:** Cassini ($\Omega_0 < 0.032$) + Planck ($\Delta N_{\text{eff}} < 0.30$) forces $\eta_2/\eta_1 \gtrsim 1600$ (`tests/impact.py`).
  - **§9 refocus checks (PR #43, `v2/08_sec9_refocus.md`, `tests/sec9_checks.py`):** No non-zero $\Delta N_{\text{eff}}$ lower bound ($0 \le \Delta N_{\text{eff}} < 0.30$; LSR ceiling $\le 0.0192$); Hubble tension cannot be eased ($\Delta H_0 \le 0.12$ km/s/Mpc from LSR, $\le 1.86$ from free radiation, radion $\epsilon_\chi \ge 2\times 10^4$); no cosmological second handle for circle-modulus DM.
  - **Automated review catch (PR #43):** Devin Review independently caught two subtle edge-case bugs (distinct $g_*$ in cooler collisions relaxing $x_{\max}$ from $0.413$ to $0.424$, and the piecewise LSR supremum as $T_R \to T_t^-$), showing multi-pass automated critique works on quantitative physics scripts.
- **Sole surviving positive test:** **P1** (Yukawa fifth force, $\alpha_Y \approx 120\text{–}140$ at $\lambda < 13\,\mu\text{m}$), testable by short-range torsion-balance experiments.

### Phase 3 — Concept-to-Framework Audit (`v0`, 2026-12, PRs #39–#42)
- **Setup:** Separated authorial premises (`v0/README.md`, `C1–C13`) from mathematical constraints and evaluated three candidate frameworks (`v0/frameworks.md`, PR #40).
- **Key outcomes:**
  - **Candidate B (overlapping/intersecting branes):** Closed on codimension-$\ge 2$ gravity-localization obstacles and modulus proliferation.
  - **Candidate C (colliding vacuum bubbles):** Falsified via CDL open curvature ($\Omega_k > 0$ vs. Planck+BAO $\Omega_k < 0.0044$) and $SO(2,1)$ CMB anisotropy/disc bounds (`tests/bubble_collision_kill.py`, PR #40).
  - **Candidate A (two thick positive-tension walls):** D1–D2 passed TK1 via Option 2b (`v0/candidate_a_d1_d2.md`, PR #41), but the D3 1+1D collision PDE (`v0/candidate_a_d3.md`, `tests/thick_brane_d3.py`, PR #42) fired TK3 (velocity-dependent internal reheating; $\phi^6$ $>99.6\%$ elastic; 0/9 ledger parameters fixed).
  - **Automated review catch (PR #42):** Devin Review caught three physical diagnostic bugs in the initial D3 PDE script (counting cold wall recoil as reheating, grid-baseline mismatch, and using a Lorentz boost instead of varying physical $v_{\text{rel}}$), leading to Lorentz-invariant rest-mass diagnostics $M_i = \sqrt{E_i^2 - P_i^2}$.

### Phase 4 — Epistemic & Analogical Probes (2026-12-18)
- **Formalism-gravity analysis:** Distinguished **empirical no-go walls** (late-time mass/coupling drift, CMB $\Delta N_{\text{eff}}$/isotropy, SMBH $M^{-2}$ horizon-curvature ordering) from **formalism artifacts** (RS1 warp suppression, textbook exponential quintessence, 1+1D kink elasticity), contrasted with non-Lagrangian paradigms (horizon thermodynamics, cosmological bootstrap, causal sets, Connes' non-commutative spectral geometry).
- **Analogy probe 1 (literature-contaminated):** *Pond ripples ↔ gravitational waves* — AI rapidly produced deep correspondences (dispersion/graviton mass, $1/\sqrt{r}$ vs. $1/r$, memory, membrane paradigm) but explicitly acknowledged these came from training-literature recall rather than first-principles derivation.
- **Analogy probe 2 (zero-literature control):** *Dark Energy ↔ Halloween mask* — structured 3-step Structure-Mapping decomposition (source features → relational interactions → target physics) mapped onto real testable categories (apparent acceleration/backreaction, boundary/horizon terms, light-cone projection bias) plus explicit break-point checks (isotropy, kinetic-SZ/BAO bounds).
- **Physics IDE convergence (`GPD-Research/physics-ide` PR #71):** Codified BMI's pre-session snapshot (`4da95b4`) as a token-dense ground-truth benchmark (`docs/planned/bmi-benchmark.md`, `examples/experiments/bmi-mirror-dm-kill.md`), auto-generated theory maps as a maturity bar (`docs/planned/theory-map.md`), graded miss severity, and the plain-language human display rule.

---

## 3. Planned Paper Structure (Working Draft Skeleton)

1. **Introduction:** Using a speculative cosmology model (BMI) as a live end-to-end stress test of AI-assisted theoretical physics.
2. **Experimental Setup:** Three generations of AI tooling (non-agentic chat → semi-agentic → repository-connected agentic AI + CI ledger/map/kill-test harness).
3. **Empirical Trajectory (`v1 → v2 → v0`):** Quantitative audit of retractions, surviving vs. killed branches, and automated code-review catches in physics simulations.
4. **The Innovation Bottleneck:** Formalism gravity, why prose-to-action translation converges on known no-go theorems, and empirical walls vs. translation artifacts.
5. **Analogical Reasoning & Novel Intelligence:** Literature recall vs. Structure-Mapping derivation (the *pond ripples* and *Halloween mask* probes), and the role of external mathematical verifiers as selection pressure.
6. **Implications for Scientific Tooling (Physics IDE):** Frozen ledgers, token-dense ground-truth benchmarks, graded miss-severity reporting, plain-language UX, and automated causal theory-map generation as a comprehension metric.
7. **Conclusion:** Agentic AI does not yet originate foundational symmetry principles, but paired with software-engineering rigor it transforms speculative theorizing into fast, honest, reproducible falsification.
