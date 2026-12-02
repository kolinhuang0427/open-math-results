# NP-Completeness of $\mathsf{BC}(\perp, \mathrm{FO}) \vee \mathsf{BC}(\perp, \mathrm{FO})$ Model Checking under Strict Semantics

## 1. Definitions and Statement

We follow the exact syntax and **strict** team semantics of Durand, Kontinen, de Rugy-Altherre, and Väänänen (`arXiv:1503.01144v3`, `12_aug_2021_arxiv.tex` `L337–366`, `L513–520`). Over a finite structure $\mathfrak{A}$ with domain $A$ and a team $X \subseteq A^V$ (a finite set of assignments $s \colon V \to A$):

- **First-order literals (`L340`, flat `L355`):** $\mathfrak{A} \models_X \alpha$ iff $\mathfrak{A} \models_s \alpha$ for all $s \in X$ (empty team $X = \emptyset$ satisfies every first-order formula).
- **Conjunction (`L342`):** $\mathfrak{A} \models_X \psi \wedge \theta$ iff $\mathfrak{A} \models_X \psi$ and $\mathfrak{A} \models_X \theta$.
- **Strict disjunction (`L348`):** $\mathfrak{A} \models_X \psi \vee \theta$ iff there exist **disjoint** subteams $Y, Z \subseteq X$ with $Y \cup Z = X$ and $Y \cap Z = \emptyset$ such that $\mathfrak{A} \models_Y \psi$ and $\mathfrak{A} \models_Z \theta$.
- **Conditional independence (`L365`):** $\mathfrak{A} \models_X \overline{x} \perp_{\overline{z}} \overline{y}$ iff for all $s, s' \in X$ with $s(\overline{z}) = s'(\overline{z})$, there exists $s'' \in X$ such that $s''(\overline{x}\overline{z}\overline{y}) = s(\overline{x}\overline{z}) s'(\overline{y})$. Equivalently, for every $\overline{a} \in X(\overline{z})$, the fiber $\{s(\overline{x}, \overline{y}) : s \in X,\, s(\overline{z}) = \overline{a}\}$ is a Cartesian product.

Fix the empty signature $\sigma = \emptyset$ and the $11$ variables $V = \{c_1, p_1, q_1, z_1, x_1, y_1, p_2, q_2, w_2, u_2, v_2\}$. Define the fixed formula $\phi := \phi_1 \vee \phi_2$, where
$$\phi_1 := \bigl((x_1 \perp_{z_1} y_1) \wedge (p_1 = c_1)\bigr) \vee (q_1 = c_1), \qquad \phi_2 := \bigl((u_2 \perp_{w_2} v_2) \wedge (p_2 = c_1)\bigr) \vee (q_2 = c_1).$$
By the inductive definition (`L513–520`), both $\phi_1$ and $\phi_2$ belong to $\mathsf{BC}(\perp, \mathrm{FO})$ (each uses one scalar conditional independence atom and two equality atoms).

> **Theorem 1.** Under strict semantics, the model-checking data-complexity problem for $\phi = \phi_1 \vee \phi_2$ (given $(\mathfrak{A}, X)$, decide $\mathfrak{A} \models_X^{\mathrm{strict}} \phi$) is **$\mathrm{NP}$-complete** (under both $\le_m^{\log}$ and $\le_m^p$).
>
> **Corollary (Open Question `L693`, `L1399`).** Assuming $\mathrm{NL} \neq \mathrm{NP}$ (indeed, assuming $\mathrm{P} \neq \mathrm{NP}$), Theorem 13 (`in NL` under lax semantics) **does not hold under strict semantics**.

---

## 2. Membership in $\mathrm{NP}$

Given a finite $\sigma$-structure $\mathfrak{A}$ and team $X$, $\mathfrak{A} \models_X^{\mathrm{strict}} \phi_1 \vee \phi_2$ holds iff there exist disjoint subsets $Y' \sqcup Y_1 \sqcup Z' \sqcup Z_2 = X$ such that:
1. $s(p_1) = s(c_1)$ for all $s \in Y'$, and $\mathfrak{A} \models_{Y'} x_1 \perp_{z_1} y_1$;
2. $s(q_1) = s(c_1)$ for all $s \in Y_1$;
3. $s(p_2) = s(c_1)$ for all $s \in Z'$, and $\mathfrak{A} \models_{Z'} u_2 \perp_{w_2} v_2$;
4. $s(q_2) = s(c_1)$ for all $s \in Z_2$.

