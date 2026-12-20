# Proof: Testing for a Parity Path in an Edge-Coloring is NP-Complete

## Theorem

Consider the following decision problem `PARITY-PATH`:

- **Input:** A finite simple graph $G = (V, E)$ and an edge-coloring $f : E \to C$ (where the finite color set $C$ is part of the input).
- **Question:** Does $G$ contain a nontrivial (i.e., edge-nonempty) simple path $P$ along which every color $c \in C$ appears an even number of times?

Then `PARITY-PATH` is **NP-complete**. Equivalently, the complementary problem `PARITY-EDGE-COLORING` (deciding whether a given edge-coloring $f$ of $G$ is a parity edge-coloring, i.e., has no nontrivial parity path) is **coNP-complete**.

Moreover, both completeness results hold even when the input is restricted to finite, simple, connected, bipartite graphs $G$ of maximum degree at most $4$ equipped with a **proper** edge-coloring $f : E \to C$ in which every color class has size at most $3$.

*(Remark on fixed $k$: When the number of colors $k$ is fixed rather than part of the input, `PARITY-PATH` is solvable in linear time $O(|V|+|E|)$: if any connected component $H$ has $|V(H)| > 2^k$, pick a spanning tree $T \subseteq H$ rooted at $r \in V(T)$; by the pigeonhole principle on parity vectors $\pi(P_{r,v}) \in \mathbb{F}_2^k$, two distinct vertices $u,v \in V(T)$ have $\pi(P_{r,u}) = \pi(P_{r,v})$, so the unique $u$-$v$ path in $T$ has parity vector $0$ and is a nontrivial parity path. Otherwise every component has size at most $2^k$, so exhaustive search over all simple paths in each component takes $O(1)$ time per component.)*

---

## Step 1: Membership in NP (and coNP)

A certificate for a YES-instance $(G, f)$ of `PARITY-PATH` is a vertex sequence $P = (v_0, v_1, \dots, v_\ell)$ with $\ell \ge 1$. A verifier checks in polynomial time:
1. $1 \le \ell \le |V| - 1$ and $v_0, \dots, v_\ell$ are pairwise distinct vertices in $V$;
2. $\{v_{r-1}, v_r\} \in E$ for every $1 \le r \le \ell$;
3. for every color $c \in C$, the count $|\{r \in \{1, \dots, \ell\} : f(\{v_{r-1}, v_r\}) = c\}|$ is even.

Such a certificate exists if and only if $G$ has a nontrivial simple parity path, and has size $O(|V|)$. Hence `PARITY-PATH` $\in \mathrm{NP}$, and its complement `PARITY-EDGE-COLORING` $\in \mathrm{coNP}$.

---

## Step 2: Reduction from `3-SAT` to `1-IN-3-SAT`

Recall `1-IN-3-SAT`: given Boolean variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$, each a triple of literals $(\ell_{k,1}, \ell_{k,2}, \ell_{k,3})$ with $\ell_{k,j} \in \{x_i, \neg x_i : 1 \le i \le n\}$, decide whether there exists an assignment $z \in \{0, 1\}^n$ such that in every clause $C_k$, **exactly one** of $\ell_{k,1}, \ell_{k,2}, \ell_{k,3}$ evaluates to $1$.

