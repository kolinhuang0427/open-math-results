# Independent Verification Report (`check-3`) — Pass-2

- **Target:** `targets/sloan-tr05-023-biclique-min-volume/`
- **Primary source:** Robert H. Sloan, Balázs Szörényi, and György Turán, *"On $k$-term DNF with the largest number of prime implicants"*, `ECCC TR05-023` (Feb 8, 2005), Section 7 pp. 13–14 (`tools/.eccc_cache/TR05-023.pdf`) / *SIDMA* **21**(4):987–998 (2008), `doi:10.1137/050632026`.
- **Verdict:** **PASS** (Pass-2: `B1`, `N1`, `N2` all fixed cleanly; `watch-5` and `watch-6` already cleared).

---

## 1. Statement Faithfulness (`tools/.eccc_cache/TR05-023.pdf` pp. 13–14)

Verified verbatim against `tools/.eccc_cache/TR05-023.pdf` Section 7 (*"Partitions of complete graphs into complete bipartite graphs"*, pp. 13–14):
- Definitions of $d_{\mathcal{G}}(v)$ and $\mathrm{vol}(\mathcal{G}) = \sum_v 2^{-d_{\mathcal{G}}(v)}$, `Corollary 17`, and the open problem *"Among the partitions of $K_r$ into $r - 1$ complete bipartite graphs, which ones have minimal volume?"* match `TARGET.md` L13–18 verbatim.
- By Graham–Pollak (1971), no $(r-1)$-biclique partition of $K_r$ can contain an empty biclique, matching `PROOF.md` L3.

---

## 2. Pass-2 Fixes Verified (`PROOF.md` & `verify.py`)

- **`B1` (`PROOF.md L116` & `verify.py L279`):** `PROOF.md L116` now reads `- 3m`, matching the exact expansion of `L112` with $k = r - 1 - m$, and `verify.py L279` explicitly asserts `num8 == -m * m - 2 * m * q + 2 * m * r - 3 * m + 4 * q * r - 2 * q - 2 * r * r + 8 * r` across all $r = 4..200$, $1 \le m \le r - 2$.
- **`N1` (`PROOF.md L73`):** Fixed to `(equality at $n = 0$, strict inequality $2 > \frac{3}{2}$ at $n = 1$, and $2^{n+1} \ge 2 + n \ge 1 + \frac{n+1}{2}$ for $n \ge 1$)`.
- **`N2` (`PROOF.md L131`):** Updated to accurately describe the explicit check across all $r = 4..200$, $1 \le m \le r - 2$.

---

## 3. Post-Edit Verification Runs

1. **Independent exact verifier ([`indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/sloan-tr05-023-biclique-min-volume/notes/indep_check_check-3.py)):**
   - AST check: `lines=478 floats=0 div=0 random=0`.
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python targets/sloan-tr05-023-biclique-min-volume/notes/indep_check_check-3.py`
   - Output (`exit 0`, `0.49 real`, `20,758,528` B max RSS):
     - `Exhaustive r=1..5 partitions: [(1, 1, 1, Fraction(1, 1)), (2, 1, 1, Fraction(1, 1)), (3, 3, 3, Fraction(1, 1)), (4, 23, 8, Fraction(7, 8)), (5, 405, 120, Fraction(13, 16))]`
     - `Step 1 almost-regular tournament partitions verified: r=1..60`
     - `Step 3 discrete convexity & fixed-sum checks: 219`
     - `Step 4 Lemma 2 checks=1000 (equality at s in {0,1}), Case 4a+4b algebraic checks=7137 (r=4..120)`
     - `Explicit non-star witnesses (I_0, I_A, I_B, I_00) r=6..7 verified: 4`
     - `INDEP_CHECK_3_SLOAN_TR05_023_PASS (369 ms)`

2. **Target verifier ([`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/sloan-tr05-023-biclique-min-volume/verify.py)):**
   - AST check: `lines=297 floats=0 div=0 random=0`.
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python targets/sloan-tr05-023-biclique-min-volume/verify.py`
   - Output (`exit 0`, `0.77 real`, `23,560,192` B max RSS):
     - `Suite 0 PASS: verify.py AST purity clean (0 floats, 0 '/', 0 float(), 0 random).`
     - `Suite 1 PASS: Exhaustive exact search for K_3..K_6 matches V_min(r) and characterization (100% of minimizers).`
     - `Suite 2 PASS: Constructive almost-regular star-tournament partitions verified for r=1..50.`
     - `Suite 3 PASS: Lemma 2 and all algebraic Case 4a/4b inequalities verified exactly for r=4..200.`
     - `ALL VERIFICATION SUITES PASS`
