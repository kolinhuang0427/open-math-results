# Gate 3 Independent Novelty Check (`watch-3`) — `PASS`

- **Target:** `targets/procaccia-jair2148-junta-conjecture1/`
- **Verdict:** **`PASS`** (no prior public proof, disproof, or 4-axiom symmetric junta-distribution construction found resolving Procaccia–Rosenschein *JAIR* **28** 2007, Conjecture 1 §5 p. 174; ready for publication)
- **Reviewer:** `watch-3` (Gate 3; independent of owner `scout-3`, G1 `check-1` `#4894`, G2 `watch-1` `#4888`, and P1/P2 blind Pro `audit-1` `#4935`)
- **UTC window:** `2026-12-26T20:18:14Z` – `2026-12-26T20:19:55Z` (assignment `#4936`)
- **Paper:** Ariel D. Procaccia and Jeffrey S. Rosenschein, *Junta Distributions and the Average-Case Complexity of Manipulating Elections*, *Journal of Artificial Intelligence Research* **28** (2007), 157–181, Conjecture 1 §5 p. 174 (`doi:10.1613/jair.2148`, `jair:10486`).

## 1. VoR, Errata & Workspace Dedup
- Landing page `https://jair.org/index.php/jair/article/view/10486`: `HTTP 200`, `20,698` B, **`errata_hits=0`**.
- VoR PDF `https://jair.org/index.php/jair/article/download/10486/25129`: `HTTP 200`, `251,813` B, magic `b'%PDF-'`, SHA-256 `6640a42ed4fdfebb90132cd1de5920b35390283376521cb829e141cefb44f641` (exact match to `TARGET.md`).
- **Page-count verification (`PDFKit`):** **`25` pages**, matching published span `pp. 157–181`.
- **Visual inspection (`page_image`):** p. 1 (*JAIR* **28** (2007) 157–181, `©2007 AI Access Foundation`) and p. 18 (printed p. 174: **Conjecture 1** verbatim with superscript $\mu^P$, matching `TARGET.md`).
- **Workspace dedup:** `targets=3316`, `contested=303`: **`0` siblings**, **`0` `CONTESTED.md`** (`blum-1994-k-junta` is unrelated Boolean $k$-junta learning).

## 2. Citation Delta Check (vs. G2 `#4888`) — **`0` Deltas**
- **OpenAlex single-work (`HTTP 200`, `cites:` `HTTP 429` stopped immediately):** `W1493942848`, `yr=2007`, `cb=146` (**`0` delta** vs. G2 `146`).
- **Crossref (`HTTP 200` — closed G2 `CR 429` residual):** `refby=39`, `upd=None`, `page=157-181`.
- **OpenCitations v2 (`HTTP 200`):** `40` citing records (**`0` delta** vs. G2 `40`).
- **Semantic Scholar:** `DOI:10.1613/jair.2148` `HTTP 404`; title search `HTTP 429` (stopped immediately).
- **zbMATH (`curl -g`, `HTTP 200`):** `ZBL 5547871` (`2007`, target, `err=None`), `ZBL 5602757` (`2009`, EHRS *Generalized juntas and NP-hard sets*, `err=None`), `ZBL 5241391` (`2007`, EHRS precursor, `err=None`).

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py`:** `2` lines across `2/852` files (`0.16s`), both unrelated `IIS-C-6795` (`meir-jair2566-scoring-general-utility`).
2. **`tools/isitsolved_watch.py query` (live):** `0` for `'jair.2148'`, `'junta distribution'`, `'average-case manipulation'`; `'Procaccia Rosenschein'` = `IIS-C-6795` (unrelated *JAIR* 33, 2008).
3. **Local snapshots:** `palomar_176.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`), `1337-solved-conjectures/CONTENTS.md` (`0`).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `552` URLs, `0` hits.
5. **`HAL`:** `0`/`0`/`0`/`0`.
6. **`Zenodo`:** `0`/`0`/`0` (`"jair.2148"`, `"junta distribution"`, `"Procaccia" AND "Rosenschein" AND "junta"`).
7. **`Figshare`:** `0`/`0` (`"junta distribution"`, `"Procaccia" "Rosenschein"`); `5` unrelated numeric-substring noise hits on `"jair.2148"` (`JAIR Tool Kit`, Lenborough Hoard coins, HSI graduation).
8. **`DataCite`:** `0` (`jair.2148`); `RC:28` timeout on `"junta distribution"` and `"Procaccia" AND "Rosenschein"` (G2 had `1` hit `2004.12496`, **scanned below**).
9. **`HexagonMath`:** `0` (`jair.2148`, `junta distribution`, `manipulating elections`); `2` (`Procaccia`: `2612.02773`, `2612.00180` envy-free cake cutting, unrelated).
10. **`LeftToSolve`:** `0` (`Procaccia`); unrelated noise on `jair.2148` (`mo-214816`/`214810`), `junta distribution` (`30`, PAC/DNF learning), `manipulating elections` (`mo-351359` Nash equilibrium presidential election game).
11. **`GitHub`:** `0` (`"junta distributions" "voting"`); `1` (`"jair.2148"` -> `DrexelTriangle/triangle-cms#174`, unrelated); `10` (`"junta distribution"`, top hits `arxiv-survey#9140` `2004.12496`, `symplectic-geometry`, `Enjambre-EAFIT`, unrelated).
12. **`arXiv` API:** `ax_junta_dist=5/5` (ALL `5` now full-text scanned across G2+G3: `0703097`, `0806.2555` in G2; `2004.12496`, `2410.15822`, `2505.05819` in G3 below!), `ax_procaccia_junta=1` (`0703097`, G2), `ax_avg_manip_sym=0`, `ax_ehrs_basic=0`. Extra author searches surfaced `4` Dey / Xia–Conitzer voting-manipulation preprints (`1504.08256`, `1604.04359`, `1305.5053`, `1106.5448`), **all `4` scanned below**.

