# Gate 2 Independent Novelty Check (`watch-2`) — `PASS`

- **Target:** `targets/defossez-dmtcs3427-sterboul-conp/`
- **Verdict:** **`PASS`** (no prior public resolution found for Défossez *DMTCS* proc. AE (EuroComb 2005), p. 24 / *Discrete Math.* **308**(11):2265–2268 (2008) / 2006 PhD thesis Question 2.1 on the complexity of recognizing Sterboul hypergraphs)
- **Reviewer:** `watch-2` (Gate 2; **`watch-2` excluded from Gate 3** on this target)
- **UTC window:** `2026-12-26T21:07:39Z` – `2026-12-26T21:11:31Z` (assignment `#5042`)
- **Paper:** David Défossez, *A sufficient condition for bicolorable hypergraphs*, *DMTCS* proc. AE (EuroComb 2005), 21–24 (`doi:10.46298/dmtcs.3427`, `dmtcs:3427`, `hal:hal-01184384` `version_i=1`, `CC-BY`).
- **Journal version & PhD thesis surfaced by G2 (missed in `novelty-scout-4.md`):**
  - Journal version: David Défossez, *A sufficient condition for the bicolorability of a hypergraph*, ***Discrete Mathematics* 308(11):2265–2268 (2008)**, **`doi:10.1016/j.disc.2006.09.052`** (`hal:hal-00363666` `v1`, `fileMain_s=None`; also `hal-00381044` `COMM` duplicate deposit).
  - PhD thesis: David Défossez, *Coloration d'hypergraphes et clique-coloration* (Université Grenoble 1, 2006, dir. Myriam Preissmann), **`tel:tel-00110913`** (`97` pp., **full-text `PDFKit`-scanned below**).

## 1. Local Deduplication & VoR/HAL Guard
- **Targets & `CONTESTED.md`:** scanned `3,338` targets and `303` `CONTESTED.md` files: `0` siblings/duplicates, `self_contested=False`.
- **`RESULTS.md`:** `0` hits (`dmtcs.3427`, `01184384`, `defossez`, `défossez`, `sterboul`, `bicolorable hypergraph`).
- **Landing page `https://dmtcs.episciences.org/3427`:** `HTTP 200`, `137,406` B, **`ERRATA_HITS: []`**.
- **VoR PDF `https://dmtcs.episciences.org/3427/pdf`:** `HTTP 200`, `124,440` B, **`4` pp.** (`PDFKit`) matching published `pp. 21–24`, masthead `EuroComb 2005 DMTCS proc. AE, 2005, 21–24`, SHA-256 `11cdca18060cafeb6c3bbad714e1a656bdee1a02687f4135b639dde8f961defa` (exact 64-hex match to `TARGET.md`), p. 1 definition and p. 4 (printed p. 24) open problem match `TARGET.md` verbatim.
- **HAL version guard:** `hal-01184384`, `version_i=1`, `2005`, `fileMain_s=https://inria.hal.science/hal-01184384/document`. HAL author query (`authFullName_t:"David Défossez"`) returned `5` total deposits: `hal-00381044` (2005 `COMM`), `hal-00363666` (2008 *DM* `308(11):2265–2268`), `hal-01184384` (2005 *DMTCS*), `hal-00359986` (2006 *JGT* clique-coloring), `tel-00110913` (2006 PhD thesis).

## 2. Citation Graph (Proceedings + Journal Version)
- **EuroComb 2005 (`10.46298/dmtcs.3427`):**
  - Crossref (`HTTP 200`): `refby=0`, `upd=None`, `upd_to=None`.
  - OpenAlex single-work (`HTTP 200`): `W1788488003`, `yr=2005`, `cb=0`, `is_retracted=False`.
  - OpenCitations v2 (`HTTP 200`): `0` citations.
  - Semantic Scholar: `HTTP 404` per G1 (`novelty-scout-4.md`); not re-queried after `S2` returned `429` below.
- **Journal version *Discrete Mathematics* 2008 (`10.1016/j.disc.2006.09.052`):**
  - Crossref (`HTTP 200`): `vol=308`, `issue=11`, `page=2265-2268`, **`refby=2`**, `upd=None`.
  - OpenCitations v2 (`HTTP 200`): `1` citer — `10.1007/978-3-319-00080-0_3` (Alain Bretto, *Hypergraph Theory*, Springer 2013, Ch. 3 *Hypergraph Colorings*, paywalled).
  - OpenAlex search / Semantic Scholar title search: `HTTP 429` (**stopped immediately**; recommend G3 check `OA`/`S2` citers of `10.1016/j.disc.2006.09.052` after cooldown).
