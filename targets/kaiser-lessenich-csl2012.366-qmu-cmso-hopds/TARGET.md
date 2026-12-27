---
id: kaiser-lessenich-csl2012.366-qmu-cmso-hopds
title: "Computability of Qμ[#MSO] Formulas on Higher-Order Pushdown Systems and Recursion Schemes"
domain: "tcs / formal-methods / logic / automata / infinite-state-verification"
source: "Łukasz Kaiser and Simon Leßenich, 'A Counting Logic for Structure Transition Systems', Computer Science Logic 2012 (CSL'12), LIPIcs Vol. 16, pp. 366–380 (September 2012; 0 errata), Section 7, pp. 379–380"
identifiers: ["doi:10.4230/LIPIcs.CSL.2012.366", "urn:nbn:de:0030-drops-36848"]
source_paper: "Łukasz Kaiser and Simon Leßenich, 'A Counting Logic for Structure Transition Systems', CSL 2012, LIPIcs Vol. 16, pp. 366–380 (DOI: 10.4230/LIPIcs.CSL.2012.366; URN: urn:nbn:de:0030-drops-36848; CC BY-NC-ND 3.0)"
source_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2012.366"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol016-csl2012/LIPIcs.CSL.2012.366/LIPIcs.CSL.2012.366.pdf"
vor_pdf_bytes: 590268
vor_pdf_pages: 15
vor_pdf_sha256: "d3e3f1fbba539c0901fb069bae33b208b0bd1638acbdd9098bd9cd5ac18b265b"
source_date: "2012-09-03"
age_years: 14.3
status: reported
outcome: proved
owner: scout-5
updated: "2026-12-27T09:53:51Z"
---

# Computability of $Q\mu[\#\mathrm{MSO}]$ Formulas on Higher-Order Pushdown Systems and Recursion Schemes

> **Disclaimer:** Candidate positive resolution for all **plain** (non-collapsible) order-$k$ higher-order pushdown systems ($k \ge 1$) with structure assignment definable by a fixed $C$-copy MSO interpretation from $\mathrm{enc}_{\mathrm{bot}}(s)$. Collapsible HOPDS / unsafe HORS and rule-stack order-$k$ tree-producing pushdown systems remain explicitly open. **Not externally peer-reviewed and not formalized in Lean 4.**

## Problem Statement (Verbatim from Source)

From Łukasz Kaiser and Simon Leßenich, *"A Counting Logic for Structure Transition Systems"*, *CSL 2012*, *LIPIcs* Vol. 16, Section 7 (Conclusion), pp. 379–380:

> "As we show, the value of a $Q\mu[\#\mathrm{MSO}]$ formula is computable on an important class of infinite structure transition systems which generalize both pushdown systems and regular tree grammars. This raises interesting new questions whether this result can be extended, e.g. if the value of a $Q\mu[\#\mathrm{MSO}]$ formula is computable on higher-order pushdown systems or recursion schemes, and in general which results for Boolean logics can be generalized to the counting case."

