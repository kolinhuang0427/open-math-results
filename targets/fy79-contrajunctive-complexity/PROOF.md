# Exact Complexity of Partizan `Contrajunctive` Annihilation

We settle the exact computational complexity of the partizan annihilation game `Contrajunctive` posed in Aviezri S. Fraenkel and Yaacov Yesha (*Discrete Appl. Math.* **1**(1–2):15–30, 1979, `doi:10.1016/0166-218x(79)90012-x`) and restated as open in Erik D. Demaine and Robert A. Hearn (`arXiv:cs/0106019v2`, 2008-04-22, §4.3, `sanitized.tex` L756–759):
- **General (cyclic) digraphs:** **$\mathsf{EXPTIME}$-complete** for all five outcome formulations ($W_L$, $W_R$, $D$, $W_L \cup D$, and 3-way classification).
- **Acyclic digraphs (DAGs):** **$\mathsf{PSPACE}$-complete** for both outcome formulations ($W_L$ and $W_R$; no draws occur).

All constructions produce **simple, loopless, arc-disjoint** ($E_L \cap E_R = \emptyset$) directed graphs, and we prove completeness under **both** collision rules:
- **`ST=COLLIDE` (primary rule, `arXiv:cs/0106019v2` L729):** moving any token onto a vertex containing a token *of any type* annihilates both tokens (Theorems 1 and 2; holds with 1 token type, and with any fixed $k \ge 2$ token types by adding isolated sink tokens of types $2, \dots, k$).
- **`ST=BLK` (alternative rule):** same-type collisions are forbidden and opposite-type collisions annihilate both tokens (Theorem 3, 2 token types).

---

## 1. Formal Definitions and Main Theorems

> **Definition (`Contrajunctive`).** An instance is a tuple $(G, T_1^0, \dots, T_k^0)$ where $G = (V, E_L \cup E_R)$ is a finite directed graph with player arc sets $E_L, E_R \subseteq V \times V$ for Left (Player 1) and Right (Player 2) respectively, and $T_1^0, \dots, T_k^0 \subseteq V$ are pairwise disjoint initial token placements (at most one token per vertex). Players alternate moves, Left moving first. On Left's turn (resp. Right's turn), the player chooses *any* token of *any* type at some vertex $u$ and an arc $(u, v) \in E_L$ (resp. $(u, v) \in E_R$):
> - if $v$ is empty, the token moves from $u$ to $v$;
> - under **`ST=COLLIDE`**, if $v$ holds a token (of any type), both tokens are annihilated (removed);
> - under **`ST=BLK`**, if $v$ holds an opposite-type token, both tokens are annihilated; if $v$ holds a same-type token, the move is illegal.
>
> Under *normal play*, a player with no legal move loses (and the opponent wins); infinite play is a *draw* $D$. Let $W_L, W_R, D$ denote Left forced win, Right forced win, and draw under optimal play.

- **Theorem 1 (Cyclic `ST=COLLIDE`).** *For every fixed $k \ge 1$, on general directed graphs with `ST=COLLIDE` — even restricted to simple, loopless, arc-disjoint ($E_L \cap E_R = \emptyset$) digraphs — deciding $W_L$, deciding $W_R$, deciding $D$, deciding $W_L \cup D$, and computing the exact $3$-way outcome in $\{W_L, W_R, D\}$ are all $\mathsf{EXPTIME}$-complete.*
- **Theorem 2 (DAG `ST=COLLIDE`).** *For every fixed $k \ge 1$, on directed acyclic graphs ($E_L \cup E_R$ acyclic) with `ST=COLLIDE` — even restricted to simple, loopless, arc-disjoint DAGs — deciding $W_L$ and deciding $W_R$ are both $\mathsf{PSPACE}$-complete.*
- **Theorem 3 (2-Type `ST=BLK`).** *Under `ST=BLK` with $k = 2$ token types (on simple, loopless, arc-disjoint digraphs), general cyclic `Contrajunctive` is $\mathsf{EXPTIME}$-complete (all five formulations, with $\Delta^+(G) \le 4$), and DAG `Contrajunctive` is $\mathsf{PSPACE}$-complete (both $W_L$ and $W_R$).*

---

## 2. Upper Bounds ($\mathsf{EXPTIME}$ on General Digraphs; $\mathsf{PSPACE}$ on DAGs)

### Membership in $\mathsf{EXPTIME}$ (General Digraphs)
Let $n = |V|$. Since each vertex holds either "empty" or one of $k$ token types (at most $n$ distinct types can be initially occupied even if $k$ is given in the input), every reachable configuration assigns each vertex a value in $\{0, 1, \dots, \min(k, n)\}$, and the turn bit lies in $\{L, R\}$. Hence the configuration graph $\mathcal{G} = (\mathcal{S}, \mathcal{A})$ satisfies $|\mathcal{S}| \le 2(k + 1)^n$ (for fixed $k$, $2^{O(n)}$; for unbounded $k$, $2(n+1)^n = 2^{O(n \log n)}$), and each configuration has out-degree at most $n^2$, so $|\mathcal{A}| \le n^2 |\mathcal{S}|$.

Standard retrograde attractor labeling on $\mathcal{G}$ runs in deterministic time $O(|\mathcal{S}| + |\mathcal{A}|) \subseteq \mathsf{EXPTIME}$:
1. Initialize $\mathrm{rem}(x) := \deg^+_{\mathcal{G}}(x)$ for all $x \in \mathcal{S}$; enqueue all $x$ with $\mathrm{rem}(x) = 0$ with label $\mathsf{L}$ (current mover loses).
2. Pop $x$; for each unlabeled predecessor $y$ with $(y, x) \in \mathcal{A}$:
   - if $\mathrm{label}(x) = \mathsf{L}$, set $\mathrm{label}(y) := \mathsf{W}$ and enqueue $y$;
   - if $\mathrm{label}(x) = \mathsf{W}$, decrement $\mathrm{rem}(y)$; if $\mathrm{rem}(y) = 0$, set $\mathrm{label}(y) := \mathsf{L}$ and enqueue $y$.
3. Label all remaining unlabeled states $\mathsf{D}$ (draw).

By induction on enqueue order, $\mathrm{label}(x) = \mathsf{W}$ (resp. $\mathsf{L}$) iff the current mover (resp. opponent) has a forced finite-ply win. On the remaining set $U$, no state has an arc to an $\mathsf{L}$-state and every state has at least one arc back into $U$, so both players can stay in $U$ indefinitely and force a draw. Converting the initial state's label (Left to move) gives $\{W_L, W_R, D\}$ in $\mathsf{EXPTIME}$.

### Membership in $\mathsf{PSPACE}$ (DAGs)
Fix a topological ordering $\tau : V \to \{1, \dots, n\}$ with $\tau(u) < \tau(v)$ for every $(u, v) \in E_L \cup E_R$. For any configuration $C$ with occupied vertex set $S \subseteq V$, define
$$\Lambda(C) \;:=\; \sum_{u \in S} (n + 1 - \tau(u)) \;\in\; \{0, 1, \dots, n^2\}.$$
Every legal move (under either `ST=COLLIDE` or `ST=BLK`) either moves a token from $u$ to an empty $v$ (decreasing $\Lambda$ by $\tau(v) - \tau(u) \ge 1$) or annihilates two tokens at $u$ and $v$ (decreasing $\Lambda$ by $2n + 2 - \tau(u) - \tau(v) \ge 3$). Hence every play terminates in at most $n^2$ plies with no draws. Recursive minimax search uses $O(n)$ space per frame and depth $\le n^2$, hence $O(n^3)$ total space $\subseteq \mathsf{PSPACE}$.

---

## 3. Intermediate Model: Well-Formed Alternating Bit-Register Machines (`WF-ABRM`)

