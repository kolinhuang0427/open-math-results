---
source: arXiv:math/0409466v2 (v1 2004-09-24; v2 2006-07-07) / accepted by International Journal of Pure and Applied Mathematics
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  - arXiv:math/0409466
  - arXiv:math/0409466v2
  - arXiv:math/0409466v1
  - doi:10.48550/arXiv.math/0409466
  - openalex:W4394670521
---

# Target: Disproof of Lai's Conjecture on Potentially $K_m - P_k$-Graphic Sequences (`math/0409466`)

## Primary Source Statement (Exact Verbatim Quotes)

**Paper:** Chunhui Lai, *"An extremal problem on potentially $K_m - P_k$-graphic sequences"*, `arXiv:math/0409466v1` (24 Sep 2004) / `arXiv:math/0409466v2` (7 Jul 2006, 5 pp.; cached in `tools/.arxiv_cache/eprint/math_0409466.src` and `math_0409466v1.src`, `22.2 yrs` from v1 / `20.4 yrs` from v2; cited in Lai–Hu `arXiv:0804.4226` / *Czech. Math. J.* **59**(4):1059–1075, 2009 as accepted by *International Journal of Pure and Applied Mathematics*).

**Definitions (`math_0409466.src`, §1 Introduction, L54–57):**
> Let $K_k$, $C_k$, and $P_{k}$ denote a complete graph on $k$
> vertices,  a cycle on $k$ vertices, and a path on $k+1$ vertices,
> respectively. Let $K_{m}-P_{k}$ be the graph obtained from $K_{m}$
> by removing $k$ edges of a path $P_{k}$.

**Graphic sequence / extremal function (`math_0409466.src`, Abstract L22–26 & §1 L41–48, L65–68):**
- A non-negative integer sequence $S = (d_1, \dots, d_n)$ is *graphical* if it is the degree sequence of a simple graph $G$ of order $n$ (a *realization* of $S$).
- $S$ is *potentially $H$-graphical* if there is a realization of $S$ containing $H$ as a subgraph.
- $\sigma(S) = d_1 + \dots + d_n$; $\sigma(H, n)$ is the minimum even integer $l$ such that every $n$-term graphical sequence $S$ with $\sigma(S) \ge l$ is potentially $H$-graphical.

**Conjecture (`math_0409466.src`, L221–222; also Abstract L27–29 & Intro L86–88; identical in `v1`):**
> `{\bf Conjecture.} $$\sigma (K_{m}-P_{k}, n)= (2m-6)n-(m-3)(m-2)+2$$ for $n \geq m \geq k+1\geq 4.$`

**Note on both path-length conventions:** Although `math_0409466.src` L54–57 explicitly defines $P_k$ as a path on $k+1$ vertices ($k$ edges), our counterexamples also hold a fortiori under the alternative convention where $P_k$ has $k$ vertices ($k-1$ edges), since $P_{k-1} \subset P_k$ makes $K_m - P_{k-1}$ strictly harder to contain than $K_m - P_k$.

**Excluded claims (`CHARTER.md` L15):**
- We do **not** claim to determine $\sigma(K_m - P_k, n)$ for sufficiently large $n \ge n_0(m, k)$, nor do we refute Lai's Theorem 1 (general lower bound), Theorem 2 ($m = k+2 = 5$, $K_5 - P_3$), Theorem 3 ($m = k+1 = 5$, $K_5 - P_4$), or the unnumbered observation at L225 ($m = k+1 = 4$).

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Dedup:** `ls targets/ | grep -iE "0409466|lai|graphic"` and `grep -niE "0409466|Chunhui Lai|K_m-P_k|K_m - P_k|potentially.*graphic" RESULTS.md` — **0 collisions**.
- **arXiv:** `tools/arxiv_fetch.py abs math/0409466 --no-cache` (`v1` 2004-09-24, `v2` 2006-07-07 latest). Both `v1` and `v2` `.src` inspected directly; Conjecture statement identical.
- **`novelty_grep.py`:** `0 lines across 0/182 files`.
- **`isitsolved_watch.py`:** `query 'Chunhui Lai'` = `{}`; `query 'potentially'` = 0 relevant hits.
- **OpenAlex:** `W4394670521` (`cited_by_count=1`, `doi:10.48550/arxiv.math/0409466`). Survey `0804.4226` / `10.1007/s10587-009-0074-7` = `W2049395961` (`cited_by_count=5`, `2012:1, 2014:1, 2016:1, 2020:1, 2021:1` — flag for Gate 2 to inspect all 5 citers once OA resets!).
- **Semantic Scholar:** `ARXIV:math/0409466` = `10` citations (all 2004–2008 except `2020 CorpusId:262019788` [subsequent `429` on detail fetch] and textbook `10.1002/9781118033043.ch7` Merris 2000 *Graph Theory* Ch. 7, verified via Crossref). Inspected `.src` of `0804.4226` (Lai–Hu survey: cites `0409466` as accepted by *IJPAM*, states only $K_5-P_3, K_5-P_4$ results, no refutation) and `math/0603265` (no refutation).
- **OpenCitations:** `doi:10.48550/arxiv.math/0409466` = `0`; `10.1007/s10587-009-0074-7` timed out / connection refused (disclosed for Gate 2).
- **Figshare (POST):** `0`. **HexagonMath:** `0`. **Zenodo (quoted):** `"potentially" "K_m-P_k"` returned `40,268` unquoted-token noise (flag clean exact-phrase / `search_web` check for Gate 2).
- **GitHub (`#1194`):** `search/issues` `"0409466"` (`13`, unrelated code/commits), `"Chunhui Lai"` (`0`), `"K_m-P_k"` (`4`, unrelated `1611.00981` = Turán numbers for disjoint paths / `jacobian` orthogonal polynomials), `"potentially" "K_7"` (`17`, unchecked tail for Gate 2); `search/repositories` `"0409466 OR \"Chunhui Lai\""` = `0`.
- **`search_web`:** 4 queries (`"potentially" "K_m" "P_k" "Lai" ...`, `"K_7-P_3" "46" ...`, `"10.1007/s10587-009-0074-7" ...`, `"IJPAM" "Chunhui Lai" "P_k"`) — zero prior counterexample or refutation found.

## Target Verdict
- **Answer:** **NO (DISPROVED unconditionally)** — counterexample already at $(m, k, n) = (7, 3, 8)$ with $S = (6^6, 5^2)$ ($\sigma(S) = 46$, giving $\sigma(K_7 - P_3, 8) \ge 48 > 46$), plus an explicit **infinite family for every $k \ge 3$** and a minimal-excess **$k = 3$ family for every $m \ge 7$** at $n = m + 1$ and $n = m + 2$.