For completeness, we recall the standard polynomial-time reduction from `3-SAT` (Schaefer 1978):
- If the `3-SAT` formula $\Phi_0$ has no clauses ($m_0 = 0$), it is trivially satisfiable; directly output the 4-edge path $0-1-2-3-4$ with proper edge-coloring $(1, 2, 1, 2)$, which is simple, connected, bipartite, maximum degree $2 \le 4$, color-class size $2 \le 3$, and is itself a parity path.
- If $\Phi_0$ contains an empty clause, it is trivially unsatisfiable; directly output the 1-edge path $0-1$ with edge-coloring $(1)$, which satisfies all structural constraints and has no nontrivial parity path.
- Otherwise ($m_0 \ge 1$, every clause has $1, 2,$ or $3$ literals), pad any 1-literal clause $(\ell)$ to $(\ell, \ell, \ell)$ and any 2-literal clause $(\ell_1, \ell_2)$ to $(\ell_1, \ell_2, \ell_2)$. For each resulting clause $D_q = (\ell_1 \vee \ell_2 \vee \ell_3)$ ($1 \le q \le m_0$), introduce four fresh Boolean variables $a_q, b_q, c_q, d_q$ and emit three `1-IN-3-SAT` clauses:
  $$(\neg \ell_1,\, a_q,\, b_q), \qquad (b_q,\, \ell_2,\, c_q), \qquad (c_q,\, d_q,\, \neg \ell_3),$$
  simplifying double negations $\neg(\neg x_i)$ to $x_i$.

**Claim 2.1.** For any $(\ell_1, \ell_2, \ell_3) \in \{0, 1\}^3$, there exists $(a, b, c, d) \in \{0, 1\}^4$ such that $(\neg\ell_1) + a + b = b + \ell_2 + c = c + d + (\neg\ell_3) = 1$ if and only if $\ell_1 \vee \ell_2 \vee \ell_3 = 1$.

*Proof.*
- If $(\ell_1, \ell_2, \ell_3) = (0, 0, 0)$: then $\neg\ell_1 = \neg\ell_3 = 1$, forcing $b = 0$ (from the first equation) and $c = 0$ (from the third), so $b + \ell_2 + c = 0 \ne 1$.
- For the seven remaining triples, explicit witnesses $(a, b, c, d)$ are:
  - $(0,0,1) \mapsto (0,0,1,0)$;
  - $(0,1,0) \mapsto (0,0,0,0)$;
  - $(0,1,1) \mapsto (0,0,0,1)$;
  - $(1,0,0) \mapsto (0,1,0,0)$;
  - $(1,0,1) \mapsto (0,1,0,1)$;
  - $(1,1,0) \mapsto (1,0,0,0)$;
  - $(1,1,1) \mapsto (1,0,0,1)$.
Each satisfies all three sums equal to $1$. Since $a_q, b_q, c_q, d_q$ are fresh per clause $D_q$, the resulting `1-IN-3-SAT` formula $\Phi_1$ is satisfiable if and only if $\Phi_0$ is satisfiable. $\square$

*(Preprocessing for simplicity.)* Delete all variables that do not appear in any clause of $\Phi_1$ (preserving satisfiability), reindex the remaining variables as $x_1, \dots, x_n$ ($n \ge 1$), and duplicate every clause of $\Phi_1$ once to form a `1-IN-3-SAT` instance $\Phi$ with variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$ ($m = 6m_0 \ge 6$). Clearly $\Phi$ is satisfiable iff $\Phi_1$ is satisfiable, and every variable $x_i$ has total occurrence count
$$d_i := \bigl|\{(k, j) \in [m] \times \{1, 2, 3\} : \mathrm{var}(\ell_{k,j}) = x_i\}\bigr| \ge 2,$$
with $\sum_{i=1}^n d_i = 3m$. Note that repeated variables within the same clause are allowed without any issue, because colors will be indexed by occurrences $(k, j)$, not by variable names.

---

## Step 3: Polynomial-Time Reduction from Normalized `1-IN-3-SAT` to `PARITY-PATH`

Let $\Phi$ be any `1-IN-3-SAT` instance with variables $x_1, \dots, x_n$ ($n \ge 1$), clauses $C_1, \dots, C_m$ ($m \ge 1$), where every clause $C_k = (\ell_{k,1}, \ell_{k,2}, \ell_{k,3})$ has three literals over $\{x_1, \dots, x_n\}$ and every variable $x_i$ has occurrence set
$$O_i = \{(k, j) \in [m] \times \{1, 2, 3\} : \mathrm{var}(\ell_{k,j}) = x_i\}$$
of size $d_i = |O_i| \ge 2$. Order $O_i = \{(k_{i,1}, j_{i,1}), \dots, (k_{i,d_i}, j_{i,d_i})\}$ lexicographically.

