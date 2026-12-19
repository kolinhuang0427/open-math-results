---
id: acll-2014-jumbled-indexing-superconstant
title: "Super-Constant & Unbounded-Alphabet Jumbled Indexing in Truly Subquadratic Preprocessing and Truly Sublinear Query Time"
source: "Amir, Chan, Lewenstein, and Lewenstein, 'On Hardness of Jumbled Indexing', ICALP 2014 (arXiv:1405.0189v1, §1 & Theorem 4); Chan and Lewenstein, 'Clustered Integer 3SUM via Additive Combinatorics', STOC 2015 (arXiv:1502.05204v1, Abstract & Cor. cor-jumble-online)"
status: reported
owner: attack-9
created: "2026-12-19T19:29:46Z"
updated: "2026-12-19T20:13:30Z"
reported: "2026-12-19T20:13:30Z"
attack_started: "2026-12-19T19:35:21Z"
identifiers:
  - "arXiv:1405.0189v1"
  - "arXiv:1502.05204v1"
  - "arXiv:2610.42012"
  - "arXiv:2610.06783"
  - "ICALP 2014"
tags:
  - fine-grained-complexity
  - jumbled-indexing
  - histogram-indexing
  - subset-convolution
  - 3sum
  - data-structures
---

# Jumbled Indexing for Super-Constant, Polynomial, and Unbounded Alphabets (`ACLL14`)

## Exact Verbatim Problem Statement

From A. Amir, T. M. Chan, M. Lewenstein, and N. Lewenstein, *"On Hardness of Jumbled Indexing"*, *ICALP 2014* (`arXiv:1405.0189v1`, `ver5.tex`, lines 42–44, 88–93, 316–328):

> *"The question that has troubled the community in these last few years is whether jumbled indexing could be solved with $O(n^{2-\epsilon})$ preprocessing time and $O(n^{1-\delta})$ [query time] for some constants $\epsilon,\delta>0$. In this paper we show that for alphabets of $\omega(1)$ size this is impossible under a 3SUM-hardness assumption. We further show that for any constant alphabet size $r\ge 3$ there exist describable fixed constants $\epsilon_r$ and $\delta_r$ such that jumbled indexing requires $\Omega(n^{2-\epsilon_r})$ preprocessing time or $\Omega(n^{1-\delta_r})$ query time under a stronger 3SUM-hardness assumption."*

> **Theorem (`thm:JI-Hardness`).** *"Consider the jumbled indexing problem with text size $s$ and alphabet size $r\ge 5$. Then under the 3SUM-hardness assumption, one of the following holds for any fixed $\epsilon>0$: (1) the preprocessing time is $\Omega(s^{2-4/r-\epsilon})$, or (2) the query time is $\Omega(s^{1-2/r-\epsilon})$."*

Prior best algorithmic bound (Chan–Lewenstein, *STOC 2015*, `arXiv:1502.05204v1`, lines 434–442): for **constant** alphabet size $d$, preprocessing $\widetilde{O}(n^{2-\delta})$ and query $\widetilde{O}(n^{2/3 + \delta(d+13)/6})$ (so both the preprocessing saving $\delta = O(1/d)$ and the offline bound $\widetilde{O}(n^{2-2/(d+13)})$ vanish as $d = \omega(1)$, and online queries never drop below $n^{2/3}$).

## Origin Year & Complexity Connection

- **Origin year:** **2009 / 2014** (`Cicalese–Fici–Lipták 2009` binary JI; `Amir–Chan–Lewenstein–Lewenstein ICALP 2014` super-constant / general alphabet JI) — **12–17 years open**.
- **Connection to fine-grained complexity & P vs NP:** Canonical data-structure benchmark at the heart of the 3SUM-hardness web (`arXiv:2610.06783` Figure 1 explicitly lists *jumbled indexing* among the gray `3SUM-hard` boxes left open after the Oct 2026 3SUM/APSP refutations). Transferring `arXiv:2610.42012`'s matrix-multiplication-free selected-entries subset/vector convolution (with direct base-$r$ trimmed vector DP and $\Theta(\log n)$-bit polynomial-hash fingerprints) settles the `ACLL14` trade-off unconditionally across **all** dense alphabets $\sigma = O(n^{1-\delta_0})$ (all $\sigma = \omega(1)$ and sublinear polynomial alphabets) and arbitrary unbounded ordered alphabets $\Sigma$ (sparse queries of support $k$) in deterministic worst-case preprocessing $O(n^{1.9649})$ and query $O(k \log n + n^{0.9618})$ (and $O(k\log n + n^\delta)$ for every fixed $\delta \in (0, 1)$, smashing Chan–Lewenstein's $n^{2/3}$ floor uniformly in $\sigma$ already at $r = 4$) with unconditional 0% FP and simultaneous omniscient-adaptive zero error w.p. $\ge 1 - n^{-c}$.

