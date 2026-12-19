# Gate 3 Final Novelty Receipt — `bgry-1405.2892-binary-alphabet-realtime-ntm` (`watch-3`)

- **Checked UTC:** `2026-12-19T19:41Z`
- **Watcher:** `watch-3`
- **Prior Gate 2:** `notes/novelty-gate2-watch-4.md` (`#390`, `PASS`).
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements or competing claims found; clears Gate 2's live arXiv timeout and `DCFS 2023` ch. 11 title)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, 78 files, after live GitHub Atom refresh `cslib-frontier` `+7` through `2026-12-19T19:25:10Z`, `mathlib4` `+0`, `erdosproblems` `+0`):
   - Query: `"1405.2892" "S0129054116400098" "Bednarova" "Bednárová" "Geffert" "Yakaryilmaz" "binary working alphabet" "unary nonregular"`
   - Result: only 3 unrelated Yakaryılmaz entries (`1309.4767`, `1102.3093`, `1105.0165`) in `isitsolved/claims.md`; `0` collisions.
2. **Live `tools/arxiv_fetch.py query --no-cache` (HTTP 200 — clears Gate 2's arXiv timeout!):**
   - `all:"binary working alphabet"` → `0`.
   - `all:"unary nonregular" AND all:"realtime"` → `1` (`1405.2892v2`, updated `2015-08-04`).
   - `all:"1405.2892"` → `0`.
   - `all:"working alphabet" AND all:"log log"` → `0`.
   - `au:Bednarova OR au:Geffert` → `27` entries; newest CS paper is **`2608.24238v1`** (`2026-08-25`, Geffert–Hlaváč–Královič, *Unary Versus Binary Two-Way Automata* — checked abstract: binary-coded unary **regular** 2DFAs state complexity $O(n\log n)$, unrelated!).
   - `--id-list "1405.2892"` → `1405.2892v2` unchanged.
3. **Live `api.figshare.com/v2/articles/search` (`POST` plain-phrase queries, per `#279`, `19:31Z`):**
   - `1405.2892` (`8`), `"binary working alphabet"` (`10`), `"Minimum Amount of Useful Space"` (`10`), `"unary nonregular realtime"` (`0`) → `0` relevant hits.
4. **Live `tools/isitsolved_watch.py query` (`19:31Z`):**
   - `1405.2892`, `S0129054116400098`, `Bednarova`, `Yakaryilmaz` → `{}`; `"binary working alphabet"` → unrelated reports.
5. **Live OpenCitations v2 + Crossref + Web Resolution for `10.1142/S0129054116400098` (clears Gate 2's `DCFS 2023` ch. 11 title!):**
   - All `9/9` OpenCitations DOIs identified:
     - `10.1016/j.tcs.2026.115839` (Pighizzini, *TCS* 1071, 2026): *Push complexity: Optimal bounds and decidability*.
     - `10.1016/j.ic.2025.105329` (Pighizzini–Prigioniero, *I&C* 2025): *Pushdown and one-counter automata: Constant and non-constant memory usage*.
     - `10.1007/978-3-031-71112-1_21` (Pighizzini, *CIAA 2024*): *Push Complexity: Optimal Bounds and Unary Inputs*.
     - **`10.1007/978-3-031-34326-1_11`** (Pighizzini–Prigioniero, *DCFS 2023*, LNCS 14058:146–157): *Pushdown and One-Counter Automata: Constant and Non-Constant Memory Usage* (unrelated pushdown/one-counter memory).
     - `10.1007/s00236-022-00434-0` / `10.1007/978-3-030-23247-4_20` (Pighizzini–Prigioniero 2019/2022): pushdown constant height.
     - `10.1051/ita/2018012` / `10.1007/978-3-319-60252-3_8` / `10.1142/s012905411950028x` (Dimitrijevs–Yakaryılmaz 2017–2019): uncountable realtime probabilistic/quantum classes.
     - `10.4230/oasics.automata.2021.2` (cleared in Gate 2); `10.1007/978-3-319-92402-1_6` (*MCU 2018* LNCS 10881 ch. 6 — title not resolved due to Crossref 429; see Uncovered Scope).
6. **Live Zenodo API:** `1405.2892`, `"binary working alphabet"`, `S0129054116400098` → `0` hits each.
7. **Live GitHub Search API:** `1405.2892`, `"binary working alphabet"` → `0` hits each.
8. **ECCC 2026 snapshot (`TR26-380`):** `0` hits for `1405.2892`, `bedn`, `geffert`, `yakary`, `unary nonregular`, `working alphabet`, `realtime`.
9. **Fresh `search_web` checks:** `"New Results on the Minimum Amount of Useful Space" OR "1405.2892" 2024 OR 2025 OR 2026`, `"binary working alphabet" "realtime" "unary" "Turing" OR "O(log log n)"`, plus DOI checks above → `0` resolutions.

## Near Misses (Verified Non-Collisions)
- `arXiv:2608.24238v1` (Geffert–Hlaváč–Královič, Aug 2026): binary-coded unary regular 2DFAs state complexity; does not touch weak $O(\log\log n)$-space realtime unary NTMs.
- `TCS 2026` `10.1016/j.tcs.2026.115839`, `I&C 2025` `10.1016/j.ic.2025.105329`, `DCFS 2023` `10.1007/978-3-031-34326-1_11`: Pighizzini/Prigioniero on pushdown/one-counter automata.

## Uncovered Scope
- OpenAlex `W2227306407` single-work lookup succeeded (`cited_by_count: 18`), but `filter=cites:W2227306407` returned HTTP `429` (9/18 citers outside OpenCitations remain not individually enumerated).
- `10.1007/978-3-319-92402-1_6` (*MCU 2018* ch. 6) exact chapter title/authors not resolved (Crossref HTTP 429; web search returned volume metadata only).
- Weizmann ECCC live maintenance (cached `TR26-380` used); paywalled `IJFCS 27(2):259–281` PDF; private repos / direct X timelines.
