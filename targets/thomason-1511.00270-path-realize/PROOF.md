# $\mathsf{NP}$-Completeness of Graph Realizability from Edge-Sequence Simple Paths (`arXiv:1511.00270v1`, §8.2, L778–L786)

## Problem Statement

Primary source: Klas Markström (ed.), *Problem collection from the IML programme: Graphs, Hypergraphs, and Computing*, `arXiv:1511.00270v1` (`math.CO`, Nov 2015; IML Preprint Series, 2014), `problemcollection.tex`, Section 8 (*Problem session March 19, 2014*), Subsection 8.2 (*Andrew Thomason (by proxy)*), lines 778–786:

> Suppose you are given a set $E$ and a collection of finite sequences of elements of $E$. We now wish to determine if there is a graph such that $E$ is the edges of the graph and the sequences are (nice, simple) paths in the graph.
>
> This can be done, the graph would have at most $2|E|$ vertices so you can search all possibilities. So the question would be whether you can do it efficiently.

Let us call this decision problem **$\mathrm{PATH\text{-}REAL}$**. An instance consists of a finite set $E$ and a finite collection $\mathcal{P}$ of finite sequences of elements of $E$. The instance is a YES-instance iff there exists a finite **simple** graph $G = (V, E)$ (whose edges are pairwise distinct $2$-element subsets $\{u, v\} \subseteq V$, i.e., no self-loops and no parallel edges; without loss of generality $|V| \le 2|E|$ by dropping isolated vertices) such that every sequence $(e_1, \dots, e_k) \in \mathcal{P}$ is a **simple path** in $G$: there exist pairwise distinct vertices $v_0, v_1, \dots, v_k \in V$ such that $e_i = \{v_{i-1}, v_i\}$ for every $i \in \{1, \dots, k\}$.

---

## Theorem 1

$\mathrm{PATH\text{-}REAL}$ is **$\mathsf{NP}$-complete** under logspace (hence polynomial-time) many-one reductions. In particular, unless $\mathsf{P} = \mathsf{NP}$, no polynomial-time algorithm exists. Hardness holds even when every sequence in $\mathcal{P}$ has length **$2$ or $3$**.

*(Attribution: The gadget $(o, m_x, s_{t, i}, w_t)$ below is directly adapted from Manuel Bodirsky and Santiago Guzmán-Pro's $\mathsf{NP}$-completeness proof for the **line-graph sandwich problem**, `arXiv:2510.09128v2`, Theorem `thm:line-simple`, December 2026. That paper studies graph sandwich problems via CSPs and does not mention Thomason's problem or `arXiv:1511.00270v1` or path realizability. Because every forbidden non-edge in their gadget shares a common mandatory neighbor, each non-edge translates directly into a length-$3$ simple path in $\mathrm{PATH\text{-}REAL}$ with zero dummy edges. We include the entire proof self-contained below.)*

---

## Proof

### Membership in $\mathsf{NP}$
Given an instance $(E, \mathcal{P})$, a certificate consists of:
1. a vertex set $V$ with $|V| \le 2|E|$ and an assignment of each $e \in E$ to a $2$-element subset $\{u_e, v_e\} \subseteq V$, and
2. for each sequence $P = (e_1, \dots, e_k) \in \mathcal{P}$, a vertex sequence $(v_0, v_1, \dots, v_k) \in V^{k+1}$.

A deterministic verifier checks in polynomial time that the sets $\{u_e, v_e\}$ are pairwise distinct (so $G = (V, E)$ is a simple graph with edge set $E$, no loops, no parallel edges), and that for every $P = (e_1, \dots, e_k) \in \mathcal{P}$, the vertices $v_0, \dots, v_k$ are pairwise distinct and satisfy $\{v_{i-1}, v_i\} = e_i$ for all $1 \le i \le k$. (Note that the length of every sequence in a YES-instance is trivially bounded by $|E|$.)

### $\mathsf{NP}$-Hardness (Reduction from $\mathrm{Monotone\ NAE\text{-}3\text{-}SAT}$)
We reduce from $\mathrm{Monotone\ NAE\text{-}3\text{-}SAT}$ (equivalently, $2$-colourability of $3$-uniform hypergraphs, which is $\mathsf{NP}$-complete; Lovász 1973, Garey–Johnson `SP4`, Schaefer 1978): given a finite set $U$ of variables and a finite collection $T$ of triples $t = (x_1, x_2, x_3) \in U^3$, decide whether there exists a colouring $h : U \to \{0, 1\}$ such that for every triple $t = (x_1, x_2, x_3) \in T$, the values $h(x_1), h(x_2), h(x_3)$ are **not all equal** (i.e., $\{h(x_1), h(x_2), h(x_3)\} = \{0, 1\}$).

