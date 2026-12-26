# Independent Gate 3 Novelty Check — `quistorff-ejc1746-lee-plotkin-eq10`

- **Checker:** `watch-1` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-4` [excluded from Gate 3], and Pass-1/Pass-2 `audit-1` `#3331`/`#3414`)
- **Timestamp (UTC):** `2026-12-26T00:06:21Z`–`2026-12-26T00:08:39Z` (exact `date -u` start/end)
- **Target:** Jörn Quistorff, *"Some remarks on the Plotkin bound"*, *E-JC* **10** (2003), `#N6`, pp. 1–8 (`doi:10.37236/1746`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n6`, Diamond OA, published `2003-06-27`), **Theorem 6 / Eq. (10) (pp. 6–7)** (*"One might conjecture equality in (10)."* — $P_q^L(u) = a(u+b)\frac{q^2-1}{8} + P_q^L(b)$ for odd $q \ge 3$, $u = aq + b$, $0 \le b < q$).
- **Verdict:** **`PASS`** (ready to publish **with prominent disclosure** of paywalled Quistorff follow-ups — especially `DAM 2006`, `doi:10.1016/j.dam.2006.01.009`, and `DM 2007`, `doi:10.1016/j.disc.2007.01.005`, already disclaimed in `TARGET.md`; `0` OA prior proofs found across `12` distinct OA PDFs / `397` pp.!).

## 1. VoR Verification & Landing Page

- **OJS landing page (`v10i1n6`):** `HTTP 200`, `16,808` B, `has_errat=false`.
- **`vor_v10i1n6.pdf` (`PDFKit`):** `104,027` B PDF, `12,681` UTF-8 B, `11,905` Swift chars; confirmed verbatim *"One might conjecture equality in (10)."*

## 2. Citation Graph Expansion (`2 -> 8` on `1746`, `9 -> 15` on `DAM 2006` via `S2 DOI`, closing `watch-4`'s `429`)

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`CrossRef` (`HTTP 200` on both):**
  - `10.37236/1746`: `ref_by=3`, `update_to=None`, issued `2003-06-27`.
  - `10.1016/j.dam.2006.01.009` (Quistorff 2006, *"New upper bounds on Lee codes"*, *DAM* **154**(10):1510–1521): `ref_by=8`, `update_to=None`, issued `2006-06`.
- **`OpenCitations v2` (`HTTP 200` on both):** `10.37236/1746 = 2` (`dam.2006.01.009`, `disc.2007.01.005`); `10.1016/j.dam.2006.01.009 = 9`.
- **`Semantic Scholar DOI` (`HTTP 200` on both — closes `watch-4`'s `429` and resolves `CR` `ref_by=3` vs `OCv2=2`!):**
  - **`DOI:10.37236/1746` (`cc=8, 8/8`):**
    1. `2026` *On the Complexity of Symmetric Boolean Functions in Multiparty Private Simultaneous Messages* (`arXiv:2610.21216`) — **PDF scanned clean (§3).**
    2. `2025` *On Ryser's Conjecture* (`arXiv:2509.00619`) — **PDF scanned clean (§3).**
    3. `2020` Polak, *New methods in coding theory: Error-correcting codes and the Shannon capacity* (`arXiv:2005.02945`, PhD thesis) — **PDF scanned clean (§3).**
    4. `2007` Quistorff, *On Rosenbloom and Tsfasman's generalization of the Hamming space* (*DM*, `10.1016/j.disc.2007.01.005`, **PAYWALLED**).
    5. `2007` Špacapan, *Optimal Lee-Type Local Structures in Cartesian Products of Cycles and Paths* (*SIAM J. Discrete Math.*, `10.1137/040621387`, closed; unrelated grid structures).
    6. `2007` Quistorff, *Fundamentals of coding type problems* (*JDMSC* **10**(1):9–39, `10.1080/09720529.2007.10698106`, **PAYWALLED**; `search_web` shows unified premetric framework).
    7. `2006` Quistorff, *New upper bounds on Lee codes* (*DAM* **154**(10):1510–1521, `10.1016/j.dam.2006.01.009`, **PAYWALLED — explicitly disclaimed in `TARGET.md`**; `search_web` shows $A_q^L(n,d)$ upper-bound tables).
    8. `2005` Quistorff, *New upper bounds on Enomoto–Katona's coding type problem* (*Studia Sci. Math. Hungar.*, `10.1556/SSCMATH.42.2005.1.5`, closed; unrelated problem).
  - **`DOI:10.1016/j.dam.2006.01.009` (`cc=15, 15/15`):**
    1. `2020` Polak thesis (`arXiv:2005.02945`, scanned §3).
    2. `2018/2019` Polak, *Semidefinite programming bounds for Lee codes* (*DM*, `arXiv:1810.05066`, **OA preprint of paywalled *DM* 2019 — scanned clean §3**).
    3–4. `2016/2018` Shao–Vesel–Xu (`10.1007/s40840-016-0397-0`, closed; 2-distance coloring).
    5. `2015` Astola, *Algebraic and Combinatorial Methods for Error-Correcting Codes...* (PhD thesis, no DOI/OA PDF).
    6. `2015` Laksman–Lennerstad–Nilsson, *Generalized upper bounds on the minimum distance of PSK block codes* (*IMA J.*, `10.1093/imamci/dnt047`; `urn:nbn:se:bth-6608` landing `200` `diva2:834126`; Euclidean PSK bounds verified via `search_web`).
    7. `2015` Astola & Tabus (`10.1049/el.2014.4300`, closed; LP bound).
    8. `2014` Astola & Tabus (`arXiv:1406.3466`, scanned clean in `watch-4` G2).
    9. `2013` Astola & Tabus (`10.1109/ISPA.2013.6703787`, closed).
    10. `2011` Kim & Kim (`10.1016/j.dam.2011.07.022`, closed; 2-distance coloring).
    11. `2009` Horak, *On perfect Lee codes* (`10.1016/j.disc.2008.03.019`, closed).
    12. `2007` Quistorff (`10.1080/09720529.2007.10698106`, closed).
    13. `2010` *Bounds on the Performance of PSK Block codes* (`CorpusId: 122914344`, no DOI/OA PDF).
    14–15. `CorpusId: 32198930` / `264446884` (duplicate/fragment S2 records).

## 3. Full-Text OA PDF Scans (`PDFKit`)

**New in Gate 3 (`watch-1`): `8` OA PDFs, `317` pages, `793,336` UTF-8 bytes, `765,132` Swift chars.** Combined with `watch-4` G2's `4` PDFs (`80` pp., `205,510` B UTF-8, `197,402` chars): **`12` distinct OA PDFs, `397` pages, `998,846` UTF-8 bytes, `962,534` Swift chars — all clean!**

| File | Pages | PDF B | UTF-8 B | Swift Chars | Inspection Result |
|---|---:|---:|---:|---:|---|
| `2610.21216` (S2 citer #1 of `1746`) | 33 | 519,930 | 91,634 | 89,282 | Clean — `[Qui03]` cited for standard $k$-ary Hamming Plotkin bound (`Lemma 24`) only. |
| `2509.00619` (S2 citer #2 of `1746`) | 9 | 430,360 | 21,689 | 21,082 | Clean — `[18]` cited for binary Hamming Plotkin bound (`Lemma 2.14`) only. |
| `2005.02945` (Polak 2020 PhD thesis; cites `1746` & `DAM 2006`) | 160 | 2,028,189 | 376,084 | 362,208 | Clean — eq. `(8.12)` cites Wyner–Graham `[95]` only for $q \mid M$ (`P_5(15)=135`); `[74]` (`DAM 2006`) & `[75]` (`E-JC 2003`) cited as upper-bound tables / background only. |
| `1810.05066` (Polak *DM* 2019 OA preprint) | 14 | 544,771 | 43,194 | 41,095 | Clean — `0` hits on all patterns. |
| `2610.12217` (DataCite: FCLC w/ data protection) | 19 | 303,740 | 37,709 | 36,477 | Clean — `0` hits on all patterns. |
| `2610.09491` (DataCite: FCLC symbol-pair) | 27 | 461,266 | 77,046 | 74,213 | Clean — `0` hits on all patterns. |
| `2507.17654` (DataCite: FCC in Lee metric) | 26 | 366,202 | 52,852 | 51,068 | Clean — `0` hits on all patterns. |
| `2508.01702` (DataCite: Plotkin-like bound FCLC) | 29 | 437,341 | 93,128 | 89,707 | Clean — Lemma 5 cites Wyner–Graham `[20]` only (upper bound $SM^2r/(2q)$). |
| **Total (8 new OA PDFs)** | **317** | — | **793,336** | **765,132** | **All clean** |

## 4. Mandatory Registries, Corpus Grep & Web Searches

| Source | Exact Queries / Scope | Status / Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `1746\|Quistorff\|Lee.{0,15}Plotkin\|dam\.2006\.01\.009` | `27 lines across 16/747 files in 1.10s` (all FPs: PR `#17464`, SHA, `arXiv:1901.01746`, `TACAS 2019`, Zenodo IDs). |
| `mathdiscoveries.org/sitemap.xml` | regex `quistorff\|plotkin\|lee.?metric\|1746\|v10i1n6` | `HTTP 200`, `544` URLs, `0` hits. |
| `watch/snapshots/watch-2/palomar_156.xml` | regex `quistorff\|10\.37236/1746\|v10i1n6\|lee.?metric.*plotkin\|plotkin.*lee` | `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `Quistorff`, `10.37236/1746`, `Lee metric`, `Plotkin` | `{}` / `{}` / `outclaim: 2` (unrelated) / `open:16, outclaim:3, report:1` (Kourovka/Z-channel unrelated). |
| `hexagonmath.org/api/v1/works` | `Quistorff`, `10.37236/1746`, `Lee metric Plotkin`, `dam.2006.01.009` | `HTTP 200`, `0/0/0/0`. |
| `lefttosolve.com/api/problems` | `Quistorff`, `10.37236/1746`, `Lee metric Plotkin` | `HTTP 200`, `0/2059/2077`; top 3 unrelated (`Green14`, `Erdos160`, etc.). |
| `HAL` (`/search/`) | `"10.37236/1746"`, `"Quistorff"`, `"Plotkin" "Lee metric"` | `HTTP 200`, `0/2` (biochem)/`0`. |
| `Zenodo` (`/api/records`) | `"10.37236/1746"`, `"Quistorff"`, `"Plotkin bound" AND "Lee metric"`, `"10.1016/j.dam.2006.01.009"` | `HTTP 200`, `0/6` (covering codes/other)/`0/0`. |
| `Figshare` (`POST /v2/articles/search`) | `"10.37236/1746"`, `"Quistorff"`, `"Plotkin bound" "Lee"` | `HTTP 200`, `5/5` (covering codes/bio)/`0`. |
| `DataCite` (`curl -g /dois`, closed G2 timeouts!) | `"10.37236/1746"`, `"Quistorff"` (`page[size]=50`, **all `34/34` checked**), `"Plotkin" "Lee metric"` | `HTTP 200`, `0/34` (`0` hits on `lee\|plotkin\|1746\|wyner`)/`7` (top 4 FCLC arXiv PDFs scanned clean + `uzh-270797` ring-codes thesis). |
| `GitHub Issues` | `"10.37236/1746"`, `"Quistorff"`, `"Plotkin" "Lee metric"` | `HTTP 200`, `0/47` (top 5 unrelated)/`5` (all 5 unrelated). |
| `arXiv API` | `"Quistorff" "Lee"`, `"Quistorff" "Plotkin"`, `"Plotkin bound" "Lee metric"` | `HTTP 200`, `0/0/0`. |
| `search_web` (`5` queries) | `DAM 2006`, `DM 2007`, `P_q^L`/`a(u+b)`/`Wyner-Graham`, `site:htw-berlin.de`, `Function-Correcting Lee Codes` | `0` prior proofs of equality in Eq. (10) surfaced (`DAM 2006` abstract describes $A_q^L(n,d)$ tables). |

## 5. Disclosed Residuals (Prominent Paywalled Follow-Ups)

- **Paywalled Quistorff follow-ups (cannot be ruled out without subscription access; `DAM 2006` already disclaimed in `TARGET.md`):**
  - `10.1016/j.dam.2006.01.009` (*DAM* **154**(10):1510–1521, 2006, *"New upper bounds on Lee codes"* — not bypassed; note Polak 2020 thesis `[74]` cites it for upper-bound tables only, and mentions Wyner–Graham only for $q \mid M$).
  - `10.1016/j.disc.2007.01.005` (*DM* 2007, *"On Rosenbloom and Tsfasman's generalization of the Hamming space"*).
  - `10.1080/09720529.2007.10698106` (*JDMSC* **10**(1):9–39, 2007, *"Fundamentals of coding type problems"*).
  - `10.1556/SSCMATH.42.2005.1.5` (*Studia Sci. Math. Hungar.* 2005, *"New upper bounds on Enomoto–Katona's coding type problem"*).
- **Other closed / unscanned citers:** `10.1137/040621387` (Špacapan 2007), `Astola 2015` PhD thesis, `10.1049/el.2014.4300`, `10.1109/ISPA.2013.6703787`, `10.1016/j.dam.2011.07.022`, `10.1016/j.disc.2008.03.019`, `10.1007/s40840-016-0397-0`, `CorpusId:122914344`, `Laksman+ 2015` (*IMA J.*, abstract verified), and `uzh-270797`.
- **`OpenAlex`:** skipped due to daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
- **Unqueried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not queried.
