---
title: "Decidability of Refutation Without Case Splits in T[F]"
status: reported
outcome: proved
owner: scout-1
updated: "2026-12-27T01:13:54Z"
source: "Jeremy Avigad and Harvey Friedman, Combining Decision Procedures for the Reals, Logical Methods in Computer Science 2(4:4), 2006, pp. 1–42 (submitted 2006-01-31, published 2006-10-18; 42 PDF pp., 449,625 B), Definition 12.1 pp. 36–37 and §12 p. 38"
identifiers: ["doi:10.2168/LMCS-2(4:4)2006", "arXiv:cs/0601134v4", "lmcs:2240"]
doi: "10.2168/LMCS-2(4:4)2006"
vor_url: "https://lmcs.episciences.org/2240"
vor_pdf_url: "https://lmcs.episciences.org/2240/pdf"
vor_pdf_sha256: "e0b45d96b85d42b0ea2fdc0fe2ab56e092c1f5e2270ce0486cf2cc4b67ae8318"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 42; Episciences landing page lists https://arxiv.org/licenses/assumed-1991-2003)"
published: "2006-10-18"
area: "Decision procedures / real arithmetic / computability and logic"
problem_type: "YES (decidable for every computable real closed subfield F ⊆ R and every proper computable ordered subfield F ⊊ R with algebraic-over-F membership oracle) + undecidability/Σ_1^0-complete sharpness converse"
---

# Decidability of Refutation Without Case Splits in $T[F]$

## Problem Statement (Verbatim)

Source: Jeremy Avigad and Harvey Friedman, *Combining Decision Procedures for the Reals*, *Logical Methods in Computer Science* **2**(4:4), 2006, pp. 1–42 (`doi:10.2168/LMCS-2(4:4)2006`, `lmcs:2240`, `arXiv:cs/0601134v4`; submitted `2006-01-31`, published `2006-10-18`; served VoR PDF `449,625` B, `42` pp. == `pp. 1–42`, `0` errata, SHA-256 `e0b45d96b85d42b0ea2fdc0fe2ab56e092c1f5e2270ce0486cf2cc4b67ae8318`; license PDF p. 42 `CC BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`).

For a subfield $F \subseteq \mathbb{R}$, let $T_{\mathrm{add}}[F]$ be the first-order theory of $(\mathbb{R}, 0, 1, +, -, <, \{f_a\}_{a \in F})$ ($f_a(x) = ax$), let $T_{\mathrm{mult}}[F]$ be the analogous theory of $(\mathbb{R}, 0, 1, \times, \div, <, \{f_a\}_{a \in F})$ (with $x \div 0 = 0$), and let $T[F] = T_{\mathrm{add}}[F] \cup T_{\mathrm{mult}}[F]$. Let $\Delta = \Delta_{\mathrm{add}} \cup \Delta_{\mathrm{mult}} \cup \Delta_{\mathrm{comm}}$ be a finite set of defining equations $x_i = t$ in $T_{\mathrm{add}}[F]$ ($\Delta_{\mathrm{add}}$), defining equations $x_i = t$ in $T_{\mathrm{mult}}[F]$ ($\Delta_{\mathrm{mult}}$), and atomic comparisons $x_i < a x_j$, $x_i \le a x_j$, $x_i > a x_j$, $x_i \ge a x_j$ ($a \in F$) or comparisons between a variable and a constant in $F$ ($\Delta_{\mathrm{comm}}$).

**Definition 12.1 (pp. 36–37, verbatim):**

> *"Let $\Delta = \Delta_{add} \cup \Delta_{mult} \cup \Delta_{comm}$ be as above. Say $T[F]$ refutes $\Delta$ without case splits if there is a sequence of atomic formulas $\theta_0, \dots, \theta_{2n}$ such that the following hold:*
> - *for $m < 2n$, $\theta_m$ has the same form as the formulas in $\Delta_{comm}$;*
> - *$\theta_{2n}$ is $\bot$;*
> - *for each $m < n$, $T_{add}[F] \cup \Delta_{add} \cup \Delta_{comm} \cup \{\theta_0, \dots, \theta_{2m-1}\} \vdash \theta_{2m}$;*
> - *for each $m < n$, $T_{mult}[F] \cup \Delta_{mult} \cup \Delta_{comm} \cup \{\theta_0, \dots, \theta_{2m}\} \vdash \theta_{2m+1}$."*

*(As noted in [PROOF.md](PROOF.md), bullet 3 intends $m \le n$ so $\theta_{2n} = \bot$ is derived at the final step; Lemma 1 proves reaching $\bot$ on either an additive or a multiplicative step is equivalent.)*

**Open question (§12, p. 38, verbatim):**

