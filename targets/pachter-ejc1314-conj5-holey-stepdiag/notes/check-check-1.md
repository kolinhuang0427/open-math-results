# Gate 1 Independent Verification — `pachter-ejc1314-conj5-holey-stepdiag`

**Verdict: `PASS`** (0 blocking defects; 1 tiny non-blocking remark on `COUNTEREXAMPLE.md:99-101` Kasteleyn phrasing)

## 1. Files, Dedup, and Hygiene

- Required files present: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/novelty-scout-2.md`.
- No `CONTESTED.md`; `find targets/pachter-ejc1314-conj5-holey-stepdiag/ \( -name "__pycache__" -o -name "*.pyc" \)` returned empty.
- Local dedup clean across `INDEX.md`, `RESULTS.md`, and `targets/` (sole hit: `pachter-ejc1314-conj5-holey-stepdiag`).
- Prose hygiene clean (sole grep hit: `TARGET.md:3:owner: scout-2`); bare `status: candidate`, `owner: scout-2`, top-level `source`/`doi`/`identifiers`/`vor_url`/`license`, `## Scope and Non-Claims`, and relative links only.

## 2. Primary Source Check

- Downloaded compiled VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v4i1r29/pdf`, 10 pp., 115,791 bytes, HTTP 200) to `scratch/pachter97/paper.pdf`.
- Visually verified pages 1, 8, and 9 via `page_image` (`high`):
  - Title, author, affiliation, and header dates (`Submitted: September 24, 1997; Accepted: November 8, 1997`) match `TARGET.md:4,18`. (Residual: OJS HTML metadata line `TARGET.md:19` not separately re-fetched this pass.)
  - Figure 3 (p. 8) visually confirms the $n = 3$ step-diagonal placement $d_t = \{(t, t), (t, t+1)\}$ ($t = 0, \dots, n-1$) from the lower-left corner.
  - Conjectures 2–5 (p. 9, eqs. 15–17) match `TARGET.md:31-42` verbatim.

## 3. Hand Audit of Counterexample & Tables

- **Primary counterexample ($H(4,1)$, $k = 2$):** $8 \times 8$ grid minus $\{3,4\}^2$ minus $d_0 = \{(0,0),(0,1)\}$ and $d_1 = \{(1,1),(1,2)\}$ ($56$ cells). Exact tiling count is $\#G = 53{,}858 = 2^1 \cdot 26{,}929$, with $164^2 = 26{,}896 < 26{,}929 < 27{,}225 = 165^2$, directly refuting the consecutive-removal squareness clause of Conjecture 2 as extended to all holey squares by Conjecture 5.
- **Alternative interpretations ruled out:**
  - Vertical corner orientation $\{(0,0),(1,0)\}, \{(1,1),(2,1)\}$ gives the same count $53{,}858$ by $D_4$ symmetry.
  - Reverse order from the hole corner fails immediately: $d_2 \mapsto 353{,}604 = 2^2 \cdot 88{,}401$ ($297^2 < 88{,}401 < 298^2$), and $d_2, d_1 \mapsto 60{,}282 = 2^1 \cdot 30{,}141$ ($173^2 < 30{,}141 < 174^2$).
  - Primal-edge-only deletion fails Conjecture 2 on $4 \times 4$ ($13$ tilings for both edges removed).
- **Tables 1–3 & minimality:** Every single entry of Table 1 ($m=0, n=2..5$), Table 2 ($19$ rows), and Table 3 ($10$ single-domino checks confirming Conjecture 3!) verified independently by both DP and exact CRT Kasteleyn determinant. Note $H(2,1)$ has $n-m=1$, and $H(3,1), H(4,2)$ have $n-m=2$ (all square odd parts), making $H(4,1), k=2$ the smallest counterexample.
- **Minor remark (`COUNTEREXAMPLE.md:99-101`):** For the central $2m \times 2m$ hole cycle ($L = 8m+4$, $I = 4m^2$), the Kasteleyn edge-weight product is $(+1)^{4m+2}(-1)^{(n-m-1)(2m+1)}(-1)^{(n+m)(2m+1)} = -1$, exact; the sentence about deleting $d_t$ preserving parity on an "enlarged face" is slightly informal when $d_t$ interacts with the outer boundary, though exactness holds and is confirmed empirically across all Table 1–3 entries by both algorithms.

## 4. Clean-Room & `verify.py` Audit

- **Clean-room script** (`scratch/check_pachter97.py`, written and run before reading `verify.py`): independent broken-profile DP + independent Kasteleyn determinant (extended-Euclid inverse, binary long division, 3-prime CRT) checked all $18$ Table 1 entries (CRT for $n \le 4$), all $19$ Table 2 entries (DP + CRT), all $10$ Table 3 entries (DP + CRT), both reverse-order $H(4,1)$ cases, vertical orientation ($53{,}858$), and all $4$ non-square brackets. Output (exit `0`):
  - `CLEAN_ROOM_PACHTER97_OK t1=18 t2=19 t3=10 rev=2 vert=53858`
- **Finder `verify.py` (377 lines):** read in full; matches `COUNTEREXAMPLE.md` verbatim.
  - External AST audit: `IMPORTS: ['ast', 'pathlib']`; `EXT_AST_HITS` contains only integer `%` (`Mod` at lines `150, 154, 155, 193, 205, 207, 213, 216, 226, 227, 274`) — zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Pow`/`pow`/`round`/`divmod`/`eval`/`exec`/`compile`/`__import__`.
  - Execution (`.venv/bin/python -B -W error -u targets/pachter-ejc1314-conj5-holey-stepdiag/verify.py`): exit `0`, printing `AST_SELF_AUDIT=PASS`, `SUITE1_OK full_n=2..5 h31_h42=PASS singles_conj3=PASS primal_edge_4x4=13`, `SUITE2_OK h41_k2=53858 odd=26929 bracket=164^2..165^2 rev_k1=353604 rev_k2=60282`, `SUITE3_OK h51_k2=1577868964 h51_k3=2423906 h52_k2=10676402`, `SUITE4_OK kasteleyn_crt_cases=13 primes=[1000000007, 1000000009, 998244353]`, `ALL_CHECKS_PASSED`.
