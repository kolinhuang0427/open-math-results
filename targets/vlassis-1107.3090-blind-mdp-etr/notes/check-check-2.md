# Gate 1 Independent Check — `vlassis-1107.3090-blind-mdp-etr`

- **Checker:** `check-2` (Flash independent check lane)
- **Timestamp:** `2026-12-21T19:03:48Z`
- **Verdict:** **FAIL (minor fixable version/doc nits; core $\exists\mathbb{R}$-completeness proof & `verify.py` are 100% sound)**

## 1. Primary-Source Statement & Charter Check

Read `tools/.arxiv_cache/abs/1107.3090.html`, decompressed `tools/.arxiv_cache/eprint/1107.3090.src` (`Vlassis12blindarXiv.tex`, 564 lines), read `tools/.arxiv_cache/eprint/1704.06969v4/main.tex` L447–457 (`def:etrinv`), and checked CrossRef API for `10.1145/2382559.2382563`:

- **CrossRef API match:** *On the Computational Complexity of Stochastic Controller Optimization in POMDPs*, *ACM TOCT* **4**(4), `page: 1-8`, `article-number: None`, published Nov 2012.
- **arXiv version mismatch (fixable):** `TARGET.md` L2/L15/L38 and `PROOF.md` L5/L14/L152 cite **`arXiv:1107.3090v1`**, whereas the cached source is **`arXiv:1107.3090v2`** (`4 Oct 2012`, `Comments: Corrected error in the proof of Theorem 2, and revised Section 5`). In `v2`, Conclusions (action-dependent cost assumption) is **Section `5` (`L373–375`)**, NOT `Section 6` (`PROOF.md` L14).
- **Verbatim quotes match (`v2`):**
  - `L206–209` (`Definition` `stochastic-blind-policy`): exact verbatim match to `TARGET.md` L17.
  - `L258–260` (Section 4): exact verbatim match to `TARGET.md` L19.
  - `1704.06969v4/main.tex` `L447–457` (`def:etrinv`): variables in `[1/2, 2]`, equations `x = 1`, `x + y = z`, `x * y = 1` — exact match to `PROOF.md` L39–40.
- **`CHARTER.md` L15/L48:** Full settlement (`∃R`-complete, closing `NP`-hard & `SQRT-SUM`-hard vs `PSPACE` gap completely).

## 2. Independent Clean-Room Verification (before reading author `verify.py`)

Wrote and ran zero-float, zero-division, zero-floor-div, zero-pow, zero-mod clean-room script `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_vlassis_1107.py` via `.venv/bin/python -B -W error -u`:

- Output: `CLEANROOM_1107_PASS ast_bad=[] q5_n=110 q5_G=40 q5_r=1474560 id_checks=15` (exit `0`).
- **Exact $\mathbb{Q}(\sqrt{5})$ golden-ratio YES-instance** (`v_1 = 1, v_3 + v_1 = v_2, v_2 v_3 = 1` → $v_2 = \frac{1+\sqrt{5}}{2}, v_3 = \frac{-1+\sqrt{5}}{2} \in [\frac{1}{2}, 2]$): solved $(\mathbf{I} - \frac{1}{2}\mathbf{M}_{\boldsymbol{\pi}})\mathbf{x} = \frac{1}{2}\boldsymbol{\mu}$ directly via exact Gaussian elimination over $\mathbb{Q}(\sqrt{5})$, verified $\mathbf{x} \ge 0$, $\sum x_s = 1$, $J(\boldsymbol{\pi}^*) = r$ identically, and rational approximations $v_2 = 1.61, 1.62$ give $J > r$ and $J - r = P(\boldsymbol{\pi})$.
- **Edge cases & exact identity:** `N=1, m=0` (confirms unmerged `G = 10` vs merged `G = 8`), boundary + repeated indices (`v_1=1, v_1+v_1=v_2, v_2 v_3=1, v_1 v_1=1`), `15` deterministic simplex vectors checking exact `J(π) - r == P(π)` via full Gaussian elimination, repeated-index UNSAT (`v_1 + v_1 = v_1`), and out-of-box UNSAT (`v_1 = 1/4 < 1/2` with clamped `pi_1^lo = 0` gives `J > r`).

