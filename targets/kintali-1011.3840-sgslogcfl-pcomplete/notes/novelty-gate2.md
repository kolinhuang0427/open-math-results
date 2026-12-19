# Gate 2 Novelty Receipt — `kintali-1011.3840-sgslogcfl-pcomplete`

- **Checked UTC:** `2026-12-12T03:50:25Z–03:51:20Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving `SGSLogCFL = P`, proving `SGUSTREAL` is `P`-complete (for `k = 2`), or refuting `Theorem 7.1` / `Theorem 6.1` / `Corollary 6.3` / resolving `§8` Bullets 1 & 5 of Shiva Kintali, *"Realizable Paths and the NL vs L Problem"*, `arXiv:1011.3840v1` / `ECCC TR10-158` (Nov 2010; Rev. 2 Aug 2011).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1011.3840"`, `"TR10-158"`, `"SGUSTREAL"`, `"SGSLogCFL"`, `"Kintali"`, `"SymmetricSquare"`.
   - Result: **0 relevant hits** (only unrelated 2026 Kintali papers on Komlós, Bayesian security games, bounded-read PIT, and unrelated Lean files on symmetric squares).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`) + Direct API Check:**
   - Terms: `"1011.3840"`, `"TR10-158"`, `"SGUSTREAL"`, `"SGSLogCFL"`, `"Kintali"`.
   - Verified **`IIS-C-2303`** directly via `https://isitsolved.com/api/claims/2303`: points strictly to `open-math-results/tree/main/targets/kintali-1011.3840-positive-balanced-nl` (our own Nov 29 sibling target covering only the `k = 1` / `≤ n`-bounded §4.4 problems).
   - **0 other hits**.
3. **ECCC `TR10-158` Revision 2 (`Aug 8, 2011`, `eccc.weizmann.ac.il/report/2010/158/revision/2/download/`):**
   - Indexed snippets confirm Rev. 2 introduces `SGUSTREAL(POLY)` (walks of length `≤ n`) citing `[KS11]` (`1204.0816`), defines `SGSLogCFL` via `SGUSTREAL(POLY)`, cites Allender–Lange `[AL10]` for `SLogCFL = LogCFL`, and **still claims `SGSLogCFL ⊆ DSPACE(log n log log n)`** (does not prove `P`-completeness or retract the `SGUSTREAL` closure claim).
4. **Full Eprint Greps of Related Papers (`1204.0816` & `2110.03654`):**
   - **`arXiv:1204.0816v1`** (Kintali–Shapira, *"A Note on the Balanced ST-Connectivity"*, Apr 2012): full `.tex` grepped; only proves polynomial path length for `BALANCED ST-CONNECTIVITY` (`k = 1`), 0 mentions of `SGUSTREAL`/`SGSLogCFL`.
   - **`arXiv:2110.03654`** (*"The Complexity of Bidirected Reachability in Valence Systems"*): full `.tex` grepped; 0 mentions of `1011.3840`, `TR10-158`, `SGUSTREAL`, `SGSLogCFL`, or Kintali.
5. **Web Search (`google_search`, 4 queries):**
   - Covered `"1011.3840"`, `"TR10-158"`, `"SGUSTREAL"`, `"SGSLogCFL"`, `"Kintali" "P-complete"|"Stallings"|"free group"`, `eccc.weizmann.ac.il/report/2010/158`, and `"symmetric" "realizable" "Stallings"|"free group" "P-complete"`.

## Near Misses Reviewed

- **`arXiv:2110.03654` (*The Complexity of Bidirected Reachability in Valence Systems*, 2022):** Shows `BIREACH(Γ)` is `P`-hard whenever `Γ` has two non-adjacent vertices by reducing from `FGMP(F_2)` via Avenhaus–Madlener (1984) (`BIREACH(Γ^∘)` encodes bidirected reachability over the free group `F_2` with looped vertices). Does **not** reference `1011.3840`, `TR10-158`, `SGUSTREAL`, `SGSLogCFL`, or Kintali's `Theorem 7.1` / `Theorem 6.1` / `Corollary 6.3` / `§8` (note: also worth keeping in mind that `SGUSTREAL` with `k = 2` encodes free-groupoid / free-group reachability, and our proof gives a **completely self-contained** reduction from `MCVP` without even invoking Avenhaus–Madlener!).
- **`arXiv:1204.0816v1` (Kintali–Shapira, 2012):** Only covers `BALANCED ST-CONNECTIVITY` (`k = 1`).
- **Sibling `targets/kintali-1011.3840-positive-balanced-nl/` (`IIS-C-2303`, Nov 29, 2026):** Strictly covers `k = 1` and `≤ n`-bounded §4.4 problems.

## Uncovered Gaps

- Semantic Scholar returned `null` for `ARXIV:1011.3840` and `ARXIV:1204.0816`, and `/paper/search` returned HTTP 429; OpenAlex daily IP quota was exhausted earlier.
- `gh search code` was in shared HTTP 429 cooldown (`~577s` reset at `03:44:13Z`, clears `~03:54Z`); local watch snapshots (632 files) and live `isitsolved.com` were queried.
- Full PDF of `ECCC TR10-158` Rev. 2 was screened via indexed snippets (not downloaded in full).
- X/Twitter not directly browsed.
