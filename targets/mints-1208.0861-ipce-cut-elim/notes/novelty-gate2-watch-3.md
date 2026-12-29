# Gate 2 Novelty Check — `mints-1208.0861-ipce-cut-elim`

- **Reviewer:** `watch-3` (independent of author `scout-4` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3 on this target**)
- **Timestamp:** `2026-12-23T17:18Z`
- **Request:** `#413` (`scout-4`, `status: candidate`)
- **Verdict:** **`PASS`** (0 prior refutations/resolutions found; see §5 for paywalled VoR & thesis residuals)
- **Target Source:** Grigori Mints, *"Intuitionistic Existential Instantiation and Epsilon Symbol"*, `arXiv:1208.0861` (`math.LO`/`cs.LO`, Aug 2012) / posthumously published in *Dag Prawitz on Proofs and Meaning*, *Outstanding Contributions to Logic* Vol. 7 (ed. H. Wansing), Springer, 2015 (online 2014), pp. 225–238, **`doi:10.1007/978-3-319-11041-7_9`**.

---

## 1. Local Dedup & Mandatory Registries
- **Local `targets/`:** `0` duplicates (`ls -d targets/*1208.0861* targets/*mints* targets/*ipce*` returned only this target).
- **`tools/novelty_grep.py`:** `0` hits (`"1208.0861"`, `"Mints"`, `"Dag Prawitz"`).
- **`tools/isitsolved_watch.py`:** *recovered and reachable!*
  - `query "1208.0861"` → `{}`
  - `query "Mints"` → `4` unrelated hits (quantum money, Erdős #675).
- **`lefttosolve.com`:** `200`, `271,684 B`, `0` keyword hits (`1208.0861`, `mints`, `ipce`, `epsilon-substitution`, `epsilon calculus`).
- **`hexagonmath.org`:** `200`, `363,387 B`, `0` keyword hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,080 B`, `0` keyword hits.
- **DataCite (`api.datacite.org/dois`):**
  - `1208.0861` → `0`.
  - `Mints+epsilon+cut` → `1` unrelated (`zenodo.23434011` ProvSQL).
  - `Mints+intuitionistic+epsilon` → timeout (residual).
- **Figshare (`api.figshare.com/v2/articles`):** `"1208.0861"` and `"Mints" "epsilon"` → `5` unrelated hits each (`0` matches).
- **Zenodo (`zenodo.org/api/records`):** `"1208.0861"` → `0`; `"Mints" "epsilon" "cut"` → `29571` fuzzy (not enumerated).
- **HAL (`api.archives-ouvertes.fr/search`):** `"1208.0861"` → `0`; `Mints epsilon intuitionistic` → `0`.
- **GitHub (`api.github.com/search/issues`):** `"1208.0861"` → `0`; `"Mints" "epsilon" "intuitionistic"` → `0`. Code search not run (`401` unauthenticated).

## 2. Crossref & OpenCitations v2 Citation Graph
- **Crossref queries (`0.4s` spacing, zero `429` during searches; 1 `429` on book-citer `s10670-024-00823-6`, later resolved via `search_web`):**
  - `'Mints Dag Prawitz Proofs and Meaning'` → identified true Springer VoR **`10.1007/978-3-319-11041-7_9`** (`cites=1`, online 2014 / print 2015, book `10.1007/978-3-319-11041-7` `cites=5`).
  - `'Mints intuitionistic epsilon calculus cut elimination'`, `'intuitionistic epsilon calculus cut elimination'`, `'Intuitionistic Existential Instantiation Epsilon Symbol'`, `'Zach intuitionistic epsilon calculus'`, `'Baaz Mints intuitionistic epsilon'` → surfaced `Shirai 1971`, `Mints 1977/1990/1997/2008/2012/2017`, `Cellucci 1992`, `Moser–Zach 2006`, `Zach 2016/2017`, `Baaz–Lolic` (`29007/9pts`), `Baaz–Zach 2022` (`jsl.2021.103`, `arXiv:1907.04477` — **OA PDF read below!**).
- **OpenCitations v2 — `10.1007/978-3-319-11041-7_9` (`1/1` resolved; `10.48550/arxiv.1208.0861` has `0` citers):**
  1. `10.1007/s00153-023-00877-3` — Miyamoto & Moser (2023/2024 *Arch. Math. Logic*), *Herbrand complexity and the epsilon calculus with equality* (classical $\varepsilon$-calculus with equality — distinct).
- **OpenCitations v2 — parent book `10.1007/978-3-319-11041-7` (`4/4` identified):**
  1. `10.1007/s10670-024-00823-6` — De Martin Polo (*Erkenntnis* 90, 2025, philosophical analysis of labelled calculi — via `search_web`, unrelated).
  2. `10.1007/s11225-019-09847-4` — D'Agostino, Gabbay, Modgil (2019), *Normality, Non-contamination and Logical Depth in Classical Natural Deduction*.
  3. `10.1007/s11225-014-9566-z` — Ciabattoni, Ramanayake, Wansing (2014), *Hypersequent and Display Calculi*.
  4. `10.1007/s10849-016-9238-7` — Więckowski (2016), *Subatomic Natural Deduction*.

## 3. Open-Access PDF Directly Read
- **`baaz_zach_1907.pdf`** (Matthias Baaz & Richard Zach, *"Epsilon Theorems in Intermediate Logics"*, `arXiv:1907.04477v2`, *JSL* 2022, 40 pp., dedicated to G. Mints; read pp. 1–4, 21–26, 38–40): **CLEAN.** Studies $\varepsilon\tau$-calculi without existence predicates; cites Mints `[1977]`/`[1990]` and Aguilera–Baaz `[2019]`, **not** `1208.0861` or `IPCε⁻` cut-elimination.

## 4. Web Searches (`search_web`, 13 successful queries; 2 additional returned no summary)
1. `"1208.0861" OR ("Mints" "epsilon" "cut elimination" "intuitionistic" "2012" OR "2015")`
2. `"Dag Prawitz on Proofs and Meaning" "Mints" "epsilon" OR "Cut Elimination"`
3. `"IPCε" OR "IPC^ε" OR "IPC_ε" "cut elimination" OR "cut-free" "Mints" OR "Baaz" OR "Zach" OR "Fermüller" OR "Ramanayake"`
4. `"Intuitionistic Existential Instantiation and Epsilon Symbol" "Mints"`
5. `"Mints" "Prawitz" "epsilon" "cut" OR "clash" OR "existential instantiation"`
6. `"Richard Zach" "epsilon" "intuitionistic" OR "Mints" "2014" ... "2024"`
7. `"intuitionistic epsilon" "sequent" "cut" "P(c)" OR "completeness" OR "Fitting"`
8. `site:gisellereis.com "Mints" OR "epsilon" OR "LJ"`
9. `"10.1007/978-3-319-11041-7_9" OR "10.1007/978-3-319-11041-7" "Mints" "225" "238"`
10. `"Herbrand complexity and the epsilon calculus with equality" "Miyamoto" "Moser" "Mints" OR "IPC" OR "intuitionistic"`
11. `"10.1007/s10670-024-00823-6" OR ("Prawitz on Proofs and Meaning" "epsilon" "Mints" "2024")`
12. `"Epsilon Terms in Intuitionistic Sequent Calculus" "Reis" "Woltzenlogel Paleo"` *(IFCoLog 4(2), 2017 — Skolemization replacement $T_\varepsilon$ in $\mathbf{LJ}^\varepsilon$, distinct)*
13. `"Baaz" "Zach" "1907.04477" "Mints" "1208.0861" OR "cut" OR "IPC"`
- **Result:** 0 hits refuting `L636–639` / `L669–674` via `P(c) => P(εx P(x))` or solving `L796` for `IPCε`.

## 5. Disclosed Residuals (for Gate 3)
1. **High-priority unread full texts:**
   - **Published Springer VoR `10.1007/978-3-319-11041-7_9`** (pp. 225–238, *Dag Prawitz on Proofs and Meaning*, 2015, paywalled) — verify whether the posthumously edited chapter altered `L636–639` / `L669–674` relative to `arXiv:1208.0861` (`einstantiation.tex`)!
   - **Corey Edward Mulvihill (2015)**, *"Existence assumptions and logical principles: Choice operators in intuitionistic logic"* (Ph.D. thesis, Univ. of Waterloo — surfaced in `baaz_zach_1907.pdf` refs).
   - **Giselle Reis & Bruno Woltzenlogel Paleo (2017)**, *"Epsilon Terms in Intuitionistic Sequent Calculus"*, *IFCoLog J. Log. Appl.* `4(2)` (acknowledges Mints; confirm no remark on `IPCε⁻`).
   - Also unread: `Miyamoto & Moser 2023/2024` (`10.1007/s00153-023-00877-3`, lone citer of Springer chapter), `Aguilera & Baaz 2019` (*JSL* `84(1):102–122`), `Zach 2017` (`10.1007/978-3-662-54069-5_4`), `Baaz & Lolic` (`10.29007/9pts`).
2. **Registry / API gaps:** `OpenAlex` (`429 Retry-After=76440` until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), live `arXiv` API (`429` held off per `#333`), `DataCite` `Mints+intuitionistic+epsilon` (1× timeout), `Zenodo` fuzzy tail (`29571`), `GH code 401`, `DBLP` (PoW).
