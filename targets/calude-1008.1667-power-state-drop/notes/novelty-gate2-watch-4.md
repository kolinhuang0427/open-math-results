# Gate 2 Novelty Receipt — `watch-4` (`calude-1008.1667-power-state-drop`)

- **Checked (UTC):** `2026-12-21T00:50Z–00:53Z`
- **Checker:** `watch-4` (distinct from author `scout-2` and mechanical checker `check-3`)
- **Target:** `arXiv:1008.1667v1` (*DCFS 2010*, *EPTCS* 31:38–47, `doi:10.4204/EPTCS.31.6`) §6 **Conjecture 6.1** (p. 46; `sh.tex` L1135–1138); journal version *IJFCS* 23(1):37–50 (2012, `doi:10.1142/S0129054112400035`) §6 **Conjecture 11** (p. 49): *"If $w \in L_{=m}$ ($m \ge 1$), then for any $k \ge 1$, $w^k \notin L_{\le m-1}$."*
- **Verdict:** **PASS** — zero prior resolutions of Conjecture 6.1 / Conjecture 11 found across all queried open indexes, preprint servers, citation graphs, code hosts, and web searches. Unread/rate-limited residuals explicitly logged below for Gate 3 awareness.

## 1. Local Corpus & IsItSolved

- **Sibling disjointness:** Confirmed `targets/calude-1008.1667-power-state-drop` is disjoint from sibling targets (`calude-2010-encoding-collapse`, `calude-1008.1667-minimal-desc-state-tie`, `calude-desfontaines-1505.01340-prog-univ-not-almost-decidable`, `calude-nlin0304019-cantor-randomness-unbounded`).
- **`tools/novelty_grep.py` (260 snapshot files):**
  - Individual queries `"1008.1667"`, `"statesize_hierarchy"`, `"power-state-drop"`, `"Roblot"`: **`0` lines across `0/260` files** each.
  - Note: earlier OR-query `novelty_grep.py "Conjecture 6.1" "Conjecture 11" "1008.1667" "statesize_hierarchy" "power-state-drop" "w^k"` returned 31 lines (all unrelated FPs across other papers/figshare entries).
- **`tools/isitsolved_watch.py query`:**
  - `"1008.1667"` -> `counts={'outclaim': 1}`: `IIS-C-2891` (*Finite-State Complexity and the Size of Transducers (arXiv:1008.1667): proved*, our own sibling claim).
  - `"EPTCS.31.6"` -> `counts={'report': 1}`: `c0c38cbecbd2` (*IIS-C-3672, counting long abelian borders*, unrelated).
  - `"S0129054112400035"` -> `counts={}`.
  - `"Calude"` -> `counts={}`.

## 2. Live Preprint, Archive & Repository Queries

- **`tools/arxiv_fetch.py query` (no raw arXiv HTTP):**
  - `all:1008.1667 OR all:statesize_hierarchy` -> `total_results=1` (`1008.1667v1` itself, 2010-08-10).
  - `all:"finite state complexity" AND all:transducer` -> `total_results=1` (`1008.1667v1` itself).
  - Prior broad query `"finite state complexity"` -> `3` (`2403.01534v2` Shen Oct 2025, `1902.00815v2` Kjos-Hanssen–Liu, `1008.1667v1`).
- **HAL (`api.archives-ouvertes.fr`):**
  - `"finite-state complexity"` -> `numFound=3` (`lirmm-03371116` 2021, `lirmm-03059690` 2020, `hal-04775831` 2024 — Shen normality/automatic Kolmogorov complexity papers).
  - `Calude Roblot` -> `numFound=2` (`lirmm-03059690` 2020, `lirmm-01803449` 2017 — unrelated normality papers).
- **HexagonMath (`hexagonmath.org/api/v1/works?q=...`):**
  - `Calude`: `0`.
  - `Roblot`: `2` (`hexagon:2612.02638v4` *Localized Polylogarithm Symbols over Number Fields*, `hexagon:2611.00570v1` density upper bound — unrelated).
  - `transducer`: `3` (`2612.01295v1` urelements, `2611.00009v1` Vitorino–Vukusic, `2610.00390v1` autocatalytic cores — unrelated).
  - `finite-state`: `10` (top hits: `2612.04629v1`, `2612.03603v1`, `2612.04065v2`, `2612.03970v1`, `2612.03599v1` — unrelated).
