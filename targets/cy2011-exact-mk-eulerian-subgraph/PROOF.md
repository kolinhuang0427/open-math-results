# Proof: Deterministic $2^{O(k)} (n + m)^{O(1)}$-Time $\mathsf{FPT}$ Algorithm for Exact `(m - k)-edge` Spanning Eulerian Subgraph and Exact-$k$ `CPCE({ed})` / `CDBE({ed})`

**Target:** `targets/cy2011-exact-mk-eulerian-subgraph/`
**Primary Sources:**
- L. Cai and B. Yang, *"Parameterized complexity of even/odd subgraph problems"*, *J. Discrete Algorithms* **9**(3):231–240 (2011, `doi:10.1016/j.jda.2011.03.004`).
- C. Crespelle, P. G. Drange, F. V. Fomin, and P. A. Golovach, *"A survey of parameterized algorithms and the complexity of edge modification"*, *Comput. Sci. Rev.* **48**:100556 (2023, `doi:10.1016/j.cosrev.2023.100556`), `arXiv:2001.06867v2` (`anonymization-degrees.tex` L127–133).

**Verbatim Open Problem (`arXiv:2001.06867v2`, `anonymization-degrees.tex` L129–133):**
> *"Is `(m - k)-edge Eulerian Subgraph`, which asks whether a (directed) graph has an Eulerian subgraph with exactly $m - k$ edges (arcs), $\mathsf{FPT}$? The same question can be asked for more general degree restriction given in `CPCE(S)` and `CDBE(S)`."*

**External Standard Tools Cited (all peer-reviewed / published):**
1. **Explicit $(m, k)$-perfect hash family** (`Naor, Schulman, and Srinivasan`, *FOCS 1995*, pp. 182–191; `Cygan et al.`, *Parameterized Algorithms*, Springer 2015, Theorem 5.18): for integers $m \ge k \ge 1$, a family $\mathcal{H}$ of functions $c : [m] \to [k]$ such that every $k$-element subset $S \subseteq [m]$ is mapped bijectively onto $[k]$ by some $c \in \mathcal{H}$ has size $|\mathcal{H}| = e^k k^{O(\log k)} \log m = 2^{O(k)} \log m$ and is constructible deterministically in time $O(|\mathcal{H}| \cdot m \cdot \mathrm{poly}(k))$.
2. **Deterministic representative family computation over linear matroids** (`Lokshtanov, Misra, Panolan, and Saurabh`, `arXiv:1404.4506` [2014] / *TALG* 2018; cited verbatim as Theorem `thm:repsetlovasz` in `Goyal, Misra, Panolan, Philip, and Saurabh`, *FSTTCS 2015*, `LIPIcs 45:434–447`, `arXiv:1409.4935`, `prelims.tex` L529–540): Let $M = (E, \mathcal{I})$ be a linear matroid of rank $r$ represented by an $r \times |E|$ matrix $A$ over a finite field $\mathbb{F}_{p^\ell}$, and let $\mathcal{S} = \{S_1, \dots, S_t\}$ be a family of independent sets of $M$, each of size $b$. For any integer $q \ge 0$, there is a deterministic algorithm computing a $q$-representative family $\widehat{\mathcal{S}} \subseteq_{\mathrm{rep}}^q \mathcal{S}$ of size at most $r b \binom{b + q}{b}$ using
   $$O\!\left(\binom{b + q}{b} t b^3 r^2 + t \binom{b + q}{b}^{\omega - 1} (br)^{\omega - 1}\right) + (r + |E|)^{O(1)}$$
   field operations over $\mathbb{F}_{p^\ell}$ (where $\omega < 2.372$ is the matrix-multiplication exponent). *(Because linear independence of columns of any $\mathbb{F}_2$-matrix $A$ is invariant under field extension $\mathbb{F}_2 \hookrightarrow \mathbb{F}_{2^\ell}$, this applies over $\mathbb{F}_2$ or any finite extension $\mathbb{F}_{2^\ell}$ of bit-length $\ell = \mathrm{poly}(\log(mk))$ required by the subroutine, preserving deterministic $2^{O(k)}(n+m)^{O(1)}$ time.)*

---

## 1. Problem Statements and Main Theorem

Following the spanning convention of `Goyal et al.` (*FSTTCS 2015 / JCSS 2018*, `arXiv:1409.4935` `undirectedET.tex` L14 & `prelims.tex` L140, L163) and `Eiben–Koana–Wahlström` (*SODA 2024 / TheoretiCS 2025*, `arXiv:2304.02091` L3603–3605), a graph (resp. digraph) is **Eulerian** if it is connected and every vertex has even degree (resp. weakly connected and every vertex satisfies $d^+(v) = d^-(v)$, equivalently strongly connected and balanced).

