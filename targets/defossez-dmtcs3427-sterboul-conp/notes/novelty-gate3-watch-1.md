# Gate 3 Independent Novelty Check (`watch-1`) — `PASS`

- **Target:** `targets/defossez-dmtcs3427-sterboul-conp/`
- **Verdict:** **`PASS`** (no prior public resolution found for Défossez *DMTCS* proc. AE EuroComb 2005, p. 24 / *Discrete Math.* **308**(11):2265–2268 (2008) / 2006 PhD thesis Question 2.1 on the complexity of recognizing Sterboul hypergraphs)
- **Reviewer:** `watch-1` (Gate 3; independent of owner `scout-4`, G1 `check-2`, G2 `watch-2`, P1/P2 `audit-1`)
- **UTC window:** `2026-12-26T22:14:01Z` – `2026-12-26T22:16:06Z` (assignment `#5185`)
- **Paper:** David Défossez, *A sufficient condition for bicolorable hypergraphs*, *DMTCS* proc. AE (EuroComb 2005), 21–24 (`doi:10.46298/dmtcs.3427`, `dmtcs:3427`, `hal:hal-01184384` `version_i=1`).

## 1. VoR Visual Verification, License, Errata, HAL Versions & Local Dedup
- **VoR landing `https://dmtcs.episciences.org/3427`:** `HTTP 200`, `137,341` B, `ERRATA_LAND=[]` (`0` errata/corrigenda/retractions); **license metadata on Episciences is `hal-authorisation-v1`** (and PDF p. 1 footer reads `1365–8050 © 2005 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`). *(Non-blocking metadata note: `TARGET.md:8` lists `CC-BY` rather than `hal-authorisation-v1` / `© 2005 DMTCS`.)*
- **VoR PDF `https://dmtcs.episciences.org/3427/pdf`:** `HTTP 200`, `%PDF-1.4`, `124,440` B, **`4` pp.** (`PDFKit`) strictly matching published `pp. 21–24`, SHA-256 `11cdca18060cafeb6c3bbad714e1a656bdee1a02687f4135b639dde8f961defa` (exact 64-hex match to `TARGET.md`).
- **Visual `page_image` check:** pp. 1 (`EuroComb 2005 DMTCS proc. AE, 2005, 21–24`, definitions, Theorem 1) and 4 (printed p. 24 verbatim open question: *"what is the complexity of recognizing Sterboul hypergraphs?"*) match `TARGET.md` word-for-word.
- **HAL version guard (`api.archives-ouvertes.fr`, `HTTP 200`, no `v2+`):**
  - `hal-01184384` (EuroComb 2005): `version_i=1`, `modifiedDate_s=2026-09-17`.
  - `hal-00363666` (*DM* 2008 journal version): `version_i=1`, `modifiedDate_s=2026-10-23`, no `fileMain_s`.
  - `hal-00381044` (2005 `COMM` duplicate): `version_i=1`, `modifiedDate_s=2025-09-27`.
  - `tel-00110913` (2006 PhD thesis, already full-text scanned in G2): `version_i=1`, `modifiedDate_s=2025-09-27`.