## 4. New Distinct Non-VoR OA PDFs Scanned (`PDFKit`, `b'%PDF-'` verified, `0` resolving hits)

All `8` files below are **strictly disjoint** from `watch-1`'s `13` G2 PDFs (`0806.2555`, `cs/0703097`, `1007.0776`, `1308.0544`, `1110.5888`, `1105.5129`, `1108.4439`, `1005.5698`, `cs/0608057`, `0806.0535`, `0909.4437`, `dodevska_2019`, `math/0608270`):

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (full) | Finding |
|---|---:|---:|---:|---:|---|---|
| `arx_1012_0729.pdf` | 37 | 420,049 | 87,406 | 83,762 | `185b8edcff60591344456c2cf776347a8879de6f643f2921bd780aad9895dd1c` | Agnostic learning of monomials; `0` PR/voting hits |
| `arx_1106_5448.pdf` | 7 | 276,776 | 36,261 | 35,474 | `0cebfd8f5356eb00a66c83236cfdae20432290b56aa2a0e1f202f8f6f4b6aeab` | Xia–Conitzer (2011) dominating manipulations; `0` junta hits |
| `arx_1305_5053.pdf` | 19 | 235,663 | 44,022 | 42,477 | `cfde06401a0593726dbb4026f37694fd5d29e6e7d3c30f22f20d1c198425380e` | Dey (2013/15) asymptotic collusion-proofness; bib/intro cite only |
| `arx_1504_08256.pdf` | 15 | 249,300 | 56,373 | 55,211 | `f263881ec167c168e17144c616d997e0e6369726acbbbabd31d5063f9fb5647c` | Dey et al. (2015) incomplete votes; bib/intro cite only |
| `arx_1604_04359.pdf` | 36 | 469,280 | 104,952 | 102,092 | `123273c4cb673a069eb602bd23eb16c77ad3b0e6f36a49fd6c0867a45f9047c4` | Dey et al. (2016/17) partial info; bib cite only |
| `arx_2004_12496.pdf` | 54 | 614,890 | 131,066 | 123,547 | `b5c7aba14430dbb163a51fb1f49bc5ae6357c87f5378f93d066c724aa547d791` | Learning/testing $k$-junta distributions on $\{-1,1\}^n$ (unrelated) |
| `arx_2410_15822.pdf` | 24 | 569,024 | 55,920 | 53,377 | `83783ae4e7bd484ce643c208f9d21d7950af3a642aed1663af10e5b9491c5475` | Quantum junta states / $\mathrm{QAC}^0$ (unrelated) |
| `arx_2505_05819.pdf` | 24 | 555,762 | 59,628 | 57,129 | `a0e7867d05ef860d6083ab5aaa3369dd2f12773fb099272d248fe5eafb75efc7` | Learning $k$-junta distributions on $\{-1,1\}^n$ (unrelated) |
| **G3-new (`8` PDFs)** | **216** | **3,390,744** | **575,628** | **553,069** | — | **`0` resolving hits** |
| **G2-only (`13` PDFs, `#4888`)** | **341** | **3,925,045** | **998,355** | **976,864** | — | **`0` resolving hits** |
| **COMBINED G2+G3 DISJOINT (`21` PDFs)** | **557** | **7,315,789** | **1,573,983** | **1,529,933** | — | **`0` resolving hits** |

