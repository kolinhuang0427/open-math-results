# Exact Characterization, NP-Completeness, and Cographic Decidability of Complexity-1 Binary Matroids

**Target:** Arnab Bhattacharyya, Victor Chen, Madhu Sudan, and Ning Xie, *"Testing Linear-Invariant Non-Linear Properties"*, ECCC TR08-088 (2008) / `arXiv:0809.2378v1` / *STACS 2009* (DOI: `10.4230/LIPIcs.STACS.2009.1844`), Section 4 (`regularity.tex`, lines 718–723):

> *"It is an open question to come up with a natural characterization of matroids having complexity $1$."*

---

## Definitions

Let $M = (E, \mathcal{I})$ be a finite matroid with closure operator $\mathrm{cl}_M$ and rank function $r_M$. Following Definition 2.2 of `arXiv:0809.2378v1` (lines 473–478), for an integer $c \ge 0$:

- $M$ has **complexity $\le c$ at $e \in E$** if $E \setminus \{e\}$ can be partitioned into $c + 1$ (possibly empty) pairwise disjoint subsets $S_0, \dots, S_c$ such that $e \notin \mathrm{cl}_M(S_t)$ for every $t \in \{0, \dots, c\}$.
- $M$ has **complexity $\le c$** if this holds for every $e \in E$.
- The **complexity** $\kappa(M) \in \mathbb{N} \cup \{\infty\}$ is the least integer $c \ge 0$ such that $M$ has complexity $\le c$, or $\infty$ if no such $c$ exists.

When $M$ is represented over a field $\mathbb{F}$ by a matrix $A \in \mathbb{F}^{m \times k}$ with columns $v_1, \dots, v_k \in \mathbb{F}^m$ (in `TR08-088`, $\mathbb{F} = \mathbb{F}_2$ and $m = k$), we have $e_i \in \mathrm{cl}_M(S) \iff v_i \in \mathrm{span}_{\mathbb{F}}\{v_j : j \in S\}$.

**Basic edge cases:**
- $\kappa(M) = 0$ if and only if $e \notin \mathrm{cl}_M(E \setminus \{e\})$ for all $e \in E$, i.e., $M$ is a free matroid ($E$ is independent, including $E = \emptyset$).
- $\kappa(M) = \infty$ if and only if $M$ has a loop ($e \in \mathrm{cl}_M(\emptyset)$) or a parallel pair ($e \in \mathrm{cl}_M(\{f\})$ for some $f \neq e$). Indeed, if $M$ is simple and $|E| \ge 1$, partitioning $E \setminus \{e\}$ into $|E| - 1$ singletons yields $\kappa(M) \le \max(0, |E| - 2) < \infty$.

---

## Theorem 1 (Exact Matroid-Theoretic Characterization)

Let $M = (E, \mathcal{I})$ be any finite matroid and let $c \ge 0$ be an integer. The following are equivalent:

1. $\kappa(M) \le c$.
2. For every $e \in E$, there exist (not necessarily distinct) hyperplanes $H_0, \dots, H_c$ of $M$ such that $E \setminus \{e\} = \bigcup_{t=0}^c H_t$.
3. For every $e \in E$, there exist (not necessarily distinct) cocircuits $C_0^*, \dots, C_c^*$ of $M$ such that $\bigcap_{t=0}^c C_t^* = \{e\}$.
4. In the dual matroid $M^*$, for every $e \in E$, there exist (not necessarily distinct) circuits $C_0, \dots, C_c$ of $M^*$ such that $\bigcap_{t=0}^c C_t = \{e\}$.
5. If $M$ is represented over a field $\mathbb{F}$ by a matrix $A \in \mathbb{F}^{m \times k}$ with columns $v_1, \dots, v_k \in \mathbb{F}^m$, then for every $i \in [k]$, there exist vectors $w_0, \dots, w_c \in \mathbb{F}^m$ such that $w_t^\top v_i = 1$ for every $t \in \{0, \dots, c\}$, and for every $j \in [k] \setminus \{i\}$ there exists $t \in \{0, \dots, c\}$ with $w_t^\top v_j = 0$.

In particular, for $c = 1$: a finite matroid $M$ has $\kappa(M) = 1$ if and only if $M$ is dependent (contains at least one circuit) and every element $e \in E$ is the unique intersection $C_0^* \cap C_1^* = \{e\}$ of two cocircuits of $M$ (equivalently, $E \setminus \{e\} = H_0 \cup H_1$ for two hyperplanes of $M$, equivalently $C_0 \cap C_1 = \{e\}$ for two circuits of $M^*$).

### Proof of Theorem 1

If $E = \emptyset$, all five conditions hold vacuously. Assume $E \neq \emptyset$.

- **(1) $\implies$ (2):** Fix $e \in E$, and let $S_0, \dots, S_c$ be a partition of $E \setminus \{e\}$ with $e \notin \mathrm{cl}_M(S_t)$ for each $t$. For each $t \in \{0, \dots, c\}$, since $E$ is finite, choose a maximal subset $H_t \subseteq E \setminus \{e\}$ such that $S_t \subseteq H_t$ and $e \notin \mathrm{cl}_M(H_t)$.
  - $H_t$ is closed (a flat): if $x \in \mathrm{cl}_M(H_t) \setminus H_t$, then $x \neq e$ (since $e \notin \mathrm{cl}_M(H_t)$) and $\mathrm{cl}_M(H_t \cup \{x\}) = \mathrm{cl}_M(H_t) \not\ni e$, contradicting the maximality of $H_t$.
  - $r_M(H_t) = r_M(M) - 1$: since $e \notin \mathrm{cl}_M(H_t)$, we have $r_M(H_t \cup \{e\}) = r_M(H_t) + 1$. For any $y \in E \setminus (H_t \cup \{e\})$, maximality of $H_t$ gives $e \in \mathrm{cl}_M(H_t \cup \{y\}) \setminus \mathrm{cl}_M(H_t)$. By the Mac Lane–Steinitz exchange property, $y \in \mathrm{cl}_M(H_t \cup \{e\})$. Therefore $\mathrm{cl}_M(H_t \cup \{e\}) = E$, so $r_M(H_t) + 1 = r_M(H_t \cup \{e\}) = r_M(E)$, showing that $H_t$ is a hyperplane of $M$.
  - Since $S_t \subseteq H_t \subseteq E \setminus \{e\}$ for all $t$ and $\bigcup_{t=0}^c S_t = E \setminus \{e\}$, we have $\bigcup_{t=0}^c H_t = E \setminus \{e\}$.

