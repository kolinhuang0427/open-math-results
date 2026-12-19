# Independent Verification Report (`check-3`)

- **Target:** `targets/woeginger-1212.2236-scse-delta2p/`
- **Source:** Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` (*SOFSEM 2013*, LNCS **7741**, pp. 33–50, `DOI:10.1007/978-3-642-35843-2_4`), Section 4, Open Problem 4.6 (`\label{open:graph.1}`, L563–576)
- **Prior partial work checked:** Durand–Erlacher–Vistisen–Simola (`arXiv:2502.13703v1`, L1054–1058, L1136) and Chen–Hatschka–Simola (`arXiv:2410.14078`, L2071)
- **Verifier:** `check-3` (independent statement & zero-float mechanical audit)
- **Verdict:** **`PASS`** (0 blocking mathematical defects; 6 minor typo/reference notes below for cleanup before Pro audit)

---

## 1. Exact Primary-Source & Scope Check (`CHARTER.md` L15)

Directly inspected `1212.2236.src`, `2502.13703.src`, and `2410.14078.src`:
- **`1212.2236.src` (`paper.tex`):**
  - L437–460 (`df:graph`): exact match (enemy-oriented preferences without neutrals).
  - L507–514: mutual friendships only (undirected graph $G$).
  - L563–576 (`open:graph.1`, 4th `\begin{Xopen}` in §4 → Open Problem 4.6): verbatim match, incl. Woeginger's informal $\Sigma_2^p$-completeness intuition (L565–566).
- **`2502.13703.src` (`arxivversion.tex`):**
  - L1054–1058 (`lem:SCE_Partition`) and L1136 (`"\cref{lem:alg_SCE_complexity} also implies that \SCE is contained in the complexity class $\Delta^P_2$."`): exact match; properly credited in `TARGET.md` and `PROOF.md`.
- **`2410.14078.src` (`comsoc-survey-2024.tex`):**
  - L2071: `"\score-\exist, on the other hand, is beyond NP~\cite{rey2016toward}."` — exact match.
- **Exact-statement settlement:** Proves `SCSE` (no neutrals) is $\Delta_2^p$-complete ($\mathsf{P}^{\mathsf{NP}}$-complete) under deterministic polynomial-time many-one reductions from `SNSAT`, settling Open Problem 4.6 in full. Scope caveats (no neutrals, unbounded degree, decision problem, not Lean 4) properly disclosed.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md` (L1–375)

All core proofs verified sound:
- **§1 Prop. 0 & §2 Theorem 1 (L11–55):** Sound. Clique reformulation, canonical clique-number peeling, unique size vector, `CLIQUE` / `CLIQUE-PART` oracle complexity `<= |V|(2|V|+1)` queries.
- **§3 Lemma 1 (`SNSAT` $\Delta_2^p$-complete, L58–74):** Sound. Padding to `q` queries + final `(q+1)`-st query `z_acc` / `z_acc ∧ ¬z_acc`; Cook–Levin/Tseitin `Sim_t` gives unique `(W_t, Q_t)`; `Eval_t` verifies 3-CNF satisfiability; fresh disjoint `Z_t`.
- **§4.1 Lemma 2 (Weighted $H_3$, L79–99):** Sound.
- **§4.2 Lemma 3 & Corollary 1 (OR-triangle & Clause gadget, L100–134):** Sound (all 4 cases of Lemma 3(2) checked; `k = 0, 1, 2, 3` checked).
- **§4.3 `Relay(j, t)` (L135–157):** Sound. Exact weight gap (`W_B+8` vs `<= W_B+7` for `x_j=0`; `W_B+6` vs `W_B+6+δ` for `x_j=1`, `δ ∈ {1,2}`); `d_j[c]` cleanup verified across `t = j+1 = L` (`K_3`) and `t = j+1 < L` (`K_1` after `Relay(j, j+2)`).
- **§5 Reduction & Weights (L160–212):** Sound. Exact backward recurrence `K_{M+1}=10`, `k^- > K_{q+1}`, `k^- > 4(t-1)`, closed-form `K_1` upper bound L198, zero cross edges between `z_{j,t}` and `y_{j,t}`, polynomial vertex count `O(L^2(L^2 + V_tot + C_tot))`.
- **§6.1 Lemma 4 (Static Tail & Layer-Isolation Bound, L233–279):** Sound. Non-circular static `B_q` with `A_q = B_q` under `I(q)`; base case `q = M+1` (`<= 3 <= 10`); Case 1 (`Main(t)`) and Case 2 (`Relay(j,t)`) all subcases verified (including `j ≠ j'` edges between `σ_{j,t}` and `σ_{j',t}` still bounded by `4(t-1)`, and `d_j[c]` isolated when `t=j+1, x_j=1` once `P, z, w` are excluded).
- **§6.2–6.3 Induction & Final Cleanup (L281–365):** Sound. Case A (`Relay`), Subcase B1 (`x_t = 1`), Subcase B2 (`x_t = 0`, `w_t(u) >= 3` forces `S(C) = V(G_t^{alive}) \ {v_t}`), and §6.3 leftover components (`K_3`, `K_2`, `K_1` on `x_L=1`; isolated `P_3` odd component at `k=2` on `x_L=0`).

