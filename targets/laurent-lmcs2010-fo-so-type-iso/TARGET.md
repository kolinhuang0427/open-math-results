---
title: Equational Theory of Type Isomorphisms for Full Second-Order Classical Logic
source: Olivier Laurent, Game Semantics for First-Order Logic, Logical Methods in Computer Science 6(4:3), 2010, pp. 1-50
status: reported
outcome: disproved
owner: scout-1
updated: 2026-12-26T18:28:00Z
identifiers: [doi:10.2168/LMCS-6(4:3)2010, arXiv:1009.4400v2]
vor_url: https://lmcs.episciences.org/1130
vor_pdf_url: https://lmcs.episciences.org/1130/pdf
vor_pdf_sha256: 7fb1004edeee418c0112c88888553967347a42c17718430b866fee45a081a091
license: CC BY-ND 2.0
---

## Problem Statement

In *Game Semantics for First-Order Logic*, *Logical Methods in Computer Science* **6**(4:3), 2010 (published Oct. 20, 2010), Olivier Laurent constructs a sound and complete $\mu$-pointer game model for the Church-style first-order $\lambda\mu$-calculus (with $\land$, $\top$, $\to$, $\bot$, $\forall x$) and uses it (Section 4, pp. 31–33) to prove that the syntactic type isomorphisms up to $\beta\eta\mu\rho\theta$ equality (Table 2, p. 6) are completely axiomatized by the $12$ equations of **Table 3** (p. 6):
- $A \land (B \land C) = (A \land B) \land C$, $A \land \top = A$, $\top \land A = A$, $A \land B = B \land A$;
- $(A \land B) \to C = A \to (B \to C)$, $\top \to A = A$;
- $A \to (B \land C) = (A \to B) \land (A \to C)$, $A \to \top = \top$;
- $\forall x(A \land B) = \forall x A \land \forall x B$, $\forall x \top = \top$, $A \to \forall x B = \forall x(A \to B)$ ($x \notin A$), $\forall x \forall y A = \forall y \forall x A$.

Meanwhile, de Lataillade (*Ann. Pure Appl. Logic* **151**(2–3):115–150, 2008) axiomatized the type isomorphisms of propositional second-order classical logic ($\forall X$).

**Conjecture (Section 6, p. 38):** For **full second-order classical logic** (combining first-order quantifiers $\forall x$ and second-order quantifiers $\forall X$), the equational theory of syntactic type isomorphisms is the union of Table 3 (first-order) with de Lataillade's second-order equational theory, together with the mixed quantifier commutation equation
$$\forall x \forall X A = \forall X \forall x A.$$

## Key Context from the Paper

