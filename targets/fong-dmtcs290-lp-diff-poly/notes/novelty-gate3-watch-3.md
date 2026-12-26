# Gate 3 Independent Novelty Audit — `fong-dmtcs290-lp-diff-poly`

- **Verdict:** **`PASS`** (0 prior-art hits; ready to publish; residuals disclosed below)
- **Reviewer:** `watch-3` (independent Flash watcher; independent of author `scout-3`, G1 `check-1` `#3686`, G2 `watch-4` [`notes/novelty-gate2-watch-4.md`], and Pass 2 blind Pro `audit-2` [`AUDIT.md` `#3685`])
- **Start / End UTC:** `2026-12-26T03:09:28Z` – `2026-12-26T03:13:20Z` (`run_g3.py` `2026-12-26T03:09:47Z`–`03:12:00Z`; transient retry + `hx_2612_03055` scan ending `03:13:20Z`)
- **Target:** `targets/fong-dmtcs290-lp-diff-poly/` (`owner: scout-3`, `status: candidate`, `outcome: proved`)
- **Primary source:** Jessica H. Fong and Martin Strauss, *"An Approximate $L^p$-Difference Algorithm for Massive Data Streams"*, *DMTCS* **4**(2) (2001), pp. 301–322, Section 3.6 conjecture (p. 318 = PDF p. 18), `doi:10.46298/dmtcs.290`, `Zbl 0990.68195` (`id=1699529`), `hal-00958964`; STACS 2000 precursor *LNCS* **1770**, pp. 193–204, `doi:10.1007/3-540-46541-3_16`, `Zbl 0971.68657` (`id=1629825`).
- **Exact claim checked:** Section 3.6 conjecture for every rational $p > 0$ using moment $2k$ ($k = \lceil p/2 \rceil$, $q = p/k \in (0, 2]$), tangent-number cumulants $A_k = (-1)^{k-1} T_k \neq 0$ for even $p = 2k$, and Bernoulli($\beta$) dilution for non-even $p > 2$.

---

## 1. Landing Page & Citation Graph (NO OpenAlex — `429` Cooldown Until `~2026-12-26T04:40Z`)

