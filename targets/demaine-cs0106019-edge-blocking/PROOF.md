# Proof: Edge Blocking on General Directed Graphs is $\mathsf{EXPTIME}$-Complete

- **Target:** `demaine-cs0106019-edge-blocking`
- **Primary sources:**
  - Aviezri S. Fraenkel and Elisheva Goldschmidt, *"PSPACE-hardness of some combinatorial games"*, *J. Combin. Theory Ser. A* **46**(1):21–38 (1987, `[FG87]`).
  - Erik D. Demaine and Robert A. Hearn, *"Playing Games with Algorithms: Algorithmic Combinatorial Game Theory"*, `arXiv:cs/0106019v2` (22 Apr 2008), §4.3 (*Games of Pursuit*), p. 10.
  - Dariusz Dereniowski, *"The Complexity of Node Blocking for Dags"*, `arXiv:0802.3513` (24 Feb 2008), §1 (open-problem table entry `$?^*$` for general Edge Blocking).
- **Result label:** Written proof (mechanically verified on small and end-to-end instances by exact zero-float computation in [`verify.py`](verify.py)); awaits independent check and blind audit.

---

## 1. Formal Problem Statement and Main Theorem

From `arXiv:cs/0106019v2` (§4.3, p. 10) and `arXiv:0802.3513` (§1):

> **Definition (Edge Blocking).** An instance of *Edge Blocking* is a pair $(G, S_0)$ consisting of a finite directed graph $G = (V, E_L \cup E_R)$ with directed arc sets $E_L, E_R \subseteq V \times V$ for Left (Player 1) and Right (Player 2) respectively, together with an initial subset of occupied vertices $S_0 \subseteq V$ holding indistinguishable tokens (at most one token per vertex). Players alternate moves, with Left moving first. On Left's turn from configuration $S \subseteq V$, a legal move chooses an arc $(u, v) \in E_L$ with $u \in S$ and $v \notin S$ and replaces $S$ by $(S \setminus \{u\}) \cup \{v\}$. On Right's turn, a legal move chooses $(u, v) \in E_R$ with $u \in S$ and $v \notin S$ and replaces $S$ by $(S \setminus \{u\}) \cup \{v\}$. Under *normal play*, a player with no legal move on their turn loses (and the opponent wins); infinite play is a *draw* (tie).

Under optimal play, every finite instance $(G, S_0)$ has a unique outcome in $\{W_L, W_R, D\}$ (Left forced win, Right forced win, or draw).

*Convention note.* In `[FG87]` and `arXiv:0802.3513` (§1), each arc is assigned to exactly one player ($E_L \cap E_R = \emptyset$, simple loopless directed graph), whereas `arXiv:cs/0106019v2` allows arbitrary subsets $E_L, E_R \subseteq V \times V$. Our hardness construction produces **simple loopless directed graphs** with **disjoint** arc sets $E_L \cap E_R = \emptyset$ and maximum total out-degree $\Delta^+(G) \le 4$; therefore our completeness results hold identically under both conventions.

> **Theorem 1 (Exact Complexity of Edge Blocking).** Determining the outcome of Edge Blocking on general directed graphs is $\mathsf{EXPTIME}$-complete. Specifically, even when restricted to simple loopless directed graphs with disjoint arc sets $E_L \cap E_R = \emptyset$ and maximum out-degree at most $4$:
> 1. **First-player win (`EB-FIRST-WIN`):** deciding whether $(G, S_0)$ has outcome $W_L$ is $\mathsf{EXPTIME}$-complete;
> 2. **Second-player win (`EB-SECOND-WIN`):** deciding whether $(G, S_0)$ has outcome $W_R$ is $\mathsf{EXPTIME}$-complete;
> 3. **Draw (`EB-DRAW`):** deciding whether $(G, S_0)$ has outcome $D$ is $\mathsf{EXPTIME}$-complete;
> 4. **Non-losing (`EB-NON-LOSING`):** deciding whether $(G, S_0)$ has outcome in $\{W_L, D\}$ is $\mathsf{EXPTIME}$-complete;
> 5. **Outcome classification:** computing the exact outcome in $\{W_L, W_R, D\}$ is $\mathsf{EXPTIME}$-complete.

---

## 2. Upper Bound: Membership in $\mathsf{EXPTIME}$

