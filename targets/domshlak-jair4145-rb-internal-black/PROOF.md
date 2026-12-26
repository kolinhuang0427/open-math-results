# Disproof: Optimal Red-Black Planning with Internal Black Nodes Is $\mathrm{NP}$-Complete

**Target:** Carmel Domshlak and Anton Nazarenko, *The Complexity of Optimal Monotonic Planning: The Bad, The Good, and The Causal Graph*, *Journal of Artificial Intelligence Research* **48** (2013), 783–812, Section 6 (p. 809 / PDF p. 27), `doi:10.1613/jair.4145`.

**Verdict:** **NO** (assuming $\mathrm{P} \neq \mathrm{NP}$). Extending the tractable fragments of optimal monotonic (MFDR) planning from Theorems 3, 5, and 6 (Table 1, p. 808) to red-black (RB) planning in which even a **single** internal causal-graph node keeps its regular (black, FDR) semantics yields an **$\mathrm{NP}$-complete** optimal planning problem—even under simultaneous severe structural restrictions (acyclic causal graph, treewidth $2$, in-degree $2$, domain size $4$ for the single black variable and binary domains for all red variables, $M$-unfoldable, prevail-decomposable with $|PR_v| = 1$, unary unit-cost operators, and symmetrically invertible black transitions). Moreover, restricting **every** state variable (including all black variables) to be binary ($|D(v)| = 2$) remains **$\mathrm{NP}$-complete** with only $|V_B| = 3$ symmetrically invertible internal black variables, acyclic causal graph, treewidth $\le 4$, in-degree $\le 4$, $M$-unfoldable, prevail-decomposable with $|PR_v| = 1$, and unary unit-cost operators.

---

## 1. Formal Definitions

Following Domshlak and Nazarenko (*JAIR* **48**, 2013, §2.1, pp. 786–787, and §6, p. 809):

- An **FDR planning task** is $\Pi = \langle V, A, I, G, \mathrm{cost} \rangle$, where $V$ is a finite set of state variables with finite domains $D(v)$, $I$ is an initial complete assignment, $G$ is a partial goal assignment on $V(G) \subseteq V$, each action $a \in A$ is a pair $\langle \mathrm{pre}(a), \mathrm{eff}(a) \rangle$ of partial variable assignments, and $\mathrm{cost} : A \to \mathbb{R}_{\ge 0}$.
- A **red-black (RB) planning task** equips an FDR task with a partition $V = V_R \sqcup V_B$ into *red* (monotonic, value-accumulating) variables $V_R$ and *black* (regular, value-switching) variables $V_B$.
  - An RB state $s$ assigns each $v \in V_R$ a non-empty subset $s[v] \subseteq D(v)$ and each $v \in V_B$ a single value $s[v] \in D(v)$.
  - The initial RB state $I_{\mathrm{RB}}$ has $I_{\mathrm{RB}}[v] = \{I[v]\}$ for $v \in V_R$ and $I_{\mathrm{RB}}[v] = I[v]$ for $v \in V_B$.
  - An action $a$ is *applicable* in $s$ iff $\mathrm{pre}(a)[v] \in s[v]$ for all $v \in V(\mathrm{pre}(a)) \cap V_R$ and $\mathrm{pre}(a)[v] = s[v]$ for all $v \in V(\mathrm{pre}(a)) \cap V_B$.
  - Applying $a$ produces $s^a$ with $s^a[v] = s[v] \cup \{\mathrm{eff}(a)[v]\}$ for $v \in V(\mathrm{eff}(a)) \cap V_R$, $s^a[v] = \mathrm{eff}(a)[v]$ for $v \in V(\mathrm{eff}(a)) \cap V_B$, and $s^a[v] = s[v]$ for $v \notin V(\mathrm{eff}(a))$.
  - An action sequence $\rho = \langle a_1, \dots, a_m \rangle$ is an *RB plan* if it is sequentially applicable starting at $I_{\mathrm{RB}}$ and the final state $s$ satisfies $G[v] \in s[v]$ for all $v \in V(G) \cap V_R$ and $G[v] = s[v]$ for all $v \in V(G) \cap V_B$. Its cost is $\mathrm{cost}(\rho) = \sum_{i=1}^m \mathrm{cost}(a_i)$.
  - The **decision version of optimal RB planning** asks, given $(\Pi, B)$ with $B \in \mathbb{Z}_{\ge 0}$ (for unit-cost tasks), whether $\Pi$ admits an RB plan of cost at most $B$.