- **(2) $\implies$ (1):** Fix $e \in E$, and let $H_0, \dots, H_c$ be hyperplanes with $\bigcup_{t=0}^c H_t = E \setminus \{e\}$. Define $S_0 := H_0$ and $S_t := H_t \setminus \bigcup_{s < t} H_s$ for $1 \le t \le c$. Then $S_0, \dots, S_c$ partition $E \setminus \{e\}$, and for each $t$ we have $\mathrm{cl}_M(S_t) \subseteq \mathrm{cl}_M(H_t) = H_t \subseteq E \setminus \{e\}$, so $e \notin \mathrm{cl}_M(S_t)$.

- **(2) $\iff$ (3):** In every finite matroid, $H \subseteq E$ is a hyperplane if and only if $C^* := E \setminus H$ is a cocircuit (note that for a coloop $e$, $H = E \setminus \{e\}$ is a hyperplane and $C^* = \{e\}$ is a cocircuit; for a loop $e$, $e$ lies in every flat so no hyperplane avoids $e$ and no cocircuit contains $e$). By De Morgan's laws,
  $$\bigcup_{t=0}^c H_t = E \setminus \{e\} \iff \bigcap_{t=0}^c (E \setminus H_t) = \{e\}.$$

- **(3) $\iff$ (4):** By definition of duality, the cocircuits of $M$ are precisely the circuits of $M^*$.

- **(1) $\iff$ (5):** Suppose $M$ is represented by columns $v_1, \dots, v_k \in \mathbb{F}^m$. For any subset $S \subseteq [k] \setminus \{i\}$, let $U := \mathrm{span}_{\mathbb{F}}\{v_j : j \in S\} \subseteq \mathbb{F}^m$. By elementary linear algebra (extending a basis of $U$ to a basis of $\mathbb{F}^m$ containing $v_i$ when $v_i \notin U$), we have $v_i \notin U$ if and only if there exists $w \in \mathbb{F}^m$ such that $w^\top v_i = 1$ and $w^\top v_j = 0$ for all $j \in S$. (Note this holds even when $\mathrm{rank}(A) < m$.)
  - If (1) holds, for each $t \in \{0, \dots, c\}$ choose $w_t \in \mathbb{F}^m$ with $w_t^\top v_i = 1$ and $w_t^\top v_j = 0$ for all $j \in S_t$; since $\bigcup_t S_t = [k] \setminus \{i\}$, (5) follows.
  - Conversely, if (5) holds, put each $j \in [k] \setminus \{i\}$ into $S_t$ for the least $t \in \{0, \dots, c\}$ with $w_t^\top v_j = 0$. Then $S_0, \dots, S_c$ partition $[k] \setminus \{i\}$, and for each $t$, $w_t^\top v_i = 1$ while $w_t^\top$ vanishes on $\{v_j : j \in S_t\}$, hence $v_i \notin \mathrm{span}_{\mathbb{F}}\{v_j : j \in S_t\}$. $\square$

*Remark:* Theorem 1 is an exact structural reformulation via matroid duality; Theorem 2 below explains why no polynomial-time or $\mathrm{coNP}$ characterization exists for binary matroids (unless $\mathrm{P} = \mathrm{NP}$ or $\mathrm{NP} = \mathrm{coNP}$).

---

## Theorem 2 ($\mathrm{NP}$-Completeness for Binary Matroids)

For every fixed integer $c \ge 1$, define the decision problems:

- $\mathrm{BIN\text{-}COMP}_{\le c}$: Given a matrix $A \in \mathbb{F}_2^{k \times k}$ whose columns represent a simple binary matroid $M$, decide whether $\kappa(M) \le c$.
- $\mathrm{BIN\text{-}COMP}_{= c}$: Given a matrix $A \in \mathbb{F}_2^{k \times k}$ whose columns represent a simple binary matroid $M$, decide whether $\kappa(M) = c$.

Then **$\mathrm{BIN\text{-}COMP}_{\le c}$ is $\mathrm{NP}$-complete for every fixed $c \ge 1$**, **$\mathrm{BIN\text{-}COMP}_{= 1}$ is $\mathrm{NP}$-complete**, and **$\mathrm{BIN\text{-}COMP}_{= c}$ is $\mathrm{NP}$-hard (and in $\mathrm{DP}$, hence $\mathrm{NP}$-complete under the promise $\kappa(M) \ge c$) for every fixed $c \ge 2$**. In particular, for $c = 1$:

- $\mathrm{BIN\text{-}COMP}_{= 1}$ is $\mathrm{NP}$-complete, even restricted to **simple, connected** binary matroids with $k = 1 + n + m$ elements and rank $r = n + 1$ (and even for planar-graph instances where $m \le 3n - 6$, so $k \le 4r$).

### Proof of Theorem 2

**Membership in $\mathrm{NP}$ (and $\mathrm{DP}$):** By Theorem 1(5), $\kappa(M) \le c$ is certified by $k$ tuples $(w_0^{(i)}, \dots, w_c^{(i)}) \in (\mathbb{F}_2^k)^{c+1}$ (total size $(c + 1)k^2$ bits). Checking $(w_t^{(i)})^\top v_i = 1$ for all $i, t$ and $\exists t : (w_t^{(i)})^\top v_j = 0$ for all $i \neq j$ takes $O(c k^3)$ bit operations over $\mathbb{F}_2$. Thus $\mathrm{BIN\text{-}COMP}_{\le c} \in \mathrm{NP}$ for every fixed $c \ge 0$. For $c = 1$, $\kappa(M) = 1 \iff (\kappa(M) \le 1) \land (\mathrm{rank}_{\mathbb{F}_2}(A) < k)$, and checking $\mathrm{rank}_{\mathbb{F}_2}(A) < k$ is in $\mathrm{P}$, so $\mathrm{BIN\text{-}COMP}_{= 1} \in \mathrm{NP}$. For $c \ge 2$, $\mathrm{BIN\text{-}COMP}_{= c} = \mathrm{BIN\text{-}COMP}_{\le c} \setminus \mathrm{BIN\text{-}COMP}_{\le c-1} \in \mathrm{DP}$.

**Construction $M(G)$:** Let $G = (V, E)$ be any simple graph (no loops, no parallel edges) on vertex set $V = [n]$ ($n \ge 2$) with $m = |E| \ge 1$. Let $k := 1 + n + m$. In $\mathbb{F}_2^{n+1}$ with standard basis $\{e_0\} \cup \{e_v : v \in [n]\}$, define the set of $k$ column vectors:
$$X(G) := \{e_0\} \;\cup\; \{e_v : v \in [n]\} \;\cup\; \{f_{uv} := e_0 + e_u + e_v : \{u, v\} \in E\}.$$
Since $m \ge 1$, we have $n + 1 < k$; pad each vector in $X(G)$ with $m$ trailing zero coordinates to obtain $A(G) \in \mathbb{F}_2^{k \times k}$, clearly constructible in polynomial time in $n$. Let $M(G)$ be the binary matroid represented by the columns of $A(G)$.

