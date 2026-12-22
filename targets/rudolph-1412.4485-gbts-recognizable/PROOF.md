# Proof: Recognizability (Decidability) of Greedy Bounded-Treewidth Sets (`gbts`)

## 1. Preliminaries and Exact Definitions

Following Rudolph, Thomazo, Baget, and Mugnier [1] (`arXiv:1412.4485v1`, `sec-preliminaries.tex` L5–68 and `sec-gbts.tex` L19–139), a finite set $\mathcal{R}$ of existential rules consists of formulas $R = B[\mathbf{x}, \mathbf{y}] \to H[\mathbf{y}, \mathbf{z}]$, where:
- $B = \mathrm{body}(R)$ and $H = \mathrm{head}(R)$ are finite sets of atoms over predicates (no function symbols other than constants),
- $\mathrm{fr}(R) := \mathbf{y} = \mathrm{vars}(B) \cap \mathrm{vars}(H)$ is the *frontier* of $R$,
- $\mathrm{ex}(R) := \mathbf{z} = \mathrm{vars}(H) \setminus \mathrm{fr}(R)$ are the *existential variables* of $R$,
- $\mathbf{x} = \mathrm{vars}(B) \setminus \mathrm{fr}(R)$ are the *non-frontier body variables* of $R$.

Let $\Sigma$ be the finite set of predicate symbols occurring in $\mathcal{R}$, let $\mathcal{C}_{\mathcal{R}}$ be the finite set of constants occurring in $\mathcal{R}$, and let $W_{\mathcal{R}} := \max(\{0\} \cup \{|\mathrm{vars}(\mathrm{head}(R))| : R \in \mathcal{R}\})$.

Given a fact $F$ and rule $R$ with homomorphism $\pi : \mathrm{body}(R) \to F$ (fixing all constants in $\mathcal{C}_{\mathcal{R}}$), the oblivious rule application is $\alpha(F, R, \pi) := F \cup \pi^{\mathrm{safe}}(\mathrm{head}(R))$, where $\pi^{\mathrm{safe}}$ maps each $y \in \mathrm{fr}(R)$ to $\pi(y)$, fixes constants, and maps each $e \in \mathrm{ex}(R)$ to a distinct fresh variable not occurring previously. An $\mathcal{R}$-derivation $S = (F_0), (R_0, \pi_0, F_1), \dots, (R_{k-1}, \pi_{k-1}, F_k)$ satisfies $F_{i+1} = \alpha(F_i, R_i, \pi_i)$; let $A_j := \pi_j^{\mathrm{safe}}(\mathrm{head}(R_j))$ for $0 \le j < k$, and let $T_0 := \mathrm{vars}(F_0) \cup \mathcal{C}$ (where $\mathcal{C}$ is the set of constants in $(F_0, \mathcal{R})$).

- $S$ is **greedy** if for every $i$ with $0 < i < k$, there exists $j < i$ such that $\pi_i(\mathrm{fr}(R_i)) \subseteq \mathrm{vars}(A_j) \cup T_0$. *(Note: $i = 0$ is always greedy since $\pi_0(\mathrm{fr}(R_0)) \subseteq \mathrm{terms}(F_0) \subseteq T_0$.)*
- $\mathcal{R}$ is **`gbts`** if for every finite fact $F_0$, every $\mathcal{R}$-derivation from $F_0$ is greedy.
- For a greedy derivation $S = (F_0, \dots, F_k)$, its **derivation tree** $\mathit{DT}(S)$ has nodes $B_0, B_1, \dots, B_k$ with $\mathrm{terms}(B_0) := T_0$, $\mathrm{terms}(B_{j+1}) := \mathrm{vars}(A_j) \cup T_0$ ($0 \le j < k$), and the parent of $B_{j+1}$ is the node $B_p$ with the smallest $p \le j$ such that $\pi_j(\mathrm{fr}(R_j)) \subseteq \mathrm{terms}(B_p)$.

**Trivial case:** If $W_{\mathcal{R}} = 0$ (or if $\Sigma$ contains no predicate of arity $\ge 1$), then every rule has $\mathrm{fr}(R) = \emptyset$, so $\mathcal{R}$ is trivially `gbts` and our algorithm outputs **YES** immediately. Assume henceforth that $W_{\mathcal{R}} \ge 1$ and $\Sigma$ contains at least one predicate of arity $\ge 1$.

---

## 2. Critical-Instance Reduction and Pairwise Bag Separation

Fix one fresh variable $a \notin \mathcal{C}_{\mathcal{R}}$, set $D_0 := \{a\} \cup \mathcal{C}_{\mathcal{R}}$, and define the finite **critical fact**
$$F_{\mathrm{crit}} := \{p(t_1, \dots, t_{\mathrm{ar}(p)}) : p \in \Sigma,\; t_1, \dots, t_{\mathrm{ar}(p)} \in D_0\}.$$
Since $\Sigma$ has a predicate of arity $\ge 1$, we have $\mathrm{vars}(F_{\mathrm{crit}}) = \{a\}$, so the initial term set of $F_{\mathrm{crit}}$ with $\mathcal{R}$ is exactly $T'_0 = \mathrm{vars}(F_{\mathrm{crit}}) \cup \mathcal{C}_{\mathcal{R}} = D_0$. *(Equivalently, $a \notin \mathcal{C}_{\mathcal{R}}$ may be taken to be a fresh constant, making $F_{\mathrm{crit}}$ a finite ground database with $T'_0 = \mathrm{con}(F_{\mathrm{crit}}, \mathcal{R}) = D_0$; thus Lemma 1 and Theorem 1 apply verbatim both to arbitrary finite facts as in [1] and to finite ground databases as in [2].)*

### Lemma 1 (Critical-Instance Reduction)
$\mathcal{R} \notin \mathrm{gbts}$ if and only if there exists a non-greedy $\mathcal{R}$-derivation starting from $F_{\mathrm{crit}}$.

**Proof.** ($\Leftarrow$) Immediate, since $F_{\mathrm{crit}}$ is a finite fact.

