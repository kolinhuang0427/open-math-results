# Complete Proof: Complexity of 3-Colorable Twinless Domino Tilings (`dmtcs.388`, §6)

All proofs are self-contained and verified by [verify.py](verify.py) using pure integer arithmetic. Each gadget is given by an explicit finite set of unit grid squares $(x, y) \in \mathbb{Z}^2$ (where $(x, y)$ denotes the unit square $[x, x+1] \times [y, y+1]$). Two squares are adjacent iff their Manhattan distance is $1$.

---

## 1. Color-Partition Graph Characterization

**Lemma 1.** *Let $P$ be a layout polygon, $M$ a perfect matching of $\rho(P)$, and $G(P, M)$ the simple graph obtained from the grid adjacency graph of $\rho(P)$ by contracting every edge NOT in $M$ (identifying connected components of unmatched-adjacent squares into vertices) and adding an edge between the components of $u$ and $v$ for each matched pair $\{u, v\} \in M$. Then for every integer $k \ge 2$:*
1. *$P$ admits a $k$-tiling inducing matching $M$ if and only if $G(P, M)$ is loopless and $\chi(G(P, M)) \le k$.*
2. *If $G(P, M)$ is loopless, then $M$ contains no twin-forcing arrangement.*
3. *If $Q \subseteq \rho(P)$ is a subpolygon with matching $M_Q := M \cap E(Q)$ and $H$ is any subgraph of $G(Q, M_Q)$ (for instance, a $K_4$ or an odd cycle $C_{2r+1}$), then $\chi(G(P, M)) \ge \chi(H)$.*

*Proof.*
1. A color assignment $c : \rho(P) \to \{1, \dots, k\}$ agrees on all adjacent faces of distinct dominoes iff $c(u) = c(v)$ for every adjacent pair $\{u, v\} \notin M$, i.e., iff $c$ factors through a vertex map $\bar{c} : V(G(P, M)) \to \{1, \dots, k\}$. It avoids twin dominoes iff $c(u) \ne c(v)$ for every $\{u, v\} \in M$, i.e., iff $\bar{c}$ is a proper $k$-coloring of $G(P, M)$ (which requires $G(P, M)$ to have no self-loops).
2. In a twin-forcing arrangement on a $2 \times 2$ block $\{p, q, r, s\}$ with $\{p, q\} \in M$ and $\{r, s\} \notin M$ ($p$ adjacent to $r$, $q$ adjacent to $s$), none of $\{p, r\}, \{r, s\}, \{s, q\}$ lies in $M$. Hence $p, r, s, q$ lie in the same contracted component, giving a self-loop from $\{p, q\}$ in $G(P, M)$.
3. Pick one representative square $s_v \in Q$ from each component $v \in V(H)$. For every edge $\{v, w\} \in E(H)$, there exist $u_v$ in the unmatched component of $s_v$ (in $Q$) and $u_w$ in the unmatched component of $s_w$ (in $Q$) with $\{u_v, u_w\} \in M_Q \subseteq M$. Since unmatched components in $P$ contain those in $Q$, any valid $k$-coloring $c$ of $P$ with matching $M$ satisfies $c(s_v) = c(u_v) \ne c(u_w) = c(s_w)$ for every $\{v, w\} \in E(H)$, so $v \mapsto c(s_v)$ is a proper $k$-coloring of $H$. Hence $k \ge \chi(H)$. (In particular, a $K_4$ subgraph forces $\chi(G(P, M)) \ge 4$, and any odd cycle $C_{2r+1}$ forces $\chi(G(P, M)) \ge 3$.) $\square$

We call a perfect matching $M$ of $\rho(P)$ **valid** (or **twin-free**) if $G(P, M)$ is loopless (equivalently, by Lemma 1(1) and Theorem 3.7 of `dmtcs.388`, if $M$ underlies some $k$-tiling for $k \in \{2, 3, 4\}$). For any $2 \times 2$ square $t = \{(x,y), (x+1,y), (x,y+1), (x+1,y+1)\} \subseteq \rho(P)$, we say $t$ is matched **`H`** if $\{(x,y),(x+1,y)\}, \{(x,y+1),(x+1,y+1)\} \in M$, and **`V`** if $\{(x,y),(x,y+1)\}, \{(x+1,y),(x+1,y+1)\} \in M$. We identify `H` with **TRUE** and `V` with **FALSE**.

A layout polygon $P$ is **non-pinched** if no $2 \times 2$ integer square has exactly two diagonally opposite unit squares in $\rho(P)$.

---

## 2. Explicit Gadget Inventory

For every gadget below, a **terminal** is a designated $2 \times 2$ subsquare $t$ positioned on the gadget's outer boundary so that an external $2 \times 2$ strip may attach along one designated exposed length-$2$ edge of $t$ (forming a new $2 \times 2$ square across the interface).

