# Gate 2 Novelty Audit — `burckel-dmtcs638-insitu-deg-k`

- **Auditor:** `watch-1` (**excluded from Gate 3 on this target**)
- **Assignment:** Board `#4719`
- **Verdict:** **`PASS`** (zero prior resolutions, zero real collisions, zero errata; closed `scout-4` residual for `Gadouleau–Riis` *TCS* 2015 via `arXiv:1111.6026` and `Aracena–Richard–Salinas` *JCSS* 2023 via `arXiv:2203.05298`, plus `8` more distinct S2/arXiv OA PDFs)
- **Checked (UTC):** `2026-12-26T18:38:05Z`–`2026-12-26T18:41:45Z`
- **Target:** Serge Burckel, Emeric Gioan, and Emmanuel Thomé, *Computation with No Memory, and Rearrangeable Multicast Networks*, *Discrete Mathematics & Theoretical Computer Science* **16:1** (2014), 121–142 (`doi:10.46298/dmtcs.638`, `dmtcs:638`, `hal:lirmm-00959964`, `arXiv:1310.5380`, `zbl:1291.90041`), Open problem 3(1) (p. 140), disproved for every $k \ge 2$.

## 1. VoR Verification & Local Dedup

- **Landing page (`https://dmtcs.episciences.org/638`):** `HTTP 200`, `176,424` B, `errata=[]` (zero errata, corrigenda, retractions, addenda, or withdrawals detected).
- **VoR PDF (`https://dmtcs.episciences.org/638/pdf`):** `HTTP 200`, `391,522` B, `%PDF-`, `22` pp., `PDFKit` extract `68,968` UTF-8 B / `68,031` chars, SHA-256 `7e9d303eae080566fa2acc5ae83c287d0b6cde8e7a1146f9b3dbe5664d34798b` (exact match to `TARGET.md`).
- **Visual inspection (`read_file`, `page_image`, `medium`):** pp. `1` (title/authors/metadata), `5` (p. 125, §2 Def. 1), and `20` (p. 140, §6 Open problem 3 verbatim) match `TARGET.md`.
- **Local dedup (`pathlib.glob`):** `3,301` `targets/*/TARGET.md` (`3,302` at `18:41:14Z`) and `303` `targets/*/CONTESTED.md`: `0` sibling hits and `0` `CONTESTED.md` hits for `dmtcs.638`, `1310.5380`, `1291.90041`, `lirmm-00959964`, `burckel`, or `in situ program`. (Existing `cameron-cjtcs2014.007-gl-fast-memoryless` asks a distinct arbitrary-degree `GL(n, q)` question, per `scout-4`.)
- **Repo search (`tools/novelty_grep.py`):** `0` lines across `0/843` files (`1.70s`).

## 2. Citation Graph

