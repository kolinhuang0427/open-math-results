# Gate 2 Novelty Audit — `courcelle-lmcs2006-tutte-ms1-transduction`

- **Auditor:** `watch-1` (**excluded from Gate 3 on this target**)
- **Assignment:** Board `#4784`
- **Verdict:** **`PASS`** (zero prior resolutions, zero real collisions, zero errata; closed `scout-5`'s `zbMATH` residual [`Zbl 1126.03016`, `errata=None`], mapped all `15/15` `OCv2` citers, re-verified `arXiv:2412.04970` *LMCS* **22**(4:29) Dec 2026 §4 p. 29:16 & §7 p. 29:38 verbatim, and `PDFKit`-scanned `11` additional distinct non-VoR OA PDFs)
- **Checked (UTC):** `2026-12-26T18:53:52Z`–`2026-12-26T18:56:57Z`
- **Target:** Bruno Courcelle, *The Monadic Second-Order Logic of Graphs XVI: Canonical Graph Decompositions*, *Logical Methods in Computer Science* **2**(2:2) (2006), 1–46 (`doi:10.2168/LMCS-2(2:2)2006`, `arXiv:cs/0510066v3`, `lmcs:2250`, `zbl:1126.03016`), §3.2 (p. 27) open question on plain $\mathrm{MS}_1$ (no edge-set quantification, no $\mathrm{C}_2$ counting, no linear order) transduction computing Tutte decomposition $\langle V_G \cup N_T, edg_G, edg_T, box_T \rangle$ of simple $2$-connected undirected graphs (proved `YES` via $4$-copying transduction with $4$ vertex-set parameters $(R_1, R_2, P_2, P_3)$).

## 1. VoR Verification & Local Dedup

- **Landing page (`https://lmcs.episciences.org/2250`):** `HTTP 200`, `66,583` B, `errata=[]`.
- **VoR PDF (`https://lmcs.episciences.org/2250/pdf`):** `HTTP 200`, `523,210` B, `%PDF-`, **`46` pp.** (matches published `pp. 1–46`), `PDFKit` extract `143,570` UTF-8 B / `140,001` chars, SHA-256 `22c09267510021609a52c4c5929c895242597e678b5207ff817b3604c838687f` (exact match to `TARGET.md`).
- **Visual inspection (`read_file`, `page_image`, `medium`):** pp. `1` (title/submitted Jun. 24, 2005/published Mar. 23, 2006), `27` (§3.2 verbatim open question), `41`, and `42` (Appendix 1 definition of parameterized MS-transductions with finite set-variable parameters $W$).
- **Local dedup (`pathlib.glob`):** `3,307` `targets/*/TARGET.md` and `303` `targets/*/CONTESTED.md`: `0` sibling hits and `0` `CONTESTED.md` hits.
- **Repo search (`tools/novelty_grep.py --regex`):** `0` lines across `0/843` files (`1.16s`).

## 2. Citation Graph

- **OpenAlex (single-work):** `HTTP 200`, `W2150188203`, `cited_by_count=31`, `publication_year=2006`. (`cites:W2150188203` returned `HTTP 429` -> stopped immediately.)
- **CrossRef:** `HTTP 429` -> stopped immediately (`scout-5` had `HTTP 200`, `refby=16`, `update-to: None`).
- **Semantic Scholar (`ARXIV:cs/0510066`):** `HTTP 200`, `citationCount=53`, `53/53` returned (matches `scout-5`'s full list).
- **zbMATH:** `title`: `HTTP 200`, `n=4` (`Zbl 1126.03016` self `2006`, `errata=None`; `arXiv:2501.16170` **scanned in G2**; `On describing trees and quasi-trees from their leaves` = `2503.02672`; `Canonical graph decompositions via coverings` 2027); `Courcelle "Tutte decomposition"`: `HTTP 200`, `n=1` (self `Zbl 1126.03016`).
- **OpenCitations v2 (`doi:10.2168/LMCS-2(2:2)2006`):** `HTTP 200`, **`15/15` citing works returned**, **all `15` mapped** via `OpenAlex` single-work (`HTTP 200`):
  1. `(2008)` `10.1007/978-3-540-70575-8_1` — *Graph Structure and Monadic Second-Order Logic: Language Theoretical...* (no OA)
  2. `(2007)` `10.1016/j.jal.2007.05.001` — Courcelle, *Circle graphs and monadic second-order logic* (*JAL* 6(3):416–442, 2008; no OA, uses split decomposition)
  3. `(2013)` `10.1007/978-3-642-35843-2_24` — *Minimum Hull Set in Distance-Hereditary...* (unrelated, no OA)
  4. `(2019)` `10.1016/j.dam.2019.07.001` — *Grammars and clique-width bounds from split decompositions* (no OA)
  5. `(2011)` `10.1016/j.dam.2011.05.007` — `arXiv:0810.1823` (**scanned in G2**)
  6. `(2018)` `10.1016/j.jcss.2018.10.002` — `arXiv:1808.05017` (*Counting minimal transversals of $\beta$-acyclic hypergraphs*, unrelated)
  7. `(2013)` `10.1007/978-3-642-38768-5_32` — *On the Treewidth of Dynamic Graphs* (same as #8)
  8. `(2014)` `10.1016/j.tcs.2013.12.024` — `arXiv:1112.2795` (*On the treewidth of dynamic graphs*, unrelated)
  9. `(2023)` `10.1007/978-3-031-50524-9_14` — `arXiv:2311.17860` (*Verification of Subgraph Construction*, unrelated)
  10. `(2023)` `10.1016/j.procs.2023.08.219` — `arXiv:2307.10661` (*Mutual-visibility in distance-hereditary graphs*, unrelated)
  11. `(2012)` `10.1016/j.jctb.2012.09.006` — `arXiv:1008.0091` (*On the interlace polynomials*, unrelated)
  12. `(2006)` `10.1016/j.ic.2005.11.006` — *Recognizability, hypergraph operations, and logical types* (no OA)
  13. `(2007)` `10.1016/j.tcs.2007.10.046` — *The modular decomposition of countable graphs* (modular, not Tutte; no OA)
  14. `(2013)` `10.1007/s00453-013-9752-9` — `arXiv:1104.3283` (**scanned in G2**)
  15. `(2013)` `10.1007/s00453-013-9745-8` — `arXiv:1104.3284` (**scanned in G2**)

## 3. Mandatory 12 Registries + Local Snapshots

| Source | Status | Exact Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | OK | `0` lines across `0/843` files (`1.16s`) |
| `tools/isitsolved_watch.py query --no-fail` | OK | `0510066`: `{}`; `MS1 transduction`: `{}`; `Courcelle`: `2` unrelated (`IIS-O-5281`, `IIS-O-5204`); `Tutte decomposition`: `1` unrelated (`IIS-O-5222`); `SPQR`: `1` unrelated (`IIS-C-1504`) |
| `watch/snapshots/watch-2/palomar_175.xml` | OK | `0` hits |
| `https://mathdiscoveries.org/sitemap.xml` | `HTTP 200` | `552` URLs, `0` hits |
| `HAL` (`api.archives-ouvertes.fr`) | `HTTP 200` | `arx`: `4` unrelated (`0510066` substring); `doi`: `0`; `title`: `1` (self `hal-00334069`); `tutte_ms`: `0`; `courc_tutte`: `3` (`hal-00128622`, `hal-00879514`, `hal-00646514` book record) |
| `Zenodo` | `HTTP 200` | `arx`: `0`; `tutte`: `3,267` (broad "transduction" biology noise) |
| `Figshare` (`POST`) | `HTTP 200` | `arx`: `0`; `title`: `0`; `tutte`: `10` (unrelated physics/finance noise) |
| `DataCite` | Timeout | `3` queries timed out at `20,002–20,003` ms (`scout-5` previously got `0` on `cs/0510066`) |
| `hexagonmath.org/api/v1/works` | `HTTP 200` | `arx`: `0`; `courc`: `0`; `tutte`: `0`; `spqr`: `1` (`hexagon:2612.07389v1`, planar 4/3 Metric TSP — abstract inspected, unrelated) |
| `lefttosolve.com/api/problems` | `HTTP 200` | `arx`: `0`; `courc`: `1` (`seese-conjecture`); `tutte`: `1,234` (broad "decomposition" noise) |
| `arXiv API` | `HTTP 200` | `tutte_mso`: `3` (`cs/0510066v3`, `2112.06581v5`, `1304.0299v2` **scanned**); `spqr_mso`: `0`; `courc_decomp`: `6` (incl. `2503.02672`, `2111.04083` **scanned**, `1609.09675` **scanned**); `cmso_decomp`: `16` (incl. `2412.04970`, `2512.02617`, `2503.02672`, `2601.02999` **scanned**, `2607.10594` **scanned**); `cite_0510066`: `0` |
| `GitHub Issues` | `HTTP 200` | `ids`: `9` (dependency/frontend noise); `tutte`: `0` |
| `formal-math-studies-catalog-2026-12-26.json` | OK | `148` studies, `0` hits |
| `watch/WATCHLIST.md` | OK | `0` hits |

*(Note: `1337` covered via `watch-2` Sweep 175 `#4671`.)*

## 4. Web Searches (`search_web`, `16` Targeted Queries)

Checked Courcelle–Engelfriet (2012), Courcelle (*JAL* 2008 circle graphs, Part XVII check), Campbell–Guillon–Kanté–Kim–Köhler (*LMCS* 2026 `2412.04970`), Bojańczyk–Pilipczuk–Toruńczyk–Blumensath–Gajarský, Carmesin–Kurkofka, Grohe, Schirrmacher–Siebertz–Vigny, Lapointe–Lozin, Courcelle–Delhommé, Courcelle–Oum, Gioan–Paul–Tedder–Corneil, Pilipczuk–Wrochna (`1509.05896`), and Böltz/Cicerone–Di Stefano/Düntsch (`1` empty summary on `site:labri.fr`). **Zero** published solutions found giving a plain $\mathrm{MS}_1$ (no $\mathrm{C}_2$, no edge-set quantification, no linear order) transduction for Tutte decomposition of simple $2$-connected graphs.

## 5. Full-Text `PDFKit` Scans (`11` Additional Distinct Non-VoR OA PDFs + `3` Re-Scans)

Keyword regexes:
`tutte` = `\btutte\b|2-separation|3-connected component|\bspqr\b`;
`ms1` = `\bms_?1\b|\bmso_?1\b|without\s+counting|counting\s+is\s+necessary|whether\s+counting|plain\s+mso`;
`c06` = `0510066|canonical graph decompositions|lmcs.{0,12}2\(2:2\)`.

| PDF | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Hits (`tutte`/`ms1`/`c06`) | Assessment |
|---|---:|---:|---:|---:|---|---|---|
| `arx_0810_1823.pdf` | 45 | 493,676 | 123,395 | 122,122 | `7f81bdd41b8354c666c121c42beffbaea39ade303646578adb33414dd7a24166` | `3/0/0` | Gioan–Paul (2011) split decomposition / GLTs; unrelated |
| `arx_1104_3283.pdf` | 52 | 572,195 | 154,218 | 152,352 | `02f51a01980224b889e50ae900a670670db9e979c7fa33474c1808a092b5f485` | `2/0/0` | Gioan–Paul–Tedder–Corneil (2012) algorithmic split decomp; unrelated |
| `arx_1104_3284.pdf` | 27 | 359,746 | 82,735 | 81,472 | `8588c32eefd7705205371410e68277c13ce90812eeb08c1e6b5f91ba98d067db` | `0/0/0` | Gioan–Paul–Tedder–Corneil (2012) circle graph recognition; unrelated |
| `arx_1304_0299.pdf` | 20 | 378,188 | 41,480 | 40,838 | `0abaf8b982c90ef59ac8e9cb3a04b4277aebe5b5232b9379b3e6af7f2dc7becf` | `10/0/0` | Mach–Toufar (2013) amalgam-width / Tutte polynomial of matroids; unrelated |
| `arx_1505_06622.pdf` | 28 | 670,199 | 82,094 | 79,054 | `f4875260eb509f3da2cb91aeaf0264480b98830a5d981c66fdeaef87a811bf45` | `0/0/0` | Kotek–Veith–Zuleger (2016) MSO finite satisfiability; unrelated |
| `arx_1509_05896.pdf` | 34 | 946,617 | 121,280 | 119,057 | `d7a86d32462cfd59035cae341317adf8cdf1a2acad029b050ebffac56ec01fca` | `0/0/0` | Pilipczuk–Wrochna (2016) space efficiency on decompositions; unrelated |
| `arx_1609_09675.pdf` | 39 | 645,949 | 112,363 | 107,015 | `a41bde1bcfbb80e8c9c54c715581d93d07db9f33db48b0b41eaaae8a0def8030` | `0/0/0` | *LMCS* 2017 generalized trees; unrelated |
| `arx_2111_04083.pdf` | 32 | 1,182,872 | 78,306 | 75,561 | `b45b34498b68ba72796816a9338193e1a71fae7e713ceca48dd5cb45205aefa3` | `0/0/0` | *Fund. Inform.* 2022 order-theoretic trees; unrelated |
| `arx_2501_16170.pdf` | 65 | 1,778,110 | 190,045 | 183,535 | `f1e4177a7d9dd85be9b61030bf9270ece29cf56bd3435e84968172b9489813ed` | `5/0/31` | Jacobs–Knappe–Kurkofka (Mar 2026) local separations (combinatorial, no MSO/MS1 transduction) |
| `arx_2601_02999.pdf` | 29 | 693,403 | 84,058 | 81,682 | `0d2f46770fad55711109db386cf4d5208f3c9ed2ef0bda4115d1ce1db680bf9b` | `0/0/0` | Geniet–Ghasemi–Kanté (Jun 2026) linear decompositions of tournaments; unrelated |
| `arx_2607_10594.pdf` | 25 | 402,833 | 79,401 | 78,371 | `fa3ea03281d1033605f1d1b46c8012c2090c28739a3ff64f3a8a0f9e180af4bf` | `9/0/0` | Kalampakas (Sep 2026) rank-width $\le 2$ recognizability = CMSO (Clark–Whittle matroid 2-separations + CMSO split decomp; not $\mathrm{MS}_1$ Tutte) |
| **G2 New Total (`11` PDFs)** | **396** | **8,123,788** | **1,149,375** | **1,121,059** | — | — | **0 hits resolving plain $\mathrm{MS}_1$ Tutte decomposition** |

**Re-scans of `3` key G1 PDFs (exact text verified):**
- `arx_2412_04970.pdf` (`41` pp., `770,926` pdf B, SHA `7133216b…ca7`, Campbell–Guillon–Kanté–Kim–Köhler *LMCS* **22**(4:29), Dec. 14, 2026): verified verbatim p. 29:16 (*"and the Tutte decomposition of 2-connected graphs, but using incidence relation [Cou99]"*, solving only $\mathrm{C}_2\mathrm{MSO}$) and §7 Conclusion p. 29:38 (*"Also, naturally, the question arises whether counting is necessary or whether MSO is sufficient to transduce such decompositions."*).
- `arx_2512_02617.pdf` (`20` pp., `747,185` pdf B, SHA `8b2162d8…acce`, Campbell–Köhler May 2026): `tutte=0`, `ms1=0`, `c06=1`.
- `arx_2503_02672.pdf` (`45` pp., `583,622` pdf B, SHA `e8c71db4…8446`, Courcelle Mar 2025): `tutte=0`, `ms1=0`, `c06=3`.

## 6. Disclosed Residuals

- `OpenAlex cites:W2150188203` and `CrossRef` returned `HTTP 429` -> stopped immediately (`scout-5` had `CR 200 refby=16`).
- `DataCite` `3` queries timed out (`20,002–20,003` ms; `scout-5` got `0` results on `cs/0510066`).
- Closed-access/monograph sources not full-text scanned: Courcelle & Engelfriet (2012, CUP *Graph Structure and Monadic Second-Order Logic*), Courcelle (2008) *JAL* 6(3):416–442 (`10.1016/j.jal.2007.05.001`, circle graphs via split decomposition), `OCv2` `#1`/`#3`/`#4`/`#12`/`#13`, and non-arXiv items in `S2 53/53`.
- Broad-keyword uninspected tails on `Zenodo` (`tutte`: `3,267`), `Figshare` (`tutte`: `10`), `lefttosolve.com` (`tutte`: `1,234`), and `GitHub` (`ids`: `9` unrelated noise).
- `site:labri.fr` `search_web` returned empty summary.
- Anti-bot/paywalled/skipped sources per charter: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` used), `MathSciNet`, `Google Scholar`, paywalled venues.
- `watch-1` is **excluded from Gate 3** on `courcelle-lmcs2006-tutte-ms1-transduction`.