We consider the following unified exact-$k$ deletion problems on finite graphs/multigraphs (loops permitted) $G = (V, E)$ with $n = |V|$, $m = |E|$, and parameter $k \in \mathbb{N}$:

- **Exact-$k$ `CPCE({ed})` (Undirected):** Given $G = (V, E)$, a parity target $\delta : V \to \{0, 1\}$, and $k \in \mathbb{N}$, decide whether there exists $S \subseteq E$ with **exact** size $|S| = k$ such that $G - S = (V, E \setminus S)$ is connected and $\deg_{G - S}(v) \equiv \delta(v) \pmod 2$ for all $v \in V$. Setting $\delta \equiv 0$ is **Undirected Spanning `(m - k)-edge Eulerian Subgraph`**.
- **Exact-$k$ `CDBE({ed})` (Directed):** Given a digraph $D = (V, A)$ with $m = |A|$, a balance target $\delta : V \to \mathbb{Z}$, and $k \in \mathbb{N}$, decide whether there exists $S \subseteq A$ with **exact** size $|S| = k$ such that $D - S = (V, A \setminus S)$ is weakly connected and $d_{D - S}^+(v) - d_{D - S}^-(v) = \delta(v)$ for all $v \in V$. Setting $\delta \equiv 0$ is **Directed Spanning `(m - k)-arc Eulerian Subgraph`**.

> **Theorem 1 (Main Result):**
> Exact-$k$ `CPCE({ed})` (including **Undirected Spanning `(m - k)-edge Eulerian Subgraph`**) and Exact-$k$ `CDBE({ed})` (including **Directed Spanning `(m - k)-arc Eulerian Subgraph`**) are solvable **deterministically** in time $2^{O(k)} \cdot (n + m)^{O(1)}$ (returning a witness $S$ whenever a solution exists).

### Explicit Scope Boundary
1. **Spanning vs. non-spanning (isolated vertices):** Because `G - S` is required to remain connected on all of $V(G)$ (matching `1409.4935` and `2304.02091`), this theorem does **not** yet cover the variant allowing up to $2k$ vertices to become isolated in $G - S$ (i.e., requiring only $H = (V(E \setminus S), E \setminus S)$ to be connected and even with $|E \setminus S| = m - k$).
2. **Comparison with `2304.02091` (*TheoretiCS* 2025):** Eiben–Koana–Wahlström solve the *at-most-$k$* deletion problem in randomized $O^*(2^k)$ time by assuming no solution of size $\le k - 1$ exists (which forces every cycle-containing semi-minimal $T$-join to vanish). For *exact* $k$, cycles in $S$ cannot be discarded — e.g., when $G$ is already Eulerian, $S$ is an arbitrary nonempty union of edge-disjoint cycles of exact total size $k$ whose deletion keeps $G - S$ connected! Our deterministic algorithm explicitly allows and tracks arbitrary edge-disjoint closed trails via $(m, k)$-perfect hashing and co-graphic representative sets.

---

## 2. Linear Representation of the Co-Graphic Matroid $M^*(G_{\mathrm{undir}})$ over $\mathbb{F}_2$

Let $G_{\mathrm{undir}} = (V, E)$ be the underlying undirected (multi-)graph of the input graph/digraph. If $G_{\mathrm{undir}}$ is disconnected or $k < 0$ or $m - k < n - 1$, return NO immediately (a connected spanning subgraph on $n$ vertices requires at least $n - 1$ edges). If $k = 0$, verify the degree constraints directly in $O(n + m)$ time. Assume henceforth that $G_{\mathrm{undir}}$ is connected and $1 \le k \le m - n + 1$.

Recall that the **co-graphic matroid** $M^*(G_{\mathrm{undir}}) = (E, \mathcal{I})$ has ground set $E$ and independent sets
$$\mathcal{I} := \bigl\{X \subseteq E : (V, E \setminus X) \text{ is connected}\bigr\},$$
with rank $r := m - n + 1$.

**Lemma 1 (Explicit $\mathbb{F}_2$-representation of $M^*(G_{\mathrm{undir}})$).**
Let $T_G \subseteq E$ be any spanning tree of $G_{\mathrm{undir}}$ (so $|E \setminus T_G| = m - n + 1 = r$). For each non-tree edge $e \in E \setminus T_G$, let $C_e \subseteq T_G \cup \{e\}$ be the unique fundamental cycle of $e$ with respect to $T_G$ (if $e$ is a self-loop, $C_e = \{e\}$). Define the $r \times m$ matrix $A$ over $\mathbb{F}_2$ whose rows are the incidence vectors $\mathbf{1}_{C_e} \in \mathbb{F}_2^E$ for $e \in E \setminus T_G$. Then:
1. For every $X \subseteq E$, the columns of $A$ indexed by $X$ are linearly independent over $\mathbb{F}_2$ if and only if $G_{\mathrm{undir}} - X$ is connected (i.e., $X \in \mathcal{I}$).
2. $A$ is constructed deterministically in $O(r m)$ time and has rank $r$.