- The **causal graph** $CG_\Pi$ is the digraph on vertex set $V$ containing arc $(v, v')$ iff $v \neq v'$ and some action $a \in A$ satisfies $(v, v') \in (V(\mathrm{eff}(a)) \cup V(\mathrm{pre}(a))) \times V(\mathrm{eff}(a))$. A node $v \in V$ is *internal* if both $\mathrm{in\text{-}deg}(v) \ge 1$ and $\mathrm{out\text{-}deg}(v) \ge 1$. The treewidth $\mathrm{tw}(CG_\Pi)$ is the treewidth of its underlying undirected graph (§2.2, p. 787).
- For $v \in V$, $A_v = \{a \in A \mid v \in V(\mathrm{eff}(a))\}$, and $\rho \downarrow_U$ denotes the subsequence of $\rho$ consisting of actions whose effect touches at least one variable in $U \subseteq V$.
- An infinite task family is **$M$-unfoldable** (Definitions 2–4, pp. 796, 798) if $|D^\oplus(v)| = O(\|\Pi\|^c)$ for a fixed constant $c$ and all $v \in V$, where $D^\oplus(v)$ is the set of value subsets reachable from $\{I[v]\}$ in $\mathrm{DTG}(v, \Pi^+)$. Any task family with bounded variable domains ($|D(v)| = O(1)$) is trivially $M$-unfoldable since $|D^\oplus(v)| \le 2^{|D(v)|} - 1 = O(1)$.
- An infinite task family is **prevail decomposable** (Definition 5, p. 801) if for every $v \in V$, either $PR_v = \{\mathrm{pre}(a)[V(\mathrm{pre}(a)) \setminus \{v\}] \mid a \in A_v\}$ has size $O(\log \|\Pi\|)$, or the set of rooted arborescences $ARB_v$ of $\mathrm{DTG}(v, \Pi)$ rooted in $I[v]$ covering $G[v]$ (if $v \in V(G)$) has size $O(\log \|\Pi\|)$.
- An action set is *unary* if $|V(\mathrm{eff}(a))| = 1$ for all $a \in A$, *unit-cost* if $\mathrm{cost}(a) = 1$ for all $a \in A$, and a black variable $v \in V_B$ is *symmetrically invertible* if for every action $a \in A_v$ with $\mathrm{pre}(a)[v] = x$ and $\mathrm{eff}(a)[v] = y$, there exists an action $a^{-1} \in A_v$ with $\mathrm{pre}(a^{-1})[v] = y$, $\mathrm{eff}(a^{-1})[v] = x$, the same prevail condition $\mathrm{pre}(a^{-1})[V \setminus \{v\}] = \mathrm{pre}(a)[V \setminus \{v\}]$, and the same cost $\mathrm{cost}(a^{-1}) = \mathrm{cost}(a)$.

---

## 2. Auxiliary Hardness Lemma: Stutter-Free 4-Letter SCS

Define the following two decision problems:

- **$\mathrm{SCS}_2$ (Binary Shortest Common Supersequence):** Given a finite list of strings $\sigma_1, \dots, \sigma_s \in \{0, 1\}^*$ and an integer $t \ge 0$, does there exist $w \in \{0, 1\}^*$ with $|w| \le t$ containing every $\sigma_j$ as a subsequence? By Räihä and Ukkonen (*Theoretical Computer Science* **16**(2), 1981, pp. 187–198), $\mathrm{SCS}_2$ is $\mathrm{NP}$-complete.
- **$\mathrm{MSCS}_4^*$ (Restricted Modified 4-Letter SCS):** Given an integer $s \ge 1$, nonempty strings $u_1, \dots, u_s \in \{0, 1, 2, 3\}^+$ such that:
  1. (*stutter-free*) no $u_j$ contains two equal consecutive symbols ($u_{j,r} \neq u_{j,r+1}$ for all $1 \le r < |u_j|$), and
  2. (*initial-symbol restriction*) no $u_j$ begins with $2$ ($u_{j,1} \neq 2$),

  and an integer $k \ge 0$, does there exist $u \in \{0, 1, 2, 3\}^*$ with $|u| \le k$ containing every $u_j$ as a subsequence?

**Lemma 1 ($\mathrm{SCS}_2 \le_p \mathrm{MSCS}_4^*$).** There is a polynomial-time many-one reduction from $\mathrm{SCS}_2$ to $\mathrm{MSCS}_4^*$ that, on every non-trivial instance (with $s \ge 1$, all $\sigma_j$ nonempty, and $t \ge \max_j |\sigma_j|$), outputs $u_j = f(\sigma_j)$ and $k = 2t$, where $f : \{0, 1\}^* \to \{0, 1, 2, 3\}^*$ is the morphism defined by $f(0) = 02$ and $f(1) = 13$. Moreover, every image $f(w)$ of a nonempty binary string $w$ is stutter-free and starts with a symbol in $\{0, 1\}$ (hence $\neq 2$).

*Proof.* Given $(\sigma_1, \dots, \sigma_s, t)$:
- Delete all empty strings $\sigma_j = \varepsilon$ (they are subsequences of every string).
- If no strings remain, output the fixed yes-instance $(\langle 02 \rangle, 2)$ (since $u = 02$ has length $2$).
- If $t < \max_j |\sigma_j|$, output the fixed no-instance $(\langle 02 \rangle, 1)$ (since $|02| = 2 > 1$).
- Otherwise $s \ge 1$, every $|\sigma_j| \ge 1$, and $t \ge 1$. Set $u_j = f(\sigma_j)$ for $j \in [s]$ and $k = 2t$. Clearly this runs in polynomial time.

For any nonempty $w \in \{0, 1\}^+$, the morphism $f$ maps $0 \mapsto 02$ and $1 \mapsto 13$, so $|f(w)| = 2|w| \ge 2$ and its first symbol lies in $\{0, 1\}$ (never $2$). Within each block $f(x)$ the two symbols are distinct ($(0,2)$ or $(1,3)$), and across any boundary $f(x)f(y)$ the adjacent pair lies in $\{(2,0), (2,1), (3,0), (3,1)\}$, whose entries are always distinct. Hence $f(w)$ is stutter-free, so $(u_1, \dots, u_s, 2t)$ is a valid $\mathrm{MSCS}_4^*$ instance.

We prove equivalence:
- **($\Rightarrow$)** Suppose $w \in \{0, 1\}^*$ with $|w| \le t$ contains every $\sigma_j$ as a subsequence. Since $s \ge 1$ and $|\sigma_1| \ge 1$, $w$ is nonempty. Because morphisms preserve the subsequence relation, $f(w)$ contains every $f(\sigma_j) = u_j$ as a subsequence, has length $|f(w)| = 2|w| \le 2t = k$, is stutter-free, and begins with a symbol in $\{0, 1\} \setminus \{2\}$.
- **($\Leftarrow$)** Suppose $u \in \{0, 1, 2, 3\}^*$ with $|u| \le 2t$ contains every $u_j = f(\sigma_j)$ as a subsequence. Define two erasing morphisms $\pi, \rho : \{0, 1, 2, 3\}^* \to \{0, 1\}^*$ on letters by
  $$\pi(0) = 0,\quad \pi(1) = 1,\quad \pi(2) = \pi(3) = \varepsilon,$$
  $$\rho(0) = \rho(1) = \varepsilon,\quad \rho(2) = 0,\quad \rho(3) = 1.$$
  Notice that $\pi(f(0)) = \pi(02) = 0$, $\pi(f(1)) = \pi(13) = 1$, and $\rho(f(0)) = \rho(02) = 0$, $\rho(f(1)) = \rho(13) = 1$. Thus $\pi(f(\sigma_j)) = \sigma_j$ and $\rho(f(\sigma_j)) = \sigma_j$ for every $j \in [s]$. Since morphisms preserve subsequences, both $\pi(u)$ and $\rho(u)$ are common supersequences of $\sigma_1, \dots, \sigma_s$. Furthermore, $|\pi(a)| + |\rho(a)| = 1$ for every $a \in \{0, 1, 2, 3\}$, so
  $$|\pi(u)| + |\rho(u)| = |u| \le 2t.$$
  Hence $\min(|\pi(u)|, |\rho(u)|) \le t$, so at least one of $\pi(u), \rho(u)$ witnesses a yes-instance of $\mathrm{SCS}_2$. $\square$

*(Remark: Every yes-instance of $\mathrm{MSCS}_4^*$ produced from $\mathrm{SCS}_2$ in fact has a stutter-free common supersequence $u$ starting with a symbol $\neq 2$ of length $|u| \le k$—both for the non-trivial branch $u = f(w)$ and for the trivial branch $(\langle 02 \rangle, 2)$ with $u = 02$. Also, Lemma 1 implies the exact optimal-length identity $\mathrm{opt}_{\mathrm{MSCS}_4^*}(f(S)) = 2\,\mathrm{opt}_{\mathrm{SCS}_2}(S)$ for every nonempty set $S$ of nonempty binary strings: if a common supersequence $u$ had length $2t - 1$, then $\min(|\pi(u)|, |\rho(u)|) \le t - 1$, giving a supersequence $f(w)$ of length $2t - 2 < 2t - 1$.)*

**Lemma 2 (Stutter-Free Compression).** Let $x_0, x_1, \dots, x_m \in \{0, 1, 2, 3\}$ be any sequence with $x_0 = 2$. Form $y_0, y_1, \dots, y_q$ by collapsing maximal contiguous runs of equal symbols (so $y_0 = 2$, $y_r \neq y_{r-1}$ for all $1 \le r \le q$, and $q \le m$). If a nonempty stutter-free string $u_j = u_{j,1} \cdots u_{j,\ell_j}$ with $u_{j,1} \neq 2$ is a subsequence of $x_0, x_1, \dots, x_m$, then $u_j$ is a subsequence of $y_1 \cdots y_q$.

*Proof.* Let $0 \le p_1 < p_2 < \dots < p_{\ell_j} \le m$ satisfy $x_{p_h} = u_{j,h}$ for all $h \in [\ell_j]$. For each $p \in \{0, \dots, m\}$, let $r(p) \in \{0, \dots, q\}$ be the index of the run containing position $p$, so $y_{r(p)} = x_p$ and $p < p'$ implies $r(p) \le r(p')$. Since $y_{r(p_1)} = x_{p_1} = u_{j,1} \neq 2 = y_0$, we have $r(p_1) \ge 1$. For every $2 \le h \le \ell_j$, we have $r(p_{h-1}) \le r(p_h)$, and equality is impossible because $y_{r(p_{h-1})} = u_{j,h-1} \neq u_{j,h} = y_{r(p_h)}$; hence $r(p_{h-1}) < r(p_h)$. Thus $1 \le r(p_1) < \dots < r(p_{\ell_j}) \le q$ exhibits $u_j$ as a subsequence of $y_1 \cdots y_q$. $\square$

---

## 3. Theorem 1: Single Internal Black Node ($|V_B| = 1$, $|D(b)| = 4$, $\mathrm{tw} = 2$)

**Theorem 1.** Let $\mathcal{F}_4$ be the class of RB planning tasks (with integer cost budgets $B$) satisfying all of the following simultaneously:
1. $CG_\Pi$ is a DAG with $\mathrm{tw}(CG_\Pi) = 2$ and maximum in-degree $2$;
2. $|V_B| = 1$, and the unique black variable $b \in V_B$ is an *internal* node ($\mathrm{in\text{-}deg}(b) = 1$, $\mathrm{out\text{-}deg}(b) \ge 1$), has $|D(b)| = 4$, and is symmetrically invertible;
3. every red variable $v \in V_R$ is binary ($|D(v)| = 2$);
4. $|D^\oplus(b)| = 8$, $|D^\oplus(v)| = 2$ for all $v \in V_R$, and $|PR_v| = 1$ for all $v \in V$ (so in particular the task is $M$-unfoldable and prevail decomposable);
5. every action is unary ($|V(\mathrm{eff}(a))| = 1$) and unit-cost ($\mathrm{cost}(a) = 1$).

Then optimal RB planning restricted to $\mathcal{F}_4$ is **$\mathrm{NP}$-complete**. In particular, optimal RB planning is $\mathrm{NP}$-hard for every superclass of $\mathcal{F}_4$, including the single-internal-black extensions of Theorems 3, 5, and 6 of Domshlak and Nazarenko (*JAIR* **48**, 2013).

### Construction

Given an instance $(u_1, \dots, u_s, k)$ of $\mathrm{MSCS}_4^*$ with all $\ell_j = |u_j| \ge 2$ (as produced by Lemma 1; $s \ge 1$, $L = \sum_{j=1}^s \ell_j$, each $u_j$ stutter-free and $u_{j,1} \neq 2$), construct $\Pi_4 = \langle V, A, I, G, \mathrm{cost}, V_R, V_B \rangle$ as follows:

- **Variables:**
  - $V_B = \{b\}$ with $D(b) = \{0, 1, 2, 3\}$.
  - $V_R = \{r_0\} \cup \{v_{j,h} \mid j \in [s],\, h \in [\ell_j]\}$, each with domain $\{0, 1\}$.
- **Initial state and goal:**
  - $I[b] = 2$, $I[r_0] = 0$, and $I[v_{j,h}] = 0$ for all $j, h$.
  - $G = \{r_0 \leftarrow 1\} \cup \{v_{j,h} \leftarrow 1 \mid j \in [s],\, h \in [\ell_j]\}$ ($V(G) = V_R$).
- **Actions (all unit cost, $\mathrm{cost}(a) = 1$):**
  - $\mathrm{init} = \langle \{r_0 \leftarrow 0\},\, \{r_0 \leftarrow 1\} \rangle$.
  - For all ordered pairs $(x, y) \in \{0, 1, 2, 3\}^2$ with $x \neq y$ ($12$ actions):
    $$\mathrm{move}_{x,y} = \langle \{r_0 \leftarrow 1,\, b \leftarrow x\},\, \{b \leftarrow y\} \rangle.$$
  - For each $j \in [s]$:
    $$\mathrm{set}_{j,1} = \langle \{b \leftarrow u_{j,1},\, v_{j,1} \leftarrow 0\},\, \{v_{j,1} \leftarrow 1\} \rangle,$$
    and for each $2 \le h \le \ell_j$:
    $$\mathrm{set}_{j,h} = \langle \{v_{j,h-1} \leftarrow 1,\, b \leftarrow u_{j,h},\, v_{j,h} \leftarrow 0\},\, \{v_{j,h} \leftarrow 1\} \rangle.$$
- **Budget:** $B = 1 + L + k$.

Clearly the construction runs in polynomial time ($|V| = 1 + 1 + L$, $|A| = 13 + L$). We verify immediately below that for every valid tuple $(u_1, \dots, u_s)$ with all $\ell_j \ge 2$ and every $B \in \mathbb{Z}_{\ge 0}$, the constructed pair $(\Pi_4, B)$ belongs to $\mathcal{F}_4$.

### Verification of Structural Properties (1)–(5)

- **Causal graph arcs:** $\mathrm{init}$ induces no arcs; each $\mathrm{move}_{x,y}$ induces $(r_0, b)$; each $\mathrm{set}_{j,1}$ induces $(b, v_{j,1})$; each $\mathrm{set}_{j,h}$ ($h \ge 2$) induces $(b, v_{j,h})$ and $(v_{j,h-1}, v_{j,h})$.
- **DAG:** Ordering $r_0$, then $b$, then $v_{j,1}, v_{j,2}, \dots, v_{j,\ell_j}$ for $j = 1, \dots, s$ is a topological ordering of $CG_{\Pi_4}$.
- **Internal black node & in-degree:** $\mathrm{pred}(r_0) = \emptyset$; $\mathrm{pred}(b) = \{r_0\}$ and $\mathrm{succ}(b) = \{v_{j,h}\}$, so $\mathrm{in\text{-}deg}(b) = 1$ and $\mathrm{out\text{-}deg}(b) = L \ge 2$; $\mathrm{pred}(v_{j,1}) = \{b\}$ ($\mathrm{in\text{-}deg} = 1$); $\mathrm{pred}(v_{j,h}) = \{b, v_{j,h-1}\}$ for $h \ge 2$ ($\mathrm{in\text{-}deg} = 2$).
- **Treewidth $\mathrm{tw}(CG_{\Pi_4}) = 2$:** Form a tree decomposition with root bag $B_0 = \{r_0, b\}$, and for each $j \in [s]$, attach a path of bags $B_{j,1} = \{b, v_{j,1}\}$ (adjacent to $B_0$) and $B_{j,h} = \{b, v_{j,h-1}, v_{j,h}\}$ (adjacent to $B_{j,h-1}$) for $2 \le h \le \ell_j$. Every vertex is present and induces a connected subtree ($r_0$ in $B_0$ only; $b$ in every bag; $v_{j,h}$ in $B_{j,h}$ and, if $h < \ell_j$, $B_{j,h+1}$), and every edge is contained in some bag. The maximum bag size is $3$, so $\mathrm{tw}(CG_{\Pi_4}) \le 2$. Since $\ell_1 \ge 2$, $\{b, v_{1,1}, v_{1,2}\}$ induces a triangle $K_3$, so $\mathrm{tw}(CG_{\Pi_4}) = 2$.
- **Symmetrically invertible $b$:** Each $\mathrm{move}_{x,y}$ has inverse $\mathrm{move}_{y,x}$ with the identical prevail condition $\{r_0 \leftarrow 1\}$ and identical cost $1$.
- **$M$-unfoldable & prevail decomposable:** All domains have size $\le 4$; in $\mathrm{DTG}(b, \Pi_4)$ the underlying unlabeled graph is $K_4$, so $D^\oplus(b)$ consists of all subsets of $\{0, 1, 2, 3\}$ containing $2$ ($|D^\oplus(b)| = 8$), and $|D^\oplus(v)| = 2$ for every $v \in V_R$. For $PR_v$: $PR_{r_0} = \{\{r_0 \leftarrow 0\}[\emptyset]\} = \{\emptyset\}$, $PR_b = \{\{r_0 \leftarrow 1\}\}$, and each $A_{v_{j,h}} = \{\mathrm{set}_{j,h}\}$ is a singleton, so $|PR_v| = 1$ for every $v \in V$.
- **Unary, unit-cost:** Immediate by definition.

### Reduction Correctness (for instances produced by Lemma 1)

First note a basic fact for **every** RB plan $\rho$ of $\Pi_4$: because $r_0$ and each $v_{j,h}$ start at $0$ and have goal value $1$, and the only action adding $1$ to $r_0$ is $\mathrm{init}$ while the only action adding $1$ to $v_{j,h}$ is $\mathrm{set}_{j,h}$, the plan $\rho$ must contain at least one occurrence of $\mathrm{init}$ and at least one occurrence of each $\mathrm{set}_{j,h}$. Hence
$$\mathrm{cost}(\rho) = |\rho| \ge 1 + L + |\rho \downarrow_{\{b\}}|.$$

- **($\Rightarrow$)** Suppose the $\mathrm{SCS}_2$ instance is a YES-instance. By Lemma 1, there exists a stutter-free common supersequence $u = y_1 y_2 \cdots y_q \in \{0, 1, 2, 3\}^+$ of $u_1, \dots, u_s$ with $q \le k$ and $y_1 \neq 2$. Set $y_0 = 2$. Construct an action sequence $\rho$ as follows:
  1. Execute $\mathrm{init}$ (so $r_0$ accumulates $\{0, 1\}$, permanently enabling all $\mathrm{move}_{x,y}$).
  2. For each $j \in [s]$, fix a witnessing subsequence embedding $1 \le i_{j,1} < \dots < i_{j,\ell_j} \le q$ with $y_{i_{j,h}} = u_{j,h}$.
  3. For $r = 1, \dots, q$: since $y_r \neq y_{r-1}$, execute $\mathrm{move}_{y_{r-1}, y_r}$ (setting $b$ to $y_r$); immediately afterward, execute $\mathrm{set}_{j,h}$ (in increasing order of $h$) for every pair $(j, h)$ with $i_{j,h} = r$.

  Each $\mathrm{set}_{j,h}$ is applicable when executed because $b = y_r = u_{j,h}$, $0 \in s[v_{j,h}]$ always holds under monotonic red semantics, and (for $h \ge 2$) $i_{j,h-1} < i_{j,h} = r$ ensures $\mathrm{set}_{j,h-1}$ has already run so $1 \in s[v_{j,h-1}]$. Every goal variable attains $1$ (and red variables never lose $1$). The total cost is $1 + q + L \le 1 + L + k = B$.

- **($\Leftarrow$)** Conversely, suppose $\Pi_4$ admits an RB plan $\rho = \langle a_1, \dots, a_M \rangle$ with $\mathrm{cost}(\rho) = M \le 1 + L + k$. Let $m = |\rho \downarrow_{\{b\}}|$; by the lower bound above, $m \le k$. Let $s_0 = I_{\mathrm{RB}}, s_1, \dots, s_M$ be the sequence of states along $\rho$, and let $x_t = s_t[b] \in \{0, 1, 2, 3\}$ for $0 \le t \le M$ (so $x_0 = 2$). Collapsing consecutive identical entries of $(x_0, \dots, x_M)$ produces $y_0, y_1, \dots, y_q$ with $y_0 = 2$ and $y_r \neq y_{r-1}$. Because only actions in $\rho \downarrow_{\{b\}}$ can change $s_t[b]$, each transition $y_{r-1} \to y_r$ corresponds to at least one action in $\rho \downarrow_{\{b\}}$, so $q \le m \le k$.

  For each $j \in [s]$ and $h \in [\ell_j]$, let $t_{j,h} \in [M]$ be the index of the *first* occurrence of $\mathrm{set}_{j,h}$ in $\rho$. Because $\mathrm{set}_{j,h}$ requires $b = u_{j,h}$ in state $s_{t_{j,h}-1}$, we have $x_{t_{j,h}-1} = u_{j,h}$. Moreover, for $h \ge 2$, $\mathrm{set}_{j,h}$ requires $1 \in s_{t_{j,h}-1}[v_{j,h-1}]$, and $\mathrm{set}_{j,h-1}$ is the unique action adding $1$ to $v_{j,h-1}$, so $t_{j,h-1} < t_{j,h}$, hence $t_{j,h-1} - 1 < t_{j,h} - 1$. Thus $u_j$ is a subsequence of $(x_0, x_1, \dots, x_M)$. By Lemma 2, $u_j$ is a subsequence of $u = y_1 \cdots y_q$. Therefore $u$ is a common supersequence of $u_1, \dots, u_s$ of length $q \le k$, and by Lemma 1 the original $\mathrm{SCS}_2$ instance is a YES-instance.

### $\mathrm{NP}$-Membership of $\mathcal{F}_4$

Let $(\Pi, B) \in \mathcal{F}_4$ be any YES-instance, and let $\rho$ be a minimum-cost (equivalently, shortest, since $\mathrm{cost}(a) = 1$ for all $a \in A$) RB plan for $\Pi$.
- Every action is unary; if any action $a$ in $\rho$ modifies a red variable $v \in V_R$ with $\mathrm{eff}(a)[v] \in s[v]$ already holding in the state $s$ before $a$, then $s^a = s$, so deleting $a$ preserves applicability and goal satisfaction while strictly reducing cost—contradicting minimality. Since each $v \in V_R$ is binary ($|D(v)| = 2$) and starts at $|I_{\mathrm{RB}}[v]| = 1$, each $v \in V_R$ can strictly gain a value at most once, so $|\rho \downarrow_{V_R}| \le |V_R|$.
- Partition $\rho \downarrow_{V_B}$ into at most $|\rho \downarrow_{V_R}| + 1 \le |V_R| + 1$ maximal contiguous blocks of black actions (before the first red action, between consecutive red actions, and after the last red action). Within each block, no red variable changes, so the full RB state is uniquely determined by $s[b] \in D(b)$. If any value in $D(b)$ repeats within a block, deleting the nonempty intervening subblock preserves the state entering the next red action (or goal) while strictly reducing cost—contradicting minimality. Because $|D(b)| = 4$, each block contains at most $3$ actions.

Hence $|\rho| \le |V_R| + 3(|V_R| + 1) = 4|V_R| + 3$, which is polynomial in $\|\Pi\|$. (On the reduction image $\Pi_4$, a tighter plan bound of $1 + 2L$ also holds.) A nondeterministic Turing machine can guess $\rho$ of length $\le 4|V_R| + 3$, simulate it under the RB semantics, verify goal satisfaction, and check $\mathrm{cost}(\rho) = |\rho| \le B$ in polynomial time.

Therefore optimal RB planning on $\mathcal{F}_4$ is **$\mathrm{NP}$-complete**. $\square$

---

## 4. Theorem 2: All Variables Binary ($|D(v)| = 2$ for Every $v \in V$, $|V_B| = 3$, $\mathrm{tw} \le 4$)

One might ask whether the hardness in Theorem 1 relies on the single black variable having domain size $4$ rather than $2$. We eliminate even that restriction using three binary internal black variables encoding $\{0, 1, 2, 3\}$ as the even-weight code in $\{0, 1\}^3$.

**Theorem 2.** Let $\mathcal{F}_{\mathrm{bin}}$ be the class of RB planning tasks (with integer cost budgets $B$) satisfying:
1. $CG_\Pi$ is a DAG with $\mathrm{tw}(CG_\Pi) \le 4$ and maximum in-degree $4$;
2. **every** state variable (red and black) is binary: $|D(v)| = 2$ for all $v \in V$;
3. $|V_B| = 3$, and all three black variables $b_1, b_2, b_3$ are *internal* nodes ($\mathrm{in\text{-}deg}(b_i) = 1$, $\mathrm{out\text{-}deg}(b_i) \ge 1$) and symmetrically invertible;
4. $|D^\oplus(v)| = 2$ and $|PR_v| = 1$ for all $v \in V$ (so in particular the task is $M$-unfoldable and prevail decomposable);
5. every action is unary and unit-cost.

Then optimal RB planning restricted to $\mathcal{F}_{\mathrm{bin}}$ is **$\mathrm{NP}$-complete**.

### Construction

Fix the even-weight binary code $c : \{0, 1, 2, 3\} \to \{0, 1\}^3$:
$$c(0) = (0, 0, 0),\qquad c(1) = (0, 1, 1),\qquad c(2) = (1, 0, 1),\qquad c(3) = (1, 1, 0).$$
Every pair of distinct codewords $c(x), c(y)$ ($x \neq y$) has exact Hamming distance $d_H(c(x), c(y)) = 2$ (as all six pairs differ in exactly two coordinates).

Given $(u_1, \dots, u_s, k)$ from Lemma 1 (with $s \ge 1$, $\ell_j = |u_j| \ge 2$, $L = \sum_{j=1}^s \ell_j$, stutter-free, $u_{j,1} \neq 2$), define $\Pi_{\mathrm{bin}}$:

- **Variables (all with domain $\{0, 1\}$):** $V_B = \{b_1, b_2, b_3\}$, $V_R = \{r_0\} \cup \{v_{j,h} \mid j \in [s],\, h \in [\ell_j]\}$.
- **Initial state and goal:** $I[r_0] = 0$, $I[v_{j,h}] = 0$, $(I[b_1], I[b_2], I[b_3]) = c(2) = (1, 0, 1)$; $G = \{r_0 \leftarrow 1\} \cup \{v_{j,h} \leftarrow 1 \mid j, h\}$.
- **Actions (all unit cost, $\mathrm{cost}(a) = 1$):**
  - $\mathrm{init} = \langle \{r_0 \leftarrow 0\},\, \{r_0 \leftarrow 1\} \rangle$.
  - For each $i \in \{1, 2, 3\}$ and $x \in \{0, 1\}$ ($6$ actions):
    $$\mathrm{flip}_{i,x} = \langle \{r_0 \leftarrow 1,\, b_i \leftarrow x\},\, \{b_i \leftarrow 1 - x\} \rangle.$$
  - Writing $c(a) = (c_1(a), c_2(a), c_3(a))$, for each $j \in [s]$:
    $$\mathrm{set}_{j,1} = \langle \{b_1 \leftarrow c_1(u_{j,1}),\, b_2 \leftarrow c_2(u_{j,1}),\, b_3 \leftarrow c_3(u_{j,1}),\, v_{j,1} \leftarrow 0\},\, \{v_{j,1} \leftarrow 1\} \rangle,$$
    and for each $2 \le h \le \ell_j$:
    $$\mathrm{set}_{j,h} = \langle \{v_{j,h-1} \leftarrow 1,\, b_1 \leftarrow c_1(u_{j,h}),\, b_2 \leftarrow c_2(u_{j,h}),\, b_3 \leftarrow c_3(u_{j,h}),\, v_{j,h} \leftarrow 0\},\, \{v_{j,h} \leftarrow 1\} \rangle.$$
- **Budget:** $B = 1 + L + 2k$.

Clearly $|V| = 4 + L$ and $|A| = 7 + L$. We verify immediately below that for every valid tuple $(u_1, \dots, u_s)$ with all $\ell_j \ge 2$ and every $B \in \mathbb{Z}_{\ge 0}$, the constructed pair $(\Pi_{\mathrm{bin}}, B)$ belongs to $\mathcal{F}_{\mathrm{bin}}$.

### Verification of Structural Properties (1)–(5)

- **Causal graph, DAG, internal nodes, in-degree:** Arcs are $(r_0, b_i)$ for $i \in \{1, 2, 3\}$, $(b_i, v_{j,h})$ for all $i, j, h$, and $(v_{j,h-1}, v_{j,h})$ for $h \ge 2$. Ordering $r_0, b_1, b_2, b_3$, then $v_{j,1}, \dots, v_{j,\ell_j}$ is topological, so $CG_{\Pi_{\mathrm{bin}}}$ is a DAG. Each $b_i$ has $\mathrm{in\text{-}deg}(b_i) = 1$ (from $r_0$) and $\mathrm{out\text{-}deg}(b_i) = L \ge 2$, hence is internal. Maximum in-degree is $4$ (at $v_{j,h}$ for $h \ge 2$: parents $b_1, b_2, b_3, v_{j,h-1}$).
- **Treewidth $\le 4$:** Set $B_0 = \{r_0, b_1, b_2, b_3\}$ (size $4$), $B_{j,1} = \{b_1, b_2, b_3, v_{j,1}\}$ (size $4$, adjacent to $B_0$), and $B_{j,h} = \{b_1, b_2, b_3, v_{j,h-1}, v_{j,h}\}$ (size $5$, adjacent to $B_{j,h-1}$) for $2 \le h \le \ell_j$. Every vertex induces a connected subtree ($r_0$ in $B_0$; each $b_i$ in every bag; $v_{j,h}$ in $B_{j,h}$ and optionally $B_{j,h+1}$), and every edge lies in some bag. Max bag size $5$ gives $\mathrm{tw}(CG_{\Pi_{\mathrm{bin}}}) \le 4$.
- **Symmetrically invertible, binary, $M$-unfoldable, prevail decomposable:** Every variable has domain $\{0, 1\}$, so $|D^\oplus(v)| = 2$ for every $v \in V$. For each $b_i$, $\mathrm{flip}_{i,0}$ and $\mathrm{flip}_{i,1}$ are mutual inverses with identical prevail $\{r_0 \leftarrow 1\}$ and cost $1$. Every variable has $|PR_v| = 1$ ($PR_{r_0} = \{\emptyset\}$, $PR_{b_i} = \{\{r_0 \leftarrow 1\}\}$, and each $A_{v_{j,h}}$ is a singleton). Every action is unary and unit-cost.

### Reduction Correctness

For any RB plan $\rho$ of $\Pi_{\mathrm{bin}}$, $\mathrm{init}$ and each $\mathrm{set}_{j,h}$ appear at least once, so $\mathrm{cost}(\rho) = |\rho| \ge 1 + L + |\rho \downarrow_{V_B}|$.

- **($\Rightarrow$)** Given a stutter-free common supersequence $u = y_1 \cdots y_q$ ($q \le k$, $y_1 \neq 2$, $y_0 = 2$) with subsequence embeddings $1 \le i_{j,1} < \dots < i_{j,\ell_j} \le q$: execute $\mathrm{init}$, then for each $r = 1, \dots, q$, execute the exact $d_H(c(y_{r-1}), c(y_r)) = 2$ bit-flip actions $\mathrm{flip}_{i, c_i(y_{r-1})}$ moving $(b_1, b_2, b_3)$ from $c(y_{r-1})$ to $c(y_r)$, followed immediately by all $\mathrm{set}_{j,h}$ with $i_{j,h} = r$ (in increasing order of $h$). Every precondition and goal is satisfied, and the total cost is $1 + 2q + L \le 1 + L + 2k = B$.

- **($\Leftarrow$)** Suppose $\rho = \langle a_1, \dots, a_M \rangle$ is an RB plan with $\mathrm{cost}(\rho) = M \le 1 + L + 2k$, so $|\rho \downarrow_{V_B}| \le 2k$. Let $s_0 = I_{\mathrm{RB}}, s_1, \dots, s_M$ be the states along $\rho$, and write $\beta(t) = (s_t[b_1], s_t[b_2], s_t[b_3]) \in \{0, 1\}^3$. Let $0 = \tau_0 < \tau_1 < \dots < \tau_m \le M$ be all time indices $t$ such that $\beta(t) \in C := \{c(0), c(1), c(2), c(3)\}$, and let $x_p = c^{-1}(\beta(\tau_p)) \in \{0, 1, 2, 3\}$ (so $x_0 = 2$). Collapse consecutive equal entries of $(x_0, \dots, x_m)$ into $(y_0, \dots, y_q)$ with $y_0 = 2$ and $y_r \neq y_{r-1}$, and pick one representative time index $\sigma_r$ from run $r$ (with $\sigma_0 = 0 < \sigma_1 < \dots < \sigma_q \le M$ and $\beta(\sigma_r) = c(y_r)$).

  Each action in $\rho \downarrow_{V_B}$ changes exactly one coordinate of $\beta$. Hence the number of actions in $\rho \downarrow_{V_B}$ occurring in the half-open index interval $(\sigma_{r-1}, \sigma_r]$ is at least $d_H(\beta(\sigma_{r-1}), \beta(\sigma_r)) = d_H(c(y_{r-1}), c(y_r)) = 2$. Since the intervals $(\sigma_0, \sigma_1], \dots, (\sigma_{q-1}, \sigma_q]$ are pairwise disjoint,
  $$2q \le |\rho \downarrow_{V_B}| \le 2k \implies q \le k.$$
  For each $(j, h)$, let $t_{j,h}$ be the first occurrence of $\mathrm{set}_{j,h}$ in $\rho$. Its precondition ensures $\beta(t_{j,h} - 1) = c(u_{j,h}) \in C$, so $t_{j,h} - 1 = \tau_{p_{j,h}}$ for a unique $p_{j,h}$ with $x_{p_{j,h}} = u_{j,h}$; and for $h \ge 2$, $t_{j,h-1} < t_{j,h}$ implies $p_{j,h-1} < p_{j,h}$. Thus every $u_j$ is a subsequence of $(x_0, \dots, x_m)$, so by Lemma 2 every $u_j$ is a subsequence of $u = y_1 \cdots y_q$. Since $q \le k$, Lemma 1 yields a yes-instance of $\mathrm{SCS}_2$.

### $\mathrm{NP}$-Membership of $\mathcal{F}_{\mathrm{bin}}$

Let $(\Pi, B) \in \mathcal{F}_{\mathrm{bin}}$ be any YES-instance, and let $\rho$ be a minimum-cost (shortest) RB plan for $\Pi$. By the exact same monotonicity argument as in Theorem 1, every red action in $\rho$ strictly enlarges $s[v]$ for its unique binary red variable $v \in V_R$, so $|\rho \downarrow_{V_R}| \le |V_R|$. Partitioning $\rho \downarrow_{V_B}$ into at most $|\rho \downarrow_{V_R}| + 1 \le |V_R| + 1$ maximal contiguous blocks of black actions, no red variable changes within any block, so the full RB state is uniquely determined by the joint black tuple $(s[b_1], s[b_2], s[b_3]) \in \{0, 1\}^3$. Since $|\{0, 1\}^3| = 8$, no block can repeat a joint black state without creating a strictly positive-cost redundant cycle, so each block has length at most $7$. Hence
$$|\rho| \le |V_R| + 7(|V_R| + 1) = 8|V_R| + 7,$$
which is polynomial in $\|\Pi\|$. (On the reduction image $\Pi_{\mathrm{bin}}$, a tighter plan bound of $1 + 3L$ also holds.) Guessing $\rho$ of length $\le 8|V_R| + 7$ and verifying applicability, goal satisfaction, and $|\rho| \le B$ places optimal RB planning on $\mathcal{F}_{\mathrm{bin}}$ in $\mathrm{NP}$. Therefore it is **$\mathrm{NP}$-complete**. $\square$

---

## 5. Summary Against Domshlak–Nazarenko (*JAIR* **48**, 2013, Table 1 & §6)

| Tractable MFDR fragment (Table 1) | Black leaves only | Single internal black node ($\mathcal{F}_4$) | Binary variables, 3 internal black nodes ($\mathcal{F}_{\mathrm{bin}}$) |
|---|---|---|---|
| $\omega = O(1)$, $\|D(v)\| = O(1)$ (Thm. 3) | $\mathrm{P}$ (analogous leaf-ext.*) | **$\mathrm{NP}$-complete** ($\omega=2, \|D(b)\|=4, \|D(v_R)\|=2$) | **$\mathrm{NP}$-complete** ($\omega \le 4, \|D(v)\|=2$) |
| $\omega = O(1)$, DAG, $\mathrm{in\text{-}deg}=O(1)$, $M$-unfoldable (Thm. 5) | $\mathrm{P}$ (§6 p. 809) | **$\mathrm{NP}$-complete** ($\omega=2, \mathrm{in\text{-}deg}=2$) | **$\mathrm{NP}$-complete** ($\omega \le 4, \mathrm{in\text{-}deg} \le 4$) |
| $\omega = O(1)$, DAG, $M$-unfoldable, prevail decomp. (Thm. 6) | $\mathrm{P}$ (analogous leaf-ext.*) | **$\mathrm{NP}$-complete** ($\|PR_v\|=1$ for all $v$) | **$\mathrm{NP}$-complete** ($\|PR_v\|=1$ for all $v$) |

*\*Domshlak and Nazarenko (§6, p. 809) explicitly state the black-leaf extension for Theorem 5 (and Theorem 4); the entries for Theorems 3 and 6 are analogous remarks and are not stated verbatim or proved here.*

Note that Theorem 1's hardness holds even though $b$ is symmetrically invertible (so the black causal graph is acyclic and invertible, the standard tractable class for *satisficing* RB planning) and every action is unary and unit-cost.

---

## Scope and Non-Claims

- This proof settles the exact open question in Section 6 (p. 809) of Domshlak and Nazarenko (*JAIR* **48**, 2013) under the fragment-extension reading (assuming $\mathrm{P} \neq \mathrm{NP}$): extending the general polynomial-time optimal MFDR/black-leaf-RB fragments (Theorems 3, 5, and 6) to causal graphs where even a single internal node keeps FDR semantics yields $\mathrm{NP}$-complete planning problems.
- It does **not** claim that every infinite causal-graph family containing an internal black node is $\mathrm{NP}$-hard; specialized restricted sub-families (for instance, narrow $\mathrm{tw}(CG_\Pi) = 1$ structures with a binary internal black node feeding only leaves) can remain in $\mathrm{P}$. It also does **not** settle whether optimal RB planning is in $\mathrm{P}$ or $\mathrm{NP}$-complete when $|V_B| = 1$ (or $|V_B| = 2$) and **all** variables are restricted to be binary ($|D(v)| = 2$), nor when $|V_B| = 1$ and $|D(b)| = 3$, nor for general $\mathrm{tw}(CG_\Pi) = 1$ trees/chains with constant-bounded domains (Theorem 1 uses $\mathrm{tw} = 2$ and $|D(b)| = 4$; Theorem 2 uses $\mathrm{tw} \le 4$ and $|V_B| = 3$).
- It relies on the classical theorem of Räihä and Ukkonen (*TCS* **16**(2), 1981) that binary Shortest Common Supersequence ($\mathrm{SCS}_2$) is $\mathrm{NP}$-complete; Lemma 1 (reducing $\mathrm{SCS}_2$ to $\mathrm{MSCS}_4^*$), Lemma 2, Theorem 1, and Theorem 2 are completely self-contained.
- It does **not** address the other open direction mentioned in Section 6 of the paper (directed graph-width measures such as DAG-width or Kelly-width for cyclic causal graphs), nor does it address satisficing (non-optimal) RB planning or approximation algorithms.
- `verify.py` verifies the morphism properties, Lemma 1 equivalence on small exhaustive binary word families, structural properties (DAG, internal black nodes, in-degree, explicit tree decompositions, $|PR_v| = 1$, $|D^\oplus(v)|$, symmetric invertibility, unary unit-cost), even-weight code distances, and exact optimal RB plan costs via full RB state-space BFS on small instances; the universal $\mathrm{NP}$-completeness results are established by the proofs above.
- Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
