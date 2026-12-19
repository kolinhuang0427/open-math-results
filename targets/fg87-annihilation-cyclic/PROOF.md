# Exact Complexity of Impartial Annihilation, Hit, and Remove on Cyclic and Acyclic Directed Graphs

**Status:** Written proof, mechanically verified on exact retrograde solvers, unit gadgets, binary counters, and end-to-end cyclic/acyclic machines (not peer-reviewed; pending independent check, blind Pro audit, and Gate 2/3 novelty checks).  
**Author:** `attack-d-4` · **Date:** `2026-12-14`

---

## 1. Formal Problem Definitions and Main Results

### Verbatim Open Problems (`arXiv:cs/0106019v2`, `sanitized.tex` L726–744)

In their survey of algorithmic combinatorial game theory — E. D. Demaine and R. A. Hearn, *"Playing Games with Algorithms: Algorithmic Combinatorial Game Theory"*, in *Games of No Chance 3* (MSRI Publications 56, Cambridge Univ. Press, 2009), `arXiv:cs/0106019v2` (§4.3, pp. 9–10, `sanitized.tex` L726–744) — the authors summarize the classical impartial token-collision games introduced by Fraenkel & Yesha (1979) and Fraenkel & Goldschmidt (1987):

> *"A generalization of this impartial game, called **Annihilation**, is when two (or more) types of tokens are distinguished, and each type of token can travel along only a certain subset of the edges. As before, if a token is moved to a vertex containing a token (of any type), both tokens are **annihilated** (removed). Determining the outcome of this game was proved NP-hard [Fraenkel-Yesha-1979] and later PSPACE-hard [Fraenkel-Goldschmidt-1987]. For acyclic graphs, the problem is PSPACE-complete [Fraenkel-Goldschmidt-1987]. **The precise complexity for cyclic graphs remains open.** ... A related impartial game, called **Remove**, has the same rules as Annihilation except that when a token is moved to a vertex containing another token, only the moved token is removed. This game was also proved NP-hard using a reduction similar to that for Annihilation [Fraenkel-Yesha-1979], **but otherwise its complexity seems open.** The analogous impartial game in which just the unmoved token is removed, called **Hit**, is PSPACE-complete for acyclic graphs [Fraenkel-Goldschmidt-1987], **but its precise complexity remains open for cyclic graphs.**"*

(The open status of cyclic `Annihilation` and cyclic `Hit` is likewise recorded as `$?^*$` in Dereniowski, `arXiv:0802.3513v1`, §1 table, `report.tex` L133–137.)

### Formal Game Definitions (2-Type Impartial `Annihilation`, `Hit`, and `Remove`)

An instance of **$r$-type impartial `Annihilation` / `Hit` / `Remove`** (for $r = 2$ types, called **red** [type 1] and **blue** [type 2]) consists of a finite directed graph $G = (V, E_1 \cup E_2)$ with arc sets $E_1, E_2 \subseteq V \times V$ together with disjoint initial token sets $R_0, B_0 \subseteq V$ (red tokens on $R_0$, blue tokens on $B_0$, at most one token per vertex).

Two players alternate turns. On either player's turn from a configuration $(R, B)$ (with $R \cap B = \emptyset$), a legal move selects a token at some $u \in R$ and an arc $(u, v) \in E_1$ (or a token at some $u \in B$ and an arc $(u, v) \in E_2$), and updates $(R, B)$ as follows:
- **Move to empty vertex ($v \notin R \cup B$):** replace $u$ by $v$ in its token set.
- **Collision with a token at $v \in R \cup B$:**
  - **`Annihilation`:** both the moved token at $u$ and the unmoved token at $v$ are removed.
  - **`Hit`:** the unmoved token at $v$ is removed, and the moved token lands on $v$.
  - **`Remove`:** the moved token at $u$ is removed, and the unmoved token remains on $v$.
- **Same-type collision convention (`ST=COLLIDE` vs. `ST=BLK`):** Under `arXiv:cs/0106019v2` L729, collisions occur with "a token (of any type)" (`ST=COLLIDE`), whereas `arXiv:0802.3513v1` L99–100 forbids moving a token onto a vertex occupied by a token of the *same* type (`ST=BLK`). Every construction in this paper guarantees structurally that **no same-type collision is ever attempted in any reachable configuration**; hence every theorem holds identically under both conventions.
- **Normal play:** A player with no legal move on their turn loses (and the opponent wins); infinite play is a **draw**. Under optimal play, every finite instance has a unique outcome in $\{\mathsf{N}, \mathsf{P}, \mathsf{D}\}$ (first-player forced win $\mathsf{N}$, second-player forced win $\mathsf{P}$, or draw $\mathsf{D}$).

### Main Theorems

We settle all four open questions from the quoted paragraph simultaneously:

**Theorem 1 (Cyclic `Annihilation` is $\mathsf{EXPTIME}$-Complete).**  
*Determining the outcome of $2$-type impartial `Annihilation` on general (cyclic) directed graphs is $\mathsf{EXPTIME}$-complete. Even when restricted to simple loopless directed graphs with disjoint arc sets $E_1 \cap E_2 = \emptyset$ and zero reachable same-type collisions (so `ST=ANN` and `ST=BLK` coincide), all five formulations — deciding $\mathsf{N}$ (first-player win), deciding $\mathsf{P}$ (second-player win), deciding $\mathsf{D}$ (draw), deciding $\mathsf{N} \cup \mathsf{D}$ (non-losing), and computing the $3$-way outcome in $\{\mathsf{N}, \mathsf{P}, \mathsf{D}\}$ — are $\mathsf{EXPTIME}$-complete.*

**Theorem 2 (Cyclic `Hit` is $\mathsf{EXPTIME}$-Complete).**  
*Determining the outcome of $2$-type impartial `Hit` on general (cyclic) directed graphs is $\mathsf{EXPTIME}$-complete across all five outcome formulations, even on simple loopless directed graphs with $E_1 \cap E_2 = \emptyset$ and zero reachable same-type collisions (`ST=HIT` and `ST=BLK` coincide).*

**Theorem 3 (Cyclic `Remove` is $\mathsf{EXPTIME}$-Complete).**  
*Determining the outcome of $2$-type impartial `Remove` on general (cyclic) directed graphs is $\mathsf{EXPTIME}$-complete across all five outcome formulations, even on simple loopless directed graphs with $E_1 \cap E_2 = \emptyset$ and zero reachable same-type collisions (`ST=REM` and `ST=BLK` coincide).*

**Theorem 4 (Acyclic / DAG `Remove` is $\mathsf{PSPACE}$-Complete).**  
*Determining the outcome of $2$-type impartial `Remove` on acyclic directed graphs (DAGs) is $\mathsf{PSPACE}$-complete, even on simple loopless DAGs ($E_1 \cup E_2$ acyclic) with $E_1 \cap E_2 = \emptyset$ and zero reachable same-type collisions (`ST=REM` and `ST=BLK` coincide).*

---

## 2. Upper Bounds ($\mathsf{EXPTIME}$ for Cyclic Digraphs; $\mathsf{PSPACE}$ for DAG `Remove`)

### Membership in $\mathsf{EXPTIME}$ (All Three Games on General Digraphs)
Let $G = (V, E_1, \dots, E_r)$ ($n = |V|$) be any $r$-type instance of `Annihilation`, `Hit`, or `Remove` (under `ST=COLLIDE` or `ST=BLK`). Because each vertex initially holds at most one token and every collision removes at least one of the two colliding tokens, every reachable configuration assigns each vertex either "empty" or one of the $r$ token types; thus the configuration graph $\mathcal{G} = (\mathcal{S}, \mathcal{A})$ has $|\mathcal{S}| \le (r + 1)^n$ vertices (for $r = 2$, $|\mathcal{S}| \le 3^n$; even if $r$ is part of the input, at most $n$ distinct token types occur initially so $|\mathcal{S}| \le (n + 1)^n = 2^{O(n \log n)}$). Each configuration has at most $n^2$ outgoing moves, so $|\mathcal{A}| \le n^2 (r + 1)^n$.

Standard retrograde attractor labeling on $(\mathcal{S}, \mathcal{A})$ computes the exact outcome partition $\mathcal{S} = \mathrm{Win}(\mathcal{G}) \sqcup \mathrm{Lose}(\mathcal{G}) \sqcup \mathrm{Draw}(\mathcal{G})$ in $O(|\mathcal{S}| + |\mathcal{A}|)$ time:
1. Initialize $\mathrm{rem}(x) := \deg^+_{\mathcal{G}}(x)$ for all $x \in \mathcal{S}$. Push all $x$ with $\mathrm{rem}(x) = 0$ onto a FIFO queue with label $\mathsf{P}$ ($\mathrm{Lose}$).
2. Pop $x$ from the queue; for every unlabeled predecessor $y$ with $(y, x) \in \mathcal{A}$:
   - if $x$ is labeled $\mathsf{P}$, label $y$ as $\mathsf{N}$ ($\mathrm{Win}$) and push $y$;
   - if $x$ is labeled $\mathsf{N}$, decrement $\mathrm{rem}(y)$, and if $\mathrm{rem}(y) = 0$, label $y$ as $\mathsf{P}$ ($\mathrm{Lose}$) and push $y$.
3. Label all remaining unlabeled states as $\mathsf{D}$ ($\mathrm{Draw}$).

By induction on queue order, a state is labeled $\mathsf{N}$ (resp. $\mathsf{P}$) iff the current player can force a win (resp. the opponent can force a win) in finitely many plies; on the remaining set $U$, no state transitions to $\mathsf{P}$ and every state transitions back into $U$, so both players can avoid losing indefinitely. Total time is $O(n^2 (r+1)^n) \subseteq \mathsf{EXPTIME}$.

### Membership in $\mathsf{PSPACE}$ (Acyclic / DAG `Remove`)
Let $G = (V, E_1 \cup E_2)$ be a DAG with $n = |V|$ vertices and fix a topological order $\tau : V \to \{1, \dots, n\}$ satisfying $\tau(u) < \tau(v)$ for every $(u, v) \in E_1 \cup E_2$. For any configuration $(R, B)$, define the nonnegative integer potential
$$\Lambda(R, B) \;:=\; \sum_{u \in R \cup B} \big(n + 1 - \tau(u)\big) \;\in\; \{0, 1, \dots, n^2\}.$$
Every legal move in `Remove` either moves a token along an arc $(u, v)$ to an empty vertex (reducing $n + 1 - \tau$ by $\tau(v) - \tau(u) \ge 1$) or removes the moved token at $u$ on collision (reducing $\Lambda$ by $n + 1 - \tau(u) \ge 1$). Hence every play terminates in at most $n^2$ plies with no draws. Recursive depth-first minimax search evaluates the exact game value using $O(n)$ space per recursion frame and recursion depth at most $n^2$, hence $O(n^3)$ total space $\subseteq \mathsf{PSPACE}$.

---

## 3. Intermediate Model: Well-Formed Alternating Bit-Register Machines (`WF-ABRM`)

> **Definition (Well-Formed ABRM).** A *well-formed Alternating Bit-Register Machine* (`WF-ABRM`) is a tuple $\mathcal{M} = (m, Q, \delta, q_0, b^{(0)})$ where:
> - $m \ge 2$ is the number of binary registers (indexed $0, \dots, m - 1$) with initial bit vector $b^{(0)} \in \{0, 1\}^m$;
> - $Q$ is a finite set of control states with start state $q_0 \in Q$;
> - $\delta$ assigns to each $q \in Q$ one of seven instructions:
>   1. `ACCEPT`,
>   2. `REJECT`,
>   3. `EXISTS(q_a, q_b)` ($q_a, q_b \in Q$),
>   4. `FORALL(q_a, q_b)` ($q_a, q_b \in Q$),
>   5. `BRANCH(i, q_a, q_b)` ($i \in \{0, \dots, m - 1\}$, $q_a, q_b \in Q$),
>   6. `FLIP01(i, q_n)` ($i \in \{0, \dots, m - 1\}$, $q_n \in Q$),
>   7. `FLIP10(i, q_n)` ($i \in \{0, \dots, m - 1\}$, $q_n \in Q$).
> - **Well-formedness guard:** (i) $\delta(q_0)$ is neither `FLIP01` nor `FLIP10`; (ii) no `EXISTS`, `FORALL`, `FLIP01`, or `FLIP10` instruction has a `FLIP01` or `FLIP10` target; (iii) for every `BRANCH(i, q_a, q_b)`, if $\delta(q_a)$ is a flip then it is `FLIP01(i, ·)` on the same bit $i$, and if $\delta(q_b)$ is a flip then it is `FLIP10(i, ·)` on the same bit $i$.