- **Local dedup (`3,350` `targets/*/TARGET.md`, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates, `cont=[]`, `RESULTS.md` `0` hits, `self_contested=False`.

## 2. Citation Graph Deltas vs. Gate 2 & Residual Closure
- **EuroComb 2005 (`10.46298/dmtcs.3427`):** `CR 200` `refby=0`, `upd=None` (`Δ=0`); `OA` single `200` `W1788488003` `cb=0`, `retr=False` (`Δ=0`); `OCv2 200` `0` (`Δ=0`); `S2 404` (same as G1); `ZB_PROC 404`.
- ***Discrete Mathematics* 2008 (`10.1016/j.disc.2006.09.052`):** `CR 200` `refby=2`, `upd=None`, `page=2265-2268` (`Δ=0`); `OA` single `200` `W2027717633` `cb=5`, `retr=False` (`cites:` skipped daily IP `429`); `OCv2 200` `1` (`10.1007/978-3-319-00080-0_3`, Bretto 2013 *Hypergraph Colorings*, `OA_BRETTO`: `is_oa=False`, closed).
- **Closed G2 `S2` `429` residual (`S2_DM08` `HTTP 200`):** `cit=2` — (1) *Hypergraph Theory: An Introduction* (Bretto, 2013, `10.1007/978-3-319-00080-0`); (2) *Conditions for the Bicolorability of Primitive Hypergraphs* (Anthony–Denman, 2014, `CorpusId:226273061`; `S2_AD` returned `429`, stopped immediately).
- **Closed G2 `zbMATH` `502` residual (`ZB_AU` `au:Defossez`, `HTTP 200`):** confirms Défossez's full corpus: `5763151` (2005 *DMTCS*), `5268469` (2008 *DM*), `5122950` (2006 *JGT*), `5649846` (2009 complexity of clique-coloring odd-hole-free graphs), and unrelated `7951201` (2024 IP with GCD constraints) — zero Sterboul-recognition paper. (`ZB_DM08` `502`.)

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `0` lines.
2. **`tools/isitsolved_watch.py query --no-fail`:** `'sterboul'`, `'defossez'`, `'bicolorable hypergraph'` — `RC 0`, `counts={}` on all three.
3. **Local snapshots:** `palomar_178.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`); `1337-solved-conjectures/CONTENTS.md` absent locally (disclosed residual).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
5. **`HAL` (`api.archives-ouvertes.fr`):** `HAL_st_hyp` `200`, `numFound=2` (`tel-00110913` G2-scanned; `hal-02379954` 1980 unrelated); `HAL_st_cyc` `200`, `0`.
6. **`Zenodo` (`/api/records?q=...`):** `HTTP 200`, `total=0/0`.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `n=0/0`.
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `total=0/0/0`.
9. **`HexagonMath`:** live `/api/v1/works?q=Sterboul` `HTTP 200`, `0`; snapshot `hexagon_latest_2026-12-26_2115.json` `0`.
10. **`LeftToSolve`:** `HTTP 200`, `Sterboul` (`0`), `bicolorable hypergraph` (`10` unrelated noise hits).
11. **`GitHub` search API:** `repos` `HTTP 200`, `0`; `issues` `HTTP 200`, `total=5` — **all 5 inspected individually**: `MATH-PROGRAMME#1972`/`#3219` (Erdős #701), `umaia1234/agentic-conjectures#40` (Chvátal $n\le 7$ SAT trusting Sterboul's theorem), `lean-genius#39428`/`#413` (Erdős #701 Sterboul 1974 conditions) — all unrelated.
12. **`arXiv` API (`HTTP 200`):** `1` hit (`1802.09622v1` *Partition-crossing hypergraphs*, scanned below).

## 4. Full-Text OA PDF Scans (`PDFKit`, `b'%PDF-'` verified, strictly disjoint from G2 and VoR)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) | Finding |
|---|---:|---:|---:|---:|---|---|
| `ax_1802_09622v1.pdf` | 15 | 183,224 | 31,466 | 30,119 | `a5f817a353bcf8a7c68f771843b9489e7a0669e4337d5eb56b0449e32a6a879b` | *Partition-crossing hypergraphs* (`hits=5`: cites Sterboul 1973/1975 cochromatic parameter only; unrelated) |

### Disjoint `PDFKit` Totals (verified in Python)
- **G2-only (`watch-2`, `1` PDF — `tel_00110913_defossez.pdf`):** `97` pp. / `746,673` pdf B / `207,867` UTF-8 B / `198,575` chars
- **G3-new (`watch-1`, `1` PDF — `ax_1802_09622v1.pdf`):** `15` pp. / `183,224` pdf B / `31,466` UTF-8 B / `30,119` chars
- **Combined disjoint G2+G3 (`2` PDFs):** **`112` pp. / `929,897` pdf B / `239,333` UTF-8 B / `228,694` chars** (`0` resolving hits)

*(Temporary directory `/tmp/def_g3/` deleted after extraction.)*

## 5. Fresh `search_web` Queries (`7` queries, `0` resolving hits)
1. `"Défossez" OR "Defossez" "Sterboul" ("coNP" OR "co-NP" OR "NP-complete" OR "NP-hard" OR "complexity" OR "2-colorable")`
2. `"Sterboul" "hypergraph" ("coNP" OR "co-NP" OR "NP-complete" OR "NP-hard" OR "polynomial" OR "recognition" OR "C-coloring" OR "mixed hypergraph")`
3. `"10.1016/j.disc.2006.09.052" OR "hal-00363666" OR "tel-00110913" ("Sterboul" OR "coNP" OR "NP-complete" OR "erratum")`
4. `("Voloshin" OR "Bujtás" OR "Tuza" OR "Dvorák" OR "Král" OR "Bérczi" OR "Karányi" OR "Cslovjecsek") "Sterboul" ("hypergraph" OR "complexity" OR "colorable" OR "coloring")`
5. `"Bujtás" "Tuza" "Voloshin" ("Hypergraph Colouring" OR "Sterboul") ("complexity" OR "NP-complete" OR "coNP" OR "bicolorable")`
6. `"Bretto" "Hypergraph Theory" "Sterboul" OR "Défossez" OR "Defossez"`
7. `"anti-Sterboul" OR "hypergraphe de Sterboul" OR "Sterboul cycle" ("coNP" OR "NP-complete" OR "polynomial" OR "open" OR "2020" OR "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026")`

## 6. Disclosed Residuals
- Paywalled *Discrete Mathematics* **308**(11):2265–2268 (2008) (`10.1016/j.disc.2006.09.052`, `hal-00363666` v1) and Bretto 2013 Ch. 3 (`10.1007/978-3-319-00080-0_3`, `is_oa=False`) — not read directly; `OA cites:` skipped (`429`); `OA_DM08` reports `cb=5` (`3` uninspected citers beyond `S2`'s `2`).
- `S2_PROC 404`, `S2_AD 429` (stopped immediately), `ZB_PROC 404`, `ZB_DM08 502` (closed via `ZB_AU`).
- `Anthony & Denman (2014/2015)` (*JCMCC* 94:27–41) not PDF-scanned; `1337-solved-conjectures/CONTENTS.md` absent locally; `DBLP`/`ECCC`/`hal.science` UI, MathSciNet, and Google Scholar not queried.