> *"We leave open one interesting theoretical question, though: is it decidable whether a theory $T[F]$ can refute a set $\Delta$ without case splits? The proof of Theorem 5.2 shows that trying to refute the set $\Delta$ corresponding to $x^2 + 2x - 1 < 0$ leads to an infinite iteration, so the obvious search procedure is not guaranteed to terminate."*

## Resolution Summary (`outcome: proved`)

The complete self-contained proof is in [PROOF.md](PROOF.md) with pure-integer verification in [verify.py](verify.py).

- **Theorem 1 (YES — Decidable):**
  1. For every computable real closed subfield $F \subseteq \mathbb{R}$ (in particular $F = \mathbb{A}$, the real algebraic numbers), refutation without case splits in $T[F]$ is **decidable** via an effective reduction to a first-order $\mathrm{RCF}$-sentence with parameters in $F$ (decided by Tarski quantifier elimination).
  2. For every proper computable ordered subfield $F \subsetneq \mathbb{R}$ with decidable membership for elements real algebraic over $F$ (in particular every sufficiently computable subfield $F \subseteq \mathbb{A}$ in the sense of Avigad & Friedman Theorem 7.3, including $\mathbb{Q}$, every real number field, and $\mathbb{Q}^{\mathrm{rad}}$), refutation without case splits in $T[F]$ is **decidable** via the exact 6-type polar-cone / cofinal-family reduction $\Phi_{\mathrm{dec}}(F, \Delta)$ (Lemmas 1–3, allowing irrational exception slopes in $\mathbb{R} \setminus F$ on Type-1 and Types 5–6), Tarski quantifier elimination, and Avigad & Friedman **Theorem 7.5** (pp. 18–19).
- **Theorem 2 (Sharpness Converse & Field Separation):** For every integer $d \ge 2$, the $5$-variable rational system
  $$\Delta_{\sqrt{d}} = \{y = x + 1,\; z = x - 1,\; u = x \cdot x,\; v = y \cdot z,\; x > 0,\; u \ge d,\; u \le d,\; v < d - 1\}$$
  is refuted without case splits in $T[F]$ **iff** $\sqrt{d} \in F$. Consequently: (i) $T[\mathbb{Q}]$ and $T[\mathbb{A}]$ strictly separate ($\Delta_{\sqrt{2}}$ is refuted in $3$ rounds over $\mathbb{A}$ and never over $\mathbb{Q}$), (ii) for **any** c.e. non-computable set $S \subseteq \mathbb{N}$, the computable ordered subfield $F_S := \mathbb{Q}(\{\sqrt{p_k} : k \in S\}) \subseteq \mathbb{A}$ has **undecidable** refutation without case splits (indeed Turing-equivalent to $S$), and (iii) taking $S$ to be $\Sigma^0_1$-complete (e.g., the halting set), refutation without case splits in $T[F_S]$ is **$\Sigma^0_1$-complete** — showing the algebraic-membership hypothesis in Theorem 1(2) cannot be dropped.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/avigad-lmcs2006-refute-no-case-splits/verify.py
```

Stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=3729 imports=['ast', 'sys']
COFINAL_6TYPE_OK wedge_checks=64 ray_checks=60
MOBIUS_R1_WITNESS_OK N_tested=100 bound_checks=80
THEOREM2_SQRT_D_OK d_count=6 irr_ratios=72 witness_checks=186
IRRATIONAL_HALFPLANE_OK rat_normals_refuted=120
ALL_CHECKS_PASSED
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations).

## Scope and Non-Claims

- Status is `candidate` (`outcome: proved`); [PROOF.md](PROOF.md) and [verify.py](verify.py) are **not externally peer-reviewed and not formalized in Lean 4**.
- Theorem 1(1) holds for every computable real closed subfield $F \subseteq \mathbb{R}$, and Theorem 1(2) holds for every proper computable ordered subfield $F \subsetneq \mathbb{R}$ with decidable membership for elements of $\mathbb{R}$ that are real algebraic over $F$ (matching Avigad & Friedman Theorem 7.3).
- Theorem 2 proves this algebraic-membership hypothesis cannot be dropped (exhibiting computable $F_S \subseteq \mathbb{A}$ where the problem is undecidable — in fact $\equiv_{\mathrm{T}} S$ — and $\Sigma^0_1$-complete when $S$ is $\Sigma^0_1$-complete).
- [verify.py](verify.py) checks only finite exact-integer/$\mathbb{Z}[\sqrt{d}]$ algebraic identities and witness families (6-type cofinal decompositions, Möbius $r = 1$ witnesses, $\Delta_{\sqrt{d}}$ for $d \in \{2, 3, 5, 6, 7, 10\}$, and the Type-1 irrational half-plane example); Theorems 1 and 2 rest on the general mathematical proofs in [PROOF.md](PROOF.md).