A nondeterministic polynomial-time Turing machine guesses the four-way partition $(Y', Y_1, Z', Z_2)$ of $X$ (size $O(|X|)$ bits) and deterministically verifies all four conditions in $O(|X|^2)$ time by checking equality conditions on each tuple and grouping $Y'$ by $z_1$ (resp. $Z'$ by $w_2$) to verify the Cartesian product property on each fiber. Hence the problem lies in $\mathrm{NP}$.

---

## 3. $\mathrm{NP}$-Hardness via Deterministic Logspace Reduction from `3-SAT`

Let $\Phi = \bigwedge_{j=1}^m (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ be a `3-SAT` formula over variables $v_1, \dots, v_n$ ($n \ge 1, m \ge 1$). Write each literal $\ell_{j,r}$ as $(i, s)$ with $i \in \{1, \dots, n\}$ and $s \in \{T, F\}$ ($T$ for $v_i$, $F$ for $\neg v_i$). Let $d_{i,s} \ge 0$ be the total number of occurrences of literal $(i, s)$ in $\Phi$, and let $\mathrm{occ}(j, r) \in \{1, \dots, d_{i,s}\}$ be the $1$-based index of $(j, r)$ among all occurrences of $(i, s)$ in $\Phi$ in lexicographic order of $(j, r)$.

### 3.1 Domain $A$ and Team $X$

Choose pairwise distinct domain elements in $A$ consisting of:
- integers $\{0, 1, \dots, 3m\}$ (where $0$ and $1$ serve as Boolean flags, and $c_1 = 1$ on every assignment in $X$);
- Side-1 bucket keys $\mathsf{var}_i$ ($1 \le i \le n$), $\mathsf{cl}_j$ ($1 \le j \le m$), and distinct dummy keys $\mathsf{ban}^1_{i,s,a,b}$ ($1 \le i \le n,\, s \in \{T,F\},\, 0 \le a, b \le d_{i,s}$);
- Side-2 bucket keys $\mathsf{lit}_{i,s}$ ($1 \le i \le n,\, s \in \{T,F\}$) and distinct dummy keys $\mathsf{ban}^{2,a}_j, \mathsf{ban}^{2,b}_j, \mathsf{ban}^{2,e}_j$ ($1 \le j \le m$).

Note $|A| = O(n + m^2)$. We write each assignment $s \in X$ as a tuple $(c_1; p_1, q_1, z_1, x_1, y_1; p_2, q_2, w_2, u_2, v_2)$, always setting $s(c_1) = 1$, and encoding Side-1 and Side-2 roles via $(p_k, q_k) \in \{0,1\}^2$:
- $(1, 0)$ (**active**): must enter $Y'$ (resp. $Z'$), triggers independence pairs, cannot enter $Y_1$ (resp. $Z_2$);
- $(1, 1)$ (**witness**): allowed in $Y'$ or $Y_1$ (resp. $Z'$ or $Z_2$);
- $(0, 0)$ (**banned**): cannot enter $Y = Y' \sqcup Y_1$ (resp. $Z = Z' \sqcup Z_2$), hence **forced into $Z$** (resp. **forced into $Y$**).

Include in $X$ the following $O(n + m^2)$ pairwise distinct assignments:

1. **Variable-consistency tuples** (for each $i = 1, \dots, n$):
   $$\begin{aligned}
   \tau_i^T &:= (1;\, 1, 0, \mathsf{var}_i, 0, 0;\, 1, 0, \mathsf{lit}_{i,T}, 0, 0), \\
   \tau_i^F &:= (1;\, 1, 0, \mathsf{var}_i, 1, 1;\, 1, 0, \mathsf{lit}_{i,F}, 0, 0).
   \end{aligned}$$
2. **Clause gadgets** (for each $j = 1, \dots, m$):
   $$\begin{aligned}
   a_j &:= (1;\, 1, 0, \mathsf{cl}_j, 0, 0;\, 0, 0, \mathsf{ban}^{2,a}_j, 0, 0), \\
   b_j &:= (1;\, 1, 0, \mathsf{cl}_j, 1, 1;\, 0, 0, \mathsf{ban}^{2,b}_j, 0, 0), \\
   e_j &:= (1;\, 1, 1, \mathsf{cl}_j, 1, 0;\, 0, 0, \mathsf{ban}^{2,e}_j, 0, 0),
   \end{aligned}$$
   and for each $r \in \{1, 2, 3\}$ where $\ell_{j,r} = (i, s)$ has occurrence index $t = \mathrm{occ}(j, r) \in \{1, \dots, d_{i,s}\}$:
   $$w_{j,r} := (1;\, 1, 1, \mathsf{cl}_j, 0, 1;\, 1, 1, \mathsf{lit}_{i,s}, t, 0).$$
   (Since $(i, s, t)$ uniquely identifies $(j, r)$, all $w_{j,r}$ are pairwise distinct and distinct from $a_j, b_j, e_j$.)