1. **$M(G)$ is simple:** Every vector in $X(G)$ is nonzero. The vectors $e_0$ and $e_v$ ($v \in [n]$) are distinct vectors of Hamming weight $1$. For each $\{u, v\} \in E$, since $G$ has no loops ($u \neq v$), $f_{uv}$ has Hamming weight $3$ and is therefore distinct from all weight-$1$ vectors. Since $G$ has no parallel edges, $f_{uv} = f_{u'v'}$ implies $\{u, v\} = \{u', v'\}$. Hence $M(G)$ has no loops or parallel elements.

2. **$M(G)$ has rank $n + 1$ and is dependent (and connected if $G$ has no isolated vertices):** The subset $\{e_0\} \cup \{e_v : v \in [n]\}$ is a basis of $\mathbb{F}_2^{n+1}$, so $r(M(G)) = n + 1 < k$, hence $M(G)$ is dependent and $\kappa(M(G)) \ge 1$. For every edge $\{u, v\} \in E$, the four vectors $\{e_0, e_u, e_v, f_{uv}\}$ sum to $0$ over $\mathbb{F}_2$, while every nonempty proper subset has nonzero sum (any subset omitting $f_{uv}$ is independent; any subset containing $f_{uv}$ and omitting at least one of $e_0, e_u, e_v$ has a nonzero entry in that coordinate). Thus $\{e_0, e_u, e_v, f_{uv}\}$ is a $4$-circuit. If $G$ has no isolated vertices and $E \neq \emptyset$, every element of $X(G)$ lies in a common circuit with $e_0$; since sharing a circuit is an equivalence relation on the ground set of a matroid (Oxley, Prop. 4.1.2), $M(G)$ is connected.

3. **Complexity $\le c$ at every $e_v$ and every $f_{uv}$ (for all $c \ge 1$):** We verify condition (5) of Theorem 1 (ignoring the $m$ zero padding coordinates, which contribute $0$ to every inner product). Write any vector $w \in \mathbb{F}_2^{n+1}$ as $(\alpha, y)$ with $\alpha \in \mathbb{F}_2$ and $y \in \mathbb{F}_2^n$, so $w^\top e_0 = \alpha$, $w^\top e_v = y_v$, and $w^\top f_{uv} = \alpha + y_u + y_v \pmod 2$.
   - *At $x = e_v$ ($v \in [n]$):* Let $\mathbf{1}_v \in \mathbb{F}_2^n$ be the indicator of $v$. Set $w_0 := (0, \mathbf{1}_v)$, $w_1 := (1, \mathbf{1}_v)$, and $w_t := w_0$ for $2 \le t \le c$.
     - $w_t^\top e_v = 1$ for all $t \in \{0, \dots, c\}$.
     - $w_0^\top e_0 = 0$; for $u \in [n] \setminus \{v\}$, $w_0^\top e_u = 0$.
     - For $\{a, b\} \in E$: if $v \notin \{a, b\}$, then $w_0^\top f_{ab} = 0$; if $v \in \{a, b\}$, then since $a \neq b$ exactly one of $a, b$ equals $v$, so $w_1^\top f_{ab} = 1 + 1 + 0 = 0$ in $\mathbb{F}_2$.
   - *At $x = f_{uv}$ ($\{u, v\} \in E$):* Set $w_0 := (0, \mathbf{1}_u)$, $w_1 := (0, \mathbf{1}_v)$, and $w_t := w_0$ for $2 \le t \le c$.
     - Since $u \neq v$, $w_0^\top f_{uv} = 0 + 1 + 0 = 1$ and $w_1^\top f_{uv} = 0 + 0 + 1 = 1$.
     - $w_0^\top e_0 = 0$, $w_1^\top e_u = 0$, $w_0^\top e_v = 0$, and $w_0^\top e_a = 0$ for all $a \in [n] \setminus \{u, v\}$.
     - For any other edge $\{a, b\} \in E \setminus \{\{u, v\}\}$: since $G$ is simple, $\{u, v\} \not\subseteq \{a, b\}$. If $u \notin \{a, b\}$ then $w_0^\top f_{ab} = 0$; if $v \notin \{a, b\}$ then $w_1^\top f_{ab} = 0$.

4. **Complexity $\le c$ at $e_0$ $\iff$ $G$ is $(2^{c+1} - 1)$-colorable (for all $c \ge 1$):** By Theorem 1(5), $M(G)$ has complexity $\le c$ at $e_0$ if and only if there exist $w_0, \dots, w_c \in \mathbb{F}_2^{n+1}$ with $w_t^\top e_0 = 1$ (i.e., $w_t = (1, y^{(t)})$ with $y^{(t)} \in \mathbb{F}_2^n$) such that:
   - for every $v \in [n]$, there exists $t \in \{0, \dots, c\}$ with $w_t^\top e_v = y^{(t)}_v = 0$; and
   - for every $\{u, v\} \in E$, there exists $t \in \{0, \dots, c\}$ with $w_t^\top f_{uv} = 1 + y^{(t)}_u + y^{(t)}_v = 0$ in $\mathbb{F}_2$, i.e., $y^{(t)}_u \neq y^{(t)}_v$.

   Associating each vertex $v \in [n]$ with the color vector $\chi(v) := (y^{(0)}_v, \dots, y^{(c)}_v) \in \mathbb{F}_2^{c+1}$, the first condition states precisely that $\chi(v) \in \mathbb{F}_2^{c+1} \setminus \{1^{c+1}\}$ (a set of exactly $2^{c+1} - 1$ colors), and the second condition states precisely that $\chi(u) \neq \chi(v)$ for every edge $\{u, v\} \in E$. This is a bijection between valid tuples $(w_0, \dots, w_c)$ and proper $(2^{c+1} - 1)$-colorings of $G$.

Combining steps 1–4, for every fixed $c \ge 1$ and every simple graph $G$ with $E(G) \neq \emptyset$:
$$\kappa(M(G)) \le c \iff \chi(G) \le 2^{c+1} - 1.$$

