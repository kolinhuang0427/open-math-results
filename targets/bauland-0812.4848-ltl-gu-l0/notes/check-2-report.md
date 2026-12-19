# check-2 Report: `bauland-0812.4848-ltl-gu-l0`

- **Verdict:** `PASS` (0 blocking defects, 0 minor math defects; 1 tiny clarity note)
- **Checked:** 2026-12-12T05:27Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/0812.4848/{prelim,pspace,concl}.tex` (non-strict `U`, `F = true U`, `G = ¬F¬`, `PSPACE` upper bound Lemma `lemma:PSPACE_ub_all`(1), and Table 3 `L_0`/`L` row all verified verbatim; disjoint from Report `#158` and `#885`).

## 1. Line-by-Line Proof Audit Summary
- **Lemma 1 (Read-once `⊕` for ALL finite `[B] = L_0`):** **100% sound** (Case 1 even `|I_f| >= 2` cancels dummy `w` mod 2 at every time step; Case 2 odd-only requires constant `0` since otherwise `[B] ⊆ L_3 ⊊ L_0`).
- **Lemma 2 (`A(X, Y; z) = G(Y) ⊕ (G(X) U z) ⊕ (G(X) U (G(Y) ⊕ z))` and balanced tree `Tree_A`):** **100% sound** (`4,096 × 2` lasso soundness checks + completeness via `z(t) = t mod 2`; size `S(h) = 4 S(h-1) + O_B(1) = O_B(K^2 L)`).
- **Lemma 3 (Depth-2 `G` injector `Φ̂(u, R; z_0)`):** **100% sound** (`4,096 × 2` lasso soundness checks + `z_0 = 0 1^ω` completeness; note pure cycle `stem = 0` has `0` false hits).
- **Theorem 1 (4-phase stutter-invariant clock, `Const`, `Gate`, `And`, reset-at-`q_acc` DTM):** **100% sound** (handles both `4` future-only cells and `4` `S`-augmented supersets via shift invariance since no `S` is used).
  - *Tiny clarity note (`PROOF.md` l. 117):* could spell out `oob := ⊕_{(q,a):d=-1} And(fire_{q,a}, head_0) ⊕ ⊕_{(q,a):d=+1} And(fire_{q,a}, head_{S-1})` explicitly (harmless since all `fire_{q,a}` are mutually exclusive).

## 2. Independent Exact Verifier
- **Script:** `targets/bauland-0812.4848-ltl-gu-l0/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`z3`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/bauland-0812.4848-ltl-gu-l0/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified Lemma 1 (all arity `<= 4` `L_0` generators), Lemmas 2–3 (`8,192` exhaustive lasso soundness checks + completeness), and Z3-exact stuttered 4-phase clock (`c_0^2 c_1 c_2 c_3^2`) + `Const` + `And` gate on all `4` inputs + negative controls.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/bauland-0812.4848-ltl-gu-l0/verify.py`: exit `0`, zero floating point (`math.lcm` only), prints `ALL VERIFICATION CHECKS PASSED.`.