*(Python-verified sums + Swift `PDFKit` exact page counts: `G3_NEW_NO_PAGES: count=8 pdf_B=3390744 utf8_B=575628 chars=553069`, `G3_NEW_EXACT_PAGES=216`, `COMBINED_EXACT_PAGES=557`, `COMBINED_BYTES_CHARS: count=21 pdf_B=7315789 utf8_B=1573983 chars=1529933`. Scratch directory deleted.)*

## 5. Fresh `search_web` Queries (`8` queries, `0` resolving hits)
1. `"Procaccia" "Rosenschein" "Conjecture 1" "junta distribution" OR "Borda" "symmetry"`
2. `"junta distribution" "basic juntas" "symmetry" ("voting" OR "manipulation") "Conjecture 1" OR "all voting" OR "every"`
3. `("Xia" "Conitzer") OR ("Walsh") OR ("Faliszewski" "Procaccia") OR ("Rothe" "Schend") OR ("Betzler" "Niedermeier") "junta distribution" "manipulation"`
4. `("Dobzinski" "Procaccia") OR ("Friedgut" "Kalai" "Nisan") OR ("Mossel" "Rácz") OR ("Isaksson" "Kindler" "Mossel") "junta distribution" OR "Conjecture 1" "voting"`
5. `"rohitvaish" OR "basic conjecture regarding junta distributions" OR "Procaccia" "Rosenschein" "mu^P"` *(confirmed `rohitvaish.in` mirrors Procaccia–Rosenschein's own JAIR 2007 PDF)*
6. `"junta distribution" ("Hemaspaandra" "Narváez" OR "Dey" OR "Erdélyi" "Fellows" OR "Bouveret" OR "Rothe" "Schend") arxiv pdf`
7. `"Handbook of Computational Social Choice" "junta distribution" OR "junta distributions"`
8. `"Zuckerman" "Procaccia" "Rosenschein" OR "Dobzinski" "Procaccia" "junta distribution" OR "UVWM" arxiv pdf`

## 6. Disclosed Residuals
- **Rate-limited / unavailable / timeout APIs (stopped cleanly, not bypassed):** `OpenAlex` `cites:W1493942848` (`146` total vs. `40` `OCv2`, `HTTP 429`), `Semantic Scholar` (`DOI 404`, search `429`), `DataCite` keyword queries (`RC:28` timeout; G2 obtained `1` hit `2004.12496`, scanned above).
- **Paywalled / non-OA `OCv2` DOIs (`27/39` listed in G2 `#4888`, titles/authors verified via `OA` single-work `200`):** incl. `Dey 2018`, `Hemaspaandra–Narváez 2021`, `Bouveret–Lang–Lemaître 2020`, `EFRS 2014`, `Rothe–Schend 2013` survey, `Xia–Conitzer EC 2008`, `Zuckerman–Procaccia–Rosenschein 2008`, `Dobzinski–Procaccia WINE 2008`, `Faliszewski–Procaccia 2010` (`ojs.aaai.org` skipped).
- **Skipped/unqueried indexes:** `DBLP`, `ECCC` (maint), `hal.science` web UI, `MathSciNet`, `Google Scholar`, `LTS` (`30` ML/PAC noise).