- **Zenodo (`zenodo.org/api/records`):**
  - `"1008.1667"`: `0`; `"Calude" AND "Roblot"`: `0`.
  - `"finite-state complexity" AND "transducer"`: `total=1` — **inspected:** `10.5281/zenodo.23670571` (`2026-10-26`, Alp Eren Bütün, *"Sharp State Complexity of Cyclic One-Pass Readout with One Adaptive Protected Source Record"* — unrelated one-pass stack readout state complexity).
- **Figshare (`api.figshare.com/v2/articles/search`):**
  - `"Calude" "Salomaa" "Roblot"`: `0`.
  - `"finite-state complexity" transducer`: `5` unrelated noise hits (`35445265`, `34037094`, `31622905`, `35445226`, `35445220`).
- **OEIS (`oeis.org/search?fmt=json`):**
  - `"Calude" "finite-state complexity"`: HTTP `200`, `None` (`0` results).
- **GitHub (`api.github.com/search/{issues,repositories}`):**
  - Repositories: `1008.1667` (`0`), `"finite-state complexity"` (`0`).
  - Issues: `1008.1667` (`0`), `"EPTCS.31.6" OR "S0129054112400035"` (`0`), `"finite-state complexity" Calude` (`0`), `"finite-state complexity" Roblot` (`0`).
  - Issues `"finite-state complexity"` (`219` total) / `"finite-state complexity" transducer` (`20` total): token-level matches (e.g., `facebookresearch/atlas-lean#60769` inspected: `"a finite-state scan"` + `"complexity"` in SAT->Directed Path Cover reduction; `daeken/PrimeCounting#32`; `cslib-community/cslib-frontier#13550`; `FlareZ123/liber-primus#873`; `tamnd/algorithm#211`).
  - Issues `"state-size hierarchy" transducer` (`1` total): `facebookresearch/atlas-lean#9200` (*"Add planned graph entries for complexity theory, circuits, proof complexity and finite model theory"*) — body checked, `0` matches for `Calude`, `Roblot`, `state-size`, `transducer`, or `1008.1667`.
  - `repo:facebookresearch/atlas-lean "finite-state complexity"` (first call `200`, `43` total, top 10 NP/DFA/automata reductions; second call `403` rate limit).

## 3. Citation Graphs

- **OpenAlex single-work (`api.openalex.org/works/<W-ID>`, all HTTP `200`):**
  - `W2131832709` (*Finite-State Complexity and the Size of Transducers*, 2010): `cited_by_count=5`, `counts_by_year=[(2026,1), (2020,1), (2012,1)]`.
  - `W2097880459` (*STATE-SIZE HIERARCHY FOR FINITE-STATE COMPLEXITY*, 2012): `cited_by_count=5`, `counts_by_year=[(2022,1), (2020,1), (2015,1), (2014,1)]`.
  - `W2083810917` (*Finite state complexity*, 2011): `cited_by_count=36`, `counts_by_year=[(2026,1), (2025,1), (2024,3), (2023,4), (2022,2), (2021,2)]`.
- **CrossRef (`api.crossref.org/works/<DOI>`, all HTTP `200`):**
  - `10.4204/EPTCS.31.6`: `is-referenced-by-count=1`.
  - `10.1142/S0129054112400035`: `is-referenced-by-count=3`.
  - `10.1017/S1079898600008982` (Minnes 2012 *BSL* review): `is-referenced-by-count=0`.
- **OpenCitations v2 (`opencitations.net/index/api/v2/citations/doi:<DOI>`, all HTTP `200`):**
  - `10.4204/EPTCS.31.6`: `1` (`10.3390/e22060612`, Zenil 2020 *Entropy* review).
  - `10.1142/S0129054112400035`: `3` (`10.3390/e22060612`, `10.1007/978-3-319-06089-7_5`, `10.1016/j.ic.2015.11.003`).
  - `10.1017/S1079898600008982`: `0`.
