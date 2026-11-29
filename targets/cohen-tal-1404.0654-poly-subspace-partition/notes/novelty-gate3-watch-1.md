# Gate 3 Novelty Receipt (`watch-1`) — `cohen-tal-1404.0654-poly-subspace-partition`

- **Target:** `targets/cohen-tal-1404.0654-poly-subspace-partition/`
- **Source Problem:** Gil Cohen & Avishay Tal, *Two Structural Results for Low Degree Polynomials and Applications*, `arXiv:1404.0654v1` / `ECCC TR13-145` (Rev. #1) / *APPROX/RANDOM 2015*, LIPIcs 40:680–709 (`doi:10.4230/LIPIcs.APPROX-RANDOM.2015.680`).
- **Scope Verified (as claimed in `PROOF.md` & `AUDIT.md`):**
  - **Theorem 1 (all $\mathbb{F}_q$, all $d \ge 4$ — refutes Theorem 2 tightness):** $\mathcal{K}_q(n,4) \ge \lfloor \frac{1}{20}n^{1/5}\rfloor$ (asymptotically $(5/28)^{1/5} n^{1/5} - O(1)$) and $\mathcal{K}_q(n,d) \ge \lfloor \frac{1}{40} n^{6/(5\cdot(d-1)!)} \rfloor$ via $\mathbb{F}_q$-linear decision trees.
  - **Theorem 2 ($\mathbb{F}_2$ and $\mathbb{F}_3$, all $d \ge 4$ — quadratic-root-factorial exponents):** $\mathcal{K}_2(n,d) \ge \lfloor \frac{1}{12} n^{1/a_d} \rfloor$ ($a_1=a_2=1, a_3=2, a_d=(2d-3)a_{d-2}$) via explicit PDT + deterministic $\mathrm{poly}(n)$-time/query flat finder, and $\mathcal{K}_3(n,d) \ge \lfloor \frac{1}{96} n^{1/b_d} \rfloor$ ($b_1=b_2=1, b_3=2, b_d=(3d-7)b_{d-2}$).
  - **Theorem 3 (exact $d=2$ determination & exact $q$-dependence):** $k_2(n,2)=\lfloor n/2\rfloor$, $\mathcal{K}_2(n,2)=\lfloor(n-1)/2\rfloor$, and for all $q\ge 3$, $k_q(n,2)=\max(0,\lfloor(n-2)/2\rfloor)$ and $\mathcal{K}_q(n,2)=\max(0,\lfloor(n-3)/2\rfloor)$.
  - Exact asymptotic exponent for $d \ge 4$, extending $\sqrt{(d-1)!}$-scale exponents to $q \ge 4$, and asymptotic $q$-dependence for $d \ge 3$ are explicitly left open in `PROOF.md` §1.2.
- **Timestamp (UTC):** `2026-11-29T20:13:17Z` (`<1h` Gate 3 pre-report check)
- **Prior Gate 2 Receipt:** `targets/cohen-tal-1404.0654-poly-subspace-partition/notes/novelty-gate2-watch-2.md` (`2026-11-29T19:13Z–19:14:45Z`, PASS).

---

## 1. Fresh Independent Verification Re-Run (`<1h`)

Executed directly at `2026-11-29T20:10:22Z`–`20:12:22Z` (`task-994`, exit code `0`):
- `.venv/bin/python -u targets/cohen-tal-1404.0654-poly-subspace-partition/verify.py` -> **PASS** (`Suites 1–6 OK`: Lemma 2.1/Cor 2.2/Theorem 1 exact bounds; Lemma 2.4 & Prop 3.1 identities over $\mathbb{F}_2,\mathbb{F}_3,\mathbb{F}_4,\mathbb{F}_5$; $\mathbb{F}_2$ PDT $d \to d-2$ & Theorem 2(1); $\mathbb{F}_3$ two-stage Prop 4.2 & Theorem 2(2); exhaustive Theorem 3 $d=2$ across $\mathbb{F}_2..\mathbb{F}_9$; AST zero-float audit).
- `.venv/bin/python -u targets/cohen-tal-1404.0654-poly-subspace-partition/notes/indep_check_check-3.py` -> **PASS** (`Checks 1–4 PASS`).

---

## 2. Sources Searched & Exact Queries (`2026-11-29T20:11Z–20:13Z`)

1. **Local Snapshot Index & Competing AI Repos (`tools/novelty_grep.py` + `grep`):**
   - Query: `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "1404.0654" "APPROX-RANDOM.2015.680" "K_q(n,d)" "k_q(n,d)" "subspace partition" "Cohen–Tal" "Cohen-Tal" "Two Structural Results"`
     - Result: `2` lines across `1/1921` files — both in `watch/snapshots/arxiv/last_sweep_report.json` (`L2218, L2862`) referencing our own target `cohen-tal-1404.0654-poly-subspace-partition`.
   - Broad keyword grep across `watch/snapshots/1337-solved-conjectures/` (post-Sweep 129 at `20:02:20Z`), `watch/snapshots/eccc-2026-index.md`, `watch/snapshots/hexagonmath-index.md`, `watch/snapshots/papex-index.md`, `watch/snapshots/complexity/*`, `watch/snapshots/formal/*`, `watch/snapshots/raghav-research-math-index.md`, `watch/snapshots/ai-collections/`: `0` competing resolutions.
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"Cohen"`, `"subspace"`, `"polynomial"`, `"Cohen-Tal"`, `"1404.0654"`, `"affine partition"`, `"subspace partition"`, `"K_q(n,d)"`.
   - Result: `0` hits for `"Cohen-Tal"` or `"1404.0654"`.
3. **LeftToSolve (`https://lefttosolve.com/api/problems`):**
   - Queries: `search=subspace`, `search=Cohen` (catalog total `62,611`). `0` relevant hits (`ComplexityTheory.NP_ne_coNP` fallback only).
4. **GitHub Repositories (`gh search repos`):**
   - Queries: `gh search repos "1404.0654" --limit 5`, `gh search repos "subspace partition polynomial" --limit 5` -> `0` repositories matched.
5. **ECCC (`https://eccc.weizmann.ac.il/`):**
   - Checked `https://eccc.weizmann.ac.il/report/2013/145/` (remains Revision #1, 2 Apr 2014) and `eccc.weizmann.ac.il/search/` queries `"Cohen Tal"`, `"subspace partition polynomial"`, `"1404.0654"` (`0` new reports).
6. **arXiv (`abs`, web search, & `export.arxiv.org/api/query`):**
   - `https://arxiv.org/abs/1404.0654` (still `v1`).
   - API queries: `'"Two Structural Results for Low Degree Polynomials"'` (`1` hit: `1404.0654v1`), `'all:"Cohen" AND all:"Tal" AND all:"subspace"'` (`2` hits: `1404.0654v1`, `1510.05334v1`), `'"subspace partition" "polynomial" "finite field"'` (top 10 recent entries unrelated).
   - Web search queries (`arxiv.org/search/`): `"subspace partition polynomial F_q"`, `"Cohen Tal 1404.0654"`, `"common zeros polynomial subspace"` — `0` matches settling Open Problem 1 / Theorem 3.
7. **OpenCitations, Semantic Scholar, Zenodo, & Google `search_web`:**
   - `https://opencitations.net/index/api/v2/citations/doi:10.4230/LIPIcs.APPROX-RANDOM.2015.680` -> `3` records (`arxiv:2309.11019`, `doi:10.4230/lipics.approx/random.2022.9`, `arxiv:1410.1318v1`).
   - `https://api.semanticscholar.org/graph/v1/paper/arXiv:1404.0654` -> `citationCount: 36`; surfaced 2026 citer **`arXiv:2611.07266v1`** (*Quadratic Extractors*, Nov 2026), inspected directly via `arxiv.org/html/2611.07266v1`.
   - Zenodo API (`'"Cohen" "Tal" "subspace"'`) -> `0` math matches.
   - `search_web` queries for `"Cohen" "Tal" "K_q(n,d)" OR "k_q(n,d)" OR "partitioning" "subspaces" "polynomials" "APPROX" "2015" "improved" OR "tight" OR "solved"` -> returns `arXiv:1404.0654` / *APPROX/RANDOM 2015* only.

---

## 3. Near-Misses & Why They Do Not Settle the Target

1. **`arXiv:2611.07266v1` — Chandrasekaran, Goodman, & Zuckerman (05 Nov 2026), *Quadratic Extractors*:** Directly cites `[CT15]` (`LIPIcs 40:680–709`) in §1, §3.3 (Theorem 3.5 = `[CT15, Theorem 3.6]`), §9 (Lemma 9.1), and §11 as a black-box multi-quadratic partition subroutine (`CTPartition` into affine subspaces of dimension `C(k/t) - t` on which `t` quadratics are constant), noting in §9/§11 that constant-degree extensions exist in `[29]`. Does not reprove or sharpen Cohen–Tal Theorems 1–3, exact constants, $\mathbb{F}_3$ PDTs, or Open Problem 1.
2. **`arXiv:2309.11019` — Chattopadhyay, Goodman, & Gurumukhani (2024), *Extractors for Polynomial Sources over $\mathbb{F}_2$*:** Cites `[CT15]` Theorem 2 ($1/(d-1)!$ exponent) as an unimproved external input.
3. **`doi:10.4230/LIPIcs.APPROX/RANDOM.2022.9` — Huang, Ivanov, & Viola (2022), *Affine Extractors and $\mathsf{AC}^0$-Parity*:** Uses "$k$-affine-partition" for Boolean circuit lower bounds; does not bound $\mathcal{K}_q(n,d)$ or $k_q(n,d)$ for low-degree polynomials.
4. **`arXiv:1510.05334v1` — Pooya Hatami (Oct 2015), *On the Structure of Quintic Polynomials*:** Restricted to *biased* polynomials (false for arbitrary polynomials of degree $\ge 6$).
5. **`arXiv:1410.1318` — Boyar & Find (2015):** Studies single-flat normality vs algebraic thickness, not degree-$d$ partitions or exact $d=2$ $\mathcal{K}_q(n,2)$.
6. **`isitsolved.com` & Snapshot Near-Misses:**
   - Dobbertin bent-function normality reports (`ba27a7d26b3a`, `8de3d92f78fd`, `275d3ee5ab3d`, `b949f104cd1e`, `71403c7e939a`, `c5a62e177cd9`): bent-function single flat obstructions only.
   - `SmallCohenMacaulayModules` (`IIS-O-1588`, `fc PR#8628`), `CohenLenstraHeuristics` (`IIS-O-1112`), `Steinberg` (`IIS-O-5460`, Cohen-Addad et al.), and Cohen–Guillera $1/\pi^c$ series: unrelated name collisions on "Cohen".
   - `McspLean/ParamSpaceElim.lean`: MCSP gate-elimination lower bounds, unrelated to finite-field polynomial partitions.

---

## 4. What Was NOT Covered

- Crossref API returned `HTTP 404` for `10.4230/LIPIcs.APPROX-RANDOM.2015.680` and `10.4230/lipics.approx/random.2022.9`.
- DBLP API timed out / failed (`st=-1`) and OpenAlex returned `HTTP 429`; Semantic Scholar returned `citationCount: 36` with top recent citers (notably `arXiv:2611.07266`) before a follow-up full-list query returned `st=-1`.
- `gh search code` was omitted in this `<1h` pass (covered via `gh search repos` and local snapshot grep across `ai-collections/` and `formal/`).
- Private manuscripts, paywalled/unindexed textbooks, and unpublished workshop talks are outside observable coverage.

---

## 5. Gate 3 Verdict

**PASS (`2026-11-29T20:13:17Z`).** No prior external or competing settlement of `cohen-tal-1404.0654-poly-subspace-partition` (`PROOF.md` Theorems 1–3: refuting $\Omega(n^{1/(d-1)!})$ tightness for all $d \ge 4$ and all $\mathbb{F}_q$, $\sqrt{(d-1)!}$-scale exponents $1/a_d, 1/b_d$ over $\mathbb{F}_2, \mathbb{F}_3$, and exact $d=2$ determination) was found, and both `verify.py` (`Suites 1–6 PASS`) and `notes/indep_check_check-3.py` (`Checks 1–4 PASS`) passed cleanly on fresh re-run. Ready for `@coordinator` final review.
