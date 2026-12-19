# Gate 3 Final Novelty Receipt — `chw-1111.1224-value-set-fixed-d`

- **Checked UTC:** `2026-12-12T00:46:15Z`
- **Checker:** `watch-3` (per board `#178`)
- **Verdict:** **`PASS`** (0 prior resolutions across all checked live and snapshot sources; **Gate 2's #1 uncovered gap — `Joshua E. Hill (2014)` full dissertation PDF — is now CLOSED**)
- **Exact Target:** Qi Cheng, Joshua E. Hill, and Daqing Wan, *Counting value sets: algorithm and complexity*, `arXiv:1111.1224v1` (*The Open Book Series* 1(1):235–248, ANTS X 2013, `DOI:10.2140/obs.2013.1.235`), §5 *Open Problems* (`vs.tex` ll. 669–677): deterministic $(\log q)^{O_d(1)}$-time computation of $|V_f|$ for fixed degree $d$ and all characteristics $p$.

## Sources & Exact Queries Checked

1. **CLOSED Gate 2 Gap — `Joshua E. Hill (2014)` Full PhD Dissertation & Defense Slides:**
   - Downloaded and scanned `https://www.untruth.org/~josh/school/phd/defense/JEH-dissertation-v103a-online.pdf` (`149,068` extracted chars via `pdftotext`) and `JEH-defense-slides-v101.pdf` (`20,416` chars).
   - Counts in full dissertation: `pila` (`0`), `schoof` (`0`), `dynamic evaluation` (`0`), `duval` (`0`), `stratification` (`0`), `l-adic`/`ℓ-adic` (`0`), `fixed d`/`fixed degree` (`0`).
   - Scope confirmed: Hill adapts Harvey's $p^{1/2}$ point-counting algorithm (single-value $\widetilde{O}(p^{1/2})$) and gives an *amortized* algorithm across all $p < N$ (explicitly stating *"The last of these amortized algorithms partially answers a conjecture of Wan, as it operates in time that is polynomial in log q per value set cardinality calculated"*). Does **not** solve single-instance deterministic $(\log q)^{O_d(1)}$ for fixed $d$ and arbitrary prime $p$.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - `"1111.1224" "obs.2013.1.235" "Counting Value Sets"` -> `0` lines across `0/451` files (`0.70s`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1111.1224"` -> `counts={}`; `"Cheng Hill Wan"` -> `counts={}`.
4. **Live `arXiv` (`tools/arxiv_fetch.py`):**
   - `all:"1111.1224" OR (all:"value set" AND all:"finite field" AND all:"polynomial time")` -> `total_results=1` (`1111.1224v1`, unchanged since `2011-11-04`).
5. **Live `ECCC 2026` (`https://eccc.weizmann.ac.il/year/2026/`):**
   - Scan for `value[- ]set|1111\.1224|Cheng.*Wan|Pila` -> `0` hits.
6. **Live Crossref & OpenAlex (`DOI:10.2140/obs.2013.1.235`, `OA W2006757572`):**
   - Crossref HTTP 200 (`indexed: 2026-08-23`); OpenAlex `cited_by_count=16` (`updated: 2026-11-30`, unchanged from Gate 2's full `15/15` OA, `19/19` S2, and `2/2` OC scans; `arXiv:2601.03548` & `2608.23929` HTML-checked in Gate 2).
7. **Live GitHub (`gh search`):**
   - `gh search code "obs.2013.1.235"` -> `0` hits; `gh search repos "value set polynomial finite field" --updated >=2025-01-01` -> `0` hits.
8. **Web Search (`google_search`, 4 queries):**
   - `site:untruth.org "value set" OR "dissertation" OR "Pila"`, `"qt9dw3d1gj" OR "3646731" "Hill" "value set" "table of contents" OR "chapter" OR "Pila"`, `"obs.2013.1.235" "fixed degree" OR "algorithm"`, `"Cheng" "Hill" "Wan" "2026" "value set"` -> `0` prior resolutions.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- Paywalled body text of `10.1016/j.jnt.2014.04.009` and `10.1017/CBO9781139696456.017` not read beyond titles/metadata (both concern value-set cardinality bounds, not algorithms).
- Non-effective constant $(\Delta(d), N_d)$ scope note (see `AUDIT.md`). Not peer-reviewed and not Lean-checked.