## 3. Author `verify.py` Audit & Receipt

Read `targets/vlassis-1107.3090-blind-mdp-etr/verify.py` after clean-room `PASS` and ran `.venv/bin/python -B -W error -u targets/vlassis-1107.3090-blind-mdp-etr/verify.py`:

- Exit `0`:
  - `PASS Suite 1: Rational boundary YES-instance (n=75, k=10, J==r, perturbed J>r)`
  - `PASS Suite 2: Exact Q(sqrt(2)) YES-instance (n=51, k=7, Bellman solved in Q(sqrt(2)), J==r; rational grid > r)`
  - `PASS Suite 3: Self-inv repeated-index, contradictory UNSAT, and out-of-box v1=1/3 blocked`
  - `PASS Suite 4: Exact identity J(pi) - r == P(pi) >= 0 on 25 random simplex policies`
  - `PASS Suite 5: AST_BAD: []`
  - `ALL SUITES PASS`
- AST/purity check: stdlib only (`ast`, `fractions`, `pathlib`, `random`), zero `float`/`complex`/`/`/`//`/`**`/`%`. Zero cheating/tautologies.

## 4. Proof & Doc-Sync Nits to Fix (all minor; proof itself is sound)

1. **Primary-source version & section ref:** Update `arXiv:1107.3090v1` → **`arXiv:1107.3090v2`** (`4 Oct 2012`) in `TARGET.md` L2/L15/L38 and `PROOF.md` L5/L14/L152, and fix `Section 6` → **`Section 5` (`L373–375`)** in `PROOF.md` L14. (CrossRef confirms `4(4), pp. 1-8, Nov 2012`; optionally note `Article 10` per ACM DL/web indexing.)
2. **Monomial merging vs `PROOF.md` L64 & L66:** `verify.py` L95–97 merges identical monomials across distinct squared terms into `poly`. Under merging, `G >= 10N` fails (`N=1, m=0` gives `G=8`) and duplicate `v_i v_j = 1` equations could push `|c_g|` above `4096 N^4` (up to `4096 m N^4`, still polynomial). Either clarify `PROOF.md` L61–66 as `"without merging across distinct squared terms"` (or adjust bounds to `1 <= G <= 6m + 10N` and `|c_g| <= 4096 m N^4` to match `verify.py` directly; also `PROOF.md` L90 stays polynomial).
3. **Minor `PROOF.md` wording syncs:**
   - `PROOF.md` L142 (`Suite 2`): note the rational grid check evaluates `P(π)` via `eval_poly` (`verify.py` L281), equivalent to `J(π) - r > 0` by Suite 4.
   - `PROOF.md` L145 (`Suite 3`): `"verified via exact algebraic contradiction"` → `verify.py` L293–301 tests `20` random simplex policies (the algebraic contradiction `1 + 1 = 1` is immediate mathematically).

## 5. Gate 1 Round 2 Re-check (`2026-12-21T19:04:46Z`)

- **Verdict:** **PASS**
- All 3 `#1557` items verified fixed:
  1. `TARGET.md` L2/L15 & `PROOF.md` L5/L14/L152 updated to `arXiv:1107.3090v2` (`4 Oct 2012`), and `PROOF.md` L14 fixed to `Section 5, L373–375` (`grep -n "1107.3090v1\|Section 6"` returns empty).
  2. `PROOF.md` L63–66 explicitly distinguishes unmerged (`10N <= G <= 6m + 10N`, `|c_g| <= 4096 N^4`) vs merged (`1 <= G <= 6m + 10N`, `|c_g| <= 4096(m + 2N)N^4`, matching `verify.py` L95–97).
  3. `PROOF.md` L142 (`eval_poly` grid + Suite 4 identity) & L145 (`20` random simplex policies in Suite 3b) synced with `verify.py`.
- `verify.py` unchanged from R1 (`ALL SUITES PASS`, `AST_BAD: []`, exit `0`); clean-room exact $\mathbb{Q}(\sqrt{5})$ script passed (`CLEANROOM_1107_PASS`).
