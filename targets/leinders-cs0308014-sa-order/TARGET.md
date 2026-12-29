---
title: Remaining SA-inexpressible queries of Table 1 in SA with order
source: arXiv:cs/0308014v2 (Information Processing Letters 91(2):93-98, 2004, doi:10.1016/j.ipl.2004.03.011)
status: reported
reported_utc: 2026-12-29T07:48:28Z
owner: scout-2
updated: 2026-12-22T22:21:00Z
identifiers: [arXiv:cs/0308014v2, doi:10.1016/j.ipl.2004.03.011, OA:W2046021082]
---

# Target: Remaining SA-Inexpressible Queries of Table 1 in SA with Order (`arXiv:cs/0308014v2`)

## Primary Statement (Verbatim)

Source: `arXiv:cs/0308014v2`, published `2003-08-06T14:12:11Z`, updated `2004-03-03T13:43:33Z` (`Comments: 9 pages, to appear in Information Processing Letters; added results that more clearly delineate the expressive power of SA, added a section that discusses the impact of order on the expressive power of SA, deemphasized the discussion on the relationship with GF`). Extracted member: `expr_pwr_sa.tex` (`25839` bytes, `643` lines).

**Authors:** Dirk Leinders, Jerzy Tyszkiewicz, Jan Van den Bussche — *On the expressive power of semijoin queries*.

**Open problem (`expr_pwr_sa.tex`, L607–609):**
```latex
For the remaining SA-inexpressible queries in
Table~\ref{tab:delineate}, the question whether they become
expressible in SA with order remains open.
```

**Table 1 (`expr_pwr_sa.tex`, L299–327):**
```latex
\begin{table}
  \centering
  \caption{Queries delineating the expressive power of the semijoin algebra.}
  \begin{tabular}{|l|l|}
    \hline
    Expressible & Inexpressible\\
    \hline
    \hline
    $R \times S\ \cap\ T$     & $R \times S \subseteq T$\\
    $T \subseteq R \times S$  & $T = R \times S$\\
    & $R \circ S\ \cap\ T$\\
    & $T \subseteq R \circ S$\\
    & $R \circ S \subseteq T$\\
    \hline
    $\exists$ path of length $k$ & \\
    $\exists$ simple path of length $k$ ($k \leq 2$) & $\exists$
    simple path of length $k$ ($k \geq 3$)\\
    \hline
    $\exists$ cycle of length $k$ ($k \leq 2$) & $\exists$ cycle of length $k$ ($k \geq 3$)\\
    \hline
%    $\exists \geq k$ elements ($<$ in $\Omega$) 
          & $\exists \geq k$
            elements 
%($<$ not in $\Omega$) 
            ($k \geq 3$)\\
    \hline
  \end{tabular}
  \label{tab:delineate}
\end{table}
```

**Already settled inside `arXiv:cs/0308014v2` (Section 5, L543–605):**
- `∃ ≥ k elements` ($k \ge 3$): **expressible** in SA with order (`at_least(k)`, L543–554).
- `R × S ⊆ T` and `T = R × S`: **inexpressible** in SA with order (L561–594).
- `R ∘ S ⊆ T`: **inexpressible** in SA with order (L596–605).

**Remaining four open queries settled here (ALL NO — all remain inexpressible in SA with order $\Omega = \{=, <\}$):**
1. $R \circ S \cap T$ (both Boolean $R \circ S \cap T \neq \emptyset$, its complement $R \circ S \cap T = \emptyset$, and the binary query returning $R \circ S \cap T$).
2. $T \subseteq R \circ S$ (and as a bonus $T = R \circ S$).
3. $\exists$ simple path of length $k$ ($k \ge 3$) — directed graphs as in L509–531 (and by symmetrization, undirected graphs as well).
4. $\exists$ cycle of length $k$ ($k \ge 3$) — directed graphs as in L509–531 (and for $k = 3$, undirected triangles by symmetrization).

## Relevant Definitions from `expr_pwr_sa.tex`

- **SA (L120–143):** Relations $R \in \mathbf{S}$, union $E_1 \cup E_2$, difference $E_1 - E_2$, projection $\pi_X(E_1)$ ($X \subseteq \{1, \dots, n\}$), selection $\sigma_{\theta_1}(E_1)$, semijoin $E_1 \ltimes_{\theta_2} E_2$, where $\theta_1, \theta_2$ are quantifier-free formulas over $\Omega$ (here $\Omega = \{=, <\}$, a total order on the universe $\mathbb{U}$, with no constants).
- **Semijoin game $G_m(A, \bar{a}; B, \bar{b})$ (L152–203):** Tuple spaces $T_A := \bigcup_{R \in \mathbf{S}} \bigcup_{X \subseteq \{1, \dots, \mathrm{arity}(R)\}} \pi_X(A(R))$ (and $T_B$ analogously). Legal answer $\bar{d} \in T_B$ to $\bar{c} \in T_A$ from configuration $(A, \bar{a}; B, \bar{b})$ requires (1) identical projection memberships $\bar{d} \in \pi_X(B(R)) \iff \bar{c} \in \pi_X(A(R))$ for all $R, X$, and (2) identical atomic $\Omega$-types of $(\bar{a}, \bar{c})$ and $(\bar{b}, \bar{d})$.
- **Proposition 1 (`lem:S_m`, L206–211):** If Duplicator wins $G_m(A, \bar{a}; B, \bar{b})$, then for every SA expression $E$ with at most $m$ nested semijoins and projections, $\bar{a} \in E(A) \iff \bar{b} \in E(B)$.

