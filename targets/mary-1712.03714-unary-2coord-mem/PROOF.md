# Proof: Complexity of Membership for Unary Operators Acting on 2 Coefficients

Target: Open problem 3, Section 5 (*Non uniform operators*), pp. 21–22 of Arnaud Mary and Yann Strozecki, *"Efficient enumeration of solutions produced by closure operations"*, *DMTCS* **21**(3):22, pp. 1–30 (2019), `doi:10.23638/DMTCS-21-3-22`, `arXiv:1712.03714`.

We resolve the question under every natural interpretation:
- **Theorem 1** proves that for general unary operators acting on at most $2$ coordinates of $\{0,1\}^n$, membership in the closure is **`NP`-hard** (and **`NP`-complete** for the reduction family, even with $\mathcal{S}=\{\mathbf{0}\}$ and pairwise distinct coordinate pairs; **`PSPACE`** upper bound for arbitrary unary 2-coordinate operators). A one-line variant makes every operator idempotent and single-pattern (non-identity on exactly one pair in $\{0,1\}^2$).
- **Theorem 2** proves that for the exact 2-coordinate analog $O_{i,j}:(0,0)\mapsto(1,1)$ (with degenerate $O_{i,i}:0\mapsto 1$ also permitted), membership $t \in \mathrm{Cl}_{\mathcal{F}}(\mathcal{S})$ is in **`P`**.
- **Theorem 3** proves that even for the inflationary extensions $\{M_{i,j}, I_{i,j}, \uparrow_i\}$ and $\{M_{i,j}, C_{i,j}, \uparrow_i\}$, deciding $\mathbf{1} \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$ is in **`P`**.

Throughout, for $n \ge 0$, $\mathbf{0}$ and $\mathbf{1}$ denote the all-zero and all-one vectors in $\{0,1\}^n$. A unary operator $O : \{0,1\}^n \to \{0,1\}^n$ *acts on coordinates $i, j$* if there exists $g : \{0,1\}^2 \to \{0,1\}^2$ such that for all $v \in \{0,1\}^n$, $(O(v)_i, O(v)_j) = g(v_i, v_j)$ and $O(v)_k = v_k$ for all $k \notin \{i, j\}$. By the definition of closure (Section 2.2), for a set $\mathcal{F}$ of unary operators and $\mathcal{S} \subseteq \{0,1\}^n$, $t \in \mathrm{Cl}_{\mathcal{F}}(\mathcal{S})$ if and only if there exist $s \in \mathcal{S}$, $L \ge 0$, and $O_1, \dots, O_L \in \mathcal{F}$ such that $O_L(\cdots O_1(s)\cdots) = t$.

---

## Theorem 1 (`NP`-hardness for general unary 2-coordinate operators)

Define two fixed functions $g_A, g_S : \{0,1\}^2 \to \{0,1\}^2$ by:
- $g_A(0,0) = (1,1)$, $g_A(1,1) = (0,1)$, $g_A(0,1) = (0,1)$, $g_A(1,0) = (1,0)$;
- $g_S(1,0) = (1,1)$, $g_S(0,0) = (0,0)$, $g_S(0,1) = (0,1)$, $g_S(1,1) = (1,1)$.

Let $\mathrm{2CoordMem}_{A,S}$ be the problem: given $n \ge 0$, a target vector $t \in \{0,1\}^n$, and a set $\mathcal{F}$ of unary operators on $\{0,1\}^n$ each acting on a **distinct** unordered pair $(i, j)$ via $g_A$ or $g_S$, decide whether $t \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$. Let $\mathrm{2CoordMem}_{A,S}^{\mathrm{red}}$ be its polynomial-time-checkable syntactic restriction in which the coordinate set $[n]$ partitions into three disjoint sets $P, U, C$ such that:
- every $u \in U$ appears only as the second coordinate of $g_A$ operators;
- every $p \in P$ appears as the first coordinate of at most one $g_A$ operator, and otherwise only as the first coordinate of $g_S$ operators;
- every $c \in C$ appears only as the second coordinate of $g_S$ operators.

**Theorem 1.** $\mathrm{2CoordMem}_{A,S}^{\mathrm{red}}$ is **`NP`-complete**. Consequently, $\mathrm{2CoordMem}_{A,S}$ and the membership problem for general unary operators acting on $2$ coefficients are **`NP`-hard** (even when $\mathcal{S}=\{\mathbf{0}\}$ and all operators act on pairwise distinct coordinate pairs), and lie in **`PSPACE`**.

### Proof

