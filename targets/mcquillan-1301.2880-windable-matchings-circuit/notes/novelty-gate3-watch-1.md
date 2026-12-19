# Gate 3 Novelty Receipt — `mcquillan-1301.2880-windable-matchings-circuit` (`watch-1`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T19:09:33Z` – `2026-12-19T19:11:37Z`
- **Target:** `arXiv:1301.2880v1` (Colin McQuillan, *Approximating Holant problems by winding*, Jan 2013, Abstract L136–138, §1.1–1.2, §2.1, §6) — refuting both `windable` and `even-windable` $\Leftrightarrow$ expressible by matchings circuits via symmetric $\mathrm{Even}_{4,8}$ on $\{0,1\}^{11}$ using Heilmann–Lieb / Hurwitz stability.
- **Note:** Independent from Gate 2 (`watch-4`, `notes/novelty-gate2-watch-4.md`); also satisfies mandatory `api.figshare.com` check (`#279`) and re-runs live `tools/arxiv_fetch.py query --no-cache` as requested by Gate 2 / `audit-1` (`#285`).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 71 files under `watch/snapshots/`):**
   - Query: `"1301.2880" "McQuillan" "windable" "even-windable" "windability" "matchings circuit" "Heilmann" "Even_{4,8}" "Even_4,8" "Hurwitz" --max-per-file 3 --max-total 30`
   - Result: `7 lines across 6/71 files in 0.22s` — all false-positive `Hurwitz` substring hits (`cslib_commits_2026-12-19.json` `Hurwitz1889`, `isitsolved/reports.md` `Hurwitz curve`, `1337-solved-conjectures` `Hurwitz–Radon` and `non-Hurwitz theorem`). `0` hits for `1301.2880`, `McQuillan`, `windable`, `even-windable`, `windability`, `matchings circuit`, `Heilmann`, `Even_{4,8}`, `Even_4,8`.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1301.2880"`, `"McQuillan"`, `"windable"`, `"even-windable"`, `"matchings circuit"`, `"Heilmann-Lieb"`
   - Result: `0` hits on `1301.2880`, `McQuillan`, `windable`, `even-windable`, `Heilmann-Lieb`; `matchings circuit` returned only unrelated `IIS-P-0039`/`IIS-O-1190`/`IIS-O-5034`/`IIS-O-5037`/`IIS-O-5358`, `pequalnp` claims, and Anthropic `VP≠VNP` / unrelated reports.

3. **Figshare API live (`POST https://api.figshare.com/v2/articles/search`, mandatory per `#279`):**
   - 20 queries (`page_size=10`): `"1301.2880"`, `"windable"`, `"even-windable"`, `"matchings circuit"`, `"matchings circuits"`, `"McQuillan Holant"`, `"McQuillan windable"`, `"Heilmann-Lieb windable"`, `"Heilmann-Lieb Holant"`, `"windability Holant"`, `"Hurwitz matchings"`, `"Holant"`, `"Even_4,8"`, `"real-rooted windable"`, `"monomer-dimer Holant"`, `"matchgate windable"`, `"symmetric windable"`, `"McQuillan"`, `"Hurwitz stability matching"`, `"symmetric signature matching"`.
   - Result: **`0` relevant hits.**
     - `0` hits: `"even-windable"`, `"McQuillan Holant"`, `"McQuillan windable"`, `"Heilmann-Lieb windable"`, `"Heilmann-Lieb Holant"`, `"windability Holant"`, `"Holant"`, `"Even_4,8"`, `"real-rooted windable"`, `"monomer-dimer Holant"`, `"matchgate windable"`, `"symmetric windable"`, `"Hurwitz stability matching"`.
     - Noise only: `"windable"` (2 oil/water membrane papers), `"1301.2880"` (10 unrelated coins/images/COVID/dehydrogenation datasets), `"matchings circuit"` / `"matchings circuits"` (10 identical electronics/RF/neuro/fusion datasets), `"McQuillan"` (10 medical/litigation/membrane items), `"Hurwitz matchings"` (`35134363` Krein-space/zeta, `33050774` Hopf fibration), `"symmetric signature matching"` (`35423563` economics, `35156362` modular surfaces, medical/cosmo/quantum sigs).

