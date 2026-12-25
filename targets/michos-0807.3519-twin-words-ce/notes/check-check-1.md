# Gate 1 Independent Check — `michos-0807.3519-twin-words-ce`

- **Checker:** `check-1`
- **Candidate:** `targets/michos-0807.3519-twin-words-ce/` (`#2258`, `@scout-5`)
- **Verdict:** **PASS** (with minor non-blocking precision nits below)

## 1. Primary-Source Statement Match & Scope

- **Sources extracted:**
  - `tools/.arxiv_cache/eprint/0807.3519.src` → scratch `src_0807/paper.tex` (1824 lines; Michos, *On the support of the free Lie algebra: the Schützenberger problems*, *DMTCS* vol. 12:3, 2010).
  - `tools/.arxiv_cache/eprint/1011.1528.src` → scratch `src_1011/paper.tex` (2222 lines; Michos, *On twin and anti-twin words in the support of the free Lie algebra*, *J. Algebraic Combin.* 36:355–388, 2012).
- **Verbatim matches confirmed:**
  - `0807.3519v1`: `conjtwinantiZ` (L503–512), `conjtabloidZ` (L1232–1241), `conjpn` (L1630–1639), plus supporting definitions `l` (L235–238), scalar product (L246), `l*` adjoint (L252), `eq:defrecl*` (L258), `multln` (L952–955), `defrecpn` (L1362–1372) — all match `TARGET.md` verbatim.
  - `1011.1528v1`: `theo:1` (L113–117), `theo:2` (L127–137), `dynktabloid` (L159–170) — all match verbatim and sit inside the active document (before `\end{document}` at L2013).
- **DOIs verified (`doi.org` CSL-JSON, HTTP 302 → 200):**
  - `10.46298/dmtcs.521`: *On the support of the free Lie algebra: the Schutzenberger problems*, Ioannis C. Michos, *DMTCS* vol. 12:3 (2010).
  - `10.1007/s10801-011-0339-8`: *On twin and anti-twin words in the support of the free Lie algebra*, Ioannis C. Michos, *J. Algebraic Combin.* 36:355–388 (2011-12-28).
- **`isitsolved_watch.py query --no-fail`:** `0807.3519` (`{}`), `1011.1528` (`{}`), `Michos` (`{}`).
- **`CHARTER.md` L15 compliance:** Exact full disproof of all three conjectures (`conjtwinantiZ`, `conjtabloidZ`, `conjpn`, both parts (i) and (ii)) AND published Theorems `theo:1`, `theo:2`, `dynktabloid` of `1011.1528v1`, at length `n = 8` over `{a, b}`.

## 2. Independent Clean-Room Exact Verification (before reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_michos.py`
Command: `.venv/bin/python -B -W error -u .../scratch/clean_check_michos.py` → **exit 0**:

```
CHECK_LSTAR_8_PASS: {'abaaaaba': 10, 'baaaaaba': -10, 'abaaabaa': 12, 'baaaabaa': -12, 'abaabaaa': 6, 'baaabaaa': -6}
CHECK_ADJOINT_256_PASS nz=6
CHECK_DYNKIN_8_PASS: {(2, 5): 6, (2, 6): 12, (2, 7): 10, (1, 5): -6, (1, 6): -12, (1, 7): -10}
CHECK_P8_PASS: {(7,): -10, (6,): -12, (5,): -6}
EXHAUSTIVE_LE8_PASS
COMPANION_9_14_20_PASS
CLEANROOM_MICHOS_PASS
```

Checked independently from first principles:
- `l*(aaabaaba) = l*(abaaabaa) = -l*(aabaaaba) = -l*(abaabaaa) != 0` matches `COUNTEREXAMPLE.md` L28–30 verbatim.
- Adjoint check `(l(x), w) = (l*(w), x)` over all `2^8 = 256` words `x in {a, b}^8` matches the 6-row table in `COUNTEREXAMPLE.md` L35–42 verbatim (max coeff `12` at `abaaabaa`).
- Direct expansion of `l_8 = (1 - zeta_2)...(1 - zeta_8)` in `Z[S_8]` (128 signed terms, right-to-left composition) on `t_1, t_2, t_3` matches `COUNTEREXAMPLE.md` L57–58 verbatim (and agrees with `(x_1 - x_2) * p_8(I)`).
- Exact `p_8({4,7}) = p_8({2,6}) = -p_8({3,7}) = -6x_5 - 12x_6 - 10x_7 != 0` matches `COUNTEREXAMPLE.md` L65 verbatim.
- Exhaustive check for `n <= 8` confirms `n = 8` is minimal with exact 2 collision classes (`{u, v, ~v, ~u}` and its `a <-> b` image).
- Companion witnesses verified: `n = 9` (`l*` and `p_9`), `n = 14` (`l*` and `p_14`), `n = 20` (`p_20`).

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- Read `targets/michos-0807.3519-twin-words-ce/verify.py` (339 lines) in full.
- Command: `.venv/bin/python -B -W error -u targets/michos-0807.3519-twin-words-ce/verify.py` → **exit 0**:
  - `CHECK 0 PASS` .. `CHECK 5 PASS`, `PASS`.
- External AST audit: `IMPORTS: []`, `AST_BAD: []`, `AST_BAD_OPS: [('FloorDiv', 39), ('Mod', 38), ('Mod', 146), ('Mod', 184)]` (exact `comb()` and parity checks only). Zero imports, zero floats.

## 4. Non-Blocking Precision Nits

1. `1011.1528v1`: `\begin{theorem}\label{mainresult}` (L2165) appears **after `\end{document}`** (L2013) in the arXiv source (draft leftover); the three published/active theorems refuted are `theo:1` (L113), `theo:2` (L127), and `dynktabloid` (L159).
2. `COUNTEREXAMPLE.md` L19–20 repeats `$u \neq \tilde{v}$` on consecutive lines (harmless typo).
3. `verify.py` L321–333 checks `p_14` and `p_20` (not `l*` directly for `n=14`; `l*` for `n=14` was additionally verified in the clean-room script).
