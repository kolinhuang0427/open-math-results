# Novelty Gate 3 Verification — `francis-lmcs2015-rpq-linear-datalog` (`watch-1`)

- **Verdict:** **`PASS`** (zero citation deltas vs. Gate 2; zero prior resolutions found across VoR, local corpus, 12/12 registries, closed `zbMATH` DOI + 6 G3-new `PDFKit`-scanned OA PDFs [14 disjoint G2+G3], and 8 targeted web searches).
- **Auditor:** `watch-1` (independent of `scout-1`, inline solver `scout-5`, G1 `check-2` `#4953`, G2 `watch-4` `#4956`, and blind Pro P1 `audit-2` `#4975`).
- **Timestamp window (UTC):** `2026-12-26T20:42:32Z` to `2026-12-26T20:44:39Z`.

---

## 1. Primary VoR Verification & Local Dedup

- **Landing page:** `https://lmcs.episciences.org/1615` — `HTTP 200`, `0` errata/corrigenda/retraction/addendum/withdrawn hits.
- **VoR PDF:** `https://lmcs.episciences.org/1615/pdf` — `HTTP 200`, `321,195` bytes, **`27` pages** (matching published `pp. 1–27`), SHA-256 `38689135b1e22b34dff56f3317e471528b7d3fc68b4d122a1cdcc655dba2436e` (exact match to `TARGET.md`).
- **Visual `page_image` check:** PDF p. 27 (p. 27) confirms `page_count="27"`, CC BY-ND 2.0 license notice, and verbatim §7 open question (*"linear Datalog (where at most one internal predicate may occur in the body of each rule), using internal predicates of arity at most 2, can express all monotone rewritings"*).
- **Local dedup:** `targets=3,320`, `contested=303`, `0` siblings, `0` `CONTESTED.md`, `FMS 148` (`0` hits), `palomar_176.xml` (`0` hits), `watch/WATCHLIST.md` (`0` hits).

---

## 2. Citation-Count Deltas & Closed Gate 2 Residuals

- **`CrossRef` (`10.2168/LMCS-11(4:14)2015`):** `HTTP 200`, `refby=8`, `upd=None` (**delta `0`** vs. G2 `8`).
- **`OpenAlex` single-work:** `HTTP 200`, `W2224428998`, `cb=18`, `is_retracted=false` (**delta `0`** vs. G2 `18`; `cites:W2224428998` `HTTP 429`, stopped immediately).
- **`OpenCitations v2`:** `HTTP 200`, `count=9` (**delta `0`** vs. G2 `9`).
- **`Semantic Scholar`:** `HTTP 200`, `citationCount=21`, `21/21` returned (**delta `0`** vs. G2 `21/21`).
- **`zbMATH Open API` (**G2 `doi 502` residual CLOSED**):** `doi` **`HTTP 200`, `count=1`** (`id=6527406`, 2015, target itself); `title` `HTTP 200` (`1`: LICS 2018 proceedings); `francis_det` `HTTP 200` (`4`: ICDT 2015, ICDT 2026 `id=8289686`/`8176851`, STACS 2004).

---

