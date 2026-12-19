# Directed Spaghetti Treewidth Is $\mathsf{W}[1]$-Hard

**Resolution of the Directed Spaghetti Treewidth FPT Conjecture** of Hans L. Bodlaender, Stefan Kratsch, Vincent J. C. Kreuzen, O-joung Kwon, and Seongmin Ok, *"Characterizing width two for variants of treewidth"*, `arXiv:1404.3155v2` (Sept. 28, 2014) / *Discrete Applied Mathematics* **216**:29–46 (2017), `doi:10.1016/j.dam.2015.01.015`, Section 7 (Conclusions).

---

## 1. Statements of Main Results and Scope

### Problem Definitions (`arXiv:1404.3155v2`, Section 2)

A **directed spaghetti tree decomposition** of an undirected graph $G = (V, E)$ is a triple $(T', \mathcal{B}, \vec{o})$ where:
1. $T'$ is an undirected tree with an arbitrary edge orientation $\vec{o}$ (not necessarily rooted), and $\mathcal{B} = \{B(p) \subseteq V : p \in V(T')\}$ is a family of bags such that $\bigcup_{p \in V(T')} B(p) = V$ and every edge $uv \in E$ satisfies $\{u, v\} \subseteq B(p)$ for some $p \in V(T')$;
2. for every vertex $v \in V$, the set of bags $T'(v) := \{p \in V(T') : v \in B(p)\}$ induces a **non-empty directed path** in $(T', \vec{o})$.

The **width** of $(T', \mathcal{B}, \vec{o})$ is $\max_{p \in V(T')} |B(p)| - 1$, and the **directed spaghetti treewidth** $\operatorname{dspghtw}(G)$ is the minimum width of all directed spaghetti tree decompositions of $G$ (equivalently, $\min\{\omega(H) - 1 : G \subseteq H,\; H \text{ is a DV graph}\}$).

In Section 7 of Bodlaender–Kratsch–Kreuzen–Kwon–Ok (`arXiv:1404.3155v2`, lines 2209–2215; *DAM* **216**:29–46, 2017), the authors state two open questions:
1. **Directed Spaghetti Treewidth Conjecture:** *"We conjecture that in a similar way [via Bodlaender–Kloks (1996) or Lagergren–Arnborg (1991)], it can be shown that directed spaghetti treewidth is fixed parameter tractable."*
2. **Strongly Chordal Treewidth Open Problem:** *"Whether strongly chordal treewidth is fixed parameter tractable, we leave as an open problem."*

We **disprove** the Directed Spaghetti Treewidth Conjecture (Theorem 1) and unconditionally refute any finite-state tree-automaton / Myhill–Nerode approach for every fixed $k \ge 7$ (Theorem 2).

> **Theorem 1 ($\mathsf{W}[1]$-Hardness of Directed Spaghetti Treewidth).**
> Deciding whether $\operatorname{dspghtw}(G) \le k$, parameterized by $k$, is **$\mathsf{W}[1]$-hard**. In particular, $\operatorname{dspghtw}(G) \le k$ is **not** fixed-parameter tractable (and admits no $f(k)\cdot n^{O(1)}$ algorithm) unless $\mathsf{FPT} = \mathsf{W}[1]$.

> **Theorem 2 (Unconditional Infinite Myhill–Nerode Index for $\operatorname{dspghtw} \le k$).**
> For every fixed integer $k \ge 7$, there exists an infinite family of $2$-boundaried graphs $\{G_k^{(m)}\}_{m \ge 1}$ (with boundary $\{u, v\}$) such that gluing a path $P_L$ of length $L$ between $u$ and $v$ satisfies
> $$\operatorname{dspghtw}\!\big(G_k^{(m)} \oplus_{\{u,v\}} P_L\big) \;\le\; k \quad \Longleftrightarrow \quad L \;\ge\; m.$$
> Consequently, for every $k \ge 7$, the graph class $\{G : \operatorname{dspghtw}(G) \le k\}$ has **infinite Myhill–Nerode index** on $2$-boundaried graphs, is not $\mathrm{MSO}_2$-definable, and admits no finite-state Bodlaender–Kloks or Lagergren–Arnborg bottom-up tree-automaton algorithm.

> **Scope Disclosure on Strongly Chordal Treewidth ($\operatorname{sctw} \le k$):**
> The parameterized complexity ($\mathsf{FPT}$ vs. $\mathsf{W}[1]$-hard) of $\operatorname{sctw}(G) \le k$ remains **open** and is not claimed here. In Section 6 we record a verified structural parallel showing that the spine-of-$K_4$'s family $G_{\mathrm{sc}}^{(m)} \oplus P_L$ at $k = 3$ already exhibits $L$-dependent separation ($L = m - 2$ feasible for $m = 3..7$ via exact Farber simple-vertex elimination, while $L \le m - 3$ is infeasible for $m = 4, 5, 6$), indicating that $\operatorname{sctw}$ also resists naive finite-state compression.

---

## 2. Core Structural Machinery: Forced-Reversal Spines and Monotone Run Coordinates

Let $K \ge 8$ be the maximum allowed bag size (corresponding to width $k = K - 1$). Fix positive integers $T \ge 1$ and, for each $t \in \{1, \dots, T\}$, four positive integers $x_t^{\mathrm{in}}, x_t^{\mathrm{out}}, y_t^{\mathrm{in}}, y_t^{\mathrm{out}} \ge 1$ and connector sizes $m_t \ge 1$ ($0 \le t \le T$).

### Definition 2.1 (Reversal-Forcing Spine $\mathcal{S}$)
Construct a graph $\mathcal{S}$ on pairwise disjoint vertex blocks
$$X_t^{\mathrm{in}}, X_t^{\mathrm{out}}, Y_t^{\mathrm{in}}, Y_t^{\mathrm{out}}, S_t^{\mathrm{priv}} \;\;(1 \le t \le T), \qquad D_t \;\;(0 \le t \le T)$$
with $X_t := X_t^{\mathrm{in}} \sqcup X_t^{\mathrm{out}}$, $Y_t := Y_t^{\mathrm{in}} \sqcup Y_t^{\mathrm{out}}$, and $B_t := X_t \sqcup Y_t$, by turning each of the following sets into a **clique**:
- **Reversal cliques:** $B_t = X_t \sqcup Y_t$ for $1 \le t \le T$.
- **Full anchor cliques:** $S_t := X_t^{\mathrm{in}} \sqcup Y_t^{\mathrm{in}} \sqcup S_t^{\mathrm{priv}}$ of exact size $|S_t| = K$, for $1 \le t \le T$.
- **End cliques:** $M_0 := X_1 \sqcup D_0$ of exact size $|M_0| = K$, and $M_T := Y_T \sqcup D_T$ of exact size $|M_T| = K$.
- **Connector cliques:** $M_t := Y_t \sqcup X_{t+1} \sqcup D_t$ of size $|M_t| = m_t$, for $1 \le t \le T - 1$.

