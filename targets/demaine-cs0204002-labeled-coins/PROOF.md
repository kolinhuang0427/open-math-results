# Complete Resolution of the Labeled Coins $e$-Swap Problem (`arXiv:cs/0204002v1`)

## Summary of Result

In `arXiv:cs/0204002v1`, Section 4.4 (*Labeled Coins*, `coins.tex:L1419-1455`), Demaine, Demaine, and Verrill left open the following exact problem:

> *"It only remains to show that a coin can be swapped with $e_1$ or $e_2$, which implies that coins between different connected components of the span can be swapped."*

We completely resolve this open problem in the **affirmative** for every non-full canonical configuration across every density $|L| + 2 \le n_R \le wh - 1$ on every rectangle $R$ with $w, h \ge 2, \max(w, h) \ge 3$, and we establish the **exact sharp boundary** for cross-component swaps (including an infinite even-half-perimeter bottleneck obstruction family for $1 \times 5 \sqcup R_2$):

1. **Main Theorem ($e$-swap and full $S_{|L|+2}$ on a canonical $L$):** Let $R = [0, w-1] \times [0, h-1]$ be any rectangle on $\mathbb{Z}^2$ with $w \ge 2$, $h \ge 2$, and $\max(w, h) \ge 3$, let $L$ be the canonical $L$ of $R$ (`coins.tex:L1029-1041`, $|L| = \lceil (w+h)/2 \rceil$), and let $e_1, e_2$ occupy distinct cells $p, q \in R \setminus L$ satisfying **sequential $2$-adjacency** (without loss of generality, $p$ is adjacent to at least $2$ coins of $L$, and $q$ is adjacent to at least $2$ coins of $L \cup \{p\}$; this covers both DDV's canonical placement `coins.tex:L1059-1060` and DDV's `Theorem \ref{square grid}` hypothesis `coins.tex:L913-914`). Then:
   - For **every** coin $c \in L$, there is a sequence of $O(w + h)$ valid $2$-adjacent moves staying inside $R$ and preserving $\operatorname{span}(C) = R$ at every step that swaps $c$ with $e_1$ or $e_2$ while returning all other coins to their exact initial positions.
   - Moreover, $e_1$ and $e_2$ can be swapped while keeping $L$ fixed in at most $5$ moves at the standard pair $(s_1, s_2)$, and at most $9$ moves at any sequentially $2$-adjacent pair $(p, q)$.
   - Consequently, the group of reachable permutations of $L \cup \{e_1, e_2\}$ fixing the occupied set $L \cup \{p, q\}$ is the **full symmetric group $S_{|L|+2}$**, with every permutation realizable in $O(|L|^2)$ moves. (Sequential $2$-adjacency is necessary: Proposition 4(1) exhibits degree-$0$ pairs on every odd $w, h \ge 3$ with in-degree $0$ and only the identity permutation reachable.)
2. **Theorem 2 (Near-full rectangles, $|C| = wh - 1$):** For any rectangle $R = [0, w-1] \times [0, h-1]$ with $w \ge 2, h \ge 2, \max(w, h) \ge 3$ and any configuration $C \subset R$ of size $wh - 1$ (one empty cell), the group of reachable permutations fixing the occupied set $C$ is **all of $S_{wh-1}$**.
3. **Theorem 3 (All intermediate canonical densities, $|L| + 3 \le n_R \le wh - 2$):** For any rectangle $R = [0, w-1] \times [0, h-1]$ with $w \ge 2, h \ge 2, \max(w, h) \ge 3$ and **every** DDV canonical configuration $C_k = L \cup \{z_0, \dots, z_{k-1}\}$ (`coins.tex:L1053-1060`, `canonical.eps`, placing additional coins in row-major leftmost-bottommost order) of size $n_R = |L| + k$ with $3 \le k \le wh - |L| - 2$, the group of reachable permutations fixing the occupied set $C_k$ by span-preserving moves inside $R$ is **all of $S_{n_R}$**. Combined with the Main Theorem and Theorem 2, **every non-full canonical configuration ($|L| + 2 \le n_R \le wh - 1$) on every rectangle $R$ with $w, h \ge 2, \max(w, h) \ge 3$ admits the full symmetric group $S_{n_R}$**.
4. **Proposition 3 (Cross-component swaps — sharp classification):** Suppose $\operatorname{span}(C)$ is a disjoint union of rectangles (pairwise distance $\ge 3$) including a component $R_2$ with two removable extra coins $e_1, e_2$ occupying sequentially $2$-adjacent positions $(s_1, s_2)$ in $R_2$ (i.e., $s_1$ has $\ge 2$ neighbors in $C_2 := (C \cap R_2) \setminus \{e_1, e_2\}$, $s_2$ has $\ge 2$ neighbors in $C_2 \cup \{s_1\}$, and $\operatorname{span}(C_2) = R_2$), and another component $R_1$:
   - **($R_1 = 2 \times 2$, $C \cap R_1 = \{a, b\}$):** Moving $e_1, e_2$ into $R_1$ and $a, b$ into $(s_1, s_2)$ takes $4$ span-preserving moves; after permuting $\{a, b\}$ arbitrarily inside $R_2$ (whenever $R_2$ has $w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$ in a non-full canonical configuration), a $4$-move non-literal return (refilling $s_1$ before $s_2$) returns the chosen two coins to $R_1$.
   - **($R_1 = 1 \times k$ or $k \times 1$, $k \ge 4$, canonical $L_1$, any interior coin $c = (0, t) \in L_1$, $1 \le t \le k - 2$):**
     - If $c$ has an occupied neighbor in $L_1$ (always holds for $k = 4$, and for the step-$1$ interior coin $c = (0, k-2)$ of every even $k \ge 4$), the $4$ span-preserving moves execute the exact **$3$-cycle** $\gamma = (c \mapsto s_1 \mapsto s_2 \mapsto c)$ fixing every other coin for *any* sequentially $2$-adjacent $R_2$ (even $R_2 = 2 \times 2$). Composing with $\sigma = (s_1, s_2)$ yields the exact transpositions $(c, s_2) = \gamma\sigma$ and $(c, s_1) = \sigma\gamma$ (in at most $9$ moves at standard $(s_1, s_2)$, and for any non-full canonical $R_2$ with $w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$); when $s_2$ is independently $2$-adjacent to $C_2$ (e.g., $R_2 = 2 \times 2$), an explicit **$5$-move** sequence (minimal) directly executes the exact transposition $(c, s_2)$.
     - If $k \ge 6$ and $R_2$ is any non-full canonical rectangle with $w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$ (regardless of half-perimeter parity or density $|L_2|+2 \le n_{R_2} \le w_2 h_2 - 1$), **every** interior coin $c \in L_1$ swaps exactly with $e_2$ via explicit span-preserving $6$- or $7$-move cycles conjugated with swapping $(s_1, s_2)$ inside $R_2$.
     - If $k = 5$ (unique interior coin $c = (0, 2)$), swapping $c$ requires at least $6$ moves, and is realizable (via a $6$-move $3$-cycle $(c, x, s_1)$ composed with a swap inside $R_2$) whenever canonical $R_2$ ($w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$) has **either odd half-perimeter $w_2 + h_2$ or $n_{R_2} \ge |L_2| + 3$**. (Conversely, when $w_2 + h_2$ is even and $n_{R_2} = |L_2| + 2$, swapping $c$ is impossible by Proposition 4(4).)
5. **Proposition 4 (Exact small-component and parity obstructions beyond `2307.06767`):** Note first that Galliot, Gravier, and Sivignon (`arXiv:2307.06767`, 2023; CUP 2025) already proved that the *unlabeled* `Theorem \ref{square grid}` fails when $\operatorname{span}(A)$ strictly contains and splits into separated components of $\operatorname{span}(B)$; we do not reclaim that result. Beyond their splitting counterexample and DDV's stated exceptions (no valid move; endpoints of $1 \times k$ components), we prove:
   1. **Non-$2$-adjacent extra coins:** On every odd $w, h \ge 3$, $L \cup \{(w-1, h-1), (w-2, h-2)\}$ has all coins of degree $0$ (in-degree $0$ in the configuration graph); on $3 \times 3$, only $1$ of $120$ permutations is reachable across all $11,061$ reachable states.
   2. **Full $2 \times 2$:** $1$ reachable state ($0$ moves).
   3. **$R_1 = 2 \times 2$, $R_2 = 2 \times 2$ ($6$ coins):** $1,248$ reachable states, only $24/720$ permutations, all preserving the partition into three diagonal pairs.
   4. **Infinite Even-Half-Perimeter Bottleneck Obstruction:** For $R_1 = 1 \times 3$ or $R_1 = 1 \times 5$ (canonical $L_1$) paired with **any** rectangle $R_2 = w_2 \times h_2$ ($w_2, h_2 \ge 2$) of **even half-perimeter** $w_2 + h_2 = 2m$ holding exactly $m + 2$ coins ($|L_2| + 2$), **every coin of $L_1$ — including the interior coin $(0, 2)$ of $1 \times 5$ — has orbit size $1$ in the reachable permutation group fixing the occupied set $C$ under all valid $2$-adjacent move sequences** (even without assuming span preservation). Verified by exhaustive BFS on `1x3 + 2x2` ($52$ states, $4$ permutations, exact orbits) and `1x5 + 2x2` ($10,716$ states, $4$ permutations, orbits $[1, 1, 1, 2, 2, 2, 2]$), and by exact $4$-coin span verification on `3x3` and `2x4`.

