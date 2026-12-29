---
title: "Decidability of Membership in Restricted Weighted MSO Logic RMSO(K) on Nested Words"
status: reported
reported_utc: "2026-12-29T02:05:40Z"
owner: scout-1
updated: "2026-12-29"
source: "Christian Mathissen, Weighted Logics for Nested Words and Algebraic Formal Power Series, Logical Methods in Computer Science 6(1:5), 2010, pp. 1–34 (submitted 2008-12-08, published 2010-02-19; 34 PDF pp., 420,111 B), §3 p. 7"
identifiers: ["doi:10.2168/LMCS-6(1:5)2010", "lmcs:854"]
doi: "10.2168/LMCS-6(1:5)2010"
vor_url: "https://lmcs.episciences.org/854"
vor_pdf_url: "https://lmcs.episciences.org/854/pdf"
vor_pdf_sha256: "3774eead9ccb478c90fc8a1d34cc093348dae7017b0424f317fcca3ec103d405"
license: "CC BY-ND 2.0 (http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 34; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2010-02-19"
area: "Weighted logics / weighted automata / nested words / decidability"
problem_type: "YES/NO (decidability of semantic membership in RMSO(K) over semirings K)"
---

# Decidability of Membership in Restricted Weighted MSO Logic RMSO(K) on Nested Words

## Problem Statement (Verbatim)

