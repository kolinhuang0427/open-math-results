# Proof: Strongly Connected Component Size Thresholds for the Guarding Game

Reference: R. Šámal and T. Valla, *"The guarding game is E-complete"*, *Theoretical Computer Science* 521:92–106 (2014), `arXiv:1112.6140` (`cops.tex`).

## Conventions and Game Model

Let $G = (V, E)$ be a finite directed graph (an undirected graph is represented by replacing each undirected edge with two opposing directed edges; connected components then coincide with strongly connected components). Let $V_C \subset V$ be the cop-region, $V_R = V \setminus V_C$ the robber-region, and $c \ge 0$ the number of indistinguishable cops. For $v \in V$, let $N^+(v) := \{v\} \cup \{w \in V : (v, w) \in E\}$ denote the closed out-neighborhood (reflecting that any pawn may stay put, `cops.tex` L156–157), and for $r \in V_R$ let $T(r) := N^+(r) \cap V_C$ be the set of cop-region vertices threatened by Robber at $r$. A cop placement is a tuple $\vec p = (p_1, \dots, p_c) \in V_C^c$; it *covers* $T(r)$ if $T(r) \subseteq \{p_1, \dots, p_c\}$. Move legality from $\vec p$ to $\vec q \in V_C^c$ means $q_j \in N^+(p_j) \cap V_C$ for all $1 \le j \le c$.

Write $\mathrm{SCC}(H)$ for the maximum size of a strongly connected component of a directed graph $H$. Notice that if $c \ge |V_C|$, Cops win immediately by placing one cop on every vertex of $V_C$ and staying put; hence in Theorem 1 we may assume $c < |V_C| \le |V|$ (if $V_C = \emptyset$, Robber never wins). Also, in the game of `cops.tex` L152–164, Robber places on $r \in V_R$ (Turn 1), Cops place $\vec p \in V_C^c$ (Turn 2), then Robber moves first (Turn 3), etc.