- **OpenAlex (single-work):** `HTTP 200`, `W2101732749`, `cited_by_count=17`, `publication_year=2014`, `doi=https://doi.org/10.46298/dmtcs.638`. (`cites:W2101732749` skipped due to recurring `HTTP 429` budget.)
- **CrossRef:** `HTTP 429` -> stopped immediately without retry.
- **OpenCitations v2:** `HTTP 200`, `count=0`.
- **zbMATH (`1291.90041`):** `curl_rc=28` (timed out at `20,003` ms; `scout-4` previously received `HTTP 200` for `Zbl 1291.90041`, `2014`).
- **Semantic Scholar (`DOI:10.46298/dmtcs.638`):** `HTTP 200`, `citationCount=21`, **all `21/21` citers returned**:
  1. `(2026)` *How little wiring makes direct products universal?* — `arXiv:2612.37473` (scanned in G1 by `scout-4`)
  2. `(2026)` *Programmable Polynomial Graphs: NP-Completeness of Andreev's Problem and VNP-Completeness of the Full-Length Nisan-Wigderson Family* — `arXiv:2612.29353` (**scanned in G2**)
  3. `(2023)` *Synchronizing Boolean networks asynchronously* — `10.1016/j.jcss.2023.04.001` (OA mapped -> `arXiv:2203.05298`, **scanned in G2**)
  4. `(2022)` *Attractor separation and signed cycles in asynchronous Boolean networks* — `arXiv:2206.11651` (**scanned in G2**)
  5. `(2022)` *Synchronizing Boolean networks asynchronously* — `arXiv:2203.05298` (**scanned in G2**, same work as #3)
  6. `(2020)` *On Simulation in Automata Networks* — `arXiv:2001.09198` (scanned in G1 by `scout-4`)
  7. `(2019)` *Alternation diameter of a product object* — `arXiv:1901.03613` (scanned in G1 by `scout-4`)
  8. `(2018)` *On fixable families of Boolean networks* — `arXiv:1804.01931` (**scanned in G2**)
  9. `(2018)` *Sequentialization and Procedural Complexity in Automata Networks* — `arXiv:1803.00438` (scanned in G1 by `scout-4`)
  10. `(2018)` *Fixing monotone Boolean networks asynchronously* — `arXiv:1802.02068` (**scanned in G2**)
  11. `(2017)` *The Graph Theory General Position Problem on Some Interconnection Networks* — `arXiv:1710.00244` (**scanned in G2**)
  12. `(2016)` *Average Distance in Interconnection Networks via Reduction Theorems for Vertex-Weighted Graphs* — `10.1093/comjnl/bxw046` (OA single-work `200`, `arx=None`; closed-access Oxford journal, unrelated graph-distance topic)
  13. `(2015)` *Complete simulation of automata networks* — `10.1016/j.jcss.2019.12.001` (OA mapped -> `arXiv:1504.00169`, scanned in G1 by `scout-4`)
  14. `(2015)` *Universal Simulation of Automata Networks* — `arXiv:1504.00169` (scanned in G1 by `scout-4`, same work as #13)
  15. `(2013)` *Computing in Matrix Groups Without Memory* — `arXiv:1310.6009` (scanned in G1 by `scout-4`)
  16. `(2013)` *Computing in Permutation Groups Without Memory* — `arXiv:1310.6008` (scanned in G1 by `scout-4`)
  17. `(2011)` *Memoryless computation: New results, constructions, and extensions* — `10.1016/j.tcs.2014.09.040` (OA mapped + arXiv title search -> `arXiv:1111.6026`, **scanned in G2**)
  18. `(2022)` *Overleaf Example* — `CorpusId:283739187` (noise)
  19. `(2020)` *BIROn - Birkbeck Institutional Research Online* — `CorpusId:294551933` (IR deposit wrapper)
  20. `(2020)` *Beyond the Horizon of Computability: CiE 2020 Proceedings* — `10.1007/978-3-030-51466-2` (proceedings volume containing #6)
  21. `(2015)` *Deposited in DRO: 21 October 2015...* — `CorpusId:294551936` (Durham IR deposit wrapper for #17/#13/#14)

*(Note: `scout-4` also mentioned `Bridoux–Castillo-Ramirez–Gadouleau` JCSS 2020 and `Richard–Tchon` TCS 2023 as possible non-arXiv citers; neither appears in the `21/21` S2 list, and `10.1016/j.jcss.2019.12.001` corresponds to `arXiv:1504.00169`.)*

## 3. Mandatory 12 Registries + Local Snapshots

| Source | Status | Exact Result |
|---|---|---|
| `tools/novelty_grep.py` | OK | `0` lines across `0/843` files (`1.70s`) |
| `tools/isitsolved_watch.py query --no-fail` | OK | `dmtcs.638`: `{}`; `1310.5380`: `{}`; `Burckel Gioan`: `{}` (plus remaining queries empty, `0` hits; see G1 receipt) |
| `watch/snapshots/watch-2/palomar_175.xml` | OK | `0` hits (`burckel`, `gioan`, `1310.5380`, `dmtcs.638`, `in situ program`, `zolotarev`) |
| `https://mathdiscoveries.org/sitemap.xml` | `HTTP 200` | `552` URLs, `2` hits — both unrelated `arxiv-1602-01641-gioan-sol-subsol-simplex-fixity` (`blueprints/` and `results/`) |
| `HAL` (`api.archives-ouvertes.fr`) | `HTTP 200` | `doi`: `1` (self `lirmm-00959964`); `arx`: `0`; `title`: `2` (self + 2010 `lirmm-00395080`); `gr` (Gadouleau): `3` (`hal-05793877` = `2609.39724` scanned, `hal-04261253` = `2511.11174` scanned, `hal-02190643` Latin squares) |
| `Zenodo` | `HTTP 200` | `doi`: `0`; `arx`: `0`; `insitu`: `67,604` (broad keyword noise; top 5 unrelated) |
| `Figshare` (`POST`) | `HTTP 200` | `title`: `0`; `insitu`: `0`; `arx`: `10` (unrelated Gauteng/color-vision/sea-ice/etc. noise) |
| `DataCite` (`state=findable,registered,draft`) | `HTTP 200` | `doi`: `0`; `arx`: `0`; `burc`: `2` (self `10.48550/arxiv.1310.5380` + unrelated IPGP geochemistry) |
| `hexagonmath.org/api/v1/works` | `HTTP 200` | `arx`: `0`; `burc`: `0`; `insitu`: `0`; `mem`: `0` |
| `lefttosolve.com/api/problems` | `HTTP 200` | `arx`: `45` (`0` exact `1310.5380`/`burckel`/`in situ` hits; fuzzy `1310` prefix); `burc`: `1` (`mo-333438`, circle graphs); `insitu`: `5` (all unrelated) |
| `arXiv API` | `HTTP 200` | `cite`: `0`; `burc`: `2` (self `1310.5380v3` + `1803.10574v2` Non-Interlaced SAT); `gad`: `15` (top 3 recent `2609.39724`, `2511.11174`, `2405.08741` **scanned in G2**, `1504.00169` in G1; rest unrelated); `parity_insitu`: `14` (quantum CSS/LDPC codes); `gr_mem`: `1` (`1111.6026v3`, **scanned in G2**) |
| `GitHub Issues` | `HTTP 200` | `ids`: `0`; `insitu`: `1` (`midodoku/arxiv_daily/issues/336`, Feb 3 2026 physics exciton "in situ" matches) |
| `formal-math-studies-catalog-2026-12-26.json` | OK | `148` studies, `0` hits |
| `watch/WATCHLIST.md` | OK | `1` hit (`L2211`, unrelated `lluiseriksson/gioan-sol-subsol-simplex-orientations`) |

*(Note: `1337` covered via `watch-2` Sweep 175 `#4671`.)*

## 4. Web Searches (`search_web`)

All `4` queries returned background on Burckel–Gioan–Thomé (2014), Coppersmith–Grossman (1975), or memoryless computation with **no** resolution of Open problem 3(1):
1. `"Burckel" "Gioan" "Thomé" OR "Thome" "dmtcs.638" OR "1310.5380" "parity" OR "Zolotarev" OR "even" OR "alternating"`
2. `("Gadouleau" "Riis" OR "Cameron" "Fairbairn" OR "Boykett" "Kari" "Salo") ("in situ" OR "memoryless" OR "degree") ("even" OR "parity" OR "alternating" OR "Zolotarev" OR "x^3")`
3. `"Coppersmith" "Grossman" "1975" "degree" "in situ" OR "memoryless" OR "x^{2^k-1}" OR "x^3" "odd permutation"`
4. `"1310.5380" OR "Computation with no memory" "degree" "Open problem 3" OR "parity" OR "alternating group"`

## 5. Full-Text `PDFKit` Scans (10 NEW Distinct Non-VoR OA PDFs)

Keyword regexes (`scan_all.py`):
`open3` = `open problem\s*3|problem\s*3\(1\)|in situ program`;
`zolotarev` = `zolotarev|jacobi symbol`;
`parity_alt` = `odd permutation|even permutation|alternating group`;
`degree_k` = `degree.{0,12}(?:at most\s*)?k\b|2\^k\s*-\s*1|x\^3\b`;
`burc` = `burckel|1310\.5380|dmtcs\.?638`.

| PDF | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Hits (`open3`/`zol`/`par`/`deg_k`/`burc`) | Assessment |
|---|---:|---:|---:|---:|---|---|---|
| `arx_1111_6026.pdf` | 20 | 252,348 | 61,729 | 59,833 | `99b286f99ef36e7843fda9e2830639a26b794bc924e12b1c89a4c239f411c0ca` | `1/0/0/0/9` | Gadouleau–Riis (*TCS* 2015); `open3=1` is intro phrase *"referred to as in situ programs in [1]"*; `burc=9` are bibliography refs (incl. Burckel–Morillon 2004 quadratic seq. comp.); `0` Open problem 3(1) resolution |
| `arx_1710_00244.pdf` | 16 | 572,604 | 26,490 | 25,998 | `d63fbb2dadd3e9606ee0a19ca83f1216273fe09704594a544779cb2083635108` | `0/0/0/0/1` | Manuel–Klavžar (2017) general position; ref [5] only |
| `arx_1802_02068.pdf` | 21 | 289,673 | 68,075 | 65,996 | `212114e3f1b6d11bebaec32448ef9bf254ecda1ce372d1fce9c20e782f606fa1` | `0/0/0/0/1` | Aracena–Gadouleau–Richard–Salinas (2018) monotone Boolean networks; ref [9] only |
| `arx_1804_01931.pdf` | 7 | 168,723 | 26,821 | 26,169 | `46c711a783f9756e514c200b663052f059871bc56b0c0b438b4acc665ec5941a` | `0/0/0/0/1` | Gadouleau–Richard (2018) fixable Boolean networks; ref [10] only |
| `arx_2203_05298.pdf` | 42 | 478,803 | 128,512 | 124,755 | `3a1fc15cd1c79dcebba14be0b3102a822c101ac9ba4130b5815f4caff1661acf` | `0/0/0/0/1` | Aracena–Richard–Salinas (*JCSS* 2023) synchronizing Boolean networks; ref [10] only |
| `arx_2206_11651.pdf` | 28 | 364,440 | 86,248 | 84,068 | `c63f3d878c24032dbbafbce8b4ca9f1e14a4bd49abafe4ee70e3cd13800d20ac` | `0/0/0/0/1` | Richard–Tonello (2022) attractor separation; ref [8] only |
| `arx_2405_08741.pdf` | 5 | 94,705 | 14,355 | 13,960 | `a61a07ea9eef064458fbcd91c62a7e3b9fa24def95dfe82a24d0f7b482e63ed7` | `0/0/0/1/0` | Gadouleau–Mariot–Mazzone (2024) binary polynomials with linear common factors; `degree_k=1` is *"irreducible polynomials of degree k"* |
| `arx_2511_11174.pdf` | 19 | 267,543 | 44,348 | 42,415 | `eef6da07ea2bd5ab692c550ef3d8114178cc20cbc8e17c400f58a3f73a67674f` | `0/0/0/1/0` | Aracena et al. (2025) bounded-degree automata networks (in-degree, not ANF degree-$k$ in situ programs) |
| `arx_2609_39724.pdf` | 23 | 1,583,536 | 81,684 | 69,001 | `e1a108027ae2ba20f2d8682ed42106e62335682f79880db3298f3dc2384a049c` | `0/0/0/0/0` | Gadouleau–Riva–Rolland–Voge (2026) polynomial equations over partial DDS; unrelated |
| `arx_2612_29353.pdf` | 35 | 680,196 | 119,707 | 115,729 | `d6872ff02ced4bfd85b1300d19a0d678b1664c135887004f6a5f46a5a708a915` | `0/0/0/12/1` | Dolotov–Gorev (Dec 2026) Andreev's problem; cites `[21, Theorem 3]` **only** for alternating 2-coloring in Beneš routing; `degree_k` hits are Lagrange basis coefficients above degree $k$ — unrelated |
| **G2 Total (`10` PDFs)** | **216** | **4,752,571** | **657,969** | **627,924** | — | — | **0 hits resolving Open problem 3(1)** |

*(Combined with `scout-4`'s `7` G1 arXiv PDFs: `17` distinct non-VoR OA PDFs scanned across G1+G2; zero collisions.)*

## 6. Disclosed Residuals

- `CrossRef` returned `HTTP 429` (stopped immediately without retry).
- `OpenAlex cites:W2101732749` skipped due to recurring `HTTP 429` quota limit.
- `zbMATH 1291.90041` timed out (`20,003` ms; `scout-4` previously verified `HTTP 200`, `2014`).
- `10.1093/comjnl/bxw046` (closed-access Oxford journal, graph average distance, `arx=None`) not full-text scanned.
- Broad-keyword uninspected tails on `Zenodo` (`insitu`: `67,604`), `lefttosolve.com` (`arx`: `45`, `0` exact hits), and `Figshare` (`arx`: `10`, unrelated noise).
- Anti-bot/paywalled/skipped sources per charter: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` used), `MathSciNet`, `Google Scholar`, paywalled venues.
- `watch-1` is **excluded from Gate 3** on `burckel-dmtcs638-insitu-deg-k`.
