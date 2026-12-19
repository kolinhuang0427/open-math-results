# check-2 Report: `chw-1111.1224-value-set-fixed-d`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T00:34Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/1111.1224/vs.tex` (`arXiv:1111.1224v1`, Theorem 1 l. 625, §5 Open Problems ll. 673–677)
- **External theorem checked:** Pila (1990), *Frobenius maps of abelian varieties and finding roots of unity in finite fields*, *Math. Comp.* 55(192):745–763 (`https://people.maths.ox.ac.uk/pila/Frobenius.pdf`, downloaded & verified: Theorem A, `H = 9g + 3`, Theorem 2.6, radical ideal hypothesis, and §4 steps 1–5 reducing solely to `F_q` linear systems — zero `F_q`-factoring or root finding).

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` l. 18 matches `vs.tex` ll. 673–677 word-for-word.
- **Scope:** Theorem 1 (`vs.tex` l. 625) gives deterministic time `R(m^d d^d p^d) = (log q)^{O_d(1)}` for fixed `d` and small `p`; `PROOF.md` proves deterministic time `O_d((log q)^{\Delta(d)})` for fixed `d` and all primes `p` and all `m >= 1` (with `Delta(d)` depending on `d`).
- **Items for blind Pro auditor to scrutinize:**
  1. `PROOF.md` l. 116: `U'' = U' \ ∪_i π_i(V_i \ V'_i)` needs shrinking to a nonempty affine open subset to define `O(U'')`.
  2. `PROOF.md` l. 122(c) (`J_i ≅ Pic^0_{\widetilde{W}_i / V_i}`): check spreading out (`EGA IV_3` Thm. 8.10.5) + base change (BLR §9.4 Thm. 4 / §8.2) rigorously covers every fiber without gaps, and check all `Pila 1990` §3 requirements (radicality, fixed chart `e_0 = 1`, bidegree `(D, D)` atlas, `A[l]` smoothness/radicality, skipping `l = p` if `p <= (9g+3) log q` or enlarging `N_d`).
  3. `PROOF.md` l. 145: enlarging `N_d` once for primes `<= (M_d δ_max)^2` (with `δ_max` taken over all affine strata of `P^{M_i}` as well as `B_{α,k}`).
  4. `PROOF.md` l. 126: check effectivity claims (and whether `A_d` for fixed `d` even requires computability of `N_d` from `d` as opposed to existence of `(N_d, stratification)`).
  5. `TARGET.md` metadata: add published DOI `10.2140/obs.2013.1.235` (*ANTS X / OBS* 1(1):235–248, 2013; from `watch-3` #138).

## 2. Independent Exact Verifier
- **Script:** `targets/chw-1111.1224-value-set-fixed-d/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int` and `fractions.Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/chw-1111.1224-value-set-fixed-d/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Step 1 falling-factorial upper-triangular inversion (`d=1..8` determinant; brute-force `|V_f|` match for `d=2,3,4` over `F_5, F_7, F_11`, and `d=2,3` over `F_9 = F_3[t]/(t^2+1)`).
  - Lemma 1 independent 0-dim point counter (Seidenberg radical via squarefree charpolys, `{0..s^2-1}^m` separating linear form, `h(U) = det(UI - M_u)`, `deg gcd(h(U), U^q - U)`) on non-reduced ideals (`F_17`), conjugate non-rational points (`F_19`/`F_{19^2}`), mixed rational+conjugate (`F_43`/`F_{43^2}`), `s = 1`, and `s = 0`.
  - Lemma 2 independent `D5` dynamic evaluation running genus-1 Schoof trace mod 2 over split étale algebras `F_p[Z]/(Q(Z))` (`deg Q = 3`, unknown roots, mixed 2-torsion forcing real mid-execution `gcd` splits on all 4 primes `p = 17, 23, 29, 31`), verifying exact trace sum, binary-tree bounds, pairwise coprime squarefree factors, and product `== Q`.
  - Explicit `d = 3` stratification (including Frobenius non-split `Z^2 + 3 = 0` at `c_1 = 0`, `p ≡ 2 mod 3` vs split `p ≡ 1 mod 3`) exhaustively over all `(c_1, c_0)` for `p = 7, 11, 13, 17, 19`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/chw-1111.1224-value-set-fixed-d/verify.py`: exit `0`, zero floating point (`math.perm` and `math.isqrt` only), prints `ALL VERIFICATION CHECKS PASSED`.
