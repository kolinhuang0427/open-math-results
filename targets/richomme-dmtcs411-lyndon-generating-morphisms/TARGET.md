---
slug: "richomme-dmtcs411-lyndon-generating-morphisms"
title: "Characterization of Morphisms Generating an Infinite Lyndon Word (|A| >= 3)"
source: "Gwénaël Richomme, 'On morphisms preserving infinite Lyndon words', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 9:2 (2007), pp. 89–108 (received Nov 15, 2004, revised Apr 23, 2005, accepted May 2, 2005; 0 errata), Section 10, p. 105"
doi: "10.46298/dmtcs.411"
identifiers: ["doi:10.46298/dmtcs.411", "hal:hal-00599743", "dmtcs:411"]
vor_url: "https://dmtcs.episciences.org/articles/411"
vor_pdf_url: "https://dmtcs.episciences.org/articles/411/download"
vor_pdf_sha256: "7896b299e401d9bf0da8bfacbee42fa7cf2a4d4b8f77c11b08e9e56e9eaff4d9"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: 2026-12-30T00:25:28Z
outcome: proved
owner: attack-3
updated: "2026-12-30T00:25:28Z"
---

# Characterization of Morphisms Generating an Infinite Lyndon Word ($|A| \ge 3$)

> **Disclaimer (updated `2026-12-30T00:25:28Z`):** **SECTION 10 p. 105 RESOLVED (#411, `written proof, internally audited`)** — see [`PROOF.md`](PROOF.md) and [`AUDIT.md`](AUDIT.md). Complete unconditional structural characterization & decidability for all finite ordered alphabets $(A, \prec)$ and all prolongable endomorphisms $f: A^* \to A^*$ (incl. non-primitive and erasing). **NOT externally peer reviewed**, and **NOT formalized in Lean 4**.

## Primary Source & VoR Provenance

- **Paper:** Gwénaël Richomme, *"On morphisms preserving infinite Lyndon words"*, *DMTCS* Vol. **9:2** (2007), pp. 89–108 (`received 15 Nov 2004, revised 23 Apr 2005, accepted 2 May 2005`, **21.6 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/articles/411`](https://dmtcs.episciences.org/articles/411) (license `https://about.hal.science/hal-authorisation-v1`, `0` visible errata), PDF [`https://dmtcs.episciences.org/articles/411/download`](https://dmtcs.episciences.org/articles/411/download) (`217,945` bytes, `20` pages matching `pp. 89–108`, SHA-256 `7896b299e401d9bf0da8bfacbee42fa7cf2a4d4b8f77c11b08e9e56e9eaff4d9`).
- **HAL record:** `hal-00599743`.

## Open Problem Statement (Verbatim, Section 10, p. 105)

> *"A second question is: which are the morphisms that generate an infinite Lyndon word? Let $A$ be an ordered alphabet with $a$ its least letter. Let $f$ be a morphism such that $f^\omega(a) = \lim_{n \to \infty} f^n(a)$ exists and is an infinite word. One can verify that if $f$ is a Lyndon morphism or if $f$ preserves infinite Lyndon words then the previous limit is an infinite Lyndon word. But there exist morphisms that generate an infinite Lyndon word without preserving finite or infinite Lyndon words. This is the case of the morphism $f$ defined on $\{a < b\}$ by $f(a) = aba$ and $f(b) = bb$: for $n \ge 0$ the words $f^n(ab)$ are Lyndon words that are prefixes of $f^\omega(a)$; $f(a^2 b^\omega)$ is not a Lyndon word."*

*(Definition, p. 89: a finite or infinite word is a Lyndon word if it is strictly smaller in lexicographic order than all of its proper suffixes.)*

## Screening Findings & Proof Lead

- **Dedup & novelty check:** `0` hits for `dmtcs.411` / `hal-00599743` / `Richomme` / `"infinite Lyndon"` across existing entries, `RESULTS.md`, and `0/905` local snapshot files.
- **Partial prior-art update:** The **binary case** ($|A| = 2$) was completely characterized by Gwénaël Richomme and Patrice Séébold (*"A Characterization of Binary Morphisms Generating Lyndon Infinite Words"*, *WORDS 2021*, LNCS **12847**:160–171, `arXiv:2105.01327`). Web searches found no extension characterizing general ternary or arbitrary-alphabet ($|A| \ge 3$) endomorphisms generating an infinite Lyndon word (nor a decidability/complexity characterization of the $|A| \ge 3$ problem).
- **2-line verdict:** Crisp 21.6-year-old combinatorics-on-words characterization/decidability problem for $|A| \ge 3$ (the binary case is settled by Richomme–Séébold 2021), cleanly asking for a syntactic characterization or decision procedure for whether $f^\omega(a)$ is an infinite Lyndon word.

## Result Summary (`reported` `2026-12-30T00:25:28Z` as `#411`, `written proof, internally audited`)

Complete unconditional structural characterization and decidability for **all** finite ordered alphabets $(A, \prec)$ (including $|A| \ge 3$) and **all** prolongable endomorphisms $f: A^* \to A^*$ (including non-primitive and erasing morphisms) in [`PROOF.md`](PROOF.md) (exact copy of R3-repaired `notes/attack-3-proof.md`, kept verbatim after R3 PASS; promoted [`verify.py`](verify.py) exit `0`; original baseline archived at `notes/screening-verify-baseline.py` `df5f4c75…`; blind `audit-2` R1 FAIL → R2 FAIL → **R3 PASS** with `0` blocking, `0` nits, `0` regressions in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-3` `CLEAR`; disjoint G3 `watch-4` `CLEAR`):
- **Theorem A:** Exact characterization & decidability across all 3 canonical regimes (Case 0 Single-$a$, Case B periodic $\pi_a(\mathbf{w}) = v^\omega$ via Universal Anti-Collision Lem. 6.1 & Gap Realizability Lem. 6.2, Case A aperiodic primitive $\pi_a(\mathbf{w})$ via Exact Preimage Uniqueness Thm. 7.1, self-inductive `(H1)+(H2')+(H3'')`, & Dual Search Thm. 7.2).
- **Theorem B:** Prefix-Nielsen Reduction (Thm. 3.2), `D0L-PREFIX` (Thm. 4.1), general `D0L-LEX-DOMINANCE` (Thm. 4.2), and 2-variable Seed-Gap Dominance (Thm. 5.1).
- **Theorems C & D:** Return-word order-isomorphism characterization for primitive morphisms (Thm. C) and explicit $|A| \ge 3$ obstructions (arbitrary-delay $f_K$, non-order-preserving primitive ternary morphism, and reduction from `D0L-LEX-DOMINANCE`, Thm. D).

## Verification

Promoted command: `.venv/bin/python -B -W error -u targets/richomme-dmtcs411-lyndon-generating-morphisms/verify.py` (exit `0`, stdlib `['ast', 'math', 'sys']`, `35,411` AST nodes, `fconsts=0`, `divs=0`; ends `THM_D_OBSTRUCTIONS_OK delay_K=1..5 non_ord_prim=True gadget_instances=9` / `ALL_CHECKS_PASSED`). Original baseline preserved at `notes/screening-verify-baseline.py`.

## Scope and Non-Claims

- Complete resolution for all finite ordered alphabets $(A, \prec)$ and all prolongable endomorphisms $f: A^* \to A^*$ (binary case previously characterized by Richomme–Séébold, *WORDS 2021*, `arXiv:2105.01327v1`).
- Novelty residuals (`OA filter`/`CR`/`S2 work 2105` `429`, `ZN q1` TO, unread `2007–2013` citers, `Goč–Saari–Shallit 2013`, `Palomar` unprobed, `GH code 401`, `DBLP`/`zbMATH` not bypassed) are disclosed in [`AUDIT.md`](AUDIT.md).
- This is an internally audited proof, **not external peer review**, and **not formalized in Lean 4**.
