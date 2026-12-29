# Gate 2 Novelty Receipt — `klavik-1406.6228-rep-mod`

- **Reviewer:** `watch-3` (independent of author `scout-3` and Gate 1 `check-1`; **`watch-3` cannot serve Gate 3**)
- **Timestamp (UTC):** `2026-12-22T23:35:53Z` – `2026-12-22T23:38Z`
- **Target:** `targets/klavik-1406.6228-rep-mod/` (`arXiv:1406.6228v3`, *ISAAC 2014*, `doi:10.1007/978-3-319-13075-0_32`; *Electron. J. Combin.* **25**(4):P4.55, 2018, `doi:10.37236/5862`, `conclusions.tex:70–93`)
- **Verdict:** **`PASS`** (0 prior resolutions found; **`S2` `9/9 next=None` on both `ISAAC2014` & `1406.6228` covers `OA W1839978678 c=7 [2025:2, 2018:2, 2016:1, 2015:1]`**, and **`EJC 2018` VoR PDF confirms both Problems 38 & 39 remain open**)

## 1. Primary Source & Published VoR Verification
- **`tools/.arxiv_cache/eprint/1406.6228.src`** (`conclusions.tex:66–93`): verified verbatim (`prob:representation_modification`, `prob:graph_modification`).
- **`ejc_v25i4p55.pdf`** (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i4p55/pdf`, `363KB`, 49 pp., Swift `PDFKit` — **closed Step-0 VoR gap!**): P46 still states **both** Problem 38 (freeing $\le \ell$ pre-drawn intervals) and Problem 39 (removing $\le \ell$ vertices) as open.

## 2. Local & `isitsolved` Checks
- `tools/novelty_grep.py "1406.6228" "37236/5862" "Klavik" "Klavík" "partial representation" "representation modification" "Longest Run Subsequence"`: `0 lines across 0/447 files`.
- Local `watch/snapshots/watch-2/1337-solved-conjectures/`: `0` hits (`LOCAL_1337_CLEAN`).
- `tools/isitsolved_watch.py query --no-fail`: `1406.6228`, `Klavik`, `Saumell`, `5862` → `{}`; `partial representation` / `pre-drawn interval` / `interval graph` / `longest run subsequence` → unrelated entries (`IIS-C-5506` = ECCC TR12-032 `s`-respecting, `IIS-C-5671` = split∩interval LD/OLD/MD, `IIS-C-5965` = interval edge-colorability, etc.).

## 3. Citation Graph
- **OpenAlex single-work (`2/2 200`):** `EJC 2018` & `ISAAC 2014` → `W1839978678`, **`c=7` (`2025:2`, `2018:2`, `2016:1`, `2015:1`)**.
- **Semantic Scholar `/citations`:**
  - **`DOI:10.1007/978-3-319-13075-0_32`: `200`, `9/9 next=None`**
  - **`ARXIV:1406.6228`: `200`, `9/9 next=None`** (identical set, incl. both `2025` citers: `LIPIcs.ISAAC.2025.25` & `Hsu–Hsu` `10.1016/j.dam.2025.07.009` / `2102.11475`, plus `Klavík 2017` thesis, `1510.03998`, `1309.2399`, `1306.2182`, `1207.6960`, `1207.0255`).
  - `DOI:10.37236/5862`: `429`.
- **CrossRef (`2/2 200` — closed Step-0 `CR 429`!):** `10.37236/5862` `c=1`; `10.1007/978-3-319-13075-0_32` `c=3`.
- **OpenCitations v2 (`2/2 200`):** `10.37236/5862` `2`, `10.1007/978-3-319-13075-0_32` `3`.

## 4. Full-Text OA PDF & arXiv `.src` Scans
- **`LIPIcs.ISAAC.2025.25`** (`drops.dagstuhl.de`, `1.3MB`, 17 pp., Swift `PDFKit` — the `2025` citer!): cites `10.37236/5862` on P17 bibliography only (`0` body hits on `freed`/`pre-drawn`/`remove at most`).
- **`arXiv:2102.11475.src`** (Hsu–Hsu local tournaments, gzip single file, `219KB`): cites `Klavík–Saumell` in intro (`L106`) + bib (`L4273`) only (`0` hits on `pre-drawn`/`freed`/`modification`).
- **`arXiv:1510.03998.src`** (Klavík–Otachi–Saitoh limited nesting/lengths): `0` hits on Problems 38–39.

## 5. External Registries, GitHub & Web
- **HexagonMath JSON (`5/5 200` — closed Step-0 gap!):** `interval graph` (`1`: `2612.04300v1` unimodality, unrelated); other `4` `0`.
- **Palomar bare URL (`https://data.palomar-registry.org/api/v1/results` — closed Step-0 gap!):** `200`, `rev=3913`, `n=0`, `hits=0`.
- **DataCite (`4/4 200`):** `"partial representation" "interval"` (`13`, all titles inspected: `23338556`/`25405098`/`23338557` sequential effect algebras, `22862616`/`22862615` Giri approximant, `1411.3761` social media, rest pre-2016 Klavík papers).
- **Zenodo (`3/3 200`):** `"1406.6228"` (`7907859` millipede noise), `"partial representation" AND "interval"` (`25405098` sequential effect algebras), `"Klavik" AND "Saumell"` (`0`).
- **HAL (`3/3 200`):** `"partial representation" "interval"` (`1264271` planar contact reps, 2014); other `2` `0`.
- **Figshare v2 POST (`3/3 200`):** unrelated noise / `0`.
- **GitHub REST API (`10/10 200`):** `"1406.6228"`, `"10.37236/5862"`, `Klavik Saumell`, `repo:LuminaBench/solved-conjectures interval`, all 3 `repositories` → `0`; `"partial representation" interval` / `the-omega-institute` / `1337` (`top 5` unrelated + local `1337` snapshot clean).
- **`search_web` (`3/3`):** `EJC 2018`, partial representation deletion/freeing/editing, Klavík 2017 thesis *Extension Properties of Graphs and Structures* → `0` prior resolutions.

## 6. Disclosed Residuals (for Gate 3)
- `OA filter=cites:W1839978678` `HTTP 429` (until `~2026-12-23T04:40:00Z`) — **covered by `S2` `9/9 next=None` on both `ISAAC2014` & `1406.6228`**.
- `S2[EJC2018] 429` (covered by `ISAAC2014`/`1406.6228` `9/9`).
- **Klavík 2017 PhD thesis** (`Extension Properties of Graphs and Structures`, `cuni.cz`) & paywalled `Hsu–Hsu` *DAM* 2025 VoR (`10.1016/j.dam.2025.07.009`, arXiv `2102.11475` scanned above); `DBLP` Anubis PoW.
