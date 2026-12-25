# Counterexample to Sharpness of Proposition 16 in Gerbner–Patkós–Vizer (2018)

## 1. Setup and Definitions

Following Gerbner, Patkós, and Vizer (*The Electronic Journal of Combinatorics* 25(3), 2018, #P3.49, pp. 1–4, 6, 9, 16):

- For a positive integer $n$, let $[n] := \{1, 2, \dots, n\}$ and let $2^{[n]}$ denote the power set of $[n]$.
- Given a finite poset $(P, <_P)$, a family $\mathcal{F} \subseteq 2^{[n]}$ contains a *(weak) copy* of $P$ if there is a bijection $\phi : P \to \mathcal{F}'$ onto a subfamily $\mathcal{F}' \subseteq \mathcal{F}$ of size $|P|$ such that $p <_P p'$ implies $\phi(p) \subsetneq \phi(p')$ for all $p, p' \in P$. A family is *$P$-free* if it contains no copy of $P$.
- For any $X \subseteq [n]$, the *trace* of $\mathcal{F}$ on $X$ is $\mathcal{F}|_X := \{F \cap X : F \in \mathcal{F}\}$. A family $\mathcal{F} \subseteq 2^{[n]}$ is *trace $P$-free* if $\mathcal{F}|_X$ is $P$-free for every $X \subseteq [n]$. Denote by $\mathrm{Tr}(n, P)$ the maximum cardinality of a trace $P$-free family $\mathcal{F} \subseteq 2^{[n]}$.
- A family $\mathcal{D} \subseteq 2^{[n]}$ is *downward closed* if $C \subset D \in \mathcal{D}$ implies $C \in \mathcal{D}$; a family $\mathcal{U} \subseteq 2^{[n]}$ is *upward closed* if $D \subset C \subseteq [n]$ with $D \in \mathcal{U}$ implies $C \in \mathcal{U}$. Denote
  $$\mathrm{La}_D(n, P) := \max\{|\mathcal{D}| : \mathcal{D} \subseteq 2^{[n]} \text{ is } P\text{-free and downward closed}\},$$
  $$\mathrm{La}_U(n, P) := \max\{|\mathcal{U}| : \mathcal{U} \subseteq 2^{[n]} \text{ is } P\text{-free and upward closed}\}.$$
- **Proposition 16 (p. 9):** $\mathrm{Tr}(n, P) \ge \max\{\mathrm{La}_D(n, P),\, \mathrm{La}_U(n, P)\}$ for every poset $P$ and every $n \ge 1$.

Let **$C_8$** denote the $8$-element *$4$-crown* poset:
- Underlying set: $C_8 = \{a_1, a_2, a_3, a_4, b_1, b_2, b_3, b_4\}$ (eight distinct elements).
- Strict order relations: $C_8$ has height $2$ (every $a_i$ is minimal and every $b_j$ is maximal), with
  $$a_1 < b_1, b_2; \qquad a_2 < b_2, b_3; \qquad a_3 < b_3, b_4; \qquad a_4 < b_4, b_1.$$
  In cyclic notation (indices in $\{1,2,3,4\}$ taken modulo $4$), the strict relations are precisely $a_i <_{C_8} b_i$ and $a_i <_{C_8} b_{i+1}$ for $i \in \{1, 2, 3, 4\}$.

## 2. Main Result

**Theorem 1.** *Let $C_8$ be the $8$-element $4$-crown poset defined above.*
1. *For every integer $n \ge 1$,*
   $$\mathrm{La}_D(n, C_8) = \mathrm{La}_U(n, C_8) = \begin{cases} 2n + 1 & \text{if } 3 \mid n, \\ 2n & \text{if } 3 \nmid n. \end{cases}$$
2. *For every integer $n \ge 2$, the explicit family*
   $$\mathcal{F}_n := \big\{ S \cup T : \emptyset \neq S \subseteq \{1, 2\},\; T \subseteq \{3, \dots, n\},\; |T| \le 1 \big\} \subseteq 2^{[n]}$$
   *has size $|\mathcal{F}_n| = 3n - 3$ and is trace $C_8$-free.*
