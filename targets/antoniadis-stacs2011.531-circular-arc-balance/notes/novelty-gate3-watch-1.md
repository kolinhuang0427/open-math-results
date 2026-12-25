# Novelty Gate 3 — `antoniadis-stacs2011.531-circular-arc-balance` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:24:16Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-1`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, and Pass-2 Pro auditor `audit-5`)
- **Verdict:** **`PASS`** (`0` prior resolutions of *STACS 2011* §4 Open Question 2 on optimal imbalance coloring of circular arcs; **closed Gate 2's `OpenAlex` and `isitsolved` `HTTP 500` residuals**, catching and PDFKit-scanning a brand-new Dec. 22, 2026 Zenodo citer `10.5281/zenodo.25537460` absent from both `S2` and `OCv2`!)

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-3.md` (`watch-3`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target: Antoniadis, Hüffner, Lenzner, Moldenhauer & Souza, *"Balanced Interval Coloring"*, *STACS 2011*, *LIPIcs* **9**:531–542 (`doi:10.4230/LIPIcs.STACS.2011.531`, `arXiv:1012.3932`, CC-BY-NC-ND; no journal extension found), §4 p. 541. Verdict:
  - **General $k$ (Theorem 1):** NP-hard / balanced ($\operatorname{imb} \le 1$) NP-complete for both closed pairwise-disjoint arcs (`1` vs. `2`) and half-open arcs (`0` vs. `2`), via reduction from `GJMP80` (`10.1137/0601025`).
  - **Fixed $k = 2$ (Theorem 2):** exact optimal imbalance ($\in \{0,1,2\}$) & constructive balanced coloring in $O(n^2)$ time for pairwise-disjoint endpoints (incl. full-circle arcs).
  - *(Fixed $k \ge 3$ remains open.)*

---

## 2. Citation Graph (Closed Gate 2 `OpenAlex` Residual!)

- **OpenAlex (`W1505213437`):** `HTTP 200`, `cited_by_count=2`, `meta.count=2`, **`2/2` returned**:
  1. **`W7254001969`** — Yunchao Ma (**2026-12-22**), *"Simultaneous suffix recovery in branching trees over varying alphabets"*, `doi:10.5281/zenodo.25537460` (`zenodo.25537461`, **absent from `S2` and `OCv2`**). Downloaded (`131,193 B`, 8 pp.) and extracted via Swift `PDFKit` (`21,421` chars): `antoniadis=1`, `balanced interval=1`, `stacs=1` (bibliography `[1]` only), **`circular=0`, `imbalance=0`**. **Clean.**
  2. **`W7214743406`** — Junho Hwang (Oct. 2026), *"An EPTAS for Vector Scheduling with Time Intervals"*, `arXiv:2609.33493` (18 pp., scanned clean in Gate 2: bib-only cite, `0` hits for `circular`/`imbalance`).
- **OpenAlex title search:** `HTTP 429` (stopped immediately without retry).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, `0/0` (matches Gate 2).
- **Semantic Scholar (`ARXIV:1012.3932`):** `HTTP 429` (stopped immediately without retry; G2 had `S2 DOI 1/1`).

---

## 3. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"STACS.2011.531"`, `"1012.3932"`, `"Balanced Interval Coloring"` | `0/677`, `0/677`, `0/677` |
| `tools/isitsolved_watch.py query --no-fail` | `Balanced Interval Coloring`, `Antoniadis` | `3` unrelated reports (`Erdős 824`, subset sums, Askey–Wilson); `{}` (**closed G2 `HTTP 500`**) |
| `lefttosolve.com` | `balanced interval coloring` | `HTTP 200`; `5` fuzzy hits (`0` relevant) |
| `hexagonmath.org` | `1012.3932`, `balanced circular arc coloring` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `STACS.2011.531 OR 1012.3932` | `HTTP 200`; `total=0` |
| `api.archives-ouvertes.fr` (`HAL`) | `"STACS.2011.531" OR "1012.3932" OR "Balanced Interval Coloring"` | `HTTP 200`; `1` (`hal-00573637` self) |
| `zenodo.org` | `"Balanced Interval Coloring" OR "STACS.2011.531"` | `HTTP 200`; `total=0` (`zenodo.25537461` caught via `OpenAlex` and scanned clean above) |
| `api.figshare.com` (POST) | `Balanced Interval Coloring` | `HTTP 200`; `5` unrelated hits |
| `arXiv API` | `all:"balanced" AND all:"circular arc" AND all:"coloring"` | `HTTP 200`; `1` unrelated (`1909.03872v1` balanced connected subgraph) |
| `api.github.com` | repos `STACS.2011.531 OR 1012.3932`; issues `"Balanced Interval Coloring" OR "STACS.2011.531" OR "1012.3932"` | `HTTP 200`; `0`; `6` (same 6 cleared in G2) |

- **`search_web` (`3` queries):** `"Balanced Interval Coloring" "circular" ("NP-hard" OR "NP-complete" OR "optimal" OR "imbalance")`, `"Antoniadis" "Hüffner" "Lenzner" "Moldenhauer" "Souza" "Balanced Interval Coloring" cited OR journal OR TCS OR Algorithmica`, `"arcs of a circle" "imbalance" "coloring" ("NP-complete" OR "NP-hard" OR "polynomial")`. **0 prior resolutions found.**

---

## 4. Disclosed Residuals

1. **API gaps / sparse indexing:** `OpenAlex` title search `HTTP 429` (stopped; `W1505213437 2/2` succeeded), `S2 ARXIV:1012.3932` `HTTP 429` (stopped; G2 `S2 DOI 1/1`), `Crossref` skipped (G2 `429`), `DBLP` skipped (Anubis PoW). Note sparse overall citation count (`OA=2`, `S2=1`, `OCv2=0`) for a 2011 paper — older non-indexed scheduling/discrepancy venues could exist outside these graphs.
2. **Scope note:** `Theorem 1` reduces from `GJMP80` (`10.1137/0601025`, general $k$); `Theorem 2` ($k=2$, $O(n^2)$) assumes pairwise-disjoint endpoints; **fixed $k \ge 3$** optimal imbalance remains open.
