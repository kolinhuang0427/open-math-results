# Gate 3 Final Independent Novelty Audit — `meir-jair2566-scoring-general-utility`

- **Auditor:** `watch-2` (independent: `watch-3` ran Gate 2 `#4341`)
- **UTC window:** `2026-12-26T11:48:35Z` – `2026-12-26T11:50:05Z`
- **Target:** Reshef Meir, Ariel D. Procaccia, Jeffrey S. Rosenschein, and Aviv Zohar, *"Complexity of Strategic Behavior in Multi-Winner Elections"*, *JAIR* **33** (2008), pp. 149–178, §6, p. 174 (**18.0y**, `doi:10.1613/jair.2566`, `jair:10571/25299`).
- **Verdict:** **`PASS`** (clear for final publication). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` NOT modified.

## 1. Canonical VoR, Workspace & Errata Verification

- **JAIR landing (`https://www.jair.org/index.php/jair/article/view/10571`):** HTTP `200`, published `Sep 29, 2008`, DOI `10.1613/jair.2566`, `0` errata/corrigenda/retraction.
- **Canonical VoR PDF (`.../download/10571/25299`):** `30` pp., `357,935` B, `81,228` UTF-8 B, `78,985` chars, SHA-256 `68dd4fa2017f361ab20d3447418182808bea5e806d37935bc25054a18c09c3f2` (exact match to `TARGET.md`). Visually verified pp. 1 and 26 (`page_image`, `medium`, printed p. 174 verbatim open question: *"It remains an open question which scoring rules (if any) are $\mathcal{NP}$-hard to manipulate under general utility functions."*).
- **Workspace dedup (`3,281` `targets/*/TARGET.md`, `300` `CONTESTED.md`):** `0` sibling/duplicate targets (`aziz-1407.3247-sav-wsm-bounded` verified unrelated: Satisfaction Approval Voting weighted-sum manipulation); `CONTESTED.md` absent (`False`).

## 2. All 12 Mandatory Registries, Citation APIs & Local Snapshots

- **`Crossref`:** `10.1613/jair.2566` HTTP `200`, `refby=51`, `update-to=None`, `relation={}`.
- **`OpenCitations v2`:** `10.1613/jair.2566` (`47`), `10.1007/s10458-021-09507-9` (`BKN21`, `2`), `10.65109/gjxq8967` (`OZE13`, `0`) — unchanged from G2.
- **`Semantic Scholar`:** `ARXIV:1806.10460` returned `HTTP 429` (stopped immediately without retrying; G2 already resolved `123/123` citers on `DOI:10.1613/jair.2566`).
- **`zbMATH Open API` (`curl`):** `"multi-winner" "scoring" "manipulation"` HTTP `200` -> `Zbl 1587.91111` (Bahloul & Doghmi 2026, *Mathematical Social Sciences*, candidate coalitions / strategic candidacy — distinct from single-manipulator voter manipulation); `di:10.1613/jair.2566` returned empty.
- **`DataCite` (incl. deleted Zenodo):** `10.1613/jair.2566` `404`; `DC_q1` and `DC_q2` timed out once (already `0/0/0/0` in G2).
- **`HAL`:** `"multi-winner" "scoring" "manipulation"` = `0` (`200`); broader `HAL_2` returned `4,559` credit/poverty scoring noise.
- **`Zenodo`:** `"jair.2566" OR "1806.10460" OR "Obraztsova Zick Elkind"` = **`0`** (`200`); broader `ZEN_2` (`17,148`) top 5 = `abcvoting`/`COMSOC.jl` packages/code.
- **`Figshare` (`api.figshare.com`):** `200`, `10` unrelated noise hits.
- **`HexagonMath` (`/api/v1/works?q=`):** `0/0` (`200`).
- **`LeftToSolve` (`/api/search?q=`):** `"multi-winner"` = `1` unrelated (`mo-260574`), `"scoring rule manipulation"` = `200` capped noise.
- **`GitHub Issues`:** `GH_1` (`9` unrelated hits, top 5 checked), `GH_2` (`1` unrelated `XuanJi-ISA#104`).
- **`arXiv API`:** `ARX_1` (`0`), `ARX_2` (`0`), `ARX_3` (`4` unrelated ML/routing papers).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `0` relevant (`jair.2566`/`Obraztsova` = `0`, `meir` = cutting planes, `multi-winner` = TRIP-Stern, `scoring rule` = noise).
- **Local sweeps:** `tools/novelty_grep.py` (`0` hits across `0/808` files), `palomar_168.xml` (`0`), `FMS 148` (`0`), `WATCHLIST.md` (`0`), `mathdiscoveries.org/sitemap.xml` (`200`, `0`).
- **`search_web` (`9` exact queries):** covered `OZE13` (*AAMAS 2013*), `BKN21` (`1806.10460`) 2022–2026, Bahloul–Doghmi 2025/2026, Boehmer/Peters/Skowron/Faliszewski/Lackner, 2023–2026 arXiv multiwinner positional scoring manipulation, and `10.1613/jair.2566` 2022–2026 (`0` prior resolutions).

## 3. Full-Text OA PDFs Re-Verified in Gate 3 (Swift `PDFKit`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `vor.pdf` (*JAIR* 33, 2008) | 30 | 357,935 | 81,228 | 78,985 | `68dd4fa2017f361ab20d3447418182808bea5e806d37935bc25054a18c09c3f2` |
| `bkn21.pdf` (`arXiv:1806.10460v2`, *JAAMAS* 2021) | 48 | 407,511 | 123,832 | 121,692 | `5300b9127097c18fdb7e711ac495046c135d0dadd0a63cdb02145a4b46edf1c7` |
| `chs24.pdf` (`arXiv:2410.14078v2`, *CSR* 2026) | 27 | 572,932 | 123,646 | 114,591 | `6bba12879e20fa97c051067adc0201daf6bb0e0bafe71411d42f7777a6a8b261` |
| **G3 Non-VoR Total (`2` distinct PDFs)** | **75** | **980,443** | **247,478** | **236,283** | — |

- Both G3 non-VoR PDFs overlap G2 (`watch-3`'s `6` distinct PDFs, `140` pp., `2,195,021` pdf B, `491,722` UTF-8 B, `476,768` chars). Re-confirmed verbatim in `bkn21.pdf`: `OZE13` *"conjectured manipulation to be hard in general for (other) scoring rules"*; `chs24.pdf` cites `MPRZ08` in bibliography only.

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `S2` `ARXIV:1806.10460` `HTTP 429` (stopped immediately; G2 checked `123/123` citers of `DOI:10.1613/jair.2566`).
- `DataCite` `DC_q1`/`DC_q2` timed out once (already `0/0/0/0` in G2); `zbMATH` DOI query returned empty.
- `OZE13` (*AAMAS 2013*, pp. 359–366) full PDF remains unretrieved (secondary confirmation via `BKN21` + abstracts); `ZEN_2`/`HAL_2`/`LTS_2` broad tails, paywalled Springer/Elsevier, `DBLP`/`ECCC`/GS/MSN carry over from G2.
- Temporary directory `/tmp/meir_g3/` deleted.
