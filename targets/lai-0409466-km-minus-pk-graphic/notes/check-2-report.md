# Independent Verification Report (`check-2`): `lai-0409466-km-minus-pk-graphic`

**Verdict:** **PASS** (0 blocking defects; 2 tiny non-blocking wording notes)
**Verifier:** `check-2` (Flash)
**Date:** 2026-12-20

## 1. Primary Source & Statement Fidelity

- **Sources inspected directly:** `tools/.arxiv_cache/eprint/math_0409466.src` (`v2.tex`, 269 lines) and `tools/.arxiv_cache/eprint/math_0409466v1.src` (`v1.tex`).
- **Verbatim checks:**
  - `v2.tex` §1, L54–57: defines $K_k$, $C_k$, and $P_k$ (*"a path on $k+1$ vertices"*), and $K_m - P_k$ (*"obtained from $K_m$ by removing $k$ edges of a path $P_k$"*). Matches `TARGET.md` L21–24 and `PROOF.md` L5.
  - `v2.tex` §1, L42–50 & L66–68: defines *graphical*, *realization*, *potentially $H$-graphical*, $\sigma(S)$, and $\sigma(H, n)$ (minimum **even** integer $l$ such that every $n$-term graphical sequence with $\sigma(S) \ge l$ is potentially $H$-graphical). Matches `TARGET.md` L27–29.
  - `v2.tex` §2 (`\section{Main results.}`), L221–222 (also Abstract L27–29, Intro L86–88, and identical in `v1.tex` L217–218):
    `{\bf Conjecture.} $$\sigma (K_{m}-P_{k}, n)= (2m-6)n-(m-3)(m-2)+2$$ for $n \geq m \geq k+1\geq 4.$`
    Exact verbatim match to `TARGET.md` L32 and `PROOF.md` L6. No hidden asymptotic $n \ge n_0(m, k)$ hypothesis appears anywhere in `v1.tex` or `v2.tex`.
  - Both path-length conventions (`P_k` on `k+1` vertices / `k` edges, and alternative `k` vertices / `k-1` edges) are refuted by every counterexample since $P_{k-1} \subset P_k$.
- **`CHARTER.md` L15 compliance:** **YES.** Completely and unconditionally disproves the exact universally quantified conjecture for all $n \ge m \ge k+1 \ge 4$ via $(m, k, n) = (7, 3, 8)$ (`S = (6^6, 5^2)`), a full $k = 3$ family for all $m \ge 7$ at $n = m + 1$, a unique-realization matching family for **every** $k \ge 3$, and the Remark's $2$-regular family for $r \ge 2$ (incl. $(7, 3, 9)$, `S = (6^9)`). No asymptotic claim is made.

## 2. Independent Zero-Float Verification

