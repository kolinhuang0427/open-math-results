# Exponential Lower Bound for Regular Resolution Refutations of $\mathrm{Gen}(\vec{p},\vec{q}) \cup \mathrm{Col}(\vec{p},\vec{r})$

## 1. Exact Primary-Source Statement and Main Results

**Primary source:** M. L. Bonet, J. L. Esteban, N. Galesi, and J. Johannsen, *"On the Relative Complexity of Resolution Refinements and Cutting Planes Proof Systems"*, *SIAM J. Comput.* **30**(5) (2000), pp. 1462–1484 (preliminary version: `ECCC TR98-035`, May 8, 1998 / FOCS 1998, pp. 638–647; cached locally at `tools/.eccc_cache/TR98-035-siam4.pdf`), Section 4, p. 1477 (PDF p. 16):

> "The resolution refutation of $\mathrm{Gen}(\vec{p},\vec{q}) \cup \mathrm{Col}(\vec{p},\vec{r})$ that appears in the proof of Theorem 4.2 is not regular. We do not know whether $\mathrm{Gen}(\vec{p},\vec{q}) \cup \mathrm{Col}(\vec{p},\vec{r})$ has polynomial size regular resolution refutations."

### Exact Clauses (BEGJ00, Section 4, Eqs. (4.1)–(4.7), pp. 1475–1476)

For integers $d, n \ge 1$, let $\mathrm{Pyr}_d := \{(i, j) \in \mathbb{Z}^2 : 1 \le j \le i \le d\}$ be the pyramid graph of height $d$, viewed as a DAG with directed edges $(i+1, j) \to (i, j)$ and $(i+1, j+1) \to (i, j)$ for every $(i, j) \in \mathrm{Pyr}_{d-1}$, unique sink $(1, 1)$, and source set $\mathrm{Sources}(\mathrm{Pyr}_d) = \{(d, j) : 1 \le j \le d\}$.

The propositional variables of $\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r})$ are:
- $p_{a, b, c}$ for $a, b, c \in [n]$,
- $q_{i, j, a}$ for $(i, j) \in \mathrm{Pyr}_d$ and $a \in [n]$,
- $r_a$ for $a \in [n]$,

where $[n] = \{1, \dots, n\}$. The formula $\mathrm{Gen}(\vec{p}, \vec{q})$ consists of clauses (4.1)–(4.4):
- **(4.1)** $\bigvee_{a=1}^n q_{i, j, a}$ for all $(i, j) \in \mathrm{Pyr}_d$,
- **(4.2)** $\bar{q}_{d, j, a} \lor p_{1, 1, a}$ for all $1 \le j \le d$ and $a \in [n]$,
- **(4.3)** $\bar{q}_{1, 1, a} \lor p_{a, a, n}$ for all $a \in [n]$,
- **(4.4)** $\bar{q}_{i+1, j, a} \lor \bar{q}_{i+1, j+1, b} \lor \bar{q}_{i, j, c} \lor p_{a, b, c}$ for all $(i, j) \in \mathrm{Pyr}_{d-1}$ and $a, b, c \in [n]$.

The formula $\mathrm{Col}(\vec{p}, \vec{r})$ consists of clauses (4.5)–(4.7):
- **(4.5)** $\bar{p}_{1, 1, a} \lor \bar{r}_a$ for all $a \in [n]$,
- **(4.6)** $\bar{p}_{a, a, n} \lor r_a$ for all $a \in [n]$,
- **(4.7)** $r_a \lor r_b \lor \bar{p}_{a, b, c} \lor \bar{r}_c$ for all $a, b, c \in [n]$.

*(Following BEGJ00 §2.1.1, a resolution refutation is a DAG deriving the empty clause $\bot$ from initial clauses via the resolution rule $\frac{C \lor x \;\; D \lor \bar{x}}{C \lor D}$; it is **regular** if on every path from $\bot$ to an initial clause, no variable is resolved more than once. The **size** $|\pi|$ is the number of clauses/nodes in the refutation DAG.)*

### Main Results

**Theorem 1 (Main Theorem — Negative Resolution of BEGJ00 §4).**
For all integers $d \ge 1$ and $n \ge \lfloor d / 16 \rfloor + 2$, every regular resolution refutation $\pi$ of $\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r})$ satisfies
$$|\pi| \ge 2^{\lfloor d / 2^{45} \rfloor}.$$
In particular, in the BEGJ00 parameter regime $n = \binom{d+1}{2} d^{28} + 2$ ($d = \Theta(n^{1/30})$; BEGJ00 §3 p. 1469 and §4 pp. 1475–1477), every regular resolution refutation of $\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r})$ requires size $2^{\Omega(n^{1/30})}$. Hence $\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r})$ does **not** have polynomial-size regular resolution refutations.

**Corollary 2 (Dense Pyramid Stone Formulas — Vinyals–Elffers–Johannsen–Nordström, SAT 2020).**
Let $\mathrm{Stone}(\mathrm{Pyr}_d, [m])$ be the (non-injective, un-obfuscated) dense stone formula over $\mathrm{Pyr}_d$ with $m$ stones (Alekhnovich–Johannsen–Pitassi–Urquhart, *ToC* 3(5), 2007, §4.1; Vinyals et al., *SAT 2020*, §3). For all integers $d \ge 1$ and $m \ge \lfloor d / 16 \rfloor$, every regular resolution refutation of $\mathrm{Stone}(\mathrm{Pyr}_d, [m])$ has size at least $2^{\lfloor d / 2^{45} \rfloor} = 2^{\Omega(d)}$.

---

## 2. Proof Overview

The proof combines three self-contained ingredients that bypass the $D^2 / |V| = \Theta(1)$ bottleneck of AJPU07 and Vinyals et al. (2020) on pyramids:

1. **Pebbling robustness of randomly punctured pyramids (Section 4):** Exploiting that neither $\mathrm{Gen} \cup \mathrm{Col}$ nor $\mathrm{Stone}(\mathrm{Pyr}_d, [m])$ has injectivity axioms, our random restriction assigns a $p_0$-random subset $U \subseteq \mathrm{Pyr}_d \setminus \{(1, 1)\}$ to independent random red stones in $S_R$. By rotating $\mathrm{Pyr}_d$ into the grid triangle $T = \{(a, b) \in \mathbb{Z}_{\ge 0}^2 : a + b \le d - 1\}$ and applying a discrete left-first outer-boundary Peierls contour argument on the reachable set $R$, we prove that with probability $> 0.96$ (for $p_0 = 2^{-24}$ and $d \ge 60$), the free-source black pebbling number satisfies $\mathrm{Peb}^*(\mathrm{Pyr}_d, U) \ge (d - 1)/16$, and hence the resolution depth of the punctured pebbling formula $\mathrm{Peb}(\mathrm{Pyr}_d, U)$ satisfies $\mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U)) \ge (d - 17)/16 > d / 24$.

2. **Non-injective random restriction killing all complex clauses, including both polarities of $p_{a, b, c}$ (Section 5):** We fix $r_1 = 0$, $r_n = 1$, isolate a stone subset $S_0 \subseteq \{2, \dots, n - 1\}$ of size $M = \lfloor d / 16 \rfloor$ (eliminating all overlap between $\{1, n\}$ and $S_0$), and randomly partition $S_0 = S_R \sqcup S_B \sqcup S_{\mathrm{free}}$ (1/3 each). Crucially, for every triple $(a, b, c) \in S_0^3$ with $a \in S_B$ or $b \in S_B$, *both* (4.4) and (4.7) are already satisfied, so we assign $p_{a, b, c}$ an independent uniform fair coin flip $\xi_{a, b, c} \in \{0, 1\}$. Combined with $U \mapsto S_R$ and independent $1/2$-random zeroing of $q_{v, s}$ on $(V \setminus U) \times S_{\mathrm{free}}$, every clause that is complex in **any** of three ways—Type 1' (mentioning $\ge c$ distinct stones in $r$ or $p$-literals in any coordinate and either polarity), Type 2 ($\ge c$ negative $\bar{q}_{v, s}$ literals), or Type 3 ($\ge c$ vertices each with $\ge c$ positive $q_{v, s}$ literals)—survives with probability $2^{-\Omega(d)}$, beating any refutation of size $< 2^{d / 2^{45}}$.

3. **Guarded read-once adversary walk with persistent stone-to-vertex memory $\psi$ (Section 6):** On the surviving restricted formula $F'$, where $m = |S_{\mathrm{free}}| < \mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U))$ and every $v \in V \setminus U$ retains $|N_H(v)| \ge \frac{3}{8} m > 4c - 4$ surviving edges, we extend the forgetting-matching read-once adversary of Vinyals et al. (Lemma 11) to handle arbitrary guard queries $p_{a, b, c}, p_{1, 1, c}, p_{a, a, n}$ in any order. We maintain a partial stone-to-vertex map $\psi_\nu : S_{\mathrm{free}} \rightharpoonup V \setminus U$ that extends $M^{-1}$ and stays locked for every stone $s \in A_\nu$ currently mentioned in any $r$- or $p$-literal of $C_\nu$. Guard queries are answered deterministically from $\psi_\nu$ and the set $F_\nu$ of queried-and-forgotten $r$-stones, without ever spending base pebbling depth on $p$-queries. Every clause of $F'$ is prevented from being falsified, contradicting the absence of complex clauses.

All probabilistic bounds use elementary rational Markov and Bernoulli inequalities with zero floating-point approximations.

---

## 3. Preliminaries: Regular Resolution, Restrictions, and Depth

Let $F$ be an unsatisfiable CNF formula over Boolean variables $X$. A **restriction** (partial assignment) $\rho : \mathrm{Dom}(\rho) \to \{0, 1\}$ simplifies a clause $C$ to $C|_\rho = 1$ (satisfied) if $\rho$ satisfies at least one literal of $C$, and otherwise removes all literals falsified by $\rho$. We write $F|_\rho := \{C|_\rho : C \in F,\; C|_\rho \neq 1\}$.

### Lemma 3.1 (Restriction and Read-Once Regularity)
Let $\pi$ be a regular resolution refutation of a CNF formula $F$, and let $\rho$ be any restriction such that $\bot \notin F|_\rho$.
1. *(Restriction)* There exists a regular resolution refutation $\pi|_\rho$ of $F|_\rho$ with $|\pi|_\rho| \le |\pi|$ such that:
   - every leaf of $\pi|_\rho$ is an exact clause $A|_\rho \in F|_\rho$ (not a proper subclause);
   - every clause $C'$ occurring in $\pi|_\rho$ is a subclause of $C|_\rho$ for some clause $C$ of $\pi$ with $C|_\rho \neq 1$.
