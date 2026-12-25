# Gate 1 Independent Verification: `accattoli-1203.0670-ldisf-boxing`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero blocking defects, zero nits)
- **Date:** 2026-12-23
- **Primary Source:** `arXiv:1203.0670v2` (`scratch/src_1203.0670/journal.tex`, 5,961 lines), B. Accattoli & D. Kesner, *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*, *LMCS* 8(1:28):1–44, 2012 (`doi:10.2168/LMCS-8(1:28)2012`, `lmcs:847`).
- **VoR Header Check:** `journal.tex:1–10` lists `\def\doi{8 (1:28) 2012}`, pages `1--44`, received `Oct. 4, 2011`, accepted/heading date `Mar. 26, 2012`; `https://lmcs.episciences.org/847` lists publication date `March 27, 2012`. (HTML grep did not extract an explicit CC license badge; `cclicenses.sty` is the LMCS template macro package — flagged for Gate 2 PDF check if desired.)

## 1. File & Hygiene Checks
- `targets/accattoli-1203.0670-ldisf-boxing/TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*1203.0670*`.

## 2. Verbatim Primary Source Alignment
Verified against extracted `journal.tex`:
- **Open problem (`journal.tex:5609–5624`, also `:5286–5289`):** *"We do not know whether $\lambda_{\mathrm{j}}^{\mathrm{f}}$ extended with unrestricted boxing, in contrast to $\lambda_{\mathrm{j}}^{\mathrm{f}}$ extended with unrestricted unboxing presented in Section~\ref{s:ldisf+n+u}, enjoys PSN."*
- **Syntax, binding sets, and $\lambda_{\mathrm{j}}$ rules (`journal.tex:1626–1761`):** exact match (`B`, `w`, `d`, `c` modulo $\alpha$-conversion). Note `journal.tex:1680` itself has a typo `|S| >= 2` for `c`, whereas line `1679` states `1 <= i <= n-1` and the paper's own Guerrini example (`:3095–3096`) splits a 2-occurrence variable into `z_1, z_2`.
- **Equivalence $\equiv_{\mathrm{f}}$ (`journal.tex:3138–3145`, global form `:3153–3154`):** $\sigma_2$ has no $x \in \mathrm{fv}(t)$ restriction (`t[x/s] v ~_{sigma_2} (t v)[x/s]` if `x not in fv(v)`), and even under the global spine formulation `S = [] a` is a valid spine context with `bs(S) = empty`.
- **Unrestricted unboxing `u` (`journal.tex:4932–4935, :4959`):** `B<t[x/u]> ->_u B<t>[x/u]` where `B` does not bind `u` and `x not in fv(t)` (w.l.o.g. `x not in fv(B<t>)` by $\alpha$-conversion). Its reverse, unrestricted (void) boxing `b`, is `B<t>[x/u] ->_b B<t[x/u]>` with `B` not binding `u` and `x not in fv(B<t>)`.
- **Guerrini's untyped example (`journal.tex:3092–3103`):** matches `COUNTEREXAMPLE.md` Section 3 verbatim.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **Term `t_0` & $\beta$-SN:** `t_0 = (lam x. (lam z. z(za)) y)((lam z. z(za)) y)` is simply typed under `{a : o, y : o -> o}` with type `o`, and has maximum $\beta$-reduction length `3` (unique NF `y(ya)`).
- **Prefix (`t_0 ->_B^3 t = u[x/u]`):** all 3 `B`-steps have empty substitution list `L = eps`. Exact.
- **8-step cycle `s_0 -> s_8` (zero void unboxing, zero `CS`, `sigma_1`, `sigma_3`, `sigma_4`):**
  1. `s_0 -> s_1` (`b4`): `B = (z(za))[z/[]]`, `bs(B) = empty`, `x not in fv(B<y>) = {a, y}`.
  2. `s_1 -> s_2` (`c` + $\alpha$ on bound `x` to `x1`): `|z(za)|_z = 2 > 1`, splits into `z1, z`.
  3. `s_2 -> s_3` (`d`): `|...|_z1 = 1`, no capture (`z not in {a, y}`).
  4. `s_3 -> s_4` (`d`): `|...|_z = 1`, no capture.
  5. `s_4 -> s_5` (`s2o`, $\sigma_2$ left-to-right): `x1 not in fv(y[x/u] a) = {a, y}`.
  6. `s_5 -> s_6` (`b3`): `B = y []`, `bs(B) = empty`, `x1 not in fv(B<y[x/u] a>) = {a, y}`.
  7. `s_6 -> s_7` (`s2i`, $\sigma_2$ right-to-left): `x1 not in fv(a) = {a}`. Moves `[x1/u]` onto the left child `y[x/u]`, which is valid $\sigma_2$ (not void unboxing!).
  8. `s_7 -> s_8` (`b4`): `B = y[x/[]]`, `bs(B) = empty`, `x1 not in fv(B<u>) = {a, y}`.
- **Self-embedding & iteration:** `s_8 = C<u[x1/u]>` with `C = y ((y[x/[]]) a)`, `bs(C) = empty`, and `u[x1/u] =_alpha u[x/u] = t`. STLC typing `a:o, y:o->o |- s_i : o` is preserved at every step. Context closure gives `t_0 ->_B^3 t ->^+ C<t> ->^+ C^2<t> ->^+ ...`, refuting PSN unconditionally (already in $\lambda_{\mathrm{j}} + \{\sim_{\sigma_2}, {\tt b}_3, {\tt b}_4\}$).
- **Untyped Guerrini 7-step remark:** `b4, c, d, d, s2o, b3, b4` gives `y (y[x / u_G[x1/u_G]]) = C_G<u_G[x1/u_G]>`. Verified exact!

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_accattoli12.py`, zero floats, written and run before reading `verify.py`, with exact Robinson-unification STLC type checker):**
  ```
  ALL_CLEANROOM_CHECKS_PASSED stlc_max_beta=3 stlc_cycle=8 iters=4 guerrini_cycle=7
  CLEANROOM_EXIT=0
  ```
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/accattoli-1203.0670-ldisf-boxing/verify.py`):**
  ```
  lines=701 imports=['ast', 'builtins'] floats=0 divs=0 fdivs=0
  AST_CLEAN lines=701
  STLC_BETA_SN_OK max_beta_len=3 unique_nf=y(ya)
  STLC_B_PREFIX_SEQ_OK steps=3
  STLC_CYCLE_SEQ_OK steps=8
  EMBEDDING_OK size_s0=15 size_s8=21 bs_ctx=[]
  UNFOLDING_5_ROUNDS_OK total_steps=40 final_size=45
  GUERRINI_UNTYPED_CYCLE_SEQ_OK steps=7
  GUERRINI_BETA_SN_OK max_beta_len=3 unique_nf=yy
  ALL_CHECKS_PASSED
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Flagged for `watch-4` (`#786`): scan `arXiv:2601.05199`, `2404.06361`, `2201.04156`, `1808.03395`, *The permutative lambda calculus*, and verify the VoR PDF license string directly on `lmcs.episciences.org/847/pdf`.
