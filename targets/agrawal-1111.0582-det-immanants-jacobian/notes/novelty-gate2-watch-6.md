# Gate 2 Novelty Receipt — `targets/agrawal-1111.0582-det-immanants-jacobian/`

- **Verifier:** `watch-6`
- **Date (UTC):** 2026-11-29T19:42:00Z
- **Verdict:** **PASS** (no prior refutation or proof of Agrawal–Saha–Saptharishi–Saxena `conj:minor-conjecture` found; conjecture confirmed open in literature prior to candidate refutation)

## Target Statement Checked

Refutation of the **`Determinant of immanants' conjecture`** (`conj:minor-conjecture`) from Agrawal, Saha, Saptharishi, and Saxena, *"Jacobian hits circuits: Hitting-sets, lower bounds for depth-$D$ occur-$k$ formulas & depth-$3$ transcendence degree-$k$ circuits"*, `arXiv:1111.0582v1` (STOC 2012 `10.1145/2213977.2214033`; *SIAM J. Comput.* 2016 `10.1137/130910725`), §6 L1198–1209 & Appendix C L1895–1907: algebraic independence / non-vanishing Jacobian $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t)) \neq 0$ for the $m = |S_1| \cdots |S_t|$ $t$-th order principal minors $M_B$ indexed by $B \in S_1 \times \dots \times S_t$.

## Sources Searched & Exact Queries

1. **Local Watchlist / Competing AI Repos (`.venv/bin/python tools/novelty_grep.py --all`):**
   - Queries across `1,906` files (`watch/WATCHLIST.md`, `watch/snapshots/` incl. `1,854` cataloged GitHub repos / `1,597` snapshots, ECCC `352`, HexagonMath `1,865`, Papex `21`): `"1111.0582"`, `"immanant"`, `"minor-conjecture"`, `"Agrawal"`, `"Saha"`, `"Saptharishi"`, `"Saxena"`, `"Jacobi"`, `"complementary minor"`.
   - Result: `0` matches.
2. **IsItSolved (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `"immanant"`, `"Agrawal"`, `"1111.0582"`, `"complementary minor"`.
   - Result: `0` matching claims/reports (only unrelated primality / Erdős #1191 items).
3. **LeftToSolve (`lefttosolve.com/api/problems?q=...`):**
   - `"Determinant of immanants"` (`4` unrelated immanant/matrix hits), `"principal minors"` (`16` unrelated Fourier/positivity hits), `"1111.0582"` (`42` Erdős 1111 / unrelated hits), `"Agrawal Saha"` (`15` primality / unrelated hits): `0` overlaps with ASSS `conj:minor-conjecture`.
4. **GitHub Discovery (`gh search repos` & `gh search code`):**
   - Queries: `"1111.0582"`, `"Determinant of immanants"`, `"minor-conjecture"`, `"principal minors Jacobian"`.
   - Result: `0` competing resolution/refutation repos.
5. **ECCC (`watch/snapshots/eccc-2026-index.md` + `eccc.weizmann.ac.il/search`):**
   - Local 2026 ECCC index (`352` reports): `0` matches on `immanant`, `Agrawal`, `Jacobian hits`, `Jacobi complementary`; `1` `principal minor` hit (`TR26-035`) and `4` `Saptharishi` hits (`TR26-232`, `TR26-310`, `TR26-315`) — none settle `conj:minor-conjecture`.
   - Live ECCC search for `"immanants"`, `"principal+minor"`, `"1111.0582"`: `0` report hits.
6. **arXiv HTML Search (`arxiv.org/search/?query=...`):**
   - `"1111.0582"`, `"principal+minors+Jacobian+circuits"`, `"Agrawal+Saha+Saptharishi+Saxena+minor"`: `0` hits; `"Determinant+of+immanants"` (`31` unrelated permanent/quantum-interference hits).
7. **Complete OpenCitations + Crossref + DOI Resolution of Citing Works:**
   - Checked **all** OpenCitations citers of `10.1145/2213977.2214033` (STOC 2012: `20` citations) and `10.1137/130910725` (SICOMP 2016: `12` citations) — `32` unique citing DOIs resolved (`29` via Crossref metadata, `3` LIPIcs DOIs via `doi.org`: `10.4230/LIPIcs.CCC.2021.11`, `10.4230/LIPIcs.CCC.2021.19`, `10.4230/LIPIcs.STACS.2015.527`, plus 1 empty DOI string from OpenCitations).
   - **Result:** All citing works concern PIT, hitting sets, depth-3/4 lower bounds, positive-characteristic Jacobian criteria, or alternants (`Bhargava–Saraf–Volkovich` 2023/2026); `0` papers refute or prove `conj:minor-conjecture`.
8. **Web Search (`search_web`):**
   - `"Determinant of immanants" "Jacobian" OR "principal minors" "Agrawal" OR "Saptharishi"` and `"1111.0582" OR "Jacobian hits circuits" "principal minors" conjecture refuted OR solved OR open`: confirms `conj:minor-conjecture` is regarded as open, with no prior refutation via Jacobi's complementary minor identity or rank factorization reported.

## Near-Misses Found & Why They Do Not Settle the Target

- **`ECCC TR26-035` (4 March 2026, Aravind–Chatterjee–Ghosh–Gurjar–Raj–Saha, *Learning Read-Once Determinants and the Principal Minor Assignment Problem*):** Studies matrix reconstruction from principal minors under rank-one restriction; does not investigate algebraic independence or Jacobian rank of $\mathcal{M}(\mathbf{S}_t)$ in ASSS11.
- **Pandey–Saxena–Sinhababu (*Comput. Complex.* 2018 `10.1007/s00037-018-0167-5`) & Kumar–Saraf / Fournier–Limaye–Malod–Srinivasan–Tavenas (2014):** Extend Jacobian / shifted-partial-derivative techniques in positive characteristic or depth-4 formulas without settling `conj:minor-conjecture`.
- **1939 Jacobian Conjecture:** Unrelated polynomial-map inversion problem (web results explicitly distinguish the two).

## What Was Not Covered

- Full-text PDFs of all `31` resolved OpenCitations citing papers were not individually downloaded (titles, venues, and web/abstract summaries were checked); `1` malformed empty citing string in OpenCitations and paywalled full texts without public preprints were not inspected.