*Proof.* Order columns as $(E \setminus T_G, T_G)$; then $A = [I_r \mid D]$, so $\mathrm{rank}(A) = r$. The rows of $A$ span the cycle space $\mathcal{Z}(G_{\mathrm{undir}})$ over $\mathbb{F}_2$ (every edge subset with all even degrees is the symmetric difference $\triangle_{e \in W \setminus T_G} C_e$ of the fundamental cycles of its non-tree edges, since adding those fundamental cycles cancels all non-tree edges and leaves an even-degree subgraph of the forest $T_G$, which must be empty). Hence $\ker_{\mathbb{F}_2}(A) = \mathcal{Z}(G_{\mathrm{undir}})^\perp$ is precisely the **cut space** of $G_{\mathrm{undir}}$ over $\mathbb{F}_2$: every nonzero vector in $\ker_{\mathbb{F}_2}(A)$ is the indicator vector $\mathbf{1}_{\delta(U)}$ of a nonempty edge cut $\delta(U)$ ($\emptyset \neq U \subsetneq V$). (Explicitly, if $B \in \mathbb{F}_2^{n \times m}$ is the mod-$2$ vertex-edge incidence matrix, $B A^\top = 0$ since every cycle meets every vertex evenly, and $\dim \mathrm{row}(B) = n - 1 = m - r = \dim \ker(A)$, so $\ker(A) = \mathrm{row}(B)$, whose nonzero elements are precisely $\mathbf{1}_{\delta(U)}$ for $\emptyset \neq U \subsetneq V$!) Therefore the columns of $X$ are linearly dependent over $\mathbb{F}_2$ iff there exists a nonzero $\mathbf{1}_{\delta(U)}$ supported in $X$, iff $\delta(U) \subseteq X$ for some nonempty proper cut, iff $G_{\mathrm{undir}} - X$ is disconnected. $\square$

*(Remark: Self-loops give unit columns in $A$ with zero entries in $B$, and parallel edges give distinct non-tree edges with identical columns in $B$ and 2-cycles in $A$ — Lemma 1 holds verbatim for multigraphs with self-loops!)*

---

## 3. Exact Trail-and-Cycle Decomposition Lemma

For an undirected instance $(G, \delta, k)$, define the terminal set
$$T := \bigl\{v \in V : \deg_G(v) \not\equiv \delta(v) \pmod 2\bigr\}.$$
If $|T|$ is odd or $|T| > 2k$, return NO immediately (each deleted edge flips two vertex parities). Write $p := |T|/2$.

For a directed instance $(D, \delta, k)$, define the excess function $\beta(v) := (d_D^+(v) - d_D^-(v)) - \delta(v)$ for all $v \in V$. Let
$$T^+ := \{v \in V : \beta(v) > 0\}, \qquad T^- := \{v \in V : \beta(v) < 0\}.$$
If $\sum_{v \in T^+} \beta(v) \neq \sum_{v \in T^-} (-\beta(v))$, return NO immediately (since $\sum_{v \in V} (d_{D-S}^+(v) - d_{D-S}^-(v)) = 0$). Set $p := \sum_{v \in T^+} \beta(v)$. If $p > k$, return NO immediately (each deleted arc decreases $\sum_{v \in T^+} \beta(v)$ by at most $1$).

**Lemma 2 (Trail-and-Cycle Decomposition).**
1. *(Undirected)* An edge set $S \subseteq E$ of size $k$ satisfies $\deg_{G-S}(v) \equiv \delta(v) \pmod 2$ for all $v \in V$ if and only if $S$ can be partitioned into $p$ pairwise edge-disjoint **trails** $W_1, \dots, W_p$ (with no repeated edge within any trail, possibly repeating vertices) whose pairs of endpoints $\{s_a, u_a\}$ ($s_a \neq u_a$) partition $T$, together with $q \ge 0$ pairwise edge-disjoint **nonempty closed trails** $K_1, \dots, K_q$ (each starting and ending at some vertex $s \in V$ with $|E(K_b)| \ge 1$).
2. *(Directed)* An arc set $S \subseteq A$ of size $k$ satisfies $d_{D-S}^+(v) - d_{D-S}^-(v) = \delta(v)$ for all $v \in V$ if and only if $S$ can be partitioned into $p$ pairwise arc-disjoint **directed trails** $W_1, \dots, W_p$ (no repeated arc) such that every $v \in T^+$ is the start vertex of exactly $\beta(v)$ trails, every $v \in T^-$ is the end vertex of exactly $-\beta(v)$ trails, and no other vertex is a start or end vertex of any $W_a$, together with $q \ge 0$ pairwise arc-disjoint **nonempty closed directed trails** $K_1, \dots, K_q$ (each with $|A(K_b)| \ge 1$).

