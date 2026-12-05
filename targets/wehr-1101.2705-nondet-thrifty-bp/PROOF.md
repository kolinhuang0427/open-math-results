# Superpolynomial (Subexponential) Lower Bounds for Nondeterministic Thrifty BPs Solving $\mathrm{DE}_G(k)$ and Nondeterministic Semantic-Incremental BPs Solving $\mathrm{GEN}[m]$

**Target:** Dustin Wehr, *"Lower bound for deterministic semantic-incremental branching programs solving $\mathrm{GEN}$"*, `arXiv:1101.2705v1` (`cs.CC`, 14 Jan 2011), Section 6 Open problem (`semantic_incremental_BPs_lowerbound_2011-Jan.tex`, lines 358–359), extending Gál–Koucký–McKenzie (*MFCS 2006* / *Theory Comput. Syst.* 2008) and Cook–McKenzie–Wehr–Braverman–Santhanam (`arXiv:1005.2642v1` / *TOCT* 2012).

**Result Summary:** We resolve Wehr's open problem for **both** unrestricted nondeterministic models simultaneously, with no read-once, null-path-free, or bitwise-independence assumptions, and allowing arbitrary cycles in the branching program:
1. **General DAG Lower Bound (Theorem 1):** For every connected rooted DAG $G = (V, A)$ with $n \ge 2$ nodes and black pebbling cost $p = P_{\mathrm{black}}(G) \ge 2$, every unrestricted nondeterministic thrifty $k$-way branching program ($k \ge 2$) of size $S$ solving $\mathrm{DE}_G(k)$ satisfies
   $$S(S - 1) \;\ge\; \frac{k^R}{\binom{n - 1}{R}}, \qquad R \;:=\; \left\lceil \frac{p - 1}{2 \lceil \log_2 S \rceil} \right\rceil.$$
   In particular, setting $T := \lfloor \sqrt{p - 1} \rfloor \ge 1$, for every integer $k \ge \lceil 6n / T \rceil$ (and also for every $k \ge 2n$ without Stirling/factorial bounds),
   $$S \;>\; 2^{\lceil T / 2 \rceil - 1}.$$
2. **Self-Contained Explicit Subexponential Lower Bounds via Pyramids $\Pi_h$ (Theorem 2):** Using the explicit in-degree-2 Pyramid DAGs $\Pi_h$ ($n = h(h+1)/2$ nodes) and a self-contained 10-line proof that $P_{\mathrm{black}}(\Pi_h) \ge h$ (Lemma 5), we obtain unconditional subexponential lower bounds for **both** models:
   - For $\mathrm{DE}_{\Pi_h}(k)$ at $k = \lceil 6n / \lfloor\sqrt{h - 1}\rfloor \rceil = \Theta(h^{3/2})$ (input size $M = \Theta(n k^2 \log k) = \Theta(h^5 \log h)$): $S \ge 2^{\Omega(h^{1/2})} = 2^{\Omega(M^{1/10} / (\log M)^{1/10})}$.
   - For $\mathrm{GEN}[m]$ under **all** standard variants of nondeterministic semantic-incremental $m$-way branching programs — including the weakest *accepting-path closure-incremental* model (which permits white-pebble guessing of any $x, y \in \mathrm{cl}_T(\{1\})$): for **all** sufficiently large $m$, $S \ge 2^{\Omega(m^{1/7})}$.
3. **Sharper Lower Bounds via Paul–Tarjan–Celoni DAGs (Theorem 3):** Instantiating Theorem 1 with the Paul–Tarjan–Celoni (1977) family of in-degree-2 rooted DAGs $G_n$ ($P_{\mathrm{black}}(G_n) = \Omega(n / \log n)$, the same family cited in Wehr `arXiv:1101.2705v1` Corollary `c:strong_dag_lb`) yields:
   - For $\mathrm{DE}_{G_n}(k)$ at $k = \Theta(\sqrt{n \log n})$ (input size $M = \Theta(n^2 \log^2 n)$): $S \ge 2^{\Omega(\sqrt{n / \log n})} = 2^{\Omega(M^{1/4} / \log M)}$.
   - For $\mathrm{GEN}[m]$ ($m = \Theta(n^{3/2} \sqrt{\log n})$): $S \ge 2^{\Omega(\sqrt{n / \log n})} = 2^{\Omega(m^{1/3} / (\log m)^{2/3})}$ for infinitely many $m$.

---

## 1. Exact Model Definitions

We follow the exact definitions of Wehr (`arXiv:1101.2705v1` §3.1) and Cook–McKenzie–Wehr–Braverman–Santhanam (`arXiv:1005.2642v1` §2.1, Definition `d:thrifty`).

- **Rooted DAG $G = (V, A)$:** A finite connected directed acyclic graph with $|V| = n \ge 2$ nodes and a unique out-degree-$0$ node called the **root**, denoted $\root$. In-degree-$0$ nodes are **leaves**. If $(c, u) \in A$, then $c$ is a **child** of $u$ and $u$ is a **parent** of $c$. Let $\mathrm{Ch}(u) := \{c \in V : (c, u) \in A\}$ and, for any $Q \subseteq V$, define $\mathrm{Ch}(Q) := \bigcup_{u \in Q} \mathrm{Ch}(u)$ and the **child boundary**
  $$\partial Q \;:=\; \mathrm{Ch}(Q) \setminus Q \;=\; \{c \in V \setminus Q : \exists u \in Q,\; (c, u) \in A\}.$$
  Note that $\root \notin \mathrm{Ch}(Q)$ (hence $\root \notin \partial Q$) for every $Q \subseteq V$. For $x \in V$, let $\mathrm{Desc}^+(x) := \{y \in V \setminus \{x\} : \text{there is a directed path from } y \text{ to } x \text{ in } G\}$ denote its proper descendants.
