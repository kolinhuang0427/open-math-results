# Independent Blind Pro Audit Report (Round 1): `harary-cs0110049-symm-nphard`

- **Auditor:** `audit-2` (Pro, strictly blind R1 audit; `notes/` and prior board messages not read)
- **Round:** R1
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking issues, `2` minor non-blocking nits `N1`–`N2`)
- **Verification label:** `written proof, internally audited`
- **Audited Artifact SHA-256 Checksums:**
  - `TARGET.md`: `438c022c66af2b1dcac0fab31abb0fe9e368268649f250c0e298c87461c6b04e`
  - `PROOF.md`: `a4cc0006389513e90d144c17cbbd00a47890be312ae72899e1778de617fc34e1`
  - `verify.py`: `75bb190975d6b2c0032034e05b40f122dd8203cf1c362a3a660af3ff35e6554e`
  - Primary source `tools/.arxiv_cache/eprint/cs_0110049.src`: `07fb62b8d68d65370e656743e336631b6ad1256309a3edfec8ddf897ae17c1e3` (`dbai-tr-2001-42.tex`: `3ec658dea5896ecdd99e2e0a8ffd9a2260a0f91ed4837d95a82cc9fb7ed30929`)
- **Provided Verification Command Run Verbatim:**
  ```sh
  .venv/bin/python -B -W error -u targets/harary-cs0110049-symm-nphard/verify.py
  ```
  Exit code `0`, `stderr` empty, verbatim stdout:
  ```text
  Case 1 (SAT n=3,m=2): |V|=1640, |E|=1756, AUTO_sat=6, valid_tau=6 PASS
  Case 2 (Connected SAT n=6,m=9): |V|=8736, |E|=9168, AUTO_sat=6 PASS
  Case 3 (Connected UNSAT n=3,m=8): |V|=3176, |E|=3532, valid_tau=0 PASS
  Case 4 (Same-var-set distinct clauses n=3,m=2): |V|=1640, |E|=1756, valid_tau=6 PASS
  Case 5 (Preprocessed connected UNSAT n=6,m=15): |V|=11712, |E|=12384, valid_tau=0 PASS
  PASS
  ```

---

## 1. Primary-Source Fidelity & L15 Completeness (`arXiv:cs/0110049v1`)

Checked directly against `dbai-tr-2001-42.tex` extracted from `tools/.arxiv_cache/eprint/cs_0110049.src`:

1. **Verbatim open problem (`dbai-tr-2001-42.tex` L1037–1042, Section 5 `Complexity of \auto`):** Matches `TARGET.md` verbatim:
   > *"Is deciding membership in $\mathcal{C}_{\mathrm{sym}}$ NP-hard? A priori we can say only that $\mathcal{C}_{\mathrm{sym}}$ is in PSPACE. Of course, if the difference $\mathcal{C}_{\mathrm{sym}}\setminus\mathcal{C}_{\mathrm{auto}}$ is decidable in polynomial time, then NP-completeness of $\mathcal{C}_{\mathrm{sym}}$ would follow from Theorem \ref{thm:npcompl}."*
   (Note: `TARGET.md` and `PROOF.md` write `SYMM` / `AUTO` matching the source LaTeX macros `\symm` / `\auto`, which render as $\mathcal{C}_{\mathrm{sym}}$ / $\mathcal{C}_{\mathrm{auto}}$.)
2. **Exact definitions verified against Sections 2 & 3 (`dbai-tr-2001-42.tex` L350–430):**
   - Two-player alternating edge-coloring game on a finite simple undirected graph $G = (V, E)$, Player I (red) moving first, Player II (blue) second.
   - After round $i$, $A_i = \{a_1, \dots, a_i\}$ and $B_i = \{b_1, \dots, b_i\}$ are the edge-induced red and blue subgraphs (confirmed across all examples and proofs in Sections 3, 4, and 6).
   - Player II has a *symmetric strategy* on $G$ ($G \in \mathcal{C}_{\mathrm{sym}}$) iff irrespective of Player I's strategy, $A_i \cong B_i$ for every $i \le \lfloor |E(G)|/2 \rfloor$.
   - $G \in \mathcal{C}_{\mathrm{auto}} \subseteq \mathcal{C}_{\mathrm{sym}}$ iff $G$ has an involutory automorphism $\phi$ whose induced edge permutation $\phi'$ has no fixed edge.