**Completing the reductions:**
- For any fixed $c \ge 1$, set $q := 2^{c+1} - 1 \ge 3$. Graph $q$-Colorability is $\mathrm{NP}$-complete (Karp 1972; Garey–Johnson GT4), and remains $\mathrm{NP}$-complete when restricted to simple graphs with $E \neq \emptyset$ and no isolated vertices (and for $q = 3$, even to connected simple planar graphs, so $m \le 3n - 6$ and $k \le 4r$). The polynomial-time map $G \mapsto A(G)$ reduces $q$-Colorability to $\mathrm{BIN\text{-}COMP}_{\le c}$.
- For $c = 1$, $q = 3$ and $\kappa(M(G)) \ge 1$ (since $M(G)$ is dependent), so $\kappa(M(G)) = 1 \iff \chi(G) \le 3$. Thus $\mathrm{BIN\text{-}COMP}_{= 1}$ is $\mathrm{NP}$-complete (even for simple, connected binary matroids with $k \le 4r$).
- For $c \ge 2$, setting $G' := G \sqcup K_{2^c}$ gives $\chi(G') = \max(\chi(G), 2^c)$. Since $2^c - 1 < 2^c \le 2^{c+1} - 1$, we have $\kappa(M(G')) \ge c$ always, and $\kappa(M(G')) = c \iff \chi(G) \le 2^{c+1} - 1$. Thus $\mathrm{BIN\text{-}COMP}_{= c}$ is $\mathrm{NP}$-hard for every fixed $c \ge 2$ (and in $\mathrm{DP}$; indeed $\mathrm{NP}$-complete under the promise $\kappa(M) \ge c$). $\square$

### Corollary 2.1 (No `P` or `coNP` Characterization)

1. Unless $\mathrm{P} = \mathrm{NP}$, there is no polynomial-time algorithm to decide whether a simple (even connected) binary matroid has complexity $1$ (or complexity $\le c$, for any fixed $c \ge 1$).
2. Unless $\mathrm{NP} = \mathrm{coNP}$, the class of simple binary matroids of complexity $1$ has no $\mathrm{coNP}$ characterization (i.e., no polynomial-time-verifiable certificate witnessing $\kappa(M) \neq 1$).

*(Also note: since the independence oracle of $M(G)$ is computable in polynomial time from $A(G)$, deciding $\kappa(M) = 1$ is $\mathrm{NP}$-hard for any class of matroids containing all simple binary matroids.)*

---

## Theorem 3 (Complete Cographic Characterization, Polynomial-Time Algorithm, and Refutation of `TR08-088` Claim B.1)

For a finite graph or multigraph $G = (V, E)$ (allowing loops and parallel edges), let $\mathcal{M}^*(G)$ denote its cographic matroid (whose ground set is $E$ and whose circuits are the minimal edge-cuts of $G$).

Then:
1. $\kappa(\mathcal{M}^*(G)) \le 1$ if and only if $\mathcal{M}^*(G)$ is **simple** — equivalently, $G$ has no bridges ($1$-edge-cuts) and no $2$-edge-cuts (equivalently, every non-loop edge $e = \{x, y\} \in E$ has local edge-connectivity $\lambda_G(x, y) \ge 3$).
2. $\kappa(\mathcal{M}^*(G)) = 1$ if and only if $\mathcal{M}^*(G)$ is simple and $G$ contains at least one non-loop edge.
3. Deciding whether $\kappa(\mathcal{M}^*(G)) = 1$ (given $G$) is in $\mathrm{P}$ (by checking whether $G$ has a non-loop edge and verifying $\lambda_G(x, y) \ge 3$ for every non-loop edge $e = \{x, y\} \in E$ via max-flow / Menger).
4. **Refutation of `TR08-088` Claim B.1 and its $K_{3,3}$ remark:** The "only if" direction of Claim B.1 (`regularity.tex`, lines 968–971) and the subsequent claim that $\mathcal{M}^*(K_{3,3})$ does not have complexity $1$ (lines 987–991) are **false**. Explicitly, $\kappa(\mathcal{M}^*(K_{3,3})) = 1$ (and likewise $\kappa(\mathcal{M}^*(K_4)) = 1$ and $\kappa(\mathcal{M}^*(K_3 \square K_2)) = 1$).

### Proof of Theorem 3

- **(1) ($\implies$):** As noted in the basic edge cases, any loop or parallel pair gives $\kappa(M) = \infty > 1$. Hence $\kappa(\mathcal{M}^*(G)) \le 1$ implies $\mathcal{M}^*(G)$ is simple (no $1$- or $2$-element minimal edge-cuts).
- **(1) ($\Longleftarrow$):** Suppose $\mathcal{M}^*(G)$ is simple, and fix any edge $e \in E$.
  - If $e$ is a self-loop, then $e$ belongs to no edge-cut of $G$ (it is a coloop of $\mathcal{M}^*(G)$), so $e \notin \mathrm{cl}_{\mathcal{M}^*(G)}(E \setminus \{e\})$; take $S_0 := E \setminus \{e\}$, $S_1 := \emptyset$.
  - Otherwise $e = \{x, y\}$ with $x \neq y$. Let $H$ be the connected component of $G$ containing $e$. Since $G$ has no $1$- or $2$-edge-cuts, every $x$–$y$ edge-cut in $H$ has size at least $3$, so every $x$–$y$ edge-cut in $H \setminus e$ has size at least $2$. By Menger's theorem (edge version), $H \setminus e$ contains two edge-disjoint $x$–$y$ paths $P_0$ and $P_1$. Partition $E \setminus \{e\}$ into $S_0 := E(P_0)$ and $S_1 := E \setminus (E(P_0) \cup \{e\})$; note that $E(P_1) \subseteq S_1$.
  - We claim $e \notin \mathrm{cl}_{\mathcal{M}^*(G)}(S_t)$ for both $t \in \{0, 1\}$. Indeed, suppose for contradiction that there is a circuit (minimal edge-cut) $C^*$ of $\mathcal{M}^*(G)$ with $e \in C^* \subseteq S_t \cup \{e\}$. Because $C^*$ is a minimal edge-cut of $H$ containing $e = \{x, y\}$, deleting $C^*$ must disconnect $x$ from $y$ in $H$ (if $x$ and $y$ remained in the same component of $H \setminus C^*$, then $C^* \setminus \{e\}$ would induce the exact same disconnection as $C^*$, contradicting minimality). Hence $C^*$ must contain at least one edge of $P_{1-t}$ (an $x$–$y$ path in $H$), contradicting $E(P_{1-t}) \subseteq E \setminus (S_t \cup \{e\})$.
  Thus $\kappa(\mathcal{M}^*(G)) \le 1$.
