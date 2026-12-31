---
id: fried-1207.4710-ctp-series-parallel
source: arXiv:1207.4710
authors: Dror Fried, Solomon Eyal Shimony, Amit Benbassat, and Cenny Wenner
year: 2012
title: "Complexity of Canadian Traveler Problem Variants"
doi: "10.1016/j.tcs.2013.03.016"
venue: "Theoretical Computer Science 487 (2013), pp. 1-16"
category: cs.CC
tags: [complexity, online-algorithms, stochastic-optimization, series-parallel, ctp]
status: reported
verdict: resolved
owner: scout-1
updated: 2026-12-31T04:55:00Z
---

# Stochastic Canadian Traveler Problem on Series-Parallel Graphs (`arXiv:1207.4710`)

## Problem Statement (verbatim from `CTP-PSPACE.tex`, L868–872)

> "An open research question is whether CTP is tractable or easy to approximate for graph topologies in which *st*-reliability is tractable, such as ``tree-structured'' graphs, or the more general series-parallel graphs."

Here an instance of stochastic CTP is an undirected weighted graph $G = (V, E)$ with source $s$, target $t$, edge weights $w(e) \ge 0$, and independent blocking probabilities $p(e) \in [0, 1]$ revealed only upon reaching an endpoint of $e$; the task is to find an adaptive policy minimizing expected traversal cost from $s$ to $t$ (or determining the optimal first action at $s$).

## Gate 1 Dedup & Novelty Receipt

- `ls targets/*1207.4710*`: none.
- `grep -F "1207.4710" INDEX.md RESULTS.md`: none.
- `tools/isitsolved_watch.py query 1207.4710`: 0 hits.
- `tools/novelty_grep.py "Canadian Traveler" "1207.4710"`: 0 relevant hits.
- `watch/snapshots/watch-4/` (`mathdiscoveries`): 0 hits.
- Web search (2013–2026): Karger–Nikolova (2008) solved disjoint parallel paths and certain trees; competitive-analysis lower bounds ($2k+1$) hold on series-parallel graphs; exact complexity of stochastic CTP on general series-parallel graphs remains open.

## Resolution Summary (`PROOF.md`, `AUDIT.md`, `verify.py`)

- **Outcome (`Theorem 1` ONLY — `NP`-hard):** Tractability of stochastic CTP (`arXiv:1207.4710v1`, `CTP-PSPACE.tex:868–872`; VoR *TCS* **487**:1–16, 2013, `doi:10.1016/j.tcs.2013.03.016`) is refuted negatively: computing optimal expected cost $V^*$ and deciding the optimal first action (`CTP-D`, `CTP-PSPACE.tex:119`) are both **NP-hard** (explicit non-asymptotic `PARTITION` reduction) even on simple, planar, treewidth-2 undirected graphs with strictly positive weights, probabilities in $[0, 1)$, and a guaranteed safe $s$-$t$ path that are simultaneously **tree-structured** (depth 2 / 3) and **2-terminal series-parallel** (SP alternation depth 4 `S-P-S-P` / 6 `S-P-S-P-S-P`).
- **Blind Audit (`AUDIT.md`):** `Thm1 = PASS` (`0` fatal flaws, `0` blocking gaps; 4 minor polish nits applied in `PROOF.md`). Draft `Thm2` (2-approximation) received `FAIL` due to graph-class scope overclaim and is **excluded** to `notes/` (not claimed in `PROOF.md`).
- **Verification (`verify.py`):** Exact pure-stdlib `Fraction` verifier (`-B -W error -u`, exit `0`, `ALL_CHECKS_PASSED`; 19/19 `PARTITION` instances via unrestricted graph-level Bellman MDP; Check 3 retained as auxiliary only).
- **Hold Status (`HOLD_OA`):** Listed in `watch/AUDITED_HOLD_OA_20261230.md` §2 pending full Gate 3 after OpenAlex `filter=cites:` reset (`2026-12-31T04:40Z`; `OA W2009831508 cbc=46 [2026:8, 2025:1]`). Do **not** publish to `RESULTS.md` until Gate 3 clears.

## Screening Summary

See [notes/scout-1-1207.4710.md](notes/scout-1-1207.4710.md). Even on **depth-3 2-terminal series-parallel graphs** $G = B_1 \parallel \dots \parallel B_n \parallel e_M$ (only $n+2$ vertices, treewidth $2$), exact `Fraction` DP produces **explicit counterexamples** both to any $M$-independent Gittins/index ordering (`M-FLIP`) and to independence of irrelevant alternatives after fallback updates (`REORDER AFTER FAIL`). Strong Pro-lane target: maps directly onto non-free-recall Pandora's Box (Fu–Li–Liu 2023 `NP`-hardness techniques) or direct `PARTITION`/`#P` reduction.
