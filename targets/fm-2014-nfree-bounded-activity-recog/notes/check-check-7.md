# Adversarial Verification Report (`check-7`) — `fm-2014-nfree-bounded-activity-recog`

- **Verdict:** **PASS**
- **Target:** `targets/fm-2014-nfree-bounded-activity-recog/` (`PROOF.md` + `verify.py`)
- **Timestamp (UTC):** `2026-12-14T18:28Z`
- **Checker:** `check-7`

## 1. Proof & Statement Review

- **Exact statement match:** `PROOF.md` quotes Felsner & Manneville (*Order* **32**(2):147–155, 2015, `arXiv:1311.1612v1` `n-free.tex` L629–636) verbatim and resolves the fixed-$k$ bounded-activity recognition problem affirmatively in deterministic linear time $O(|P| + |E(H(P))| + f(k)\,|P|)$ with constructive witness linear extension $L$ satisfying $\alpha(L) \le k$, plus Corollary 1 (unconditional $O(|E(H(P))| + f(k)n + n^{k+1})$ `#LE` computation) and Lemma 2 ($\mathrm{pw}(G_{\mathrm{int}}) \le \alpha(P)$, strictly separated by $R_\ell$). Unbounded-$k$ optimization is honestly noted as out of scope.
- **Lemma 1 (Canonical reduction & $O(|E|)$ lifting):** Parallel-edge cap $\min(m_{u,v}, 2)$ (sharp: `m=1 -> 1`, `m=2 -> 2`, `m=3,4 -> 2`), boundary-edge deletion/retention rules, $(\hat{0}, \hat{1})$ deletion, and isolated-vertex prefixing (`V_iso` for $k \ge 1$) all verified airtight. Checked interactions between simultaneous step 2 (parallel copies) and step 4 ($(\hat{0}, v)$ inserted after $\mathrm{rd}_{\widetilde{L}}(v)$) and step 5 ($(v, \hat{1})$ inserted before first out-edge of $v$): every newly inserted gap inherits an existing active set without violating precedence.
- **Lemma 2 (`pw(G_int) <= alpha(P)`) & $R_\ell$:** Exact width-$k$ bag construction $(B_0, B'_0, B_1, \dots, B'_{m-1}, B_m)$ with $|B'_{i-1}| \le |B_{i-1}| + 1 \le k+1$ (since $v^-_i \in V^* \implies v^-_i \in A_{i-1}(L)$), edge coverage, and vertex contiguity verified. `PROOF.md` L108 explicit bag sequence for $R_\ell$ covers all edges contiguously with size $\le 4$ ($\mathrm{pw}(R_1) = \mathrm{pw}(R_2) = 2$, $\mathrm{pw}(R_3) = \mathrm{pw}(R_4) = 3$).
- **Lemmas BK-1..BK-4:** Reflexivity/transitivity (fiber alignment of sizes $a_r + b_r - 1$), concatenation and $+c$ shift compatibility, `(R1)/(R2)` reduction equivalence, Nested-Extremes proof of $|t| \le 2k + 1$, and split dominance all verified clean.
- **3-milestone + `occ = 1` DP & witness reconstruction (§5):** Checked `en(v) < g <= ex(v)` `bag_act`, `force_fresh = force_occ = 1` boundary locking, `IntroduceEdge` Case 1 (slot compatibility for `en/rd/en_rd/ex`) and Case 2 (gap insertion duplicating `s_g[0]` without raising `bag_act`), `ForgetVertex` shift $+1$ on `[en(w)+1..ex(w)]` and gap merge across deleted `occ=1` slots (sub-gap count $(p+1)+(q+1) = |s_L| + |s_R|$ matches exact `C_L + [e_i] + C_R`). Checked `O(k^4 n)` summary-table pointer invariant (L237–241): no `(R1)/(R2)` interval straddles a surviving pointer.

## 2. Independent Pure-Integer Breaker (`notes/check-check-7.py`)

Written strictly from `PROOF.md` before inspecting `verify.py`. Self-verified AST-clean (`0` floats, `0` complex, `0` `ast.Div`).

- **Command:** `.venv/bin/python -B -W error -u targets/fm-2014-nfree-bounded-activity-recog/notes/check-check-7.py` -> **exit `0` (`PASS`)**
- **Results:**
  - **Check 1 (`BK-1..BK-4`):** Exact `|T_0..T_3| = [1, 6, 27, 112]`, `max_len = 2k + 1`, `300` random equivalence + split-dominance checks OK.
  - **Check 2 (Sharp parallel cap + 11 corner cases):** `par_1 -> 1`, `par_2 -> 2`, `par_3 -> 2`, `par_4 -> 2`; `empty`, `only_01`, `one_iso`, `two_iso_plus_01`, `diamond_m1`, `diamond_m2`, `disconn_int`, `disconn_int_par`, `double_extra_bnd`, `k3_internal_dag`, `k4_internal_dag` all pass exact Lemma 1, Lemma 2, DP (`k = alpha` with lifted witness verified on original $A(P)$, and `k = alpha - 1` rejected).
  - **Check 3 (Lemma 2 & $R_\ell$ separation `ell=1..4`):** `R_1` (`alpha=2`), `R_2` (`alpha=3`), `R_3` (`pw=3, alpha=4, DP(k=3)=NO` using valid `pw=3` layout `[2,3,4,6,5,7,8]`), `R_4` (`pw=3, alpha=5`).
  - **Check 4 (Adversarial fuzz vs brute force):** `99/99` Lemma 1+2 OK, `99/99` full DP + lifted witness OK (`alpha_hist=[(1, 47), (2, 49), (3, 3)]`, `0` FP, `0` FN).
  - **Check 5 (Lemma 1 lifting on heavy parallel+boundary DAGs):** `40/40` OK.

## 3. Candidate `verify.py` Audit & Run

- **Command:** `.venv/bin/python -B -W error -u targets/fm-2014-nfree-bounded-activity-recog/verify.py` -> **exit `0` (`PASS`)**
  - Typical sequences `|T_k| = {0:1, 1:6, 2:27, 3:112}`, `400` random equiv + forward/backward split dominance: `PASS`
  - Parallel-edge counterexample (`1, 2, 2`) + `40/40` Poset $\leftrightarrow A(P)$ & Lemma 1: `PASS`
  - `R_1..R_4` (`alpha = l+1`, `pw = 2, 2, 3, 3`, `DP(R_3, k=3) = NO`): `PASS`
  - `12/12` structured + `120/120` random DAGs (`{1:64, 2:53, 3:3}`, `0` FP, `0` FN, 100% lifted witnesses): `PASS`
- **AST purity:** `floats=0`, `complex=0`, `ast.Div=0`, imports=`['collections', 'itertools', 'random']`.
- **Minor non-blocking notes for blind Pro audit:**
  1. `PROOF.md` L33 says "the nonempty out-neighborhoods `N^+_H(x)` form a partition" (meaning the *distinct* nonempty out-neighborhoods, clear from the parenthetical).
  2. `PROOF.md` L241 summary-table merge across `e_i` should note sentinel `H_R` maps to `e_i` (split right after `e_i`) and `T_L` maps to the last arc of `C_L` (or `H_L` if empty) to keep $O(1)$ merges pointer-exact.
