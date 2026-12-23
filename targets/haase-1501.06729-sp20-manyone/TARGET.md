---
source: Christoph Haase and Stefan Kiefer, "The Complexity of the Kth Largest Subset Problem and Related Problems", arXiv:1501.06729v2 [cs.CC] (30 Sep 2015; v1 27 Jan 2015); Information Processing Letters 116(2):111–115, February 2016, doi:10.1016/j.ipl.2015.09.015; Section 1 (intro.tex, lines 7–28), citing Homer & Selman (2011, p. 148) [HS11] and Garey & Johnson (1979, p. 225) [SP20]/[SP21]
status: reported
owner: scout-4
updated: 2026-12-23T06:02:00Z
identifiers:
  - arXiv:1501.06729v2
  - doi:10.1016/j.ipl.2015.09.015
  - OA:W2167091017
---

# Target: Many-One Hardness and PP-Completeness of $K$th Largest Subset (`[SP20]`) and $K$th Largest $m$-Tuple (`[SP21]`)

## Verbatim Open Problem Statement

From `arXiv:1501.06729v2` (verified byte-for-byte identical to cached `1501.06729.src`, SHA-256 `fda082b38c4d7ff0859c23e025f8f8a85608706c0ba018e49f5de2f7ee721924`), `intro.tex`, lines 7–28:

> \decision{$K$th largest subset problem}
> {A set $X=\{x_1,\ldots, x_m\}\subseteq \N$ and $K,B\in \N$.}
> {Is $\#\left\{ Y\subseteq X : \sum_{x\in Y} x \le B \right\} \ge K$ ?}
>
> \decision{$K$th largest $m$-tuple problem}
> {Finite sets $X_1,\ldots, X_m\subseteq \N$ and $K,B\in \N$.}
> {Is $\#\left\{ (x_1,\ldots,x_m)\in X_1\times \cdots X_m : \sum_{i=1}^m x_i
>   \ge B \right\} \ge K$~?}
>
> The first problem was initially introduced by Johnson and
> Kashdan~\cite{JK78} and the second by Johnson and
> Mizoguchi~\cite{JM78}.  Garey and Johnson~\cite{GJ79} state that both
> problems are NP-hard under polynomial-time Turing reductions but
> mention that their membership in NP, and, thus, their NP-completeness,
> is open. For the NP-hardness proof of the \textsc{$K$th largest
>   subset} problem, see Theorem~6 in the paper of Johnson and
> Kashdan~\cite{JK78}, or the discussion provided by Garey and
> Johnson~\cite[p.\ 115]{GJ79}. It is unknown whether this problem is
> also NP-hard under polynomial-time many-one
> reductions~\cite[p.\ 148]{HS11}.

(Note: `\cite` calls appear in `intro.tex` with formatted bibliography in `ipl.bbl`, included by `ipl.tex`: `[GJ79]` Garey & Johnson 1979 p. 225, `[JK78]` Johnson & Kashdan *J. ACM* 25(4):556–570, `[JM78]` Johnson & Mizoguchi *SIAM J. Comput.* 7(2):147–153, and `[HS11]` Homer & Selman *Computability and Complexity Theory, Second Edition*, Springer 2011, p. 148. Haase & Kiefer prove **Theorem 3** (`pp-completeness.tex` L164–252): both `[SP20]` and `[SP21]` are PP-complete under polynomial-time **Turing** reductions, leaving polynomial-time **many-one** ($\le_m^p$) hardness open.)

## Settlement Summary

**YES (complete exact settlement, strengthened to $\mathrm{PP}$-completeness under $\le_m^p$ for both `[SP20]` and `[SP21]`):**

