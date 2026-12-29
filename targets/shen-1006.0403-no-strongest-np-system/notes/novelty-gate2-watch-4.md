# Gate 2 Novelty Check — `shen-1006.0403-no-strongest-np-system` (`watch-4`)

- **UTC timestamp:** `2026-12-23T16:37:30Z`
- **Reviewer:** `watch-4` (independent of `scout-2`; `watch-4` is **excluded from Gate 3** on this target)
- **Primary source:** Yuping Shen & Xishun Zhao, *"NP-Logic Systems and Model-Equivalence Reductions"*, `arXiv:1006.0403v1` (`2010-06-02`), *EPTCS* `24:130–138` (2010, `doi:10.4204/EPTCS.24.17`), *JCST* `25:1321–1326` (2010, `doi:10.1007/s11390-010-9408-z`). `S2` confirms `https://arxiv.org/pdf/1006.0403` is listed as the GOLD OA PDF for `s11390-010-9408-z`.
- **Verbatim check (`tools/.arxiv_cache/eprint/1006.0403.src`, `zhao-cca-2010.tex:788–790`):** Exact match — *"We conjecture that there is no strongest NP-system under some conjecture in computational complexity."* (Wait: note minor context check — `zhao-cca-2010.tex:781–788` contrasts `(\exists PF, TA, FSat)` as strongest among NP-systems with MC in `NP` and `(PF, TA, Sat)` strongest with MC in `P`, then states the conjecture without restricting `R` to computable/PH; `TARGET.md` covers arbitrary, computable, hierarchy-bounded, and `PH`-MC NP-systems cleanly.)

## Verdict: **PASS** (0 prior resolutions found)

## Mandatory Registries & Exact Queries

1. **Local dedup (`tools/novelty_grep.py`):**
   - `"1006.0403"`, `"EPTCS.24.17"`, `"s11390-010-9408-z"`, `"NP-system"`, `"NP system"`, `"strongest NP"`, `"zhao-cca"` → `0` lines across `0/512` files.
2. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `"1006.0403"` `0` | `"9408-z"` `0` | `"NP-system"` `42` unrelated (`IIS-O-1011`, `IIS-O-1120`, etc.) | `"strongest NP"` `2` unrelated (`Erdős #1094`).
3. **`lefttosolve.com` & `hexagonmath.org`:** Covered by `novelty_grep.py` snapshots (`0` hits; no public search API JSON).
4. **arXiv API (`export.arxiv.org/api/query`, HTTP 200):**
   - `id_list=1006.0403` → `1006.0403v1` (`2010-06-02`), sole version.
   - `au:"Shen_Yuping" OR au:"Yuping Shen"` (`7` hits): checked `1412.0320v2` abs (CP vs PF succinctness, distinct); others are plan verification / action recognition / argumentation.
   - `au:"Zhao_Xishun" OR au:"Xishun Zhao"` (`12` hits): checked `2209.04837v1` abs (SO-HORN), `2207.09226v4` abs (SO-KROM^r), `1412.0320v2` abs; others are MU/few-occ/blockchain — none revisit NP-systems.
   - `all:"NP-system" OR all:"strongest NP" OR all:"1006.0403"` (`15` hits, only `1006.0403v1` relevant; rest nuclear/nanoparticle physics); `all:"NP system" AND all:"strongest"` (`0`).
5. **Crossref + OpenCitations v2 + Semantic Scholar (HTTP 200):**
   - `10.4204/EPTCS.24.17`: CR `cited=0` (`vol=24, page=130-138`); `OCv2` `0` citers; `S2` `404`.
   - `10.1007/s11390-010-9408-z`: CR `cited=0` (`vol=25, page=1321-1326`); `OCv2` `0` citers; `S2` `citationCount: 0` (`openAccessPdf: GOLD -> arxiv.org/pdf/1006.0403`).
6. **Zenodo (`zenodo.org/api/records`):**
   - `"1006.0403"` `0` | `"strongest NP-system"` `0` | `"NP-system" "reduction"` timed out (1×, not retried).
7. **Figshare (`api.figshare.com/v2/articles/search`):**
   - `"1006.0403"` `8` noise | `"strongest NP-system"` `8` noise (nanoparticles/deobfuscation).
8. **DataCite (`api.datacite.org/dois`, HTTP 200):**
   - `"1006.0403"` `0` | `"strongest NP-system"` `0` | `"s11390-010-9408-z"` `0`.
9. **HAL (`api.archives-ouvertes.fr/search/`, HTTP 200):**
   - `"1006.0403"` `0` | `"strongest NP-system"` `0` | `"EPTCS.24.17"` `0`.
10. **GitHub (`api.github.com/search/{repositories,issues}`, HTTP 200):**
    - repos `"1006.0403"` `0` | issues `"1006.0403"` `0` | issues `"strongest NP-system"` `0`.
11. **`search_web`:** 3 queries covering `1006.0403`/`EPTCS.24.17`/`s11390-010-9408-z`, `"strongest NP-system"`/`"maximal NP-system"`, and `"Xishun Zhao" "Yuping Shen" "NP-logic"` — zero follow-up resolutions found.

## Disclosed Gate 3 Residuals
- `OCv2`/`CR`/`S2` all report `0` citations for both `EPTCS.24.17` and `s11390-010-9408-z` — **priority G3 check:** re-verify citation count in `OpenAlex` once daily 429 cap resets (`~2026-12-24T04:40Z`), plus check unindexed *JCST* `25:1321–1326` VoR diff vs `1006.0403v1` and any `Kleine Büning / Zhao` follow-ups (note `\cite{zhkb}`).
- `ZN:"NP-system" "reduction"` 1× timeout; `DBLP` PoW; `GH` code search (no auth); `lefttosolve`/`hexagonmath` no live search API JSON.