3. *Consequently, for every integer $n \ge 4$,*
   $$\mathrm{Tr}(n, C_8) \;\ge\; 3n - 3 \;>\; 2n + \mathbf{1}_{3 \mid n} \;=\; \max\{\mathrm{La}_D(n, C_8),\, \mathrm{La}_U(n, C_8)\}.$$

In particular, Proposition 16 is **not** sharp for $P = C_8$ for any $n \ge 4$ (and the ratio $\mathrm{Tr}(n, C_8) / \max\{\mathrm{La}_D(n, C_8), \mathrm{La}_U(n, C_8)\}$ has $\liminf \ge 3/2$), answering in the negative the explicit open question in Section 4 (p. 16) of Gerbner–Patkós–Vizer (2018): *"is Proposition 16 sharp for $n$ large enough?"*

**Corollary 2 (Proposition 11 replacement question, p. 16).** *Proposition 11 (p. 6) states $\mathrm{Tr}(n, P) \le \min\{m : \exists k\; (n, m) \to (k, \mathrm{Tr}(k, P) + 1)\} - 1$. Replacing $\mathrm{Tr}(k, P)$ on the right-hand side by $M(k, P) := \max\{\mathrm{La}_D(k, P), \mathrm{La}_U(k, P)\}$ yields a false inequality for $P = C_8$ and every $n \ge 4$.*

*Proof of Corollary 2.* Since $(n, m) \to (n, m)$ holds trivially for every $m$ (taking $X = [n]$), choosing $k = n$ (the exact choice used by the authors on p. 16 to observe sharpness of Proposition 11) gives
$$\min\{m : \exists k\; (n, m) \to (k, M(k, C_8) + 1)\} - 1 \;\le\; (M(n, C_8) + 1) - 1 \;=\; M(n, C_8) \;<\; 3n - 3 \;\le\; \mathrm{Tr}(n, C_8)$$
for every $n \ge 4$. $\square$

---

## 3. Proof of Part 1: Exact Value of $\mathrm{La}_D(n, C_8)$ and $\mathrm{La}_U(n, C_8)$

We establish the upper bound on $\mathrm{La}_D(n, C_8)$ (Lemmas 3.1–3.3), the matching downward-closed construction (Lemma 3.4), and equality with $\mathrm{La}_U(n, C_8)$ by self-duality (Lemma 3.5).

### Lemma 3.1 (No set of size $\ge 3$)
*Every downward-closed $C_8$-free family $\mathcal{D} \subseteq 2^{[n]}$ satisfies $\mathcal{D} \subseteq \binom{[n]}{\le 2}$.*

*Proof.* Suppose for contradiction that $\mathcal{D}$ contains a set $S$ with $|S| \ge 3$. Choose three distinct elements $x, y, z \in S$. By downward closure, $2^{\{x, y, z\}} \subseteq \mathcal{D}$. Define $\phi : C_8 \to 2^{\{x, y, z\}}$ by
$$\phi(a_1) = \emptyset, \quad \phi(a_2) = \{x\}, \quad \phi(a_3) = \{y\}, \quad \phi(a_4) = \{z\},$$
$$\phi(b_1) = \{x, y, z\}, \quad \phi(b_2) = \{x, z\}, \quad \phi(b_3) = \{x, y\}, \quad \phi(b_4) = \{y, z\}.$$
All eight image sets are distinct (they form a bijection onto $2^{\{x, y, z\}}$), and every strict relation of $C_8$ is preserved:
- $\phi(a_1) = \emptyset \subsetneq \{x, y, z\} = \phi(b_1)$ and $\emptyset \subsetneq \{x, z\} = \phi(b_2)$;
- $\phi(a_2) = \{x\} \subsetneq \{x, z\} = \phi(b_2)$ and $\{x\} \subsetneq \{x, y\} = \phi(b_3)$;
- $\phi(a_3) = \{y\} \subsetneq \{x, y\} = \phi(b_3)$ and $\{y\} \subsetneq \{y, z\} = \phi(b_4)$;
- $\phi(a_4) = \{z\} \subsetneq \{y, z\} = \phi(b_4)$ and $\{z\} \subsetneq \{x, y, z\} = \phi(b_1)$.