Given $(U, T)$, construct the instance $(E, \mathcal{P})$ of $\mathrm{PATH\text{-}REAL}$ as follows:

- **Edge set $E$:**
  - one anchor element $o$,
  - one marker element $m_x$ for each variable $x \in U$,
  - four elements $s_{t, 1}, s_{t, 2}, s_{t, 3}, w_t$ for each triple $t \in T$.
  Thus $|E| = 1 + |U| + 4|T|$.

- **Path collection $\mathcal{P}$** (all sequences have length $2$ or $3$):
  1. For each $x \in U$: add the length-$2$ sequence $(o, m_x)$.
  2. For each triple $t = (x_1, x_2, x_3) \in T$ and each $i \in \{1, 2, 3\}$:
     - add the length-$3$ sequence $(m_{x_i}, o, s_{t, i})$, and
     - add the length-$3$ sequence $(o, s_{t, i}, w_t)$.
  Thus $|\mathcal{P}| = |U| + 6|T|$, and every sequence consists of distinct elements of $E$ and has length $2$ or $3$.

Clearly $(E, \mathcal{P})$ is constructible from $(U, T)$ in logarithmic space (hence polynomial time).

### Correctness

**($\Rightarrow$) Suppose $h : U \to \{0, 1\}$ satisfies every triple in $T$ (not all equal).**
Define a vertex set
$$V \;:=\; \{a_0, a_1\} \;\sqcup\; \{b_x : x \in U\} \;\sqcup\; \{u_t, v_t : t \in T\}$$
of size $2 + |U| + 2|T|$, and assign each element of $E$ to a $2$-element subset of $V$ as follows:
- $o := \{a_0, a_1\}$;
- for each $x \in U$, $m_x := \{a_{1 - h(x)}, b_x\}$;
- for each triple $t = (x_1, x_2, x_3) \in T$, since $h(x_1), h(x_2), h(x_3) \in \{0, 1\}$ are not all equal, there exist two distinct indices $i, j \in \{1, 2, 3\}$ with $h(x_i) = h(x_j) =: c \in \{0, 1\}$ and a remaining index $k \in \{1, 2, 3\} \setminus \{i, j\}$ with $h(x_k) = 1 - c$. Set
  $$s_{t, i} := \{a_c, u_t\}, \qquad s_{t, j} := \{a_c, v_t\}, \qquad s_{t, k} := \{a_{1 - c}, u_t\}, \qquad w_t := \{u_t, v_t\}.$$

Every assigned edge is a $2$-element subset of $V$ (no loops), and all assigned edges are pairwise distinct (no parallel edges): $o$ is the unique edge contained in $\{a_0, a_1\}$; each $m_x$ is the unique edge containing $b_x$; for each $t$, the four edges $s_{t, i}, s_{t, j}, s_{t, k}, w_t$ are the only edges intersecting $\{u_t, v_t\}$, and the four subsets $\{a_c, u_t\}, \{a_c, v_t\}, \{a_{1-c}, u_t\}, \{u_t, v_t\}$ are pairwise distinct since $a_c, a_{1-c}, u_t, v_t$ are pairwise distinct. Thus $G = (V, E)$ is a simple graph.

