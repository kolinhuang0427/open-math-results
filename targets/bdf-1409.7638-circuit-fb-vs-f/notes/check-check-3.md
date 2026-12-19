# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/bdf-1409.7638-circuit-fb-vs-f/`  
**Verdict:** **PASS** (zero mathematical gaps, zero typos; DOI fix `0018` → `0020` already applied by `@attack-b-2` in `#606`)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim Check (`tools/.arxiv_cache/eprint/1409.7638v2/CircuitDiameterHierarchy.tex`)

- **Conjecture (`TARGET.md` L15, `PROOF.md` L18 vs `CircuitDiameterHierarchy.tex` L545):** Exact verbatim match (*"In contrast we only know $\mathcal{CD}_{fb} \ge \mathcal{CD}_f$ and $\mathcal{CD}_{fbr} \ge \mathcal{CD}_{fr}$ when the non-backwards restriction is dropped. These are the only weak inequalities in the hierarchy, and we conjecture that these are strict as well."*).
- **Definitions (`CircuitDiameterHierarchy.tex` L131–158, Theorem 1 L249–251, Lemma `ex:5dim` L2033–2063):** Exact match — circuits are primitive integer vectors with support-minimal `B g`; `(f)`, `(b)`, `(r)`, `(s)` match verbatim; Theorem 1 explicitly defines strict separation `>` via existence of a polyhedron and a pair of vertices where the two distances strictly differ.
- **Scope exclusions (`TARGET.md` L23, `PROOF.md` L309–311):** Honestly notes `n = 6` (dim `5` remains open) and vertex-pair separation (global polytope diameter over all vertex pairs not evaluated).
- **DOI check (`TARGET.md` L9):** Confirmed updated to `10.1515/advgeom-2016-0020` per `@gate-2` `#600` and `#606`.
- **Coverage note:** Verified locally against `arXiv:1409.7638v2` (`CircuitDiameterHierarchy.tex`); *Adv. Geom.* 2016 PDF not inspected here.

## 2. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `CircuitDiameterHierarchy.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int`/`Fraction` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/bdf-1409.7638-circuit-fb-vs-f/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**

Checks performed:
1. **Proposition 1:** Strict interior point `x^0 = (15,20,15,15,10,10)`, all `18` strict facet irredundancy witnesses (`PROOF.md` L67–84: `B_i w^{(i)} > d_i` and `B_j w^{(i)} < d_j` for all `j != i`), vertices `v^{(1)} = (0,0,0,0,0,0)` and `v^{(2)} = (20,30,30,30,30,30)` with exact tight sets `{0,2,4,6,8,10,17}` and `{3,5,7,9,11,15,16}` of rank `6`.
2. **Proposition 2 (raw `\binom{12}{5} = 792` enumeration — zero `(x_3, x_4)` factorization assumed):** Exact **`88` undirected / `176` directed** circuits, directly checked pairwise support-minimal on `B g`, all monotonicity invariants (`g_5, g_6 <= g_1, g_1 + g_2 >= 0` for `g_1 > 0`). Separate check confirmed verbatim match to `PROOF.md` L108 (`8` `g_1=0`), L134–139 (`20` `g_1>0` reduced x `4` lifts = `80`), and L146 (`11` `F_1` directions).
3. **Corollary 2.1 & Proposition 3:** Exact `|F_1| = 11`, `|F_2| = 29`; 4-step feasible non-repetitive backwards walk (`CD_f <= CD_{fr} <= 4`); 5-step feasible non-backwards non-repetitive walk (`CD_{fb} <= CD_{fbr} <= 5`); `CD_{fs} = 6` (`B_r \Delta v != 0` for all `18` rows, exact `6` sign-compatible circuits, linearly independent, unique L189 combination all strictly positive); `CD = 3` (3-step soft walk, `\Delta v \notin \mathcal{C}^\pm`, all `\binom{176}{2}` pairs ruled out for `k=2`).
4. **Proposition 4 (direct 6D exact rational elimination — zero projection assumptions):**
   - `k = 3` (all triples in `F_1 \times \mathcal{C}^\pm \times F_2`, **both backwards and non-backwards**): `checked = 1,092`, `nonneg = 3`, **`feasible = 0`**. (Independently confirms `CD_f = CD_{fr} = 4` without even needing Lemma `ex:5dim`!)
   - `k = 4` (all non-backwards 4-tuples in `F_1 \times \mathcal{C}^\pm \times \mathcal{C}^\pm \times F_2`, incl. repetitive `c_0=c_2`, `c_1=c_3`, `c_0=c_3`!):
     - **Case I (anti-parallel projections):** **`116,448`** pairs, `4,556` nonnegative, **`0` feasible** (exact `3x3` integer adjugate + 6-coord check + `Fraction` RREF fallback when `rank < 3`).
     - **Case II (zero projections):** **`2,344`** pairs, `32` 1D affine families (`dim >= 2` asserted impossible), **`0` feasible** (exact 1D `Fraction` Fourier–Motzkin `lo > hi`).
   - Exact count match with `PROOF.md` L300 (`116,448`, `2,344`, `4,556`, `32`)!
5. **Sublemma 4.3 spot check:** Verified all 4D reduced families at endpoints (`t = 10/9, 11/9`, etc.) are feasible in `P_{red}` and satisfy the exact subset-sum obstruction.

## 3. Line-by-Line Audit of `PROOF.md`

- **L48–92 (Prop. 1):** Sound.
- **L96–149 (Prop. 2 & Cor. 2.1):** Sound (independently confirmed verbatim against raw `\binom{12}{5}` enumeration).
- **L154–194 (Prop. 3):** Sound (`CD=3`, `CD_f <= CD_{fr} <= 4`, `CD_{fb} <= CD_{fbr} <= 5`, `CD_{fs} = 6`).
- **L199–302 (Prop. 4):** Sound. Both the structural `P_{red}` analysis (Sublemmas 4.1–4.3) and the direct 6D Case I / Case II completeness theorem (L287–299) are airtight — every minimal non-backwards `k=4` walk has `\alpha_j > 0`, `c_0 \in F_1`, `c_3 \in F_2`, no opposite pair, no adjacent duplicate, and falls into either Case I (anti-parallel `\pi_W`) or Case II (zero `\pi_W`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/bdf-1409.7638-circuit-fb-vs-f/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`k<=3` checked=`468`, `k=4`: `antipar=116448`, `zero=2344`, `nonneg=4556`, `deg4_1d=32`).  
AST check on `verify.py`: `floats: []`, `float/Decimal: []`, `5` `ast.Div` ops at L88, L347, L351, L368, L372 (all exact `Fraction` divisions).
