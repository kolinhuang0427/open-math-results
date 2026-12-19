# Independent Verification Report (`check-5`) — `bodlaender-1991-fixed-k-coloring-game`

**Verdict:** **PASS**  
**Checker:** `check-5` (Flash, independent pure-integer adversarial verifier)  
**Target:** `targets/bodlaender-1991-fixed-k-coloring-game/` (35.0 yrs open — Bodlaender *WG 1990 / IJFCS 1991*; variable-$k$ settled by Costa–Pessoa–Sampaio–Soares *TCS* 824–825:36–45, 2020; fixed-$k$ confirmed open Sept. 29, 2026 in `arXiv:2609.37796v1` L147–148)  
**UTC Time:** `2026-12-14T09:39Z`  
**Methodology:** Read `TARGET.md` and `PROOF.md` first without opening `verify.py`; adversarially audited every move, interleaving case, 3-fold-union parity/first-mover coupling, Rule 1–6 priority, Master Invariant, extra Alice moves, $\chi = \omega = k$, and polynomial size bound; wrote and passed `notes/check-check-5.py` from scratch (pure `int`, AST zero `float`/`complex`/`ast.Div`, reusing zero code from `verify.py`); then AST-audited, inspected, and ran `verify.py`.

---

## 1. Statement, Scope & Citation Audit

- **Scope:** Proves the **uncolored** fixed-$k$ proper vertex coloring game (zero precolored vertices, restricted even to $\chi(G) = \omega(G) = k$) is $\mathsf{PSPACE}$-complete for **every fixed integer $k \ge 17$** (Theorem 1), via a general polynomial-time reduction from Maker-first $r$-uniform Maker-Breaker for all $k \ge 2r + 7$ (Theorem 2). Explicitly notes $k \in \{3, \dots, 16\}$ remains open.
- **External dependency:** Relies solely on peer-reviewed **F. O. Koepke**, *"Solving Maker-Breaker Games on 5-Uniform Hypergraphs is PSPACE-Complete"*, *EJC* **32**(4), `#P4.41` (Nov. 14, 2025, `doi:10.37236/13920`, **Corollary 10** — independently verified by `gate-3` `#1855`). Note `PROOF.md` L21 also cites Rahman–Watson (*Combinatorica* 2023) for $k \ge 19$ and Schaefer (*JCSS* 1978) for larger fixed $k$.
- **`PSPACE` membership:** Game depth $\le N$, branching $\le kN$, alternating DFS uses $O(N \log(kN))$ space. **No gaps.**

---

## 2. Adversarial Proof & Edge-Case Audit (`PROOF.md`)

- **Section 2 (Construction, size, $\chi = \omega = k$):**
  - $|V(G)| = 2 + 3n + 3 m_0 (3n + 2) k = O(n m_0)$, $|E(G)| = O(n m_0)$ for fixed $k$ ($M = 3n + 2$).
  - Explicit proper $k$-coloring verified: $p_{\mathrm{safe}} = k$, $V = k$, $s = 1$, $u_{e,m,1} = k$, $\ell'_{e,m,1} = 1$, remaining $k - 2$ clique vertices bijectively $\{2, \dots, k-1\}$ (valid since $r \ge 2, t \ge 7$).
  - $\omega(G) = k$: max clique containing $p_{\mathrm{safe}}$ has size $\max(2, 2r+1) < k$; containing $s$ has size $t+1 < k$; containing $x \in V$ has size $3 < k$. **No gaps.**
- **Section 3 (Direction 1: Maker wins $\mathcal{H} \implies$ Bob wins $G$):**
  - Checked Phase 1 Case 1a (Alice plays $s$ on Move 1 $\implies$ Bob starts Move 2 in untouched $\mathcal{H}_1$) and Case 1b (Alice plays $v_1 \neq s$ on Move 1 $\implies$ Bob plays $s = c_s \neq c_1$ on Move 2; Alice's Move 3 touches at most a second copy, so pigeonhole guarantees an untouched copy $\mathcal{H}_{i^*}$ on Bob's Move 4, with $c(p_{\mathrm{safe}}) \neq c_s$).
  - Checked Phase 2 pass-monotone Maker simulation: Alice coloring $\ell'/\ell'' = c_s$ records its unique $V$-neighbor $x$ as Breaker-claimed (so Bob never tries $x = c_s$, keeping $x = c_s$ permanently legal); dummy claims handled cleanly under pass-monotonicity (if $d \in B_{\mathrm{fake}}$ is later claimed in reality, it simply transfers to $B_{\mathrm{real}}$ as a new pass).
  - At completion of Maker's hyperedge $e^*$, Alice made $\le n - 1$ moves in Phase 2 (and $0$ in $\mathcal{H}_{i^*}$ in Phase 1), leaving at least one of the $M = 3n + 2 > n - 1$ cliques $K_{e^*, m^*}$ completely uncolored with only $k - 1$ available colors $\{1, \dots, k\} \setminus \{c_s\}$. **No gaps.**
