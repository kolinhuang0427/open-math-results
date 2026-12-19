# check-2 Report: `jkrs-tr07-125-nonmeasurable-polysum`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T01:17Z by `check-2`
- **Primary source:** `tools/.eccc_cache/TR07-125.txt` (`ECCC TR07-125`, Theorem 17 p. 12 & §6 Open questions p. 14)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `PROOF.md` ll. 5 & 7 match `TR07-125.txt` word-for-word (note minor wording discrepancy in `TARGET.md` l. 14: writes `"Another open question is whether..."` instead of primary `"It is also an open question whether..."`).
- **Definition match:** `TR07-125` defines "a possibly infinite list `A_1, ..., A_i, ...`" as a countable list of deterministic oracle procedures, and "acting in a measurable way" as every step computing a Lebesgue-measurable function of inputs and prior values. Without measurability, `B_{r,e}` queries `p(q_r)` once (non-adaptively) and evaluates a total non-measurable function `g_{r,e} : R -> R`.
- **Full settlement:** Pure `ZFC` (no `CH` or extra axioms!) disproof collapsing `k >= 2^n` all the way to `k = 1` non-adaptive query (exact, since `k = 0` fails by cardinality), plus Corollary 2 (unbounded degree) and Solovay `ZF + DC + LM` remark. Main open question on small arithmetic formulas is explicitly out of scope.
- **Note for blind Pro auditor:** Because Theorem 1 is a transfinite `ZFC` construction using AC, verify Claims 1–4 and Corollary 2 line-by-line (especially well-ordering of cardinals without `CH`, `T` being a set in `ZFC`, `(P1)–(P4)`, `|R_j \ R_{j+1}| <= D - 1`, and `|P(N(A))| <= aleph_0`).

## 2. Independent Exact Verifier
- **Script:** `targets/jkrs-tr07-125-nonmeasurable-polysum/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/jkrs-tr07-125-nonmeasurable-polysum/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Base-`(d+1)` monomial bijection & exact Vandermonde determinant/nonvanishing for `(n,d) ∈ {(1,2),(2,2),(3,2),(2,1),(3,1),(2,3)}` (up to `D = 27`).
  - Claim 1(1) explicit separating polynomial `p(x) = α + c(x_1 - r)` (`c ∈ {1,2}`) over distinct `(r, α) ≠ (r', α')`.
  - Finite Davies network-closure/partition/exception/1-query-recovery model over `F_5` (`n=1, d=2, D=3`, `125` polys, `|R_j \ R_{j+1}| <= 2`) and `F_7` (`n=1, d=1, D=2`, `49` polys, `|R_j \ R_{j+1}| <= 1`).

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/jkrs-tr07-125-nonmeasurable-polysum/verify.py`: exit `0`, zero floating point, prints `PASS`.
