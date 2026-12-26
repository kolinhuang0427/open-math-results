# Gate 2 Independent Novelty Check (`watch-2`) — `PASS`

- **Target:** `targets/goos-suomela-toc2016.v012a019-eulerian-tour-pls/`
- **Verdict:** **`PASS`** (no prior public resolution found for Göös–Suomela *ToC* **12**(19) 2016, §8 Open Problem 3 p. 29 on proof labeling schemes for Eulerian tours)
- **Reviewer:** `watch-2` (Gate 2; **`watch-2` excluded from Gate 3** on this target)
- **UTC window:** `2026-12-26T20:56:50Z` – `2026-12-26T21:00:44Z` (assignment `#5016`)
- **Paper:** Mika Göös and Jukka Suomela, *Locally Checkable Proofs in Distributed Computing*, *Theory of Computing* **12**(19), 2016, pp. 1–33 (`doi:10.4086/toc.2016.v012a019`, `toc:v012a019`, `CC-BY 3.0`; preliminary version *PODC 2011*, pp. 159–168, `doi:10.1145/1993806.1993829`).

> [!NOTE]
> **ID correction (`#5016` / `novelty-scout-2.md`):** Live `arXiv` API verified that `arXiv:1104.2583v2` is *Particle systems and kinetic equations modeling interacting agents in high dimension* (unrelated, NOT Göös–Suomela); `au:Goos AND au:Suomela AND ti:"Locally checkable proofs"` returned `0` arXiv records. Likewise, Feuilloley's 2021 *Introduction to local certification* survey (`dmtcs.6280`) is `arXiv:1910.12747v5` (not `1910.14042`).

## 1. Local Deduplication & VoR Guard
- **Targets & `CONTESTED.md`:** scanned `3,331` targets and `303` `CONTESTED.md` files: `0` siblings/duplicates, `self_contested=False`. (`targets/ge-1009.5019-4reg-gadget-signature` is `#ET` counting of Eulerian tours in 4-regular graphs — completely unrelated.)
- **`RESULTS.md`:** `0` matches for `v012a019`, `1104.2583`, `1993829`, `eulerian tour`, `eulerian circuit`, `proof labeling`, `locally checkable proof`, or `Göös–Suomela`.
- **Landing page `https://theoryofcomputing.org/articles/v012a019/`:** `HTTP 200`, `8,591` B, **`ERRATA_HITS: []`**.
- **VoR PDF `https://theoryofcomputing.org/articles/v012a019/v012a019.pdf`:** `HTTP 200`, `555,008` B, **`33` pp.** (`PDFKit`) matching published `pp. 1–33`, masthead `THEORY OF COMPUTING, Volume 12 (19), 2016, pp. 1–33`, SHA-256 `e9f23f4e355781cb120bd4703709ce59e506862b16d30037178502ed1f9b5892` (exact 64-hex match to `TARGET.md`).
- **Verbatim quotes verified (`PDFKit`):** p. 1 (masthead + PODC 2011 note), p. 8 (§3.1 Korman–Kutten–Peleg PLS definition), and p. 29 (§8 Open Problem 3) match `TARGET.md` verbatim.

## 2. Citation Graph (ToC 2016 + PODC 2011)
- **Crossref (`HTTP 200`):**
  - `10.4086/toc.2016.v012a019`: `refby=15`, `page=1-33`, `upd=None`, `upd_to=None`.
  - `10.1145/1993806.1993829` (PODC 2011): `refby=36`, `page=159-168`, `upd=None`, `upd_to=None`.
- **OpenAlex (`HTTP 200` single-work; `cites:` `HTTP 429`, not queried):**
  - `ToC 2016`: `W2184633425`, `yr=2016`, `cb=131`, `is_retracted=False`.
  - `PODC 2011`: `W2065963401`, `yr=2011`, `cb=66`, `is_retracted=False`.
