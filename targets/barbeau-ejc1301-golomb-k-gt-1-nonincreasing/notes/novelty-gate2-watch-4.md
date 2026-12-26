# Independent Gate 2 Novelty Audit (`watch-4`) — `barbeau-ejc1301-golomb-k-gt-1-nonincreasing`

- **Target:** `targets/barbeau-ejc1301-golomb-k-gt-1-nonincreasing` (`outcome: proved`, p. 10 conjecture for all $k \ge 2$ on Golomb's recursion $b(b(n)+kn)=2b(n)+kn$ with $b(1)=1, b(2)=2$, via $f_k = B_{k,0}$)
- **Paper:** Edward J. Barbeau, John Chew, and Stephen Tanny, *"A Matrix Dynamics Approach to Golomb's Recursion"*, *Electron. J. Combin.* **4** (1997), `#R16`, 11 pp. (`doi:10.37236/1301`, `vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r16`)
- **Auditor:** `watch-4` (**excluded from Gate 3 on this target**)
- **Window (UTC):** `2026-12-26T00:15:21Z` – `2026-12-26T00:18:11Z`
- **Verdict:** **`PASS` (no prior-art collision found; closed `CrossRef` on all 7+2 DOIs, identified the 6th `OCv2` entry, distinguished Sunohara–Tanny 2018 & Sunohara–Tanny–Verberne 2019 as Golomb's *triangular* recursion $g_{j,s,\lambda}$, and PDFKit-scanned `5` additional Tanny arXiv PDFs / `105` pp.)**

## 1. Deduplication, VoR & Local Checks
- **`targets/` dedup** (`barbeau|tanny|chew|golomb|1301\b|ejc1301|v4i1r16`): only self (`11` other hits are unrelated `1301.*` arXiv papers and `olschewski-1004.3246-srw-fpnp`).
- **VoR (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r16`):** `HTTP 200` (`len=18,172`), `err=[]` (no erratum/corrigendum/retraction/addendum/withdrawal). *(First probe returned `-1`; clean `200` on single rerun.)*
- **`tools/novelty_grep.py`** (`10.37236/1301`, `v4i1r16`, `Barbeau`, `Chew`, `Tanny`, `Golomb's recursion`, `Matrix Dynamics Approach`): `78` lines across `45/751` files (`0.59s`), all unrelated (Erdős #307 Barbeau 1976 in `palomar_*`, Leroy Chew QBF, `cslib` `splitSaltedBitCache`, and Zixuan He's counterexample to the ceiling conjecture of Isgur–Kuznetsov–Tanny `1202.0276` on the *triangular* recursion $g_{j,s,\lambda}$).
- **`tools/isitsolved_watch.py query`** (`10.37236/1301`, `Barbeau Chew Tanny`, `Golomb recursion`): `counts={}` on all 3.

## 2. Citation Graph Closure (`OpenAlex` skipped — daily `429` cooldown until `~2026-12-26T04:40Z`)
- **`Crossref` (`HTTP 200` on all 7 primary/citing DOIs; `update-to=None`, `updated-by=None` on all 7):**
  - `10.37236/1301` (1997): `ref_by=6`
  - `10.1080/10236198.2011.644927` (2013, Isgur–Kim–Milcak–Tanny, *'Golomb-like' nested recursions with Beatty function solutions*, JDEA): `ref_by=1`
  - `10.1080/10236198.2010.540573` (2011, `arXiv:1204.6714`, *Nested recursions with ceiling function solutions*, JDEA): `ref_by=3`
  - `10.1080/10236190108808279` (2001, Chew–Tanny, *Further results on iterated Beatty functions*, JDEA): `ref_by=1`
  - `10.1137/15m1040505` (2016, Isgur–Lech–Moore–Tanny–Verberne–Zhang, *Constructing New Families of Nested Recursions with Slow Solutions*, SIDMA): `ref_by=10`
  - `10.1080/00150517.2011.12428045` (2011, Ruskey, *Fibonacci Meets Hofstadter*, Fib. Quart.): `ref_by=9`
  - `10.1016/j.disc.2007.01.013` (2007, Goh–Hitczenko, *Gaps in samples of geometric random variables*, DM): `ref_by=6`
- **`OpenCitations v2` (`doi:10.37236/1301`):** `HTTP 200`, `6` citers (now **all 6 identified** — the 6th entry is `10.1080/10586458.2000.10504635` = `arXiv:cond-mat/9808031`, already scanned clean by `scout-2`).
- **`Semantic Scholar`:** `DOI:10.37236/1301` `HTTP 200`, `cc=9`, `returned=9` (exact match to `scout-2`). Follow-up `DOI:10.1080/10236198.2018.1471471` returned `HTTP 429` (stopped `S2` immediately).
- **Web-discovered follow-up papers (distinguished from Barbeau–Chew–Tanny's $b(b(n)+kn)=2b(n)+kn$!):**
  - `10.1080/10236198.2018.1471471` (Sunohara–Tanny 2018, *On the solution space of the Golomb recursion*, JDEA 24(8):1273–1294, `CR 200 ref_by=3`, `OCv2 200 n=4`): concerns Golomb's *triangular* recursion $g(n) = g(n - g(n-1)) + 1$ (OEIS `A002024`), NOT `b(b(n)+kn)=2b(n)+kn` (closed full text; residual noted).
  - `10.1080/10236198.2019.1582648` (Sunohara–Tanny–Verberne 2019, *A combinatorial approach for constructing non-monotonic solutions to the generalized Golomb recursion*, JDEA 25(4):481–503 [abstract/metadata], `CR 200 ref_by=1`, `OCv2 200 n=1`): concerns the generalized *triangular* family $g_{s,j,\lambda}(n)=g_{s,j,\lambda}(n-s-g_{s,j,\lambda}(n-j))+\lambda j$ (defined in `arXiv:1202.0276` below), NOT `b(b(n)+kn)=2b(n)+kn` (closed full text; residual noted).

## 3. Full-Text OA PDF Scans (`PDFKit` `pdf2txt`, `5` additional Tanny arXiv PDFs: `105` pp., `285,675` chars, `294,983` B UTF-8)
1. **`arXiv:1105.2351`** (*Solving Non-homogeneous Nested Recursions Using Trees*, `260,214` B, SHA-256 `7772ae74bafad08d2f2ac31d4882ea606bca80f7dc900f26fec4cd7a7fc849a5`, `14` pp., `38,863` chars, `39,813` B UTF-8, `9` hits): all Golomb's triangular $g(n)=g(n-g(n-1))+1$ / bib ref — clean.
2. **`arXiv:1301.5055`** (*Nested Recursions, Simultaneous Parameters and Tree Superpositions*, `2,809,056` B, SHA-256 `5f3d19ba51a17c8312359c3489ef771909d6207c0d0d5e4c23e3e02e37680a6c`, `38` pp., `100,394` chars, `103,090` B UTF-8, `1` regex hit = header `1301`; `0` `barbeau`/`golomb`/`b(b(`) — clean.
3. **`arXiv:1107.3852`** (*Sums of Ceiling Functions Solve Nested Recursions*, `155,862` B, SHA-256 `2855f5193e73278c2460ab08533b8970e420048b6e876a2591f113f883d20500`, `9` pp., `29,099` chars, `30,835` B UTF-8, `3` hits): $a_n = a_{n-a_{n-1}}$, Hofstadter $Q$-recursion, Golomb undated preprint ref — clean.
4. **`arXiv:1202.0276`** (Isgur–Kuznetsov–Tanny, *A combinatorial approach for solving certain nested recursions with non-slow solutions*, `798,225` B, SHA-256 `287933e3ca7a3b2bc6e7fe06b913bbd2ca82f2020f21e0bda9c33f1def6c3c37`, `10` pp., `25,768` chars, `26,339` B UTF-8, `14` hits): all generalized Golomb *triangular* recursion $g_{j,s,\lambda}$; `0` `Barbeau`, `0` `b(b(` — clean.
5. **`arXiv:1509.02613`** (*Nested Recurrence Relations With Conolly-Like Solutions*, `420,373` B, SHA-256 `6dd0137aa24ff4e08fc4e2a7f1ddebad621809b98ba0056a0fe9f0812b7347d0`, `34` pp., `91,551` chars, `94,906` B UTF-8, `2` hits): bib refs `[5]`/`[7]` only — clean.
*(Combined with `scout-2`'s `3` scanned PDFs [`2605.11250`, `1204.6714`, `cond-mat/9808031`, `49` pp.]: **`8` distinct OA PDFs, `154` pp.**, all clean.)*

## 4. Mandatory Registries & Web Searches
- **`arXiv` API:** `au:Tanny AND all:recursion` (`7`, top `6` incl. all `5` above + `1204.6714` already scanned by `scout-2`), `all:"Golomb's recursion"` / `all:"Golomb recursion"` / `Barbeau+Golomb` / `Solving Nested Recursions with Trees` / `iterated Beatty+Golomb` / `Golomb-like+Beatty` / `b(b(n)+kn)` / `Sunohara+Golomb` / `Verberne+Golomb` / `solution space of the Golomb recursion` / `generalized Golomb recursion` -> all `0`.
- **`HAL`:** `"10.37236/1301"`, `"Golomb's recursion"`, `"Barbeau" "Tanny"` -> all `0`.
- **`DataCite`:** `"10.37236/1301"` (`0`), `"Matrix Dynamics Approach to Golomb"` (`0`), `Barbeau AND Tanny AND Golomb` (`0`), `"Golomb's recursion"` (`5`: `24544092`/`21435374`/`21435375`/`rg.2.2.20722.06089`, all averaged triangular recursion = `2605.11250` family).
- **`Zenodo` (quoted):** `"10.37236/1301"`, `"Golomb's recursion"`, `"Barbeau" AND "Tanny"` -> all `0`.
- **`Figshare`:** `"10.37236/1301"` (`5` unrelated), `"Golomb's recursion"` (`0`), `"Barbeau" "Tanny"` (`0`).
- **`HexagonMath`:** `1301` (`5` unrelated), `Barbeau` (`0`), `Golomb recursion` (`0`), `Tanny` (`0`).
- **`LeftToSolve` (`?q=`):** `10.37236/1301` (`2059` fuzzy), `Barbeau` (`1`: Erdős #307), `Golomb recursion` (`310` fuzzy, top = Erdős #629 / Golombic words / Song–Golomb), `Tanny` (`1`: addition on $\mathbb{R}/\mathbb{Z}$).
- **`GitHub` (`issues` / `repositories`):** `"10.37236/1301"` (`0`/`0`), `"Golomb's recursion"` (`0`/`0`), `"Barbeau" "Tanny"` (`3`/`0`: `guevara/read-it-later#7141–7143`, all OEIS `A002024` bookmarks).
- **`palomar_156.xml`:** `Barbeau` only (Erdős #307, unrelated).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`52,800` B), `disjoint-golomb-rulers-refutation` (Golomb rulers, unrelated).
- **`search_web` (`14` queries):** Barbeau–Chew–Tanny (1997) `k>1`/Prop. 4, `b(b(n)+kn)=2b(n)+kn`, Isgur 2012 thesis, `10.1137/15m1040505`, `10.1080/10236198.2011.644927`, `10.1080/10236190108808279`, `10.1080/00150517.2011.12428045`, `10.1080/10236198.2018.1471471`, `10.1080/10236198.2019.1582648`, Matthew Sunohara's 2024 UofT thesis (unrelated Langlands program). Zero resolutions of p. 10 ($k>1$) found.

## 5. Disclosed Residuals
- `OpenAlex` skipped (daily `429` cooldown until `~2026-12-26T04:40Z`).
- `S2` hit `HTTP 429` on `DOI:10.1080/10236198.2018.1471471` (stopped immediately).
- Paywalled / unread full texts:
  - Direct citers of `10.37236/1301`: `10.1080/10236198.2011.644927` (Isgur–Kim–Milcak–Tanny 2013), `10.1080/10236190108808279` (Chew–Tanny 2001), `10.1137/15m1040505` (Isgur et al. 2016; Rutgers draft `isgur.pdf` failed fetch `-1`), `10.1080/00150517.2011.12428045` (Ruskey 2011), `10.1016/j.disc.2007.01.013` (Goh–Hitczenko 2007), and Isgur's 2012 UofT PhD thesis (`CorpusId:125971014`).
  - Related triangular-recursion follow-ups: `10.1080/10236198.2018.1471471` (Sunohara–Tanny 2018) and `10.1080/10236198.2019.1582648` (Sunohara–Tanny–Verberne 2019) — closed full text, verified via abstract/description/`arXiv:1202.0276` to study $g_{j,s,\lambda}$, not $b(b(n)+kn)=2b(n)+kn$.
- Broad fuzzy tails on `LTS` (`10.37236/1301=2059`, `Golomb recursion=310`); only top entries inspected.
- `DBLP`, `ECCC`, MathSciNet, zbMATH, Google Scholar not queried.
