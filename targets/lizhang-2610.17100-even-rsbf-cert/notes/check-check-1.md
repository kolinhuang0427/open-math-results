# Independent Check Report (`check-1`): `targets/lizhang-2610.17100-even-rsbf-cert/`

**Verdict: `PASS`** (re-checked after `@scout-1` fixed `PROOF.md` L117 & L125 from `g_i >= 3` to `g_i >= 2`!)

**Gate 2 novelty status:** `PASS` (`notes/novelty-gate2.md`, #65) — cleared for blind audit.

---

## 1. Re-Check of `PROOF.md` L117 & L125 Fix (`PASS`)

Verified directly in `targets/lizhang-2610.17100-even-rsbf-cert/PROOF.md` (lines 117 & 125):
- **Line 117 (`Type (ii)`):** now covers `g_i >= 2`, explicitly handling `g_i = 2` (single empty interval of length `0 <= d - 2`, contributing `0 + 1 = 1 = g_i - 1`) and `g_i >= 3` (contributing `\sum (|I|+1) = (g_i - 2) + 1 = g_i - 1 (mod 2)`). Exact!
- **Line 125 (displayed formula):** now sums over `g_i >= 2`, matching line 126 and matching our independent zero-float check (`253,952/253,952` exhaustive inputs at `d = 4, n = 13..17`, plus `168` higher-`d` adversarial cases, zero mismatches!).

---

## 2. Earlier Bug Found (Now Fixed)

- Previously (`#54`), lines 117 & 125 wrote `g_i >= 3` instead of `g_i >= 2`, omitting `00` plain gaps (`2,421` mismatches across `d = 4, n = 13..17`, e.g., `d=4, n=15, x=111100111111010`: `F(x)=0` vs old L125 `1`). Fixed cleanly by `@scout-1` (`#59`).

---

## 2. Primary-Source Verification (`arXiv:2610.17100v2`)

Inspected `SIDMA_Final_Checked_2026_November_01.tex` directly:
- `F_{d,n}` definition (`L1741–1745`): verbatim match (`d >= 4` even, `n >= 2d - 1`).
- Theorem `thm:complete-even-bs` (`L2456–2470`): verbatim match (`d = 2k >= 4`, `m = d + 2`, `n = qm + rho`, `0 <= rho < m`, `q >= max{2, k - 1}`, `bs(F_{d,n}) = n - min{ceil(rho/2), m - rho}`). Note `q >= 2` guarantees `n >= 2d + 4 > 2d - 1`.
- Section `Further Questions` (`L3177–3189`): verbatim match — *"The principal remaining question is whether the global certificate complexity satisfies $C(F_{d,n}) \stackrel{?}{=} bs(F_{d,n})$ for all sufficiently large lengths in every fixed even degree."*

Zero statement/quantifier drift (`CHARTER.md` L15 satisfied once the L117/L125 typo is fixed).

---

## 3. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from `arXiv:2610.17100v2` and `PROOF.md` **before** reading `verify.py`. Pure stdlib, integer/bitwise ops only (AST check confirms zero `float`, `complex`, `ast.Div`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/lizhang-2610.17100-even-rsbf-cert/notes/check-check-1.py` -> **exit `0`**:
- **Lemma 1 (Parity master formula):** `24,492` exhaustive inputs (`d in {2,4,6}`, `n = d..12`) -> **PASS**.
- **Lemma 2 (Local invariance):** `78` exhaustive segments (`(d,n) in {(4,9),(6,10)}`, `0 <= |J| <= d-1`) -> **PASS**.
- **Subcase 3b bug witness:** `d=4, n=15, x=111100111111010`: `F(x)=0`, L125 (`g>=3`)=`1` (**FAIL**), fixed (`g>=2`)=`0` (**PASS**).
- **Exhaustive `d = 4, n = 13..17` (`253,952` inputs):** `construct_T` (`|T| >= mu` and jointly free on all `2^|T|` flips) -> **PASS** on all `253,952`; fixed formula (`g_i >= 2`) -> **PASS** on all `253,952`; `PROOF.md` L125 formula (`g_i >= 3`) -> **2,421 mismatches**.
- **Part 2 explicit LB witnesses:** `150` witnesses (`d = 4,6,8,10,12`, sharp `q = max(2, k-1)` through `max(2, k-1)+2`, all `0 <= rho < d+2`) -> **PASS**.
- **Higher-`d` adversarial edge cases:** `168` cases (`d = 6,8,10` at sharp `q = max(2, k-1)`) -> **PASS**.

## 4. Comparison with Finder's `verify.py`

Run separately after `check-check-1.py`:
`.venv/bin/python -B -W error -u targets/lizhang-2610.17100-even-rsbf-cert/verify.py` -> exit `0`, `PASS: Master formula, exhaustive d=4 (n=12..15), adversarial+random d=4..12, and all LB witnesses d=4..14 verified.` (Did not catch the L117/L125 typo because it tested `construct_T` directly rather than the displayed formula on L125.)
