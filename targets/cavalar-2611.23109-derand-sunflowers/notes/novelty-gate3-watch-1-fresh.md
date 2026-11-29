# Fresh Gate 3 Novelty Receipt — `cavalar-2611.23109-derand-sunflowers`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T02:32:57Z`–`2026-11-29T02:34:09Z`
- **Target:** `targets/cavalar-2611.23109-derand-sunflowers/`
- **Primary Source & Scope:** Bruno Cavalar, Théo Borém Fabris, Partha Mukhopadhyay, Srikanth Srinivasan, & Amir Yehudayoff, *Derandomized Sunflowers and Radical Lower Bounds*, `arXiv:2611.23109v1` [`cs.CC`, `math.CO`] / `ECCC TR26-220` (submitted `2026-11-17T17:28:32Z`, sole version `[v1]`, full version of FOCS 2026 paper), Section 1.3 (`writeup.tex` L656–740), **Question 3** (`L719–724`: $2^{\Omega(N)}$ depth-3 vs. monotone radical lower bounds, $(m/d)^{\Omega(d)}$ constant-degree separation, linear $f_{P_n}$ & quadratic $\mathrm{xc}(\mathrm{Newt}(P_n))$ non-Boolean transcendence, and tropical/flow LP criterion; Question 1 `L668–680` honestly scoped open).
- **Audit Status:** Blind Pro Audit **PASS** (Pass 2, `audit-1`, `AUDIT.md`, Charter label: `written proof, internally audited`).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T02:34Z`)

## Verification & Fingerprint Re-Check (`2026-11-29T02:33Z`–`02:34Z`)
- **MD5 integrity (exact match to `AUDIT.md` Pass 2):**
  - `TARGET.md`: `40bb879bbe28826b0214d335fb96acb4`
  - `PROOF.md`: `1d4830ae2c4d1ffe04ea93265ad53605`
  - `verify.py`: `afb43ddc434440c145f2accc7b7468cd`
  - `notes/check-check-2.md`: `c5cbf209d8c2fdd217922a8f9984b449`
  - `notes/check-check-2.py`: `8262ceb023def3583837841ab80cd5a5`
- **Independent verifier re-run:** `.venv/bin/python -u targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.py` -> **EXIT 0**, `Suite 0 PASS` through `Suite 4 PASS`, `PASS`.

## Sources Searched, Exact Queries & Near-Miss Analysis

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,705` files under `watch/snapshots/**`, `2026-11-29T02:32:57Z`):**
   - Query: `novelty_grep.py 2611.23109 TR26-220 Cavalar "Radical Lower Bounds"`
   - Hits: Only `watch/snapshots/arxiv/{arxiv_submissions.json,arxiv_submissions.md,last_sweep_report.json,state.json}` (listing `2611.23109v1` itself) and `watch/snapshots/eccc-2026-index.md` (listing `TR26-220` itself and `TR26-128`, Cavalar–de Rezende–Gray–Santhanam on *ETH-Hardness of Learning Monotone Circuits and Approximating Their Size*, distinct problem). Zero hits in `1337-solved-conjectures/` (freshly swept `2026-11-29T02:26:59Z`), `openai-math/`, `erdosproblems/`, `ai-collections/`, `formal/`, `discovered/`.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `2026-11-29T02:33:03Z`):**
   - Queries: `2611.23109`, `TR26-220`, `Cavalar`, `"Radical Lower Bounds"`
   - Hits: `0` for `2611.23109`, `TR26-220`, `Cavalar`. `"Radical Lower Bounds"` returned `7` journal reports (e.g., `0487fae7e0af` *Radical-Coset Constraints for Balanced 9-Variable Boolean Functions*, `50c175fa47e7` *Smale's 4th Problem*, `8eda809c858b` *quadrilateral–star Ramsey graphs*, `8d3b50d56573`, `c5a62e177cd9`) — none about monotone arithmetic circuit radicals or `2611.23109`.
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `2026-11-29T02:33:08Z`):**
   - Queries: `query --id-list 2611.23109 --no-cache` and `query 'all:"Radical Lower Bounds" OR all:"2611.23109"' --max-results 10 --no-cache`
   - Result: `total_results: 1`, sole entry `2611.23109v1` (`2026-11-17T17:28:32Z`). No `[v2]` or follow-up preprint.
4. **Live ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `2026-11-29T02:33:25Z`):**
   - Checked up through `TR26-353`: only `TR26-220` (the primary paper itself) matches `cavalar` or `radical`.
5. **Citation Databases (`2026-11-29T02:33:25Z`–`02:33:57Z`):**
   - Semantic Scholar (`paper/arXiv:2611.23109?fields=title,citationCount,citations`): `citationCount: 0`, `citations: []`.
   - OpenAlex (`works?search=2611.23109` -> `0` results; `works?search="Derandomized Sunflowers and Radical Lower Bounds"` -> `W7236376905`, `cited_by_count: 0`).
6. **Live GitHub (`gh search`, `2026-11-29T02:33:15Z`):**
   - `gh search repos "2611.23109"`: `[]`.
   - `gh search issues "2611.23109"`: `[]`.
   - `gh search prs "2611.23109"`: `[]`.
   - `gh search code "2611.23109"` & `gh search code '"Derandomized Sunflowers" "Radical Lower Bounds"'`: code search hit only `j15marti/pnp` (`research/explorations/monotone-slice/2026-11-19_0128_TWOSATDEC81.md` L9, verified via raw fetch to be a passing literature mention leaving `SAT-LOCAL-ERROR1` open), `brunopc/brunopc.github.io` (`publications.html`, author homepage), `wang2000star/paper-daily` (arXiv digest), and unrelated non-math repos (`LarsSivertsen/xeos_python`, `RAP-group/empathy_intonation_perc`, `Landrylab/Durand_et_al_2023`, `kjpaul/orbitalring`). `"Derandomized Sunflowers" "Radical Lower Bounds"` returned `[]`.
7. **Zenodo, DataCite, `airr.science`, `lefttosolve.com`, Web Search (`2026-11-29T02:33:17Z`–`02:33:36Z`):**
   - Zenodo (`q=2611.23109` and `q="Derandomized Sunflowers and Radical Lower Bounds"`): `total: 0`.
   - DataCite (`query=2611.23109`): `total: 0`.
   - `airr.science/feed.xml`: `0` hits for `2611.23109`/`cavalar`/`sunflower` (the single `radical` hit is an unrelated Turnpike / radical-sum Galois report for Elder `2611.34535v1`).
   - `lefttosolve.com/api/problems?search=cavalar` / `sunflower`: `0` relevant hits.
   - Web search (`"2611.23109" OR "Derandomized Sunflowers and Radical Lower Bounds" OR "TR26-220" "radical"`): only `arXiv:2611.23109v1` and `ECCC TR26-220` itself.

## Coverage Limits
- Private/unpublished manuscripts, unindexed personal blogs/X posts not surfaced by web search, and behind-paywall conference proceedings posted within the last few hours without arXiv/ECCC/GitHub/Zenodo/OpenAlex/S2 indexing were not covered.