**Lemma 1b (Cross-Interface Exclusion via Bends).** *Let $W$ be a straight strip of $k \ge 1$ edge-to-edge $2 \times 2$ squares (say $[0, 2k-1] \times [0, 1]$) joined at its right end to a `L_BEND`, `Z_BEND`, or `ZB_BUMP` $B$ (and at its left end to any gadget terminal $t$ along the length-$2$ edge between $x = -1$ and $x = 0$). In any valid matching $M$ of the enclosing layout polygon $P$:*
1. *No domino of $M$ crosses the edge between $x = -1$ and $x = 0$ (nor the edge between $x = 2k-1$ and $x = 2k$).*
2. *Every $2 \times 2$ block of $W$, the terminal $t$, and both terminals of $B$ have the same global orientation (`H` or `V`).*

*Proof.* Consider the interface $2 \times 2$ square $I_j := \{(j,0),(j+1,0),(j,1),(j+1,1)\}$ for each $j \in \{-1, 0, \dots, 2k-1\}$. By the twin-forcing rule on $I_j$, $(j,0)$ and $(j,1)$ cannot mix perpendicular and parallel matches: either (a) $\{(j,0),(j,1)\} \in M$ (`V`), or (b) $\{(j,0),(j+1,0)\}, \{(j,1),(j+1,1)\} \in M$ (`H`-right), or (c) neither edge from $(j,0),(j,1)$ enters $(j+1,0),(j+1,1)$ (`H`-left). Inducting across $j = -1, \dots, 2k-1$, either:
- **All** columns $j = -1, \dots, 2k$ match vertically (`V`), so no domino crosses any interface and all blocks are `V`; or
- Columns pair horizontally either as $(-1,-2), (0,1), (2,3), \dots, (2k-2, 2k-1), (2k, 2k+1)$ (no domino crosses $x = -1|0$ or $x = 2k-1|2k$, and all blocks are `H`), or shifted by $1$ as $(-1,0), (1,2), \dots, (2k-1, 2k)$.
In the shifted case, the first two squares $(2k,0),(2k,1)$ of the attached bend $B$ are matched leftward across $x = 2k-1|2k$, forcing subsequent pairs to match rightward across the straight arm of $B$ (width $6$ for `Z_BEND`/`ZB_BUMP`, width $4$ for `L_BEND`) to the corner $2 \times 2$ block (`[2k+4, 2k+5] × [0, 1]` for `Z_BEND`/`ZB_BUMP`; `[2k+2, 2k+3] × [0, 1]` for `L_BEND`), where the inner column matches leftward and leaves the far corner cell with only one available neighbor — creating a twin-forcing arrangement with the preceding matched pair! (Verified exhaustively as `OPEN_LEAKS = 0` for `L_BEND`, `Z_BEND`, and `ZB_BUMP` in [verify.py](verify.py).) Contradiction. By symmetry, the same holds for vertical strips and $90^\circ$-rotated bends. $\square$

Consequently, whenever **every** connecting chain between any two gadgets in $P$ contains a `ZB_BUMP` (or `Z_BEND`), **zero** dominoes cross any gadget terminal interface in any valid matching $M$ of $P$; hence $M$ restricts to a valid (closed) matching $M_g$ on every gadget $g$, and Lemma 2 classifies all possible $(M_g, \chi(g, M_g))$ completely!

### Lemma 2 (Verified Gadget Table)

The following finite grid polygons are connected and non-pinched (all verified exhaustively in [verify.py](verify.py), both standalone and with $2 \times 2$ extensions attached to every terminal):

1. **`VAR` ($20$ cells, $0$ holes, bbox $[0,5] \times [0,5]$):**
   $$\{(x,y) : x \in \{2,3\},\; 0 \le y \le 5\} \cup \{(x,y) : 0 \le x \le 5,\; y \in \{2,3\}\}.$$
   Four terminals: `L` at $(0,2)$, `R` at $(4,2)$, `B` at $(2,0)$, `T` at $(2,4)$ (writing $(x_0, y_0)$ for the $2 \times 2$ square with bottom-left corner $(x_0, y_0)$).
   - Valid matchings (with all $4$ terminals simultaneously extended by $2 \times 2$ strips): **exactly $2$**, with orientations **`(H,H,H,H)`** ($\chi = 2$) and **`(V,V,V,V)`** ($\chi = 2$).
   - Unused terminals may simply be left unextended (still forced to match the common orientation). In particular, using $3$ terminals yields a T-junction wire tap **`VAR_3`** preserving `H`/`V`.

2. **`H_FORCED` ($8$ cells, $0$ holes, bbox $[0,2] \times [-1,2]$):**
   $$\{(0,-1), (0,0), (0,1), (0,2), (1,0), (1,1), (2,0), (2,1)\},$$
   with terminal $(1,0)$ leaving rightward.
   - Because $(0,-1)$ and $(0,2)$ have degree $1$, they must match $(0,0)$ and $(0,1)$ vertically. Then $(0,0),(0,1)$ are unmatched, so by the twin-forcing rule on $\{(0,0),(1,0),(0,1),(1,1)\}$, $(1,0)$ cannot match $(1,1)$, forcing $(1,0)-(2,0)$ and $(1,1)-(2,1)$ (`H`).
   - Valid matchings (extended rightward by a $2 \times 2$ strip): **exactly $1$**, with orientation **`(H)`** ($\chi = 2$).

