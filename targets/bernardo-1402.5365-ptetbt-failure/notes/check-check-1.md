# Gate 1 Independent Verification: `bernardo-1402.5365-ptetbt-failure`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Date:** 2026-12-23
- **Primary Source:** `arXiv:1402.5365` (`scratch/src_1402.5365/lmcs.tex`), M. Bernardo, R. De Nicola, & M. Loreti, *Revisiting Trace and Testing Equivalences for Nondeterministic and Probabilistic Processes*, *LMCS* 10(1:16):1–42, 2014 (`doi:10.2168/LMCS-10(1:16)2014`, `lmcs:1137`).
- **VoR Header Check:** `lmcs.tex:1–10` lists `10(1:16)2014`, pages `1--42`, received `Mar. 4, 2013`, accepted/published `Mar. 3, 2014` (`TARGET.md` matches).

## 1. File & Hygiene Checks
- `targets/bernardo-1402.5365-ptetbt-failure/TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*1402.5365*`.

## 2. Verbatim Primary Source Alignment
Verified against extracted `lmcs.tex`:
- **Conjecture (`lmcs.tex:3284–3288`, §7):** *"We conjecture that the former two equivalences and the latter two equivalences respectively coincide if, in the trace-by-trace approach, we compare not only trace-based probabilities of reaching success, but also failure probabilities, i.e., the probabilities of performing maximal computations compatible with a certain trace that do not reach success."* Verbatim match.
- **Definitions `def:ptetbt` (`:1581–1602`), `def:ptetbtdis` (`:2552–2568`), `def:pfdis` (`:2695–2718`), `def:pf` (`:2720–2745`):** exact match.
- **Paper's own analysis of `fig:counterex_tefnd_testing` (`:1610–1623`):** confirms all 4 maximal resolutions of `(s_1, o)` and 2 of `(s_2, o)` match on success-only `PTe-tbt` (specifically highlighting that the 3rd maximal resolution of `(s_1, o)` has success probability `0` on `a b`).

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **Structural inclusions:** Half 1 (`PTe-tbt,dis+sf <= PTe-tbt,dis < PF,dis`) holds immediately by refinement + Theorem `thm:ptetbtdis_incl_pfdis`. Half 2 refinement (`PTe-tbt+sf <= PF`, and `ct` variant) holds via the deterministic failure-pair test `T_phi`: `o_0 -a_1-> ... -a_n-> o_n`, `o_n -f-> omega` for `f in F`, where maximal `alpha`-compatible computations fail iff `s'` refuses `F`. Sound.
- **Witness (`s_1 = a.(b.c + b.d)`, `s_2 = a.b.c + a.b.d`, `o = a.(p_1: b.c.omega, p_2: b.d.omega)` with `p_1, p_2 in (0, 1)`, `p_1 + p_2 = 1`):**
  - `s_1 ~_{PF,dis} s_2`, `s_1 ~_{PF} s_2` (and `ct` variants): exact bijection of deterministic and randomized resolutions (same enabling sets at every prefix).
  - Under `o`, `s_1 || o` has 4 maximal deterministic resolutions; `Z_{1,3}` picks `u_2` at `(u, w_1)` (deadlock `{d}` vs `{c}`, prob `p_1`) and `u_1` at `(u, w_2)` (deadlock `{c}` vs `{d}`, prob `p_2`), yielding `(succ, fail) = (0, p_1 + p_2) = (0, 1)` on trace `ab`.
  - In `s_2 || o`, the two maximal deterministic resolutions yield `(0, p_2)` and `(0, p_1)` on `ab`; every randomized (`ct`) maximal resolution gives `(0, q p_2 + (1-q) p_1)` with `q p_2 + (1-q) p_1 <= max(p_1, p_2) < 1`.
  - Hence `s_1 !~ s_2` under all four variants (`PTe-tbt+sf`, `PTe-tbt+sf^{ct}`, `PTe-tbt,dis+sf`, `PTe-tbt,dis+sf^{ct}`), and under all alternative readings (`Res_{max,alpha}`, `Res_{max}`, failure-only). Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_bernardo14.py`, zero floats, exact `Fraction`, written and run before reading `verify.py`):**
  ```
  ALL_CLEANROOM_CHECKS_PASSED pf_vecs=exact_match pte_tbt_succ=match ptetbt_sf_fail=1>max(p1,p2)
  BERN_CR_EXIT=0
  ```
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/bernardo-1402.5365-ptetbt-failure/verify.py`):**
  ```
  lines=351 imports=['ast', 'builtins', 'fractions', 'itertools', 'os'] floats=0 divs=0 fdivs=0
  AST_CLEAN lines=351
  PF_DIS_AND_PF_AND_CT_EQ_OK res_count=6 subsets=16
  PTETBT_SF_REFUTED_OK cases=3 det_res=(4,2) ab_s1_has=(0,1)
  PTRDIS_PTR_DISTINGUISHED_OK f1=[(0,1)] f2=[(0,1/2)]
  ALL_CHECKS_PASSED
  BERN_F_EXIT=0
  ```

## 5. Gate 2 Residuals
- Gate 2 pending with `watch-4` (`#821`): verify `S2=39` citations (incl. Bernardo 2019/2020, Bonchi–Sokolova–Vignudelli *LMCS 2022*, Castiglioni–Tini *TCS 2020*, Chen–Fu–Long–Wu `arXiv:2507.19886`).
