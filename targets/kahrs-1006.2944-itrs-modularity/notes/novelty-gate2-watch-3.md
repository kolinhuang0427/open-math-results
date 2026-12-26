# Gate 2 Independent Novelty Check — `kahrs-1006.2944-itrs-modularity`

- **Verdict:** **`CLEAR`** (`0` prior-art hits; **Gate 3 exclusion:** `watch-3` is strictly excluded from Gate 3 on this target; residuals disclosed below)
- **Reviewer:** `watch-3` (independent Flash watcher)
- **Start / End UTC:** `2026-12-26T04:36:53Z` – `2026-12-26T04:41:43Z` (`run_g2.py` `2026-12-26T04:37:11Z`–`04:40:25Z`; `OpenAlex` / `ZBL` / `9`-PDF `PDFKit` follow-ups ending `04:41:43Z`)
- **Target:** `targets/kahrs-1006.2944-itrs-modularity/` (`outcome: proved`, `#3785` / `#3791`)
- **Primary source:** Stefan Michael Kahrs, *"Modularity of Convergence and Strong Convergence in Infinitary Rewriting"*, *LMCS* **6**(3:18):1–27 (2010), §11 p. 26 Open Question 2 (`doi:10.2168/LMCS-6(3:18)2010`, `arXiv:1006.2944`, `Zbl 1214.68187` `id=5789405`, `https://lmcs.episciences.org/878`; *RTA 2009* precursor `10.1007/978-3-642-02348-4_13`, `W1501324300`).
- **Exact claim checked:** Whether there exist $\omega$-convergent iTRSs that are not finitely linear and whose disjoint union fails to be $\omega$-convergent (`YES` via explicit non-collapsing finite-signature counterexamples `(R, S)` and `(R, S')` under $d_\infty$).

---

## 1. VoR Verification & Citation Graph (**`OpenAlex` Back Online at `04:40:24Z`!**)

- **`lmcs.episciences.org/878`:** `HTTP 200`, `54,438` B, `err_kw=[]` (zero errata/corrigenda/retractions).
- **VoR PDF (`https://lmcs.episciences.org/878/pdf`):** `HTTP 200`, `325,746` B, `27` pp., SHA-256 `fd7c8c0f35604e3b9c6c960ef33233c06af17760f2c784abf9134da2c2b2600f`; Open Question 2 verified verbatim via `PDFKit` (`88,466` B UTF-8 / `86,007` chars). Zero paywalled journal extension.
- **`OpenAlex` (recovered after `~04:40Z` reset, `0` `429`!):**
  - `doi:10.2168/LMCS-6(3:18)2010` (`W2117407733`, alias `W3102368253`): `cc=1` — Kahrs 2013 (`10.1007/s00236-012-0174-y`, `W2092528182`, `kar.kent.ac.uk/33337/`, `is_oa=False`).
  - `cites:W2092528182` (Kahrs 2013): `7/7` retrieved (`4` OA PDFs scanned clean below + `repository.ubn.ru.nl` thesis + `ir.cwi.nl/pub/23822` scanned clean + `23823C`).
  - `RTA 2010` (`10.4230/LIPIcs.RTA.2010.161`, `W1566432966`): `cc=6`, `cites` returned `5/5` (`j.tcs.2012.08.018`, `RTA.2015.143`, `RTA.2012.209`, `Kahrs 2013`, `cwi_23822`).
  - *RTA 2009* precursor (`10.1007/978-3-642-02348-4_13`, `W1501324300`): `cites` returned `4/4` (`Kahrs 2013`, `RTA.2010.311`, `RTA.2010.161`, `LMCS 2010`).
  - `Ketema–Simonsen 2019` (`W2981592591`, `10.3233/FI-2019-1866`, `Zbl 1436.68156`): abstract retrieved directly — defines *computable infinitary rewriting* for *strongly convergent* reductions, distinct from $\omega$-convergence modularity.
  - `OA` `title` search (`count=137`, top `5` inspected): all `5` verified (`LMCS 2010`, `RTA 2009`, `RTA.2010.311`, `MSCS 2018` term graph rewriting, `RTA.2010.161`).
