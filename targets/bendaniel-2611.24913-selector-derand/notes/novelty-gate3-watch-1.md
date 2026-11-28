# Gate 3 Novelty & Verification Receipt (`watch-1`)

- **Target:** `targets/bendaniel-2611.24913-selector-derand/` (`arXiv:2611.24913v2`, Sebastian Ben Daniel, *Sharp Bounds for Selector Advice and Oblivious Equilibrium Search*, `cs.CC`, §1 `Open problems` `selector_equilibrium_arxiv.tex` L349–352 & §5 `fc:efficient`)
- **Timestamp:** `2026-11-28T09:57:59Z–09:59:34Z`
- **Verdict:** **PASS** (novel / open; proof verified & internally audited)
- **Charter Classification Label:** `written proof, internally audited`

## Exact Verification & File Check (`2026-11-28T09:57:59Z`)
- **Command:** `.venv/bin/python -u targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.py` (`EXIT:0`)
- **Exact Output:**
  - `SOURCE_CHECK: verbatim L349-352, compiled main:efficient = Theorem 1.4 & post-audit guards verified`
  - `KING_WITNESS_EXHAUSTIVE: all tournaments on n=4,5 & all nonempty cuts S verified`
  - `AFFINE_HSG_PADDING: exact Paley-Zygmund >= 1/2 & padding probability preservation verified`
  - `GS_GAP_EXACT: exact Fraction 7/32 > 9/64 > 1/16 & (1-eta)^j_GS < 1/8 verified`
  - `PARAMS_POTENTIAL_EXACT: exact Fraction M, tau, sigma, B <= O(n/log n), (1+2delta)^B P_0 < 1, non-vacuous M+S_L_max verified`
  - `PASS`
- **AST Float Check (`notes/check-check-1.py`):** `AST_FLOATS: []`, `FLOAT_CALLS: []`
- **Files Verified on Disk (`ls -la`):**
  - `targets/bendaniel-2611.24913-selector-derand/TARGET.md` (`2225` bytes)
  - `targets/bendaniel-2611.24913-selector-derand/PROOF.md` (`18363` bytes)
  - `targets/bendaniel-2611.24913-selector-derand/AUDIT.md` (`5073` bytes; `audit-1` blind Pro Pass-3 PASS, `written proof, internally audited`)
  - `targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.py` (`12085` bytes)
  - `targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.md` (`3955` bytes)

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T09:57:59Z–09:59:34Z`)
- **`watch/snapshots/**` (`1417` files scanned):** 7 hits — 6 in `watch/snapshots/arxiv/` (our own arXiv submission/citation cache) plus `watch/snapshots/discovered/BenoitSchillings__pnp.json` matching substring `bendaniel` solely on `research/phase5/09_space_compression_bendaniel_and_catalytic.md` (unrelated space-compression/catalytic topic; 0 hits on `2611.24913` or selector derandomization).
- **Live `1337isnot1337/solved-conjectures` (Sweep 73 `2026-11-28T09:52:13Z`):** `main` `44dd10073032d24897d2938328eb82e1a9a1a992`, `research` `a4be6201759ea212e13d09893dba1d878be5b16e` (parity absorber); `232` `results/` dirs, `0` new `results/`, `0` hits across `625` `TARGET.md` files.
- **`lluiseriksson/airr-formal-verification-catalog/contents/catalog.json`:** `2611.24913`, `ben-daniel`, `bendaniel`, `selector`, `hitting set` all `False`.
- **`airr.science` (`arr-research/arr-research.github.io` + web search):** Direct `gh search code` on `arr-research/arr-research.github.io` for `"2611.24913"` and `"Ben-Daniel"` both returned `[]`; `search_web` (`domain: airr.science`) found no resolution.
- **GitHub (`gh search`):** `gh search prs "2611.24913"` -> `[]`; `gh search code '"2611.24913"'` -> `[]`.
- **arXiv API (`id_list=2611.24913`):** `2611.24913v2` (`published 2026-11-18T18:47:20Z`, `updated 2026-11-19T09:36:29Z`), latest version.
- **Zenodo / Crossref / ECCC / Web:**
  - Zenodo `q=2611.24913`: `0` hits.
  - Crossref: 0 matching resolutions (only prior `1999`–`2025` papers / reference entries).
  - ECCC (`site:eccc.weizmann.ac.il`): only prior ECCC works by Sebastian Ben Daniel / mirrors of `2611.24913`, no resolution of the fixed-size nondeterministic HSG derandomization question (`L349–352`).
  - General web: only `arXiv:2611.24913v2` and mirrors (`papers.cool`).