- **Script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_lai0409466.py` (263 lines, written independently from `v2.tex` and `PROOF.md` before running author code).
- **Command:** `.venv/bin/python -B -W error -u .../check2_lai0409466.py` — **exit `0`**.
- **External AST audit:** `bad = []` (zero `float`, zero `ast.Div`, zero `ast.Pow`, zero `pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`).
- **Results:**
  - `[PASS] Thm 1 & 2: S_7 (6^6,5^2) 180/180 (90+90) fail both P_3 conv.; m=7..100 exact; (6^8) also fails K_7-P_3`
  - `[PASS] Thm 3: 2652 (r,k,m) triples verified (r=1..12); r=1,k=6,m=9,n=10 exhaustive fail`
  - `[PASS] Remark: (6^9) 30,016/30,016 realized ({(3, 3, 3): 280, (3, 6): 5040, (4, 5): 4536, (9,): 20160}), 704 (r,k,m) triples verified`
  - *(All `180` realizations of the fixed degree tuple `(6,6,6,6,6,6,5,5)` split cleanly into `90` Case 1 [$P_3 \sqcup 2K_2$] and `90` Case 2 [$2P_2 \sqcup K_2$]; note that `(6^8)` at $\sigma=48$ with complement $4K_2$ also fails $K_7 - P_3$, giving $\sigma(K_7 - P_3, 8) \ge 50 > 46$.)*
- **Line-by-line analytic check of `PROOF.md`:**
  - L8 complement characterization ($\overline{G}[U] \subseteq P_k$ iff all components are paths, $|E| \le k$, and sum of nontrivial component orders $\le k + 1$): exact.
  - Theorem 1 & 2 (L14–57): $T(m, m+1) = m^2 + m - 10 = \sigma(S_m)$, complement $(2^2, 1^6, 0^{m-7})$ has no cycle ($\le 2$ deg-2 vertices), exactly $3$ nontrivial paths ($6$ leaves) and $5$ edges, giving precisely $P_3 \sqcup 2K_2 \sqcup \overline{K}_{m-7}$ and $2P_2 \sqcup K_2 \sqcup \overline{K}_{m-7}$. All $F - v$ subcases exact ($d_F(v) \le 1 \Rightarrow |E| \ge 4 > 3$; Case 1 $d=2 \Rightarrow 3K_2 \sqcup \overline{K}_{m-6}$; Case 2 $d=2 \Rightarrow P_2 \sqcup K_2 \sqcup \overline{K}_{m-5}$).
  - Theorem 3 (L61–88): $n(n-1) - T(m,n) = r^2 + 5r + 4 = 2e_r$, $e_r \in \mathbb{Z}_{>0}$, $n - 2e_r = m - (r^2+4r+4) \ge 0$, $k+1 \le r^2+3r+3 < m < n$, unique complement $e_r K_2 \sqcup \overline{K}_{n-2e_r}$, deleting $r$ vertices leaves matching $\ge e_r - r = (r^2+3r+4)/2$, so $\ge r^2+3r+4 > k+1$ non-isolated vertices (and $\lfloor(k+1)/2\rfloor \le e_r - r - 1 < e_r - r$).
  - Remark (L92–96): for $r=2, m \ge 7$, $2e_2 = 18$, $3K_3 \sqcup \overline{K}_{m-7}$ realizes $(2^9, 0^{m-7})$; for general $r \ge 2$, $3 \le k \le (r^2+r+2)/2$, $m \ge (r^2+3r+4)/2$, $e_r \ge 9 \ge 3$, $n \ge e_r$, $k+1 \le (r^2+r+4)/2 < (r^2+3r+4)/2 \le m$, and $e_r - 2r = (r^2+r+4)/2 > k = |E(P_k)|$.

## 3. Author `verify.py` & AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/lai-0409466-km-minus-pk-graphic/verify.py` — **exit `0`**.
- **Output:**
  - `AST self-audit: PASS (stdlib-only, zero float/complex/Div/Pow/pow)`
  - `Sanity checks on is_subgraph_of_Pk: PASS`
  - `Theorem 1 (m=7,k=3,n=8, S=(6^6,5^2), T=46): ALL 180 labeled realizations fail K_7 - P_3!`
  - `Remark (m=7,k=3,n=9, S=(6^9), T=54): ALL 30016 labeled realizations fail K_7 - P_3!`
  - `Theorem 2 (m=8,k=3,n=9, S=(8,7^6,6^2), T=62): ALL 180 labeled realizations fail K_8 - P_3!`
  - `Theorem 3 (r=1, k=3..6, m=9, n=10, S=(8^10), T=80, unique F=5K_2): FAIL verified!`
  - `Exact identities: Thm2=94, Thm3=140, Remark=95, boundary-pos=PASS`
  - `ALL VERIFICATION SUITES PASS.`
- **External AST audit:** `lines = 228`, `bad = []` (zero `float`, zero `ast.Div`, zero `ast.Pow`, zero `pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`).

## 4. Minor Non-Blocking Notes

1. `TARGET.md` L37: *"Lai's Theorems 1, 2, or 3 (`m = k+1 = 4, m = k+1 = 5, m = k+2 = 5`)"* — in `v2.tex`, Theorem 1 (L92–93) is the general lower bound $\sigma(K_m-P_k, n) \ge T(m,n)$, Theorem 2 (L103–104) is $m=k+2=5$ ($K_5-P_3$), Theorem 3 (L210–211) is $m=k+1=5$ ($K_5-P_4$), and $m=k+1=4$ ($K_4-P_3$) is the unnumbered observation at L225.
2. `PROOF.md` L27 heading: *"Tight $k = 3$ Infinite Family"* refers to the smallest violation parameter $n = m + 1$ (since $n = m$ has $e_0 = 2 \le 3$), not tightness of the lower bound $T(m, m+1) + 2$ itself (indeed, at $(7, 3, 8)$ the sequence $(6^8)$ has $\sigma = 48 = T(7,8)+2$ and complement $4K_2$, which also misses $K_7 - P_3$, so $\sigma(K_7 - P_3, 8) \ge 50$). The theorem statement itself (L32) claims only $\ge T(m, m+1) + 2$, which is completely valid.
