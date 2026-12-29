# NP-Completeness of Path-Preserving Vertex Cut (`arXiv:1206.2111v4`)

## Summary

We settle the complexity of **Path-Preserving Vertex Cut (`PPVC`)**, left open in Menton and Singh (`arXiv:1206.2111v4`, `schulze.tex` lines 2234–2247; IJCAI 2013), by proving it is **$\mathrm{NP}$-complete** via a direct polynomial-time many-one reduction from Karp's `Clique` problem (1972). The constructed digraph $G = (V, E)$ is **simple and oriented** (no self-loops, no parallel edges, and no directed $2$-cycles), and the equivalence holds simultaneously for every deleting limit $k \in \mathbb{N}$ satisfying $2rn - 2r \le k \le |V|$ (in particular, both for the tight budget $k = 2rn - 2r$ and for the vacuous budget $k = |V| - 2$ where any subset of $V \setminus \{s, t\}$ may be deleted). As immediate corollaries, both **Maximum-Inclusion Path-Preserving Vertex Cut** and **Colored Path-Preserving Vertex Cut**, listed as open in Maushagen, Niclaus, Nüsken, Rothe, and Seeger (`arXiv:2405.08956v1`, `ijcai-supplementary.tex` lines 1472–1492 and 1554; IJCAI 2024), are **$\mathrm{NP}$-complete** as well.

---

## Theorem 1 (`PPVC` is $\mathrm{NP}$-complete)

**Statement.** The following decision problem (`PPVC`, `arXiv:1206.2111v4`, `schulze.tex` lines 2234–2241) is $\mathrm{NP}$-complete:

- **Input:** A directed graph $G = (V, E)$, distinct vertices $s, t \in V$, and a deleting limit $k \in \mathbb{N}$.
- **Question:** Is there a subset $V' \subseteq V$ with $|V'| \le k$ such that the induced subgraph $G - V' = G[V \setminus V']$ contains a directed path from $t$ to $s$, and contains no directed path from $s$ to $t$?

Moreover, `PPVC` remains $\mathrm{NP}$-complete when restricted to **simple oriented** digraphs (no self-loops, no parallel edges, and no $2$-cycles $(x, y), (y, x) \in E$), with $k \ge 1$ (valid whether $0 \in \mathbb{N}$ or $\mathbb{N} = \{1, 2, \dots\}$), and even for the vacuous budget $k = |V| - 2$ (or $k = |V|$).

### Proof

#### Step 1: Membership in $\mathrm{NP}$