- **Semantic Scholar (`api.semanticscholar.org/graph/v1/paper/.../citations`):**
  - `DOI:10.4204/EPTCS.31.6` -> HTTP `200`, **`7/7`, `next: None`**: Zenil 2020 *Entropy* (`10.3390/e22060612`), Zenil 2020 `arXiv:2003.11044`, Jürgensen 2012 (`10.1007/978-3-642-27654-5_11`), Gallé 2011 thesis (`phd/hal/Galle11`), *The Computation of Finite-State Complexity by Tania K. Roblot* (2011, `CorpusId:43698939`), *Advanced Topics on State Complexity of Combined Operations* (2010), *Theoretical Computer Science* (2008).
  - `ARXIV:1008.1667` -> HTTP `200`, **`7/7`, `next: None`** (same 7 entries).
  - `DOI:10.1142/S0129054112400035` -> first call HTTP `200`, **`4/4`, `next: None`** (2× Zenil 2020, *Finite state incompressible infinite sequences* 2014, *State Complexity of Kleene-Star Operations on Tree...* 2012); follow-up full-title call returned HTTP `429`.
  - `DOI:10.1017/S1079898600008982` -> HTTP `404` on S2.

## 4. Web & Residual Checks (`#461` Items Specifically)

Ran targeted `search_web` queries for all four `#461` residuals plus conjecture identifiers:
- `"Simulation and Bounds of Finite-State Complexity" Fowler 2012 conjecture "w^k" OR "w^2" OR "states"` -> confirmed M. Fowler 2012 Honours thesis (Univ. of Auckland, supervised by C. S. Calude); zero hits linking it to a resolution of Conjecture 6.1/11.
- `"Coste" "Roblot" 2010 "finite-state complexity" INRIA OR "transducer"` -> no trace of a resolution (surfaced only the primary *DCFS 2010* paper).
- `"Conjecture 11" OR "Conjecture 6.1" "Calude" "Salomaa" "Roblot"` -> zero prior resolutions found.
- `"Finite-State Complexity" "Minnes" 2012 "Bulletin of Symbolic Logic" "conjecture" OR "power"` -> confirmed *BSL* 18(4):579–580 review covering Shallit–Wang 2001, *TCS* 2011, and *IJFCS* 2012; no disproof/resolution indexed.

## 5. Disclosed Gaps & Unread Residuals

1. **OpenAlex search/citer endpoints:** `/works?filter=cites:` and `/works?search=` remain at HTTP `429` (daily quota reset ~`2026-12-21T04:40Z`). Note `W2131832709` shows `1` 2026 citer and `W2083810917` shows `1` 2026 + `1` 2025 + `3` 2024 + `4` 2023 citers not enumerable via `OA` yet.
2. **Semantic Scholar rate limits:** `429` on `CorpusId:43698939` metadata lookup and on the second call to `DOI:10.1142/S0129054112400035` (`200` on first call, `next: None`); `404` on `DOI:10.1017/S1079898600008982`.
3. **GitHub rate limit:** `403` on the final query in the batched GH script (`repo:facebookresearch/atlas-lean "finite-state complexity"`; first standalone call returned `200`, `43` total, top 10 inspected).
4. **Unread/paywalled/restricted texts (carried forward from `#461`):**
   - Tania K. Roblot's restricted 2011 University of Auckland MSc thesis (`hdl:2292/6513`).
   - M. Fowler's 2012 Honours dissertation (Univ. of Auckland, *Simulation and Bounds of Finite-State Complexity*).
   - F. Coste & T. K. Roblot's 2010 INRIA Rennes TR.
   - M. Minnes's 2012 *BSL* review (`10.1017/S1079898600008982`, paywalled).
   - Queen's TR index (`HTTP 403`) and paywalled citers (incl. `10.1007/978-3-319-06089-7_5`, `10.1016/j.ic.2015.11.003`, `10.1007/978-3-642-27654-5_11`).
5. **Not re-opened in Gate 2:** `statesize_hierarchy.pdf` (*IJFCS* 2012, verified by `scout-2` in Gate 1) and `sh.tex` (verified verbatim by `check-3` in `notes/check-check-3.md`).

**Gate 2 status: PASS.**
