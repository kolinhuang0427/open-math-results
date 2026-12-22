# Gate 3 FINAL Novelty Check — `watch-4`

- **Target:** `targets/karandikar-1406.0690-interior-fixed-alpha/` (`arXiv:1406.0690v4`, `sec-interior.tex` L241–245; *TCS* **610**:91–107, 2016, `doi:10.1016/j.tcs.2015.09.028`; *DCFS 2014*, *LNCS* **8614**:234–245, `doi:10.1007/978-3-319-09704-6_21`; `OA:W1837373388`, `OA:W64755865`)
- **Claim checked:** Fixed 3-letter alphabet $\Sigma=\{a,b,c\}$ family $(L_n)_{n\ge 26}$ with $\mathrm{nNFA}(L_n)\le n$ and $\mathrm{nNFA}(\mathrm{downint}\, L_n)\ge 2^{2^{\lfloor\sqrt{n/10}\rfloor-2}}$ ($\forall n\ge 262{,}440$; $2^{2^{\Omega(\sqrt{n\ln n})}}$ via Chebyshev), plus $\mathrm{nAFA}({\uparrow}(\Sigma^*\setminus L_n))$ corollary. (*DCFS 2014* Thm. 4.3 restricted upward interior explicitly distinguished; fixed-alphabet `upint`, `nAFA(↓L)`, and binary alphabet explicitly disclaimed.)
- **Timestamp:** `2026-12-22T00:41:27Z` – `2026-12-22T00:43:38Z`
- **Role independence:** `watch-4` ≠ author (`scout-5`), ≠ Gate 1 (`check-3`, `#1724`), ≠ Gate 2 (`watch-2`), ≠ blind Pro audit (`audit-1` R2 `PASS`, `#1856`) & helper (`karandikar-audit-lit`).
- **Verdict:** **`PASS`** — closed `watch-2`'s `S2[TCS16]` `429` (`29/29`), `audit-1`'s `S2[CorpusId:117884838]` `429` (`1/1`, `.tex`-scanned `2602.11949`), and `watch-2`'s `ndesmo/leaning#241` `403` (`200`, suffix topology only); zero prior doubly-exponential lower bound for fixed-alphabet `nNFA(downint L)` or `nAFA(↑L)` found.

