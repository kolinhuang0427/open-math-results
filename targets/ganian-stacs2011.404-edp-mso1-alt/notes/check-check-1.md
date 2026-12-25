# Gate 1 Independent Verification — `ganian-stacs2011.404-edp-mso1-alt`

**Verifier:** `check-1` (`gemini-flash-next`, independent Flash Gate 1 verifier)
**Verdict:** **PASS** (0 blocking defects; 1 minor scope/clarity note)
**Date:** 2026-12-25

## 1. Hygiene & Primary Source Check

- **Directory state:** `targets/ganian-stacs2011.404-edp-mso1-alt/` contains `TARGET.md` (45 lines), `PROOF.md` (159 lines), and `verify.py` (1,146 lines). No `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Only unrelated `ganian-1302.6043-l-interval-rec` in `targets/` and `INDEX.md`.
- **OA VoR downloaded & verified (`scratch/ganian11/paper.pdf`):** `LIPIcs.STACS.2011.404.pdf` (12 pp., 756,320 B, CC-BY-NC-ND, `doi:10.4230/LIPIcs.STACS.2011.404`).
- **Verbatim open problem checked (Section 4, Question 19, p. 414):**
  > *"Notice that the $\mathrm{MSO}_1$ formula $\pi_k$ constructed in the proof of Theorem 17 has quantifier alternation depth growing with $k$. Therefore the worst-case runtime estimate of Corollary 18 coming from [3] has a tower-exponential dependency on the parameter $k$. The question thus is whether an $\mathrm{MSO}_1$ description of the $k$ edge-disjoint paths problem is possible with fixed quantifier alternation depth. (An ad-hoc estimate of the Myhill–Nerode congruence classes of the problem suggests this might be true.)"*
- **Definitions matched (pp. 405, 412–414):** Simple graphs/digraphs (p. 405), Definition 15 (EDP), Definition 16 (`MSO_1`, vertex variables and vertex-set variables only, no edge-set quantification), Theorem 17, Corollary 18.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Degenerate cases:** `k = 0` gives `⊤` (depth 0). For `k ≥ 1`, free variable `s_1` is interpreted in `V(G)`, so `V ≠ ∅` and `2^V ≠ ∅` (making all prenex pulling rules sound). Equal/overlapping terminals (`s_i = t_i`, `s_i = s_j`, `s_i = t_j`, `t_i = t_j`) are handled correctly: for `s_i = t_i`, `P_i = (s_i)` has `E(P_i) = ∅`, `F_{i,b} = ∅`, and `ψ_reach`, `ψ_min`, `ψ_disj` hold vacuously.
- **Theorem 1 (Directed simple digraphs):**
  - Variable count: `k + C_dir + k C_dir = k + (k^2 - k + 1) + (k^3 - k^2 + k) = k^3 + k + 1` existential set variables (`E_i(x, y)` is quantifier-free; zero edge-set variables).
  - **Soundness (`⇒`):**
    - Step 1: Reachable set `R_i ⊆ X_i` from `s_i` in `D_i` must contain `t_i` by `ψ_reach`, giving a simple `s_i`–`t_i` path `P_i` in `D_i`.
    - Step 2: Any `w ∈ X_i \ V(P_i)` violates `ψ_min`; any forward chord `(v_r, v_q)` (`q ≥ r + 2`) yields a shortcut path avoiding `v_{r+1} ∈ X_i \ {s_i, t_i}`, violating `ψ_min`. Hence `V(P_i) = X_i` and `D_i` has no forward chords.
    - Step 3: For each `(v_a, v_{a+1}) ∈ E(P_i)`, prefix `W_i^* = {v_0, …, v_a}` has `s_i ∈ W_i^*, t_i ∉ W_i^*`, and no crossing arc `(v_r, v_q)` with `r ≤ a < a+1 ≤ q` can have `q ≥ r + 2` (Step 2), forcing `(r, q) = (a, a+1)`. Backward arcs and self-loops never cross `W_i^*`.
    - Step 4: `ψ_disj` rules out any shared arc `(u, v) ∈ E(P_i) ∩ E(P_j)`.
  - **Completeness (`⇐`):**
    - Total-length-minimal `k`-tuple `(P_1, …, P_k)` has each `P_i` simple and forces every forward chord `(v_{i,r}, v_{i,q}) ∈ E(G)` (`q ≥ r + 2`) to belong to `E(P_j)` for some `j ≠ i`, hence to `E(H)`.
    - Conflict graph `H^+` (common in-neighbor in `H`): `deg^-_H(v) ≤ k` and `deg^+_H(u) - 1 ≤ k - 1`, so `Δ(H^+) ≤ k(k - 1)`, properly colorable with `C_dir = k(k - 1) + 1` colors (`k = 1 ⇒ C_dir = 1`).
    - Witness `(X_i, C_b, F_{i,b})` includes all `E(P_i)` and excludes every forward chord `(u, w)` (since `{succ_i(u), w} ∈ E(H^+)` and `C_b` are disjoint).
    - `ψ_term`, `ψ_reach`, `ψ_min` (via prefix `W_i' = {v_{i,0}, …, v_{i,a-1}}`), and `ψ_disj` (any unique-cut arc of `D_i` separating `s_i` from `t_i` must lie on `P_i`) all hold.
  - **Prenex normal form:** Pushing `¬` inside `ψ_disj` and pulling across non-empty `V, 2^V` gives exact prefix `∃(sets) ∀(sets, verts) ∃(sets, verts) ∀(verts) ψ_QF` — full depth `4` (`Σ_4`), set-quantifier depth `3` (`Σ_3^{MSO}`), independent of `k`.