**`PSPACE` upper bound (general case).** Given any finite set $\mathcal{F}$ of unary 2-coordinate operators on $\{0,1\}^n$, $\mathcal{S} \subseteq \{0,1\}^n$, and $t \in \{0,1\}^n$: $t \in \mathrm{Cl}_{\mathcal{F}}(\mathcal{S})$ iff there is a starting vector $s \in \mathcal{S}$ and a sequence of at most $2^n - 1$ operator applications transforming $s$ to $t$. A nondeterministic machine guesses $s \in \mathcal{S}$, maintains only the current vector $v \in \{0,1\}^n$ and a step counter in $\{0, \dots, 2^n - 1\}$, and repeatedly guesses $O \in \mathcal{F}$ and updates $v \leftarrow O(v)$, accepting when $v = t$. This uses $O(n + \log(|\mathcal{F}| + |\mathcal{S}| + 1))$ space, hence lies in $\mathrm{NPSPACE} = \mathrm{PSPACE}$ by Savitch's theorem.

**`NP` membership of $\mathrm{2CoordMem}_{A,S}^{\mathrm{red}}$.** Let $(n, t, \mathcal{F})$ be a valid instance of $\mathrm{2CoordMem}_{A,S}^{\mathrm{red}}$ with partition $[n] = P \sqcup U \sqcup C$. Suppose $t \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$, and consider a shortest operator sequence $v^{(0)}=\mathbf{0}, v^{(1)}, \dots, v^{(L)}=t$ (so $v^{(k)} \neq v^{(k-1)}$ for every $k \in [L]$). Then:
1. Every $u$-coordinate only ever receives the second output of $g_A$, which maps $0 \mapsto 1$ (when paired with $0$) and $1 \mapsto 1$ always; hence $u$ flips $0 \to 1$ at most once and never flips $1 \to 0$.
2. Every $p$-coordinate has at most one $g_A$ operator $A_p$ acting on $(p, u)$, and all other operators touching $p$ are $g_S$ operators, which never modify their first coordinate. Thus $p$ can flip $0 \to 1$ only when $A_p$ fires on $(0,0)$ (simultaneously flipping $u$ from $0$ to $1$), and can flip $1 \to 0$ only when $A_p$ fires on $(1,1)$. Since $u$ flips $0 \to 1$ at most once, $p$ flips $0 \to 1$ at most once and $1 \to 0$ at most once (at most $2$ changes to $p$).
3. Every $c$-coordinate only ever receives the second output of $g_S$, which never flips $1 \to 0$; hence $c$ flips $0 \to 1$ at most once.

Therefore, every step $k \in [L]$ either flips some $u \in U$ from $0$ to $1$ (at most $|U|$ steps), flips some $p \in P$ from $1$ to $0$ (at most $|P|$ steps), or flips some $c \in C$ from $0$ to $1$ (at most $|C|$ steps), because flipping any $p \in P$ from $0$ to $1$ simultaneously flips its paired $u \in U$ from $0$ to $1$. Hence $L \le |U| + |P| + |C| = n$ (and on reduction instances with $N$ variables and $M$ clauses, $L \le 2N + M$). Thus a witness sequence of length $\le n$ can be guessed and verified in polynomial time.

*(Check: if $t = \mathbf{0}$, $L = 0$ is accepted immediately.)*

**`NP`-hardness (reduction from `3-SAT`).** Let $\varphi = \bigwedge_{r=1}^{M} C_r$ be a `3-SAT` instance over variables $x_1, \dots, x_N$. In polynomial time, preprocess $\varphi$ by dropping any clause containing both $x_a$ and $\neg x_a$ (tautologies) and deduplicating repeated literals within each remaining clause. If any empty clause remains, output the trivial NO-instance $n = 1$, $t = (1)$, $\mathcal{F} = \emptyset$ (since $\mathrm{Cl}_{\emptyset}(\{(0)\}) = \{(0)\} \not\ni (1)$).

Otherwise, every remaining clause $C_r$ ($1 \le r \le M$) is a nonempty set of at most $3$ literals containing at most one literal per variable. Construct the coordinate set
$$V = \{p_a, q_a, u_a : a \in [N]\} \cup \{c_r : r \in [M]\}, \qquad n = |V| = 3N + M.$$
Define the bijection $z$ from literals $\{x_a, \neg x_a : a \in [N]\}$ to $\{p_a, q_a : a \in [N]\}$ by $z(x_a) = p_a$ and $z(\neg x_a) = q_a$. Set the target vector $t \in \{0,1\}^V$ to:
$$t_{p_a} = 0, \quad t_{q_a} = 0, \quad t_{u_a} = 1 \quad (\forall a \in [N]), \qquad t_{c_r} = 1 \quad (\forall r \in [M]).$$
Define the operator set $\mathcal{F}$ to consist of:
1. For each $a \in [N]$: operator $A^+_a$ acting on $(p_a, u_a)$ via $g_A$, and operator $A^-_a$ acting on $(q_a, u_a)$ via $g_A$.
2. For each $r \in [M]$ and each literal $\ell \in C_r$: operator $S_{\ell, r}$ acting on $(z(\ell), c_r)$ via $g_S$.

