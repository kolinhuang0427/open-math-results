# Proof: Dynamic Reachability with Only Creation Rules Is Decidable

We resolve the second question of Section 5 (`Perspectives`), item 1, of Grüner, Radmacher, and Thomas, *Connectivity Games over Dynamic Networks* (*GandALF 2011*, *EPTCS* 54:131–145, printed p. 143, `doi:10.4204/EPTCS.54.10`, `arXiv:1106.1236v1`, `dynnets-gandalf2011-final.tex:706–711`).

## Theorem

**Theorem.** *The dynamic reachability problem for creation-only dynamic network games $\mathcal{G} = (G_0, R)$ — in which $R$ contains only strong creation rules of arity $k \ge 1$ and weak creation rules of arity $k \ge 0$ (no movement or relabeling rules) — is **decidable**.*

*(Scope note: The rule syntax $\langle a_1, \dots, a_k \xrightarrow{[\text{s-}]\mathrm{create}(c)} a'_1, \dots, a'_k \rangle$ (`dynnets-gandalf2011-final.tex:328–335`) does not state whether $k = 0$ is permitted; all examples and figures in the paper connect the created node to a nonempty set of strong nodes ($k \ge 1$). Arity-$0$ weak creation rules are handled explicitly below; arity-$0$ strong creation rules are not covered by this proof. Tight complexity bounds and the first question of Perspectives #1 — safety without relabeling — are also outside scope.)*

---

## Proof

Let $G_0 = (V_0, E_0, A_0, S_0, (P_a)_{a \in \Sigma})$ be the initial (disconnected) network, and write $W_0 := A_0 \setminus S_0$ for the set of initial active weak nodes. Deactivated vertices $V_0 \setminus A_0$ can never be reactivated (there are no movement rules) and have no effect on applicability or connectivity, so we ignore them throughout.

### Step 1: Preprocessing and Weak-Node-Only Obstructions (Lemma 1)

**Lemma 1.**
1. *Deleting every arity-$0$ weak creation rule $\langle \xrightarrow{\mathrm{create}(c)} \rangle$ from $R$ does not change the winner of $\mathcal{G}$.*
2. *If $S_0 = \emptyset$, or if $G_0[A_0]$ contains a connected component $K$ with $K \cap S_0 = \emptyset$, then Destructor wins $\mathcal{G}$.*

*Proof.*
(1) An arity-$0$ weak creation rule creates a new active weak node $w$ with no incident edges. No creation rule can ever add an edge incident to a weak node (all creation rules connect only to nodes in $S$), and the graph is disconnected before the move (hence contains at least one vertex other than $w$, so $w$ is isolated). If Constructor ever applies such a rule, Destructor skips on the next turn and skips forever thereafter, keeping $w$ as a permanent isolated component; thus Constructor loses. Hence Constructor never benefits from applying an arity-$0$ weak creation rule (and Destructor's legal moves are unaffected).

(2) If $S_0 = \emptyset$, no remaining rule (all have arity $k \ge 1$ and choose nodes from $S$) is ever applicable, so Constructor can only skip and Destructor wins by skipping forever. If $S_0 \neq \emptyset$ and $K \subseteq W_0$ is a nonempty connected component of $G_0[A_0]$ containing no strong node, Destructor simply never deletes any vertex of $K$ (e.g., skips forever). Since creation rules never add edges incident to vertices outside $S$, no edge ever links $K$ to $S_0$, so $G[A]$ remains disconnected forever. $\square$

Henceforth assume all rules in $R$ have arity $k \ge 1$, $S_0 \neq \emptyset$, and every connected component of $G_0[A_0]$ meets $S_0$. (If $G_0[A_0]$ is already connected, Constructor wins immediately at turn $0$.)

### Step 2: Bounding Active Weak Nodes (Lemma 2)

For any reachable network $G = (V, E, A, S, (P_a))$, partition the active weak nodes $W(G) := A \setminus S$ into:
- *original* weak nodes $W_{\mathrm{orig}}(G) := W_0 \cap A$, and
- *newly created* weak nodes $W_{\mathrm{new}}(G) := (A \setminus S) \setminus W_0$ (created by weak creation rules).

Define the **weak-bounded game** $\mathcal{G}_{\mathrm{bnd}}$ identically to $\mathcal{G}$, except that Destructor may **skip** only when $|W(G)| \le |W_0|$ (equivalently, whenever Constructor's weak creation rule raises $|W(G)|$ from $|W_0|$ to $|W_0| + 1$ without making $G[A]$ connected, Destructor must delete some active weak node in $W(G)$). Note that in $\mathcal{G}_{\mathrm{bnd}}$, $|W(G)| \le |W_0|$ holds at the start of every Constructor turn, and $|W(G)| \le |W_0| + 1$ holds at the start of every Destructor turn.

**Lemma 2.** *Constructor wins $\mathcal{G}$ if and only if Constructor wins $\mathcal{G}_{\mathrm{bnd}}$.*

*Proof.* Since both games are positional/determined reachability games, it suffices to show that Destructor wins $\mathcal{G}$ iff Destructor wins $\mathcal{G}_{\mathrm{bnd}}$.

($\Leftarrow$) Any strategy for Destructor in $\mathcal{G}_{\mathrm{bnd}}$ is already a valid strategy in $\mathcal{G}$ (it only restricts Destructor's legal skips), and every play consistent with it in $\mathcal{G}$ is a play in $\mathcal{G}_{\mathrm{bnd}}$, hence stays disconnected.

($\Rightarrow$) Suppose $\sigma$ is a winning strategy for Destructor in $\mathcal{G}$. We define a winning strategy for Destructor in $\mathcal{G}_{\mathrm{bnd}}$ by simulating a parallel play $G_{\mathrm{sim}}$ in $\mathcal{G}$ following $\sigma$, maintaining the following invariant at the start of every Constructor turn:
- There exists a subset $X \subseteq W_{\mathrm{new}}(G_{\mathrm{sim}})$ such that $G_{\mathrm{real}}$ is obtained from $G_{\mathrm{sim}}$ by deactivating precisely the vertices in $X$ (so $S(G_{\mathrm{real}}) = S(G_{\mathrm{sim}})$, identical labels and edges on $S$, identical $W_{\mathrm{orig}}$, and $W(G_{\mathrm{real}}) = W(G_{\mathrm{sim}}) \setminus X$), and
- $|W(G_{\mathrm{real}})| \le |W_0|$.

*Base step (Turn 1, Destructor):* Initially $G_{\mathrm{real}} = G_{\mathrm{sim}} = G_0$ and $X = \emptyset$ (so $|W(G_0)| = |W_0| \le |W_0|$, hence skipping is legal). Play $\sigma(G_0)$ in both games; the invariant holds after Turn 1.

*Inductive step:* From a Constructor turn satisfying the invariant, Constructor plays some move $r$ (skip or a creation rule $\rho$ on a tuple $U \subseteq S(G_{\mathrm{real}})$). Because $S(G_{\mathrm{real}}) = S(G_{\mathrm{sim}})$ with identical labels, $r$ is legally applicable to $G_{\mathrm{sim}}$ (using a fresh vertex $w$ if $r$ creates one). Let $G'_{\mathrm{real}}, G'_{\mathrm{sim}}$ be the resulting networks.
- Still $G'_{\mathrm{real}} = G'_{\mathrm{sim}} - X$ with $X \subseteq W_{\mathrm{new}}(G'_{\mathrm{sim}})$. Because $\sigma$ wins from $G_{\mathrm{sim}}$, $G'_{\mathrm{sim}}[A'_{\mathrm{sim}}]$ is disconnected. Could $G'_{\mathrm{real}}[A'_{\mathrm{real}}]$ be connected? No: every vertex $x \in X \subseteq W_{\mathrm{new}}(G'_{\mathrm{sim}})$ was created by a creation rule of arity $k \ge 1$ and is therefore adjacent to at least one strong node in $S(G'_{\mathrm{sim}}) = S(G'_{\mathrm{real}}) \subseteq A'_{\mathrm{real}}$; adding such vertices back to a connected graph would yield a connected graph $G'_{\mathrm{sim}}[A'_{\mathrm{sim}}]$, contradiction! Thus Constructor does **not** win on $G'_{\mathrm{real}}$.
- Now let $d := \sigma(G'_{\mathrm{sim}})$ be Destructor's response in $\mathcal{G}$, producing $G''_{\mathrm{sim}}$.
  - **Case 1:** $d$ deletes some $u \in W(G'_{\mathrm{real}})$ (possibly the newly created weak node $w$ itself). Destructor deletes the same $u$ in $G'_{\mathrm{real}}$. Then $X$ is unchanged, $G''_{\mathrm{real}} = G''_{\mathrm{sim}} - X$, and $|W(G''_{\mathrm{real}})| = |W(G'_{\mathrm{real}})| - 1 \le (|W(G_{\mathrm{real}})| + 1) - 1 = |W(G_{\mathrm{real}})| \le |W_0|$.
  - **Case 2:** $d$ either skips (set $X' := X$) or deletes some $x \in X$ (set $X' := X \setminus \{x\}$).
    - *Subcase 2a:* $r$ was `skip` or `s-create`. Then $|W(G'_{\mathrm{real}})| = |W(G_{\mathrm{real}})| \le |W_0|$, so Destructor **skips** in $G'_{\mathrm{real}}$, yielding $G''_{\mathrm{real}} = G''_{\mathrm{sim}} - X'$ with $X' \subseteq W_{\mathrm{new}}(G''_{\mathrm{sim}})$ and $|W(G''_{\mathrm{real}})| \le |W_0|$.
    - *Subcase 2b:* $r$ was `w-create`, creating a fresh weak node $w \notin X$. Then Destructor **deletes $w$** in $G'_{\mathrm{real}}$ (always legal!). Setting $X'' := X' \cup \{w\} \subseteq W_{\mathrm{new}}(G''_{\mathrm{sim}})$, we have $G''_{\mathrm{real}} = G''_{\mathrm{sim}} - X''$ and $|W(G''_{\mathrm{real}})| = |W(G'_{\mathrm{real}})| - 1 = |W(G_{\mathrm{real}})| \le |W_0|$.

In every case the invariant is preserved and no connected network is ever reached, so Destructor wins $\mathcal{G}_{\mathrm{bnd}}$. $\square$

### Step 3: Exact Finite-Control Monotonic Abstraction $\mathcal{G}_{\mathrm{abs}}$ (Lemma 3)

Let $C_1, \dots, C_{m_0}$ ($m_0 \ge 1$) be the connected components of $G_0[S_0]$, and let $\mathrm{comp}_0 : S_0 \to \{1, \dots, m_0\}$ send each initial strong node to its component index. Because every strong creation rule has arity $k \ge 1$, every strong node ever created is connected by a path in $G[S]$ to at least one node in $S_0$. Thus the connected components of $G[S]$ are in bijection with a partition $\pi$ of $\{1, \dots, m_0\}$ into nonempty blocks, where each block $B \in \pi$ is indexed by its minimum element $\mathrm{rep}(B) := \min(B)$. Write $\mathrm{reps}(\pi) := \{ \min(B) : B \in \pi \}$.

Define the finite set $Q$ of **control states** $q = (\mathrm{turn}, \pi, W_{\mathrm{orig}}, W_{\mathrm{new}})$ where:
- $\mathrm{turn} \in \{\mathrm{C}, \mathrm{D}\}$,
- $\pi$ is a partition of $\{1, \dots, m_0\}$ into nonempty blocks,
- $W_{\mathrm{orig}} \subseteq W_0$,
- $W_{\mathrm{new}}$ is a finite multiset of nonempty subsets $T \subseteq \{1, \dots, m_0\}$ satisfying $|W_{\mathrm{orig}}| + |W_{\mathrm{new}}| \le |W_0|$ (if $\mathrm{turn} = \mathrm{C}$) or $\le |W_0| + 1$ (if $\mathrm{turn} = \mathrm{D}$).

For each $q \in Q$, let $D(q) := \mathrm{reps}(\pi) \times \Sigma$. A **state** of $\mathcal{G}_{\mathrm{abs}}$ is a pair $(q, \mathbf{M})$ with $q \in Q$ and $\mathbf{M} \in \mathbb{N}^{D(q)}$. The abstraction map $\alpha$ sends a network $G$ in $\mathcal{G}_{\mathrm{bnd}}$ (at turn $\mathrm{turn}$) to $(\mathrm{turn}, \pi, W_{\mathrm{orig}}, W_{\mathrm{new}}, \mathbf{M})$ where:
- $\pi$ is the partition of $\{1, \dots, m_0\}$ induced by the connected components of $G[S]$,
- $W_{\mathrm{orig}} = W_0 \cap A$,
- $W_{\mathrm{new}}$ is the multiset of sets $T_w := \{ \min(B(u)) : u \in U_w \} \subseteq \{1, \dots, m_0\}$, where $U_w \subseteq S$ is the nonempty set of strong nodes to which the newly created weak node $w$ is attached at creation time, and $B(u)$ is the block of $\pi$ containing $u$ at creation time. *(Note: under subsequent merges of $\pi$, the set of blocks of $\pi$ meeting $T_w$ is exactly the set of blocks of $\pi$ containing a neighbor of $w$!)*
- $\mathbf{M}[r, a] := |\{ u \in \widehat{B}_r : u \in P_a \}|$ for each $r \in \mathrm{reps}(\pi)$ and $a \in \Sigma$, where $\widehat{B}_r$ is the connected component of $G[S]$ corresponding to the block $B_r \in \pi$ with $\min(B_r) = r$.

Define the finite connectivity graph $H(q)$ on vertex set $\pi \cup W_{\mathrm{orig}}$ by adding:
- edges $\{v, v'\}$ for $v, v' \in W_{\mathrm{orig}}$ with $\{v, v'\} \in E_0$,
- edges $\{v, B\}$ for $v \in W_{\mathrm{orig}}, B \in \pi$ if $\{v, u\} \in E_0$ for some $u \in S_0$ with $\mathrm{comp}_0(u) \in B$, and
- for each $T \in W_{\mathrm{new}}$, a clique on $\{ B \in \pi : B \cap T \neq \emptyset \}$.

Since every block $B \in \pi$ is nonempty and every $T \in W_{\mathrm{new}}$ is nonempty (so each $w \in W_{\mathrm{new}}(G)$ connects to at least one block of $\pi$), $G[A]$ is connected **if and only if** $H(\alpha(G))$ is connected. Denote the set of winning control states by $Q_{\mathrm{win}} := \{ q \in Q : H(q) \text{ is connected} \}$.

The transitions of $\mathcal{G}_{\mathrm{abs}}$ from any non-winning state $(q, \mathbf{M})$ ($q \notin Q_{\mathrm{win}}$) are:
- **Destructor ($\mathrm{turn}(q) = \mathrm{D}$):** choose $q' \in \mathrm{Succ}_D(q)$ and keep $\mathbf{M}$ unchanged, where $\mathrm{Succ}_D(q)$ consists of:
  - $(\mathrm{C}, \pi, W_{\mathrm{orig}} \setminus \{v\}, W_{\mathrm{new}})$ for each $v \in W_{\mathrm{orig}}$;
  - $(\mathrm{C}, \pi, W_{\mathrm{orig}}, W_{\mathrm{new}} \setminus \{T\})$ (decrementing multiplicity by $1$) for each distinct $T \in W_{\mathrm{new}}$;
  - $(\mathrm{C}, \pi, W_{\mathrm{orig}}, W_{\mathrm{new}})$ (`skip`), allowed iff $|W_{\mathrm{orig}}| + |W_{\mathrm{new}}| \le |W_0|$.
  *(Note that $\mathrm{Succ}_D(q)$ is finite and nonempty, and every $q' \in \mathrm{Succ}_D(q)$ has $\pi(q') = \pi(q)$ and $D(q') = D(q)$.)*
- **Constructor ($\mathrm{turn}(q) = \mathrm{C}$):** either `skip` to $(q', \mathbf{M})$ where $q' = (\mathrm{D}, \pi, W_{\mathrm{orig}}, W_{\mathrm{new}})$, or pick a rule $\rho = \langle a_1, \dots, a_k \xrightarrow{[\text{s-}]\mathrm{create}(c)} a'_1, \dots, a'_k \rangle \in R$ ($k \ge 1$) and a block assignment $\beta : \{1, \dots, k\} \to \mathrm{reps}(\pi)$. Define $\mathbf{pre}_{\rho, \beta}, \mathbf{post}_{\rho, \beta} \in \mathbb{N}^{D(q)}$ by
  $$\mathbf{pre}_{\rho, \beta}[r, a] := |\{ j : \beta(j) = r,\; a_j = a \}|, \qquad \mathbf{post}_{\rho, \beta}[r, a] := |\{ j : \beta(j) = r,\; a'_j = a \}|.$$
  The transition is enabled iff $\mathbf{M} \ge \mathbf{pre}_{\rho, \beta}$ coordinatewise. Set $I_\beta := \mathrm{im}(\beta) \subseteq \mathrm{reps}(\pi)$ (nonempty since $k \ge 1$).
  - If $\rho$ is a **weak** creation rule: transition to $(q', \mathbf{M}')$ where $q' = (\mathrm{D}, \pi, W_{\mathrm{orig}}, W_{\mathrm{new}} \uplus \{I_\beta\})$ and $\mathbf{M}' = \mathbf{M} - \mathbf{pre}_{\rho, \beta} + \mathbf{post}_{\rho, \beta}$.
  - If $\rho$ is a **strong** creation rule: let $r^* := \min(I_\beta)$, let $\pi'$ be obtained from $\pi$ by merging all blocks $\{ B_r : r \in I_\beta \}$ into a single block $B_{r^*}$ (with representative $r^*$), and transition to $(q', \mathbf{M}')$ where $q' = (\mathrm{D}, \pi', W_{\mathrm{orig}}, W_{\mathrm{new}})$ and $\mathbf{M}' \in \mathbb{N}^{D(q')}$ is given by
    $$\mathbf{M}'[r', a] = \begin{cases}
      \mathbf{M}[r', a] - \mathbf{pre}_{\rho, \beta}[r', a] + \mathbf{post}_{\rho, \beta}[r', a] & \text{if } r' \notin I_\beta, \\
      \sum_{r \in I_\beta} \bigl(\mathbf{M}[r, a] - \mathbf{pre}_{\rho, \beta}[r, a] + \mathbf{post}_{\rho, \beta}[r, a]\bigr) + [a = c] & \text{if } r' = r^*,
    \end{cases}$$
    where $[a = c]$ is $1$ if $a = c$ and $0$ otherwise.

**Lemma 3.** *The map $\alpha$ is a strong bisimulation between $\mathcal{G}_{\mathrm{bnd}}$ and $\mathcal{G}_{\mathrm{abs}}$ preserving winning states. In particular, Constructor wins $\mathcal{G}_{\mathrm{bnd}}$ from $G_0$ iff Constructor wins $\mathcal{G}_{\mathrm{abs}}$ from $\alpha(G_0) = (q_0, \mathbf{M}_0)$.*

*Proof.* Immediate from the definitions:
- Connectedness is preserved: $G[A]$ connected $\iff H(\alpha(G))$ connected.
- Destructor moves match exactly (note $\alpha(G)$ records the exact set $W_{\mathrm{orig}}$ and the exact multiset of component-incidence sets $T_w$ of $W_{\mathrm{new}}$; deleting any two nodes of $W_{\mathrm{new}}$ with the same $T$ yields states with the same $\alpha$-image).
- Constructor rule applications choosing $k$ distinct strong nodes $u_1, \dots, u_k \in S$ with $u_j \in \widehat{B}_{\beta(j)}$ and $u_j \in P_{a_j}$ exist iff $\mathbf{M}[r, a] \ge \mathbf{pre}_{\rho, \beta}[r, a]$ for all $(r, a) \in D(q)$ (because $(P_a)_{a \in \Sigma}$ partitions $V$, distinct labels force distinct vertices automatically, and identical $(r, a)$ pairs require multiplicity $\mathbf{pre}_{\rho, \beta}[r, a]$). Relabeling each $u_j$ from $a_j$ to $a'_j$ updates $\mathbf{M}$ by $-\mathbf{pre}_{\rho, \beta} + \mathbf{post}_{\rho, \beta}$; adding $w$ updates $W_{\mathrm{new}}$ (if weak) or merges $\{ B_r : r \in I_\beta \}$ into $r^*$ and adds $[a = c]$ (if strong). $\square$

### Step 4: Effective Backward-Attractor Computation and Termination (Lemma 4)

A subset $U \subseteq \mathbb{N}^d$ is *upward-closed* if $\mathbf{u} \in U$ and $\mathbf{u} \le \mathbf{v}$ imply $\mathbf{v} \in U$. By **Dickson's Lemma**, every upward-closed set $U \subseteq \mathbb{N}^d$ has a unique finite set $\min(U)$ of minimal elements with $U = \bigcup_{\mathbf{u} \in \min(U)} \{ \mathbf{v} \in \mathbb{N}^d : \mathbf{u} \le \mathbf{v} \}$.

Define families $U_t = (U_t(q))_{q \in Q}$ of upward-closed subsets $U_t(q) \subseteq \mathbb{N}^{D(q)}$ inductively:
- $U_0(q) := \mathbb{N}^{D(q)}$ (basis $\{\mathbf{0}\}$) if $q \in Q_{\mathrm{win}}$; else $U_0(q) := \emptyset$ (basis $\emptyset$).
- For $t \ge 0$:
  - if $q \in Q_{\mathrm{win}}$, $U_{t+1}(q) := U_t(q)$;
  - if $q \notin Q_{\mathrm{win}}$ and $\mathrm{turn}(q) = \mathrm{D}$, $U_{t+1}(q) := U_t(q) \cup \bigcap_{q' \in \mathrm{Succ}_D(q)} U_t(q')$;
  - if $q \notin Q_{\mathrm{win}}$ and $\mathrm{turn}(q) = \mathrm{C}$, $U_{t+1}(q) := U_t(q) \cup \mathrm{Pre}_C(U_t)(q)$, where $\mathbf{M} \in \mathrm{Pre}_C(U_t)(q)$ iff some legal Constructor transition from $(q, \mathbf{M})$ reaches a state $(q', \mathbf{M}')$ with $\mathbf{M}' \in U_t(q')$.

**Lemma 4 (Effectivity, Correctness, and Termination).**
1. *For every $t \ge 0$ and $q \in Q$, $U_t(q)$ is upward-closed and a finite basis $\min(U_t(q))$ is effectively computable (for $t \ge 1$, from the finite bases of $U_{t-1}$).*
2. *There exists $N \in \mathbb{N}$ such that $U_{N+1} = U_N$, at which point $U_N = U_\omega := \bigcup_{t \ge 0} U_t$.*
3. *Constructor wins $\mathcal{G}_{\mathrm{abs}}$ from $(q, \mathbf{M})$ if and only if $\mathbf{M} \in U_\omega(q)$.*

*Proof.*
(1) Clearly $U_0(q)$ is upward-closed with computable basis $\{\mathbf{0}\}$ or $\emptyset$. Given finite bases $B(q) = \min(U_t(q))$:
- *Union:* $\min(U \cup V)$ is obtained by keeping the minimal elements of $\min(U) \cup \min(V)$.
- *Destructor step (finite intersection):* For $q' \in \mathrm{Succ}_D(q)$, $D(q') = D(q)$. The intersection $\bigcap_{i=1}^s U_t(q_i)$ is upward-closed and equals the upward closure of $\{ \max(\mathbf{u}_1, \dots, \mathbf{u}_s) : (\mathbf{u}_1, \dots, \mathbf{u}_s) \in B(q_1) \times \dots \times B(q_s) \}$ (where $\max$ is coordinatewise; if any $B(q_i) = \emptyset$, the intersection is $\emptyset$). Minimizing this finite set yields the exact basis.
- *Constructor step ($\mathrm{Pre}_C$):* It suffices to compute the exact predecessor set for each single transition $\tau$ (skip, or $(\rho, \beta)$) and each target vector $\mathbf{u} \in B(q')$, then minimize the finite union:
  - *Skip:* $\mathbf{M} \ge \mathbf{u}$.
  - *Weak creation $(\rho, \beta)$:* $\mathbf{M} \ge \mathbf{pre}_{\rho,\beta}$ and $\mathbf{M} - \mathbf{pre}_{\rho,\beta} + \mathbf{post}_{\rho,\beta} \ge \mathbf{u}$, which holds iff $\mathbf{M}[r, a] \ge \mathbf{pre}_{\rho,\beta}[r, a] + \max(0,\, \mathbf{u}[r, a] - \mathbf{post}_{\rho,\beta}[r, a])$ for every $(r, a) \in D(q)$.
  - *Strong creation $(\rho, \beta)$ with $I_\beta = \mathrm{im}(\beta)$ and $r^* = \min(I_\beta)$:* Define $\mathbf{add} \in \mathbb{N}^{D(q')}$ by $\mathbf{add}[r', a] := \mathbf{post}_{\rho,\beta}[r', a] = 0$ for $r' \notin I_\beta$ and $\mathbf{add}[r^*, a] := \sum_{r \in I_\beta} \mathbf{post}_{\rho,\beta}[r, a] + [a = c]$. Set $\mathbf{v}[r', a] := \max(0, \mathbf{u}[r', a] - \mathbf{add}[r', a])$. Then $\mathbf{M} \ge \mathbf{pre}_{\rho,\beta}$ and $\mathbf{M}' \ge \mathbf{u}$ hold iff:
    - $\mathbf{M}[r, a] \ge \mathbf{pre}_{\rho,\beta}[r, a] + \mathbf{v}[r, a]$ for all $r \notin I_\beta$ and $a \in \Sigma$ (note $\mathbf{pre}_{\rho,\beta}[r, a] = \mathbf{post}_{\rho,\beta}[r, a] = 0$ for $r \notin I_\beta$, so this equals $\mathbf{v}[r, a] = \mathbf{u}[r, a]$);
    - $\mathbf{M}[r, a] \ge \mathbf{pre}_{\rho,\beta}[r, a]$ for all $r \in I_\beta$ and $a \in \Sigma$; and
    - $\sum_{r \in I_\beta} (\mathbf{M}[r, a] - \mathbf{pre}_{\rho,\beta}[r, a]) \ge \mathbf{v}[r^*, a]$ for every $a \in \Sigma$.
    For any nonnegative integers $z_1, \dots, z_\ell$ and $V$, $\sum_{i=1}^\ell z_i \ge V$ iff there exist $t_1, \dots, t_\ell \in \mathbb{N}$ with $\sum_{i=1}^\ell t_i = V$ and $z_i \ge t_i$ for all $i$. (Necessity: take $t_i := \min(z_i, V - \sum_{j < i} t_j)$.) Hence the predecessor set is upward-closed and generated by the **finite** set of vectors obtained by choosing, for each $a \in \Sigma$, a weak composition $(t_{r, a})_{r \in I_\beta} \in \mathbb{N}^{I_\beta}$ summing to $\mathbf{v}[r^*, a]$, and setting $\mathbf{M}[r, a] := \mathbf{pre}_{\rho,\beta}[r, a] + t_{r, a}$ for $r \in I_\beta$ and $\mathbf{M}[r, a] := \mathbf{pre}_{\rho,\beta}[r, a] + \mathbf{v}[r, a]$ for $r \notin I_\beta$.

(2) By monotonicity, $U_t(q) \subseteq U_{t+1}(q)$ for all $t, q$. If $U_t \subsetneq U_{t+1}$ held for infinitely many $t$, since $Q$ is finite there would exist $q \in Q$, indices $t_1 < t_2 < \cdots$, and vectors $\mathbf{x}_i \in U_{t_i+1}(q) \setminus U_{t_i}(q)$. By Dickson's Lemma on $\mathbb{N}^{D(q)}$, there exist $i < j$ with $\mathbf{x}_i \le \mathbf{x}_j$. Since $U_{t_i+1}(q) \subseteq U_{t_j}(q)$ is upward-closed, $\mathbf{x}_j \in U_{t_j}(q)$, contradiction. Hence $U_{N+1} = U_N$ for some $N$, and by induction $U_t = U_N$ for all $t \ge N$, so $U_N = U_\omega$.

(3) *Soundness:* By induction on $t$, every $(q, \mathbf{M})$ with $\mathbf{M} \in U_t(q)$ admits a Constructor strategy winning in at most $t$ plies (base $t = 0$: $q \in Q_{\mathrm{win}}$; inductive step: if $\mathrm{turn}(q) = \mathrm{C}$ pick the witnessing transition into $U_t$; if $\mathrm{turn}(q) = \mathrm{D}$ every Destructor move stays in $U_t$).

*Completeness:* Suppose $\mathbf{M} \notin U_\omega(q)$. We construct a winning strategy for Destructor from $(q, \mathbf{M})$ keeping the play outside $U_\omega$ forever:
- At any non-winning $\mathrm{C}$-state $(q', \mathbf{M}')$ with $\mathbf{M}' \notin U_\omega(q')$, every legal Constructor move leads to some $(q'', \mathbf{M}'')$ with $\mathbf{M}'' \notin U_\omega(q'')$ (if $\mathbf{M}'' \in U_t(q'')$, then $\mathbf{M}' \in \mathrm{Pre}_C(U_t)(q') \subseteq U_{t+1}(q') \subseteq U_\omega(q')$, contradiction).
- At any non-winning $\mathrm{D}$-state $(q', \mathbf{M}')$ with $\mathbf{M}' \notin U_\omega(q')$, there must exist some $q'' \in \mathrm{Succ}_D(q')$ with $\mathbf{M}' \notin U_\omega(q'')$. (Otherwise, since $\mathrm{Succ}_D(q')$ is finite, each $q'' \in \mathrm{Succ}_D(q')$ would have $\mathbf{M}' \in U_{t_{q''}}(q'')$; putting $t := \max_{q'' \in \mathrm{Succ}_D(q')} t_{q''}$ gives $\mathbf{M}' \in \bigcap_{q'' \in \mathrm{Succ}_D(q')} U_t(q'') \subseteq U_{t+1}(q') \subseteq U_\omega(q')$, contradiction.) Destructor chooses such a $q''$.
- Since $U_0(q') = \mathbb{N}^{D(q')} \subseteq U_\omega(q')$ for every $q' \in Q_{\mathrm{win}}$, the play never enters $Q_{\mathrm{win}}$, so Destructor wins. $\square$

### Decision Procedure

Given $\mathcal{G} = (G_0, R)$:
1. If $G_0[A_0]$ is connected, return `YES`.
2. Remove all arity-$0$ weak creation rules from $R$ (Lemma 1(1)).
3. If $S_0 = \emptyset$ or $G_0[A_0]$ has a component disjoint from $S_0$, return `NO` (Lemma 1(2)).
4. Construct the finite control graph $Q$ and compute the bases $\min(U_0), \min(U_1), \dots$ until $\min(U_{N+1}) = \min(U_N)$ (guaranteed by Lemma 4(2)).
5. Return `YES` iff there exists $\mathbf{u} \in \min(U_N(q_0))$ with $\mathbf{u} \le \mathbf{M}_0$ (correct by Lemmas 2, 3, and 4(3)). $\square$

---

## Verification Summary

Run `.venv/bin/python -B -W error -u targets/gruner-1106.1236-creation-reachability/verify.py`:
- Implements the exact backward-attractor solver on $\mathcal{G}_{\mathrm{abs}}$ (with finite antichains, exact `Pre_D` intersection, and exact weak-composition `Pre_C` pullback for `s-create` merges).
- Cross-checks exact winner agreement against an independent concrete graph-game solver (bounded horizon) on test games `T1`–`T14` (including `T7A`/`T7B`/`T7C`, `T8`/`T8B`, `T9`/`T9B`, `T13`/`T13B`, and `T14`/`T14B` — 20 test instances), covering: empty $S_0$, weak-only components, pumping then arity-3 merging, immediate `w-create` win, disposable `w-create` relabeling before `s-create` merge, weak-node edge disconnection, duplicate-label weak-composition pullback, `w-create` pullback regression (`pre + max(0, u - post)`), arity-0 `w-create` ignoring, and multi-step winning vs. losing with 2 and 3 initial weak nodes.
- Self-audits AST for zero float literals, zero `float` identifiers, and zero `/` (`ast.Div`).
