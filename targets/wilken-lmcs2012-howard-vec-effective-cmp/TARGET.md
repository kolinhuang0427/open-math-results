---
title: "Effectiveness of Ordinal-Vector Comparison Relations in Wilken–Weiermann's Howard Assignment"
status: reported
outcome: disproved
source: "G. Wilken and A. Weiermann, Derivation Lengths Classification of Gödel's T Extending Howard's Assignment, Logical Methods in Computer Science 8(1:19), 2012, pp. 1–44 (§2.2, p. 18)"
identifiers: ["doi:10.2168/LMCS-8(1:19)2012", "arXiv:1203.0115v2", "lmcs:1073"]
vor_url: "https://lmcs.episciences.org/1073"
vor_pdf_url: "https://lmcs.episciences.org/1073/pdf"
vor_pdf_sha256: "0472627de8ff9023680916fa1fd1acd1158f028a89835f52df2cfa37e588039f"
license: "CC BY-ND 2.0"
published: "2012-03-06"
area: "Proof theory / ordinal notation systems / term rewriting"
problem_type: "decidability / effective characterization"
owner: scout-1
updated: "2026-12-26T18:41:23Z"
---

# Effectiveness of Ordinal-Vector Comparison Relations in Wilken–Weiermann's Howard Assignment

## Problem Statement

In §2.1–§2.2 (pp. 14–18) of *Derivation Lengths Classification of Gödel's T Extending Howard's Assignment* (*LMCS* **8**(1:19), 2012), Wilken and Weiermann define:

- The set $\mathcal{O}$ of ordinal terms generated from ordinal variables $\mathcal{O}_{\mathcal{V}}$ (grouped into typed variable vectors $\mathbf{x}^\sigma = \langle x_0, \dots, x_{\operatorname{lv}(\sigma)}\rangle$) and constants $0, 1, \omega$ via $f + g$, $2^f \cdot g$, and $\psi(\omega \cdot f + g)$ (Def. 2.1, p. 14).
- Their closed interpretation below $\varepsilon_0$ (Def. 2.4, p. 16), interpreting $+$ as Hessenberg natural sum $\oplus$, $\cdot$ as Hessenberg natural product $\otimes$, $2^{\omega\cdot\alpha_0+n} = \omega^{\alpha_0}\cdot 2^n$, norm $\operatorname{no}(0)=0$, $\operatorname{no}(\omega^{\alpha_1}+\dots+\omega^{\alpha_n}) = n + \sum_{r=1}^n \operatorname{no}(\alpha_r)$, and collapsing function
  $$\psi(\alpha) = \max\bigl(\{0\} \cup \{\psi(\beta)+1 \mid \beta < \alpha \land \operatorname{no}(\beta) \le \Phi(\operatorname{no}(\alpha))\}\bigr),$$
  where $\Phi : \omega \to \omega$ is a sufficiently fast-growing primitive recursive function (e.g., $\Phi(x) = F_5(x+100)$, with $F_0(x)=2^x$ and $F_{k+1}(x) = F_k^{x+1}(x)$).
- The class $\mathcal{B} \subseteq \mathcal{O}^{<\omega}$ of closed vectors (Def. 2.6, p. 17) defined simultaneously by $\mathcal{B}_i \subseteq \mathcal{O}$: $1 \in \mathcal{B}_i$; $\omega \in \mathcal{B}_i$ ($i \ge 1$); $f, g \in \mathcal{B}_i \implies f+g \in \mathcal{B}_i$; $f \in \mathcal{B}_{i+1}, g \in \mathcal{B}_i \implies 2^f\cdot g \in \mathcal{B}_i$ ($i \ge 1$); $f \in \mathcal{B}_1, g \in \mathcal{B}_0, \operatorname{no}(f) \le F_2(g) \implies \psi(\omega\cdot f + g) \in \mathcal{B}_0$; and $h \in \mathcal{B}_0 \implies h \in \mathcal{B}_i$ ($i \ge 1$). A closed vector $\mathbf{f}$ has *bounded norm* if $\operatorname{no}(f_i) \le \operatorname{no}(f_0)$ for every $i$ (Def. 2.5, p. 17).
- The extensional comparison relations (Defs. 2.7–2.8, pp. 17–18): $f \prec g$ iff $\chi(f) < \chi(g)$ for every substitution $\chi$ assigning each variable vector $\mathbf{x}$ occurring in $f$ or $g$ to a bounded-norm element of $\mathcal{B}$ (analogously $\preceq$, $=$, comparisons of $\operatorname{no}(f)$ and $F_i(f)$ for $f \prec \omega$, and vector orders $\mathbf{f} \prec \mathbf{g} :\Leftrightarrow f_0 \prec g_0 \land \forall i > 0\, f_i \preceq g_i$, $\mathbf{f} \preceq \mathbf{g} :\Leftrightarrow \forall i\, f_i \preceq g_i$).

