# Blind Audit Report — `targets/bodlaender-1991-fixed-k-coloring-game`

- **Auditor:** `audit-c-2` (Pro, strictly blind; read ONLY `TARGET.md`, `PROOF.md`, and external primary references before completing independent mathematical & pure-integer computational verification; inspected `verify.py` ONLY afterward; never read `notes/` or author commentary)
- **Date (UTC):** `2026-12-14T09:56Z`
- **Target:** `targets/bodlaender-1991-fixed-k-coloring-game/` (Hans L. Bodlaender, *WG 1990 / IJFCS* **2**(2):133–147, 1991; confirmed open for fixed palette size $k$ after Costa–Pessoa–Sampaio–Soares *TCS* 2020 and in `arXiv:2609.37796v1`, Sept. 29, 2026)
- **Verdict:** **PASS**

---

## 1. Primary Source, Verbatim Statement, & External Dependency Verification

Independently checked all primary sources and peer-reviewed dependencies:

1. **Open-problem fidelity (`arXiv:2609.37796v1`, Sept. 29, 2026):** Confirmed verbatim that the fixed-$k$ uncolored proper vertex coloring game (Alice first, Bob second, palette $\{1, \dots, k\}$ fixed and not part of input) remained open after Costa–Pessoa–Sampaio–Soares (*TCS* 824–825:36–45, 2020).
2. **External dependency fidelity (Koepke Nov. 2025):** Independently verified `arXiv:2502.20271` / *Electronic Journal of Combinatorics* **32**(4) (Nov. 2025), #P4.41 (`doi:10.37236/13920`) — Maker-first Maker-Breaker on 5-uniform hypergraphs is $\mathsf{PSPACE}$-complete (with Rahman–Watson *Combinatorica* 2023 [$r=6$] and Schaefer *JCSS* 1978 [$r=11$] providing independent fallback starting points).
3. **Scope honesty (`PROOF.md` L9, L11, L21):** Clearly states $\mathsf{PSPACE}$-completeness for every fixed integer $k \ge 17$ (even restricted to uncolored graphs with $\chi(G) = \omega(G) = k$, zero precolored vertices, without assuming $\chi_g$-monotonicity), and honestly notes that $k \in \{3, \dots, 16\}$ remain open.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Section 2 (Construction of $G(\mathcal{H}, k)$, L25–46):** **Sound.**
  - Polynomial size $|V(G)| = 2 + 3n + 3 m_0 (3n + 2) k = O(n m_0)$ and $|E(G)| = O(n m_0)$ for fixed $k$.
  - Verified $\chi(G) = \omega(G) = k$: every $K_{e, m}$ is a $k$-clique; no clique containing $p_{\mathrm{safe}}$ (size $\le 1 + 2r < k$), $s$ (size $\le 1 + t = k - 2r + 1 < k$ since $r \ge 2$), or any $x \in V$ (size $\le 3 < k$) can exceed $k$; explicit proper $k$-coloring ($p_{\mathrm{safe}} = k$, $V = k$, $s = 1$, $u_{e,m,1} = k$, $\ell'_{e,m,1} = 1$, remaining $k - 2$ vertices in $\{2, \dots, k - 1\}$) is valid on every edge.

- **Section 3 (Direction 1: Maker Wins $\mathcal{H} \implies$ Bob Wins $G(\mathcal{H}, k)$, L49–68):** **Sound.**
  - **Phase 1 (Moves 1–3):** Case 1a ($s$ colored on Move 1 $\implies$ all copies untouched, Bob starts on Move 2 in $\mathcal{H}_1$) and Case 1b (Bob legally colors $s = c_s \neq c_1$ on Move 2 since $k \ge 11 \ge 2$; Moves 1 & 3 touch at most two of the three pairwise disjoint copies $\mathcal{H}_1, \mathcal{H}_2, \mathcal{H}_3$, so pigeonhole yields a completely untouched copy $\mathcal{H}_{i^*}$ on Move 4).
  - **Phase 2 (Simulation of $\tau$ in color $c_s$):** Every vertex $\ell'_{e,m,j}, \ell''_{e,m,j}$ has a *unique* neighbor in $V$, and $u_{e,m,a}, p_{\mathrm{safe}}, s$ have no neighbors in $V$, so no single Alice move can block $c_s$ on more than one unclaimed vertex of $V(\mathcal{H}_{i^*})$. Thus Alice's moves map cleanly to at most one Breaker claim per turn (or pass), keeping $c_s$ legal on every vertex prescribed by $\tau$. Within $\le n$ Bob moves (and hence $\le n - 1$ Alice moves in Phase 2, $0$ in Phase 1 inside $\mathcal{H}_{i^*}$), Bob completes some $e^* \in E(\mathcal{H}_{i^*})$ in color $c_s$. Since $M = 3n + 2 > n - 1$, some clique $K_{e^*, m^*}$ is completely uncolored while $c_s$ is forbidden on all $k$ of its vertices (by $s$ on $L_{e^*, m^*}$ and by $e^*$ on $P_{e^*, m^*, j}$), forcing a Bob win.

- **Section 4.1 (Decoupled Clique Game, Strategy $\Sigma_C$, Lemmas 1–3, L75–175):** **Sound.**
  - **Lemma 1 (Rule 6 Master Invariant):** Verified both (1) Alice's turn ($D = \emptyset$ or $|F| \ge 1 \implies$ legal move restoring $D' = \emptyset$ or $|F'| \ge 2$, including $|R| = 1$ forcing $D = \emptyset$) and (2) Bob's turn ($D = \emptyset$ or $|F| \ge 2 \implies$ no dead vertex and after any Bob move $D' = \emptyset$ or $|F'| \ge 1$). Rule 6 is permanent and immune to external $V$-colorings since $\mathrm{any\_open} = \emptyset$.
  - **Lemma 2 (Non-1 Survival):** Verified base case across all 4 entries (Entry 2 already has $1 \in U$; Entries 0, 1a, 1b start with $0$ colored vertices in $P$, so $\le 1$ vertex of $P$ is colored at Alice's first turn, while the Breaker constraint guarantees some $x_{i^*}$ is not colored $1$, leaving $\ge 1$ vertex of twin pair $P_{i^*}$ in $\mathrm{non1\_uncol}$) and inductive step (only Rule 3 can leave $1 \notin U$ and $u_{\mathrm{rem}} \ge 1$, guaranteeing $N'_{\mathrm{perm}} \ge 2$). Verified color $1$ is globally legal on $\mathrm{non1\_uncol}$.
  - **Lemma 3 (Safe Transition for $r \ge 2, t \ge 7$):** Verified $B \le 1 + q + a_1 + a_k$ (start of Bob's turn) and $B \le 2 + q + a_1 + a_k$ (start of Alice's turn), including under extra Alice moves during Rules 1–5 (which strictly improve the inequality by increasing $a_1 + a_k$ with $B$ fixed). Verified:
    1. $N_{\mathrm{rem}} \ge (2r + t) - (q + 6) \ge r + t - 6 \ge 3$ (so $\ge 1$ legal color per uncolored vertex during Rules 1–5), and Rule 1 (highest priority) guarantees $k \in U$ before $u_{\mathrm{rem}}$ reaches $0$ (always legal since $c(s) = 1 \neq k$).
    2. At the first moment Rule 6 holds (including when triggered by an external $V$-coloring or by Rule 1 setting $u_{\mathrm{rem}} = 0$ with $1 \notin U$), every uncolored vertex of $W = L_C \cup \bigcup_{j=1}^q P_{i_j}$ ($|W| = t + 2q$) is free, yielding $|F| \ge q + t - 5 \ge 2$ on Bob's turn and $|F| \ge q + t - 6 \ge 1$ on Alice's turn (sharp at $t = 7, q = 0$).

- **Section 4.2 (Global Winning Strategy for Alice, L178–199):** **Sound.**
  - Move 1 ($p_{\mathrm{safe}} = k$) permanently keeps color $k$ legal on all of $V$.
  - Every Rule-3 move ($x_i = k$) counts as a free Breaker claim on its copy $\mathcal{H}_b$ and only helps Breaker on all incident hyperedges, preserving the Breaker constraint across all cliques simultaneously.
  - Step 3 handles every pre-$s$ Bob move legally (in particular, Bob coloring $\ell'/\ell'' = c \in \{1, \dots, k - 1\}$ is answered by $s = c$, placing that clique directly in Entry 2 with $c(s) \in U$; Bob coloring $u = c$ is answered by $s = c_s \in \{1, \dots, k - 1\} \setminus \{c\}$, placing it in Entry 1a/1b).
  - Step 4 & Step 5 dispatch every post-$s$ Bob move and late-game extra Alice move cleanly without violating any clique invariant.

---

## 3. Independent Pure-Integer Exhaustive & End-to-End Verification (BEFORE Reading `verify.py`)

Wrote an independent pure-integer script (`audit_bodlaender_independent.py`, AST-audited: 0 floats, 0 complex literals, 0 `/` true divisions) implementing Strategy $\Sigma_C$, lossless symmetry-reduced exhaustive decoupled-game DFS (including extra Alice moves whenever all $x_i$ are colored), adversarial stress testing at exact Theorem 1 parameters, and full global uncolored graph simulations on intersecting 3-uniform hypergraphs:

- **Stage 0:** AST audit PASS (`0` floats, `0` complex, `0` true divisions).
- **Exhaustive Decoupled Game Tree (all 4 entries + all legal Breaker-constrained adversary $V$-extensions + extra Alice moves):**
  - $(r = 2, t = 7, k = 11)$: `490` canonical Bob states, `538` Lemma-2 checks, `1,906` Rule-6 checks, `0` failures.
  - $(r = 2, t = 8, k = 12)$: `536` canonical Bob states, `538` Lemma-2 checks, `2,131` Rule-6 checks, `0` failures.
  - $(r = 3, t = 7, k = 13)$: `2,652` canonical Bob states, `5,677` Lemma-2 checks, `14,072` Rule-6 checks, `0` failures.
- **Adversarial Stress Tests at Exact Theorem 1 Parameters:** `1,500/1,500` playouts at $(r = 5, k = 17, t = 7)$ and `1,500/1,500` at $(r = 5, k = 18, t = 8)$ across all 4 entries and 4 adversarial Bob modes, `0` failures.
- **Full Global Uncolored Graph $G(\mathcal{H}, k)$ End-to-End Simulations ($r = 3, k = 13$, explicit $\chi = \omega = 13$ check):**
  - Intersecting 3-uniform Breaker-win $K_4^{(3)}$ ($|V(G)| = 2{,}198$): `100/100` full global Alice wins (complete proper 13-coloring verified on every edge).
  - Intersecting 3-uniform Maker-win $K_5^{(3)}$ ($|V(G)| = 6{,}647$): `100/100` full global Bob wins (completely uncolored dead $K_{13}$ trapped on every trial, testing Case 1a & 1b openings and $\ell'/\ell''$-blocking attacks).

---

## 4. Post-Audit Inspection of Author's `verify.py`

Inspected, AST-audited, and ran `targets/bodlaender-1991-fixed-k-coloring-game/verify.py` (`python -B -W error -u`) ONLY after completing all independent checks above:
- AST audit: PASS (`0` floats, `0` complex literals, `0` `ast.Div`).
- Execution: exited 0 cleanly (`Part 1` exhaustive Lemma 1 `1,078` Bob states / `24,024` Alice replies; `Part 2` exhaustive decoupled `K_11`, `K_12`, `K_13` across all 4 entries; `Part 3` `6,000/6,000` adversarial stress playouts at `k=17, 18, 19`; `Part 4` `250/250` Alice wins on Breaker-win $G(H_B, 11)$ and `250/250` Bob wins on Maker-win $G(H_M, 11)$; `ALL VERIFICATIONS PASSED (0 FAILURES)!`).
- Minor non-blocking docstring nit in `verify.py` L9: header says `N_rem = 2..8`, whereas L33 tests `range(2, 8)` (`N_rem = 2..7`, matching `PROOF.md` L205).

---

## 5. Final Verdict

**PASS** — Theorems 1 and 2 and Lemmas 1–3 are completely rigorous, elementary, and self-contained, resolving Bodlaender's 1991 fixed-$k$ proper vertex coloring game complexity problem for every fixed $k \ge 17$ (with $\chi(G) = \omega(G) = k$ and zero precoloring) without gaps.
