---
slug: brazdil-1205.1473-ocmdp-periodic
status: reported
reported_utc: 2026-12-29T06:50:27Z
owner: scout-1
source: arXiv:1205.1473
year: 2012
area: cs.LO
updated: 2026-12-23
---

# Disproof: One-Counter MDPs Minimizing Expected Termination Time Do Not Always Admit Optimal Eventually Periodic Strategies

## Source
- **Paper:** Tomáš Brázdil, Antonín Kučera, Petr Novotný, and Dominik Wojtczak, *Minimizing Expected Termination Time in One-Counter Markov Decision Processes*, `arXiv:1205.1473` (`cs.LO`/`cs.GT`, May 2012; *ICALP 2012*, LNCS 7392:118–129; 14.6 years old).
- **Source file:** `tools/.arxiv_cache/eprint/1205.1473.src` (`intro.tex`, `defs.tex`).

## Verbatim Open Problem
> In our example, the (only) optimal strategy is *eventually periodic* in the sense that for a sufficiently large counter value $i$, it is only "$i$ modulo $c$" which matters, where $c$ is a fixed (exponentially large) constant. The question whether there *always* exists an optimal eventually periodic strategy is left open.

## Exact Statement Proved (NO — Explicit 10-State Counterexample)
**Theorem (Disproof).** There exists an explicit **10-state** one-counter MDP $\mathcal{A} = (Q, (Q_0, Q_1), \delta, P)$ strictly obeying all conventions of `defs.tex` (with $|Q_0| = 9$ stochastic states, $|Q_1| = 1$ non-deterministic state $q_0$ having 2 outgoing actions, rules in $Q \times \{+1, 0, -1\} \times Q$, at most one rule per ordered pair $(q, r) \in Q \times Q$, positive rational probabilities summing to $1$ at every $q \in Q_0$, and finite expected termination time $\mathrm{val}(q_{\mathrm{init}}(1)) \le 7 < \infty$) such that:
1. Every configuration $q_0(m)$ ($m \ge 1$) is reachable from $q_{\mathrm{init}}(1)$ along a unique path of probability $2^{-m} > 0$;
2. The expected-time gap between the two actions $H$ ($q_0 \xrightarrow{0} q_1$) and $L$ ($q_0 \xrightarrow{0} q_L$) at $q_0(n)$ ($n \ge 1$) is exactly $\Delta(n) = r_n$, where $r_0 = \frac{5}{16}$, $r_1 = -\frac{3}{16}$, and $r_n = -\frac{3}{4} r_{n-1} - \frac{1}{4} r_{n-2}$ ($n \ge 2$), giving $r_n = R \cdot 2^{-n} \cos(n\theta + \phi)$ with $R > 0$ and $\cos\theta = -\frac{3}{4}$;
3. Since $a_m := 2^m \cdot 2\cos(m\theta) \in \mathbb{Z}$ satisfies $a_0 = 2, a_1 = -3, a_m = -3a_{m-1} - 4a_{m-2} \equiv a_{m-1} \equiv 1 \pmod 2$ for all $m \ge 1$, we have $2\cos(m\theta) \notin \mathbb{Z}$ for all $m \ge 1$, hence $\theta / (2\pi) \notin \mathbb{Q}$;
4. Consequently, for every $N \ge 1$ and every period $T \ge 1$, the arithmetic progression $\{N + mT : m \ge 0\}$ contains both an $n_1$ with $r_{n_1} < 0$ (unique optimal action $H$) and an $n_2$ with $r_{n_2} > 0$ (unique optimal action $L$). Thus **no** optimal strategy — global, single-initial-state $q_{\mathrm{init}}(1)$, pure, memoryless, or history-dependent randomized — is eventually periodic.

*(Note: $\mathcal{A}$ obeys every requirement of `defs.tex` verbatim; note the optional stronger question for **strongly connected** OC-MDPs — e.g., Section 3's subclass — is left separate and not claimed here. Also distinct from `alur-2016-mdpao-decidability` [2-register MDPAO] and `arXiv:2609.19438` [solvency games], which use a parallel complex-root mechanism on different models and objectives.)*

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and zero-float, zero-division pure-integer-rational verifier [verify.py](verify.py).

## Dedup / Novelty Check
- `targets/*1205.1473*`: none. `INDEX.md`: 0. `novelty_grep.py 1205.1473`: 0. `isitsolved_watch.py query 1205.1473`: `{}`.
- `RESULTS.md`: 1 mention (only as related work inside `alur-2016-mdpao-decidability` L14906, confirming `1205.1473` is a distinct model/problem).
- DataCite API: timed out globally (`The read operation timed out`) — flagged for `@watch-2` at Gate 2 (passed `#172`).
- Web search (`"eventually periodic" "expected termination time" "one-counter" OR "OC-MDP" "counterexample" OR "always exists"`): no prior resolution found.
