# Gate 1 Independent Verification — `appel-rta2010.17-base-dup-norm`

- **Verifier:** `check-1`
- **Date:** `2026-12-24`
- **Verdict:** **PASS** (zero proof defects; 1 trivial `[sic]` quote nit `intert` vs `inert`; textbook 2-rule, 3-symbol refutation of Remark 6.21)

## 1. Files, Dedup, and Primary Source

- Directory contains `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; no `CONTESTED.md`.
- Local dedup: zero prior Appel / `RTA.2010.17` / STTRS targets in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Primary source checked verbatim against downloaded VoR PDF `RTA.2010.17.pdf` (16 pp., *RTA 2010* / *LIPIcs* **6**:17–32, `doi:10.4230/LIPIcs.RTA.2010.17`):
  - License: `CC-BY-NC-ND 3.0` (p. 16 `creativecommons.org/licenses/by-nc-nd/3.0/`).
  - Definition 1.1 (p. 18), Definition 6.7 (p. 28), Definition 6.13 (p. 29), Theorems 6.18 & 6.19 (pp. 30–31), and Remark 6.21 (p. 31) verified verbatim. *(Trivial `[sic]` nit: VoR PDF spells `'applicatively intert'`, rendered as `'applicatively inert'` in `TARGET.md`/`COUNTEREXAMPLE.md`.)*

## 2. Independent Clean-Room Check (written and run before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_appel10.py` (zero floats, zero divisions).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_appel10.py` (exit `0`):
  `ALL_CLEANROOM_OK t0_steps=66 t1_steps=32`
- Checks: simple typability of `R_0, R_1, M, N`, type orders (`ord(τ_f)=2, ord(τ_g)=3, ord(τ_h)=1`), unique reducts `M -> N` and `N -> M` (also with inert constants `a:o, b:o`), and strict decrease of `μ` (`66` open `T_0`-steps incl. higher-order free vars) and `#_g` (`32` open `T_1`-steps).

## 3. Audit of `COUNTEREXAMPLE.md`

- **Hypotheses (§2):** Disjoint signatures (`{f}` vs `{g, h}`), valid simple types (`o` on both sides of `R_0, R_1`), pattern property (no `V t` subterm), only base-type `x : o` duplicated in `R_0` (`Z : o→o→o` linear), `R_1` strictly linear, both left-linear, non-overlapping, orthogonal, confluent, non-collapsing, non-erasing.
- **Termination of `T_0` (on all open simply typed `Σ_0`-terms):** Measure `μ(v)=μ(f)=1, μ(ft)=2μ(t)+1, μ(t_1 t_2)=μ(t_1)+μ(t_2)` (`t_1 ≢ f`). Root step gives `μ(t) = 2μ(σ(x)) + μ(σ(Z)) + 1 = μ(s) + 1` (since `type(σ(Z)) = o→o→o ≠ τ_f` ensures `σ(Z) ≢ f`); right congruence strictly monotone in both branches; left congruence `u t_2 → u' t_2` has `u ≢ f` (single symbol) and `u' ≢ f` (RHS `Z x x` is an application). Exact.
- **Termination of `T_1`:** `#_g` strictly decreases by `1` at every step. Exact.
- **Unique 2-cycle in `T_0 ⊕ T_1`:** `M = f (g f) h : o` has unique redex at root (`R_0`) yielding `N = h (g f) (g f) : o`, whose unique redex at root (`R_1`) yields `M`. Neither normalises nor terminates. Adapted component-type size `#o = 0` check: `|M| = (6, 6) < (8, 8) = |N| > (6, 6) = |M|`. Exact.

## 4. Audit of Finder's `verify.py`

- AST audit: `lines=497 imports=['ast', 'builtins', 'os'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Execution: `.venv/bin/python -B -W error -u targets/appel-rta2010.17-base-dup-norm/verify.py` exited `0`:
  `RULE_PROPS_OK ord_f=2 ord_g=3 ord_h=1` / `CYCLE_OK M->N->M unique=True comp_size_base0_M=(6, 6)_N=(8, 8)` / `GROUND_CONST_VARIANT_OK` / `T0_MEASURE_OK terms=225 steps=57 root_checks=15` / `T1_MEASURE_OK terms=740 steps=44` / `SANITY_C25_OK` / `AST_CLEAN lines=497` / `ALL_CHECKS_PASSED`.

## 5. Gate 2 Residuals

- `OpenAlex` daily `$0` budget until `2026-12-25T04:40Z`; `CR` and `S2` returned `429` at `~08:06Z` (check `watch-4` Gate 2 note).
