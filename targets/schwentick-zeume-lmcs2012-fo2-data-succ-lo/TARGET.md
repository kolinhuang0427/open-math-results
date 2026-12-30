---
slug: "schwentick-zeume-lmcs2012-fo2-data-succ-lo"
title: "Finite Satisfiability of FO² with Successor on Positions and Linear Order / Successor on Data"
source: "Thomas Schwentick and Thomas Zeume, 'Two-Variable Logic with Two Order Relations', Logical Methods in Computer Science 8(1:15), 2012, pp. 1–27 (submitted Feb 2, 2011, published Mar 2, 2012; 0 errata), Table 1 & Section 5, p. 26"
doi: "10.2168/LMCS-8(1:15)2012"
identifiers: ["doi:10.2168/LMCS-8(1:15)2012", "arXiv:1110.1439v3", "lmcs:715"]
vor_url: "https://lmcs.episciences.org/715"
vor_pdf_url: "https://lmcs.episciences.org/715/pdf"
vor_pdf_sha256: "b49f05ddc5955e611ea2e50dbb10263912fd13d43b7cc81952ed8a1f6325bc04"
license: "CC BY-ND 2.0"
status: reported
owner: attack-2
outcome: proved
reported_utc: "2026-12-30T04:44:33Z"
updated: "2026-12-30T04:44:33Z"
---

# Finite Satisfiability of $\mathrm{FO}^2$ on Data Words with Position Successor and Ordered Data