A configuration $(q, b) \in Q \times \{0, 1\}^m$ is **precondition-valid** (written $(q, b) \in \mathrm{PV}(\mathcal{M})$) if $\delta(q) = \texttt{FLIP01}(i, \cdot) \implies b_i = 0$ and $\delta(q) = \texttt{FLIP10}(i, \cdot) \implies b_i = 1$. Clearly $(q_0, b^{(0)}) \in \mathrm{PV}(\mathcal{M})$, and every legal transition preserves $\mathrm{PV}(\mathcal{M})$. Write $b^{(i \mapsto c)}$ for $b$ with bit $i$ set to $c \in \{0, 1\}$.

**Exact 3-Way Outcome Semantics.** Define simultaneous least fixed points $W(\mathcal{M}) = \bigcup_{t \ge 0} W_t(\mathcal{M})$ and $L(\mathcal{M}) = \bigcup_{t \ge 0} L_t(\mathcal{M})$ inside $\mathrm{PV}(\mathcal{M})$:
- $W_0 := \{(q, b) \in \mathrm{PV}(\mathcal{M}) : \delta(q) = \texttt{ACCEPT}\}$, $\quad L_0 := \{(q, b) \in \mathrm{PV}(\mathcal{M}) : \delta(q) = \texttt{REJECT}\}$.
- For $t \ge 0$, $(q, b) \in W_{t+1}$ iff $(q, b) \in W_t$ or:
  - $\delta(q) = \texttt{EXISTS}(q_a, q_b)$ and $\{(q_a, b), (q_b, b)\} \cap W_t \neq \emptyset$;
  - $\delta(q) = \texttt{FORALL}(q_a, q_b)$ and $\{(q_a, b), (q_b, b)\} \subseteq W_t$;
  - $\delta(q) = \texttt{BRANCH}(i, q_a, q_b)$ and $(q_a, b) \in W_t$ (if $b_i = 0$) or $(q_b, b) \in W_t$ (if $b_i = 1$);
  - $\delta(q) = \texttt{FLIP01}(i, q_n)$ and $(q_n, b^{(i \mapsto 1)}) \in W_t$;
  - $\delta(q) = \texttt{FLIP10}(i, q_n)$ and $(q_n, b^{(i \mapsto 0)}) \in W_t$.
- Dually, $(q, b) \in L_{t+1}$ iff $(q, b) \in L_t$ or:
  - $\delta(q) = \texttt{EXISTS}(q_a, q_b)$ and $\{(q_a, b), (q_b, b)\} \subseteq L_t$;
  - $\delta(q) = \texttt{FORALL}(q_a, q_b)$ and $\{(q_a, b), (q_b, b)\} \cap L_t \neq \emptyset$;
  - $\delta(q) = \texttt{BRANCH}(i, q_a, q_b)$ and $(q_a, b) \in L_t$ (if $b_i = 0$) or $(q_b, b) \in L_t$ (if $b_i = 1$);
  - $\delta(q) = \texttt{FLIP01}(i, q_n)$ and $(q_n, b^{(i \mapsto 1)}) \in L_t$;
  - $\delta(q) = \texttt{FLIP10}(i, q_n)$ and $(q_n, b^{(i \mapsto 0)}) \in L_t$.

An immediate induction on $t + s$ shows $W_t \cap L_s = \emptyset$ for all $t, s \ge 0$, so $W(\mathcal{M}) \cap L(\mathcal{M}) = \emptyset$. Setting $D(\mathcal{M}) := \mathrm{PV}(\mathcal{M}) \setminus (W(\mathcal{M}) \sqcup L(\mathcal{M}))$ partitions $\mathrm{PV}(\mathcal{M}) = W(\mathcal{M}) \sqcup L(\mathcal{M}) \sqcup D(\mathcal{M})$. Notice the closure properties of $D(\mathcal{M})$:
- if $(q, b) \in D(\mathcal{M})$ and $\delta(q) = \texttt{EXISTS}(q_a, q_b)$, then $\{(q_a, b), (q_b, b)\} \subseteq D(\mathcal{M}) \cup L(\mathcal{M})$ and at least one successor lies in $D(\mathcal{M})$;
- if $(q, b) \in D(\mathcal{M})$ and $\delta(q) = \texttt{FORALL}(q_a, q_b)$, then $\{(q_a, b), (q_b, b)\} \subseteq D(\mathcal{M}) \cup W(\mathcal{M})$ and at least one successor lies in $D(\mathcal{M})$;
- if $(q, b) \in D(\mathcal{M})$ and $\delta(q) \in \{\texttt{BRANCH}, \texttt{FLIP01}, \texttt{FLIP10}\}$, then its unique successor lies in $D(\mathcal{M})$.

### Lemma 1 ($\mathsf{EXPTIME}$ Reduces to `WF-ABRM`)
*For every language $\mathcal{L} \in \mathsf{EXPTIME}$, there is a polynomial-time reduction mapping each $w \in \Sigma^*$ to a `WF-ABRM` $\mathcal{M}_w = (m, Q, \delta, q_0, b^{(0)})$ such that $w \in \mathcal{L} \iff (q_0, b^{(0)}) \in W(\mathcal{M}_w)$.*