- **DAG Evaluation Problem $\mathrm{DE}_G(k)$ ($k \ge 2$):** Input variables $\Vars$ consist of $l_u \in [k]$ for each leaf $u \in V$, and $f_u(\vec{a}) \in [k]$ for each internal node $u \in V$ of in-degree $d \ge 1$ and each $\vec{a} \in [k]^d$ (where $[k] := \{1, \dots, k\}$). For an input $I : \Vars \to [k]$, node values $u^I \in [k]$ are defined inductively by $u^I := l_u^I$ for leaves and $u^I := f_u^I(v_1^I, \dots, v_d^I)$ for internal nodes $u$ with ordered children $v_1, \dots, v_d$. The decision problem $\mathrm{DE}_G(k)$ accepts $I$ iff $\root^I = 1$. Its binary input size is $M = \Theta\bigl(\sum_{u \text{ internal}} k^{\mathrm{indeg}(u)} \log k + |\mathrm{Leaves}(G)| \log k\bigr)$; when every internal node has in-degree $2$, $M = \Theta(n k^2 \log k)$.
- **Nondeterministic $k$-way Branching Program (BP) and Size $S$:** A directed multi-graph $B = (Q(B), E(B))$ (cycles allowed) with a unique in-degree-$0$ **start state** $q_{\mathrm{start}}$ and output sink states (at least one `ACCEPT` state for YES; we may merge all accepting sinks into a single `ACCEPT` state without increasing size, and omit or keep any `REJECT` sinks). Each non-output state $q$ is labeled with a variable $X(q) \in \Vars$, and each directed edge $e = (q, q') \in E(B)$ is labeled with a value $\lambda(e) \in [k]$. An input $I$ **activates** edge $e = (q, q')$ iff $X(q)^I = \lambda(e)$. A **computation** of $B$ on $I$ is a finite directed walk starting at $q_{\mathrm{start}}$ consisting solely of edges activated by $I$; it is an **accepting computation** iff it ends at `ACCEPT`. $B$ **solves** $\mathrm{DE}_G(k)$ iff every YES-instance admits at least one accepting computation and no NO-instance admits an accepting computation. The **size** of $B$ is $S := |Q(B)|$.
- **Nondeterministic Thrifty BP solving $\mathrm{DE}_G(k)$:** Following `arXiv:1005.2642v1` Definition `d:thrifty` and `arXiv:1101.2705v1` §3.1/§6, a nondeterministic $k$-way BP $B$ solving $\mathrm{DE}_G(k)$ is **thrifty** if for every input $I$ and every accepting computation $P$ of $B$ on $I$, whenever a state $q$ on $P$ queries an internal node variable $f_u(a_1, \dots, a_d)$ (where $v_1, \dots, v_d$ are the children of $u$), we have $v_1^I = a_1, \dots, v_d^I = a_d$. (Note: requiring thriftiness only on accepting computations is strictly *weaker* than requiring it on all consistent paths, so our lower bounds apply to both conventions.)
- **Black Pebbling Cost $P_{\mathrm{black}}(G)$:** Following `arXiv:1101.2705v1` Definition 6, a **complete black pebbling sequence** of $G$ is a sequence of subsets $C_0, C_1, \dots, C_\tau \subseteq V$ with $C_0 = \emptyset$, $\root \in C_\tau$, such that each $C_{t+1}$ is obtained from $C_t$ either by (i) placing a pebble on a node $u$ whose children $\mathrm{Ch}(u)$ all lie in $C_t$ and simultaneously removing pebbles from zero or more children of $u$ (*sliding* allowed), or (ii) removing a pebble from some node. A **no-sliding** black pebbling restricts (i) to removing zero children. The **black pebbling cost** $P_{\mathrm{black}}(G)$ is the minimum over all complete black pebbling sequences of $\max_t |C_t|$, and $P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G)$ is the analogous no-sliding minimum. Clearly $P_{\mathrm{black}}(G) \le P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G) \le n$.
- **$\mathrm{GEN}[m]$ and Nondeterministic Semantic-Incremental BPs:** An instance of $\mathrm{GEN}[m]$ is a table $T : [m] \times [m] \to [m]$ (variables $(x, y)$ for $x, y \in [m]$); $T$ is a YES-instance iff $m \in \mathrm{cl}_T(\{1\})$, the closure of $\{1\}$ under $T$. A nondeterministic $m$-way BP $B$ solving $\mathrm{GEN}[m]$ is:
  - **every-consistent-path semantic-incremental** if on every consistent computation of every input $T$, whenever a state $q$ queries $(x, y)$, each $z \in \{x, y\}$ satisfies $z = 1$ or appears as an earlier edge label on that computation;
  - **accepting-path semantic-incremental** if the same holds on every accepting computation of every YES-instance $T$;
  - **accepting-path closure-incremental** if on every accepting computation of every YES-instance $T$, whenever a state $q$ queries $(x, y)$, both $x \in \mathrm{cl}_T(\{1\})$ and $y \in \mathrm{cl}_T(\{1\})$.
  Clearly: every-consistent-path $\implies$ accepting-path $\implies$ accepting-path closure-incremental (by induction along the path, since $1 \in \mathrm{cl}_T(\{1\})$ and $T$ closes $\mathrm{cl}_T(\{1\})$). Notice that accepting-path closure-incrementalness even permits white-pebble guessing of elements in $\mathrm{cl}_T(\{1\})$ before generating them. Our reduction (Lemma 4) applies to this weakest class, hence simultaneously to all three models.

---

## 2. Core Lemmas for Nondeterministic Thrifty BPs

### 2.1 Constant-Function Hard Inputs and Completeness of Queries

Fix a connected rooted DAG $G = (V, A)$ with $n \ge 2$ nodes and $k \ge 2$. Define the **constant-function hard input set** $E_{\mathrm{const}}(G, k)$ as the set of all inputs $I_{\vec{v}}$ indexed by tuples $\vec{v} = (v_u)_{u \in V} \in [k]^V$ with $v_{\root} = 1$, defined by:
- $l_u^{I_{\vec{v}}} := v_u$ for every leaf $u \in V$;
- $f_u^{I_{\vec{v}}}(\vec{a}) := v_u$ for every internal node $u \in V$ and **all** $\vec{a} \in [k]^{\mathrm{indeg}(u)}$.

Every $I_{\vec{v}} \in E_{\mathrm{const}}(G, k)$ satisfies $u^{I_{\vec{v}}} = v_u$ for all $u \in V$, is a YES-instance of $\mathrm{DE}_G(k)$ (since $\root^{I_{\vec{v}}} = 1$), and $|E_{\mathrm{const}}(G, k)| = k^{n - 1}$.

**Lemma 1 (Every Node Is Queried on $E_{\mathrm{const}}(G, k)$).**
*Let $B$ be a nondeterministic thrifty $k$-way BP solving $\mathrm{DE}_G(k)$. For every $I \in E_{\mathrm{const}}(G, k)$ and every accepting computation $P$ of $B$ on $I$, every node $u \in V$ is queried by at least one state on $P$ (i.e., $P$ visits a state querying $l_u$ if $u$ is a leaf, or querying $f_u(\vec{a})$ for some $\vec{a}$ if $u$ is internal).*

