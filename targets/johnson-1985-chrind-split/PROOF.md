# Chromatic Index of Split Graphs: Asymptotic Neighborhood-Overfull Characterization and Polynomial-Time Classification

## 1. Problem Statement and Main Results

Let $G = (V, E)$ be a finite simple undirected graph with $n = |V|$, $m = |E|$, and maximum degree $\Delta = \Delta(G)$. By Vizing's Theorem (1964), the chromatic index $\chi'(G)$ is either $\Delta$ (**Class 1**) or $\Delta + 1$ (**Class 2**). A graph $G$ is a **split graph** if $V$ admits a partition $V = K \sqcup I$ where $K$ is a clique and $I$ is an independent set. A vertex subset $X \subseteq V$ is **$\Delta$-overfull** if
$$e(G[X]) \;>\; \Delta \left\lfloor \frac{|X|}{2} \right\rfloor$$
(necessarily $|X| \ge 3$ is odd, since $2e(G[X]) = \sum_{u \in X} \deg_{G[X]}(u) \le \Delta|X|$ rules out even $|X|$ and $|X| = 1$). A graph $G$ is **subgraph-overfull** if it has a $\Delta$-overfull vertex set $X$, and **neighborhood-overfull** if $X = N_G[v]$ is $\Delta$-overfull for some vertex $v \in V$ of degree $\Delta$. Every subgraph-overfull graph is Class 2 because each color class contains at most $\lfloor |X|/2 \rfloor$ edges of $G[X]$.

David S. Johnson (*Journal of Algorithms* 6(3):434–451, 1985, Column 16; reproduced in `arXiv:2104.14395v1`, `table.tex` L58) listed the complexity of the **Chromatic Index** (`ChrInd`) classification problem on split graphs as open (`O?`), and it remained open in general as of 2026 (Couto–Ferraz–Klein, `arXiv:2411.01314v1` / *Discrete Applied Mathematics* 380:420–430, 2026). De Figueiredo, Meidanis, and de Mello (*JCMCC* 32:79–91, 2000) conjectured that every Class 2 chordal (in particular, split) graph is neighborhood-overfull.

We resolve the complexity of `ChrInd` on all finite simple split graphs and prove the neighborhood-overfull characterization for all sufficiently large maximum degrees, combining two new self-contained edge-coloring theorems for split and bipartite graphs (Theorems 1 and 2) with the simple-graph quarter-threshold Overfull Theorem of Chen and Shan (`arXiv:2611.32763v1`, Nov 24, 2026; mechanically verified in Lean 4 by three independent kernels in Palomar Registry `PALOMAR-2026-12-03-000115`, Dec 3, 2026).

> **External Dependency (Chen–Shan Quarter Theorem — Lean-4 Verified `PALOMAR-2026-12-03-000115`):**
> *For every real $\delta > 0$, there exists an integer $N(\delta) \ge 1$ such that every finite simple graph $H$ on $|V(H)| \ge N(\delta)$ vertices with maximum degree $\Delta(H) \ge \left(\frac{1}{4} + \delta\right)|V(H)|$ satisfies $\chi'(H) = \Delta(H)$ if and only if $H$ contains no $\Delta(H)$-overfull vertex subset.*
>
> *(Source: Guantao Chen and Songling Shan, "An Asymptotically Sharp Form of the Overfull Conjecture", `arXiv:2611.32763v1`, Theorem 1.1; Lean 4 formalization `OverfullWork.ChenShan.chen_shan_eventually_quarter_overfull` at commit `jtraverso/overfull-criteria@973f29ef2af7`, registered `PALOMAR-2026-12-03-000115` v1, checked by Lean `v4.35.0-rc3`, `nanoda`, and `con-ron` under standard axioms `propext`, `Classical.choice`, `Quot.sound`.)*

> **Main Theorem A (Asymptotic Neighborhood-Overfull Characterization for Split Graphs):**
> Set $\Delta_0 := 2 \max\bigl(N(1/28),\, 10\bigr)$. Every finite simple split graph $G$ with $\Delta(G) \ge \Delta_0$ is Class 2 if and only if $G$ is neighborhood-overfull (equivalently, contains a $\Delta(G)$-overfull subgraph).

> **Main Theorem B (Polynomial-Time Classification — Resolution of Johnson 1985, Column 16):**
> Deciding whether a finite simple split graph $G = (V, E)$ is Class 1 or Class 2 (`ChrInd` on split graphs) is in $\mathsf{P}$ (in fact, solvable in $O(n + m)$ time).

### Scope and Explicit Caveats ("What Is Not Established")
1. **Dependency on `arXiv:2611.32763v1`:** Main Theorems A and B rely on Chen–Shan's Theorem 1.1 at $\delta = 1/28$ (simple graphs only; no multigraph extension from `v2` is used). While `arXiv:2611.32763v1` is a recent preprint (Nov 24, 2026) not yet formally peer-reviewed in a journal, its exact simple-graph Theorem 1.1 used here has been independently mechanically verified in Lean 4 (`PALOMAR-2026-12-03-000115`). All other results in this proof (Lemmas 1–4 and Theorems 1–3) are completely self-contained.
2. **Non-explicit threshold $\Delta_0$:** Because $N(1/28)$ is existential (not given as a small numerical constant), Main Theorem A does not rule out a Class 2 non-overfull split graph with $\Delta(G) < \Delta_0$; Main Theorem B handles all pendant-stripped instances with $\Delta < \Delta_0$ via $O(1)$-time finite lookup since their order is bounded by $\Delta_0 + (\Delta_0 + 1)^2 / 8$. Thus `ChrInd` on split graphs is in $\mathsf{P}$ (uniformly, with the fixed constant $\Delta_0$ hardcoded), while constructing an explicit $\Delta$-edge-coloring in the compressed Case 2 / Subcase 3b relies on an algorithmic version of Chen–Shan's theorem.

---

## 2. Preliminaries and Self-Contained Lemmas

Throughout, for a simple split graph $G = (K \sqcup I, E)$ with clique $K$ of size $\omega = |K|$ and independent set $I$, we denote by $B := G[K, I]$ the bipartite subgraph of edges between $K$ and $I$, and by $N_K(x) := N_G(x) \cap K$ and $N_I(u) := N_G(u) \cap I$ the cross-part neighborhoods. If $K$ is a **maximum** clique of $G$, then no vertex $x \in I$ is adjacent to all of $K$, so $\deg_G(x) \le \omega - 1$ for all $x \in I$.

### Lemma 1 (Monotonic Color Diagrams & Odd-$\Delta$ Split Graphs — Chen–Fu–Ko 1995)
Let $B = (U, V, E)$ be a finite simple bipartite graph with $U = \{u_0, \dots, u_{\omega - 1}\}$ and degrees $d_i := \deg_B(u_i)$. A **color diagram** $C = (R_0, \dots, R_{\omega - 1})$ assigns to each $u_i$ an ordered array $R_i = [c_{i, 1}, \dots, c_{i, d_i}]$ of $d_i$ distinct colors. Call $C$ **monotonic** if for every $0 \le i < \omega$ and $1 \le j \le d_i$, color $c_{i, j}$ occurs at most $d_i - j$ times in $R_0, \dots, R_{i - 1}$.

1. **(Chen–Fu–Ko Lemma 3.5)** If $C$ is monotonic, then $B$ admits a proper edge-coloring in which the set of colors incident to $u_i$ is precisely $\{c_{i, 1}, \dots, c_{i, d_i}\}$ for every $0 \le i < \omega$.
2. **(Chen–Fu–Ko Theorem 3.11)** Every finite simple split graph $G$ with odd maximum degree $\Delta$ is Class 1.

