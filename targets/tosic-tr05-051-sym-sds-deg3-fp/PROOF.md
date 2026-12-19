# `#P`-Completeness of Counting Fixed Points in Symmetric Boolean S(y)DSs of Maximum Degree $\le 3$

**Target:** Predrag T. Tošić, *"On Complexity of Counting Fixed Points in Certain Classes of Graph Automata"*, ECCC TR05-051 (2005), §4.3 (p. 14).

We prove affirmatively that counting the fixed point configurations of symmetric Boolean Sequential and Synchronous Dynamical Systems (SDSs and SyDSs) is `#P`-complete even when the underlying simple graph has maximum degree at most $3$ and the nodes use only **two** symmetric Boolean update rules. In fact, we give two exact, parsimonious polynomial-time reductions from counting independent sets (`#IS`) in 3-regular simple graphs (which is `#P`-complete by Greenhill 2000, `DOI:10.1007/PL00001601`, and even for 3-regular bipartite planar graphs by Xia–Zhao 2006):
- **Theorem 1** yields a **3-regular** simple graph (planar if the input is planar) using only `AND_4` and `EXACTLY-2-of-5`;
- **Theorem 2** yields a **bipartite** simple graph with degrees in $\{2, 3\}$ (planar if the input is planar) using only `AND` (`AND_4`) and `NAND` (`NAND_3`).

*(Note: following TR05-051 Theorem 4.4 and the open problem statement immediately following it on p. 14, this establishes `#P`-completeness of exact counting. No claim is made regarding hardness of approximation.)*

---

## 1. Preliminaries (Matching TR05-051 §2)

A Boolean **Sequential Dynamical System (SDS)** is a triple $S = (G, F, \pi)$ where:
- $G = (V, E)$ is a simple undirected graph (no self-loops, no multi-edges) with vertices indexed $1, \dots, N$ and degrees $d_i = |N_G(i)|$;
- $F = \{f_1, \dots, f_N\}$ assigns each vertex $i$ a Boolean update rule $f_i : \{0, 1\}^{d_i + 1} \to \{0, 1\}$ depending on the state $x_i$ of $i$ and the states of its neighbors $N_G(i)$ (the closed neighborhood $N[i] := \{i\} \cup N_G(i)$);
- $\pi$ is a permutation of $V$ specifying the sequential update order.

A Boolean **Synchronous Dynamical System (SyDS)** is a pair $S = (G, F)$ in which all vertices update simultaneously in parallel. A rule $f_i$ is **symmetric** if $f_i(x|_{N[i]})$ depends only on the closed-neighborhood Hamming weight $s(i; x) := \sum_{z \in N[i]} x_z \in \{0, 1, \dots, d_i + 1\}$.

**Lemma 1 (Update-order invariance of fixed points).** For any graph $G$, any collection of local rules $F$, and any permutation $\pi$ of $V$, a configuration $x \in \{0, 1\}^V$ is a fixed point of the SDS $(G, F, \pi)$ if and only if $x$ is a fixed point of the SyDS $(G, F)$, i.e., if and only if
$$f_i(x|_{N[i]}) = x_i \qquad \text{for every } i \in V.$$

*Proof.* ($\Leftarrow$) If $f_i(x|_{N[i]}) = x_i$ for all $i \in V$, then during a sequential sweep in order $\pi$, the global state remains $x$ before and after every update, so $F_S(x) = x$. ($\Rightarrow$) Conversely, suppose there exists some $i \in V$ with $f_i(x|_{N[i]}) \neq x_i$, and let $i^*$ be the **first** such vertex in the order $\pi$. Every vertex preceding $i^*$ in $\pi$ leaves its state unchanged when updated, so when $i^*$ is updated the current configuration is still $x$. Hence $i^*$ changes from $x_{i^*}$ to $f_{i^*}(x|_{N[i^*]}) \neq x_{i^*}$. Since each vertex is updated exactly once in $\pi$, $(F_S(x))_{i^*} \neq x_{i^*}$, so $x$ is not a fixed point. $\square$

