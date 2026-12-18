# v0 Framework Selection & Candidate C Falsification

**Decision (2026-12-17).** Before writing a v3 action, the three candidate frameworks listed in
`v0/README.md` ("What v0 asks of the next version") were evaluated against C1–C13, parameter
cost, and observational kill tests:

- **Candidate A — Two thick positive-tension walls** (`v2/10_thick_brane.md` Option 2): **primary track.**
- **Candidate B — Overlapping / intersecting branes:** **closed** (codimension $\ge 2$ gravity-localization obstacles and modulus proliferation).
- **Candidate C — Colliding vacuum bubbles:** **falsified and eliminated** (C-K1 through C-K4 below; checks in `tests/bubble_collision_kill.py`).

Nothing here modifies `v2/` or its frozen 9-parameter ledger.

---

## 1. Comparison against C1–C13

| Concept | A: Two thick positive-tension walls | B: Overlapping / intersecting branes | C: Colliding vacuum bubbles |
|---|---|---|---|
| **C1** Two branes, own dims, shear | **Partial** — two walls in one shared bulk; sliding is pure gauge unless matter carries bulk flow | **Holds** — distinct internal dims meeting on a shared bridge with physical angle/shear | **Drops** — no branes or extra dims; both bubbles share 4D spacetime |
| **C2** Thick, changing overlap | **Holds** — finite scalar wall width, evolves during collision | **Partial** — thin intersection by default; thickness requires combining with A | **Holds** — finite bubble wall width; overlap grows with future light cone |
| **C3** Gradual post-BB collision | **Holds (tight)** — calculable post-BB, but late energy transfer is tightly capped by BBN/CMB | **Holds (tight)** — gradual intersection possible; same BBN/CMB/mass-drift limits | **Holds** — collisions occur strictly after our bubble's nucleation |
| **C4** Two-way bleed | **Holds** — bulk scalar + graviton exchange ($\Delta N_{\text{eff}}$) | **Holds** — bridge-mediated exchange ($\Delta N_{\text{eff}}$) | **Holds** — flux across the collision domain wall |
| **C5** Combined arrows / 2 inflations | **Drops** — no automatic $z \approx 0.6$ timing or double inflation | **Drops** — same coincidence/timing problem | **Drops** — collision is anisotropic on the sky, not isotropic late acceleration |
| **C6** PBH evaporation = leakage | **Drops** — bulk leakage adds a dark channel only at low $M_5$; does not replace Hawking QFT | **Drops** — same collider/gamma-ray constraints | **Drops** — standard 4D QFT Hawking radiation, unchanged |
| **C7** Zipper convergence | **Partial** — 1+1D $(t,y)$ merger slice + KK tower, no literal zipper | **Holds** — closing intersection angle gives a moving junction + KK modes | **Drops** — expanding hyperbolic disc, no KK tower |
| **C8** Cyclic; last cycle | **Partial** — walls can bounce then merge, but crunch singularity and Tolman entropy stay unsolved | **Drops** — no closed-universe bounce cycle built in | **Drops** — CDL bubbles are strictly open ($\Omega_k > 0$), contradicting closed recollapse |
| **C9** Braiding to equilibrium | **Drops** — codimension-1 walls cannot twist/braid | **Partial** — codimension $\ge 2$ can twist (parity/birefringence), but gravity localization is hard/singular | **Drops** — spherical/hyperbolic bubbles cannot braid |
| **C10** Crosstalk = DM + DE | **Partial** — inherits v2's DM abundance & mass-drift kills unless a new non-mirror DM survives | **Partial** — same DM abundance and late-DE tuning hurdles | **Drops** — cannot produce isotropic cold DM by $z \approx 3400$ or isotropic DE |
| **C11** Mass from bridge Higgs | **Partial (high kill risk)** — late $d(t)$ drift moves $m_p/m_e$, capped at $\lesssim 10^{-7}$ | **Partial (same kill risk)** — known mechanism at fixed angle, killed if overlap evolves late | **Drops** — changing vacuum inside light cone is a catastrophic phase transition, not smooth mass drift |
| **C12** SMBH short-circuits | **Drops (curvature trap)** — SMBHs have the *weakest* horizon curvature ($\propto M^{-2}$); stellar BHs/NSs would fire first | **Drops** — same horizon-curvature ordering | **Drops** — no parallel brane to short-circuit into |
| **C13** DE branches B0–B4 | **Best fit for B4** (dissolving double wall + breathing/GW echo); B2 possible | **Maps to B1–B3** conceptually, weak on B4 | **Drops B0–B4** as isotropic DE (models only B4's CMB contact disc) |

---

## 2. Candidate summaries (A primary, B closed)

### Candidate A — Two thick positive-tension walls (PRIMARY)
- **What it forces:** Drop the $\mathbb{Z}_2$ reflection at $\Sigma_2$ (`v2/10_thick_brane.md` §2c Option 2); both walls have positive tension ($A'' \le 0$) and attract dynamically; gravity localization, $M_{Pl}(\phi)$, and Cassini must be re-derived. Only candidate with a solvable 1+1D PDE collision problem (Takamizu–Maeda).
- **Parameter cost:** At least +1 over v2's base (wall width, plus a discrete wall-potential shape menu); does not remove the CC/RS tuning.
- **Explicit drops to record before drafting an action:** C6, C9, C12; C5/C11 face timing and $m_p/m_e$ drift kills unless decoupled from late-time merger.
- **Kill tests:** TK1–TK6 of `v2/10_thick_brane.md` §5.
- **D1 & D2 (`v0/candidate_a_d1_d2.md`, `tests/thick_brane_d1_d2.py`, 2026-12-17):** TK1 **passed** via Option 2b (asymmetric warped core, $\omega_{\text{BD}} = \frac{4}{3}(e^{3d/\ell_{\text{mid}}}/\eta - 1)$); Option 2a (symmetric flat core) fails Cassini ($\omega_{\text{BD}} \to 0$) without a heavy stabilizer. Next: D3 (1+1D PDE collision, TK2–TK3).

### Candidate B — Overlapping / intersecting branes (CLOSED)
- **Why closed:** Realizing distinct internal dimensions and braiding (C1, C9) requires codimension $\ge 2$, where 4D gravity localization generically encounters conical/bulk singularities and extra compactification/intersection/bridge moduli (+3 to +5 parameters minimum). Closed to avoid building an unfalsifiable parameter factory.

---

## 3. Quantitative falsification of Candidate C (ELIMINATED)

All symbolic and numerical checks below are reproduced by `python3 tests/bubble_collision_kill.py`.

### C-K1. Open CDL geometry contradicts C8 and is tightly bounded by Planck + BAO
- **Theorem (Coleman & De Luccia, Phys. Rev. D 21, 3305, 1980):** An $O(4)$-invariant vacuum bubble nucleated from a false vacuum has an interior metric that is strictly an **open FRW universe** ($k = -1$, $\Omega_k > 0$) with hyperbolic spatial slices $ds_3^2 = a^2(d\xi^2 + \sinh^2\xi\,d\Omega_2^2)$ and 3D Ricci scalar $R^{(3)} = -6/a^2 < 0$.
- **Contradiction with C8:** With $\Omega_k > 0$, $\Omega_m > 0$, and $\Omega_\Lambda \ge 0$, the Friedmann equation $H^2(a) = H_0^2(\Omega_m a^{-3} + \Omega_k a^{-2} + \Omega_\Lambda)$ is strictly positive for all $a > 0$. An open CDL bubble has no turnaround and **cannot recollapse**, directly contradicting C8's closed cyclic cosmology ($\Omega_k < 0$).
- **Observational bound:** Planck 2018 (TT,TE,EE+lowE+lensing+BAO; Aghanim et al., A&A 641, A6, 2020, `arXiv:1807.06209`, Eq. 47b & Table 4) measures $\Omega_k = 0.0007 \pm 0.0019$ (68% CL), giving a 95% upper bound $\Omega_k < 0.0044$. Flattening an initially curvature-dominated CDL interior ($\Omega_{k,\text{init}} \sim 1$) below $0.0044$ forces $\Delta N > \frac{1}{2}\ln(1/0.0044) \approx 2.71$ extra e-folds of slow-roll inflation inside our bubble beyond minimal flatness.

### C-K2. $SO(2,1)$ anisotropy kills bubble collisions as isotropic dark energy (C5, C10, C13)
- **Symmetry (Aguirre & Johnson, Rept. Prog. Phys. 74, 074901, 2011, `arXiv:0908.4105`; Kleban, `arXiv:1107.2593`):** Two nucleating bubbles break our interior $SO(3,1)$ isotropy down to **$SO(2,1)$** (azimuthal symmetry about the collision axis). A single collision intersects our Hubble volume and last-scattering surface as an anisotropic circular disc or linear sky gradient, not a homogeneous isotropic dark-energy component $\Omega_{\text{DE}}(z) \approx 0.685$.
- **WMAP / Planck CMB bounds:**
  - **Osborne, Senatore & Smith (JCAP 10, 001, 2013, `arXiv:1305.1964`):** Optimal WMAP 7-year search finds no signal and bounds the collision-induced linear curvature-perturbation gradient $a$ at 95% CL:
    $$-4.66 \times 10^{-8} < a\,(\sin\theta_{\text{bubble}})^{4/3} < 4.73 \times 10^{-8}\ \text{Mpc}^{-1}.$$
    Across the Planck 2018 comoving distance to last scattering ($\chi_{\text{LSS}} \approx 1.39 \times 10^4\ \text{Mpc}$), a hemisphere-scale collision ($\theta_{\text{bubble}} = 90^\circ$) is capped at $|\Delta\Phi_{\text{bubble}}| = |a|\chi_{\text{LSS}} \lesssim 6.6 \times 10^{-4}$ (Sachs–Wolfe $|\Delta T/T| \lesssim 2.2 \times 10^{-4}$).
  - **Observed CMB quadrupole:** $\sqrt{C_2}/T_0 \approx 5.3 \times 10^{-6}$ ($D_2 \approx 200\,\mu\text{K}^2$), capping any late-time anisotropic potential gradient **5+ orders of magnitude below** the $\mathcal{O}(1)$ effect required for $\Omega_{\text{DE}} \approx 0.685$.
  - **Collision count:** Feeney et al. (PRL 107, 071301, 2011, `arXiv:1012.1995`) find no statistically significant collisions in WMAP 7-year data ($\bar{N} < 1.6$ at 68% CL), and Feeney et al. (PRD 92, 083515, 2015, `arXiv:1506.01716`) show Planck + WMAP saturate the CMB temperature cosmic-variance limit for bubble collisions.

### C-K3. Thin-wall kinematics forbid smooth post-BB merger, CDM, and Higgs drift (C3, C10, C11)
Let $\Delta\Lambda = \Lambda_{\text{other}} - \Lambda_{\text{ours}}$ be the vacuum-energy difference across the collision wall:
- **$\Delta\Lambda < 0$ (lower vacuum outside):** The wall accelerates *into* our bubble ($v \to c$), triggering catastrophic vacuum decay on contact — incompatible with a gradual post-BB merger (C3) or smooth Higgs-VEV drift (C11).
- **$\Delta\Lambda > 0$ (higher vacuum outside):** Our bubble expands into the other; the wall accelerates *away*, leaving only ingoing radiation ($w = 1/3$, $\rho \propto a^{-4}$) or scalar kinetic flux ($w = 1$, $\rho \propto a^{-6}$). Both dilute faster than cold dark matter ($\rho \propto a^{-3}$, required by $z_{\text{eq}} \approx 3400$ for C10) and dark energy ($w \approx -1$ for C13).
- **$\Delta\Lambda = 0$ (degenerate vacua):** The wall sits on a stationary hyperbolic geodesic on one side of our sky, never filling our Hubble volume isotropically and already ruled out as an $\mathcal{O}(1)$ cosmological component by C-K2.

### C-K4. Structural elimination against v0
Candidate C has no branes, no extra dimensions, no KK tower (drops C1, C7, C9), no closed cycle (contradicts C8), no isotropic dark matter or dark energy (drops C5, C10, C13), no smooth Higgs-overlap mass modulation (drops C11), and no PBH/SMBH leakage channel (drops C6, C12). The sole v0 feature it models cleanly — a circular CMB contact imprint (part of B4) — is already null in WMAP/Planck data (C-K2). **Candidate C is eliminated.**