*Sanity properties of the reduction:*
- **Pairwise distinct unordered pairs:** The pairs $\{p_a, u_a\}$ and $\{q_a, u_a\}$ are distinct (since $p_a \neq q_a$), disjoint across distinct $a \in [N]$, and contain no $c_r$. Each pair $\{z(\ell), c_r\}$ uniquely determines $r$ (from its unique element in $\{c_1,\dots,c_M\}$) and $\ell$ (since $z$ is injective); since each $C_r$ has no duplicate literals, all pairs $\{z(\ell), c_r\}$ are distinct.
- **Syntactic subclass:** Partition $V = P \sqcup U \sqcup C$ with $P = \{p_a, q_a : a \in [N]\}$, $U = \{u_a : a \in [N]\}$, $C = \{c_r : r \in [M]\}$. Every $u_a \in U$ appears only as the 2nd coordinate of $g_A$ operators; every $p_a$ (resp. $q_a$) in $P$ appears as the 1st coordinate of exactly one $g_A$ operator ($A^+_a$, resp. $A^-_a$) and otherwise only as the 1st coordinate of $g_S$ operators; every $c_r \in C$ appears only as the 2nd coordinate of $g_S$ operators. (The trivial NO-instance $n=1, t=(1), \mathcal{F}=\emptyset$ also satisfies this vacuously with $P=U=\emptyset, C=\{1\}$.)
- **Polynomial size:** $n = 3N + M$, $|\mathcal{F}| = 2N + \sum_{r=1}^M |C_r| \le 2N + 3M$. Clearly computable in polynomial time.

*Correctness ($\varphi$ satisfiable $\iff t \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$):*

- **($\Longrightarrow$)** Let $\alpha : [N] \to \{0,1\}$ satisfy $\varphi$. Starting from $v = \mathbf{0}$:
  1. For each $a \in [N]$, apply $A^+_a$ if $\alpha(a) = 1$ (changing $(p_a, u_a)$ from $(0,0)$ to $(1,1)$), or apply $A^-_a$ if $\alpha(a) = 0$ (changing $(q_a, u_a)$ from $(0,0)$ to $(1,1)$). Note these operations touch disjoint sets of coordinates for distinct $a$. At this point, for every literal $\ell$ satisfied by $\alpha$, $v_{z(\ell)} = 1$.
  2. For each $r \in [M]$, since $\alpha$ satisfies $C_r$, choose a literal $\ell_r \in C_r$ satisfied by $\alpha$. Currently $(v_{z(\ell_r)}, v_{c_r}) = (1, 0)$, so applying $S_{\ell_r, r}$ changes $v_{c_r}$ to $1$ and leaves all other coordinates (including $v_{z(\ell_r)}$) unchanged.
  3. For each $a \in [N]$, apply $A^+_a$ if $\alpha(a) = 1$ (changing $(p_a, u_a)$ from $(1,1)$ to $(0,1)$), or apply $A^-_a$ if $\alpha(a) = 0$ (changing $(q_a, u_a)$ from $(1,1)$ to $(0,1)$).

  Every coordinate now matches $t$: $v_{p_a} = v_{q_a} = 0$, $v_{u_a} = 1$ for all $a \in [N]$, and $v_{c_r} = 1$ for all $r \in [M]$. Thus $t \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$.