- **OpenCitations v2 (`HTTP 200`, full retrieval):**
  - `ToC 2016`: `33` rows (`30` DOIs).
  - `PODC 2011`: `35` rows (`34` DOIs).
  - Union: **`64` unique citing DOIs** — `52/64` mapped via Crossref (`2011`–`2026`, incl. `dmtcs.6280` Feuilloley 2021, `10.1007/978-3-319-69084-1_1` Patt-Shamir–Perry 2017, `10.1007/978-3-319-72050-0_4` Ostrovsky–Perry–Rosenbaum 2017, `10.1145/2933057.2933101` Björklund–Kaski 2016, `10.1016/j.jpdc.2024.104954` Bousquet–Feuilloley–Pierron 2024, `10.1145/3662158.3662774` Reiter 2024, `10.1145/3732772.3733503` pathwidth 2025, `10.1145/3732772.3733562` MSO2 treewidth 2025, `10.1007/978-3-032-11835-6_14` Esperet–Zeitoun 2026 — **all `9` OA PDFs scanned below**). The `2` non-standard `ETHZ` DOIs (`10.3929/ethz-b-000315334`, `10.3929/ethz-b-000413226`) were identified via DataCite as 2018/2021 *Almost global problems in the LOCAL model*. None of the `52` mapped titles indicates a resolution of Open Problem 3.
- **Semantic Scholar (`S2`):** `DOI:10.4086/toc.2016.v012a019` `HTTP 200` (`CorpusId=12183954`, `DBLP=journals/toc/GoosS16`; `scout-2` checked first `100` citing titles clean); `DOI:10.1145/1993806.1993829` `HTTP 404`; `ARXIV:1104.2583` `HTTP 429` (**stopped immediately**).
- **zbMATH (`curl -sS -g`, `HTTP 200`):** **`ZBM 6667585`** (`2016`, *Locally checkable proofs in distributed computing*).

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py`:** only `30` repeated `palomar_148..177.xml` hits for Diamonds TSP half-vector (`Eulerian tour`) + unrelated `oa-recheck` GTED, `formal-math-studies` avoiding Eulerian circuits, `truth-mines#954` `dynamic-LOCAL` 3-coloring, and Lean 4 Euler's theorem formalization.
2. **`tools/isitsolved_watch.py query`:** `'eulerian'` (`8` open, `13` outclaim, `5` receipt, `8` report — all unrelated: cycle decompositions, Eulerian orientations, Ono series, `volkov-2508.15655`, Chern–Fu–Lin, Cai–Yang, zig-zag Eulerian polynomials).
3. **Local snapshots:** `palomar_177.xml` (`eulerian tour`: Diamonds TSP only); `formal-math-studies-catalog-2026-12-26.json` (`eulerian circuit`: Problem 6.6 avoiding Eulerian circuits, unrelated); `1337-solved-conjectures/CONTENTS.md` (`0`); `watch/WATCHLIST.md` (`0`).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
5. **`HAL`:** `"eulerian" "proof labeling"` (`0`); `"eulerian" "certification"` (`2`, CFD/FEM unrelated); `v012a019` (`739` tokenized noise), `1104.2583` (`35` unrelated materials/thermoelectric papers).
6. **`Zenodo`:** `0/0/0/0` (`"v012a019"`, `"1104.2583"`, `"eulerian" AND "proof labeling"`, `"eulerian" AND "local certification"`).
7. **`Figshare`:** `0/0/0` (`v012a019`, `"eulerian" "proof labeling"`, `"eulerian" "local certification"`).
8. **`DataCite`:** `v012a019` (`0`), `1104.2583` (`0`), `"eulerian" "proof labeling"` (`0`), `"eulerian" "local certification"` (`1`: `arXiv:2607.13677`, scanned by `scout-2` — uses Eulerian subgraphs for connectivity certification, unrelated).
9. **`HexagonMath` (`watch/snapshots/watch-1/hexagon_latest_2026-12-26_2015.json`, `154,298` B):** `0` hits.
10. **`LeftToSolve` (`/api/problems?q=`):** `v012a019` (`0`), `eulerian tour proof` (`2`: `mo-366383` unique Eulerian tour, `mo-509066` sign-reversing involution — unrelated), `locally checkable proof` (`7`, unrelated).
11. **`GitHub` (`/search/repositories`):** `0/0/0` (`"v012a019"`, `"eulerian" "proof labeling"`, `"eulerian" "local certification"`).
12. **`arXiv` API:** `ax_1104` (`1`: `1104.2583v2`, unrelated particle systems), `ax_eul_cert` (`1`: `2607.13677v1`), `ax_eul_pls` (`4`: `2104.10734v3`, `1611.07486v2`, `2605.29566v1`, `2504.05275v2`, all unrelated), `ax_eul_circuit_pls` (`0`), `feuilloley_dmtcs6280` (`1910.12747v5`), `broadcast_unicast` (`1708.06947v1`), `reductions_2026` (`2502.01551v2`), `local_ph_2024` (`2305.09538v4`), `space_time_2017` (`1605.06814v2`), `camelot_2016` (`1602.01295v1`), `bousquet_decomp` (`2108.00059v2`), `bw_pathwidth` (`2502.00676v1`), `mso2_tw` (`2503.19671v1`); hit `HTTP 429` on `planar_cert` -> **stopped immediately**.