3. **`NEG` ($16$ cells, $1$ hole at $(3,1)$, bbox $[0,6] \times [0,2]$):**
   $$([0,6] \times [0,2]) \setminus \{(0,2), (1,2), (5,2), (6,2), (3,1)\},$$
   with terminals `in` at $(0,0)$ (left) and `out` at $(5,0)$ (right).
   - Shift: $(\Delta x, \Delta y) = (5, 0)$ (**flips $x \bmod 2$, preserves $y \bmod 2$**).
   - Valid matchings (extended on both sides): **exactly $2$**, with orientations **`(H,V)`** ($\chi = 2$) and **`(V,H)`** ($\chi = 2$).
   - Rotated $90^\circ$ (`NEG_V`): shift $(\Delta x, \Delta y) = (0, 5)$ (**preserves $x \bmod 2$, flips $y \bmod 2$**), and since rotation swaps global `H` $\leftrightarrow$ `V`, it still swaps global `H` $\leftrightarrow$ `V`!

4. **`SPACER` ($20$ cells, $1$ hole $\{(1,2),(1,3)\}$, bbox $[-1,3] \times [0,5]$):**
   $$([0,2] \times [0,5] \setminus \{(1,2), (1,3)\}) \cup \{(-1,2), (-1,3), (3,2), (3,3)\},$$
   with terminals `in` at $(-1,2)$ (left) and `out` at $(2,2)$ (right).
   - Shift: $(\Delta x, \Delta y) = (3, 0)$ (**flips $x \bmod 2$, preserves $y \bmod 2$**).
   - Valid matchings (extended on both sides): **exactly $2$**, with orientations **`(H,H)`** ($\chi = 2$) and **`(V,V)`** ($\chi = 2$).
   - Rotated $90^\circ$ (`SPACER_V`): shift $(\Delta x, \Delta y) = (0, 3)$ (**preserves $x \bmod 2$, flips $y \bmod 2$**), preserving global `H` $\leftrightarrow$ `H`, `V` $\leftrightarrow$ `V`.

5. **`CLAUSE` ($34$ cells, $2$ holes $\{(1,2),(1,3)\}$ and $\{(7,2)\}$, bbox $[0,10] \times [0,5]$):**
   $$\begin{aligned}
   &(\{0\} \times [0,5]) \cup \{(1,0),(1,1),(1,4),(1,5)\} \cup (\{2,3\} \times [1,4]) \\
   &\cup (\{4,5\} \times [1,2]) \cup (\{6,8\} \times [1,3]) \cup \{(7,1),(7,3)\} \cup (\{9,10\} \times [1,2]).
   \end{aligned}$$
   (This is the clause polygon of Worman & Yang Fig. 11–12 with explicit coordinates.)
   Terminals: `t1` at $(0,4)$ (left or up), `t2` at $(0,0)$ (down or left), `t3` at $(9,1)$ (right).
   - Valid matchings (verified both standalone and with $2 \times 2$ extensions on `(L,D,R)` and `(U,L,R)`): **exactly $7$**, one for each triple in $\{\mathrm{H},\mathrm{V}\}^3 \setminus \{(\mathrm{V},\mathrm{V},\mathrm{V})\}$, with chromatic numbers:
     - `HHV`: $\chi = 3$; `HHH`: $\chi = 3$; `VVH`: $\chi = 3$;
     - `VHV`: $\chi = 2$; `VHH`: $\chi = 2$; `HVV`: $\chi = 2$; `HVH`: $\chi = 2$.
   - In particular, **every** valid matching of `CLAUSE` satisfies $\chi \le 3$, and `(V,V,V)` has **no** valid matching (it forces a monochromatic self-loop).
   - Furthermore, attaching three copies of `H_FORCED` onto `t1, t2, t3` (unrotated `H_FORCED` on `t1` and `t2` from the left — or via an `L_BEND` from below `t2` — and horizontally reflected / $180^\circ$-rotated `H_FORCED` on `t3` from the right, via short $2 \times 2$ strips; note a $90^\circ$ rotation would force `V`, not `H`) fixes the unique valid triple `(H,H,H)`, whose color-partition graph contains an odd cycle ($C_5$).

6. **`TRIGGER` $T(w)$ ($56$ cells, $3$ holes $\{(2,1),(2,2),(2,3)\}$, $\{(7,1),(7,2),(7,3)\}$, $\{(5,2),(6,2)\}$, bbox $[0,11] \times [-2,5]$):**
   $$\begin{aligned}
   &(\{0,1,10,11\} \times [0,4]) \cup \{(2,0),(2,4),(2,5),(9,0),(9,4),(9,5)\} \\
   &\cup (([3,8] \times [0,4]) \setminus \{(5,2),(6,2),(4,0),(7,0)\}) \cup (\{5,6\} \times \{-2,-1\}),
   \end{aligned}$$
   with single terminal `w` at $(5,-2)$ (leaving downward).
   - Valid matchings (verified both standalone and extended downward by a $2 \times 2$ strip): **exactly $2$**:
     - **$M_0$ (`w = H`):** $G(T(w), M_0)$ has $8$ vertices, $10$ edges, and contains a **$K_4$ subgraph** on the four distinct components represented by the unit squares $(1,0)$, $(3,0)$, $(3,3)$, and $(6,0)$ — all pairwise adjacent via dominoes entirely inside $T(w)$. Thus by Lemma 1(3), **any** superpolygon $P$ containing $T(w)$ attached only along the bottom edge of `w` with $w$ matched `H` satisfies $\chi(G(P, M)) \ge 4$.
     - **$M_1$ (`w = V`):** $G(T(w), M_1)$ has $9$ vertices, $9$ edges, is $K_4$-free, and satisfies $\chi(G(T(w), M_1)) = 3$.