- **($\Longleftarrow$)** Suppose $t \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$, so there is a sequence $v^{(0)} = \mathbf{0}, v^{(1)}, \dots, v^{(L)} = t$ with $v^{(k)} = O_k(v^{(k-1)})$ for some $O_k \in \mathcal{F}$ ($k \in [L]$).
  For each $a \in [N]$:
  - Only $A^+_a$ and $A^-_a$ can modify $u_a$, and neither changes $u_a$ from $1$ to $0$.
  - Since $v^{(0)}_{u_a} = 0$ and $v^{(L)}_{u_a} = 1$, there is a **unique** index $k_a \in [L]$ such that $v^{(k_a - 1)}_{u_a} = 0$ and $v^{(k_a)}_{u_a} = 1$.
  - At step $k_a$, either $O_{k_a} = A^+_a$ or $O_{k_a} = A^-_a$ (not both).
  - For every $k \in [L]$, $p_a$ can change from $0$ to $1$ only when $O_k = A^+_a$ and $(v^{(k-1)}_{p_a}, v^{(k-1)}_{u_a}) = (0,0)$, which forces $v^{(k)}_{u_a} = 1$ and hence $k = k_a$ and $O_{k_a} = A^+_a$. Symmetrically, $q_a$ can change from $0$ to $1$ only if $k = k_a$ and $O_{k_a} = A^-_a$.
  - Define $\alpha(a) = 1$ if $O_{k_a} = A^+_a$, and $\alpha(a) = 0$ if $O_{k_a} = A^-_a$. Then:
    - If $\alpha(a) = 1$, then $v^{(k)}_{q_a} = 0$ for all $k \in \{0, \dots, L\}$.
    - If $\alpha(a) = 0$, then $v^{(k)}_{p_a} = 0$ for all $k \in \{0, \dots, L\}$.
    Equivalently, for every literal $\ell$ and every $k \in \{0, \dots, L\}$, if $v^{(k)}_{z(\ell)} = 1$, then $\alpha$ satisfies $\ell$.

  Now consider any clause $r \in [M]$. Since $v^{(0)}_{c_r} = 0$ and $v^{(L)}_{c_r} = 1$, there exists a step $k \in [L]$ such that $v^{(k-1)}_{c_r} = 0$ and $v^{(k)}_{c_r} = 1$. The only operators that modify $c_r$ are $S_{\ell, r}$ for $\ell \in C_r$, so $O_k = S_{\ell, r}$ for some $\ell \in C_r$. By definition of $g_S$, $v^{(k)}_{c_r} = 1$ with $v^{(k-1)}_{c_r} = 0$ requires $v^{(k-1)}_{z(\ell)} = 1$. Therefore $\alpha$ satisfies $\ell \in C_r$. Since $r \in [M]$ was arbitrary, $\alpha$ satisfies $\varphi$. $\square$

### Remark (Idempotent single-pattern variant)

If one further requires every operator $O \in \mathcal{F}$ to be **idempotent** ($O \circ O = O$) and **single-pattern** (differing from the identity on exactly one input pair in $\{0,1\}^2$, as $O_{i,j,k}$ does on $\{0,1\}^3$), replace each $A^+_a$ by two operators on $(p_a, u_a)$:
- $\mathrm{Choose}^+_a$: $(0,0) \mapsto (1,1)$ (identity on the other $3$ pairs);
- $\mathrm{Clear}^+_a$: $(1,1) \mapsto (0,1)$ (identity on the other $3$ pairs);

and similarly replace $A^-_a$ by $\mathrm{Choose}^-_a, \mathrm{Clear}^-_a$ on $(q_a, u_a)$. All three templates ($\mathrm{Choose}$, $\mathrm{Clear}$, $S$) are idempotent and single-pattern, and the exact same proof applies verbatim (replacing the first application of $A^{\pm}_a$ by $\mathrm{Choose}^{\pm}_a$ and the second by $\mathrm{Clear}^{\pm}_a$, and noting $u_a$ flips $0\to 1$ only via $\mathrm{Choose}^{\pm}_a$, never $1\to 0$).

---

## Theorem 2 (Exact 2-coordinate analog $O_{i,j}$ is in `P`)

For $i, j \in [n]$, define $O_{i,j} : \{0,1\}^n \to \{0,1\}^n$ by setting $O_{i,j}(v)_i = O_{i,j}(v)_j = 1$ if $v_i = v_j = 0$, and $O_{i,j}(v) = v$ otherwise (keeping all coordinates $k \notin \{i,j\}$ unchanged; note that when $i = j$, $O_{i,i}$ sets $v_i := 1$ if $v_i = 0$ and leaves $v$ unchanged otherwise).

**Theorem 2.** Given $n \ge 0$, $\mathcal{S} \subseteq \{0,1\}^n$, $t \in \{0,1\}^n$, and a set $\mathcal{F}$ of operators of the form $O_{i,j}$ ($i, j \in [n]$), deciding whether $t \in \mathrm{Cl}_{\mathcal{F}}(\mathcal{S})$ is in **`P`**.

### Proof

Every $O_{i,j}$ is inflationary ($v \le O_{i,j}(v)$ coordinate-wise). Fix any $s \in \mathcal{S}$; we test whether $t \in \mathrm{Cl}_{\mathcal{F}}(\{s\})$ in polynomial time and accept iff some $s \in \mathcal{S}$ passes.

