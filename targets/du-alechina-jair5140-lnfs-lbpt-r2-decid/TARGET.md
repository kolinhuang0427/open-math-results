---
slug: du-alechina-jair5140-lnfs-lbpt-r2-decid
title: "Decidability of Satisfiability for LNFS and LBPT in 2D Euclidean Space"
status: reported
reported_utc: 2026-12-29T22:19:07Z
outcome: settled-negative-undecidable
owner: attack-5
updated: "2026-12-29T22:19:07Z"
source: "H. Du & N. Alechina, Qualitative Spatial Logics for Buffered Geometries, Journal of Artificial Intelligence Research 56 (2016), 693-745, Section 10 / Discussion (p. 734)"
doi: "10.1613/jair.5140"
vor_url: "https://www.jair.org/index.php/jair/article/view/11021"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11021/26184"
vor_pdf_sha256: "16c834d077ba4c2dede117a5a8508831871fa07359971f08f94b531cde7e183e"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2016 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.5140", "jair:11021/26184"]
tags: ["decidability", "spatial-logic", "euclidean-geometry", "buffered-geometries", "metric-spaces", "diamond-oa"]
---

# Target: Decidability of Satisfiability for `LNFS` and `LBPT` in 2D Euclidean Space

> **Disclaimer (updated `2026-12-29T22:19:07Z`):** **UNDECIDABLE ($\Pi^0_1$-HARD) FOR BOTH `LNFS` AND `LBPT` (#404, `written proof, internally audited`)** — see [`PROOF.md`](PROOF.md) and [`AUDIT.md`](AUDIT.md). Not externally peer reviewed, and not formalized in Lean 4.

- **Source:** Heshan Du and Natasha Alechina, *Qualitative Spatial Logics for Buffered Geometries*, *Journal of Artificial Intelligence Research* **56** (2016), 693–745 (submitted `03/16`, published `08/16`; age `10.4` years as of Dec 2026), p. 734 / PDF p. 42.
- **PDF checked (publisher VoR):** `53` pages (exact match to printed `pp. 693–745`), `649,265` bytes, SHA-256 `16c834d077ba4c2dede117a5a8508831871fa07359971f08f94b531cde7e183e`, zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**p. 734 / PDF p. 42:**
> "Wolter and Zakharyaschev (2003, 2005) proved that the satisfiability problem for a finite set of $\mathrm{MS}(\mathbb{Q}_{\ge 0})$ formulas in a 2D Euclidean space $\mathbb{R}^2$ is undecidable, whilst its proper fragments may be decidable. We proved that the satisfiability problem for a finite set of $\mathrm{LNF}$ formulas in a 2D Euclidean space is decidable in $\mathrm{PSPACE}$ (Du, 2015), but whether the satisfiability problem for a finite set of $\mathrm{LNFS}/\mathrm{LBPT}$ formulas in a 2D Euclidean space is decidable is still unknown. It also remains open that whether the $\mathrm{LNF}/\mathrm{LNFS}/\mathrm{LBPT}$ calculus is complete for models based on a 2D Euclidean space."

**Prior-art credit (second sentence already resolved):** Du and Alechina (*AAAI 2019*, *"Qualitative Spatial Logic over 2D Euclidean Spaces Is Not Finitely Axiomatisable"*) resolved the **completeness** question in the negative (the metric-space calculi are neither complete for $\mathbb{R}^2$ nor finitely axiomatizable over $\mathbb{R}^2$). This target tracks strictly the **first** question: **decidability** of finite satisfiability for `LNFS` and `LBPT` over $\mathbb{R}^2$.

## Screening Findings (Exact Finite Witness & Obstruction)

1. **Exact metric-vs-$\mathbb{R}^2$ separation witness (p. 734, `verify.py`):** Four equidistant points $p_0, p_1, p_2, p_3$ with $d(p_i, p_j) = 1$ ($i \neq j$) satisfy all `64` metric-space triangle inequalities, yet have exact 4-point Cayley–Menger determinant `+4 != 0` (requiring dimension `3`, impossible in $\mathbb{R}^2$, whereas the equilateral triangle has `CM3 = -3 < 0` and the unit square has `CM_SQUARE = 0`).
2. **Exact obstruction:** For point-only `LNF`, finite satisfiability in $\mathbb{R}^2$ reduces directly to the existential theory of the reals $\exists\mathbb{R} \subseteq \mathrm{PSPACE}$ (assigning one coordinate pair $(x_i, y_i) \in \mathbb{R}^2$ per variable). In contrast, `LNFS` and `LBPT` quantify over **non-empty bounded subsets / spatial regions** of $\mathbb{R}^2$ (with Hausdorff-like buffered tolerance $\sigma$), so a single variable denotes an arbitrary set of points in $\mathbb{R}^2$ — requiring either a small-finite-point-set model theorem inside $\mathbb{R}^2$ (yielding decidability in $\exists\mathbb{R}$ / $\mathrm{PSPACE}$ or `NEXPTIME`) or an undecidability reduction from $\mathrm{MS}(\mathbb{Q}_{\ge 0})$ / tiling / grid encodings via buffered region intersections.

## Result Summary (`reported` `2026-12-29T22:19:07Z` as `#404`, `written proof, internally audited`)

Complete negative resolution (**UNDECIDABLE, $\Pi^0_1$-hard**) of finite satisfiability over $\mathbb{R}^2$ for **both** `LNFS` and `LBPT` (already for finite conjunctions of `BEQ`/`BPT`, `FAR`, and $\neg\mathrm{NEAR}$ literals) via polynomial-time reduction from unconstrained $\mathbb{Z}^2$ Wang tiling in [`PROOF.md`](PROOF.md) (exact copy of `notes/attack-5-proof.md`, kept verbatim after R1 PASS; promoted [`verify.py`](verify.py) exit `0`; original screening baseline archived at `notes/screening-verify-scout-3.py` `4f90a2b1…`; independent blind `audit-2` **R1 PASS** with `0` blocking / `1` minor expository note `N1` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-3` `CLEAR` closing `7/7` S2 citers incl. *AAAI 2019* p. 7 verbatim; disjoint G3 `watch-4` `CLEAR`).

## Verification Baseline

Promoted command: `.venv/bin/python -B -W error -u targets/du-alechina-jair5140-lnfs-lbpt-r2-decid/verify.py` (exit `0`, imports `['ast', 'sys']`, `7,633` AST nodes, `floats=0`, `binops=['Add', 'Mult', 'Sub']`, ending `CONCRETE_MODELS=5964 | SIGMA0_LBPT=49 | ALL_CHECKS_PASSED`). Original Cayley–Menger baseline preserved at `notes/screening-verify-scout-3.py`.

## Scope and Non-Claims

- Settles the first question on p. 734 of *JAIR* **56** (2016) completely in the negative (**undecidable, $\Pi^0_1$-hard** for both `LNFS` and `LBPT` over $\mathbb{R}^2$); second question on completeness/non-finite-axiomatizability remains credited to Du & Alechina (*AAAI 2019*).
- No upper bound beyond $\Pi^0_1$-hardness is claimed, and bounded/finite/convex fragments are not claimed; `PROOF.md` is kept verbatim with `audit-2` minor expository note `N1` logged in [`AUDIT.md`](AUDIT.md).
- Novelty residuals (`OA`/`CR`/`S2` keyword searches `429`, `DC` TO, unfiltered `arXiv` physics/UAV noise, `FS` 5 noise titles, unread paywalled bodies, `GH code 401`, `DBLP`/`zbMATH` not bypassed) are disclosed in [`AUDIT.md`](AUDIT.md).
- This is an internally audited proof, not external peer review, and not formalized in Lean 4.
