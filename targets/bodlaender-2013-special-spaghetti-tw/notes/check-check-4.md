# Independent Zero-Float + Raw Special-TD PySAT Check (`check-4`): `bodlaender-2013-special-spaghetti-tw`

**Verdict: PASS** *(0 blocking flaws, 0 gaps, 0 typos — ready immediately for strictly blind Pro audit once `@triage-2` clears!)*  
**Checked at:** `2026-12-13T17:37Z`  
**Script:** `targets/bodlaender-2013-special-spaghetti-tw/notes/check-check-4.py` (written strictly from `PROOF.md` BEFORE reading `verify.py`; pure `int` + `pysat` `Cadical195`, AST zero float / zero `ast.Div`).

## 1. Line-by-Line Audit (`PROOF.md`)
- **Definitions & Observation 1 (Connected components, L23–32):** 100% airtight (empty-bag contraction preserves `(T1)–(T3)` and `(S)` since an empty node can have at most one child in any `P(T, v)`).
- **Conflict-groups `Grp(U)` & Property 4 (L39–48):** 100% airtight (`H_U` discards edges inside `N_G(U)`, exact `O(n + m)` BFS/DFS).
- **Lemma 1 (Soundness & nonempty witness construction, L76–108):** 100% airtight (Split case: Property 3 ensures unique `i` per `z in N_G(U)`, `N_G(U) != empty` since `d >= 2` and `G` connected; Add case: `N_G(U') subseteq N_G(U) u {v} = B_r`, sole child `r'`).
- **Lemma 2 (Completeness, L112–140):** 100% airtight (strong induction on `(|U|, |V(T)|)`: Cases A1/A2 shrink `|U|`, Subcase B1 drops `r` shrinking `|V(T)|`, Subcase B2 proves `U_i subseteq W_{j_i}` from `(S)` at `r` and shrinks `|U|`).
- **Theorem 1 & Corollary 1 (L144–176):** 100% airtight (`O(2^n(n + m))` time, `O(2^n log n)` bits space, `<= 2n_H - 1` nonempty bags, RDV supergraph corollary; honest scope exclusion of spaghetti treewidth [UV], directed spaghetti treewidth [DV], and `O((2 - eps)^n)`).

## 2. Verification Runs
1. **Independent zero-float + raw direct `(T, B)` special-TD `Cadical195` SAT (`task-1732`, exit `0`, `ALL CHECKS PASSED`):**
   - Named suite **`7/7`** (incl. `3-sun` with `spctw = 3 > 2 = tw`, `K_{3,3} = 3`, `Octa = 4`, disconnected `3-sun + K_2 = 3`), all witnesses verified against `(T1), (T2), (T3), (S)`, nonempty bags, tree structure, `<= 2n - 1` bags, and exact width.
   - **Exhaustive `n = 4`:** **`64/64`** labeled graphs match raw `M = 2n - 1 = 7` special-TD SAT (`0` mismatches).
   - **Named `n = 6` (`K_{3,3}, 3-sun, Octa`):** match raw `M = 6` special-TD SAT.
   - **Random `n = 5, 6`:** **`45/45`** graphs match raw `M = n` special-TD SAT (`0` mismatches).
   - *(Note: initial `task-1718` ran slowly on `Octa` at `M = 2n - 1 = 11` due to tree-label symmetries and was cancelled in favor of `task-1732`.)*
2. **Finder's verifier (`verify.py -B -W error -u`, `task-1719`):** Exit `0`, **`ALL CHECKS PASSED.`** (AST pure `int`; `16/16` named; `64/64` `n=4`; `1,024/1,024` `n=5`; `250/250` `n=6..8` vs raw RDV SAT; `100/100` `n=9..11` witness axioms; `n=14` `2,930ms`).