Given an instance $(G, s, t, k)$, a nondeterministic polynomial-time verifier guesses a vertex subset $V' \subseteq V$ and checks in polynomial time:
1. $|V'| \le k$ and $s, t \notin V'$ (if $s \in V'$ or $t \in V'$, then $G - V'$ contains no path from $t$ to $s$),
2. $s$ is reachable from $t$ in $G[V \setminus V']$ (e.g., via breadth-first search in $O(|V| + |E|)$ time), and
3. $t$ is not reachable from $s$ in $G[V \setminus V']$ (via a second breadth-first search in $O(|V| + |E|)$ time).

Thus $\mathrm{PPVC} \in \mathrm{NP}$.

#### Step 2: Reduction from `Clique`

Recall Karp's $\mathrm{NP}$-complete problem `Clique`: given a simple undirected graph $H_0 = ([n], E_0)$ (with $[n] = \{1, \dots, n\}$ and $n \ge 0$) and an integer $r \ge 0$, does $H_0$ contain a subset $C \subseteq [n]$ of cardinality $|C| = r$ such that $\{i, j\} \in E_0$ for all distinct $i, j \in C$?

We define a polynomial-time many-one reduction $(H_0, r) \mapsto (G, s, t, k)$ as follows.

**Trivial cases.**
- If $r = 0$, or if $r = 1$ and $n = 1$, then $(H_0, r)$ is a yes-instance of `Clique` ($\emptyset$ is a $0$-clique, and $\{1\}$ is a $1$-clique). Output the fixed yes-instance $V = \{s, t, x\}$, $E = \{(t, x), (x, s)\}$, $k = 1$ (valid via $V' = \emptyset$, simple oriented digraph, $k = 1 = |V| - 2$).
- If $r > n$, then $(H_0, r)$ is a no-instance of `Clique`. Output the fixed no-instance $V = \{s, t\}$, $E = \{(s, t)\}$, $k = 1$ (no $t \to s$ path exists for any $V'$, simple oriented digraph, $k = 1$).

**General case ($1 \le r \le n$ and $n \ge 2$).** Construct the directed graph $G = (V, E)$ with vertex set $V$ of size $|V| = 2rn + 5$, partitioned into $2r + 5$ ordered layers $\ell : V \to \{0, 1, \dots, 2r + 4\}$:

| Layer $\ell(v)$ | Vertices | Count |
| --- | --- | --- |
| $0$ | $\{t\}$ | $1$ |
| $1$ | $\{u_{\mathrm{start}}\}$ | $1$ |
| $1 + \alpha$ ($1 \le \alpha \le r$) | $U_\alpha = \{u_{\alpha, 1}, \dots, u_{\alpha, n}\}$ | $rn$ total |
| $r + 2$ | $\{\mathrm{mid}\}$ | $1$ |
| $r + 2 + \beta$ ($1 \le \beta \le r$) | $W_\beta = \{w_{\beta, 1}, \dots, w_{\beta, n}\}$ | $rn$ total |
| $2r + 3$ | $\{w_{\mathrm{end}}\}$ | $1$ |
| $2r + 4$ | $\{s\}$ | $1$ |

The edge set $E = E_{\mathrm{fwd}} \cup E_{\mathrm{back}}$ consists of two disjoint sets:

1. **Forward (chain) edges $E_{\mathrm{fwd}}$:**
   - $(t, u_{\mathrm{start}})$ and $(u_{\mathrm{start}}, u_{1, i})$ for all $i \in [n]$;
   - $(u_{\alpha, i}, u_{\alpha+1, i'})$ for all $1 \le \alpha < r$ and all $1 \le i < i' \le n$;
   - $(u_{r, i}, \mathrm{mid})$ for all $i \in [n]$;
   - $(\mathrm{mid}, w_{1, j})$ for all $j \in [n]$;
   - $(w_{\beta, j}, w_{\beta+1, j'})$ for all $1 \le \beta < r$ and all $1 \le j < j' \le n$;
   - $(w_{r, j}, w_{\mathrm{end}})$ for all $j \in [n]$, and $(w_{\mathrm{end}}, s)$.

2. **Backward (conflict) edges $E_{\mathrm{back}}$:**
   - $(s, w_{\beta, j})$ for all $\beta \in [r]$ and $j \in [n]$;
   - $(u_{\alpha, i}, t)$ for all $\alpha \in [r]$ and $i \in [n]$;
   - $(w_{\beta, j}, u_{\alpha, i})$ for all $\alpha, \beta \in [r]$ and $i, j \in [n]$ such that
     $$\begin{cases} i \ne j & \text{if } \alpha = \beta, \\ i = j \text{ or } \{i, j\} \notin E_0 & \text{if } \alpha \ne \beta. \end{cases}$$

Finally, choose any integer $k$ satisfying $2rn - 2r \le k \le |V|$ (for instance, the tight budget $k = 2rn - 2r$, or the vacuous budget $k = |V| - 2 = 2rn + 3$, or $k = |V| = 2rn + 5$). Since $1 \le r \le n$ and $n \ge 2$, we have $2rn - 2r = 2r(n - 1) \ge 2 \ge 1$.

#### Step 3: Structural properties and polynomial size

- **Simple and oriented.** Every forward edge $(a, b) \in E_{\mathrm{fwd}}$ increases the layer index by exactly $+1$ ($\ell(b) - \ell(a) = +1$). Every backward edge $(a, b) \in E_{\mathrm{back}}$ decreases the layer index by at least $2$:
  - For $(s, w_{\beta, j})$: $\ell(w_{\beta, j}) - \ell(s) = (r + 2 + \beta) - (2r + 4) = \beta - r - 2 \le -2$ (since $\beta \le r$).
  - For $(u_{\alpha, i}, t)$: $\ell(t) - \ell(u_{\alpha, i}) = 0 - (1 + \alpha) = -1 - \alpha \le -2$ (since $\alpha \ge 1$).
  - For $(w_{\beta, j}, u_{\alpha, i})$: $\ell(u_{\alpha, i}) - \ell(w_{\beta, j}) = (1 + \alpha) - (r + 2 + \beta) = \alpha - \beta - r - 1 \le r - 1 - r - 1 = -2$ (since $\alpha \le r$ and $\beta \ge 1$).

  Because no edge has $\ell(b) - \ell(a) = 0$, $G$ has no self-loops. The definition lists each ordered pair at most once, so $G$ has no parallel edges. Because forward edges satisfy $\ell(b) - \ell(a) = +1$ and backward edges satisfy $\ell(b) - \ell(a) \le -2$, no pair $\{a, b\}$ can have both $(a, b)$ and $(b, a)$ in $E$; hence $G$ is an oriented digraph (no $2$-cycles). Also $s \ne t$.

- **Exact size and polynomial-time constructibility.** We have $|V| = 2rn + 5 = O(n^2)$ and
  $$|E| = \bigl(2 + 4n + (r - 1)n(n - 1)\bigr) + \bigl(2rn + rn(n - 1) + r(r - 1)(n^2 - 2|E_0|)\bigr) = O(r^2 n^2) = O(n^4).$$
  The term $r(r - 1)(n^2 - 2|E_0|)$ counts, for each of the $r(r - 1)$ ordered pairs $(\alpha, \beta)$ with $\alpha \ne \beta$, the ordered pairs $(i, j) \in [n]^2$ with $i = j$ ($n$ pairs) or $i \ne j$ and $\{i, j\} \notin E_0$ ($n(n - 1) - 2|E_0|$ pairs), summing to $n^2 - 2|E_0|$. Clearly $(G, s, t, k)$ is constructible in polynomial time in the size of $(H_0, r)$.

#### Step 4: Correctness (for every $k$ with $2rn - 2r \le k \le |V|$)

**(Forward direction: `Clique` $\implies$ `PPVC`.)**
Suppose $H_0$ contains an $r$-clique $C = \{i_1, i_2, \dots, i_r\}$ ordered so that $1 \le i_1 < i_2 < \dots < i_r \le n$. Define the vertex set
$$S := \{t, u_{\mathrm{start}}, u_{1, i_1}, \dots, u_{r, i_r}, \mathrm{mid}, w_{1, i_1}, \dots, w_{r, i_r}, w_{\mathrm{end}}, s\} \subseteq V,$$
and set $V' := V \setminus S$. Then $|S| = 2r + 5$, so
$$|V'| = |V| - |S| = (2rn + 5) - (2r + 5) = 2rn - 2r \le k.$$
In the induced subgraph $G - V' = G[S]$:
1. **Path from $t$ to $s$:** Since $i_1 < i_2 < \dots < i_r$, every consecutive pair in
   $$P = (t, u_{\mathrm{start}}, u_{1, i_1}, \dots, u_{r, i_r}, \mathrm{mid}, w_{1, i_1}, \dots, w_{r, i_r}, w_{\mathrm{end}}, s)$$
   belongs to $E_{\mathrm{fwd}}$, and all vertices of $P$ lie in $S$. Thus $P$ is a directed path from $t$ to $s$ in $G[S]$.
2. **No path from $s$ to $t$:** Define $R := \{s, w_{\mathrm{end}}, w_{1, i_1}, \dots, w_{r, i_r}\} \subsetneq S$. We verify that $R$ is closed under outgoing edges in $G[S]$:
   - Outgoing edges from $s$ in $G$ are $(s, w_{\beta, j})$; those with head in $S$ land in $w_{\beta, i_\beta} \in R$.
   - The unique outgoing edge from $w_{\mathrm{end}}$ in $G$ is $(w_{\mathrm{end}}, s)$, landing in $s \in R$.
   - From $w_{\beta, i_\beta}$ ($1 \le \beta \le r$), the forward outgoing edges in $G$ land in $w_{\beta+1, j'}$ (if $\beta < r$) or $w_{\mathrm{end}}$ (if $\beta = r$); any such vertex belonging to $S$ lies in $R$.
   - From $w_{\beta, i_\beta}$, any backward outgoing edge $(w_{\beta, i_\beta}, u_{\alpha, i}) \in E_{\mathrm{back}}$ landing in $S$ would require $i = i_\alpha$ and $(w_{\beta, i_\beta}, u_{\alpha, i_\alpha}) \in E_{\mathrm{back}}$. If $\alpha = \beta$, this contradicts $i_\alpha = i_\beta$. If $\alpha \ne \beta$, then $i_\alpha \ne i_\beta$ (since $i_1 < \dots < i_r$ are distinct) and $\{i_\alpha, i_\beta\} \in E_0$ (since $C$ is a clique in $H_0$), again contradicting the definition of $E_{\mathrm{back}}$.

   Hence no edge in $G[S]$ leaves $R$. Because $s \in R$ and $t \notin R$, there is no directed path from $s$ to $t$ in $G - V'$.

Thus $(G, s, t, k)$ is a yes-instance of `PPVC`.

**(Converse direction: `PPVC` $\implies$ `Clique`.)**
Suppose $V' \subseteq V$ is a subset (with $|V'| \le k$, though this upper bound is not even needed) such that $G - V'$ contains a directed path from $t$ to $s$ and no directed path from $s$ to $t$. Passing to a minimal walk yields a **simple** directed path $P$ from $t$ to $s$ in $G - V'$, so $V(P) \subseteq V \setminus V'$ and in particular $s, t \in V \setminus V'$.

We claim that $P$ uses only forward edges ($E(P) \subseteq E_{\mathrm{fwd}}$):
- $P$ cannot contain any edge $(s, w_{\beta, j})$, because $P$ is a simple path terminating at $s$, so $s$ has out-degree $0$ in $P$.
- $P$ cannot contain any edge $(u_{\alpha, i}, t)$, because $P$ is a simple path starting at $t$, so $t$ has in-degree $0$ in $P$.
- $P$ cannot contain any edge $(w_{\beta, j}, u_{\alpha, i}) \in E_{\mathrm{back}}$: if it did, then $w_{\beta, j}, u_{\alpha, i} \in V(P) \subseteq V \setminus V'$, and since $s, t \in V \setminus V'$ and $(s, w_{\beta, j}), (u_{\alpha, i}, t) \in E_{\mathrm{back}}$, the $3$-edge path
  $$s \to w_{\beta, j} \to u_{\alpha, i} \to t$$
  would lie entirely in $G - V'$, contradicting the assumption that $G - V'$ contains no path from $s$ to $t$.

Therefore $E(P) \subseteq E_{\mathrm{fwd}}$. Because every edge in $E_{\mathrm{fwd}}$ increases the layer index $\ell$ by exactly $+1$, starting at $\ell(t) = 0$ and ending at $\ell(s) = 2r + 4$, the path $P$ must visit exactly one vertex per layer:
$$P = (t, u_{\mathrm{start}}, u_{1, i_1}, \dots, u_{r, i_r}, \mathrm{mid}, w_{1, j_1}, \dots, w_{r, j_r}, w_{\mathrm{end}}, s),$$
with $1 \le i_1 < i_2 < \dots < i_r \le n$ and $1 \le j_1 < j_2 < \dots < j_r \le n$ (by the strict index monotonicity of edges inside $U_1, \dots, U_r$ and $W_1, \dots, W_r$).

Now consider any pair $\alpha, \beta \in [r]$. All four vertices $s, w_{\beta, j_\beta}, u_{\alpha, i_\alpha}, t$ lie in $V(P) \subseteq V \setminus V'$. Since $(s, w_{\beta, j_\beta}), (u_{\alpha, i_\alpha}, t) \in E$, we must have $(w_{\beta, j_\beta}, u_{\alpha, i_\alpha}) \notin E$ (otherwise $s \to w_{\beta, j_\beta} \to u_{\alpha, i_\alpha} \to t$ would be a directed path from $s$ to $t$ in $G - V'$).
- Setting $\alpha = \beta$ forces $j_\alpha = i_\alpha$ for every $\alpha \in [r]$.
- Setting $\alpha \ne \beta$ then gives $(w_{\beta, i_\beta}, u_{\alpha, i_\alpha}) \notin E$, which by construction of $E_{\mathrm{back}}$ implies $i_\alpha \ne i_\beta$ and $\{i_\alpha, i_\beta\} \in E_0$.

Hence $C := \{i_1, \dots, i_r\}$ is a clique of size $r$ in $H_0$. This proves correctness for every $k$ with $2rn - 2r \le k \le |V|$ (note that the general construction also satisfies the exact equivalence when $r = n = 1$ with $k = 0$). $\square$

---

## Corollary 1 (`Maximum-Inclusion PPVC` and `Colored PPVC` are $\mathrm{NP}$-complete)

Both problems defined in `arXiv:2405.08956v1` (`ijcai-supplementary.tex` lines 1472–1492) are $\mathrm{NP}$-complete, even on simple oriented digraphs:

1. **Maximum-Inclusion Path-Preserving Vertex Cut (`MI-PPVC`).**
   - *Membership in $\mathrm{NP}$:* Guess $V' \subseteq V \setminus \{s, t\}$, verify $|V' \setminus V_l| \le x$ and $|V' \cap V_l| \ge y$ in polynomial time, and verify via two breadth-first searches that $G[V \setminus V']$ has a $t \to s$ path and no $s \to t$ path.
   - *$\mathrm{NP}$-hardness (from `PPVC`):* Given a `PPVC` instance $(G, s, t, k)$ with $G = (V, E)$, form $G^+ = (V \cup \{z\}, E)$ by adding one isolated vertex $z \notin V$, set $V_l := \{z\}$, $x := k$, and $y := 1$. Then $\emptyset \subsetneq V_l \subsetneq V \cup \{z\}$ (satisfying the strict inclusion $V_l \subset V^+$), $G^+$ remains simple and oriented whenever $G$ is, and $x = k, y = 1$ are positive integers whenever $k \ge 1$. Because $z$ has no incident edges, for any $V' \subseteq V$ we have reachability in $G^+ - (V' \cup \{z\})$ identical to reachability in $G - V'$, and $|(V' \cup \{z\}) \setminus V_l| = |V'|$, $|(V' \cup \{z\}) \cap V_l| = 1 \ge 1$. Conversely, if $W \subseteq V \cup \{z\}$ is a yes-certificate for `MI-PPVC`, then $|W \cap \{z\}| \ge 1$ forces $z \in W$, so $V' := W \setminus \{z\} \subseteq V$ satisfies $|V'| = |W \setminus V_l| \le k$ and induces the exact same graph $G - V' = G^+ - W$. Thus $(G, s, t, k) \in \mathrm{PPVC} \iff (G^+, V_l, s, t, x, y) \in \mathrm{MI\text{-}PPVC}$. (Alternatively, setting $V_l = \emptyset$, $x = k$, $y = 0$ on $G$ itself also yields an immediate equivalence.)

2. **Colored Path-Preserving Vertex Cut (`C-PPVC`).**
   - *Membership in $\mathrm{NP}$:* Guess $V' \subseteq V \setminus \{s, t\}$, verify $|V'| \le k$ and $V[\mathrm{col}(v)] \subseteq V'$ for every $v \in V'$ (and automatically $\mathrm{col}(s), \mathrm{col}(t) \notin \{\mathrm{col}(v) : v \in V'\}$ since if e.g. $v \in V'$ had $\mathrm{col}(v) = \mathrm{col}(s)$ then $s \in V[\mathrm{col}(v)] \subseteq V'$), and check reachability via two breadth-first searches.
   - *$\mathrm{NP}$-hardness (from `PPVC`):* Given a `PPVC` instance $(G, s, t, k)$ with $G = (V, E)$, define an injective coloring $\mathrm{col} : V \to \{1, \dots, |V|\}$ assigning each vertex a distinct color. Then for every $V' \subseteq V$, the condition $V[\mathrm{col}(v)] = \{v\} \subseteq V'$ holds automatically for all $v \in V'$, and $s, t \notin V'$ ensures no vertex sharing a color with $s$ or $t$ belongs to $V'$. Thus $(G, s, t, k) \in \mathrm{PPVC} \iff (G, \mathrm{col}, s, t, k) \in \mathrm{C\text{-}PPVC}$. $\square$

---

## Remark (Consistency with `arXiv:2405.08956v1` Theorem `\ref{thm:ccdc-neighbors}`)

Theorem 1 does not contradict the polynomial-time algorithm for nonunique-winner `Schulze-DCDC` in `arXiv:2405.08956v1` (Theorem `\ref{thm:ccdc-neighbors}`): in `Schulze-DCDC`, the chair is free to switch the rival candidate $c$ to another vertex $c^* \in Ind^c_w$ when a cut does not stay inside $N^+(c)$, whereas `PPVC` fixes both terminals $s$ and $t$ and forbids switching $t$ to another vertex. Likewise, Corollary 1 shows that `MI-PPVC` and `C-PPVC` are $\mathrm{NP}$-complete without asserting hardness of the corresponding Schulze control problems (`DCAC+DC`, `DCDCG`, `DCACG`), which only Turing-reduce to these cut problems.
