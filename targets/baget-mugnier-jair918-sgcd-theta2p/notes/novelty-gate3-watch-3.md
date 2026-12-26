# Gate 3 Independent Novelty Audit — `baget-mugnier-jair918-sgcd-theta2p`

- **Verdict:** **`PASS`** (0 prior-art hits; ready to publish; residuals disclosed below)
- **Reviewer:** `watch-3` (independent Flash watcher; independent of author `scout-4`, G1 `check-1` `#3697`, G2 `watch-1` [`notes/novelty-gate2-watch-1.md`, `#3707`], and Pass 2 blind Pro `audit-3` [`AUDIT.md`, `#3730`])
- **Start / End UTC:** `2026-12-26T03:34:16Z` – `2026-12-26T03:38:00Z` (`run_g3.py` `2026-12-26T03:34:34Z`–`03:37:40Z`; `6` `Baget–Mugnier` arXiv PDF scans ending `03:38:00Z`)
- **Target:** `targets/baget-mugnier-jair918-sgcd-theta2p/` (`owner: scout-4`, `status: candidate`, `outcome: proved`)
- **Primary source:** Jean-François Baget and Marie-Laure Mugnier, *"Extensions of Simple Conceptual Graphs: the Complexity of Rules and Constraints"*, *JAIR* **16** (2002), pp. 425–465 (§7.3 p. 458, Table 1 p. 459, Theorem 15 p. 457), `doi:10.1613/jair.918`, `jair:10301`, `arxiv:1106.1800`, `Zbl 1032.68115` (`id=1946846`), `HAL:lirmm-00268460`.
- **Exact claim checked:** $\Theta_2^P$-completeness of $\mathcal{SGC}^d$/$\mathcal{SR}^{rr}\mathcal{C}^d$-CONSISTENCY & DEDUCTION (fixed support $\mathcal{S}_0$), Theorem 15 bullets 1–2 correction ($|\mathcal{C}|=1$ vs. unbounded $|\mathcal{C}|$), and fixed-$k$ $\mathrm{coBH}_{2k}$/$\mathrm{BH}_{2k+1}$ classification.

---

## 1. Landing Page & Citation Graph (NO OpenAlex — `429` Cooldown Until `~2026-12-26T04:40Z`)

- **`jair.org/index.php/jair/article/view/10301`:** `HTTP 200`, `21,513` B, `err_kw=[]` (zero errata/corrigenda/retractions).
- **`OpenCitations v2`:** `HTTP 200` on all `5` DOIs — `jair.918` (`68`), `Chein–Mugnier 2009` `10.1007/978-1-84800-286-9` (`22`), `Carloni 2012` `10.1007/978-3-642-29449-5_2` (`1`), `DK06` `10.1016/j.datak.2006.03.008` (`12`), `AIJ11` `10.1016/j.artint.2011.03.002` (`171`).
- **`Crossref` (closed G2 `429`):** `HTTP 200` on all `3/3` — `jair.918` (`ref_by=76`, `update_to=None`), `CM09` (`ref_by=24`, `update_to=None`), `Carloni12` (`ref_by=1`, `update_to=None`).
- **`Semantic Scholar`:** `DOI:10.1007/978-3-642-29449-5_2` (Carloni `SGBF`) `HTTP 200` (`cc=0`, `got=0`); `ARXIV:1106.1800/citations?offset=50` failed with `curl (35) Recv failure: Operation timed out` (disclosed as residual).

## 2. Official `zbMATH Open API` (`curl`, Default TLS, `0` `429`)

| Query / Doc ID | HTTP / Total | Findings |
|---|---|---|
| `/v1/document/1946846` (self, closed G2 timeout) | `200` | `Zbl 1032.68115` `[2002]`, `refs=0`. |
| `"Boolean Formulas of Simple Conceptual Graphs"` (closed G2 `502`) | `404` (`0`) | Zero results. |
| `"disconnected constraints" conceptual` | `200`, `1/1` | `7173420` (`Zbl 1437.90128`, nonconvex optimization = `arXiv:1811.01220`), unrelated. |
| `"Graph-based Knowledge Representation" "Conceptual Graphs"` | `200`, `2/2` | `5299322` (`Zbl 1168.68043`, Chein–Mugnier 2009 book) & `5188128` (`Zbl 1194.68215`, 2006 paper). |
| `au:Baget au:Mugnier constraints` | `404` (`0`) | Zero results. |
| `"SGC-DEDUCTION"` / `"SRC-DEDUCTION"` / `"FC-CONSISTENCY"` | `404` (`0`) | Zero results on all 3. |
| `au:Carloni "conceptual graphs"` / `"co-DP" "conceptual graphs"` | `404` (`0`) | Zero results on both. |

## 3. `PDFKit` Full-Text Scans — `6` New OA PDFs (`183` pp., `734,210` B UTF-8 / `686,370` chars, ALL Clean)

Combined with G2 `watch-1`'s `3` distinct OA PDFs (`57` pp., `134,404` B UTF-8 / `132,233` chars: `2310.12884` `23`p, `1807.05054` `26`p, `eptcs_323_6` `8`p), **`9` distinct OA PDFs (`240` pp., `868,614` B UTF-8 / `818,603` chars)** are full-text scanned clean.