($\Rightarrow$) Suppose $S = (F_0), (R_0, \pi_0, F_1), \dots, (R_{k-1}, \pi_{k-1}, F_k)$ is a non-greedy $\mathcal{R}$-derivation from a finite fact $F_0$, with initial term set $T_0 = \mathrm{vars}(F_0) \cup \mathcal{C}$ and set of freshly introduced nulls $N$ (so $N \cap T_0 = \emptyset$ and we may choose $N$ disjoint from $D_0$). Define $h : T_0 \cup N \to D_0 \cup N$ by
$$h(t) := \begin{cases} c & \text{if } t = c \in \mathcal{C}_{\mathcal{R}}, \\ a & \text{if } t \in T_0 \setminus \mathcal{C}_{\mathcal{R}}, \\ t & \text{if } t \in N. \end{cases}$$
For any fact $F$, let $F|_\Sigma$ denote the subset of atoms whose predicate lies in $\Sigma$. Construct an $\mathcal{R}$-derivation $S' = (F'_0 := F_{\mathrm{crit}}), (R_0, \pi'_0, F'_1), \dots, (R_{k-1}, \pi'_{k-1}, F'_k)$ by setting $\pi'_i := h \circ \pi_i$ and reusing the exact same fresh nulls from $N$ at each step $i$. By induction on $i \in \{0, \dots, k\}$, we show $h(F_i|_\Sigma) \subseteq F'_i$ (and $S'$ is valid):
- For $i = 0$, every atom $p(\vec{t}) \in F_0|_\Sigma$ has $p \in \Sigma$ and $\vec{t} \in T_0^{\mathrm{ar}(p)}$, so $h(p(\vec{t})) \in F_{\mathrm{crit}} = F'_0$.
- Given $h(F_i|_\Sigma) \subseteq F'_i$, since $\pi_i(\mathrm{body}(R_i)) \subseteq F_i|_\Sigma$ and $h$ fixes $\mathcal{C}_{\mathcal{R}}$, $\pi'_i = h \circ \pi_i$ is a valid homomorphism from $\mathrm{body}(R_i)$ to $F'_i$. Reusing the same fresh variables from $N$ for $\mathrm{ex}(R_i)$ (valid since $N \cap D_0 = \emptyset$ and they were unused in prior steps) gives $A'_i := (\pi'_i)^{\mathrm{safe}}(\mathrm{head}(R_i)) = h(\pi_i^{\mathrm{safe}}(\mathrm{head}(R_i))) = h(A_i)$. Since $A_i = A_i|_\Sigma$, we obtain $h(F_{i+1}|_\Sigma) = h(F_i|_\Sigma) \cup h(A_i) \subseteq F'_i \cup A'_i = F'_{i+1}$.

Finally, let $i$ ($0 < i < k$) witness that $S$ is not greedy, so for every $j < i$ there exists $y_j \in \mathrm{fr}(R_i)$ with $z_j := \pi_i(y_j) \notin \mathrm{vars}(A_j) \cup T_0$. Thus $z_j \in N$ and $z_j \notin \mathrm{vars}(A_j)$. Since $h(T_0) \subseteq D_0$ is disjoint from $N$ and $h|_N = \mathrm{id}_N$, we have $\pi'_i(y_j) = h(z_j) = z_j \notin D_0$ and $\mathrm{vars}(A'_j) \cap N = \mathrm{vars}(h(A_j)) \cap N = \mathrm{vars}(A_j) \cap N \not\ni z_j$. Hence $\pi'_i(\mathrm{fr}(R_i)) \not\subseteq \mathrm{vars}(A'_j) \cup D_0$ for all $j < i$, so $S'$ is non-greedy. $\square$

### Lemma 2 (Pairwise Bag-Separation via Rooted Subtrees)
Let $S = (F_{\mathrm{crit}} = F_0), (R_0, \pi_0, F_1), \dots, (R_k, \pi_k, F_{k+1})$ ($k \ge 1$) be a **shortest** non-greedy $\mathcal{R}$-derivation from $F_{\mathrm{crit}}$. Then its prefix $S_{\le k} = (F_0, \dots, F_k)$ is greedy (with derivation tree $\mathfrak{T}_0 := \mathit{DT}(S_{\le k})$ on bags $B_0, \dots, B_k$), and there exist two distinct frontier variables $y_1, y_2 \in \mathrm{fr}(R_k)$ such that $w_1 := \pi_k(y_1) \notin D_0$, $w_2 := \pi_k(y_2) \notin D_0$, and **no bag $B_m$ ($0 \le m \le k$) of $\mathfrak{T}_0$ contains both $w_1$ and $w_2$**.

**Proof.** Minimality of $k$ implies $S_{\le k}$ is greedy and $(R_k, \pi_k)$ is non-greedy, so for every $m \in \{0, \dots, k\}$ we have $\pi_k(\mathrm{fr}(R_k)) \not\subseteq \mathrm{terms}(B_m)$ (noting $\mathrm{terms}(B_0) = D_0$ and $\mathrm{terms}(B_{j+1}) = \mathrm{vars}(A_j) \cup D_0$ for $0 \le j < k$). Set $Z := \pi_k(\mathrm{fr}(R_k)) \setminus D_0$. Since $\mathrm{terms}(B_0) = D_0$, $Z$ is nonempty; moreover, no bag $B_m$ contains all of $Z$.

For any null $z \in N \cap \mathrm{terms}(F_k)$, let $B_{m(z)}$ ($1 \le m(z) \le k$) be the unique bag where $z$ was freshly introduced, and set $T_z := \{B_m : z \in \mathrm{terms}(B_m)\}$. We verify that $T_z$ is a connected subtree of $\mathfrak{T}_0$ rooted at $B_{m(z)}$: clearly $z \in \mathrm{terms}(B_{m(z)})$ and $z \notin \mathrm{terms}(B_m)$ for $m < m(z)$; for any $m > m(z)$ with $z \in \mathrm{terms}(B_m) = \mathrm{vars}(A_{m-1}) \cup D_0$, since $z \notin D_0$ and $z$ is not fresh at step $m-1$, we have $z \in \pi_{m-1}(\mathrm{fr}(R_{m-1})) \subseteq \mathrm{terms}(\mathrm{parent}(B_m))$. By induction on $m$, walking up from any $B_m \in T_z$ stays in $T_z$ and terminates at $B_{m(z)}$.