Assume the **Spine Forcing Inequalities** hold for every $t$:
$$
\begin{aligned}
\text{(F1)} &\quad |X_t^{\mathrm{in}}|,\; |X_t^{\mathrm{out}}|,\; |Y_t^{\mathrm{in}}|,\; |Y_t^{\mathrm{out}}| \ge 1 && (1 \le t \le T), \\
\text{(F2)} &\quad |M_{t-1}| + |Y_t^{\mathrm{in}}| > K \quad\text{and}\quad |M_t| + |X_t^{\mathrm{in}}| > K && (1 \le t \le T), \\
\text{(F3)} &\quad |B_t| + |B_{t+1}| > K,\;\; |B_t| + |X_{t+1}| > K,\;\; |B_{t+1}| + |Y_t| > K && (1 \le t \le T - 1).
\end{aligned}
$$

### Lemma 2.2 (Forced Reversal Lemma)
*Let $G$ be any supergraph of $\mathcal{S}$ and let $(T', \mathcal{B}, \vec{o})$ be any directed spaghetti tree decomposition of $G$ of width at most $K - 1$ (every bag has size $\le K$). For every $t \in \{1, \dots, T\}$, pick bags $b_{S_t}, b_{M_{t-1}}, b_{M_t} \in V(T')$ containing the cliques $S_t, M_{t-1}, M_t$ respectively, and let $T'(B_t) := \{q \in V(T') : B_t \subseteq B(q)\}$. Then:*
1. *$T'(B_t)$ is a non-empty subtree of $T'$, and none of $b_{S_t}, b_{M_{t-1}}, b_{M_t}$ belongs to $T'(B_t)$.*
2. *$b_{S_t}, b_{M_{t-1}}, b_{M_t}$ lie in three pairwise distinct connected components of $T' - T'(B_t)$.*
3. *There exists a node $q^*_t \in T'(B_t)$ such that $b_{M_{t-1}}$ and $b_{M_t}$ lie in distinct connected components $L_t$ and $R_t$ of $T' - \{q^*_t\}$, and the two edges of $T'$ incident to $q^*_t$ leading into $L_t$ and $R_t$ are **both oriented into $q^*_t$ or both oriented out of $q^*_t$** under $\vec{o}$.*

*Proof.*
**(1)** By the Helly property of subtrees of a tree, every clique $C$ of $G$ has a non-empty connected set of bags $T'(C) = \bigcap_{v \in C} T'(v)$. Hence $T'(B_t)$ is a non-empty subtree and $b_{S_t}, b_{M_{t-1}}, b_{M_t}$ exist. Since $|S_t| = K$, we have $B(b_{S_t}) = S_t$, which is disjoint from $X_t^{\mathrm{out}} \cup Y_t^{\mathrm{out}} \neq \emptyset$ by (F1); thus $b_{S_t} \notin T'(B_t)$. By (F2), $M_{t-1} \cap Y_t^{\mathrm{in}} = \emptyset$ and $|M_{t-1}| + |Y_t^{\mathrm{in}}| > K$, so $Y_t^{\mathrm{in}} \not\subseteq B(b_{M_{t-1}})$ and hence $b_{M_{t-1}} \notin T'(B_t)$. Symmetrically, $|M_t| + |X_t^{\mathrm{in}}| > K$ implies $b_{M_t} \notin T'(B_t)$.

**(2)** We rule out each pair lying in the same component $C$ of $T' - T'(B_t)$:
- *Suppose $b_{M_{t-1}}, b_{S_t} \in C$.* Let $q_C \in T'(B_t)$ be the unique node of $T'(B_t)$ adjacent to $C$, and pick any $x \in X_t^{\mathrm{in}}$ (non-empty by (F1)). The three bags $q_C, b_{M_{t-1}}, b_{S_t}$ all contain $x$. Since $T'(x)$ is a path in the tree $T'$, one of $\{q_C, b_{M_{t-1}}, b_{S_t}\}$ must lie on the unique path between the other two:
  - $q_C$ cannot lie between $b_{M_{t-1}}$ and $b_{S_t}$, because $b_{M_{t-1}}, b_{S_t}$ lie in the same connected component $C$ of $T' - T'(B_t)$ while $q_C \in T'(B_t)$.
  - $b_{S_t}$ cannot lie between $q_C$ and $b_{M_{t-1}}$: otherwise every $v \in X_t^{\mathrm{out}} \subseteq B(q_C) \cap B(b_{M_{t-1}})$ would lie in $B(b_{S_t}) = S_t$, contradicting $X_t^{\mathrm{out}} \neq \emptyset$ and $X_t^{\mathrm{out}} \cap S_t = \emptyset$.
  - $b_{M_{t-1}}$ cannot lie between $q_C$ and $b_{S_t}$: otherwise $Y_t^{\mathrm{in}} \subseteq B(q_C) \cap B(b_{S_t})$ would lie in $B(b_{M_{t-1}})$, forcing $|B(b_{M_{t-1}})| \ge |M_{t-1}| + |Y_t^{\mathrm{in}}| > K$ by (F2), a contradiction.
  Thus no such component $C$ exists.
- *Suppose $b_{M_t}, b_{S_t} \in C$.* Identical by symmetry, using $y \in Y_t^{\mathrm{in}}$, $Y_t^{\mathrm{out}} \cap S_t = \emptyset$, and $|M_t| + |X_t^{\mathrm{in}}| > K$.
- *Suppose $b_{M_{t-1}}, b_{M_t} \in C$.* Let $z \in C$ be the unique median node of $\{q_C, b_{M_{t-1}}, b_{M_t}\}$ in the tree $T'$. Because $z$ lies on the path from $q_C$ to $b_{M_{t-1}}$, we have $X_t \subseteq B(q_C) \cap B(b_{M_{t-1}}) \subseteq B(z)$; because $z$ lies on the path from $q_C$ to $b_{M_t}$, we have $Y_t \subseteq B(q_C) \cap B(b_{M_t}) \subseteq B(z)$. Hence $B_t = X_t \sqcup Y_t \subseteq B(z)$, contradicting $z \in C \subseteq V(T') \setminus T'(B_t)$.