**Membership in `#P`:** Given a configuration $x \in \{0, 1\}^V$ (guessed nondeterministically in $N$ bits), verifying $f_i(x|_{N[i]}) = x_i$ for all $i \in V$ takes polynomial time (in fact $O(|V| + |E|)$ time when $f_i$ are symmetric functions given by lookup tables of size $d_i + 2$). Hence `#FP` lies in `#P` for both SDSs and SyDSs.

**Base `#P`-complete problem:** For a simple graph $G = (V, E)$, an **independent set** is a subset $I \subseteq V$ such that no edge $e \in E$ has both endpoints in $I$. Write $\#\mathrm{IS}(G)$ for the number of independent sets of $G$. By Greenhill (2000, *Comput. Complex.* 9:52–72, `DOI:10.1007/PL00001601`), computing $\#\mathrm{IS}(G)$ is `#P`-complete even when $G$ is restricted to **3-regular** simple graphs. (By Xia–Zhao, *TAMC 2006*, pp. 356–364, together with complementation $\#\mathrm{IS}(G) = \#\mathrm{VC}(G)$, it remains `#P`-complete even for 3-regular bipartite planar graphs.)

---

## 2. Theorem 1: 3-Regular Symmetric Boolean S(y)DSs with Rules `AND_4` and `EXACTLY-2-of-5`

**Theorem 1.** Counting the fixed points of a symmetric Boolean SDS (under any update order $\pi$) or SyDS is `#P`-complete even when:
- the underlying simple graph $G'$ is **3-regular** (every vertex has degree exactly $3$) and **planar** (when restricted to planar inputs), and
- only **two** fixed-arity symmetric Boolean update rules are used: $f_1(s) = \mathbf{1}[s = 4]$ (`AND` on the $4$-element closed neighborhood) and $f_2(s) = \mathbf{1}[s = 2]$ (`EXACTLY-2` on the $4$-element closed neighborhood; note there are $5$ possible Hamming weights $s \in \{0, 1, 2, 3, 4\}$).

