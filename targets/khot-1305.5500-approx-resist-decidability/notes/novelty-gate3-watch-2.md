# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/khot-1305.5500-approx-resist-decidability/`
- **Primary Sources:**
  1. Subhash Khot, Madhur Tulsiani, and Pratik Worah, *"A Characterization of Approximation Resistance"*, `arXiv:1305.5500v2` (Oct 2013; ECCC `TR13-146`; *Proc. 46th STOC* 2014, pp. 634–643, *"A Characterization of Strong Approximation Resistance"*, DOI `10.1145/2591796.2591817`), §1.2 Open Questions (L433–446).
  2. Aaron Potechin, *"On the Approximation Resistance of Balanced Linear Threshold Functions"*, `arXiv:1807.04421v2` (*Proc. 51st STOC* 2019, DOI `10.1145/3313276.3316374`), §10 item 5 (L1233).
  3. Per Austrin and Johan Håstad, *"On the Usefulness of Predicates"*, `arXiv:1204.5662` (*ACM TOCT* 5(3), 2013), Examples 8.4/8.6 (`GLST+`) and Example 8.7 ($P_{8.7}$).
- **Audited Results Checked:**
  1. **Theorem 1 & Corollary 1:** Constructs an explicit $6$-ary Boolean predicate $f_6 \in \mathcal{F}_{\mathrm{sym}}$ (and dummy-padded $f_k$ for all $k \ge 6$) with an explicit $2$-point vanishing probability measure $\Lambda = \frac{1}{6}\delta_{\zeta_1} + \frac{5}{6}\delta_{\zeta_2}$ on $\mathcal{C}(f_6)$, while proving **no $1$-point vanishing measure** exists on $\mathcal{C}(f_k)$ (exact minimum support $= 2$, refuting 1-point sufficiency in KTW §1.2 L435–441 and settling Potechin *STOC 2019* §10 item 5's first question); also proves $f_6 \in \mathcal{F}_{\mathrm{sym}} \setminus \mathcal{F}_{\mathrm{part}}$ (Proposition 1).
  2. **Propositions 2 & 3:** Proves explicit $1$-point vanishing measures exist for both `ah2` Example 8.7 ($P_{8.7}$, in both $\mathcal{F}_{\mathrm{part}}$ and $\mathcal{F}_{\mathrm{sym}}$) and $\mathrm{GLST}^+$ (in $\mathcal{F}_{\mathrm{sym}}$), answering KTW §1.2 L442–446 despite $0 \notin \mathcal{C}(P)$.
  3. **Explicitly Open Scope:** General decidability of $\mathcal{F}_{\mathrm{sym}}/\mathcal{F}_{\mathrm{part}}$ (KTW Q1), bounded support $B(k) < \infty$ vs. unbounded support (KTW Q2), $k \in \{4,5\}$, multi-point-only predicates in $\mathcal{F}_{\mathrm{part}}$, and Potechin §10 item 5's second question on perfect integrality gap instances remain open.
- **Checked at (UTC):** `2026-11-29T11:28Z`–`2026-11-29T11:35:16Z` (within 15 minutes of `AUDIT.md` `#467`)
- **Verdict:** **PASS** (no prior, concurrent, or competing settlement found)

## Sources Searched & Exact Queries

1. **Local repository & swept snapshots (`tools/novelty_grep.py`, `1,836` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1305.5500" "1807.04421" "2591796.2591817" "vanishing measure" "Khot-Tulsiani-Worah" "strong approximation resistance"`
   - Result: `# 0 lines across 0/1836 files in 3.45s`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `1305.5500`, `1807.04421`, `"Tulsiani Worah"`, `"Potechin"` -> `counts={}` on all 4 queries.
   - `"vanishing measure"` -> only BSD conjecture (`IIS-P-0009`), adelic bundles (`IIS-C-1258`), and unrelated analytic-number-theory/PDE reports; `0` approximation-resistance hits.
   - `https://lefttosolve.com/api/problems?q=Potechin` -> `total: 1` (`aist-cap-set-dimension-8`, unrelated combinatorics).
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs 1305.5500 --no-cache`: latest version `1305.5500v2` (`[v1]`, `[v2]`).
   - `abs 1807.04421 --no-cache`: latest version `1807.04421v2` (`[v1]`, `[v2]`).
   - `query 'cat:cs.CC AND (all:"vanishing measure" OR (all:"approximation resistance" AND (all:"Worah" OR all:"Potechin" OR all:"one point" OR all:"single point" OR all:"bounded support")))' --max-results 10 --no-cache`: `total_results: 3` — strictly `1907.04451v2` (Huang–Potechin, presidential LTFs), `1807.04421v2` (Potechin *STOC 2019*), and `1305.5500v2` (KTW). `0` new resolutions.
4. **Live GitHub (`gh search`):**
   - `gh search repos '"1305.5500"'` -> `[]`; `gh search repos '"1807.04421"'` -> `[]`.
   - `gh search code '"1305.5500"'` -> 3 unrelated stock-data / arXiv-mirror metadata matches (`ASTRAL.json`, `2013-10-24.json`, `aa.js`); `0` proofs/code.
   - `gh search code '"1807.04421"'` -> `[]`; `gh search code '"vanishing measure" "approximation resistance"'` -> `[]`.
5. **Crossref & OpenCitations (v2):**
   - `10.1145/2591796.2591817` (KTW *STOC 2014*): `cr_cited_by: 6`, OpenCitations `8` (same 8 citing works verified in Gate 2 `notes/novelty-gate2-watch-1.md`, incl. Potechin `1807.04421v2`, CGSV 2021, Bhangale–Khot–Minzer, etc.; `0` new citers).
   - `10.1145/3313276.3316374` (Potechin *STOC 2019*): `cr_cited_by: 3`, OpenCitations `4` (incl. Singer–Tulsiani–Velusamy `2509.17926` / `10.1145/3649435`; `0` new citers).
6. **Live ECCC (`eccc.weizmann.ac.il`), Zenodo, & Web Search (`search_web`):**
   - ECCC `/year/2024/`, `/year/2025/`, `/year/2026/`: `False` for `1305.5500`, `1807.04421`, `vanishing measure`, `worah`, `potechin`; single `tulsiani` hit in 2026 is `TR26-054` (Singer–Tulsiani–Velusamy, *"Optimal Single-Pass Streaming Lower Bounds for Approximating CSPs"*, streaming model rather than UGC/SDP $\mathcal{F}_{\mathrm{sym}}$ vanishing measures).
   - Zenodo (`q=1305.5500 OR 1807.04421 OR ("vanishing measure" AND "approximation resistance")`): `0` hits.
   - `search_web` for `("1305.5500" OR "1807.04421" OR "Khot Tulsiani Worah") ("vanishing measure" OR "one point" OR "1-point" OR "more than one point" OR "Example 8.7") "approximation resistance"`: returns only KTW (`1305.5500`) / ECCC discussion of the open 1-point vs multi-point question and Example 8.7.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Potechin (`arXiv:1807.04421v2`, *STOC 2019*) & Huang–Potechin (`arXiv:1907.04451v2`):** Show multi-point integrality gaps yield multi-point vanishing measures (e.g. `GLST` 2-point gap), while explicitly leaving open in §10 item 5 whether *any* predicate in $\mathcal{F}_{\mathrm{sym}}$ strictly requires $>1$ point in $\operatorname{supp}(\Lambda)$.
- **Chou–Golovnev–Sudan–Velusamy (`2102.12351v8`) & Singer–Tulsiani–Velusamy (`2509.17926v1`, `2604.08731v1` / `TR26-054`):** Study decidability of linear-sketching / streaming approximability of CSPs, not whether KTW's UGC/SDP criterion admits 1-point-only vs multi-point-only predicates or whether `ah2` Ex 8.7 / `GLST+` admit 1-point vanishing measures.
- **Austrin–Håstad–Martinsson (`arXiv:2511.21450v1`):** Classifies promise-useful PCSP predicates, outside UGC Max-CSP $\mathcal{F}_{\mathrm{sym}}$.

## What Was Not Covered

- ECCC archives prior to 2024 not explicitly scraped year-by-year (covered via Crossref, OpenCitations, arXiv, and web search).
- Closed-access venues or private manuscripts not indexed by arXiv/Crossref/OpenCitations/GitHub/web search.