2. *(Top-Down Read-Once Property)* Viewing any regular resolution refutation $\pi'$ of $F'$ as a DAG oriented from root $\bot$ to axiom leaves (where resolving $C_0 \lor x$ and $C_1 \lor \bar{x}$ to $C_0 \lor C_1$ puts a $0$-edge to $C_0 \lor x$ and a $1$-edge to $C_1 \lor \bar{x}$):
   - every path $\bot = C_0 \to C_1 \to \dots \to C_t$ queries each variable at most once, and the path assignment $\sigma$ falsifies every literal of $C_t$;
   - **Forgotten-Variable Property:** if a variable $y$ is queried along the path prior to node $\nu$ (i.e., $y \in \mathrm{Dom}(\sigma)$) and $y \notin \mathrm{vars}(C_\nu)$, then $y \notin \mathrm{vars}(C_{\nu'})$ for every node $\nu'$ reachable from $\nu$ along any extension of the path.

*Proof.*
(1) By bottom-up induction on the DAG $\pi$, map each node $\nu$ labeled $C_\nu$ with $C_\nu|_\rho \neq 1$ to a derived clause $C'_\nu \subseteq C_\nu|_\rho$ as follows: if $\nu$ is an axiom leaf $A$, set $C'_\nu := A|_\rho \in F|_\rho$. If $\nu$ resolves $C_0 \lor x$ and $C_1 \lor \bar{x}$ to $C_0 \lor C_1$:
- If $\rho(x) = 1$, then $(C_0 \lor x)|_\rho = 1$ and $(C_1 \lor \bar{x})|_\rho = C_1|_\rho \subseteq (C_0 \lor C_1)|_\rho$, so we bypass $\nu$ by taking $C'_\nu := C'_1$ (and symmetrically $C'_\nu := C'_0$ if $\rho(x) = 0$).
- If $x \notin \mathrm{Dom}(\rho)$ and $x \notin C'_0$, then $C'_0 \subseteq C_0|_\rho \subseteq (C_0 \lor C_1)|_\rho$, so we take $C'_\nu := C'_0$; symmetrically if $\bar{x} \notin C'_1$, take $C'_\nu := C'_1$.
- Otherwise $x \in C'_0$ and $\bar{x} \in C'_1$; apply the resolution rule on $x$ to obtain $C'_\nu = (C'_0 \setminus \{x\}) \cup (C'_1 \setminus \{\bar{x}\}) \subseteq (C_0 \lor C_1)|_\rho$.

Since $\bot|_\rho = \bot$, the root maps to $\bot$. Every surviving resolution step resolves the same variable $x$ as in $\pi$ along a subsequence of paths of $\pi$, preserving regularity, and the number of nodes is at most $|\pi|$.

(2) In each top-down step from $C = A \lor B$ (pivot $z$) to $C_0 = A \lor z$ or $C_1 = B \lor \bar{z}$, every variable in $\mathrm{vars}(C_b) \setminus \mathrm{vars}(C)$ equals the pivot $z$. Suppose $y$ was queried prior to $\nu$, $y \notin \mathrm{vars}(C_\nu)$, and for contradiction $y \in \mathrm{vars}(C_{\nu'})$ for some descendant $\nu'$ of $\nu$. Let $\mu \to \mu'$ be the first edge after $\nu$ with $y \notin \mathrm{vars}(C_\mu)$ and $y \in \mathrm{vars}(C_{\mu'})$. Then $y$ must be the pivot at $\mu$, contradicting regularity because $y$ was already resolved before $\nu$. $\blacksquare$

### Definition 3.2 (Resolution / Decision-Tree Depth)
For an unsatisfiable CNF $F$, let $\mathrm{depth}(F)$ denote the minimum height (maximum number of queries on any root-to-leaf path) of a binary decision tree $T$ solving the falsified-clause search problem $\mathrm{Search}(F)$ (every internal node queries a variable $x$, and every leaf is labeled by a clause $C \in F$ falsified by the assignment along the root-to-leaf path). In particular, $\mathrm{depth}(F) = 0$ if and only if $\bot \in F$.

### Lemma 3.3 (Depth Decreases by at Most $1$ per Query)
If $\mathrm{depth}(F) \ge D \ge 1$, then for every variable $x$ of $F$, there exists $b \in \{0, 1\}$ such that $\mathrm{depth}(F|_{x=b}) \ge D - 1$.

*Proof.* If both $F|_{x=0}$ and $F|_{x=1}$ admitted decision trees of height $\le D - 2$, querying $x$ at the root and attaching them as subtrees would yield a decision tree for $\mathrm{Search}(F)$ of height $\le D - 1 < D$, a contradiction. $\blacksquare$

---

## 4. Pebbling Lower Bound for Randomly Punctured Pyramids (Lemma A)

Let $G = (V, E)$ be a finite DAG with a unique sink $s$ (such that every $v \in V$ has a directed path to $s$), and let $U \subseteq V \setminus \{s\}$ be a set of "free" vertices.

### Definition 4.1 (Punctured Pebbling Formula and Free-Source Black Pebbling)
1. The **punctured pebbling formula** $\mathrm{Peb}(G, U)$ has variables $\{x_v : v \in V \setminus U\}$ (using BEGJ00 polarity: $x_v = 0$ means red/pebbled, $x_v = 1$ means blue/unpebbled) and clauses:
   - Sink clause: $x_s$.
   - For each $v \in V \setminus U$: the clause $C_v := \bar{x}_v \lor \bigvee_{u \in \mathrm{Pred}_G(v) \setminus U} x_u$, where $\mathrm{Pred}_G(v) = \{u \in V : (u, v) \in E\}$. (In particular, if $\mathrm{Pred}_G(v) \subseteq U$, e.g. $v \in \mathrm{Sources}(G) \setminus U$, then $C_v = \bar{x}_v$.)
2. A **free-source black pebbling** of $(G, U)$ is a sequence of subsets $P_0, P_1, \dots, P_T \subseteq V \setminus U$ with $P_0 = \emptyset$ and $s \in P_T$ such that each $P_{t+1}$ is obtained from $P_t$ by either:
   - *(Place)* $P_{t+1} = P_t \cup \{v\}$ for some $v \in V \setminus U$ satisfying $\mathrm{Pred}_G(v) \setminus U \subseteq P_t$; or
   - *(Remove)* $P_{t+1} = P_t \setminus \{v\}$ for some $v \in P_t$.
   Equivalently, this is ordinary black pebbling on the induced subgraph $G \setminus U$. The **pebbling number** $\mathrm{Peb}^*(G, U)$ is the minimum of $\max_{0 \le t \le T} |P_t|$ over all legal free-source black pebblings of $(G, U)$.

### Lemma 4.2 (Resolution Depth Bounds Black Pebbling)
For every finite DAG $G = (V, E)$ with unique sink $s$ and every $U \subseteq V \setminus \{s\}$:
1. $\mathrm{Peb}^*(G, U) \le \mathrm{depth}(\mathrm{Peb}(G, U)|_{x_s = 1}) + 1$.
2. Consequently, $\mathrm{depth}(\mathrm{Peb}(G, U)) \ge \mathrm{Peb}^*(G, U) - 1$.

*Proof.*
Part (2) follows immediately from Part (1) since restricting any decision tree for $\mathrm{Peb}(G, U)$ by $x_s = 1$ yields a decision tree for $\mathrm{Peb}(G, U)|_{x_s = 1}$ of no greater height.

We prove Part (1) by induction on $k := \mathrm{depth}(\mathrm{Peb}(G, U)|_{x_s = 1}) \ge 0$.

- **Base case ($k = 0$):** $\bot \in \mathrm{Peb}(G, U)|_{x_s = 1}$. Since $s$ is the sink, $s \notin \mathrm{Pred}_G(v)$ for every $v \in V$. Setting $x_s = 1$ satisfies the sink clause $x_s$ and falsifies only $\bar{x}_s$ in $C_s$. Thus $C_s|_{x_s = 1} = \bot$ forces $\mathrm{Pred}_G(s) \setminus U = \emptyset$. Then $P_0 = \emptyset, P_1 = \{s\}$ is a legal pebbling of $(G, U)$ of complexity $1 = 0 + 1$.

- **Inductive step ($k \ge 1$):** Let $T$ be an optimal decision tree of height $k$ for $\mathrm{Peb}(G, U)|_{x_s = 1}$, querying $x_v$ ($v \in V \setminus (U \cup \{s\})$) at the root, with subtrees $T_0$ (for $x_v = 0$) and $T_1$ (for $x_v = 1$) each of height at most $k - 1$.

  First, observe that $(\mathrm{Peb}(G, U)|_{x_s = 1})|_{x_v = 0} = \mathrm{Peb}(G, U \cup \{v\})|_{x_s = 1}$ identically: setting $x_v = 0$ satisfies $C_v$ and removes $x_v$ from $C_w$ whenever $v \in \mathrm{Pred}_G(w)$. By the induction hypothesis on $T_0$,
  $$\mathrm{Peb}^*(G, U \cup \{v\}) \le k.$$

  Now consider whether there exists a directed path from $v$ to $s$ in $G \setminus U$:
  - **Case A (No directed path from $v$ to $s$ in $G \setminus U$):** Let $W \subseteq V \setminus U$ be the set of vertices that have a directed path to $s$ in $G \setminus U$. Then $s \in W$, $v \notin W$, and for every $w \in W$, every predecessor $u \in \mathrm{Pred}_G(w) \setminus U$ belongs to $W$ (since $u \to w \leadsto s$ in $G \setminus U$, and in particular $u \neq v$). Taking any legal pebbling $D_0, \dots, D_m$ of $(G, U \cup \{v\})$ of complexity $\le k$, the restricted sequence $D_t \cap W$ is a legal pebbling of $(G, U)$ of complexity $\le k < k + 1$.
  - **Case B (There is a directed path from $v$ to $s$ in $G \setminus U$):** Let $V[v] := \{u \in V : \exists \text{ directed path } u \leadsto v \text{ in } G\}$, let $G[v]$ be the induced sub-DAG on $V[v]$ (which has unique sink $v$, and $s \notin V[v]$ since $G$ is acyclic and $v \neq s$), and let $U_v := U \cap V[v]$. Define a partial assignment $\beta$ to variables $\{x_w : w \in (V \setminus U) \setminus V[v]\}$ by setting $\beta(x_w) := 1$ if there is a directed path from $v$ to $w$ in $G \setminus U$, and $\beta(x_w) := 0$ otherwise. Note that $\beta(x_s) = 1$, consistent with $x_s = 1$.

    We verify that every clause $C_w$ with $w \in (V \setminus U) \setminus V[v]$ is satisfied by $\beta \cup \{x_v = 1\}$:
    - If $w$ has no directed path from $v$ in $G \setminus U$, then $\beta(x_w) = 0$, satisfying $\bar{x}_w \in C_w$.
    - If $w$ has a directed path $v = u_0 \to u_1 \to \dots \to u_r = w$ ($r \ge 1$) in $G \setminus U$, then $u_{r-1} \in \mathrm{Pred}_G(w) \setminus U$. Because $G$ is acyclic and $v \leadsto u_{r-1}$, either $u_{r-1} = v$ (in which case $x_v = 1$ satisfies $C_w$) or $u_{r-1} \notin V[v]$ (in which case $v \leadsto u_{r-1}$ in $G \setminus U$ gives $\beta(x_{u_{r-1}}) = 1$, satisfying $C_w$).

    On the other hand, since $V[v]$ is downward-closed ($\mathrm{Pred}_G(w) \subseteq V[v]$ for all $w \in V[v]$), $\beta$ assigns no variable appearing in $\mathrm{Peb}(G[v], U_v)|_{x_v = 1}$. Thus restricting $T_1$ by $\beta$ produces a decision tree of height at most $k - 1$ for $\mathrm{Peb}(G[v], U_v)|_{x_v = 1}$. By the induction hypothesis, $\mathrm{Peb}^*(G[v], U_v) \le k$.

    Finally, execute an optimal pebbling of $(G[v], U_v)$ of complexity $\le k$ until $v$ is pebbled, immediately remove all pebbles except $v$ to reach configuration $\{v\}$, and then execute an optimal pebbling $D_0, \dots, D_m$ of $(G, U \cup \{v\})$ of complexity $\le k$ while retaining the pebble on $v$ (configurations $\{v\} \cup D_t$). Every move is legal in $(G, U)$ and every configuration has size at most $k + 1$, so $\mathrm{Peb}^*(G, U) \le k + 1$. $\blacksquare$

### Rotating $\mathrm{Pyr}_d$ to the Grid Triangle $T_d$

Identify each vertex $(i, j) \in \mathrm{Pyr}_d$ with $(a, b) := (j - 1, i - j)$ in the 2D lattice triangle
$$T_d := \{(a, b) \in \mathbb{Z}_{\ge 0}^2 : a + b \le d - 1\}.$$
Under this bijection:
- The sink $(1, 1)$ is $(0, 0)$.
- The bottom row $\mathrm{Sources}(\mathrm{Pyr}_d)$ is the hypotenuse $H_d := \{(a, b) \in T_d : a + b = d - 1\}$.
- The two children of $(a, b) \in T_d \setminus H_d$ are its East neighbor $(a + 1, b)$ and its North neighbor $(a, b + 1)$.
- Thus, a directed path in $\mathrm{Pyr}_d$ from $\mathrm{Sources}(\mathrm{Pyr}_d)$ to $(1, 1)$ corresponds (reversed) to a monotone **East/North path** in $T_d$ from $(0, 0)$ to $H_d$.

### Lemma 4.3 (Discrete Outer-Boundary Contour Lemma)
Let $d \ge 2$ and let $K \subseteq T_d$ be a blocking set with $(0, 0) \notin K$ such that no East/North path from $(0, 0)$ to $H_d$ avoids $K$. Let $R \subseteq T_d \setminus H_d$ be the set of vertices reachable from $(0, 0)$ by an East/North path avoiding $K$. Associate to each $(a, b) \in \mathbb{Z}^2$ the closed unit square $Q(a, b) = [a, a + 1] \times [b, b + 1]$. Let $F_\infty$ be the unique infinite $4$-connected component of $\mathbb{Z}^2 \setminus R$. Let $E_{\mathrm{out}}$ be the set of directed unit grid edges $\vec{e}$ having a square of $R$ immediately on their left and a square of $F_\infty$ immediately on their right.
1. *(Single Cycle)* Under the **left-first rule** at every grid vertex (leaving along the leftmost available edge of $E_{\mathrm{out}}$ relative to the incoming direction: turn Left, else go Straight, else turn Right), $E_{\mathrm{out}}$ is partitioned into a **single** edge-simple closed directed cycle $\mathcal{C}$ containing $(0, 0) \to (1, 0)$ and $(0, 1) \to (0, 0)$, with no $180^\circ$ U-turns.
2. *(North/West Edges Hit $K$)* For every North edge $\vec{e} = (x, y) \to (x, y + 1)$ in $\mathcal{C}$, its right square $(x, y)$ belongs to $K \subseteq T_d$. For every West edge $\vec{e} = (x, y) \to (x - 1, y)$ in $\mathcal{C}$, its right square $(x - 1, y)$ belongs to $K \subseteq T_d$. Moreover, each square of $K$ lies on the right of at most two North/West edges of $\mathcal{C}$ (at most one North edge and at most one West edge).
3. *(Disconnection Contour)* There exists a subpath $\Gamma_0$ of $\mathcal{C}$ of length $L \ge 2$ starting at some $(x_{\mathrm{start}}, 0)$ with $1 \le x_{\mathrm{start}} \le L - 1$ and ending at $(0, y_{\mathrm{end}})$ with $y_{\mathrm{end}} \ge 1$ whose set $S(\Gamma_0)$ of distinct right-squares of North/West edges satisfies $S(\Gamma_0) \subseteq K$ and $|S(\Gamma_0)| \ge (L + 2) / 4$.
4. *(Open-Path Contour)* Suppose in addition there is an East/North path $\gamma$ from $(0, 0)$ to some $(a_0, b_0) \in H_d$ with $\gamma \setminus \{(a_0, b_0)\} \subseteq R$ and $a_0 \ge b_0$. Let $v_{d-1} \in R$ be the predecessor of $(a_0, b_0)$ on $\gamma$, and let $\vec{e}_0 \in E_{\mathrm{out}}$ be the directed edge separating $Q(v_{d-1})$ (left) from $Q(a_0, b_0)$ (right). Then following $\mathcal{C}$ from $\vec{e}_0$ until its first grid point on the $y$-axis $\{x = 0\}$ yields a subpath $\Gamma$ of length $L \ge (d - 1) / 2$ starting with $\vec{e}_0$ whose set $S(\Gamma)$ of distinct right-squares of North/West edges satisfies $S(\Gamma) \subseteq K$ and $|S(\Gamma)| \ge L / 4$.

*Proof.*
(1) At each grid vertex $p \in \mathbb{Z}^2$, the four incident squares alternate between $R$ and $F_\infty$ an equal number of times going around $p$, so $\mathrm{indeg}_{E_{\mathrm{out}}}(p) = \mathrm{outdeg}_{E_{\mathrm{out}}}(p) \in \{0, 1, 2\}$, with degree $2$ occurring only at a pinch vertex where two diagonally opposite squares are in $R$ and the other two are in $F_\infty$. Arriving at $p$ along $\vec{e} \in E_{\mathrm{out}}$ (say heading North, with SW $\in R$ and SE $\in F_\infty$), the outgoing edges are: Left (West) iff NW $\in F_\infty$; Straight (North) iff NW $\in R$ and NE $\in F_\infty$; Right (East) iff NE $\in R$ (and never Back/South, since SW $\in R$). Thus the left-first rule defines a bijection between incoming and outgoing edges of $E_{\mathrm{out}}$ at every vertex, decomposing $E_{\mathrm{out}}$ into edge-disjoint directed cycles without $180^\circ$ U-turns. Moreover, no undirected edge appears in both orientations (its two adjacent squares cannot both be in $R \cap F_\infty$).

At every degree-$2$ pinch vertex, beveling the two corners of the diagonally opposite squares of $R$ by a small $\epsilon = 1/4$ replaces the cycles of $E_{\mathrm{out}}$ by pairwise disjoint simple closed polygonal Jordan curves in $\mathbb{R}^2$, while keeping the beveled union $\mathcal{R}_\epsilon$ path-connected (because $R$ is $4$-edge-connected via paths from $(0, 0)$) and keeping the complement $\Omega_\infty$ corresponding to $F_\infty$ path-connected (beveling joins the two diagonally opposite $F_\infty$ squares at each pinch vertex). For any cycle $C$ of $E_{\mathrm{out}}$, at its lexicographically smallest vertex $(x_{\min}, y_{\min})$, the cycle must enter heading South and exit heading East, so its bounded Jordan interior $I(C)$ lies on the left of $C$ (adjacent to squares of $R$) and its unbounded exterior lies on the right (adjacent to squares of $F_\infty$). If two distinct cycles $C_1, C_2$ existed:
- they cannot have disjoint interiors, because every $4$-neighbor path in $R$ connecting a square of $R$ inside $I(C_1)$ to one inside $I(C_2)$ would have to cross $C_1$, entering $F_\infty \subseteq \mathbb{Z}^2 \setminus R$;
- they cannot be nested ($I(C_1) \subset I(C_2)$), because a square of $F_\infty$ immediately outside $C_1$ lies inside $I(C_2)$, yet no $4$-neighbor path in $F_\infty$ can cross $C_2$ to infinity without passing through $R$.

Hence $E_{\mathrm{out}}$ forms a single cycle $\mathcal{C}$. Since $(0, 0) \in R$ and $(-1, 0), (0, -1) \in F_\infty$, both $(0, 0) \to (1, 0)$ and $(0, 1) \to (0, 0)$ lie in $\mathcal{C}$.

(2) For a North edge $(x, y) \to (x, y + 1)$ of $\mathcal{C}$, its left square $(x - 1, y)$ lies in $R \subseteq T_d \setminus H_d$, so $x - 1 \ge 0$, $y \ge 0$, and $(x - 1) + y \le d - 2$. Hence its right square $(x, y)$ satisfies $x \ge 1, y \ge 0, x + y \le d - 1$, so $(x, y) \in T_d$. Since $(x - 1, y) \in R$ can reach $(x, y)$ in one East step and $(x, y) \notin R$, we must have $(x, y) \in K$. Symmetrically, for a West edge $(x, y) \to (x - 1, y)$, its left square $(x - 1, y - 1) \in R \subseteq T_d \setminus H_d$ implies its right square $(x - 1, y) \in T_d$, and reaching it in one North step forces $(x - 1, y) \in K$. Since $\mathcal{C}$ is edge-simple, each unit square $(a, b)$ has at most one left (North) edge and at most one bottom (West) edge in $\mathcal{C}$.

(3) Write the vertices visited by $\mathcal{C}$ starting at $p_0 = (0, 0)$, $p_1 = (1, 0), \dots, p_{|\mathcal{C}|} = (0, 0)$. Since $(0, 1) \to (0, 0)$ is in $\mathcal{C}$, there is a first index $j \ge 1$ with $x(p_j) = 0$; note $y_{\mathrm{end}} := y(p_j) \ge 1$ (since $p_j \neq (0, 0)$ until the cycle ends, and $R \subseteq \mathbb{Z}_{\ge 0}^2$ ensures $y \ge 0$). Let $i < j$ be the last index before $j$ with $y(p_i) = 0$; then $x_{\mathrm{start}} := x(p_i) \ge 1$. Let $\Gamma_0$ be the subpath from $p_i$ to $p_j$ of length $L = N_N + N_W + N_S + N_E$. Its net displacement satisfies
$$N_W - N_E = x_{\mathrm{start}} \ge 1, \qquad N_N - N_S = y_{\mathrm{end}} \ge 1.$$
Adding gives $(N_W + N_N) - (N_E + N_S) = x_{\mathrm{start}} + y_{\mathrm{end}} \ge 2$, hence $G := N_W + N_N \ge (L + 2) / 2$. Also $N_W \ge x_{\mathrm{start}} \ge 1$ and $N_N \ge y_{\mathrm{end}} \ge 1$ force $L \ge N_W + N_N \ge x_{\mathrm{start}} + 1$, so $L \ge 2$ and $1 \le x_{\mathrm{start}} \le L - 1$. By (2), $|S(\Gamma_0)| \ge G / 2 \ge (L + 2) / 4$.

(4) Since $R \subseteq \{a + b \le d - 2\}$, the half-lattice $\{a + b \ge d - 1\}$ is $4$-connected to infinity and disjoint from $R$, so $(a_0, b_0) \in F_\infty$. Thus $\vec{e}_0 \in E_{\mathrm{out}} = \mathcal{C}$. Explicitly:
- if $v_{d-1} = (a_0 - 1, b_0)$, then $\vec{e}_0 = (a_0, b_0) \to (a_0, b_0 + 1)$ starts at $(x_0, y_0) = (a_0, b_0)$;
- if $v_{d-1} = (a_0, b_0 - 1)$, then $\vec{e}_0 = (a_0 + 1, b_0) \to (a_0, b_0)$ starts at $(x_0, y_0) = (a_0 + 1, b_0)$.

In both cases, $x_0 \ge a_0 \ge (d - 1) / 2$ (as $a_0 + b_0 = d - 1$ and $a_0 \ge b_0$) and $y_0 = b_0 \le a_0 \le x_0$. Following $\mathcal{C}$ from $\vec{e}_0$ must eventually reach $\{x = 0\}$ (since $(0, 1) \to (0, 0) \in \mathcal{C}$); stopping at the first hit $(0, y_{\mathrm{end}})$ (where $y_{\mathrm{end}} \ge 0$) gives a subpath $\Gamma$ of length $L = N_N + N_W + N_S + N_E$ with
$$N_W - N_E = x_0 \ge a_0 \ge \frac{d - 1}{2}, \qquad N_N - N_S = y_{\mathrm{end}} - y_0 \ge -b_0.$$
Adding yields $(N_W + N_N) - (N_E + N_S) \ge x_0 - b_0 \ge a_0 - b_0 \ge 0$, so $G := N_W + N_N \ge L / 2$, $L \ge N_W \ge (d - 1) / 2$, and by (2), $|S(\Gamma)| \ge G / 2 \ge L / 4$. $\blacksquare$

### Lemma 4.4 (Pebbling Depth of Randomly Punctured Pyramids — Lemma A)
Set $p_0 := 2^{-24}$. Let $U \subseteq \mathrm{Pyr}_d \setminus \{(1, 1)\}$ be chosen by including each vertex independently with probability $p_0$. Then for every integer $d \ge 60$,
$$\Pr\left[\mathrm{Peb}^*(\mathrm{Pyr}_d, U) \ge \frac{d - 1}{16}\right] \ge 1 - \frac{12}{3721} - \frac{8 d}{3}\left(\frac{3}{4}\right)^{\lceil (d-1)/2 \rceil} > \frac{9}{10}.$$
Consequently, with probability $> 9/10$,
$$\mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U)) \ge \frac{d - 17}{16} > \frac{d}{24} \qquad (\text{for all } d \ge 60).$$

