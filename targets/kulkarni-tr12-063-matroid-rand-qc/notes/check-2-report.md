# Independent Check Report (`check-2`): `kulkarni-tr12-063-matroid-rand-qc`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T01:59Z`
- **Verdict:** **PASS** (primary-source fidelity PASS with source notes below; proof mathematically verified on all steps; independent zero-float exact verifier PASS; 1 minor non-blocking parenthetical nit)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `ECCC TR12-063` and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`ECCC TR12-063` Full 18-Page PDF)

Downloaded full PDF directly from `https://eccc.weizmann.ac.il/report/2012/063/download/` (18 pages, 608 KB):

- **Verbatim match:** Abstract (p. 1) matches [`TARGET.md`](../TARGET.md) L22 verbatim; Theorem 3 (p. 5) matches [`TARGET.md`](../TARGET.md) L25 verbatim: `If M is a bridgeless matroid on ground set [n] then R(f_M) = Ω(n/log n).`
- **Whether `Ω(n)` is posed explicitly:** `TR12-063` has **no** separate Open Problems section and does not state a formal "Open Problem: is `R(f_M) = Ω(n)`?" sentence; p. 5 introduces Theorem 3 as *"We obtain a nearly optimal lower bound on the randomized query complexity of matroids"* (gap `Ω(n/log n)` vs trivial `O(n)`). Note p. 17 Acknowledgements (*"gives Ω(n) bound ... earlier version claimed a waker bound of Ω(n/log n)"*) refers to **Theorem 1** (`D_⊕` / Fourier sparsity), NOT Theorem 3. (Triage/auditor may weigh this alongside Gate 2 novelty — note the half-page proof closes a 2012 paper's stated `log n` gap in full generality.)
- **Convention & model notes:**
  - `TR12-063` §2.1 (p. 6) defines `f_M(x) := 0 <=> S(x) ∈ M` (the *negation* of its own abstract p. 1 and of `PROOF.md` L20 `f_M(x) = 1 <=> S_x ∈ I`). This leaves `R_ε` and `R_0` invariant and swaps `R_ε^1 ↔ R_ε^0` (both proved `>= (1-ε)n/2` in `PROOF.md`).
  - `TR12-063` §1.1 (p. 2) defines `R(f)` using worst-case query count `max_x max_{T ∈ supp(R_f)} C(T, x)`, which is `>=` the expected query count `max_x E[cost(T, x)]` lower-bounded in `PROOF.md` (so `PROOF.md`'s lower bound is strictly stronger).
  - `TR12-063` Proposition 1 (p. 7) already proves the transversal-complement basis partition using complete ear decompositions (citing Coullard–Hellerstein [10]); `PROOF.md` Lemma 1 proves it self-containedly by induction using submodularity.

## 2. Independent Mechanical Verification

Pure exact-integer / `Fraction` script (zero floats), checking:
1. Lemma 2 algebraic identity `(1/k)((k-L)L + L(L+1)/2) == L(2k-L+1)/(2k) >= L/2` for all `1 <= k <= 50`, `0 <= L <= k` (and `== (k+1)/2` when `L = k`); sequence bounds for `1 <= k <= 4` (with minimal and redundant costs); exhaustive simulation of all `74` non-redundant depth-`<= 2` deterministic decision trees on `k = 2`; redundant-query tree on `k = 3`.
2. `16` finite bridgeless matroids (`U_{0,0}`, `U_{0,1}`, `U_{0,3}`, `C_2`, `U_{1,3}`, `C_3`, `C_4`, non-binary `U_{2,4}`, `U_{2,5}`, `K_4 - e`, `K_4`, `C_3 ⊕ C_3`, `C_3 ⊕ U_{0,1} ⊕ C_2`, `K_{2,3}`, non-graphic Fano `F_7`, and non-binary non-Fano `F_7^-`): verified matroid axioms (non-empty, hereditary, augmentation), submodularity (`n <= 5`), bridgelessness, Lemma 1 partition (both smallest-circuit and largest-circuit choices), **exhaustive** verification that every transversal complement is a basis and every single restoration is dependent, and exact coupled-distribution verification of `Pr[T(X) != T(X')] <= (2/n) E_{μ_1}[cost(T, X)]` and error-cost bounds across multiple query orders, truncation depths, and fallback bits.
3. Exact zero-error DP confirming `min_{zero-error T} E_{μ_1}[cost(T, X)] >= n - r/2` on `U_{0,5}` (`= 5`, tight), `U_{4,5}` (`= 3`, tight), `U_{1,2}^{⊕ 3}` (`= 9/2`, tight), `U_{2,4}` (`>= 3`), `U_{1,3}` (`>= 5/2`), and `U_{n-1,n}` for `n = 1..6` (`= (n+1)/2`, tight), plus Remarks 2 & 3 (`U_{3,3}` non-bridgeless with `f_M ≡ 1`).

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/kulkarni-tr12-063-matroid-rand-qc/notes/check-2-verify.py
CHECK 1 PASS: Lemma 2 exact algebra (k<=50), sequence bounds (k<=4), all 74 trees on k=2, and redundant-query tree on k=3
CHECK 2 PASS: All 16 finite bridgeless matroids (incl. U_0,0, U_2,4, U_2,5, K4, K2,3, C3+C3, C3+loop+C2, F_7, F_7^-) passed axioms, Lemma 1 (both min/max circuit orders, exhaustive transversals), and exact coupling inequality
CHECK 3 PASS: Exact zero-error DP confirms tightness on U_0,5 (=5), U_4,5 (=3), U_1,2^(+3) (=9/2), U_n-1,n (n=1..6), plus Remarks 2 & 3 and R_{1/3} >= n/6
PASS
```

Exit code: `0`. (Warnings treated as errors; zero warnings.)

## 3. Minor Non-Blocking Nit

- [`PROOF.md`](../PROOF.md) L93 parenthetical sanity check states that if `T` fails to halt on `y = 1^{E_i}` after `L < k` queries to `E_i`, then `Q_i(x^{(e)}) = ∞` for `e ∉ {s_1, ..., s_L}`. That is true for trees purely on `{0,1}^{E_i}`, whereas on the full ground set `E` a non-halting tree could loop on coordinates *outside* `E_i` with finite `Q_i(x^{(e)}) >= L`. Lemma 2(1) still holds unconditionally since `Q_i(x^{(e)}) >= L` suffices.
- Recommend noting `TR12-063` §2.1's negated `f_M` convention (`0` = independent) in `TARGET.md` / `PROOF.md` for precision.