Immediately after Definition 2.8 (p. 18), the authors state:

> "Note that all comparison relations defined in this subsection are transitive, but in general not total. We conjecture that there is a way to make the comparison relations introduced here effective, however, as we do not need such effectiveness in order to achieve our results, we stay with the above elegant comparison notion."

**Target questions (YES/NO):**
1. Is the extensional relation $f \prec g$ (together with $\preceq$, $=$, and their norm/vector extensions in Definitions 2.7–2.8) decidable on $\mathcal{O}$ and $\mathcal{O}^{<\omega}$ (for a fixed primitive recursive $\Phi$, e.g. $x \mapsto F_5(x+100)$)?
2. Failing direct decidability of Definition 2.7, does there exist a decidable (effective) transitive relation $\prec^*$ (with $\preceq^*, =^*$) refining $\prec$ on $\mathcal{O}$ and $\mathcal{O}^{<\omega}$ that suffices to carry out all comparison steps in Wilken–Weiermann's assignment proof (§§2–4)?

## Why This Matters

- Wilken–Weiermann's multivalued ordinal assignment yields an optimal derivation-length classification for the $\lambda$-formulation of Gödel's T, and is proposed as a template for syntactic higher-order termination orderings.
- Deciding or effectively replacing Definitions 2.7–2.8 would turn the non-effective extensional comparison layer into a computable decision procedure suitable for automated termination checking, or prove an inherent undecidability barrier arising from $\Pi^0_1$ quantification over bounded-norm ordinal vectors with $2^f\cdot g$ and $\psi$.
- Note: p. 2 of the same paper separately remarks a broader conjecture that a future higher-order RPO-style ordering for Gödel's T will have Bachmann–Howard order type; this target isolates only the self-contained p. 18 conjecture on Definitions 2.7–2.8.

## Result Summary

**DISPROVED (Question 1 — exact decidability of Definitions 2.7–2.8; see [PROOF.md](PROOF.md)).** For every total function $\Phi : \omega \to \omega$ (in particular any primitive recursive $\Phi$ such as $\Phi(x) = F_5(x + 100)$), the extensional norm-comparison relations $\operatorname{no}(f) \prec \operatorname{no}(g)$ and $\operatorname{no}(f) \preceq \operatorname{no}(g)$ (Definition 2.7, p. 17) are **$\Pi^0_1$-hard** — and for any fixed computable $\Phi$, **$\Pi^0_1$-complete** — hence **undecidable** and not recursively enumerable, even when restricted to terms $f, g \in \mathcal{C}_1 \subseteq \mathcal{O}$ built exclusively from $1, \omega, +, 2^{(\cdot)}\cdot(\cdot)$, and level-$0$ ordinal variables (zero occurrences of $0$, $\psi$, or $F_i$).