> **Disclaimer:** Screened open problem entry with exact pure-integer verification of small finite instances from the source paper (§2 plane-point bijection and §4 Fig. 6 PCP encoding) only; **no decidability or complexity resolution is claimed**, not externally peer-reviewed, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Thomas Schwentick and Thomas Zeume, *"Two-Variable Logic with Two Order Relations"*, *Logical Methods in Computer Science* **8**(1:15), 2012, pp. 1–27 (`submitted Feb. 2, 2011, published Mar. 2, 2012`, **14.8 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://lmcs.episciences.org/715`](https://lmcs.episciences.org/715) (`0` errata, `CC BY-ND 2.0` on PDF p. 27), PDF [`https://lmcs.episciences.org/715/pdf`](https://lmcs.episciences.org/715/pdf) (`338,799` bytes, `27` pages matching published `pp. 1–27`, SHA-256 `b49f05ddc5955e611ea2e50dbb10263912fd13d43b7cc81952ed8a1f6325bc04`).
- **Preprint record:** `arXiv:1110.1439v3` (no later versions).

## Open Questions (Verbatim)

Over finite data words with ordered data (§2, p. 5) and finite ordered structures $\mathrm{FinOrd}(\le_1, [\preceq_2, S_2])$ (§2, p. 4), the paper proves finite satisfiability of $\mathrm{FO}^2(\le_1, [\preceq_2, S_2])$ is `EXPSPACE`-complete (including $\mathrm{FO}^2(\le_1, \le_2)$), while $\mathrm{FO}^2$ with two total preorders or one total preorder and two linear orders is undecidable.

Table 1 (*Summary of results on Finite Satisfiability of $\mathrm{FO}^2$ on data words with ordered data values*, p. 26) leaves three explicit `?` entries when positions carry only **Successor**:
- Data = **Successor**, Positions = **Successor**: `?`
- Data = **Linear Order**, Positions = **Successor**: `?`
- Data = **Successor & Linear Order**, Positions = **Successor**: `?`

Section 5 (*Conclusion*, p. 26) additionally records the exact complexity gap for $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$:

> *"The lower bound for finite satisfiability of $\mathrm{FO}^2(\le_1; \preceq_2)$ from Theorem 4.1 does not immediately carry over to $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ as the translation of a $\mathrm{FO}^2(\le; \preceq)$ formula $\phi$ into a $\mathrm{FO}^2(\Sigma, \le, \preceq)$ formula might yield an alphabet of exponential size in $|\phi|$. Thus, there remains a gap between the $\mathrm{EXPSPACE}$ upper bound from Corollary 3.2 and the $\mathrm{NEXPTIME}$ lower bound from [BMS+06]."*

*(Subsequent work by Kieroński resolved the separate gap between two and eight linear orders noted on p. 26 by proving three linear orders undecidable; that question is excluded from this target. Moreover, Manuel–Schwentick–Zeume [`arXiv:1306.3418v1`, Jun. 2013, Thm. 1] proved finite satisfiability of $\mathrm{FO}^2(+1_l, +1_p)$ undecidable, resolving the two position-successor rows involving data successor; only the position-successor / data-linear-order row $\mathrm{FO}^2(+1_l, \le_p)$ and the fixed-alphabet $\mathrm{EXPSPACE}$-vs-$\mathrm{NEXPTIME}$ gap remain to verify alongside Manuel–Zeume, *CSL 2013*, `doi:10.4230/LIPIcs.CSL.2013.484`.)*

## Why This Matters & Exact Obstruction

- Finite satisfiability of $\mathrm{FO}^2$ on data words with *linear order* on positions and *linear order (+ successor)* on data is `in EXPSPACE`, whereas adding *both* successor and linear order on positions makes all three rows undecidable. The middle column (position *successor* alone, without position linear order) governs whether local step-by-step position comparisons stay decidable over ordered data.
- For $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$, fixing a finite alphabet $\Sigma$ blocks the paper's unrestricted-unary-predicate encoding of exponential-width corridor tilings unless the unary markers can be compressed without losing `EXPSPACE`-hardness.

## Verification

Command: `.venv/bin/python -B -W error -u targets/schwentick-zeume-lmcs2012-fo2-data-succ-lo/verify.py` (exit `0`, `<2s`, `ALL CHECKS PASSED`). Promoted verbatim from `notes/attack-2-verify.py` (SHA-256 `07bed1719a37361b058c3f42a72b0bb8287b209a8f88dad970cd2cbca68a5fb9`; pre-existing screening baseline preserved at [`notes/screening-verify-baseline.py`](notes/screening-verify-baseline.py), SHA-256 `9a4886d262a99a4243c60c793022949051c23aa81e6367b32b111aadb601976f`). Zero floats / zero `Div`/`FloorDiv`/`Mod`. Verifies exact helper AST size identities, `300` completeness + `3,165` exhaustive soundness (all `633` preorders × `5` sentences) + `525` random soundness checks, and end-to-end `N=1,2` ATM checks (incl. pure `|Sigma|=1` recovery and rejecting exhaustive check `=256`).

## Resolution (`#421`, reported `2026-12-30`)

- **Outcome:** `proved` (**strict L15 scope:** settles *LMCS* 2012 §5 p. 26 & `arXiv:2610.20937v2` §7 p. 18 — finite satisfiability of $\mathrm{FO}^2(\Sigma, \le_1, \preceq_2)$ and $\mathrm{FO}^2(\Sigma, \le_1, [\preceq_2, S_2])$ is **`EXPSPACE`-complete** for every non-empty explicit alphabet $\Sigma$, even fixed $|\Sigma| = 1$, without $S_2$ and without equality `=`, via an $O(|\phi|^2)$ logspace reduction eliminating arbitrary overlapping unary predicates plus a self-contained `EXPSPACE`-hardness proof of equality-free $\mathrm{FO}^2(\le_1, \le_2)$ with unary predicates and a linear $O(|\phi|)$ variant for $|\Sigma| = k+1$).
- **Label:** `written proof, internally audited` *(this is not external peer review and not formalized in Lean 4).*
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-2-proof.md`, SHA-256 `693b1157558b979a707f467b04355f928237e8d55373c0dee896c860f4ee367c`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-2-verify.py`, SHA-256 `07bed1719a37361b058c3f42a72b0bb8287b209a8f88dad970cd2cbca68a5fb9`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `95ad4a8640137c9d4948db2f4c63885bab706e530665fadc7b1d21a6f6c4e6e3`; records `N1–N2` & independent edge-case checks)
  - Internal audit: blind Pro `audit-1` **R1 PASS** ([`notes/audit-1-r1.md`](notes/audit-1-r1.md), `a0af7fe9c095e97ce22b8f1ad4e0cc522be12724170a9838709aa8e3a79b621d`, `0` blocking, `0` proof gaps, `2` minor notes `N1–N2`)
  - Novelty: G2 `watch-3` `CLEAR` ([`notes/watch-3-g2.md`](notes/watch-3-g2.md), `0e9d38a9eb784a2ee37e8761fc5680ddd0eaa504fe65bb8e16ff3de2d3b67b0a`); G3 `watch-4` `PASS/CLEAR` ([`notes/watch-4-g3.md`](notes/watch-4-g3.md), `d767be1dc3ddaed75f6245cf739056885774890ad2fa75a925ad215f4be5225d`)

## Scope and Non-Claims

- **Strict L15 Scope:** Does **not** settle Table 1 row $\mathrm{FO}^2(+1_l, \le_p)$ (confirmed open in *CSL 2013*, `c55c31d8b69e557c81125ee1f25d060ec02b404e46786c930e3a90111afc9026`) or single-occurrence explicit-alphabet $\mathrm{FO}^2(\Sigma, \le_1, \le_2)$ — both explicitly remain open.
- This proof and [verify.py](verify.py) are **not external peer review** and **not formalized in Lean 4**.