First, if $s_k > t_k$ for any $k \in [n]$, then $t \notin \mathrm{Cl}_{\mathcal{F}}(\{s\})$. Assume $s \le t$, and let
$$U = \{k \in [n] : s_k = 0 \text{ and } t_k = 1\}, \qquad L = \{k \in U : O_{k,k} \in \mathcal{F}\},$$
$$G_U = \big(U,\; \{\{i,j\} \subseteq U : i \neq j,\; O_{i,j} \in \mathcal{F} \text{ or } O_{j,i} \in \mathcal{F}\}\big).$$

**Claim 2.1.** $t \in \mathrm{Cl}_{\mathcal{F}}(\{s\})$ iff $G_U$ has a matching $M$ covering all vertices in $U \setminus L$.

*Proof.*
- ($\Longrightarrow$) Take a sequence $v^{(0)} = s, v^{(1)}, \dots, v^{(R)} = t$ applying operators in $\mathcal{F}$, dropping any step with $v^{(r)} = v^{(r-1)}$. Since every operator is inflationary, no coordinate outside $U$ can ever change (coordinates with $s_k = t_k = 1$ remain $1$, and coordinates with $s_k = t_k = 0$ cannot flip to $1$ because no step ever flips $1 \to 0$). Every coordinate in $U$ flips from $0$ to $1$ exactly once. Each remaining step applies either some $O_{i,j}$ ($i \neq j$) with $v^{(r-1)}_i = v^{(r-1)}_j = 0$, flipping both $i$ and $j$ in $U$ to $1$, or some $O_{k,k}$ ($k \in L$) with $v^{(r-1)}_k = 0$, flipping $k$ to $1$. Hence the two-coordinate steps form a matching $M$ in $G_U$, and every vertex in $U \setminus L$ must be covered by $M$.
- ($\Longleftarrow$) Given a matching $M$ in $G_U$ covering $U \setminus L$, apply one operator $O_{i,j}$ (or $O_{j,i}$) for each $\{i,j\} \in M$, and apply $O_{k,k}$ for each $k \in L \setminus V(M)$. Since the affected coordinate sets are pairwise disjoint subsets of $U$ (all initially $0$), each application flips its coordinate(s) from $0$ to $1$, leaving all coordinates outside $U$ untouched, and produces $t$. $\square$

