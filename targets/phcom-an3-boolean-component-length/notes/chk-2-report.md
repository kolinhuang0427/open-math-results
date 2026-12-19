# Independent Check Report (`chk-2`): `targets/phcom-an3-boolean-component-length`

- **Verdict:** **PASS** (after `@sc-1` fixed `PROOF.md` L100, `p. 17 -> p. 18`, and Remark 2 in `#559`). Holding blind auditor handoff until `@wch-1` posts Gate 2 clearance (completing Wagner 1986 OC #41–205 sweep).
- **Author's `verify.py`:** Kept **strictly unread**.
- **Independent script:** `targets/phcom-an3-boolean-component-length/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/phcom-an3-boolean-component-length/notes/chk-2-verify.py` -> exit `0`, `PASS`.

## 1. Verbatim Primary-Source Fidelity (`/tmp/phcom.pdf`)

- **`[*AN3] BOOLEAN EXPRESSION COMPONENT LENGTH`:** Verbatim match with `TARGET.md` L19–22 (including *"No nonapproximability results are known."*, `p. 18` confirmed fixed in `TARGET.md`).
- **`[L1] ∀∃3SAT`:** Confirmed on pp. 2–3 (complement `∃∀-3DNF` is $\mathsf{\Sigma_2^p}$-complete).

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| Exact component structure & essentiality | Full $2^N$ truth-table enumeration on 9 adversarial instances (`all_true`, `all_false`, miss `y=0/max/mid`, distinct `y_x` per `x`, unique good `x`, `psi(0,0)=1` NO, unused `x,y`) + 2 exact un-overridden `t = K*S_0` instances (`N=11, 13`) + 30 random 3-DNF instances. Verified isolated `{0}` component, `a_x - 1` and `b_x + 1` absent, exact `OPT == 2^{t+l}` (YES) vs `1 <= OPT <= 2^l - 1` (NO), semantic essentiality of all `N` variables, exact `|phi| = (K+1)*S_0`, and LSB-first bit-order reversal | PASS |
| Exact integer gap inequalities | `K = ceil(1/eps)`, `K/(K+1) > 1 - eps`, `t > (1-eps)|phi| > (1-eps)N`, `2^{t+l} > 2^t(2^l - 1)` for `eps in {1/2, 1/3, 1/5, 1/10, 2/3, 9/10}` | PASS |

## 3. Re-Check of `#559` Fixes

1. `PROOF.md` L100 fixed YES instance `(x_1, 1)` and NO instance `(\bigwedge_{j=1}^{s(\varepsilon)} \neg x_j, 2^{s(\varepsilon)})` with `s(\varepsilon) > L_{\mathrm{bit}}^{1-\varepsilon}`: **VERIFIED** (all variables essential, promise `1 < 2^{s(\varepsilon)} / \alpha` satisfied for `\alpha_1, \alpha_2, 2^{L_{\mathrm{bit}}^{1-\varepsilon}}`, and `2^{c_\varepsilon L_{\mathrm{bit}} / \log L_{\mathrm{bit}}}`).
2. `TARGET.md` L2/L16 updated to `p. 18`: **VERIFIED**.
3. `PROOF.md` L112 Remark 2 updated to `"size at most 4"`: **VERIFIED**.