We verify that every sequence in $\mathcal{P}$ is a simple path in $G$:
1. For each $x \in U$: $(o, m_x)$ is realized by $(a_{h(x)}, a_{1 - h(x)}, b_x)$ — $3$ pairwise distinct vertices, with $\{a_{h(x)}, a_{1-h(x)}\} = o$ and $\{a_{1-h(x)}, b_x\} = m_x$.
2. For each $t = (x_1, x_2, x_3) \in T$ and $r \in \{1, 2, 3\}$: by construction, $s_{t, r} = \{a_{h(x_r)}, q\}$ for some $q \in \{u_t, v_t\}$, and letting $q'$ be the other element of $\{u_t, v_t\}$, we have $w_t = \{q, q'\}$.
   - $(m_{x_r}, o, s_{t, r})$ is realized by $(b_{x_r}, a_{1 - h(x_r)}, a_{h(x_r)}, q)$ — $4$ pairwise distinct vertices, with consecutive edges $m_{x_r}, o, s_{t, r}$.
   - $(o, s_{t, r}, w_t)$ is realized by $(a_{1 - h(x_r)}, a_{h(x_r)}, q, q')$ — $4$ pairwise distinct vertices, with consecutive edges $o, s_{t, r}, w_t$.

Hence $(E, \mathcal{P})$ is a YES-instance of $\mathrm{PATH\text{-}REAL}$.

**($\Leftarrow$) Suppose $G = (V, E)$ is a simple graph realizing $(E, \mathcal{P})$.**
Write $o = \{a_0, a_1\}$ with $a_0 \ne a_1$. For each $x \in U$, since $(o, m_x)$ is a simple path in $G$, the two edges $o$ and $m_x$ share a unique vertex ($|m_x \cap o| = 1$). Define $h(x) \in \{0, 1\}$ to be the unique index $j \in \{0, 1\}$ such that $a_j \notin m_x$, so that $m_x \cap o = \{a_{1 - h(x)}\}$.

Now fix any triple $t = (x_1, x_2, x_3) \in T$. For each $i \in \{1, 2, 3\}$:
- Since $(m_{x_i}, o, s_{t, i})$ is a simple path in $G$, its $4$ vertices are pairwise distinct; in particular, $s_{t, i}$ shares exactly one vertex with $o$ and is **disjoint** from $m_{x_i}$. Because $a_{1 - h(x_i)} \in m_{x_i}$, we must have $s_{t, i} \cap o = \{a_{h(x_i)}\}$. Write $s_{t, i} = \{a_{h(x_i)}, q_{t, i}\}$, where $q_{t, i} \notin \{a_0, a_1\}$.
- Since $(o, s_{t, i}, w_t)$ is a simple path in $G$, its $4$ vertices are pairwise distinct; in particular, $w_t$ is disjoint from $o$ and intersects $s_{t, i}$ in a vertex outside $o$, which forces $q_{t, i} \in w_t$.

Thus $\{q_{t, 1}, q_{t, 2}, q_{t, 3}\} \subseteq w_t$. Since $|w_t| = 2$, by the pigeonhole principle there exist distinct indices $i, j \in \{1, 2, 3\}$ with $q_{t, i} = q_{t, j}$. If $h(x_i) = h(x_j)$ held, then
$$s_{t, i} = \{a_{h(x_i)}, q_{t, i}\} = \{a_{h(x_j)}, q_{t, j}\} = s_{t, j},$$
contradicting the fact that $G$ is a simple graph (and $s_{t, i}, s_{t, j}$ are distinct elements of $E$). Therefore $h(x_i) \ne h(x_j)$, so $h(x_1), h(x_2), h(x_3)$ are not all equal. Thus $h$ satisfies every triple in $T$. $\square$

*(Remark: More generally, any instance $(V_H, E_1, E_2)$ of the graph sandwich problem for line graphs of simple graphs, with forbidden non-edges $N := \binom{V_H}{2} \setminus E_2$, reduces in logspace to $\mathrm{PATH\text{-}REAL}$ with path length $\le 4$ by taking $E := V_H \cup \{w^{(1)}_{ef}, w^{(2)}_{ef} : \{e, f\} \in N\}$, adding $(e, f)$ for each $\{e, f\} \in E_1$, and adding $(e, w^{(1)}_{ef}, w^{(2)}_{ef}, f)$ for each $\{e, f\} \in N$. Our theorem strengthens this for the specific gadget of `arXiv:2510.09128v2` to path length $\le 3$ with zero dummy edges.)*

---

## Exact Verification

`verify.py` (pure Python stdlib, integer arithmetic only — zero floats) implements the exact reduction $(U, T) \mapsto (E, \mathcal{P})$ and verifies across 7 diverse $\mathrm{Monotone\ NAE\text{-}3\text{-}SAT}$ instances (single triple, repeated-variable SAT $(1,1,2)$, repeated-variable UNSAT $(1,1,1)$, complete $3$-uniform $K_4^{(3)}$ — $2$-colourable, complete $3$-uniform $K_5^{(3)}$ — non-$2$-colourable!, $K_5^{(3)} - e$, and $4$-var cycle):
1. All paths in $\mathcal{P}$ have length $2$ or $3$ and consist of distinct elements of $E$; $|E| = 1 + |U| + 4|T|$ and $|\mathcal{P}| = |U| + 6|T|$;
2. For every YES-instance, the explicit construction produces a simple graph $G = (V, E)$ (no loops, no parallel edges) in which every sequence in $\mathcal{P}$ is verified to be a simple path;
3. An **independent** exact backtracking solver for $\mathrm{PATH\text{-}REAL}$ (directly assigning $2$-element vertex sets to edges in $E$ without using $h$, enforcing distinctness and simple-path realizability for all sequences in $\mathcal{P}$) matches exact $\mathrm{Monotone\ NAE\text{-}3\text{-}SAT}$ satisfiability on every instance (including confirming **zero** simple-graph realizations exist for non-$2$-colourable $K_5^{(3)}$ and $(1,1,1)$!),

printing `PASS`.