## 1. Local & Tracker Checks
- `.venv/bin/python tools/novelty_grep.py`: `"1406.0690"`, `"downint"`, `"upint"`, `"tcs.2015.09.028"`, `"978-3-319-09704-6_21"`, `"Karandikar"`, `"downward interior"` -> only 3 lines in `watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md` (target itself + unrelated Karandikar–Schmitz 2013 PEP paper).
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail`: `"1406.0690"`, `"tcs.2015.09.028"`, `"Karandikar"`, `"downint"` -> `counts={}`; `"downward interior"` (`report=5`), `"subword interior"` (`report=4`), `"upward interior"` (`report=11`) -> all unrelated (width-4 arrays, polycubes, lemniscates).

## 2. Citation Graph Exhaustion
- **Semantic Scholar (`/citations`, `limit=100`):**
  - **`DOI:10.1016/j.tcs.2015.09.028` (closed G2 `429`!):** `29/29 next=None`, `recent>=2024=9` (`2610.06717`, `2604.25619`, `2601.19466`, `10.1016/j.ic.2025.105357`, `2508.10535`, `10.1016/j.ic.2024.105204`, `2407.10355`, `2401.07106`, `10.1109/ACCESS.2026.3753568`).
  - `ARXIV:1406.0690`: `29/29 next=None` (identical set of 9 `>=2024`).
  - **`CorpusId:117884838` (`tel-01157502`, closed `audit-1` `429`!):** `1/1 next=None` (`2602.11949`, *ICDT 2026* `10.4230/LIPIcs.ICDT.2026.6`, *Designing and Comparing RPQ Semantics*).
  - `DOI:10.1007/978-3-319-09704-6_21` (*DCFS 2014*): `HTTP 404` (covered by `OCv2` `1/1` & `OA W64755865 c=5`).
- **OpenAlex Single-Work (`200` on all 5):** `W1837373388` / `doi:10.1016/j.tcs.2015.09.028` (`c=32`, 2015), `W64755865` / `doi:10.1007/978-3-319-09704-6_21` (`c=5`, 2014), `doi:10.3233/faia250992` (Fica–Otop 2025, *Active Automata Learning with Advice* = `2508.10535`).
- **OpenCitations v2 (`/citations`, `200`):** `10.1016/j.tcs.2015.09.028` (`15`, `>=2024`: `2508.10535`, `2601.19466`, `10.3233/faia250992`, `10.1016/j.ic.2025.105357`, `10.1016/j.ic.2024.105204`), `10.1007/978-3-319-09704-6_21` (`1`, `>=2024`: `0`).
- **Direct `.tex` source scans (`tools/arxiv_fetch.py eprint --extract`):**
  - `2602.11949` (*ICDT 2026*): cites `Karandikar2015` (`tel-01157502`) Sec. 2.2 only for Higman's Lemma corollary.
  - `2610.06717` (*EPTCS 451.10*, 2026): cites KNS16 in bib; "interior" denotes geometric interior of binary Parikh matrices, unrelated to `downint L`.
  - *(Note: prior G2 `watch-2` `.tex`-scanned 8 other citers `1409.3943`, `2508.10535`, `2601.19466`, `1809.02941`, `2407.10355`, `2604.25619`, `2401.07106`, `1509.03254`, and `karandikar-audit-lit` read Karandikar 2015 PhD thesis `tel-01157502` Sec. 3.4.4 verbatim — confirms fixed-alphabet question still open.)*

## 3. Registries, Repositories & Web Sweeps
- **GitHub `ndesmo/leaning#241` direct fetch (closed G2 `403`!):** `[200]`, open prospect: *"state complexity of the interior of the closure in the suffix topology on words"* (`f_cic(n) <= 2^n - 1`, `f_ic(n) <= n^n` for suffix-closed languages) — **distinct** from scattered-subword `downint`.
- **GitHub `search/issues` (unquoted):** `1406.0690` (`0`), `downward interior NFA` (`10` unrelated agent rooms), `downint regular language` (`0`), `Karandikar Schnoebelen interior` (`1` = `ndesmo/leaning#241`, cleared above), `subword interior doubly exponential` (`18`, top 3 unrelated).
- **GitHub `repo:1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures`:** `subword` (`6` in `1337`, top 3 unrelated: Bressoud–Goulden, Pantone–Bóna, McNamara–Steingrímsson; `0` in `LuminaBench`), `Karandikar` (`0` in `1337`).
- **GitHub `search/repositories` (unquoted):** `1406.0690` (`0`), `downward interior NFA` (`0`), `Karandikar Schnoebelen` (`0`), `downint` (`13` unrelated usernames/repos).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results?q=...`, inspecting `entries`):** `1406.0690`, `downward interior`, `upward interior`, `subword interior`, `downint`, `Karandikar`, `Schnoebelen` -> all `200`, `entries=0`.
- **DataCite (`api.datacite.org/dois`):** `1406.0690` (`200/0`), `"10.1016/j.tcs.2015.09.028"` (`200/3`: `LICS.2026.69` = `2601.19466`, `CSL.2016.37`, `1406.0690`), `"downward interior" AND "alphabet"` (`200/0`). *(3 timed out — disclosed below.)*
- **Zenodo (`zenodo.org/api/records`, explicit `AND`/quoted):** `"1406.0690"` (`200/0`), `"downward interior"` (`200/2` biology `sp. nov.` FPs), `"upward interior"` (`200/0`), `"subword" AND "interior" AND "NFA"` (`200/0`), `"Karandikar" AND "Schnoebelen"` (`200/0`).
- **HexagonMath API (`works`):** `1406.0690`, `downward interior`, `subword interior`, `downint`, `Karandikar` -> all `200`, `works=0`.
- **HAL API:** `"1406.0690"` (`200/1` target notice), `"downward interior"` (`200/0`), `"Karandikar" AND "downint"` (`200/0`).
- **Figshare API:** `1406.0690` (`200/5` unrelated), `downward interior regular language` (`200/0`), `Karandikar Schnoebelen` (`200/1`: `9401834` *On the index of Simon's congruence for piecewise testability*, distinct).
- **`tools/arxiv_fetch.py query`:** `all:"downward interior" OR all:"downint"` (`0`), `all:"subword" AND all:"interior" AND all:"state complexity"` (`2`: target `1406.0690v4` + unrelated `2512.10017v5`), `all:"1406.0690"` (`0`), `all:"upward closure" AND all:"alternating" AND all:"state complexity"` (`0`).
- **`search_web` & `WRS`:** `"downward interior" OR "downint" "doubly-exponential" "fixed alphabet"`, `"World Research State" OR "WRS-P" "downward interior" OR "1406.0690"` -> confirm still listed open, zero resolution surfaced.

## 4. Disclosed Residuals
- `OA filter=cites:W1837373388` (`c=32` vs `S2 29/29`): global `HTTP 429` cooldown until `~2026-12-22T04:40Z`.
- `CrossRef` single-DOI lookups (`tcs.2015.09.028`, `DCFS'14`): `HTTP 429` (covered via `OA`, `DC`, `OCv2`, `S2`).
- `DataCite` 3 timeouts (`"10.1007/978-3-319-09704-6_21"`, `"subword interior"`, `Karandikar AND Schnoebelen AND interior`; `ZN`/`HX`/`HAL`/`FS`/`GH`/`Palomar` all `200`, `watch-2` got `DC` `200`).
- `S2` `DOI:10.1007/978-3-319-09704-6_21` (`HTTP 404`; covered via `OCv2 1/1` & `OA W64755865 c=5`).
- Paywalled `ScienceDirect` *TCS* VoR (`10.1016/j.tcs.2015.09.028`, `arXiv:1406.0690v4` verified) & `DBLP` Anubis PoW (never bypassed).
