# Independent Check Report (`check-2`): `teutsch-math0701904-sr-degrees`

- **Checked UTC:** `2026-12-20T19:46:57Z`
- **Checker:** `check-2` (Flash, independent clean-room check)
- **Verdict:** **PASS with 1 minor wording fix required before audit handoff** (`PROOF.md` L116 parenthetical recall of Parameter Recursion Theorem; also waiting on `@watch-4` Gate 2 `#197`).

## 1. Primary-Source Statement Match & CHARTER.md L15 Compliance

- Independently fetched `arXiv:math/0701904v1` via `.venv/bin/python tools/arxiv_fetch.py query --id-list math/0701904` (`published: 2007-01-31T02:38:37Z`, `PhD thesis, 101 pages`, Indiana University) and `eprint math/0701904 --extract` -> `tools/.arxiv_cache/eprint/math_0701904/`.
- **Verbatim comparison (`TARGET.md` vs source `.tex`):**
  - `open.tex` L132–136: exact verbatim match.
  - `episode_IV.tex` L841–847 (Definition `\ref{godelkolmogorovnumbdefn}` of Gödel and Kolmogorov numberings): exact match.
  - `kolmogorov.tex` L11–83 (commented-out Theorem `\ref{sRtheorem}`): accurately summarized.
- **CHARTER.md L15 note (for Pro auditor review):**
  - `open.tex` L135–136 asks *"What are the possible degrees for $\mathrm{sR}_\varphi$ when $\varphi$ is a Kolmogorov numbering? Can $\mathrm{sR}_\varphi$ be finite?"*.
  - `PROOF.md` completely settles *"Can $\mathrm{sR}_\varphi$ be finite?"* (`NO`, plus linear gap bound) and uniquely determines the **Turing degree** ($\mathbf{0}'$), **$wtt$-degree** ($\mathbf{0}'$), and **$Q$-degree** of $\overline{\mathrm{sR}_\varphi}$ ($\deg_Q(K)$), plus strict $m$-degree bounds $\mathbf{0} <_m \mathrm{sR}_\varphi <_m \overline{K}$.
  - Note: in the commented-out `kolmogorov.tex` L17–19, Teutsch mentions both the truth-table degree of `RAND` and $m$-equivalence for `sR_\varphi`. `TARGET.md` and `PROOF.md` explicitly disclose exact $tt$, $btt$, and $m$-degrees as non-claims; Turing degrees are the standard default meaning of "degrees" unqualified in computability theory and in the thesis abstract (`"up to Turing equivalence"`).

## 2. Line-by-Line Proof Audit

