# Disproof of Uniform Quotienting for Non-Observable Hierarchical Games

**Source:** Dietmar Berwanger, Łukasz Kaiser, and Bernd Puchala, *"A Perfect-Information Construction for Coordination in Games"*, *FSTTCS 2011*, *LIPIcs* **13**:387–398 (`doi:10.4230/LIPIcs.FSTTCS.2011.387`), Section 6 ("Outlook"), p. 398.

## Preliminaries (matching Sections 2–4 of the paper)

A distributed game for $n$ players against nature is $G = (V, \Delta, (\sim_i)_{i < n}, W)$ where $V$ is a finite set of positions, $A_i$ is Player $i$'s fixed action set ($A = \prod_{i < n} A_i$), $\Delta \subseteq V \times A \times V$ is the move relation, each $\sim_i$ is an equivalence relation on $V$, and $W \subseteq V^\omega$ is the winning condition. It is *hierarchical* if $\sim_0 \subseteq \sim_1 \subseteq \dots \subseteq \sim_{n-1}$.

An epistemic model over $G$ is a Kripke structure $K = (K, (P_v)_{v \in V}, (\sim_i)_{i < n})$ where $(P_v)_{v \in V}$ partitions $K$ (write $v_k$ for the unique $v$ with $k \in P_v$) and $k \sim_i k' \implies v_k \sim_i v_{k'}$. Given a tuple $(a_k)_{k \in K} \in A^{|K|}$ compatible with $\sim_i$ (i.e., $k \sim_i k' \implies (a_k)_i = (a_{k'})_i$), $\mathrm{Update}(K, (a_k)_{k \in K})$ has domain $\{k v : k \in K, (v_k, a_k, v) \in \Delta\}$, partition $P_v = \{k v\}$, and $k v \sim_i k' v' \iff k \sim_i^K k' \land v \sim_i^G v'$. The set $\mathrm{Next}(K, (a_k)_{k \in K})$ consists of the $\sim_\cup$-connected components of $\mathrm{Update}(K, (a_k)_{k \in K})$, where $\sim_\cup = \bigcup_{i < n} \sim_i$.

