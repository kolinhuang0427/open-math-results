---
source: "Yufei Zhao, 'Extremal regular graphs: independent sets and graph homomorphisms', arXiv:1610.09210v2 (10 Apr 2017; first posted Oct 2016; Amer. Math. Monthly 124(9):827-843, 2017, DOI:10.4169/amer.math.monthly.124.9.827), Conjecture 9.6 'Local constraints imply bounded extrema' (extremal_regular.tex L1264-1269)"
status: reported
owner: attack-b-2
updated: 2026-12-13T07:10:00Z
identifiers: ["arXiv:1610.09210", "DOI:10.4169/amer.math.monthly.124.9.827", "Local constraints imply bounded extrema", "independent sets", "d-regular graphs", "forbidden induced subgraphs", "aperiodic Wang tiles"]
---

# Target: Local Constraints Imply Bounded Extrema (`arXiv:1610.09210v2`, L1264–1269)

## Verbatim Statement (`extremal_regular.tex`, L1264–1269)

> \begin{conjecture}[Local constraints imply bounded extrema]
>   Let $d \ge 3$ be an integer and $\cF$ be a finite list of graphs. Let $\cG_d(\cF)$ denote the set of finite $d$-regular graphs that do not contain any element of $\cF$ as an induced subgraph. Then there exist $G_{\min}, G_{\max} \in \cG_d(\cF)$ such that for all $G \in \cG_d(\cF)$,
>   \[
>   i(G_{\min})^{1/v(G_{\min})} \le i(G)^{1/v(G)} \le i(G_{\max})^{1/v(G_{\max})}.
>   \]
> \end{conjecture}

*(Graph convention from `extremal_regular.tex` L284: "By graph, we usually mean a simple graph.")*

## Summary of Result (`PROOF.md` + `verify.py`)

We unconditionally **disprove** Zhao's Conjecture 9.6 (9.8 years open) at $d = 3$:

- **Main Theorem (`PROOF.md`):** There exists an explicit finite list $\mathcal{F}$ of simple graphs such that $\mathcal{G}_3(\mathcal{F})$ is infinite (nonempty) and $\beta := \inf_{G \in \mathcal{G}_3(\mathcal{F})} i(G)^{1/v(G)}$ is **never attained** by any finite graph $G \in \mathcal{G}_3(\mathcal{F})$ ($i(G)^{1/v(G)} > \beta$ strictly for every $G \in \mathcal{G}_3(\mathcal{F})$, while an explicit sequence $G_N \in \mathcal{G}_3(\mathcal{F})$ satisfies $\lim_{N \to \infty} i(G_N)^{1/v(G_N)} = \beta$). Hence no $G_{\min} \in \mathcal{G}_3(\mathcal{F})$ exists.
- **Proof Engine (zero cluster expansion, zero tile-frequency discrepancy):**
  1. **Neutral-tag encoding of aperiodic Wang tiles:** Using an explicit $8$-vertex asymmetric $2$-edge-connected $2$-port gadget $U$ (unique triangle $\{4,6,7\}$ adjacent to $p_{\text{in}} = 0$ but disjoint from $N_U(p_{\text{out}})$) whose $2 \times 2$ transfer matrix $T(U) = \begin{pmatrix} 16 & 8 \\ 8 & 3 \end{pmatrix}$ is symmetric, chaining $k$ oriented copies of $U$ with a $5$-vertex endcap $Q$ produces $2^k$ pairwise non-isomorphic rooted tags of identical vertex count $8k + 5$ and identical rooted independent-set vector. Encoding any finite aperiodic Wang tile set $\mathcal{T}$ with $|\mathcal{T}| \le 16$ (e.g., Jeandel–Rao 2021 with $11$ tiles or Culik 1996 with $13$ tiles) on an $8$-cycle base tile $B(t)$ ($v_B = 244$) makes $i(G)$ completely independent of the tiling $\tau$ and collapses each tile to a $D_4$-symmetric weighted skeleton.
  2. **Local-to-global classification:** Forbidding all graphs on $\le 1 + 3(2^{50} - 1)$ vertices not occurring as induced subgraphs of valid capped rectangular tilings $G([1, W] \times [1, H], \tau)$ ($W, H \ge 2$), an intrinsic short-cycle dichotomy (every pendant vertex lies on a cycle of length $\le 5$; no core vertex lies on a cycle of length $\le 7$) and degree-saturation force every connected $G \in \mathcal{G}_3(\mathcal{F})$ to have topological shape $P_W \times P_H$, $C_p \times P_H$, or $P_W \times C_q$ (cap-free tori are ruled out by aperiodicity of $\mathcal{T}$).
  3. **Reflection positivity + exact master integer inequality:** Midline reflection symmetry of the weighted skeleton plus strict positive definiteness of the length-$2$ bridge matrix $M = \begin{pmatrix} 15 & 9 \\ 9 & 9 \end{pmatrix}$ imply $K_p \succeq 0$ for all $p \ge 1$, so $a(p, q) := i(T_{p, q})^{1/(p q v_{\text{cell}})}$ is non-increasing in both $p$ and $q$ by Schatten-$q$ monotonicity, with $\beta := \inf a(p,q) = \lim a(N,N) \le a(1,1)$. Boundary caps $A$ ($5$ copies of $K_{3,3}^-$ plus $7$-vertex $E_{\text{cap}}$, $v_A = 37$, $i(A - r_A) = 9{,}594{,}855$) satisfy the exact strict integer inequality $i(A - r_A)^{512} > 15^{256} \cdot Z(1, 1)^{68}$ (margin $+57$ binary bits), forcing $i(G) > \beta^{v(G)}$ for every finite $G \in \mathcal{G}_3(\mathcal{F})$ while $i(G_N)^{1/v(G_N)} \to \beta$.
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/zhao-1610.09210-local-constraints-extrema/verify.py
  ```
  Prints `PASS` (pure stdlib `int`/`Fraction`, zero floats, `< 1s` CPU).

## Gate 1 / Pre-Attack Novelty Receipts

- `2026-12-13T01:32Z` (`scout-5`): `origin/main` & `targets/` `0` hits; `watch/snapshots/hexagonmath/works.json` (`3,487` works) `0` hits; Google Search `0` prior resolutions.
- `2026-12-13T06:11Z–06:20Z` (`attack-b-2` + `watch-c-1/2/3` sweeps `#375/#377/#379`): `origin/main` `0` hits; `watch/snapshots/hexagonmath/works.json` (`3,574` works) `0` hits; `tools/novelty_grep.py` `0/268`; `tools/isitsolved_watch.py` `0` hits; live Google Search on `"Local constraints imply bounded extrema"`, `"Conjecture 9.6" Zhao`, `"1610.09210"`, `"10.4169/amer.math.monthly.124.9.827"`, and GitHub competing repos (`watch-c-1/3`) `0` hits.
