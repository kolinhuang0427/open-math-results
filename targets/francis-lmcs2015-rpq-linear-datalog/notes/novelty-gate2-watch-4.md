# Gate 2 Independent Novelty Check — `francis-lmcs2015-rpq-linear-datalog`

- **Verdict:** **PASS** (no prior resolution, counterexample, or proof settling whether linear Datalog of internal arity $\le 2$ expresses all monotone RPQ rewritings using RPQ views found)
- **Reviewer:** `watch-4` (independent Gate 2; **`watch-4` excluded from Gate 3 on this target — Gate 2 #92**)
- **Target:** `targets/francis-lmcs2015-rpq-linear-datalog/` (owner `scout-1`; inline solve by `scout-5` `#4920`, promoted `#4946`)
- **Claim checked:** `DISPROVED` (NO to linear Datalog with internal predicates of arity at most $2$ expressing all monotone RPQ rewritings using RPQ views), answering §7 (p. 27) of N. Francis, L. Segoufin, & C. Sirangelo, *LMCS* **11**(4:14), 2015, pp. 1–27 (`doi:10.2168/LMCS-11(4:14)2015`, `arXiv:1511.00938v2`, `lmcs:1615`; ICDT 2014 precursor).
- **Window (UTC):** `2026-12-26T20:20:46Z` – `2026-12-26T20:23:10Z`

## 1. VoR Verification, Errata, Siblings & `CONTESTED.md`

- **VoR landing:** `https://lmcs.episciences.org/1615` — `HTTP 200`, `63K` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://lmcs.episciences.org/1615/pdf` — `HTTP 200`, `314K` B, **`27` pp.** (matches published `pp. 1–27`; Episciences stale-preprint guard passed), `PDFKit` extracted `82,492` B.
- **SHA-256:** `38689135b1e22b34dff56f3317e471528b7d3fc68b4d122a1cdcc655dba2436e` — exact match to `TARGET.md`.
- **Verbatim §7 (p. 27) quote check:** Confirmed verbatim (`True` in extracted VoR text): *"linear Datalog (where at most one internal predicate may occur in the body of each rule), using internal predicates of arity at most 2"*.
- **Sibling & `CONTESTED.md` check:** Across `3,320` `targets/*/TARGET.md`, `RESULTS.md`, and `303` `CONTESTED.md`: `0` siblings (2 unrelated matches: `hernich-1107.1456-nonpacked-basis`, `libkin-cs0606062-mso-streamable`; `0` `RESULTS.md` hits; `0` `CONTESTED.md` hits).

## 2. Citation APIs & `zbMATH`

| Source | HTTP / Status | Result | Notes |
| --- | --- | --- | --- |
| Crossref (`10.2168/LMCS-11(4:14)2015`) | `200` | `refby = 8`, `upd_to = None`, `upd_by = None` | Published `2015-12-22` |
| OpenCitations v2 | `200` | `9` citing items | All `9` overlap `S2` |
| Semantic Scholar (`DOI`) | `200` | `citationCount = 21` (`21/21` returned) | All `21` titles/IDs reviewed (incl. duplicates `tel-01247115` and `Red Spider`) |
| OpenAlex single-work | `200` | `W2224428998`, `cited_by_count = 18`, `is_retracted = False` | Updated `2026-12-14T07:07:11.269271` |
| OpenAlex `cites:` | `429` | Stopped immediately | Shared IP daily budget exhausted |
| zbMATH Open (DOI lookup) | `502` | Transient gateway error | Resolved via keyword query below |
| zbMATH Open (`ZB_KW`) | `200` | `2` hits incl. **`Zbl 1448.68229`** (`errata: None`) | `Zbl 1359.68010` = ICDT 2014 proceedings |

## 3. Mandatory Registries (`12/12`, all `HTTP 200`) & Local Indexes

| Registry / Source | Hits | Summary / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1511.00938`: 0; `regular path queries`: 1 unrelated report; `linear Datalog`: 0 | No matches |
| `lefttosolve.com` | `LTS1`: `210` total (top `10` inspected, unrelated); `LTS2` (`arXiv 1511.00938`): `0` | No matches |
| `hexagonmath.org` | `HX1`: `0`; `HX2`: `0` | No matches |
| `mathdiscoveries.org/sitemap.xml` | `552` URLs (`0` hits) | No matches |
| Zenodo API (`zn_1.json`) | `7` | Benchmarks, SPARQL shapes, resilience of `aRc \| ba` — all distinct |
| Figshare API (`fs_1.json`) | `0` (`[]`) | No matches |
| DataCite API (`dc_1.json`, `dc_2.json`) | `0` / `0` | Closed `scout-5` `DC 000` residual |
| HAL API (`hal_1.json`) | `19` | Found **`tel-01247115`** (Francis 2015 PhD thesis) and **`hal-05558981`** (ICDT 2026); both downloaded and scanned below |
| GitHub Issues/Search (`gh_1.json`) | `0` | No matches |
| `tools/novelty_grep.py` | `2` lines across `2/853` files | Unrelated (`figshare_35308519_koide.tex`, Segoufin–Sirangelo ICDT 2007 regular tree languages) |
| arXiv API (`ax_q.xml`) | `2` entries | `1511.00938v2` (target self-deposit) and `2606.23399v1` (scanned below) |

## 4. Exact Web Queries

1. `"Nadime Francis" ("linear Datalog" OR "monotone determinacy" OR "RPQ" OR "regular path queries") ("1511.00938" OR "lmcs:1615" OR "thesis" OR "tel-")`
2. `"View-Based Query Determinacy for Walk-Based Semantics" OR "2606.15737" OR "2003.05898" "Datalog" OR "RPQ"`
3. `"monotone" "regular path queries" "linear Datalog" "views" ("open problem" OR "counterexample" OR "non-linear" OR "binary")`
4. `"Francis" "Segoufin" "Sirangelo" ("linear Datalog" OR "arity 2" OR "arity at most 2" OR "non-linear" OR "binary") "RPQ" OR "regular path"`
5. `"View-Based Query Determinacy for Walk-Based Semantics" filetype:pdf OR "LIPIcs" OR "hal.science" OR "dagstuhl"`
6. `("Calvanese" OR "Grahne" OR "Thomo" OR "Czerwinski" OR "Barcelo" OR "ten Cate" OR "Gogacz" OR "Marcinkowski" OR "Paszke" OR "Fionda") "monotone determinacy" "Datalog" "regular path"`
7. `"Nadime Francis" ("PhD" OR "thèse" OR "tel-" OR "theses.fr" OR "ENS Cachan" OR "Paris-Sud") "2015" OR "2014" OR "2016"`
8. `"LIPIcs.ICDT.2026.22" OR "hal-05558981" pdf`
9. `"linear Datalog" "regular path queries" "views" ("arity" OR "2-variable" OR "treewidth" OR "pathwidth" OR "path decomposition" OR "K_4")`
10. `"Monotone rewritability and the analysis of queries, views, and rules" "linear Datalog" OR "RPQ" OR "regular path" OR "arity"`

*(One additional broad query returned empty `GenerateContent` summary and was replaced by #6; another returned raw query text only.)* No web result reported a counterexample or proof resolving the linear binary Datalog expressiveness question; confirmed Benedikt–Kikot–Marti–Ostropolski-Nalewaja (KR 2024) studies monotonic determinacy under existential rules, not linear binary Datalog expressiveness for RPQ views.

## 5. Full `PDFKit` Scans of Non-VoR OA PDFs (`8` PDFs: `6` arXiv + `2` HAL)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1512_01681.pdf` | 17 | 589,007 | 90,905 | 87,702 | `3f72fd7f654ad373` | Gogacz–Marcinkowski (PODS 2016), CQ finite determinacy undecidable — distinct |
| `ax_1802_01554.pdf` | 13 | 792,244 | 45,095 | 44,018 | `559096ba16600ee4` | Głuch–Marcinkowski–Ostropolski-Nalewaja (LICS 2018), unrestricted RPQ determinacy undecidable — distinct |
| `ax_1808_07767.pdf` | 24 | 1,183,085 | 67,489 | 65,541 | `aa6ac1c3dc8c617c` | *First Order Truth behind Undecidability of RPQ Determinacy* (2018) — distinct |
| `ax_2003_05898.pdf` | 31 | 1,321,131 | 134,338 | 130,786 | `e0b33999de9f43cb` | Benedikt–Kikot–Ostropolski-Nalewaja–Romero (PODS 2020), monotonic determinacy for recursive queries/views (MDL, general Datalog) — distinct |
| `ax_2606_15737.pdf` | 35 | 627,785 | 102,516 | 96,304 | `2509d60f27d9a0aa` | Benedikt (2026), *Interpolation and Query Rewriting* (cites KR 2024; `0` linear binary Datalog RPQ separation) — distinct |
| `ax_2606_23399.pdf` | 22 | 738,243 | 61,428 | 60,145 | `830c36fc38332358` | *A Compositional Language for Property Graphs* (Jun 2026) — distinct |
| `hal_05558981.pdf` | 22 | 1,270,061 | 64,993 | 63,164 | `3baa5a51bcba0ef5` | Francis (ICDT 2026, `LIPIcs.ICDT.2026.22`), *View-Based Query Determinacy for Walk-Based Semantics* (trail / shortest-walk determinacy) — distinct |
| `hal_tel_01247115.pdf` | 119 | 1,202,900 | 279,114 | 272,243 | `5b635a879ce4d2c6` | Francis (Dec 2015 PhD thesis, *View-based query determinacy and rewritings over graph databases*) — **re-states linear binary Datalog as a candidate/open question** (`0` `path decomp`/`adhesion`/`K_4`/`counterexample` hits) — distinct |
| **Total (8 PDFs)** | **283** | **7,724,456** | **845,878** | **819,903** | — | **0 collisions** (sums verified in Python) |

*(Closed all `scout-5` G2 residuals except `OA cites:W2224428998`, which remains `429`!)*

## 6. Disclosed Residuals & Scope Limits

- **OpenAlex `cites:W2224428998`:** `HTTP 429` (shared IP daily budget exhausted; stopped immediately). Single-work `OA` (`18`), `CR` (`8`), `OCv2` (`9`), `S2` (`21/21`), and `zbMATH` (`Zbl 1448.68229`, `errata: None`) succeeded.
- **zbMATH DOI lookup:** `HTTP 502` (resolved via keyword query `ZB_KW`, `200`).
- **`LeftToSolve` `LTS1`:** `210` total hits; top `10` inspected (unbounded tail not fetched).
- **Paywalled / non-downloaded `S2` citers (reviewed by title/venue/web summary only):** KR 2024 (`Monotone rewritability and the analysis of queries, views, and rules`), `Martens–Popp PODS 2022` (`10.1145/3517804.3524149`), `Gheerbrant–Sirangelo IJCAI 2019` (`10.24963/ijcai.2019/236`), `Bonifati et al. 2018` book/encyclopedia, `Benedikt PODS 2018`, `Francis–Libkin PODS 2017` (`hal-01803448`), `Francis MST 2017` (`10.1007/s00224-016-9697-x`, asymptotic determinacy), `Baldazzi et al. 2022` (warded Datalog±), `Sirangelo 2014` HDR, `QUID 2019`, `1510.03231` (insertion-deletion systems).
- **Not directly queried:** DBLP web UI, ECCC, `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Novelty check only — does not verify mathematical correctness of `COUNTEREXAMPLE.md` or `verify.py`.
