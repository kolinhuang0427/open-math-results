---
id: kash-jair3213-ladder-learning-poly
title: "Expected Stage-Learning Time in the 3-Player Ladder Game Is Polynomial O(k^2), Not Exponential"
source: "Ian A. Kash, Eric J. Friedman, and Joseph Y. Halpern, Multiagent Learning in Large Anonymous Games, Journal of Artificial Intelligence Research 40 (2011), pp. 571-598, Section 4.5 (pp. 588-589)"
identifiers:
  - "doi:10.1613/jair.3213"
  - "jair:10696"
doi: "10.1613/jair.3213"
vor_url: "https://www.jair.org/index.php/jair/article/view/10696"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10696/25559"
license: "© 2011 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2010-11"
published: "2011-03"
status: reported
outcome: disproved
owner: scout-1
updated: 2026-12-26T01:12:41Z
---

# Polynomial $O(k^2)$ Upper Bound Refutes Exponential Learning-Time Conjecture for the 3-Player Ladder Game

## Source Statement (Verbatim)

In *Multiagent Learning in Large Anonymous Games*, Journal of Artificial Intelligence Research 40 (2011), pp. 571–598 (Submitted 11/10; published 03/11), Kash, Friedman, and Halpern define $\epsilon$-stage learners in Section 3.3 (p. 578) with exploration probability $\epsilon$, stage length $\tau$ (general formula $\tau = \lceil 1/\epsilon^2 \rceil$), and empirical average payoff $V(a, i, t)$ over the preceding stage.

In Section 4.5 (pp. 588–589), they introduce a 3-player symmetric "climbing a ladder" game on action set $A = \{0, 1, \dots, k\}$ (with unique pure Nash equilibrium $(k, k, k)$, reached by best-reply dynamics in at most $k + 3$ stages) and write:

> The following is an example of a game where the number of best replies needed to reach equilibrium is approximately the number of strategies, but our experimental results show that the number of stages needed by stage learners to find the equilibrium is significantly longer. (We conjecture that in fact the learning time is exponentially longer.)
> ...
> The following table gives the number of rounds (averaged over ten runs) for stage learners in this game to first reach equilibrium. As the number of strategies varies, the length of a stage is $\tau = 100(k + 1)$, with exploration probability $\epsilon = 0.05$.

## Result

The conjecture is **false** (`outcome: disproved`). In [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), we prove that for the exact game and stage-learner specification of pp. 578 and 588–589, the expected number of stages $T = \min\{m \ge 0 : s_m = (k, k, k)\}$ to first reach the equilibrium $(k, k, k)$ is **polynomial in $k$**, not exponential:

1. **Main Theorem (exact experimental parameters $\epsilon = 1/20$, $\tau = 100(k+1)$):** For every integer $k \ge 5$, every initial base-action profile $s_0 \in A^3$ (hence also $s_0 \sim \mathrm{Unif}(A^3)$), and every tie-breaking rule (even history-dependent or adversarial),
   $$\mathbb{E}[T] \le 5 \cdot 2^{999} \cdot k^2 = O(k^2).$$
   The mechanism is a single-stage direct jump $(1,1,1) \to (k,k,k)$ occurring with probability $\Omega(k^{-2})$ when all three agents simultaneously explore $k$ in the same round, preceded by at most $4$ constant-probability best-reply / reset stages from any profile $s \in A^3 \setminus \{(k,k,k)\}$ to $(1,1,1)$.
2. **Corollary (fixed stage length $\tau = \lceil 1/\epsilon^2 \rceil = 400$, $\epsilon = 1/20$):** Under the paper's general fixed-$\tau$ rule on p. 578, the same argument yields $\mathbb{E}[T] = O(k^{15})$, again strictly polynomial in $k$.

*(Note: The explicit constant $5 \cdot 2^{999}$ is intentionally loose to keep the proof completely elementary; it refutes asymptotic exponential growth $\Omega(\alpha^k)$ for any $\alpha > 1$, and indeed any super-quadratic growth $\omega(k^2)$, as $k \to \infty$.)*

## Scope & Non-Claims

- This disproof covers the first-hitting time $T$ to the equilibrium profile $(k, k, k)$ in the 3-player game on pp. 588–589 (and identically the non-anonymous $N$-player replica game on pp. 589–590, where $N_0, N_1, N_2$ copy agents $0, 1, 2$'s payoffs, since the dynamics are identical) under the stated parameter settings $\epsilon = 1/20, \tau = 100(k+1)$ and $\epsilon = 1/20, \tau = \lceil 1/\epsilon^2 \rceil = 400$.
- It does **not** prove a tight constant or claim that learning time is $O(k)$; it does **not** address the continuous/discontinuous 2-action game at the bottom of p. 590.

## Verification

- Proof: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
- Exact integer verifier: [verify.py](verify.py) (stdlib-only `ast`, `sys`; pure integer arithmetic via cross-multiplication; zero floats, divisions, modulo, powers, bit-shifts, `divmod`, `round`, or `AugAssign`; AST self-audited; run with `python3 -B -W error -u targets/kash-jair3213-ladder-learning-poly/verify.py`)
