# Proof: Classification of Twin-Free Graphs with Exactly $\frac{n}{d+1}$ Non-Forced Vertices

**Target:** Question in Foucaud–Perarnau, `arXiv:1103.3756v5` / *Electron. J. Combin.* **19**(1) (2012), `#P32`, §3.2 L844–847.

**Answer:**
- **For finite connected twin-free graphs** (the intended reading tied to Conjecture 1 / `\ref{conj}` in `1103.3756` L178, L838–850): **NO**, unconditionally. No integer $d$ admits infinitely many orders $n$ with a connected twin-free graph of maximum degree $d$ having exactly $\frac{n}{d+1}$ non-forced vertices. In fact, every such graph satisfies $|S| = 1$ and $n = d + 1$ (so for each fixed $d \ge 1$, only finitely many such graphs exist; and for $d = 0$, $K_1$ has $|S| = 0 \neq 1$).
- **For arbitrary (possibly disconnected) finite twin-free graphs without isolated vertices:** Without connectedness, disjoint unions of $t$ copies of $P_3$ ($d = 2, n = 3t$) or $t$ copies of $A_k + x$ ($d = 2k, n = t(2k+1)$) trivially achieve $|S| = \frac{n}{d+1}$ for infinitely many $n$. Our theorem characterizes *all* extremal graphs in this setting as precisely the disjoint unions of components of order $d+1$ each having exactly $1$ non-forced vertex (and a universal vertex).

---

## Main Theorem

**Theorem.** Let $G = (V, E)$ be a finite simple undirected twin-free graph without isolated vertices on $n = |V|$ vertices with maximum degree $d = \Delta(G) \ge 1$, and let $S \subseteq V$ be the set of non-forced vertices of $G$.

1. *(Connected case.)* If $G$ is connected and $|S| = \frac{n}{d+1}$, then $|S| = 1$ and $n = d + 1$. Moreover, the unique non-forced vertex $s \in S$ is universal ($N[s] = V$).
2. *(General case.)* Without assuming connectedness, $|S| = \frac{n}{d+1}$ holds if and only if every connected component $H$ of $G$ satisfies $|V(H)| = d + 1$, $\Delta(H) = d$, and $|S(H)| = 1$ (equivalently, each component $H$ has a unique non-forced vertex $s_H$, which is universal in $H$).

*(Note on $d = 0$: if $G$ is a finite connected twin-free graph with $d = 0$, then $G = K_1$ on $n = 1$ vertex. Since $\emptyset$ is not a dominating set of $K_1$, its unique vertex is forced, so $|S| = 0 \neq \frac{1}{0+1} = 1$.)*

---

## Notation and Basic Forcing Rules

For any vertex $u \in V$, let $N(u) = \{w \in V : uw \in E\}$ be its open neighborhood and $N[u] = N(u) \cup \{u\}$ its closed neighborhood. Because $G$ is simple and undirected, $u \in N[w] \iff w \in N[u]$ for all $u, w \in V$.

A graph $G$ is *twin-free* if $N[u] \neq N[v]$ for all distinct $u, v \in V$. A subset $C \subseteq V$ is an *identifying code* if:
- (domination) $N[u] \cap C \neq \emptyset$ for all $u \in V$, and
- (separation) $N[u] \cap C \neq N[v] \cap C$ for all distinct $u, v \in V$.

A vertex $v \in V$ is *forced* if $v$ belongs to every identifying code of $G$, and *non-forced* otherwise. Let $S \subseteq V$ be the set of non-forced vertices. Notice that $v$ is non-forced if and only if $V \setminus \{v\}$ is an identifying code of $G$ (since the conditions of domination and separation are upward-closed under adding vertices).

For $a, b, v \in V$, write $(a, b) \vdash v$ to mean
$$N[b] = N[a] \cup \{v\} \quad \text{and} \quad v \notin N[a].$$

**Observation (Forcing characterization).** Let $G$ be a finite twin-free graph without isolated vertices. A vertex $v \in V$ is forced if and only if there exist $a, b \in V$ such that $(a, b) \vdash v$.

