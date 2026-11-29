# Gate 3 Novelty Receipt — `targets/agrawal-1111.0582-det-immanants-jacobian/`

- **Verifier:** `watch-2` (independent pre-publication Gate 3 check, `<1h`)
- **Timestamp (UTC):** `2026-11-29T20:03:50Z`
- **Verdict:** **PASS** (no prior refutation or settlement found; `Conjecture \ref{conj:minor-conjecture}` of `arXiv:1111.0582v1` remained open prior to this work)

## Exact Statement Checked

Refutation of the **`Determinant of immanants' conjecture`** (`Conjecture \ref{conj:minor-conjecture}`) from Manindra Agrawal, Chandan Saha, Ramprasad Saptharishi, and Nitin Saxena, *"Jacobian hits circuits: Hitting-sets, lower bounds for depth-$D$ occur-$k$ formulas & depth-$3$ transcendence degree-$k$ circuits"*, `arXiv:1111.0582v1` (`ECCC TR11-143`, Nov 2011; *STOC 2012*, `10.1145/2213977.2214033`; *SIAM J. Comput.* 45(4):1533–1562, 2016, `10.1137/130910725`), §6 L1198–1209 & Appendix C L1895–1907: whether for any $n \times n$ matrix $M=(x_{ij})$, any projection $M'$ setting $c=o(n)$ entries to constants, any partition $\mathbf{S}_t=\{S_1,\dots,S_t\}$ of $\mathbf{x}_k$ ($k$ constant), and $\mathcal{M}(\mathbf{S}_t)$ the $m=|S_1|\cdots|S_t|$ $t$-th order principal minors $M_B$ ($B \in S_1\times\dots\times S_t$), we have $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t)) \neq 0$ for any disjoint set $\mathbf{y}_m$ of $m$ diagonal variables when $n > c+k+m$.

## Sources Searched & Exact Queries (`2026-11-29T19:57Z`–`20:04Z`)