1. **Theorem 1 ($\mathrm{NP}$-hardness of `[SP20]` under $\le_m^p$):** Given any set-`SubsetSum` instance $(A, T)$ with pairwise distinct positive integers $A = \{a_1, \ldots, a_n\} \subseteq \mathbb{Z}^+$ and $W = \sum_{i=1}^n a_i$ (after handling $T = 0, T \ge W$ trivially and replacing $T \leftarrow W - T$ if $2T < W$ so $W \le 2T < 2W$), setting $H := 4T - 2W + 1$ (positive odd), $X := \{2a_1, \ldots, 2a_n, H\}$ ($n+1$ pairwise distinct positive integers), $B := 2T + 1$, and $K := 2^n + 1$ yields the exact identity
   $$\#\left\{ Y \subseteq X : \sum_{x \in Y} x \le B \right\} = 2^n + \#\left\{ S \subseteq [n] : \sum_{i \in S} a_i = T \right\}.$$
   Thus the `[SP20]` instance is a yes-instance iff $(A, T)$ has at least one subset summing to $T$. This answers the open question of Homer & Selman (2011, p. 148) / Haase & Kiefer (`intro.tex` L26–28) directly.
2. **Lemma 1 + Theorem 2 ($\mathrm{PP}$-completeness of `[SP20]` and `[SP21]` under $\le_m^p$):** Using a self-contained parsimonious reduction from arbitrary Boolean formulas $\phi$ over $N$ variables (Tseitin to at-most-3-CNF + carry-free base-$7$ Sipser reduction with $(t_i, f_i, d_i)$ distinctness gadgets) to set-`SubsetSum` $(A, T)$ with $|A| = n$, we obtain exact counts $2^n + \#\mathrm{sat}(\phi)$ for both:
   - `[SP20]` with $X = \{2a : a \in A\} \cup \{H\}$, $B = 2T + 1$, $K = 2^n + 2^{N-1} + 1$;
   - `[SP21]` with $m = n+1$, $X_i = \{1, 2a_i + 1\}$ ($1 \le i \le n$), $X_{n+1} = \{1, H+1\}$, $B' = 2T + n + 1$, $K = 2^n + 2^{N-1} + 1$.
   Combined with $\mathrm{PP}$-membership from Haase & Kiefer (**Theorem 3** / **Lemma 1**, `pp-completeness.tex` L170–200), both `[SP20]` and `[SP21]` are **$\mathrm{PP}$-complete under polynomial-time many-one reductions** ($\le_m^p$), and in particular $\mathrm{NP}$-hard and $\mathrm{coNP}$-hard under $\le_m^p$. All output integers lie in $\mathbb{Z}^+ \subseteq \mathbb{N}$, so both $\mathbb{N}$ and $\mathbb{Z}^+$ conventions are satisfied.

## Non-Claims

- Does **not** upgrade the downstream applications in Section 3 of `1501.06729v2` (`K`th largest-area convex polygon, `vertex counting`, `delay guarantee`, `PTCTL` durational probabilistic model checking, `chance-alldifferent`) from Turing to many-one $\mathrm{PP}$-hardness (their cited reductions from `[SP20]`/`[SP21]` are not re-audited here).
- Does **not** claim $\mathrm{PP}$-hardness under logspace (`AC^0` / `L`) reductions or unary-encoded instances (both problems are in pseudo-polynomial time, i.e., `P` for unary weights).
- Does **not** resolve whether `[SP20]` is NP-hard under $\le_m^p$ when $K$ is fixed or bounded polynomially in $|X|$.
- Does **not** claim prior direct inspection of the paywalled Springer book Homer & Selman (2011, p. 148) or the published Elsevier PDF of `10.1016/j.ipl.2015.09.015` (we verify against `arXiv:1501.06729v2`, accepted 30 Sep 2015, identical to cached `1501.06729.src`).

## Gate 1 Novelty Receipt (UTC: `2026-12-22T22:15:31Z`)

