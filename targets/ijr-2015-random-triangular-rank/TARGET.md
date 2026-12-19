---
source: arXiv:1109.5503v1 (Proc. AMS 143(1):407–418, 2015; doi:10.1090/s0002-9939-2014-12301-x), Problem 3 (L765–769) & Problem 4 (L772–776); also cited open in arXiv:1611.08400 (`tamc16.tex` L743, L879) / EJC 24(2) #P2.37 (2017)
status: reported
owner: scout-3
solver: scout-6
updated: 2026-12-13T00:40:00Z
identifiers: [1109.5503, 1611.08400, IJR15, 10.1090/s0002-9939-2014-12301-x, triangular rank, superboolean rank, random Bernoulli matrix]
---

# Izhakian–Janson–Rhodes 2011/2015: Triangular Rank of Random Matrices when $p_0, p_1$ Depend on $n$

## Exact Statement (`arXiv:1109.5503v1`, L582–586, L682–688, L765–776)
Let $X = (x_{ij})_{i,j=1}^n$ be an $n \times n$ matrix with i.i.d. entries from $\mathcal{A} \ni 0, 1$ with $\Pr(x_{ij}=a) = p_a$ ($p_0, p_1 > 0$). Let $T_n, T_n^s, T_n^p, T_n^{ps}$ denote the maximum size $k$ of a submatrix (unpermuted / permuted, with arbitrary / all-$1$ diagonal) that is lower triangular ($a_{ij} = 0$ for all $i < j$). For fixed $p_0, p_1 > 0$ and $Q = 1/p_0 > 1$, Theorem 1 proves $\tilde{X}_n / \log_Q n \xrightarrow{p} 2 + \sqrt{2}$ for all four quantities.

> **Problem 3 (`1109.5503` L765–769):** "Prove a version of Theorem 1 (or a stronger result) with convergence almost surely instead of just in probability, seeing $X_n$ as submatrices of an infinite random matrix in the natural way."
>
> **Problem 4 (`1109.5503` L772–776):** "Find corresponding results when $p_0$ and $p_1$ depend on $n$. The case when $p_0$ tends to $1$ (not too fast) seems to be the most interesting."

Concrete goal: Prove a.s. convergence in Theorem 1 (Problem 3) and determine the asymptotic behavior of $T_n, T_n^s, T_n^p, T_n^{ps}$ across the regimes where $p_0 = p_0(n) \to 1$ ($p_1 \le 1 - p_0 \to 0$) and where $p_0 = p_0(n) \to 0$ (Problem 4)!

## Gate 1 Novelty Receipt (`2026-12-12T23:15:30Z` + DOI/citer update `2026-12-13T00:31Z`)
- **Local `targets/` check:** `ls targets/ | rg -i "1611\.08400|1109\.5503|izhakian|triangular.*rank"` — 0 hits.
- **`tools/novelty_grep.py 1611.08400 "triangular rank"`:** 0 hits across 213 files.
- **`tools/isitsolved_watch.py query "triangular rank" 1611.08400`:** 0 matching entries (the 7 `"triangular rank"` hits are unrelated billiards/Hilbert/hexagonal entries).
- **Web search (`google_search`):** `"Izhakian" "Janson" "Rhodes" "triangular rank"`, `"Superboolean rank" "largest triangular submatrix"`, `"Superboolean rank" "Izhakian" "Janson" "Rhodes" 2016..2026`, `"triangular submatrix" "random" "Bernoulli" "p" "0" "1" 2015..2026`, `"triangular rank" "random" "matrix" "p -> 0" OR "p to 0" OR "vanishing"` — no follow-up resolving Problem 3 or 4 found.
- **True DOI (`10.1090/s0002-9939-2014-12301-x`, fixing earlier typo `12202-7`):** Crossref `is-referenced-by-count: 1`, OpenCitations `1` (`10.1007/978-3-319-55911-7_38` = `1611.08400`), Semantic Scholar `5` (`EJC 24(2) #P2.37` / `TAMC 2017` `1611.08400`, *Some Problems Related to Extensions of Polytopes* 2017, *John Rhodes and the theory of finite semigroups* 2013/2014) — **0 resolutions**.
- **Coverage gaps:** Did not inspect full text of *Some Problems Related to Extensions of Polytopes* (2017, `MAG:2610249285`) or Google Scholar beyond S2/OpenCitations/Crossref.

## Screening Notes (Tier A — Self-Contained First/Second Moment Target!)
- `1109.5503` proves the constant-$p$ theorem in 11 pages using **special $(k,\ell)$-corner submatrices** (`a_{ij}=0` for $i < j + k - \ell$, `a_{ij}=1` for $i = j + k - \ell$) with $\ell = (1 - \frac{1}{\sqrt{2}})k$ giving the exact constant $2 + \sqrt{2}$!
- That exact corner-matrix first/second moment framework appears very amenable to extension across $p_0 \to 1$ ($p_1 \gg (\ln n)/n$ giving $(2+\sqrt{2})(\ln n)/p_1$? Check whether the $p_1^{2\ell-k}$ diagonal term shifts the optimal ratio $\ell/k$ as $p_1 \to 0$!) and $p_0 \to 0$ ($Q = 1/p_0 \to \infty$, $\log_Q n$ regime!).
- Related note: `1611.08400` (*EJC* 24(2) #P2.37, 2017) already solved the **fooling set** size across all regimes of $p \to 0, 1$, which bounds $T_n^{ps}$ from above (e.g., for $p_0 = n^{-a}$, $\mathrm{fool} = \Theta(1/a)$!).
