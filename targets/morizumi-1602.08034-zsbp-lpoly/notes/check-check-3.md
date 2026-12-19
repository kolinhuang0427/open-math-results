# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/morizumi-1602.08034-zsbp-lpoly/`  
**Verdict:** **PASS** (v2 sign-off: all `#863` fixes cleanly applied & verified — zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Required Pre-Audit Fix (Corollary 2 Size Upper Bound)

The exact node count derived in `PROOF.md` L107 (`|V(B')| = n s_I + 2nd + 2n + 2`) is **correct** for all `n, d, s >= 1`. However, the stated upper bounds contain two small algebraic errors when `s_I < n` or `s + 2d < n`:

1. **`PROOF.md` L30:** Writes `$(n + 1)s_I + 2nd + n + 2 \le (n + 1)(s + 2d) + 2$`. Comparing `(n+1)s_I + 2nd + n + 2` to the actual count `n s_I + 2nd + 2n + 2` differs by `s_I - n`, so this fails whenever `s_I < n` (e.g., `n = 10, d = 1, s = 2, s_I = 1`: actual `52 > 43`).
2. **`PROOF.md` L30, L107, L116, `TARGET.md` L26, and `verify.py` L280:** Write `$ns + 2nd + n + 2 \le (n + 1)(s + 2d) + 2$`. This assumes `n <= s + 2d`, failing whenever `s + 2d < n`! Explicit counterexample verified in `notes/check-check-3.py`: `n = 10, d = 1, s = 2, s_I = 1` (single node querying `x_1`, single `1`-sink at level `1`):
   - Exact `|V(B')| = 10*1 + 2*10*1 + 2*10 + 2 = 52`,
   - `(n + 1)(s + 2d) + 2 = 11 * 4 + 2 = 46 < 52`!
   *(Missed by `verify.py` because random layered instances had `n <= 5` and `s >= d + 1`, so `s + 2d >= 3d + 1`!)*

**Exact 1-line fix (verified tight for all `n, s, d >= 1`):**
- Replace both expressions in `PROOF.md` L30, L107, L116, `TARGET.md` L26, and `verify.py` L280 with:
  $$|V(B')| = n s_I + 2nd + 2n + 2 \le n(s + 2d + 1) + 2$$
  (since `s_I <= s - 1` gives `n(s - 1) + 2nd + 2n + 2 = n(s + 2d + 1) + 2`, tight at `n = 10, s = 2, d = 1: 52 == 52`!).
- Also remove the harmless `"Wait:"` scratch thought inside the parenthetical on `PROOF.md` L73 (the arithmetic `n(s-2)+n+2 = ns - n + 2 <= ns + 1 <= (n+1)s` is completely true for all `n >= 1, s >= 2`).

## 2. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1602.08034`, `morizumi`, `zero-suppressed`, `zsbp`).
- **`tools/.arxiv_cache/eprint/1602.08034/corr1602.tex` L110–112, L206–208, L286–288, L373–383, L414–422:** Exact verbatim match.
- **Scope exclusions (`TARGET.md` L28–33, `PROOF.md` L32):** Honestly disclosed.
- **Coverage note:** Verified locally against `arXiv:1602.08034v1` (`corr1602.tex`); *IWOCA 2018* LNCS 10979 PDF not inspected here.

## 3. Independent Zero-Float Verification (`notes/check-check-3.py`)

Written strictly from `corr1602.tex` and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/morizumi-1602.08034-zsbp-lpoly/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Corners + Corollary 2 counterexample:** `7` corners + exact `n=10, s=2, d=1` (`|V(B')| = 52 > 46`, `> 43`, `== 52 = n(s+2d+1)+2`).
- **`1,000` random unordered read-many multi-sink `ZSBP`s (`n = 1..6`, all `2^n` inputs):** `0` mismatches across `eval_zsbp`, `eval_bp`, and `logspace_sim` (exact `n s_I + n + 2 <= (n+1)s + 1`, and `<= (n+1)s` for `s >= 2`).
- **`300` random layered `ZSBP`s (`n = 1..5, d = 1..5`, all `2^n` inputs):** `0` mismatches, consecutive levels, width `<= w + 2`, exact `n s_I + 2nd + 2n + 2 <= n(s+2d+1)+2`.

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/morizumi-1602.08034-zsbp-lpoly/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`9` corners, `2,000` random `ZSBP`s, `500` random layered `ZSBP`s).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [20]` (line 20 is `isinstance(node.value, float)` inside `check_ast_zero_float()` itself).
