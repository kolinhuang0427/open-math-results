# Gate 2 Novelty Receipt — `vanderzanden-1509.02683-bncl-tw2-strong`

- **Timestamp (UTC):** `2026-12-13T06:30Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof of strong `NP`-completeness or pseudopolynomial algorithm for Bounded NCL `bC2C`/`bC2E` on treewidth-2 graphs found in any searched source; shares exhaustive `ARXIV:1509.02683` [`41` S2 citers] and `10.4230/LIPIcs.IPEC.2015.282` [`17` OpenCitations] citation checks with sibling `vanderzanden-1509.02683-ncl-weight-len`, plus targeted `tw=2`/`strong`/`pseudopolynomial` checks)
- **Exact statement checked:** Tom C. van der Zanden, *Parameterized Complexity of Graph Constraint Logic*, `arXiv:1509.02683v1` (Sep 9, 2015) / *IPEC 2015* (LIPIcs 43, pp. 282–293, `doi:10.4230/LIPIcs.IPEC.2015.282`), §3 L798 & §5 L957: **Both `bC2C` and `bC2E` (Bounded NCL) are strongly `NP`-complete on simple graphs of treewidth `2`** (no pseudopolynomial algorithm unless `P = NP`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- **`git fetch origin main` (`06:25Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `vanderzanden`, `1509.02683`, `bncl`, `tw2`, or `treewidth.*ncl`.
- **`tools/novelty_grep.py "Bounded NCL" "pseudopolynomial" "treewidth 2" "series-parallel"`:** `5` lines across `4/275` files — Knapsack (`2612.12790`), Merino–Welsh (`series-parallel`), greedy response DP; **`0` NCL hits**. (Also `"1509.02683" "van der Zanden" "Constraint Logic" "NCL"`: `0` NCL hits.)
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works, updated `2026-12-13T06:11Z`):** `4` van der Zanden hits, all Dec 2026 planar treewidth papers (`2612.01494`, `2612.01073`, `2612.00822`, `2612.00702`); **`0` NCL/reconfiguration hits**.

### 2. `isitsolved.com` Live/Snapshot Query
- **`.venv/bin/python tools/isitsolved_watch.py query "bounded NCL" "treewidth 2"`:** `bounded NCL` (`counts={}`); `treewidth 2` (`8` unrelated hits: QBF, L1 embeddings, WL parity, graph homomorphisms, Hadwiger, nonrepetitive colorings, pigeonhole/Tseitin, Tree Product Conjecture).

### 3. Live arXiv API & Exhaustive Citation Tracking (Shared with `vanderzanden-1509.02683-ncl-weight-len`)
- **`id_list=1509.02683`:** latest version remains `1509.02683v1` (`2015-09-09T09:04:21Z`).
- **Semantic Scholar `ARXIV:1509.02683/citations` (`status=200`, `41` works — ALL inspected)** and **OpenCitations `doi:10.4230/LIPIcs.IPEC.2015.282` (`status=200`, `17` works — ALL resolved):** see `targets/vanderzanden-1509.02683-ncl-weight-len/notes/novelty-gate2.md` for full breakdown; **`0` papers** address strong `NP`-completeness or pseudopolynomial algorithms for Bounded NCL on `tw = 2`.
- **`arXiv:2011.10385` (`tools/.arxiv_cache/eprint/2011.10385.src` — *IPEC 2020* / *TCS* 959, 2023):** searched all `.tex` files for `treewidth|pseudo|strong.*NP|tw\s*[<≤=]\s*2|bC2C|bC2E` -> only `treewidth and max. degree` (L102, L218–227) and `pseudo-forest` (`0` hits for `bC2C`, `bC2E`, or strong `NP`-completeness at `tw = 2`).
- **Full HTML scans (`2611.20205`, `2604.26714`, `2511.06473`, `2510.24226`, `2505.00988`, `2407.11768`):** `0` hits for `bC2C`, `bC2E`, `Bounded NCL`, or `pseudopolynomial`.

### 4. GitHub Code Search (`gh api search/code`, `06:29Z–06:30Z`) & Web Search (`google_search`, `06:29Z`)
- `"constraint logic" "treewidth 2"` (`total: 0`); `"Bounded NCL" strongly` (`total: 0`); `repo:openai/math "constraint logic"` (`total: 0`); `"1509.02683"` (`total: 13`, bibs/datasets/random CSVs); `"10.4230/LIPIcs.IPEC.2015.282"` (`total: 6`, bibs).
- `"bC2C" treewidth` (`total: 303`), `"bC2E" treewidth` (`total: 234`), `"NCL" "treewidth 2"` (`total: 502`): top 5 of each inspected — all git commit hashes / `networkx` hashes / unrelated acronyms (`ArXivQA`, `regalloc`, `CS-Courses`).
- Web queries: `"Nondeterministic Constraint Logic" "treewidth" "2" OR "two" "strongly" OR "pseudo" OR "3-PARTITION"`, `"bC2C" OR "bC2E" OR "Bounded NCL" "treewidth" "2" OR "two" OR "NP-complete"`, `"van der Zanden" "treewidth 2" OR "treewidth two" "Constraint Logic" OR "bC2C" OR "bC2E"` — `0` resolving hits.

## Near Misses
- **van der Zanden (*IPEC 2015* §3):** Proves weak `NP`-hardness of `bC2C` and `bC2E` on `tw = 2` (binary weights) and FPT in `tw + max_degree`, explicitly leaving strong `NP`-completeness vs. pseudopolynomial algorithm open.
- **Hatanaka et al. (*IPEC 2020* / *TCS* 2023):** Parameterizes by `#red`, `#blue`, `#AND`, `#OR`, not `tw = 2` bounded NCL.

## Coverage Gaps (re-check at Gate 3)
- `bC2C`/`bC2E`/`NCL` + `treewidth` GitHub code searches have high git-SHA/acronym noise (`234–502` total, top 5 inspected only).
- `S2 ARXIV:2011.10385/citations` returned HTTP `429`; paywalled journal PDFs (`journals/csr/BousquetMNS24`, `TCS 959:113863` final vs. `2011.10385v1` eprint read verbatim) not read cover-to-cover.
- `pequalnp.com`, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