*Proof.* By Chandra, Kozen, and Stockmeyer (*J. ACM* **28**(1):114–133, 1981, `doi:10.1145/322234.322243`, Theorem 3.4: $\mathsf{APSPACE} = \mathsf{EXPTIME}$), there exist a polynomial $p(n) \ge \max(n, 2)$ and a fixed single-tape alternating Turing machine $M = (Q_M, \Sigma, \Gamma, \delta_M, q_{\mathrm{init}}, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ ($Q_M = Q_\exists \sqcup Q_\forall \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, $|\Gamma| \ge 2$, blank $\sqcup \in \Gamma$, $\delta_M : (Q_\exists \cup Q_\forall) \times \Gamma \to \mathcal{P}(Q_M \times \Gamma \times \{-1, 0, +1\})$) that keeps its tape head inside $\{0, \dots, p(n) - 1\}$ on every input $w \in \Sigma^n$ and satisfies $w \in \mathcal{L} \iff C_{\mathrm{init}}(w) \in W(M, w)$.

Fix $k := \lceil \log_2 |\Gamma| \rceil \ge 1$ and an injection $\mathrm{enc} : \Gamma \hookrightarrow \{0, 1\}^k$. Given $w \in \Sigma^n$, set $m := \max(2, k \cdot p(n)) \ge 2$, store tape cell $h \in \{0, \dots, p(n) - 1\}$ in bits $hk, \dots, hk + k - 1$, and initialize $b^{(0)}$ to encode $w_1 \dots w_n \sqcup^{p(n) - n}$ (with $0$-padding if $k p(n) < 2$). Include global states `G_ACC` (`ACCEPT`) and `G_REJ` (`REJECT`), and for each $(q, h) \in Q_M \times \{0, \dots, p(n) - 1\}$ create entry state `E(q, h)`:
- If $q = q_{\mathrm{acc}}$ (resp. $q_{\mathrm{rej}}$), assign `ACCEPT` (resp. `REJECT`).
- If $q \in Q_\exists \cup Q_\forall$:
  1. **Read tree:** Build a complete binary tree of depth $k$ rooted at `E(q, h)` using $2^k - 1$ `BRANCH` states testing bits $hk, \dots, hk + k - 1$. Route any leaf outside $\mathrm{enc}(\Gamma)$ to `G_REJ`.
  2. **Choice & write chains:** For each $\sigma \in \Gamma$ with $\delta_M(q, \sigma) = \{\tau_1, \dots, \tau_d\}$: if $d = 0$, route the leaf for $\mathrm{enc}(\sigma)$ to `G_REJ` (if $q \in Q_\exists$) or `G_ACC` (if $q \in Q_\forall$). Otherwise, for each $\tau_j = (q', \sigma', \Delta)$ with $h' = h + \Delta \in \{0, \dots, p(n)-1\}$ and $\mathrm{enc}(\sigma') = (c_0, \dots, c_{k-1})$, build a $k$-step write chain from `W(q, h, \sigma, j, 0)` to `E(q', h')`: for $r = 0, \dots, k - 1$ with bit $i_r = hk + r$ and next state `nxt` (`W(..., r+1)` or `E(q', h')`), if $c_r = 1$ set `W(..., r)` to `BRANCH(i_r, F01(..., r), nxt)` with `F01(..., r) = FLIP01(i_r, nxt)`; if $c_r = 0$ set `W(..., r)` to `BRANCH(i_r, nxt, F10(..., r))` with `F10(..., r) = FLIP10(i_r, nxt)` (routing unreachable out-of-bounds $h' \notin \{0, \dots, p(n)-1\}$ to `G_REJ`). Combine the $d$ write-chain entries at the $\mathrm{enc}(\sigma)$ leaf via a binary tree of $d - 1$ `EXISTS` (for $q \in Q_\exists$) or `FORALL` (for $q \in Q_\forall$) states.
- Set $q_0 := \texttt{E}(q_{\mathrm{init}}, 0)$.

Every `FLIP01`/`FLIP10` state is entered solely from the matching branch of its private `BRANCH` on the same bit $i_r$ and exits to a non-flip state; $q_0$ is non-flip. Because $M$ is fixed, $|Q| = O(p(n))$ and construction takes polynomial time. By induction on the least-fixed-point rank, for every reachable ATM configuration $C = (q, h, T)$, $C \in W(M, w) \iff (\texttt{E}(q, h), b(T)) \in W(\mathcal{M}_w)$. $\blacksquare$

### Lemma 2 (All Five Outcome Formulations Follow from Exact 3-Way `WF-ABRM` Simulation)
*Suppose an impartial game family $\mathcal{F}$ belongs to $\mathsf{EXPTIME}$ and admits a polynomial-time reduction $\mathcal{M} \mapsto \mathcal{G}(\mathcal{M})$ from arbitrary `WF-ABRM`s such that the initial configuration of $\mathcal{G}(\mathcal{M})$ has outcome:*
$$\mathsf{N} \iff (q_0, b^{(0)}) \in W(\mathcal{M}), \qquad \mathsf{P} \iff (q_0, b^{(0)}) \in L(\mathcal{M}), \qquad \mathsf{D} \iff (q_0, b^{(0)}) \in D(\mathcal{M}).$$
*Then deciding $\mathsf{N}$, deciding $\mathsf{P}$, deciding $\mathsf{D}$, deciding $\mathsf{N} \cup \mathsf{D}$, and computing the $3$-way outcome in $\{\mathsf{N}, \mathsf{P}, \mathsf{D}\}$ are all $\mathsf{EXPTIME}$-complete for $\mathcal{F}$.*

*Proof.* Take any $\mathcal{L} \in \mathsf{EXPTIME}$ and let $\mathcal{M}_w$ be given by Lemma 1 ($w \in \mathcal{L} \iff (q_0, b^{(0)}) \in W(\mathcal{M}_w)$).
1. **Deciding $\mathsf{N}$:** Apply $\mathcal{G}(\mathcal{M}_w)$ directly ($w \in \mathcal{L} \iff \mathrm{outcome}(\mathcal{G}(\mathcal{M}_w)) = \mathsf{N}$).
2. **Deciding $\mathsf{P}$:** Form the dual `WF-ABRM` $\overline{\mathcal{M}_w}$ by swapping `ACCEPT` $\leftrightarrow$ `REJECT` and `EXISTS` $\leftrightarrow$ `FORALL` (preserving well-formedness). By symmetry of the fixed-point definitions, $L(\overline{\mathcal{M}_w}) = W(\mathcal{M}_w)$, so $w \in \mathcal{L} \iff \mathrm{outcome}(\mathcal{G}(\overline{\mathcal{M}_w})) = \mathsf{P}$.
3. **Deciding $\mathsf{D}$:** Form $\mathcal{M}^{\mathrm{loop}}_w$ from $\mathcal{M}_w$ by replacing every `REJECT` state $q$ with `EXISTS(q, q)` (preserving well-formedness, since `EXISTS` is not a flip). Neither `REJECT` nor `EXISTS(q, q)` ever enters $W_t$, so $W(\mathcal{M}^{\mathrm{loop}}_w) = W(\mathcal{M}_w)$ by induction on $t$, while $L_0(\mathcal{M}^{\mathrm{loop}}_w) = \emptyset \implies L(\mathcal{M}^{\mathrm{loop}}_w) = \emptyset$. Hence $w \in \mathcal{L} \implies \mathsf{N}$ and $w \notin \mathcal{L} \implies \mathsf{D}$. Since $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$, deciding $\mathsf{D}$ is $\mathsf{EXPTIME}$-complete.
4. **Deciding $\mathsf{N} \cup \mathsf{D}$:** Dualize $\mathcal{M}^{\mathrm{loop}}_w$ to obtain $\overline{\mathcal{M}^{\mathrm{loop}}_w}$ (where $W = \emptyset$ and $L = W(\mathcal{M}_w)$). Then $w \in \mathcal{L} \implies \mathsf{P}$ and $w \notin \mathcal{L} \implies \mathsf{D} \in \{\mathsf{N}, \mathsf{D}\}$. By $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$, deciding $\mathsf{N} \cup \mathsf{D}$ is $\mathsf{EXPTIME}$-complete.
5. **3-way classification:** Immediate from (1) and §2. $\blacksquare$

*Padding note.* Given any `WF-ABRM` $\mathcal{M}$ with $m \ge 2$ bits, adding one unused register (initialized to $0$, never referenced by any instruction) preserves $W, L, D$ identically. Thus we may assume $m$ is odd ($m \ge 3$) for `Hit` (Section 5) and $m$ is even ($m \ge 2$) for `Remove` (Section 6).

---

## 4. Proof of Theorem 1: Cyclic 2-Type Impartial `Annihilation`

### 4.1 Construction
Given a `WF-ABRM` $\mathcal{M} = (m, Q, \delta, q_0, b^{(0)})$ ($m \ge 2$), construct $G_{\mathrm{ann}}(\mathcal{M}) = (V, E_1 \sqcup E_2)$ as follows (deduplicating any parallel arcs in $E_2$ when $q_a = q_b$):
- **Global blue sink and punisher:** two vertices $s, t_{\mathrm{win}}$ with $(t_{\mathrm{win}}, s) \in E_2$ and no arcs leaving $s$.
- **Memory cells ($i = 0, \dots, m - 1$):** $m$ pairwise disjoint $5$-vertex cells $C_i = \{z_i, a_i, o_i, b_i, sp_i\}$:
  - $E_1$-arcs inside $C_i$: $(z_i, a_i), (a_i, o_i), (o_i, b_i), (b_i, z_i), (a_i, sp_i), (b_i, sp_i)$.
  - $E_2$-arcs leaving $C_i$: for every $v \in C_i$, add $(v, s)$ and $(v, t_{\mathrm{win}})$ to $E_2$.
- **Control gadget vertices $V_{\mathrm{ctrl}}$** (pairwise disjoint from $\{s, t_{\mathrm{win}}\} \cup \bigcup_i C_i$; each $q \in Q$ gets a vertex also denoted $q$ plus private auxiliaries; all arcs below lie in $E_2$):
  - `ACCEPT`: $(q, s)$.
  - `REJECT`: $(q, t_{\mathrm{win}})$.
  - `EXISTS(q_a, q_b)`: auxiliaries $\mathrm{ex0}_q, \mathrm{ex1}_q$; arcs $(q, \mathrm{ex0}_q), (q, \mathrm{ex1}_q), (q, t_{\mathrm{win}})$, $(\mathrm{ex0}_q, q_a), (\mathrm{ex0}_q, t_{\mathrm{win}})$, $(\mathrm{ex1}_q, q_b), (\mathrm{ex1}_q, t_{\mathrm{win}})$.
  - `FORALL(q_a, q_b)`: auxiliary $\mathrm{fa}_q$; arcs $(q, \mathrm{fa}_q), (q, t_{\mathrm{win}})$, $(\mathrm{fa}_q, q_a), (\mathrm{fa}_q, q_b), (\mathrm{fa}_q, t_{\mathrm{win}})$.
  - `BRANCH(i, q_a, q_b)`: auxiliaries $c0_q, c1_q$; arcs $(q, c0_q), (q, c1_q), (q, t_{\mathrm{win}})$, $(c0_q, o_i), (c0_q, q_a), (c0_q, t_{\mathrm{win}})$, $(c1_q, z_i), (c1_q, q_b), (c1_q, t_{\mathrm{win}})$.
  - `FLIP01(i, q_n)`: auxiliary $\mathrm{fp}_q$; arcs from $q$ to $\{\mathrm{fp}_q\} \cup \{sp_j, b_j : 0 \le j < m\} \cup \{a_j : j \neq i\}$; arcs from $\mathrm{fp}_q$ to $\{z_i, t_{\mathrm{win}}, q_n\}$.
  - `FLIP10(i, q_n)`: auxiliary $\mathrm{fp}_q$; arcs from $q$ to $\{\mathrm{fp}_q\} \cup \{sp_j, a_j : 0 \le j < m\} \cup \{b_j : j \neq i\}$; arcs from $\mathrm{fp}_q$ to $\{o_i, t_{\mathrm{win}}, q_n\}$.
- **Initial configuration:** $R_0 := \{z_i : b^{(0)}_i = 0\} \cup \{o_i : b^{(0)}_i = 1\}$ ($m$ red tokens) and $B_0 := \{q_0\}$ ($1$ blue token).
- **Size:** $|V| \le 2 + 5m + 3|Q|$, $|E_1| = 6m$, $|E_2| = O(m |Q|)$.

**Structural Invariant.** Every arc of $E_1$ has both endpoints inside a single cell $C_i$, whereas every arc of $E_2$ has at least one endpoint outside $\bigcup_i C_i$; hence $E_1 \cap E_2 = \emptyset$. All arcs are loopless (control transitions pass through private auxiliaries) and deduplicated, so $G_{\mathrm{ann}}(\mathcal{M})$ is simple and loopless. Because $E_1 \subseteq \bigsqcup_i (C_i \times C_i)$ and initially $|R_0 \cap C_i| = 1$ for every $i$, $R_0 \subseteq \bigcup_i C_i$, and $|B_0| = 1$, **every reachable configuration $(R, B)$ satisfies $|R \cap C_i| \le 1$ for all $i$, $R \subseteq \bigcup_i C_i$, and $|B| \le 1$.** Therefore **zero same-type collisions can ever occur**, so `ST=ANN` and `ST=BLK` define the exact same game graph.

For any configuration $(R, B)$ satisfying this invariant, define the red parity
$$X(R) \;:=\; \big|\{j : R \cap \{a_j, b_j\} \neq \emptyset\}\big| \bmod 2 \;\in\; \{0, 1\}.$$
For $(q, b) \in \mathrm{PV}(\mathcal{M})$, let $\sigma(q, b) := (R(b), \{q\})$ where $R(b) = \{z_i : b_i = 0\} \cup \{o_i : b_i = 1\}$ (so $X(R(b)) = 0$).

### Lemma 3 (Endgame Parity Classification for `Annihilation` — Zero Draws)
*Let $(R, B)$ satisfy the Structural Invariant. Define the live-cell count $\mu(R) := |\{j : R \cap \{z_j, a_j, o_j, b_j\} \neq \emptyset\}|$.*
1. *If $B = \emptyset$ or $B = \{s\}$: $(R, B) \in \mathrm{Lose}$ iff $X(R) = 0$, and $(R, B) \in \mathrm{Win}$ iff $X(R) = 1$.*
2. *If $B = \{t_{\mathrm{win}}\}$: $(R, B) \in \mathrm{Lose}$ iff $X(R) = 1$, and $(R, B) \in \mathrm{Win}$ iff $X(R) = 0$.*
3. *If $B = \{v\}$ for any cell vertex $v \in C_j$ (necessarily $v \notin R$): $(R, B) \in \mathrm{Win}$.*

*Proof.*
- **Part 1:** No blue moves exist ($B = \emptyset$ or $B = \{s\}$), and red tokens in different cells never interact. Prove by induction on $\mu(R) \ge 0$:
  - Base $\mu(R) = 0$: every red token (if any) sits at $sp_j$, which has out-degree $0$ in $E_1$; thus $X(R) = 0$ and there are no legal moves, so $(R, B) \in \mathrm{Lose}$.
  - Step $\mu(R) \ge 1$:
    - If $X(R) = 1$, pick any $j$ with $R \cap \{a_j, b_j\} \neq \emptyset$ and move $a_j \to sp_j$ (or $b_j \to sp_j$). This changes $X: 1 \to 0$ and strictly decreases $\mu$ by $1$; by induction the resulting state is in $\mathrm{Lose}$, so $(R, B) \in \mathrm{Win}$.
    - If $X(R) = 0$, every legal red move either moves some $z_j \to a_j$ or $o_j \to b_j$ (changing $X: 0 \to 1$, keeping $\mu$ unchanged; opponent then plays $a_j \to sp_j$ or $b_j \to sp_j$, returning to $X = 0$ with $\mu - 1$, which is $\mathrm{Lose}$ by IH), or moves some $a_j \to \{o_j, sp_j\}$ or $b_j \to \{z_j, sp_j\}$ (changing $X: 0 \to 1$, leaving $\mu$ unchanged or decreased by $1$; since before the move $X = 0$ and $a_j/b_j$ was occupied, some *other* cell $k \neq j$ holds $a_k$ or $b_k$, and opponent replies $a_k/b_k \to sp_k$, returning to $X = 0$ with $\mu$ strictly decreased by $\ge 1$, which is $\mathrm{Lose}$ by IH). Thus every legal move lands in $\mathrm{Win}$, so $(R, B) \in \mathrm{Lose}$.
- **Part 2:** If $X(R) = 0$, move $t_{\mathrm{win}} \to s$ into Part 1 ($X = 0 \implies \mathrm{Lose}$), so $(R, \{t_{\mathrm{win}}\}) \in \mathrm{Win}$. If $X(R) = 1$, every legal move reaches $\mathrm{Win}$ directly: moving $t_{\mathrm{win}} \to s$ yields $X = 1 \implies \mathrm{Win}$ by Part 1; and every $E_1$-arc flips membership in $\{a_j, b_j\}$, so *every* legal red move changes $X: 1 \to 0$, whereupon the opponent immediately plays $t_{\mathrm{win}} \to s$ into Part 1 with $X = 0$ ($\mathrm{Lose}$). Hence $(R, \{t_{\mathrm{win}}\}) \in \mathrm{Lose}$.
- **Part 3:** If $X(R) = 0$, move blue $v \to s$ into Part 1 ($\mathrm{Lose}$); if $X(R) = 1$, move blue $v \to t_{\mathrm{win}}$ into Part 2 ($\mathrm{Lose}$). $\blacksquare$

### Lemma 4 (`WIN_BY_KILL` Invariant for `Annihilation`)
*Let $\delta(q_f) = \texttt{FLIP01}(i, q_n)$. Define $\mathcal{I}_{\mathrm{ann}}(q_f, i)$ to be the set of states $(R, \{q_f\})$ such that $a_i \in R$, there exists $j \neq i$ with $sp_j \in R$, and for every $r \neq i$ we have $|R \cap \{z_r, o_r, sp_r\}| = 1$ (so $X(R) = 1$). Then every state in $\mathcal{I}_{\mathrm{ann}}(q_f, i)$ lies in $\mathrm{Lose}$. (Symmetrically for $\texttt{FLIP10}(i, q_n)$ with $a_i \leftrightarrow b_i$ and $z_i \leftrightarrow o_i$.)*

*Proof.* Induct on $\ell(R) := |\{r \neq i : R \cap \{z_r, o_r\} \neq \emptyset\}| \ge 0$. Consider any $(R, \{q_f\}) \in \mathcal{I}_{\mathrm{ann}}(q_f, i)$ and check every legal move by the current player:
1. $q_f \to sp_j$ ($sp_j \in R$): annihilates blue and $sp_j$, leaving $B = \emptyset$ and $X = 1$ ($a_i \in R$) $\implies \mathrm{Win}$ by Lemma 3(1).
2. $q_f \to v$ ($v \notin R$ among $sp_r, b_r, a_k$): blue lands on empty $v \in C_r \implies \mathrm{Win}$ by Lemma 3(3).
3. $q_f \to \mathrm{fp}_{q_f}$: opponent immediately plays $\mathrm{fp}_{q_f} \to t_{\mathrm{win}}$ ($X = 1 \implies \mathrm{Lose}$ by Lemma 3(2)), so $\mathrm{Win}$.
4. $a_i \to sp_i$ ($X: 1 \to 0$, $sp_i$ occupied): opponent plays $q_f \to sp_i$, annihilating to $B = \emptyset, X = 0$ ($\mathrm{Lose}$ by Lemma 3(1)), so $\mathrm{Win}$.
5. $a_i \to o_i$ ($X: 1 \to 0$, $sp_j$ still occupied): opponent plays $q_f \to sp_j$, annihilating to $B = \emptyset, X = 0$ ($\mathrm{Lose}$ by Lemma 3(1)), so $\mathrm{Win}$.
6. $z_r \to a_r$ or $o_r \to b_r$ (for $r \neq i$, only possible when $\ell(R) \ge 1$): opponent immediately plays $a_r \to sp_r$ (resp. $b_r \to sp_r$), reaching a state in $\mathcal{I}_{\mathrm{ann}}(q_f, i)$ with $\ell$ strictly reduced by $1$ ($\mathrm{Lose}$ by IH), so $\mathrm{Win}$.

Every legal move reaches $\mathrm{Win}$, hence $(R, \{q_f\}) \in \mathrm{Lose}$. $\blacksquare$

### Proposition 5 (Exact 3-Way Equivalence for `Annihilation`)
*For every $(q, b) \in \mathrm{PV}(\mathcal{M})$:*
$$(q, b) \in W(\mathcal{M}) \implies \sigma(q, b) \in \mathrm{Win}, \qquad (q, b) \in L(\mathcal{M}) \implies \sigma(q, b) \in \mathrm{Lose}, \qquad (q, b) \in D(\mathcal{M}) \implies \sigma(q, b) \in \mathrm{Draw}.$$

*Proof.* We first record the exact local transition behavior from $\sigma(q, b) = (R(b), \{q\})$ (noting $X(R(b)) = 0$ and every red move from $R(b)$ flips $X: 0 \to 1$):
- **`ACCEPT`:** P1 plays $q \to s$ ($X = 0 \implies \mathrm{Lose}$ by Lemma 3(1)), so $\sigma(q, b) \in \mathrm{Win}$.
- **`REJECT`:** P1 plays either $q \to t_{\mathrm{win}}$ ($X = 0 \implies \mathrm{Win}$ by Lemma 3(2)) or a red move ($X: 0 \to 1$), met by $q \to t_{\mathrm{win}}$ ($X = 1 \implies \mathrm{Lose}$). Thus $\sigma(q, b) \in \mathrm{Lose}$.
- **`EXISTS(q_a, q_b)`:** From $(R(b), \{q\})$, any red move ($X: 0 \to 1$) is met by $q \to t_{\mathrm{win}}$ ($\mathrm{Lose}$), and $q \to t_{\mathrm{win}}$ is in $\mathrm{Win}$. Thus P1's only non-losing moves are $q \to \mathrm{ex0}_q$ and $q \to \mathrm{ex1}_q$. From $(R(b), \{\mathrm{ex0}_q\})$, P2's move $\mathrm{ex0}_q \to t_{\mathrm{win}}$ or any red move ($X: 0 \to 1$, met by $\mathrm{ex0}_q \to t_{\mathrm{win}}$) loses immediately, leaving $\mathrm{ex0}_q \to q_a$ (reaching $\sigma(q_a, b)$) as P2's unique non-losing reply; symmetrically $\mathrm{ex1}_q$ forces $\sigma(q_b, b)$.
- **`FORALL(q_a, q_b)`:** From $(R(b), \{q\})$, $q \to \mathrm{fa}_q$ is P1's unique non-losing move (same $t_{\mathrm{win}}$ punisher). From $(R(b), \{\mathrm{fa}_q\})$, P2's only non-losing moves are $\mathrm{fa}_q \to q_a$ and $\mathrm{fa}_q \to q_b$ (reaching $\sigma(q_a, b)$ or $\sigma(q_b, b)$).
- **`BRANCH(i, q_a, q_b)`:** From $(R(b), \{q\})$, P1's only non-losing moves are $q \to c0_q$ and $q \to c1_q$. If P1 chooses $c0_q$ when $b_i = 1$ ($o_i \in R(b)$), P2 plays $c0_q \to o_i$, annihilating blue and $o_i$ to $(B = \emptyset, X = 0) \in \mathrm{Lose}$ (P2 wins!). If P1 chooses $c0_q$ when $b_i = 0$ ($o_i \notin R(b)$), then $c0_q \to o_i$ lands blue on empty $o_i \in C_i$ ($\mathrm{Win}$ by Lemma 3(3)), $c0_q \to t_{\mathrm{win}}$ is $\mathrm{Win}$, and any red move ($X: 0 \to 1$) is met by $c0_q \to t_{\mathrm{win}}$ ($\mathrm{Lose}$), so P2's unique non-losing move is $c0_q \to q_a$ (reaching $\sigma(q_a, b)$). Symmetrically, $c1_q$ loses immediately if $b_i = 0$ ($c1_q \to z_i$ annihilates) and forces $\sigma(q_b, b)$ if $b_i = 1$.
- **`FLIP01(i, q_n)`** (so $b_i = 0$, $z_i \in R(b)$):
  1. *Ply 1 from $(R(b), \{q\})$, P1 to move:* If P1 plays $q \to v$ ($v \in \{sp_j, b_j, a_k\}$), $v$ is empty ($\mathrm{Win}$ by Lemma 3(3)). If P1 plays $q \to \mathrm{fp}_q$, P2 replies $\mathrm{fp}_q \to z_i$, annihilating blue and $z_i$ to $(B = \emptyset, X = 0) \in \mathrm{Lose}$ (P2 wins!). If P1 plays any wrong red move $z_k \to a_k$ ($k \neq i$) or $o_j \to b_j$ ($X: 0 \to 1$), P2 immediately replies $q \to a_k$ (resp. $q \to b_j$), annihilating blue and $a_k/b_j$ to $(B = \emptyset, X = 0) \in \mathrm{Lose}$ (P2 wins!). Hence P1's **unique non-losing move** is $z_i \to a_i$, reaching $(R_1, \{q\})$ with $a_i \in R_1$ and $X(R_1) = 1$.
  2. *Ply 2 from $(R_1, \{q\})$, P2 to move:* Every $sp_j, b_j, a_k$ ($k \neq i$) is empty, so $q \to v$ lands in $\mathrm{Win}$ (Lemma 3(3)); $q \to \mathrm{fp}_q$ is met by $\mathrm{fp}_q \to t_{\mathrm{win}}$ ($\mathrm{Lose}$ by Lemma 3(2)); $a_i \to sp_i$ ($X: 1 \to 0$) is met by $q \to sp_i$ ($\mathrm{Lose}$ by Lemma 3(1)); any red cheat $z_r \to a_r$ or $o_r \to b_r$ ($r \neq i$) is met by P1 playing $a_r \to sp_r$ (resp. $b_r \to sp_r$), entering $\mathcal{I}_{\mathrm{ann}}(q, i) \subseteq \mathrm{Lose}$ (Lemma 4!). Hence P2's **unique non-losing move** is $a_i \to o_i$, reaching $(R(b^{(i \mapsto 1)}), \{q\})$ with $X = 0$.
  3. *Ply 3 from $(R(b^{(i \mapsto 1)}), \{q\})$, P1 to move:* Every $sp_j, b_j, a_k$ ($k \neq i$) is empty (so $q \to v \in \mathrm{Win}$), and every red move from $R(b^{(i \mapsto 1)})$ moves into some $a_k$ ($k \neq i$) or $b_j$ (including $o_i \to b_i$!), which P2 immediately annihilates via $q \to a_k/b_j$ to $(B = \emptyset, X = 0) \in \mathrm{Lose}$. Hence P1's **unique non-losing move** is $q \to \mathrm{fp}_q$.
  4. *Ply 4 from $(R(b^{(i \mapsto 1)}), \{\mathrm{fp}_q\})$, P2 to move:* Since $z_i$ is now empty, $\mathrm{fp}_q \to z_i \in \mathrm{Win}$ (Lemma 3(3)); $\mathrm{fp}_q \to t_{\mathrm{win}} \in \mathrm{Win}$ (Lemma 3(2)); any red move flips $X: 0 \to 1$ and is met by $\mathrm{fp}_q \to t_{\mathrm{win}} \in \mathrm{Lose}$. Hence P2's **unique non-losing move** is $\mathrm{fp}_q \to q_n$, reaching $\sigma(q_n, b^{(i \mapsto 1)})$!
- **`FLIP10(i, q_n)`:** Completely symmetric ($z_i \leftrightarrow o_i$, $a_i \leftrightarrow b_i$).

Now deduce the three implications:
1. **$W(\mathcal{M}) \implies \mathrm{Win}$ and $L(\mathcal{M}) \implies \mathrm{Lose}$:** Immediate induction on the fixed-point rank $t \ge 0$ using the local forced transitions above (`ACCEPT`/`REJECT` for $t = 0$, and 2-ply or 4-ply propagation for $t \to t + 1$).
2. **$D(\mathcal{M}) \implies \mathrm{Draw}$:** We exhibit explicit non-losing strategies for both players from any $\sigma(q, b)$ with $(q, b) \in D(\mathcal{M})$:
   - *P1's strategy:* At $\sigma(q, b)$ with $(q, b) \in D(\mathcal{M})$: if `EXISTS`, move to an auxiliary whose target $(q', b)$ lies in $D(\mathcal{M})$; if `FORALL`, move to $\mathrm{fa}_q$ (every non-losing reply by P2 enters $D(\mathcal{M}) \cup W(\mathcal{M})$, and if P2 enters $W(\mathcal{M})$ then P1 wins by (1)!); if `BRANCH`, move to the truthful auxiliary ($c0_q$ if $b_i = 0$, $c1_q$ if $b_i = 1$); if `FLIP01`/`FLIP10`, play the honest red move $z_i \to a_i$ (or $o_i \to b_i$) and then $q \to \mathrm{fp}_q$. Against *any* deviation by P2 at any intermediate ply, P1 replies with the unique immediate winning move established above (landing in $\mathrm{Lose}$ by Lemma 3 or Lemma 4). Hence P1 never loses, so $\sigma(q, b) \notin \mathrm{Lose}$.
   - *P2's strategy:* Dually, against any honest move by P1 from $\sigma(q, b)$ ($(q, b) \in D(\mathcal{M})$): at `EXISTS`, follow to $(q', b) \in D(\mathcal{M}) \cup L(\mathcal{M})$ (winning by (1) if P1 enters $L(\mathcal{M})$); at `FORALL`, pick a target $(q', b) \in D(\mathcal{M})$; at `BRANCH`, follow to the unique successor in $D(\mathcal{M})$; at `FLIP01`/`FLIP10`, reply $a_i \to o_i$ (or $b_i \to z_i$) and $\mathrm{fp}_q \to q_n$. Against *any* deviation by P1, P2 replies with the winning punisher move into $\mathrm{Lose}$. Hence P2 never loses, so $\sigma(q, b) \notin \mathrm{Win}$.
   Therefore $\sigma(q, b) \in \mathrm{Draw}$. $\blacksquare$

Combining §2, Lemma 2, and Proposition 5 completes the proof of **Theorem 1**. $\blacksquare$

---

## 5. Proof of Theorem 2: Cyclic 2-Type Impartial `Hit`

### 5.1 Construction (Odd-$m$ 6-Vertex Cell)
Given a `WF-ABRM` $\mathcal{M} = (m_{\mathrm{in}}, Q, \delta, q_0, b^{(0)})$, pad with one unused bit initialized to $0$ if $m_{\mathrm{in}}$ is even so that $m \ge 3$ is **odd**. Construct $G_{\mathrm{hit}}(\mathcal{M}) = (V, E_1 \sqcup E_2)$ (deduplicating parallel arcs in $E_2$):
- **Global blue DAG:** four vertices $\{g_0, g_1, g_2, g_3\}$ with $E_2$-arcs $(g_k, g_j)$ for all $0 \le j < k \le 3$ (so $\gamma_{\mathrm{blue}}(g_k) = k$).
- **Memory cells ($i = 0, \dots, m - 1$):** $m$ pairwise disjoint $6$-vertex cells $C_i = \{z_i, a_i, o_i, b_i, sp_i, sp2_i\}$:
  - $E_1$-arcs inside $C_i$: $(z_i, a_i), (a_i, o_i), (o_i, b_i), (b_i, z_i)$, $(a_i, sp_i), (b_i, sp_i)$, and $(v, sp2_i)$ for all $v \in \{z_i, a_i, o_i, b_i, sp_i\}$.
  - $E_2$-arcs leaving $C_i$: **none** (every cell vertex has blue out-degree $0$).
- **Control gadget vertices $V_{\mathrm{ctrl}}$** (all arcs below lie in $E_2$):
  - `ACCEPT`: $(q, g_1)$.
  - `REJECT`: $(q, g_0), (q, g_2)$.
  - `EXISTS(q_a, q_b)`: $(q, \mathrm{ex0}_q), (q, \mathrm{ex1}_q), (q, g_0), (q, g_2)$, $(\mathrm{ex0}_q, q_a), (\mathrm{ex0}_q, g_0), (\mathrm{ex0}_q, g_2)$, $(\mathrm{ex1}_q, q_b), (\mathrm{ex1}_q, g_0), (\mathrm{ex1}_q, g_2)$.
  - `FORALL(q_a, q_b)`: $(q, \mathrm{fa}_q), (q, g_0), (q, g_2)$, $(\mathrm{fa}_q, q_a), (\mathrm{fa}_q, q_b), (\mathrm{fa}_q, g_0), (\mathrm{fa}_q, g_2)$.
  - `BRANCH(i, q_a, q_b)`: $(q, c0_q), (q, c1_q), (q, g_0), (q, g_2)$, $(c0_q, o_i), (c0_q, q_a), (c0_q, g_0), (c0_q, g_2)$, $(c1_q, z_i), (c1_q, q_b), (c1_q, g_0), (c1_q, g_2)$.
  - `FLIP01(i, q_n)`: auxiliary $\mathrm{fp}_q$; arcs from $q$ to $\{\mathrm{fp}_q, g_0, g_3\} \cup \{sp_j, b_j : 0 \le j < m\} \cup \{a_j : j \neq i\}$; arcs from $\mathrm{fp}_q$ to $\{z_i, g_0, g_2, q_n\}$.
  - `FLIP10(i, q_n)`: symmetric ($z_i \leftrightarrow o_i$, $a_i \leftrightarrow b_i$).
- **Initial configuration:** $R_0 := \{z_i : b^{(0)}_i = 0\} \cup \{o_i : b^{(0)}_i = 1\}$, $B_0 := \{q_0\}$.
- **Size:** $|V| \le 4 + 6m + 3|Q|$, $|E_1| = 11m$, $|E_2| = O(m |Q|)$.

**Structural Invariant.** Exactly as in §4, $G_{\mathrm{hit}}(\mathcal{M})$ is simple, loopless, arc-disjoint ($E_1 \cap E_2 = \emptyset$), and every reachable configuration $(R, B)$ has $|R \cap C_i| \le 1$, $R \subseteq \bigcup_i C_i$, and $|B| \le 1$, so zero same-type collisions occur (`ST=HIT` and `ST=BLK` coincide).

Define the cell values $\gamma_{\mathrm{red}}(sp2_i) = 0$, $\gamma_{\mathrm{red}}(z_i) = \gamma_{\mathrm{red}}(o_i) = \gamma_{\mathrm{red}}(sp_i) = 1$, $\gamma_{\mathrm{red}}(a_i) = \gamma_{\mathrm{red}}(b_i) = 2$, and the red Nim-sum
$$X(R) \;:=\; \bigoplus_{u \in R} \gamma_{\mathrm{red}}(u) \;\in\; \{0, 1, 2, 3\}.$$
Because $m$ is **odd**, every canonical state $\sigma(q, b) = (R(b), \{q\})$ has $X(R(b)) = \underbrace{1 \oplus \dots \oplus 1}_{m \text{ times}} = 1$. Notice that **every** $E_1$-arc $(u, v)$ satisfies $\gamma_{\mathrm{red}}(u) \neq \gamma_{\mathrm{red}}(v)$.

### Lemma 6 (Endgame Nim-Sum Classification for `Hit` — Zero Draws)
*Let $(R, B)$ satisfy the Structural Invariant with $B \subseteq \{g_0, g_1, g_2, g_3\} \cup \bigcup_i C_i$. Set $\gamma_{\mathrm{blue}}(B) := k$ if $B = \{g_k\}$, and $\gamma_{\mathrm{blue}}(B) := 0$ if $B = \emptyset$ or $B = \{v\}$ with $v \in \bigcup_i C_i$. Then:*
$$(R, B) \in \mathrm{Lose} \iff X(R) \oplus \gamma_{\mathrm{blue}}(B) = 0, \qquad (R, B) \in \mathrm{Win} \iff X(R) \oplus \gamma_{\mathrm{blue}}(B) \neq 0.$$

*Proof.* Define the nonnegative integer potential
$$\Psi(R, B) \;:=\; \gamma_{\mathrm{blue}}(B) \;+\; 2\,\big|R \cap \bigcup_i \{z_i, a_i, o_i, b_i\}\big| \;+\; \big|R \cap \bigcup_i \{sp_i\}\big| \;\ge\; 0.$$
Crucial observation on red-onto-blue collisions in `Hit`: if $B = \{v\}$ with $v \in C_j$, then $\gamma_{\mathrm{blue}}(B) = 0$ and no blue move exists from $v$; if a red token moves along $(u, v) \in E_1$ onto $v$, `Hit` removes the blue token at $v$ and places the red token at $v$. Both $\gamma_{\mathrm{blue}}$ (still $0$) and $X(R)$ (updated by $\oplus \gamma_{\mathrm{red}}(u) \oplus \gamma_{\mathrm{red}}(v) \neq 0$) and $\Psi$ update **identically** to moving red along $(u, v)$ when $v$ is empty!

We prove both equivalences by strong induction on $\Psi(R, B) \ge 0$:
- **Base $\Psi = 0$:** $\gamma_{\mathrm{blue}}(B) = 0$ and every red token is at $sp2_j$, so $X(R) = 0$, $X \oplus \gamma_{\mathrm{blue}} = 0$, and there are zero legal moves $\implies \mathrm{Lose}$.
- **Case $X \oplus \gamma_{\mathrm{blue}} = d \neq 0$:** Let $h \in \{1, 2\}$ be the highest set bit of $d$ ($h = 2$ if $d \in \{2, 3\}$, $h = 1$ if $d = 1$). Some component (either $B = \{g_k\}$ or some red token $u \in R$) has bit $h$ set in its $\gamma$-value, so its target value $\gamma' := \gamma \oplus d$ satisfies $0 \le \gamma' < \gamma$:
  - If it is $B = \{g_k\}$, move $g_k \to g_{k \oplus d}$ (reaches $X \oplus \gamma_{\mathrm{blue}} = 0$ and strictly decreases $\Psi$ by $k - (k \oplus d) \ge 1$).
  - If it is a red token $u \in \{a_j, b_j\}$ ($\gamma = 2$, so $\gamma' \in \{0, 1\}$), move $u \to sp2_j$ (if $\gamma' = 0$) or $u \to sp_j$ (if $\gamma' = 1$); by the collision observation above, even if blue sits at $sp_j$, this reaches $X \oplus \gamma_{\mathrm{blue}} = 0$ and strictly decreases $\Psi$ by $\ge 1$.
  - If it is a red token $u \in \{z_j, o_j, sp_j\}$ ($\gamma = 1$, so $\gamma' = 0$), move $u \to sp2_j$ (reaches $X \oplus \gamma_{\mathrm{blue}} = 0$ and strictly decreases $\Psi$ by $\ge 1$).
  By IH, the resulting state is in $\mathrm{Lose}$, so $(R, B) \in \mathrm{Win}$.
- **Case $X \oplus \gamma_{\mathrm{blue}} = 0$:** Every legal move either moves $g_k \to g_{k'}$ ($k' < k$, strictly decreasing $\Psi$ and making $X \oplus \gamma_{\mathrm{blue}} \neq 0$, which is $\mathrm{Win}$ by IH), moves a red token into $\{sp_j, sp2_j\}$ (strictly decreasing $\Psi$ and making $X \oplus \gamma_{\mathrm{blue}} \neq 0$, $\mathrm{Win}$ by IH), or moves a red token along the 4-cycle $z_j \to a_j \to o_j \to b_j \to z_j$ (leaving $\Psi$ unchanged and changing $X \oplus \gamma_{\mathrm{blue}}$ from $0$ to $1 \oplus 2 = 3$). In the 4-cycle subcase:
  - if the move was $z_j \to a_j$ or $o_j \to b_j$, opponent replies $a_j \to sp_j$ (or $b_j \to sp_j$), restoring $X \oplus \gamma_{\mathrm{blue}} = 0$ and strictly decreasing $\Psi$ by $1$ ($\mathrm{Lose}$ by IH);
  - if the move was $a_j \to o_j$ or $b_j \to z_j$, then *prior* to this move $X \oplus \gamma_{\mathrm{blue}} = 0$ while $\gamma_{\mathrm{red}}(a_j/b_j) = 2$, so some *other* component has $\gamma \in \{2, 3\}$ (either $g_2, g_3$, or another $a_k/b_k$); opponent drops that component by $\oplus 3$ ($g_3 \to g_0$, $g_2 \to g_1$, or $a_k/b_k \to sp_k$), restoring $X \oplus \gamma_{\mathrm{blue}} = 0$ and strictly decreasing $\Psi$ by $\ge 1$ ($\mathrm{Lose}$ by IH).
  Thus every legal move lands in $\mathrm{Win}$, so $(R, B) \in \mathrm{Lose}$. $\blacksquare$

### Lemma 7 (`WIN_BY_KILL` Invariant for `Hit`)
*Let $\delta(q_f) = \texttt{FLIP01}(i, q_n)$. Define $\mathcal{I}_{\mathrm{hit}}(q_f, i)$ as the set of states $(R, \{q_f\})$ such that $a_i \in R$, there exists $j \neq i$ with $sp_j \in R$, and for every $r \neq i$ we have $|R \cap \{z_r, o_r, sp_r\}| = 1$ (since $m - 1$ is even, $X(R) = 0 \oplus 2 = 2$). Then every state in $\mathcal{I}_{\mathrm{hit}}(q_f, i)$ lies in $\mathrm{Lose}$. (Symmetrically for $\texttt{FLIP10}$ with $a_i \leftrightarrow b_i, z_i \leftrightarrow o_i$.)*

*Proof.* Induct on $\ell(R) := |\{r \neq i : R \cap \{z_r, o_r\} \neq \emptyset\}| \ge 0$. From $(R, \{q_f\}) \in \mathcal{I}_{\mathrm{hit}}(q_f, i)$ ($X = 2$), check all nine legal move types:
1. $q_f \to sp_j$ ($sp_j \in R$): hits $sp_j$, changing $X: 2 \to 2 \oplus 1 = 3$ with $\gamma_{\mathrm{blue}}(sp_j) = 0 \implies \mathrm{Win}$ (Lemma 6).
2. $q_f \to v$ ($v \notin R$ among $sp_r, b_r, a_k$): $\gamma_{\mathrm{blue}}(v) = 0$, $X = 2 \implies \mathrm{Win}$ (Lemma 6).
3. $q_f \to g_0$ or $g_3$: $\gamma_{\mathrm{blue}} \in \{0, 3\} \neq 2 = X \implies \mathrm{Win}$ (Lemma 6).
4. $q_f \to \mathrm{fp}_{q_f}$: opponent plays $\mathrm{fp}_{q_f} \to g_2$ ($2 \oplus 2 = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
5. $a_i \to sp2_i$ ($X: 2 \to 0$): opponent plays $q_f \to g_0$ ($0 \oplus 0 = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
6. $a_i \to sp_i$ ($X: 2 \to 1$, $sp_i \in R$): opponent plays $q_f \to sp_i$, hitting $sp_i$ ($X: 1 \to 0, \gamma_{\mathrm{blue}} = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
7. $a_i \to o_i$ ($X: 2 \to 1$, $sp_j \in R$): opponent plays $q_f \to sp_j$, hitting $sp_j$ ($X: 1 \to 0, \gamma_{\mathrm{blue}} = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
8. $z_r/o_r/sp_r \to sp2_r$ ($r \neq i$, $X: 2 \to 3$): opponent plays $q_f \to g_3$ ($3 \oplus 3 = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
9. $z_r \to a_r$ or $o_r \to b_r$ ($r \neq i$, only when $\ell \ge 1$, $X: 2 \to 1$): opponent plays $a_r \to sp_r$ (resp. $b_r \to sp_r$, $X: 1 \to 2$), returning to $\mathcal{I}_{\mathrm{hit}}(q_f, i)$ with $\ell - 1$ ($\mathrm{Lose}$ by IH), so $\mathrm{Win}$.

Every move enters $\mathrm{Win}$, so $(R, \{q_f\}) \in \mathrm{Lose}$. $\blacksquare$

### Proposition 8 (Exact 3-Way Equivalence for `Hit`)
*For every $(q, b) \in \mathrm{PV}(\mathcal{M})$, $(q, b) \in W(\mathcal{M}) \implies \sigma(q, b) \in \mathrm{Win}$, $(q, b) \in L(\mathcal{M}) \implies \sigma(q, b) \in \mathrm{Lose}$, and $(q, b) \in D(\mathcal{M}) \implies \sigma(q, b) \in \mathrm{Draw}$.*

*Proof.* At any canonical state $\sigma(q, b) = (R(b), \{q\})$ we have $X(R(b)) = 1$, and any red move from $R(b)$ either moves $z_j/o_j \to sp2_j$ ($X: 1 \to 0$) or moves $z_j \to a_j$ / $o_j \to b_j$ ($X: 1 \to 2$).
- **`ACCEPT`:** P1 plays $q \to g_1$ ($1 \oplus 1 = 0 \implies \mathrm{Lose}$ by Lemma 6), so $\sigma(q, b) \in \mathrm{Win}$.
- **`REJECT`:** Moving to $g_0$ or $g_2$ gives $0 \oplus 1 \neq 0$ or $2 \oplus 1 \neq 0$ ($\mathrm{Win}$); any red move sets $X \in \{0, 2\}$ and is met by $q \to g_X$ ($\mathrm{Lose}$). Thus $\sigma(q, b) \in \mathrm{Lose}$.
- **`EXISTS`, `FORALL`:** Identical to Proposition 5, with $\{g_0, g_2\}$ punishing every red deviation ($X \in \{0, 2\}$) and losing when moved to at $X = 1$.
- **`BRANCH(i, q_a, q_b)`:** From $c0_q$ at $X = 1$: if $b_i = 1$ ($o_i \in R(b)$), P2 plays $c0_q \to o_i$, hitting $o_i$ ($X: 1 \to 0, \gamma_{\mathrm{blue}}(o_i) = 0 \implies \mathrm{Lose}$); if $b_i = 0$ ($o_i \notin R(b)$), $c0_q \to o_i$ leaves $(X = 1, \gamma_{\mathrm{blue}} = 0) \in \mathrm{Win}$, while $g_0, g_2$ and all red moves lose, forcing $c0_q \to q_a$. Symmetrically for $c1_q$.
- **`FLIP01(i, q_n)`** ($b_i = 0$, $z_i \in R(b)$, $X = 1$):
  1. *Ply 1 from $(R(b), \{q\})$:* Blue moves to $g_0, g_3$ or empty $sp_j, b_j, a_k$ land in $\mathrm{Win}$ (Lemma 6); $q \to \mathrm{fp}_q$ is met by $\mathrm{fp}_q \to z_i$ (hits $z_i$, $X: 1 \to 0, \gamma_{\mathrm{blue}} = 0 \implies \mathrm{Lose}$); red $z_j/o_j \to sp2_j$ ($X: 1 \to 0$) is met by $q \to g_0$ ($\mathrm{Lose}$); wrong red $z_k \to a_k$ ($k \neq i$) or $o_j \to b_j$ ($X: 1 \to 2$) is met by $q \to a_k$ (resp. $q \to b_j$), hitting $a_k/b_j$ ($X: 2 \to 0, \gamma_{\mathrm{blue}} = 0 \implies \mathrm{Lose}$). Only $z_i \to a_i$ ($X: 1 \to 2$) survives.
  2. *Ply 2 from $(R_1, \{q\})$ ($a_i \in R_1, X = 2$):* Blue moves to $g_0, g_3$, empty $sp_j, b_j, a_k$, or $\mathrm{fp}_q$ (met by $\mathrm{fp}_q \to g_2$) lose; $a_i \to sp2_i$ ($X: 2 \to 0$) is met by $q \to g_0$; $a_i \to sp_i$ ($X: 2 \to 1$) is met by $q \to sp_i$ (hits $sp_i$, $X: 1 \to 0$); $z_r/o_r \to sp2_r$ ($X: 2 \to 3$) is met by $q \to g_3$; $z_r \to a_r$ or $o_r \to b_r$ ($r \neq i$) is met by $a_r/b_r \to sp_r$, entering $\mathcal{I}_{\mathrm{hit}}(q, i) \subseteq \mathrm{Lose}$ (Lemma 7!). Only $a_i \to o_i$ ($X: 2 \to 1$) survives.
  3. *Ply 3 from $(R(b^{(i \mapsto 1)}), \{q\})$ ($X = 1$):* Blue moves to $g_0, g_3$, empty $sp_j, b_j, a_k$ lose; any red move to $sp2_j$ ($X: 1 \to 0$) is met by $q \to g_0$; any red move to $a_k$ ($k \neq i$) or $b_j$ (including $o_i \to b_i$) ($X: 1 \to 2$) is met by $q \to a_k/b_j$ (hits to $X = 0$). Only $q \to \mathrm{fp}_q$ survives.
  4. *Ply 4 from $(R(b^{(i \mapsto 1)}), \{\mathrm{fp}_q\})$ ($X = 1$):* Since $z_i$ is empty, $\mathrm{fp}_q \to z_i, g_0, g_2$ all land in $\mathrm{Win}$; any red move sets $X \in \{0, 2\}$ and is met by $\mathrm{fp}_q \to g_X$. Only $\mathrm{fp}_q \to q_n$ survives, reaching $\sigma(q_n, b^{(i \mapsto 1)})$.
- **`FLIP10(i, q_n)`:** Symmetric.

Induction on fixed-point rank gives $W \implies \mathrm{Win}$ and $L \implies \mathrm{Lose}$, and the exact same dual non-losing strategies as in Proposition 5 give $D \implies \mathrm{Draw}$. $\blacksquare$

Combining §2, Lemma 2, and Proposition 8 proves **Theorem 2**. $\blacksquare$

---

## 6. Proof of Theorems 3 and 4: Cyclic and Acyclic `Remove`

### 6.1 Construction for Cyclic `Remove` (Even-$m$ 6-Vertex Cell + Global Checkers)
Given a `WF-ABRM` $\mathcal{M} = (m_{\mathrm{in}}, Q, \delta, q_0, b^{(0)})$, pad with one unused bit initialized to $0$ if $m_{\mathrm{in}}$ is odd so that $m \ge 2$ is **even**. Construct $G_{\mathrm{rem}}(\mathcal{M}) = (V, E_1 \sqcup E_2)$ (deduplicating parallel arcs in $E_2$):
- **Global blue DAG:** $\{g_0, g_1, g_2, g_3\}$ with $E_2$-arcs $(g_k, g_j)$ for all $0 \le j < k \le 3$.
- **Memory cells ($i = 0, \dots, m - 1$):** identical $6$-vertex cells $C_i = \{z_i, a_i, o_i, b_i, sp_i, sp2_i\}$ with the same $11$ $E_1$-arcs per cell as in §5.1, plus $E_2$-arcs:
  - for each $v \in \{z_i, o_i, sp_i\}$, add $(v, g_0), (v, g_1), (v, g_2), (v, g_3)$ to $E_2$ (all four targets!);
  - for each $v \in \{a_i, b_i\}$, add $(v, g_0), (v, g_1), (v, g_2)$ to $E_2$ (omitting $g_3$, so $\gamma_{\mathrm{blue}}(v) = 3$!);
  - no $E_2$-arcs leave $sp2_i$.
- **Global checker vertices ($i = 0, \dots, m - 1$):** $2m$ vertices $\mathrm{chk}_{a_i}, \mathrm{chk}_{b_i}$ with $E_2$-arcs
  $$(\mathrm{chk}_{a_i}, a_i), (\mathrm{chk}_{a_i}, g_0), (\mathrm{chk}_{a_i}, g_1), (\mathrm{chk}_{a_i}, g_2), \qquad (\mathrm{chk}_{b_i}, b_i), (\mathrm{chk}_{b_i}, g_0), (\mathrm{chk}_{b_i}, g_1), (\mathrm{chk}_{b_i}, g_2).$$
- **Control gadget vertices $V_{\mathrm{ctrl}}$** (all arcs below lie in $E_2$):
  - `ACCEPT`: $(q, g_0)$.
  - `REJECT`: $(q, g_1), (q, g_3)$.
  - `EXISTS(q_a, q_b)`: $(q, \mathrm{ex0}_q), (q, \mathrm{ex1}_q), (q, g_1), (q, g_3)$, $(\mathrm{ex0}_q, q_a), (\mathrm{ex0}_q, g_1), (\mathrm{ex0}_q, g_3)$, $(\mathrm{ex1}_q, q_b), (\mathrm{ex1}_q, g_1), (\mathrm{ex1}_q, g_3)$.
  - `FORALL(q_a, q_b)`: $(q, \mathrm{fa}_q), (q, g_1), (q, g_3)$, $(\mathrm{fa}_q, q_a), (\mathrm{fa}_q, q_b), (\mathrm{fa}_q, g_1), (\mathrm{fa}_q, g_3)$.
  - `BRANCH(i, q_a, q_b)`: $(q, c0_q), (q, c1_q), (q, g_1), (q, g_3)$, $(c0_q, o_i), (c0_q, q_a), (c0_q, g_1), (c0_q, g_3)$, $(c1_q, z_i), (c1_q, q_b), (c1_q, g_1), (c1_q, g_3)$.
  - `FLIP01(i, q_n)`: auxiliary $\mathrm{fp}_q$; arcs from $q$ to $\{\mathrm{fp}_q, g_1, g_2\} \cup \{sp_j, \mathrm{chk}_{b_j} : 0 \le j < m\} \cup \{\mathrm{chk}_{a_j} : j \neq i\}$; arcs from $\mathrm{fp}_q$ to $\{z_i, g_1, g_3, q_n\}$.
  - `FLIP10(i, q_n)`: symmetric ($z_i \leftrightarrow o_i$, $\mathrm{chk}_{a_j} \leftrightarrow \mathrm{chk}_{b_j}$).
- **Initial configuration:** $R_0 := \{z_i : b^{(0)}_i = 0\} \cup \{o_i : b^{(0)}_i = 1\}$, $B_0 := \{q_0\}$.
- **Size:** $|V| \le 4 + 8m + 3|Q|$, $|E_1| = 11m$, $|E_2| = O(m |Q|)$.

**Structural Invariant.** Simple, loopless, $E_1 \cap E_2 = \emptyset$, $|R \cap C_i| \le 1$, $R \subseteq \bigcup_i C_i$, $|B| \le 1$, zero reachable same-type collisions (`ST=REM` and `ST=BLK` coincide). Since $m$ is **even**, every canonical state $\sigma(q, b)$ has $X(R(b)) = \underbrace{1 \oplus \dots \oplus 1}_{m \text{ times}} = 0$.

### Lemma 9 (Endgame and Checker Classification for `Remove` — Zero Draws)
*Let $(R, B)$ satisfy the Structural Invariant.*
1. *If $B = \emptyset$ or $B = \{g_k\}$ ($k \in \{0, 1, 2, 3\}$): $(R, B) \in \mathrm{Lose}$ iff $X(R) \oplus \gamma_{\mathrm{blue}}(B) = 0$, and $(R, B) \in \mathrm{Win}$ otherwise.*
2. *If $B = \{v\}$ with $v \in \{z_j, o_j, sp_j\}$ ($v \notin R$): $(R, B) \in \mathrm{Win}$.*
3. *If $B = \{v\}$ with $v \in \{a_j, b_j\}$ ($v \notin R$): $(R, B) \in \mathrm{Win}$ if $X(R) \in \{0, 1, 2\}$, and $(R, B) \in \mathrm{Lose}$ if $X(R) = 3$.*
4. *If $B = \{\mathrm{chk}_{a_k}\}$ (resp. $\{\mathrm{chk}_{b_k}\}$): $(R, B) \in \mathrm{Lose}$ iff $X(R) = 3$ and $a_k \in R$ (resp. $b_k \in R$); otherwise $(R, B) \in \mathrm{Win}$.*

*Proof.*
1. No $E_1$-arc enters $\{g_0, g_1, g_2, g_3\}$ and no $E_2$-arc leaves $\{g_0, g_1, g_2, g_3\}$ into $\bigcup_i C_i$, so the game decomposes into a non-interacting disjunctive sum of the blue DAG and $m$ red cells; the exact proof of Lemma 6 applies verbatim.
2. Since $X(R) \in \{0, 1, 2, 3\}$ and $v$ has $E_2$-arcs to all four of $g_0, g_1, g_2, g_3$, moving $v \to g_{X(R)}$ reaches Part 1 with $X \oplus X = 0$ ($\mathrm{Lose}$).
3. If $X(R) \in \{0, 1, 2\}$, moving $v \to g_{X(R)}$ wins in one ply by Part 1. Suppose $X(R) = 3$ and $v = a_j$ (the case $v = b_j$ is symmetric):
   - Any blue move $a_j \to g_r$ ($r \in \{0, 1, 2\}$) reaches Part 1 with $3 \oplus r \neq 0$ ($\mathrm{Win}$).
   - If $z_j \in R$ and the player moves red $z_j \to a_j$ onto the blue token at $a_j$, `Remove` deletes the moved red token at $z_j$ ($\gamma_{\mathrm{red}}(z_j) = 1$) while blue stays at $a_j$; thus $X$ updates from $3$ to $3 \oplus 1 = 2 \in \{0, 1, 2\}$, and opponent wins in one ply via $a_j \to g_2$! (In the $v = b_j$ case, $o_j \to b_j$ likewise deletes $\gamma_{\mathrm{red}}(o_j) = 1$, changing $X: 3 \to 2$.)
   - Any other red move along $(u, w) \in E_1$ satisfies $\gamma_{\mathrm{red}}(u) \neq \gamma_{\mathrm{red}}(w)$ with both in $\{0, 1, 2\}$, so $\gamma_{\mathrm{red}}(u) \oplus \gamma_{\mathrm{red}}(w) \in \{1, 2, 3\}$ and the new $X' = 3 \oplus \gamma_{\mathrm{red}}(u) \oplus \gamma_{\mathrm{red}}(w) \in \{0, 1, 2\}$; opponent wins in one ply via $a_j \to g_{X'}$!
   Thus every legal move lands in $\mathrm{Win}$, so $(R, \{v\}) \in \mathrm{Lose}$.
4. Consider $B = \{\mathrm{chk}_{a_k}\}$ ($\mathrm{chk}_{b_k}$ is symmetric). If $X(R) \in \{0, 1, 2\}$, move $\mathrm{chk}_{a_k} \to g_{X(R)}$ ($\mathrm{Lose}$ by Part 1). If $X(R) = 3$ and $a_k \notin R$, move $\mathrm{chk}_{a_k} \to a_k$ ($\mathrm{Lose}$ by Part 3). Finally, suppose $X(R) = 3$ and $a_k \in R$:
   - $\mathrm{chk}_{a_k} \to g_r$ ($r \in \{0, 1, 2\}$) gives $3 \oplus r \neq 0$ ($\mathrm{Win}$ by Part 1);
   - $\mathrm{chk}_{a_k} \to a_k$ collides with $a_k \in R$, so `Remove` removes the blue token and leaves $B = \emptyset$ with $X(R) = 3 \neq 0$ ($\mathrm{Win}$ by Part 1);
   - any red move along $(u, w) \in E_1$ updates $X$ to $X' \in \{0, 1, 2\}$, whereupon opponent plays $\mathrm{chk}_{a_k} \to g_{X'}$ ($\mathrm{Lose}$ by Part 1).
   Thus every move enters $\mathrm{Win}$, so $(R, \{\mathrm{chk}_{a_k}\}) \in \mathrm{Lose}$. $\blacksquare$

### Lemma 10 (`WIN_BY_KILL` Invariant for `Remove`)
*Let $\delta(q_f) = \texttt{FLIP01}(i, q_n)$. Define $\mathcal{I}_{\mathrm{rem}}(q_f, i)$ as the set of states $(R, \{q_f\})$ such that $a_i \in R$, there exists $j \neq i$ with $sp_j \in R$, and for every $r \neq i$ we have $|R \cap \{z_r, o_r, sp_r\}| = 1$ (since $m - 1$ is odd, $X(R) = 1 \oplus 2 = 3$). Then every state in $\mathcal{I}_{\mathrm{rem}}(q_f, i)$ lies in $\mathrm{Lose}$. (Symmetrically for $\texttt{FLIP10}$ with $a_i \leftrightarrow b_i, z_i \leftrightarrow o_i$.)*

*Proof.* Induct on $\ell(R) := |\{r \neq i : R \cap \{z_r, o_r\} \neq \emptyset\}| \ge 0$. From $(R, \{q_f\}) \in \mathcal{I}_{\mathrm{rem}}(q_f, i)$ ($X = 3$), check all ten legal move types:
1. $q_f \to sp_j$ ($sp_j \in R$): `Remove` deletes blue, leaving $B = \emptyset$ and $X = 3 \neq 0 \implies \mathrm{Win}$ (Lemma 9(1)).
2. $q_f \to sp_r$ ($sp_r \notin R$): $\mathrm{Win}$ by Lemma 9(2).
3. $q_f \to g_1$ or $g_2$: $\gamma_{\mathrm{blue}} \in \{1, 2\} \neq 3 = X \implies \mathrm{Win}$ (Lemma 9(1)).
4. $q_f \to \mathrm{chk}_{a_k}$ ($k \neq i$) or $\mathrm{chk}_{b_r}$: since $a_k, b_r \notin R$, $\mathrm{Win}$ by Lemma 9(4).
5. $q_f \to \mathrm{fp}_{q_f}$: opponent plays $\mathrm{fp}_{q_f} \to g_3$ ($3 \oplus 3 = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
6. $a_i \to sp2_i$ ($X: 3 \to 1$): opponent plays $q_f \to g_1$ ($1 \oplus 1 = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
7. $a_i \to sp_i$ ($X: 3 \to 0$, $sp_i \in R$): opponent plays $q_f \to sp_i$ (blue removed, $B = \emptyset, X = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
8. $a_i \to o_i$ ($X: 3 \to 0$, $sp_j \in R$): opponent plays $q_f \to sp_j$ (blue removed, $B = \emptyset, X = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
9. $z_r/o_r/sp_r \to sp2_r$ ($r \neq i$, $X: 3 \to 2$): opponent plays $q_f \to g_2$ ($2 \oplus 2 = 0 \implies \mathrm{Lose}$), so $\mathrm{Win}$.
10. $z_r \to a_r$ or $o_r \to b_r$ ($r \neq i$, only when $\ell \ge 1$, $X: 3 \to 0$): opponent plays $a_r/b_r \to sp_r$ ($X: 0 \to 3$), returning to $\mathcal{I}_{\mathrm{rem}}(q_f, i)$ with $\ell - 1$ ($\mathrm{Lose}$ by IH), so $\mathrm{Win}$.

Every legal move reaches $\mathrm{Win}$, hence $(R, \{q_f\}) \in \mathrm{Lose}$. $\blacksquare$

### Proposition 11 (Exact 3-Way Equivalence for `Remove`)
*For every $(q, b) \in \mathrm{PV}(\mathcal{M})$, $(q, b) \in W(\mathcal{M}) \implies \sigma(q, b) \in \mathrm{Win}$, $(q, b) \in L(\mathcal{M}) \implies \sigma(q, b) \in \mathrm{Lose}$, and $(q, b) \in D(\mathcal{M}) \implies \sigma(q, b) \in \mathrm{Draw}$.*

*Proof.* At any canonical state $\sigma(q, b) = (R(b), \{q\})$, $X(R(b)) = 0$, and every red move from $R(b)$ either moves $z_j/o_j \to sp2_j$ ($X: 0 \to 1$) or moves $z_j \to a_j$ / $o_j \to b_j$ ($X: 0 \to 3$).
- **`ACCEPT`:** P1 plays $q \to g_0$ ($0 \oplus 0 = 0 \implies \mathrm{Lose}$ by Lemma 9(1)).
- **`REJECT`, `EXISTS`, `FORALL`:** Identical to Proposition 8, with $\{g_1, g_3\}$ punishing every red move ($X \in \{1, 3\}$) and losing when moved to at $X = 0$.
- **`BRANCH(i, q_a, q_b)`:** From $c0_q$ at $X = 0$: if $b_i = 1$ ($o_i \in R(b)$), P2 plays $c0_q \to o_i$ (blue removed, $B = \emptyset, X = 0 \implies \mathrm{Lose}$); if $b_i = 0$ ($o_i \notin R(b)$), $c0_q \to o_i$ lands blue on empty $o_i$ ($\mathrm{Win}$ by Lemma 9(2)), while $g_1, g_3$ and all red moves lose, forcing $c0_q \to q_a$. Symmetrically for $c1_q$.
- **`FLIP01(i, q_n)`** ($b_i = 0$, $z_i \in R(b)$, $X = 0$):
  1. *Ply 1 from $(R(b), \{q\})$:* Blue moves to $g_1, g_2$, empty $sp_j$, or $\mathrm{chk}_{a_k}/\mathrm{chk}_{b_j}$ (all at $X = 0$) land in $\mathrm{Win}$ (Lemma 9(1,2,4)); $q \to \mathrm{fp}_q$ is met by $\mathrm{fp}_q \to z_i$ (blue removed on $z_i \in R(b)$, $B = \emptyset, X = 0 \implies \mathrm{Lose}$); red $z_j/o_j \to sp2_j$ ($X: 0 \to 1$) is met by $q \to g_1$ ($\mathrm{Lose}$); wrong red $z_k \to a_k$ ($k \neq i$) or $o_j \to b_j$ ($X: 0 \to 3$) is met by $q \to \mathrm{chk}_{a_k}$ (resp. $q \to \mathrm{chk}_{b_j}$), which is in $\mathrm{Lose}$ by Lemma 9(4) because $X = 3$ and $a_k/b_j \in R$! Only $z_i \to a_i$ ($X: 0 \to 3$) survives.
  2. *Ply 2 from $(R_1, \{q\})$ ($a_i \in R_1, X = 3$):* Blue moves to $g_1, g_2$, empty $sp_j$, $\mathrm{chk}_{a_k}$ ($k \neq i$, $a_k$ empty), $\mathrm{chk}_{b_j}$ ($b_j$ empty), or $\mathrm{fp}_q$ (met by $\mathrm{fp}_q \to g_3$) all lose; $a_i \to sp2_i$ ($X: 3 \to 1$) is met by $q \to g_1$; $a_i \to sp_i$ ($X: 3 \to 0$) is met by $q \to sp_i$ (blue removed, $X = 0 \implies \mathrm{Lose}$); $z_r/o_r \to sp2_r$ ($X: 3 \to 2$) is met by $q \to g_2$; $z_r \to a_r$ or $o_r \to b_r$ ($r \neq i$) is met by $a_r/b_r \to sp_r$, entering $\mathcal{I}_{\mathrm{rem}}(q, i) \subseteq \mathrm{Lose}$ (Lemma 10!). Only $a_i \to o_i$ ($X: 3 \to 0$) survives.
  3. *Ply 3 from $(R(b^{(i \mapsto 1)}), \{q\})$ ($X = 0$):* Blue moves to $g_1, g_2$, empty $sp_j$, or $\mathrm{chk}_{a_k}/\mathrm{chk}_{b_j}$ lose; any red move to $sp2_j$ ($X: 0 \to 1$) is met by $q \to g_1$; any red move to $a_k$ ($k \neq i$) or $b_j$ (including $o_i \to b_i$) ($X: 0 \to 3$) is met by $q \to \mathrm{chk}_{a_k}/\mathrm{chk}_{b_j} \in \mathrm{Lose}$ (Lemma 9(4)). Only $q \to \mathrm{fp}_q$ survives.
  4. *Ply 4 from $(R(b^{(i \mapsto 1)}), \{\mathrm{fp}_q\})$ ($X = 0$):* Since $z_i$ is empty, $\mathrm{fp}_q \to z_i \in \mathrm{Win}$ (Lemma 9(2)); $\mathrm{fp}_q \to g_1, g_3 \in \mathrm{Win}$; any red move sets $X \in \{1, 3\}$ and is met by $\mathrm{fp}_q \to g_X$. Only $\mathrm{fp}_q \to q_n$ survives, reaching $\sigma(q_n, b^{(i \mapsto 1)})$.
- **`FLIP10(i, q_n)`:** Symmetric.

Induction on rank gives $W \implies \mathrm{Win}$ and $L \implies \mathrm{Lose}$, and the same dual non-losing strategies give $D \implies \mathrm{Draw}$. $\blacksquare$

Combining §2, Lemma 2, and Proposition 11 proves **Theorem 3**. $\blacksquare$

### 6.2 Proof of Theorem 4 (Acyclic / DAG `Remove` is $\mathsf{PSPACE}$-Complete)
Membership in $\mathsf{PSPACE}$ was proved in §2. For $\mathsf{PSPACE}$-hardness, reduce from `TQBF` (Garey & Johnson 1979, Problem LO1): given a closed quantified CNF formula $\Phi = Q_0 x_0 \, Q_1 x_1 \dots Q_{n_v - 1} x_{n_v - 1} \, \bigwedge_{c=1}^C \bigvee_{\ell \in \Gamma_c} \ell$ (with $Q_i \in \{\exists, \forall\}$ and $C \ge 1$ non-empty clauses), pad $m := n_v$ to an even integer $m \ge 2$ (adding one dummy variable if $n_v$ is odd or $n_v = 0$), and build a strictly acyclic `WF-ABRM` $\mathcal{M}_\Phi$ using **no `FLIP10` instructions**:
1. Create global `q_acc` (`ACCEPT`) and `q_rej` (`REJECT`).
2. For each clause $\Gamma_c$, map each literal $(x_v, +)$ to `BRANCH(v, q_rej, q_acc)` and $(x_v, -)$ to `BRANCH(v, q_acc, q_rej)`, combine literals within $\Gamma_c$ via a binary tree of `EXISTS` states, and combine all $C$ clause roots via a binary tree of `FORALL` states yielding formula entry state `q_eval`.
3. Building backward for $i = m - 1, \dots, 0$ starting from `cur = q_eval`: if $i \ge n_v$ (dummy variable) leave `cur` unchanged; otherwise introduce `q_flip_i = FLIP01(i, cur)`, `q_br_i = BRANCH(i, q_flip_i, cur)`, and set `cur` to `EXISTS(cur, q_br_i)` (if $Q_i = \exists$) or `FORALL(cur, q_br_i)` (if $Q_i = \forall$). Set $q_0 := \texttt{cur}$ and $b^{(0)} := 0^m$.

Clearly $\mathcal{M}_\Phi$ is an acyclic `WF-ABRM` (zero cycles in its control graph, hence $D(\mathcal{M}_\Phi) = \emptyset$) and $\Phi$ is true $\iff (q_0, 0^m) \in W(\mathcal{M}_\Phi)$.

Now apply the construction $G_{\mathrm{rem}}(\mathcal{M}_\Phi)$ of §6.1, **deleting** all vertices $b_j$ and $\mathrm{chk}_{b_j}$ ($0 \le j < m$) together with their incident arcs (since $\mathcal{M}_\Phi$ has no `FLIP10` instructions, no control vertex ever enters $b_j$, and each reduced $5$-vertex cell $C^{\mathrm{dag}}_j = \{z_j, a_j, o_j, sp_j, sp2_j\}$ retains the exact same $\gamma_{\mathrm{red}}$-values: $\gamma(sp2_j) = 0$, $\gamma(z_j) = \gamma(o_j) = \gamma(sp_j) = 1$, $\gamma(a_j) = 2$!).
- **Strict acyclicity of $E_1 \cup E_2$:** Every arc in $E_1 \cup E_2$ strictly advances along the global topological order
  $$V_{\mathrm{ctrl}}\text{ (in control-DAG order)} \;\prec\; \{\mathrm{chk}_{a_j}\} \;\prec\; \{z_j\} \;\prec\; \{a_j\} \;\prec\; \{o_j, sp_j\} \;\prec\; \{sp2_j\} \;\prec\; g_3 \;\prec\; g_2 \;\prec\; g_1 \;\prec\; g_0.$$
  Hence $G^{\mathrm{dag}}_{\mathrm{rem}}(\mathcal{M}_\Phi)$ is a simple loopless DAG with $E_1 \cap E_2 = \emptyset$ and zero reachable same-type collisions.
- **Exact correctness:** Every step of Lemmas 9–10 and Proposition 11 restricts verbatim to the sub-digraph without $b_j, \mathrm{chk}_{b_j}$ (in particular, from $o_j$ the only red move is $o_j \to sp2_j$, changing $X: 0 \to 1$ or $3 \to 2$, which is still punished by $g_1$ or $g_2$!). Thus $\Phi$ is true $\iff G^{\mathrm{dag}}_{\mathrm{rem}}(\mathcal{M}_\Phi)$ is an $\mathsf{N}$-position. $\blacksquare$

---

## 7. Exact Computational Verification

The standalone pure-integer verification script [`verify.py`](verify.py) (zero floats, zero complex numbers, zero true divisions `/`, stdlib only; runs under `.venv/bin/python -B -W error -u`) independently verifies every construction and theorem:
1. **Structural invariants:** simple, loopless, $E_1 \cap E_2 = \emptyset$, zero reachable same-type collisions (`ST=COLLIDE` vs `ST=BLK` agree identically in outcome, remoteness, and reachable state count), plus strict topological acyclicity of $E_1 \cup E_2$ for DAG `Remove`.
2. **All-5 outcome transforms (Lemma 2):** verifies `dualize`, `loop-on-reject`, and `loop-on-accept` on cyclic `WF-ABRM`s across all three games (`Annihilation`, `Hit`, `Remove`).
3. **Random cyclic `WF-ABRM` stress suites (compared against exact `WF-ABRM` retrograde solver):**
   - `Annihilation`: $m = 2$ (`50/50`) and $m = 3$ (`15/15`) (`W=24, L=20, D=21`) plus `2-bit` (`ACC`/`REJ`) and `3-bit` (`ACC`) binary counters.
   - `Hit` (odd-$m$): $m = 2 \to 3$ (`15/15`) and $m = 3$ (`10/10`) (`W=7, L=4, D=14`) plus `2-bit` binary counters (`ACC` and `REJ`).
   - `Remove` (even-$m$): $m = 2$ (`50/50`) (`W=18, L=8, D=24`) plus `2-bit` binary counters (`ACC` and `REJ`) plus `m = 3 -> 4` unit tests (`FLIP01->ACC`, `FLIP01->REJ`).
4. **DAG `Remove` (Theorem 4):** `40/40` random `2-var` `TQBF` instances (`W=27, L=13`) verified against brute-force `TQBF` evaluation with Kahn's topological sort verifying strict acyclicity of $E_1 \cup E_2$.
5. **End-to-end ATM compilation (Lemma 1):** compiles a concrete cyclic alternating Turing machine ($\Gamma = \{0, 1\}$, space $2$, all $4$ inputs, covering rejecting and looping outcomes) into `WF-ABRM` and verifies exact outcome agreement across `Annihilation`, `Hit`, and `Remove` under both `ST=COLLIDE` and `ST=BLK`.

---

## References

1. A. K. Chandra, D. C. Kozen, and L. J. Stockmeyer, *Alternation*, Journal of the ACM **28**(1):114–133 (1981), `doi:10.1145/322234.322243`.
2. E. D. Demaine and R. A. Hearn, *Playing Games with Algorithms: Algorithmic Combinatorial Game Theory*, in *Games of No Chance 3*, MSRI Publications 56, Cambridge University Press, pp. 3–56 (2009), `doi:10.1017/cbo9780511807251.002`, `arXiv:cs/0106019v2`.
3. D. Dereniowski, *The Complexity of Node Blocking for Dags*, `arXiv:0802.3513v1` (2008).
4. A. S. Fraenkel and E. Goldschmidt, *PSPACE-hardness of some combinatorial games*, Journal of Combinatorial Theory, Series A **46**(1):21–38 (1987), `doi:10.1016/0097-3165(87)90074-4`.
5. A. S. Fraenkel and Y. Yesha, *Complexity of problems in games, graphs and algebraic equations*, Discrete Applied Mathematics **1**(1–2):15–30 (1979), `doi:10.1016/0166-218x(79)90012-x`.
6. A. S. Fraenkel and Y. Yesha, *Theory of annihilation games—I*, Journal of Combinatorial Theory, Series B **33**(1):60–86 (1982), `doi:10.1016/0095-8956(82)90058-2`.
7. M. R. Garey and D. S. Johnson, *Computers and Intractability: A Guide to the Theory of NP-Completeness*, W. H. Freeman, New York (1979).
8. A. S. Goldstein and E. M. Reingold, *The complexity of pursuit on a graph*, Theoretical Computer Science **143**(1):93–112 (1995), `doi:10.1016/0304-3975(95)80026-6`.
9. L. J. Stockmeyer and A. K. Chandra, *Provably difficult combinatorial games*, SIAM Journal on Computing **8**(2):151–174 (1979), `doi:10.1137/0208013`.