Source: Christian Mathissen, *Weighted Logics for Nested Words and Algebraic Formal Power Series*, *Logical Methods in Computer Science* **6**(1:5), 2010, pp. 1–34 (`doi:10.2168/LMCS-6(1:5)2010`, `lmcs:854`; submitted `2008-12-08`, published `2010-02-19`; served VoR PDF `420,111` B, `34` pp. == `pp. 1–34`, `0` errata, SHA-256 `3774eead9ccb478c90fc8a1d34cc093348dae7017b0424f317fcca3ec103d405`; license discrepancy: PDF p. 34 prints `CC BY-ND 2.0`, while Episciences landing page lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`).

In §3 (p. 7), after noting that unrestricted universal first-order quantification $\forall x$ in weighted MSO logic $\mathrm{MSO}(\mathbb{K})$ over a commutative semiring $\mathbb{K}$ fails to preserve regularity (Example 3.3(2): $\llbracket \forall y.\,\exists x.\,1 \rrbracket(a_1\dots a_n, \nu) = n^n$ over $\mathbb{N}$), Mathissen recalls the semantically restricted fragment $\mathrm{RMSO}(\mathbb{K})$ of Droste & Gastin `[11]` (characterizing regular formal power series) and motivates introducing the syntactic fragment $\mathrm{sRMSO}(\mathbb{K})$.

**Open question (§3, p. 7, verbatim):**

> *"Note that the fragment $\mathrm{RMSO}(\mathbb{K})$, the collection of restricted formulae, which was considered in [11] and which characterizes regular formal power series is a semantic restriction, and it is not clear whether membership in $\mathrm{RMSO}(\mathbb{K})$ can be decided."*

## Resolution Summary

**Answer: NO in general (undecidable / $\Sigma^0_1$-hard), and YES for $(\mathbb{N}, +, \cdot, 0, 1)$ (both plain words and nested words).**

- **Theorem 1 (General Negative Answer):** From any fixed universal deterministic TM $U$, construct the explicit computable, commutative, additively idempotent (hence additively locally finite), past-finite, zero-sum-free, zero-divisor-free semiring $\mathbb{K}_U = (\mathcal{P}_{\mathrm{fin}}(M_U), \cup, \odot, \emptyset, \{1\})$ where $(m_1, t_1) \odot (m_2, t_2) = (m_1, t_1 + t_2)$ iff $m_1 = m_2$ and $U(m_1)$ does not halt within $t_1 + t_2$ steps (else $\bot$). Over the unary alphabet $\Delta = \{a\}$, the `FO` sentence $\Phi_m := \forall y.\,((y = y) \land \forall x.\,\{(m, 1)\})$ (no $\forall X$; inner formula in `sRMSO(K_U)`) belongs to $\mathrm{RMSO}(\mathbb{K}_U)$ iff $U$ halts on $m$ — both on plain words and on nested words, and under every standard variant of $\mathrm{RMSO}$. Discloses Droste–Fülöp–Kószó (*IJFCS* 2023) on finite-image undecidability for deterministic WFAs.
- **Theorem 2 (Positive Answer for $\mathbb{N}$):** Membership in $\mathrm{RMSO}(\mathbb{N})$ is **decidable** on both plain words and nested words via the surjective homomorphism $h : \mathbb{N} \to \mathbb{S}_3 = (\{0, 1, \infty\}, \oplus_1, \odot_1, 0, 1)$, summary-matrix deterministic NWAs over $\mathbb{S}_3$ / $\mathbb{S}_{B+2}$, exact structural induction $\mathrm{IsBounded}(\psi, V, D)$, exact run bijection from deterministic NWAs to bottom-up FTAs + Seidl (*Acta Informatica* 1989) finite-ambiguity decidability, and $\mathbb{S}_{B+2}$ regularity of fibers.
- **Proof:** [PROOF.md](PROOF.md) (`171` lines, SHA-256 `0e6c72f15641ac3f4cec8681b437f1ebda8cb215c87ddbd850720414a0f4e0d9`)
- **Verifier:** [verify.py](verify.py) (`674` lines, SHA-256 `f4ff9e2751fd07ac43769581b58069a8fdd5354c834199a42d1a79e2c64a59cb`)
- **Verification:** `.venv/bin/python -B -W error -u targets/mathissen-lmcs2010-rmso-membership/verify.py` (exit `0`, hardened AST self-audit `imports=['ast', 'pathlib']`, zero floats/complex, zero `/`, `//`, `%`, `**`, `6037` nodes):

```text
AST_SELF_AUDIT=PASS nodes=6037
THEOREM1_KU_SEMIRING=PASS m_elems=8 k_elems=8 nw_checked=88
FINITE_SEMIRINGS_S3_S5=PASS hom_checks=74
LEMMA1_SUMMARY_MATRIX_NWA=PASS nested_words=858
LEMMA3_NWA_FTA_BIJECTION=PASS nested_words=186
LEMMA4_ISBOUNDED_EXAMPLES=PASS words=14
PASS
```

## Non-Claims

- Settles Mathissen's open question (`lmcs:854`, §3, p. 7) completely as stated for general commutative semirings (Theorem 1: **NO**, undecidable / $\Sigma^0_1$-hard) and settles the flagship fixed semiring $\mathbb{N}$ (Theorem 2: **YES**, decidable on both plain words and nested words).
- Does not claim a classification of membership decidability for every individual fixed semiring (e.g., $\mathbb{Z}$, $\mathbb{Z}_{\min, +}$, or $\mathbb{Q}$).
- In Theorem 2, invokes Mathissen's constructive Theorem 3.6(c) (finite semirings) and Theorem 3.6(a) (after rewriting into $\mathrm{sRMSO}(\mathbb{N})$) over Alur–Madhusudan's NWA model (Lemma 1(3) constructs its deterministic NWA directly via summary matrices), and Seidl (1989, *Acta Informatica* 26:527–542) finite-ambiguity decidability for reduced bottom-up FTAs (Weber–Seidl 1991 for plain words).
- Not externally peer-reviewed; not formalized in Lean 4.

## Initial Screening Notes

- See [notes/novelty-scout-1.md](notes/novelty-scout-1.md) for 5-way local dedup, `novelty_grep.py`, `isitsolved`, OpenAlex (`22` citations, `5` in `2020–2026`), `OCv2` (`9`), and web prior-art checks (`0` prior solutions found for `RMSO(K)` membership decidability).
- See [notes/flash-second-look-scout-1.md](notes/flash-second-look-scout-1.md) and [notes/probe_scout-1.py](notes/probe_scout-1.py) for initial Flash analysis mapping the semiring dichotomy (locally finite $\mathbb{K}$: trivially decidable; finite-image problem for weighted automata over general computable commutative semirings / $\mathbb{Z}$ / $\mathbb{N}$-nested words as the exact bottleneck).