Let $(G, S_0)$ be an instance of Edge Blocking with $n = |V|$ and $k = |S_0| \le n$. Because every move preserves the number of tokens, every reachable configuration is a $k$-element subset of $V$. Define the directed configuration graph $\mathcal{G} = (\mathcal{S}, \mathcal{A})$ by
$$\mathcal{S} = \binom{V}{k} \times \{L, R\},$$
with an arc $((S, P), (S', \overline{P})) \in \mathcal{A}$ whenever $S'$ is obtained from $S$ by a legal move of player $P \in \{L, R\}$ (where $\overline{L} = R$ and $\overline{R} = L$). Then $|\mathcal{S}| = 2\binom{n}{k} \le 2^{n+1}$, and each vertex of $\mathcal{G}$ has out-degree at most $kn \le n^2$, so $|\mathcal{A}| \le 2n^2 \cdot 2^n$.

Standard retrograde attractor labeling classifies every state $x \in \mathcal{S}$ as $\mathsf{W}$ (current player wins), $\mathsf{L}$ (current player loses), or $\mathsf{D}$ (draw):

1. Initialize $\mathrm{rem}(x) := \deg^+_{\mathcal{G}}(x)$ for all $x \in \mathcal{S}$, and push every $x$ with $\mathrm{rem}(x) = 0$ onto a FIFO queue with label $\mathsf{L}$.
2. While the queue is nonempty, pop $x$ and iterate over all predecessors $y$ with $(y, x) \in \mathcal{A}$ that are still unlabeled:
   - if $x$ is labeled $\mathsf{L}$, label $y$ as $\mathsf{W}$ and push $y$;
   - if $x$ is labeled $\mathsf{W}$, decrement $\mathrm{rem}(y)$; if $\mathrm{rem}(y)$ reaches $0$, label $y$ as $\mathsf{L}$ and push $y$.
3. Label every remaining unlabeled state $x \in \mathcal{S}$ as $\mathsf{D}$.

**Correctness and runtime.** By induction on the queue order, a state is labeled $\mathsf{W}$ (resp. $\mathsf{L}$) if and only if the current player can force a win (resp. the opponent can force a win) in finitely many plies. For the remaining unlabeled set $U$, no state in $U$ has an arc to an $\mathsf{L}$-state (otherwise it would have been labeled $\mathsf{W}$), and every state in $U$ has at least one arc back into $U$ (otherwise all its successors would be $\mathsf{W}$-states and it would have been labeled $\mathsf{L}$). Hence from any $x \in U$, both players can keep play inside $U$ indefinitely and never lose, so $x$ is a draw. Each arc of $\mathcal{G}$ is traversed at most once, so the algorithm computes the exact outcome of $(S_0, L)$ in deterministic time $O(|\mathcal{S}| + |\mathcal{A}|) = O(n^2 \cdot 2^n) \subseteq \mathsf{EXPTIME}$.

---

## 3. Intermediate Model: Well-Formed Alternating Bit-Register Machines

To make the $\mathsf{EXPTIME}$-hardness reduction completely transparent and self-contained from $\mathsf{EXPTIME} = \mathsf{APSPACE}$, we introduce an elementary finite-control register machine.

> **Definition (Well-Formed ABRM).** A *well-formed Alternating Bit-Register Machine* (WF-ABRM) is a tuple $\mathcal{M} = (m, Q, \delta, q_0, b^{(0)})$ where:
> - $m \ge 2$ is the number of binary registers (bits) indexed $1, \dots, m$, with initial bit vector $b^{(0)} \in \{0, 1\}^m$;
> - $Q$ is a finite set of control states with start state $q_0 \in Q$;
> - $\delta$ assigns to each $q \in Q$ one of seven primitive instructions:
>   1. `ACCEPT`,
>   2. `REJECT`,
>   3. `EXISTS(q_a, q_b)` ($q_a, q_b \in Q$),
>   4. `FORALL(q_a, q_b)` ($q_a, q_b \in Q$),
>   5. `BRANCH(i, q_a, q_b)` ($i \in \{1, \dots, m\}$, $q_a, q_b \in Q$),
>   6. `FLIP01(i, q_next)` ($i \in \{1, \dots, m\}$, $q_{\mathrm{next}} \in Q$),
>   7. `FLIP10(i, q_next)` ($i \in \{1, \dots, m\}$, $q_{\mathrm{next}} \in Q$).
> - **Precondition-guard (well-formedness) property:**
>   - $\delta(q_0)$ is neither `FLIP01` nor `FLIP10`;
>   - no `EXISTS`, `FORALL`, `FLIP01`, or `FLIP10` instruction has a `FLIP01` or `FLIP10` state as a target;
>   - for every `BRANCH(i, q_a, q_b)`: if $\delta(q_a)$ is a flip instruction then it is `FLIP01(i, ·)` on the *same* bit $i$; if $\delta(q_b)$ is a flip instruction then it is `FLIP10(i, ·)` on the *same* bit $i$.

Call a configuration $(q, b) \in Q \times \{0, 1\}^m$ **precondition-valid** if $\delta(q) = \texttt{FLIP01}(i, \cdot) \implies b_i = 0$ and $\delta(q) = \texttt{FLIP10}(i, \cdot) \implies b_i = 1$. Let $\mathrm{PV}(\mathcal{M})$ denote the set of precondition-valid configurations. Note that $(q_0, b^{(0)}) \in \mathrm{PV}(\mathcal{M})$, and every legal instruction transition from a state in $\mathrm{PV}(\mathcal{M})$ remains in $\mathrm{PV}(\mathcal{M})$.

**Acceptance semantics.** For $b \in \{0, 1\}^m$, $i \in \{1, \dots, m\}$, and $c \in \{0, 1\}$, let $b^{(i \mapsto c)}$ denote $b$ with coordinate $i$ set to $c$. Define the least fixed point $W(\mathcal{M}) = \bigcup_{t \ge 0} W_t(\mathcal{M}) \subseteq \mathrm{PV}(\mathcal{M})$ inductively:
- $W_0(\mathcal{M}) = \{ (q, b) \in \mathrm{PV}(\mathcal{M}) : \delta(q) = \texttt{ACCEPT} \}$.
- For $t \ge 0$, $(q, b) \in W_{t+1}(\mathcal{M})$ iff $(q, b) \in W_t(\mathcal{M})$ or $(q, b) \in \mathrm{PV}(\mathcal{M})$ and:
  - $\delta(q) = \texttt{EXISTS}(q_a, q_b)$ and $\{(q_a, b), (q_b, b)\} \cap W_t(\mathcal{M}) \ne \emptyset$;
  - $\delta(q) = \texttt{FORALL}(q_a, q_b)$ and $\{(q_a, b), (q_b, b)\} \subseteq W_t(\mathcal{M})$;
  - $\delta(q) = \texttt{BRANCH}(i, q_a, q_b)$ and $(q_a, b) \in W_t(\mathcal{M})$ (when $b_i = 0$) or $(q_b, b) \in W_t(\mathcal{M})$ (when $b_i = 1$);
  - $\delta(q) = \texttt{FLIP01}(i, q_{\mathrm{next}})$ (so $b_i = 0$) and $(q_{\mathrm{next}}, b^{(i \mapsto 1)}) \in W_t(\mathcal{M})$;
  - $\delta(q) = \texttt{FLIP10}(i, q_{\mathrm{next}})$ (so $b_i = 1$) and $(q_{\mathrm{next}}, b^{(i \mapsto 0)}) \in W_t(\mathcal{M})$.

We say $\mathcal{M}$ *accepts* iff $(q_0, b^{(0)}) \in W(\mathcal{M})$.

> **Lemma 1 ($\mathsf{EXPTIME}$ reduces to WF-ABRM).** For every language $L \in \mathsf{EXPTIME}$, there is a polynomial-time computable function mapping each $w \in \Sigma^*$ to a WF-ABRM $\mathcal{M}_w$ such that $w \in L \iff \mathcal{M}_w$ accepts.

*Proof.* By Chandra, Kozen, and Stockmeyer (`[CKS81]`, *J. ACM* **28**(1):114–133, $\mathsf{ASPACE}(s(n)) = \bigcup_{c>0} \mathsf{DTIME}(c^{s(n)})$ for $s(n) \ge \log n$, hence $\mathsf{EXPTIME} = \mathsf{APSPACE}$), there exist a polynomial $p(n) \ge \max(n, 2)$ and a fixed single-tape alternating Turing machine $M = (Q_M, \Sigma, \Gamma, \delta_M, q_{\mathrm{init}}, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ with $Q_M = Q_\exists \sqcup Q_\forall \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, $|\Gamma| \ge 2$, blank symbol $\sqcup \in \Gamma$, and transition relation $\delta_M : (Q_\exists \cup Q_\forall) \times \Gamma \to \mathcal{P}(Q_M \times \Gamma \times \{-1, 0, +1\})$, such that on every input $w \in \Sigma^n$:
- from the initial configuration $C_{\mathrm{init}}(w) = (q_{\mathrm{init}}, 1, w_1 \dots w_n \sqcup^{p(n)-n})$, every reachable configuration keeps its tape head inside $\{1, \dots, p(n)\}$;
- $w \in L \iff C_{\mathrm{init}}(w) \in W(M, w)$, where $W(M, w) = \bigcup_{t \ge 0} W_t(M, w)$ is the standard alternating least fixed point ($W_0$ consists of configurations in $q_{\mathrm{acc}}$ and universal configurations with no outgoing transitions; $W_{t+1}$ adds existential configurations having at least one successor in $W_t$ and universal configurations having all successors in $W_t$).

Fix a constant $k = \lceil \log_2 |\Gamma| \rceil \ge 1$ and an injection $\mathrm{enc} : \Gamma \hookrightarrow \{0, 1\}^k$. Given $w \in \Sigma^n$, construct $\mathcal{M}_w = (m, Q, \delta, q_0, b^{(0)})$ as follows:
1. Set $m = \max(2, k \cdot p(n)) \ge 2$. Tape cell $h \in \{1, \dots, p(n)\}$ is stored in bits $(h-1)k + 1, \dots, hk$. Define $b^{(0)} \in \{0, 1\}^m$ to encode $w_1 \dots w_n \sqcup^{p(n)-n}$ (padding any unused bits if $k p(n) < 2$ with $0$).
2. Include global halting states `GLOBAL_ACC` (`ACCEPT`) and `GLOBAL_REJ` (`REJECT`). For each $(q, h) \in Q_M \times \{1, \dots, p(n)\}$, introduce an entry state `E(q, h)`:
   - If $q = q_{\mathrm{acc}}$, set $\delta(\texttt{E}(q, h)) = \texttt{ACCEPT}$; if $q = q_{\mathrm{rej}}$, set $\delta(\texttt{E}(q, h)) = \texttt{REJECT}$.
   - If $q \in Q_\exists \cup Q_\forall$:
     - **Read phase:** Build a complete binary tree of depth $k$ rooted at `E(q, h)` using $2^k - 1$ `BRANCH` instructions testing bits $(h-1)k + 1, \dots, hk$ in order. Any leaf whose $k$-bit string is not in $\mathrm{enc}(\Gamma)$ jumps to `GLOBAL_REJ`.
     - **Choice phase:** For each $\sigma \in \Gamma$, let $\delta_M(q, \sigma) = \{\tau_1, \dots, \tau_d\}$. If $d = 0$, route the leaf for $\mathrm{enc}(\sigma)$ to `GLOBAL_REJ` (if $q \in Q_\exists$) or `GLOBAL_ACC` (if $q \in Q_\forall$). Otherwise, for each $\tau_j = (q', \sigma', \Delta)$:
       - If $h + \Delta \notin \{1, \dots, p(n)\}$ (which can occur only for unreachable $(q, h)$), define its write-chain entry to be `GLOBAL_REJ`.
       - Otherwise, let $h' = h + \Delta$ and $(c_1, \dots, c_k) = \mathrm{enc}(\sigma')$. Build a $k$-step **write chain** from `W(q, h, \sigma, j, 1)` to `E(q', h')`: for each $r = 1, \dots, k$ with bit index $i_r = (h-1)k + r$ and next state `next_r` (meaning `W(..., r+1)` for $r < k$ and `E(q', h')` for $r = k$),
         - if $c_r = 1$, set `W(..., r)` to `BRANCH(i_r, F01(..., r), next_r)` and private state `F01(..., r)` to `FLIP01(i_r, next_r)`;
         - if $c_r = 0$, set `W(..., r)` to `BRANCH(i_r, next_r, F10(..., r))` and private state `F10(..., r)` to `FLIP10(i_r, next_r)`.
       - Connect the read-tree leaf for $\mathrm{enc}(\sigma)$ to the write-chain entries for $\tau_1, \dots, \tau_d$ via a binary tree of $d - 1$ `EXISTS` instructions (if $q \in Q_\exists$) or `FORALL` instructions (if $q \in Q_\forall$); if $d = 1$, jump directly to the single write-chain entry.
3. Set $q_0 = \texttt{E}(q_{\mathrm{init}}, 1)$.

**Well-formedness and size.** Every `F01` (resp. `F10`) state is entered solely from the $0$-branch (resp. $1$-branch) of its private `BRANCH` on the same bit $i_r$, and exits to a `BRANCH`, `ACCEPT`, or `REJECT` state; $q_0$ is a `BRANCH`, `ACCEPT`, or `REJECT` state. Thus $\mathcal{M}_w$ is a WF-ABRM. Since $M$ is fixed, $k, |Q_M|, |\Gamma|, \max |\delta_M|$ are constants, so $|Q| = O(p(n))$ and $\mathcal{M}_w$ is constructed in polynomial time.

**Correctness.** For any reachable ATM configuration $C = (q, h, T)$ with bit encoding $b(T) \in \{0, 1\}^m$, executing the read tree at `E(q, h)` deterministically reaches the leaf for $\sigma = T_h$ without modifying $b(T)$; the choice tree implements an $\exists$-disjunction (for $q \in Q_\exists$) or $\forall$-conjunction (for $q \in Q_\forall$) over $\tau_j = (q', \sigma', \Delta) \in \delta_M(q, \sigma)$; and each write chain deterministically updates bits $(h-1)k+1, \dots, hk$ from $\mathrm{enc}(\sigma)$ to $\mathrm{enc}(\sigma')$ without modifying any other bit, arriving at `E(q', h+\Delta)`. By a straightforward induction on the least-fixed-point rank $t \ge 0$, for every reachable configuration $C = (q, h, T)$ we have $C \in W(M, w) \iff (\texttt{E}(q, h), b(T)) \in W(\mathcal{M}_w)$. Setting $C = C_{\mathrm{init}}(w)$ proves $w \in L \iff \mathcal{M}_w$ accepts. $\square$

---

## 4. Reduction from WF-ABRM to Edge Blocking

Given any WF-ABRM $\mathcal{M} = (m, Q, \delta, q_0, b^{(0)})$ (with $m \ge 2$), construct an Edge Blocking instance $(G_{\mathcal{M}}, S_0)$ with $G_{\mathcal{M}} = (V, E_L \sqcup E_R)$ as follows.

### 4.1 Vertices and Arcs

Partition $V = V_{\mathrm{life}} \sqcup V_{\mathrm{dead}} \sqcup V_{\mathrm{mem}} \sqcup V_{\mathrm{ctrl}}$, with $V_{\mathrm{ctrl}} = V_{\mathrm{ctrl}}^L \sqcup V_{\mathrm{ctrl}}^R$:

1. **Global Right-life 2-cycle** $V_{\mathrm{life}} = \{\texttt{life}_1, \texttt{life}_2\}$:
   - $E_R$-arcs: $(\texttt{life}_1, \texttt{life}_2)$ and $(\texttt{life}_2, \texttt{life}_1)$.
   - $E_L$-arcs leaving $V_{\mathrm{life}}$: none.
2. **Global dead sink** $V_{\mathrm{dead}} = \{\texttt{dead}\}$:
   - Outgoing arcs (of either color): none.
3. **Memory cells** $V_{\mathrm{mem}} = \bigcup_{i=1}^m \{z_i, o_i\}$:
   - For each $i \in \{1, \dots, m\}$, $E_L$-arcs: $(z_i, o_i)$ and $(o_i, z_i)$.
   - $E_R$-arcs leaving $V_{\mathrm{mem}}$: none.
4. **Control gadgets** $V_{\mathrm{ctrl}} = V_{\mathrm{ctrl}}^L \sqcup V_{\mathrm{ctrl}}^R$: for each instruction state $q \in Q$, introduce an entry vertex $q \in V_{\mathrm{ctrl}}^L$ and auxiliary vertices and arcs according to $\delta(q)$:

| Instruction $\delta(q)$ | Auxiliary vertices | Outgoing $E_L$-arcs | Outgoing $E_R$-arcs |
|---|---|---|---|
| `ACCEPT` | none | $(q, \texttt{life}_1), (q, \texttt{life}_2)$ | $(q, \texttt{dead})$ |
| `REJECT` | none | none | $(q, \texttt{dead})$ |
| `EXISTS(q_a, q_b)` | $\texttt{ex0}_q, \texttt{ex1}_q \in V_{\mathrm{ctrl}}^R$ | $(q, \texttt{ex0}_q), (q, \texttt{ex1}_q)$; $(\texttt{ex0}_q, \texttt{life}_{1,2})$; $(\texttt{ex1}_q, \texttt{life}_{1,2})$ | $(q, \texttt{dead})$; $(\texttt{ex0}_q, q_a)$; $(\texttt{ex1}_q, q_b)$ |
| `FORALL(q_a, q_b)` | $\texttt{fa}_q \in V_{\mathrm{ctrl}}^R$ | $(q, \texttt{fa}_q)$; $(\texttt{fa}_q, \texttt{life}_{1,2})$ | $(q, \texttt{dead})$; $(\texttt{fa}_q, q_a), (\texttt{fa}_q, q_b)$ |
| `BRANCH(i, q_a, q_b)` | $\texttt{c0}_q, \texttt{c1}_q \in V_{\mathrm{ctrl}}^R$ | $(q, \texttt{c0}_q), (q, \texttt{c1}_q)$; $(\texttt{c0}_q, \texttt{life}_{1,2})$; $(\texttt{c1}_q, \texttt{life}_{1,2})$ | $(q, \texttt{dead})$; $(\texttt{c0}_q, z_i), (\texttt{c0}_q, q_a)$; $(\texttt{c1}_q, o_i), (\texttt{c1}_q, q_b)$ |
| `FLIP01(i, q_next)` | $d_q \in V_{\mathrm{ctrl}}^L$, $f'_q \in V_{\mathrm{ctrl}}^R$ | $(q, f'_q)$; $(d_q, f'_q)$; $(f'_q, \texttt{life}_{1,2})$ | $(q, d_q)$; $(d_q, \texttt{dead})$; $(f'_q, o_i), (f'_q, q_{\mathrm{next}})$ |
| `FLIP10(i, q_next)` | $d_q \in V_{\mathrm{ctrl}}^L$, $f'_q \in V_{\mathrm{ctrl}}^R$ | $(q, f'_q)$; $(d_q, f'_q)$; $(f'_q, \texttt{life}_{1,2})$ | $(q, d_q)$; $(d_q, \texttt{dead})$; $(f'_q, z_i), (f'_q, q_{\mathrm{next}})$ |

Here $(v, \texttt{life}_{1,2})$ abbreviates the two arcs $(v, \texttt{life}_1)$ and $(v, \texttt{life}_2)$. In `FORALL(q_a, q_b)`, if $q_a = q_b$, the set $\{(\texttt{fa}_q, q_a), (\texttt{fa}_q, q_b)\}$ contributes one single arc $(\texttt{fa}_q, q_a)$ (no parallel edges).

### 4.2 Initial Configuration $S_0$

Place $m + 2$ tokens on:
$$S_0 = \{\texttt{life}_1,\; q_0\} \cup \{z_i : b_i^{(0)} = 0\} \cup \{o_i : b_i^{(0)} = 1\}.$$
Left moves first from $S_0$.

---

## 5. Correctness Proof

> **Lemma 2 (Graph Structure, Disjointness, Bounded Out-Degree, and Size).** The graph $G_{\mathcal{M}} = (V, E_L \sqcup E_R)$ is a simple loopless directed graph with $E_L \cap E_R = \emptyset$, $|V| \le 3 + 2m + 3|Q|$, total out-degree $\Delta^+(G_{\mathcal{M}}) \le 4$, and is constructible in polynomial time from $\mathcal{M}$.

*Proof.* The vertex bound $|V| \le 3 + 2m + 3|Q|$ holds because $|V_{\mathrm{life}}| = 2$, $|V_{\mathrm{dead}}| = 1$, $|V_{\mathrm{mem}}| = 2m$, and each $q \in Q$ contributes at most $3$ vertices to $V_{\mathrm{ctrl}}$. For disjointness $E_L \cap E_R = \emptyset$ and absence of self-loops $(u, u)$, inspect outgoing arcs by the partition block of their tail $u$:
- $u \in V_{\mathrm{mem}}$: outgoing arcs lie exclusively in $E_L$ and connect $z_i \ne o_i$;
- $u \in V_{\mathrm{life}}$: outgoing arcs lie exclusively in $E_R$ and connect $\texttt{life}_1 \ne \texttt{life}_2$;
- $u \in V_{\mathrm{dead}}$: out-degree $0$;
- $u \in V_{\mathrm{ctrl}}^R$: every outgoing $E_L$-arc enters $V_{\mathrm{life}}$, whereas every outgoing $E_R$-arc enters $V_{\mathrm{mem}} \cup V_{\mathrm{ctrl}}^L$. Since $V_{\mathrm{life}}$, $V_{\mathrm{mem}} \cup V_{\mathrm{ctrl}}^L$, and $V_{\mathrm{ctrl}}^R$ are pairwise disjoint, there is neither overlap nor any self-loop;
- $u \in V_{\mathrm{ctrl}}^L$: every outgoing $E_L$-arc enters $V_{\mathrm{ctrl}}^R \cup V_{\mathrm{life}}$, whereas every outgoing $E_R$-arc enters either $\texttt{dead} \in V_{\mathrm{dead}}$ or $d_q$ (from $u = q \ne d_q$). Since $(V_{\mathrm{ctrl}}^R \cup V_{\mathrm{life}}) \cap (V_{\mathrm{dead}} \cup V_{\mathrm{ctrl}}^L) = \emptyset$, there is neither overlap nor any self-loop.

Finally, checking every row of the table, each vertex in $V_{\mathrm{life}} \cup V_{\mathrm{dead}} \cup V_{\mathrm{mem}}$ has out-degree $\le 1$, each vertex in $V_{\mathrm{ctrl}}^L$ has out-degree $\le 3$, and each vertex in $V_{\mathrm{ctrl}}^R$ has out-degree $\le 4$ (at most $2$ arcs in $E_L$ and at most $2$ arcs in $E_R$). Hence $\Delta^+(G_{\mathcal{M}}) \le 4$. $\square$

> **Lemma 3 (Token-Count Invariant and Four Regimes).** In every configuration $S \subseteq V$ reachable from $S_0$, exactly one of the following four mutually exclusive regimes holds:
> 1. **Active:** $|S \cap V_{\mathrm{ctrl}}| = 1$, $|S \cap V_{\mathrm{life}}| = 1$, $|S \cap V_{\mathrm{dead}}| = 0$, and $|S \cap \{z_i, o_i\}| = 1$ for every $i \in \{1, \dots, m\}$.
> 2. **Plugged-Life:** $|S \cap V_{\mathrm{ctrl}}| = 0$, $|S \cap V_{\mathrm{life}}| = 2$, $|S \cap V_{\mathrm{dead}}| = 0$, and $|S \cap \{z_i, o_i\}| = 1$ for every $i$.
> 3. **Dead-Control:** $|S \cap V_{\mathrm{ctrl}}| = 0$, $|S \cap V_{\mathrm{life}}| = 1$, $|S \cap V_{\mathrm{dead}}| = 1$, and $|S \cap \{z_i, o_i\}| = 1$ for every $i$.
> 4. **Absorbed-Control:** $|S \cap V_{\mathrm{ctrl}}| = 0$, $|S \cap V_{\mathrm{life}}| = 1$, $|S \cap V_{\mathrm{dead}}| = 0$, and there is a unique $i^* \in \{1, \dots, m\}$ with $|S \cap \{z_{i^*}, o_{i^*}\}| = 2$, while $|S \cap \{z_i, o_i\}| = 1$ for all $i \ne i^*$.
>
> Furthermore:
> - **(a) Immediate Right loss in Plugged-Life:** In any Plugged-Life configuration $S$, Right has **zero** legal moves.
> - **(b) Eternal Right survival in Dead/Absorbed-Control:** No legal move by either player can exit Dead-Control or Absorbed-Control, and in both regimes Right always has a legal move (oscillating the unique token in $V_{\mathrm{life}}$). Consequently, Left has no forced winning strategy from any Dead-Control or Absorbed-Control state (on either player's turn).
> - **(c) Eternal Left mobility ($m \ge 2$):** In every reachable configuration $S$ (in all four regimes), Left has at least one legal move. Consequently, Right never has a forced winning strategy from $(S_0, L)$.

*Proof.* Inspecting all arcs of $G_{\mathcal{M}}$, no arc leaves $V_{\mathrm{life}}$, no arc leaves $V_{\mathrm{dead}}$, and no arc leaves $\{z_i, o_i\}$ for any $i$. In particular, no arc enters $V_{\mathrm{ctrl}}$ from outside $V_{\mathrm{ctrl}}$. In $S_0$, the token counts are $(|S_0 \cap V_{\mathrm{ctrl}}|, |S_0 \cap V_{\mathrm{life}}|, |S_0 \cap V_{\mathrm{dead}}|, |S_0 \cap \{z_i, o_i\}|) = (1, 1, 0, 1\text{ for all }i)$, which is Active. Any legal move from an Active configuration either moves a token within $V_{\mathrm{life}}$, within some $\{z_i, o_i\}$, or within $V_{\mathrm{ctrl}}$ (staying Active), or moves the unique token in $V_{\mathrm{ctrl}}$ into $V_{\mathrm{life}}$ (entering Plugged-Life), into $\texttt{dead}$ (entering Dead-Control), or into some $\{z_{i^*}, o_{i^*}\}$ (entering Absorbed-Control). Once $|S \cap V_{\mathrm{ctrl}}| = 0$, every subsequent move stays within $V_{\mathrm{life}}$ or within some $\{z_i, o_i\}$, so the regime can never change again.

For **(a)**: in Plugged-Life, $S \subseteq V_{\mathrm{life}} \cup V_{\mathrm{mem}}$ and $V_{\mathrm{life}} \subseteq S$. Every $u \in V_{\mathrm{mem}}$ has $N_R^+(u) = \emptyset$, and every $u \in V_{\mathrm{life}}$ has $N_R^+(u) \subseteq V_{\mathrm{life}} \subseteq S$, so Right has no legal move.

For **(b)**: once in Dead-Control or Absorbed-Control, $|S \cap V_{\mathrm{life}}| = 1$ holds forever; thus on every Right turn, the unique token in $V_{\mathrm{life}}$ can move along its outgoing $E_R$-arc to the unoccupied vertex of $V_{\mathrm{life}}$. Hence Right can never run out of moves.

For **(c)**: in every one of the four regimes, at least $m - 1 \ge 1$ memory cells $i$ satisfy $|S \cap \{z_i, o_i\}| = 1$ (since $m \ge 2$), giving Left at least one legal move $(z_i, o_i)$ or $(o_i, z_i)$. Thus Left can never run out of moves. $\square$

---

For any Active configuration $S$, define its encoded bit vector $b(S) \in \{0, 1\}^m$ by $b_i(S) = 1 \iff o_i \in S$ (equivalently $z_i \notin S$). For $(q, b) \in Q \times \{0, 1\}^m$, we write $S \sim (q, b)$ if $S$ is Active, $S \cap V_{\mathrm{ctrl}} = \{q\}$, and $b(S) = b$ (regardless of whether the unique life token is on $\texttt{life}_1$ or $\texttt{life}_2$). Note that $S_0 \sim (q_0, b^{(0)})$.

**Forced Right-Exit Observation.** Suppose $S$ is Active with $S \cap V_{\mathrm{ctrl}} = \{v\}$ for some $v \in V_{\mathrm{ctrl}}^R$, and it is Right's turn. Because $(v, \texttt{life}_1), (v, \texttt{life}_2) \in E_L$ and $|S \cap V_{\mathrm{life}}| = 1$: if Right moves the life token (leaving $v$ occupied), Left immediately moves $v$ to the unique unoccupied vertex of $V_{\mathrm{life}}$, entering Plugged-Life and winning on the spot by Lemma 3(a). Since $N_R^+(u) = \emptyset$ for all $u \in V_{\mathrm{mem}}$, every non-immediately-losing move of Right from $(S, R)$ must move the control token out of $v$ along an arc in $E_R$.

> **Lemma 4 (Completeness: $\mathcal{M}$ accepts $\implies$ $(G_{\mathcal{M}}, S_0)$ is a Left win $W_L$).** For every $t \ge 0$, every precondition-valid $(q, b) \in W_t(\mathcal{M})$, and every configuration $S \sim (q, b)$, Left has a forced winning strategy from $(S, L)$.

*Proof.* By induction on $t \ge 0$.

- **Base case $t = 0$ ($\delta(q) = \texttt{ACCEPT}$):** Because $(q, \texttt{life}_1), (q, \texttt{life}_2) \in E_L$ and $|S \cap V_{\mathrm{life}}| = 1$, Left moves $q$ to the unique unoccupied vertex in $V_{\mathrm{life}}$, entering Plugged-Life; Right immediately loses by Lemma 3(a).

- **Inductive step ($t \to t+1$):** Let $(q, b) \in W_{t+1}(\mathcal{M}) \setminus W_t(\mathcal{M})$ be precondition-valid and let $S \sim (q, b)$. Since $S$ is Active with $S \cap V_{\mathrm{ctrl}} = \{q\}$, every control vertex $v \in V_{\mathrm{ctrl}} \setminus \{q\}$ is unoccupied.
  1. **$\delta(q) = \texttt{EXISTS}(q_a, q_b)$:** At least one of $(q_a, b), (q_b, b)$ lies in $W_t(\mathcal{M})$ and (by well-formedness) is precondition-valid; without loss of generality assume $(q_a, b) \in W_t(\mathcal{M})$. Left moves $q \xrightarrow{E_L} \texttt{ex0}_q \in V_{\mathrm{ctrl}}^R$. By the Forced Right-Exit Observation, Right must move out of $\texttt{ex0}_q$ along its unique outgoing $E_R$-arc $(\texttt{ex0}_q, q_a)$ (else Left wins on the next turn), reaching $S' \sim (q_a, b)$ with Left to move, where Left wins by the induction hypothesis.
  2. **$\delta(q) = \texttt{FORALL}(q_a, q_b)$:** Both $(q_a, b)$ and $(q_b, b)$ lie in $W_t(\mathcal{M})$ and are precondition-valid. Left moves $q \xrightarrow{E_L} \texttt{fa}_q \in V_{\mathrm{ctrl}}^R$. By the Forced Right-Exit Observation, Right must move along $(\texttt{fa}_q, q_a)$ or $(\texttt{fa}_q, q_b)$, reaching $S' \sim (q_a, b)$ or $S' \sim (q_b, b)$, where Left wins by the induction hypothesis.
  3. **$\delta(q) = \texttt{BRANCH}(i, q_a, q_b)$:** If $b_i = 0$, then $z_i \in S$ and $(q_a, b) \in W_t(\mathcal{M})$ is precondition-valid (by well-formedness, even if $q_a$ is `FLIP01(i, ·)`). Left moves $q \xrightarrow{E_L} \texttt{c0}_q \in V_{\mathrm{ctrl}}^R$. In the resulting configuration $S_1$, we still have $z_i \in S_1$, so the arc $(\texttt{c0}_q, z_i) \in E_R$ is **blocked**. By the Forced Right-Exit Observation, Right's only non-immediately-losing move is $\texttt{c0}_q \xrightarrow{E_R} q_a$, reaching $S' \sim (q_a, b)$, where Left wins by the induction hypothesis. The case $b_i = 1$ is identical with $\texttt{c1}_q$, $o_i \in S_1$ blocking $(\texttt{c1}_q, o_i)$, and $q_b$.
  4. **$\delta(q) = \texttt{FLIP01}(i, q_{\mathrm{next}})$:** By precondition-validity, $b_i = 0$, so $z_i \in S$ and $o_i \notin S$; moreover, $(q_{\mathrm{next}}, b') \in W_t(\mathcal{M})$ is precondition-valid where $b' = b^{(i \mapsto 1)}$. Left plays the memory flip $z_i \xrightarrow{E_L} o_i$, yielding an Active configuration $S_1$ with $S_1 \cap V_{\mathrm{ctrl}} = \{q\}$, $b(S_1) = b'$ (hence $o_i \in S_1$), and Right to move. Because $N_R^+(u) = \emptyset$ for all $u \in V_{\mathrm{mem}}$ and $N_R^+(q) = \{d_q\}$, Right has **exactly two** legal moves from $S_1$:
     - Right moves the unique token in $V_{\mathrm{life}}$ to the other vertex of $V_{\mathrm{life}}$, leaving $q$ occupied and $b(S_2) = b'$; Left responds $q \xrightarrow{E_L} f'_q \in V_{\mathrm{ctrl}}^R$.
     - Right moves $q \xrightarrow{E_R} d_q$, preserving $b(S_2) = b'$; Left responds $d_q \xrightarrow{E_L} f'_q \in V_{\mathrm{ctrl}}^R$.
     In either branch, Left reaches an Active configuration $S_3$ (Right to move) with $S_3 \cap V_{\mathrm{ctrl}} = \{f'_q\}$ and $b(S_3) = b'$. Since $o_i \in S_3$, the arc $(f'_q, o_i) \in E_R$ is **blocked**. By the Forced Right-Exit Observation, Right's only non-immediately-losing move is $f'_q \xrightarrow{E_R} q_{\mathrm{next}}$, reaching $S_4 \sim (q_{\mathrm{next}}, b')$, where Left wins by the induction hypothesis.
  5. **$\delta(q) = \texttt{FLIP10}(i, q_{\mathrm{next}})$:** Completely symmetric to Case 4, exchanging $z_i \leftrightarrow o_i$ and $0 \leftrightarrow 1$.

Applying the lemma to $(q_0, b^{(0)}) \in W(\mathcal{M})$ and $S_0 \sim (q_0, b^{(0)})$ shows that Left has a forced win from $(S_0, L)$. $\square$

> **Lemma 5 (Soundness: $\mathcal{M}$ does not accept $\implies$ $(G_{\mathcal{M}}, S_0)$ is a draw $D$).** Let $\overline{W} = \mathrm{PV}(\mathcal{M}) \setminus W(\mathcal{M})$. From any configuration $S \sim (q, b)$ with $(q, b) \in \overline{W}$ and Left to move, Right has a strategy that never runs out of legal moves. In particular, if $(q_0, b^{(0)}) \notin W(\mathcal{M})$, then $(G_{\mathcal{M}}, S_0)$ has exact outcome $D$.

*Proof.* We specify a strategy for Right maintaining the following invariant at the start of Left's turn: either the game has entered Dead-Control or Absorbed-Control (from which Right survives forever by Lemma 3(b)), or the game is at a canonical configuration $S \sim (q, b)$ with $(q, b) \in \overline{W}$.

Suppose it is Left's turn at $S \sim (q, b)$ with $(q, b) \in \overline{W}$. Since $W_0(\mathcal{M}) \subseteq W(\mathcal{M})$, we have $\delta(q) \ne \texttt{ACCEPT}$. Because $N_L^+(u) = \emptyset$ for $u \in V_{\mathrm{life}}$, every legal Left move from $S$ is either a memory flip in some $\{z_j, o_j\}$ or a move along an outgoing $E_L$-arc from $q$. We analyze all six remaining instruction types:

1. **$\delta(q) = \texttt{REJECT}$:** $N_L^+(q) = \emptyset$, so Left must make a memory flip, leaving $q \in S_1$ and $\texttt{dead} \notin S_1$. Right immediately plays $q \xrightarrow{E_R} \texttt{dead}$, entering Dead-Control.
2. **$\delta(q) = \texttt{EXISTS}(q_a, q_b)$:** Since $(q, b) \notin W(\mathcal{M})$ and $\mathcal{M}$ is well-formed, both $(q_a, b)$ and $(q_b, b)$ lie in $\overline{W}$.
   - If Left makes a memory flip, $q$ stays occupied and Right plays $q \xrightarrow{E_R} \texttt{dead}$ (Dead-Control).
   - If Left moves $q \xrightarrow{E_L} \texttt{ex0}_q$ (resp. $\texttt{ex1}_q$), Right plays $\texttt{ex0}_q \xrightarrow{E_R} q_a$ (resp. $\texttt{ex1}_q \xrightarrow{E_R} q_b$), reaching $S' \sim (q_a, b)$ (resp. $(q_b, b)$) inside $\overline{W}$.
3. **$\delta(q) = \texttt{FORALL}(q_a, q_b)$:** Since $(q, b) \notin W(\mathcal{M})$ and $\mathcal{M}$ is well-formed, at least one $q^* \in \{q_a, q_b\}$ satisfies $(q^*, b) \in \overline{W}$.
   - If Left makes a memory flip, Right plays $q \xrightarrow{E_R} \texttt{dead}$ (Dead-Control).
   - Otherwise Left must move $q \xrightarrow{E_L} \texttt{fa}_q$, and Right replies $\texttt{fa}_q \xrightarrow{E_R} q^*$, reaching $S' \sim (q^*, b)$ inside $\overline{W}$.
4. **$\delta(q) = \texttt{BRANCH}(i, q_a, q_b)$:**
   - If Left makes a memory flip, Right plays $q \xrightarrow{E_R} \texttt{dead}$ (Dead-Control).
   - If Left moves $q \xrightarrow{E_L} \texttt{c0}_q$:
     - if $b_i = 1$, then $z_i \notin S_1$ is unoccupied, so Right immediately plays $\texttt{c0}_q \xrightarrow{E_R} z_i$, entering Absorbed-Control (since $o_i \in S_1$ already, both $z_i, o_i$ are now occupied);
     - if $b_i = 0$, then $(q_a, b) \in \overline{W}$ (precondition-valid by well-formedness), and Right plays $\texttt{c0}_q \xrightarrow{E_R} q_a$, reaching $S' \sim (q_a, b)$.
   - If Left moves $q \xrightarrow{E_L} \texttt{c1}_q$: symmetrically, if $b_i = 0$ then $o_i \notin S_1$ and Right plays $\texttt{c1}_q \xrightarrow{E_R} o_i$ (Absorbed-Control); if $b_i = 1$ then $(q_b, b) \in \overline{W}$ and Right plays $\texttt{c1}_q \xrightarrow{E_R} q_b$, reaching $S' \sim (q_b, b)$.
5. **$\delta(q) = \texttt{FLIP01}(i, q_{\mathrm{next}})$:** Since $(q, b) \in \overline{W} \subseteq \mathrm{PV}(\mathcal{M})$, we have $b_i = 0$ (so $z_i \in S$ and $o_i \notin S$) and $(q_{\mathrm{next}}, b') \in \overline{W}$ where $b' = b^{(i \mapsto 1)}$. Consider all possible legal Left moves from $S$:
   - *Subcase 5a (Left moves $q \xrightarrow{E_L} f'_q$ directly):* Then $o_i \notin S_1$ remains unoccupied, and Right immediately plays $f'_q \xrightarrow{E_R} o_i$, entering Absorbed-Control.
   - *Subcase 5b (Left flips a wrong cell $j \ne i$):* Then $q \in S_1$, $d_q \notin S_1$, and $o_i \notin S_1$. Right replies $q \xrightarrow{E_R} d_q$, reaching an Active configuration $S_2$ (Left to move) with $S_2 \cap V_{\mathrm{ctrl}} = \{d_q\}$ and $o_i \notin S_2$. On Left's next turn from $S_2$, the unique outgoing $E_L$-arc from $d_q$ is $(d_q, f'_q)$:
     - if Left makes any memory flip (including $z_i \to o_i$), then $d_q$ stays occupied and Right immediately plays $d_q \xrightarrow{E_R} \texttt{dead}$ (Dead-Control);
     - if Left moves $d_q \xrightarrow{E_L} f'_q$, then $o_i$ is still unoccupied in $S_3$, so Right immediately plays $f'_q \xrightarrow{E_R} o_i$ (Absorbed-Control).
   - *Subcase 5c (Left plays the authorized flip $z_i \xrightarrow{E_L} o_i$):* Then $q \in S_1$, $d_q \notin S_1$, and $b(S_1) = b'$. Right plays $q \xrightarrow{E_R} d_q$, reaching $S_2$ with $S_2 \cap V_{\mathrm{ctrl}} = \{d_q\}$ and $b(S_2) = b'$. On Left's next turn from $S_2$:
     - if Left makes any memory flip, $d_q$ stays occupied and Right plays $d_q \xrightarrow{E_R} \texttt{dead}$ (Dead-Control);
     - if Left moves $d_q \xrightarrow{E_L} f'_q$, then $b(S_3) = b'$ and Right plays $f'_q \xrightarrow{E_R} q_{\mathrm{next}}$, reaching $S' \sim (q_{\mathrm{next}}, b')$ with $(q_{\mathrm{next}}, b') \in \overline{W}$.
6. **$\delta(q) = \texttt{FLIP10}(i, q_{\mathrm{next}})$:** Completely symmetric to Case 5, exchanging $z_i \leftrightarrow o_i$ and $0 \leftrightarrow 1$.

In every case, Right executes a legal move and re-establishes the invariant (either entering Dead/Absorbed-Control forever or returning to a canonical state in $\overline{W}$). Thus Right never loses against any strategy of Left. Combined with Lemma 3(c) (Left also always has a legal move because $m \ge 2$), optimal play from $(S_0, L)$ is a draw $D$. $\square$

---

## 6. Proof of Theorem 1 (All Five Outcome Formulations)

- **Membership in $\mathsf{EXPTIME}$:** Proved in §2 for full 3-way outcome classification $\{W_L, W_R, D\}$, hence also for all four decision problems (`EB-FIRST-WIN`, `EB-SECOND-WIN`, `EB-DRAW`, `EB-NON-LOSING`).
- **Part 1 (`EB-FIRST-WIN`) and Part 3 (`EB-DRAW`):** For any $L \in \mathsf{EXPTIME}$, compose Lemma 1 ($w \mapsto \mathcal{M}_w$) with the polynomial-time construction of §4 ($\mathcal{M}_w \mapsto (G_{\mathcal{M}_w}, S_0)$). By Lemmas 2, 4, and 5, $G_{\mathcal{M}_w}$ is simple, loopless, arc-disjoint ($E_L \cap E_R = \emptyset$), has $\Delta^+(G_{\mathcal{M}_w}) \le 4$, and satisfies:
  $$w \in L \implies \mathrm{outcome}(G_{\mathcal{M}_w}, S_0) = W_L, \qquad w \notin L \implies \mathrm{outcome}(G_{\mathcal{M}_w}, S_0) = D.$$
  Thus `EB-FIRST-WIN` is $\mathsf{EXPTIME}$-hard. Since $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$ and $(G_{\mathcal{M}_w}, S_0)$ has outcome $D$ iff $w \notin L$, `EB-DRAW` is also $\mathsf{EXPTIME}$-hard.
- **Part 2 (`EB-SECOND-WIN`) and Part 4 (`EB-NON-LOSING`):** Given $(G_{\mathcal{M}_w} = (V, E_L \sqcup E_R), S_0)$, construct $(G' = (V', E'_L \sqcup E'_R), S'_0)$ by swapping the two arc colors ($E'_L := E_R$, $E'_R := E_L$), adding one fresh vertex $\texttt{init}_L \notin V$, adding the three arcs
  $$(\texttt{init}_L, q_0) \in E'_L, \qquad (\texttt{init}_L, \texttt{life}_1) \in E'_R, \qquad (\texttt{init}_L, \texttt{life}_2) \in E'_R,$$
  and setting $S'_0 = (S_0 \setminus \{q_0\}) \cup \{\texttt{init}_L\}$. Clearly $G'$ remains simple, loopless, arc-disjoint ($E'_L \cap E'_R = \emptyset$), and satisfies $\Delta^+(G') \le 4$ (as $\deg^+_{G'}(\texttt{init}_L) = 3$). Because $\texttt{init}_L$ has in-degree $0$ and $N_{E'_L}^+(u) = N_R^+(u) = \emptyset$ for all $u \in V_{\mathrm{mem}}$, Left has **exactly two** legal moves from $(S'_0, L)$:
  1. Left moves $\texttt{life}_1 \xrightarrow{E'_L} \texttt{life}_2$: then $\texttt{init}_L$ remains occupied and $\texttt{life}_1$ is empty, so Right immediately moves $\texttt{init}_L \xrightarrow{E'_R} \texttt{life}_1$, occupying both vertices of $V_{\mathrm{life}}$ and leaving $V_{\mathrm{ctrl}} \cup \{\texttt{init}_L\}$ empty; by Lemma 3(a) (with colors swapped), Left has zero legal moves and immediately loses (outcome $W_R$).
  2. Left moves $\texttt{init}_L \xrightarrow{E'_L} q_0$: this reaches $(S_0, R)$ in the color-swapped graph $(V, E_R \sqcup E_L)$ (and $\texttt{init}_L$ can never be re-entered). By Lemmas 4 and 5 with Left and Right swapped, $(S_0, R)$ has outcome $W_R$ if $w \in L$ and outcome $D$ if $w \notin L$.
  Hence under optimal play from $(S'_0, L)$,
  $$w \in L \implies \mathrm{outcome}(G', S'_0) = W_R, \qquad w \notin L \implies \mathrm{outcome}(G', S'_0) = D.$$
  Therefore `EB-SECOND-WIN` is $\mathsf{EXPTIME}$-hard, and (since $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$ and $\mathrm{outcome}(G', S'_0) \in \{W_L, D\} \iff w \notin L$) `EB-NON-LOSING` is also $\mathsf{EXPTIME}$-hard.
- **Part 5 (Outcome classification):** Immediately $\mathsf{EXPTIME}$-complete from Parts 1–2 and §2. $\blacksquare$

---

## 7. Exact Computational Verification

The standalone zero-float verification script [`verify.py`](verify.py) implements the exact ATM-to-ABRM compiler (Lemma 1), both Edge Blocking reductions (§4 and §6), and both full-space $\binom{|V|}{k} \times \{L, R\}$ and reachable-graph exact retrograde solvers (§2). Running `.venv/bin/python targets/demaine-cs0106019-edge-blocking/verify.py` verifies with zero floating-point operations and zero true divisions:
1. State-by-state agreement between the full $\binom{|V|}{k} \cdot 2$ retrograde solver and the reachable-graph solver on small instances;
2. Every structural property of Lemma 2 ($E_L \cap E_R = \emptyset$, looplessness, $\Delta^+ \le 4$, partition hygiene) and every reachable-state invariant of Lemma 3 (four-regime partition, 0 Right moves in Plugged-Life, eternal survival `D` in Dead/Absorbed-Control, Left mobility for $m \ge 2$) across **53,096+** reachable configurations;
3. Exact match of `EB-FIRST-WIN` (`W`/`D`) and `EB-SECOND-WIN` (`L`/`D`) across targeted adversarial anti-cheat instances, **200** randomized cyclic WF-ABRMs (`200/200` first-player, `50/50` second-player), and all **9** inputs of an end-to-end multi-symbol ($\Gamma = \{0, 1, \_\}$, $k = 2$, space $2$, $|V| = 289$) cyclic single-tape ATM.
