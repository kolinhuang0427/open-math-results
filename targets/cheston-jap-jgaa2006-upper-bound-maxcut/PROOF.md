# Proof — Simple Maximum Cut on Upper Bound Graphs Is NP-Complete

Source: Grant A. Cheston and Tjoen Seng Jap, *"A Survey of the Algorithmic Properties of Simplicial, Upper Bound and Middle Graphs"*, *Journal of Graph Algorithms and Applications* (JGAA) **10**(2):159–190, 2006 (`doi:10.7155/jgaa.00123`, `Zbl 1161.68648`, Table 1 p. 161 & §4.15 p. 186).

> **Disclaimer:** This proof and its verification script are **not externally peer-reviewed and not formalized in Lean 4**.

---

## Definitions (Cheston & Jap 2006, §2, pp. 160, 162, 164)

Let $G' = (V', E')$ be a finite simple undirected graph. A vertex $u \in V'$ is **simplicial** if its closed neighborhood $N[u]$ induces a complete subgraph (called a **simplex**). A graph is **edge simplicial** if every edge belongs to at least one simplex. By McMorris & Zaslavsky (1982, cited as `[31]`) and Brigham & Dutton (1983, cited as `[11]`), a graph is edge simplicial if and only if it is the **upper bound graph** of some finite poset $(P, \le)$: $V' = P$, and $pq \in E'$ iff $p \ne q$ and there exists $z \in P$ with $p \le z$ and $q \le z$. (Equivalently, it is the *middle graph of a hypergraph*, p. 164.)

Given a simple graph $H = (V_H, E_H)$ and a partition $(A, B)$ of $V_H$, let $\mathrm{cut}_H(A, B) := |\{uv \in E_H : |\{u, v\} \cap A| = 1\}|$ and $\mathrm{maxcut}(H) := \max_{(A, B)} \mathrm{cut}_H(A, B)$. The **Simple Maximum Cut** decision problem asks, given $(H, k)$, whether $\mathrm{maxcut}(H) \ge k$ (NP-complete on general simple graphs; Garey, Johnson & Stockmeyer 1976, cited as `[18]` in the paper).

---

## Theorem (NP-Completeness of Simple Maximum Cut on Upper Bound Graphs)

The Simple Maximum Cut problem restricted to connected **upper bound graphs** (equivalently, edge-simplicial graphs) — and in fact even restricted to connected **split $\cap$ upper bound** graphs — is **NP-complete**.

### Proof

**Membership in NP.** Given $(G', k')$ and a partition $(A, B)$ of $V'$, counting the edges of $G'$ with one endpoint in $A$ and one in $B$ and comparing with $k'$ takes $O(|V'| + |E'|)$ time. *(Deciding membership in the class of upper bound graphs itself also takes polynomial time $O(n + s \cdot e)$ per §3, p. 165.)*

**Polynomial-time reduction from general Simple Maximum Cut.** Let $(G = (V, E), k)$ be an instance of Simple Maximum Cut, where $G$ is a simple graph with $n := |V| \ge 1$ and $m := |E| \ge 0$, and $k \ge 0$ is an integer. Set
$$T := m + 2 \ge 2.$$

Construct a graph $G' = (V', E')$ as follows:
1. For each vertex $v \in V$, create two disjoint sets $X_v^+$ and $X_v^-$ of $T$ fresh vertices each, and designate one vertex $x_v^* \in X_v^+$. Set
   $$K := \bigsqcup_{v \in V} (X_v^+ \sqcup X_v^-), \qquad |K| = 2nT.$$
2. Define the subset $Q \subseteq \binom{K}{2}$ of **uncovered pairs** by
   $$Q := \Big(\bigcup_{v \in V} \big\{\{x, y\} : x \in X_v^+,\; y \in X_v^-\big\}\Big) \cup \big\{\{x_u^*, x_v^*\} : uv \in E\big\}.$$
   Since the sets $X_v^+ \sqcup X_v^-$ are pairwise disjoint and every edge $uv \in E$ has $u \ne v$, these two collections are disjoint, so $|Q| = n T^2 + m$. Let
   $$P_w := \binom{K}{2} \setminus Q, \qquad |P_w| = \binom{2nT}{2} - nT^2 - m.$$