Thus $\mathcal{D}$ contains a copy of $C_8$, a contradiction. $\square$

### Lemma 3.2 (Forbidden subgraphs in the $2$-set layer)
*Let $\mathcal{D} \subseteq 2^{[n]}$ be a nonempty downward-closed $C_8$-free family. Set $V_1 := \{v \in [n] : \{v\} \in \mathcal{D}\}$ and $E := \{e \in \binom{[n]}{2} : e \in \mathcal{D}\}$. By Lemma 3.1 and downward closure, $\emptyset \in \mathcal{D}$, every $e \in E$ is a $2$-subset of $V_1$, and $|\mathcal{D}| = 1 + |V_1| + |E|$. The simple graph $G = (V_1, E)$ contains:*
1. *no $4$-cycle $C_4$,*
2. *no $4$-edge path $P_5$ (on $5$ distinct vertices), and*
3. *no paw graph (a triangle together with a pendant edge on $4$ distinct vertices).*

*Proof.* Note that $\emptyset \in \mathcal{D}$ and $\{v\} \in \mathcal{D}$ for every $v \in V_1$.

1. **No $C_4$:** If $G$ contains a $4$-cycle $v_1 v_2 v_3 v_4 v_1$ on four distinct vertices in $V_1$, define
   $$\phi(a_i) = \{v_i\} \;\;(i=1,2,3,4), \quad \phi(b_1) = \{v_4, v_1\}, \quad \phi(b_2) = \{v_1, v_2\}, \quad \phi(b_3) = \{v_2, v_3\}, \quad \phi(b_4) = \{v_3, v_4\}.$$
   All eight sets are distinct members of $\mathcal{D}$ and satisfy $\phi(a_i) \subsetneq \phi(b_i), \phi(b_{i+1})$ for $i = 1, 2, 3, 4$, yielding a copy of $C_8$.

2. **No $P_5$:** If $G$ contains a path $v_1 - v_2 - v_3 - v_4 - v_5$ on five distinct vertices in $V_1$, define
   $$\phi(a_1) = \emptyset, \quad \phi(a_2) = \{v_2\}, \quad \phi(a_3) = \{v_3\}, \quad \phi(a_4) = \{v_4\},$$
   $$\phi(b_1) = \{v_4, v_5\}, \quad \phi(b_2) = \{v_1, v_2\}, \quad \phi(b_3) = \{v_2, v_3\}, \quad \phi(b_4) = \{v_3, v_4\}.$$
   All eight sets are distinct members of $\mathcal{D}$:
   - $\phi(a_1) = \emptyset \subsetneq \{v_4, v_5\} = \phi(b_1)$ and $\emptyset \subsetneq \{v_1, v_2\} = \phi(b_2)$;
   - $\phi(a_2) = \{v_2\} \subsetneq \{v_1, v_2\} = \phi(b_2)$ and $\{v_2\} \subsetneq \{v_2, v_3\} = \phi(b_3)$;
   - $\phi(a_3) = \{v_3\} \subsetneq \{v_2, v_3\} = \phi(b_3)$ and $\{v_3\} \subsetneq \{v_3, v_4\} = \phi(b_4)$;
   - $\phi(a_4) = \{v_4\} \subsetneq \{v_3, v_4\} = \phi(b_4)$ and $\{v_4\} \subsetneq \{v_4, v_5\} = \phi(b_1)$.
   This gives a copy of $C_8$.

