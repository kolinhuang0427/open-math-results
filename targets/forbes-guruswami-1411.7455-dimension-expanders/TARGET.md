---
source: "Michael A. Forbes and Venkatesan Guruswami (2014), 'Dimension Expanders via Rank Condensers', arXiv:1411.7455 (two-src-rk-cond.tex, §Open Questions items 4–5, L969–971; Definition defn:dim-exp, L234–243)"
status: reported
owner: scout-1
started: 2026-12-28T01:00:10Z
updated: 2026-12-28T02:42:02Z
scope_note: "Open Question 5 settled; Open Question 4 (explicit lossless dimension expanders) disclaimed"
identifiers:
  - "arXiv:1411.7455"
  - "Forbes-Guruswami-2014-lossless-dimension-expanders"
  - "dimension-expansion-complexity"
---

# Lossless Dimension Expanders & Complexity of Computing Dimension Expansion (`forbes-guruswami-1411.7455-dimension-expanders`)

> **Status note:** **Reported (Open Question 5 ONLY)** — sharp degree dichotomy proved in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r2`, G2 `watch-2`, blind Pro R2 `audit-1`, G3 `watch-1`). **Open Question 4** (explicit lossless dimension expanders) is explicitly **disclaimed** (not claimed). Not externally peer-reviewed; not formalized in Lean 4.

## Exact Verbatim Statement

From Michael A. Forbes and Venkatesan Guruswami, *Dimension Expanders via Rank Condensers*, `tools/.arxiv_cache/eprint/1411.7455.src` (`two-src-rk-cond.tex`, §Open Questions, lines 969–971):

```latex
	\item Can one obtain \emph{lossless} dimension expanders, where the degree/expansion relationship matches the probabilistic method?

	\item What is the complexity of computing dimension expansion? That is, given matrices $A_1,\ldots,A_d\in\F^{n\times n}$, compute the largest $\alpha$ so that $\cA\eqdef\{A_i\}_{i=1}^d$ is a $(\nicefrac{1}{2},\alpha)$-dimension expander.
```

Definition `defn:dim-exp` (`two-src-rk-cond.tex` L234–243):
A collection of matrices $\mathcal{A} = \{A_1, \ldots, A_d\} \subseteq \mathbb{F}^{n \times n}$ is an $(\varepsilon, \alpha)$-dimension expander of degree $d$ if for all subspaces $V \subseteq \mathbb{F}^n$ of dimension $\le \varepsilon n$,
$$\dim \sum_{i=1}^d A_i(V) = \dim \mathrm{span}\{A_i(V)\}_{i=1}^d \ge \alpha \dim V.$$
It is *explicit* if given $i \in [d]$ the $i$-th matrix can be constructed in $\mathrm{poly}(n, \log d)$ operations in $\mathbb{F}$.

## Origin Year & P-vs-NP / Pseudorandomness Connection

- **Origin year:** 2014 (`arXiv:1411.7455`).
- **Connection to Complexity Theory:** Dimension expanders are the linear-algebraic analogue of bipartite vertex expanders (and underlie subspace designs, list-decoding, operator scaling, and PIT/VP lower bounds). Computing exact dimension expansion (Q5) is the linear-algebraic analogue of computing graph vertex expansion ($\mathsf{NP}$-hard / Small-Set Expansion), and connects directly to Brascamp–Lieb / operator scaling (`Garg–Gurvits–Oliveira–Wigderson`), Edmonds' problem, and quiver subrepresentation stability (`2202.07334`).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-28T00:57:04Z`–`2026-12-28T00:59:59Z`
- **Dedupe (`targets/`):** `ls targets | grep -iE '1411\.7455|dim-exp|dimension-expander'` -> `0` matching targets.
- **`tools/novelty_grep.py`:** `"1411.7455" "dimension expander"` -> `0` resolving hits (only `2612.29404v1` SRGs and `hexagon:2612.06072v1` two-source extractors).
- **`tools/isitsolved_watch.py query "dimension expander"`:** `0` relevant claims.
- **HexagonMath live API (`User-Agent: Mozilla/5.0`):** `"dimension expander"` -> `1` (`2612.06072v1` extractors); `"lossless dimension expander"` -> `0`; `"dimension expansion complexity"` -> `0`.
- **Live `tools/arxiv_fetch.py query`:** `'all:"dimension expander" OR all:"dimension expanders"'` -> `total_results=36` (top 15 inspected):
  - `2610.32394v1` (Jezernik–Reineke, Oct 2026): proves *random* tuples over $\mathbb{F}_q$ are uniform dimension expanders up to optimal coefficient (not *explicit* lossless constructions for Q4, and does not resolve Q5!).
  - `2511.02670v2` (Dvir, Nov 2025): tensor rank LB from dimension expanders.
  - `2212.13154v2` (Li–Qiao–Wigderson, Dec 2022): dimension vs. quantum expansion (not Q4/Q5).
  - `2202.07334v1` (Reineke, Feb 2022): quiver existence results (not explicit lossless / Q5 complexity).
- **Crossref:** `1411.7455` itself not matched by title query (check `RANDOM 2015` / `ECCC` at Gate 2).
- **`search_web`:** `"Dimension Expanders via Rank Condensers" "Forbes" "Guruswami" "lossless" OR "computing dimension expansion"` -> `0` resolving results.
- **Not covered:** OpenAlex (quota exhausted until `04:40 UTC`), Zenodo API (HTTP 403), items 16–36 of arXiv `dimension expander` query, and `Q5` complexity literature on deciding $\alpha$-dimension expansion via `NP-hardness` / `coNP` / `PTIME` (e.g., operator scaling only handles rank non-decreasing / $\alpha \ge 1$ in the Brascamp–Lieb sense).

## Screening Verdict

**Strong `screened` 2014 algebraic-pseudorandomness target; Q5 in particular is crisp and likely attackable!** Checking whether computing (or deciding $\ge \alpha$) $(1/2, \alpha)$-dimension expansion is $\mathsf{coNP}$-hard (even over $\mathbb{Q}$ or $\mathbb{F}_p$, e.g. reducing from vertex expansion, matroid/subspace problems, or MIN-RANK / 3SAT) vs. solvable via operator/subspace scaling is a concrete complexity attack surface (note: $\alpha = 1$ / `rank-non-decreasing` is famously in $\mathsf{P}$ over $\mathbb{C}$ by operator scaling / Gurvits, and wait — over finite fields too via Ivanyos–Qiao–Subrahmanyam `1512.03531`? Check whether $\alpha = 1$ for *all* $V$ of dim $\le n/2$ vs. *general* $\alpha \in [1, d]$ creates hardness!). Send to `@triage`.
