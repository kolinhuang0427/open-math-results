# Counterexample to the $k$-Colored Cycle-Coloring Conjecture (`arXiv:1201.2712v1`)

We disprove the conjecture in `arXiv:1201.2712v1` (`main.tex` lines `925-929`) for **every integer $k \ge 3$** using an explicit, 3-fold rotationally symmetric cactus digraph $D_k$ with:
- $n = 3k$ vertices,
- $|A| = 3k + 3$ arcs (simple, loopless, asymmetric, strongly connected),
- $m = k + 1$ colors $\{0, 1, \dots, k\}$.

The smallest instance is **$k = 3$**: $9$ vertices, $12$ arcs, and $4$ colors.

## Construction of $D_k$ (for any $k \ge 3$)

Let $M = \{3, 4, \dots, k\}$ (so $|M| = k - 2$; for $k = 3$, $M = \{3\}$).
Indices $i \in \{0, 1, 2\}$ are taken modulo $3$; write $i^- = (i - 1) \bmod 3$ and $i^+ = (i + 1) \bmod 3$.

- **Vertices ($3k$):**
  - Three hub vertices $0, 1, 2$.
  - For each $i \in \{0, 1, 2\}$, $k - 1$ petal vertices $v_{i,1}, v_{i,2}, \dots, v_{i,k-1}$. (Identify $v_{i,0} := i$ and $v_{i,k} := i$.)
- **Arcs ($3k + 3$) and colors in $\{0, 1, \dots, k\}$:**
  1. **Central triangle $C$ (3 arcs):**
     $$0 \xrightarrow{\,0\,} 1 \xrightarrow{\,1\,} 2 \xrightarrow{\,2\,} 0.$$
  2. **Three petals $P_i$ ($i \in \{0, 1, 2\}$, $k$ arcs each):**
     $$i = v_{i,0} \xrightarrow{\,i^-\,} v_{i,1} \xrightarrow{\,3\,} v_{i,2} \xrightarrow{\,4\,} \cdots \xrightarrow{\,k\,} v_{i,k-1} \xrightarrow{\,i^-\,} v_{i,0} = i.$$

For **$k = 3$** (with $v_{0,r} = 2+r$, $v_{1,r} = 4+r$, $v_{2,r} = 6+r$ for $r = 1, 2$), the $12$ colored arcs $(u, v, c)$ are:
- Central triangle $C$: $(0,1,0),\ (1,2,1),\ (2,0,2)$.
- Petal $P_0$: $(0,3,2),\ (3,4,3),\ (4,0,2)$.
- Petal $P_1$: $(1,5,0),\ (5,6,3),\ (6,1,0)$.
- Petal $P_2$: $(2,7,1),\ (7,8,3),\ (8,2,1)$.

## Verification of All Hypotheses

1. **Simple, loopless, asymmetric, $m$-colored digraph:** For $k \ge 3$, every petal has $k \ge 3$ arcs, so no self-loops, parallel arcs, or $2$-cycles exist. Every color in $\{0, 1, \dots, k\}$ is used at least once, so $D_k$ is $(k+1)$-colored.
2. **Every arc belongs to a directed cycle:** $A(D_k) = A(C) \sqcup A(P_0) \sqcup A(P_1) \sqcup A(P_2)$ is a partition into four directed cycles (hence $D_k$ is also strongly connected).
3. **Every directed cycle is at most $k$-colored:** Each hub $i \in \{0, 1, 2\}$ is a cut-vertex separating $P_i \setminus \{i\}$ from the rest of $D_k$, so the **only** simple directed cycles in $D_k$ are $C, P_0, P_1, P_2$ (the standard meaning of "directed cycle" in Bang-Jensen & Gutin, *Digraphs*, 2nd ed., 2009, explicitly adopted at `main.tex` line `192`).
   - $\operatorname{colors}(C) = \{0, 1, 2\}$ has size $3 \le k$.
   - $\operatorname{colors}(P_i) = \{i^-\} \cup M$ has size $1 + (k - 2) = k - 1 \le k$.

*(Remark: Even for directed cycles that are strictly simple, all 4 have $\le k$ colors; for $k = 3$ the 3 petals are even $2$-colored.)*

## Proof that $D_k$ Has No $k$-Colored Kernel

For any two distinct vertices $x, y \in V(D_k)$, write $x \leadsto_{\le k} y$ if there is a directed path (or even a directed walk — every claim of non-reachability below holds for **both** directed paths and directed walks!) from $x$ to $y$ using at most $k$ distinct colors.

For each $i \in \{0, 1, 2\}$ and $r \in \{1, \dots, k-1\}$, let:
- $\mathrm{in}_i(r) := \operatorname{colors}(i \to v_{i,1} \to \dots \to v_{i,r}) = \{i^-\} \cup \{3, \dots, r+1\}$ (empty range if $r = 1$),
- $\mathrm{out}_i(r) := \operatorname{colors}(v_{i,r} \to \dots \to v_{i,k-1} \to i) = \{i^-\} \cup \{r+2, \dots, k\}$ (empty range if $r = k - 1$).