3. Let $V' := K \sqcup \{s\} \sqcup \{w_{\{x, y\}} : \{x, y\} \in P_w\}$, where $s$ and all $w_{\{x, y\}}$ are distinct fresh vertices.
4. Define the edge set $E'$ to consist of:
   - all $\binom{2nT}{2}$ edges making $K$ a clique;
   - the $2nT$ edges $\{s z : z \in K\}$; and
   - for each $\{x, y\} \in P_w$, the two edges $x w_{\{x, y\}}$ and $y w_{\{x, y\}}$.

Set $k' := 2|P_w| + n(T^2 + T) + k$.

**Simplicity, connectedness, splitness, and polynomial size.** Clearly $G'$ has no self-loops or parallel edges, and is connected (every vertex of $K$ is adjacent to $s$, and every $w_{\{x, y\}}$ is adjacent to $x, y \in K$). Moreover, $G'$ is a **split** graph, since $K$ induces a clique and $\{s\} \cup \{w_{\{x, y\}} : \{x, y\} \in P_w\}$ is an independent set (equivalently, $K \cup \{s\}$ is a clique and $\{w_{\{x, y\}} : \{x, y\} \in P_w\}$ is an independent set). We have $|K| = 2n(m + 2)$, $|P_w| \le \binom{2nT}{2} \le 2n^2(m + 2)^2$, $|V'| = |K| + 1 + |P_w| = O(n^2 (m + 1)^2)$, and $|E'| = \binom{|K|}{2} + |K| + 2|P_w| = O(n^2 (m + 1)^2)$, so $(G', k')$ is constructed in polynomial time.

**Claim 1 ($G'$ is an upper bound graph).** Define a relation $\le$ on $V'$ by letting every element of $K$ be minimal, every element of $\{s\} \cup \{w_{\{x, y\}} : \{x, y\} \in P_w\}$ be maximal, and setting $z < s$ for all $z \in K$ and $x < w_{\{x, y\}}$, $y < w_{\{x, y\}}$ for all $\{x, y\} \in P_w$ (plus reflexive pairs $p \le p$). This is a height-$2$ partial order (reflexive, antisymmetric, and vacuously transitive since no chain has length $3$). For any two distinct $p, q \in V'$:
- if $p, q \in K$, they share upper bound $s$, and $pq \in E'$;
- if $p \in K$ and $q = s$, they share upper bound $s$, and $ps \in E'$;
- if $p \in K$ and $q = w_{\{x, y\}}$, the unique upper bound of $q$ is $q$ itself, so they share an upper bound iff $p < w_{\{x, y\}}$, i.e., $p \in \{x, y\}$, iff $p w_{\{x, y\}} \in E'$;
- if $p, q \in \{s\} \cup \{w_{\{x, y\}} : \{x, y\} \in P_w\}$ with $p \ne q$, both are distinct maximal elements and share no upper bound, and $pq \notin E'$.

Hence $G'$ is the upper bound graph of $(V', \le)$. *(Equivalently, $s$ and every $w_{\{x, y\}}$ are simplicial vertices whose simplices $N[s] = K \cup \{s\}$ and $N[w_{\{x, y\}}] = \{x, y, w_{\{x, y\}}\}$ cover every edge of $G'$, confirming directly that $G'$ is edge simplicial.)*

**Claim 2 (Exact cut inequality).** For any integer $T \ge 2$, define
$$f(a, b) := a(T - b) + b(T - a) + a + b = (a + b)(T + 1) - 2ab.$$
Then $f(0, T) = f(T, 0) = T^2 + T$, and for every integer pair $(a, b) \in \{0, 1, \dots, T\}^2 \setminus \{(0, T), (T, 0)\}$,
$$f(a, b) \le T^2 + 1 = (T^2 + T) - (T - 1).$$

