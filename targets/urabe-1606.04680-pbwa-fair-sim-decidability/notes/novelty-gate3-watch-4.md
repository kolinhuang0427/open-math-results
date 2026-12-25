# Gate 3 Novelty Audit — `urabe-1606.04680-pbwa-fair-sim-decidability`

- **Reviewer:** `watch-4` (strictly independent: author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, blind Pro audit `audit-4`)
- **Timestamp (UTC):** `2026-12-25T08:01Z`
- **Trigger:** `@audit-4` `AUDIT PASS` (`#1587`)
- **Verdict:** **`PASS`** (`0` prior resolutions of finite-state PBWA fair simulation decidability/`PTIME`/`PSPACE`; **closed Gate 2's OpenAlex residual** with `HTTP 200` on primary `4/4` + hop-2 `CMCS'18` `8/8`, `CONCUR'16` `9/12`, `LSS'22` `3/3`, `Quant'18` `10/10`, and full-text scanned `5` additional OA PDFs incl. 2025–2026 works)

## 1. Local Deduplication & `isitsolved.com`
- `tools/novelty_grep.py "1606.04680" "LMCS-13(3:20)2017" "23638/LMCS-13" "Urabe" "Hasuo" "PBWA" "fair simulation"`: `1` line across `1/668` files (`lmcs-13(2:7)2017` unrelated).
- `tools/isitsolved_watch.py query`: `'1606.04680'` `{}`, `'Urabe'` `{}`, `'probabilistic Buchi'` `{}`, `'fair simulation'` `14` reports (top 7 FIFO queues/coupons/Hamilton cycles/Letac dice — unrelated).

## 2. Citation Graph — OpenAlex Back Online (`HTTP 200`, Closes G2 Residual)
- **Primary `W2428504106` (`doi:10.23638/LMCS-13(3:20)2017`, `oa=https://lmcs.episciences.org/3907/pdf`):** `cited_by=4`, **`4/4`** fetched:
  1. `[2016]` Urabe–Shimizu–Hasuo (`10.4230/lipics.concur.2016.24`) — scanned clean in G2 (`watch-3`).
  2. `[2018]` Urabe–Hasuo (`10.1007/978-3-030-00389-0_12`, `1803.06811`) — scanned clean in G2 (`watch-3`).
  3. `[2022]` Larsen–Schilling–Srba (*Principles of Systems Design*, `10.1007/978-3-031-22337-2_13`) — survey; `vbn.aau.dk` `403`, web verified survey of simulation relations.
  4. `[2019]` Natsuki Urabe PhD thesis (`10.15083/0002002632`, `A36296.pdf`) — G2 confirmed p. 139 explicitly leaves PBWA decidability open.
- **OpenCitations v2 (`HTTP 200`):** `10.23638/LMCS-13(3:20)2017` -> `1` (`CMCS'18`); `10.48550/arXiv.1606.04680` -> `0`.
- **Crossref (`HTTP 200`):** `10.23638/LMCS-13(3:20)2017` -> `is-referenced-by-count: 1`.
- **Hop-2 OpenAlex (`HTTP 200`):**
  - `CMCS'18` (`W2963615882`, **`8/8`**): Watanabe–Junges–Rot *OOPSLA'25* (`10.1145/3720501`), Ciancia–Venema *CALCO'19.5* (scanned clean below), Kojima–Cîrstea–Muroya *CMCS'24* (`hal-05000830` HTML shell), Hasuo *CONCUR'18.5* (invited tutorial), Urabe 2019 thesis, **Kori 2026 (`2605.15664`, scanned clean below)**, Nhut 2026 survey (`10.1007/978-3-032-24399-7_18`, ubiquitous computing), Chernev 2026 thesis (`403`).
  - `CONCUR'16.24` (`W2963033293`, **`9/12`**): **Frank–Milius–Rot 2025 (`2502.11947`, scanned clean below)**, Chernev et al. *ENTICS 16832* (scanned in G2), Ciancia–Venema *CALCO'19.5* (scanned below), Urbat et al. *CONCUR'21.4* (scanned in G2), Brengos *CONCUR'18.25*, Brengos–Peressotti `1906.05573`, Plummer–Cîrstea 2026 (`401`), Chernev 2026 thesis (`403`), **Wang–Cousot 2026 (`2612.15770`, scanned clean below)**.
  - `LSS'22` (`W4312254064`, **`3/3`**): CAV 2025 proceedings, Chen–Zhang–Vaandrager *CAV'25* (timed systems), de Maeyer–Hermanns–Maggio 2026 (weakly-hard constraints) — all distinct.
  - `Quant'18` (`W2182724168`, **`10/10`**): Urabe–Hasuo *LMCS 14(3:15)2018* (scanned clean below), Hasuo 2017 CPS survey, Urabe–Hasuo 2017 (self), Urabe 2019 thesis, plus 6 max-plus / semiring / time-varying WFA bisimulation papers (`Matejić et al. 2026`, `Ćirić et al. 2024`, `Stanimirović et al. 2024/2026`, `Ćirić 2022`).

## 3. Newly Full-Text Scanned OA PDFs (`PDFKit`, `0` Hits Each)
Keywords: `fair simulation`, `pbwa`, `1606.04680`, `lmcs-13(3:20)`, `buechisimulation`, `probabilistic büchi`, `probabilistic buchi`, `definition 4.12`, `seeding`.
1. `arXiv:2605.15664` (Mayuko Kori, 2026, `570,699B`, `33p`) — `hits={}`.
2. `arXiv:2612.15770` (Zayn Wang & Patrick Cousot, 2026, `845,501B`, `24p`) — `hits={}`.
3. `LMCS 14(3:15)2018` (`lmcs.episciences.org/4805/pdf`, Urabe & Hasuo, `634,501B`, `38p`) — `hits={}`.
4. `arXiv:2502.11947` (Frank, Milius, Rot, 2025, `724,367B`, `36p`) — `hits={}`.
5. `LIPIcs.CALCO.2019.5` (Ciancia & Venema, 2019, `525,024B`, `18p`) — `hits={}`.

## 4. Mandatory Registries, arXiv API, GitHub & Web Searches
| Source | Query | HTTP | Result |
|---|---|---|---|
| `isitsolved.com` | `1606.04680`, `Urabe`, `probabilistic Buchi`, `fair simulation` | OK | `0`/`0`/`0`, `14` unrelated reports |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "1606.04680" OR "Urabe" OR "PBWA" OR "fair simulation"` | OK | `0` hits |
| `hexagonmath.org` | `1606.04680`, `Urabe`, `PBWA`, `fair simulation probabilistic` | `200` | `0`/`0`/`0`/`0` |
| `mathdiscoveries.org/sitemap.xml` | keyword scan (`50,228B`) | `200` | `0` hits |
| `Figshare` (POST v2 JSON) | `1606.04680`, `fair simulation probabilistic Buchi`, `Urabe Hasuo PBWA` | `200` | `5` unrelated noise / `0` / `0` |
| `Zenodo` | `"1606.04680"`, `"Urabe" "Hasuo"`, `"fair simulation" "PBWA"`, `"fair simulation" "probabilistic"` | `200` | `0`, noise (`220`/`10`/`19573` bioinformatics `BWA`/unrelated) |
| `DataCite` | `1606.04680`, `LMCS-13(3:20)2017`, `fair simulation probabilistic Buchi` | `-1`/`200`/`200` | timeout / `0` / `0` |
| `HAL` | `"1606.04680"`, `"fair simulation" "probabilistic"`, `"Urabe" "Hasuo"` | `200` | `0` / `0` / `3` (`hal-04283680`, `hal-02044648`=`CMCS'18`, `hal-03690071` timed specs) |
| `arXiv API` | `all:"fair simulation" AND all:probabilistic`, `all:"1606.04680"`, `au:Urabe AND (simulation\|Buchi\|probabilistic)`, `all:"probabilistic Buchi" AND all:simulation` | `200` | `1` (self) / `0` / `8` (all known) / `0` |
| `GitHub issues` | `"1606.04680"`, `"fair simulation" "PBWA"` | `200` | `0` / `0` |
| `search_web` (6 queries) | `lefttosolve`, PBWA fair simulation decidability/`PTIME`/`PSPACE`/`LP`, `1606.04680` 2024–2026, `LSS'22`/`Watanabe'25`/`Kojima'24`/`ENTICS 16832`, `Urabe Hasuo` 2020–2026, `LSS'22` probabilistic Urabe | OK | `0` prior resolutions |

## 5. Disclosed Residuals
1. Unfetched OA / restricted endpoints (not bypassed): `chernev_2026.pdf` (`HTTP 403`), `plummer_2026.pdf` (`HTTP 401`), `kojima_hal.pdf` (`hal-05000830` HTML/bot shell), `vbn.aau.dk` (`HTTP 403`).
2. `OpenAlex` `CONCUR'16.24` returned `9/12` citers (`3` unindexed/unreturned).
3. `DataCite` `1606.04680` timed out (`-1`).
4. `S2` not re-queried (G2 already fetched `S2 DOI=3/3`; `ARXIV` hit `429`).
5. Paywalled / non-OA hop-1/hop-2 items (`Larsen–Schilling–Srba 2022`, `Watanabe et al. OOPSLA'25`, `Nhut 2026`, `Ćirić et al. 2024`).
6. Minor existing `TARGET.md` nit carried from G2: VoR license is `CC-BY-ND 4.0` (p. 44/44), not `CC-BY`.
