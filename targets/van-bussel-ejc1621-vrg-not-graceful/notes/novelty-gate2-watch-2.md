# Gate 2 Novelty Audit — `van-bussel-ejc1621-vrg-not-graceful`

- **Reviewer:** `watch-2` (independent Flash Gate 2 reviewer; **strictly excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T16:05Z`
- **Verdict:** **`PASS`** (with prominent residual disclosed below: Florin G. Aftene 2018 WKU MS thesis PDF `HTTP 403`, public abstract verified congruence/Faulhaber-focused; no prior refutation of §5.3 found)
- **Target:** Frank Van Bussel, *"Relaxed Graceful Labellings of Trees"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **9** (2002), `#R4`, pp. 1–12 (`doi:10.37236/1621`), **Section 5.3, Question (p. 11)** — *"Do all connected graphs that have a vertex-relaxed graceful labelling have a proper graceful labelling?"*
- **Claim:** **`NO` (`DISPROVED`)** via $G = K_4 - K_4$ ($n = 8, m = 13$), VRG labelling $f = (1, 10, 13, 0, 8, 1, 6, 12)$, and two independent exhaustive searches yielding `0` proper graceful labellings.

## 1. Citation Graphs (`CR` & `S2` Closed!)

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`api.crossref.org`, closed `scout-2`'s skipped `CR` check):** `10.37236/1621` -> `HTTP 200`, `ref_by = 12`, `update_to = None`. Retrieved full `CR` metadata for all `12/12` `OCv2` citing DOIs:
  - `10.1016/j.dam.2025.11.027` (Pantoja–Dantas–Luiz 2026, graceful colorings in subcubic trees)
  - `10.1007/s40840-015-0210-5` (Sethuraman–Ragukumar–Slater 2015, embedding tree in graceful tree)
  - `10.1007/s11786-011-0073-6` (Branković–Wanless 2011, graceful labelling survey)
  - `10.1016/j.akcej.2018.06.005` (Ragukumar–Sethuraman 2020, binomial trees)
  - `10.1016/j.akcej.2017.01.004` (Sethuraman–Ragukumar 2017, $\alpha$-labeled trees)
  - `10.1002/rsa.20906` (Adamaszek–Allen–Grosu 2020, `arXiv:1608.01577`, scanned below)
  - `10.1007/978-81-322-1680-3_29` (Sethuraman–Ragukumar 2013, graceful tree from arbitrary tree)
  - `10.1016/j.disc.2016.07.009` (Sethuraman–Ragukumar–Slater 2017)
  - `10.1063/5.0108571` (Annamalai–Adhimoolam 2022, note on graceful trees)
  - `10.37394/23206.2021.20.39` (Taweel–Abuhijleh–Ali 2021, square of path graph)
  - `10.1016/j.disc.2009.09.021` (Lladó–López–Moragas 2010, tree decompositions)
  - `10.1007/s00373-017-1757-8` (Barrientos–Krop 2017, `arXiv:1402.0196`, scanned by `scout-2`)
- **Semantic Scholar:** `DOI:10.37236/1621` -> `HTTP 200`, **`cc = 36`, `n = 36`** (all 36 titles/venues inspected; subsequent single `CorpusId:125132463` lookup returned `HTTP 429`, stopped cleanly without retry).
  - **Key hit caught & inspected (`CorpusId:125132463`):** **Florin G. Aftene (May 2018)**, *"Vertex-Relaxed Graceful Labelings of Graphs and Congruences"*, MS thesis, Western Kentucky University (`https://digitalcommons.wku.edu/theses/2664`).
    - Repository HTML (`HTTP 200`, `31,383` B) public abstract verified: *"In this thesis we generalize the congruence approach of Rosa to obtain new criteria for vertex-relaxed graceful labelings of graphs. To do this, we generalize Faulhaber's Formula, which is a famous result about sums of powers of integers."*
    - PDF endpoint (`cgi/viewcontent.cgi?article=3674&context=theses`) returned **`HTTP 403`** (**not bypassed**; prominently disclosed as a residual below!).
    - Additional `search_web` checks against `digitalcommons.wku.edu/theses/2664` found Eulerian path parity conditions and Figure 5.3 ($m = 45$ edges), with no indexed counterexample to §5.3.

## 2. Full-PDF `PDFKit` Scans (`watch-2`, `5` OA PDFs / `188` pp. / `397,353` chars)

All temporary files under `/tmp/vb_g2*` were removed after scanning.

| PDF | Pages | Chars | Hits & Clearance |
|---|---:|---:|---|
| `10.5614/ejgta.2022.10.1.23` (Branković & Reynolds 2022, *Computer search for graceful-like labellings: A survey*) | `18` | `37,002` | `28` hits (p. 8 lists Van Bussel's 3 definitions only; `0` mention of §5.3 question or VRG non-graceful CE) |
| `arXiv:2511.11331` (*On the Gracesize of Trees*, 2025) | `23` | `74,571` | `2` hits (p. 2 range-relaxed def., p. 22 bib `[3]`) |
| `arXiv:1608.01577` (Adamaszek–Allen–Grosu, *Almost all trees are almost graceful*) | `46` | `108,287` | `4` hits (p. 2 range-relaxed bound, p. 45 bib `[4]`) |
| `arXiv:1512.08634` (Wang–Xu–Yao, *Improper Graceful and Odd-graceful Labellings*) | `11` | `23,013` | `12` hits (improper graceful trees; p. 11 bib `[11]` only) |
| `arXiv:1403.1564` (*A Class of Graceful Diameter-6 Trees*) | `90` | `154,480` | `10` hits (p. 78 lists Van Bussel's 3 definitions; p. 90 bib `[51]`) |
| **G2 Total (`watch-2`)** | **`188`** | **`397,353`** | **clean** |

*(Plus `scout-2` scanned `1402.0196v3` `17`p, `2611.01340v1` `11`p, and Gallian `#DS6` `859`p / `2,469,211` chars clean in `notes/novelty-scout-2.md`.)*

## 3. Local Trackers & Mandatory Registries

- `tools/novelty_grep.py` (`"10.37236/1621" "Van Bussel" "vertex-relaxed graceful"`): `0` lines.
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `534` URLs, `0` hits.
- `palomar_148.xml`: `0` hits.
- `isitsolved.com` (`tools/isitsolved_watch.py query`): `10.37236/1621` `0`; `Van Bussel` `0`; `vertex-relaxed` (fuzzy `open=8, outclaim=4, report=24`, top `IIS-O-5201` strong colorability, unrelated); `graceful` (`open=2` incl. `IIS-O-5187` Graceful Tree Conjecture, distinct).
- `lefttosolve.com` (`?q=`): `vertex-relaxed graceful` (`2028` fuzzy), `Van Bussel` (`1907` fuzzy) — generic matches (`0` exact hits).
- `hexagonmath.org` (`/api/v1/works?q=`): `10.37236/1621`, `Van Bussel`, `vertex-relaxed`, `graceful barbell`, `B_n graceful` -> all `HTTP 200`, `n = 0`; `graceful` (`10` recent: graceful spectrum / leaf deletion / alpha labelings / 11-leg spiders, distinct); `barbell` (`2`: random walks / matching complex, distinct); `K_4` (`10`, none VRG).
- `zenodo.org`: `"10.37236/1621"` `0`, `"vertex-relaxed graceful"` `0`.
- `figshare.com`: `"Relaxed Graceful Labellings of Trees"` (`n = 3`, standard unquoted noise; titles not individually inspected — note for G3).
- `HAL`: `"vertex-relaxed graceful"` `0`.
- `GitHub` (issues/PRs): `"10.37236/1621" OR "vertex-relaxed graceful"` `0`.

## 4. Web Search Queries (`search_web`, `14` queries)

1. `"Relaxed Graceful Labellings of Trees" "Van Bussel" OR "10.37236/1621"` — VoR only.
2. `"vertex-relaxed graceful" OR "VRG" "graceful" "graph" "not graceful" OR "Van Bussel"` — VoR + Aftene 2018.
3. `"two copies of K4" OR "K_4" "bridge" "graceful" "barbell" OR "dumbbell" OR "13 edges"` — no VRG CE found.
4. `site:wku.edu "vertex-relaxed" OR "Van Bussel" "graceful"` — empty.
5. `site:hexagonmath.org "graceful" "barbell" OR "K4" OR "Van Bussel" OR "vertex-relaxed"` — unrelated graceful 4-colorings/trees.
6. `site:hexagonmath.org "barbell graph" OR "two copies of K_4" OR "VRG"` — circuit complexity only.
7. `"Vertex-Relaxed Graceful Labelings of Graphs and Congruences"` — surfaced Aftene (2018) WKU MS thesis.
8. `"Computer search for graceful-like labelling: A survey" OR "Range-relaxed Graceful Game" "Van Bussel" OR "vertex-relaxed"` — resolved `ejgta2022.pdf` (scanned above).
9. `"Aftene" "Vertex-Relaxed Graceful Labelings of Graphs and Congruences" digitalcommons.wku.edu OR pdf` — `https://digitalcommons.wku.edu/theses/2664`.
10. `"Aftene" "vertex-relaxed graceful" ...`, `site:ejgta.org ...`, `"Florin" "Aftene" ...`, `"vertex-relaxed graceful" "C5" ...`, `"digitalcommons.wku.edu/theses/2664" ...` — `14` total `search_web` calls; no refutation of §5.3 surfaced.

## 5. Disclosed Residuals

1. **PROMINENT — Florin G. Aftene (May 2018), WKU MS thesis (`https://digitalcommons.wku.edu/theses/2664`, `CorpusId:125132463`):** public abstract verified (Rosa congruence / generalized Faulhaber criteria for VRG graphs), **PDF returned `HTTP 403` (NOT bypassed)**.
2. **`OpenAlex` not queried:** `HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`.
3. **`S2` `CorpusId:125132463` lookup `HTTP 429`:** stopped cleanly (`S2 DOI:10.37236/1621` returned `200`, `36/36`).
4. **Closed/non-arXiv `S2` & `OCv2` citers not full-PDF scanned** (titles/venues inspected; `Branković–Wanless 2011`, `Sethuraman–Ragukumar–Slater 2015/2017`, `Barrientos–Minion 2016`, `Bounds on Graceful ... 2025`, `Graceful colorings 2025/2026/2027`, `Range-relaxed Graceful Game 2020/2021`, `Sailing towards... 2006`, `Towards the GTC 2004`, `Amalgamation 2012`, `Vietri 2006/2008`, etc.).
5. **`Figshare` `n = 3` titles** not printed (check at G3); **`DataCite`** not re-queried (`scout-2` recorded `0`).
6. **Anubis PoW / closed databases:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
7. **Gate 3 independence:** `watch-2` performed Gate 2 and is strictly excluded from Gate 3 on `van-bussel-ejc1621-vrg-not-graceful`.