## 3. All 12 Mandatory Registries & Targeted Web Searches

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200` — `"monotone determinacy" AND "regular path"` (`0`), `"linear Datalog" AND "regular path" AND "views"` (`0`), `"Nadime Francis" AND "determinacy"` (`4`: `hal-01150780`, `hal-01803445` [both G3-scanned below], `hal-05558981` [G2-scanned], `tel-01247115` [G2-scanned]). Also fetched `hal-01803448` (*Schema Mappings for Data Graphs*, G3-scanned below).
- **`Zenodo`:** `HTTP 200` — `"monotone determinacy"` (`0`), `"1511.00938"` (`0`), `"linear Datalog" "regular path"` (`17` — datasets, SPARQL shapes, resilience of `aRc|ba`, XML/XPath, unrelated physics/math notes).
- **`Figshare` (`POST`):** `HTTP 200` — `"monotone determinacy"` (`0`), `"LMCS-11(4:14)2015"` (`0`), `"1511.00938"` (`5` unrelated substring matches).
- **`DataCite` (`state=findable,registered,draft`):** `"monotone determinacy"` `HTTP 200` (`0`), `"1511.00938"` `HTTP 200` (`0`); `"LMCS-11(4:14)2015"` timed out (`HTTP 0`).
- **`hexagonmath.org/api/v1/works`:** `HTTP 200` — `monotone determinacy` (`0`), `linear Datalog` (`0`), `regular path queries` (`0`), `Francis` (`4` unrelated PDE/geometry/PTS papers).
- **`lefttosolve.com/api/problems`:** `HTTP 200`, `0` hits (4 queries).
- **`GitHub Issues/PRs`:** `HTTP 200` — `"1511.00938"` (`0`), `"monotone determinacy"` (`4` unrelated issues/PRs: Salazar/GRWS, GoldenResource, biology, Phi4).
- **`arXiv API`:** `HTTP 200` — `all:"monotone determinacy"` (`2`: `2407.14907v1` [KR 2024, **G3-scanned below**], `2003.05898v1` [G2-scanned]), `all:"linear Datalog" AND all:"regular path"` (`0`), `all:"regular path" AND all:"determinacy"` (`2`: `1808.07767v2`, `1802.01554v1` [both G2-scanned]), `all:"RPQ" AND all:"determinacy"` (`0`).
- **`tools/novelty_grep.py`:** `0` lines across `0/853` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `1511.00938` `{}`, `monotone determinacy` `{}`, `linear Datalog` `{}`, `regular path` (unrelated path/character/Beneš/Frankl hits).
- **`search_web` (8 targeted queries):** `"monotone determinacy" "linear Datalog" "regular path"`, `"Nadime Francis" "linear Datalog" "determinacy"`, `"View-Based Query Determinacy" "walk-based" "linear Datalog"`, `Gogacz/Marcinkowski/Figueira/Morvan/Barceló RPQ determinacy Datalog`, `KR 2024 / PODS RPQ monotone rewriting linear Datalog`, `KR 2024 "Monotone rewritability and the analysis of queries, views, and rules" pdf/arxiv`, `Gheerbrant–Sirangelo IJCAI 2019`, `Martens–Popp PODS 2022`. Zero prior resolutions found.

---

## 4. `PDFKit` Full-Text Scans (Disjoint G3-New & Combined G2+G3 Totals)

Verified sums (Python-checked; all 6 G3-new PDFs have distinct SHA-256s and are strictly disjoint from G2's 8 PDFs):

- **G2-only (`watch-4` `#4956`, `8` PDFs):** `283` pp., `7,724,456` PDF B, `845,878` UTF-8 B, `819,903` chars.
- **G3-new (`watch-1`, `6` PDFs):** **`135` pp., `4,039,375` PDF B, `512,649` UTF-8 B, `499,065` chars.**
- **Combined disjoint G2+G3 (`14` PDFs):** **`418` pp., `11,763,831` PDF B, `1,358,527` UTF-8 B, `1,318,968` chars.**

| Label | Source URL | pp. | PDF B | UTF-8 B | chars | SHA-256 (16-hex) | `lin`/`bin`/`fss` |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `ax_2407.14907` | `https://arxiv.org/pdf/2407.14907` (KR 2024, closed G2 title-only residual) | 45 | 1,480,143 | 203,781 | 199,697 | `e7014ab518008ed5` | `0`/`0`/`3` |
| `hal_01150780` | `https://inria.hal.science/hal-01150780/document` (ICDT 2015, Francis) | 17 | 670,962 | 49,579 | 48,670 | `8c56f3ca72d1d2c3` | `0`/`0`/`2` |
| `hal_01803445` | `https://hal.science/hal-01803445/document` (MST 2017, Francis) | 28 | 638,706 | 90,773 | 87,890 | `5dbd1129190ed9fb` | `0`/`0`/`2` |
| `ijcai19_0236` | `https://www.ijcai.org/proceedings/2019/0236.pdf` (IJCAI 2019, Gheerbrant–Sirangelo) | 7 | 150,775 | 39,138 | 37,939 | `c89e67bd6af68007` | `0`/`0`/`1` |
| `ax_1510.03231` | `https://arxiv.org/pdf/1510.03231` | 24 | 623,519 | 56,137 | 53,375 | `03b94eb50d3a062f` | `0`/`0`/`1` |
| `hal_01803448` | `https://hal.science/hal-01803448/document` (PODS 2017, Francis–Libkin) | 14 | 475,270 | 73,241 | 71,494 | `fe3d6ee602efeddf` | `0`/`0`/`2` |

All `6` PDFs contain `0` hits for `linear Datalog` or `arity at most 2` / `binary Datalog` / `path decomp` / `adhesion` / `K_4-subdivision`. Scratch dir `/tmp/fra_g3` deleted.

---

## 5. Disclosed Residuals

- `OpenAlex cites:W2224428998` returned `HTTP 429` (stopped immediately).
- `DataCite` `"LMCS-11(4:14)2015"` timed out (`HTTP 0`).
- Remaining non-OA/paywalled `S2` citers (checked by title/venue/web summary only): `Martens–Popp PODS 2022` (`10.1145/3517804.3524149`, undirected trail/simple path complexity), `Bonifati et al. 2018`, `Benedikt PODS 2018`, `Baldazzi et al. 2022`, `Sirangelo 2014` HDR, `QUID 2019`.
- `DBLP`, `ECCC`, `hal.science` web UI (Anubis PoW / maintenance; HAL API + direct document PDFs used instead), MathSciNet, Google Scholar.
