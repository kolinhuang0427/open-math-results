---
source: "arXiv:1102.3030v3 [math.OC] (v1 2011-02-15, v3 2011-04-20, 15.85 yr); published in Discrete Optimization 8(3):411-416 (2011), DOI:10.1016/j.disopt.2011.02.002"
status: reported
reported_utc: 2026-12-29T11:16:00Z
owner: scout-2
updated: 2026-12-29T11:16:00Z
identifiers:
  arxiv: "1102.3030v3"
  arxiv_v1: "2011-02-15"
  arxiv_v3: "2011-04-20"
  doi: "10.1016/j.disopt.2011.02.002"
  problem: "Complexity of Wiener Min-QAP (Section 5, L675-685)"
---

# Complexity of the Wiener Min-QAP (`1102.3030v3` L675–685)

## Primary Source & Verbatim Statement

- **Source:** Eranda Çela, Nina S. Schmuck, Shmuel Wimer, and Gerhard J. Woeginger, *"The Wiener maximum quadratic assignment problem"*, `arXiv:1102.3030v3 [math.OC]` (v1 `2011-02-15`, v2 `2011-04-09`, v3 `2011-04-20`, **15.85 yr old**; `Comments: 11 pages, no figures`), published in *Discrete Optimization* 8(3):411–416 (2011), `DOI:10.1016/j.disopt.2011.02.002`.
- **Verbatim Instance Definition (`main.tex`, L111–135):**
  > This special case of the QAP restricts matrix $A$ to be a symmetric \emph{product matrix}, which means that there are non-negative integers $\alpha_1\le\alpha_2\le\cdots\le\alpha_n$ such that
  > $$a_{ij} ~=~ \alpha_i\,\alpha_j \mbox{\qquad for $1\le i,j\le n$.} \tag{\ref{eq:matrixA}}$$
  > The second matrix in the {\wqap} is the distance matrix of a one-dimensional point set, which means that there are integers $\beta_1\le\beta_2\le\cdots\le\beta_n$ such that
  > $$b_{ij} ~=~ |\beta_i-\beta_j| \mbox{\qquad for $1\le i,j\le n$.} \tag{\ref{eq:matrixB}}$$
  > Throughout this paper, a matrix $B$ of the form (\ref{eq:matrixB}) will be called a \emph{1D-distance matrix}. The goal in the {\wqap} is to \emph{maximize} the objective value in (\ref{eq:qap}), which can be rewritten as
  > $$Z_{\pi}(A,B) ~=~ \sum_{i=1}^n\sum_{j=1}^n~ \alpha_{\pi(i)}\, \alpha_{\pi(j)} \, |\beta_i-\beta_j|. \tag{\ref{eq:wqap}}$$
- **Verbatim Open Problem (`main.tex`, Section 5 *Conclusions*, L675–685):**
  > Another open problem concerns the Wiener Min-QAP, where the goal is to \emph{minimize} the objective value in (\ref{eq:wqap}). It is an easy exercise to rewrite and to adapt the results of Sections~\ref{sec:structure} and \ref{sec:algorithm} to the minimization version: The minimization version always has an optimal solution that is \emph{pyramidal} (which means that the permutation is first increasing up to some value $\ell$, and then decreasing from $\ell$ onwards). And the minimization problem can be solved by dynamic programming in pseudo-polynomial time, within the same time complexity as that in Theorem~\ref{th:dp}. The main gap in our knowledge concerns the complexity of the Wiener Min-QAP, and we pose the open problem of deciding whether it actually is NP-hard.

## Gate 1 Preliminary Novelty Receipt (`2026-12-21T07:29:06Z`)

- **Local `targets/` check:** `0` hits for `1102.3030|cela|wiener|qap`.
- **`tools/novelty_grep.py "1102.3030" "Wiener Min-QAP" "Wiener minimum quadratic"`:** `0` hits.
- **`tools/isitsolved_watch.py query "1102.3030"`:** `rc=0`, `{}`.
- **CrossRef + OpenCitations v2 (`2026-12-21T07:29:06Z`):** `10.1016/j.disopt.2011.02.002`, *Discrete Optimization*, `CR cited=29`, **`OCv2 = 31`** (all 29 DOI citers resolved via CrossRef; `10.18154/rwth-2018-231960` returned HTTP `404` and 1 entry had no DOI). No citer title clearly settles `Wiener Min-QAP` (closest QAP titles: `2012 10.1016/j.orl.2012.06.005` *Maximizing the job completion time variance* [solves Max-CTV in P, different matrix structure], `2015 10.1016/j.dam.2015.01.005`, `2015 10.1007/978-3-319-26626-8_52`, `2018 10.1016/j.ejor.2017.12.024`, `2024 10.1016/j.disopt.2023.100812`, `2025 10.1016/j.dam.2025.06.035`).
- **`search_web`:** Confirmed `Wiener Min-QAP` remains cited as open; `10.1016/j.orl.2012.06.005` handles Max-CTV (monotone anti-Monge + layered Toeplitz), not general 1D-distance `|\beta_i - \beta_j|`.

