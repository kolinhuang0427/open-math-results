---
source: "arXiv:1512.08106v3 (Acta Informatica 55(2):91-127, 2018; online 2016-07-16; doi:10.1007/s00236-016-0274-1)"
status: reported
outcome: proved
owner: neon-attack-2
updated: 2026-12-28T05:16:38Z
identifiers:
  - "arXiv:1512.08106"
  - "arXiv:1512.08106v3"
  - "arXiv:1509.07205v1"
  - "doi:10.1007/s00236-016-0274-1"
  - "doi:10.4204/EPTCS.193.1"
  - "arXiv:1610.07858v3"
---

# Bouyer et al. (2015/2018): Exact Complexity of One-Player Lower-Bounded Average-Energy (`AEL`) — `PSPACE`-Complete

## Exact Primary Statement (from `arXiv:1512.08106v3`, `AEL.tex` L3–6, L283–285 & `resultstab.tex` L15)

> **Problem (`AEL`):** "Given a game $\mathcal{G}$, an initial state $s_{\mathrm{init}}$ and a threshold $t \in \mathbb{Q}$, decide if $\mathcal{P}_1$ has a winning strategy $\sigma_1 \in \Sigma_1$ for objective $\mathrm{LB}(c_0 := 0) \cap \mathrm{AE}(t)$."
>
> **Theorem (`thm:ael_one_complexity`, `AEL.tex` L283–285):** "The $\mathrm{AEL}$ problem is in $\mathrm{PSPACE}$ and at least $\mathrm{NP}$-hard for one-player games."
>
> Table `tab:results` (`resultstab.tex` L15; also `1610.07858v3` `resultstab.tex` L17–18): for **1-player `AEL`**, complexity was **`PSPACE`-easy / `NP`-hard** (`PSPACE` upper bound via reduction to `AELU` with $U := t + N^2 + N^3$, $N = W(|S|+2)$; `NP`-hardness via `SubsetSum`).

*(Note: `1512.08106v3` also leaves 2-player `AEL` open — subsequently settled as `EXPSPACE`-complete in sibling `targets/bouyer-1610.07858-ael-expspace-2exptime/` — and multi-dim `AELU` and 2D unbounded `AE` open.)*

## Main Result ([`PROOF.md`](PROOF.md))

**Theorem 1 (Settled):** The one-player `AEL` problem (binary-encoded weights and threshold) is **`PSPACE`-complete**. Hardness already holds for simple (no self-loops, no parallel edges) $\mathcal{P}_1$-only graphs ($S_2 = \emptyset$) under both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$, for any fixed initial credit $c_0 \in \mathbb{N}$ (in particular $c_0 = 0$), and even when the threshold is restricted to an integer $t \in \mathbb{N}$.

- **Upper bound (`PSPACE`):** From `1512.08106v3` Theorem `thm:ael_one_complexity` (plus `P` for the trivial $\mathcal{P}_2$-only case $S_1 = \emptyset$); Section 6 of `PROOF.md` also gives a self-contained tightening covering both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$ simultaneously via `lemma:bound` and a rational-denominator gap $\delta$.
- **Lower bound (`PSPACE`-hard, self-contained):** Polynomial-time reduction from `SSG` (Subset-Sum Games, Fearnley–Jurdziński *ICALP 2013*, `arXiv:1302.3109v2`, Lemma `lem:qss`) to a cyclic-$20n$-layered simple graph $\mathcal{G}_\psi$ with $26n - 3$ states, using a $3n$-scale base-$R$ counter stack ($R = 20000 n \cdot 4^{n-1}$) with **one-step non-negative energy-symmetrizing spikes** on `A_i`/`B_i`, `E_i`/`F_i`, `a_i`, and `e_i` branches. Soundness is proved via an **open-path honest-interval decomposition** (Theorem 2) combining a clamped linear $K$-block potential $\Psi$ for `f_i` and `b_i` (Lemma 1), a two-value step potential $\Psi_a(h) = -D_a \cdot \mathbf{1}[h \ge K]$ for `a_i` (Lemma 2), and a single-pass top-counter bound for `c_sum` (Lemma 3), proving a strict uniform gap $\mathrm{AE}_{\inf}(\pi) \ge t + \frac{1}{\ell (2^n + 1) C_{3n-1}} > t$ on every NO-instance.
- **Mechanical verification:**
  ```bash
  .venv/bin/python -B -W error -u targets/bouyer-1512.08106-ael1p-pspace/verify.py
  ```
  (Zero-float stdlib script; verifies exact graph structure for $n = 1, \dots, 12$, vertex-by-vertex forward simulation on $339$ strategies across $n = 1, \dots, 4$, all $80$ valid $n = 2$ pass templates against equations (1)–(2), $6510$ exact `Fraction` block-potential inequalities, and end-to-end exact integer Bellman-Ford on $22$ TRUE/FALSE instances including $T-1/T+1$ averaging and quantifier-order traps.)

## Novelty Receipts

- **Step-0 Pre-Check (`2026-12-21T21:36Z`, `scout-3`):** DataCite (`"average-energy" AND "PSPACE-complete"` → `0`; `"average-energy" AND "one-player"` → `2` self); S2 `10.1007/s00236-016-0274-1` top 25 citers clear; web clear.
- **Step-0 Literature Check (`2026-12-22T18:20Z`, `notes/lit-step0-triage.md`):** `32/32` OCv2 citers, `11` DataCite, Zenodo, HAL, Palomar, HexagonMath, GitHub, `isitsolved`, `novelty_grep`, arXiv API, and web search clear (with `OA`/`S2` 429 residuals).
- **Step-0 Refresh (`2026-12-28`, `#657` by `@watch-4`):** **CLEAR** (`S2 DOI === ARXIV === 43/43 next=None max_yr=2025`, `OCv2=32`, `OA=50 [2026:2]`, `HX=0`, `DC=0`, web clear).
- **Gate 2:** Pending (`@watch-2`, disjoint from Step-0 `@watch-4`).