- **(2):** A cographic matroid $\mathcal{M}^*(G)$ is free ($\kappa = 0$) iff it has no circuits (minimal edge-cuts), iff every edge of $G$ is a self-loop. Combining with (1) gives (2).
- **(3):** Check in linear time that $G$ contains at least one non-loop edge; then for each non-loop edge $e = \{x, y\} \in E$, test whether $G \setminus e$ admits an integer $x$–$y$ flow of value $2$ with unit edge capacities (equivalently, two edge-disjoint $x$–$y$ paths) in polynomial time.
- **(4):** Claim B.1 of `TR08-088` erroneously equated $e \notin \mathrm{cl}_{\mathcal{M}^*(G)}(S)$ with global connectivity of $G \setminus (S \cup \{e\})$, whereas it requires only that the endpoints of $e$ remain connected in $G \setminus (S \cup \{e\})$ (since $S$ may contain an edge-cut *not* containing $e$). For $K_{3,3}$ (bipartition $\{0,1,2\} \sqcup \{3,4,5\}$) and any edge—by edge-transitivity, $e = \{0, 3\}$—the partition $S_0 = \{04, 14, 13, 15, 24\}$ and $S_1 = \{05, 25, 23\}$ contains the edge-disjoint $0$–$3$ paths $0\text{--}4\text{--}1\text{--}3$ and $0\text{--}5\text{--}2\text{--}3$ in $K_{3,3} \setminus \{0,3\}$, witnessing $\kappa(\mathcal{M}^*(K_{3,3})) = 1$ (since $K_{3,3}$ is $3$-edge-connected and has non-loop edges). Yet $K_{3,3} \setminus e$ has only $8 < 2(6 - 1) = 10$ edges, so it cannot be partitioned into two connected spanning subgraphs, refuting the "only if" direction of Claim B.1 and the $K_{3,3}$ remark of `TR08-088`. (By the same theorem, $\kappa(\mathcal{M}^*(K_4)) = 1$ with $6 < 7$ edges and $\kappa(\mathcal{M}^*(K_3 \square K_2)) = 1$ with $9 < 11$ edges.) $\square$

---

## Proposition 4 (Closure Properties and Separating Witnesses)

1. **Direct sums:** For any finite matroids $M_1, M_2$ on disjoint ground sets, $\kappa(M_1 \oplus M_2) = \max(\kappa(M_1), \kappa(M_2))$.
   *Proof:* For $e \in E(M_1)$ and any $S \subseteq E(M_1) \cup E(M_2)$, $\mathrm{cl}_{M_1 \oplus M_2}(S) = \mathrm{cl}_{M_1}(S \cap E(M_1)) \cup \mathrm{cl}_{M_2}(S \cap E(M_2))$, so $e \notin \mathrm{cl}_{M_1 \oplus M_2}(S) \iff e \notin \mathrm{cl}_{M_1}(S \cap E(M_1))$. (Elements of $E(M_2)$ can be assigned arbitrarily.) Symmetrically for $e \in E(M_2)$. $\square$

2. **Deletion (hereditary):** If $M$ has $\kappa(M) \le c$ and $e' \in E(M)$, then $\kappa(M \setminus e') \le c$.
   *Proof:* Restrict any valid partition of $E(M) \setminus \{e\}$ to $(E(M) \setminus \{e'\}) \setminus \{e\}$; closure only shrinks upon removing elements. $\square$

3. **Series extensions:** If $M$ is loopless with $\kappa(M) \le 1$ and $M'$ is obtained by replacing $e \in E(M)$ with a series pair $\{e, e'\}$ (so $\{e, e'\}$ is a $2$-cocircuit of $M'$, and $M' / e' = M$), then $\kappa(M') \le 1$.
   *Proof:*
   - At $e$: let $S_0 = \{e'\}$ and $S_1 = E(M) \setminus \{e\}$. Since $e$ is not a loop of $M$, $\{e, e'\}$ is not a circuit of $M'$ (otherwise contracting $e'$ would make $e$ a loop in $M$), so $e \notin \mathrm{cl}_{M'}(\{e'\})$. Since $\{e, e'\}$ is a cocircuit of $M'$, by circuit-cocircuit orthogonality no circuit of $M'$ contains $e$ without containing $e'$, so $e \notin \mathrm{cl}_{M'}(S_1)$. By symmetry, complexity $\le 1$ also holds at $e'$.
   - At $x \in E(M) \setminus \{e\}$: take a partition $E(M) \setminus \{x\} = S_0 \sqcup S_1$ witnessing $\kappa(M) \le 1$ at $x$, with $e \in S_0$ w.l.o.g., and set $S_0' := S_0 \cup \{e'\}$, $S_1' := S_1$. If $x \in \mathrm{cl}_{M'}(S_t')$, there is a circuit $C'$ of $M'$ with $x \in C' \subseteq S_t' \cup \{x\}$. If $t = 1$, then $e, e' \notin C'$, so $C'$ is a circuit of $M$ in $S_1 \cup \{x\}$, contradicting $x \notin \mathrm{cl}_M(S_1)$. If $t = 0$, by orthogonality with $\{e, e'\}$, either $e, e' \notin C'$ (giving a circuit of $M$ in $S_0 \cup \{x\}$) or $\{e, e'\} \subseteq C'$ (giving a circuit $C' \setminus \{e'\}$ of $M = M' / e'$ in $S_0 \cup \{x\}$), contradicting $x \notin \mathrm{cl}_M(S_0)$ in either case. $\square$

4. **NOT closed under contraction or minors (no excluded-minor characterization):** Let $F_7 = \{e_1, \dots, e_7\} = \mathbb{F}_2^3 \setminus \{0\}$ be the Fano matroid, and let $F_7^{\mathrm{ser}}$ be the $14$-element, rank-$10$ binary matroid in $\mathbb{F}_2^{10} = \mathbb{F}_2^3 \oplus \mathbb{F}_2^7$ with columns $v_i := (e_i, u_i)$ and $v_i' := (0, u_i)$ for $i = 1, \dots, 7$, where $u_1, \dots, u_7$ is the standard basis of $\mathbb{F}_2^7$. Then $F_7^{\mathrm{ser}}$ is simple, connected, and satisfies $\kappa(F_7^{\mathrm{ser}}) = 1$, while its contraction minor $F_7^{\mathrm{ser}} / \{v_1', \dots, v_7'\} \cong F_7$ has $\kappa(F_7) = 2$.
   *Proof:*
   - The $14$ vectors are nonzero and pairwise distinct, so $F_7^{\mathrm{ser}}$ is simple; it has rank $10 < 14$, so it is dependent and $\kappa(F_7^{\mathrm{ser}}) \ge 1$.
   - For each $i \in [7]$, pick any $y_i \in \mathbb{F}_2^3$ with $y_i^\top e_i = 1$. At $v_i$, the functionals $w_0 = (y_i, 0)$ and $w_1 = (0, u_i)$ satisfy $w_0^\top v_i = w_1^\top v_i = 1$, $w_0^\top v_i' = 0$, and $w_1^\top x = 0$ for all $x \notin \{v_i, v_i'\}$. At $v_i'$, the functionals $w_0' = (y_i, u_i)$ and $w_1' = (0, u_i)$ satisfy $(w_0')^\top v_i' = (w_1')^\top v_i' = 1$, $(w_0')^\top v_i = y_i^\top e_i + 1 = 0$, and $(w_1')^\top x = 0$ for all $x \notin \{v_i, v_i'\}$. By Theorem 1(5), $\kappa(F_7^{\mathrm{ser}}) = 1$.
   - (More generally, replacing every element of *any* simple matroid $M$ by a series pair yields a matroid $M'$ with $\kappa(M') \le 1$ that contains $M$ as a contraction minor.)
   - Quotienting $\mathbb{F}_2^{10}$ by $\mathrm{span}\{v_1', \dots, v_7'\} = \{0\} \times \mathbb{F}_2^7$ maps $v_i \mapsto e_i$, so $F_7^{\mathrm{ser}} / \{v_1', \dots, v_7'\} \cong F_7$. By item (5) below, $\kappa(F_7) = 2$.
   - Connectedness: every circuit $C$ of $F_7$ lifts to the circuit $\{v_i, v_i' : i \in C\}$ of $F_7^{\mathrm{ser}}$; since any two elements of $F_7$ lie in a common $3$-circuit (line), any two elements of $F_7^{\mathrm{ser}}$ lie in a common $6$-circuit. $\square$

5. **NOT closed under duality:** The dual Fano matroid $F_7^*$ has $\kappa(F_7^*) = 1$, while the Fano matroid $F_7$ has $\kappa(F_7) = 2$.
   *Proof:*
   - For $F_7 = \mathbb{F}_2^3 \setminus \{0\}$ and any $v \in F_7$, every hyperplane $H$ of $F_7$ avoiding $v$ consists of $3$ points (a $2$-dimensional subspace minus $0$), and any two distinct such hyperplanes share exactly $1$ point (their $1$-dimensional intersection minus $0$). Thus $|H_0 \cup H_1| \le 3 + 3 - 1 = 5 < 6 = |F_7 \setminus \{v\}|$, so $\kappa(F_7) \ge 2$ by Theorem 1(2). Conversely, for $v = (1,1,1)$ (and by $\mathrm{GL}_3(\mathbb{F}_2)$-transitivity for all $v \in F_7$), the three functionals $w_0 = (1,0,0), w_1 = (0,1,0), w_2 = (0,0,1)$ satisfy $w_t^\top v = 1$ and every $u \in F_7 \setminus \{v\}$ has some coordinate equal to $0$, so $\kappa(F_7) = 2$.
   - For $F_7^*$: the matrix $M(C_3) = [I_4 \mid B]$ with
     $$B = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}$$
     has orthogonal complement generated by $[B^\top \mid I_3]$, whose $7$ columns are all $7$ nonzero vectors of $\mathbb{F}_2^3$, so $M(C_3)^* \cong F_7$ and hence $M(C_3) \cong F_7^*$. Since $\chi(C_3) = 3$, Theorem 2 gives $\kappa(F_7^*) = \kappa(M(C_3)) = 1$. $\square$