*Proof.* Order $V$ in top-down topological order (parents before children, starting at $\root$).
- **Base case ($u = \root$):** If $P$ queries no variable of $\root$, let $I'$ agree with $I$ on all variables except $f_{\root}^{I'}(\vec{a}) := 2$ for all $\vec{a} \in [k]^{\mathrm{indeg}(\root)}$ (valid since $k \ge 2$). Then $I'$ activates every edge of $P$, so $B$ accepts $I'$; yet $\root^{I'} = 2 \neq 1$, contradicting correctness of $B$.
- **Inductive step ($u \in V \setminus \{\root\}$):** Since $G$ is a finite DAG with unique sink $\root$, $u$ has at least one parent $p \in V$. By induction hypothesis, $P$ contains a state $q$ querying $f_p(\vec{a})$ for some tuple $\vec{a}$. Suppose for contradiction that $P$ queries no variable of $u$. Pick $b \in [k] \setminus \{v_u^I\}$ and define $I' \in E_{\mathrm{const}}(G, k)$ identical to $I$ except at node $u$: set $l_u^{I'} := b$ if $u$ is a leaf, or $f_u^{I'}(\vec{c}) := b$ for all $\vec{c}$ if $u$ is internal. Because every internal node $w \neq u$ has constant function $f_w^{I'}(\cdot) \equiv v_w^I$, we have $u^{I'} = b \neq v_u^I$ and $w^{I'} = v_w^I$ for all $w \neq u$ (in particular $\root^{I'} = 1$). Since $P$ queries no variable of $u$, $I'$ activates every edge of $P$, so $P$ is an accepting computation of $B$ on $I'$. Applying thriftiness at state $q$ on $P$ to both $I$ and $I'$ forces the $u$-coordinate of $\vec{a}$ to equal both $v_u^I$ and $u^{I'} = b$, a contradiction. $\blacksquare$

### 2.2 Balanced Interval Union-Tree to No-Sliding Black Pebbling

**Lemma 2 (Interval-Boundary to Black Pebbling).**
*Let $G = (V, A)$ be a connected rooted DAG with $n \ge 2$ nodes, and let $\sigma = (u_1, \dots, u_L) \in V^L$ be any sequence visiting every vertex of $V$ ($Q(\sigma) = V$, so $L \ge n \ge 2$). Let $\mathcal{T}$ be the balanced binary interval tree on $[1, L]$ whose root is $r_{\mathcal{T}} = [1, L]$, where each interval $[a, b]$ with $a < b$ has children $[a, m]$ and $[m + 1, b]$ for $m = \lfloor (a + b) / 2 \rfloor$, and leaves have $a = b$. For each node $v = [a, b] \in \mathcal{T}$, write $Q(v) := \{u_t : a \le t \le b\}$ and let*
$$M \;:=\; \max_{v \in \mathcal{T}} |\partial Q(v)|.$$
*Then $\mathrm{ht}(\mathcal{T}) = \lceil \log_2 L \rceil$ and*
$$P_{\mathrm{black}}(G) \;\le\; P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G) \;\le\; 2 M \lceil \log_2 L \rceil + 1.$$

*Proof.* First, the height $\mathrm{ht}(\mathcal{T})$ equals $\lceil \log_2 L \rceil$ by induction on $L \ge 1$: for $L = 1$, $\mathrm{ht} = 0$; for $L \ge 2$, the two child intervals of $[1, L]$ have lengths $\lceil L/2 \rceil$ and $\lfloor L/2 \rfloor$, whose maximum is $\lceil L/2 \rceil$, and $\lceil \log_2 \lceil L/2 \rceil \rceil = \lceil \log_2 L \rceil - 1$ because for any integer $h \ge 1$, $2^{h-1} < \lceil L/2 \rceil \le 2^h \iff 2^h < L \le 2^{h+1}$. Note also $M \ge 1$, since any leaf $v \in \mathcal{T}$ with $Q(v) = \{\root\}$ satisfies $|\partial Q(v)| = |\mathrm{Ch}(\root)| \ge 1$.

We prove the following stronger claim by induction on the subtree height $\mathrm{ht}(v)$ of $v \in \mathcal{T}$ (where leaves have height $0$):

> **Claim $P^*(v)$:** For every $x \in Q(v)$ and every initial black-pebble configuration $F \subseteq V$ satisfying $\partial Q(v) \cap \mathrm{Desc}^+(x) \subseteq F$, there exists a valid no-sliding black-pebbling sequence starting at $F$ and ending at $F \cup \{x\}$ such that every intermediate configuration $C$ satisfies $F \subseteq C$ and $|C \setminus F| \le 2 M \cdot \mathrm{ht}(v) + 1$.

- **Base case ($\mathrm{ht}(v) = 0$):** Here $Q(v) = \{x\}$. Because $G$ is acyclic, $\partial Q(v) = \mathrm{Ch}(x) \setminus \{x\} = \mathrm{Ch}(x) \subseteq \mathrm{Desc}^+(x)$, so $\mathrm{Ch}(x) \subseteq F$. If $x \in F$, the empty sequence suffices ($|C \setminus F| = 0$). If $x \notin F$, a single legal no-sliding move places a black pebble on $x$, ending at $F \cup \{x\}$ with $|(F \cup \{x\}) \setminus F| = 1 = 2 M \cdot 0 + 1$.
- **Inductive step ($\mathrm{ht}(v) = d \ge 1$):** Let $v_L, v_R$ be the two children of $v$, so $\mathrm{ht}(v_L), \mathrm{ht}(v_R) \le d - 1$ and $Q(v) = Q(v_L) \cup Q(v_R)$. Let $x \in Q(v)$ and $F \subseteq V$ satisfy $\partial Q(v) \cap \mathrm{Desc}^+(x) \subseteq F$. If $x \in F$, the empty sequence suffices. Assume $x \notin F$; without loss of generality $x \in Q(v_L)$ (the case $x \in Q(v_R)$ is symmetric). Define the interface set
  $$B \;:=\; \Bigl(\bigl(\partial Q(v_L) \cap Q(v_R)\bigr) \;\cup\; \bigl(\partial Q(v_R) \cap Q(v_L)\bigr)\Bigr) \;\cap\; \mathrm{Desc}^+(x) \;\setminus\; F.$$
  Then $|B| \le |\partial Q(v_L)| + |\partial Q(v_R)| \le 2M$, and $x \notin B$ because $x \notin \mathrm{Desc}^+(x)$. Since $G$ is a DAG, order $B = \{y_1, y_2, \dots, y_m\}$ ($m = |B| \le 2M$) in **bottom-up topological order**: whenever $z \in B \cap \mathrm{Desc}^+(y_j)$, we have $z = y_i$ for some $i < j$.

  Set $F_0 := F$ and $F_j := F \cup \{y_1, \dots, y_j\}$ for $j = 1, \dots, m$.
  1. *Pebbling $y_1, \dots, y_m$ sequentially:* At step $j \in \{1, \dots, m\}$, since $\partial Q(v_L)$ is disjoint from $Q(v_L)$, $y_j$ lies in exactly one of $\partial Q(v_L) \cap Q(v_R)$ or $\partial Q(v_R) \cap Q(v_L)$. Let $w_j \in \{v_L, v_R\}$ be the child with $y_j \in Q(w_j)$ and let $\bar{w}_j$ be the other child. We verify $\partial Q(w_j) \cap \mathrm{Desc}^+(y_j) \subseteq F_{j-1}$: take any $z \in \partial Q(w_j) \cap \mathrm{Desc}^+(y_j)$. By transitivity of directed paths in $G$, $z \in \mathrm{Desc}^+(x)$. If $z \in F$, then $z \in F_{j-1}$. Otherwise $z \notin F$; since $z \in \mathrm{Ch}(Q(w_j)) \setminus Q(w_j) \subseteq \mathrm{Ch}(Q(v))$:
     - If $z \notin Q(v)$, then $z \in \partial Q(v) \cap \mathrm{Desc}^+(x) \subseteq F$, contradicting $z \notin F$.
     - Hence $z \in Q(v) \setminus Q(w_j) \subseteq Q(\bar{w}_j)$, so $z \in (\partial Q(w_j) \cap Q(\bar{w}_j)) \cap \mathrm{Desc}^+(x) \setminus F \subseteq B$. Because $z \in \mathrm{Desc}^+(y_j)$ and $y_1, \dots, y_m$ is bottom-up topological, $z = y_i$ for some $i < j$, whence $z \in F_{j-1}$.
     By the inductive hypothesis $P^*(w_j)$ applied to $(y_j, F_{j-1})$, we transition from $F_{j-1}$ to $F_j = F_{j-1} \cup \{y_j\}$ with every intermediate configuration $C$ satisfying $F \subseteq F_{j-1} \subseteq C$ and
     $$|C \setminus F| \;=\; |F_{j-1} \setminus F| + |C \setminus F_{j-1}| \;\le\; (j - 1) + \bigl(2M(d - 1) + 1\bigr) \;\le\; (2M - 1) + 2M(d - 1) + 1 \;=\; 2Md.$$
  2. *Pebbling $x$ from $F_m = F \cup B$:* We verify $\partial Q(v_L) \cap \mathrm{Desc}^+(x) \subseteq F_m$: for any $z \in \partial Q(v_L) \cap \mathrm{Desc}^+(x)$ with $z \notin F$, since $z \in \mathrm{Ch}(Q(v_L)) \setminus Q(v_L)$, we cannot have $z \notin Q(v)$ (else $z \in \partial Q(v) \cap \mathrm{Desc}^+(x) \subseteq F$), so $z \in Q(v) \setminus Q(v_L) \subseteq Q(v_R)$, giving $z \in B \subseteq F_m$. Applying the inductive hypothesis $P^*(v_L)$ to $(x, F_m)$ moves from $F_m$ to $F_m \cup \{x\}$ with every intermediate configuration $C$ satisfying $F \subseteq F_m \subseteq C$ and
     $$|C \setminus F| \;=\; |F_m \setminus F| + |C \setminus F_m| \;\le\; m + \bigl(2M(d - 1) + 1\bigr) \;\le\; 2M + 2M(d - 1) + 1 \;=\; 2Md + 1.$$
  3. *Cleanup:* Remove the pebbles on $B = \{y_1, \dots, y_m\}$ one by one (recall $x \notin B$ and $B \cap F = \emptyset$). Every configuration during cleanup satisfies $F \subseteq C \subseteq F \cup B \cup \{x\}$, so $|C \setminus F| \le m + 1 \le 2M + 1 \le 2Md + 1$, ending at $F \cup \{x\}$.

Applying $P^*(r_{\mathcal{T}})$ at the root $r_{\mathcal{T}} = [1, L]$ with $x = \root$ and $F = \emptyset$ (valid since $Q(r_{\mathcal{T}}) = V \implies \partial Q(r_{\mathcal{T}}) = \emptyset$) produces a complete no-sliding black pebbling of $G$ using at most $2M \lceil \log_2 L \rceil + 1$ pebbles. $\blacksquare$

### 2.3 Single-Segment Cut-and-Paste Injectivity and Main Lower Bound

**Lemma 3 (Constant-Function Cut-and-Paste Injectivity).**
*Let $B$ be a nondeterministic thrifty $k$-way BP of size $S$ solving $\mathrm{DE}_G(k)$ for a connected rooted DAG $G = (V, A)$ with $n \ge 2$ nodes and $p = P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G) \ge 2$. Let $D := \lceil \log_2 S \rceil$ and $R := \bigl\lceil \frac{p - 1}{2 D} \bigr\rceil$. Then $1 \le R \le n - 1$ and*
$$S(S - 1) \;\ge\; \frac{k^R}{\binom{n - 1}{R}}.$$

*Proof.* For each input $I \in E_{\mathrm{const}}(G, k)$, choose a **shortest** accepting computation $C(I)$ of $B$ on $I$. Minimality ensures $C(I)$ is simple (no repeated state), so writing
$$C(I) \;=\; (q_1^I, e_1^I, q_2^I, e_2^I, \dots, q_{L_I}^I, e_{L_I}^I, q_{L_I + 1}^I)$$
with $q_1^I = q_{\mathrm{start}}$, $q_{L_I + 1}^I = \mathrm{ACCEPT}$, and distinct query states $q_1^I, \dots, q_{L_I}^I$, we have $L_I \le S - 1$. By Lemma 1, the query-node sequence $\sigma_I = (u_1^I, \dots, u_{L_I}^I)$ visits every vertex of $V$, so $L_I \ge n \ge 2$, $S \ge n + 1 \ge 3$, and $1 \le \lceil \log_2 L_I \rceil \le \lceil \log_2 S \rceil = D$. Since $2 \le p \le n$ and $D \ge 1$, we have $1 \le R = \lceil (p - 1) / (2D) \rceil \le \lceil (n - 1) / 2 \rceil \le n - 1$.

Applying Lemma 2 to $\sigma_I$, there exists a node $[a_I, b_I] \subseteq [1, L_I]$ of the interval tree $\mathcal{T}_I$ whose queried vertex set $Q_I := \{u_t^I : a_I \le t \le b_I\}$ satisfies
$$|\partial Q_I| \;\ge\; \frac{p - 1}{2 \lceil \log_2 L_I \rceil} \;\ge\; \frac{p - 1}{2 D} \qquad \Longrightarrow \qquad |\partial Q_I| \;\ge\; R.$$
Fix $s_1^I := q_{a_I}^I \in Q(B) \setminus \{\mathrm{ACCEPT}\}$, $s_2^I := q_{b_I + 1}^I \in Q(B)$, and let $A_I \subseteq \partial Q_I$ be the lexicographically first $R$-element subset of $\partial Q_I$. Because $\root \notin \partial Q_I$, we have $A_I \subseteq V \setminus \{\root\}$. Define the tagging map
$$U(I) \;:=\; \Bigl(s_1^I,\; s_2^I,\; A_I,\; \bigl(v_u^I\bigr)_{u \in (V \setminus \{\root\}) \setminus A_I}\Bigr).$$

**Claim:** $U$ is injective on $E_{\mathrm{const}}(G, k)$.

*Proof of Claim.* Suppose $I, J \in E_{\mathrm{const}}(G, k)$ satisfy $U(I) = U(J) = (s_1, s_2, A, \vec{w})$. Let $\mathcal{S}_J := (q_{a_J}^J, e_{a_J}^J, \dots, q_{b_J}^J, e_{b_J}^J, q_{b_J + 1}^J)$ be the segment of $C(J)$ from $q_{a_J}^J = s_1$ to $q_{b_J + 1}^J = s_2$. Consider the spliced directed walk in $B$:
$$P_{I, J} \;:=\; \bigl(q_1^I, e_1^I, \dots, q_{a_I}^I\bigr) \;\cdot\; \mathcal{S}_J \;\cdot\; \bigl(q_{b_I + 1}^I, e_{b_I + 1}^I, \dots, q_{L_I + 1}^I\bigr).$$
Because $q_{a_I}^I = s_1 = q_{a_J}^J$ and $q_{b_J + 1}^J = s_2 = q_{b_I + 1}^I$, $P_{I, J}$ is a valid directed walk from $q_{\mathrm{start}}$ to $\mathrm{ACCEPT}$. We verify that input $I$ activates every edge of $P_{I, J}$:
- Every edge in the prefix and suffix belongs to $C(I)$, hence is activated by $I$.
- Every edge $e_t^J$ ($a_J \le t \le b_J$) of $\mathcal{S}_J$ leaves state $q_t^J$ querying some node $u = u_t^J \in Q_J$. Since $A = A_J \subseteq \partial Q_J = \mathrm{Ch}(Q_J) \setminus Q_J$, we have $u \notin A$. Thus either $u = \root$ (so $v_{\root}^I = 1 = v_{\root}^J$) or $u \in (V \setminus \{\root\}) \setminus A$ (so $v_u^I = w_u = v_u^J$). Because $I, J \in E_{\mathrm{const}}(G, k)$: if $u$ is a leaf then $l_u^I = v_u^I = v_u^J = l_u^J$; if $u$ is internal and $q_t^J$ queries $f_u(\vec{a})$ then $f_u^I(\vec{a}) = v_u^I = v_u^J = f_u^J(\vec{a})$ (constant functions!). Hence $I$ gives the exact same value as $J$ to the variable queried at $q_t^J$, so $I$ activates $e_t^J$.

Therefore $P_{I, J}$ is a valid accepting computation of $B$ on input $I$. Now let $c \in A = A_J$ be arbitrary. Since $A_J \subseteq \partial Q_J \subseteq \mathrm{Ch}(Q_J)$, there exists an internal node $u \in Q_J$ such that $c \in \mathrm{Ch}(u)$, and hence some state $q_t^J$ ($a_J \le t \le b_J$) on $\mathcal{S}_J$ queries $f_u(\vec{a})$ for some tuple $\vec{a}$. Because $q_t^J$ lies on the accepting computation $C(J)$ of $J$ and $B$ is thrifty, the $c$-coordinate of $\vec{a}$ equals $v_c^J$; because $q_t^J$ also lies on the accepting computation $P_{I, J}$ of $I$ and $B$ is thrifty, the $c$-coordinate of $\vec{a}$ equals $v_c^I$. Hence $v_c^I = v_c^J$ for all $c \in A$. Combined with $v_u^I = w_u = v_u^J$ for all $u \in (V \setminus \{\root\}) \setminus A$ and $v_{\root}^I = 1 = v_{\root}^J$, we conclude $I = J$.

Since $U$ maps the $k^{n - 1}$ inputs of $E_{\mathrm{const}}(G, k)$ injectively into a codomain of size $(S - 1) S \cdot \binom{n - 1}{R} \cdot k^{n - 1 - R}$, dividing by $k^{n - 1 - R} \binom{n - 1}{R}$ yields $S(S - 1) \ge k^R / \binom{n - 1}{R}$. $\blacksquare$

### 2.4 Main Theorem for Nondeterministic Thrifty BPs

**Theorem 1 (General Lower Bound for Unrestricted Nondeterministic Thrifty BPs).**
*Let $G = (V, A)$ be a connected rooted DAG with $n \ge 2$ nodes and black pebbling cost $p = P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G) \ge 2$ (note $p \ge P_{\mathrm{black}}(G)$). Set $T := \lfloor \sqrt{p - 1} \rfloor \ge 1$. For every integer $k \ge \lceil 6n / T \rceil$ (and also for every $k \ge 2n$), every unrestricted nondeterministic thrifty $k$-way branching program $B$ solving $\mathrm{DE}_G(k)$ has size*
$$S \;>\; 2^{\lceil T / 2 \rceil - 1}.$$

