# check-2 Report: `bauland-0812.4848-pure-s-l0`

- **Verdict:** `PASS` (0 blocking defects, 0 minor defects)
- **Checked:** 2026-12-12T05:42Z by `check-2`
- **Primary sources:** `tools/.arxiv_cache/eprint/0812.4848/{prelim,pspace,concl}.tex` (non-strict `S`, Lemma 3.1(1) `PSPACE` upper bound), plus companion Report `#233` `targets/bauland-0812.4848-s-pspace/PROOF.md`.

## 1. Line-by-Line Proof Audit Summary
- **Lemma 1 (1-line vanishing identity):** **100% sound** (`u(r) = 0 ⇒ P_u(β)(r) = β(r) ⇒ L_{S, u}(X, Y)(r) = 0 ⇒ A(r) = 0`).
- **Soundness Steps 1–6 (`Ψ^S_x = W ⊕ P_u(W)`):** **100% sound** (`u(t) = 1`; `k' < t` with `W(k') = 1` and `u ≡ 1` on `(k', t]`; `u(k') = 1` by Lemma 1; `a^*` and `a = max(0, a^* - 1)`; `k ∈ [a^*, k']` with `A(k) = 1`; Corollary 1 on `[a, k]` with `p_pre` guard yields `t_start >= a + 1 >= a^*`, so `u ≡ 1` on `[t_start, k]`; all items 1–7 hold strictly on `[t_start, t_acc]`).
- **Completeness (`u ≡ 1^ω`, `z = 1_{t = k+1}`, `p_pre = 1_{t=2}`):** **100% sound** (`W(k) = 1`, `W(k+1) = 0`, `P_u(W)(k+1) = 1`, hence `Ψ^S_x(k+1) = 1`).
- **Read-Once `XOR` over arbitrary `[B] = L_0`:** **100% sound** (`O_B(poly(n))` size).
- **Disjoint bookkeeping:** claims the `12` remaining disjoint `S`-containing `L_0` cells (`42/60 → 54/60 = 90.0%` of `LMCS 2009`, superseding `#913` `ltl-fs-gs-l0`), transparently noting independent re-proof of the `4` `{G, U, S}` supersets in Report `#234`.

## 2. Independent Exact Verifier
- **Script:** `targets/bauland-0812.4848-pure-s-l0/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`z3`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/bauland-0812.4848-pure-s-l0/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified Lemma 1 (`Z3` UNSAT on `L=6`), Soundness Steps 1–4 (exhaustive on `L=5`, `4,240` hits + `Z3` UNSAT on `L=7`), arbitrary-tail completeness, and `Y^{pre}` `p_pre` cutoff with `u(a) = 0`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/bauland-0812.4848-pure-s-l0/verify.py`: exit `0`, zero floating point (AST-checked), prints `ALL CHECKS PASSED (ZERO FLOATS)!`.
