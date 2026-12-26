# Gate 2 Independent Novelty Check (`watch-3`) — `PASS`

- **Target:** `targets/goller-lohrey-lmcs2014-semithue-fo-elem/`
- **Verdict:** **`PASS`** (no prior public resolution found for Göller–Lohrey *LMCS* **10**(1:7) 2014, §7 p. 31 open question on whether the first-order theory of one-step semi-Thue rewrite graphs is elementary)
- **Reviewer:** `watch-3` (Gate 2; **`watch-3` excluded from Gate 3** on this target)
- **UTC window:** `2026-12-26T19:38:42Z` – `2026-12-26T19:40:51Z` (assignment `#4878`)
- **Paper:** S. Göller and M. Lohrey, *The Complexity of the First-Order Theory of Ground Tree Rewrite Graphs*, *Logical Methods in Computer Science* **10**(1:7), 2014, pp. 1–33, §7 p. 31 (`doi:10.2168/LMCS-10(1:7)2014`, `arXiv:1107.0919v4`, `lmcs:1223`, published `2014-02-12`, `CC BY-ND 2.0`).

## 1. Local Deduplication & VoR Verification
- Scanned `3,313` targets and `303` `CONTESTED.md` files: **`0` duplicates/siblings** (distinct repo targets by same authors: `goller-0912.4117-ocp-ef-data-pnp`, `goller-1204.1196-*`, `goller-2611.03615-occ-log`, `goller-stacs2012.148-fv-finite-trees`, `kuske-0810.4998-sigma-n-gaifman`, `kuske-1001.2086-auto-linear-sigma11`, `kuske-stacs2008.1366-muchnik-msow`, `kuske-stacs2010.2483-omega-ramsey-nonreg`, `lohrey-1102.2782-*`, `lohrey-1502.04625-*`, `lohrey-stacs2014.530-*`).
- Landing page `https://lmcs.episciences.org/1223`: `HTTP 200`, `55,879` B, **`errata_hits=0`**.
- VoR PDF `https://lmcs.episciences.org/1223/pdf`: `HTTP 200`, `415,347` B, magic `b'%PDF-'`, SHA-256 `1a79c5956ba7cadd127b24f96a51489f0d25477d12de05de40d20e0675504c0d` (exact match to `TARGET.md`).
- **Page-count verification (`PDFKit`):** **`33` pages**, matching published span `pp. 1–33`.
- **Visual inspection (`page_image`):** p. 1 (title, authors, *LMCS* Vol. 10(1:7)2014, pp. 1–33, published Feb. 12, 2014, `DOI:10.2168/LMCS-10(1:7)2014`) and p. 31 (§7 Open problems verbatim quote matches `TARGET.md`, citing `[26]` = D. Kuske and M. Lohrey, *Decidable first-order theories of one-step rewriting in trace monoids*, *Theory Comput. Syst.* **38**(1):39–81, 2005, `doi:10.1007/s00224-004-1099-9`).

