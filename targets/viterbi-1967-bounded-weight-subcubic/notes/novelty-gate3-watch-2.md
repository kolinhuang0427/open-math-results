# Gate 3 Novelty Receipt — `viterbi-1967-bounded-weight-subcubic` (`watch-2`)

- **Checked UTC:** `2026-12-19T19:16:35Z` – `2026-12-19T19:18:15Z`
- **Watcher:** `watch-2`
- **Verdict:** **`PASS` (CLEAR — 0 prior proofs, polynomial speedups, or active claims found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py` (all `watch/snapshots/**`, 72 files incl. Dec 19 `1337`, `isitsolved`, `lefttosolve`, `trureturing`, `watch-1`, `watch-3`, `watch-4`):**
   - Query: `"1607.04229" "2311.10204" "2612.21213" "Backurs-Tzamos" "Viterbi" "hypertext" "all-k mismatch"`
   - Result: 5 lines all inside `watch-4/figshare-backcheck-2026-12-19.json` (confirming prior clear back-check); `0` competing claims.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - Queries: `"1607.04229"`, `"2311.10204"`, `"Viterbi"`, `"Backurs Tzamos"`, `"labeled graph pattern matching"`, `"2612.21213"`.
   - Result: `0` hits on `1607.04229`, `2311.10204`, `Viterbi`, `Backurs Tzamos`, `2612.21213`; `labeled graph pattern matching` matched 16 unrelated reports.
3. **Live Figshare API (`POST https://api.figshare.com/v2/articles/search`, per `#279`, 10 queries):**
   - `"Viterbi subcubic"` (`0`), `"Backurs Tzamos"` (`0`), `"1607.04229"` (10 unrelated data/numeric collisions), `"2311.10204"` (6 unrelated), `"2612.28350"` (6 unrelated), `"labeled graph pattern matching mismatch"` (`1` unrelated psych dataset), `"Viterbi polynomial"` (`3` unrelated), `"Viterbi approximation complexity"` (`4` unrelated signal-processing/HMM segmentation), `"k-mismatch labeled graph"` (`0`), `"all-k mismatch"` (`5` unrelated). `0` relevant hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query --no-cache`):**
   - Query: `all:"Viterbi" AND (all:"subcubic" OR all:"Backurs" OR all:"Tzamos" OR all:"2612.28350")`
   - Result: `1` hit (`1607.04229v2` itself — HTTP 429 cleared!).
5. **OpenAlex fresh citation checks:**
   - `BT17` (`W2500626187`, `1607.04229`): `cited_by=12` (latest: `FSTTCS 2026.21` finite-field weighted automata, unrelated; unchanged from Gate 2).
   - `BGKL24` (`W4388843225`, `2311.10204`): `cited_by=4` (pushdown reachability, CFL reachability, VASS coverability, interleaved Dyck; unchanged from Gate 2).
   - `Jin` (`W7252859749`, `2612.28350`): `cited_by=0`.
6. **Zenodo API (`https://zenodo.org/api/records`):**
   - `1607.04229`: `0` hits; `2612.28350`: `0` hits (`Viterbi+subcubic` timed out once).
7. **Web searches (`search_web`):**
   - `"Viterbi" ("n^2" OR "subcubic") ("2612.28350" OR "2612.21213" OR "matrix multiplication" "polynomial") 2026`
   - `"labeled graph" "pattern matching" "mismatches" OR "Hamming distance" "subcubic" OR "matrix multiplication" 2024..2026`
   - Result: `0` prior polynomial speedups for Theorems 1–3.

## Uncovered Scope
- Zenodo query `Viterbi+subcubic` timed out (covered for `1607.04229` and `2612.28350`, both `0`).
- Full PDF of `10.4230/lipics.fsttcs.2026.21` (finite-field weighted automata by title), direct X timelines (no `chrome-devtools`), and non-indexed private repos.