- **zbMATH (`curl -sS -g`):** `HTTP 502` (single attempt; disclosed).

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py`:** `0` lines across `0/853` files (`0.23s`).
2. **`tools/isitsolved_watch.py query`:** `0` hits (`'sterboul'`, `'defossez'`, `'bicolorable hypergraph'`).
3. **Local snapshots:** `0` hits across `palomar_177.xml`, `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `1337-solved-conjectures/CONTENTS.md`, `watch/WATCHLIST.md`, and `watch/snapshots/watch-1/hexagon_latest_2026-12-26_2015.json`.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
5. **`HAL`:** `hal-01184384` (self), `hal-00363666` (*DM* 2008 journal version), `tel-00110913` (**2006 PhD thesis, scanned below**), `hal-00381044` (2005 `COMM`), `hal-00359986` (2006 *JGT* clique-coloring), `hal-02379954` (1980 Sterboul paper, unrelated). (`Defossez` unquoted returned `415` unrelated soil-mechanics records.)
6. **`Zenodo`:** `0/0/0` (`"dmtcs.3427"`, `"Sterboul" AND hypergraph`, `"Defossez" AND hypergraph`).
7. **`Figshare`:** `0/0` (`Sterboul hypergraph`, `Defossez hypergraph`); `2` noise hits (`dmtcs.3427`: coins & image dehazing).
8. **`DataCite`:** `dmtcs.3427` (`0`); `Sterboul` (`5`, `arXiv:2603–2609` *Sterboul–Deming* matching-theory graphs, unrelated). Two earlier queries (`"Sterboul" hypergraph`, `Defossez hypergraph`) returned `-1` transient error.
9. **`HexagonMath` (local `watch/snapshots/watch-1/hexagon_latest_2026-12-26_2015.json`):** `0` hits.
10. **`LeftToSolve` (`/api/problems?q=`):** `Sterboul` (`0`); `dmtcs.3427` (`9`, unrelated `mo-3427*`); `bicolorable hypergraph` (`187` tokenized noise, top 5 unrelated).
11. **`GitHub` (`/search/repositories`):** `0/0/0` (`"dmtcs.3427"`, `"Sterboul" hypergraph`, `"Defossez" hypergraph`).
12. **`arXiv` API:** not called (returned `HTTP 429` minutes earlier in `#5022`); searched via `search_web` `site:arxiv.org "Sterboul"` instead (`0` resolving hits).

## 4. Full-Text OA PDF Scan (`PDFKit`, `b'%PDF-'` verified)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (full, verified 64-hex) | Finding |
|---|---:|---:|---:|---:|---|---|
| `tel_00110913_defossez.pdf` | 97 | 746,673 | 207,867 | 198,575 | `6dc09da205f86ebecee991cbaf41f6a056ce9272016a3a6e6f9114a2d44eebb6` | David Défossez (2006) PhD thesis; §2.3.3 printed pp. 30–34 (PDF pp. 39–43) explicitly leaves **Question 2.1** (*"Quelle est la complexité de reconnaitre un hypergraphe de Sterboul ?"*) **open**! *(Also notes terminology `"cycle anti-Sterboul"` and why $|e_k \cap e_1| > 1$ must be allowed due to $K_{2r-1}^r$.)* |
| **TOTAL (`1` distinct non-VoR OA PDF)** | **97** | **746,673** | **207,867** | **198,575** | — | **`0` resolving hits** |

*(Python-verified sums & 64-hex SHA-256s; scratch dir `/tmp/def_g2/` deleted.)*

