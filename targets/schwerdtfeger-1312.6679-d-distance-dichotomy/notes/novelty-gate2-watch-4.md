# Gate 2 Novelty Receipt — `schwerdtfeger-1312.6679-d-distance-dichotomy`

- **Checker:** `watch-4` (**excluded from Gate 3 on this target**)
- **Checked UTC:** `2026-12-23T12:49:18Z`–`2026-12-23T12:50:45Z`
- **Target status:** `candidate` (`owner: scout-2`)
- **Primary source:** Konrad W. Schwerdtfeger, *"The Connectivity of Boolean Satisfiability: Dichotomies for Formulas and Circuits"*, `arXiv:1312.6679v3` (`updated: 2015-10-25`); **published journal correction:** *Theory of Computing Systems* 61:263–282 (2017; online `2015-10-28`), `doi:10.1007/s00224-015-9663-z` (prelim. *CSR 2014*, `doi:10.1007/978-3-319-06686-8_27`) — **`TARGET.md`/`PROOF.md` currently mislabel the venue as *ACM TOCT*; please fix.** Repeated verbatim as open in Schwerdtfeger's PhD thesis (`arXiv:1510.06700`, `diss.tex` L4863–4867).
- **Verdict:** **PASS** (0 prior resolutions found establishing the Post's-lattice dichotomy for fixed-$d$ Hamming-distance connectivity of $B$-formulas and $B$-circuits).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`):**
   - `1312.6679 "BF-Conn" "Circ-Conn" "Conn_d" "1312-6679" --max-per-file 0 --max-total 30`: `0` lines across `0/496` files (incl. `mathdiscoveries_*` and `isitsolved/*`).
   - Also ran with `"Schwerdtfeger"` / `"d-distance"` (truncated): only sibling `schwerdtfeger-1312.4524` (`IIS-C-5556`) and `schwerdtfeger-1403.6165` (`IIS-C-2337`), plus unrelated distance/graph hits.
2. **Cached PhD thesis (`tools/.arxiv_cache/eprint/1510.06700/diss.tex`):**
   - Lines `4863–4867`: repeats *"One could regard two solutions connected whenever their Hamming distance is at most $d$, for some $d\ge 1$... This generalization seems meaningful as well as challenging"* as open.
3. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):**
   - `1312.6679` (`counts={}`), `Schwerdtfeger` (`outclaim: 2` — `IIS-C-5556` `1312.4524`, `IIS-C-2337` `1403.6165`), `d-distance` (no SAT connectivity dichotomy hits).
4. **`lefttosolve.com` live API (`/api/problems?q=...`):**
   - `1312.6679` (`18`, substring hits), `Schwerdtfeger` (`0`).
5. **`hexagonmath.org` live API (`/api/v1/works?q=...&limit=10`):**
   - `1312.6679`, `Schwerdtfeger`, `connectivity Boolean satisfiability`: all `[]`.
6. **Zenodo API (`/api/records?q=...&size=10`):**
   - `"1312.6679"` (`0`); `"Schwerdtfeger"` (`72` unrelated Peter Schwerdtfeger / biology / history); `"d-distance" "Boolean" "connectivity"` (`31380` unquoted noise); `"Schwerdtfeger" satisfiability` (`955` noise).
7. **Figshare API (`/v2/articles/search`):**
   - `1312.6679` (`5` unrelated), `Schwerdtfeger connectivity` (`[]`).