3. **Fanout-$d_{i,s}$ forced-$Z$ grids** (for each $i \in \{1,\dots,n\}$, $s \in \{T,F\}$ with $d = d_{i,s} \ge 1$):
   - for each $t \in \{1, \dots, d\}$:
     $$e_{i,s,t} := (1;\, 0, 0, \mathsf{ban}^1_{i,s,t,t}, 0, 0;\, 1, 0, \mathsf{lit}_{i,s}, t, t),$$
     $$h_{i,s,t} := (1;\, 0, 0, \mathsf{ban}^1_{i,s,0,t}, 0, 0;\, 1, 1, \mathsf{lit}_{i,s}, 0, t);$$
   - for each $1 \le t \neq t' \le d$:
     $$g_{i,s,t,t'} := (1;\, 0, 0, \mathsf{ban}^1_{i,s,t,t'}, 0, 0;\, 1, 1, \mathsf{lit}_{i,s}, t, t').$$

**Logspace constructibility ($\le_m^{\log}$):** Every domain element and tuple in $X$ is determined by $O(\log(n+m))$-bit loop indices and linear counters scanning $\Phi$ to compute $d_{i,s}$ and $\mathrm{occ}(j, r)$. Thus $\Phi \mapsto (\mathfrak{A}, X)$ is computable in deterministic logarithmic space.

### 3.2 Correctness: $\Phi$ is satisfiable $\iff \mathfrak{A} \models_X^{\mathrm{strict}} \phi_1 \vee \phi_2$