*Proof of Claim 2.* Direct substitution gives $f(0, T) = f(T, 0) = T(T + 1) = T^2 + T$. For $(a, b) \in \{0, \dots, T\}^2 \setminus \{(0, T), (T, 0)\}$:
- If $a = 0$, then $b \le T - 1$, so $f(0, b) = b(T + 1) \le (T - 1)(T + 1) = T^2 - 1 \le T^2 + 1$.
- If $b = 0$, symmetrically $f(a, 0) \le T^2 - 1 \le T^2 + 1$.
- If $a = T$, then $b \ge 1$, so $f(T, b) = T(T + 1) - b(T - 1) \le T^2 + T - (T - 1) = T^2 + 1$ (since $T - 1 \ge 1$).
- If $b = T$, symmetrically $f(a, T) \le T^2 + 1$.
- If $1 \le a, b \le T - 1$, then $f(a, b)$ is affine in $a$ for fixed $b$ and affine in $b$ for fixed $a$, so its maximum on the rectangle $[1, T - 1]^2$ is attained at a corner $\{(1, 1), (1, T - 1), (T - 1, 1), (T - 1, T - 1)\}$:
  - $f(1, 1) = 2(T + 1) - 2 = 2T \le T^2 + 1$ (since $(T - 1)^2 \ge 0$);
  - $f(1, T - 1) = f(T - 1, 1) = T(T + 1) - 2(T - 1) = T^2 - T + 2 \le T^2 + 1$ (since $T \ge 1$);
  - $f(T - 1, T - 1) = (2T - 2)(T + 1) - 2(T - 1)^2 = 4T - 4 \le T^2 + 1$ (since $T^2 - 4T + 5 = (T - 2)^2 + 1 > 0$). $\square$