7. **`L_BEND` ($12$ cells), `Z_BEND` ($32$ cells), and `ZB_BUMP` ($60$ cells) — All $0$ Holes:**
   - `L_BEND`: $([0,3] \times [0,1]) \cup ([2,3] \times [2,3])$, terminals $(0,0)$ and $(2,2)$. Exactly $2$ valid matchings: `(H,H)` and `(V,V)`, both $\chi = 2$.
   - `Z_BEND`: $([0,5] \times [0,1]) \cup ([4,5] \times [0,7]) \cup ([4,9] \times [6,7])$, terminals $(0,0)$ (left) and $(8,6)$ (right), shift $(\Delta x, \Delta y) = (8, 6)$ (both even). Exactly $2$ valid matchings: `(H,H)` and `(V,V)`, both $\chi = 2$.
   - `ZB_BUMP` (a `Z_BEND` concatenated with its vertical reflection):
     $$([0,5] \times [0,1]) \cup ([4,5] \times [0,7]) \cup ([4,13] \times [6,7]) \cup ([12,13] \times [0,7]) \cup ([12,17] \times [0,1]),$$
     terminals $(0,0)$ (left) and $(16,0)$ (right), bbox $[0,17] \times [0,7]$, shift $(\Delta x, \Delta y) = (16, 0)$ (preserves centerline and both coordinates mod $2$). Exactly $2$ valid matchings: `(H,H)` and `(V,V)`, both $\chi = 2$. $\square$

---

## 3. Universal $\{1,2,3\}$-Color Decoupling

**Lemma 3.** *Let $P$ be obtained by connecting a finite collection of gadgets from Lemma 2 along pairwise disjoint orthogonal chains of $2 \times 2$ squares (including `L_BEND`s) such that every connecting chain $W$ contains a copy of `Z_BEND` or `ZB_BUMP` (possibly rotated by $90^\circ$). Let $M$ be any valid matching of $P$, and let $k \in \{3, 4\}$. Suppose that for each gadget $g$ (with induced matching $M_g$), $G(g, M_g)$ admits a proper $k$-coloring $c_g$ such that every terminal pair of $g$ uses colors from $\{1, 2, 3\}$ (for $k = 4$, note that every gadget in Lemma 2 except `TRIGGER` in $M_0$ already has $\chi \le 3$, and for `TRIGGER` in $M_0$ one simply permutes the $4$ colors so its single terminal pair $\{(5,-2),(6,-2)\}$ receives colors in $\{1, 2\} \subseteq \{1, 2, 3\}$). Then the colorings $\{c_g\}$ extend to a proper $k$-coloring of $G(P, M)$.*

*Proof.* Consider any connecting chain $W$ joining a terminal $t_A$ of gadget $A$ to a terminal $t_B$ of gadget $B$, and let $B_W \subseteq W$ be the `Z_BEND` (or `ZB_BUMP`) inside $W$. By Lemma 1b, no domino crosses any terminal interface, and $t_A$, $t_B$, and every $2 \times 2$ block of $W$ share the same global orientation (`H` or `V`).

1. **Interface boundary pair:** At the outer edge of $t_A$ where $W$ attaches (say a vertical edge of two squares $u_1, u_2$ entering a horizontal strip):
   - If the strip orientation is parallel to the strip direction (`H` entering horizontally), then $u_1$ and $u_2$ are unmatched to each other, so $c_A(u_1) = c_A(u_2) =: \alpha$. The first two cells of the strip immediately outside $t_A$ are unmatched to $u_1, u_2$, so they also receive color $\alpha$, and subsequent columns along the straight horizontal strip form a path of length $2, 4, \dots$ whose vertices can alternate between any two colors (staying inside $\{1, 2, 3\} \subseteq \{1, \dots, k\}$).
   - If the strip orientation is perpendicular to the strip direction (`V` entering horizontally), then $u_1$ and $u_2$ are matched to each other, so $c_A(u_1) =: \alpha \ne \beta := c_A(u_2)$. Along a straight horizontal strip, the top row keeps color $\beta$ and the bottom row keeps color $\alpha$.
   - Passing an `L_BEND` simply converts a fixed-pair direction into a free-alternating direction (or vice versa): e.g., a horizontal `V`-strip carrying $(\alpha, \beta)$ ($\alpha \ne \beta$) turns into a vertical `V`-strip whose rows alternate $\alpha, \beta, \alpha, \beta, \dots$ (using only $\{\alpha, \beta\} \subseteq \{1, 2, 3\}$!).
   Hence, regardless of the sequence of straight segments and `L_BEND`s from $t_A$ to $B_W$ (and from $B_W$ to $t_B$), the colorings $c_A$ and $c_B$ propagate using only colors in $\{1, 2, 3\}$ to arrive at the two end-pairs of $B_W$ as valid pairs in
   $$\mathcal{P}_{\parallel} := \{(\alpha, \alpha) : \alpha \in \{1,2,3\}\} \quad\text{or}\quad \mathcal{P}_{\perp} := \{(\alpha, \beta) \in \{1,2,3\}^2 : \alpha \ne \beta\}.$$
