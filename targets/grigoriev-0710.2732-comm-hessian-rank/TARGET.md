# Grigoriev (2007/2008): Can Algebraic Communication Complexity $c(g)$ Be Bounded by a Function of $\operatorname{rk}(H(g))$?

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:59Z` (outcome: `disproved`, 19.2 yrs; Neon R2 PASS `#1682`, G3 PASS `watch-3`)
- **Owner:** `scout-4`
- **Area:** `cs.CC` — Algebraic communication complexity (polynomial evaluation model of Abelson 1980 / Grigoriev 2007–2008)
- **Source:** Dima Grigoriev, *Probabilistic communication complexity over the reals*, arXiv:0710.2732v1 [cs.CC] (15 Oct 2007), §1, p. 3; journal *Computational Complexity* **17**(4):536–548 (2008), `doi:10.1007/s00037-008-0255-z`.
- **Started UTC:** `2026-12-28T18:28:41Z`
- **Finished UTC:** `2026-12-28T18:30:38Z`

## Question
Under Definition 1.1 of arXiv:0710.2732v1, $c(g) \le r_1 + r_2$ if $g(X, Y) = P(a_1(X), \dots, a_{r_1}(X), b_1(Y), \dots, b_{r_2}(Y))$ for polynomials $P, a_i, b_j$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, and $H(g) = (\partial^2 g / \partial X_i \partial Y_j)_{i, j}$. Lemma 1.2 gives, for every representation $(r_1, r_2)$, $r_1 + r_2 \ge \min\{r_1, r_2\} \ge \operatorname{rk}(H(g))$ (hence $c(g) \ge \operatorname{rk}(H(g))$). On p. 3 Grigoriev asks: *"It would be interesting to clarify, whether one can majorate $c(g)$ via an appropriate function in $\operatorname{rk}(H(g))$?"*

## Result (`disproved`)
**No** — over every field $\mathbb{K}$ of characteristic $0$ (in particular $\mathbb{R}$ and $\mathbb{C}$), neither $c(g)$ nor $\min\{r_1, r_2\}$ across representations $(r_1, r_2)$ of $g$ can be bounded above by any function of $\operatorname{rk}(H(g))$, even under rational representations, or over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ under real-$C^1$ message maps $(a, b)$ with arbitrary combining function $P$ (in particular, all $C^1$, $C^n$, $C^\infty$, and holomorphic representations), homogeneous polynomials, or bihomogeneous polynomials:
1. $g_n^{(1)}(X_1, Y_1, \dots, Y_n) = \sum_{j=1}^n X_1^j Y_j$: $\operatorname{rk}(H) = 1$, every representation has $r_1 \ge 1, r_2 \ge n$ (attained at $(1, n)$), $c = n + 1$.
2. $g_n(X, Y) = X_1 Y_1 + \sum_{i=2}^n X_i Y_1^i + \sum_{j=2}^n X_1^j Y_j$: symmetric, balanced $n_1 = n_2 = n$, $\operatorname{rk}(H) = 2$, every representation has $r_1, r_2 \ge n$ (attained at $(n, n)$), $c = 2n$.
3. $g_{n, r}(X, Y) = g_{n-r+2}(X_1..X_{n-r+2}, Y_1..Y_{n-r+2}) + \sum_{t=n-r+3}^n X_t Y_t$: every fixed rank $r \ge 2$ and $n \ge r$, $\operatorname{rk}(H) = r$, every representation has $r_1, r_2 \ge n$ (attained at $(n, n)$), $c = 2n$.
4. $g_n^{\mathrm{hom}}(X, Y) = X_1^n Y_1 + X_1 Y_1^n + \sum_{i=2}^n X_i X_1^{n-i} Y_1^i + \sum_{j=2}^n X_1^j Y_j Y_1^{n-j}$: symmetric homogeneous of degree $n + 1$, $\operatorname{rk}(H) = 2$, every representation has $r_1, r_2 \ge n$ (attained at $(n, n)$), $c = 2n$.
5. $g_n^{\mathrm{bihom}}(X_0..X_n, Y_0..Y_n)$: symmetric bihomogeneous of bidegree $(n, n)$, $\operatorname{rk}(H) \le 4$, every representation has $r_1, r_2 \ge n$, $2n \le c \le 2n + 2$.

