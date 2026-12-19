# Proof: $\mathsf{W}[1]$-Hardness of $\ell$-CDME($S$) and $\ell$-DME($S$) for Every Fixed $\ell \ge 3$ and $S \in \{\{\mathrm{ed}\}, \{\mathrm{ea}\}\}$

**Target:** `targets/dghp-1410.6863-cdme-mod-d/`
**Primary Sources:**
- K. K. Dabrowski, P. A. Golovach, P. van 't Hof, and D. Paulusma, *"Editing to Eulerian Graphs"*, *FSTTCS 2014* (*LIPIcs* **29**:97–108, `doi:10.4230/LIPIcs.FSTTCS.2014.97`) / *J. Comput. Syst. Sci.* **82**(2):213–228 (2016, `doi:10.1016/j.jcss.2015.10.003`), `arXiv:1410.6863` (`editing-euler-journal.tex` L1605–1639).
- C. Crespelle, P. G. Drange, F. V. Fomin, and P. A. Golovach, *"A survey of parameterized algorithms and the complexity of edge modification"*, *Comput. Sci. Rev.* **48**:100556 (2023, `doi:10.1016/j.cosrev.2023.100556`), `arXiv:2001.06867v2` (`anonymization-degrees.tex` L169–180).

**Verbatim Open Problem (`arXiv:2001.06867v2`, `anonymization-degrees.tex` L175–180):**
> *"Investigate the parameterized complexity of the variants of `CPCE(S)` for $S \subseteq \{\textrm{edge deletion}, \textrm{edge addition}\}$, where a positive integer $d$ is given, the parity function $f$ is replaced by a function $f \colon V(G) \to \{0, \ldots, d-1\}$ and where the aim is to obtain a connected graph $G'$ such that for every $v \in V(G')$, $d_{G'}(v) \equiv f(v) \pmod d$? Additionally, what can be said if we remove the connectivity restriction?"*

---

## 1. Definitions and Main Results

All graphs in this proof are finite, simple, and undirected. Fix an integer $\ell \ge 3$ (the survey writes $d$ for $\ell$).

- **`ℓ-CDME({ed})` (resp. `ℓ-DME({ed})`):** Given a simple connected graph $G = (V, E)$, a target residue function $\delta : V \to \{0, \dots, \ell - 1\}$, and a parameter $k \in \mathbb{N}$, decide whether there exists an edge subset $F \subseteq E$ with $|F| \le k$ such that $G - F$ satisfies $\deg_{G - F}(v) \equiv \delta(v) \pmod \ell$ for every $v \in V$ (and, for `ℓ-CDME({ed})`, $G - F$ is connected).
- **`ℓ-CDME({ea})` (resp. `ℓ-DME({ea})`):** Given a simple connected graph $G = (V, E)$, $\delta : V \to \{0, \dots, \ell - 1\}$, and $k \in \mathbb{N}$, decide whether there exists a set of non-edges $A \subseteq \binom{V}{2} \setminus E$ with $|A| \le k$ such that $G + A$ satisfies $\deg_{G + A}(v) \equiv \delta(v) \pmod \ell$ for every $v \in V$ (and, for `ℓ-CDME({ea})`, $G + A$ is connected).

*(For any fixed $\ell \ge 2$, the case $\ell = 2$ with $S = \{\mathrm{ea}\}$ or $\{\mathrm{ea}, \mathrm{ed}\}$ is in $\mathsf{P}$ by Dabrowski et al. 2014/2016, and $\ell = 2$ with $S = \{\mathrm{ed}\}$ is $\mathsf{NP}$-complete and $\mathsf{FPT}$ parameterized by $k$ by Cygan et al. *Algorithmica* 2014. Thus the jump from $\ell = 2$ to $\ell = 3$ causes a complexity phase transition from $\mathsf{FPT}$ to $\mathsf{W}[1]$-hardness for $S = \{\mathrm{ed}\}$, and from $\mathsf{P}$ to $\mathsf{W}[1]$-hardness for $S = \{\mathrm{ea}\}$!)*