2. **Decoupling inside `Z_BEND` / `ZB_BUMP`:** In [verify.py](verify.py), we check **exhaustively** all $3 \times 3 = 9$ pairs in $\mathcal{P}_{\parallel} \times \mathcal{P}_{\parallel}$ (for `H`) and all $6 \times 6 = 36$ pairs in $\mathcal{P}_{\perp} \times \mathcal{P}_{\perp}$ (for `V`) on both `Z_BEND` and `ZB_BUMP`, and confirm that every pair extends to a proper $3$-coloring of $G(B_W, M_{B_W})$! (By symmetry of the square grid, the same holds for $90^\circ$ rotations; and any $3$-coloring is a fortiori a $4$-coloring.)
   Since distinct chains $W$ are vertex-disjoint outside the gadgets (they meet gadgets only at disjoint terminal edges, and all components of $W$ strictly between its endpoints are isolated from the rest of $P$), all chain colorings are mutually compatible and combine with $\{c_g\}$ into a proper $k$-coloring of $G(P, M)$. $\square$

*(Remark: Even explicitly by hand, on `Z_BEND` with left end $(0,0),(0,1)$ and right end $(9,6),(9,7)$: in the `H` matching, the internal path of columns is $a_1 - a_2 - a_3 - a_4$ where $a_1$ is the left color and $a_4$ the right color, and any $a_1, a_4 \in \{1,2,3\}$ are connected by a valid $P_4$ coloring in $\{1,2,3\}$; in the `V` matching, the middle vertical stack of rows gives $b_1 - b_2 - b_3$ where $b_1$ is the left top color and $b_3$ is the right bottom color, and picking any $b_2 \in \{1,2,3\} \setminus \{b_1, b_3\}$ always succeeds!)*

---

## 4. Planar Layout Assembly (Scaling & Parity Alignment)

Let $\varphi$ be an instance of `PLANAR 3,4SAT` (Jansen–Müller 1995; Lichtenstein 1982, cited as [12], [15] in `dmtcs.388`): a 3-CNF formula with $n$ variables $x_1, \dots, x_n$ and $m$ clauses $C_1, \dots, C_m$ such that every clause has exactly $3$ distinct literals, every variable occurs at most $4$ times, and the bipartite inclusion graph $G(\varphi)$ is planar.

Using Biedl–Kant (1998, cited as [6] in `dmtcs.388`), compute in $O(n)$ time a planar orthogonal grid drawing $D(\varphi)$ of $G(\varphi)$ on an $O(n) \times O(n)$ integer grid (so total edge length is $O(n^2)$). Scale every coordinate of $D(\varphi)$ by the even integer $S := 400$. Thus every vertex lies on $(400\mathbb{Z})^2$, every edge is a chain of horizontal/vertical segments of length $\ge 400$, and any two non-incident segments lie at $L_\infty$-distance $\ge 400$.

- **Variable boxes:** At each variable vertex $x_i$, place one `VAR` gadget centered at $x_i$ (bbox $6 \times 6$), matching its $4$ terminals (`T, B, L, R`) to the up to $4$ incident grid ports (`N, S, W, E`) of $D(\varphi)$. Leave any unused terminals unextended.
- **Clause boxes (for Theorem 1):** At each clause vertex $C_j$ (degree $3$), place one unrotated `CLAUSE` gadget (bbox $11 \times 6$) near the center of $C_j$'s $400 \times 400$ box. Since `CLAUSE` is symmetric in its $3$ inputs (forbidding only `(V,V,V)`), map the $3$ arriving incident ports in cyclic order around $C_j$ to `t1` (left), `t2` (down), `t3` (right) using non-crossing `L_BEND`s inside the inner $60 \times 60$ sub-box.
- **Edge corridors (parity + negation + color decoupling):** Each edge $e$ of $D(\varphi)$ connects a variable terminal $p_u = (x_u, y_u)$ to a clause port $p_v = (x_v, y_v)$ (writing bottom-left corners of $2 \times 2$ squares) along an orthogonal path whose first segment has length $\ge 400$ (within distance $\le 30$ of the centerline, maintaining margin $\ge 340$ from all other edges and gadgets).
  1. Along the first straight segment (length $\ge 400$, say horizontal; rotate $90^\circ$ if vertical):
     - Immediately place a `ZB_BUMP` (width $18$, height $8$, shift $(16,0)$).
     - If the literal is negated, place one `NEG` (width $7$, height $3$, shift $(5,0)$) followed by a `ZB_BUMP`.
     - If the current $x$-coordinate differs mod $2$ from $x_v$, place one `SPACER` (width $5$, height $6$, shift $(3,0)$) followed by a `ZB_BUMP`.
     - If the current $y$-coordinate differs mod $2$ from $y_v$, take a small rectangular $2 \times 2$ detour of height $30$ (width $20$) staying inside the corridor, insert one rotated `SPACER_V` (width $6$, height $5$, shift $(0,3)$) followed by a rotated `ZB_BUMP` (width $8$, height $18$, shift $(0,16)$), and return to the centerline.
  2. Total longitudinal space consumed on the first segment is at most $18 + (7 + 18) + (5 + 18) + (20 + 20) = 106 < 200$ units (leaving $\ge 200$ units for routing inside the clause box!), and lateral excursion is at most $30$ units (leaving distance $\ge 340$ between distinct corridors).
  3. After these adjustments, the current $2 \times 2$ position agrees with $p_v$ in **both** $x \bmod 2$ and $y \bmod 2$, so a single chain of edge-to-edge $2 \times 2$ squares and `L_BEND`s following the remaining segments of $e$ connects cleanly to $p_v$ with zero overlaps and zero pinched vertices!
  4. **Total size:** Since $D(\varphi)$ has $O(n)$ vertices, $O(n)$ edges, and total Manhattan edge length $O(n^2)$ on an $O(n) \times O(n)$ grid, the resulting non-simple layout polygon $P_1(\varphi)$ has $O(n^2)$ unit squares and $O(n)$ holes, and is constructed in polynomial time.