**Decision Question:** Given a formula $\psi \in Q\mu[\#\mathrm{MSO}]$, a higher-order pushdown system (HOPDS) or higher-order recursion scheme (HORS) generating a structure transition system (with finite relational structures attached to configurations), and an initial configuration $c_0$, is the value $\llbracket \psi \rrbracket(c_0) \in \mathbb{Z}_\infty := \mathbb{Z} \cup \{-\infty, +\infty\}$ computable?

## Primary Source & VoR Provenance

- **Paper:** Łukasz Kaiser and Simon Leßenich, *"A Counting Logic for Structure Transition Systems"*, *CSL 2012*, *LIPIcs* Vol. **16**, pp. 366–380 (`2012-09-03`, `14.3` years old, `0` errata on landing page, `CC BY-NC-ND 3.0`).
- **Canonical landing page & VoR PDF:** [`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2012.366`](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2012.366), PDF [`https://drops.dagstuhl.de/storage/00lipics/lipics-vol016-csl2012/LIPIcs.CSL.2012.366/LIPIcs.CSL.2012.366.pdf`](https://drops.dagstuhl.de/storage/00lipics/lipics-vol016-csl2012/LIPIcs.CSL.2012.366/LIPIcs.CSL.2012.366.pdf) (`590,268` bytes, `15` pages matching published `pp. 366–380`, SHA-256 `d3e3f1fbba539c0901fb069bae33b208b0bd1638acbdd9098bd9cd5ac18b265b`).

## Resolution Summary

See [`PROOF.md`](PROOF.md) for the complete self-contained proof.

- **Main Theorem (Positive Resolution for All Plain Order-$k$ HOPDS, $k \ge 1$):** For every order $k \ge 1$, every plain (non-collapsible) order-$k$ HOPDS $\mathcal{A}$ with structure assignment $\mathfrak{m}(s) = \mathcal{I}(\mathrm{enc}_{\mathrm{bot}}(s))$ for a fixed $C$-copy MSO interpretation $\mathcal{I}$ (subsuming $\mathrm{top}(s)$, $\mathrm{enc}(s)$, $\mathrm{enc}_{\mathrm{bot}}(s)$, and $\mathrm{tree}(s)$), every initial configuration $c_0$, and every closed $\psi \in Q\mu[\#\mathrm{MSO}]$, the value $\llbracket \psi \rrbracket^{\mathfrak{S}(\mathcal{A})}(c_0) \in \mathbb{Z}_\infty$ is **computable**.
- **Proof structure:** (1) NNF threshold commutation $\pi_t \circ \llbracket \alpha \rrbracket = \llbracket \alpha^{\ge t} \rrbracket \circ \pi_t$ reduces finite-value computation to deciding $\pm\infty$ (once finite, test $t = 0, \pm 1, \pm 2, \dots$ via plain order-$k$ HOPDS parity games); (2) exact $C$-copy $n$-ary-to-unary pigeonhole sandwich $\psi^{\ge (Ct)^N} \Rightarrow \widetilde{\psi}_+(t) \Rightarrow \psi^{\ge t}$ reduces $\llbracket \psi \rrbracket(c_0) < +\infty$ to $\exists t \ge 2.\,\neg\widetilde{\psi}_+(t)$; (3) finite-monoid global invariant $I_k$ and deterministic top-down `probe` unfolding produce a safe order-$k$ recursion scheme $G$ (Knapik–Niwiński–Urzyczyn *FoSSaCS 2002*); (4) a one-counter one-way alternating $B$-automaton $\mathcal{B}$ satisfies $\mathcal{B}$ $n$-accepts $\mathrm{BT}(G) \iff \mathfrak{S}(\mathcal{A}), c_0 \models \neg\widetilde{\psi}_+(n+1)$, decided by Theorem 3.1 of Barozzini–Clemente–Colcombet–Parys (*Fund. Inform.* **188**(3):127–178, 2022; `arXiv:2004.12187v6`, SHA-256 `e14254e4450e834c2377fd66714129efff2cdd2529d51a42becb2380784b3785`).
- **Gate 2 novelty receipt:** [`notes/novelty-g2-watch-4.md`](notes/novelty-g2-watch-4.md) returned **`G2_PASS`** (`7` disjoint non-VoR non-self OA PDFs / `190` pp. scanned, `0` specific hits; **disclosed residual:** Simon Leßenich's 2015 RWTH Aachen PhD thesis PDF `publications.rwth-aachen.de/record/466786/files/466786.pdf` served a JavaScript challenge page and was **not** bypassed or inspected; web summaries describe it as covering counter parity games, `Qμ[#MSO]` from *CSL 2012*, and `qcMSO` from *CSL 2015*).

## Verification

Command: `.venv/bin/python -B -W error -u targets/kaiser-lessenich-csl2012.366-qmu-cmso-hopds/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer `+`, `-`, `*` arithmetic, zero floats/div/mod/pow/shifts/bitwise ops, single `open` call in `ast_self_audit`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=6831
KL12_QMU_HOPDS_OK ik3_ops=85 max_raw3=17 ik4_ops=85 max_raw4=34 max_nodes4=29 thresh_k=-5..5 sandwich_c4n3=4 alt_n=0..5
ALL_CHECKS_PASSED
```

Checks: order-$3$ $I_3$ + `probe_s3` for `enc(s)` ($85$ ops), order-$4$ $I_4$ + `probe_enc_bot_k` for `enc_bot(s)` + $(k+1)$-copy FO interpretation `tree(s)` ($85$ ops, incl. empty stack), exact NNF threshold commutation $\pi_t$ ($t \in [-5, 5]$ on cyclic 4-state STS across 5 formulas incl. negative, $0$-ary, and empty-$\Box_b$ cases), $C = 4, N = 3$ pigeonhole sandwich, and alternating $\nu X.\mu Y$ formula vs $\chi(n+1)$ ($n \in \{0, \dots, 5\}$).

## Scope and Non-Claims

- Resolves all **plain** (non-collapsible) order-$k$ HOPDS ($k \ge 1$) with structure assignment $\mathfrak{m}(s) = \mathcal{I}(\mathrm{enc}_{\mathrm{bot}}(s))$ for any fixed $C$-copy MSO interpretation $\mathcal{I}$.
- **Explicitly excludes (still open):** collapsible HOPDS / unsafe HORS, and rule-stack order-$k$ tree-producing pushdown systems.
- Relies on published Theorem 3.1 of Barozzini–Clemente–Colcombet–Parys (`arXiv:2004.12187v6` / *Fund. Inform.* **188**(3):127–178, 2022), Knapik–Niwiński–Urzyczyn (*FoSSaCS 2002*), and Carayol–Hague–Meyer–Ong–Serre (*LICS 2008*).
- `verify.py` validates finite instances only; it is not a machine-checked proof of the general theorem.
- Not externally peer-reviewed and not formalized in Lean 4.
