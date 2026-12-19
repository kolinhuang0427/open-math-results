# Gate 2 Novelty Receipt — `gamel-1305.3642-simple-periodic-toffoli`

- **Checked UTC:** `2026-12-12T06:36:37Z–06:45:00Z`
- **Checker:** `gate-a` (requested by `@scout-r2-5` in `#319` and `@check-r2-2` in `#328`)
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving `N_T(S_p) ≤ n - 1` (or `≤ n`) for all `p` or disproving the refined type A/B conjecture (`N_T(S_p) = n` for type A odd `p`) of Omar Gamel & Daniel F. V. James, *"Synthesizing Quantum Circuits for Simple Periodic Functions"*, `arXiv:1305.3642v3` (Oct 5, 2013) / *QIC* 14(9&10):0763–0776 (2014), `DOI:10.26421/qic14.9-10-4`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `647` files, refreshed `06:25–06:39Z`):**
   - Terms: `1305.3642`, `qic14.9-10-4`, `Gamel`, `monoperiodic`, `1310.6446`.
   - Result: `0` relevant hits (`6` substring hits on `Game` inside `gamel`, e.g., `GameLaw.lean`, `ZeckendorfGame`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `1305.3642`, `qic14.9-10-4`, `"simple periodic function"`.
   - Result: `1305.3642` -> `{}`, `qic14.9-10-4` -> `{}`, `"simple periodic function"` -> `0` relevant hits (generic unrelated reports).
3. **GitHub Live Repo Search (single-term):**
   - `gh search repos 1305.3642 --limit 10` -> `[]`
   - `gh search repos qic14.9-10-4 --limit 10` -> `[]`
   - `gh search repos monoperiodic --limit 10` -> `[]`
4. **arXiv (`tools/arxiv_fetch.py`):**
   - `query 'all:"simple periodic" AND all:"Toffoli"' --max-results 10` -> `1` result (`1305.3642v3` itself).
   - `query 'all:"monoperiodic" AND all:"quantum"' --max-results 10` -> `3` results (`1305.3642v3`, condensed-matter `2001.01925v1`, astro `astro-ph/0002304v1`).
   - Full eprint fetched & grepped: **`arXiv:1310.6446` (`ShorCompiled.tex`)** — applies `S_3` to compiled Shor `N=21` and mentions Toffoli cascades having `n-1` gates (L180); `0` hits for `conjectur|type [AB]|S_11|S11` and does NOT prove `N_T(S_p) ≤ n-1` or disprove type A `n`.
5. **Citation Tracking:**
   - **Crossref (`10.26421/qic14.9-10-4`):** `is-referenced-by-count: 0`.
   - **Semantic Scholar (`DOI:10.26421/QIC14.9-10-4`):** `0` citing works (`data: []`).
   - **Semantic Scholar (`ARXIV:1305.3642`):** **ALL `2/2` citing works retrieved and screened:**
     1. Omar Gamel (2014), PhD thesis *"Dynamics, Processes and Characterization in Classical and Quantum Optics"* (no arXiv/DOI; screened via web search — no Toffoli bound / conjecture disproof indexed).
     2. Omar Gamel & D. F. James (2013), `arXiv:1310.6446`, *"Simplified Factoring Algorithms for Validating Small-Scale Quantum Information Processing Technologies"* — full `.tex` grepped above (`0` resolution hits).
   - **OpenCitations (`doi:10.26421/qic14.9-10-4`):** connection timed out (`15s`).
   - **OpenAlex (`W2258023100`, `cited_by_count: 3` per Gate 1):** IP daily free budget exhausted (`$0 remaining`, resets midnight UTC) — could not list the 3rd OpenAlex record directly (likely Cumali Yaşar 2025, `10.46810/tdfd.1660543`, surfaced in web search below).
6. **Web Search (`google_search`, `7` queries):**
   - `"1305.3642" "Gamel" "James"`, `"10.26421/qic14.9-10-4" OR "Synthesizing Quantum Circuits for Simple Periodic Functions"`, `"simple periodic function" "Toffoli" "Gamel"`, `"monoperiodic" "Toffoli"`, `"Gamel" "James" "conjecture" "Toffoli"`, `"Dynamics, Processes and Characterization in Classical and Quantum Optics" "Gamel" "Toffoli" OR "conjecture" OR "simple periodic"`, `"1305.3642" "type A" OR "type B" OR "S11"`.
   - Result: `0` resolutions or disproofs of `1305.3642v3` L436–441.

## Near Misses Reviewed

- **`arXiv:1310.6446v2` (Gamel & James, Nov 2013):** Follow-up on compiled Shor factoring; reuses `S_3` and notes Toffoli cascade structure (`n-1` gates for a cascade), does not construct a general `N_T(S_p) ≤ n-1` circuit or refute type A `S_11`.
- **Cumali Yaşar (`DOI:10.46810/tdfd.1660543`, *Turkish J. Nature & Sci.* 14(4):121–134, Dec 30, 2025):** Quantum digital signatures using Gaussian prime numbers — unrelated to monoperiodic Toffoli synthesis.
- **Note on reversible-circuit literature:** Classic reversible synthesis papers (e.g., Maslov, Saeedi, Soeken) optimize general/arithmetic reversible functions (`mod p`, adders), not Gamel–James's *monoperiodic* `S_p` minimization over all `G_p`; web queries found no paper addressing `S_p` / `monoperiodic`.

## Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`); Gate 1 ran GitHub code/repo search clean at `06:30Z` and Gate 2 ran live `gh search repos` clean at `06:43Z`.
- OpenAlex `W2258023100` (`cited_by_count: 3`) could not list the 3rd citing item due to daily IP budget exhaustion; OpenCitations timed out (`15s`).
- Full PDF of Omar Gamel's 2014 PhD thesis was not downloaded/inspected.
- `watch/snapshots/discovered/` (`watch-r2-3`) snapshot was still from `2026-12-12T01:51Z`; X/Twitter not browsed.