*Proof.* Let $G = (V, E)$ be a 3-regular simple graph with $n = |V|$ and $m = |E| = 3n/2$. Construct a graph $G' = (V', E')$ as follows:
- Start with the vertex set $V$.
- For each edge $e = \{u, v\} \in E$ (choose an arbitrary orientation $(u, v)$ of $e$), introduce four fresh gadget vertices $a_e, b_e, x_e, y_e$ and add the seven edges
  $$\{u, a_e\}, \quad \{v, b_e\}, \quad \{a_e, x_e\}, \quad \{a_e, y_e\}, \quad \{b_e, x_e\}, \quad \{b_e, y_e\}, \quad \{x_e, y_e\}.$$
  (Thus $G'$ has $|V'| = n + 4m = 7n$ vertices and $|E'| = 7m = 21n/2$ edges, constructed in linear time.)

**Structure of $G'$:**
- $G'$ is simple (no self-loops, and no parallel edges since each original edge $e$ introduces four fresh vertices).
- Every $v \in V$ is incident to one terminal vertex ($a_e$ or $b_e$) for each of the $3$ edges $e \in E$ incident to $v$, so $d_{G'}(v) = 3$.
- For every $e \in E$: $N_{G'}(a_e) = \{u, x_e, y_e\}$, $N_{G'}(b_e) = \{v, x_e, y_e\}$, $N_{G'}(x_e) = \{a_e, b_e, y_e\}$, $N_{G'}(y_e) = \{a_e, b_e, x_e\}$, so all four gadget vertices have degree $3$.
- If $G$ is planar, replacing each edge curve with the planar diamond graph $K_4 - \{a_e, b_e\}$ preserves planarity.

**Update rules:** Assign $f_1(s) := \mathbf{1}[s = 4]$ to every $v \in V$, and $f_2(s) := \mathbf{1}[s = 2]$ to every gadget vertex $z \in \{a_e, b_e, x_e, y_e\}$ ($e \in E$). Let $\pi$ be any permutation of $V'$, and let $S = (G', F, \pi)$ (or the SyDS $(G', F)$).

**Exact bijection between fixed points and independent sets:** By Lemma 1, a configuration $c \in \{0, 1\}^{V'}$ is a fixed point iff $f_z(s(z; c)) = c_z$ for all $z \in V'$. Write $I(c) := \{v \in V : c_v = 1\}$.

First, fix any $e = (u, v) \in E$ and examine the four gadget constraints together with the implication from $f_1$ on $u$ and $v$:
- At any $w \in V$: if $c_w = 0$, then $s(w; c) \le d_{G'}(w) = 3 < 4$, so $f_1(s(w; c)) = 0 = c_w$ holds **automatically**. If $c_w = 1$, then $f_1(s(w; c)) = 1 \iff s(w; c) = 4 \iff$ all three terminal neighbors of $w$ have state $1$.
- Hence, at edge $e = (u, v)$, the fixed-point condition requires $c_u = 1 \Rightarrow c_{a_e} = 1$ and $c_v = 1 \Rightarrow c_{b_e} = 1$, plus the four $f_2$-equations:
  $$\begin{aligned}
  c_{a_e} &= \mathbf{1}[c_{a_e} + c_u + c_{x_e} + c_{y_e} = 2], &
  c_{b_e} &= \mathbf{1}[c_{b_e} + c_v + c_{x_e} + c_{y_e} = 2], \\
  c_{x_e} &= \mathbf{1}[c_{x_e} + c_{a_e} + c_{b_e} + c_{y_e} = 2], &
  c_{y_e} &= \mathbf{1}[c_{y_e} + c_{a_e} + c_{b_e} + c_{x_e} = 2].
  \end{aligned}$$

We analyze all four values of $(c_u, c_v) \in \{0, 1\}^2$:
1. **$(c_u, c_v) = (0, 0)$:** Write $A := c_{a_e} + c_{b_e} \in \{0, 1, 2\}$ and $X := c_{x_e} + c_{y_e} \in \{0, 1, 2\}$.
   - If $X = 0$: then $c_{a_e} = \mathbf{1}[c_{a_e} = 2] = 0$ and $c_{b_e} = \mathbf{1}[c_{b_e} = 2] = 0$, giving $A = 0$; checking $x_e, y_e$ gives $0 = \mathbf{1}[0 = 2] = 0$. Valid unique solution: $(0, 0, 0, 0)$.
   - If $X = 1$: then $c_{a_e} = \mathbf{1}[c_{a_e} + 1 = 2] = c_{a_e}$ and similarly $c_{b_e}$ is free, while $x_e, y_e$ require $c_{x_e} = \mathbf{1}[A + 1 = 2]$ and $c_{y_e} = \mathbf{1}[A + 1 = 2]$, forcing $c_{x_e} = c_{y_e}$, contradicting $X = c_{x_e} + c_{y_e} = 1$.
   - If $X = 2$ (so $c_{x_e} = c_{y_e} = 1$): then $c_{a_e} = \mathbf{1}[c_{a_e} + 2 = 2] = 1 - c_{a_e}$, which has **no** solution for $c_{a_e} \in \{0, 1\}$.
   Thus $(0, 0)$ admits the **unique** valid assignment $(c_{a_e}, c_{b_e}, c_{x_e}, c_{y_e}) = (0, 0, 0, 0)$.
2. **$(c_u, c_v) = (1, 0)$:** Since $c_u = 1$, $f_1$ at $u$ forces $c_{a_e} = 1$. The $a_e$-equation becomes $1 = \mathbf{1}[2 + c_{x_e} + c_{y_e} = 2]$, which forces $c_{x_e} = c_{y_e} = 0$. Then the $b_e$-equation becomes $c_{b_e} = \mathbf{1}[c_{b_e} = 2] = 0$. Finally, $x_e$ and $y_e$ both have closed-neighborhood sum $0 + 1 + 0 + 0 = 1$, so $f_2(1) = 0 = c_{x_e} = c_{y_e}$. Thus $(1, 0)$ admits the **unique** valid assignment $(c_{a_e}, c_{b_e}, c_{x_e}, c_{y_e}) = (1, 0, 0, 0)$.
3. **$(c_u, c_v) = (0, 1)$:** By symmetry, this admits the **unique** valid assignment $(c_{a_e}, c_{b_e}, c_{x_e}, c_{y_e}) = (0, 1, 0, 0)$.
4. **$(c_u, c_v) = (1, 1)$:** Since $c_u = c_v = 1$, $f_1$ at $u$ and $v$ forces $c_{a_e} = c_{b_e} = 1$. The $a_e$-equation $1 = \mathbf{1}[2 + c_{x_e} + c_{y_e} = 2]$ forces $c_{x_e} = c_{y_e} = 0$. Then at $x_e$, the closed-neighborhood sum is $0 + 1 + 1 + 0 = 2$, so $f_2(2) = 1 \neq 0 = c_{x_e}$, a contradiction. Thus $(1, 1)$ admits **no** valid assignment.

Combining all edges $e \in E$ and all vertices $w \in V$:
- In every fixed point $c$, no edge has $(c_u, c_v) = (1, 1)$, so $I(c)$ is an independent set of $G$, and every gadget vertex is uniquely determined by $c_{a_e} = c_u$, $c_{b_e} = c_v$, $c_{x_e} = c_{y_e} = 0$.
- Conversely, for every independent set $I \subseteq V$, setting $c_v = \mathbf{1}[v \in I]$, $c_{a_e} = c_u$, $c_{b_e} = c_v$, $c_{x_e} = c_{y_e} = 0$ satisfies every $f_2$-equation (by cases 1–3) and every $f_1$-equation (since whenever $c_w = 1$, all three terminal neighbors of $w$ have state $1$).

Therefore $c \mapsto I(c)$ is an exact bijection between fixed points of $S$ and independent sets of $G$, so $\#\mathrm{FP}(S) = \#\mathrm{IS}(G)$. Since $G \mapsto S$ runs in polynomial time, `#FP` is `#P`-complete. $\square$

*(Remark: replacing $f_2(s) = \mathbf{1}[s = 2]$ by $f_2'(s) = \mathbf{1}[s \in \{2, 3\}]$ also works identically — verified in `verify.py` — because $s = 3$ only arises when $c_u = c_v = 1$ or $X = 2$, leaving all four boundary cases identical.)*

---

## 3. Theorem 2: Bipartite Maximum-Degree-3 S(y)DSs with `AND` and `NAND`

**Theorem 2.** Counting the fixed points of a symmetric Boolean SDS (under any update order $\pi$) or SyDS is `#P`-complete even when:
- the underlying simple graph $G'$ is **bipartite** with all vertex degrees in $\{2, 3\}$ (and **planar** when restricted to planar inputs), and
- only the two symmetric Boolean rules `AND` ($f_1(s) = \mathbf{1}[s = d + 1]$; here $d = 3$, i.e. `AND_4`) and `NAND` ($f_2(s) = \mathbf{1}[s < d + 1]$; here $d = 2$, i.e. `NAND_3`) are used.

*Proof.* Let $G = (V, E)$ be a 3-regular simple graph ($n = |V|$, $m = |E| = 3n/2$). Construct $G' = (V \sqcup \{w_e : e \in E\}, E')$ by subdividing every edge $e = \{u, v\} \in E$ with a single fresh degree-$2$ vertex $w_e$ adjacent only to $u$ and $v$. Clearly $G'$ is simple, bipartite, planar whenever $G$ is planar, has $d_{G'}(v) = 3$ for all $v \in V$ and $d_{G'}(w_e) = 2$ for all $e \in E$, and is constructed in linear time. Assign `AND_4` to every $v \in V$ and `NAND_3` to every $w_e$ ($e \in E$).

By Lemma 1, $c \in \{0, 1\}^{V'}$ is a fixed point (for SyDS or SDS under any order $\pi$) iff:
- for every $v \in V$: if $c_v = 0$ then $\mathrm{AND}_4(0, \dots) = 0 = c_v$ holds automatically; if $c_v = 1$ then $c_{w_e} = 1$ for all three edges $e$ incident to $v$;
- for every $e = \{u, v\} \in E$: $c_{w_e} = \mathrm{NAND}_3(c_{w_e}, c_u, c_v) = \mathbf{1}[c_{w_e} + c_u + c_v < 3]$.

Checking all four values of $(c_u, c_v) \in \{0, 1\}^2$ at $e = \{u, v\}$:
1. **$(0, 0)$:** $c_{w_e} = 0$ fails ($0 \neq \mathbf{1}[0 < 3] = 1$); $c_{w_e} = 1$ succeeds ($1 = \mathbf{1}[1 < 3] = 1$). Unique: $c_{w_e} = 1$.
2. **$(1, 0)$:** `AND_4` at $u$ forces $c_{w_e} = 1$, which satisfies $1 = \mathbf{1}[2 < 3] = 1$. Unique: $c_{w_e} = 1$.
3. **$(0, 1)$:** By symmetry, unique: $c_{w_e} = 1$.
4. **$(1, 1)$:** `AND_4` at $u$ forces $c_{w_e} = 1$, which violates `NAND_3` ($1 \neq \mathbf{1}[3 < 3] = 0$). No solution.

Thus the fixed points are precisely the configurations with $I = \{v \in V : c_v = 1\}$ an independent set of $G$ and $c_{w_e} = 1$ for all $e \in E$. Hence $\#\mathrm{FP}(S) = \#\mathrm{IS}(G)$, proving `#P`-completeness. $\square$

*(Remark: replacing `NAND_3` by `EXACTLY-2` ($f_2(s) = \mathbf{1}[s = 2]$) also yields an exact parsimonious bijection with $c_{w_e} = c_u + c_v$.)*

---

## 4. Exact Machine Verification

The zero-float script `verify.py` verifies:
1. Exhaustive gadget truth tables for both Theorem 1 (all $4 \times 16 = 64$ boundary+internal states of the diamond with `AND_4` and `EXACTLY-2-of-5`) and Theorem 2 (all $4 \times 2 = 8$ states of the subdivision node with `AND_4` and `NAND_3`).
2. Full $2^{|V'|}$ brute-force enumeration comparing $\#\mathrm{FP}(S) = \#\mathrm{IS}(G)$ across both SyDS and multiple SDS update permutations $\pi$ (forward, reverse, random): Theorem 2 on $K_4$ ($N'=10$), $K_{3,3}$ ($N'=15$), prism ($N'=15$), $C_5$ ($N'=10$), $P_4$ ($N'=7$); and Theorem 1's diamond gadget on $K_2$ ($N'=6$), $P_3$ ($N'=11$), $K_3$ ($N'=15$).
3. Exact 3-regularity, simplicity, and forward bijection checks for Theorem 1 on 3-regular $K_4$ ($N'=28$), $K_{3,3}$ ($N'=42$), and prism ($N'=42$).

All assertions pass with exit code `0` and output `PASS`.

---

## References

- C. Greenhill, *The complexity of counting colourings and independent sets in sparse graphs and hypergraphs*, Comput. Complex. 9(1):52–72 (2000), `DOI:10.1007/PL00001601`.
- P. T. Tošić, *On Complexity of Counting Fixed Points in Certain Classes of Graph Automata*, ECCC TR05-051 (2005) / *UC 2005*, LNCS 3699.
- M. Xia and W. Zhao, *#3-Regular Bipartite Planar Vertex Cover is #P-Complete*, TAMC 2006, pp. 356–364.