Now pick $w_1 \in Z$ whose creation node $B_{m(w_1)}$ has **maximal depth** (distance from $B_0$) in $\mathfrak{T}_0$. Since $B_{m(w_1)}$ does not contain all of $Z$, there exists $w_2 \in Z$ with $w_2 \notin \mathrm{terms}(B_{m(w_1)})$, i.e., $B_{m(w_1)} \notin T_{w_2}$. We claim $T_{w_1} \cap T_{w_2} = \emptyset$. Suppose for contradiction that some bag $B \in T_{w_1} \cap T_{w_2}$. Then both $B_{m(w_1)}$ and $B_{m(w_2)}$ are ancestors-or-self of $B$. Since the ancestors of $B$ form a single chain in $\mathfrak{T}_0$, maximal depth of $B_{m(w_1)}$ implies that $B_{m(w_2)}$ is an ancestor-or-self of $B_{m(w_1)}$, so $B_{m(w_1)}$ lies on the tree path from $B_{m(w_2)}$ to $B$. Since $T_{w_2}$ is connected and contains both $B_{m(w_2)}$ and $B$, we get $B_{m(w_1)} \in T_{w_2}$, a contradiction.

Finally, $T_{w_1} \cap T_{w_2} = \emptyset$ implies $w_1 \ne w_2$ (as $w_1 \in T_{w_1}$). Choosing $y_1, y_2 \in \mathrm{fr}(R_k)$ with $\pi_k(y_1) = w_1$ and $\pi_k(y_2) = w_2$ yields $y_1 \ne y_2$ satisfying the lemma. $\square$

---

## 3. The 3-Copy Canonical Greedy Chase Tree $\mathfrak{T}^*$

Fix a canonical ordering of the variables of $\mathrm{ex}(R)$ for every $R \in \mathcal{R}$. Define the finite edge-index alphabet
$$\mathcal{I} := \bigl\{(R, \mu, c) : R \in \mathcal{R},\; \mu : \mathrm{fr}(R) \to D_0 \cup \{1, \dots, W_{\mathcal{R}}\},\; c \in \{1, 2, 3\}\bigr\},$$
and set $k := \max(2, |\mathcal{I}|)$. Consider the infinite full $k$-ary tree $T_k = \{1, \dots, k\}^*$ with root $\varepsilon$ and successor functions $s_1, \dots, s_k$ (fixing an injection $\mathcal{I} \hookrightarrow \{1, \dots, k\}$, writing $s_{(R,\mu,c)}(u)$ for the corresponding child of $u$; any unused successor indices in $\{1, \dots, k\} \setminus \mathcal{I}$ are always absent).

For any subset $P \subseteq V(T_k)$ that is prefix-closed and contains $\varepsilon$, we deterministically assign **slot metadata** to each node $v \in P$ using only the edge index entering $v$:
- If $v = \varepsilon$: all slots $1, \dots, W_{\mathcal{R}}$ are **inactive**; the generated atoms of $\varepsilon$ are $\mathrm{gen}(\varepsilon) := F_{\mathrm{crit}}$.
- If $v = s_{(R,\mu,c)}(u)$ with $\mathrm{ex}(R) = (e_1, \dots, e_r)$: let $(t_1, \dots, t_s)$ list in ascending order the distinct elements of $\mu(\mathrm{fr}(R)) \cap \{1, \dots, W_{\mathcal{R}}\}$. Note $s + r \le |\mathrm{fr}(R)| + |\mathrm{ex}(R)| = |\mathrm{vars}(\mathrm{head}(R))| \le W_{\mathcal{R}}$. Assign:
  - for $1 \le i \le s$: slot $i$ is **$\mathrm{reuse}(t_i)$** (active);
  - for $1 \le m \le r$: slot $s + m$ is **$\mathrm{fresh}(e_m)$** (active);
  - all remaining slots $s + r + 1, \dots, W_{\mathcal{R}}$ are **inactive**.

Call a triple $(R, \mu, c) \in \mathcal{I}$ **valid-at-$u$** (for $u \in P$) if:
- when $u = \varepsilon$: $\mu(\mathrm{fr}(R)) \subseteq D_0$;
- when $u \ne \varepsilon$: every $y \in \mathrm{fr}(R)$ with $\mu(y) \in \{1, \dots, W_{\mathcal{R}}\}$ lands on an **active** slot of $u$, **and** at least one $y \in \mathrm{fr}(R)$ lands on a **fresh** slot of $u$.

*(Minimality: for a valid child $v = s_{(R,\mu,c)}(u)$, $u$ is the unique shallowest ancestor containing all nulls reused by $v$.)*

A prefix-closed subset $P \subseteq V(T_k)$ containing $\varepsilon$ whose every non-root node $v = s_{(R,\mu,c)}(u) \in P$ is valid-at-$u$ induces a well-defined relational structure (fact) $\mathfrak{C}(P)$ over domain $D_0 \sqcup N(P)$, where:
- $N(P) := \{(z, t) : z \in P,\; \text{slot } t \text{ of } z \text{ is fresh}\}$ is the set of null identities;
- every active slot $(v, b)$ ($v \in P$) evaluates to a unique null $\mathrm{cr}(v, b) \in N(P)$ by following $\mathrm{reuse}$ pointers upward to its unique **creation slot** (always in $P$ because $P$ is prefix-closed);
- writing $\hat{\mu}_v(y) := \mu(y)$ if $\mu(y) \in D_0$ and $\mathrm{cr}(u, \mu(y))$ if $\mu(y) \in \{1, \dots, W_{\mathcal{R}}\}$ (and mapping each $e_m \in \mathrm{ex}(R)$ to $(v, s + m) \in N(P)$ and fixing constants in $\mathcal{C}_{\mathcal{R}}$), the generated atoms of $v$ are $\mathrm{gen}(v) := \hat{\mu}_v(\mathrm{head}(R))$;
- the structure is $\mathfrak{C}(P) := \bigcup_{v \in P} \mathrm{gen}(v)$.

