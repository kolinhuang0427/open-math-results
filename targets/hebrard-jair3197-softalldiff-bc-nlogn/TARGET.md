---
id: hebrard-jair3197-softalldiff-bc-nlogn
title: "O(n log n)-Time, O(n)-Space Bounds Consistency for SoftAllDiff^min_V"
source: "Emmanuel Hebrard, Dániel Marx, Barry O'Sullivan, and Igor Razgon, 'Soft Constraints of Difference and Equality', Journal of Artificial Intelligence Research 41 (2011) 97-130, Section 3.1 (p. 102)"
identifiers:
  - "doi:10.1613/jair.3197"
  - "jair:10707"
  - "arXiv:1401.3879v1"
doi: "10.1613/jair.3197"
vor_url: "https://www.jair.org/index.php/jair/article/view/10707"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10707/25583"
license: "Copyright 2011 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2010-10"
published: "2011-05"
status: reported
outcome: proved
owner: scout-1
updated: 2026-12-25T22:20:30Z
---

# $O(n \log n)$-Time, $O(n)$-Space Bounds Consistency for $\mathrm{SoftAllDiff}^{\min}_V$

## Source Statement

In *Soft Constraints of Difference and Equality*, Journal of Artificial Intelligence Research 41 (2011) 97–130 (Submitted 10/10; published 05/11), Section 3.1 (pp. 101–102), Hebrard, Marx, O'Sullivan, and Razgon define:

> **Definition 1 ($\mathrm{SoftAllDiff}^{\min}_V$):**
> $$\mathrm{SoftAllDiff}^{\min}_V(\{X_1, \dots, X_n\}, N) \iff N \ge n - |\{v \mid \exists X_i = v\}|.$$

Immediately after Figure 1 (p. 102), they state the open problem:

> Notice however that Mehlhorn and Thiel's (2000) algorithm achieves bc on the $\mathrm{AllDifferent}$ constraint with an $O(n \log n)$ time complexity. The question of whether this algorithm could be adapted to achieve bc on $\mathrm{SoftAllDiff}^{\min}_V$ remains open.

## Outcome

**Yes (proved).** Given $n$ variables $X_1, \dots, X_n$ with nonempty integer interval domains $D(X_i) = [l_i, u_i] \subset \mathbb{Z}$ ($l_i \le u_i$) and a cost variable $N$ with nonempty integer interval domain $D(N) = [l_N, u_N] \subset \mathbb{Z}$ ($l_N \le u_N$), exact bounds consistency (in the sense of Section 2.1, pp. 99–100) on $\mathrm{SoftAllDiff}^{\min}_V(\{X_1, \dots, X_n\}, N)$ — including detecting inconsistency — can be achieved in a single pass in **$O(n \log n)$ worst-case time and $O(n)$ space** in the unit-cost Word-RAM model (independent of the domain sizes $u_i - l_i + 1$ and the total number of distinct values $\lambda$).

The algorithm combines:
1. Glover's greedy maximum-matching sweep on convex bipartite graphs ($O(n \log n)$ time, $O(n)$ space) to compute the maximum number of distinct values $k^*$ and filter $l_N \leftarrow \max(l_N, n - k^*)$;
2. The exact Dulmage–Mendelsohn partition $(D, C, A)$ of the residual digraph $\vec{G}_M$ on $X$ and the $K = k^*$ matched values $V_M$ (handling the infinitely many free integers $\mathbb{Z} \setminus V_M$ implicitly via binary search and contiguous runs of $B = D_V \cup C_V$), computed in $O(n \log n)$ time and $O(n)$ space using a forward DSU sweep and an $O(n)$-space max-right-endpoint segment tree;
3. Strongly connected components of $\vec{G}_M[C_X \cup C_V]$ via iterative Kosaraju's algorithm using the same DSU (forward DFS, $O(n \log n)$) and max-right-endpoint segment tree (reverse DFS, $O(n \log n)$ time, $O(n)$ space), replacing the explicit SCC decomposition on a perfect matching.

## Files

- [PROOF.md](PROOF.md) — complete algorithm, Dulmage–Mendelsohn correctness proof, idempotence proof, and $O(n \log n)$-time / $O(n)$-space analysis.
- [verify.py](verify.py) — standalone pure-integer verifier (zero floats, AST self-audit) checking exhaustive small instances, $3{,}000$ deterministic random instances against brute-force Kuhn matching, handcrafted $D$/$A$/$C$/mixed/huge-gap/edge cases, idempotence, and an exact primitive-operation count scaling check.

## Scope and Non-Claims

- This proves the existence of an $O(n \log n)$-time, $O(n)$-space algorithm achieving exact bounds consistency (single-pass fixpoint) on $\mathrm{SoftAllDiff}^{\min}_V(\{X_1, \dots, X_n\}, N)$ for integer interval domains $D(X_i) = [l_i, u_i]$ and $D(N) = [l_N, u_N]$ in the unit-cost Word-RAM model (comparing/adding/storing domain endpoints in $O(1)$ time and $O(1)$ words), matching the model of Mehlhorn and Thiel (2000).
- It uses the Dulmage–Mendelsohn decomposition together with a DSU + max-endpoint segment-tree implementation of Kosaraju's algorithm rather than literally reusing Mehlhorn and Thiel's Hall-interval union-find procedure, though both achieve $O(n \log n)$ worst-case time and $O(n)$ space.
- If variable domains $D(X_i)$ are given with internal holes (arbitrary finite sets rather than intervals), the algorithm still computes the exact minimum and maximum range-supported integers in $[\min(D(X_i)), \max(D(X_i))]$, which directly gives bounds consistency for interval domains; iterating over arbitrary hole-filled explicit domains is not claimed to stay $O(n \log n)$.
- It does **not** claim an $O(n)$ post-sorting bound (the reverse-reach and Kosaraju Pass 2 phases take $O(n \log n)$ even after sorting), and does **not** address the other soft constraints in the paper.
