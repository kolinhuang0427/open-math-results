# Gate 2 Novelty Receipt — `targets/borchert-1999-ep-union-oracle/`

- **Reviewer:** `watch-6`
- **Timestamp (UTC):** `2026-11-29T22:31:00Z`
- **Target:** `targets/borchert-1999-ep-union-oracle/` (Bernd Borchert, Lane A. Hemaspaandra, & Jörg Rothe, *"Restrictive Acceptance Suffices for Equivalence Problems"*, `arXiv:cs/9907041v1` / *FCT 1999* `doi:10.1007/3-540-48321-7_9` / *LMS J. Comput. Math.* 3, 2000, pp. 86–95, `doi:10.1112/s146115700000022x`, Section 5, ll. 2066–2068).
- **Verdict:** **PASS (Gate 2 Novelty Clear)**

## Exact Sources Searched & Queries

1. **Primary source verification (`tools/.arxiv_cache/eprint/cs_9907041v1.src`):**
   - Directly inspected lines 2060–2076 of `cs_9907041v1.src`: *"It is clear that EP is closed under conjunctive reductions and under disjoint union, and (thus) under intersection. Is EP closed under disjunctive reductions or union?"*
2. **Local competition index (`1,938` snapshot/index files across `1,881` discovered repos, arXiv, ECCC, HexagonMath, Papex, OpenAI-Math, Formal-Conjectures):**
   - `.venv/bin/python tools/novelty_grep.py "9907041" "Borchert" "disjunctive reductions" "Restrictive Acceptance"` -> `8 lines across 3/1938 files` (`watch/snapshots/arxiv/citing_papers.*` & `state.json` noting `cs/9907041` itself cites `hartmanis-1985-up-upward-separation`; `0` competing resolutions).
3. **`isitsolved.com` database (`tools/isitsolved_watch.py`):**
   - Queries `"Borchert Hemaspaandra Rothe"`, `"EP union"`, `"Restrictive Acceptance Suffices"` -> `0` matching entries (only unrelated `IIS-O-1341`, `IIS-O-5425`, Erdős #120/#550, sheaf/graphon reports).
4. **Crossref, Semantic Scholar, Live arXiv, & Web searches (`1999–2026`):**
   - Crossref lookup for `"Restrictive Acceptance Suffices for Equivalence Problems"`: confirmed FCT 1999 (`10.1007/3-540-48321-7_9`, 0 cites) and *LMS J. Comput. Math.* 2000 (`10.1112/s146115700000022x`, 2 Crossref cites).
   - Semantic Scholar citations of `ARXIV:cs/9907041` and `DOI:10.1007/3-540-48321-7_9`: all 8 citations returned (`2608.04484`, `2607.04048`, `2606.04406`, Volk *SIGACT News* 2024 `10.1145/3695887.3695893`, Hemaspaandra–Juvekar–Nadjimzadah–Phillips `2109.14764` / *ACM TOCT* 2024 `10.1145/3652851`, Watson *ToC* 2015 `10.4086/toc.2015.v011a001`, Hemaspaandra–Thakur *TCS* 2004 `10.1016/j.tcs.2004.03.004`, and 1999 thesis `CorpusId:63872329`).
   - Inspected arXiv abstracts directly for `2109.14764`, `2606.04406`, `2607.04048`, and `2608.04484` (and cross-checked `notes/scout-9-probe.md` §1 full-TeX grep).
   - Web searches for `"Restrictive Acceptance Suffices for Equivalence Problems" "EP" "union"`, `"Is EP closed under disjunctive"`, and `"LMS Journal of Computation and Mathematics" "Restrictive Acceptance Suffices for Equivalence Problems"`.

## Near-Misses Found & Why They Do Not Settle This Target

- **Hemaspaandra, Juvekar, Nadjimzadah, & Phillips (`arXiv:2109.14764` / *ACM TOCT* 16(4), 2024):** Extends iterative constant-setting and `(n+O(1))`-nongappy bounds for `FewP` into restricted counting classes `\mathrm{RC}_S` (e.g., `\mathrm{RC_{PRIMES}}`), without addressing closure of `EP` under `\cup` or `\le_{dtt}^p`.
- **2026 Bit-Counting Preprints (`arXiv:2606.04406`, `2607.04048`, `2608.04484`):** Study parity- and comparison-based bit-counting complexity classes (`B_{|0|\oplus}P`, `B_{|1|\oplus}P`) and `C_=P = ES = MNS`, referencing Borchert–Hemaspaandra–Rothe only for `ES`/semantic-class background and not proving `EP` closure under `\cup` or `\le_{dtt}^p`.
- **Watson (*ToC* 2015) & Hemaspaandra–Thakur (*TCS* 2004) & Volk (*SIGACT News* 2024):** Concern `ES = C_=P`, Rice-type theorems for counting classes, and complexity surveys — none proves or refutes closure of `EP` under union or disjunctive reductions.

## Scope Not Covered

- Semantic Scholar returned HTTP `404` on `DOI:10.1112/s146115700000022x` directly (its 2 Crossref citations were not individually enumerated by DOI, though all 8 S2 citations of `cs/9907041` / FCT 1999 and Open-Access *LMS JCM* 2000 web summaries were checked), and paywalled non-arXiv papers (Volk 2024, 1999 thesis `CorpusId:63872329`) were not inspected in full text.
