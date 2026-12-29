# Gate 2 Novelty Check — `wacker-1208.2765-fully-aca-undecidable` (`watch-4`)

- **UTC timestamp:** `2026-12-23T16:48:30Z`
- **Reviewer:** `watch-4` (independent of `scout-2`; `watch-4` is **excluded from Gate 3** on this target)
- **Primary source:** Simon Wacker & Thomas Worsch, *"Phase Space Invertible Asynchronous Cellular Automata"*, `arXiv:1208.2765v1` (`2012-08-14`), *EPTCS* `90:236–254` (2012, `doi:10.4204/EPTCS.90.19`); journal version *Fundamenta Informaticae* `126(2–3):157–181` (2013, *"On Completeness and Decidability of Phase Space Invertible Asynchronous Cellular Automata"*, `doi:10.3233/FI-2013-876`).
- **Verbatim check (`tools/.arxiv_cache/eprint/1208.2765.src`, `paper-23.tex:1562–1567`):** Exact match — *"It remains open whether invertible fully asynchronous CAs are computationally universal and whether invertibility for higher-dimensional fully asynchronous CAs is decidable. If the latter can be shown to be true then invertibility of purely asynchronous CAs restricted to non-empty sets of active cells would also be decidable in higher dimensions."*

## Verdict: **PASS** (0 prior resolutions found)

## Mandatory Registries & Exact Queries

1. **Local dedup (`tools/novelty_grep.py`):**
   - Queries: `"1208.2765"`, `"EPTCS.90.19"`, `"FI-2013-876"`, `"Wacker"`, `"Worsch"`, `"ACA"`, `"asynchronous cellular"`, `"fully asynchronous"` → 100 truncated lines across 66/213 files (all `ACA` substring noise in `cslib`/`hexagon`, plus unrelated `macauley-0808.1238-rule54`); zero hits on `1208.2765` or phase-space invertibility.
2. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `"1208.2765"` `0` | `"Wacker"` `0` | `"Worsch"` `0` | `"asynchronous cellular"` (`IIS-C-5952`, Rule 54) | `"FI-2013-876"` (`46505dcd164f`, Goldbach noise).
3. **`lefttosolve.com` & `hexagonmath.org`:** Covered by `novelty_grep.py` snapshots (`0` hits; no public search API JSON).
4. **OpenCitations v2 (`api.opencitations.net/index/v2`, HTTP 200) + Crossref (HTTP 200):**
   - `10.4204/EPTCS.90.19`: CR `cited=1`, `OCv2` **1/1** (`Fatès 2013`, `10.1007/978-3-642-40867-0_2`, *A Guided Tour of Asynchronous Cellular Automata*).
   - `10.3233/FI-2013-876`: CR `cited=7`, `OCv2` **7/7** — all 7 resolved via CR:
     1. `Roy, Fatès, Das` (*TCS* 2024, `10.1016/j.tcs.2024.114721`) — **HAL abstract verified (`hal-04456320`)**: 21 finite-size 1D ECAs, periodic BCs, recurrence-reversibility (distinct).
     2. `Dennunzio` (*ACRI* 2024, `10.1007/978-3-031-71552-5_1`) — survey chapter (pp. 3–9; paywalled, not read).
     3. `Fatès` (2018, 3 encyclopedia entries `978-1-4939-8700-9_671`, `978-3-642-27737-5_671-{1,2}`).
     4. `Fatès, Sethi, Das` (2018, `10.1007/978-3-319-73216-9_15`) — **HAL abstract verified (`hal-01571847`)**: 1D ECAs recurrence (distinct).
     5. `Sethi, Fatès, Das` (*TAMC* 2014, `10.1007/978-3-319-06089-7_4`) — 1D ECAs under fully async update (distinct; paywalled, not read).
   - **2nd-hop `OCv2` on `Fatès 2013` (`10.1007/978-3-642-40867-0_2`):** **34/34** citers (total **41/41** unique DOIs across all 3 seeds) resolved via Crossref — all distinct (mostly 1D ECAs, Boolean networks, agent-based models, block async CAs, and `Fatès 2013` surveys).