All finite gadgets, all base cases, all $99$ rectangles $2 \le w, h \le 11$ ($(w,h) \ne (2,2)$, $673$ exact $e$-swaps, $235$ sequentially $2$-adjacent round-trips for $2 \le w, h \le 6$), all $1,316$ intermediate canonical densities for $2 \le w, h \le 9$, Lemma 1, Lemma 2, Theorem 2's $U_k$-path covers, Proposition 3, and Proposition 4 are mechanically verified in exact integer arithmetic by `verify.py`.

---

## Definitions and Notation

On the square grid $\mathbb{Z}^2$ (vertices adjacent when at Manhattan distance $1$), a move transfers a coin from an occupied vertex $u$ to an unoccupied vertex $v$ such that $v$ has at least $2$ occupied neighbors in $C \setminus \{u\}$. The **span** $\operatorname{span}(C)$ is the closure obtained by repeatedly adding every vertex adjacent to at least $2$ vertices already in the set. Notice that every valid move places a coin inside $\operatorname{span}(C)$, so **$\operatorname{span}$ is monotonically non-increasing** along any valid move sequence; in particular, any valid sequence starting and ending at the same occupied set $C$ must satisfy $\operatorname{span}(C') = \operatorname{span}(C)$ at every intermediate state $C'$. A move is **span-preserving** on a rectangle $R = [0, w-1] \times [0, h-1]$ if $\operatorname{span}(C') = R$ after the move.

For any finite $S \subset \mathbb{Z}^2$, the boundary perimeter of the union of unit squares centered at $S$ is $\operatorname{perim}(S) = 4|S| - 2|E(S)|$, where $E(S)$ is the set of adjacent pairs in $S$. Adding a cell with $d \ge 2$ neighbors changes the perimeter by $4 - 2d \le 0$, so
$$\operatorname{perim}(\operatorname{span}(S)) \;\le\; \operatorname{perim}(S) \;=\; 4|S| - 2|E(S)|.$$
For a rectangle $R = [0, w-1] \times [0, h-1]$, $\operatorname{perim}(R) = 2(w + h)$, recovering DDV's `Lemma \ref{min chain size}` ($|S| \ge \lceil (w+h)/2 \rceil$) with equality when $w + h = 2m$ is even only if $|E(S)| = 0$ ($S$ is an independent set).

For $w, h \ge 2$, the **canonical $L$** of $R = [0, w-1] \times [0, h-1]$ (`coins.tex:L1029-1041`) is obtained by listing the $w + h - 1$ boundary vertices
$$P = \bigl((0, h-1), (0, h-2), \dots, (0, 0), (1, 0), \dots, (w-1, 0)\bigr),$$
taking every second vertex starting at $(0, h-1)$, and appending $(w-1, 0)$ if not already selected. Thus $|L| = \lceil (w+h)/2 \rceil$ and $\operatorname{span}(L) = R$:
- **If $h$ is odd ($h = 2m+1, m \ge 1$):** vertical leg $\{(0, 2j) : 0 \le j \le m\}$; horizontal leg $\{(2i, 0) : 1 \le i \le \lfloor (w-1)/2 \rfloor\}$, plus $(w-1, 0)$ if $w$ is even.
- **If $h$ is even ($h = 2m+2, m \ge 0$):** vertical leg $\{(0, 2j+1) : 0 \le j \le m\}$; horizontal leg $\{(2i+1, 0) : 0 \le i \le \lfloor (w-2)/2 \rfloor\}$, plus $(w-1, 0)$ if $w$ is odd.

The only possible distance-$1$ step in $L$ is the final pair $\{(w-2, 0), (w-1, 0)\}$, which occurs precisely when $w + h$ is odd.

In DDV's **canonical configuration** (`coins.tex:L1053-1060`, `canonical.eps`), the $wh - |L|$ cells of $R \setminus L$ are ordered $z_0, z_1, \dots, z_{wh-|L|-1}$ in **row-major leftmost-bottommost order** ($y = 0, 1, \dots, h-1$ outer loop, $x = 0, 1, \dots, w-1$ inner loop, skipping $L$), and the canonical configuration of $n_R = |L| + k$ coins is $C_k := L \cup \{z_0, \dots, z_{k-1}\}$.

We write a move sequence as a list of `(src, dst)` pairs, where whichever coin currently occupies `src` jumps to `dst`, composed left-to-right (so $\sigma_1 \sigma_2$ executes $\sigma_1$ first, then $\sigma_2$). We write $\sigma^{-1}$ for the reversed list of inverted moves `(dst, src)`. A move sequence preserves $\operatorname{span} = R$ when embedded inside a larger rectangle $R$ with fixed coins outside its local bounding box $B \subseteq R$, provided every move stays inside $B$ and preserves $\operatorname{span}(C \cap B) = B$ at every intermediate step.

---

## Section 1: Near-Full Rectangles (Lemma 1 and Theorem 2)

**Lemma 1 ($2 \times 3$ Full-Group Lemma).** *On $Q = [0, 1] \times [0, 2]$ with $5$ coins and $1$ empty cell, every permutation of the $5$ coins fixing the occupied set is reachable by valid moves inside $Q$ preserving $\operatorname{span}(C) = Q$ at every step.*

*Proof.* Verified by exhaustive BFS (`verify.py`, Suite 1): starting from $Q \setminus \{(1, 2)\}$, all $720 = 6!/1$ reachable states preserve $\operatorname{span}(C) = Q$, and all $120 = 5!$ permutations of the initial $5$-cell occupied set are reached. $\square$

**Lemma 2 (Complement-graph connectivity).** *For any rectangle $R = [0, w-1] \times [0, h-1]$ with $w \ge 2, h \ge 2, \max(w, h) \ge 3$, the graph $\overline{G_R}$ with vertex set $R$ and edges $\{u, v\}$ whenever $\|u - v\|_1 \ge 2$ is connected.*

*Proof.* By symmetry, assume $h \ge 3$. Any vertex $(x, y)$ with $y \ge 2$ is adjacent in $\overline{G_R}$ to $(x, 0)$, and any vertex $(x, y)$ with $y \le h - 3$ is adjacent to $(x, h - 1)$. Since $h \ge 3$, $\|(x, 0) - (x, h-1)\|_1 = h - 1 \ge 2$, so every vertex in column $x$ is connected to $(x, 0)$. For any $x \in \{0, \dots, w-2\}$, $\|(x, 0) - (x+1, h-1)\|_1 = h \ge 3 \ge 2$, linking adjacent columns. Hence $\overline{G_R}$ is connected. $\square$

**Proof of Theorem 2.** Let $R$ satisfy $w, h \ge 2$, $\max(w, h) \ge 3$, and let $C \subset R$ have $|C| = wh - 1$ with unique empty cell $u_0$. Since every cell of $R$ has at least $2$ neighbors in $R$, for every coin at $v \in C$ with $\|v - u_0\|_1 \ge 2$:
1. $u_0$ has all its $\ge 2$ neighbors in $C \setminus \{v\}$, so moving $v \to u_0$ is valid;
2. $v$ has all its $\ge 2$ neighbors in $(C \setminus \{v\}) \cup \{u_0\}$, so $\operatorname{span}$ immediately recovers $v$ and equals $R$.

Thus every edge of $\overline{G_R}$ incident to the current hole gives a valid, reversible, span-preserving hole-move.

By symmetry, assume $h \ge 3$ (otherwise transpose and use $3 \times 2$ subrectangles). Consider all $2 \times 3$ subrectangles $Q(x, y) := [x, x+1] \times [y, y+2]$ for $(x, y) \in [0, w-2] \times [0, h-3]$. Pick $(x_0, y_0)$ with $u_0 \in Q(x_0, y_0)$, and order all $m = (w-1)(h-2)$ subrectangles as $Q_1, Q_2, \dots, Q_m$ by breadth-first search on the grid $[0, w-2] \times [0, h-3]$ starting from $(x_0, y_0)$. Set $U_k := Q_1 \cup \dots \cup Q_k$. Then:
- $U_1 = Q_1 \ni u_0$, and $U_m = R$;
- for each $k \in \{1, \dots, m - 1\}$, $Q_{k+1}$ differs by a unit shift from some $Q_i \subseteq U_k$, so $|U_k \cap Q_{k+1}| \ge 3$ (a $1 \times 3$ strip on a horizontal shift, or a $2 \times 2$ square on a vertical shift).

We prove by induction on $k = 1, \dots, m$ that (a) $\overline{G_{U_k}}$ (the induced subgraph of $\overline{G_R}$ on $U_k$) is connected, and (b) the reachable permutation group $G(C)$ fixing $C$ contains $\operatorname{Sym}(U_k \setminus \{u_0\})$ (fixing $R \setminus U_k$ pointwise).

*Base case ($k = 1$):* $\overline{G_{Q_1}}$ is connected by Lemma 2, and Lemma 1 applied directly inside $Q_1$ yields $\operatorname{Sym}(Q_1 \setminus \{u_0\})$.

*Inductive step ($k \to k + 1$):* By Lemma 2, $\overline{G_{Q_{k+1}}}$ is connected; since $\overline{G_{U_k}}$ is connected and $U_k \cap Q_{k+1} \ne \emptyset$, $\overline{G_{U_{k+1}}} \supseteq \overline{G_{U_k}} \cup \overline{G_{Q_{k+1}}}$ is connected, proving (a). For (b), pick any cell $u \in U_k \cap Q_{k+1}$ and let $\gamma$ be a path in $\overline{G_{U_k}}$ from $u_0$ to $u$ (**staying wholly inside $U_k$**). Sliding the hole along $\gamma$ realizes a bijection $\tau_\gamma : R \setminus \{u_0\} \to R \setminus \{u\}$ that fixes every coin outside $U_k$ pointwise (in particular, every coin in $Q_{k+1} \setminus U_k$) and maps $U_k \setminus \{u_0\}$ onto $U_k \setminus \{u\}$. Applying Lemma 1 inside $Q_{k+1}$ (with hole at $u$) and reversing $\gamma^{-1}$ conjugates $\operatorname{Sym}(Q_{k+1} \setminus \{u\})$ back to $C$, yielding $\operatorname{Sym}(S) \le G(C)$ where
$$S \;:=\; \tau_\gamma^{-1}(Q_{k+1} \setminus \{u\}) \;=\; (Q_{k+1} \setminus U_k) \;\cup\; \tau_\gamma^{-1}\bigl((U_k \cap Q_{k+1}) \setminus \{u\}\bigr).$$
Because $|U_k \cap Q_{k+1}| \ge 3$, we have $|S \cap (U_k \setminus \{u_0\})| = |(U_k \cap Q_{k+1}) \setminus \{u\}| \ge 2 \ge 1$, and $(U_k \setminus \{u_0\}) \cup S = U_{k+1} \setminus \{u_0\}$. Two full symmetric groups $\operatorname{Sym}(U_k \setminus \{u_0\})$ and $\operatorname{Sym}(S)$ whose supports overlap generate $\operatorname{Sym}(U_{k+1} \setminus \{u_0\})$ (for $a \in A \setminus B$, $b \in B \setminus A$, and $z \in A \cap B$, $(a, b) = (a, z)(b, z)(a, z)$). At $k = m$, $U_m = R$, so $G(C) = \operatorname{Sym}(R \setminus \{u_0\}) = S_{wh-1}$. $\square$

---

## Section 2: Proof of the Main Theorem ($e$-Swaps and $S_{|L|+2}$)

### 2.1 Normalizing Sequentially $2$-Adjacent Extra Coins to $(s_1, s_2)$ and Back

Define standard positions $(s_1, s_2) \in (R \setminus L)^2$ by:
- $h$ odd, $w = 2$: $s_1 = (0, 1)$, $s_2 = (1, 1)$;
- $h$ odd, $w \ge 3$: $s_1 = (0, 1)$, $s_2 = (1, 0)$;
- $h$ even (all $w \ge 2$): $s_1 = (0, 0)$, $s_2 = (1, 1)$.

In every case, $s_1$ is adjacent to two coins of $L$ ($(0, 0), (0, 2)$ if $h$ odd; $(0, 1), (1, 0)$ if $h$ even), and $s_2$ is adjacent to two coins of $L \cup \{s_1\}$ ($(0, 1), (1, 0)$ if $h$ odd, $w = 2$; $(0, 0), (2, 0)$ if $h$ odd, $w \ge 3$; $(0, 1), (1, 0)$ if $h$ even).

**Swapping $e_1$ and $e_2$ at $(s_1, s_2)$.** The following explicit sequences keep every coin of $L$ fixed, preserve $\operatorname{span} = R$ at every step, and swap $(s_1, s_2) \mapsto (s_2, s_1)$:
- $h$ odd, $w = 2$: `(0,1)->(1,2), (1,1)->(0,1), (1,2)->(1,1)` ($3$ moves).
- $h$ odd, $w \ge 3$: `(0,0)->(1,1), (0,1)->(1,2), (1,0)->(0,1), (1,2)->(1,0), (1,1)->(0,0)` ($5$ moves inside $[0,2] \times [0,2]$).
- $h$ even, $h \ge 4$: `(0,0)->(0,2), (1,1)->(0,0), (0,2)->(1,1)` ($3$ moves).
- $h = 2, w = 3$: `(0,0)->(2,1), (1,1)->(0,0), (2,1)->(1,1)` ($3$ moves).
- $h = 2, w \ge 4$: `(0,0)->(2,0), (1,1)->(0,0), (2,0)->(1,1)` ($3$ moves, since $(2,0) \notin L$).

**Forward and return normalization.** Let $(p, q) \in (R \setminus L)^2$ be distinct and sequentially $2$-adjacent to $L$: $p$ has $\ge 2$ neighbors in $L$, and $q$ has $\ge 2$ neighbors in $L \cup \{p\}$. Because $L$ stays fixed throughout (keeping $\operatorname{span} = R$ automatically), the following $7$-case rule moves $(p, q) \mapsto (s_1, s_2)$ preserving labels (`norm_fwd_moves` in `verify.py`):
1. $(p, q) = (s_1, s_2)$: $0$ moves;
2. $(p, q) = (s_2, s_1)$: apply the $(s_1, s_2)$ swap;
3. $p = s_2, q \ne s_1$: move $q \to s_1$ (valid since $s_1$ has $\ge 2$ neighbors in $L$), then apply the $(s_1, s_2)$ swap;
4. $q = s_1, p \ne s_2$: move $p \to s_2$ (valid since $s_2$ has $\ge 2$ neighbors in $L \cup \{s_1\}$), then apply the $(s_1, s_2)$ swap;
5. $p = s_1, q \ne s_2$: move $q \to s_2$;
6. $q = s_2, p \ne s_1$: move $p \to s_1$;
7. $\{p, q\} \cap \{s_1, s_2\} = \emptyset$: move $p \to s_1$, then $q \to s_2$.

**Valid return $(s_1, s_2) \mapsto (p, q)$** (note that literal reversal fails when $q$ relies on $p$ as its second neighbor; instead, place $p$ before $q$, `norm_back_moves` in `verify.py`):
1. $(p, q) = (s_1, s_2)$: $0$ moves;
2. $(p, q) = (s_2, s_1)$: apply the $(s_1, s_2)$ swap;
3. $s_1 = q, s_2 \ne p$: apply the $(s_1, s_2)$ swap (moving the $s_1$-occupant to $s_2$ and the $s_2$-occupant to $s_1 = q$), then move $s_2 \to p$ (valid since $p$ has $\ge 2$ neighbors in $L$);
4. $s_2 = p, s_1 \ne q$: apply the $(s_1, s_2)$ swap (placing the $s_1$-occupant at $s_2 = p$ and the $s_2$-occupant at $s_1$), then move $s_1 \to q$ (valid since $L \cup \{p\}$ is now occupied!);
5. $s_1 = p, s_2 \ne q$: move $s_2 \to q$ (valid since $L \cup \{p\}$ is occupied);
6. $s_2 = q, s_1 \ne p$: move $s_1 \to p$ (valid since $L$ is occupied);
7. $\{p, q\} \cap \{s_1, s_2\} = \emptyset$: move $s_1 \to p$ first (valid since $L$ is occupied), then $s_2 \to q$ second (valid since $L \cup \{p\}$ is now occupied).

In particular, swapping $e_1$ and $e_2$ at $(p, q)$ takes at most $5$ moves at $(s_1, s_2)$ and at most $9$ moves at any sequentially $2$-adjacent $(p, q)$ (in the overlap cases 3–6, only one $(s_1, s_2)$ swap is needed: e.g., for $p = s_2, q \ne s_1$, `q -> s1`, `(s1, s2)` swap, `s1 -> q` takes at most $7$ moves; for disjoint $(p, q)$, `p -> s1, q -> s2`, `(s1, s2)` swap, `s1 -> p, s2 -> q` takes at most $9$ moves). Finally, having $(e_1, e_2)$ together with at least one of $(c, e_1)$ or $(c, e_2)$ for every $c \in L$ generates the star $\{(c, e_1) : c \in L \cup \{e_2\}\}$, hence all of $S_{|L|+2}$.

### 2.2 Core Infinite-Family Building Blocks (Exact Inductions)

Every building block below operates strictly inside a local box $B \subseteq R$ and preserves $\operatorname{span}(C \cap B) = B$ at every single move.

**(1) Odd-height $w = 2$ Elevator `ELEV_W2_ODD` ($3$ moves inside $[0, 1] \times [0, 4]$):**
Given vertical-leg coins $(0, 0), (0, 2), (0, 4)$ and active triple $h = (1, 0), e_1 = (0, 1), e_2 = (1, 1)$:
1. `(1,0) -> (1,2)` (neighbors $(0,2), (1,1)$; $(1,0)$ recovered via $(0,0), (1,1)$);
2. `(0,1) -> (0,3)` (neighbors $(0,2), (0,4)$; $(0,1)$ recovered via $(0,0), (0,2)$);
3. `(1,1) -> (1,3)` (neighbors $(1,2), (0,3)$; $(1,1)$ recovered via $(0,1), (1,2)$).

This shifts the active triple by $(0, +2)$ to $h = (1, 2), e_1 = (0, 3), e_2 = (1, 3)$. Its reverse order `ELEV_W2_ODD_REV`:
1. `(0,3) -> (0,1)` (neighbors $(0,0), (0,2)$; $(0,3)$ recovered via $(0,2), (0,4)$);
2. `(1,3) -> (1,1)` (neighbors $(0,1), (1,2)$; $(1,3)$ recovered via $(0,3), (1,2)$);
3. `(1,2) -> (1,0)` (neighbors $(0,0), (1,1)$; $(1,2)$ recovered via $(0,2), (1,1)$)

restores the active triple preserving labels and span at every step.

**(2) Local $2 \times 3$ Swap `GADGET_HE` ($5$ moves inside $[0, 1] \times [0, 2]$):**
Given $(0, 0), (0, 2), h = (1, 0), e_1 = (0, 1), e_2 = (1, 1)$:
`(0,0)->(1,2), (0,2)->(0,0), (1,1)->(0,2), (0,0)->(1,1), (1,2)->(0,0)`.
Each move is $2$-adjacent and preserves $\operatorname{span} = [0, 1] \times [0, 2]$; the net effect swaps $(0, 2)$ with $e_2 = (1, 1)$, keeping $(0, 0), h, e_1$ fixed.

**(3) Universal Staircase Shift `STAIR_STEP` ($3$ moves inside $[0, 1] \times [0, 5]$):**
Given $c_{j-1} = (1, 0), c_j = (0, 1), c_{j+1} = (0, 3), c_{j+2} = (0, 5), e_1 = (1, 1), e_2 = (0, 2)$:
1. $c_j: (0, 1) \to (1, 2)$ (neighbors $e_1=(1,1), e_2=(0,2)$);
2. $e_1: (1, 1) \to (1, 3)$ (neighbors $c_j=(1,2), c_{j+1}=(0,3)$);
3. $e_2: (0, 2) \to (0, 4)$ (neighbors $c_{j+1}=(0,3), c_{j+2}=(0,5)$).

This shifts the staircase state up by $(0, +2)$, and `STAIR_STEP^{-1}` restores it identically, preserving $\operatorname{span} = [0, 1] \times [0, 5]$ at every step forward and backward.

**(4) Universal Staircase Swap `STAIR_PRE_TOP` + `STAIR_TOP_SWAP` ($2 + 6 + 2 = 10$ moves inside $[0, 1] \times [0, 3]$):**
Given $c_{j-1} = (1, 0), c_j = (0, 1), c_{j+1} = (0, 3), e_1 = (1, 1), e_2 = (0, 2)$:
- `STAIR_PRE_TOP`: `(0,1)->(1,2), (1,1)->(1,3)`;
- `STAIR_TOP_SWAP`: `(0,3)->(1,1), (1,2)->(0,1), (0,2)->(1,2), (1,1)->(0,2), (1,2)->(0,3), (0,1)->(1,2)` swaps $c_{j+1} = (0, 3)$ with $e_2 = (0, 2)$ while fixing $c_{j-1}, c_j, e_1$ and preserving $\operatorname{span} = [0, 1] \times [0, 3]$;
- `STAIR_PRE_TOP^{-1}` returns all coins to the start of step $j$ with $c_{j+1}$ and $e_2$ swapped.

**(5) Staircase Entry Bridges:**
- `STAIR_START_HODD_W3` ($3$ moves inside $[0, 2] \times [0, 4]$): from $(0,0),(0,2),(0,4),(2,0)$ and $e_1=(0,1), e_2=(1,0)$: `(0,0)->(1,1), (0,1)->(1,2), (1,0)->(0,3)`.
- `STAIR_START_HEVEN` ($4$ moves inside $[0, 1] \times [0, 5]$): from $(0,1),(0,3),(0,5),(1,0)$ and $e_1=(0,0), e_2=(1,1)$: `(0,0)->(0,2), (0,1)->(1,2), (0,2)->(1,3), (1,1)->(0,4)`.

**(6) Horizontal Step-$1$ Tail Swaps `TAIL_END_SWAP_30` / `TAIL_END_SWAP_40` (inside $[0, 4] \times [0, 1]$):**
Given $(0,1), (1,0), (3,0), (4,0)$ and extra coins at $(1,1), (2,0)$:
- `TAIL_END_SWAP_30` ($3$ moves): `(3,0)->(2,1), (1,1)->(3,0), (2,1)->(1,1)` swaps $(3,0)$ with $(1,1)$.
- `TAIL_END_SWAP_40` ($7$ moves): `(1,0)->(2,1), (1,1)->(3,1), (2,0)->(4,1), (4,0)->(1,1), (3,1)->(4,0), (4,1)->(2,0), (2,1)->(1,0)` swaps $(4,0)$ with $(1,1)$.

### 2.3 Complete Case Analysis for All $(w, h)$ with $w, h \ge 2, \max(w, h) \ge 3$

Every fixed-size gadget named below is listed explicitly in `verify.py` and verified to keep all coins outside its local box fixed and preserve $\operatorname{span}$ at every step:

1. **$w = 2, h \ge 3$ odd** ($(s_1, s_2) = ((0,1), (1,1))$): $(0,0)$ via `GADGET_E` ($3$); $(1,0)$ via `GADGET_D` ($3$); $(0, 2j)$ ($j \ge 1$) via $j-1$ shifts of `ELEV_W2_ODD`, `GADGET_HE` shifted by $(0, 2(j-1))$, and $j-1$ shifts of `ELEV_W2_ODD_REV` (total $6j - 1 \le 3h - 4$ moves).
2. **$w = 2, h \ge 4$ even** ($(s_1, s_2) = ((0,0), (1,1))$): $h = 4$ via `W2_H4_SWAP_03/01/10`; $h \ge 6$ via `W2_HEVEN_SWAP_01/03/10`, and for $(0, 2j+1)$ ($j \ge 2$) via `STAIR_START_HEVEN`, $j-2$ shifts of `STAIR_STEP`, `STAIR_PRE_TOP + STAIR_TOP_SWAP + STAIR_PRE_TOP^{-1}`, and reverse.
3. **$h = 2, w \ge 3$:** $w = 3$ via explicit $5$-, $3$-, $5$-move swaps; $w = 4$ and $w \ge 6$ even by exact transposition of Case 2; $w \ge 5$ odd via `H2_W5_SWAP_01` (inside $[0,3] \times [0,1]$, using $(3,0)$), transposed `W2_H4_SWAP_01` for $(1,0)$, and pre-move `(0,0)->(2,0)` + transposed horizontal staircase + `TAIL_END_SWAP_30/40` for $tx \ge 3$.
4. **$w \ge 3, h \ge 3, h$ odd** ($(s_1, s_2) = ((0,1), (1,0))$): vertical leg via `GADGET_A` ($8$), `GADGET_CORNER_LEG1` ($8$), and `STAIR_START_HODD_W3` staircase; horizontal leg via transposed `GADGET_CORNER_LEG1` for $(2,0)$, `HODD_W4_SWAP_30` ($7$) for $w=4, (3,0)$, transposed vertical staircase for $tx \ge 4$ even ($w$ odd or $tx \le w-3$), and transposed `STAIR_START_HODD_W3` + shifts + `TAIL_END_SWAP_30/40` for $w \ge 6$ even, $tx \in \{w-2, w-1\}$.
5. **$w \ge 3, h \ge 4, h$ even** ($(s_1, s_2) = ((0,0), (1,1))$): $(0,1),(1,0)$ via `HEVEN_W3_BASE_01/10` ($w=3$) or `HEVEN_W3_SWAP_01/10` ($w \ge 4$); vertical leg $(0,3)$ via `W2_HEVEN_SWAP_03` and $(0, 2j+1)$ ($j \ge 2$) via `STAIR_START_HEVEN` staircase; horizontal leg via `HEVEN_W3_SWAP_20` ($w=3$), `HEVEN_W4_SWAP_30` ($w=4$), and for $w \ge 5$ pre-move `(0,0)->(2,0)` + transposed horizontal staircase + `TAIL_END_SWAP_30/40` ($w$ odd, $tx \in \{w-2, w-1\}$).

Conjugating by `norm_fwd_moves` and `norm_back_moves` yields $O(w+h)$-move span-preserving $e$-swaps from any sequentially $2$-adjacent $(p, q)$, generating all of $S_{|L|+2}$. $\square$

---

## Section 3: All Intermediate Canonical Densities (Proof of Theorem 3)

Let $R = [0, w-1] \times [0, h-1]$ ($w, h \ge 2, \max(w, h) \ge 3$), $L = \text{canon\_L}(w, h)$, and let $z_0, z_1, \dots, z_{wh-|L|-1}$ list $R \setminus L$ in DDV's row-major leftmost-bottommost order (`coins.tex:L1059-1060`, `canonical.eps`). We first observe that $(z_0, \dots, z_{wh-|L|-1})$ is **sequentially $2$-adjacent** to $L$:
- If $z_r = (x, 0)$, then $x < w - 1$, and either $x = 0$ ($h$ even, neighbors $(0,1),(1,0) \in L$) or $x \ge 1$ (neighbors $(x-1,0),(x+1,0) \in L$).
- If $z_r = (0, y)$ with $y \ge 1$, then $y < h - 1$ and both $(0, y-1), (0, y+1) \in L$.
- If $z_r = (x, y)$ with $x \ge 1, y \ge 1$, then both $(x, y-1)$ and $(x-1, y)$ precede $z_r$ in row-major order and hence lie in $L \cup \{z_0, \dots, z_{r-1}\}$.

Fix $k$ with $3 \le k \le wh - |L| - 2$, let $Z_k := \{z_0, \dots, z_{k-1}\}$, $C_k := L \cup Z_k$, and let $u_0 := z_k = (x_u, y_u)$ be the first empty cell. We use two elementary tools (both staying inside $R$ and preserving $\operatorname{span} = R$ at every step):

- **Tool A (3-Move Extra-Coin Lemma):** Whenever $u_0$ has no neighbor in $Z_k$ (which holds whenever $y_u = 0$ or $x_u = 0$, since $u_0$'s two $2$-adjacent neighbors both lie in $L$), for every $0 \le i < j \le k - 1$ the $3$-move sequence `(z_i -> u_0, z_j -> z_i, u_0 -> z_j)` is valid (step 1: $u_0$'s neighbors lie in $L$; step 2: $z_i$'s $\ge 2$ neighbors in $L \cup \{z_0, \dots, z_{i-1}\}$ remain occupied since $i < j$; step 3: $z_j$'s $\ge 2$ neighbors in $L \cup \{z_0, \dots, z_{j-1}\}$ remain occupied), keeps $L$ untouched, and executes the exact transposition $(z_i, z_j)$, generating $\operatorname{Sym}(Z_k)$.
- **Tool B ($3 \times 2$ Horizontal Roller & Refill-Reversal):** Whenever $[a, a+2] \times [0, 1]$ holds the $5$ coins $\{(a,0),(a+1,0),(a+2,0),(a,1),(a+1,1)\}$ (with $(a+2, 1)$ empty), the **single move `(a, 1) -> (a+2, 1)`** has occupied neighbors $(a+1, 1), (a+2, 0)$, preserves span (recovering $(a, 1)$ from $(a, 0), (a+1, 1)$), and reverses in $1$ move via `(a+2, 1) -> (a, 1)` (neighbors $(a, 0), (a+1, 1)$); whenever $(a+3, 0)$ is also occupied, this yields the shifted $5$-coin $3 \times 2$ block on $[a+1, a+3] \times [0, 1]$ (ready for Lemma 1 or another roll step). Whenever a $1$-move refill `(r_x, 0) -> (x_e, 0)` (between two Row-$0$ non-$L$ positions, each flanked by its two Row-$0$ $L$-neighbors) is immediately followed by a roll `((x_e - 2, 1), (x_e, 1))`, its valid reverse executes `((x_e, 0), (r_x, 0))` **first** (flanked by $L$-neighbors) and `((x_e, 1), (x_e - 2, 1))` **second** (neighbors $(x_e - 1, 1)$ and $(x_e - 2, 0)$, which is occupied even if $r_x = x_e - 2$).

To prove $G(C_k) = \operatorname{Sym}(C_k)$, we exhibit valid span-preserving transpositions and Lemma-1 / Theorem-2 cliques whose union-find graph connects all of $C_k$, splitting into three exhaustive cases on $y_u$:

### Case 1: $y_u = 0$ (all $Z_k \subset \text{Row } 0$)
Tool A gives $\operatorname{Sym}(Z_k)$, and $(x_u + 1, 0) \in L$.
- **Subcase 1a ($h \ge 2$ even):** $Z_k = \{(0,0), (2,0), \dots, (x_u - 2, 0)\}$ with $x_u = 2k \ge 6$.
  1. Move $z_{k-1} = (x_u - 2, 0) \to (1, 1)$ (neighbors $(0,1),(1,0) \in L$). Now $[0, 2] \times [0, 1]$ holds $5$ coins (Lemma 1 links $(0,0),(1,0),(2,0),(0,1), z_{k-1}$). If $h \ge 4$, the coins in $[0,1] \times [0, h-1]$ are identically $\text{canon\_L}(2, h) \cup \text{std\_extras}(2, h)$, so Main Theorem Case 2 (staying inside $[0, 1] \times [0, h-1]$) swaps every vertical-leg coin $(0, 2j+1) \in L$ ($j \ge 1$) with $(0,0)$ or $z_{k-1}$. Rolling right via Tool B for $a = 0, \dots, x_u - 5$ links $[0, x_u - 3] \times \{0\}$.
  2. From $C_k$, apply `(z_{k-1} -> (1,1)), ((0,0) -> (2,1))` (keeping $(0,1),(1,0)$ fixed so $(0,0)$ stays in span), roll $a = 1, \dots, x_u - 5$ to reach $(x_u - 4, 1), (x_u - 3, 1)$, apply the refill-roll pair `(z_1 = (2,0) -> (x_u - 2, 0))` + `((x_u - 4, 1) -> (x_u - 2, 1))` (note $x_u - 2 \ge 4 > 2$): Lemma 1 on $[x_u - 3, x_u - 1] \times [0, 1]$ links $(x_u - 1, 0)$ (reversing cleanly via Tool B). Finally, appending `((x_u - 3, 1) -> (x_u - 1, 1)), ((x_u - 2, 0) -> (x_u, 0))` places $[x_u - 2, w-1] \times [0, 1]$ in the exact transposed horizontal staircase state with origin $o_x = x_u - 2$, so transposed `STAIR_STEP` + `STAIR_PRE_TOP`/`STAIR_TOP_SWAP` (or `TAIL_END_SWAP_30/40` for the step-$1$ tail when $w + h$ is odd) swaps every remaining horizontal-leg coin $(x, 0) \in L$ ($x > x_u$) into the connected component.
- **Subcase 1b ($h \ge 3$ odd):** $Z_k = \{(1,0), (3,0), \dots, (x_u - 2, 0)\}$ with $x_u = 2k + 1 \ge 7$.
  1. Move `z_{k-1} = (x_u - 2, 0) -> (0, 1)` (neighbors $(0,0),(0,2) \in L$) and `z_{k-2} = (x_u - 4, 0) -> (1, 1)` (neighbors $(0,1),(1,0)$). Now $[0, 2] \times [0, 1]$ holds $5$ coins (Lemma 1 links $(0,0),(1,0),(2,0), z_{k-1}, z_{k-2}$) and $[0, 1] \times [0, 2]$ holds $5$ coins (`ELEV_W2_ODD` + `GADGET_HE` + `ELEV_W2_ODD_REV` swaps every $(0, 2j) \in L, j \ge 1$).
  2. Roll right $a = 0, \dots, x_u - 7$ (linking $[0, x_u - 5] \times \{0\}$); apply refill-roll `(z_0 = (1,0) -> (x_u - 4, 0))` + `((x_u - 6, 1) -> (x_u - 4, 1))` (Lemma 1 links $[x_u - 5, x_u - 3] \times [0, 1]$); roll `((x_u - 5, 1) -> (x_u - 3, 1))`; apply refill-roll `((x_u - 4, 0) -> (x_u - 2, 0))` + `((x_u - 4, 1) -> (x_u - 2, 1))` (Lemma 1 links $[x_u - 3, x_u - 1] \times [0, 1]$); then append `((x_u - 3, 1) -> (x_u - 1, 1)), ((x_u - 2, 0) -> (x_u, 0))` and apply the horizontal staircase at $o_x = x_u - 2$ for every $(x, 0) \in L$ ($x > x_u$), reversing via Tool B.

### Case 2: $y_u = 1$ (Row $0$ is completely full)
- **Subcase 2a ($x_u = 0$):** Here $(0, 1) \notin L$, so $h \ge 3$ is odd and $Z_k = \{(1,0), (3,0), \dots, (2k-1, 0)\}$ ($x_{e_1} = 2k - 3 \ge 3$, $x_{e_2} = 2k - 1 \le w - 2$). Tool A via $u_0 = (0, 1)$ gives $\operatorname{Sym}(Z_k)$. Apply `z_{k-1} -> (0,1), z_{k-2} -> (1,1)` for Lemma 1 on $[0, 2] \times [0, 1]$ and `ELEV_W2_ODD` + `GADGET_HE` on the vertical leg; then roll across Row $0$ with the two Tool-B refill-rolls `z_0 -> (x_{e_1}, 0)` and `(x_{e_1}, 0) -> (x_{e_2}, 0)`, and continue rolling right to $w - 1$.
- **Subcase 2b ($x_u = 1$):** Here $(0, 1)$ is occupied, $u_0 = (1, 1)$ is empty, and $Z_k \cap \text{Row } 0$ has last element $z_{\mathrm{far}} = (x_f, 0)$ with $x_f \ge 4$ ($h$ even, $r := (2, 0) \in Z_k \setminus \{z_{\mathrm{far}}\}$) or $x_f \ge 3$ ($h$ odd, $r := (1, 0) \in Z_k \setminus \{z_{\mathrm{far}}\}$). Move `z_far -> (1, 1)` (neighbors $(0,1),(1,0)$): Lemma 1 covers $[0, 2] \times [0, 1]$, `ELEV_W2_ODD`+`GADGET_HE` ($h$ odd) or Main Theorem Case 2 ($h \ge 4$ even) covers the vertical leg, and Tool B rolling across Row $0$ with the single refill-roll `(r -> z_far)` + `((x_f - 2, 1) -> (x_f, 1))` covers all of Row $0$ up to $w - 1$.
- **Subcase 2c ($x_u \ge 2$, hence $w \ge 3$):** The $(x_u + 1) \times 2$ subrectangle $[0, x_u] \times [0, 1]$ has $1$ empty cell $u_0 = (x_u, 1)$, so Theorem 2 gives $\operatorname{Sym}([0, x_u] \times [0, 1] \setminus \{u_0\})$. Tool B rolling from $a = x_u - 2$ to $w - 3$ connects the rest of Row $0$. Since $[0, 1] \times [0, 1]$ is full, `ELEV_W2_ODD` + `GADGET_HE` ($h$ odd) or Main Theorem Case 2 ($h \ge 4$ even) connects every vertical-leg coin $(0, y) \in L$ ($y \ge 2$).

### Case 3: $y_u \ge 2$ (Bottom rectangle $B := [0, w-1] \times [0, y_u - 1]$ is completely full)
Let $F := B \cup \{(x, y_u) : 0 \le x < x_u\}$ be the filled prefix.
1. **Connecting all of $F$:**
   - If $w = 2, y_u = 2$: since $x_u = 0$ has $k = 2 < 3$, necessarily $x_u = 1$ and $F \cup \{u_0\} = [0, 1] \times [0, 2]$, so Lemma 1 directly gives $\operatorname{Sym}(F)$.
   - Otherwise $B$ satisfies $w \ge 2, y_u \ge 2, \max(w, y_u) \ge 3$ ($|B| \ge 6$). At most one cell of $B$ is adjacent to $u_0$ (namely $(x_u, y_u - 1)$), so pick two distinct $v_1, v_2 \in B \setminus \{(x_u, y_u - 1)\}$. For each $v_i$, moving $v_i \to u_0$ is valid and span-preserving (every cell of $B$ has $\ge 2$ neighbors in $B$), leaving $B$ with $1$ hole at $v_i$; Theorem 2 on $B$ and returning $u_0 \to v_i$ yields $\operatorname{Sym}(B \setminus \{v_i\})$. Together $\operatorname{Sym}(B \setminus \{v_1\})$ and $\operatorname{Sym}(B \setminus \{v_2\})$ generate $\operatorname{Sym}(B)$.
   - If $x_u \ge 1$: the $2 \times 3$ box $[x_u - 1, x_u] \times [y_u - 2, y_u]$ has $5$ coins and hole $u_0$, so Lemma 1 links $(x_u - 1, y_u)$ into $B$. For every $0 \le x \le x_u - 2$, take $v_B := (x_u, y_u - 2) \in B$ ($\|v_B - (x, y_u)\|_1 \ge 4 \ge 2$): the $3$-move span-preserving sequence `((x, y_u) -> u_0, v_B -> (x, y_u), u_0 -> v_B)` (noting $(x, y_u)$ has occupied neighbors $(x, y_u - 1) \in B$ and $(x+1, y_u) \in F$) transposes $(x, y_u)$ with $v_B$, completing $\operatorname{Sym}(F)$.
2. **Connecting the upper vertical leg $L_{\mathrm{up}} := \{(0, y) \in L : y > y_u\}$ (if nonempty):**
   Let $y_1 := \min\{y > y_u : (0, y) \in L\} \in \{y_u + 1, y_u + 2\}$.
   - *If $y_1 = y_u + 1$* ($(0, y_u) \notin L$): load $[0, 1] \times [y_u - 1, y_u + 1]$ to its $5$-coin state via: $0$ moves if $x_u \ge 2$; `((0, y_u - 2) -> (1, y_u))` if $x_u = 1$; or `((1, y_u - 2) -> (0, y_u)), ((0, y_u - 2) -> (1, y_u))` if $x_u = 0$ (whose valid return is `((0, y_u) -> (1, y_u - 2))` first — valid since $(w, y_u) \ne (2, 2)$ implies either $(2, y_u - 2) \in B$ or $(1, y_u - 3) \in B$, giving $(1, y_u - 2)$ two neighbors — followed by `((1, y_u) -> (0, y_u - 2))`). Then for every $(0, y) \in L_{\mathrm{up}}$, apply `ELEV_W2_ODD` shifts from $y_u - 1$, `GADGET_HE`, `ELEV_W2_ODD_REV`, and the setup return, swapping $(0, y)$ into $F$.
   - *If $y_1 = y_u + 2$* ($(0, y_u) \in L$, hence $x_u \ge 1$): load $[0, 1] \times [y_u, y_u + 2]$ to its $5$-coin state via `ELEV_W2_ODD` shifted by $(0, y_u - 2)$ if $x_u = 1$ (reversed by `ELEV_W2_ODD_REV`), or the $2$-move lift `((0, y_u - 1) -> (0, y_u + 1)), ((1, y_u - 1) -> (1, y_u + 1))` if $x_u \ge 2$ (directly reversible since $(0, y_u - 2), (0, y_u), (1, y_u - 2), (1, y_u)$ stay occupied). Then apply `ELEV_W2_ODD` shifts from $y_u$, `GADGET_HE`, `ELEV_W2_ODD_REV`, and the lift return for every $(0, y) \in L_{\mathrm{up}}$.

In every case the transposition graph connects all of $C_k$, proving $G(C_k) = S_{n_R}$. $\square$

---

## Section 4: Cross-Component Swaps and Exact Obstructions (Propositions 3 and 4)

**Proof of Proposition 3.** Let $R_2$ contain removable coins $e_1, e_2$ at sequentially $2$-adjacent cells $(s_1, s_2)$ over $C_2 := (C \cap R_2) \setminus \{e_1, e_2\}$ ($\operatorname{span}(C_2) = R_2$; when $R_2$ is a non-full canonical rectangle with $w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$, take $(s_1, s_2)$ to be the last two extra coins $z_{k-2}, z_{k-1}$ in DDV canonical order, or standard $(s_1, s_2)$ when $k = 2$; in every case, Main Theorem / Theorem 2 / Theorem 3 yield the full symmetric group on $C \cap R_2$, including the transposition $\sigma = (s_1, s_2)$ fixing $C_2$):

1. **$R_1 = 2 \times 2$, $C \cap R_1 = \{a, b\}$ at opposite corners $(0,0), (1,1)$:**
   - *Forward ($4$ span-preserving moves):* `s1 -> (1,0), s2 -> (0,1), (0,0) -> s1, (1,1) -> s2`. Both $(1,0),(0,1)$ are adjacent to $a, b$; after they are filled, $a, b$ are redundant in $R_1$ and jump to $s_1$ then $s_2$ in order (valid by sequential $2$-adjacency of $(s_1, s_2)$).
   - Permute the occupants of $s_1, s_2$ arbitrarily with coins of $R_2$ (when $R_2$ is a non-full canonical rectangle with $w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$).
   - *Valid non-literal return ($4$ span-preserving moves):* `s2 -> (1,1), s1 -> (0,0), (1,0) -> s1, (0,1) -> s2`. (Crucially, $(1,0) \to s_1$ precedes $(0,1) \to s_2$ so $s_1$ is occupied before $s_2$ is refilled; literal reversal fails whenever $s_2$ relies on $s_1$ as its second neighbor, as verified in `verify.py`, Suite 6.)

2. **$R_1 = 1 \times k$ (or $k \times 1$), $k \ge 4$, canonical $L_1$, interior coin $c = (0, t) \in L_1$ ($1 \le t \le k - 2$):**
   - **Case (a) — one neighbor occupied in $L_1$** (say $(0, t-1)$ empty and $(0, t+1) \in L_1$, which holds for $k = 4$ and for the step-$1$ coin $c = (0, k-2)$ of every even $k \ge 4$): the $4$ span-preserving moves
     $$\gamma \;=\; \bigl(s_1 \to (0, t-1),\; (0, t) \to s_1,\; s_2 \to (0, t),\; (0, t-1) \to s_2\bigr)$$
     execute the exact **$3$-cycle** $(c \mapsto s_1 \mapsto s_2 \mapsto c)$ while fixing every other coin (valid for any sequentially $2$-adjacent $R_2$, even $R_2 = 2 \times 2$). Composing with the transposition $\sigma = (s_1, s_2)$ inside any non-full canonical $R_2$ ($w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$) yields the exact transpositions $(c, s_2) = \gamma\sigma$ and $(c, s_1) = \sigma\gamma$ (taking at most $4 + 5 = 9$ moves at standard $(s_1, s_2)$). Moreover, whenever $s_2$ is independently $2$-adjacent to $C_2$ (e.g., $R_2 = 2 \times 2$), the $5$ span-preserving moves
     $$\bigl(s_1 \to (0, t-1),\; (0, t) \to s_1,\; s_2 \to (0, t),\; s_1 \to s_2,\; (0, t-1) \to s_1\bigr)$$
     directly execute the exact transposition $(c, s_2)$ fixing $e_1$ and all other coins (and $5$ moves is minimal, as verified by exhaustive BFS in `verify.py`, Suite 6).
   - **Case (b) — $k \ge 6$ and both $(0, t-1), (0, t+1)$ empty** (assuming canonical non-full $R_2$ with $w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$, so $\sigma = (s_1, s_2)$ is realizable in $R_2$):
     - If $k \ge 6$ is even and $t = k - 4$ (so $(0, t+2), (0, t+3) \in L_1$): the $6$ span-preserving moves
       $$\beta \;=\; \bigl(s_1 \to (0, t-1),\; s_2 \to (0, t+1),\; (0, t) \to s_1,\; (0, t+2) \to (0, t),\; (0, t-1) \to (0, t+2),\; (0, t+1) \to s_2\bigr)$$
       execute the exact $3$-cycle $((0, t),\, s_1,\, (0, t+2))$ (leaving $s_2$ and all other coins fixed; at step 4, $(0, t+2)$ is recovered in span from $(0, t+1)$ and $(0, t+3) \in L_1$). Composing $\beta\,\sigma\,\beta^2$ executes the exact transposition $((0, t), s_2)$!
     - Otherwise, either $t \le k - 6$ ($k$ even) or $t \le k - 5$ ($k$ odd) — or $t = k - 3$ ($k \ge 7$ odd), which is covered as $(0, t'+2)$ for $t' = k - 5$! For any $t$ with $(0, t+2), (0, t+4) \in L_1$ and $(0, t+3)$ empty, the $7$ span-preserving moves
       $$\tau \;=\; \bigl(s_1 \to (0, t-1),\; s_2 \to (0, t+1),\; (0, t) \to (0, t+3),\; (0, t+2) \to (0, t),\; (0, t-1) \to (0, t+2),\; (0, t+1) \to s_1,\; (0, t+3) \to s_2\bigr)$$
       execute the $4$-cycle $((0, t) \mapsto s_2 \mapsto s_1 \mapsto (0, t+2) \mapsto (0, t))$. Setting $\alpha := \tau \sigma$ yields the exact $3$-cycle $((0, t),\, s_1,\, (0, t+2))$ fixing $s_2$ and all other coins; then $\alpha\,\sigma\,\alpha^2$ executes the exact transposition $((0, t), s_2)$ and $\alpha^2\,\sigma\,\alpha$ executes the exact transposition $((0, t+2), s_2)$. Thus every interior coin of every $1 \times k$ ($k \ge 6$) swaps cleanly with $e_2$ regardless of the parity of $w_2 + h_2$.
   - **Case (c) — $k = 5$, unique interior coin $c = (0, 2)$:**
     - *Lower bound ($\ge 6$ moves):* Both empty neighbors $(0, 1)$ and $(0, 3)$ must be filled ($2$ moves) before $(0, 2)$ can leave ($1$ move) without creating a span-breaking length-$2$ gap; refilling $(0, 2)$ ($1$ move) and emptying $(0, 1), (0, 3)$ ($2$ moves) requires at least $6$ moves total.
     - *Upper bound (when canonical $R_2$ has odd $w_2 + h_2$ OR $n_{R_2} \ge |L_2| + 3$):* In both cases, we identify a triple $(s_1, s_2, x)$ in $R_2$ such that $s_1, s_2$ are removable, $s_1$ has $\ge 2$ neighbors in $C_2$, $x \in C_2$ satisfies $\operatorname{span}((C_2 \setminus \{x\}) \cup \{s_1\}) = R_2$ and $\deg_{(C_2 \setminus \{x\}) \cup \{s_1\}}(x) \ge 2$, and $s_2$ has $\ge 2$ neighbors in $C_2 \cup \{s_1\}$:
       - If $n_{R_2} \ge |L_2| + 3$: take $x = z_0, s_1 = z_1, s_2 = z_2$ (the first three extra coins in DDV canonical order; $L_2 \subseteq C_2 \setminus \{z_0\}$ spans $R_2$ automatically, and sequential $2$-adjacency gives all three degree conditions!).
       - If $n_{R_2} = |L_2| + 2$ and $w_2 + h_2$ is odd ($w_2, h_2 \ge 2$): normalize $(e_1, e_2)$ inside $R_2$ (by Section 2.1) to the sequentially $2$-adjacent pair $(s_1, s_2)$ defined by: $(s_1, s_2, x) = ((0,1), (1,1), (0,0))$ if $w_2 = 2$; $((0,0), (1,1), (1,0))$ if $w_2 = 3$ ($h_2$ even); $((w_2 - 3, 0), (0, 1), (w_2 - 2, 0))$ if $w_2 \ge 4$ even ($h_2 \ge 3$ odd); and $((w_2 - 3, 0), (0, 0), (w_2 - 2, 0))$ if $w_2 \ge 5$ odd ($h_2 \ge 2$ even). In every case, $x$ is adjacent to $s_1$ and to the step-$1$ endpoint $(w_2 - 1, 0) \in L_2$ (or $(1,0) \in L_2$ when $w_2 = 2$), so $(L_2 \setminus \{x\}) \cup \{s_1\}$ immediately recovers $x$ in span and gives $x$ degree $\ge 2$.
       Then the $6$ span-preserving moves
       $$\bigl(s_1 \to (0, 1),\; s_2 \to (0, 3),\; (0, 2) \to s_1,\; x \to (0, 2),\; (0, 1) \to x,\; (0, 3) \to s_2\bigr)$$
       execute the exact $3$-cycle $((0, 2),\, s_1,\, x)$ fixing all other coins; post-composing (resp. pre-composing) with swapping $\{s_1, x\}$ inside $R_2$ (Main Theorem / Theorem 2 / Theorem 3) yields the exact transposition $((0, 2), x)$ (resp. $((0, 2), s_1)$). $\square$

**Proof of Proposition 4.**
1. *Non-$2$-adjacent extra coins:* For every odd $w, h \ge 3$, $L$ is an independent set (every consecutive pair at distance $2$), and every cell of $L$ lies on $x = 0$ or $y = 0$. Taking $p = (w-1, h-1)$ and $q = (w-2, h-2)$ (both with $x \ge 1, y \ge 1$ and $\|p - q\|_1 = 2$), every coin in $C = L \cup \{p, q\}$ has degree $0$ in $C$. Any valid move $u \to v$ ending at $C$ requires $\deg_{C \setminus \{v\}}(v) \ge 2$, impossible; hence $C$ has in-degree $0$ and only the identity permutation returns to $C$. Full BFS on $3 \times 3$ visits $11,061$ states with $1/120$ reachable permutation (`verify.py`, Suite 3).
2. *Full $2 \times 2$:* $0$ empty cells $\implies$ $1$ state (`verify.py`, Suite 5).
3. *$R_1 = 2 \times 2, R_2 = 2 \times 2$ ($6$ coins):* Full BFS visits $1,248$ states and $24/720$ permutations, all preserving the unordered partition into the three diagonal pairs $\{\{0,1\}, \{2,3\}, \{4,5\}\}$ (`verify.py`, Suite 5).
4. *Infinite Even-Half-Perimeter Bottleneck Obstruction:* Let $R_1 = 1 \times (2r + 1)$ with $r \in \{1, 2\}$ ($1 \times 3$ or $1 \times 5$) holding canonical $L_1$, and $R_2 = w_2 \times h_2$ ($w_2, h_2 \ge 2$) with even half-perimeter $w_2 + h_2 = 2m$ holding $m + 2$ coins. Because $\operatorname{span}$ is monotonically non-increasing under all valid $2$-adjacent moves, every intermediate state $C' = C'_1 \cup C'_2$ along any valid sequence returning to the occupied set $C$ must satisfy $\operatorname{span}(C'_1) = R_1$ and $\operatorname{span}(C'_2) = R_2$, hence $|C'_1| \ge r + 1$, $|C'_2| \ge m$, and $(|C'_1|, |C'_2|) \in \{(r+1, m+2), (r+2, m+1), (r+3, m)\}$.
   - For $r = 1$ ($1 \times 3$), $L_1 = \{(0,0), (0,2)\}$ consists solely of endpoints, which can never leave $R_1$.
   - For $r = 2$ ($1 \times 5$), $L_1 = \{(0,0), (0,2), (0,4)\}$; endpoints $(0,0),(0,4)$ can never leave, and the interior coin $c = (0, 2)$ can leave $R_1$ only from $|C'_1| = 5$ (both $(0,1),(0,3)$ occupied) and $|C'_2| = m$ ($C'_2 = B$). Since $|B| = m$ and $\operatorname{span}(B) = R_2$, perimeter monotonicity gives $4m = \operatorname{perim}(R_2) \le 4m - 2|E(B)|$, so $|E(B)| = 0$ ($B$ is an independent set). At $|C'_1| = 5, |C'_2| = m$, no coin of $B$ can leave (size $m$ is minimum) or move inside $R_2$ (landing on a $2$-adjacent cell creates $\ge 2$ edges, dropping perimeter $\le 4m - 4 < 4m$). Once $c = (0, 2)$ jumps into $R_2$ at some cell $s_1$ with $\deg_B(s_1) \ge 2$, we enter a state with $C'_1 = \{(0,0), (0,1), (0,3), (0,4)\}$ and $C'_2 = B \cup \{c\}$ ($|E(B)| = 0$, $\deg_B(c) \ge 2$):
     - No coin of $C'_1$ can move inside $R_1$ (the unique empty cell $(0,2)$ has neighbors $(0,1),(0,3)$ which cannot move to it, and $(0,0),(0,4)$ are endpoints) or leave $R_1$ (the unique $3$-coin spanning set of $1 \times 5$ is $L_1 \ni (0,2)$).
     - No coin $x \in B$ can leave $R_2$: $C'_2 \setminus \{x\}$ has $m$ coins and $\ge \deg_B(c) - 1 \ge 1$ edge, so $\operatorname{perim}(C'_2 \setminus \{x\}) \le 4m - 2 < 4m$, breaking $\operatorname{span}(R_2) = R_2$.
     - No coin $x \in B$ can move inside $R_2$ to an empty $v \in R_2$: since $v$ has $\ge 2$ neighbors in $C'_2 \setminus \{x\}$, $(C'_2 \setminus \{x\}) \cup \{v\}$ has $m + 1$ coins and $\ge 1 + 2 = 3$ edges, so $\operatorname{perim} \le 4(m+1) - 6 = 4m - 2 < 4m$, breaking $\operatorname{span}(R_2) = R_2$.
     - Moving $c$ inside $R_2$ preserves $B$ and the exact same invariant; thus the **only** valid span-preserving exit from this trap is for $c$ itself to return to $(0, 2) \in R_1$.
   Hence every coin of $L_1$ has orbit size $1$ in the reachable permutation group fixing the occupied set $C$ (note that $(0, 2)$ can visit $s_1 \in R_2$ transiently before being forced back to $(0, 2)$). Exhaustive BFS confirms `1x3 + 2x2` ($52$ states, $4$ permutations, exact orbits $[\{(0,0)\}, \{(0,2)\}, \{(10,0),(11,1)\}, \{(10,0),(11,1)\}, \{(10,1),(11,0)\}, \{(10,1),(11,0)\}]$) and `1x5 + 2x2` ($10,716$ states, $4$ permutations, orbits $[1, 1, 1, 2, 2, 2, 2]$, $(0,2)$ fixed), contrasted with `1x4 + 2x2` ($1,920$ states, $120/120$ permutations on non-endpoints) (`verify.py`, Suite 5). $\square$

---

## Verification

Running `.venv/bin/python -B -W error -u targets/demaine-cs0204002-labeled-coins/verify.py` (exact integer arithmetic only, zero floats, zero `Div`/`FloorDiv`/`Pow`/`Mod`, imports only `collections.deque` and `itertools.combinations`) prints:
- `Suite 1 PASS: Lemma 1 (2x3 5-coin full S_5, 120/120 perms, 720 span-preserving states)`
- `Suite 2 PASS: Lemma 2 & Thm 2 (Gbar_R connected 48 rects; 72 U_k-path covers; 3x3 odd perm)`
- `Suite 3 PASS: Main Theorem verified (99 rects, 673 e-swaps max_len=34; 235 seq-2-adj round-trips; 3x3 deg-0 neg control: 1/120 perm in 11061 states)`
- `Suite 4 PASS: Theorem 3 verified across all 1316 intermediate canonical densities (2<=w,h<=9)`
- `Suite 5 PASS: Obstructions verified (2x2: 1; 1x3+2x2: 52/4 exact orbits; 1x5+2x2: 10716/4 trapped (0,2); 2x2+2x2: 1248/24; 3x3 & 2x4 bottleneck exact; 1x4+2x2: 1920/120)`
- `Suite 6 PASS: Cross-component swaps verified (2x2<->2x3 round-trip + neg ctrl; 1x4 4-move; 1x5>=6-move + 12 odd-perim R2 + 3 |L2|+3 R2; 1x6 & 1x7 exact transpositions with 3x3)`
- `PASS`