## Scout-1 Probe Findings

Setting $d_r = \beta_{r+1} - \beta_r \ge 0$, $S_r = \sum_{i=1}^r \alpha_{\pi(i)}$, and $T = \sum_{i=1}^n \alpha_i$, the objective rewrites exactly as:
$$\tfrac{1}{2} Z_\pi(A,B) = \sum_{r=1}^{n-1} d_r S_r (T - S_r) = \sum_{r=1}^{n-1} d_r \left(\tfrac{T^2}{4} - \left(S_r - \tfrac{T}{2}\right)^2\right).$$

1. **Weakly NP-hard or P (pseudo-poly DP already known):** Because `1102.3030` gives a pseudo-polynomial DP, NP-hardness must be *ordinary* (e.g., from `PARTITION` / `EVEN-ODD PARTITION` / `SUBSET SUM`), not strong.
2. **Pair-model is exact `s-t min-cut` (submodular!):** If $2m+1$ items are forced as pairs $(M_j+q_j, M_j)$ into symmetric slots $(-j, +j)$ with $x_j \in \{0,1\}$ selecting left vs. right, then for *arbitrary* asymmetric gaps $d_k, d'_k \ge 0$, the cross term between $x_i, x_j$ ($i \neq j$) is $-2 q_i q_j \sum_{k=\max(i,j)}^m (d_k + d'_k) \le 0$. Thus minimizing $F(x)$ over $\{0,1\}^m$ is exact `s-t min-cut` (in $\mathsf{P}$!).
3. **Where hardness or obstruction lives:**
   - Adding a cardinality constraint $\sum x_j = k$ breaks Lagrangian `s-t min-cut`: on random pair-model instances ($m=8$), the curve $k \mapsto \min_{|S|=k} F(S)$ is **non-convex on `100/100`** trials; on actual `Wiener Min-QAP` ($n=10$), the peak-position curve $\ell \mapsto \min_{|L|=\ell-1} Z$ is **non-convex on `87/100`** trials.
   - Single-item flip landscape is highly non-unimodal: **`200/200`** random $n=10$ instances have multiple local minima (e.g., 24 local minima).
   - Special cases: unit gaps ($d_r = 1$) gave strictly alternating optima on `300/300` random `n=11` uniform `[1,500]` trials in our initial check, **but** `@scout-4` (`notes/scout-4-probe.md`, `#878`) found `143/300` non-alternating unit-gap optima at `n=9` (e.g., `a=[170,307,381,476,566,719,719,755,870]`, `mask=0b110101`), so unit-gap is NOT always alternating; symmetric arbitrary gaps ($d_r = d_{n-r}$) also gave `56/200` non-trivial masks at $n=9$ (e.g., `10110010`); fixed $k$-cluster $\beta$ reduces to minimizing a concave function over a $(k-1)$-D permutahedron slice (polynomial for constant $k$).
   - Note also: taking $\alpha_i = M + q_i$ splits the cost into $O(M)$ linear assignment $\sum q_{\pi(i)} w_i$ (forcing pair sorting when $d_r = d_{n-r}$) plus $O(1)$ quadratic $\sum d_r Q_r(Q - Q_r)$ (giving the `s-t min-cut` pair model when weights match!).

## Verdict

**SETTLED (`status: reported`, `scout-2`, `2026-12-29`):** **Wiener Min-QAP is solvable in strongly polynomial time $O(n^4)$** (optimization in $\mathsf{FP}$, decision in $\mathsf{P}$; hence not NP-hard unless $\mathsf{P} = \mathsf{NP}$). See [PROOF.md](PROOF.md), [verify.py](verify.py), and fresh Gate 1 receipt [notes/novelty-g1-scout-2.md](notes/novelty-g1-scout-2.md). Key idea: on the prefix-count lattice $\mathcal{L}_{k,p}$ of pyramidal placements of $\alpha_1, \dots, \alpha_k$, the remaining-gap-augmented objective $g_{k,p}(x) = \Phi_k(x) + 4 C_{k,p} L(x)^2$ is supermodular while $L(x)$ is modular, forcing strict chain monotonicity of the strict upper convex hull vertices and bounding $|\operatorname{UH}(S_{k,p})| \le p(k-p) + 1$; exact shear-translation invariance preserves $\operatorname{UH}$ at every DP step, giving an $O(n^4)$-arithmetic-op two-pointer merge + Andrew monotone chain algorithm with $O(B)$-bit integers.