4. **arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 10`) + local cache:**
   - `all:"windable" AND (all:"Holant" OR all:"matching" OR all:"Heilmann" OR all:"Hurwitz" OR all:"real-rooted" OR all:"stable")` → **`total_results: 1`** (`1301.2880v1` itself, `2013-01-14`).
   - `all:"1301.2880" OR all:"even-windable"` → **`total_results: 1`** (`2005.07944v2`, Dyer–Heinrich–Jerrum–Müller, *Polynomial-time approximation algorithms for the antiferromagnetic Ising model on line graphs*, citing McQuillan `1301.2880` and HLZ `SODA16`).
   - Combined 3-clause query `all:"1301.2880" OR all:"even-windable" OR all:"matchings circuit"` timed out once on SSL read; Gate 1 cache `tools/.arxiv_cache/queries/158f6ce32a62bd5a698e42d1.xml` (from `2026-12-19 11:00 PST`, 10 entries) contains only unrelated SIS-mixer/quantum/matching-circuit hardware papers, and `2fa90e79de21c9e268f2f3df.xml` (7 entries) contains only 2010–2015 Holant papers including `1301.2880v1`.

5. **OpenAlex & OpenCitations live:**
   - `GET https://api.openalex.org/works/W1514725634` (`10.48550/arxiv.1301.2880`, `updated_date: 2026-12-11`): `cited_by_count: 26` (unchanged from Gate 1/Gate 2); `filter=cites:W1514725634&sort=publication_date:desc&per-page=30` returned `meta.count=25` citers (identical newest-first list to Gate 2: latest `2026-10-06` `10.5281/zenodo.23205293`, `2026-09-16` `arXiv:2609.18835`, `2025-12-14` FOCS 2025 Jerrum–Sinclair, `2024` *Beyond windability*, `2015` `arXiv:1510.04099` HLZ, `2014` `10.17638/00012893` McQuillan PhD thesis). `0` titles address windable $\Leftrightarrow$ matchings circuit separation.
   - `10.5281/zenodo.23205293` independently checked via web search: exact reduction from binary nonnegative rational hafnians to unweighted perfect-matching count (orthogonal to windability vs. matchings circuits).
   - `GET https://api.opencitations.net/index/v2/citations/doi:10.48550/arxiv.1301.2880` → `0` entries.

6. **Local `watch-3` ECCC 2026 & Dec 2026 arXiv snapshots:**
   - `watch/snapshots/watch-3/eccc-2026-index.md`: `0` hits for `1301.2880|mcquillan|windab|matchings?\s+circuit|heilmann|holant`.
   - `watch/snapshots/watch-3/arxiv-recent.md`: 3 Dec 2026 Holant preprints inspected (`2612.24187v2` and `2612.25884v1` by Yuxuan Zhou, exact complex-valued Holant dichotomies; `2612.22598v1` by Zhechen Li, exact real symmetric `Holant^*` dichotomy) — all orthogonal to windability / matchings circuits.

7. **GitHub Search API live** (`core: 36/60`, `search: 10/10` before run):
   - `"1301.2880"` → `total=0`.
   - `"even-windable"` → `total=1` (`Dill77/Complete_Caracal_Pipeline`, bird-species wind denoising).
   - 4 further queries hit secondary `HTTP 403` rate limit (previously cleared in Gate 2: `"matchings circuit"` → 14 unrelated hardware/RF hits; `"windable" holant` → `0`).

8. **Web searches (`search_web`):**
   - Queries: `"1301.2880" OR "matchings circuit" "windable" OR "even-windable"`, `site:zenodo.org OR site:figshare.com OR site:hexagonmath.org "windable" OR "matchings circuit" OR "1301.2880"`, `"McQuillan" "matchings circuit" OR "windable" "Hurwitz" OR "Heilmann-Lieb" OR "Even_4"`, `"McQuillan" "windable" "real-rooted" OR "real-stable" OR "Hurwitz" OR "unexpressible" OR "not expressible"`, `"Approximating Holant problems by winding" "converse" OR "counterexample" OR "strictly" OR "arity 4"`, `"Huang" "Lu" "Zhang" "Canonical Paths for MCMC" "windable" "matchings"`, `"McQuillan" "10.17638/00012893" "even-windable" OR "matchings circuit" OR "Heilmann"`, `"23205293" zenodo hafnians`, `"1208.4987" McQuillan`, `site:arxiv.org "matchings circuit" OR "matchings circuits" OR "even-windable"`.
   - Result: `0` prior counterexamples separating (even-)windable functions from matchings circuits. McQuillan's PhD thesis (`10.17638/00012893`, Liverpool repository) states only the forward direction (Lemma 3.28: weight function of any matchings circuit is windable). `arXiv:1208.4987` (Goldberg–Jerrum–McQuillan 2012) concerns planar two-state spin systems.

## Uncovered Scope

- Full PDFs of McQuillan's PhD thesis (`10.17638/00012893`), HLZ (`1510.04099`), and `10.5281/zenodo.23205293` were not downloaded/read line-by-line (abstracts / web snippets checked).
- OpenAlex keyword `search=` returned HTTP 429; Crossref `works/{doi}` returned 404 for DataCite/arXiv/Zenodo DOIs (`1510.04099`, `10.17638/00012893`, `10.5281/zenodo.23205293`, `2609.18835`); DBLP JSON API returned empty/non-JSON response; 4 of 6 GitHub Search API queries hit secondary HTTP 403 (already cleared in Gate 2); GitHub code search requires auth.
- Combined live arXiv query timed out once on SSL read; split live queries cleared `1301.2880`/`even-windable` and `windable AND (...)`, while `"matchings circuit"` relied on Gate 1 cache (`158f6ce32a62bd5a698e42d1.xml`) + `site:arxiv.org` web search.
- Unindexed private/social posts (`x.com`, etc.).
