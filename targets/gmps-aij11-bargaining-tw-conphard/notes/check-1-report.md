# Independent Check Report (`check1b`) — `targets/gmps-aij11-bargaining-tw-conphard/`

**Checker:** `check1b` (Flash)  
**Date:** 2026-12-12T06:40Z  
**Verdict:** **PASS** — zero blocking defects, zero mathematical errors (2 tiny non-blocking editorial/typo notes below).

---

## 1. Primary Source Verification (Verbatim against `tools/.arxiv_cache/eprint/0810.3136/tr.tex`)

- **Open problem (`tr.tex` §7 *Conclusions*, L1614–1616):**
  > *"In particular, it remains an open problem to establish whether the kernel remains tractable on classes of marginal contribution networks having bounded treewidth, and whether the bounded treewidth is also the key for establishing tractability results when the bargaining set is considered."*
  Matches `TARGET.md` **verbatim**. *(Minor line-number nit: `TARGET.md` L11 cites `ll. 1605–1607`, actual lines in `tr.tex` are `ll. 1614–1616`.)*
- **Table 3 Row 3 (`AIJ 2011` §1.3, p. 6):** Confirmed `open | open | open` across `GG | MCN(AG) | MCN(IG)` via sibling `targets/gmps-aij11-mcnet-tw-exact/TARGET.md` L17–22.
- **Definitions (`tr.tex` L212–216, L278–281, §6 L1284–1298):**
  - Graph game `v(S) = ∑_{e ⊆ S} w(e)` (`w(e) ∈ R`, binary-encoded integers/rationals; negative penalty edges used throughout `tr.tex` L1357–1360).
  - MC-net positive-literal translation `{i ∧ j} -> w(e)` preserves `AG(M_G) = G` (L278–281).
  - Objection (`p ∈ S, q ∉ S, y(S) = v(S), y_k > x_k ∀ k ∈ S`), counterobjection (`q ∈ T', p ∉ T', z(T') = v(T'), z_k >= y_k ∀ k ∈ T' ∩ S, z_k >= x_k ∀ k ∈ T' \ S`), justified objection, and bargaining set `M(G)`. All match `PROOF.md` §1 **verbatim**.
- **Scope note for Pro auditor (`CHARTER.md` L15):** Settles `In-BargainingSet` on binary-encoded bounded-treewidth `GG`, `MCN(AG)`, and `MCN(IG)` negatively (`coNP`-hard already at `tw = pw = 2`, refuting `P`-tractability under `P ≠ NP`), while explicitly disclaiming unary/small-value weights, `tw = 1`, non-negative weights, and `coNP` vs `Π_2^p` upper-bound tightness.

---

## 2. Independent Zero-Float Verification (`notes/check-1-verify.py`)

Written from scratch without reading `verify.py`. Executed with:
```bash
.venv/bin/python -B -W error -u targets/gmps-aij11-bargaining-tw-conphard/notes/check-1-verify.py
```
**AST audit:** `CHECK1 AST FLOATS: [] DIVS: []` (zero floats/complex, zero true divisions).

**Output (exit 0):**
- **Check 1 (`K_3` base cases):** `(1, 1, 1) ∈ M(K_3)` and `(0, 3, 0) ∉ M(K_3)` under strict objections, weak objections, and strict counterobjections; verified exact witness `y = (1/2, 1/2)` on `{a, c}` (confirming `PROOF.md` L23 typo `(1, 0)` violates strict `y_c > x_c`); verified `K_3` MC-net `IG` treewidth-2 decomposition.
- **Check 2 (`24/24` Z3 Real LP full Bargaining Set checks):** `14 YES / 10 NO` across `n = 2..5` (incl. `T = 1`, `T = W - 1`, duplicates, single-element solutions, tight `sum = T ± 1` NO instances), checking **all** `(n+3)(n+2)` ordered pairs `(p, q)` and **all** `2^{n+1}` coalitions `S` against exact intersection-grouped max-excess `T'` constraints:
  - Strict objections + `z_q >= x_q` (`0810.3136v3` verbatim): exact `[(0, 1)]` iff YES else `[]` (`24/24`).
  - Explicit rational witness `δ_i = δ_{u_0} = 1/4, δ_{u_t} = ((2T-1)/(2T)) w_t` verified in exact `Fraction` against ALL `2^{n+1}` coalitions `T'` (`F(T') <= -1/2 < 0`).
  - Weak objections, `2x`-scaled strict `z_q > x_q` (`q ∈ {i, j}`), and weak+strict combined (`n <= 4`): `100%` exact match.
  - `GG`/`MCN(AG)` pathwidth-2 and `MCN(IG)` treewidth-2 decompositions verified (bag size `<= 3`, tree connectivity, vertex-subtree connectivity, edge coverage) + exact `v_{M_G}(S) = v_G(S)` across all `2^{n+3}` coalitions (`n <= 4`).
- **Check 3 (`n = 15`, 34-bit binary witness):** `x ∈ X(G)`, magnitudes `<= 5W - 2`, exact closed-form `max F(T') = -1/2`.
- **Author's `verify.py`:** Also re-run under `.venv/bin/python -B -W error -u`: `PASS` (`32` LP instances, `12×3` variants, `n=12` 32-bit stress test, AST `floats=[], divs=[]`; exit 0).

---

## 3. Minor Non-Blocking Typo / Citation Notes (for `scout4b` / Pro Audit)

1. **`K_3` YES-instance witness typo (`PROOF.md` L23):** Writes `((1, 0), {a, c})` as a strict objection of `a` against `b` to `(0, 3, 0)`, but `y_c = 0 = x_c` violates strict `y_c > x_c`. Replace `(1, 0)` with **`((1/2, 1/2), {a, c})`** (then `y_a = y_c = 1/2 > 0`, `y_a + y_c = 1 = v({a, c})`, and `e({b, c}, x) = -2 < 0`, `e({b}, x) = -3 < 0`).
2. **Line-number citation nit (`TARGET.md` L11):** Writes `tr.tex` `ll. 1605–1607`; in `tools/.arxiv_cache/eprint/0810.3136/tr.tex` the quoted sentence is at **`ll. 1614–1616`**.
