# $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of `DD-SEQ-EXACT-COLOR` (Rothe 2000 Open Question)

**Source:** Jörg Rothe, *"Heuristics versus Completeness for Graph Coloring"* (listed on `contents.html` as *"in Graph Coloring"*), *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp. incl. `i–ii` front matter; `doi:10.4086/cjtcs.2000.001`, published Feb. 29, 2000), §3, numbered p. 14 (PDF p. 16; `cj00-01.tex` L1203–1220).

> *What is the complexity of the related problem of recognizing those graphs $G$ for which a fixed heuristic can **find** the chromatic number $\chi(G)$ (instead of merely deciding whether $\chi(G) \leq k$ as with $\mathrm{K\text{-}Colorability}$)?*

We resolve this question completely for the paper's flagship heuristic `DD-SEQ` (decreasing-degree sequential coloring with existential nondeterministic tie-breaking, §3, pp. 5–6): **`DD-SEQ-EXACT-COLOR` is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete ($\Theta_2^p$-complete)** under polynomial-time many-one reductions $\le_m^p$.

---

## 1. Definitions and Statement

All graphs are finite, simple, and undirected. For $G = (V, E)$ with $n = |V|$:
- $\deg_G(v) = |\{u \in V : \{u, v\} \in E\}|$ is the degree of $v$.
- A **$\mathrm{DD}$-ordering** of $G$ is a permutation $\pi = (v_1, \dots, v_n)$ of $V$ such that $\deg_G(v_1) \ge \deg_G(v_2) \ge \dots \ge \deg_G(v_n)$. Write $\mathrm{DD}(G)$ for the set of all $\mathrm{DD}$-orderings of $G$.
- Given $\pi = (v_1, \dots, v_n)$, the sequential algorithm `SEQ` colors $v_1 \mapsto 1$, and for $i = 2, \dots, n$, assigns $v_i$ the smallest positive integer not already assigned to any neighbor of $v_i$ in $\{v_1, \dots, v_{i-1}\}$. Let $|\mathrm{SEQ}(G, \pi)| = \max_{v \in V} c(v)$ be the number of colors used (or $0$ if $V = \emptyset$).
- Since `SEQ` always produces a proper coloring, $|\mathrm{SEQ}(G, \pi)| \ge \chi(G)$ for every $\pi$. Define
  $$\mathrm{dd}(G) = \min_{\pi \in \mathrm{DD}(G)} |\mathrm{SEQ}(G, \pi)| \ge \chi(G).$$
- Matching Rothe's existential tie-breaking definition for `DD-SEQ-3-Colorability` (§3, p. 6), define:
  $$\mathrm{DD\text{-}SEQ\text{-}EXACT\text{-}COLOR} = \{ G : \exists \pi \in \mathrm{DD}(G),\ |\mathrm{SEQ}(G, \pi)| = \chi(G) \} = \{ G : \mathrm{dd}(G) = \chi(G) \}.$$

*(Scope note: Our result applies to the exact problem $r = 1$ for `DD-SEQ` under existential tie-breaking. It does not claim `r > 1`, `SL-SEQ`, `DD-SEQINT_i`, `WOOD`, or universal/fixed tie-breaking variants.)*

**Theorem.** *$\mathrm{DD\text{-}SEQ\text{-}EXACT\text{-}COLOR}$ is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete.*

---

## 2. Preliminaries: Disjoint Union, Wagner's Lemma, and Bounded-Chromatic 3-SAT Reduction

**Lemma 1 (Disjoint Unions).** *For any two vertex-disjoint graphs $G_1, G_2$, letting $G_1 \sqcup G_2 = (V(G_1) \cup V(G_2), E(G_1) \cup E(G_2))$,*
$$\chi(G_1 \sqcup G_2) = \max\bigl(\chi(G_1), \chi(G_2)\bigr) \quad \text{and} \quad \mathrm{dd}(G_1 \sqcup G_2) = \max\bigl(\mathrm{dd}(G_1), \mathrm{dd}(G_2)\bigr).$$

