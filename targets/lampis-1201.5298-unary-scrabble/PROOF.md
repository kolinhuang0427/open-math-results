# Unary Scrabble Is PSPACE-Complete

*Self-contained proof. Verifier:* [verify.py](verify.py) *(Python standard library only, zero external dependencies).*

## Abstract

We resolve in the affirmative the open question posed by Lampis, Mitsou, and Sołtys in *"Scrabble is PSPACE-Complete"* (`arXiv:1201.5298v1`, `conclusions.tex:9–12`; *FUN 2012*, *LNCS* 7288, pp. 258–269, `doi:10.1007/978-3-642-30347-0_26`; *Journal of Information Processing* **23**(3):284–292, May 2015, `doi:10.2197/ipsjjip.23.284`, Section 5, p. 291): **Scrabble remains $\mathsf{PSPACE}$-complete over a unary alphabet $\Sigma = \{a\}$.** In fact, hardness holds simultaneously for a **two-word dictionary $\Delta = \{a^3, a^4\}$**, **rack size $k = 1$**, an **empty background** with **all maximal horizontal and vertical runs strictly in $\{1, 3, 4\}$** both initially and after every move, a **finite bag $\sigma_0 = a^{n^2}$**, **initial scores $(s^1, s^2) = (0, 3)$**, and **under all passing conventions** (no passing, any $m \ge 2$ consecutive-pass higher-score termination—including 2-pass, `formation.tex:383–388`'s 4-pass, and `karolina.tex:128`'s 6-pass—and the *JIP* 2015 3-consecutive-pass first-passer-loses rule).

The proof reduces from Planar Bipartite Max-Degree-$3$ Generalized Geography (Lichtenstein & Sipser, 1980) via an explicit, machine-verified kit of **8 finite gadgets** (411 total pre-placed tiles) embedded on an $O(|V|) \times O(|V|)$ grid at constant scale $M = 8192$ with a diagonal period-2 wire `W34E`. Every gadget preserves a global checkerboard parity invariant $((r + c) + \mathrm{bit}(\mathrm{phase})) \bmod 2$, under which the remaining 2-phase, 2-chirality, 2-turn, 4-direction, $\bmod\, 8$ position state space forms a single strongly-connected component of size $1024$ (and size $256$ $\bmod\, 4$, diameter $8$ with wires / $9$ gadgets only). A 3-quadrant `merge3q` gadget whose three ports exit into pairwise-disjoint quadrants (`NW`, `SW`, `NE`) eliminates port-overlap obstructions completely; wrapping all three ports with a 3-move odd chirality inverter produces `SUPER_MERGE`, whose revisit traps have even length ($6$ moves) and strictly trap the revisiting player. Throughout play, the active player is strictly behind in score on every turn, making passing strictly suboptimal under all rules.

---

## 1. Problem Statement, Primary-Source Semantics, and Scope

### 1.1 Verbatim Open Question and Rules

From Lampis, Mitsou, and Sołtys:

- **`arXiv:1201.5298v1`, `conclusions.tex:9–12`:**
  > "What is the minimum-size alphabet or dictionary for which the problem is still PSPACE-hard? In particular, does the problem become tractable when the alphabet contains just one letter, or is the complexity of placing the tiles on the board enough to make the problem hard?"

- ***Journal of Information Processing* 23(3), Section 5, p. 291 (`doi:10.2197/ipsjjip.23.284`):**
  > "Second, Theorem 4.1 proves the hardness of the game even when the alphabet size is constant. It would be interesting, though, to find the minimum value so that the problem remains PSPACE-hard. In particular, what happens when the alphabet contains just one letter? Does the problem become tractable in this case, or is the complexity of placing the tiles on the board enough to make the problem hard?"

- **`arXiv:1201.5298v1`, `defs.tex:35–120`:**
  > "We define a *Scrabble game* $\mathcal{S}$ to be an ordered quadruple $(\Sigma, \Delta, k, \mathcal{P}_0)$ where: $\Sigma$ is a finite *alphabet*, $\Delta \subset \Sigma^*$ is a finite *dictionary*, $k \in \mathbb{N}$ is the size of the rack and $\mathcal{P}_0$ is the initial position of the game, defined as below."
  >
  > "A *position* $\mathcal{P}$ in a scrabble game is an ordered septuple $(\mathbf{B}, \sigma, t, r^1, r^2, s^1, s^2)$, where $\mathbf{B} \in \mathbf{M}_{n \times n}(\Sigma)$ is the *board*, $\sigma \in \Sigma^*$ is a sequence of lettered tiles called the *bag*, $t \in \{1, 2\}$ is the number of the active player, $r^i$, where $i \in \{1, 2\}$, are multisets with symbols from $\Sigma$ denoting the contents of the rack of the first and the second player respectively and $s^i \in \mathbb{N}$, where $i \in \{1, 2\}$, are the scores of the first and the second player respectively."
  >
  > "A proper play uses any number of the player's tiles from the rack to form a single continuous word (*main word*) on the board, reading either left-to-right or top-to-bottom. The main word must either use the letters of one or more previously played words, or else have at least one of its tiles horizontally or vertically adjacent to an already played word. If words other than the main word are newly formed by the play, they are scored as well, and are subject to the same criteria for acceptability. All the words thus formed must belong to the dictionary. After forming a proper play, the sum of the lengths of all words formed is added to the active player's points, letters used are removed from the player's rack and the rack is refilled up to $k$ letters (or less, if $|\sigma_i| < k$) with the appropriate number of letters forming the prefix of $\sigma_i$."
  >
  > "A play $\pi = \mathcal{P}_1 \dots \mathcal{P}_l$ is *finished* if player $l + 1 \bmod 2$ is unable to form a proper play, or if $\sigma_l = \varepsilon$ (i.e. the bag is empty). The *winner* of a finished play is the player with the greater number of points (draws are possible)."

- **Passing conventions (`arXiv:1201.5298v1`, `formation.tex:383–388`, `karolina.tex:128`, and *JIP* 2015, p. 285):**
  In `formation.tex:383–388`, the authors write: *"If she chooses to pass, the other player may also pass. Repeating this a second time ends the game, according to standard Scrabble rules."* (i.e., $4$ consecutive passes—two full rounds—ending with the higher score winning; `karolina.tex:128` specifies *"6-th pass in a row"* with higher score winning). In *JIP* 2015 (Section 2, p. 285), passing three times in a row ends the game with the player who passed first losing, and Definition 2.4 omits the $\sigma_l = \varepsilon$ termination clause (which is moot here because $\sigma_0 = a^{n^2}$ exceeds the number of empty cells on the $n \times n$ board and therefore never empties).

- **Companion draft remark on initial boards (`arXiv:1201.5298v1`, `karolina.tex:89–91`):**
  > "We also assume that the initial position may contain words, which are not in the dictionary. It is a reasonable assumption, because in a standard Scrabble game a malformed word may stay on the board if the opponent does not challenge it. It is nevertheless quite easy to get rid of this assumption, but it is technical and we will not show it in this paper."

### 1.2 Exact Parameters and Scope Boundaries

We prove the following main theorem:

**Theorem 1.** *Determining whether Player 1 has a winning strategy in deterministic Scrabble is $\mathsf{PSPACE}$-complete even when restricted to*
$$\Sigma = \{a\}, \qquad \Delta = \{a^3, a^4\}, \qquad k = 1, \qquad r^1_0 = r^2_0 = \{a\}, \qquad \sigma_0 = a^{n^2}, \qquad (s^1_0, s^2_0) = (0, 3),$$
*where the initial board $\mathbf{B}_0$ has empty background (no blocked or non-letter cells), every maximal horizontal or vertical run of tiles on the board has length strictly in $\{1, 3, 4\}$ both initially and after every move, and every move forms at least one run of length $3$ or $4$. Hardness holds identically with passing forbidden, with $m$-consecutive-pass higher-score termination for every integer $m \ge 2$ (covering $m = 2$, `formation.tex:383–388`'s $m = 4$, and `karolina.tex:128`'s $m = 6$), and with the JIP 2015 3-consecutive-pass rule (first passer loses).*

