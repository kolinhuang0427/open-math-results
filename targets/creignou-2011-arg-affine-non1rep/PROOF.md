# Proof: `Arg(B)` and `Arg-Disp(B)` Are in $\mathrm{P}$ (and $\oplus\mathrm{L}$-Complete) for Non-$1$-Reproducing Affine Clones `[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}`

**Theorem 1 (Main Result).** *Let $B$ be a finite set of Boolean functions such that $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$. Then both `Arg(B)` and `Arg-Disp(B)` are decidable in polynomial time $\mathrm{P}$ (and are $\oplus\mathrm{L}$-complete under $\le_m^{\log}$ reductions).*

This settles the `Arg(B)` / `Arg-Disp(B)` open classification from Creignou, Schmidt, Thomas, and Woltran (*Argument & Computation*, 2011, DOI `10.1080/19462166.2011.629736`) and Schmidt (*PhD thesis*, 2012, Theorem 3.4.3, Case 3, `L3086, L3094–3096, L3772–3776`).

---

## 1. Affine Normal Form in Logspace

Let $I = (\Delta, \alpha)$ be an instance of `Arg(B)` with $[B] \subseteq \mathrm{L}$, let $V = \{x_1, \dots, x_n\}$ be the set of distinct propositional variables occurring in $\Delta \cup \{\alpha\}$, and let $m = |\Delta|$ and $\|\Delta\| + |\alpha|$ denote the syntactic bit-length of $I$ (with $n, m \le \|\Delta\| + |\alpha|$).

Every connective $g \in B$ has fixed arity $k_g$ and is affine over $\mathbb{F}_2$, so there exist a constant $c_g \in \mathbb{F}_2$ and an active coordinate subset $S_g \subseteq \{1, \dots, k_g\}$ such that
$$g(y_1, \dots, y_{k_g}) = c_g \oplus \bigoplus_{j \in S_g} y_j.$$

**Lemma 1 (Exact AST Expansion and Logspace Normalization).** *For every formula $\psi \in \mathcal{L}(B)$, $\psi(x_1, \dots, x_n) = b'_\psi \oplus \bigoplus_{r=1}^n a_{\psi, r} x_r$ (so the satisfaction equation $\psi(x) = 1$ is $a_\psi \cdot x = b_\psi$ over $\mathbb{F}_2$ with $b_\psi := 1 \oplus b'_\psi$), where:*
1. *$a_{\psi, r} \in \mathbb{F}_2$ is the parity of the number of leaves labeled $x_r$ in the syntax tree of $\psi$ whose root-to-leaf path uses only active child positions ($j \in S_g$ at each internal node $g$);*
2. *$b'_\psi \in \mathbb{F}_2$ is the parity of $\sum c_g$ over all internal nodes $g$ on active paths from the root.*

*Moreover, $(a_\psi, b_\psi) \in \mathbb{F}_2^n \times \mathbb{F}_2$ is computable in deterministic logspace $\mathrm{L}$ (and linear time $O(|\psi|)$).*

