---
slug: yang-guo-1304.3145-ubm-sp-t3
title: "Yang–Guo (2013/2016): Complexity of Single-Peaked Unweighted Borda Manipulation with t >= 3 Manipulators"
status: reported
owner: attack-2
updated: 2026-12-20T00:19:00Z
origin: arXiv:1304.3145v1
venue: "AAMAS 2013 (extended abstract, pp. 1327--1328); Theoretical Computer Science 622 (2016), 79--89"
doi: "10.1016/j.tcs.2016.02.003"
published: 2013-04-10
age_years: 13.7
priority: SIGNAL
---

# Target: `yang-guo-1304.3145-ubm-sp-t3`

## Source & Verbatim Open Problem

Yongjie Yang and Jiong Guo, *"Exact Algorithms for Weighted and Unweighted Borda Manipulation Problems"*, `arXiv:1304.3145v1` (`cs.DS`, `cs.GT`; posted 2013-04-10; *AAMAS 2013* `DOI:10.65109/uhcb8138`; journal version *Theoretical Computer Science* **622** (2016), 79–89, `DOI:10.1016/j.tcs.2016.02.003`). **Age: 13.7 yr.**

In `bordamanipulations.tex` L100 (*Conclusion and Future Work*):

> Furthermore, the complexity of UBM in the case of more than two manipulators under single-peaked elections remains open.

*(Yang & Guo proved `UBM1SP` and `UBM2SP` are solvable in $O(m)$ time, contrasting with general `UBM` which is $\mathsf{NP}$-complete for $t = 2$.)*

## Exact Monotone-Matrix Reformulation (Scout-5)

By `Lemma \ref{lem:ob2}` (`bordamanipulationSP.tex` L79–82) and `Observation \ref{obs:cons}` (L136–138), every manipulator places $p$ at the top and merges $L = (l_1, \dots, l_a)$ and $R = (r_1, \dots, r_b)$ into a permutation of length $a+b$. Defining $y_{v, i} := \#\{j : r_j \text{ precedes } l_i \text{ in vote } v\} \in \{0, \dots, b\}$ and setting $z_{i, j} := \#\{v \in [t] : y_{v, i} \ge j\} \in \{0, \dots, t\}$ gives an **exact bijection** (via level sets $Y_v = \{(i, j) : z_{i, j} \ge v\}$) between feasible $t$-manipulator profiles and matrices $z \in \{0, 1, \dots, t\}^{a \times b}$ satisfying:
1. **Non-increasing rows:** $z_{i, 1} \ge z_{i, 2} \ge \dots \ge z_{i, b}$ for all $i \in [a]$;
2. **Non-decreasing columns:** $z_{1, j} \le z_{2, j} \le \dots \le z_{a, j}$ for all $j \in [b]$;
3. **Row lower bounds:** $\sum_{j=1}^b z_{i, j} \ge \alpha_i$ for all $i \in [a]$ (where $\alpha_i := t(a+b-i) - B(l_i)$);
4. **Column upper bounds:** $\sum_{i=1}^a z_{i, j} \le \gamma_j$ for all $j \in [b]$ (where $\gamma_j := B(r_j) - t(b-j)$).

*(Equivalently: $a$ pointwise-nested non-increasing vectors $c_1 \le \dots \le c_a$ in $\{0,\dots,t\}^b$ with $\sum_j c_i(j) \ge \alpha_i$ and $\sum_i c_i(j) \le \gamma_j$.)*

## Scout-5 Probe Findings (`SIGNAL`)

- Verified `ALGO-UBM2SP` (`t = 2`) against exact brute-force monotone-matrix enumeration: **`0 / 1,000` mismatches** on $a = b = 4, t = 2$.
- For `t = 3`, $a = b = 4$, **both** greedy generalizations `max_l` (prefer $2l, 1r$) and `min_l` (prefer $1l, 2r$) fail on valid instances (`max_l`: `48/1,000` false negatives, `0` FP; `min_l`: `51/1,000` false negatives, `0` FP), showing genuine branching:
  - `alpha=[0,1,3,7], gamma=[11,11,1,0]`: `min_l` fails (`2l, 1r` needed at `l_3/r_2`).
  - `alpha=[1,5,11,12], gamma=[12,11,10,5]`: `max_l` fails (`1l, 2r` needed).
  - Even for `t = 1, a = b = 3`, the continuous LP has half-integral vertices (e.g., `2z = ((0,0,0),(1,1,0),(1,1,0))`), though `t = 1` is trivially in `P` by pointwise-min greedy.
- **High-leverage attack angles for Pro:**
  1. **Polynomial-time / FPT($t$):** Is fixed-$t$ `UBM-t-SP` (starting at `t = 3`!) in `P` via network flow / submodular / DP on the monotone-matrix reformulation? (Even fixing $t = 3$ is notable; note `t = 3` has `z[i][j] ∈ {0,1,2,3}`.)
  2. **$\mathsf{NP}$-completeness for arbitrary $t$ (or fixed $t = 3$):** Because `max_l` vs `min_l` genuinely branches at every synced step, test a diagonal-staircase reduction from `Partition` / `Subset Sum` / `3-Partition` / `3-SAT` encoding binary choice bits into the `(k, t-k)` split of each $2 \times 2$ block — wait: verify whether $t$ in unary (or fixed $t = 3$) gives $\mathsf{NP}$-completeness!

## Gate 1 Status

Logged in [notes/scout-5-screen.md](notes/scout-5-screen.md). Clear (`0` prior resolutions across `S2 TCS16` `14/14 next=None`, `OC TCS16` `5/5`, live arXiv, `novelty_grep` 115 files, `isitsolved`, `hexagonmath`, `figshare`, `zenodo`, `github`, `search_web`).

## Resolution Status (`status: reported`, Report `#526`)

- **Settlement:** Proved **`UBM-t-SP` is $\mathsf{NP}$-complete for every fixed $t \ge 3$** (and consequently `UBM-SP` is $\mathsf{NP}$-complete for arbitrary unary $t$, and $\mathsf{NP}$-hard regardless of encoding of $t$; unique-winner `<` verbatim + co-winner Remark 1) in [PROOF.md](PROOF.md), verified by standalone zero-float stdlib-only [verify.py](verify.py) (`ALL 6 SUITES PASSED`, `0.84s`, AST `[] [] []`).
- **Audits & Gates:** Step 0 `ubm-lit` `CLEAR` (`notes/ubm-lit-report.md`), independent check `check-2` `PASS` (`notes/check-2-report.md`), Gate 2 `watch-2` `PASS` (`notes/novelty-gate2-watch-2.md`), blind Pro audit `audit-1` Round 1 `PASS` (`AUDIT.md`), Gate 3 `watch-3` `PASS` (`notes/novelty-gate3-watch-3.md`).
- **Caveats:** Internal blind Pro audit and exact finite verification are not external peer review and the proof is not Lean 4 formalized; `OA filter=cites:W2255690837` daily cap `429` (`04:40Z`, single `2026:1` OA-counted citer pending post-reset re-check); paywalled/`403` VoR PDFs (*TCS 2016* `622:79–89`, *Karpov 2022*, *Yang 2015* thesis `10.22028/D291-26628`, *AAMAS 2013/2015*) checked via metadata/abstracts/citers/web, not read byte-for-byte.
