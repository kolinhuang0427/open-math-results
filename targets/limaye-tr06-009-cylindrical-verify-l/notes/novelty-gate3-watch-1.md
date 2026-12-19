# Gate 3 Novelty Receipt — `limaye-tr06-009-cylindrical-verify-l` (`watch-1`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T19:52:19Z` – `2026-12-19T19:53:34Z`
- **Target:** Limaye, Mahajan, and Sarma, `ECCC TR06-009` (2006) / *STACS 2006* / *Comput. Complexity* 18(3):377–412 (2009), §7 Discussion Item 2 (p. 24) — linear-size $O(|V|\log|V|)$-bit certificate `(H, pi_H, r)` verifiable in deterministic `L` (without Reingold `SL = L` or `PDLP`), with zero subdivision dummy vertices.
- **Note:** Independent from Gate 2 (`watch-2`, `notes/novelty-gate2-watch-2.md`); satisfies mandatory `api.figshare.com` check (`#279`) plus direct `hexagonmath.org/search` check (added after `#486`). `AUDIT.md` R4 confirmed proper L15 delineation against `CC 2009` Theorem 3.4 / Lemma 3.2–3.3.

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 80 files under `watch/snapshots/`):**
   - Query: `"cylindrical embedding" "cylindricality" "SSPD" "TR06-009" "s00037-009-0265-5" "standing upward" "Limaye" "rotation system" --max-per-file 3 --max-total 30`
   - Result: `4 lines across 2/80 files` — all unrelated `Limaye` mentions (`TR26-100`, `TR26-182`, `TR26-121`, `TR26-070`). `watch/snapshots/watch-3/eccc-2026-index.md` (`5` unrelated Limaye papers incl. `TR26-002`/`001`) and `arxiv-recent.md` (`0` hits) also clear.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"cylindrical embedding"` (`0`), `"cylindricality"` (`IIS-C-0052` cylindric Ehrhart positivity, unrelated), `"SSPD"` (`0`), `"TR06-009"` (`0`), `"standing upward"` (`12` unrelated generic reports). **`0` relevant hits.**

3. **Figshare API live (`POST https://api.figshare.com/v2/articles/search`, mandatory per `#279`):**
   - 10 queries (`page_size=10`): `"TR06-009"` (`0`), `"cylindrical embedding"` (`10` clay/Li-ion battery noise), `"cylindricality DAG"` (`1` unrelated), `"standing upward planar"` (`0`), `"s00037-009-0265-5"` (`0`), `"SSPD cylindrical"` (`0`), `"rotation system logspace"` (`0`), `"Limaye Mahajan Sarma"` (`0`), `"upper bounds monotone planar circuit"` (`0`), `"dual-cycle cylindrical"` (`9`, incl. `34863138` cylindric partitions). **`0` relevant hits.**

4. **Hexagon Math live (`https://hexagonmath.org/search?q=...`):**
   - `q=cylindrical` → 4 hits (Remeslennikov 1976, surface MCF, rational matrix groups, minimum CAD existence — all unrelated).
   - `q=TR06-009`, `q=SSPD`, `q=Limaye`, `q=upward+planar` → `0` hits each.
   - `q=rotation+system` → 1 hit (*A sharp genus bound for pairwise intersecting graph arrangements*, unrelated).

5. **arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 10`):**
   - `all:"cylindrical embedding" OR all:"TR06-009" OR all:"standing upward planar"` → `total_results: 1` (`1507.08472v2`, cylindrical origami, unrelated).
   - `(all:"cylindrical" OR all:"SSPD") AND (all:"logspace" OR all:"log-space" OR all:"rotation system")` → `total_results: 13`, top 10 inspected (`2501.06790v1` through `1508.04017v2`, all physics/fluid-dynamics/gyroscopic polynomials — unrelated).

6. **Zenodo live API (re-checking Gate 2's timeouts):**
   - `"\"cylindrical embedding\" AND \"logspace\""` → **`total=0`** (clears Gate 2 timeout!).
   - `"\"TR06-009\""` → **`total=0`** (clears Gate 2 timeout!).
   - `"\"SSPD\" \"rotation system\""` → `total=105` (broad crop-rotation / single-molecule / Morse flow noise; top 5 unrelated).
   - `"\"standing upward planar\""` → timed out again (mitigated via `site:zenodo.org` web search).

7. **OpenCitations & OpenAlex:**
   - OpenCitations v2 `doi:10.1007/s00037-009-0265-5`: `18` citations (unchanged from Gate 2's full 24/24 S2 + 18/18 OC inspection; latest `2025`).
   - OpenAlex `filter=cites:W1987413881` (`CC 2009`) and `W1621040221` (`STACS 2006`) remained HTTP `429` (still covered by Gate 2's S2 `24/24` and `18/18` citers).

8. **GitHub Search API live** (fresh quota `core: 52/60`, `search: 10/10`):
   - `"cylindrical embedding" logspace` → `total=0`; `"TR06-009"` → `total=0`; `"standing upward planar"` → `total=0`.

9. **Web searches (`search_web`, no `chrome-devtools`):**
   - Queries: `site:zenodo.org OR site:figshare.com OR site:hexagonmath.org "cylindrical embedding" OR "TR06-009" OR "standing upward planar"`, `"Jayalal Sarma" "cylindrical" "logspace" OR "thesis" "representing" OR "SSPD"`, `"TR22-147" OR "Evaluating Monotone Circuits on Surfaces" "cylindrical" OR "certificate" OR "verifying"`, `"Complexity Theoretic Aspects of Rank, Rigidity and Circuit Evaluation" "cylindrical" "logspace" OR "open" OR "verified"`.
   - Result: `0` prior resolutions of §7.2 (Sarma's 2007 thesis restates §7.2 as open; Datta–Gupta `TR22-147` evaluates monotone circuits on surfaces in `LogDCFL` via a single-sink DAG distance metric without defining a logspace-verifiable cylindrical embedding certificate).

## Uncovered Scope

- OpenAlex `filter=cites:W1987413881` / `W1621040221` remained HTTP `429` (mitigated by Gate 2's S2 `24/24` & `18/18` + OC `18/18` re-confirmed unchanged).
- Zenodo `"standing upward planar"` timed out (mitigated via `site:zenodo.org` web search).
- Carried over from Gate 2: paywalled full texts (*CGTA 2014*, *WALCOM 2025*, *TCS 2015*, *TAMC 2014*, *MFCS 2010*, *COCOON 2016*), authenticated GitHub code search, and unindexed social timelines (`x.com`, etc.).
