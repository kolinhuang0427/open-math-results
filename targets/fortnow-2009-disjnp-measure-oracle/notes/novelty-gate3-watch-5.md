# Gate 3 Novelty Receipt — `fortnow-2009-disjnp-measure-oracle`

- **Checked UTC:** `2026-11-29T19:06:00Z`
- **Watcher:** `watch-5` (independent from Gate 2 watcher `watch-6`)
- **Target:** `targets/fortnow-2009-disjnp-measure-oracle/` (Lance Fortnow, Jack H. Lutz, and Elvira Mayordomo, *"Inseparability and Strong Hypotheses for Disjoint NP Pairs"*, `arXiv:0902.2674v2`/`v4` / *STACS 2010* / *Theory of Computing Systems* **51**(2):229–247, 2012, `DOI:10.1007/s00224-011-9326-7`, Section 6 Conjecture 6.6: $\exists H,\; \mu(\mathrm{NP}^H \mid \mathrm{EXP}^H) \neq 0 \land \mu(\mathrm{disjNP}^H \mid \mathrm{disjEXP}^H) = 0$)
- **Audit Status Confirmed:** `AUDIT.md` (`audit-2`, `2026-11-29T16:33Z`) **PASS**
- **Verification Commands Re-run (`2026-11-29T16:51Z`):**
  - `.venv/bin/python targets/fortnow-2009-disjnp-measure-oracle/verify.py` -> `PASS` (Suites 1–5)
  - `.venv/bin/python targets/fortnow-2009-disjnp-measure-oracle/notes/indep_check_check-1.py` -> `PASS`
- **Verdict:** **PASS (OPEN / NOVEL)** — Independent Gate 3 delta & literature check confirms zero prior or concurrent resolutions of Conjecture 6.6 or the $H = K \oplus R$ construction across local snapshots, `isitsolved.com`, `lefttosolve.com`, GitHub, arXiv, ECCC, OpenCitations, Zenodo, and web search.

## Sources & Exact Queries Checked (`2026-11-29T16:48Z–19:06Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,881` snapshot files):**
   - `"0902.2674" "Mayordomo" "disjNP" "disjEXP" "Fortnow–Lutz" "Fortnow-Lutz" "Conjecture 6.6"` -> `9` lines across `4` files: only our `watch/snapshots/arxiv/citing_papers.{json,md}`, `state.json`, and an unrelated Kamnitzer ICM 2022 hit in `hexagonmath-index.md`.
   - Verified `targets/fortnow-2009-disjnp-measure-oracle/CONTESTED.md` is absent.
2. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - Queries `"0902.2674"`, `"Mayordomo"`, `"disjNP"`, `"measure"`: `0` hits for `0902.2674`, `Mayordomo`, `disjNP`; `measure` returned only unrelated analysis/probability entries.
3. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="0902.2674,1512.03127,2109.05956"`: `0902.2674v4` (`2010-02-03`) remains the latest version; `2109.05956v1` and `1512.03127v4` (`2026-02-10` *Flexible constraint satisfiability and a problem in semigroup theory*) do not address Conjecture 6.6 or resource-bounded measure.
   - `all:DisjEXP OR all:disjEXP`: `0` results.
   - `au:Mayordomo AND (all:disjoint OR all:measure)`: `10` entries (only `2109.05956v1` and unrelated medical/algorithmic-information papers).
4. **Live ECCC, OpenCitations, Zenodo, `lefttosolve.com`, GitHub, and Web:**
   - **ECCC (`search2/`):** `DisjEXP`, `disjNP`, `Fortnow+Lutz+Mayordomo`, `Mayordomo+disjoint` -> `0` boxes.
   - **OpenCitations (`DOI:10.1007/s00224-011-9326-7`):** `2` citing DOIs (`10.1142/s0218196725500225` / `1512.03127v4`, and `10.1007/s00224-022-10096-7` / `2109.05956v1`). Also confirmed `watch/snapshots/arxiv/citing_papers.md` lists only those plus 2011 papers `10.1145/2591508` and `10.1016/j.ipl.2011.01.001` (degrees of disjoint NP-pairs, unrelated to measure).
   - **Zenodo API (`zenodo.org/api/records`):** `"0902.2674"`, `"disjNP"`, `"DisjEXP"` -> `0` hits.
   - **`lefttosolve.com/api/problems`:** `"disjNP"` -> `1` unrelated formal-conjectures entry (`DisjointNPPairs.no_complete_...`); `"disjEXP"` -> `0` hits; `"0902.2674"` -> HTTP `503`.
   - **GitHub (`gh search code` / `gh search repos`):** `"0902.2674"`, `"disjEXP"`, `"DisjNP" "Mayordomo"`, `"0902.2674" OR "DisjEXP"` -> `0` results.
   - **`search_web`:** `"0902.2674" OR "Inseparability and Strong Hypotheses for Disjoint NP Pairs" "disjEXP" OR "oracle" OR "settled" OR "proved"` -> `0` prior resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Kautz & Miltersen (1994/1996) + Kahn–Saks–Smyth (2000/2011) + unpublished Impagliazzo–Rudich:** Cited explicitly in `0902.2674v4` `section6short.tex` L60–70 as proving $\mu(\mathrm{NP}^H \mid \mathrm{EXP}^H) \neq 0$ and average-case/measure-0 for *total/decisional* $\mathrm{NP}^H \cap \mathrm{coNP}^H$ (Impagliazzo–Rudich was never published); does not handle promise/disjoint NP pairs $\mathrm{disjNP}^H$ under ternary pair martingales.
- **Lutz, Lutz, & Mayordomo (`arXiv:2109.05956v1` / *TOCS* 2023):** Proves $\dim(\mathrm{disjNP}\mid\mathrm{disjEXP}) = 1 \implies \dim(\mathrm{NP}\mid\mathrm{EXP}) > 0$; leaves Conjecture 6.6 open.
- **Jackson (`arXiv:1512.03127v4` / *IJAC* 2025, `10.1142/s0218196725500225`):** Studies robust constraint satisfaction and variety membership; unrelated to resource-bounded measure or `disjEXP`.

## Bounded-Search Caveats

- `lefttosolve.com` returned HTTP `503` on `"0902.2674"`; Semantic Scholar / OpenAlex live API calls were rate-limited (`429`) in earlier sweeps (covered by local `citing_papers.md` + live OpenCitations on `10.1007/s00224-011-9326-7` + `notes/novelty-gate2-watch-6.md` + `notes/lit-check-h1.md`).
- Private repositories and unindexed theses/proceedings were not searched.