3. **L15 Completeness:** Full affirmative settlement of Question 2 under polynomial-time many-one reductions ($\le_m^p$), even restricted to **connected** simple graphs of even size, and proving the stronger promise separation ($\Phi \in \text{3-SAT} \implies G_\Phi \in \mathrm{AUTO} \subseteq \mathrm{SYMM}$, $\Phi \notin \text{3-SAT} \implies G_\Phi \notin \mathrm{SYMM}$), which implies NP-hardness for every class $L$ with $\mathrm{AUTO} \subseteq L \subseteq \mathrm{SYMM}$.
   - Honest scope caveat: whether $\mathrm{SYMM} \in \mathrm{NP}$ vs. $\mathrm{PSPACE}$-complete (and the complexity of $\mathrm{SYMM} \setminus \mathrm{AUTO}$) remains open and is not claimed.

---

## 2. Line-by-Line Mathematical & Adversarial Audit

1. **Section 1 & Section 5 — Preprocessing, polynomial size, and connectedness:**
   - Standard 3-SAT preprocessing yields $n, m \ge 1$, exact 3-literal clauses on 3 pairwise distinct variables, pairwise distinct as unordered 3-element literal sets; trivial empty/tautological inputs map to fixed constant-size YES/NO graphs (e.g., $P_2 \in \mathrm{AUTO}$, $K_4 \notin \mathrm{SYMM}$).
   - Connectedness gadget (3 fresh variables $t, d_1, d_2$, 4 clauses forcing $t = 1$, plus $(t \vee d_1 \vee x_k)$ for $k \in [n]$) preserves all preprocessing invariants, equisatisfiability, and connects every variable component $K_{x_k}, K_{d_1}, K_{d_2}$ and all clause vertices into $K_t$.
2. **Section 2 — Construction & degree separation:**
   - Simple undirected graph (no loops or parallel edges; in $U_k$, $(a,b) \neq (1-a,1-b)$ gives two disjoint cross-$C_4$s; in $V_j$, the 3 literal indices are pairwise distinct).
   - Exact sizes verified: $|V(G_\Phi)| = 4\sum_{i=1}^{2n} d_i + 24n + 16m = O(n^2 + nm)$ and $|E(G_\Phi)| = 4\sum_{i=1}^{2n} d_i + 36n + 56m = O(n^2 + nm)$ (even!).
   - Exact degrees verified: $\deg_H(h_i) = \deg_H(\bar{h}_i) = 2$, $\deg_G(h_i) = \deg_G(\bar{h}_i) = 2d_i + 3$, $\deg_H(a_i^b) = \deg_H(\bar{a}_i^b) = 3 + 4\,\mathrm{occ}(\ell_i) \le 4m + 3 < d_1 < 2d_1 + 1$, $\deg_H(u_{k,ab}) = \deg_H(\bar{u}_{k,ab}) = \deg_H(v_{j,s}) = \deg_H(\bar{v}_{j,s}) = 4$. Hub intervals $[2d_i+1, 2d_i+3]$ are strictly pairwise disjoint (gap $8 - 2 = 6 > 0$) and strictly above all non-hub degrees.
3. **Section 3 — Completeness ($\Phi$ SAT $\implies G_\Phi \in \mathrm{AUTO}$):**
   - Verified $\sigma$ swaps unbarred $\leftrightarrow$ barred bijectively with $\sigma^2 = \mathrm{id}$, preserves all hub/leaf, literal, negation-cross, and clause-cross edges, and fixes zero edges ($\delta_k \in \{(0,1), (1,0)\} \implies \delta_k \neq (0,0), (1,1)$; $s_j \neq (0,0,0)$ since $\phi \models C_j$). Airtight.
