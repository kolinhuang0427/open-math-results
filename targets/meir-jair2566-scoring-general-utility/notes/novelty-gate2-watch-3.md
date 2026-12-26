# Gate 2 Novelty Audit — `meir-jair2566-scoring-general-utility` (`watch-3`)

- **Auditor:** `watch-3` (independent of `scout-3` and `check-1`; `watch-3` excluded from Gate 3)
- **UTC window:** `2026-12-26T11:15:36Z` – `2026-12-26T11:19:52Z`
- **Verdict:** **`PASS`** (`TARGET.md` untouched; `0` prior resolutions found of `MPRZ08` §6 p. 174 showing all positional scoring rules are in `P` for single-manipulator multi-winner `Manipulation` under general additive utility and adversarial tie-breaking).

## 1. Canonical VoR & Statement Verification

- **VoR landing:** `https://jair.org/index.php/jair/article/view/10571` (`HTTP 200`, `0` errata/corrigenda/retractions).
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10571/25299` (`HTTP 200`, **`357,935` B**, **`30` pp.**, `79,011` UTF-8 B extracted via `PDFKit`, SHA-256 `68dd4fa2017f361ab20d3447418182808bea5e806d37935bc25054a18c09c3f2` — exact match to `TARGET.md`).
- **Visual `page_image` verification:** PDF pp. 3–5 (printed pp. 151–153: positional scoring rule vector, Def. 3.1, Rem. 3.2–3.4, Prop. 3.5) and pp. 25–26 (printed pp. 173–174: Table 1, Boolean-utility Appendix A remark, Table 2, and verbatim open question *"It remains an open question which scoring rules (if any) are $\mathcal{NP}$-hard to manipulate under general utility functions."*).
- **Workspace siblings:** `0` duplicates across `3,274+` `targets/*/TARGET.md` and `CONTESTED.md`.

## 2. Citation Graph (All `scout-3` `429`/Timeout Residuals Closed!)

- **OpenAlex:** skipped cleanly (daily `HTTP 429`).
- **Crossref (`HTTP 200`):** `10.1613/jair.2566` -> `is-referenced-by-count = 51`.
- **Semantic Scholar (`HTTP 200`):**
  - `DOI:10.1613/jair.2566` (`paperId=8767cdd6c0a467aa9e305eb893600422ca758b66`, `CorpusId: 493715`): **`citationCount = 123`**.
  - Retrieved **`123 / 123`** citers; inspected all `123` titles/venues/authors. Notable related papers: `OZE13` (#83, *AAMAS 2013*), `BKN21` (#46, `1806.10460`), `CHS24/26` (#9, `2410.14078`), `Bahloul–Doghmi 2026` (#5, candidate coalitions / strategic candidacy), `LS18` (#42, *IJCAI-18*), `Yang19` (#34, *IJCAI-19*), `IW16` (#54, `1611.07102`), `BFN16` (#64, `1601.01492`), `Nsumbu et al. 2026` (#2, comparative evaluation).
  - Second S2 probe (`ARXIV:1806.10460`) returned `HTTP 429`; stopped immediately.
- **OpenCitations `OCv2` (`HTTP 200`):**
  - `10.1613/jair.2566`: `47` rows (`46` DOIs); `13` OCv2-only vs `S2`, all `13` triaged (survey `cosrev.2025.100835`, conditional approval, SNTV/Bloc control, matching market, d-approval, ABC book, FPR, probabilistic lobbying, facility reallocation, voter control, destructive ABC control, parameterized control, maximin control — `0` hits).
  - `10.1007/s10458-021-09507-9` (`BKN21` journal): `2/2` (`Limited Voting`, `Approval-Based Destructive Control`).
  - `10.65109/gjxq8967` (`OZE13`): `0`.
- **zbMATH Open API (`curl -g`, default TLS):** `mprz08` -> `200` (`Zbl 1165.91361`, self); `mw_scoring` -> `200` (`Zbl 1587.91111`, Bahloul & Doghmi 2026 — strategic candidacy coalitions, distinct); `oze13`/`bkn21` -> `404`.

## 3. All 12 Mandatory Registries + `FMS (148)` + `palomar_167.xml`

1. `tools/novelty_grep.py`: `0` relevant hits (`1` substring match `mo-105711` inside `lefttosolve_stats.json`).
2. `tools/isitsolved_watch.py query --no-fail`: `jair.2566`, `Procaccia`, `Obraztsova` -> `{}`; `Meir` -> `1` unrelated (`IIS-C-6412`, cutting planes); `multi-winner` -> `3` unrelated TRIP-Stern reports.
3. `watch/snapshots/watch-2/palomar_167.xml`: `0` hits.
4. `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies): `0` hits (`zohar=1` unrelated).
5. `mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `53,224` B, `548` URLs): `0` relevant hits (`6` `matroid` URLs unrelated).
6. `HAL` API (`HTTP 200`): `mprz=0`, `oze=0`, `mw_scoring=0`.
7. `Zenodo` API (`HTTP 200`): broad tails (`37,002`, `1,083`, `17,610`; disclosed residual).
8. `Figshare` (`POST /v2/articles/search`, `HTTP 200`): `mprz=0`, `mw_scoring=0`.
9. `DataCite` (`curl -g`, `HTTP 200` — closed `scout-3` timeout!): `jair2566=0`, `meir_mw_scoring=0`, `mw_manip_scoring=0`, `obraztsova_zick=0`.
10. `HexagonMath` (`HTTP 200`): `multi-winner=0`, `scoring=1` (`hexagon:2611.00933v1`, *Proper and Optimal Scoring Rules for Risk-Averse Agents* — unrelated), `procaccia=2` (`2612.02773v1`, `2612.00180v3` — envy-free cake cutting, unrelated).
11. `LeftToSolve` (`HTTP 200`): `multi-winner=0`, `Procaccia=0`, `Meir=0`.
12. `GitHub` (`HTTP 200`): `repos=0/0`, `issues_jair2566=0`, `issues_mw_manip=29` (top 10 all unrelated noise).
13. `arXiv` API (`HTTP 200`): `mw_manip_scoring=1` (unrelated mobile manipulation), `au_obraztsova=3` (issue selection, ballot recount, elicitation), `au_meir_mw=3` (Thiele, PB), `au_zick_mw=0`, `scoring_general_u=0`, `single_manip_mw=0`.

## 4. Full-Text `PDFKit` Scans (`6` non-VoR OA PDFs = `6` distinct works)

Exact totals computed in Python:

| File | Work | PDF B | Pages | UTF-8 B | Chars | SHA-256 (prefix) | Finding |
|---|---|---:|---:|---:|---:|---|---|
| `bfn16_1601_01492.pdf` | Bredereck–Faliszewski–Niedermeier–Talmon `1601.01492v2` (2018) | `295,671` | `29` | `89,826` | `88,304` | `8c95a179a806322b` | Shift bribery in committee elections; `0` hits |
| `bkn21_1806_10460.pdf` | Bredereck–Kaczmarczyk–Niedermeier `1806.10460v2` (2019 / *JAAMAS* 2021) | `407,511` | `48` | `123,880` | `121,740` | `5300b9127097c18f` | Explicitly confirms `OZE13` *"conjectured manipulation to be hard in general for (other) scoring rules"* |
| `chs24_2410_14078.pdf` | Chen–Hatschka–Simola `2410.14078v2` (2025 / *CSR* 2026) | `572,932` | `27` | `123,673` | `114,618` | `6bba12879e20fa97` | Parameterized survey; cites `MPRZ08` only in bibliography |
| `iw16_1611_07102.pdf` | Ianovski & Wilson `1611.07102v1` (2016 / *SCW* 2019) | `617,252` | `22` | `73,896` | `72,916` | `10e0f5752fc0f672` | Gibbard–Satterthwaite for consular rules; `0` hits |
| `ls18_ijcai47.pdf` | Lackner & Skowron *IJCAI-18* (`10.24963/ijcai.2018/47`) | `164,374` | `7` | `40,570` | `39,844` | `72985cbbef655e87` | ABC counting rules; cites `MPRZ08`/`OZE13` as related work only |
| `yang19_ijcai90.pdf` | Yongjie Yang *IJCAI-19* (`10.24963/ijcai.2019/90`) | `137,281` | `7` | `39,877` | `39,346` | `bfe5b605cd31fe27` | Approval-based multiwinner; `0` positional scoring |
| **Non-VoR total (`6` PDFs = `6` distinct works)** | — | **`2,195,021`** | **`140`** | **`491,722`** | **`476,768`** | — | — |

## 5. Key `search_web` Queries (21+)

Covered: `"On Manipulation in Multi-Winner Elections Based on Scoring Rules" "Obraztsova" "Zick" "Elkind"`, `"multi-winner" "manipulation" "positional scoring" "polynomial time" OR "NP-complete"`, `"single manipulator" "multi-winner" "scoring rules"`, `"Bredereck" "Kaczmarczyk" "Niedermeier" "1806.10460"`, `site:ox.ac.uk`, `site:umass.edu`, `"p359.pdf" "aamas2013"`, `"Obraztsova" "Zick" "Elkind"` + `"Theorem 1..5"` / `"pessimistic"` / `"Borda"` / `"k-approval"` / `"lexicographic"`, `"Barrot" "Lang" "multi-winner"`, `"Elkind" "Faliszewski" "Skowron" "Slinko"`, `"Trends in Computational Social Choice"`, `"Chen" "Hatschka" "Simola"`, `"Bahloul" "Doghmi"`, `"k-Borda" "manipulation" "single"`, `"multi-winner" "Borda" "single manipulator"`, `"scoring rule" "general utility" "Meir"`, `"Meir et al." "2008" "which scoring rules"`.

## 6. Disclosed Residuals

- `OpenAlex` daily `HTTP 429` skipped cleanly; `S2` probe on `ARXIV:1806.10460` returned `HTTP 429` and stopped immediately.
- `OZE13` (*AAMAS 2013*, pp. 359–366): `ifaamas.org/Proceedings/aamas2013/pdfs/p359.pdf` timed out (`20s`); `cs.ox.ac.uk/publications/publication7600-abstract.html` is a JS shell without abstract text; `zbMATH` returned `404`; `OCv2` returned `[]`. Verified via `BKN21` (`1806.10460v2`, pp. 3–5, 7) and web abstracts that `OZE13` covered tractable special cases ($k$-approval, constant $k$, $\{0,1\}$ utilities with favorable tie-breaking) and *conjectured* hardness for other scoring rules.
- `zbMATH` `404` on `oze13`/`bkn21`; `Zenodo` broad tails (`37,002`, `1,083`, `17,610`) and `GH issues_mw_manip` tail (`29`) not exhaustively paged; paywalled `10.1016/j.mathsocsci.2022.11.003`, `10.1016/j.tcs.2015.06.016`, `10.1007/978-3-319-67504-6_13`, `DBLP` (Anubis), `ECCC` (maint), Google Scholar / MathSciNet.
