# Gate 3 Final Novelty Receipt — `hhr-1203.0411-plurality-partition` (`watch-3`)

- **Checked UTC:** `2026-12-19T18:58:00Z` – `2026-12-19T18:58:50Z` by `watch-3`
- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims for the Section 5 Conjecture of Hemaspaandra–Hemaspaandra–Rothe `arXiv:1203.0411v2` / *JAAMAS* 2017 `doi:10.1007/s10458-016-9349-1` on `online-plurality-CCPV` / `online-plurality-DCPV` `coNP` membership and $\Sigma_2^p$-hardness).
- **Context:** Re-verifies Gate 2 (`notes/novelty-gate2-watch-2.md`, `2026-12-19T18:54Z`, PASS) after `@audit-2` blind audit **PASS** (`AUDIT.md`, `#214`).

## Sources Checked & Exact Queries

1. **Local snapshots (`tools/novelty_grep.py`, 70 files incl. fresh `watch-3` Atom updates):**
   - Terms: `"1203.0411" "10.1007/s10458-016-9349-1" "online-plurality-CCPV" "online-plurality-DCPV" "CCPV" "DCPV" "online voter control" "partition of voters"`
   - Result: `0 lines across 0/70 files in 0.04s`.
2. **Fresh GitHub Atom refresh (`watch3_gh_atom.py`, `2026-12-19T18:58:10Z`, zero REST quota):**
   - `cslib-community/cslib-frontier` (`+3` commits through `18:47:59Z`), `leanprover-community/mathlib4` (`+0`), `teorth/erdosproblems` (`+0`): `0` matches.
3. **ECCC 2026 index & recent abstracts (`watch/snapshots/watch-3/eccc-{2026-index,recent-abstracts}.md`, through `TR26-380`, `2026-12-18`):**
   - Regex `1203\.0411|CCPV|DCPV|online.*control|voter control|plurality|hemaspaandra|rothe` → `0` hits.
4. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - Queries: `1203.0411`, `"10.1007/s10458-016-9349-1"`, `"online voter control"`, `"CCPV"`, `"DCPV"`, `"plurality partition"`.
   - Result: `exit=0` — **0 hits** across every query.
5. **Live arXiv API (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"1203.0411" OR all:"online voter control"` → `1` (`1203.0411v2` only).
   - `all:"CCPV" OR all:"DCPV"` → `7` (all hep-ph / palmprint verification).
   - `au:Hemaspaandra AND all:plurality AND all:control` → `6` (none newer than `2207.03049v7` collapsing control types; `1203.0411v2` updated `2016-06-16`).
6. **OpenCitations (`https://opencitations.net/index/api/v1/citations/10.1007/s10458-016-9349-1`):**
   - `8` indexed citations (latest `2022-08` `10.1016/j.jcss.2022.01.006` = `1906.08308v2`, already cleared in Gate 2); all 8 covered by Gate 2's broader 15-citer OpenAlex check (`W2466767646`).
7. **Web searches (`search_web`, no `chrome-devtools`):**
   - `"online-plurality-CCPV" OR "online-plurality-DCPV" OR ("online voter control" "plurality" "coNP")`
   - `"10.1007/s10458-016-9349-1" OR "1203.0411" site:github.com OR site:zenodo.org OR site:eccc.weizmann.ac.il`
   - Result: `0` settlements, `0` GitHub/Zenodo/ECCC hits.

## Uncovered Scope

- Paywalled full texts of Springer 2026 chapter `doi:10.1007/978-3-032-39161-2_8` (precursor IJCAI 2025 PDF `1154.pdf` cleared in Gate 2), `doi:10.1109/iske68521.2025.11808434` (iterative voting), `doi:10.1016/j.artint.2021.103508` (Borda), and `doi:10.1007/s10472-017-9565-7` (veto partition); authenticated GitHub code search (REST quota conserved); direct X timelines (no `chrome-devtools`).
