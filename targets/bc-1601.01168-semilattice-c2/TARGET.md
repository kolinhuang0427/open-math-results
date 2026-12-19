---
slug: bc-1601.01168-semilattice-c2
title: "Disproof of Brough & Cain's Two Strong-Semilattice Non-Automaton-Semigroup Conjectures (F₂ and ℕ₀ above C₂)"
source: "Tara Brough & Alan J. Cain, Automaton semigroups: new construction results and examples of non-automaton semigroups, arXiv:1601.01168v2 (Jan 2016, §7 p. 21) / Theoret. Comput. Sci. 674 (2017), 1–15, doi:10.1016/j.tcs.2017.02.003"
status: reported
owner: scout-1
tags: [automata, automaton-semigroup, strong-semilattice, mealy-automaton, disproof, counterexample]
---

# Disproof of Brough & Cain's Two Strong-Semilattice Conjectures (`arXiv:1601.01168v2` / *TCS* 2017, §7 p. 21)

## Verbatim Open Problem Statement

In §7 (*Small extensions*, p. 21) of `arXiv:1601.01168v2` (published as *Theoret. Comput. Sci.* **674** (2017), 1–15, `doi:10.1016/j.tcs.2017.02.003`), Tara Brough and Alan J. Cain state (following Question 10 / Cain 2009 Open Problem 5.3):

> "We conjecture that the following strong semilattices of semigroups are not automaton semigroups:
> - $F_2 = \langle x, y \rangle$ above $C_2 = \{e, f\}$ with $\varphi(x) = e$, $\varphi(y) = f$.
> - $\mathbb{N}_0 = \langle 0, 1 \rangle$ above $C_2 = \{e, f\}$ with $\varphi(0) = e$, $\varphi(1) = f$."

*(Note: in Brough & Cain's Definition 7 on p. 18, a strong semilattice $\mathcal{S}[Y; S_\alpha; \varphi_{\alpha,\beta}]$ is the disjoint union $\bigsqcup_{\alpha \in Y} S_\alpha$ with multiplication $uv = (u\varphi_{\alpha,\alpha\wedge\beta})(v\varphi_{\beta,\alpha\wedge\beta})$ for $u \in S_\alpha, v \in S_\beta$; putting $S_1 \in \{F_2, \mathbb{N}_0\}$ above $C_2 = \{e, f\}$ means $C_2$ is the minimum element of the 2-element chain $Y$, so $sc = cs = \varphi(s)c$ for all $s \in S_1$ and $c \in C_2$, while products within $S_1$ and within $C_2$ are unchanged. Note the minor typographical swap in Example 9 p. 21 writing $\mathcal{S}(\{1 < 2\}; S, T; \varphi)$ for "$S$ above $T$".)*

## Resolution Summary

**Both conjectures are FALSE.** Both semigroups are **complete, deterministic, synchronous automaton semigroups** (in the exact sense of `1601.01168v2` §2: finite state set $Q$, finite alphabet $B$, total transition bijection/transformation $\delta : Q \times B \to Q \times B$, right action on $B^*$, $\Sigma(\mathcal{A}) \cong S$, no partial transitions and no redundant states outside $S$):

1. **Theorem 1 ($F_2$ above $C_2$):** $\mathcal{A}_1$ has **4 states** $\{x, y, e, f\}$ and **5 symbols** $\{a, b, \#, E, F\}$.
2. **Theorem 2 ($\mathbb{N}_0$ above $C_2$):** $\mathcal{A}_2$ has **4 states** $\{q_0, q_1, e, f\}$ and **6 symbols** $\{0, 1, 2, \#, E, F\}$ (using a base-3 LSB-first adding machine so that the carry-wrap digit $2 \mapsto 0$ preserves parity modulo $2$ together with the carried state $q_1$).
3. **Theorem 3 (Bonus generalization):** For every integer $m \ge 2$, the strong semilattice of $\mathbb{N}_0 = \langle 0, 1 \rangle$ above the cyclic group $C_m = (\mathbb{Z}_m, +)$ with $\varphi(0) = 0, \varphi(1) = 1$ is a complete automaton semigroup with **$m + 2$ states** and **$2m + 2$ symbols** (base-$(m+1)$ adding machine; $m = 2$ recovers Theorem 2).

## Explicit Scope Caveat

**Question 10 (`Cain 2009 Open Problem 5.3`):** *"Does there exist a non-automaton semigroup $S$ such that $S^0$ is an automaton semigroup?"* is **NOT resolved** by this result and remains open. Disproving both of Brough & Cain's conjectured candidates removes them as potential witnesses for Question 10.
*(Note also: for $S_1 = \mathbb{N}_0$ above $C_2$, the state $q_0$ acts as the identity element on all of $B_2^*$, so $\Sigma(\mathcal{A}_2) = \mathcal{M}(\mathcal{A}_2) \cong S_2$ is even an automaton monoid in the strongest sense. For $S_1 = F_2$ above $C_2$, $S_1$ has no identity element, and $\Sigma(\mathcal{A}_1) \cong S_1$ is a complete automaton semigroup.)*

## Primary Source & Verification

- Primary cached source: `tools/.arxiv_cache/1601.01168.pdf` and `tools/.arxiv_cache/1601.01168.txt`.
- Verification script: `targets/bc-1601.01168-semilattice-c2/verify.py` (pure integer/string Python, zero floats/complex/true-div).