5. **HAL (`api.archives-ouvertes.fr/search/`, HTTP 200):**
   - `doiId_s:"10.1016/j.tcs.2024.114721"` → `hal-04456320` (abs checked, OA PDF available).
   - `doiId_s:"10.1007/978-3-642-40867-0_2"` → `hal-00845623` (abs checked) + `hal-00846059`.
   - `doiId_s:"10.1007/978-3-319-73216-9_15"` → `hal-01571847` (abs checked, OA PDF available).
   - `authFullName_s:"Nazim Fatès" AND invertib*` (`0`), `authFullName_s:"Simon Wacker"` (`1`: group sets `hal-01435028`), `"1208.2765"` (`0`), `"Wacker" "Worsch"` (`0`), `"fully asynchronous cellular automata"` (`3`, all 1D/skew/survey).
6. **arXiv API + `.tex`/abstract inspection (HTTP 200):**
   - `id_list=1208.2765` → `1208.2765v1` (`2012-08-14`).
   - `au:"Wacker_Simon" OR au:"Simon Wacker"` (`8` hits: group sets / Tarski–Følner / Garden of Eden / FSSP; no later async invertibility paper).
   - `au:"Worsch_Thomas" OR au:"Thomas Worsch"` (`6` hits: checked `1802.06668v2` abs — sequentializing 1D CA; fungal automata, FSSP, sorting).
   - `all:"asynchronous cellular automata" AND all:undecidable` (`0`).
   - Extracted and grepped `arXiv:2501.02578` (*Skewed Fully Asynchronous Cellular Automata*, 1D ECA) — `0` hits on Wacker / phase-space invertibility.
7. **DataCite (`api.datacite.org/dois`, HTTP 200 — cleared `scout-2`'s timeout!):**
   - `"1208.2765"` `0` | `"fully asynchronous" "cellular automata"` `5` (all distinct: `rg.2.2.26486.24644`, `2501.02578`, `0706.2479`, `1105.0065`, `1606.05172`).
8. **Zenodo / Figshare / GitHub (all HTTP 200):**
   - `ZN`: `"1208.2765"` `0` | `"FI-2013-876"` `0` | `"asynchronous cellular automata" "undecidable"` `697` fuzzy top 5 unrelated.
   - `FS`: `"1208.2765"` `8` noise | `"fully asynchronous cellular automata undecidable"` `0`.
   - `GH`: repos `"1208.2765"` `0` | issues `"1208.2765"` `0` | issues `"asynchronous cellular" "undecidable"` `0`.
9. **`search_web`:** 5 queries covering Wacker–Worsch, the 4 DOIs requested by `scout-2`, `978-3-642-40867-0_2`, higher-dimensional phase-space invertibility, and purely asynchronous non-empty active sets — zero prior resolutions found.

## Disclosed Gate 3 Residuals
- **Journal VoR diff:** *Fundamenta Informaticae* `126(2–3):157–181` (2013, `10.3233/FI-2013-876`) is not OA; verify whether the 2013 journal version already updates the open-problem statement in §6 vs `1208.2765v1`.
- **Uninspected full texts of `FI13` citers:** `Dennunzio 2024` (`978-3-031-71552-5_1`, pp. 3–9 survey), `Sethi–Fatès–Das 2014` (`978-3-319-06089-7_4`), `Fatès 2013` (`978-3-642-40867-0_2` — abs checked via `hal-00845623`, no PDF on HAL), `Fatès 2018` encyclopedia entries, plus OA PDF bodies of `hal-04456320` & `hal-01571847` (both 1D ECA recurrence by abstract).
- `OpenAlex` (HTTP 429 until `~2026-12-24T04:40Z`), `S2` (skipped to avoid 429), `DBLP` PoW, `GH` code search (no auth), `lefttosolve`/`hexagonmath` no live search API JSON.