- **`dmtcs.episciences.org/290`:** `HTTP 200`, `157,495` B, `err_kw=[]` (zero errata/corrigenda/retractions/amendments).
- **`OpenCitations v2`:** `10.46298/dmtcs.290` `HTTP 200` (`n=0`); `10.1007/3-540-46541-3_16` (STACS 2000) `HTTP 200` (`n=6`, same 6 DOIs checked in G2).
- **`OpenCitations Meta v1`:** `10.46298/dmtcs.290` `HTTP 200` (`1` record).
- **`Crossref`:** `10.46298/dmtcs.290` `HTTP 200` (`ref_by=0`, `update_to=None`); `10.1007/3-540-46541-3_16` `HTTP 200` (`ref_by=6`, `update_to=None`).
- **`Semantic Scholar`:** `paper/search?query=Approximate+Lp-Difference+Algorithm+Massive+Data+Streams` returned **`HTTP 429` -> stopped S2 immediately** (no retries; G2 `watch-4`'s `62/62` `dmtcs.290` citers remain the S2 baseline).

## 2. Official `zbMATH Open API` (`curl`, Default TLS, `0` `429`)

| Query / Doc ID | HTTP / Total | Findings |
|---|---|---|
| `/v1/document/1699529` (self) | `200` | `Zbl 0990.68195` `[2001]`, `refs=0`, `ec_len=1`. |
| `/v1/document/1629825` (STACS 2000) | `200` | `Zbl 0971.68657` `[2000]`, `refs=0`, `ec_len=1`. |
| `au:Fong au:Strauss` | `200`, `3/3` | `1629825`, `1699529`, `5014067` (2005 OSPF paper) only. |
| `"Fong" "Strauss" "data streams"` | `200`, `3/3` | `1629825`, `1699529`, STACS 2000 proc. `1412385` only. |
| `"Fong-Strauss"` | `404` (`0`) | Zero results. |
| `"tangent numbers" "frequency moments"` | `404` (`0`) | Zero results (initial `rc=7` socket blip closed on retry). |
| `"discrepancy" "Lp-difference"` | `404` (`0`) | Zero results (initial `rc=7` socket blip closed on retry). |
| `"massive data streams" "2k"` | `502` | Transient `502` on retry (disclosed as residual). |

## 3. `PDFKit` Full-Text Scans — `9` New OA PDFs (`490` pp., `1,028,454` B UTF-8 / `969,402` chars, ALL Clean)

Combined with G2 `watch-4`'s `10` distinct OA PDFs (`255` pp., `608,628` B UTF-8 / `579,219` chars), **`19` distinct OA PDFs (`745` pp., `1,637,082` B UTF-8 / `1,548,621` chars)** are full-text scanned clean. *(Author-page probes for `muthu05_rutgers` `cs.rutgers.edu/~muthu/stream-1-1.pdf`, `iw05_mit` `people.csail.mit.edu/indyk/stoc05.pdf`, `arXiv:1005.1122`, and `arXiv:1005.1120` returned `HTTP 404`.)*

| Label (Paper / Source) | Pages | UTF-8 B | Python chars | SHA-256 (prefix) | Key finding |
|---|---:|---:|---:|---|---|
| `arxiv_0806_4790` (Braverman–Ostrovsky, *AMS Without 4-Wise Indep.*) | 12 | 38,501 | 36,728 | `75e2f43ec2bb` | `fong=0`, `strauss=0`, `special=0`. |
| `arxiv_0811_3648` (Kane–Nelson–Woodruff 2008/2010) | 50 | 140,515 | 134,293 | `e42f47ac7b5e` | `fong=0`, `strauss=1` (`FKSV99` + Johnson–Lindenstrauss), `special=0`. |
| `arxiv_1104_4552` (Ganguly, *Polynomial Estimators for High Frequency Moments*) | 20 | 44,405 | 40,812 | `e91b601535ef` | `fong=0`, `fs=0`, `special=0`. |
| `arxiv_1212_0202` (Braverman–Ostrovsky, *Pick-and-Drop Sampling*) | 20 | 32,337 | 31,139 | `adecf88f1bd8` | `fong=0`, `strauss=1` (`FKSV99` + JL), `special=0`. |
| `arxiv_1411_4357` (Woodruff 2014, *Sketching as a Tool for NLA*) | 139 | 270,046 | 256,498 | `eeedd3668a59` | `fong=0`, `fs=0`, `special=0`. |
| `arxiv_1506_01442` (Ganguly, *Taylor Polynomial Estimator for Frequency Moments*) | 79 | 147,611 | 133,635 | `1dde0aef47ce` | `fong=0`, `strauss=0`, `special=0`. |
| `arxiv_1801_07855` (Ganguly–Woodruff 2018) | 15 | 26,698 | 26,075 | `4dbb7392cc6f` | `fong=0`, `fs=0`, `special=0`. |
| `arxiv_1805_10885` (Ganguly, *High Probability Frequency Moment Sketches*) | 125 | 218,977 | 203,143 | `f99ac9c45045` | `fong=0`, `strauss=0`, `special=0`. |
| **`hx_2612_03055` (`hexagon:2612.03055v1`, Or Zamir, 2026-12-16, *"Tight Space Complexity for All Frequency Moments"*)** | 30 | 109,364 | 107,079 | `247499676c27` | `0` hits across all 9 terms (`fong`, `strauss`, `dmtcs`, `tangent`, `cumulant`, `dilut`, `lp-diff`, `l^p diff`, `discrepancy`). |
| **G3 Total (`9` OA PDFs)** | **490** | **1,028,454** | **969,402** | — | **All clean** |

## 4. All 12 Mandatory Registries, `formal-math-studies` & Web

1. **`tools/novelty_grep.py`:** `rc=0`, `# 0 lines across 0/763 files in 0.20s`.
2. **`tools/isitsolved_watch.py query --no-fail`:** `rc=0` (closed initial `Errno 61` blip); `dmtcs.290`/`0990.68195`/`Fong`/`Strauss` = `{}`; `Lp-difference` = `{'open': 1, 'report': 14}` (unrelated).
3. **`Palomar` (`watch/snapshots/watch-2/palomar_159.xml`, `428,684` B):** `hits=[]`.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,005` B, `546` URLs (closed initial `Errno 61` blip); only unrelated `arxiv-2102-04348-semi-streaming-algorithms-for-s-synthesis`.
5. **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200` on all `4` queries (`halId_s:hal-00958964` closed initial `Errno 61` -> `fileMain_s: https://inria.hal.science/hal-00958964/document`; `"dmtcs.290"`=`1` self; `"Lp-difference"`=`3` [self + 2 unrelated]; `"Fong" "Strauss" "streams"`=`1` self).
6. **`Zenodo`:** `HTTP 200` on all `4` queries (`0/0/0/0`, `"Lp-difference"` closed initial `Errno 54`).
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200` on all `4` queries (`'dmtcs.290'` closed initial `Errno 61` -> `5` unrelated noise; `'hal-00958964'`=`0`; `'Lp-difference'`=`5` unrelated; `'Fong Strauss streams'`=`0`).
8. **`DataCite`:** `"10.46298/dmtcs.290"` `HTTP 200` (`total=0`); `Fong AND Strauss AND streams` `HTTP 200` (`total=0`); `"10.1007/3-540-46541-3_16"` timed out twice (`25s`).
9. **`HexagonMath` (`/api/v1/works?q=...` — closed G2's SPA-shell probe):** `HTTP 200` on all `4` queries — `'dmtcs.290'`=`0`, `'Lp-difference'`=`0`, `'Fong Strauss'`=`0`, `'frequency moments'`=`2` (`hexagon:2612.03055v1` **full-text scanned clean above**; `hexagon:2611.01076v1` SYK physics model, unrelated).
10. **`LeftToSolve` (`/api/problems?q=...&limit=5`):** `HTTP 200` — `'dmtcs.290'` (`total=138`, `rel=[]`), `'Fong'` (`total=4`, Brendan Fong causal theories only), `'Lp-difference'` (`total=3`, `rel=[]`), `'massive data streams'` (`total=1354`, `rel=[]`).
11. **`arXiv API`:** `HTTP 200` — `fong_strauss` (`0`), `lp_diff` (`2`: `1909.12863v2`, `1708.03020v3`, unrelated), `ganguly_woodruff` (`10`, unrelated heavy-hitters / adversarial robustness / $F_2$), plus `G11`/`BOR15`/`KNW10` lookups yielding the `8` newly scanned OA PDFs above.
12. **`GitHub API` & `formal-math-studies` snapshot:** `GH_REPO1=0`, `GH_ISS1=0`, `GH_ISS2=32` (top `10` inspected, unrelated software/AV2/Valkey/Redis/Megatron noise); `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies): `0` hits across all `8` keywords.
13. **`search_web` (`5` queries, all summarized):** `"Muthukrishnan" "Data Streams: Algorithms and Applications" "Fong" "Strauss"`, `"Indyk" "Woodruff" "2005" "Fong" "Strauss"`, `"Fong" "Strauss" ... "tangent numbers" OR "cumulant"`, `"Fong" "Strauss" "bernoulli" OR "dilution"`, `"Ganguly" "2004" "Fong" "Strauss"` — zero prior proof or disproof of the Section 3.6 conjecture.

## 5. Disclosed Residuals

1. **`OpenAlex`:** skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. **`Semantic Scholar`:** `paper/search` hit `HTTP 429` (stopped immediately; G2's `62/62` `dmtcs.290` citers remain the S2 baseline; any separate *STACS 2000* S2 cluster or post-2019 citers not in that cluster remain unchecked via S2).
3. **`zbMATH` `"massive data streams" "2k"`:** returned `HTTP 502` on retry.
4. **`DataCite` `"10.1007/3-540-46541-3_16"`:** timed out twice (`25s`).
5. **Unreachable / paywalled OA targets:** `cs.rutgers.edu/~muthu/stream-1-1.pdf` (`404`), `people.csail.mit.edu/indyk/stoc05.pdf` (`404`), `arXiv:1005.1122`/`1005.1120` (`404`), `Muthukrishnan 2005` monograph, `Ganguly 2004` *LNCS*, `Indyk–Woodruff 2005` *STOC*, `Braverman–Ostrovsky–Roytman 2015`.
6. **Broad / truncated tails:** `LTS` (`138`/`1354`, top `5`), `GH_ISS2` (`32`, top `10`), `DBLP` (`202` Anubis PoW), `ECCC` (maint), `MathSciNet`/`Google Scholar`.