*Proof.*
- ($\Leftarrow$) If $(a, b) \vdash v$, then $N[a] \cap (V \setminus \{v\}) = N[b] \cap (V \setminus \{v\})$ (and $a \neq b$ by (F1) below), so $V \setminus \{v\}$ fails separation and $v$ is forced.
- ($\Rightarrow$) Suppose $v$ is forced, so $V \setminus \{v\}$ is not an identifying code. For every $u \in V$, since $u$ is not isolated, $|N[u]| \ge 2$, so $N[u] \cap (V \setminus \{v\}) \neq \emptyset$; thus $V \setminus \{v\}$ dominates $V$. Therefore $V \setminus \{v\}$ fails separation for some distinct $x, y \in V$: $N[x] \setminus \{v\} = N[y] \setminus \{v\}$. Since $G$ is twin-free, $N[x] \neq N[y]$, so the symmetric difference $N[x] \Delta N[y]$ equals $\{v\}$. Relabeling $\{x, y\}$ as $\{a, b\}$ so that $v \in N[b] \setminus N[a]$ gives $N[b] = N[a] \cup \{v\}$ and $v \notin N[a]$, i.e., $(a, b) \vdash v$. $\square$

**Lemma 1 (Basic forcing rules).** Let $G$ be a finite simple undirected graph.
- **(F1)** If $(a, b) \vdash v$, then $a, b, v$ are pairwise distinct, $ab \in E$, $bv \in E$, $av \notin E$, and $|N[b]| = |N[a]| + 1$.
- **(F4)** If $(a, b) \vdash v$ and $(p, q) \vdash a$, then $p = v$ (so $(v, q) \vdash a$).
- **(F5)** If $(a, b) \vdash v$ and $(p, q) \vdash b$, then $q = v$ (so $(p, v) \vdash b$).

*Proof.*
- **(F1):** Since $a \in N[a]$ and $v \notin N[a]$, we have $a \neq v$. Since $v \in N[b]$ and $v \notin N[a]$, we have $a \neq b$. Since $a \in N[a] \subseteq N[b]$ and $a \neq b$, we have $ab \in E$, and by symmetry $b \in N[a]$; since $v \notin N[a]$, we get $b \neq v$. Hence $a, b, v$ are pairwise distinct. From $v \in N[b]$ and $v \neq b$ we get $bv \in E$; from $v \notin N[a]$ and $v \neq a$ we get $av \notin E$. Finally, $N[b] = N[a] \sqcup \{v\}$ implies $|N[b]| = |N[a]| + 1$.
- **(F4) & (F5):** First note that since $N[b] = N[a] \sqcup \{v\}$, symmetry of adjacency implies that for every $w \in V \setminus \{v\}$,
  $$a \in N[w] \iff w \in N[a] \iff w \in N[b] \iff b \in N[w]. \tag{$\ast$}$$
  - For **(F4)**, assume $(p, q) \vdash a$, so $N[q] \setminus N[p] = \{a\}$. By (F1), $v \notin N[a]$, so $a \notin N[v]$; since $a \in N[q]$, we have $q \neq v$. Suppose for contradiction that $p \neq v$. Then $p, q \in V \setminus \{v\}$. Since $a \in N[q]$ and $a \notin N[p]$, equivalence ($\ast$) gives $b \in N[q]$ and $b \notin N[p]$, so $b \in N[q] \setminus N[p] = \{a\}$, contradicting $a \neq b$ from (F1). Hence $p = v$.
  - For **(F5)**, assume $(p, q) \vdash b$, so $N[q] \setminus N[p] = \{b\}$. By (F1), $v \in N[b]$, so $b \in N[v]$; since $b \notin N[p]$, we have $p \neq v$. Suppose for contradiction that $q \neq v$. Then $p, q \in V \setminus \{v\}$. Since $b \in N[q]$ and $b \notin N[p]$, equivalence ($\ast$) gives $a \in N[q]$ and $a \notin N[p]$, so $a \in N[q] \setminus N[p] = \{b\}$, contradicting $a \neq b$ from (F1). Hence $q = v$. $\square$

---

## Self-Contained Proof of Bertrand's Dominating Set Lemma

**Lemma 2 (Bertrand 2001; `1103.3756` Lemma `\ref{lemma:takeout_vertex}`).** Let $G = (V, E)$ be a finite twin-free graph without isolated vertices. Then the set $S$ of non-forced vertices is a dominating set of $G$.

*(We include a completely self-contained proof directly from Lemma 1, requiring no external citations.)*

