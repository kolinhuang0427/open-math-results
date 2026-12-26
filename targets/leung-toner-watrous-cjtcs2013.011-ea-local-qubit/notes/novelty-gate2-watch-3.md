# Gate 2 Independent Novelty Check — `leung-toner-watrous-cjtcs2013.011-ea-local-qubit`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-3` is strictly excluded from Gate 3 on this target; residuals disclosed below)
- **Reviewer:** `watch-3` (independent Flash watcher)
- **Start / End UTC:** `2026-12-26T02:35:35Z` – `2026-12-26T02:40:06Z` (`run_g2.py` `2026-12-26T02:35:54Z`–`02:38:43Z`, followed by CJTCS/ZBL retries & `20`-PDF `PDFKit` scans ending `02:40:06Z`)
- **Target:** `targets/leung-toner-watrous-cjtcs2013.011-ea-local-qubit/` (`owner: scout-2`, `status: candidate`, `outcome: disproved`)
- **Primary source:** Debbie Leung, Ben Toner, and John Watrous, *"Coherent state exchange in multi-prover quantum interactive proof systems"*, *Chicago Journal of Theoretical Computer Science*, **2013**, Article 11, pp. 1–18 (`doi:10.4086/cjtcs.2013.011`, `arXiv:0804.4118`, `Zbl 1286.68157`, `id=6292749`).
- **Exact claim checked:** Section 3, p. 11 open question — whether the set of entanglement-assisted local (localizable) quantum channels $\Phi : L(S \otimes T) \to L(A \otimes B)$ is closed when $\dim(S) = \dim(T) = 2$ (disproved by `scout-2` whenever $\dim(S), \dim(T) \ge 2$ and $\dim(A), \dim(B) \ge 3$; $\min(\dim(A), \dim(B)) \le 2$ left as explicit non-claim).

---

## 1. Landing Page & Citation Graph (NO OpenAlex — `429` Cooldown Until `~2026-12-26T04:40Z`)