Define the **term set** of a node $v \in P$ as $\mathrm{terms}(v) := D_0 \cup \{\mathrm{cr}(v, b) : b \text{ active at } v\}$. For any null $w \in N(P)$, its occurrence set $T_w(P) := \{v \in P : w \in \mathrm{terms}(v)\}$ is a connected subtree of $P$ rooted at $\mathrm{creator}(w) := z$ (where $w = (z, t)$).

Now construct the **3-copy canonical greedy chase tree** $P^* \subseteq V(T_k)$ in stages:
- $K^*_0 := \{\varepsilon\}$;
- for $t \ge 0$, let $K^*_{t+1} := K^*_t \cup \{s_{(R,\mu,c)}(u) : u \in K^*_t,\; (R,\mu,c) \in \mathcal{I} \text{ valid-at-}u,\; \mathfrak{C}(K^*_t) \models \exists \mathbf{x}\, \mathrm{body}(R)[\mathbf{x}, \hat{\mu}_u(\mathrm{fr}(R))]\}$ (writing $\hat{\mu}_u(y) := \mu(y)$ if $\mu(y) \in D_0$ and $\mathrm{cr}(u, \mu(y))$ otherwise);
- $P^* := \bigcup_{t \ge 0} K^*_t$.

*(Clearly $P^*$ is prefix-closed, contains $\varepsilon$, and every non-root node $v = s_{(R,\mu,c)}(u) \in P^*$ is valid-at-$u$.)*

### Lemma 3 (Exact Characterization on $P^*$)
$\mathcal{R} \notin \mathrm{gbts}$ if and only if there exist a rule $R^* \in \mathcal{R}$, distinct variables $y_1, y_2 \in \mathrm{fr}(R^*)$, and a homomorphism $\pi^* : \mathrm{body}(R^*) \to \mathfrak{C}(P^*)$ such that $\pi^*(y_1), \pi^*(y_2) \in N(P^*)$ and **no node $v \in P^*$ contains both $\pi^*(y_1)$ and $\pi^*(y_2)$ in $\mathrm{terms}(v)$**.

**Proof.**
**($\Leftarrow$)** Suppose $R^*, y_1, y_2, \pi^*$ witness the right-hand side. Since $\mathrm{body}(R^*)$ is finite and $P^* = \bigcup_{t \ge 0} K^*_t$, there exists a finite stage $t \ge 0$ such that $\pi^*(\mathrm{body}(R^*)) \subseteq \mathfrak{C}(K^*_t)$. Note $K^*_t$ is a finite prefix-closed subset of $P^*$. List the nodes of $K^*_t$ in non-decreasing stage order as $v_0 = \varepsilon, v_1, \dots, v_m$ (so each $v_{j+1}$ enters at some stage $t_j + 1 \le t$, with parent $u \in K^*_{t_j}$ and body satisfied in $\mathfrak{C}(K^*_{t_j}) \subseteq \mathfrak{C}(\{v_0, \dots, v_j\})$). This defines a valid finite $\mathcal{R}$-derivation $S = (F_{\mathrm{crit}} = F_0), F_1, \dots, F_m$ where the atoms added at step $j$ are precisely $\mathrm{gen}(v_{j+1})$ (using the exact fresh nulls $\{(v_{j+1}, s+m)\}$ introduced at $v_{j+1}$!).
- For every $0 \le j < m$, $\hat{\mu}_{v_{j+1}}(\mathrm{fr}(R_{v_{j+1}})) \subseteq \mathrm{terms}(u) = \mathrm{vars}(A_{q-1}) \cup D_0$ (where $u = v_q$ with $q \le j$, or $D_0$ if $u = \varepsilon$), so $S$ is greedy!
- Moreover, $\mathrm{vars}(A_j) \cup D_0 = \mathrm{terms}(v_{j+1})$ for all $0 \le j < m$, and $D_0 = \mathrm{terms}(v_0)$.
- Since no node $v \in P^*$ (hence no $v_j \in K^*_t$) contains both $\pi^*(y_1)$ and $\pi^*(y_2)$ in $\mathrm{terms}(v)$, appending $(R^*, \pi^*)$ to $S$ yields a non-greedy $\mathcal{R}$-derivation from $F_{\mathrm{crit}}$ (as $\pi^*(y_1), \pi^*(y_2) \notin D_0$). Thus $\mathcal{R} \notin \mathrm{gbts}$.

**($\Rightarrow$)** Suppose $\mathcal{R} \notin \mathrm{gbts}$. By Lemmas 1 and 2, there exists a shortest non-greedy $\mathcal{R}$-derivation $S = (F_{\mathrm{crit}} = F_0), (R_0, \pi_0, F_1), \dots, (R_k, \pi_k, F_{k+1})$ ($k \ge 1$) with greedy prefix $S_{\le k}$ (derivation tree $\mathfrak{T}_0$ on $B_0, \dots, B_k$) and distinct $y_1, y_2 \in \mathrm{fr}(R_k)$ such that $w_1 := \pi_k(y_1) \notin D_0$, $w_2 := \pi_k(y_2) \notin D_0$, and $T_{w_1} \cap T_{w_2} = \emptyset$ in $\mathfrak{T}_0$. Let $r_1 := B_{m(w_1)}$ and $r_2 := B_{m(w_2)}$ be the unique creation bags of $w_1$ and $w_2$ in $\mathfrak{T}_0$ (so $r_1 \ne r_2$, and $m(w_1), m(w_2) \ge 1$).

Construct by induction on $i = 0, 1, \dots, k$ a node map $g : \{B_0, \dots, B_k\} \to P^*$ and a term map $\gamma : \mathrm{terms}(F_k) \to D_0 \sqcup N(P^*)$ satisfying:
1. $\gamma|_{D_0} = \mathrm{id}_{D_0}$, and $\gamma(x) \in N(P^*)$ for every null $x \in \mathrm{terms}(F_k) \setminus D_0$;
2. $\gamma(\mathrm{terms}(B_i)) = \mathrm{terms}(g(B_i))$ for all $0 \le i \le k$;
3. $\gamma(F_i) \subseteq \mathfrak{C}(P^*)$ for all $0 \le i \le k$;
4. for every $1 \le i \le k$, the final edge component $c$ of $g(B_i)$ is $c = 1$ if $B_i = r_1$, $c = 2$ if $B_i = r_2$, and $c = 3$ otherwise; and for every null $x$ freshly created at $B_i$, $\gamma(x)$ is the corresponding fresh null created at $g(B_i)$ (so $\mathrm{creator}(\gamma(x)) = g(\mathrm{creator}(x))$).