6. **Infinitely many non-regular (neither graphic nor cographic) simple connected binary matroids of complexity $1$:** For every integer $t \ge 1$, the matroid $M(C_{2t+1})$ from Theorem 2 is simple, connected, binary, has complexity $1$ (since $\chi(C_{2t+1}) = 3$), and contains $M(C_3) \cong F_7^*$ as a minor (hence is non-regular, and in particular neither graphic nor cographic).
   *Proof:* For $t \ge 2$, label $V(C_{2t+1}) = \{1, \dots, 2t+1\}$ with edges $f_{i, i+1}$ ($1 \le i \le 2t$) and $f_{2t+1, 1}$. Consider the minor $N := (M(C_{2t+1}) / \{f_{2t-1, 2t}, f_{2t, 2t+1}\}) \setminus \{e_{2t}, e_{2t+1}\}$. Note that $f_{2t-1, 2t} = e_0 + e_{2t-1} + e_{2t}$ and $f_{2t, 2t+1} = e_0 + e_{2t} + e_{2t+1}$ are linearly independent, and modulo their span we have (using $\mathbb{F}_2$ arithmetic):
   $$e_{2t} \equiv e_0 + e_{2t-1}, \qquad e_{2t+1} \equiv e_0 + e_{2t} \equiv e_{2t-1},$$
   so $f_{2t+1, 1} = e_0 + e_{2t+1} + e_1 \equiv e_0 + e_{2t-1} + e_1 = f_{2t-1, 1}$, while all other remaining vectors ($e_0, e_1, \dots, e_{2t-1}, f_{1,2}, \dots, f_{2t-2, 2t-1}$) have zero entries in coordinates $2t, 2t+1$ and remain linearly independent in the quotient (projecting onto coordinates $\{0, 1, \dots, 2t-1\}$ gives an exact isomorphism!). Thus $N \cong M(C_{2t-1})$. Repeating $t - 1$ times yields $M(C_3) \cong F_7^*$ as a minor. Since regular (hence graphic and cographic) matroids are minor-closed and exclude $F_7^*$, $M(C_{2t+1})$ is neither graphic nor cographic. $\square$

7. **A regular complexity-$1$ matroid that is neither graphic nor cographic:** The matroid $R_{10}$, represented over $\mathbb{F}_2$ by $[I_5 \mid D]$ where column $d_j = e_j + e_{j+1} + e_{j+2}$ (indices mod $5$, $j \in \{1, \dots, 5\}$), is classically regular and neither graphic nor cographic (Seymour 1980; Oxley, §13.1), and satisfies $\kappa(R_{10}) = 1$.
   *Proof:* $R_{10}$ is dependent ($r = 5 < 10 = |E|$), so $\kappa(R_{10}) \ge 1$.
   - At $e_1$: take $w_0 = e_1 + e_2$ and $w_1 = e_1 + e_5$. Then $w_0^\top e_1 = w_1^\top e_1 = 1$; on $e_2, e_3, e_4, e_5$, at least one of $w_0^\top, w_1^\top$ is $0$; on the columns of $D$, $w_0^\top d_1 = 0$, $w_1^\top d_2 = 0$, $w_0^\top d_3 = 0$, $w_1^\top d_4 = 0$, $w_0^\top d_5 = 0$. By cyclic symmetry of indices mod $5$, $\kappa \le 1$ at every $e_j$ ($j \in \{1, \dots, 5\}$).
   - At $d_1 = e_1 + e_2 + e_3$: take $w_0 = e_1$ and $w_1 = e_3$. Then $w_0^\top d_1 = w_1^\top d_1 = 1$; on every $e_j$, at least one of $w_0^\top, w_1^\top$ is $0$; on the remaining columns of $D$, $w_0^\top d_2 = w_0^\top d_3 = 0$ and $w_1^\top d_4 = w_1^\top d_5 = 0$. By cyclic symmetry, $\kappa \le 1$ at every $d_j$.
   Hence $\kappa(R_{10}) = 1$. $\square$