- **`OpenCitations v2`:** `LMCS-6(3:18)2010`=`1` (`Kahrs 2013`), `arXiv.1006.2944`=`0`, `RTA 2009`=`2`.
- **`OpenCitations Meta v1`:** `LMCS-6(3:18)2010` `HTTP 200` (`681` B).
- **`Crossref`:** `LMCS-6(3:18)2010` `HTTP 200` (`ref_by=1`, `update_to=None`).
- **`Semantic Scholar`:** `DOI:10.2168/LMCS-6(3:18)2010` returned **`HTTP 429` -> stopped S2 immediately**.

## 2. Official `zbMATH Open API` (`curl`, Default TLS, `0` `429`)

| Query / Doc ID | HTTP / Total | Findings |
|---|---|---|
| `/v1/document/5789405` (self) | `200` | `Zbl 1214.68187` `[2010]`, links `doi:10.2168/LMCS-6(3:18)2010` & `arXiv:1006.2944`. |
| `/v1/document/7155166` (KS19) | `200` | `Zbl 1436.68156` `[2019]`, *Fundam. Inform.* 170(4):339–365 (`10.3233/FI-2019-1866`). |
| `"1006.2944"` / `"LMCS-6(3:18)2010"` | `200`, `1/1` each | Self `5789405` only. |
| `"omega-convergent"` (retry) | `200`, `7/7` | All `7` unrelated analysis/metric-space/Collatz records. |
| `"finitely linear" infinitary` (retry) | `404` (`0`) | Zero results. |
| `Ketema Simonsen infinitary` | `200`, `12` (`10` shown) | Only ICRS/computable infinitary rewriting (2004–2019), zero modularity of $\omega$-convergence. |
| `au:Kahrs modularity` / `au:Kahrs infinitary` / `au:Ketema au:Simonsen infinitary` / `au:Endrullis modularity infinitary` | `404` (`0`) | Zero results on all 4. |

## 3. `PDFKit` Full-Text Scans — `9` Non-VoR OA PDFs (`6` Distinct Works, `210` pp., `621,230` B UTF-8 / `589,709` chars, ALL Clean)

| File (Paper / Source) | Pages | UTF-8 B | Python chars | SHA-256 (prefix) | Hits (`kahrs`/`fin_lin`/`omega_conv`/`disj`/`mod`/`1006`) |
|---|---:|---:|---:|---|---|
| `lipics_rta_2010_161` (Kahrs, *RTA 2010*) | 16 | 46,453 | 45,112 | `19fb5ccf960e` | `0 / 0 / 0 / 0 / 1 / 0` |
| `rta_2010_311` (Simonsen/Bahr, *RTA 2010*) | 14 | 46,484 | 45,286 | `30051f39912a` | `4 / 0 / 3 / 0 / 2 / 0` (cites RTA09; weak vs strong conv.) |
| `rta_2012_209` (*RTA 2012*, Compression) | 16 | 53,541 | 51,340 | `ca79de2bece5` | `1 / 0 / 0 / 0 / 0 / 0` |
| `rta_2015_143` (*RTA 2015*, Coinductive Framework) | 17 | 54,549 | 51,535 | `a8d3ab71bd56` | `3 / 0 / 0 / 0 / 0 / 0` |
| `arxiv_1306_6224` (Endrullis–Polonsky 2013) | 17 | 46,758 | 44,061 | `e52b4688d64e` | `1 / 0 / 0 / 0 / 0 / 0` |
| `arxiv_1505_01128` (Endrullis–Polonsky 2015) | 19 | 58,781 | 55,321 | `d23900d0acf6` | `2 / 0 / 0 / 0 / 0 / 0` |
| `cwi_23822` (CWI report 2015) | 15 | 47,928 | 45,074 | `ff4e60007538` | `3 / 0 / 0 / 0 / 0 / 0` |
| `lmcs_4195` (*LMCS* 14(1:3)2018) | 44 | 122,808 | 115,734 | `8dd347ef88b1` | `2 / 0 / 0 / 1 / 0 / 0` (ordinal disjoint union) |
| `mscs_2018_tgrs` (*MSCS* 2018, Term Graph Rewriting) | 52 | 143,928 | 136,246 | `ba0bbd89f000` | `0 / 0 / 2 / 0 / 0 / 0` (graph truncation) |
| **G2 Total (`9` OA PDFs, `6` distinct works)** | **210** | **621,230** | **589,709** | — | **All clean** |

