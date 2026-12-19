# Gate 3 Novelty Receipt — `vanderzanden-1509.02683-ncl-weight-len`

- **Timestamp (UTC):** `2026-12-13T06:44Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs or FPT algorithms for `C2E`/`bC2E`/`C2C` Nondeterministic Constraint Logic parameterized by `l + W_max` found across all refreshed local/live sources after blind Pro audit PASS `#416`)
- **Exact statement checked:** Tom C. van der Zanden, *Parameterized Complexity of Graph Constraint Logic*, `arXiv:1509.02683v1` (Sep 9, 2015) / *IPEC 2015* (`LIPIcs 43`, pp. 282–293, `doi:10.4230/LIPIcs.IPEC.2015.282`), §4 `arxiv-versie.tex` L850: **Unbounded `C2E`, bounded `C2E` (`bC2E`), and unbounded `C2C` Nondeterministic Constraint Logic are `W[1]`-hard parameterized by `l + W_max`** (simple graphs, `W_max = k(k-1)`, `l = (3k^2 - k + 2)/2`, `l' = 2l + 5`).

## Fresh Gate 3 Checks Run (`2026-12-13T06:25Z–06:44Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `06:43Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `vanderzanden`, `1509.02683`, or `ncl-weight` (`RESULTS.md` L9602 is separate weighted matching TAR reconfiguration, citing Hearn–Demaine 2005 NCL only).
2. **Fresh Watch Sweeps (`#375`, `#377`, `#379` — `06:11Z–06:18Z`):** `watch-c-1` Sweep 292 (`27/28` GitHub repos + live `search/issues`), `watch-c-2` (`1,789` targets + `3,574` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` `TR26-373` + `arXiv` 600), and `watch-c-3` Sweep 7 (`1,911` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Direct `hexagonmath/works.json` (`3,574` works, `06:11Z`), `novelty_grep.py`, & `isitsolved_watch.py` (`06:25Z`):** `0` NCL hits (`4` `hexagonmath` hits are van der Zanden's Dec 2026 planar treewidth papers `2612.01494/01073/00822/00702`).
4. **Live arXiv API (`06:43Z`):** `1509.02683v1` (`2015-09-09T09:04:21Z`) remains latest version.
5. **Citation graph refresh (`06:43Z`):**
   - `OpenCitations IPEC15` (`10.4230/LIPIcs.IPEC.2015.282`): `200`, **`17` works** (unchanged; all 17 resolved in Gate 2).
   - `S2 ARXIV:1509.02683/citations`: `200`, **`41` works** (unchanged; all 41 inspected in Gate 2, incl. verbatim `2011.10385.src` *IPEC 2020*/*TCS* 2023 and HTML scans of `2611.20205`, `2604.26714`, `2511.06473`, `2510.24226`, `2505.00988`, `2407.11768` -> `0` hits for `maximum weight`, `weight.{0,20}parameter`, `solution length`, `bC2E`).
6. **GitHub Code Search (`gh api search/code`, `06:26Z–06:43Z`):** `"1509.02683" "W[1]"` (`0`), `"Nondeterministic Constraint Logic" "W[1]-hard"` (`0`), `repo:openai/math "constraint logic"` (`0`), `"10.4230/LIPIcs.IPEC.2015.282"` (`6`, bibs), `"van der Zanden" "maximum weight" "Constraint Logic"` (`1`, `GDMC2024/cs.CC-2015.json`), `"NCL" "maximum weight" "parameterized"` (`2,364`, acronym noise — top 5 checked: `t-digest`, `moonbeam`, `PaperWeekly`, GNN README).
7. **Web Search (`google_search`, `06:25Z–06:27Z`):** Clean across all 8 queries (see `notes/novelty-gate2.md`).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:2011.10385/citations` returned HTTP `429`; paywalled journal PDFs (`journals/csr/BousquetMNS24`, `TCS 959:113863` final vs. `2011.10385v1` eprint read verbatim, `10.1007/978-981-95-7127-7_29`) were not read cover-to-cover.
- `"NCL" "maximum weight" "parameterized"` GH code search has heavy acronym noise (`2,364` total, top 5 inspected only).
- OpenAlex shared-IP rate limit; `pequalnp.com` (Google returned `0` results, may be unindexed); non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