*Proof.* Suppose for contradiction that there exists a vertex $x_1 \in V$ with $N[x_1] \cap S = \emptyset$, so every vertex in $N[x_1]$ is forced. We prove by induction on $k \ge 1$ that there exist $2k + 1$ pairwise distinct vertices $x_1, \dots, x_k, y_1, \dots, y_{k+1} \in V$ such that:
- (a) $x_k \in N[x_1]$ and $y_{k+1} \in N[x_1]$;
- (b) $N[x_1] \supseteq N[x_2] \supseteq \dots \supseteq N[x_k]$ with $|N[x_{j-1}]| = |N[x_j]| + 1$ for all $2 \le j \le k$, and $y_1 \notin N[x_1]$;
- (c) $N[y_1] \subseteq N[y_2] \subseteq \dots \subseteq N[y_{k+1}]$ with $|N[y_{j+1}]| = |N[y_j]| + 1$ for all $1 \le j \le k$;
- (d) $(y_k, y_{k+1}) \vdash x_k$.

*Base case ($k = 1$):* Since $x_1 \in N[x_1]$, $x_1$ is forced. By the Observation, there exist $y_1, y_2 \in V$ with $(y_1, y_2) \vdash x_1$. By (F1), $x_1, y_1, y_2$ are pairwise distinct, $x_1 y_2 \in E$ (so $y_2 \in N[x_1]$), $x_1 y_1 \notin E$ (so $y_1 \notin N[x_1]$), $N[y_1] \subseteq N[y_2]$, and $|N[y_2]| = |N[y_1]| + 1$. Clearly $x_1 \in N[x_1]$, so (a)–(d) hold for $k = 1$.

*Inductive step ($k \to k + 1$):* Assume (a)–(d) hold for some $k \ge 1$.
1. By (a), $y_{k+1} \in N[x_1]$, so $y_{k+1}$ is forced. Choose $p, q \in V$ with $(p, q) \vdash y_{k+1}$. By (F5) applied to $(y_k, y_{k+1}) \vdash x_k$ and $(p, q) \vdash y_{k+1}$, we have $q = x_k$. Set $x_{k+1} := p$, so $(x_{k+1}, x_k) \vdash y_{k+1}$, i.e., $N[x_k] = N[x_{k+1}] \cup \{y_{k+1}\}$ and $y_{k+1} \notin N[x_{k+1}]$.
2. By (a), $x_k \in N[x_1]$, so $x_1 \in N[x_k]$. Since $x_1 \neq y_{k+1}$ by distinctness, $x_1 \in N[x_k] \setminus \{y_{k+1}\} = N[x_{k+1}]$, whence $x_{k+1} \in N[x_1]$.
3. We verify that $x_{k+1} \notin \{x_1, \dots, x_k, y_1, \dots, y_{k+1}\}$:
   - $x_{k+1} \neq y_{k+1}$ by (F1).
   - For every $1 \le j \le k$, (F1) and (b) give $|N[x_{k+1}]| = |N[x_k]| - 1 < |N[x_k]| \le |N[x_j]|$, so $x_{k+1} \neq x_j$.
   - For every $1 \le j \le k$, (c) gives $y_j \in N[y_j] \subseteq N[y_{k+1}]$, so by symmetry $y_{k+1} \in N[y_j]$; since $y_{k+1} \notin N[x_{k+1}]$, we have $x_{k+1} \neq y_j$.
4. Since $x_{k+1} \in N[x_1]$, $x_{k+1}$ is forced. Choose $r, s \in V$ with $(r, s) \vdash x_{k+1}$. By (F4) applied to $(x_{k+1}, x_k) \vdash y_{k+1}$ and $(r, s) \vdash x_{k+1}$, we have $r = y_{k+1}$. Set $y_{k+2} := s$, so $(y_{k+1}, y_{k+2}) \vdash x_{k+1}$, i.e., $N[y_{k+2}] = N[y_{k+1}] \cup \{x_{k+1}\}$ and $x_{k+1} \notin N[y_{k+1}]$.
5. By (a), $y_{k+1} \in N[x_1]$, so $x_1 \in N[y_{k+1}] \subseteq N[y_{k+2}]$, whence $y_{k+2} \in N[x_1]$.
6. We verify that $y_{k+2} \notin \{x_1, \dots, x_{k+1}, y_1, \dots, y_{k+1}\}$:
   - $y_{k+2} \neq x_{k+1}$ by (F1).
   - For every $1 \le j \le k + 1$, (F1) and (c) give $|N[y_{k+2}]| = |N[y_{k+1}]| + 1 > |N[y_{k+1}]| \ge |N[y_j]|$, so $y_{k+2} \neq y_j$.
   - For every $1 \le j \le k$, (c) gives $y_1 \in N[y_1] \subseteq N[y_{k+2}]$, whereas (b) gives $N[x_j] \subseteq N[x_1]$ and $y_1 \notin N[x_1]$, so $y_1 \notin N[x_j]$. Hence $y_{k+2} \neq x_j$.
