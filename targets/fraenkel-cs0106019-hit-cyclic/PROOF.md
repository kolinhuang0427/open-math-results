# EXPTIME-Completeness of `Hit` and `Remove` on General (Cyclic) Directed Graphs

## Theorem 1

Consider the impartial graph games **`Hit`** and **`Remove`** under normal play (first player with no legal move loses; infinite play is a draw) on finite, simple, loopless directed graphs $G = (V, E)$ with initial token configuration $T_0 \subseteq V$ (at most one token per vertex). Both games are **$\mathsf{EXPTIME}$-complete** (under polynomial-time many-one reductions; indeed log-space reductions) for **every** non-trivial outcome formulation:

1. Deciding whether $T_0 \in \mathcal{N}$ (first-player forced win),
2. Deciding whether $T_0 \in \mathcal{P}$ (second-player forced win),
3. Deciding whether $T_0 \in \mathcal{D}$ (draw),
4. Deciding any of the three complements $\mathcal{P} \cup \mathcal{D}$, $\mathcal{N} \cup \mathcal{D}$, $\mathcal{N} \cup \mathcal{P}$, and
5. Computing the exact three-way outcome in $\{\mathcal{N}, \mathcal{P}, \mathcal{D}\}$.

Moreover, hardness holds already for **1-type (monochromatic) tokens** where every token may traverse every arc, and therefore also holds for the $k$-type edge-restricted generalization of Demaine (`arXiv:cs/0106019v2`, §4.3) for every $k \ge 1$ (fixed or part of the input, with $\mathsf{EXPTIME}$ membership holding in all cases). (This strictly strengthens our prior 2-type sibling `targets/fg87-annihilation-cyclic/` [`RESULTS.md` L11164–11177, `IIS-C-5696`], which established $\mathsf{EXPTIME}$-completeness for 2-type arc-disjoint cyclic `Annihilation`/`Hit`/`Remove` across 5 formulations while leaving 1-type `Hit`/`Remove` out of scope; the partizan siblings `Edge Blocking` [`IIS-C-3490`] and `Contrajunctive` [`IIS-C-6461`] are distinct games.)