*Proof.* The identity follows by immediate structural induction on $\psi$: for an atomic variable $\psi = x_r$, there are no internal nodes ($b'_\psi = 0$) and the root itself is an active leaf ($a_{\psi, r} = 1$, others $0$); for $\psi = g(\psi_1, \dots, \psi_{k_g})$, expanding $c_g \oplus \bigoplus_{j \in S_g} \psi_j$ over $\mathbb{F}_2$ keeps only leaves and internal nodes of subformulas $\psi_j$ with $j \in S_g$, adding $c_g$ at the active root.

To compute $a_{\psi, r}$ and $b'_\psi$ in $O(\log |\psi|)$ space, perform a stackless depth-first Euler tour of the syntax tree of $\psi$ directly on the input tape using parenthesis matching to locate parents and next siblings, maintaining only the current cursor position, current depth $d$, an $O(\log |\psi|)$-bit integer `first_inactive_depth` $\in \{0, \dots, |\psi|, \infty\}$ (recording the minimum depth whose currently visited child index fails $j \in S_g$), and a $1$-bit parity accumulator. A node is active iff `d <= first_inactive_depth`; upon advancing to the next sibling of the node at depth `first_inactive_depth` (or ascending to `first_inactive_depth`), reset `first_inactive_depth := \infty` before testing whether the new child index lies in $S_g$. $\blacksquare$

---

## 2. Reduction to Weighted Binary Matroid Circuits

First handle trivial claims $\alpha$ and trivial formulas in $\Delta$:
- If $a_\alpha = \mathbf{0}$ and $b_\alpha = 0$ ($\alpha \equiv \top$), then $\Phi = \emptyset \subseteq \Delta$ is satisfiable (`C1`), $\emptyset \models \top$ (`C2`), and $\emptyset$ is subset-minimal (`C3`); output **YES**.
- If $a_\alpha = \mathbf{0}$ and $b_\alpha = 1$ ($\alpha \equiv \bot$), no satisfiable $\Phi$ entails $\bot$; output **NO**.

Otherwise $a_\alpha \neq \mathbf{0}$. Let $\Delta' := \{ \phi \in \Delta : a_\phi \neq \mathbf{0} \}$.
- Any $\phi \in \Delta$ with $(a_\phi, b_\phi) = (\mathbf{0}, 1)$ ($\phi \equiv \bot$) cannot belong to any satisfiable $\Phi$.
- Any $\phi \in \Delta$ with $(a_\phi, b_\phi) = (\mathbf{0}, 0)$ ($\phi \equiv \top$) adds no model constraint; since $a_\alpha \neq \mathbf{0}$, if $\Phi$ is a satisfiable support for $\alpha$ then $\Phi \setminus \{\phi\}$ is still a satisfiable support for $\alpha$, so no minimal support contains $\phi$.

Hence $(\Delta, \alpha) \in \mathrm{Arg}(B)$ iff $(\Delta', \alpha) \in \mathrm{Arg}(B)$.

Now form the $\mathbb{F}_2$-vector matroid $M = M(V)$ on the ground set $E := \Delta' \sqcup \{e_\alpha\}$ (treating distinct formulas in $\Delta'$ as distinct ground-set elements even if their affine vectors coincide), assigning column vector $v_\phi := a_\phi \in \mathbb{F}_2^n$ and $\mathbb{F}_2$-weight $w(\phi) := b_\phi \in \mathbb{F}_2$ for $\phi \in \Delta'$, and $v_{e_\alpha} := a_\alpha$, $w(e_\alpha) := b_\alpha$. For any subset $S \subseteq E$, write $w(S) := \bigoplus_{e \in S} w(e) \in \mathbb{F}_2$; call a circuit $C$ of $M$ *even-weight* if $w(C) = 0$ and *odd-weight* if $w(C) = 1$.

**Lemma 2 (Exact Circuit Equivalence).** *$(\Delta', \alpha) \in \mathrm{Arg}(B)$ if and only if $M$ contains an even-weight circuit $C$ such that $e_\alpha \in C$.*

*Proof.*
- ($\Leftarrow$) Suppose $C \subseteq E$ is a circuit with $e_\alpha \in C$ and $w(C) = 0$. Set $\Phi := C \setminus \{e_\alpha\} \subseteq \Delta'$. Because $C$ is a minimal linearly dependent set containing $e_\alpha$, the set $\{a_\phi : \phi \in \Phi\}$ is linearly independent over $\mathbb{F}_2$ and $\sum_{\phi \in \Phi} a_\phi = a_\alpha$. Full row rank guarantees that $\{a_\phi \cdot x = b_\phi\}_{\phi \in \Phi}$ has a solution $x \in \mathbb{F}_2^n$, so $\Phi$ is satisfiable (`C1`). For every solution $x$ of $\Phi$,
  $$a_\alpha \cdot x = \left(\sum_{\phi \in \Phi} a_\phi\right) \cdot x = \sum_{\phi \in \Phi} b_\phi \equiv b_\alpha \pmod 2$$
  since $w(C) = 0$; hence $\Phi \models \alpha$ (`C2`). Finally, $\Phi$ is subset-minimal (`C3`): for any $\phi_0 \in \Phi$, linear independence of $\{a_\phi : \phi \in \Phi\}$ implies $a_\alpha \notin \mathrm{span}_{\mathbb{F}_2}(\{a_\phi : \phi \in \Phi \setminus \{\phi_0\}\})$ (the unique representation of $a_\alpha$ in $\mathrm{span}(\{a_\phi : \phi \in \Phi\})$ has coefficient $1$ on $a_{\phi_0}$), so some $y \in \mathbb{F}_2^n$ satisfies $a_\phi \cdot y = 0$ for all $\phi \in \Phi \setminus \{\phi_0\}$ and $a_\alpha \cdot y = 1$; shifting a model $x$ of $\Phi$ to $x + y$ yields a model of $\Phi \setminus \{\phi_0\}$ violating $\alpha$.
- ($\Rightarrow$) Suppose $\Phi \subseteq \Delta'$ is satisfiable and $\Phi \models \alpha$. Fix a model $x^\ast \in \mathbb{F}_2^n$ of $\Phi$ (so $a_\alpha \cdot x^\ast = b_\alpha$ as well). We must have $a_\alpha \in \mathrm{span}_{\mathbb{F}_2}(\{a_\phi : \phi \in \Phi\})$, for otherwise there exists $y \in \mathbb{F}_2^n$ with $a_\phi \cdot y = 0$ for all $\phi \in \Phi$ and $a_\alpha \cdot y = 1$, making $x^\ast + y$ satisfy $\Phi$ but violate $\alpha$. Choose a subset $S \subseteq \Phi$ of minimum cardinality such that $\sum_{\phi \in S} a_\phi = a_\alpha$. Because $a_\alpha \neq \mathbf{0}$, $S \neq \emptyset$. By minimality of $|S|$, no nonempty subset of $S$ sums to $\mathbf{0}$, so $\{a_\phi : \phi \in S\}$ is linearly independent and $C := S \sqcup \{e_\alpha\}$ is a circuit of $M$ containing $e_\alpha$. Evaluating at $x^\ast$ gives
  $$\sum_{\phi \in S} b_\phi = \sum_{\phi \in S} (a_\phi \cdot x^\ast) = \left(\sum_{\phi \in S} a_\phi\right) \cdot x^\ast = a_\alpha \cdot x^\ast = b_\alpha \pmod 2,$$
  so $w(C) = 0$. $\blacksquare$

---

## 3. Connected Component Reduction & Circuit-Spanning Lemma

Recall that in the binary matroid $M = M(V)$, the cycle space $\mathcal{C}(M) := \ker_{\mathbb{F}_2}(V) \subseteq \mathbb{F}_2^E$ coincides with the $\mathbb{F}_2$-linear combinations of indicator vectors $\chi(C)$ of circuits $C$ of $M$. By minimal-support peeling on $\mathrm{supp}(y)$ (inducting on $|\mathrm{supp}(y)|$), every nonzero $y \in \mathcal{C}(M)$ decomposes into a disjoint union of circuits $y = \sum_{j=0}^r \chi(C_j)$ with pairwise disjoint supports $C_j$.

**Lemma 3 (Fundamental-Circuit Component Characterization).** *Let $B \subseteq E$ be any basis of $M$ containing $e_\alpha$ (which exists since $v_{e_\alpha} = a_\alpha \neq \mathbf{0}$), and let $G_B$ be the bipartite graph on $B \sqcup (E \setminus B)$ with edges $(b, g)$ whenever $b$ lies in the fundamental circuit $C(B, g)$. Then the matroid connected component $E_1$ of $e_\alpha$ in $M$ (the set of $e \in E$ lying in a common circuit with $e_\alpha$, together with $e_\alpha$ itself) is precisely the vertex set of the connected component of $e_\alpha$ in $G_B$.*

*Proof.* Every edge $(b, g)$ of $G_B$ places $b$ and $g$ in the circuit $C(B, g)$; since sharing a circuit generates the connectivity equivalence relation of $M$, every vertex reachable from $e_\alpha$ in $G_B$ lies in $E_1$. Conversely, for any circuit $C$ of $M$, the indicator vectors $\chi(C)$ and $\sum_{g \in C \setminus B} \chi(C(B, g))$ agree on $E \setminus B$, so their $\mathbb{F}_2$-difference lies in $\ker(V)$ and is supported inside the independent set $B$, hence equals $\mathbf{0}$. Thus $C = \Delta_{g \in C \setminus B} C(B, g)$, meaning every $b \in C \cap B$ lies in at least one $C(B, g)$ with $g \in C \setminus B$, and every element of $C$ lies in the connected component of $e_\alpha$ in $G_B$ whenever $e_\alpha \in C$. $\blacksquare$

Every circuit of $M$ containing $e_\alpha$ is contained in $E_1$, so we restrict attention to the connected binary matroid $M_1 := M|_{E_1}$.

**Lemma 4 (Connected Binary Matroid Circuit-Spanning Lemma).** *Let $M_1$ be a connected binary matroid on ground set $E_1$, let $e \in E_1$, and let $D \subseteq E_1 \setminus \{e\}$ be any circuit of $M_1$. Then there exist circuits $C, C_0$ of $M_1$ with $e \in C \cap C_0$ such that $D = C \Delta C_0$.*

*Proof.* Because $M_1$ is connected and $D \neq \emptyset$, picking any $d \in D$ yields a circuit of $M_1$ containing both $e$ and $d$. Hence the family of circuits $C$ of $M_1$ satisfying $e \in C$ and $C \cap D \neq \emptyset$ is nonempty; choose such a circuit $C$ minimizing $|C \setminus D|$.

Since $M_1$ is binary, $\chi(C \Delta D) = \chi(C) + \chi(D) \in \mathcal{C}(M_1)$, so $C \Delta D$ decomposes into pairwise disjoint circuits of $M_1$:
$$C \Delta D = C_0 \sqcup C_1 \sqcup \dots \sqcup C_k,$$
where without loss of generality $e \in C_0$ (as $e \in C \setminus D \subseteq C \Delta D$).

First, $C_0 \cap D \neq \emptyset$: otherwise $C_0 \subseteq (C \Delta D) \setminus D = C \setminus D \subsetneq C$ (as $C \cap D \neq \emptyset$), contradicting that $C$ is a circuit.

Second, $k = 0$: suppose for contradiction that $k \ge 1$ and consider $C_1 \subseteq C \Delta D$. We cannot have $C_1 \subseteq D \setminus C$, because $D \setminus C \subsetneq D$ (as $C \cap D \neq \emptyset$) and $D$ is a circuit. Therefore $C_1 \cap (C \setminus D) \neq \emptyset$. Because $C_0$ and $C_1$ are disjoint,
$$C_0 \setminus D \subseteq (C \setminus D) \setminus C_1 \subsetneq C \setminus D,$$
so $|C_0 \setminus D| < |C \setminus D|$ while $e \in C_0$ and $C_0 \cap D \neq \emptyset$, contradicting the minimal choice of $C$.

Thus $k = 0$, meaning $C_0 = C \Delta D$ is itself a circuit containing $e$, and $D = C \Delta C_0$. $\blacksquare$

**Theorem 2 (Exact Span Characterization on $M_1$).** *Suppose $a_\alpha \neq \mathbf{0}$ and $E_1$ is the connected component of $e_\alpha$ in $M$.*
- *If $|E_1| = 1$, then $M_1$ contains no even-weight circuit through $e_\alpha$ (`Arg(B)` answer is **NO**).*
- *If $|E_1| \ge 2$, then $M_1$ contains an even-weight circuit through $e_\alpha$ if and only if*
  $$(a_\alpha, b_\alpha) \in \mathrm{span}_{\mathbb{F}_2}\big(\{(a_\phi, b_\phi) : \phi \in E_1 \setminus \{e_\alpha\}\}\big).$$

*Proof.*
- If $|E_1| = 1$, $e_\alpha$ is a coloop of $M$ and belongs to no circuit.
- Suppose $|E_1| \ge 2$.
  - ($\Rightarrow$) If $C \subseteq E_1$ is an even-weight circuit containing $e_\alpha$, then $\sum_{\phi \in C \setminus \{e_\alpha\}} (a_\phi, b_\phi) = (a_\alpha, b_\alpha)$.
  - ($\Leftarrow$) Suppose $(a_\alpha, b_\alpha) = \sum_{\phi \in S} (a_\phi, b_\phi)$ for some $S \subseteq E_1 \setminus \{e_\alpha\}$. Then $y := \chi(S \sqcup \{e_\alpha\}) \in \mathcal{C}(M_1)$ satisfies $y_{e_\alpha} = 1$ and $w(y) = 0$. Peel $y$ into pairwise disjoint circuits $S \sqcup \{e_\alpha\} = C_0 \sqcup C_1 \sqcup \dots \sqcup C_r$ of $M_1$ with $e_\alpha \in C_0$. If $w(C_0) = 0$, then $C_0$ is an even-weight circuit containing $e_\alpha$. Otherwise $w(C_0) = 1$; since $0 = w(y) = w(C_0) + \sum_{j=1}^r w(C_j) \pmod 2$, there exists at least one $j \ge 1$ with $w(C_j) = 1$ (and $e_\alpha \notin C_j$). Applying Lemma 4 to $D := C_j$ in the connected binary matroid $M_1$ produces two circuits $C, C_0' \subseteq E_1$, both containing $e_\alpha$, such that $D = C \Delta C_0'$. Over $\mathbb{F}_2$,
    $$w(C) \oplus w(C_0') = w(C \Delta C_0') = w(D) = 1,$$
    so $w(C) \neq w(C_0')$, and hence one of $C, C_0'$ is an even-weight circuit of $M_1$ containing $e_\alpha$. $\blacksquare$

---

## 4. Complexity Proof (`P` and $\oplus\mathrm{L}$-Completeness) and `Arg-Disp(B)`

### 4.1 Polynomial-Time Algorithm (`Arg(B) \in \mathrm{P}`)

Given $I = (\Delta, \alpha)$ of syntactic size $\|\Delta\| + |\alpha|$:
1. Normalize each formula in $\Delta \cup \{\alpha\}$ to $(a_\phi, b_\phi) \in \mathbb{F}_2^n \times \mathbb{F}_2$ by Lemma 1 in $O(\|\Delta\| + |\alpha|)$ time.
2. Check $a_\alpha = \mathbf{0}$ (`b_\alpha = 0` $\to$ YES; `b_\alpha = 1` $\to$ NO) and form $\Delta' = \{\phi \in \Delta : a_\phi \neq \mathbf{0}\}$ (`|\Delta'| \le m`).
3. Extend $\{e_\alpha\}$ to a basis $B$ of $M(\Delta' \sqcup \{e_\alpha\})$ by Gaussian elimination over $\mathbb{F}_2^{n \times (|\Delta'|+1)}$, reading off the fundamental circuits $C(B, g)$ for $g \in E \setminus B$ directly from the reduced column echelon tableau in $O(|\Delta'|^2 n)$ operations.
4. Run BFS from $e_\alpha$ on $G_B$ (Lemma 3) in $O(|\Delta'|^2)$ time to extract $E_1$. If $|E_1| = 1$, return NO.
5. Otherwise run Gaussian elimination over $\mathbb{F}_2^{(n+1) \times |E_1|}$ to test $(a_\alpha, b_\alpha) \in \mathrm{span}_{\mathbb{F}_2}(\{(a_\phi, b_\phi) : \phi \in E_1 \setminus \{e_\alpha\}\})$ (Theorem 2).

Total runtime is $O(\|\Delta\| + |\alpha| + |\Delta'|^2(n + |\Delta'|))$, which is polynomial in $\|\Delta\| + |\alpha|$.

### 4.2 Exact $\oplus\mathrm{L}$-Completeness (`Arg(B) \in \oplus\mathrm{L}` and $\oplus\mathrm{L}$-Hard)

- **Membership in $\oplus\mathrm{L}$:** By Lemma 1, parsing $\Delta \cup \{\alpha\}$ into $\mathbb{F}_2$-linear vectors lies in $\mathrm{L}$. Recall from Buntrock, Damm, Hertrampf, and Meinel (*Math. Systems Theory* 25:223–237, 1992) that $\mathbb{F}_2$-linear system feasibility $\mathrm{Feasible}(A, b)$ is $\oplus\mathrm{L}$-complete and $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$. Using a $\mathrm{Feasible}$ oracle over $E = \{e_\alpha, \phi_1, \dots, \phi_{|\Delta'|}\}$ ordered with $e_\alpha$ at index $0$:
  - Column $c \in E$ belongs to the lexicographically first basis $B$ (which contains $e_\alpha$ as $a_\alpha \neq \mathbf{0}$) iff $\neg \mathrm{Feasible}(V_{< c}, v_c)$.
  - For $i \in B$ and $g \in E \setminus B$, edge $(i, g)$ is in $G_B$ iff the coefficient of $i$ in the unique expansion of $v_g$ over $B$ is $1$, i.e., $\neg \mathrm{Feasible}(V_{B \setminus \{i\}}, v_g)$.
  - Reachability from $e_\alpha$ in the undirected graph $G_B$ is decidable in $\mathrm{L}$ (Reingold 2008) with oracle queries to $\mathrm{Feasible}$ defining $G_B$'s adjacency relation.
  - Testing $(a_\alpha, b_\alpha) \in \mathrm{span}_{\mathbb{F}_2}(\{(a_\phi, b_\phi) : \phi \in E_1 \setminus \{e_\alpha\}\})$ is a single oracle query $\mathrm{Feasible}(V_{\mathrm{aug}, E_1 \setminus \{e_\alpha\}}, (a_\alpha, b_\alpha))$.
  Thus `Arg(B)` $\in \mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$.

- **$\oplus\mathrm{L}$-Hardness for `[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}`:**
  Recall that $\mathrm{Mod}_2\text{-DAG-Reach}$ — given a DAG $G = (V, E)$ with source $s$ and target $t$, decide whether the number of directed paths $s \rightsquigarrow t$ is odd — is $\oplus\mathrm{L}$-complete (Buntrock et al. 1992). By Post-clone invariance (`Prob(B_1) \le_m^{\log} Prob(B_2)` whenever $B_1 \subseteq [B_2]$, using balanced logarithmic-depth $B_2$-formulas for each connective of $B_1$; Schmidt 2012, `L1311–1348`), it suffices to reduce $\mathrm{Mod}_2\text{-DAG-Reach}$ in logspace to `Arg(B_0)` for canonical bases $B_0$ of $\mathrm{L}_0$ (`\{x \oplus y\}`) and $\mathrm{L}_3$ (`\{x \oplus y \oplus z \oplus 1\}`), since $\mathrm{L}_0 \subseteq \mathrm{L}$ and $\mathrm{L}_3 \subseteq \mathrm{L}$.

  Let $(G=(V,E), s, t)$ be a DAG with $s \neq t$ (if $s = t$, output a fixed trivial YES instance $(x, x)$). Introduce one variable $x_v$ per vertex $v \in V$, let $\mathrm{in}(v) = \{u \in V : (u, v) \in E\}$ with $d_v := |\mathrm{in}(v)|$, and set $\alpha := x_t$:
  - **For $\mathrm{L}_0$ (`[x \oplus y]`):** Every $\mathrm{L}_0$-formula of arity $k \ge 1$ takes the form $\bigoplus_{j=1}^k y_j = 1$ (realizable as an $O(\log k)$-depth XOR-tree in `\{x \oplus y\}`). Define
    $$\Delta := \{ x_s \} \cup \left\{ x_v \oplus x_s \oplus \bigoplus_{u \in \mathrm{in}(v)} x_u : v \in V \setminus \{s\} \right\}.$$
  - **For $\mathrm{L}_3$ (`[x \oplus y \oplus z \oplus 1]`):** Observe that $\neg y = y \oplus y \oplus y \oplus 1 \in \mathrm{L}_3$ and every odd-arity affine function $y_1 \oplus \dots \oplus y_{2r+1} \oplus c$ ($c \in \{0, 1\}$) lies in $\mathrm{L}_3$ (realizable as a balanced tree of $g_3(a,b,c) = a \oplus b \oplus c \oplus 1$ and $\neg$). Define $\Delta := \{ x_s \} \cup \{ \psi_v : v \in V \setminus \{s\} \}$ where:
    - if $d_v$ is odd, $\psi_v$ encodes $x_v \oplus x_s \oplus \bigoplus_{u \in \mathrm{in}(v)} x_u = 1$ (odd arity $d_v + 2$, constant $c = 0$);
    - if $d_v$ is even, $\psi_v$ encodes $x_v \oplus \bigoplus_{u \in \mathrm{in}(v)} x_u = 0$, i.e., $\neg(x_v \oplus \bigoplus_{u \in \mathrm{in}(v)} x_u)$ (odd arity $d_v + 1$, constant $c = 1$).

  In both cases, $\Delta$ is constructible in deterministic logspace and is upper-triangular along any topological order of $G$, so $\Delta$ has a **unique** satisfying assignment $x^\ast \in \mathbb{F}_2^V$ given inductively by $x^\ast_s = 1$ and $x^\ast_v = \bigoplus_{u \in \mathrm{in}(v)} x^\ast_u = (\text{number of } s \rightsquigarrow v \text{ paths}) \bmod 2$. Because $\Delta$ is satisfiable, $(\Delta, x_t) \in \mathrm{Arg}(B_0) \iff \Delta \models x_t \iff x^\ast_t = 1$, i.e., iff the number of $s \rightsquigarrow t$ paths in $G$ is odd. Thus `Arg(B)` is $\oplus\mathrm{L}$-hard (and $\oplus\mathrm{L}$-complete) for all $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$.

### 4.3 `Arg-Disp(B)` Equivalence

By Schmidt (2012, `L3403–3430`), `Arg(B)` and `Arg-Disp(B)` are mutually $\le_m^{\log}$-reducible without changing the clone $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$:
- `Arg(B) \le_m^{\log} Arg-Disp(B)` via $(\Delta, \alpha) \mapsto (\Delta \cup \{t\}, \alpha, t)$ where $t$ is a fresh variable not in $\Delta \cup \{\alpha\}$ (a valid $B$-formula in every clone $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$; $e_t$ is a coloop of $M(\Delta' \cup \{t, \alpha\})$, so $t$ lies in no minimal support for $\alpha$);
- `Arg-Disp(B) \le_m^{\log} Arg(B)` via $(\Delta, \alpha, \phi) \mapsto (\Delta \setminus \{\phi\}, \alpha)$.

Hence `Arg-Disp(B)` is also in $\mathrm{P}$ and $\oplus\mathrm{L}$-complete for all $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$. $\blacksquare$
