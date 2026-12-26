# Counterexample to Radenne's Monochromatic-to-Perfect Tiling Question (*DMTCS* proc. AA, 2001)

We answer **NO** to the open question posed in Section 4 (*Conclusion and perspectives*, p. 298) of Gilles Radenne, *"Tilings of a Domain on a Hexagon Mesh with Balanced 3-Tiles"*, *DMTCS* proc. AA (DM-CCG), 2001, pp. 287–300 (see [TARGET.md](TARGET.md)). Every combinatorial, topological, and exhaustive-enumeration claim below is verified by exact integer arithmetic in [verify.py](verify.py).

## Theorem

There exists a finite, balanced, $180^\circ$-rotationally symmetric, $2$-vertex-connected, simply connected (closed topological disk) hexagon domain $\mathcal{D}_{12}$ of $12$ cells such that:
1. $\mathcal{D}_{12}$ is **even** (every tiling of $\mathcal{D}_{12}$ with balanced 3-tiles contains an even number of bars; in fact, among all $10$ tilings, nine use $2$ bars and one uses $4$ bars).
2. $\mathcal{D}_{12}$ admits an $i$-monochromatic tiling for **every** color $i \in \{a, b, c\}$ (each unique, using $2$ bars of color $i$ and $2$ triangles).
3. $\mathcal{D}_{12}$ admits **no** perfect tiling ($\mathrm{Per}(\mathcal{D}_{12}) = \emptyset$).

---

## Construction

Use standard axial integer coordinates $(q, r) \in \mathbb{Z}^2$ for the regular hexagonal grid, where each hexagon $(q, r)$ has the six neighbors
$$N(q, r) = \{(q+1, r),\, (q, r+1),\, (q-1, r+1),\, (q-1, r),\, (q, r-1),\, (q+1, r-1)\}.$$
Define the proper 3-coloring $c : \mathbb{Z}^2 \to \{a, b, c\}$ by
$$c(q, r) = \begin{cases} a & \text{if } q - r \equiv 0 \pmod 3, \\ b & \text{if } q - r \equiv 1 \pmod 3, \\ c & \text{if } q - r \equiv 2 \pmod 3. \end{cases}$$
Every adjacent pair differs by a vector whose coordinate difference $dq - dr$ lies in $\{1, -1, 2, -2\}$, never divisible by $3$, so $c$ is a proper 3-coloring of the hexagon mesh.

Under this grid:
- The two **triangle** tiles are the triples of mutually adjacent hexagons:
  $$T_+(q, r) = \{(q, r),\, (q+1, r),\, (q, r+1)\}, \qquad T_-(q, r) = \{(q, r),\, (q-1, r),\, (q, r-1)\}.$$
- The three **bar** tiles are the collinear triples of consecutive hexagons in directions $d \in \{(1, 0),\, (0, 1),\, (1, -1)\}$:
  $$B_d(q, r) = \{(q - d_q, r - d_r),\, (q, r),\, (q + d_q, r + d_r)\},$$
  and the *color* of $B_d(q, r)$ is $c(q, r)$, the color of its middle hexagon. (Each bar automatically contains one cell of each color because $d_q - d_r \in \{1, -1, 2\}$ is coprime to $3$.)

Define the $12$-cell domain
$$\mathcal{D}_{12} = \bigl\{\, (0, 4),\, (0, 5),\, (0, 6),\, (1, 4),\, (1, 5),\, (2, 3),\, (2, 4),\, (3, 2),\, (3, 3),\, (4, 1),\, (4, 2),\, (4, 3) \,\bigr\}.$$

Plotting rows by decreasing $r$ and horizontal position $x = 2q + r$ shows the shape and 3-coloring of $\mathcal{D}_{12}$:

```text
r = 6:      a
r = 5:     b c
r = 4:    c a b
r = 3:       c a b
r = 2:        b c
r = 1:         a
```

Notice $\mathcal{D}_{12}$ is invariant under the $180^\circ$ rotation $(q, r) \mapsto (4 - q, 7 - r)$, which fixes color $a$ and swaps colors $b$ and $c$ since $(4 - q) - (7 - r) = -(q - r) - 3 \equiv -(q - r) \pmod 3$.

