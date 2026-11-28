# Settlement: `NP`-Completeness of the Strong Monophonic Interval Number (`arXiv:2611.14191v1`, §6 & §7)

**Theorem.** *For every fixed integer $k \ge 2$, deciding whether $\oinsm(D) \le k$ is `NP`-complete, even when restricted to connected bipartite oriented graphs $D$ (and hence also `NP`-complete in oriented graphs and general directed graphs, while computing $\oinsm(D)$ is `NP`-hard). For $k = 1$, $\oinsm(D) \le 1$ holds if and only if $|V(D)| \le 1$.*

This settles the open problem stated in Section 6 (`mono-dir-conv-v4.tex` line 911) and Section 7 (*Further research*, line 1019) of Araújo, Maia, Marcilon, Nisse, and Sampaio (`arXiv:2611.14191v1`).

---

## 1. Definitions and Membership in `NP`

Following Section 1 (`mono-dir-conv-v4.tex` lines 265–276) of `arXiv:2611.14191v1`, in a directed graph $D = (V, A)$:
- A simple directed path $P = (v_1, \dots, v_\ell)$ ($\ell \ge 1$, with $(v_i, v_{i+1}) \in A$ for all $1 \le i < \ell$) is **minimal** if there is no forward chord $(v_i, v_j) \in A$ with $i < j - 1$, and is **induced** if there is neither a forward chord $(v_i, v_j) \in A$ nor a backward chord $(v_j, v_i) \in A$ for any $1 \le i < j - 1 < \ell$ (equivalently, $P$ is induced in the underlying simple undirected graph, matching `arXiv:2611.14191v1` `L271`; in oriented graphs—which contain no opposite arcs $(v_{i+1}, v_i)$—this is equivalent to $D[V(P)]$ containing no arcs other than $(v_i, v_{i+1})$ for $1 \le i < \ell$).
- The **strong monophonic interval** $\oifsm(S)$ of $S \subseteq V(D)$ consists of $S$ together with every vertex lying on at least one induced directed path between two vertices of $S$.
- A set $S \subseteq V(D)$ is a **strong monophonic interval set** if $\oifsm(S) = V(D)$, and the **strong monophonic interval number** $\oinsm(D)$ is the minimum cardinality of such a set.

### Lemma 1 (Membership in `NP`)
*Given any directed graph $D = (V, A)$ and integer $k \ge 1$ (whether $k$ is fixed or part of the input), deciding $\oinsm(D) \le k$ lies in `NP`.*

*Proof.* Although deciding whether a set $S$ is convex in the strong monophonic convexity is `coNP`-complete (Theorem 2 / `thm:sm-conp`, `L305`), verifying an interval set only requires checking explicit witnessing paths. A polynomial certificate for a `yes`-instance consists of a subset $S \subseteq V$ with $|S| \le k$ together with, for every vertex $w \in V \setminus S$, a sequence $P_w = (v_1, \dots, v_\ell)$ of distinct vertices in $V$ ($\ell \le |V|$) such that $v_1, v_\ell \in S$, $w \in \{v_2, \dots, v_{\ell-1}\}$, $(v_i, v_{i+1}) \in A$ for every $1 \le i < \ell$, and neither $(v_i, v_j) \in A$ nor $(v_j, v_i) \in A$ for any $1 \le i < j - 1 < \ell$ (so $P_w$ is induced in the underlying undirected graph, matching `arXiv:2611.14191v1` `L271`). Checking all $|V \setminus S| \le |V|$ paths takes $O(|V|^3)$ time. (For $k = 1$, no simple path has two distinct endpoints in $S$, so $\oinsm(D) \le 1 \iff |V(D)| \le 1$.) $\square$

---

## 2. `NP`-Completeness for $k = 2$ on Connected Bipartite Oriented Graphs

We prove that the reduction of Theorem 18 (`thm:inm-bip`, `mono-dir-conv-v4.tex` lines 913–1010) from `2-LINKAGE` works verbatim for the strong monophonic convexity $\oinsm(D) \le 2$, because every witnessing minimal directed path constructed in Theorem 18 is in fact **induced** (has no backward chords either).

