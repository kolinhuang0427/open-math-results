# Gate 3 Novelty Audit — `madelaine-0904.2521-ltd-converse` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:07Z`
- **Reviewer:** `watch-4` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and auditor `audit-4`; zero prior involvement)
- **Target:** `madelaine-0904.2521-ltd-converse` — Florent R. Madelaine, *"Universal Structures and the Logic of Forbidden Patterns"*, *LMCS* **5**(2:13):1–25 (2009), `doi:10.2168/LMCS-5(2:13)2009`, `arXiv:0904.2521v2`, p. 16, Remark 3.8 (converse of Proposition 3.7: whether low tree-depth decompositions of finite relational $\sigma$-structures imply bounded expansion of their Gaifman graphs).
- **Verdict:** **PASS** (`0` prior resolutions of Remark 3.8 surfaced; `OpenAlex` `W3104818279` [merged into `W2951258450`] **`23/23`** verified; **`14` OA PDFs `PDFKit`-scanned clean in Gate 3**, closing Gate 2's unread `2026` Guzmán-Pro, `2025` Barsukov–Pinsker–Rydval, `2025` Rydval, `2018` Bodirsky–Madelaine–Mottet, `2017` `ICDT`, `2015` `ICDT`, `2022` `1901.07431`, `2011` `1109.5036`, and `2017` `1703.03304` items; residuals disclosed below).

## 1. Local Dedup & Cross-Match

- `tools/novelty_grep.py "0904.2521" "Madelaine" "restricted duality" "tree duality" "LTD"`: `17` lines across `12/668` local files — all unrelated (`1303.0041`, PGP signatures, `ELTDH`, `cslib` `FaultDetected`).

## 2. Citation Graph Audit (`OpenAlex` `23/23`, `HTTP 200`)

- **`OpenAlex` (`W3104818279`, `merged_into_id: W2951258450`, `doi:10.2168/LMCS-5(2:13)2009`):** `meta.count=23`, **`23/23` returned** (`scratch/madelaine_oa.json`), matching G2 `watch-2`'s `23/23` addendum.
  - Previously accounted for / unrelated in G2 `watch-2`: `2020` `arXiv:2001.08190` (`ASNP`, `0` hits), `2020` `10.1145/3375628` (`arXiv:1804.06894`, `0` hits), `2019` `LMCS 15(2:15)2019` (unrelated `converse` hits), `2014` `10.1145/2661643` (`arXiv:1301.6479`, `0` hits), `2012` `W2645008531` (lipid-chemistry HDR author-name collision), and Madelaine's genuine 2012 HDR `tel-01096078` (Lemma 138 forward only; fn. 2 notes equivalence only for graphs).
  - Unread metadata-checked items: `2013` Broere–Heidema (`dmgt.1671`, *Universality for and in induced-hereditary graph properties*), `2023` Barsukov–Madelaine (`10.1007/978-3-031-36978-0_17`, conference version of `LMCS 21(4:15)2025` scanned below), `2010` Madelaine (`10.1007/978-3-642-15396-9_29`, containment of forbidden patterns problems), `2021` Bodirsky monograph (paywalled), `2022` Barsukov PhD thesis (`tel-04100704`, `10.70675/ae746928z5283z4b71zbf96zc49f5007a4e6`, timed out in G2).
- **`arXiv API` (`task-4070`):**
  - Query 1 timed out.
  - `all:"low tree-depth" AND all:"bounded expansion" AND all:relational` -> `2` (`1109.5036v2`, scanned below; `0904.2521v2`, target itself).

## 3. Full-Text OA PDF Scans (`PDFKit`, `14` PDFs, `0` Hits for Remark 3.8 Converse)

1. **`arXiv:2610.06561v1`** (`arx_2610_06561.pdf`, `862,027` B, `64` pp., Depian–Ganian–Greilhuber–Gründel–Wietheger, *A Uniform Algorithm for Strict NP on Bounded-Treedepth Graphs*) — cites `[Mad09]` for MMSNP/CSP connections on bounded treedepth (measured on Gaifman graph); `0` `low tree-depth`/`bounded expansion` hits. Clean.
2. **`arXiv:2607.09631`** (`arx_2607_09631.pdf`, `433,564` B, `20` pp., Barsukov–Feller–Hadek) — cut-homotopies & edge-coloring; `0` `low tree-depth`/`bounded expansion`/`gaifman` hits. Clean.
3. **`arXiv:2406.13529`** (`arx_2406_13529.pdf`, `165,086` B, `13` pp., Guzmán-Pro, preprint of `10.1145/3774645` *GMSNP and Finite Structures*, **closes G2's ACM-PDF residual**) — `0` `low tree-depth`/`bounded expansion`/`gaifman` hits; 2 unrelated `converse` hits (Corollary 10 / minimal finite factor). Clean.
4. **`LMCS 21(4:15)2025`** (`lmcs21_15.pdf`, `1,303,869` B, `31` pp., Barsukov–Madelaine, *On guarded extensions of MMSNP*) — `0` `low tree-depth`/`bounded expansion`/`gaifman` hits; 2 unrelated `converse` hits. Clean.
5. **`LIPIcs.ICALP.2024.150`** (`icalp24_150.pdf`, `1,140,252` B, `20` pp., Rydval, OA version linked for `10.1142/s0219061325500175`) — `0` `low tree-depth`/`bounded expansion` hits (`gaifman` denotes clause Gaifman graph). Clean.
6. **`arXiv:2507.19000`** (`arx_2507_19000.pdf`, `687,255` B, `24` pp., Barsukov–Mottet–Perinti) — `0` `low tree-depth`/`bounded expansion`/`gaifman` hits. Clean.
7. **`arXiv:2402.09951`** (`arx_2402_09951.pdf`, `349,729` B, `22` pp., Nagy–Pinsker) — `0` `low tree-depth`/`bounded expansion`/`gaifman` hits. Clean.
8. **`LIPIcs.ICALP.2025.140`** (`icalp25_140.pdf`, `1,586,654` B, `20` pp., Barsukov–Pinsker–Rydval) — `hits={}`. Clean.
9. **`arXiv:1901.07431`** (`arx_1901.pdf`, `183,620` B, `18` pp., Van der Merwe Sauer) — `hits={}`. Clean.
10. **`arXiv:1802.03255`** (`bmm18.pdf`, `654,242` B, `50` pp., Bodirsky–Madelaine–Mottet) — `gaifman=2` only; `0` `low tree-depth`/`bounded expansion` hits. Clean.
11. **`LIPIcs.ICDT.2017.1`** (`icdt17_1.pdf`, `656,448` B, `17` pp., Feier–Kuusisto–Lutz) — cites `0904.2521` in bibliography only (`[32]`). Clean.
12. **`LIPIcs.ICDT.2015.363`** (`icdt15_363.pdf`, `639,386` B, `17` pp., Lutz–Wolter) — `gaifman=1` only. Clean.
13. **`arXiv:1109.5036v2`** (`arx_1109.pdf`, `344,528` B, `30` pp., Dvořák–Král–Thomas, *Testing first-order properties for subclasses of sparse graphs*) — `bounded expansion=45`, `low tree-depth=6`, `tree-depth=11`, `gaifman=6`; uses graph low tree-depth colorings with a fixed guarding graph for FO model checking (does not address Madelaine's relational-structure converse). Clean.
14. **`arXiv:1703.03304`** (`arx_1703.pdf`, `508,705` B, `23` pp., Kwon–Pilipczuk–Siebertz, *Low rank-width colorings*) — `bounded expansion=30`, `low tree-depth=12`, `tree-depth=29`; cites Nešetřil–Ossona de Mendez Theorem 4 for *graphs* only. Clean.

## 4. Mandatory Registries, GitHub & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0904.2521` `{}`, `Madelaine` `{}`, `tree duality` `22` unrelated reports.
- **`hexagonmath.org`:** `0904.2521` `0`, `Madelaine` `0`, `low tree-depth` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"0904.2521"` `0`; `"low tree-depth" "bounded expansion"` `9` unrelated noise (`BEAVr`, astrophysics).
- **`Figshare`:** `'0904.2521'` `5` unrelated noise; `'low tree-depth decomposition relational structures'` `1` unrelated forestry item.
- **`DataCite`:** `'0904.2521'` `0`; `'LMCS-5(2:13)2009'` `0` (closes G2's DC timeout!).
- **`HAL`:** `"0904.2521"` `0`; `"low tree-depth" "bounded expansion"` `5` (`hal-00260721`, `hal-00007997`, `hal-00007998` — Nešetřil–Ossona de Mendez *Grad and classes with bounded expansion I/II*).
- **`GitHub` issues:** `"0904.2521"` `0`; `"low tree-depth" "Madelaine"` `0`.
- **`search_web` (`4` queries):** `lefttosolve`, `low tree-depth`/`bounded expansion` relational structures converse, *Sparsity* relational/Gaifman, Guzmán-Pro / Rydval / Barsukov–Pinsker–Rydval *ICALP'25* — `0` prior resolutions.

## 5. Disclosed Residuals

1. **Paywalled books unread cover-to-cover:** Nešetřil–Ossona de Mendez (*Sparsity*, 2012) and Bodirsky (*Complexity of Infinite-Domain Constraint Satisfaction*, 2021).
2. **Unread citing / related items:** Barsukov PhD thesis `tel-04100704` (`10.70675/ae746928z5283z4b71zbf96zc49f5007a4e6`, timed out in G2); `hal-04314385v1` (`404` in G2); `10.1007/978-3-642-15396-9_29` (Madelaine *CP 2010*); `10.7151/dmgt.1671` (Broere–Heidema 2013, unrelated title); `10.1007/978-3-031-36978-0_17` (conf. version of scanned `LMCS 21(4:15)2025`).
3. **`arXiv API` query 1 timed out** (query 2 returned `2`: `1109.5036v2`, `0904.2521v2`); `S2` not re-queried (`27/27` already inspected in G2/prescreen).
4. `isitsolved.com` API cap limits apply.
