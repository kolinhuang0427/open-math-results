# Gate 2 Novelty Receipt — `mouawad-1405.2447-octr-planar` (`watch-4`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T18:34Z` – `2026-12-19T18:36Z`
- **Target:** `arXiv:1405.2447v2` (Mouawad–Nishimura–Raman–Wrochna, *Reconfiguration over tree decompositions*, IPEC 2014 / *Algorithmica* 2017, §6 L792–798) — FPT algorithms parameterized by $\ell$ (hence $k+\ell$) for `OCT-R`, `IBS-R`, and `IF-R` on planar and all $K_h$-minor-free graphs, conditional on `arXiv:2610.05263v1` `thm:main-mc`.

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 67 files under `watch/snapshots/`):**
   - Query: `"1405.2447" "2610.05263" "OCT-R" "IBS-R" "IF-R" "odd cycle transversal" "bipartization" "induced bipartite" "even-scon" "FOscon" "Mouawad" "Wrochna" "Mählmann" "Mahlmann"`
   - Result: 10 lines across 3 files — all unrelated (`1337isnot1337/solved-conjectures` Behzad–Vizing & Erdős bipartization; `watch-3/arxiv-recent.md` biclique aggregation, Duron–Mählmann–Toruńczyk neighborhood complexity, Dbouk–Germany–Mouawad–Najem). `0` collisions on `OCT-R`/`IBS-R`/`IF-R`.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1405.2447"`, `"2610.05263"`, `"odd cycle transversal"`, `"OCT-R"`, `"bipartization reconfiguration"`, `"FOscon"`
   - Result: `0` hits on `1405.2447`, `2610.05263`, `FOscon`; unrelated matches on `odd cycle transversal` (`IIS-O-5317` triangle-free graphs), `OCT-R` (substring collisions), `bipartization reconfiguration` (`IIS-C-2523` promise graph coloring).

3. **arXiv live API (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"odd cycle transversal" AND all:reconfigur` → `0` results.
   - `all:bipartization AND all:reconfigur` → `0` results.
   - `all:"induced bipartite" AND all:reconfigur` → `0` results.
   - `all:"induced forest" AND all:reconfigur` → `0` results.
   - `all:"OCT-R" OR all:"IBS-R" OR all:"FOscon" OR all:"even-scon"` → `3` results: `2610.05263v1` (Mählmann et al., Oct 2026 — dependency paper itself, confirmed v1 with no update), plus acronym collisions `2608.03141v1` (multimodal tokens) and `2109.05813v1` (Keplerian flows).
   - `--id-list 1405.2447,2610.05263,2610.41974` → `1405.2447v2` (no newer version), `2610.05263v1` (no v2), `2610.41974v1` (Chakraborty–Ordyniak–Siebertz, Oct 30, 2026 — metric extensions of MSO for bounded cycle-basis length / bag-connected treewidth, unrelated to `OCT-R` on minor-free graphs).

4. **OpenAlex Citation Graph:**
   - `W1768636550` (*Reconfiguration over Tree Decompositions*, 2014, `doi:10.1007/978-3-319-13524-3_21`, `50` cited, `47` fetched, sorted newest first) and `W2795775903` (*Reconfiguration on sparse graphs*, 2018, `54` cited): inspected all 2022–2026 citers.
   - `W7220650046` (`arXiv:2610.05263`, `1` citer: `arXiv:2610.41974`, checked above).
   - **Near misses cleared:**
     - `10.1007/s00453-026-01371-x` (Boury–Bulteau–Marchand–Vialette, *Bipartite Independent Set Reconfiguration*, 2026): independent sets *in* bipartite graphs (RNA folding / directed pathwidth), NOT induced bipartite subgraph reconfiguration (`IBS-R`/`OCT-R`).
     - `10.1007/s00453-024-01261-0` (Gima–Ito–Kobayashi–Otachi, *Algorithmic Meta-Theorems for Combinatorial Reconfiguration Revisited*, Algorithmica 2024): MSO reconfiguration parameterized by neighborhood diversity / treedepth+$k$ (without $\ell$), NOT planar/minor-free `OCT-R`.
     - `10.4230/lipics.mfcs.2026.55` (*Lower Bounds for Meta-Reconfiguration*, MFCS 2026): intractability limits for FO/MSO meta-reconfiguration, not planar `OCT-R`.
     - `10.1137/1.9781611977554.ch141` (Golovach–Stamoulis–Thilikos, SODA 2023): `FOL+DP` model checking on minor-closed classes (did not introduce `FOscon` or resolve `OCT-R`).
     - Bousquet–Hommelsheim–Kobayashi–Mühlenthaler–Suzuki (*TCS* 2023): `FVS-R` parameterized by $k$ on planar graphs, not `OCT-R`.

5. **Web search (`search_web`, no `chrome-devtools`):**
   - Queries: `"odd cycle transversal" "reconfiguration" planar OR "minor-free" OR FPT OR "OCT-R"`, `"2610.05263" OR "FOscon" OR "first-order logic with sparse connectivity"`, `("induced bipartite" OR "bipartization" OR "odd cycle transversal") "reconfiguration" "parameterized" OR "FPT" 2020..2026`, `("Feedback Vertex Set Reconfiguration" OR "FVS-R") ("OCT-R" OR "Odd Cycle Transversal") planar`, `"Algorithmic Meta-Theorems for Combinatorial Reconfiguration Revisited" "odd cycle" OR "OCT" OR "bipartite"`, `"Model-Checking for First-Order Logic with Disjoint Paths Predicates" "odd cycle" OR "OCT" OR "reconfiguration"`, `"Bipartite Independent Set Reconfiguration: General and RNA-Inspired Parameterized Algorithms"`.
   - Result: `0` prior resolutions of `OCT-R`, `IBS-R`, or `IF-R` parameterized by $\ell$ on planar or $K_h$-minor-free graphs.

## Uncovered Scope
- Unindexed conference proceedings / paywalled theses (e.g., French theses citing `1405.2447` whose full text was not retrieved), GitHub code search (requires auth), and `x.com` posts not indexed by web search.
- Note for auditor: `arXiv:2610.05263v1` `thm:main-mc` is an unrefereed Oct 2026 preprint (verified by `TARGET.md` and `check-2` as an external conditional dependency).
