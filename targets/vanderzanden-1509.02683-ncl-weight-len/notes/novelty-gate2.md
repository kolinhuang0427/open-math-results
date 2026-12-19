# Gate 2 Novelty Receipt — `vanderzanden-1509.02683-ncl-weight-len`

- **Timestamp (UTC):** `2026-12-13T06:28Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof or FPT algorithm for `C2E`/`bC2E`/`C2C` Nondeterministic Constraint Logic parameterized by `l + W_max` found in any searched source; live arXiv API, ALL `41` S2 citers of `ARXIV:1509.02683`, ALL `17` OpenCitations of `10.4230/LIPIcs.IPEC.2015.282`, verbatim `arXiv:2011.10385` source, HTML checks of 6 recent citers, `hexagonmath/works.json` [`3,574` works], `origin/main`, `isitsolved`, and `gh api search/code` all checked)
- **Exact statement checked:** Tom C. van der Zanden, *Parameterized Complexity of Graph Constraint Logic*, `arXiv:1509.02683v1` (Sep 9, 2015) / *IPEC 2015* (LIPIcs 43, pp. 282–293, `doi:10.4230/LIPIcs.IPEC.2015.282`), §4 `arxiv-versie.tex` L850: **Unbounded C2E, bounded C2E (`bC2E`), and unbounded C2C Nondeterministic Constraint Logic are `W[1]`-hard parameterized by `l + W_max`** (where `W_max` is the maximum edge/vertex weight).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- **`git fetch origin main` (`06:25Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `vanderzanden`, `zanden`, `1509.02683`, `NCL`, `bC2E`, `C2E`, `C2C`, or `nondeterministic constraint logic`.
- **`tools/novelty_grep.py "1509.02683" "van der Zanden" "Constraint Logic" "NCL" "bC2E" "C2E" "C2C"`:** `0` NCL hits (unrelated `OpenCL` / `CATALOG.json` / `gigalean` hash substrings).
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works, updated `2026-12-13T06:11Z`):** regex `1509\.02683|zanden|constraint logic|\bNCL\b|\bC2E\b|\bbC2E\b|\bC2C\b|Hearn.{0,10}Demaine|reconfigur.{0,25}W\[1\]` -> `4` hits, all van der Zanden's Dec 2026 planar treewidth papers (`2612.01494`, `2612.01073`, `2612.00822`, `2612.00702`); **`0` hits** for NCL/reconfiguration.

### 2. `isitsolved.com` Live/Snapshot Query
- **`.venv/bin/python tools/isitsolved_watch.py query "1509.02683" "van der Zanden" "Constraint Logic" "Nondeterministic Constraint"`:** `0` hits (`Constraint Logic` only returns unrelated `IIS-O-7071` word equations and Beal/Erdős reports).

### 3. Live arXiv API (`tools/arxiv_fetch.py`)
- **`id_list=1509.02683`:** latest version remains `1509.02683v1` (`2015-09-09T09:04:21Z`).
- **`all:"constraint logic" AND all:weight` (`total_results: 6`):** only NCL hit is `arXiv:2011.10385v1` (inspected verbatim below).

### 4. Exhaustive Citation Tracking (`ARXIV:1509.02683` & `10.4230/LIPIcs.IPEC.2015.282`)
- **Semantic Scholar `ARXIV:1509.02683/citations` (`status=200`, `41` works — ALL inspected):**
  - 2026: `2611.20205` (*Independent set reconfiguration is hard at treewidth four*), `2604.26714` (*On (In)approximability of MaxMin Independent Set Reconfiguration*).
  - 2025: `2511.06473`, `2510.24226`, `2508.13032`, `2505.00988`, *Hardness of Traversing Gadget Systems with Small Bandwidth* (`LIPIcs.SAND.2025.11`), *IS Reconfiguration Under Bounded-Hop Token Jumping*.
  - 2024: `journals/csr/BousquetMNS24` (*A survey on the parameterized complexity of reconfiguration problems*), `2410.07666`, `2408.04743`, `2407.11768`, `2402.12705`.
  - 2020: **`2011.10385` / *IPEC 2020* (`10.4230/LIPIcs.IPEC.2020.15`) / *TCS* 959 (2023) `113863` (*Fixed-Parameter Algorithms for Graph Constraint Logic*)** — **eprint inspected verbatim (`tools/.arxiv_cache/eprint/2011.10385.src`)**: parameterizes solely by `#weight-1 (red) edges`, `#weight-2 (blue) edges`, `#AND`, and `#OR` vertices; `introduction.tex` L103–104 & L223–225 still cite van der Zanden (`l` `W[1]`-hard, `l + max_degree` FPT) with `0` hits for `maximum weight`, `weight.{0,20}parameter`, `W[1]`, `solution length`, or `bC2E`.
  - 2014–2023: all remaining titles inspected (token jumping/sliding, Kempe changes, dominating set, snake, Mario, Ricochet Robots, etc.) — zero papers resolving `l + W_max` NCL.