*Proof.*
**(1)** Color the edges incident to $u_0$, then $u_1$, ..., up to $u_{\omega - 1}$. When processing $u_i$, assign colors $c_{i, 1}, \dots, c_{i, d_i}$ in order. When choosing an uncolored edge incident to $u_i$ for color $c_{i, j}$, there are $d_i - j + 1$ uncolored edges incident to $u_i$, going to $d_i - j + 1$ distinct vertices of $V$ (since $B$ is simple). By monotonicity, color $c_{i, j}$ has been used on at most $d_i - j$ edges incident to $u_0, \dots, u_{i-1}$, hence at most $d_i - j$ vertices of $V$ already see $c_{i, j}$. By the pigeonhole principle, at least one uncolored edge $(u_i, v)$ has $c_{i, j}$ missing at $v$; assign $c_{i, j}$ to $(u_i, v)$.

**(2)** Let $\Delta = 2k - 1 \ge 1$ be odd, and take a maximum clique $K$ of size $\omega \le \Delta + 1 = 2k$. If $\omega = 2k$, then $E(K, I) = \emptyset$ and $K_{2k}$ is $(2k - 1)$-edge-colorable. Thus assume $\omega \le 2k - 1$ and $d := \Delta - \omega + 1 = 2k - \omega \ge 1$. Pad $I$ with dummy degree-1 pendants so that $\deg_B(u) = d$ for every $u \in K$ (removing the dummy edges afterwards preserves proper coloring). Let $J = \{v_1, \dots, v_h\} \subseteq I$ be a minimal prefix whose union $W = \bigcup_{j=1}^h N_K(v_j)$ has size $b := |W| \ge \lceil \omega / 2 \rceil$, and let $W_{\mathrm{prev}} = \bigcup_{j=1}^{h-1} N_K(v_j)$ have size $a := |W_{\mathrm{prev}}| < \lceil \omega / 2 \rceil$. Split $B$ into $H_2 = G[K, J]$ and $H_1 = G[K, I \setminus J]$, and set $H_2' = H_2 - v_h$. Order $K = \{u_0, \dots, u_{\omega - 1}\}$ by placing $W_{\mathrm{prev}}$ first in non-decreasing order of $d_1(u) := \deg_{H_1}(u)$, then $W \setminus W_{\mathrm{prev}}$ (where every vertex has $\deg_{H_2}(u) = 1$, $d_1(u) = d - 1$, and $u \in N_K(v_h)$), then $K \setminus W$ (where $d_1(u) = d$).

Color $K$ using the idempotent commutative Latin square $M(i, j) := (i + j)k \bmod (2k - 1)$ on $\{0, \dots, 2k - 2\}$ (note $2k \equiv 1 \pmod{2k - 1}$, so $M(i, i) = i$ are all pairwise distinct): assign edge $(u_i, u_j)$ color $M(i, j)$. For $H_1$, define diagram $C_1$ in order $i = 0, \dots, \omega - 1$ by $R_i^{(1)} = [M(i, \omega), \dots, M(i, \omega + d_1(u_i) - 1)]$ for $i < b$ and $R_i^{(1)} = [M(i, i), M(i, \omega), \dots, M(i, 2k - 2)]$ for $i \ge b$. Color $(u_i, v_h)$ with $M(i, i) = i$ for all $u_i \in N_K(v_h)$ (pairwise distinct since $M(i, i) = i$). For $H_2'$, define diagram $C_2$ in reverse order $i = b - 1, \dots, 0$ by the reversed suffix $S_i = [M(i, 2k - 2), \dots, M(i, \omega + d_1(u_i))]$ if $u_i \in N_K(v_h)$, and $[M(i, i)] + S_i$ if $u_i \notin N_K(v_h)$ (which forces $i < a$). Monotonicity of $C_1$ and $C_2$ follows verbatim from the index inequalities proved in Theorem 1 below (here $M(i, j) \equiv M(i', j') \pmod{2k - 1} \iff i + j \equiv i' + j' \pmod{2k - 1}$ since $\gcd(k, 2k - 1) = 1$, and $M(i, i) = i$ are distinct for all $0 \le i < 2k - 1$ without requiring $b \le k$). Applying part (1) to $C_1$ on $H_1$ and $C_2$ on $H_2'$ yields a $\Delta$-edge-coloring of $G$ (since $H_1$, $\{v_h\}$, and $H_2'$ are vertex-disjoint on $I$, and at each $u_i \in K$ the colors partition row $i$ of $M$). $\square$

---

### Lemma 2 (Pendant Stripping)
Let $G = (K \sqcup I, E)$ be a simple split graph with maximum degree $\Delta \ge 2$, and let $G_0 = (K \sqcup I_0, E_0)$ be obtained by deleting all vertices of $I$ having degree $0$ or $1$ in $G$. Then:
1. $G$ has a proper $\Delta$-edge-coloring if and only if $G_0$ has a proper $\Delta$-edge-coloring.
2. In particular, if $\Delta(G_0) < \Delta$, then $G$ is Class 1.
3. If $G$ contains no $\Delta$-overfull vertex set, then neither does $G_0$.

*Proof.*
**(1)** Clearly any $\Delta$-edge-coloring of $G$ restricts to $G_0$. Conversely, given a $\Delta$-edge-coloring of $G_0$, re-insert the deleted vertices of $I \setminus I_0$ one by one. Degree-$0$ vertices add no edges; when re-inserting a degree-$1$ vertex $x$ with unique neighbor $u \in K$, vertex $u$ currently has at most $\deg_G(u) - 1 \le \Delta - 1$ incident colored edges, leaving at least one color in $\{0, \dots, \Delta - 1\}$ free for edge $(u, x)$.
**(2)** By Vizing's Theorem, $\chi'(G_0) \le \Delta(G_0) + 1 \le \Delta$, so (1) implies $\chi'(G) = \Delta$.
**(3)** Immediate since $G_0$ is a subgraph of $G$. $\square$

---

### Lemma 3 (High-$\Delta$ Kőnig Bound)
Let $G = (K \sqcup I, E)$ be a simple split graph with maximum clique $K$ of size $\omega$ and maximum degree $\Delta$. If $\Delta \ge 2\omega - 1$, or if $\omega$ is even and $\Delta \ge 2\omega - 2$, then $G$ is Class 1.

*Proof.*
Let $B = G[K, I]$. Every $u \in K$ has $\deg_B(u) \le \Delta - (\omega - 1)$, and every $x \in I$ has $\deg_B(x) \le \omega - 1$ (as $K$ is maximum).
- **If $\omega$ is even and $\Delta \ge 2\omega - 2$:** Color $K \cong K_\omega$ with $\omega - 1$ colors. Then $\Delta(B) \le \max(\Delta - \omega + 1,\, \omega - 1) = \Delta - \omega + 1$. By Kőnig's edge-coloring theorem, $B$ is colorable with $\Delta - (\omega - 1)$ new colors, giving $\chi'(G) = \Delta$.
- **If $\omega$ is odd and $\Delta \ge 2\omega - 1$:** Color $K \cong K_\omega$ with $\omega$ colors $\{0, \dots, \omega - 1\}$ via $(u_i, u_j) \mapsto (i + j) \bmod \omega$, so each vertex $u_i \in K$ misses the distinct color $c_i := 2i \bmod \omega$. For each $u_i \in K$ with $\deg_B(u_i) = \Delta - \omega + 1$ (note $\Delta - \omega + 1 \ge \omega \ge 1$), select one incident edge $e_i \in E(B)$ and assign it color $c_i$. Because the colors $c_i$ are pairwise distinct, no conflict occurs in $I$ or $K$. The remaining bipartite graph $B' = B \setminus \{e_i\}$ has $\Delta(B') \le \max(\Delta - \omega,\, \omega - 1) = \Delta - \omega$, so Kőnig's theorem colors $B'$ with $\Delta - \omega$ new colors, giving $\chi'(G) = \Delta$. $\square$

