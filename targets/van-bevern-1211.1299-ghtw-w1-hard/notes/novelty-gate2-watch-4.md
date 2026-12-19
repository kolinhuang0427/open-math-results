# Gate 2 Novelty Audit — `targets/van-bevern-1211.1299-ghtw-w1-hard/` (`watch-4`)

- **Date (UTC):** `2026-12-19T22:22Z–22:25Z`
- **Target:** René van Bevern, Rodney G. Downey, Michael R. Fellows, Serge Gaspers, and Frances A. Rosamond, *"Myhill-Nerode methods for hypergraphs"*, `arXiv:1211.1299v5` (*ISAAC 2013*; *Algorithmica* **73**(4):696–729, 2015, `doi:10.1007/s00453-015-9977-x`), §5 `Conjecture 1` (`conjec`): *`Generalized Hypertree Width` is `W[1]`-hard with respect to the parameter incidence treewidth.*
- **Verdict:** **`PASS` (no prior resolution found across all checked sources)**

## Source-by-Source Receipt

1. **Local `tools/novelty_grep.py` (117 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 10):** `16` lines across `8/117` files — all unrelated (`bermond-thomassen-digons` incidence-tw-2, Szeider `zenodo.24938876`/`24407061` resolution proof complexity, `cslib` PGP base64 noise). Direct `grep` on `lluiseriksson-2026-12-19.md`: `0` hits.
2. **`tools/isitsolved_watch.py query`:** `"1211.1299"`, `"hypertree width"`, `"incidence treewidth"`, `"Generalized Hypertree"` → `0/0/0/0`.
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):** 4 queries (`"generalized hypertree width"`, `"hypertree width incidence treewidth"`, `"1211.1299"`, `"s00453-015-9977-x"`) → `0/0/14 (biomedical/noise)/0`.
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`):** 5 queries (`"hypertree width"`, `"1211.1299"`, `"hypertree decomposition"`, `"generalized hypertree"` → `total=0`; `"incidence treewidth"` → `1` unrelated `hexagon:2612.02931v1` independent-set spectra).
5. **Zenodo (quoted API — retried after Gate 1 `403`):** `"generalized hypertree width"`, `"1211.1299"`, `"s00453-015-9977-x"` → `0/0/0`; `"hypertree width" "incidence treewidth"` → `12` (incl. `10.5281/zenodo.25048668` minimal redundant sets, checked metadata = unrelated; Szeider resolution `24938876`/`24407061`; `log-k-decomp` `7180787`); `"hypertree decomposition" "W[1]"` → top hits unrelated datasets.
6. **GitHub Search API (`/search/repositories`, unauth):** `"hypertree width"` → `3` (`strongani/Ralph-hypertree-width`, `cem-okulmus/softhw-pods25`, `nikhilgeorge98/DBSYS-term-project-addons`, all 2023–2025 tools); `"incidence treewidth"` → `0`; `"1211.1299"` → `1` (`scp035` game mod); `"s00453-015-9977-x"` → `0`.
7. **Crossref & OpenAlex:**
   - `10.1007/s00453-015-9977-x`: *Algorithmica* **73**(4):696–729, `update-to=None, updated-by=None`, `is-referenced-by-count=10`.
   - OpenAlex single-work `W2145238172`: `cited_by_count=22, is_retracted=False` (note `filter=cites:` daily IP cap `429` resets `04:40Z`, mitigated by full S2 + OC coverage below).
8. **Semantic Scholar (both `ARXIV:1211.1299` AND `DOI:10.1007/s00453-015-9977-x`):** **`20/20`, `next=None`** on both (identical sets!). Also `OpenCitations v2` (`10.1007/s00453-015-9977-x`): `9/9` (`OC Meta v1` titles resolved; `1` self-cite + `8` already inside S2 `20/20`).
9. **Full `.src` scans of close citers & Dec 2026 arXiv hits:**
   - `2507.11080.src` (Lanzinger–Razgon–Unterberger, updated `2026-12-03`): `0` hits for `incidence treewidth`, `1211.1299`, `bevern`, `W[1]`, `conjec` (parameterizes by `(k, rank, Δ)`).
   - `2612.15461.src` (*Parameterized Complexity of Cutwidth and Imbalance*, Dec 2026): cites `vanBevernDFGR15` Lemma 4.2 for two-bag construction only; `0` hypertree/ghw hits.
   - `2510.00139.src` (*Myhill-Nerode for hypergraphs and an application to gain-graphic matroids*, 2025/Apr 2026): cites `vBDFGR15` for matroid MSO definability only.
   - `2102.03404.src` (*Maximum Minimal Blocking and Hitting Sets*, 2021): conclusion suggests using `BevernDFGR15` framework only.
   - `2002.05239.src` & `1611.01090.src` (Fischl–Gottlob–Pichler, *JACM* 2021): cite `bevern2015` only for MSO non-expressibility evidence.
   - `2612.20689.src` (*Exact Minimum Fractional-Cover Separator is FPT*, Dec 2026): improves Razgon's `fhw` approximation; `0` hits for `incidence treewidth`, `bevern`, `1211.1299`, `conjec`.
   - `2609.21840.src` (*FPT iff PTIME for Homomorphism Problems...*, Sep 2026): `0` hits for `incidence treewidth`, `1211.1299`, `bevern`, `W[1]-hard`, or computing `ghw`.
10. **Live `tools/arxiv_fetch.py` (`--no-cache`):** `abs 1211.1299` confirms `v5` is latest; 4 cross-domain synonym queries returned `12` unique papers (`0` prior resolutions of `Conjecture 1`).
11. **`search_web`:** 4 queries (`"hypertree width" "incidence treewidth"`, `"generalized hypertree width" "incidence graph" "treewidth"`, `"s00453-015-9977-x"` / `"2507.11080"`, `"Myhill-Nerode methods for hypergraphs"`) → `0` prior resolutions or errata.

## Disclosed Gaps (for Gate 3)
- `OA filter=cites:` daily IP cap `429` (resets `04:40Z`; single-work `OA` `200 OK`, `S2 20/20 next=None`, `OC 9/9`).
- *ISAAC 2013* exact chapter DOI was not resolved (guessed `_51` was a different chapter); check the *ISAAC 2013* LNCS chapter DOI/citers in Gate 3 if desired.
- Paywalled VoR PDFs (*Algorithmica* 2015, *JACM* 2021, `10.1007/s00453-022-01036-5`, `10.1109/AIxSET65682.2025.00034`) and `10.4230/LIPIcs.IPEC.2019.20` (hypergraph cutwidth) / `10.14279/DEPOSITONCE-4131` (van Bevern PhD thesis) were cleared via metadata/titles/preprints, not read byte-for-byte.
