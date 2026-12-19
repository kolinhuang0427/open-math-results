# Exact $\Theta_2^p$-Completeness of Wonderfully Stable Partition Existence (`WSPE`)

## 1. Primary Source and Exact Open Problem

**Primary source:** Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` (*SOFSEM 2013*, LNCS 7741, pp. 33–50, `DOI:10.1007/978-3-642-35843-2_4`), cached verbatim at `tools/.arxiv_cache/eprint/1212.2236/main.tex`, **Section 4** (ll. 578–602):

> *"For an undirected graph $G$ and a vertex $v \in G$, we let $\omega_G(v)$ denote the size of the largest clique that contains $v$. A partition of the vertices is called **wonderfully stable**, if every vertex $v$ ends up in a coalition of size $\omega_G(v)$. In the enemy-oriented scenario, a wonderfully stable partition puts every player into his most preferred coalition.*
>
> ***Open Problem 4.7 ($\ast\ast$):** Pinpoint the computational complexity of deciding whether a given undirected graph has a wonderfully stable partition."*

In enemy-oriented hedonic games (Section 4, ll. 507–515), a coalition is individually rational if and only if it induces a clique in the undirected mutual-friendship graph $G = (V, E)$. Formally, the decision problem **Wonderfully Stable Partition Existence (`WSPE`)** is:
- **Instance:** A finite undirected simple graph $G = (V, E)$.
- **Question:** Does there exist a partition $\Pi$ of $V$ into cliques such that $|\Pi(v)| = \omega_G(v)$ for every $v \in V$ (where $\Pi(v)$ denotes the unique part of $\Pi$ containing $v$)?

**Prior state of the art:** Woeginger (`1212.2236`, ll. 593–601) proved `WSPE` $\in \Theta_2^p = \mathsf{P}^{\mathsf{NP}[\log]} = \mathsf{P}_{||}^{\mathsf{NP}}$ and noted `NP`-hardness. Rey, Rothe, Schadrack, and Schend (*Annals of Mathematics and Artificial Intelligence* **77**(3–4):317–333, 2016; Anja Rey, PhD Thesis, 2016, Theorems 5.8, 5.10, and 5.62) proved that `WSPE` is `DP`-hard (`coNP`-hard and `NP`-hard) and showed that `coDP`-hardness would suffice for $\Theta_2^p$-completeness, leaving the exact complexity open (confirmed still open in the August 2026 *Computer Science Review* survey of Chen, Hatschka, and Simola, `arXiv:2410.14078`, ll. 1659–1662).

**Resolution:** **`WSPE` is $\Theta_2^p$-complete** under deterministic polynomial-time many-one reductions.

---

## 2. Membership in $\Theta_2^p$ (Woeginger's Upper Bound, Self-Contained)

### Proposition 1 (`WSPE` $\in \Theta_2^p$)
$\mathsf{WSPE} \in \Theta_2^p = \mathsf{P}^{\mathsf{NP}[\log]} = \mathsf{P}_{||}^{\mathsf{NP}}$.

**Proof.**
Given an undirected graph $G = (V, E)$ with $n = |V|$ vertices (the empty graph $n = 0$ is trivially a YES instance), let $S^*(G) := \sum_{v \in V} \omega_G(v) \in \{n, n + 1, \dots, n^2\}$. Define two languages in $\mathsf{NP}$:
$$L_{\mathrm{sum}} := \Bigl\{(G, s) : \exists \text{ cliques } (C_v)_{v \in V} \text{ in } G \text{ with } v \in C_v \;(\forall v) \text{ and } \sum_{v \in V} |C_v| \ge s\Bigr\},$$
$$L_{\mathrm{part}} := \Bigl\{(G, s) : \exists \text{ a partition } \Pi \text{ of } V \text{ into cliques of } G \text{ with } \sum_{C \in \Pi} |C|^2 \ge s\Bigr\}.$$
Both $L_{\mathrm{sum}}$ and $L_{\mathrm{part}}$ belong to $\mathsf{NP}$ (a tuple of cliques $(C_v)_{v \in V}$ or a partition $\Pi$ has polynomial size and is verifiable in $O(n^3)$ time). By definition, $S^*(G) = \max\{s \in \{n, \dots, n^2\} : (G, s) \in L_{\mathrm{sum}}\}$.

For any partition $\Pi$ of $V$ into cliques, every vertex $v \in V$ satisfies $|\Pi(v)| \le \omega_G(v)$, so
$$\sum_{C \in \Pi} |C|^2 \;=\; \sum_{v \in V} |\Pi(v)| \;\le\; \sum_{v \in V} \omega_G(v) \;=\; S^*(G),$$
with equality **if and only if** $|\Pi(v)| = \omega_G(v)$ for every $v \in V$, i.e., $\Pi$ is wonderfully stable. Hence
$$G \in \mathsf{WSPE} \;\iff\; (G, S^*(G)) \in L_{\mathrm{part}}.$$
A deterministic polynomial-time oracle machine determines $S^*(G) \in \{n, \dots, n^2\}$ via binary search using at most $\lceil \log_2(n^2 - n + 1) \rceil = O(\log n)$ adaptive queries to $L_{\mathrm{sum}}$, and then makes one query $(G, S^*(G)) \in L_{\mathrm{part}}$ (equivalently, it asks all $2(n^2 - n + 1)$ queries $(G, s) \in L_{\mathrm{sum}}$ and $(G, s) \in L_{\mathrm{part}}$ in parallel). Thus $\mathsf{WSPE} \in \mathsf{P}^{\mathsf{NP}[\log]} = \mathsf{P}_{||}^{\mathsf{NP}} = \Theta_2^p$. $\square$

---

## 3. Core Construction: Blown-Up 3-Coloring Graph and Exact Biconditional Gadget

Our proof introduces two elementary graph constructions that together implement an exact Boolean biconditional (`3-COL(G_1) <-> 3-COL(G_2)`) directly inside `WSPE`, completely bypassing overlapping maximum cliques via cyclic color-shift symmetry.

Let `3-COL` denote the standard $\mathsf{NP}$-complete language of undirected simple graphs admitting a proper vertex $3$-coloring $\chi : V \to \{0, 1, 2\}$.

### Lemma 1 (Blown-Up 3-Coloring Graph $H_2(G_0)$)
Let $G_0 = (V_0, E_0)$ be an undirected simple graph on $n = |V_0| \ge 2$ vertices. Define the undirected simple graph $H_2(G_0)$ on $6n$ vertices
$$V(H_2(G_0)) \;:=\; V_0 \times \{0, 1, 2\} \times \{0, 1\},$$
where two distinct vertices $(u, c, a)$ and $(v, d, b)$ are adjacent if and only if
- $u = v$, $c = d$, and $a \neq b$; or
- $u \neq v$, and either $\{u, v\} \notin E_0$ or $c \neq d$.

Then:
1. If $G_0 \in \mathsf{3\text{-}COL}$, then $V(H_2(G_0))$ can be partitioned into $3$ vertex-disjoint cliques of size $2n$, and $\omega_{H_2(G_0)}(x) = 2n$ for **every** $x \in V(H_2(G_0))$.
2. If $G_0 \notin \mathsf{3\text{-}COL}$, then $\omega(H_2(G_0)) \le 2n - 2$.

**Proof.**
Let $C \subseteq V(H_2(G_0))$ be any clique in $H_2(G_0)$. By definition, two vertices $(u, c, a)$ and $(u, d, b)$ with the same first coordinate $u$ are non-adjacent whenever $c \neq d$. Hence for each $u \in V_0$, all vertices of $C$ with first coordinate $u$ share a unique color $c(u) \in \{0, 1, 2\}$, so there are at most $2$ such vertices (corresponding to $a \in \{0, 1\}$). Letting $U(C) := \{u \in V_0 : \exists c, a \text{ with } (u, c, a) \in C\}$, we obtain $|C| \le 2|U(C)|$. Moreover, for any distinct $u, v \in U(C)$ with $\{u, v\} \in E_0$, adjacency of $(u, c(u), a)$ and $(v, c(v), b)$ requires $c(u) \neq c(v)$; thus $c : U(C) \to \{0, 1, 2\}$ is a proper $3$-coloring of the induced subgraph $G_0[U(C)]$.

In particular, $\omega(H_2(G_0)) \le 2n$ always.
- **If $G_0 \notin \mathsf{3\text{-}COL}$:** Every $3$-colorable induced subgraph $G_0[U]$ satisfies $|U| \le n - 1$, so every clique $C$ of $H_2(G_0)$ satisfies $|C| \le 2|U(C)| \le 2n - 2$. Thus $\omega(H_2(G_0)) \le 2n - 2$.
- **If $G_0 \in \mathsf{3\text{-}COL}$:** Fix a proper $3$-coloring $\chi : V_0 \to \{0, 1, 2\}$ of $G_0$. For each cyclic shift $r \in \{0, 1, 2\}$, the map $\chi_r(u) := (\chi(u) + r) \bmod 3$ is also a proper $3$-coloring of $G_0$, so the set
  $$C_r \;:=\; \bigl\{(u,\, (\chi(u) + r) \bmod 3,\, a) : u \in V_0,\; a \in \{0, 1\}\bigr\}$$
  induces a clique of size $2n$ in $H_2(G_0)$. Clearly $C_0, C_1, C_2$ are pairwise disjoint and $C_0 \cup C_1 \cup C_2 = V(H_2(G_0))$. Since every vertex $x$ lies in one of these $2n$-cliques and $\omega(H_2(G_0)) \le 2n$, we have $\omega_{H_2(G_0)}(x) = 2n$ for every $x \in V(H_2(G_0))$. $\square$

---

### Lemma 2 (Exact Biconditional Gadget $\mathrm{Eq}(G_1, G_2)$)
There is a deterministic polynomial-time construction taking any two undirected simple graphs $G_1, G_2$ and producing an undirected simple graph $\mathrm{Eq}(G_1, G_2)$ on $6nk(k + 1)$ vertices — where $n := \max(|V(G_1)|, |V(G_2)|, 2)$ and $k := 2n - 1 \ge 3$ — such that
$$\mathrm{Eq}(G_1, G_2) \in \mathsf{WSPE} \;\iff\; \bigl(G_1 \in \mathsf{3\text{-}COL} \;\longleftrightarrow\; G_2 \in \mathsf{3\text{-}COL}\bigr).$$

**Proof.**
First pad $G_1$ and $G_2$ with isolated vertices so that both graphs (still denoted $G_1, G_2$) have exactly $n := \max(|V(G_1)|, |V(G_2)|, 2)$ vertices; adding isolated vertices preserves $3$-colorability identically. Set $k := 2n - 1 \ge 3$ (so $k - 1 = 2n - 2 \ge 2$ and $k + 1 = 2n$), and let $N := 6n$.

Construct $G := \mathrm{Eq}(G_1, G_2)$ from the following pairwise disjoint vertex sets:
1. **Core $H^{(0)}$ and sockets $P_1, \dots, P_N$ (for $G_1$):**
   Let $H^{(0)} \cong H_2(G_1)$ have vertices $v_1, \dots, v_N$. For each $i \in \{1, \dots, N\}$, create a clique $P_i$ of $k - 1$ fresh vertices and connect $v_i$ to every vertex of $P_i$.
2. **$k - 1$ cores $H^{(1)}, \dots, H^{(k-1)}$ and sockets $Q_{i, j}$ (for $G_2$):**
   For each $j \in \{1, \dots, k - 1\}$, let $H^{(j)} \cong H_2(G_2)$ be an independent copy with vertices $w_{1, j}, \dots, w_{N, j}$. For each $i \in \{1, \dots, N\}$ and $j \in \{1, \dots, k - 1\}$, create a clique $Q_{i, j}$ of $k - 1$ fresh vertices and connect $w_{i, j}$ to every vertex of $Q_{i, j}$.
3. **Bridge cliques $B_1, \dots, B_N$:**
   For each $i \in \{1, \dots, N\}$, create a clique $B_i = \{b_{i, 0}, b_{i, 1}, \dots, b_{i, k - 1}\}$ of $k$ fresh vertices:
   - connect $b_{i, 0}$ to every vertex of $P_i$, and
   - for each $j \in \{1, \dots, k - 1\}$, connect $b_{i, j}$ to every vertex of $Q_{i, j}$.
No other edges are added.

The total number of vertices is $N + N(k - 1) + (k - 1)(N + N(k - 1)) + Nk = Nk(k + 1) = 6nk(k + 1) = O(n^3)$, clearly constructible in deterministic polynomial time.

#### Step 1: Exact classification of maximal cliques and $\omega_G(u)$
Inspecting the closed neighborhood $N_G[u]$ of each vertex type immediately classifies every clique of $G$:
- **Socket vertices $p \in P_i$:** $N_G[p] = P_i \cup \{v_i, b_{i, 0}\}$, with $v_i$ and $b_{i, 0}$ non-adjacent. Hence the *only* maximal cliques containing $p$ are $\{v_i\} \cup P_i$ (size $k$) and $\{b_{i, 0}\} \cup P_i$ (size $k$). Thus **$\omega_G(p) = k$ always**.
- **Socket vertices $q \in Q_{i, j}$:** Symmetrically, $N_G[q] = Q_{i, j} \cup \{w_{i, j}, b_{i, j}\}$ with $w_{i, j} \not\sim b_{i, j}$, so the *only* maximal cliques containing $q$ are $\{w_{i, j}\} \cup Q_{i, j}$ (size $k$) and $\{b_{i, j}\} \cup Q_{i, j}$ (size $k$). Thus **$\omega_G(q) = k$ always**.
- **Bridge vertices $b_{i, 0} \in B_i$:** $N_G[b_{i, 0}] = B_i \cup P_i$, with no edges between $B_i \setminus \{b_{i, 0}\}$ and $P_i$. Hence the *only* maximal cliques containing $b_{i, 0}$ are $B_i$ (size $k$) and $\{b_{i, 0}\} \cup P_i$ (size $k$). Symmetrically, for each $j \in \{1, \dots, k - 1\}$, the *only* maximal cliques containing $b_{i, j}$ are $B_i$ (size $k$) and $\{b_{i, j}\} \cup Q_{i, j}$ (size $k$). Thus **$\omega_G(b) = k$ for every $b \in B_i$ always**.
- **Core vertices $v_i \in H^{(0)}$:** $N_G[v_i] = N_{H^{(0)}}[v_i] \cup P_i$, with no edges between $H^{(0)} \setminus \{v_i\}$ and $P_i$. Every clique containing $v_i$ therefore lies either inside $\{v_i\} \cup P_i$ (max size $k$) or inside $H^{(0)}$ (max size $\omega_{H^{(0)}}(v_i)$). By Lemma 1:
  - if $G_1 \in \mathsf{3\text{-}COL}$, then $\omega_{H^{(0)}}(v_i) = 2n = k + 1 > k$, so **$\omega_G(v_i) = k + 1$**;
  - if $G_1 \notin \mathsf{3\text{-}COL}$, then $\omega(H^{(0)}) \le 2n - 2 = k - 1 < k$, so **$\omega_G(v_i) = k$** and **$\{v_i\} \cup P_i$ is the unique $k$-clique containing $v_i$**.
- **Core vertices $w_{i, j} \in H^{(j)}$ ($j = 1, \dots, k - 1$):** Symmetrically by Lemma 1:
  - if $G_2 \in \mathsf{3\text{-}COL}$, then **$\omega_G(w_{i, j}) = k + 1$**;
  - if $G_2 \notin \mathsf{3\text{-}COL}$, then **$\omega_G(w_{i, j}) = k$** and **$\{w_{i, j}\} \cup Q_{i, j}$ is the unique $k$-clique containing $w_{i, j}$**.

#### Step 2: Case analysis over all four truth combinations
- **Case 1 ($G_1 \notin \mathsf{3\text{-}COL}$ and $G_2 \notin \mathsf{3\text{-}COL}$):**
  Every vertex of $G$ has $\omega_G(u) = k$. The partition consisting of $\{v_i\} \cup P_i$ ($i \in [N]$), $\{w_{i, j}\} \cup Q_{i, j}$ ($i \in [N], j \in [k - 1]$), and $B_i$ ($i \in [N]$) partitions $V(G)$ into cliques of size $k$, hence is wonderfully stable. Thus $G \in \mathsf{WSPE}$.

- **Case 2 ($G_1 \in \mathsf{3\text{-}COL}$ and $G_2 \in \mathsf{3\text{-}COL}$):**
  By Lemma 1(1), $H^{(0)}$ partitions into $3$ disjoint cliques of size $2n = k + 1$, and each $H^{(j)}$ ($j \in [k - 1]$) partitions into $3$ disjoint cliques of size $k + 1$. Combined with the size-$k$ cliques $\{b_{i, 0}\} \cup P_i$ ($i \in [N]$) and $\{b_{i, j}\} \cup Q_{i, j}$ ($i \in [N], j \in [k - 1]$), every vertex $u \in V(G)$ ends up in a clique of size $\omega_G(u)$. Thus $G \in \mathsf{WSPE}$.

- **Case 3 ($G_1 \in \mathsf{3\text{-}COL}$ and $G_2 \notin \mathsf{3\text{-}COL}$):**
  Suppose for contradiction that $\Pi$ is a wonderfully stable partition of $G$. Pick any $p \in P_1$. Since $\omega_G(v_1) = k + 1 > k$, $v_1$ cannot lie in the size-$k$ clique $\{v_1\} \cup P_1$. The only other maximal clique of size $k = \omega_G(p)$ containing $p$ is $\{b_{1, 0}\} \cup P_1$, so $\Pi(b_{1, 0}) = \{b_{1, 0}\} \cup P_1$. Now consider $b_{1, 1} \in B_1$ (which exists since $k \ge 3$): its only cliques of size $k = \omega_G(b_{1, 1})$ are $B_1$ and $\{b_{1, 1}\} \cup Q_{1, 1}$. Because $b_{1, 0} \notin \Pi(b_{1, 1})$, the clique $B_1$ is unavailable, forcing $\Pi(b_{1, 1}) = \{b_{1, 1}\} \cup Q_{1, 1}$. On the other hand, since $G_2 \notin \mathsf{3\text{-}COL}$, the unique $k$-clique containing $w_{1, 1}$ is $\{w_{1, 1}\} \cup Q_{1, 1}$, forcing $\Pi(w_{1, 1}) = \{w_{1, 1}\} \cup Q_{1, 1}$. Since $Q_{1, 1} \neq \emptyset$ and $b_{1, 1} \neq w_{1, 1}$, these two coalitions overlap without coinciding, contradicting that $\Pi$ is a partition. Thus $G \notin \mathsf{WSPE}$.

- **Case 4 ($G_1 \notin \mathsf{3\text{-}COL}$ and $G_2 \in \mathsf{3\text{-}COL}$):**
  Symmetrically, suppose $\Pi$ is wonderfully stable. Since $\omega_G(w_{1, 1}) = k + 1 > k$, any $q \in Q_{1, 1}$ is forced into $\Pi(q) = \{b_{1, 1}\} \cup Q_{1, 1}$, making $B_1$ unavailable to $b_{1, 0}$ and forcing $\Pi(b_{1, 0}) = \{b_{1, 0}\} \cup P_1$. Meanwhile $G_1 \notin \mathsf{3\text{-}COL}$ forces $\Pi(v_1) = \{v_1\} \cup P_1$, contradicting that $P_1 \neq \emptyset$ and $b_{1, 0} \neq v_1$. Thus $G \notin \mathsf{WSPE}$. $\square$

### Corollary 1 (Unconditional $\mathsf{coDP}$-Hardness, $\mathsf{NP}$-Hardness, and $\mathsf{coNP}$-Hardness)
1. $\mathrm{Eq}(G_1, K_3) \in \mathsf{WSPE} \iff G_1 \in \mathsf{3\text{-}COL}$ ($\mathsf{NP}$-hardness).
2. $\mathrm{Eq}(G_1, K_4) \in \mathsf{WSPE} \iff G_1 \notin \mathsf{3\text{-}COL}$ ($\mathsf{coNP}$-hardness).
3. For any two undirected graphs $A, B$, letting $A \sqcup B$ be their disjoint union (so $A \sqcup B \in \mathsf{3\text{-}COL} \iff A \in \mathsf{3\text{-}COL} \land B \in \mathsf{3\text{-}COL}$),
   $$\mathrm{Eq}(A,\; A \sqcup B) \in \mathsf{WSPE} \;\iff\; \bigl(A \notin \mathsf{3\text{-}COL}\bigr) \;\lor\; \bigl(B \in \mathsf{3\text{-}COL}\bigr),$$
   yielding a direct polynomial-time many-one reduction from the canonical $\mathsf{coDP}$-complete problem $\overline{\mathsf{3\text{-}COL}} \lor \mathsf{3\text{-}COL}$ to $\mathsf{WSPE}$.

**Proof.**
(1) and (2) are immediate from Lemma 2 since $K_3 \in \mathsf{3\text{-}COL}$ and $K_4 \notin \mathsf{3\text{-}COL}$. For (3), let $p := [A \in \mathsf{3\text{-}COL}]$ and $q := [B \in \mathsf{3\text{-}COL}]$; then $(p \leftrightarrow (p \land q)) \equiv (\neg p \lor q)$. $\square$

---

## 4. Main Theorem: $\Theta_2^p$-Completeness of `WSPE`

Combining Corollary 1 with Theorem 5.62 of Rey, Rothe, Schadrack, and Schend (*AMAI* 2016) immediately yields $\Theta_2^p$-completeness of `WSPE`. For complete self-containment (with zero reliance on external black-box theorems beyond $\mathsf{NP}$-completeness of `3-COL`), we also give the short direct reduction from an arbitrary language $L \in \Theta_2^p = \mathsf{P}^{\mathsf{NP}[\log]}$ using Wagner's odd-parity criterion (Wagner 1987, 1990).

### Theorem 1 (Resolution of Woeginger `1212.2236` Open Problem 4.7)
$\mathsf{WSPE}$ is $\Theta_2^p$-complete under deterministic polynomial-time many-one reductions.

**Proof.**
Membership $\mathsf{WSPE} \in \Theta_2^p$ is Proposition 1. For $\Theta_2^p$-hardness, let $L \in \Theta_2^p = \mathsf{P}^{\mathsf{NP}[\log]}$ be arbitrary, witnessed by a deterministic polynomial-time oracle Turing machine $M$ that on input $z$ makes at most $q = q(|z|) \le c \log_2(|z| + 2)$ adaptive queries to `SAT` (padding with dummy queries if needed so $M(z)$ makes *exactly* $q$ queries along every oracle answer string $w \in \{0, 1\}^q$). Then $T := 2^q = \mathrm{poly}(|z|)$.

Let $w^{(1)} <_{\mathrm{lex}} w^{(2)} <_{\mathrm{lex}} \dots <_{\mathrm{lex}} w^{(T)}$ list all strings in $\{0, 1\}^q$ in lexicographic order (so $w^{(1)} = 0^q$ and $w^{(T)} = 1^q$). Given $z$, simulate $M(z)$ on each $w^{(t)}$ ($t \in \{1, \dots, T\}$) in polynomial time, recording its $q$ queries $\psi_{t, 1}, \dots, \psi_{t, q}$ and its acceptance bit $a_t \in \{0, 1\}$. Define the $\mathsf{NP}$ predicates
$$V_t(z) \;:=\; \bigwedge_{j \in [q] \,:\, w^{(t)}_j = 1} \bigl(\psi_{t, j} \in \mathsf{SAT}\bigr), \qquad P_r(z) \;:=\; \bigvee_{t = r}^{T} V_t(z) \quad (r = 1, \dots, T).$$

**Claim (Lexicographic-Maximum Transcript):** Let $w^* = w^{(r^*)}$ ($r^* \in \{1, \dots, T\}$) be the true oracle answer string of $M^{\mathsf{SAT}}(z)$. Then for every $r \in \{1, \dots, T\}$,
$$P_r(z) = 1 \;\iff\; r \le r^*.$$

*Proof of Claim.* Since $w^{(r^*)}$ contains only true `SAT` answers, $V_{r^*}(z) = 1$, whence $P_r(z) = 1$ for all $r \le r^*$. Conversely, take any $t > r^*$. Because $w^{(t)} >_{\mathrm{lex}} w^{(r^*)}$, there is a smallest index $j_0 \in \{1, \dots, q\}$ where $w^{(t)}_{j_0} \neq w^{(r^*)}_{j_0}$, and it satisfies $w^{(t)}_{j_0} = 1$ while $w^{(r^*)}_{j_0} = 0$. Since $w^{(t)}$ and $w^{(r^*)}$ agree on positions $1, \dots, j_0 - 1$, $M(z)$ asks the same $j_0$-th query $\psi_{t, j_0} = \psi_{r^*, j_0}$. As $w^{(r^*)}_{j_0} = 0$ is the true answer, $\psi_{r^*, j_0} \notin \mathsf{SAT}$, so $V_t(z) = 0$. Because this holds for all $t > r^*$, we have $P_r(z) = 0$ for all $r > r^*$. $\blacksquare$

Now set $a_0 := 0$ and collect the strictly increasing list of acceptance-transition indices
$$I \;:=\; \{r \in \{1, \dots, T\} : a_r \neq a_{r - 1}\} \;=\; \{r_1 < r_2 < \dots < r_\ell\}.$$
- **If $\ell = 0$:** Then $a_1 = a_2 = \dots = a_T = 0$, so $a_{r^*} = 0$ ($z \notin L$); output the $3$-vertex path $P_3$ (whose vertices all have $\omega_{P_3}(v) = 2$, so $3 \not\equiv 0 \pmod 2$ implies $P_3 \notin \mathsf{WSPE}$).
- **If $\ell \ge 1$:** Each predicate $P_r(z)$ lies uniformly in $\mathsf{NP}$ (a nondeterministic polynomial-time verifier guesses $t \in \{r, \dots, T\}$ and satisfying assignments for every $\psi_{t, j}$ with $w^{(t)}_j = 1$). By Cook–Levin and the standard Karp reduction $\mathsf{SAT} \le_m^p \mathsf{3\text{-}COL}$, compute in deterministic polynomial time undirected graphs $x_1, \dots, x_\ell$ such that
  $$x_i \in \mathsf{3\text{-}COL} \;\iff\; P_{r_i}(z) = 1 \;\iff\; r_i \le r^* \qquad (i = 1, \dots, \ell).$$
  If $\ell$ is odd, append one extra graph $x_{\ell + 1} := K_4 \notin \mathsf{3\text{-}COL}$ so that the list $(x_1, \dots, x_{2m})$ has even length $2m \ge 2$ (with $2m \le T + 1 = \mathrm{poly}(|z|)$). Note that the list is **monotone**: $x_j \in \mathsf{3\text{-}COL} \implies x_i \in \mathsf{3\text{-}COL}$ for all $1 \le i < j \le 2m$ (vacuously when $j = \ell + 1$, and because $r_i < r_j$ otherwise). Moreover, letting $s := |\{i \in \{1, \dots, 2m\} : x_i \in \mathsf{3\text{-}COL}\}|$, we have
  $$s \;=\; \bigl|\{r \in \{1, \dots, r^*\} : a_r \neq a_{r - 1}\}\bigr| \;\equiv\; \sum_{r = 1}^{r^*} (a_r - a_{r - 1}) \;=\; a_{r^*} - a_0 \;=\; a_{r^*} \pmod{2},$$
  so **$s$ is odd if and only if $z \in L$**.

  Output the disjoint union of $m + 1$ biconditional gadgets from Lemma 2:
  $$G(z) \;:=\; \mathrm{Eq}(x_1, K_3) \;\sqcup\; \bigsqcup_{j = 1}^{m - 1} \mathrm{Eq}(x_{2j}, x_{2j + 1}) \;\sqcup\; \mathrm{Eq}(x_{2m}, K_4)$$
  (where for $m = 1$, the middle disjoint union is empty). Each component has polynomial size and $m + 1 \le T + 1 = \mathrm{poly}(|z|)$, so $G(z)$ is constructed in deterministic polynomial time.

  For any disjoint union $G = \bigsqcup_t C_t$, every clique lies inside a single component, so $\omega_G(v) = \omega_{C_t}(v)$ for $v \in V(C_t)$, and therefore $G \in \mathsf{WSPE} \iff \forall t,\; C_t \in \mathsf{WSPE}$. Applying Lemma 2 to each component:
  $$G(z) \in \mathsf{WSPE} \;\iff\; (x_1 \in \mathsf{3\text{-}COL}) \;\land\; \bigwedge_{j = 1}^{m - 1} \bigl(x_{2j} \in \mathsf{3\text{-}COL} \leftrightarrow x_{2j + 1} \in \mathsf{3\text{-}COL}\bigr) \;\land\; (x_{2m} \notin \mathsf{3\text{-}COL}).$$
  By monotonicity, the membership vector $([x_1 \in \mathsf{3\text{-}COL}], \dots, [x_{2m} \in \mathsf{3\text{-}COL}])$ equals $1^s 0^{2m - s}$:
  - If **$s$ is odd** ($1 \le s \le 2m - 1$), then $x_1 \in \mathsf{3\text{-}COL}$, $x_{2m} \notin \mathsf{3\text{-}COL}$, and for every $j \in \{1, \dots, m - 1\}$ we have $s \neq 2j$, so $x_{2j}$ and $x_{2j + 1}$ have identical membership in `3-COL`. Hence $G(z) \in \mathsf{WSPE}$.
  - If **$s$ is even**: $s = 0$ falsifies $x_1 \in \mathsf{3\text{-}COL}$; $s = 2m$ falsifies $x_{2m} \notin \mathsf{3\text{-}COL}$; and $s = 2j$ ($1 \le j \le m - 1$) gives $x_{2j} \in \mathsf{3\text{-}COL}$ and $x_{2j + 1} \notin \mathsf{3\text{-}COL}$, falsifying the $j$-th biconditional. Hence $G(z) \notin \mathsf{WSPE}$.

  Therefore $z \in L \iff s \text{ is odd} \iff G(z) \in \mathsf{WSPE}$, completing the proof that `WSPE` is $\Theta_2^p$-complete. $\square$

---

## 5. Explicit Non-Claims

We do **not** claim anything about:
- Woeginger's **Open Problem 4.6** (`SCSE`: strict core stability existence in enemy-oriented hedonic games, which lies in $\Sigma_2^p$; note that our gadget $\mathrm{Eq}(G_1, G_2)$ does **not** settle `SCSE`, since in Case 3 a socket $P_1$ of size $k - 1$ is not weakly blocked by $\{v_1\} \cup P_1$ once $v_1$ sits in a $(k + 1)$-clique),
- friend-oriented hedonic games (Open Problem 4.3, already resolved in Chen–Csáji–Roy–Simola, AAMAS 2023), or
- interval anonymous hedonic games (Open Problem 5.3).