**($\Rightarrow$) Completeness.** Suppose $I \colon \{v_1, \dots, v_n\} \to \{T, F\}$ satisfies $\Phi$. Define disjoint $Y', Y_1, Z', Z_2$ partitioning $X$ as follows (with $Y = Y' \sqcup Y_1$, $Z = Z' \sqcup Z_2$):
- Put all $a_j, b_j, e_j$ in $Y'$.
- Put $\tau_i^T \in Y'$ and $\tau_i^F \in Z'$ if $I(v_i) = T$; else put $\tau_i^F \in Y'$ and $\tau_i^T \in Z'$.
- Put $w_{j,r} \in Y'$ if $I(\ell_{j,r}) = T$, and $w_{j,r} \in Z'$ if $I(\ell_{j,r}) = F$ (so when $\tau_i^s \in Z'$, $w_{j,r} = (t, 0)$ enters $Z'$ to complete the $(d_{i,s}+1)\times(d_{i,s}+1)$ grid).
- Set $Y_1 = \emptyset$.
- For each literal $(i, s)$ with $d = d_{i,s} \ge 1$:
  - if $(i, s)$ is **false** under $I$ (so $\tau_i^s \in Z'$ and every $w_{j,r}$ for $(i, s)$ is in $Z'$), put all $e_{i,s,t}, g_{i,s,t,t'}, h_{i,s,t}$ into **$Z'$**;
  - if $(i, s)$ is **true** under $I$ (so $\tau_i^s \in Y$ and no $w_{j,r}$ for $(i, s)$ is in $Z$), put all $e_{i,s,t}, g_{i,s,t,t'}$ into **$Z'$** and all $h_{i,s,t}$ into **$Z_2$**.

Let us check all four conditions:
1. Every tuple in $Y'$ has $p_1 = 1 = c_1$. In $Y'$, each fiber $z_1 = \mathsf{var}_i$ is a singleton $\{\tau_i^T\}$ or $\{\tau_i^F\}$, and each fiber $z_1 = \mathsf{cl}_j$ projects on $(x_1, y_1)$ to the full $2 \times 2$ product $\{0, 1\} \times \{0, 1\}$ (since $a_j = (0,0)$, $b_j = (1,1)$, $e_j = (1,0)$, and at least one literal $\ell_{j,r}$ in clause $j$ is true under $I$, giving $w_{j,r} = (0,1) \in Y'$). Thus $\mathfrak{A} \models_{Y'} (x_1 \perp_{z_1} y_1) \wedge (p_1 = c_1)$.
2. Since $Y_1 = \emptyset$, $\mathfrak{A} \models_{Y_1} q_1 = c_1$ vacuously, so $\mathfrak{A} \models_Y^{\mathrm{strict}} \phi_1$.
3. Every tuple in $Z'$ has $p_2 = 1 = c_1$. In $Z'$, each fiber $w_2 = \mathsf{lit}_{i,s}$ has $(u_2, v_2)$-projection:
   - $\emptyset$ or singleton $\{(0,0)\}$ if $d_{i,s} = 0$;
   - $\{1, \dots, d\} \times \{1, \dots, d\}$ if $d \ge 1$ and $(i, s)$ is true under $I$;
   - $\{0, 1, \dots, d\} \times \{0, 1, \dots, d\}$ if $d \ge 1$ and $(i, s)$ is false under $I$.
   Each fiber is a Cartesian product, so $\mathfrak{A} \models_{Z'} (u_2 \perp_{w_2} v_2) \wedge (p_2 = c_1)$.
4. Every tuple $h_{i,s,t} \in Z_2$ has $q_2 = 1 = c_1$, so $\mathfrak{A} \models_{Z_2} q_2 = c_1$ and $\mathfrak{A} \models_Z^{\mathrm{strict}} \phi_2$.

Hence $\mathfrak{A} \models_X^{\mathrm{strict}} \phi_1 \vee \phi_2$.

**($\Leftarrow$) Soundness.** Conversely, suppose $X = Y \sqcup Z$, $Y = Y' \sqcup Y_1$, $Z = Z' \sqcup Z_2$ witness $\mathfrak{A} \models_X^{\mathrm{strict}} \phi_1 \vee \phi_2$.
1. **Forced membership:** Every $a_j, b_j, e_j$ has $(p_2, q_2) = (0, 0) \neq (1, 1) = (c_1, c_1)$, so none can lie in $Z' \cup Z_2 = Z$; hence $a_j, b_j, e_j \in Y$. Symmetrically, every $e_{i,s,t}, g_{i,s,t,t'}, h_{i,s,t}$ has $(p_1, q_1) = (0, 0)$, so all lie in $Z$.
2. **Clause satisfaction:** Since $a_j, b_j \in Y$ have $q_1 = 0 \neq c_1$, they cannot lie in $Y_1$, so $a_j, b_j \in Y'$. In fiber $z_1 = \mathsf{cl}_j$, $\mathfrak{A} \models_{Y'} x_1 \perp_{z_1} y_1$ applied to $(a_j, b_j)$ with $(x_1, y_1) = (0, 0)$ and $(1, 1)$ requires some tuple in $Y' \subseteq Y$ with $z_1 = \mathsf{cl}_j$ and $(x_1, y_1) = (0, 1)$. The only such tuples in $X$ are $w_{j,1}, w_{j,2}, w_{j,3}$, so for every $j \in \{1, \dots, m\}$, at least one $w_{j,r} \in Y$.
3. **Variable consistency:** For each $i \in \{1, \dots, n\}$, both $\tau_i^T, \tau_i^F$ have $q_1 = 0 \neq c_1$, so neither can lie in $Y_1$. They cannot both lie in $Y'$, because fiber $z_1 = \mathsf{var}_i$ of $X$ contains no tuple with $(x_1, y_1) = (0, 1)$. Hence $|\{\tau_i^T, \tau_i^F\} \cap Y| \le 1$.
4. **Literal propagation:** Suppose $w_{j,r} \in Y$ where $\ell_{j,r} = (i, s)$ has occurrence index $t = \mathrm{occ}(j, r) \in \{1, \dots, d_{i,s}\}$. We claim $\tau_i^s \in Y$. Otherwise $\tau_i^s \in Z$. Because both $\tau_i^s$ and $e_{i,s,t} \in Z$ have $q_2 = 0 \neq c_1$, neither lies in $Z_2$, so $\tau_i^s, e_{i,s,t} \in Z'$. Applying $\mathfrak{A} \models_{Z'} u_2 \perp_{w_2} v_2$ to $(e_{i,s,t}, \tau_i^s)$ in fiber $w_2 = \mathsf{lit}_{i,s}$ with $(u_2, v_2) = (t, t)$ and $(0, 0)$ yields a tuple in $Z' \subseteq Z$ with $w_2 = \mathsf{lit}_{i,s}$ and $(u_2, v_2) = (t, 0)$. The unique such tuple in $X$ is $w_{j,r}$, forcing $w_{j,r} \in Z$, contradicting $w_{j,r} \in Y$ since $Y \cap Z = \emptyset$.

Define $I(v_i) = T$ if $\tau_i^T \in Y$, and $I(v_i) = F$ otherwise. For every clause $j$, by (2) some $w_{j,r} \in Y$; by (4), its literal $(i, s)$ has $\tau_i^s \in Y$. If $s = T$ then $\tau_i^T \in Y$ so $I(v_i) = T$ satisfies $\ell_{j,r}$; if $s = F$ then $\tau_i^F \in Y$, so by (3) $\tau_i^T \notin Y$, hence $I(v_i) = F$ satisfies $\ell_{j,r} = \neg v_i$. Thus $I$ satisfies $\Phi$. $\blacksquare$
