# Gate 2 Novelty Receipt — `mundhenk-1107.1963-bpl0-k40-impl`

- **Checked (UTC):** `2026-12-14T18:10Z`–`18:13Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (no prior resolution of $\mathrm{FE}(\mathrm{BPL}_0^{\Rightarrow})$ or $\mathrm{FE}(\mathrm{K4}_0^{\rightarrow})$ found)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "1107\.1963|bpl|k4_0|k40|mundhenk|weiss|implicational|lmcs-8" RESULTS.md`
   - Result: Hits only on distinct Mundhenk papers (`0805.0498` LTL, `0906.1489` hybrid logic Part I, `1204.1196` monotone hybrid logics, `1504.04708` CTL fingerprints, `0806.4130` hybrid logic over transitive frames). Zero hits for `1107.1963`, `BPL_0`, `K4_0`, or `lmcs-8(2:3)2012`.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1107.1963" "BPL_0" "K4_0" "Mundhenk" "lmcs-8(2:3)2012" "s00037-013-0062-z" "intuitionistic implication makes model checking"` (924 files)
   - Result: 5 lines across 3 files, all referring to `mundhenk-0806.4130-hl-us-trans-sat`. Zero hits for `1107.1963`, `BPL_0`, `K4_0`, `lmcs-8(2:3)2012`, `s00037-013-0062-z`.
   - Additional `grep -l -iE` over `watch/snapshots/*/*` and `watch/snapshots/github-core/*/*`: only `last_sweep_report.json`, `sweep7_report.json`, `isitsolved/claims.md` (all `0806.4130`).

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"1107.1963"`, `"BPL_0"`, `"K4_0"`, `"Mundhenk"`, `"basic propositional logic"`
   - Result: Live API succeeded. `counts={}` for `1107.1963`, `BPL_0`, `K4_0`, `Mundhenk`; `basic propositional logic` returned 1 unrelated report (`ef94213a6f43`, polynomial Hirsch conjecture Lean proof).

4. **GitHub live search (`gh search`):**
   - `gh search repos "mundhenk"` -> 3 unrelated repos (`llnl/cowc`, `zarzycki/mundhenk_ARs`, `chasem529/Mundhenke-Co-Website`).
   - `gh search issues "1107.1963"`, `"BPL_0"`, `"K4_0" "model checking"` -> 0 relevant issues (hits are GPU/TLA+/Kani kernel names `K4`).
   - `gh search code "1107.1963"` -> unrelated float coordinates/SVG/wavelengths + `PierreSenellart/theoremkb` `Dataset/links.csv` (bibliographic link list only).
   - `gh search code "K4_0" "model checking"` -> hit GitHub API secondary rate limit `HTTP 403` at `18:11:07Z`.

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"BPL_0" OR all:"K4_0" OR (all:"Mundhenk" AND all:"model checking") OR (all:"basic propositional logic" AND all:"model checking")` -> 5 results: `1504.04708v2`, `1107.1963v3` (source), `1103.4990v3` (CTL), `1012.3828v3` (IPC1 AC1-complete), `0805.0498v1` (LTL).
   - `all:"implicational" AND all:"model checking" AND (all:"BPL" OR all:"K4" OR all:"intuitionistic" OR all:"variable-free" OR all:"variable free")` -> 3 results: `2505.10700v2` (InqLTL team semantics, updated Nov 2026), `1206.4564v1` (Peter Lohmann PhD thesis on modal dependence logic), `1107.1963v3` (source).

6. **OpenCitations & Semantic Scholar citers:**
   - OpenCitations `doi:10.2168/lmcs-8(2:3)2012`: `1` citer — `doi:10.1016/j.ipl.2015.01.003` (Magirius–Mundhenk–Palenta 2015, primal logic with disjunction; does not address `BPL_0^=>` or `K4_0^->`).
   - OpenCitations `doi:10.1007/s00037-013-0062-z`: `3` citers — `doi:10.1109/time.2015.13`, `doi:10.1007/s00236-018-0326-9` (both CTL fingerprints), `doi:10.1016/j.ipl.2015.01.003` (primal logic).
   - Semantic Scholar `ARXIV:1107.1963`: `4` citers — Magirius–Mundhenk–Palenta 2015 (`ipl`), Mundhenk–Weiss 2014 (`cc`), Meier–Mundhenk–... 2013 EATCS survey (`journals/eatcs/MeierMMV12`), and `1012.3828` (2010).
   - Semantic Scholar `DOI:10.1007/s00037-013-0062-z`: `0` citers. (`DOI:10.2168/lmcs-8(2:3)2012` returned HTTP 429 on S2.)

7. **Web search (`google_search`):**
   - `"1107.1963" OR "lmcs-8(2:3)2012" "model checking"` -> only `1107.1963` and `1012.3828`.
   - `"BPL_0" OR "K4_0" "model checking" "P-complete" OR "P-hard" OR "logspace" OR "NL"` -> `0` results.
   - `"Intuitionistic implication makes model checking hard" "Mundhenk" "Weiss"` -> only `1107.1963` / LMCS #1160 / ResearchGate.
   - `"s00037-013-0062-z" OR "Complexity of model checking for modal" "Mundhenk"` -> unrelated modal dependence logic / CTL papers.

## Near Misses
- `doi:10.1016/j.ipl.2015.01.003` (Magirius–Mundhenk–Palenta 2015): studies *primal logic with disjunction*, not variable-free implicational `BPL_0^=>` or `K4_0^->`.
- `arXiv:2505.10700v2` (Bozzelli–Litak–Mittelmann–Murano 2025/2026): *Inquisitive Team Semantics of LTL*, unrelated to transitive-frame variable-free `BPL_0^=>` / `K4_0^->`.

## Not Covered
- GitHub code search for `"K4_0" "model checking"` (HTTP 403 rate limit; retry at Gate 3).
- Semantic Scholar endpoint for `DOI:10.2168/lmcs-8(2:3)2012` (HTTP 429; OC returned 1 citer).
- Paywalled/unindexed theses, workshop notes, or papers not indexed in arXiv/OpenCitations/Semantic Scholar/Google Search as of `2026-12-14T18:13Z`.
- Full-text read of `journals/eatcs/MeierMMV12` (2012/2013 EATCS column survey — verify at Gate 3 if accessible, though note the paper came out right alongside LMCS 2012 and cites `1107.1963` as background).