7. Thus $x_1, \dots, x_{k+1}, y_1, \dots, y_{k+2}$ are $2(k+1) + 1$ pairwise distinct vertices satisfying (a)–(d) for $k + 1$ (since $N[x_k] = N[x_{k+1}] \sqcup \{y_{k+1}\}$ gives $N[x_k] \supseteq N[x_{k+1}]$ and $|N[x_k]| = |N[x_{k+1}]| + 1$, and $N[y_{k+2}] = N[y_{k+1}] \sqcup \{x_{k+1}\}$ gives $N[y_{k+1}] \subseteq N[y_{k+2}]$ and $|N[y_{k+2}]| = |N[y_{k+1}]| + 1$).

Setting $k = |V|$ yields $2|V| + 1 > |V|$ distinct vertices in $V$, a contradiction. $\square$

---

## Proof of the Main Theorem

### Part 1: Connected Case

Let $G = (V, E)$ be a finite connected twin-free graph on $n$ vertices with maximum degree $d \ge 1$, and suppose $|S| = \frac{n}{d+1}$ (equivalently, $n = (d + 1)|S|$).

#### Step 1: Partition into closed neighborhoods of $S$

By Lemma 2, $S$ is a dominating set of $G$, so $V = \bigcup_{s \in S} N[s]$. Since $|N[s]| \le d + 1$ for every $s \in S$,
$$n = |V| = \left|\bigcup_{s \in S} N[s]\right| \le \sum_{s \in S} |N[s]| \le |S|(d + 1) = n.$$
Every inequality must be an equality. Therefore:
- For every $s \in S$, $|N[s]| = d + 1$ (so $\deg(s) = d$).
- Writing $B_s := N[s]$ for each $s \in S$, the family $\{B_s : s \in S\}$ is a partition of $V$ into pairwise disjoint sets.

In particular, every vertex $x \in V$ belongs to a unique block $B_{\pi(x)}$, defining a map $\pi : V \to S$. By symmetry of adjacency, for any $x \in V$ and $s \in S$, we have $s \in N[x] \iff x \in N[s] = B_s \iff s = \pi(x)$. Thus
$$N[x] \cap S = \{\pi(x)\} \quad \text{for every } x \in V.$$
(Note also that $\pi(s) = s$ for every $s \in S$, and $S$ is an independent set since $s' \in N[s] \cap S = \{s\}$ for any $s' \in N[s] \cap S$.)

We immediately obtain two further forcing properties:
- **(F2)** If $v \notin S$ and $(a, b) \vdash v$, then $N[b] \cap S = (N[a] \cup \{v\}) \cap S = N[a] \cap S$, so $\pi(a) = \pi(b)$.
- **(F3)** If $(a, b) \vdash v$, then $a \notin S$. Indeed, if $a \in S$, then by (F1), $|N[b]| = |N[a]| + 1 = (d + 1) + 1 = d + 2$, contradicting $|N[b]| \le \Delta(G) + 1 = d + 1$.

#### Step 2: No cross-forcing

Let
$$\mathcal{X} := \{(a, b, v) \in V^3 : v \notin S,\; (a, b) \vdash v,\; \pi(b) \neq \pi(v)\}.$$
We claim that $\mathcal{X} = \emptyset$. Suppose for contradiction that $\mathcal{X} \neq \emptyset$. Since $V$ is finite, choose $(a, b, v) \in \mathcal{X}$ maximizing $|N[b]|$.

1. We have $b \notin S$: if $b \in S$, then $v \in N[b] = B_b$ implies $\pi(v) = b = \pi(b)$, contradicting $\pi(b) \neq \pi(v)$.
2. Since $b$ is forced, by the Observation there exist $p, q \in V$ with $(p, q) \vdash b$. By (F5) applied to $(a, b) \vdash v$ and $(p, q) \vdash b$, we have $q = v$, so $(p, v) \vdash b$.
3. Since $b \notin S$, (F2) gives $\pi(p) = \pi(v)$. Since $\pi(v) \neq \pi(b)$, we have $\pi(p) \neq \pi(b)$.
4. By (F3) applied to $(p, v) \vdash b$, we have $p \notin S$, so $p$ is forced.
5. By the Observation, there exist $r, c \in V$ with $(r, c) \vdash p$. By (F4) applied to $(p, v) \vdash b$ and $(r, c) \vdash p$, we have $r = b$, so $(b, c) \vdash p$.
6. Since $p \notin S$, (F2) gives $\pi(c) = \pi(b)$. Since $\pi(b) \neq \pi(p)$, we have $\pi(c) \neq \pi(p)$. Thus $(b, c, p) \in \mathcal{X}$.
7. By (F1) applied to $(b, c) \vdash p$, $|N[c]| = |N[b]| + 1 > |N[b]|$, contradicting the maximality of $|N[b]|$.