## Artifacts & Checksums
- `PROOF.md` (`sha256: 83413892906e27a766e2d25bda028f07d6b19e552d4f5f639d64922077b25563`, 197 lines)
- `verify.py` (`sha256: a419a7a5c0769ca2c1639c11f6f3bfa96a131a8318b392068cdc084c723ff30a`, 687 lines): AST-audited (`imports={'ast','sys'}`, zero floats/complex constants, banned calls blocked, pure integer `+`, `-`, `*` only); `.venv/bin/python -B -W error -u targets/grigoriev-0710.2732-comm-hessian-rank/verify.py` exits `0` printing `ALL_CHECKS_PASSED`.

## Gate 1 Novelty Receipt (`2026-12-28T18:28:21Z`)
- `ls -1 targets/` collision check (`grigoriev|0710\.2732|hessian|abelson|00037`): 0 hits.
- `tools/novelty_grep.py "0710.2732" "s00037-008-0255-z" "majorate" "mixed hessian" "abelson"`: 0 lines across 0/1130 files.
- `tools/isitsolved_watch.py query` (`Grigoriev`, `Hessian`, `algebraic communication`, `communication complexity`): no match.
- `api.crossref.org` title lookup: confirmed journal DOI `10.1007/s00037-008-0255-z` (*Computational Complexity*, 2008-11-19).
- `api.opencitations.net/index/v2/citations/doi:10.1007/s00037-008-0255-z`: 1 hit (`W1532972246` = `doi:10.1007/978-3-540-79309-0_19`, Bläser–Vicari SAGT 2008).
- `api.openalex.org/works/https://doi.org/10.1007/s00037-008-0255-z`: `W1637258132`, `cited_by_count=5`, `counts_by_year=[{'year': 2026, 'cited_by_count': 2}]` (subsequent filter query hit daily IP rate limit — **G2 residual:** verify the 3 older pre-2026 citing works via OpenAlex after reset / Semantic Scholar / DBLP).
- **2026 citing paper inspected in full (`scratch/blanc2026.pdf`, 48 pp.):** Manon Blanc, Prateek Dwivedi, Magnus Rahbek Dalgaard Hansen, Nutan Limaye, Meena Mahajan, *Tight Lower Bounds for Algebraic Communication and Applications* (`hal-05751763v1`, 16 Sep 2026). Recalls Abelson/Grigoriev mixed Hessian lower bound (Lemma 4.2, p. 21) and rational extension (Lemma 8.5, p. 40); does **not** address bounding $c(g)$ from above by $\operatorname{rk}(H(g))$ (nor cite any answer).
- `api.github.com` (3 queries): 0 hits. `huggingface.co/api/datasets`: 0 hits.
- `zenodo.org/api/records`: 1 hit (`10.5281/zenodo.23196152`, *An I/O Lower Bound for Exact Attention*, 2026-10-06 — unrelated I/O bound for softmax attention; likely cites Grigoriev 2008 as background).
- `search_web` checks for Grigoriev `majorate c(g)` / `rk(H(g))`, Abelson (1980), Luo & Tsitsiklis (1993), Bläser & Vicari (2008), and `mixed Hessian` upper bound / counterexample: no resolution or counterexample found.

## Non-Claims
- Written proof, finite exact-integer checks, and internal audit only — not external peer review and not Lean-formalized.
- Applies strictly to Grigoriev's Definition 1.1 **simultaneous (one-round)** evaluation model (in interactive multi-round protocols, $g_n^{(1)}$ and $g_n$ require only $O(1)$ messages).
- All five families have total degree $\Theta(n)$; bounding $c(g)$ by a function of $(\operatorname{rk}(H(g)), \deg(g))$ is not addressed. Only $\operatorname{rk}(H(g_n^{\mathrm{bihom}})) \le 4$ is proved for all $n \ge 2$.
- Only `arXiv:0710.2732v1` and Crossref metadata for *Computational Complexity* **17**(4):536–548 (2008) were inspected; the paywalled 2008 VoR PDF was not inspected.
