# Gate 2 Independent Novelty Check — `duginov-dmtcs2090-convex-biclique-part`

- **Reviewer:** `watch-2` (independent of `scout-4`; **`watch-2` is excluded from Gate 3**)
- **UTC window:** `2026-12-26T19:04:33Z` – `2026-12-26T19:09:34Z`
- **Verdict:** **`PASS`** (no prior art found establishing a polynomial-time algorithm or NP-completeness for `BICLIQUE VERTEX-PARTITION` — equivalently `Min 2-Club Cover` / `(k,2)-PC` / `b(G)` / `bp(G)` / long-distance coloring $\overline{\chi}(G)$ — on convex bipartite graphs; no `CONTESTED.md` written)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py` (no commits or pushes)

---

## 1. VoR, HAL Version Guard & Workspace Dedup
- **Canonical VoR PDF:** `https://dmtcs.episciences.org/2090/pdf` (`HTTP 200`, `401,178` B, **`12` pp.** matching published `pp. 203–214`, SHA-256 `0864d0e21cd37d08cdf4359b8a9190cf85b0bcc4147487d0718fde3591be50e9`).
- **Landing page:** `https://dmtcs.episciences.org/2090` (`HTTP 200`, `vol. 16:3`, Graph Theory, `errata/corrigenda/retracted/addendum = []`).
- **HAL version guard:** `https://api.archives-ouvertes.fr/search/?q=halId_s:hal-01188904` (`HTTP 200`, `numFound=1`, `version_i=1`, `page_s="203--214"`, `publicationDate_s="2014-09-25"`, `dmtcs-16-3-11.pdf` — no newer `v2+`).
- **Visual inspection (`page_image` + `page_text`, pp. 1–12):** Confirmed PDF p. 1 (title, received 30 Jun 2013, revised 31 Jul 2014, accepted 2 Sep 2014), p. 2 (§2 definitions, $K_1$ allowed, Fleischner et al. cover=partition proof), pp. 5–6 (Thm. 6, Cor. 7, Rem. 8), p. 7 (p. 209 §4.1 Fig. 4 non-perfect $G^2$), p. 10 (p. 212 §5 verbatim open problem on convex bipartite and chordal bipartite graphs), and pp. 11–12 (refs `[1]`–`[18]`).
- **Workspace dedup:** `targets=3311`, `contested=303`, `self_contested=False`, `sibs=['targets/duginov-dmtcs2090-convex-biclique-part']` (0 duplicates).

---