> **Theorem 1 (`S = {ed}`, connected and disconnected):**
> For every fixed integer $\ell \ge 3$, both **`ℓ-CDME({ed})`** and **`ℓ-DME({ed})`** are $\mathsf{NP}$-complete and **$\mathsf{W}[1]$-hard parameterized by $k$** on finite simple graphs (with connected input graphs).

> **Theorem 2 (`S = {ea}`, connected and disconnected):**
> For every fixed integer $\ell \ge 3$, both **`ℓ-CDME({ea})`** and **`ℓ-DME({ea})`** are $\mathsf{NP}$-complete and **$\mathsf{W}[1]$-hard parameterized by $k$** on finite simple graphs (with connected input graphs).

### Scope Boundary (Explicitly Open Subcase)
This proof settles $S = \{\mathrm{ed}\}$ and $S = \{\mathrm{ea}\}$ (both connected and disconnected, for every fixed $\ell \ge 3$, and hence also parameterized by $k + \ell$). It does **not** settle the mixed case $S = \{\mathrm{ea}, \mathrm{ed}\}$ (in particular, `3-CDME({ea, ed})` asked in `arXiv:1410.6863` L1638), which remains open. Note also that Theorems 1–2 establish $\mathsf{W}[1]$-hardness (and $\mathsf{NP}$-completeness), not $\mathsf{W}[1]$-membership.

---

## 2. Proof of Theorem 1 (`ℓ-DME({ed})` and `ℓ-CDME({ed})`)

Membership in $\mathsf{NP}$ is immediate: a subset $F \subseteq E$ with $|F| \le k$ is verifiable in polynomial time (size, degree congruences modulo $\ell$, and connectivity via BFS for `ℓ-CDME({ed})`).

We give a parameterized polynomial-time reduction from **`Multicolored Clique`** (known to be $\mathsf{W}[1]$-complete parameterized by $k$; Fellows, Hermelin, Rosamond, and Vialette, *TCS* **410**(1):53–61, 2009). Let $(H, k)$ be an instance of `Multicolored Clique`, where $V(H) = V_1 \sqcup \dots \sqcup V_k$ is partitioned into $k$ pairwise disjoint independent sets. For $1 \le i < j \le k$, let $E_{i, j} := \{uv \in E(H) : u \in V_i,\, v \in V_j\}$.

If $k \le 2$, we solve $(H, k)$ in polynomial time and output a trivial constant-size YES- or NO-instance (for a YES-instance, $G = K_2$, $\delta \equiv 1$, $k' = 0$; for a NO-instance, $G = K_2$, $\delta \equiv 0$, $k' = 0$). Similarly, if any $V_i = \emptyset$ or any $E_{i, j} = \emptyset$, output the trivial NO-instance. Henceforth assume $k \ge 3$, every $V_i \neq \emptyset$, and every $E_{i, j} \neq \emptyset$.

### 2.1 Parameters
Set
$$M := (\ell - 1)(k - 1), \qquad t := \max\!\left(\ell - 1,\; \left\lceil \frac{M - 1}{\ell - 2} \right\rceil\right), \qquad L := t(\ell - 2) + 1.$$
Because $\ell \ge 3$, we have $\ell - 2 \ge 1$, so $t$ is a well-defined positive integer satisfying $t \ge \ell - 1 \ge 2$ and $L \ge M$. Define the non-negative slack
$$s := L - M \ge 0,$$
and write $s = q t + \rho$ with integers $q \ge 0$ and $0 \le \rho < t$. Set the deletion budget to
$$k' := k\bigl(1 + t(\ell - 1)\bigr) + \binom{k}{2}\ell.$$
Observe that $t = O(\ell k)$ and $k' = O(\ell^2 k^2)$, so $k'$ is bounded by a function of $k$ alone (for fixed $\ell \ge 3$).

### 2.2 Construction of the Base Graph $G_0$ and Excess Function $b : V(G_0) \to \{0, \dots, \ell - 1\}$

