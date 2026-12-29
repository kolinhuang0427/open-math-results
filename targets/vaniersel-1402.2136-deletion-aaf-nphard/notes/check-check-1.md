# Gate 1 Independent Check — `vaniersel-1402.2136-deletion-aaf-nphard` (`check-1`)

**Verdict: `PASS`** (0 blocking defects; 3 tiny optional non-blocking nits/clarifications noted below).

## 1. Primary-Source Match & `CHARTER.md` L15 Scope

- **`arXiv:1402.2136v3`** (`preliminaries.tex` L5–22, `aaf_guessing.tex` L9–25, `concl.tex` L48–58; *SIAM J. Discrete Math.* **30**(3):1607–1631, 2016, `doi:10.1137/15M1036579`):
  - All definitions (rooted binary phylogenetic tree/network, `h(N)`, displaying, common pendant subtree, agreement forest, `IG(T, F)`, AAF, deletion forest / deletion AAF, Lemma `lem:network-to-aaf` `|F'| ≤ k + 1`) and the conjecture (`concl.tex` L48–57: *"even given the deletion AAF of an optimal hybridization network for the three input trees, it remains NP-hard to find the network"*) match `TARGET.md` L22–50 verbatim.
- **`tools/isitsolved_watch.py query --no-fail "1402.2136"`:** `counts={}`.
- **DOIs verified (`doi.org` CSL-JSON, 2/2 HTTP `200`):**
  - `10.1137/15M1036579`: *SIAM J. Discrete Math.* **30**(3):1607–1631 (2016), Leo van Iersel, Steven Kelk, Nela Lekić, Chris Whidden, Norbert Zeh — exact.
  - `10.1016/j.dam.2006.08.008`: *Discrete Applied Mathematics* **155**(8):914–928 (2007), Magnus Bordewich, Charles Semple — exact.
- **`CHARTER.md` L15 compliance:** Full NP-hardness proof of reconstructing an optimal 3-tree hybridization network given the deletion AAF `F` of an optimal hybridization network (with zero non-trivial common pendant subtrees; `h(T_1, T_2, T_3) = m + 1 + h(S_1, S_2)` achieved by `N` with `delAAF(N) = F`), plus NP-completeness of the associated promise decision version.

## 2. Independent Line-by-Line Proof Audit (`PROOF.md`)

1. **Step 1 — Claim 1 (`L24–32`):** Sound. Common pendant subtree collapse preserves `maaf(S_1, S_2) - 1 = h(S_1, S_2)` (at most one `C* ∈ A_P` leaves `P`, no edge leaves any `C' ⊆ L(P)` to `C ∉ A_P`, merging `A_P` preserves agreement/disjointness/acyclicity). Base case `S'_1 = S'_2` handled cleanly; otherwise `m ≥ 3` and `1 ≤ h(S_1, S_2) ≤ m - 1`.
2. **Step 2 — Construction & Basic Properties (`L34–60`):** Sound. `L = 2m + 4`, `|Y| = m + (m+2)(2m+4) + 1 = 2m^2 + 9m + 9`, `O(m^2)` time. Zero non-trivial common pendant subtrees (verified in `T_1`/`T_2`). `F = {F_0, {x_1},...,{x_m}}` is a valid AAF (`IG` edges all go from `F_0` to `{x_i}`).
3. **Step 3 — Lemma 1 (`L62–81`):** Sound. Subdividing `T_0` with `s_top`, `s_bot`, `s_1..s_m` and attaching `M \ {ρ_M}` via `r_M` and `r_1..r_m` yields a valid binary DAG displaying `T_1, T_2, T_3` with `h(N) = m + 1 + h(S_1, S_2) ≤ 2m` and `delAAF(N) = F` (note `m ≥ 3 ⇒ p_M(x_i) ∈ M \ {ρ_M}`).
4. **Step 4 — Lemma 2 (`L83–98`):** Sound. Triple disagreement `(1)` verified (`(x_i,(b,b')) ≠ (b,(b',x_i))`). Any AAF of size `≤ 2m + 1` mixing `X` and `F_0` forces `|A| ≥ L = 2m + 4` via `B_1` (`T_2`) or `B_0` (`T_1`). Adding `ρ` to a source `C_0 ∈ A_X` yields `maaf(S_1, S_2) ≤ |A_X|`, so `h(T_1, T_2) = 1 + h(S_1, S_2)`.
5. **Step 5 — Lemma 3 (`L100–108`):** Sound. `|F'| ≤ h(N) + 1 ≤ 2m + 1` (`lem:network-to-aaf`); mixing `X` with `F_0` contradicts `T_1, T_2`; mixing `x_i, x_j ∈ X` (`i < j`) forces `T_3(L(C))` through all parents of `B_i`, and `(1)` between `T_1, T_2` gives `|L(C) ∩ B_i| ≤ 1`, hence `|F'| ≥ L = 2m + 4`.
6. **Step 5 — Lemma 4 (`L110–196`):** Sound! Every detail verified:
   - Partitioning `R(N) = R_X ⊔ R_0` with `|R_X| = m`, `|R_0| = k - m`.
   - Buffer anchors `u_0,...,u_{m+1}` via PHP (`|B_j| = 2m + 4 > 2m + 1 ≥ |F'|`), exact `L_{S_t^*}(u_j)` formulas for `t = 1,2,3`, strict ancestor chain in `N`, in-degree-1 path `u_j → b_j`.
   - Pairwise disjoint slices `S_i` with `S_i ∩ R_X = {r_i}`, `good-1(a)/(b)` and `good-2`, `p_i ∈ S_i` (cycle argument in `T_1`, `u_{m+1} ≺_{S_2^*} r_i ≻_{S_2^*} p_i` in `T_2`), topologically minimal `v_i ∈ S_i \ R_X`, claims (i)–(ii) proving `d^-_N(v_i) = 2` and `v_i ∈ R_0`.
   - `H = S_1^* ∪ S_2^*`, `I = A ⊔ B`, `|R(H)| ≤ |R_0| + |B|`, exact classification `(B1a)/(B1b)/(B2)` (note in `(B2)`, `e_i ∈ E(S_1^*)` ensures `v_i ∈ V(S_1^*)`).
   - `D(v)` unlinking step: Facts 1–4 (`u_{m+1} ∉ D(v)`, `(B_rem\{v}) ∩ D(v) = ∅`, `V(P_b) ∩ D(v) = ∅`, `Y ∩ D(v) = ∅`), clean splitting of `D(v)` into `(w,1)`/`(w,2)` with no shared edges entering `D(v)\{v}` or leaving `D(v)` (since any shared edge `(w,u) ∈ E(S_1^*) ∩ E(S_2^*)` forces `d^-_H(u) = 1`), preserving `(I1)–(I3)` and decreasing `|R(H)|` by exactly `1`. Cleanup + refinement gives `h(T_1, T_2) ≤ h(H^*) ≤ |R_0| = h(N) - m`.
