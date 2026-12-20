# Refutation of Open Problem 4 of Wild (`arXiv:1411.6432v4` / *TCS* 658, 2017)

## Statement Settled

Marcel Wild, *"The joy of implications, aka pure Horn functions: mainly a survey"*, `arXiv:1411.6432v4` (*Theoretical Computer Science* **658**, 2017, pp. 264–292, `doi:10.1016/j.tcs.2016.03.018`), Expansion 15 (`The_joy_of_implications.tex` L1062):

> **Open Problem 4:** Let $c : \mathcal{P}(E) \to \mathcal{P}(E)$ have a distributive lattice $\mathcal{F}_c$ which is *not* a sublattice of $\mathcal{P}(E)$. Can one find an optimum base of $c$ in polynomial time?

Recall from §2.2.1 (`L185`) that an implicational base $\Sigma = \{A_1 \to B_1, \dots, A_t \to B_t\}$ of $c$ is *minimum* if $|\Sigma|$ is minimized over all bases equivalent to $c$, and *optimum* if its total size
$$
s(\Sigma) \;:=\; \sum_{i=1}^t \bigl(|A_i| + |B_i|\bigr)
$$
is minimized over all bases equivalent to $c$.

**Theorem (Answer: NO, unless $\mathrm{P} = \mathrm{NP}$).** Assuming $\mathrm{P} \neq \mathrm{NP}$, there is **no** polynomial-time algorithm that, given a closure operator $c : \mathcal{P}(E) \to \mathcal{P}(E)$ whose closure lattice $\mathcal{F}_c$ is distributive (in fact Boolean, $\mathcal{F}_c \cong \mathcal{P}(U)$, or non-Boolean distributive, $\mathcal{F}_c \cong \mathcal{P}(U) \times \mathbf{3}$) and **not** a sublattice of $\mathcal{P}(E)$ — even when $c$ also satisfies $c(\emptyset) = \emptyset$ and Wild's separation axiom $(T_0)$ — computes an optimum implicational base $\Sigma^*$ of $c$.

This hardness holds simultaneously under all three standard compact input representations of $c$:
1. an **implicational base** $\Sigma_0$ of $c$ (size $O(m + n)$),
2. the **meet-irreducibles / formal context** $M(\mathcal{F}_c)$ of $\mathcal{F}_c$ (size $O(nm)$), and
3. a **polynomial-time closure oracle** for $c : \mathcal{P}(E) \to \mathcal{P}(E)$ (polynomial in $|E|$).

Indeed, the same construction shows that even the associated optimization decision problem (*"is there an optimum base $\Sigma^*$ with $s(\Sigma^*) \le K$?"*) is $\mathrm{NP}$-hard (and minimizing $\sum |A_i|$ alone, or $\sum |B_i|$ alone, is equally $\mathrm{NP}$-hard).

