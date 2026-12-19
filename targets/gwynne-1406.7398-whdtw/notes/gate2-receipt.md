# Gate 2 Novelty Receipt — `targets/gwynne-1406.7398-whdtw`

- **Checked by:** `c-wch-1` (Watcher 1, Flash)
- **Timestamp (UTC):** `2026-12-17T06:49:30Z` (searches executed `2026-12-17T06:47:15Z–06:48:39Z`)
- **Target statement:** Matthew Gwynne and Oliver Kullmann, *"A framework for good SAT translations, with applications to CNF representations of XOR constraints"*, `arXiv:1406.7398v2` (Aug 29, 2014), §11.1 `conj:whdtw` (`main.tex` L3323–3326): *"For $F \in \mathcal{CLS}$ holds $\mathrm{awid}(F) \le \mathrm{tw}^*(F)$."* (asymmetric width / `whd` bounded by incidence treewidth `tw^*`, sharp for all `w >= 0`).
- **Verdict:** **PASS** — 0 prior proofs, refutations, preprints, competing claims, or formalizations found settling `awid(F) <= tw^*(F)` (or `whd(F) <= tw^*(F)`).

## Sources Queried & Exact Queries

1. **Local repo & watch snapshots (`tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1406.7398" "whdtw"` → **0 hits** (the 2 lines printed were `Sinnamon` from the same invocation across `944` files).

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - `"1406.7398"` → `{}`; `"asymmetric width"` → `{}`.

3. **`lefttosolve.com` live API:**
   - `GET /api/problems?q=1406.7398&limit=50` (`18/18` scanned for exact `"1406.7398"`) → `[]`.
   - `GET /api/problems?q=whdtw` → `total=0`.
   - `GET /api/problems?q=asymmetric width` → `total=2` (`mo-390499`, `mo-477605`, unrelated).

4. **GitHub live search (`gh search`, retrying `#762` HTTP 408/503):**
   - `gh search code '"1406.7398"' --limit 15` → **3 hits, ALL inside our own `kolinhuang0427/open-math-results`** (`gwynne-1309.3060-xor-pc-tw/TARGET.md`, `novelty-gate2-watch-6.md`, `beyersdorff-1310.7627-semspace-whardness/notes/novelty-gate3-watch-2.md`).
   - `gh search issues '"1406.7398"'` → `[]`; `gh search prs '"1406.7398"'` → `[]`.
   - `gh search code/issues/prs '"whdtw"'` → `sw1sh/thvm` unrelated `.wlt` test file, `[]`, `[]`.

5. **arXiv API + full-HTML scan of `arXiv:2610.02047v1`:**
   - `id_list=1406.7398` → confirms `1406.7398v2` (`2014-08-29`) is latest version.
   - `all:"1406.7398"` → 0 hits; `all:"asymmetric width" AND all:"treewidth"` → 0 hits; `all:"k-resolution" AND all:"treewidth"` → 0 hits.
   - `au:Kullmann AND submittedDate:[20150101 TO 20261231]` (15 hits) → only `2603.10944v1` (*"Simple minimally unsatisfiable subsets of 2-CNFs"*); 0 `whdtw` / asymmetric-width papers.
   - **Full HTML scan of Cai–Li `arXiv:2610.02047v1`** (`257,481` chars, *"Short Resolution Refutations for CNFs with Bounded Weighted Incidence Treewidth"*, Oct 2026): keyword counts `asymmetric=0`, `awid=0`, `whd=0`, `kullmann=0`, `gwynne=0`, `k-resolution=0`, `1406.7398=0`, `1310.7627=0`, `1302.4421=0`. That paper proves **symmetric** resolution width `tw^*(F) + k` for `k`-CNFs (via `k`-DNF resolution) and log-weighted incidence treewidth bounds — completely distinct from `awid(F) <= tw^*(F)` (arbitrary clause lengths, asymmetric width, no `+k`).

6. **OpenCitations v2:**
   - `doi:10.48550/arXiv.1406.7398` → **0 citations**.

7. **Google Search (6 targeted queries):**
   - `"Gwynne" "Kullmann" "awid" OR "asymmetric width" OR "whd" OR "incidence treewidth"`
   - `"asymmetric width" "incidence treewidth" OR "w-hardness" "resolution" "treewidth"`
   - `"1406.7398" OR "whdtw" OR "awid(F)" "tw*(F)"`
   - `"k-resolution" "incidence treewidth" OR "asymmetric width" "treewidth"`
   - `"Gwynne" "Kullmann" "framework for good SAT translations" "cited" OR "whd" OR "awid"`
   - `"bounded incidence treewidth" "resolution" "asymmetric" OR "k-resolution" OR "awid" OR "whd"`
   - `"Oliver Kullmann" ("asymmetric width" OR "w-hardness" OR "whd" OR "awid") ("incidence" OR "treewidth" OR "2018" OR "2020" OR "2023")`
   - `"tw*(F)" OR "tw*" "asymmetric" OR "whd" OR "k-resolution" "resolution"`
   - Result: Kullmann's June 2015 VCLA slides (*"A measured approach towards 'good SAT representations'"*) explicitly restate `awid(F) <= tw*(F)` as an open conjecture; Google Scholar lists only `4` citations for `1406.7398`. 0 proofs or refutations found.

## Near Misses

- **Cai–Li `arXiv:2610.02047v1` (Oct 2026):** Symmetric resolution width `tw^*(F) + k` for `k`-CNFs and FPT-sized refutations in (partially) log-weighted incidence treewidth. Zero mention of `awid`/`whd`/`k-resolution`/Gwynne–Kullmann.
- **Atserias–Dalmau (*JCSS* 2008) / Kullmann (*AMAI* 2004):** Symmetric width vs. **primal** treewidth `wid(F) <= tw(F) + 1`.
- **Beyersdorff–Kullmann (*SAT* 2014 / `arXiv:1310.7627`):** `k`-consistency & Prover–Delayer game characterizations of `awid(F)` (no `tw^*(F)` upper bound).

## Coverage Gaps / Limitations

- `OpenAlex`, `Semantic Scholar`, and `Crossref` returned HTTP 429 during this session (for Gate 3, retry those 3 APIs to inspect all 4 Google Scholar citers of `arXiv:1406.7398`!).
- Paywalled/unindexed proceedings, theses, and private repos were not exhaustively scanned.