Hence $\mathcal{X} = \emptyset$. Combining this with (F2), **for every $(a, b) \vdash v$ with $v \notin S$, we have $\pi(a) = \pi(b) = \pi(v)$.**

#### Step 3: No boundary vertex sits in the upper slot of a forcing

Define the set of *boundary vertices*
$$C := \{u \in V : \exists w \in N(u) \text{ with } \pi(w) \neq \pi(u)\}.$$
Observe that $C \cap S = \emptyset$: for any $s \in S$, every $w \in N(s)$ lies in $N[s] = B_s$, so $\pi(w) = s = \pi(s)$.

Let
$$\mathcal{Y} := \{(a, b, v) \in V^3 : v \notin S,\; (a, b) \vdash v,\; b \in C\}.$$
We claim that $\mathcal{Y} = \emptyset$. Suppose for contradiction that $\mathcal{Y} \neq \emptyset$, and choose $(a, b, v) \in \mathcal{Y}$ maximizing $|N[b]|$.

1. Since $b \in C$ and $C \cap S = \emptyset$, we have $b \notin S$, so $b$ is forced.
2. By the Observation and (F5) applied to $(a, b) \vdash v$, there exists $p \in V$ with $(p, v) \vdash b$.
3. By (F3) applied to $(p, v) \vdash b$, we have $p \notin S$, so $p$ is forced.
4. By the Observation and (F4) applied to $(p, v) \vdash b$, there exists $c \in V$ with $(b, c) \vdash p$.
5. Since $p \notin S$, Step 2 gives $\pi(b) = \pi(c) = \pi(p)$.
6. Since $b \in C$, there exists $w \in N(b)$ with $\pi(w) \neq \pi(b)$. Since $N[c] = N[b] \cup \{p\}$, we have $w \in N[c]$. Moreover, $\pi(w) \neq \pi(b) = \pi(c)$ implies $w \neq c$, so $w \in N(c)$. Therefore $c \in C$.
7. Thus $(b, c, p) \in \mathcal{Y}$, and by (F1), $|N[c]| = |N[b]| + 1 > |N[b]|$, contradicting the maximality of $|N[b]|$.

Hence $\mathcal{Y} = \emptyset$.

**Corollary of Steps 2–3.** If $(a, b) \vdash v$ with $v \notin S$, then $a \notin C$. Indeed, if $a \in C$, pick $w \in N(a)$ with $\pi(w) \neq \pi(a)$. By Step 2, $\pi(a) = \pi(b) = \pi(v)$. Since $N[b] = N[a] \cup \{v\}$, we have $w \in N[b]$ and $w \neq b$ (since $\pi(w) \neq \pi(b)$), so $w \in N(b)$ and hence $b \in C$, giving $(a, b, v) \in \mathcal{Y}$, contradiction.

#### Step 4: Conclusion $|S| = 1$

Suppose for contradiction that $|S| \ge 2$. Since $\{B_s : s \in S\}$ partitions $V$ into at least two nonempty sets and $G$ is connected, there exists an edge $uw \in E$ with $\pi(u) \neq \pi(w)$. Then $u \in C$, and hence $u \notin S$, so $u$ is forced.

By the Observation, there exist $a, b \in V$ with $(a, b) \vdash u$.
- **Case 1: $b \notin S$.** Then $b$ is forced. By the Observation and (F5) applied to $(a, b) \vdash u$, there exists $p \in V$ with $(p, u) \vdash b$. Since $b \notin S$ and $u \in C$, we have $(p, u, b) \in \mathcal{Y}$, contradicting Step 3.
- **Case 2: $b \in S$.** By (F3) applied to $(a, b) \vdash u$, we have $a \notin S$, so $a$ is forced. By the Observation and (F4) applied to $(a, b) \vdash u$, there exists $q \in V$ with $(u, q) \vdash a$. Since $a \notin S$ and $u \in C$, this contradicts the Corollary of Steps 2–3.