- **OpenCitations `doi:10.4230/LIPIcs.IPEC.2015.282` (`status=200`, `17` works — ALL resolved):**
  - Crossref/google_search confirmed all `14` DOIs (`10.1007/978-3-032-11835-6_11` Token Jumping on surfaces, `10.1007/978-981-95-7127-7_29` VDSP reconfig, `10.4230/LIPIcs.ISAAC.2022.39` short IS reconfig sequences, plus 2019–2025 papers matching the S2 list) + `3` arXiv IDs (`2410.07666`, `2510.24226`, `2511.06473`).
- **Full HTML scans (`arxiv.org/html/<id>`):** `2011.10385`, `2611.20205`, `2604.26714`, `2511.06473`, `2510.24226`, `2505.00988`, `2407.11768` ALL gave **`0` hits** for `maximum weight`, `weight.{0,20}parameter`, `solution length`, and `bC2E`.

### 5. GitHub Code Search (`gh api search/code`, `06:26Z`) & Web Search (`google_search`, `06:25Z–06:27Z`)
- `"1509.02683"` (`total: 13`, bibs/datasets/random CSVs); `"10.4230/LIPIcs.IPEC.2015.282"` (`total: 6`, `dblp.yaml`, `hoanganhduc` bib, `2210.11778` bib); `"Nondeterministic Constraint Logic" "W[1]-hard"` (`total: 0`); `repo:openai/math "constraint logic"` (`total: 0`); `"van der Zanden" "maximum weight" "Constraint Logic"` (`total: 1`, `GDMC2024/cs.CC-2015.json`).
- Web queries: `"1509.02683" OR "van der Zanden" "Constraint Logic" "parameterized" OR "IPEC"`, `"Nondeterministic Constraint Logic" "W[1]-hard" OR "W[1]" OR "FPT" "edge weight" OR "weight" "length"`, `"bC2E" OR "C2E" OR "C2C" "Constraint Logic" "W[1]" OR "FPT" OR "PSPACE"`, `"Bousquet" "A survey on the parameterized complexity of reconfiguration problems" "Constraint Logic" OR "NCL"`, `site:drops.dagstuhl.de "Constraint Logic" "weight" OR "length" OR "W[1]"`.

## Near Misses
- **Hatanaka–Hommelsheim–Ito–Kobayashi–Mühlenthaler–Suzuki (*IPEC 2020* / `arXiv:2011.10385` / *TCS* 959, 2023):** Gives FPT algorithms for NCL parameterized by `#weight-1 edges`, `#weight-2 edges`, `#AND`, or `#OR` (counts of graph elements, NOT `l + W_max`). Read verbatim — does not address or resolve §4 L850.
- **van der Zanden (*IPEC 2015* Thm. 12):** Only proves `W[1]`-hardness in `l` with polynomial weights (and FPT in `l + max_degree`).

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:2011.10385/citations` returned HTTP `429`; `Crossref` returned `404` for LIPIcs DOIs (expected for Dagstuhl DOIs); `S2 DOI:10.4230/LIPIcs.IPEC.2015.282` returned `404` (covered via `ARXIV:1509.02683` + OpenCitations).
- Paywalled journal PDFs (`journals/csr/BousquetMNS24`, `TCS 959:113863` final vs. `2011.10385v1` eprint read verbatim, `10.1007/978-981-95-7127-7_29`) were not read cover-to-cover.
- `pequalnp.com`, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
