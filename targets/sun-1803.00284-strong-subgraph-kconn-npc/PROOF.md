# Proof: Deciding $\kappa_k(D) \ge \ell$ Is $\mathsf{NP}$-Complete for All Fixed $k \ge 2$ and $\ell \ge 2$

**Target:** `arXiv:1803.00284v1` / *J. Graph Theory* 92(1):5–18, 2019 (`doi:10.1002/jgt.22437`, Conjecture 1 in `Open Problems` and Introduction).

## Main Theorem

**Theorem 1.** *For every pair of fixed integers $k \ge 2$ and $\ell \ge 2$, deciding whether a given simple digraph $D$ satisfies $\kappa_k(D) \ge \ell$ is $\mathsf{NP}$-complete.*

(Recall: for a digraph $D = (V(D), A(D))$ of order $n \ge k$ and a $k$-subset $S \subseteq V(D)$, strong subgraphs $H_1, \dots, H_p$ containing $S$ are **$S$-internally disjoint** if $V(H_i) \cap V(H_j) = S$ and $A(H_i) \cap A(H_j) = \emptyset$ for all $1 \le i < j \le p$; $\kappa_S(D)$ is the maximum such $p$, and $\kappa_k(D) = \min\{\kappa_S(D) : S \subseteq V(D),\, |S| = k\}$.)

---

## 1. Membership in $\mathsf{NP}$

Since $k$ and $\ell$ are fixed constants, a digraph $D$ of order $n$ contains $\binom{n}{k} = O(n^k)$ subsets $S \subseteq V(D)$ of size $k$ (polynomial in $n$). A certificate consists, for every $k$-subset $S \subseteq V(D)$, of $\ell$ subdigraphs $H_1^S, \dots, H_\ell^S$ of $D$. Each subdigraph has size $O(|V(D)| + |A(D)|)$, so the total certificate size is $O(n^k \cdot \ell (|V(D)| + |A(D)|)) = \mathrm{poly}(|V(D)| + |A(D)|)$. For each $S$ and each $i, j$, a verifier checks in polynomial time that:
1. $V(H_i^S) \subseteq V(D)$, $A(H_i^S) \subseteq A(D)$, every arc $(u,v) \in A(H_i^S)$ has $u, v \in V(H_i^S)$, and $S \subseteq V(H_i^S)$;
2. $H_i^S$ is strongly connected (e.g., BFS from every vertex of $H_i^S$ reaches all of $V(H_i^S)$);
3. $V(H_i^S) \cap V(H_j^S) = S$ and $A(H_i^S) \cap A(H_j^S) = \emptyset$ for all $1 \le i < j \le \ell$.

Thus the problem belongs to $\mathsf{NP}$.

---

## 2. Reduction from `Directed 2-Linkage`

We reduce from **`Directed 2-Linkage`** (proved $\mathsf{NP}$-complete by Fortune, Hopcroft, and Wyllie, *Theoret. Comput. Sci.* 10:111–121, 1980; cited in `1803.00284v1` Theorem `\ref{thm:2complexity}`):
- **Instance:** A simple digraph $D_0$ and four distinct vertices $s_1, t_1, s_2, t_2 \in V(D_0)$.
- **Question:** Do there exist vertex-disjoint directed paths $P_1$ from $s_1$ to $t_1$ and $P_2$ from $s_2$ to $t_2$ in $D_0$?