- **Ensuring connectedness (and optional strict $\chi = 3$):** If $G(\varphi)$ has $r \ge 2$ connected components, join them sequentially (e.g., component $1$ to component $2$, then component $2$ to component $3$, etc., picking distinct unused edges bordering a common face of $D(\varphi)$ — or replacing $S = 400$ by $S = 400(n + m)$, still an $O(n^3)$-square polynomial-size grid — so no single segment receives multiple splices inside a fixed budget). Splice a `VAR_3` T-junction into a straight segment of each chosen edge (preserving its truth value), and route the two tapped $2 \times 2$ wires (with `ZB_BUMP`s and parity `SPACER`s) across the shared face into a fresh `CLAUSE` gadget whose third terminal `t3` is capped by a single `H_FORCED` gadget (forcing `t3 = H`, with a `ZB_BUMP` separating the `H_FORCED` cap from `CLAUSE`). Since `CLAUSE(a, b, H)` admits a valid matching with $\chi \le 3$ for **all four** pairs $(a, b) \in \{\mathrm{H},\mathrm{V}\}^2$ (Lemma 2(5)), this joins the components without altering the set of valid truth assignments or introducing any $4$-chromatic matching. Moreover, if strict equality $\chi(P_1(\varphi)) = 3$ is desired on every YES-instance, splice a `VAR_3` tap from any edge wire $a$, split $a$ into two copies via a second `VAR_3`, and feed $(a, a, \mathrm{H})$ (with `t3` capped by `H_FORCED`) into one additional `CLAUSE` gadget (with `ZB_BUMP`s around the spliced `VAR_3` / `H_FORCED` terminals and parity `SPACER`s): this preserves connectedness, imposes no constraint on $a$, keeps every valid matching $\le 3$-colorable, and guarantees an odd cycle inside that `CLAUSE` (a $C_5$ when $a = \mathrm{H}$, a $K_3$ when $a = \mathrm{V}$; verified in [verify.py](verify.py)), forcing $\chi(G(P_1(\varphi), M)) = 3$ strictly by Lemma 1(3).

---

## 5. Proof of Theorem 1 (`TWINLESS TILING` on $\mathcal{C}_{\le 3}^{\forall}$ Is `NP`-Complete)

**Theorem 1.** *`TWINLESS TILING` is **`NP`-complete** when restricted to connected non-simple layout polygons $P \in \mathcal{C}_{\le 3}^{\forall}$ (and hence also on $\mathcal{C}_{\le 3}^{\exists}$). The same holds if every YES-instance is required to have $\chi(P) = 3$ strictly.*

