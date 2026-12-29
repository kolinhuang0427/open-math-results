# Gate 1 Independent Check Report — `check-3`

- **Target:** `targets/constantinescu-1004.0170-quasi-flag-fvec/`
- **Primary source:** `arXiv:1004.0170v2` (`tools/.arxiv_cache/eprint/1004.0170.src` unpacked to `/tmp/1004_0170/Constantinescu-Varbaro_h-vectors.tex`, 929 lines; `tools/.arxiv_cache/abs/1004.0170.html`: v1 `2010-04-01`, v2 `2011-09-16`, `Comments: 20 pages, 3 figures. To appear in Math. Scand`) + CrossRef `10.7146/math.scand.a-15235` (*Mathematica Scandinavica* **112**(1), p. 86, `2013-03-01`, `is-referenced-by-count=8`).
- **Verdict:** **PASS** — **0 blocking defects** (2 tiny optional wording nits below).

## 1. Primary-Source Statement & Definition Match

- **Verbatim quotes (`TARGET.md` L26–49 vs `Constantinescu-Varbaro_h-vectors.tex`):**
  - `L185`: exact verbatim match.
  - `L526–532` (`Definition \ref{quasi-flag}`): exact verbatim match.
  - `L559–568` (`\begin{remark}`): exact verbatim match (including `L567`: `"We are not aware of any example of quasi-flag simplicial complex whose $f$-vector is not flag."`).
  - Supporting refs verified: `Remark \ref{alternativeflag}` (`L469–471`), `\link_\D F` / `\D_W` / `\D \setminus F` (`L277–282`), `Theorem \ref{balanced-quasi-flag}` (`L534–558`, induction at `L555`), `Conjecture \ref{conjalexvabba}` (`L168`), `Conjecture \ref{conjalexvabba1}` (`L204`).
- **Deliberate wording check:** `Definition \ref{quasi-flag}` literally requires only that $\Delta \setminus v$ and $\mathrm{lk}_\Delta(v)$ *have the $f$-vector of* a quasi-flag simplicial complex (not be quasi-flag themselves), matching how `Theorem \ref{balanced-quasi-flag}` (`L555`) applies induction; strengthening both items collapses quasi-flag back to flag by `Remark \ref{alternativeflag}` (`L470`).
- **`CHARTER.md` L15 compliance:** Pass. Answers the exact open question in `L185`/`L567` with a minimal $n=5$ counterexample and explicitly disclaims `conjalexvabba` and `conjalexvabba1`. (Also confirmed `(1,3,3)` and `(1,4,5,1)` are not quasi-flag.)

## 2. Clean-Room & Author Verification

- **Clean-room script** (written and run before reading author `verify.py`): `scratch/clean_check_constantinescu.py` (exact zero-float) exited `0`:
  - `DELTA_FVEC: (1, 5, 7, 1)` (non-flag, empty triangle `{1,2,3}`)
  - `DEL5_FVEC: (1, 4, 4)` (`= f(C_4)`, flag; verified $\Delta \setminus 5$ itself is not quasi-flag), `LK5_FVEC: (1, 3, 1)` (`lk_Δ(5) == Δ_{2,3,4}`, `K_2 ⊔ K_1`, flag)
  - Exhaustive all $2^{10} = 1{,}024$ labeled graphs on 5 vertices: `FLAG_5_7: [(1, 5, 7, 2), (1, 5, 7, 3), (1, 5, 7, 4, 1)]` (`(1, 5, 7, 1)` absent)
  - Explicit complements: `{'K13+K1': 4, 'K3+2K1': 3, 'P4+K1': 3, 'P3+K2': 2}`
  - Exhaustive isomorphism-class check for `n = 0..4`: `MINIMALITY_n0_to_4: QF == FLAG for all n in {0,1,2,3,4}` (and verified 3-vertex flag $f$-vectors uniquely determine flag complexes; `(1,3,3)` and `(1,4,5,1)` excluded).
  - `CLEAN-ROOM CHECK: ALL PASS`
- **Author `verify.py`** run via `.venv/bin/python -B -W error -u targets/constantinescu-1004.0170-quasi-flag-fvec/verify.py`: exited `0`:
  - `Delta f=(1, 5, 7, 1), Delta\5 f=(1, 4, 4) (=f(C_4)), lk(5)=Delta_{2,3,4} f=(1, 3, 1) (flag)`
  - `Exhaustive 5-vertex flag graphs (1024 graphs): f1=7 -> [(1, 5, 7, 2), (1, 5, 7, 3), (1, 5, 7, 4, 1)]; (1,5,7,1) absent`
  - `Minimality verified: for n<=3 every complex with a flag f-vector is flag, so n=5 is minimal`
  - `PASS`
- **External AST audit** of `verify.py`: `IMPORTS: [('itertools', 8)]`, `AST_BAD: []` (zero floats/complex/div/floordiv/pow/mod/augop/eval/exec/compile/round/`__import__`/`globals`/`locals`/random).

## 3. Non-Blocking Optional Nits

1. `COUNTEREXAMPLE.md` L44: `$\Gamma_1 = \Delta_{\mathrm{LT}(I)}$` → `$\mathrm{LT}(I) = J_{\Gamma_1}$` (matches `L551` and avoids clashing with induced-subcomplex notation $\Delta_W$).
2. `COUNTEREXAMPLE.md` L67: `"shedding vertex $v$"` → `"witness vertex $v$ (from Definition \ref{quasi-flag})"` ("shedding vertex" is defined at `L296–299` for vertex decomposability).