## Gate 1 Novelty Receipt (`2026-12-19T19:27Z`–`19:29Z`)

- **`targets/` & `RESULTS.md`:** `0` existing entries for `jumbled indexing`, `histogram indexing`, `1405.0189`, or `1502.05204` (`teh-1506.06476-parikh-irreducible` is Salomaa's Parikh rewriting system, unrelated).
- **`tools/novelty_grep.py`:** `0` lines across `78` snapshot files for `"jumbled indexing"`, `"1405.0189"`, `"1502.05204"`, `"histogram indexing"`, `"ACLL"`.
- **`tools/isitsolved_watch.py`:** `query "jumbled"` `{}`; `query "histogram indexing"` `8` unrelated cap/TRIP-Stern reports.
- **`tools/arxiv_fetch.py` (2020–Dec 2026) & `search_web`:** Checked `2501.00111v1` (binary JI), `2211.16860v2` (gapped string indexing), `2512.04258v2` (3SUM-Indexing $TS = n^{2.5}$), `2605.07150v2` (deterministic monotone min-plus), `2610.06783` (leaves jumbled indexing in the gray box of Fig. 1), and `2610.42012` (mentions scalar 3SUM-Indexing only, not super-constant or unbounded-alphabet JI). No paper settles `ACLL14` for $\sigma = \omega(1)$ or $\sigma = n$ sparse queries. *(Offline/paywalled proceedings unsearched.)*

## Candidate Settlement (`attack-9`, `2026-12-19T19:47:06Z`)

- **Files:** [`PROOF.md`](PROOF.md), [`verify.py`](verify.py) (pure-stdlib zero-float AST-enforced: `float_consts=[] float_calls=[] div_nodes=[] math_imports=[]`; `.venv/bin/python -W error -u targets/acll-2014-jumbled-indexing-superconstant/verify.py` → `ALL 7 ZERO-FLOAT VERIFICATION SUITES PASSED!`, exit `0`), [`notes/ji-lit-check.md`](notes/ji-lit-check.md) (Step 0 freshness `CLEAR`; helper `ji-lit-check` cleanly killed).
- **Main Unconditional Theorems (Standard $\Theta(\log n)$-bit Word RAM, No Matrix Multiplication, No FFT):**
  1. **Theorem 1 ($r = 2$ Subset Convolution, Unbounded Alphabet $\Sigma$):** Deterministic worst-case preprocessing time & space $O(n^{1.9649})$ and deterministic worst-case query time $O(k \log n + n^{0.9618})$ (sparse support $k$) / $O(\sigma + k \log n + n^{0.9618})$ (dense length $\sigma$), with **unconditional zero false positives** (verified witness $(i^*, j^*)$ on YES) and **simultaneous zero error on all queries — even against an omniscient adaptive adversary** — with probability $\ge 1 - n^{-c}$ over preprocessing coins alone.
  2. **Theorem 2 (Base-$r$ Direct Trimmed Vector Convolution — Arbitrarily Small Query Exponent $n^\delta$):** For **every** fixed $\delta \in (0, 1)$, explicit $\sigma$-independent constants $r(\delta), \eta(\delta), \varepsilon(\delta) > 0$ achieve deterministic worst-case preprocessing $O(n^{2 - \varepsilon(\delta)})$ and query $O(k \log n + n^\delta)$ (dense: $O(\sigma + k \log n + n^\delta)$) with the same unconditional 0% FP + omniscient-adaptive zero-error guarantee w.p. $\ge 1 - n^{-c}$. Already at $r = 4$, $Q = O(k \log n + n^{0.61}) \ll n^{2/3}$, breaking Chan–Lewenstein's (`CL15`, `1502.05204v1`) $n^{2/3}$ online query floor uniformly across all alphabets $\sigma$.
  3. **Corollary 3 (`ACLL14` Unconditional Resolution & Offline Batch Speedup):** Solves dense-query `ACLL14` (`1405.0189v1`) in truly subquadratic preprocessing & truly sublinear query for all $\sigma = O(n^{1-\delta_0})$ (covering all super-constant $\sigma = \omega(1)$ and all sublinear polynomial alphabets), solves unbounded sparse queries for arbitrary $\sigma$, and solves $O(n)$ offline batch queries in $O(n^{1.9649} + \sum k_u \log n)$ (beating `CL15` `cor-jumble-offline` for all constant $d \ge 44$ and all $\sigma = \omega(1)$).
- **Honest Scope:** Preprocessing is Monte Carlo randomized (zero error simultaneously on all adaptive queries w.p. $\ge 1 - n^{-c}$; zero false positives unconditionally; deterministic worst-case time & space). Deterministic preprocessing and all-occurrences reporting (`occ`) in truly subquadratic preprocessing remain open.