Set $N := n + m \ge 2$. Define the color set $C$ of size $N + 6m = n + 7m$ consisting of pairwise distinct colors:
- **Bridge colors:** $\alpha_1, \dots, \alpha_N$.
- **Occurrence colors:** $t_{k,j}$ and $f_{k,j}$ for every $k \in [m]$ and $j \in \{1, 2, 3\}$.

Construct the edge-colored graph $(G_\Phi, f_\Phi)$ as follows (all vertices introduced below are pairwise distinct, except for the single identification $a_1 := w_N$):

1. **Anchor path $A$:** Introduce vertices $w_0, w_1, \dots, w_N$ and edges
   $$h_r := \{w_{r-1}, w_r\} \quad \text{with color } f_\Phi(h_r) := \alpha_r \qquad (1 \le r \le N).$$
   Set $s := w_0$.

2. **Variable gadgets $V_1, \dots, V_n$:** For each $i \in [n]$, introduce entry vertex $a_i$ (setting $a_1 := w_N$) and exit vertex $b_i$, together with two internally vertex-disjoint paths of length $d_i$ between $a_i$ and $b_i$:
   - **TRUE path $T_i$:** $a_i = x_{i,0} - x_{i,1} - \dots - x_{i,d_i} = b_i$. For $1 \le r \le d_i$, writing $(k, j) = (k_{i,r}, j_{i,r})$, color the edge $\{x_{i,r-1}, x_{i,r}\}$ with
     $$t_{k,j} \text{ if } \ell_{k,j} = x_i, \qquad f_{k,j} \text{ if } \ell_{k,j} = \neg x_i.$$
   - **FALSE path $F_i$:** $a_i = y_{i,0} - y_{i,1} - \dots - y_{i,d_i} = b_i$. For $1 \le r \le d_i$, writing $(k, j) = (k_{i,r}, j_{i,r})$, color the edge $\{y_{i,r-1}, y_{i,r}\}$ with
     $$f_{k,j} \text{ if } \ell_{k,j} = x_i, \qquad t_{k,j} \text{ if } \ell_{k,j} = \neg x_i.$$

3. **Clause gadgets $K_1, \dots, K_m$:** For each $k \in [m]$, introduce entry vertex $u_k$, exit vertex $v_k$, and six internal vertices $p_{k,1}, q_{k,1}, p_{k,2}, q_{k,2}, p_{k,3}, q_{k,3}$, connected by three internally vertex-disjoint paths of length $3$ from $u_k$ to $v_k$:
   - **Branch 1 ($B_{k,1}$):** $u_k \xrightarrow{t_{k,1}} p_{k,1} \xrightarrow{f_{k,2}} q_{k,1} \xrightarrow{f_{k,3}} v_k$.
   - **Branch 2 ($B_{k,2}$):** $u_k \xrightarrow{f_{k,1}} p_{k,2} \xrightarrow{f_{k,3}} q_{k,2} \xrightarrow{t_{k,2}} v_k$.
   - **Branch 3 ($B_{k,3}$):** $u_k \xrightarrow{f_{k,2}} p_{k,3} \xrightarrow{t_{k,3}} q_{k,3} \xrightarrow{f_{k,1}} v_k$.

4. **Bridge edges $h_{N+1}, \dots, h_{2N}$:** Introduce terminal vertex $t$, and add the $N$ edges:
   - for $1 \le r < n$: $h_{N+r} := \{b_r, a_{r+1}\}$, color $\alpha_r$;
   - for $r = n$: $h_{N+n} := \{b_n, u_1\}$, color $\alpha_n$;
   - for $n < r < N$ (write $r = n + k$, $1 \le k < m$): $h_{N+r} := \{v_k, u_{k+1}\}$, color $\alpha_r$;
   - for $r = N$: $h_{2N} := \{v_m, t\}$, color $\alpha_N$.