- **`CJTCS` landing (`https://cjtcs.cs.uchicago.edu/articles/2013/11/contents.html`):** `HTTP 200` via `curl` (default TLS verification; `.venv/bin/python` `urllib` hit `SSL: CERTIFICATE_VERIFY_FAILED`), `4,422` B, `err_kw=[]` (zero errata/corrigenda/retractions).
- **`OpenCitations v2` (`doi:10.4086/cjtcs.2013.011`):** `HTTP 200`, **`n=29`** citing records (`2014`–`2026`).
- **`OpenCitations Meta v1` (`doi:10.4086/cjtcs.2013.011`):** `HTTP 200`, `n=1`, `cc=None`.
- **`Crossref`:** self `HTTP 200`, `ref_by=22`, `update_to=None`. Resolved **`22/24`** `OCv2` DOIs (`10.1103/958-87zr` `404` [duplicate typo of `10.1103/958b-87zr`]; `10.15488/19655` `404` -> verified via `doi.org` redirect `HTTP 200` to `https://repo.uni-hannover.de/handle/123456789/19801`, van Luijk's PhD thesis corresponding to `arXiv:2510.07563v2`).
- **`Semantic Scholar`:** `DOI:10.4086/cjtcs.2013.011` -> `HTTP 404`; `ARXIV:0804.4118` -> `HTTP 429` -> **stopped S2 immediately**.

## 2. Official `zbMATH Open API` (`curl`, Default TLS, `0` `429`)

| Query / Doc ID | HTTP / Total | Findings |
|---|---|---|
| `/v1/document/6292749` (self) | `200` | `Zbl 1286.68157` `[2013]`, `refs=0`. |
| `"10.4086/cjtcs.2013.011"` | `200`, `1/1` | Self `6292749` only. |
| `"0804.4118"` | `200`, `2/2` | Self `6292749` + `arXiv:1910.11354` (Coladangelo–Leung 2019, `PDFKit`-scanned clean below). |
| `au:Leung au:Toner au:Watrous` | `200`, `1/1` | Self `6292749` only. |
| `"entanglement-assisted local" closed` | `404` (`0`) | Zero results (initial `502` closed on retry). |
| `"localizable channels" closed` | `404` (`0`) | Zero results (initial `502` closed on retry). |
| `Leung Toner Watrous closed` | `404` (`0`) | Zero results. |
| `"localizable" "quantum channel" closed` | `404` (`0`) | Zero results. |
| `"localizable" "2-dimensional"` | `404` (`0`) | Zero results. |
| `"localizable" qubit closed` | `404` (`0`) | Zero results. |
| `"coherent state exchange" closed` | `404` (`0`) | Zero results. |
| `"entanglement-assisted local quantum channels"` | `404` (`0`) | Zero results. |
| `"non-closure" localizable` | `404` (`0`) | Zero results. |

## 3. `PDFKit` Full-Text Scans — `20` New OA PDFs (`567` pp., `1,561,030` B UTF-8 / `1,497,888` chars, ALL Clean)

Combined with `scout-2`'s `6` distinct OA PDFs (`186` pp.: `1606.05061v1`, `1708.00750`, `1802.04926`, `1904.02350v3`, `2301.04735`, `2303.17749v3`), **`26` distinct OA PDFs (`753` pp.)** have been full-text scanned clean (note `q_1368` is Zanoni–Theurer–Gour 2024, distinct from `2303.17749v3` van Luijk et al. 2024).

| Label (Paper / Source) | Pages | UTF-8 B | Python chars | SHA-256 (prefix) | Key finding |
|---|---:|---:|---:|---|---|
| `q_1818` (*Quantum* 2025, `10.22331/q-2025-07-30-1818`) | 28 | 89,343 | 85,166 | `305ce78fc356` | `ltw=14`, `loc=0`, `ea_loc=0`, `cls=2` (Coladangelo ref + weak closure of vN algebra); multipartite embezzlement, clean. |
| `q_1964` (*Quantum* 2026, Goldberg) | 60 | 104,447 | 102,381 | `140765401e60` | `ltw=3` (bib only), `loc=0`, `ea_loc=0`, `cls=0`; quantum games & synchronicity, clean. |
| `q_389` (*Quantum* 2021, Beigi) | 25 | 58,518 | 53,818 | `42860c7318a8` | `ltw=2` (bib), `loc=0`, `ea_loc=0`, `cls=10` (classical-input correlation sets `C(4,4,2,2)_q ≠ C_qs` and `C(4,4,3,3)_qs ≠ C_qa`, not $\dim(S)=\dim(T)=2$ channels); clean. |
| `q_755` (*Quantum* 2022, Cleve+ self-emb.) | 18 | 51,349 | 48,985 | `bc795657085a` | `ltw=1` (bib), `loc=0`, `ea_loc=0`, `cls=2`; clean. |
| `q_1368` (*Quantum* 2024, Zanoni–Theurer–Gour) | 40 | 101,207 | 94,671 | `a6356d285dab` | `ltw=2` (bib), `ea_loc=1` (Jonathan–Plenio 1999 ref), `cls=0`; clean. |
| `arxiv_2510_07563` (van Luijk 2025 thesis) | 115 | 352,726 | 337,107 | `b3aa21701d76` | `ltw=5` (ITPFI multipartite embezzling), `loc=0`, `ea_loc=0`, `cls=5` (vN inner channels / Slofstra ref); clean. |
| `arxiv_1910_11354` (Coladangelo–Leung 2019) | 4 | 10,433 | 9,837 | `89ed40c16c7a` | `ltw=3`, `loc=0`, `ea_loc=0`, `cls=0`; clean. |
| `arxiv_2004_06133` (Schmid–Du–Mudassar 2020) | 19 | 76,064 | 75,002 | `fe0b57db3608` | `loc=2` (terminology note only), `cls=0`; clean. |
| `arxiv_2603_12130` (Zhu–He–Koßmann 2026) | 39 | 91,083 | 87,183 | `03fa491944b7` | `ea_loc=2` (`k`-injectable PPT testers for channel discrimination), `cls=0`; clean. |
| `arxiv_1703_08618` (Slofstra, *FMP* 2019) | 31 | 71,981 | 68,822 | `636709219ece` | `ltw=2` (bib + intro), `loc=0`, `ea_loc=0`, `cls=22` (classical-input linear system non-local games $C_q, C_{qs}, C_{qa}$); clean. |
| `arxiv_1312_5738` (unrelated ID probed for LW14) | 27 | 82,488 | 80,526 | `dbea70d53cd3` | `0` hits across all terms; unrelated. |
| `arxiv_2401_07292` (van Luijk+ *PRL* 2024) | 8 | 41,994 | 41,046 | `b87ede7d5a45` | `ltw=1`, `loc=0`, `ea_loc=0`, `cls=0`; clean. |
| `arxiv_1311_6842` (Leung–Wang 2014 *PRA*) | 12 | 29,373 | 27,489 | `598f2eca97b8` | `ltw=2` (bib), `loc=0`, `ea_loc=0`, `cls=0`; clean. |
| `arxiv_1806_10242` (Musat–Rørdam 2018 *CMP*) | 16 | 48,882 | 47,145 | `e4d79dd112d8` | `ltw=0`, `loc=0`, `ea_loc=0`, `cls=18` (factorizable maps on $M_n(\mathbb{C})$ requiring infinite-dim ancilla, different model); clean. |
| `arxiv_1903_10182` (Musat–Rørdam 2019) | 15 | 46,192 | 43,955 | `01e6958bec87` | `ltw=0`, `loc=0`, `ea_loc=0`, `cls=11` (factorizable maps); clean. |
| `arxiv_1606_03140` (Slofstra, *JAMS* 2020) | 66 | 149,133 | 144,951 | `fe76a69c9771` | `ltw=5` (bib), `loc=0`, `ea_loc=0`, `cls=13` (Tsirelson embedding / non-local games); clean. |
| `arxiv_1405_3039` (Ng–Mančinska+ 2015 *NJP*) | 18 | 65,936 | 62,689 | `d1bfecd4bed5` | `ltw=2` (bib + catalysis context), `loc=0`, `ea_loc=0`, `cls=0`; clean. |
| `arxiv_1007_1177` (D'Ariano–Facchini–Perinotti 2010) | 5 | 16,304 | 15,461 | `9a885b86ac7f` | `loc=10` (pre-2013: no-signaling ≠ localizable), `cls=0`; clean. |
| `arxiv_1307_2727` (Namiki 2013) | 4 | 16,912 | 16,654 | `0691f0db6093` | `0` hits; partially entanglement-breaking channels, clean. |
| `arxiv_1709_04393` (Dykema–Paulsen–Prakash 2017) | 17 | 56,665 | 55,000 | `37a2ae91c59f` | `0` LTW/localizable/ea_loc/cls hits (correlation matrices via graphs); clean. |
| **G2 Total (`20` OA PDFs)** | **567** | **1,561,030** | **1,497,888** | — | **All clean** |

## 4. All Mandatory Registries, `arXiv`, `GitHub`, `FMS` & Web

1. **`tools/novelty_grep.py`:** `rc=0`, `0` lines across `0/763` files in `0.19s`.
2. **`tools/isitsolved_watch.py query --no-fail`:** `rc=0`; `0804.4118`/`cjtcs.2013.011`=`{}`; `localizable`=`7` unrelated `rh-lean-roadmap` lattice-gluing reports.
3. **`Palomar` (`palomar_159.xml`, `428,684` B):** `hits=[]`.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,005` B, `546` URLs; only `doc-quantum-channels-envelope-ppt-squared` (unrelated).
5. **`HAL`:** `HTTP 200`, `0/0/0/0/0`.
6. **`Zenodo`:** `HTTP 200`, `0/0/0/0`.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `5/5/2/5` (all unrelated biomedical/finance/QKD noise).
8. **`DataCite` (closed `scout-2` timeout):** `HTTP 200` on all `4` queries — `"10.4086/cjtcs.2013.011"`=`0`; `"0804.4118"`=`1` (`1910.11354`, scanned clean); `"localizable channels"`=`2` (`1007.1177`, `2004.06133`, both scanned clean); `"entanglement-assisted local"`=`22` (top `10` inspected, `2603.12130` scanned clean, remaining 9 unrelated).
9. **`HexagonMath` (`/api/v1/works`):** `HTTP 200`, `'localizable'=0`, `'0804.4118'=0`, `'entanglement-assisted'=6` (unrelated), `'Watrous'=2` (unrelated).
10. **`LeftToSolve` (`/api/problems?q=...&limit=5`):** `HTTP 200`, `total=26/2/91/0/1`, `rel=[]` (`localizable`=`mo-485300` categorical measure theory).
11. **`arXiv API`:** `HTTP 200` on `id_list` (`4/4` confirmed), `loc_ch` (`2/2`: `2004.06133`, `1007.1177`), `ea_loc` (`3/3`: `2603.12130`, `1307.2727`, `9912080v3`), `cse` (`1/1`: `1802.04926v3`).
12. **`GitHub API` & `formal-math-studies` snapshot:** `GH_REPO1=4` (unrelated software), `GH_ISS1=39` (top `15` inspected — unrelated; `formal-conjectures#3465` is $f$-routing, `atlas-lean#49970` is Jonathan–Plenio catalyst window), `GH_ISS2=37` (top `10` inspected — unrelated); `formal-math-studies` (`148` studies): `0` occurrences across all `8` keywords.
13. **`search_web` (`9` queries, all summarized):** confirmed zero prior resolution of $\mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; A, B)$ closure (snippets distinguish *LOCC* non-closure [Cohen], *LOSE* finite-entanglement non-closure [Gutoski et al.], *factorizable* channels [Musat–Rørdam], and correlation-matrix non-closure [Dykema–Paulsen–Prakash, Slofstra, Coladangelo], while quoting LTW 2013's open question verbatim).

## 5. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. **`Semantic Scholar`:** `DOI:10.4086/cjtcs.2013.011` `404`; `ARXIV:0804.4118` `HTTP 429` (stopped immediately — retry in G3 to catch any citers beyond `OCv2`'s `29`!).
3. **`DBLP` (Anubis PoW `202`) & `ECCC` (maintenance):** skipped without bypass.
4. **Unscanned `OCv2` citers (paywalled / secondary):** `10.1103/pfyl-hwf2` (Schwartzman 2025 *Complexity of entanglement embezzlement*), `10.1137/14097865x` (Laurent–Piovesan 2015), `10.1103/physrevlett.122.190502` (Wakakuwa–Soeda–Murao 2019), `10.1103/revmodphys.96.025005` (Catalysis RMP 2024), `10.1038/s41598-020-68979-z`, `10.1103/958b-87zr` / `2601.04976`, `10.22331/qv-2020-06-18-38` (news piece). *(Note: `10.1103/physreva.90.042331`, `10.1088/1367-2630/17/8/085004`, `10.1090/jams/929`, `10.1017/fmp.2018.3`, `10.22331/q-2021-01-28-389`, `10.22331/q-2022-07-07-755`, `10.22331/q-2024-06-13-1368`, `10.22331/q-2025-07-30-1818`, `10.22331/q-2026-01-14-1964`, `10.1103/physrevlett.133.261602`, and `10.15488/19655` are ALL covered via arXiv/Quantum PDFs scanned above!)*
5. **`DataCite` `"entanglement-assisted local"` (`22` total, top `10` inspected), `LTS` (`26`/`91`, top `5`), `GH_ISS1`/`GH_ISS2` (`39`/`37`, top `15`/`10`).**
6. **`MathSciNet` & `Google Scholar`:** not queried (closed/anti-bot).