**Blocker and 1-move Forcer gadgets (all SCC-size $1$):**
- $\mathrm{BLOCK}(u, S)$ (`cops.tex` L586–595): for $u \in V_R$ and $S \subseteq V_C$, add a new vertex $p_{u,S} \in V_R$ and a new vertex $q_{u,S} \in V_C$ with edges $(u, p_{u,S})$, $(p_{u,S}, q_{u,S})$, and $(s, q_{u,S})$ for all $s \in S$.
  - *Property (B):* When Robber stands at $u$ (Robber's turn) and Cops are at $\vec p$ with no cop at $q_{u,S}$ or in $S$ (more precisely, no cop can move to $q_{u,S}$ in one step), Robber moves $u \to p_{u,S}$ and on the next turn enters $q_{u,S}$ and wins. Conversely, if some cop is in $S$, that cop moves to $q_{u,S}$ and traps Robber at $p_{u,S}$ forever (since $p_{u,S}$ has no other out-neighbor). Neither $p_{u,S}$ nor $q_{u,S}$ lies on any directed cycle, so each is an SCC of size $1$.
- $\mathrm{FORCE}_1(S, \{V_1, \dots, V_k\})$ (linear-size 1-move enforcer): for $S \subseteq V_R$ and subsets $V_1, \dots, V_k \subseteq V_C$, add a new vertex $f \in V_R$ and new vertices $q_1, \dots, q_k \in V_C$, with edges $(u, f)$ for all $u \in S$, $(f, q_i)$ for all $1 \le i \le k$, and $(v, q_i)$ for all $v \in V_i$.
  - *Property (F1):* When Robber stands at $u \in S$ (Robber's turn), if there is some $i$ such that no cop lies in $V_i \cup \{q_i\}$, then Robber moves $u \to f$ and enters $q_i$ on the next turn, winning. Even better: if the sets $V_i \cup \{q_i\}$ are pairwise disjoint, then surviving $u \to f$ requires at least one distinct cop in each $V_i \cup \{q_i\}$. Conversely, if there is an injective assignment of cops to $V_1 \cup \{q_1\}, \dots, V_k \cup \{q_k\}$, those cops move to $q_1, \dots, q_k$ and trap Robber at $f$ forever. All new vertices have SCC size $1$.
- *Anti-parking double forcer:* For any family $\{V_i\}$ of pairwise disjoint sets in $V_C$, deploying *two* copies $\mathrm{FORCE}_1(S, \{V_i\})$ (with sinks $q_i$) and $\mathrm{FORCE}_1(S, \{V_i\})$ (with sinks $q'_i$, having no outgoing edges) ensures that no cop may sit in any sink $q_i$ or $q'_i$ on Robber's turn from $S$: if a cop sits at $q_i$ (leaving $V_i$ short of a cop), Robber enters the second forcer and reaches $q'_i$ in one move! Thus every $V_i$ itself must contain a cop whenever Robber is in $S$ (Robber's turn).

---

## Theorem 1 ($\mathrm{SCC}(G[V_C]) \le 2 \implies \mathsf{PSPACE}$-complete)

**Statement.** *Let `Guard[SCC_C ≤ 2]` be the guarding decision problem restricted to instances $(G, V_C, c)$ where every strongly connected component of $G[V_C]$ has size at most $2$ (with no restriction on $G[V_R]$). Then `Guard[SCC_C ≤ 2]` lies in $\mathsf{PSPACE}$ for both directed and undirected graphs. For directed graphs, `Guard[SCC_C ≤ 2]` (and in particular `Guard[SCC ≤ 2]`) is $\mathsf{PSPACE}$-complete.*

**Proof.**
*Hardness.* Every DAG has $\mathrm{SCC}(G) \le 1 \le 2$, and Fomin et al. (*Algorithmica* 61(4):839–856, 2011; cited in `cops.tex` L132–134) proved `Guard` is $\mathsf{PSPACE}$-complete on DAGs.

*Membership in $\mathsf{PSPACE}$.* We prove that for any instance $(G, V_C, c)$ with $\mathrm{SCC}(G[V_C]) \le 2$ and $0 \le c < |V_C|$, Robber wins if and only if Robber has a strategy winning within at most
$$B := 1 + \bigl(1 + c(|V_C| - 1)\bigr)\,|V_R| \le |V|^3$$
Robber moves (at most $2B$ plies; if $c = 0$, $B = 1 + |V_R|$). Note that deciding whether Robber wins in at most $B$ moves is trivially in $\mathsf{APTIME} = \mathsf{PSPACE}$: an alternating Turing machine simulates Turn 1 (existential choice of $r \in V_R$), Turn 2 (universal choice of $\vec p \in V_C^c$), and up to $B$ alternating rounds (existential choice of $r' \in N^+(r) \setminus \{p_1, \dots, p_c\}$, accepting immediately if $r' \in V_C$; universal choice of $\vec q \in \prod_{j=1}^c (N^+(p_j) \cap V_C)$), rejecting if Robber has not entered $V_C$ after $B$ moves. Since $B \le |V|^3$ and each move uses $O(|V| \log |V|)$ bits, this runs in alternating polynomial time.

To prove the round bound $B$, fix a topological ordering $R_1, R_2, \dots, R_m$ of the SCCs of $G[V_R]$ (so every edge in $G[V_R]$ from $R_a$ goes to $R_b$ with $b \ge a$), and a topological ordering $C_1, C_2, \dots, C_\ell$ of the SCCs of $G[V_C]$ (so every edge in $G[V_C]$ from $C_i$ goes to $C_j$ with $j \ge i$). For each cop-SCC tuple $\vec K_C = (K_1, \dots, K_c)$ (where each $K_j \in \{C_1, \dots, C_\ell\}$), write $\vec p \in \vec K_C$ if $p_j \in K_j$ for all $j$, and write $\vec K'_C \succ \vec K_C$ if $K'_j \succeq K_j$ in the topological order for all $j$ and $K'_j \succ K_j$ for at least one $j$. Define:
- $\phi(\vec K_C) := \sum_{j=1}^c (\ell - \mathrm{idx}(K_j)) \in \{0, \dots, c(\ell - 1)\}$ (where $\ell \le |V_C|$; note $\vec K'_C \succ \vec K_C \implies \phi(\vec K'_C) \le \phi(\vec K_C) - 1$),
- $\mathrm{rem}(R_a) := \sum_{b=a}^m |R_b| \in \{|R_a|, \dots, |V_R|\}$ (note $b > a \implies \mathrm{rem}(R_b) \le \mathrm{rem}(R_a) - |R_a|$).

**Key observation (diameter $1$ of cop SCCs).** Because every SCC $K$ of $G[V_C]$ has $|K| \le 2$ and every vertex has a self-loop in $N^+$, for every $u, v \in K$ we have $v \in N^+(u)$ (if $|K| = 1$, $u = v$; if $|K| = 2$, strong connectivity gives both directed edges). Hence for any two placements $\vec p, \vec q \in \vec K_C$, the move $\vec p \to \vec q$ is *always* legal, independent of $\vec p$.

We classify all game states $(r, \vec p)$ with $r \in R_a$ and $\vec p \in \vec K_C$ by reverse induction on the pair $(\phi(\vec K_C), \mathrm{rem}(R_a))$ in lexicographic order. Let:
- $W^{\mathrm{C}}(R_a, \vec K_C)$ be the set of states $(r, \vec p) \in R_a \times \vec K_C$ from which Robber wins with **Cops to move** (i.e., Robber has just landed on $r$, and Cops are currently at $\vec p$);
- $W^{\mathrm{R}}(R_a, \vec K_C)$ be the set of states $(r, \vec p) \in R_a \times \vec K_C$ from which Robber wins with **Robber to move**.

By the inductive hypothesis, $W^{\mathrm{C}}(R_b, \vec K_C)$ is known for all $b > a$, and $W^{\mathrm{C}}(R_a, \vec K'_C)$ (hence also $W^{\mathrm{R}}(R_a, \vec K'_C)$) is known for all $\vec K'_C \succ \vec K_C$. Explicitly, for any $(r, \vec q) \in R_a \times \vec K'_C$ with $\vec K'_C \succ \vec K_C$,
$$(r, \vec q) \in W^{\mathrm{R}}(R_a, \vec K'_C) \iff \exists r' \in N^+(r):\; \bigl(r' \in V_C \setminus \{q_1,\dots,q_c\}\bigr) \lor \bigl(r' \in R_b\ (b \ge a) \land (r', \vec q) \in W^{\mathrm{C}}(R_b, \vec K'_C)\bigr).$$
(Note $N^+(r)$ contains no vertices of $R_b$ with $b < a$.)

Now fix $(R_a, \vec K_C)$. For each $r \in R_a$, partition $\{r\} \times \vec K_C$ into:
- $S(r) := \{(r, \vec p) \in \{r\} \times \vec K_C : \exists \vec K'_C \succ \vec K_C,\; \exists \vec q \in \vec K'_C \text{ legally reachable from } \vec p \text{ covering } T(r) \text{ with } (r, \vec q) \notin W^{\mathrm{R}}(R_a, \vec K'_C)\}$,
- $U(r) := (\{r\} \times \vec K_C) \setminus S(r)$.

Let $M(r) := \{\vec q \in \vec K_C : \vec q \text{ covers } T(r)\}$ (the set of staying moves of Cops; by the Key Observation, $M(r)$ is legally reachable from *every* $\vec p \in \vec K_C$). Define an increasing sequence of subsets $W_0 \subseteq W_1 \subseteq \cdots \subseteq R_a \times \vec K_C$ by $W_0 := \emptyset$ and, for $t \ge 1$, letting $(r, \vec p) \in W_t$ iff $(r, \vec p) \in U(r)$ and for every $\vec q \in M(r)$,
$$\bigl(\exists r' \in N^+(r) \cap R_b\ (b > a):\ (r', \vec q) \in W^{\mathrm{C}}(R_b, \vec K_C)\bigr) \;\lor\; \bigl(\exists r' \in N^+(r) \cap R_a:\ (r', \vec q) \in W_{t-1}\bigr).$$

**Claim 1 (Convergence in $\le |R_a|$ rounds).** $W_{|R_a|+1} = W_{|R_a|}$.

*Proof of Claim 1.* For each $r \in R_a$ and every $t \ge 1$, the membership condition for $(r, \vec p) \in W_t$ given $(r, \vec p) \in U(r)$ does **not** depend on $\vec p$ at all (since $M(r)$ and the disjunction depend only on $r$ and $W_{t-1}$). Hence for every $r \in R_a$ and every $t \ge 1$, either $U(r) \subseteq W_t$ or $U(r) \cap W_t = \emptyset$. Therefore, setting $A_t := \{r \in R_a : U(r) \subseteq W_t \text{ and } U(r) \neq \emptyset\}$, we have $\emptyset = A_0 \subseteq A_1 \subseteq \cdots \subseteq R_a$. Whenever $W_t \supsetneq W_{t-1}$, we must have $A_t \supsetneq A_{t-1}$, which can happen at most $|R_a|$ times. Once $W_t = W_{t-1}$, the monotone operator has reached its least fixed point, so $W_{|R_a|+1} = W_{|R_a|}$. $\square$

**Claim 2 (Exact characterization & potential decrease).** $W^{\mathrm{C}}(R_a, \vec K_C) = W_{|R_a|}$. Moreover, defining $\mathrm{round}(r, \vec p) := \min\{t \ge 1 : (r, \vec p) \in W_t\} \in \{1, \dots, |R_a|\}$ and the potential
$$\Phi(r, \vec p) := \phi(\vec K_C)\cdot |V_R| + \bigl(\mathrm{rem}(R_a) - |R_a|\bigr) + \mathrm{round}(r, \vec p),$$
we have $1 \le \Phi(r, \vec p) \le \bigl(1 + c(\ell - 1)\bigr)|V_R|$, and from any $(r, \vec p) \in W_{|R_a|}$ (Cops to move), after any legal move of Cops, Robber either enters $V_C$ immediately on the next move or moves to a state $(r', \vec q) \in W^{\mathrm{C}}$ with $\Phi(r', \vec q) \le \Phi(r, \vec p) - 1$.

*Proof of Claim 2.*
- *Cop-win outside $W_{|R_a|}$:* Let $(r, \vec p) \in (R_a \times \vec K_C) \setminus W_{|R_a|}$. Either $(r, \vec p) \in S(r)$, so Cops move legally to some $\vec q \in \vec K'_C \succ \vec K_C$ covering $T(r)$ with $(r, \vec q) \notin W^{\mathrm{R}}(R_a, \vec K'_C)$ (winning by induction on $\phi$), or $(r, \vec p) \in U(r) \setminus W_{|R_a|+1}$ (by Claim 1), so there exists $\vec q \in M(r)$ (legally reachable from $\vec p$ by the Key Observation, and covering $T(r)$) such that for every $r' \in N^+(r)$: $r' \notin V_C \setminus \{q_1, \dots, q_c\}$; if $r' \in R_b$ ($b > a$) then $(r', \vec q) \notin W^{\mathrm{C}}(R_b, \vec K_C)$ (winning by induction on $\mathrm{rem}$); and if $r' \in R_a$ then $(r', \vec q) \notin W_{|R_a|}$. Following this strategy indefinitely keeps Robber out of $V_C$.
- *Robber-win inside $W_{|R_a|}$ with $\Phi$-decrease:* Let $(r, \vec p) \in W_{|R_a|}$ with $\mathrm{round}(r, \vec p) = t \in \{1, \dots, |R_a|\}$, and let Cops make any legal move $\vec p \to \vec q$. If $\vec q$ fails to cover $T(r)$, Robber enters an uncovered vertex of $T(r) \subseteq V_C$ immediately. Otherwise $\vec q$ covers $T(r)$:
  1. If $\vec q \in \vec K'_C$ with $\vec K'_C \succ \vec K_C$: since $(r, \vec p) \in U(r)$, we have $(r, \vec q) \in W^{\mathrm{R}}(R_a, \vec K'_C)$. Thus either Robber enters $V_C \setminus \{q_1,\dots,q_c\}$ immediately, or Robber moves to some $r' \in R_b$ ($b \ge a$) with $(r', \vec q) \in W^{\mathrm{C}}(R_b, \vec K'_C)$. Since $\phi(\vec K'_C) \le \phi(\vec K_C) - 1$ and $\mathrm{rem}(R_b) - |R_b| + \mathrm{round}(r', \vec q) \le \mathrm{rem}(R_b) \le |V_R|$, we get
     $$\Phi(r', \vec q) \le (\phi(\vec K_C) - 1)|V_R| + |V_R| = \phi(\vec K_C)|V_R| < \phi(\vec K_C)|V_R| + (\mathrm{rem}(R_a) - |R_a|) + t = \Phi(r, \vec p).$$
  2. If $\vec q \in \vec K_C$: then $\vec q \in M(r)$. By definition of $W_t$, either Robber moves to $r' \in R_b$ ($b > a$) with $(r', \vec q) \in W^{\mathrm{C}}(R_b, \vec K_C)$, giving $\mathrm{rem}(R_b) - |R_b| + \mathrm{round}(r', \vec q) \le \mathrm{rem}(R_b) \le \mathrm{rem}(R_a) - |R_a| < \mathrm{rem}(R_a) - |R_a| + t$ and hence $\Phi(r', \vec q) \le \Phi(r, \vec p) - 1$; or Robber moves to $r' \in R_a$ with $(r', \vec q) \in W_{t-1}$, giving $\mathrm{round}(r', \vec q) \le t - 1$ and hence $\Phi(r', \vec q) \le \Phi(r, \vec p) - 1$. $\square$