We construct a simple graph $G_0 = (V_0, E_0)$ and an excess function $b : V_0 \to \{0, \dots, \ell - 1\}$ (meaning that a deletion set $F \subseteq E_0$ satisfies the degree congruences iff $\deg_F(v) \equiv b(v) \pmod \ell$ for all $v \in V_0$).

1. **Color-class roots and slack sinks.** For each $i \in [k]$:
   - Create one root vertex $r_i$ with $b(r_i) := 1$.
   - Create $q$ slack vertices $z_{i, 1}, \dots, z_{i, q}$ with multiplicity $m_{i, a} := t$ and excess $b(z_{i, a}) := t \bmod \ell$; if $\rho > 0$, create one additional slack vertex $z_{i, q+1}$ with multiplicity $m_{i, q+1} := \rho$ and excess $b(z_{i, q+1}) := \rho \bmod \ell$. Let $Z_i$ denote the set of slack vertices for class $i$; then $\sum_{z \in Z_i} m_z = s$ and $1 \le m_z \le t$ for every $z \in Z_i$.

2. **Port vertices and vertex-selector trees $S(u)$.** For each $i \in [k]$ and each $u \in V_i$:
   - For each $j \in [k] \setminus \{i\}$, create one port vertex $p_{u, j}$ with $b(p_{u, j}) := 0$.
   - Create $t$ internal vertices $x_{u, 0}, x_{u, 1}, \dots, x_{u, t-1}$, each with $b(x_{u, c}) := 0$.
   - Add the $t$ **backbone edges** forming the path $r_i - x_{u, t-1} - x_{u, t-2} - \dots - x_{u, 0}$.
   - Define the cyclic **slot sequence** $\sigma_0, \sigma_1, \dots, \sigma_{L - 1}$ by $\sigma_a := x_{u,\, a \bmod t}$ for $0 \le a < L$.
     - Since $L = t(\ell - 2) + 1$, vertex $x_{u, 0}$ appears exactly $\ell - 1$ times in $(\sigma_0, \dots, \sigma_{L-1})$, and each $x_{u, c}$ ($1 \le c \le t - 1$) appears exactly $\ell - 2$ times.
   - Partition the index set $\{0, 1, \dots, L - 1\}$ into contiguous intervals:
     - $k - 1$ intervals of length $\ell - 1$, one for each $j \in [k] \setminus \{i\}$ (total length $(k - 1)(\ell - 1) = M$), and
     - for each $z \in Z_i$, one interval of length $m_z$ (total length $\sum_{z \in Z_i} m_z = s = L - M$).
   - For every index $a$ in the interval assigned to target vertex $w \in \{p_{u, j} : j \neq i\} \cup Z_i$, add the **leaf edge** $\{\sigma_a, w\}$.
   - Let $E(S(u))$ be the set of all $t + L = 1 + t(\ell - 1)$ edges (backbone plus leaf edges) created for $u$.

   **Simplicity and exact degree check for $S(u)$:** Every target $w$ is assigned a contiguous interval of length at most $\max(\ell - 1, t) = t$. Since any $\le t$ consecutive integers are pairwise distinct modulo $t$, no target $w$ receives two edges from the same $x_{u, c}$, so $E(S(u))$ is simple (and no target coincides with $r_i$ or any $x_{u, c}$). In $G_0$, each internal vertex $x_{u, c}$ has no other incident edges, so its exact degree in $G_0$ is:
   - for $c = 0$: $1$ backbone edge ($\{x_{u, 0}, x_{u, 1}\}$) plus $\ell - 1$ leaf edges $= \ell$;
   - for $1 \le c \le t - 2$: $2$ backbone edges ($\{x_{u, c-1}, x_{u, c}\}$, $\{x_{u, c}, x_{u, c+1}\}$) plus $\ell - 2$ leaf edges $= \ell$;
   - for $c = t - 1$: $2$ backbone edges ($\{x_{u, t-2}, x_{u, t-1}\}$, $\{x_{u, t-1}, r_i\}$) plus $\ell - 2$ leaf edges $= \ell$.
   *(Since $t \ge 2$, the cases $c = 0$ and $c = t - 1$ are distinct.)*

