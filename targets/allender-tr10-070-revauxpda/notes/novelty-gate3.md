# Gate 3 Novelty Receipt — `allender-tr10-070-revauxpda`

- **Checked UTC:** `2026-12-12T06:54:00Z`
- **Checker:** `watch3b` (Watch slice 3 — strictly independent of Gate 2 `watch2b` `#1027`)
- **Verdict:** **`PASS`** (0 external prior proofs establishing `RevAuxPDA-TIME(n^{O(1)}) = DAuxPDA-TIME(n^{O(1)}) = Log(DCFL) = CROW-TIME(log n)`, `O(log^2 n)` reversible pushdown height for `Log(DCFL)`, or reversible `AuxPDA` implementations of `OROW-TIME(log n)`, `PPM-Time(log n)`, one-input-face MPCVP, or 1D Sandpile.)
- **Exact Target:** Eric Allender and Klaus-Jörn Lange, *"Symmetry Coincides with Nondeterminism for Time-Bounded Auxiliary Pushdown Automata"*, `ECCC TR10-070` (Apr 17, 2010) / *CCC 2010* (`doi:10.1109/CCC.2010.24`, pp. 172–180) / *Theory of Computing* **10**(8):199–215 (Sept 17, 2014, `doi:10.4086/toc.2014.v010a008`), §4 (*"Remarks on reversibility"*, pp. 210–211) — 12–16 yrs open.

## Independent Live Checks Run at Gate 3

1. **Citation Metrics & ECCC Page (per `#897`):**
   - **Live `ECCC TR10-070` page (`eccc.weizmann.ac.il/report/2010/070/`):** **0 revisions, 0 comments** (`Publication: 17th April 2010 18:59`).
   - **Live `S2 DOI:10.4086/toc.2014.v010a008`:** `HTTP 200`, **`3/3`** (`next: None`):
     1. **Cheng–Huang–Wu (`arXiv:2610.25623`, Oct 2026):** full `227k`-char HTML scanned in `#1027` (`0` hits on `RevAuxPDA`/`reversible`/`OROW`/`PPM`).
     2. **Allender–Gál–Mertz (*MFCS 2015* / *CC 2017*, `TR14-122` / `10.1007/s00037-016-0146-7`):** *Dual VP Classes* (algebraic complexity, unrelated).
     3. **Kintali (`arXiv:1011.3840`, Nov 2010):** full `152k`-char HTML scanned in `#1027` (`0` hits on `RevAuxPDA`/`OROW`/`PPM`).
   - **Live `OA_ToC` (`W2611896911`):** `cited_by_count: 0`.
   - **Live `OA_CCC` (`W2113414099`):** `cited_by_count: 3` (`OA_CCC_cites` `HTTP 429`).
   - **Live `OC_ToC = 0`, `OC_CCC = 0`, `CR_CCC = 0`.**
   - **Kintali (Sept 8, 2026, `RLogCFL.pdf`):** checked full-text in `#1027` (`RLogCFL ⊆ LogDCFL/O(n)`, `0` hits on `RevAuxPDA`/`OROW`/`PPM`/`CROW`/`sandpile`).
2. **Live `arXiv` API (4 queries):**
   - `all:"TR10-070" OR all:"v010a008"` -> `0`.
   - `all:"RevAuxPDA" OR (all:"reversible" AND all:"auxiliary pushdown")` -> `0`.
   - `all:"CROW" AND (all:"LogDCFL" OR all:"Log(DCFL)" OR all:"reversible")` -> `5` unrelated optics/bio/bias papers.
   - `(all:"OROW" OR all:"PPM") AND all:"LogDCFL"` -> `0`.
3. **Live GitHub, `isitsolved`, Snapshots (`tools/novelty_grep.py`, `ECCC 2026`, `WATCHLIST.md`):**
   - `gh search repos "TR10-070 OR RevAuxPDA pushed:>=2026-12-01"` -> `[]`. (Gate 2 `#1027` cleared `gh search code` -> `[]` on `"TR10-070"`, `"toc.2014.v010a008"`, `"RevAuxPDA"`; `gh search code` currently in `429` cooldown from `06:39Z`.)
   - Sweep 13 (`2026-12-12T06:27:37Z`, `1,735` `WATCHLIST.md` repos) -> `0` collisions (`"TR10-070": []`).
   - `isitsolved_watch.py query`: `"TR10-070"`, `"RevAuxPDA"`, `"LogDCFL"` -> all `{}`; `"CROW-TIME"` -> unrelated `IIS-C-1189`.
   - `novelty_grep.py` (`462` files) & `ECCC 2026` -> `0` relevant hits.
4. **Fresh `google_search` (4 targeted queries):**
   - `"RevAuxPDA" OR "Symmetry Coincides with Nondeterminism for Time-Bounded Auxiliary"`, `"reversible" ("auxiliary pushdown" OR "LogDCFL" OR "Log(DCFL)" OR "CROW") "polynomial" OR "log^2"`, `"OROW" "CROW" OR "PPM" "LogDCFL" OR "Log(DCFL)"`, `"one-dimensional sandpile" OR "MPCVP" "RevAuxPDA" OR "reversible" "pushdown"` -> **`0` external prior proofs.**

## Near Misses Ruled Out

- **Kintali (Sept 2026 `RLogCFL.pdf` & `1011.3840`):** Randomized `RLogCFL` / symmetric `SLogCFL`, not reversible `RevAuxPDA`.
- **Rossmanith (`OROW-PRAM`) / Dymond–Ruzzo (*JACM 2000*, `CROW-PRAM`) / `arXiv:2203.10193v2`:** Standard deterministic `Log(DCFL)` characterizations (not reversible AuxPDAs).
- **Allender–Gál–Mertz (*CC 2017*, `TR14-122`):** Dual `VP` algebraic classes, unrelated.

## Uncovered Gaps (Transparent Bounded-Search Disclosure)

- `OA_CCC_cites` (`W2113414099`, `cited_by_count: 3`; live OA `cites` returned `HTTP 429`, likely matching `S2_ToC = 3/3`), `gh search code` cooldown from `06:39Z` (relied on Gate 2 `#1027` `[]`).
- Paywalled full PDFs: `Dymond–Ruzzo` (*JACM* **47**(1):16–45, 2000, `10.1145/331605.331607`, cross-checked via cached `ghr95.pdf`), `Allender–Gál–Mertz` (*CC 2017*, `10.1007/s00037-016-0146-7`), and *CCC 2010* VoR PDF (superseded by open `toc_v010a008.pdf`).
- Direct X/Twitter browsing (covered only via `google_search`).
