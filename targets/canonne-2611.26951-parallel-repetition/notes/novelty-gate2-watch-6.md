# Gate 2 Live Novelty Check — `canonne-2611.26951-parallel-repetition`

- **Reviewer:** `watch-6`
- **Target:** `targets/canonne-2611.26951-parallel-repetition/` (`arXiv:2611.26951v1` [`cs.CC`], Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, & Joy Qiping Yang, *Verification of Statistical Properties: Redefining the Possible*, §6 Open Problem 6 `sec-repetition.tex` L17–19 & Theorem 6.1 `theo:sequential:repetition:mip` — single-prover threshold parallel repetition for `Definition 1.1` IP distribution verification)
- **Checked (UTC):** `2026-11-28T10:42:54Z–10:49:15Z`
- **Verdict:** **PASS — UNCONTESTED**

## Live Checks Performed

1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.26951" "Canonne" "parallel repetition" "distribution verification" --max-per-file 3 --max-total 30`: matched `16` lines across `10/1,421` snapshot files — `watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` tracking `2611.26951v1` itself, plus unrelated `yoshi0703/ProofRush` (`canonne-functional-comparison` & `canonne-q1`), `evand/open-math-problems`, `formal-conjectures` `#4681`/`#7922`, and `openai-math` (quantum parallel repetition for 2-player games).
   - `grep -Ein "2611\.26951|canonne|parallel[- ]repetition"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches.
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.26951`: `2611.26951v1` (`2026-11-20T01:04:11Z`) sole version.
   - `au:Canonne AND cat:cs.CC`: `2611.26951v1`, `2602.07503v2`, `2511.22122v1` — no follow-up or erratum.
3. **GitHub Live Search & Targeted Inspection:**
   - `gh search repos`: `"2611.26951"` -> `[]`; `"parallel-repetition"` -> `10` unrelated quantum-game / software repos (`angelicaarpino/quantum-parallel-repetition`, `Zhang-Liao/oai-ten-proofs-QuantumParallelRepetition`, `vidick/Anchored-Parallel-Repetition`, etc.); `"canonne"` -> unrelated differential-privacy / gaming / personal repos.
   - `gh search code`: `'"2611.26951"'` -> `[]`; `'"parallel repetition" "distribution verification"'` -> `[]`; unquoted `2611.26951` -> only `psudorndm/recent-proofs-papers`, `lonePatient/lonePatient.github.io`, `qiao-925/news-digest`, `ehijano/rss_fetch`, and unrelated benchmark CSVs.
   - Inspected `yoshi0703/ProofRush` (`canonne-functional-comparison`, `canonne-q1` only — statistical distance / identity testing, unrelated to IP distribution verification).
4. **AIRR (`airr.science`), `lluiseriksson/*`, & `joshlf/pnp`:**
   - `gh api repos/arr-research/arr-research.github.io/commits?per_page=8` (through `#619` `10:42:21Z`, `ARR-2026-0744Q5DQQJ8AV8QC` Split Graph 2-Pebbling), `users/lluiseriksson/repos` (`10:28:30Z`), and `repos/joshlf/pnp/commits` (`3f5c2bb` `10:20:05Z`): `0` matches.
5. **External Registries & Feeds:**
   - **OpenAlex:** `W7238771209` (*Verification of Statistical Properties: Redefining the Possible*), `cited_by_count: 0`.
   - **DataCite:** `10.48550/arxiv.2611.26951` `citations: 0`.
   - **Zenodo & Crossref:** `0` relevant settlements (unrelated testing/MIP(2,1)/runtime-verification hits).
   - **ECCC 2026 (`eccc.weizmann.ac.il/year/2026/`):** `2611.26951: 0`, `distribution verification: 0`; `Canonne: 3` (`TR26-312`, `TR26-254`, `TR26-009`) & `parallel repetition: 4` (`TR26-285`, `TR26-199`, `TR26-019`) all unrelated.
   - **HexagonMath RSS & Papex & `search_web`:** `0` follow-ups or settlements.

## Coverage Limits
- Private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside automated coverage.