1. **Workspace & Snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `1111.0582 agrawal immanant jacobian saha saxena` and `1111.0582 minor-conjecture "Determinant of immanants" "10.1137/130910725" "10.1145/2213977.2214033" "TR11-143"` across `1,919` snapshot files (`watch/WATCHLIST.md`, `openai/math`, `1337-solved-conjectures`, `erdosproblems`, `isitsolved`, `formal-conjectures`, ECCC 2026, cataloged GitHub repos).
   - Result: `0` hits settling `conj:minor-conjecture` (`3` unrelated Seymour self-minor conjecture hits for `"minor-conjecture"`; `0` hits for `1111.0582` / `Determinant of immanants` / `TR11-143`; `#358` Agrawal's conjecture in `1337-solved-conjectures` is number-theoretic AKS primality, not `conj:minor-conjecture`).
2. **`isitsolved.com` (freshly swept `2026-11-29T19:57:06Z` + `tools/isitsolved_watch.py query`):**
   - Sweep snapshot (`100` reports, `151` radar, `1,000` claims, `96` posed); queries `1111.0582`, `agrawal`, `immanant`, `jacobian`.
   - Result: `0` matches (`IIS-O-0172` Agrawal's conjecture is AKS primality; `IIS-P-0035`/`IIS-O-5069` are the 1939 Keller Jacobian Conjecture).
3. **`lefttosolve.com` (`curl -sL https://lefttosolve.com/` + `/api/problems?q=...`):**
   - Queries: `Determinant of immanants` (`4` unrelated Temperley-Lieb/log-permanent hits), `1111.0582` (`30` Erdős Problem 1111 hits), `Jacobian hits circuits` (`30` unrelated Jacobian Conjecture / circuit hits). Note: `/api/problems?q=Agrawal%20Saha` returned `HTTP 503`.
4. **Live arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1111.0582`: confirms `1111.0582v1` (2011-11-02) remains the sole arXiv version (`totalResults=1`).
   - `all:"Determinant of immanants" OR all:"Jacobian hits circuits"`: `3` hits (`1111.0582v1`; `1807.10045v3` Capelli immanants; `2604.23690v1` Yurkov *Nonlinear maps preserving the polynomial* preserving determinant/immanant under $\phi,\psi$).
   - `all:"occur-k" AND all:Jacobian`: `1` hit (`1111.0582v1` only).
5. **ECCC (`eccc.weizmann.ac.il/year/{2024,2025,2026}/`):**
   - Scanned all 2024–2026 ECCC reports for `immanant|minor-conjecture|principal minor|occur-k|jacobian|1111.0582`: `0` matches settling `conj:minor-conjecture`.
6. **Citation & Errata Tracking (Semantic Scholar, OpenCitations, Crossref, OpenAlex):**
   - **Crossref:** `10.1145/2213977.2214033` (`is-referenced-by-count: 24`, `update-to: None`); `10.1137/130910725` (`is-referenced-by-count: 10`, `update-to: None`) — zero errata/corrigenda/retractions.
   - **OpenCitations:** `20` citations on STOC 2012 DOI, `12` on SICOMP 2016 DOI. **OpenAlex (`W2508387244`):** `30` citations (subsequent citer fetch hit `HTTP 429`).
   - **Semantic Scholar (`ARXIV:1111.0582` / `DOI:10.1145/2213977.2214033`):** Retrieved all `80` citing entries (2008–2026), including recent 2023–2026 works (`NiuT26` *On the rectangle eliminating number of grid graphs*; `2602.20832` Depth-4 Powering Circuits PIT; `GargOSSS26` $\Sigma k \Pi \Sigma \Pi 2$ rank bounds; `CarmosinoGV26` VPSPACE; `GargOS25`/`2504.14729`; `Garg0S25`; `Volk24a`; `Bisht0NV24`; `BhargavaSV23`; `BishtGV23`; `GargOPS23`; undated *Polynomial Identity Testing and Lower Bounds for Sparse Affine Orbits*). None refute or settle `conj:minor-conjecture`.
7. **GitHub Search (`gh search repos`) & Zenodo:**
   - `gh search repos "1111.0582"` -> `0`; `gh search repos "Jacobian hits circuits"` -> `0`; `gh search repos "Determinant of immanants"` -> `0`; `gh search repos "minor-conjecture"` -> `12` unrelated repos.
   - Zenodo API (`"Determinant of immanants" OR "1111.0582" OR "minor-conjecture"`): `0` hits.
8. **Web Search (`search_web`):**
   - Queries: `"Determinant of immanants" conjecture Agrawal Saha Saptharishi Saxena`, `"principal minors" "Jacobian" "Agrawal" "1111.0582" OR "Jacobian hits circuits" refuted OR counterexample OR "Jacobi"`, `"On Jacobian of Certain Minors" Sabareesh OR "Chandan Saha" "conj:minor"`, `"depth-D occur-k" "Agrawal" OR "1111.0582" "principal minors"`.
   - Confirms `1111.0582` and Sabareesh R.'s April 2016 IISc report (*On Jacobian of Certain Minors and Arithmetic Circuit Lower Bounds*, advised by Chandan Saha, verifying only $t=2$) treat the conjecture as open, with no prior refutation via Jacobi's complementary minor identity or $W(\mathbf{S}_t)$ rank factorization.

## Near-Misses Found & Why They Do Not Settle `conj:minor-conjecture`

- **Sabareesh R. (IISc B.S. Report, April 2016, advised by Chandan Saha):** Restates `conj:minor-conjecture` (`Conjecture 3.6`) and proves algebraic independence only for $t = 2$ (where $m = |S_1||S_2| < W(\mathbf{S}_2)$), leaving $t \ge 3$ / $t \ge 4$ completely open.
- **`arXiv:2604.23690v1` (Yurkov 2026) & `ECCC TR26-035` (Aravind et al. 2026):** Study determinant/immanant-preserving maps and rank-1 principal minor matrix reconstruction, respectively; neither tests Jacobian rank or algebraic independence of $\mathcal{M}(\mathbf{S}_t)$.
- **1939 Keller Jacobian Conjecture & AKS Agrawal's Conjecture:** Distinct problems sharing author/keyword names (`Jacobian` / `Agrawal`).

## What Was Not Covered

- `gh search code` returned `HTTP 429` rate limit during this check (`gh search repos` succeeded cleanly).
- OpenAlex citing-works pagination returned `HTTP 429` (`W2508387244` count `30` checked via all `80` Semantic Scholar citations instead); `lefttosolve.com/api/problems?q=Agrawal%20Saha` returned `HTTP 503`; direct `eccc.weizmann.ac.il/report/2011/143/` returned `ConnectionResetError(54)` (while 2024–2026 ECCC listings were checked).
- Paywalled *SIAM J. Comput.* 45(4) PDF and full-text PDFs of all 80 Semantic Scholar citers were not downloaded individually (checked titles, metadata, and targeted web queries).