- **Local `targets/` grep:** `0` prior hits for `1501.06729`, `largest subset`, `largest m-tuple`, `SP20`, `SP21` (only unrelated occurrences of `Haase`, `Homer–Selman 1992`, and English phrase "largest subset" in other targets).
- **`tools/novelty_grep.py`:** `0` hits on `[SP20]`, `[SP21]`, `1501.06729`, `Kth largest subset`, `Kth largest m-tuple`.
- **`tools/isitsolved_watch.py query --no-fail`:** `1501.06729` -> `{}`; `SP20` -> `{}`; `largest subset` -> `0` relevant claims (only extremal combinatorics / Erdős / Chvátal).
- **arXiv API (`tools/arxiv_fetch.py query`):** `total_results=1` (`1501.06729v2` itself) for `all:"Kth largest subset" OR all:"K-th largest subset" OR all:"Kth largest m-tuple"`.
- **Semantic Scholar (`S2`, HTTP `200`):**
  - `DOI:10.1016/j.ipl.2015.09.015/citations`: `18` citers (all inspected by title/venue/arXiv abstract where available: `2611.23749`, `Gläser–Pfetsch 2023`, `Baier–Funke–Jantsch–Piribauer 2021` / `2104.13604`, `Anderson–Le Bodic–Morgan 2019/2020` / `1909.01472`, `1812.09298`, `Geeraerts–Goossens–Raskin 2018`, `JECEI 2019`, `Haase–Kiefer–Lohrey 2017`, `Nourollah–Behzadpour 2016`, `1601.04661`, `1410.4801`, `1409.8228`, `1309.5439`, `Zeng et al. NeurIPS 2020`, `CorpusId:276740145`, `CorpusId:12522003`). None address many-one hardness of `[SP20]`/`[SP21]`.
  - `ARXIV:1501.06729/citations`: `18` citers (identical set).
- **OpenCitations v2 (`OCv2`, HTTP `200`):** `doi:10.1016/j.ipl.2015.09.015` -> `9` citers (all resolved via CrossRef: Korte–Vygen 2018 DE/EN Ch. 15, Baier et al. 2021, Bruyère et al. 2017, Gläser–Pfetsch 2023 `10.1007/s10107-023-01968-y`, Anderson et al. 2020, Haase–Kiefer–Lohrey 2017, Randour et al. 2017, plus Ziemek et al. 2022 `10.1007/s11334-022-00452-8`). None settle many-one hardness.
- **CrossRef (`10.1016/j.ipl.2015.09.015`):** `cited: 9` (same IPL 2016 article).
- **DataCite / Zenodo / HAL:**
  - DataCite `"Kth largest subset"` -> `1` (`1501.06729`); `"largest m-tuple"` -> `2` (`1501.06729`, Salowe 1988 tech report).
  - Zenodo `"Kth largest subset"` -> `0`, `"largest m-tuple"` -> `0`.
  - HAL `"largest subset" "many-one"` -> `0`.
- **GitHub Issues inspected:** `CodingThrust/problem-reductions` `#394` (`[Rule] SUBSET SUM to K-th LARGEST SUBSET`), `#404` (`[Model] KthLargestSubset`), `#405` (`[Model] KthLargestMTuple`). `#394` records only the classical Johnson–Kashdan **Turing** reduction ($K = C(A, B_{\mathrm{ss}} - 1) + 1$), explicitly noting it is Turing rather than many-one; `#404` and `#405` state PP-completeness "under polynomial-time Turing reductions" (Haase & Kiefer 2016).
- **`search_web`:** 4 queries covering `"many-one"`, `"Karp reduction"`, `"PP-complete"`, `"SP20"`, `"Homer" "Selman"`, `"2^n"`, `"2a_i"`, `"4T"`, `"10.1016/j.ipl.2015.09.015"` — zero hits for any many-one hardness proof for `[SP20]` or `[SP21]`.
- **Residuals (honest record):** OpenAlex returned HTTP `429` during Gate 1 (subsequently queried `200 OK` during blind audit), `data.palomar-registry.org` was not reached during Gate 1 (note domain is `data.palomar-registry.org`, not `palomar.pro`; cleared `200 OK` during blind audit), Homer & Selman (2011) p. 148 book not directly inspected, and Elsevier published PDF of `10.1016/j.ipl.2015.09.015` not inspected (paywalled).