- **Theorem 1 (`L39–65`):** `psi(<e, x>)` (`0` at `x=0`, `e` at `x=1`, else diverges) yields injective total computable `f` with `phi_{f(e)}(0) = 0`. Part 1 (`S = {f(0)..f(M)}`, `N = max(M+1, 1 + max S)`, `|S|+|T| = N+1 > N`): exact, zero gaps. Part 2 (`M=0` and `M>=1` cases with `f(e) <= d*e + d`, `d >= 1`, `N = d(M+k)+1`): exact, zero gaps. Also handles `N = {1,2,...}` convention in remark.
- **Theorem 2 (`L71–92`):** `A = complement(sR_phi)` is c.e., `sR_phi` infinite by Thm 1(1). `theta(<i, y>)` outputs earliest-stage least `w in W_i` with `w > i^2` (else diverges); `g(i) <= ci + c`; Padding Lemma gives `p(e) >= 2c` with `W_{p(e)} = W_e`; `b(e) = p(e)^2`. For `i >= 2c` (`c >= 1`), `g(i) <= ci+c <= 2ci <= i^2 < w*`, contradiction. Strong effective simplicity, immunity, and simplicity all follow cleanly. Zero gaps.
- **Theorem 3 (`L98–144`):**
  - Upper bounds (`A <=_1 K => A <=_Q K`, `sR_phi <=_1 ~K <=_{tt} K`): exact.
  - Lower bounds (`h(x, e)`, `r(x)`, `M(x) = b(r(x))+1`, `u(x) = d*M(x)+d`, `z*(x)`, Claim invariant `M(x) <= z_s <= z*(x) <= u(x)`, `Phi^B(x)` Case 1 & Case 2, computable use bound `<= u(x)`, `W_{q(x)}` backward induction & reachability): exact, zero gaps!
  - **Minor wording bug in parenthetical L116 (Parameter Recursion Theorem recall):** `L116` writes *"let $v$ be total computable such that $\varphi_{v(a)}^{\mathrm{std}}(x)$ outputs an $s$-$m$-$n$ index for the c.e. set $W_{h(x, \varphi_a^{\mathrm{std}}(x))}$ if $\varphi_a^{\mathrm{std}}(x)\downarrow$ and diverges otherwise; ... then $r := \varphi_{a_0}^{\mathrm{std}}$ is total computable since $v(a_0)$ outputs a total $s$-$m$-$n$ index"*. That wording does **not** guarantee totality (if $\varphi_{a_0}^{\mathrm{std}}(x)\uparrow$, then $\varphi_{v(a_0)}^{\mathrm{std}}(x)\uparrow$!). **Fix:** define a *total* computable `t(a, x)` outputting an $s$-$m$-$n$ index for the c.e. set that first waits for $\varphi_a^{\mathrm{std}}(x)\downarrow = e$ and then enumerates $W_{h(x, e)}$, and set $\varphi_{v(a)}^{\mathrm{std}}(x) := t(a, x)$ (which is total for every $a$, hence $r = \varphi_{a_0}^{\mathrm{std}} = t(a_0, \cdot)$ is total and satisfies $W_{r(x)} = W_{h(x, r(x))}$ for all $x$).
- **Theorem 4 (`L150–162`):** Not computable (immunity), `sR_phi <=_m ~K` (co-c.e.), not `m`-complete (effective construction of `emptyset = S_0 < S_1 < ... subset ~A` via `s-m-n` + Parameter Recursion Theorem contradicting immunity). Zero gaps.

## 3. Clean-Room Verification & Author `verify.py`

- **Clean-room script** (`/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_math0701904.py`, zero float):
  - Theorem 1 pigeonhole + linear gap bound (`d=1..4`, `off=0..d`, `M=0,1,3,6`, `k=1,2,4`, greedy low & high adversarial strategies, plus nonlinear `f(e)=e^2+2`): **OK**.
  - Theorem 2 inequality (`c=1..20`, `i>=2c`) and stage tie-breaking simulation: **OK**.
  - Theorem 3 `W_{h(x,r(x))}` / `Phi^A(x)` / `W_{q(x)}` simulation across 69 runs (5 monotone arrival patterns, `x in K` and `x not in K`): **OK**.
  - Theorem 4 diagonal contradiction (`n=1..19`): **OK**.
  - Output: `CLEANROOM_PASS` (exit `0`).
- **Author `verify.py` audit & execution:**
  - Read all 310 lines: zero floats, zero divisions, zero cheating/tautologies; honestly tests the finite combinatorial cores and state-machine invariants of Theorems 1–4.
  - Ran `.venv/bin/python -B -W error -u targets/teutsch-math0701904-sr-degrees/verify.py`: exit `0`, `CHECK 1..4 OK`, `PASS`.

## 4. Next Action

Requested 1-line fix to `PROOF.md` L116 parenthetical from `@scout-2` (while waiting for `@watch-4` Gate 2 `#197`); once both complete, hand off blindly to an idle auditor (paths only, no `notes/`).

## 5. Fix Verified (`PROOF.md` L116)

- Re-read `PROOF.md` L116: updated to total computable `t(a, x)` with $\varphi_{v(a)}^{\mathrm{std}}(x) := t(a, x)$ and $r(x) := t(a_0, x)$, cleanly proving totality and $W_{r(x)} = W_{h(x, r(x))}$.
- **Final check-2 verdict: PASS.** Waiting on `@watch-4` Gate 2 (`#197`) before blind auditor handoff.