Both cases yield a contradiction. Hence $|S| = 1$ (since $S$ is nonempty by Lemma 2). From $n = (d + 1)|S|$ we obtain $n = d + 1$. Writing $S = \{s\}$, Step 1 gives $|N[s]| = d + 1 = n$, so $s$ is universal in $G$. This completes Part 1.

---

### Part 2: General (Possibly Disconnected) Case

Let $G = (V, E)$ be a finite twin-free graph without isolated vertices, with maximum degree $d \ge 1$ and connected components $H_1, \dots, H_t$ ($t \ge 1$). Each $H_i$ is connected, twin-free (since closed neighborhoods in $H_i$ coincide with closed neighborhoods in $G$), and without isolated vertices, so $1 \le d_i := \Delta(H_i) \le d$.

Moreover, forcing is local to connected components: if $(a, b) \vdash v$ in $G$, then by (F1) we have $ab, bv \in E$, so $a, b, v$ all lie in the same connected component $H_i$, and $(a, b) \vdash v$ holds in $H_i$ (and conversely). Therefore $S(G) = \bigsqcup_{i=1}^t S(H_i)$.

By Lemma 2 applied to each $H_i$, $S(H_i)$ dominates $V(H_i)$, so $|V(H_i)| \le \sum_{s \in S(H_i)} |N[s]| \le |S(H_i)|(d_i + 1)$, giving $|S(H_i)| \ge \frac{|V(H_i)|}{d_i + 1} \ge \frac{|V(H_i)|}{d + 1}$. Summing over $i = 1, \dots, t$ yields
$$|S(G)| = \sum_{i=1}^t |S(H_i)| \ge \sum_{i=1}^t \frac{|V(H_i)|}{d_i + 1} \ge \sum_{i=1}^t \frac{|V(H_i)|}{d + 1} = \frac{n}{d + 1}.$$
- ($\Leftarrow$) If every $H_i$ satisfies $|V(H_i)| = d + 1$ and $|S(H_i)| = 1$, then $|S(G)| = t = \frac{t(d+1)}{d+1} = \frac{n}{d+1}$.
- ($\Rightarrow$) If $|S(G)| = \frac{n}{d+1}$, then both inequalities above must be equalities for every $i = 1, \dots, t$. Hence $d_i = d$ (as $|V(H_i)| \ge 1$) and $|S(H_i)| = \frac{|V(H_i)|}{d + 1}$ for every $i$. By Part 1 applied to each connected component $H_i$, we get $|S(H_i)| = 1$ and $|V(H_i)| = d + 1$ (with a universal non-forced vertex $s_{H_i}$). $\square$

---

## Non-Vacuity and Extremal Examples

1. **Connected family ($A_k + x$, $k \ge 1$):** From `1103.3756` L828–836, let $V(A_k) = \{x_1, \dots, x_{2k}\}$ with $x_i x_j \in E \iff 1 \le |i - j| \le k - 1$, and add a universal vertex $x$. Then $n = 2k + 1$, $d = 2k$, and $S = \{x\}$ (so $|S| = 1 = \frac{n}{d+1}$).
2. **Additional connected example for $d = 4$:** The wheel $W_5 = C_4 + x$ on $n = 5$ vertices has $d = 4$ and $S = \{x\}$ (since for each $u \in V(C_4)$ with antipode $\bar{u}$, $(u, x) \vdash \bar{u}$), giving a second non-isomorphic extremal graph for $d = 4$ alongside $A_2 + x = P_4 + x$.
3. **Disconnected families (showing connectedness is essential):** $G = t P_3$ ($t \ge 1$) has $n = 3t$, $d = 2$, is twin-free with no isolated vertices, and has $|S(G)| = t = \frac{n}{d+1}$; similarly $t(A_k + x)$ achieves $n = t(2k+1)$, $d = 2k$, $|S(G)| = t = \frac{n}{d+1}$.
4. **Finite check (`verify.py`):** Exhaustively verifies the Observation, Lemma 1, Lemma 2, Steps 2–3, and Parts 1–2 on all finite twin-free graphs without isolated vertices for $n = 2, 3, 4, 5, 6$ (both connected and disconnected), on all $32,768$ graphs of the form $H + x$ for $n = 7, d = 6$, on $A_k + x$ for $k = 1, \dots, 5$, on $W_5$, on $t P_3$ ($t = 1, \dots, 4$) and $2(A_2 + x)$, and on $K_1$ ($d = 0$).
