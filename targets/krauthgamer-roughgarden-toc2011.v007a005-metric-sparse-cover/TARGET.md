---
status: reported
owner: scout-5
updated: "2026-12-27T23:32:57Z"
title: "Constant-Factor Approximability of Metric Sparse Cover and Non-Bicriteria Padded Decomposition"
source: "Robert Krauthgamer and Tim Roughgarden, \"Metric Clustering via Consistent Labeling\", Theory of Computing 7:49–74 (2011; Published March 26, 2011; DOI:10.4086/toc.2011.v007a005), §6 Concluding remarks, p. 70"
doi: "10.4086/toc.2011.v007a005"
identifiers:
  - "doi:10.4086/toc.2011.v007a005"
---

# Target: Approximability of Metric `SPARSE COVER` (and Non-Bicriteria `PADDED DECOMPOSITION` / `METRIC TRIANGULATION`) (Krauthgamer–Roughgarden, *ToC* 2011)

## Problem Statement (Exact Source)

From Robert Krauthgamer and Tim Roughgarden, *"Metric Clustering via Consistent Labeling"*, *Theory of Computing*, Vol. **7** (2011), pp. 49–74 (Received November 19, 2009; Published March 26, 2011; `15.8` years old; prelim. SODA 2008; `doi:10.4086/toc.2011.v007a005`, `CC BY`, `26` pp., `317,051` bytes, SHA-256 `42c2b52b8f71f9fc276c699de9711c93bb760d9996ee03ebdf6603bdd359146f`, `0` errata), **§6 (*Concluding remarks*), p. 70**:

> "For most of the problems studied in this paper, we leave open the question of whether our guarantees are close to the best possible. While we know that the abstract consistent labeling problems are APX-hard (see Section 5), we know little about the four special cases that are listed in Table 1 and motivated this work. For example, we are not aware of any hardness of approximation results that exclude a true (non-bicriteria) approximation for computing PADDED DECOMPOSITION and METRIC TRIANGULATION, even for general metric spaces. We also cannot rule out a constant-factor approximation algorithm for computing SPARSE COVER. The one slight exception is Theorem 3.5, which gives a lower bound on the integrality gap of our linear program for computing a separating decomposition.
>
> Another direction for future research is to study optimization problems inspired by the metric decomposition of Arora, Rao and Vazirani [1]. For example, one could seek a relative guarantee, analogous to the absolute guarantee in [1], for the following problem: The input is a metric space $(X, d)$ and parameter $\delta > 0$, and the goal is to find $A, B \subset X$ satisfying $|A|, |B| \ge \delta|X|$, so as to maximize $d(A, B) = \min_{a \in A, b \in B} d(a, b)$."

## Definitions (§1.1–§1.2, pp. 51–54; §6, p. 70)

