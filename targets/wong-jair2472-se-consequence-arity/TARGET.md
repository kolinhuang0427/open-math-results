---
id: wong-jair2472-se-consequence-arity
title: "Unbounded-Arity Inference Rules Are Required for SE-Consequence"
source: "Ka-Shu Wong, 'Sound and Complete Inference Rules for SE-Consequence', Journal of Artificial Intelligence Research 31 (2008) 205-216, Section 4, Example 1 (pp. 208-209)"
identifiers:
  - "doi:10.1613/jair.2472"
  - "jair:10531"
doi: "10.1613/jair.2472"
vor_url: "https://www.jair.org/index.php/jair/article/view/10531"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10531/25218"
license: "© 2008 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2007-10"
published: "2008-01"
status: reported
outcome: proved
owner: scout-1
updated: 2026-12-25T22:32:30Z
---

# Unbounded-Arity Inference Rules Are Required for SE-Consequence

## Source Statement

In *Sound and Complete Inference Rules for SE-Consequence*, Journal of Artificial Intelligence Research 31 (2008) 205–216 (Submitted 10/07; published 01/08), Section 4, Example 1 (pp. 208–209), Wong defines a sound and complete calculus for SE-consequence ($\models_s$) on propositional disjunctive logic programs (rules $A \leftarrow B, \mathrm{not}\, C$ over a fixed set of atoms $\mathcal{A}$), consisting of `TAUT`, `CONTRA`, `NONMIN`, `WGPPE`, and the unbounded-arity rule `S-HYP`. Examining the 3-rule program
$$r_1 : a \leftarrow \mathrm{not}\, x, \qquad r_2 : a \leftarrow \mathrm{not}\, y, \qquad r_3 : \leftarrow x, y$$
and its SE-consequence $s : a \leftarrow$, Wong writes (p. 209):

> We observe that $t$ is weaker than $s$. This suggests that it may not be possible to derive $s$ using only binary inference rules. However, it is still an open question as to whether $n$-ary rules are indeed required.

(He also notes on p. 207 that binary resolution-style calculi for the logic of here-and-there exist, *"However, Example 1 suggests that this cannot be applied to SE-consequence, seemingly because it takes one outside the logic fragment corresponding to disjunctive logic programs."*)

## Outcome

**Yes (proved — unbounded-arity rules are strictly required).** For every integer $n \ge 1$ and every set of atoms $\mathcal{A}$ containing at least $n + 1$ distinct atoms $U_n = \{a, x_1, \dots, x_n\}$, let
$$P_n := \{r_i : a \leftarrow \mathrm{not}\, x_i \mid 1 \le i \le n\} \cup \{r_{n+1} : \leftarrow x_1, \dots, x_n\}.$$
1. $P_n \models_s (a \leftarrow)$ (and Wong's `S-HYP` derives $a \leftarrow$ from $P_n$ in a single $(n+1)$-premise step).
2. For **every** collection $\mathcal{R}$ of sound SE-consequence inference rules on disjunctive logic programs over $\mathcal{A}$ (allowing arbitrary schematic or non-uniform rules, $0$-ary axioms, and arbitrary fresh atoms in $\mathcal{A} \setminus U_n$) such that every rule instance has **at most $n$ premises**, we have $P_n \not\vdash_{\mathcal{R}} (a \leftarrow)$.

In particular:
- Setting $n = 2$ proves Wong's Example 1 claim: **no** set of sound binary (at most $2$-premise) inference rules on disjunctive logic programs can derive $a \leftarrow$ from $P_2 = \{a \leftarrow \mathrm{not}\, x,\; a \leftarrow \mathrm{not}\, y,\; \leftarrow x, y\}$.
- Over any infinite set of atoms $\mathcal{A}$, **no** sound calculus of bounded arity is complete for SE-consequence, and restricting all rules of Wong's calculus (including `WGPPE` at $k = 1$ and `S-HYP` for all $k \ge 1$) to at most $k$ total premises yields a strict infinite hierarchy $\vdash_1 \subsetneq \vdash_2 \subsetneq \vdash_3 \subsetneq \cdots \subsetneq \vdash_s$ (tight at every $k$: $P_k$ separates arity $k$ from arity $k+1$).

## Files

- [PROOF.md](PROOF.md) — complete elementary proof (substitution projection $\theta$ eliminating fresh atoms $\mathcal{A} \setminus U_n$, exact invariant $\mathcal{C} = \{r : P_n \models_s r\} \setminus \mathcal{F}$, and two-case SE-model separation argument), plus tightness via $(n+1)$-ary `S-HYP`.
- [verify.py](verify.py) — standalone pure-integer verifier (zero floats, AST self-audit) checking: (1) $P_n \models_s (a \leftarrow)$ and minimality of $P_n$ (every $n$-rule subset fails to entail $a \leftarrow$) for $n = 1, \dots, 5$; (2) exact full closure $\mathrm{cl}_n(P_n)$ under ALL sound $n$-ary SE-consequence rules over $U_n$ for $n = 1$ ($\mathrm{cl}_1(P_1) \subsetneq \mathcal{C}_1$, disjoint from $\mathcal{F}_1$) and $n = 2$ ($\mathrm{cl}_2(P_2) = \mathcal{C}_2$, exact missing set $\mathcal{F}_2 = \{a; H' \leftarrow\}$); (3) exhaustive check of the $\theta$-projection lemma over $U_n \cup \{w\}$ for $n = 1, 2$; (4) exact verification of Facts (a)–(c) and the Case 1 / Case 2 separating model $(\emptyset, Y)$ on all $t$-tuples in $\mathcal{C}_n$ ($n = 1, 2$) and all behavioral-class $t$-tuples in $\mathcal{C}_3$ ($n = 3$).

## Scope and Non-Claims

- This result applies to inference rules operating strictly within propositional **disjunctive logic programs** (rules of the form $A \leftarrow B, \mathrm{not}\, C$ with $A, B, C \subseteq \mathcal{A}$), which is the exact setting of Wong (2008). It does **not** contradict unary/binary calculi for richer languages that allow negation in rule heads or nested expressions (e.g., full here-and-there logic or Bochman–Lifschitz rules with negative heads).
- Because the proof rules out *every* set of sound rules of arity $\le n$ (even infinite or non-computable sets, and even rules using auxiliary atoms outside $U_n$), it holds under both schematic and non-schematic definitions of "inference rule".
- For a fixed *finite* set of atoms $\mathcal{A}$ with $|\mathcal{A}| = m \ge 2$, the proof shows arity at least $m$ is strictly necessary (take $n = m - 1$); it does not rule out complete calculi of arity $m$ (or $m + 1$) tailored to a fixed finite vocabulary of size $m$.