*Proof.* Let $D := \lceil \log_2 S \rceil$. By Lemma 1 and simplicity of $C(I)$, $S \ge n + 1 \ge 3$, so $D \ge 2$, $2^{D - 1} < S \le 2^D$, and $S(S - 1) < S^2 \le 2^{2D}$. We prove $2 D \ge T$, which gives $D \ge \lceil T / 2 \rceil$ and hence $S > 2^{D - 1} \ge 2^{\lceil T / 2 \rceil - 1}$.

If $T \le 2$, then $2D \ge 4 > T$ holds immediately. Suppose for contradiction that $T \ge 3$ and $2D \le T - 1$. Since $p - 1 \ge T^2$ and $2D < T$,
$$R \;=\; \left\lceil \frac{p - 1}{2 D} \right\rceil \;\ge\; \frac{T^2}{2 D} \;>\; T \qquad \Longrightarrow \qquad R \;\ge\; T + 1.$$
- *Under $k \ge 2n$:* Since $\binom{n - 1}{R} \le n^R$, Lemma 3 yields $2^{2D} > S(S - 1) \ge (2n)^R / n^R = 2^R$, so $2D > R > T$, a contradiction.
- *Under $k \ge \lceil 6n / T \rceil$ (i.e., $k T \ge 6n$):* We first recall the elementary integer inequality $3^r \cdot r! > r^r$ for all integers $r \ge 1$: for $r = 1$, $3 > 1$; inductively,
  $$3^{r+1}(r+1)! = 3(r+1)\cdot 3^r r! > 3(r+1) r^r = (r+1)^{r+1} \cdot \frac{3}{(1 + 1/r)^r} > (r+1)^{r+1}$$
  since $(1 + 1/r)^r = \sum_{j=0}^r \binom{r}{j} r^{-j} \le 1 + 1 + \sum_{j=2}^r \frac{1}{j!} \le 2 + \sum_{j=2}^r \left(\frac{1}{j-1} - \frac{1}{j}\right) = 3 - \frac{1}{r} < 3$.
  Hence $\binom{n - 1}{R} < \frac{n^R}{R!} < \left(\frac{3n}{R}\right)^R$. Because $R > T$ and $k T \ge 6n$, we have $k R > k T \ge 6n$, i.e., $\frac{k R}{3n} > 2$. By Lemma 3,
  $$2^{2D} \;>\; S(S - 1) \;\ge\; \frac{k^R}{\binom{n - 1}{R}} \;>\; \left(\frac{k R}{3n}\right)^R \;>\; 2^R,$$
  so $2D > R \ge T + 1 > T$, contradicting $2D \le T - 1$. $\blacksquare$

