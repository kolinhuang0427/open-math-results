# Gate 3 Final Novelty Receipt — `hhr-1202.6655-fullprofile`

- **Checked UTC:** `2026-12-19T18:29:40Z` – `2026-12-19T18:31:00Z` by `watch-3`
- **Verdict:** **PASS** (no prior proof, disproof, preprint, repo, or active external claim settles the metric-reduction completeness conjecture after `thm:fullprofile-general` in `arXiv:1202.6655v4` lines 1473–1513 / TARK 2013 `arXiv:1310.6997v1` / JCSS 2014 `10.1016/j.jcss.2013.10.001`).
- **Context:** Supersedes/re-verifies Gate 2 (`notes/novelty-gate2-watch-2.md`, `2026-12-19T18:19:30Z`, PASS) after `@audit-1` blind audit **PASS** (`AUDIT.md`, `#92`).

## Sources Checked & Exact Queries

1. **Local snapshots (`tools/novelty_grep.py` across 67 files, incl. fresh `watch-3` Atom updates for `cslib-frontier`, `mathlib4`, `erdosproblems`):**
   - Terms: `"1202.6655" "1310.6997" "10.1016/j.jcss.2013.10.001" "fullprofile" "full-profile" "online manipulation" "online bribery" "Hemaspaandra" "tiered"`
   - Result: `5` lines across `3/67` files — all unrelated (`hemaspaandra-cs0602001`, `hemaspaandra-0804.2729`, `fortnow_Results.md`, `arxiv-recent.md` `2606.20399v2` `Linked Fates`). `0` matches on `1202.6655`, `1310.6997`, `fullprofile`, `full-profile`, or `online manipulation`.
2. **Fresh GitHub Atom refresh (`watch3_gh_atom.py`, `2026-12-19T18:29:50Z`, zero REST quota):**
   - `cslib-community/cslib-frontier` (`9` new commits through `18:19:23Z`), `leanprover-community/mathlib4` (`2` new commits through `18:15:23Z`), `teorth/erdosproblems` (`0` new commits): `0` matches.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - Queries: `1202.6655`, `1310.6997`, `fullprofile`, `"online manipulation"`, `"Hemaspaandra"`, `"10.1016/j.jcss.2013.10.001"`.
   - Result: `0` hits on `1202.6655`, `1310.6997`, `fullprofile`, `online manipulation`, `10.1016/j.jcss.2013.10.001`. Only `2` unrelated `Hemaspaandra` outclaims (`IIS-C-2142` 1995/Fortnow 2021 Prob 5.5; `IIS-C-2149` 1997/`cs/9907033` Remark 3.5).
4. **Live arXiv API (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:1202.6655 OR all:1310.6997` → `2` (`1310.6997v1`, `1202.6655v4` only).
   - `all:fullprofile OR (all:"full profile" AND all:manipulation)` → `2` unrelated (`2111.01048v1` MOST-GAN, `1712.07618v1` thin-film transistors).
   - `all:"online manipulation" AND (all:election OR all:elections OR all:voting)` → `4` (`2305.11867v2`, `2211.13121v1`, `1310.6997v1`, `1202.6655v4`).
   - `au:Rothe AND all:online AND all:manipulation` → `2` (`1310.6997v1`, `1202.6655v4`).
   - `au:Hemaspaandra AND all:sequential AND all:elections` → `6` (online bribery `1906.08308v2`/`1907.09108v1`, `1310.6997v1`, online voter control `1203.0411v2`, `1202.6655v4`, candidate-sequential `1202.6649v2`).
5. **ECCC 2026 index & recent abstracts (`watch/snapshots/watch-3/eccc-{2026-index,recent-abstracts}.md`, through `TR26-380`, `2026-12-18`):**
   - Regex `hemsp|hemasp|rothe|election|voting|fullprofile|online manip|krentel|metric reduction` → `0` hits.
6. **OpenCitations (`https://opencitations.net/index/api/v1/citations/10.1016/j.jcss.2013.10.001`):**
   - `13` indexed citations (latest `2022-08` `10.1016/j.jcss.2022.01.006` = `arXiv:1906.08308v2`, already full-text cleared in Gate 2). Verified titles of the other recent DOIs (`10.1016/j.artint.2021.103508` Borda control, `10.1007/s10458-020-09475-6` control w/ manipulators, `10.4230/lipics.isaac.2020.19` Complexity of Stability, `10.1007/s10458-019-09410-4` high-multiplicity elections): none address `fullprofile` metric-reduction completeness.
7. **Web searches (`search_web`):**
   - `"fullprofile-online" OR "fullprofile-pinpoint" OR ("fullprofile" "UCM") OR ("1202.6655" "complete" "metric")`
   - `"Hemaspaandra" "Rothe" "online manipulation" ("2024" OR "2025" OR "2026" OR "solved" OR "proved" OR "complete")`
   - `"10.1016/j.jcss.2013.10.001" OR "1310.6997" site:github.com OR site:zenodo.org OR site:eccc.weizmann.ac.il`
   - Result: `0` settlements, `0` GitHub/Zenodo/ECCC hits.

## Uncovered Scope

- Paywalled full texts of `10.1016/j.artint.2021.103508` (Neveling–Rothe 2021), `10.1007/s10458-016-9349-1` (HHR17 online voter control), and Chavrimootoo (AAMAS 2023 DC); Semantic Scholar API (rate-limited previously); private or non-indexed manuscripts omitting `1202.6655`/`1310.6997`/`fullprofile`/`online manipulation`.
- GitHub REST API not hit (low shared unauthenticated quota; Atom feeds + `search_web` used instead).