*Proof.*
- **Membership in `NP`:** Given a layout polygon $P$, guess a perfect matching $M$ of $\rho(P)$ and a $3$-coloring $c : \rho(P) \to \{1, 2, 3\}$; verify in $O(|\rho(P)|)$ time that $M$ is a perfect matching, $c(u) = c(v)$ for every adjacent unmatched pair $\{u, v\}$, and $c(u) \ne c(v)$ for every matched pair $\{u, v\} \in M$. (Since every $k$-tileable polygon is $4$-tileable by Theorem 3.7 of `dmtcs.388`, `TWINLESS TILING` is in `NP` in general, and on $\mathcal{C}_{\le 3}^{\forall}$ a $3$-coloring always exists whenever a valid matching exists.)
- **Hardness:** Given any `PLANAR 3,4SAT` formula $\varphi$, construct $P_1(\varphi)$ as in Section 4 (including the optional `CLAUSE(a, a, H_FORCED)` witness if strict $\chi = 3$ is desired). This runs in polynomial time ($O(n^2)$ grid squares, $O(n)$ holes).
  1. **$P_1(\varphi) \in \mathcal{C}_{\le 3}^{\forall}$:** Let $M$ be **any** valid (twin-free) matching of $P_1(\varphi)$. By Lemma 2, every gadget in $P_1(\varphi)$ (`VAR`, `NEG`, `SPACER`, `H_FORCED`, `CLAUSE`) satisfies $\chi(g, M_g) \le 3$ on **every** valid matching $M_g$. Since every pair of gadgets is separated by a `ZB_BUMP` (or `Z_BEND`), Lemma 3 extends these per-gadget $3$-colorings to a proper $3$-coloring of $G(P_1(\varphi), M)$. Thus $\chi(G(P_1(\varphi), M)) \le 3$ for **every** valid matching $M$ of $P_1(\varphi)$ (vacuously if no valid matching exists), i.e., $P_1(\varphi) \in \mathcal{C}_{\le 3}^{\forall}$. (With the `CLAUSE(a, a, H_FORCED)` witness attached, both `(H,H,H)` and `(V,V,H)` contain an odd cycle inside `CLAUSE`, forcing $\chi(G(P_1(\varphi), M)) = 3$ strictly on every valid matching.)
  2. **$\varphi$ satisfiable $\implies$ $P_1(\varphi)$ is $k$-tileable (in fact $3$-tileable):** Fix a satisfying assignment $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{H}, \mathrm{V}\}$. Choose the matching $\alpha(x_i)$ on each `VAR(x_i)` (Lemma 2(1)), which propagates via Lemma 1b, `SPACER`s (preserving orientation), and `NEG`s (flipping orientation) so that every clause $C_j$'s `CLAUSE` gadget receives the literal values $(\ell_{j,1}, \ell_{j,2}, \ell_{j,3}) \in \{\mathrm{H},\mathrm{V}\}^3$. Since $\alpha$ satisfies $C_j$, this triple is not `(V,V,V)`, so by Lemma 2(5) each `CLAUSE` admits a valid matching with $\chi \le 3$. Any connecting bridge `CLAUSE(tap_1, tap_2, H_FORCED)` or witness `CLAUSE(a, a, H_FORCED)` receives `t3 = H` and admits a valid matching with $\chi \le 3$. By Lemma 3, the resulting global matching $M$ is valid and $3$-colorable, so $P_1(\varphi)$ is $3$-tileable.
  3. **$P_1(\varphi)$ is $k$-tileable $\implies$ $\varphi$ satisfiable:** Let $M$ be any valid matching of $P_1(\varphi)$. By Lemma 1b and Lemma 2(1), each `VAR(x_i)` takes a single consistent orientation $\alpha(x_i) \in \{\mathrm{H}, \mathrm{V}\}$, which propagates with zero cross-interface dominoes through all `ZB_BUMP`s, `L_BEND`s, `SPACER`s, and `NEG`s so that every `CLAUSE` gadget receives the exact literal orientations $(\ell_{j,1}, \ell_{j,2}, \ell_{j,3})$ under $\alpha$. By Lemma 2(5), no `CLAUSE` admits `(V,V,V)`, so at least one literal in every clause is `H` (TRUE). Thus $\alpha$ satisfies $\varphi$. $\square$

---

## 6. Proof of Theorem 2 (Recognizing $\chi(P) \le 3$ on $4$-Tileable Polygons Is `NP`-Complete)

**Theorem 2.** *On connected non-simple layout polygons $P$ **promised to be $4$-tileable** (so $\chi(P) \in \{2, 3, 4\}$), deciding whether $\chi(P) \le 3$ (equivalently, whether $P$ admits a $3$-tiling) is **`NP`-complete**, and deciding whether $\chi(P) = 4$ is **`coNP`-complete**. In particular, no polynomial-time characterization of layout polygons with $\chi(P) \le 3$ exists unless `P = NP`.*

*Proof.*
- **Membership in `NP`:** A $3$-tiling $(M, c : \rho(P) \to \{1, 2, 3\})$ is verifiable in $O(|\rho(P)|)$ time. (Hence its complement on $4$-tileable polygons, "$\chi(P) = 4$", is in `coNP`.)
- **Construction of $P_2(\varphi)$:** Given any `PLANAR 3,4SAT` formula $\varphi$, start with the same scaled planar orthogonal grid drawing $400 \cdot D(\varphi)$, variable gadgets `VAR(x_i)`, and edge corridors (with `ZB_BUMP`s, `NEG`s, `SPACER`s, and optional component-bridging `CLAUSE(tap_1, tap_2, H_FORCED)` gadgets) as in Section 4. Inside each clause $C_j$'s $400 \times 400$ box, instead of a single `CLAUSE`, place a planar tree of **two `CLAUSE` gadgets, one `NEG` gadget, and one `TRIGGER` gadget $T(w_j)$**, with a `ZB_BUMP` (and parity `SPACER`/`SPACER_V` + `ZB_BUMP` as needed) on **every** internal wire connecting consecutive gadgets (easily fitting inside the inner $250 \times 120$ sub-box with zero crossings and margin $\ge 75$):
  1. Let the $3$ arriving literal wires in cyclic order around $C_j$ be $a_j, b_j, c_j$.
  2. Feed $(a_j, b_j, u_{j,1})$ into `CLAUSE_1`, passing $u_{j,1}$ leaving `CLAUSE_1.t3` through a `ZB_BUMP` and `NEG` gadget (and another `ZB_BUMP`) to form the wire $t_{j,1} := \neg u_{j,1}$ (so $u_{j,1} = \neg t_{j,1}$). Thus `CLAUSE_1` enforces $(a_j, b_j, \neg t_{j,1}) \ne (\mathrm{V},\mathrm{V},\mathrm{V})$.
  3. Feed $(t_{j,1}, c_j, u_{j,2})$ into `CLAUSE_2`, passing $u_{j,2}$ leaving `CLAUSE_2.t3` through a `ZB_BUMP` (and parity spacers + `L_BEND`) into `TRIGGER` $T(w_j)$ with $w_j = u_{j,2}$. Thus `CLAUSE_2` enforces $(t_{j,1}, c_j, w_j) \ne (\mathrm{V},\mathrm{V},\mathrm{V})$.
  *(Check the cyclic order inside $C_j$'s box: `a_j` and `b_j` are adjacent on the box boundary and enter `CLAUSE_1.t1`, `CLAUSE_1.t2`; `CLAUSE_1.t3` runs rightward through `ZB_BUMP`–`NEG`–`ZB_BUMP` into `CLAUSE_2.t1`; `c_j` enters `CLAUSE_2.t2` from the free side in cyclic order; and `CLAUSE_2.t3` runs rightward through `ZB_BUMP` (and parity spacers + `L_BEND`) to `T(w_j)`'s bottom terminal `w_j`. Both `CLAUSE` gadgets and `T(w_j)` remain unrotated, and every pair of consecutive gadgets is separated by a `ZB_BUMP`.)*