*(Remark: Theorem 1 holds unchanged even if $B$ is only required to be correct on $E_{\mathrm{const}}(G, k)$ and its root-flipped NO-instances, and thrifty only on accepting computations of $E_{\mathrm{const}}(G, k)$.)*

---

## 3. Nondeterministic Reduction from $\mathrm{DE}_G(k)$ to $\mathrm{GEN}[m]$

**Lemma 4 (Nondeterministic Semantic-Incremental $\mathrm{GEN}[m]$ $\to$ Nondeterministic Thrifty $\mathrm{DE}_G(k)$).**
*Let $G = (V, A)$ be a connected rooted DAG with $n \ge 2$ nodes such that every internal node has in-degree exactly $2$ (with two distinct children). Let $k \ge 2$ and let $m \ge 3kn + n + 1$. If there exists an accepting-path closure-incremental nondeterministic $m$-way BP $B$ of size $S$ solving $\mathrm{GEN}[m]$, then there exists an unrestricted nondeterministic thrifty $k$-way BP $B'$ of size at most $S$ solving $\mathrm{DE}_G(k)$.*

*Proof.* We adapt Wehr's reduction (`arXiv:1101.2705v1` Theorem `t:semantic_dag_main`, lines 267–343) to nondeterministic BPs with arbitrary cycles and multi-edges, handling dummy-state chains/cycles and start-state bypassing via dummy-edge reachability.

Fix a numbering $V = [n]$ with leaves $w_1, \dots, w_\ell$ ($\ell \ge 1$). Since $|A| = 2(n - \ell) < 2n$, the disjoint sets $\{1, \dots, n+1\}$, $\{\langle u, a \rangle : u \in [n], a \in [k]\}$ (size $nk$), and $\{\langle vu, a \rangle : (v, u) \in A, a \in [k]\}$ (size $|A|k < 2nk$) have combined size at most $3kn + n + 1 \le m$. Assign them distinct elements of $[m]$ such that $\langle \root, 1 \rangle$ is assigned $m$ (any surplus elements in $[m]$ remain unused).