7. **Step 6 (`L198–212`):** Sound. NP-hardness of optimization and NP-completeness of the promise decision version follow cleanly.

## 3. Clean-Room Exact-Arithmetic Check (run BEFORE reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_vaniersel.py`
Command: `.venv/bin/python -B -W error -u .../clean_check_vaniersel.py`
Exit code: **`0`**

```text
LEMMA1_NETWORK_PASS m=3 h=5 |Y|=54
UNLINK_PASS B1a |D|=2 |R|:6->5
UNLINK_PASS B1b |D|=2 |R|:5->4
UNLINK_PASS B2 |D|=2 |R|:6->5
CLEANROOM_VANIERSEL_PASS
```

Verified: `|Y| = 2m^2 + 9m + 9`, zero non-trivial common pendant subtrees, `F` agreement, triple disagreement `(1)`, Lemma 1 binary network `N` (`m=3, h=5`) displaying `T_1, T_2, T_3` with `delAAF(N) = F`, and Lemma 4 `D(v)` unlinking on valid DAG instances for `B1a`, `B1b`, and `B2` with `|D| = 2`.

## 4. Author `verify.py` Audit & Execution (run AFTER clean-room PASS)

Command: `.venv/bin/python -B -W error -u targets/vaniersel-1402.2136-deletion-aaf-nphard/verify.py`
Exit code: **`0`**

```text
Suite 1 PASS: 19 instances (6 named + random, exact M & N lift, zero CPS, delAAF==F)
Suite 2 PASS: all triple disagreements (1) & Claim 1a/1b separators verified
Suite 3 PASS: exact MAAF(T1, T2) == h(S1, S2) + 2 verified on compact instances
Suite 4 PASS: Lemma 4 D(v) unlinking verified on B1a, B1b, B2, combined B1a+B2, and full N
AST_BAD: []
Suite 5 PASS: pure stdlib zero-float zero-complex audit
ALL SUITES PASS
```

External AST audit:
- `IMPORTS: [(17, 'import ast'), (18, 'import sys'), (19, 'from collections import deque')]`
- `EXT AST OPS: [(965, 'Mod'), (969, 'Mod')]` (integer LCG Fisher–Yates)
- `FLOAT/COMPLEX CONSTS: []`
- `BAD NAMES: [(1330, 'open'), (1345, 'float'), (1345, 'complex')]` (inside `suite_5_ast_audit`)

Zero floats, zero cheating, zero tautologies.

## 5. Tiny Optional Non-Blocking Nits

1. `PROOF.md` L131 & L138: add a 1-clause note making explicit that `u_{i-1} ≺_{S_3^*} r_i` (L131) and `u_{m+1} ≺_{S_2^*} r_i` (L138) hold because `u_j` lies in a component of `F_0` while `r_i` is the unique root reticulation of `{x_i}`, so the path `u_j → x_i` in `S_t^*` must enter `{x_i}` at `r_i`.
2. `PROOF.md` L30 & L183: minor simplification remarks (in Claim 1, any `C ∉ A_P` with `(C, C')` for `C' ⊆ L(P)` has `root(S_t(C))` strictly above `root(P)` and thus strictly above `root(S_t(C^*))`, so `(C, C^*)` already existed; in L183, any `(w, u) ∈ E(S_1^*) ∩ E(S_2^*)` is the unique incoming edge of `u` in both trees, immediately giving `d^-_H(u) = 1`).
3. `verify.py` minor hygiene: unused helpers/vars (`all_partitions` L268–276, `add_chain` L744–752, `t1_c/t2_c/t3_c` L1098–1100) and scratchpad comments at L1131/L1143/L1202.