- **Promise ($P_2(\varphi)$ is ALWAYS $4$-tileable):** Fix **any** assignment $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{H}, \mathrm{V}\}$ (e.g., all `V`). On each clause $C_j$ with literal values $(a_j, b_j, c_j)$, set:
  - $t_{j,1} := a_j \vee b_j$ (so `CLAUSE_1` receives $(a_j, b_j, \neg(a_j \vee b_j)) \ne (\mathrm{V},\mathrm{V},\mathrm{V})$ — valid!),
  - $w_j := \neg(t_{j,1} \vee c_j)$ (so `CLAUSE_2` receives $(t_{j,1}, c_j, \neg(t_{j,1} \vee c_j)) \ne (\mathrm{V},\mathrm{V},\mathrm{V})$ — valid!).
  Every `TRIGGER` $T(w_j)$ admits a valid matching with $\chi \le 4$ for **both** $w_j = \mathrm{H}$ ($M_0$, $\chi = 4$) and $w_j = \mathrm{V}$ ($M_1$, $\chi = 3$) (Lemma 2(6)). Every other gadget admits a valid matching with $\chi \le 3 < 4$. By Lemma 3 (with $k = 4$), these combine into a valid $4$-tiling of $P_2(\varphi)$. Hence $P_2(\varphi)$ is always $4$-tileable.
- **$\varphi$ satisfiable $\implies \chi(P_2(\varphi)) \le 3$:** Choose a satisfying assignment $\alpha$ of $\varphi$, and set $t_{j,1} := a_j \vee b_j$ and $w_j := \neg(t_{j,1} \vee c_j)$ as above. Since $\alpha$ satisfies $C_j$, at least one of $a_j, b_j, c_j$ is `H`, so $t_{j,1} \vee c_j = \mathrm{H}$, hence $w_j = \mathrm{V}$ for **every** clause $C_j$. Thus every $T(w_j)$ takes matching $M_1$ ($\chi = 3$), and every other gadget has $\chi \le 3$. By Lemma 3 (with $k = 3$), $P_2(\varphi)$ admits a $3$-tiling, so $\chi(P_2(\varphi)) \le 3$.
- **$\varphi$ unsatisfiable $\implies \chi(P_2(\varphi)) = 4$:** Let $M$ be **any** valid matching of $P_2(\varphi)$. By Lemma 1b and Lemma 2(1), $M$ induces a truth assignment $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{H}, \mathrm{V}\}$ with zero cross-interface dominoes at any gadget terminal. Since $\varphi$ is unsatisfiable, some clause $C_j$ has $(a_j, b_j, c_j) = (\mathrm{V}, \mathrm{V}, \mathrm{V})$. By Lemma 2(5) on `CLAUSE_1`, $(\mathrm{V}, \mathrm{V}, \neg t_{j,1}) \ne (\mathrm{V}, \mathrm{V}, \mathrm{V})$ forces $\neg t_{j,1} = \mathrm{H}$, i.e., $t_{j,1} = \mathrm{V}$. Then by Lemma 2(5) on `CLAUSE_2`, $(\mathrm{V}, \mathrm{V}, w_j) \ne (\mathrm{V}, \mathrm{V}, \mathrm{V})$ forces $w_j = \mathrm{H}$. Therefore $T(w_j)$ is forced into its unique `H`-matching $M_0$ (Lemma 2(6)), whose color-partition graph contains a $K_4$ subgraph entirely inside $T(w_j)$. By Lemma 1(3), $\chi(G(P_2(\varphi), M)) \ge 4$. Since $M$ was arbitrary (and $P_2(\varphi)$ is $4$-tileable), $\chi(P_2(\varphi)) = 4$.

Thus deciding $\chi(P) \le 3$ on $4$-tileable connected non-simple layout polygons is `NP`-complete, and its complement ($\chi(P) = 4$) is `coNP`-complete. $\square$