For every input $I$ of $\mathrm{DE}_G(k)$, define the $\mathrm{GEN}[m]$ instance $T^I : [m]^2 \to [m]$ verbatim by Wehr's Equations (1)–(5):
1. *(Type i)* $T^I(1, u) := u + 1$ for each $u \in [n]$.
2. *(Type ii)* $T^I(1, n + 1) := \langle w_1, l_{w_1}^I \rangle$, and $T^I(1, \langle w_t, a \rangle) := \langle w_{t+1}, l_{w_{t+1}}^I \rangle$ for each $t \in [\ell - 1]$ and $a \in [k]$.
3. *(Type iii)* For each internal node $u$ with distinct left/right children $v_1, v_2$ and each $a \in [k]$: $T^I(u+1, \langle v_1, a \rangle) := \langle v_1 u, a \rangle$ and $T^I(u+1, \langle v_2, a \rangle) := \langle v_2 u, a \rangle$.
4. *(Type iv)* For each internal node $u$ with distinct left/right children $v_1, v_2$ and each $b_1, b_2 \in [k]$: $T^I(\langle v_1 u, b_1 \rangle, \langle v_2 u, b_2 \rangle) := \langle u, f_u^I(b_1, b_2) \rangle$.
5. *(Unused)* $T^I(x, y) := 1$ for all other pairs $(x, y) \in [m]^2$.

Because the left-hand sides of (1)–(4) are pairwise disjoint (using $v_1 \neq v_2$ for (3)), $T^I$ is well-defined. Moreover, the outputs of (1)–(4) are pairwise disjoint and never equal $1$; an immediate bottom-up induction on $G$ proves
$$\mathrm{cl}_{T^I}(\{1\}) \;=\; \{1, \dots, n+1\} \;\cup\; \bigl\{\langle u, u^I \rangle : u \in [n]\bigr\} \;\cup\; \bigl\{\langle vu, v^I \rangle : (v, u) \in A\bigr\}.$$
In particular, $T^I$ is a YES-instance of $\mathrm{GEN}[m]$ iff $m = \langle \root, 1 \rangle \in \mathrm{cl}_{T^I}(\{1\}) \iff \root^I = 1 \iff I$ is a YES-instance of $\mathrm{DE}_G(k)$.

Now let $B$ be an accepting-path closure-incremental nondeterministic $m$-way BP of size $S$ solving $\mathrm{GEN}[m]$ (merging any multiple accepting sink states into a single `ACCEPT` state without increasing $S$). Partition $Q(B) = Q_{\mathrm{keep}} \sqcup Q_{\mathrm{dummy}}$, where $Q_{\mathrm{keep}}$ consists of `ACCEPT` together with all states querying a Type-ii or Type-iv variable, and $Q_{\mathrm{dummy}}$ consists of all states querying an unused, Type-i, or Type-iii variable, plus any reject sinks.
- For every non-reject $q \in Q_{\mathrm{dummy}}$, the value $\ell^*(q) := T^I(x, y)$ of its queried variable $(x, y)$ is **independent of $I$**. Call an outgoing edge of $q \in Q_{\mathrm{dummy}}$ an **active dummy edge** iff its label equals $\ell^*(q)$ (reject sinks have no active dummy edges).
- For every $r \in Q(B)$, define $\mathrm{Reach}_{\mathrm{dummy}}(r) \subseteq Q_{\mathrm{keep}}$ to be the set of states in $Q_{\mathrm{keep}}$ reachable from $r$ via zero or more active dummy edges whose intermediate vertices (all vertices except possibly the endpoint) lie in $Q_{\mathrm{dummy}}$. (In particular, if $r \in Q_{\mathrm{keep}}$, then $\mathrm{Reach}_{\mathrm{dummy}}(r) = \{r\}$.)
- For every $q \in Q_{\mathrm{keep}} \setminus \{\mathrm{ACCEPT}\}$, define its renamed $\mathrm{DE}_G(k)$ variable $X'(q)$ and kept-edge relabeling:
  - Type-ii $(1, n+1) \mapsto l_{w_1}$: keep only edges labeled $\langle w_1, b \rangle$ ($b \in [k]$), relabeled to $b$.
  - Type-ii $(1, \langle w_t, a \rangle)$ ($1 \le t \le \ell - 1$) $\mapsto l_{w_{t+1}}$: keep only edges labeled $\langle w_{t+1}, b \rangle$ ($b \in [k]$), relabeled to $b$.
  - Type-iv $(\langle v_1 u, b_1 \rangle, \langle v_2 u, b_2 \rangle) \mapsto f_u(b_1, b_2)$: keep only edges labeled $\langle u, b \rangle$ ($b \in [k]$), relabeled to $b$.

Construct the nondeterministic $k$-way BP $B'$ as follows:
- **Case 1 ($q_{\mathrm{start}} \in Q_{\mathrm{keep}}$):** Set $Q(B') := Q_{\mathrm{keep}}$ with start state $q_{\mathrm{start}}$ (size $|Q_{\mathrm{keep}}| \le S$).
- **Case 2 ($q_{\mathrm{start}} \in Q_{\mathrm{dummy}}$):** Set $Q(B') := Q_{\mathrm{keep}} \cup \{q_{\mathrm{start}}\}$ with start state $q_{\mathrm{start}}$ (size $|Q_{\mathrm{keep}}| + 1 \le S$ since $q_{\mathrm{start}} \notin Q_{\mathrm{keep}}$). Label $q_{\mathrm{start}}$ with the leaf variable $l_{w_1}$, and for every $b \in [k]$ and every $q' \in \mathrm{Reach}_{\mathrm{dummy}}(q_{\mathrm{start}})$, add an edge $q_{\mathrm{start}} \xrightarrow{b} q'$. (Note $\mathrm{ACCEPT} \notin \mathrm{Reach}_{\mathrm{dummy}}(q_{\mathrm{start}})$, else $B$ would accept $T^I$ for every $I$, including NO-instances; and $q_{\mathrm{start}}$ has in-degree $0$ in $B'$ because $\mathrm{Reach}_{\mathrm{dummy}}(r) \subseteq Q_{\mathrm{keep}}$ never contains $q_{\mathrm{start}}$.)
- In both cases, for every $q \in Q_{\mathrm{keep}} \setminus \{\mathrm{ACCEPT}\}$, every kept relabeled outgoing edge $q \xrightarrow{b} r$ of $B$, and every $q' \in \mathrm{Reach}_{\mathrm{dummy}}(r)$, add an edge $q \xrightarrow{b} q'$ to $B'$.

We verify correctness and thriftiness of $B'$ for every input $I$ of $\mathrm{DE}_G(k)$:
1. *(Completeness)* Let $P$ be any accepting computation of $B$ on $T^I$. Every step of $P$ leaving a state in $Q_{\mathrm{dummy}}$ must traverse an active dummy edge, and every step leaving $q \in Q_{\mathrm{keep}} \setminus \{\mathrm{ACCEPT}\}$ must traverse a kept edge whose new label equals $X'(q)^I$ (by (2) and (4)). Extracting the subsequence of visits to $Q_{\mathrm{keep}}$ (preceded in Case 2 by $q_{\mathrm{start}} \xrightarrow{l_{w_1}^I} q_{\mathrm{first}}$) yields an accepting computation $P'$ of $B'$ on $I$.
2. *(Soundness and Thriftiness)* Conversely, let $P'$ be any accepting computation of $B'$ on $I$. Replacing each bypassed edge $q \xrightarrow{b} q'$ by its originating kept edge $q \xrightarrow{\ell} r$ followed by a witnessing active-dummy path $r \leadsto q'$ in $Q_{\mathrm{dummy}}$ (and in Case 2 replacing the initial step $q_{\mathrm{start}} \xrightarrow{l_{w_1}^I} q_{\mathrm{first}}$ by a witnessing active-dummy path $q_{\mathrm{start}} \leadsto q_{\mathrm{first}}$ in $Q_{\mathrm{dummy}}$) produces a valid accepting computation $P$ of $B$ on $T^I$ visiting the exact same subset of $Q_{\mathrm{keep}}$. Hence $B'$ accepts $I \iff B$ accepts $T^I \iff I$ is a YES-instance. Furthermore, if any state $q$ on $P'$ queries an internal variable $f_u(b_1, b_2)$, then $q \in Q_{\mathrm{keep}}$ (in Case 2, $q_{\mathrm{start}}$ queries leaf $l_{w_1}$), so $q$ lies on the accepting computation $P$ of $B$ on $T^I$ querying $(\langle v_1 u, b_1 \rangle, \langle v_2 u, b_2 \rangle)$. By accepting-path closure-incrementalness of $B$, both $\langle v_1 u, b_1 \rangle$ and $\langle v_2 u, b_2 \rangle$ belong to $\mathrm{cl}_{T^I}(\{1\})$, forcing $b_1 = v_1^I$ and $b_2 = v_2^I$. Thus $B'$ is an accepting-path nondeterministic thrifty $k$-way BP solving $\mathrm{DE}_G(k)$ with $|Q(B')| \le S$. $\blacksquare$

