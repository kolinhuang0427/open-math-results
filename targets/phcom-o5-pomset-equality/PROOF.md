# `POMSET LANGUAGE EQUALITY` (`PLE`) is $\mathsf{\Pi_2^p}$-Complete

## Problem Statement and Main Result

We follow the definitions of Feigenbaum, Kahn, and Lund (*SIAM J. Discrete Math.* **6**(3):432–442, 1993; extended abstract in *CAV 1991*, LNCS 575, pp. 343–353, Definitions 2.1–2.2 and Section 5) and Schaefer and Umans (*Completeness in the Polynomial-Time Hierarchy: A Compendium*, 2002 / updated Oct. 5, 2008, `[AL4]` pp. 19–20 and Open Problem `[O5]` p. 29).

- A finite **POMSET** (partially ordered multiset) is a triple $P = (V_P, E_P, \ell_P)$, where $V_P$ is a finite set of vertices (events), $E_P \subseteq V_P \times V_P$ is a set of directed arcs such that the digraph $(V_P, E_P)$ is acyclic (a DAG), and $\ell_P : V_P \to \Sigma$ is a labeling function into a finite alphabet $\Sigma$.
- A linear ordering $\tau = (z_1, \dots, z_N)$ of $V_P$ (where $N = |V_P|$) **extends** $(V_P, E_P)$ if it extends the transitive closure of $(V_P, E_P)$—equivalently, for every arc $(u, v) \in E_P$, $u$ appears before $v$ in $\tau$.
- The **language** of $P$ is the finite set of length-$N$ strings
  $$L(P) \;:=\; \bigl\{\ell_P(z_1)\ell_P(z_2)\cdots\ell_P(z_N) \in \Sigma^N \;:\; (z_1, \dots, z_N) \text{ extends } (V_P, E_P)\bigr\}.$$
- **`POMSET LANGUAGE EQUALITY` (`PLE`, `[O5]`):** Given two finite POMSETs $P$ and $Q$, decide whether $L(P) = L(Q)$.

**Theorem 1.** `POMSET LANGUAGE EQUALITY` (`PLE`) is $\mathsf{\Pi_2^p}$-complete under polynomial-time many-one reductions.

Moreover, the reduction below establishes the following structural strengthening simultaneously:

**Corollary 2.** `PLE` remains $\mathsf{\Pi_2^p}$-complete when restricted to pairs $(P, Q)$ of height at most $2$ (bipartite, hence transitively closed) POMSETs sharing the same vertex set and label function, with maximum label multiplicity at most $14$ and maximum in-degree at most $6$.

---

## 1. Membership in $\mathsf{\Pi_2^p}$

Given $P = (V_P, E_P, \ell_P)$ and $Q = (V_Q, E_Q, \ell_Q)$, every finite DAG admits at least one linear extension, so $L(P)$ and $L(Q)$ are nonempty subsets of $\Sigma^{|V_P|}$ and $\Sigma^{|V_Q|}$, respectively. If $|V_P| \ne |V_Q|$, then $L(P) \ne L(Q)$ immediately. If $|V_P| = |V_Q| = 0$, then $L(P) = \{\varepsilon\} = L(Q)$.

Assume now that $|V_P| = |V_Q| = N \ge 1$. For any finite DAG $(V, E)$, a bijection $\tau : \{1, \dots, N\} \to V$ extends the transitive closure of $(V, E)$ if and only if $\tau^{-1}(u) < \tau^{-1}(v)$ for every arc $(u, v) \in E$ (since the strict order $<$ on $\{1, \dots, N\}$ is transitive, respecting every arc of $E$ is equivalent to respecting every directed path in $(V, E)$). Write $\mathrm{Ext}(\tau, P)$ for this polynomial-time verifiable predicate, and write $\ell_P(\tau) := \ell_P(\tau(1))\cdots\ell_P(\tau(N))$. Then $L(P) = L(Q)$ holds if and only if both $L(P) \subseteq L(Q)$ and $L(Q) \subseteq L(P)$, i.e.:
$$\forall \pi_P \in \mathrm{Bij}([N], V_P)\; \forall \pi_Q \in \mathrm{Bij}([N], V_Q)\; \exists \sigma_Q \in \mathrm{Bij}([N], V_Q)\; \exists \sigma_P \in \mathrm{Bij}([N], V_P):$$
$$\Bigl(\mathrm{Ext}(\pi_P, P) \implies \bigl(\mathrm{Ext}(\sigma_Q, Q) \land \ell_P(\pi_P) = \ell_Q(\sigma_Q)\bigr)\Bigr) \;\land\; \Bigl(\mathrm{Ext}(\pi_Q, Q) \implies \bigl(\mathrm{Ext}(\sigma_P, P) \land \ell_Q(\pi_Q) = \ell_P(\sigma_P)\bigr)\Bigr).$$
Each witness bijection has bit-length $O(N \log N)$, and the inner predicate is decidable in polynomial time. Hence `PLE` $\in \mathsf{\Pi_2^p}$.

---

## 2. Exact Characterization of Height-2 POMSET Languages