3. **No paw:** If $G$ contains a triangle on $\{v_1, v_2, v_3\}$ plus an edge $\{v_3, v_4\}$ with $v_1, v_2, v_3, v_4 \in V_1$ distinct, define
   $$\phi(a_1) = \emptyset, \quad \phi(a_2) = \{v_1\}, \quad \phi(a_3) = \{v_2\}, \quad \phi(a_4) = \{v_3\},$$
   $$\phi(b_1) = \{v_3, v_4\}, \quad \phi(b_2) = \{v_1, v_3\}, \quad \phi(b_3) = \{v_1, v_2\}, \quad \phi(b_4) = \{v_2, v_3\}.$$
   All eight sets are distinct members of $\mathcal{D}$:
   - $\phi(a_1) = \emptyset \subsetneq \{v_3, v_4\} = \phi(b_1)$ and $\emptyset \subsetneq \{v_1, v_3\} = \phi(b_2)$;
   - $\phi(a_2) = \{v_1\} \subsetneq \{v_1, v_3\} = \phi(b_2)$ and $\{v_1\} \subsetneq \{v_1, v_2\} = \phi(b_3)$;
   - $\phi(a_3) = \{v_2\} \subsetneq \{v_1, v_2\} = \phi(b_3)$ and $\{v_2\} \subsetneq \{v_2, v_3\} = \phi(b_4)$;
   - $\phi(a_4) = \{v_3\} \subsetneq \{v_2, v_3\} = \phi(b_4)$ and $\{v_3\} \subsetneq \{v_3, v_4\} = \phi(b_1)$.
   This again yields a copy of $C_8$. $\square$

### Lemma 3.3 (Upper bound on $\mathrm{La}_D(n, C_8)$)
*For every integer $n \ge 1$, $\mathrm{La}_D(n, C_8) \le 2n + \mathbf{1}_{3 \mid n}$.*

*Proof.* If $\mathcal{D} = \emptyset$, then $|\mathcal{D}| = 0 < 2n$. Otherwise let $G = (V_1, E)$ be the graph from Lemma 3.2, so $|\mathcal{D}| = 1 + |V_1| + |E|$ with $|V_1| \le n$. Consider any connected component $H = (V(H), E(H))$ of $G$:

- If $H$ is acyclic, then $H$ is a tree, so $|E(H)| = |V(H)| - 1 < |V(H)|$.
- If $H$ contains a cycle of length $\ell \ge 3$:
  - $\ell \ge 5$ is impossible because any cycle of length $\ge 5$ contains a $4$-edge path $P_5$ on $5$ distinct vertices, contradicting Lemma 3.2(2).
  - $\ell = 4$ contradicts Lemma 3.2(1).
  - Hence $\ell = 3$, so $H$ contains a triangle $T \subseteq V(H)$. If $V(H) \neq T$, connectivity of $H$ produces an edge between $T$ and $V(H) \setminus T$, forming a paw and contradicting Lemma 3.2(3). Therefore $V(H) = T$ and $H \cong K_3$, which has $|V(H)| = 3$ and $|E(H)| = 3 = |V(H)|$.

Thus every connected component $H$ of $G$ satisfies $|E(H)| \le |V(H)|$, with equality if and only if $H \cong K_3$ (in which case $|V(H)| = 3$). Summing over all components of $G$:
- If $|V_1| \le n - 1$, then $|E| \le |V_1| \le n - 1$, so $|\mathcal{D}| = 1 + |V_1| + |E| \le 2n - 1 < 2n$.
- If $|V_1| = n$ and $3 \mid n$, then $|E| \le n$, so $|\mathcal{D}| \le 1 + n + n = 2n + 1$.
- If $|V_1| = n$ and $3 \nmid n$, not every component of $G$ can have size $3$, so at least one component $H_0$ is a tree with $|E(H_0)| = |V(H_0)| - 1$; summing gives $|E| \le n - 1$, hence $|\mathcal{D}| \le 1 + n + (n - 1) = 2n$. $\square$

### Lemma 3.4 (Matching lower bound for $\mathrm{La}_D(n, C_8)$)
*For every integer $n \ge 1$, $\mathrm{La}_D(n, C_8) \ge 2n + \mathbf{1}_{3 \mid n}$.*

*Proof.* Write $n = 3q + r$ with $q \ge 0$ and $r \in \{0, 1, 2\}$. Partition $[n]$ into $q$ disjoint triples $T_1, \dots, T_q$ and one remainder set $R_0$ of size $r$. Let $G^*$ be the simple graph on $[n]$ whose edge set $E^*$ consists of all $\binom{3}{2} = 3$ pairs inside each $T_j$ ($1 \le j \le q$) together with the single pair $R_0$ if $r = 2$ (and no edges on $R_0$ if $r \in \{0, 1\}$). Define
$$\mathcal{D}_n^* := \binom{[n]}{\le 1} \cup E^*.$$
Clearly $\mathcal{D}_n^*$ is downward closed, and its cardinality is:
- if $r = 0$ ($3 \mid n$): $|E^*| = 3q = n$, so $|\mathcal{D}_n^*| = 1 + n + n = 2n + 1$;
- if $r = 1$: $|E^*| = 3q = n - 1$, so $|\mathcal{D}_n^*| = 1 + n + (n - 1) = 2n$;
- if $r = 2$: $|E^*| = 3q + 1 = n - 1$, so $|\mathcal{D}_n^*| = 1 + n + (n - 1) = 2n$.