**(3)** For each $a \in \{1, 2, 3\}$ corresponding to $b_{M_{t-1}}, b_{M_t}, b_{S_t}$, let $q_a \in T'(B_t)$ be the unique node of $T'(B_t)$ closest to that bag, and let $q^*_t \in T'(B_t)$ be the unique median of $(q_1, q_2, q_3)$ in the tree $T'(B_t)$. We claim $q^*_t \neq q_1$ whenever $q_1 \neq q_2$. Indeed, if $q_1 \neq q_2$ and $q^*_t = q_1$, then $q_1$ lies on the path between $q_3$ and $q_2$ inside $T'(B_t)$; pick any $x \in X_t^{\mathrm{in}}$. Then $T'(x)$ contains $b_{M_{t-1}}$ (in a component of $T' - T'(B_t)$ attached to $q_1$), $b_{S_t}$ (in a distinct component attached to $q_3$, or to $q_1$ if $q_3 = q_1$), and $q_2 \in T'(B_t) \setminus \{q_1\}$ (since $x \in B_t \subseteq B(q_2)$). These three targets leave $q_1$ along three distinct incident edges of $T'$, forcing $\deg_{T'(x)}(q_1) \ge 3$, contradicting that $T'(x)$ is a path. Symmetrically, $q^*_t \neq q_2$ whenever $q_1 \neq q_2$.

Therefore either $q_1 = q_2 = q^*_t$ or $q^*_t$ lies strictly between $q_1$ and $q_2$ in $T'(B_t)$. In both cases, by (2), $b_{M_{t-1}}$, $b_{M_t}$, and $b_{S_t}$ lie in **three distinct** connected components $L_t, R_t, C_t$ of $T' - \{q^*_t\}$, reached from $q^*_t$ via three distinct incident edges $e_L, e_R, e_S$ of $T'$. Pick any $x \in X_t^{\mathrm{in}}$ and $y \in Y_t^{\mathrm{in}}$:
- Since $x \in B(b_{M_{t-1}}) \cap B(b_{S_t})$, the directed path $T'(x)$ traverses both $e_L$ and $e_S$ at $q^*_t$; hence one of $\{e_L, e_S\}$ is oriented into $q^*_t$ and the other out of $q^*_t$.
- Since $y \in B(b_{M_t}) \cap B(b_{S_t})$, the directed path $T'(y)$ traverses both $e_R$ and $e_S$ at $q^*_t$; hence one of $\{e_R, e_S\}$ is oriented into $q^*_t$ and the other out of $q^*_t$.

Combining the two conditions, $e_L$ and $e_R$ are both oriented into $q^*_t$ (if $e_S$ leaves $q^*_t$) or both oriented out of $q^*_t$ (if $e_S$ enters $q^*_t$). $\blacksquare$

---

### Lemma 2.3 (Strict Linear Ordering of Reversal Nodes)
*Under the hypotheses of Lemma 2.2, the components $L_t, R_t$ of $T' - \{q^*_t\}$ ($1 \le t \le T$) satisfy the strict nested inclusions*
$$b_{M_0} \in L_1 \subsetneq L_2 \subsetneq \dots \subsetneq L_T, \qquad b_{M_T} \in R_T \subsetneq R_{T-1} \subsetneq \dots \subsetneq R_1,$$
*and for every $t \in \{1, \dots, T - 1\}$, writing $S^*_t := V(T') \setminus (L_t \cup \{q^*_t\} \cup R_t)$, we have $L_t \cup \{q^*_t\} \cup S^*_t \subseteq L_{t+1}$ and $R_{t+1} \cup \{q^*_{t+1}\} \cup S^*_{t+1} \subseteq R_t$.*

*Proof.*
Fix $t \in \{1, \dots, T - 1\}$. By (F3), $|B_t| + |B_{t+1}| > K$, so $T'(B_t) \cap T'(B_{t+1}) = \emptyset$. Thus $T'(B_{t+1})$ is a connected subtree of $T' - T'(B_t)$. Suppose $T'(B_{t+1})$ did not lie in the component of $T' - T'(B_t)$ containing $b_{M_t}$; then the unique path in $T'$ between $T'(B_{t+1})$ and $b_{M_t}$ would contain some bag $z \in T'(B_t)$. Since $X_{t+1} \subseteq B_{t+1} \cap M_t$, connectivity of $T'(v)$ for $v \in X_{t+1}$ forces $X_{t+1} \subseteq B(z)$, so $|B(z)| \ge |B_t| + |X_{t+1}| > K$ by (F3), a contradiction. Hence $T'(B_{t+1})$ lies inside the $b_{M_t}$-component of $T' - T'(B_t)$, which is contained in the $b_{M_t}$-component $R_t$ of $T' - \{q^*_t\}$ (as $q^*_t \in T'(B_t)$). In particular, $q^*_{t+1} \in R_t$.

Symmetrically, using $|B_{t+1}| + |Y_t| > K$ from (F3), we obtain $q^*_t \in L_{t+1}$. Now $L_t \cup \{q^*_t\} \cup S^*_t = V(T') \setminus R_t$ is a connected subset of $T'$ that contains $q^*_t \in L_{t+1}$ and avoids $q^*_{t+1} \in R_t$; therefore $L_t \cup \{q^*_t\} \cup S^*_t \subseteq L_{t+1}$, and in particular $L_t \subsetneq L_{t+1}$ (as $q^*_t \in L_{t+1} \setminus L_t$). Symmetrically, $R_{t+1} \cup \{q^*_{t+1}\} \cup S^*_{t+1} = V(T') \setminus L_{t+1}$ is connected, contains $q^*_{t+1} \in R_t$, and avoids $q^*_t \in L_{t+1}$, so $R_{t+1} \cup \{q^*_{t+1}\} \cup S^*_{t+1} \subseteq R_t$. $\blacksquare$

---

### Lemma 2.4 (Run Coordinate, 1-Lipschitz Property, and Bulge Pinning)
*Under the hypotheses of Lemma 2.2, define for every vertex $w \in V(G)$ the integer **run coordinate***
$$\tau(w) \;:=\; \big|\{t \in \{1, \dots, T\} : T'(w) \cap L_t = \emptyset\}\big| \;\in\; \{0, 1, \dots, T\}.$$
*Then:*
1. *(No reversal crossing):* For every $w \in V(G)$ and every $t \in \{1, \dots, T\}$, $T'(w)$ cannot intersect both $L_t$ and $R_t$. Consequently,
   $$T'(w) \cap L_{\tau(w)} = \emptyset \;\;(\text{if } \tau(w) \ge 1) \qquad\text{and}\qquad T'(w) \cap R_{\tau(w) + 1} = \emptyset \;\;(\text{if } \tau(w) \le T - 1).$$
2. *(Endpoints):* Every $w \in M_0$ satisfies $\tau(w) = 0$, and every $w \in M_T$ satisfies $\tau(w) = T$.
3. *(1-Lipschitz):* Every edge $w_1 w_2 \in E(G)$ satisfies $|\tau(w_1) - \tau(w_2)| \le 1$.
4. *(Strict Pinning Lemma):* If $w_1, u, w_2 \in V(G)$ satisfy $w_1 u, u w_2 \in E(G)$ and $\tau(w_1) = t^* - 1$, $\tau(u) = t^*$, $\tau(w_2) = t^* + 1$ for some $t^* \in \{1, \dots, T - 1\}$, then
   $$u \in B(q^*_{t^*}) \qquad \text{and} \qquad u \in B(q^*_{t^* + 1}).$$

*Proof.*
**(1)** If $T'(w)$ intersected both $L_t$ and $R_t$, then the unique path in $T'(w)$ from $L_t$ to $R_t$ would pass through $q^*_t$ using both edges $e_L$ and $e_R$. By Lemma 2.2(3), $e_L$ and $e_R$ are both oriented into $q^*_t$ or both out of $q^*_t$, contradicting that $T'(w)$ is a directed path. Since $L_1 \subsetneq \dots \subsetneq L_T$, the set $\{t : T'(w) \cap L_t = \emptyset\}$ is the exact prefix $\{1, \dots, \tau(w)\}$. Thus $T'(w) \cap L_{\tau(w)} = \emptyset$ (if $\tau(w) \ge 1$), and $T'(w) \cap L_{\tau(w)+1} \neq \emptyset$ (if $\tau(w) \le T - 1$), which forces $T'(w) \cap R_{\tau(w)+1} = \emptyset$.

**(2)** If $w \in M_0$, then $b_{M_0} \in T'(w) \cap L_1$, so $T'(w) \cap L_1 \neq \emptyset$ and $\tau(w) = 0$. If $w \in M_T$, then $b_{M_T} \in T'(w) \cap R_T$, so by (1), $T'(w) \cap L_T = \emptyset$, giving $\tau(w) = T$.

**(3)** Suppose for contradiction $\tau(w_2) \ge \tau(w_1) + 2$, and set $t := \tau(w_1) + 1 \le \tau(w_2) - 1$. By (1), $T'(w_1) \cap R_t = \emptyset$, so $T'(w_1) \subseteq V(T') \setminus R_t = L_t \cup \{q^*_t\} \cup S^*_t$. By Lemma 2.3, $L_t \cup \{q^*_t\} \cup S^*_t \subseteq L_{t+1} \subseteq L_{\tau(w_2)}$. On the other hand, by (1), $T'(w_2) \cap L_{\tau(w_2)} = \emptyset$. Thus $T'(w_1) \cap T'(w_2) = \emptyset$, contradicting $w_1 w_2 \in E(G)$.

**(4)** Since $w_1 u \in E(G)$, pick a bag $z_1 \in T'(w_1) \cap T'(u)$. By (1), $T'(w_1) \cap R_{t^*} = \emptyset$, so $z_1 \in L_{t^*} \cup \{q^*_{t^*}\} \cup S^*_{t^*}$, and $T'(u) \cap L_{t^*} = \emptyset$, so $z_1 \in \{q^*_{t^*}\} \cup S^*_{t^*}$. Similarly, since $u w_2 \in E(G)$, pick $z_2 \in T'(u) \cap T'(w_2)$. By (1), $T'(w_2) \cap L_{t^* + 1} = \emptyset$, so $z_2 \in \{q^*_{t^* + 1}\} \cup S^*_{t^* + 1} \cup R_{t^* + 1} \subseteq R_{t^*}$ (by Lemma 2.3).
- In the tree $T'$, the single node $q^*_{t^*}$ separates $\{q^*_{t^*}\} \cup S^*_{t^*}$ from $R_{t^*}$; since $T'(u)$ is connected and contains both $z_1 \in \{q^*_{t^*}\} \cup S^*_{t^*}$ and $z_2 \in R_{t^*}$, we must have $q^*_{t^*} \in T'(u)$, i.e. $u \in B(q^*_{t^*})$.
- Likewise, $z_1 \in \{q^*_{t^*}\} \cup S^*_{t^*} \subseteq L_{t^* + 1}$ (by Lemma 2.3) and $z_2 \in \{q^*_{t^* + 1}\} \cup S^*_{t^* + 1} \cup R_{t^* + 1}$; since $q^*_{t^* + 1}$ separates $L_{t^* + 1}$ from $\{q^*_{t^* + 1}\} \cup S^*_{t^* + 1} \cup R_{t^* + 1}$, we must have $q^*_{t^* + 1} \in T'(u)$, i.e. $u \in B(q^*_{t^* + 1})$. $\blacksquare$

---

## 3. Proof of Theorem 1 ($\mathsf{W}[1]$-Hardness of Directed Spaghetti Treewidth)

We give a polynomial-time parameterized reduction from **`Multicolored Clique`**, which is $\mathsf{W}[1]$-hard parameterized by the number of color classes $r$ (Fellows, Hermelin, Rosamond, & Vialette, *Theor. Comput. Sci.* **410**(1):53–61, 2009; Pietrzak, *J. Comput. Syst. Sci.* **67**(4):757–771, 2003).

Let $(G_0, r)$ be an instance of `Multicolored Clique`, with color classes $V_0, V_1, \dots, V_{r-1}$ each of size $N \ge 2$ ($r \ge 2$), where vertices of $V_i$ are indexed $\{(i, 0), (i, 1), \dots, (i, N - 1)\}$ and all edges of $G_0$ lie between distinct color classes. Let $\mathcal{N} := \{(i, j, u, v) : 0 \le i < j \le r - 1,\; u, v \in \{0, \dots, N - 1\},\; \{(i, u), (j, v)\} \notin E(G_0)\}$ be the list of **non-edges** of $G_0$. If $\mathcal{N} = \emptyset$, then $(G_0, r)$ is trivially a YES-instance and we output $(K_1, 1)$. Otherwise $|\mathcal{N}| \ge 1$.

### 3.1 Construction of $(G, k)$

Set the target max bag size and width parameters:
$$K := 43r, \qquad k := K - 1 = 43r - 1, \qquad b_{\mathrm{bulge}} := 3r.$$
Set the repetition count (for the Pigeonhole step) and layout parameters:
$$C_{\mathrm{rep}} := r(2N - 1) + 1, \qquad W := 8N, \qquad \mathrm{margin} := 4N.$$
List the $C_{\mathrm{rep}} \cdot |\mathcal{N}|$ pairs $(c, (i, j, u, v))$ for $c \in \{0, \dots, C_{\mathrm{rep}} - 1\}$ and $(i, j, u, v) \in \mathcal{N}$ in order (grouped by copy $c$), and assign the $q$-th entry ($q = 0, 1, \dots, C_{\mathrm{rep}}|\mathcal{N}| - 1$) the **bump reversal index**
$$P_q \;:=\; \mathrm{margin} + q \cdot W \;=\; 4N + 8N q.$$
Let $\mathcal{P}_{\mathrm{bump}} := \{P_q : 0 \le q < C_{\mathrm{rep}}|\mathcal{N}|\}$, and let the spine length $T$ be the smallest **odd** integer with $T \ge 4N + C_{\mathrm{rep}}|\mathcal{N}| \cdot 8N$. Notice that consecutive bump indices are spaced $8N \ge 16$ apart, and every bump index satisfies $4N \le P_q \le T - 4N$.

**1. Spine $\mathcal{S}$.** Build a reversal-forcing spine $\mathcal{S}$ of length $T$ (Definition 2.1) with max bag size $K = 43r$ and block sizes:
- For **normal** reversal $t \in \{1, \dots, T\} \setminus \mathcal{P}_{\mathrm{bump}}$:
  $$|X_t^{\mathrm{in}}| = |Y_t^{\mathrm{in}}| = 8r, \qquad |X_t^{\mathrm{out}}| = |Y_t^{\mathrm{out}}| = 9r \quad \Longrightarrow \quad |X_t| = |Y_t| = 17r,\;\; |B_t| = 34r.$$
- For **bump** reversal $P \in \mathcal{P}_{\mathrm{bump}}$:
  $$|X_P^{\mathrm{in}}| = |Y_P^{\mathrm{in}}| = 9r, \qquad |X_P^{\mathrm{out}}| = |Y_P^{\mathrm{out}}| = 10r \quad \Longrightarrow \quad |X_P| = |Y_P| = 19r,\;\; |B_P| = 38r.$$
- For every $t \in \{1, \dots, T\}$: $|S_t| = K = 43r$ (so $|S_t^{\mathrm{priv}}| = 43r - 2|X_t^{\mathrm{in}}| \in \{27r, 25r\}$).
- For every connector $t \in \{1, \dots, T - 1\}$: since consecutive bumps are at distance $8N \ge 16$, at most one of $\{t, t+1\}$ lies in $\mathcal{P}_{\mathrm{bump}}$, so $|Y_t| + |X_{t+1}| \in \{34r, 36r\} \le 36r$; pad $D_t$ to exact size $|M_t| = 36r$.
- End cliques: $|M_0| = |M_T| = 43r$, where $M_0 = X_1 \sqcup D_0$ and $M_T = Y_T \sqcup D_T$ (containing the $r$ ruler endpoints below).

**Verification of Spine Forcing Inequalities (F1)–(F3):**
- (F1): all four halves have size $\ge 8r \ge 1$.
- (F2): for $t \in \{2, \dots, T\}$, $|M_{t-1}| + |Y_t^{\mathrm{in}}| \ge 36r + 8r = 44r > 43r = K$; for $t = 1$, $|M_0| + |Y_1^{\mathrm{in}}| = 51r > K$. Symmetrically $|M_t| + |X_t^{\mathrm{in}}| \ge 44r > K$ for all $t \in \{1, \dots, T\}$.
- (F3): $|B_t| + |B_{t+1}| \ge 68r > K$, $|B_t| + |X_{t+1}| \ge 34r + 17r = 51r > K$, and $|B_{t+1}| + |Y_t| \ge 51r > K$.

**2. Sliding Rulers $Q_0, Q_1, \dots, Q_{r-1}$.** Set the ruler length $L := T + 2N - 1$. For each color $i \in \{0, \dots, r - 1\}$, create $L + 1$ vertex groups $U_0^{(i)}, U_1^{(i)}, \dots, U_L^{(i)}$:
- For each bump index $P = P(c, i_0, j_0, u, v) \in \mathcal{P}_{\mathrm{bump}}$:
  - if $i = i_0$, mark index $a = P + 2u$ as a **bulge** on ruler $Q_i$;
  - if $i = j_0$, mark index $a = P + 2v$ as a **bulge** on ruler $Q_i$.
  *(Because consecutive $P$'s are spaced $8N$ apart and $0 \le 2u, 2v \le 2N - 2 < 2N$, all bulge indices on $Q_i$ are pairwise at distance at least $6N \ge 12$, and satisfy $4N \le a \le T - 2N$, hence strictly outside the margins $[0, 2N]$ and $[T, L]$.)*
- If index $a$ is a bulge on $Q_i$, let $U_a^{(i)}$ be an independent set of $b_{\mathrm{bulge}} = 3r$ fresh vertices; otherwise let $U_a^{(i)} = \{q_a^{(i)}\}$ be a single vertex.
- Identify $q_0^{(i)} \in D_0 \subseteq M_0$ and $q_L^{(i)} \in D_T \subseteq M_T$ (distinct vertices across $i = 0, \dots, r - 1$; note $|D_0| = |D_T| = 43r - 17r = 26r \ge r$).
- For every $a \in \{0, \dots, L - 1\}$, add all edges between $U_a^{(i)}$ and $U_{a+1}^{(i)}$ (complete bipartite $K_{|U_a^{(i)}|, |U_{a+1}^{(i)}|}$; since no two adjacent indices are both bulges, this is a single edge or a star $K_{1, 3r}$).

**Size & Parameter Bound:** $T = O(r^3 N^4)$, $|V(G)| = O(r^4 N^4) = \operatorname{poly}(|V(G_0)|)$, and $k = 43r - 1$ depends linearly on $r$ alone. Hence $(G_0, r) \mapsto (G, k)$ is a polynomial-time parameterized reduction.

---

### 3.2 Completeness ($\Rightarrow$)

Suppose $(v_0, v_1, \dots, v_{r-1}) \in \{0, \dots, N - 1\}^r$ is an $r$-multicolored clique in $G_0$, so $\{(i, v_i), (j, v_j)\} \in E(G_0)$ for all $0 \le i < j \le r - 1$. Set the shift $x_i := 2 v_i \in \{0, 2, \dots, 2N - 2\}$ for each $i \in \{0, \dots, r - 1\}$.

Construct $(T', \mathcal{B}, \vec{o})$ as follows:
- **Tree $T'$:** Start with the path of $2T + 4N + 1$ spine bags
  $$b_{M_0} - b_{\mathrm{L}, 1} - \dots - b_{\mathrm{L}, 2N} - b_{B_1} - b_{M_1} - b_{B_2} - \dots - b_{B_T} - b_{\mathrm{R}, 1} - \dots - b_{\mathrm{R}, 2N} - b_{M_T},$$
  and for each $t \in \{1, \dots, T\}$ attach a leaf bag $b_{S_t}$ adjacent only to $b_{B_t}$.
- **Orientation $\vec{o}$:**
  - Left padding: $b_{M_0} \to b_{\mathrm{L}, 1} \to \dots \to b_{\mathrm{L}, 2N} \to b_{B_1}$.
  - Main spine and leaves: for every **odd** $t \in \{1, \dots, T\}$, orient $b_{M_{t-1}} \to b_{B_t}$ (for $t \ge 3$), $b_{M_t} \to b_{B_t}$ (for $t < T$), and $b_{B_t} \to b_{S_t}$; for every **even** $t \in \{1, \dots, T\}$, orient $b_{B_t} \to b_{M_{t-1}}$, $b_{B_t} \to b_{M_t}$ (for $t < T$), and $b_{S_t} \to b_{B_t}$.
  - Right padding (since $T$ is **odd**): $b_{M_T} \to b_{\mathrm{R}, 2N} \to \dots \to b_{\mathrm{R}, 1} \to b_{B_T}$.
- **Spine vertices:** Place $M_0$ in $b_{M_0}$, $X_1$ in every $b_{\mathrm{L}, s}$ ($1 \le s \le 2N$), $B_t$ in $b_{B_t}$, $S_t$ in $b_{S_t}$, $M_t$ in $b_{M_t}$ ($1 \le t \le T - 1$), $Y_T$ in every $b_{\mathrm{R}, s}$ ($1 \le s \le 2N$), and $M_T$ in $b_{M_T}$. Every spine vertex visibly induces a non-empty directed path in $(T', \vec{o})$: for example, $X_1^{\mathrm{in}}$ traces $b_{M_0} \to b_{\mathrm{L}, 1} \to \dots \to b_{\mathrm{L}, 2N} \to b_{B_1} \to b_{S_1}$; for odd $t \ge 3$, $X_t^{\mathrm{in}}$ traces $b_{M_{t-1}} \to b_{B_t} \to b_{S_t}$ and $Y_t^{\mathrm{in}}$ traces $b_{M_t} \to b_{B_t} \to b_{S_t}$; for even $t$, $X_t^{\mathrm{in}}$ traces $b_{S_t} \to b_{B_t} \to b_{M_{t-1}}$ and $Y_t^{\mathrm{in}}$ traces $b_{S_t} \to b_{B_t} \to b_{M_t}$; and $Y_T^{\mathrm{in}}$ traces $b_{M_T} \to b_{\mathrm{R}, 2N} \to \dots \to b_{\mathrm{R}, 1} \to b_{B_T} \to b_{S_T}$.
- **Ruler vertices for each $i \in \{0, \dots, r - 1\}$:**
  - *Left padding ($0 \le a \le x_i$):* No index $a \le x_i < 2N$ is a bulge. If $x_i = 0$, place $q_0^{(i)}$ in $b_{M_0}, b_{\mathrm{L}, 1}, \dots, b_{\mathrm{L}, 2N}, b_{B_1}$. If $x_i \ge 1$, place $q_0^{(i)}$ in $\{b_{M_0}, b_{\mathrm{L}, 1}\}$, each $q_a^{(i)}$ ($1 \le a \le x_i - 1$) in $\{b_{\mathrm{L}, a}, b_{\mathrm{L}, a+1}\}$, and $q_{x_i}^{(i)}$ in $\{b_{\mathrm{L}, x_i}, \dots, b_{\mathrm{L}, 2N}, b_{B_1}\}$.
  - *Main spine ($x_i + 1 \le a \le x_i + T - 1$):* For each $t \in \{1, \dots, T - 1\}$, place every vertex of $U_{t + x_i}^{(i)}$ into the three bags $\{b_{B_t}, b_{M_t}, b_{B_{t+1}}\}$. Note that under $\vec{o}$, these three bags always form a directed path of length $2$ ($b_{B_{t+1}} \to b_{M_t} \to b_{B_t}$ for odd $t$, and $b_{B_t} \to b_{M_t} \to b_{B_{t+1}}$ for even $t$).
  - *Right padding ($x_i + T \le a \le L$):* Set $\mathrm{rem}_i := L - (T + x_i) = (2N - 1) - x_i \in \{1, \dots, 2N - 1\}$ and $s_0 := 2N - \mathrm{rem}_i + 1 \in \{2, \dots, 2N\}$. Place $q_{T + x_i}^{(i)}$ in $\{b_{B_T}, b_{\mathrm{R}, 1}, \dots, b_{\mathrm{R}, s_0}\}$, each $q_{T + x_i + h}^{(i)}$ ($1 \le h \le \mathrm{rem}_i - 1$) in $\{b_{\mathrm{R}, s_0 + h - 1}, b_{\mathrm{R}, s_0 + h}\}$, and $q_L^{(i)}$ in $\{b_{\mathrm{R}, 2N}, b_{M_T}\}$.

**Edge coverage and directed paths:** Every ruler vertex induces a non-empty directed path in $(T', \vec{o})$, and every edge between $U_a^{(i)}$ and $U_{a+1}^{(i)}$ is covered in $b_{\mathrm{L}, a+1}$ (left padding), $b_{B_{a + 1 - x_i}}$ (main spine), or $b_{\mathrm{R}, s_0 + h}$ (right padding).

**Exact bag-size verification:**
For any bulge $U_a^{(i)}$ ($a = P + 2u$ belonging to $P = P(c, i_0, j_0, u, v)$), $U_a^{(i)}$ is placed in $\{b_{B_t}, b_{M_t}, b_{B_{t+1}}\}$ where $t = a - x_i = P + 2u - 2v_i \in [P - 2N + 2,\; P + 2N - 2]$. Since consecutive bumps are spaced $8N$ apart, the windows $[P - 2N, P + 2N]$ are pairwise disjoint across all $P \in \mathcal{P}_{\mathrm{bump}}$, and inside $[P - 2N, P + 2N]$ **only** rulers $Q_{i_0}$ and $Q_{j_0}$ can ever place a bulge. Moreover, at the bump bag $b_{B_P}$ itself:
- Ruler $Q_{i_0}$ places its bulge $U_{P + 2u}^{(i_0)}$ into $b_{B_P}$ iff $P \in \{P + 2u - 2v_{i_0},\; P + 2u - 2v_{i_0} + 1\}$, which (since $2u - 2v_{i_0}$ is even) holds iff $v_{i_0} = u$.
- Symmetrically, ruler $Q_{j_0}$ places its bulge $U_{P + 2v}^{(j_0)}$ into $b_{B_P}$ iff $v_{j_0} = v$.
- Because $\{(i_0, v_{i_0}), (j_0, v_{j_0})\} \in E(G_0)$ while $(i_0, j_0, u, v) \in \mathcal{N}$ is a non-edge, $(v_{i_0}, v_{j_0}) \neq (u, v)$, so **at most one** bulge enters $b_{B_P}$!

Therefore every bag size is bounded by $K = 43r$:
- Full cliques $b_{S_t}, b_{M_0}, b_{M_T}$: exact size $43r = K$.
- Padding bags $b_{\mathrm{L}, s}, b_{\mathrm{R}, s}$: at most $17r + 2r = 19r \le K$.
- Normal reversal bag $b_{B_t}$ ($t \notin \mathcal{P}_{\mathrm{bump}}$): $|B_t| = 34r$; at most $2$ rulers contribute a bulge plus its adjacent singleton ($3r + 1$ each), and the remaining $r - 2$ rulers contribute $2$ vertices each, giving $\le 34r + 2(3r + 1) + 2(r - 2) = 42r - 2 \le K$.
- Bump reversal bag $b_{B_P}$ ($P \in \mathcal{P}_{\mathrm{bump}}$): $|B_P| = 38r$; at most $1$ ruler contributes a bulge plus its adjacent singleton ($3r + 1$), and the remaining $r - 1$ rulers contribute $2$ vertices each, giving $\le 38r + (3r + 1) + 2(r - 1) = 43r - 1 \le K$.
- Connector bag $b_{M_t}$ ($1 \le t \le T - 1$): $|M_t| = 36r$; at most $2$ rulers contribute a bulge ($3r$ each), and the remaining $r - 2$ rulers contribute $1$ vertex each, giving $\le 36r + 2(3r) + (r - 2) = 43r - 2 \le K$.

Hence $\operatorname{dspghtw}(G) \le 43r - 1 = k$.

---

### 3.3 Soundness ($\Leftarrow$)

Suppose $G$ admits a directed spaghetti tree decomposition $(T', \mathcal{B}, \vec{o})$ of width at most $k = 43r - 1$ (every bag has size at most $K = 43r$). Since $\mathcal{S} \subseteq G$ satisfies (F1)–(F3), Lemmas 2.2, 2.3, and 2.4 apply, yielding forced reversal nodes $q^*_1, \dots, q^*_T$ (with $B_t \subseteq B(q^*_t)$) and the run coordinate $\tau : V(G) \to \{0, 1, \dots, T\}$.

For each ruler $i \in \{0, \dots, r - 1\}$, let $A_i \subseteq \{0, 1, \dots, L\}$ be the set of **non-bulge** indices on $Q_i$, and for each $a \in A_i$ define the **deficit**
$$s_i(a) \;:=\; a - \tau(q_a^{(i)}).$$
By Lemma 2.4(2)–(3):
1. $0, L \in A_i$ with $s_i(0) = 0 - 0 = 0$ and $s_i(L) = L - T = 2N - 1$.
2. For any consecutive pair $a, a' \in A_i$ ($a < a'$):
   - if $a' = a + 1$, edge $q_a^{(i)} q_{a+1}^{(i)}$ gives $\tau(q_{a+1}^{(i)}) - \tau(q_a^{(i)}) \le 1$, so $s_i(a + 1) \ge s_i(a)$;
   - if $a' = a + 2$ (so $a + 1$ is a bulge $U_{a+1}^{(i)}$), picking any $u \in U_{a+1}^{(i)}$, edges $q_a^{(i)} u$ and $u q_{a+2}^{(i)}$ give $\tau(q_{a+2}^{(i)}) - \tau(q_a^{(i)}) \le 2$, so $s_i(a + 2) \ge s_i(a)$.

Hence, for every $i \in \{0, \dots, r - 1\}$, $s_i : A_i \to \{0, 1, \dots, 2N - 1\}$ is **monotone non-decreasing** from $0$ to $2N - 1$.

For each repetition copy $c \in \{0, \dots, C_{\mathrm{rep}} - 1\}$, let $P_c^{\min}$ and $P_c^{\max}$ be the smallest and largest bump indices in copy $c$, and define the index interval
$$J_c \;:=\; [P_c^{\min} - 1,\; P_c^{\max} + 2N - 1].$$
Because consecutive bump indices across adjacent copies are spaced $W = 8N$ apart, we have $P_c^{\max} + 2N - 1 < P_{c+1}^{\min} - 1$, so the intervals $J_0, J_1, \dots, J_{C_{\mathrm{rep}} - 1}$ are pairwise disjoint and ordered strictly from left to right. Furthermore, for every bulge index $a = P + 2u$ inside copy $c$, both adjacent non-bulge indices $a - 1$ and $a + 1$ lie inside $J_c$ (as $P - 1 \ge P_c^{\min} - 1$ and $P + 2u + 1 \le P_c^{\max} + 2N - 1$).

Across all $r$ rulers combined, the total increase of $\sum_{i=0}^{r-1} s_i$ from $a = 0$ to $a = L$ is exactly $r(2N - 1)$. Since there are $C_{\mathrm{rep}} = r(2N - 1) + 1$ disjoint copy intervals $J_0, \dots, J_{C_{\mathrm{rep}} - 1}$, by the **Pigeonhole Principle** there exists a copy $c^* \in \{0, \dots, C_{\mathrm{rep}} - 1\}$ in which **every** ruler $i \in \{0, \dots, r - 1\}$ has constant deficit $s_i(a) = x_i \in \{0, 1, \dots, 2N - 1\}$ for all $a \in A_i \cap J_{c^*}$.

Define the color-$i$ vertex selection
$$v_i \;:=\; \lfloor x_i / 2 \rfloor \;\in\; \{0, 1, \dots, N - 1\} \qquad (0 \le i \le r - 1).$$
We claim that $\{(0, v_0), (1, v_1), \dots, (r - 1, v_{r-1})\}$ is a clique in $G_0$. Suppose for contradiction that $(i, j, v_i, v_j) \in \mathcal{N}$ is a non-edge for some $0 \le i < j \le r - 1$, and let $P := P(c^*, i, j, v_i, v_j) \in \mathcal{P}_{\mathrm{bump}}$ be its bump reversal index in copy $c^*$.
- On ruler $Q_i$, index $a_i := P + 2 v_i$ is a bulge $U_{a_i}^{(i)}$ of size $3r$, and both $a_i - 1, a_i + 1 \in A_i \cap J_{c^*}$ have constant deficit $x_i$. Setting $t_i^* := a_i - x_i = P + 2 v_i - x_i$, we have $\tau(q_{a_i - 1}^{(i)}) = t_i^* - 1$ and $\tau(q_{a_i + 1}^{(i)}) = t_i^* + 1$. By Lemma 2.4(3), every $w \in U_{a_i}^{(i)}$ satisfies $\tau(w) = t_i^*$, and therefore by Lemma 2.4(4), every $w \in U_{a_i}^{(i)}$ satisfies
  $$w \in B(q^*_{t_i^*}) \qquad \text{and} \qquad w \in B(q^*_{t_i^* + 1}).$$
  Since $v_i = \lfloor x_i / 2 \rfloor$, we have $x_i \in \{2v_i, 2v_i + 1\}$, so $t_i^* = P + 2v_i - x_i \in \{P - 1, P\}$ and hence $P \in \{t_i^*, t_i^* + 1\}$. Thus **$U_{a_i}^{(i)} \subseteq B(q^*_P)$**.
- Symmetrically, on ruler $Q_j$, bulge $U_{a_j}^{(j)}$ ($a_j := P + 2 v_j$, size $3r$) satisfies **$U_{a_j}^{(j)} \subseteq B(q^*_P)$**.
- By Lemma 2.2, $q^*_P \in T'(B_P)$ satisfies **$B_P \subseteq B(q^*_P)$** (with $|B_P| = 38r$).

Since $B_P$, $U_{a_i}^{(i)}$, and $U_{a_j}^{(j)}$ are pairwise disjoint vertex sets,
$$|B(q^*_P)| \;\ge\; |B_P| + |U_{a_i}^{(i)}| + |U_{a_j}^{(j)}| \;=\; 38r + 3r + 3r \;=\; 44r \;>\; 43r \;=\; K,$$
contradicting that $(T', \mathcal{B}, \vec{o})$ has width at most $K - 1$. Therefore $\{(0, v_0), \dots, (r - 1, v_{r-1})\}$ is an $r$-multicolored clique in $G_0$. This proves Theorem 1. $\blacksquare$

---

## 4. Proof of Theorem 2 (Unconditional Infinite Myhill–Nerode Index for Every Fixed $k \ge 7$)

Fix any integer $k \ge 7$ and set $K := k + 1 \ge 8$. Let
$$x_{\mathrm{in}} := \lfloor (K - 4) / 2 \rfloor \ge 2, \qquad y_{\mathrm{in}} := K - 4 - x_{\mathrm{in}} = \lceil (K - 4) / 2 \rceil \ge 2.$$
For every integer $m \ge 1$, let $G_k^{(m)}$ be the $2$-boundaried graph (boundary $\{u, v\}$) obtained from a reversal-forcing spine $\mathcal{S}$ of length $T = m$ (Definition 2.1) with:
- $|X_t^{\mathrm{in}}| = x_{\mathrm{in}}$, $|Y_t^{\mathrm{in}}| = y_{\mathrm{in}}$, $|X_t^{\mathrm{out}}| = |Y_t^{\mathrm{out}}| = 1$, so $|B_t| = K - 2$ ($1 \le t \le m$);
- $|S_t| = K$ (containing $X_t^{\mathrm{in}} \sqcup Y_t^{\mathrm{in}}$ plus $4$ private vertices);
- $|M_t| = K - 1$ (containing $Y_t \sqcup X_{t+1}$ of size $(y_{\mathrm{in}} + 1) + (x_{\mathrm{in}} + 1) = K - 2$ plus $1$ private vertex, for $1 \le t \le m - 1$);
- $|M_0| = K$ containing $X_1 \sqcup \{u\}$, and $|M_m| = K$ containing $Y_m \sqcup \{v\}$.

Check (F1)–(F3): $|X_t^{\mathrm{in}}|, |Y_t^{\mathrm{in}}| \ge 2$, $|X_t^{\mathrm{out}}|, |Y_t^{\mathrm{out}}| = 1$; $|M_{t-1}| + |Y_t^{\mathrm{in}}| \ge (K - 1) + 2 = K + 1 > K$ and $|M_t| + |X_t^{\mathrm{in}}| \ge K + 1 > K$; $|B_t| + |X_{t+1}| \ge (K - 2) + 3 = K + 1 > K$, $|B_{t+1}| + |Y_t| \ge K + 1 > K$, and $|B_t| + |B_{t+1}| = 2K - 4 > K$ (since $K \ge 8$).

Now glue a path $P_L = (u = q_0 - q_1 - \dots - q_L = v)$ of length $L \ge 1$ between $u$ and $v$:
- **($\Leftarrow$: $L \ge m \implies \operatorname{dspghtw}(G_k^{(m)} \oplus P_L) \le k$):** Take the alternating spine tree $b_{M_0} - b_{B_1} - b_{M_1} - \dots - b_{B_m} - b_{M_m}$ with leaves $b_{S_t}$ off $b_{B_t}$, oriented identically to Section 3.2 (odd $t$: $b_{M_{t-1}} \to b_{B_t} \leftarrow b_{M_t}, b_{B_t} \to b_{S_t}$; even $t$: $b_{M_{t-1}} \leftarrow b_{B_t} \to b_{M_t}, b_{S_t} \to b_{B_t}$). Insert $L - m$ monochromatic padding bags containing $X_1$ between $b_{M_0}$ and $b_{B_1}$ to absorb $q_0, \dots, q_{L-m}$ (bag size $\le (x_{\mathrm{in}} + 1) + 2 \le K - 1$), place each $q_{L - m + t}$ ($1 \le t \le m - 1$) in $\{b_{B_t}, b_{M_t}, b_{B_{t+1}}\}$, and place $q_L = v$ in $\{b_{B_m}, b_{M_m}\}$. Every bag $b_{B_t}$ has size $(K - 2) + 2 = K$, every $b_{M_t}$ has size $(K - 1) + 1 = K$, and every vertex induces a directed path.
- **($\Rightarrow$: $\operatorname{dspghtw}(G_k^{(m)} \oplus P_L) \le k \implies L \ge m$):** In any directed spaghetti tree decomposition of width $\le K - 1$, Lemma 2.4 gives $\tau(q_0) = 0$, $\tau(q_L) = m$, and $\tau(q_{a+1}) - \tau(q_a) \le 1$ for all $0 \le a \le L - 1$. Summing over $a = 0, \dots, L - 1$ yields $m = \tau(q_L) - \tau(q_0) \le L$.

Therefore, for any distinct $m_1 < m_2$, the test graph $P_{m_1}$ separates $G_k^{(m_1)}$ from $G_k^{(m_2)}$, proving infinite Myhill–Nerode index on $2$-boundaried graphs for every fixed $k \ge 7$. $\blacksquare$

---

## 5. Computational Verification Summary (`verify.py`)

`targets/bkkko-2014-sctw-dptw-fpt/verify.py` (pure Python stdlib, zero floats, zero `ast.Div`, verified under `python3 -B -W error -u`) independently checks:
1. **All Theorem 1 inequalities** (F1)–(F3), all YES-instance bag bounds ($\le 43r$), and the NO-instance bump collision ($44r > 43r$) for every $r \in \{2, \dots, 50\}$.
2. **Full end-to-end Theorem 1 reduction + independent directed spaghetti decomposition verifier** across 6 diverse `Multicolored Clique` YES-instances ($r \in \{2, 3\}$, $N \in \{2, 3\}$, including exact full Pigeonhole repetition count $C_{\mathrm{rep}} = 7$ at $r = 2, N = 2$): checks tree acyclicity/connectivity, $\max |B(p)| = 43r$, every edge covered, every single vertex inducing a non-empty directed path in $(T', \vec{o})$, and every non-edge shift combination $(x_i \in \{2u, 2u+1\}, x_j \in \{2v, 2v+1\})$ overflowing $B(q^*_P)$ to $44r > 43r$.
3. **Theorem 2 explicit constructive verification** of $G_k^{(m)} \oplus P_m$ across all $k \in \{7, \dots, 12\}$ and $m \in \{1, \dots, 5\}$ ($30 / 30$ exact width $= k$, all Lemma 1 & Lemma 2 inequalities verified).
4. **Section 6 strongly chordal treewidth observation:** exact Farber (1983) simple-vertex elimination verifier confirming $\operatorname{sctw}(G_{\mathrm{sc}}^{(m)} \oplus P_{m-2}) \le 3$ for $m \in \{3, \dots, 7\}$.

---

## 6. Concluding Remark on Strongly Chordal Treewidth ($\operatorname{sctw} \le k$)

For the companion open question in Bodlaender–Kratsch–Kreuzen–Kwon–Ok (`arXiv:1404.3155v2`, §7) regarding **strongly chordal treewidth** ($\operatorname{sctw}(G) \le k$), consider at $k = 3$ the $2$-boundaried spine $G_{\mathrm{sc}}^{(m)}$ consisting of a path $u_0 - u_1 - \dots - u_m$ where each spine edge $u_{i-1} u_i$ is extended to a private $K_4$ $\{u_{i-1}, u_i, b_i, d_i\}$. Gluing a path $P_L$ between $u_0$ and $u_m$:
- For $m \in \{3, 4, 5, 6, 7\}$, an explicit strongly chordal supergraph of clique number $4$ exists for $L = m - 2$ (verified in `verify.py` via Farber's exact simple-vertex elimination characterization).
- Exact Farber strong-elimination-ordering SAT checks confirm $\operatorname{sctw}(G_{\mathrm{sc}}^{(m)} \oplus P_L) > 3$ for $(m, L) \in \{(4, 1), (5, 1), (5, 2), (6, 2), (6, 3)\}$.

Thus $\operatorname{sctw} \le 3$ exhibits a closely analogous $1$-to-$1$ path-length barrier ($L \ge m - 2$), suggesting that $\operatorname{sctw}(G) \le k$ may also be $\mathsf{W}[1]$-hard; however, unlike forced reversals in $\operatorname{dspghtw}$ (which block single-vertex crossings uniformly for every width $k$), the span of a single vertex across $G_{\mathrm{sc}}^{(m)}$ can grow with $k$, leaving the full parameterized complexity of $\operatorname{sctw}(G) \le k$ open for future work.

---

## References

- H. L. Bodlaender, S. Kratsch, V. J. C. Kreuzen, O.-j. Kwon, and S. Ok, *Characterizing width two for variants of treewidth*, Discrete Appl. Math. **216** (2017), 29–46 (`doi:10.1016/j.dam.2015.01.015`, `arXiv:1404.3155v2`).
- H. L. Bodlaender and T. Kloks, *Efficient and constructive algorithms for the pathwidth and treewidth of graphs*, J. Algorithms **21**(2) (1996), 358–402 (`doi:10.1006/jagm.1996.0049`).
- M. Farber, *Characterizations of strongly chordal graphs*, Discrete Math. **43**(2–3) (1983), 173–189 (`doi:10.1016/0012-365X(83)90154-1`).
- M. R. Fellows, D. Hermelin, F. Rosamond, and S. Vialette, *On the parameterized complexity of multiple-interval graph problems*, Theor. Comput. Sci. **410**(1) (2009), 53–61 (`doi:10.1016/j.tcs.2008.09.065`).
- K. Pietrzak, *On the parameterized complexity of the fixed alphabet shortest common supersequence and longest common subsequence problems*, J. Comput. Syst. Sci. **67**(4) (2003), 757–771 (`doi:10.1016/S0022-0000(03)00078-3`).
