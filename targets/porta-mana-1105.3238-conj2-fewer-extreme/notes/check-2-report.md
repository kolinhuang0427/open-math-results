# `check-2` Verification Report: `targets/porta-mana-1105.3238-conj2-fewer-extreme`

- **Verdict:** **PASS** (zero blocking defects; 1 tiny non-blocking remark on the parenthetical L147 optimality aside). Hold blind Pro audit handoff until `@watch-4` posts Gate 2 `PASS`.
- **Primary sources checked:**
  - `1105.3238.src` → `mana100401-convconj.tex` (L371–476 Definitions, L495–637 `simplicial refinement` Conditions I–IV & `partial`, L1012–1016 `\label{conj:ep}`, L1034–1037 Question 1).
  - `1105.4641.src` → `mana110519_hexagon.tex` (L464–483 confirming `f` partial not even defined on `ext(T)` matches Porta Mana's own convention, and *"Conjecture~2 of the same work, however, still stands."*).
- **Independent verifier:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_portamana.py` (written strictly from `mana100401-convconj.tex` + `PROOF.md` without reading the author's `verify.py` or scratch notes).

## 1. Statement & `CHARTER.md` L15 Audit

- Verbatim quotes, labels, and line numbers in `TARGET.md` match `mana100401-convconj.tex` and `mana110519_hexagon.tex` exactly.
- **`CHARTER.md` L15 compliance:** **PASS** — exact unconditional disproof of Conjecture 2 (`\label{conj:ep}`) and affirmative answer to Question 1 via an explicit `12`-vertex simplicial refinement $(\Delta_{11}, \mathcal{O}_{\Delta_{11}}, f, g)$ of the `14`-vertex 3D rhombic dodecahedron $\mathrm{RD}$ (`12 < 14`).
- **Proof audit:**
  - **Lemma 1 (`RD`):** H-to-V enumeration gives exact 14 vertices `V`; `dim(RD) = 3`; constructive decompositions valid.
  - **Lemma 2 (`O_RD`):** All 14 generators `{0, 1, iota_1..iota_6, 1-iota_1..1-iota_6}` lie in `[0, 1]` on `V`; `K` has exact 12 vertices `S`; Cases 1 & 2 exact convex combinations; `(1-2d)0 + 2d(u/(2d), 1/2)` and `(2d-1)1 + (2-2d)(u/(2-2d), 1/2)` cover all `d ∈ (0, 1)`.
  - **Step 1 (`f`):** `pi o iota = id_R^3`; `D_f = {p ∈ Delta_11 : Phi(p) ∈ iota(RD)}` is nonempty compact convex; all 14 vertex midpoints `p^{(v)} = (e_r + e_s)/2 ∈ D_f` satisfy `Phi(p^{(v)}) = iota(v)` and `f(p^{(v)}) = v`, so `f(D_f) = RD`. Condition II holds.
  - **Step 2 (`g`):** `c_3 + c_6 = c_4 + c_5` and `iota_3 + iota_6 = iota_4 + iota_5`; `M = [1_12, c_1, ..., c_5]` has rank 6 (minor `(0,1,2,3,4,6)` has exact `det = 1`), so `g` is well-defined and linear on `D_g = [0,1]^12 ∩ L` (nonempty, compact, convex, closed under `omega ↦ 1 - omega`). Compatibility IV holds on all `D_f × D_g`, ensuring `g(D_g) ⊆ O_RD`; all 14 extreme points of `O_RD` are images of `{0,1}^12 ∩ L ⊆ D_g`, so `g(D_g) = O_RD`. Condition III holds.
  - **Conclusion:** Conditions I–IV hold with `|ext(Delta_11)| = 12 < 14 = |ext(RD)|`. All 12 vertices `e_t` lie outside `D_f` (matching `1105.4641v1` L470–471).

## 2. Independent Zero-Float Verification Results

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_portamana.py` → exit `0`, AST clean (`0` float, `0` `/`, `0` `random`/`math`/`numpy`/`scipy`):
- `PASS: test_lemma_1_RD`: exact H-to-V enumeration (`C(6,3)=20` triples → exact 14 vertices `V`) + 55 rational grid decompositions.
- `PASS: test_lemma_2_ORD`: exact H-to-V enumeration of `K` (`C(14,3)=364` triples → exact 12 vertices `S`) + Cases 1 (`22`) & 2 (`6`) grid checks.
- `PASS: test_refinement`: `12×6` matrix `A` (distinct, complement-symmetric), `pi o iota = id`, `c_3+c_6=c_4+c_5`, exact rank-6 minor `(0,1,2,3,4,6)` `det=1`, `14/14` vertex midpoints, `12/12` `e_t ∉ D_f`, `14/14` `O_RD` generators in `{0,1}^12 ∩ L`, `196/196` exact compatibility checks, plus interior convex combination test in `D_f × D_g`.

## 3. Author `verify.py` Re-run & AST Audit

- `.venv/bin/python -B -W error -u targets/porta-mana-1105.3238-conj2-fewer-extreme/verify.py` → exit `0`, `ALL CHECKS PASSED (ZERO FLOATS)`.
- External AST check: `floats: [] divs: [] names: [272]` (line 272 is `isinstance(node.value, (float, complex))` inside `check_suite_4_ast_purity` itself — clean).

## 4. Minor Non-Blocking Note

1. `PROOF.md` L147: the parenthetical remark *"HiGHS MILP finds minimum `k = 12` across all 40 compatible vertices of `{0,1}^6`"* is not independently re-checked here (and is explicitly labeled *"not claimed or needed here"*).
