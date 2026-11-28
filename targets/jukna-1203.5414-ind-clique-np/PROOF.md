# Proof: NP-Completeness of $\operatorname{CLIQUE}_{\mathrm{ind}}(G_n, K(n))$ and Exponential Gap $\operatorname{Depth}(G_n) \gg \operatorname{cc}(G_n)$

**Target:** `jukna-1203.5414-ind-clique-np` (Jukna `arXiv:1203.5414v2`, §5, L617–620 & L635–637)

## 1. Construction of the Explicit Graph Family $G_{m,k}$

Fix integers $m \ge k \ge 3$ and set $K = \binom{k}{2}$. Define the undirected simple graph $G_{m,k} = (V_{m,k}, E_{m,k})$ as follows:

- **Vertex set:**
  $$V_{m,k} = \{ (i, j, u, v) : 1 \le i < j \le k,\ u, v \in [m],\ u \neq v \},$$
  so $|V_{m,k}| = \binom{k}{2} m(m - 1) =: N(m,k) \le \frac{1}{2} k^2 m^2$.
- **Edge set:** Two distinct vertices $(i, j, u, v)$ and $(i', j', u', v')$ are adjacent in $G_{m,k}$ if and only if $(i, j) \neq (i', j')$ and there exists an injective function $\pi : \{i, j, i', j'\} \to [m]$ satisfying $\pi(i) = u$, $\pi(j) = v$, $\pi(i') = u'$, and $\pi(j') = v'$.

Note that $G_{m,k}$ has no universal vertex (complete star): every $(i,j,u,v)$ is non-adjacent to $(i,j,v,u)$. Moreover, $G_{m,k}$ is constructible in $O(N(m,k)^2)$ deterministic time.

## 2. Exact Clique Number and Monotone Projection Equivalence

**Lemma 1 (Exact Clique Number).** $\omega(G_{m,k}) = K = \binom{k}{2}$.

*Proof.* Every clique $Q$ in $G_{m,k}$ contains at most one vertex $(i, j, u, v)$ for each pair $(i, j)$ with $1 \le i < j \le k$, because two vertices with the same $(i, j)$ are never adjacent; hence $|Q| \le K$. Conversely, $Q_0 = \{(i, j, i, j) : 1 \le i < j \le k\}$ has size $K$ and is a clique (witnessed by $\pi(r) = r$). $\square$

**Theorem 1 (Monotone Projection Equivalence).** For any $m$-vertex simple graph $H = ([m], E_H)$, define the vertex subset
$$S(H) = \{ (i, j, u, v) \in V_{m,k} : \{u, v\} \in E_H \}.$$
Then the induced subgraph $G_{m,k}[S(H)]$ contains a $K$-clique if and only if $H$ contains a $k$-clique. Moreover, viewing $H$ as $\binom{m}{2}$ edge variables $y_{\{u,v\}}$ ($1 \le u < v \le m$) and $S \subseteq V_{m,k}$ as $N(m,k)$ vertex variables $x_{(i,j,u,v)}$, the assignment $x_{(i,j,u,v)} := y_{\{u,v\}}$ is a pure variable-identification monotone projection from $\operatorname{CLIQUE}_{m,k}$ to $\operatorname{CLIQUE}_{\mathrm{ind}}(G_{m,k}, K)$.

*Proof.*
($\Leftarrow$) Suppose $W = \{w_1, \dots, w_k\} \subseteq [m]$ is a $k$-clique in $H$ (with $w_1, \dots, w_k$ pairwise distinct and $\{w_r, w_s\} \in E_H$ for all $1 \le r < s \le k$). Then $Q = \{(i, j, w_i, w_j) : 1 \le i < j \le k\} \subseteq S(H)$ has size $K$, and any two vertices in $Q$ are adjacent in $G_{m,k}$ via the injection $\pi(r) = w_r$.

($\Rightarrow$) Suppose $Q \subseteq S(H)$ is a $K$-clique in $G_{m,k}$. By the proof of Lemma 1, $Q$ contains at most one vertex for each of the $K$ pairs $(i, j)$ ($1 \le i < j \le k$); since $|Q| = K$, $Q$ contains a unique vertex $(i, j, u_{i,j}, v_{i,j})$ for every $1 \le i < j \le k$. Fix any $r \in [k]$. Since $k \ge 3$, $r$ appears in at least two pairs $(i, j)$; for any two vertices in $Q$ whose pairs share $r$, the adjacency condition in $G_{m,k}$ guarantees a common partial injection $\pi$, so the vertex label assigned to index $r$ is identical across all pairs containing $r$. Denote this well-defined value by $w_r \in [m]$. For every $1 \le r < s \le k$, the vertex $(r, s, w_r, w_s)$ lies in $Q \subseteq S(H)$, so $w_r \neq w_s$ (by definition of $V_{m,k}$) and $\{w_r, w_s\} \in E_H$ (by definition of $S(H)$). Hence $\{w_1, \dots, w_k\}$ is a $k$-clique in $H$. $\square$

## 3. Resolution of Open Question L635–637 ($\mathbf{NP}$-Completeness)

**Corollary 1.** There exists a deterministic polynomial-time constructible sequence of $n$-vertex graphs $(G_n)_{n \ge 1}$ and thresholds $K(n)$ such that $\operatorname{CLIQUE}_{\mathrm{ind}}(G_n, K(n))$ is $\mathbf{NP}$-complete.

*Proof.* For $n < N(6, 3) = 90$, set $G_n = \overline{K_n}$ and $K(n) = 1$. For $n \ge 90$, let $a = a(n) \ge 3$ be the largest integer with $N(2a, a) = \binom{a}{2} 2a(2a - 1) \le n$, set $K(n) = \binom{a}{2}$, and let $G_n$ be the disjoint union of $G_{2a, a}$ and $n - N(2a, a)$ isolated vertices.

- **Membership in $\mathbf{NP}$:** Given $n$-bit indicator vector $x$ of $S \subseteq V(G_n)$, construct $G_n$ and $K(n)$ in $\operatorname{poly}(n)$ time, nondeterministically guess $K(n)$ vertices in $S$, and verify pairwise adjacency in $O(n^2)$ time.
- **$\mathbf{NP}$-hardness:** Reduce from general $\operatorname{CLIQUE}$: given an instance $(H', t)$ with $|V(H')| = a_0$ and $1 \le t \le a_0$ (pad $H'$ with isolated vertices if needed so $a_0 \ge 3$), form a $2a_0$-vertex graph $H$ by taking $H'$ together with $a_0 - t$ universal vertices (adjacent to all of $H'$ and each other) and $t$ isolated vertices. Any $t$-clique in $H'$ extends with the $a_0 - t$ universal vertices to an $a_0$-clique in $H$; conversely, any $a_0$-clique in $H$ uses no isolated vertices and at most $a_0 - t$ universal vertices, leaving at least $t$ vertices forming a clique in $H'$. Setting $n = N(2a_0, a_0) = \operatorname{poly}(a_0)$ (so $a(n) = a_0$ and $G_n = G_{2a_0, a_0}$), Theorem 1 gives $G_n[S(H)]$ has a $K(n)$-clique iff $H$ has an $a_0$-clique iff $H'$ has a $t$-clique. The map $(H', t) \mapsto S(H) \in \{0,1\}^n$ runs in $\operatorname{poly}(|H'|)$ time. $\square$

## 4. Resolution of Open Question L619–620 (Exponential Converse Separation)

**Corollary 2.** For $k = \lfloor m^{1/4} \rfloor$ ($m \ge 81$, $n = N(m, k) \le m^{5/2}$):
1. $\operatorname{cc}(G_{m, k}) \le 10.3 \log_2 n + O(1) = O(\log n)$, whereas
2. $\operatorname{Depth}(G_{m, k}) \ge \operatorname{Depth}(G_{m, k}, K) = \Omega(m^{1/8} \log m) = \Omega(n^{1/20} \log n)$.

Thus no converse bound $\operatorname{Depth}(G) \le \operatorname{cc}(G) + \operatorname{polylog}(n)$ to Theorem 2 of `1203.5414v2` holds.

*Proof.*
1. **Communication upper bound:** Let $A, B \subseteq V_{m,k}$ be disjoint with $|A| + |B| > \omega(G_{m,k}) = K$ (Lemma 1). By Remark 1 of `1203.5414v2`, Alice and Bob spend $2$ bits checking whether $A$ and $B$ are cliques; if either fails, that player sends the two endpoints of an internal non-edge in $2\lceil \log_2 n \rceil$ bits and halts. Otherwise, both $A$ and $B$ are cliques, so each pair $(i, j)$ ($1 \le i < j \le k$) appears at most once in $A$ and at most once in $B$. Let $I_A, I_B \subseteq [K]$ be the sets of pairs $(i,j)$ appearing in $A$ and $B$, respectively; then $|I_A| = |A|$ and $|I_B| = |B|$, so $|I_A| + |I_B| > K$. Alice sends $a = |I_A|$ in $\lceil \log_2(K+1) \rceil \le \log_2 n + 1$ bits. Define $p_{I_A}, q_{I_B} \in \{0,1\}^K$ as the indicator of $I_A$ and the complement of the indicator of $I_B$. Since $|I_A| = a$ and $|\overline{I_B}| = K - |I_B| < a$, we have $\operatorname{Th}_a^K(p_{I_A}) = 1$ and $\operatorname{Th}_a^K(q_{I_B}) = 0$. Running the Karchmer–Wigderson protocol on Valiant's (1984) fanin-2 monotone circuit for $\operatorname{Th}_a^K$ of depth $\le 5.3 \log_2 K + O(1)$ locates a common pair $(i, j) \in I_A \cap I_B$ in at most $5.3 \log_2 n + O(1)$ bits. Alice then sends $(u_A, v_A) \in [m]^2$ for her unique vertex $(i, j, u_A, v_A) \in A$ in $2\lceil \log_2 m \rceil$ bits, and Bob sends $(u_B, v_B) \in [m]^2$ for his unique vertex $(i, j, u_B, v_B) \in B$ in $2\lceil \log_2 m \rceil$ bits. Since $A \cap B = \emptyset$, these two vertices are distinct, and since they share $(i, j)$, they are non-adjacent in $G_{m,k}$. Since $m \le n$, total communication is at most $(1 + 5.3 + 4)\log_2 n + O(1) \le 10.3 \log_2 n + O(1)$ bits (or $\le 4\log_2 n + O(1)$ in the internal-nonedge case).
2. **Monotone depth lower bound:** By Theorem 1, $\operatorname{CLIQUE}_{m, k}$ is a pure variable-identification monotone projection of $\operatorname{CLIQUE}_{\mathrm{ind}}(G_{m,k}, K)$. Hence any fanin-2 monotone circuit of depth $D$ computing $\operatorname{CLIQUE}_{\mathrm{ind}}(G_{m,k}, K)$ yields one of depth $\le D$ computing $\operatorname{CLIQUE}_{m, k}$. Any single-output fanin-2 circuit of depth $D$ unfolds to a formula of size at most $2^D - 1$, so its minimal circuit size $S$ satisfies $D \ge \log_2(S + 1)$. By Alon–Boppana (1987), for $3 \le k \le m^{1/4}$, any monotone circuit computing $\operatorname{CLIQUE}_{m,k}$ has size $S = m^{\Omega(\sqrt{k})}$, giving $\operatorname{Depth}(G_{m,k}) \ge \operatorname{Depth}(G_{m,k}, K) \ge \log_2(S + 1) = \Omega(\sqrt{k} \log m) = \Omega(m^{1/8} \log m) = \Omega(n^{1/20} \log n)$ (using $n \le \frac{1}{2} k^2 m^2 \le m^{5/2}$). $\square$
