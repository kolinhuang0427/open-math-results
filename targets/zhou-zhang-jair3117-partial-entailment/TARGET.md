---
source: "Yi Zhou and Yan Zhang, A Logical Study of Partial Entailment, JAIR 40 (2011), pp. 25-56, Section 3.2 (p. 42)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T05:48:09Z"
vor_url: "https://www.jair.org/index.php/jair/article/view/10683"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10683/25529"
vor_pdf_sha256: "e9d4b30e75cab7dce0119cdec316a7514f7d7dcce056d5735ebe58ad6356f2b4"
license: "© 2011 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
identifiers: ["doi:10.1613/jair.3117", "arxiv:1401.3864", "zbl:1210.68108", "jair:10683"]
---

# Complexity of Weak Partial Entailment and Partial Entailment

**Problem source:** Yi Zhou and Yan Zhang, *A Logical Study of Partial Entailment*, *Journal of Artificial Intelligence Research* **40** (2011), pp. 25–56 (submitted 06/2010; published 01/2011; cross-posted identically as `arXiv:1401.3864v1`, SHA-256 `e9d4b30e75cab7dce0119cdec316a7514f7d7dcce056d5735ebe58ad6356f2b4`).

## Verbatim Conjecture (Section 3.2, p. 42 / PDF p. 18)

> As shown in Table 5, $\mathrm{WPE}(\Gamma,P,Q)$ and $\mathrm{PE}(\Gamma,P,Q)$ are both $\Pi_2^P$ hard and $\Sigma_2^P$ hard. This shows that they are neither $\Pi_2^P$ complete nor $\Sigma_2^P$ complete based on some basic assumptions in the complexity theory. We conjecture that $\mathrm{WPE}(\Gamma,P,Q)$ is $\Delta_3^P[O(\log n)]$ complete and $\mathrm{PE}(\Gamma,P,Q)$ is $\Pi_3^P$ complete. However, to verify this, more advanced techniques, e.g. the raising technique proposed by Liberatore (2007), are needed.

## Definitions (Section 2, pp. 26–31; Section 3, p. 39)

Let $\mathcal{L}$ be a propositional language over a finite set $\mathrm{Atom}$ of atoms with constants $\{\top, \bot\}$ and connectives $\neg, \to$ ($\wedge, \vee, \leftrightarrow$ defined as usual). For a literal $l$, let $-l$ be its complementary literal, and for a literal set $\pi$, let $-\pi = \{-l : l \in \pi\}$. Let $\Gamma$ be a finite set of formulas and $P, Q$ formulas in $\mathcal{L}$.

- **Definition 2 (Relativized prime implicant, p. 29):** A literal set $\pi$ is a *prime implicant* of $P$ with respect to $\Gamma$, written $\pi \in \mathrm{PI}(\Gamma, P)$, if: (1) $\Gamma \cup \pi$ is consistent; (2) $\Gamma \cup \pi \models P$; and (3) no strict subset $\pi' \subsetneq \pi$ satisfies (1) and (2).
- **Definition 4 (Weak partial entailment, p. 31):** $P \succ^W_\Gamma Q$ if (1) $\mathrm{PI}(\Gamma, P) \neq \emptyset$ and (2) for each $\pi \in \mathrm{PI}(\Gamma, P)$ there exists $\pi' \in \mathrm{PI}(\Gamma, Q)$ with $\pi \cap \pi' \neq \emptyset$. Decision problem: $\mathrm{WPE}(\Gamma, P, Q)$.
- **Definition 5 (Partial entailment, p. 31):** $P \succ_\Gamma Q$ if (1) $\mathrm{PI}(\Gamma, P) \neq \emptyset$ and (2) for each $\pi \in \mathrm{PI}(\Gamma, P)$ there exists $\pi' \in \mathrm{PI}(\Gamma, Q)$ with $\pi \cap \pi' \neq \emptyset$ and $\pi \cap (-\pi') = \emptyset$. Decision problem: $\mathrm{PE}(\Gamma, P, Q)$.

## Resolution Summary

Both halves of the conjecture are **proved** in `PROOF.md`:

1. **Theorem 1:** $\mathrm{WPE}(\Gamma, P, Q)$ is $\Delta_3^P[O(\log n)]$-complete (where $n$ is the encoding length of $(\Gamma, P, Q)$). Membership follows from binary search on $|L(\Gamma, Q)|$ with $\lceil \log_2(2k+1) \rceil + 2 = O(\log n)$ adaptive $\Sigma_2^P$ oracle queries. Hardness follows via a self-contained polynomial-time reduction from $\mathrm{IMP\text{-}2QBF}$ ($\forall j \in \{1,\dots,m\},\; \Psi_j \to \Theta_j$ for $\Sigma_2^P$ sentences $\Psi_j, \Theta_j$), itself proved $\Delta_3^P[O(\log n)]$-hard directly from the lexicographically maximal valid oracle history.
2. **Theorem 2:** $\mathrm{PE}(\Gamma, P, Q)$ is $\Pi_3^P$-complete. Membership holds directly from the $\forall \exists$ quantifier structure over prime implicants (with $\mathrm{PRIC} \in \mathrm{DP}$). Hardness follows from a direct linear-size reduction from $3\text{-}\mathrm{QBF}_{\forall\exists\forall}$ using two blocking formulas in $\Gamma$, a copy $X'$ of the outer universal variables, a fresh existential guard $w$, and two dummy universal variables $z_0, z_{00}$ that decouple the two formulas of $\Gamma$.

Both hardness proofs work without iterative raising and hold even when $|\Gamma| = 1$ (by conjoining the formulas of $\Gamma$).

## Verification

- Full proof: `PROOF.md`.
- Executable finite verification: `verify.py` (run with `.venv/bin/python -B -W error -u targets/zhou-zhang-jair3117-partial-entailment/verify.py`), using pure exact integer/boolean arithmetic (`ast` and `sys` only, zero floats, division, modulo, exponentiation, shifts, or bitwise operations). It cross-checks Quine–McCluskey against Definition 2, verifies all 20 named and curated $\mathrm{PE}$ cases (including exact Claims 1–2 invariants), verifies all 15 named 0-, 1-, and 2-pair full-universe $\mathrm{WPE}$ cases (including Lemmas 4–5 and $L(T_j)$), exhaustively checks the lex-max $\mathrm{IMP\text{-}2QBF}$ characterization for $q = 2, 3$, and checks 7 negative gadget mutations.

## Scope and Non-Claims

- This is an automated proof and finite verification artifact; it has **not** undergone external peer review and is **not** formalized in Lean 4, Coq, or Isabelle.
- `verify.py` checks finite instances and negative mutations only; it does not substitute for the general complexity-theoretic proofs in `PROOF.md`.
- Strong partial entailment ($\mathrm{SPE}(\Gamma, P, Q)$) is already proved $\Pi_3^P$-complete in Zhou and Zhang (2011, Proposition 14, Table 5) and is not claimed as a new result here.