### Size and Construction Time

Using $\sum_{i=1}^n d_i = 3m$ and $N = n + m$:
- $|V(G_\Phi)| = (N + 1) + \sum_{i=1}^n (2d_i) - 1 + 8m + 1 = N + 14m + 1 = n + 15m + 1$.
- $|E(G_\Phi)| = N + \sum_{i=1}^n (2d_i) + 9m + N = 2N + 15m = 2n + 17m$.
- $|C| = N + 6m = n + 7m$.

Since $n \le n_0 + 4m_0$ and $m = 6m_0$ for an original `3-SAT` instance with $n_0$ variables and $m_0$ clauses, $(G_\Phi, f_\Phi)$ is constructed in linear (hence polynomial) time $O(n_0 + m_0)$.

---

## Step 4: Structural Properties of $(G_\Phi, f_\Phi)$

**Lemma 4.1.** The graph $G_\Phi$ is simple, connected, bipartite, and has maximum degree at most $4$ (equal to $4$ since $m \ge 1$). The coloring $f_\Phi$ is proper, and every color class has size $2$ or $3$.

*Proof.*
- **Simple:** All vertices are distinct except $a_1 = w_N$. Each $T_i$ and $F_i$ has length $d_i \ge 2$ with disjoint internal vertices, so no parallel edges arise between $a_i$ and $b_i$. Each branch $B_{k,j}$ has length $3$ with disjoint internal vertices. Each $h_r$ connects distinct vertices not previously joined. There are no loops.
- **Connected:** Every vertex of $V_i$ connects to $a_i$ and $b_i$, every vertex of $K_k$ connects to $u_k$ and $v_k$, and the edges $h_1, \dots, h_{2N}$ link $w_0, \dots, w_{N-1}, V_1, \dots, V_n, K_1, \dots, K_m, t$ sequentially.
- **Bipartite:** Define $\beta : V(G_\Phi) \to \{0, 1\}$ inductively along the chain: set $\beta(w_r) = r \bmod 2$ ($0 \le r \le N$); inside each $V_i$, set $\beta(x_{i,r}) = \beta(y_{i,r}) = (\beta(a_i) + r) \bmod 2$ for $0 \le r \le d_i$ (consistent at $b_i$ since both paths have length $d_i$); across each bridge $h_{N+r} = \{x, y\}$, set $\beta(y) = (\beta(x) + 1) \bmod 2$; inside each $K_k$, assign parity $\beta(u_k) + 1 \pmod 2$ to $p_{k,1}, p_{k,2}, p_{k,3}$, parity $\beta(u_k) \bmod 2$ to $q_{k,1}, q_{k,2}, q_{k,3}$, and parity $\beta(u_k) + 1 \pmod 2$ to $v_k$. Every edge joins vertices of opposite $\beta$-values.
- **Maximum degree:** $\deg(w_0) = \deg(t) = 1$; $\deg(w_1) = \dots = \deg(w_{N-1}) = 2$; $\deg(a_i) = \deg(b_i) = 3$ for all $i \in [n]$ (note $a_1 = w_N$ has $h_N$, one edge of $T_1$, and one edge of $F_1$); all internal vertices of $V_i$ and $K_k$ have degree $2$; $\deg(u_k) = \deg(v_k) = 4$ (three branch edges plus one bridge edge).
- **Color-class sizes and properness:**
  - Each bridge color $\alpha_r$ ($1 \le r \le N$) appears on exactly two edges: $h_r = \{w_{r-1}, w_r\}$ and $h_{N+r}$. Since $h_{N+r}$ has endpoints in $\{b_1, \dots, b_n, a_2, \dots, a_n, u_1, \dots, u_m, v_1, \dots, v_m, t\}$, which is disjoint from $\{w_0, \dots, w_{N-1}, a_1\}$, the two edges are vertex-disjoint.
  - Each color $t_{k,j}$ appears on exactly two edges: one in $V_i$ (where $x_i = \mathrm{var}(\ell_{k,j})$) and one in $K_k$. Since $V(V_i) \cap V(K_k) = \emptyset$, the two edges are vertex-disjoint.
  - Each color $f_{k,j}$ appears on exactly three edges: one in $V_i$ (where $x_i = \mathrm{var}(\ell_{k,j})$) and two in $K_k$. Since $V(V_i) \cap V(K_k) = \emptyset$, it suffices to check the two edges in $K_k$:
    - $f_{k,1}$: $\{u_k, p_{k,2}\}$ and $\{q_{k,3}, v_k\}$ (disjoint);
    - $f_{k,2}$: $\{p_{k,1}, q_{k,1}\}$ and $\{u_k, p_{k,3}\}$ (disjoint);
    - $f_{k,3}$: $\{q_{k,1}, v_k\}$ and $\{p_{k,2}, q_{k,2}\}$ (disjoint).
  Hence $f_\Phi$ is proper and every color class has size $2$ or $3$. $\square$

