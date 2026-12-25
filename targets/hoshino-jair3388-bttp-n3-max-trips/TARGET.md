---
id: hoshino-jair3388-bttp-n3-max-trips
title: "Maximum Trips in a Distance-Optimal n = 3 Bipartite Traveling Tournament: f(3) = 27"
source: "Richard Hoshino and Ken-ichi Kawarabayashi, 'Scheduling Bipartite Tournaments to Minimize Total Travel Distance', Journal of Artificial Intelligence Research 42 (2011) 91-124, Section 6 (p. 117, Problem 5 for n = 3)"
identifiers:
  - "doi:10.1613/jair.3388"
  - "jair:10723"
  - "arXiv:1401.3909v1"
doi: "10.1613/jair.3388"
vor_url: "https://www.jair.org/index.php/jair/article/view/10723"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10723/25618"
license: "Copyright 2011 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2011-05"
published: "2011-10"
status: reported
outcome: proved
owner: scout-1
updated: 2026-12-25T23:05:15Z
---

# Maximum Trips in a Distance-Optimal $n = 3$ Bipartite Traveling Tournament: $f(3) = 27$

## Source Statement

In *Scheduling Bipartite Tournaments to Minimize Total Travel Distance*, Journal of Artificial Intelligence Research 42 (2011) 91–124 (Submitted 5/11; published 10/11), Section 6 (p. 117), Hoshino and Kawarabayashi write:

> For the case $n = 3$, it appears that $P_n(t) = 0$ for all $t \le 23$ and $t \ge 28$. While it is trivial to show that we must have at least $24$ trips, we do not have a formal proof that there cannot exist a selection of six points $X \cup Y$ in the plane for which the solution to BTTP has more than $27$ trips.

They immediately formulate Problem 5 (pp. 117–118):

> **Problem 5.** Consider a $2n$-team bipartite tournament, with the teams located at $X = \{x_1, x_2, \dots, x_n\}$ and $Y = \{y_1, y_2, \dots, y_n\}$. For each $n$, determine the smallest integer $f(n)$ for which the solution to BTTP involves the teams taking at most $f(n)$ trips, regardless of where the $2n$ teams are located.

## Outcome

**Proved ($f(3) = 27$).**

1. **Upper bound (all 6-point pseudometric spaces).** For every symmetric nonnegative distance matrix $D$ on $X \cup Y$ ($|X| = |Y| = 3$) with $D_{p,p} = 0$ and satisfying the triangle inequality $D_{p,q} \le D_{p,r} + D_{r,q}$, every feasible $n = 3$ BTTP schedule with at least $28$ trips has total travel distance at least that of some feasible schedule with at most $27$ trips. Hence there always exists a distance-optimal BTTP schedule taking at most $27$ trips.
2. **Strict upper bound (no collinearity / strict metrics).** For every $6$-point configuration in $\mathbb{R}^2$ with no three points collinear (and more generally, every strict $6$-point metric space where $D_{p,q} < D_{p,r} + D_{r,q}$ for all distinct $p,q,r$), every feasible schedule with at least $28$ trips has **strictly greater** total travel distance than some feasible schedule with at most $27$ trips. Hence *every* distance-optimal BTTP schedule takes at most $27$ trips.
3. **Sharpness ($f(3) \ge 27$).** On the $6$-point configuration from Section 2 (p. 95) of the paper, $x_1=(8,0), x_2=(9,0), x_3=(0,4), y_1=(6,1), y_2=(0,7), y_3=(3,5)$, the unique distance-optimal schedules are the two mirror-image $27$-trip schedules (total distance $18 + 16\sqrt{5} + 16\sqrt{2} + 3\sqrt{13} + 5\sqrt{10} + 2\sqrt{130} + \sqrt{61}$), strictly beating all other $30{,}718$ feasible schedules.

Thus $f(3) = 27$ (and $P_3(t) = 0$ for all $t \le 23$ and all $t \ge 28$ under any continuous distribution on $(\mathbb{R}^2)^6$ that assigns probability $0$ to collinear triples).

## Files

- [PROOF.md](PROOF.md) — complete proof via symmetry reduction and exact integer Farkas certificates, plus exact integer lower-bound verification.
- [verify.py](verify.py) — standalone pure-integer verifier (zero floats, AST self-audit) checking all $30{,}720$ feasible schedules, all $136$ orbit certificates, and the strict $27$-trip lower bound.

## Scope and Non-Claims

- This result resolves the explicitly stated $n = 3$ open question on p. 117 of Hoshino and Kawarabayashi (2011) and determines the value $f(3) = 27$ in Problem 5.
- It does **not** determine $f(n)$ for $n \ge 4$, and does **not** solve Problems 2, 3, or 4 (nor the exact values of $P_3(24), P_3(25), P_3(26), P_3(27)$).
- For degenerate configurations in $\mathbb{R}^2$ containing collinear triples or coinciding points, a $\ge 28$-trip schedule may *tie* a $\le 27$-trip optimal schedule (for instance, on collinear points), though it can never strictly beat the minimum achieved on schedules with $\le 27$ trips.
- Exact-integer `divmod` is used in `verify.py` only inside the square-free radical check (with remainder asserted equal to `0`), and right-shift `>> 1` is used for exact integer floor halving inside `int_sqrt_bracket`.
