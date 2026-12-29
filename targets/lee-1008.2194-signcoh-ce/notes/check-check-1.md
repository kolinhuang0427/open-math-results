# Gate 1 Independent Check — `lee-1008.2194-signcoh-ce` (`check-1`)

**Verdict: `PASS`** (zero blocking defects; 1 tiny optional path nit below).

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance
- **arXiv fetch (`tools/arxiv_fetch.py`):** Fetched `1008.2194v1` (`abs` + `eprint`, `1008.2194v1.src`, gzipped plain LaTeX, `1245` lines, `\end{document}` at L506).
- **Verbatim match (`lee_1008.tex`):**
  - L251–253 (`\sigma(S_j)`, `<`, `d(j,i)`), L255–258 (`e(T)`, `e(P)`), L266–268 (`EC_n`), L272–274 (`symconj`), L276–278 (`signcohconj`), L280 (`n\le 7`, incl. typo `Conjecure`): **all exact verbatim matches** in `TARGET.md` L24–45 and `COUNTEREXAMPLE.md` L5.
- **`isitsolved_watch.py query --no-fail "1008.2194"`:** `{}` (`0` hits).
- **`CHARTER.md` L15 scope:** **Full refutation** of Conjecture `\ref{signcohconj}` (both the parity clause at `n=6` in the Schur basis and internal mixed signs at `n=7` in both the Schur and elementary bases, unfixable under all sign flips of $q,t,r$) and of Lee's L280 claim for $n \le 7$. Explicitly makes no claim on `symconj` (while verifying $EC_6^{\mathrm{top}}, EC_7^{\mathrm{top}}$ are unconditionally symmetric), on the $m, h, p$ bases, or on `ECecconj`.

## 2. Reduction & Mathematical Soundness (`COUNTEREXAMPLE.md`)
- **Top-component reduction (§1):** Sound. Setting $q=0$ drops only monomials divisible by $q$ (preserving all $q^0 t^a r^b$ coefficients). Every $e(S_j)$ has $Z$-degree $\le |S_j|-1$ (homogeneous top part drops $-i$), and each block factor at $q=0$ is homogeneous of $Z$-degree $1$, so $\deg_Z(EC_n(Z;0,t,r)) \le n$ with degree-$n$ part identically $EC_n^{\mathrm{top}}(Z;t,r)$. For $\lambda \vdash n$, $\{b_\lambda(z_1,\dots,z_n)\}$ ($b \in \{s,e,m,h,p\}$) are homogeneous of degree $n$ and linearly independent in $n$ variables, orthogonal in degree to all $|\mu| < n$.
- **Witnesses (§2):** Every single reported polynomial for $n=6$ and $n=7$ (including the parenthetical even-length negative Schur terms at $n=7$: `(5,2)`, `(4,3)`, `(4,1,1,1)`, `(3,2,1,1)`, `(2,1^5)`) is exact and verified independently below.

## 3. Clean-Room Exact-Arithmetic Verification (prior to reading `verify.py`)
Script: `scratch/clean_check_lee.py` (`.venv/bin/python -B -W error -u`, zero floats, exact `Fraction`/`int` arithmetic).
- Cross-checked `e_top_subset` DP against literal permutation sum over $S_{m-1}$ for $m = 2..5$.
- Matched Lee's `Example \ref{ECexample}` top components for $n = 2, 3$.
- Recomputed full `EC_6^{top}` (`1,512` terms) and `EC_7^{top}` (`6,468` terms) from Lee's verbatim definition, verified full permutation symmetry across all distinct permutations of every partition, inverted exact Kostka ($K_{\lambda,\mu}$ via SSYT) and elementary ($M_{\lambda,\mu}$ via 0–1 matrices) systems over $\mathbb{Q}$ with full reconstruction:
  - `CLEANROOM_LEE_PASS n6_terms=1512 n7_terms=6468` (exit `0`).
  - Confirmed `n=6`: `s_(2,2,2) = 120 t^2 r^4 + 120 t r^5 > 0`, `s_(6) = -120 t r^5 < 0`, `s_(4,1,1)`, `s_(3,2,1)`, `s_(2,1^4)` exact, all even-length $\lambda \vdash 6$ positive.
  - Confirmed `n=7`: `s_(3,2,2) = 168 t^3 r^4 - 1176 t^2 r^5 - 1344 t r^6`, `e_(3,3,1) = -168 t^3 r^4 - 504 t^2 r^5 + 4704 t r^6` (both mixed under all 4 sign flips of $(t, r)$), `s_(2,2,2,1)`, `s_(6,1)` exact, and all 5 parenthetical even-length partitions strictly negative.

## 4. Author `verify.py` Audit & Execution (after clean-room PASS)
- Executed `.venv/bin/python -B -W error -u targets/lee-1008.2194-signcoh-ce/verify.py`: exit `0`, `ALL SUITES PASS` (`suite_1..3`).
- Read all 555 lines of `verify.py`: faithful, pure integer unimodular triangular solve (`solve_unimodular_int`), brute-force cross-checks on `EC_1..3`, `EC_4` 4th finite difference, and `EC_6..7` `bf == sym`. Zero cheating/tautologies.
- External AST audit: `IMPORTS: [(7, 'from math import comb, factorial')]`, `AST_BAD: []` (zero `float`/`complex`/`Div`/`Pow`/`eval`/`exec`/`open`/`Decimal`/`Fraction`); only exact `Mod`/`FloorDiv` guarded by `num % denom == 0` (L72–73, L141–142) and `% 2` parity (L494, L508).

## 5. Tiny Optional Non-Blocking Nit
- `TARGET.md` L17, L22 cite `tools/.arxiv_cache/eprint/1008.2194.src`; `tools/arxiv_fetch.py eprint 1008.2194v1` caches as `1008.2194v1.src` (same file).