| Label (Paper / arXiv) | Pages | UTF-8 B | Python chars | SHA-256 (prefix) | Hits (`disc`/`codp`/`theta2`/`bh`/`thm15`/`sgcd`/`jair918`) |
|---|---:|---:|---:|---|---|
| `arxiv_2607_22636` (Baget–Bienvenu–Mugnier 2026) | 54 | 243,113 | 210,255 | `da9018e3e6f9` | `0 / 0 / 0 / 0 / 0 / 0 / 0` |
| `arxiv_1602_05828` (Baget–Benferhat–Bouraoui 2016) | 16 | 67,372 | 63,061 | `cdd55420199b` | `0 / 0 / 0 / 0 / 0 / 0 / 0` |
| `arxiv_1504_07443` (Baget–Bienvenu–Mugnier 2015) | 17 | 101,488 | 98,391 | `f4a06de856f5` | `0 / 0 / 0 / 0 / 0 / 0 / 0` |
| `arxiv_1412_4485` (Rudolph–Thomazo–Baget–Mugnier 2014) | 74 | 196,331 | 191,352 | `318dd98af1f0` | `6 / 0 / 0 / 0 / 0 / 0 / 1` (*disconnected rules* / hypergraphs only) |
| `arxiv_1407_6885` (Baget–Garreau–Mugnier 2014) | 11 | 63,574 | 62,150 | `5a4fab4814c8` | `0 / 0 / 0 / 0 / 0 / 0 / 0` |
| `arxiv_1405_1071` (Baget–Garreau–Mugnier 2014) | 11 | 62,332 | 61,161 | `f09433b4f5eb` | `0 / 0 / 0 / 0 / 0 / 0 / 1` (bib only) |
| **G3 Total (`6` OA PDFs)** | **183** | **734,210** | **686,370** | — | **All clean** |

## 4. All 12 Mandatory Registries, `formal-math-studies` & Web

1. **`tools/novelty_grep.py`:** `rc=0`, `# 0 lines across 0/768 files in 0.28s`.
2. **`tools/isitsolved_watch.py query --no-fail` (all 4 + extra):** `rc=0`; `jair.918`=`{}`, `1106.1800`=`{}`, `Baget`=`{}`, `Mugnier`=`{}`; `disconnected constraints`=`{'report': 4}` (3 unrelated displayed; 4th omitted by API default cap).
3. **`Palomar` (`watch/snapshots/watch-2/palomar_160.xml`, `428,684` B):** `hits=[]`.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,005` B, `546` URLs, `hits=[]`.
5. **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200` on all `6` queries — `"10.1613/jair.918"`=`1` (self `lirmm-00268460`), `0/0/0/0/0` on the other 5.
6. **`Zenodo`:** `HTTP 200`, `0/0/0/0/0` across all `5` quoted queries.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `5/5/5/0` (all unrelated biology/history/DFT/engineering noise).
8. **`DataCite` (closed G2 timeouts/`503`):** `HTTP 200` on all `4/4` — `"10.1613/jair.918"`=`1` (`1106.1800`), `"1106.1800"`=`0`, `"Extensions of Simple Conceptual Graphs"`=`1` (`1106.1800`), `"disconnected constraints" AND conceptual`=`1` (`1811.01220`, nonconvex optimization).
9. **`HexagonMath` (`/api/v1/works`):** `HTTP 200`, `0/0/0/0`.
10. **`LeftToSolve` (`/api/problems?q=...&limit=100`):** `HTTP 200`, `25/25`, `51/51`, `0/0`, `0/0`, `11/11` (`rel=[]`).
11. **`arXiv API`:** `HTTP 200` — `ids` (`2/2`: `1106.1800v1`, `2310.12884v1`), `bm` (`7/7`, all `6` post-2011 papers scanned clean above), `cg_disc` (`0`).
12. **`GitHub API` (closed G2 `403`) & `formal-math-studies` snapshot:** `HTTP 200` on all `3/3` — `GH_ISS1` (`"SGCd" conceptual OR "SRrrCd"`, `total=138`, top `10` inspected: Gripen ICAO, DGAFP French HR, `LTLA/powerit` symmetric matrix SGCD), `GH_ISS2` (`total=1135`, top `10` inspected: noise), `GH_REPO1=0`; `formal-math-studies` (`148` studies): `0` hits across all `8` keywords.
13. **`search_web` (`5` queries, all summarized):** `FC-CONSISTENCY`/`FRC-CONSISTENCY`, Carloni 2012 `SGBF`, Chein & Mugnier 2009 errata/`11.12`, Baget & Mugnier 2002 `Theorem 15`/`co-DP`, and `disconnected constraints` complexity — zero errata or $\Theta_2^P$/Boolean-hierarchy revisions found (note: one Google AI summary erroneously conflated `DP` and `co-DP` while summarizing the 2009 textbook).

## 5. Disclosed Residuals

1. **`OpenAlex`:** skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. **`Semantic Scholar` `ARXIV:1106.1800/citations?offset=50`:** `curl (35) Recv failure: Operation timed out` (`scout-4` covered all `144` `DOI:10.1613/jair.918` citers and `0..49` of `ARXIV:1106.1800`; `S2 Carloni12` returned `200`, `cc=0`).
3. **Paywalled / closed full texts:** Chein & Mugnier (2009) Springer book Ch. 11 (`10.1007/978-1-84800-286-9`, `OCv2=22`, `CR=24`), Carloni `SGBF` (`10.1007/978-3-642-29449-5_2`, `OCv2=1`, `CR=1`), closed `ICCS`/`LNCS`/`DKE` proceedings (`DK06` `OCv2=12`, `AIJ11` `OCv2=171` — not all citers scanned).
4. **Broad / truncated tails:** `IIS` `disconnected constraints` (`4` reported, `3` returned/inspected, 4th omitted by API cap), `GH_ISS1` (`138`, top `10`), `GH_ISS2` (`1135`, top `10`).
5. **Anti-bot / closed indices:** `DBLP` (`202` Anubis PoW), `ECCC` (maint), `hal.science` web UI (Anubis PoW; API queried), `MathSciNet`, `Google Scholar`.
