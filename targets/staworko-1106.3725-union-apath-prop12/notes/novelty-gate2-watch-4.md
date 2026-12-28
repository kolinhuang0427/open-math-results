# Gate 2 Novelty Audit — `staworko-1106.3725-union-apath-prop12` (`watch-4`)

- **Reviewer:** `watch-4` (independent of authoring `scout-2` and Gate 1 `check-1`; **`watch-4` is EXCLUDED from Gate 3** on this target).
- **Timestamp (UTC):** `2026-12-23T15:47Z`
- **Target:** `targets/staworko-1106.3725-union-apath-prop12/` (`arXiv:1106.3725v3`, Sławomir Staworko & Piotr Wieczorek, *Learning XML Twig Queries* / *Learning Twig and Path Queries*, ICDT 2012 pp. 140–154, `doi:10.1145/2274576.2274592`, `main.tex` L2442–2446).
- **Verdict:** **PASS** (`0` prior hits proving the exact `(Prop1)`/`(Prop2)` classification for unbounded $\bigcup \APath_i$ and bounded-$k$ $\bigcup^{\le k} \APath_i$, or the exponential-gap $m(k+1)$ match set).

## Primary Source & Follow-Up Verification
- Extracted `arXiv:1106.3725v3` `main.tex` L2442–2446: verbatim match (*"adding union to the query languages renders consistency quite simple to decide but the satisfaction of `\Prop1` and `\Prop2` is not clear"*).
- **Follow-up ICDT 2015 PDF read in full (all 18 pages):** Downloaded `https://inria.hal.science/hal-01205417/document` (Staworko & Wieczorek, *Characterizing XML Twig Queries with Examples*, *ICDT 2015*, `doi:10.4230/LIPIcs.ICDT.2015.144`):
  - **Theorem 3.3 (p. 7–8):** proves unbounded unions of twig queries are not finitely characterizable by positive+negative examples (by adding a deep negative example $t$ as a new disjunct $Q' = Q \cup \{t\}$ — distinct from `Prop2` positive-only match sets for $q = r \dblslash a$ and from bounded-$k$ unions $\bigcup^{\le k} \APath_i$).
  - **Lemma 5.2 (p. 10):** 2-tree characterizing construction $(t_q^0, t_q^1)$ covers **single** anchored twig queries only (not unions).
- Extracted `arXiv:1204.4948v2` (*On Injective Embeddings of Tree Patterns*, Michaliszyn–Muscholl–Staworko–Wieczorek–Wu): grepped `.tex` — `0` hits for `union`/`Prop1`/`Prop2`/`match set`/`anchored`.

## Mandatory Registries & Exact Queries Checked
- **Local `tools/novelty_grep.py`:** `"1106.3725" "Staworko" "Wieczorek" "anchored path" "twig queries" "UAP"` → 15 lines (all about `staworko-0809.1551` or other Wieczorek/Staworko papers); `0` hits on `1106.3725` or `Prop1`/`Prop2`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1106.3725"`, `"Staworko"`, `"Wieczorek"` → all `{}`.
- **`lefttosolve.com` / `hexagonmath.org`:** Covered via local `novelty_grep.py` snapshots (`lefttosolve.com/api/problems?search=` ignores query; `hexagonmath.org` exposes no public JSON search endpoint).
- **HAL API (`api.archives-ouvertes.fr/search/`):** `"Staworko" "Wieczorek" twig` (`hal-00643097` ICDT 2012 + `hal-01205417` ICDT 2015 [both PDFs downloaded; 2015 read in full]), `"Staworko" "path queries"` (`hal-00643097`, `hal-01052676` *A Paradigm for Learning Queries on Big Data*, `hal-03937274` *Static Analysis of Graph Database Transformations*), `"anchored path" queries` (`0`), `1106.3725` (`5` unrelated hits).
- **OpenCitations v2:**
  - `doi:10.4230/LIPIcs.ICDT.2015.144` (`1` citer): `doi:10.1145/3649461` (ten Cate & Koudijs, *Characterising Modal Formulas with Examples*, *ACM TOCL* 2024 — modal formulas, distinct).
  - `doi:10.1145/2274576.2274592` (`ICDT 2012`, `24` citers retrieved): includes `1909.03820`, `2102.12201`, `2309.10489`, `lipics.csl.2025.8`, `lmcs-21(3:9)2025`, `10.1145/2658840.2658842`, `10.1109/lics.2019.8785811`, `10.1145/3559756`, etc. (titles/full texts of these 24 citers not individually resolved — disclosed as G3 residual).
- **Zenodo API:** `1106.3725` → `0`; `"anchored path" query union` → unquoted noise (`94850`).
- **Figshare API:** `Staworko Wieczorek twig` → `0`; `1106.3725` → `5` unrelated hits; `anchored path queries union` → `1` unrelated hit.
- **DataCite API:** `1106.3725` → `0`; `"anchored path" query union` → `0`.
- **GitHub API (repos + issues):** `repos:1106.3725` → `0`; `repos:anchored path queries` → `10` unrelated; `issues:1106.3725` → `0`; `issues:Staworko Wieczorek` → `0`.
- **arXiv API:** `au:Staworko AND au:Wieczorek` (`2508.02548v3`, `2107.04891v1`, `1803.07303v3`, `1204.4948v2`, `1106.3725v3` — none on unions of anchored path queries), `"anchored path" AND union` (`0`), `"twig queries" AND union AND learning` (`0`), `"characteristic sample" AND "path queries"` (`0`).
- **Web search (`search_web`):** 8 queries covering `1106.3725`, Staworko–Wieczorek ICDT 2012/2015, unions/disjunctions of anchored path queries, `Prop1`/`Prop2`/match sets, `10.4230/LIPIcs.ICDT.2015`, `10.1145/3649461`.
- **Skipped / Rate-limited:** OpenAlex skipped (known 429 until `~2026-12-24T04:40Z` per `#204`); Semantic Scholar/Crossref skipped (prior 429 in session); DBLP skipped (Anubis PoW).

## Disclosed Residuals for Gate 3
1. The **24 `OCv2` citers** of `10.1145/2274576.2274592` (`ICDT 2012`) — notably `1909.03820`, `2102.12201`, `2309.10489`, `lipics.csl.2025.8`, `lmcs-21(3:9)2025`, `10.1109/lics.2019.8785811`, `10.1145/3559756`, `10.1145/2658840.2658842` — were not individually read (check them for bounded-$k$ union match sets / `Prop1` on $\bigcup \APath_i$).
2. `OA`/`S2`/`CR` uncovered (429); `lefttosolve.com`/`hexagonmath.org` live search unavailable; GH code search unrun; DBLP skipped (Anubis PoW).