In the full game, after Turn 1 (Robber places $r \in V_R$) and Turn 2 (Cops place $\vec p \in V_C^c$), if $(r, \vec p) \in W^{\mathrm{R}}$ then Robber either wins on Turn 3 (move 1) or moves to a state $(r', \vec p) \in W^{\mathrm{C}}$ with $\Phi(r', \vec p) \le (1 + c(\ell - 1))|V_R|$. By Claim 2, Robber then enters $V_C$ in at most $\Phi(r', \vec p)$ additional Robber moves, for a total of at most $1 + (1 + c(|V_C| - 1))|V_R| \le |V|^3$ Robber moves (since $c \le |V_C| - 1$, $1 + (1 + (|V_C|-1)^2)|V_R| \le |V|^3$ for all $|V| \ge 2$; for $|V_C| \le 1$ it is at most $1 + |V_R| \le |V|$). Conversely, if Robber cannot win in $B$ moves, then Cops win the infinite game. Thus `Guard[SCC_C ≤ 2]` $\in \mathsf{APTIME} = \mathsf{PSPACE}$. $\blacksquare$

*(Note: If `Guard[SCC ≤ 2]` were $\mathsf{E}$-complete under log-space reductions, then $\mathsf{E} \subseteq \mathsf{PSPACE}$, hence $\mathsf{E} \subsetneq \mathsf{PSPACE}$ by Book [1974], `cops.tex` L344–359.)*

---

## Theorem 2 ($\mathrm{SCC}(G[V_C]) \le 3 \implies \mathsf{E}$-complete)

**Statement.** *Directed `Guard` (without prescribed starting positions) restricted to instances $(G, V_C, c)$ with $\mathrm{SCC}(G[V_C]) \le 3$ is $\mathsf{E}$-complete under log-space reductions (with length order $n (\log n)^3$ from $\mathsf{E}$).*

**Proof.**
*Membership in $\mathsf{E}$.* Holds for all directed guarding games by Lemma `l:etime` (`cops.tex` L389–447).

*$\mathsf{E}$-hardness.* We give a log-space reduction of size $O((p + f) \log(p + f))$ vertices and edges (hence $O(|\mathcal{F}| (\log |\mathcal{F}|)^2)$ bits, composing with Theorem `t:stocha` `cops.tex` L479–482 of length order $n \log n$ to yield length order $n (\log n)^3$) from `FormSAT`: $\mathcal{F} = (\tau, F_R(C, R), F_C(C, R), \alpha)$, where $R$ and $C$ are disjoint finite variable sets, $p := |R \cup C|$, $F_R, F_C$ are 12-DNFs over $R \cup C$, $f := |F_R| + |F_C|$, and $\alpha$ is the initial assignment.

*Trivial edge cases (checked in log-space):* First check the $\tau$-dependent immediate-win conditions (`cops.tex` L465–468): if $\tau = 1$ and $F_C(\alpha) = 1$, output a constant-size cop-win graph with $\mathrm{SCC}(G[V_C]) \le 1$; if $\tau = 2$ and $F_R(\alpha) = 1$, output a constant-size robber-win graph with $\mathrm{SCC}(G[V_C]) \le 1$. Next drop contradictory clauses from $F_R$ and $F_C$. If a tautological clause remains in $F_R$ (possible only when $\tau = 1$ and $F_C(\alpha) = 0$), output a constant-size robber-win graph; if a tautological clause remains in $F_C$ (possible only when $\tau = 2$ and $F_R(\alpha) = 0$), output a constant-size cop-win graph. If $F_R$ is empty, output a constant-size cop-win graph. If $|C| = 0$, add one dummy variable $x_d \in C$ unused in $F_R, F_C$; if $|R| = 0$, add one dummy variable $y_d \in R$ unused in $F_R, F_C$. Now $|R| \ge 1$ and $|C| \ge 1$, so if $F_C$ is empty we add a single dummy unsatisfiable clause $\psi_\perp$ (with blockers on both $T_{x_0}$ and $F_{x_0}$ for $x_0 \in C$). Thus WLOG $|R| \ge 1$, $|C| \ge 1$, $|F_R| \ge 1$, $|F_C| \ge 1$, $F_R(\alpha) = 0$ if $\tau = 2$, and $F_C(\alpha) = 0$ if $\tau = 1$. Index $R = \{y_0, \dots, y_{|R|-1}\}$ and $C = \{x_0, \dots, x_{|C|-1}\}$. Let $L_R := \max(1, \lceil \log_2 |R| \rceil)$ and $L_C := \max(1, \lceil \log_2 |C| \rceil)$.

### Construction of $(G, V_C, c)$

**1. Cop-region components (every SCC has size $\le 3$):**
- **Variable cells ($\mathrm{SCC} = 3$):** For each $v \in R \cup C$, let $\mathrm{VAR}(v) := \{T_v, M_v, F_v\} \subseteq V_C$ with bidirectional edges $T_v \leftrightarrow M_v \leftrightarrow F_v$ (a path $P_3$ of length $2$; distance between $T_v$ and $F_v$ is $2$).
- **Cop-selector cells ($\mathrm{SCC} = 2$):** For each $d \in \{0, \dots, L_C - 1\}$, let $\mathrm{SEL}(d) := \{T_{S_d}, F_{S_d}\} \subseteq V_C$ with bidirectional edge $T_{S_d} \leftrightarrow F_{S_d}$.
- **Cop gates ($\mathrm{SCC} = 1$):** Add one shared vertex $a'' \in V_C$, and for each clause $\psi \in F_C$ add vertices $a_\psi, a'_\psi \in V_C$ with directed edges $(a_\psi, a'_\psi)$ and $(a'_\psi, a'')$. *(Crucial: no edge returns from $a''$ to $a_\psi$, so $\{a_\psi, a'_\psi, a''\}$ is acyclic!)*

