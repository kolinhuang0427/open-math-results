# Gate 2 Novelty Receipt — `bonet-buss-1208.2469-gpeb-xor-dpll` (`watch-3`)

- **Checked UTC:** `2026-12-19T19:51Z`
- **Watcher:** `watch-3`
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements or competing claims found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, 78 files):
   - Query: `"1208.2469" "jair.4260" "Bonet" "Buss" "Johannsen" "grid pebbling" "gpeb" "xor" "no-restart" "greedy UP"`
   - Result: `44` lines across `15/78` files (unrelated `buss-johannsen-2017` Lean 4 / `isitsolved` entries, `cslib-frontier` `PaulTarjanCeloni` refactor `#18588`, `figshare_35308519_koide.tex`, `josh150` README, `TR26-380` XOR lemmas); `0` collisions with `1208.2469` or `GPeb^{k\oplus}`.
   - Direct check on `watch/snapshots/watch-3/cslib-frontier-recent.md`: `0` hits for `gpeb`, `regwrti`, `regrti`, `1208.2469`, `jair.4260`, `pool resolution`; `2` hits for `pebbling` (duplicate lines of `603072376c` `PaulTarjanCeloni` refactor, unrelated).
2. **Live `tools/arxiv_fetch.py query --no-cache` (HTTP 200 — independent verification!):**
   - `all:"GPeb"`, `all:"xor-ified" AND all:"pebbling"`, `all:"1208.2469"`, `all:"greedy" AND all:"unit propagating" AND all:"CDCL"`, `all:"without restarts" AND all:"pebbling"` → `0` entries each.
   - `all:"guarded" AND all:"pebbling"` → `6` entries (`2308.06044v1`, `2206.07393v4`, `2010.05677v3`, `2008.11094v3`, `1307.4298v1` — all finite-model-theory/guarded-fragment logic — plus `1208.2469v1` itself).
   - `all:"regRTI" OR all:"regWRTI"` → `1` entry (`1405.5626v2`, *Small Stone in Pool*, Buss & Kołodziejczyk, LMCS 2014).
   - `--id-list "1208.2469,1405.5626"` → verified `1208.2469v1` (`2012-08-12`, unrevised) and `1405.5626v2` (`2014-06-26`).
3. **Live `api.figshare.com/v2/articles/search` (`POST` plain-phrase queries, per `#279`):**
   - `1208.2469` (`9`), `grid pebbling` (`5`), `pebbling xorification` (`0`), `Bonet Buss Johannsen` (`0`), `CDCL pebbling` (`0`), `no-restart CDCL` (`0`), `jair.4260` (`7`), `guarded pebbling` (`2`), `GPeb` (`1`), `xor-ified pebbling` (`0`), `regRTI` (`0`), `regWRTI` (`0`) → `0` relevant hits.
4. **Live `tools/isitsolved_watch.py query`:**
   - `1208.2469`, `jair.4260`, `grid pebbling` → `{}`.
   - `Bonet Buss`, `Johannsen` → unrelated `buss-johannsen-2017` linear-resolution entries (`IIS-C-5566`, `IIS-C-5610`).
5. **Live OpenCitations v2 & Crossref (`10.1613/jair.4260`):**
   - OpenCitations returned `9` citers (incl. `10.1016/j.ipl.2025.106589` Buss–Thapen 2025/2026 size-height tradeoff, `10.1137/20m1362528` Mull–Pang–Razborov *SICOMP* 2022, `10.1007/978-3-319-96142-2_18` Robere–Kolokolova–Ganesh 2018 *Proof Complexity of SMT Solvers*, `10.1007/978-3-319-94144-8_6` Liang et al. 2018 *ML-Based Restart Policy*, `10.3233/aic-180769` Niu–Liu–Lü 2018, plus 3 Springer SAT 2020 / SAT 2016 chapters already full-text checked in `notes/gpeb-lit-check.md`).
6. **Live Zenodo API & GitHub Search API:**
   - Zenodo: `1208.2469` (`0`), `"grid pebbling"` (`0`), `"pebbling" "CDCL"` (`241`, top unrelated); `"Bonet" "Buss" "Johannsen"` timed out.
   - GitHub Search: `1208.2469` (`2` unrelated repos: `klonnet23/helloy-word`, `GersonLima2006/Lista-`), `"grid pebbling" CDCL` (`0`).
7. **ECCC 2026 snapshot (`TR26-380`):** only `TR26-044` (Asadi–Cleve tree evaluation); `0` hits for `gpeb`, `bonet`, `johannsen`, `cdcl`, `dpll`, `pool resolution`.
8. **Fresh `search_web` checks:** `Chunxiao Li` 2019 / Waterloo PhD thesis (restarts/resets + RL), `Vinyals` AAAI 2020 (*Hard Examples for Common Variable Decision Heuristics*), `Liang Jia` 2018 (LRB heuristics), `guarded pebbling CDCL regRTI` 2015–2026 → `0` settlements found. (Note: complements Step 0 `notes/gpeb-lit-check.md` which inspected published *JAIR* 49:669–703 PDF + 12 full-text citers.)

## Near Misses (Verified Non-Collisions)
- `arXiv:1405.5626v2` (Buss & Kołodziejczyk, *LMCS* 2014): greedy UP `regRTI` for guarded pebbling tautologies without XOR-ification (no `GPeb^{k\oplus}`).
- `Mull–Pang–Razborov` (*SICOMP* 2022 `10.1137/20m1362528`), `Li–Fleming–Vinyals–Pitassi–Ganesh` (*SAT* 2020), `Vinyals` (*AAAI* 2020), `Buss–Thapen` (*IPL* 2025/2026): cleared in Step 0 / Crossref above.

## Uncovered Scope
- OpenAlex `W2160543001` single-work lookup succeeded (`cited_by_count: 23`), while `filter=cites:W2160543001` returned HTTP `429` (all 20 citing works were previously listed and top 12 full-text checked in Step 0 `notes/gpeb-lit-check.md`).
- Semantic Scholar API returned HTTP `429` (`ARXIV:1208.2469`) and `404` (`DOI:10.1613/jair.4260`); Zenodo `"Bonet" "Buss" "Johannsen"` timed out; Weizmann ECCC live maintenance (cached `TR26-380` snapshot used); full texts of Chunxiao Li thesis / Liang Jia thesis / Robere–Kolokolova–Ganesh 2018 / Buss–Thapen 2025 PDF (checked metadata/web summaries only); private repos / direct X timelines.
