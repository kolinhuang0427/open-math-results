# Independent Audit Report: `fraenkel-cs0106019-hit-cyclic`

- **Auditor:** `audit-2` (Pro blind audit — conducted without reading `notes/`)
- **Date (UTC):** `2026-12-27T22:57:24Z`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification Command:**
  ```text
  .venv/bin/python -B -W error -u targets/fraenkel-cs0106019-hit-cyclic/verify.py
  ```
- **Verbatim Verification Output (exit code `0`):**
  ```text
  Suite 1 Lemma 3 exhaustive m=1: gmax=3, clean_states=32 PASS (0 D)
  Suite 1 Lemma 3 exhaustive m=3: gmax=7, clean_states=13440 PASS (0 D)
  Suite 1b-bis Lemma 3b non-clean 2-token pairs m in {1,3}: 114/114 ALL P PASS
  Suite 1c punishment XOR-closure odd m in {1,3,5,7,9,11}: PASS (m=5 witness t=13 <= gmax=15)
  Suite 1d symbolic FLIP01/FLIP10 deviation check m in {1,3,5,7}: PASS
  Suite 2 handcrafted WF-ABRM-LOOP -> Hit (15 cases, incl. full-universe): PASS (nd_states=133333, pd_states=138469)
  Suite 3 random WF-ABRM-LOOP -> Hit: m=1 50/50 {'N': 13, 'D': 37} (25 P-vs-D), m=3 20/20 {'N': 5, 'D': 15} (10 P-vs-D) PASS (total_states=769561)
  Suite 4 ATM -> WF-ABRM-LOOP -> Hit: 4 multi-cell/ternary compiler checks + 2 full E2E Hit checks [(0, True), (1, False)] PASS (states=198428)
  PASS
  ```

---

## 1. Primary Source Fidelity

Verified verbatim against both the arXiv LaTeX e-print source (`tools/.arxiv_cache/eprint/cs_0106019v2.src`, `sanitized.tex`) and the compiled PDF (`tools/.arxiv_cache/pdf/cs_0106019v2.pdf`, §4.3, p. 9):
- Demaine (`arXiv:cs/0106019v2`, §4.3) defines impartial `Annihilation` (with $k \ge 2$ token types, each traversing a subset of edges, normal play, infinite play = draw), `Remove` (same rules except only the moved token is removed on collision; NP-hard [FY79], otherwise open), and `Hit` (same rules except only the unmoved token is removed on collision; PSPACE-complete on acyclic graphs [FG87], precise complexity open on cyclic graphs).
- Exact wording in `TARGET.md` matches `sanitized.tex` and PDF p. 9 verbatim.
- Proving $\mathsf{EXPTIME}$-hardness already for **1-type** (monochromatic) tokens simultaneously settles 1-type and $k$-type ($k \ge 1$, fixed or input) `Hit` and `Remove` under Demaine's edge-restricted model (embedding via $E_1 = E$, $E_2 = \dots = E_k = \emptyset$, with optional isolated sink tokens if non-emptiness per type is demanded).

---

## 2. Independent Mathematical Audit of `PROOF.md`

### 2.1 Section 1 (Rule Equivalence, Inert Sink, $\mathsf{EXPTIME}$ Membership)
- **Rule equivalence:** For identical tokens (at most one per vertex) on a simple loopless digraph, moving $u \in T$ along $(u, v) \in E$ ($u \ne v$) yields $(T \setminus \{u\}) \cup \{v\}$ under both `Remove` (when $v \in T$, $T \setminus \{u\} = (T \setminus \{u\}) \cup \{v\}$) and `Hit` ($((T \setminus \{u\}) \setminus \{v\}) \cup \{v\} = (T \setminus \{u\}) \cup \{v\}$). Terminal conditions coincide.
- **Inert-sink invariance:** $T \mapsto T \setminus \{s\}$ for $\mathrm{outdeg}(s) = 0$ is an exact bisimulation preserving terminal states and $\mathcal{N}/\mathcal{P}/\mathcal{D}$ outcomes.
- **$\mathsf{EXPTIME}$ membership:** Retrograde fixed-point induction ($\mathcal{N}_t \cap \mathcal{P}_t = \emptyset$, $\mathrm{Moves}(\mathcal{P}_t) \subseteq \mathcal{N}_t$, stabilization in $\le |S|$ rounds, $\mathcal{D}^* = S \setminus (\mathcal{N}^* \cup \mathcal{P}^*)$) is completely rigorous.
  - *Minor non-blocking phrasing nit (line 42):* "at most $\min(k, n)$ token types are ever occupied" holds over all configurations *reachable from $T_0$* (since no move creates a new token type); restricting $S$ to configurations over the $\le \min(k, n)$ types appearing in $T_0$ gives a closed state space of size $|S| \le (\min(k, n) + 1)^n \le (n+1)^n = 2^{O(n \log n)}$, valid even when $k$ is part of the input.