*Inductive construction:*
- **Base ($i = 0$):** Set $g(B_0) := \varepsilon$ and $\gamma(t) := t$ for all $t \in D_0$. Properties (1)–(4) hold immediately since $\mathrm{terms}(B_0) = D_0 = \mathrm{terms}(\varepsilon)$ and $F_0 = F_{\mathrm{crit}} = \mathrm{gen}(\varepsilon) \subseteq \mathfrak{C}(P^*)$.
- **Step ($i - 1 \to i$, $i \ge 1$):** Bag $B_i$ comes from applying $(R_{i-1}, \pi_{i-1})$ to $F_{i-1}$, with parent $B_p$ ($p < i$) satisfying $\pi_{i-1}(\mathrm{fr}(R_{i-1})) \subseteq \mathrm{terms}(B_p)$. Set $Z_i := \gamma(\pi_{i-1}(\mathrm{fr}(R_{i-1}))) \cap N(P^*)$.
  - If $Z_i = \emptyset$, set $u^* := \varepsilon$.
  - If $Z_i \ne \emptyset$, note by (2) that every $z \in Z_i$ lies in $\mathrm{terms}(g(B_p))$, so $\mathrm{creator}(z)$ is an ancestor-or-self of $g(B_p)$ in $P^*$. Since ancestors of $g(B_p)$ form a single chain, let $u^*$ be the element of $\{\mathrm{creator}(z) : z \in Z_i\}$ of **maximal depth**; then every $z \in Z_i$ lies in $\mathrm{terms}(u^*)$ (by connectedness of $T_z(P^*)$), and at least one $z^* \in Z_i$ sits in a **fresh** slot of $u^*$.
  - Define $\mu : \mathrm{fr}(R_{i-1}) \to D_0 \cup \{1, \dots, W_{\mathcal{R}}\}$ by setting $\mu(y) := \gamma(\pi_{i-1}(y))$ if $\gamma(\pi_{i-1}(y)) \in D_0$, and otherwise choosing the unique active slot $b$ of $u^*$ with $\mathrm{cr}(u^*, b) = \gamma(\pi_{i-1}(y))$. *(Uniqueness holds because distinct active slots at a single node of $P^*$ always have distinct creation slots: each $\mathrm{reuse}(t_i)$ lists a distinct slot of the parent, and each $\mathrm{fresh}(e_m)$ is newly created here!)*
  - Set $c := 1$ if $B_i = r_1$, $c := 2$ if $B_i = r_2$, and $c := 3$ otherwise. Then $(R_{i-1}, \mu, c) \in \mathcal{I}$ is valid-at-$u^*$.
  - By (3), $\gamma \circ \pi_{i-1}$ is a homomorphism from $\mathrm{body}(R_{i-1})$ into $\mathfrak{C}(P^*)$ extending $\hat{\mu}_{u^*}$ on $\mathrm{fr}(R_{i-1})$. Since $\mathrm{body}(R_{i-1})$ is finite and $P^* = \bigcup_t K^*_t$, both $u^*$ and the image $\gamma(\pi_{i-1}(\mathrm{body}(R_{i-1})))$ lie in some finite stage $K^*_t$, so $v := s_{(R_{i-1}, \mu, c)}(u^*) \in K^*_{t+1} \subseteq P^*$.
  - Set $g(B_i) := v$, and map the $m$-th fresh variable $e_m \in \mathrm{ex}(R_{i-1})$ introduced at $B_i$ to the fresh null $(v, s + m) \in N(P^*)$. Properties (1)–(4) immediately hold at step $i$.

Now set $\pi^* := \gamma \circ \pi_k : \mathrm{body}(R_k) \to \mathfrak{C}(P^*)$ (valid by (3)). By (1), $\pi^*(y_1) = \gamma(w_1) \in N(P^*)$ and $\pi^*(y_2) = \gamma(w_2) \in N(P^*)$. By (4), $g(r_1)$ is the **unique** node in $\{g(B_0), \dots, g(B_k)\}$ whose final edge component is $1$, and $g(r_2)$ is the **unique** node whose final edge component is $2$ (in particular $g(r_1) \ne g(r_2)$). Hence for any null $x \in \mathrm{terms}(F_k) \setminus D_0$:
$$\gamma(x) = \gamma(w_1) \implies g(\mathrm{creator}(x)) = \mathrm{creator}(\gamma(x)) = \mathrm{creator}(\gamma(w_1)) = g(r_1) \implies \mathrm{creator}(x) = r_1 \implies x = w_1,$$
where the last implication holds because $\gamma$ maps the distinct fresh variables created at $r_1$ to distinct fresh slots of $g(r_1)$. Symmetrically, $\gamma(x) = \gamma(w_2) \implies x = w_2$.

Finally, suppose for contradiction that some node $v \in P^*$ satisfies $\gamma(w_1), \gamma(w_2) \in \mathrm{terms}(v)$. Then both $g(r_1) = \mathrm{creator}(\gamma(w_1))$ and $g(r_2) = \mathrm{creator}(\gamma(w_2))$ are ancestors-or-self of $v$. Since $g(r_1) \ne g(r_2)$, without loss of generality $g(r_1)$ is a proper ancestor of $g(r_2)$. Since $T_{\gamma(w_1)}(P^*)$ is connected and contains both $g(r_1)$ and $v$, we obtain $\gamma(w_1) \in \mathrm{terms}(g(r_2)) = \gamma(\mathrm{terms}(r_2))$ (by (2)). Thus $\gamma(w_1) = \gamma(x)$ for some $x \in \mathrm{terms}(r_2)$, forcing $x = w_1$, so $r_2 \in T_{w_1} \cap T_{w_2}$ — contradicting $T_{w_1} \cap T_{w_2} = \emptyset$! $\square$

