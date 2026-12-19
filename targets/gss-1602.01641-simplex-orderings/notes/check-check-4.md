# Independent Zero-Float Check (`check-4`): `gss-1602.01641-simplex-orderings`

**Verdict: PASS** *(0 gaps, 0 typos)*  
**Checked at:** `2026-12-13T08:45Z`  
**Script:** `targets/gss-1602.01641-simplex-orderings/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1602.01641v1` TeX source BEFORE reading the finder's `verify.py`; uses literal `n!`-permutation Leibniz determinant, AST-verified zero `float`, zero `ast.Div`, pure stdlib `int`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1602.01641/bases_fixes_v33_-_modif_pour_arXiv.tex`:
- **§3.2 Formal fixity (L750–818) & Conjecture 1 (L898–901):** Exact verbatim match. L774 defines a formal expression as *"a sum of multivariate monomials where each variable is replaced by some `x_{e,b} - x_{f,b}`"*, with no prohibition on repeating identical monomials `|c(r)|` times; multiplicity-free `{0, +-1}` expressions are honestly excluded in `TARGET.md` L34.
- **§3.3 Formal fixity by expansion (L933–1019) & Conjecture 2 (L1020–1023):** Exact verbatim match (requires some `e_i` for which all `n - 1` induced minors `C_{i, k}` are fixed).

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **Lemma 1 (L46–53):** Airtight. Subtracting `x_{e_{k,0}, b_k}` times row `1` and telescoping into consecutive gaps `g_{k, r}` yields `det(M_{E, B}) = sum_r det(B(r)) prod g_{k, r_k}` identically in `Z[x_{e, b}]`.
- **Theorem 1 — Conjecture 1 TRUE for all `n >= 2` (L55–93):** Airtight across `(1) => (2)` (incl. `K = 0` edge case where `eps = 1`), `(2) => (3)` (incl. `n = 2` empty product and `sigma = -1` swap of factor `k = 1`; nonempty `R^+`, every summand has formal sign `sigma`), and `(3) => (1)`.
- **Theorem 2 — Conjecture 2 FALSE at `n = 5`, dim `4` (L99–166):** Airtight for both `C^*` (`sigma = -1`) and bonus `C^+` (`sigma = +1`).

## 3. Verification Runs
1. **Independent zero-float Leibniz script:** `.venv/bin/python -B -W error -u targets/gss-1602.01641-simplex-orderings/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - Lemma 1 & Theorem 1 exact checks (incl. scaled `K + 1` gap witnesses) on `n = 2` (`2/2`) and `n = 3` (`6/6`).
   - `C^*`: all `256` `5 x 5` Leibniz determinants exact (`{-3: 1, -2: 17, -1: 143, 0: 95}`, `0` positive), `20` random strictly ordered realizations `< 0` matching Lemma 1, exact `5 x 4` minor sign table (`9/20` non-fixed, `>= 1` per column, all `8` extreme minors fixed).
   - All `10/10` hardcoded `4 x 4` integer matrices `P_1^+ .. P_5^-` (`PROOF.md` L138–161) satisfy all strict orderings and match exact printed determinants (`+1040403, -999294, +1050497, -999595, +1019997, -1029897, +1020405, -989295, +989295, -1020504`).
   - `C^+`: all `256` Leibniz determinants exact (`{+1: 152, +2: 26, +3: 2, 0: 76}`, `0` negative) and `9/20` non-fixed minors with `>= 1` per column.
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/gss-1602.01641-simplex-orderings/verify.py` → exit `0`, `ALL CHECKS PASSED`.
