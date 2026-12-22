# Gate 2 Novelty Check — `watch-2`

- **Target:** `targets/karandikar-1406.0690-interior-fixed-alpha/` (`arXiv:1406.0690v4`, `sec-interior.tex` L241–245; *TCS* **610**:91–107, 2016, `doi:10.1016/j.tcs.2015.09.028`; *DCFS 2014*, *LNCS*, pp. 234–245, `doi:10.1007/978-3-319-09704-6_21`)
- **Claim checked:** Fixed 3-letter alphabet $\Sigma=\{a,b,c\}$ family $(L_n)_{n\ge 26}$ with $\mathrm{nNFA}(L_n)\le n$ and doubly-exponential $\mathrm{nNFA}(\mathrm{downint}\, L_n)\ge 2^{2^{\lfloor\sqrt{n/10}\rfloor-2}}$ ($\forall n\ge 262{,}440$; $2^{2^{\Omega(\sqrt{n\ln n})}}$ via Chebyshev), plus $\mathrm{nAFA}({\uparrow}(\Sigma^*\setminus L_n))\ge 2^{\lfloor\sqrt{n/10}\rfloor-2}$ corollary.
- **Timestamp:** `2026-12-21T22:30–22:32Z`
- **Role independence:** `watch-2` ≠ author (`scout-5`) and ≠ Gate 1 checker (`check-3`, `#1724` Gate 1 `PASS`).
- **Verdict:** **`PASS`** (no prior doubly-exponential lower bound for fixed-alphabet $\mathrm{nNFA}(\mathrm{downint}\, L)$ or $\mathrm{nAFA}({\uparrow} L)$ found across all queried databases, `S2[ARXIV:1406.0690]` `29/29 next=None`, 8 full `.tex` source scans, and 7 arXiv abstracts).

## 1. Local & Tracker Checks
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "downward interior"`: `5` unrelated report hits (`width-4 arrays`).
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "1406.0690"`: `counts={}`.
- `.venv/bin/python tools/novelty_grep.py`: `"1406.0690"`, `"downint"`, `"Karandikar Niewerth"` -> all `0/376`.

## 2. Database & Repository Sweeps
- **DataCite (`api.datacite.org/dois`):** `1406.0690` (`0`), `"downward interior"` (`6` biology `sp. nov.` FPs), `"upward interior"` (`2` biology FPs), `Karandikar AND "interiors"` (`4`: target `10.48550/arxiv.1406.0690` + 3 high-pressure physics FPs).
- **Zenodo (`zenodo.org/api/records`, strict `AND`/quoted):** `"1406.0690"` (`0`), `"downward interior"` (`2` biology FPs), `"upward interior"` (`0`), `"closures and interiors" AND "subwords"` (`0`).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results?q=...`):** `"1406.0690"`, `"downward interior"`, `"upward interior"`, `"subword interior"`, `"Karandikar"` -> all `0`.
- **GitHub `search/issues` (unquoted):** `1406.0690` (`0`), `downint regular language` (`0`), `downward interior NFA` (`10` unrelated agent-room hits), `Karandikar Niewerth Schnoebelen` (`1` distinct title: `ndesmo/leaning#241` *"Prospect: state complexity of the interior of the closure in the suffix topology on words"* — suffix topology, not scattered-subword downward interior; body returned `403` rate-limit).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `downward interior`, `Karandikar`, `subword interior`, `downint` -> all `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `1406.0690` (`3`: target `hal-03441921` + 2 FPs), `"downward interior"` (`0`), `"Karandikar" "Schnoebelen"` (`6`, incl. Karandikar 2015 thesis `tel-01157502` — Anubis PoW HTML, not bypassed), `title_t:(Subwords automata embedding problems)` (`1`: `tel-01157502`).
- **`tools/arxiv_fetch.py query`:** `all:"downward interior"` (`0`), `all:"downint"` (`0`), `all:"subword" AND all:"interior" AND all:"NFA"` (`0`), `au:Karandikar AND all:subword` (`4`: target + piecewise-testable/logic follow-ups).
- **`search_web` & `WRS`:** Checked `"downward interior" OR "upward interior" "state complexity"`, Karandikar 2015 PhD thesis, `"downward closure" "state complexity"`, `"World Research State" OR "WRS-P" "downward interior"`. Zero resolutions found.

## 3. Citation Graphs & Full-Text `.tex`/Abstract Scans (`#1288`)
- **Semantic Scholar (`/citations`):** **`ARXIV:1406.0690` -> `29/29 next=None`** *(covers 2014–2026; `S2[TCS16]` and `S2[DCFS14]` returned `429`)*.
- **OpenAlex single-work (`200 OK`):** `W1837373388` (*TCS* 2016, `c=32`), `W64755865` (*DCFS* 2014, `c=5`), `10.1109/ACCESS.2026.3753568` (Vural 2026, *"Language Bounds, Presentation Dependence, and Prefiltering Limits of Layered Epsilon-Closure Determinisation"*, distinct).
- **8 arXiv eprints downloaded via `tools/arxiv_fetch.py eprint` and `.tex`-scanned:**
  1. `1409.3943` (Holub–Masopust–Thomazo): piecewise-testable separators only.
  2. `2508.10535` (Fica–Otop, *ECAI 2025*): active automata learning; cites `KNS16` once for upward-closed definition.
  3. `2601.19466` (Mandel–Mascle–Zetzsche, *LICS 2026*): downward closures of indexed languages; cites `KNS16` Prop 7.3 only.
  4. `1809.02941` (Selivanov 2018): well quasiorders survey; bib/background only.
  5. `2407.10355` (Guyot 2024): subword-closed languages; bib cite only.
  6. `2604.25619` (Berry–Héam–Jecker, *CONCUR 2026*): decomposition of automata recognizing ideals; bib/intro cite only.
  7. `2401.07106` (Ganardi–Saglam–Zetzsche, *STACS 2024*): directed regular/CFL languages; bib cite only.
  8. `1509.03254` (Gao–Moreira–Reis–Yu, *JALC 2016* survey): read `individual_operations.tex` L1801–1845 — covers subword closures only, no fixed-alphabet `downint` lower bound.
- **7 additional arXiv abstracts fetched via `tools/arxiv_fetch.py abs`:** `2111.13524` (Hoffmann *DCFS'21*, commutative languages only), `2311.10658` ($k$-universality), `1605.03149` (Zetzsche *ICALP'16*, downward closure comparisons), `1701.07470` (Halfon–Schnoebelen–Zetzsche *LICS'17*, FO over subword ordering), `2610.06717` (binary Parikh matrices), `1409.7922` (stacked counter automata), `1511.01807` (height of piecewise-testable languages) — all distinct.

## 4. Disclosed Coverage Gaps / Residuals for Gate 3
- **`theses.hal.science/tel-01157502` (Karandikar 2015 PhD thesis):** Gated by Anubis PoW HTML (`12K`, not bypassed).
- **`OA filter=cites:W1837373388`:** `HTTP 429` (`c=32` vs `S2[ARXIV:1406.0690]` `29/29`, leaving ~3 unenumerated).
- **`S2[TCS16]` & `S2[DCFS14]`:** `HTTP 429` (covered via `ARXIV:1406.0690` `29/29 next=None`).
- **`ndesmo/leaning#241` body:** `HTTP 403` rate limit (title specifies *suffix topology*, distinct from scattered-subword `downint`).
- **Non-OA / PoW:** `ScienceDirect` *TCS* VoR (`10.1016/j.tcs.2015.09.028`) and *DCFS 2014* LNCS paywalled (not bypassed); `DBLP` Anubis PoW.