---

## 4. Exact MSO Encoding in $S_k S$ and Decidability

Work in the monadic second-order theory $S_k S$ of the full $k$-ary infinite tree $T_k = \{1, \dots, k\}^*$ (with root $\varepsilon$, successor functions $s_1, \dots, s_k$, and definable prefix order $\preceq$, strict prefix $\prec$, child relation $x \prec_{\mathrm{child}} y := \bigvee_{i=1}^k y = s_i(x)$, and parent relation). Recall that every edge index $(R, \mu, c) \in \mathcal{I}$ maps to a unique successor $s_{(R,\mu,c)}$; thus, for any fixed $1 \le b, a \le W_{\mathcal{R}}$, the predicates:
- $\mathrm{Active}(v, b)$ (slot $b$ of $v$ is active),
- $\mathrm{Fresh}(v, b)$ (slot $b$ of $v$ is fresh),
- $\mathrm{Reuse}(v, b, a)$ (slot $b$ of $v$ is $\mathrm{reuse}(a)$),
- $\mathrm{ValidChild}(u, R, \mu)$ (for $(R, \mu, c) \in \mathcal{I}$),
- $\mathrm{IsRoot}(v) := (v = \varepsilon)$

are all finite quantifier-free/first-order Boolean combinations of $\bigvee_{(R,\mu,c) \in S} \exists u\; (v = s_{(R,\mu,c)}(u))$ (for appropriate finite subsets $S \subseteq \mathcal{I}$), hence explicitly definable in $S_k S$.

Using one free monadic set variable $P \subseteq V(T_k)$ (representing $\mathrm{Present}$), define the following explicit MSO formulas:

1. **Creation-slot and equality predicates:**
   $$\begin{aligned}
   \mathrm{Creates}(z, t; w, r) &:\equiv z \preceq w \land \mathrm{Fresh}(z, t) \land \exists Q_1, \dots, Q_{W_{\mathcal{R}}}\Bigl(
     \mathrm{disj}(Q_1, \dots, Q_{W_{\mathcal{R}}}) \land z \in Q_t \land w \in Q_r \\
   &\quad \land \forall x\;\bigl((z \prec x \land x \preceq w) \to \bigvee_{b=1}^{W_{\mathcal{R}}} x \in Q_b\bigr) \\
   &\quad \land \forall x, y\;\bigl((z \preceq x \land x \prec_{\mathrm{child}} y \land y \preceq w) \to \bigwedge_{a, b = 1}^{W_{\mathcal{R}}} ((x \in Q_a \land y \in Q_b) \to \mathrm{Reuse}(y, b, a))\bigr)\Bigr), \\
   \mathrm{SlotEq}(w, r; u, s) &:\equiv \exists z\;\bigvee_{t=1}^{W_{\mathcal{R}}} \bigl(\mathrm{Creates}(z, t; w, r) \land \mathrm{Creates}(z, t; u, s)\bigr), \\
   \mathrm{SameBag}_2(P; u_1, s_1; u_2, s_2) &:\equiv \exists v \in P\;\bigvee_{a, b = 1}^{W_{\mathcal{R}}} \bigl(\mathrm{Active}(v, a) \land \mathrm{Active}(v, b) \land \mathrm{SlotEq}(v, a; u_1, s_1) \land \mathrm{SlotEq}(v, b; u_2, s_2)\bigr).
   \end{aligned}$$
   *(Verify: for any prefix-closed $X$ with $\varepsilon \in X$ and active slots $(w, r), (u, s)$ with $w, u \in X$, $\mathrm{Creates}(z, t; w, r)$ holds iff $(z, t) = \mathrm{cr}(w, r)$ [and $z \in X$ automatically], so $\mathrm{SlotEq}(w, r; u, s)$ holds iff $\mathrm{cr}(w, r) = \mathrm{cr}(u, s)$, and $\mathrm{SameBag}_2(P; u_1, s_1; u_2, s_2)$ holds iff there is $v \in P$ with $\mathrm{cr}(u_1, s_1), \mathrm{cr}(u_2, s_2) \in \mathrm{terms}(v)$.)*

2. **Atom and rule-body satisfaction in $\mathfrak{C}(X)$:**
   For any set variable $X$, rule $R \in \mathcal{R}$ with $\mathrm{body}(R) = \{p_1(\vec{a}_1), \dots, p_\ell(\vec{a}_\ell)\}$, fixed list of variables $V_{\mathrm{fix}} \subseteq \mathrm{vars}(\mathrm{body}(R))$ (each assigned either a fixed element of $D_0$ or an active slot pair $(u_v, b_v)$ with $u_v \in X$), and remaining free variables $V_{\mathrm{free}} := \mathrm{vars}(\mathrm{body}(R)) \setminus V_{\mathrm{fix}}$:
   The formula $\mathrm{BodySat}(X, R, \text{assignment of } V_{\mathrm{fix}})$ takes a finite disjunction over all maps $\tau : V_{\mathrm{free}} \to D_0 \cup \{\mathrm{null}\}$, existentially quantifies $\exists w_x \in X$ and $\bigvee_{s_x = 1}^{W_{\mathcal{R}}} \mathrm{Active}(w_x, s_x)$ for each $x \in V_{\mathrm{free}}$ with $\tau(x) = \mathrm{null}$, and conjoins over every atom $p_q(\vec{a}_q) \in \mathrm{body}(R)$ the finite disjunction of:
   - *(root atom)* $\bigvee_{p_q(\vec{t}) \in F_{\mathrm{crit}}}$ requiring every argument $a_{q,i}$ to be assigned $t_i \in D_0$ (constants match literally; null-assigned variables fail to match); and
   - *(non-root atom)* $\exists z \in X\; \bigvee_{(R',\mu',c') \in \mathcal{I}} \bigl((\exists u\; z = s_{(R',\mu',c')}(u)) \land \bigvee_{p_q(\vec{b}) \in \mathrm{head}(R')} \bigwedge_{i=1}^{\mathrm{ar}(p_q)} \mathrm{ArgMatch}(a_{q,i}; z, R', \mu', b_i)\bigr)$, where $\mathrm{ArgMatch}$ checks literal equality when $b_i$ represents an element of $D_0$ (constant in $\mathrm{head}(R')$ or frontier var of $R'$ mapped by $\mu'$ to $D_0$), and checks that $a_{q,i}$ is mapped to a null slot $(w, s)$ satisfying $\mathrm{SlotEq}(z, r_i; w, s)$ when $b_i$ sits in active slot $r_i$ of $z$.

   *(For the special case $\mathrm{body}(R) = \emptyset$, $\mathrm{BodySat}$ is simply $\top$.)* Writing $\mathrm{ExistsBody}(X, u, R, \mu)$ for $\mathrm{BodySat}(X, R, \text{with } V_{\mathrm{fix}} = \mathrm{fr}(R) \text{ assigned via } (u, \mu))$, this holds iff $\mathfrak{C}(X) \models \exists \mathbf{x}\, \mathrm{body}(R)[\mathbf{x}, \hat{\mu}_u(\mathrm{fr}(R))]$.