---

## 4. Explicit Subexponential Lower Bounds (Theorems 2 and 3)

### 4.1 Self-Contained Pyramid Pebbling Bound and Theorem 2

For $h \ge 2$, the **Pyramid DAG** $\Pi_h$ has vertex set $V(\Pi_h) = \{(i, j) : 1 \le j \le i \le h\}$ ($n = h(h+1)/2$ nodes), root $\root = (1, 1)$, leaves $\{(h, 1), \dots, (h, h)\}$, and for every internal node $(i, j)$ ($1 \le i \le h - 1$), two distinct children $(i + 1, j)$ and $(i + 1, j + 1)$.

**Lemma 5 (Cook 1974 — Self-Contained Pyramid Black Pebbling Bound).**
*For every $h \ge 2$, $P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(\Pi_h) \ge P_{\mathrm{black}}(\Pi_h) \ge h$.*

*Proof.* Call a directed path from a leaf $(h, j)$ to $\root = (1, 1)$ a *root-leaf path*, and call a subset $C \subseteq V(\Pi_h)$ *closed* if every root-leaf path intersects $C$, and *open* otherwise. Let $C_0 = \emptyset, C_1, \dots, C_\tau$ be any complete black pebbling sequence of $\Pi_h$ (even with sliding). Since $C_0$ is open and $C_\tau \ni (1, 1)$ is closed, there is a first index $t \ge 1$ such that $C_t$ is closed. Then $C_{t - 1}$ is open, so there exists a root-leaf path $\gamma = \bigl((h, c_h), (h - 1, c_{h-1}), \dots, (1, c_1)\bigr)$ (where $c_1 = 1$ and $c_{i+1} \in \{c_i, c_i + 1\}$ for each $1 \le i \le h - 1$) disjoint from $C_{t - 1}$.

Because $C_t$ is closed, the move $C_{t - 1} \to C_t$ must place a pebble on some node $u \in \gamma$ (removals cannot make an open configuration closed). Suppose $u = (i_0, c_{i_0})$ were an internal node ($i_0 \le h - 1$); then both children $(i_0 + 1, c_{i_0})$ and $(i_0 + 1, c_{i_0} + 1)$ of $u$ lie in $C_{t - 1}$, contradicting that $(i_0 + 1, c_{i_0 + 1}) \in \gamma$ is disjoint from $C_{t - 1}$. Thus $u = (h, c_h)$ is a leaf, and $C_t = C_{t - 1} \cup \{(h, c_h)\}$ (no children removed).

For each $i \in \{1, \dots, h - 1\}$, define a downward path $\beta_i$ starting from the child of $(i, c_i)$ **not** on $\gamma$:
- If $c_{i+1} = c_i + 1$, the off-$\gamma$ child is $(i + 1, c_i)$; let $\beta_i := \bigl((h, c_i), (h - 1, c_i), \dots, (i + 1, c_i)\bigr)$ (constant column $j = c_i$).
- If $c_{i+1} = c_i$, the off-$\gamma$ child is $(i + 1, c_i + 1)$; let $\beta_i := \bigl((h, c_i + h - i), \dots, (i + 1, c_i + 1)\bigr)$ (constant diagonal $r - j = i - c_i$).

We verify that $\gamma, \beta_1, \dots, \beta_{h - 1}$ are **pairwise vertex-disjoint**:
- *Left-branches lie strictly left of $\gamma$ and are disjoint from each other:* If $\beta_i$ is a left-branch ($c_{i+1} = c_i + 1$), then for every row $r \ge i + 1$, since $c_r$ is non-decreasing in $r$, $c_i < c_{i+1} \le c_r$; thus every $(r, c_i) \in \beta_i$ satisfies $c_i < c_r$ (disjoint from $\gamma$), and for two left-branches $i_1 < i_2$, $c_{i_1} < c_{i_1 + 1} \le c_{i_2}$ (distinct constant columns).
- *Right-branches lie strictly right of $\gamma$ and are disjoint from each other:* If $\beta_i$ is a right-branch ($c_{i+1} = c_i$), then $r - c_r$ is non-decreasing in $r$ and strictly increases at $i \to i + 1$ ($(i + 1) - c_{i+1} = i - c_i + 1$), so for every row $r \ge i + 1$, $i - c_i < r - c_r$, i.e., $c_i + r - i > c_r$ (strictly right of $\gamma$, hence disjoint from $\gamma$ and all left-branches!). For two right-branches $i_1 < i_2$, $i_1 - c_{i_1} < (i_1 + 1) - c_{i_1 + 1} \le i_2 - c_{i_2}$ (distinct constant diagonals).

Finally, for every $i \in \{1, \dots, h - 1\}$, concatenating $\beta_i$ with the upper segment of $\gamma$ from $(i, c_i)$ to $(1, 1)$ gives a root-leaf path. Because $C_t = C_{t-1} \cup \{(h, c_h)\}$ contains no vertex of $\gamma$ above row $h$, and $C_t$ is closed, every $\beta_i$ ($1 \le i \le h - 1$) contains at least one pebble of $C_t$. Together with $(h, c_h) \in C_t \cap \gamma$, pairwise disjointness yields $|C_t| \ge (h - 1) + 1 = h$. $\blacksquare$

