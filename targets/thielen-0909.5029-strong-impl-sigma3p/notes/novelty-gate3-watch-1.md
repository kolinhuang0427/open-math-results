# Gate 3 Novelty Audit — `thielen-0909.5029-strong-impl-sigma3p` (`watch-1`)

- **UTC timestamp:** `2026-12-25T12:10:38Z`
- **Reviewer:** `watch-1` (strictly independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-2`, and Pro auditor `audit-4`; `watch-2` excluded)
- **Primary source:** Clemens Thielen and Sven O. Krumke, *"Complexity of Strong Implementability"*, *ACAC 2009 / EPTCS* **4**:1–12 (`doi:10.4204/EPTCS.4.1`, `arXiv:0909.5029v1`, pure diamond-OA VoR), §1 p. 2.
- **Verdict:** **`PASS`** (**0 citations across ALL 4 citation endpoints** incl. `S2 HTTP 200`, **0 prior resolutions** across every registry, `MD sitemap 0/532`, `arXiv`, `GitHub`, and 5 web queries)

## 1. Citation Graph Closure (`OA` / `S2` / `OCv2`)

- **OpenAlex (`W2397771846`, HTTP `200`):** `EPTCS.4.1` and `arXiv.0909.5029` unified, **`cited_by_count=0`**, `filter=cites:` **`0/0`**.
- **Semantic Scholar (HTTP `200`, closed Gate 2 `429` gap):** `DOI:10.4204/EPTCS.4.1` → **`citationCount=0`**, `citations=[]`.
- **OpenCitations v2 (HTTP `200`):** `10.4204/EPTCS.4.1` `0`, `10.48550/arXiv.0909.5029` `0`.
- *(No `Crossref` retry needed; Gate 1 returned `200`, `is-referenced-by-count: 0`.)*

## 2. Mandatory Registries, `arXiv`, `GitHub` & `search_web`

- **Local `tools/novelty_grep.py`:** `0909.5029`, `"EPTCS.4.1"`, `"Thielen"`, `"Krumke"`, `"strongly implementable"`, `"strong implementability"` → `1` unrelated line across `1/687` files (`2612.37535v1`, temporal graph exploration).
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, **`532` URLs**; `2` hits (`infra-bayesian-update-uniqueness`, unrelated).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"0909.5029"` `{}`, `"Thielen"` `{}`; `"implementability"` & `"strong implementability"` returned only unrelated reports/outclaims (top 20 checked).
- **`lefttosolve.com/api/problems`:** HTTP `200` — `q=implementability` `0`, `q=mechanism+design` `3` unrelated.
- **`hexagonmath.org/api/v1/works`:** HTTP `200` — `q=0909.5029` `0`, `q=implementability` `2` unrelated (`2612.05297v1`, `2612.04067v2`).
- **`arXiv API`:** `id_list=0909.5029` → `v1` sole version; `au:Krumke AND (implementability OR mechanism OR Bayesian)` `4` (`0909.5029v1` + 3 unrelated); `au:Thielen AND (implementability OR mechanism OR equilibrium)` `5` (`0909.5029v1` + 4 unrelated); `"strong implementability"` `4` (`0909.5029v1` + 3 unrelated ML/compiler hits); `"full implementation" AND Bayesian AND complexity` `0`.
- **`HAL` JSON API:** `"0909.5029"` `0`, `"strong implementability"` `0`.
- **`Zenodo`:** `"0909.5029"` `0`, `"strong implementability"` `0`.
- **`DataCite`:** `0909.5029` `0`, `"strong implementability"` `2` (`0909.5029` itself + 1 superconducting magnet record).
- **`Figshare`:** `strong implementability` `5` unrelated hits.
- **`GitHub`:** repos `0909.5029` `0`, `Thielen+implementability` `0`; issues `"strong implementability"` `25` noisy software hits (top 5 unrelated).
- **`search_web` (5 queries):** `"Complexity of Strong Implementability"`, `"strong implementability" Bayesian PSPACE/Sigma_3`, `"full implementation" Bayesian complexity`, `Clemens Thielen site:tum.de/uni-kl.de/rptu.de`, computational complexity of full/strong implementation — `0` follow-up results placing strong implementability in $\Sigma_3^P$ or refuting its `PSPACE`-completeness conjecture.

## 3. Disclosed Residuals

- `DBLP` Anubis PoW (not bypassed); `GitHub` code search unauthenticated; `isitsolved`/`GitHub` issue noisy fuzzy tails (top hits inspected). Zero unread citing papers exist (`0` citations across `OA`, `S2`, `OCv2`, and `CR`).