*Proof.*
Work in the rotated grid $T_d$ (so $(0, 0) \notin U$). Define two bad events on $U$:
- **Bad Event $\mathcal{B}_1$:** $U$ alone blocks all East/North paths from $(0, 0)$ to $H_d$.
  By Lemma 4.3(3) with $K = U$, if $\mathcal{B}_1$ occurs then there exists a lattice walk $\Gamma_0$ of some length $L \ge 2$ without $180^\circ$ U-turns starting at some $(x_{\mathrm{start}}, 0)$ ($1 \le x_{\mathrm{start}} \le L - 1$) whose right-square set $S(\Gamma_0)$ satisfies $S(\Gamma_0) \subseteq U$ and $|S(\Gamma_0)| \ge (L + 2)/4 \ge L / 4$. For fixed $L$ and $x_{\mathrm{start}}$, there are at most $4 \cdot 3^{L - 1}$ such walks (at most $4$ choices for the first step, and at most $3$ non-backtracking choices for each subsequent step), and each fixed walk satisfies $\Pr[S(\Gamma_0) \subseteq U] = p_0^{|S(\Gamma_0)|} \le p_0^{L/4} = 2^{-6L}$. Hence
  $$\Pr[\mathcal{B}_1] \le \sum_{L=2}^{\infty} (L - 1) \cdot 4 \cdot 3^{L - 1} \cdot 2^{-6L} = \frac{4}{3} \sum_{L=2}^{\infty} (L - 1) \left(\frac{3}{64}\right)^L = \frac{4}{3} \cdot \frac{(3/64)^2}{(1 - 3/64)^2} = \frac{12}{3721}.$$

