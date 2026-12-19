# NP-Completeness of Rollable Hamiltonian Cycles on Fully Labeled Rectangles (TOPP #68)

**Target:** `targets/topp68-rolling-die-cycle`  
**Open problem:** *The Open Problems Project*, Problem 68 (*"Rolling a Die over a Labeled Board"*, posed by J. O'Rourke, CCCG 2005; developed in Buchin et al., CCCG 2007; De Biasi, May 2012; Hamiltonian-path case resolved by L. Uljaj, Dec. 2026).  
**Exact remaining open question** (verbatim from `edemaine/topp`, `Problems/P.000068`, commit `8970c25f`, updated 11 Dec. 2026):
> *"In December 2026, Uljaj~\cite{u-sflrrd-26} proved that deciding whether a standard die admits a Hamiltonian path on a fully labeled rectangle is NP-complete, either with a free start or with an upper-left corner start (with free or prescribed initial orientation), accompanied by a Lean formalization. **The complexity of deciding whether a fully labeled rectangle admits a rollable Hamiltonian cycle remains open.**"*

**Attribution:** The 20×5 four-core switch template (`switchPose`), the 13×3 rigid template (`RIGID_DIGITS`), and the planar-digraph-to-strip wiring framework follow L. Uljaj (*Spanning a fully labeled rectangle with a rolling die*, Dec. 2026, Apache-2.0 license, `github.com/luljaj/rolling-die-np`). Our contribution is (1) observing and proving that replacing Uljaj's 10×6 endpoint frame (`EndFrame`) with a 4-row pure background cap `bg(y, x)` closes the two forced endpoints `(0,0)` and `(0,1)` directly into a physical edge, immediately yielding `NP`-completeness of the open **Hamiltonian cycle** problem under all standard starting and chirality conventions (with a smaller board height `5 + sum(span(g))` and unique chirality lock at `(0,0)`), and (2) presenting a completely self-contained proof from Plesník (1979) onward backed by exact-arithmetic exhaustive verification (`verify.py`).

---

## Theorem

A **standard die** is a unit cube whose faces are labeled `1, …, 6` with opposite faces summing to `7` (there are two chiral types: right-handed `RH` with `(top, east, south) = (1, 2, 3)` and left-handed/mirror `LH` with `(1, 5, 3)`). Given an `H × W` array `R` of digits in `{1, …, 6}`, a **rollable Hamiltonian cycle** is a cyclic sequence `(c_0, p_0), (c_1, p_1), …, (c_{HW-1}, p_{HW-1})` such that:
1. `{c_0, …, c_{HW-1}} = {0, …, H-1} × {0, …, W-1}` (every cell of `R` is visited exactly once);
2. for every `k ∈ {0, …, HW-1}` (indices mod `HW`), `c_{k+1}` is orthogonally adjacent to `c_k` and `p_{k+1}` is obtained from `p_k` by rolling the die over the shared edge from `c_k` to `c_{k+1}`;
3. for every `k`, `top(p_k) = R[c_k]`.

**Theorem.** *Deciding whether a fully labeled rectangular board `R` admits a rollable Hamiltonian cycle is `NP`-complete. This holds simultaneously for:*
1. *a fixed standard die (`RH`, or `LH` via swapping labels `2 ↔ 5`) with free starting cell and free initial pose;*
2. *a fixed standard die starting at `(0,0)` with free initial pose;*
3. *a fixed standard die starting at `(0,0)` with prescribed initial pose (`(1,2,3)` for `RH`, `(1,5,3)` for `LH`);*
4. *allowing the solver to choose either standard die (`RH` or `LH`) freely.*

*(Note: Returning to `c_0` automatically restores the exact full 3D pose `p_0` in our formulation, and in our reduced boards `p_0` at `(0,0)` is uniquely forced to `(1,2,3)` by the digits alone, so requiring only top-face match on return is equivalent.)*

**Scope not claimed:** Restricted aspect ratios (e.g., square boards `W = H`), uniqueness of cycles (already disproved for `30 × 9` rectangles by De Biasi, 2012), and non-standard dice.

---

## Section 1. Membership in `NP` and Die Group Preliminaries

**`NP` membership.** A certificate consists of a starting square `c_0`, one of the `24` orientations `p_0` (for `RH`, or `48` if either chirality is allowed), and a list of `HW` roll directions `d_0, …, d_{HW-1} ∈ {N, E, S, W}`. Simulate the `HW` rolls step-by-step, checking that every step stays inside `[0, H-1] × [0, W-1]`, matches `R[c_k]`, visits `HW` distinct cells, and satisfies `c_{HW} = c_0` and `p_{HW} = p_0` (checking `top(p_{HW}) = R[c_0]` takes the same `O(1)` time). This runs in `O(HW)` time, polynomial in the explicit `H × W` input size.

**Die algebra.** Represent a pose as `p = (t, e, s)` giving the labels on the top, east, and south faces (opposite faces are `7-t, 7-e, 7-s`). The four orthogonal rolls are:
- `E(t,e,s) = (7-e, t, s)`, `W(t,e,s) = (e, 7-t, s)`,
- `S(t,e,s) = (7-s, e, t)`, `N(t,e,s) = (s, e, 7-t)`.

We denote `A = (1, 2, 3)` (`RH` reference). The `24` `RH` poses are closed under `{N, E, S, W}` and disjoint from the `24` `LH` poses generated from `(1, 5, 3)`. Every roll satisfies `E^4 = S^4 = I`, `EW = WE = NS = SN = I`, and `top(roll_d(p)) ∉ {top(p), 7 - top(p)}`. In particular:
- **No equal adjacent labels:** No valid roll moves between two cells carrying the same digit.
- **Unique pose determination:** For fixed handedness and fixed direction `d ∈ {N, E, S, W}`, the pair `(top(p), top(roll_d(p)))` uniquely determines `p` among all `24` poses (verified exhaustively in `verify.py`, Section 1).
- **Chirality lock:** The triple `top(p) = 1`, `top(S(p)) = 4`, `top(E(p)) = 5` is satisfied by the unique `RH` pose `A = (1, 2, 3)` and by **zero** `LH` poses (since on an `LH` die, `t=1` and `s=3` force `e=5`, giving `top(E(p)) = 7-5 = 2 ≠ 5`).

Notice that in any Hamiltonian cycle, every cell of `R` has degree exactly `2` in the undirected edge set of the cycle. A cell whose two horizontal neighbors both share its digit (or one does and the other is outside `R`) cannot use either horizontal edge, so both of its vertical edges (`N` and `S`) are forced.

---

## Section 2. From Planar Directed Hamiltonicity to a Spanning Tree

Start from **Plesník's theorem** (J. Plesník, *Inf. Process. Lett.* **8**(4):199–201, 1979, `doi:10.1016/0020-0190(79)90023-1`): deciding whether a planar digraph `G` (given with a plane embedding in `S^2`), in which every vertex has `(deg^-, deg^+) ∈ {(1,2), (2,1)}`, admits a directed Hamiltonian cycle is `NP`-complete.

For `|V(G)| = 1`, decide directly and output a constant YES board (`37 × 6`, Section 5) or NO board (`5 × 6`). For `|V(G)| ≥ 2`:
1. **Normalize:** Delete all self-loops and deduplicate parallel copies of the same ordered pair `(u, v)`. This preserves all Hamiltonian cycles. If any vertex now has `deg^- = 0` or `deg^+ = 0`, output the constant NO board `5 × 6`.
2. **Vertex split:** Inside a small disk around each vertex `v`, replace `v` by two vertices `v^-, v^+` connected by a directed split arc `v^- → v^+`, attaching all incoming arcs of `v` to `v^-` and all outgoing arcs of `v` to `v^+`. Since `deg^-(v) + deg^+(v) ≤ 3` and each group has size at most `2`, incoming and outgoing arcs are necessarily consecutive in the cyclic order around `v`, so the embedding remains planar and antiparallel arcs `u → v, v → u` now connect disjoint pairs `(u^+, v^-)` and `(v^+, u^-)`. Every Hamiltonian cycle must traverse every split arc (it is the unique exit of `v^-` and unique entry of `v^+`), so directed Hamiltonian cycles are preserved bijectively.
3. **Cut one forced arc:** Pick an arbitrary vertex `v_0` and delete its split arc `t → s`, where `t = v_0^-` and `s = v_0^+`. Let `D` be the resulting plane digraph on `n = 2|V(G)| ≥ 4` vertices. Then `deg_D^-(s) = 0`, `deg_D^+(t) = 0`, every `v ≠ t` has `deg_D^+(v) ∈ {1, 2}`, and every `u ≠ s` has `deg_D^-(u) ∈ {1, 2}`. Directed Hamiltonian cycles of `G` are in bijection with directed Hamiltonian `s`-to-`t` paths in `D`.

For any choice assigning to each `v ≠ t` **exactly one** outgoing arc `v → u` in `D` (note `u ≠ s` since `deg_D^-(s) = 0`), form the undirected multigraph `K` on `2n - 1` vertices consisting of the `n` main vertices `V(D)` together with a copy `u'` for each `u ∈ V(D) \ {s}`, with the `2n - 2` edges `{v, u}` and `{v, u'}` for each chosen arc `v → u`.

**Lemma 1 (Tree Criterion).** *$K$ is a spanning tree if and only if the chosen arcs form a directed Hamiltonian `s`-to-`t` path in `D`.*

*Proof.* ($\Leftarrow$) If the chosen arcs form a directed Hamiltonian path from `s` to `t`, their edges on the main vertices form a spanning path (tree on `n` vertices), and each copy `u'` (`u ≠ s`) is attached as a degree-`1` leaf to the unique predecessor of `u`. Hence `K` is a spanning tree.

($\Rightarrow$) Suppose `K` is a spanning tree. Since `K` is connected and `|V(K)| = 2n - 1 ≥ 7`, every copy `u'` has `deg_K(u') ≥ 1`. Because each of the `n - 1` chosen arcs adds exactly one edge incident to a copy, `∑_{u ≠ s} deg_K(u') = n - 1`, forcing `deg_K(u') = 1` for every `u ≠ s`. Thus every `u ≠ s` has in-degree `1` in the chosen digraph `H` (and `in_H(s) = 0`, `out_H(t) = 0`, `out_H(v) = 1` for `v ≠ t`). Removing the `n - 1` degree-`1` leaves `u'` from the tree `K` leaves a spanning tree on `V(D)`, which is the underlying undirected graph of `H`. A finite connected acyclic digraph with all in- and out-degrees at most `1` is a directed path from its unique source `s` to its unique sink `t`. $\square$

---

## Section 3. Planar Disk-and-Finger Wiring Diagram

Embed all possible choices simultaneously in the oriented sphere `S^2` (without crossings) as follows:
- Place a small **main disk** `D_v` at each vertex `v ∈ V(D)`.
- For each `u ≠ s` with `in_D(u) = 1`, place a **copy disk** `D_{u'}` adjacent to `D_u` inside the neighborhood of `u`, and run two parallel ribbons (*fingers*) from `D_u` and `D_{u'}` back along the unique incoming corridor `v → u`.
- For each `u ≠ s` with `in_D(u) = 2` (incoming arcs `v_1 → u` and `v_2 → u`), since `out_D(u) ≤ 1`, the two incoming corridors are consecutive in the cyclic order around `u`. Place `D_{u'}` inside the empty wedge between them. Along each corridor, run the `u'`-finger on the inner (wedge-facing) side and the `u`-finger on the outer side, joining both inner fingers to `D_{u'}` and both outer fingers to `D_u` (together with `u`'s single outgoing root contact, if `u ≠ t`). All ribbons are pairwise disjoint.
- For each `v ≠ t` with `out_D(v) = 1` (arc `v → u`), place a permanent 3-contact junction connecting the root contact from `D_v` to both fingers of `v → u`.
- For each `v ≠ t` with `out_D(v) = 2` (arcs `v → u_1` and `v → u_2`), place a **10-terminal switch disk** `T_v` with pins `0, 1, …, 9` ordered **counterclockwise** around `∂T_v`, defining five contact intervals at the odd gaps `g` (between pin `g` and `g+1 mod 10`): gap `9` is the root contact from `D_v`; gaps `1, 3` are the two fingers of `v → u_1`; gaps `5, 7` are the two fingers of `v → u_2` (matching the planar cyclic order of `u_1, u_2` around `v`). The two allowed internal boundary matchings of `T_v` are:
  $$M_L = (0,5)(1,2)(3,4)(6,7)(8,9), \qquad M_R = (4,9)(0,1)(2,3)(5,6)(7,8).$$
  Tracing alternating contact gaps and matched arcs: `M_R` partitions the five contact gaps into `{9, 1, 3}, {5}, {7}` (connecting the root to both fingers of `v → u_1`, capping `u_2` off separately), while `M_L` partitions them into `{9, 5, 7}, {1}, {3}` (connecting the root to both fingers of `v → u_2`, capping `u_1` off separately).

**Lemma 2 (Boundary-Circle Count).** *For any assignment of `{M_L, M_R}` to the switch disks whose induced multigraph `K` has `c` connected components, the resulting planar matching consists of exactly `2c - 1` simple closed curves.*

*Proof.* Under either mode, each selected arc thickens a tree joining the root contact to both target fingers, while the two unused finger stubs retract onto their target disks without changing the number of boundary circles. Thus the resulting compact oriented surface `Σ ⊂ S^2` deformation-retracts onto `K`. For each connected component `K_i` of `K` (with `V_i` vertices, `E_i` edges, and `b_i` boundary circles), its subsurface `Σ_i ⊂ S^2` has genus `0`, so Euler characteristic gives `2 - b_i = χ(Σ_i) = V_i - E_i`, hence `b_i = 2 - V_i + E_i`. Summing over all `c` components gives
$$\sum_{i=1}^c b_i = 2c - |V(K)| + |E(K)| = 2c - (2n-1) + (2n-2) = 2c - 1.$$
Hence the diagram has exactly `1` circle iff `c = 1` iff `K` is a spanning tree. $\square$

---

## Section 4. Compilation to a Closed Strip Event Stream

Suppress all degree-`2` permanent joins (rim segments on `D_u, D_{u'}` and fixed 3-contact junctions) by following strands. What remains is a planar noncrossing exterior matching on `10m` pins belonging to `m` switch disks, plus `f` free closed loops avoiding all switches.
- If `m = 0`: return the constant YES board `37 × 6` if `f = 1`, else the constant NO board `5 × 6`.
- If `f ≥ 1` or the switch-disk adjacency graph (edges = exterior strands) is disconnected (≥ 2 components): every choice yields at least `2` circles, so return the constant NO board `5 × 6`.
- Otherwise `m ≥ 1`, `f = 0`, and the switch-disk graph is connected.

Read a **strip diagram** downwards as a sequence of events acting on `a` active parallel strands (indexed `0, …, a-1` left-to-right):
- **`birth i`** (`0 ≤ i ≤ a`): inserts a cup (two new adjacent strands joined at their tops) at positions `i, i+1`, increasing `a` by `2`.
- **`death i`** (`0 ≤ i ≤ a-2`): caps (joins) adjacent active strands `i, i+1` and removes them, decreasing `a` by `2`.
- **`switch i`** (`0 ≤ i ≤ a-5`): places a 5-strand switch gadget on consecutive strands `i, …, i+4` with top pins `0,1,2,3,4` (left-to-right) and bottom pins `9,8,7,6,5` (left-to-right), admitting modes `M_L` or `M_R`.

**Isolated switch at position `p` with starting pin `r ∈ {0, …, 9}`:**
1. Execute `r` nested births at `p, p+1, …, p+r-1` (creating left legs `L_1, …, L_r` and right legs `R_r, …, R_1`).
2. Execute `5` nested births at `p+r, p+r+1, …, p+r+4` and apply `switch (p + r + 5)`. The `5` nested cups route the switch's top pins `0..4` to lanes `p+r+4, …, p+r` and bottom pins `9..5` stay at `p+r+5, …, p+r+9`, giving physical pins `[4,3,2,1,0,9,8,7,6,5]` in order. Relabeling by the bijection `q(x) = (4 - x) mod 10` maps these outputs to logical pins **`[0,1,2,3,4,5,6,7,8,9]`** in counterclockwise order and swaps `M_L ↔ M_R` (preserving the set `{M_L, M_R}` and mapping physical gaps `4, {0,2}, {6,8}` to logical gaps `9, {1,3}, {5,7}`, verified in `verify.py` Section 4).
3. Execute `r` deaths at `p+r-1, p+r-2, …, p`, capping `L_r` with pin `0`, `L_{r-1}` with pin `1`, …, `L_1` with pin `r-1`. Tracing through `R_r, …, R_1` outputs `[r, r+1, …, 9, 0, …, r-1]` in exact counterclockwise order without introducing any cycle.

**Building the full event stream:**
1. Start with one isolated switch (at `p = 0, r = 0`), maintaining the invariant that the current active strands list the unused boundary pins of a connected tree of already-attached switch disks in counterclockwise order.
2. While an unattached switch disk `S` has an exterior edge connecting some active strand `a_i` to pin `r` of `S`, create an isolated switch for `S` at position `p = i + 1` with starting pin `r` (placing pins `[r, r+1, …, r-1]` immediately right of `a_i`), then execute `death i` to glue `a_i` to pin `r`. Tracing the outer boundary confirms `a_i` is replaced by `[r+1, …, 9, 0, …, r-1]` in exact counterclockwise order.
3. Once all `m` switches belong to the tree, the remaining exterior edges form a planar noncrossing matching on the `8m + 2` active strands. Any noncrossing matching on a nonempty ordered list contains a matched pair at consecutive positions `(i, i+1)` (pick one minimizing linear span `|pos(y) - pos(x)|`; no chord can lie strictly inside without violating minimality). Repeatedly execute `death i` until the final event `death 0` at `a = 2`.

**Lane-bank compilation to rigid gates `e_i`.** Let `A_max` be the peak active strand count during the event stream (`A_max ≤ (8m + 2) + 28 = 8m + 30`), and set `W = max(6, A_max)` (note `W` is even and `W = O(m)`). Define the rigid operation `e_i` (`0 ≤ i ≤ W-2`) to pair upper ports `(i, i+1)`, pair lower ports `(i, i+1)`, and connect every other port straight through. Start at the top with all `W` lanes paired as adjacent cups `(0,1), (2,3), …, (W-2, W-1)` (`a` active strands on the left, `(W-a)/2` banked cups on the right):
- `birth i` (`a` active) compiles to `e_{a-1}, e_{a-2}, …, e_i`, sliding the leftmost banked cup left across `a - i` active strands (zero closed loops created; strand connectivity preserved).
- `death i` (`a` active, non-final) compiles to `e_i, e_{i+1}, …, e_{a-3}`: `e_i` caps `(i, i+1)` (closing a circle if they were already joined), and `e_{i+1}, …, e_{a-3}` slide the new lower cup right into the bank.
- `switch i` compiles directly to `switch i`.
- Final `death 0` (`a = 2`) compiles to the odd-indexed gates `e_1, e_3, …, e_{W-3}` followed by bottom adjacent caps `(0,1), (2,3), …, (W-2, W-1)`, which connect the final two active strands straight through every banked cup (closing the final abstract cap).

**Lemma 3 (Exact 2-Coloring Count / Component Invariant).** *Assigning `2` independent colors `{0, 1}` to each connected component, the exact boundary-state transfer operators `cup_i, cap_i, rigid_i = cup_i ∘ cap_i` satisfy `slide_left`, `slide_right`, `closed_cup`, and `bottom_closure` identically for all state functions `f` (`verify.py`, Section 5).*
- Proof of `slide_left`: On `(pre, x, y, z, rest)` with `f` supported on lengths `≥ i+1`, `rigid_i (cup_{i+1} f)` forces `x=y` (cup) and sums over `b ∈ {0,1}` with `cap_i` putting `(b,b)` before `z`, then `cup_{i+1}` enforces `b=z`, collapsing the sum to `b=z` and yielding `f(pre, z, rest)` if `x=y` else `0`, which equals `cup_i f`! `slide_right` is symmetric.
- Proof of `closed_cup`: `cap_i (cup_i f)` inserts `(0,0)` and `(1,1)` which both pass `cup_i`, yielding `2 f`.
- Proof of `bottom_closure`: By induction on `k = W/2 - 1`, applying `e_{2k-1}` to the rightmost banked cup slides it left by `slide_left`, and `close_{k+2} ∘ cup_{2k+1} = close_{k+1}` collapses the rightmost two bottom caps into one, reducing to `k - 1` until `cap_0 f ()`.

Hence for **every** choice of switch modes `c : {switches} → {M_L, M_R}`, the compiled gate list `gs` with top caps `(0,1), …, (W-2, W-1)` and bottom caps `(0,1), …, (W-2, W-1)` has **exact** total loop count equal to the circle count of the plane diagram under `c` (in particular, `1` closed cycle $\iff$ `2^1 = 2` colorings $\iff$ `G` has a directed Hamiltonian cycle).

---

## Section 5. Realization as a Fully Labeled Rectangular Board

Let `gs` be the compiled list of `rigid a` and `switch a` gates at even width `W ≥ 6`. Assign spans `span(rigid a) = 16` and `span(switch a) = 20` (both divisible by `4`), and let `H = 5 + ∑_{g ∈ gs} span(g)` (so `H ≡ 1 (mod 4)` and `y_bot := H - 1 = 4 + ∑ span(g) ≡ 0 (mod 4)`).

Define the periodic **background pose** `B(y, x) = S^{y mod 4} E^{x mod 4} A` and digit `bg(y, x) = top(B(y, x))`. Explicitly, rows `y ≡ 0, 1, 2, 3 (mod 4)` repeat `[1,5,6,2]`, `[4,4,4,4]`, `[6,2,1,5]`, `[3,3,3,3]`. Note that **every odd background row is constant (`4` or `3`)**.

Define the `H × W` board `R_cyc` row-by-row:
- **Top closure (`y ∈ {0, 1, 2, 3}`):** `R_cyc[y, x] = bg(y, x)` for all `0 ≤ x < W`. *(This replaces Uljaj's 10×6 `EndFrame` endpoint gadget!)*
- **Gate bands (starting at `y_s ≡ 0 (mod 4)`, `y_s ≥ 4`):** For local row `r = y - y_s ∈ [0, span(g)-1]`:
  - If `g = switch a` (`0 ≤ a`, `a + 5 ≤ W`): for `a ≤ x < a+5`, print `switchDigit(a mod 4, r, x - a) = top(P_{a,r,x-a})`, where `c = S^{⌊r/5⌋} B(0, a)` and `P_{a,r,j} = E^j c` if `r mod 5 = 0` else `S^{(r mod 5)-1} E^j S(c)`; otherwise print `bg(r, x)`.
  - If `g = rigid a` (`0 ≤ a ≤ W-2`): for `r ≥ 13`, print `bg(r, x)`. For `0 ≤ r < 13`:
    - If `a + 2 < W`: for `a ≤ x < a+3`, print `rename(a mod 4, False, RIGID[r, x-a])`; otherwise `bg(r, x)`.
    - If `a = W - 2` (right wall): for `W - 3 ≤ x < W`, print `rename((a+1) mod 4, True, RIGID[r, a+1-x])`; otherwise `bg(r, x)`.
    Here `RIGID` is the fixed 13×3 array:
    `(1,5,6), (6,4,4), (5,5,1), (1,1,5), (2,4,4), (4,2,2), (1,1,3), (3,3,1), (6,2,2), (1,3,6), (5,5,1), (6,3,3), (1,5,6)`,
    and `rename(α, mirror, d)` maps `(1,2,3,4,5,6)` to `(t, e', s, 7-s, 7-e', 7-t)` where `(t, e, s) = B(0, α)` and `e' = 7-e` if `mirror` else `e`.
- **Bottom closure (`y = y_bot`):** `R_cyc[y_bot, x] = bg(0, x)` for all `0 ≤ x < W`.

Notice that **every band's last row (`r = 15` for `rigid`, `r = 19` for `switch`) and top closure row `y = 3` are globally constant `3`**, and **every `rigid` band's local row `r = 13` is globally constant `4`**.

### Lemma 4 (Top and Bottom Background Closure — New Core Lemma)
*In any rollable Hamiltonian cycle on `R_cyc` (even if chirality is unprescribed):*
1. *The die must be right-handed (`RH`), and the pose at `(0,0)` is uniquely `A = (1, 2, 3)`.*
2. *Rows `0..3` uniquely force the top seam edges to pair `(0,1), (2,3), …, (W-2, W-1)` on row `0`, run straight vertically through rows `1, 2, 3`, and enter row `4` at every column `x` with the exact pose `B(0, x)`.*
3. *Rows `y_bot - 1, y_bot` uniquely force the bottom seam edges to pair `(0,1), (2,3), …, (W-2, W-1)` on row `y_bot`, leaving row `y_bot - 1` at every column `x` with exact pose `B(3, x)` (and entering `y_bot` with `B(0, x)`).*

*Proof.* First observe chirality: row `1` is constant `4`, so `(1, 0)` cannot use any horizontal edge; since every cell has degree `2` and `(1,0)` has only two vertical neighbors, the edge `(0,0)–(1,0)` is forced. Cell `(0,0)` has no `N` or `W` neighbor, so its second edge must be `(0,0)–(0,1)`. Thus at `(0,0)`, `top(p) = 1`, `top(S(p)) = 4`, and `top(E(p)) = 5`, which by Section 1 uniquely forces `RH` chirality and `p(0,0) = (1,2,3)`.

For rows `0..3`: every cell on constant rows `y = 1` (`4`) and `y = 3` (`3`) uses both `N` and `S` edges. Hence every cell on row `2` already has degree `2` (zero horizontal edges), and every cell `(0, x)` has no `N` neighbor and its `S` edge forced, leaving degree `1` inside the path `P_W` on row `0`. Because `W` is even, `P_W` has the unique perfect matching `{(0, 2j)–(0, 2j+1) : 0 ≤ j < W/2}`. By unique pose determination on the forced edge `(0, x) → (1, x)` (`top = bg(0,x)`, `S-top = 4`), `p(0, x) = B(0, x)` uniquely, and rolling south gives `p(y, x) = B(y, x)` for `0 ≤ y ≤ 3`, arriving at row `4` with `S(B(3, x)) = B(0, x)`. All forced horizontal edges `(0, 2j)–(0, 2j+1)` satisfy `E(B(0, 2j)) = B(0, 2j+1)`.

For row `y_bot`: row `y_bot - 1` is globally constant `3`, so every `(y_bot - 1, x)` uses both `N` and `S` edges. Thus every `(y_bot, x)` has no `S` neighbor and its `N` edge forced, forcing the unique perfect matching `{(y_bot, 2j)–(y_bot, 2j+1)}` on `P_W`. Unique pose determination on `(y_bot, x) → (y_bot - 1, x)` (`top = bg(0,x)`, `N-top = 3` gives `southFace = 3`) uniquely forces `p(y_bot, x) = B(0, x)` and `p(y_bot - 1, x) = B(3, x)`. *(Exhaustively verified for `W ∈ {6, 8, 10, 12}` in `verify.py`, Section 2.)* $\square$

### Lemma 5 (Rigid Band Lemma)
*In any rollable Hamiltonian cycle on `R_cyc`, every `rigid a` band forces the exact port pairing `e_a` between its top seam (`r = 0`) and bottom seam (`r = 16`), with zero internal cycles, exact poses `B(0, x)` at every top and bottom port, and zero horizontal edges crossing outside the guarded box `[a-1, a+3] ∩ [0, W-1]` (or `[W-4, W-1]` for `a = W-2`).*

*Proof.* Every odd row `r ∈ {1, 3, 5, 7, 9, 11}` strictly outside the guarded box has equal `bg(r, x)` digits horizontally (including its neighbor facing the guard column, which holds `bg(r, ·)`), so both vertical edges are forced, saturating all strictly exterior even cells (`r ∈ {2, 4, 6, 8, 10}`) and preventing any horizontal edge across the guarded box's vertical sides. Globally constant rows `r = -1` (`3`) and `r = 13` (`4`) force `N` edges on all cells of `r = 0` and `S` edges on all cells of `r = 12`. Exhaustive arc-consistency + DFS search over all `24` `RH` poses and all `6` direction pairs (`verify.py`, Section 3) proves that across all `4` phases `a mod 4 ∈ {0,1,2,3}`, both orientations (`mirror ∈ {False, True}`), and all `4` (resp. `2`) guard-presence configurations (`24` cases total), there is **exactly one** valid local degree-`2` cover: it covers every cell with no internal cycle, induces precisely `e_a` (with guard columns passing straight through), and pins every port at `r = 0` and `r = 12` to `B(0, x)`. Spacer rows `r = 13, 14, 15` (`4`, `bg(2,x)`, `3`) are forced vertical, transferring `B(0, x)` unchanged to `r = 16`. $\square$

*(Remark on right-wall mirroring: for `a = W-2` with `o = (a+1) mod 4`, the composition of east-west reflection and the label renaming `rename(o, True, ·)` preserves `RH` chirality, sends `W` to `E`, fixes `S`, and maps `B(r, j)` to `B(r, o - j)`.)*

### Lemma 6 (Four-Core Switch Band Lemma)
*In any rollable Hamiltonian cycle on `R_cyc`, every `switch a` band has zero horizontal edges crossing `a-1 ↔ a` or `a+4 ↔ a+5`, covers all `100` cells of `[0..19] × [a..a+4]` with exact port poses `B(0, x)` at `r = 0` and `r = 20`, and induces exactly one of the two matchings `M_L` or `M_R` on its `10` boundary ports (top `0..4`, bottom `9..5`). Conversely, both `M_L` and `M_R` are realized with exact boundary poses.*

*Proof.* For all `4` phases `a mod 4 ∈ {0,1,2,3}`, columns `0` and `4` of `switchDigit` equal `bg(r, a)` and `bg(r, a+4)` on all `20` rows (`verify.py`, Section 4). Hence every odd row outside `[a, a+4]` (even at `a-1` and `a+5`) sees equal `bg` digits horizontally and is forced vertical, saturating all exterior even rows `r = 2, 4, …, 18`; at `r = 0`, constant rows `r = -1` (`3`) and exterior `r = 1` (`4`) force both vertical edges on all exterior cells. Inside `[a, a+4]`, rows `r ∈ {-1, 2, 4, 7, 9, 12, 14, 17, 19}` are all constant across the `5` columns, forcing vertical edges on every collar cell and thereby forcing `N` on `r = 5k` and `S` on `r = 5k+1` for each of the four `2 × 5` cores (`k = 0, 1, 2, 3`), as well as vertical transit through spacer rows `5k+2, 5k+3, 5k+4`.

Exhaustive enumeration (`verify.py`, Section 4) shows each `2 × 5` core has **exactly two** valid local degree-`2` covers, `L` (vertical rung at column `0`, horizontal pairs `(1,2),(3,4)` on both rows) and `R` (vertical rung at column `4`, horizontal pairs `(0,1),(2,3)` on both rows), both uniquely pinning every core cell to `switchPose(a, 5k+y, j)` and matching `B(0, a+j)` at top and bottom seams. Among all `2^4 = 16` sequences in `{L, R}^4`, any two equal consecutive cores create a closed internal cycle (impossible inside a single Hamiltonian cycle). The remaining two sequences, **`LRLR`** and **`RLRL`**, have zero internal cycles, cover all `100` cells, and induce precisely `M_L = (0,5)(1,2)(3,4)(6,7)(8,9)` and `M_R = (4,9)(0,1)(2,3)(5,6)(7,8)`. $\square$

---

## Section 6. Proof of the Theorem (Both Directions & Polynomial Size)

**($\Rightarrow$) Source tour implies rollable Hamiltonian cycle.** If `G` has a directed Hamiltonian cycle, Lemma 1 yields a choice making `K` a spanning tree, Lemma 2 yields `1` boundary circle, and Lemma 3 gives a switch-mode choice `c` such that the compiled gate network (with top and bottom adjacent pairings) forms a **single closed cycle**. Realize each top/bottom strip by Lemma 4, each `rigid` gate by its unique cover (Lemma 5), and each `switch` gate by `LRLR` (for `M_L`) or `RLRL` (for `M_R`) (Lemma 6). Every cell of `R_cyc` lies in exactly one strand segment, all seam poses agree with `B(0, x)` (`RH` chirality), and the union of all strand segments is a single closed cycle visiting every cell of `R_cyc` exactly once and returning to `(0,0)` with pose `A = (1,2,3)`.

**($\Leftarrow$) Rollable Hamiltonian cycle implies source tour.** Suppose `R_cyc` admits any rollable Hamiltonian cycle (even with free start and unprescribed chirality). By Lemma 4, the die must be `RH` with pose `(1,2,3)` at `(0,0)`, and the top and bottom closures force the exact adjacent pairings `(0,1), …, (W-2, W-1)` with exact seam poses `B(0, x)`. By Lemmas 5 and 6, every band has no side crossings, covers all of its cells without internal cycles, and implements its exact `e_a` (unique) or `{M_L, M_R}` port pairing. Contracting each certified band strand to its abstract port edge preserves the number of connected components; since the full cycle has `1` component, the induced abstract matching under the observed switch choices has `1` closed cycle (`2` colorings). By Lemma 3, the plane wiring diagram has `1` circle; by Lemma 2, `K` has `c = 1` component (hence is a spanning tree); by Lemma 1, `D` has a directed Hamiltonian `s`-`t` path; closing `t → s` and contracting split arcs gives a directed Hamiltonian cycle of `G`.

**Constant cases.** In the decided cases (`m = 0`, `f ≥ 1`, or disconnected switch graph), the emitted boards are `oneLoop = (W=6, gs=[rigid 1, rigid 3])` (`37 × 6`, YES) and `empty = (W=6, gs=[])` (`5 × 6`, NO), both verified directly in `verify.py` (Section 6).

**Polynomial size and time.** Let `N = |V(G)|`. Normalization and splitting yield `n = 2N` vertices and at most `3N` arcs, so `m ≤ 2N`. Constructing the disk-and-finger diagram and spanning tree of switch disks takes `O(N^2)` time (elementary planar rotation-system traversal). The strip event stream has `|es| ≤ 30m + 2 = O(N)` events and peak width `W ≤ max(6, 8m + 30) = O(N)`. Each event expands to at most `W + 1` gates, so `|gs| ≤ |es|(W+1) = O(N^2)` and `H = 5 + ∑ span(g) ≤ 5 + 20|gs| = O(N^2)`. Thus `R_cyc` has `H · W = O(N^3)` cells and every cell digit is computed in `O(1)` time from local coordinates and gate parameters, yielding a polynomial-time many-one reduction.

**Starting and chirality variants.** By Lemma 4(1), every cycle on `R_cyc` visits `(0,0)` and has unique pose `(1,2,3)` there under `RH` (and no cycle exists under `LH`). Therefore variants (1)–(4) of the Theorem all have the exact same YES/NO answer on `R_cyc` (and swapping labels `2 ↔ 5` everywhere gives the `LH` counterpart). $\square$

---

## Verification Summary (`verify.py`)

Run `.venv/bin/python -B -W error -u targets/topp68-rolling-die-cycle/verify.py`:
- **Self-AST check:** Zero `float`/`complex` literals or calls, zero `ast.Div`.
- **Section 1:** Exact `SO(3, Z)` cube group (`24` `RH` and `24` disjoint `LH` poses, closure, unique `(top, dir, next_top)` determination, chirality lock at `(0,0)=1, (1,0)=4, (0,1)=5`).
- **Section 2 (Lemma 4):** Exhaustive unique top `4 × W` & bottom `2 × W` `bg` closure for `W ∈ {6, 8, 10, 12}` with exact `B(0, x)` poses.
- **Section 3 (Lemma 5):** Exhaustive unique `13 × 3` rigid cover across all `24` `(phase, mirror, guard)` cases, matching `e_a` and `B(0, x)` poses, zero internal cycles.
- **Section 4 (Lemma 6):** Exhaustive `20 × 5` 4-core switch verification across all `4` phases: seam/collar checks, exactly `2` covers (`L, R`) per `2 × 5` core, all `16` combinations in `{L, R}^4` (only `LRLR` and `RLRL` cycle-free), exact matchings `M_L, M_R`, gap orbits `[[0,2,4],[6],[8]]` / `[[0],[2],[4,6,8]]`, and `q(x) = (4 - x) mod 10` symmetry.
- **Section 5 (Lemma 3):** Exact 2-coloring identities `slide_left`, `slide_right`, `closed_cup`, `bottom_closure` on all Boolean vectors for small widths.
- **Section 6 (End-to-End 24-Pose CP-SAT):** `9/9` full literal state-graph Hamiltonian-cycle tests (with explicit post-solve step-by-step roll & wrap-around verification): `empty` (`5×6`) UNSAT, `oneLoop` (`37×6`, `RH`) SAT (222 moves, start `(1,2,3)`), `oneLoop` (`37×6`, `LH`) UNSAT, `oneLoop` swapped `2↔5` (`37×6`, `LH`) SAT, `twoLoops` (`53×6`) UNSAT, `switch0+oneLoop` (`57×6`) SAT (342 moves), `switch0` alone (`25×6`) UNSAT, `rightwall rigid 4,4 + oneLoop` (`69×6`, `closed_cup`) UNSAT, `rightwall rigid 3,4 + oneLoop` (`69×6`, `slide_right`) SAT.