*Proof.* The identity for $\chi$ is standard. For $\mathrm{dd}$, notice that $\deg_{G_1 \sqcup G_2}(v) = \deg_{G_i}(v)$ for every $v \in V(G_i)$ ($i \in \{1, 2\}$), and no edge joins $V(G_1)$ to $V(G_2)$.
- *($\ge$)* For any $\pi \in \mathrm{DD}(G_1 \sqcup G_2)$, the restricted subsequences $\pi_1 = \pi|_{V(G_1)}$ and $\pi_2 = \pi|_{V(G_2)}$ belong to $\mathrm{DD}(G_1)$ and $\mathrm{DD}(G_2)$ respectively. By induction along $\pi$, every $v \in V(G_i)$ has all its neighbors in $V(G_i)$, so $\mathrm{SEQ}(G_1 \sqcup G_2, \pi)$ assigns $v$ the exact same color as $\mathrm{SEQ}(G_i, \pi_i)$. Hence $|\mathrm{SEQ}(G_1 \sqcup G_2, \pi)| = \max(|\mathrm{SEQ}(G_1, \pi_1)|, |\mathrm{SEQ}(G_2, \pi_2)|) \ge \max(\mathrm{dd}(G_1), \mathrm{dd}(G_2))$.
- *($\le$)* Pick optimal $\pi_1 \in \mathrm{DD}(G_1)$ and $\pi_2 \in \mathrm{DD}(G_2)$ attaining $\mathrm{dd}(G_1)$ and $\mathrm{dd}(G_2)$, and merge them in non-increasing order of degree to form $\pi \in \mathrm{DD}(G_1 \sqcup G_2)$ with $\pi|_{V(G_1)} = \pi_1$ and $\pi|_{V(G_2)} = \pi_2$. By the same color-agreement property, $|\mathrm{SEQ}(G_1 \sqcup G_2, \pi)| = \max(\mathrm{dd}(G_1), \mathrm{dd}(G_2))$. $\square$

**Lemma 2 (Graph Join).** *For vertex-disjoint graphs $G_1, G_2$, define $G_1 \oplus G_2$ by adding all edges $\{u, v\}$ with $u \in V(G_1)$ and $v \in V(G_2)$. Then $\chi(G_1 \oplus G_2) = \chi(G_1) + \chi(G_2)$.*

*Proof.* Every proper coloring of $G_1 \oplus G_2$ assigns disjoint color sets to $V(G_1)$ and $V(G_2)$, giving $\ge \chi(G_1) + \chi(G_2)$; conversely, combining optimal colorings on disjoint palettes $\{1, \dots, \chi(G_1)\}$ and $\{\chi(G_1)+1, \dots, \chi(G_1)+\chi(G_2)\}$ gives equality. $\square$