3. **Unique-model formula $\Phi_{\mathcal{R}}(P)$:** Conjoin:
   - **(A1 Shape & validity):** $\varepsilon \in P$; $\forall v \in P\; (v = \varepsilon \lor \mathrm{parent}(v) \in P)$; and $\forall u, v\; \bigwedge_{(R,\mu,c) \in \mathcal{I}} \bigl((v = s_{(R,\mu,c)}(u) \land v \in P) \to \mathrm{ValidChild}(u, R, \mu)\bigr)$; and no unused successor $s_j(u)$ ($j \notin \mathcal{I}$) belongs to $P$.
   - **(A2 Soundness):** $\forall u \in P\; \bigwedge_{(R,\mu,c) \in \mathcal{I}} \bigl(s_{(R,\mu,c)}(u) \in P \to \mathrm{ExistsBody}(P, u, R, \mu)\bigr)$.
   - **(A3 Completeness):** $\forall u \in P\; \bigwedge_{(R,\mu,c) \in \mathcal{I}} \bigl((\mathrm{ValidChild}(u, R, \mu) \land \mathrm{ExistsBody}(P, u, R, \mu)) \to s_{(R,\mu,c)}(u) \in P\bigr)$.
   - **(A4 Well-foundedness / Induction):**
     $$\forall X\;\Bigl[\bigl(\varepsilon \in X \land (\forall v \in X,\; v = \varepsilon \lor \mathrm{parent}(v) \in X) \land \forall u \in X,\; \bigwedge_{(R,\mu,c) \in \mathcal{I}} ((\mathrm{ValidChild}(u, R, \mu) \land s_{(R,\mu,c)}(u) \in P \land \mathrm{ExistsBody}(X, u, R, \mu)) \to s_{(R,\mu,c)}(u) \in X)\bigr) \to P \subseteq X\Bigr].$$

4. **Non-greediness query $\Psi_{\neg\mathrm{gbts}}(P)$:**
   $$\bigvee_{R^* \in \mathcal{R}} \;\bigvee_{\substack{y_1, y_2 \in \mathrm{fr}(R^*) \\ y_1 \ne y_2}} \;\exists u_1, u_2 \in P\;\bigvee_{s_1, s_2 = 1}^{W_{\mathcal{R}}} \Bigl(\mathrm{Active}(u_1, s_1) \land \mathrm{Active}(u_2, s_2) \land \neg\mathrm{SameBag}_2(P; u_1, s_1; u_2, s_2) \land \mathrm{BodySat}(P, R^*, \{y_1 \mapsto (u_1, s_1),\; y_2 \mapsto (u_2, s_2)\})\Bigr).$$
   *(If no rule $R^* \in \mathcal{R}$ has $|\mathrm{fr}(R^*)| \ge 2$, the empty disjunction $\Psi_{\neg\mathrm{gbts}}(P)$ is $\bot$. Also note that $\varepsilon \in X$ holds in every invocation of $\mathrm{BodySat}(X, \dots)$ in (A2)–(A4) and $\Psi_{\neg\mathrm{gbts}}$.)*

### Lemma 4 (Uniqueness of $P^*$)
A subset $P \subseteq V(T_k)$ satisfies $\Phi_{\mathcal{R}}(P)$ if and only if $P = P^*$.

**Proof.**
- **$P^*$ satisfies $\Phi_{\mathcal{R}}$:** (A1) holds by definition of $K^*_t$. (A2) holds because each $v = s_{(R,\mu,c)}(u) \in K^*_{t+1} \setminus K^*_t$ satisfies $\mathfrak{C}(K^*_t) \models \exists \mathbf{x}\, \mathrm{body}(R)[\mathbf{x}, \hat{\mu}_u(\mathrm{fr}(R))]$, hence $\mathfrak{C}(P^*) \models \exists \mathbf{x}\, \mathrm{body}(R)[\mathbf{x}, \hat{\mu}_u(\mathrm{fr}(R))]$. (A3) holds because if $u \in P^*$ and $\mathfrak{C}(P^*) \models \exists \mathbf{x}\, \mathrm{body}(R)[\mathbf{x}, \hat{\mu}_u(\mathrm{fr}(R))]$, finiteness of $\mathrm{body}(R)$ yields a finite stage $t$ with $u \in K^*_t$ and the witness atoms in $\mathfrak{C}(K^*_t)$, so $s_{(R,\mu,c)}(u) \in K^*_{t+1} \subseteq P^*$. (A4) holds because for any $X$ satisfying the premise of (A4), a trivial induction on $t$ yields $K^*_t \subseteq X$ for all $t \ge 0$, hence $P^* \subseteq X$.
- **If $P$ satisfies $\Phi_{\mathcal{R}}(P)$, then $P = P^*$:**
  1. *$P^* \subseteq P$:* By induction on $t$. Base: $\varepsilon \in P$ by (A1). Step: assume $K^*_t \subseteq P$, and let $v = s_{(R,\mu,c)}(u) \in K^*_{t+1} \setminus K^*_t$. Then $u \in K^*_t \subseteq P$, $(R,\mu,c)$ is valid-at-$u$, and $\mathfrak{C}(K^*_t) \models \exists \mathbf{x}\, \mathrm{body}(R)[\mathbf{x}, \hat{\mu}_u(\mathrm{fr}(R))]$. Monotonicity gives $\mathfrak{C}(P) \models \exists \mathbf{x}\, \mathrm{body}(R)[\mathbf{x}, \hat{\mu}_u(\mathrm{fr}(R))]$, so (A3) gives $v \in P$.
  2. *$P \subseteq P^*$:* Instantiate (A4) for $P$ with $X := P^*$. Clearly $\varepsilon \in P^*$, $P^*$ is prefix-closed, and for any $u \in P^*$ and $(R,\mu,c) \in \mathcal{I}$ valid-at-$u$ with $\mathrm{ExistsBody}(P^*, u, R, \mu)$, (A3) for $P^*$ puts $s_{(R,\mu,c)}(u) \in P^*$. Thus the premise of (A4) holds, yielding $P \subseteq P^*$. $\square$