A POMSET $H = (V, E, \ell)$ is **height-2 bipartite with disjoint layer alphabets** if its vertex set partitions as $V = V_{\mathrm{bot}} \sqcup V_{\mathrm{top}}$ with $E \subseteq V_{\mathrm{bot}} \times V_{\mathrm{top}}$ and $\ell(V_{\mathrm{bot}}) \cap \ell(V_{\mathrm{top}}) = \emptyset$. Such a DAG has no directed path of length $\ge 2$, so it is acyclic and already transitively closed. For $u \in V_{\mathrm{top}}$, write $\mathrm{pred}_H(u) := \{v \in V_{\mathrm{bot}} : (v, u) \in E\}$. For each top-layer label $c \in \ell(V_{\mathrm{top}})$ and each subset $S \subseteq V_{\mathrm{bot}}$, define the unlocked count
$$f_{H, c}(S) \;:=\; \bigl|\{u \in V_{\mathrm{top}} : \ell(u) = c \text{ and } \mathrm{pred}_H(u) \subseteq S\}\bigr|.$$

**Lemma 1 (Height-2 Language Characterization).** Let $H = (V_{\mathrm{bot}} \sqcup V_{\mathrm{top}}, E, \ell)$ be a height-2 bipartite POMSET with $\ell(V_{\mathrm{bot}}) \cap \ell(V_{\mathrm{top}}) = \emptyset$, $N = |V|$, and $M = |V_{\mathrm{bot}}|$. Let $x = x_1 \cdots x_N \in \Sigma^N$ be any string having the same label multiset as $V$, and let $1 \le i_1 < i_2 < \dots < i_M \le N$ be the indices where $x_{i_t} \in \ell(V_{\mathrm{bot}})$ (setting $i_0 := 0$ and $i_{M+1} := N + 1$). For each $c \in \ell(V_{\mathrm{top}})$ and $t \in \{0, 1, \dots, M\}$, let
$$r_c(x, t) \;:=\; \bigl|\{j \in \{1, \dots, i_{t+1} - 1\} : x_j = c\}\bigr|$$
be the number of occurrences of $c$ in $x$ strictly before position $i_{t+1}$. Then $x \in L(H)$ if and only if there exists a linear ordering $\pi = (v_1, \dots, v_M)$ of $V_{\mathrm{bot}}$ such that:
1. $\ell(v_t) = x_{i_t}$ for all $t \in \{1, \dots, M\}$, and
2. $r_c(x, t) \le f_{H, c}(S_t^\pi)$ for all $c \in \ell(V_{\mathrm{top}})$ and all $t \in \{0, 1, \dots, M\}$, where $S_t^\pi := \{v_1, \dots, v_t\}$ (with $S_0^\pi := \emptyset$).

*Proof.*
$(\Longrightarrow)$ Suppose $x \in L(H)$, witnessed by a linear extension $\tau = (z_1, \dots, z_N)$ of $(V, E)$ with $\ell(z_j) = x_j$ for all $j \in [N]$. Because $\ell(V_{\mathrm{bot}}) \cap \ell(V_{\mathrm{top}}) = \emptyset$, the elements of $V_{\mathrm{bot}}$ occupy precisely the indices $i_1, \dots, i_M$. Setting $v_t := z_{i_t}$ defines a linear ordering $\pi = (v_1, \dots, v_M)$ of $V_{\mathrm{bot}}$ satisfying (1). For any $c \in \ell(V_{\mathrm{top}})$ and $t \in \{0, \dots, M\}$, every index $j < i_{t+1}$ with $x_j = c$ maps to a distinct vertex $u = z_j \in V_{\mathrm{top}}$ with $\ell(u) = c$. Because $\tau$ extends $(V, E)$, every predecessor $v \in \mathrm{pred}_H(u) \subseteq V_{\mathrm{bot}}$ appears at an index $i_a < j < i_{t+1}$, so $a \le t$ and hence $v \in S_t^\pi$. Thus all $r_c(x, t)$ such vertices satisfy $\mathrm{pred}_H(u) \subseteq S_t^\pi$, yielding $r_c(x, t) \le f_{H, c}(S_t^\pi)$.

$(\Longleftarrow)$ Suppose $\pi = (v_1, \dots, v_M)$ satisfies (1) and (2). Put $z_{i_t} := v_t$ for all $t \in [M]$. For each top-layer label $c \in \ell(V_{\mathrm{top}})$ independently, let $V_c := \{u \in V_{\mathrm{top}} : \ell(u) = c\}$ and $K_c := |V_c|$. Since $x$ has the same label multiset as $V$, the letter $c$ occurs at exactly $K_c$ indices $j_1 < j_2 < \dots < j_{K_c}$ in $[N] \setminus \{i_1, \dots, i_M\}$. Because $\emptyset = S_0^\pi \subset S_1^\pi \subset \dots \subset S_M^\pi = V_{\mathrm{bot}}$, every $u \in V_c$ has a well-defined unlock index
$$\mathrm{unlock}(u) \;:=\; \min\bigl\{t \in \{0, 1, \dots, M\} : \mathrm{pred}_H(u) \subseteq S_t^\pi\bigr\},$$
satisfying $\mathrm{unlock}(u) \le t \iff \mathrm{pred}_H(u) \subseteq S_t^\pi$. List $V_c = \{u_1, \dots, u_{K_c}\}$ in non-decreasing order of unlock index ($\mathrm{unlock}(u_1) \le \dots \le \mathrm{unlock}(u_{K_c})$), and set $z_{j_s} := u_s$ for each $s \in [K_c]$.

