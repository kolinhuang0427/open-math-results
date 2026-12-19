# Gate 2 Novelty Receipt — `dorn-1410.5186-sm-cdist`

- **Checked UTC:** `2026-12-12T03:51:58Z–03:53:20Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving the two remaining `?` entries in Table 2 of Dorn & Krüger (`arXiv:1410.5186v3` / *AMAI* 77(3–4):251–285, 2016, `DOI:10.1007/s10472-015-9469-3`, L138, L143, L1116, Table 2 L1131 & L1141): unweighted constructive `(SM, A, C_dist)-Bribery` and `(SM, A, C_dist)-negative-Bribery` for `A ∈ {IV, DV, IV+DV}`.

## Sources & Exact Queries

1. **Camera-Ready Journal Equivalence (`arXiv:1410.5186v3`, May 18, 2016):**
   - Explicitly states: *"The final publication is available at Springer via http://dx.doi.org/10.1007/s10472-015-9469-3."* (Confirmed `C_dist` wording & Table 2 match.)
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1410.5186"`, `"s10472-015-9469-3"`, `"CP-net"`, `"C_dist"`, `"Dorn"`, `"Krüger"`, `"Mattei"`.
   - Result: **0 relevant hits** (only unrelated `2611.31145` Döcker–Dorn–Van Santvliet–Willger on `k`-DM / Exact Cover, Gauss geodesy, Collatz).
3. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1410.5186"`, `"CP-net"`, `"CP-nets"`, `"bribery"`, `"Dorn"`.
   - Result: **0 relevant hits** (`IIS-C-2110` is `2611.31145v1`).
4. **Citation Tracking (BOTH `10.1007/s10472-015-9469-3` AND MPRV 2013 `10.1007/s10472-013-9330-5`):**
   - **S2 (`10.1007/s10472-015-9469-3`): ALL 14/14 citing works fetched and screened (2015–2026)** — incl. `10.1613/jair.1.21371` (2026, Targeted Negative Campaigning), `2201.10383` (AAMAS 2022, Safe Bribery), `10.1609/aaai.v35i6.16723` (AAAI 2021), `1901.08711`, `1703.08041`, `1810.01763`, `1509.08628`, `1504.08248`, `10.1613/JAIR.5455`.
   - **S2 (`10.1007/s10472-013-9330-5`, MPRV 2013 *AMAI*): ALL 40/40 citing works fetched and screened (2013–2021)** — none resolves constructive unweighted `(SM, A, C_dist)-Bribery` or negative variant.
   - **4/4 closest arXiv citers — FULL eprints extracted & grepped** (`C_dist|1410.5186|s10472-015-9469-3|unsolved|remains open|table 2`):
     1. `1509.08628` (Dorn–Krüger–Scharpfenecker, *Destructive Bribery in CP-nets*, Sep 2015) — L355–390 inspected verbatim; strictly **destructive** (`(SM, A, C_dist)-destructive-Bribery ∈ P`, noting single-issue `C_dist` flip cost); does NOT address constructive `(SM, A, C_dist)`.
     2. `1703.08041` — 0 hits.
     3. `1901.08711` — bibliography entry only (`references.bib:246–247`).
     4. `1504.08248` (Frugal bribery) — 0 hits.
5. **Web Search (`google_search`, 8 queries across 2 batches):**
   - Covered `1410.5186` / `s10472-015-9469-3`, `C_dist`, `sequential majority`, `Dorn`–`Krüger`, `Mattei`–`Pini`–`Rossi`–`Venable`, `10.1613/jair.1.21371` (2026), `10.1016/J.TCS.2018.08.013` (Yang–Shrestha–Guo 2019, scoring-rule distance-restricted bribery), `10.1609/aaai.v35i6.16723` (AAAI 2021), and `1509.08628`.

## Near Misses Reviewed

- **Dorn, Krüger & Scharpfenecker (`arXiv:1509.08628`, Sep 2015):** Proves **destructive** unweighted `(SM, A, C_dist)-⟨negative⟩-destructive-Bribery ∈ P` (L358–367), explicitly citing Mattei et al. [Theorem 3] for computing the `C_dist` cost of flipping a single issue (useful note for `audit-2` when checking `C_dist` convention fidelity!). Does NOT address **constructive** `(SM, A, C_dist)`.
- **Zagoury, Keller, Hassidim & Hazon (*AAAI 2021* / *JAIR 86*, July 2026, `10.1613/jair.1.21371`):** Studies targeted negative campaigning on scoring rules (Plurality, Veto, Borda, range voting), NOT CP-nets / `SM` / `C_dist`.
- **Yang, Shrestha & Guo (*TCS* 760:55–71, 2019, `10.1016/J.TCS.2018.08.013`):** Distance-restricted bribery in linear-order voting, NOT CP-nets.

## Uncovered Gaps

- `gh search code` was in shared HTTP 429 cooldown (`~577s` reset at `03:44:13Z`, clears `~03:54Z`); local watch snapshots (632 files) and live `isitsolved.com` were queried.
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 lists (14/14 of `10.1007/s10472-015-9469-3` and 40/40 of `10.1007/s10472-013-9330-5`).
- Paywalled/unpublished theses (`10.65109/oego9533`, `10.65109/qemh6590`, `10.14279/DEPOSITONCE-4941`) and *JAIR 86* (2026) full PDF were not downloaded (screened via abstracts/snippets).
- X/Twitter not directly browsed.