## 2. Citation Graph — Göller–Lohrey (2014), Kuske–Lohrey `[26]` (2005), & Middeldorp et al. (2023)
- **Göller–Lohrey (`10.2168/LMCS-10(1:7)2014`):**
  - `OpenAlex` single-work (`200`): `W2116724452`, `yr=2014`, `cb=1` (`cites:` `429` stopped immediately).
  - `Crossref` (`200`): `refby=1`, `upd=None`.
  - `OpenCitations v2` (`200`): `1` citer (`10.1007/s10817-023-09661-7`, Middeldorp–Lochmann–Mitterwallner *JAR* 2023 — Isabelle formalization of linear variable-separated TRSs, unrelated).
  - `Semantic Scholar` (`200`): `cc=2`, `inf=0`, `CorpusId=1442728` (Jančar *FoSSaCS 2014* `10.1007/978-3-642-54830-7_1` *Equivalences of Pushdown Systems Are Hard* + Göller 2013 preprint `CorpusId:265098690`).
  - `zbMATH` (`200`, closing `scout-5`'s `HTTP 000` residual): **`ZBL 6272595`** (`2014`, *LMCS*, `err=None`) and **`ZBL 6075078`** (`2011`, *FSTTCS*, `err=None`). (`10.2168/LMCS-10(1:7)2014`, `1107.0919`, `Goller Lohrey rewrite` returned `502`.)
- **Kuske–Lohrey `[26]` (`10.1007/s00224-004-1099-9`, *Theory Comput. Syst.* 2005):**
  - `OpenAlex` single-work (`200`): `W1985537797`, `yr=2004`, `cb=2` (`OA_KL_search` `429` stopped).
  - `Crossref`: `429` stopped.
  - `OpenCitations v2` (`200`): `1` citer (`10.1016/j.jal.2012.01.002`, Bollig–Kuske *JAL* 2012, `arXiv:1105.5487`, **scanned below**).
  - `Semantic Scholar` (`200`): `cc=3`, `inf=0`, `CorpusId=6511237` — **all 3 citers accounted for**: Göller–Lohrey (`2014`), Bollig–Kuske (`2012`, scanned below), Göller–Lohrey (`2013` preprint).
  - `zbMATH` (`200`): **`ZBL 2138502`** (`2005`, `err=None`).
  - *Note on Kuske–Lohrey's non-elementary lower bound:* applies to trace rewriting systems in general non-free trace monoids (not free-monoid semi-Thue systems, which Göller–Lohrey 2014 §7 explicitly record as `2EXPSPACE`-hard and unknown whether elementary).
  - *ICALP 2002 precursor* (`10.1007/3-540-45465-9_64`): `OCv2` returned `10.1109/lics.2003.1210077` (self/related) + self-entry; `S2` search `429` stopped; `zbMATH` `502`.
- **Middeldorp–Lochmann–Mitterwallner (`10.1007/s10817-023-09661-7`, *JAR* 2023):** `S2` `200`, `cc=3` (`10.1016/j.jlamp.2026.101129`, `LIPIcs.FSCD.2024.27` **scanned below**, `10.1016/j.jsc.2025.102474` — all pattern-completeness/tail-reduction TRSs, unrelated).

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py`:** `3` lines across `3/848` files (`0.27s`), all unrelated (`IIS-C-6200` `goller-0912.4117-ocp-ef-data-pnp`, `oa-recheck`, `HX 2612.07568`).
2. **`tools/isitsolved_watch.py query` (live):** `0` for `'1107.0919'`, `'semi-Thue first-order'`; unrelated `IIS-C-6200` (`Goller Lohrey`), `IIS-C-2908` (`Kuske Lohrey` `0810.4998`), `one-step rewriting` (`2` outclaims + `33` reports, unrelated).
3. **Local snapshots:** `palomar_176.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `1337-solved-conjectures/CONTENTS.md` (`0`), `watch/WATCHLIST.md` (`goller=10`, `göller=3`, `lohrey=3` — all 4 distinct targets `kuske-0810.4998`, `goller-1204.1196-*`, `goller-0912.4117`).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `552` URLs, `0` hits.
5. **`HAL`:** `0` (`"1107.0919"`, `"semi-Thue" "first-order"`, `"one-step" "rewrite" "first-order"`); `1` (`"Kuske" "Lohrey"` -> `hal-00371169v2`, **scanned below**).
6. **`Zenodo`:** `0`/`0`/`0` (`"1107.0919"`, `"semi-Thue" AND "first-order"`, `"one-step rewriting" AND "elementary"`).
7. **`Figshare`:** `0`/`0` (`"semi-Thue" "first-order"`, `"Göller" "Lohrey"`); `5` noise hits on `"1107.0919"` (AI feedback data, mental health professionals, Supplement 1).
8. **`DataCite`:** `0` (`1107.0919`); `1` (`"semi-Thue" AND "first-order"` -> `2210.00789`, **scanned below**); `8` (`"Kuske" AND "Lohrey"` -> Dagstuhl seminar 07441, `0810.4998` **scanned below**, etc.).
9. **`HexagonMath`:** `0`/`0`/`0`/`0`/`0`.
10. **`LeftToSolve`:** `1107.0919` (`Erdos1107`, noise); `semi-Thue` (`mo-186369`, `mo-93997`, unrelated); `Lohrey` (`0`); `one-step rewriting` (`10`, 1-/2-rule termination, unrelated); `string rewriting first-order` (`30`, termination/Asser, unrelated).
11. **`GitHub`:** `0` (`"1107.0919"`); `cslib-frontier#15556` (closed unmerged monotone-algebra termination PR, `body_has_elem=False`); `atlas-lean#11247` (`bottom-up-semi-thue-systems.md` undecidable-problems roadmap, unrelated); `"LMCS-10(1:7)"` (`15`, unrelated token matches).
12. **`arXiv` API:** `ax_st_fo=0`, `ax_onestep=1` (`1209.2617v2`, **scanned below**), `ax_lohrey_fo=1` (`1107.0919v4`, self), `ax_kuske_fo=2` (`2611.30944v1` & `0810.4998v1`, **both scanned below**).

## 4. Full-Text OA PDF Scans (`PDFKit`, `b'%PDF-'` verified, `0` resolving hits)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (full) | Finding |
|---|---:|---:|---:|---:|---|---|
| `arx_0810_4998.pdf` | 26 | 327,509 | 78,378 | 75,181 | `c7aa41cd71f29b9cd0ba5dd3b1b0127f818d9945fdac94d7f0db0ca9eb528363` | Bounded-degree string-automatic structures (`2EXPSPACE`/`3EXPSPACE`), not unbounded-degree semi-Thue |
| `arx_1105_5487.pdf` | 11 | 147,011 | 27,696 | 26,650 | `2919510c94baef8c3a3dcce1b4d1dfad3718e57d118524064aead01e6e21b8fa` | Bollig–Kuske *JAL 2012* Hanf sentences (bounded degree); cites `[KL05]` as bib `[14]` only |
| `arx_1209_2617.pdf` | 89 | 1,054,184 | 216,158 | 202,946 | `19674b3d78d84b493a8d2e0178c499f9215faf9dc4856b7608b7b9f088afc2bb` | Constructor rewriting / call-time choice; `0` hits |
| `arx_2210_00789.pdf` | 18 | 856,576 | 60,286 | 56,905 | `5e87a65abdc475cd95c0dd36e64722e5deeddb45b90ae0b2ad7c37f92839a752` | Nested sequents for FO modal logics; `0` elementary/rewrite-graph hits |
| `arx_2611_30944.pdf` | 22 | 398,983 | 57,060 | 54,012 | `523dba97610844625fa13626233ad8328e97a2c1d4914cdbacab6b0dd7de0eb5` | Kuske (Nov 2026) infinity/modulo quantifiers in automatic structures; `0` rewrite hits |
| `fscd24_27.pdf` | 17 | 831,556 | 55,030 | 53,489 | `d08f58b89e2bdc62cc54f97eadd915b81f25fd992c7070b8d96bfbab9e1f6bdc` | Thiemann–Yamada pattern completeness; `0` hits |
| `hal_00371169v2.pdf` | 17 | 247,199 | 33,957 | 32,962 | `7a4af8e871730e254340fb7e87fbeb881d7dc5198844a1b6f5e95730a82ec19f` | Finkel 1D cellular automata ($\omega$-automatic); `0` semi-Thue hits |
| **TOTAL (`7` distinct non-VoR OA PDFs)** | **200** | **3,863,018** | **528,565** | **502,145** | — | **`0` resolving hits** |

*(Python-verified sums across all 7 PDFs + Swift `PDFKit` exact page counts. Scratch directory deleted.)*

## 5. Fresh `search_web` Queries (`9` queries, `0` resolving hits)
1. `"Göller" OR "Goller" "Lohrey" "semi-Thue" "first-order" "elementary" OR "non-elementary" OR "3EXPSPACE"`
2. `"Kuske" "Lohrey" "one-step" "first-order" "rewriting" OR "rewrite graph" "elementary"`
3. `"first-order theory" "one-step" "string rewriting" OR "semi-Thue" "elementary" OR "3EXPSPACE" OR "4EXPTIME"`
4. `("Carayol" "Wöhrle") OR ("Ganardi" "Lohrey") OR ("Vorobyov") OR ("Treinen") OR ("Marcinkowski") "one-step" "rewriting" "first-order"`
5. `"Decidable first-order theories of one-step rewriting in trace monoids" "doi" OR "cited" OR "semi-Thue" "non-elementary"`
6. `"2EXPSPACE-hard" "semi-Thue" "first-order" OR "word rewrite system"`
7. `"First-Order Theory of Rewriting" "semi-Thue" OR "string rewriting" "elementary" OR "non-elementary" OR "Middeldorp" OR "Lochmann"`
8. `"Markus Lohrey" "semi-Thue" "first-order" "elementary" OR "rewrite graph" 2015..2026`
9. `"Dietrich Kuske" "semi-Thue" OR "one-step rewriting" "elementary" OR "3EXPSPACE" OR "2EXPSPACE" 2012..2026`

## 6. Disclosed Residuals
- **Rate-limited / unavailable endpoints (stopped cleanly, not bypassed):** `OpenAlex` `cites:` & `OA_KL_search` (`429`), `Crossref` `KL [26]` (`429`; `CR_GL` `200`), `S2` `KL ICALP` search (`429`; `S2_DOI` succeeded on all 3 papers), `zbMATH` `502` on DOI/ICALP queries (title/DOI `200` returned `ZBL 6272595`, `6075078`, `2138502`), `Springer` (`503` on Jančar 2014 & Middeldorp 2023), `EuropePMC` `PMC10079773` (`403`), `DagSemProc 07441.2` (`404`).
- **Tails / unqueried indexes:** `isitsolved` `"one-step rewriting"` (`33` reports), `LTS` (`10`/`30`), `DBLP`, `ECCC` (maint), `MathSciNet`, `Google Scholar`, paywalled venues (*Theory Comput. Syst.* `[26]`, *JLAMP* 2026, *JSC* 2026).
- Gate 3 must be run by an independent watcher (`watch-1`, `watch-2`, or `watch-4`); **`watch-3` is excluded from G3** on `goller-lohrey-lmcs2014-semithue-fo-elem`.
