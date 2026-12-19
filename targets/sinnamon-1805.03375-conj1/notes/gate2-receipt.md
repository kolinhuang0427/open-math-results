# Gate 2 Novelty Receipt — `targets/sinnamon-1805.03375-conj1`

- **Checked at (UTC):** `2026-12-17T06:41:00Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (no prior proof, disproof, counterexample, or competing claim found for Sinnamon's Conjecture 1 `conj:syntactic` in `arXiv:1805.03375v2` / CIAA 2018 LNCS 10977 pp. 324–338, `doi:10.1007/978-3-319-94812-6_27`).

## Statement & Claim Checked
Corwin Sinnamon, *"Complexity of Proper Suffix-Convex Regular Languages"*, `arXiv:1805.03375v2` (12 May 2018; CIAA 2018, `10.1007/978-3-319-94812-6_27`), §6 Conjecture 1 (`conj:syntactic`):
> For $n \ge 3$, the syntactic complexity of any proper suffix-convex language of complexity at most $n$ is at most $n(n-1)^{n-2} + (n-1)^2$.

Candidate result: **DISPROVED** by explicit DFAs $\mathcal{D}_n$ with $|T_{\mathcal{D}_n}| = 3n^{n-2} + n - 2$ for $n=4$ (`50 > 45`), $n=5$ (`378 > 336`), $n=6$ (`3892 > 3775`).

## Sources Checked & Exact Queries

1. **Local watch snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `"1805.03375"`, `"Sinnamon"`, `"suffix-convex"`, `"suffix convex"`, `"syntactic complexity"`, `"10.1007/978-3-319-94812-6_27"`, `"3n^{n-2}"`, `"conj:syntactic"` across `944` files.
   - Hits (`5` lines, all unrelated): `cs_DS.md` / `recent-since-2026-11-30.md` (Sinnamon & Tarjan pairing heaps); `CATALOG.json` / `hedyorg__hedy.json` / `sweep4_report.json` (Hedy kids language "syntactic complexity").
2. **Additional local snapshots (`rg -i`):**
   - Paths: `watch/snapshots/{eccc,hexagonmath,papex,lefttosolve,discovered/orgs}`.
   - Pattern: `sinnamon|1805\.03375|suffix-convex|proper suffix`.
   - Hits: `0`.
3. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `"Sinnamon"` (`0`), `"1805.03375"` (`0`), `"suffix-convex"` (`1` report `5858a56c9075`, TRIP-Stern trees — lexical false positive), `"suffix convex"` (same), `"syntactic complexity"` (`3` outclaims: `IIS-C-2723` suffix-free `1103.2986`, `IIS-C-2724` R-/J-trivial `1208.4650`, `IIS-C-3474` IF logic `1610.03406` — all distinct classes).
4. **arXiv API (`tools/arxiv_fetch.py` + `export.arxiv.org/api/query`):**
   - `all:"suffix-convex" OR all:"1805.03375" OR all:"Sinnamon" AND all:"syntactic"` → `3` hits (`1805.03375v2` latest `2018-05-12`, `1610.00728v1`, `1605.06697v3`).
   - `all:"proper suffix-convex"` → `1` hit (`1805.03375v2` itself).
   - `all:"syntactic complexity" AND all:"suffix"` → `6` hits (`1701.03768`, `1509.06032`, `1412.2281`, `1403.2090`, `1103.2986`, `1010.3263`; all pre-2018).
   - `all:"syntactic semigroup" AND all:"convex"` → `4` hits (`1805.03375v2`, `1702.05024`, `1610.00728`, `1605.06697`; all ≤ 2018).
5. **Crossref / OpenCitations / OpenAlex:**
   - Crossref `works/10.1007/978-3-319-94812-6_27`: title *"Complexity of Proper Suffix-Convex Regular Languages"*, published `2018`, `is-referenced-by-count: 2`.
   - Crossref `works?query.bibliographic=proper+suffix-convex+syntactic`: near miss `10.1016/j.ic.2017.08.014` (*Syntactic complexity of suffix-free languages*, Apr 2018 — suffix-free, not proper suffix-convex).
   - OpenCitations `citations/doi:10.1007/978-3-319-94812-6_27`: `2` rows — `10.1007/978-3-319-94812-6_27` (`W2953001510`, 2018) and `10.1007/978-3-030-23679-3_13` (`W2953657152`, M. Hospodár 2019, *Descriptional Complexity of Power and Positive Closure on Convex Languages*, Crossref `is-referenced-by-count: 0` — unrelated operation complexity).
   - OpenAlex `works/https://doi.org/10.1007/978-3-319-94812-6_27`: `wid=W2953001510`, `cited_by_count: 5` (citing-works listing endpoint returned HTTP 429 — see coverage gaps).