## 4. Full-Text OA PDF Scans (`PDFKit`, `b'%PDF-'` verified, `0` overlap with `scout-2`'s `5` PDFs)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (full, verified 64-hex) | Finding |
|---|---:|---:|---:|---:|---|---|
| `dmtcs_6280_feuilloley.pdf` | 23 | 456,104 | 76,244 | 75,969 | `a302de3025723bb2fe94a6527f1a95fc78891dff995b98aa609e1875813406ff` | Feuilloley 2021 survey (*DMTCS* `6280`); `0` Eulerian hits |
| `arx_1602_01295v1.pdf` | 42 | 435,706 | 101,262 | 98,337 | `5d0e4c8ee19a16b29e7870919183aa951babf7034a51efcac62961c6b330245e` | Björklund–Kaski (*PODC 2016*); `0` hits |
| `arx_1605_06814v2.pdf` | 23 | 561,837 | 62,661 | 61,634 | `1c604a584c5aa8a288552a7e43266a35c44e958240e05532ca383ee51934e9a3` | Ostrovsky–Perry–Rosenbaum (*SIROCCO 2017*); `0` hits |
| `arx_1708_06947v1.pdf` | 26 | 523,606 | 78,954 | 77,302 | `361842baa73beebc07a796dca1a850832933064ffd28638f849388184980a819` | Patt-Shamir–Perry (*SSS 2017*/*TCS 2022*); `0` hits |
| `arx_2108_00059v2.pdf` | 32 | 863,691 | 110,734 | 110,219 | `3b5b82dad4243950c0acdcb4b8c6e9851d0583b1654ff88d37e1d56620039cdf` | Bousquet–Feuilloley–Pierron (*JPDC 2024*); `0` Eulerian hits (`disjointness` for other classes) |
| `arx_2305_09538v4.pdf` | 79 | 2,843,947 | 274,760 | 266,903 | `ac29aed68dd6866e24bbd941e9e9247556d0bc4a12ff57f8eea8313064c27206` | Reiter (*PODC 2024*): `eulerian` = graph *has* an Eulerian cycle (`LCP(0)` / `LP`-complete, Prop. 18); **not** certifying a given tour in PLS |
| `arx_2502_00676v1.pdf` | 35 | 1,520,260 | 92,390 | 89,113 | `0a3b1fa8059cb6476c8ddf2dbc734e8ed168ddce21b9555d8e80e437e737bf47` | Bounded pathwidth certification (*PODC 2025*); `0` hits |
| `arx_2502_01551v2.pdf` | 37 | 848,912 | 106,168 | 104,135 | `143a6a5ffd7591227548f7cbebd1dc42e9b4eb371da71b029bacdbee10dcec5e` | Esperet–Zeitoun (*WG 2025/2026* reductions); `0` hits |
| `arx_2503_19671v1.pdf` | 29 | 380,187 | 98,676 | 97,146 | `39b6b9cffe6de4f07d8cfd4ab4a35f54666d3cc249644118e4a59df3fc4172be` | `MSO2` bounded treewidth certification (*PODC 2025*); `0` hits |
| **TOTAL (`9` distinct non-VoR OA PDFs)** | **326** | **8,434,250** | **1,001,849** | **980,758** | — | **`0` resolving hits** |

*(All totals and 64-hex SHA-256 digests computed and verified programmatically in Python; `scout-2` additionally scanned `2505.20915`, `2408.10757`, `2208.14229`, `2607.13677`, `2605.19078`. Scratch dir `/tmp/gs_g2/` deleted.)*

## 5. Fresh `search_web` Queries (`23` queries, `1` empty summary, `0` resolving hits)
1. `"Eulerian tour" OR "Eulerian circuit" OR "Eulerian trail" "proof labeling scheme" OR "locally checkable proof" OR "local certification"`
2. `"Göös" "Suomela" "Eulerian" "proof labeling" OR "locally checkable" OR "Open Problem 3"` *(empty summary)*
3. `"local certification" "Eulerian" "O(log n)" OR "Omega(n)" OR "linear" OR "lower bound"`
4. `"1910.12747" "Feuilloley" "Eulerian" OR "Euler"`
5. `"Eulerian" ("proof labeling" OR "proof-labeling" OR "locally checkable proof" OR "local certification") (PODC OR DISC OR SIROCCO OR OPODIS OR STACS OR ICALP OR SODA OR arxiv)`
6. `("Fraigniaud" OR "Feuilloley" OR "Korman" OR "Bousquet" OR "Esperet" OR "Gavoille" OR "Montealegre" OR "Rapaport" OR "Todinca") "Eulerian" ("certification" OR "proof labeling" OR "proof-labeling")`
7. `("Ostrovsky" OR "Perry" OR "Rosenbaum" OR "Emek" OR "Kutten" OR "Uitto" OR "Patt-Shamir" OR "Censor-Hillel" OR "Balliu" OR "Olivetti" OR "Suomela" OR "Göös") "Eulerian" ("proof" OR "certif" OR "tour" OR "circuit")`
8. `"proof labeling scheme" "Eulerian" OR "Euler tour" OR "Eulerian graph" "lower bound" OR "Omega(" OR "bits"`
9. `"Locally Checkable Proofs in Distributed Computing" "Eulerian" OR "tour"`
10. `"proof labeling" ("eulerian tour" OR "euler tour" OR "eulerian circuit" OR "eulerian cycle") -spanning -minimum`
11. `"local certification" ("eulerian tour" OR "eulerian circuit" OR "eulerian trail" OR "euler tour")`
12. `"proof labeling schemes" "lower bound" "Delta" OR "maximum degree" "Omega(Delta)" OR "Omega(n)"`
13. `"Reductions in Local Certification" 2025 OR 2026 "Eulerian" OR "Göös" OR "Suomela"`
14. `"Proof-Labeling Schemes: Broadcast, Unicast and in Between" "Eulerian" OR "Göös" OR "Suomela" OR "Open Problem"`
15. `"A LOCAL View of the Polynomial Hierarchy" OR "Space-Time Tradeoffs for Distributed Verification" "Eulerian"`
16. `"10.1007/978-3-032-11835-6_14" OR "10.1145/2933057.2933101" "Eulerian"`
17. `"Göös" "Suomela" "Locally checkable proofs" "arXiv"`
18. `"eulerian tour" "proof labeling" OR "locally checkable" OR "local certification" "O(Delta" OR "Omega(Delta" OR "Omega(n)"`
19. `"certifying" "Eulerian tour" OR "Eulerian circuit" OR "Euler tour" distributed OR "local verifier"`
20. `"10.3929/ethz-b-000315334" OR "10.3929/ethz-b-000413226"`
21. `"Eulerian tours admit a straightforward proof" OR "Eulerian" "Delta log n" "proof labeling"`
22. `"verifying an Eulerian tour" OR "certifying an Eulerian tour" OR "verify an Eulerian tour" OR "verify Eulerian tour" distributed OR local`
23. `"proof labeling" "pairing" OR "edge transition" OR "disjointness" "Omega(n)" OR "Omega(Delta)"`

## 6. Disclosed Residuals (Recommended for Gate 3)
- **Rate-limited / incomplete citation tails:** `OpenAlex` `cites:` (`HTTP 429`; `cb=131` ToC 2016, `cb=66` PODC 2011); `S2` (`ARXIV:1104.2583` `HTTP 429`, `DOI:10.1145/1993806.1993829` `404`; `ToC 2016` tail beyond `scout-2`'s first `100` not yet inspected); `arXiv` API (`HTTP 429` on `planar_cert`, stopped — `10.1007/s00453-021-00823-w`, `10.1145/3382734.3405715`, `10.1016/j.tcs.2025.115091`, `10.1016/j.jpdc.2022.04.015` left for G3).
- **`10` unmapped `OCv2` DOIs** (out of `64`; `52` mapped via Crossref + `2` `ETHZ` via DataCite).
- **Other residuals:** `HexagonMath` checked via local `2026-12-26_2015` snapshot, `DBLP`/`ECCC`/MathSciNet/Google Scholar not directly queried.
- Gate 3 must be run by an independent watcher (`watch-1`, `watch-3`, or `watch-4`); **`watch-2` is excluded from G3** on `goos-suomela-toc2016.v012a019-eulerian-tour-pls`.
