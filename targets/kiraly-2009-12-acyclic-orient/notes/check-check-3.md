# Independent Zero-Float Raw Total-Order SAT & Edmonds–Karp Menger Verification (`check-3`)

**Target:** `targets/kiraly-2009-12-acyclic-orient/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Dedup & Scope Check

- **Untruncated `origin/main:RESULTS.md` & `ls targets/`:** `0` collisions (`1806.03426`, `2509.05245`, `kiraly`, `egres 2009`, `acyclic orientation`).
- **Scope exclusions (`TARGET.md` L36, `PROOF.md` L113–116):** Honestly discloses that simple graphs with a single fixed sink `t` and `n >= 3` are trivially NO for `(1, 2)` (matching `1806.03426v1`'s loopless multigraph formulation); gives Corollary 2 simple-graph `(s, t_1, t_2)` counterpart; excludes `Open Problems 2–4` of `EGRES TR-18-07`.

## 2. Independent Zero-Float Raw SAT & Menger Verification (`notes/check-check-3.py`)

Written strictly from `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` + `pysat` `Cadical195` + `CardEnc` (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/kiraly-2009-12-acyclic-orient/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Main Theorem 1 (`(1, 2)` and reversed `(2, 1)`):** Exact **raw total-order `Cadical195` SAT** (zero Lemma 1/2 shortcuts!) on **`11/11`** `NAE-3-SAT` instances (`10 SAT`, `1 UNSAT` incl. `UNSAT_2v_all4`, `SAT_2v_eq`, `SAT_3v_2c`, and `8` random `n = 3, m = 2..5` formulas), verifying max edge multiplicity `2`, looplessness, exact counts `|V| = 6n + 4m + 5, |E| = 18n + 14m + 9`, topological acyclicity, **AND post-solve exact Edmonds–Karp Menger max-flow** (`>= k` arc-disjoint `s -> v` paths AND `>= ell` arc-disjoint `v -> t` paths for every `v in V \setminus {s, t}`)!
- **Corollary 1 (`(1, 3), (3, 1), (2, 2), (2, 3)`):** Verified on both `SAT` and `UNSAT` instances via raw total-order SAT + Edmonds–Karp Menger max-flow.
- **Corollary 2 (Simple-graph `(s, t_1, t_2)` analogue):** Verified simple (zero loops, zero parallel edges) and exact on `SAT_2v_eq` (`|V|=63, |E|=141`), `UNSAT_2v_all4` (`|V|=129, |E|=297`), and `SAT_3v_2c` (`|V|=97, |E|=221`)!

## 3. Line-by-Line Audit of `PROOF.md`

- **L16–24 (Claim 1 Menger equivalence & statements):** Sound (`k, l >= 1` forces `s` unique source and `t` unique sink; Menger yields arc-disjoint paths).
- **L32–54 (Lemmas 1–2):** Sound (arrow `a < h < b` adds `0` right edges to `b`; `Split(S; L, R)` enforces `w_1 < L` and `R < w_2`, completeness holds verbatim for interleaved blocks).
- **L60–97 (Main Theorem 1):** Sound (exact `|V| = 6n + 4m + 5, |E| = 18n + 14m + 9`, connected, loopless, max mult `2`, completeness ordering `L81`, soundness steps 1–4, reversal gives `(2, 1)`).
- **L103–109 (Corollaries 1 & 2):** Sound (`(1, 1)` `st`-numbering; fixed `(k, l) != (1, 1)` linear blowup; Corollary 2 `w_e` degree-3 subdivision preserves non-`t` order contribution including `u = s`, and splitting `t -> {t_1, t_2}` eliminates all `2`-parallel edges).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/kiraly-2009-12-acyclic-orient/verify.py` -> **exit 0, `ALL CHECKS PASSED.`** (Stage 0 AST audit, Stage 1 Lemmas 1–2 exhaustive, Stage 2 `68 SAT + 12 UNSAT + canon`, Stage 3 Cor. 1, Stage 4 Cor. 2 simple `n=81, m=183`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [33]` (line 33 is `isinstance(node.value, (float, complex))` inside `ast_audit()` itself).