We prove $\mathcal{D}_n^*$ is $C_8$-free. Suppose for contradiction that $\phi : C_8 \to \mathcal{D}_n^*$ is a copy of $C_8$.
1. Every $b_j$ ($j \in \{1, 2, 3, 4\}$) has at least two distinct proper subsets in $\mathcal{D}_n^*$ (namely $\phi(a_{j-1})$ and $\phi(a_j)$, indices mod $4$). In $\mathcal{D}_n^*$, the empty set has $0$ proper subsets and every singleton has $1$ proper subset ($\emptyset$). Therefore $\phi(b_1), \phi(b_2), \phi(b_3), \phi(b_4)$ must be four distinct edges in $E^*$.
2. Every connected component of $G^*$ (each $K_3$, $K_2$, or $K_1$) has at most $3$ edges. Hence the four distinct edges $\phi(b_1), \phi(b_2), \phi(b_3), \phi(b_4)$ cannot all lie in the same connected component of $G^*$.
3. Let $K(e)$ denote the connected component of $G^*$ containing edge $e$, and consider the cyclic sequence $(K(\phi(b_1)), K(\phi(b_2)), K(\phi(b_3)), K(\phi(b_4)))$. Because this cyclic sequence is not constant, there exist at least two distinct indices $i \neq i'$ in $\{1, 2, 3, 4\}$ such that $K(\phi(b_i)) \neq K(\phi(b_{i+1}))$ and $K(\phi(b_{i'})) \neq K(\phi(b_{i'+1}))$ (indices mod $4$). (If a cyclic sequence changes value at some step, it cannot return to its starting value without changing value at a second step.)
4. Whenever $K(\phi(b_i)) \neq K(\phi(b_{i+1}))$, the edges $\phi(b_i)$ and $\phi(b_{i+1})$ lie in vertex-disjoint components of $G^*$, so $\phi(b_i) \cap \phi(b_{i+1}) = \emptyset$. Since $\phi(a_i) \subsetneq \phi(b_i)$ and $\phi(a_i) \subsetneq \phi(b_{i+1})$, we are forced to have $\phi(a_i) \subseteq \phi(b_i) \cap \phi(b_{i+1}) = \emptyset$, i.e. $\phi(a_i) = \emptyset$.
5. Applying step 4 to both $i$ and $i'$ yields $\phi(a_i) = \emptyset = \phi(a_{i'})$, contradicting the injectivity of $\phi$. $\square$

### Lemma 3.5 (Self-duality and $\mathrm{La}_U(n, C_8)$)
*For every integer $n \ge 1$, $\mathrm{La}_U(n, C_8) = \mathrm{La}_D(n, C_8) = 2n + \mathbf{1}_{3 \mid n}$.*

*Proof.* Define $\psi : C_8 \to C_8$ by $\psi(a_i) := b_{5-i}$ and $\psi(b_i) := a_{5-i}$ for $i \in \{1, 2, 3, 4\}$. Clearly $\psi$ is a bijection. Checking all four minimal elements (with indices mod $4$ in $\{1,2,3,4\}$):
- $a_1 < b_1, b_2 \iff \psi(b_1)=a_4, \psi(b_2)=a_3 < b_4 = \psi(a_1)$;
- $a_2 < b_2, b_3 \iff \psi(b_2)=a_3, \psi(b_3)=a_2 < b_3 = \psi(a_2)$;
- $a_3 < b_3, b_4 \iff \psi(b_3)=a_2, \psi(b_4)=a_1 < b_2 = \psi(a_3)$;
- $a_4 < b_4, b_1 \iff \psi(b_4)=a_1, \psi(b_1)=a_4 < b_1 = \psi(a_4)$.

Hence $x <_{C_8} y \iff \psi(y) <_{C_8} \psi(x)$ for all $x, y \in C_8$, i.e., $C_8$ is self-dual. The complementation map $\mathcal{F} \mapsto \overline{\mathcal{F}} := \{[n] \setminus F : F \in \mathcal{F}\}$ is a size-preserving bijection between upward-closed families and downward-closed families on $[n]$, and reverses strict set inclusion ($F \subsetneq G \iff ([n]\setminus G) \subsetneq ([n]\setminus F)$). If $\phi : C_8 \to \mathcal{U}$ is a copy of $C_8$, then $x \mapsto [n] \setminus \phi(\psi(x))$ is a copy of $C_8$ in $\overline{\mathcal{U}}$, and conversely. Thus $\mathcal{U}$ is $C_8$-free if and only if $\overline{\mathcal{U}}$ is $C_8$-free, giving $\mathrm{La}_U(n, C_8) = \mathrm{La}_D(n, C_8)$. Combining Lemmas 3.3 and 3.4 proves Part 1 of Theorem 1. $\square$

---

## 4. Proof of Parts 2 and 3: Trace $C_8$-Free Family of Size $3n - 3$

For any integer $n \ge 2$, write $A := \{1, 2\}$ and $R := \{3, \dots, n\}$ (so $|R| = n - 2$), and define
$$\mathcal{F}_n := \big\{ S \cup T : \emptyset \neq S \subseteq A,\; T \subseteq R,\; |T| \le 1 \big\} \subseteq 2^{[n]}.$$

### Cardinality
Since $A$ and $R$ are disjoint, each set $F = S \cup T \in \mathcal{F}_n$ uniquely determines $(S, T)$ via $S = F \cap A$ and $T = F \cap R$. There are $2^2 - 1 = 3$ nonempty subsets $S \subseteq A$ (namely $\{1\}$, $\{2\}$, and $\{1, 2\}$) and $1 + (n - 2) = n - 1$ subsets $T \subseteq R$ of size at most $1$. Therefore
$$|\mathcal{F}_n| = 3(n - 1) = 3n - 3.$$

### Proof that $\mathcal{F}_n$ is trace $C_8$-free
Fix an arbitrary subset $X \subseteq [n]$. Set $Z := X \cap A$ and $Y := X \cap R$. For any $F = S \cup T \in \mathcal{F}_n$, its trace on $X$ is $F \cap X = (S \cap Z) \cup (T \cap Y)$, where $T \cap Y \in \binom{Y}{\le 1}$ (and every subset in $\binom{Y}{\le 1}$ occurs as $T \cap Y$ for some $T \in \binom{R}{\le 1}$). Therefore:
$$\mathcal{F}_n|_X = \big\{ U \cup W : U \in \mathcal{A}|_Z,\; W \in \binom{Y}{\le 1} \big\}, \qquad \text{where } \mathcal{A} := \big\{\{1\},\, \{2\},\, \{1, 2\}\big\}.$$
We verify that $\mathcal{F}_n|_X$ is $C_8$-free in all three possible cases for $|Z| \in \{0, 1, 2\}$. Suppose for contradiction that $\phi : C_8 \to \mathcal{F}_n|_X$ is a copy of $C_8$. Recall that every $\phi(b_j)$ ($j \in \{1, 2, 3, 4\}$) must have at least two distinct proper subsets in $\mathcal{F}_n|_X$ (namely $\phi(a_{j-1})$ and $\phi(a_j)$), and every $\phi(a_i)$ ($i \in \{1, 2, 3, 4\}$) must be a proper subset of two distinct sets $\phi(b_i), \phi(b_{i+1})$.

- **Case 1: $|Z| = 0$ ($Z = \emptyset$).**
  Then $\mathcal{A}|_Z = \{\emptyset\}$, so $\mathcal{F}_n|_X = \binom{Y}{\le 1}$. Every set in $\binom{Y}{\le 1}$ has cardinality at most $1$ and therefore has at most $1$ proper subset (namely $\emptyset$). No set can serve as $\phi(b_1)$, contradiction.

- **Case 2: $|Z| = 1$ (say $Z = \{z\}$ with $z \in \{1, 2\}$).**
  Then $\mathcal{A}|_Z = \{\emptyset, \{z\}\}$, so
  $$\mathcal{F}_n|_X = \{\emptyset, \{z\}\} \cup \big\{\{y\}, \{z, y\} : y \in Y\big\}.$$
  Count the proper subsets in $\mathcal{F}_n|_X$ of each member:
  - $\emptyset$ has $0$ proper subsets;
  - $\{z\}$ has $1$ proper subset ($\emptyset$);
  - $\{y\}$ ($y \in Y$) has $1$ proper subset ($\emptyset$);
  - only sets of the form $\{z, y\}$ ($y \in Y$) have $\ge 2$ proper subsets.

  Hence $\phi(b_1), \phi(b_2), \phi(b_3), \phi(b_4)$ must be four distinct sets $\{z, y_1\}, \{z, y_2\}, \{z, y_3\}, \{z, y_4\}$ with $y_1, y_2, y_3, y_4 \in Y$ pairwise distinct. For every $i \in \{1, 2, 3, 4\}$, since $\phi(a_i) \subsetneq \phi(b_i)$ and $\phi(a_i) \subsetneq \phi(b_{i+1})$, we must have
  $$\phi(a_i) \subseteq \phi(b_i) \cap \phi(b_{i+1}) = \{z, y_i\} \cap \{z, y_{i+1}\} = \{z\}.$$
  There are only $2$ subsets of $\{z\}$ (namely $\emptyset$ and $\{z\}$), which cannot accommodate four distinct sets $\phi(a_1), \phi(a_2), \phi(a_3), \phi(a_4)$ — contradiction.

- **Case 3: $|Z| = 2$ ($Z = A = \{1, 2\}$).**
  Then $\mathcal{A}|_Z = \mathcal{A} = \{\{1\}, \{2\}, \{1, 2\}\}$. Crucially, **every set in $\mathcal{F}_n|_X$ intersects $A$ nonemptily** (so neither $\emptyset$ nor any singleton $\{y\}$ with $y \in Y$ belongs to $\mathcal{F}_n|_X$). Count the proper subsets in $\mathcal{F}_n|_X$ of each member $U \cup W$ ($U \in \mathcal{A}$, $W \in \binom{Y}{\le 1}$):
  - If $U = \{1\}$ and $W = \emptyset$: $\{1\}$ has $0$ proper subsets in $\mathcal{F}_n|_X$ (since $\emptyset \notin \mathcal{F}_n|_X$).
  - If $U = \{2\}$ and $W = \emptyset$: $\{2\}$ has $0$ proper subsets in $\mathcal{F}_n|_X$.
  - If $U = \{1\}$ and $W = \{y\}$ ($y \in Y$): the nonempty subsets of $\{1, y\}$ intersecting $A$ are $\{1\}$ and $\{1, y\}$, so $\{1, y\}$ has only **$1$** proper subset in $\mathcal{F}_n|_X$ (namely $\{1\}$).
  - If $U = \{2\}$ and $W = \{y\}$ ($y \in Y$): symmetrically, $\{2, y\}$ has only **$1$** proper subset in $\mathcal{F}_n|_X$ (namely $\{2\}$).
  - Therefore, the *only* sets in $\mathcal{F}_n|_X$ having $\ge 2$ proper subsets in $\mathcal{F}_n|_X$ are those with $U = A = \{1, 2\}$, i.e., members of $\{A\} \cup \{A \cup \{y\} : y \in Y\}$.

  Consequently, $\phi(b_1), \phi(b_2), \phi(b_3), \phi(b_4)$ must be four distinct sets of the form $A \cup W_j$ ($W_j \in \binom{Y}{\le 1}$, pairwise distinct). For any two distinct sets $A \cup W_p$ and $A \cup W_q$ with $W_p, W_q \in \binom{Y}{\le 1}$ and $W_p \neq W_q$, we have $W_p \cap W_q = \emptyset$, and therefore
  $$(A \cup W_p) \cap (A \cup W_q) = A.$$
  Thus, for every $i \in \{1, 2, 3, 4\}$, since $\phi(a_i) \subsetneq \phi(b_i)$ and $\phi(a_i) \subsetneq \phi(b_{i+1})$, we must have
  $$\phi(a_i) \subseteq \phi(b_i) \cap \phi(b_{i+1}) = A.$$
  Because $\phi(a_i) \in \mathcal{F}_n|_X$ and $\emptyset \notin \mathcal{F}_n|_X$, each $\phi(a_i)$ must belong to the $3$-element set $\mathcal{A} = \{\{1\}, \{2\}, \{1, 2\}\}$. Four distinct sets $\phi(a_1), \phi(a_2), \phi(a_3), \phi(a_4)$ cannot fit inside a $3$-element set — contradiction.

In all three cases, $\mathcal{F}_n|_X$ is $C_8$-free. Since $X \subseteq [n]$ was arbitrary, $\mathcal{F}_n$ is trace $C_8$-free.

### Proof of Part 3
For every integer $n \ge 4$:
- If $n = 4$: $3n - 3 = 9 > 8 = 2n + \mathbf{1}_{3 \mid 4}$.
- If $n \ge 5$: $3n - 3 - (2n + 1) = n - 4 \ge 1$, so $3n - 3 > 2n + 1 \ge 2n + \mathbf{1}_{3 \mid n}$.

Hence for every $n \ge 4$,
$$\mathrm{Tr}(n, C_8) \;\ge\; |\mathcal{F}_n| \;=\; 3n - 3 \;>\; 2n + \mathbf{1}_{3 \mid n} \;=\; \max\{\mathrm{La}_D(n, C_8),\, \mathrm{La}_U(n, C_8)\}.$$
This completes the proof of Theorem 1. $\square$

---

## 5. Computational Verification

The standalone pure-integer script [verify.py](verify.py) can be run via:

```sh
python3 -B -W error -u verify.py
```

It verifies:
1. All $8$ strict relations of $C_8$ and its self-duality anti-automorphism $\psi$.
2. The explicit embeddings $C_8 \hookrightarrow 2^{[3]}$ (Lemma 3.1) and from the downward closures of $C_4$, $P_5$, and the paw graph (Lemma 3.2).
3. Exhaustive exact computation of $\mathrm{La}_D(n, C_8)$ and $\mathrm{La}_U(n, C_8)$ over all downward-closed and upward-closed families on $n \in \{1, 2, 3, 4\}$ (Dedekind counts $3, 6, 20, 168$) and over all graphs on $n = 5$ (confirming Lemma 3.3 for $n \le 5$).
4. Downward closure, exact size $2n + \mathbf{1}_{3 \mid n}$, and $C_8$-freeness of the extremal family $\mathcal{D}_n^*$ for $1 \le n \le 9$.
5. Exact size $3n - 3$ and exhaustive trace $C_8$-freeness of $\mathcal{F}_n$ over every subset $X \subseteq [n]$ (all $2^n$ traces) for $2 \le n \le 8$, together with the strict separation $3n - 3 > 2n + \mathbf{1}_{3 \mid n}$ for $4 \le n \le 8$.

## 6. Scope and Non-Claims

- **Proved:** Exact values $\mathrm{La}_D(n, C_8) = \mathrm{La}_U(n, C_8) = 2n + \mathbf{1}_{3 \mid n}$ for all $n \ge 1$; trace $C_8$-freeness of $\mathcal{F}_n$ with $|\mathcal{F}_n| = 3n - 3$ for all $n \ge 2$; strict failure of Proposition 16 sharpness for $P = C_8$ for all $n \ge 4$ (with asymptotic separation ratio $\ge 3/2$); and failure of replacing $\mathrm{Tr}$ by $\max\{\mathrm{La}_D, \mathrm{La}_U\}$ in Proposition 11 (via $k = n$) for $P = C_8$ and all $n \ge 4$.
- **Not claimed:** We do not determine the exact value of $\mathrm{Tr}(n, C_8)$ for general $n$, nor do we address Conjecture 24 ($\mathrm{Tr}_{n-1}(n, B) = \binom{n}{\lfloor n/2 \rfloor}$), Conjecture 6, or the constant-$c(P)$ question at the end of Section 4 (p. 16).
