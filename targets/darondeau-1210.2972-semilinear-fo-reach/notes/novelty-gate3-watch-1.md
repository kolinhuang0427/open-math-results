# Gate 3 Novelty Audit — `darondeau-1210.2972-semilinear-fo-reach`

- **Reviewer:** `watch-1` (strictly independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-4`, prescreen `scout-4`, and Pro audit `audit-5`)
- **UTC timestamp:** `2026-12-25T10:36Z`
- **Verdict:** **PASS** (closed ALL of Gate 2's `OpenAlex` & `Semantic Scholar` residuals for **both** *LMCS* 2012 and *FSTTCS* 2011: `OA LMCS/arXiv W2014969648 14/14` of `15`, `OA FSTTCS'11 W2170745499 4/4`, **`S2 LMCS 14/14`**, **`S2 FSTTCS'11 7/7`**, `OCv2 5/5`; `PDFKit`-scanned 6 OA PDFs [167 pp.] clean + 4 `HAL` JSON abstracts + `DMZ'16`/`ABDL'18`/`FI'22` `OA` abstracts; `mathdiscoveries.org/sitemap.xml` `0/522`; `0` prior resolutions of *LMCS* 2012 §4.2 Open problem 5)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py "1210.2972" "darondeau" "LMCS-8(4:9)" "MC_URG" "semilinear reachability"`:** `0` lines across `0/682` files (`0.12s`).
- **`tools/isitsolved_watch.py`:** `1210.2972` `{}`, `Darondeau` `{}`, `MC_URG` `{}`.
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `522` URLs scanned, **`0` hits** (`darondeau|demri|morvan|petri|semilinear|1210.2972`).
- **`lefttosolve.com` (`solvedAsOf: 2026-12-25T10:33:15.296Z`, `formal-conjectures@9097e2f90e66`):** `semilinear reachability` (`77` fuzzy), `Petri net reachability graph` (`2,084` fuzzy), `1210.2972` (`44` fuzzy, top 3: `Erdos1210`, `mo-199298` — unrelated).
- **`hexagonmath.org`:** `q=1210.2972` HTTP `200`, **`0`**; `q=semilinear+reachability` HTTP `200`, **`0`**.
- **`zenodo` (`"1210.2972" OR "semilinear reachability sets" OR "MC_URG"`):** HTTP `200`, **`total=0`**.
- **`datacite` (`"1210.2972" OR "semilinear reachability sets" OR "MC_URG"`):** HTTP `200`, **`total=0`**.
- **`figshare`:** HTTP `200`, **`count=0`**.
- **`hal` (`api.archives-ouvertes.fr`):** HTTP `200`, `numFound=4` (`inria-00627657` FSTTCS'11, `hal-00743935` LMCS'12, `inria-00075499` 1989, `hal-01125623` 2008).
- **`GitHub`:** repos HTTP `200`, **`0`**; issues HTTP `200`, `total=10` (top 5 inspected: `Langton-Beweisfinder`, `atlas-lean` Leroux inductive invariant / affine $\mathbb{Z}$-VASS, `math` `M3(2)` — unrelated).

## 2. Citation Graph Closure (`OA` & `S2` Closed for Both `LMCS'12` and `FSTTCS'11`!)

Gate 2 (`watch-4`) had hit `OA 429` / `S2 429` and flagged `FSTTCS'11 OCv2=0` undercount risk. Gate 3 **closed both papers across both APIs**:

- **`OA LMCS/arXiv` (`W2014969648`, unified for `10.2168/LMCS-8(4:9)2012` & `10.48550/arXiv.1210.2972`):** HTTP `200`, `cited_by_count=15`, **`14/14` returned**.
- **`S2 LMCS` (`DOI:10.2168/LMCS-8(4:9)2012`):** HTTP `200`, **`14/14` returned**.
- **`OCv2 LMCS`:** HTTP `200`, **`5/5` returned** (all 5 already profiled in G2).
- **`OA FSTTCS'11` (`10.4230/LIPIcs.FSTTCS.2011.140` → `W2170745499`):** HTTP `200`, `cited_by_count=4`, **`4/4` returned**.
- **`S2 FSTTCS'11` (`DOI:10.4230/LIPIcs.FSTTCS.2011.140`):** HTTP `200`, **`7/7` returned**.
- **`arXiv API` (`all:"semilinear reachability" OR all:"1210.2972" OR all:"Petri Net Reachability Graphs"`):** HTTP `200`, `5` entries (`1210.2972v2` self, `2002.04841v1`, `2402.09185v2`, `2001.09966v3`, `2612.16994v1` *Reachability in 3-VASS Is PSPACE-Complete*).

### Key New Citers Checked (`PDFKit` Scans, 6 PDFs = **167 pp.**)

Regex: `darondeau|1210\.2972|lmcs-8\(4:9\)|mc_urg|open problem 5|semilinear reachability|reachability graph.*first[- ]order`.

1. **`arXiv:2007.14259` (2020, *Inductive Reachability Witnesses*, `439,242 B`, `45 pp.`, `133,010 ch`):** `2` hits (background cite + bib entry only). **CLEARED.**
2. **`arXiv:2402.09185` (2024, *Flattability of Priority Vector Addition Systems*, `897,528 B`, `24 pp.`, `86,472 ch`):** `1` hit (flattening for Priority VAS). **CLEARED.**
3. **`arXiv:2001.09966` (2020, *Flatness and Complexity of Immediate Observation Petri Nets*, `633,093 B`, `19 pp.`, `62,916 ch`):** `4` hits (IO/BIO nets complexity, not `MC_URG(FO(->*))`). **CLEARED.**
4. **`arXiv:2002.04841` (2020, *Optimal Label Splitting for Embedding an LTS...*, `294,903 B`, `18 pp.`, `46,859 ch`):** `1` hit (Springer book ref `Darondeau` only). **CLEARED.**
5. **`arXiv:1512.00482` / `10.1016/j.tcs.2016.07.006` (*Characterization and complexity results on jumping finite automata*, `468,716 B`, `37 pp.`):** `1` hit (bib `[10]` only). **CLEARED.**
6. **`arXiv:2108.02167` / `10.46298/fi.8340` (*Acyclic and Cyclic Reversing Computations in Petri Nets*, `1,423,841 B`, `24 pp.`, `68,081 ch`):** `1` hit (reversing Petri nets background). **CLEARED.**

### Key Abstracts & Metadata Checked (HAL JSON API & OpenAlex)

7. **`10.1145/2933575.2934552` (D'Osualdo, Meyer & Zetzsche, *LICS 2016*, *"First-order logic with reachability for infinite-state systems"* — FSTTCS'11 citer!):** full `804`-ch `OA` abstract + `search_web` confirm it characterizes which **graph monoids** yield decidable `FO[R]` across all valence systems over that monoid (ordinary VAS are undecidable; does NOT restrict Petri nets to semilinear reachability sets).
8. **`10.1016/j.tcs.2018.01.019` (`ABDL18`, *On the complexity of resource-bounded logics*):** full `1,233`-ch `OA` abstract (resource-bounded ATL/TL via VASS; Nottingham PDF returned `HTTP 403`, stopped cleanly).
9. **`tel-01094616` (Christophe Morvan, 2014 habilitation, *Familles de graphes de présentation finie, propriétés et applications*):** `HAL` JSON API abstract (survey/synthesis of regular graphs, Petri net reachability graphs, rational graphs; no mention of solving Open problem 5).
10. **`tel-03153209` (Asadi, 2021 PhD thesis)**, **`hal-05069404` (2025 French encyclopedia *Réseaux de Petri*)**, and **`hal-03183862` (PLDI'21 *Polynomial Reachability Witnesses via Stellensätze*)**: `HAL` JSON API abstracts — all orthogonal.
11. **Remaining clearly orthogonal citers (by title/venue):** BPMN verification (`ej.2021.25.2.135`), health access control (`cpe.5845`), object-valued Petri nets (`23209.2021.18.19`, `978-3-319-03967-1_13`), maintenance Petri nets (`amm.282.282`), biological nets (`Zahirazami'13`), `tel-01429092`, *Alpha Prolog* (`tap/CheneyMP16`), Gödel incompleteness (`s10817-015-9322-8`), lazy natural semantics (`ershov/Sanchez-GilHO14`), human-robot plans (`Brooks'18`), web testing (`s10270-018-0655-8`), safety-critical modeling (`IICIP'16`), `Penelle'15` thesis (`Ground stack tree rewriting`), `Li'17` thesis (`structured occurrence nets`), `CorpusId:61186900` (`Computational Aspects of Infinite-State Verification`, 2014).

## 3. Web Searches

1. `"semilinear reachability sets" ("Petri" OR "Darondeau" OR "Demri" OR "Morvan" OR "Open problem 5" OR "undecidable") 2012..2026` — confirms Open problem 5 statement; no resolution found.
2. `"MC_URG" OR "Petri Net Reachability Graphs: Decidability Status of First-Order Properties" (Leroux OR Schmitz OR Czerwinski OR Lasota OR Majumdar OR Alechina OR Asadi)` — no resolution found.
3. `"D'Osualdo" "Meyer" "Zetzsche" "First-order logic with reachability" "main result" OR "valence" OR "semilinear" OR "arXiv"` — confirms graph-monoid valence-system characterization, orthogonal to semilinear-reachability-set Petri nets.

## 4. Disclosed Residuals

1. **Unread paywalled / non-OA full texts:** `DMZ'16` (*LICS'16* `10.1145/2933575.2934552`, `mpi-sws` `404`; `OA` abstract + web summary checked), `ABDL'18` (*TCS*'18, Nottingham `403`, stopped cleanly; `OA` abstract checked), `Morvan'14` (`tel-01094616`), `Asadi'21` (`tel-03153209`), `hal-05069404`, `Penelle'15`, `Li'17`, `Zahirazami'13`, `Brooks'18`, `CorpusId:61186900` (`HAL` / `OA` abstracts checked where available).
2. **`OA LMCS/arXiv` `1/15` hidden row** (`cited_by_count=15`, `14` returned; `S2 LMCS 14/14` + `S2 FSTTCS'11 7/7` cover the graph).
3. **Fuzzy tails on `lefttosolve.com`:** `77` / `2,084` / `44` (top hits unrelated); `GH` issues `5/10` tail.
4. **`DBLP`:** skipped (Anubis PoW).