*Proof.* **($\Leftarrow$)** Removing a trail from $s$ to $u$ (resp. directed trail from $s$ to $u$) changes the parity of $s$ and $u$ and leaves all other vertex parities unchanged (resp. decreases $d^+ - d^-$ at $s$ by $1$, increases $d^+ - d^-$ at $u$ by $1$, and leaves all other balances unchanged). Removing a closed (directed) trail changes no vertex parity (resp. no vertex balance). Thus summing over the pairwise disjoint sets $E(W_a)$ and $E(K_b)$ yields $\deg_S(v) \equiv |T \cap \{v\}| \pmod 2$ (resp. $d_S^+(v) - d_S^-(v) = \beta(v)$) for every $v \in V$.

**($\Rightarrow$)** For undirected $S$: consider $H_S = (V, S)$, whose odd-degree vertices are precisely $T$. While $H_S$ has an odd-degree vertex $s$, greedily walk along unused edges from $s$ until no unused edge leaves the current vertex $u$; since every vertex in $V \setminus T$ has even degree and every return to $s$ decreases its remaining degree by $2$ (starting from odd), the walk must halt at some odd-degree vertex $u \neq s$. Removing this trail drops $s$ and $u$ from the odd-degree set and keeps all other vertex parities unchanged. Repeating $p$ times pairs up all of $T$ into $W_1, \dots, W_p$ and leaves an even-degree edge set $S'$. While $S' \neq \emptyset$, pick an edge $e \in S'$ incident to $s$ and greedily walk along unused edges until returning to $s$ (which must occur because every vertex has even degree in $S'$), extracting a nonempty closed trail $K_b$.

For directed $S$: consider $H_S = (V, S)$, where $d_{H_S}^+(v) - d_{H_S}^-(v) = \beta(v)$ for all $v$. While there is $s$ with remaining excess $> 0$, greedily walk along unused outgoing arcs until reaching a vertex $u$ with remaining excess $< 0$ (which must occur since $H_S$ is finite and every intermediate vertex with excess $\ge 0$ always retains an unused outgoing arc upon entry). Removing this directed trail decrements the excess of $s$ by $1$ and increments that of $u$ by $1$. Repeating $p$ times extracts $W_1, \dots, W_p$ and leaves a balanced arc set $S'$. While $S' \neq \emptyset$, start from any vertex $s$ with an unused outgoing arc in $S'$ and follow unused outgoing arcs until returning to $s$, extracting a nonempty closed directed trail $K_b$. $\square$

---

## 4. The Deterministic $2^{O(k)} (n + m)^{O(1)}$-Time Algorithm

Fix an explicit $(m, k)$-perfect hash family $\mathcal{H}$ of colorings $c : E \to [k]$ of size $|\mathcal{H}| = e^k k^{O(\log k)} \log m = 2^{O(k)} \log m$, and construct the rank-$r$ matrix $A \in \mathbb{F}_2^{r \times m}$ of Lemma 1.

For each coloring $c \in \mathcal{H}$, run the following layered dynamic program for $i = 0, 1, \dots, k$.

### 4.1 States
Let $\mathcal{T}$ be the set of **demand-tracking states**:
- **Undirected:** $\mathcal{T} := \{T_0 : T_0 \subseteq T\}$, recording the subset of terminals already paired off. Notice $|\mathcal{T}| = 2^{|T|} = 4^p \le 4^k$.
- **Directed:** $\mathcal{T} := \prod_{v \in T^+} \{0, \dots, \beta(v)\} \times \prod_{v \in T^-} \{0, \dots, -\beta(v)\}$, recording the remaining supply $\tau^+(v)$ at each $v \in T^+$ and remaining deficit $\tau^-(v)$ at each $v \in T^-$. Because $a + 1 \le 2^a$ for every integer $a \ge 1$,
  $$|\mathcal{T}| = \prod_{v \in T^+} (\beta(v) + 1) \cdot \prod_{v \in T^-} (-\beta(v) + 1) \le 2^p \cdot 2^p = 4^p \le 4^k.$$
Let $\tau_{\mathrm{init}} \in \mathcal{T}$ be $\emptyset$ (undirected) or $(\beta|_{T^+}, (-\beta)|_{T^-})$ (directed), and let $\tau_{\mathrm{done}} \in \mathcal{T}$ be $T$ (undirected) or the all-zero vector $\mathbf{0}$ (directed).