---

## Theorem 4 (Every Simple Regular Matroid Has Complexity $\le 1$)

**Lemma 4.1 (Generalized Parallel Connection Closure).** Let $M_1, M_2$ be simple binary matroids represented by column sets $E_1 \subseteq V_1$ and $E_2 \subseteq V_2$ over $\mathbb{F}_2$ such that $W := V_1 \cap V_2$ has dimension $d \in \{0, 1, 2\}$ and $E_1 \cap W = E_2 \cap W = T := W \setminus \{0\}$ (so $T = \emptyset$ for $d = 0$; $T = \{p\}$ for $d = 1$; $T = \{a, b, c\}$ with $a + b + c = 0$ for $d = 2$). Embed $V_1$ and $V_2$ into the amalgamated $\mathbb{F}_2$-vector space $V := (V_1 \oplus V_2) / \{(w, w) : w \in W\}$ (identifying $V_1 \cap V_2 = W$), and let $P$ be the simple binary matroid represented by $E := E_1 \cup E_2 \subseteq V$. If $\kappa(M_1) \le 1$ and $\kappa(M_2) \le 1$, then $\kappa(P) \le 1$.

*Proof of Lemma 4.1.* Fix any $e \in E$. Note that addition and subtraction coincide over $\mathbb{F}_2$, and that $V_1 \cap V_2 = W$ inside $V$ (since $(v_1, 0) - (0, v_2) \in \{(w, w) : w \in W\} \iff v_1 = v_2 \in W$).