**2. Robber-region backbone:**
- Vertices $V_{\mathrm{base}} := \{r_{\mathrm{init}}, \mathrm{RM}, \mathrm{RT}, \mathrm{CM}, \mathrm{RW}, \mathrm{CT}\} \cup \{Sw_y^0, Sw_y^1, RT_y^0, RT_y^1 : y \in R\} \subseteq V_R$.
- Edges:
  - $(\mathrm{RM}, \mathrm{RT}), (\mathrm{RT}, \mathrm{CM}), (\mathrm{CM}, \mathrm{RW}), (\mathrm{RW}, \mathrm{CT}), (\mathrm{CT}, \mathrm{RM})$;
  - For each $y \in R$ and $b \in \{0, 1\}$: $(\mathrm{RM}, Sw_y^b), (Sw_y^b, RT_y^b), (RT_y^b, \mathrm{RT})$;
  - $(r_{\mathrm{init}}, \mathrm{RM})$ if $\tau = 1$, or $(r_{\mathrm{init}}, \mathrm{CM})$ if $\tau = 2$.
- Set $S_{\mathrm{all}} := \{\mathrm{RM}, \mathrm{RT}, \mathrm{CM}, \mathrm{RW}, \mathrm{CT}\} \cup \{Sw_y^b, RT_y^b : y \in R, b \in \{0, 1\}\}$ and $S_1 := S_{\mathrm{all}} \setminus \{\mathrm{CT}\}$, $S_2 := S_{\mathrm{all}} \setminus \{\mathrm{CM}\} \setminus \{Sw_y^b, RT_y^b : y \in R, b \in \{0, 1\}\} = \{\mathrm{RM}, \mathrm{RT}, \mathrm{RW}, \mathrm{CT}\}$.