3. **Pair-class roots and edge-selector stars $W(e)$.**
   - For each pair $1 \le i < j \le k$, create $\ell - 2 \ge 1$ distinct pair-root vertices $c_{i, j}^{(1)}, \dots, c_{i, j}^{(\ell - 2)}$, each with $b(c_{i, j}^{(a)}) := 1$.
   - For each edge $e = uv \in E_{i, j}$ (with $u \in V_i, v \in V_j$), create one edge vertex $w_e$ with $b(w_e) := 0$, and add the $\ell$ edges
     $$E(W(e)) := \bigl\{\{p_{u, j}, w_e\},\, \{p_{v, i}, w_e\}\bigr\} \cup \bigl\{\{c_{i, j}^{(a)}, w_e\} : 1 \le a \le \ell - 2\bigr\}.$$
   Clearly $E(W(e))$ is simple, $\deg_{G_0}(w_e) = \ell$, and $w_e$ has no other incident edges.

4. **Partition of $E_0$.** Every edge of $E(S(u))$ has at least one endpoint in $X_u := \{x_{u, 0}, \dots, x_{u, t-1}\}$, and every edge of $E(W(e))$ has endpoint $w_e$. Since the sets $X_u$ ($u \in V(H)$) and $\{w_e\}$ ($e \in E(H)$) are pairwise disjoint and contain all endpoints of edges in $E_0$, the graph $G_0$ is simple and its edge set partitions into pairwise disjoint sets:
   $$E_0 = \bigsqcup_{u \in V(H)} E(S(u)) \;\sqcup\; \bigsqcup_{e \in E(H)} E(W(e)).$$