---

## Step 5: Correctness

Define the block-index function $\mathrm{idx} : V(G_\Phi) \to \{0, 1, \dots, 2N\}$ by:
- $\mathrm{idx}(w_r) = r$ for $0 \le r \le N - 1$;
- $\mathrm{idx}(v) = N + i - 1$ for every $v \in V(V_i)$ ($1 \le i \le n$; recall $a_1 = w_N \in V(V_1)$ gets index $N$);
- $\mathrm{idx}(v) = N + n + k - 1$ for every $v \in V(K_k)$ ($1 \le k \le m$);
- $\mathrm{idx}(t) = 2N$.

Observe that every edge of $G_\Phi$ either connects two vertices of the same index (edges inside $V_i$ or $K_k$), or is the **unique** edge $h_j$ connecting a vertex of index $j - 1$ to a vertex of index $j$ ($1 \le j \le 2N$).

**Lemma 5.1 (Forcing Lemma).** Every nontrivial parity path $P$ in $(G_\Phi, f_\Phi)$ starts at $s = w_0$ and ends at $t$ (up to reversal), traverses every edge $h_1, \dots, h_{2N}$ once, intersects each $V_i$ in either $T_i$ or $F_i$, and intersects each $K_k$ in one of $B_{k,1}, B_{k,2}, B_{k,3}$.

*Proof.* Let $P$ be any nontrivial simple parity path in $(G_\Phi, f_\Phi)$. Let
$$j_{\min} := \min_{v \in V(P)} \mathrm{idx}(v), \qquad j_{\max} := \max_{v \in V(P)} \mathrm{idx}(v).$$
Since $\mathrm{idx}$ changes by at most $1$ across any edge of $P$, and $h_j$ is the unique edge between $\{v : \mathrm{idx}(v) \le j - 1\}$ and $\{v : \mathrm{idx}(v) \ge j\}$, $P$ contains $h_j$ if and only if $j_{\min} < j \le j_{\max}$. (Moreover, since $h_j$ is a cut-edge and $P$ is a simple path, $P$ crosses $h_j$ at most once.)

For each $r \in \{1, \dots, N\}$, the bridge color $\alpha_r$ appears on **only** the two edges $h_r$ and $h_{N+r}$. Because every color appears an even number of times on $P$, we have
$$j_{\min} < r \le j_{\max} \iff j_{\min} < N + r \le j_{\max} \qquad \text{for all } r \in \{1, \dots, N\}. \tag{$\star$}$$