By construction, $\tau = (z_1, \dots, z_N)$ is a linear ordering of $V$ with $\ell(z_j) = x_j$ for all $j \in [N]$. To check that $\tau$ respects every arc $(v, u) \in E$, write $v = v_a \in V_{\mathrm{bot}}$ ($a \in [M]$) and $u = u_s \in V_c$ ($s \in [K_c]$). Because $j_s \in [N] \setminus \{i_1, \dots, i_M\}$ and $0 = i_0 < i_1 < \dots < i_M < i_{M+1} = N + 1$, there is a unique $t \in \{0, \dots, M\}$ with $i_t < j_s < i_{t+1}$. Since $j_1 < \dots < j_s < i_{t+1}$, we have $r_c(x, t) \ge s$, so condition (2) yields
$$\bigl|\{u' \in V_c : \mathrm{unlock}(u') \le t\}\bigr| \;=\; f_{H, c}(S_t^\pi) \;\ge\; r_c(x, t) \;\ge\; s.$$
By the non-decreasing ordering of $V_c$, this forces $\mathrm{unlock}(u_s) \le t$, i.e., $\mathrm{pred}_H(u_s) \subseteq S_t^\pi = \{v_1, \dots, v_t\}$. In particular, $v_a \in \mathrm{pred}_H(u_s)$ implies $a \le t$ (note $t \ge 1$ since $a \ge 1$), so $i_a \le i_t < j_s$. Thus $v$ precedes $u$ in $\tau$, and therefore $x \in L(H)$. $\blacksquare$

---

## 3. Polynomial-Time Many-One Reduction from $\forall\exists\text{-3SAT}$

We reduce from the canonical $\mathsf{\Pi_2^p}$-complete problem $\forall\exists\text{-3SAT}$ (Stockmeyer 1976; Wrathall 1976; Schaefer–Umans `[L1]`): given disjoint sets of Boolean variables $W = \{w_1, \dots, w_m\}$ and $Y = \{y_1, \dots, y_n\}$ and a 3-CNF formula $\Phi(w, y) = \bigwedge_{\ell=1}^k C_\ell$ over $W \cup Y$, decide whether
$$\forall w \in \{+1, -1\}^m\; \exists y \in \{+1, -1\}^n\; \Phi(w, y) = \mathrm{TRUE},$$
where $+1$ denotes $\mathrm{TRUE}$ and $-1$ denotes $\mathrm{FALSE}$.

### 3.1 Preprocessing

In polynomial time, simplify $\Phi$ without changing its truth value:
1. Within each clause $C_\ell$, remove duplicate occurrences of any literal.
2. Delete every tautological clause (containing both a variable and its negation).
3. If an empty clause remains, $\Phi$ is false; output the fixed NO-instance $P = (\{u, v\}, \emptyset, \{u \mapsto a, v \mapsto b\})$ and $Q = (\{u, v\}, \{(u, v)\}, \{u \mapsto a, v \mapsto b\})$, for which $L(P) = \{ab, ba\} \ne \{ab\} = L(Q)$.
4. If no clauses remain, $\Phi$ is true; output the fixed YES-instance $P = Q = (\{u\}, \emptyset, \{u \mapsto a\})$, for which $L(P) = L(Q) = \{a\}$.

Henceforth assume the normalized formula $\Phi = \bigwedge_{\ell=1}^{k'} C_\ell$ has $k' \ge 1$ clauses, and each clause $C_\ell$ is a nonempty disjunction of $p_\ell + q_\ell \in \{1, 2, 3\}$ literals over pairwise distinct variables ($p_\ell \ge 0$ in $W$ and $q_\ell \ge 0$ in $Y$).

### 3.2 Construction of $P$ and $Q$

Define the common bottom layer $V_{\mathrm{bot}}$ of size $2m + 2n$ and its labels:
- For each universal variable $w_i$ ($i \in [m]$), create two vertices $W_{i, +}$ and $W_{i, -}$ with **distinct unique labels** $\ell(W_{i, +}) := w_{i, T}$ and $\ell(W_{i, -}) := w_{i, F}$.
- For each existential variable $y_j$ ($j \in [n]$), create two vertices $Y_{j, +}$ and $Y_{j, -}$ sharing the **same label** $\ell(Y_{j, +}) = \ell(Y_{j, -}) := y_j$.

All labels $w_{1, T}, w_{1, F}, \dots, w_{m, T}, w_{m, F}, y_1, \dots, y_n$ are pairwise distinct, and we introduce $k'$ fresh pairwise distinct clause labels $c_1, \dots, c_{k'}$ disjoint from $\ell(V_{\mathrm{bot}})$.

