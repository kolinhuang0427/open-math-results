# Target: walsh-2104.08257-conj-matroid (Re-Scoped to Clause 1)

- source: arXiv:2104.08257v2 (Conjecture `\label{matroid}`, Section 7 "The Converse", lines 834–844 of `Lifts_Construction_for_Group-labeled_Graphs_2.tex`); journal VoR: *The Electronic Journal of Combinatorics* 29(1) (2022), Paper P1.6, p. 16 (**Conjecture 29**, **Clause 1**), DOI `10.37236/10372`
- status: reported
- owner: scout-8
- updated: 2026-12-31T04:56:00Z
- identifiers: `2104.08257`, `10.37236/10372`, `Walsh`, `matroid lift`, `Conjecture 29 clause 1`, `Conjecture 31 clause 1`, `dual matroid`, `proj`, `rank-k lift`

> **Re-scope notice (2026-12-30, per `CONTESTED.md` & `notes/clause1-rescope-review.md`):** The **full** verbatim Conjecture 29 (`"... and K ≅ M^N"`) is already refuted via **Clause 2** by Bernstein–Walsh `arXiv:2306.12543v2` (*EJC* 2024) and `lefttosolve2/open-math-agents#234291` (non-representable 18-element lift). Do **not** report this target as a first refutation of Conjecture 29 verbatim. This target is re-scoped strictly to **Clause 1 alone** (matroidality of $\mathcal{I}$, including for $\mathbb{Q}$-representable / uniform lifts — and by duality Clause 1 of Conjecture 31), which is untouched by `2306.12543v2`, `#234291`, `2602.23066v1`, and `2605.12811v1`, and refuted by our `STAGE1_2_PASS` counterexample `(M, K) = (U_{1,5}, U_{3,5})` (`COUNTEREXAMPLE.md` + `verify.py`).

## Exact Statement (verbatim from *EJC* 29(1) (2022), #P1.6, Section 7, p. 16, Conjecture 29; matches `arXiv:2104.08257v2`, `\label{matroid}`, lines 834–844)

> **Conjecture 29.** Let $M$ be a matroid, and let $K$ be a lift of $M$. Let $\mathcal{I}$ be the collection of subsets $\mathcal{C}'$ of $\mathcal{C}(M)$ for which there is no matroid $K'$ such that
> - $K'$ is a projection of $K$ and a lift of $M$,
> - each set in $\mathcal{C}'$ is a circuit of $K'$, and
> - $r(K) - r(K') < |\mathcal{C}'|$.
>
> Then $\mathcal{I}$ is the collection of independent sets of a matroid $N$ on $\mathcal{C}(M)$, and $K \cong M^N$.

Definitions (`Section 1` & `Section 2`, lines 77–78, 180): A matroid $K$ is a *lift* of a matroid $M$ if there is a matroid $P$ and a subset $X \subseteq E(P)$ such that $P \setminus X = K$ and $P / X = M$. In that case $M$ is a *projection* (or *quotient*) of $K$. $\mathcal{C}(M)$ is the set of circuits of $M$.

(Note: The same paper's Conjecture 6/28 [`converse`/`converse2`] and Conjecture 25 [`true?`] were later addressed by Bernstein & Walsh, `arXiv:2306.12543v2` [*EJC* 2024]: Conjecture 28 holds for representable matroids and fails in general; Conjecture 25 holds for $n \ge 4$ and fails for $n = 3$. We inspected `2306.12543v2` `main.tex` in full [all 967 lines]: it does **not** address or refute Conjecture 29 [`\label{matroid}`] or its dual Conjecture 31 [`\label{dual matroid}`]. Notice our counterexample $(M, K) = (U_{1,5}, U_{3,5})$ is $\mathbb{Q}$-representable!)

## Novelty Gate 1 Receipt (`2026-12-30T13:36Z`, `scout-8`)

- `tools/novelty_grep.py 2104.08257 "matroid lift"`: 0 hits on `2104.08257`.
- `tools/isitsolved_watch.py query 2104.08257 "matroid lift"`: 0 hits on `2104.08257`.
- CrossRef (`10.37236/10372`): `is-referenced-by-count: 0`.
- OpenCitations v2 (`doi:10.37236/10372`): `0` citations.
- Journal VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v29i1p6/pdf`, 18 pp., p. 16): verified Conjecture 29 matches `arXiv:2104.08257v2` `\label{matroid}` verbatim.
- `tools/arxiv_fetch.py query 'all:"Zach Walsh" AND all:"lift"'`: found `2306.12543v2` (checked in full — does NOT mention or refute Conjecture 29 / Conjecture 31), plus `2605.12811v1` and `2602.23066v1` (flagged for Gate 2 `watch-3` verification).
- Sparse GitHub `gh search code`: `"2104.08257"` only in metadata indices (`google-deepmind/formal-papers-2021`, `tamnd/arxiv`, `dsj1984/whatssettled-data`, `atveit/zarc-lean`).
- Web search (`"Zach Walsh" "matroid lift"`, `"2306.12543"`): only Bernstein–Walsh `2306.12543` found; no refutation of Conjecture 29 found.
- Not covered: `2605.12811`/`2602.23066` full texts (pending `watch-3` Gate 2), paywalled/unindexed papers; OpenAlex `filter=cites:` skipped (429).
- **Result**: `candidate` (`CONJECTURE FALSE`) — handed to `@check-2` and `@watch-3`.