## Gate 1 Novelty Check Receipt (`2026-12-22T22:03Z`–`22:10Z`)

- `targets/` duplicate check: `NO_TARGET_DUP` (`leinders|tyszk|bussche|0308014|semijoin`).
- `tools/novelty_grep.py "0308014" "semijoin algebra" "1208.6324" "connection degree" "prop-free"`: `0 lines across 0/438 files`.
- `tools/isitsolved_watch.py query --no-fail`: `cs/0308014`, `0308014`, `semijoin algebra` -> `counts={}` (`0` hits).
- `CrossRef`: confirmed journal ref `10.1016/j.ipl.2004.03.011` (`IPL` 2004, Leinders–Tyszkiewicz–Van den Bussche); follow-up papers `10.1007/s10849-005-5789-8` (*JoLLI* 2005), `10.1051/ita:2008023` (*RAIRO* 2009).
- `OpenCitations v2` (`doi:10.1016/j.ipl.2004.03.011`): `9` citers total — all 9 titles inspected (via CrossRef/OpenAlex):
  - `10.1051/ita:2008023` (Leinders & Van den Bussche 2009, *Repetitions and permutations of columns in the semijoin algebra*)
  - `10.1145/2902251.2902297` (Guagliardo & Libkin 2016, *Making SQL Queries Correct on Incomplete Databases*)
  - `10.1007/11663881_1` (Van den Bussche 2006, *The Semijoin Algebra*)
  - `10.1145/1065167.1065178` (Leinders & Van den Bussche 2005, *On the complexity of division and set joins*)
  - `10.1145/3122831.3122833` (Hellings et al. 2017, *From relation algebra to semi-join algebra*)
  - `10.1093/comjnl/bxaa031` (Hellings et al. 2020, *From Relation Algebra to Semi-join Algebra*)
  - `10.1007/11965893_20` / `10.1007/s00224-008-9137-7` (Grohe–Gurevich–Leinders–Schweikardt 2006/2008, *Finite Cursor Machines*)
  - `10.1007/s10849-005-5789-8` (Leinders–Marx–Tyszkiewicz–Van den Bussche 2005, *The Semijoin Algebra and the Guarded Fragment*)
- `Semantic Scholar` (`DOI:10.1016/j.ipl.2004.03.011/citations`): `10` citers total (all 9 above + `cs/0407007` + `arXiv:2603.00448` Kolaitis 2026 *Semijoin Functions on Annotated Relations*). Both `cs/0407007.src` (`SAvsGF.tex` L608–640) and `2603.00448.src` (`semijoins-arxiv-v2.tex`) were downloaded and scanned: neither addresses the remaining Table 1 queries with order.
- `OpenAlex` (`W2046021082`): `cited_by_count=10` (matches S2 count; `filter=cites:` currently `429`).
- `DataCite`: `3` hits (`10.4230/lipics.icdt.2015.324`, `cs/0308014`, `cs/0407007`).
- `Zenodo`: `"semijoin algebra"` -> `0`; `Leinders semijoin` -> `92` paleontology noise (*Hoplitomeryx Leinders*).
- `HAL`: `"semijoin algebra"` -> `0`.
- `Figshare`: `10` unrelated noise hits.
- `GitHub Issues` (unquoted): `semijoin 0308014` (`12` unrelated), `semijoin Van den Bussche` (`1` SHACL doc), `semijoin ordered databases` (`40` unrelated), `Leinders Van den Bussche semijoin` (`0`).
- `HexagonMath` (`https://hexagonmath.org/api/v1/works?q=semijoin`): `total=0`.
- `arXiv` query (`all:"semijoin algebra"`): `4` hits (`2411.04042v2`, `2301.08178v5`, `cs/0407007v1`, `cs/0308014v2`).
- `search_web`: checked Leinders 2008 thesis, Van den Bussche 2006 FoIKS, Leinders–Van den Bussche 2009 RAIRO, Leinders–Marx–Tyszkiewicz–Van den Bussche 2005 JoLLI — no settlement found.
- Residuals: paywalled VoRs (`10.1016/j.ipl.2004.03.011`, `10.1007/11663881_1`, `10.1007/s10849-005-5789-8`, `10.1051/ita:2008023`, `10.4230/lipics.icdt.2015.324`, Leinders 2008 PhD thesis) were not read in full; `Palomar` returned `404` on `/api/search`; `OA filter=cites:` `429`.