### Construction (Theorem 18 of `arXiv:2611.14191v1`)
Let $(D', s_1, t_1, s_2, t_2)$ be an instance of `2-LINKAGE` (with distinct terminals $s_1, t_1, s_2, t_2 \in V(D')$, `NP`-complete by Fortune–Hopcroft–Wyllie 1980). Removing any self-loops $(u, u)$ from $D'$ in linear time does not affect simple paths; if $D'$ has no remaining arcs, the `2-LINKAGE` answer is trivially `no`, and we output the fixed $3$-vertex connected bipartite oriented graph $K_{1,2}$ with arcs $(z_0, z_1), (z_0, z_2)$ (where $z_1, z_2$ are sinks and $z_0$ is a source, so $\oinsm = 3 > 2$). Otherwise $D'$ has at least one non-loop arc.

1. Form $D'_1$ from $D'$ by adding a new vertex $c$ and arcs $(t_1, c), (c, s_2)$.
2. Form $D'_2$ from $D'_1$ by subdividing every arc $(u, v) \in A(D'_1)$ once via a new vertex $w_{uv}$ and arcs $(u, w_{uv}), (w_{uv}, v)$. Let $A := V(D'_1)$, $B := \{w_{uv} : (u, v) \in A(D'_1)\}$, $p := w_{t_1 c}$, $q := w_{c s_2}$, $A' := A \setminus \{c\}$, and $B' := B \setminus \{p, q\}$ ($B' \neq \emptyset$). Because $D'_1$ has no self-loops and every arc of $D'_1$ is subdivided by a distinct vertex $w_{uv}$, $D'_2$ is a bipartite oriented graph with parts $A$ and $B$ (even if $D'$ contained opposite arcs $(u, v), (v, u)$, their subdivision vertices $w_{uv} \neq w_{vu}$ prevent any symmetric $2$-cycle in $D'_2$).
3. Form $D$ from $D'_2$ by adding ten vertices $\{x, y, x_A, y_A, x_B, y_B, x'_B, y'_B, x''_B, y''_B\}$ and the arcs:
   - $(x, x_B), (x, x'_B), (x, x''_B), (x''_B, x_A), (x'_B, s_1), (t_2, y'_B), (y_A, y''_B), (y_B, y), (y'_B, y), (y''_B, y)$;
   - $(x_B, v)$ and $(v, y_B)$ for every $v \in A'$;
   - $(x_A, w)$ and $(w, y_A)$ for every $w \in B'$.

As noted in Theorem 18 (`L986`), $D$ is a bipartite oriented graph with bipartition $(A \cup \{x, y, x_A, y_A\}) \sqcup (B \cup \{x_B, y_B, x'_B, y'_B, x''_B, y''_B\})$ (noting every arc between $D'_2$ and the $10$ new vertices goes out of $\{x'_B, x_B, x_A\}$ or into $\{y'_B, y_B, y_A\}$, so no $2$-cycle exists). Moreover, $D$ is weakly connected: every $v \in A'$ lies on $(x, x_B, v, y_B, y)$, every $w \in B'$ lies on $(x, x''_B, x_A, w, y_A, y''_B, y)$ (with $B' \neq \emptyset$), the paths $(x, x'_B, s_1)$ and $(t_2, y'_B, y)$ connect $x'_B, y'_B$ to $x, y$, and the path $(t_1, p, c, q, s_2)$ directly connects $p, c, q$ to $t_1, s_2 \in A'$. Furthermore, $x$ is the unique source (in-degree $0$) and $y$ is the unique sink (out-degree $0$) of $D$.

### Lemma 2 (Induced Paths in $D'_2$)
*Every simple directed path $Q = (v_1, \dots, v_\ell)$ in $D'_2$ with endpoints $v_1, v_\ell \in A$ is an induced directed path in $D'_2$.*

*Proof.* Because $D'_2$ is bipartite between $A$ and $B$, every arc of $D'_2$ joins a vertex of $A$ to a vertex of $B$. Since $v_1, v_\ell \in A$, every vertex of $B$ appearing in $Q$ is an internal vertex $v_r$ ($2 \le r \le \ell - 1$). By construction of $D'_2$, each subdivision vertex $v_r \in B$ has **unique** in-neighbor $v_{r-1}$ and **unique** out-neighbor $v_{r+1}$ in $D'_2$, and both incident arcs $(v_{r-1}, v_r)$ and $(v_r, v_{r+1})$ already belong to $Q$. Since $V(Q) \cap A$ is an independent set in $D'_2$, there is no arc in either direction between $v_i$ and $v_j$ for any $1 \le i < j - 1 < \ell$. Thus $Q$ is induced. $\square$

### Theorem 3 (`NP`-completeness for $k = 2$)
*Deciding $\oinsm(D) \le 2$ is `NP`-complete on connected bipartite oriented graphs.*

*Proof.* Membership in `NP` holds by Lemma 1. We show $(D', s_1, t_1, s_2, t_2)$ is a `yes`-instance of `2-LINKAGE` if and only if $\oinsm(D) \le 2$.

- **($\Rightarrow$)** Suppose $(D', s_1, t_1, s_2, t_2)$ is a `yes`-instance of `2-LINKAGE`. As shown in Theorem 18 (`L977`), subdividing two vertex-disjoint directed paths from $s_1$ to $t_1$ and $s_2$ to $t_2$ in $D'$ and joining them via $(t_1, p, c, q, s_2)$ gives a simple directed path $Q$ in $D'_2$ from $s_1 \in A$ to $t_2 \in A$ passing through $p, c, q$. Let $S := \{x, y\}$. We verify that all four path families covering $V(D) \setminus \{x, y\}$ are **induced** directed paths in $D$:
  1. For each $v \in A'$: $P_v := (x, x_B, v, y_B, y)$ has induced subgraph arcs only along the path: $x$ only has arcs to $\{x_B, x'_B, x''_B\}$, $x_B$ only connects to $\{x\} \cup A'$, $v \in A'$ has no arcs to $x$ or $y$, and $y_B$ only connects to $A' \cup \{y\}$.
  2. For each $w \in B'$: $P_w := (x, x''_B, x_A, w, y_A, y''_B, y)$ has no chords: among these seven vertices, $w \in B'$ has its unique in-neighbor and out-neighbor in $A$ (neither in $\{x, x''_B, x_A, y_A, y''_B, y\}$), and the remaining arcs in $D[\{x, x''_B, x_A, y_A, y''_B, y\}]$ are strictly $(x, x''_B), (x''_B, x_A), (y_A, y''_B), (y''_B, y)$.
  3. The paths $(x, x'_B, s_1, y_B, y)$ and $(x, x_B, t_2, y'_B, y)$ are similarly induced, as $x'_B$ is adjacent only to $x, s_1$ and $y'_B$ is adjacent only to $t_2, y$ (and $s_1, t_2 \in A'$).
  4. Let $P := (x, x'_B) \, Q \, (y'_B, y)$, which covers $p, c, q$ (and $x'_B, y'_B$). By Lemma 2, $Q$ is induced in $D'_2$ (hence in $D$). Moreover, $x$ is adjacent only to $x_B, x'_B, x''_B$; $x'_B$ is adjacent only to $x$ and $s_1$; $y'_B$ is adjacent only to $t_2$ and $y$; and $y$ is adjacent only to $y_B, y'_B, y''_B$. Hence $P$ has no forward or backward chords, so $P$ is an induced directed path from $x$ to $y$.
  Thus $\oifsm(\{x, y\}) = V(D)$ and $\oinsm(D) \le 2$.

- **($\Leftarrow$)** Suppose $\oinsm(D) \le 2$, witnessed by a set $S \subseteq V(D)$ with $|S| \le 2$ and $\oifsm(S) = V(D)$. Since $x$ has in-degree $0$ and $y$ has out-degree $0$, neither $x$ nor $y$ can appear as an internal vertex of any directed path, so $\{x, y\} \subseteq S$, forcing $S = \{x, y\}$. Because every induced directed path is a minimal directed path, $\oifsm(\{x, y\}) \subseteq \oifm(\{x, y\})$, so $\oifm(\{x, y\}) = V(D)$ and thus $\oinm(D) \le 2$. By the converse direction of Theorem 18 (`L995–1009`), $(D', s_1, t_1, s_2, t_2)$ is a `yes`-instance of `2-LINKAGE`. $\square$

---

## 3. Extension to Every Fixed $k \ge 2$ and `NP`-Hardness of Computing $\oinsm(D)$

### Corollary 4
*For every fixed integer $k \ge 2$, deciding whether $\oinsm(D) \le k$ is `NP`-complete on connected bipartite oriented graphs. Consequently, computing $\oinsm(D)$ is `NP`-hard on connected bipartite oriented graphs (and hence on oriented graphs and general directed graphs).*

*Proof.* Membership in `NP` holds by Lemma 1. For hardness when $k \ge 3$, given a `2-LINKAGE` instance $(D', s_1, t_1, s_2, t_2)$, first delete any self-loops in linear time:
- If $D'$ has no remaining (non-loop) arcs, the `2-LINKAGE` instance is trivially a `no`-instance, so we output the fixed connected bipartite oriented graph $K_{1,k}$ with vertex parts $\{z_0\}$ and $\{z_1, \dots, z_k\}$ and arcs $(z_0, z_1), \dots, (z_0, z_k)$ (a unique source $z_0$ and $k$ sinks $z_1, \dots, z_k$, giving $\oinsm(K_{1,k}) = k + 1 > k$).
- Otherwise, $D'$ has at least one non-loop arc, so the Theorem 3 construction outputs a connected bipartite oriented graph $D$ with unique source $x \in A_{\mathrm{all}}$ and unique sink $y \in A_{\mathrm{all}}$. Adjoin $k - 1$ new vertices $u_1, \dots, u_{k-1}$ to the opposite part $B_{\mathrm{all}}$ from $x \in A_{\mathrm{all}}$, and add the arcs $(u_i, x)$ for $1 \le i \le k - 1$, yielding a connected bipartite oriented graph $D^{(k)}$.

Each $u_i$ ($1 \le i \le k - 1$) has in-degree $0$ and $y$ has out-degree $0$, so every strong monophonic interval set $S'$ of $D^{(k)}$ must contain $S_0 := \{u_1, \dots, u_{k-1}, y\}$ of size $k$. Thus $\oinsm(D^{(k)}) \le k$ if and only if $\oifsm^{D^{(k)}}(S_0) = V(D^{(k)})$.
- Since every $u_i$ has $x$ as its sole out-neighbor and no in-neighbors, any directed path between two vertices of $S_0$ must be of the form $(u_i, x)\, \dots\, y$ (starting at some $u_i$ and ending at $y$, as no arc enters $u_j$).
- Moreover, for any directed path $P = (x, \dots, y)$ in $D$, prepending $u_i$ yields an induced directed path $(u_i) P$ in $D^{(k)}$ if and only if $P$ is an induced directed path in $D$ (since $(u_i, x)$ is the unique arc incident to $u_i$ in $D^{(k)}$); note also that $x$ itself is covered by $(u_1)P$ whenever $\oifsm^D(\{x, y\}) = V(D)$ (since $V(D) \setminus \{x, y\} \neq \emptyset$ guarantees at least one induced $(x, y)$-path $P$ in $D$).
Hence $\oifsm^{D^{(k)}}(S_0) = V(D^{(k)})$ if and only if $\oifsm^D(\{x, y\}) = V(D)$, i.e., $\oinsm(D) \le 2$. By Theorem 3, deciding $\oinsm(D^{(k)}) \le k$ is `NP`-complete for every fixed $k \ge 2$. $\square$

---

## 4. Computational Verification

The accompanying exact-arithmetic script `verify.py` (zero floating-point operations and zero division operators) independently verifies:
1. Exact brute-force comparison of $\oinm$ and $\oinsm$ on small digraphs, including explicit $5$-vertex oriented and $6$-vertex bipartite oriented digraphs where $\oinm = 2 < 3 = \oinsm$ (confirming backward chords genuinely separate minimal and strong monophonic interval numbers in general).
2. Exact execution of the Theorem 18 + Corollary 4 reduction on multiple `2-LINKAGE` `yes`- and `no`-instances (with cycles, opposite arcs, shared edges, and self-loops), verifying that $D$ and $D^{(k)}$ ($k = 2, 3, 4$) are weakly connected bipartite oriented graphs and checking by exact induced-path enumeration that $\oinsm(D) = 2$ (and $\oinsm(D^{(k)}) = k$) holds if and only if `2-LINKAGE` is a `yes`-instance, including explicit verification that every witnessing path has zero forward and zero backward chords.