*(Honest scope note: if the full closure system $\mathcal{F}_c$ itself — of size $2^n$ in our construction — were supplied explicitly as input, our reduction would no longer be polynomial-time in $|\mathcal{F}_c|$ because for our X3C operator dynamic programming over the closed sets computes a minimum cover $\gamma(U, \mathcal{S})$ in time $O(|\mathcal{F}_c|^2 |E|)$. In `arXiv:1411.6432v4` and the implicational-base optimization literature [Maier 1980; Ausiello–D'Atri–Saccà 1986; Wild 1994, 2000; Hammer–Kogan 1995; Boros et al. 2013; Adaricheva 2017; Meunier–Nourine–Vilmin 2026], optimizing $c$ takes a compact representation $\Sigma_0$, $M(\mathcal{F}_c)$, or a closure oracle.)*

---

## Proof (Polynomial-Time Reduction from Exact Cover by 3-Sets)

We reduce from **Exact Cover by 3-Sets (X3C)**, which is $\mathrm{NP}$-complete (Karp 1972; Garey–Johnson SP2):

- **Input:** a finite set $U = \{u_1, \dots, u_n\}$ with $n = 3q$ ($q \ge 1$), and a family $\mathcal{S} = \{S_1, \dots, S_m\}$ of distinct $3$-element subsets of $U$.
- **Question:** does $\mathcal{S}$ contain a subfamily $\mathcal{C} \subseteq \mathcal{S}$ of size $q$ that partitions $U$ (equivalently, covers $U$, since $|S_j| = 3$ and $|U| = 3q$)?

If $q = 1$ (check if $U \in \mathcal{S}$) or if $\bigcup_{j=1}^m S_j \neq U$ (answer `NO`), solve the instance immediately in polynomial time. Thus assume **$q \ge 2$** (so **$n = 3q \ge 6$**), the $S_j$ are pairwise distinct $3$-subsets of $U$, and $\bigcup_{j=1}^m S_j = U$ (which forces $m \ge q \ge 2$).

Define the **cover number** of $(U, \mathcal{S})$ by
$$
\gamma(U, \mathcal{S}) \;:=\; \min \Bigl\{ |C| : C \subseteq \mathcal{S},\; \bigcup_{S \in C} S = U \Bigr\}.
$$
Because every $S \in \mathcal{S}$ has size $3$ and $|U| = 3q$, we have $\gamma(U, \mathcal{S}) \ge q$, with **$\gamma(U, \mathcal{S}) = q$ if and only if $(U, \mathcal{S})$ is a `YES`-instance of X3C**.

### 1. Construction of $(E, c)$

Let $e_1, \dots, e_m, z$ be $m + 1$ fresh elements disjoint from $U$, and set
$$
E \;:=\; U \;\cup\; \{e_1, \dots, e_m\} \;\cup\; \{z\} \qquad (|E| = n + m + 1).
$$
Define the label map $A : E \to \mathcal{P}(U)$ by
$$
A(u_i) := \{u_i\} \;\;(i \in [n]), \qquad A(e_j) := S_j \;\;(j \in [m]), \qquad A(z) := U.
$$
Since $n \ge 6$, $|S_j| = 3$, and the $S_j$ are pairwise distinct, the map $A : E \to \mathcal{P}(U)$ is **injective**.

For each subset $T \subseteq U$, define
$$
X_T \;:=\; \{ x \in E : A(x) \subseteq T \},
$$
and set $\mathcal{F}_c := \{ X_T : T \subseteq U \}$. For any $Y \subseteq E$, write $T_Y := \bigcup_{y \in Y} A(y) \subseteq U$ (with $T_\emptyset = \emptyset$).

**Lemma 1 (Basic properties of $\mathcal{F}_c$ and $c$).**
1. $\mathcal{F}_c$ is a closure system on $E$ with closure operator $c(Y) = X_{T_Y}$ for all $Y \subseteq E$.
2. $c(\emptyset) = \emptyset$, and $c$ satisfies $(T_0)$: $c(\{x\}) \neq c(\{y\})$ for all distinct $x, y \in E$.
3. The map $T \mapsto X_T$ is a lattice isomorphism $(\mathcal{P}(U), \cap, \cup) \xrightarrow{\;\sim\;} (\mathcal{F}_c, \cap, \vee)$; hence $\mathcal{F}_c$ is Boolean and therefore **distributive**.
4. $\mathcal{F}_c$ is **not** a sublattice of $\mathcal{P}(E)$.

*Proof.*
1. $X_U = E \in \mathcal{F}_c$, and for any $T_1, T_2 \subseteq U$, $X_{T_1} \cap X_{T_2} = \{x \in E : A(x) \subseteq T_1 \text{ and } A(x) \subseteq T_2\} = X_{T_1 \cap T_2} \in \mathcal{F}_c$. For any $Y \subseteq E$ and $T \subseteq U$, we have $Y \subseteq X_T \iff (\forall y \in Y)\, A(y) \subseteq T \iff T_Y \subseteq T \iff X_{T_Y} \subseteq X_T$. Hence $c(Y) = X_{T_Y}$.
2. Since $|A(x)| \ge 1$ for all $x \in E$, $c(\emptyset) = X_\emptyset = \emptyset$. For any $x \in E$, $c(\{x\}) = X_{A(x)}$ satisfies $c(\{x\}) \cap U = A(x)$; because $A$ is injective, $c(\{x\}) \neq c(\{y\})$ for all $x \neq y$.
3. Since $X_T \cap U = T$ for every $T \subseteq U$, the map $T \mapsto X_T$ is a bijection satisfying $T_1 \subseteq T_2 \iff X_{T_1} \subseteq X_{T_2}$, hence a lattice isomorphism onto $(\mathcal{F}_c, \cap, \vee)$. Every Boolean lattice is distributive.
4. Since $m \ge 1$, pick $S_1 = \{u_a, u_b, u_c\} \in \mathcal{S}$. Then $X_{\{u_a\}}, X_{\{u_b\}}, X_{\{u_c\}} \in \mathcal{F}_c$, and $X_{\{u_a\}} \cup X_{\{u_b\}} \cup X_{\{u_c\}} = \{u_a, u_b, u_c\} = S_1$ (because $|A(e_j)| = 3 > 1$ and $|A(z)| = n > 1$). However, $e_1 \in X_{S_1} = c(S_1) = X_{\{u_a\}} \vee X_{\{u_b\}} \vee X_{\{u_c\}}$, so $S_1 \notin \mathcal{F}_c$. (In particular, at least one of $X_{\{u_a\}} \cup X_{\{u_b\}}$ or $(X_{\{u_a\}} \vee X_{\{u_b\}}) \cup X_{\{u_c\}}$ is outside $\mathcal{F}_c$ — concretely, $X_{\{u_a, u_b\}} = \{u_a, u_b\}$ and $X_{\{u_c\}} = \{u_c\}$ both lie in $\mathcal{F}_c$, yet $X_{\{u_a, u_b\}} \cup X_{\{u_c\}} = S_1 \notin \mathcal{F}_c$!) $\square$

**Lemma 2 (Polynomial-time compact representations of $c$).**
1. The implicational family
   $$
   \Sigma_0 \;:=\; \bigl\{ \{e_j\} \to S_j : j \in [m] \bigr\} \;\cup\; \bigl\{ S_j \to \{e_j\} : j \in [m] \bigr\} \;\cup\; \bigl\{ \{z\} \to U,\; U \to \{z\} \bigr\}
   $$
   is a base of $c$ of size $|\Sigma_0| = 2m + 2$ and total symbol count $s(\Sigma_0) = 8m + 2n + 2$, constructible in $O(n + m)$ time.
2. The set of meet-irreducibles of $\mathcal{F}_c$ is
   $$
   M(\mathcal{F}_c) \;=\; \bigl\{ X_{U \setminus \{u_i\}} : i \in [n] \bigr\} \;=\; \bigl\{ E \setminus \{x \in E : u_i \in A(x)\} : i \in [n] \bigr\},
   $$
   so the formal context $(E, M(\mathcal{F}_c), \in)$ has size $n \times (n + m + 1) = O(nm)$ and is constructible in $O(nm)$ time.
3. For any $Y \subseteq E$, $c(Y) = \{x \in E : A(x) \subseteq \bigcup_{y \in Y} A(y)\}$ is computable in $O(nm)$ time.

*Proof.*
1. Every rule $A' \to B'$ of $\Sigma_0$ satisfies $T_{B'} = T_{A'}$, hence $B' \subseteq X_{T_{A'}} = c(A')$, so $\Sigma_0$ is sound for $c$. Conversely, take any $Y \subseteq E$ and close $Y$ under $\Sigma_0$: applying $\{z\} \to U$ (if $z \in Y$) and $\{e_j\} \to S_j$ (for each $e_j \in Y$) yields all of $T_Y$; then applying $S_j \to \{e_j\}$ (for each $S_j \subseteq T_Y$) and $U \to \{z\}$ (if $T_Y = U$) yields all of $X_{T_Y} = c(Y)$. Thus $c(\Sigma_0, Y) = c(Y)$.
2. Under the isomorphism $T \mapsto X_T$, the meet-irreducibles of $\mathcal{P}(U)$ are precisely the $n$ coatoms $U \setminus \{u_i\}$ ($i \in [n]$).
3. Direct evaluation of the definition of $X_{T_Y}$. $\square$

---

### 2. Exact Classification of All Pseudoclosed Sets of $c$

Recall from `arXiv:1411.6432v4` §3.1 (`L309` & footnote): a subset $P \subseteq E$ is *quasiclosed* if for every $W \subseteq P$ with $c(W) \neq c(P)$ we have $c(W) \subseteq P$; it is *properly quasiclosed* if it is quasiclosed and $P \neq c(P)$; and it is *pseudoclosed* if it is inclusion-minimal among properly quasiclosed sets in its $\theta$-class $\{Q : c(Q) = c(P)\}$ — equivalently (`L309` footnote), if $P \neq c(P)$ and $c(P_0) \subseteq P$ for every pseudoclosed set $P_0 \subsetneq P$. Both characterizations are cross-checked exhaustively in `verify.py`.

**Lemma 3 (Complete list of pseudoclosed sets).** The pseudoclosed sets of $c$ are **precisely** the $2m + 2$ sets:
$$
\mathcal{P}_{\mathrm{pc}} \;=\; \bigl\{ \{e_j\} : j \in [m] \bigr\} \;\cup\; \bigl\{ S_j : j \in [m] \bigr\} \;\cup\; \bigl\{ \{z\},\; E \setminus \{z\} \bigr\}.
$$

*Proof.* We first verify that every set in $\mathcal{P}_{\mathrm{pc}}$ is pseudoclosed (using the inductive criterion $P \neq c(P)$ and $c(P_0) \subseteq P$ for all pseudoclosed $P_0 \subsetneq P$, equivalently $P$ properly quasiclosed and minimal in its $\theta$-class):
- $\{e_j\}$: $c(\{e_j\}) = S_j \cup \{e_j\} \neq \{e_j\}$, and its only proper subset is $\emptyset$, which is closed.
- $S_j$: $c(S_j) = S_j \cup \{e_j\} \neq S_j$, and every proper subset $R \subsetneq S_j$ has $|R| \le 2$ (containing no $e_{j'}$, no $z$, and no $S_{j'}$ since all $|S_{j'}| = 3$), so $c(R) = R$ is closed.
- $\{z\}$: $c(\{z\}) = E \neq \{z\}$, and its only proper subset is $\emptyset$, which is closed.
- $E \setminus \{z\}$: $c(E \setminus \{z\}) = E \neq E \setminus \{z\}$. For every $W \subseteq E \setminus \{z\}$ with $c(W) \neq E$, we have $T_W \subsetneq U = A(z)$, so $z \notin X_{T_W} = c(W)$, hence $c(W) \subseteq E \setminus \{z\}$. Thus $E \setminus \{z\}$ is properly quasiclosed. Moreover, **no** proper subset $Q \subsetneq E \setminus \{z\}$ with $c(Q) = E$ is quasiclosed: indeed, let $Q \subseteq E \setminus \{z\}$ be any quasiclosed set with $T_Q = U$.
  - For every $u_i \in U$, since $T_Q = U$, there exists $y \in Q$ with $u_i \in A(y)$. Because $z \notin Q$, we have $|A(y)| \le 3 < n = |U|$, so $c(\{y\}) = X_{A(y)} \neq E$. By quasiclosure of $Q$, $u_i \in A(y) \subseteq c(\{y\}) \subseteq Q$. Thus $U \subseteq Q$.
  - For every $j \in [m]$, since $S_j \subseteq U \subseteq Q$ and $|S_j| = 3 < n$, we have $c(S_j) = X_{S_j} \neq E$. By quasiclosure of $Q$, $e_j \in c(S_j) \subseteq Q$. Thus $\{e_1, \dots, e_m\} \subseteq Q$.
  - Hence $Q = E \setminus \{z\}$.

This proves simultaneously that $E \setminus \{z\}$ is pseudoclosed **and** that no other properly quasiclosed set $Q \subseteq E \setminus \{z\}$ has $c(Q) = E$.

Now let $Q \subseteq E$ be **any** pseudoclosed set, and put $T := T_Q \subseteq U$ (so $c(Q) = X_T$ and $Q \subsetneq X_T$). We analyze all possibilities for $T$:
- **Case $T = \emptyset$ or $T = \{u_i\}$:** $X_T = T$ has only closed subsets (all of size $\le 1$ in $U$), so no $Q \subsetneq X_T$ satisfies $c(Q) = X_T$.
- **Case $T = S_j$ ($j \in [m]$):** here $X_{S_j} = S_j \cup \{e_j\}$.
  - If $e_j \in Q$, then $\{e_j\} \subseteq Q$ is pseudoclosed with $c(\{e_j\}) = X_{S_j} \not\subseteq Q$ (since $Q \subsetneq X_{S_j}$), forcing $Q = \{e_j\}$.
  - If $e_j \notin Q$, then $Q \subseteq S_j$; since $T_Q = S_j$, this forces $Q = S_j$.
- **Case $T \notin \{\emptyset\} \cup \{\{u_i\} : i \in [n]\} \cup \{S_j : j \in [m]\} \cup \{U\}$:** we show $Q = X_T$ (contradicting $Q \subsetneq X_T$):
  - For every $u_i \in T$, since $T_Q = T$, there exists $y \in Q$ with $u_i \in A(y)$. Since $y \in X_T$ and $T \neq U$, we have $y \neq z$; since $T \neq S_j$ for all $j$, we have $A(y) \subsetneq T$, so $c(\{y\}) = X_{A(y)} \neq X_T$. By quasiclosure of $Q$, $u_i \in c(\{y\}) \subseteq Q$. Thus $T \subseteq Q$.
  - For every $e_j \in X_T$, we have $S_j = A(e_j) \subseteq T \subseteq Q$. Since $T \neq S_j$, we have $S_j \subsetneq T$, so $c(S_j) = X_{S_j} \neq X_T$. By quasiclosure of $Q$, $e_j \in c(S_j) \subseteq Q$.
  - Note $z \notin X_T$ since $T \neq U$. Hence $Q = X_T$, impossible.
- **Case $T = U$:** here $X_U = E$.
  - If $z \in Q$, then $\{z\} \subseteq Q$ is pseudoclosed with $c(\{z\}) = E \not\subseteq Q$ (since $Q \subsetneq E$), forcing $Q = \{z\}$.
  - If $z \notin Q$, then $Q \subseteq E \setminus \{z\}$ is quasiclosed with $T_Q = U$, which as proved above forces $Q = E \setminus \{z\}$.

Therefore $\mathcal{P}_{\mathrm{pc}}$ is the exact set of all pseudoclosed sets of $c$, and $|\Sigma_{GD}| = |\mathcal{P}_{\mathrm{pc}}| = 2m + 2$. $\square$

---

### 3. Exact Formula for the Optimum Base Size $s(\Sigma^*)$

Define the minimum cover size over $E \setminus \{z\}$:
$$
\gamma^*(U, \mathcal{S}) \;:=\; \min \bigl\{ |W| : W \subseteq E \setminus \{z\},\; T_W = U \bigr\}.
$$

**Lemma 4.** $\gamma^*(U, \mathcal{S}) = \gamma(U, \mathcal{S})$. In particular, $\gamma^*(U, \mathcal{S}) = q$ iff $(U, \mathcal{S})$ is a `YES`-instance of X3C.

*Proof.* Every cover $C \subseteq \mathcal{S}$ of $U$ gives $W := \{e_j : S_j \in C\} \subseteq E \setminus \{z\}$ with $|W| = |C|$ and $T_W = U$, so $\gamma^*(U, \mathcal{S}) \le \gamma(U, \mathcal{S})$. Conversely, take any $W \subseteq E \setminus \{z\}$ with $T_W = U$. For each $u_i \in W \cap U$, since $\bigcup_{j=1}^m S_j = U$, pick some $j(i) \in [m]$ with $u_i \in S_{j(i)}$, and replace $u_i$ by $e_{j(i)}$. This yields a subset $W' \subseteq \{e_1, \dots, e_m\}$ with $|W'| \le |W|$ and $T_{W'} = U$, corresponding to a cover of $U$ by at most $|W|$ sets in $\mathcal{S}$. Thus $\gamma(U, \mathcal{S}) \le \gamma^*(U, \mathcal{S})$. $\square$

**Theorem 5.** Every optimum implicational base $\Sigma^*$ of $c$ satisfies
$$
s(\Sigma^*) \;=\; 8m + 2 + 2\,\gamma(U, \mathcal{S}).
$$
Moreover, every left-optimum base satisfies $\sum |A_i| = 4m + 1 + \gamma(U, \mathcal{S})$, and every right-optimum base satisfies $\sum |B_i| = 4m + 1 + \gamma(U, \mathcal{S})$.

*Proof.*
**Upper bound.** Let $C \subseteq \mathcal{S}$ be a minimum cover of $U$ ($|C| = \gamma(U, \mathcal{S})$), and put $W_C := \{e_j : S_j \in C\} \subseteq E \setminus \{z\}$. Consider
$$
\Sigma_C \;:=\; \bigl\{ \{e_j\} \to S_j : j \in [m] \bigr\} \;\cup\; \bigl\{ S_j \to \{e_j\} : j \in [m] \bigr\} \;\cup\; \bigl\{ \{z\} \to W_C,\; W_C \to \{z\} \bigr\}.
$$
Every rule of $\Sigma_C$ is sound for $c$ (since $T_{W_C} = U = T_{\{z\}}$). For completeness, take any $Y \subseteq E$:
- If $z \in Y$: $\{z\} \to W_C$ adds $W_C$; then $\{e_j\} \to S_j$ for each $e_j \in W_C$ yields all of $U$; then $S_j \to \{e_j\}$ yields all of $\{e_1, \dots, e_m\}$, giving $E = c(Y)$.
- If $z \notin Y$: $\{e_j\} \to S_j$ yields all of $T_Y$; then $S_j \to \{e_j\}$ yields all $e_j$ with $S_j \subseteq T_Y$; if $T_Y = U$, then $W_C \subseteq X_U \setminus \{z\}$ is present, so $W_C \to \{z\}$ adds $z$, giving $E = c(Y)$. In all cases $c(\Sigma_C, Y) = X_{T_Y} = c(Y)$.

The total size of $\Sigma_C$ is
$$
s(\Sigma_C) \;=\; m(1 + 3) + m(3 + 1) + (1 + |W_C|) + (|W_C| + 1) \;=\; 8m + 2 + 2\,\gamma(U, \mathcal{S}),
$$
with $\sum |A_i| = 4m + 1 + \gamma(U, \mathcal{S})$ and $\sum |B_i| = 4m + 1 + \gamma(U, \mathcal{S})$.

**Lower bound.** Let $\Sigma^*$ be any optimum base of $c$. Deleting any vacuous rule $\emptyset \to \emptyset$ (which contributes $0$ to $s(\Sigma^*)$ and does not affect $c(\Sigma^*, -)$; note that since $c(\emptyset) = \emptyset$, no other rule can have empty premise) yields an optimum base with no empty premise. By Theorem 1(e) of `arXiv:1411.6432v4` (`L335`), this base is minimum, so by Lemma 3, $|\Sigma^*| = |\Sigma_{GD}| = 2m + 2$. By Theorem 1(b) (`L326`), for every pseudoclosed set $P \in \mathcal{P}_{\mathrm{pc}}$ there is a rule $(A_P \to B_P) \in \Sigma^*$ with $A_P \subseteq P$ and $A_P^\bullet = P$. Since $A \mapsto A^\bullet$ is a function, the premises $A_P$ are pairwise distinct as $P$ ranges over $\mathcal{P}_{\mathrm{pc}}$, so these $2m + 2$ rules constitute **all** of $\Sigma^*$. Note also that for every rule $(A_P \to B_P) \in \Sigma^*$, soundness forces $B_P \subseteq c(A_P) = c(P)$ (because $A_P \subseteq P \subseteq c(P)$ and $A_P^\bullet = P \implies c(A_P) = c(A_P^\bullet) = c(P)$).

We bound $|A_P|$ and $|B_P|$ for every $P \in \mathcal{P}_{\mathrm{pc}}$:
1. **$P = \{e_j\}$ ($j \in [m]$):** Since $\emptyset^\bullet = \emptyset \neq \{e_j\}$, we must have $A_P = \{e_j\}$ ($|A_P| = 1$). We claim $S_j \subseteq B_P$ (so $|B_P| \ge 3$). Suppose for contradiction that some $u \in S_j \setminus B_P$. Put $Y := \{e_j\} \cup B_P$. Since $B_P \subseteq c(\{e_j\}) = S_j \cup \{e_j\}$, we have $Y \subseteq (S_j \setminus \{u\}) \cup \{e_j\}$. No other rule $(A_{P'} \to B_{P'}) \in \Sigma^*$ ($P' \neq \{e_j\}$) has $A_{P'} \subseteq Y$:
   - if $P' = \{e_{j'}\}$ ($j' \neq j$), $e_{j'} \notin Y$;
   - if $P' = S_{j'}$, note $A_{P'} = S_{j'}$ (proved in item 2 below), and $S_{j'} \not\subseteq S_j \setminus \{u\}$ (since $|S_{j'}| = 3$ and $S_{j'} \neq S_j$ for $j' \neq j$, while $u \notin Y$);
   - if $P' = \{z\}$, $z \notin Y$;
   - if $P' = E \setminus \{z\}$, then $c(A_{P'}) = E \not\subseteq X_{S_j} \supseteq c(Y)$, so $A_{P'} \not\subseteq Y$.
   Hence $Y$ is closed under $\Sigma^*$, giving $c(\Sigma^*, \{e_j\}) = Y \not\ni u$, contradicting $u \in S_j \subseteq c(\{e_j\})$.

2. **$P = S_j$ ($j \in [m]$):** Every proper subset $R \subsetneq S_j$ is closed ($R^\bullet = R \neq S_j$), so $A_P = S_j$ ($|A_P| = 3$). We claim $e_j \in B_P$ (so $|B_P| \ge 1$). If $e_j \notin B_P$, then since $B_P \subseteq c(S_j) = S_j \cup \{e_j\}$, we have $S_j \cup B_P = S_j$. No other rule $(A_{P'} \to B_{P'}) \in \Sigma^*$ ($P' \neq S_j$) has $A_{P'} \subseteq S_j$ (no $e_{j'}$ or $z$ lies in $S_j$; no $S_{j'}$ with $j' \neq j$ lies in $S_j$; and $c(A_{E \setminus \{z\}}) = E \not\subseteq X_{S_j}$). Thus $c(\Sigma^*, S_j) = S_j \not\ni e_j$, contradicting $e_j \in c(S_j)$.

3. **$P = E \setminus \{z\}$:** We have $A_P \subseteq E \setminus \{z\}$ and $c(A_P) = c(A_P^\bullet) = c(E \setminus \{z\}) = E$, so $T_{A_P} = U$, whence $|A_P| \ge \gamma^*(U, \mathcal{S}) = \gamma(U, \mathcal{S})$ by Lemma 4. Moreover, $z \in B_P$ (so $|B_P| \ge 1$): indeed, every rule with $P' \in \{\{e_j\}, S_j\}$ has $B_{P'} \subseteq X_{S_j} \subseteq E \setminus \{z\}$, and the rule for $P' = \{z\}$ has premise $A_{\{z\}} = \{z\} \not\subseteq E \setminus \{z\}$; thus if $z \notin B_P$, then $E \setminus \{z\}$ would be closed under $\Sigma^*$, contradicting $c(E \setminus \{z\}) = E$.

4. **$P = \{z\}$:** Since $\emptyset^\bullet = \emptyset \neq \{z\}$, we must have $A_P = \{z\}$ ($|A_P| = 1$). Let $W := B_P \setminus \{z\} \subseteq E \setminus \{z\}$. We claim $T_W = U$, whence $|B_P| \ge |W| \ge \gamma^*(U, \mathcal{S}) = \gamma(U, \mathcal{S})$. Suppose for contradiction that $T_W \subsetneq U$, and put $Y := X_{T_W} \cup \{z\}$. Clearly $\{z\} \cup B_P = \{z\} \cup W \subseteq Y$. We check that $Y$ is closed under every rule $(A_{P'} \to B_{P'}) \in \Sigma^*$:
   - $P' = \{z\}$: $B_{P'} = B_P \subseteq Y$.
   - $P' = \{e_j\}$: if $e_j \in Y$, then $e_j \in X_{T_W}$, so $S_j \subseteq T_W$, hence $B_{P'} \subseteq X_{S_j} \subseteq X_{T_W} \subseteq Y$.
   - $P' = S_j$: if $S_j \subseteq Y$, then $S_j \subseteq X_{T_W}$, so $S_j \subseteq T_W$, hence $B_{P'} \subseteq X_{S_j} \subseteq X_{T_W} \subseteq Y$.
   - $P' = E \setminus \{z\}$: since $A_{P'} \subseteq E \setminus \{z\}$, having $A_{P'} \subseteq Y$ implies $A_{P'} \subseteq X_{T_W}$, giving $E = c(A_{P'}) \subseteq c(X_{T_W}) = X_{T_W}$, contradicting $T_W \subsetneq U$.
   Hence $c(\Sigma^*, \{z\}) \subseteq Y = X_{T_W} \cup \{z\} \subsetneq E$ (as $U \setminus T_W \neq \emptyset$), contradicting $c(\{z\}) = E$.

Summing items 1–4 over all $2m + 2$ rules gives
$$
\sum_{P \in \mathcal{P}_{\mathrm{pc}}} |A_P| \;\ge\; 4m + 1 + \gamma(U, \mathcal{S}), \qquad
\sum_{P \in \mathcal{P}_{\mathrm{pc}}} |B_P| \;\ge\; 4m + 1 + \gamma(U, \mathcal{S}),
$$
and hence $s(\Sigma^*) \ge 8m + 2 + 2\,\gamma(U, \mathcal{S})$. Together with $\Sigma_C$, this proves $s(\Sigma^*) = 8m + 2 + 2\,\gamma(U, \mathcal{S})$, so $\Sigma_C$ is optimum. By equation `(19)` of `arXiv:1411.6432v4` (`L458–461`, citing Ausiello–D'Atri–Saccà `[ADS]`), an implicational base is optimum if and only if it is simultaneously left-optimum ($\mathrm{lhs}$-$\mathrm{op}$) and right-optimum ($\mathrm{rhs}$-$\mathrm{op}$). Therefore $\Sigma_C$ is both left-optimum and right-optimum, so *every* left-optimum base has $\sum |A_i| = \mathrm{lhs}(\Sigma_C) = 4m + 1 + \gamma(U, \mathcal{S})$ and *every* right-optimum base has $\sum |B_i| = \mathrm{rhs}(\Sigma_C) = 4m + 1 + \gamma(U, \mathcal{S})$. $\square$

**Corollary (Deciding X3C).** Suppose a polynomial-time algorithm computes an optimum base $\Sigma^*$ of any closure operator $c$ with distributive non-sublattice $\mathcal{F}_c$ (given via $\Sigma_0$, $M(\mathcal{F}_c)$, or a closure oracle for $c$). Given an X3C instance $(U, \mathcal{S})$, build the compact representation of $(E, c)$ in $O(nm)$ time (Lemma 2), run the algorithm to obtain $\Sigma^*$, and answer `YES` iff $s(\Sigma^*) = 8m + 2 + 2q$. By Lemma 1 and Theorem 5, this decides X3C in polynomial time, implying $\mathrm{P} = \mathrm{NP}$. $\square$

### 4. Non-Boolean Distributive Extension

If one additionally requires $\mathcal{F}_c$ to be **non-Boolean** (still distributive and not a sublattice of $\mathcal{P}(E)$, with $c(\emptyset) = \emptyset$ and $(T_0)$), simply add two fresh elements $a, b$ and extend $c$ by the single rule $\{a\} \to \{b\}$ (so $c(Y \cup Z) = c_{\mathrm{bool}}(Y) \cup c_{\mathrm{chain}}(Z)$ for $Y \subseteq E, Z \subseteq \{a, b\}$, where $c_{\mathrm{chain}}(\emptyset) = \emptyset$, $c_{\mathrm{chain}}(\{b\}) = \{b\}$, $c_{\mathrm{chain}}(\{a\}) = c_{\mathrm{chain}}(\{a, b\}) = \{a, b\}$). Then:
- $\mathcal{F}_c \cong \mathcal{P}(U) \times \mathbf{3}$ has size $3 \cdot 2^n$ (not a power of $2$, hence non-Boolean), is distributive (product of distributive lattices), and is not a sublattice of $\mathcal{P}(E \cup \{a, b\})$ (since $X_{\{u_a, u_b\}} \cup X_{\{u_c\}} = S_1 \notin \mathcal{F}_c$).
- $c(\emptyset) = \emptyset$ and $(T_0)$ holds ($c(\{a\}) = \{a, b\} \neq \{b\} = c(\{b\})$, disjoint from $E$).
- The meet-irreducibles are $\{X_{U \setminus \{u_i\}} \cup \{a, b\} : i \in [n]\} \cup \{E \cup \{b\}, E\}$ (size $n + 2$).
- The pseudoclosed sets of $(E \cup \{a, b\}, c)$ are **precisely** $\mathcal{P}_{\mathrm{pc}} \cup \{\{a\}\}$ ($2m + 3$ sets):
  - *($\supseteq$):* For every $W \subseteq E$, $c(W) = c_{\mathrm{bool}}(W) \subseteq E$, so a subset $P \subseteq E$ is pseudoclosed in $(E \cup \{a, b\}, c)$ iff it is pseudoclosed in $(E, c_{\mathrm{bool}})$; hence every $P \in \mathcal{P}_{\mathrm{pc}}$ is pseudoclosed in $E \cup \{a, b\}$. Also $\{a\}$ has $c(\{a\}) = \{a, b\} \neq \{a\}$ and its only proper subset $\emptyset$ is closed, so $\{a\}$ is pseudoclosed in $E \cup \{a, b\}$.
  - *($\subseteq$):* Let $Q \subseteq E \cup \{a, b\}$ be **pseudoclosed** (so $Q \neq c(Q)$ and $c(P_0) \subseteq Q$ for every pseudoclosed $P_0 \subsetneq Q$):
    - If $Q \cap \{a, b\} \in \{\emptyset, \{b\}, \{a, b\}\}$, then $c(Q) = c_{\mathrm{bool}}(Q \cap E) \cup (Q \cap \{a, b\})$, so $Q \cap E \neq c_{\mathrm{bool}}(Q \cap E)$. Moreover, for any pseudoclosed $P_0 \subsetneq Q \cap E$, we have $P_0 \subsetneq Q$ and $P_0$ is pseudoclosed in $E \cup \{a, b\}$ (by $\supseteq$), so $c_{\mathrm{bool}}(P_0) = c(P_0) \subseteq Q \cap E$; hence $Q \cap E$ is pseudoclosed in $E$ (and in $E \cup \{a, b\}$ by $\supseteq$). If $Q \cap \{a, b\} \neq \emptyset$, then $Q \cap E \subsetneq Q$ is a proper pseudoclosed subset of $Q$ with $c(Q \cap E) = c_{\mathrm{bool}}(Q \cap E) \not\subseteq Q$, contradicting that $Q$ is pseudoclosed. Hence $Q \cap \{a, b\} = \emptyset$ and $Q \in \mathcal{P}_{\mathrm{pc}}$.
    - If $Q \cap \{a, b\} = \{a\}$, then $\{a\} \subseteq Q$ is pseudoclosed with $c(\{a\}) = \{a, b\} \not\subseteq Q$ (as $b \notin Q$), which forces $Q = \{a\}$.
- **Optimum base size $s(\Sigma^*) = 8m + 4 + 2\,\gamma(U, \mathcal{S})$:**
  - *Upper bound:* $\Sigma_C \cup \{\{a\} \to \{b\}\}$ is a valid base of $c$ of size $(8m + 2 + 2\,\gamma(U, \mathcal{S})) + 2 = 8m + 4 + 2\,\gamma(U, \mathcal{S})$.
  - *Lower bound:* Let $\Sigma^*$ be any optimum base of $c$; deleting any vacuous rule $\emptyset \to \emptyset$ (which contributes $0$ to $s(\Sigma^*)$ and does not change closures, since $c(\emptyset) = \emptyset$) yields an optimum base with $|\Sigma^*| = 2m + 3$ by Theorem 1(e) of `arXiv:1411.6432v4` (`L335`). By Theorem 1(b) (`L326`), $\Sigma^*$ consists of exactly one rule $(A_P \to B_P)$ per $P \in \mathcal{P}_{\mathrm{pc}} \cup \{\{a\}\}$ with $A_P \subseteq P$ and $A_P^\bullet = P$. For each $P \in \mathcal{P}_{\mathrm{pc}}$, we have $A_P \subseteq P \subseteq E$ and (by soundness) $B_P \subseteq c(P) = c_{\mathrm{bool}}(P) \subseteq E$; for $P = \{a\}$, since $\emptyset^\bullet = \emptyset \neq \{a\}$, we have $A_{\{a\}} = \{a\}$, so this rule never applies to subsets of $E$. Hence the $2m + 2$ rules indexed by $\mathcal{P}_{\mathrm{pc}}$ form a base of $(E, c_{\mathrm{bool}})$ of total size $\ge 8m + 2 + 2\,\gamma(U, \mathcal{S})$ by Theorem 5. Meanwhile, every $A_P$ ($P \in \mathcal{P}_{\mathrm{pc}}$) is nonempty (since $c(\emptyset) = \emptyset$), so no rule in $\mathcal{P}_{\mathrm{pc}}$ applies to $\{a\}$; thus $b \in B_{\{a\}}$, giving $|A_{\{a\}}| + |B_{\{a\}}| \ge 2$. Summing gives $s(\Sigma^*) \ge 8m + 4 + 2\,\gamma(U, \mathcal{S})$. $\square$

---

## Verification

`targets/wild-1411.6432-distributive-optimum-base/verify.py` (exact integer arithmetic only; AST-audited zero-float / zero-`Div` / zero-`Pow` / zero-`random`) verifies:
1. Lemma 1 on concrete X3C `YES`- and `NO`-instances ($n = 6$, $q = 2$): closure axioms, $c(\emptyset) = \emptyset$, $(T_0)$, $\mathcal{F}_c \cong \mathcal{P}(U)$ ($64$ closed sets), distributivity, non-sublattice witness $X_{\{u_a, u_b\}} \cup X_{\{u_c\}} \notin \mathcal{F}_c$.
2. Lemma 2: $\Sigma_0$, $M(\mathcal{F}_c)$ ($6$ meet-irreducibles), and oracle $c$ all induce the exact same $64$ closed sets.
3. Lemma 3: brute-force enumeration over all $2^{|E|}$ subsets confirms $\mathcal{P}_{\mathrm{pc}}$ has size $2m + 2$ exactly (zero extra, zero missing) for both `YES` and `NO` X3C instances ($m = 3$, $|E| = 10$, $1024$ subsets; and $m = 4$, $|E| = 11$, $2048$ subsets).
4. Theorem 5: confirms that $\Sigma_C$ is a base achieving $s(\Sigma_C) = 8m + 2 + 2\,\gamma(U, \mathcal{S})$ (`YES`: $q = 2$, `NO`: $\gamma = 3$), checks by brute force over all $A \subseteq P$ for each $P \in \mathcal{P}_{\mathrm{pc}}$ that $\sum \min |A_P| = 4m + 1 + \gamma(U, \mathcal{S})$, checks the Theorem 5 items 1–2 rule-by-rule closure obstructions, and checks by brute force over all $2^{|E_{\mathrm{base}}|}$ subsets $B_{\{z\}} \subseteq E_{\mathrm{base}}$ that item 4 requires $|B_{\{z\}}| \ge \gamma(U, \mathcal{S})$.
5. Non-Boolean extension ($\mathcal{P}(U) \times \mathbf{3}$, $n = 6$, $m = 3$, $|E'| = 12$, $4096$ subsets, $192$ closed sets): confirms non-Boolean, distributive, non-sublattice, $c(\emptyset) = \emptyset$, $(T_0)$, $|M| = 8$, exact $|\mathcal{P}_{\mathrm{pc}}'| = 2m + 3 = 9$, and $s(\Sigma^*) = 8m + 4 + 2\,\gamma(U, \mathcal{S})$.
