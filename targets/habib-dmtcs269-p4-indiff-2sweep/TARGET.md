---
slug: "habib-dmtcs269-p4-indiff-2sweep"
title: "Refuting 2-Sweep (and All k-Sweep) Lex-BFS for Prime P4-Indifference Graphs"
source: "Michel Habib, Christophe Paul, and Laurent Viennot, 'Linear time recognition of P4-indifference graphs', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 4:2 (2001), pp. 173–178 (received Oct 22, 1999, revised October, 2000, accepted Mar 16, 2001; 0 errata), Section 4, p. 177"
doi: "10.46298/dmtcs.269"
identifiers: ["doi:10.46298/dmtcs.269", "hal:inria-00471619", "dmtcs:269"]
vor_url: "https://dmtcs.episciences.org/269"
vor_pdf_url: "https://dmtcs.episciences.org/269/pdf"
vor_pdf_sha256: "b2e80d65ad9d9b5423ac05ef1b7234d2c7b0a041257aa7664a6b19080ea11098"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: disproved
owner: scout-4
updated: "2026-12-26T23:24:07Z"
---

# Refuting 2-Sweep (and All $k$-Sweep) Lex-BFS for Prime $P_4$-Indifference Graphs

> **Disclaimer:** Written counterexample, elementary proof, and exact finite pure-integer verification only; **not** externally peer reviewed and **not** formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Michel Habib, Christophe Paul, and Laurent Viennot, *"Linear time recognition of $P_4$-indifference graphs"*, *DMTCS* vol. **4:2** (2001), pp. 173–178 (`received Oct 22, 1999, revised October, 2000, accepted Mar 16, 2001`, **25.8 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/269`](https://dmtcs.episciences.org/269) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/269/pdf`](https://dmtcs.episciences.org/269/pdf) (`53,678` bytes, `6` pages matching published `pp. 173–178`, SHA-256 `b2e80d65ad9d9b5423ac05ef1b7234d2c7b0a041257aa7664a6b19080ea11098`).
- **HAL record:** `inria-00471619`, `version_i=1` (`https://inria.hal.science/inria-00471619v1`).

## Open Question (Verbatim)

From Section 4 (*Conclusions*), p. 177 (PDF p. 5), immediately after noting that the 6-vertex graph with modules $\{a, a'\}$ and $\{d, d'\}$ has no Lex-BFS ordering that is a $P_4$-indifference ordering (caption Fig. 3, text says Fig. 4):

> *"It seems that restricted to prime $P_4$-indifference graphs, 2 sweeps of Lex-BFS computes a $P_4$-indifference ordering (it can be a simplification of the presented algorithm). But up to now, we do not know how to avoid the modular decomposition."*

*(Note: this is an explicit tentative conjecture in the Conclusions section rather than a formally numbered Conjecture environment.)*

## Resolution Summary

**Answer: `NO` (disproved for 2-sweep Lex-BFS, and in fact for every $k$-sweep Lex-BFS variant and every tie-breaking rule, $k \ge 1$).**

Full proof in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md): the $7$-vertex, $9$-edge interval graph $G_7$ represented on $[1, 5]$ by

$$I_0 = [2,2],\; I_1 = [1,1],\; I_2 = [1,3],\; I_3 = [2,5],\; I_4 = [3,4],\; I_5 = [4,4],\; I_6 = [5,5]$$

is connected, $C_4$-free, **prime** (zero non-trivial modules of size $2 \le |M| \le 6$), and **$P_4$-indifference** (the ordering $(0,1,2,3,4,5,6)$ satisfies all four induced $P_4$s: $(0,2,4,5)$, $(1,2,3,5)$, $(1,2,3,6)$, $(1,2,4,5)$). Yet **none of the $38$ Lex-BFS orderings of $G_7$** (across all $7$ starting vertices and all tie-breaking choices) is a $P_4$-indifference ordering. Since the output of any $k$-sweep Lex-BFS ($k \ge 1$, under any tie-breaking rule including Lex-BFS$^+$, Lex-BFS$^-$, and Lex-BFS$^*$) is a Lex-BFS ordering—and $P_4$-indifference is invariant under ordering reversal—no $k$-sweep Lex-BFS or its reversal computes a $P_4$-indifference ordering on $G_7$. Moreover, $n = 7$ is the minimum possible vertex count for a prime $P_4$-indifference graph with no $P_4$-indifference Lex-BFS ordering.

## Verification

Command: `.venv/bin/python -B -W error -u targets/habib-dmtcs269-p4-indiff-2sweep/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer arithmetic, zero floats/div/mod/pow/shifts/bitwise ops):

```text
AST_SELF_AUDIT=PASS nodes=3226
G7_STRUCTURE_OK n=7 m=9 connected=True c4_free=True prime=True min_rep=True max_pt=5
P4_AND_COR3_OK num_p4=4 num_valid_orders=20 cor3_edges=7 cor3_acyclic=True
ALL_LBFS_FAIL_OK total_lbfs=38 valid_p4_indiff_lbfs=0 first_vertices=[0, 1, 5, 6]
TWO_SWEEP_LBFSP_WITNESSES_OK starts_checked=7 all_failed=True
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Tentative remark refuted literally:** The source paper writes *"It seems that restricted to prime $P_4$-indifference graphs, 2 sweeps of Lex-BFS computes a $P_4$-indifference ordering."* We refute this literal statement (and its strengthening to arbitrary $k$-sweep Lex-BFS, arbitrary tie-breaking rules, and reversals).
- **What is not claimed:** We do **not** prove that modular decomposition cannot be avoided by some non-Lex-BFS linear-time algorithm, nor that a Lex-BFS ordering cannot be *post-processed* (e.g., via interval-representation extraction and Corollary 3) to recognize prime $P_4$-indifference graphs.
- **Other questions in the source paper:** The concluding paragraph on p. 178 regarding $P_4$-comparability and $P_4$-simplicial graphs is not addressed here.
- **Disclaimer:** Written proof and exact finite checks only; not externally peer reviewed and not formalized in Lean 4.
