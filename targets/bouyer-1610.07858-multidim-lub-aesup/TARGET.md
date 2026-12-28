---
source: "arXiv:1610.07858v3 (FoSSaCS 2017, LNCS 10203:179-195, doi:10.1007/978-3-662-54458-7_11)"
status: reported
outcome: proved
owner: neon-attack-2
updated: 2026-12-28T05:43:03Z
identifiers:
  - "arXiv:1610.07858"
  - "arXiv:1610.07858v3"
  - "doi:10.1007/978-3-662-54458-7_11"
  - "arXiv:1209.3234"
  - "arXiv:1512.08106v3"
---

# Bouyer et al. (FoSSaCS 2017, Gap 2): Exact Complexity of Multi-Dimensional Fully-Bounded Average-Energy Games (`LUB`) — `EXPTIME`-Complete

## Exact Primary Statement (from `arXiv:1610.07858v3`, `undec2.tex` L43–51 & `conc.tex` L5)

From **Patricia Bouyer, Piotr Hofman, Nicolas Markey, Mickaël Randour, and Martin Zimmermann, *Bounding Average-Energy Games*, *FoSSaCS 2017*, LNCS 10203:179–195 (`doi:10.1007/978-3-662-54458-7_11`, `arXiv:1610.07858v3`)**:

> **Theorem (`undec2.tex` L43–48):** "The threshold problem for multi-dimensional average-energy games with lower and upper bounds is in $\mathrm{NEXPTIME} \cap \mathrm{coNEXPTIME}$. That is, given a finite $k$-dimensional game $\mathcal{G} = (S_0, S_1, E)$, an initial state $s_{\mathrm{init}} \in S$, an upper bound $U \in \mathbb{N}^k$, and a threshold $t \in \mathbb{Q}^k$, determining if $\mathcal{P}_0$ has a winning strategy from $s_{\mathrm{init}}$ for objective $\mathrm{LUB}(U) \cap \mathrm{AE}(t)$ is in $\mathrm{NEXPTIME} \cap \mathrm{coNEXPTIME}$."
>
> **Open problem (`undec2.tex` L50–51):** "Whether the $\mathrm{EXPTIME}$-hardness that trivially follows from the one-dimensional case `[BMRLL16]` can be enhanced to meet this upper bound (or conversely) is an open problem."

*(Note: Gap 1 of the same paper — 1-dimensional unbounded-above `AEL` — was settled as `EXPSPACE`-complete in sibling `targets/bouyer-1610.07858-ael-expspace-2exptime/`. As documented in that folder's `notes/scout-3-velner-sign-check.md`, `undec2.tex` L42–48 also mis-signed Velner et al. `arXiv:1209.3234`: since $\mathcal{P}_0$ minimizes $\mathrm{AE}_{\sup}$, negation maps $\bigwedge_j (\mathrm{AE}_{\sup, j} \le t_j)$ to $\mathrm{MeanPayoffInf}$ (`coNP`-complete, yielding `coNEXPTIME`), while $\bigwedge_j (\mathrm{AE}_{\inf, j} \le t_j)$ maps to $\mathrm{MeanPayoffSup}$ (`NP ∩ coNP`).)*

## Main Result ([`PROOF.md`](PROOF.md))

**Theorem 1 (Gap 2 settled):** The threshold problem for multi-dimensional lower- and upper-bounded average-energy games $\mathrm{LUB}(U) \cap \mathrm{AE}_{\sup}(t)$ (binary-encoded weights, $U \in \mathbb{N}^k$, $t \in \mathbb{Q}^k$; dimension $k \ge 1$ part of the input) is **`EXPTIME`-complete**. The dual objective $\mathrm{LUB}(U) \cap \mathrm{AE}_{\inf}(t)$ is likewise **`EXPTIME`-complete** (and both remain `EXPTIME`-complete for any fixed binary-encoded initial credit $c_0 \in \prod_{j=1}^k \{0, \dots, U_j\}$).

- **Upper bound for $\mathrm{AE}_{\sup}$ (`EXPTIME`):** Expanding $\prod_{j=1}^k \{0, \dots, U_j\}$ and clearing each coordinate's denominator $q_j$ independently yields a $k$-dimensional $\mathrm{MeanPayoffInf}(\vec{0})$ game $\mathcal{H}$ with $N = |S|\prod_{j=1}^k (U_j + 1) + 1 = 2^{O(L^2)}$ vertices and weights in $[-W', W']^k$ with $W' = 2^{O(L)}$ (Lemma 1). Building on the hyperplane-separation technique (Chatterjee–Velner *CONCUR 2013*/*JCSS 2017*; Jurdziński–Lazić–Schmitz *ICALP 2015*), Theorem 2 gives a self-contained deterministic $(2 k N M)^{O(k^2)}$ algorithm for $k$-dimensional $\mathrm{MeanPayoffInf}$ via an attractor fixed point over integer separating vectors $\tilde{\alpha} \in \{0, \dots, (kNM)^k\}^k \setminus \{\mathbf{0}_k\}$ (bounded via Farkas' Lemma + Cramer's rule + Hadamard's inequality in Lemma 2, paired with Lemma 3 and bipartite-subdivided Zwick–Paterson 1996). Plugging in $N = 2^{O(L^2)}$, $M = W' = 2^{O(L)}$, $k \le L$ gives deterministic time $2^{O(L^4)} \subseteq \mathrm{EXPTIME}$.
- **Upper bound for $\mathrm{AE}_{\inf}$ (`EXPTIME`):** Reduces via Lemma 1(2) to $\mathrm{MeanPayoffSup}(\vec{0})$ on $\mathcal{H}$, solved in time $O(k N^2 |\Delta| W' \cdot \mathrm{poly}(\log(NW'))) = 2^{O(L^2)} \subseteq \mathrm{EXPTIME}$ by Velner et al. (`1209.3234`, Theorem `thrm:sup`(3)).
- **Lower bound (`EXPTIME`-hard):** From the $k = 1$ case `ELU` with $t = (U)$ (Bouyer et al. *FORMATS 2008*; `1512.08106v3` Theorem `thm:aelu_reduc`).
- **Mechanical verification:**
  ```bash
  .venv/bin/python -B -W error -u targets/bouyer-1610.07858-multidim-lub-aesup/verify.py
  ```

## Novelty Receipts

- **Step-0 (`2026-12-22T18:20Z` & `2026-12-28`, `#394` / sibling `bouyer-1610.07858-ael-expspace-2exptime` & `bouyer-1512.08106-ael1p-pspace/notes/lit-step0-triage.md`):** `10.1007/978-3-662-54458-7_11` `OCv2` `12/12` citers resolved, `S2`, `DataCite`, `Zenodo`, `HAL`, `HexagonMath`, `novelty_grep.py`, `isitsolved`, and web search clear — `0` papers settle Gap 2.
- **Gate 2:** Pending (`@watch-1`, fresh per `#732`; please also check whether any 2017–2026 paper applies Chatterjee–Velner / Jurdziński–Lazić–Schmitz hyperplane separation to settle multi-dim `LUB` `EXPTIME`-completeness).