- **Bad Event $\mathcal{B}_2$:** There exists a starting edge $\vec{e}_0$ adjacent to some $(a_0, b_0) \in H_d$ (either in $T_d$ with $a_0 \ge b_0$, or in the axis-swapped copy with $b_0 > a_0$) and a non-backtracking lattice walk $\Gamma$ of length $L \ge L_0 := \lceil (d - 1)/2 \rceil$ starting with $\vec{e}_0$ such that $|S(\Gamma) \cap U| \ge L / 8$.
  Count the starting edges $\vec{e}_0$ across both orientations: each of the $d$ vertices $(a_0, b_0) \in H_d$ falls in exactly one orientation ($a_0 \ge b_0$ or $b_0 > a_0$) and has at most $2$ predecessors in $T_d$, giving at most $2d$ starting edges $\vec{e}_0$ in total. For each fixed $\vec{e}_0$ and $L \ge L_0$, there are at most $3^{L - 1}$ non-backtracking continuations $\Gamma$. For each fixed $\Gamma$, $|S(\Gamma)| \le L$ (at most one square per step), and every $k \ge L/8$ satisfies $p_0^k \le p_0^{L/8} = 2^{-3L}$, so
  $$\Pr\left[|S(\Gamma) \cap U| \ge \frac{L}{8}\right] = \sum_{k = \lceil L/8 \rceil}^{|S(\Gamma)|} \binom{|S(\Gamma)|}{k} p_0^k (1 - p_0)^{|S(\Gamma)| - k} \le 2^{|S(\Gamma)|} \cdot 2^{-3L} \le 2^{-2L}.$$
  Summing over all $\le 2d$ starting edges and all $L \ge L_0$:
  $$\Pr[\mathcal{B}_2] \le 2d \sum_{L = L_0}^{\infty} 3^{L - 1} \cdot 2^{-2L} = \frac{2d}{3} \sum_{L = L_0}^{\infty} \left(\frac{3}{4}\right)^L = \frac{8d}{3}\left(\frac{3}{4}\right)^{\lceil (d-1)/2 \rceil}.$$

  For $d \ge 60$, let $f(d) = \frac{8d}{3}(3/4)^{\lceil(d-1)/2\rceil}$. For every $d \ge 8$, $f(d + 2) / f(d) = \frac{d + 2}{d} \cdot \frac{3}{4} \le \frac{10}{8} \cdot \frac{3}{4} = \frac{15}{16} < 1$, and at $d = 60, 61$, $f(60) = 160(3/4)^{30} < 1/30$ and $f(61) = \frac{488}{3}(3/4)^{30} < 1/30$. Thus $\Pr[\mathcal{B}_1 \cup \mathcal{B}_2] < \frac{12}{3721} + \frac{1}{30} < \frac{1}{10}$.

- **Deterministic consequence when $\overline{\mathcal{B}_1} \cap \overline{\mathcal{B}_2}$ holds:**
  Let $P_0, P_1, \dots, P_T$ be any legal free-source black pebbling of $(\mathrm{Pyr}_d, U)$. Call $P_t$ *$U$-open* if there is an East/North path in $T_d$ from $(0, 0)$ to $H_d$ avoiding $P_t \cup U$. Since $\overline{\mathcal{B}_1}$ holds, $P_0 = \emptyset$ is $U$-open; since $(0, 0) \in P_T$, $P_T$ is not $U$-open. Let $t^*$ be the last index such that $P_{t^*}$ is $U$-open, and let $\gamma$ be an East/North path from $(0, 0)$ to some $(a_0, b_0) \in H_d$ avoiding $P_{t^*} \cup U$. Then $P_{t^* + 1} = P_{t^*} \cup \{v\}$ is not $U$-open, so $v \in \gamma \setminus U$. Could $v \neq (a_0, b_0)$? If $v \notin H_d$, then the next vertex $w$ of $\gamma$ after $v$ is a child of $v$ in $\mathrm{Pyr}_d$ satisfying $w \notin U$ and $w \notin P_{t^*}$, contradicting the legal placement rule ($\mathrm{Pred}(v) \setminus U \subseteq P_{t^*}$)! Therefore $v = (a_0, b_0) \in H_d$.

  Apply Lemma 4.3(4) to $K := P_{t^* + 1} \cup U$ (swapping the $a$ and $b$ axes if $b_0 > a_0$): since $\gamma \setminus \{(a_0, b_0)\}$ avoids $K$ and $K$ blocks all East/North paths from $(0, 0)$ to $H_d$, there is a non-backtracking walk $\Gamma$ of length $L \ge \lceil (d - 1)/2 \rceil$ starting with $\vec{e}_0$ such that $S(\Gamma) \subseteq P_{t^* + 1} \cup U$ and $|S(\Gamma)| \ge L / 4$. Since $\overline{\mathcal{B}_2}$ holds, $|S(\Gamma) \cap U| < L / 8$, and therefore
  $$|P_{t^* + 1}| \ge |S(\Gamma)| - |S(\Gamma) \cap U| > \frac{L}{4} - \frac{L}{8} = \frac{L}{8} \ge \frac{d - 1}{16}.$$
  Since the pebbling was arbitrary, $\mathrm{Peb}^*(\mathrm{Pyr}_d, U) \ge (d - 1) / 16$. By Lemma 4.2(2), $\mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U)) \ge (d - 17)/16$, and for $d \ge 60$, $24(d - 17) - 16d = 8d - 408 > 0$, so $(d - 17)/16 > d / 24$. $\blacksquare$

---

## 5. Non-Injective Random Restriction and Clause Survival Bounds

Assume $d \ge 2^{45}$ and $n \ge \lfloor d / 16 \rfloor + 2$. Set
$$M := \left\lfloor \frac{d}{16} \right\rfloor \ge 2^{41}, \qquad c := \left\lfloor \frac{M}{48} \right\rfloor \ge 2^{35}, \qquad p_0 := 2^{-24}.$$
Fix an arbitrary subset $S_0 \subseteq \{2, \dots, n - 1\}$ of size $|S_0| = M$ (possible since $n - 2 \ge M$; crucially, $1 \notin S_0$ and $n \notin S_0$).

### Step 5.1: Deterministic Trimming Restriction $\rho_0$

Define $\rho_0$ by setting:
- $r_1 := 0$, $r_n := 1$, and $r_s := 0$ for all $s \in \{2, \dots, n - 1\} \setminus S_0$;
- $q_{v, s} := 0$ for all $v \in \mathrm{Pyr}_d$ and all $s \in [n] \setminus S_0$;
- $p_{a, b, c} := 0$ for all $(a, b, c) \in [n]^3 \setminus \bigl(S_0^3 \cup \{(1, 1, s) : s \in S_0\} \cup \{(s, s, n) : s \in S_0\}\bigr)$.

Because $1, n \notin S_0$, the three surviving $p$-index sets $S_0^3$, $\{(1, 1, s) : s \in S_0\}$, and $\{(s, s, n) : s \in S_0\}$ are **pairwise disjoint**. Checking all clauses (4.1)–(4.7):
- Clauses (4.2)–(4.4) with any $q$-index outside $S_0$ are satisfied by $\bar{q}_{v, s} = 1$.
- Clauses (4.5)–(4.7) with $p_{a, b, c}$ set to $0$ are satisfied by $\bar{p}_{a, b, c} = 1$.
- Clause (4.7) for $(1, 1, s)$ ($s \in S_0$) becomes $r_1 \lor r_1 \lor \bar{p}_{1, 1, s} \lor \bar{r}_s = \bar{p}_{1, 1, s} \lor \bar{r}_s$, identical to (4.5).
- Clause (4.7) for $(s, s, n)$ ($s \in S_0$) becomes $r_s \lor r_s \lor \bar{p}_{s, s, n} \lor \bar{r}_n = \bar{p}_{s, s, n} \lor r_s$, identical to (4.6).

Thus $F_0 := (\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r}))|_{\rho_0}$ has no empty clause and consists precisely of (4.1)–(4.7) restricted to stones in $S_0$ (with guard variables $p_{1,1,s}$, $p_{s,s,n}$ for $s \in S_0$ and $p_{a,b,c}$ for $a,b,c \in S_0$).

### Step 5.2: Random Restriction $\rho_1$ on $F_0$

Sample $\rho_1$ from the following joint distribution:
1. **Stone partition:** Independently for each $s \in S_0$, place $s$ uniformly at random into one of $S_R, S_B, S_{\mathrm{free}}$ (probability $1/3$ each). Set:
   - for $s \in S_R$: $r_s := 0$, $p_{1, 1, s} := 1$, $p_{s, s, n} := 0$;
   - for $s \in S_B$: $r_s := 1$, $p_{1, 1, s} := 0$, $p_{s, s, n} := 1$;
   - for $s \in S_{\mathrm{free}}$: leave $r_s, p_{1, 1, s}, p_{s, s, n}$ unassigned.
2. **Guard coin flips:** Independently for every triple $(a, b, c) \in S_0^3$, sample a uniform bit $\xi_{a, b, c} \in \{0, 1\}$, and set:
   - if $a \in S_B$ or $b \in S_B$: $p_{a, b, c} := \xi_{a, b, c}$;
   - else if $c \in S_R$: $p_{a, b, c} := 1$;
   - else if $c \in S_B$: $p_{a, b, c} := 0$;
   - else ($a, b \in S_R \cup S_{\mathrm{free}}$ and $c \in S_{\mathrm{free}}$): leave $p_{a, b, c}$ unassigned.