- **Proposition 1.2 and Table 4 (p. 7):** Orienting the first $10$ equations of Table 3 left-to-right strictly decreases the lexicographic measure $(\phi(A), \psi(A))$ (with $\phi(\top) = \phi(\bot) = \phi(X\vec{t}) = \psi(\top) = \psi(\bot) = \psi(X\vec{t}) = 2$, $\phi(A \land B) = 2(\phi(A)+1)\phi(B)$, $\phi(A \to B) = \phi(B)^{\phi(A)}$, $\phi(\forall x A) = \phi(A)^2$, $\psi(\forall x A) = 2\psi(A)$), yielding left-associated canonical forms.
- **Section 4 (pp. 31–33):** Completeness of Table 3 is established via zig-zag plays in the $\mu$-pointer game model (following Laurent's propositional method). Extending this to full second-order logic requires combining dynamic arenas for second-order instantiation with $\mu$-pointers and first-order instantiations (Section 6, p. 38).

## Result Summary

**Answer: DISPROVED (COUNTEREXAMPLE).** Full proof in [PROOF.md](PROOF.md).

Laurent's conjectured equational theory $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ (union of Table 3, de Lataillade `[dL08]` Fig. 2 & Fig. 4 / Laurent §6 p. 37, and $\forall x \forall X A = \forall X \forall x A$) is **strictly incomplete** for full second-order classical logic (with $k$-ary predicate quantifiers $\forall X^{(k)}$, $k \ge 2$, and standard comprehension $M\{\lambda z_1 \dots z_k.\, C\}$), and already for its pure intuitionistic $(\to, \forall x, \forall X^{(2)})$-fragment:

1. **Closed counterexample (Theorem 1):** The closed formulas
   $$A_1 := \forall x\,\forall y\,\forall X^{(2)}\,\bigl(X(x, y) \to X(x, x)\bigr), \qquad B_1 := \forall x\,\forall y\,\forall X^{(2)}\,\bigl(X(y, x) \to X(x, x)\bigr)$$
   are syntactically type-isomorphic ($f = \lambda a.\,\Lambda x.\,\Lambda y.\,\Lambda Y.\,a\{x\}\{y\}\{\lambda z_1 z_2.\,Y(z_2, z_1)\}$, $g$ symmetric; $g \circ f = \mathrm{id}_{A_1}$ and $f \circ g = \mathrm{id}_{B_1}$ by $\beta\beta_1\beta_2\eta_1\eta_2$). Yet every axiom of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ (both $\parr$-free and disjunctive versions) is sound in the $2$-element Boolean pre-Henkin model $\mathcal{H}$ ($D = \{0, 1\}$, $\mathcal{R}_2 = \{\{(0, 0), (0, 1)\}\}$, $\mathcal{R}_k = \{\emptyset\}$ for $k \neq 2$), where $\llbracket A_1 \rrbracket_{\mathcal{H}} = 1 \neq 0 = \llbracket B_1 \rrbracket_{\mathcal{H}}$ (witnessed at $(x, y) = (1, 0)$).
2. **Arity-by-arity independence (Theorem 2):** Every predicate-argument permutation schema $(\mathrm{Perm}_{k, \pi}) : \forall X^{(k)}\,A = \forall X^{(k)}\,A^\pi$ ($k \ge 2$, $\pi \in S_k$) is a valid syntactic isomorphism, yet for each $k \ge 2$ and $\pi \neq \mathrm{id}$ the pre-Henkin model $\mathcal{H}_{k, i_0}$ ($\mathcal{R}_m = \mathcal{P}(D^m)$ for $m \neq k$, $\mathcal{R}_k = \{\{d : d_{i_0} = 0\}\}$) validates $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}} \cup \bigcup_{m \neq k} (\mathrm{Perm}_{m, \sigma})$ while separating $A_{k, i_0}$ and $B_{k, i_0, \pi}$. Thus no extension of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ by finitely many permutation schemata $(\mathrm{Perm}_{m, \sigma})$ suffices.

## Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/laurent-lmcs2010-fo-so-type-iso/verify.py
```

Stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=7196
PRIMARY_COUNTEREXAMPLE_OK A1_H=1 B1_H=0 witness=(1, 0) red_steps=16
PRE_HENKIN_SOUNDNESS_OK prop_triples=8 quant_checks=72
ARITY_INDEPENDENCE_OK total_perms=32 non_id_separated=29 powerset_bij=(m2:16x2,m3:256x6)
ALL_CHECKS_PASSED
```

The script imports only `ast` and `sys` and uses only exact integer addition, subtraction, multiplication, and logical negation (zero floats, complex numbers, division, exponentiation, modulo, bitwise, or shift operations).

## Scope and Non-Claims

- This disproves Laurent's conjecture (*LMCS* **6**(4:3), 2010, §6, p. 38) for full second-order classical logic (with $k$-ary predicate quantifiers $\forall X^{(k)}$, $k \ge 2$, and standard comprehension substitution), in both its $\parr$-free and disjunctive ($\parr, \neg$) formulations.
- If second-order quantification is restricted solely to $0$-ary propositional variables $\forall X^{(0)}$ (excluding $k$-ary predicates for $k \ge 2$), the permutation group $S_0$ is trivial and our counterexample does not apply.
- No claim is made that $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}} \cup \{(\mathrm{Perm}_{k, \pi}) : k \ge 2, \pi \in S_k\}$ is complete for full second-order classical logic.
- This counterexample and proof have not been externally peer-reviewed and have not been formalized in Lean 4.
