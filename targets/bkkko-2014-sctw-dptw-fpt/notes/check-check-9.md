# Independent Adversarial Check — `bkkko-2014-sctw-dptw-fpt` (`check-9`)

**Verdict: `PASS`** (with one minor non-blocking note on Lemma 2.2(3) tightness)

- Checker: `check-9` (Wave-4 Adversarial Mathematical & Code Verifier #3)
- Date (UTC): `2026-12-14`
- Scope: Standalone **Directed Spaghetti Treewidth FPT Conjecture** (`dspghtw(G) <= k`, Theorem 1 `W[1]`-hardness + Theorem 2 unconditional infinite Myhill–Nerode index for all fixed $k \ge 7$), matching `TARGET.md` verbatim (`arXiv:1404.3155v2` §7 L2209–2215) and `triage-4` `#2050` scope-split note (`sctw <= k` remains explicitly open).
- Method: Wrote and executed independent pure-int verifier `targets/bkkko-2014-sctw-dptw-fpt/notes/check-check-9.py` (AST pure: `0` floats, `0` complex, `0` `ast.Div`) strictly from `PROOF.md` alone BEFORE inspecting `verify.py`.

## 1. Adversarial Audit of Every Lemma & Edge Case

- **Lemma 2.2 (Forced Reversal Lemma):** Airtight. Helly property guarantees non-empty subtree $T'(B_t)$; (F1)–(F2) exclude $b_{S_t}, b_{M_{t-1}}, b_{M_t}$ from $T'(B_t)$ and from sharing any component of $T' - T'(B_t)$ (including degenerate coincidence cases $b_{M_{t-1}} = b_{M_t}$ and $b_{M_{t-1}} = b_{S_t}$). Median $q^*_t$ of $(q_1, q_2, q_3)$ forces $e_L, e_R$ both into or both out of $q^*_t$. *(Non-blocking observation: in fact $q_1 \neq q_2$ is even vacuously impossible because $x \in X_t^{\mathrm{in}} \subseteq B_t$ would have degree $3$ at $q^*_t$, whereas $q_1 = q_2 \neq q_3$ IS valid and verified in our split-$B_t$ tests!)*
- **Lemma 2.3 (Strict Linear Ordering of Reversal Nodes):** Airtight. (F3) ensures $T'(B_t) \cap T'(B_{t+1}) = \emptyset$, $q^*_{t+1} \in R_t$, $q^*_t \in L_{t+1}$, and hence $L_t \cup \{q^*_t\} \cup S^*_t \subseteq L_{t+1}$ and $R_{t+1} \cup \{q^*_{t+1}\} \cup S^*_{t+1} \subseteq R_t$.
- **Lemma 2.4 (Run Coordinate, $1$-Lipschitz, Strict Pinning):** Airtight. Even when vertices enter side branches $S^*_t$, $q^*_{t^*}$ separates $\{q^*_{t^*}\} \cup S^*_{t^*}$ from $R_{t^*}$ and $q^*_{t^*+1}$ separates $L_{t^*+1}$ from $\{q^*_{t^*+1}\} \cup S^*_{t^*+1} \cup R_{t^*+1}$, forcing $u \in B(q^*_{t^*}) \cap B(q^*_{t^*+1})$ unconditionally.
- **Theorem 1 ($\mathsf{W}[1]$-hardness reduction from `Multicolored Clique`):**
  - Inequalities (F1)–(F3), all YES bag bounds ($\le 43r$), padding sizes, connector padding $|D_t| \in \{0, 2r\} \ge 0$, end-clique capacities $|D_0| = |D_T| = 26r \ge r$, and NO bump collision ($38r + 3r + 3r = 44r > 43r$) hold for all $r \ge 2, N \ge 2$ (verified directly for $r = 2..60$).
  - Non-edge bump spacing $W = 8N \ge 16$, bulge spacing $\ge 6N + 2 \ge 14$, copy intervals $J_c = [P_c^{\min} - 1, P_c^{\max} + 2N - 1]$ strictly disjoint (gap $6N \ge 12$) and strictly inside $[4N - 1, T - 6N - 1] \subseteq [1, T - 1]$, so `a_i ± 1 ∈ A_i ∩ J_c` and `t_i^* ∈ [4N - 1, T - 8N] ⊆ [1, T - 1]`.
  - Both even and odd Pigeonhole deficits $x_i \in \{2v_i, 2v_i + 1\}$ satisfy $P \in \{t_i^*, t_i^* + 1\}$ and overflow $B(q^*_P)$ to $44r > 43r$.
  - Polynomial size $O(r^4 N^4) = O(|V(G_0)|^4)$ and linear parameter $k = 43r - 1$. Trivial $\mathcal{N} = \emptyset$ edge case cleanly outputs $(K_1, 1)$.
- **Theorem 2 (Infinite Myhill–Nerode Index for all fixed $k \ge 7$):**
  - Airtight for all $k \ge 7$ ($K = k + 1 \ge 8$, $x_{\mathrm{in}} = \lfloor(K-4)/2\rfloor \ge 2$, $y_{\mathrm{in}} = \lceil(K-4)/2\rceil \ge 2$, $|M_t| = K - 1$, $|B_t| = K - 2$, $|S_t| = |M_0| = |M_m| = K$).
  - Both $L = m$ (zero padding bags) and $L > m$ (padding bag size $\le \lfloor(K-4)/2\rfloor + 3 \le K - 1$), as well as $m = 1$ and odd/even $m \ge 2$, produce valid width-$k$ directed spaghetti tree decompositions.
  - Lower bound $L \ge m$ follows directly from Lemma 2.4 ($\tau(q_0)=0, \tau(q_L)=m$, 1-Lipschitz).
  - *Minor note:* `G_k^{(m)} ⊕ P_L` has treewidth $k$, so infinite Myhill–Nerode index on $2$-boundaried graphs rules out $\mathrm{MSO}_2$-definability and finite-state bottom-up automata over width-$k$ tree decompositions.

## 2. Independent Verification Results (`notes/check-check-9.py`)
Ran `.venv/bin/python -B -W error -u targets/bkkko-2014-sctw-dptw-fpt/notes/check-check-9.py` (exit `0`, AST `floats/complex=[]`, `ast.Div=[]`):
1. `check_inequalities_range`: all Theorem 1 & Theorem 2 inequalities verified for `r = 2..60`.
2. `test_theorem1_end_to_end`: `4` YES-instances (`r=2,N=2` full & anti-diag; `r=2,N=3` extremal shifts; `r=3,N=2`) with **full exact Pigeonhole `C_rep`**, exact clique coverage, directed-path verification, `max_bag == 43r`, and all `4` shift parity combinations `(x_i ∈ {2u, 2u+1}, x_j ∈ {2v, 2v+1})` overflowing `B(q^*_P)` to `44r > 43r` with `a_i ± 1 ∈ A_i ∩ J_c`.
3. `test_theorem1_stress_collisions`: adversarial YES-instances where two bulges simultaneously collide in `M_t` (`<= 43r - 2`) and normal `B_t` (`<= 42r - 2`), while bump `B_P <= 43r - 1`.
4. `test_theorem2_explicit`: **`144 / 144`** explicit decompositions (`k = 7..14`, `m = 1..6`, `L ∈ {m, m + 1, m + 3}`), all exact width `k`.
5. `test_lemma_2_2_to_2_4_split_bt_adversarial`: **`200 / 200`** randomized valid DV decompositions with split `T'(B_t)` (`single`, `chain_q3`, `chain3_q3` with `q_3 ≠ q_1 = q_2`) and random `S^*_t` side trees — verifying Lemmas 2.2(3), 2.3, and 2.4 directly.
6. `test_adversarial_sat_oracle`: exact `Cadical195` oracle checks on `K_4` (`K=4` SAT, `K=3` UNSAT) and symmetry-broken `K=5, T=1, L=1` (UNSAT across 5 bags).

## 3. `verify.py` Audit & Execution
- AST purity of `targets/bkkko-2014-sctw-dptw-fpt/verify.py`: `floats/complex=[]`, `ast.Div=[]` (clean).
- `.venv/bin/python -B -W error -u targets/bkkko-2014-sctw-dptw-fpt/verify.py`: exits `0`, printing all 4 `[PASS]` sections (`r=2..50` inequalities, `6/6` Theorem 1 YES-instances, `30/30` Theorem 2 cases, `m=3..7` Section 6 `sctw <= 3` Farber witnesses).
- Code inspection found `verify.py` accurately matches `PROOF.md` §§3–4 and §6. *(Non-blocking coverage note: `verify.py` uses `compact_reps=1,2` on `r=3` and `r=2,N=3`, whereas `check-check-9.py` checked full exact `C_rep` on all 4 instances including `r=2,N=3` and `r=3,N=2`.)*