**Theorem 2 (Self-Contained Subexponential Lower Bounds via $\Pi_h$).**
1. *For every $h \ge 2$, let $n = h(h+1)/2$, $T = \lfloor \sqrt{h - 1} \rfloor$, and $k = \lceil 6n / T \rceil = \Theta(h^{3/2})$. The input size of $\mathrm{DE}_{\Pi_h}(k)$ is $M = \Theta(h^5 \log h)$, and every unrestricted nondeterministic thrifty $k$-way BP solving $\mathrm{DE}_{\Pi_h}(k)$ has size*
   $$S \;>\; 2^{\lceil T / 2 \rceil - 1} \;=\; 2^{\Omega(\sqrt{h})} \;=\; 2^{\Omega\!\left(M^{1/10} / (\log M)^{1/10}\right)}.$$
2. *For every sufficiently large $m$, every nondeterministic semantic-incremental $m$-way BP (even under the weakest accepting-path closure-incremental definition) solving $\mathrm{GEN}[m]$ has size*
   $$S \;=\; 2^{\Omega(m^{1/7})}.$$

*Proof.* Part (1) follows immediately from Theorem 1 and Lemma 5 ($p = P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(\Pi_h) \ge h$, so $T = \lfloor \sqrt{h - 1} \rfloor$). For Part (2), given any sufficiently large $m$, let $h \ge 2$ be the largest integer such that $3 k(h) n(h) + n(h) + 1 \le m$, where $n(h) = h(h+1)/2$, $T(h) = \lfloor \sqrt{h - 1} \rfloor$, and $k(h) = \lceil 6 n(h) / T(h) \rceil$. Since $3 k(h) n(h) + n(h) + 1 = \Theta(h^{7/2})$, we have $h = \Theta(m^{2/7})$ and $T(h) = \Theta(m^{1/7})$. By Lemma 4 (applicable because $m \ge 3 k(h) n(h) + n(h) + 1$ and every internal node of $\Pi_h$ has two distinct children) followed by Part (1), every accepting-path closure-incremental nondeterministic $m$-way BP solving $\mathrm{GEN}[m]$ has size $S > 2^{\lceil T(h)/2 \rceil - 1} = 2^{\Omega(m^{1/7})}$. $\blacksquare$

### 4.2 Sharper Lower Bounds via Paul–Tarjan–Celoni (1977) DAGs

**Theorem 3 (Sharper Lower Bounds via Paul–Tarjan–Celoni DAGs).**
*There exist constants $c_1, c_2 > 0$ such that:*
1. *For the Paul–Tarjan–Celoni (1977) family of in-degree-$\le 2$ rooted DAGs $\{G_t\}$ with $n_t = \Theta(t)$ nodes and $P_{\mathrm{black}}(G_t) \ge c_0 n_t / \log_2 n_t$, setting $T_t := \lfloor\sqrt{P_{\mathrm{black}}(G_t) - 1}\rfloor$ and $k_t := \lceil 6 (n_t + 1) / T_t \rceil = \Theta(\sqrt{n_t \log n_t})$ (input size $M_t = \Theta(n_t^2 \log^2 n_t)$), every unrestricted nondeterministic thrifty $k_t$-way BP solving $\mathrm{DE}_{G_t}(k_t)$ has size*
   $$S \;\ge\; 2^{c_1 \sqrt{n_t / \log_2 n_t}} \;=\; 2^{\Omega\!\left(M_t^{1/4} / \log M_t\right)}.$$
2. *For infinitely many $m$ (with $m_t := 3 k_t (n_t + 1) + (n_t + 1) + 1 = \Theta(n_t^{3/2} \sqrt{\log n_t})$), every nondeterministic semantic-incremental $m$-way BP (even accepting-path closure-incremental) solving $\mathrm{GEN}[m]$ has size*
   $$S \;\ge\; 2^{c_2 m^{1/3} / (\log_2 m)^{2/3}}.$$

*Proof.* By Paul–Tarjan–Celoni (1977) (as cited in Wehr `arXiv:1101.2705v1` Corollary `c:strong_dag_lb`), there exists a family of connected rooted DAGs $\{G_t\}_{t \ge 1}$ with $n_t = \Theta(t)$ nodes, in-degree at most $2$, and $P_{\mathrm{black}}(G_t) \ge c_0 n_t / \log_2 n_t$ for an absolute constant $c_0 > 0$. Part (1) follows immediately from Theorem 1 applied directly to $G_t$ (since $k_t \ge \lceil 6 n_t / T_t \rceil$). For Part (2), if any internal node of $G_t$ has in-degree $1$, add one fresh leaf $w_{\mathrm{pad}}$ and connect $(w_{\mathrm{pad}}, u)$ to every in-degree-$1$ internal node $u$, producing a connected rooted DAG $G'_t$ with $n'_t \le n_t + 1$ nodes in which every internal node has two distinct children. Deleting $w_{\mathrm{pad}}$ from every configuration of any no-sliding black pebbling of $G'_t$ leaves a valid no-sliding black pebbling of $G_t$, so $P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G'_t) \ge P_{\mathrm{black}}^{\mathrm{no\text{-}slide}}(G_t) \ge P_{\mathrm{black}}(G_t)$. Since $k_t = \lceil 6(n_t + 1) / T_t \rceil \ge \lceil 6 n'_t / T_t \rceil$ and $m_t = 3 k_t (n_t + 1) + (n_t + 1) + 1 \ge 3 k_t n'_t + n'_t + 1$, Lemma 4 and Theorem 1 applied to $G'_t$ yield Part (2). $\blacksquare$

---

## 5. Why This Bypasses the Binary-Tree Barrier & Exact Verification

- **Why the binary-tree barrier did not obstruct general DAGs:** On the complete binary tree $T^h$ ($n = 2^h - 1$), $P_{\mathrm{black}}(T^h) = h = \log_2(n + 1)$, and the recursive query sequence $W(u) := W(v_1), W(v_2), u, W(v_1), W(v_2)$ visits all nodes of $T^h$ in length $L = \Theta(4^h) = \Theta(n^2)$ while keeping $|\partial Q(v)| \le 2$ on every interval of $\mathcal{T}$ (matching Lemma 2's $2 M \lceil \log_2 L \rceil = O(h)$). On high-pebbling DAGs ($\Pi_h$ with $P_{\mathrm{black}} = \Theta(\sqrt{n})$ and `PTC77` with $P_{\mathrm{black}} = \Omega(n / \log n)$), $P_{\mathrm{black}}(G) \gg \log n$ breaks this balance and forces $M \cdot \log_2 S = \Omega(P_{\mathrm{black}}(G))$, which combined with constant-function single-segment cut-and-paste yields subexponential lower bounds for **unrestricted** nondeterministic thrifty and semantic-incremental BPs.
- **Exact mechanical verification:** [`verify.py`](verify.py) (AST-verified zero float literals, zero `float()`, zero `/`) constructively verifies Lemma 1, Lemma 2 (on $T^3$–$T^5$ including adversarial $W(\root)$, $\Pi_2$–$\Pi_6$, and 200 random rooted DAGs), Lemma 3 (exact tag injectivity and spliced accepting computations on explicit cyclic/non-read-once/white-pebble NTBPs), Lemma 4 (exact $\mathrm{cl}_{T^I}(\{1\})$ and dummy-cycle-bypassing simulation $B \mapsto B'$ with $q_{\mathrm{start}} \in Q_{\mathrm{dummy}}$), Lemma 5 (all $2^{h-1}$ root-leaf paths of $\Pi_h$ for $h = 2 \dots 7$), and all exact integer inequalities of Theorems 1–3.