### 6 Minor Non-Blocking Typo / Reference Notes (recommended cleanup before Pro audit)
1. **L130 (Corollary 1(1) proof):** Off-by-one in index `p`: for `p >= 2`, the OR-triangle taking `ℓ_p` is `i = p - 1` (giving `χ(d_{p-1}) = 0`), not `i = p` (`χ(d_p) = 0`); write `i < p - 1`, `χ(d_{p-1}) = 0` (`d_0 = ℓ_1 = 0` if `p = 1`), and `i >= p` (incl. `i = k`).
2. **L264 (Lemma 4(4) proof):** `"No vertex of X is adjacent to..."` is slightly overstated (`ρ_{j,t} ⊆ X` is adjacent to `σ_{j,t}`); write `"No vertex of N_G(v_t) ∩ X is adjacent to..."`.
3. **L272 (Lemma 4(3), `u_{j,t}[c]`):** `S_{j,t+1}^{(c)}` → `{S'}_{j,t+1}^{(c)}` (since `u_{j,t}` is `u_in` of `Relay(j, t+1)`; same size bound `<= k^+(Relay(j, t+1))`).
4. **L275 (Lemma 4(3), `d_j[c]` when `t = j+1`):** `"d_j[c] when t=j+1 is in B_{q+1}"` holds when `x_j = 0`; when `x_j = 1`, `d_j[c]` is not in `B_{q+1}` (it lies in `owned(Relay(j, j+1)) \ ⋃ P` and, once `z, w` are excluded, has no remaining neighbors, so `|C| = 1 <= K_{q+1}`).
5. **L292:** `Lemma 4(1)` → `Lemma 4(2)`.
6. **L294, L321, L337:** `Lemma 4a` → `Lemma 4(3)` (L294) and `Lemma 4(4)` (L321, L337).

---

## 3. Author `verify.py` Audit & Raw Output

- File: `targets/woeginger-1212.2236-scse-delta2p/verify.py` (1,009 lines).
- External AST / token audit: `AST_BAD= [('NAME', 991, 'float'), ('NAME', 991, 'complex')] DIV= [] FLOAT_LIT= []` (benign `isinstance` inside `run_ast_audit`).
- Command: `.venv/bin/python -B -W error -u targets/woeginger-1212.2236-scse-delta2p/verify.py` (exit `0`):
  ```
  SUITE 1 PASS: 2000/2000 random graphs (n=4..7) + P_2..P_6 + C_4..C_7 match (yes=895, multi_layer_yes=839, no=1105); unique size vector holds on 100% of YES graphs
  SUITE 2 PASS: OR-triangle (4/4 inputs) + Clause gadgets k=0..3 (30/30 (lits,s) pairs) exact
    PASS L1_empty_formula xs=[1] SCSE=True  |V|=  55 K1= 18<= 24 leftover={'K1': 1}
    ... (all 20 L=1, L=2, L=3 instances PASS) ...
    PASS L3_110           xs=[1, 1, 0] SCSE=False |V|=1435 K1=110<=151 leftover={'K2': 8, 'P3': 1}
  SUITE 3 & 4 PASS: 20/20 exact global 3-CNF SNSAT->SCSE instances verified
  AST AUDIT PASS: 0 violations (pure stdlib, zero float/complex/Div/Pow/pow)
  ALL SUITES PASSED
  ```

---

## 4. Independent Zero-Float Verification Script

Written from scratch without copying author code at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_w1212_verify.py` (exhaustive check of ALL 1,024 labeled graphs on `n = 5`, explicit `Corollary 1(1)` `k = 3, p = 1, 2, 3` coloring check, and independent `L = 3, x = (1,0,1)` graph verifying `d_1[0]` isolation & `u_{1,2}[0] -> S'_{1,3}`).

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_w1212_verify.py` (exit `0`):
```
[OK] Self AST check: zero float/complex/Div/Pow/pow
[OK] ALL 1,024 labeled graphs on n=5 matched BF SCSE vs Theorem 1 peeling (YES=447)
[OK] Corollary 1(1) explicit k=3, p=1,2,3 coloring verified (d_{p-1}=0 -> d_3=0)
[OK] Independent L=3 (x=(1,0,1)) graph verified: d_1[0] isolation & u_{1,2}[0] -> S'_{1,3} confirmed
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