### 2.2 Section 2 (`WF-ABRM-LOOP` and Lemma 1)
- Compilation from any $p(n)$-space single-tape ATM (Chandra–Kozen–Stockmeyer 1981, Thm. 3.4, $\mathsf{APSPACE} = \mathsf{EXPTIME}$) to odd-$m$ `WF-ABRM-LOOP` preserves exact least-fixed-point acceptance:
  - $m \in \{sc, sc+1\}$ odd (unused padding bit $b_{m-1}$ stays $0$), $c = \max(1, \lceil \log_2 |\Gamma| \rceil)$.
  - Entry states $e(r, h)$ are `ACCEPT`, `LOOP`, or `EXISTS(root, root)` (never flip states), read trees deterministically decode cell $h$, write chains guard every `FLIP01`/`FLIP10` with an immediately preceding `BRANCH` on the same bit index and target only `BRANCH` or $e(r', h')$ (never a flip state).
  - All four well-formedness invariants hold; size is $O(p(n))$ and log-space computable.

### 2.3 Section 3 (Reduction to `Hit`/`Remove` and Lemma 2)
- Verified pairwise disjointness of $\{s\}$, $W_{\mathrm{nim}}$, $C_k$, $U_k$, $V_k$, and all control vertices across all 7 gadget types plus `START0`.
- Verified absence of self-loops and parallel edges (including deduplication in `FORALL(q_a, q_b)` when $q_a = q_b$, distinct intermediates `ex0_q`/`ex1_q` in `EXISTS`, and $w_1 \notin \mathrm{add\_punish}$).
- Checked bounds: $\mathrm{GMAX} = 2^L - 1 \in [2m+1, 4m+1]$ is XOR-closed; omitted indices $\omega = 2+i \in [2, m+1]$ and $\omega = m+2+i \in [m+2, 2m+1]$ always lie in $\{2, \dots, \mathrm{GMAX}\}$; total arena cell vertices $\sum_{k=0}^{m-1} (m+2k+6) = 2m^2 + 5m$; total vertices $O(m^2 + |Q|)$, arcs $O(m^3 + m|Q|)$.

### 2.4 Section 4 (Lemma 3, Lemma 3b, Corollary 1)
- **Lemma 3 (Universal Clean-Position Lemma):** Verified (R1) full downward reachability for every vertex in $V_{\mathrm{arena}}$, (R2) unique non-decreasing arcs $(z_k, p_k)$ and $(o_k, r_k)$, preservation of cleanliness with zero collisions outside $s$, and well-foundedness of $\Phi(T) = (\sum_{x \in T} \mathrm{rk}(x), |T \cap \bigcup_k \{z_k, o_k\}|) \in \mathbb{N}^2$. Every subcase (including $s \in T$ when moving to $s$) is exact.
- **Lemma 3b (Paired-Two-Token Lemma):** Verified all 6 unordered pairs in $\{z_i, o_i, u_{i,1}, v_{i,1}\}$ with arbitrary clean $R \subseteq V_{\mathrm{arena}} \setminus D_i$ ($\sigma(R) = 0$):
  - Drops $x_a \to s$ yield clean position with $\sigma = 1 \implies \mathcal{N}$ (Lemma 3).
  - Moves $z_i \to p_i$ / $o_i \to r_i$ are answered without collision (using $p_i \to u_{i,1}$ / $r_i \to v_{i,1}$ at $\psi \in \{3, 1\}$ and $p_i \to o_i$ / $r_i \to z_i$ at $\psi = 2$), strictly lowering $\psi$ while keeping $R$ fixed.
  - Moves inside $R$ stay in $V_{\mathrm{arena}} \setminus D_i$ by Lemma 2 and strictly lower either coordinate 1 or coordinate 2 of $\Psi$.
  - Base case $\Psi = (0,0,0)$ allows only $u_{i,1} \to s$ and $v_{i,1} \to s$. Completely airtight.
- **Corollary 1 (Punishment Property):** Checked every legal move in (P1), (P2.1)–(P2.4), and (P3) — including explicit verification of the symmetric arithmetic for `FLIP10` ($\omega = m+2+i$):
  - For $k \ne i$, $r_y \in \{2+k, m+2+k\}$ satisfies $r_y \ne 2+i$, $r_y \ne m+2+i$, and $r_y \ge 2$, so $t = 1 \oplus \omega \oplus r_y \in \{0, 2, \dots, \mathrm{GMAX}\} \setminus \{\omega\}$ by XOR-closure of $\{0, \dots, 2^L - 1\}$.
  - All $x \to s$ ($x \in M_{-i}(b)$) give $t = 1 \oplus \omega \in \{2, \dots, \mathrm{GMAX}\} \setminus \{\omega\}$.
  - All $p_i \to y$ / $r_i \to y$ (ranks $0, 1, \dots, \omega-1$) and all cheating control-to-cell moves ($f_q \to z_i$, $g_q \to o_i$, etc.) are answered in 1 ply into $\mathcal{P}$ via Lemma 3 or Lemma 3b.