Fix integers $k \ge 2$ and $\ell \ge 2$. Given $(D_0, s_1, t_1, s_2, t_2)$, let
$$W := \{w_3, \dots, w_\ell\} \quad (|W| = \ell - 2), \qquad Z := \{z_1, \dots, z_m\} \quad \bigl(m := k + 2 + (\ell - 2)^2\bigr),$$
and take two further fresh vertices $x, y$. Construct a **simple** digraph $D'$ with disjoint vertex partition
$$V(D') := V(D_0) \;\sqcup\; Z \;\sqcup\; \{x, y\} \;\sqcup\; W$$
and arc set $A(D')$ obtained as the union (removing duplicates; no self-loops are created) of four families:
1. **(Original arcs)** All arcs of $D_0$.
2. **(Terminal-hub arcs)** For every $v \in (V(D_0) \cup Z)$: the arcs $(v, s_1)$ (if $v \neq s_1$), $(v, s_2)$ (if $v \neq s_2$), $(t_1, v)$ (if $v \neq t_1$), and $(t_2, v)$ (if $v \neq t_2$).
3. **(Highway digons)** For every $w \in W$ and every $v \in V(D') \setminus \{w\}$: both arcs $(w, v)$ and $(v, w)$.
4. **(Gadget arcs on $\{x, y\}$)** The eight arcs
   $$(t_1, x),\; (x, s_1),\; (s_2, x),\; (x, s_2),\; (t_1, y),\; (y, t_1),\; (t_2, y),\; (y, s_2).$$

*(Note: when $\ell = 2$, $W = \emptyset$ and family 3 is empty. Also note $|V(D')| \ge 4 + m + 2 + (\ell - 2) = k + (\ell - 2)^2 + \ell + 6 > \max(k, \ell + 1)$, and since $k, \ell$ are fixed, $|V(D')| = |V(D_0)| + O(1)$, so $D'$ is constructed in polynomial time. Every arc added is distinct from self-loops, and taking the union yields a simple digraph with no parallel arcs.)*

---

## 3. Correctness: $(D_0, s_1, t_1, s_2, t_2)$ is a YES-instance $\iff \kappa_k(D') \ge \ell$

### ($\Leftarrow$) Soundness

Suppose $\kappa_k(D') \ge \ell$. Since $m \ge k - 2$, define the $k$-subset
$$S_0 := \{x, y, z_1, \dots, z_{k-2}\} \subseteq V(D')$$
(so $S_0 = \{x, y\}$ when $k = 2$). Note that $S_0$ is disjoint from $V(D_0) \cup W$.

Since $\kappa_{S_0}(D') \ge \ell$, there exist $\ell$ $S_0$-internally disjoint strong subgraphs $H_1, \dots, H_\ell$ of $D'$ containing $S_0$. Check the exact in- and out-neighborhoods of $x$ and $y$ in $D'$ (families 1 and 2 have no arcs incident to $x$ or $y$):
$$N_{D'}^-(x) = \{t_1, s_2\} \cup W, \qquad N_{D'}^+(x) = \{s_1, s_2\} \cup W,$$
$$N_{D'}^-(y) = \{t_1, t_2\} \cup W, \qquad N_{D'}^+(y) = \{t_1, s_2\} \cup W.$$
Each of these four sets has size exactly $\ell$ and is disjoint from $S_0$. Because every $H_i$ is strongly connected and contains both $x$ and $y$ (with $x \neq y$), every $H_i$ contains at least one vertex from each of $N_{D'}^-(x)$, $N_{D'}^+(x)$, $N_{D'}^-(y)$, and $N_{D'}^+(y)$. Since $V(H_i) \cap V(H_j) = S_0$ for all $i \neq j$ and these neighborhoods are disjoint from $S_0$, each $H_i$ contains **exactly one** vertex from each of the four sets:
1. From $N_{D'}^-(x) = \{t_1, s_2\} \cup W$, relabel $H_1, \dots, H_\ell$ so that $t_1 \in V(H_1)$, $s_2 \in V(H_2)$, and $w_r \in V(H_r)$ for every $r \in \{3, \dots, \ell\}$.
2. From $N_{D'}^+(x) = \{s_1, s_2\} \cup W$, since $s_2 \in V(H_2)$ and $w_r \in V(H_r)$ for all $r \ge 3$, internal disjointness forces $s_1 \in V(H_1)$.
3. From $N_{D'}^-(y) = \{t_1, t_2\} \cup W$, since $t_1 \in V(H_1)$ and $w_r \in V(H_r)$ for all $r \ge 3$, internal disjointness forces $t_2 \in V(H_2)$.

Moreover, by internal disjointness:
- $V(H_1) \cap (\{s_2, t_2\} \cup W) = \emptyset$, and
- $V(H_2) \cap (\{s_1, t_1\} \cup W) = \emptyset$.

Since $H_1$ is strongly connected and contains $s_1, t_1$, let $P_1$ be a shortest directed path from $s_1$ to $t_1$ in $H_1$ (hence simple). Examine the in-neighborhood in $D'$ of every vertex $v \in \{x, y\} \cup Z$:
- $N_{D'}^-(x) = \{t_1, s_2\} \cup W$,
- $N_{D'}^-(y) = \{t_1, t_2\} \cup W$,
- $N_{D'}^-(z) = \{t_1, t_2\} \cup W$ for every $z \in Z$.

In $H_1$, since $V(H_1) \cap (\{s_2, t_2\} \cup W) = \emptyset$, the **unique** in-neighbor of every vertex $v \in \{x, y\} \cup Z$ in $H_1$ is $t_1$. Thus $P_1$ cannot contain any vertex of $\{x, y\} \cup Z$ (its predecessor on $P_1$ would have to be $t_1$, contradicting that $P_1$ is a simple path ending at $t_1$). Since $P_1$ also avoids $\{s_2, t_2\} \cup W$, we have $V(P_1) \subseteq V(D_0) \setminus \{s_2, t_2\}$.

By the exact same argument, let $P_2$ be a shortest directed path from $s_2$ to $t_2$ in $H_2$. Since $V(H_2) \cap (\{s_1, t_1\} \cup W) = \emptyset$:
- the **unique** in-neighbor of every vertex $v \in \{y\} \cup Z$ in $H_2$ is $t_2$, so $P_2$ cannot visit $v$ (its predecessor would be $t_2$, contradicting that $P_2$ is simple and ends at $t_2$);
- the **unique** in-neighbor of $x$ in $H_2$ is $s_2$ and the **unique** out-neighbor of $x$ in $H_2$ is $s_2$, so $P_2$ cannot visit $x$ (its predecessor and successor would both be $s_2$, contradicting simplicity).
Since $P_2$ also avoids $\{s_1, t_1\} \cup W$, we have $V(P_2) \subseteq V(D_0) \setminus \{s_1, t_1\}$.

Next, confirm that all arcs of $P_1$ and $P_2$ lie in $A(D_0)$:
- Every arc of family 3 or 4 has an endpoint in $\{x, y\} \cup W$, which is disjoint from $V(P_1) \cup V(P_2)$.
- Every arc of family 2 enters $\{s_1, s_2\}$ or leaves $\{t_1, t_2\}$. Since $P_1$ is a simple path from $s_1$ to $t_1$ avoiding $\{s_2, t_2\}$, $P_1$ contains no arc entering $s_1$, no arc leaving $t_1$, and no arc incident to $\{s_2, t_2\}$; hence $A(P_1) \subseteq A(D_0)$. Symmetrically, $A(P_2) \subseteq A(D_0)$.

Finally, since $V(H_1) \cap V(H_2) = S_0$ and $S_0 \cap V(D_0) = \emptyset$, we have $V(P_1) \cap V(P_2) = \emptyset$. Therefore $P_1$ and $P_2$ form a valid `Directed 2-Linkage` solution in $D_0$.

---

### ($\Rightarrow$) Completeness

Conversely, suppose $D_0$ contains vertex-disjoint directed paths $P_1$ from $s_1$ to $t_1$ and $P_2$ from $s_2$ to $t_2$. Let $U_1 := V(P_1)$ (containing $s_1, t_1$), $U_2 := V(P_2)$ (containing $s_2, t_2$), and $R := (V(D_0) \cup Z) \setminus (U_1 \cup U_2)$. Then $U_1, U_2, R, \{x\}, \{y\}, W$ partition $V(D')$.

Let $S \subseteq V(D')$ be an **arbitrary** subset of size $|S| = k$. Notice $|Z \setminus S| \ge m - k = 2 + (\ell - 2)^2$. Choose pairwise distinct vertices in $Z \setminus S$:
- two vertices $a_1, a_2 \in Z \setminus S$, and
- for each ordered pair $(r, t)$ with $r, t \in \{3, \dots, \ell\}$, $r \neq t$, a vertex $z_{r,t} \in Z \setminus S$ (at most $(\ell - 2)(\ell - 3) \le (\ell - 2)^2$ vertices).

We construct $\ell$ subdigraphs $H_1, H_2, H_3, \dots, H_\ell$ of $D'$ as follows (each defined by its vertex set and arc set, all arcs present in $A(D')$):

- **Subgraph $H_1$:** Start with the directed cycle $C_1 := P_1 \cup \{(t_1, x), (x, s_1)\}$ (vertex set $U_1 \cup \{x\}$, arcs from families 1 and 4), and include $a_1$ and all of $S$. For each $s \in S$, attach $s$ as follows:
  - if $s \in U_1 \cup \{x\}$: already on $C_1$ (no extra arcs);
  - if $s = y$: add $(t_1, y), (y, t_1)$ (family 4);
  - if $s = t_2$: add $(t_1, t_2), (t_2, a_1), (a_1, s_1)$ (family 2, since $a_1 \in Z$ and $t_1, t_2, s_1$ are distinct);
  - if $s = s_2$: add $(t_1, a_1), (a_1, s_2), (s_2, s_1)$ (family 2);
  - if $s \in (U_2 \setminus \{s_2, t_2\}) \cup R$: add $(t_1, s), (s, s_1)$ (family 2);
  - if $s \in W$: add $(t_1, a_1), (a_1, s), (s, a_1), (a_1, s_1)$ (families 2 and 3).
  *(If $a_1$ was not yet incident to any arc—i.e., $S \cap (\{s_2, t_2\} \cup W) = \emptyset$—omit $a_1$ from $V(H_1)$ so $H_1$ stays strong.)*

- **Subgraph $H_2$:** Symmetrically, start with the directed cycle $C_2 := P_2 \cup \{(t_2, y), (y, s_2)\}$ (vertex set $U_2 \cup \{y\}$, arcs from families 1 and 4), and include all of $S$. For each $s \in S$, attach $s$ as follows:
  - if $s \in U_2 \cup \{y\}$: already on $C_2$ (no extra arcs);
  - if $s = x$: add $(s_2, x), (x, s_2)$ (family 4);
  - if $s = t_1$: add $(t_2, t_1), (t_1, a_2), (a_2, s_2)$ (family 2, adding $a_2$ to $V(H_2)$);
  - if $s = s_1$: add $(t_2, a_2), (a_2, s_1), (s_1, s_2)$ (family 2, adding $a_2$ to $V(H_2)$);
  - if $s \in (U_1 \setminus \{s_1, t_1\}) \cup R$: add $(t_2, s), (s, s_2)$ (family 2);
  - if $s \in W$: add $(t_2, a_2), (a_2, s), (s, a_2), (a_2, s_2)$ (families 2 and 3, adding $a_2$ to $V(H_2)$).

- **Subgraphs $H_r$ for each $r \in \{3, \dots, \ell\}$:**
  - *Case $w_r \notin S$:* Set $V(H_r) := S \cup \{w_r\}$ and $A(H_r) := \{(s, w_r), (w_r, s) : s \in S\}$ (all in family 3).
  - *Case $w_r \in S$:* Set $V(H_r) := S \cup \{z_{r,t} : w_t \in (S \cap W) \setminus \{w_r\}\}$ and
    $$A(H_r) := \bigl\{(s, w_r), (w_r, s) : s \in S \setminus W\bigr\} \;\cup\; \bigl\{(w_r, z_{r,t}), (z_{r,t}, w_r), (z_{r,t}, w_t), (w_t, z_{r,t}) : w_t \in (S \cap W) \setminus \{w_r\}\bigr\}$$
    (all in family 3).

We verify all four conditions for $H_1, \dots, H_\ell$:

1. **Valid subdigraphs containing $S$:** Every listed arc exists in $A(D')$ (note $s_1, t_1, s_2, t_2, a_1, a_2, z_{r,t}$ are distinct and $a_1, a_2, z_{r,t} \in Z \setminus S$, so no self-loop is formed), and $S \subseteq V(H_i)$ for all $i \in \{1, \dots, \ell\}$.
2. **Strong connectivity:**
   - In $H_1$, $C_1$ is a directed cycle containing $s_1$ and $t_1$; every other vertex $v \in V(H_1)$ lies on a directed path from $t_1$ to $s_1$ (specifically: $t_1 \to y \to t_1$; $t_1 \to t_2 \to a_1 \to s_1$; $t_1 \to a_1 \to s_2 \to s_1$; $t_1 \to s \to s_1$; $t_1 \to a_1 \to w \to a_1 \to s_1$). Hence every vertex in $H_1$ can reach $C_1$ and be reached from $C_1$, so $H_1$ is strong.
   - Symmetrically, in $H_2$, $C_2$ is a directed cycle containing $s_2$ and $t_2$, and every other vertex in $V(H_2)$ lies on a directed path from $t_2$ to $s_2$ (or the 2-cycle $s_2 \leftrightarrow x$), so $H_2$ is strong.
   - In $H_r$ ($r \ge 3$), every $s \in S \setminus \{w_r\}$ lies on either a directed 2-cycle $s \leftrightarrow w_r$ or a directed 4-cycle $s \leftrightarrow z_{r,s} \leftrightarrow w_r$ through $w_r$, so $H_r$ is strong.
3. **Internal vertex-disjointness ($V(H_i) \cap V(H_j) = S$ for all $i < j$):**
   The external vertex sets $V(H_i) \setminus S$ satisfy:
   - $V(H_1) \setminus S \subseteq U_1 \cup \{x, a_1\}$,
   - $V(H_2) \setminus S \subseteq U_2 \cup \{y, a_2\}$,
   - $V(H_r) \setminus S \subseteq \{w_r\} \cup \{z_{r,t} : t \neq r\}$ (for $r \ge 3$).
   Because $U_1, U_2, \{x\}, \{y\}, \{w_3\}, \dots, \{w_\ell\}, \{a_1\}, \{a_2\}$, and all $\{z_{r,t}\}$ are pairwise disjoint, $V(H_i) \cap V(H_j) = S$ for all $i < j$.
4. **Arc-disjointness ($A(H_i) \cap A(H_j) = \emptyset$ for all $i < j$):**
   - *Between $H_1$ and $H_2$:* Since $V(H_1) \cap V(H_2) = S$, any common arc must have both endpoints in $S \setminus \{a_1, a_2\}$. Check every arc of $H_1$ avoiding $a_1$:
     - arcs of $P_1 \subseteq U_1 \times U_1$: $H_2$ has no arc with both endpoints in $U_1$;
     - $(t_1, x), (x, s_1)$: $H_2$'s only arcs incident to $x$ are $(s_2, x), (x, s_2)$;
     - $(t_1, y), (y, t_1)$: $H_2$'s only arcs incident to $y$ are $(t_2, y), (y, s_2)$;
     - $(t_1, t_2)$: $H_2$'s only incoming arc to $t_2$ lies in $P_2 \subseteq U_2 \times U_2$ (cannot start at $t_1 \in U_1$);
     - $(s_2, s_1)$: $H_2$'s only outgoing arcs from $s_2$ lie in $P_2$ or $(s_2, x)$ (cannot end at $s_1 \in U_1$);
     - $(t_1, s)$ and $(s, s_1)$ for $s \in (U_2 \setminus \{s_2, t_2\}) \cup R$: in $H_2$, every $s \in U_2 \setminus \{s_2, t_2\}$ has its only incoming/outgoing arcs in $P_2 \subseteq U_2 \times U_2$, and every $s \in R$ has its only arcs $(t_2, s)$ and $(s, s_2)$ (with $t_2 \neq t_1$, $s_2 \neq s_1$);
     - arcs touching $W$: every arc of $H_1$ touching $W$ has its other endpoint equal to $a_1$, and every arc of $H_2$ touching $W$ has its other endpoint equal to $a_2$.
     Thus $A(H_1) \cap A(H_2) = \emptyset$.
   - *Between $H_b$ ($b \in \{1, 2\}$) and $H_r$ ($r \ge 3$):* Every arc of $H_r$ has at least one endpoint in $W$, whereas every arc of $H_b$ touching $W$ has its other endpoint equal to $a_b \notin V(H_r)$. Thus $A(H_b) \cap A(H_r) = \emptyset$.
   - *Between $H_r$ and $H_{r'}$ ($3 \le r < r' \le \ell$):* If $w_r \notin S$, every arc of $H_r$ is incident to $w_r \notin V(H_{r'})$. If $w_{r'} \notin S$, every arc of $H_{r'}$ is incident to $w_{r'} \notin V(H_r)$. If both $w_r, w_{r'} \in S$, every arc of $H_r$ joins $w_r$ to $(S \setminus W) \cup \{z_{r,t}\}$, or joins some $z_{r,t}$ to $w_t$, while every arc of $H_{r'}$ joins $w_{r'}$ to $(S \setminus W) \cup \{z_{r',t'}\}$, or joins some $z_{r',t'}$ to $w_{t'}$. Since $w_r \neq w_{r'}$ and $\{z_{r,t}\} \cap \{z_{r',t'}\} = \emptyset$, no arc belongs to both sets.

Hence $\kappa_S(D') \ge \ell$ for every $k$-subset $S \subseteq V(D')$, so $\kappa_k(D') \ge \ell$. $\square$

---

## 4. Note on Variant Definitions

- **Unordered vs. parallel arcs:** The construction produces a strictly **simple** digraph $D'$ (no self-loops, no parallel arcs). If the problem allows parallel arcs, the same proof still applies verbatim (a simple digraph is a special case).
- **Vertex-disjoint vs. arc-disjoint:** Because our completeness subgraphs are *both* internally vertex-disjoint ($V(H_i) \cap V(H_j) = S$) *and* arc-disjoint ($A(H_i) \cap A(H_j) = \emptyset$), and our soundness proof uses only internal vertex-disjointness, the theorem holds identically even if arc-disjointness were omitted from the definition of $S$-internally disjoint.
