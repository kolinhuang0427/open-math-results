# Gate 1 Independent Verification: `schubert-csl2015.128-single-assign-im`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Date:** 2026-12-23
- **Primary Source:** *LIPIcs* CSL 2015, Vol. 41, pp. 128–143 (`scratch/src_schubert15/paper.pdf`, 16 pp.), `doi:10.4230/LIPIcs.CSL.2015.128`, A. Schubert, W. Dekkers, & H. P. Barendregt, *Automata Theoretic Account of Proof Search* (`Creative Commons License CC-BY` on PDF p. 1).

## 1. File & Hygiene Checks
- `targets/schubert-csl2015.128-single-assign-im/TARGET.md`, `PROOF.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*csl2015.128*`.

## 2. Verbatim Primary Source Alignment
Verified against `LIPIcs.CSL.2015.128.pdf` (`page_text`, pp. 1, 6–13):
- **Definition 8 (p. 133):** multiple-assignment IM `<Sigma, N, Q, q_I, R, delta>`, single-assignment IM iff `|R_0| <= 1` and `|W_0| <= 1`, applicability clauses (`R_0 = W_0 = empty` and `t(pi) = a`, or `t(pi) = <a, x>` and `x in f(r)` for all `r in R_0`), and eq. (2) update rule. Matches `PROOF.md` verbatim (including noting the `P_fin(Q)` typo for `Q^*`).
- **Curry-style Remark, eq. (4) (p. 134):** `f_down^W(l) = f(l) \ {x}` for `l not in W`, `f(l) U {x}` for `l in W`. Exact match.
- **Theorem 15 (pp. 138–139) & §3.4 open question (p. 139):** *"As a result, the machines there are single assignment IM's. It is an open question if the automata are closed on intersection."* Verbatim match.
- **Scope note:** `PROOF.md` settles single-assignment IMs exactly as defined in Definition 8 (`|R_0| <= 1` and `|W_0| <= 1`); the stricter *one-operation* IMs (`|R_0| + |W_0| <= 1`) introduced later in §4 Definition 16 (p. 140) are separate and not claimed.

## 3. Hand Audit of `PROOF.md`
- **Theorem 1 (Construction, `PROOF.md:33–52`):** `R = empty` yields `A' = A` (`|R'| = 0 = 2^0 - 1`). For `R != empty`, `R' = P(R) \ {empty}` (`|R'| = 2^|R| - 1`), `Q' = Q`, `q_I' = q_I`. Case 1 keeps `(empty, empty)` rules unchanged; Case 2 expands `(R_0, W_0) != (empty, empty)` over all `S >= R_0` to `R_S' = empty` (if `S = empty`) else `{S}`, `W_S' = empty` (if `W_0 = empty`) else `{S U W_0}`. Well-formed, finite, single-assignment (`|R_S'|, |W_S'| <= 1`), and `(R_S', W_S') = (empty, empty)` iff Case 1 (preserving the disjoint reading of Def. 8). Sound.
- **Soundness (`L(A') <= L(A)`, `PROOF.md:54–74`):** `f_pi(l) = cup_{T in R', l in T} f_pi'(T)` gives finite sets and `f_eps = f_I`. Case 1 matches identically under both literal and disjoint readings. Case 2 forces `t(pi) = <a, x>` and (if `S != empty`) `x in f_pi'(S)`, hence `x in f_pi(l)` for all `l in R_0`. For `W_0 != empty`, all three subcases (`l in W_0`, `l not in S U W_0`, `l in S \ W_0`) yield `f_{pi·i}(l) = (f_pi)_down^{W_0}(l)` (using `x in f_pi'(S) <= f_pi(l)` in the third subcase). Sound.
- **Completeness (`L(A) <= L(A')`, `PROOF.md:76–106`):** Register profile `S_pi(y) = {l in R : y in f_pi(l)}`. Top-down induction preserves `(I1) y in f_pi'(T) => T <= S_pi(y)` and `(I2) S_pi(y) != empty => y in f_pi'(S_pi(y))`. Base holds vacuously. Case 1 preserves trivially. Case 2 guesses `S = S_pi(x) >= R_0`, which is applicable by `(I2)` when `S != empty`, and for `W_0 != empty` sets `S_{pi·i}(x) = S U W_0` and leaves `S_{pi·i}(y) = S_pi(y)` for `y != x`, preserving both `(I1)` and `(I2)`. Sound.
- **Corollary 2 (`PROOF.md:108–113`):** Combines Theorem 15(2) (and notes the exact disjoint-reading restriction: pair `(empty, empty)` only with `(empty, empty)`, and nonempty only with nonempty) with Theorem 1, giving `|Q'| = |Q_1||Q_2|` and `|R'| = 2^{|R_1|+|R_2|} - 1`. Sound.
- **Curry-style Remark (`PROOF.md:114–116`):** Replacing `W_S'` by `{W_0}` (if `W_0 != empty`) and `empty` (if `W_0 = empty`) correctly handles eq. (4) erasure, including when `W_0 = empty` (`x` removed from all `T in R'`, so `S_{pi·i}(x) = empty`). Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_schubert15.py`, zero floats, written and run before reading `verify.py`):**
  ```
  MULTI_OK mode=literal curry=False trees=87 acc=20 rules_p=34
  MULTI_OK mode=literal curry=True trees=87 acc=20 rules_p=34
  MULTI_OK mode=disjoint curry=False trees=87 acc=14 rules_p=34
  MULTI_OK mode=disjoint curry=True trees=87 acc=11 rules_p=34
  INTER_OK mode=literal trees=87 acc=34 regs=3 rules_sa=34
  INTER_OK mode=disjoint trees=87 acc=7 regs=3 rules_sa=17
  CURRY_ERASURE_OK
  ALL_CLEANROOM_CHECKS_PASSED
  CLEANROOM_EXIT=0
  ```
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/schubert-csl2015.128-single-assign-im/verify.py`):**
  ```
  lines=459 imports=['__future__', 'ast', 'itertools', 'pathlib', 'typing'] floats=0 divs=0 fdivs=0
  PASS inter(trees=380,rules=13,regs=3,acc_lit=142,acc_dis=142) m3(trees=76,rules=29,regs=7,acc_lit=48,acc_dis=21,curry_acc=46,curry_rej=30) m0=ok ast=clean
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Gate 2 pending with `watch-2` (`#811`): verify `1711.05497`, `2405.05670`, `NCMA 2017` Alves–Broda, `TYPES 2020`, `1604.02086`, `1602.04382`, `ENTCS 2019` Alves–Broda, and OpenAlex/arXiv.
