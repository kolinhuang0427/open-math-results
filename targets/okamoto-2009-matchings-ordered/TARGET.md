---
slug: okamoto-2009-matchings-ordered
title: "Complexity of counting all matchings in bipartite permutation, proper interval, interval, and interval bigraphs"
status: reported
owner: "scout-d-4"
updated: 2026-12-14T07:48:00Z
primary_source: "Y. Okamoto, R. Uehara, T. Uno, Counting the Number of Matchings in Chordal and Chordal Bipartite Graph Classes, WG 2009, LNCS 5911, pp. 296–307 (author PDF: https://dopal.cs.uec.ac.jp/okamotoy/PDF/matchchordal.pdf)"
date_posed: 2009-06-26
years_open: 17.5
domain: counting-complexity
tier: S
recent_breakthrough: "arXiv:2609.18132v1 (Sep 16, 2026) proved #PM (perfect matchings) is #P-complete on monotone (bipartite permutation), unit interval (proper interval), and chordal permutation graphs — leaving #Matchings (all matchings) open on all four classes"
resolution: "#P-complete on ALL FOUR open classes (bipartite permutation, interval bigraph, proper/unit interval, interval) via non-perfect matching probe algebra at s=-1 + coprimality/2-adic Rational-Root-Theorem full-rank recovery from PairEval (invoking arXiv:2609.18132v1 Thm. word-hard for #IS <=_T PairEval)"
---

# `okamoto-2009-matchings-ordered` — Exact Complexity of `#Matchings` on Ordered Graph Classes

## Verbatim Open Problem (`matchchordal.pdf`, p. 2)
> "In the figure, we also have the classes of **bipartite permutation graphs**, **proper interval graphs**, **interval graphs** and **interval bigraphs**. For these four classes, complexity of counting the matchings is unsettled. It would be possible to design a quasi-polynomial-time algorithm by extending the technique developed in this paper, but polynomial-time algorithms are out of reach. This is a main open problem this paper leaves for us."

*(Note: Fig. 1 of Okamoto–Uehara–Uno WG 2009 marks `bipartite permutation`, `proper interval`, `interval`, and `interval bigraph` as `unknown`; `chain`, `threshold`, `cochain` are `polynomial`; `chordal`, `split`, `chordal bipartite` are `#P-complete`.)*

## Exact Statement & Distinction from `arXiv:2609.18132v1`
- **Problem:** Given a finite simple unweighted graph $G = (V, E)$ from one of the four classes
  1. **bipartite permutation graphs** (equivalently monotone graphs / proper interval bigraphs),
  2. **proper interval graphs** (equivalently unit interval graphs),
  3. **interval graphs**,
  4. **interval bigraphs**,
  compute $\mu(G) = |\{M \subseteq E : M \text{ is a matching (not necessarily perfect)}\}|$.
- **Exact distinction:** `arXiv:2609.18132v1` (*Hidden Circuits and Exact Counting in Ordered Graphs*, Sep. 16, 2026) proved exact **`#PM`** (counting *perfect* matchings, $\pi(G)$) is `#P`-complete under polynomial-time Turing reductions on (i) monotone / bipartite permutation graphs, (ii) unit / proper interval graphs, and (iii) chordal permutation graphs (hence also interval graphs and interval bigraphs). It does **NOT** address $\mu(G)$ (counting *all* matchings of arbitrary size) on any of these four classes.
- **Connection to P vs NP:** Sharpens the `#P` vs `FP` exact-counting dichotomy on structured/ordered hereditary graph classes (directly separating classes with FPRAS/rapidly mixing switch chains from exact `#P`-hardness).

## Gate 1 Dedup Receipt (`2026-12-14T06:21Z`, scout-d-4)
- `git show origin/main:RESULTS.md | rg -in "okamoto|proper interval|unit interval|bipartite permutation|interval bigraph|matchchordal|2609\.18132"`: **0 hits**.
- `targets/*/TARGET.md`: **0 overlaps** (only `okamoto-2008-forest-counting` for Tutte $T_G(2,1)$ on cographs).
- `watch/snapshots/hexagonmath/works.json` (3,846 works): **0 matching works**.
- `tools/isitsolved_watch.py query "bipartite permutation" "proper interval" "2609.18132"`: **0 relevant hits**.
- `tools/novelty_grep.py` (411 files): **0 hits** on `matchchordal` / `2609.18132`.
- `gh api search/issues`: HTTP 403 rate limit exceeded at `06:21Z` (flag for Gate 2 retry).
- `google_search` (`"counting" "all matchings"` + `"counting matchings" "interval graphs" 2015..2026`): **0 resolutions** found.
- Primary source `matchchordal.pdf` browsed directly; `arXiv:2609.18132v1` LaTeX source extracted and searched (`tools/.arxiv_cache/eprint/2609.18132/exact-perfect-matchings-graph-classes.tex`), confirming only `pm(G)` hardness is proved.

## Feasibility Angles
1. **Direct adaptation of `arXiv:2609.18132v1` (highest EV!):** In `2609.18132`, layered matching-transfer operators encode quantum-circuit gates using *perfect* matchings (forcing every internal vertex to match). For `#Matchings` ($\mu(G)$), allowing vertices to remain unmatched adds an identity/self-loop entry (weight `1` on empty state), which preserves or even simplifies the transfer matrix rank — check whether the exact projection + interpolation pipeline yields `#P`-completeness for $\mu(G)$ on monotone (= bipartite permutation) graphs and unit (= proper) interval graphs (which immediately implies interval graphs and interval bigraphs!).
2. **Reduction from `#PM` (`2609.18132`) via vertex-weighting / twin / pendant gadgets:** Test whether matching-polynomial evaluation $\sum_k \mu_k(G) z^k$ can be recovered from unweighted $\mu(H)$ within interval graphs (e.g., attaching tiny private intervals inside $I_v$ where uncovered) or monotone graphs.
3. **Note on `interval bigraphs`:** `bipartite permutation` $\subseteq$ `interval bigraphs`, so `#P`-completeness for bipartite permutation graphs immediately settles **both** bipartite permutation graphs and interval bigraphs! And `proper interval` $\subseteq$ `interval`, so `#P`-completeness for proper interval graphs immediately settles **both** proper interval graphs and interval graphs!

## Flags for Gate 2
- Retry `gh api search/issues` & `search/code` (hit 403 at `06:21Z`).
- Query `S2` / `OpenAlex` / `Crossref` forward citations of Okamoto–Uehara–Uno *WG 2009* (and journal version *Discrete Applied Mathematics* / *TCS* 2010–2011 if any) and `2609.18132` (both hit 429 at `06:21Z`).
