# Gate 3 Final Novelty Receipt — `braverman-kulkarni-roy-tr07-035-pm-mod-2k-parityl`

- **Checked UTC:** `2026-12-12T00:30:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 parallel `⊕L`/`F⊕L`/`NC^2` Hafnian mod $2^k$ results found; explicitly confirmed still open in March 2025 by `arXiv:2503.16336`; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `2026-12-12T00:04:00Z`, full S2 `9/9` of `CC 2009` + `8/8` of `CCC 2007`).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-2`, Pass 2, board #113).

## Fresh Gate 3 Verification Checks (`2026-12-12T00:27Z–00:30Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 451 files post Watch-1 Sweep 282 & Watch-3 Sweep 2):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR07-035" "0266-4" "Hafnian" "2106.00714" "2503.16336" "Braverman" --max-per-file 5 --max-total 15`
   - Result: `6` lines across `3/451` files (`sweep2_report.json`, unrelated `TR26-285`/`184`/`094`, and `trureturing/CallanA002067Hafnian.md` verified via `gh api` to be OEIS A002067). **0 collisions.**
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `"TR07-035"`, `"Hafnian"`, `"2106.00714"`, `"2503.16336"` -> `counts={}` on all four.
3. **Live `ECCC 2026` Index (`https://eccc.weizmann.ac.il/year/2026/`):**
   - `Hafnian=0`, `TR07-035=0`, `2106.00714=0`; `Pfaffian=7` (`TR26-337` Pfaffian recognition in `coRP`, and border-DC permanent lower bound — unrelated); `perfect matching=5` (bipartite `NC` / monotone circuits — unrelated).
4. **Live `arXiv` API (`tools/arxiv_fetch.py`):**
   - `all:"hafnian" AND (all:"mod" OR all:"modulo" OR all:"parallel" OR all:"NC")` -> `total_results=1` (`1603.08073v2`, Hirai–Namba, sequential randomized polytime only).
5. **Live OpenAlex Citation Counts (Unchanged from Gate 2):**
   - `10.1007/s00037-009-0266-4` (*Comput. Complex.* 2009): `c=9`.
   - `10.1109/CCC.2007.23` (*CCC 2007*): `c=7`.
   - `10.4230/LIPIcs.MFCS.2021.36` (Datta–Jaiswal 2021): `c=4`.
6. **Live GitHub (`gh search code "hafnian" "modulo 2^k"`) — Distinct Near Misses Checked:**
   - **`my-name-is-yu/math`** (`research/problems/modular-counting/{README.md,hafnian.md,polynomial-input.md}` & `csp-extension/lean/Hafnian.lean`): inspected directly via `gh api` — proves a **sequential bit-time** TM2 bound (`O(N^{\lfloor 2(K-1)/3\rfloor + 68})` ring ops, one machine per precision, reducing Hirai–Namba's sequential slope `4` to `2/3`). **Does NOT place Hafnian mod $2^k$ in $\oplus\mathrm{L}$, $\mathrm{F}\oplus\mathrm{L}$, or $\mathrm{NC}^2$.**
   - **`LIPIcs.ICALP.2026.138` (`arXiv:2309.15422`)**: exponential-time $2^{n-\Omega(\sqrt{n})}$ exact integer Hafnian.
   - **`icekylinx/algorithm-frontier/problems/sparse-low-rank-counting/`**: exponential-time low-rank Hafnian.
7. **Fresh Web Search (`google_search`, 3 queries):**
   - `"hafnian" "mod 2^k" OR "modulo 2^k" "2025" OR "2026"`, `"parallelise the Hafnian" OR "parallelize the Hafnian"`, `"Hafnian" "GapL" OR "ParityL" OR "⊕L"` -> `0` parallel `⊕L`/`NC^2` results; re-confirms `arXiv:2503.16336` (Mar 2025) stating parallel Hafnian mod $2^k$ *"still remains open"*.

## Uncovered Gaps (Carried from Gate 2)

- S2 `/citations` for `2106.00714` and `1603.08073` returned HTTP `429` (`2503.16336` was inspected directly as a Mar 2025 citer of `2106.00714`).
- Full texts of `2009 HBNI thesis` (`CorpusId:124932275`) and `2009 Vijayaraghavan ECCC` not read in full.
- X/Twitter not directly browsed (web search only).