---

## Proof

### Step 1: $\mathcal{D}_{12}$ is a balanced, $2$-connected, closed-disk domain

- **Balance:** The color classes in $\mathcal{D}_{12}$ each have size $4$:
  - color $a$: $\{(0, 6),\, (1, 4),\, (3, 3),\, (4, 1)\}$,
  - color $b$: $\{(0, 5),\, (2, 4),\, (3, 2),\, (4, 3)\}$,
  - color $c$: $\{(0, 4),\, (1, 5),\, (2, 3),\, (4, 2)\}$.
- **Connectedness and $2$-connectivity:** In [verify.py](verify.py) we verify that $\mathcal{D}_{12}$ is connected and remains connected upon deletion of any single cell (no cut-cell).
- **No holes and simple-curve boundary:** Because every vertex of the hexagonal mesh has degree $3$ (belongs to three mutually adjacent hexagons), the boundary $\partial \mathcal{D}_{12}$ of any finite union of hexagons is a disjoint union of simple cycles. In [verify.py](verify.py) we confirm that the complement $\mathbb{Z}^2 \setminus \mathcal{D}_{12}$ is connected (no holes) and that $\partial \mathcal{D}_{12}$ consists of $30$ boundary edges and $30$ boundary vertices forming a single simple cycle. Thus $\mathcal{D}_{12}$ is homeomorphic to a closed disk.

---

### Step 2: Explicit monochromatic tilings for all three colors

Each of the following three partitions of $\mathcal{D}_{12}$ consists of two triangle tiles and two bars of the same color (uniqueness of each is also verified exhaustively in [verify.py](verify.py)):

1. **$a$-monochromatic tiling** ($\mathrm{Mon}_a(\mathcal{D}_{12}) \neq \emptyset$):
   - Triangle $T_+(0, 5) = \{(0, 5), (0, 6), (1, 5)\}$ (colors $b, a, c$),
   - Triangle $T_-(4, 2) = \{(3, 2), (4, 1), (4, 2)\}$ (colors $b, a, c$),
   - Bar $B_{(1,0)}(1, 4) = \{(0, 4), (1, 4), (2, 4)\}$ (middle cell $(1, 4)$ has color $a$),
   - Bar $B_{(1,0)}(3, 3) = \{(2, 3), (3, 3), (4, 3)\}$ (middle cell $(3, 3)$ has color $a$).

2. **$b$-monochromatic tiling** ($\mathrm{Mon}_b(\mathcal{D}_{12}) \neq \emptyset$):
   - Triangle $T_+(1, 4) = \{(1, 4), (1, 5), (2, 4)\}$ (colors $a, c, b$),
   - Triangle $T_-(4, 3) = \{(3, 3), (4, 2), (4, 3)\}$ (colors $a, c, b$),
   - Bar $B_{(0,1)}(0, 5) = \{(0, 4), (0, 5), (0, 6)\}$ (middle cell $(0, 5)$ has color $b$),
   - Bar $B_{(1,-1)}(3, 2) = \{(2, 3), (3, 2), (4, 1)\}$ (middle cell $(3, 2)$ has color $b$).

3. **$c$-monochromatic tiling** ($\mathrm{Mon}_c(\mathcal{D}_{12}) \neq \emptyset$):
   - Triangle $T_+(0, 4) = \{(0, 4), (0, 5), (1, 4)\}$ (colors $c, b, a$),
   - Triangle $T_-(3, 3) = \{(2, 3), (3, 2), (3, 3)\}$ (colors $c, b, a$),
   - Bar $B_{(1,-1)}(1, 5) = \{(0, 6), (1, 5), (2, 4)\}$ (middle cell $(1, 5)$ has color $c$),
   - Bar $B_{(0,1)}(4, 2) = \{(4, 1), (4, 2), (4, 3)\}$ (middle cell $(4, 2)$ has color $c$).

In every case the four tiles are pairwise disjoint and their union is all $12$ cells of $\mathcal{D}_{12}$.

---

### Step 3: $\mathcal{D}_{12}$ is even