- **Section 4.1 (Decoupled clique strategy $\Sigma_C$, Lemmas 1–3):**
  - **Lemma 1 (Rule 6 Master Invariant):** All three Rule 6 subcases ($D = \emptyset$, $|D| = 1$, $|D| \ge 2$) checked, including when $u_{\mathrm{rem}} = 0$ and $1 \notin U$ (so $1$ acts as an ordinary dangerous color in $R$ for $P_i$). Legal moves and $|F'| \ge |F| + 1 \ge 2$ (Alice) / $|F'| \ge |F| - 1 \ge 1$ (Bob) hold unconditionally. **No gaps.**
  - **Lemma 2 (Non-$1$ survival during Rules 1–5):** Base case (Entry 2 excluded since $1 \notin U$; Breaker constraint guarantees $\ge 1$ index $i^*$ with $x_{i^*}$ not colored $1$; Bob took $\le 1$ vertex of $P$, leaving $\mathrm{non1\_uncol} \neq \emptyset$) and inductive step ($N_{\mathrm{perm}} \ge 2 \implies$ after adversary increases/preserves and Bob drops by $\le 1$, still $\ge 1$; if Alice leaves $1 \notin U$ and $u_{\mathrm{rem}} \ge 1$, Rule 3 must have fired giving $N'_{\mathrm{perm}} \ge 2$). **No gaps.**
  - **Lemma 3 (Safe transition to Rule 6 for $r \ge 2, t \ge 7$):** Verified $B \le 1 + q + a_1 + a_k$ (end of Alice turn, incl. Entry 1a/1b/2 where Alice replies on $s$ leaving $B = 1, q = a_1 = a_k = 0$, AND extra Alice moves increasing $a_1 + a_k$ without increasing $B$!) and $B \le 2 + q + a_1 + a_k$ (start of Alice turn), giving $\mathrm{colored}(K_C) \le q + 5$ (Bob turn) and $\le q + 6$ (Alice turn). Hence $N_{\mathrm{rem}} \ge r + t - 6 \ge 3$ during Rules 1–5, Rule 1 prevents $u_{\mathrm{rem}} = 0$ while $k \notin U$, and $W = L_C \cup \bigcup_{j=1}^q P_{i_j}$ ($|W| = t + 2q$, all uncolored vertices free at Rule-6 entry) yields $|F| \ge q + t - 5 \ge 2$ (Bob turn, incl. transitions triggered by external moves on $V$!) and $|F| \ge q + t - 6 \ge 1$ (Alice turn). **No gaps.**
- **Section 4.2 (Global Alice strategy):**
  - Move 1 $p_{\mathrm{safe}} = k$ permanently protects color $k$ on all of $V$.
  - First move by Bob touching any $K_{e, m}$ immediately triggers coloring $s$ (into Entry 1a, 1b, or 2 on that clique and Entry 0 on all others), so Bob can never enter two cliques pre-$s$.
  - Independent Breaker strategies $\sigma$ on $\mathcal{H}_1, \mathcal{H}_2, \mathcal{H}_3$ tolerate arbitrary extra $k$-claims (from Rule 3 of any clique or step 5 free moves) by monotonicity; cross-clique Rule 3 moves on $x_i = k$ preserve the Breaker constraint on every other clique containing $x_i$. **No gaps.**

---

## 3. Independent Adversarial Check Script (`notes/check-check-5.py`)

Command:
```bash
.venv/bin/python -B -W error -u targets/bodlaender-1991-fixed-k-coloring-game/notes/check-check-5.py
```
- `[PASS] Check 0`: Self-AST purity audit (zero `float`, zero `complex`, zero `ast.Div`, zero `Fraction`/`Decimal`/`truediv`).
- `[PASS] Check 1`: Exhaustive **Lemma 1** on canonical Rule-6 states `N_rem = 1..5` (`202` Alice states, `99` Bob states, `0` failures).
- `[PASS] Check 2`: Exhaustive super-adversarial decoupled DFS (including **extra Alice moves whenever `V` is full** and adversary $x_i$ unconstrained against $P_i$, strictly stronger than `verify.py`!) across all 4 entries for **`K_11`** (`1,380` canonical states, `829` R6 checks) and **`K_12`** (`1,543` canonical states, `990` R6 checks), `0` failures.
- `[PASS] Check 3`: **`3,000/3,000`** targeted adversarial playouts at exact theorem parameters `(r=5, k=17)`, `(r=5, k=18)`, and `(r=6, k=19)` across all 4 entries (incl. `L_C`-rush, all-`1` variable rush, dangerous-color targeting, and extra Alice moves), `0` failures.
- `[PASS] Check 4`: Full end-to-end global `G(H, k)` (explicit `chi = omega = k` coloring + exact vertex-count check + free interleaving across all 3 copies and all cliques):
  - **Maker-win `K_3` (`r=2, k=11`):** **`400/400`** Bob wins (testing Case 1a, Case 1b, spoiling copy 1 on Move 3, `P_j = c_s` attacks).
  - **Breaker-win `2K_2` (`r=2, k=11`), `{012, 034}` (`r=3, k=13`), and `{01234, 01235}` (`r=5, k=17, |V|=2,060`):** **`40/40` + `40/40` + `15/15`** Alice complete legal $k$-colorings (`0` dead vertices, `0` improper edges!).

*(Note: Checks 0–3 passed in `~17s` in `task-284`; after fixing a 1-line `move_num == 2` index bug in the `K_3` test harness and trimming Breaker trial counts to `40+40+15`, Check 4 passed exit 0 in `task-344` [`~160s` due to pure-Python `uncol` list-comprehension overhead over `|V|=2,060`].)*

---

## 4. Author's `verify.py` Audit & Run

- Standalone AST audit: `verify.py AST clean: 0 float/complex/ast.Div`.
- Command: `.venv/bin/python -B -W error -u targets/bodlaender-1991-fixed-k-coloring-game/verify.py`
- Result (exit 0):
```
[PASS] Part 1 (Lemma 1 exhaustive, N_rem=2..7): bob_states=1078, alice_replies=24024
[PASS] Part 2 (Exhaustive decoupled K_11 [r=2, t=7], all 4 entries): states=1331, r6_checks=413
[PASS] Part 2 (Exhaustive decoupled K_12 [r=2, t=8], all 4 entries): states=1397, r6_checks=446
[PASS] Part 2 (Exhaustive decoupled K_13 [r=3, t=7], all 4 entries): states=21787, r6_checks=9455
[PASS] Part 3 (Adversarial stress K_17 [r=5, t=7], all 4 entries + extra Alice moves): 2000/2000 passed
[PASS] Part 3 (Adversarial stress K_18 [r=5, t=8], all 4 entries + extra Alice moves): 2000/2000 passed
[PASS] Part 3 (Adversarial stress K_19 [r=6, t=7], all 4 entries + extra Alice moves): 2000/2000 passed
[PASS] Part 4a (End-to-end Breaker-win G(H_B, 11), |V|=272, chi=omega=11): 250/250 Alice full legal wins
[PASS] Part 4b (End-to-end Maker-win G(H_M, 11), |V|=737, chi=omega=11): 250/250 Bob forced uncolorable K_11
ALL VERIFICATIONS PASSED (0 FAILURES)!
```
*(Minor non-blocking docstring nit: `verify.py` L9 says `N_rem = 2..8`, whereas L33 executes `range(2, 8)` = `N_rem = 2..7`, matching `PROOF.md` L205; L616 has a harmless tautological `v_start % 2 == 0` ternary.)*

Both our independent verification (`notes/check-check-5.py`) and the author's `verify.py` pass completely. Zero mathematical gaps found.