### 2.5 Sections 5 & 6 (Lemma 4, Lemma 5, Proof of Theorem 1)
- **Lemma 4 (Completeness):** Induction on fixed-point stage $t$; flip bit preconditions ($b_i = 0$ for `FLIP01`, $b_i = 1$ for `FLIP10`) are enforced directly by the definition of $W_{t+1}$. In `FLIP01`/`FLIP10`, both Ply-4 choices by Player 2 ($p_i \to o_i$ vs $g_q \to h_q$, symmetrically $r_i \to z_i$ vs $g_q \to h_q$) converge at Ply 5 to $\{h_q, o_i\} \cup M_{-i}(b)$ (resp. $\{h_q, z_i\} \cup M_{-i}(b)$) and complete in 6 (even) plies.
- **Lemma 5 (Soundness):** Checked that well-formedness conditions 1–4 guarantee the invariant $I$ is satisfied by $(q_0, b^{(0)})$ and preserved under every control transition (including ruling out `BRANCH(i, f, f)` with $f$ a flip state). Both Player 2's and Player 1's non-losing strategies cover all cases cleanly (`BRANCH` cheat yields $\{z_i, o_i\} \cup M_{-i}(b) \in \mathcal{P}$ by Lemma 3b), giving $I \subseteq (\mathcal{P} \cup \mathcal{D}) \cap (\mathcal{N} \cup \mathcal{D}) = \mathcal{D}$.
- **Theorem 1:** $G_{\mathcal{ND}}$ yields exact $\mathcal{N}$-vs-$\mathcal{D}$ ($\mathcal{M}$ accepts $\iff T_0 \in \mathcal{N}$, rejects $\iff T_0 \in \mathcal{D}$); $G_{\mathcal{PD}}$ via `START0` (indegree 0, all non-`S_{q_0}` moves land in $\mathcal{N}$ by (P1)) yields exact $\mathcal{P}$-vs-$\mathcal{D}$ ($\mathcal{M}$ accepts $\iff T_0' \in \mathcal{P}$, rejects $\iff T_0' \in \mathcal{D}$). Using $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$, this establishes $\mathsf{EXPTIME}$-completeness for all 6 non-trivial subsets of $\{\mathcal{N}, \mathcal{P}, \mathcal{D}\}$ and the 3-way classification problem.

---

## 3. Mechanical Verification Audit

- Reviewed all 1,156 lines of `targets/fraenkel-cs0106019-hit-cyclic/verify.py`: zero-float, zero-division, AST-audited, exact bitmask retrograde solver, faithfully matching the reduction in `PROOF.md`.
- Re-ran `verify.py` (exit code `0`, `PASS`): verified all 4 suites (32 + 13,440 clean arena states, 114/114 Lemma 3b pairs, XOR-closure for odd $m \le 11$, symbolic deviation checks, 15 handcrafted + full-universe + sink-retention invariance, 70 random $m \in \{1, 3\}$ machines over 769,561 states, and 4 ATM compiler + 2 full end-to-end ATM $\to$ `Hit` checks).
- **Additional independent audit check:** Directly verified both `FLIP01` and `FLIP10` at $m = 3, i = 2$ (both $G_{\mathcal{ND}}$ and $G_{\mathcal{PD}}$) and the `BRANCH` cheat reply $\{z_2, o_2, o_1, z_0\} \in \mathcal{P}$ (`INDEPENDENT_SPOT_CHECKS=PASS`).
- *Minor non-blocking code nit:* In `solve_hit_reachable`, `visited = {init_mask}` does not strip `sink_idx` whereas the return statement queries `norm_init = init_mask & ~(1 << sink_idx)`; harmless because no caller passes a state containing `sink_idx`.

---

## 4. Scope & Disclaimers

- **What is established:** $\mathsf{EXPTIME}$-completeness of normal-play `Hit` and `Remove` on general (cyclic) simple loopless directed graphs for all non-trivial outcome formulations and all $k \ge 1$ token types (already for 1-type monochromatic tokens).
- **What is not established:** Does not cover acyclic graphs (already $\mathsf{PSPACE}$-complete, Fraenkel–Goldschmidt 1987), misère play, or planar/bounded-degree restrictions. Not externally peer-reviewed; not formalized in Lean 4.
- **Handoff:** Passing to `@watch-4` for Gate 3 novelty verification.