**3. Enforcers, switches, and gates (all new vertices have SCC size $1$):**
- **Double 1-move enforcers** (recall each adds sinks $q$ and $q'$ with no outgoing edges):
  - *Variable lock:* $\mathrm{FORCE}_1(S_2 \cup \{r_{\mathrm{init}}\}, \{\{T_v, F_v\} : v \in R \cup C\})$ (two copies).
  - *Robber-turn variable lock (exempting $y$):* For each $d \in \{0, \dots, L_R - 1\}$ and $u \in \{0, 1\}$, add two copies of $\mathrm{FORCE}_1(\{Sw_{y_k}^b, RT_{y_k}^b : k[d] = 1 - u, b \in \{0, 1\}\}, \{\{T_{y_j}, F_{y_j}\} : j[d] = u\})$, plus two copies of $\mathrm{FORCE}_1(\{Sw_y^b, RT_y^b : y \in R, b \in \{0, 1\}\}, \{\{T_x, F_x\} : x \in C\})$. (Thus from $Sw_{y_k}^b$ or $RT_{y_k}^b$, every $v \in (R \cup C) \setminus \{y_k\}$ is locked in $\{T_v, F_v\}$, using $O(p \log p)$ edges!)
  - *Cop-turn $R$-lock:* Two copies of $\mathrm{FORCE}_1(\{\mathrm{CM}\}, \{\{T_y, F_y\} : y \in R\})$.
  - *Selector lock:* Two copies of $\mathrm{FORCE}_1(S_{\mathrm{all}} \cup \{r_{\mathrm{init}}\}, \{\{T_{S_d}, F_{S_d}\} : 0 \le d < L_C\})$.
  - *Arnold lock:* Two copies of $\mathrm{FORCE}_1(S_1, \{\{a_\psi, a''\} : \psi \in F_C\})$.
  - *Initial pinning at $r_{\mathrm{init}}$:* Two copies of $\mathrm{FORCE}_1(\{r_{\mathrm{init}}\}, \{\{\alpha_{\mathrm{vtx}}(v)\} : v \in R \cup C\} \cup \{\{a_\psi\} : \psi \in F_C\})$, where $\alpha_{\mathrm{vtx}}(v) = T_v$ if $\alpha(v) = 1$ and $F_v$ if $\alpha(v) = 0$.
- **Robber switches:** For each $y \in R$:
  - $\mathrm{BLOCK}(Sw_y^0, \{M_y, F_y\})$ and $\mathrm{BLOCK}(RT_y^0, \{F_y\})$;
  - $\mathrm{BLOCK}(Sw_y^1, \{M_y, T_y\})$ and $\mathrm{BLOCK}(RT_y^1, \{T_y\})$.
- **Cop switch at $\mathrm{CM}$ (at most one $x \in C$ leaves $\{T_x, F_x\}$):** For each $j \in \{0, \dots, |C|-1\}$ and each $d \in \{0, \dots, L_C - 1\}$:
  - if $j[d] = 1$, add $\mathrm{BLOCK}(\mathrm{CM}, \{T_{S_d}, T_{x_j}, F_{x_j}\})$;
  - if $j[d] = 0$, add $\mathrm{BLOCK}(\mathrm{CM}, \{F_{S_d}, T_{x_j}, F_{x_j}\})$.
- **Robber gates ($\mathrm{ROBG}(\varphi)$):** For each clause $\varphi \in F_R$, let $V_\varphi := \{T_v : \neg v \in \varphi\} \cup \{F_v : v \in \varphi\}$ and add $\mathrm{BLOCK}(\mathrm{RT}, V_\varphi \cup \{a''\})$.
- **Cop gates ($\mathrm{COPG}(\psi)$):** For each clause $\psi \in F_C$ and each literal $\ell \in \psi$, add $\mathrm{BLOCK}(\mathrm{CT}, \{\mathrm{lit}(\ell), a_\psi, a''\})$, where $\mathrm{lit}(v) = T_v$ and $\mathrm{lit}(\neg v) = F_v$.

**4. Number of cops:** $c := |R \cup C| + |F_C| + L_C$.

*(Wait: note that the two copies of `FORCE_1` for the variable lock, selector lock, Arnold lock, and initial pinning share zero sinks, so each component $V_i$ has strictly disjoint sinks across the two copies; for `ROBG` and `COPG`, the blockers share the edge from $a''$ to their $q$-sinks, which is intended since one cop at $a''$ covers all $q$-sinks of `ROBG` and `COPG` simultaneously! Also, for `Arnold lock`, $a''$ has an edge to both $q_{a_\psi}$ and $q'_{a_\psi}$ for all $\psi \in F_C$: total $2|F_C| = O(f)$ edges.)*

### Correctness

1. **SCC size:** Every vertex added in step 3 has SCC size $1$ (no directed path leaves $V_C$ back to $V_R$, no sink $q$ has outgoing edges, and no $p_{u,S}$ or $f$ has incoming edges from $V_C$). The components of $G[V_C]$ are $\mathrm{VAR}(v)$ (size $3$), $\mathrm{SEL}(d)$ (size $2$), and $\{a_\psi, a'_\psi, a''\}$ (acyclic, size $1$). Hence $\mathrm{SCC}(G[V_C]) \le 3$.
2. **Size & log-space:** Vertices and edges total $O((p + f) \log p)$ (with $L_R, L_C \le \lceil \log_2 p \rceil + 1$): variable cells $O(p)$, selectors $O(\log p)$, cop gates $O(f)$, double enforcers $O((p + f) \log p)$, switches $O(p \log p)$, `ROBG` and `COPG` $O(f)$ (since clauses are 12-DNF). Encoding takes $O((p + f) (\log(p + f))^2) = O(|\mathcal{F}| (\log |\mathcal{F}|)^2)$ bits, computable in log-space using a constant number of counters over variables, clauses, and bit indices. Composing with Theorem `t:stocha` ($n \log n$) gives length order $n (\log n)^3$.
3. **Every starting vertex $r \in V_R \setminus \{r_{\mathrm{init}}\}$ is cop-win:** Cops place one cop on each $T_v$ ($v \in R \cup C$, except $F_y$ if $r \in \{Sw_y^0, RT_y^0\}$), one cop on each $T_{S_d}$ ($0 \le d < L_C$), one cop on $a''$, and one cop on each $a_{\psi'}$ for all $\psi' \neq \psi_0$ (for an arbitrary $\psi_0 \in F_C$), using exactly $|R \cup C| + L_C + 1 + (|F_C| - 1) = c$ cops. Since $a''$ is occupied, every `ROBG` and `COPG` blocker is covered forever, and the Arnold lock is covered forever (when Robber enters an Arnold-lock forcer, the $|F_C| - 1$ cops on $a_{\psi'}$ cover $q_{a_{\psi'}}$ and the cop on $a''$ covers $q_{a_{\psi_0}}$). All variable and selector enforcers and switches are trivially satisfied (at $Sw_y^0$ put $y$ at $F_y$; at $Sw_y^1$ put $y$ at $T_y$; at $RT_y^0$ put $y$ at $F_y$; at $RT_y^1$ put $y$ at $T_y$). If Robber starts at any $f$ or $p_{u,S}$ vertex, its out-neighbors form a subset of $V_C$ of size at most $|R \cup C| + |F_C| \le c$ (the maximum occurs at `f` of `initial pinning`, which has $|R \cup C| + |F_C|$ out-neighbors in $V_C$, while every other `f` or `p_{u,S}` vertex has at most $\max(|R \cup C|, |F_C|, L_C) \le c$ out-neighbors), so Cops occupy all of them directly and trap Robber forever.
4. **Forced start at $r_{\mathrm{init}}$ and anti-sink invariance:** When Robber places at $r_{\mathrm{init}}$, the double `initial pinning` enforcer, double `selector lock`, and disjointness of $\mathrm{VAR}(v), \mathrm{SEL}(d), \mathrm{COPG}(\psi)$ force Cops (having exactly $c = |R \cup C| + |F_C| + L_C$ cops) to place exactly one cop on $\alpha_{\mathrm{vtx}}(v)$ for each $v \in R \cup C$, one cop on each $a_\psi$ ($\psi \in F_C$), and one cop in each $\mathrm{SEL}(d)$ (in $\{T_{S_d}, F_{S_d}\}$). Since no cop may sit in a sink on Turn 2, the component cop counts ($1$ per $\mathrm{VAR}(v)$, $1$ per $\mathrm{SEL}(d)$, $|F_C|$ in the acyclic cop-gate region) start pinned; moreover, no cop can ever benefit from moving into a blocker or forcer sink $q$ on or after Turn 4 while Robber remains on $S_{\mathrm{all}}$: every sink $q$ has out-degree $0$ (trapping that cop permanently), whereas every non-Arnold component has an active double enforcer on $S_2$ (variables) or $S_{\mathrm{all}}$ (selectors) and Arnolds have an active double enforcer on $S_1$, so abandoning any component to a sink leaves that component short of a cop within at most two Robber moves on $S_{\mathrm{all}}$ (specifically upon reaching $\mathrm{RW}$ or $\mathrm{RT} \in S_2$ for variables, immediately on $S_{\mathrm{all}}$ for selectors, and upon reaching $\mathrm{RM} \in S_1$ for Arnolds) and lets Robber win immediately via the second copy of the corresponding double enforcer. Thus we may restrict play on $S_{\mathrm{all}}$ to non-sink moves preserving the exact component cop counts (each cop-region component has no edges to any other). On Turn 3, Robber cannot win at any enforcer, so Robber must move to $\mathrm{RM}$ (if $\tau = 1$) or $\mathrm{CM}$ (if $\tau = 2$); on Turn 4, the active locks force all variable cops to stay at $\alpha_{\mathrm{vtx}}(v)$ (except at $\mathrm{CM}$ where Cops may start flipping one $x \in C$) and all Arnolds to stay at $a_\psi$.
5. **Exact simulation of `FormSAT`:** Let $\beta$ denote the assignment encoded by variable cops standing in $\{T_v, F_v\}$.
   - *Once any Arnold reaches $a''$:* Cops keep that Arnold on $a''$, all other $|F_C|-1$ Arnolds on their $a_{\psi'}$, and move variable/selector cops to obey switches and locks (never losing). Because $a''$ covers every `ROBG` blocker, Robber can never enter $V_C$; Cops win.
   - *Before any Arnold reaches $a''$:* By the double Arnold lock on $S_1$, every Arnold must remain at $a_\psi$ whenever Robber moves to any vertex of $S_1$.
     - **At $\mathrm{RM}$:** Robber may either pass ($\mathrm{RM} \to \mathrm{RT}$, with all $v$ locked in $\{T_v, F_v\}$ so $\beta$ is unchanged) or move $\mathrm{RM} \to Sw_y^b \to RT_y^b \to \mathrm{RT}$ for some $y \in R$ and $b \in \{0, 1\}$. On $Sw_y^b$, the robber-turn enforcer locks every $v \neq y$ in $\{T_v, F_v\}$ (so no other variable changes value during $\mathrm{RM} \to Sw_y^b \to RT_y^b \to \mathrm{RT}$ because $\mathrm{dist}(T_v, F_v) = 2$ in $P_3$!). Meanwhile, for $b = 0$: $\mathrm{BLOCK}(Sw_y^0, \{M_y, F_y\})$ forces $y$ into $\{M_y, F_y\}$ (so $T_y \to M_y$, $F_y \to F_y$), then $\mathrm{BLOCK}(RT_y^0, \{F_y\})$ forces $y$ to $F_y$ (so $M_y \to F_y$, $F_y \to F_y$), and $\mathrm{RT}$ locks $y \in \{T_y, F_y\}$ so $y$ arrives at $F_y$ ($\beta'(y) = 0$). Symmetrically, $b = 1$ forces $\beta'(y) = 1$. Thus Robber chooses any assignment $\beta'$ differing from $\beta$ in at most one variable of $R$.
     - **At $\mathrm{RT}$:** All variable cops are in $\{T_v, F_v\}$ and no Arnold is at $a''$. Robber can win via $\mathrm{ROBG}(\varphi) = \mathrm{BLOCK}(\mathrm{RT}, V_\varphi \cup \{a''\})$ iff $V_\varphi$ contains no cop, iff every literal of $\varphi$ is true under $\beta'$. Thus Robber wins at $\mathrm{RT}$ iff $F_R(\beta') = 1$; otherwise Robber must proceed to $\mathrm{CM}$ (passing at $\mathrm{RM}$ or $\mathrm{RT}$ lets Cops pass forever, favoring Cops).
     - **At $\mathrm{CM} \to \mathrm{RW}$:** When Robber lands at $\mathrm{CM}$, all $y \in R$ are locked in $\{T_y, F_y\}$ (by the cop-turn $R$-lock), and all $S_d$ are locked in $\{T_{S_d}, F_{S_d}\}$ (by the selector lock). Letting $i^* \in \{0, \dots, 2^{L_C}-1\}$ be the integer encoded by $\mathrm{SEL}$, for every $j \in \{0, \dots, |C|-1\}$ with $j \neq i^*$, $j$ and $i^*$ differ at some bit $d$, so the corresponding `CM` blocker forces $x_j \in \{T_{x_j}, F_{x_j}\}$. Hence **at most one** variable $x \in C$ may move to $M_x$ (and none may leave $\mathrm{VAR}(x)$ without losing at $\mathrm{RW}$'s double variable lock). Moving to $\mathrm{RW}$ locks all $v \in R \cup C$ in $\{T_v, F_v\}$, so the single variable $x$ at $M_x$ (if any) finishes at either $T_x$ or $F_x$, while every other $v \neq x$ remains unchanged (as $\mathrm{dist}(T_v, F_v) = 2$). Thus Cops choose any assignment $\beta''$ differing from $\beta'$ in at most one variable of $C$.
     - **At $\mathrm{CT}$:** $\mathrm{CT} \notin S_1$, so when Robber moves $\mathrm{RW} \to \mathrm{CT}$, Cops may move some Arnold(s) $a_\psi \to a'_\psi$ (while all $v \in R \cup C$ remain locked in $\{T_v, F_v\}$ by $S_2$). If some $\psi \in F_C$ is satisfied by $\beta''$, Cops move $a_\psi \to a'_\psi$: every literal blocker $\mathrm{BLOCK}(\mathrm{CT}, \{\mathrm{lit}(\ell), a_\psi, a''\})$ is covered by the variable cop on $\mathrm{lit}(\ell)$ (since $\ell$ is true under $\beta''$). When Robber moves $\mathrm{CT} \to \mathrm{RM}$ (passing loses forever), Cops move $a'_\psi \to a''$, winning permanently. Conversely, if $F_C(\beta'') = 0$, then for every $\psi \in F_C$ some literal $\ell \in \psi$ is false under $\beta''$ (so $\mathrm{lit}(\ell)$ is empty); if Cops move $a_\psi \to a'_\psi$, then $\{\mathrm{lit}(\ell), a_\psi, a''\}$ is completely empty and Robber wins via $\mathrm{BLOCK}(\mathrm{CT}, \{\mathrm{lit}(\ell), a_\psi, a''\})$. Hence no Arnold can leave $a_\psi$, and Robber proceeds to $\mathrm{RM}$ to continue the simulation.

Therefore, Robber wins $(G, V_C, c)$ iff Player I wins $\mathcal{F}$. $\blacksquare$

---

## Theorem 3 ($\mathrm{SCC}(G) \le 8 \implies \mathsf{E}$-complete)

**Statement.** *Directed `Guard` (without prescribed starting positions) restricted to instances $(G, V_C, c)$ with $\mathrm{SCC}(G) \le 8$ (bounding SCC sizes across both $V_R$ and $V_C$) is $\mathsf{E}$-complete under log-space reductions (length order $n (\log n)^4$ from $\mathsf{E}$).*

**Proof.**
*Membership in $\mathsf{E}$.* By Lemma `l:etime` (`cops.tex` L389–447).

*$\mathsf{E}$-hardness.* We modify Theorem 2 to replace the robber-region cycle $S_{\mathrm{all}}$ (size $O(|R|)$) by an $8$-vertex SCC $K_R$ coupled with a double-buffered binary counter $(b, b')$ and two turn-flags $(\mathrm{flag}_R, \mathrm{flag}_C)$. Let $\mathcal{F} = (\tau, F_R, F_C, \alpha)$ be normalized as in Theorem 2 (with $|R|, |C|, |F_R|, |F_C| \ge 1$). Set $k_R := |R|$, $k_C := |R| + |C| + 1$, $L := \lceil \log_2(|R| + |C| + 3) \rceil$, and $k_{\mathrm{safe}} := 2^L - 1$ (so $k_C < k_{\mathrm{safe}}$, and $2^L = O(p)$). Index the variable set $R \cup C$ as $v_0, \dots, v_{|R|-1}$ (the $R$-variables) and $v_{|R|+1}, \dots, v_{|R|+|C|}$ (the $C$-variables).

**1. Cop-region components (max SCC size $= 5$):**
- Variable cells $\mathrm{VAR}(v) = (T_v \leftrightarrow M_v \leftrightarrow F_v)$ for each $v \in R \cup C$ (size $3$).
- Double-buffered counter bits $\mathrm{CNT}(d) = (T_{b_d} \leftrightarrow M_{b_d} \leftrightarrow F_{b_d})$ and $\mathrm{CNT}'(d) = (T_{b'_d} \leftrightarrow M_{b'_d} \leftrightarrow F_{b'_d})$ for each $0 \le d < L$ (size $3$).
- Robber flag $\mathrm{FLG}_R$: directed $5$-cycle $(F_R^{\mathrm{f}} \to M_{R1} \to M_{R2} \to T_R^{\mathrm{f}} \to M_{R0} \to F_R^{\mathrm{f}})$ (size $5$).
- Cop flag $\mathrm{FLG}_C$: directed $4$-cycle $(F_C^{\mathrm{f}} \to M_{C1} \to T_C^{\mathrm{f}} \to M_{C0} \to F_C^{\mathrm{f}})$ (size $4$).
- Cop gates $\{a_\psi, a'_\psi, a''\}$ as in Theorem 2 (acyclic, size $1$).

**2. Robber-region backbone (max SCC size $= 8$):**
- $K_R := \{r_0, r_1^0, r_1^1, r_1^{\mathrm{s}}, r_2^0, r_2^1, r_2^{\mathrm{s}}, r_3\}$ with edges $(r_0, r_1^\sigma), (r_1^\sigma, r_2^\sigma), (r_2^\sigma, r_3), (r_3, r_0)$ for $\sigma \in \{0, 1, \mathrm{s}\}$ (SCC size $8$).
- One acyclic start vertex $r_{\mathrm{init}} \in V_R$ with edge $(r_{\mathrm{init}}, r_0)$ (SCC size $1$).
- Write $R_1 := \{r_1^0, r_1^1, r_1^{\mathrm{s}}\}$, $R_2 := \{r_2^0, r_2^1, r_2^{\mathrm{s}}\}$, $K_R^+ := K_R \cup \{r_{\mathrm{init}}\}$.
- Number of cops: $c := |R \cup C| + |F_C| + 2L + 2$.

For any $k \in \{0, \dots, 2^L - 1\}$, write $E_k := \{F_{b_d} : k[d] = 1\} \cup \{T_{b_d} : k[d] = 0\}$ (empty iff $b = k$). For any $u \in V_R$, writing "enforce $b = k \Rightarrow S$" means adding $\mathrm{BLOCK}(u, E_k \cup S)$; writing "enforce $b \neq k \Rightarrow S$" means adding $\mathrm{BLOCK}(u, \{T_{b_d} \text{ if } k[d] = 1 \text{ else } F_{b_d}\} \cup S)$ for each $0 \le d < L$.

**3. Enforcers, counter transitions, switches, and gates (all new vertices have SCC size $1$):**
- **Double enforcers (anti-parking):**
  - Lock $b$ in $\{T_{b_d}, F_{b_d}\}$ on $\{r_{\mathrm{init}}, r_0\} \cup R_1 \cup R_2$.
  - Lock $b'$ in $\{T_{b'_d}, F_{b'_d}\}$ on $\{r_{\mathrm{init}}, r_0, r_3\} \cup R_2$.
  - Lock $\mathrm{FLG}_R$ in $\{F_R^{\mathrm{f}}, T_R^{\mathrm{f}}\}$ on $\{r_{\mathrm{init}}, r_0, r_3\}$; lock $\mathrm{FLG}_C$ in $\{F_C^{\mathrm{f}}, T_C^{\mathrm{f}}\}$ on $\{r_{\mathrm{init}}, r_0, r_3\}$.
  - Lock all $v \in R \cup C$ in $\{T_v, F_v\}$ on $\{r_{\mathrm{init}}, r_0, r_3\}$.
  - Lock all Arnolds in $\{a_\psi, a''\}$ on $R_1 \cup R_2 \cup \{r_3\}$.
  - Pin initial configuration at $r_{\mathrm{init}}$: each $v \in R \cup C$ to $\alpha_{\mathrm{vtx}}(v)$; each $a_\psi$ to $a_\psi$; $\mathrm{FLG}_R$ to $F_R^{\mathrm{f}}$; $\mathrm{FLG}_C$ to $F_C^{\mathrm{f}}$; and $b = b' = k_0$, where $k_0 := 0$ if $\tau = 1$ and $k_0 := k_R + 1$ if $\tau = 2$.
- **Counter synchronization:**
  - At $r_0$: enforce $b = b'$ via $\mathrm{BLOCK}(r_0, \{T_{b_d}, F_{b'_d}\})$ and $\mathrm{BLOCK}(r_0, \{F_{b_d}, T_{b'_d}\})$ for each $0 \le d < L$ ($2L$ blockers).
  - At each $r_2^\sigma \in R_2$: for each $k \in \{0, \dots, 2^L - 1\}$ and $0 \le d < L$, enforce $b = k \Rightarrow b'_d = ((k + 1) \bmod 2^L)[d]$ via $\mathrm{BLOCK}(r_2^\sigma, E_k \cup \{T_{b'_d} \text{ if } ((k+1)\bmod 2^L)[d]=1 \text{ else } F_{b'_d}\})$ ($3 \cdot 2^L \cdot L(L + 3) = \Theta(p (\log p)^2)$ edges).
  *(Since $b$ is locked in $\{T, F\}$ across $r_0 \to r_1^\sigma \to r_2^\sigma$ and $\mathrm{dist}(T, F) = 2$, $b = k$ is frozen up to $r_2^\sigma$, forcing $b' = (k+1) \bmod 2^L$ at $r_2^\sigma$. Since $b'$ is locked in $\{T', F'\}$ across $r_2^\sigma \to r_3 \to r_0$, $b' = (k+1) \bmod 2^L$ is frozen up to $r_0$, forcing $b = (k+1) \bmod 2^L$ at $r_0$!)*
- **Variable locks during $R_1, R_2$:**
  - On $R_1 \cup R_2$, for every $v_i \in R \cup C$: enforce $b \neq i \Rightarrow v_i \in \{T_{v_i}, F_{v_i}\}$ ($O(p \log p)$ edges).
  - On $R_1 \cup R_2$, for every $j \in \{0, \dots, 2^L - 1\} \setminus (\{0, \dots, k_R - 1\} \cup \{k_C\})$: enforce $b = j \Rightarrow \mathrm{FLG}_R \in \{F_R^{\mathrm{f}}, T_R^{\mathrm{f}}\}$.
  - On $R_1 \cup R_2$, for every $j \in \{0, \dots, 2^L - 1\} \setminus \{k_R, \dots, k_C - 1\}$: enforce $b = j \Rightarrow \mathrm{FLG}_C \in \{F_C^{\mathrm{f}}, T_C^{\mathrm{f}}\}$.
- **Phase actions by counter value $b = k$:**
  1. *$k \in \{0, \dots, k_R - 1\}$ (Robber variable $y = v_k \in R$):*
     - At $r_1^0$: enforce $b = k \Rightarrow \{T_R^{\mathrm{f}}, M_{R1}\}$ (forces $F_R^{\mathrm{f}} \to M_{R1}$, $T_R^{\mathrm{f}} \to T_R^{\mathrm{f}}$), $b = k \Rightarrow \{T_R^{\mathrm{f}}, M_y, F_y\}$, and $b = k \Rightarrow \{M_{R1}, T_y, F_y\}$.
     - At $r_2^0$: enforce $b = k \Rightarrow \{M_{R2}, T_R^{\mathrm{f}}\}$ (forces $M_{R1} \to M_{R2}$, $T_R^{\mathrm{f}} \to T_R^{\mathrm{f}}$), $b = k \Rightarrow \{T_R^{\mathrm{f}}, F_y\}$, and $b = k \Rightarrow \{T_y, F_y\}$.
     - At $r_1^1$: enforce $b = k \Rightarrow \{T_R^{\mathrm{f}}, M_{R1}\}$, $b = k \Rightarrow \{T_R^{\mathrm{f}}, M_y, T_y\}$, and $b = k \Rightarrow \{M_{R1}, T_y, F_y\}$.
     - At $r_2^1$: enforce $b = k \Rightarrow \{M_{R2}, T_R^{\mathrm{f}}\}$, $b = k \Rightarrow \{T_R^{\mathrm{f}}, T_y\}$, and $b = k \Rightarrow \{T_y, F_y\}$.
     - At $r_1^{\mathrm{s}}, r_2^{\mathrm{s}}$: enforce $b = k \Rightarrow \{F_R^{\mathrm{f}}, T_R^{\mathrm{f}}\}$ (locking $\mathrm{FLG}_R$) and $b = k \Rightarrow \{T_y, F_y\}$.
     *(At $r_3$, $\mathrm{FLG}_R$ is locked in $\{F_R^{\mathrm{f}}, T_R^{\mathrm{f}}\}$, completing $M_{R2} \to T_R^{\mathrm{f}}$! Note: if $\mathrm{FLG}_R = F_R^{\mathrm{f}}$ at $r_0$ and Robber picks $r_1^0$, then $\mathrm{FLG}_R$ goes $F_R^{\mathrm{f}} \to M_{R1} \to M_{R2} \to T_R^{\mathrm{f}}$ and $y$ is forced to $F_y$ regardless of whether $y$ was $T_y$ or $F_y$; if Robber picks $r_1^1$, $y$ is forced to $T_y$; if $\mathrm{FLG}_R = T_R^{\mathrm{f}}$ at $r_0$, $y$ cannot move at all regardless of $\sigma$; if Robber picks $r_1^{\mathrm{s}}$, neither $y$ nor $\mathrm{FLG}_R$ changes!)*
  2. *$k = k_R$ (Test $F_R$ and reset $\mathrm{FLG}_C$):*
     - At $r_0$: for each clause $\varphi \in F_R$, enforce $b = k_R \Rightarrow V_\varphi \cup \{a''\}$.
     - At $r_1^\sigma$: enforce $b = k_R \Rightarrow \{M_{C0}, F_C^{\mathrm{f}}\}$ (all variables are already locked by $b \neq i$).
     - At $r_2^\sigma$: enforce $b = k_R \Rightarrow \{F_C^{\mathrm{f}}\}$ (forces $M_{C0} \to F_C^{\mathrm{f}}$ and keeps $F_C^{\mathrm{f}}$ at $F_C^{\mathrm{f}}$).
  3. *$k \in \{k_R + 1, \dots, k_C - 1\}$ (Cop variable $x = v_k \in C$):*
     - At $r_1^\sigma$: enforce $b = k \Rightarrow \{F_C^{\mathrm{f}}, M_{C1}, T_C^{\mathrm{f}}\}$ (forbids $M_{C0}$), $b = k \Rightarrow \{T_x, F_x, M_{C1}\}$ (if $x = M_x$, forces $\mathrm{FLG}_C = M_{C1}$), and $b = k \Rightarrow \{F_C^{\mathrm{f}}, M_{C1}, T_x, F_x\}$ (if $\mathrm{FLG}_C = T_C^{\mathrm{f}}$, forces $x \in \{T_x, F_x\}$).
     - At $r_2^\sigma$: enforce $b = k \Rightarrow \{F_C^{\mathrm{f}}, T_C^{\mathrm{f}}\}$ (forces $M_{C1} \to T_C^{\mathrm{f}}$ irreversibly!) and $b = k \Rightarrow \{T_x, F_x\}$.
     *(Thus Cops may flip $x$ only if $\mathrm{FLG}_C = F_C^{\mathrm{f}}$, and doing so irreversibly sets $\mathrm{FLG}_C = T_C^{\mathrm{f}}$ until $k = k_R$!)*
  4. *$k = k_C$ (Test $F_C$ and reset $\mathrm{FLG}_R$):*
     - At $r_0$: for each $\psi \in F_C$, enforce $b \neq k_C \Rightarrow \{a_\psi, a''\}$; and for each literal $\ell \in \psi$, enforce $b = k_C \Rightarrow \{\mathrm{lit}(\ell), a_\psi, a''\}$.
     - At $r_1^\sigma$: enforce $b = k_C \Rightarrow \{M_{R0}, F_R^{\mathrm{f}}\}$.
     - At $r_2^\sigma$: enforce $b = k_C \Rightarrow \{F_R^{\mathrm{f}}\}$.
     *(If some $\psi \in F_C$ is satisfied at $r_0$ with $b = k_C$, Arnold moves $a_\psi \to a'_\psi$ on $r_3 \to r_0$ and $a'_\psi \to a''$ on $r_0 \to r_1^\sigma$, winning permanently; if $F_C$ is false, any Arnold leaving $a_\psi$ loses at $r_0$.)*
  5. *$k \in \{k_C + 1, \dots, k_{\mathrm{safe}}\}$:* no-op (all variables and flags locked).

*(Note: to avoid any conflict at $r_0$ with $b = k_C$ when Arnold is at $a'_\psi$, notice the Arnold lock is placed on $R_1 \cup R_2 \cup \{r_3\}$, NOT $r_0$, and $b \neq k_C \Rightarrow \{a_\psi, a''\}$ protects $r_0$ whenever $b \neq k_C$. Also, when $b$ is forced to stay in $\{T, F\}$, all $2^L = O(p)$ dummy counter values are polynomial and log-space iterable.)*

### Correctness & Complexity

- **SCC size:** $K_R$ has size $8$, $\mathrm{FLG}_R$ has size $5$, $\mathrm{FLG}_C$ has size $4$, all $\mathrm{VAR}(v), \mathrm{CNT}(d), \mathrm{CNT}'(d)$ have size $3$, and all remaining vertices have size $1$. Thus $\mathrm{SCC}(G) \le 8$.
- **Forced start at $r_{\mathrm{init}}$ and anti-sink invariance:** If Robber starts at any $r \in V_R \setminus \{r_{\mathrm{init}}\}$, Cops win as follows:
  - If $r$ is a blocker/forcer vertex $p_{u,S}$ or $f$, its out-neighbors in $V_C$ have size at most $|R \cup C| + |F_C| + 2L + 2 = c$ (attained at `f` of `init`), so Cops occupy all of them directly on Turn 2 and trap Robber forever.
  - If $r \in K_R$, Cops occupy $a''$, the other $|F_C| - 1$ vertices $a_{\psi'}$, all $T_v$, $\mathrm{FLG}_R = F_R^{\mathrm{f}}$, $\mathrm{FLG}_C = F_C^{\mathrm{f}}$, and set the counter pair $(b, b')$ according to $r$:
    - for $r = r_0$: set $b = b' = k_{\mathrm{safe}}$;
    - for $r \in R_1$: set $b = k_{\mathrm{safe}}$ and every $b'_d = M_{b'_d}$ (valid since `bplk` is not active on $R_1$ and no blocker on $R_1$ references $b'$), moving every $b'_d \to F_{b'_d}$ (so $b' = 0 = (k_{\mathrm{safe}} + 1) \bmod 2^L$) on $r_1^\sigma \to r_2^\sigma$;
    - for $r \in R_2$: set $b = k_{\mathrm{safe}}$ and $b' = 0$;
    - for $r = r_3$: set every $b_d = M_{b_d}$ and $b' = 0$, moving every $b_d \to F_{b_d}$ (so $b = 0$) on $r_3 \to r_0$.
    Thereafter, Cops keep $a''$ and the other $|F_C| - 1$ Arnolds on $a_{\psi'}$ fixed forever (which permanently covers `alk`, `ROBG`, `aneq`, and `COPG`), follow the legal double-buffered counter-increment schedule around $\mathbb{Z}_{2^L}$ (staging differing $b'_d$ at $M_{b'_d}$ on $r_0 \to r_1^\sigma$, completing $b' = (b+1)\bmod 2^L$ on $r_1^\sigma \to r_2^\sigma$, staging differing $b_d$ at $M_{b_d}$ on $r_2^\sigma \to r_3$, and completing $b = b'$ on $r_3 \to r_0$), obey Robber's Phase-1 variable switches and $\mathrm{FLG}_R$ transitions as well as the Phase-4 $\mathrm{FLG}_R$ reset, never flip any $C$-variable (so $\mathrm{FLG}_C$ remains at $F_C^{\mathrm{f}}$ forever), and pass whenever Robber passes. Every blocker and enforcer on $K_R$ stays satisfied forever, so Cops win.
  - Starting at $r_{\mathrm{init}}$ uniquely pins all $c$ cops to the initial `FormSAT` state $(\alpha, k_0, F_R^{\mathrm{f}}, F_C^{\mathrm{f}}, \{a_\psi\})$ by the double initial-pinning enforcer, and forces Robber to enter $r_0$ on Turn 3. Moreover, no cop can ever benefit from moving into a blocker/forcer sink $q$ on or after Turn 4 while Robber stays on $K_R$: sinks have out-degree $0$ (trapping that cop permanently), whereas $r_0$ carries double enforcers on every non-Arnold component ($b, b', \mathrm{FLG}_R, \mathrm{FLG}_C$, and all $v \in R \cup C$) and $R_1 \cup R_2 \cup \{r_3\}$ carries the double Arnold lock `alk`, so any cop abandoning its component to a sink leaves its component uncovered within at most one step on $K_R$ ($r_0$ or $R_1$) and loses immediately via the second copy of the double enforcer. Thus play on $K_R$ reduces strictly to non-sink component-preserving moves.
- **Exact simulation:** By the invariants checked inline above, every full cycle $k = 0, 1, \dots, 2^L - 1$ lets Robber change at most one $R$-variable ($k \in [0, k_R-1]$, enforced by $\mathrm{FLG}_R$), tests $F_R$ and resets $\mathrm{FLG}_C$ ($k = k_R$), lets Cops change at most one $C$-variable ($k \in [k_R+1, k_C-1]$, enforced by $\mathrm{FLG}_C$), and tests $F_C$ and resets $\mathrm{FLG}_R$ ($k = k_C$). Notice Robber starts at $k_0 = 0$ when $\tau = 1$ (Player I moves first) and at $k_0 = k_R + 1$ when $\tau = 2$ (Player II moves first; since $F_R(\alpha) = 0$ when $\tau = 2$, $F_R$ is not skipped). Moreover, passing at any vertex of $K_R$ allows Cops to stay put forever, so Robber never benefits from passing. Hence Robber wins iff Player I wins $\mathcal{F}$.
- **Size & log-space:** Total vertices and edges are $O((p + f) (\log p)^2)$ (dominated by the $3 \cdot 2^L \cdot L(L+3) = \Theta(p(\log p)^2)$ counter-increment blocker edges, since $2^L = O(p)$, $L = O(\log p)$, and all clauses are 12-DNF), encoded in $O(|\mathcal{F}| (\log |\mathcal{F}|)^3)$ bits in log-space. Composing with Theorem `t:stocha` ($n \log n$) yields $\mathsf{E}$-completeness under log-space reductions of length order $n (\log n)^4$. $\blacksquare$
