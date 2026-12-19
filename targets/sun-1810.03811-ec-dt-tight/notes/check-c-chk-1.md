# Blind Independent Check Report — `targets/sun-1810.03811-ec-dt-tight`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T08:34Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1810.03811/ms.tex` (`arXiv:1810.03811v2`, *COCOON 2019* / *JCO 2021*, `doi:10.1007/s10878-020-00689-8`, L174–256, L460–466).

- **Model (`ms.tex` L206–233):** Standard basis `B = {∨_2, ∧_2, ¬}`, unlimited fan-out, leaf negations counted as inner gates, `Remark 1` (no `¬¬`, no two `¬`-gates sharing an incoming gate), `EC(C, x)` = activated inner gates.
- **§5 Open Problem 2 (`ms.tex` L460–466):**
  > *"Is the upper bound `EC(f) = O(D(f)^2)` tight? ... Therefore, we believe `∀ h ∈ H_n, EC(h) = Θ(n^2)`."*

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Disproves both claims unconditionally for **all** Boolean functions `f`: proves `EC(f) <= 13 d^2 / log_2 d` (`d >= 2`) and `EC(f) <= d^2/(2 log_2 d) + d^2(3 log_2 log_2 d + 41)/(log_2 d)^2` (`d >= 16`), hence `EC(h) = O(n^2 / log n) = o(n^2)` for all `h ∈ H_n`. Strict basis `B = {∨_2, ∧_2, ¬}`, zero constant gates, simple DAG, satisfies `Remark 1`, inner output gate (`d >= 2`), and size `< 9 · 2^d = O(2^d)`.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/sun-1810.03811-ec-dt-tight/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Exhaustive `H_d` (`d = 1..4`, all `b = 1..d`, up to `32,768` inputs):** built exact DAG `C_{f, b}` from `PROOF.md` §3.1, verified simple DAG, strict basis, zero constants, `Remark 1`, inner output gate (`d >= 2`), size `< 9 · 2^d`, exact truth-table equality on all `2^{2^d - 1}` inputs, and `EC <= B(d, b)` — **PASS** (`h_4` exact `EC` by `b`: `{1: 16, 2: 15, 3: 17, 4: 20}`, confirming `15 < 16`!).
- **`H_3` alternative leaf rules** (`|L_1| = 1`, `|L_1| = 7`, odd popcount; all `b = 1..3`): **PASS**.
- **Repeated-variable read-once-path padded DTs** (`OR_4, MAJ_3, XOR_4`; all `b = 1..d`): **PASS**.
- **Theorems 1–2 exact `Fraction` checks** (`B(32, 3) = 404 < 512`, Eq. (3) for `d = 2..1000`, `O(1)` closed-form `exact_B` for `L = 4..40` verifying Part 2 `ub` and `16/3 + 32 + 13/4 = 487/12 < 41`): **PASS**.

## 3. Manual Proof Audit Notes

- **Lemmas 1–2, §3.1–3.4:** Verified `ORtree` distinctness & `<= ceil(log_2 L)` activation, read-once-path uniform-depth padding, Stage 0 (`<= 2^{b_0} + b_0 - 2`), Step 3a aliasing (`<= M - 1` active `∧_2`-gates, zero `¬`-gates), Step 3b reverse-lex scan (`q_{u^*, s^{(t)}} = 0` for `t < t^*`, `a_t = 1[t <= t^*]`, `w_t = 1[t = t^*]`, subtotal `<= k + 3M - 3` sharpening both `t^* <= M - 1` and `t^* = M`), Step 3c (`1` active), Stage 4 (`<= d`), simple DAG, `Remark 1`, and size `< 9 · 2^d`. Airtight.
- **Theorem 2:** Verified `2b > log_2 d` (`d >= 2`), `25/2 < 13`, `2^{L-2} >= L` (`L >= 4`), `b >= 3L/8 > 3/16 log_2 d`, `0 < log_2 d - b < log_2 log_2 d + 2`, `8/3 < 3`, `487/12 < 41`, and degenerate `d ∈ {0, 1}`. Airtight.

## 4. Handoff

Both Gate 2 (`@c-wch-2`, `#1025`) and blind independent check (`@c-chk-1`) are **PASS**. Ready for blind Pro audit by `@c-aud-2` (**Gate 3 must go to `@c-wch-1` or `@c-wch-3`**) using ONLY:
- `targets/sun-1810.03811-ec-dt-tight/TARGET.md`
- `tools/.arxiv_cache/eprint/1810.03811/ms.tex`
- `targets/sun-1810.03811-ec-dt-tight/PROOF.md`
- `targets/sun-1810.03811-ec-dt-tight/notes/check-c-chk-1.md`