### Theorem 1 (Settles `arXiv:1412.4485v1` Conclusion L18–19 & `arXiv:2307.08481v2` [2])
The class `gbts` of greedy bounded-treewidth sets of existential rules is **recognizable** (decidable).

**Proof.** Given a finite set $\mathcal{R}$ of existential rules, if $W_{\mathcal{R}} = 0$ or $\Sigma$ has no predicate of arity $\ge 1$, output **YES**. Otherwise, effectively construct $k = \max(2, |\mathcal{I}|)$ and the $S_k S$-sentence
$$\Theta_{\mathcal{R}} := \exists P\; \bigl(\Phi_{\mathcal{R}}(P) \land \Psi_{\neg\mathrm{gbts}}(P)\bigr).$$
By Lemmas 3 and 4, $T_k \models \Theta_{\mathcal{R}} \iff \mathfrak{C}(P^*) \text{ satisfies } \Psi_{\neg\mathrm{gbts}}(P^*) \iff \mathcal{R} \notin \mathrm{gbts}$. By Rabin's Tree Theorem [3] (`doi:10.1090/s0002-9947-1969-0246760-1`, Theorem 1.1, noting that $S_k S$ effectively interprets in $S_2 S$ by encoding each successor in $\{1, \dots, k\}$ as a fixed-length binary string and restricting all quantifiers to the regular domain of valid fixed-length binary codewords in $T_2$), truth of $\Theta_{\mathcal{R}}$ in $T_k$ is decidable. Output **NO** if $T_k \models \Theta_{\mathcal{R}}$, and **YES** otherwise. $\square$

---

## 5. Verification Summary

The exact zero-float script [`verify.py`](verify.py) (zero floating-point, complex, division, exponentiation, modulo, or eval/exec AST nodes) implements exact oblivious $\mathcal{R}$-derivations, derivation trees $\mathit{DT}(S)$, critical-instance projection (Lemma 1), maximal-depth rooted-subtree disjointness (Lemma 2), the exact stage-by-stage 3-copy canonical greedy chase $K^*_t$ and $(g, \gamma)$ folding map (Lemma 3), and MSO `Creates`/`SlotEq`/`SameBag_2` semantics (Lemma 4), confirming:
- **`suite_0_ast_audit`**: clean AST check (`AST_BAD: []`).
- **`suite_1_lemmas_1_2_3_curated`**: tests 6 canonical rule sets — including `ex-non-greedy` (`sec-gbts.tex` L27–40), `ex-gbts-not-wfg` (`sec-gbts.tex` L154–157), the **oblivious-vs-semi-oblivious 2-copy separator** `{p(x) → ∃z q(x,z), q(x,z₁)∧q(x,z₂) → r(z₁,z₂)}`, the sibling-branching separator `B₁={a}, B₂={a,u}, B₃={a,z}`, non-greedy Datalog `{r(x,y)∧s(y,z) → t(x,z)}`, and a rule set with constants in heads + arity-0 predicates — verifying Lemmas 1, 2, 3 (incl. exact $(g, \gamma)$ folding and $\gamma(w_1), \gamma(w_2)$ separation in $K^*_t$!) and exact `1`-copy vs `3`-copy separation on the oblivious separator!
- **`suite_2_random_folding_stress`**: generates random non-greedy derivations from random **non-critical** facts $F_0$ (with random constants and predicates outside $\Sigma$), verifying Lemma 1's projection to $F_{\mathrm{crit}}$, Lemma 2's 4-line maximal-depth disjointness proof, Lemma 3's exact 3-copy $(g, \gamma)$ folding map + $\gamma^{-1}(\gamma(w_i)) = \{w_i\}$ + $T_{\gamma(w_1)} \cap T_{\gamma(w_2)} = \emptyset$, and Lemma 4's `Creates`/`SlotEq`/`SameBag_2` equivalence!
- **`suite_3_converse_extraction`**: tests the ($\Leftarrow$) direction of Lemma 3 on `K^*_t`, extracting a genuine finite greedy derivation $S$ from `K^*_t` and verifying that appending $(R^*, \pi^*)$ yields a genuine non-greedy derivation from $F_{\mathrm{crit}}$.

## References

1. S. Rudolph, M. Thomazo, J.-F. Baget, and M.-L. Mugnier, *Worst-case Optimal Query Answering for Greedy Sets of Existential Rules and Their Subclasses*, `arXiv:1412.4485v1`, Dec. 15, 2014.
2. T. S. Lyon and S. Rudolph, *Derivation-Graph-Based Characterizations of Decidable Existential Rule Sets*, *JELIA 2023*, *LNCS* vol. **14281**, pp. 369–384, 2023, `doi:10.1007/978-3-031-43619-2_26` (`arXiv:2307.08481v2`).
3. M. O. Rabin, *Decidability of second-order theories and automata on infinite trees*, *Transactions of the American Mathematical Society* **141**:1–35, 1969, `doi:10.1090/s0002-9947-1969-0246760-1`.