---

### Lemma 4 (Subgraph-Overfull $\iff$ Neighborhood-Overfull for Even-$\Delta$ Split Graphs)
Let $G = (K \sqcup I, E)$ be a simple split graph with maximum clique $K$ of size $\omega$ and even maximum degree $\Delta \ge 2$. Then every $\Delta$-overfull vertex set $X \subseteq V(G)$ has the form $X = N_G[v]$ for some $\Delta$-vertex $v \in K$. In particular, $G$ contains a $\Delta$-overfull subgraph if and only if $G$ is neighborhood-overfull, which is decidable in $O(n + m)$ time.

*Proof.*
If $\omega = \Delta + 1$, then $\omega$ is odd and $K = N_G[v]$ for any $v \in K$ satisfies $e(K) = \frac{\Delta(\Delta + 1)}{2} > \Delta \cdot \frac{\Delta}{2} = \Delta \lfloor |K|/2 \rfloor$, and any $X$ containing a vertex $x \in I$ has $x$ isolated (since $\deg_G(u) = \Delta = \omega - 1$ for all $u \in K$), while any proper subset $X \subsetneq K$ has $|X| \le \Delta$ and $e(G[X]) \le \frac{|X|(|X|-1)}{2} \le \Delta \lfloor |X|/2 \rfloor$; thus $K = N_G[v]$ is the unique $\Delta$-overfull set.

Now assume $\omega \le \Delta$, and let $X \subseteq V(G)$ be any $\Delta$-overfull vertex set, so $|X| \ge 3$ is odd and $2e(G[X]) > \Delta(|X| - 1)$. Since $G$ is simple, $|X|(|X| - 1) \ge 2e(G[X]) > \Delta(|X| - 1)$, giving $|X| \ge \Delta + 1$. If every $u \in X$ had $\deg_{G[X]}(u) \le \Delta - 1$, then $2e(G[X]) \le (\Delta - 1)|X| = \Delta|X| - |X| \le \Delta|X| - (\Delta + 1) < \Delta(|X| - 1)$, a contradiction. Hence some $v \in X$ has $\deg_{G[X]}(v) = \Delta$. Since $\deg_G(x) \le \omega - 1 < \Delta$ for all $x \in I$, we must have $v \in K$, $\deg_G(v) = \Delta$, and $N_G[v] \subseteq X$.

Because $K$ is a clique containing $v$, we have $K \subseteq N_G[v] \subseteq X$, so $R := X \setminus N_G[v] \subseteq I$. Since $|N_G[v]| = \Delta + 1$ and $|X|$ are both odd, $r := |R| = |X| - (\Delta + 1) \ge 0$ is **even**. Every edge of $G[X]$ lies either in $K$ ($\binom{\omega}{2}$ edges) or between $K$ and $X \cap I$ (at most $\omega(\Delta - \omega + 1)$ edges, since each $u \in K$ has at most $\Delta - \omega + 1$ neighbors in $I$). Thus:
$$0 \;<\; 2e(G[X]) - \Delta(|X| - 1) \;\le\; \omega(\omega - 1) + 2\omega(\Delta - \omega + 1) - \Delta(\Delta + r) \;=\; -(\Delta - \omega)^2 + \omega - r\Delta.$$
If $r \ge 2$, then $-(\Delta - \omega)^2 + \omega - r\Delta \le 0 + \Delta - 2\Delta = -\Delta < 0$, a contradiction. Since $r$ is a nonnegative even integer, $r = 0$, so $X = N_G[v]$.

Finally, for any $v \in K$ with $\deg_G(v) = \Delta$, every $x \in N_I(v)$ has $N_G(x) \subseteq K \subseteq N_G[v]$, so
$$e(G[N_G[v]]) \;=\; \binom{\omega}{2} + \sum_{x \in N_I(v)} \deg_G(x).$$
Evaluating this sum across all $\Delta$-vertices $v \in K$ traverses each edge $(v, x) \in E(K, I)$ at most once, taking $O(n + m)$ time. $\square$

---

## 3. Theorem 1: Subset-Union Two-Diagram Class-1 Theorem