**Case 1: $j_{\min} = j_{\max}$.** Since $P$ has at least one edge, $j_{\min}$ cannot be $0, 1, \dots, N - 1$, or $2N$ (each of those index classes is a singleton vertex). Thus $P$ lies entirely inside a single variable gadget $V_i$ or a single clause gadget $K_k$.
- *Subcase $P \subseteq V_i$:* The occurrence set $O_i$ consists of distinct pairs $(k, j)$, and the colors $\{t_{k,j}, f_{k,j} : (k,j) \in O_i\}$ are pairwise distinct. Thus every color appears at most once in $V_i$, so no nonempty path in $V_i$ can be a parity path.
- *Subcase $P \subseteq K_k$:* Each of the three colors $t_{k,1}, t_{k,2}, t_{k,3}$ appears exactly once in $K_k$, so $P$ must avoid all three edges colored $t_{k,1}, t_{k,2}, t_{k,3}$. Deleting those three edges from $K_k$ leaves exactly two connected components:
  $$p_{k,1} \xrightarrow{f_{k,2}} q_{k,1} \xrightarrow{f_{k,3}} v_k \xrightarrow{f_{k,1}} q_{k,3} \qquad\text{and}\qquad q_{k,2} \xrightarrow{f_{k,3}} p_{k,2} \xrightarrow{f_{k,1}} u_k \xrightarrow{f_{k,2}} p_{k,3}.$$
  Each component is a 3-edge path whose three edges have distinct colors $\{f_{k,1}, f_{k,2}, f_{k,3}\}$. Thus no nonempty path in $K_k$ can be a parity path.

Hence Case 1 is impossible.

**Case 2: $j_{\min} < j_{\max}$.** Then $P$ contains at least one bridge edge $h_j$ ($1 \le j \le 2N$). By $(\star)$, whether $j \le N$ (set $r = j$) or $j > N$ (set $r = j - N$), there exists $r \in \{1, \dots, N\}$ such that $P$ contains both $h_r$ and $h_{N+r}$. Therefore
$$j_{\min} < r \le N < N + r \le j_{\max}.$$
In particular, $j_{\min} < N \le j_{\max}$, so $P$ contains $h_N$. Applying $(\star)$ with $r = N$ forces $P$ to contain $h_{2N}$, which gives $j_{\max} = 2N$. Now $j_{\min} < N < N + 1 \le 2N = j_{\max}$, so $P$ contains $h_{N+1}$. Applying $(\star)$ with $r = 1$ forces $P$ to contain $h_1$, which gives $j_{\min} = 0$.

Therefore $P$ contains all $2N$ edges $h_1, \dots, h_{2N}$. Since $w_0$ is the unique vertex of index $0$ (degree $1$) and $t$ is the unique vertex of index $2N$ (degree $1$), $P$ (up to reversal) starts at $w_0$, ends at $t$, and — because each $h_j$ is a cut-edge traversed exactly once in increasing index order — visits every index class $j \in \{0, \dots, 2N\}$ in strictly increasing order:
- for each $i \in [n]$, $P \cap V_i$ is a simple $a_i$-$b_i$ path in $V_i$, hence equals either $T_i$ or $F_i$;
- for each $k \in [m]$, $P \cap K_k$ is a simple $u_k$-$v_k$ path in $K_k$, hence equals one of $B_{k,1}, B_{k,2}, B_{k,3}$. $\square$

**Proposition 5.2.** $(G_\Phi, f_\Phi)$ contains a nontrivial parity path if and only if $\Phi$ is satisfiable as a `1-IN-3-SAT` instance.

*Proof.* By Lemma 5.1, every candidate nontrivial parity path $P$ is uniquely determined by:
- a truth assignment $z = (z_1, \dots, z_n) \in \{0, 1\}^n$, where $z_i = 1$ if $P \cap V_i = T_i$ and $z_i = 0$ if $P \cap V_i = F_i$;
- branch choices $(j_1, \dots, j_m) \in \{1, 2, 3\}^m$, where $P \cap K_k = B_{k, j_k}$. Set $y_{k,j} := \mathbf{1}[j_k = j] \in \{0, 1\}$, so $\sum_{j=1}^3 y_{k,j} = 1$ for every $k \in [m]$.