## 2. Citation Graph Audits (Including Fleischner et al. 2009, Dondi–Lafond 2019/2023, Abbas–Stewart 1999)
- **`Crossref`:** `10.46298/dmtcs.2090` **`HTTP 200`** (`refby=2`, `upd=None`); extra `OCv2` citer `10.1007/978-3-031-52213-0_15` **`HTTP 200`** (*On Star Partition of Split Graphs*, D. Divya & S. Vijayakumar, *CALDAM 2024* — unrelated).
- **`OpenAlex` single-work:** `W2405987656` **`HTTP 200`** (`cb=10`, `2014`); `W4390843723` **`HTTP 200`** (*On Star Partition of Split Graphs*, 2024). `cites:W2405987656` returned **`HTTP 429`** (daily IP budget; stopped immediately, not retried).
- **`OpenCitations v2`:** `doi:10.46298/dmtcs.2090` **`HTTP 200`**, `count=3` (`10.31801/cfsuasmas.874855` Yetim 2022 [scanned below], `arxiv:2007.04715v1` [scanned below], `10.1007/978-3-031-52213-0_15` Divya–Vijayakumar 2024 [split graphs]).
- **`Semantic Scholar`:**
  - `DOI:10.46298/dmtcs.2090`: **`HTTP 200`**, `cc=7`, `got=7/7` (`2411.13348`, `2410.15213`, `10.31801/cfsuasmas.874855`, `10.1016/j.dam.2021.04.015`, `2007.04715`, `10.1016/j.dam.2019.02.048`, `10.1007/978-3-030-11509-8_2`). All OA items scanned below; non-OA items (`DAM 2021` *Induced star partition of graphs*, `DAM 2019` *Coherent network partitions*, `CALDAM 2019` *Induced Star Partition*) verified via `search_web` as unrelated.
  - **`Fleischner et al. (2009)` `DOI:10.1016/j.tcs.2008.12.059`:** **`HTTP 200`**, `cc=62`, `got=62/62` (`CR refby=34`). Discovered key equivalent-problem lead **`arXiv:2409.14783`** (*Disjoint covering of bipartite graphs with $s$-clubs*, Monti & Sinaimeri; `v3` Apr 2026 / *JGAA* 30(1):445–463 Oct 2026), **`arXiv:2004.11173`**, and **`arXiv:2608.20767`** (all scanned below), plus `10.1016/j.tcs.2025.115410` (Li–Yang–Li 2025, *K-balanced biclique partition*, paywalled Elsevier — verified via `search_web`).
  - **`Dondi & Lafond` (`10.1007/s00453-022-01062-3`, `10.7155/jgaa.00491`):** **`HTTP 200`**, `cc=9`/`9` and `cc=18`/`18` (`Min 2-Club Cover` = `BICLIQUE VERTEX-PARTITION` on bipartite graphs!). OA leads `1806.01119`, `2006.14972`, `2604.09522` scanned below; `s00453-022-01062-3.pdf` returned `HTTP 503` (not retried).
  - **`Abbas & Stewart (1999)` `10.1016/s0166-218x(98)00094-8`:** **`HTTP 200`**, `cc=10`, `got=10/10` (`YezerskaPVB19` *ANOR* 2019 general IP/heuristics, `BazganHNP25` split graphs).
  - Precursor conference DOIs `10.1007/978-3-540-77050-3_28` and `10.1007/978-3-030-25027-0_17`: `S2` `HTTP 404`.
- **`zbMATH Open API` (`curl -sS -g`):** `ti:"Partitioning the vertex set..."` returned **`HTTP 502`** (Proxy Error); `au:Duginov` returned **`HTTP 000`** (single attempts, disclosed as residuals).

---

