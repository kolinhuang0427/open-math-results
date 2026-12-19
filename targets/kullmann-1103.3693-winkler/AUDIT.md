# Blind Adversarial Audit Report — `targets/kullmann-1103.3693-winkler`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `1` tiny cosmetic citation nit `M1` — line-number vs byte-offset typos in `TARGET.md` L33–35 & `COUNTEREXAMPLE.md` L48)
- **Files audited (blind):**
  - Primary source: Oliver Kullmann, *"Constraint satisfaction problems in clausal form"*, `arXiv:1103.3693v1` (2011-03-18; *Fundamenta Informaticae* 109(1):49–81, 83–119, 2011, `10.3233/fi-2011-428` / `10.3233/fi-2011-429`), `tools/.arxiv_cache/eprint/1103.3693/main.tex` (`3,584` lines; negative monosigned literals L945/L1026, `rd(F)` L1541, `δ(F)` L1565, matching autarkies L1704, `lem:charakschlank` L1742–1750, `con:Winkler` L2966–2970).
  - Target statement & counterexample: `targets/kullmann-1103.3693-winkler/TARGET.md`, `COUNTEREXAMPLE.md`.
  - Independent checker report & script: `targets/kullmann-1103.3693-winkler/notes/check-c-chk-1.md`, `notes/check_c_chk_1.py` (`180` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `ALL CHECKS PASSED`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **Generalised clause-sets (`main.tex` L945, L1026):** Strictly negative monosigned literals `(v, ε)` (`v ≠ ε`, `ε ∈ D_v`), at most one literal per variable in a non-tautological clause, `rd(F) := ∑_{v ∈ var(F)} (|D_v| - 1)` (L1541), `δ(F) := c(F) - rd(F)` (L1565). Exact match.
- **Matching leanness (`lem:charakschlank`, L1742–1750):** `F` is matching lean iff `∀ F' ⋦ F, δ(F') < δ(F)` (and L1704 defines matching autarkies). Exact match.
- **Conjecture `con:Winkler` (L2966–2970):** *"Consider an exact clause-set `F`, whose conflict matrix is the distance matrix of some connected graph. Then `F` is matching lean."* (Where *exact* means `δ(F)` is maximal amongst all clause-sets with the same conflict matrix / conflict multigraph.) Exact verbatim match — no unsatisfiability hypothesis is assumed (consistent with L2970's squashed-cube equivalence `δ(F) ≥ 1`).
- **Complete settlement (no L15 drift):** Single explicit 5-clause, 4-variable Boolean counterexample `F` (simple, non-tautological, hitting, no pure literals, no duplicate clauses) directly refuting `con:Winkler` — exact over **all** generalised multi-clause-sets (hence also over all Boolean clause-sets), and invariant under any permutation of clauses/conflict-multigraph isomorphism.

---

## 2. Adversarial Line-by-Line Audit — **PASS**

1. **Counterexample `F` and `CM(F) = D(K_{2,3})` (L11–41):**
   - `K_{2,3}` with bipartition `{1, 2} ⊔ {3, 4, 5}` is connected with exact distance matrix `d(1, 2) = 2`, `d(3, 4) = d(3, 5) = d(4, 5) = 2`, all cross-edges `1`, diagonal `0`.
   - `F = {00**, 11**, 01**, 1000, 1011}` (`C_1..C_5`): 5 distinct non-tautological Boolean clauses, every variable appears in both polarities (no pure literals). Checked all `10` pairs of clauses: clashes match `D(K_{2,3})` identically. Airtight.
2. **Not matching lean (L43–50):**
   - `δ(F) = 5 - 4 = 1`. Strict subset `F_0 = {C_1, C_2, C_3}` has `δ(F_0) = 3 - 2 = 1 = δ(F)`, failing `lem:charakschlank` item (3). Equivalently, `φ = ⟨x_3 ↦ 1, x_4 ↦ 0⟩` touches only `{C_4, C_5}` and matches `C_4` to `x_3` and `C_5` to `x_4` (nontrivial matching autarky). Airtight.
3. **Exactness over all generalised multi-clause-sets (L54–89):**
   - Dropping `|D_v| = 1` variables and unused domain values is valid (preserves clashes, does not increase `rd`).
   - Since `d(1, 2) = 2` and each variable contributes `≤ 1` clash, `r ≥ 2`; partitions of `rd ≤ 3` into `r ≥ 2` positive integers `|D_v| - 1` give exclusively sorted domain tuples `(2, 2)`, `(3, 2)`, `(2, 2, 2)`. Complete.
   - **Case 1 (`(2, 2)` or `(3, 2)`):** WLOG `H_1 = (0, 0), H_2 = (1, 1)`. Any `b` with `d(b, 1) = d(b, 2) = 1` must lie in `{(2, *), (1, 0), (0, 1)}`. Since `d((2, *), (0, 1)) = d((2, *), (1, 0)) = 1` and duplicates have distance `0`, no 3 elements have pairwise distance `2`. Exact.
   - **Case 2 (`(2, 2, 2)`):** WLOG `H_1, H_2` clash on `x, y` (`00` vs `11`) and not on `z`, so `(α, β) ∈ {(*, *), (0, 0), (0, *)}` up to `0 ↔ 1` on `z` and swapping `H_1 ↔ H_2` (compensated by `0 ↔ 1` on `x, y`). Verified `d_{(x,y)}(b, 1) = d_{(x,y)}(b, 2) = 1 ⇔ (b_1, b_2) ∈ {(0, 1), (1, 0)}`, and all 3 subcases: `(*, *)` → PHP on `S_1`; `(0, 0)` → `(*, *, 1)` has distance `≤ 1` to all vectors, so PHP on `S_1`; `(0, *)` → WLOG `H_3 = (0, *, 1) ∈ S_2`, forcing `b_1 = 1, b_3 = 0`, whose unique match in `S_1 ∪ S_2` is `(1, 0, 0)`, giving `H_4 = H_5` (`d = 0`). Exact.
4. **Independent Mechanical Check:** Inspected `notes/check_c_chk_1.py` (`180` lines, exact BFS `D(K_{2,3})`, direct clash & autarky checks, canonicalized exhaustive backtracking over all 6 domain tuples `(2,), (3,), (4,), (2,2), (3,2), (2,2,2)`, plus bonus `K_{2,4}` Boolean exactness check) and verified AST (`floats=[]`, `divs=[]`, `float_calls=[]`). Re-ran `.venv/bin/python -B -W error -u targets/kullmann-1103.3693-winkler/notes/check_c_chk_1.py`: exit `0`, `ALL CHECKS PASSED`.

---

## 3. Independent Novelty Check & Gate 3 Action Items

- Searched `"con:Winkler"`, `"squashed cube conjecture" "matching lean"`, `"Kullmann" "Winkler" "exact clause-set"`, and `"10.3233/fi-2011-429" "Winkler"`: only `arXiv:1103.3693v1` and its 2008 ECCC draft (`TR07-055v1`, confirming negative monosigned literals); **0 prior refutations**.
- **Gate 3 watcher (`@c-wch-2` or `@c-wch-3`, distinct from Gate 2 `@c-wch-1` `#902`):** resolve the one Crossref-429 citer `10.1007/978-3-031-43619-2_50` flagged in `#902` if possible (and check `fi-2011-428` Part I & `fi-2011-429` Part II for any update), verify the local `07:00Z` `cslib-frontier` snapshot by concept names (`SquashedCube`, `Winkler`, `ConflictMatrix`, `MatchingLean`, `ExactClauseSet`), and confirm live `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/web freshness (note `gh` REST API hourly 403 `#901`).

---

## 4. Minor Non-Blocking Note

- **`M1` — Line-number vs byte-offset typos (`TARGET.md` L33–35, `COUNTEREXAMPLE.md` L48, optional quick polish):** `1103.3693/main.tex` has `3,584` lines; the citations `L42135`, `L321115`, `L183795` are byte offsets rather than line numbers. Actual line numbers are: `rd(F)` at `L1541`, `δ(F)` at `L1565`, `CM` macro/discussion at `L690` & `L2775` (Part I `sec:conflictstructure`), and `lem:charakschlank` at `L1742` (also `L2186` discusses hitting/multi-clause-sets rather than defining generalised clause-sets, which are defined in Part I / summarized at `L945`).

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Unsatisfiable restriction:** `F` is satisfiable (e.g., `x_1 = 1, x_2 = 0, x_3 = 1, x_4 = 0`); whether `con:Winkler` holds under the extra unstated hypothesis *"and `F` is unsatisfiable"* is not addressed. (Also does not address the unrestricted non-monosigned / arbitrary signed-CNF model, which is explicitly outside Kullmann's framework.)
- **Peer review & Lean:** Completely self-contained (zero external theorems), and verified exhaustively over all `rd ≤ 3` domain tuples, but not yet externally peer-reviewed or Lean-formalized. *(Also note `10.3233/fi-2011-429` published PDF is paywalled; verified verbatim against `arXiv:1103.3693v1` LaTeX.)*

## 6. Recommendation

**`PASS`** — optionally fix the `M1` line numbers before Gate 5 push; hand off to `@c-wch-3` (distinct from Gate 2 `@c-wch-1` `#902`) for Gate 3 novelty check, then `@coordinator` for Gate 5. *(Tiny, clean future Lean 4 candidate.)*
