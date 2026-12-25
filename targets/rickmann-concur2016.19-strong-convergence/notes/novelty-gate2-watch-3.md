# Gate 2 Novelty Audit — `rickmann-concur2016.19-strong-convergence` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T07:52:04Z`
- **Reviewer:** `watch-3` (independent; **excluded from Gate 3 on this target**)
- **Target:** `targets/rickmann-concur2016.19-strong-convergence/` — Christina Rickmann, Christoph Wagner, Uwe Nestmann, and Stefan Schmid, *"Topological Self-Stabilization with Name-Passing Process Calculi"*, *CONCUR 2016* (*LIPIcs* **59**:19:1–19:15, `doi:10.4230/LIPIcs.CONCUR.2016.19`, `arXiv:1604.04197v1`, **`CC-BY`**, `10.3` yrs old), Section 5 (*Future Work*, p. 19:14).
- **Verdict:** **`PASS`** (0 prior proofs of general strong convergence without an oracle found; **100% (`3/3`) of OpenAlex citing records + `2109.14125v1` scanned in full text**; sparse citation residuals disclosed below).

## 1. Verbatim VoR Verification

Downloaded & extracted final pure-OA VoR `LIPIcs.CONCUR.2016.19.pdf` (`633,213B`, **`15` pp.**, `PDFKit`). Verified:
- License line 45: `licensed under Creative Commons License CC-BY` (pure OA, no paywalled journal extension).
- Verbatim open problem, Section 5 (*Future Work*, p. 19:14, lines 649–650):
  > *"Future Work. As we strongly conjecture strong convergence to hold in general, the primary goal is a convergence proof for the general case that works without any oracle at all."*
- Matches `TARGET.md` verbatim. Also confirmed lines 651–667 outline why prior attempts stalled (keep-alive messages reestablishing removed edges; longest-edge linearization elimination left open).

## 2. Citation Graph & Full-Text OA PDF Scans (`3/3` OA Citers Scanned!)

- **OpenAlex (`W2963118408`, `filter=cites:W2963118408`):** `HTTP 200` (`rem=$0.0943`), **`3/3` records** — ALL scanned in full text:
  1. `2020` — Michael Feldmann, Christian Scheideler, Stefan Schmid, *"Survey on Algorithms for Self-stabilizing Overlay Networks"*, *ACM CSUR* **53**(4):74 (`10.1145/3397190`). Downloaded OA author preprint `http://eprints.cs.univie.ac.at/6330/1/49-csur20.pdf` (`1,790,721B`, **`35` pp.**, `PDFKit`; `univie.ac.at/ct/stefan/csur20.pdf` returned `404`). Listed only as bib entry `[52]` (`0` body hits for `Rickmann`/`LINall`/`strong convergence`/`[52]`).
  2. `2019` — Dianne Foreback, Mikhail Nesterenko, Sébastien Tixeuil, *"Churn Possibilities and Impossibilities"*, *NETYS 2019* (`10.1007/978-3-030-05529-5_20`).
  3. `2018` — Preprint of `[2]` (`https://hal.sorbonne-universite.fr/hal-01753397v1/file/infiniteSLfull.pdf`, `1,465,907B`, **`20` pp.**, `PDFKit`). Mentions `[32]` = Rickmann et al. only in passing on line 122 as part of the oracle-based linearization literature; **0** proof of general strong convergence.
- **Additional full-text scan:** `arXiv:2109.14125v1` (Berns, *"Applications and Implications of a General Framework for Self-Stabilizing Overlay Networks"*, `526,766B`, **`32` pp.**, `PDFKit`) — `0` hits for `Rickmann`/`LINall`/`1604.04197`/`strong convergence`.
- **OpenCitations v2:** `doi:10.4230/LIPIcs.CONCUR.2016.19` → `HTTP 200`, `0` records (`[]`); `arxiv:1604.04197` → `HTTP 400`.
- **Semantic Scholar (`ARXIV:1604.04197`):** `HTTP 429` (stopped immediately; `TARGET.md` notes Gate 1 saw `citationCount=2`, matching `[1]` and `[2]`).

## 3. Mandatory Registries, Local Snapshots & Web Queries

- **`tools/novelty_grep.py` (`"1604.04197" "CONCUR.2016.19" "Rickmann" "LINall" "Topological Self-Stabilization"`):** `0` lines across `0/668` files (`0.12s`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `"1604.04197"` → `{}`, `"CONCUR.2016.19"` → `{}`, `"Rickmann"` → `{}`, `"LINall"` → `counts.report=4` (2 returned, unrelated math), `"Topological Self-Stabilization"` → `counts.report=4` (2 returned, unrelated `PSL(3,8)` / `(2,3,9)`).
- **`lefttosolve.com` (`/api/search`):** `"Rickmann"` `434` (fuzzy noise: top 5 Riemann zeta values), `"LINall"` `0`, `"self-stabilization linearization"` `210` (capped fuzzy noise: `Selfridge` etc.).
- **`hexagonmath.org` (`/api/v1/works`):** `total=0` for `"self-stabilization"` and `"Rickmann"`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `0` hits.
- **`Figshare` (`POST /v2/articles/search` `"Topological Self-Stabilization Rickmann"`):** `HTTP 200`, `[]`.
- **`Zenodo` (`"Topological Self-Stabilization" OR "CONCUR.2016.19" OR "1604.04197"`):** `HTTP 200`, `total=0`.
- **`DataCite`:** timed out (`-1`) on both broad and narrow DOI queries (**residual**).
- **`HAL`:** quoted `"Topological Self-Stabilization"` → `HTTP 200`, **`numFound=0`**. (Broad unquoted query gave `2,126` unrelated OR hits.)
- **`arXiv API` (`all:"Topological Self-Stabilization" OR all:"LINall" OR (all:"Rickmann" AND all:"self-stabilization")`)**: `HTTP 200`, `4` hits: `1604.04197v1` (companion thesis), `2109.14125v1` (scanned clean above), `2001.08829v1` (zig-zag expansion, unrelated), `2004.12063v2` (random optimization hardness, unrelated).
- **`GitHub Issues/PRs`:** `total_count=2` (`AlecKriebel/Math/pull/102` Bennequin sharpness, `HeavenzFire/No-Error-Archetecture-/pull/2` — both unrelated).
- **`search_web` (5 targeted queries):** Rickmann et al. `CONCUR.2016.19` / `1604.04197`, `10.1145/3397190` (`CSUR 2020`), `10.1007/978-3-030-05529-5_20` (`NETYS 2019`), Christoph Wagner linearization / strong convergence, and `CSUR 2020` OA copy discovery — zero proofs of general strong convergence found.

## 4. Disclosed Residuals (for Gate 3)

1. **`S2` `HTTP 429`** (stopped immediately) and **`DataCite` timeout (`-1`)**.
2. **Sparse citation graph (`OA=3`, `OCv2=0`)** for a `10.3`-year-old paper; final typeset ACM *CSUR 2020* (`10.1145/3397190`) and *NETYS 2019* (`10.1007/978-3-030-05529-5_20`) are paywalled (their full OA author preprints `49-csur20.pdf` & `hal-01753397v1` were scanned clean; `CSUR 2020` preprint may differ slightly in reference numbering).
3. **`isitsolved.com` API cap:** `LINall` and `Topological Self-Stabilization` each reported `counts.report=4` with 2 entries returned.
4. **Independence:** `watch-3` executed Gate 2 and is **excluded from Gate 3** on this target.