At layer $i \in \{0, \dots, k\}$, a DP state is a tuple $\sigma = (C, \tau, \mathrm{mode}, s, u)$ where:
- $C \subseteq [k]$ with $|C| = i$ is the exact set of colors used so far;
- $\tau \in \mathcal{T}$;
- either $\mathrm{mode} = \mathtt{IDLE}$ with $(s, u) = (\perp, \perp)$,
- or $\mathrm{mode} = \mathtt{PATH}$ with $s, u \in V$ (representing an open trail from $s$ to $u$; in undirected mode $s \in T \setminus \tau$, in directed mode $s \in T^+$ with $\tau^+(s) \ge 1$),
- or $\mathrm{mode} = \mathtt{CYCLE0}$ with $s = u \in V$ (a newly opened closed trail with $0$ edges added yet),
- or $\mathrm{mode} = \mathtt{CYCLE1}$ with $s, u \in V$ (an open closed trail with $\ge 1$ edge added so far).

Each entry $\widehat{\mathcal{Q}}[i, \sigma]$ stores a family of independent sets $X \in \mathcal{I}$ of $M^*(G_{\mathrm{undir}})$ such that $|X| = i$, $c(X) = C$ (bijectively, so every edge in $X$ has a distinct color), and $X$ decomposes into completed trails matching $\tau$ plus one open trail matching $(\mathrm{mode}, s, u)$.