- **Theorem 2 (Undirected simple graphs):**
  - Variable count: `k + C_und + k C_und = k + (4k^2 - 2k + 1) + (4k^3 - 2k^2 + k) = 4k^3 + 2k^2 + 1` existential set variables (`C_und = 2k(2k - 1) + 1`).
  - **Soundness (`⇒`):** Reachability gives simple path `P_i` in `D_i^{und}`; `ψ_disj^{und}` guarantees pairwise disjoint `E(D_i^{und})`, hence pairwise edge-disjoint `P_i`.
  - **Completeness (`⇐`):** Total-length-minimal `(P_1, …, P_k)` forces any chord `{u, w} ∈ E(G) \ E(P_i)` with `u, w ∈ X_i` into `E(H)`; since `|E(P_i)| ≥ 2`, `u` has at least one `v ∈ N_{P_i}(u)` with `v ≠ w`, so `{v, w} ∈ E(H^+)` and `col(w) ≠ col(v)` for all `v ∈ N_{P_i}(u)`, forcing `E(D_i^{und}) = E(P_i)` identically. (Remark: even if self-loops `{u, u}` were present, for `i ≠ j` sharing `u`, `N_{P_i}(u)` and `N_{P_j}(u)` are disjoint and mutually adjacent in `H^+`, so `{col(v) : v ∈ N_{P_i}(u)} ∩ {col(v) : v ∈ N_{P_j}(u)} = ∅` and `ψ_disj^{und}` still holds.)
  - **Prenex normal form:** `∃(sets) ∀(sets, verts) ∃(verts) ψ_QF^{und}` — full depth `3` (`Σ_3`), set-quantifier depth `2` (`Σ_2^{MSO}`), independent of `k`.

## 3. Clean-Room & `verify.py` Audits

- **Independent zero-float clean-room verifier (`scratch/check_ganian11.py`):**
  - Written before reading `verify.py`. Checks greedy conflict-coloring degree bounds, exact `D_i` chord exclusion / `E(D_i^{und}) = E(P_i)`, all 4 (resp. 3) conjuncts over all `2^V` subsets on 4 adversarial directed + 40 random digraphs (`n=4..6, k=1..3`) and 4 adversarial undirected + 40 random graphs (`n=4..6, k=1..3`), plus bottleneck soundness rejection with backward arcs.
  - Output (`.venv/bin/python -B -W error -u .../scratch/check_ganian11.py`, **exit `0`**):
    ```
    CLEAN_ROOM_GANIAN11_ALL_OK dir=(30Y,10N) und=(29Y,11N)
    ```
- **Finder's `verify.py` audit:**
  - Read all 1,146 lines; genuine `MSO_1` AST builder, NNF + prenex converter, exact quantifier evaluator over `V` and `2^V`, exhaustive soundness on `n=3`, forced backward-arc collision test, prenex equivalence check for `k=1`.
  - AST audit: `IMPORTS: ['ast', 'builtins', 'collections.deque', 'itertools', 'random', 'time']`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`.
  - Execution (`.venv/bin/python -B -W error -u targets/ganian-stacs2011.404-edp-mso1-alt/verify.py`, **exit `0`**):
    ```
    AST_CLEAN lines=1146
    CHECK1_PRENEX_OK: dir=EAEA(4)/EAE(3) und=EAE(3)/EA(2) for k=1..4
    CHECK2_DIR_AST_OK: adv_yes=9 full_phi1_n2=16
    CHECK3_DIR_EXHAUSTIVE_SOUNDNESS_N3_OK: checked=410 accepted=278
    CHECK4_DIR_RAND_OK: yes=211 no=167
    CHECK5_UND_OK: adv_yes=4 rand_yes=167 rand_no=122
    CHECK6_PRENEX_EQUIV_OK: phi_d1_prenex=16 elapsed_ms=93
    ALL_CHECKS_PASSED
    ```
- **Minor non-blocking note:** `verify.py:163` (`pull_prenex`) assumes non-empty `V, 2^V` (valid for `k ≥ 1` with free `s_1`, matching `PROOF.md`). Note also the proof does not claim single-exponential `2^{O(k)} n` runtime (it settles Question 19's exact ask: constant quantifier alternation depth, leaving `O(k^3)` existential sets).

## 4. Residual for Gate 2 / Gate 3

- Independently verify no post-2011 paper citing `LIPIcs.STACS.2011.404` (including Ganian–Hliněný–Obdržálek journal/follow-up work, Fomin et al., Lampis, and Courcelle–Engelfriet *Graph Structure and Monadic Second-Order Logic*) already published a fixed-alternation `MSO_1` formula for `k` edge-disjoint paths.