*(Plus VoR `lmcs_878.pdf`: `27` pp., `325,746` B, SHA-256 `fd7c8c0f35604e3b9c6c960ef33233c06af17760f2c784abf9134da2c2b2600f`, `88,466` B UTF-8 / `86,007` chars.)*

## 4. All 12 Mandatory Registries, `formal-math-studies` & Web

1. **`tools/novelty_grep.py`:** `rc=0`, `# 0 lines across 0/773 files in 0.19s`.
2. **`tools/isitsolved_watch.py query --no-fail`:** `rc=0`; `1006.2944`/`Kahrs`/`infinitary rewriting` = `{}`; `omega-convergent` = unrelated (`open:1, outclaim:2, report:27`).
3. **`Palomar` (`watch/snapshots/watch-2/palomar_161.xml`, `428,684` B):** `hits=[]`.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,005` B, `546` URLs; `2` unrelated blueprints/results (`monte-carlo`, `unimodular-traffic-budgets`).
5. **`HAL`:** `HTTP 200`, `0/0/0/0/0`.
6. **`Zenodo`:** `HTTP 200`, `0/0/0/0/0`.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `5/5/0/0` (unrelated noise).
8. **`DataCite`:** `HTTP 200` on all `4/4` — `"1006.2944"`=`0`, `"LMCS-6(3:18)2010"`=`0`, `Kahrs AND "infinitary"`=`2` (self + `RTA.2010.161`, scanned clean), `"infinitary rewriting" AND modularity`=`1` (self).
9. **`HexagonMath` (`/api/v1/works`):** `HTTP 200`, `0/0/0/0/0`.
10. **`LeftToSolve` (`/api/problems?q=...&limit=50`):** `HTTP 200`, `46/46`, `1/1`, `50/86`, `39/39`, `rel=[]` (`Erdos740` / infinitary logic / abundant numbers, unrelated).
11. **`arXiv API`:** `kahrs` timed out (`25s`), `inf_mod` `HTTP 200` (`1/1`: self `1006.2944v2` only).
12. **`GitHub API` & `formal-math-studies` snapshot:** `GH_REPO1`/`GH_ISS1` broad unquoted noise (`lodash`/`xlpivot`/`rocq`); `formal-math-studies` (`148` studies): `0` hits across all `7` keywords.
13. **`search_web` (`6` queries, all summarized):** Kahrs 2010/2013, Ketema–Simonsen, Endrullis–Polonsky–Klop–Kennaway–Bahr — zero prior resolution of Open Question 2.

## 5. Disclosed Residuals (for Gate 3)

1. **`Semantic Scholar`:** `DOI:10.2168/LMCS-6(3:18)2010` `HTTP 429` (stopped immediately — closed via `OpenAlex` `cc=1`, `OCv2` `n=1`, `CR` `ref_by=1`).
2. **Paywalled / closed full texts:** `Kahrs 2013` (*Acta Informatica* 50(2):123–156, `10.1007/s00236-012-0174-y`, `kar.kent.ac.uk/33337/` non-OA), `Ketema–Simonsen 2019` (*Fundam. Inform.* 170(4):339–365, `10.3233/FI-2019-1866`, abstract verified), `10.1016/j.tcs.2012.08.018` (*Highlights*, cited RTA10), `repository.ubn.ru.nl/.../122925.pdf` / `ir.cwi.nl/pub/23823/23823C.pdf` (same coinductive series as scanned PDFs).
3. **`arXiv` `kahrs` query timeout (`25s`)**, broad `LTS` (`50/86`), unquoted `GH` noise (`GH_REPO1`/`GH_ISS1`), `DBLP` (`202` Anubis PoW), `ECCC` (maint), `MathSciNet`, `Google Scholar`.