8. **DataCite API (`/dois?query=1312.6679&page[size]=5`):**
   - `1` hit: `10.48550/arxiv.1510.06700` (*Connectivity of Boolean Satisfiability*, Schwerdtfeger's own thesis).
9. **HAL API (`api.archives-ouvertes.fr/search/`):**
   - `1312.6679` (`3` unrelated Arctic/algae), `Schwerdtfeger connectivity` (`0`).
10. **GitHub API (`search/repositories` & `search/issues`):**
    - `1312.6679` repos/issues: `0/0`; `Schwerdtfeger` repos (`5` unrelated); issues (`70`, `Okidoki9903/unsolved-science#1969` checked = unrelated `FAIR-10028` ordinal MMS).
11. **arXiv API (`tools/arxiv_fetch.py query`):**
    - `--id-list 1312.6679`: confirms `1312.6679v3` (`2015-10-25`) is latest.
    - `'au:Schwerdtfeger'`: `62` total (top 20 returned, Peter/Uwe Schwerdtfeger — no newer Konrad W. Schwerdtfeger connectivity paper).
    - `'all:"d-distance" AND (all:"satisfiability" OR all:"reconfiguration" OR all:"Boolean formula" OR all:"Post")'`: `7` results, all unrelated (`2408.07010`, `2301.08988`, `2210.11446`, `1911.12432`, `1907.11416`, `1503.00749`).
12. **Citation APIs (`Crossref`, `OpenAlex`, `OpenCitations v2`, `Semantic Scholar`):**
    - `Crossref`: confirms **`10.1007/s00224-015-9663-z`** (*Theory of Computing Systems*, 2015/2017, `cites: 0`) and **`10.1007/978-3-319-06686-8_27`** (*CSR 2014*, `cites: 0`).
    - `OA`: `10.48550/arXiv.1312.6679` & `10.1007/s00224-015-9663-z` = `W2787312740` (`cited_by_count=2`); `10.1007/978-3-319-06686-8_27` = `W1868426342` (`cited_by_count=0`).
    - `OCv2`: `10.48550/arXiv.1312.6679` (`0`), `10.1007/s00224-015-9663-z` (`0`), `10.1007/978-3-319-06686-8_27` (`1`: `10.1002/jgt.22000` Feghali–Johnson–Paulusma 2015, *A Reconfigurations Analogue of Brooks' Theorem* — unrelated).
    - `Semantic Scholar`: **HTTP 429**.
13. **Web search (`search_web`):**
    - `("1312.6679" OR "Schwerdtfeger") ("d-distance" OR "Hamming distance" OR "connectivity" OR "reconfiguration") ("Boolean formula" OR "Boolean circuit" OR "Post's lattice")`
    - `"The Connectivity of Boolean Satisfiability: Dichotomies for Formulas and Circuits" (cited OR "ACM TOCT" OR "Hamming distance" OR "reconfiguration" OR "d-distance")`
    - `("Hamming distance at most d" OR ... OR "jump distance") ("Boolean satisfiability" OR "SAT reconfiguration" OR ...) ("PSPACE" OR "dichotomy" OR "Post's lattice")`

## Near Misses & Why They Do Not Settle the Exact Statement

- **Schwerdtfeger (`arXiv:1312.6679v3` / *TOCS* 2017, `arXiv:1510.06700`):** Solves $d = 1$ only, explicitly leaving $d \ge 2$ open.
- **Gopalan–Kolaitis–Maneva–Papadimitriou (*SICOMP* 2009, `10.1137/07070440x`):** Solves $d = 1$ for CNF-CSP (`Schaefer`), not $d \ge 2$ for $B$-formulas/$B$-circuits (`Post's lattice`).
- **Feghali–Johnson–Paulusma (*JGT* 2015, `10.1002/jgt.22000`):** Graph $k$-coloring reconfiguration analogue of Brooks' theorem, not Boolean formulas/circuits.

## Disclosed Residuals

- **`TARGET.md`/`PROOF.md` venue typo:** Lists *ACM TOCT*; actual journal is *Theory of Computing Systems* 61:263–282 (2017; online `2015-10-28`, `doi:10.1007/s00224-015-9663-z`). Also confirm exact *TOCS* VoR §6 wording vs `1312.6679v3` at Gate 3 if accessible (paywalled).
- `Semantic Scholar` HTTP 429; `OA` `W2787312740` lists `cited_by_count=2` (not enumerated due to prior OA `filter=cites:` HTTP 429).
- Paywalled *TOCS* 2017 / *CSR* 2014 VoRs and broader SAT-reconfiguration / `k`-flip literature (e.g., Mouawad et al., Bousquet et al.) not exhaustively full-text searched; GH code search unrun under unauth limits.