> **Scope and non-claims:**
> - This resolves the cyclic-graph complexity left open in Demaine (`arXiv:cs/0106019v2`, §4.3) citing Fraenkel & Goldschmidt (*JCTA* 46(1):21–38, 1987). On **acyclic** graphs, `Hit` is already known to be $\mathsf{PSPACE}$-complete (Fraenkel & Goldschmidt 1987).
> - Misère play, planar graphs, and bounded-degree restrictions are **not** claimed.
> - Status: written proof with zero-float computational verification ([verify.py](file:///Users/kolin/Documents/open-math/targets/fraenkel-cs0106019-hit-cyclic/verify.py)); Gate 1 (`check-1`) and Gate 2 (`watch-1`) passed (`2026-12-23`); not yet peer-reviewed, not Lean-formalized, pending blind Pro audit.

---

## 1. Exact Rule Equivalence, Inert Sink, and $\mathsf{EXPTIME}$ Membership

### Rule equivalence (`Hit` $\equiv$ `Remove`)
Let $G = (V, E)$ be a finite simple loopless directed graph, and let $T \subseteq V$ denote the set of occupied vertices (with identical tokens, at most one per vertex). On a turn, the player to move picks $u \in T$ and an arc $(u, v) \in E$ (so $u \ne v$):
- Under **`Remove`**: if $v \in T$, only the moved token is deleted, yielding $T \setminus \{u\}$; if $v \notin T$, the token moves to $v$, yielding $(T \setminus \{u\}) \cup \{v\}$. Note that when $v \in T$, $(T \setminus \{u\}) \cup \{v\} = T \setminus \{u\}$.
- Under **`Hit`**: if $v \in T$, only the unmoved token at $v$ is deleted and the moved token occupies $v$, yielding $((T \setminus \{u\}) \setminus \{v\}) \cup \{v\} = (T \setminus \{u\}) \cup \{v\}$; if $v \notin T$, the token moves to $v$, yielding $(T \setminus \{u\}) \cup \{v\}$.

Hence `Hit` and `Remove` induce the **exact same transition relation**
$$T \longrightarrow (T \setminus \{u\}) \cup \{v\} \qquad (u \in T,\; (u, v) \in E)$$
on identical configurations, and the same terminal condition (every $u \in T$ has outdegree $0$).

*(Note on $k$-type tokens:)* Placing only type-1 tokens (with $E_1 = E$, and giving any unused types $2, \dots, k$ zero tokens and $E_\tau = \emptyset$) embeds any 1-type instance directly into the $k$-type edge-restricted definition of `Hit` and `Remove` with an isomorphic reachable game graph. (Even if a definition required at least one token of each type initially, adding $k-1$ distinct isolated sink vertices $s_2, \dots, s_k$ and placing one inert token of type $\tau$ on $s_\tau$ with $E_\tau = \emptyset$ preserves all legal moves and outcomes identically.)

### Inert-sink invariance
If $s \in V$ has outdegree $0$, then for every $T \subseteq V$, the sets $T$ and $T \cup \{s\}$ have identical legal moves (only tokens in $T \setminus \{s\}$ can move), and moving $u \in T \setminus \{s\}$ along $(u, s)$ changes both $T$ and $T \cup \{s\}$ to positions with the same projection $T \setminus \{u\}$ onto $V \setminus \{s\}$. Thus $T \mapsto T \setminus \{s\}$ is an exact bisimulation preserving terminal states and the exact outcome in $\{\mathcal{N}, \mathcal{P}, \mathcal{D}\}$.

### $\mathsf{EXPTIME}$ membership
Let $n = |V|$. In the 1-type game, the configuration space $S = 2^V$ has size $2^n$. In the $k$-type game, at most $n$ tokens fit on $G$, so at most $\min(k, n)$ token types are ever occupied (giving $|S| \le (\min(k, n) + 1)^n \le (n+1)^n = 2^{O(n \log n)}$ even if $k$ is part of the input). Each configuration has at most $n^2$ legal moves.

Run standard finite-graph retrograde fixed-point labeling on $S$:
- $\mathcal{P}_0 := \{T \in S : \mathrm{Moves}(T) = \emptyset\}$, $\mathcal{N}_0 := \emptyset$.
- For $t \ge 0$:
  $$\mathcal{N}_{t+1} := \mathcal{N}_t \cup \{T \in S : \exists T' \in \mathrm{Moves}(T),\; T' \in \mathcal{P}_t\}, \qquad \mathcal{P}_{t+1} := \mathcal{P}_t \cup \{T \in S : \mathrm{Moves}(T) \subseteq \mathcal{N}_{t+1}\}.$$

By induction on $t$, $\mathcal{N}_t \cap \mathcal{P}_t = \emptyset$ and $\mathrm{Moves}(\mathcal{P}_t) \subseteq \mathcal{N}_t$: this holds at $t=0$ since $\mathcal{N}_0 = \emptyset$ and $\mathrm{Moves}(\mathcal{P}_0) = \emptyset$; inductively, any $T \in \mathcal{N}_{t+1} \setminus \mathcal{N}_t$ has a move into $\mathcal{P}_t$, so $T \notin \mathcal{P}_t$ (as $\mathrm{Moves}(\mathcal{P}_t) \subseteq \mathcal{N}_t$ is disjoint from $\mathcal{P}_t$), giving $\mathcal{N}_{t+1} \cap \mathcal{P}_t = \emptyset$; then any $T \in \mathcal{P}_{t+1} \setminus \mathcal{P}_t$ satisfies $\mathrm{Moves}(T) \subseteq \mathcal{N}_{t+1}$, so $T \notin \mathcal{N}_{t+1}$ (as every element of $\mathcal{N}_{t+1}$ has a move into $\mathcal{P}_t$, disjoint from $\mathcal{N}_{t+1}$).

Since $S$ is finite, the monotone chains stabilize at $\mathcal{N}^* = \bigcup_t \mathcal{N}_t$ and $\mathcal{P}^* = \bigcup_t \mathcal{P}_t$ in at most $|S|$ iterations, taking time $\mathrm{poly}(n) \cdot |S| = 2^{O(n \log n)}$ (in fact $O(n^2 \cdot 2^n)$ for 1-type). By induction on the least $t$, every $T \in \mathcal{N}^*$ has a forced finite-ply first-player win and every $T \in \mathcal{P}^*$ has a forced finite-ply second-player win. Every $T \in \mathcal{D}^* := S \setminus (\mathcal{N}^* \cup \mathcal{P}^*)$ has no move into $\mathcal{P}^*$ and at least one move outside $\mathcal{N}^*$ (hence into $\mathcal{D}^*$), so both players can remain in $\mathcal{D}^*$ indefinitely, giving $\mathcal{D} = \mathcal{D}^*$. Thus all outcome formulations lie in $\mathsf{EXPTIME}$.

---

## 2. Intermediate Model: `WF-ABRM-LOOP`

A **`WF-ABRM-LOOP`** (well-formed, `LOOP`-based alternating bounded-register machine) is a tuple $\mathcal{M} = (m, Q, \delta, q_0, b^{(0)})$ where:
- $m \ge 1$ is an **odd** integer (number of 1-bit registers),
- $Q$ is a finite set of states, $q_0 \in Q$ is the start state, $b^{(0)} \in \{0, 1\}^m$ is the initial register assignment, and
- $\delta$ assigns to each $q \in Q$ one of seven types (with $q_a, q_b, q_n \in Q$ and $i \in \{0, \dots, m-1\}$):
  $$\mathtt{ACCEPT},\quad \mathtt{LOOP},\quad \mathtt{EXISTS}(q_a, q_b),\quad \mathtt{FORALL}(q_a, q_b),\quad \mathtt{BRANCH}(i, q_a, q_b),\quad \mathtt{FLIP01}(i, q_n),\quad \mathtt{FLIP10}(i, q_n).$$

**Well-formedness conditions:**
1. $q_0$ is neither a $\mathtt{FLIP01}$ nor a $\mathtt{FLIP10}$ state.
2. For every $\mathtt{FLIP01}(i, q_n)$ and $\mathtt{FLIP10}(i, q_n)$, $q_n$ is neither a $\mathtt{FLIP01}$ nor a $\mathtt{FLIP10}$ state.
3. Every transition targeting a $\mathtt{FLIP01}(i, q_n)$ state is the $0$-branch ($q_a$) of a $\mathtt{BRANCH}(i, q_a, q_b)$ state.
4. Every transition targeting a $\mathtt{FLIP10}(i, q_n)$ state is the $1$-branch ($q_b$) of a $\mathtt{BRANCH}(i, q_a, q_b)$ state.

**Acceptance semantics (least fixed point):** Define $W_0 := \{(q, b) \in Q \times \{0,1\}^m : \delta(q) = \mathtt{ACCEPT}\}$, and let $(q, b) \in W_{t+1}$ iff $(q, b) \in W_t$ or:
- $\delta(q) = \mathtt{EXISTS}(q_a, q_b)$ and $(q_a, b) \in W_t$ or $(q_b, b) \in W_t$;
- $\delta(q) = \mathtt{FORALL}(q_a, q_b)$ and $(q_a, b) \in W_t$ and $(q_b, b) \in W_t$;
- $\delta(q) = \mathtt{BRANCH}(i, q_a, q_b)$ and $(q_a, b) \in W_t$ (if $b_i = 0$) or $(q_b, b) \in W_t$ (if $b_i = 1$);
- $\delta(q) = \mathtt{FLIP01}(i, q_n)$, $b_i = 0$, and $(q_n, b[i \mapsto 1]) \in W_t$;
- $\delta(q) = \mathtt{FLIP10}(i, q_n)$, $b_i = 1$, and $(q_n, b[i \mapsto 0]) \in W_t$.

($\mathtt{LOOP}$ states never enter $W_t$.) Set $W := \bigcup_{t \ge 0} W_t$. We say $\mathcal{M}$ **accepts** iff $(q_0, b^{(0)}) \in W$.

### Lemma 1 ($\mathsf{EXPTIME}$-completeness of `WF-ABRM-LOOP`)
Deciding whether a given `WF-ABRM-LOOP` accepts is $\mathsf{EXPTIME}$-complete.

**Proof.** Membership in $\mathsf{EXPTIME}$ is immediate by computing $W$ in at most $|Q| \cdot 2^m$ iterations.

For hardness, let $L \in \mathsf{EXPTIME}$. By Chandra–Kozen–Stockmeyer (1981, Thm. 3.4, `doi:10.1145/322234.322243`), $\mathsf{EXPTIME} = \mathsf{APSPACE}$: there is a single-tape alternating Turing machine $M = (K, \Sigma, \Gamma, \delta_M, q_{\mathrm{start}}, B)$ with $K = K_\exists \sqcup K_\forall \sqcup K_{\mathrm{acc}} \sqcup K_{\mathrm{rej}}$ and a polynomial $p(n) \ge 1$ such that on every input $x \in \Sigma^n$, the head never leaves tape cells $\{0, \dots, s-1\}$ where $s = p(n)$, and $x \in L$ iff the initial configuration $(q_{\mathrm{start}}, 0, x B^{s-n})$ lies in the least fixed point $W(M, x)$ of the alternating reachability operator (without loss of generality, every $(r, \gamma)$ with $r \in K_\exists \cup K_\forall$ has at least one transition in $\delta_M(r, \gamma)$, treating any 0-transition universal pair as accepting and any 0-transition existential pair as rejecting, and treating out-of-bounds head moves as rejecting).

Fix $c := \max(1, \lceil \log_2 |\Gamma| \rceil)$ and injectively encode $\Gamma$ into $\{0, 1\}^c$ via $\mathrm{enc}$. Set $m_0 := s \cdot c$, and let $m := m_0$ if $m_0$ is odd, else $m := m_0 + 1$ (leaving the extra bit $b_{m-1}$ fixed to $0$). Create one global $\mathtt{LOOP}$ state $q_{\mathrm{loop}}$. For each $r \in K$ and head position $h \in \{0, \dots, s-1\}$, create an entry state $e(r, h)$:
- If $r \in K_{\mathrm{acc}}$, set $\delta(e(r, h)) = \mathtt{ACCEPT}$; if $r \in K_{\mathrm{rej}}$, set $\delta(e(r, h)) = \mathtt{LOOP}$.
- If $r \in K_\exists \cup K_\forall$, build a depth-$c$ binary tree of fresh $\mathtt{BRANCH}$ states reading bits $hc, hc+1, \dots, hc+c-1$ of cell $h$, and set $\delta(e(r, h)) = \mathtt{EXISTS}(\mathrm{root}, \mathrm{root})$ where $\mathrm{root}$ is the tree's root. At each leaf corresponding to a bitstring $\alpha \in \{0, 1\}^c$:
  - If $\alpha \notin \mathrm{enc}(\Gamma)$, route the leaf to $q_{\mathrm{loop}}$.
  - If $\alpha = \mathrm{enc}(\gamma)$, for each transition $(r', \gamma', \Delta) \in \delta_M(r, \gamma)$, if $h' := h + \Delta \notin \{0, \dots, s-1\}$ let the option state be $q_{\mathrm{loop}}$; otherwise construct a fresh write chain ending at $e(r', h')$ that sequentially visits each bit $j \in \{0, \dots, c-1\}$ with $\mathrm{enc}(\gamma)_j \ne \mathrm{enc}(\gamma')_j$:
    - if $\mathrm{enc}(\gamma)_j = 0$, emit $\mathtt{BRANCH}(hc+j, \mathtt{FLIP01}(hc+j, \mathrm{next}), q_{\mathrm{loop}})$;
    - if $\mathrm{enc}(\gamma)_j = 1$, emit $\mathtt{BRANCH}(hc+j, q_{\mathrm{loop}}, \mathtt{FLIP10}(hc+j, \mathrm{next}))$.
  - Combine the options for $(r, h, \gamma)$ using a binary tree of fresh $\mathtt{EXISTS}$ (if $r \in K_\exists$) or $\mathtt{FORALL}$ (if $r \in K_\forall$) states (if there is only one option, use it directly).

All four well-formedness conditions hold directly: $q_0 = e(q_{\mathrm{start}}, 0)$ is not a flip state; each flip state is fresh, points only to a `BRANCH` state or an $e(r', h')$ (never a flip state), and has a unique predecessor `BRANCH` state matching its index and required bit value. The encoding size is $m = O(p(n))$ and $|Q| = O(|K| \cdot p(n) \cdot 2^c \cdot c \cdot d) = O(p(n))$ (where $d = \max |\delta_M|$ is constant for fixed $M$), computable in polynomial time (indeed log space).

For every valid tape $y \in \Gamma^s$ (encoded as $b = \mathrm{enc}(y)$ with $b_{m-1} = 0$ if $m = sc+1$), $r \in K$, and $h \in \{0, \dots, s-1\}$, a straightforward induction on fixed-point stage $t$ proves $(e(r, h), b) \in W(\mathcal{M}) \iff (r, h, y) \in W(M, x)$: every read tree deterministically selects $\gamma = y_h$, every write chain updates only cell $h$ from $\mathrm{enc}(y_h)$ to $\mathrm{enc}(\gamma')$ (matching the bit checked by its guarding `BRANCH`), and the `EXISTS`/`FORALL` tree computes the exact existential/universal conjunction over $\delta_M(r, y_h)$. Setting $b^{(0)} = \mathrm{enc}(x B^{s-n})$ (padded with $0$ if needed) completes the proof. $\square$

---

## 3. Reduction from `WF-ABRM-LOOP` to `Hit` / `Remove`

Given a `WF-ABRM-LOOP` $\mathcal{M} = (m, Q, \delta, q_0, b^{(0)})$ with odd $m \ge 1$, let
$$\mathrm{GMAX} := 2^L - 1$$
be the smallest integer of the form $2^L - 1$ satisfying $\mathrm{GMAX} \ge 2m + 1$. Note that $2m + 1 \le \mathrm{GMAX} \le 4m + 1$ and the set $\{0, 1, \dots, \mathrm{GMAX}\}$ is **closed under bitwise XOR $\oplus$**.

We construct a simple, loopless digraph $G_{\mathcal{ND}} = (V, E)$ with pairwise disjoint vertex blocks:

1. **Global sink and Nim-clique:** A sink $s$ ($\mathrm{outdeg}(s) = 0$) and $W_{\mathrm{nim}} := \{w_1, \dots, w_{\mathrm{GMAX}}\}$ with arcs $(w_a, s)$ for all $1 \le a \le \mathrm{GMAX}$ and $(w_a, w_b)$ for all $1 \le b < a \le \mathrm{GMAX}$.
2. **Memory cells and private disjoint Nim-cliques ($k = 0, \dots, m-1$):**
   - Cell core $C_k := \{z_k, o_k, p_k, r_k\}$ with arcs $(z_k, s), (o_k, s), (p_k, s), (r_k, s)$ and the 4-cycle $(z_k, p_k), (p_k, o_k), (o_k, r_k), (r_k, z_k)$.
   - Private $p_k$-clique $U_k := \{u_{k,1}, \dots, u_{k,k+1}\}$ with arcs $(p_k, u_{k,a})$, $(u_{k,a}, s)$ for $1 \le a \le k+1$, and $(u_{k,a}, u_{k,b})$ for $1 \le b < a \le k+1$.
   - Private $r_k$-clique $V_k := \{v_{k,1}, \dots, v_{k,m+k+1}\}$ with arcs $(r_k, v_{k,a})$, $(v_{k,a}, s)$ for $1 \le a \le m+k+1$, and $(v_{k,a}, v_{k,b})$ for $1 \le b < a \le m+k+1$.

   *(Disjointness of $U_0, \dots, U_{m-1}, V_0, \dots, V_{m-1}, W_{\mathrm{nim}}$ is essential so that no two memory tokens can ever collide outside $s$.)*

Define the **arena** $V_{\mathrm{arena}} := \{s\} \cup W_{\mathrm{nim}} \cup \bigcup_{k=0}^{m-1} (C_k \cup U_k \cup V_k)$.

3. **Punishment helper:** For a control vertex $v$ and optional omitted index $\omega \in \{2, \dots, \mathrm{GMAX}\}$, $\mathrm{add\_punish}(v, \omega)$ adds the arc $(v, s)$ and arcs $(v, w_a)$ for all $a \in \{2, \dots, \mathrm{GMAX}\} \setminus \{\omega\}$ (or all $a \in \{2, \dots, \mathrm{GMAX}\}$ when $\omega = \bot$). Notice $w_1$ is never added by $\mathrm{add\_punish}$.

4. **Control gadgets ($V_{\mathrm{ctrl}}$):** Create one entry vertex $S_q$ for each $q \in Q$, and add gadgets according to $\delta(q)$:
   - $\mathtt{ACCEPT}$: $\mathrm{add\_punish}(S_q, \bot)$ and $(S_q, w_1)$.
   - $\mathtt{LOOP}$: fresh $\mathrm{lp}_q$; $\mathrm{add\_punish}(S_q, \bot)$, $\mathrm{add\_punish}(\mathrm{lp}_q, \bot)$, and $(S_q, \mathrm{lp}_q), (\mathrm{lp}_q, S_q)$.
   - $\mathtt{EXISTS}(q_a, q_b)$: fresh $\mathrm{ex0}_q, \mathrm{ex1}_q$; $\mathrm{add\_punish}(\cdot, \bot)$ on $S_q, \mathrm{ex0}_q, \mathrm{ex1}_q$; arcs $(S_q, \mathrm{ex0}_q), (S_q, \mathrm{ex1}_q), (\mathrm{ex0}_q, S_{q_a}), (\mathrm{ex1}_q, S_{q_b})$.
   - $\mathtt{FORALL}(q_a, q_b)$: fresh $\mathrm{fa}_q$; $\mathrm{add\_punish}(\cdot, \bot)$ on $S_q, \mathrm{fa}_q$; arcs $(S_q, \mathrm{fa}_q), (\mathrm{fa}_q, S_{q_a})$, and $(\mathrm{fa}_q, S_{q_b})$ if $q_b \ne q_a$ (deduplicated to stay simple).
   - $\mathtt{BRANCH}(i, q_a, q_b)$: fresh $c0_q, c1_q$; $\mathrm{add\_punish}(\cdot, \bot)$ on $S_q, c0_q, c1_q$; arcs $(S_q, c0_q), (S_q, c1_q), (c0_q, z_i), (c0_q, S_{q_a}), (c1_q, o_i), (c1_q, S_{q_b})$.
   - $\mathtt{FLIP01}(i, q_n)$: fresh $f_q, g_q, h_q$; $\mathrm{add\_punish}(S_q, \bot)$ and $\mathrm{add\_punish}(x, 2+i)$ for $x \in \{f_q, g_q, h_q\}$; arcs $(S_q, f_q), (f_q, z_i), (f_q, g_q), (g_q, o_i), (g_q, h_q), (h_q, o_i), (h_q, S_{q_n})$.
   - $\mathtt{FLIP10}(i, q_n)$: fresh $f_q, g_q, h_q$; $\mathrm{add\_punish}(S_q, \bot)$ and $\mathrm{add\_punish}(x, m+2+i)$ for $x \in \{f_q, g_q, h_q\}$; arcs $(S_q, f_q), (f_q, o_i), (f_q, g_q), (g_q, z_i), (g_q, h_q), (h_q, z_i), (h_q, S_{q_n})$.

5. **Initial configuration:** For any $b \in \{0, 1\}^m$, define the memory configuration
   $$M(b) := \{o_k : 0 \le k < m,\; b_k = 1\} \cup \{z_k : 0 \le k < m,\; b_k = 0\}.$$
   The initial configuration of $G_{\mathcal{ND}}$ is $T_0 := \{S_{q_0}\} \cup M(b^{(0)})$.

6. **`P`-vs-`D` wrapper ($G_{\mathcal{PD}}$):** Obtain $G_{\mathcal{PD}}$ from $G_{\mathcal{ND}}$ by adding one fresh vertex $\mathrm{START0}$ with $\mathrm{add\_punish}(\mathrm{START0}, \bot)$ and arc $(\mathrm{START0}, S_{q_0})$, and setting the initial configuration to $\{\mathrm{START0}\} \cup M(b^{(0)})$.

### Lemma 2 (Structural properties and polynomial size)
Both $G_{\mathcal{ND}}$ and $G_{\mathcal{PD}}$ are simple, loopless directed graphs with $\mathrm{outdeg}(s) = 0$ and zero arcs from $V_{\mathrm{arena}}$ to $V_{\mathrm{ctrl}}$. Every arc out of $W_{\mathrm{nim}}$ enters $W_{\mathrm{nim}} \cup \{s\}$, and every arc out of $D_k := C_k \cup U_k \cup V_k$ enters $D_k \cup \{s\}$. The vertex count is $1 + \mathrm{GMAX} + 2m^2 + 5m + |V_{\mathrm{ctrl}}| = O(m^2 + |Q|)$, and the arc count is $O(m^3 + m|Q|)$. Both instances are computable in polynomial time (log space).

**Proof.** Immediate from inspection. Each $C_k \cup U_k \cup V_k$ has $4 + (k+1) + (m+k+1) = m + 2k + 6$ vertices, summing to $2m^2 + 5m$ over $k = 0, \dots, m-1$. Each $q \in Q$ contributes at most $4$ control vertices, and $\mathrm{GMAX} \le 4m + 1$. All gadget vertices are fresh and distinct, `FORALL` deduplicates $q_a = q_b$, `EXISTS` uses distinct $\mathrm{ex0}_q, \mathrm{ex1}_q$, and every control transition goes through an intermediate vertex so no self-loops occur even if $q_a = q$. $\square$

---

## 4. Universal Clean-Position Lemma and Punishment Analysis

Call a configuration $T \subseteq V_{\mathrm{arena}}$ **clean** if $|T \cap W_{\mathrm{nim}}| \le 1$ and $|T \cap D_k| \le 1$ for every $k \in \{0, \dots, m-1\}$. By Lemma 2, cleanliness is preserved by every legal move, and no move from a clean position ever causes a collision outside $s$.

Define the rank function $\mathrm{rk} : V_{\mathrm{arena}} \to \mathbb{N}$ by:
$$\mathrm{rk}(s) = 0,\quad \mathrm{rk}(z_k) = \mathrm{rk}(o_k) = 1,\quad \mathrm{rk}(p_k) = k+2,\quad \mathrm{rk}(r_k) = m+k+2,$$
$$\mathrm{rk}(w_a) = a,\quad \mathrm{rk}(u_{k,a}) = a,\quad \mathrm{rk}(v_{k,a}) = a.$$
For any subset $T \subseteq V_{\mathrm{arena}}$, let $\sigma(T) := \bigoplus_{x \in T} \mathrm{rk}(x)$ (bitwise XOR). Note two properties:
- **(R1) Full downward reachability:** Every $x \in V_{\mathrm{arena}}$ has an out-neighbor of rank $r$ for **every** $r \in \{0, 1, \dots, \mathrm{rk}(x) - 1\}$ (specifically $s$ if $r = 0$, or a vertex in the same component $W_{\mathrm{nim}}, U_k, V_k$).
- **(R2) Unique rank-increasing arcs:** The only arcs $(x, y)$ in $V_{\mathrm{arena}}$ with $\mathrm{rk}(y) \ge \mathrm{rk}(x)$ are $(z_k, p_k)$ and $(o_k, r_k)$ (every other arc strictly decreases $\mathrm{rk}$, including $(p_k, o_k)$ and $(r_k, z_k)$ which drop to rank $1$).

### Lemma 3 (Universal Clean-Position Lemma)
For every clean configuration $T \subseteq V_{\mathrm{arena}}$:
- if $\sigma(T) = 0$, then $T \in \mathcal{P}$ (forced finite-ply second-player win);
- if $\sigma(T) \ne 0$, then $T \in \mathcal{N}$ (forced finite-ply first-player win).

**Proof.** Define the well-founded lexicographic potential
$$\Phi(T) := \Bigl(\sum_{x \in T} \mathrm{rk}(x),\; \bigl|T \cap \textstyle\bigcup_{k=0}^{m-1} \{z_k, o_k\}\bigr|\Bigr) \in \mathbb{N}^2.$$
We induct on $\Phi(T)$. If $\Phi(T) = (0, 0)$, then $T \subseteq \{s\}$ (since every vertex outside $\{s\}$ has rank $\ge 1$), so $T$ has no legal moves, $\sigma(T) = 0$, and $T \in \mathcal{P}$.

- **Case $\sigma(T) = 0$:** Let Player 1 make any legal move from $x \in T$ along $(x, y)$ to clean $T' = (T \setminus \{x\}) \cup \{y\}$.
  - *Subcase A:* $(x, y) = (z_k, p_k)$ (resp. $(o_k, r_k)$). By cleanliness, $T' \cap D_k = \{p_k\}$ (resp. $\{r_k\}$), so $u_{k,1} \notin T'$ (resp. $v_{k,1} \notin T'$). Player 2 replies $p_k \to u_{k,1}$ (resp. $r_k \to v_{k,1}$), reaching clean $T''$. Since $\mathrm{rk}(u_{k,1}) = \mathrm{rk}(v_{k,1}) = \mathrm{rk}(z_k) = \mathrm{rk}(o_k) = 1$, we have $\sigma(T'') = \sigma(T) = 0$, $\sum_{v \in T''} \mathrm{rk}(v) = \sum_{v \in T} \mathrm{rk}(v)$, and $|T'' \cap \bigcup_j \{z_j, o_j\}| = |T \cap \bigcup_j \{z_j, o_j\}| - 1$, so $\Phi(T'') <_{\mathrm{lex}} \Phi(T)$. By induction, $T'' \in \mathcal{P}$.
  - *Subcase B:* All other arcs. By (R2), $\mathrm{rk}(y) < \mathrm{rk}(x)$. Note that even if $y = s \in T$, $\mathrm{rk}(s) = 0$ leaves $\sigma(T') = \sigma(T) \oplus \mathrm{rk}(x) \oplus \mathrm{rk}(y) = \mathrm{rk}(x) \oplus \mathrm{rk}(y) \ne 0$, and strictly decreases $\sum \mathrm{rk}$, so $\Phi(T') <_{\mathrm{lex}} \Phi(T)$. By induction, $T' \in \mathcal{N}$, so Player 2 has a forced finite-ply win from $T'$.

  Since every move by Player 1 leads to a forced finite-ply win for Player 2, $T \in \mathcal{P}$.

- **Case $\sigma(T) \ne 0$:** Let $h$ be the index of the highest set bit of $\sigma(T)$. Since $\sigma(T) = \bigoplus_{x \in T} \mathrm{rk}(x)$, there exists $x \in T$ with bit $h$ of $\mathrm{rk}(x)$ set (in particular $\mathrm{rk}(x) \ge 2^h > 0$, so $x \ne s$). Put $r := \mathrm{rk}(x) \oplus \sigma(T)$; then $0 \le r < \mathrm{rk}(x)$. By (R1), $x$ has an out-neighbor $y \in V_{\mathrm{arena}}$ with $\mathrm{rk}(y) = r$ (empty if $y \ne s$, by cleanliness). Player 1 moves $x \to y$, obtaining clean $T'$ with $\sigma(T') = \sigma(T) \oplus \mathrm{rk}(x) \oplus r = 0$ and strictly smaller $\sum \mathrm{rk}$, hence $\Phi(T') <_{\mathrm{lex}} \Phi(T)$. By induction, $T' \in \mathcal{P}$, so $T \in \mathcal{N}$. $\square$

### Lemma 3b (Paired-Two-Token Lemma)
For any $i \in \{0, \dots, m-1\}$, any two distinct vertices $x_1, x_2 \in \{z_i, o_i, u_{i,1}, v_{i,1}\}$, and any clean configuration $R \subseteq V_{\mathrm{arena}} \setminus D_i$ with $\sigma(R) = 0$, the (non-clean) configuration $T := \{x_1, x_2\} \cup R$ lies in $\mathcal{P}$ (forced finite-ply second-player win).

**Proof.** Note that $\mathrm{rk}(x_1) = \mathrm{rk}(x_2) = 1$, and $D_i = C_i \cup U_i \cup V_i$ does not contain $s$ (so $s$ may lie in $R$). Define the well-founded lexicographic potential
$$\Psi(T) := \Bigl(\sum_{x \in R} \mathrm{rk}(x),\; \bigl|R \cap \textstyle\bigcup_{k \ne i} \{z_k, o_k\}\bigr|,\; \psi(\{x_1, x_2\})\Bigr) \in \mathbb{N}^3,$$
where
$$\psi(\{z_i, o_i\}) = 3,\quad \psi(\{z_i, u_{i,1}\}) = \psi(\{o_i, v_{i,1}\}) = 2,\quad \psi(\{o_i, u_{i,1}\}) = \psi(\{z_i, v_{i,1}\}) = 1,\quad \psi(\{u_{i,1}, v_{i,1}\}) = 0.$$
We induct on $\Psi(T)$. Consider any legal move by Player 1 from $T$:
- **Moving $x_a \to s$ ($a \in \{1, 2\}$):** Yields $\{x_{3-a}\} \cup R$, which is clean (one token in $D_i$, and $R$ clean outside $D_i$) with $\sigma = \mathrm{rk}(x_{3-a}) \oplus \sigma(R) = 1 \ne 0$, hence in $\mathcal{N}$ by Lemma 3 (forced finite-ply win for Player 2).
- **Moving $z_i \to p_i$ (when $z_i \in \{x_1, x_2\}$):** Let $y$ be the other token in $\{x_1, x_2\} \setminus \{z_i\}$.
  - If $y = o_i$ ($\psi = 3$) or $y = v_{i,1}$ ($\psi = 1$), $u_{i,1} \notin \{p_i, y\}$; Player 2 replies $p_i \to u_{i,1}$, yielding $\{y, u_{i,1}\} \cup R$ with $\psi$ dropping $3 \to 1$ or $1 \to 0$.
  - If $y = u_{i,1}$ ($\psi = 2$), $o_i \notin \{p_i, u_{i,1}\}$; Player 2 replies $p_i \to o_i$, yielding $\{o_i, u_{i,1}\} \cup R$ with $\psi$ dropping $2 \to 1$.
  In all three cases $R$ is unchanged and $\Psi$ strictly decreases, so the resulting position lies in $\mathcal{P}$ by induction.
- **Moving $o_i \to r_i$ (when $o_i \in \{x_1, x_2\}$):** Symmetrically, let $y \in \{x_1, x_2\} \setminus \{o_i\}$. If $y \in \{z_i, u_{i,1}\}$, Player 2 replies $r_i \to v_{i,1}$ ($\psi: 3 \to 1$ or $1 \to 0$); if $y = v_{i,1}$, Player 2 replies $r_i \to z_i$ ($\psi: 2 \to 1$). All three strictly decrease $\Psi$ and land in $\mathcal{P}$ by induction.
- **Moving inside $R$:** Player 1 moves some $u \in R$ along $(u, v)$ (with $v \in V_{\mathrm{arena}} \setminus D_i$ by Lemma 2) to clean $R'$, leaving $\{x_1, x_2\}$ untouched.
  - If $(u, v) = (z_k, p_k)$ (resp. $(o_k, r_k)$) for some $k \ne i$, Player 2 replies $p_k \to u_{k,1}$ (resp. $r_k \to v_{k,1}$, empty by cleanliness), yielding clean $R'' \subseteq V_{\mathrm{arena}} \setminus D_i$ with $\sigma(R'') = 0$, the same $\sum_{x \in R} \mathrm{rk}(x)$, and $|R'' \cap \bigcup_{j \ne i} \{z_j, o_j\}| = |R \cap \bigcup_{j \ne i} \{z_j, o_j\}| - 1$. Thus $\Psi$ strictly decreases, giving $\mathcal{P}$ by induction.
  - Otherwise, by (R2), $\mathrm{rk}(v) < \mathrm{rk}(u)$, so $\sigma(R') = \sigma(R) \oplus \mathrm{rk}(u) \oplus \mathrm{rk}(v) \ne 0$. Picking $x \in R'$ whose rank has the highest set bit of $\sigma(R')$ set, Player 2 applies (R1) to move $x \to y$ inside $V_{\mathrm{arena}} \setminus D_i$ with $\mathrm{rk}(y) = \mathrm{rk}(x) \oplus \sigma(R') < \mathrm{rk}(x)$, obtaining clean $R'' \subseteq V_{\mathrm{arena}} \setminus D_i$ with $\sigma(R'') = 0$ and $\sum_{x \in R''} \mathrm{rk}(x) < \sum_{x \in R'} \mathrm{rk}(x) < \sum_{x \in R} \mathrm{rk}(x)$. Thus $\Psi$ strictly decreases, giving $\mathcal{P}$ by induction.

Since $\{z_i, o_i, u_{i,1}, v_{i,1}\}$ have no other outgoing arcs (and the base case $\Psi(T) = (0, 0, 0)$, i.e., $R \subseteq \{s\}$ and $\{x_1, x_2\} = \{u_{i,1}, v_{i,1}\}$, allows only moves to $s$ covered in the first bullet), every move by Player 1 leads to a forced finite-ply win for Player 2. Hence $T \in \mathcal{P}$. $\square$

### Corollary 1 (Punishment Property)
For every $b \in \{0, 1\}^m$, $M(b)$ is clean and (since $m$ is odd) $\sigma(M(b)) = 1$. For any $i \in \{0, \dots, m-1\}$, let $M_{-i}(b) := M(b) \setminus C_i$; then $|M_{-i}(b)| = m - 1$ is even and $\sigma(M_{-i}(b)) = 0$. Calling a move **immediately losing** if it either yields an $\mathcal{N}$-position or allows a single legal reply reaching a $\mathcal{P}$-position:

- **(P1) Standard control node:** Let $v \in V_{\mathrm{ctrl}}$ satisfy $\mathrm{add\_punish}(v, \bot)$. From $\{v\} \cup M(b)$, every move except a non-punishment arc leaving $v$ is immediately losing:
  - $v \to s$ leaves $M(b)$ ($\sigma = 1 \ne 0 \implies \mathcal{N}$ by Lemma 3);
  - $v \to w_a$ ($2 \le a \le \mathrm{GMAX}$) leaves $\{w_a\} \cup M(b)$ ($\sigma = a \oplus 1 \ge 2 \implies \mathcal{N}$);
  - any $x \in M(b)$ moving to $s$ leaves $\sigma = 0$ on the arena, answered by $v \to s$ ($\sigma = 0 \implies \mathcal{P}$);
  - any $z_k \to p_k$ or $o_k \to r_k$ yields arena token $y$ with $\mathrm{rk}(y) \in \{2, \dots, 2m+1\} \subseteq \{2, \dots, \mathrm{GMAX}\}$, so the arena XOR is $1 \oplus 1 \oplus \mathrm{rk}(y) = \mathrm{rk}(y)$, answered by $v \to w_{\mathrm{rk}(y)}$ ($\sigma = 0 \implies \mathcal{P}$).

- **(P2) `FLIP01(i, q_n)` gadget ($\omega = 2 + i$):** Suppose $b_i = 0$ (so $z_i \in M(b)$, $o_i \notin M(b)$).
  1. From $\{f_q\} \cup M(b)$, every move except $z_i \to p_i$ is immediately losing: same as (P1) for all moves except $z_i \to p_i$, $f_q \to z_i$ (hits occupied $z_i$, leaves $M(b)$ with $\sigma = 1 \implies \mathcal{N}$ by Lemma 3), and $f_q \to g_q$ (answered by $g_q \to o_i$, yielding $\{z_i, o_i\} \cup M_{-i}(b) \in \mathcal{P}$ by Lemma 3b, since $M_{-i}(b)$ is clean outside $D_i$ with $\sigma(M_{-i}(b)) = 0$).
  2. From $\{f_q, p_i\} \cup M_{-i}(b)$ (arena XOR is $2+i$), every move except $f_q \to g_q$ is immediately losing:
     - $f_q \to s$ leaves $\sigma = 2+i \ne 0$ ($\mathcal{N}$); $f_q \to w_a$ ($a \ne 2+i$) leaves $\sigma = a \oplus (2+i) \ne 0$ ($\mathcal{N}$);
     - $f_q \to z_i$ yields $\{z_i, p_i\} \cup M_{-i}(b)$, answered by $p_i \to u_{i,1}$ (yielding $\{z_i, u_{i,1}\} \cup M_{-i}(b) \in \mathcal{P}$ by Lemma 3b);
     - $p_i \to y$ ($y \in \{s, o_i\} \cup U_i$, so $\mathrm{rk}(y) \in \{0, 1, \dots, i+1\}$): answered by $f_q \to s$ if $\mathrm{rk}(y) = 0$ (clean, $\sigma = 0 \implies \mathcal{P}$ by Lemma 3), by $f_q \to z_i$ if $\mathrm{rk}(y) = 1$ (note $z_i$ is empty and $y \in \{o_i, u_{i,1}\}$, yielding $\{z_i, y\} \cup M_{-i}(b) \in \mathcal{P}$ by Lemma 3b), or by $f_q \to w_{\mathrm{rk}(y)}$ if $2 \le \mathrm{rk}(y) \le i+1$ (since $i+1 < 2+i = \omega$; clean, $\sigma = 0 \implies \mathcal{P}$ by Lemma 3);
     - $x \to s$ ($x \in M_{-i}(b)$): arena XOR is $t := 1 \oplus (2+i)$. Since $2+i \ge 2$ and $\mathrm{GMAX} = 2^L - 1$ is closed under $\oplus$, we have $t \in \{2, \dots, \mathrm{GMAX}\} \setminus \{2+i\}$; answered by $f_q \to w_t$ (clean, $\sigma = 0 \implies \mathcal{P}$ by Lemma 3);
     - $z_k \to p_k$ or $o_k \to r_k$ ($k \ne i$, new vertex $y$ with $r_y \in \{2+k, m+2+k\}$): arena XOR is $t := 1 \oplus (2+i) \oplus r_y$. By XOR closure of $\{0, \dots, \mathrm{GMAX}\}$, $t \in \{0, \dots, \mathrm{GMAX}\}$. Moreover $t \ne 1$ (since $r_y \ne 2+i$, as $k \ne i$ and $m+2+k > m+1 \ge 2+i$) and $t \ne 2+i$ (since $r_y \ge 2 > 1$). Thus $t \in \{0, 2, \dots, \mathrm{GMAX}\} \setminus \{2+i\}$, answered by $f_q \to s$ (if $t = 0$) or $f_q \to w_t$ (if $t \ge 2$), giving a clean position with $\sigma = 0 \implies \mathcal{P}$ by Lemma 3.
     *(For example, when $m = 5, i = 4, k = 3$, $r_y = 10$ gives $t = 1 \oplus 6 \oplus 10 = 13 \le 15 = \mathrm{GMAX}$, showing why $\mathrm{GMAX} = 2^L - 1$ rather than $2m+1$ is required.)*
  3. From $\{g_q, p_i\} \cup M_{-i}(b)$, the identical check (with $g_q \to o_i$ in place of $f_q \to z_i$, so $g_q \to o_i$ answered by $p_i \to u_{i,1}$ and $p_i \to u_{i,1}$ answered by $g_q \to o_i$ both yield $\{o_i, u_{i,1}\} \cup M_{-i}(b) \in \mathcal{P}$ by Lemma 3b) shows every move except $p_i \to o_i$ and $g_q \to h_q$ is immediately losing.
  4. From $\{g_q, o_i\} \cup M_{-i}(b)$ and $\{h_q, o_i\} \cup M_{-i}(b)$ (clean, arena XOR is $1$), every move except $g_q \to h_q$ (resp. $h_q \to S_{q_n}$) is immediately losing: $g_q \to o_i$ / $h_q \to o_i$ hits occupied $o_i$ leaving $\sigma = 1$ ($\mathcal{N}$ by Lemma 3); $o_i \to r_i$ yields arena XOR $m+2+i \ne 2+i$ (answered by $g_q \to w_{m+2+i}$ / $h_q \to w_{m+2+i}$, clean $\sigma = 0 \implies \mathcal{P}$ by Lemma 3); and for $k \ne i$, $z_k \to p_k$ / $o_k \to r_k$ yields arena XOR in $\{2, \dots, 2m+1\} \setminus \{2+i\}$ (answered identically by Lemma 3).

- **(P3) `FLIP10(i, q_n)` gadget ($\omega = m + 2 + i$):** Suppose $b_i = 1$ ($o_i \in M(b)$, $z_i \notin M(b)$). Swapping $z_i \leftrightarrow o_i$, $p_i \leftrightarrow r_i$, $U_i \leftrightarrow V_i$, and $2+i \leftrightarrow m+2+i$ gives the exact symmetric statement (all non-clean 2-token replies produce $\{z_i, o_i\}$, $\{o_i, v_{i,1}\}$, or $\{z_i, v_{i,1}\}$ together with $M_{-i}(b)$, all in $\mathcal{P}$ by Lemma 3b; all ranks in $\{s, z_i\} \cup V_i$ lie in $\{0, \dots, m+i+1\}$, strictly below $\omega = m+2+i$; $z_i \to p_i$ has rank $2+i \ne \omega$; and for $k \ne i$, $r_y \in \{2+k, m+2+k\}$ satisfies $r_y \ne \omega$ and $r_y \ge 2$). $\square$

---

## 5. Completeness and Soundness

### Lemma 4 (Completeness)
For every $(q, b) \in W$, $\{S_q\} \cup M(b) \in \mathcal{N}$ in $G_{\mathcal{ND}}$.

**Proof.** We induct on the least $t \ge 0$ with $(q, b) \in W_t$.
- **$t = 0$ ($\delta(q) = \mathtt{ACCEPT}$):** Player 1 moves $S_q \to w_1$, reaching $\{w_1\} \cup M(b)$ ($\sigma = 1 \oplus 1 = 0 \implies \mathcal{P}$ by Lemma 3).
- **$t + 1$:**
  - $\mathtt{EXISTS}(q_a, q_b)$: Pick $r \in \{0, 1\}$ with $(q_r, b) \in W_t$ (writing $q_0 = q_a, q_1 = q_b$). Player 1 plays $S_q \to \mathrm{ex}_r$. By (P1), every move by Player 2 except $\mathrm{ex}_r \to S_{q_r}$ loses immediately; $\mathrm{ex}_r \to S_{q_r}$ reaches $\{S_{q_r}\} \cup M(b) \in \mathcal{N}$ by induction.
  - $\mathtt{FORALL}(q_a, q_b)$: Player 1 plays $S_q \to \mathrm{fa}_q$. By (P1), Player 2 must move to $S_{q_a}$ or $S_{q_b}$; both lie in $W_t$, so Player 1 wins by induction.
  - $\mathtt{BRANCH}(i, q_a, q_b)$: If $b_i = 0$ ($z_i \in M(b)$), Player 1 plays $S_q \to c0_q$. Moving $c0_q \to z_i$ hits occupied $z_i$ leaving $M(b)$ ($\sigma = 1 \implies \mathcal{N}$), and all other non-control moves lose by (P1), so Player 2 must play $c0_q \to S_{q_a}$ ($\in \mathcal{N}$ by induction). The case $b_i = 1$ is symmetric via $c1_q$.
  - $\mathtt{FLIP01}(i, q_n)$ (so $b_i = 0$): Player 1 plays $S_q \to f_q$. By (P2.1), Player 2 must play $z_i \to p_i$, reaching $\{f_q, p_i\} \cup M_{-i}(b)$. Player 1 plays $f_q \to g_q$, reaching $\{g_q, p_i\} \cup M_{-i}(b)$. By (P2.3), Player 2 must play either:
    - $p_i \to o_i$, reaching $\{g_q, o_i\} \cup M_{-i}(b)$, whereupon Player 1 plays $g_q \to h_q$, reaching $\{h_q, o_i\} \cup M_{-i}(b)$; or
    - $g_q \to h_q$, reaching $\{h_q, p_i\} \cup M_{-i}(b)$, whereupon Player 1 plays $p_i \to o_i$, reaching the same position $\{h_q, o_i\} \cup M_{-i}(b)$.
    By (P2.4), Player 2 must then play $h_q \to S_{q_n}$, reaching $\{S_{q_n}\} \cup M(b[i \mapsto 1]) \in \mathcal{N}$ by induction.
  - $\mathtt{FLIP10}(i, q_n)$ (so $b_i = 1$): Symmetric by (P3). $\square$

### Lemma 5 (Soundness)
For every $(q, b) \notin W$ satisfying the well-formedness invariant ($b_i = 0$ if $\delta(q) = \mathtt{FLIP01}(i, \cdot)$ and $b_i = 1$ if $\delta(q) = \mathtt{FLIP10}(i, \cdot)$), we have $\{S_q\} \cup M(b) \in \mathcal{D}$ in $G_{\mathcal{ND}}$.

**Proof.** Let $I$ be the set of all positions $\{S_q\} \cup M(b)$ where $(q, b) \notin W$ and $(q, b)$ satisfies the well-formedness invariant (note that $(q_0, b^{(0)})$ satisfies it since $q_0$ is not a flip state, and every control transition preserves it). We give explicit non-losing strategies for **both** Player 2 and Player 1 starting from any position in $I$; since neither player can force a win, $I \subseteq \mathcal{D}$.

- **Player 2's non-losing strategy** (from $\{S_q\} \cup M(b) \in I$, Player 1 to move): If Player 1 plays a punishment-losing move, Player 2 switches to a finite-ply win by (P1). Otherwise ($\delta(q) \ne \mathtt{ACCEPT}$ since $(q, b) \notin W$):
  - $\mathtt{LOOP}$: Player 1 plays $S_q \to \mathrm{lp}_q$; Player 2 replies $\mathrm{lp}_q \to S_q$ (staying in $I$).
  - $\mathtt{EXISTS}(q_a, q_b)$: Player 1 plays $S_q \to \mathrm{ex}_r$ ($r \in \{0, 1\}$); Player 2 replies $\mathrm{ex}_r \to S_{q_r}$ (in $I$, since $(q, b) \notin W$ forces both $(q_a, b), (q_b, b) \notin W$).
  - $\mathtt{FORALL}(q_a, q_b)$: Player 1 plays $S_q \to \mathrm{fa}_q$; Player 2 picks a branch $q' \in \{q_a, q_b\}$ with $(q', b) \notin W$ (exists since $(q, b) \notin W$) and plays $\mathrm{fa}_q \to S_{q'}$ (in $I$).
  - $\mathtt{BRANCH}(i, q_a, q_b)$: Assume $b_i = 0$ ($z_i \in M(b)$, $o_i \notin M(b)$). If Player 1 plays $S_q \to c1_q$, Player 2 plays $c1_q \to o_i$ (reaching $\{o_i\} \cup M(b) = \{z_i, o_i\} \cup M_{-i}(b) \in \mathcal{P}$ by Lemma 3b, winning in finite plies!). If Player 1 plays $S_q \to c0_q$, Player 2 plays $c0_q \to S_{q_a}$ (in $I$). Case $b_i = 1$ is symmetric (yielding $\{z_i, o_i\} \cup M_{-i}(b) \in \mathcal{P}$ by Lemma 3b).
  - $\mathtt{FLIP01}(i, q_n)$ ($b_i = 0$): Player 1 plays $S_q \to f_q$; Player 2 plays $z_i \to p_i$; by (P2.2) Player 1 must play $f_q \to g_q$ (else loses immediately); Player 2 plays $p_i \to o_i$; by (P2.4) Player 1 must play $g_q \to h_q$ (else loses immediately); Player 2 plays $h_q \to S_{q_n}$, reaching $\{S_{q_n}\} \cup M(b[i \mapsto 1]) \in I$ (since $(q, b) \notin W \implies (q_n, b[i \mapsto 1]) \notin W$).
  - $\mathtt{FLIP10}(i, q_n)$ ($b_i = 1$): Symmetric by (P3).

  Thus Player 2 never loses, so $I \subseteq \mathcal{P} \cup \mathcal{D}$.

- **Player 1's non-losing strategy** (from $\{S_q\} \cup M(b) \in I$, Player 1 to move):
  - $\mathtt{LOOP}$: Player 1 plays $S_q \to \mathrm{lp}_q$; by (P1) Player 2 must reply $\mathrm{lp}_q \to S_q$ (staying in $I$).
  - $\mathtt{EXISTS}(q_a, q_b)$: Player 1 plays $S_q \to \mathrm{ex0}_q$; by (P1) Player 2 must reply $\mathrm{ex0}_q \to S_{q_a}$ (in $I$).
  - $\mathtt{FORALL}(q_a, q_b)$: Player 1 plays $S_q \to \mathrm{fa}_q$; by (P1) Player 2 must move to $S_{q_a}$ or $S_{q_b}$. If Player 2 chooses a state in $W$, Player 1 switches to the forced finite-ply winning strategy of Lemma 4; otherwise the play stays in $I$.
  - $\mathtt{BRANCH}(i, q_a, q_b)$: If $b_i = 0$, Player 1 plays $S_q \to c0_q$, forcing $c0_q \to S_{q_a}$ (in $I$, since $c0_q \to z_i$ leaves $M(b) \in \mathcal{N}$ and all other moves lose by (P1)); symmetric if $b_i = 1$.
  - $\mathtt{FLIP01}(i, q_n)$ / $\mathtt{FLIP10}(i, q_n)$: Player 1 plays the exact same sequence as in Lemma 4, forcing $\{S_{q_n}\} \cup M(b') \in I$ (or winning immediately if Player 2 deviates).

  Thus Player 1 never loses, so $I \subseteq \mathcal{N} \cup \mathcal{D}$.

Combining both inclusions yields $I \subseteq (\mathcal{P} \cup \mathcal{D}) \cap (\mathcal{N} \cup \mathcal{D}) = \mathcal{D}$. $\square$

---

## 6. Proof of Theorem 1

For any `WF-ABRM-LOOP` $\mathcal{M}$:
- In $G_{\mathcal{ND}}$: by Lemmas 4 and 5, $\mathcal{M}$ accepts $\implies T_0 \in \mathcal{N}$, and $\mathcal{M}$ rejects $\implies T_0 \in \mathcal{D}$.
- In $G_{\mathcal{PD}}$: from $\{\mathrm{START0}\} \cup M(b^{(0)})$, every move except $\mathrm{START0} \to S_{q_0}$ is immediately losing by (P1), and $\mathrm{START0} \to S_{q_0}$ reaches $\{S_{q_0}\} \cup M(b^{(0)})$, which lies in $\mathcal{N}$ if $\mathcal{M}$ accepts and in $\mathcal{D}$ if $\mathcal{M}$ rejects. Hence $\mathcal{M}$ accepts $\implies T_0 \in \mathcal{P}$, and $\mathcal{M}$ rejects $\implies T_0 \in \mathcal{D}$.

Therefore:
- $G_{\mathcal{ND}}$ reduces `WF-ABRM-LOOP` to deciding $\mathcal{N}$ (and, using $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$, to deciding $\mathcal{D}$ and $\mathcal{P} \cup \mathcal{D}$, as well as computing the 3-way outcome in $\{\mathcal{N}, \mathcal{P}, \mathcal{D}\}$).
- $G_{\mathcal{PD}}$ reduces `WF-ABRM-LOOP` to deciding $\mathcal{P}$ (and, via $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$, to deciding $\mathcal{N} \cup \mathcal{D}$ and $\mathcal{N} \cup \mathcal{P}$).

Together with Section 1 ($\mathsf{EXPTIME}$ membership, `Hit` $\equiv$ `Remove`, $k$-type embedding) and Lemma 1, every part of Theorem 1 follows. $\square$

---

## 7. Zero-Float Verification Summary

Standalone script: [verify.py](file:///Users/kolin/Documents/open-math/targets/fraenkel-cs0106019-hit-cyclic/verify.py) (enforces via AST check: zero floats, zero complex literals, zero division operators, stdlib only: `ast`, `collections`, `random`, `sys`).

Command:
```bash
.venv/bin/python -B -W error -u targets/fraenkel-cs0106019-hit-cyclic/verify.py
```

Observed output (exit code `0`):
```text
Suite 1 Lemma 3 exhaustive m=1: gmax=3, clean_states=32 PASS (0 D)
Suite 1 Lemma 3 exhaustive m=3: gmax=7, clean_states=13440 PASS (0 D)
Suite 1b-bis Lemma 3b non-clean 2-token pairs m in {1,3}: 114/114 ALL P PASS
Suite 1c punishment XOR-closure odd m in {1,3,5,7,9,11}: PASS (m=5 witness t=13 <= gmax=15)
Suite 1d symbolic FLIP01/FLIP10 deviation check m in {1,3,5,7}: PASS
Suite 2 handcrafted WF-ABRM-LOOP -> Hit (15 cases, incl. full-universe): PASS (nd_states=133333, pd_states=138469)
Suite 3 random WF-ABRM-LOOP -> Hit: m=1 50/50 {'N': 13, 'D': 37} (25 P-vs-D), m=3 20/20 {'N': 5, 'D': 15} (10 P-vs-D) PASS (total_states=769561)
Suite 4 ATM -> WF-ABRM-LOOP -> Hit: 4 multi-cell/ternary compiler checks + 2 full E2E Hit checks [(0, True), (1, False)] PASS (states=198428)
PASS
```

## References
- Chandra, A. K., Kozen, D. C., & Stockmeyer, L. J. (1981). Alternation. *J. ACM* 28(1):114–133 (`doi:10.1145/322234.322243`), Theorem 3.4 ($\mathsf{APSPACE} = \mathsf{EXPTIME}$).
- Demaine, E. D. (2001). Playing Games with Algorithms: Algorithmic Combinatorial Game Theory. `arXiv:cs/0106019v2`, §4.3.
- Fraenkel, A. S., & Goldschmidt, E. (1987). PSPACE-hardness of some combinatorial games. *J. Combin. Theory Ser. A* 46(1):21–38.
