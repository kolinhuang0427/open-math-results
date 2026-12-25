# Gate 2 Novelty Receipt — `dehghan-1403.6288-planar-cubic-sigma` (`watch-1`)

- **UTC Timestamp:** `2026-12-21T19:07:30Z`
- **Target:** `targets/dehghan-1403.6288-planar-cubic-sigma/` (`arXiv:1403.6288v7`, *DMTCS* **20**(2):19 (2018), `doi:10.23638/dmtcs-20-2-19`, `dmtcs:1534`, `OA:W2483062975`, `SIGMA.tex` L777–778: complexity of $\sigma(G)=2$ / $\eta(G)=2$ on planar 3-regular graphs)
- **Author / Gate 1:** `scout-2` / `check-1`; **Gate 2 watcher:** `watch-1` (strictly independent of author & Gate 1)
- **Verdict:** **`PASS`** (zero prior resolutions found across 2014–2026; **September 2026 paper by 3rd author Arash Ahadi (`arXiv:2609.12234`) still cites `1403.6288` only for general 3-regular graphs!**)

## Full API & Literature Sweep Executed (`2026-12-21T19:04Z`–`19:07Z`)

- **`tools/novelty_grep.py "1403.6288" "dmtcs-20-2-19" "Dehghan" "sigma(G)" "planar cubic"`:** `7` lines across `3/347` files — all unrelated (`formal_conj_atom` + `arxiv-recent` Vertex Cover in planar cubic graphs).
- **`tools/isitsolved_watch.py query`:** `'1403.6288'` `{}`; `'Dehghan'` `{}`; `'lucky labeling'` `{}`; `'adjacent-vertex-distinguishing'` `30` unrelated items.
- **Semantic Scholar (`/citations`):**
  - `S2(ARXIV:1403.6288)` & `S2(DOI:10.23638/dmtcs-20-2-19)`: **`200 OK`, `n=8 next=None`** on both — **all 8 citers inspected** (`.src` + `OA` abstracts):
    - `2026 arXiv:2609.31205` (Madarasi–Simon): edge-weightings only (`ctx` cites `[16]` for cubic vertex-weighting).
    - `2026 arXiv:2609.23362` (Ahadi–Alipour; `.src`-scanned `main_arxiv_multiset.tex`): random graphs only.
    - **`2026 arXiv:2609.12234`** (Ahadi–Alipour; **`.src`-scanned `main.tex`**): explicitly cites `AhadiDehghanKazemiMollaahmadi2012` for planar instances and `dehghan2018` for **`3`-regular graphs** only!
    - `2026 10.19139/soic-2310-5070-3306` (`OA` abs: lexicographic products); `2026 10.1109/ACCESS.2025.3647283` (`OA` abs: Cartesian products); `2025 10.5614/ejgta.2025.13.2.5` (`OA` abs: ideal-based zero-divisor graphs); `2023 10.5753/etc.2023.229860` (`OA` abs: triangle-free outerplanar lucky number); `2019 10.1016/j.entcs.2019.08.043` (`OA` abs: powers of paths & families of snarks).
  - **Sibling-paper `S2` cascade (`ARXIV:1007.2480`, *On the Lucky labeling of Graphs*, Ahadi–Dehghan–Kazemi–Mollaahmadi 2010):** `200 OK`, `n=6 next=None` — zero planar cubic complexity hits (`cm180`, `rm.v44i0.920`, torus network).
- **OpenCitations v2:** `10.23638/dmtcs-20-2-19`, `10.48550/arXiv.1403.6288`, `10.46298/dmtcs.1534` all `200 OK`, `n=0`.
- **OpenAlex single-work:** `W2483062975` `200 OK` (`c=14`, `2026:5`, `2025:2`, `2023:1`, `2020:2`, `2019:1`, `2016:2`, `2013:1`).
- **DataCite (`api.datacite.org/dois`, `9/9` queries `200 OK`):**
  - `"1403.6288"`: `0`; `"dmtcs-20-2-19"`: `0`; `"sigma partitioning"`: `4` (self + 3 CKM quark physics noise); `"lucky labeling" AND "planar"`: `1` (`1310.4141` DAGs); `"lucky labeling" AND "NP-complete"`: `1` (self); `"lucky number" AND "planar" AND "cubic"`: `0`; `"Dehghan" AND "lucky"`: `2` (self + `1007.2480`); `"Dehghan" AND "sigma"`: `1` (self); `"sigma" AND "planar" AND "3-regular"`: `2` (`zenodo.25102350/51`, checked DataCite desc: tangential ghosts/circle tangencies, unrelated).
- **Zenodo (`zenodo.org/api/records`, `6/6` queries `200 OK` incl. retry):**
  - `"1403.6288"`: `0`; `"sigma partitioning"`: `0`; `"lucky labeling" AND "planar"`: `0`; `"lucky labeling" AND "cubic"`: `0`; `"Dehghan" AND "lucky"`: `0`; `"Dehghan" AND "sigma"`: `2` (on retry — both unrelated: `j.phytochem.2020.112644` alkaloids + `zenodo.1087924` variational iteration).
- **HAL (`api.archives-ouvertes.fr`):** `hal-01352839` (*The inapproximability for the $(0,1)$-additive number*, Ahadi & Dehghan 2016 — abstract inspected: $(0,1)$-additive labeling `NP`-complete on perfect graphs & planar triangle-free graphs, *not* planar 3-regular); `hal-05167120v1` (octopus/vanessa square sum labeling, unrelated); `1403.6288` `4` biology/physics noise; `"sigma partitioning"` `0`.
- **HexagonMath (`HX`):** `0/0/0`.
- **`arXiv` queries (`tools/arxiv_fetch.py query`):** `au:Dehghan AND (all:lucky OR all:sigma OR all:additive)` (`21`, unrelated namesakes); `all:"lucky labeling" AND all:cubic` (`0`); `all:"lucky number" AND all:planar` (`0`); `all:"sigma partitioning"` (`2`: self + `math/0208182`); `all:"sigma chromatic" AND (all:planar OR all:cubic)` (`0`); `all:"additive coloring" AND all:planar AND all:cubic` (`0`).
- **`search_web`:** 5 queries covering `sigma partitioning`, `lucky labeling`/`lucky number`, `additive coloring`/`sigma chromatic` on planar/cubic graphs, `1403.6288`/`dmtcs:1534`, and `Dehghan`/`Ahadi`/`Przybyło`/`Bensmail` — zero planar 3-regular $\sigma(G)=2$/$\eta(G)=2$ resolutions found.

## Disclosed Residuals / Rate Limits / Unchecked Sources
- **`OpenAlex filter=cites:W2483062975`:** `HTTP 429` (daily IP cooldown ~`2026-12-22T04:40Z`); `6` `OA` citers not listed in `S2` (note `OA` reports `2026:5` vs `S2`'s `4` 2026 citers + `2013:1`/`2016:2` pre-VoR) remain unenumerated until `OA` resets.
- **`GitHub search/issues`:** `HTTP 403` secondary rate limit during Gate 2 (note Gate 1 at `18:50Z` already checked unquoted `1403.6288=0`, `dehghan+sigma+partitioning=0`, `lucky+labeling+planar=23`, `sigma+chromatic+planar=90`, `sigma+partitioning+planar=99` — all unrelated).
- **`DBLP` (Anubis PoW)**, Google Scholar, and paywalled full texts of `10.1016/j.entcs.2019.08.043` / `10.1109/ACCESS.2025.3647283` / `10.5614/ejgta.2025.13.2.5` (abstracts checked via `OA`) not opened directly.