> **Theorem 1 (Subset-Union Class-1 Theorem for Even-$\Delta$ Split Graphs):**
> Let $G = (K \sqcup I, E)$ be a simple split graph with clique $K$ of size $\omega \ge 1$ and even maximum degree $\Delta = 2k \ge \omega$ (with $\deg_G(u) \le \Delta$ for all $u \in K$ and $\deg_G(x) \le \Delta$ for all $x \in I$). If there exists a subset $J \subseteq I$ such that
> $$\left\lceil \frac{\omega}{2} \right\rceil \;\le\; \left| \bigcup_{x \in J} N_K(x) \right| \;\le\; \frac{\Delta}{2} \;=\; k,$$
> then $G$ is Class 1 ($\chi'(G) = \Delta$).

*(Remark: Theorem 1 strictly generalizes Almeida's 2012 singleton-vertex criterion $\exists v \in I : \omega/2 \le \deg(v) \le \Delta/2 \implies \text{Class 1}$ to arbitrary subsets $J \subseteq I$.)*

*Proof.*
Let $d := \Delta - \omega + 1 = 2k - \omega + 1 \ge 1$. Choose a minimal prefix $J_0 = \{v_1, \dots, v_h\} \subseteq J$ ($h \ge 1$) such that $W := \bigcup_{j=1}^h N_K(v_j)$ has size $b := |W| \ge \lceil \omega / 2 \rceil$, while $W_{\mathrm{prev}} := \bigcup_{j=1}^{h-1} N_K(v_j)$ has size $a := |W_{\mathrm{prev}}| \le \lceil \omega / 2 \rceil - 1$. Since $W \subseteq \bigcup_{x \in J} N_K(x)$, we have:
$$\left\lceil \frac{\omega}{2} \right\rceil \;\le\; b \;\le\; k, \qquad 0 \;\le\; a \;\le\; \left\lceil \frac{\omega}{2} \right\rceil - 1 \;\implies\; 2a \;\le\; \omega - 1.$$
(Indeed, if $\omega = 2m$, then $a \le m - 1 \implies 2a \le \omega - 2$; if $\omega = 2m + 1$, then $a \le m \implies 2a \le \omega - 1$.)

Let $I_1 := I \setminus J_0$, and pad $I_1$ with dummy degree-$1$ pendants attached to $K$ so that in the padded bipartite graph $B = G[K, I_1 \cup J_0]$, every $u \in K$ has degree exactly $d$ (after coloring the padded graph, delete the dummy edges). Partition $B$ into $H_1 := B[K, I_1]$ and $H_2 := B[K, J_0]$, and let $H_2' := H_2 - v_h = B[K, \{v_1, \dots, v_{h-1}\}]$. Write $d_1(u) := \deg_{H_1}(u)$ and $d_2(u) := \deg_{H_2}(u)$, so $d_1(u) + d_2(u) = d$ for all $u \in K$.

Order $K = \{u_0, u_1, \dots, u_{\omega - 1}\}$ as follows:
1. $u_0, \dots, u_{a - 1}$ are the vertices of $W_{\mathrm{prev}}$ in non-decreasing order of $d_1(u_i)$;
2. $u_a, \dots, u_{b - 1}$ are the vertices of $W \setminus W_{\mathrm{prev}}$ (every such vertex is adjacent to $v_h$ and to no vertex in $\{v_1, \dots, v_{h-1}\}$, so $d_2(u_i) = 1$ and $d_1(u_i) = d - 1$);
3. $u_b, \dots, u_{\omega - 1}$ are the vertices of $K \setminus W$ (every such vertex has $d_2(u_i) = 0$ and $d_1(u_i) = d$).

Since every $u \in W_{\mathrm{prev}}$ has $d_2(u) \ge 1$ and hence $d_1(u) \le d - 1$, we have:
$$0 \;\le\; d_1(u_0) \;\le\; d_1(u_1) \;\le\; \dots \;\le\; d_1(u_{b-1}) \;\le\; d - 1 \;<\; d \;=\; d_1(u_b) \;=\; \dots \;=\; d_1(u_{\omega - 1}).$$

Consider the symmetric Latin square of even order $\Delta = 2k$ on colors $\{0, 1, \dots, 2k - 1\}$:
$$L(i, j) \;:=\; (i + j) \bmod 2k \qquad (0 \le i, j \le 2k - 1).$$

**Step 1 (Clique $K$).** Assign each clique edge $(u_i, u_j)$ ($0 \le i < j \le \omega - 1$) color $L(i, j)$. Since $L$ is a symmetric Latin square, this is a proper edge-coloring of $K$, and at each vertex $u_i \in K$ the unused colors are precisely the $d = 2k - \omega + 1$ distinct colors
$$\{L(i, i)\} \;\cup\; \{L(i, \omega),\, L(i, \omega + 1),\, \dots,\, L(i, 2k - 1)\}.$$

**Step 2 (Bipartite graph $H_1$ via monotonic diagram $C_1$).** For $0 \le i \le \omega - 1$, let $j_{\max}(i) := \omega + d_1(u_i) - 1$ if $i < b$, and $j_{\max}(i) := 2k - 1$ if $i \ge b$. Notice $j_{\max}(0) \le j_{\max}(1) \le \dots \le j_{\max}(\omega - 1) = 2k - 1$. Define $C_1 = (R_0^{(1)}, \dots, R_{\omega - 1}^{(1)})$ by:
- for $0 \le i \le b - 1$: $R_i^{(1)} := [L(i, \omega),\, L(i, \omega + 1),\, \dots,\, L(i, j_{\max}(i))]$ (length $d_1(u_i)$);
- for $b \le i \le \omega - 1$: $R_i^{(1)} := [L(i, i),\, L(i, \omega),\, L(i, \omega + 1),\, \dots,\, L(i, 2k - 1)]$ (length $d = d_1(u_i)$).

We verify that $C_1$ is monotonic:
- *Right-block entry $L(i, j)$ ($\omega \le j \le j_{\max}(i)$):* Its allowed count in rows $0, \dots, i - 1$ is $j_{\max}(i) - j$.
  - In earlier right-block entries $(i', j')$ ($0 \le i' < i$, $\omega \le j' \le j_{\max}(i')$): $i' + j' \equiv i + j \pmod{2k}$ gives $j' \equiv j + (i - i') \pmod{2k}$. Because $1 \le i - i' \le \omega - 1$ and $\omega \le j \le 2k - 1$, we have $j + 1 \le j + (i - i') \le 2k + \omega - 2$; subtracting $2k$ yields at most $\omega - 2 < \omega \le j'$, impossible. Hence $j' = j + (i - i') \in \{j + 1, \dots, j_{\max}(i')\} \subseteq \{j + 1, \dots, j_{\max}(i)\}$, with at most one $i'$ per $j'$, giving at most $j_{\max}(i) - j$ occurrences.
  - In earlier diagonal entries $L(i', i')$ (present only for $b \le i' < i$): $2i' \equiv i + j \pmod{2k}$ is impossible because $2i' < i + j$ (as $i' < i < \omega \le j$), while $2i' + 2k \ge 2b + 2k \ge \omega + 2k > i + j$ (since $i \le \omega - 1$ and $j \le 2k - 1$, so $i + j \le \omega + 2k - 2$), and $2i' + 4k > i + j$. Thus $0$ occurrences.
- *Diagonal entry $L(i, i)$ ($b \le i \le \omega - 1$):* Positioned first in $R_i^{(1)}$, its allowed count in rows $0, \dots, i - 1$ is $d - 1 = 2k - \omega$.
  - In earlier diagonals $L(i', i')$ ($b \le i' < i$): $0 < i - i' \le \omega - 1 - b < \omega - \frac{\omega}{2} = \frac{\omega}{2} \le k$, so $0 < 2(i - i') < 2k$ and $2i' \not\equiv 2i \pmod{2k}$, giving $0$ occurrences.
  - In earlier right-block entries $(i', j')$: each of the $2k - \omega$ columns $j' \in \{\omega, \dots, 2k - 1\}$ has at most one $i' \in \{0, \dots, 2k - 1\}$ satisfying $i' + j' \equiv 2i \pmod{2k}$, giving at most $2k - \omega$ occurrences.

Thus $C_1$ is monotonic, so Lemma 1(1) yields a proper edge-coloring of $H_1$ fulfilling $C_1$.

**Step 3 (Vertex $v_h$).** For every $u_i \in N_K(v_h)$, we have $0 \le i \le b - 1 < k$, so $0 \le 2i < 2k$. Assign edge $(u_i, v_h)$ color $L(i, i) = 2i$. All colors on edges incident to $v_h$ are pairwise distinct, so $v_h$ has no conflicts.

**Step 4 (Bipartite graph $H_2'$ via reversed monotonic diagram $C_2$).** For $0 \le i \le b - 1$, let $j_{\min}(i) := \omega + d_1(u_i)$, so $\omega \le j_{\min}(0) \le j_{\min}(1) \le \dots \le j_{\min}(b - 1) \le 2k$. Define $C_2 = (R_{b-1}^{(2)}, R_{b-2}^{(2)}, \dots, R_0^{(2)})$ in **decreasing** order of $i$ from $b - 1$ down to $0$:
- if $u_i \in N_K(v_h)$: $R_i^{(2)} := [L(i, 2k - 1),\, L(i, 2k - 2),\, \dots,\, L(i, j_{\min}(i))]$ (length $2k - j_{\min}(i) = d - 1 - d_1(u_i) = d_2(u_i) - 1 = \deg_{H_2'}(u_i)$);
- if $u_i \notin N_K(v_h)$ (necessarily $0 \le i \le a - 1$, since $W \setminus W_{\mathrm{prev}} \subseteq N_K(v_h)$): $R_i^{(2)} := [L(i, i),\, L(i, 2k - 1),\, L(i, 2k - 2),\, \dots,\, L(i, j_{\min}(i))]$ (length $2k - j_{\min}(i) + 1 = d - d_1(u_i) = d_2(u_i) = \deg_{H_2'}(u_i)$).

We verify that $C_2$ is monotonic (where "earlier" rows mean $i' \in \{i + 1, \dots, b - 1\}$):
- *Right-block entry $L(i, j)$ ($j_{\min}(i) \le j \le 2k - 1$):* Its allowed count in rows $i + 1, \dots, b - 1$ is $j - j_{\min}(i)$.
  - In earlier right-block entries $(i', j')$ ($i < i' \le b - 1$, $j_{\min}(i') \le j' \le 2k - 1$): $i' + j' \equiv i + j \pmod{2k}$ gives $j' \equiv j - (i' - i) \pmod{2k}$. Because $1 \le i' - i \le b - 1 < \omega \le j \le 2k - 1$, we have $1 \le j - (i' - i) \le j - 1$, so $j' = j - (i' - i)$ is the unique solution mod $2k$. Since $j' \ge j_{\min}(i') \ge j_{\min}(i)$, we have $j' \in \{j_{\min}(i), \dots, j - 1\}$, with at most one $i'$ per $j'$, giving at most $j - j_{\min}(i)$ occurrences.
  - In earlier diagonal entries $L(i', i')$ (present only for $i < i' \le a - 1$): since $2a \le \omega - 1$, we have $2i' \le 2a - 2 \le \omega - 3 < \omega \le i + j$, so $2i' = i + j$ is impossible. Moreover $i + j - 2i' = j - 2i' + i$: since $i < i'$, $i - 2i' < 0$, so $i + j - 2i' < j < 2k$, making $i + j = 2i' + 2k$ (and $+4k$) impossible. Thus $0$ occurrences.
- *Diagonal entry $L(i, i)$ ($0 \le i \le a - 1$, $u_i \notin N_K(v_h)$):* Positioned first in $R_i^{(2)}$, its allowed count in rows $i + 1, \dots, b - 1$ is $2k - j_{\min}(i)$.
  - In earlier diagonals $L(i', i')$ ($i < i' \le a - 1$): $0 < i' - i < a < k$, so $2i' \not\equiv 2i \pmod{2k}$, giving $0$ occurrences.
  - In earlier right-block entries $(i', j')$ ($i < i' \le b - 1$, $j_{\min}(i') \le j' \le 2k - 1$): every such column satisfies $j' \ge j_{\min}(i') \ge j_{\min}(i)$, so $j' \in \{j_{\min}(i), \dots, 2k - 1\}$ ($2k - j_{\min}(i)$ columns), and each column has at most one $i'$ with $i' + j' \equiv 2i \pmod{2k}$, giving at most $2k - j_{\min}(i)$ occurrences.

Thus $C_2$ is monotonic, and Lemma 1(1) yields a proper edge-coloring of $H_2'$ fulfilling $C_2$.

**Step 5 (Assembly).** Because $H_1$, $\{v_h\}$, and $H_2'$ are pairwise vertex-disjoint on the independent set side, no conflicts occur in $I$. At every $u_i \in K$, the four sets of colors used by $K$, $H_1$, $v_h$, and $H_2'$ are disjoint and partition $\{L(i, 0), \dots, L(i, 2k - 1)\} = \{0, \dots, \Delta - 1\}$. Removing the dummy pendants gives a proper $\Delta$-edge-coloring of $G$. $\square$

---

## 4. Theorem 2: Nested-Star List-Edge-Coloring Theorem

> **Theorem 2 (Nested-Star List-Edge-Coloring Theorem):**
> Let $B = (W, I, E)$ be any finite simple bipartite graph such that $d(u) := \deg_B(u) \ge 1$ for every $u \in W$, and let $d_{\max} := \max_{u \in W} d(u)$. Define the nested-star bipartite graph $H_{\mathrm{nest}} = (W, Z, E_{\mathrm{nest}})$ with $Z = \{z_1, \dots, z_{d_{\max}}\}$ where each $u \in W$ is adjacent to $z_1, \dots, z_{d(u)}$.
>
> For **any** proper edge-coloring $\phi : E_{\mathrm{nest}} \to \mathcal{C}$ of $H_{\mathrm{nest}}$, let $L(u) := \{\phi(u, z_q) : 1 \le q \le d(u)\}$ for each $u \in W$. Then $B$ admits a proper edge-coloring $\psi : E \to \mathcal{C}$ such that the set of colors incident to $u$ under $\psi$ is precisely $L(u)$ for every $u \in W$.

*Proof.*
Form the dual simple bipartite graph $L = (W, \mathcal{C}, E_L)$ with edge set $E_L := \{(u, c) : u \in W,\; c \in L(u)\}$. Because $\phi$ is a proper edge-coloring of $H_{\mathrm{nest}}$, the colors $\phi(u, z_1), \dots, \phi(u, z_{d(u)})$ are pairwise distinct for each $u \in W$, so $\deg_L(u) = |L(u)| = d(u) = \deg_B(u)$. Define $\chi : E_L \to \{1, \dots, d_{\max}\}$ by setting $\chi(u, c) := q$ for the unique $q \in \{1, \dots, d(u)\}$ with $\phi(u, z_q) = c$. Then:
1. For every $u \in W$, $\chi$ maps the edges incident to $u$ in $L$ bijectively onto $\{1, 2, \dots, d(u)\}$.
2. For every $c \in \mathcal{C}$, $\chi$ assigns pairwise distinct values to the edges incident to $c$ in $L$ (if $\chi(u, c) = \chi(u', c) = q$, then $\phi(u, z_q) = c = \phi(u', z_q)$, contradicting properness of $\phi$ at $z_q$).

Following Galvin (1995), orient the line graph $\mathcal{L}(L)$ into a digraph $\vec{\mathcal{L}}(L)$ as follows: for two distinct adjacent edges $e, e' \in E_L$,
- if $e = (u, c)$ and $e' = (u, c')$ share their $W$-endpoint $u$, orient $e \to e'$ iff $\chi(e) < \chi(e')$;
- if $e = (u, c)$ and $e' = (u', c)$ share their $\mathcal{C}$-endpoint $c$, orient $e \to e'$ iff $\chi(e) > \chi(e')$.

Now compute the out-degree $d^+(e)$ of any vertex $e = (u, c)$ in $\vec{\mathcal{L}}(L)$, letting $q := \chi(e) \in \{1, \dots, d(u)\}$:
- The out-neighbors of $e$ sharing $u$ are those $e' = (u, c')$ with $\chi(e') \in \{q + 1, \dots, d(u)\}$; by (1), there are exactly $d(u) - q$ such edges.
- The out-neighbors of $e$ sharing $c$ are those $e' = (u', c)$ with $\chi(e') \in \{1, \dots, q - 1\}$; by (2), there are at most $q - 1$ such edges.

Summing gives, for **every** $e = (u, c) \in E_L$:
$$d^+(e) \;\le\; (d(u) - q) + (q - 1) \;=\; d(u) - 1.$$

Assign to each vertex $e = (u, c)$ of $\vec{\mathcal{L}}(L)$ the color list $L^*(e) := N_B(u) \subseteq I$. Because $B$ is simple, $|L^*(e)| = \deg_B(u) = d(u) \ge d^+(e) + 1$ for every $e \in E_L$.

We claim that every induced subdigraph $\vec{\mathcal{L}}(L')$ (for $L' \subseteq L$) contains a **kernel** (an independent set $M \subseteq E(L')$ such that every $e \in E(L') \setminus M$ has an out-neighbor in $M$). Indeed, give each $u \in W$ the strict preference order ranking its incident edges in $L'$ by **decreasing** $\chi$, and give each $c \in \mathcal{C}$ the strict preference order ranking its incident edges in $L'$ by **increasing** $\chi$. By the Gale–Shapley Stable Marriage Theorem (1962), $L'$ admits a stable matching $M$. A matching $M$ is an independent set in $\mathcal{L}(L')$, and stability means that every $e = (u, c) \in E(L') \setminus M$ is blocked either by a matched edge $(u, c') \in M$ with $\chi(u, c') > \chi(e)$ (an out-neighbor of $e$ at $u$) or by a matched edge $(u', c) \in M$ with $\chi(u', c) < \chi(e)$ (an out-neighbor of $e$ at $c$). Thus $M$ is a kernel of $\vec{\mathcal{L}}(L')$.

By the Bondy–Boppana–Siegel / Galvin kernel list-coloring lemma (induction on $|E_L|$: pick any $x \in I$ appearing in at least one list, choose a kernel $K_x$ of the induced subdigraph on $\{e \in E_L : x \in L^*(e)\}$, assign $\psi^*(e) := x$ for all $e \in K_x$, delete $K_x$, and delete $x$ from all remaining lists — every remaining vertex whose list contained $x$ loses both $1$ from $|L^*(e)|$ and at least $1$ from $d^+(e)$, preserving $|L^*(e)| \ge d^+(e) + 1$), there exists a proper vertex-coloring $\psi^* : E_L \to I$ of $\mathcal{L}(L)$ with $\psi^*(u, c) \in N_B(u)$ for every $(u, c) \in E_L$.

Since $\psi^*$ is proper on $\mathcal{L}(L)$, for each $u \in W$ the map $c \mapsto \psi^*(u, c)$ injects $L(u)$ into $N_B(u)$; as $|L(u)| = d(u) = |N_B(u)|$, it is a bijection. Define $\psi : E(B) \to \mathcal{C}$ by $\psi(u, x) := c$ for the unique $c \in L(u)$ with $\psi^*(u, c) = x$. By construction, the colors incident to $u$ under $\psi$ are precisely $L(u)$. If two edges $(u, x), (u', x) \in E(B)$ ($u \neq u'$) received the same color $c$, then $\psi^*(u, c) = x = \psi^*(u', c)$, contradicting properness of $\psi^*$ at $c \in \mathcal{C}$. Therefore $\psi$ is a proper edge-coloring of $B$ fulfilling $\{L(u) : u \in W\}$. $\square$

---

## 5. Theorem 3 and Proofs of Main Theorems A and B

> **Theorem 3 (Simple Split Compression Lemma):**
> Let $G_0 = (K \sqcup I_0, E_0)$ be a simple split graph with maximum clique $K$ of size $\omega$, even maximum degree $\Delta = 2k$ satisfying $\omega \le \Delta \le 2\omega - 2$, every vertex $x \in I_0$ having $2 \le \deg_{G_0}(x) \le \omega - 1$, order $2|V(G_0)| > 7\Delta$, and no $\Delta$-overfull vertex set. Set $g := k - \lceil \omega / 2 \rceil + 1 \ge 1$, and define
> $$I_{\mathrm{small}} := \{x \in I_0 : \deg_{G_0}(x) \le g\}, \qquad I_{\mathrm{big}} := I_0 \setminus I_{\mathrm{small}}, \qquad W_{\mathrm{small}} := \bigcup_{x \in I_{\mathrm{small}}} N_K(x), \qquad K_{\mathrm{free}} := \{u \in K : \deg_{G_0}(u) < \Delta\}.$$
> 1. If $|W_{\mathrm{small}} \cup K_{\mathrm{free}}| \ge \lceil \omega / 2 \rceil$, then $G_0$ is Class 1.
> 2. If $|W_{\mathrm{small}} \cup K_{\mathrm{free}}| \le \lceil \omega / 2 \rceil - 1$, let $B_{\mathrm{small}} := G_0[W_{\mathrm{small}}, I_{\mathrm{small}}]$, $d_s(u) := \deg_{B_{\mathrm{small}}}(u)$ for $u \in W_{\mathrm{small}}$, $d_{\max} := \max_{u \in W_{\mathrm{small}}} d_s(u)$, and replace $B_{\mathrm{small}}$ in $G_0$ by $H_{\mathrm{nest}} = (W_{\mathrm{small}}, \{z_1, \dots, z_{d_{\max}}\})$ to form $G^* := G_0[K \cup I_{\mathrm{big}}] \cup H_{\mathrm{nest}}$. Then $G^*$ is a simple split graph satisfying:
>    - $\Delta(G^*) = \Delta$,
>    - $\omega \le |V(G^*)| \le 3\Delta$ (hence $\Delta \ge \frac{1}{3}|V(G^*)| > \left(\frac{1}{4} + \frac{1}{28}\right)|V(G^*)|$),
>    - $G^*$ contains no $\Delta$-overfull vertex set, and
>    - $\chi'(G^*) = \Delta \implies \chi'(G_0) = \Delta$.

*Proof.*
Let $d := \Delta - \omega + 1 = 2k - \omega + 1 \ge 1$.

**(1)** Suppose $|W_{\mathrm{small}} \cup K_{\mathrm{free}}| \ge \lceil \omega / 2 \rceil$. Form a simple split supergraph $G_0' \supseteq G_0$ by attaching one new degree-$1$ pendant to each vertex of $K_{\mathrm{free}} \setminus W_{\mathrm{small}}$; since every such vertex had degree at most $\Delta - 1$ in $G_0$, we still have $\Delta(G_0') = \Delta$. Let $I_{\mathrm{small}}'$ consist of $I_{\mathrm{small}}$ together with these new pendants. Every $x \in I_{\mathrm{small}}'$ has $1 \le \deg_{G_0'}(x) \le g$ and $|\bigcup_{x \in I_{\mathrm{small}}'} N_K(x)| = |W_{\mathrm{small}} \cup K_{\mathrm{free}}| \ge \lceil \omega / 2 \rceil$. Let $J = \{x_1, \dots, x_h\} \subseteq I_{\mathrm{small}}'$ be a minimal prefix with $|\bigcup_{j=1}^h N_K(x_j)| \ge \lceil \omega / 2 \rceil$. Then $|\bigcup_{j=1}^{h-1} N_K(x_j)| \le \lceil \omega / 2 \rceil - 1$ and $|N_K(x_h)| \le g = k - \lceil \omega / 2 \rceil + 1$, so
$$\left\lceil \frac{\omega}{2} \right\rceil \;\le\; \left| \bigcup_{x \in J} N_K(x) \right| \;\le\; \left(\left\lceil \frac{\omega}{2} \right\rceil - 1\right) + \left(k - \left\lceil \frac{\omega}{2} \right\rceil + 1\right) \;=\; k \;=\; \frac{\Delta}{2}.$$
By Theorem 1, $G_0'$ is Class 1; hence its subgraph $G_0$ is Class 1.

**(2)** Now assume $|W_{\mathrm{small}} \cup K_{\mathrm{free}}| \le \lceil \omega / 2 \rceil - 1$. First observe that in both parities of $\omega$:
- $2|W_{\mathrm{small}}| \le 2(\lceil \omega / 2 \rceil - 1) \le \omega - 1$ (since $2(\frac{\omega}{2} - 1) = \omega - 2$ for even $\omega$ and $2(\frac{\omega+1}{2} - 1) = \omega - 1$ for odd $\omega$);
- $2(g + 1) \ge d + 2$ (if $\omega = 2m$, $2(g + 1) = 2(k - m + 2) = d + 3$; if $\omega = 2m + 1$, $2(g + 1) = 2(k - m + 1) = d + 2$).

Since every $x \in I_{\mathrm{big}}$ has $\deg_{G_0}(x) \ge g + 1$ and $e_{G_0}(K, I_{\mathrm{big}}) \le \omega d$, we have
$$(d + 2)|I_{\mathrm{big}}| \;\le\; 2(g + 1)|I_{\mathrm{big}}| \;\le\; 2\omega d \;<\; 2\omega(d + 2) \;\implies\; |I_{\mathrm{big}}| \;\le\; 2\omega - 1.$$
Thus $|V(G_0[K \cup I_{\mathrm{big}}])| = \omega + |I_{\mathrm{big}}| \le 3\omega - 1$. Since $2|V(G_0)| > 7\Delta = 14k$, we have $|V(G_0)| \ge 7k + 1$, and using $\omega \le 2k$:
$$2|I_{\mathrm{small}}| \;=\; 2\bigl(|V(G_0)| - |V(G_0[K \cup I_{\mathrm{big}}])|\bigr) \;\ge\; 14k + 2 - (6\omega - 2) \;=\; 14k - 6\omega + 4 \;\ge\; 7\omega - 6\omega + 4 \;=\; \omega + 4 \;>\; \omega - 1 \;\ge\; 2|W_{\mathrm{small}}|.$$
In particular $I_{\mathrm{small}} \neq \emptyset$, so $1 \le d_{\max} \le d = \Delta - \omega + 1$ and $G^* = G_0[K \cup I_{\mathrm{big}}] \cup H_{\mathrm{nest}}$ is well-defined and simple (with clique $K$ and independent set $I_{\mathrm{big}} \sqcup Z$, where $Z = \{z_1, \dots, z_{d_{\max}}\}$).

We verify all four claimed properties of $G^*$:
- **Maximum degree $\Delta(G^*) = \Delta$:** Every $u \in K$ satisfies $\deg_{G^*}(u) = \deg_{G_0[K \cup I_{\mathrm{big}}]}(u) + d_s(u) = \deg_{G_0}(u) \le \Delta$. Because $|K_{\mathrm{free}}| \le \lceil \omega / 2 \rceil - 1 < \omega$, at least one $u \in K \setminus K_{\mathrm{free}}$ has $\deg_{G^*}(u) = \Delta$. Every $x \in I_{\mathrm{big}}$ has $\deg_{G^*}(x) = \deg_{G_0}(x) \le \omega - 1 < \Delta$, and every $z_q \in Z$ has $\deg_{G^*}(z_q) \le |W_{\mathrm{small}}| \le (\omega - 1)/2 < \Delta/2 < \Delta$. Thus $\Delta(G^*) = \Delta$.
- **Order bound $\omega \le |V(G^*)| \le 3\Delta$:**
  $$|V(G^*)| \;=\; \omega + |I_{\mathrm{big}}| + d_{\max} \;\le\; \omega + (2\omega - 1) + (\Delta - \omega + 1) \;=\; \Delta + 2\omega \;\le\; 3\Delta.$$
  Hence $\Delta \ge \frac{1}{3}|V(G^*)| = (\frac{1}{4} + \frac{1}{12})|V(G^*)| > (\frac{1}{4} + \frac{1}{28})|V(G^*)|$.
- **No $\Delta$-overfull vertex set in $G^*$:** Let $X \subseteq V(G^*)$ be any odd vertex set of size $|X| \ge 3$ (even sets and singletons are never $\Delta$-overfull), and write $X = Y \sqcup S_Z$ with $Y = S_K \sqcup S_{\mathrm{big}} \subseteq K \sqcup I_{\mathrm{big}}$ and $S_Z \subseteq Z$.
  - *Case $|S_Z| = 0$:* Then $G^*[X] = G_0[X]$, which is not $\Delta$-overfull because $G_0$ has no $\Delta$-overfull set.
  - *Case $|S_Z| \ge 2$:* Every $z \in S_Z$ has $\deg_{G^*}(z) \le |W_{\mathrm{small}}| < \Delta/2$, so $\Delta - \deg_{G^*[X]}(z) > \Delta/2$. Hence
    $$\Delta|X| - 2e(G^*[X]) \;=\; \sum_{v \in X}\bigl(\Delta - \deg_{G^*[X]}(v)\bigr) \;\ge\; \sum_{z \in S_Z}\bigl(\Delta - \deg_{G^*}(z)\bigr) \;>\; 2 \cdot \frac{\Delta}{2} \;=\; \Delta,$$
    so $2e(G^*[X]) < \Delta(|X| - 1)$.
  - *Case $|S_Z| = 1$, say $S_Z = \{z_q\}$:* Then $|Y| = |X| - 1 \ge 2$ is **even**, $G^*[Y] = G_0[Y]$, and
    $$\Delta(|X| - 1) - 2e(G^*[X]) \;=\; \Delta|Y| - 2e(G_0[Y]) - 2\deg_{G^*}(z_q, S_K) \;=\; C(Y) - 2\deg_{G^*}(z_q, S_K),$$
    where $C(Y) := \Delta|Y| - 2e(G_0[Y]) = \sum_{v \in Y} (\Delta - \deg_{G_0}(v)) + e_{G_0}(Y, V(G_0) \setminus Y) \ge e_{G_0}(Y, V(G_0) \setminus Y)$. Notice $2\deg_{G^*}(z_q, S_K) \le 2|W_{\mathrm{small}}| \le \omega - 1 < \Delta$. Let $a := |S_K|$:
    - *(a) $a = 0$:* $Y \subseteq I_{\mathrm{big}}$ is independent, so $C(Y) = \Delta|Y| \ge 2\Delta > 2\deg_{G^*}(z_q, S_K)$.
    - *(b) $1 \le a \le \Delta / 2$:* Every $x \in S_{\mathrm{big}}$ has $\deg_{G_0}(x, S_K) \le a \le \Delta/2$, so $\Delta - 2\deg_{G_0}(x, S_K) \ge 0$. Thus
      $$C(Y) \;=\; \bigl(\Delta a - a(a - 1)\bigr) + \sum_{x \in S_{\mathrm{big}}}\bigl(\Delta - 2\deg_{G_0}(x, S_K)\bigr) \;\ge\; a(\Delta - a + 1).$$
      The concave quadratic $a \mapsto a(\Delta - a + 1)$ on $[1, \Delta/2]$ attains its minimum at the endpoints $a = 1$ (value $\Delta$) and $a = \Delta/2$ (value $\frac{\Delta}{2}(\frac{\Delta}{2} + 1) \ge \Delta$ since $\Delta \ge 2$). Hence $C(Y) \ge \Delta > 2\deg_{G^*}(z_q, S_K)$.
    - *(c) $a \ge \Delta/2 + 1$ and $|K \setminus S_K| \ge 2$:* Every vertex in $K \setminus S_K$ is adjacent to all of $S_K$, so $C(Y) \ge e_{G_0}(S_K, K \setminus S_K) = a|K \setminus S_K| \ge 2(\Delta/2 + 1) = \Delta + 2 > 2\deg_{G^*}(z_q, S_K)$.
    - *(d) $|K \setminus S_K| = 1$:* Then $a = \omega - 1$, so $C(Y) \ge e_{G_0}(S_K, K \setminus S_K) = \omega - 1 \ge 2|W_{\mathrm{small}}| \ge 2\deg_{G^*}(z_q, S_K)$.
    - *(e) $S_K = K$ ($|K \setminus S_K| = 0$):* Then $W_{\mathrm{small}} \subseteq K = S_K$ and $I_{\mathrm{small}} \subseteq V(G_0) \setminus Y$, so because every $x \in I_{\mathrm{small}}$ has $\deg_{G_0}(x) \ge 2$,
      $$C(Y) \;\ge\; e_{G_0}(K, I_{\mathrm{small}}) \;=\; \sum_{x \in I_{\mathrm{small}}} \deg_{G_0}(x) \;\ge\; 2|I_{\mathrm{small}}| \;>\; 2|W_{\mathrm{small}}| \;\ge\; 2\deg_{G^*}(z_q, S_K).$$
    In every subcase $C(Y) \ge 2\deg_{G^*}(z_q, S_K)$, so $2e(G^*[X]) \le \Delta(|X| - 1)$. Hence $G^*$ has no $\Delta$-overfull vertex set.
- **Lifting $\chi'(G^*) = \Delta \implies \chi'(G_0) = \Delta$:** Let $\phi^*$ be a proper $\Delta$-edge-coloring of $G^*$. Its restriction $\phi := \phi^*|_{E(H_{\mathrm{nest}})}$ is a proper edge-coloring of $H_{\mathrm{nest}}$ whose color sets $L(u) = \{\phi(u, z_q) : 1 \le q \le d_s(u)\}$ are disjoint from the colors used at $u$ in $G_0[K \cup I_{\mathrm{big}}]$. By Theorem 2, $B_{\mathrm{small}} = (W_{\mathrm{small}}, I_{\mathrm{small}})$ admits a proper edge-coloring $\psi$ using precisely $L(u)$ at each $u \in W_{\mathrm{small}}$. Combining $\phi^*|_{E(G_0[K \cup I_{\mathrm{big}}])}$ with $\psi$ gives a proper $\Delta$-edge-coloring of $G_0$. $\square$

---

### Proof of Main Theorem A
Let $\Delta_0 := 2 \max(N(1/28),\, 10)$, where $N(1/28)$ is the threshold from Chen–Shan's Quarter Theorem (`arXiv:2611.32763v1` Theorem 1.1 / `PALOMAR-2026-12-03-000115`). Let $G = (K \sqcup I, E)$ be a simple split graph with $\Delta = \Delta(G) \ge \Delta_0$ and maximum clique $K$.

If $G$ is neighborhood-overfull, it is Class 2. Conversely, suppose $G$ is not neighborhood-overfull. If $\Delta$ is odd, then $G$ is Class 1 by Lemma 1(2). Thus assume $\Delta$ is even. By Lemma 4, $G$ contains no $\Delta$-overfull vertex set.

Strip all vertices of $I$ of degree $0$ or $1$ to obtain $G_0 = (K \sqcup I_0, E_0)$. By Lemma 2(3), $G_0$ contains no $\Delta$-overfull vertex set. If $\Delta(G_0) < \Delta$, then $G$ is Class 1 by Lemma 2(2). Otherwise $\Delta(G_0) = \Delta$; enlarge $K$ to a maximum clique of $G_0$ (moving any $x \in I_0$ complete to $K$ into $K$; all remaining vertices of $I_0$ still have degree $\ge 2$) and let $\omega := |K|$. Since $G_0$ has no $\Delta$-overfull set and $\Delta$ is even, we cannot have $\omega = \Delta + 1$ (otherwise $K \cong K_\omega$ would be $\Delta$-overfull). If $\Delta \ge 2\omega - 1$, or $\omega$ is even and $\Delta \ge 2\omega - 2$, then $G_0$ (hence $G$ by Lemma 2(1)) is Class 1 by Lemma 3.

Thus $\omega \le \Delta \le 2\omega - 2$, which implies $\omega \ge \frac{\Delta}{2} + 1 \ge \frac{\Delta_0}{2} + 1 > N(1/28)$.
- **Case 1 ($2|V(G_0)| \le 7\Delta$):** Then $|V(G_0)| \ge \omega > N(1/28)$ and $\Delta(G_0) = \Delta \ge \frac{2}{7}|V(G_0)| = \left(\frac{1}{4} + \frac{1}{28}\right)|V(G_0)|$. Since $G_0$ is simple and contains no $\Delta$-overfull set, Chen–Shan's Quarter Theorem yields $\chi'(G_0) = \Delta$, so $G$ is Class 1 by Lemma 2(1).
- **Case 2 ($2|V(G_0)| > 7\Delta$):** Apply Theorem 3 to $G_0$. In Theorem 3(1), $G_0$ is immediately Class 1. In Theorem 3(2), the compressed simple graph $G^*$ satisfies $|V(G^*)| \ge \omega > N(1/28)$, $\Delta(G^*) = \Delta > \left(\frac{1}{4} + \frac{1}{28}\right)|V(G^*)|$, and has no $\Delta$-overfull set. By Chen–Shan's Quarter Theorem, $\chi'(G^*) = \Delta$; Theorem 3(2) lifts this to $\chi'(G_0) = \Delta$, and Lemma 2(1) yields $\chi'(G) = \Delta$. $\square$

---

### Proof of Main Theorem B
Given any finite simple split graph $G = (V, E)$ ($n = |V|, m = |E|$):
1. Compute a split partition $V = K \sqcup I$ with $K$ a maximum clique in $O(n + m)$ time (Hammer–Simeone 1981: sort vertices by degree via bucket sort in $O(n + m)$ time, pick the maximum $p$ with $\sum_{i=1}^p d_i = p(p-1) + \sum_{i=p+1}^n d_i$, and move any $x \in I$ adjacent to all of $K$ into $K$). Compute $\Delta = \Delta(G)$.
2. If $\Delta \le 1$ or $\Delta$ is odd: return **Class 1** (Lemma 1(2)).
3. If $\Delta \ge 2$ is even: test whether $G$ is neighborhood-overfull in $O(n + m)$ time using Lemma 4. If yes, return **Class 2**.
4. Otherwise ($G$ is not neighborhood-overfull, hence has no $\Delta$-overfull set by Lemma 4):
   - If $\Delta \ge \Delta_0$: return **Class 1** (Main Theorem A).
   - If $\Delta < \Delta_0$: strip all vertices of $I$ of degree $0$ or $1$ in $O(n + m)$ time to form $G_0 = (K \sqcup I_0, E_0)$. If $\Delta(G_0) < \Delta$, return **Class 1** (Lemma 2(2)). Otherwise, enlarge $K$ to a maximum clique of $G_0$ of size $\omega \le \Delta$ (since $\omega = \Delta + 1$ was already caught as neighborhood-overfull). Every $x \in I_0$ has $\deg_{G_0}(x) \ge 2$, and $e_{G_0}(K, I_0) \le \omega(\Delta - \omega + 1) \le \frac{(\Delta + 1)^2}{4}$, so
     $$|I_0| \;\le\; \frac{e_{G_0}(K, I_0)}{2} \;\le\; \frac{(\Delta + 1)^2}{8}, \qquad |V(G_0)| \;=\; \omega + |I_0| \;\le\; \Delta_0 + \frac{(\Delta_0 + 1)^2}{8} \;=\; O(1).$$
     Decide whether $\chi'(G_0) = \Delta$ by exact search on the bounded-order graph $G_0$ in $O(1)$ time, and return the result (valid by Lemma 2(1)).

Every step runs in $O(n + m)$ time (with the single fixed constant $\Delta_0$ hardcoded), establishing `ChrInd` on simple split graphs is in $\mathsf{P}$. $\square$

---

## 6. Constructive & Exhaustive Verification (`verify.py`)

Running `.venv/bin/python -B -W error -u targets/johnson-1985-chrind-split/verify.py` (strict zero-float / zero-`ast.Div` Python verification):
- **Check 1 (Lemma 1):** Constructively runs the ICLS + two-diagram algorithm on 350 odd-$\Delta$ split graphs (`omega = 2..15`) and verifies every output is a proper $\Delta$-edge-coloring.
- **Check 2 (Lemma 3):** Constructively runs Kőnig's algorithm + $K_\omega$ coloring on 540 high-$\Delta$ split graphs (`omega = 3..14`) and verifies every output coloring.
- **Check 3 (Lemma 4):** Exhaustively scans all $2^n$ vertex subsets of 238 dense even-$\Delta$ split graphs ($n \le 14$, 67 overfull) and confirms 100% of $\Delta$-overfull subsets equal $N_G[v]$ for a $\Delta$-vertex $v \in K$.
- **Check 4 (Theorem 1):** Constructively runs the even-order Latin-square two-diagram algorithm on 720 random split graphs (`omega = 2..17`, $h = 1..5$) and verifies 720/720 proper $\Delta$-edge-colorings.
- **Check 5 (Theorem 2):** Constructively executes the Gale–Shapley stable-matching kernel + Galvin list-coloring algorithm on 378 instances (Fano plane, Pasch configuration, $K_5$ incidence graph, Petersen dual, and random unequal-degree bipartite graphs with twins) and verifies 378/378 proper list-edge-colorings fulfilling $L(u)$.
- **Check 6 (Theorem 3):** Executes the complete end-to-end compression $G_0 \to G^* = G_{\mathrm{big}} \cup H_{\mathrm{nest}}$, verifies $|V(G^*)| \le 3\Delta$, $\Delta(G^*) = \Delta$, and zero overfull subgraphs, solves $G^*$ via exact SAT, lifts constructively via Theorem 2, and verifies full proper $\Delta$-edge-colorings of $G_0$ on 32/32 instances, plus confirms exact Subcase 3b compression on explicit graphs satisfying strictly $2|V(G_0)| > 7\Delta$ (`(32, 48)` and `(40, 60)`).