> **Definition (`WF-ABRM`).** A *well-formed Alternating Bit-Register Machine* is a tuple $\mathcal{M} = (m, Q, \delta, q_0, b^{(0)})$ where $m \ge 2$, $Q$ is a finite set of states with $q_0 \in Q$, $b^{(0)} \in \{0, 1\}^m$, and $\delta$ assigns to each $q \in Q$ one of seven instructions:
> 1. `ACCEPT`, $\;$ 2. `REJECT`, $\;$ 3. `EXISTS(q_a, q_b)`, $\;$ 4. `FORALL(q_a, q_b)`, $\;$ 5. `BRANCH(i, q_a, q_b)` ($i \in \{1, \dots, m\}$), $\;$ 6. `FLIP01(i, q_n)`, $\;$ 7. `FLIP10(i, q_n)`.
>
> **Well-formedness guard:** (i) $\delta(q_0)$ is neither `FLIP01` nor `FLIP10`; (ii) no `EXISTS`, `FORALL`, `FLIP01`, or `FLIP10` targets a `FLIP01`/`FLIP10` state; (iii) for every `BRANCH(i, q_a, q_b)`, if $\delta(q_a)$ is a flip then it is `FLIP01(i, ·)` on the same bit $i$, and if $\delta(q_b)$ is a flip then it is `FLIP10(i, ·)` on the same bit $i$.

Call $(q, b) \in Q \times \{0, 1\}^m$ **precondition-valid** (`(q, b) in PV(M)`) if $\delta(q) = \texttt{FLIP01}(i, \cdot) \implies b_i = 0$ and $\delta(q) = \texttt{FLIP10}(i, \cdot) \implies b_i = 1$. Clearly $(q_0, b^{(0)}) \in \mathrm{PV}(\mathcal{M})$ and every legal transition preserves $\mathrm{PV}(\mathcal{M})$. Write $b^{(i \mapsto c)}$ for $b$ with bit $i$ set to $c$. Define the accepting least fixed point $W(\mathcal{M}) = \bigcup_{t \ge 0} W_t(\mathcal{M}) \subseteq \mathrm{PV}(\mathcal{M})$:
- $W_0 := \{(q, b) \in \mathrm{PV}(\mathcal{M}) : \delta(q) = \texttt{ACCEPT}\}$;
- $W_{t+1}$ adds $(q, b) \in \mathrm{PV}(\mathcal{M})$ whenever: `EXISTS(q_a, q_b)` has $\{(q_a, b), (q_b, b)\} \cap W_t \neq \emptyset$; `FORALL(q_a, q_b)` has $\{(q_a, b), (q_b, b)\} \subseteq W_t$; `BRANCH(i, q_a, q_b)` has $(q_a, b) \in W_t$ (if $b_i = 0$) or $(q_b, b) \in W_t$ (if $b_i = 1$); `FLIP01(i, q_n)` has $(q_n, b^{(i \mapsto 1)}) \in W_t$; or `FLIP10(i, q_n)` has $(q_n, b^{(i \mapsto 0)}) \in W_t$.

We say $\mathcal{M}$ *accepts* iff $(q_0, b^{(0)}) \in W(\mathcal{M})$.

> **Lemma 1 (Completeness of `WF-ABRM` for $\mathsf{EXPTIME}$ and Acyclic `FLIP01`-only `WF-ABRM` for $\mathsf{PSPACE}$).**
> 1. Every language $\mathcal{L} \in \mathsf{EXPTIME}$ polynomial-time many-one reduces to deciding whether a `WF-ABRM` $\mathcal{M}_w$ accepts.
> 2. Every instance $\Phi$ of `TQBF` (Garey–Johnson 1979) polynomial-time many-one reduces to deciding whether an acyclic (state-transition graph a DAG) `FLIP01`-only `WF-ABRM` $\mathcal{M}_\Phi$ accepts.

*Proof.*
1. By Chandra, Kozen, and Stockmeyer (*J. ACM* **28**(1):114–133, 1981, `doi:10.1145/322234.322243`, Theorem 3.4: $\mathsf{EXPTIME} = \mathsf{APSPACE}$), fix a single-tape alternating Turing machine $M = (Q_M, \Sigma, \Gamma, \delta_M, q_{\mathrm{init}}, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ ($Q_M = Q_\exists \sqcup Q_\forall \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, $|\Gamma| \ge 2$, blank $\sqcup \in \Gamma$) and polynomial $p(n) \ge \max(n, 2)$ keeping its head inside $\{1, \dots, p(n)\}$ on every input $w \in \Sigma^n$ and deciding $\mathcal{L}$. Set $k := \lceil \log_2 |\Gamma| \rceil \ge 1$, fix an injection $\mathrm{enc} : \Gamma \hookrightarrow \{0, 1\}^k$, set $m := \max(2, k p(n))$, store cell $h$ in bits $(h-1)k+1, \dots, hk$, and initialize $b^{(0)}$ to encode $w_1 \dots w_n \sqcup^{p(n)-n}$. For each $(q, h) \in Q_M \times \{1, \dots, p(n)\}$, add entry state `E(q, h)` (`ACCEPT`/`REJECT` for $q_{\mathrm{acc}}/q_{\mathrm{rej}}$; otherwise a depth-$k$ binary `BRANCH` read tree over cell $h$'s bits routing non-$\mathrm{enc}(\Gamma)$ leaves to global `G_REJ`, and each valid $\sigma$-leaf to a binary tree of `EXISTS` (resp. `FORALL`) states over all $\tau_j = (q', \sigma', \Delta) \in \delta_M(q, \sigma)$ — or `G_REJ`/`G_ACC` if $\delta_M(q, \sigma) = \emptyset$ — each followed by a $k$-step write chain updating bit $i_r = (h-1)k+r$ to $c_r = \mathrm{enc}(\sigma')_r$ via `BRANCH(i_r, F01, next)` with `F01 = FLIP01(i_r, next)` if $c_r = 1$, or `BRANCH(i_r, next, F10)` with `F10 = FLIP10(i_r, next)` if $c_r = 0$, ending at `E(q', h+\Delta)` or `G_REJ` if $h+\Delta$ is out of bounds). Set $q_0 := \texttt{E}(q_{\mathrm{init}}, 1)$. Every flip state is entered only from its matching private `BRANCH` on the same bit and exits to a non-flip state; $q_0$ is non-flip; $|Q| = O(p(n))$. By induction on the least-fixed-point rank, $C_{\mathrm{init}}(w) \in W(M, w) \iff (\texttt{E}(q_{\mathrm{init}}, 1), b^{(0)}) \in W(\mathcal{M}_w)$.
2. Given a prenex QBF $\Phi = Q_1 x_1 \cdots Q_n x_n \, \bigwedge_{j=1}^s C_j$, set $m := \max(2, n)$ and $b^{(0)} := 0^m$. Build a strictly acyclic CNF checker chain from `CL_1` to `ACC` (each clause $C_j$ is a chain of `BRANCH` states on its variables jumping to the next clause on satisfaction and to global `REJ` if all literals fail). Then prepend quantifier blocks backwards for $i = n, \dots, 1$: state `Q_i` is `EXISTS(next, BR_i)` (if $Q_i = \exists$) or `FORALL(next, BR_i)` (if $Q_i = \forall$), where `BR_i = BRANCH(i, FL_i, next)` and `FL_i = FLIP01(i, next)`. This is strictly acyclic, `FLIP01`-only, well-formed (every `FL_i` is entered only from the $0$-branch of `BR_i`), and satisfies $\Phi$ true $\iff (q_0, 0^m) \in W(\mathcal{M}_\Phi)$ by backward induction on $i$. $\blacksquare$

---

## 4. The $d_i$-Shield Reduction (Proof of Theorems 1 and 2)

Given a `WF-ABRM` $\mathcal{M} = (m, Q, \delta, q_0, b^{(0)})$ ($m \ge 2$), we construct a simple, loopless, arc-disjoint ($E_L \cap E_R = \emptyset$) `Contrajunctive` instance $G_{\mathrm{sh}}(\mathcal{M}) = (V, E_L \sqcup E_R)$ with initial Type-1 token set $T_1^0$ (and, if $k \ge 2$ token types are desired, $k - 1$ additional isolated dead-sink vertices `dummy_2`, ..., `dummy_k` holding one token of each type $2, \dots, k$, which have zero incident arcs and never affect play).

### 4.1 Vertices and Arcs

Partition $V = V_{\mathrm{life}} \sqcup \{\texttt{dead}\} \sqcup V_{\mathrm{dum}} \sqcup V_{\mathrm{mem}} \sqcup V_{\mathrm{ctrl}}$, with $V_{\mathrm{ctrl}} = V_{\mathrm{ctrl}}^L \sqcup V_{\mathrm{ctrl}}^R$:

1. **Global Right-life structure $V_{\mathrm{life}}$ and Left dummy $V_{\mathrm{dum}}$:**
   - **Cyclic mode (Theorem 1):** $V_{\mathrm{life}} = \{\texttt{life}_1, \texttt{life}_2\}$ with $E_R$-arcs $(\texttt{life}_1, \texttt{life}_2), (\texttt{life}_2, \texttt{life}_1)$; $V_{\mathrm{dum}} = \emptyset$; set $\ell_{\mathrm{init}} := \texttt{life}_1$.
   - **DAG mode (Theorem 2, for acyclic `FLIP01`-only $\mathcal{M}$):** $V_{\mathrm{life}} = \{r_0, r_1, \dots, r_{m+2}\}$ with $E_R$-arcs $(r_t, r_{t+1})$ for $0 \le t \le m + 1$; $V_{\mathrm{dum}} = \{l_0, l_1\}$ with single $E_L$-arc $(l_0, l_1)$; set $\ell_{\mathrm{init}} := r_0$.
2. **Global sink:** `dead` (out-degree $0$ in both $E_L$ and $E_R$).
3. **Shielded memory cells $V_{\mathrm{mem}} = \bigcup_{i=1}^m C_i$, where $C_i = \{z_i, o_i, p_i, q_i, d_i\}$:**
   - $E_L$-arcs: $(z_i, o_i)$, $(o_i, z_i)$ (omitted in DAG mode), $(z_i, p_i)$, $(o_i, q_i)$, and $(p_i, \ell), (q_i, \ell)$ for every $\ell \in V_{\mathrm{life}}$.
   - $E_R$-arcs: $(d_i, p_i)$ and $(d_i, q_i)$ (the private 1-token shield for cell $i$).
4. **Control gadgets $V_{\mathrm{ctrl}} = V_{\mathrm{ctrl}}^L \sqcup V_{\mathrm{ctrl}}^R$:** For each $q \in Q$, place an entry vertex $q \in V_{\mathrm{ctrl}}^L$ and add auxiliaries and arcs (abbreviating $(v, V_{\mathrm{life}}) := \{(v, \ell) : \ell \in V_{\mathrm{life}}\}$; deduplicating parallel arcs if $q_a = q_b$):

| $\delta(q)$ | Auxiliaries | $E_L$-arcs | $E_R$-arcs (besides punishers below) |
|---|---|---|---|
| `ACCEPT` | none | $(q, V_{\mathrm{life}})$ | $(q, \texttt{dead})$ |
| `REJECT` | none | none | $(q, \texttt{dead})$ |
| `EXISTS(q_a, q_b)` | $\texttt{ex0}_q, \texttt{ex1}_q \in V_{\mathrm{ctrl}}^R$ | $(q, \texttt{ex0}_q), (q, \texttt{ex1}_q), (\texttt{ex0}_q, V_{\mathrm{life}}), (\texttt{ex1}_q, V_{\mathrm{life}})$ | $(q, \texttt{dead}), (\texttt{ex0}_q, q_a), (\texttt{ex1}_q, q_b)$ |
| `FORALL(q_a, q_b)` | $\texttt{fa}_q \in V_{\mathrm{ctrl}}^R$ | $(q, \texttt{fa}_q), (\texttt{fa}_q, V_{\mathrm{life}})$ | $(q, \texttt{dead}), (\texttt{fa}_q, q_a), (\texttt{fa}_q, q_b)$ |
| `BRANCH(i, q_a, q_b)` | $\texttt{c0}_q, \texttt{c1}_q \in V_{\mathrm{ctrl}}^R$ | $(q, \texttt{c0}_q), (q, \texttt{c1}_q), (\texttt{c0}_q, V_{\mathrm{life}}), (\texttt{c1}_q, V_{\mathrm{life}})$ | $(q, \texttt{dead}), (\texttt{c0}_q, o_i), (\texttt{c0}_q, q_a), (\texttt{c1}_q, z_i), (\texttt{c1}_q, q_b)$ |
| `FLIP01(i, q_n)` | $d_q \in V_{\mathrm{ctrl}}^L,\; f'_q \in V_{\mathrm{ctrl}}^R$ | $(q, f'_q), (d_q, f'_q), (f'_q, V_{\mathrm{life}})$ | $(q, d_q), (d_q, \texttt{dead}), (f'_q, z_i), (f'_q, q_n)$ |
| `FLIP10(i, q_n)` *(cyclic only)* | $d_q \in V_{\mathrm{ctrl}}^L,\; f'_q \in V_{\mathrm{ctrl}}^R$ | $(q, f'_q), (d_q, f'_q), (f'_q, V_{\mathrm{life}})$ | $(q, d_q), (d_q, \texttt{dead}), (f'_q, o_i), (f'_q, q_n)$ |

   - **Attack-punisher arcs:** For **every** $v \in V_{\mathrm{ctrl}}^L$ and **every** $j \in \{1, \dots, m\}$, add $(v, p_j)$ and $(v, q_j)$ to $E_R$.

### 4.2 Initial Configuration $S_0$

$$S_0 \;:=\; \{q_0, \ell_{\mathrm{init}}\} \;\cup\; \{z_i : b^{(0)}_i = 0\} \;\cup\; \{o_i : b^{(0)}_i = 1\} \;\cup\; \{d_1, \dots, d_m\} \;\cup\; (\{l_0\} \text{ if DAG mode}).$$
Left moves first from $S_0$.

### 4.3 Structural Properties

> **Lemma 2 (Disjointness, Simplicity, Size, and Acyclicity).** $G_{\mathrm{sh}}(\mathcal{M})$ is simple, loopless, satisfies $E_L \cap E_R = \emptyset$, and is constructible in polynomial time ($|V| \le m + 6 + 5m + 3|Q|$). In DAG mode, $E_L \cup E_R$ is strictly acyclic.

*Proof.* Inspect outgoing arcs by source block:
- `dead` and `dummy_*`: out-degree $0$.
- $V_{\mathrm{dum}}$: $E_L$ stays in $V_{\mathrm{dum}}$ ($l_0 \to l_1$); $E_R = \emptyset$.
- $V_{\mathrm{life}}$: $E_R$ stays in $V_{\mathrm{life}}$ (loopless); $E_L = \emptyset$.
- $V_{\mathrm{mem}}$: $E_L$ goes from $\{z_i, o_i\}$ to $\{z_i, o_i, p_i, q_i\}$ (loopless) and from $\{p_i, q_i\}$ to $V_{\mathrm{life}}$; $E_R$ goes only from $d_i$ to $\{p_i, q_i\}$. Pairwise disjoint sources/targets, no overlap.
- $V_{\mathrm{ctrl}}^R$: $E_L$ enters $V_{\mathrm{life}}$; $E_R$ enters $V_{\mathrm{mem}} \cup V_{\mathrm{ctrl}}^L$. Disjoint, loopless.
- $V_{\mathrm{ctrl}}^L$: $E_L$ enters $V_{\mathrm{ctrl}}^R \cup V_{\mathrm{life}}$; $E_R$ enters $\{\texttt{dead}, d_q\} \cup \{p_j, q_j\}$ ($u = q \neq d_q$). Disjoint, loopless.

In DAG mode, the block ordering $V_{\mathrm{ctrl}}$ (ordered by the DAG order of $Q$, with $q \prec d_q \prec \mathrm{aux}_q \prec q_{\mathrm{next}}$) $\prec \{z_i\} \prec \{o_i\} \prec \{p_i, q_i\} \prec V_{\mathrm{life}}$ (ordered $r_0 \prec \cdots \prec r_{m+2}$), together with $\{d_i\} \prec \{p_i, q_i\}$, `dead`, and $l_0 \prec l_1$, is a strict topological order for all of $E_L \cup E_R$. $\square$

### 4.4 Regimes and Key Lemmas

Call a reachable configuration $S$ **Active** if:
- $|S \cap V_{\mathrm{ctrl}}| = 1$, $|S \cap V_{\mathrm{life}}| = 1$, $S \cap \{\texttt{dead}\} = \emptyset$,
- $d_i \in S$, $p_i, q_i \notin S$, and $|S \cap \{z_i, o_i\}| = 1$ for every $i \in \{1, \dots, m\}$.

For Active $S$, define $b(S) \in \{0, 1\}^m$ by $b_i(S) = 1 \iff o_i \in S$, and write $S \sim (q, b)$ if $S \cap V_{\mathrm{ctrl}} = \{q\}$ and $b(S) = b$. Note $S_0 \sim (q_0, b^{(0)})$.