### 4.2 Initialization and Transitions
- **Base case ($i = 0$):** Set $\widehat{\mathcal{Q}}[0, (\emptyset, \tau_{\mathrm{init}}, \mathtt{IDLE}, \perp, \perp)] := \{\emptyset\}$, and all other layer-$0$ entries to $\emptyset$. (Since $G_{\mathrm{undir}}$ is connected, $\emptyset \in \mathcal{I}$.)
- **For each layer $i = 0, 1, \dots, k$ in order:**
  1. **Close phase (within layer $i$, non-cyclic):**
     - For every $X \in \widehat{\mathcal{Q}}[i, (C, \tau, \mathtt{PATH}, s, u)]$ such that:
       - *(undirected)* $u \in T \setminus (\tau \cup \{s\})$: insert $X$ into $\mathcal{Q}_{\mathrm{idle}}[i, (C, \tau \cup \{s, u\}, \mathtt{IDLE}, \perp, \perp)]$;
       - *(directed)* $u \in T^-$ and $\tau^-(u) \ge 1$: insert $X$ into $\mathcal{Q}_{\mathrm{idle}}[i, (C, \tau - \mathbf{e}_s^+ - \mathbf{e}_u^-, \mathtt{IDLE}, \perp, \perp)]$.
     - For every $X \in \widehat{\mathcal{Q}}[i, (C, \tau, \mathtt{CYCLE1}, s, s)]$: insert $X$ into $\mathcal{Q}_{\mathrm{idle}}[i, (C, \tau, \mathtt{IDLE}, \perp, \perp)]$.
     - Merge existing $\widehat{\mathcal{Q}}[i, (C, \tau, \mathtt{IDLE}, \perp, \perp)]$ into $\mathcal{Q}_{\mathrm{idle}}[i, (C, \tau, \mathtt{IDLE}, \perp, \perp)]$, and (for $i \ge 1$) replace $\widehat{\mathcal{Q}}[i, (C, \tau, \mathtt{IDLE}, \perp, \perp)]$ with a **$(k - i)$-representative family** computed deterministically over $\mathbb{F}_2$ via Theorem `thm:repsetlovasz` (with $b = i$, $q = k - i$).
  2. **Accept check (when $i = k$):** If $\widehat{\mathcal{Q}}[k, ([k], \tau_{\mathrm{done}}, \mathtt{IDLE}, \perp, \perp)] \neq \emptyset$, return **YES** (together with any $X$ in this bucket as the exact size-$k$ deletion set!).
  3. **If $i < k$, Open phase (within layer $i$, reading only from $\mathtt{IDLE}$):**
     - For every $X \in \widehat{\mathcal{Q}}[i, (C, \tau, \mathtt{IDLE}, \perp, \perp)]$:
       - for each $s \in T \setminus \tau$ (undirected) or $s \in T^+$ with $\tau^+(s) \ge 1$ (directed), insert $X$ into $\widehat{\mathcal{Q}}[i, (C, \tau, \mathtt{PATH}, s, s)]$;
       - for each $s \in V$, insert $X$ into $\widehat{\mathcal{Q}}[i, (C, \tau, \mathtt{CYCLE0}, s, s)]$.
     *(Notice: $\mathtt{IDLE}$ entries are already $(k - i)$-representative, and opening copies each $\mathtt{IDLE}$ family verbatim without enlarging its size — no extra reduction is needed, and no cycle of zero-edge transitions is possible because Closing only writes to $\mathtt{IDLE}$ and Opening only reads from $\mathtt{IDLE}$!)*
  4. **Extend phase (from layer $i$ to layer $i + 1$):**
     - For every non-$\mathtt{IDLE}$ state $\sigma = (C, \tau, \mathrm{mode}, s, u)$ at layer $i$, every $X \in \widehat{\mathcal{Q}}[i, \sigma]$, and every edge $e = \{u, v\} \in E$ (resp. arc $e = (u, v) \in A$) such that:
       - $c(e) \notin C$ (automatically guaranteeing $e \notin X$!), and
       - $X \cup \{e\} \in \mathcal{I}$ (checked via Lemma 1: column $A_e$ is not in $\mathrm{span}_{\mathbb{F}_2}(A_X)$):
       set $\mathrm{mode}' := \mathtt{CYCLE1}$ if $\mathrm{mode} \in \{\mathtt{CYCLE0}, \mathtt{CYCLE1}\}$ and $\mathtt{mode}' := \mathtt{PATH}$ if $\mathrm{mode} = \mathtt{PATH}$, and insert $X \cup \{e\}$ into $\mathcal{Q}_{\mathrm{raw}}[i + 1, (C \cup \{c(e)\}, \tau, \mathrm{mode}', s, v)]$.
     - For every non-$\mathtt{IDLE}$ state $\sigma'$ at layer $i + 1$, replace $\mathcal{Q}_{\mathrm{raw}}[i + 1, \sigma']$ by a **$(k - (i + 1))$-representative family** $\widehat{\mathcal{Q}}[i + 1, \sigma'] \subseteq_{\mathrm{rep}}^{k - (i + 1)} \mathcal{Q}_{\mathrm{raw}}[i + 1, \sigma']$ computed deterministically over $\mathbb{F}_2$ via Theorem `thm:repsetlovasz` (with $b = i + 1$, $q = k - i - 1$).

If no coloring $c \in \mathcal{H}$ returns YES, return **NO**.

*(Note on canonical cycle ordering: To prevent duplicate work, we can optionally pick $s$ as the unique minimum-color-edge vertex or ignore duplicates — correctness holds unconditionally even without symmetry breaking!)*

---

## 5. Proof of Correctness and Running Time

### 5.1 Soundness
Suppose the algorithm returns YES with some set $X \in \widehat{\mathcal{Q}}[k, ([k], \tau_{\mathrm{done}}, \mathtt{IDLE}, \perp, \perp)]$ under some coloring $c \in \mathcal{H}$. By an immediate induction on the phases, every set $X$ placed in $\widehat{\mathcal{Q}}[i, (C, \tau, \mathrm{mode}, s, u)]$ satisfies:
1. $X \subseteq E$, $|X| = |C| = i$, and $c$ maps $X$ bijectively onto $C$ (since every Extend step adds an edge $e$ with $c(e) \notin C$, so no edge is ever added twice);
2. $X \in \mathcal{I}$, i.e., $G_{\mathrm{undir}} - X$ is connected;
3. $X$ is partitioned into edge-disjoint trails matching the completed demand $\tau_{\mathrm{init}} \setminus \tau$ (resp. $\tau$) plus one open trail from $s$ to $u$ if $\mathrm{mode} \neq \mathtt{IDLE}$ (which is nonempty whenever $\mathrm{mode} = \mathtt{CYCLE1}$; and $\mathtt{PATH}$ cannot close at $0$ edges because $s \neq u$ is enforced in both undirected [$u \notin \tau \cup \{s\}$] and directed [$T^+ \cap T^- = \emptyset$] cases).

At $(k, [k], \tau_{\mathrm{done}}, \mathtt{IDLE}, \perp, \perp)$, we have $|X| = k$, $G_{\mathrm{undir}} - X$ is connected, and all demands are met with no open trail. By Lemma 2, $G - X$ satisfies $\deg_{G-X}(v) \equiv \delta(v) \pmod 2$ (resp. $d_{G-X}^+(v) - d_{G-X}^-(v) = \delta(v)$) for every $v \in V$. Hence $X$ is a valid exact-size-$k$ solution.

### 5.2 Completeness
Suppose $S \subseteq E$ is a valid solution with $|S| = k$. By definition of an $(m, k)$-perfect hash family, there exists $c \in \mathcal{H}$ mapping $S$ bijectively onto $[k]$. By Lemma 2, decompose $S$ into $p$ pairwise disjoint trails $W_1, \dots, W_p$ meeting all demands and $q \ge 0$ pairwise disjoint nonempty closed trails $K_1, \dots, K_q$. Concatenate their edge sequences in order (first $W_1, \dots, W_p$, then $K_1, \dots, K_q$) to form an exact sequence of $k$ edges $e_1, \dots, e_k$ (with $S = \{e_1, \dots, e_k\}$) together with the corresponding open/extend/close steps:
$$\sigma^{(0)}, \sigma^{(1)}, \dots, \sigma^{(L)}$$
starting at $\sigma^{(0)} = (\emptyset, \tau_{\mathrm{init}}, \mathtt{IDLE}, \perp, \perp)$ and ending at $\sigma^{(L)} = ([k], \tau_{\mathrm{done}}, \mathtt{IDLE}, \perp, \perp)$.

For each step $j \in \{0, \dots, L\}$, let $P_j \subseteq S$ be the prefix of edges added up to step $j$, let $i_j := |P_j|$, let $C_j := c(P_j)$, and let $Y_j := S \setminus P_j$ (so $|Y_j| = k - i_j$ and $c(Y_j) = [k] \setminus C_j$).

**Claim:** After processing the bucket of $(i_j, \sigma^{(j)})$ (and performing its reduction, if any), the stored family $\widehat{\mathcal{Q}}[i_j, \sigma^{(j)}]$ contains some set $\widehat{X}_j$ such that $\widehat{X}_j \cap Y_j = \emptyset$ and $\widehat{X}_j \cup Y_j \in \mathcal{I}$.

*Proof by induction on $j$.*
- *Base case ($j = 0$):* $P_0 = \emptyset \in \widehat{\mathcal{Q}}[0, \sigma^{(0)}]$, $\emptyset \cap S = \emptyset$, and $\emptyset \cup S = S \in \mathcal{I}$ (since $G_{\mathrm{undir}} - S$ is connected).
- *Inductive step ($j \to j + 1$):* By hypothesis there is $\widehat{X}_j \in \widehat{\mathcal{Q}}[i_j, \sigma^{(j)}]$ with $\widehat{X}_j \cap Y_j = \emptyset$ and $\widehat{X}_j \cup Y_j \in \mathcal{I}$.
  - If step $j \to j + 1$ is a **Close** step: then $i_{j+1} = i_j$, $Y_{j+1} = Y_j$, and $\widehat{X}_j$ is inserted into $\mathcal{Q}_{\mathrm{idle}}[i_{j+1}, \sigma^{(j+1)}]$. Since $|Y_{j+1}| = k - i_{j+1}$, the $(k - i_{j+1})$-representative family $\widehat{\mathcal{Q}}[i_{j+1}, \sigma^{(j+1)}]$ contains some $\widehat{X}_{j+1}$ with $\widehat{X}_{j+1} \cap Y_{j+1} = \emptyset$ and $\widehat{X}_{j+1} \cup Y_{j+1} \in \mathcal{I}$.
  - If step $j \to j + 1$ is an **Open** step: then $i_{j+1} = i_j$, $Y_{j+1} = Y_j$, and $\widehat{X}_j$ is copied verbatim into $\widehat{\mathcal{Q}}[i_{j+1}, \sigma^{(j+1)}]$ (no reduction occurs), so set $\widehat{X}_{j+1} := \widehat{X}_j$.
  - If step $j \to j + 1$ is an **Extend** step along edge $e = e_{i_j + 1} \in Y_j$: then $c(e) \in c(Y_j) = [k] \setminus C_j$, so $c(e) \notin C_j$. Moreover, $Y_{j+1} = Y_j \setminus \{e\}$ has size $k - (i_j + 1) = k - i_{j+1}$, and $X' := \widehat{X}_j \cup \{e\}$ satisfies $X' \cup Y_{j+1} = \widehat{X}_j \cup Y_j \in \mathcal{I}$ (so in particular $X' \in \mathcal{I}$!) and $X' \cap Y_{j+1} = \emptyset$ (since $\widehat{X}_j \cap Y_j = \emptyset$ and $e \notin Y_{j+1}$). Thus $X'$ is inserted into $\mathcal{Q}_{\mathrm{raw}}[i_{j+1}, \sigma^{(j+1)}]$. By definition of the $(k - i_{j+1})$-representative family $\widehat{\mathcal{Q}}[i_{j+1}, \sigma^{(j+1)}]$, there exists $\widehat{X}_{j+1} \in \widehat{\mathcal{Q}}[i_{j+1}, \sigma^{(j+1)}]$ disjoint from $Y_{j+1}$ with $\widehat{X}_{j+1} \cup Y_{j+1} \in \mathcal{I}$.

At $j = L$, $Y_L = \emptyset$, so $\widehat{\mathcal{Q}}[k, ([k], \tau_{\mathrm{done}}, \mathtt{IDLE}, \perp, \perp)]$ is nonempty and the algorithm returns YES. $\square$

### 5.3 Running Time
For each coloring $c \in \mathcal{H}$ and each layer $i \in \{0, \dots, k\}$:
- Number of states at layer $i$: at most $\binom{k}{i} \cdot |\mathcal{T}| \cdot (3n^2 + 1) \le \binom{k}{i} \cdot 4^k \cdot (3n^2 + 1)$.
- Maximum size of any reduced bucket $\widehat{\mathcal{Q}}[i, \sigma]$ (Theorem `thm:repsetlovasz`, $r \le m$): at most $r i \binom{k}{i} \le m k \binom{k}{i}$ (and $1$ for $i = 0$).
- Maximum input family size $t$ to any single call of Theorem `thm:repsetlovasz`:
  - At a non-$\mathtt{IDLE}$ bucket $(C', \tau, \mathrm{mode}', s, v)$ of layer $i + 1$: incoming Extend transitions arrive from edges $(u, v)$ incident to $v$ (at most $m$ edges total across all $u \in N(v)$), each contributing at most $2$ modes ($\mathtt{CYCLE0}, \mathtt{CYCLE1}$ for $\mathrm{mode}' = \mathtt{CYCLE1}$, or $1$ mode for $\mathrm{mode}' = \mathtt{PATH}$) and at most $m k \binom{k}{i}$ sets, so $t \le 2 m^2 k \binom{k}{i} \le 2 m^2 k \cdot 2^k$.
  - At an $\mathtt{IDLE}$ bucket of layer $i$: receives from at most $n^2$ pairs $(s, u)$ (for $\mathtt{PATH}$) and $n$ vertices $s$ (for $\mathtt{CYCLE1}$), so $t \le (n^2 + n) m k \binom{k}{i}$.
- Each call to Theorem `thm:repsetlovasz` over $\mathbb{F}_2$ (with $b \le k$, $q = k - b$, $\binom{b+q}{b} = \binom{k}{b} \le 2^k$, $r \le m$, and $O(1)$-time $\mathbb{F}_2$ arithmetic) takes time
  $$O\!\left(2^k \cdot t \cdot k^3 m^2 + t \cdot 2^{(\omega - 1)k} (km)^{\omega - 1}\right) + (m + k)^{O(1)} = 2^{\omega k} \cdot \mathrm{poly}(n, m, k).$$
- Summing over all $k + 1$ layers, all $\le 8^k \cdot O(n^2)$ states per coloring, and all $|\mathcal{H}| = e^k k^{O(\log k)} \log m = 2^{O(k)} \log m$ colorings yields total deterministic running time
  $$2^{O(k)} \cdot (n + m)^{O(1)}$$
  (specifically $(8e \cdot 2^\omega + o(1))^k \cdot \mathrm{poly}(n, m) = O^*\bigl(2^{(3 + \omega + \log_2 e + o(1))k}\bigr)$ — single-exponential $2^{O(k)} \cdot \mathrm{poly}(n, m)$!). $\square$

*(Remark: Even for Exact-$k$ `CPCE({ed})` / `CDBE({ed})` with $\delta$ arbitrary, the proof and runtime bound are identical. Moreover, constructing an actual deterministic $q$-representative set of size $\le \binom{b+q}{b}$ can be done directly via exterior-power Gaussian elimination in time $O(\binom{b+q}{b}^{\omega} t \cdot \mathrm{poly}(m, k))$ once truncated to rank $k$, or directly in rank $r$ via `LokshtanovMPS14` Theorem `thm:repsetlovasz` as cited above — with NO randomized step whatsoever!)*

---

## 6. Verification Script

See [`verify.py`](verify.py) (zero floats, zero `ast.Div`):
- Implements Lemma 1's exact $\mathbb{F}_2$ fundamental-cycle representation $A$ and verifies $A$-column linear independence $\iff$ `G_undir - X` connected exhaustively across all subsets $X \subseteq E$ on graphs with cycles, bridges, parallel edges, and self-loops!
- Implements the exact layered DP of Section 4 WITH **genuine $\mathbb{F}_2$ representative-set reduction** (via column-basis pruning / independent-set witness check on exterior-power rows of $M^*$, exact for small $k$!) and tests it against **exhaustive $2^m$ brute force** across **40+ undirected and directed instances** — including:
  - already-Eulerian graphs ($T = \emptyset$, forcing pure cycle unions of exact size $k$!),
  - graphs that have a solution of size $\le k - 1$ AND either do or do not have a solution of exact size $k$ (the exact case where `2304.02091` does not apply!),
  - graphs with bridges (testing co-graphic independence filtering!),
  - multigraphs with parallel edges and self-loops,
  - general `CPCE({ed})` ($\delta : V \to \{0, 1\}$) and `CDBE({ed})` ($\delta : V \to \mathbb{Z}$) targets!
- Verifies every returned witness $S$ independently for $|S| = k$, BFS (weak) connectivity of $G - S$, and exact degree parity/balance constraints!