As noted in the paper (p. 289, citing Conway–Lagarias [CL90]), the parity of the number of bar tiles is the same in every tiling of a given domain. Each monochromatic tiling in Step 2 contains exactly $2$ bars (even), so $\mathcal{D}_{12}$ is an **even** domain. Independently, without appealing to [CL90], [verify.py](verify.py) enumerates all general tilings of $\mathcal{D}_{12}$ using all five balanced 3-tiles: there are exactly $10$ tilings in total, nine with $2$ bars and one with $4$ bars (all even).

---

### Step 4: $\mathcal{D}_{12}$ admits no perfect tiling

Suppose for contradiction that $\mathcal{D}_{12}$ admits a perfect tiling (using only triangle tiles $T_+$ and $T_-$).

- Consider cell $(0, 4) \in \mathcal{D}_{12}$. Checking all six grid neighbors of $(0, 4)$:
  - $(1, 4) \in \mathcal{D}_{12}$,
  - $(0, 5) \in \mathcal{D}_{12}$,
  - $(-1, 5),\, (-1, 4),\, (0, 3),\, (1, 3) \notin \mathcal{D}_{12}$.
  Thus $(0, 4)$ has only two neighbors in $\mathcal{D}_{12}$, namely $(0, 5)$ and $(1, 4)$, so the **unique** triangle tile in $\mathcal{D}_{12}$ covering $(0, 4)$ is $T_+(0, 4) = \{(0, 4), (0, 5), (1, 4)\}$.

- Consider cell $(0, 6) \in \mathcal{D}_{12}$. Checking all six grid neighbors of $(0, 6)$:
  - $(0, 5) \in \mathcal{D}_{12}$,
  - $(1, 5) \in \mathcal{D}_{12}$,
  - $(1, 6),\, (-1, 7),\, (-1, 6),\, (0, 7) \notin \mathcal{D}_{12}$.
  Thus $(0, 6)$ has only two neighbors in $\mathcal{D}_{12}$, namely $(0, 5)$ and $(1, 5)$, so the **unique** triangle tile in $\mathcal{D}_{12}$ covering $(0, 6)$ is $T_+(0, 5) = \{(0, 5), (0, 6), (1, 5)\}$.

Both forced tiles contain the cell $(0, 5)$, contradicting disjointness. (By the $180^\circ$ symmetry $(q, r) \mapsto (4 - q, 7 - r)$, the cells $(4, 1)$ and $(4, 3)$ similarly force an overlap on $(4, 2)$.) Hence $\mathrm{Per}(\mathcal{D}_{12}) = \emptyset$. $\square$

---

## Scope and Non-Claims

- **Statement scope:** The question on p. 298 of Radenne (*DMTCS* proc. AA, 2001) asks: *"Given a even domain $\mathcal{D}$ which admits monochromatic tilings for all colors, does it always admit a perfect tiling ?"* without imposing strict balancing (absence of fracture lines). Our domain $\mathcal{D}_{12}$ is a balanced, even, $2$-vertex-connected closed topological disk satisfying $\mathrm{Mon}_a, \mathrm{Mon}_b, \mathrm{Mon}_c \neq \emptyset$ and $\mathrm{Per}(\mathcal{D}_{12}) = \emptyset$.
- **Strictly balanced subcase:** Note that $\mathcal{D}_{12}$ is well-balanced (by Theorem 2 of the paper, since all three monochromatic tiling sets are non-empty), but it is **not** strictly balanced (it admits fracture lines). We do **not** claim to refute the restricted variant requiring $\mathcal{D}$ to be strictly balanced.
- **Minimality and other problems:** We do not claim that $12$ is the minimum possible number of hexagons, nor do we address Conjecture 1 (p. 298) or the connectivity question for general tiling flips (pp. 298–299).
- **Standalone verification:** [verify.py](verify.py) checks balance, proper 3-coloring, connectedness, $2$-connectivity, absence of holes, single simple boundary cycle ($30$ edges, $30$ vertices), $180^\circ$ symmetry, all three explicit monochromatic tilings, uniqueness of each, all $10$ general tilings having even bar counts ($2$ or $4$), the unique-triangle overlap at $(0, 5)$, and $\mathrm{Per}(\mathcal{D}_{12}) = \emptyset$ using pure exact integer arithmetic only (no floating point, division, modulo, exponentiation, or bit shifts).