In Definition 6 (p. 394), given a quotienting function $q$ mapping every epistemic model $K$ to a homomorphically equivalent companion model $q(K) \approx K$ (via a vertex- and $\sim_i$-preserving homomorphism $\phi_{K'} : K' \to q(K')$, written $k v \mapsto q(k v)$), the quotiented unfolding $\mathrm{Tr}_q(G) = (V^q, \Delta^q, (\sim_i^q)_{i < n}, W^q)$ is a perfect-information game with:
- $V^q = \{q(K) : K \text{ is an epistemic model over } G\}$ (identifying isomorphic structures when taking finiteness, as in Example 7),
- $\Delta^q = \{(K, (a_k)_{k \in K}, q(K')) : (a_k)_{k \in K} \text{ compatible and } K' \in \mathrm{Next}(K, (a_k)_{k \in K})\}$,
- $K_0^q K_1^q \cdots \in W^q$ iff for every sequence $\pi = k_0 k_1 \cdots$ with $k_l \in K_l^q$ and $k_{l+1} = q(k_l v)$ for some $v \in V$ such that $(v_{k_l}, a, v) \in \Delta$ for some $a \in A$, we have $v_{k_0} v_{k_1} \cdots \in W$.

*(Remark on the initial position and `l = 0`: the initial model is $K_0 = (\{v_0\}, (P_v), (\sim_i))$ and $K_0^q = q(K_0)$. As noted in Section 2.1, consistency of a play requires $(v_l, \sigma(v_0 \cdots v_l), v_{l+1}) \in \Delta$ at every stage $l \ge 0$; our arena below has identical transitions for all actions at $v_0, a, b, z_0, z_1$, so the choice at $l = 0$ is immaterial.)*

---

## Theorem 1 (No Uniform Quotienting Function Exists)

There is **no** uniform quotienting function $q$ (mapping every finite epistemic model $K$ to a **finite** nonempty companion model $q(K) \approx K$ with an associated homomorphism $\phi_{K'} : K' \to q(K')$ independent of the winning condition $W$) such that for every finite hierarchical distributed game $G = (V, \Delta, (\sim_i)_{i < n}, W)$:
1. $\mathrm{Tr}_q(G)$ is finite (both its reachable position set from $K_0^q$ and its reachable move set $\Delta^q$ are finite; note that finiteness of $\Delta^q$ already forces every reachable $K_t^q$ to be finite, since moves are tuples in $A^{|K_t^q|}$ with $|A| \ge 2$), and
2. the grand coalition has a winning strategy in $G$ from $v_0$ if and only if it has a winning strategy in $\mathrm{Tr}_q(G)$ from $K_0^q$.

In fact, this fails even when restricted to a **single fixed** 6-vertex, 2-player hierarchical arena and **non-observable regular safety (closed)** winning conditions $W_d$, even if $q$ is allowed to inspect the history strings in $K \subseteq V^*$, and without using any property of $q(K) \approx K$ beyond $\phi_{K'} : K' \to q(K')$ being a total $P_v$- and $\sim_1$-preserving function (i.e., a forward homomorphism for $P_v$ and $\sim_1$, without requiring any reverse homomorphism $q(K') \to K'$) into a finite nonempty set $q(K')$. *(Note that $\sim_1$-preservation is essential when $q$ may inspect history strings: otherwise a uniform 8-position $P_v$-preserving non-$\sim_1$-preserving map splitting $a$ and $b$ into singleton $\sim_1$-classes reveals the full history $w_1 \cdots w_t$ and wins every $W_d$.)*

### Proof

Define the fixed 2-player arena $\mathcal{A} = (V, \Delta, (\sim_0, \sim_1))$ with action sets $A_0 = \{0, 1\}$, $A_1 = \{\bot\}$ (so $A = \{(0, \bot), (1, \bot)\}$):
- $V = \{v_0, a, b, z, z_0, z_1\}$.
- $\sim_0 = \mathrm{id}_V$ (Player 0 has perfect information).
- $\sim_1 = \mathrm{id}_V \cup \{(a, b), (b, a)\}$ (Player 1 cannot distinguish $a$ from $b$).
- Clearly $\sim_0 \subseteq \sim_1$, so $(\mathcal{A}, W)$ is hierarchical for every $W \subseteq V^\omega$.
- Move relation $\Delta$ (total for every vertex and every action profile $\alpha \in A$):
  - For all $\alpha \in A$: $(v_0, \alpha, a), (v_0, \alpha, b) \in \Delta$.
  - For all $\alpha \in A$ and $u \in \{a, b\}$: $(u, \alpha, a), (u, \alpha, b), (u, \alpha, z) \in \Delta$.
  - $(z, (0, \bot), z_0) \in \Delta$ and $(z, (1, \bot), z_1) \in \Delta$ (and no other transitions leave $z$).
  - For all $\alpha \in A$ and $c \in \{0, 1\}$: $(z_c, \alpha, z_c) \in \Delta$.

For each integer $d \ge 1$, define the winning condition
$$W_d := \{v_0\}\{a, b\}^\omega \;\cup\; \bigl\{\, v_0 w_1 \cdots w_t z z_c^\omega : t \ge 1,\; w_i \in \{a, b\},\; c \in \{0, 1\},\; \text{and } (t < d \;\lor\; (c = 1 \iff w_{t+1-d} = a)) \,\bigr\}.$$

**Claim 1.1 ($W_d$ is regular, safety, and non-observable).**
A deterministic finite automaton over $V$ with all states accepting except a rejecting sink `rej` keeps track of the last at most $d$ letters from $\{a, b\}$ in a buffer of length $\le d$ (states in $\{a, b\}^{\le d}$, plus initial state $s_0$, accepting sink `acc`, rejecting sink `rej`, and two check states `need0`, `need1`—exactly $(2^{d+1}-1) + 5 = 2^{d+1} + 4$ states; on $v_0$ from $s_0$ it moves to the empty buffer $\varepsilon$). On $z$ from a buffer $s$ of length $d$, it transitions to `need1` if $s_1 = a$ and `need0` if $s_1 = b$; from `needc`, reading $z_c$ moves to `acc` and reading any other symbol moves to `rej`; on $z$ from a buffer of length $1 \le |s| < d$, it moves to `acc`; any transition not matching $\{v_0\}\{a, b\}^+ z z_c^\omega$ or $\{v_0\}\{a, b\}^\omega$ goes to `rej`. Every play staying in $\{v_0\}\{a, b\}^\omega$ stays in accepting states, and the set of plays of $\mathcal{A}$ is itself closed in the Cantor topology, so $W_d$ is a closed regular safety condition within the set of valid plays. It is also a closed regular safety condition in all of $V^\omega$ via a $(2^{d+1}+6)$-state DFA obtained by adding an intermediate state `need_any` (reached on $z$ from a buffer $1 \le |s| < d$, moving to `acc0` on $z_0$, `acc1` on $z_1$, and `rej` otherwise) and splitting `acc` into `acc0` (self-looping on $z_0$, else `rej`) and `acc1` (self-looping on $z_1$, else `rej`). Note $W_d$ is not open, since $v_0 a^\omega \in W_d$ is the limit of the losing plays $v_0 a^m z z_0^\omega \notin W_d$ for $m \ge d$. Moreover, $W_d$ is non-observable because $a \sim_1 b$ forces any observable coloring $\Omega : V \to C$ to satisfy $\Omega(a) = \Omega(b)$, giving $v_0 a^d z z_1^\omega \in W_d$ and $v_0 b^d z z_1^\omega \notin W_d$ the exact same $\Omega$-color sequence.

**Claim 1.2 (The grand coalition wins $(\mathcal{A}, W_d)$ from $v_0$ for every $d \ge 1$).**
Define $\sigma_1(\pi) = \bot$ for all $\pi \in V^*$. Since $\sim_0 = \mathrm{id}_V$, any function $\sigma_0 : V^* \to \{0, 1\}$ is a valid Player 0 strategy. Set
$$\sigma_0(\pi) = \begin{cases} 1 & \text{if } \pi = v_0 w_1 \cdots w_t z \text{ with } t \ge d,\; w_1, \dots, w_t \in \{a, b\},\; w_{t+1-d} = a, \\ 0 & \text{otherwise.} \end{cases}$$
Every play from $v_0$ consistent with $(\sigma_0, \sigma_1)$ either stays in $\{v_0\}\{a, b\}^\omega \subseteq W_d$, or has the form $v_0 w_1 \cdots w_t z z_c^\omega$ with $t \ge 1$ (since $(v_0, \alpha, z) \notin \Delta$) and $c = \sigma_0(v_0 w_1 \cdots w_t z)$, which lies in $W_d$ by definition.

**Claim 1.3 (Every uniform $q$ with finite reachable $\mathrm{Tr}_q(\mathcal{A}, \cdot)$ fails on some $W_d$).**
Suppose $q$ is a uniform quotienting function (independent of $W$) mapping finite epistemic models to finite nonempty companion models, with associated $P_v$- and $\sim_1$-preserving quotient maps $\phi_{K'} : K' \to q(K')$ for every finite epistemic model $K'$ over $\mathcal{A}$. Notice that the game graph $(V^q, \Delta^q)$ and the initial position $K_0^q = q(K_0)$ do not depend on $W$ at all.

By induction on $t \ge 0$, define a sequence of epistemic models $K_0^q, K_1^q, K_2^q, \dots$ reachable in $(V^q, \Delta^q)$ together with nonempty $\sim_1$-connected subsets $S_t \subseteq K_t^q$ such that $S_0 \subseteq P_{v_0}$, and for every $t \ge 1$, $S_t \subseteq P_a \cup P_b$ with both $S_t \cap P_a$ and $S_t \cap P_b$ nonempty (note this avoids assuming $q(K)$ itself is $\sim_1$-connected, even if $q$ adds disconnected copies):
- Base ($t = 0$): $K_0 = \{v_0\}$ is nonempty, and $K_0^q = q(K_0) \approx K_0$ is nonempty with $\phi_{K_0}(v_0) \in P_{v_0}$. Set $u_0 := \phi_{K_0}(v_0)$ and $S_0 := \{u_0\}$, which is nonempty and $\sim_1$-connected.
- Step ($t \to t+1$): Since $\Delta(v, (0, \bot)) = \Delta(v, (1, \bot))$ for every $v \in \{v_0, a, b\}$, the restriction of $\mathrm{Update}(K_t^q, (a_x)_{x \in K_t^q})$ to worlds with parent in $S_t$ is independent of the chosen action tuple $(a_x)_{x \in K_t^q}$. Moreover, since $S_t$ is a $\sim_1$-connected subset of $K_t^q$ (and $k v \sim_1 k' v' \iff k \sim_1 k' \land v \sim_1 v'$), let $U_{t+1}$ be the unique $\sim_\cup$-connected component of $\mathrm{Update}(K_t^q, (a_x))$ containing $S_t \times \{a, b\}$ (since $\sim_\cup = \sim_1$ and $a \sim_1 b$, $S_t \times \{a, b\}$ is contained in a single $\sim_1$-component, and any world in $U_{t+1}$ has vertex in $\{a, b\}$ because $a, b \not\sim_1 z, z_0, z_1$). Likewise, for $t \ge 1$, let $Z_{t+1}$ be the unique $\sim_\cup$-connected component of $\mathrm{Update}(K_t^q, (a_x))$ containing $S_t \times \{z\}$ (since $S_t$ is $\sim_1$-connected and $z \sim_1 z$, and any world in $Z_{t+1}$ has vertex $z$). Let $K_{t+1}^q \in V^q$ be the representative isomorphic to $q(U_{t+1})$ (via a chosen isomorphism $\iota_{t+1} : q(U_{t+1}) \xrightarrow{\sim} K_{t+1}^q$, taking $\iota_{t+1} = \mathrm{id}$ if $V^q$ does not quotient by isomorphism), and similarly $Z_{t+1}^q \cong q(Z_{t+1})$ (via $\kappa_{t+1} : q(Z_{t+1}) \xrightarrow{\sim} Z_{t+1}^q$). Define $\phi_{t+1} := \iota_{t+1} \circ \phi_{U_{t+1}} : U_{t+1} \to K_{t+1}^q$ and $\theta_{t+1} := \kappa_{t+1} \circ \phi_{Z_{t+1}} : Z_{t+1} \to Z_{t+1}^q$, and set $S_{t+1} := \phi_{t+1}(S_t \times \{a, b\}) \subseteq K_{t+1}^q$. Since $U_{t+1}, Z_{t+1} \in \mathrm{Next}(K_t^q, (a_x))$ for every compatible $(a_x)$, every transition $K_t^q \to K_{t+1}^q$ and $K_t^q \to Z_{t+1}^q$ belongs to $\Delta^q$. Because $\phi_{t+1}$ preserves $P_v$ and $\sim_1$, $S_{t+1}$ is nonempty, $\sim_1$-connected, and contained in $P_a \cup P_b$ with both $P_a$ and $P_b$ hit.

*(Note: if $S_t$ is a proper subset of a larger $\sim_1$-component $C_t \subseteq K_t^q$ created by $q$, $U_{t+1}$ also includes $\{a, b\}$-successors of $C_t \cap (P_{v_0} \cup P_a \cup P_b)$, whereas any world $x \in C_t \setminus S_t$ with vertex $z$ (resp. $z_c$) only has successors in $P_{z_0} \cup P_{z_1}$, which are not $\sim_1$-related to $a, b$, or $z$. Hence every world in $U_{t+1}$ (resp. $Z_{t+1}$) has vertex in $\{a, b\}$ (resp. $\{z\}$) and parent in $P_{v_0} \cup P_a \cup P_b$, where $\Delta$ is action-independent, so $U_{t+1}$ and $Z_{t+1}$ are strictly independent of $(a_x)$.)*

Define maps $\psi_t : \{a, b\}^t \to S_t \subseteq K_t^q$ inductively by:
- $\psi_1(w_1) := \phi_1(u_0 w_1)$ for $w_1 \in \{a, b\}$,
- $\psi_t(w_1 \cdots w_t) := \phi_t(\psi_{t-1}(w_1 \cdots w_{t-1})\, w_t)$ for $t \ge 2$.

Since each $\phi_t$ preserves $P_v$, induction yields $v_{\psi_t(w)} = w_t$ for every $t \ge 1$ and $w = w_1 \cdots w_t \in \{a, b\}^t$.

Because the reachable part of $\mathrm{Tr}_q(\mathcal{A}, \cdot)$ is finite and each reachable $K_t^q$ is finite, the set $\{K_t^q : t \ge 1\}$ is a finite collection of finite sets; hence $M := \max_{t \ge 1} |K_t^q| < \infty$ (with $M \ge 2$ since both $P_a$ and $P_b$ are nonempty in $K_1^q$). Pick any integer $k \ge 2$ such that $2^k > M$ (for example, $k = M$). Since $|\{a, b\}^k| = 2^k > M \ge |K_k^q|$, the pigeonhole principle gives two distinct words $w, w' \in \{a, b\}^k$ such that
$$\psi_k(w) = \psi_k(w') =: u \in K_k^q.$$
Notice that $w_k = v_u = w'_k$. Since $w \ne w'$, there exists $j \in \{1, \dots, k-1\}$ with $w_j \ne w'_j$. Swapping $w$ and $w'$ if necessary, assume $w_j = a$ and $w'_j = b$. Set
$$d := k + 1 - j \qquad (2 \le d \le k).$$
Note that $d$ is determined solely by $(q, \mathcal{A})$—before specifying the winning condition $W_d$.

We show that the grand coalition has **no** winning strategy in $\mathrm{Tr}_q(\mathcal{A}, W_d)$ from $K_0^q$. Fix any strategy $\sigma^q$ for the grand coalition in $\mathrm{Tr}_q(\mathcal{A}, W_d)$. Build a play $\pi^q = K_0^q, K_1^q, \dots, K_k^q, Z_{k+1}^q, F_{k+2}^q, F_{k+3}^q, \dots$ consistent with $\sigma^q$ as follows:
- For $0 \le l \le k-1$, nature chooses $K_{l+1}^q \cong q(U_{l+1})$ (valid for any action tuple $\sigma^q(K_0^q \cdots K_l^q)$).
- At $l = k$, nature chooses $Z_{k+1}^q \cong q(Z_{k+1})$ (valid for any action tuple $\sigma^q(K_0^q \cdots K_k^q)$).
- At $l = k+1$, let $y := \theta_{k+1}(u z) \in Z_{k+1}^q$ (so $v_y = z$). Let $(c, \bot)$ with $c \in \{0, 1\}$ be the action profile assigned to $y$ by $\sigma^q(K_0^q \cdots K_k^q Z_{k+1}^q)$. Then $y z_c \in \mathrm{Update}(Z_{k+1}^q, \sigma^q(\cdots))$; let $C_{k+2}$ be the $\sim_\cup$-component containing $y z_c$, let $F_{k+2}^q \in V^q$ be the chosen representative isomorphic to $q(C_{k+2})$ via $\lambda_{k+2} : q(C_{k+2}) \xrightarrow{\sim} F_{k+2}^q$ (taking $\lambda_{k+2} = \mathrm{id}$ if $V^q$ does not quotient by isomorphism), and let $y_{k+2} := \lambda_{k+2}(\phi_{C_{k+2}}(y z_c)) \in F_{k+2}^q$ (so $v_{y_{k+2}} = z_c$).
- For every $l \ge k+2$, since the only transition from $z_c$ is $(z_c, \alpha, z_c)$, $y_l z_c$ lies in some $\sim_\cup$-component $C_{l+1}$ of $\mathrm{Update}(F_l^q, \sigma^q(\cdots))$; let $F_{l+1}^q \in V^q$ be the representative isomorphic to $q(C_{l+1})$ via $\lambda_{l+1} : q(C_{l+1}) \xrightarrow{\sim} F_{l+1}^q$, and set $y_{l+1} := \lambda_{l+1}(\phi_{C_{l+1}}(y_l z_c)) \in F_{l+1}^q$ (so $v_{y_{l+1}} = z_c$).

Now consider the two sequences of worlds in $\pi^q$:
$$\pi_1 := u_0,\, \psi_1(w_1),\, \dots,\, \psi_{k-1}(w_1 \cdots w_{k-1}),\, u,\, y,\, y_{k+2},\, y_{k+3},\, \dots$$
$$\pi_2 := u_0,\, \psi_1(w'_1),\, \dots,\, \psi_{k-1}(w'_1 \cdots w'_{k-1}),\, u,\, y,\, y_{k+2},\, y_{k+3},\, \dots$$
Both satisfy the condition in Definition 6 ($k_l$ lies in the $l$-th model and $k_{l+1} = q(k_l v)$ with $(v_{k_l}, \alpha, v) \in \Delta$ at every step $l \ge 0$), and their induced vertex sequences are
$$v(\pi_1) = v_0 w_1 \cdots w_k z z_c^\omega \qquad \text{and} \qquad v(\pi_2) = v_0 w'_1 \cdots w'_k z z_c^\omega.$$
Here $t = k \ge d$ and $t + 1 - d = k + 1 - (k + 1 - j) = j$. Since $w_j = a$ and $w'_j = b$:
- if $c = 0$, then $v(\pi_1) \notin W_d$;
- if $c = 1$, then $v(\pi_2) \notin W_d$.

Hence $\pi^q \notin W_d^q$, so $\sigma^q$ is not winning in $\mathrm{Tr}_q(\mathcal{A}, W_d)$. Combined with Claim 1.2, $\mathrm{Tr}_q$ fails to preserve winning strategies. $\blacksquare$

### Remarks on Concrete Instances

For $q = \mathrm{core}$, on $\mathcal{A}$ we have $K_0^{\mathrm{core}} = \{v_0\}$, $K_1^{\mathrm{core}} = \{a, b\}$, and for every $t \ge 2$, $\mathrm{core}(U_t) \cong \{a, b\}$ (since $\sim_0 = \mathrm{id}_V$ and $\sim_1$ is total on $U_t$, mapping all $P_a$-worlds to one $a$-world and all $P_b$-worlds to one $b$-world is a retraction). Thus $M = 2$, $k = 2$, $w = a a$ and $w' = b a$ collide at $u = a \in K_2^{\mathrm{core}}$, giving $j = 1$ and $d = 2$ (verified exhaustively in `verify.py`).

---

## Theorem 2 ($\mathrm{Tr}_{\mathrm{core}}(G' \times A_W)$ Fails for the Minimal 2-State DBA $A_W$ of $W = GF(g)$)

The most natural candidate for a per-$W$ quotient $q_W$—refining the epistemic model partition by the state of the minimal 2-state deterministic Büchi automaton $A_W$ recognizing $W = GF(g)$ and taking the core—does **not** preserve winning strategies on hierarchical games under **either** the post-update (Moore) **or** the standard pre-update (automata-theoretic) product convention. (This rules out the minimal 2-state DBA product core; it does not rule out non-minimal automata recognizing $W$, such as one that also records the previous vertex.)

### Construction

Let $G' = (V', \Delta', (\sim_0, \sim_1), W)$ be the 8-vertex, 2-player delayed game obtained by inserting a 1-step buffer on both branches out of $\{a, g\}$:
- $V' = \{v_0, x, t, a, a', g, g', \mathrm{dead}\}$, $A_0 = \{L, R\}$, $A_1 = \{\bot\}$.
- $\sim_0 = \mathrm{id}_{V'} \cup \{(x, t), (t, x)\}$ and $\sim_1 = V' \times V'$, so $\sim_0 \subseteq \sim_1$ (hierarchical).
- Moves (independent of Player 1's $\bot$):
  - $v_0 \xrightarrow{L, R} \{x, t\}$,
  - $x \xrightarrow{L} \{g\}$, $x \xrightarrow{R} \{a\}$,
  - $t \xrightarrow{L} \{\mathrm{dead}\}$, $t \xrightarrow{R} \{g\}$,
  - $a \xrightarrow{L, R} \{a'\}$, $a' \xrightarrow{L, R} \{x\}$,
  - $g \xrightarrow{L, R} \{g'\}$, $g' \xrightarrow{L, R} \{x, t\}$,
  - $\mathrm{dead} \xrightarrow{L, R} \{\mathrm{dead}\}$.
- $W := \{v \in (V')^\omega : v \text{ visits } g \text{ infinitely often}\}$ (non-observable since $g \sim_1 \mathrm{dead}$).
- Let $A_W$ be the 2-state deterministic Büchi automaton with states $Q = \{q_0, q_1\}$, initial state $q_1$, accepting state $q_0$, and transition function $\delta(q, g) = q_0$, $\delta(q, v) = q_1$ for all $v \in V' \setminus \{g\}$. Both standard product games $G' \times_{\mathrm{post}} A_W$ and $G' \times_{\mathrm{pre}} A_W$ have positions $V' \times Q$, initial position $(v_0, q_1)$, equivalence relations $(v, q) \sim_i' (v', q') \iff v \sim_i v'$, and winning condition $GF(V' \times \{q_0\})$ (which equals $GF(g)$ on the vertex projection in both conventions):
  - **Post-update (Moore) product $G' \times_{\mathrm{post}} A_W$:** $(v, q) \xrightarrow{a} (v', \delta(q, v'))$ whenever $(v, a, v') \in \Delta'$.
  - **Pre-update (automata-theoretic) product $G' \times_{\mathrm{pre}} A_W$:** $(v, q) \xrightarrow{a} (v', \delta(q, v))$ whenever $(v, a, v') \in \Delta'$.

*(Remark: without the 1-step buffer vertices $a', g'$, the 6-vertex variant $G$ already fails under $\times_{\mathrm{post}}$ — where $q = q_0 \iff v = g$ makes the reachable part isomorphic to $G$ — yet actually lets the grand coalition **win** under $\times_{\mathrm{pre}}$, because $(a, q_1) \to (x, q_1)$ and $(g, q_1) \to \{(x, q_0), (t, q_0)\}$ yields a 3-world core at step 3. Inserting $a', g'$ makes $\times_{\mathrm{pre}}$ non-vacuously distinguish $K_2$ from $K_3$ while still collapsing $\mathrm{core}(U_4) \cong K_1$ under both conventions.)*

### Proof

1. **The grand coalition wins $(G', W)$ from $v_0$.**
   Set $\sigma_1 \equiv \bot$, and define $\sigma_0(\pi) = L$ if $\pi$ ends in $a' u$ for some $u \in \{x, t\}$, and $\sigma_0(\pi) = R$ otherwise. Note $\sigma_0$ respects $\sim_0^*$ on all of $(V')^*$ because $\{a'\}$ and $\{x, t\}$ are $\sim_0$-equivalence classes. On valid plays from $v_0$, no transition leads from $a'$ to $t$, so $\sigma_0$ plays $L$ precisely after histories ending in $a' x$. Every play consistent with $(\sigma_0, \sigma_1)$ from $v_0$ or from $g$ follows either $t \xrightarrow{R} g$ (at most 3 steps from $g$: $g \to g' \to t \to g$, or 2 steps from $v_0$) or $x \xrightarrow{R} a \to a' \to x \xrightarrow{L} g$ (at most 6 steps from $g$: $g \to g' \to x \to a \to a' \to x \to g$, or 5 steps from $v_0$), visiting $g$ infinitely often. Hence $(\sigma_0, \sigma_1)$ is winning.

2. **The grand coalition loses $\mathrm{Tr}_{\mathrm{core}}(G' \times A_W)$ from $K_0 = \{(v_0, q_1)\}$ under both conventions.**
   Write $(s_2, s_3)$ for the automaton states at steps $2$ and $3$:
   - Under $\times_{\mathrm{post}}$: $(s_2, s_3) = (q_0, q_1)$.
   - Under $\times_{\mathrm{pre}}$: $(s_2, s_3) = (q_1, q_0)$.

   In **both** conventions, since $\delta(q, g') = q_1$ for every $q \in Q$ (because $g' \ne g$):
   - From $K_0 = \{(v_0, q_1)\}$, every action yields $K_1 = \{(x, q_1), (t, q_1)\}$ (a single $\sim_0'$-class, since $x \sim_0 t$, and a core of size 2 since the two labels differ).
   - At $K_1$, Player 0 must choose a single action $b \in \{L, R\}$ for both worlds.
     - If $b = L$: $\mathrm{Update}(K_1, L)$ consists of $((t, q_1)(\mathrm{dead}, q_1))$ and $((x, q_1)(g, s_2))$, which is a single $\sim_1'$-component containing a world labeled $(\mathrm{dead}, q_1)$. Because $P_{(\mathrm{dead}, q_1)}$ is unique in the model, any retraction onto a core must retain a world labeled $(\mathrm{dead}, q_1)$, and because $\mathrm{dead}$ self-loops on both actions (with $\delta(q_1, \mathrm{dead}) = q_1$) and $\sim_1'$ is total on every reachable model, every subsequent core retains a world labeled $(\mathrm{dead}, q_1)$ whose parent is the previous such world. Hence, if $\sigma^q$ ever plays $L$ on the $m$-th visit to $K_1$ ($m \ge 1$), the resulting play contains a valid world sequence projecting to
       $$v_0 (t g g')^{m-1} t\, \mathrm{dead}^\omega,$$
       which visits $g$ only $m - 1 < \infty$ times (and enters $q_0$ only finitely often in $A_W$), so $\sigma^q$ loses.
     - If $b = R$: $\mathrm{Update}(K_1, R)$ is $K_2 = \{(a, q_1), (g, s_2)\}$ (a core of size 2 with distinct labels, $\sim_0' = \mathrm{id}$, and $\sim_1'$ total).
   - From $K_2$, every action profile yields $K_3 = \{(a', q_1), (g', s_3)\}$ (a core of size 2 with distinct labels, $\sim_0' = \mathrm{id}$, and $\sim_1'$ total).
   - From $K_3$, every action profile yields $U_4 = \{u_1, u_2, u_3\}$ with $u_1 = (a', q_1)(x, q_1)$, $u_2 = (g', s_3)(x, q_1)$, $u_3 = (g', s_3)(t, q_1)$, labels $(x, q_1), (x, q_1), (t, q_1)$, $\sim_0'$-classes $\{u_1\}$ and $\{u_2, u_3\}$, and $\sim_1'$ total. (Notice $s_3$ transitions to $\delta(s_3, g') = q_1$ under $\times_{\mathrm{pre}}$ and to $\delta(q, x) = \delta(q, t) = q_1$ under $\times_{\mathrm{post}}$.) The map $h(u_1) = u_2$, $h(u_2) = u_2$, $h(u_3) = u_3$ is a retraction onto $\{u_2, u_3\} \cong K_1$ preserving $P_{(v, q)}$, $\sim_0'$, and $\sim_1'$. By uniqueness of cores (Lemma 2), $\mathrm{core}(U_4) \cong K_1$.
   - Thus, against any strategy $\sigma^q$ in $\mathrm{Tr}_{\mathrm{core}}(G' \times A_W)$ that avoids choosing $L$ at every visit to $K_1$, the unique play is $K_0, K_1, K_2, K_3, K_1, K_2, K_3, \dots$ with $R$ played at every visit to $K_1$. The world sequence
     $$(v_0, q_1),\, (x, q_1),\, (a, q_1),\, (a', q_1),\, h(u_1) = (x, q_1),\, (a, q_1),\, (a', q_1),\, \dots$$
     satisfies $k_{l+1} = \mathrm{core}(k_l u)$ at every step and has vertex projection $v_0 (x a a')^\omega$, which never visits $g$ (and stays in $q_1$ forever). Hence $\sigma^q$ loses. $\blacksquare$

*(Note: Q2 of Section 6—whether some other per-$W$ quotient $q_W$ works for every fixed regular non-observable $W$ separately—remains open in this target.)*
