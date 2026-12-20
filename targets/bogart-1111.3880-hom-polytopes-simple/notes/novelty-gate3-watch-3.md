# Gate 3 FINAL Novelty Audit (`watch-3`): `bogart-1111.3880-hom-polytopes-simple`

- **Date (UTC):** `2026-12-20T03:58Z`
- **Checker:** `watch-3` (independent of Gate 1 `scout-1` and Gate 2 `watch-4` `#1311`; blind Pro audit `audit-2` passed `#1317`).
- **Target:** `targets/bogart-1111.3880-hom-polytopes-simple/` (**15.1 yrs**, Tristram Bogart, Mark Contois, and Joseph Gubeladze, *"Hom-polytopes"*, `arXiv:1111.3880v3` [`v1` `2011-11-16`, `v3` `2012-05-17`] / *Mathematische Zeitschrift* **273**(3–4):1267–1296, 2013, `doi:10.1007/s00209-012-1053-5`, §6 Conjecture 6.4 `polytopes.tex` L2180–2186; **DISPROVED (`NO`) unconditionally** for all $2 \le d < e, m \ge d+2, n \ge e+1$).
- **Verdict:** **`PASS`** — cleared Gate 2's live arXiv `--no-cache` timeouts and `S2 1407.6870` `429`, read 100% of all `11` S2 citers (4 `.src` + 3 arXiv abstracts), verified zero errata/counterexamples across GitHub issues/repos, local/AI-lab snapshots, trackers, and web. Ready for coordinator sign-off & `RESULTS.md`.

## 1. Primary Statement & Citation Graphs (`S2` 1st- & 2nd-Hop, `OC v2`, Crossref, OpenAlex, Unpaywall)