4. **Section 4 — Soundness ($G_\Phi \in \mathrm{SYMM} \implies \Phi$ SAT):**
   - **Move budget:** $\frac{1}{2}|E(G_\Phi)| = R_{\mathrm{P1}} + 16n + 28m$, strictly exceeding both the normal branch ($R^* = R_{\mathrm{P1}} + 6n + 4m$, slack $10n + 24m \ge 34$) and the fallback branch ($\le R_{\mathrm{P1}} + 6n + 4$, slack $\ge 10n + 28m - 4 \ge 34$).
   - **Phase 1 (Odd-star forcing, $i = 2n, \dots, 1$):**
     - $t \le d_i$: if Player II colors a $(d_i+1)$-th leaf of $h_i$ blue while Player I has $r_0 \le d_i$ red leaves at $h_i$, then $\deg_B(h_i) \ge d_i + 1 \ge 11 > 1$, so $h_i$ must be the center (cannot be a leaf) of a star of degree $\ge d_i + 1 > r_0$; hence it would have to match a prior star $K_{1, 2d_{i'}+1}$ ($i' > i$), contradicting $\deg_G(h_i) = 2d_i + 3 < 2d_{i'}+1$.
     - Downward induction at round $\Delta + r$ ($r = 2d_i + 1 - t \ge d_i + 1$) pins every prior star $K_{1, 2d_{i'}+1}$ ($i' > i$) to $\bar{h}_{i'}$ (zero new blue edges added to prior hubs), leaving exactly one new star $K_{1, r}$ with zero leftover edges.
     - $t \ge 1$ forces center $w = h_i$ (as any blue leaf of $h_i$ has degree $1$ and $r \ge 11 > 1$) and odd $s = 2d_i + 1 - 2t \le \deg_H(h_i) = 2 \implies s = 1$ ($t = d_i, r = d_i + 1$). Player I immediately colors the remaining uncolored hub-to-literal edge $e$ at $h_i$ red, giving $A$ degree sequence $\{2d_{2n}+1, \dots, 2d_{i+1}+1, d_i+2\}$ (no vertex of degree $d_i+1$), while $h_i$ is locked at blue degree $d_i + 1$ with zero uncolored incident edges — impossible!
     - Thus $t = 0$, $r = 2d_i + 1$, uniquely forcing center $w = \bar{h}_i$, leaving all unbarred hub-to-literal, $U_k$, and $V_j$ edges completely uncolored. Airtight.
   - **Hub-Degree Conservation & Stage 2a:**
     - For all $r \ge R_{\mathrm{P1}}$, every isomorphism $\pi_r : A_r \xrightarrow{\sim} B_r$ uniquely maps $\pi_r(h_i) = \bar{h}_i$ (since $\deg_{A_r}(h_i), \deg_{B_r}(\bar{h}_i) \in [2d_i+1, 2d_i+3]$, $\deg_{B_r}(h_i) \le 2$, non-hub degrees $\le 4m+3 < d_1$), preserving $\deg_B(\bar{h}_i) = \deg_A(h_i)$. Since hubs form an independent set, Player I's hub/non-hub moves force hub/non-hub replies at matching $\bar{h}_i$. Stage 2a sets $\deg_A(h_i) = \deg_B(\bar{h}_i) = 2d_i + 2$ with zero edges colored in any $U_k$ or $V_j$. Airtight.
   - **Stage 2b (Negation gadgets $U_k$):**
     - Moves $(k,1)$ and $(k,2)$ force $b_1, b_2$ to be barred-barred edges at blue literal neighbors $\bar{a}_p^{a_k}, \bar{a}_q^{b_k}$ (neighbor-degree sum at $\bar{h}_p, \bar{h}_q$); isomorphism after Move $(k,2)$ uniquely pins $\pi(u_{k,00}) = \bar{u}_{k, a_k b_k}$ (no clause contains both $x_k$ and $\bar{x}_k$).
     - Move $(k,3) = \{u_{k,00}, \bar{u}_{k,00}\}$ leaves all hub degrees, all $\sum_{v \in N_B(\bar{h}_i)} \deg_B(v)$, and all completed gadget component edge counts unchanged and creates no $K_2$, uniquely forcing $b_3$ to be a cross edge at $\bar{u}_{k, a_k b_k}$.
     - **Fallback ($b_3 = \{\bar{u}_{k,11}, u_{k,00}\}$):** Forces $(a_k, b_k) = (1,1)$. Moves F1–F2 saturate $\bar{h}_p, \bar{h}_q$ (degree $2d_i + 3$), moves F3–F4 add barred-barred blue edges (never touching unbarred $u_{k,11}$, leaving F5 uncolored; note nit `N1` below on wording), and after F5 $= \{u_{k,11}, \bar{u}_{k,00}\}$, degree-$2$ constraints on $\bar{a}_p^0, \bar{a}_p^1, \bar{a}_q^0, \bar{a}_q^1$ force $\{\pi(u_{k,00}), \pi(u_{k,11})\} = \{\bar{u}_{k,11}, \bar{u}_{k,00}\}$, hence $\pi(\bar{u}_{k,00}) \in N_G(\bar{u}_{k,11}) \cap N_G(\bar{u}_{k,00}) = \{u_{k,00}, u_{k,11}\}$, colliding with red Move $(k,3)$ or F5. Airtight!
     - **Normal ($b_3 \neq \{\bar{u}_{k,11}, u_{k,00}\}$):** Move $(k,4) = \{u_{k,00}, \bar{u}_{k,11}\}$ forces $\deg_B(\bar{u}_{k, a_k b_k}) = 4$, accounting for all $4$ new blue edges inside $U_k$ (zero leakage) and forbidding $(a_k, b_k) \in \{(0,0), (1,1)\}$, hence $b_k = 1 - a_k$. Airtight!
   - **Stage 2c (Clause gadgets $V_j$):**
     - Moves $(j,1)$–$(j,3)$ produce barred-barred blue replies $b_1, b_2, b_3$ (leaving all unbarred/cross moves of $V_j$ uncolored). Even if Player II colored both $\{\bar{h}_i, \bar{a}_i^0\}$ and $\{\bar{h}_i, \bar{a}_i^1\}$ in Stage 2a, the unique neighbor of $h_i$ of degree $\ge 2$ in $A$ locks $\pi(a_i^0) = \bar{a}_i^{\tau(\ell_i)}$ persistently across all clauses. Pairwise distinctness of clauses as 3-literal sets uniquely pins $\pi(v_{j',000}) = \bar{v}_{j', s^*_{j'}}$ for all $j' \le j$, accounting for all $4n + 4(j-1) + 3$ non-hub blue edges (zero leakage into $\bigcup_{j'>j} V_{j'}$ and leaving $\{v_{j,000}, \bar{v}_{j,000}\}$ uncolored).
     - Move $(j,4) = \{v_{j,000}, \bar{v}_{j,000}\}$ forces the blue cross edge $\{\bar{v}_{j, s^*_j}, v_{j, s^*_j}\}$, accounting for all $4n + 4j$ non-hub blue edges and forcing $s^*_j \neq (0,0,0)$.
     - At round $R^* = R_{\mathrm{P1}} + 6n + 4m$, $\phi(x_k) := \tau(x_k)$ satisfies every clause of $\Phi$. Airtight!

---

## 3. Verifier Audit & Independent Clean-Room Verification

- **Provided `verify.py`:** Pure Python stdlib (`collections.deque`, `itertools.product`); verified via independent AST audit (`CLEANROOM_AST_OK`: zero floats, zero complex, zero `ast.Div`). Exit `0`, empty stderr across all 5 SAT/UNSAT/connected test suites.
- **Independent Clean-Room Verification (exact graph-isomorphism game-tree exploration, exit `0`):**
  1. **Exhaustive Stage 2b & Fallback game tree (`CLEANROOM_STAGE2B_EXHAUSTIVE_ISO_OK r1=12 m2_surv=4 fallback_killed=1 normal_surv=4`):** On a compact $n=3, m=1$ construction with Player II given maximum hub flexibility (both $\{\bar{h}_i, \bar{a}_i^0\}$ and $\{\bar{h}_i, \bar{a}_i^1\}$ blue at every barred hub), explored ALL legal blue replies preserving true edge-induced graph isomorphism $A_r \cong B_r$: Move $(1,1)$ leaves `12` replies; Move $(1,2)$ collapses to the exact `4` states $(a_1, b_1) \in \{0,1\}^2$; the Fallback trap F1–F5 kills **all** Player II branches (`0` survivors); the Normal branch leaves only $(a_1, b_1) \in \{(0,1), (1,0)\}$ (`4` paths = $2$ assignments $\times 2$ cross-edge orders).
  2. **Exhaustive Fallback with $s_i = 1$ (`CLEANROOM_FALLBACK_S1_OK counts=[1, 1, 10, 1, 0]`):** Verified F1–F5 kills Player II completely (`0` survivors) also when $\{\bar{h}_i, \bar{a}_i^0\}$ is initially uncolored.
  3. **Exhaustive Stage 2c on UNSAT vs. SAT clauses & shared-2-literal clauses:**
     - Single UNSAT clause: `CLEANROOM_STAGE2C_UNSAT_EXHAUSTIVE_ISO_OK branching_per_move=[5, 2, 1, 0]`.
     - Single SAT clause: `CLEANROOM_STAGE2C_SAT_EXHAUSTIVE_ISO_OK branching_per_move=[5, 2, 1, 1]`.
     - Two clauses sharing 2 literals (`(x1 v x2 v x3)` SAT, `(x1 v x2 v x4)` UNSAT, Player II given both hub-literal edges at all hubs): `CLEANROOM_SHARED_2LIT_CLAUSE_OK counts=[8, 3, 1, 0]`.

---

## 4. Non-Blocking Nits

- **`N1` (`PROOF.md` L129–130, Fallback Moves 3 & 4 parentheticals):** The parentheticals write *"not hitting $u_{k,11}$ or $\bar{u}_{k,00}$"*; in fact, the forced barred-barred replies $f_3 = \{\bar{a}_p^0, \bar{u}_{k,00}\}$ and $f_4 = \{\bar{a}_q^0, \bar{u}_{k,00}\}$ do hit the *vertex* $\bar{u}_{k,00}$, while neither hits the unbarred vertex $u_{k,11}$, which is why neither can color the *edges* $\{u_{k,11}, a_q^1\}$ (Move 4) or $\{u_{k,11}, \bar{u}_{k,00}\}$ (Move 5). All deductions remain completely valid.
- **`N2` (`PROOF.md` L123–124, Move `(k,3)` ordering):** Writes *"so $b_3$ cannot touch any hub or any $\bar{a}_i^b$"* before invoking completed-component edge counts and no isolated $K_2$; $\sum_{v \in N_B(\bar{h}_i)} \deg_B(v)$ directly excludes blue-hub-adjacent $\bar{a}_i^b$, while uncolored $\bar{a}_i^b$ are excluded by the immediately following component-edge-count and no-$K_2$ argument (and non-adjacency to $\bar{u}_{k, a_k b_k}$).

---

## 5. Verdict & Gate 3 Advisory

**PASS** (`written proof, internally audited`, `0` blocking issues, `2` minor non-blocking nits `N1`–`N2`). Complete, self-contained NP-hardness proof for `SYMM` ($\mathcal{C}_{\mathrm{sym}}$) settling Question 2 of `arXiv:cs/0110049v1` (even for connected even-size simple graphs, and for every $L$ with $\mathrm{AUTO} \subseteq L \subseteq \mathrm{SYMM}$). Route Gate 3 novelty check to a watcher disjoint from the Gate 2 watcher.