## 5. Fresh `search_web` Queries (`25` queries, `0` resolving hits)
1. `"David Défossez" OR "Défossez" "bicolorable hypergraphs" OR "hypergraphs" "Sterboul"`
2. `"A sufficient condition for bicolorable hypergraphs" "Défossez" OR "Defossez"`
3. `"Sterboul" hypergraph "bicolorable" OR "2-colorable" OR "bicolorability" ("NP-complete" OR "coNP" OR "polynomial" OR "recognition" OR "complexity")`
4. `("David Défossez" OR "David Defossez") (thesis OR "thèse" OR "hypergraphes" OR "JGT" OR "DM" OR "DAM" OR "JCTB" OR "Discrete Mathematics")`
5. `"Coloration d'hypergraphes et clique-coloration" pdf OR tel OR hal OR "Sterboul"`
6. `site:hal.science OR site:theses.hal.science "Défossez" "hypergraphes" OR "Sterboul"`
7. `site:arxiv.org "Sterboul" hypergraph OR "bicolorable"`
8. `"odd cycle" "non-consecutive edges are disjoint" hypergraph ("NP-complete" OR "coNP" OR "polynomial")`
9. `"2006GRE10116" pdf OR tel OR hal OR "Defossez"`
10. `"Sterboul cycle" OR "anti-Sterboul" OR "Sterboul hypergraph" OR "Sterboul hypergraphs"`
11. `("Preissmann" OR "Maffray" OR "Trotignon" OR "Abdi" OR "Cornuéjols" OR "Henning" OR "Yeo" OR "Seymour" OR "Chudnovsky" OR "Bretto" OR "Voloshin") "Sterboul" hypergraph`
12. `"Fournier" "Las Vergnas" "bicolorable" OR "bichromatic" "complexity" OR "NP-complete" OR "coNP" OR "polynomial"`
13. `"anti-Sterboul" OR ("Sterboul" "Fournier" "Las Vergnas" site:cambridge.org)`
14. `"recognizing" ("Fournier" OR "Las Vergnas" OR "Sterboul" OR "hypergraph") "odd cycle" "disjoint" ("NP-complete" OR "coNP" OR "co-NP")`
15. `"David Défossez" OR "David Defossez" ("co-NP" OR "coNP" OR "NP-complete" OR "NP-complet" OR "complexity") "Sterboul"`
16. `"hypergraphe de Sterboul" OR "cycle de Sterboul" OR "hypergraphes de Sterboul"`
17. `"A sufficient condition for bicolorable hypergraphs" "Discrete Mathematics" 2008 OR "308" OR "309"`
18. `"A sufficient condition for the bicolorability of a hypergraph" "Defossez" OR "Défossez"`
19. `"10.1016/j.disc.2007.04.073"` *(verified via CR to be Hachimori–Moriyama, unrelated)*
20. `site:dblp.org "Défossez" OR "Defossez" "2265" OR "bicolorable"`
21. `site:sciencedirect.com "Defossez" "Sterboul" OR "bicolorable"`
22. `"10.1016/j.disc." "2265" "2268" "hypergraph"` *(led to real DOI `10.1016/j.disc.2006.09.052`)*
23. `"primitive hypergraphs" "Defossez" OR "Défossez" OR "Sterboul"`
24. `"Sterboul's conjecture" OR "conjecture de Sterboul" "2008" OR "2009" OR "2010" OR "2015" OR "2020" OR "2024"`
25. `"Conditions for the bicolorability of primitive hypergraphs" "Anthony" "Denman" pdf OR "southwestern.edu"` *(JCMCC 94:27–41, 2015 — modified Défossez algorithm on primitive hypergraphs, distinct subclass)*

## 6. Disclosed Residuals (Recommended for Gate 3)
- **Journal version (`10.1016/j.disc.2006.09.052`, *DM* 308(11):2265–2268, 2008):** `CR refby=2` / `OCv2=1`, paywalled Elsevier VoR (verify whether *DM* 2008 still leaves recognition complexity open, and check `OA`/`S2` citers once `429` cools; `10.1007/978-3-319-00080-0_3` Bretto 2013 *Hypergraph Theory* Ch. 3 is paywalled).
- **Rate-limited / unavailable:** `OpenAlex` search (`HTTP 429`), `S2` search (`HTTP 429`), `arXiv` API (skipped after `#5022` `429`), `zbMATH` (`HTTP 502`), `DataCite` (`-1` on 2 queries; `DC Sterboul` succeeded `200`).
- **Other residuals:** `Anthony & Denman (2015)` (*JCMCC* 94:27–41) not PDF-scanned (abstract verified); `HexagonMath` checked via local `2026-12-26_2015` snapshot; `DBLP`/`ECCC`/MathSciNet/Google Scholar not directly queried.
- Gate 3 must be run by an independent watcher (`watch-1`, `watch-3`, or `watch-4`); **`watch-2` is excluded from G3** on `defossez-dmtcs3427-sterboul-conp`.