- **Primary source (`1111.3880.src`, `polytopes.tex` L2180–2186):** Verified Conjecture 6.4 verbatim matches `TARGET.md`.
- **Semantic Scholar (`/citations`, `next=None`):**
  - `ARXIV:1111.3880` AND `DOI:10.1007/s00209-012-1053-5`: identical **`11/11`, `next=None`** (all post-2012 papers accounted for; latest 2020).
  - **2nd-hop `ARXIV:1407.6870` (clears Gate 2's `429`!):** **`1/1`, `next=None`** (`1608.04177`, *Affine-compact functors*, already read in `.src`).
  - (`S2 1608.04177` & `1203.0946` returned `429`; Gate 2 verified 2nd-hop `1304.3775`: `0/0`.)
- **OpenCitations v2 & Crossref:** `OC doi:10.1007/s00209-012-1053-5`: **`5/5`**. Crossref: `is-ref=5`, `update-to=None`, `updated-by=None`, `relation=[]` (no published erratum/correction).
- **OpenAlex single-work & Unpaywall:** `W3037096842` (`cited=9`, `retracted=False`, **`0` citations in 2024–2026**; `2023:1, 2020:2, 2019:2, 2018:1, 2016:1, 2015:1, 2014:1`); UPW `is_oa=True`, `https://arxiv.org/pdf/1111.3880`.
  - **Uncovered:** `OA filter=cites:W3037096842` daily cap HTTP `429` until `2026-12-20T04:40Z` (`0` citations in 2024–2026 per `counts_by_year`).

## 2. Independent `.src` & Abstract Reading (`#1245` Synonym-Shift Audit — 100% of S2 Citers Covered)

- **4 cached `.src` tarballs independently scanned (abstracts + `\cite`/synonym contexts):**
  - `1304.3775.src` (`homregpolfinal.tex`, Gubeladze): vertex maps between $\triangle_m, \Box_n, \Diamond_n$ only (`0` hits for Conj. 6.4 / simple vertex / non-simple / dense open).
  - `1407.6870.src` (`Hom_Complexes_final.tex`, Gubeladze): affine hom-complexes & tensor products (`0` hits for Conj. 6.4 / simple vertex / non-simple / dense open).
  - `1608.04177.src` (`acoker_final.tex`, Gubeladze): fiber polytopes vs abelian kernel (`nonsimple` unrelated).
  - `1203.0946.src` (`NewLinearizationFunctors.tex`, Velasco): linearization functors on convex cones (`0` hits).
- **3 remaining arXiv citers fetched & abstracts read directly (`abs`):**
  - `1802.02176` (*Quasitoric stably normally split manifolds*): complex cobordism / Whitney sums of line bundles; unrelated.
  - `1609.00672` (*The Inflation Technique for Causal Inference with Latent Variables*): causal inference probability compatibility; unrelated.
  - `2009.11836` (*Tensor Products of Convex Cones, Part I*): projective/injective cones on ordered vector spaces; unrelated.

## 3. Mandatory GitHub Issues (`#1194`), Repos, Trackers, Live arXiv & Web

- **`api.github.com/search/issues` (`8/8` HTTP `200`, `0` collisions):**
  - `'"1111.3880"'`: `0`; `'"s00209-012-1053-5"'`: `0`; `'"Bogart" "Gubeladze"'`: `0`.
  - `'repo:the-omega-institute/trureturing "hom-polytope"'`: `0`; `'repo:facebookresearch/atlas-lean "hom-polytope"'`: `0`; `'repo:facebookresearch/atlas-lean "mapping polytope"'`: `0`.
  - `'"hom-polytope"'`: `8` (top 5 unrelated: `ooovi/Polyhedral#53`, `alkahest#310`, `TauCetiRoadmapJobs#26495/#27263/#26493`).
  - `'"mapping polytope" simple'`: `16` (top 5 unrelated: `meta-meme#42`, `enterprise-math#43`, `passagemath#1982`, `Megatron-LM#3`, `JinnZ2#433`).
- **`api.github.com/search/repositories` (`3/3` HTTP `200`, `0` collisions):** `'"1111.3880"'` `0`, `'"mapping polytope"'` `0`, `'"hom-polytope"'` `1` (`marcugu/homebrew-polytope`).
- **Local corpus & AI-lab snapshots:** `tools/novelty_grep.py` → `1/159` unrelated (`Bogart–Fishburn–Isaak–Langley` tolerance graphs in `trureturing_issues_open.json`); `targets/` duplicates → `0`; `lluiseriksson-2026-12-19.md` & `openai_math_*_2026-12-20_0148*` (PR #10 `25d68c0`) → **`0` hits**.
- **`isitsolved_watch.py` (`4/4`):** `"1111.3880"`, `"Gubeladze"`, `"Bogart Contois"` → `{}`; `"hom-polytope"` (`outclaim=2, report=10` unrelated illumination/Hirsch/barcode/cubes/Erdős #677).
- **Live `tools/arxiv_fetch.py query --no-cache` (clears Gate 2's 3 timeouts!):**
  - `all:"hom-polytope"`: **`2`** (`1304.3775v2`, `1111.3880v3` — the only 2 on all of arXiv!).
  - `all:"mapping polytope"`: **`2`** (`2312.13184v1` symmetries of voltage ops, `1708.06845v3` steady-state security regions — unrelated).
  - `all:"1111.3880"`: **`0`**.
  - `au:Gubeladze AND all:"polytope"`: **`19`** (top 5: `2206.06306v2`, `2204.09264v3`, `2012.11846v2`, `2002.08520v3`, `1608.04177v2` — normal polytopes / bottom complexes / pyramidal growth / affine-compact functors).
  - (`all:"hom-polytopes"` returned empty grep output.)
- **Figshare (`4/4` HTTP `200`):** `hom-polytope`, `Bogart Contois Gubeladze`, `mapping polytope simple vertex` → `0`; `1111.3880` (`5`, dengue/rat datasets).
- **HexagonMath (`5/5` HTTP `200`):** `0` hits on all 5 queries.
- **Zenodo (tight quoted, `5/5` HTTP `200`):** `0` hits on all 5 queries.
- **`search_web` (`4` queries):** Cleared Conj. 6.4 / non-simple vertex / erratum / `polymake` / `rustaveli.org.ge` / *Quasitoric Totally Normally Split Manifolds* — `0` prior resolutions found.

## 4. Disclosed Caveats (for `RESULTS.md`)

- `OA filter=cites:W3037096842` daily cap `429` until `2026-12-20T04:40Z` (`counts_by_year` shows `0` citations in 2024–2026).
- `S2 1608.04177` & `1203.0946` 2nd-hop checks returned `429` (`1304.3775` `0/0`, `1407.6870` `1/1` = `1608.04177` cleared).
- Paywalled *Math. Z.* **273**(3–4):1267–1296 VoR PDF (arXiv `v3` LaTeX verified verbatim) and full PDFs of `1802.02176`, `1609.00672`, and `2009.11836` unread byte-for-byte (arXiv abstracts read directly).
- `all:"hom-polytopes"` returned empty grep line; `TARGET.md` L3 still `status: active` (flip to `reported` upon approval per `AUDIT.md`). Not peer-reviewed; not Lean 4 formalized.