*(Note: For **`ℓ-DME({ed})`**, the output instance is $(G_0, \delta_0, k')$ where $\delta_0(v) := (\deg_{G_0}(v) - b(v)) \bmod \ell$; to guarantee even the input graph $G_0$ is connected if desired, use the connected graph $G$ below, since every YES/NO equivalence holds identically!)*

### 2.3 Enforcing Connectivity (`ℓ-CDME({ed})`)

Construct $G = (V, E)$ from $G_0$ by adding:
- one global hub vertex $h$ with $b(h) := 0$, and
- for every vertex $v \in V_0$, one guard vertex $y_v$ with $b(y_v) := 0$ and the two edges $\{v, y_v\}$ and $\{y_v, h\}$.

Set $\delta(v) := (\deg_G(v) - b(v)) \bmod \ell$ for all $v \in V$. Then $G$ is simple and connected, $|V| = 2|V_0| + 1$, $|E| = |E_0| + 2|V_0|$, and the construction runs in time polynomial in $|V(H)| + |E(H)|$ and $\ell$ (with $k' = O(\ell^2 k^2)$ depending only on $k$ for fixed $\ell$).

*(Note: Even for `ℓ-DME({ed})`, the exact same instance $(G, \delta, k')$ works verbatim because the guard edges are undeletable in every valid solution regardless of connectivity!)*

### 2.4 Proof of Correctness

First observe the **undeletable guard lemma**: let $F \subseteq E$ be any edge set satisfying $\deg_F(v) \equiv b(v) \pmod \ell$ for all $v \in V$. For every $v \in V_0$, the guard vertex $y_v$ has $\deg_G(y_v) = 2 < \ell$ and $b(y_v) = 0$. The only integer in $\{0, 1, 2\}$ congruent to $0 \pmod \ell$ is $0$, so $\deg_F(y_v) = 0$. Thus neither $\{v, y_v\}$ nor $\{y_v, h\}$ lies in $F$. Consequently:
1. $F \subseteq E_0$;
2. $G - F$ contains the spanning subgraph formed by all edges $\{v, y_v\}$ and $\{y_v, h\}$ ($v \in V_0$), so $G - F$ is connected (radius $\le 2$ from $h$); and
3. $\deg_F(h) = 0 = b(h)$.

Hence $F \subseteq E$ is a solution to either `ℓ-CDME({ed})` or `ℓ-DME({ed})` on $(G, \delta, k')$ if and only if $F \subseteq E_0$, $|F| \le k'$, and $\deg_F(v) \equiv b(v) \pmod \ell$ for all $v \in V_0$.

**($\Rightarrow$) Multicolored clique implies YES.**
Suppose $\{u_1, \dots, u_k\}$ is a $k$-clique in $H$ with $u_i \in V_i$. For each $1 \le i < j \le k$, let $e_{i, j} := u_i u_j \in E_{i, j}$. Define
$$F := \bigsqcup_{i=1}^k E(S(u_i)) \;\sqcup\; \bigsqcup_{1 \le i < j \le k} E(W(e_{i, j})) \subseteq E_0.$$
Then $|F| = k(1 + t(\ell - 1)) + \binom{k}{2}\ell = k'$. We check $\deg_F(v) \equiv b(v) \pmod \ell$ for every $v \in V_0$:
- $r_i$ ($i \in [k]$): receives exactly $1$ edge $\{r_i, x_{u_i, t-1}\}$, so $\deg_F(r_i) = 1 = b(r_i)$.
- $x_{u, c}$ ($u \in V_i$): receives all $\ell$ edges if $u = u_i$ ($\ell \equiv 0 \pmod \ell$), and $0$ edges otherwise ($0 \equiv 0 \pmod \ell$).
- $z \in Z_i$: receives $m_z$ edges from $S(u_i)$ and $0$ from all other $S(u)$, so $\deg_F(z) = m_z \equiv b(z) \pmod \ell$.
- $c_{i, j}^{(a)}$ ($1 \le i < j \le k,\, 1 \le a \le \ell - 2$): receives exactly $1$ edge $\{c_{i, j}^{(a)}, w_{e_{i, j}}\}$, so $\deg_F(c_{i, j}^{(a)}) = 1 = b(c_{i, j}^{(a)})$.
- $w_e$ ($e \in E_{i, j}$): receives all $\ell$ edges if $e = e_{i, j}$ ($\ell \equiv 0 \pmod \ell$), and $0$ edges otherwise ($0 \equiv 0 \pmod \ell$).
- $p_{u, j}$ ($u \in V_i, j \neq i$): if $u = u_i$, it receives $\ell - 1$ edges from $S(u_i)$ and $1$ edge from $W(e_{\min(i,j), \max(i,j)})$ (since $u_i$ is an endpoint of $e_{\min(i,j), \max(i,j)}$!), giving $\deg_F(p_{u_i, j}) = \ell \equiv 0 = b(p_{u_i, j}) \pmod \ell$. If $u \neq u_i$, it receives $0$ edges from $S(u)$ and $0$ edges from $W(e_{\min(i,j), \max(i,j)})$ (since $u$ is not an endpoint of $u_i u_j$), giving $\deg_F(p_{u, j}) = 0 = b(p_{u, j})$.

By the guard lemma, $G - F$ is connected and satisfies $\deg_{G-F}(v) \equiv \delta(v) \pmod \ell$ for all $v \in V$.

**($\Leftarrow$) YES implies multicolored clique.**
Suppose $F \subseteq E$ satisfies $|F| \le k'$, $\deg_F(v) \equiv b(v) \pmod \ell$ for all $v \in V$. By the guard lemma, $F \subseteq E_0$.

- *Step 1 (forcing one selector tree per color class):* Fix any $i \in [k]$. Since $b(r_i) = 1$, we have $\deg_F(r_i) \ge 1$, so there exists at least one vertex $u_i \in V_i$ such that $\{r_i, x_{u_i, t-1}\} \in F$. We show by downward induction on $c = t - 1, t - 2, \dots, 0$ that all $\ell$ edges of $G_0$ incident to $x_{u_i, c}$ belong to $F$. For $c = t - 1$, $x_{u_i, t-1}$ has $\{r_i, x_{u_i, t-1}\} \in F$, so $1 \le \deg_F(x_{u_i, t-1}) \le \deg_{G_0}(x_{u_i, t-1}) = \ell$; since $b(x_{u_i, t-1}) = 0$, this forces $\deg_F(x_{u_i, t-1}) = \ell$, so all $\ell$ incident edges — in particular $\{x_{u_i, t-1}, x_{u_i, t-2}\}$ — belong to $F$. For $c < t - 1$, the inductive hypothesis gives $\{x_{u_i, c+1}, x_{u_i, c}\} \in F$, so $1 \le \deg_F(x_{u_i, c}) \le \ell$ and $\deg_F(x_{u_i, c}) \equiv 0 \pmod \ell$ again forces all $\ell$ incident edges of $x_{u_i, c}$ into $F$. Hence $E(S(u_i)) \subseteq F$ for every $i \in [k]$.

- *Step 2 (forcing one edge star per color pair):* Fix any pair $1 \le i < j \le k$. Since $\ell \ge 3$, vertex $c_{i, j}^{(1)}$ exists and has $b(c_{i, j}^{(1)}) = 1$, so $\deg_F(c_{i, j}^{(1)}) \ge 1$. Thus there exists at least one edge $e_{i, j} \in E_{i, j}$ such that $\{c_{i, j}^{(1)}, w_{e_{i, j}}\} \in F$. Since $1 \le \deg_F(w_{e_{i, j}}) \le \deg_{G_0}(w_{e_{i, j}}) = \ell$ and $b(w_{e_{i, j}}) = 0$, we obtain $\deg_F(w_{e_{i, j}}) = \ell$, hence $E(W(e_{i, j})) \subseteq F$.

- *Step 3 (exact budget tightness):* Because the sets $E(S(u_1)), \dots, E(S(u_k))$ and $E(W(e_{i, j}))$ ($1 \le i < j \le k$) are pairwise disjoint subsets of $F$, their union has cardinality
  $$k\bigl(1 + t(\ell - 1)\bigr) + \binom{k}{2}\ell = k' \ge |F|.$$
  Therefore equality holds:
  $$F = \bigsqcup_{i=1}^k E(S(u_i)) \;\sqcup\; \bigsqcup_{1 \le i < j \le k} E(W(e_{i, j})).$$

- *Step 4 (incidence consistency $\Rightarrow$ clique):* Fix any pair $1 \le i < j \le k$ and write $e_{i, j} = uv$ with $u \in V_i$ and $v \in V_j$. Consider the port vertex $p_{u, j}$. In $G_0$, all edges incident to $p_{u, j}$ lie in $E(S(u)) \sqcup \bigsqcup_{e \in E_{i, j} : u \in e} E(W(e))$. From Step 3, $F$ contains exactly one edge from $\bigsqcup_{e \in E_{i, j}} E(W(e))$ incident to $p_{u, j}$ (namely $\{p_{u, j}, w_{e_{i, j}}\}$), and $F \cap E(S(u))$ contributes $\ell - 1$ edges incident to $p_{u, j}$ if $u = u_i$, or $0$ edges if $u \neq u_i$. Thus if $u \neq u_i$, then $\deg_F(p_{u, j}) = 1 \not\equiv 0 = b(p_{u, j}) \pmod \ell$, a contradiction. Therefore $u = u_i$. By the exact same argument on $p_{v, i}$, we get $v = u_j$. Hence $u_i u_j = e_{i, j} \in E(H)$ for all $1 \le i < j \le k$, so $\{u_1, \dots, u_k\}$ is a multicolored $k$-clique in $H$. $\square$

---

## 3. Proof of Theorem 2 (`ℓ-DME({ea})` and `ℓ-CDME({ea})`)

Membership in $\mathsf{NP}$ is immediate (verify $|A| \le k$, $A \cap E = \emptyset$, degree congruences modulo $\ell$, and connectivity via BFS for `ℓ-CDME({ea})`).

For $\mathsf{W}[1]$-hardness, fix $\ell \ge 3$ and let $(G_0, b, k')$ be the base instance constructed in Section 2.2 from a `Multicolored Clique` instance $(H, k)$ (with the trivial constant-size base cases $k \le 2$, empty $V_i$, or empty $E_{i, j}$ handled identically: for YES output $(K_2, \delta \equiv 1, 0)$, for NO output $(K_2, \delta \equiv 0, 0)$).

Construct $G_0^+ := (V_0 \sqcup \{q\}, E_0)$ by adding one isolated vertex $q$ with $b(q) := 0$. Let $G_{\mathrm{add}} := \overline{G_0^+}$ be the complement graph of $G_0^+$ (with edge set $\binom{V_0 \cup \{q\}}{2} \setminus E_0$), and define
$$\delta_{\mathrm{add}}(v) := \bigl(\deg_{G_{\mathrm{add}}}(v) + b(v)\bigr) \bmod \ell \qquad \text{for all } v \in V_0 \sqcup \{q\}.$$

1. **Simple, connected, polynomial time, same parameter $k'$:** $G_{\mathrm{add}}$ is simple; vertex $q$ is adjacent in $G_{\mathrm{add}}$ to every vertex of $V_0$, so $G_{\mathrm{add}}$ is connected; $|V(G_{\mathrm{add}})| = |V_0| + 1$ and $|E(G_{\mathrm{add}})| \le \binom{|V_0|+1}{2}$ are polynomial in $|V(H)| + |E(H)|$ (for fixed $\ell$); and the budget is the exact same $k' = O(\ell^2 k^2)$.
2. **Exact equivalence:** The non-edges of $G_{\mathrm{add}}$ are precisely $E_0$. For any $A \subseteq E_0$ with $|A| \le k'$:
   - adding $A$ to the connected graph $G_{\mathrm{add}}$ leaves $G_{\mathrm{add}} + A$ connected automatically;
   - for $q$, $\deg_{G_{\mathrm{add}} + A}(q) = \deg_{G_{\mathrm{add}}}(q) \equiv \delta_{\mathrm{add}}(q) \pmod \ell$ holds automatically (no edge of $E_0$ touches $q$); and
   - for every $v \in V_0$,
     $$\deg_{G_{\mathrm{add}} + A}(v) = \deg_{G_{\mathrm{add}}}(v) + \deg_A(v) \equiv \delta_{\mathrm{add}}(v) \pmod \ell \iff \deg_A(v) \equiv b(v) \pmod \ell.$$

By Section 2.4, such an $A \subseteq E_0$ with $|A| \le k'$ exists if and only if $H$ contains a multicolored $k$-clique. This simultaneously proves $\mathsf{W}[1]$-hardness (and $\mathsf{NP}$-completeness) of both `ℓ-CDME({ea})` and `ℓ-DME({ea})` parameterized by $k$. $\square$

---

## 4. Verification Script

See [`verify.py`](verify.py) (zero floats, zero divisions, `Cadical195` SAT exact solver):
- Checks construction invariants (simplicity, connectedness, exact degrees $\deg_{G_0}(x_{u, c}) = \ell$, $\deg_{G_0}(w_e) = \ell$, $\deg_G(y_v) = 2 < \ell$, exact partition of $E_0$, exact budget formula $k'$, $\delta_{\mathrm{add}}$ complement connectedness) across $\ell \in \{3, 4, 5, 6, 7\}$ and $k \in \{3, 4, 5\}$.
- Runs exact SAT decision checks (both YES and NO instances, with decoy edges and non-clique near-misses) for all four problems — `ℓ-CDME({ed})`, `ℓ-DME({ed})`, `ℓ-CDME({ea})`, `ℓ-DME({ea})` — across $\ell \in \{3, 4, 5\}$ (plus $k = 4$ for $\ell = 3$ and $\ell = 4$), independently checking BFS connectivity, $|F| \le k'$, and every vertex degree congruence modulo $\ell$ on every SAT witness.
- Also tests the edge case $s = \rho = 0$, $q \ge 1$, and $q = 0, \rho > 0$ (where $t$ divides $s$ or leaves a remainder divisible by $\ell$ so $b(z) = 0$!).
