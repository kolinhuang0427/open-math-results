# Blind Adversarial Audit (`audit-14`): `beaulieu-1202.5762-weak-2-coloring`

- **Auditor:** `audit-14` (strictly blind Pro adversarial audit; zero files read under `notes/`)
- **Target:** `targets/beaulieu-1202.5762-weak-2-coloring`
- **Primary Source:** G. Beaulieu, K. Burke, and E. Duchêne, *"Impartial coloring games"*, `arXiv:1202.5762v1` (`tools/.arxiv_cache/eprint/1202.5762.src` → `ArticleFinal.tex`)
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `ArticleFinal.tex`
- **Verdict:** **`PASS`** (0 blocking defects; 4 non-blocking expository notes in `PROOF.md`, 3 non-blocking docstring/comment notes in `verify.py`)

---

## 1. Primary-Source Match Verification (`arXiv:1202.5762v1`)

All definitions, citations, and open-problem statements in `TARGET.md` and `PROOF.md` match `ArticleFinal.tex` verbatim with no rule alteration or weakening:

1. **General Game States (`Definition 1`, `ArticleFinal.tex` lines 67–69):** An impartial coloring ruleset state is $(G, k, c)$ with $c : V \to \{1, \dots, k\} \cup \{\text{`uncolored'}\}$ adhering to the ruleset's restriction; options color exactly one previously uncolored vertex; normal play convention (`line 65`). Consistently throughout `ArticleFinal.tex`, all complexity proofs for `Proper k-coloring` (`lines 113–138`), `Oriented k-coloring` (`lines 411–420`), and `2-Distance k-coloring` (`lines 548–585`) establish $\mathbf{PSPACE}$-completeness for **general valid positions** $(G, k, c_0)$ with pre-colored vertices. `PROOF.md` Theorem 1 matches this exact complexity model, and transparently notes (`line 26`) that the uncolored-start restriction for odd-order connected graphs in `Weak 2-coloring` remains open.
2. **Ruleset Definition (`Definition 4`, `ArticleFinal.tex` lines 72, 444–450):** `Weak 2-coloring` allows two adjacent vertices to share a color iff each is also adjacent to a (colored) vertex of the opposite color; generalized to `Weak k-coloring` (`line 72`, `line 444`, `line 688`) via adjacency to a colored vertex of another color. Verified that `ArticleFinal.tex`'s own proof of `Theorem 1` on odd cycles (`lines 463–474`) uses this exact semantics (in particular, isolated colored vertices with all neighbors uncolored are valid, and monochromatic edges require both endpoints to already have a colored neighbor of another color).
3. **Open Problems (`lines 487–492`, `line 688`):** Verbatim match:
   - *"What is the computational complexity of `Weak 2-coloring` on any graph? Is it polynomial?"* (`line 489`) → settled by Theorem 1 ($\mathbf{PSPACE}$-complete for general positions, all $k \ge 2$).
   - *"Does the problem become straightforward if there is more than two available colors?"* (`line 490`) → sharp dichotomy settled by Theorems 1 and 2 (collapses to $\mathcal{G}_k(G, \emptyset) = |V| \bmod 2$ on completely uncolored starting graphs for all $k \ge 3$, while remaining $\mathbf{PSPACE}$-complete on general positions for all $k \ge 2$).
   - *"The complexities of `d-Distance k-coloring` for $d>2$ and `Weak k-coloring` remain open."* (`line 688`).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Section 1 (Facts 1 & 2) — **SOUND**
- **Fact 1** (in a valid position, $x \in \operatorname{dom}(c)$ is unsatisfied iff $N_G(x) \cap \operatorname{dom}(c) = \emptyset$): verified directly from Definition 4 for simple undirected graphs (including isolated vertices).
- **Fact 2** (exact legal-move criterion for $v \leftarrow a$, persistence of satisfaction, and immediate satisfaction of $v$ whenever $N_G(v) \cap \operatorname{dom}(c) \neq \emptyset$): verified both analytically and against a completely independent literal Definition-4 validator across $3{,}117$ random reachable states for $k \in \{1, 2, 3, 4\}$.

### 2.2 Section 2 (Proposition 1: $\mathbf{PSPACE}$ and $\mathbf{FPSPACE}$ Upper Bounds) — **SOUND**
- Color-permutation symmetry on unused colors $\{1, \dots, k\} \setminus C_{\text{used}}(c)$ reduces the per-state branching factor to at most $B = N(N + 1)$ regardless of how large $k$ is in binary.
- Computing $\min(\{1, \dots, k\} \setminus C_{\text{used}}(c)) \le N + 1$ takes polynomial time/space even for binary $k$.
- Both the decision algorithm ($\mathbf{PSPACE}$) and recursive mex evaluation with $(B+1)$-bit bitvectors per frame ($\mathbf{FPSPACE}$, output size $O(\log N)$ bits since $\mathcal{G}_k \le B$) are valid.

### 2.3 Section 3 (Theorem 1: $\mathbf{PSPACE}$-Completeness of General `Weak k-Coloring` for All $k \ge 2$) — **SOUND**
- **Source problem:** Schaefer's $G_{\mathrm{pos}}(\mathrm{POS\text{-}CNF})$ (JCSS 1978), standard $\mathbf{PSPACE}$-complete positive CNF game (Player I assigns TRUE, Player II assigns FALSE, Player I wins iff every clause intersects $T$).
- **Step 3.1 & Lemma 1 (Dummy-Variable Parity Padding):**
  - Trivial cases $m = 0$ → $(K_1, k, \emptyset)$ ($\mathcal{N}$-position) and $C_j = \emptyset$ → $(K_2, k, \emptyset)$ ($\mathcal{P}$-position) are correct for all $k \ge 2$ (see non-blocking note N1 regarding the parenthetical `3 - c_1` on line 91).
  - Both directions of Lemma 1 (simulation invariants for odd $n \ge 1$ padded to even $n' = n + 1$, including the $n = 1$ edge case and the Case B transition when the opponent plays $z^*$) were verified line-by-line and hold with no gaps.
- **Step 3.2 (Construction of $(G(\Phi), k, c_0)$):**
  - Exact counts $|V| = (2k+1)n + m + k$ and $|E| = 2kn + \sum_{j=1}^m |C_j| + m + k - 1$ verified (clauses deduplicated so simple graph).
  - Bipartiteness $(U_L, U_R)$ verified across all seven edge families; all pre-colored vertices lie in the independent set $U_L$, so $c_0$ is unconditionally valid.
  - Works identically for fixed $k \ge 2$, unary $k$, and binary $k$ (embedding $k = 2$ for binary-$k$ hardness).
- **Step 3.3 (Lemmas 2 & 3):**
  - **Lemma 2(1):** Private leaves $p_{i,c}, q_{i,c}$ ($c \in \{1, 3, \dots, k\}$) and $r_{w,c}$ ($c \in \{2, \dots, k\}$) remain unsatisfied while their unique neighbors $b_i, d_i, w$ are uncolored, forcing $b_i, d_i \leftarrow 2$ and $w \leftarrow 1$ for all $k \ge 2$.
  - **Lemma 2(2):** Every play inside $G_i = \{a_i, b_i, d_i\}$ is completely decoupled from clause vertices $c_j(1)$ (color $1 \neq 2$) and $w$. Checked all transition paths: $a_i \leftarrow 2$ first permanently kills $b_i, d_i$ (False-dead, $1$ move); any other first move ($b_i \leftarrow 2$, $d_i \leftarrow 2$, or $a_i \leftarrow c$ with $c \neq 2$) makes $a_i \leftarrow 2$ illegal thereafter (even if both $b_i, d_i$ are colored $2$, since $a_i$ has no neighbor of color $\neq 2$) and leaves every remaining uncolored vertex of $G_i$ unconditionally playable to True-closed ($3$ moves, $b_i = 2$).
  - **Lemma 2(3):** Because $r_{w,2}(2)$ always provides a neighbor of color $\neq 1$ and $N(c_j) = \{w\} \cup \{b_i : x_i \in C_j\}$, $w \leftarrow 1$ is legal iff every clause $C_j$ has at least one $b_i$ colored $2$, and coloring $w \leftarrow 1$ does not affect legality in any $G_i$.
  - **Lemma 3:** Terminal move count $M = n + 2|T| + \mathbf{1}[\Phi(T) = \mathrm{TRUE}] \equiv \mathbf{1}[\Phi(T) = \mathrm{TRUE}] \pmod{2}$ (for even $n$, including unused/dummy variables) is exact.
- **Step 3.4 (Outcome Equivalence):**
  - Both directions ($\Rightarrow$ via $\sigma_1$, $\Leftarrow$ via $\sigma_2$) verified carefully against all cheating/non-canonical opponent moves (e.g., playing $a_j \leftarrow 1$ instead of $b_j \leftarrow 2$, playing inside a True-open gadget, attempting premature $w \leftarrow 1$).
  - Crucial check in ($\Rightarrow$): once $\Phi(T_{\mathrm{real}}) = \mathrm{TRUE}$, every terminal continuation satisfies $\Phi(T) = \mathrm{TRUE}$ and hence has odd total move count $M$ by Lemma 3, so Player 1 can never face a terminal state on an even-depth turn and wins with any legal move.
  - Crucial check in ($\Leftarrow$): since $(T_{\mathrm{sim}}, F_{\mathrm{sim}})$ is a valid prefix of $\sigma_2$, $\Phi(T_{\mathrm{sim}}) = \mathrm{FALSE}$, so monotonicity and $T_{\mathrm{real}} \subseteq T_{\mathrm{sim}}$ ensure $\Phi(T_{\mathrm{real}}) = \mathrm{FALSE}$, keeping $w \leftarrow 1$ illegal on every turn of Player 1.
- **Remark ($k = 1$):** `Weak 1-coloring` forbids all monochromatic edges (no vertex can ever be satisfied with $1$ color), so it coincides move-for-move with `Node-Kayles`.

### 2.4 Section 4 (Theorem 2: Exact Collapse for Uncolored `Weak k-Coloring`, $k \ge 3$) — **SOUND**
- **Lemma 4 (Invariant-$\mathcal{J}$ Maintenance Strategy):**
  - Checked the subtle simultaneous-violation case in **Case 1 (Repair)**: a single move $x \leftarrow c_x$ by Player A can push $|U_{c_1}(v)|$ from $1$ to $2$ at **multiple** uncolored neighbors $v^*, v^{**} \in N_G(x)$ simultaneously. Repairing **any one** such $v^*$ with $c^* \in \{1, \dots, k\} \setminus \{c_1', c_x\}$ (exists since $k \ge 3$) is legal by Fact 2 (all color-$c^*$ neighbors of $v^*$ are already satisfied and $x(c_x)$ supplies color $\neq c^*$), satisfies both $v^*$ and $x$, and therefore forces $\mathrm{Unsat}(c_2) \subseteq \mathrm{Unsat}(c)$, simultaneously repairing **every** $v \in V \setminus \operatorname{dom}(c_2)$.
  - Checked **Subcase 2a** ($|C_{\mathrm{nb}}(w)| = 1$ vs $|C_{\mathrm{nb}}(w)| \ge 2$) and **Subcase 2b** (no uncolored vertex has a colored neighbor, covering disconnected components and isolated vertices): both produce legal moves maintaining $\mathcal{J}(c_2)$.
- **Proof of Theorem 2:**
  - Even $|V|$ (including $|V| = 0$): $\mathcal{J}(\emptyset)$ holds; Lemma 4 yields a Player-2 win, so $\mathcal{G}_k(G, \emptyset) = 0$.
  - Odd $|V|$: Player 1 plays $w_1 \leftarrow 1$ (preserving $\mathcal{J}$ with $|V| - 1$ even) and wins by Lemma 4; exact nimber $\mathcal{G}_k(G, \emptyset) = 1$ follows rigorously from Sprague–Grundy additivity on the even-order disjoint union $G \sqcup K_1$.
  - Worth highlighting why this is genuinely non-trivial: under $k = 3$, cooperating players *can* trap a vertex (e.g., coloring the three leaves of $K_{1,3}$ with colors $1, 2, 3$ permanently traps the center), yet Lemma 4 prevents any trapping from deciding the game.

### 2.5 Section 5 (Theorem 3: Uncolored `Weak 2-Coloring`, $k = 2$) — **SOUND**
- **Part 3(a) / Lemma 5 (Zero-Unsatisfied Connected Lemma):**
  - Even $r$ induction: both Subcase 1 ($x$ unsatisfied; connectivity guarantees an uncolored neighbor $y \in N_G(x)$ and $x$ is the unique unsatisfied vertex, making $y \leftarrow 3 - c_x$ legal) and Subcase 2 ($x$ satisfied; connectivity gives a boundary edge $\{y, z\}$) are airtight (see minor notation note N3 on line 264).
  - Odd $r$ induction on $(G, c) + (K_1, \emptyset)$:
    - Base case $r = 1$: the conclusion holds (and $y \leftarrow 3 - c(z)$ was proved legal right before), though line 268 contains a non-blocking local misstatement ("and every move is legal on it"; see note N2 below).
    - Inductive step $r \ge 3$ odd: all three Player-1 move cases ($z_0 \in K_1$, satisfied $x \in V(G)$, unsatisfied $x \in V(G)$) cleanly reduce to Part (1) or the induction hypothesis.
- **Part 3(b) (Connected-Even Theorem):** Move 2 replies on a neighbor $y \in N_G(x)$ with $3 - c_1$, entering Lemma 5 with even $r = |V| - 2$. Airtight.
- **Part 3(c) (Universal Binary Nimber Theorem):** For any connected odd-order $C$ ($|V(C)| \ge 3$), every Move-1 option $P$ has a legal Move-2 option $Q$ satisfying Lemma 5 with odd $r = |V(C)| - 2$, so $\mathcal{G}_2(Q) = 1 \implies \mathcal{G}_2(P) \neq 1 \implies 1 \notin \mathcal{G}_2(O(C, \emptyset)) \implies \mathcal{G}_2(C, \emptyset) \in \{0, 1\}$. Closure of $\{0, 1\}$ under $\oplus$ extends to all disconnected graphs. Contrast example on $4$ vertices ($P_3 \sqcup K_1$ with $c(0) = 1 \implies \mathcal{G}_2 = 2 \oplus 1 = 3$) verified by hand and computationally. Airtight.
- **Part 3(d) (Double Stars $S_{a,b}$, $a, b \ge 3$, $a + b$ odd):**
  - Case 1 (Move 1 on a hub) and Case 2 (Move 1 on a leaf, matching Case 1 after Move 2 up to color swap $1 \leftrightarrow 2$) verified move-by-move. Because $a, b \ge 3$, after Move 2 at least $2$ uncolored leaves remain on the uncolored hub, which is blocked on Move 3 (between two unsatisfied opposite-color neighbors) and permanently trapped between two opposite-color private leaves by Move 4. Thereafter every remaining leaf in $L_0$ has a legal move (opposite to $h_0$) and every remaining leaf in $L_1$ has both moves, forcing exact move count $n - 1 = a + b + 1$ (even), so Player 2 wins ($\mathcal{G}_2(S_{a,b}, \emptyset) = 0$, $\mathcal{G}_2(S_{a,b} \sqcup K_1, \emptyset) = 1$).
  - Sharpness & minimality ($n = 9$): verified independently that all $996$ connected non-isomorphic graphs on $1 \le n \le 7$ have exact $\mathcal{G}_2(G, \emptyset) = |V| \bmod 2$ (including $S_{2,3}$ on $n = 7$ having $\mathcal{G}_2 = 1$), Theorem 3(b) covers all connected graphs on $n = 8$, and $S_{3,4}$ is in fact the unique non-parity tree among all $47$ trees on $n = 9$.

---

## 3. Mechanical, AST, and Independent Stress-Test Audit

1. **Execution of `verify.py`:**
   - Command: `.venv/bin/python -u targets/beaulieu-1202.5762-weak-2-coloring/verify.py`
   - Result: Exit code `0`, `ALL CHECKS PASSED`.
2. **Independent AST Audit of `verify.py`:**
   - Verified via independent AST walk: **0** `float`/`complex` literals, **0** `ast.Div` (`/`), **0** `float()`/`.float()`/`eval`/`exec` calls. Only imports: `ast`, `networkx`, `os`.
3. **Independent Literal Definition-4 Stress Tests (executed in scratch outside target directory):**
   - **Facts 1 & 2 vs. literal Definition 4:** Exact match on $3{,}117$ random reachable states ($n \in \{1,\dots,7\}$, $k \in \{1, 2, 3, 4\}$).
   - **Theorem 1 / Lemma 1:** Exhaustively verified parity padding over all $2^7 - 1 = 127$ nonempty clause subsets on $n = 3$ plus $50$ random $n = 5$ positive CNF formulas.
   - **Theorem 1 / Literal Definition 4 & Explicit Strategies:** Verified exact outcome equivalence for $k \in \{2, 3, 4, 5\}$ (including edge cases with unused variables and odd $n$), and directly simulated the explicit Step 3.4 Player-1 / Player-2 reduction strategies against *all* legal opponent moves on $9$ instances ($n \in \{2, 4\}$, $k \in \{2, 3\}$).
   - **Theorem 2 / Lemma 4:** Verified the literal un-memoized tie-broken Player-B strategy against all legal opponent moves on $K_0, K_1, \overline{K_2}, K_{1,3}, K_{2,3}, K_{2,4}, K_{2,2} \sqcup \overline{K_2}$ ($k=3$) and $K_{1,4}$ ($k=5$), explicitly confirming multi-vertex simultaneous repair ($|\{v : |U_{c_1}(v)| = 2\}| \ge 2$) triggered $14$ times and always restored $\mathcal{J}$ globally.
   - **Theorem 3 / Lemma 5:** Explicitly simulated the Lemma 5 Player-2 strategy (both even-$r$ and odd-$r$ on $G + K_1$, including the $r = 1$ base case on $P_3$) against all legal Player-1 moves under literal Definition 4.
   - **Theorem 3 / Exhaustive $n \le 7$ & Full-Graph $S_{3,4}$:** Independently verified exact $\mathcal{G}_2(G, \emptyset) = |V| \bmod 2$ on all $143$ connected graphs with $1 \le n \le 6$ (literal Definition 4) and exact $\mathcal{G}_2(G, \emptyset) = 1$ on all $853$ connected graphs with $n = 7$ (all $996$ total), verified $S_{3,4}$ is the unique $\mathcal{P}$-position among all $47$ trees on $n = 9$, and verified all $18$ Move-1 $\times$ all Move-3 branches on the full $9$-vertex $S_{3,4}$ graph under literal Definition 4.

---

## 4. Defects and Expository Notes

### Blocking Defects
**None.** Every main theorem (Theorems 1, 2, 3), supporting proposition (Proposition 1), and lemma (Lemmas 1–5) is mathematically valid and rigorously proved.

### Non-Blocking Expository Notes (`PROOF.md`)
- **N1 (`PROOF.md` line 91):** In the trivial empty-clause case, the parenthetical states $(K_2, k, \emptyset)$ is a $\mathcal{P}$-position for all $k \ge 2$ *"as Player 2 colors the second vertex with color $3 - c_1$"*. When $k \ge 3$ and $c_1 \ge 3$, $3 - c_1 \notin \{1, \dots, k\}$; this should simply say *"with any color $c_2 \in \{1, \dots, k\} \setminus \{c_1\}$"*. The claim itself is trivially true.
- **N2 (`PROOF.md` line 268, Lemma 5 base case $r = 1$):** Immediately after proving $y \leftarrow 3 - c(z)$ is legal, the next sentence states *"Thus $(G, c)$ and $(K_1, \emptyset)$ each have exactly one uncolored vertex and every move is legal on it; total moves $= 2$ (even), so Player 2 wins."* Literally, not every color is legal on $y$ (e.g., on $P_3$ with $c(0)=1, c(1)=2$, only $2 \leftarrow 1$ is legal while $2 \leftarrow 2$ is illegal). Since the preceding sentence already proved $y$ has a legal move, replacing *"and every move is legal on it"* with *"and at least one move is legal on each"* fixes the wording with zero change to the proof.
- **N3 (`PROOF.md` line 264, Lemma 5 Subcase 2):** Writing `3 - c(z)` slightly overloads $c$ for the post-Move-1 coloring $c_1$ (relevant when $z = x$).
- **N4 (`PROOF.md` lines 8, 17, 22, 74):** Minor phrasing polishes: line 8 *"polynomial in $|V| + |E| + k$"* refers to the constructed graph size rather than input size $|\Phi| + k$ (clarified accurately in Step 3.2 line 125); lines 17 & 22 *"explicit $O(|V| + |E|)$-time winning strategy"* means $O(|V| + |E|)$ time per move (as clarified on line 250, and choosing colors from $\{1, 2, 3\}$ avoids dependence on $k$); line 74's bound $\mathcal{G}_k(G, c) \le B$ follows directly from $\operatorname{mex}(S) \le |S| \le B$ without needing induction.

### Non-Blocking Docstring / Comment Notes (`verify.py`)
- **V1 (`verify.py` lines 10–11, 357–372):** The docstring says Lemma 1 is *"verified exhaustively over positive CNF formulas on odd $n \in \{1, 3\}$"* and line 357 mentions *"All $2^7 - 1 = 127$ nonempty families"*, whereas lines 360–372 check all $1$-, $2$-, and $3$-clause multisets on $n = 3$ ($7 + 28 + 84 = 119$, omitting $4$-to-$7$-clause formulas). Independent audit checked all $127$ nonempty subsets on $n = 3$ and all passed.
- **V2 (`verify.py` lines 27–28, 840–850):** `verify_lemma_5_strategy`'s docstring says *"via explicit P2 strategy"* / *"exhaustive strategy check"*, whereas its body invokes the exact Grundy (`weak_k_grundy`) and minimax (`weak_k_n_pos`) solvers rather than executing the explicit Lemma 5 move rule. Independent audit additionally simulated the explicit Lemma 5 strategy directly and confirmed it passes.
- **V3 (`verify.py` line 625):** `verify_invariant_j_strategy` memoizes A-turn states by `tuple(sorted(masks))` while `pick_b_move` breaks ties by color index. This is sound for certifying winning-strategy existence up to color permutation, and our independent audit also verified the un-memoized literal strategy directly.
