---
title: Decidability of Observational Equivalence for Safe Fourth-Order Idealized Algol
source: William Blum and C.-H. Luke Ong, The Safe Lambda Calculus, Logical Methods in Computer Science 5(1:3), 2009, pp. 1-38
status: reported
owner: scout-1
updated: 2027-01-01T09:00:45Z
identifiers: [doi:10.2168/LMCS-5(1:3)2009, arXiv:0901.2399v3]
vor_url: https://lmcs.episciences.org/1145
vor_pdf_url: https://lmcs.episciences.org/1145/pdf
vor_pdf_sha256: 236a06a26ede7818fe1b6218b97b16843ed409d1f8a36657cbe994f6177acdde
license: CC BY-ND 2.0
---

## Problem Statement

The *safe $\lambda$-calculus*, introduced by William Blum and C.-H. Luke Ong in *The Safe Lambda Calculus*, *Logical Methods in Computer Science* **5**(1:3), 2009 (published Feb. 19, 2009), imposes a syntactic safety discipline on simply-typed $\lambda$-terms (without requiring type homogeneity): every free variable occurring in a safe term $M$ must have type-theoretic order at least $\mathrm{ord}(M)$, where $\mathrm{ord}(o) = 0$ and $\mathrm{ord}(A_1, \dots, A_n, o) = 1 + \max_i \mathrm{ord}(A_i)$ (Lemma 1.6, p. 5). This ensures capture-permitting substitution (Lemma 1.10, p. 6) and closure under simultaneous safe $\beta_s$-reduction (Definition 1.15, Lemma 1.16, and Lemma 1.18, pp. 8–9).

Let $\mathrm{IA}_k$ denote the $k$-th order fragment of finitary Idealized Algol (simply-typed $\lambda$-calculus extended with ground-type mutable variables, arithmetic/control primitives, and local state allocation), and let *safe $\mathrm{IA}_k$* denote its restriction under the safety condition. While observational equivalence is decidable for $\mathrm{IA}_3$ (Murawski–Walukiewicz, FoSSaCS 2005) and undecidable for $\mathrm{IA}_4$ (Murawski, LICS 2003):

**Open question (Section 5, p. 31):** Is observational equivalence for **safe $\mathrm{IA}_4$** decidable?

*(Note: This target is strictly the Section 5 safe $\mathrm{IA}_4$ observational equivalence question, not Remark 3.5(i) on $\beta\eta$-convertibility of safe simply-typed $\lambda$-terms.)*

## Key Context from the Paper

- **Examples 1.5 and 1.12 (pp. 5–7):** The Kierstead term $M_1 = \lambda f^{((o,o),o)}.\, f(\lambda x^o.\, f(\lambda y^o.\, y))$ is safe, whereas $M_2 = \lambda f^{((o,o),o)}.\, f(\lambda x^o.\, f(\lambda y^o.\, x))$ is unsafe because free $x$ has order $0 < 1 = \mathrm{ord}(\lambda y^o.\, x)$. Similarly, $(\lambda x^o y^o.\, fxy)zw$ is safe, its single-step standard $\beta$-reduct $(\lambda y^o.\, fzy)w$ is unsafe, and its safe $\beta_s$-reduct $fzw$ is safe.
- **Section 3.2.6 (p. 24):** The higher-order representation-conversion term $\mathbf{C}_{k+1}^{n \mapsto n'}$ requires both $n \ge n'$ and $n' \ge n$ to be safe, hence fails for all $n \neq n'$.
- **Game semantics & order-4 threshold (Abstract, p. 1; Section 5, p. 31; Example 6.11, p. 38):** Safe $\lambda$-terms are denoted by *$P$-incrementally justified* strategies, so justification pointers are uniquely recoverable from the underlying sequence of moves at orders $\le 3$ and become necessary only from order $4$ onwards.

## Candidate Resolution & Artifacts

- **Proof:** [PROOF.md](PROOF.md) — proves decidability of standard finitary $\mathrm{IA}$-observational equivalence $\simeq_{\mathrm{IA}}$ for **safe $\mathrm{IA}_4$** (in elementary time on $\beta$-normal / internal-order-$\le 4$ terms) via safe $\eta$-long $\beta$-normalization, Frame-State Isolation, a 2-phase un-interleaving theorem onto strictly well-nested plays $\mathcal{WN}$, pointer recoverability, and real-time deterministic VPA compilation (Theorem 1), and refutes unsafe-over-safe context conservativity for finitary safe $\mathrm{IA}$ with $\mathtt{new}$ already at order $2$ (Theorem 2).
- **Exact verification script:** [verify.py](verify.py) (exact-arithmetic small-case and VPA verification suite).
- **Audit:** [AUDIT.md](AUDIT.md).

## Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/blum-lmcs2009-safe-ia4-obseq/verify.py
```

## Scope and Non-Claims

This target is `status: reported` (cleared blind Pass-2 audit in [AUDIT.md](AUDIT.md) and independent Gate 3 in [notes/novelty-g3-watch-1-20270101.md](notes/novelty-g3-watch-1-20270101.md)). Theorem 1 applies to standard finitary $\mathrm{IA}$-observational equivalence $\simeq_{\mathrm{IA}}$ (with $\mathtt{mkvar}$); safe-context-only equivalence $\simeq_{\mathrm{safe}\text{-}\mathrm{IA}}$ at safe $\mathrm{IA}_4$, pure safe STLC/PCF context conservativity, and good-variable-only $\mathrm{IA}$ without $\mathtt{mkvar}$ are explicitly outside scope. Nothing in this directory is externally peer-reviewed or formalized in Lean 4.
