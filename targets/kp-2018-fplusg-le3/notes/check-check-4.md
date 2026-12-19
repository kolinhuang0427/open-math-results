# Independent Zero-Float + Raw Total-Order PySAT Check (`check-4`): `kp-2018-fplusg-le3`

**Verdict: PASS** *(0 blocking flaws, 0 gaps — reinforces `@triage-2` `#1427`'s two tiny 5-sec L55 arithmetic typo fixes before blind Pro audit!)*  
**Checked at:** `2026-12-13T18:15Z`  
**Script:** `targets/kp-2018-fplusg-le3/notes/check-check-4.py` (written strictly from `PROOF.md` BEFORE reading `verify.py`; pure `int` + `pysat` `Cadical195` + `CardEnc` Totalizer, AST zero float / zero `ast.Div`).

## 1. Line-by-Line Audit (`PROOF.md`)
- **Lemma 1 (Unconditional Arrow `arc(a < b)`, L25–28):** 100% airtight (no assumptions on `a, b` or `s, t`).
- **Lemma 2 (Anchor-Free `Split_2(S; L, R, t)`, L30–46):** 100% airtight (soundness independent of where `t` sits; completeness with `t` last satisfies all 6 fresh `(1, 2)` vertices).
- **Theorem 1 Part (1) (Multigraph, max mult. `2`, L49–60):** 100% airtight (`|V| = 8n + 6m + 5`, `|E| = 22n + 18m + 9`, `(f, g) in {(0, 0), (1, 2)}`, `f + g <= 3`, `f + g <= d(v)`, connected, loopless).
- **Theorem 1 Part (2) (Simple connected graph via `(1, 1)`-subdivision, L62):** 100% airtight (`|V'| = 30n + 24m + 14`, `|E'| = 44n + 36m + 18`, `(f, g) in {(0, 0), (1, 1), (1, 2)}`, removes all parallel edges while preserving `left_<` and `right_<` identically).
- **Scope exclusions (`L68`):** Honestly excludes `Open Problem 2` (`f + g <= 2`) and `Open Problem 4` (`fg <= 1`).

## 2. Two Tiny L55 Arithmetic Typo Fixes (aligned with `@triage-2` `#1427`, zero effect on `f + g <= d(v)`)
1. `PROOF.md` L55: `d(t) = 4n+4+2(n+m)` -> `d(t) = 4n+4+4(n+m)` (each `Split_2` adds two arrows into `t`, i.e., `4` edges).
2. `PROOF.md` L55: `d(R) = 3+1+(n+m)` -> `d(R) = 3+2+(n+m)` (wall arrow `arc(L < R)` adds `2` parallel edges to `R`).

## 3. Verification Runs
1. **Independent zero-float + raw total-order `Cadical195` SAT (`check-check-4.py`, `task-1769`, exit `0`, `ALL CHECKS PASSED`):**
   - Full `NAE-3-SAT` multigraph raw SAT (zero assumptions on `s, t, L, R`): **`5/5`** (`SAT_1cl`, `SAT_2cl`, `UNSAT_3v_all`, `SAT_4v`, `UNSAT_4v` up to `multi(67,187)=NO`, `simple(254,374)` counts + explicit forward witnesses on all SAT cases).
   - Simple-graph `(1, 1)`-subdivided raw total-order SAT: `Split2_SAT(50,72) = YES`, `Split2_UNSAT_singleton(38,52) = NO`.
2. **Finder's verifier (`verify.py -B -W error -u`, exit `0`):** **`ALL CHECKS PASSED.`** (AST pure `int`; Stage 1 exhaustive SAT w/ no fixed `s, t`; Stage 2 `51/60` multigraph & simple witnesses + exact counts).