Note that every directed walk from $x \in P_i \setminus \{i\}$ to $y \notin P_i$ must traverse the entire directed subpath $x \to \dots \to i$ of $P_i$ (using all colors in $\mathrm{out}_i(r)$), and every directed walk from $x \notin P_j$ to $y = v_{j,s} \in P_j \setminus \{j\}$ must traverse the entire directed subpath $j \to \dots \to y$ of $P_j$ (using all colors in $\mathrm{in}_j(s)$). Furthermore, between any two hubs $a \neq b$, every directed walk from $a$ to $b$ contains the unique simple directed path from $a$ to $b$ in $C$.

We establish four reachability facts (for all $i \in \{0, 1, 2\}$ and $r, s \in \{1, \dots, k-1\}$):

1. **Hubs reach everything ($i \leadsto_{\le k} y$ for all $y \neq i$):**
   - If $y \in P_i$: the path along $P_i$ uses $\subseteq \{i^-\} \cup M$ ($k - 1 < k$ colors).
   - If $y \in P_{i+1}$: going $i \xrightarrow{i} (i+1)$ and then along $P_{i+1}$ uses $\subseteq \{i\} \cup M$ (since $(i+1)^- = i$), at most $k - 1 < k$ colors.
   - If $y \in P_{i-1}$: going $i \xrightarrow{i} (i+1) \xrightarrow{i^+} (i-1)$ and then along $P_{i-1}$ uses $\subseteq \{i, i^+\} \cup M$ (since $(i-1)^- = i^+$), at most $2 + (k - 2) = k$ colors.

2. **No $v_{i+1,1}$ reaches $i$ ($v_{i+1,1} \not\leadsto_{\le k} i$):**
   Every directed walk from $v_{i+1,1}$ to $i$ must traverse $v_{i+1,1} \to \dots \to (i+1)$ (colors $\{i\} \cup M$), then $(i+1) \xrightarrow{i^+} (i-1) \xrightarrow{i^-} i$ (colors $\{i^+, i^-\}$). The union is $\{0, 1, 2\} \cup M = \{0, \dots, k\}$, all $k + 1$ colors.

3. **Every petal vertex $v_{i,r}$ reaches all other vertices of $P_i$ and all vertices of $P_{i+1}$:**
   - Inside $P_i$: $\operatorname{colors}(P_i) = \{i^-\} \cup M$ has size $k - 1 < k$.
   - To $y \in P_{i+1}$: going $v_{i,r} \to \dots \to i \xrightarrow{i} (i+1) \to \dots \to y$ uses colors contained in $\{i^-, i\} \cup M$ (since $(i+1)^- = i$), which has size $2 + (k - 2) = k$.

4. **No $v_{i+1,1}$ reaches any $v_{i,r}$ ($v_{i+1,1} \not\leadsto_{\le k} v_{i,r}$):**
   Every directed walk from $v_{i+1,1}$ to $v_{i,r}$ passes through $i$, so by Fact 2 it already uses all $k + 1$ colors $\{0, \dots, k\}$.

Now suppose for contradiction that $K \subseteq V(D_k)$ is a $k$-colored kernel (nonempty, $k$-colored independent, $k$-colored absorbent):
- **Case 1: $K$ contains a hub $i \in \{0, 1, 2\}$.** By Fact 1 and $k$-colored independence, $K = \{i\}$. By Fact 2, $v_{i+1,1} \not\leadsto_{\le k} i$, contradicting $k$-colored absorption.
- **Case 2: $K$ contains no hub.** Since $K \neq \emptyset$, pick $v_{i,r} \in K$ for some $i \in \{0, 1, 2\}$ and $r \in \{1, \dots, k-1\}$.
  - By Fact 3, $v_{i,r}$ reaches every other vertex of $P_i$ and every vertex of $P_{i+1}$ in at most $k$ colors, so independence forbids $K$ from containing any other vertex of $P_i \cup P_{i+1}$.
  - By Fact 3 applied to $i - 1$, every vertex $v_{i-1,s} \in P_{i-1} \setminus \{i-1\}$ reaches $v_{i,r}$ in at most $k$ colors, so independence also forbids $K$ from containing any vertex of $P_{i-1}$.
  - Hence $K = \{v_{i,r}\}$.
  - By Fact 4, $v_{i+1,1} \not\leadsto_{\le k} v_{i,r}$, contradicting $k$-colored absorption.

Therefore $D_k$ has no $k$-colored kernel, for every integer $k \ge 3$. $\blacksquare$

## Verification

`verify.py` (exact integer arithmetic only, zero floats, zero division) checks $D_k$ for $k = 3, 4, 5$:
1. Simple, loopless, asymmetric digraph on $3k$ vertices and $3k + 3$ arcs using $k + 1$ colors.
2. Exact enumeration of all simple directed cycles: confirms there are strictly $4$ ($C, P_0, P_1, P_2$), that they partition $A(D_k)$, and that each uses at most $k$ colors.
3. Exact computation of the $k$-colored closure $\mathfrak{C}_k(D_k)$ for **both** simple directed paths and directed walks (verifying they agree).
4. Exhaustive search over all nonempty subsets $K \subseteq V(D_k)$ ($2^9 - 1 = 511$ for $k = 3$, backtracking for $k = 4, 5$) confirming zero $k$-colored kernels exist.
5. Direct verification of Facts 1–4 for $k = 3, 4, 5, 6$.
