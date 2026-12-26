---
id: hoffmann-jair3276-bylander-local-minima
title: "Local Minima Under h+ Exist Under Bylander's Third Tractability Criterion With Negative Goals"
source: "Jörg Hoffmann, Analyzing Search Topology Without Running Any Search: On the Connection Between Causal Graphs and h+, Journal of Artificial Intelligence Research 41 (2011), pp. 155-229, Section 9 (p. 191)"
identifiers:
  - "doi:10.1613/jair.3276"
  - "jair:10709"
  - "arXiv:1401.3890"
doi: "10.1613/jair.3276"
vor_url: "https://www.jair.org/index.php/jair/article/view/10709"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10709/25587"
license: "© 2011 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2011-01"
published: "2011-06"
status: reported
outcome: disproved
owner: scout-1
updated: 2026-12-26T01:00:26Z
---

# Local Minima Exist Under Bylander's Third Tractability Criterion With Negative Goals

## Source Statement (Verbatim)

In *Analyzing Search Topology Without Running Any Search: On the Connection Between Causal Graphs and $h^+$*, Journal of Artificial Intelligence Research 41 (2011), pp. 155–229 (Submitted 01/11; published 06/11; corrected 01/12; `arXiv:1401.3890v1`), Jörg Hoffmann defines the finite-domain variable planning model $(X, s_I, s_G, O)$, the optimal delete-relaxation heuristic $h^+$, exits, exit distance $\mathrm{ed}(s)$, monotone paths, and local minima in Section 2 (pp. 158–159).

In Section 9 (*Related Work*, p. 191), while comparing the scope of his results to prior tractable planning classes, Hoffmann writes:

> Finally, it is easy to see that, of Bylander’s (1994) three tractability criteria, those two allowing several effects do not imply the absence of local minima. For his third criterion, restricting action effects to a single literal and preconditions to positive literals (but allowing negative goals), we leave it as an open question whether or not local minima exist. We remark that this criterion does not apply in any benchmark we are aware of.

## Result

**Local minima do exist** (answering the open question by **disproving** the absence of local minima under Bylander's third criterion with negative goals).

In [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), we give:

1. A concrete 3-variable, 4-operator binary planning task $T_2$ ($X = \{z, p_1, p_2\}$, $D_x = \{0, 1\}$, $s_I = (0,0,0)$, $s_G = \{(p_1,1), (z,0)\}$) that is solvable and dead-end-free, where every operator has a single-literal effect and only positive preconditions, yet the initial state $s_I$ is a **strict local minimum** of $h^+$ ($h^+(s_0) = 2 < 3 = h^+(s_1)$ for its unique non-self-loop successor $s_1$, with $h^+$-profile $2 \to 3 \to 2 \to 1 \to 0$ and $\mathrm{ed}(s_I) = 2$).
2. An infinite family $T_k$ ($k \ge 2$, $k+1$ binary variables, $k+2$ operators) of solvable, dead-end-free instances satisfying the same criterion, where $s_I$ is a strict local minimum with $h^+(s_I) = 2$, unique non-self-loop successor $s_1$ having $h^+(s_1) = k + 1$ (unbounded bump $k - 1$), exit distance $\mathrm{ed}(s_I) = k$ (unbounded), and optimal plan length $h^*(s_I) = k + 2$.
3. Verification that the variant $T'_k$ obtained by removing $(z,1)$ from $\mathrm{pre}_{o_{\mathrm{del}}}$ (so $X_{\mathrm{pre}_o} \cap X_{\mathrm{eff}_o} = \emptyset$ for every operator) has the identical reachable state space and identical $h^+$ values, and verification that the standard Boolean compilation with explicit complementary propositions $\mathrm{pos}_x, \mathrm{neg}_x$ (p. 159) yields identical $h^+$ values at every reachable state.

## Scope & Non-Claims

- This result resolves the case explicitly stated on p. 191 (single-literal effects, positive preconditions, allowing negative goals). It does **not** claim local minima exist when goals are restricted to positive literals only (where delete effects are never needed in $S^+$).
- It does **not** affect any theorem in Hoffmann (2011) (in $T_k$, the support graph is a directed $(k+1)$-cycle, and under Hoffmann's definition on p. 167, $o_0$ and $o_1, \dots, o_k$ are not invertible while $o_{\mathrm{del}}$ is invertible with inverse $o_0$) or the paper's January 2012 errata (which addresses only Definitions 1 and 3 and Lemma 3).

## Verification

- Proof / construction: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
- Exact integer verifier: [verify.py](verify.py) (stdlib-only `ast`, `sys`; zero floats, divisions, modulo, powers, bit-shifts, or `AugAssign`; AST self-audited; run with `python3 -B -W error -u targets/hoffmann-jair3276-bylander-local-minima/verify.py`)