**Lemma 3 (Wagner's Characterization of $\mathrm{P}^{\mathrm{NP}}_{\parallel}$).** *Let $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$. There exists a polynomial-time computable function mapping each instance $x$ to a tuple of $2d$ 3-CNF Boolean formulas $(\varphi_1, \dots, \varphi_{2d})$ (with $d \ge 1$) such that:*
1. *(Monotonicity)* *For every $2 \le i \le 2d$, if $\varphi_i \in \mathrm{SAT}$ then $\varphi_{i-1} \in \mathrm{SAT}$;*
2. *(Parity)* *$x \in L \iff t := |\{i \in \{1, \dots, 2d\} : \varphi_i \in \mathrm{SAT}\}|$ is odd.*

*Proof.* Let $M$ be a deterministic polynomial-time oracle machine deciding $L$ via $m = p(|x|) \ge 0$ parallel (non-adaptive) queries $q_1, \dots, q_m$ to $\mathrm{SAT}$ followed by a deterministic polynomial-time acceptance predicate $D(x, b_1, \dots, b_m) \in \{0, 1\}$. Prepend a fixed satisfiable formula $q_0 = (z_0)$ (and ignore $b_0$ in $D$), setting $d = m + 1 \ge 1$. Let $S^* = \{j \in \{0, \dots, m\} : q_j \in \mathrm{SAT}\}$ and $c = |S^*| \in \{1, \dots, d\}$.

For each $k \in \{1, \dots, d\}$, define two $\mathrm{NP}$ predicates on $(x, k)$:
- $P_{2k-1}(x, k)$: there exists $S \subseteq \{0, \dots, m\}$ with $|S| \ge k$ such that $q_j \in \mathrm{SAT}$ for every $j \in S$.
- $P_{2k}(x, k)$: either there exists $S \subseteq \{0, \dots, m\}$ with $|S| \ge k + 1$ such that $q_j \in \mathrm{SAT}$ for every $j \in S$, **or** there exists $S \subseteq \{0, \dots, m\}$ with $|S| = k$ such that $q_j \in \mathrm{SAT}$ for every $j \in S$ and $D(x, \mathbf{1}_S) = 0$ (where $(\mathbf{1}_S)_j = 1 \iff j \in S$).

Both predicates are in $\mathrm{NP}$ (a polynomial-size witness specifies $S$ and satisfying assignments for all $q_j$ with $j \in S$; verifying $|S|$, all assignments, and $D(x, \mathbf{1}_S) = 0$ takes polynomial time). Applying the Cook–Levin reduction (followed by standard Tseitin conversion to 3-CNF) yields $2d$ 3-CNF formulas $\varphi_1, \dots, \varphi_{2d}$ in deterministic polynomial time with $\varphi_i \in \mathrm{SAT} \iff P_i(x, \lceil i/2 \rceil)$.

- *Monotonicity:* For $i = 2k$, either branch of $P_{2k}(x, k)$ exhibits a satisfiable subset $S$ of size $\ge k$, so $P_{2k-1}(x, k)$ holds. For $i = 2k+1$ ($1 \le k \le d-1$), $P_{2k+1}(x, k+1)$ exhibits a satisfiable subset $S$ of size $\ge k+1$, satisfying the first branch of $P_{2k}(x, k)$.
- *Parity:* For every $1 \le k \le c-1$, $S^*$ has size $c \ge k+1$, so both $\varphi_{2k-1}$ and $\varphi_{2k}$ are satisfiable ($2(c-1)$ formulas). For every $c+1 \le k \le d$, no $k$ queries are satisfiable, so neither $\varphi_{2k-1}$ nor $\varphi_{2k}$ is satisfiable. For $k = c$, $S^*$ witnesses $\varphi_{2c-1} \in \mathrm{SAT}$, while in $\varphi_{2c}$ the first branch fails (no $c+1$ queries are satisfiable) and the **unique** $c$-element subset of satisfiable queries is $S^*$; hence $\varphi_{2c} \in \mathrm{SAT} \iff D(x, \mathbf{1}_{S^*}) = 0$. Consequently, $t = 2c - 1$ (odd) if $x \in L$, and $t = 2c$ (even) if $x \notin L$. $\square$

**Lemma 4 (Chromatic-Gap 3-SAT Reduction).** *There is a polynomial-time reduction mapping any 3-CNF formula $\varphi$ to a nonempty simple graph $F$ with $|V(F)| \ge 3$ and $\max_{v \in V(F)} \deg_F(v) \ge 2$ such that:*
$$\chi(F) = \begin{cases} 3 & \text{if } \varphi \in \mathrm{SAT}, \\ 4 & \text{if } \varphi \notin \mathrm{SAT}. \end{cases}$$

*Proof.* If $\varphi$ contains an empty clause, output $F = K_4$ ($\chi = 4$). If $\varphi$ has no clauses, output $F = K_3$ ($\chi = 3$). Otherwise, pad any 1- or 2-literal clause to 3 literals by repeating a literal, and build $F$ as follows:
1. Palette triangle $\{T, F_0, B\}$ (pairwise adjacent).
2. For each variable $x_j$ appearing in $\varphi$, vertices $x_j, \bar{x}_j$ forming a triangle $\{B, x_j, \bar{x}_j\}$.
3. For each clause $C = (\ell_1 \vee \ell_2 \vee \ell_3)$, 6 fresh vertices $a_1, b_1, w_1, a_2, b_2, w_2$ forming two triangles $\{a_1, b_1, w_1\}$ and $\{a_2, b_2, w_2\}$, together with the 7 edges
   $$\{\ell_1, a_1\},\ \{\ell_2, b_1\},\ \{w_1, B\},\ \{w_1, a_2\},\ \{\ell_3, b_2\},\ \{w_2, B\},\ \{w_2, F_0\}.$$

Clearly $F$ is simple (even when $\ell_1 = \ell_2$, the vertices $a_1$ and $b_1$ are distinct), $|V(F)| \ge 3$, $\max_v \deg_F(v) \ge 2$, and $\chi(F) \ge 3$ due to the triangle $\{T, F_0, B\}$.

- *($\varphi \in \mathrm{SAT} \implies \chi(F) = 3$):* Given a satisfying assignment $\alpha$, set $c(T)=1$, $c(F_0)=2$, $c(B)=3$; for each variable $x_j$, set $c(x_j)=1, c(\bar{x}_j)=2$ if $\alpha(x_j)=1$ and $c(x_j)=2, c(\bar{x}_j)=1$ if $\alpha(x_j)=0$. For each clause $(\ell_1 \vee \ell_2 \vee \ell_3)$:
  - if $c(\ell_1)=1$, set $(c(a_1), c(b_1), c(w_1)) = (2, 3, 1)$;
  - else if $c(\ell_2)=1$, set $(c(a_1), c(b_1), c(w_1)) = (3, 2, 1)$;
  - else ($c(\ell_1)=c(\ell_2)=2$), set $(c(a_1), c(b_1), c(w_1)) = (1, 3, 2)$.
  For the second gate: if $c(w_1)=1$, set $(c(a_2), c(b_2), c(w_2)) = (2, 3, 1)$; otherwise $c(w_1)=2$, so necessarily $c(\ell_3)=1$, and set $(c(a_2), c(b_2), c(w_2)) = (3, 2, 1)$. Every edge is properly colored in $\{1, 2, 3\}$.

- *($\chi(F) = 3 \implies \varphi \in \mathrm{SAT}$):* Given a proper 3-coloring $c$, permute colors so $c(T)=1, c(F_0)=2, c(B)=3$. For each variable $x_j$, $\{B, x_j, \bar{x}_j\}$ forces $\{c(x_j), c(\bar{x}_j)\} = \{1, 2\}$, defining a truth assignment $\alpha(x_j) = 1 \iff c(x_j) = 1$. If some clause $(\ell_1 \vee \ell_2 \vee \ell_3)$ had $c(\ell_1) = c(\ell_2) = c(\ell_3) = 2$, then $a_1, b_1$ (adjacent to $\ell_1, \ell_2$ and each other) would satisfy $\{c(a_1), c(b_1)\} = \{1, 3\}$, forcing $c(w_1) = 2$; then $a_2, b_2$ (adjacent to $w_1, \ell_3$ and each other) would satisfy $\{c(a_2), c(b_2)\} = \{1, 3\}$, forcing $c(w_2) = 2 = c(F_0)$, contradicting $\{w_2, F_0\} \in E(F)$. Hence $\alpha$ satisfies $\varphi$.

- *($\chi(F) \le 4$ always):* Set $c(T)=1, c(F_0)=2, c(B)=3$, all $c(x_j)=1, c(\bar{x}_j)=2$, and for every clause set $(c(a_1), c(b_1), c(w_1), c(a_2), c(b_2), c(w_2)) = (3, 4, 1, 3, 4, 1)$. Every literal has color in $\{1, 2\}$, while $a_1, a_2$ have color $3$, $b_1, b_2$ have color $4$, and $w_1, w_2$ have color $1$; all 13 clause edges connect distinct colors ($\{1,2\}\text{–}\{3,4\}$, $3\text{–}4$, $3\text{–}1$, $4\text{–}1$, $1\text{–}3$, $1\text{–}2$). Thus $\varphi \notin \mathrm{SAT} \implies \chi(F) = 4$. $\square$

---

## 3. Proof of the Theorem

### 3.1. Upper Bound: $\mathrm{DD\text{-}SEQ\text{-}EXACT\text{-}COLOR} \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$

Given a graph $G$ with $n = |V(G)|$, accept immediately if $n = 0$. Otherwise, submit $2n$ non-adaptive queries to an $\mathrm{NP}$ oracle in parallel for $k = 1, \dots, n$:
- $Q_k$: "Is $\chi(G) \le k$?" (witness: a proper $k$-coloring $V(G) \to \{1, \dots, k\}$);
- $R_k$: "Is $\mathrm{dd}(G) \le k$?" (witness: a permutation $\pi$ of $V(G)$; check in $O(n^2)$ time that $\pi$ is non-increasing in degree and $|\mathrm{SEQ}(G, \pi)| \le k$).

In polynomial time, compute $\chi(G) = \min\{k : Q_k = \text{YES}\}$ and $\mathrm{dd}(G) = \min\{k : R_k = \text{YES}\}$, and accept iff $\mathrm{dd}(G) = \chi(G)$. Thus $\mathrm{DD\text{-}SEQ\text{-}EXACT\text{-}COLOR} \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$.

### 3.2. Lower Bound: $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Hardness

Let $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$ and let $x$ be an instance. Apply Lemma 3 to obtain in polynomial time a monotone tuple of 3-CNF formulas $(\varphi_1, \dots, \varphi_{2d})$ ($d \ge 1$) with $t = |\{i : \varphi_i \in \mathrm{SAT}\}|$ odd iff $x \in L$. Apply Lemma 4 to each $\varphi_i$ to obtain pairwise vertex-disjoint graphs $F_1, \dots, F_{2d}$ with $\chi(F_i) = 3$ if $\varphi_i \in \mathrm{SAT}$ and $4$ otherwise.

Form the two iterated graph joins (Lemma 2):
$$B_0 = F_1 \oplus F_3 \oplus \dots \oplus F_{2d-1}, \qquad A_0 = F_2 \oplus F_4 \oplus \dots \oplus F_{2d}.$$
By monotonicity, $\varphi_1, \dots, \varphi_t \in \mathrm{SAT}$ and $\varphi_{t+1}, \dots, \varphi_{2d} \notin \mathrm{SAT}$.
- If $t = 2s$ is **even**, then $s$ odd-indexed and $s$ even-indexed formulas are satisfiable, so $\chi(B_0) = 4d - s$ and $\chi(A_0) = 4d - s$, giving **$\chi(A_0) = \chi(B_0)$**.
- If $t = 2s + 1$ is **odd**, then $s + 1$ odd-indexed and $s$ even-indexed formulas are satisfiable, so $\chi(B_0) = 4d - s - 1$ and $\chi(A_0) = 4d - s$, giving **$\chi(A_0) = \chi(B_0) + 1$**.

Note also that $\chi(B_0) \ge 3d \ge 3$ and $\chi(A_0) \ge 3d \ge 3$, and both $B_0, A_0$ have maximum degree at least $2$.

#### Gadget 1: $A_0^{\mathrm{good}}$ (with $\chi = \mathrm{dd} = \chi(A_0) + 2$)

Let $K_2 = (\{p, q\}, \{\{p, q\}\})$ be disjoint from $A_0$, and set $A_1 = A_0 \oplus K_2$. Let $\Delta_A = \max_{v \in V(A_1)} \deg_{A_1}(v)$ (note $\Delta_A \ge 3$). Form $A_0^{\mathrm{good}}$ from $A_1$ by attaching $\Delta_A - \deg_{A_1}(v) \ge 0$ fresh degree-$1$ pendant leaves to each $v \in V(A_1)$ (no other edges incident to any leaf).

- **Chromatic number:** By Lemma 2, $\chi(A_1) = \chi(A_0) + 2 \ge 5$. Extending any optimal coloring of $A_1$ by giving each pendant leaf a color in $\{1, 2\}$ distinct from its unique neighbor gives **$\chi(A_0^{\mathrm{good}}) = \chi(A_0) + 2$**.
- **$\mathrm{dd}$ value:** Fix an optimal coloring of $A_0$ with color classes $V_1, \dots, V_{\chi(A_0)}$, and order $V(A_0^{\mathrm{good}})$ as
  $$\pi_A = \bigl(p,\ q,\ V_1,\ V_2,\ \dots,\ V_{\chi(A_0)},\ \text{all leaves in any order}\bigr)$$
  (ordering vertices within each $V_j$ arbitrarily). Since every vertex of $V(A_1) = \{p, q\} \cup V(A_0)$ has degree $\Delta_A \ge 3$ and every leaf has degree $1$, $\pi_A \in \mathrm{DD}(A_0^{\mathrm{good}})$. Trace `SEQ` on $(A_0^{\mathrm{good}}, \pi_A)$:
  1. $p$ gets color $1$, and $q$ (adjacent to $p$) gets color $2$.
  2. By induction on $j = 1, \dots, \chi(A_0)$, every $v \in V_j$ is adjacent to $p$ (color $1$), $q$ (color $2$), and only previously colored vertices in $V_1 \cup \dots \cup V_{j-1}$ (which have colors $\le j + 1$ by the induction hypothesis), since $V_j$ is an independent set. Hence `SEQ` assigns $v$ a color in $\{3, \dots, j + 2\}$.
  3. Each leaf has degree $1$, so when visited it sees at most one colored neighbor (its parent) and receives color $1$ or $2$.

  Therefore $|\mathrm{SEQ}(A_0^{\mathrm{good}}, \pi_A)| \le \chi(A_0) + 2 = \chi(A_0^{\mathrm{good}}) \le \mathrm{dd}(A_0^{\mathrm{good}})$, giving **$\mathrm{dd}(A_0^{\mathrm{good}}) = \chi(A_0) + 2$**.

#### Gadget 2: $B_0^{\mathrm{bad}}$ (with $\chi = \chi(B_0) + 2$ and $\mathrm{dd} = \chi(B_0) + 3$)

Let $C = K_{3,3} - M$ (the 6-cycle $C_6$) be disjoint from $B_0$, with vertex set $\{a_1, a_2, a_3, b_1, b_2, b_3\}$ and edge set $\{\{a_i, b_j\} : i, j \in \{1, 2, 3\},\ i \neq j\}$. Clearly $C$ is 2-regular and bipartite with $\chi(C) = 2$. Set $B_1 = B_0 \oplus C$, $m_B = |V(B_0)|$, $D_B = \max_{v \in V(B_0)} \deg_{B_0}(v) \ge 2$, and
$$M = \max(D_B + 6,\ m_B + 2) \ge 8.$$
Note that in $B_1$, each $v \in V(B_0)$ has degree $\deg_{B_0}(v) + 6 \le D_B + 6 \le M$, and each vertex of $C$ has degree $m_B + 2 \le M$. Form $B_0^{\mathrm{bad}}$ from $B_1$ by attaching fresh degree-$1$ pendant leaves (each adjacent only to its parent):
- $D_B - \deg_{B_0}(v) \ge 0$ leaves to each $v \in V(B_0)$;
- $(M + 1) - (m_B + 2) \ge 1$ leaves to each of $a_3, b_3$;
- $(M + 2) - (m_B + 2) \ge 2$ leaves to each of $a_2, b_2$;
- $(M + 3) - (m_B + 2) \ge 3$ leaves to each of $a_1, b_1$.

Every vertex degree in $B_0^{\mathrm{bad}}$ is therefore:
$$\deg(a_1)=\deg(b_1)=M+3 > \deg(a_2)=\deg(b_2)=M+2 > \deg(a_3)=\deg(b_3)=M+1 > \deg(v)=D_B+6 > \deg(\ell)=1$$
for all $v \in V(B_0)$ and all pendant leaves $\ell$. The total number of added leaves is $O(m_B^2)$, so $B_0^{\mathrm{bad}}$ is constructed in polynomial time.

- **Chromatic number:** By Lemma 2, $\chi(B_1) = \chi(B_0) + \chi(C) = \chi(B_0) + 2 \ge 5$. Each leaf extends an optimal coloring of $B_1$ using a color in $\{1, 2\}$, so **$\chi(B_0^{\mathrm{bad}}) = \chi(B_0) + 2$**.
- **Lower bound $\mathrm{dd}(B_0^{\mathrm{bad}}) \ge \chi(B_0) + 3$:** Let $\pi \in \mathrm{DD}(B_0^{\mathrm{bad}})$ be **arbitrary**. By the strict degree inequalities above, $\pi$ must place:
  1. $\{a_1, b_1\}$ in positions $1, 2$ (in either order). Since $\{a_1, b_1\} \notin E(B_0^{\mathrm{bad}})$, `SEQ` assigns **$a_1 \mapsto 1$ and $b_1 \mapsto 1$**.
  2. $\{a_2, b_2\}$ in positions $3, 4$ (in either order). Since $a_2$ is adjacent to $b_1$ (color $1$), $b_2$ is adjacent to $a_1$ (color $1$), and $\{a_2, b_2\} \notin E(B_0^{\mathrm{bad}})$, `SEQ` assigns **$a_2 \mapsto 2$ and $b_2 \mapsto 2$**.
  3. $\{a_3, b_3\}$ in positions $5, 6$ (in either order). Since $a_3$ is adjacent to $b_1$ ($1$) and $b_2$ ($2$), $b_3$ is adjacent to $a_1$ ($1$) and $a_2$ ($2$), and $\{a_3, b_3\} \notin E(B_0^{\mathrm{bad}})$, `SEQ` assigns **$a_3 \mapsto 3$ and $b_3 \mapsto 3$**.
  4. Every vertex $v \in V(B_0)$ appears after position $6$ and is adjacent to all six vertices $\{a_1, b_1, a_2, b_2, a_3, b_3\}$, so colors $1, 2, 3$ are forbidden to every $v \in V(B_0)$. Thus the restriction of `SEQ`'s coloring to $V(B_0)$ is a proper coloring of $B_0$ using colors from $\{4, 5, \dots, |\mathrm{SEQ}(B_0^{\mathrm{bad}}, \pi)|\}$. Since $B_0$ requires at least $\chi(B_0)$ distinct colors, $|\mathrm{SEQ}(B_0^{\mathrm{bad}}, \pi)| - 3 \ge \chi(B_0)$, i.e., $|\mathrm{SEQ}(B_0^{\mathrm{bad}}, \pi)| \ge \chi(B_0) + 3$.
- **Upper bound $\mathrm{dd}(B_0^{\mathrm{bad}}) \le \chi(B_0) + 3$:** Fix an optimal coloring of $B_0$ with color classes $W_1, \dots, W_{\chi(B_0)}$, and set
  $$\pi_B = \bigl(a_1,\ b_1,\ a_2,\ b_2,\ a_3,\ b_3,\ W_1,\ \dots,\ W_{\chi(B_0)},\ \text{all leaves in any order}\bigr).$$
  This is a valid $\mathrm{DD}$-ordering (all vertices in $V(B_0)$ have equal degree $D_B + 6$). `SEQ` assigns $a_1, b_1 \mapsto 1$, $a_2, b_2 \mapsto 2$, $a_3, b_3 \mapsto 3$, each $v \in W_j$ a color in $\{4, \dots, j+3\}$ (by induction on $j$), and each leaf (degree $1$) color $1$ or $2$. Hence $|\mathrm{SEQ}(B_0^{\mathrm{bad}}, \pi_B)| \le \chi(B_0) + 3$.

Combining both bounds yields **$\mathrm{dd}(B_0^{\mathrm{bad}}) = \chi(B_0) + 3$**.

#### Combination

Output the vertex-disjoint union
$$H = B_0^{\mathrm{bad}} \sqcup A_0^{\mathrm{good}}.$$
Clearly $H$ is a finite simple graph constructible in polynomial time (total vertices $O(|V(B_0)|^2 + |V(A_0)|^2)$). By Lemma 1 and the fact that $\chi(B_0) \le \chi(A_0)$,
$$\chi(H) = \max\bigl(\chi(B_0) + 2,\ \chi(A_0) + 2\bigr) = \chi(A_0) + 2,$$
$$\mathrm{dd}(H) = \max\bigl(\chi(B_0) + 3,\ \chi(A_0) + 2\bigr).$$
Therefore:
- If $x \in L$, then $t$ is odd, so $\chi(A_0) = \chi(B_0) + 1$, giving $\chi(B_0) + 3 = \chi(A_0) + 2$ and hence **$\mathrm{dd}(H) = \chi(A_0) + 2 = \chi(H)$**, i.e., $H \in \mathrm{DD\text{-}SEQ\text{-}EXACT\text{-}COLOR}$.
- If $x \notin L$, then $t$ is even, so $\chi(A_0) = \chi(B_0)$, giving $\chi(B_0) + 3 = \chi(A_0) + 3 > \chi(A_0) + 2$ and hence **$\mathrm{dd}(H) = \chi(A_0) + 3 = \chi(H) + 1 > \chi(H)$**, i.e., $H \notin \mathrm{DD\text{-}SEQ\text{-}EXACT\text{-}COLOR}$.

Thus $L \le_m^p \mathrm{DD\text{-}SEQ\text{-}EXACT\text{-}COLOR}$, completing the proof that $\mathrm{DD\text{-}SEQ\text{-}EXACT\text{-}COLOR}$ is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete. $\square$
