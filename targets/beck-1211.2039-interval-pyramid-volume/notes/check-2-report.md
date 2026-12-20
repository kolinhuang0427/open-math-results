# `check-2` Verification Report — `targets/beck-1211.2039-interval-pyramid-volume`

- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking citation note on `PROOF.md` L139 below)
- **Date:** `2026-12-20`
- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/1211.2039.src` → `IntervalVectorPolytopes.tex` (`arXiv:1211.2039v2`, `2013-08-12`; *Electronic Journal of Combinatorics* **20**(3), #P22, 2013, `doi:10.37236/2997`):
  - `L908–915` (Proposition 16), `L989–996` (Conjecture 17 + concrete $2^i$-simplex triangulation statement): match `TARGET.md` L22–27 verbatim.
  - `L220`: confirms *volume* means *normalized volume*.
  - `L919` (commented-out proof) & `L896–903` (Example 15): confirm `α_{2,n-i-1}` at `L914`/`L977` is a typo for `α_{2,n-i+1}`.
  - `L963` (commented-out proof): confirms the paper's exact pyramidal regime is `n > 2` and `i <= n/2`.
- **`CHARTER.md` L15 compliance:** **YES.** Unconditionally proves Conjecture 17 **and** the stronger concrete triangulation into $2^i$ simplices (base $\mathcal{B}$ triangulated into $2^i$ $2i$-simplices, iteratively pyramided by $e_{i+1}, \dots, e_{n-i}$ into $2^i$ $n$-simplices each of normalized volume $n - (i+1)$) across the entire pyramidal regime $0 \le i \le n/2, n \ge 2$ (incl. $i = 0$ and degenerate $(2, 1) \mapsto 0$). Non-pyramidal failure for $i > n/2$ is transparently disclosed.

## Independent Exact Verification (Zero Float)

Written independently from `IntervalVectorPolytopes.tex` + `PROOF.md` before reading `verify.py`:
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_beck1211.py`
Command: `.venv/bin/python -B -W error -u .../check2_beck1211.py` — **exit `0`**, AST spotless (`lines=345, bad=[]`, zero floats, zero `ast.Div`, zero `ast.Pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`).

- **All `173` simplices across `n = 2..10, 0 <= i <= n//2`:** exact Bareiss integer $|\det M_S| = |\det N_S| = n - i - 1$ (and degenerate $(2,1)$ confirmed $\{e_1,e_2\} = \{a_0,a_1\}$): **PASS**.
- **Complete geometric triangulation certificate (`n <= 7`):** all **`317` facet checks** verified every simplex facet is either an outer supporting hyperplane of all of $\mathcal{I}_{1,n-i}$ or shared by exactly two simplices on opposite sides: **PASS**.
- **Step 2 covering & uniqueness (`n <= 7`):** 30 deterministic LCG rational convex combinations per `(n, i)` reconstructed identically with nonnegative weights, complementarity $\min(\gamma^*_{k-1}, \beta^*_k) = 0$, and exact Bareiss barycentric-solve agreement: **PASS**.
- **Non-pyramidal exact normalized volumes (pure-integer beneath-beyond convex hull):**
  - `(5, 3)`: exact `vol = 7` ($\neq 2^3(5-4) = 8$): **PASS**.
  - `(6, 4)`: exact `vol = 12` ($\neq 2^4(6-5) = 16$): **PASS**.
  - `(7, 4)`: exact `vol = 30` ($\neq 2^4(7-5) = 32$): **PASS**.

## Author `verify.py` & External AST Audit

- `.venv/bin/python -B -W error -u targets/beck-1211.2039-interval-pyramid-volume/verify.py` — **exit `0`** (`TEST_DETS: PASS`, `TEST_TRIANG: PASS`, `AST_AUDIT: PASS`).
- External AST audit: `verify.py lines= 268 bad= [('import', 11, 'random'), ('importfrom', 12, 'fractions'), ('name', 151, 'random')]` — confirmed strictly exact `fractions.Fraction` and seeded `random.Random(20261220)`; zero floats, zero `ast.Div`, zero `ast.Pow`.

## Line-by-Line Proof Review

- **Setup:** disjointness of $\{e_1,\dots,e_n\}$ and $\{a_0,\dots,a_i\}$ (since $n - i \ge 2$), $|T_S| = n+1$, $|B_S| = 2i+1$, $i = 0$ and $(2,1)$ edge cases all exact.
- **Step 1 (`|det M_S| = n - i - 1`):** unimodular reduction $M_S \to N_S$, reverse-order $d_t = b_{r_t} - b_{r_{t-1}}$, empty-sum boundary cases ($r_{t-1}+2 > r_t$, $r_0 = 0$, $p = 0$, $i = 0$), and final upper-triangular diagonal $(1, \dots, 1, -(n-i-1))$ all exact.
- **Step 2 (Canonical representation & triangulation):** coordinate formula ($\ast$) across all three ranges ($1..i$, $i+1..n-i$, $n-i+1..n$), induction $z^*_k \le z_k$, weight non-negativity, sum $= 1$, complementarity, support in $T_{S(x)}$, uniqueness induction via $\min(\gamma_{k-1}, \beta_k) = 0$, and common-face intersection $\widetilde{\Delta}_S \cap \widetilde{\Delta}_{S'} = \operatorname{conv}(T_S \cap T_{S'})$ all exact.
- **Step 3 (Base triangulation & iterative pyramids):** affine independence of $B_S$, $\alpha^*_j = x_j - \mu(x) = 0$ on $\mathcal{B}$, common-face intersection on $B_S \cap B_{S'}$, and volume additivity all exact.

## Minor Note (Non-Blocking)

1. **`PROOF.md` L139:** states `"(Verified in verify.py / Section 6 note.)"` for the non-pyramidal values `(5,3)->7, (6,4)->12, (7,4)->30`, whereas `verify.py` only checks the pyramidal regime `0 <= i <= n//2`. (All three exact values were independently verified above in `check2_beck1211.py`.)
