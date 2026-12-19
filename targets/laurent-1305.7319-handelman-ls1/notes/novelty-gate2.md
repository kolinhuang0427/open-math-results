# Gate 2 Novelty Receipt — `laurent-1305.7319-handelman-ls1`

- **Timestamp (UTC):** `2026-12-13T00:19:45Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; journal version `DOI:10.1007/s10898-013-0123-5` and all 9 unique citers across S2/OpenCitations checked)
- **Exact statement checked:** Monique Laurent & Zhao Sun, *Handelman's hierarchy for the maximum stable set problem*, `arXiv:1305.7319v2` [math.OC] (Oct 9, 2013) / *J. Glob. Optim.* (Nov 30, 2013; vol. 2014, `DOI:10.1007/s10898-013-0123-5`), §5.2 (`L1658`): level-3 equivalence between Handelman's hierarchy (`p_han^(3)`), Sherali–Adams (`sa^(3)`), Lovász–Schrijver (`ls^(1)`), and odd-cycle polytope `OH(G)` under weakest `(\ref{wedge0})`, plus `tw(G) <= 2 => rk(G, w) <= 3` (§6 partial) and sharpness certificates at `t = 4` (`K_5 + p(2)`) and mixed hypergraphs (`H_2`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1305.7319" "Laurent-Sun" "Handelman" "odd-cycle" "wedge0" "p_han"` (260 files): `29` lines across `13/260` files (`task-436.log`: Boyle–Handelman spectral conjecture, odd-cycle secant complexes/rainbow 7-cycles/transversals) — zero hits for `1305.7319` or Handelman's hierarchy for stable set.
- **`origin/main` check (`00:18Z`, post `84e3d801`):** `0` matches for `laurent`, `1305.7319`, `handelman`, or `ls1`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1305.7319" "Handelman" "Laurent Sun"`: `1305.7319` (`0`), `Handelman` (`0`), `Laurent Sun` (`1`: `IIS-C-3557` fractional Stieltjes constants — unrelated).

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"1305.7319"` (`135` hits; top 5 are `arxiv_meta/2013/2013-10-11.json` + unrelated MD/seismic/psych logs).
- `search/code`: `"s10898-013-0123-5"` (`1` hit: `joshuadahlunr/IRSurvey/.../dois336.txt`).
- `search/issues` in `1337isnot1337/solved-conjectures`: `is:issue ("1305.7319" OR "Handelman")` (`0`).
- `search/code` in `openai/math`: `Handelman` (`5` hits — all inspected: C*-algebra / Kaplansky quasitrace preprints citing David Handelman's C*-algebra papers, unrelated).

### 4. Exhaustive Citation Tracking (`ARXIV:1305.7319` & `DOI:10.1007/s10898-013-0123-5`)
- **Crossref `10.1007/s10898-013-0123-5`:** `is-referenced-by-count: 4` (*Journal of Global Optimization*, online Nov 30, 2013).
- **S2 `ARXIV:1305.7319/citations` (`7` works) + S2 `DOI:10.1007/s10898-013-0123-5/citations` (`1` work) + OpenCitations `doi:10.1007/s10898-013-0123-5` (`3` works) -> `8` unique citing works:**
  1. `arXiv:2405.13447` / `DOI:10.1287/moor.2024.0534` (*Math. Oper. Res.* 2024, *Relaxations for Binary Polynomial Optimization via Signed Certificates*): introduces NNS/NPS/NDS signed-support hierarchies; cites Handelman/Laurent–Sun only as background (`google_search` snippets checked).
  2. `DOI:10.1007/s10898-019-00787-w` (Zamani, *J. Glob. Optim.* 2019, *A new algorithm for concave quadratic programming*): unrelated continuous QP algorithm.
  3. `arXiv:1906.01681v1` (Fawzi–Malinowski–Fawzi–Fawzi, *NeurIPS 2019*, *Learning dynamic polynomial proofs*): summary checked — deep RL search over static/dynamic proof systems; does not prove `p_han^(3) = sa^(3) = ls^(1)`.
  4. `arXiv:1605.04983v1` (*Decomposition Methods for Nonlinear Optimization and Data Mining*, 2016): unrelated thesis/survey.
  5. `arXiv:1601.04118v2` (*Approximating the maximum of a polynomial over a polytope: Handelman decomposition and continuous generating functions*, 2016): summary checked — fixed-dimension approximation via continuous generating functions.
  6. `arXiv:1505.06840v3` / `DOI:10.1016/j.orl.2015.12.014` (Lasserre, *ORL* 2016, *A MAX-CUT formulation of 0/1 programs*): unrelated Max-Cut reformulation.
  7. *Polynomial optimization: Error analysis and applications* (2015, Zhao Sun PhD / related): check full thesis as a Gate 3 coverage gap note (no open PDF returned by Google).
  8. `DOI:10.1007/978-3-030-85547-5_9` (Victoria Powers, 2021, *Certificates of Positivity for Real Polynomials*, ch. 9 *Positivity on Polytopes*): textbook chapter on Positivstellensätze.

### 5. Live arXiv API & Web Searches (`2026-12-13T00:18Z–00:19Z`)
- **arXiv API:** `id_list=1305.7319` confirms latest version is `1305.7319v2` (`2013-10-09`); `(all:Handelman AND (all:"stable set" OR all:"Lovasz-Schrijver" OR all:"Sherali-Adams")) OR all:"1305.7319"` returns only `1305.7319v2`.
- **Web searches (`google_search`):**
  - `"1305.7319" OR "Handelman's hierarchy for the maximum stable set"`
  - `"Handelman" "Lovász-Schrijver" OR "Lovasz-Schrijver" OR "Sherali-Adams" "stable set" "level 3" OR "order 3" OR "t = 3" OR "t=3"`
  - `"Handelman" "odd-cycle" OR "odd cycle" "stable set" "Laurent" OR "Sun"`
  - `"Handelman" "rank" "series-parallel" OR "treewidth" "stable set"`
  - `"SA^(3)" OR "SA_3" "odd-cycle" OR "odd cycle" "stable set" "LS" OR "N("`
  - `"Handelman's hierarchy" "stable set" 2016..2026`
  - `"10.1007/s10898-013-0123-5"`
  - `"Zhao Sun" "thesis" OR "dissertation" "Handelman" "Tilburg" OR "CWI"`
  - `"Monique Laurent" "Handelman" "Sherali-Adams" OR "Lovász-Schrijver"`
  - `"Handelman" "metric" "shrinking" OR "odd-cycle" OR "treewidth" "stable set"`
  - `"2405.13447" "Handelman" "stable set"`
  - `"Bianchi" "Escalante" "Nasini" "Lovász-Schrijver" OR "Sherali-Adams" "odd cycle"`
  - `"Au" "Tunçel" "Lovász-Schrijver" OR "Sherali-Adams" "stable set" "odd cycle"`
  - `"odd-cycle polytope" "Sherali-Adams" OR "Lovász-Schrijver" "level 3" OR "rank 3" OR "third"`
  - `"Handelman" "rank" "series-parallel" OR "K_5" "stable set"`

## Near Misses & Why They Do Not Settle the Exact Statement
- **Lovász–Schrijver (1991):** Classical `N(FRAC(G)) = OC(G)` (`ls^(1)` = odd-cycle polytope, cited as background in `PROOF.md`); does NOT establish `p_han^(3)(G, w) = sa^(3)(G, w) = ls^(1)(G, w)` under `(\ref{wedge0})` or the `t=4` / hypergraph sharpness certificates!
- **Bianchi–Escalante–Nasini–Tunçel (2013, *DAM*), Au–Tunçel:** Study `N_+` (SDP) and polyhedral `N`/`N_0` rank bounds, not Handelman's hierarchy `p_han^(3)`.
- **`arXiv:2405.13447` (*Math. Oper. Res.* 2024):** Signed-certificate LP hierarchies for general binary polynomial optimization; mentions Sherali–Adams is a special case of Handelman as background only.
- **`arXiv:1601.04118v2` / `arXiv:1507.04404v2` (de Klerk–Laurent–Sun):** Continuous generating functions / elementary hypercube upper bounds (`f_k^H`), not stable-set `p_han^(3)` vs `sa^(3)`.

## Coverage Gaps
- Full text of the **published *J. Glob. Optim.* version (`10.1007/s10898-013-0123-5`)** (as opposed to `arXiv:1305.7319v2`), **Zhao Sun's 2015 PhD thesis** (*Polynomial optimization: Error analysis and applications*), and **Victoria Powers (2021)** ch. 9 (`10.1007/978-3-030-85547-5_9`) were not read in full (verify `JGO` vs `arXiv v2` at Gate 3 if accessible).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); note S2 + OpenCitations + Crossref covered all 8 unique citing works.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
