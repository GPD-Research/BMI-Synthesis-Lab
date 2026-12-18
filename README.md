# Brane-Manifold Interface (BMI) Theory — Research Repository

<!-- site:start -->
## Why BMI exists

BMI is a byproduct of a broader study: how well AI can help develop theoretical physics. It
remains in use as a stress test, which is one of the few redeeming features of a flawed
cosmological model. Version 1 was developed largely with non-agentic AI (Gemini, and GitHub
Codespaces), tools that lacked comprehensive analysis and a view of the whole project. BMI is
now the test case for [Physics IDE](https://gpd-research.com/physics-ide.html): a measure of how
well the IDE detects flaws and "comprehends" an entire project.

## What BMI is

The Brane-Manifold Interface (BMI) is a braneworld model of cosmology, developed in the open. It
starts from one axiom: two 4-dimensional branes, $\Sigma_1$ (ours) and $\Sigma_2$, sit in a
6-dimensional bulk. They collided at $t = 0$ and are now slowly merging. Matter on the two branes
couples only through bulk gravity and at most one bulk scalar field.

**BMI is not an established theory.** Version 1, the original manuscript, failed. An audit found
21 undefined constants, 14 free functions and no number derived from the theory. Every
quantitative claim has been retracted or suspended, including a 5.557σ gravitational-wave result
([`RETRACTED.md`](RETRACTED.md)). Version 2 rebuilds the theory from the axiom, with one fixed
action and a parameter budget that CI enforces ([`v2/`](v2/README.md)).

## Where v2 stands

- **Built:** milestones 1–7, from the 6D action to its effective 4D theory, the background
  cosmology, the collision, the stabilised extra circle and a dark-matter candidate (the
  oscillating circle). Much of this is standard two-brane Randall–Sundrum physics, and the map
  marks which results are generic.
- **Budget:** 9 parameters, frozen. The balance is 0 − 9 = −9: no number the theory was not fitted
  to has been confirmed yet.
- **Open prediction:** P1, a fifth force of strength $\alpha \approx 120$ at a range below 13 µm (short end set by the warp length, not yet bounded),
  testable in torsion-balance experiments.
- **Dead:** P2, thawing dark energy (killed by DESI DR2, 2026-11-11); dark energy as the inter-brane
  potential; the mirror Standard Model as dark matter. The action does not produce a primordial
  spectrum.
- **Refocus checks closed ([`v2/08_sec9_refocus.md`](v2/08_sec9_refocus.md), 2026-12-17):** no non-zero lower bound on $\Delta N_{\text{eff}}$ ($0 \le \Delta N_{\text{eff}} < 0.30$), BMI cannot ease the Hubble tension via $\epsilon + f$ or the radion, and no cosmological second handle exists for circle-modulus DM. **P1 remains the sole open positive test of v2.**

## Where v0 stands (next-version framework selection)

- **Original concept:** [`v0/README.md`](v0/README.md) records the pre-mathematical premises
  (`C1–C13`, open question `O1`, sketch `S1`, and bump prediction `BP1`) separately from constraints.
- **Framework decision ([`v0/frameworks.md`](v0/frameworks.md), 2026-12-17):**
  - **Candidate A (primary track — paused after D3):** two thick positive-tension walls ([`v2/10_thick_brane.md`](v2/10_thick_brane.md) Option 2). D1–D2 passed TK1 via Option 2b ([`v0/candidate_a_d1_d2.md`](v0/candidate_a_d1_d2.md)), but the D3 1+1D collision PDE fired TK3 (velocity-dependent output, 0 of 9 ledger parameters fixed; [`v0/candidate_a_d3.md`](v0/candidate_a_d3.md)). Fork paused, not admitted.
  - **Candidate B (closed):** overlapping / intersecting branes — closed due to codimension $\ge 2$ gravity-localization obstacles and modulus proliferation.
  - **Candidate C (falsified):** colliding vacuum bubbles — eliminated by Coleman–De Luccia open curvature ($\Omega_k > 0$, contradicting C8; Planck 2018 + BAO $\Omega_k < 0.0044$), $SO(2,1)$ CMB anisotropy/disc bounds (WMAP/Planck $|\Delta\Phi| < 6.6\times 10^{-4}$, quadrupole $\sim 5.3\times 10^{-6}$), and thin-wall kinematics (`tests/bubble_collision_kill.py`).

The [theory map](https://gpd-research.com/BMI-Synthesis-Lab/viewer/) draws v2 and the audited v1 as
flowcharts. It is read-only and is rebuilt from the repository on every change. Each box links to
its file and check, each causal link is marked ✓ (verified) or ? (not yet worked out), and v1's
critical failures are highlighted. Details: [`v2/STATUS.md`](v2/STATUS.md),
[`v2/ledger.md`](v2/ledger.md).
## Meta-Analysis: AI as a collaborative tool

BMI has been developed with three generations of AI tools:

- **Gemini Pro** was the first collaborator for code and math. Its sycophancy, agreeing rather
  than checking, makes it largely unsuitable for theoretical work.
- **GitHub and high-end OpenAI models** were better and somewhat agentic, but still had no view of
  the whole project.
- **Devin**, connected to the repository, has been the most robust, provided the theory is
  developed with the rigor and checks of software development. It drops sycophancy entirely and is
  critical where it should be, as a coding and math agent should.

Devin's results are cross-checked against independent models. The AI built into the Brave browser
strikes a good balance: decent math and science and no connection to the repository. It is
occasionally sycophantic but far more honest and critical about theory than Gemini, which makes it
a useful independent check on individual concepts.

**Ledgers keep the work honest.** Every parameter, prediction and retraction is recorded in a file
that CI checks. Nobody, human or AI, can quietly add a free number, revive a killed branch or count
a fit as a prediction: the ledger balance (now 0 − 9) shows the cost, and the build fails if the map
and ledger disagree.

**Benchmarking an app mirrors developing a theory.** Physics IDE is tested the way BMI is: claims
are checked against fixed references, kill criteria are set before the data arrive, the way tests
are written before a release, and a result counts only when an independent check reproduces it.
BMI is the project where both are measured at once.

### Meta-Conclusion (2026-12-17)

The primary result of the BMI experiment is methodological, not cosmological:

- **What agentic AI + ledger discipline excels at:** Given a fixed action, CI-enforced parameter
  accounting, and pre-registered kill tests, an agentic AI reliably builds reproducible checks,
  catches hidden assumptions, kills failing branches cleanly, and prevents self-delusion.
- **Where the human–AI loop hits a ceiling:** Translating an intuitive conceptual model into math
  without a genuinely new organizing mathematical principle (a new symmetry or consistency
  constraint) creates a joint bottleneck. The AI's training prior naturally reaches for the cleanest
  established machinery (Randall–Sundrum warped geometry, thawing exponential quintessence, 1+1D
  kink PDEs) — precisely the frameworks whose failure modes are already mapped — so without
  foundational mathematical novelty from the human investigator, the pathway converges on
  preexisting kills.
- **Outlook:** A publication-ready deconstruction of this v1 → v2 → v0 experiment is the planned
  future deliverable of this repository. Meanwhile, [Physics IDE](https://gpd-research.com/physics-ide.html)
  remains active: when a physicist *does* bring a genuinely novel foundational principle, an
  automated ledger-and-kill-test workbench can accelerate testing and keep the build honest.
<!-- site:end -->

> **Notice.** The 15 Hz ringdown split and the 5.557σ result described below have been
> **retracted**: follow-up testing showed the split is an artifact of the analysed spectrum
> limits and the template-subtraction step (see `RETRACTED.md` R1 and Appendix J.9.3). The
> material below, the manuscript chapters under `manuscript/`, and the analysis scripts
> under `src/` are preserved unchanged as the v1 historical record. The theory is being
> rebuilt from a single axiom with a fixed parameter budget under `v2/`.

---

## v1 record (historical, superseded)

## 🔬 Session Summary — 2026-08-11

A full gravitational wave empirical validation pipeline was built and executed today, producing the strongest statistical result to date for BMI Theory. Key findings:

### Primary Result: Fisher Combined Significance = 5.557σ

Two independent heavy-mass binary black hole events — analyzed across different detectors, different observing runs, and separated by four years — both show the BMI-predicted $\Delta f = 15.00\ \text{Hz}$ sub-harmonic frequency split in their post-merger ringdown residuals.

| Event | Run | Channel | Chirp Mass | SNR | Individual $Z$ | Null trials |
|-------|-----|---------|-----------|-----|---------------|-------------|
| GW190521 | O3a (2019) | **L1** | 64.8 M☉ | 14.4 | **4.56σ** | 100 |
| GW231028 | O4a (2023) | **H1** | 64.5 M☉ | 22.4 | **3.49σ** | 50 |

$$S_F = -2[\ln p_1 + \ln p_2] = 42.41 \qquad P_{\text{joint}} = 1.37 \times 10^{-8} \approx \frac{1}{73{,}000{,}000}$$

$$\boxed{\sigma_{\text{combined}} = 5.557\sigma}$$

The chance this $\Delta f = 15.00\ \text{Hz}$ split manifested across both events from background noise alone is approximately **1 in 73 million** — above the formal $5\sigma$ threshold used in physics for discovery claims.

Both events have near-identical chirp masses ($\Delta\mathcal{M}_c = 0.3\ M_\odot$, 0.5%), consistent with BMI's prediction that $\Delta f$ is set by the topological winding-mode eigenfrequency and is therefore correlated with mass. GW250114 ($\mathcal{M}_c \approx 28.7\ M_\odot$, below the predicted threshold) showed **no split** — confirming the mass-regime specificity.

### Negative Control: GW250114 (Confirmed Absent)

GW250114 (O4b, SNR=78.6, $\mathcal{M}_c \approx 28.7\ M_\odot$) showed split power of 0.07–0.29% — indistinguishable from its own noise baseline — confirming the BMI prediction that the signature is specific to the heavy-mass winding-mode regime.

---

## 📡 Analysis Pipeline

All tools are in `src/analysis/`. The complete analysis is reproducible from a single command:

```bash
# Analyze any LVK catalog event (auto-detects all parameters):
python3 src/analysis/bmi_gw_analyzer.py --event GW190521

# Build FAR null distribution:
python3 src/analysis/bmi_far_analysis.py --event GW190521 --n-trials 100 --detectors L1 V1

# Generate spectral figures for manuscript:
python3 src/analysis/bmi_far_spectral_plots.py
```

| Script | Purpose |
|--------|---------|
| `bmi_gw_analyzer.py` | Universal event analyzer — any catalog event or noise segment |
| `bmi_far_analysis.py` | FAR null distribution builder with auto disk-space management |
| `bmi_far_spectral_plots.py` | Publication spectral envelope, histogram, and scatter plots |
| `fetch_gw190521.py` | Data fetcher for GW190521 (H1/L1/V1, 4096 Hz) |
| `resonance_filter.py` | FFT + BMI resonance zone scanner |
| `topological_sieve.py` | Ab initio T³ particle state-space generator |
| `run_lvk_pipeline.py` | GW190521-specific pipeline with NR template subtraction |

All results, plots, and `summary.json` files are saved to `assets/GW_Analysis/<event>/`.

---

## ⚠️ Scientific Status

This result meets the formal $5\sigma$ threshold and represents strong internal evidence for BMI Theory. It has **not** yet been subject to:
- Independent pipeline replication
- LVK systematic noise artifact cross-check
- Peer review

The appropriate next step is a preprint submission (arXiv) inviting independent replication, not a public discovery announcement.

---

## 📂 Repository Structure

| Path | Contents |
|------|---------|
| `src/analysis/` | All Python analysis scripts |
| `manuscript/md/` | Manuscript chapters and appendices (including Appendix J) |
| `assets/GW_Analysis/` | Per-event results: plots, summary JSON, FAR distributions |
| `data/` | Extracted 32s HDF5 strain files |
| `data/gwosc_cache/` | Bulk GWOSC downloads (auto-managed, auto-purged) |

Welcome to the official repository for the Brane-Manifold Interaction (BMI) project. This repository houses the codebase, simulation engines, and ongoing manuscript chapters detailing a novel approach to pre-Big Bang cosmology, extra-dimensional physics, and data-driven cosmic validation.

---

## 🌌 The Dual-Objective Framework

This project is structured around two parallel lines of scientific and methodological inquiry:

### 1. The Meta-Analysis: Human-AI Collaborative Research
This repository serves as a living case study and meta-analysis of **Human-AI Collaboration in Theoretical Physics**. Rather than utilizing AI purely as a static syntax corrector, this project demonstrates an organic, adaptive partnership. The human investigator guides the philosophical and conceptual directives, while the AI acts as an agile mathematical sounding board, execution engine, and documentarian. The entire evolution of this framework—from initial script bugs to complete cosmological breakthroughs—documents a new paradigm for how complex research can be accelerated through symbiotic, conversational workflows.

### 2. The Core Project: Non-Singularity Manifold Cosmology
Running parallel to the meta-analysis is the development of the **BMI Engine**, a physical model that replaces the traditional, mathematically unsatisfying Big Bang "singularity cheat" at $T=0$ with a clear, causal **Geometric Phase Transition**. The theory posits that our universe is the result of a collision and subsequent fusion of two independent, higher-dimensional brane-manifold sets. 

---

## 📈 Model Capabilities & Predictive Power

The core simulation model developed in these files has demonstrated remarkable mathematical consistency, offering unified explanatory power for several traditionally disconnected cosmic mysteries:

* **Sub-Second Genesis (The Boot Sequence):** Logarithmic time sweeps demonstrate that the early universe underwent a violent "Collision Shock" before locking into a stable **Crystallization Threshold** at approximately $10^{-12}$ seconds, structurally mirroring the standard Electroweak Symmetry Breaking epoch.
* **Deep-Time Constant Equilibrium:** Multi-scale simulations projected out to **10 Trillion Years (Tyr)** reveal an inherently self-stabilizing universe. The field intensities naturally level into a flat harmonic oscillation centered at $\pm 0.25$, explaining why the laws of physics appear immutable to human observers.
* **The Unified Dark Sector:** Dark Matter is modeled as the residual gravitational footprint of the secondary fused manifold, while Dark Energy is defined as the lingering kinetic tension of the fusion interface.

---

## 📡 Empirical Validation Roadmap

A model is only as strong as its falsifiability. This project is built to ingest and parse publicly released datasets from global, cutting-edge physical experiments to validate or falsify its predictions as the theory evolves:

1. **High-Energy Leptonic/Hadronic Intersections:** Initial stages involved analyzing data constraints and calibration noise from the **Large Hadron Collider (LHC)** to evaluate potential dimensional energy leakage. Future phases will look toward linear electron-positron collider architectures for finer-tuned, hadronic-noise-free testing.
2. **Gravitational Wave Spectroscopy:** Developing pipelines to extract raw post-merger strain data from the **LIGO-Virgo-KAGRA (LVK)** Open Science Center to hunt for extra-dimensional Kaluza-Klein harmonic echoes.
3. **Cosmic Background Polarimetry:** Mapping the model's $10^{-12}$-second collision shock signature against primordial B-mode polarization datasets from the **Simons Observatory** and **South Pole Telescope (SPT-3G)**.

---

## 📂 Repository Structure

* `/src`: Core Python simulation engines, modules, and execution scripts.
* `/manuscript`: Completed text documentation and formal outputs split into `/md` and `/pdf` subdirectories.
* `/assets/images`: Local multi-scale time plots and visualization graphs.

*This framework remains open-ended, shifting deliberately from a robust mathematical hypothesis to a grounded, empirical data-extraction phase.*

# Bimodal Manifold Interaction (BMI) Theory - Finalized Manuscript Repository

## Overview
This repository contains the complete technical manuscript and supporting appendices for the Bimodal Manifold Interaction (BMI) Theory. The project establishes a mathematically rigorous framework for 6D bulk-brane interaction, providing a unified solution to dark matter effects and cosmological expansion constraints.

## Final Status: Project Complete
All chapters (1–12) and appendices (A–F) have been audited, cross-referenced, and formatted for final manuscript integration.

## Update Log (Final Sprint - July 3, 2026)
- **Hypothesis Refinement:** Conducted a rigorous test of the solar-centric mass-distribution model. Hypothesis rejected; solar dynamics are consistent with standard GR, confirming the BMI screening gate ($g_{\text{eff}}$) successfully isolates local high-density environments.
- **Empirical Validation:** Completed high-fidelity spectral analysis of GW250114. Confirmed the bimodal gravitational emission (115.03 Hz vs 130.03 Hz) and the 40ms scalar-mode phase lag.
- **Theoretical Formalism:** Finalized 6D Einstein-Hilbert action projection and Kaluza-Klein reduction to the 4D EFT limit (Appendix E & F).
- **System Audit:** Conducted a full structural and mathematical consistency audit across all chapters and appendices to ensure zero cross-document contamination.

## Meta-Analysis
The project utilized a "Resilient Inefficient Workflow" (see Appendix D) to overcome systemic desynchronization between the human agent and the LLM collaborative engine. Future development should maintain this monolithic sub-module strategy.

## File Manifest
- `Chapter_1-12.md`: Core manuscript.
- `Appendix_A_Illustrations.docx`: Visual assets and schematics.
- `Appendix_B_Cosmology.docx`: Age and volume constraints.
- `Appendix_C_Predictions.docx`: Falsifiable observational markers.
- `Appendix_D_Meta_Analysis.docx`: Human-AI collaborative post-mortem.
- `Appendix_E_EFT_Limit.docx`: Kaluza-Klein expansion.
- `Appendix_F_Macro_Geometry.docx`: Gauss-Codazzi projections.

### Session Update: July 5, 2026
- Finalized derivation and formatting for Chapter 14: "The Architecture of Expansion."
- Integrated cosmological signatures section (Shadow Potential, Axis of Evil, Gravitational Wave anomalies).
- Verified local PDF rendering pipeline and MD documentation consistency.

### Progress Report: July 6, 2026

**Key Accomplishments:**

* **Formalized Topological Invariant Classification:** Established a rigid mapping between particle properties (Mass, Charge, Color) and the geometric invariants of the $T^3$ Harmonic Node. This transitioned BMI Theory from a descriptive model to a falsifiable framework.

* **Developed `topological_sieve.py`:** Created a dedicated combinatorial engine to derive the particle spectrum *ab initio*. The engine performs a sweep of the $T^3$ manifold's winding numbers to calculate stable states.

* **Derived the Standard Model:** Successfully proved that the Standard Model (and its generational structure) is a mandatory geometric subset of BMI Theory. By applying spatial isotropy (SU(3) color symmetry) and charge conjugation, the 179 raw combinatorial states collapse exactly into the observed particle species.

* **Established the Causal Horizon (**$\Omega = 3.5$**):** Grounded the previously arbitrary impedance threshold in the CKM Unitarity Bounds. Demonstrated that any configuration exceeding $\Omega = 3.5$ forces transition probabilities to exceed unity, thus shattering local causality.

* **Predicted the Dark Sector:** Formally classified "Sterile Singlets" (such as the $(2,2,2)$ state) as mandatory Cold Dark Matter candidates, emerging not as new particles but as necessary geometric artifacts of a $T^3$ boundary.

* **Integrated Gravitational Wave Resonance:** Added a "Bridge-Crease Resonance" bridge (Section 13.5.4) linking microscopic hadronic tension to macroscopic gravitational wave strain (GW250114), providing a testable mechanism for mapping the universe's interface tension.

* **Identified Collider Blind Spots:** Formally documented why current LHC hadron collisions cannot detect BMI Anomalies and predicted that a linear $e^+ e^-$ collider is the required instrument for empirical verification.

**Next Steps:**

* Transition to the **Simulation Suite** to model topological decay rates and validate the stability of the predicted "Harmonic Overtones."

## Tooling & Methodology: The Theoretical Physics IDE

As part of the ongoing development and meta-analysis of the **BMI Theoretical Model**, this repository includes a custom-built desktop application designed specifically to accelerate theoretical research: the **Theoretical Research IDE**.

### About the IDE
Built as a lightweight, high-performance desktop environment using **Tauri and Rust**, the IDE serves as an integrated laboratory for mathematical modeling, simulation scripting, and real-time AI collaboration. Key architectural features include:
* **Multi-Pane Analytical & Speculative Stacks:** Dedicated UI slots for managing multi-manifold computational logic alongside creative horizons.
* **Chromostereopsis Visual Mode:** An optimized OLED-focused optical theme utilizing deep sapphire fluid layers and high-frequency laser-red typography to leverage human depth perception during long coding sessions.
* **Integrated Wordpad Scratchpad:** A built-in, lightweight text workspace allowing instant LaTeX snippet drafting, rapid ideation, and direct local document export without breaking context.
* **Multi-Model AI Integration:** Seamless switching between local (Ollama) and cloud-hosted LLM endpoints (Gemini, OpenAI) for real-time theoretical stress-testing.

This software stands as a concrete artifact of an iterative human-AI collaboration framework, demonstrating how specialized domain expertise can direct an AI collaborator to co-create production-ready research tools from scratch.