Fix a clause $C_\ell$ ($\ell \in [k']$). Write its universal literals as $(w_{i_1}, s_1), \dots, (w_{i_p}, s_p)$ (distinct indices $i_1, \dots, i_p \in [m]$, satisfying signs $s_a \in \{+1, -1\}$) and its existential literals as $(y_{j_1}, t_1), \dots, (y_{j_q}, t_q)$ (distinct indices $j_1, \dots, j_q \in [n]$, satisfying signs $t_r \in \{+1, -1\}$), where $p = p_\ell$, $q = q_\ell$, and $1 \le p + q \le 3$. Define the falsifying ("bad") and satisfying ("good") variable-vertex sets for $C_\ell$:
$$B_{w,\ell} := \{W_{i_a, -s_a} : a \in [p]\}, \qquad G_{w,\ell} := \{W_{i_a, s_a} : a \in [p]\},$$
$$B_{y,\ell} := \{Y_{j_r, -t_r} : r \in [q]\}, \qquad G_{y,\ell} := \{Y_{j_r, t_r} : r \in [q]\},$$
$$B_\ell := B_{w,\ell} \cup B_{y,\ell}, \qquad G_\ell := G_{w,\ell} \cup G_{y,\ell}, \qquad D_\ell := B_\ell \cup G_\ell.$$
Note that $B_\ell \cap G_\ell = \emptyset$ and $|B_\ell| = |G_\ell| = p + q \ge 1$.

Define the family $\mathcal{F}_{P, \ell}$ to consist of all subsets $U \subseteq D_\ell$ satisfying the following three conditions:
1. $B_{w, \ell} \subseteq U$;
2. $U \cap \{Y_{j_r, +}, Y_{j_r, -}\} \ne \emptyset$ for every $r \in [q]$;
3. the parity count
   $$\pi_\ell(U) \;:=\; |U \cap G_{w, \ell}| \;+\; \bigl|\{r \in [q] : \{Y_{j_r, +}, Y_{j_r, -}\} \subseteq U\}\bigr|$$
   is **even**.

Next define the two Möbius-inversion subfamilies on $\{U \subseteq D_\ell : B_\ell \subseteq U\}$:
$$\mathcal{E}_\ell \;:=\; \bigl\{B_\ell \cup T : T \subseteq G_\ell,\; |T| \text{ even}\bigr\}, \qquad \mathcal{O}_\ell \;:=\; \bigl\{B_\ell \cup T : T \subseteq G_\ell,\; |T| \text{ odd}\bigr\},$$
and set
$$\mathcal{F}_{Q, \ell} \;:=\; \bigl(\mathcal{F}_{P, \ell} \setminus \mathcal{E}_\ell\bigr) \;\cup\; \mathcal{O}_\ell.$$

Let $\Gamma := (\mathbb{Z}/2\mathbb{Z})^n$ act on $V_{\mathrm{bot}}$ by fixing every $W_{i, \pm}$ ($i \in [m]$) and, for each $j \in [n]$, swapping $Y_{j, +} \leftrightarrow Y_{j, -}$ if the $j$-th coordinate of $g \in \Gamma$ is $1$ (and fixing both if it is $0$).

**Lemma 2 (Cardinality, Symmetry, and Size Bounds).** For every clause $C_\ell$ with $p = p_\ell \ge 0$, $q = q_\ell \ge 0$, and $p + q \ge 1$:
1. $\mathcal{E}_\ell \subseteq \mathcal{F}_{P, \ell}$ and $\mathcal{O}_\ell \cap \mathcal{F}_{P, \ell} = \emptyset$.
2. $|\mathcal{E}_\ell| = |\mathcal{O}_\ell| = 2^{p+q-1}$, and
   $$N_\ell \;:=\; |\mathcal{F}_{P, \ell}| \;=\; |\mathcal{F}_{Q, \ell}| \;=\; \begin{cases} 2^{p-1} \cdot 3^q & \text{if } p \ge 1, \\ (3^q + 1)/2 & \text{if } p = 0. \end{cases}$$
   In particular, since $1 \le p + q \le 3$, we have $1 \le N_\ell \le 14$, every $U \in \mathcal{F}_{P, \ell} \cup \mathcal{F}_{Q, \ell}$ has $|U| \le 2(p+q) \le 6$, and $\sum_{U \in \mathcal{F}_{P,\ell}} |U| \le 54$ and $\sum_{U \in \mathcal{F}_{Q,\ell}} |U| \le 54$.
3. $\mathcal{F}_{P, \ell}$ is $\Gamma$-invariant: $g \cdot U \in \mathcal{F}_{P, \ell}$ for all $g \in \Gamma$ and $U \in \mathcal{F}_{P, \ell}$.

*Proof.*
(1) Take any $U = B_\ell \cup T$ with $T \subseteq G_\ell$. Clearly $B_{w,\ell} \subseteq B_\ell \subseteq U$, and for each $r \in [q]$, $Y_{j_r, -t_r} \in B_{y,\ell} \subseteq U$, so conditions (1) and (2) hold. Because $B_\ell \cap G_\ell = \emptyset$, we have $U \cap G_{w,\ell} = T \cap G_{w,\ell}$, and for each $r \in [q]$ we have $\{Y_{j_r,+}, Y_{j_r,-}\} \subseteq U \iff Y_{j_r, t_r} \in T$. Therefore $\pi_\ell(B_\ell \cup T) = |T \cap G_{w,\ell}| + |T \cap G_{y,\ell}| = |T|$. Thus $B_\ell \cup T \in \mathcal{F}_{P, \ell}$ if and only if $|T|$ is even, which gives $\mathcal{E}_\ell \subseteq \mathcal{F}_{P, \ell}$ and $\mathcal{O}_\ell \cap \mathcal{F}_{P, \ell} = \emptyset$.

(2) Since $|G_\ell| = p + q \ge 1$, the binomial identity gives $|\mathcal{E}_\ell| = |\mathcal{O}_\ell| = 2^{p+q-1}$. By (1), $|\mathcal{F}_{Q, \ell}| = |\mathcal{F}_{P, \ell}| - |\mathcal{E}_\ell| + |\mathcal{O}_\ell| = |\mathcal{F}_{P, \ell}|$. To compute $|\mathcal{F}_{P, \ell}|$, observe that subsets $U \subseteq D_\ell$ satisfying conditions (1) and (2) correspond bijectively to choices of $T_W := U \cap G_{w,\ell} \subseteq G_{w,\ell}$ ($2^p$ choices) and, independently for each $r \in [q]$, a nonempty subset $S_r := U \cap \{Y_{j_r,+}, Y_{j_r,-}\} \in \{\{Y_{j_r,+}\}, \{Y_{j_r,-}\}, \{Y_{j_r,+}, Y_{j_r,-}\}\}$ ($3$ choices: two of size $1$ contributing $0$ to $\pi_\ell$, and one of size $2$ contributing $1$ to $\pi_\ell$). Summing $1$ and $(-1)^{\pi_\ell(U)}$ over all such $U$ gives
$$\sum_{U \text{ sat. (1),(2)}} 1 \;=\; 2^p \cdot 3^q, \qquad \sum_{U \text{ sat. (1),(2)}} (-1)^{\pi_\ell(U)} \;=\; (1 - 1)^p \cdot (2 - 1)^q \;=\; \begin{cases} 0 & \text{if } p \ge 1, \\ 1 & \text{if } p = 0. \end{cases}$$
Averaging the two sums yields $N_\ell = \frac{1}{2}(2^p \cdot 3^q + \mathbf{1}_{p=0})$, which equals $2^{p-1} \cdot 3^q$ for $p \ge 1$ and $(3^q + 1)/2$ for $p = 0$. Checking all pairs $(p, q)$ with $1 \le p + q \le 3$ gives $N_\ell \in \{1, 2, 3, 4, 5, 6, 9, 14\}$, with maximum $N_\ell = 14$ at $(p, q) = (0, 3)$. Every $U \subseteq D_\ell$ has $|U| \le |D_\ell| = 2(p + q) \le 6$. For $(p, q) = (0, 3)$, $\mathcal{F}_{P, \ell}$ has eight sets of size $3$ and six sets of size $5$ ($8 \cdot 3 + 6 \cdot 5 = 54$), while $\mathcal{F}_{Q, \ell}$ replaces one size-$3$ and three size-$5$ sets by three size-$4$ and one size-$6$ set ($7 \cdot 3 + 3 \cdot 4 + 3 \cdot 5 + 1 \cdot 6 = 54$); every other $(p, q)$ with $p + q \le 3$ has $N_\ell \le 9$ and $|U| \le 6$, hence total edge sum $\le 9 \cdot 6 = 54$.

(3) Every $g \in \Gamma$ fixes $B_{w,\ell}$ and $G_{w,\ell}$ pointwise and maps $\{Y_{j_r,+}, Y_{j_r,-}\}$ onto itself for each $r \in [q]$, preserving both $|U \cap \{Y_{j_r,+}, Y_{j_r,-}\}| \ge 1$ and $|U \cap \{Y_{j_r,+}, Y_{j_r,-}\}| = 2$. Hence conditions (1)–(3) are invariant under $\Gamma$. $\blacksquare$

By Lemma 2(2), for each $\ell \in [k']$ we create $N_\ell$ top-layer vertices $v_{\ell, 1}, \dots, v_{\ell, N_\ell}$, all labeled $c_\ell$, and put $V_{\mathrm{top}} := \bigsqcup_{\ell=1}^{k'} \{v_{\ell, 1}, \dots, v_{\ell, N_\ell}\}$. Fix arbitrary bijections $\alpha_{P, \ell} : \{v_{\ell, 1}, \dots, v_{\ell, N_\ell}\} \to \mathcal{F}_{P, \ell}$ and $\alpha_{Q, \ell} : \{v_{\ell, 1}, \dots, v_{\ell, N_\ell}\} \to \mathcal{F}_{Q, \ell}$, and define the two height-2 bipartite POMSETs $P = (V, E_P, \ell)$ and $Q = (V, E_Q, \ell)$ on $V = V_{\mathrm{bot}} \sqcup V_{\mathrm{top}}$ by
$$E_P \;:=\; \bigl\{(w, v_{\ell, r}) : \ell \in [k'],\; r \in [N_\ell],\; w \in \alpha_{P,\ell}(v_{\ell, r})\bigr\},$$
$$E_Q \;:=\; \bigl\{(w, v_{\ell, r}) : \ell \in [k'],\; r \in [N_\ell],\; w \in \alpha_{Q,\ell}(v_{\ell, r})\bigr\}.$$
Thus $|V| \le 2m + 2n + 14k'$, $|E_P|, |E_Q| \le 54k'$, every label has multiplicity at most $14$, every vertex has in-degree at most $6$, and $(P, Q)$ is constructed in deterministic $O(m + n + k)$ time.

### 3.3 Exact Pointwise Möbius Identity

**Lemma 3 (Pointwise Counting Identity).** For every clause $\ell \in [k']$ and every subset $S \subseteq V_{\mathrm{bot}}$,
$$f_{P, c_\ell}(S) - f_{Q, c_\ell}(S) \;=\; \begin{cases} 1 & \text{if } S \cap D_\ell = B_\ell, \\ 0 & \text{otherwise.} \end{cases}$$

*Proof.* Set $S_\ell := S \cap D_\ell$. Because every $U \in \mathcal{F}_{P, \ell} \cup \mathcal{F}_{Q, \ell}$ satisfies $U \subseteq D_\ell$, we have $U \subseteq S \iff U \subseteq S_\ell$. Using $\mathcal{F}_{Q, \ell} = (\mathcal{F}_{P, \ell} \setminus \mathcal{E}_\ell) \cup \mathcal{O}_\ell$ together with $\mathcal{E}_\ell \subseteq \mathcal{F}_{P, \ell}$ and $\mathcal{O}_\ell \cap \mathcal{F}_{P, \ell} = \emptyset$ (Lemma 2(1)), we obtain
$$f_{P, c_\ell}(S) - f_{Q, c_\ell}(S) \;=\; \bigl|\{U \in \mathcal{E}_\ell : U \subseteq S_\ell\}\bigr| - \bigl|\{U \in \mathcal{O}_\ell : U \subseteq S_\ell\}\bigr|.$$
If $B_\ell \not\subseteq S_\ell$, then no set in $\mathcal{E}_\ell \cup \mathcal{O}_\ell$ is a subset of $S_\ell$ (since every such set contains $B_\ell$), so the difference is $0 - 0 = 0$. If $B_\ell \subseteq S_\ell$, write $R := S_\ell \setminus B_\ell \subseteq G_\ell$. Since $B_\ell \cap G_\ell = \emptyset$, a set $B_\ell \cup T$ ($T \subseteq G_\ell$) is contained in $S_\ell = B_\ell \cup R$ if and only if $T \subseteq R$. Therefore
$$f_{P, c_\ell}(S) - f_{Q, c_\ell}(S) \;=\; \sum_{T \subseteq R} (-1)^{|T|} \;=\; \begin{cases} 1 & \text{if } R = \emptyset \text{ (i.e., } S_\ell = B_\ell\text{)}, \\ 0 & \text{if } R \ne \emptyset. \end{cases} \qquad \blacksquare$$

---

## 4. Correctness of the Reduction

**Proposition 1 (Unconditional Containment).** For every normalized formula $\Phi$, $L(Q) \subseteq L(P)$.

*Proof.* Let $x \in L(Q)$. By Lemma 1 applied to $Q$, there exists a linear ordering $\pi = (v_1, \dots, v_M)$ of $V_{\mathrm{bot}}$ matching the bottom-layer label sequence of $x$ such that $r_{c_\ell}(x, t) \le f_{Q, c_\ell}(S_t^\pi)$ for all $\ell \in [k']$ and $t \in \{0, \dots, M\}$. By Lemma 3, $f_{Q, c_\ell}(S_t^\pi) \le f_{P, c_\ell}(S_t^\pi)$ for every $\ell$ and $t$. Hence $r_{c_\ell}(x, t) \le f_{P, c_\ell}(S_t^\pi)$ for all $\ell$ and $t$, so $x \in L(P)$ by Lemma 1 applied to $P$. $\blacksquare$

**Proposition 2 (Soundness).** If $\Phi$ is $\mathrm{TRUE}$, then $L(P) = L(Q)$.

*Proof.* By Proposition 1 it suffices to prove $L(P) \subseteq L(Q)$. Let $x \in L(P)$, and let $\pi = (v_1, \dots, v_M)$ be a linear ordering of $V_{\mathrm{bot}}$ witnessing $x \in L(P)$ via Lemma 1.

Define a truth assignment $w^* \in \{+1, -1\}^m$ from the relative order of the unique universal labels in $x$: for each $i \in [m]$, set $w^*_i := +1$ if $w_{i, T}$ precedes $w_{i, F}$ in $x$, and $w^*_i := -1$ if $w_{i, F}$ precedes $w_{i, T}$ in $x$. Equivalently, for any sign $s \in \{+1, -1\}$, $W_{i, s}$ precedes $W_{i, -s}$ in $\pi$ if and only if $w^*_i = s$.

Because $\Phi$ is $\mathrm{TRUE}$, there exists $y^* \in \{+1, -1\}^n$ such that $\Phi(w^*, y^*) = \mathrm{TRUE}$. For each $j \in [n]$, let $\alpha_j \in \{+1, -1\}$ be the sign of the vertex in $\{Y_{j,+}, Y_{j,-}\}$ that appears earlier in $\pi$ (so $Y_{j, \alpha_j}$ precedes $Y_{j, -\alpha_j}$ in $\pi$). Define $g \in \Gamma = (\mathbb{Z}/2\mathbb{Z})^n$ by setting $g_j := 0$ if $\alpha_j = y^*_j$ and $g_j := 1$ if $\alpha_j = -y^*_j$, and define the transformed linear ordering
$$\sigma \;:=\; \bigl(g(v_1),\, g(v_2),\, \dots,\, g(v_M)\bigr)$$
of $V_{\mathrm{bot}}$. Then:
1. Since $g$ preserves all labels ($\ell(g(v)) = \ell(v)$ for every $v \in V_{\mathrm{bot}}$), $\sigma$ matches the bottom-layer label sequence of $x$.
2. For each $i \in [m]$, $g$ fixes $W_{i, +}$ and $W_{i, -}$, so $W_{i, w^*_i}$ precedes $W_{i, -w^*_i}$ in $\sigma$.
3. For each $j \in [n]$, $g(Y_{j, \alpha_j}) = Y_{j, y^*_j}$ and $g(Y_{j, -\alpha_j}) = Y_{j, -y^*_j}$, so $Y_{j, y^*_j}$ precedes $Y_{j, -y^*_j}$ in $\sigma$.
4. For every $t \in \{0, \dots, M\}$, the prefix set satisfies $S_t^\sigma = g \cdot S_t^\pi$.

We claim that $S_t^\sigma \cap D_\ell \ne B_\ell$ for every $\ell \in [k']$ and every $t \in \{0, \dots, M\}$. Suppose for contradiction that $S_t^\sigma \cap D_\ell = B_\ell$ for some $\ell$ and $t$. Then:
- For every universal literal $(w_{i_a}, s_a)$ of $C_\ell$ ($a \in [p_\ell]$), we have $W_{i_a, -s_a} \in S_t^\sigma$ and $W_{i_a, s_a} \notin S_t^\sigma$. Thus $W_{i_a, -s_a}$ precedes $W_{i_a, s_a}$ in $\sigma$, so $w^*_{i_a} = -s_a$, falsifying $(w_{i_a}, s_a)$.
- For every existential literal $(y_{j_r}, t_r)$ of $C_\ell$ ($r \in [q_\ell]$), we have $Y_{j_r, -t_r} \in S_t^\sigma$ and $Y_{j_r, t_r} \notin S_t^\sigma$. Thus $Y_{j_r, -t_r}$ precedes $Y_{j_r, t_r}$ in $\sigma$, so $y^*_{j_r} = -t_r$, falsifying $(y_{j_r}, t_r)$.

Hence $(w^*, y^*)$ falsifies every literal of $C_\ell$, contradicting $\Phi(w^*, y^*) = \mathrm{TRUE}$.

Consequently, for every $\ell \in [k']$ and every $t \in \{0, \dots, M\}$, Lemma 3 and Lemma 2(3) yield
$$f_{Q, c_\ell}(S_t^\sigma) \;=\; f_{P, c_\ell}(S_t^\sigma) \;=\; f_{P, c_\ell}(g \cdot S_t^\pi) \;=\; f_{P, c_\ell}(S_t^\pi) \;\ge\; r_{c_\ell}(x, t).$$
By Lemma 1 applied to $Q$, it follows that $x \in L(Q)$. $\blacksquare$

**Proposition 3 (Completeness).** If $\Phi$ is $\mathrm{FALSE}$, then $L(P) \ne L(Q)$.

*Proof.* Since $\Phi$ is $\mathrm{FALSE}$, there exists $w^* \in \{+1, -1\}^m$ such that for every $y \in \{+1, -1\}^n$, $\Phi(w^*, y) = \mathrm{FALSE}$. Define
$$S^{(1)} \;:=\; \{W_{i, w^*_i} : i \in [m]\} \;\cup\; \{Y_{j, +} : j \in [n]\},$$
and for each clause $\ell \in [k']$, define $d_\ell \in \{0, 1\}$ by
$$d_\ell \;:=\; \begin{cases} 1 & \text{if } B_{w, \ell} \subseteq S^{(1)} \text{ (equivalently, } w^* \text{ falsifies every } W\text{-literal of } C_\ell\text{)}, \\ 0 & \text{otherwise.} \end{cases}$$
Notice that $f_{P, c_\ell}(S^{(1)}) = d_\ell$ for every $\ell \in [k']$. Indeed, consider any $U \in \mathcal{F}_{P, \ell}$ with $U \subseteq S^{(1)}$:
- By condition (1), $B_{w, \ell} \subseteq U \subseteq S^{(1)}$. If $d_\ell = 0$, no such $U$ exists, so $f_{P, c_\ell}(S^{(1)}) = 0$.
- If $d_\ell = 1$, then $B_{w, \ell} \subseteq S^{(1)}$. Because $S^{(1)}$ contains exactly one vertex from each pair $\{W_{i,+}, W_{i,-}\}$ and each pair $\{Y_{j,+}, Y_{j,-}\}$, we have $S^{(1)} \cap G_{w, \ell} = \emptyset$ and $S^{(1)} \cap \{Y_{j_r, +}, Y_{j_r, -}\} = \{Y_{j_r, +}\}$ for every $r \in [q_\ell]$. Hence conditions (1) and (2) uniquely force $U = B_{w, \ell} \cup \{Y_{j_1, +}, \dots, Y_{j_{q_\ell}, +}\}$. For this unique candidate, $|U \cap G_{w,\ell}| = 0$ and no $r \in [q_\ell]$ has $\{Y_{j_r,+}, Y_{j_r,-}\} \subseteq U$, so $\pi_\ell(U) = 0$ is even and $U \in \mathcal{F}_{P, \ell}$. Thus $f_{P, c_\ell}(S^{(1)}) = 1 = d_\ell$.

Since $N_\ell \ge 1 \ge d_\ell$ (Lemma 2(2)), we may form the length-$|V|$ witness string
$$x^* \;:=\; \underbrace{\ell(W_{1, w^*_1}) \cdots \ell(W_{m, w^*_m})}_{\text{Phase 1a}} \cdot \underbrace{y_1 \cdots y_n}_{\text{Phase 1b}} \cdot \underbrace{c_1^{d_1} \cdots c_{k'}^{d_{k'}}}_{\text{Phase 2}} \cdot \underbrace{\ell(W_{1, -w^*_1}) \cdots \ell(W_{m, -w^*_m})}_{\text{Phase 3a}} \cdot \underbrace{y_1 \cdots y_n}_{\text{Phase 3b}} \cdot \underbrace{c_1^{N_1 - d_1} \cdots c_{k'}^{N_{k'} - d_{k'}}}_{\text{Phase 4}}.$$

*First, $x^* \in L(P)$.* Take the bottom-layer ordering $\pi^* = (W_{1, w^*_1}, \dots, W_{m, w^*_m}, Y_{1, +}, \dots, Y_{n, +}, W_{1, -w^*_1}, \dots, W_{m, -w^*_m}, Y_{1, -}, \dots, Y_{n, -})$, which matches the bottom-layer label sequence of $x^*$ and satisfies $S_{m+n}^{\pi^*} = S^{(1)}$ and $S_{2m+2n}^{\pi^*} = V_{\mathrm{bot}}$. For every $\ell \in [k']$:
- for $0 \le t < m + n$: $r_{c_\ell}(x^*, t) = 0 \le f_{P, c_\ell}(S_t^{\pi^*})$;
- for $m + n \le t < 2m + 2n$: $r_{c_\ell}(x^*, t) = d_\ell = f_{P, c_\ell}(S^{(1)}) \le f_{P, c_\ell}(S_t^{\pi^*})$ (by monotonicity of $f_{P, c_\ell}$ under set inclusion);
- for $t = 2m + 2n$: $r_{c_\ell}(x^*, 2m + 2n) = N_\ell = f_{P, c_\ell}(V_{\mathrm{bot}})$.

By Lemma 1, $x^* \in L(P)$.

*Second, $x^* \notin L(Q)$.* Suppose for contradiction that $x^* \in L(Q)$, and let $\sigma = (v_1, \dots, v_{2m+2n})$ be a linear ordering of $V_{\mathrm{bot}}$ witnessing $x^* \in L(Q)$ via Lemma 1. Let $S := S_{m+n}^\sigma = \{v_1, \dots, v_{m+n}\}$.
- Because the first $m$ bottom-layer labels of $x^*$ are the unique labels $\ell(W_{1, w^*_1}), \dots, \ell(W_{m, w^*_m})$, we have $S \cap \{W_{i,+}, W_{i,-}\} = \{W_{i, w^*_i}\}$ for every $i \in [m]$.
- Because the next $n$ bottom-layer labels of $x^*$ are $y_1, \dots, y_n$ (each occurring once), for every $j \in [n]$ there is a unique sign $y^*_j \in \{+1, -1\}$ such that $S \cap \{Y_{j,+}, Y_{j,-}\} = \{Y_{j, y^*_j}\}$.

Observe that $S = g \cdot S^{(1)}$ for the element $g \in \Gamma$ whose $j$-th coordinate is $1$ iff $y^*_j = -1$. By the choice of $w^*$, there exists a clause $C_\ell$ falsified by $(w^*, y^*)$. Then:
- every universal literal $(w_{i_a}, s_a)$ of $C_\ell$ has $w^*_{i_a} = -s_a$, so $S \cap (B_{w,\ell} \cup G_{w,\ell}) = B_{w,\ell}$ and $d_\ell = 1$;
- every existential literal $(y_{j_r}, t_r)$ of $C_\ell$ has $y^*_{j_r} = -t_r$, so $S \cap (B_{y,\ell} \cup G_{y,\ell}) = B_{y,\ell}$.

Hence $S \cap D_\ell = B_\ell$. By Lemma 2(3) and Lemma 3,
$$f_{Q, c_\ell}(S) \;=\; f_{P, c_\ell}(S) - 1 \;=\; f_{P, c_\ell}(g \cdot S^{(1)}) - 1 \;=\; f_{P, c_\ell}(S^{(1)}) - 1 \;=\; d_\ell - 1 \;=\; 0.$$
Yet Phase 2 precedes the $(m + n + 1)$-st bottom-layer letter in $x^*$, so $r_{c_\ell}(x^*, m + n) = d_\ell = 1 > 0 = f_{Q, c_\ell}(S_{m+n}^\sigma)$, contradicting Lemma 1. Therefore $x^* \notin L(Q)$, and consequently $L(P) \ne L(Q)$. $\blacksquare$

Combining Section 1 with Propositions 2 and 3 (and the preprocessing cases in Section 3.1) proves Theorem 1 and Corollary 2. $\blacksquare$

---

## 5. Exact Computational Verification

The standalone exact-arithmetic verifier [`verify.py`](./verify.py) (zero floating-point operations, zero `ast.Div`) independently checks every step of the construction and proof:
1. **Lemmas 2 & 3:** Exhaustively verifies $\mathcal{E}_\ell \subseteq \mathcal{F}_{P, \ell}$, $\mathcal{O}_\ell \cap \mathcal{F}_{P, \ell} = \emptyset$, the closed-form cardinality formula, the bounds $N_\ell \le 14$, $|E| \le 54$, $\mathrm{deg}^- \le 6$, $\Gamma$-invariance of $\mathcal{F}_{P, \ell}$, and the exact pointwise Möbius identity $f_{P, c_\ell}(S) - f_{Q, c_\ell}(S) = \mathbf{1}_{S \cap D_\ell = B_\ell}$ over all $2^{2(p+q)}$ subsets $S \subseteq D_\ell$ across all $9$ clause signatures $(p, q)$ with $1 \le p + q \le 3$ (plus $(1, 3)$ for Normalized $B_2$) and all sign patterns ($6{,}352$ exact subset evaluations).
2. **Literal Definition 2.2 Full-Word Enumeration:** Computes $L(P)$ and $L(Q)$ directly as sets of strings by brute-force topological-sort enumeration on $13$ small TRUE/FALSE instances (including preprocessing corner cases and unused variables), checking $L(Q) \subseteq L(P)$, $(L(P) = L(Q)) \iff \Phi$, the constructive greedy realization of Proposition 2 on every word in $L(P)$ for TRUE instances, and $x^* \in L(P) \setminus L(Q)$ for FALSE instances.
3. **Exhaustive Variable-Permutation Checks:** Verifies $12$ multi-variable $\forall\exists\text{-3CNF}$ and Normalized $B_2$ instances (up to $|V| = 224$) exhaustively over all $(2m+2n)!$ variable permutations.

Command:
```bash
.venv/bin/python -B -W error -u targets/phcom-o5-pomset-equality/verify.py
```