3. **Random red vertex set $U$:** Include each vertex $v \in \mathrm{Pyr}_d \setminus \{(1, 1)\}$ independently in $U$ with probability $p_0 = 2^{-24}$ (never include $(1, 1)$). If $S_R \neq \emptyset$, for each $v \in U$ choose an independent uniform stone $s_v \in S_R$, and set $q_{v, s_v} := 1$ and $q_{v, s'} := 0$ for all $s' \in S_0 \setminus \{s_v\}$.
4. **Random edge zeroing on $V \setminus U$:** For each $v \in \mathrm{Pyr}_d \setminus U$:
   - set $q_{v, s} := 0$ for all $s \in S_R \cup S_B$;
   - independently for each $s \in S_{\mathrm{free}}$, set $q_{v, s} := 0$ with probability $1/2$, else leave $q_{v, s}$ unassigned.

Let $E_{\mathrm{rem}} \subseteq (\mathrm{Pyr}_d \setminus U) \times S_{\mathrm{free}}$ be the set of surviving unassigned edge pairs, and for $v \in \mathrm{Pyr}_d \setminus U$ let $N_H(v) := \{s \in S_{\mathrm{free}} : (v, s) \in E_{\mathrm{rem}}\}$.

### Lemma 5.1 (Exact Form of $F' := F_0|_{\rho_1}$)
Whenever $S_R \neq \emptyset$ and $N_H(v) \neq \emptyset$ for all $v \in \mathrm{Pyr}_d \setminus U$, the restricted formula $F' := F_0|_{\rho_1}$ contains no empty clause and consists (up to dropping tautologies $a = c$ or $b = c$ in (4.7')) of precisely the clauses:
- **(4.1')** $\bigvee_{s \in N_H(v)} q_{v, s}$ for $v \in \mathrm{Pyr}_d \setminus U$;
- **(4.2')** $\bar{q}_{d, j, c} \lor p_{1, 1, c}$ for $(d, j) \in \mathrm{Sources}(\mathrm{Pyr}_d) \setminus U$, $c \in N_H(d, j)$;
- **(4.3')** $\bar{q}_{1, 1, a} \lor p_{a, a, n}$ for $a \in N_H(1, 1)$;
- **(4.4')** For every non-source $v = (i, j) \in \mathrm{Pyr}_d \setminus U$ with children $v_L = (i+1, j), v_R = (i+1, j+1)$ and $c \in N_H(v)$:
  - if $v_L, v_R \notin U$: $\bar{q}_{v_L, a} \lor \bar{q}_{v_R, b} \lor \bar{q}_{v, c} \lor p_{a, b, c}$ for $a \in N_H(v_L), b \in N_H(v_R)$;
  - if $v_L \in U, v_R \notin U$: $\bar{q}_{v_R, b} \lor \bar{q}_{v, c} \lor p_{s_{v_L}, b, c}$ for $b \in N_H(v_R)$;
  - if $v_L \notin U, v_R \in U$: $\bar{q}_{v_L, a} \lor \bar{q}_{v, c} \lor p_{a, s_{v_R}, c}$ for $a \in N_H(v_L)$;
  - if $v_L, v_R \in U$: $\bar{q}_{v, c} \lor p_{s_{v_L}, s_{v_R}, c}$;
- **(4.5')** $\bar{p}_{1, 1, c} \lor \bar{r}_c$ for $c \in S_{\mathrm{free}}$;
- **(4.6')** $\bar{p}_{a, a, n} \lor r_a$ for $a \in S_{\mathrm{free}}$;
- **(4.7')** For $a, b \in S_R \cup S_{\mathrm{free}}$ and $c \in S_{\mathrm{free}}$ ($a \neq c, b \neq c$):
  $$\Bigl(\bigvee_{x \in \{a, b\} \cap S_{\mathrm{free}}} r_x\Bigr) \lor \bar{p}_{a, b, c} \lor \bar{r}_c.$$

*Proof.* Direct case inspection on every clause of $F_0$:
- (4.1): for $v \in U$, $q_{v, s_v} = 1$ satisfies it; for $v \notin U$, $q_{v, s} = 0$ for $s \notin N_H(v)$, leaving (4.1').
- (4.2): for $(d, j) \in U$, $q_{d,j,s} = 0$ for $s \neq s_{d,j}$ and $p_{1,1,s_{d,j}} = 1$ (since $s_{d,j} \in S_R$); for $(d, j) \notin U$, $q_{d,j,a} = 0$ for $a \notin N_H(d,j)$, leaving (4.2').
- (4.3): since $(1, 1) \notin U$, $q_{1,1,a} = 0$ for $a \notin N_H(1, 1)$, leaving (4.3').
- (4.4): if $v \in U$, then $q_{v, c} = 0$ for $c \neq s_v$, while for $c = s_v \in S_R$: if $a \in S_B$ or $b \in S_B$ then $q_{v_L, a} = 0$ or $q_{v_R, b} = 0$ (since no vertex receives a stone in $S_B$), and otherwise $a, b \in S_R \cup S_{\mathrm{free}}, c \in S_R$ gives $p_{a, b, c} = 1$, satisfying (4.4). If $v \notin U$, then $c \notin N_H(v)$ gives $\bar{q}_{v, c} = 1$; for $c \in N_H(v) \subseteq S_{\mathrm{free}}$, a child $u \in U$ has $q_{u, s_u} = 1$ (dropping $\bar{q}_{u, s_u}$) and $q_{u, s'} = 0$ for $s' \neq s_u$ (satisfying the clause), while $u \notin U$ survives iff its stone is in $N_H(u)$, leaving exactly (4.4').
- (4.5): satisfied by $\bar{r}_a = 1$ for $a \in S_R$ and by $\bar{p}_{1,1,a} = 1$ for $a \in S_B$, leaving (4.5').
- (4.6): satisfied by $\bar{p}_{a,a,n} = 1$ for $a \in S_R$ and by $r_a = 1$ for $a \in S_B$, leaving (4.6').
- (4.7): if $a \in S_B$ or $b \in S_B$, satisfied by $r_a = 1$ or $r_b = 1$ (regardless of $\xi_{a,b,c}$); if $a, b \notin S_B$ and $c \in S_R$, satisfied by $\bar{r}_c = 1$; if $a, b \notin S_B$ and $c \in S_B$, satisfied by $\bar{p}_{a,b,c} = 1$ (since $p_{a,b,c} = 0$); if $a, b \in S_R \cup S_{\mathrm{free}}$ and $c \in S_{\mathrm{free}}$, any $r_a$ or $r_b$ with index in $S_R$ evaluates to $0$ and drops out, leaving (4.7'). $\blacksquare$

### Definition 5.2 (Complex Clauses)
Let $C$ be a clause over the variables of $F_0$ (resp. $F'$). Define its **stone support** $A_0(C) \subseteq S_0$ (resp. $A(C) := A_0(C) \cap S_{\mathrm{free}}$) to be the set of stones $s$ appearing in at least one literal of $C$ of the form $r_s^\pm$, $p_{1,1,s}^\pm$, $p_{s,s,n}^\pm$, or $p_{a,b,c}^\pm$ with $s \in \{a, b, c\}$ (for $a,b,c \in S_0$).

A clause $C$ of $F'$ is **$c$-complex** if at least one of the following holds:
- **Type 1':** $|A(C)| \ge c$.
- **Type 2:** $C$ contains at least $c$ distinct negative edge literals $\bar{q}_{v, s}$ ($v \in \mathrm{Pyr}_d \setminus U$, $s \in S_{\mathrm{free}}$).
- **Type 3:** There are at least $c$ distinct vertices $v \in \mathrm{Pyr}_d \setminus U$ such that for each such $v$, $C$ contains at least $c$ distinct positive edge literals $q_{v, s}$ ($s \in S_{\mathrm{free}}$).

### Lemma 5.3 (Exact Rational Binomial Tail Bounds)
Let $X \sim \mathrm{Bin}(N, q)$. Then:
1. For $q = 1/3$: $\Pr[X < N/4] \le (2048 / 2187)^{N/4}$, $\Pr[X > N/2] \le (8 / 9)^{N/2}$, and $\Pr[X < N/6] \le (2 / 3)^{N/6}$.
2. For $q = 1/2$: $\Pr[X < 3N/8] \le (4 / 5)^{N/8}$.

*Proof.* Each bound is one application of Markov's inequality $\Pr[\lambda^X \ge \lambda^{\alpha N}] \le \mathbb{E}[\lambda^X] / \lambda^{\alpha N} = (1 - q + q \lambda)^N / \lambda^{\alpha N}$ (with $\lambda < 1$ for lower tails and $\lambda > 1$ for upper tails):
- $q = 1/3, \alpha = 1/4, \lambda = 2/3$: $(1 - \frac{1}{3} + \frac{2}{9})^N / (2/3)^{N/4} = ((8/9)^4 / (2/3))^{N/4} = (2048 / 2187)^{N/4}$.
- $q = 1/3, \alpha = 1/2, \lambda = 2$: $(2/3 + 2/3)^N / 2^{N/2} = ((4/3)^2 / 2)^{N/2} = (8 / 9)^{N/2}$.
- $q = 1/3, \alpha = 1/6, \lambda = 2/5$: $(2/3 + 2/15)^N / (2/5)^{N/6} = ((4/5)^6 / (2/5))^{N/6} = (2048 / 3125)^{N/6} \le (2 / 3)^{N/6}$ (since $2048 \cdot 3 = 6144 < 6250 = 3125 \cdot 2$).
- $q = 1/2, \alpha = 3/8, \lambda = 3/5$: $(1/2 + 3/10)^N / (3/5)^{3N/8} = ((4/5)^8 / (3/5)^3)^{N/8} = (65536 / 84375)^{N/8} \le (4 / 5)^{N/8}$ (since $65536 \cdot 5 = 327680 < 337500 = 84375 \cdot 4$). $\blacksquare$

### Lemma 5.4 (Survival Probability of Complex Clauses under $\rho_1$)
Let $d \ge 2^{45}$, $M = \lfloor d / 16 \rfloor$, $c = \lfloor M / 48 \rfloor$, and let $C$ be any clause over the variables of $F_0$. Let $\mathcal{E}_{\mathrm{bal}} := \{M/4 \le |S_R| \le M/2 \text{ and } M/4 \le |S_{\mathrm{free}}| \le M/2\}$. Then
$$\Pr\bigl[\mathcal{E}_{\mathrm{bal}} \;\land\; C|_{\rho_1} \neq 1 \;\land\; C|_{\rho_1} \text{ is } c\text{-complex}\bigr] \le 2 \cdot 2^{-d / 2^{42}}.$$

*Proof.* If $C|_{\rho_1}$ is $c$-complex, every literal of $C|_{\rho_1}$ already appeared in $C$. Thus $C$ itself (prior to $\rho_1$) must belong to at least one of three deterministic classes:

- **Case 1 ($|A_0(C)| \ge c$):** Partition $A_0(C)$ into four covering subsets of $S_0$:
  - $T_1 := \{s \in S_0 : \text{at least one of } r_s^\pm, p_{1,1,s}^\pm, p_{s,s,n}^\pm \text{ lies in } C\}$,
  - $T_2 := \{a \in S_0 : \exists b, c' \in S_0,\; p_{a, b, c'}^\pm \in C\}$,
  - $T_3 := \{b \in S_0 : \exists a, c' \in S_0,\; p_{a, b, c'}^\pm \in C\}$,
  - $T_4 := \{c' \in S_0 : \exists a, b \in S_0,\; p_{a, b, c'}^\pm \in C\}$.
  At least one of $|T_1|, |T_2|, |T_3|, |T_4|$ is at least $\lceil c / 4 \rceil$.
  - If $|T_1| \ge \lceil c / 4 \rceil$: for each $s \in T_1$, pick one witness literal $\ell_s \in C$. Literals $\{r_s, \bar{p}_{1,1,s}, p_{s,s,n}\}$ are satisfied when $s \in S_B$ (prob $1/3$) and $\{\bar{r}_s, p_{1,1,s}, \bar{p}_{s,s,n}\}$ when $s \in S_R$ (prob $1/3$). By independence across distinct $s \in T_1$, $\Pr[C|_{\rho_1} \neq 1] \le (2/3)^{c/4} \le (5/6)^{c/4}$.
  - If $|T_2| \ge \lceil c / 4 \rceil$: for each $a \in T_2$, pick one witness literal $p_{a, b_a, c_a}^{\varepsilon_a} \in C$ ($\varepsilon_a \in \{0, 1\}$, where $1$ denotes positive and $0$ negative). All triples $(a, b_a, c_a)$ are distinct (distinct first coordinates), so the events $E_a := \{a \in S_B \land \xi_{a, b_a, c_a} = \varepsilon_a\}$ are mutually independent, each of probability $\frac{1}{3} \cdot \frac{1}{2} = \frac{1}{6}$, and $E_a$ forces $\rho_1(p_{a, b_a, c_a}) = \xi_{a, b_a, c_a} = \varepsilon_a$, satisfying $C$. Thus $\Pr[C|_{\rho_1} \neq 1] \le (5/6)^{c/4}$.
  - If $|T_3| \ge \lceil c / 4 \rceil$: symmetrically (using $b \in S_B \land \xi_{a_b, b, c_b} = \varepsilon_b$), $\Pr[C|_{\rho_1} \neq 1] \le (5/6)^{c/4}$.
  - If $|T_4| \ge \lceil c / 4 \rceil$: for each $c' \in T_4$, pick one witness literal $p_{a_{c'}, b_{c'}, c'}^{\varepsilon_{c'}} \in C$. All triples $(a_{c'}, b_{c'}, c')$ are distinct (distinct third coordinates). Define
    $$E_{c'} := \begin{cases} \{c' \in S_R \;\land\; \xi_{a_{c'}, b_{c'}, c'} = 1\} & \text{if } \varepsilon_{c'} = 1, \\ \{c' \in S_B \;\land\; \xi_{a_{c'}, b_{c'}, c'} = 0\} & \text{if } \varepsilon_{c'} = 0. \end{cases}$$
    Verify that $E_{c'}$ always satisfies $p_{a_{c'}, b_{c'}, c'}^{\varepsilon_{c'}}$ (even if $a_{c'} = c'$ or $b_{c'} = c'$): if $a_{c'} \in S_B$ or $b_{c'} \in S_B$, then $\rho_1(p_{a_{c'}, b_{c'}, c'}) = \xi_{a_{c'}, b_{c'}, c'} = \varepsilon_{c'}$; otherwise $a_{c'}, b_{c'} \notin S_B$, so $c' \in S_R$ sets $p = 1$ (when $\varepsilon_{c'} = 1$) and $c' \in S_B$ sets $p = 0$ (when $\varepsilon_{c'} = 0$). Because the $c' \in T_4$ are distinct and the triples $(a_{c'}, b_{c'}, c')$ are distinct, the events $\{E_{c'}\}_{c' \in T_4}$ are mutually independent, each of probability $\frac{1}{3} \cdot \frac{1}{2} = \frac{1}{6}$, giving $\Pr[C|_{\rho_1} \neq 1] \le (5/6)^{c/4}$.

  Since $(5/6)^4 = 625/1296 < 1/2$ and $c \ge d/1024$ (for $d \ge 2^{45}$), $(5/6)^{c/4} \le 2^{-c/16} \le 2^{-d/16384} < 2^{-d/2^{42}}$.

- **Case 2 ($C$ contains at least $c$ distinct negative edge literals $\bar{q}_{v_1, s_1}, \dots, \bar{q}_{v_c, s_c}$ with $s_i \in S_0$):**
  Condition on any realization of $(S_R, S_B, S_{\mathrm{free}}, U)$ satisfying $\mathcal{E}_{\mathrm{bal}}$ (note $|S_R| \ge M/4 \ge 2$). Partition $\{1, \dots, c\}$ into $K_1 := \{i : v_i \in U\}$ and $K_2 := \{i : v_i \notin U\}$.
  - If two distinct indices $i, j \in K_1$ satisfy $v_i = v_j$, then $s_i \neq s_j$, so at least one of $q_{v_i, s_i}, q_{v_j, s_j}$ is set to $0$ (since only the single stone $s_{v_i}$ gets $q = 1$), satisfying $C$ deterministically.
  - Otherwise, all $v_i$ ($i \in K_1$) are distinct. For each $i \in K_1$, $\bar{q}_{v_i, s_i}$ is not satisfied iff $s_{v_i} = s_i$, which has probability $1/|S_R| \le 1/2$ (if $s_i \in S_R$) or $0$ (if $s_i \notin S_R$), independently across $i \in K_1$.
  - For each $i \in K_2$, $\bar{q}_{v_i, s_i}$ is not satisfied iff $s_i \in S_{\mathrm{free}}$ and $(v_i, s_i) \in E_{\mathrm{rem}}$, which has probability $\le 1/2$, independently across $i \in K_2$ and independent of $\{s_v : v \in U\}$.

  Therefore $\Pr[C|_{\rho_1} \neq 1 \mid S_R, S_B, S_{\mathrm{free}}, U] \le (1/2)^{|K_1|} (1/2)^{|K_2|} = 2^{-c}$. Averaging over $\mathcal{E}_{\mathrm{bal}}$ gives $\Pr[\mathcal{E}_{\mathrm{bal}} \land C|_{\rho_1} \neq 1] \le 2^{-c} \le 2^{-d/1024} < 2^{-d/2^{42}}$.

- **Case 3 ($C$ contains a set $W \subseteq \mathrm{Pyr}_d \setminus \{(1, 1)\}$ of size $c - 1$ such that every $v \in W$ has a subset $P(v) \subseteq S_0$ of size $c$ with $q_{v, s} \in C$ for all $s \in P(v)$):**
  *(Note: any Type 3 clause in $C|_{\rho_1}$ has $\ge c$ heavy vertices; removing $(1, 1)$ if present leaves at least $c - 1$ vertices in $\mathrm{Pyr}_d \setminus \{(1, 1)\}$.)*
  For each $v \in W$, $P_R(v) := |P(v) \cap S_R| \sim \mathrm{Bin}(c, 1/3)$, so by Lemma 5.3(1), $\Pr[P_R(v) < c/6] \le (2/3)^{c/6}$. By a union bound over $v \in W$, the event $\mathcal{E}_{\mathrm{red}} := \{\forall v \in W,\; P_R(v) \ge c/6\}$ fails with probability at most $(c - 1)(2/3)^{c/6}$.

  Now condition on any $(S_R, S_B, S_{\mathrm{free}})$ satisfying $\mathcal{E}_{\mathrm{bal}} \cap \mathcal{E}_{\mathrm{red}}$. For each $v \in W$ independently (as $W \subseteq \mathrm{Pyr}_d \setminus \{(1, 1)\}$), $C$ is satisfied at $v$ whenever $v \in U$ and $s_v \in P(v) \cap S_R$, which occurs with probability
  $$p_0 \cdot \frac{P_R(v)}{|S_R|} \ge p_0 \cdot \frac{c / 6}{M / 2} = \frac{p_0 c}{3 M}.$$
  Since $M \ge 2^{41}$, we have $c = \lfloor M / 48 \rfloor \ge M / 64$ and $c - 1 \ge d / 1024$. Thus $\frac{p_0 c}{3 M} \ge \frac{2^{-24}}{3 \cdot 64} = \frac{1}{3 \cdot 2^{30}} > 2^{-32}$. Hence
  $$\Pr[C|_{\rho_1} \neq 1 \mid S_R, S_B, S_{\mathrm{free}}] \le \left(1 - 2^{-32}\right)^{c - 1} \le \left(1 - 2^{-32}\right)^{d / 1024}.$$
  By Bernoulli's inequality, for every integer $K \ge 2$, $(1 + \frac{1}{K - 1})^K \ge 1 + \frac{K}{K - 1} > 2$, so $(1 - 1/K)^K < 1/2$. Applying this with $K = 2^{32}$ gives
  $$\left(1 - 2^{-32}\right)^{d / 1024} = \left((1 - 2^{-32})^{2^{32}}\right)^{d / 2^{42}} \le 2^{-d / 2^{42}}.$$
  For the first term, $(2/3)^2 = 4/9 < 1/2$ implies $(2/3)^{c/6} \le 2^{-c/12}$; since $c \ge 2^{35} > 2000$, we have $(c - 1) 2^{-c/24} < 1$, so $(c - 1)(2/3)^{c/6} < 2^{-c/24} \le 2^{-d/24576} < 2^{-d/2^{42}}$. Summing both terms gives
  $$\Pr[\mathcal{E}_{\mathrm{bal}} \land C|_{\rho_1} \neq 1] \le (c - 1)(2/3)^{c/6} + 2^{-d/2^{42}} \le 2 \cdot 2^{-d / 2^{42}}. \qquad \blacksquare$$

---

## 6. Guarded Read-Once Adversary Walk (Lemma B)

### Lemma 6.1 (Every Regular Refutation of $F'$ Contains a $c$-Complex Clause)
Suppose $(S_R, S_{\mathrm{free}}, U, \{s_u\}_{u \in U}, E_{\mathrm{rem}})$ satisfies:
1. $m := |S_{\mathrm{free}}| < D := \mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U))$, and
2. $c \ge 1$ satisfies $|N_H(v)| \ge 4c - 3$ for every $v \in \mathrm{Pyr}_d \setminus U$.

Then every regular resolution refutation $\pi'$ of $F' = F_0|_{\rho_1}$ (defined in Lemma 5.1) contains at least one $c$-complex clause.

*Proof.* Suppose for contradiction that $\pi'$ is a regular resolution refutation of $F'$ containing no $c$-complex clause. View $\pi'$ as a top-down read-once DAG from root $\bot$ to axiom leaves (Lemma 3.1(2)). We construct a root-to-leaf walk $\nu_0, \nu_1, \dots$ maintaining at each node $\nu$ (labeled by clause $C_\nu$):
- the path assignment $\sigma$ to all variables queried strictly before $\nu$ (note $\sigma$ falsifies every literal of $C_\nu$);
- a partial assignment $\tau : \mathrm{Dom}(\tau) \to \{0, 1\}$ to the base variables $\{x_v : v \in \mathrm{Pyr}_d \setminus U\}$ of $\mathrm{Peb}(\mathrm{Pyr}_d, U)$;
- a matching $M \subseteq E_{\mathrm{rem}}$ (vertex-disjoint pairs $(v, s) \in (\mathrm{Pyr}_d \setminus U) \times S_{\mathrm{free}}$);
- a partial function $\psi : S_{\mathrm{free}} \rightharpoonup \mathrm{Pyr}_d \setminus U$ (mapping stones to vertices).

At node $\nu$, define the stone sets (all subsets of $S_{\mathrm{free}}$):
- $A_\nu := A(C_\nu)$ (stones in $S_{\mathrm{free}}$ occurring in any $r$- or $p$-literal of $C_\nu$; since $C_\nu$ is not Type 1' complex, $|A_\nu| \le c - 1$);
- $R_\nu^{\mathrm{mem}} := \{s \in S_{\mathrm{free}} : r_s \in \mathrm{vars}(C_\nu)\} \subseteq A_\nu$;
- $F_\nu := \{s \in S_{\mathrm{free}} : r_s \in \mathrm{Dom}(\sigma) \setminus \mathrm{vars}(C_\nu)\}$ (stones whose $r_s$ was queried and forgotten).

Initially at the root $\nu_0$ ($C_{\nu_0} = \bot$): $\sigma = \emptyset, \tau = \emptyset, M = \emptyset, \psi = \emptyset$.

#### Invariants Maintained at Every Node $\nu$
- **(I1) Depth:** $\mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U)|_\tau) \ge D - |\{s \in S_{\mathrm{free}} : r_s \in \mathrm{Dom}(\sigma)\}|$. In particular, since $|\{s \in S_{\mathrm{free}} : r_s \in \mathrm{Dom}(\sigma)\}| \le m < D$, $\mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U)|_\tau) \ge 1$, so $\tau$ falsifies no clause of $\mathrm{Peb}(\mathrm{Pyr}_d, U)$.
- **(I2) Matching & $\psi$ structure:**
  - **(I2a)** For every $(v, s) \in E_{\mathrm{rem}}$, if $\bar{q}_{v, s} \in C_\nu$ and $s \notin F_\nu$, then $(v, s) \in M$.
  - **(I2b)** For every $s \in R_\nu^{\mathrm{mem}} \cap \mathrm{Dom}(\psi)$, we have $\psi(s) \in \mathrm{Dom}(\tau)$ and $\tau(x_{\psi(s)}) = \sigma(r_s)$.
  - **(I2c)** If $v \in \mathrm{Pyr}_d \setminus U$ appears in at least $c$ positive literals $q_{v, s'} \in C_\nu$, then $v \in \mathrm{Dom}(M)$.
  - **(I2d)** Every $(v, s) \in M$ satisfies either $\bar{q}_{v, s} \in C_\nu$ or $v$ appears in at least $c$ positive literals $q_{v, s'} \in C_\nu$; moreover $\psi(s) = v$ and $q_{v, s} \notin C_\nu$.
  - **(I2e)** $\mathrm{Dom}(\psi) \subseteq \mathrm{Ran}(M) \cup A_\nu$.
- **(I2p) Negative $p$-literals ($p = 1$):**
  1. If $\bar{p}_{1, 1, c'} \in C_\nu$ and $c' \notin F_\nu$, then $c' \in \mathrm{Dom}(\psi)$ and $\psi(c') \in \mathrm{Sources}(\mathrm{Pyr}_d) \setminus U$.
  2. If $\bar{p}_{a, a, n} \in C_\nu$ and $a \notin F_\nu$, then $a \in \mathrm{Dom}(\psi)$ and $\psi(a) = (1, 1)$.
  3. If $\bar{p}_{a, b, c'} \in C_\nu$ ($a, b \in S_R \cup S_{\mathrm{free}}, c' \in S_{\mathrm{free}}$) and $\{a, b, c'\} \cap F_\nu = \emptyset$, then $c' \in \mathrm{Dom}(\psi)$, $v := \psi(c')$ is a non-source with children $v_L, v_R$, and:
     - if $v_L \in U$ then $a = s_{v_L}$, else $a \in \mathrm{Dom}(\psi)$ and $\psi(a) = v_L$;
     - if $v_R \in U$ then $b = s_{v_R}$, else $b \in \mathrm{Dom}(\psi)$ and $\psi(b) = v_R$.
- **(I2q) Positive $p$-literals ($p = 0$):**
  1. If $p_{1, 1, c'} \in C_\nu$, then for every $(d, j) \in \mathrm{Sources}(\mathrm{Pyr}_d) \setminus U$, $\bar{q}_{d, j, c'} \notin C_\nu$ and $\psi(c') \neq (d, j)$ (where $\psi(s) \neq w$ includes $s \notin \mathrm{Dom}(\psi)$).
  2. If $p_{a, a, n} \in C_\nu$, then $\bar{q}_{1, 1, a} \notin C_\nu$ and $\psi(a) \neq (1, 1)$.
  3. If $p_{a, b, c'} \in C_\nu$ ($a, b \in S_R \cup S_{\mathrm{free}}, c' \in S_{\mathrm{free}}$), then for every non-source $v \in \mathrm{Pyr}_d \setminus U$ with children $v_L, v_R$ compatible with $(U, E_{\mathrm{rem}})$ (i.e., $c' \in N_H(v)$, ($v_L \in U \implies a = s_{v_L}$, else $a \in N_H(v_L)$), and ($v_R \in U \implies b = s_{v_R}$, else $b \in N_H(v_R)$)), at least one free pair $(w, s)$ among $\{(v_L, a) : v_L \notin U\} \cup \{(v_R, b) : v_R \notin U\} \cup \{(v, c')\}$ (note every such pair has $s \in S_{\mathrm{free}}$) satisfies **both** $\psi(s) \neq w$ **and** $\bar{q}_{w, s} \notin C_\nu$.

#### Adversary Query Rules at an Internal Node $\nu$ (Querying Variable $y \notin \mathrm{Dom}(\sigma)$)

- **Rule 1 ($y = r_s$, $s \in S_{\mathrm{free}}$):**
  - If $s \in \mathrm{Dom}(\psi)$ with $v := \psi(s)$: if $v \in \mathrm{Dom}(\tau)$, answer $b := \tau(x_v)$; otherwise use Lemma 3.3 to pick $b \in \{0, 1\}$ with $\mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U)|_{\tau \cup \{x_v = b\}}) \ge \mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U)|_\tau) - 1$, update $\tau(x_v) := b$, and answer $r_s := b$.
  - If $s \notin \mathrm{Dom}(\psi)$: answer $r_s := 0$.

- **Rule 2 ($y = q_{v, s}$, $(v, s) \in E_{\mathrm{rem}}$):**
  - **2a:** If $(v, s) \in M$, answer $q_{v, s} := 1$.
  - **2b:** Else if $s \in F_\nu \setminus A_\nu$, answer $q_{v, s} := 1$ (without modifying $M$ or $\psi$).
  - **2c:** Else if $s \notin F_\nu \cup A_\nu$ and $v \notin \mathrm{Dom}(M)$ and $s \notin \mathrm{Ran}(M)$, answer $q_{v, s} := 1$ and tentatively add $(v, s)$ to $M$ and set $\psi(s) := v$.
  - **2d:** Otherwise (i.e. $(v, s) \notin M$, and either $s \in A_\nu$, or ($s \notin F_\nu$ and ($v \in \mathrm{Dom}(M)$ or $s \in \mathrm{Ran}(M)$))), answer $q_{v, s} := 0$.

- **Rule 3 ($y$ is a guard variable $p_{1,1,c'}$, $p_{a,a,n}$, or $p_{a,b,c'}$):**
  - **P0:** If at least one free stone among the indices of $y$ (i.e. $c'$, $a$, or $\{a, b, c'\} \cap S_{\mathrm{free}}$) belongs to $F_\nu$, answer $y := 1$.
  - **P1:** Else if the $\psi$-condition in **(I2p)** holds for $y$ at node $\nu$ (respectively: $\psi(c') \in \mathrm{Sources}(\mathrm{Pyr}_d) \setminus U$; $\psi(a) = (1, 1)$; or $v := \psi(c')$ is a non-source whose children $v_L, v_R$ satisfy ($v_L \in U \implies a = s_{v_L}$, else $\psi(a) = v_L$) and ($v_R \in U \implies b = s_{v_R}$, else $\psi(b) = v_R$)), answer $y := 1$.
  - **P2:** Otherwise, answer $y := 0$.

#### Transition & Cleanup to Child $\nu'$ (with $C_{\nu'} \subseteq C_\nu \cup \{\ell_{\text{new}}\}$, $\sigma' = \sigma \cup \{y \mapsto b\}$)

1. **Matching cleanup:** Remove from $M$ every edge $(u, t)$ satisfying neither $\bar{q}_{u, t} \in C_{\nu'}$ nor ($u$ appears in $\ge c$ positive literals $q_{u, s'} \in C_{\nu'}$). Call the result $M_1$.
2. **Heavy-vertex repair (only when $y = q_{v, s}$ and $b = 0$):** If $v \notin \mathrm{Dom}(M_1)$ and $v$ now appears in $\ge c$ positive literals $q_{v, s'} \in C_{\nu'}$:
   - Before step $\nu \to \nu'$, $v$ could not have been in $\mathrm{Dom}(M)$ (else Step 1 would have retained $v$'s edge in $M_1$ since $v$ has $\ge c$ positive literals in $C_{\nu'}$). Thus by (I2c) at $\nu$, $v$ had at most $c - 1$ positive literals in $C_\nu$, hence has **exactly $c$** positive literals in $C_{\nu'}$.
   - Count forbidden stones in $N_H(v)$:
     - Every edge $(u, t) \in M_1$ has either $\bar{q}_{u, t} \in C_{\nu'}$ (at most $c - 1$, as $C_{\nu'}$ is not Type 2 complex) or $u \neq v$ has $\ge c$ positive literals in $C_{\nu'}$ (at most $c - 2$, as $v$ itself is already one such vertex and $C_{\nu'}$ is not Type 3 complex). Hence $|\mathrm{Ran}(M_1)| \le (c - 1) + (c - 2) = 2c - 3$.
     - $|A_{\nu'}| \le c - 1$ (not Type 1' complex).
     - $|\{s' \in N_H(v) : q_{v, s'} \in C_{\nu'}\}| = c$.
     - Total forbidden stones: at most $(2c - 3) + (c - 1) + c = 4c - 4 < 4c - 3 \le |N_H(v)|$.
   - Pick any $s^* \in N_H(v) \setminus \bigl(\mathrm{Ran}(M_1) \cup A_{\nu'} \cup \{s' : q_{v, s'} \in C_{\nu'}\}\bigr)$, set $M' := M_1 \cup \{(v, s^*)\}$, and set $\psi'(s^*) := v$. Otherwise set $M' := M_1$.
3. **$\psi$ cleanup:** Restrict $\psi$ to $\mathrm{Ran}(M') \cup A_{\nu'}$ (preserving $\psi'(s^*) = v$ if Step 2 ran, and $\psi'(s) = v$ if Rule 2c ran and $(v, s) \in M'$).

#### Verification of All Invariants at $\nu'$

- **Monotonicity of $F$ and immutability of $\psi$ on $A$:** By Lemma 3.1(2), $F_\nu \subseteq F_{\nu'}$. Crucially, for any stone $s \in A_{\nu'}$ that was already in $A_\nu$: neither Rule 2c (requires $s \notin A_\nu$) nor Step 2 (picks $s^* \notin A_{\nu'}$) can assign or overwrite $\psi(s)$, and Step 3 retains $\psi(s)$ if $s \in \mathrm{Dom}(\psi_\nu)$. Thus **for every $s \in A_\nu \cap A_{\nu'}$, $\psi'(s) = \psi(s)$ (including both undefined)**.
- **(I1):** $\tau$ changes only in Rule 1 (at most one base variable per $r$-query, decreasing depth by at most $1$). Holds.
- **(I2a):** If $\bar{q}_{u, t} \in C_{\nu'}$ and $t \notin F_{\nu'}$: if $\bar{q}_{u, t} \in C_\nu$, then $t \notin F_\nu$ so $(u, t) \in M$ at $\nu$ and Step 1 keeps $(u, t) \in M'$. If $\bar{q}_{u, t}$ is newly added ($y = q_{u, t}, b = 1$), then Rule 2b cannot have triggered (since $t \notin F_{\nu'} \supseteq F_\nu$), so either Rule 2a ($(u, t) \in M$) or Rule 2c (adds $(u, t)$ to $M$) triggered, and Step 1 keeps $(u, t) \in M'$. Holds.
- **(I2b):** Take $s \in R_{\nu'}^{\mathrm{mem}} \cap \mathrm{Dom}(\psi')$. Note $s \in A_{\nu'}$, so Step 2 did not create $\psi'(s)$. If $y = r_s$ was just queried, then $s \in \mathrm{Dom}(\psi_\nu)$ with $\psi'(s) = \psi(s)$, and Rule 1 ensured $\tau(x_{\psi(s)}) = \sigma'(r_s)$. If $r_s$ was already in $\mathrm{vars}(C_\nu)$, then $s \in R_\nu^{\mathrm{mem}} \subseteq A_\nu$, so Rule 2c did not create $\psi'(s)$; hence $s \in \mathrm{Dom}(\psi_\nu)$ with $\psi'(s) = \psi(s)$ and $\tau(x_{\psi(s)}) = \sigma(r_s) = \sigma'(r_s)$. Holds.
- **(I2c), (I2d), (I2e):** Step 1 and Step 2 enforce (I2c) and the retention condition of (I2d); Step 3 enforces (I2e). For $q_{u, t} \notin C_{\nu'}$ when $(u, t) \in M'$: if $(u, t) \in M$ at $\nu$, then $q_{u, t} \notin C_\nu$, and if $y = q_{u, t}$ is queried then Rule 2a answers $1$ (adding $\bar{q}_{u, t}$, not $q_{u, t}$); if $(u, t)$ is added in Rule 2c, $b = 1$ adds $\bar{q}_{u, t}$; if $(u, t) = (v, s^*)$ is added in Step 2, $s^*$ was chosen with $q_{v, s^*} \notin C_{\nu'}$. Holds.
- **(I2p):** Consider any $\bar{p} \in C_{\nu'}$ whose free stone indices are all outside $F_{\nu'}$ (hence all outside $F_\nu$).
  - If $\bar{p}$ was already in $C_\nu$, all its free stone indices lie in $A_\nu \cap A_{\nu'}$, so their $\psi$-values are unchanged and (I2p) persists.
  - If $\bar{p}$ is newly added ($y = p$, answered $1$), then since no free stone of $p$ is in $F_\nu$, Rule P0 did not trigger, so Rule P1 must have triggered, verifying the $\psi$-condition at $\nu$. Every free stone of $p$ is in $A_{\nu'}$, so Step 3 retains its $\psi$-value at $\nu'$. Holds.
- **(I2q):** Consider any positive literal $p \in C_{\nu'}$ (say $p = p_{a, b, c'}$; the cases $p_{1,1,c'}$ and $p_{a,a,n}$ are identical).
  - If $p$ was newly added ($y = p$, answered $0$ by Rule P2): Rule P0 did not trigger, so **no** free stone of $p$ lies in $F_\nu$; and Rule P1 did not trigger, so for every compatible non-source triangle $(v_L, v_R, v)$, at least one free pair $(w, s)$ among $(v_L, a), (v_R, b), (v, c')$ has $\psi(s) \neq w$ at $\nu$. Since $s \notin F_\nu$, the contrapositive of (I2a) gives $\bar{q}_{w, s} \notin C_\nu$ (and hence $\bar{q}_{w, s} \notin C_{\nu'}$, since $y = p \neq q_{w, s}$). Moreover $s \in A_{\nu'}$, so $\psi'(s) = \psi(s) \neq w$ (Step 2 never picks $s \in A_{\nu'}$).
  - If $p$ was already in $C_\nu$: let $(w, s)$ be the witness free pair at $\nu$ with $\psi(s) \neq w$ and $\bar{q}_{w, s} \notin C_\nu$. Because $p \in C_\nu \cap C_{\nu'}$, we have $s \in A_\nu \cap A_{\nu'}$, so $\psi'(s) = \psi(s) \neq w$. Could $\bar{q}_{w, s}$ enter $C_{\nu'}$? Only if $y = q_{w, s}$ and the adversary answered $1$. Check Rule 2 for $q_{w, s}$: $(w, s) \notin M$ (since $\psi(s) \neq w$), and $s \in A_\nu$ blocks both Rule 2b and Rule 2c; hence Rule 2d MUST trigger and answer $0$, so $\bar{q}_{w, s} \notin C_{\nu'}$. Holds!

#### Contradiction at a Leaf $\ell$

Since $\pi'$ is a finite DAG, the walk must reach a leaf $\ell$ labeled by an axiom clause $C_\ell \in F'$. Check every clause family of Lemma 5.1:
- **(4.1')** $\bigvee_{s \in N_H(v)} q_{v, s}$: since $|N_H(v)| \ge 4c - 3 \ge c$, (I2c) gives $(v, s^*) \in M$ for some $s^* \in N_H(v)$, contradicting $q_{v, s^*} \notin C_\ell$ from (I2d).
- **(4.2'), (4.3'), (4.4')**: each contains a positive $p$-literal together with all free $\bar{q}_{w, s}$ literals of a source, sink, or compatible triangle, directly contradicting **(I2q)(1)–(3)**.
- **(4.5')** $\bar{p}_{1, 1, c'} \lor \bar{r}_{c'}$: $\bar{r}_{c'} \in C_\ell$ gives $c' \in R_\ell^{\mathrm{mem}}$ (hence $c' \notin F_\ell$) and $\sigma(r_{c'}) = 1$. By (I2p)(1), $v := \psi(c') \in \mathrm{Sources}(\mathrm{Pyr}_d) \setminus U$; by (I2b), $\tau(x_v) = 1$, falsifying $\bar{x}_v \in \mathrm{Peb}(\mathrm{Pyr}_d, U)$, contradicting (I1).
- **(4.6')** $\bar{p}_{a, a, n} \lor r_a$: $r_a \in C_\ell$ gives $a \in R_\ell^{\mathrm{mem}}$ ($a \notin F_\ell$) and $\sigma(r_a) = 0$. By (I2p)(2), $\psi(a) = (1, 1)$; by (I2b), $\tau(x_{(1,1)}) = 0$, falsifying $x_{(1,1)} \in \mathrm{Peb}(\mathrm{Pyr}_d, U)$, contradicting (I1).
- **(4.7')** $\bigl(\bigvee_{x \in \{a, b\} \cap S_{\mathrm{free}}} r_x\bigr) \lor \bar{p}_{a, b, c'} \lor \bar{r}_{c'}$: every free stone among $\{a, b, c'\}$ has its $r$-literal in $C_\ell$, hence lies in $R_\ell^{\mathrm{mem}}$ (so $\{a, b, c'\} \cap F_\ell = \emptyset$), with $\sigma(r_{c'}) = 1$ and $\sigma(r_x) = 0$ for $x \in \{a, b\} \cap S_{\mathrm{free}}$. By (I2p)(3), $v := \psi(c')$ is a non-source with children $v_L, v_R$ such that each child $u \notin U$ is mapped by $\psi$ from the corresponding free stone in $\{a, b\}$, and each child $u \in U$ corresponds to an index in $S_R$. By (I2b), $\tau(x_v) = 1$ and $\tau(x_u) = 0$ for every $u \in \{v_L, v_R\} \setminus U$, falsifying the clause $C_v \in \mathrm{Peb}(\mathrm{Pyr}_d, U)$, contradicting (I1).

No axiom leaf can be reached, a contradiction. Hence $\pi'$ must contain a $c$-complex clause. $\blacksquare$

---

## 7. Proof of Theorem 1 and Corollary 2

*Proof of Theorem 1.*
If $d < 2^{45}$, then $\lfloor d / 2^{45} \rfloor = 0$ and $2^{\lfloor d / 2^{45} \rfloor} = 1$; since $\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r})$ contains no empty clause, every refutation has size $\ge 3 > 1$.

Now assume $d \ge 2^{45}$ and $n \ge \lfloor d / 16 \rfloor + 2$, and suppose for contradiction that $\pi$ is a regular resolution refutation of $\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r})$ with $|\pi| < 2^{\lfloor d / 2^{45} \rfloor} \le 2^{d / 2^{45}}$. Apply the deterministic restriction $\rho_0$ of Section 5.1; by Lemma 3.1(1), $\pi_0 := \pi|_{\rho_0}$ is a regular resolution refutation of $F_0$ of size $|\pi_0| \le |\pi| < 2^{d / 2^{45}}$.

Sample the random restriction $\rho_1$ of Section 5.2 with $M = \lfloor d / 16 \rfloor \ge 2^{41}$, $c = \lfloor M / 48 \rfloor \ge 2^{35}$, $p_0 = 2^{-24}$, and define four bad events:
1. $\mathcal{F}_1 := \overline{\mathcal{E}_{\mathrm{bal}}}$ ($|S_R| \notin [M/4, M/2]$ or $|S_{\mathrm{free}}| \notin [M/4, M/2]$). By Lemma 5.3(1), since $(2048/2187)^{11} < 1/2$, $(8/9)^6 < 1/2$, and $M/4 \ge 2^{39} > 11 \cdot 20$,
   $$\Pr[\mathcal{F}_1] \le 2\left(\frac{2048}{2187}\right)^{M/4} + 2\left(\frac{8}{9}\right)^{M/2} < 2 \cdot 2^{-20} + 2 \cdot 2^{-20} < \frac{1}{1000}.$$
2. $\mathcal{F}_2 := \{\mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U)) \le d / 24\}$. By Lemma 4.4 (as $d \ge 2^{45} \ge 60$),
   $$\Pr[\mathcal{F}_2] < \frac{1}{10}.$$
3. $\mathcal{F}_3 := \{\mathcal{E}_{\mathrm{bal}} \;\land\; \exists v \in \mathrm{Pyr}_d \setminus U,\; |N_H(v)| < 3 |S_{\mathrm{free}}| / 8\}$. Conditioned on $|S_{\mathrm{free}}| = m \ge M / 4$, each $|N_H(v)| \sim \mathrm{Bin}(m, 1/2)$, so by Lemma 5.3(2) and a union bound over $|\mathrm{Pyr}_d| = \binom{d+1}{2} \le d^2$, using $(4/5)^4 = 256/625 < 1/2$ and $M/32 \ge d/1024$ (so $k := \lfloor d / 4096 \rfloor \ge 2^{33} \ge 100$ and $d \le 8192 k = 2^{13} k$, while $k^2 2^{-k}$ is strictly decreasing for $k \ge 100$ since $(k+1)^2/(2k^2) < 1$):
   $$\Pr[\mathcal{F}_3] \le d^2 \left(\frac{4}{5}\right)^{M / 32} \le d^2 \cdot 2^{-k} \le 2^{26} k^2 2^{-k} \le 2^{26} \cdot 100^2 \cdot 2^{-100} < \frac{1}{1000}.$$
4. $\mathcal{F}_4 := \{\mathcal{E}_{\mathrm{bal}} \;\land\; \exists C \in \pi_0 : C|_{\rho_1} \neq 1 \text{ and } C|_{\rho_1} \text{ is } c\text{-complex}\}$. By Lemma 5.4 and a union bound over all $|\pi_0| < 2^{d / 2^{45}}$ clauses of $\pi_0$,
   $$\Pr[\mathcal{F}_4] < 2^{d / 2^{45}} \cdot 2 \cdot 2^{-d / 2^{42}} = 2 \cdot 2^{-7 d / 2^{45}} \le 2 \cdot 2^{-7} = \frac{1}{64}.$$

Therefore
$$\Pr[\mathcal{F}_1 \cup \mathcal{F}_2 \cup \mathcal{F}_3 \cup \mathcal{F}_4] < \frac{1}{1000} + \frac{1}{10} + \frac{1}{1000} + \frac{1}{64} < \frac{1}{5} < 1.$$
Hence there exists a realization of $\rho_1$ avoiding all four bad events. For this realization:
- $|S_R| \ge M/4 \ge 2$, and $m = |S_{\mathrm{free}}| \in [M/4, M/2]$ satisfies $m \le M/2 \le d/32 < d/24 < \mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U))$;
- every $v \in \mathrm{Pyr}_d \setminus U$ satisfies $|N_H(v)| \ge \frac{3}{8} m \ge \frac{3}{8} \cdot 12c = \frac{9}{2} c > 4c - 3$ (as $c = \lfloor M/48 \rfloor \le m / 12$);
- by Lemma 3.1(1) and $\overline{\mathcal{F}_4}$, $\pi' := \pi_0|_{\rho_1}$ is a regular resolution refutation of $F' = F_0|_{\rho_1}$ containing **no** $c$-complex clause (every clause $C'$ of $\pi'$ is a subclause of $C|_{\rho_1}$ for some $C \in \pi_0$ with $C|_{\rho_1} \neq 1$, and any subclause of a non-$c$-complex clause is non-$c$-complex).

This directly contradicts Lemma 6.1. Therefore $|\pi| \ge 2^{\lfloor d / 2^{45} \rfloor}$.

Finally, in BEGJ00's parameter setting $n = \binom{d+1}{2} d^{28} + 2$ ($d = \Theta(n^{1/30})$), the condition $n \ge \lfloor d / 16 \rfloor + 2$ holds for every $d \ge 1$, giving $|\pi| \ge 2^{\lfloor d / 2^{45} \rfloor} = 2^{\Omega(n^{1/30})}$. $\blacksquare$

*Proof of Corollary 2 ($\mathrm{Stone}(\mathrm{Pyr}_d, [m])$).*
The formula $\mathrm{Stone}(\mathrm{Pyr}_d, [m])$ is obtained from $\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r})$ by resolving out all $p$-variables (under $P_{v, a} \leftrightarrow q_{v, a}$, $R_a \leftrightarrow \bar{r}_a$). Given any regular resolution refutation $\pi$ of $\mathrm{Stone}(\mathrm{Pyr}_d, [m])$ with $m \ge M := \lfloor d / 16 \rfloor$, first restrict $q_{v, s} := 0$ for all $s > M$, obtaining a regular refutation of $\mathrm{Stone}(\mathrm{Pyr}_d, [M])$ of size $\le |\pi|$. Now apply the exact same proof as Theorem 1 (Sections 5.2, 6, and 7) omitting all $p$-variables: under $\rho_1$ (steps 1, 3, 4), $\mathrm{Stone}(\mathrm{Pyr}_d, [M])|_{\rho_1}$ is the sparse decorated stone formula $\mathrm{Stone}(\mathrm{Pyr}_d, U, S_{\mathrm{free}}, E_{\mathrm{rem}})$; in Lemma 5.4, Case 1 simplifies to $|T_1| \ge c$ (only $r_s^\pm$ literals, survival $\le (2/3)^c$), while Cases 2 and 3 are unchanged; and in Lemma 6.1, Rule 3 and (I2p)/(I2q) are omitted, $A_\nu = R_\nu^{\mathrm{mem}}$, and every source/sink/induction axiom leaf directly contains $r_s$ for every stone occurring in it, contradicting (I1) via (I2a)–(I2b). Hence $|\pi| \ge 2^{\lfloor d / 2^{45} \rfloor} = 2^{\Omega(d)}$. $\blacksquare$
