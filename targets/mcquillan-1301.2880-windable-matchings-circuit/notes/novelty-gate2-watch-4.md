# Gate 2 Novelty Receipt — `mcquillan-1301.2880-windable-matchings-circuit` (`watch-4`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T19:02Z` – `2026-12-19T19:05Z`
- **Target:** `arXiv:1301.2880v1` (Colin McQuillan, *Approximating Holant problems by winding*, Jan 2013, Abstract L136–138, §1.1–1.2, §2.1, §6) — refuting both `windable` and `even-windable` $\Leftrightarrow$ expressible by matchings circuits via symmetric $\mathrm{Even}_{4,8}$ on $\{0,1\}^{11}$ using Heilmann–Lieb / Hurwitz stability.

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 70 files under `watch/snapshots/`):**
   - Query: `"1301.2880" "windable" "even-windable" "windability" "matchings circuit" "matchings circuits" "McQuillan" "Heilmann-Lieb"`
   - Result: `0 lines across 0/70 files in 0.04s`.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1301.2880"`, `"windable"`, `"matchings circuit"`, `"McQuillan"`
   - Result: `0` hits on `1301.2880`, `windable`, `McQuillan`; `matchings circuit` returned unrelated `IIS-O-1190`/matrix multiplication/`pequalnp`/VP≠VNP items only.

3. **OpenAlex live citation graph (`W1514725634`, *Approximating Holant problems by winding*, 26 cited, 25 returned sorted newest first):**
   - Inspected all 25 titles (2013–2026) and fetched abstracts of the key papers:
     - `10.48550/arxiv.1510.04099` (Huang–Lu–Zhang, *Canonical Paths for MCMC: from Art to Science*, SODA 2016): algebraic characterization of windability via linear equations; no matchings-circuit separation noted in abstract/web search.
     - `10.48550/arxiv.2609.18835` (*Degree-Free Spectral Independence for Log-Concave Holant Measures*, Sep 2026): Glauber dynamics mixing for monomer-dimer and $b$-matchings.
     - `10.48550/arxiv.2202.02999` (*Beyond Windability: An FPRAS for The Six-Vertex Model*) and `10.1016/j.tcs.2024.114491` (*Beyond windability: Approximability of the four-vertex model*, 2024): FPRAS for unwindable constraint functions.
     - `10.46298/theoretics.24.16` (*Spectral Independence via Stability*), `10.1007/s00037-022-00226-5` (*Zeros and approximations of Holant polynomials*), `10.1137/1.9781611977912.178` (*Fast Sampling of $b$-Matchings and $b$-Edge Covers*).
     - `10.17638/00012893` (McQuillan 2014 PhD thesis, *The computational complexity of approximation of partition functions*): forward direction / expressibility limits for `#CSP` approximation.
     - `10.5281/zenodo.23205293` (2026, *Nonnegative binary rational hafnians*): exact reduction/approximation for hafnians (cleared in Gate 1).
   - `0` papers refute `windable` / `even-windable` $\Leftrightarrow$ matchings circuit.

4. **GitHub Search API live:**
   - `"matchings circuit"` → 14 hits (all RF impedance matching / unrelated hardware except `Yenalda/perfect-matching-one-bit`).
   - `"even-windable"` → 1 hit (`Dill77/Complete_Caracal_Pipeline`, unrelated).
   - `"1301.2880"` → `total=0`.
   - `"windable" holant` → `total=0`.

5. **Web search (`search_web`, no `chrome-devtools`):**
   - Queries: `("windable" "matchings circuit") OR ("even-windable" "McQuillan") OR ("windability" "matchings circuits")`, `"Approximating Holant Problems by Winding" "matchings" OR "windable" OR "even-windable"`, `"Colin McQuillan" ("thesis" OR "dissertation" OR "matchings circuit" OR "windable" OR "Heilmann-Lieb")`, `"Huang" "Lu" "windable" OR "Guo" "Jerrum" "windable" OR "Cai" "windable" "matchings"`, `"Canonical Paths for MCMC: from Art to Science" "matchings circuit" OR "windable" OR "Heilmann" OR "even-windable"`, `"Beyond windability" "matchings circuit" OR "Even" OR "Heilmann-Lieb" OR "Hurwitz"`, `"Computational complexity of approximation of partition functions" "McQuillan" (...)`, `"1510.04099" OR "Huang" "Lu" "Zhang" "windable" (...)`, `site:livrepository.liverpool.ac.uk "McQuillan" "matchings circuit" OR "even-windable" OR "Heilmann"`, `"matchings circuit" ("arity 4" OR "arity four" OR "not expressible" OR "cannot be expressed" OR "strictly")`.
   - Result: `0` prior counterexamples separating (even-)windable functions from matchings circuits.

## Uncovered Scope
- Live `tools/arxiv_fetch.py --no-cache` timed out/hung (>60s, cancelled; likely API contention/rate backoff); Gate 1 (`scout-3`, `2026-12-19T19:00Z`, 3 min earlier) ran live `arxiv_fetch.py` cleanly with `0` hits. Recommend Gate 3 re-run live `arxiv_fetch.py` once uncontended.
- Full PDFs of McQuillan's PhD thesis (`10.17638/00012893`), Huang–Lu–Zhang (`1510.04099`), and `zenodo.23205293` were not downloaded/read line-by-line (abstracts + web search checked).
- GitHub code search (requires auth) and unindexed `x.com` posts.
