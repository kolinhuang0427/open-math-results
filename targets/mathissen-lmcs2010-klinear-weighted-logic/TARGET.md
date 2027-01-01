---
slug: "mathissen-lmcs2010-klinear-weighted-logic"
title: "Weighted logic characterizations of k-linear formal power series"
status: reported
owner: scout-1
created: "2027-01-01T16:45:00Z"
updated: "2027-01-01T20:21:34Z"
source: "Christian Mathissen, Weighted Logics for Nested Words and Algebraic Formal Power Series, LMCS 6(1:5), pp. 1-34, 2010; arXiv:1001.2175, Section Concluding Remarks and Future Work, 1001.2175v1.tex lines 2906-2910"
identifiers: ["doi:10.2168/LMCS-6(1:5)2010", "arXiv:1001.2175"]
doi: "10.2168/LMCS-6(1:5)2010"
arxiv: "1001.2175"
venue: "LMCS 6(1:5)"
year: 2010
age_years: 16
citations_ocv2: 9
citations_oa: 22
signal: "HIGH_SIGNAL"
vor_url: "https://doi.org/10.2168/LMCS-6(1:5)2010"
vor_pdf_url: "https://arxiv.org/pdf/1001.2175"
vor_pdf_sha256: "3774eead9ccb478c90fc8a1d34cc093348dae7017b0424f317fcca3ec103d405"
arxiv_src_sha256: "c5a84a201cdc0b9173e00d0aa79503aaefbe5fb37df4d589a54e1bc570d24206"
license: "CC-BY-ND (Creative Commons Attribution-NoDerivs License, PDF p. 34 footer)"
published: "2010-02-19"
area: "Weighted automata / formal power series / descriptive complexity / logic"
problem_type: "Logical characterization / expressiveness generalization"
---

# Weighted Logic Characterizations of $k$-Linear Formal Power Series

## Exact Statement (Verbatim)

Source: Christian Mathissen, *Weighted Logics for Nested Words and Algebraic Formal Power Series*, LMCS 6(1:5), pp. 1-34, 2010; `arXiv:1001.2175`, Section Concluding Remarks and Future Work, 1001.2175v1.tex lines 2906-2910 (`doi:10.2168/LMCS-6(1:5)2010`; published `2010-02-19`; VoR/arXiv PDF SHA-256 `3774eead9ccb478c90fc8a1d34cc093348dae7017b0424f317fcca3ec103d405`; arXiv eprint SHA-256 `c5a84a201cdc0b9173e00d0aa79503aaefbe5fb37df4d589a54e1bc570d24206`).

Context: Mathissen establishes a weighted logic for nested words matching weighted nested word automata and, via alternating texts and free bisemigroups, characterizes algebraic formal power series (generalizing Lautemann–Schwentick–Thérien 1994 for context-free languages). He also remarks that regular formal power series require only a single existential MSO quantifier.

Verbatim excerpt:

> Following these pattern [sic] it might be interesting to further investigate whether other important classes of formal power series can be characterized in this manner. Again, the work of Lautemann, Schwentick and Thérien [27] can be used as a starting point where the so-called $k$-linear languages were considered.

*Note: Extracted verbatim from the arXiv/LMCS TeX source (Section Concluding Remarks and Future Work, 1001.2175v1.tex lines 2906-2910); paper-specific LaTeX macros rendered cleanly in standard mathematical notation.*

## Gate 1 Novelty Receipt (`2027-01-01T16:45Z`, `0` OpenAlex credits)

- **Dedup (prior-record check):** No duplicate entries found for `doi:10.2168/LMCS-6(1:5)2010` or `arXiv:1001.2175` across prior screened records, claims, external conjecture lists, or resolved reports (`0` hits). DOI `https://doi.org/10.2168/LMCS-6(1:5)2010` verified `HTTP 200` to matching LMCS journal page; PDF p. 1 visually checked for exact title, authors, pages, date, and CC-BY-ND license (PDF p. 34 footer).
- **Citation counts (`0` OpenAlex `search=` credits; free single-DOI lookup `X-RateLimit-Credits-Used = 0`):** OpenCitations v2 `doi:10.2168/LMCS-6(1:5)2010` = `9`; OpenAlex `cited_by_count` = `22`.
- **Follow-up / journal / thesis check:** Check Christian Mathissen, Manfred Droste, Paul Gastin, Andreas Maletti, and Ingmar Meinecke follow-ups (2010-2026) on weighted logics for $k$-linear / linear / visibly pushdown formal power series.

## Initial Tractability Note

- HIGH_SIGNAL (`16y`, LMCS 6(1:5), `OCv2=9/OA=22`). Very clean, concrete weighted-logic target: start with $1$-linear (linear context-free) formal power series over a commutative semiring $K$ ($0 \ne 1$) — adapt Lautemann–Schwentick–Thérien's matching-relation / single-set-quantifier characterization to weighted linear grammars!

## Resolution Summary (`2027-01-01`)

- **Result:** Proves exact equivalence over every **commutative semiring** $K$ ($0 \ne 1$, $k \ge 1$; note Mathissen fixes commutativity throughout at `L454–477`, VoR p. 4) between: (1) proper $k$-linear (metalinear of order $k$) formal power series, (2) projections $\pi_k(R)$ of regular WNWA series over $\mathrm{Nest}_n^{(k)}$, and (3) $\exists \nu.\,\varphi$ for $\varphi \in \mathrm{sRMSO}(K)$ or $\mathrm{sREMSO}(K)$ (both restricted and unrestricted over $\mathrm{Nest}_{|w|}$), together with $\mathrm{sRFO}(K)$ failure on $\{a^n b^n c^{2r}\}$ (even at $k=1, K=\mathbb{B}$) and $\Delta^+ X \Delta^+$ normal-form failure on $\{a^n b^n c^m\}$.
- **Artifacts:** [PROOF.md](PROOF.md) and [verify.py](verify.py) (prefix `88b184a7`, `10114` AST nodes, `RC=0`).
- **Scope:** Commutative semirings $K$ with $0 \ne 1$ (non-commutative semirings lie outside Mathissen's framework); single-$\exists M$ compression remains open. Not externally peer-reviewed or formalized in Lean 4.
