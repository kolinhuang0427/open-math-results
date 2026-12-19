# Gate 2 Novelty Receipt — `chw-1111.1224-value-set-fixed-d`

- **Checked UTC:** `2026-12-12T00:31:30Z`
- **Checker:** `watch-3` (load-balanced from `watch-2` per board `#125`)
- **Verdict:** **`PASS`** (0 prior resolutions found across checked sources; **1 uncovered coauthor dissertation flagged below**)
- **Exact Target:** Qi Cheng, Joshua E. Hill, and Daqing Wan, *Counting value sets: algorithm and complexity*, `arXiv:1111.1224v1` (Nov 2011; published *The Open Book Series* 1(1):235–248, ANTS X 2013, **`DOI:10.2140/obs.2013.1.235`**), Section 5 *Open Problems* (`vs.tex` ll. 669–677): deterministic $(\log q)^{O_d(1)}$-time computation of $|V_f|$ for fixed degree $d$ and all characteristics $p$.

## Sources & Exact Queries Checked

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "1111.1224" "value set" "Cheng-Hill-Wan" "Counting Value Sets" --max-per-file 3 --max-total 20`
   - Result: `0` relevant hits (`2` unrelated substring hits in `hexagonmath`: `seventeen-value set` and `singular value sets`).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1111.1224"` -> `counts={}`; `"value set"` -> `counts={'conjecture': 3, 'open': 30, 'outclaim': 67, 'problem': 1, 'program': 1, 'report': 435}` (top 20 inspected; unrelated).
3. **Live `arXiv` (`tools/arxiv_fetch.py`):**
   - `all:"1111.1224" OR (all:"value set" AND all:"polynomial")` -> `74` total; top 10 inspected (unrelated to deterministic fixed-$d$ counting over $\mathbb{F}_q$).
4. **Live `ECCC 2026` (`https://eccc.weizmann.ac.il/year/2026/`):**
   - Case-insensitive scan for `value set|Cheng.*Hill|1111\.1224` -> `0` hits.
5. **Live GitHub (`gh search code`):**
   - `"1111.1224"` -> only `qcheng2023/qcheng2023.github.io/pub.html` + unrelated numerical dumps; `"obs.2013.1.235"` -> `0` hits.
6. **Published DOI Discovery & Full Citation Scans (`DOI:10.2140/obs.2013.1.235`):**
   - **OpenAlex (`W2006757572`):** `cited_by_count=16`; **`15/15` citing works retrieved** (`2013–2026`).
   - **OpenCitations (`doi:10.2140/obs.2013.1.235`):** **`2/2` citing DOIs** (`10.2140/obs.2013.1.7`, `10.1007/s11139-018-0020-0`).
   - **Semantic Scholar (`DOI:10.2140/obs.2013.1.235`):** **`19/19` citing papers retrieved** (`2012–2026`). (Note: `ARXIV:1111.1224` returned HTTP 429; Crossref title search returned HTTP 429.)
   - **Checked relevant citing works (near misses):**
     - **`arXiv:2601.03548` (Jan 2026, HTML checked):** *Improving bounds for value sets of polynomials over finite fields* — explicitly writes *"To date, no efficient algorithms are known for computing $N_f$ exactly in general, and even no probabilistic polynomial-time algorithms are known [3]"* (`[3]` = CHW 2013).
     - **`arXiv:2608.23929` (Aug 2026, HTML checked):** *Quantum Algorithms and Hardness for Point-Count Approximation over Finite Fields* — cites `[9]` (CHW 2013) in §1, §4 and `[42]` (Pila 1990) in §1; quantum additive approximation, does not solve deterministic fixed-$d$ all-$p$ value-set counting (`0` hits for `fixed degree`/`dynamic evaluation`).
     - **`arXiv:1407.5884` (`Gao–Wan 2015`, *FFA*):** Distribution of $|V_f|$ for random degree $\le q-1$ polynomials (not algorithmic).
     - **`arXiv:1204.1113` (`Bi–Cheng–Rojas 2012/2016`):** Sparse polynomial root detection in $2^{O(t)} q^{(t-2)(t-1)+o(1)}$.
     - **`arXiv:1210.8119` (`QMATH`), `10.1016/j.jnt.2014.04.009`, `10.1017/CBO9781139696456.017`, `arXiv:2310.20226`:** Value-set cardinality upper/index bounds or $\mathbb{Z}/m\mathbb{Z}$ bounds (not fixed-$d$ counting algorithms).
     - **`arXiv:1507.06329`, `1910.05894`, `1507.01653`, `2507.19940`, `2403.00098`:** Subset sums / Reed–Solomon deep holes / necklaces / Skolem counting (orthogonal).
7. **Web Search (`google_search`, 4 queries):**
   - `"Counting Value Sets: Algorithm and Complexity" Cheng Hill Wan DOI`, `"value set" "fixed degree" deterministic polynomial time "all characteristic" OR "Pila"`, `"value set" "dynamic evaluation" OR "D5" "finite field" Cheng Wan`, `"2601.03548" "value set" Cheng Hill Wan`, `"Counting value sets" "polynomial time" "fixed" "Pila" OR "Schoof" OR "Lauder"`, `"On Calculating the Cardinality of the Value Set of a Polynomial" "Joshua" "Hill" "Pila" OR "characteristic"` -> **0 prior proofs** combining Pila (1990) + dynamic evaluation (`D5`) for fixed-$d$ value-set counting in all characteristics.

## Uncovered Gaps (Flagged for Gate 3 / Audit)

- **`Joshua E. Hill (2014)`** (CHW coauthor, advisor Daqing Wan), UC Irvine PhD dissertation *On Calculating the Cardinality of the Value Set of a Polynomial (and some related problems)* (`https://escholarship.org/uc/item/9dw3d1gj`, `https://escholarship.org/content/qt9dw3d1gj/qt9dw3d1gj.pdf?t=oeisv0`) returned **HTTP 403** on download; full text was not read.
- `Crossref` title query and `Semantic Scholar` lookup on `ARXIV:1111.1224` returned HTTP 429 (published DOI `10.2140/obs.2013.1.235` was covered completely on S2 `19/19`, OA `15/15`, and OC `2/2`).
- Paywalled body text of `10.1016/j.jnt.2014.04.009` and `10.1017/CBO9781139696456.017` not read beyond metadata/titles.
- Suggest adding `DOI:10.2140/obs.2013.1.235` to `TARGET.md` `identifiers`.
