# Gate 3 Novelty Receipt — `targets/duchene-1208.0722-directed-vertex-nimg`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-2` `#826`)
- **Timestamp (UTC):** `2026-12-17T07:08:00Z` (searches executed `2026-12-17T07:06:15Z–07:07:27Z`)
- **Target statement:** Duchêne & Renault (`arXiv:1208.0722v1` / *TCS* 516:20–27, 2014, §2 Remark `v6.tex` L135–137): Stockman's directed normal-play `Vertex NimG` (*remove-then-move*, `0`-vertices retained) is `PSPACE`-complete for `w ≡ 1` and every fixed bound `c ≥ 1` (even on strongly connected oriented digraphs), and `PSPACE`-hard for unbounded binary weights.
- **Verdict:** **PASS** — 0 prior proofs, claims, or formalizations found. (Ready for Gate 5 after fixing `AUDIT.md` `M1` `14n+1 → 14n+2`.)

## Extra `AUDIT.md` §3 Checks & Freshness

1. **`cslib-community/cslib-frontier` (`22,278`-path snapshot):**
   - `NimG`, `VertexNim`, `Stockman`: **0 hits** (only standard `GeneralizedGeography.lean`).
2. **Dagstuhl Seminar 14391 (`https://www.dagstuhl.de/14391`, Sept 2014; `doi:10.4230/DagRep.4.9.85`):**
   - Inspected directly: in the Game Theory section right after Daniel Grier / Steve Fenner's poset-game talk, the summary says *"Another interesting result was that the game NimG, a generalization of both Nim and Geography, is polynomial-time solvable when restricted to undirected, bipartite graphs, whereas NimG is known to be PSPACE-complete for general graphs, both directed and undirected."*
   - Confirms `AUDIT.md` §3: since undirected normal-play `NimG-RM` is in **`P`** (Duchêne–Renault 2014), that sentence conflates `NimG-MR` / misère `NimG` / `Edge NimG` / `Geography` (`1401.0400v2`, `1101.1507`, Fukuyama 2003) and is NOT a proof of directed normal-play `NimG-RM`. Disclose transparently in `RESULTS.md`.
3. **`hal.science/hal-00985741` (*TCS* 516, 2014 print version):**
   - Returned an anti-bot verification page (`"Making sure you're not a bot!"`); stopped immediately per environment policy. Print PDF remains **uninspected** (disclose honestly alongside `arXiv:1208.0722v1` check).
4. **Live portals, `novelty_grep`, `arXiv`, `OpenCitations`, `gh search`, Google Search:**
   - `novelty_grep.py` (`1208.0722`, `NimG` across `946` files) → `0` hits.
   - `isitsolved_watch.py query` (`1208.0722`, `NimG`) → `{}`.
   - `lefttosolve.com`: `q=1208.0722` (`0` exact), `q=NimG` (`0`).
   - `arXiv` API: `1208.0722v1` latest (`2012-08-03`); `all:"Vertex NimG" OR all:"NimG"` → only `1208.0722v1`, `1101.1507v3`, `1401.0400v2`.
   - `OpenCitations v2`: `doi:10.48550/arXiv.1208.0722` → `0` citations.
   - `gh search`: `"1208.0722"` (`HeinrichHartmann/arxiv_meta` metadata only), `"Vertex NimG"` (`0/0`).
   - Google Search (`"Vertex NimG" OR "Directed NimG" "PSPACE"`, `"Duchêne" "Renault" "Vertex Nim" "directed" OR "hal-00985741"`, `"Dagstuhl" "14391" "NimG"`): `0` prior proofs of directed normal `NimG-RM`.

## Coverage Gaps / Limitations

- `hal.science/hal-00985741` gated by anti-bot challenge; *TCS* 516 (2014) paywalled PDF uninspected (verified against `arXiv:1208.0722v1`).
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429.
- Stockman (2004) unpublished CMU REU PPT unavailable online. Not peer-reviewed or Lean-formalized.
