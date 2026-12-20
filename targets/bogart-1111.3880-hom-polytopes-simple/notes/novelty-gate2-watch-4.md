# Gate 2 Novelty Audit — `watch-4`

- **Target:** `targets/bogart-1111.3880-hom-polytopes-simple/`
- **Primary source:** Tristram Bogart, Mark Contois, and Joseph Gubeladze, *"Hom-polytopes"*, `arXiv:1111.3880v3` (`v1` `2011-11-16`, `v3` `2012-05-17`, verified latest via `tools/.arxiv_cache/abs/1111.3880.html` showing `['[v1]', '[v2]', '[v3]']`) / *Mathematische Zeitschrift* **273**(3–4):1267–1296, 2013 (`doi:10.1007/s00209-012-1053-5`). **Age: 15.1 yrs.**
- **Conjecture audited:** §6 Conjecture 6.4 (`polytopes.tex` L2180–2186) — dense open $U_{d,e,m,n} \subseteq R_{d,m}\times R'_{e,n}$ where every full-rank vertex map $f:P(M)\to Q(M')$ is a simple vertex of $\operatorname{Hom}(P,Q)$. (Claimed `DISPROVED` for all $2 \le d < e, m \ge d+2, n \ge e+1$.)
- **Timestamp:** `2026-12-20T03:54Z`
- **Verdict:** **`PASS`** (cleared Gate 1's `S2 429` with **`11/11 next=None`** on both IDs, `OC 5/5`, `CR upd=None, upd-by=None`, `OA W3037096842` `cited=9, 2024–2026:0, retracted=False`, 4 full `.src` synonym-shift reads + `2009.11836` abs, `#1194` GH `search/issues` `7/7` + `repos` `3/3`, `0` prior refutations or errata; disclosed timeouts/429s below for Gate 3).

## 1. Citation Graphs (`S2`, `OC`, `CR`, `OA`) — Gate 1 `S2 429` Cleared!

- **Semantic Scholar `ARXIV:1111.3880` AND `DOI:10.1007/s00209-012-1053-5`:** identical **`11/11` (`next=None`)**:
  - `2009.11836` (*Tensor Products of Convex Cones, Part I*, 2020) & Part II (2020),
  - `1802.02176` = `10.1134/S0081543818060196` (*Quasitoric Totally Normally Split Manifolds*, 2018),
  - `1609.00672` = `10.1515/jci-2017-0020` (*The Inflation Technique for Causal Inference with Latent Variables*, 2016/2019),
  - `1608.04177` = `10.1515/advgeom-2019-0004` (Gubeladze, *Affine-compact functors*, 2016/2019),
  - `1304.3775` = `10.1007/S10711-014-9973-3` (*Vertex maps between simplices, cubes, and crosspolytopes*, 2013/2015, plus duplicate stub),
  - `1407.6870` (*Affine hom-complexes*, 2014),
  - `1203.0946` = `10.1137/130930698` (Velasco, *Linearization Functors on Real Convex Sets*, 2012/2015).
- **2nd-hop `S2 ARXIV:1304.3775`:** `0/0` (`next=None`). (`1407.6870` returned `HTTP 429`.)
- **OpenCitations v2 `doi:10.1007/s00209-012-1053-5`:** **`5/5`**, all DOIs resolved via Crossref (`10.1137/130930698`, `10.1007/s10711-014-9973-3`, `10.1515/advgeom-2019-0004`, `10.1134/s0081543818060196`, `10.1515/jci-2017-0020`) — 100% overlap with S2.
- **Crossref `10.1007/s00209-012-1053-5`:** `cited=5`, `update-to=None`, `updated-by=None` (no published erratum/correction).
- **OpenAlex single-work `W3037096842`:** `cited_by_count=9`, `counts_by_year=[2023:1, 2020:2, 2019:2, 2018:1, 2016:1, 2015:1, 2014:1]` (**`0` citations in 2024–2026**), `is_retracted=False`.

## 2. `#1245` Synonym-Shift Reading of Close Citers (4 Full `.src` + 1 Abstract)

- **`1304.3775.src` (`homregpolfinal.tex`, Gubeladze):** Abstract + `\cite{HOM}`/`simple`/`generic` contexts read — studies vertex maps between regular polytopes ($\triangle_m, \Box_n, \Diamond_n$); cites `HOM` only for basic properties & vertex-enumeration difficulty; `0` hits for `6.4`, `simple vertex`, `non-simple`, `dense open`.
- **`1407.6870.src` (`Hom_Complexes_final.tex`, Gubeladze):** Abstract + `\cite{Hompolytopes}`/`simple` contexts read — constructs affine hom-complexes and left-adjoint tensor products for polytopal complexes; `0` hits for `6.4`, `simple vertex`, `non-simple`, `dense open`.
- **`1608.04177.src` (`acoker_final.tex`, Gubeladze):** Abstract + `\cite{Hompolytopes}`/`nonsimple`/`counterexample` contexts read — disproves naive analogy between Billera–Sturmfels fiber polytope and abelian kernel; `nonsimple` refers to a bijectivity condition in `Theorem \ref{comp-quotient}(a)`, unrelated to Conjecture 6.4.
- **`1203.0946.src` (`NewLinearizationFunctors.tex`, Velasco):** Abstract + `Bogart` contexts read — extends Hom/tensor/Schur functors to general real convex cones; unrelated to Conjecture 6.4.
- **`2009.11836` abstract (live fetch):** projective/injective tensor products of ordered vector spaces; unrelated to Conjecture 6.4.

## 3. Mandatory `api.github.com/search/issues` (`#1194`), Repos, Local Tools, Preprints & Web

- **`api.github.com/search/issues` (`7/7` `200 OK`, `0` collisions):** `'"1111.3880"'` `0`, `'"s00209-012-1053-5"'` `0`, `'"Bogart" "polytope"'` `0`, `repo:the-omega-institute/trureturing "hom-polytope"` `0`, `'"hom-polytope"'` / `'"hom polytope"'` `8` (all unrelated: `TauCetiRoadmapJobs`, `alkahest`, `ooovi/Polyhedral#53`, `sage#28377`, `M2#1501`), `'"mapping polytope"'` `55` (top 10 unrelated).
- **`api.github.com/search/repositories` (`3/3` `200 OK`):** `'"1111.3880"'` `0`, `'"hom-polytope"'` `1` (`marcugu/homebrew-polytope`, 2024), `'"mapping polytope"'` `0`.
- **`tools/novelty_grep.py` (`159` files):** `"1111.3880"` `0`, `"s00209-012-1053"` `0`, `"hom-polytope"` `0`, `"Bogart"` `1` (unrelated Bogart–Fishburn–Isaak–Langley tolerance graphs).
- **Direct snapshot grep (`lluiseriksson-2026-12-19.{md,json}`, `openai_math_*` PR #10 `25d68c0`):** `0` hits for `1111.3880`, `s00209-012-1053`, `hom-polytope`, `mapping polytope`, `bogart`.
- **`tools/isitsolved_watch.py`:** `"hom-polytope"` (`outclaim=2, report=10`) & `"mapping polytope"` (`open=1, outclaim=4, report=16`) — only Hadwiger illumination, Hirsch disproof, Dürer, barcode, cube counts, extension complexity (`0` relevant).
- **Live `api.figshare.com`:** `'hom-polytope'` `0`, `'Bogart hom-polytope'` `0`, `'1111.3880'` `10` (medical/dengue/spinal datasets), `'mapping polytope'` `10` (finite element / pentachoric tower / beta-transform).
- **Live `hexagonmath.org/api/v1/works`:** `'1111.3880'`, `'hom-polytope'`, `'mapping polytope'`, `'Bogart'` — all `total=0, ret=0`.
- **Live Zenodo API (explicit `AND`):** `'"1111.3880"'` `0`, `'"hom-polytope"'` `0`, `'"mapping polytope"'` `0`, `'"Bogart" AND "polytope"'` `1` (`zenodo.25209025`, unrelated integer linear information).
- **Live `tools/arxiv_fetch.py abs 1111.3880 --no-cache`:** confirms `['[v1]', '[v2]', '[v3]']` latest.
- **`search_web` (3 queries):** confirmed *Math. Z.* **273**(3–4):1267–1296 (2013) with **no published erratum or correction** and `0` prior counterexamples/resolutions of Conjecture 6.4.

## 4. Disclosed Gaps (for Gate 3)

- **`tools/arxiv_fetch.py query --no-cache`:** all 3 keyword queries timed out (`25s`) on `export.arxiv.org` — retry in Gate 3.
- **OpenAlex `filter=cites:W3037096842`:** daily IP cap `HTTP 429` (`04:40Z`; `counts_by_year` shows `0` citations in 2024–2026).
- **`S2 ARXIV:1407.6870`:** `HTTP 429` (2nd-hop check — retry in Gate 3).
- **`2009.11836.src`:** `arxiv_fetch.py eprint` failed (`rc=1`; abstract verified cleanly via `abs 2009.11836`).
- **Unread full PDFs:** *Math. Z.* **273** VoR PDF (arXiv `v3` LaTeX verified verbatim), `1802.02176` (quasitoric manifolds), and `1609.00672` (causal inference inflation).