> **Shield-Pairing Lemma (Post-Life Win).** Suppose $S$ satisfies $S \cap V_{\mathrm{ctrl}} = \emptyset$ and $S \cap V_{\mathrm{life}} = \emptyset$, and define $K(S) := \{k \in \{1, \dots, m\} : d_k \in S\}$. Assume that for every $k \in K(S)$, we have $p_k, q_k \notin S$ and $S \cap \{z_k, o_k\} \neq \emptyset$. (Tokens on `dead`, $V_{\mathrm{dum}}$, $\{z_k, o_k\}$, and $\{p_r, q_r\}$ for $r \notin K(S)$ are arbitrary, as all have out-degree $0$ in $E_R$.)
> 1. From $(S, R)$ (Right to move), Left has a forced winning strategy (in both cyclic and DAG modes).
> 2. If instead $S' = S \cup \{u\}$ for a single $u \in \{p_r, q_r\}$ with $r \in K(S)$ (so $p_r, q_r \notin S$, $S \cap \{z_r, o_r\} \neq \emptyset$, and every $k \in K(S) \setminus \{r\}$ satisfies $p_k, q_k \notin S'$ and $S' \cap \{z_k, o_k\} \neq \emptyset$), then from $(S', L)$ (Left to move), Left also has a forced winning strategy (in both cyclic and DAG modes).

*Proof.* Notice that in both parts, $\{d_k : k \in K\}$ are the **only** vertices in the configuration with positive out-degree in $E_R$ (`dead`, $V_{\mathrm{dum}}$, $\{z_k, o_k\}$, and $\{p_k, q_k\}$ all have out-degree $0$ in $E_R$).

**Part 1:** By induction on $|K(S)|$. If $K(S) = \emptyset$, Right has zero legal moves and loses immediately. Otherwise Right must play $d_k \xrightarrow{E_R} p_k$ or $d_k \xrightarrow{E_R} q_k$ for some $k \in K(S)$, removing $d_k$ (so $K$ shrinks to $K(S) \setminus \{k\}$) and placing a token on empty $p_k$ or $q_k$ (out-degree $0$ in $E_R$). Since $S \cap \{z_k, o_k\} \neq \emptyset$, Left replies $o_k \xrightarrow{E_L} q_k$ (if $o_k \in S$) or $z_k \xrightarrow{E_L} p_k$ (otherwise, so $z_k \in S$). Whether this lands on an empty vertex or annihilates Right's token, no other cell is affected, so the hypothesis holds with $|K|$ strictly decreased by $1$. By induction, Left wins.

**Part 2:** In **DAG mode**, Left plays $u \xrightarrow{E_L} r_{m+2}$ (landing on the empty sink $r_{m+2}$, which has out-degree $0$ in $E_R$); now $p_r, q_r$ are empty and every $k \in K(S)$ satisfies the hypothesis of Part 1 (with $r_{m+2}$ inert), so Left wins by Part 1. In **cyclic mode**, assume by symmetry between $(z_r, p_r)$ and $(o_r, q_r)$ that $u = p_r$. We first prove a sub-claim: *if $S'' \cap V_{\mathrm{ctrl}} = S'' \cap V_{\mathrm{life}} = \emptyset$, $r \in K(S'')$, $S'' \cap C_r \in \{\{z_r, p_r, d_r\}, \{o_r, p_r, d_r\}, \{z_r, p_r, q_r, d_r\}\}$, and every $k \in K(S'') \setminus \{r\}$ satisfies $p_k, q_k \notin S''$ and $S'' \cap \{z_k, o_k\} \neq \emptyset$, then Left wins from $(S'', R)$.* We induct on $|K(S'')|$:
- If Right moves $d_k \to p_k$ or $q_k$ ($k \neq r$), Left replies $o_k \to q_k$ (if $o_k \in S''$) or $z_k \to p_k$ (otherwise, so $z_k \in S''$), keeping $S'' \cap C_r$ unchanged and shrinking $|K|$ by $1$; Left wins by the sub-claim IH.
- If Right moves $d_r \to p_r$ (annihilating both, so $r \notin K$), Left replies $z_r \to p_r$ (if $z_r \in S''$) or $o_r \to q_r$ (otherwise, so $o_r \in S''$), leaving Right to move with $r \notin K$; Left wins by Part 1.
- If Right moves $d_r \to q_r$ (so $r \notin K$), then: if $S'' \cap C_r = \{z_r, p_r, q_r, d_r\}$ (now $\{z_r, p_r\}$) or $\{z_r, p_r, d_r\}$ (now $\{z_r, p_r, q_r\}$), Left replies $z_r \to o_r$ (landing on empty $o_r$); if $S'' \cap C_r = \{o_r, p_r, d_r\}$ (now $\{o_r, p_r, q_r\}$), Left replies $o_r \to z_r$ (landing on empty $z_r$). In all three cases Right is to move with $r \notin K$, so Left wins by Part 1.