**Claim 2.2 (Reduction to perfect matching).** If $L = \emptyset$, $M$ is simply a perfect matching of $G_U$. Otherwise ($L \neq \emptyset$), construct a simple graph $H_U$ on vertex set $U \cup L' \cup D$, where $L' = \{k' : k \in L\}$ is a disjoint copy of $L$, and $D = \{d\}$ if $|U| \not\equiv |L| \pmod 2$ and $D = \emptyset$ otherwise. Let the edges of $H_U$ be:
1. $E(G_U)$;
2. $\{k, k'\}$ for every $k \in L$;
3. all pairs of distinct vertices in $L' \cup D$ (making $L' \cup D$ a clique).

Then $G_U$ has a matching covering $U \setminus L$ iff $H_U$ has a perfect matching.

*Proof.*
- ($\Longrightarrow$) Let $M$ be a matching in $G_U$ covering $U \setminus L$. Set $L_{\mathrm{solo}} = L \setminus V(M)$ and $L_{\mathrm{used}} = L \cap V(M)$. Then $|U| - |L_{\mathrm{solo}}| = |V(M)| = 2|M|$ is even, so $|L_{\mathrm{used}}| = |L| - |L_{\mathrm{solo}}| \equiv |L| - |U| \equiv |D| \pmod 2$. Thus $|L'_{\mathrm{used}} \cup D|$ is even, where $L'_{\mathrm{used}} = \{k' : k \in L_{\mathrm{used}}\}$. Since $L'_{\mathrm{used}} \cup D$ induces a clique in $H_U$, it has a perfect matching $M_2$. Then $M \cup \{\{k, k'\} : k \in L_{\mathrm{solo}}\} \cup M_2$ is a perfect matching of $H_U$.
- ($\Longleftarrow$) Let $P$ be a perfect matching of $H_U$, and let $M = P \cap E(G_U)$. Then $M$ is a matching in $G_U$. Every vertex $k \in U \setminus L$ has all its $H_U$-neighbors in $U$ (only edges of $E(G_U)$ are incident to $k$), so $k$ must be covered by $M$. $\square$

Since $|V(H_U)| \le 2n + 1$, testing existence of a perfect matching in $H_U$ via Edmonds' blossom algorithm runs in polynomial time. Repeating for each $s \in \mathcal{S}$ decides $t \in \mathrm{Cl}_{\mathcal{F}}(\mathcal{S})$ in polynomial time. (Note: when $U = \emptyset$, $L = \emptyset$ and $V(H_U) = \emptyset$, which trivially has the empty perfect matching.) $\square$

---

## Theorem 3 (Inflationary families $\{M, I, \uparrow\}$ and $\{M, C, \uparrow\}$ with $\mathcal{S}=\{\mathbf{0}\}, t=\mathbf{1}$ are in `P`)

For distinct $i, j \in [n]$, define inflationary 2-coordinate operators (each leaving all coordinates outside $\{i,j\}$ unchanged, and acting as the identity on unlisted pairs):
- $M_{i,j}$: $(0,0) \mapsto (1,1)$;
- $I_{i,j}$: $(1,0) \mapsto (1,1)$;
- $C_{i,j}$: $(0,0) \mapsto (1,0)$;
- $\uparrow_i$: $0 \mapsto 1$ on coordinate $i$.

**Theorem 3.**
1. For any $\mathcal{F} = \{M_{i,j} : \{i,j\} \in E_M\} \cup \{I_{i,j} : (i,j) \in E_I\} \cup \{\uparrow_i : i \in U_1\}$ on $[n]$, deciding whether $\mathbf{1} \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$ is in **`P`**.
2. For any $\mathcal{F} = \{M_{i,j} : \{i,j\} \in E_M\} \cup \{C_{i,j} : (i,j) \in E_C\} \cup \{\uparrow_i : i \in U_1\}$ on $[n]$, deciding whether $\mathbf{1} \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$ is in **`P`**.

### Proof

**Part 1 ($\{M, I, \uparrow\}$).** Let $G_M = ([n], E_M)$ (undirected simple graph) and $G_I = ([n], E_I)$ (directed graph). Let $K_1, \dots, K_r \subseteq [n]$ be the source strongly connected components (SCCs having no incoming edge from outside $K_a$) of $G_I$ that satisfy $K_a \cap U_1 = \emptyset$.

**Claim 3.1.** $\mathbf{1} \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$ iff there exists a matching $\mu \subseteq E_M$ such that $V(\mu) \cap K_a \neq \emptyset$ for every $a \in [r]$.

*Proof.*
- ($\Longleftarrow$) Given such a matching $\mu$, start at $\mathbf{0}$ and apply $M_{i,j}$ for every $\{i,j\} \in \mu$ (since the edges in $\mu$ are pairwise disjoint, every endpoint is still $0$ when applied, and becomes $1$), then apply $\uparrow_i$ for every $i \in U_1$. Now every source SCC of $G_I$ contains at least one coordinate equal to $1$. Since every vertex in $G_I$ is reachable by a directed path from some source SCC (in the condensation DAG, every vertex is reachable from a source), every coordinate in $[n]$ is reachable in $G_I$ from a coordinate currently equal to $1$. Repeatedly applying $I_{i,j}$ along edges with $v_i = 1, v_j = 0$ turns all remaining $0$s into $1$s (since no operator flips $1 \to 0$), reaching $\mathbf{1}$.
- ($\Longrightarrow$) Let $v^{(0)} = \mathbf{0}, v^{(1)}, \dots, v^{(L)} = \mathbf{1}$ be a sequence using operators in $\mathcal{F}$, dropping identity steps. Because every operator in $\mathcal{F}$ is inflationary, no coordinate flips $0 \to 1$ more than once. Hence the set $\mu \subseteq E_M$ of pairs $\{i,j\}$ whose operator $M_{i,j}$ occurs in the sequence consists of pairwise disjoint pairs (a matching in $G_M$). Take any $a \in [r]$, and let $s \in [L]$ be the smallest index such that some $w \in K_a$ has $v^{(s)}_w = 1$. The step $s$ cannot apply $\uparrow_w$ (since $K_a \cap U_1 = \emptyset$). It cannot apply $I_{u, w}$ either: since $K_a$ is a source SCC of $G_I$, every edge $(u, w) \in E_I$ with $w \in K_a$ has $u \in K_a$, and by minimality of $s$ we have $v^{(s-1)}_u = 0$, so $I_{u, w}$ would act as the identity. Therefore step $s$ must apply $M_{w, z}$ (or $M_{z, w}$) for some $z$, so $\{w, z\} \in \mu$ and $w \in V(\mu) \cap K_a \neq \emptyset$. $\square$

*(If $r = 0$, the empty matching suffices and the answer is immediately YES.)*

To decide the condition of Claim 3.1 in polynomial time, let $W = \bigcup_{a=1}^r K_a$ (a disjoint union, as distinct SCCs are disjoint). Define two matroids on ground set $W$:
1. The **partition matroid** $\mathcal{P}$: $T \subseteq W$ is independent iff $|T \cap K_a| \le 1$ for every $a \in [r]$.
2. The **restricted matching matroid** $\mathcal{M}$: $T \subseteq W$ is independent iff there exists a matching $\mu \subseteq E_M$ with $T \subseteq V(\mu)$.

That $\mathcal{M}$ is a matroid (Edmonds–Fulkerson 1965) follows in four lines: it is trivially hereditary ($\emptyset$ is covered by $\emptyset$, and subsets of $V(\mu)$ are covered by $\mu$). For augmentation, let $S_1, S_2 \subseteq W$ be covered by matchings $\mu_1, \mu_2$ of $G_M$ with $|S_2| > |S_1|$. If some $v \in S_2 \setminus S_1$ lies in $V(\mu_1)$, then $\mu_1$ already covers $S_1 \cup \{v\}$. Otherwise $(S_2 \setminus S_1) \cap V(\mu_1) = \emptyset$. Consider the symmetric difference $\mu_1 \triangle \mu_2$, whose connected components are vertex-disjoint paths and even cycles. Every $v \in S_2 \setminus S_1$ belongs to $V(\mu_2) \setminus V(\mu_1)$ and is therefore an endpoint of a path component $P_v$. Since $|S_2 \setminus S_1| > |S_1 \setminus S_2| \ge |(S_1 \setminus S_2) \setminus V(\mu_2)|$ and distinct path components have disjoint endpoint sets (so the map sending each $v \in S_2 \setminus S_1$ to the other endpoint $w(v)$ of $P_v$ is injective on $S_2 \setminus S_1$), there exists $v \in S_2 \setminus S_1$ whose path component $P_v$ has its other endpoint $w = w(v) \notin (S_1 \setminus S_2) \setminus V(\mu_2)$. Note that $w \notin V(\mu_1) \cap V(\mu_2)$ (as $w$ is an endpoint of $P_v$), which excludes all of $S_1 \cap V(\mu_2)$ (including $S_1 \cap S_2$); hence $w \notin S_1$ (and indeed $P_v$ flips $\mu_1$ to $\mu_1' = \mu_1 \triangle E(P_v)$, a matching in $G_M$ covering $S_1 \cup \{v\}$).

Clearly, a matching $\mu \subseteq E_M$ hits every $K_a$ ($a \in [r]$) iff $\mathcal{P}$ and $\mathcal{M}$ have a common independent set $T$ of size $r$ (pick one vertex $v_a \in V(\mu) \cap K_a$ from each $K_a$; conversely, any common independent set of size $r$ has $|T \cap K_a| = 1$ for all $a$ and is covered by some matching $\mu$).

Independence in $\mathcal{P}$ is trivial to test in $O(n)$ time. Independence of $T \subseteq W$ in $\mathcal{M}$ reduces to perfect matching in polynomial time: form $J_T$ from $G_M$ by adding all edges between distinct vertices of $R = [n] \setminus T$, and if $n$ is odd adding one extra vertex $d$ adjacent to all vertices of $R$. Then $T$ is covered by a matching in $G_M$ iff $J_T$ has a perfect matching:
- ($\Longrightarrow$) If matching $\mu$ of $G_M$ covers $T$, the set $Q = [n] \setminus V(\mu) \subseteq R$ satisfies $|Q| \equiv n \pmod 2$, so $Q \cup D$ (with $D = \{d\}$ if $n$ odd, else $\emptyset$) has even size and induces a clique in $J_T$, admitting a perfect matching whose union with $\mu$ is a perfect matching of $J_T$.
- ($\Longleftarrow$) Deleting all edges of a perfect matching of $J_T$ that have both endpoints in $R \cup D$ leaves a matching of $G_M$ covering every vertex of $T$ (as vertices of $T$ have no incident edges in $R \cup D$ except edges of $G_M$).

Since the source SCCs $K_1, \dots, K_r$ are computed in linear time (Tarjan's algorithm), and both matroids admit polynomial-time independence oracles, Edmonds' matroid intersection algorithm finds a maximum-cardinality common independent set in polynomial time and checks whether its size equals $r$.

**Part 2 ($\{M, C, \uparrow\}$).** Given $\mathcal{F} = \{M_{i,j} : \{i,j\} \in E_M\} \cup \{C_{i,j} : (i,j) \in E_C\} \cup \{\uparrow_i : i \in U_1\}$, construct the dual family $\mathcal{F}^* = \{M_{i,j} : \{i,j\} \in E_M\} \cup \{I_{j,i} : (i,j) \in E_C\} \cup \{\uparrow_i : i \in U_1\}$ (reversing each arc of $C$ into an arc of $I$). For any $u \in \{0,1\}^n$, let $\bar{u} \in \{0,1\}^n$ denote its bitwise complement ($\bar{u}_k = 1 - u_k$). Checking all four pairs in $\{0,1\}^2$ gives, for any distinct $u, v \in \{0,1\}^n$:
- $M_{i,j}(u) = v \iff (u_i,u_j)=(0,0),\, (v_i,v_j)=(1,1)$ (other coords equal) $\iff (\bar{v}_i,\bar{v}_j)=(0,0),\, (\bar{u}_i,\bar{u}_j)=(1,1)$ (other coords equal) $\iff M_{i,j}(\bar{v}) = \bar{u}$;
- $C_{i,j}(u) = v \iff (u_i,u_j)=(0,0),\, (v_i,v_j)=(1,0)$ (other coords equal) $\iff (\bar{v}_j,\bar{v}_i)=(1,0),\, (\bar{u}_j,\bar{u}_i)=(1,1)$ (other coords equal) $\iff I_{j,i}(\bar{v}) = \bar{u}$;
- $\uparrow_i(u) = v \iff u_i = 0,\, v_i = 1$ (other coords equal) $\iff \bar{v}_i = 0,\, \bar{u}_i = 1$ (other coords equal) $\iff \uparrow_i(\bar{v}) = \bar{u}$.

Hence $v^{(0)} = \mathbf{0}, v^{(1)}, \dots, v^{(L)} = \mathbf{1}$ is a non-stuttering sequence under $\mathcal{F}$ iff $\overline{v^{(L)}} = \mathbf{0}, \overline{v^{(L-1)}}, \dots, \overline{v^{(0)}} = \mathbf{1}$ is a non-stuttering sequence under $\mathcal{F}^*$. Therefore $\mathbf{1} \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\}) \iff \mathbf{1} \in \mathrm{Cl}_{\mathcal{F}^*}(\{\mathbf{0}\})$, which is decided in polynomial time by Part 1. $\square$

---

## Verification

[verify.py](verify.py) (zero-float, AST-clean, exit `0` under `.venv/bin/python -B -W error -u`) exhaustively verifies:
1. **Theorem 1** (`3-SAT` $\to$ $\mathrm{2CoordMem}_{A,S}$): checks pairwise-distinct coordinate pairs, syntactic subclass, length bound $L \le 2N+M$, idempotence/single-pattern property of the split $\mathrm{Choose}/\mathrm{Clear}/S$ variant, and exact equivalence between brute-force `3-SAT` satisfiability and exact BFS reachability in $\{0,1\}^n$ for all non-trivial formulas up to $N=3, M=3$ (plus corner cases $N=0,M=0$, $N=2,M=0$, tautologies, duplicate literals, and empty clause), as well as the split variant on a full battery of satisfiable and unsatisfiable `3-SAT` instances.
2. **Theorem 2** (exact $O_{i,j}$ analog, including degenerate $O_{i,i}$): compares exact BFS closure membership $t \in \mathrm{Cl}_{\mathcal{F}}(\mathcal{S})$ against the exact perfect-matching reduction $H_U$ on all pairs of graphs/loop-sets up to $n = 4$ (and randomized stress cases at $n = 5, 6$).
3. **Theorem 3** ($\{M, I, \uparrow\}$ and $\{M, C, \uparrow\}$ with $\mathcal{S}=\{\mathbf{0}\}, t=\mathbf{1}$): compares exact BFS reachability against Claim 3.1 (source SCC hitting matching), against the exact matroid-intersection characterization (checking the matroid augmentation axiom directly on all small graphs too), and verifies the exact $\{M, C, \uparrow\} \leftrightarrow \{M, I, \uparrow\}$ bitwise-complement duality across hundreds of small instances (including $n=4, 5$).

---

## Scope and Non-Claims

- **Settled:** Theorems 1–3 above (including the idempotent single-pattern variant of Theorem 1).
- **Not claimed:** Whether membership for *general* (unrestricted) unary 2-coordinate operators is `PSPACE`-complete vs. in `NP` (or intermediate); the complexity of the combined inflationary family $\{M, I, C, \uparrow\}$ with $\mathcal{S}=\{\mathbf{0}\}, t=\mathbf{1}$; and Open problems 1, 2, and 4 of Mary & Strozecki (*DMTCS* **21**(3):22).
- This is an **internally audited written proof** accompanied by finite exact computational checks ([verify.py](verify.py)); it is **not** formalized in Lean 4 and does **not** constitute external peer review.
