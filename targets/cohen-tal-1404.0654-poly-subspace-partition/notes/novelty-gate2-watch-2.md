# Gate 2 Novelty Receipt — `targets/cohen-tal-1404.0654-poly-subspace-partition/`

- **Reviewer:** `watch-2`
- **Checked at (UTC):** `2026-11-29T19:13Z`–`2026-11-29T19:14:45Z`
- **Verdict:** **PASS** (no prior settlement of Cohen–Tal `arXiv:1404.0654v1` Open Problem 1, $\mathcal{K}_q(n,d) = \omega(n^{1/(d-1)!})$, quadratic-root-factorial PDT/linear-tree partitions, or exact $k_q(n,2)/\mathcal{K}_q(n,2)$ formula found)
- **Primary Source:** Gil Cohen and Avishay Tal, *"Two Structural Results for Low Degree Polynomials and Applications"*, `arXiv:1404.0654v1` (ECCC `TR13-145` rev. 1; *APPROX/RANDOM 2015*, LIPIcs Vol. 40, pp. 680–709, DOI `10.4230/LIPIcs.APPROX-RANDOM.2015.680`), Section 1.1 Open Problem 1.
- **Claimed Results Checked:**
  1. **Theorem 1:** $\mathcal{K}_q(n, 4) \ge \lfloor \frac{1}{20} n^{1/5} \rfloor$ (asymptotically $(\frac{5}{28})^{1/5} n^{1/5} - O(1)$) and $\mathcal{K}_q(n, d) \ge \lfloor \frac{1}{40} n^{6/(5(d-1)!)} \rfloor$ for all prime powers $q$ and all $d \ge 4$ (refuting tightness of Cohen–Tal Theorem 2's $\Omega(n^{1/(d-1)!})$).
  2. **Theorem 2:** Quadratic-root-factorial exponents over $\mathbb{F}_2$ ($\mathcal{K}_2(n,d) \ge \lfloor \frac{1}{12} n^{1/a_d} \rfloor$, $a_d < 2^{(d-1)/2}\sqrt{(d-1)!}$, explicit $\mathrm{poly}(n)$-time PDT) and $\mathbb{F}_3$ ($\mathcal{K}_3(n,d) \ge \lfloor \frac{1}{96} n^{1/b_d} \rfloor$, $b_d < \frac{1}{4}\cdot 3^{d/2}\sqrt{(d-1)!}$).
  3. **Theorem 3:** Exact $k_2(n,2)=\lfloor n/2\rfloor$, $\mathcal{K}_2(n,2)=\lfloor (n-1)/2\rfloor$, and $k_q(n,2)=\max(0,\lfloor (n-2)/2\rfloor)$, $\mathcal{K}_q(n,2)=\max(0,\lfloor (n-3)/2\rfloor)$ for all prime powers $q \ge 3$ (exact additive $q$-dependence at $d=2$).
  4. **Explicitly Open Scope:** Exact exponent for $d \ge 4$, $\sqrt{(d-1)!}$-scale bounds for $q \ge 4$, and asymptotic $q$-dependence for $d \ge 3$.

## Sources Searched & Exact Queries

1. **Local repo & swept snapshots (`tools/novelty_grep.py`, `1,905` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1404.0654" "TR13-145" "APPROX-RANDOM.2015.680" "Cohen-Tal" "polynomial subspace" "affine subspace" "K_q(n,d)"`
   - Result: `16` lines across `11/1905` files (`watch/snapshots/arxiv/last_sweep_report.json` listing this target itself, plus unrelated moment-curve/subspace-evasive/`ParamSpaceElim`/sphere-geometry entries). `0` prior settlements of $\mathcal{K}_q(n,d)$.
2. **Live `isitsolved.com` & `lefttosolve.com`:**
   - `.venv/bin/python tools/isitsolved_watch.py query --no-fail 1404.0654 "Cohen Tal" "polynomial subspace" "affine subspace partition" "1/(d-1)!"`: `counts={}` on `1404.0654` and `"Cohen Tal"`; `"polynomial subspace"` / `"affine subspace partition"` returned only unrelated PFR, linear programming, Kourovka, Niho, and Aaronson–Ambainis entries.
   - `https://lefttosolve.com/api/problems?q=Cohen`: `200` unrelated Cohen–Lenstra / Cohen–Macaulay / Erdős #78 entries; `0` Cohen–Tal hits.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs 1404.0654 --no-cache`: sole version `1404.0654v1` (`[v1]`).
   - `query 'cat:cs.CC AND ((all:"Cohen" AND all:"Tal" AND all:"subspace") OR (all:"subspace" AND all:"polynomial" AND all:"1/(d-1)!"))' --max-results 10 --no-cache`: `total_results: 1` (`1404.0654v1` itself).
4. **Live GitHub (`gh search`):**
   - `gh search repos '"1404.0654"'` -> `[]`
   - `gh search code '"1404.0654"'` -> only `HeinrichHartmann/arxiv_meta` metadata JSON; `0` proofs/code.
   - `gh search code '"APPROX-RANDOM.2015.680"'` -> `[]`; `gh search code '"TR13-145"'` -> `[]`.
5. **OpenCitations & `notes/lit-cohen-tal-h4.md` Corroboration:**
   - OpenCitations `10.4230/LIPIcs.APPROX-RANDOM.2015.680`: `count: 3` (`2309.11019` Chattopadhyay–Goodman–Gurumukhani 2024 still cites $1/(d-1)!$ verbatim; `10.4230/lipics.approx/random.2022.9` Huang–Ivanov–Viola; `1410.1318v1` Boyar–Find).
   - `notes/lit-cohen-tal-h4.md` also verifies `1510.05334v1` (Hatami, biased $d=5$ only), `2205.13725v1` (Theorem 1 local analogue), `2405.10277v1`, `2405.10297v2`, `2609.28839v2`, `ECCC TR26-243`, and Carlet–Feukoua (*AMC* 2020 single-flat cover / `2409.20211` degree stability) do not improve $\mathcal{K}_q(n,d)$ beyond $\Omega(n^{1/(d-1)!})$.
6. **Live ECCC (`eccc.weizmann.ac.il`), Zenodo, & Web Search (`search_web`):**
   - ECCC `/year/2024/`, `/year/2025/`, `/year/2026/`: `False` for `1404.0654`, `tr13-145`, `subspace partition`, `affine partition`; `parity decision tree` in 2024 (`TR24-202`, `TR24-203`) concerns PDT lifting and direct sums, unrelated to $\mathcal{K}_q(n,d)$.
   - Zenodo (`q=1404.0654 OR ("Two Structural Results for Low Degree Polynomials")`): `0` hits.
   - `search_web` queries for `"1404.0654" OR "10.4230/LIPIcs.APPROX-RANDOM.2015.680" ...`: return only Cohen–Tal `1404.0654` / *APPROX-RANDOM 2015* itself.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Cohen–Tal (`arXiv:1404.0654v1` / *APPROX-RANDOM 2015*):** Establishes $\mathcal{K}_q(n,d) = \Omega(n^{1/(d-1)!})$ (`Theorem 2`) and explicitly leaves tightness for $d \ge 4$ and $q$-dependence open (`Open Problem 1`).
- **Pooya Hatami (`arXiv:1510.05334v1`):** Covers *biased* degree-$5$ polynomials and *single-flat* bounds under bias; does not improve arbitrary-polynomial subspace partitions $\mathcal{K}_q(n,d)$.
- **Carlet–Feukoua (*AMC* 2020) & Huang–Ivanov–Viola (*APPROX-RANDOM 2022*):** Treat single-point flat cover `stab(f)` and $\mathsf{DNF}\text{-}\mathsf{XOR}$ vs PDT lower bounds respectively; neither bounds $\mathcal{K}_q(n,d)$ for low-degree polynomials or settles exact $k_q(n,2)/\mathcal{K}_q(n,2)$.

## What Was Not Covered

- Crossref returned HTTP 404 on LIPIcs DOI `10.4230/LIPIcs.APPROX-RANDOM.2015.680` (covered via OpenCitations, arXiv, `notes/lit-cohen-tal-h4.md` Semantic Scholar 36-citer audit, ECCC, and web search).
- ECCC archives prior to 2024 beyond `TR13-145` / `TR26-243` (covered via arXiv, OpenCitations, and web search).
- Closed-access venues or private manuscripts.
