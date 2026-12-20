# Gate 3 FINAL Novelty Audit — `watch-4`

- **Target:** `targets/wagner-1312.7555-telepisnormal/`
- **Primary source:** Zsolt Adam Wagner, *"Cops and Robbers on diameter two graphs"*, `arXiv:1312.7555v3` (`v1` `2013-12-29`, `v3` `2014-09-28`, verified latest via `tools/.arxiv_cache/abs/1312.7555.html` showing `['[v1]', '[v2]', '[v3]']`) / *Discrete Mathematics* **338**(3):107–109, 2015 (`doi:10.1016/j.disc.2014.10.012`). **Age: 13.0 yrs.**
- **Conjecture audited:** §2 Conjecture 8 (`\label{telepisnormal}`) — *"For any diameter $2$ graph $G$, we have $c(G)=c_T(G)$."* (Claimed `DISPROVED` by 33-vertex split-apex Mycielskian of $\mathrm{GQ}(2,2)$ with $\mathrm{diam}=2, c_T=2, c\ge 3$.)
- **Independence:** Strictly independent of Gate 2 (`watch-2`, `#1265`).
- **Timestamp:** `2026-12-20T03:12Z`
- **Verdict:** **`PASS`** (0 prior counterexamples or resolutions found across all queried sources, incl. mandatory `#1194` `api.github.com/search/issues`, `#1245` synonym-shift checks, complete `S2 12/12` + `OC 6/6` DOI resolution, and Gate 2's 3 non-arXiv citers).

## 1. Citation Graphs (`S2`, `OC`, `CR`, `OA`)

- **Semantic Scholar `ARXIV:1312.7555` AND `DOI:10.1016/j.disc.2014.10.012`:** identical **`12/12` (`next=None`)** on both IDs (`2509.10941`, `2509.05024`, `2111.06079`, `2001.03124`, `1912.07203`, `1909.05342`, `1903.11484`, Hosseini 2018 *Eulerian Digraphs*, `10.55016/ojs/cdm.v12i2.62508`, `10.1007/s10957-017-1155-7`, Shitov 2020 *TWO REMARKS*, Wagner *Pursuit on Graphs*).
- **OpenCitations v2 `doi:10.1016/j.disc.2014.10.012`:** **`6/6`** — all 5 DOIs resolved via Crossref (`200 OK`), confirming 100% overlap with S2:
  - `10.1007/978-3-032-09120-8_13` (`2025-11-19`, Potapov–Prokopenko–Sylvester, ALGOWIN 2025 = `2509.05024`),
  - `10.1016/j.disc.2023.113353` (Gupta–Mishra–Pradhan 2023 = `2111.06079`),
  - `10.1137/19m126606x` (Hosseini–Knox–Mohar 2020 = `1912.07203`),
  - `10.1016/j.disc.2021.112660` (Turcotte 2022 = `2001.03124`),
  - `10.1016/j.ejc.2021.103383` (Bradshaw–Hosseini–Turcotte 2021 = `1909.05342`).
- **Crossref (`200 OK`):** `10.1016/j.disc.2014.10.012` (`cited=7, upd=None`); `10.1007/s10957-017-1155-7` (`cited=20, upd=None`).
- **OpenAlex single-work `W1967263211`:** `cited_by_count=13` (`2026:2, 2025:1, 2024:2, 2023:1, 2021:2, 2020:2, 2019:1, 2018:1`), `is_retracted=False` (note: sum of yearly counts is 12, matching S2; `OA filter=cites:` daily cap `429` until `04:40Z`).

## 2. `#1245` Synonym-Shift Reading & Gate 2 Non-arXiv Citers

- **Independent `.src` read of `2509.05024` (`ALGOWIN.tex`, *Capturing an Invisible Robber Using Separators*):** Read abstract + all `WAGNER`/`teleport`/`diam`/`conjecture` contexts — studies zero-visibility C&R using separation hierarchies (`STT` algorithm); cites `WAGNER2015107` only to equate node search with teleporting C&R, does **not** address $c(G)=c_T(G)$ on diameter-2 graphs. (Complements Gate 2's `.src` reads of all 7 arXiv citers.)
- **Gate 2's 3 non-arXiv citers checked via `search_web`:**
  - `10.1007/s10957-017-1155-7` (Ibragimov–Luckraz, *J. Optim. Theory Appl.* **175**:590–596, 2017): characterization of evasion strategies in multi-pursuer graph pursuit-evasion games; unrelated to diameter-2 $c(G)=c_T(G)$.
  - Hosseini (2018, SFU PhD thesis, *Game of Cops and Robbers on Eulerian Digraphs*): directed Eulerian C&R and bounded-diameter bounds; no diameter-2 $c(G)=c_T(G)$ disproof found.
  - Wagner (*Pursuit on Graphs*): Adam Zsolt Wagner's own Master's thesis (precursor/companion to the 2015 paper).
- **Synonym-shift web search:** `("jumping cops" OR "helicopter cops" OR "lazy cops" OR "node search" OR "teleporting cops") ("diameter 2" OR "diameter two") "cop number"` → `0` counterexamples or resolutions.

## 3. Mandatory `api.github.com/search/issues` (`#1194`), Repos, Local Tools & Preprints

- **`api.github.com/search/issues` (`#1194`, `200 OK`):**
  - `'"1312.7555"'`: **`0`**; `'"disc.2014.10.012"'`: **`0`**; `'"telepisnormal"'`: **`0`**;
  - `'"teleporting cops"'`: `4` (all unrelated: `1337isnot1337/solved-conjectures#2026` Meyniel audit + 3 game/software PRs);
  - `'"jumping cops"'`: `5` (all unrelated game/blog/software items);
  - `repo:facebookresearch/atlas-lean "cops and robbers"`: `2` (closed `#33167` 1-cop capture time on trees, `#32585` dismantling — unrelated).
  - (Gate 2 also checked `repo:the-omega-institute/trureturing "Wagner" "cop"`: `4` unrelated.)
  - *(Note: `'"node search" "diameter 2"'` and `'"cops and robbers" "diameter 2"'` returned anomalous `27.6M`-item GH search responses matching unrelated generic PRs — disclosed below.)*
- **`api.github.com/search/repositories`:** `'"1312.7555"'` → `0`; `'"teleporting" "cops"'` → `1` (`gravitational/teleport-cop.github.io`, unrelated).
- **`tools/novelty_grep.py` (`155` files):** `"1312.7555"`, `"disc.2014.10.012"`, `"teleporting"`, `"telepisnormal"` — all `0/155`.
- **Direct snapshot grep (`lluiseriksson-2026-12-19.{md,json}`, `openai_math_*` PR #10 `25d68c0`):** `0` hits for `1312.7555`, `disc.2014.10.012`, `telepisnormal`, `teleporting`, `jumping cop`, `wagner`.
- **`tools/isitsolved_watch.py`:** `"teleporting"` `{}`; `"cops and robbers"` `2` (weak Meyniel conjecture claims only).
- **Live `api.figshare.com`:** `'teleporting cops robbers'` `0`, `'cops robbers diameter 2'` `0`, `'Wagner teleporting'` `0`, `'1312.7555'` `10` (unrelated street-view/vision/coin datasets).
- **Live `hexagonmath.org/api/v1/works`:** `'1312.7555'` `0`, `'teleporting'` `0`, `'cops and robbers'` `0`, `'Wagner'` `10/10` inspected (percolation, $q$-Catalan, random-cluster, 3D sofa, etc. — all unrelated).
- **Live Zenodo API (explicit `AND`):** `'"1312.7555"'`, `'"teleporting" AND "cops"'`, `'"cops and robbers" AND "diameter"'`, `'"Wagner" AND "teleporting"'` — all `total=0`.
- **Live `tools/arxiv_fetch.py --no-cache`:** `abs 1312.7555` confirms `[v3]` latest; `all:"teleporting" AND all:"cops" AND all:"diameter"` `0`; `all:"cop number" AND all:"diameter 2" AND all:"teleporting"` `0`; `all:"cops and robbers" AND all:"diameter two" AND all:"jumping"` `0`; `all:"Wagner" AND all:"teleporting"` `1` (unrelated ultracold atoms `1806.05102v1`).

## 4. Disclosed Gaps

- **OpenAlex `filter=cites:W1967263211`:** daily IP cap `HTTP 429` (resets `2026-12-20T04:40Z`); `cited_by_count=13` vs `counts_by_year` sum `12` / S2 `12/12` (13th OA citer unretrievable until `04:40Z`).
- **GitHub `search/issues` anomaly:** `'"node search" "diameter 2"'` and `'"cops and robbers" "diameter 2"'` returned ~`27.6M` generic PR hits (likely GH search index issue on quoted `"2"`); exact ID/DOI/phrase queries (`1312.7555`, `disc.2014.10.012`, `telepisnormal`, `teleporting cops`, `jumping cops`, `atlas-lean`) all functioned cleanly (`0`–`5` hits).
- **Paywalled / full-text unread:** *Discrete Mathematics* **338**:107–109 VoR PDF (`arXiv:1312.7555v3` LaTeX verified verbatim), `10.1007/s10957-017-1155-7` PDF, Hosseini 2018 SFU thesis PDF, and Wagner's *Pursuit on Graphs* PDF (all screened via metadata/web summaries).
