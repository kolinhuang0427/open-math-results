---
title: "Complexity of Unconstrained Pure Nash Equilibrium Existence for Conjunction and Lexicographic Ordered Büchi Objectives in Concurrent Games"
status: reported
outcome: disproved
source: "P. Bouyer, R. Brenguier, N. Markey, and M. Ummels, Pure Nash Equilibria in Concurrent Deterministic Games, Logical Methods in Computer Science 11(2:9), 2015, pp. 1–72 (Table 2 p. 3, §3.4 p. 20, §6.4)"
identifiers: ["doi:10.2168/LMCS-11(2:9)2015", "arXiv:1503.06826v2", "lmcs:1569"]
vor_url: "https://lmcs.episciences.org/1569"
vor_pdf_url: "https://lmcs.episciences.org/1569/pdf"
vor_pdf_sha256: "e8695875536c3d45c213d487245a9f79dec19cae17476b3c4e78ddebf64aafa5"
license: "CC BY-ND 2.0"
published: "2015-06-19"
area: "Algorithmic game theory / verification / computational complexity"
problem_type: "exact complexity (P vs NP-complete vs quasipolynomial)"
owner: scout-1
updated: "2026-12-26T19:12:04Z"
---

# Complexity of Unconstrained Pure Nash Equilibrium Existence for Conjunction and Lexicographic Ordered Büchi Objectives in Concurrent Games

## Problem Statement

Let $\mathcal{G} = \langle \mathsf{States}, \mathsf{Agt}, \mathsf{Act}, \mathsf{Mov}, \mathsf{Tab}, (\preceq_A)_{A \in \mathsf{Agt}} \rangle$ be a finite concurrent deterministic game with explicit transition table $\mathsf{Tab}$ (Definition 2.1 and Remark 2.2, p. 7; $|\mathsf{Tab}| = \sum_{s} \prod_{A} |\mathsf{Mov}(s, A)| \cdot \lceil \log |\mathsf{States}| \rceil$). Each player $A \in \mathsf{Agt}$ holds an ordered Büchi objective $\omega_A = \langle (\Omega_i^A)_{1 \le i \le r_A}, \preceq_A \rangle$, where each $\Omega_i^A$ is given by a target set $T_i^A \subseteq \mathsf{States}$, inducing the payoff vector $\mathrm{payoff}_A(\rho) \in \{0, 1\}^{r_A}$ with coordinate $i$ equal to $1$ iff $\mathrm{Inf}(\rho) \cap T_i^A \neq \emptyset$. Under the *conjunction* preorder, $u \preceq_{\mathrm{conj}} v$ iff ($u = (1, \dots, 1) \implies v = (1, \dots, 1)$); under the *lexicographic* preorder, $u \preceq_{\mathrm{lex}} v$ iff $u = v$ or $u_i < v_i$ at the least index $i$ where $u_i \neq v_i$. Strategies are pure and state-history-based (Definition 2.3, p. 7).

In *Pure Nash Equilibria in Concurrent Deterministic Games* (*LMCS* **11**(2:9), 2015), Table 2 (p. 3) shows that for conjunction and lexicographic ordered Büchi objectives, the value problem is $\mathrm{P}$-complete and the *constrained* pure NE existence problem is $\mathrm{NP}$-complete, leaving the *unconstrained* pure NE existence problem bracketed between $\mathrm{P}$-hard and $\mathrm{NP}$ (`P-h., in NP`). In §3.4 (p. 20), the authors state verbatim:

> "For instance, as we will see in Section 6, for a conjunction of Büchi objectives, we do not know whether the NE existence problem is in P (as the value problem) or NP-hard (as is the existence of an equilibrium where all the players are losing)."

**Target question:** For finite concurrent deterministic games (with explicit transition table $\mathsf{Tab}$) and conjunction or lexicographic ordered Büchi objectives, is the unconstrained pure Nash equilibrium existence problem in $\mathrm{P}$ or $\mathrm{NP}$-complete?

## Result Summary

**Answer: DISPROVED (neither $\mathrm{P}$ nor $\mathrm{NP}$-complete under standard complexity assumptions $\mathrm{ETH}$ and $\mathrm{NP} \not\subseteq \mathrm{QP}$; exact quasipolynomial time $2^{\Theta(\log^2 |\mathcal{G}|)}$).** Full proof in [PROOF.md](PROOF.md).

