# Exact $\Delta_2^p$-Completeness of Strictly Core Stable Partition Existence in Enemy-Oriented Hedonic Games

**Target:** Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` (*SOFSEM 2013*, LNCS **7741**, pp. 33–50, `DOI:10.1007/978-3-642-35843-2_4`), Section 4, **Open Problem 4.6** (`\label{open:graph.1}`, ll. 570–575).

**Main Result:** Let `SCSE` denote the decision problem of determining whether a given hedonic game with enemy-oriented preferences (no neutrals) admits a strictly core stable partition. Then **`SCSE` is $\Delta_2^p$-complete** ($\mathsf{P}^{\mathsf{NP}}$-complete) under deterministic polynomial-time many-one reductions.

This resolves Woeginger's Open Problem 4.6 in full (and refutes the author's informal guess on l. 565 that `SCSE` might be $\Sigma_2^p$-complete, modulo $\Delta_2^p \neq \Sigma_2^p$). The upper bound `SCSE` $\in \Delta_2^p$ was previously observed by Durand, Erlacher, Vistisen, and Simola (`arXiv:2502.13703v1`, Lemma `lem:SCE_Partition` and l. 1136) via clique-number peeling; we include a self-contained 10-line proof for completeness. The main new contribution is the $\Delta_2^p$-hardness lower bound via a polynomial-time many-one reduction from `SNSAT` producing an undirected friendship graph on $O(L^2(L^2 + V_{\mathrm{tot}} + C_{\mathrm{tot}}))$ vertices (i.e., $O(s^4)$ vertices in the input encoding length $s$).

---

## 1. Definitions and Graph Reformulation

A hedonic game with enemy-oriented preferences (without neutrals) is specified by a finite directed graph $D = (N, A)$, where for each player $x \in N$, the friend set is $F_x = \{y \in N \setminus \{x\} : (x, y) \in A\}$ and the enemy set is $E_x = N \setminus (F_x \cup \{x\})$. For coalitions $S, T \subseteq N$ containing $x$, player $x$ weakly prefers $T$ to $S$ ($S \preceq_x T$) if
- $|S \cap E_x| > |T \cap E_x|$, or
- $|S \cap E_x| = |T \cap E_x|$ and $|S \cap F_x| \le |T \cap F_x|$.

Strict preference $S \prec_x T$ holds if $|S \cap E_x| > |T \cap E_x|$, or ($|S \cap E_x| = |T \cap E_x|$ and $|S \cap F_x| < |T \cap F_x|$).

A partition $\Pi$ of $N$ is *strictly core stable* (SCS) if no nonempty coalition $C \subseteq N$ *weakly blocks* $\Pi$, i.e., there is no nonempty $C \subseteq N$ such that $\Pi(x) \preceq_x C$ for all $x \in C$ and $\Pi(x^*) \prec_{x^*} C$ for at least one $x^* \in C$. (Here $\Pi(x)$ denotes the unique part of $\Pi$ containing $x$.)

**Proposition 0 (Undirected Clique Reformulation).** *Let $G = (N, E)$ be the undirected mutual-friendship graph of $D = (N, A)$, with $\{x, y\} \in E \iff (x, y) \in A \land (y, x) \in A$. A partition $\Pi$ of $N$ is strictly core stable for $D$ if and only if every part $P \in \Pi$ is a clique in $G$ and no nonempty clique $C$ of $G$ satisfies $|C| \ge |\Pi(x)|$ for all $x \in C$ and $|C| > |\Pi(x^*)|$ for some $x^* \in C$.*

*Proof.* ($\Rightarrow$) If some $P \in \Pi$ is not a clique of $G$, there exist distinct $x, y \in P$ with $\{x, y\} \notin E$. By swapping $x, y$ if needed, assume $(x, y) \notin A$, so $y \in E_x$. Then $|P \cap E_x| \ge 1 > 0 = |\{x\} \cap E_x|$, so $\{x\}$ strictly (hence weakly) blocks $\Pi$, a contradiction. Thus every part of $\Pi$ is a clique of $G$, giving $|\Pi(x) \cap E_x| = 0$ and $|\Pi(x) \cap F_x| = |\Pi(x)| - 1$ for every $x \in N$. Consequently, for any clique $C$ of $G$ and any $x \in C$, we have $\Pi(x) \preceq_x C \iff |\Pi(x)| \le |C|$ and $\Pi(x) \prec_x C \iff |\Pi(x)| < |C|$. Hence no clique weakly blocks $\Pi$.

($\Leftarrow$) Suppose every part of $\Pi$ is a clique of $G$ and no clique weakly blocks $\Pi$. Let $C \subseteq N$ be any nonempty non-clique of $G$. Then there exist distinct $x, y \in C$ with $\{x, y\} \notin E$; assuming wlog $(x, y) \notin A$, we have $|C \cap E_x| \ge 1 > 0 = |\Pi(x) \cap E_x|$, so $C \prec_x \Pi(x)$, and $C$ cannot weakly block $\Pi$. $\square$

The empty instance $N = \emptyset$ trivially admits $\Pi = \emptyset$. For any undirected graph $G = (V, E)$, write `SCSE(G)` for the condition that $G$ admits a clique partition $\Pi$ satisfying Proposition 0. In the lower bound we construct an undirected graph $G$ (equivalently, the symmetric directed graph $D$).

For a graph $H$ and $v \in V(H)$, write $\omega(H)$ for the clique number of $H$ and $\omega_H(v)$ for the maximum size of a clique in $H$ containing $v$.

---

## 2. Upper Bound: `SCSE` $\in \Delta_2^p = \mathsf{P}^{\mathsf{NP}}$

(Previously observed in Durand–Erlacher–Vistisen–Simola 2025, `arXiv:2502.13703v1`, Lemma `lem:SCE_Partition` and l. 1136; proved self-contained below.)

Given a nonempty undirected graph $G = (V, E)$, define its *canonical peeling sequence* $(G_i, k_i, U_i)_{i=1}^r$ inductively: set $G_1 := G$, and while $V(G_i) \neq \emptyset$, let
$$k_i := \omega(G_i), \qquad U_i := \{v \in V(G_i) : \omega_{G_i}(v) = k_i\}, \qquad G_{i+1} := G_i[V(G_i) \setminus U_i].$$
Each $U_i$ is nonempty, so $1 \le r \le |V|$ and $U_1, \dots, U_r$ partition $V$. Moreover, $k_1 > k_2 > \dots > k_r \ge 1$: any clique in $G_{i+1}$ is a clique in $G_i$ disjoint from $U_i$, so its size cannot equal $k_i = \omega(G_i)$ and thus is at most $k_i - 1$.

**Theorem 1 (Canonical Clique-Number Peeling Theorem).** *A clique partition $\Pi$ of $G$ is strictly core stable if and only if for every $i \in \{1, \dots, r\}$ and every $v \in U_i$, we have $\Pi(v) \subseteq U_i$ and $|\Pi(v)| = k_i$. Consequently:*
1. *(Unique Size Vector) Every SCS partition of $G$ assigns the same coalition size $k_i$ to every $v \in U_i$.*
2. *`SCSE(G)` holds if and only if for every $i \in \{1, \dots, r\}$, the induced subgraph $G[U_i]$ admits a partition into vertex-disjoint $k_i$-cliques.*
3. *`SCSE` $\in \Delta_2^p = \mathsf{P}^{\mathsf{NP}}$.*

*Proof.* ($\Rightarrow$) Let $\Pi$ be an SCS clique partition of $G$. We prove by induction on $i = 1, \dots, r$ that every $v \in U_i$ satisfies $\Pi(v) \subseteq U_i$ and $|\Pi(v)| = k_i$. By the induction hypothesis, all vertices of $U_1 \cup \dots \cup U_{i-1}$ belong to parts of $\Pi$ contained in $U_1 \cup \dots \cup U_{i-1}$. Hence every part $P \in \Pi$ intersecting $V(G_i)$ satisfies $P \subseteq V(G_i)$, so $|P| \le \omega(G_i) = k_i$. Take any $v \in U_i$, and let $C \subseteq V(G_i)$ be a $k_i$-clique containing $v$. For every $u \in C$, we have $|\Pi(u)| \le k_i = |C|$. If $|\Pi(v)| < k_i$, then $C$ weakly blocks $\Pi$, a contradiction. Therefore $|\Pi(v)| = k_i$. Since $\Pi(v)$ is a $k_i$-clique inside $G_i$, every $u \in \Pi(v)$ satisfies $\omega_{G_i}(u) = k_i$, so $\Pi(v) \subseteq U_i$.

($\Leftarrow$) Suppose every $v \in U_i$ satisfies $\Pi(v) \subseteq U_i$ and $|\Pi(v)| = k_i$. Let $C$ be any nonempty clique of $G$, and let $i \in \{1, \dots, r\}$ be the smallest index such that $C \cap U_i \neq \emptyset$. Then $C \subseteq V(G_i)$, so $|C| \le \omega(G_i) = k_i$. Suppose for contradiction that $C$ weakly blocks $\Pi$: then $|C| \ge |\Pi(x)|$ for all $x \in C$ and $|C| > |\Pi(x^*)|$ for some $x^* \in C$. Picking any $u \in C \cap U_i$ gives $k_i = |\Pi(u)| \le |C| \le k_i$, so $|C| = k_i$. Thus $C$ is a $k_i$-clique in $G_i$ containing $x^* \in V(G_i)$, which forces $\omega_{G_i}(x^*) = k_i$ and hence $x^* \in U_i$. Then $|\Pi(x^*)| = k_i = |C|$, contradicting $|C| > |\Pi(x^*)|$.

Items (1) and (2) follow immediately. For (3), consider the two $\mathsf{NP}$ languages
$$\mathsf{CLIQUE} = \{(H, k) : \omega(H) \ge k\}, \qquad \mathsf{CLIQUE\text{-}PART} = \{(H, k) : V(H) \text{ partitions into } k\text{-cliques}\}.$$
(For `CLIQUE-PART`, a certificate is a partition of $V(H)$ into $|V(H)|/k$ cliques of size $k$, verifiable in polynomial time.) In each round $i = 1, \dots, r$, a deterministic polynomial-time oracle machine determines $k_i = \omega(G_i)$ using at most $|V|$ adaptive queries to `CLIQUE`, determines $U_i$ by querying `(G_i[N_{G_i}(v)], k_i - 1) ∈ CLIQUE` once per $v \in V(G_i)$ (for $k_i = 1$, $U_i = V(G_i)$ directly), and queries `(G[U_i], k_i) ∈ CLIQUE-PART`. It rejects if any `CLIQUE-PART` query returns NO and accepts once $V(G_i) = \emptyset$. At most $r(2|V| + 1) \le |V|(2|V| + 1)$ queries are made in total. Since both `CLIQUE` and `CLIQUE-PART` reduce in polynomial time to `SAT`, `SCSE` $\in \mathsf{P}^{\mathsf{NP}} = \Delta_2^p$. $\square$

*(Remark: As a sanity check, on a path $P_n$ ($n \ge 2$) or cycle $C_n$ ($n \ge 4$), $k_1 = 2$ and $U_1 = V$, so `SCSE` holds iff a perfect matching exists, i.e., iff $n$ is even, matching Woeginger l. 566.)*

---

## 3. Source Problem: `SNSAT` Is $\Delta_2^p$-Complete

Recall the sequentially nested satisfiability problem `SNSAT` (Laroussinie, Markey, and Schnoebelen, *CONCUR 2001*, LNCS **2154**:479–493; *Inf. Comput.* 2003; related $\Delta_2^p$-complete optimization problems appear in Krentel 1988 and Papadimitriou 1994, Ch. 17; Lemma 1 below is proved completely self-contained):

- **Input:** A sequence of $L \ge 1$ Boolean 3-CNF formulas $\Phi_1(Z_1), \Phi_2(x_1; Z_2), \dots, \Phi_L(x_1, \dots, x_{L-1}; Z_L)$ over pairwise disjoint finite sets of existential variables $Z_1, \dots, Z_L$, where each clause of $\Phi_t$ is a disjunction of at most $3$ literals over $\{x_1, \dots, x_{t-1}\} \cup Z_t$.
- **Semantics:** Inductively for $t = 1, \dots, L$, set
  $$x_t := \begin{cases} 1 & \text{if } \exists \alpha_t : Z_t \to \{0,1\} \text{ with } \Phi_t(x_1, \dots, x_{t-1}; \alpha_t) = 1, \\ 0 & \text{otherwise.} \end{cases}$$
- **Question:** Is $x_L = 1$?

**Lemma 1 (`SNSAT` is $\Delta_2^p$-complete).** *`SNSAT` is $\Delta_2^p$-complete under deterministic polynomial-time many-one reductions.*

*Proof.* Membership in $\mathsf{P}^{\mathsf{NP}}$ is immediate by computing $x_1, \dots, x_L$ sequentially with one `NP` query per step. For hardness, let $A \in \mathsf{P}^{\mathsf{NP}}$, decided by a deterministic Turing machine $M$ running in time $p(|w|) \ge 1$ with an oracle for `3-SAT` (with every query formula of size at most $p(|w|)$). Let $q := p(|w|)$; pad each run so $M$ makes exactly $q$ queries $\psi_1, \dots, \psi_q$ (padding with trivial unsatisfiable queries if needed), and append a final $(q+1)$-st query $\psi_{q+1}$ equal to the constant-true formula $(z_{\mathrm{acc}})$ if $M$ accepts $w$ after answers $(x_1, \dots, x_q)$ and the constant-false formula $(z_{\mathrm{acc}}) \wedge (\neg z_{\mathrm{acc}})$ if $M$ rejects. Thus $w \in A \iff x_{q+1} = 1$.

For each $t \in \{1, \dots, q+1\}$, the deterministic polynomial-time function mapping $(w, x_1, \dots, x_{t-1})$ to the $t$-th query $\psi_t$ (encoded as a binary string of length $O(p(|w|))$) compiles via standard Cook–Levin / Tseitin transformation into a 3-CNF formula $\mathrm{Sim}_t(x_1, \dots, x_{t-1}; W_t, Q_t)$ of size $\mathrm{poly}(|w|)$ such that for every Boolean tuple $(x_1, \dots, x_{t-1}) \in \{0,1\}^{t-1}$, there is a unique pair $(W_t, Q_t)$ satisfying $\mathrm{Sim}_t$, and $Q_t$ encodes the 3-CNF query $\psi_t$. Let $\mathrm{Eval}_t(Q_t, A_t; E_t)$ be the standard $\mathrm{poly}(|w|)$-size Tseitin 3-CNF encoding of a universal circuit verifying that assignment $A_t$ satisfies every encoded 3-clause of $Q_t$. Setting $Z_t := W_t \sqcup Q_t \sqcup A_t \sqcup E_t$ (with fresh disjoint copies for each $t$) and $\Phi_t(x_1, \dots, x_{t-1}; Z_t) := \mathrm{Sim}_t(x_1, \dots, x_{t-1}; W_t, Q_t) \wedge \mathrm{Eval}_t(Q_t, A_t; E_t)$, we have
$$\exists Z_t\, \Phi_t(x_1, \dots, x_{t-1}; Z_t) \;\iff\; \psi_t(w, x_1, \dots, x_{t-1}) \in \mathsf{3\text{-}SAT}$$
for every $(x_1, \dots, x_{t-1}) \in \{0,1\}^{t-1}$. Setting $L := q + 1$, the resulting `SNSAT` instance has size $\mathrm{poly}(|w|)$, is computable in deterministic polynomial time, and satisfies $x_L = 1 \iff w \in A$. $\square$

---

## 4. Core Gadgets for the Lower Bound

### 4.1 Weighted 3-Coloring Blow-Up $H_3(G_0, w)$

Given a finite simple undirected graph $G_0 = (V_0, E_0)$ and a positive integer weight function $w : V_0 \to \mathbb{Z}_{\ge 1}$, define the undirected graph $H_3(G_0, w)$ as follows:
- For each $u \in V_0$ and each color $c \in \{0, 1, 2\}$, create a set (block) $\mathrm{rep}(u, c)$ of $w(u)$ distinct vertices, all pairwise disjoint.
- Inside each block $\mathrm{rep}(u, c)$, add all edges (making it a $w(u)$-clique).
- For any two **distinct** vertices $u \neq u' \in V_0$ and any $c_1, c_2 \in \{0, 1, 2\}$, connect every vertex of $\mathrm{rep}(u, c_1)$ to every vertex of $\mathrm{rep}(u', c_2)$ if and only if either $\{u, u'\} \notin E_0$ or $c_1 \neq c_2$.
- For any $u \in V_0$ and $c_1 \neq c_2$, add **no** edges between $\mathrm{rep}(u, c_1)$ and $\mathrm{rep}(u, c_2)$.

**Lemma 2 (Weighted $H_3$ Lemma).** *Let $W(S) := \sum_{u \in S} w(u)$ for $S \subseteq V_0$.*
1. *For every clique $C$ of $H_3(G_0, w)$, each $u \in V_0$ has at most one color $c(u) \in \{0, 1, 2\}$ with $C \cap \mathrm{rep}(u, c(u)) \neq \emptyset$. Setting $S(C) := \{u \in V_0 : \exists c,\, C \cap \mathrm{rep}(u, c) \neq \emptyset\}$, the map $u \mapsto c(u)$ is a proper 3-coloring of $G_0[S(C)]$, and $|C| \le W(S(C))$.*
2. *If $\chi : V_0 \to \{0, 1, 2\}$ is a proper 3-coloring of $G_0$, then for each shift $r \in \{0, 1, 2\}$, the set*
   $$C_r := \bigcup_{u \in V_0} \mathrm{rep}(u, (\chi(u) + r) \bmod 3)$$
   *is a clique of size $W(V_0)$, and $C_0, C_1, C_2$ partition $V(H_3(G_0, w))$ into three disjoint $W(V_0)$-cliques.*
3. *Consequently, $\omega(H_3(G_0, w)) = W(V_0)$ if and only if $G_0$ is 3-colorable; when $G_0$ is 3-colorable, every vertex lies in a $W(V_0)$-clique and $H_3(G_0, w)$ partitions into three disjoint $W(V_0)$-cliques.*

*Proof.* (1) If $C$ met both $\mathrm{rep}(u, c_1)$ and $\mathrm{rep}(u, c_2)$ with $c_1 \neq c_2$, those two blocks have no edge between them, contradicting that $C$ is a clique. For distinct $u, u' \in S(C)$ with $\{u, u'\} \in E_0$, there are no edges between $\mathrm{rep}(u, c)$ and $\mathrm{rep}(u', c)$, so $c(u) \neq c(u')$. Thus $c$ properly 3-colors $G_0[S(C)]$, and $|C| = \sum_{u \in S(C)} |C \cap \mathrm{rep}(u, c(u))| \le W(S(C))$.

(2) For any distinct $u, u' \in V_0$ with $\{u, u'\} \in E_0$, we have $\chi(u) \neq \chi(u')$, so $(\chi(u) + r) \bmod 3 \neq (\chi(u') + r) \bmod 3$. Hence every pair of vertices in $C_r$ is adjacent, $|C_r| = \sum_{u \in V_0} w(u) = W(V_0)$, and as $r$ ranges over $\{0, 1, 2\}$, $(\chi(u) + r) \bmod 3$ hits each color in $\{0, 1, 2\}$ exactly once per $u \in V_0$.

(3) Immediate from (1) and (2): if $\omega(H_3(G_0, w)) = W(V_0)$, a maximum clique $C$ has $|C| = W(V_0) \le W(S(C)) \le W(V_0)$, forcing $S(C) = V_0$ (since every $w(u) \ge 1$), so $G_0$ is 3-colorable. $\square$

### 4.2 Garey–Johnson 3-Vertex OR-Triangle and Clause Gadget

Fix a palette triangle $\{T, F, B\}$ in $G_0$ with edges $\{T, F\}, \{T, B\}, \{F, B\}$. In any proper 3-coloring $\chi$ of $G_0$, we may permute the color names so that $\chi(T) = 0$ (true), $\chi(F) = 1$ (false), and $\chi(B) = 2$ (base).

For two existing vertices $x, y$ that are constrained to take colors in $\{0, 1\}$, an *OR-triangle* $\mathrm{OR}(x, y \to d)$ adds three fresh vertices $a, b, d$ with edges
$$\{a, b\},\; \{a, d\},\; \{b, d\},\; \{a, x\},\; \{b, y\},\; \{d, B\}.$$

**Lemma 3 (OR-Triangle Lemma).** *Assume $\chi(T) = 0, \chi(F) = 1, \chi(B) = 2$ and $\chi(x), \chi(y) \in \{0, 1\}$.*
1. *(Soundness) In every proper 3-coloring extending $\chi$, we have $\chi(d) \in \{0, 1\}$; moreover, if $\chi(x) = \chi(y) = 1$, then $\chi(d) = 1$.*
2. *(Completeness) If at least one of $\chi(x), \chi(y)$ equals $0$, then $\chi$ extends to $\{a, b, d\}$ with $\chi(d) = 0$. Moreover, if $\chi(x) = \chi(y) = 1$, then $\chi$ extends to $\{a, b, d\}$ with $\chi(d) = 1$.*

*Proof.* (1) Edge $\{d, B\}$ forces $\chi(d) \in \{0, 1\}$. If $\chi(x) = \chi(y) = 1$, then $\{a, x\}$ and $\{b, y\}$ force $\chi(a), \chi(b) \in \{0, 2\}$; edge $\{a, b\}$ forces $\{\chi(a), \chi(b)\} = \{0, 2\}$; and edges $\{a, d\}, \{b, d\}$ force $\chi(d) = 1$.

(2) Direct check of all four cases for $(\chi(x), \chi(y))$:
- $(0, 1) \mapsto (\chi(a), \chi(b), \chi(d)) = (1, 2, 0)$.
- $(1, 0) \mapsto (\chi(a), \chi(b), \chi(d)) = (2, 1, 0)$.
- $(0, 0) \mapsto (\chi(a), \chi(b), \chi(d)) = (2, 1, 0)$.
- $(1, 1) \mapsto (\chi(a), \chi(b), \chi(d)) = (0, 2, 1)$.

In every case, $\chi(a), \chi(b), \chi(d)$ are pairwise distinct, $\chi(a) \neq \chi(x)$, $\chi(b) \neq \chi(y)$, and $\chi(d) \neq 2 = \chi(B)$. $\square$

Given a sequence of literal vertices $\ell_1, \dots, \ell_k, s$ ($k \ge 0$), all adjacent to $B$, define the *clause gadget* $\mathrm{Cl}(\ell_1, \dots, \ell_k; s)$ as follows:
- If $k = 0$ (empty clause): add edge $\{s, F\}$.
- If $k \ge 1$: set $d_0 := \ell_1$; for $i = 1, \dots, k - 1$, attach $\mathrm{OR}(d_{i-1}, \ell_{i+1} \to d_i)$; finally attach $\mathrm{OR}(d_{k-1}, s \to d_k)$ and add edge $\{d_k, F\}$.

**Corollary 1 (Clause Gadget).** *Assume $\chi(T)=0, \chi(F)=1, \chi(B)=2$ and $\chi(\ell_1), \dots, \chi(\ell_k), \chi(s) \in \{0, 1\}$.*
1. *If $\chi(s) = 1$, then $\chi$ extends to $\mathrm{Cl}(\ell_1, \dots, \ell_k; s)$ if and only if $k \ge 1$ and $\chi(\ell_i) = 0$ for at least one $i \in \{1, \dots, k\}$.*
2. *If $\chi(s) = 0$ (for any $k \ge 0$), then $\chi$ extends to $\mathrm{Cl}(\ell_1, \dots, \ell_k; s)$ regardless of $(\chi(\ell_1), \dots, \chi(\ell_k)) \in \{0, 1\}^k$.*

*Proof.* For $k = 0$: edge $\{s, F\}$ is satisfied iff $\chi(s) = 0$. For $k \ge 1$: edge $\{d_k, F\}$ and $\{d_k, B\}$ force $\chi(d_k) = 0$.
- (1) Suppose $\chi(s) = 1$. If $\chi(\ell_1) = \dots = \chi(\ell_k) = 1$, induction using Lemma 3(1) gives $\chi(d_i) = 1$ for all $i = 0, \dots, k$, contradicting $\chi(d_k) = 0$. Conversely, if some $\chi(\ell_p) = 0$, color each $i < p - 1$ with $\chi(d_i) = 0$ if $\chi(d_{i-1}) = 0$ or $\chi(\ell_{i+1}) = 0$, else $1$ (valid by Lemma 3(2)); then $\chi(d_{p-1}) = 0$ (if $p = 1$, $d_0 = \ell_1$ already has color $0$, and if $p \ge 2$, the $(p-1)$-st OR-triangle takes input $\ell_p$ of color $0$, so Lemma 3(2) yields $\chi(d_{p-1}) = 0$), and for all $i \ge p$ (including $i = k$), input $d_{i-1}$ has color $0$, so Lemma 3(2) yields $\chi(d_i) = 0$, giving $\chi(d_k) = 0$.
- (2) Suppose $\chi(s) = 0$. For $i = 1, \dots, k - 1$, apply Lemma 3(2) to set $\chi(d_i) = 0$ if at least one of $d_{i-1}, \ell_{i+1}$ has color $0$, and $\chi(d_i) = 1$ if both have color $1$. At step $i = k$, since $\chi(s) = 0$, Lemma 3(2) sets $\chi(d_k) = 0$. $\square$

*(Preprocessing: Before constructing `Main(t)`, drop every tautological clause of $\Phi_t$ containing both a variable and its negation, and deduplicate repeated literals within each clause. If an empty clause remains ($k = 0$), $\mathrm{Cl}(; s_t)$ consists of the single edge $\{s_t, F_t\}$, which forbids $\chi(s_t) = 1$ and allows $\chi(s_t) = 0$, so both (1) and (2) hold verbatim.)*

### 4.3 Relay Gadget `Relay(j, t)`

For each pair $(j, t)$ with $1 \le j < t \le L$, we construct a signal-duplicating relay gadget `Relay(j, t)` that takes two existing 3-colored input block triples `w_in[c]` (size $2$) and `u_in[c]` (size $1$ if $t = j + 1$, else $2$), for $c \in \{0, 1, 2\}$, where in exact invariant **exactly one** of `w_in` (when $x_j = 0$) or `u_in` (when $x_j = 1$) survives — except at $t = j + 1$ when $x_j = 0$, in which case both `w_in = v_j` (size $2$) and the fresh dummy `u_in = d_j` (size $1$) survive!

Given a positive integer palette size $W_{B,j,t}$, `Relay(j, t)` owns the following fresh pairwise disjoint vertex blocks for each $c \in \{0, 1, 2\}$:
- a palette block $P_{j,t}^{(c)}$ of size $W_{B,j,t}$,
- output blocks $z_{j,t}[c]$ of size $4$, $w_{j,t}[c]$ of size $2$, $y_{j,t}[c]$ of size $4$, $u_{j,t}[c]$ of size $2$, and
- (if $t = j + 1$ only) a dummy input block $d_j[c]$ of size $1$.

For each $c \in \{0, 1, 2\}$, let `w_in[c]` be $v_j[c]$ if $t = j + 1$, else $w_{j,t-1}[c]$; let `u_in[c]` be $d_j[c]$ if $t = j + 1$, else $u_{j,t-1}[c]$. Form two cliques in copy $c$:
$$S_{j,t}^{(c)} := P_{j,t}^{(c)} \cup w_{\mathrm{in}}[c] \cup y_{j,t}[c] \cup u_{j,t}[c], \qquad {S'}_{j,t}^{(c)} := P_{j,t}^{(c)} \cup u_{\mathrm{in}}[c] \cup z_{j,t}[c] \cup w_{j,t}[c].$$
Add **no** edges between $S_{j,t}^{(c)} \setminus P_{j,t}^{(c)}$ and ${S'}_{j,t}^{(c)} \setminus P_{j,t}^{(c)}$, and **no** edges between distinct copies $c_1 \neq c_2$.

Notice the exact weight comparison:
- If $x_j = 0$ (`w_in[c]` alive of size $2$; `u_in[c]` either alive of size $1$ if $t = j+1$, or already removed if $t > j+1$):
  $$|S_{j,t}^{(c)} \cap A| = W_{B,j,t} + 2 + 4 + 2 = W_{B,j,t} + 8, \qquad |{S'}_{j,t}^{(c)} \cap A| = W_{B,j,t} + \varepsilon + 4 + 2 \le W_{B,j,t} + 7,$$
  where $\varepsilon = 1$ if $t = j+1$ and $\varepsilon = 0$ if $t > j+1$. Thus $S_{j,t}^{(c)} \cap A$ is strictly larger: peeling removes $P_{j,t}^{(c)}, w_{\mathrm{in}}[c], y_{j,t}[c], u_{j,t}[c]$, and leaves $z_{j,t}[c], w_{j,t}[c]$ (and $d_j[c]$ if $t = j+1$) alive!
- If $x_j = 1$ (`w_in[c]` already removed; `u_in[c]` alive of size $1$ if $t = j+1$, else $2$):
  $$|S_{j,t}^{(c)} \cap A| = W_{B,j,t} + 0 + 4 + 2 = W_{B,j,t} + 6, \qquad |{S'}_{j,t}^{(c)} \cap A| = W_{B,j,t} + \delta + 4 + 2 = W_{B,j,t} + 6 + \delta,$$
  where $\delta = 1$ if $t = j+1$ and $\delta = 2$ if $t > j+1$. Thus ${S'}_{j,t}^{(c)} \cap A$ is strictly larger: peeling removes $P_{j,t}^{(c)}, u_{\mathrm{in}}[c], z_{j,t}[c], w_{j,t}[c]$, and leaves $y_{j,t}[c], u_{j,t}[c]$ alive!

Note the crucial feature: `Relay(j, t)` **never requires a triangle between copies $0, 1, 2$**, because the three copies are completely vertex-disjoint and non-adjacent! Moreover, every vertex of $P_{j,t}^{(c)}$ has neighbors *only* inside $S_{j,t}^{(c)} \cup {S'}_{j,t}^{(c)}$, so no clique meeting $P_{j,t}^{(c)}$ can contain any vertex outside $S_{j,t}^{(c)} \cup {S'}_{j,t}^{(c)}$.

---

## 5. Full Polynomial-Time Reduction `SNSAT` $\le_m^p$ `SCSE`

Given an `SNSAT` instance $(\Phi_1, \dots, \Phi_L)$ ($L \ge 1$) with preprocessed 3-CNF formulas $\Phi_t(x_1, \dots, x_{t-1}; Z_t)$ (tautological clauses removed, duplicate literals inside each clause removed):

### 5.1 Layer Ordering and `Main(t)` Graph $G_t$

Order the $M := L + \binom{L}{2}$ layers as $\mathcal{L}_1, \dots, \mathcal{L}_M$: for $t = 1, \dots, L$, list
$$\mathrm{Relay}(1, t),\; \mathrm{Relay}(2, t),\; \dots,\; \mathrm{Relay}(t - 1, t),\; \mathrm{Main}(t).$$

For each $t \in \{1, \dots, L\}$, build the base graph $G_t = (V_t, E_t)$ as follows:
1. **Palette, bypass, and output:** vertices $T_t, F_t, B_t, s_t, v_t$, with edges
   $$\{T_t, F_t\},\; \{T_t, B_t\},\; \{F_t, B_t\},\; \{s_t, B_t\},\; \{v_t, F_t\},\; \{v_t, B_t\},\; \{v_t, s_t\}.$$
2. **Prior-level inputs ($1 \le j < t$):** vertices $a_{t,j}, \bar{a}_{t,j}, z_{j,t}^{\mathrm{in}}, y_{j,t}^{\mathrm{in}}$, with edges
   $$\{a_{t,j}, B_t\},\; \{\bar{a}_{t,j}, B_t\},\; \{a_{t,j}, \bar{a}_{t,j}\},\; \{z_{j,t}^{\mathrm{in}}, F_t\},\; \{z_{j,t}^{\mathrm{in}}, B_t\},\; \{z_{j,t}^{\mathrm{in}}, a_{t,j}\},\; \{y_{j,t}^{\mathrm{in}}, F_t\},\; \{y_{j,t}^{\mathrm{in}}, B_t\},\; \{y_{j,t}^{\mathrm{in}}, \bar{a}_{t,j}\}.$$
   Here $a_{t,j}$ represents the positive literal $x_j$ and $\bar{a}_{t,j}$ represents $\neg x_j$.
3. **Local existential variables ($z \in Z_t$):** vertices $\ell_z, \bar{\ell}_z$, with edges $\{\ell_z, B_t\}, \{\bar{\ell}_z, B_t\}, \{\ell_z, \bar{\ell}_z\}$.
4. **Clauses ($C \in \Phi_t$):** let $\ell_1, \dots, \ell_k$ ($0 \le k \le 3$) be the literal vertices of $C$ (using $a_{t,j}, \bar{a}_{t,j}$ for $x_j, \neg x_j$ and $\ell_z, \bar{\ell}_z$ for $z, \neg z$), and attach a fresh copy of $\mathrm{Cl}(\ell_1, \dots, \ell_k; s_t)$.

Let $V_t^{\mathrm{own}} := V_t \setminus \{z_{j,t}^{\mathrm{in}}, y_{j,t}^{\mathrm{in}} : 1 \le j < t\}$, and let $n_t := |V_t^{\mathrm{own}} \setminus \{v_t\}| \ge 4$ (since $\{T_t, F_t, B_t, s_t\} \subseteq V_t^{\mathrm{own}} \setminus \{v_t\}$).

### 5.2 Backward Additive Weight Assignment

Define $K_{M+1} := 10$. For $q = M, M-1, \dots, 1$, assign weights and target clique numbers $k^+(\mathcal{L}_q), k^-(\mathcal{L}_q)$ from $K_{q+1}$:
- If $\mathcal{L}_q = \mathrm{Relay}(j, t)$:
  $$W_{B,j,t} := K_{q+1} + 1, \qquad k^+(\mathcal{L}_q) := W_{B,j,t} + 8, \qquad k^-(\mathcal{L}_q) := W_{B,j,t} + \begin{cases} 7 & \text{if } t = j + 1, \\ 8 & \text{if } t > j + 1, \end{cases}$$
  and set $K_q := k^+(\mathcal{L}_q)$.
- If $\mathcal{L}_q = \mathrm{Main}(t)$:
  $$W_{m,t} := \max\!\left(3,\; \left\lfloor \frac{K_{q+1} - 4(t - 1)}{n_t} \right\rfloor + 2\right),$$
  $$k^+(\mathcal{L}_q) := n_t W_{m,t} + 4(t - 1) + 2, \qquad k^-(\mathcal{L}_q) := n_t W_{m,t} + 4(t - 1),$$
  and set $K_q := k^+(\mathcal{L}_q)$.

**Arithmetic check.**
1. For every `Relay(j, t)`: $k^-(\mathcal{L}_q) \ge W_{B,j,t} + 7 = K_{q+1} + 8 > K_{q+1}$, and $K_q = K_{q+1} + 9 > K_{q+1}$.
2. For every `Main(t)`: write $K_{q+1} - 4(t-1) = d n_t + r$ with $0 \le r < n_t$ ($d \in \mathbb{Z}$). Then $W_{m,t} \ge d + 2$, so
   $$k^-(\mathcal{L}_q) = n_t W_{m,t} + 4(t - 1) \ge (d + 2) n_t + 4(t - 1) = K_{q+1} - r + 2 n_t > K_{q+1} + n_t > K_{q+1}.$$
   Also $k^-(\mathcal{L}_q) \ge 3 n_t + 4(t - 1) \ge 12 + 4(t - 1) > 4(t - 1)$ (since $W_{m,t} \ge 3$ and $n_t \ge 4$), $W_{m,t} \ge 3 > 2$, and $k^+(\mathcal{L}_q) = k^-(\mathcal{L}_q) + 2 > K_{q+1}$.
   Thus $K_1 > K_2 > \dots > K_M > K_{M+1} = 10$ strictly!
3. Size bound: for every `Main(t)`, if $W_{m,t} = 3$ then $k^+(\mathcal{L}_q) = 3 n_t + 4(t-1) + 2 < K_{q+1} + 3 n_t + 4(t-1) + 2$; otherwise $W_{m,t} = d + 2$, so $k^+(\mathcal{L}_q) \le K_{q+1} + 2 n_t + 2$. Hence
   $$K_1 \le 10 + 9 \binom{L}{2} + \sum_{t=1}^L \bigl(3 n_t + 4(t - 1) + 2\bigr).$$

### 5.3 Assembling the Graph $G$

Build $G$ in forward order $q = 1, \dots, M$:
1. For $\mathcal{L}_q = \mathrm{Relay}(j, t)$: add the owned vertices and edges of `Relay(j, t)` using the already-created blocks `w_in` ($v_j$ if $t = j+1$, else $w_{j,t-1}$) and `u_in` ($d_j$ if $t = j+1$, else $u_{j,t-1}$) and palette size $W_{B,j,t}$.
2. For $\mathcal{L}_q = \mathrm{Main}(t)$: build $H_3(G_t, w_t)$ with $w_t(v_t) = 2$, $w_t(u) = W_{m,t}$ for all $u \in V_t^{\mathrm{own}} \setminus \{v_t\}$, and **reusing** the already-created blocks $z_{j,t}[c]$ and $y_{j,t}[c]$ (each of size $4$) as $\mathrm{rep}_t(z_{j,t}^{\mathrm{in}}, c)$ and $\mathrm{rep}_t(y_{j,t}^{\mathrm{in}}, c)$ for every $1 \le j < t$ and $c \in \{0, 1, 2\}$. *(Do not add edges between $z_{j,t}[c_1]$ and $y_{j,t}[c_2]$ for any $c_1, c_2$.)*
3. **Final detector:** add one fresh vertex $p_{\mathrm{final}}$ and a single edge connecting $p_{\mathrm{final}}$ to one chosen vertex $v_L^{(0,0)} \in \mathrm{rep}_L(v_L, 0)$.

Note: in step 2, for each $j < t$, $z_{j,t}[c]$ and $y_{j,t}[c]$ are **excluded** from the `Main(t)` edge rule between each other (i.e., zero edges are added between $z_{j,t}[c_1]$ and $y_{j,t}[c_2]$ for all $c_1, c_2 \in \{0, 1, 2\}$, even when $c_1 \neq c_2$). This exclusion is **essential** for layer isolation (Lemma 4(3)): at an earlier relay $\mathrm{Relay}(j, t)$ with $j < j' < t$, both $z_{j',t}$ and $y_{j',t}$ are still present in $G[A_q]$, and excluding edges between them ensures no clique can take both branches simultaneously alongside `Main(t)` (which would otherwise exceed $K_{q+1}$). Also, the internal edges of $z_{j,t}[c]$ and $y_{j,t}[c]$ are already cliques of size $4$, matching $H_3$.

**Polynomial size and construction time.** Let $V_{\mathrm{tot}} = \sum_{t=1}^L |Z_t|$ and $C_{\mathrm{tot}} = \sum_{t=1}^L |\Phi_t|$. Then $\sum_{t=1}^L n_t = O(L^2 + V_{\mathrm{tot}} + C_{\mathrm{tot}})$, so $K_1 = O(L^2 + V_{\mathrm{tot}} + C_{\mathrm{tot}})$. Each `Relay(j, t)` owns $3(W_{B,j,t} + 12 + \mathbf{1}_{t=j+1}) = O(K_1)$ vertices, and each `Main(t)` owns $3(n_t W_{m,t} + 2) = O(K_1)$ vertices. Across $M = L + \binom{L}{2} = O(L^2)$ layers (plus $p_{\mathrm{final}}$),
$$|V(G)| = O\bigl(L^2 (L^2 + V_{\mathrm{tot}} + C_{\mathrm{tot}})\bigr),$$
and $G$ is clearly constructed in deterministic polynomial time.

---

## 6. Proof of Correctness

Let $(x_1, \dots, x_L) \in \{0, 1\}^L$ be the unique truth sequence of the `SNSAT` instance. We prove that the first $M$ rounds of canonical clique-number peeling on $G$ peel the layers in the exact order $\mathcal{L}_1, \dots, \mathcal{L}_M$, with the following inductive invariant $I(q)$ holding immediately before round $q$ ($1 \le q \le M + 1$):

**Invariant $I(q)$.** Let $A_q \subseteq V(G)$ be the set of vertices still alive after rounds $1, \dots, q - 1$ (with $A_1 = V(G)$). Then $A_q$ is the exact union of:
1. All vertices owned by $\mathcal{L}_q, \mathcal{L}_{q+1}, \dots, \mathcal{L}_M$, together with $p_{\mathrm{final}}$.
2. For every $j \in \{1, \dots, L\}$ such that `Main(j)` precedes $\mathcal{L}_q$:
   - Let $t^*(j, q)$ be the largest $t \in \{j, \dots, L\}$ such that `Main(t)` precedes $\mathcal{L}_q$, and let $\tau(j, q)$ be the largest $t \in \{j + 1, \dots, L\}$ such that `Relay(j, t)` precedes $\mathcal{L}_q$ (if any such relay exists).
   - If $t^*(j, q) = j$ and $\tau(j, q)$ does not exist (i.e., `Relay(j, j+1)` has not yet been peeled): all three blocks $v_j[c]$ ($c \in \{0,1,2\}$) are alive iff $x_j = 0$ (and none if $x_j = 1$).
   - If $\tau(j, q)$ exists (equivalently, `Relay(j, j+1)` precedes $\mathcal{L}_q$): all three dummy blocks $d_j[c]$ ($c \in \{0,1,2\}$) are alive iff $x_j = 0$ (and all have been removed iff $x_j = 1$); when $x_j = 0$, $d_j[c]$ has no edges outside ${S'}_{j,j+1}^{(c)}$ and therefore remains alive through round $M + 1$ (becoming an isolated $K_1$ once `Relay(j, j+2)` removes $w_{j,j+1}[c]$ when $j \le L - 2$).
   - If $\tau(j, q)$ exists and equals $t$:
     - if `Main(t)` has NOT yet been peeled (so $\mathcal{L}_q$ lies strictly between `Relay(j, t)` and `Main(t)`, or equals `Main(t)`): for each $c$, $z_{j,t}[c]$ is alive iff $x_j = 0$, and $y_{j,t}[c]$ is alive iff $x_j = 1$.
     - if `Main(t)` HAS been peeled: both $z_{j,t}[c]$ and $y_{j,t}[c]$ have been removed.
     - Regardless of whether `Main(t)` has been peeled: for each $c$, $w_{j,t}[c]$ is alive iff $x_j = 0$, and $u_{j,t}[c]$ is alive iff $x_j = 1$.
   - All other vertices owned by layers $\mathcal{L}_1, \dots, \mathcal{L}_{q-1}$ have been removed.

(For $q = 1$, item (2) is vacuous and $I(1)$ holds trivially.)

### 6.1 Tail Clique Bound (Non-Circular Backward Induction)

To avoid any circularity with the forward induction on $I(q)$, fix the true sequence $x = (x_1, \dots, x_L) \in \{0, 1\}^L$ and define the static vertex subset $S(x) \subseteq V(G)$ obtained by deleting, for every $1 \le j < t \le L$:
- all blocks $y_{j,t}[c], u_{j,t}[c]$ ($c \in \{0, 1, 2\}$) if $x_j = 0$;
- all blocks $z_{j,t}[c], w_{j,t}[c]$ ($c \in \{0, 1, 2\}$), together with $v_j[c]$ and $d_j[c]$ (when $t = j + 1$), if $x_j = 1$.

Notice that by $I(q)$, every surviving set satisfies $A_q \subseteq S(x)$: indeed, $I(q)$ retains only the $x_j$-selected branch among $(z_{j,t}, w_{j,t}, v_j, d_j)$ and $(y_{j,t}, u_{j,t})$ for every already-processed layer (and all vertices of yet-to-be-processed layers).

For each $1 \le q \le M + 1$, define
$$F_q := \{p_{\mathrm{final}}\} \cup \bigcup_{q' \ge q} \mathrm{owned}(\mathcal{L}_{q'}),$$
and let $B_q$ be the union of $F_q$ with the active subset of $S(x) \cap \bigcup_{q' < q} \mathrm{owned}(\mathcal{L}_{q'})$: specifically, for each $1 \le j < t \le L$, include $z_{j,t}$ (if $x_j = 0$) or $y_{j,t}$ (if $x_j = 1$) iff `Main(t)` has index $\ge q$; include $w_{j,t}$ (if $x_j = 0$) or $u_{j,t}$ (if $x_j = 1$) iff $t = L$ or `Relay(j, t+1)` has index $\ge q$; for each $1 \le j < L$, include $d_j$ (when `Relay(j, j+1)` has index $< q$) iff $x_j = 0$ (for all subsequent $q$, up through $M + 1$); and for each $1 \le j \le L$, include $v_j$ (if $x_j = 0$) iff `Main(j)` has index $< q$ and ($j = L$ or `Relay(j, j+1)` has index $\ge q$). Observe that under $I(q)$, we have **$A_q = B_q$**!

**Lemma 4 (Static Tail and Layer-Isolation Bound).** *For every $q \in \{1, \dots, M + 1\}$:*
1. *$\omega(G[B_q]) \le K_q$.*
2. *For $q \le M$, if $C \subseteq B_q$ is a clique containing no vertex of $\mathrm{owned}(\mathcal{L}_q)$, then:*
   - *if $\mathcal{L}_q = \mathrm{Relay}(j, t)$, $|C| \le K_{q+1} < k^-(\mathcal{L}_q)$;*
   - *if $\mathcal{L}_q = \mathrm{Main}(t)$, $|C| \le \max\bigl(K_{q+1},\, 4(t - 1)\bigr) < k^-(\mathcal{L}_q)$.*
3. *For $q \le M$, if $\mathcal{L}_q = \mathrm{Relay}(j, t)$ and $C \subseteq B_q$ is a clique avoiding all three palettes $\bigcup_{c=0}^2 P_{j,t}^{(c)}$, then $|C| \le K_{q+1} < k^-(\mathcal{L}_q)$.*
4. *For $q \le M$, if $\mathcal{L}_q = \mathrm{Main}(t)$ and $C \subseteq B_q$ is a clique meeting both $v_t$ and $B_q \setminus \bigl(\mathrm{owned}(\mathrm{Main}(t)) \cup \bigcup_{j<t} \sigma_{j,t}\bigr)$ (where $\sigma_{j,t} = \bigcup_c z_{j,t}[c]$ if $x_j = 0$, else $\bigcup_c y_{j,t}[c]$), then $|C| \le K_{q+1} < k^-(\mathcal{L}_q)$.*

*Proof.* We prove (1)–(4) simultaneously by backward induction on $q = M + 1, M, \dots, 1$.

*Base case $q = M + 1$:* $B_{M+1}$ consists of $p_{\mathrm{final}}$ (isolated $K_1$), $v_L[c]$ if $x_L = 0$ (forming two isolated $K_2$s and one $P_3$ with $p_{\mathrm{final}}$), and for each $j < L$ either $d_j[c] \cup w_{j,L}[c]$ (if $j = L-1, x_{L-1}=0$, isolated $K_3$), $d_j[c]$ (if $j < L-1, x_j=0$, isolated $K_1$), $w_{j,L}[c]$ (isolated $K_2$), or $u_{j,L}[c]$ (isolated $K_2$). Every component has clique number at most $3 \le 10 = K_{M+1}$.

*Inductive step ($q + 1 \implies q$, for $1 \le q \le M$):* Assume $\omega(G[B_{q+1}]) \le K_{q+1}$. Write $\sigma_{j,t} := \bigcup_c z_{j,t}[c]$ if $x_j = 0$ and $\bigcup_c y_{j,t}[c]$ if $x_j = 1$; $\rho_{j,t} := \bigcup_c w_{j,t}[c]$ if $x_j = 0$ and $\bigcup_c u_{j,t}[c]$ if $x_j = 1$; $\delta_j := \bigcup_c d_j[c]$ if $x_j = 0$ and $\emptyset$ if $x_j = 1$.

**Case 1: $\mathcal{L}_q = \mathrm{Main}(t)$.** Every vertex of $B_q \setminus B_{q+1}$ lies in $\mathrm{owned}(\mathrm{Main}(t)) \cup \bigcup_{j < t} \sigma_{j,t}$ (specifically, $B_q \setminus B_{q+1} = (\mathrm{owned}(\mathrm{Main}(t)) \setminus \rho^{\mathrm{v}}_t) \cup \bigcup_{j<t} \sigma_{j,t}$, where $\rho^{\mathrm{v}}_t = \bigcup_c v_t[c]$ if $x_t = 0$ and $\emptyset$ if $x_t = 1$). Also note that for every $j < t$ with $x_j = 0$, $d_j[c]$ lies in both $B_q$ and $B_{q+1}$.
- For (2): Let $C \subseteq B_q \setminus \mathrm{owned}(\mathrm{Main}(t))$.
  - If $C \cap \bigcup_{j<t} \sigma_{j,t} = \emptyset$, then $C \subseteq B_{q+1}$ (since $\sigma_{j,t}$ contains all vertices of $B_q \setminus (\mathrm{owned}(\mathrm{Main}(t)) \cup B_{q+1})$), so $|C| \le K_{q+1}$ by IH.
  - If $C$ meets $\sigma_{j,t}[c]$ for some $j < t$ and $c \in \{0, 1, 2\}$: the only neighbors of $\sigma_{j,t}[c]$ in $B_q \setminus \mathrm{owned}(\mathrm{Main}(t))$ are (i) $\bigcup_{j' < t} \sigma_{j',t}$ (and recall $\sigma_{j',t}[c_1]$ and $\sigma_{j',t}[c_2]$ have NO edge for $c_1 \neq c_2$, so $C$ contains at most one color of $\sigma_{j',t}$ per $j'$, giving size $\le 4(t - 1)$), and (ii) $\rho_{j,t}[c] \cup (\delta_j[c] \text{ if } t = j + 1)$, which has NO edges to $\sigma_{j',t}$ for $j' \neq j$ and NO edges to any vertex of $B_{q+1}$ other than `Relay(j, t+1)` copy $c$ (which itself has NO edges to $\sigma_{j,t}[c]$!). Hence either $C \subseteq \bigcup_{j'<t} \sigma_{j',t}$ (size $\le 4(t - 1)$) or $C \subseteq \sigma_{j,t}[c] \cup \rho_{j,t}[c] \cup (\delta_j[c] \text{ if } t = j + 1)$ (size $\le 4 + 2 + 1 = 7 < 10 \le K_{q+1}$).
  - Thus $|C| \le \max(K_{q+1}, 4(t - 1)) < k^-(\mathcal{L}_q)$.
- For (4): Suppose $C \subseteq B_q$ meets both $v_t$ and $X := B_q \setminus (\mathrm{owned}(\mathrm{Main}(t)) \cup \bigcup_{j<t} \sigma_{j,t})$. No vertex of $N_G(v_t) \cap X$ is adjacent to any vertex of $\mathrm{owned}(\mathrm{Main}(t)) \setminus v_t$ or to any vertex of $\sigma_{j,t}$. If $t = L$, the only vertex of $X$ adjacent to $v_L$ is $p_{\mathrm{final}}$ (adjacent only to $v_L^{(0,0)}$), so $|C| \le 2 < K_{q+1}$. If $t < L$, the only vertices of $X$ adjacent to $v_t[c]$ lie in $S_{t,t+1}^{(c)} \setminus v_t[c]$ (in copy $c$ of `Relay(t, t+1)`, disjoint across $c \in \{0, 1, 2\}$), so $C \subseteq S_{t,t+1}^{(c)}$, giving $|C| \le W_{B,t,t+1} + 8 = k^+(\mathrm{Relay}(t, t+1)) \le K_{q+1} < k^-(\mathcal{L}_q)$.
- For (1): Let $C \subseteq B_q$ be any clique. If $C$ avoids $\mathrm{owned}(\mathrm{Main}(t))$, (2) gives $|C| < k^-(\mathcal{L}_q) < K_q$. Since no vertex of $\mathrm{owned}(\mathrm{Main}(t)) \setminus v_t$ is adjacent to any vertex of $X$, any clique meeting both $\mathrm{owned}(\mathrm{Main}(t))$ and $X$ must meet $v_t$, so (4) gives $|C| \le K_{q+1} < K_q$. Otherwise $C \subseteq \mathrm{owned}(\mathrm{Main}(t)) \cup \bigcup_{j<t} \sigma_{j,t}$, whose induced subgraph is a subgraph of $H_3(G_t, w_t)$ with at most one of $\{z_{j,t}, y_{j,t}\}$ per $j < t$; by Lemma 2(1), $|C| \le n_t W_{m,t} + 4(t - 1) + 2 = k^+(\mathcal{L}_q) = K_q$.

**Case 2: $\mathcal{L}_q = \mathrm{Relay}(j, t)$.** Every vertex of $B_q \setminus B_{q+1}$ lies in $\mathrm{owned}(\mathrm{Relay}(j, t)) \cup \{v_j \text{ if } t=j+1\} \cup \{\rho_{j,t-1} \text{ if } t>j+1\}$, except note that $\sigma_{j,t}, \rho_{j,t}$ (and $\delta_j$ if $t = j+1, x_j = 0$) lie in $B_q \cap B_{q+1}$.
- For (2): Let $C \subseteq B_q \setminus \mathrm{owned}(\mathrm{Relay}(j, t))$. Then $C \subseteq B_{q+1} \cup \mathrm{in}_{j,t}$, where $\mathrm{in}_{j,t}$ is $v_j$ (if $t = j + 1, x_j = 0$), $\rho_{j,t-1}$ (if $t > j + 1$), or $\emptyset$ (if $t = j + 1, x_j = 1$). Every block $\mathrm{in}_{j,t}[c]$ has size $2$, has NO edges to $\mathrm{in}_{j,t}[c']$ ($c' \neq c$), and has NO edges to $B_{q+1}$ except to $\delta_j[c]$ (size $1$) when $t = j + 2$ and $x_j = 0$ (since $z_{j,t-1}$ and $y_{j,t-1}$ are excluded from $B_{q+1}$ because `Main(t-1)` has index $< q$!). Thus if $C$ meets $\mathrm{in}_{j,t}[c]$, $|C| \le 2 + 1 = 3 < 10 \le K_{q+1}$; otherwise $C \subseteq B_{q+1}$ and $|C| \le K_{q+1}$ by IH. Hence $|C| \le K_{q+1} < k^-(\mathcal{L}_q)$.
- For (3): Let $C \subseteq B_q \setminus \bigcup_{c=0}^2 P_{j,t}^{(c)}$. If $C$ avoids $\mathrm{owned}(\mathrm{Relay}(j, t))$, (2) gives $|C| \le K_{q+1}$. Otherwise $C$ meets some vertex of $\mathrm{owned}(\mathrm{Relay}(j, t)) \setminus \bigcup_c P_{j,t}^{(c)} = z_{j,t} \cup y_{j,t} \cup w_{j,t} \cup u_{j,t} \cup (\delta_j \text{ if } t=j+1)$:
  - If $C$ meets the deleted branch (i.e., $y_{j,t}[c]$ or $u_{j,t}[c]$ when $x_j = 0$; $z_{j,t}[c]$ or $w_{j,t}[c]$ when $x_j = 1$): observe that in $B_q \setminus \bigcup_c P_{j,t}^{(c)}$:
    - $y_{j,t}[c]$ (when $x_j = 0$) has neighbors in $B_q \setminus \bigcup_{c'} P_{j,t}^{(c')}$ only inside $\{u_{j,t}[c], w_{\mathrm{in}}[c]\}$ and the `Main(t)`-side union
      $$M_{j,t} := \mathrm{owned}(\mathrm{Main}(t)) \cup \bigcup_{j' < j} \sigma_{j',t} \cup \bigcup_{j < j' < t} (z_{j',t} \cup y_{j',t})$$
      (since every relay $\mathrm{Relay}(j', t)$ with $j < j' < t$ has index $> q$, so both $z_{j',t}$ and $y_{j',t}$ lie in $F_q \subseteq B_q$). Note that no vertex in $\{u_{j,t}[c], w_{\mathrm{in}}[c]\}$ has an edge to $M_{j,t}$. If $C$ meets $M_{j,t}$, then $C \subseteq M_{j,t} \cup y_{j,t}[c]$. By the excluded-edge rule of Section 5.3 step 2 (zero edges between $z_{j',t}[c_1]$ and $y_{j',t}[c_2]$ for all $c_1, c_2$), $C$ meets **at most one** of $\{z_{j',t}, y_{j',t}\}$ for every $j' \in \{1, \dots, t - 1\}$ (and for $j' = j$, only $y_{j,t}[c]$ is allowed since $z_{j,t}$ is non-adjacent to $y_{j,t}$). Hence the blocks met by $C$ induce a subgraph of $H_3(G_t[S_0], w_t|_{S_0})$ where $S_0 \subseteq V_t$ contains at most one of $\{z_{j',t}^{\mathrm{in}}, y_{j',t}^{\mathrm{in}}\}$ per $j' \in \{1, \dots, t - 1\}$; by Lemma 2(1), $|C| \le n_t W_{m,t} + 4(t - 1) + 2 = k^+(\mathrm{Main}(t)) \le K_{q+1}$ (since `Main(t)` has index $> q$). Otherwise $C \subseteq y_{j,t}[c] \cup u_{j,t}[c] \cup w_{\mathrm{in}}[c]$, giving $|C| \le 4 + 2 + 2 = 8 < 10 \le K_{q+1}$.
    - $u_{j,t}[c]$ (when $x_j = 0$) has neighbors only in $y_{j,t}[c]$ (size $4$), $w_{\mathrm{in}}[c]$ (size $2$), and (if $t < L$) copy $c$ of `Relay(j, t+1)` (which has NO edges to $y_{j,t}[c]$ or $w_{\mathrm{in}}[c]$!). If $C$ meets `Relay(j, t+1)`, $C \subseteq {S'}_{j,t+1}^{(c)}$ of size $\le k^+(\mathrm{Relay}(j, t+1)) \le K_{q+1}$; otherwise $|C| \le 2 + 4 + 2 = 8 < 10 \le K_{q+1}$!
    - $z_{j,t}[c]$ (when $x_j = 1$): its neighbors in $B_q \setminus \bigcup_{c'} P_{j,t}^{(c')}$ lie only inside $\{w_{j,t}[c], u_{\mathrm{in}}[c]\}$ and $M_{j,t}$ (with zero edges between $\{w_{j,t}[c], u_{\mathrm{in}}[c]\}$ and $M_{j,t}$); by the exact same excluded-edge argument on $M_{j,t} \cup z_{j,t}[c]$ and Lemma 2(1), $|C| \le \max(k^+(\mathrm{Main}(t)), 4 + 2 + 2) \le K_{q+1}$!
    - $w_{j,t}[c]$ (when $x_j = 1$): symmetric to $u_{j,t}[c]$ (neighbors in $z_{j,t}[c]$, $u_{\mathrm{in}}[c]$, and copy $c$ of `Relay(j, t+1)` via $S_{j,t+1}^{(c)}$), giving $|C| \le \max(k^+(\mathrm{Relay}(j, t+1)), 2 + 4 + 2) \le K_{q+1}$!
  - Otherwise $C \subseteq B_{q+1} \cup \mathrm{in}_{j,t}$ (plus possibly $d_j[c]$ when $t = j+1$ and $x_j = 1$, in which case $d_j[c]$ is excluded from $B_{q+1}$ but has no remaining neighbors once $P_{j,t}^{(c)}, z_{j,t}[c], w_{j,t}[c]$ are excluded, giving $|C| = 1 \le K_{q+1}$). Just as in (2), if $C$ meets $\mathrm{in}_{j,t}[c]$ (note `d_j[c]` when $t=j+1$ and $x_j = 0$ is in $B_{q+1}$, and `u_{j,t-1}[c]` when $t>j+1, x_j=1$ is adjacent to $z_{j,t}[c], w_{j,t}[c]$ which are excluded above, and has no other neighbors in $B_{q+1}$!), $|C| \le 3 \le K_{q+1}$; else $C \subseteq B_{q+1}$ and $|C| \le K_{q+1}$ by IH!
  In every subcase, $|C| \le K_{q+1} < k^-(\mathcal{L}_q)$.
- For (1): Let $C \subseteq B_q$. If $C$ avoids all three palettes $P_{j,t}^{(c)}$, (3) gives $|C| \le K_{q+1} < K_q$. If $C$ meets $P_{j,t}^{(c)}$, then since $P_{j,t}^{(c)}$ has no edges outside $S_{j,t}^{(c)} \cup {S'}_{j,t}^{(c)}$ and $S_{j,t}^{(c)} \setminus P_{j,t}^{(c)}$ has no edges to ${S'}_{j,t}^{(c)} \setminus P_{j,t}^{(c)}$, we have $C \subseteq S_{j,t}^{(c)}$ or $C \subseteq {S'}_{j,t}^{(c)}$, so $|C| \le W_{B,j,t} + 8 = k^+(\mathcal{L}_q) = K_q$.

This completes the induction and proves Lemma 4! $\square$

### 6.2 Inductive Step $I(q) \implies I(q + 1)$

Assume $I(q)$ holds for some $1 \le q \le M$.

**Case A: $\mathcal{L}_q = \mathrm{Relay}(j, t)$ ($1 \le j < t \le L$).**
By $I(q)$ and Section 4.3, for each $c \in \{0, 1, 2\}$, define
$$Q_c := \begin{cases} S_{j,t}^{(c)} \cap A_q & \text{if } x_j = 0, \\ {S'}_{j,t}^{(c)} \cap A_q & \text{if } x_j = 1. \end{cases}$$
Then $Q_0, Q_1, Q_2$ are three pairwise disjoint cliques, each of exact size $k_q^*$, where
$$k_q^* := \begin{cases} k^+(\mathcal{L}_q) = W_{B,j,t} + 8 & \text{if } x_j = 0 \text{ or } (x_j = 1 \text{ and } t > j + 1), \\ k^-(\mathcal{L}_q) = W_{B,j,t} + 7 & \text{if } x_j = 1 \text{ and } t = j + 1. \end{cases}$$
We claim that $\omega(G[A_q]) = k_q^*$ and $U_q = Q_0 \sqcup Q_1 \sqcup Q_2$.
Let $C \subseteq A_q$ be any clique with $|C| \ge k_q^*$.
- By Lemma 4(2), $C$ cannot avoid $\mathrm{owned}(\mathcal{L}_q)$ (since $K_{q+1} < k^-(\mathcal{L}_q) \le k_q^*$).
- If $C$ meets $P_{j,t}^{(c)}$ for some $c$, then $C \subseteq S_{j,t}^{(c)} \cap A_q$ or $C \subseteq {S'}_{j,t}^{(c)} \cap A_q$ (because $P_{j,t}^{(c)}$ has no edges outside $S_{j,t}^{(c)} \cup {S'}_{j,t}^{(c)}$, and $S_{j,t}^{(c)} \setminus P_{j,t}^{(c)}$ has no edges to ${S'}_{j,t}^{(c)} \setminus P_{j,t}^{(c)}$). By Section 4.3, the opposite side has size at most $W_{B,j,t} + 7 < W_{B,j,t} + 8 = k_q^*$ when $x_j = 0$, $W_{B,j,t} + 6 < W_{B,j,t} + 8 = k_q^*$ when $x_j = 1, t > j+1$, and $W_{B,j,t} + 6 < W_{B,j,t} + 7 = k_q^*$ when $x_j = 1, t = j+1$. Hence $C \subseteq Q_c$, and $|C| = k_q^*$ forces $C = Q_c$.
- Could $C$ meet $\mathrm{owned}(\mathcal{L}_q) \setminus \bigcup_c P_{j,t}^{(c)}$ while avoiding all $P_{j,t}^{(c)}$? By Lemma 4(3) (every such clique has size at most $K_{q+1} < k^-(\mathcal{L}_q) \le k_q^*$), impossible!

Therefore $\omega(G[A_q]) = k_q^*$ and $U_q = Q_0 \sqcup Q_1 \sqcup Q_2$, which partitions cleanly into three disjoint $k_q^*$-cliques! Removing $U_q$ yields $A_{q+1} = A_q \setminus U_q$, which satisfies $I(q + 1)$ verbatim (cf. Section 4.3).

**Case B: $\mathcal{L}_q = \mathrm{Main}(t)$ ($1 \le t \le L$).**
By $I(q)$, the alive vertices of $G_t$ in $A_q$ induce the subgraph
$$G_t^{\mathrm{alive}} := G_t\bigl[V_t^{\mathrm{own}} \cup \{z_{j,t}^{\mathrm{in}} : j < t, x_j = 0\} \cup \{y_{j,t}^{\mathrm{in}} : j < t, x_j = 1\}\bigr],$$
and every vertex of $G_t^{\mathrm{alive}}$ has its full block present in $A_q$.

*Subcase B1: $x_t = 1$ (so $\Phi_t(x_1, \dots, x_{t-1}; \cdot)$ is satisfiable).*
Pick $\alpha_t : Z_t \to \{0, 1\}$ satisfying $\Phi_t(x_1, \dots, x_{t-1}; \alpha_t) = 1$. Define $\chi : V(G_t^{\mathrm{alive}}) \to \{0, 1, 2\}$ by:
- $\chi(T_t) = 0, \chi(F_t) = 1, \chi(B_t) = 2$;
- $\chi(s_t) = 1, \chi(v_t) = 0$;
- for each $j < t$: if $x_j = 0$, set $\chi(a_{t,j}) = 1, \chi(\bar{a}_{t,j}) = 0, \chi(z_{j,t}^{\mathrm{in}}) = 0$; if $x_j = 1$, set $\chi(a_{t,j}) = 0, \chi(\bar{a}_{t,j}) = 1, \chi(y_{j,t}^{\mathrm{in}}) = 0$;
- for each $z \in Z_t$: set $\chi(\ell_z) = 0, \chi(\bar{\ell}_z) = 1$ if $\alpha_t(z) = 1$, else $\chi(\ell_z) = 1, \chi(\bar{\ell}_z) = 0$;
- for each clause $C \in \Phi_t$: since $\alpha_t$ satisfies $C$, $C$ has $k \ge 1$ literals and at least one literal vertex has color $0$; extend $\chi$ to the clause gadget $\mathrm{Cl}(\ell_1, \dots, \ell_k; s_t)$ by Corollary 1(1).

Check every non-clause edge of $G_t^{\mathrm{alive}}$:
- $\{T_t, F_t\}, \{T_t, B_t\}, \{F_t, B_t\}$: colors $0, 1, 2$.
- $\{s_t, B_t\}$: $1 \neq 2$. $\{v_t, F_t\}, \{v_t, B_t\}, \{v_t, s_t\}$: $0 \neq 1, 0 \neq 2, 0 \neq 1$.
- $\{a_{t,j}, B_t\}, \{\bar{a}_{t,j}, B_t\}, \{a_{t,j}, \bar{a}_{t,j}\}$: $\{0, 1\}$ vs $2$.
- If $x_j = 0$: $\{z_{j,t}^{\mathrm{in}}, F_t\}, \{z_{j,t}^{\mathrm{in}}, B_t\}, \{z_{j,t}^{\mathrm{in}}, a_{t,j}\}$: $0 \neq 1, 0 \neq 2, 0 \neq 1$.
- If $x_j = 1$: $\{y_{j,t}^{\mathrm{in}}, F_t\}, \{y_{j,t}^{\mathrm{in}}, B_t\}, \{y_{j,t}^{\mathrm{in}}, \bar{a}_{t,j}\}$: $0 \neq 1, 0 \neq 2, 0 \neq 1$.
- $\{\ell_z, B_t\}, \{\bar{\ell}_z, B_t\}, \{\ell_z, \bar{\ell}_z\}$: $\{0, 1\}$ vs $2$.

Thus $\chi$ is a proper 3-coloring of $G_t^{\mathrm{alive}}$. By Lemma 2(2), the three cyclic shifts $C_0, C_1, C_2$ partition all blocks of $G_t^{\mathrm{alive}}$ (i.e., $\mathrm{owned}(\mathrm{Main}(t))$ together with all alive $z_{j,t}[c], y_{j,t}[c]$) into three disjoint cliques of size $W(G_t^{\mathrm{alive}}) = n_t W_{m,t} + 4(t - 1) + 2 = k^+(\mathcal{L}_q)$.

Any clique $C \subseteq A_q$ meeting any vertex outside $C_0 \cup C_1 \cup C_2$ either avoids $\mathrm{owned}(\mathrm{Main}(t))$ (size $< k^-(\mathcal{L}_q) < k^+(\mathcal{L}_q)$ by Lemma 4(2)) or meets both $v_t$ and a later layer (`Relay(t, t+1)` copy $c$ or $p_{\mathrm{final}}$, size $\le K_{q+1} < k^-(\mathcal{L}_q) < k^+(\mathcal{L}_q)$ by Lemma 4(4)). And any clique inside $C_0 \cup C_1 \cup C_2$ has size at most $k^+(\mathcal{L}_q)$ by Lemma 2(1). Therefore $\omega(G[A_q]) = k^+(\mathcal{L}_q)$ and $U_q = C_0 \sqcup C_1 \sqcup C_2$, which partitions cleanly into three disjoint $k^+(\mathcal{L}_q)$-cliques! All of $\mathrm{owned}(\mathrm{Main}(t))$ (including $v_t$) and all alive $z_{j,t}[c], y_{j,t}[c]$ are removed, while $w_{j,t}[c], u_{j,t}[c], d_j[c]$ remain untouched — establishing $I(q + 1)$!

*Subcase B2: $x_t = 0$ (so $\Phi_t(x_1, \dots, x_{t-1}; \cdot)$ is unsatisfiable).*
First, define a proper 3-coloring $\chi$ of $G_t^{\mathrm{alive}} \setminus \{v_t\}$: set $\chi(T_t) = 0, \chi(F_t) = 1, \chi(B_t) = 2$, **$\chi(s_t) = 0$**, set $a_{t,j}, \bar{a}_{t,j}, z_{j,t}^{\mathrm{in}}, y_{j,t}^{\mathrm{in}}$ from $x_j$ as above, set $\chi(\ell_z) = 0, \chi(\bar{\ell}_z) = 1$ for every $z \in Z_t$, and extend $\chi$ to every clause gadget $\mathrm{Cl}(\ell_1, \dots, \ell_k; s_t)$ by Corollary 1(2) (and for $k = 0$, edge $\{s_t, F_t\}$ is satisfied since $0 \neq 1$). By Lemma 2(2), the three cyclic shifts $C_0, C_1, C_2$ partition all blocks of $G_t^{\mathrm{alive}} \setminus \{v_t\}$ into three disjoint cliques of size $W(G_t^{\mathrm{alive}} \setminus \{v_t\}) = n_t W_{m,t} + 4(t - 1) = k^-(\mathcal{L}_q)$.

Second, we claim that $G_t^{\mathrm{alive}}$ is **not** 3-colorable. Suppose for contradiction that $\psi : V(G_t^{\mathrm{alive}}) \to \{0, 1, 2\}$ is a proper 3-coloring. Since $\{T_t, F_t, B_t\}$ is a triangle, permute color names so that $(\psi(T_t), \psi(F_t), \psi(B_t)) = (0, 1, 2)$. Then:
- $\{v_t, F_t\}, \{v_t, B_t\}$ force $\psi(v_t) = 0$;
- $\{s_t, B_t\}, \{v_t, s_t\}$ force $\psi(s_t) = 1$;
- for each $j < t$: if $x_j = 0$, $\{z_{j,t}^{\mathrm{in}}, F_t\}, \{z_{j,t}^{\mathrm{in}}, B_t\}$ force $\psi(z_{j,t}^{\mathrm{in}}) = 0$, then $\{z_{j,t}^{\mathrm{in}}, a_{t,j}\}, \{a_{t,j}, B_t\}$ force $\psi(a_{t,j}) = 1$, and $\{a_{t,j}, \bar{a}_{t,j}\}, \{\bar{a}_{t,j}, B_t\}$ force $\psi(\bar{a}_{t,j}) = 0$; similarly if $x_j = 1$, $\psi(y_{j,t}^{\mathrm{in}}) = 0$, $\psi(\bar{a}_{t,j}) = 1$, and $\psi(a_{t,j}) = 0$. In both cases, $\psi(a_{t,j}) = 0 \iff x_j = 1$ and $\psi(\bar{a}_{t,j}) = 0 \iff x_j = 0$;
- for each $z \in Z_t$: $\{\ell_z, B_t\}, \{\bar{\ell}_z, B_t\}, \{\ell_z, \bar{\ell}_z\}$ force $\{\psi(\ell_z), \psi(\bar{\ell}_z)\} = \{0, 1\}$. Define $\alpha_t(z) := 1$ if $\psi(\ell_z) = 0$, else $0$;
- for each clause $C \in \Phi_t$: since $\psi(s_t) = 1$, Corollary 1(1) forces $C$ to have at least one literal with color $0$, hence satisfied by $(x_1, \dots, x_{t-1}; \alpha_t)$.

Thus $\Phi_t(x_1, \dots, x_{t-1}; \alpha_t) = 1$, contradicting $x_t = 0$!

Third, let $C \subseteq A_q$ be any clique with $|C| \ge k^-(\mathcal{L}_q)$.
- By Lemma 4(2), $C$ cannot avoid $\mathrm{owned}(\mathrm{Main}(t))$.
- If $C$ meets any vertex outside the blocks of $G_t^{\mathrm{alive}}$, it must meet both $v_t$ and a later layer (`Relay(t, t+1)` copy $c$ or $p_{\mathrm{final}}$), giving $|C| \le K_{q+1} < k^-(\mathcal{L}_q)$ (by Lemma 4(4)), impossible.
- Hence $C$ lies entirely inside the blocks of $G_t^{\mathrm{alive}}$. By Lemma 2(1), $|C| \le W(S(C))$, where $G_t^{\mathrm{alive}}[S(C)]$ is 3-colorable. Since $G_t^{\mathrm{alive}}$ is NOT 3-colorable, $S(C)$ must omit at least one vertex $u \in V(G_t^{\mathrm{alive}})$.
  - If $u \neq v_t$, then $w_t(u) \in \{W_{m,t}, 4\}$, so $w_t(u) \ge 3$ (as $W_{m,t} \ge 3$). Hence $|C| \le W(V(G_t^{\mathrm{alive}})) - w_t(u) \le k^+(\mathcal{L}_q) - 3 = k^-(\mathcal{L}_q) - 1 < k^-(\mathcal{L}_q)$, impossible!
  - Therefore $S(C) = V(G_t^{\mathrm{alive}}) \setminus \{v_t\}$ and $|C| = W(S(C)) = k^-(\mathcal{L}_q)$, which forces $C \subseteq C_0 \cup C_1 \cup C_2$ (and $C \cap v_t = \emptyset$).

Therefore $\omega(G[A_q]) = k^-(\mathcal{L}_q)$ and $U_q = C_0 \sqcup C_1 \sqcup C_2$, which partitions cleanly into three disjoint $k^-(\mathcal{L}_q)$-cliques! All of $\mathrm{owned}(\mathrm{Main}(t)) \setminus \{v_t\}$ and all alive $z_{j,t}[c], y_{j,t}[c]$ are removed, while **all six vertices of $v_t$ survive** (and $w_{j,t}[c], u_{j,t}[c], d_j[c]$ remain untouched) — establishing $I(q + 1)$!

### 6.3 Final Cleanup (After Round $M$, Invariant $I(M + 1)$)

By $I(M + 1)$, the surviving set $A_{M+1}$ consists of the following **pairwise vertex-disjoint, mutually non-adjacent** connected components:
1. For each $j \in \{1, \dots, L - 1\}$ with $t = j + 1 < L$ (i.e., $j \le L - 2$): if $x_j = 0$, three isolated vertices $d_j[c]$ (each a **$K_1$**, $c \in \{0, 1, 2\}$). (Note: $w_{j,j+1}[c]$ was already removed by `Relay(j, j+2)`.)
2. For $j = L - 1$ (when $L \ge 2$):
   - if $x_{L-1} = 0$: for each $c \in \{0, 1, 2\}$, $d_{L-1}[c] \cup w_{L-1,L}[c]$ (size $1 + 2 = 3$), which is an isolated **$K_3$**! (Since $d_{L-1}[c] \cup w_{L-1,L}[c] \subseteq {S'}_{L-1,L}^{(c)}$.)
   - if $x_{L-1} = 1$: for each $c \in \{0, 1, 2\}$, $u_{L-1,L}[c]$ (size $2$), which is an isolated **$K_2$**.
3. For each $j \in \{1, \dots, L - 2\}$ (when $L \ge 3$): for each $c \in \{0, 1, 2\}$, $w_{j,L}[c]$ (if $x_j = 0$) or $u_{j,L}[c]$ (if $x_j = 1$), each an isolated **$K_2$**.
4. For $j = L$:
   - if $x_L = 1$: $\{p_{\mathrm{final}}\}$, an isolated **$K_1$**.
   - if $x_L = 0$: $v_L[1]$ (isolated **$K_2$**), $v_L[2]$ (isolated **$K_2$**), and $v_L[0] \cup \{p_{\mathrm{final}}\} = \{v_L^{(0,0)}, v_L^{(0,1)}, p_{\mathrm{final}}\}$ with edges $\{v_L^{(0,0)}, v_L^{(0,1)}\}$ and $\{v_L^{(0,0)}, p_{\mathrm{final}}\}$ only — an isolated **path $P_3$**!

*(Check: no edge connects any two distinct components in (1)–(4)! Indeed, for each $j < L$, copy $c$ of `Relay(j, L)` has no edges to copy $c' \neq c$ or to any other $j'$, and its only edges outside `Relay(j, L)` went to `Main(L)` and `Relay(j, L-1)` [or $v_{L-1}[c]$ if $j = L - 1$], all removed. For $j \le L - 2$, $d_j[c]$'s only neighbors in $G$ are $P_{j,j+1}^{(c)}, z_{j,j+1}[c], w_{j,j+1}[c] \subseteq {S'}_{j,j+1}^{(c)}$, removed respectively by `Relay(j, j+1)`, `Main(j+1)`, and `Relay(j, j+2)`. And $p_{\mathrm{final}}$ connects only to $v_L^{(0,0)}$.)*

Now finish canonical peeling on $G[A_{M+1}]$:
- If any $K_3$ components exist (i.e., $L \ge 2$ and $x_{L-1} = 0$), the next peeling round has $k = 3$ and $U$ is the disjoint union of those three $K_3$s, which trivially partitions into $K_3$s and leaves only components of size $\le 2$ (plus $P_3$ if $x_L = 0$).
- **If $x_L = 1$:** every remaining component is either a $K_2$ or a $K_1$. If any $K_2$ exists, the next round has $k = 2$ and peels all $K_2$s cleanly, leaving only isolated $K_1$s (including $p_{\mathrm{final}}$), which peel cleanly in the final round with $k = 1$. By Theorem 1, `SCSE(G)` holds!
- **If $x_L = 0$:** the remaining graph contains at least the isolated $P_3$ (and possibly $K_2$s and $K_1$s), so the next round has $k = 2$. Every vertex of $P_3$ belongs to a $K_2$, so $P_3$ is a connected component of $G[U]$ of odd size $3$. Hence $G[U]$ cannot be partitioned into disjoint $K_2$s. By Theorem 1, `SCSE(G)` fails!

Combining Theorem 1, Lemma 1, and Sections 5–6 yields:

**Theorem 2.** *`SCSE` (deciding whether a given hedonic game with enemy-oriented preferences admits a strictly core stable partition) is $\Delta_2^p$-complete ($\mathsf{P}^{\mathsf{NP}}$-complete) under deterministic polynomial-time many-one reductions.* $\square$

---

## 7. Remarks and What Is Not Established

1. **Refutation of $\Sigma_2^p$-completeness intuition:** On l. 565 of `arXiv:1212.2236v1`, Woeginger writes *"I would not be surprised if it turns out to be $\Sigma_2^p$-complete."* Theorem 2 shows `SCSE` is in fact $\Delta_2^p$-complete, strictly below $\Sigma_2^p$ assuming $\Delta_2^p \neq \Sigma_2^p$ (i.e., the polynomial hierarchy does not collapse to $\Delta_2^p$).
2. **With-neutrals variant:** Allowing neutral relations changes the problem fundamentally: `arXiv:2502.13703v1` notes that the unique-max-coalition-size property breaks with neutrals, and Woeginger's Open Problem 4.6 specifically concerns the enemy-oriented model *without* neutrals (Definition `df:graph`, ll. 437–460). We make no claim about the with-neutrals variant.
3. **Bounded-degree / bounded-coalition variants and search problem:** Theorem 2 does not bound the maximum degree of $G$ (which grows polynomially in $|V(G)|$); `NP`-hardness for constant maximum enemy/friend degree is proved separately in `arXiv:2502.13703v1`. Our proof also implies `SCSE` search is $\mathsf{FP}^{\mathsf{NP}}$-complete in the standard self-reduction sense, though we state only the decision problem requested in Open Problem 4.6.
4. **Comparison to `WSPE` (Open Problem 4.7):** While `WSPE` is $\Theta_2^p = \mathsf{P}^{\mathsf{NP}[\log]}$-complete, `SCSE` jumps to full $\Delta_2^p = \mathsf{P}^{\mathsf{NP}}$ (unbounded sequential adaptive oracle queries) precisely because clique-number peeling feeds the surviving output vertex $v_j$ of layer $j$ adaptively into the later layers $t > j$ via `Relay(j, t)`.
5. **Verification status:** This proof is not formalized in Lean 4, and internal audit and finite exact verification are not external peer review.
