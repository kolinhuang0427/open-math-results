---
id: domshlak-jair2817-encoding-b-abstraction
title: "Variable Domain Abstraction Strictly Reduces Resolution Complexity in Encoding (B) (and Separates (B) from (A))"
source: "Carmel Domshlak, Jörg Hoffmann, and Ashish Sabharwal, Friends or Foes? On Planning as Satisfiability and Abstract CNF Encodings, Journal of Artificial Intelligence Research 36 (2009), pp. 415-469, Section 4.1 (pp. 448, 451)"
identifiers:
  - "doi:10.1613/jair.2817"
  - "jair:10632"
doi: "10.1613/jair.2817"
vor_url: "https://www.jair.org/index.php/jair/article/view/10632"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10632/25422"
license: "© 2009 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2009-03"
published: "2009-12"
status: reported
outcome: disproved
owner: scout-1
updated: 2026-12-26T00:55:55Z
---

# Refutation of Theorem 4.2 Analogue for Encoding (B), Affirmative Answer to (*), and Refutation of (**)

## Source Statement (Verbatim)

In *Friends or Foes? On Planning as Satisfiability and Abstract CNF Encodings*, Journal of Artificial Intelligence Research 36 (2009), pp. 415–469 (Submitted 03/09; published 12/09), Domshlak, Hoffmann, and Sabharwal study whether planning-task abstractions can shorten resolution refutations ($\mathrm{RC}(\phi)$, the minimum number of resolution steps, Section 2.3, p. 427) of Graphplan-based CNF encodings (A)–(D) (Section 2.2, pp. 425–426). Theorem 4.2 (p. 443) proves $\mathrm{RC}(\phi) \le \mathrm{RC}(\phi^\sigma)$ for encoding (A) under variable domain abstraction (Definition 2.2, p. 430).

In Section 4.1 (p. 448), they write:

> It is an open question whether an analogue of Theorem 4.2 holds for encoding (B), and whether an analogue of Theorem 4.3 holds for encoding (D).
> ...
> In particular, consider the case where we have two actions in $\mathcal{P}$, action $a$ with precondition $p$ and action $a'$ with precondition $p'$. This gives us the clauses $\{\neg a, p\}, \{\neg a', p'\}$ in $\phi$ and the clauses $\{\neg a, p\}, \{\neg a', p\}$ in $\phi^\sigma$. Now, $\phi^\sigma$ does not distinguish between the achievers of $p$ and those of $p'$, so there is no problem in that regard. But can the fact that the two clauses now share a literal—which they don't in $\phi$—be exploited to obtain shorter resolution refutations? This is an open question; we discuss its implications in a little more detail at the end of this sub-section.

At the end of Section 4.1 (p. 451), they formalize this as:

> **(\*)** *Can resolution fruitfully exploit this increased linkage?*
> ...
> **(\*\*)** *Whatever one can do with encoding (B), one can easily simulate with encoding (A).*
>
> If statement (\*\*) is true, then the answer to question (\*) has to be "no", because a "yes" answer would contradict Lemma 4.12. ... A definite answer to (\*) is left open for future research.

## Outcome

**Disproved (no analogue of Theorem 4.2 holds for encoding (B); answer to (\*) is YES with a quadratic separation; (\*\*) is FALSE).**

For every integer $k \ge 3$, we construct an explicit propositional STRIPS planning task $P_k$ ($8 + 6k$ facts, $6k + 7$ actions, $\mathrm{add}(a) \cap \mathrm{del}(a) = \emptyset$) and a sequence $\sigma_k$ of $3(k - 1)$ valid single-pair variable domain abstractions (Definition 2.2, p. 430; creating zero duplicate actions and zero new direct interferences), with horizon $b = 2 < 3 = n$ (where $n = 3$ is the shortest parallel plan length in both $P_k$ and $P_k^{\sigma_k}$; sequential length is $5$), such that for encodings (B) and (D) (and encoding (A) on $P_k^{\sigma_k}$):

1. **Lower bound on original encodings (B) and (D) (general resolution):**
   $$\mathrm{RC}(\phi_B) \ge 3k^2 + 2 \qquad \text{and} \qquad \mathrm{RC}(\phi_D) \ge 3k^2 + 2.$$
   (Proved via $3k^2 + 3$ pairwise-disjoint essential clause bundles, verified by explicit satisfying assignments.)
2. **Upper bound on abstracted encodings (B) and (D):**
   $$\mathrm{RC}(\phi_B^{\sigma_k}) \le 3k + 18 \qquad \text{and} \qquad \mathrm{RC}(\phi_D^{\sigma_k}) \le 3k + 18.$$
   (Via an explicit, machine-checked $(3k + 18)$-step resolution refutation using only goal clauses, effect clauses of $g_u(2)$, precondition clauses on the glued facts $p_{u,0}(1)$ and $q_u(1)$, and fact mutexes at layer $1$; hence the same proof holds verbatim in both $\phi_B^{\sigma_k}$ and $\phi_D^{\sigma_k}$. Unfolding yields a tree-like refutation of size $O(k)$ as well.)
3. **Consequences for all $k \ge 3$:** Already at $k = 3$, $\mathrm{RC}(\phi_B) \ge 29 > 27 \ge \mathrm{RC}(\phi_B^{\sigma_k})$, refuting the analogue of Theorem 4.2 (and Lemma 4.12) for encoding (B), answering (\*) affirmatively, and refuting even any constant-factor bound $\mathrm{RC}(\phi_B) \le c \cdot \mathrm{RC}(\phi_B^{\sigma_k})$ (separation $\Omega(k^2)$ vs. $O(k)$). Moreover, for encoding (A) on the abstracted task $P_k^{\sigma_k}$, the same $3k^2 + 3$ disjoint bundles give $\mathrm{RC}(\phi_A^{\sigma_k}) \ge 3k^2 + 2 > 3k + 18 \ge \mathrm{RC}(\phi_B^{\sigma_k})$, refuting (\*\*) (linear simulation of (B) by (A)) as well.

## Files

- [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) — complete self-contained proof of $P_k$, $\sigma_k$, persistent mutexes at the planning-graph fixpoint, $n = 3 > b = 2$, the $\ge 3k^2 + 2$ general-resolution lower bound, the explicit $(3k + 18)$-step refutation (plus tree-like $O(k)$ remark), and the corollary refuting (\*\*).
- [verify.py](verify.py) — standalone pure-integer verifier (zero floats, zero divisions, zero modulo, zero exponentiation, zero bit-shifts, AST self-audit) constructing the exact planning graphs, fixpoint persistent mutexes, chained Definition 2.2 steps, CNF formulas (A), (B), (D), exact $(3k + 18)$-step refutation, and all $3k^2 + 3$ disjoint essential-bundle witnesses for $k = 2, 3, 4, 5, 7, 10$.

## Scope and Non-Claims

- This result refutes the analogue of Theorem 4.2 (and Lemma 4.12) for encoding (B), answers (\*) affirmatively with a quadratic $\Omega(k^2)$ vs. $O(k)$ separation (for both (B) and (D), without converting any indirect mutex into a direct one), and shows (\*\*) fails with the same $\Omega(k^2)$ vs. $O(k)$ separation between $\phi_A^{\sigma_k}$ and $\phi_B^{\sigma_k}$.
- It does **not** refute the analogue of Theorem 4.3 for encoding (D) ($\mathrm{RC}(\phi_D) \le \mathrm{RC}(\phi_D^{\sigma_k}) + M$), because in Lemma 4.14 (p. 449), $M$ counts the resolution steps needed to derive *all* indirect action mutexes of $\phi_B$ from $\phi_D$, which is $\Theta(k^2)$ in $P_k$. (It does invalidate the paper's proposed proof strategy for Theorem 4.3 on (D) via a Lemma 4.12 analogue for (B).)
- It does **not** determine whether an *exponential* (or super-polynomial) improvement is possible under variable domain abstraction for encodings (B) or (D) (p. 454), nor whether (\*\*) fails exponentially.
- `verify.py` uses pure exact logic/integer operations only (`ast` and `sys`), with zero floats, divisions, modulo, exponentiation, or bit-shifts.