For each occurrence $(k, j) \in [m] \times \{1, 2, 3\}$ with $\mathrm{var}(\ell_{k,j}) = x_i$, let $\sigma_{k,j} \in \{0, 1\}$ denote the truth value of literal $\ell_{k,j}$ under $z$ (so $\sigma_{k,j} = z_i$ if $\ell_{k,j} = x_i$, and $\sigma_{k,j} = 1 - z_i$ if $\ell_{k,j} = \neg x_i$). Let us count how many times each color of $C$ appears along $P$:
1. **Bridge color $\alpha_r$ ($1 \le r \le N$):** appears on $h_r$ and $h_{N+r}$, so count $= 2$ (always even).
2. **Color $t_{k,j}$:** appears in $P \cap V_i$ iff $\sigma_{k,j} = 1$ (check: if $\ell_{k,j} = x_i$, $t_{k,j} \in T_i$ and $z_i = 1$; if $\ell_{k,j} = \neg x_i$, $t_{k,j} \in F_i$ and $z_i = 0$), and appears in $P \cap K_k$ iff $j_k = j$ (i.e., $y_{k,j} = 1$). Hence
   $$\mathrm{count}_P(t_{k,j}) = \sigma_{k,j} + y_{k,j}.$$
3. **Color $f_{k,j}$:** appears in $P \cap V_i$ iff $\sigma_{k,j} = 0$ (count $1 - \sigma_{k,j}$), and appears in the two branches $B_{k,j'}$ with $j' \ne j$ (count $\sum_{j' \ne j} y_{k,j'} = 1 - y_{k,j}$). Hence
   $$\mathrm{count}_P(f_{k,j}) = (1 - \sigma_{k,j}) + (1 - y_{k,j}) = 2 - \sigma_{k,j} - y_{k,j}.$$

Since $\sigma_{k,j}, y_{k,j} \in \{0, 1\}$, both $\sigma_{k,j} + y_{k,j}$ and $2 - \sigma_{k,j} - y_{k,j}$ are even **if and only if** $y_{k,j} = \sigma_{k,j}$.

- **($\Rightarrow$)** If $P$ is a nontrivial parity path, then $y_{k,j} = \sigma_{k,j}$ for all $k \in [m]$ and $j \in \{1, 2, 3\}$. Thus for every $k \in [m]$,
  $$\sigma_{k,1} + \sigma_{k,2} + \sigma_{k,3} = y_{k,1} + y_{k,2} + y_{k,3} = 1,$$
  so $z$ satisfies $\Phi$.
- **($\Leftarrow$)** If $z \in \{0, 1\}^n$ satisfies $\Phi$, then for each $k \in [m]$ there is a unique index $j_k \in \{1, 2, 3\}$ with $\sigma_{k,j_k} = 1$ (and $\sigma_{k,j} = 0$ for $j \ne j_k$). Taking $P$ to be the simple $s$-$t$ path choosing $T_i$ when $z_i = 1$, $F_i$ when $z_i = 0$, and $B_{k,j_k}$ in $K_k$, we get $y_{k,j} = \sigma_{k,j}$ for all $k, j$. Every color count is $0$ or $2$, so $P$ is a nontrivial parity path in $(G_\Phi, f_\Phi)$. $\square$

Combining Step 1, Step 2, Step 3, Lemma 4.1, and Proposition 5.2 establishes that `PARITY-PATH` is NP-complete (and its complement `PARITY-EDGE-COLORING` is coNP-complete), even restricted to finite, simple, connected, bipartite graphs of maximum degree at most $4$ with a proper edge-coloring whose color classes have size at most $3$. $\blacksquare$