**Claim 3 ($\mathrm{maxcut}(G') = 2|P_w| + n(T^2 + T) + \mathrm{maxcut}(G)$).**
Partition $E'$ into three pairwise disjoint edge collections:
- **Type 1:** for each $\{x, y\} \in P_w$, the triangle $T_{xy} = \{xy,\; x w_{\{x, y\}},\; y w_{\{x, y\}}\}$.
- **Type 2:** for each $v \in V$, the edge set $S_v = \{xy : x \in X_v^+, y \in X_v^-\} \cup \{s z : z \in X_v^+ \cup X_v^-\}$.
- **Type 3:** the edge set $E^* = \{x_u^* x_v^* : uv \in E\}$.

These three collections partition $E'$ disjointly and exhaustively: inside $K$, pairs split into $P_w$ (Type 1), $\bigsqcup_v (X_v^+ \times X_v^-)$ (Type 2), and $E^*$ (Type 3, disjoint from $\bigsqcup_v (X_v^+ \times X_v^-)$ because $u \ne v$ for every $uv \in E$); edges incident to $s$ lie exclusively in Type 2; and edges incident to $w_{\{x, y\}}$ lie exclusively in Type 1.

- *($\ge$)* Let $(A_0, B_0)$ be a maximum cut of $G$. Define a partition $(A, B)$ of $V'$ by placing $s \in B$; for each $v \in A_0$, placing $X_v^+ \subseteq A$ and $X_v^- \subseteq B$; for each $v \in B_0$, placing $X_v^+ \subseteq B$ and $X_v^- \subseteq A$; and for each $\{x, y\} \in P_w$, placing $w_{\{x, y\}}$ on the side opposite to $x$ if $x, y$ lie on the same side (and arbitrarily if $x, y$ lie on opposite sides). Then:
  - each triangle $T_{xy}$ contributes exactly $2$ cut edges (if $x, y$ share a side, $x w_{\{x, y\}}$ and $y w_{\{x, y\}}$ are both cut; if $x, y$ are on opposite sides, $xy$ and exactly one of $x w_{\{x, y\}}, y w_{\{x, y\}}$ are cut), totaling $2|P_w|$;
  - each $S_v$ has $(|X_v^+ \cap A|, |X_v^- \cap A|) \in \{(T, 0), (0, T)\}$, contributing $f(T, 0) = f(0, T) = T^2 + T$, totaling $n(T^2 + T)$;
  - $E^*$ contributes $\mathrm{cut}_G(A_0, B_0) = \mathrm{maxcut}(G)$ (as $x_v^* \in A \iff v \in A_0$).
  Hence $\mathrm{maxcut}(G') \ge 2|P_w| + n(T^2 + T) + \mathrm{maxcut}(G)$.

- *($\le$)* Let $(A, B)$ be any partition of $V'$. By swapping $A$ and $B$ if necessary, assume $s \in B$. For each $v \in V$, set $a_v := |X_v^+ \cap A|$ and $b_v := |X_v^- \cap A|$.
  - Each triangle $T_{xy}$ is an odd cycle of length $3$, so at most $2$ of its edges cross $(A, B)$; thus Type 1 contributes at most $2|P_w|$.
  - Each $S_v$ contributes exactly $a_v(T - b_v) + b_v(T - a_v) + a_v + b_v = f(a_v, b_v)$ cut edges (since $s \in B$).
  - Type 3 contributes at most $|E^*| = m$ cut edges.

  Consider two cases:
  - *Case 1:* $(a_v, b_v) \in \{(0, T), (T, 0)\}$ for every $v \in V$. Then Type 2 contributes exactly $n(T^2 + T)$, and setting $A_0 := \{v \in V : X_v^+ \subseteq A\}$ gives $x_v^* \in A \iff v \in A_0$, so Type 3 contributes $\mathrm{cut}_G(A_0, V \setminus A_0) \le \mathrm{maxcut}(G)$. Thus $\mathrm{cut}_{G'}(A, B) \le 2|P_w| + n(T^2 + T) + \mathrm{maxcut}(G)$.
  - *Case 2:* $(a_v, b_v) \notin \{(0, T), (T, 0)\}$ for at least one $v \in V$. By Claim 2 and $T = m + 2$, Type 2 contributes at most $n(T^2 + T) - (T - 1) = n(T^2 + T) - (m + 1)$. Hence
    $$\mathrm{cut}_{G'}(A, B) \le 2|P_w| + n(T^2 + T) - (m + 1) + m = 2|P_w| + n(T^2 + T) - 1 < 2|P_w| + n(T^2 + T) + \mathrm{maxcut}(G).$$

Therefore $\mathrm{maxcut}(G') = 2|P_w| + n(T^2 + T) + \mathrm{maxcut}(G)$, so $\mathrm{maxcut}(G) \ge k \iff \mathrm{maxcut}(G') \ge k'$. This settles the `upper bound` entry of Table 1 (p. 161) and the first open problem in §4.15 (p. 186), and strengthens the split-graph NP-completeness result of Bodlaender & Jansen (2000, cited as `[5]`) to **split $\cap$ upper bound** graphs. $\square$

---

## Scope Notes

- The complexity of Simple Maximum Cut on **representative graphs of hereditary hypergraphs** (the second open problem in §4.15, p. 186, and Table 1, p. 161 — a strict subclass of upper bound graphs) is not resolved here and remains open. In any simple hereditary hypergraph representation of $G'$, each vertex $z \in K$ would correspond to the set $S_z$ of its simplicial neighbors ($s$ together with the vertices $w_{\{x, y\}}$ incident to $z$), so downward closure would require every nonempty proper subset (such as $\{s, w_{\{x, y\}}\}$) to appear as a vertex of $G'$; however, $G'$ contains no vertex adjacent solely to $s$ and a single $w_{\{x, y\}}$ (and contains twin vertices in $X_v^+ \setminus \{x_v^*\}$ and $X_v^-$).
- Because of the additive $2|P_w| = O(n^2 m^2)$ term, this reduction proves NP-completeness rather than APX-hardness.

---

## Automated Verification (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/cheston-jap-jgaa2006-upper-bound-maxcut/verify.py` (exit `0`, runtime `0.050s`, pure arbitrary-precision integers).

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
CHESTON06_VERIFY_OK claim2_T=2..20 K1=0->10 K2=1->119 P3=2->514 C3=2->806 P4=3->1477 C4=4->2132 K13=3->1477 K4=4->3800 K2+K1=1->287 ALL_CHECKS_PASSED
```
