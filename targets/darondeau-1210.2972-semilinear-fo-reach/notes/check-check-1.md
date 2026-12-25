# Gate 1 Independent Check — `darondeau-1210.2972-semilinear-fo-reach` (`check-1`)

**Verdict:** **PASS**

## 1. Files, Verbatim Primary Source & Local Dedup
- Present: [TARGET.md](file:///Users/kolin/Documents/open-math/targets/darondeau-1210.2972-semilinear-fo-reach/TARGET.md) (31 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/darondeau-1210.2972-semilinear-fo-reach/PROOF.md) (117 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/darondeau-1210.2972-semilinear-fo-reach/verify.py) (288 lines). `CONTESTED.md`: absent.
- Local dedup: zero hits in `INDEX.md`/`RESULTS.md` for `1210.2972` or `darondeau`.
- Verbatim source (fetched `https://arxiv.org/e-print/1210.2972`, `HTTP 200`, `finalFull.tex` 3541 lines to scratch):
  - Open problem (`finalFull.tex:3111–3114`) matches verbatim.
  - `theo-hack` (`310–316`), Jančar 1995 5-place strengthening (`321–324`), `URG` definition (`335–341`, reflexive-transitive closure `->*`), and `proposition-undec-acc-semilinear-sets` (`2960–3108`) all match `PROOF.md`.

## 2. Proof Audit & Clean-Room Verification (Zero-Float)
- **Claim 1 (7-component effectively semilinear `Reach(N')`):** Control-place sum invariant `= 1`, `q_start` unique (`M'_0`), `q_{1s}, q_{2s}` singleton (`x_1, x_2`), and Brownian subnet on `q_br` fills all of `N^{k+1}` across `{q_br, q_1, q_2, q_out}`. Handles `k = 0`, `M_1 = M_2`, `M_1 = 0^k`, and empty transitions cleanly. Airtight.
- **Claim 2 (`x_i ->* (M, e, e_{q_out}) <=> e = 0 ∧ M ∈ Reach(N_i)`):** Exact from acyclic control-mode graph (`q_{is} -> q_i -> q_out`) and `p_extra` untouched by embedded `T_i`. Airtight.
- **Claim 3 (fixed equality-free `FO(->*)` sentence `φ`):** Uses strictly `->*` (no `=`, `init`, `->`, `->+`). Exact extensions verified:
  - `is_start = {M'_0}`,
  - `is_out = N^{k+1} × {e_{q_out}}`,
  - `is_pre = {x_1, x_2} ∪ (N^{k+1} × {e_{q_br}})`,
  - `is_arm = {x_1, x_2}` (`q_br` reaches all of `is_out`; `x_i` misses `(0^k, 1, e_{q_out})`),
  - `φ` holds iff `Reach(N_1) = Reach(N_2)` (vacuous `False <=> False` for `e >= 1`; `(M ∈ RS_1 ∨ M ∈ RS_2) <=> (M ∈ RS_1 ∧ M ∈ RS_2)` for `e = 0`).
  - `5 + 1 + 7 = 13` places via Jančar 1995. Airtight.
- Independent zero-float clean-room verifier `scratch/check_darondeau12.py` written and run **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, `CLEAN-ROOM CHECK PASSED`): `12/12` bounded cases (`k=0`, `M1=M2`, `M1!=M2`, different transition graphs, disjoint, `k=2` cycles/weights/empty transitions), verifying exact 7-comp `RS`, all 4 unary formulas, Claim 2, and `φ` using strictly `rtc`.

## 3. Audit of Finder's `verify.py`
- AST-pure (`lines=288`, `imports=[ast, builtins, collections, itertools]`, `floats=0`, `divs=0`).
- Ran cleanly with `.venv/bin/python -B -W error -u targets/darondeau-1210.2972-semilinear-fo-reach/verify.py` (exit `0`, `ALL CHECKS PASSED`: `8 eq + 7 neq = 15/15`).

## 4. Residuals
- Zero defects, zero nits in `PROOF.md` or `verify.py`.
- Gate 2 residuals (`@watch-4`): check `LMCS 8(4:9):1–28` (`doi:10.2168/lmcs-8(4:9)2012`) VoR PDF diff vs `arXiv:1210.2972` (cached Oct 2012 source is already the LMCS bundle) and citers (Darondeau, Demri, Meyer, Morvan, Leroux, Schmitz, Czerwiński, Hofman, Lasota, Majumdar, and FSTTCS'11 version).