- **Case A: $e \in E_1 \setminus T$** (the case $e \in E_2 \setminus T$ is symmetric).
  Since $\kappa(M_1) \le 1$, partition $E_1 \setminus \{e\} = S_0 \sqcup S_1$ with $e \notin \mathrm{span}(S_0)$ and $e \notin \mathrm{span}(S_1)$. Because $|T| \in \{0, 1, 3\}$, swapping $S_0$ and $S_1$ if necessary ensures $|S_0 \cap T| = 0$ ($d = 0$), $|S_0 \cap T| = 1$ ($d = 1$), or $|S_0 \cap T| \ge 2$ ($d = 2$). In every case, $S_0 \cap T$ spans $W$ (for $d = 2$, any two distinct nonzero vectors in the $2$-dimensional space $W$ are linearly independent and hence span $W$). Set
  $$S_0' := S_0 \cup (E_2 \setminus T), \qquad S_1' := S_1.$$
  Clearly $S_0' \sqcup S_1' = E \setminus \{e\}$. We have $e \notin \mathrm{span}(S_1')$ since $S_1' = S_1$. If $e \in \mathrm{span}(S_0')$, write $e = s_0 + r_0$ with $s_0 \in \mathrm{span}(S_0) \subseteq V_1$ and $r_0 \in \mathrm{span}(E_2 \setminus T) \subseteq V_2$. Then $r_0 = e + s_0 \in V_1 \cap V_2 = W \subseteq \mathrm{span}(S_0)$, whence $e = s_0 + r_0 \in \mathrm{span}(S_0)$, a contradiction.

- **Case B: $e \in T$** (so $d \in \{1, 2\}$).
  Choose partitions $E_1 \setminus \{e\} = S_0 \sqcup S_1$ and $E_2 \setminus \{e\} = R_0 \sqcup R_1$ witnessing $\kappa(M_1) \le 1$ and $\kappa(M_2) \le 1$ at $e$.
  - If $d = 1$ ($T = \{e\}$), set $S_0' := S_0 \cup R_0$ and $S_1' := S_1 \cup R_1$, which partition $E \setminus \{e\}$. If $e = s + r$ with $s \in \mathrm{span}(S_t)$ and $r \in \mathrm{span}(R_t)$, then $r = e + s \in V_1 \cap V_2 = W = \{0, e\}$; $r = 0$ gives $e = s \in \mathrm{span}(S_t)$ and $r = e$ gives $e \in \mathrm{span}(R_t)$, both contradictions.
  - If $d = 2$ ($T = \{e, b, c\}$ with $e = b + c$), neither $S_0$ nor $S_1$ can contain both $b$ and $c$ (otherwise $e = b + c \in \mathrm{span}(S_t)$); swapping $S_0, S_1$ if needed gives $b \in S_0, c \in S_1$. Similarly, swapping $R_0, R_1$ if needed gives $b \in R_0, c \in R_1$. Set $S_0' := S_0 \cup R_0$ and $S_1' := S_1 \cup R_1$; since $S_0 \cap T = R_0 \cap T = \{b\}$ and $S_1 \cap T = R_1 \cap T = \{c\}$, these form a partition of $E \setminus \{e\}$. If $e = s + r$ with $s \in \mathrm{span}(S_0)$ and $r \in \mathrm{span}(R_0)$, then $r = e + s \in V_1 \cap V_2 = W = \{0, e, b, c\}$:
    - $r = 0 \implies e = s \in \mathrm{span}(S_0)$, contradiction;
    - $r = e \implies e \in \mathrm{span}(R_0)$, contradiction;
    - $r = c \implies c \in \mathrm{span}(R_0)$, and since $b \in R_0$, $e = b + c \in \mathrm{span}(R_0)$, contradiction;
    - $r = b \implies s = e + b = c \in \mathrm{span}(S_0)$, and since $b \in S_0$, $e = b + c \in \mathrm{span}(S_0)$, contradiction.
    The argument for $S_1'$ is identical with $b$ and $c$ interchanged.

Thus $\kappa(P) \le 1$. $\square$

**Theorem 4.** Every finite simple regular matroid $M$ satisfies $\kappa(M) \le 1$ (and hence $\kappa(M) = 1$ whenever $M$ is dependent).

*Proof.* We proceed by strong induction on $|E(M)|$. If $|E(M)| \le 1$, then $M$ is free (since $M$ is simple) and $\kappa(M) = 0 \le 1$. If $M$ is graphic, then $\kappa(M) \le 1$ by `TR08-088` Lemma 2.4 (`lem:graphicisone`); if $M$ is cographic, then $\kappa(M) \le 1$ by Theorem 3; if $M \cong R_{10}$, then $\kappa(M) = 1$ by Proposition 4(7).

Otherwise, by Seymour's regular matroid decomposition theorem (Seymour 1980, (14.3)), $M = M_1 \oplus_k M_2$ for some $k \in \{1, 2, 3\}$, where $M_1, M_2$ are regular matroids with $|E(M_1)|, |E(M_2)| < |E(M)|$ sharing separator $T := E(M_1) \cap E(M_2)$:
- for $k = 1$, $T = \emptyset$ ($|E(M_i)| \ge 1$);
- for $k = 2$, $T = \{p\}$ is neither a loop nor a coloop of $M_1$ or $M_2$ ($|E(M_i)| \ge 3$);
- for $k = 3$, $T = \{a, b, c\}$ is a $3$-circuit containing no cocircuit of $M_1$ or $M_2$ ($|E(M_i)| \ge 7$).

In all three cases, $M$ has ground set $(E(M_1) \setminus T) \sqcup (E(M_2) \setminus T)$ and cycle space (over $\mathbb{F}_2$)
$$\mathscr{Z}(M) = \{D_1 \triangle D_2 : D_i \in \mathscr{Z}(M_i),\; D_1 \cap T = D_2 \cap T\}.$$
Choose binary representations of $M_1$ in an $\mathbb{F}_2$-vector space $V_1$ and of $M_2$ in $V_2$. Since $T$ has identical linear dependencies in $M_1$ and $M_2$, identify $\mathrm{span}_{V_1}(T)$ and $\mathrm{span}_{V_2}(T)$ as a common subspace $W$ of dimension $d = k - 1 \in \{0, 1, 2\}$ (so $W \setminus \{0\} = T$), and form the amalgamated space $V = (V_1 \oplus V_2) / \{(w, w) : w \in W\}$. For any $D_1 \subseteq E(M_1) \setminus T$ and $D_2 \subseteq E(M_2) \setminus T$,
$$\sum_{x \in D_1} x + \sum_{y \in D_2} y = 0 \text{ in } V \iff \sum_{x \in D_1} x = \sum_{y \in D_2} y \in W \iff \exists S \subseteq T : D_1 \cup S \in \mathscr{Z}(M_1) \land D_2 \cup S \in \mathscr{Z}(M_2)$$
(using $W = \{\sum_{t \in S} t : S \subseteq T\}$; for $k = 3$ and any $S \subseteq T$, $\sum_{t \in S} t = \sum_{t \in T \setminus S} t$ because $a + b + c = 0$). Hence the vectors $(E(M_1) \setminus T) \sqcup (E(M_2) \setminus T)$ in $V$ represent $M$ exactly.

Next, verify simplicity of the components after removing any duplicate vectors in $W$:
- For each $i \in \{1, 2\}$, $M_i|_{E(M_i) \setminus T} = M|_{E(M_i) \setminus T}$ (setting $D_{3-i} = \emptyset$ and $S = \emptyset$), so $E(M_i) \setminus T$ contains no loops and no parallel pairs.
- Every element of $T$ is nonzero and distinct from the other elements of $T$.
- Thus any parallel pair in $M_i$ consists of a unique $x \in E(M_i) \setminus T$ having the same vector as some $t \in T$. Moreover, no $t \in T$ can have a parallel copy $x_1 \in E(M_1) \setminus T$ *and* a parallel copy $x_2 \in E(M_2) \setminus T$, because then $\{x_1, t\} \triangle \{x_2, t\} = \{x_1, x_2\}$ would be a $2$-cycle in $M$, contradicting simplicity of $M$.

For each $i \in \{1, 2\}$, obtain $M_i'$ from $M_i$ by deleting every $t \in T$ that has a parallel element $x \in E(M_i) \setminus T$ (keeping $x$ at the vector $t \in W$). Each $M_i'$ is **simple** (all loops and parallel pairs eliminated), **regular** (a deletion minor of the regular matroid $M_i$), satisfies $|E(M_i')| \le |E(M_i)| < |E(M)|$, and its vector set $E_i' \subseteq V_i$ satisfies $E_i' \cap W = T$. Moreover, because no $t \in T$ has parallel copies in both $E(M_1) \setminus T$ and $E(M_2) \setminus T$, the ground set $(E(M_1) \setminus T) \sqcup (E(M_2) \setminus T)$ of $M$ embeds injectively into $E_1' \cup E_2' \subseteq V$, so $M$ is isomorphic to a restriction (deletion minor) of the simple binary matroid $P$ on $E_1' \cup E_2'$.

By the inductive hypothesis, $\kappa(M_1') \le 1$ and $\kappa(M_2') \le 1$. By Lemma 4.1, $\kappa(P) \le 1$. Since complexity $\le 1$ is closed under deletion (Proposition 4(2)), $\kappa(M) \le 1$. $\square$

**Corollary 4.2 (Local Testability of Simple Regular Matroid Freeness).** Combining Theorem 4 with Lemma 2.5 (`lem:oneistestable`) of `TR08-088` (`arXiv:0809.2378v1`), for every finite dependent simple regular matroid $M$ on $k$ elements, the property $\mathcal{F}_M$ of being $M$-free is locally testable with $k$ queries and one-sided error (extending `TR08-088` Theorem 1.1 from graphic matroids to all simple regular matroids).

---

## Remaining Boundary Question (Explicitly Not Claimed Here)

Together, Theorems 2, 3, and 4 show that every simple **regular** matroid has complexity $\le 1$ (no hardness there), whereas deciding complexity $1$ for simple **binary** matroids is $\mathrm{NP}$-complete (even for connected matroids of rank $n + 1$ and size $1 + n + m$, all of whose non-bipartite instances contain $F_7^*$ as a minor). The exact complexity of deciding $\kappa(M) = 1$ for intermediate minor-closed classes—such as simple **$\mathbb{F}_2$-representable matroids excluding $F_7$** (or excluding $F_7^*$ — note $M(G)$ contains $F_7^*$ when $G$ is non-bipartite, while whether $M(G)$ excludes $F_7$ is not analyzed here)—and characterizing complexity-$1$ matroids over $\mathbb{F}_p$ ($p \ge 3$) are left open.