6. **GitHub live search (`gh api search/repositories` & `search/code`):**
   - Repo `suffix-convex` → `1` (`atakanyasar/competitive-programming-templates`, unrelated).
   - Repo `Sinnamon conjecture` → `0`.
   - Code `"proper suffix-convex"` → `6` (`bibtex/bibtex.github.io`, `slebok/bibsleigh`, `gmcmduarte/flat-atlas::reports/resolve-pilot.md` — inspected directly via API, confirmed title-similarity benchmark only pairing `BrzozowskiS17` with `Sinnamon18`, `Niels-NTG/GDMC2024`).
   - Code `1805.03375` → `2` (unrelated float dataset `jhnwu3/ABMNet`).
   - Code `"n(n-1)^{n-2}" suffix` → `0`; `"3n^{n-2}" suffix` → `0`.
   - Code `Sinnamon "suffix-convex"` → `6` (same bib/flat-atlas entries).
7. **Web search (`google_search`, 22 queries):**
   - `"Complexity of Proper Suffix-Convex Regular Languages"`, `"10.1007/978-3-319-94812-6_27"`, `"proper suffix-convex" "syntactic complexity"`, `"suffix-convex" "syntactic complexity" OR "syntactic semigroup"`, `"Sinnamon" "suffix-convex" thesis OR journal OR "378" OR "3892" OR "50"`, `"n(n-1)^{n-2}" "(n-1)^2" OR "3n^{n-2}" "suffix-convex"`, `"Corwin Sinnamon" "convex" OR "syntactic"`, `"Brzozowski" "suffix-convex" "syntactic"`, `"Complexity of Proper Suffix-Convex Regular Languages" "cites" OR "cited by" OR "2019".."2026"`, `site:arxiv.org "proper suffix-convex" OR "1805.03375"`, `site:semanticscholar.org "Complexity of Proper Suffix-Convex Regular Languages"`, `site:uwspace.uwaterloo.ca "Sinnamon" "suffix-convex" OR "syntactic"`, `"suffix-convex" "syntactic semigroup" "conjecture"`, `"Complexity of Proper Suffix-Convex Regular Languages" "Szykuła" OR "Davies" OR "Jirásková" OR "Hospodár"`, `"proper suffix-convex" "n = 4" OR "n=4" OR "counterexample" OR "disproved" OR "refuted"`, `"Brzozowski" "Sinnamon" "Complexity of Proper Prefix-Convex" "syntactic"`, `"Complexity of Proper Suffix-Convex" "IJFCS" OR "TCS" OR "Information and Computation" OR "JALC" OR "Acta" OR "Fundamenta"`, `"Syntactic complexity" "suffix-convex" 2019..2026`, `"Corwin Sinnamon" "thesis" OR "MMath" OR "PhD" "suffix-convex"`, `"suffix-convex" "378" OR "3892" OR "n(n-1)"`, `"50" "378" "3892" "semigroup" OR "automata" OR "syntactic"`, `"Brzozowski" "Davies" "suffix-convex"`, `"Sinnamon" "syntactic semigroup" "conjecture"`, `"proper suffix-convex" "open problem" OR "resolved" OR "settled"`, `"1805.03375"`, `"proper suffix-convex" "conjecture"`, `"Complexity of Proper Suffix-Convex Regular Languages" "false" OR "counterexample" OR "disproved" OR "refuted" OR "improved" OR "larger"`, `"Sinnamon" "CIAA 2018" "324" OR "338" OR "LNCS 10977"`, `"syntactic complexity" "proper suffix-convex"`, `"syntactic complexity" "proper prefix-convex" "n(n-1)" OR "n^{n-2}"`.
   - Result: **0** prior refutations, counterexamples, errata, or journal follow-ups settling `conj:syntactic`. (Near misses: Brzozowski–Sinnamon 2017 `proper prefix-convex`, Brzozowski–Sinnamon 2016 `1610.00728` left-ideal/suffix-closed/suffix-free, Brzozowski–Szykuła 2015/2018 `suffix-free`, Hospodár et al. 2019 NDFAs on subconvex languages.)

## Coverage Gaps (for Gate 3 watcher to re-check)
- **OpenAlex citing-works list** (`https://api.openalex.org/works?filter=cites:W2953001510&per-page=50`, `cited_by_count: 5` vs `1` external citer in Crossref/OpenCitations) returned **HTTP 429**.
- **Semantic Scholar API** (`ARXIV:1805.03375`) returned **HTTP 429** (`DOI:10.1007/978-3-319-94812-6_27` returned 404).
- **DBLP API** (`dblp.org/search/publ/api`) returned empty body (web snippet for `dblp.org/pid/180/5480` seen via Google only).
- **Springer paywalled chapter** `https://link.springer.com/chapter/10.1007/978-3-319-94812-6_27` blocked from direct browse.
- **`lefttosolve.com` API** ignored `?search=`/`?q=` params (returned unfiltered 62,779-item index; local snapshot grep gave `0` hits).
- **X/Twitter** posts not directly accessible without `chrome-devtools`.