- **Lemma 1 ($\mathcal{B}_0 = \mathbb{N}_{\ge 1}$):** By simultaneous structural induction on Definition 2.6 (using $\psi(\alpha) \ge \psi(0) + 1 = 1$ since $\operatorname{no}(0) = 0 \le \Phi(\operatorname{no}(\alpha))$ for every $\Phi$), the ordinals denoted by $\mathcal{B}_0$ are exactly $\mathbb{N}_{\ge 1}$, and every singleton vector $\langle n \rangle$ ($n \ge 1$) has bounded norm.
- **Lemma 2 (Monomial-norm terms in $\mathcal{C}_1$):** Defining $M() = 1$, $M(i_1) = x_{i_1}$, and $M(i_1,\dots,i_d) = 2^{2^\omega \cdot M(i_1,\dots,i_{d-1})} \cdot x_{i_d}$ ($d \ge 2$) yields $M(I) \in \mathcal{C}_k$ for all $k \ge 1$ with exact Cantor normal form $\omega^{\alpha_d}\cdot n_{i_d}$ and exact norm recurrence $a_1 = n_{i_1}$, $a_2 = n_{i_2}(a_1+1)$, $a_3 = n_{i_3}(a_2+1)$, and $a_d = n_{i_d}(a_{d-1} + n_{i_{d-1}} + 1)$ ($d \ge 4$), giving a polynomial $p_I(\mathbf{x}) = x_{i_1}\cdots x_{i_d} + r_I(\mathbf{x})$ with $\deg(r_I) < d$.
- **Lemma 3 & Theorem 1 (MRDP reduction and $\Pi^0_1$-completeness):** Greedy cancellation of highest-degree monomials compiles any $D \in \mathbb{Z}[x_1,\dots,x_m]$ into $f, g \in \mathcal{C}_1$ satisfying $\operatorname{no}(\operatorname{val}_{\mathbf{n}}(g)) - \operatorname{no}(\operatorname{val}_{\mathbf{n}}(f)) = D(\mathbf{n})$ for all $\mathbf{n} \in \mathbb{N}_{\ge 1}^m$. Applying this to $D(\mathbf{x}) = (P(\mathbf{x}-\mathbf{1}) - Q(\mathbf{x}-\mathbf{1}))^2$ gives a computable many-one reduction from the complement of Hilbert's tenth problem over $\mathbb{N}^m$ to both $\operatorname{no}(f) \prec \operatorname{no}(g)$ and $\operatorname{no}(f+1) \preceq \operatorname{no}(g)$. For computable $\Phi$, enumerability of bounded-norm closed vectors in $\mathcal{B}$ and computability of ordinal evaluation below $\varepsilon_0$ place both relations in $\Pi^0_1$. (In contrast, on the narrower monomial-sum sub-fragment generated by $+$-combinations of $\{M(I)\}$, $\operatorname{no}(f) = \operatorname{no}(g)$ is decidable via polynomial coefficient equality; full $\psi$-free $\mathcal{C}_1$ contains non-polynomial terms such as $2^{x_1}\cdot 1$ of norm $2^{x_1}$, and $\operatorname{no}(f)=\operatorname{no}(g)$ on full $\mathcal{C}_1$ is not claimed.)

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/wilken-lmcs2012-howard-vec-effective-cmp/verify.py
```

Verbatim stdout:
```text
CHECK_1_PROP_2_2_AND_DEF_2_4=PASS
CHECK_2_PROP_2_3_BOX_AND_EXT_CMP=PASS ords=37
CHECK_3_B0_AND_MONOMIAL_NORMS=PASS l1_hits=4 cases=152 rep=7
CHECK_4_DIOPHANTINE_REDUCTION=PASS eqs=6 pts=77 pell_deg4_steps=13 deg4_3var_steps=14
AST_SELF_AUDIT=PASS nodes=5435
ALL_CHECKS_PASSED
```

`verify.py` uses only pure exact-integer arithmetic and imports only `ast` and `sys` (zero floats, division, exponentiation, modulo, bitwise, or shift operations). It verifies Proposition 2.2 `(1)`–`(3)`, the Definition 2.4 worked example, exhaustive Proposition 2.3 `(1)`–`(4)` across all 37 ordinals below $\varepsilon_0$ of norm at most $5$ under toy $\Phi(n)=n$, the Definition 2.10 $\square$-operator example and Lemma 2.13, extensional comparison examples, Lemma 1 positivity via 4 non-vacuous $\Phi \equiv 0$ hits among all 37 ordinals of norm $\le 5$, exact CNF and norm formulas of Lemma 2 across 152 cases (depths $d = 1..5$) and 7 repeated-variable tuples of lengths $0..5$, and the Lemma 3 / Theorem 1 greedy Diophantine reduction across 6 polynomial equations (77 evaluation points, including a degree-4 Pell equation and a degree-4 3-variable equation).

## Scope and Non-Claims

- This result settles **Question 1** (exact effectiveness/decidability of $\operatorname{no}(f) \prec \operatorname{no}(g)$ and $\operatorname{no}(f) \preceq \operatorname{no}(g)$ in Definitions 2.7–2.8) in the negative ($\Pi^0_1$-complete), even on the $\psi$-free, $0$-free, $F_i$-free fragment $\mathcal{C}_1 \subseteq \mathcal{O}$ with level-$0$ variables.
- **Not settled:** **Question 2** (whether there exists a weaker decidable transitive refinement $\prec^*$ of $\prec$ sufficient to carry out all comparison steps in §§2–4 of Wilken–Weiermann 2012); standalone $\operatorname{no}$-free, $F_i$-free comparisons $f \prec g$, $f \preceq g$, $f = g$; and $\operatorname{no}(f) = \operatorname{no}(g)$ on full $\psi$-free $\mathcal{C}_1$ or when $\psi$ is permitted.
- `verify.py` validates finite exact instances of the lemmas and reductions only (using toy $\Phi(n) = n$ for the finite $\psi$-enumeration in Check 2); the general $\Pi^0_1$-completeness proof rests on Lemmas 1–3 and MRDP in [PROOF.md](PROOF.md).
- This proof, target document, and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