**Transparent caveats on model assumptions:**
1. *Isolated initial length-$1$ tiles:* While zero malformed words (runs of length $2$ or $\ge 5$) appear on $\mathbf{B}_0$ or after any move, both straight `W34E` wire segments and $7$ of the $8$ vertex/routing gadgets contain isolated length-$1$ `a` tiles (`start`: $6$, `sink`: $0$, `turn_r`: $7$, `parity_5`: $9$, `chir_odd`: $16$, `chir_even`: $11$, `split`: $15$, `merge3q`: $33$). Under standard Scrabble and Definition 2.1 of both `arXiv:1201.5298v1` (`defs.tex:57`) and *JIP* 2015 (where $\mathbf{B}_0$ is an arbitrary matrix over $\Sigma$ with empty cells and single tiles are not words; indeed Lampis, Mitsou, and Sołtys's own `formation.tex:213` places isolated single tiles on $\mathbf{B}_0$; see also `karolina.tex:89–91`), isolated pre-placed `a` tiles are valid. Note that `defs.tex:94–95` states a proper play must *"either use the letters of one or more previously played words, or else have at least one of its tiles horizontally or vertically adjacent to an already played word"*, and *JIP* 2015 omits the `karolina.tex:89–91` sentence on malformed initial words; if a stricter variant additionally demanded that every pre-placed tile belong to an initial length-$\ge 3$ word, an additional padding argument would be needed.
2. *No connectedness requirement:* Neither `arXiv:1201.5298v1` Definition 2.1 nor *JIP* 2015 Definition 2.1 requires the initially occupied squares of $\mathbf{B}_0$ to be connected. (In fact, every instance produced by our reduction is a collection of pre-placed tiles in $\mathbf{M}_{n \times n}(\{a\})$ modeling the planar graph layout, though individual `W34E` tiles are non-adjacent.)
3. *Initial scores:* $(s^1_0, s^2_0) = (0, 3)$ are part of the position tuple per Definition 2.1 (and $(0, 3)$ is fixed, independent of the input graph; if $(0, 0)$ were demanded, a 2-turn forced preamble—e.g., Player 1 scoring $3$ or $4$ and Player 2 scoring $6$ or $7$—would be needed to reach scores with $s^2 - s^1 = 3$ and Player 1 to move).
4. *Dictionary size:* $\Delta = \{a^3, a^4\}$ has $|\Delta| = 2$. Whether $|\Delta| = 1$ (e.g., $\Delta = \{a^3\}$) or $k > 1$ with $|\Sigma| = 1$ admits a polynomial-time algorithm or remains $\mathsf{PSPACE}$-complete is left open.
5. *$\mathsf{PSPACE}$ membership:* Each play places at least one tile on an empty cell of the $n \times n$ board and never removes tiles, so any non-repeating play terminates in at most $n^2$ tile placements. Under the no-pass and $m$-pass rules, the winning player can be computed by alternating depth-first minimax search in polynomial space (and under the 3-pass rule, Lemma 2 below shows the winner agrees with the no-pass value whenever no infinite pass loop is beneficial).

---

## 2. Preliminary Lemmas: Decoupling, Passing, and Wire Geometry

For any set of occupied cells $T \subseteq \mathbb{Z}^2$, a single-tile move at an empty cell $p = (r, c) \notin T$ is **legal** (under $\Sigma = \{a\}$, $\Delta = \{a^3, a^4\}$, $k = 1$) if and only if the maximal horizontal run length $h_T(p)$ and maximal vertical run length $v_T(p)$ of $T \cup \{p\}$ through $p$ satisfy
$$h_T(p) \in \{1, 3, 4\}, \qquad v_T(p) \in \{1, 3, 4\}, \qquad \text{and} \qquad \max\bigl(h_T(p), v_T(p)\bigr) \ge 3.$$
Its score is $\mathrm{sc}_T(p) = h_T(p)\cdot \mathbf{1}_{h_T(p) > 1} + v_T(p)\cdot \mathbf{1}_{v_T(p) > 1} \in \{3, 4, 6, 7, 8\}$. Since $r^1 = r^2 = \{a\}$ and $|\sigma_0| = n^2$, the rack refills to $\{a\}$ after every placement.

**Lemma 1 ($L_1 \ge 3$ Decoupling).** *Let $A, B \subseteq \mathbb{Z}^2$ satisfy $\|a - b\|_1 \ge 3$ for all $a \in A$ and $b \in B$. Then:*
1. *Every maximal horizontal or vertical run of $A \cup B$ is a maximal run of $A$ alone or of $B$ alone.*
2. *The set of legal single-tile moves on $A \cup B$ is the disjoint union of the legal single-tile moves on $A$ and on $B$, with identical scores.*
3. *If $p$ is a legal move on $A$, then $(A \cup \{p\}) \cup B$ maintains the same decomposition of runs and moves as long as $\|p - b\|_1 \ge 3$ for all $b \in B$.*

*Proof.* For any cell $p \in \mathbb{Z}^2$, if $\|p - a\|_1 \le 1$ and $\|p - b\|_1 \le 1$ for some $a \in A, b \in B$, then $\|a - b\|_1 \le \|a - p\|_1 + \|p - b\|_1 \le 2$, contradiction. Hence no cell (occupied or empty) is orthogonally adjacent to both $A$ and $B$. Thus no run can contain cells of both $A$ and $B$, and for any empty $p$ orthogonally adjacent to $A$, all cells of $B$ lie outside the contiguous runs of $(A \cup B) \cup \{p\}$ through $p$, so $h_{A \cup B}(p) = h_A(p)$ and $v_{A \cup B}(p) = v_A(p)$. $\square$

**Lemma 2 (Passing Invariance).** *Consider a finite tile-placement game $\mathcal{G}$ (with finite board $B_0$ and unlimited refill $\sigma_0 = a^{n^2}$) with score difference $d = s^1 - s^2$. Suppose that in every reachable position from $\mathcal{P}_0$ (including terminal stuck positions with no legal tile moves), Player 1 satisfies $d < 0$ whenever it is Player 1's turn, and Player 2 satisfies $d > 0$ whenever it is Player 2's turn. Then the minimax winner of $\mathcal{G}$ is identical under:*
- *(i) no passing allowed,*
- *(ii) $m$-consecutive-pass higher-score termination for any fixed integer $m \ge 2$ ($m$ consecutive passes end the game, higher score wins—covering $m = 2$, `formation.tex:383–388`'s $m = 4$, and `karolina.tex:128`'s $m = 6$), and*
- *(iii) 3-pass termination (three consecutive passes end the game, first passer loses).*

*Proof.* For rule (ii), we argue by backward induction on the lexicographic pair `(empty cells remaining, m - 1 - cp)` where `cp ∈ {0, 1, ..., m - 1}` counts consecutive passes. For rule (iii), use the same induction with $m = 3$. Let $V_{\mathrm{np}}(\mathcal{P}) \in \{+1, -1\}$ be the no-pass winner from position $\mathcal{P}$ ($+1$ for Player 1, $-1$ for Player 2). Because the active player has $d \neq 0$ even when stuck, draws are impossible.

For the base case at a stuck position (no legal tile moves from $\mathcal{P}$), the active player $p$ is strictly behind, so $p$ loses under (i). Under (ii), passing at `cp = m - 1` ends the game immediately with $p$ strictly behind (losing); for `cp < m - 1`, passing hands the turn to opponent $3 - p$ at `cp + 1` (with $p$ still stuck), and by induction on `m - 1 - cp`, $3 - p$ wins by passing back (either ending the game immediately at `cp + 1 = m - 1` with $3 - p$ ahead, or returning to $p$ at `cp + 2` where $p$ is still stuck and loses by induction). Under (iii), at `cp = 2` passing loses immediately as first passer, at `cp = 1` passing reaches `cp = 2` where $3 - p$ loses, and at `cp = 0` passing allows $3 - p$ to pass back to `cp = 2` where $p$ has no tile move and must pass a third time (losing as first passer).

For the inductive step (some legal tile move exists), let $p$ be the active player at $\mathcal{P}$.
- Under rule (ii), assume by induction on `(empty cells, m - 1 - cp)` that every tile move leads to its no-pass value (resetting `cp = 0` with one fewer empty cell) and that from the same board $\mathcal{P}$ any larger `cp` also has value $V_{\mathrm{np}}(\mathcal{P})$. If some legal tile move wins for $p$, $p$ plays it without passing; otherwise every tile move loses for $p$, and passing yields `cp + 1` (at `cp = m - 1` ending the game immediately with $p$ strictly behind and losing; at `cp < m - 1`, by induction on `m - 1 - cp`, the opponent $3 - p$ wins either by passing back immediately at `cp + 1 = m - 1` or from the same board $\mathcal{P}$ at `cp + 1`, where $V_{\mathrm{np}}(\mathcal{P})$ is a win for $3 - p$).
- Under rule (iii), assume by induction on `(empty cells, 2 - cp)` that every tile move leads to its no-pass value $V_{\mathrm{np}}$. At `cp = 0`: if some legal tile move wins for $p$, $p$ plays it (resetting `cp = 0` with one fewer empty cell); otherwise every tile move loses for $p$, and passing (`cp = 1`) allows $3 - p$ to pass back (`cp = 2`), from which $p$ must either pass a 3rd time (losing immediately as first passer) or play a tile move from the same board $\mathcal{P}$ (all losing by induction). Hence the value equals $V_{\mathrm{np}}(\mathcal{P})$. $\square$

*(Remark: In our reduction, every position in optimal play—and every reachable position on any valid board—satisfies $d < 0$ for Player 1 and $d > 0$ for Player 2, as explicitly checked at every move of every gadget and end-to-end instance.)*

**Lemma 3 (The `W34E` Diagonal Wire).** *Define the infinite diagonal wire $W \subseteq \mathbb{Z}^2$ by*
$$(r, c) \in W \iff \begin{cases} c - r \in \{-1, 1, 5\} & \text{if } r \equiv 0 \pmod 2, \\ c - r \in \{-3, 1, 3\} & \text{if } r \equiv 1 \pmod 2. \end{cases}$$
*Then:*
1. *$W$ is supported on $|c - r| \le 5$, invariant under translation by $(2, 2)$, and every maximal horizontal or vertical run of $W$ has length $1$.*
2. *Starting from a `start` gadget at $(0, 0)$ (or a properly terminated incoming port gadget), legal forward moves follow the unique deterministic sequence $(2t, 2t) \to (2t, 2t+2) \to (2t+2, 2t+2)$ for $t = 0, 1, 2, \dots$.*
3. *Every move scores exactly $7$ (horizontal length $3$ + vertical length $4$ on $(2t, 2t)$ and $(2t, 2t+2)$), preserves $d \in \{-5, -4, -3, -2, -1\}$ on Player 1's turn and $d \in \{+2, +3, +4, +5, +6\}$ on Player 2's turn, preserves the turn-pair phase, and maintains all runs in $\{1, 3, 4\}$.*

*Proof.* Verify directly on a single $(2, 2)$ fundamental period:
- **Pairwise non-adjacency (all runs length $1$):** Within each even row, $c - r \in \{-1, 1, 5\}$ has pairwise gaps $\ge 2$; within each odd row, $c - r \in \{-3, 1, 3\}$ has pairwise gaps $\ge 2$. Between even row $r$ and odd row $r + 1$, the shifted offset $(c_1 - r) - 1$ takes values in $\{-2, 0, 4\}$, disjoint from $\{-3, 1, 3\}$; between odd row $r$ and even row $r + 1$, $(c_1 - r) - 1 \in \{-4, 0, 2\}$, disjoint from $\{-1, 1, 5\}$. Thus no two tiles of $W$ are orthogonally adjacent, so every maximal run of $W$ has length $1$.
- **Forced score-$7$ step at $(2, 2)$** (given $(0, 2)$ played): horizontal neighbors are $(2, 1), (2, 3) \in W$ with $(2, 0), (2, 4)$ empty ($h = 3$); vertical neighbors are $(-1, 2), (1, 2) \in W$ and played $(0, 2)$, with $(-2, 2), (3, 2)$ empty ($v = 4$). Total score $= 3 + 4 = 7$.
- **Forced score-$7$ step at $(2, 4)$** (given $(2, 2)$ played): horizontal neighbors are $(2, 1), (2, 3) \in W$ and played $(2, 2)$, with $(2, 0), (2, 5)$ empty ($h = 4$); vertical neighbors are $(1, 4), (3, 4) \in W$ with $(0, 4), (4, 4)$ empty ($v = 3$). Total score $= 4 + 3 = 7$.
- **Uniqueness and phase preservation:** Every other empty cell orthogonally adjacent to the newly filled tile forms a forbidden run length ($2$ or $\ge 5$), leaving the unique forward move $(2t, 2t + 2)$ (and symmetrically $(2t + 2, 2t + 2)$). Exhaustive uniqueness is verified on every wire in [verify.py](verify.py). Because every move scores $7$, alternating $P_1, P_2$ maps $(P_1, d) \mapsto (P_2, d + 7) \mapsto (P_1, d)$, preserving $d \in \{-5, \dots, -1\}$ on $P_1$'s turn and $d \in \{2, \dots, 6\}$ on $P_2$'s turn. $\square$

### 2.1 Eight Orientations (`D_4`)

The dihedral group $D_4$ acts on $\mathbb{Z}^2$ by `xform_for(dir_idx, chir)`: first optionally transpose $(r, c) \mapsto (c, r)$ when `chir = 1`, then apply $90^\circ$ clockwise rotation $(r, c) \mapsto (c, -r)$ `dir_idx` times ($\mathrm{dir\_idx} \in \{0, 1, 2, 3\}$ representing `SE`, `SW`, `NW`, `NE`). All 8 orientations preserve horizontal/vertical runs, maximal run lengths, legal moves, and scores identically. Explicitly:

| `dir_idx` | `chir = 0` | `chir = 1` | Wire `(2, 2)` world step |
|---|---|---|---|
| `0` (`SE`) | `SE`: $(r, c) \mapsto (r, c)$ | `SE_T`: $(r, c) \mapsto (c, r)$ | $(+2, +2)$ |
| `1` (`SW`) | `SW`: $(r, c) \mapsto (-c, r)$ | `SW_r`: $(r, c) \mapsto (r, -c)$ | $(+2, -2)$ |
| `2` (`NW`) | `NW`: $(r, c) \mapsto (-r, -c)$ | `NW_T`: $(r, c) \mapsto (-c, -r)$ | $(-2, -2)$ |
| `3` (`NE`) | `NE`: $(r, c) \mapsto (c, -r)$ | `NE_r`: $(r, c) \mapsto (-r, c)$ | $(-2, +2)$ |

---

## 3. The 8-Gadget Kit and Exact Transition Automaton

We track two score-difference **phases**:
$$\text{Phase } A:\; (P_1:\, d = -3,\; P_2:\, d = +4), \qquad \text{Phase } B:\; (P_1:\, d = -5,\; P_2:\, d = +2).$$
Note that on a `W34E` wire, `P1` at $d = -3$ and `P2` at $d = +4$ alternate directly (`-3 + 7 = +4`, `+4 - 7 = -3`), and `P1` at $d = -5$ and `P2` at $d = +2$ alternate directly (`-5 + 7 = +2`, `+2 - 7 = -5`).

All 8 finite gadgets (exact integer coordinates listed verbatim in Appendix A and embedded identically in [verify.py](verify.py)) occupy local coordinates inside $[-11, 8] \times [-11, 9]$, contain **411 tiles in total**, and maintain all maximal runs strictly in $\{1, 3, 4\}$ when attached to `W34E` port wires. Define the port transition from a gadget's input tile `in` to the first standard wire step `w22 = out + inv(2, 2)` after its output origin `out`:

| Gadget | Tiles | Local bbox (`r`, `c`) | `d(w22 - in)` | Exact score sequence (`in` $\to$ `w22`) | Valid transitions `(Phase, Turn)` |
|---|---:|---|---:|---|---|
| `start` | 24 | `[-4..1]`, `[-2..6]` | — | launches `SE(0, 0)` `wr >= 2` | starts `(P1, A)` at $(s^1, s^2) = (0, 3)$ |
| `sink` | 32 | `[-1..3]`, `[-5..5]` | 1 | `[8]`, then `{}` | accepts `A` or `B`; mover playing `8` wins ($P_1$: $+5$ or $+3$; $P_2$: $-4$ or $-6$) |
| `turn_r` | 35 | `[-3..7]`, `[-6..5]` | 3 (odd) | `[4, 6, 7]`, offset `(0, 1)` | `P1: A -> B(P2)`, `P2: B -> A(P1)`, dir $\pm 1$ |
| `parity_5` | 51 | `[-3..5]`, `[-4..8]` | 6 (even) | `[4, 6, 7, 7, 7, 7]`, offset `(4, 3)` | `P1: A -> B(P1)`, `P2: B -> A(P2)` |
| `chir_odd` | 50 | `[-5..7]`, `[-6..7]` | 3 (odd) | `[7, 7, 7]`, offset `(0, 2)` | `P1: A <-> P2: A`, `P1: B <-> P2: B`, flips `chir` |
| `chir_even` | 75 | `[-5..8]`, `[-6..9]` | 4 (even) | `[7, 4, 6, 7]`, offset `(1, 2)` | `P2: A -> B(P2)`, `P1: B -> A(P1)`, flips `chir` |
| `split` | 45 | `[-7..7]`, `[-5..7]` | 5 (odd) | `[4, 6, 7, {7, 7}, 7]` | `in=SE_T(-1,-2)`, `out1=NE_r(-2,0)`, `out2=SE(2,0)`; `P1: A -> B(P2)` ($P_2$ chooses at step 3), `P2: B -> A(P1)` ($P_1$ chooses at step 3) |
| `merge3q` | 99 | `[-11..5]`, `[-11..8]` | 10 (raw) | `s1=[7,7,4,3,3,6,7,7,7,7]`, `s2=[7,7,7,7,4,6,7,7,7,7]` (alt sum $-2$); raw `r2=[7,7,7]`, `r1=[7,7,4]` | `in1=SE(-3,-3)` (`NW`), `in2=NE_r(4,-4)` (`SW`), `out=NE_r(0,1)` `wr >= 4` (`NE`) |

*Pass-safety check on every routing gadget and `split` (hand-checkable in one line each):*
- `turn_r` `[4, 6, 7]`: from `P1: -3` $\to +1$ (`P2`) $\to -5$ (`P1`) $\to +2$ (`P2`, Phase $B$); from `P2: +2` $\to -2$ (`P1`) $\to +4$ (`P2`) $\to -3$ (`P1`, Phase $A$).
- `parity_5` `[4, 6, 7, 7, 7, 7]`: from `P1: -3` $\to +1$ $\to -5$ $\to +2$ $\to -5$ $\to +2$ $\to -5$ (`P1`, Phase $B$); from `P2: +2` $\to -2$ $\to +4$ $\to -3$ $\to +4$ $\to -3$ $\to +4$ (`P2`, Phase $A$).
- `chir_odd` `[7, 7, 7]`: preserves $d$ magnitude, flips turn and chirality on both Phase $A$ and Phase $B$.
- `chir_even` `[7, 4, 6, 7]`: from `P2: +4` $\to -3$ (`P1`) $\to +1$ (`P2`) $\to -5$ (`P1`) $\to +2$ (`P2`, Phase $B$); from `P1: -5` $\to +2$ (`P2`) $\to -2$ (`P1`) $\to +4$ (`P2`) $\to -3$ (`P1`, Phase $A$).
- `split` `[4, 6, 7, {7, 7}, 7]`: from `P1: -3` $\to +1$ (`P2`) $\to -5$ (`P1`) $\to +2$ (`P2` **chooses** between `out1` and `out2`, both scoring $7$) $\to -5$ (`P1`) $\to +2$ (`P2`, Phase $B$); symmetrically from `P2: +2` $\to -2$ (`P1`) $\to +4$ (`P2`) $\to -3$ (`P1` **chooses**) $\to +4$ (`P2`) $\to -3$ (`P1`, Phase $A$).

*(Direction rotation of `turn_r`: for `chir = 0`, `dir -> (dir + 1) mod 4`, clockwise `SE -> SW -> NW -> NE -> SE`; for `chir = 1`, `dir -> (dir - 1) mod 4`, counterclockwise `SE_T -> NE_r -> NW_T -> SW_r -> SE_T`.)*

### 3.1 The Disjoint 3-Quadrant `SUPER_MERGE` Gadget

The raw `merge3q` gadget places its three ports in **three distinct quadrants**:
- `in1 = SE` at $(-3, -3)$ (entering from the `NW` quadrant, `wr <= -2`),
- `in2 = NE_r` at $(4, -4)$ (entering from the `SW` quadrant, `wr <= -2`),
- `out = NE_r` at $(0, 1)$ (exiting into the `NE` quadrant, `wr >= 4`).

Pairwise Manhattan separation of its port stubs over $|w_r| \in [10, 40]$ is verified as $d_{12} = 28$, $d_{1o} = 19$, $d_{2o} = 43$ (and grows linearly as $|w_r| \to \infty$, since the rays point into distinct quadrants `NW`, `SW`, `NE`).

On `merge3q` alone, both revisit traps have odd length ($3$ moves: `r2 = [7, 7, 7]`, `r1 = [7, 7, 4]`), which would trap the *opponent* instead of the revisiting player. Wrapping **all three ports** of `merge3q` (placed at `(0, 0)`) with `chir_odd` across wire gaps of length `10`:
- `in1`: `wire(SE, (-3, -3), -10..-2)` + `chir_odd` in orientation `xform_for(0, 1)` at `(-17, -15)`, outer port **`in1 = SE_T(-17, -15)`** (`NW`),
- `in2`: `wire(NE_r, (4, -4), -10..-2)` + `chir_odd` in orientation `xform_for(3, 0)` at `(18, -16)`, outer port **`in2 = NE(18, -16)`** (`SW`),
- `out`: `wire(NE_r, (0, 1), 4..12)` + `chir_odd` in orientation `xform_for(3, 1)` at `(-14, 15)`, outer port **`out = NE(-14, 17)`** (`NE`),

yields the composite **`SUPER_MERGE`** macro-gadget (`411` tiles including 10-step outer stubs, all runs in $\{1, 3, 4\}$, zero internal legal moves; the only base moves are the two open outer input ends `(-27, -25):3` and `(28, -26):3`). Outer stub Manhattan separation for $|w_r| \in [10, 40]$ is $d_{12} = 46$, $d_{1o} = 53$, $d_{2o} = 99$.

**Verified `SUPER_MERGE` invariants (both branches, both players):**
1. **First visit (`in1 -> w22` or `in2 -> w22`):** exactly **`35` moves (odd)** along both branches, every move strictly behind for the mover:
   - Entering on `P1` at Phase $B$ ($d = -5$) exits at `w22` on **`P2`, Phase $A$ ($d = +4$)**.
   - Entering on `P2` at Phase $A$ ($d = +4$) exits at `w22` on **`P1`, Phase $B$ ($d = -5$)**.
   - In both cases, all internal exit-throat tiles of `merge3q` and `out` are filled by the first visit, sealing the exit permanently while leaving the unused input's `chir_odd` + 3-move trap intact.
2. **Revisit (`in2` after `in1`, or `in1` after `in2`):** the outer `chir_odd` (`3` moves) concatenates with the raw `3`-move trap into **`6` moves (even)**, trapping the *entering* player strictly behind:
   - `P1` enters `rev2` (after `B1`) at $-5$: `[7, 7, 7, 7, 7, 7]` $\implies$ `P1` stuck at $d = -5$ (`P1` loses).
   - `P1` enters `rev1` (after `B2`) at $-5$: `[7, 7, 7, 7, 7, 4]` $\implies$ `P1` stuck at $d = -2$ (`P1` loses).
   - `P2` enters `rev2` (after `B1`) at $+4$: `[7, 7, 7, 7, 7, 7]` $\implies$ `P2` stuck at $d = +4$ (`P2` loses).
   - `P2` enters `rev1` (after `B2`) at $+4$: `[7, 7, 7, 7, 7, 4]` $\implies$ `P2` stuck at $d = +1$ (`P2` loses).

*(Note on `SUPER_MERGE` and `split` cyclic port orientations:* in `SUPER_MERGE`, `in1` (`NW`) and `in2` (`SW`) lie $90^\circ$ apart with `out` (`NE`) opposite `in2`; in `split`, `out1` (`NE`) and `out2` (`SE`) lie $90^\circ$ apart with `in` (`NW`) opposite `out2`. Applying $D_4$ rotations and reflections—together with swapping the two interchangeable same-role ports—realizes **all $16$ asymmetric-T ("Type I")** directed degree-3 port triples, verified explicitly in [verify.py](verify.py). Symmetric-T ("Type II") vertices, where the two same-role ports lie $180^\circ$ apart, are eliminated beforehand by a local 2-bend reroute on a $3\times$-scaled grid in Section 5.2.)

---

## 4. Global Checkerboard Invariant, SCC Closure, and Basis Jogs

Consider the core routing state space
$$S_m = \{A, B\} \times \{0, 1\} \times \{1, 2\} \times \{0, 1, 2, 3\} \times (\mathbb{Z}/m\mathbb{Z})^2$$
for $m \in \{4, 8\}$, recording `(phase, chir, turn, dir, r mod m, c mod m)`. Define the parity bit $\mathrm{bit}(A) = 0$, $\mathrm{bit}(B) = 1$, and the checkerboard coset
$$\mathrm{coset}(s) = \bigl((r + c) + \mathrm{bit}(\mathrm{phase})\bigr) \bmod 2.$$

**Lemma 4 (Checkerboard Invariant and Strong Connectivity).**
1. *Every routing primitive (`WIRE`, `turn_r`, `parity_5`, `chir_odd`, `chir_even`) and both degree-3 vertex gadgets (`split`, `SUPER_MERGE`) preserve $\mathrm{coset}(s)$ identically.*
2. *Let $\mathcal{C}_0^{(m)} = \{s \in S_m : \mathrm{coset}(s) = 0\}$ ($|\mathcal{C}_0^{(4)}| = 256$, $|\mathcal{C}_0^{(8)}| = 1024$). Under the transition graph generated by `{WIRE, turn_r, parity_5, chir_odd, chir_even}`, $\mathcal{C}_0^{(4)}$ is a single strongly-connected component of diameter $8$ (and diameter $9$ using only the four gadgets without `WIRE`), its rigid $(0, 1)$-translate $\mathcal{C}_1^{(4)}$ is likewise a single strongly-connected component of size $256$, and $\mathcal{C}_0^{(8)}$ is a single strongly-connected component of size $1024$.*

*Proof.* Part 1 is immediate by inspecting $\Delta(r + c) \bmod 2$ vs. $\Delta\,\mathrm{bit}(\mathrm{phase}) \bmod 2$:
- `WIRE` $(2, 2)$: $0 = 0$; `chir_odd` $(0, 2)$: $0 = 0$.
- `turn_r` $(0, 1)$: $1 = 1$; `parity_5` $(4, 3)$: $1 = 1$; `chir_even` $(1, 2)$: $1 = 1$.
- `split`: `in` $(-1, -2)$ has sum $-3 \equiv 1$; both `out1` $(-2, 0)$ and `out2` $(2, 0)$ have sum $\equiv 0$; phase flips ($1 = 1$).
- `SUPER_MERGE`: `in1` $(-17, -15)$ has sum $-32 \equiv 0$; `in2` $(18, -16)$ has sum $+2 \equiv 0$; `out` $(-14, 17)$ has sum $+3 \equiv 1$; phase flips ($1 = 1$).

*(And rotating/reflecting any gadget preserves $(r + c) \bmod 2$, since $(r, c) \mapsto (c, r)$ and $(r, c) \mapsto (c, -r)$ both preserve $r + c \pmod 2$!)* Part 2 is verified exhaustively by BFS in [verify.py](verify.py) (all $256$ starting states in $\mathcal{C}_0^{(4)}$ reach all $256$ states; all $4$ corner coset representatives reach all $256$ states in $\mathcal{C}_1^{(4)}$; and $u_0 = (A, 0, 1, \mathrm{SE}, 0, 0)$ reaches all $1024$ states in $\mathcal{C}_0^{(8)}$; note `coset 0` is closed under $D_4$!). $\square$

### 4.1 Explicit Monotonic `SE` Corridor Connector (`M = 8192`)

Let $u_0 = (A, 0, 1, \mathrm{SE}, 0, 0) \in \mathcal{C}_0^{(8)}$, and fix wire step length $w_\ell = 24 \equiv 0 \pmod 8$ between consecutive gadgets in every adapter and basis block (leaving wire ranges `wr = 2..22`, whose tile offset `inv(24, 24)` is always $\equiv (0, 0) \pmod 8$).

**Lemma 5 (Universal `SE` Corridor Connector).** *Let $s_1 = (\mathrm{ph}_1, \mathrm{ch}_1, t_1, \mathrm{SE}, r_1, c_1)$ and $s_2 = (\mathrm{ph}_2, \mathrm{ch}_2, t_2, \mathrm{SE}, r_2, c_2)$ be any two `SE`-directed states in $\mathcal{C}_0^{(8)}$ located at positions $(r_1, c_1), (r_2, c_2) \in \mathbb{Z}^2$ satisfying*
$$r_2 - r_1 + c_2 - c_1 \in [7832, 8552] \qquad \text{and} \qquad |(r_2 - r_1) - (c_2 - c_1)| \le 360.$$
*Then there exists a collision-free, non-self-crossing chain of gadgets and `W34E` wires connecting $s_1$ at $(r_1, c_1)$ to $s_2$ at $(r_2, c_2)$ such that:*
1. *all runs remain strictly in $\{1, 3, 4\}$ initially and at every move, with unique forced moves and mover strictly behind at every step;*
2. *every non-adjacent pair of gadgets/wires inside the chain (index separation $j \ge i + 2$ on initial tiles) has initial $L_1$ distance $\ge 3$; every local `wire-gadget-wire` junction ($j = i + 2$, flanking a single `turn_r` gadget, where played tiles can reach $L_1 = 2$) is verified directly by live forced simulation (`0` leaks across all $512$ adapters and $41$ assembled connectors), and every pair separated by at least one gadget ($j \ge i + 3$) maintains `initial ∪ played` $L_1 \ge 5 \ge 3$; and*
3. *every tile of the chain lies inside the slab $|(r - r_1) - (c - c_1)| \le 1300$ and $(r + c) \in [r_1 + c_1 - 50,\; r_2 + c_2 + 50]$.*

*By $90^\circ$ rotation invariance of $\mathcal{C}_0^{(8)}$, the identical bound holds along `SW`, `NW`, and `NE` corridors.*

*Proof.* We concatenate six blocks in order—always including **both** $J_{\mathrm{sw}}$ and $J_{\mathrm{ne}}$, with $2 \times J_{40}$ optional—separated by straight `SE` buffer wires of length $80$ (`4` buffers without $2 \times J_{40}$, `6` buffers with $2 \times J_{40}$, each shifting $(r + c)$ by $+160$ while leaving $(r - c)$ and the $\bmod\, 8$ state unchanged, keeping distinct blocks separated in $r + c$ by $\ge 74 \gg 3$):

1. **Prefix adapter $A_{\mathrm{rev}}(s_1 \to u_0)$:** Shortest BFS path in $\mathcal{C}_0^{(8)}$ using only directions $\{\mathrm{SE}, \mathrm{SW}, \mathrm{NE}\}$ (no `NW`) with $w_\ell = 24$. Exhaustively verified at tile level in `verify.py` for all $256$ `SE` states in $\mathcal{C}_0^{(8)}$: `bad = 0/256`, real tile-level non-adjacent $\min L_1 \ge 3$, length $\le 11$ gadgets, `tile_perp = 378`, `tile_r+c in [3..611]`, `hi_over = 49`, `lo_under = 0`.
2. **Optional parity shift $2 \times J_{40}$:** Define the fixed $10$-gadget `SE`$\to$`SW`$\to$`SE` block
$$J_{40} = [\text{turn\_r},\, \text{parity\_5},\, \text{chir\_odd},\, \text{parity\_5},\, \text{chir\_even},\, \text{parity\_5},\, \text{chir\_odd},\, \text{turn\_r},\, \text{parity\_5},\, \text{chir\_even}]$$
at $w_\ell = 24$. Verified live in `verify.py`: $u_0 \to u_0 + (260, -104)$, $(260, -104) \equiv (4, 0) \pmod 8$, non-adjacent $\min L_1 = 3$, unique forced trace of $294$ steps strictly behind, $r - c \in [-8, 377]$, $r + c \in [-37, 189]$. Thus two buffered copies $2 \times J_{40}$ map $u_0 \mapsto u_0 + (520, -208)$ with $(520, -208) = (8 \cdot 65,\, 8 \cdot (-26))$, shifting $p + q$ by $65 - 26 = 39 \equiv 1 \pmod 2$ while preserving $(r \bmod 8, c \bmod 8)$.
3. **Both transverse jogs $J_{\mathrm{sw}}(b)$ and $J_{\mathrm{ne}}(c)$:** Define the two fixed `SE`$\to$`SW`$\to$`SE` and `SE`$\to$`NE`$\to$`SE` blocks at $w_\ell = 24$ (always included so the $\bmod\, 8$ residue stays fixed regardless of which one absorbs the transverse offset):
   - $J_{\mathrm{sw}} = [\text{turn\_r},\, \text{parity\_5},\, \text{chir\_odd},\, \text{turn\_r},\, \text{parity\_5},\, \text{chir\_even},\, \text{chir\_odd},\, \text{chir\_even}]$: base displacement $(204, 52) \equiv (4, 4) \pmod 8$, non-adjacent $\min L_1 = 3$, $238$ forced steps, $r - c \in [-8, 166]$, $r + c \in [-37, 289]$. Adding $8b$ ($b \ge 0$) to its `SW` wire shifts the displacement by $b\cdot(8, -8)$ (verified at $b = 1$: $(212, 44)$).
   - $J_{\mathrm{ne}} = [\text{parity\_5},\, \text{chir\_odd},\, \text{turn\_r},\, \text{chir\_odd},\, \text{chir\_even},\, \text{parity\_5},\, \text{chir\_odd},\, \text{turn\_r},\, \text{chir\_odd},\, \text{chir\_even}]$: base displacement $(0, 256) \equiv (0, 0) \pmod 8$, non-adjacent $\min L_1 = 3$, $288$ forced steps, $r - c \in [-269, 12]$, $r + c \in [-37, 289]$. Adding $8c$ ($c \ge 0$) to its `NE` wire shifts the displacement by $c\cdot(-8, 8)$ (verified at $c = 1$: $(-8, 264)$).
4. **Suffix adapter $A_{\mathrm{fwd}}(u_0 \to s_2')$:** Define the shifted target
$$s_2' := \bigl(\mathrm{ph}_2, \mathrm{ch}_2, t_2, \mathrm{SE},\, (r_2 - 4) \bmod 8,\, (c_2 - 4) \bmod 8\bigr) \in \mathcal{C}_0^{(8)},$$
which stays in $\mathcal{C}_0^{(8)}$ (since $4 + 4 \equiv 0 \pmod 2$) and cancels $J_{\mathrm{sw}} \equiv (4, 4) \pmod 8$ identically. Exhaustively verified at tile level in `verify.py` for all $256$ `SE` states: `bad = 0/256`, non-adjacent $\min L_1 \ge 3$, length $\le 11$ gadgets, `tile_perp = 377`, `tile_r+c in [3..561]`, `hi_over = 49`, `lo_under = 0`.
5. **Straight `SE` length wire (matching `s2`'s chirality):** $80 + 8a$ ($a \ge 0$) final `SE`/`SE_T` wire length shifts displacement by $a\cdot(8, 8)$ ($\Delta(r + c) = 16a$, $\Delta(r - c) = 0$) while preserving $(r \bmod 8, c \bmod 8)$ and matching `s2`'s exact orientation.

*Exact lattice matching:* Assemble $A_{\mathrm{rev}}(s_1 \to u_0)$, $J_{\mathrm{sw}}(0)$, $J_{\mathrm{ne}}(0)$, $A_{\mathrm{fwd}}(u_0 \to s_2')$, and the four $80$-length buffer wires (without $2 \times J_{40}$). Because $A_{\mathrm{rev}}$, $J_{\mathrm{sw}} \equiv (4, 4)$, $J_{\mathrm{ne}} \equiv (0, 0)$, and $A_{\mathrm{fwd}}(s_2')$ match $(r_2 - r_1, c_2 - c_1) \pmod 8$ identically, the remaining vector $(r_2 - r_1, c_2 - c_1) - \Delta_0$ lies strictly in $(8\mathbb{Z})^2$, say $(8p, 8q)$. Include $2 \times J_{40}$ (and two additional $80$-length buffers) iff $p + q$ is odd; since $2 \times J_{40}$ shifts $(p, q)$ by $(65, -26)$ with $65 - 26 = 39$ odd, the updated residual $(8p', 8q') \in (8\mathbb{Z})^2$ has both $p' + q'$ and $p' - q'$ even. Set
$$a = \frac{p' + q'}{2}, \qquad (b, c) = \begin{cases} \bigl(\frac{p' - q'}{2},\, 0\bigr) & \text{if } p' \ge q', \\ \bigl(0,\, \frac{q' - p'}{2}\bigr) & \text{if } q' > p'. \end{cases}$$
Then $(8a, 8a) + b\cdot(8, -8) + c\cdot(-8, 8) = (8p', 8q')$, hitting $(r_2, c_2)$ **exactly** with matching `(phase, chir, turn, SE)`.

*Positivity and slab bounds:* Before adding $a$, all blocks plus six $80$-length buffer wires consume at most $562 + 312 + 256 + 256 + 512 + 960 = 2858$ in $\Delta(r + c)$ (and $b\cdot(8,-8), c\cdot(-8,8)$ preserve $r + c$). Thus $16a \ge 7832 - 2858 = 4974$, giving $a \ge 311 > 0$. Each buffer increases $r + c$ by $+160$, while the $(r + c)$-overshoots of $J_{40}$, $J_{\mathrm{sw}}$, and $J_{\mathrm{ne}}$ ($\le 33$ above / $37$ below) and of $A_{\mathrm{rev}}, A_{\mathrm{fwd}}$ (`hi_over = 49`, `lo_under = 0`) leave gap $\ge 160 - 49 - 37 = 74 \gg 3$ between distinct blocks and keep all tiles inside $[r_1 + c_1 - 50,\; r_2 + c_2 + 50]$.

For the transverse excursion $|(r - r_1) - (c - c_1)|$:
- Block 1 ($A_{\mathrm{rev}}$): $\le 378$ relative to $r_1 - c_1$.
- Block 2 ($2 \times J_{40}$): shifts $r - c$ by $+728$, with each $J_{40}$ inside $[-8, 377]$ relative to its entry (endpoint $364$, overshoot $\le 13$ above / $8$ below), reaching $\le 378 + 728 + 13 = 1119$.
- Block 3 ($J_{\mathrm{sw}}$ followed by $J_{\mathrm{ne}}$): $J_{\mathrm{sw}}$ shifts $r - c$ by $+152 + 16b$ (staying in $[-8, 166]$ relative to entry when $b = 0$, overshoot $\le 14$ above endpoint when $b > 0$), and $J_{\mathrm{ne}}$ shifts $r - c$ by $-256 - 16c$ (staying in $[-269, 12]$ relative to entry when $c = 0$, overshoot $\le 13$ below endpoint when $c > 0$), bringing $r - c$ to block 4's entry (within $\le 360 + 377 = 737$ of $r_1 - c_1$). If $c > 0$ ($b = 0$), $J_{\mathrm{sw}}$ peaks at $\le 1119 + 166 = 1285$ and $J_{\mathrm{ne}}$ decreases monotonically to $\ge -737 - 13 = -750$; if $b > 0$ ($c = 0$), $J_{\mathrm{sw}}$ increases monotonically from $\ge -1119$ to block 4's entry shifted by $+256$ ($\le 737 + 256 = 993$, overshoot $\le 14 \implies \le 1007$). In all cases $|(r - r_1) - (c - c_1)| \le 1285 \le 1300$.
- Buffer wires and straight `SE` wires keep $r - c$ constant. Block 4 (`A_fwd`) stays within internal excursion $\le 377$ relative to its entry, and its exit lies within $360$ of $r_1 - c_1$ (so its entry lies within $360 + 377 = 737$ of $r_1 - c_1$, and every interior tile of Block 4 satisfies $|(r - r_1) - (c - c_1)| \le 737 + 377 = 1114 \le 1300$; verified explicitly in `verify.py`). All bounds are also confirmed live (with `start` attached at $(r_1, c_1)$, `sink` at $(r_2, c_2)$, zero ignored moves, and every buffer seamlessly merged into its adjacent wire segment) across $41/41$ assembled connectors (`25` worst-case + `16` extremal pairs). $\square$

---

## 5. Reduction from Planar Bipartite Max-Degree-3 Generalized Geography

### 5.1 Source Problem and Preprocessing

By Lichtenstein and Sipser (1980, *J. Comput. Syst. Sci.* **21**(3):328–340), **Planar Bipartite Max-Degree-3 Generalized Geography (GG)** is $\mathsf{PSPACE}$-complete: given a finite planar bipartite directed graph $G = (V_1 \sqcup V_2, E)$ with total degree $\deg^-(v) + \deg^+(v) \le 3$ for every $v \in V$ and a start vertex $v_0 \in V_1$, Players 1 and 2 alternate moving a token along directed edges to unvisited vertices ($P_1$ leaves $V_1$, $P_2$ leaves $V_2$), and the first player with no legal move loses.

Apply $O(|V|)$-time game-preserving preprocessing covering every degree pair $(\deg^-, \deg^+)$ with $\deg^- + \deg^+ \le 3$:
1. Delete all incoming edges to $v_0$ (so $\deg^-(v_0) = 0$ and $\deg^+(v_0) \in \{0, 1, 2, 3\}$).
2. Remove all vertices unreachable from $v_0$ (so every $v \neq v_0$ has $\deg^-(v) \ge 1$).
3. Normalize $\deg^+(v_0)$:
   - If $\deg^+(v_0) = 0$, Player 1 loses immediately; output the constant losing instance `Inst1_START_TURN_SINK`.
   - If $\deg^+(v_0) = 1$, leave $v_0$ as type $(0, 1)$.
   - If $\deg^+(v_0) = 2$, leave $v_0$ as type $(0, 2)$ (realized by `START -> parity_5 -> chir_odd -> split(v_0)`, letting Player 1 choose the first outgoing edge at step 3 with $d = -3$ and exit on `(P1, A)` along both branches; verified live in `verify.py`, max coordinate $50 \le 80$).
   - If $\deg^+(v_0) = 3$, pick two outgoing edges $(v_0, w_1), (v_0, w_2)$ adjacent in the cyclic planar order around $v_0$ and replace them with a path $v_0 \to u_1 \to u_2$ together with $(u_2, w_1)$ and $(u_2, w_2)$, placing $u_1 \in V_2$ (type $(1, 1)$) and $u_2 \in V_1$ (type $(1, 2)$). This preserves planarity, bipartiteness, max degree $3$, and exact GG game value (moving $v_0 \to u_1$ forces $P_2$ to step $u_1 \to u_2$, returning the choice between $w_1$ and $w_2$ to $P_1$), while reducing $v_0$ to type $(0, 2)$.
4. Split every sink $v$ with $\deg^+(v) = 0$ and $\deg^-(v) \in \{2, 3\}$ into $\deg^-(v)$ separate $(1, 0)$ sinks (preserving planarity, bipartiteness, max degree $3$, and exact game value since play terminates immediately upon entering any sink).

Every vertex now has $(\deg^-, \deg^+) \in \{(0, 1), (0, 2)\}$ for the unique start vertex $v_0$, and $(\deg^-, \deg^+) \in \{(1, 0), (1, 1), (1, 2), (2, 1)\}$ for every $v \neq v_0$. (All remaining combinations with $\deg^- + \deg^+ \le 3$ are ruled out: $\deg^- = 0$ for $v \neq v_0$ by Step 2, $(0, 0)$ and $(0, 3)$ for $v_0$ by Step 3, and $(2, 0), (3, 0)$ by Step 4.)

### 5.2 Planar Embedding at Constant Scale $M = 8192$ (Eliminating Type II Vertices)

Compute a planar orthogonal grid drawing of $G$ on $\{0, \dots, W_0\} \times \{0, \dots, H_0\}$ with $W_0, H_0 = O(|V|)$ (e.g., Valiant, 1981; Biedl & Kant, 1998), so every vertex and edge bend sits on an integer grid point, edges consist of axis-parallel unit segments, and non-incident vertices/segments are separated by grid distance $\ge 1$.

**Scale by $3$ and eliminate symmetric-T ("Type II") vertices:** Refine the grid drawing by $(x, y) \mapsto (3x, 3y)$ on $\{0, \dots, 3W_0\} \times \{0, \dots, 3H_0\}$. Distinct original grid vertices now lie at $L_\infty$ distance $\ge 3$, so their local $[-1, +1]^2$ boxes are **pairwise disjoint** (with $L_\infty$ gap $\ge 3 - 1 - 1 = 1$) and disjoint from all non-incident edges and bends. Whenever $v$ at $(X, Y)$ is a **symmetric-T ("Type II")** vertex—meaning the two same-role edges (`out1, out2` for a `(1, 2)` choice vertex or `(0, 2)` start $v_0$, or `in1, in2` for a `(2, 1)` merge vertex) lie on opposite rays ($180^\circ$ apart)—apply a $D_4$-oriented copy of the following local 2-bend reroute strictly inside $[X-1, X+1] \times [Y-1, Y+1]$. Up to $D_4$ symmetry, the two same-role rays lie on `W` and `E`, the third edge (if present) lies on `N`, and `S` is unused. Replace the unit segment $(X+1, Y) \text{---} (X, Y)$ of the `E` ray by the 2-bend path
$$(X + 1, Y) \;\text{---}\; (X + 1, Y + 1) \;\text{---}\; (X, Y + 1) \;\text{---}\; (X, Y),$$
introducing bends at $(X + 1, Y + 1)$ and $(X, Y + 1)$ and redirecting the `E` edge to enter/exit $v$ along the unused `S` port. Because the entire reroute stays inside $[X-1, X+1] \times [Y-1, Y+1]$ and leaves the middle unit segment $(X+1, Y) \text{---} (X+2, Y)$ intact, even adjacent or diagonal pairs of Type II vertices sharing an edge or bend remain strictly disjoint and non-self-intersecting (verified exhaustively across all $D_4$ orientations and all adjacent/diagonal pairs in `verify.py`). For `(1, 2)` and `(2, 1)`, the incident rays become `(W, S, N)`—an **asymmetric-T ("Type I")** triple with the two same-role ports $90^\circ$ apart. For `(0, 2)` start $v_0$, the two outgoing rays become `(W, S)` ($90^\circ$ apart), leaving `N` unused to house the local `START -> parity_5 -> chir_odd` chain (within $[-50, 50]^2 \ll 2M$). The resulting drawing remains planar, lies on an $O(|V|) \times O(|V|)$ integer grid, and contains **only Type I degree-3 vertices** (and perpendicular `(0, 2)` start).

Map each grid point $(x, y)$ of this refined drawing to rotated diagonal coordinates with constant scale $M = 8192 \equiv 0 \pmod 8$:
$$\Phi(x, y) = \bigl(M(x + y),\; M(x - y)\bigr).$$
Unit grid steps map to the four wire directions: $(+1, 0) \mapsto (+M, +M)$ (`SE`), $(0, +1) \mapsto (+M, -M)$ (`SW`), $(-1, 0) \mapsto (-M, -M)$ (`NW`), $(0, -1) \mapsto (-M, +M)$ (`NE`). Notice that for all $(x, y)$, $\Phi(x, y) \equiv (0, 0) \pmod 8$, and non-incident grid features sit at $L_1$ distance $\ge 2M = 16384$.

### 5.3 Vertex Gadget Placement in $\mathcal{C}_0^{(8)}$

For each vertex $v$ (and each orthogonal bend), place its gadget centered within $L_\infty$ radius $\le 80$ of $\Phi(x_v, y_v)$ (note `SUPER_MERGE` outer ports `(-17, -15)`, `(18, -16)`, `(-14, 17)` lie inside $[-18, 18]^2$, and the `deg^+(v_0) = 2` chain `START -> parity_5 -> chir_odd -> split(v_0)` fits inside $[-50, 50]^2$), choosing a $D_4$ rotation/reflection realizing the Type I cyclic order of incident grid directions (guaranteed by Section 3.1 and verified for all `16/16` Type I triples in `verify.py`) and the exact $\mathcal{C}_0^{(8)}$ parity shift:

- **Start $v_0$ (`(0, 1)`):** Place `start` at $\Phi(x_{v_0}, y_{v_0})$ (shifted if needed so its exit wire lies on $\mathcal{C}_0^{(8)}$ at $(P_1, A)$). If $v_0$ had out-degree $2$, follow immediately with `parity_5` + `chir_odd` + `split` so Player 1 chooses at $v_0$.
- **Choice vertex $v$ (`(1, 2)`):**
  - If $v \in V_1$ (Player 1 chooses outgoing edge): place `split` at an **even** offset ($r + c \equiv 0 \pmod 2$) from $\Phi(x_v, y_v)$, so its input port sits on `P2, Phase B` ($\mathcal{C}_0^{(8)}$), Player 1 chooses at step 3 ($d = -3$), and both outputs exit at `w22` on `P1, Phase A` ($\mathcal{C}_0^{(8)}$).
  - If $v \in V_2$ (Player 2 chooses outgoing edge): place `split` at an **odd** offset ($r + c \equiv 1 \pmod 2$), so its input port sits on `P1, Phase A` ($\mathcal{C}_0^{(8)}$), Player 2 chooses at step 3 ($d = +2$), and both outputs exit at `w22` on `P2, Phase B` ($\mathcal{C}_0^{(8)}$).
- **Merge vertex $v$ (`(2, 1)`):**
  - If $v \in V_1$ (token arriving at $v$ hands turn to Player 1; a player in $V_2$ attempting to revisit $v$ must lose): place `SUPER_MERGE` at an **even** offset ($r + c \equiv 0 \pmod 2$), so both `in1` and `in2` accept `P2, Phase A` ($\mathcal{C}_0^{(8)}$), first entry exits on `P1, Phase B` ($\mathcal{C}_0^{(8)}$), and any revisit traps **`P2`** in $6$ moves ($d = +4$ or $+1$, so `P2` loses).
  - If $v \in V_2$ (token arriving at $v$ hands turn to Player 2; a player in $V_1$ attempting to revisit $v$ must lose): place `SUPER_MERGE` at an **odd** offset ($r + c \equiv 1 \pmod 2$), so both `in1` and `in2` accept `P1, Phase B` ($\mathcal{C}_0^{(8)}$), first entry exits on `P2, Phase A` ($\mathcal{C}_0^{(8)}$), and any revisit traps **`P1`** in $6$ moves ($d = -5$ or $-2$, so `P1` loses).
- **Sink vertex $v$ (`(1, 0)`):**
  - If $v \in V_1$ (Player 1 loses on arrival): incoming edge enters `sink` on `P2` (playing `8`), leaving `P1` stuck at $d = -4$ or $-6$ (insert one `chir_odd` before `sink` if needed to align turn parity, which stays in $\mathcal{C}_0^{(8)}$).
  - If $v \in V_2$ (Player 2 loses on arrival): incoming edge enters `sink` on `P1` (playing `8`), leaving `P2` stuck at $d = +5$ or $+3$.
- **Pass-through vertex (`(1, 1)`) and orthogonal bend:** Place a straight stub (for collinear `(1, 1)`) or a single `turn_r` gadget rotated to turn between the two orthogonal incident directions at $\Phi(x, y)$ (radius $\le 8$), choosing its offset parity so both ports lie in $\mathcal{C}_0^{(8)}$.

*Note on port anchors:* extend each active port of every vertex/bend gadget straight along its assigned direction out to $w_r$-distance $\approx 2048$ (leaving a straight stub of length $\approx 2048$ from $\Phi(x, y)$ on each end of every unit grid edge).

### 5.4 Routing Every Unit Grid Segment and Global Decoupling

For each unit grid segment (say along `SE`, connecting $\Phi(x, y)$ to $\Phi(x + 1, y)$), the straight stubs deliver two `SE`-directed states $s_1, s_2 \in \mathcal{C}_0^{(8)}$ at anchor positions $(r_1, c_1)$ near $(2048, 2048)$ and $(r_2, c_2)$ near $(6144, 6144)$ (relative to $\Phi(x, y)$), satisfying
$$r_2 - r_1 + c_2 - c_1 \in [7832, 8552] \qquad \text{and} \qquad |(r_2 - r_1) - (c_2 - c_1)| \le 360$$
(because every vertex/bend gadget sits inside $[-80, +80]^2$, so its port has $|r + c| \le 160$ and $|r - c| \le 160$, and straight `W34E` stubs preserve $r - c$ identically while adjusting $r + c$ to within $\pm 4$ of $4096$ and $12288$). By Lemma 5, insert the 6-block connector inside the middle region $r + c \in [3886, 12498]$, $|r - c| \le 1460$ (since $|(r - r_1) - (c - c_1)| \le 1300$ and $|r_1 - c_1| \le 160$; and symmetrically by $90^\circ$ rotation for `SW`, `NW`, `NE` segments).

**Global $L_1 \ge 3$ clearance check across the entire board:**
1. *Distinct unit segments (non-adjacent):* Grid distance $\ge 1$ maps to centerline separation $\ge 2M = 16384$ in $L_1$; each connector has transverse excursion $\le 1460$ relative to $\Phi(x, y)$, leaving $L_1$ gap $\ge 16384 - 2920 = 13464 \gg 3$.
2. *Adjacent unit segments sharing a grid point $(x, y)$:* For example, `SE` and `SW` leaving $(0, 0)$:
   - Straight stubs starting from port offset $|r_0 \pm c_0| \le 160$ with wire width $\le 5$ satisfy $|c - r| \le 165$ (for `SE`) and $|c + r| \le 165$ (for `SW`). For $w_r \in [170, 2048]$, their $L_1$ gap is $\ge 2(170) - 330 = 10 \ge 3$ (and on the near-vertex region $w_r \in [2, 170]$, pairwise port-stub clearance is verified directly on both `SUPER_MERGE` and `split` in `verify.py`: `L1 = (30, 37, 67)` and `(8, 5, 7)`).
   - Their middle connectors sit in $\{r + c \ge 3886,\, |r - c| \le 1460\}$ (forcing $c \ge 1213$) and $\{r - c \ge 3886,\, |r + c| \le 1460\}$ (forcing $c \le -1213$), giving $L_1$ gap $\ge 2426 \gg 3$.
   - A middle connector of `SE` ($r + c \ge 3886$) and a straight stub of `SW` ($r + c \le 165$) have $L_1$ gap $\ge 3721 \gg 3$.
3. *Inside each gadget/connector:* verified directly for every gadget (Section 3), every basis block $J_{\mathrm{sw}}, J_{\mathrm{ne}}, J_{40}$ (initial non-adjacent $\min L_1 = 3$, live played $j \ge i + 3$ verified), all $256 + 256$ adapters $A_{\mathrm{rev}}, A_{\mathrm{fwd}}$ (`bad = 0/256`, initial non-adjacent $\min L_1 \ge 3$, live played $j \ge i + 3$: $\min L_1 = 5$), and all $41$ continuous assembled connectors (`25` worst-case + `16` extremal, zero ignored moves).
4. *Global tile runs:* By Lemma 1, since all distinct gadgets/connectors remain at $L_1 \ge 3$ initially and throughout play (and every local `wire-gadget-wire` junction flanking a single `turn_r` gadget, where `initial ∪ played` can reach $L_1 = 2$, is verified directly by live simulation with zero leaks across all $512$ adapters and $41$ connectors, while every pair with $j \ge i + 3$ keeps `initial ∪ played` $L_1 \ge 5 \ge 3$), every maximal horizontal/vertical run lies strictly in $\{1, 3, 4\}$ both initially and after every move, and no unintended cross-gadget move is ever legal.

### 5.5 Correctness, Strict-Behind Invariant, and Polynomial Size

**Simulation & equivalence:** By induction on moves of GG from $(G, v_0)$, there is a strategy-preserving bijection between plays of GG and plays of the constructed unary Scrabble game $\mathcal{S}(G, v_0)$:
- Along every wire, bend, adapter, basis jog, and first entry into a `SUPER_MERGE`, there is a **unique** legal move at every turn, preserving strict score deficit ($d < 0$ for $P_1$, $d > 0$ for $P_2$), and advancing the active game token faithfully to the next GG vertex $v$ with the exact bipartition player ($P_1$ for $v \in V_1$, $P_2$ for $v \in V_2$) and phase (`A` or `B`) matching Section 5.3.
- At a choice vertex $v \in V_1$ (resp. $V_2$), all moves leading into `split` are forced until step 3, where Player 1 (resp. Player 2) has **exactly two** legal moves corresponding to the two outgoing edges of $v$, both scoring $7$ and sending play down the corresponding outgoing wire.
- If a player ever moves along an edge into an **already-visited** merge vertex $v \in V_1$ (by $P_2$) or $v \in V_2$ (by $P_1$), play is uniquely forced through the outer `chir_odd` and raw `3`-move trap ($6$ moves total, even), ending with that revisiting player stuck and strictly behind ($d = +4$ or $+1$ for $P_2$; $d = -5$ or $-2$ for $P_1$), hence immediately losing—matching the GG prohibition against revisiting vertices. (Note: any other vertex type has in-degree $1$, so it cannot be entered twice without first revisiting its unique predecessor.)
- At a sink vertex $v \in V_1$ (resp. $V_2$), the arriving opponent plays the final `8` move, leaving Player 1 (resp. Player 2) with no legal move and strictly behind ($d = -4$ or $-6$ for $P_1$; $d = +5$ or $+3$ for $P_2$), hence immediately losing—matching GG.
- Choosing either branch at `split` immediately locks out the unchosen branch (verified directly on both branches of `Inst2_SPLIT_P1choice`, `Inst2_SPLIT_P2choice`, `Inst4c_CYCLIC_P1_CHOICE_WIN`, and `Inst4d_CYCLIC_P2_CHOICE_WIN`, where `trace_forced` finds a unique legal move at every subsequent turn with zero ignored moves), so unused branches remain permanently inaccessible.
- **By Lemma 2**, since the active player is strictly behind in score at every reachable position (including terminal stuck positions), the winner is identical with no passing, with $m$-consecutive-pass termination ($m \ge 2$), and with the *JIP* 2015 3-pass rule.

**Polynomial size:** The orthogonal embedding fits in $W_0, H_0 = O(|V|)$, so the rotated, scaled board fits in a square of side $n = O(M(|V|)) = O(|V|)$ (since $M = 8192$ is an absolute constant). The board $\mathbf{B}_0$ has $n^2 = O(|V|^2)$ cells, the bag $\sigma_0 = a^{n^2}$ has length $O(|V|^2)$ (written in unary as a string of $|V|^2$ copies of `a`), the dictionary $\Delta = \{a^3, a^4\}$ and rack size $k = 1$ are constant, and initial scores $(0, 3)$ are constant. Computing the embedding, placing gadgets, computing BFS adapters inside the finite set $\mathcal{C}_0^{(8)}$ ($1024$ states), and placing wires all run in time $\mathrm{poly}(|V|)$.

This completes the proof of Theorem 1. $\square$

---

## 6. Machine Verification ([verify.py](verify.py))

A standalone, zero-dependency Python script [verify.py](verify.py) (standard library only; embeds all 8 coordinate lists verbatim from Appendix A) verifies:

1. **Gadget integrity & exact `in -> w22` specs:** all 8 gadgets (`411` tiles total, all within $[-11, 8] \times [-11, 9]$), all 8 $D_4$ orientations (`xform_for == inv_of(DIRS)`), exact score sequences and move counts (`turn_r`: `3`, `[4, 6, 7]`; `parity_5`: `6`, `[4, 6, 7, 7, 7, 7]`; `chir_odd`: `3`, `[7, 7, 7]`; `chir_even`: `4`, `[7, 4, 6, 7]`; `split`: `5`, `[4, 6, 7, {7, 7}, 7]` with mutual exclusion of unchosen branch), `merge3q` and `SUPER_MERGE` asymptotic port separation (`|wr| in [10..40]`: `merge3q` `d12=28, d1o=19, d2o=43`; `SUPER_MERGE` `d12=46, d1o=53, d2o=99`), zero internal base moves (`[((-27, -25), 3), ((28, -26), 3)]`), and exact `35`-move pass-safe forward traversal on both `in1` and `in2`.
2. **Checkerboard invariant & SCC closure:** `coset 0 (mod 4)` is a `256/256` SCC from all 256 states (diameter `8` with `WIRE`, `9` gadgets only); `coset 1 (mod 4)` is a `256/256` SCC; `coset 0 (mod 8)` is a `1024/1024` SCC; all 5 routing gadgets, `split`, and `SUPER_MERGE` preserve the invariant.
3. **Corridor-clearance verification ($M = 8192$, $w_\ell = 24$):** `D_4` covers all `16/16` Type I triples (merge & split, up to unordered same-role pair) plus planar `[-1, +1]^2` Type II 2-bend reroute on the $3\times$ grid (verified across all $8$ $D_4$ orientations, all adjacent Type II pairs on $(0,0)\text{---}(3,0)$, and all diagonal Type II pairs on $(0,0)\text{---}(3,0)\text{---}(3,3)$, with `N` free for `(0,2)` $v_0$); all `256` `A_fwd` (`u_0 -> SE`) and all `256` `A_rev` (`SE -> u_0`) pass **live** `start -> adapter -> sink` play (`bad = 0/256`, initial non-adjacent $\min L_1 \ge 3$, live `initial ∪ played` `j >= i + 3` $\min L_1 = 5$, $\max\text{len} = 11$, `tile_perp = 377`/`378`, `tile_r+c in [3..561]`/`[3..611]`, `hi_over = 49`, `lo_under = 0`); live forced traces (`runs in {1, 3, 4}`, unique move, strict-behind at every step) for `J_sw` (`(204, 52)`), `J_sw+8` (`(212, 44)`), `J_ne` (`(0, 256)`), `J_ne+8` (`(-8, 264)`), and `J_40` (`(260, -104)`), confirming $\Delta(J_{\mathrm{sw}}) = (8, -8)$, $\Delta(J_{\mathrm{ne}}) = (-8, 8)$, and $2 \cdot J_{40} = (520, -208)$ flips $(p + q) \bmod 2$; `41/41` **live** continuous assembled `J_sw + J_ne + s2'` connectors (`25` worst-case + `16` extremal, buffers seamlessly merged, `start` and `sink` attached, zero ignored moves, `j40 = 24/41`, `min_a = 334`, `max_perp = 1259 <= 1300`, `min_na_L1 = 3`, `rc_under = 0`, `rc_over = 1`); Block 4 (`A_fwd`) internal excursion `<= 377` (`<= 1114 <= 1300` relative to `r_1 - c_1`); near-vertex stubs `wr in [2..170]` (`SUPER_MERGE` `L1 = (30, 37, 67)`, `split` `L1 = (8, 5, 7)`); and live `deg^+(v_0) = 2` chain `START -> parity_5 -> chir_odd -> split` (`P1` chooses at `d = -3`, exits `(P1, A)` on both branches, `max_coord = 50 <= 80`).
4. **End-to-end exact memoized minimax under all three passing rules (`no_pass`, `2-pass`, *JIP* 2015 `3-pass`), with `check_runs=True` at every step:**
   - `Inst1_START_TURN_SINK` (`|T| = 135`, `-1/-1/-1`).
   - `Inst2_SPLIT_P1choice` (`|T| = 416`, `+1/+1/+1`) and `Inst2_SPLIT_P2choice` (`|T| = 441`, `-1/-1/-1`), verifying both branches give opposite winners and the unchosen branch is locked out.
   - `Inst3_SM_P1` and `Inst3_SM_P2` (both `B1`/`B2 -> SINK` with unique forced trace ignoring the single unused open back-end stub of the isolated branch test, plus `rev2_after_B1` and `rev1_after_B2` with zero open stubs under exact minimax: `-1/-1/-1` for `P1` trapped at `d = -5, -2`; `+1/+1/+1` for `P2` trapped at `d = +4, +1`).
   - `Inst4a_CYCLIC_P1_LOSS` (`|T| = 1599`, zero open stubs, all `388` moves verified step-by-step for `runs in {1, 3, 4}`, `P1` trapped at `d = -5`, `-1/-1/-1`) and `Inst4b_CYCLIC_P2_LOSS` (`|T| = 1599`, `P2` trapped at `d = +4`, `+1/+1/+1`).
   - `Inst4a_from_(0,3)_PhaseA` (`|T| = 1659`, launched directly from fixed initial scores $(s^1, s^2) = (0, 3)$ via `START -> PARITY_5`, all `398` moves verified step-by-step for `runs in {1, 3, 4}`, `P1` trapped at `d = -5`, `-1/-1/-1`).
   - `Inst4c_CYCLIC_P1_CHOICE_WIN` (`|T| = 1552`, live 2-vertex cycle $v_0 \to v_2(\text{merge}) \leftrightarrow v_1(\text{split}) \to \text{sink}$, zero open stubs, `P1` avoids revisit cycle `(-44, 97)` losing `-5` and exits `(-44, 101)` winning `+5`, `+1/+1/+1`) and `Inst4d_CYCLIC_P2_CHOICE_WIN` (`|T| = 1552`, `P2` avoids revisit cycle winning `-1/-1/-1`).
   - `Inst4e_CYCLIC_REV_P1_LOSS` and `Inst4e_CYCLIC_REV_P2_LOSS` (`|T| = 1537`, closed cyclic reverse-order `SUPER_MERGE` entering `in2 -> out -> loop -> revisit in1`, zero open stubs, `372` steps verified for `runs in {1, 3, 4}`, tail `[7, 7, 7, 7, 7, 4]`, `P1` trapped at `d = -2` losing `-1/-1/-1`, `P2` trapped at `d = +1` losing `+1/+1/+1`).

Exact runtime output of `PYTHONHASHSEED=1 .venv/bin/python -u verify.py` (exit code `0`, `15.623s`):

```text
=== 1. GADGET INTEGRITY, EXACT in->w22 SPECS & SUPER_MERGE ===
  start     : |T|=24 r=[ -4.. 1] c=[ -2.. 6]
  sink      : |T|=32 r=[ -1.. 3] c=[ -5.. 5]
  turn_r    : |T|=35 r=[ -3.. 7] c=[ -6.. 5]
  parity_5  : |T|=51 r=[ -3.. 5] c=[ -4.. 8]
  chir_odd  : |T|=50 r=[ -5.. 7] c=[ -6.. 7]
  chir_even : |T|=75 r=[ -5.. 8] c=[ -6.. 9]
  split     : |T|=45 r=[ -7.. 7] c=[ -5.. 7]
  merge3q   : |T|=99 r=[-11.. 5] c=[-11.. 8]
  PASS xform_for == inv_of(DIRS) on all 8 orientations
  PASS turn_r    : d(w22-in)=3 scs=[4, 6, 7]
  PASS parity_5  : d(w22-in)=6 scs=[4, 6, 7, 7, 7, 7]
  PASS chir_odd  : d(w22-in)=3 scs=[7, 7, 7]
  PASS chir_even : d(w22-in)=4 scs=[7, 4, 6, 7]
  PASS split     : d(w22-in)=5 scs=[4, 6, 7, {7, 7}, 7] (both branches)
  merge3q stubs |wr| in [10..40] min L1: d12=28 d1o=19 d2o=43
  SUPER_MERGE(+stubs) |T|=411 runs=[1, 3, 4] base_moves=[((-27, -25), 3), ((28, -26), 3)]
  SUPER_MERGE stubs |wr| in [10..40] min L1: d12=46 d1o=53 d2o=99
  PASS SUPER_MERGE in1/in2 -> w22: exact 35 moves (P1:B->P2:A, P2:A->P1:B), pass-safe

=== 2. CHECKERBOARD INVARIANT & COSET SCC CLOSURE ===
  PASS coset0(mod4): 256/256 SCC from ALL 256 states (diam with WIRE=8, gadgets=9)
  PASS coset1(mod4): 256/256 SCC (4 corners); coset0(mod8): 1024/1024 SCC
  PASS checkerboard invariant preserved by all 5 routing gadgets, split, & SUPER_MERGE
  PASS D_4 covers all 16/16 Type I triples (merge & split) + [-1,+1]^2 Type II reroute (8 D_4, 64 adj pairs, 64 diag pairs)

=== 3. CORRIDOR-CLEARANCE VERIFICATION (M = 8192, wl = 24) ===
  PASS A_fwd (u0->SE, 256/256, wl=24, LIVE): bad=0 min_L1=3 live_j>=i+3=5 max_len=11 tile_perp=377 tile_r+c=[3..561] hi_over=49 lo_under=0
  PASS A_rev (SE->u0, 256/256, wl=24, LIVE): bad=0 min_L1=3 live_j>=i+3=5 max_len=11 tile_perp=378 tile_r+c=[3..611] hi_over=49 lo_under=0
  PASS J_sw    : end=(204, 52) mod8=(4, 4) min_na_L1=3 steps=238 r-c=[-8..166] r+c=[-37..289]
  PASS J_sw+8  : end=(212, 44) mod8=(4, 4) min_na_L1=3 steps=246 r-c=[-8..182] r+c=[-37..289]
  PASS J_ne    : end=(0, 256) mod8=(0, 0) min_na_L1=3 steps=288 r-c=[-269..12] r+c=[-37..289]
  PASS J_ne+8  : end=(-8, 264) mod8=(0, 0) min_na_L1=3 steps=296 r-c=[-285..12] r+c=[-37..289]
  PASS J_40    : end=(260, -104) mod8=(4, 0) min_na_L1=3 steps=294 r-c=[-8..377] r+c=[-37..189]
  PASS basis spans (8Z)^2: delta(J_sw)=(8,-8), delta(J_ne)=(-8,8), 2*J_40=(520,-208) flips (p+q) mod 2
  PASS 41/41 LIVE continuous connectors (25 wc + 16 ext, j40=24/41): min_a=334 max_perp=1259<=1300 min_na_L1=3 rc_under=0 rc_over=1
  PASS Block 4 (A_fwd) internal |r-c| excursion <= 377 (entry <= 737, interior <= 1114 <= 1300 relative to r1-c1)
  PASS near-vertex stubs wr in [2..170]: SUPER_MERGE L1=(30,37,67), split L1=(8,5,7)
  PASS deg+(v0)=2 chain START->parity_5->chir_odd->split: P1 chooses d=-3, exits (P1,A) both branches, max_coord=50<=80

=== 4. E2E INSTANCES (no_pass == 2-pass == JIP-2015 3-pass) ===
  PASS Inst1_START_TURN_SINK        |T|= 135 runs=[1, 3, 4] mm(np/2p/3p)=-1/-1/-1
  PASS Inst2_SPLIT_P1choice         |T|= 416 runs=[1, 3, 4] mm(np/2p/3p)=+1/+1/+1
  PASS Inst2_SPLIT_P2choice         |T|= 441 runs=[1, 3, 4] mm(np/2p/3p)=-1/-1/-1
  PASS Inst3_SM_P1_rev2_after_B1    |T|= 640 runs=[1, 3, 4] mm(np/2p/3p)=-1/-1/-1
  PASS Inst3_SM_P1_rev1_after_B2    |T|= 640 runs=[1, 3, 4] mm(np/2p/3p)=-1/-1/-1
    Inst3_SM_P1: B1 len=69 d=+5 rev2 tail=[7, 7, 7, 7, 7, 7] d=-5 | B2 len=69 d=+5 rev1 tail=[7, 7, 7, 7, 7, 4] d=-2
  PASS Inst3_SM_P2_rev2_after_B1    |T|= 640 runs=[1, 3, 4] mm(np/2p/3p)=+1/+1/+1
  PASS Inst3_SM_P2_rev1_after_B2    |T|= 640 runs=[1, 3, 4] mm(np/2p/3p)=+1/+1/+1
    Inst3_SM_P2: B1 len=69 d=-6 rev2 tail=[7, 7, 7, 7, 7, 7] d=+4 | B2 len=69 d=-6 rev1 tail=[7, 7, 7, 7, 7, 4] d=+1
  PASS Inst4a_CYCLIC_P1_LOSS        |T|=1599 runs=[1, 3, 4] mm(np/2p/3p)=-1/-1/-1
  PASS Inst4b_CYCLIC_P2_LOSS        |T|=1599 runs=[1, 3, 4] mm(np/2p/3p)=+1/+1/+1
  PASS Inst4a_from_(0,3)_PhaseA     |T|=1659 runs=[1, 3, 4] mm(np/2p/3p)=-1/-1/-1
  PASS Inst4c_CYCLIC_P1_CHOICE_WIN  |T|=1552 runs=[1, 3, 4] mm(np/2p/3p)=+1/+1/+1
    branches=[((-44, 97), -1, 1, -5, 217), ((-44, 101), 1, 2, 5, 10)]
  PASS Inst4d_CYCLIC_P2_CHOICE_WIN  |T|=1552 runs=[1, 3, 4] mm(np/2p/3p)=-1/-1/-1
    branches=[((-44, 97), 1, 2, 4, 217), ((-44, 101), -1, 1, -6, 10)]
  PASS Inst4e_CYCLIC_REV_P1_LOSS    |T|=1537 runs=[1, 3, 4] mm(np/2p/3p)=-1/-1/-1
  PASS Inst4e_CYCLIC_REV_P2_LOSS    |T|=1537 runs=[1, 3, 4] mm(np/2p/3p)=+1/+1/+1
    Inst4e rev (in2->out->loop->in1): steps=372 tail=[7, 7, 7, 7, 7, 4] P1 d=-2 P2 d=+1

ALL_CHECKS_PASSED
```

---

## References

1. M. Lampis, V. Mitsou, and K. Sołtys, *"Scrabble is PSPACE-Complete"*, `arXiv:1201.5298v1` (2012); *Proceedings of the 6th International Conference on Fun with Algorithms (FUN 2012)*, *LNCS* 7288, pp. 258–269, `doi:10.1007/978-3-642-30347-0_26`; *Journal of Information Processing* **23**(3):284–292 (May 2015), `doi:10.2197/ipsjjip.23.284` (`hal-01490637`).
2. D. Lichtenstein and M. Sipser, *"GO is Polynomial-Space Hard"*, *J. Comput. Syst. Sci.* **21**(3):328–340 (1980). (Proves $\mathsf{PSPACE}$-completeness of Planar Bipartite Max-Degree-3 Generalized Geography.)
3. L. G. Valiant, *"Universality Considerations in VLSI Circuits"*, *IEEE Trans. Comput.* **C-30**(2):135–140 (1981); T. Biedl and G. Kant, *"A Better Heuristic for Orthogonal Graph Drawings"*, *Comput. Geom.* **9**(3):159–180 (1998). ($O(|V|^2)$-area planar orthogonal grid drawings for graphs of maximum degree $\le 4$.)

---

## Appendix A. Exact 8-Gadget Coordinate Tables

Every pair `(r, c)` denotes one pre-placed tile `a` in base orientation (`SE`, `dir_idx = 0`, `chir = 0`, relative to gadget origin `(0, 0)`). Identical bit-for-bit to `GADGETS` in [verify.py](verify.py).

- **`start` (24 tiles; `out = SE(0, 0)`, `wr >= 2`, launches `(P1, A)` at `(s1, s2) = (0, 3)`):**
  `(-4,-1), (-4,3), (-3,0), (-3,2), (-3,3), (-3,4), (-3,5), (-2,-1), (-2,0), (-2,1), (-2,3), (-2,5), (-1,-2), (-1,0), (-1,1), (-1,2), (-1,3), (-1,5), (0,-1), (0,1), (0,5), (1,2), (1,4), (1,6)`

- **`sink` (32 tiles; `in = SE(0, 0)`, `wr <= -1`, single move `8` then `{}`):**
  `(-1,5), (0,-5), (0,-4), (0,-3), (0,-2), (0,1), (0,2), (0,3), (0,5), (1,-5), (1,-4), (1,-3), (1,-2), (1,1), (1,2), (1,3), (1,5), (2,-5), (2,-4), (2,-3), (2,-2), (2,0), (2,1), (2,2), (2,3), (2,5), (3,-5), (3,-3), (3,-2), (3,-1), (3,1), (3,3)`

- **`turn_r` (35 tiles; `in = SE(0, 0)`, `out = SW(0, 1)`, `[4, 6, 7]`):**
  `(-3,5), (-1,-4), (-1,0), (-1,1), (-1,2), (-1,5), (0,-5), (0,-2), (0,2), (0,5), (1,-6), (1,1), (1,2), (1,3), (1,5), (2,0), (2,2), (2,5), (4,0), (4,2), (4,3), (4,4), (4,5), (5,2), (5,3), (5,4), (5,5), (6,2), (6,3), (6,4), (6,5), (7,2), (7,3), (7,4), (7,5)`

- **`parity_5` (51 tiles; `in = SE(0, 0)`, `out = SE(4, 3)`, `[4, 6, 7, 7, 7, 7]`):**
  `(-3,4), (-3,8), (-2,4), (-2,5), (-2,7), (-1,-4), (-1,0), (-1,1), (-1,2), (-1,4), (-1,5), (-1,6), (-1,8), (0,-4), (0,2), (0,4), (0,5), (0,6), (0,7), (1,-4), (1,-3), (1,-2), (1,-1), (1,1), (1,2), (1,3), (1,5), (1,6), (1,7), (1,8), (2,-4), (2,-2), (2,0), (2,2), (2,7), (3,-2), (3,0), (3,3), (3,5), (3,6), (3,7), (3,8), (4,-4), (4,-2), (4,-1), (4,0), (4,2), (4,4), (5,0), (5,5), (5,7)`

- **`chir_odd` (50 tiles; `in = SE(0, 0)`, `out = SE_T(0, 2)`, `[7, 7, 7]`):**
  `(-5,2), (-5,6), (-4,3), (-4,4), (-4,5), (-4,7), (-3,3), (-3,7), (-2,7), (-1,-4), (-1,0), (-1,2), (-1,7), (0,-1), (0,1), (1,-5), (1,-2), (1,2), (2,-4), (2,1), (2,3), (3,-5), (3,-3), (3,0), (4,-6), (4,-4), (4,-2), (4,-1), (4,0), (4,1), (4,3), (5,-4), (5,-2), (5,-1), (5,0), (5,1), (5,3), (6,-4), (6,-2), (6,-1), (6,0), (6,1), (6,3), (7,-4), (7,-3), (7,-2), (7,-1), (7,1), (7,2), (7,3)`

- **`chir_even` (75 tiles; `in = SE(0, 0)`, `out = SE_T(1, 2)`, `[7, 4, 6, 7]`):**
  `(-5,7), (-5,9), (-4,2), (-4,3), (-4,4), (-4,6), (-4,8), (-3,3), (-3,6), (-3,7), (-3,8), (-3,9), (-2,5), (-2,6), (-2,7), (-2,8), (-1,-4), (-1,0), (-1,3), (-1,6), (-1,7), (-1,8), (-1,9), (0,-3), (0,-1), (0,1), (0,7), (0,9), (1,-5), (1,-2), (1,1), (1,3), (1,9), (2,-5), (2,-3), (2,-1), (2,0), (2,1), (2,2), (2,9), (3,-5), (3,-4), (3,-3), (3,-2), (3,1), (3,3), (4,-5), (4,-3), (4,0), (5,-6), (5,-4), (5,-2), (5,-1), (5,0), (5,1), (5,3), (6,-4), (6,-2), (6,-1), (6,0), (6,1), (6,3), (7,-4), (7,-2), (7,-1), (7,0), (7,1), (7,3), (8,-4), (8,-3), (8,-2), (8,-1), (8,1), (8,2), (8,3)`

- **`split` (45 tiles; `in = SE_T(-1, -2)`, `out1 = NE_r(-2, 0)`, `out2 = SE(2, 0)`, `[4, 6, 7, {7, 7}, 7]`):**
  `(-7,-1), (-6,-2), (-5,-3), (-3,-2), (-3,2), (-3,4), (-2,-1), (-2,1), (-2,5), (-1,-3), (-1,0), (-1,2), (-1,4), (-1,5), (-1,6), (-1,7), (0,-3), (0,-1), (0,3), (0,4), (0,5), (0,6), (1,-3), (1,-2), (1,-1), (1,0), (1,2), (1,4), (1,5), (1,6), (1,7), (2,-1), (2,1), (2,7), (3,-2), (3,2), (3,4), (3,7), (4,-4), (5,-4), (6,-4), (7,-5), (7,-4), (7,-3), (7,-2)`

- **`merge3q` (99 tiles; `in1 = SE(-3, -3)`, `in2 = NE_r(4, -4)`, `out = NE_r(0, 1)` `wr >= 4`):**
  `(-11,-2), (-11,0), (-11,2), (-11,3), (-11,4), (-10,-3), (-10,-1), (-10,1), (-10,5), (-9,-2), (-9,1), (-9,4), (-8,-2), (-8,-1), (-8,0), (-8,1), (-7,0), (-6,0), (-4,-11), (-4,-7), (-4,-3), (-4,-1), (-3,-10), (-3,-8), (-3,-7), (-3,-6), (-3,-4), (-3,-2), (-3,1), (-3,5), (-3,7), (-2,-10), (-2,-7), (-2,-1), (-2,2), (-2,4), (-2,8), (-1,-10), (-1,-9), (-1,-8), (-1,-7), (-1,-5), (-1,-4), (-1,-3), (-1,1), (-1,3), (-1,5), (-1,8), (0,-9), (0,-5), (0,-4), (0,-3), (0,-2), (0,2), (0,6), (0,8), (1,-9), (1,-6), (1,-5), (1,-4), (1,-3), (1,0), (1,1), (1,2), (1,3), (1,7), (2,-11), (2,-8), (2,-7), (2,-6), (2,-5), (2,-3), (2,-1), (2,2), (2,4), (2,5), (2,6), (3,-10), (3,-8), (3,-7), (3,-6), (3,-2), (3,0), (3,4), (4,-11), (4,-9), (4,-8), (4,-7), (4,-5), (4,-3), (4,1), (4,2), (4,3), (4,4), (5,-8), (5,-4), (5,-2), (5,0), (5,4)`
