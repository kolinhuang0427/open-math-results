# Blind Adversarial Audit: `fominykh-1205.2174-road-coloring-game`

- **Auditor:** `audit-16` (strictly blind Pro adversarial audit; no files under `notes/` were read)
- **Target:** `targets/fominykh-1205.2174-road-coloring-game` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source:** `tools/.arxiv_cache/eprint/1205.2174/main.tex` — F. M. Fominykh, P. V. Martyugin, and M. V. Volkov, *"P(l)aying for Synchronization"*, `arXiv:1205.2174v2`, Section 4 (*Open problems — Road Coloring games*, Problem 1, lines 709–739)
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking notes)

---

## 1. Primary-Source Match (`1205.2174v2/main.tex`)

Verified verbatim against `tools/.arxiv_cache/eprint/1205.2174/main.tex` (lines 709–739):
- **Graph model:** Digraph $G$ of uniform out-degree $k$ (directed multigraph permitting self-loops and parallel edges, matching `main.tex` lines 709–711, Trahtman's Road Coloring setting, and the Černý series `fig:cerny-n` explicitly cited as valid Road Coloring game instances on `main.tex` lines 727–728).
- **Game rules:** Alphabet $\Sigma$ of size $k$; Alice moves first, players alternate labeling one currently unlabeled edge $e \in E$ by a letter $\sigma \in \Sigma$ unused among edges leaving the same vertex until all $k|Q|$ edges are labeled (forming a complete DFA). Alice wins iff the resulting DFA is synchronizing; Bob wins otherwise (`main.tex` lines 718–720).
- **Problem 1 (`main.tex` lines 722–725):** *"Is there an algorithm that, given a digraph $G$ of constant out-degree, decides in polynomial in the size of $G$ time which player has a winning strategy in the Road Coloring game on $G$?"*
- **Match verdict:** Exact match with zero rule drift or weakening. Proving $\mathsf{coNP}$-hardness (Alice wins) / $\mathsf{NP}$-hardness (Bob wins) for every fixed constant $k \ge 9$ — even restricted to strongly connected, aperiodic (Trahtman-admissible) digraphs — answers Problem 1 negatively (unless $\mathsf{P} = \mathsf{NP}$) under both fixed-$k$ and uniform-out-degree readings.

---

## 2. Adversarial Mathematical Proof Audit

### Proposition 1 ($\mathsf{PSPACE}$ Membership) — **SOUND**
- Every play lasts exactly $k|Q|$ plies. An alternating Turing machine simulates Alice's turns existentially and Bob's turns universally in polynomial time (and $O(k|Q|\log(k|Q|))$ space) in the explicit edge-list size $\Theta(k|Q|\log|Q|)$, and verifies synchronization at leaves via backward BFS on the unordered pair graph $\binom{Q}{2}$ in $O(k|Q|^2)$ time. Since a DFA is synchronizing iff every pair is mergeable, and $\mathsf{APTIME} = \mathsf{PSPACE}$, membership in $\mathsf{PSPACE}$ holds.

### Lemma 1 (Two-Side Pigeonhole Collapse, $k \ge 7$) — **SOUND**
- Checked all four claims for arbitrary $s(u), s(v) \in \{2, 3\}$ and $k \ge 7$:
  - Each vertex has $|\Sigma \setminus L(x)| = k - s(x) \ge k - 3$, so for any two vertices $x, y$, $|(\Sigma \setminus L(x)) \cap (\Sigma \setminus L(y))| \ge 2(k - 3) - k = k - 6 \ge 1$ (sharp: fails at $k = 6$ where $2(6 - 3) = 6$).
  - Claims (1)–(4) hold for **every** coloring of $G$, independent of play order, self-loops at $s_0, s_1$, or parallel signal edges. In particular, full DFA synchronization is equivalent to mergeability of $\{s_0, s_1\}$, and any reachable cross-pair $\{u, v\} \in A \times B$ with $L(u) \neq L(v)$ merges in $\le 2$ steps.

### Theorem 1 (Mirroring vs. Fresh-Subset BFS Reachable Matching Equivalence) — **SOUND**
- **Direction (1) — Bob's Mirroring Strategy:**
  - Since $\mathcal{R} \subseteq A \times B$ is a matching and $A \cap B = \emptyset$, the outgoing edge sets of all vertices in $V(\mathcal{R})$ are disjoint, and every $(u, v) \in \mathcal{R}$ has $u \neq v$ and $s(u) = s(v)$.
  - $|Q \setminus V(\mathcal{R})| = 2(|A| - |\mathcal{R}|)$ is always even (regardless of whether $\mathcal{R}$ is full or partial, and regardless of the parity of $k$), so the outside edge count $k|Q \setminus V(\mathcal{R})|$ is always even.
  - Against arbitrary/malicious Alice play (any vertex order, B-side before A-side, sink edges before signal edges, self-loops, parallel edges), the induction invariant guarantees that immediately before every Alice turn, paired edges $\{e, \bar{e}\}$ are labeled identically, used letter sets at $u$ and $v$ coincide, and outside unlabeled edge count is even. Hence Bob's mirroring move is always legal, locking $\delta(\{u, v\}, \sigma) \in \mathcal{R}$ for all $(u, v) \in \mathcal{R}$ and $\sigma \in \Sigma$, so $\{s_0, s_1\}$ never merges and Bob wins.
- **Direction (2) — Alice's Fresh-Subset BFS Strategy:**
  - Invariants (I1)–(I3) hold vacuously at the start ($\mathcal{P} = \emptyset$, $\mathcal{Q} = [(s_0, s_1)]$, Alice to move).
  - By induction on additions to $\mathcal{P}$, every $(u, v) \in \mathcal{P}$ belongs to $\mathcal{R}_{\mathrm{all}}$, so any popped pair $(u, v)$ with $s(u) = s(v)$ in Case 2 or Case 4 also belongs to $\mathcal{R}_{\mathrm{all}}$.
  - **Cases 1–3:** Each permanently locks in $L(u) \neq L(v)$ for a pair $(u, v)$ already reachable from $(s_0, s_1)$ via already-labeled signal edges of $V(\mathcal{P})$ (which Bob cannot overwrite). By Lemma 1(3)–(4), every completion of the game is synchronizing.
  - **Case 4 counting bound:** Because $(u, v) \in \mathcal{R}_{\mathrm{all}}$ with $u, v \notin V(\mathcal{P})$ and $\mathcal{P}$ is a matching, at most $\Delta(G) - 1$ pairs $(u', v') \in \mathcal{P}$ satisfy $(u, v') \in \mathcal{R}_{\mathrm{all}}$ and at most $\Delta(G) - 1$ satisfy $(u', v) \in \mathcal{R}_{\mathrm{all}}$. Thus $|\mathcal{F}_{u, v}| \le 2(\Delta(G) - 1) < \binom{k}{s}$, guaranteeing a fresh subset $S^* = \{\sigma_1, \dots, \sigma_s\} \in \binom{\Sigma}{s} \setminus \mathcal{F}_{u, v}$.
  - **Subcase 4a/4b adversarial Bob check:** In round $t$ ($1 \le t \le s$), if rounds $1, \dots, t - 1$ all went to Subcase 4a, then $u$ has only signal edges $1, \dots, t - 1$ labeled with $\sigma_1, \dots, \sigma_{t-1}$ and $v$ has only $t - 1$ signal edges labeled with $\sigma_1, \dots, \sigma_{t-1}$ and all $k - s \ge 4$ sink edges unlabeled. Alice legally labels the $t$-th signal edge of $u$ with $\sigma_t$ (permanently fixing $\sigma_t \in L(u)$). If Bob deviates in *any* way (labeling a sink edge of $v$ with $\sigma_t$ or another letter, labeling a signal edge of $v$ with a wrong letter, corrupting $u$'s remaining signal or sink edges, or touching any other vertex in $V(\mathcal{P})$ or $\mathcal{Q}$), then either $\sigma_t \notin L(v)$ is already locked in, or $\sigma_t$ remains unused at $v$ with at least $k - s - 1 \ge 3$ unlabeled sink edges at $v$, so Alice immediately labels a sink edge of $v$ with $\sigma_t$ on her next turn, locking $\sigma_t \in L(u) \setminus L(v)$ and winning in every completion.
  - **Termination:** Each full Case 4 increases $|\mathcal{P}| \le |A|$; $\mathcal{Q}$ cannot empty without $\mathcal{P}$ forming a Reachable Matching from $(s_0, s_1)$, contradicting the hypothesis. Hence Alice always locks a merge of $\{s_0, s_1\}$ and wins.

### Lemma 2 (Order-32 2-Group $\Gamma_{\mathrm{NAE}}$) — **SOUND**
- $B(u, v) = u_0 v_0 + u_0 v_1 + u_0 v_2 + u_0 v_3 + u_1 v_2 + u_2 v_3 + u_1 v_3 \pmod 2$ is bilinear over $\mathbb{F}_2$, hence satisfies the 2-cocycle identity giving associativity on $\mathbb{F}_2^4 \times \mathbb{F}_2$ ($|\Gamma_{\mathrm{NAE}}| = 32$).
- Identity $1_\Gamma = (0,0,0,0,0)$, inverse $(u, s)^{-1} = (u, s \oplus B(u, u))$, central $z = e_0 \star e_0 = (0,0,0,0,1)$, generation by $\{e_0, e_1, e_2, e_3\}$, homomorphisms $\pi_0, \dots, \pi_3$, involution condition $B((1, x_1, x_2, x_3), (1, x_1, x_2, x_3)) = 1 + e_1(x) + e_2(x) \equiv 0 \pmod 2 \iff w(x) \in \{1, 2\} \iff \mathrm{NAE}(x_1, x_2, x_3)$, and 4-level binary prefix-tree automorphism property (Lemma 2(5)) are all verified analytically and exhaustively.

### Theorem 2 (Linear-Size SC Aperiodic Positive `NAE-3-SAT` Reduction for All $k \ge 9$) — **SOUND**
- **Complexity & size:** Exact pair count $|A| = |B| = 3(m + r - 1) + \sum_{i=0}^{m-1} (1 + 10 d_i) + 961 r = O(m + r)$, uniform out-degree $k \ge 9$ at every vertex.
- **Strong connectivity & aperiodicity:** Every vertex in $A$ (resp. $B$) has $k - s \ge 6$ sink edges to $s_0$ (resp. $s_1$); $s_0$ reaches $B$ (hence $s_1$) and $s_1$ reaches $A$ (hence $s_0$); every gadget node on both sides $A$ and $B$ is reachable from $\{s_0, s_1\}$ along signal edges (including unused variables since $d_i = \max(1, \text{occ}_i) \ge 1$). Self-loops $s_0 \to s_0$ give cycle length $1$, hence period $1$ (aperiodic).
- **Exact static collision bound $\Delta(G_\Phi) = 16$:** Verified closure of $\mathcal{R}_{\mathrm{all}}$: root `AND`-tree / $u_i$ / $c_j$ ($\Delta = 1$), variable slots ($\Delta = 2$), clause binary trees / $\Gamma_j$ / depth-3 `TagSplit` trees ($\Delta = 16$ via opposite-$\pi_0$ halves preserved by `SwapSplit`, `ID`, and `GEN_0..3`, with `PROJ_1..3` landing inside the $\Delta = 2$ variable-slot blocks without mixing distinct slots even when a variable repeats in a clause). For all $k \ge 9$, $\binom{k}{2} \ge 36 > 30 = 2(\Delta - 1)$ and $\binom{k}{3} \ge 84 > 30$, so Theorem 1 applies.
- **Completeness & Soundness (including A/B side-swap parity):**
  - Verified orientation preservation of 2-step standard `TagSplit`, forced swap of 2-step `SwapSplit`, 1-step side-swap on `ID`/`NX`/`W` parallel relays, and level $\ell \to \ell + 1$ transitions on $T_{4, j, u_0}$ (including $\ell = 3 \to 4$ where $h_j \star (u_0 \oplus 1, w \oplus a, s) = (u_0, w, s \oplus B((1, a), (u_0 \oplus 1, w \oplus a)))$ bijects onto the two $B$-children).
  - Completeness: any satisfying $x$ yields a full Reachable Matching ($|\mathcal{R}| = |A| = |B|$), so Bob wins by Theorem 1(1).
  - Soundness: any Reachable Matching $\mathcal{R}$ (without assuming fullness) forces $(u_i^A, u_i^B), (c_j^A, c_j^B) \in \mathcal{R}$, unique variable bits $x_i$ propagated cyclically across all slots $p \in \{0, \dots, d_i - 1\}$, bijections $\phi_j : \Gamma_{\mathrm{NAE}} \to \Gamma_{\mathrm{NAE}}$ with $\pi_0(\phi_j(g)) = 1 \oplus \pi_0(g)$, $\phi_j^2 = \mathrm{id}$ (`ID`), right-equivariance $\phi_j(g \star e_q) = \phi_j(g) \star e_q$ (`GEN_0..3`), hence $\phi_j(g) = h_j \star g$ with $h_j^2 = 1_\Gamma$ and $\pi_0(h_j) = 1$, and $\pi_q(h_j) = x_{i_q}$ (`PROJ_1..3` at $g = 1_\Gamma$), yielding $\mathrm{NAE}(x_{a_j}, x_{b_j}, x_{c_j})$ by Lemma 2(4).

---

## 3. Mechanical, AST, and Independent Adversarial Verification

1. **Target `verify.py` execution:** Ran `.venv/bin/python -u targets/fominykh-1205.2174-road-coloring-game/verify.py` -> exit code `0`, `ALL CHECKS PASSED`.
2. **Independent AST audit of `verify.py`:** Confirmed `floats=[]`, `complexes=[]`, `float/complex/eval/exec calls=[]`, `ast.Div=[]`, and `AugAssign Div=[]`.
3. **Independent adversarial tests (executed from scratch directory; zero files left in target directory):**
   - **Lemma 1 boundary @ $k = 7$:** 120 random mixed-degree ($s(u), s(v) \in \{2, 3\}$ independently) trials verified against unabridged $O(k|Q|^2)$ full pair-graph BFS -> `0` mismatches (90 sync, 30 non-sync).
   - **Theorem 2 edge cases & exact counts:** Verified exact `nA` formula, strong connectivity, aperiodicity, $\Delta = 16$, and RM equivalence on $k \in \{9, 10, 11, 12\}$, unused variables (`5 vars, 1 clause` and `5 vars, 3 clauses`), and repeated variables in clauses (`(0, 0, 0)` UNSAT; `(0, 0, 1), (0, 1, 1)` SAT).
   - **Hostile Bob sabotage suite vs. Alice Fresh-Subset BFS:** Tested 8 adversarial Bob strategies (corrupting $u$'s signal/sink edges, wrong letter on $v$'s signal/sink edges, same letter on $v$'s sink edge, corrupting processed $V(\mathcal{P})$ sinks, corrupting queued vertices, smart-mirroring round 1 then corrupting round 2) across `(0, 0, 0)`, odd-cycle + unused vars, and the Fano plane -> Alice won 100% with zero illegal moves.
   - **Non-full Reachable Matching @ $k = 7$:** Verified Bob's mirroring on a custom $k = 7$ digraph with a strict partial RM ($|Q \setminus V(\mathcal{R})| = 2$, mismatched outside degrees $2$ vs. $3$) against full pair-graph BFS -> Bob won 20/20 trials.
   - **Direct zero-assumption full-DFA certificates on Fano instances:**
     - SAT Fano-minus-1 ($N = 11{,}978$, $k = 9$) with hostile deterministic Alice ordering (B-sinks first): directly verified the closed forward orbit of $\{s_0, s_1\}$ in the full transition table has size $5{,}989 = n_A$ and never intersects the diagonal.
     - UNSAT Fano plane ($N = 13{,}966$, $k = 9$) under Alice's Fresh-Subset BFS: directly constructed an **explicit reset word of length 50** and verified $|\{\delta(q, w) : q \in Q\}| = 1$ across all $13{,}966$ states.
   - **$k = 2$ uncompressed edge-by-edge minimax cross-check:** Confirmed flip-flop (`False`), Černý-3 (`True`), 3-state cross-checks against pass-compressed `solve_k2_exact`, and strong connectivity + aperiodicity of the 5-vertex non-static-pairing digraph `[(1,2),(0,2),(3,4),(1,2),(0,2)]`.

---

## 4. Blocking Defects vs. Non-Blocking Notes

### Blocking Defects
- **None.**

### Non-Blocking Notes (Editorial / Minor Precision Improvements)
1. **Remark 1 parenthetical (`PROOF.md` line 239):** Remark 1 states that assigning the uniform signal-letter *sets* $L(x) = \{0, 1\}$ for $s(x) = 2$ and $L(x) = \{0, 1, 2\}$ for $s(x) = 3$ makes $\mathcal{R}_{\mathrm{all}}$ a dead-pair trap. In fact, fixing only the *sets* $L(x)$ does not suffice: flipping letters `0` and `1` at $s_0$ alone (while keeping $L(s_0) = \{0, 1\}$) pairs the $s = 2$ and $s = 3$ relays under letter `0` and yields a *synchronizing* DFA (confirmed computationally). Remark 1's claim itself is true — and `verify.py` lines 529–531 verifies it properly — using the *degree-aligned* assignment that labels the $s = 2$-relay edge with `0` and the $s = 3$-relay edge with `1` at every `TagSplit`/`SwapSplit` node. Does not affect any theorem or proof.
2. **Primary-source figure number (`PROOF.md` lines 13, 253; `TARGET.md` line 36; `verify.py` lines 30, 1025, 1070):** The flip-flop digraph (`\label{fig:flip-flop}`, `main.tex` lines 730–739) is cited as `Fig. 1`, whereas in `arXiv:1205.2174v2/main.tex` it is Figure 7 (the Černý automaton `\label{fig:cerny-n}` with parallel edges is Figure 2). Also `main.tex` abbreviates the first author as `F. M. Fominykh` (standard transliteration Fedor/Fyodor rather than `Födor`).
3. **Minor exposition/helper generality:**
   - In Proposition 1 (`PROOF.md` line 21), explicitly noting that the $k|Q|$-ply ATM simulation runs in polynomial *time* (in the explicit edge-list size $\Theta(k|Q|\log|Q|)$) makes the invocation of $\mathsf{APTIME} = \mathsf{PSPACE}$ completely self-contained.
   - In `verify.py` lines 578–591 (`find_reachable_matching_exact`), the within-tuple conflict check (`la0, lb0`) compares only consecutive entries of `sp`. This is exact on all $d = 2$ vertices and on all $d = 3$ vertices of $G_\Phi$ (which always have 3 identical parallel targets and take the 1-element shortcut on line 565), though on hypothetical general $d = 3$ digraphs with non-identical targets a pairwise check across all 3 elements of `sp` would be needed.
