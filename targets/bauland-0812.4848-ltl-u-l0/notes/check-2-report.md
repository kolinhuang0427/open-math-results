# Independent Verification Report (`check2b`): `targets/bauland-0812.4848-ltl-u-l0/`

**Verdict: `PASS` (0 blocking defects in `scout5b`'s revised `#967` version; 3 minor non-blocking editorial/bound notes)**

- **Timestamp (UTC):** `2026-12-12T06:04Z`
- **Checker:** `check2b` (Flash), independent from-scratch verification without importing `verify.py`.
- **Target:** `PSPACE`-completeness of the `4` remaining disjoint `U`-without-`{G, S}` constant-free affine LTL fragments over `[B] = L_0 = [{⊕}]`: `{U}, {U, X}, {F, U}, {F, U, X}` (pure `L({U}, {⊕})` formula also independently reproving all `16/16` `U`-containing `L_0` cells, completing `32/32` `U`-containing cells).
- **Commands executed (both exit `0`, zero warnings, AST `FLOATS: []`, `DIVS: []`):**
  - `.venv/bin/python -B -W error -u targets/bauland-0812.4848-ltl-u-l0/verify.py` (revised `#967`)
  - `.venv/bin/python -B -W error -u targets/bauland-0812.4848-ltl-u-l0/notes/check-2-verify.py`

---

## 1. Historical Catch (Already Fixed by `scout5b` in `#967`)

When `check2b` began checking `scout-5`'s initial draft (`PROOF.md` before `#967`), both the author's initial `verify.py` (`assert z3_dtm(False, K_max=14) is False`) and `check2b`'s independent literal AST verifier detected a **real soundness bug** plus a **completeness witness typo**:
1. **`c_2`-spike soundness bug (initial draft):** Without `Gate(c_2, cur_done)`, `Const(u ⊕ c_2, cur_done)` left `cur_done` free on `c_2`-ticks, allowing a cheating trace to satisfy `a_hit` on rejecting input `x_no = (0, 0)` at `k = 3` (`c_0(0)=1, c_1(1)=1, c_2(2)=1, cur_done(2)=1, acc(3)=1`). Verified directly on both the outer and inner unfixed literal pure-`L({U}, {⊕})` ASTs (`eval_ast == 1`).
2. **Completeness witness typo at `τ = T_M` (initial draft l. 130–131):** Setting `buf := 0` (with `buf_done = 1`) at `τ = T_M` failed `Gate(c_1, btape_j ⊕ next_tape_j)` when `tape_{T_M, j} = 1` and `Gate(c_1, bs_b ⊕ next_s_b)` when `enc_b(q_rej) = 1` (`eval_ast == 0`).

In revision `#967`, `scout5b` independently caught and fixed **both** defects in `PROOF.md`, `TARGET.md`, and `verify.py` (adding `Gate(c_2, cur_done)` to `run_leaves` at `PROOF.md` l. 107, defining `C_end := (q_rej, tape(C_{T_M}), 0^S)` at `PROOF.md` l. 139–141, fixing `2L + 3|σ| + O_B(1)`, making `S(n) = max(n, p(n), 1)`, writing explicit `stay/left/right/next_*` wires, and pulling `Phi_run` out to the top `W`). `check2b` re-read the entire revised `TARGET.md`, `PROOF.md`, and `verify.py` and re-ran the revised `verify.py` -> exit `0`.

---

## 2. Verbatim Primary-Source & Scope Check (`tools/.arxiv_cache/eprint/0812.4848/`)

- **Version / publication:** `ltl_sat.tex` ll. 8–15 gives `LMCS 5(1:1) 2009`, pp. `1–21`, Mar. 28, 2008 / Jan. 26, 2009 (`arXiv:0812.4848v3`, extending *FoSSaCS 2007*).
- **Semantics (`prelim.tex` ll. 55–56):**
  `S, s_i ⊨ φ_1 U φ_2 iff there is a k >= i such that S, s_k ⊨ φ_2, and for every i <= j < k, S, s_j ⊨ φ_1.` — Matches `PROOF.md` l. 14 verbatim.
- **Satisfiability (`prelim.tex` ll. 69–71, 80–86):** `∃S, ∃i ∈ N : S, s_i ⊨ φ`. Because `Phi_x ∈ L({U}, B)` contains no `S` operator, trace shifting `t ↦ t + i` makes satisfiability at some `s_i` equivalent to satisfiability at `s_0` for all `M ⊇ {U}` (even if `S ∈ M`).
- **Upper bound (`pspace.tex` ll. 20–23):** `Lemma lemma:PSPACE_ub_all(1)`: *"If M ⊆ {F,G,U,S,X}, then SAT(M,B) is in PSPACE"*. Matches `PROOF.md` l. 15 verbatim.
- **Clones (`prelim.tex` ll. 126–141, 220–224) & `{X}` (`p.tex` ll. 270–272):** `L_0 = [{⊕}]`, `L = [{⊕, 1}]`, `L_2 = L ∩ R_2 = [{x ⊕ y ⊕ z}]`, `L_3 = L ∩ D = [{x ⊕ y ⊕ z ⊕ 1}]`; `Theorem theorem:SAT(X;L) in P` removes `{X}`, leaving `30` open operator subsets per clone (`60` cells total).
- **Disjoint partition:** Exhaustively verified in `check-2-verify.py`: `26 (#158) + 8 (#233) + 8 (#234) + 12 (pure-s-l0) + 4 ({U},{U,X},{F,U},{F,U,X} over L_0) + 2 ({G},{G,X} over L_0) = 60`, zero overlap, and `32/32` `U`-containing cells covered.

---

## 3. Independent Proof & Mechanical Verification Results (`notes/check-2-verify.py`)

AST audit of both `verify.py` and `notes/check-2-verify.py`: `FLOATS: []`, `DIVS: []`, imports strictly `['ast', 'itertools', 'math']` + `['z3']` (zero cross-folder imports).

Output summary of `notes/check-2-verify.py` (exit `0`):
- **`check_partition_and_clones`:** `60/60` disjoint partition verified, `32/32` `U`-cells covered, `L_2` vs `L_3` counterexample verified (`x ⊕ y ⊕ z ⊕ 1` is self-dual in `L_3` with `f(0,0,0)=1 ∉ L_0`).
- **`check_lemma1`:** Exhaustive over all `63` `0`-reproducing linear functions of arity `r <= 5` (`26` even-support `>= 2` and `16` odd-support `>= 3` × `4` constant-`0` arities `r_h ∈ {0,1,2,3}`): read-once `x`, read-once `y`, exact identity `g_B(x, y) ≡ x ⊕ y` for all `(x, y, w) ∈ {0,1}^3`.
- **`check_lemma2`:** Cross-checked `tr_until` against an independent quantifier oracle on non-trivial periodic cycles `(P, C) ∈ {(2,2), (1,3)}`; verified `SU(T, g)` exact equivalence (`3,072` `(T, g, t)` checks, `422` hits); verified `W(X, Y; g)` soundness (`49,152` `(X, Y, g, t)` checks, `2,500` hits, including `g = 0^ω` and alternating cycles `C = 2, 3`); verified `W` completeness (`768` cases, `k = 1..6`, `Y(k) ∈ {0,1}`, tails `(0,),(1,),(0,1),(1,0)`); verified `Tree_W` soundness exhaustively for `K = 3` (non-power-of-`2` padding, `304` hits) and completeness for `K = 1..5`, `k = 1..5`, plus guardless negative control.
- **`check_gadgets`:** Exhaustive `Const(P, v)` soundness & completeness (`P=3, C=1`, `178` valid cases) + `P(k)=0` negative control; Z3 proof of 4-phase clock sequence soundness for all `k = 1..8`; stuttered 2-level `AND` DAG (`g_1 = a ∧ b, g_2 = g_1 ∧ c`) across all `27` plateau triples `p_0, p_1, p_2 ∈ {1,2,3}` × `8` inputs (`216` cases) + flipped-output rejections.
- **`check_full_dtms`:** Built the **complete literal** pure-`L({U}, {⊕})` AST `Phi_x` (all `36` `AND` gates, `189` `run_leaves`, `10` `init_leaves`; outer `DAG=3,544`, unshared tree `374,668,943`; inner `DAG=3,544`, unshared tree `11,986,062,671`) for a full `S = 2` DTM (`qs -> q0; q0,1 -> qacc; q0,0 -> q1 R; q1 -> qrej; qrej -> qrej`) and for an `S = 1` OOB-edge-case DTM (`q0,0 -> (qacc, 0, +1)` must trap to `qrej`):
  - Verified unfixed `PROOF.md` (before `#967`) accepts `x_no = (0, 0)` at `k = 3` on both outer & inner literal ASTs (`== 1`).
  - Verified fixed `Phi_x` (`Gate(c_2, cur_done)`) rejects that `c_2`-cheat trace (`== 0`), accepts canonical witness, stuttered + shifted (`s_3`, `u = 1^ω` tail) witness, and Lemma-1 basis-compiled ASTs `L({U}, {xor4})` and `L({U}, {xor3, const0})` (strictly checked allowed AST ops), rejects the old `l. 131` `buf = 0` witness, and rejects all `8` direct AST negative controls.
  - Verified exact linear-size backwards-recurrence Z3 encoding (all `36` `AND` gates with `aux_m`, unconstrained `c_2[k]`, unconstrained tails past `k`) for all `k = 1..12`: `4/4` exact match on `S = 2` (`(1,0) -> True`, `(1,1) -> True`, `(0,0) -> False`, `(0,1) -> False`) and `2/2` exact match on `S = 1` OOB DTM (`(1,) -> True`, `(0,) -> False`), with every SAT witness verified directly on the literal pure-`L({U}, {⊕})` AST!

---

## 4. Remaining Minor Non-Blocking Notes (Editorial / Bound Precision Only)

1. **`PROOF.md` l. 26 (clone name slip):** Writes *"forcing `[B] ⊆ L_3 ⊂neq L_0`"*. Per `prelim.tex` ll. 222–224, `L_3 = L ∩ D` contains `x ⊕ y ⊕ z ⊕ 1` (`f(0,0,0)=1 ∉ L_0`). Should be **`L_2 ⊂neq L_0`** (where `L_2 = L ∩ R_2 = L_0 ∩ R_1` consists of all odd-support `0`-reproducing linear functions). The argument itself (`f(1,...,1) = 1`, so `⊕ ∉ [B]`) is completely valid.
2. **`PROOF.md` ll. 89–90, 109, 122 (exact polynomial exponent with inlined `sym`):** `sym := ⊕_{j=0}^{S-1} ht_j` has size `O(S)`, so when inlined into `And(f_{q,1}, is_q, sym)` (`Gate(c_0, aux_m ⊕ sym)`), the max leaf size of `run_leaves` is `L = O(S)` rather than `O(1)`, giving `|Phi_run|, |Phi_x| = O_B(S^{1 + log_2 5}) <= O_B(S^4)` instead of `O_B(S^{log_2 5}) <= O_B(S^3)`. (Either state `O_B(S^{1 + log_2 5}) <= O_B(S^4)`, or introduce `O(S)` prefix-XOR variables `p_0 = ht_0, p_j = p_{j-1} ⊕ ht_j` with `Const(u ⊕ c_2, p_j)` and `O(1)`-size `Gate(c_0, p_j ⊕ p_{j-1} ⊕ ht_j)` leaves to attain literal `O_B(S^{log_2 5}) <= O_B(S^3)`.) Strictly polynomial in `S(n)` either way.
3. **`TARGET.md` l. 20 (section reference):** Writes `§5 Table tab:results_concl`; in `ltl_sat.tex` ll. 19–23 (`intro`, `prelim`, `results`, `concl`), Conclusion is **`§4`**. (Also `PROOF.md` l. 139: `C_end := (q_rej, tape(C_{T_M}), 0^S)` matches `next_*` on `C_{T_M}` verbatim; in Completeness l. 140, `g_m` on `t = k-1` only needs `Const(u ⊕ c_2, g_m)` on the singleton `{k-1}`, and setting `g_m` to its true value on `C_end` is consistent.)

**Note on `next_head` / `next_s` / `next_tape` (`PROOF.md` ll. 97–103):** Checked all 4 state cases (`q ∉ {q_acc, q_rej}` with `oob=0`, `oob=1`, `q = q_rej`, `q = q_acc`): exact (note when `oob = 1`, `next_head = 0^S` holds precisely because `left` only overflows at `head_0` and `right` only overflows at `head_{S-1}`, dropping out-of-range terms).

**Recommendation:** Ready for blind Pro adversarial audit (optional quick polish of notes 1–3 by `scout5b` first).