Now from $(S', L)$ with $u = p_r$ (and $p_r, q_r \notin S$, $S \cap \{z_r, o_r\} \neq \emptyset$), Left plays one move into the sub-claim (Right to move): $o_r \to q_r$ if $o_r, z_r \in S$ (giving $\{z_r, p_r, q_r, d_r\}$), $o_r \to z_r$ if $o_r \in S, z_r \notin S$ (giving $\{z_r, p_r, d_r\}$), or $z_r \to o_r$ if $z_r \in S, o_r \notin S$ (giving $\{o_r, p_r, d_r\}$). $\square$

> **Lemma 3 (Post-Control Regimes: Shield-Broken Win vs. Shield-Protected Survival).** Suppose a configuration $S$ satisfies $S \cap V_{\mathrm{ctrl}} = \emptyset$, $|S \cap V_{\mathrm{life}}| = 1$ (say $S \cap V_{\mathrm{life}} = \{\ell\}$), and $p_k, q_k \notin S$ for all $k \in \{1, \dots, m\}$.
> 1. **(Shield-Broken $\implies$ Left Win $W_L$):** If it is **Left's turn**, there exists $i$ with $\{z_i, o_i, d_i\} \subseteq S$, **and for every $k \neq i$ with $d_k \in S$ we have $S \cap \{z_k, o_k\} \neq \emptyset$**, then Left has a forced winning strategy from $(S, L)$ (in both cyclic and DAG modes).
> 2. **(Shield-Protected $\implies$ Right Survives / Wins):** If for every $k \in \{1, \dots, m\}$ we have $|S \cap \{z_k, o_k\}| \le 1$ and (whenever $|S \cap \{z_k, o_k\}| = 1$) $d_k \in S$, then:
>    - in **cyclic mode**, Right never loses from $(S, L)$ (or $(S, R)$), and if additionally some cell $j$ has $|S \cap \{z_j, o_j\}| = 1$ then Left also never loses from $(S, L)$ (hence outcome $D$);
>    - in **DAG mode** (where $S \cap V_{\mathrm{life}} = \{r_0\}$ and $|S \cap V_{\mathrm{dum}}| \le 1$), Right has a forced winning strategy from $(S, L)$ (outcome $W_R$).

*Proof.* Note that no arc enters $V_{\mathrm{ctrl}}$ from outside $V_{\mathrm{ctrl}}$, so $S \cap V_{\mathrm{ctrl}} = \emptyset$ holds forever.

**Part 1 (Left wins from $\{z_i, o_i, d_i\} \subseteq S$, Left to move):**
Left plays $z_i \xrightarrow{E_L} p_i$, reaching $S_1$ with $p_i, o_i, d_i, \ell \in S_1$, $p_k, q_k \notin S_1$ for all $k \neq i$, $q_i \notin S_1$, and $S_1 \cap \{z_k, o_k\} \neq \emptyset$ for all $k \in K(S_1) \setminus \{i\}$, with Right to move. Consider every legal move of Right from $S_1$ (note `d_k` for $k \in K(S_1)$ and $\ell$ are the only vertices in $S_1$ with positive out-degree in $E_R$):
- If Right moves $d_k \xrightarrow{E_R} p_k$ or $d_k \xrightarrow{E_R} q_k$ for some $k \neq i$: $p_i, \ell$ remain occupied, so Left plays $p_i \xrightarrow{E_L} \ell$ (annihilating both). Now $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, $k \notin K(S_2)$, and every $r \in K(S_2)$ (including $r = i$, since $o_i \in S_2$) satisfies $p_r, q_r \notin S_2$ and $S_2 \cap \{z_r, o_r\} \neq \emptyset$. Left wins by **Shield-Pairing Lemma (1)**.
- If Right moves $d_i \xrightarrow{E_R} q_i$ (landing on empty $q_i$): Left plays $p_i \xrightarrow{E_L} \ell$ (annihilating both). Now $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, $i \notin K(S_2)$, and every $r \in K(S_2)$ satisfies $p_r, q_r \notin S_2$ and $S_2 \cap \{z_r, o_r\} \neq \emptyset$. Left wins by **Shield-Pairing Lemma (1)**.
- If Right moves $\ell \xrightarrow{E_R} \ell'$ (the other vertex in $V_{\mathrm{life}}$, or $r_{t+1}$ in DAG mode when $t < m + 2$): Left plays $p_i \xrightarrow{E_L} \ell'$ (annihilating both). Now $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, and every $r \in K(S_2)$ (including $r = i$, since $o_i \in S_2$) satisfies $p_r, q_r \notin S_2$ and $S_2 \cap \{z_r, o_r\} \neq \emptyset$. Left wins by **Shield-Pairing Lemma (1)**.
- If Right moves $d_i \xrightarrow{E_R} p_i$ (annihilating both $d_i$ and $p_i$): now $o_i, \ell$ remain occupied and $i \notin K(S_2)$. Left plays $o_i \xrightarrow{E_L} q_i$, reaching $S_3$ with $q_i, \ell \in S_3$, $i \notin K(S_3)$, and all $r \in K(S_3)$ satisfying $p_r, q_r \notin S_3$ and $S_3 \cap \{z_r, o_r\} \neq \emptyset$, with Right to move. If Right has zero legal moves (possible in DAG mode with $t = m + 2$ and $K(S_3) = \emptyset$), Right loses immediately. Otherwise Right moves either $d_k \to p_k/q_k$ ($k \in K(S_3)$), to which Left replies $q_i \xrightarrow{E_L} \ell$ (annihilating both; $k \notin K(S_4)$, Left wins by **Shield-Pairing Lemma (1)**), or $\ell \to \ell'$, to which Left replies $q_i \xrightarrow{E_L} \ell'$ (annihilating both; Left wins by **Shield-Pairing Lemma (1)**).

**Part 2 (Right survives / wins under Shield-Protected invariant):**
Notice that once $V_{\mathrm{ctrl}} = \emptyset$, Right can keep the invariant true on every turn:
- Whenever Left plays an attack $z_k \xrightarrow{E_L} p_k$ or $o_k \xrightarrow{E_L} q_k$ (note $d_k$ is occupied by the invariant!), Right immediately replies $d_k \xrightarrow{E_R} p_k$ or $d_k \xrightarrow{E_R} q_k$, annihilating both tokens (restoring $p_k, q_k \notin S$ and cell $k$ empty, without moving $\ell$!).
- Whenever Left plays any non-attack move (a flip $z_k \leftrightarrow o_k$ or $l_0 \to l_1$), the cell counts and shields are unchanged, and Right moves $\ell$ along its unique outgoing $E_R$-arc (in cyclic mode, alternating $\texttt{life}_1 \leftrightarrow \texttt{life}_2$ forever; in DAG mode, advancing $r_t \to r_{t+1}$).

In **cyclic mode**, Right never runs out of moves; and if some cell $j$ initially holds a token in $\{z_j, o_j\}$, Left can also survive forever simply by oscillating $z_j \leftrightarrow o_j$ (since Right has no $E_R$-arcs into $\{z_j, o_j\}$ once $V_{\mathrm{ctrl}} = \emptyset$). Thus optimal play is a draw $D$.

In **DAG mode**, Left has at most $1$ dummy move ($l_0 \to l_1$) and at most $m$ flip moves ($z_k \to o_k$, since there are no $o_k \to z_k$ arcs and $|S \cap \{z_k, o_k\}| \le 1$ for all $k$), hence at most $m + 1$ non-attack moves in total. Each attack is met $1$-for-$1$ by $d_k$ without advancing $r_t$. Since Right never moves $r_t$ during Active play (in Lemma 5, Right keeps $r_0$ untouched until entering Shield-Protected), we have $t = 0$ on entry to the Shield-Protected regime, giving Right $m + 2 > m + 1$ moves along $r_0 \to \cdots \to r_{m+2}$. Therefore Left always runs out of moves before Right, so Right wins ($W_R$). $\square$

*(Remark: Even if in DAG mode Left spent $z_k \to o_k$ once and $o_k \to q_k$ once in cell $k$, $o_k \to q_k$ is met by $d_k \to q_k$ without advancing $r_t$, so total $r_t$-advances are still at most $m + 1 < m + 2$!)*

> **Post-Life Control-Win Lemma.** Fix a *free* cell $j \in \{1, \dots, m\}$. Suppose $S$ satisfies $S \cap V_{\mathrm{life}} = \emptyset$, $S \cap V_{\mathrm{ctrl}} = \{v\}$, $j \notin K(S)$, $p_j, q_j \notin S$, $|S \cap \{z_j, o_j\}| = 1$, and every $k \in K(S)$ satisfies $p_k, q_k \notin S$ and $|S \cap \{z_k, o_k\}| = 1$ (in **both** cyclic and DAG modes). Suppose further that $(q, b) \in W_t(\mathcal{M})$ for some $t \ge 0$, where $b \in \{0, 1\}^m$ agrees with $S$ on every $k \in K(S) \cup \{j\}$ (except possibly cell $i$ in Stage 3 pre-flip below), and one of the following holds:
> - *(Stage 3, Left to move)* $v = q \in V_{\mathrm{ctrl}}^L$;
> - *(Stage 2, Right to move)* $v = q \in V_{\mathrm{ctrl}}^L$, where if $\delta(q)$ is `FLIP01(i, q_n)` (resp. `FLIP10(i, q_n)`) then $b$ already reflects the post-flip value $b_i = 1$ (resp. $0$) and $(q_n, b) \in W_{t-1}(\mathcal{M})$ (so if $i \in K(S) \cup \{j\}$, $S$ holds $o_i$ resp. $z_i$);
> - *(Stage 1, Left to move)* $v = d_q \in V_{\mathrm{ctrl}}^L$ for `FLIP01(i, q_n)` (resp. `FLIP10(i, q_n)`), with post-flip $b$ and $(q_n, b) \in W_{t-1}(\mathcal{M})$;
> - *(Stage 0, Right to move)* $v \in V_{\mathrm{ctrl}}^R$ is an auxiliary of $q$, such that every $V_{\mathrm{ctrl}}$-successor $q'$ of $v$ in $E_R$ satisfies $(q', b) \in W_{t-1}(\mathcal{M})$ (with post-flip $b$ for $f'_q$), and if $v$ has a non-$V_{\mathrm{ctrl}}$ $E_R$-arc $(v, u)$ ($u \in \{z_i, o_i\}$) and $i \in K(S) \cup \{j\}$, then the partner vertex in $\{z_i, o_i\} \setminus \{u\}$ lies in $S$.
>
> Then Left has a forced winning strategy from $S$ (at the indicated player's turn), in both cyclic and DAG modes.

*Proof.* By lexicographic induction on $(t, \mathrm{stage}, |K(S)|)$ (where $\mathrm{stage} \in \{0, 1, 2, 3\}$ as above). Note that in DAG mode $r_{m+2}$ is empty whenever $S \cap V_{\mathrm{life}} = \emptyset$. Also note a reusable **pass-turn move** for Left: whenever $S'$ satisfies $S' \cap V_{\mathrm{ctrl}} = S' \cap V_{\mathrm{life}} = \emptyset$, $j \notin K(S')$, $S' \cap \{z_j, o_j\} \neq \emptyset$, and every $k \in K(S')$ satisfies $p_k, q_k \notin S'$ and $S' \cap \{z_k, o_k\} \neq \emptyset$, Left plays $o_j \xrightarrow{E_L} q_j$ (if $o_j \in S'$) or $z_j \xrightarrow{E_L} p_j$ (otherwise, so $z_j \in S'$); whether this lands on an empty vertex or annihilates a token on $p_j/q_j$, since $j \notin K(S')$ and all other cells are untouched, it leaves **Right to move** satisfying **Shield-Pairing Lemma (1)**, so Left wins!

Whenever Right plays $d_k \to p_k$ or $d_k \to q_k$ for any $k \in K(S)$ (note $k \neq j$), Left immediately replies $o_k \to q_k$ (if $o_k \in S$) or $z_k \to p_k$ (if $z_k \in S$): this removes $k$ from $K$ (strictly decreasing $|K(S)|$ by $1$), empties $S \cap \{z_k, o_k\}$ (leaving cell $j$ untouched!), keeps $v$ occupied, and preserves all conditions for $(t, \mathrm{stage}, |K(S)| - 1)$. We check the remaining moves by stage:
- **Stage 0 ($v \in V_{\mathrm{ctrl}}^R$, Right to move):** Besides $d_k$-moves (above), Right moves either $v \to q'$ (entering Stage 3 at $(q', b) \in W_{t-1}(\mathcal{M})$, dropping $t$ by $1$), or $v \to u \in \{z_i, o_i\}$ (leaving $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$ and Left to move; if $i \in K(S) \cup \{j\}$, then $\{z_i, o_i\} \setminus \{u\} \subseteq S$ ensures $S' \cap \{z_i, o_i\} \neq \emptyset$, and $p_j, q_j$ are still empty since $v \to u$ does not touch $p_j, q_j$, so Left applies the **pass-turn move** on cell $j$ and wins by **Shield-Pairing Lemma (1)**!).
- **Stage 1 ($v = d_q$, Left to move):** Left plays $d_q \to f'_q$, entering Stage 0 with the same $t, |K|$ and $\mathrm{stage} = 0 < 1$.
- **Stage 2 ($v = q$, Right to move):** Besides $d_k$-moves (above), Right moves either:
  - $q \to \texttt{dead}$ ($V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, cell $j$ untouched, Left to move $\implies$ **pass-turn move** on cell $j$ + **Shield-Pairing Lemma (1)**);
  - $q \to p_r$ or $q \to q_r$ ($V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, Left to move): if it annihilates an occupied vertex (necessarily $r \notin K(S)$, so $r \neq j$), or lands on an empty vertex with $r \notin K(S)$ (including $r = j$, where the pass-turn move either lands on the other empty vertex or annihilates the token just placed!), Left applies the **pass-turn move** on cell $j$ + **Shield-Pairing Lemma (1)**; if it lands on an empty vertex with $r \in K(S)$, Left wins directly by **Shield-Pairing Lemma (2)**;
  - $q \to d_q$ (only for `FLIP01`/`FLIP10`), entering Stage 1 with the same $t, |K|$ and $\mathrm{stage} = 1 < 2$.
- **Stage 3 ($v = q$, Left to move):**
  - If $t = 0$ ($\delta(q) = \texttt{ACCEPT}$): in **DAG mode**, Left plays $q \to r_{m+2}$ (empty sink, out-degree $0$ in $E_R$), leaving Right to move and winning directly by **Shield-Pairing Lemma (1)**. In **cyclic mode**, Left flips the free cell $j$ ($z_j \leftrightarrow o_j$), reaching Stage 2 with $q = \texttt{ACCEPT}$ (no $q \to d_q$ arc), where every Right move either exits $V_{\mathrm{ctrl}}$ (winning as in Stage 2) or plays $d_k$ (answered by Left to drop $|K|$ by $1$, keeping $j$ free with $p_j, q_j \notin S$ and $|S \cap \{z_j, o_j\}| = 1$, staying in Stage 2 at $t = 0$); since $|K|$ is finite, Left wins.
  - If $t \ge 1$ and $\delta(q)$ is `EXISTS`, `FORALL`, or `BRANCH`: Left moves $q$ to the winning auxiliary ($\texttt{ex0}_q/\texttt{ex1}_q$, $\texttt{fa}_q$, or $\texttt{c0}_q/\texttt{c1}_q$ matching $b_i$), entering Stage 0 with $\mathrm{stage} = 0 < 3$ (for `BRANCH` with $i \in K(S) \cup \{j\}$, $S$ agrees with $b_i$, so the partner $\{z_i, o_i\} \setminus \{u\}$ lies in $S$).
  - If $t \ge 1$ and $\delta(q)$ is `FLIP01(i, q_n)` (symmetrically `FLIP10`): if $i \in K(S) \cup \{j\}$ and $z_i \in S$, Left plays $z_i \to o_i$, entering Stage 2 with post-flip $b'$ (agreeing with $S$ on $K(S) \cup \{j\}$, preserving $p_j, q_j \notin S$ and $|S \cap \{z_j, o_j\}| = 1$) and $\mathrm{stage} = 2 < 3$; otherwise ($i \notin K(S) \cup \{j\}$, or already $o_i \in S$), Left plays $q \to f'_q$, entering Stage 0 with post-flip $b'$ and $\mathrm{stage} = 0 < 3$. $\square$

> **Lemma 4 (Completeness: $\mathcal{M}$ accepts $\implies$ $W_L$).** For every $t \ge 0$, every $(q, b) \in W_t(\mathcal{M})$, and every Active $S \sim (q, b)$, Left has a forced win from $(S, L)$ (in both cyclic and DAG modes).

*Proof.* First note a helper observation for any Active state $S$ with $S \cap V_{\mathrm{ctrl}} = \{v\}$ ($v \in V_{\mathrm{ctrl}}^R$ an auxiliary of $q$, with $S \cap V_{\mathrm{life}} = \{\ell\}$ and Right to move) satisfying the Stage-0 hypothesis on $V_{\mathrm{ctrl}}$-successors and non-$V_{\mathrm{ctrl}}$ target $\{z_i, o_i\}$: Right's non-$V_{\mathrm{ctrl}}$ moves from $(S, R)$ are only $\ell \to \ell'$ (to which Left replies $v \to \ell'$, annihilating both and winning by **Shield-Pairing Lemma (1)**) and $d_k \to p_k/q_k$ (to which Left replies $p_k \to \ell$ or $q_k \to \ell$, annihilating both and leaving $V_{\mathrm{life}} = \emptyset$ with free cell $k$ satisfying $k \notin K$, $p_k, q_k \notin S_3$, $|S_3 \cap \{z_k, o_k\}| = 1$, and $b$ agreeing with $S_3$ on all of $K \cup \{k\} = \{1, \dots, m\}$, winning by **Post-Life Control-Win Lemma** at Stage 0!).

We now induct on $t \ge 0$.
- **Base $t = 0$ ($\delta(q) = \texttt{ACCEPT}$):** Left plays $q \xrightarrow{E_L} \ell$ (the unique token in $V_{\mathrm{life}}$), annihilating both. Then $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, all $p_k, q_k$ are empty, and every $k \in K(S)$ satisfies $|S \cap \{z_k, o_k\}| = 1$. Left wins by **Shield-Pairing Lemma (1)**.
- **Step $t \to t + 1$:** Let $(q, b) \in W_{t+1} \setminus W_t$ and $S \sim (q, b)$.
  1. **`EXISTS(q_a, q_b)`:** WLOG $(q_a, b) \in W_t$. Left plays $q \to \texttt{ex0}_q$; by the helper observation above, the only move of Right not immediately losing by Shield-Pairing / Post-Life Control-Win is $\texttt{ex0}_q \to q_a$, reaching $S' \sim (q_a, b)$ (Left wins by IH).
  2. **`FORALL(q_a, q_b)`:** Both $(q_a, b), (q_b, b) \in W_t$. Left plays $q \to \texttt{fa}_q$; by the helper observation, Right must play $\texttt{fa}_q \to q_a$ or $q_b$ (Left wins by IH).
  3. **`BRANCH(i, q_a, q_b)`:** If $b_i = 0$ ($z_i \in S, o_i \notin S$), Left plays $q \to \texttt{c0}_q$. By the helper observation, Right's only remaining moves are $\texttt{c0}_q \to q_a$ (Left wins by IH) or $\texttt{c0}_q \to o_i$ (landing on empty $o_i$, leaving $\{z_i, o_i, d_i\} \subseteq S_2$, $V_{\mathrm{ctrl}} = \emptyset$, $|S_2 \cap V_{\mathrm{life}}| = 1$, $p_k, q_k \notin S_2$, $|S_2 \cap \{z_k, o_k\}| = 1$ for all $k \neq i$, Left to move $\implies$ Left wins by **Lemma 3(1)**!). Case $b_i = 1$ is symmetric with $\texttt{c1}_q$ and $z_i$.
  4. **`FLIP01(i, q_n)`:** By precondition-validity, $b_i = 0$ ($z_i \in S, o_i \notin S$) and $(q_n, b') \in W_t$ where $b' = b^{(i \mapsto 1)}$. Left plays $z_i \xrightarrow{E_L} o_i$, leaving $S_1$ Active with $q \in S_1$, $b(S_1) = b'$ ($o_i \in S_1, z_i \notin S_1$), all $p_j, q_j$ empty, all $d_1, \dots, d_m$ present, and Right to move. Right has exactly $4m + 2$ legal moves from $S_1$:
     - $\ell \to \ell'$ ($1$ move, in DAG mode only if $t < m + 2$): Left plays $q \xrightarrow{E_L} f'_q$, reaching Active $S_3$ with $f'_q \in S_3$, $b(S_3) = b'$, Right to move.
     - $q \to d_q$ ($1$ move): Left plays $d_q \xrightarrow{E_L} f'_q$, reaching Active $S_3$ with $f'_q \in S_3$, $b(S_3) = b'$, Right to move.
     - $q \to p_j$ or $q \to q_j$ ($2m$ attack-punisher moves): Left immediately plays $p_j \xrightarrow{E_L} \ell$ (or $q_j \xrightarrow{E_L} \ell$), annihilating both tokens; now $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, all $p_k, q_k$ are empty, and every $k \in K(S_3)$ satisfies $|S_3 \cap \{z_k, o_k\}| = 1$, so Left wins by **Shield-Pairing Lemma (1)**.
     - $d_j \to p_j$ or $d_j \to q_j$ ($2m$ shield moves): Left immediately plays $p_j \xrightarrow{E_L} \ell$ (or $q_j \xrightarrow{E_L} \ell$), annihilating both tokens; now $V_{\mathrm{life}} = \emptyset$, $S_3 \cap V_{\mathrm{ctrl}} = \{q\}$, all $p_k, q_k$ are empty, $j \notin K(S_3)$ is free ($|S_3 \cap \{z_j, o_j\}| = 1$), and $S_3$ agrees with post-flip $b'$ on all of $K(S_3) \cup \{j\} = \{1, \dots, m\}$ (in particular $o_i \in S_3$), so Left wins by **Post-Life Control-Win Lemma** at Stage 2!
     In the first two cases, at Active $S_3$ ($f'_q \in V_{\mathrm{ctrl}}^R$, $o_i \in S_3, z_i \notin S_3$, Right to move), by the helper observation above, Right's only remaining moves are $f'_q \to q_n$ (reaching $S_4 \sim (q_n, b')$, Left wins by IH) or $f'_q \to z_i$ (landing on empty $z_i$, yielding $\{z_i, o_i, d_i\} \subseteq S_4$ with $V_{\mathrm{ctrl}} = \emptyset$, $|S_4 \cap \{z_k, o_k\}| = 1$ for all $k \neq i$, and Left to move $\implies$ Left wins by **Lemma 3(1)**!).
  5. **`FLIP10(i, q_n)` *(cyclic only)*:** Completely symmetric ($z_i \leftrightarrow o_i$, $0 \leftrightarrow 1$). $\square$

> **Lemma 5 (Soundness: $\mathcal{M}$ does not accept $\implies$ $D$ cyclic / $W_R$ DAG).** Let $\overline{W} := \mathrm{PV}(\mathcal{M}) \setminus W(\mathcal{M})$. From any Active $S \sim (q, b)$ with $(q, b) \in \overline{W}$ and $S \cap V_{\mathrm{life}} = \{r_0\}$ (in DAG mode), Left to move, Right guarantees:
> - **Cyclic mode:** exact outcome $D$ (Right never loses by Lemma 3(2), and Left also always has a legal flip in some surviving cell since $m \ge 2$).
> - **DAG mode:** forced Right win $W_R$.

*Proof.* Right maintains the invariant at the start of Left's turn: either the game has exited into the Shield-Protected regime of Lemma 3(2) (with $r_0$ untouched in DAG mode!), or it is Active at some $S \sim (q, b)$ with $(q, b) \in \overline{W}$ (and $r_0 \in S$ in DAG mode).

Suppose Left is to move at Active $S \sim (q, b)$ with $(q, b) \in \overline{W}$ (hence $\delta(q) \neq \texttt{ACCEPT}$). Check every legal move of Left:
- **Any attack $z_j \xrightarrow{E_L} p_j$ or $o_j \xrightarrow{E_L} q_j$** (possible from any $q \in V_{\mathrm{ctrl}}^L$, including $d_q$ in `FLIP`!): Right immediately plays the attack-punisher arc $q \xrightarrow{E_R} p_j$ (or $q \xrightarrow{E_R} q_j$) — or $d_q \xrightarrow{E_R} p_j/q_j$ — annihilating both tokens! This yields $V_{\mathrm{ctrl}} = \emptyset$, cell $j$ empty, all other cells with $1$ token in $\{z_k, o_k\}$, all shields $d_1, \dots, d_m$ intact, $p_k, q_k$ all empty, and $r_0$ untouched in DAG mode. By **Lemma 3(2)**, Right survives forever (cyclic: $D$, since $m \ge 2$ leaves $m - 1 \ge 1$ intact cell for Left) or wins (DAG: $W_R$)!
- **Any flip $z_j \leftrightarrow o_j$ or dummy move $l_0 \to l_1$** (when not the authorized flip of `FLIP01`/`FLIP10`):
  - For `REJECT`, `EXISTS`, `FORALL`, `BRANCH`: Right immediately plays $q \xrightarrow{E_R} \texttt{dead}$, entering Shield-Protected (with all $m$ cells intact, $r_0$ untouched) $\implies$ Lemma 3(2)!
  - For `FLIP01(i, q_n)` ($b_i = 0$, $z_i \in S, o_i \notin S$): if Left plays $q \to f'_q$ directly, Right plays $f'_q \xrightarrow{E_R} z_i$ (annihilating $f'_q$ and $z_i$, entering Shield-Protected with cell $i$ empty, $r_0$ untouched $\implies$ Lemma 3(2)). If Left plays $l_0 \to l_1$ or a wrong flip $j \neq i$, Right plays $q \xrightarrow{E_R} d_q$; on Left's next turn from $d_q \in V_{\mathrm{ctrl}}^L$ (where $z_i \in S_2$ still holds!), any attack is killed by $d_q \xrightarrow{E_R} p_k/q_k$, any flip/$l$-move (even $z_i \to o_i$!) is met by $d_q \xrightarrow{E_R} \texttt{dead}$, and $d_q \to f'_q$ is met by $f'_q \xrightarrow{E_R} z_i$ (annihilating both, entering Shield-Protected with $r_0$ untouched $\implies$ Lemma 3(2)).
  - For `FLIP10(i, q_n)` *(cyclic only)*: symmetric ($z_i \leftrightarrow o_i$).
- **Authorized control / flip moves:**
  - `EXISTS(q_a, q_b)`: both $(q_a, b), (q_b, b) \in \overline{W}$; Left's $q \to \texttt{ex0}_q/\texttt{ex1}_q$ is met by $\texttt{ex0}_q \to q_a$ / $\texttt{ex1}_q \to q_b$.
  - `FORALL(q_a, q_b)`: some $q^* \in \{q_a, q_b\}$ satisfies $(q^*, b) \in \overline{W}$; Left's $q \to \texttt{fa}_q$ is met by $\texttt{fa}_q \to q^*$.
  - `BRANCH(i, q_a, q_b)`: Left's $q \to \texttt{c0}_q$ is met by $\texttt{c0}_q \to o_i$ (annihilating both, Shield-Protected with $r_0$ untouched!) if $b_i = 1$, or by $\texttt{c0}_q \to q_a$ (since $(q_a, b) \in \overline{W}$) if $b_i = 0$; symmetric for $\texttt{c1}_q$.
  - `FLIP01(i, q_n)`: Left's $z_i \to o_i$ (giving $b' = b^{(i \mapsto 1)}$ with $(q_n, b') \in \overline{W}$) is met by $q \to d_q$. At $d_q$, any attack is killed by $d_q \to p_k/q_k$, any flip/$l$-move is met by $d_q \to \texttt{dead}$, and $d_q \to f'_q$ is met by $f'_q \to q_n$, reaching $S' \sim (q_n, b')$ inside $\overline{W}$ (with $r_0$ untouched in DAG mode!).
  - `FLIP10(i, q_n)` *(cyclic only)*: symmetric.

This completes the proof! (In cyclic mode, Left also never loses from any Active state with $m \ge 2$ simply by flipping cells, so optimal play from $(S_0, L)$ is $D$.) $\square$

### 4.5 All Five Formulations (Theorem 1) and Both Formulations (Theorem 2)

- **Theorem 1 (Cyclic `ST=COLLIDE`):** By §2, all five problems lie in $\mathsf{EXPTIME}$. For any $\mathcal{L} \in \mathsf{EXPTIME}$, let $\mathcal{M}_w$ be given by Lemma 1(1).
  - *`W_L` and `D`:* By Lemmas 2, 4, and 5, $G_{\mathrm{sh}}(\mathcal{M}_w)$ has outcome $W_L$ if $w \in \mathcal{L}$ and outcome $D$ if $w \notin \mathcal{L}$. Thus `W_L` is $\mathsf{EXPTIME}$-hard, and (since $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$) `D` is $\mathsf{EXPTIME}$-hard.
  - *`W_R` and `W_L U D`:* Construct $G'_{\mathrm{sh}}(\mathcal{M}_w)$ by swapping $E_L \leftrightarrow E_R$ in $G_{\mathrm{sh}}(\mathcal{M}_w)$, adding one fresh vertex `init_L`, adding arcs $(\texttt{init\_L}, q_0) \in E'_L$ and $(\texttt{init\_L}, \ell) \in E'_R$ for $\ell \in V_{\mathrm{life}}$, and replacing $q_0$ by `init_L` in $S_0$. Clearly $E'_L \cap E'_R = \emptyset$. Since $p_j, q_j$ are empty and $z_j, o_j$ have out-degree $0$ in $E'_L$ ($= E_R$), Left has only three kinds of legal moves from $(S'_0, L)$:
    1. `init_L -> q_0`: reaches $(S_0, R)$ in the color-swapped graph, yielding $W_R$ if $w \in \mathcal{L}$ and $D$ if $w \notin \mathcal{L}$ by Lemmas 4 and 5 (with Left and Right swapped);
    2. `life_1 -> life_2`: Right replies `init_L -> life_2` (annihilating both); now $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, all $p_k, q_k$ are empty, and every $k \in K(S')$ satisfies $|S' \cap \{z_k, o_k\}| = 1$. By **Shield-Pairing Lemma (1)** (with Left and Right swapped), Right wins ($W_R$).
    3. `d_j -> p_j` or `d_j -> q_j`: Right replies `init_L -> life_1` (annihilating both); now $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, $j \notin K(S')$ (so the token on $p_j$ or $q_j$ has out-degree $0$ in $E'_L = E_R$), and every $k \in K(S') = \{1, \dots, m\} \setminus \{j\}$ satisfies $p_k, q_k \notin S'$ and $|S' \cap \{z_k, o_k\}| = 1$. By **Shield-Pairing Lemma (1)** (with Left and Right swapped), Right wins ($W_R$).
    Hence $G'_{\mathrm{sh}}(\mathcal{M}_w)$ has outcome $W_R$ if $w \in \mathcal{L}$ and outcome $D$ if $w \notin \mathcal{L}$, proving $\mathsf{EXPTIME}$-completeness of both `W_R` and (via $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$) `W_L U D`.
  - *3-way classification:* Immediate from `W_L` and §2. $\blacksquare$
- **Theorem 2 (DAG `ST=COLLIDE`):** By §2, both `W_L` and `W_R` lie in $\mathsf{PSPACE}$. Composing Lemma 1(2) with DAG-mode $G_{\mathrm{sh}}$ yields $W_L$ iff $\Phi$ is true and $W_R$ iff $\Phi$ is false (Lemmas 2, 4, 5). Thus `W_L` is $\mathsf{PSPACE}$-complete, and since $\mathsf{PSPACE} = \mathsf{coPSPACE}$, `W_R` is also $\mathsf{PSPACE}$-complete. $\blacksquare$

---

## 5. Proof of Theorem 3 (`ST=BLK`, 2 Token Types)

Under `ST=BLK` (same-type collisions forbidden; opposite-type collisions annihilate both), take the `Edge Blocking`-style graph $G_{\mathrm{blk}}(\mathcal{M}) = (V, E_L \sqcup E_R)$ obtained from $G_{\mathrm{sh}}(\mathcal{M})$ by deleting all $p_i, q_i, d_i$ and all attack-punisher arcs, redirecting `BRANCH`'s arcs to $(\texttt{c0}_q, z_i)$ and $(\texttt{c1}_q, o_i)$, and redirecting `FLIP01`'s (resp. `FLIP10`'s) arc to $(f'_q, o_i)$ (resp. $(f'_q, z_i)$). Place **Type 1** on $\{q_0\} \cup \{z_i : b^{(0)}_i = 0\} \cup \{o_i : b^{(0)}_i = 1\}$ (plus $l_0$ in DAG mode), and **Type 2** on $\{\ell_{\mathrm{init}}\}$.

Check every interaction:
- `ctrl` (Type 1) onto occupied $z_i/o_i$ (Type 1) is **blocked** under `ST=BLK`, so in Completeness Right must follow $q_a/q_b/q_n$.
- `ctrl` (Type 1) onto empty $z_i/o_i$ enters Absorbed-Control (both $z_i, o_i$ hold Type 1, so $z_i \leftrightarrow o_i$ is blocked too; in cyclic mode Right oscillates `life` forever and Left flips any other cell $j \neq i$ forever $\implies D$; in DAG mode Left has $\le m$ moves left vs. Right's $m + 2$ on $r_0 \to \cdots \to r_{m+2} \implies W_R$).
- `ctrl` (Type 1) onto $\ell$ (Type 2) in `ACCEPT` or Forced Right-Exit **annihilates both**, leaving $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$; Right has zero legal moves and loses immediately ($W_L$).
- `ctrl` (Type 1) onto `dead` enters Dead-Control (cyclic: $D$; DAG: Right has $m + 2$ moves vs. Left's $\le m + 1 \implies W_R$).
- All structural checks ($E_L \cap E_R = \emptyset$, simple, loopless, $\Delta^+ \le 4$ on cyclic graphs, strict DAG in DAG mode) hold verbatim, and `swap_for_p` (putting only `(init_L, q_0)` in $E'_L$ and `(init_L, V_life)` in $E'_R$) gives $W_R$ and $W_L \cup D$ in cyclic mode (while $\mathsf{PSPACE} = \mathsf{coPSPACE}$ gives $W_R$ in DAG mode). $\blacksquare$

---

## 6. Exact Computational Verification

The standalone zero-float, zero-division, AST-clean script [`verify.py`](verify.py) implements exact retrograde solvers (both reachable-graph and full state-space), the single-tape ATM-to-`WF-ABRM` compiler, the `TQBF`-to-DAG-`WF-ABRM` compiler, and both `G_sh` (`ST=COLLIDE`, 1-type and 2-type) and `G_blk` (`ST=BLK`, 2-type) reductions. Running `.venv/bin/python -B -W error -u targets/fy79-contrajunctive-complexity/verify.py` exits `0` in `29s` with:

```
Suite 1 PASS: 12 handcrafted (+2type_collide +swap_for_p), shield lemma OK, full-space vs reach OK (87040 states)
Suite 2 PASS: 100/100 random cyclic WF-ABRMs (counts={'W_L': 28, 'D': 72}, total_states=581496)
Suite 3 PASS: 9/9 Gamma=3 ATM->ABRM + 4/4 E2E ATM->ABRM->Contrajunctive (158160 states)
Suite 4 PASS: 25/25 BLK DAG QBFs (24701 st) + 10/10 Shield DAG QBFs + 4/4 handcrafted DAGs (2290122 st; W_L=8, W_R=17)
Suite 5 PASS: 60/60 random cyclic 2-type ST=BLK WF-ABRMs (counts={'W_L': 20, 'D': 40}, total_states=3816)
PASS
```