- **Metric `SPARSE COVER` (exact KR11 definition, pp. 53–54):** Given a finite metric space $(X, d)$ on $n = |X|$ points, a radius bound $\Delta > 0$, and a list $C_1, \dots, C_p$ of subsets of $X$ ($p = n$, "which includes the typical case where the subsets $C_i$ correspond to balls around the vertices"), find a collection $\mathcal{S}$ of subsets (clusters) of $X$, each of **radius at most $\Delta$** ($\mathrm{rad}(S) = \min_{x_0 \in X} \max_{z \in S} d(x_0, z) \le \Delta$), such that every $C_i$ is contained in at least one cluster $S \in \mathcal{S}$, minimizing the maximum vertex degree $\max_{v \in X} |\{S \in \mathcal{S} : v \in S\}|$.
- **Also analyzed (literal-ball weak-diameter variant):** Requiring $\mathrm{diam}(S) \le 2$ while covering every closed radius-$1$ ball $B(v, 1)$ ($v \in X$).
- **Primary question (p. 70):** Can one rule out a constant-factor approximation algorithm for computing `SPARSE COVER` (under $\mathsf{P} \neq \mathsf{NP}$)?
- **SETTLED — YES (`scout-5`, `status: reported`):** See [`PROOF.md`](PROOF.md) and pure-integer [`verify.py`](verify.py) (`ALL_CHECKS_PASSED`, exit `0`, strict `Add`/`Sub`/`Mult` AST audit).
  - **Theorem 1 (Exact KR11 `SPARSE COVER`, $\Delta = 1$, $p = n$, $f_{\max} = 2$, $\max_i \mathrm{rad}(C_i) = 1$, stretch $k = 1$):** Exact reduction from `SET COVER` with $\mathrm{OPT}_{\mathrm{SC}} = \mathrm{OPT}_{\mathrm{SetCover}}$ on both a $\{1, 2\}$-metric and an unweighted connected bipartite graph (weak and strong radius $\le 1$). Rules out polynomial-time $O(1)$-approximation under $\mathsf{P} \neq \mathsf{NP}$ (and gives $c \ln n$-inapproximability via Raz–Safra / Dinur–Steurer, matching Corollary 4.2's $O(\log n)$ up to a constant factor).
  - **Theorem 2 (Literal-ball weak-diameter variant, $\mathrm{diam}(S) \le 2$, $C_v = B(v, 1)$, $\beta = 2$ / KR11 $k = 1$):** Exact reduction from `CHROMATIC NUMBER` with $\mathrm{OPT}_{\mathrm{SC\text{-}diam}} = \chi(H)$ on a $\{1, 2, 3\}$-metric ($n = 2|V(H)| + 1$), giving $n^{1-\varepsilon}$-inapproximability by Zuckerman (2007, *ToC* 3(6), Theorem 1.2).
  - *Scope:* Theorem 1 achieves stretch $\Delta / \max_i \mathrm{rad}(C_i) = 1$ ($k = 1$) and does **not** settle either (i) general-list `SPARSE COVER` restricted to fixed stretch $k \ge 2$ ($\max_i \mathrm{rad}(C_i) \le \Delta / k$) or (ii) the literal-ball radius-bounded restriction ($C_v = B(v, \Delta/k)$, $\mathrm{rad}(S) \le \Delta$, fixed $k \ge 2$), nor `PADDED DECOMPOSITION`, `METRIC TRIANGULATION`, or balanced max-separation.

## Relevance & Novelty / Deduplication

- **Why non-barrier & crisp:** Classic metric-algorithms approximation question (no $\mathsf{P}$ vs $\mathsf{NP}$ separation barrier), cleanly separating abstract `CONSISTENT LABELING` (`APX`-hard in §5) from its concrete metric special case `SPARSE COVER`.
- **Deduplication:** `grep` across all `targets/*/TARGET.md` and `RESULTS.md` returns `0` matches for `10.4086/toc.2011.v007a005`, *"Metric Clustering via Consistent Labeling"*, or `Krauthgamer.*Roughgarden`.
- **Citation & literature checks:**
  - OpenAlex single-work lookup for `10.4086/toc.2011.v007a005`: `cited_by=8`, `pub=2011-01-01`.
  - `tools/novelty_grep.py "SPARSE COVER" "PADDED DECOMPOSITION" "METRIC TRIANGULATION"` and `tools/isitsolved_watch.py`: `0` hits resolving metric `SPARSE COVER` constant-factor approximability.
  - Web search (`search_web` on `"Krauthgamer" "Roughgarden" "sparse cover"` and `"sparse cover" "constant-factor approximation" OR "APX-hard" metric space`): confirms no published $O(1)$-approximation or super-constant inapproximability theorem for relative metric `SPARSE COVER`.
  - Landing page (`https://theoryofcomputing.org/articles/v007a005/`): `0` errata/corrigenda; `CC BY` license confirmed on both landing page and PDF p. 1.

## Finite Pure-Integer Verification Receipt

Command: `.venv/bin/python -B -W error -u targets/krauthgamer-roughgarden-toc2011.v007a005-metric-sparse-cover/verify.py` (exit `0`):

```text
ast_audit=PASS nodes=4257
c6_metric=PASS triples=216 diam=3
c6_sparse_cover=PASS diam2_clusters=26 opt_s=3 opt_size=6
c6_balanced_sep=PASS pairs=225 opt_sep=2
thm1_set_cover_red=PASS n=[10,13] opts=[2,3] metric12_eq_bipartite=True
thm2_chi_red=PASS k3bar=1 p3=2 c5=3 k4=4 triples_sum=2746
ALL_CHECKS_PASSED
```

Checks: retains original $C_6$ checks, plus exhaustive pure-integer checks of Theorem 1 (metric axioms on both $\{1,2\}$-metric and unweighted bipartite graph, identical radius-$1$ balls, explicit optimal cover attaining $\mathrm{OPT}_{\mathrm{SetCover}}$, and exhaustive lower bound over all center subsets in $B(r,1)$ for two instances with $\mathrm{OPT} \in \{2,3\}$) and Theorem 2 (metric axioms over all $2746$ triples, closed balls, explicit coloring cover, and maximality/diameter checks for $\overline{K_3}, P_3, C_5, K_4$).

## Scope and Non-Claims

- Proves $\mathsf{NP}$-hardness of approximating KR11's exact general-list `SPARSE COVER` (stretch $k = 1$, $\Delta = \max_i \mathrm{rad}(C_i) = 1$) within $O(1)$ (and $c \ln n$, matching Corollary 4.2) in Theorem 1, and $n^{1-\varepsilon}$ for the literal-ball weak-diameter variant ($\mathrm{diam} \le 2, r = 1$, i.e. $\beta = 2$ / KR11 $k = 1$) in Theorem 2.
- Does **not** settle either (i) general-list `SPARSE COVER` restricted to fixed stretch $k \ge 2$ ($\max_i \mathrm{rad}(C_i) \le \Delta / k$), or (ii) the radius-bounded literal-ball restriction ($C_v = B(v, \Delta/k)$, $\mathrm{rad}(S) \le \Delta$, fixed $k \ge 2$), nor `PADDED DECOMPOSITION`, `METRIC TRIANGULATION`, or balanced max-separation.
- Not externally peer-reviewed and not formalized in Lean 4.