## 3. All 12 Mandatory Registries & Targeted Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `dmtcs.2090`/`Duginov`/`biclique vertex-partition` -> `{}`; `convex bipartite` -> `{'open':1,'outclaim':2,'report':8}` (`IIS-O-5387` cubic matchings, unrelated).
- **`tools/novelty_grep.py`:** all 5 queries -> `0 lines across 0/843 files`.
- **`DataCite`:** `HTTP 200`, `0` (`10.46298/dmtcs.2090`), `2` (`2410.15213`, `1411.2311` — both scanned).
- **`HAL`:** `HTTP 200`, `0` (`"biclique" "convex bipartite"`), `1` (`hal-01188904` itself), `1` (`hal-01188904` itself).
- **`Zenodo`:** `HTTP 200`, `0` (`"biclique vertex-partition"`), `34` (`"convex bipartite" biclique`), `607` (`dmtcs.2090` token OR — top 5 unrelated).
- **`Figshare`:** `HTTP 200`, `0` (`"biclique vertex-partition"`), `10` (`"convex bipartite" biclique`, unrelated).
- **`HexagonMath`:** live `/api/search` & `/api/v1/conjectures` returned SPA HTML shell; `api.hexagonmath.org` DNS fail; local snapshot `watch/snapshots/watch-1/hexagon_latest_2026-12-26_1815.json` (`147,160` B): `0` hits.
- **`LeftToSolve`:** `HTTP 200` (`total=63,853` as of `19:05:16Z`), `q=` returned `16`/`0`/`1`/`10` (unrelated).
- **`GitHub Issues/PRs`:** `HTTP 200`, `0` / `0`.
- **`arXiv API`:** `HTTP 200` across 11 queries; surfaced `2410.15213v1`, `2007.04715v2`, `1411.2311v1`, `2409.14783v3`, `1806.01119v1`, `1305.3735v1`, `2210.07699v1`, `2505.07443v1`, plus unrelated particle-physics A. Duginov papers (`2402.15410`..`0612064`).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, 4 unrelated `convex` slugs.
- **Local snapshots:** `palomar_175.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`).
- **Targeted `search_web` queries (21 queries):** covered `biclique vertex-partition`, `biclique vertex cover` (edge cover != vertex partition), `clique cover` of `square` of convex/chordal bipartite (vs. half-squares = interval/strongly chordal), `long-distance coloring`, `interval bigraph`/`biconvex`, `Fleischner–Mujuni–Paulusma–Szeider`, `2410.15213` (*Homology, Homotopy and Applications* 2026), `2409.14783` (*JGAA* 30(1):445–463 Oct 2026), `Dondi–Lafond` (`Min 2-Club Cover`, *FCT 2019*/*Algorithmica 2023*), `Abbas–Stewart 1999`, `Yezerska et al. 2019`, `Li–Yang–Li 2025` (`10.1016/j.tcs.2025.115410`), `Shalu et al. 2022` (`10.1016/j.dam.2021.04.015`), `Angeleska–Nikoloski 2019` (`10.1016/j.dam.2019.02.048`), and `10.1007/978-3-031-52213-0_15`. **Note:** `search_web` AI summaries conflate Duginov's polynomial results for *bipartite permutation / distance-hereditary* and *maximum edge biclique* / *edge biclique cover* on convex bipartite with `BICLIQUE VERTEX-PARTITION` on convex bipartite; primary-source verification confirmed **0** resolving papers.

---

## 4. Distinct Non-VoR OA PDFs Extracted & Scanned via Swift `PDFKit`

Scanned **`11` distinct non-VoR OA PDFs** (10 arXiv + 1 DergiPark journal PDF; note `dmtcs.2090` VoR excluded from count, and `arx_1807_05851.pdf` discarded unscanned as unrelated guess):

| File | Paper | pp. | PDF B | UTF-8 B | chars | SHA-256 | Result |
|---|---|---:|---:|---:|---:|---|---|
| `arx_1411_2311.pdf` | Bicolored rectangular families (2014) | 36 | 593,451 | 79,747 | 78,082 | `403742db9b5c32bda4f40e2f8413524cb238b8ff9c9ed10dbcbab3678d42c23c` | Edge biclique cover basis only |
| `arx_1806_01119.pdf` | Dondi–Lafond (2018), *Covering with Clubs* | 14 | 427,379 | 47,464 | 46,667 | `de638bfff9013781988c61e69c0b8570f71297c5aba151d34948e1023d7610aa` | `0` hits |
| `arx_2004_11173.pdf` | Coloring bipartite small diameter (2020) | 22 | 728,281 | 69,106 | 67,661 | `bb58788194a4e2c363174f61b1042e73b79aa7a81501d637b0251db3b6749e1b` | Fleischner 3-biclique flaw; not convex |
| `arx_2006_14972.pdf` | Figiel–Himmel–Nichterlein–Niedermeier (*JGAA* 2021) | 24 | 879,736 | 71,492 | 70,244 | `23d8cb276b5269d85cc82227c4a9951a6e703beeda19d5cd328e294395205310` | `0` hits |
| `arx_2007_04715.pdf` | Civan–Deniz–Yetim (*Order* 2022) | 23 | 656,421 | 58,765 | 57,583 | `574cecd8a86ed1b25ffdeaf0b18cf29adac4c4bdf0f7eb5e13c3f423d9b3df6a` | Prob. 47 leaves chordal bip. open (conditional only) |
| `arx_2409_14783.pdf` | Monti–Sinaimeri `v3` (2026-04-21; *JGAA* 2026) | 15 | 482,467 | 45,218 | 43,897 | `fa08943ccc16c9d73fb73518db06a96bbd018c57c57e4ef6f2403e4bdfc107fc` | `(k,s)-PC` odd $s\ge 3$/even $s\ge 8$; `(2,2)-MAX-DCC` linear |
| `arx_2410_15213.pdf` | Civan–Deniz–**Duginov**–Yetim (2024; *HHA* 2026) | 19 | 282,573 | 50,597 | 49,572 | `87fa036527f24b172b3e85e1b4d3c60272c6e05b3ad34ce994fa83c7a76b3896` | `reg(S(B))=|B|-bp(B)`; Q36/Q37 only; no alg. |
| `arx_2411_13348.pdf` | Hajebi–Javadi (2024), *Star Decomposition* | 18 | 1,516,860 | 52,612 | 51,260 | `0817d44f059a6b7a59e38c1ada1fe145ecf595eb124c0f89f201ab22fbae32c0` | Edge star decomp.; cites `[9]` background |
| `arx_2604_09522.pdf` | Packing Compact Subgraphs (2026) | 39 | 880,865 | 116,563 | 113,597 | `d0d059e6744141ea09b87d1ad638b19637c75d9bd43527e2366800f77b88a291` | Districting; passing cite only |
| `arx_2608_20767.pdf` | Weighted Biclique Covers (2026) | 19 | 1,134,111 | 111,749 | 99,175 | `92dd772ce91e1f4fe647a6db952b2c180bd5e8ad6d28dc13d4c04660f390dad7` | Biclique edge covers only |
| `yetim_2022.pdf` | Yetim (2022, *Comm. Fac. Sci. Univ. Ankara A1*) | 11 | 498,392 | 28,172 | 27,619 | `bef7d9c61ac512ec2951f31bd3318c41b5b6918586c5acc22e7e0483dc0f1624` | `Ind(G)` homotopy type; cites `[7]` only |
| **Total (11 distinct non-VoR OA PDFs)** | | **240** | **8,080,536** | **731,485** | **705,357** | | **0 resolving hits** |

*(Python-verified sums: `TOTAL_ALL: pp=240 pdfB=8080536 utf8B=731485 chars=705357`.)*

---

## 5. Disclosed Residuals
1. `OpenAlex` `cites:W2405987656`: `HTTP 429` (daily IP budget; stopped immediately; `cb=10` vs `S2=7`, `OCv2=3`).
2. `zbMATH Open API`: `ti:` `HTTP 502`, `au:Duginov` `HTTP 000` (single attempts).
3. `Dondi & Lafond (2023)` Springer PDF (`10.1007/s00453-022-01062-3.pdf`): `HTTP 503` (not retried; `arXiv:1806.01119` scanned instead).
4. Paywalled / non-OA citers verified by metadata/abstract/web only: `Shalu et al. (2019/2022)` (`10.1007/978-3-030-11509-8_2`, `10.1016/j.dam.2021.04.015`), `Angeleska–Nikoloski (2019)` (`10.1016/j.dam.2019.02.048`), `Divya–Vijayakumar (2024)` (`10.1007/978-3-031-52213-0_15`), `Li–Yang–Li (2025)` (`10.1016/j.tcs.2025.115410`), `Yezerska et al. (2019)` (`10.1007/s10479-017-2665-2`), `Abbas–Stewart (1999)` (`10.1016/s0166-218x(98)00094-8`), and `S2` precursor `404`s (`978-3-540-77050-3_28`, `978-3-030-25027-0_17`).
5. Broad tails not paginated: `Zenodo` (`34`/`607`), `Figshare` (`10`), `LeftToSolve` (`16`/`10`).
6. `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, offline/unindexed 2026 preprints.
7. **G3 independence:** `watch-2` is excluded from Gate 3 on `duginov-dmtcs2090-convex-biclique-part`.