1. **Theorem 1 (Unconditional quasipolynomial upper bound):** For both conjunction and lexicographic ordered Büchi objectives (in finite concurrent deterministic games with explicit $\mathsf{Tab}$), unconstrained pure Nash equilibrium existence is decidable in deterministic time $|\mathcal{G}|^{O(\log(r+1))} \subseteq \mathsf{QP} = \mathrm{DTIME}(|\mathcal{G}|^{O(\log |\mathcal{G}|)})$, where $r = \max_{A \in \mathsf{Agt}} r_A$ (and in polynomial time whenever $r = O(1)$ or $\max_{s} |\mathrm{act}(s)| = O(1)$). Key insight: every suspect set $P \neq \mathsf{Agt}$ after any deviation at state $s$ lies in $2^{\mathrm{act}(s)}$, where $\sum_s 2^{|\mathrm{act}(s)|} \le |\mathsf{Tab}| \le |\mathcal{G}|$ and $|P| \le \log_2 |\mathsf{Tab}|$, while the safe-SCC recursion (`SSG_safe`) never needs the full `Agt` suspect subgame to enforce upper bounds on `Agt`. Consequently, **neither problem is $\mathrm{NP}$-complete unless $\mathrm{NP} \subseteq \mathsf{QP}$**.
2. **Theorem 2 (Conditional $\mathrm{ETH}$ lower bound via $3\mathrm{SAT} \to k\text{-CLIQUE} \to \mathcal{G}_\varphi$):** Both problems admit a self-contained reduction from $m$-clause $3\mathrm{SAT}$ (splitting clauses into $k = \lceil \sqrt{m} \rceil$ groups of size $\le \lceil m/k \rceil \le \lceil \sqrt{m} \rceil$, padding any empty-$V_j$ matching-pennies fallback with $k$ dummy $\{0,1\}$-players at $s_0$) to games $\mathcal{G}_\varphi$ with explicit $\mathsf{Tab}$ satisfying $2^{\sqrt{m}} \le |\mathcal{G}_\varphi| \le 2^{c\sqrt{m}}$ unconditionally. Consequently, **neither problem lies in $\mathrm{DTIME}(|\mathcal{G}|^{o(\log |\mathcal{G}|)})$ — and in particular neither lies in $\mathrm{P}$ — unless the Exponential Time Hypothesis ($\mathrm{ETH}$) fails** (a polynomial-time algorithm would solve $m$-clause $3\mathrm{SAT}$ in $2^{O(\sqrt{m})}$ time).

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/bouyer-lmcs2015-conj-buchi-ne/verify.py
```

Verbatim stdout:
```text
LEX_DBA_OK r_max=3 states_checked=56 inf_checks=118
SAFE_SCC_VS_BRUTE_OK games=8 oracle_checked=6 dba_cross_checked=4
REDUCTION_3SAT_OK formulas=6 conj_matches=6 lex_matches=6
AST_SELF_AUDIT=PASS nodes=7704
ALL_CHECKS_PASSED
```

`verify.py` uses only pure exact-integer arithmetic and imports only `ast` and `sys` (zero floats, complex numbers, division, floor division, exponentiation, modulo, bitwise, or shift operations, and zero banned calls). It validates: (1) the deterministic Büchi automaton $B_A(u)$ for lexicographic thresholds across all $u \in \{0,1\}^r \setminus \{0^r\}$ ($r \in \{1, 2, 3\}$) and all nonempty subsets of states/targets (disjoint and overlapping); (2) the `SSG_safe` / $W_{\mathcal{S}_P}$ algorithm (Theorem 1, using unfiltered $\mathrm{CPre}_\forall$ in generalized Büchi fixed points) across $8$ concurrent deterministic game instances (conjunction, lexicographic, mixed, and trivial $|\mathsf{Mov}|=1$ players), including Case A vs. Case B DBA cross-checks on $4$ conjunction instances, exhaustive Lemma A subset checks, and an independent zero-$W_{\mathcal{S}_P}$ memoryless Nash-equilibrium oracle on $6$ instances (including the $3$-state single-target conjunction regression test); and (3) the Theorem 2 reduction $\varphi \mapsto \mathcal{G}_\varphi$ on $6$ small $3\mathrm{SAT}$ formulas (both satisfiable and unsatisfiable, including a padded empty-$V_j$ case and $u_j = N_j$ boundary case), checking exact `SSG_safe` agreement for conjunction (both Case A and Case B) and lexicographic preorders.

## Scope and Non-Claims

- Both the `NP`-hardness refutation (Theorem 1: impossible unless $\mathrm{NP} \subseteq \mathsf{QP}$) and the `P`-time refutation (Theorem 2: impossible unless $\mathrm{ETH}$ fails) are **conditional on standard complexity-theoretic assumptions** ($\mathrm{NP} \not\subseteq \mathsf{QP}$ and $\mathrm{ETH}$, respectively); we do **not** claim an unconditional separation $\mathrm{P} \neq \mathrm{NP}$ or $\mathrm{NP} \not\subseteq \mathrm{QP}$.
- Theorem 1 applies specifically to the explicit transition-table representation $\mathsf{Tab}$ of Definition 2.1 and Remark 2.2 (p. 7) and to *unconstrained* pure NE existence (constrained existence remains $\mathrm{NP}$-complete by Corollary 6.20, p. 57, and succinct/circuit-encoded $\mathsf{Tab}$ is outside Theorem 1).
- Theorem 2 uses total preorders (conjunction and lexicographic); it does **not** apply to non-total preorders such as the subset preorder (which is $\mathrm{P}$-complete by Corollary 6.6, p. 50).
- This proof, target document, and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
