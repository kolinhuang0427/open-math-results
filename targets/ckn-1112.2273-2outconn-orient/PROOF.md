# Deciding `2-Vertex-Outconnected Orientation` on Simple Undirected Graphs Is $\mathsf{NP}$-Complete

**Target:** Marek Cygan, Guy Kortsarz, and Zeev Nutov, *"Steiner Forest Orientation Problems"*, `arXiv:1112.2273v2` (Dec. 10, 2011; rev. Jul. 18, 2012; *ESA 2012*, LNCS **7501**:347–358; *SIAM J. Discrete Math.* **27**(3):1503–1513, 2013), Section 4 *Conclusions and open problems* (`orientation.tex` L758–759):

> *"Moreover, even the decision version of determining whether an undirected graph admits a $2$-outconnected orientation is not known to be in P nor NP-complete."*

---

## Main Results

**Theorem 1 (`2-Vertex-Outconnected Orientation` is $\mathsf{NP}$-Complete).**
*Given an undirected graph $G = (V, E)$ and a root vertex $s \in V$, deciding whether $G$ admits an orientation $D$ that is $2$-vertex-outconnected from $s$ (i.e., containing $2$ internally vertex-disjoint directed $s \to v$ paths for every $v \in V \setminus \{s\}$) is $\mathsf{NP}$-complete. Hardness holds even when $G$ is restricted to **simple** undirected graphs that are $2$-vertex-connected, have minimum degree $\delta(G) \ge 3$, and admit both a $2$-edge-outconnected orientation and a half-integral fractional $2$-vertex-outconnected orientation.*

**Corollary 1 (Integrality Gap of the Natural Fractional / Biset Orientation Relaxation).**
*There exists an explicit $84$-vertex, $170$-edge simple undirected $2$-vertex-connected graph $G$ with $\delta(G) \ge 3$ and root $s \in V(G)$ that admits a half-integral fractional $2$-vertex-outconnected orientation $x \in \{0, \frac{1}{2}, 1\}^E$ (in particular, satisfying every biset cut inequality $d_{D(x)}^-(X_O, X_I) \ge 2 - |X_O \setminus X_I|$ for all $\emptyset \neq X_I \subseteq X_O \subseteq V \setminus \{s\}$ with $|X_O \setminus X_I| \le 1$) yet admits **no** integral $2$-vertex-outconnected orientation from $s$.*

### Proof Overview

Unlike strongly $2$-vertex-connected orientation on undirected graphs—which is solvable in polynomial time by Thomassen's theorem (*J. Combin. Theory Ser. B* **110**:67–78, 2015)—fixing a root $s$ breaks reversal symmetry because every edge incident to $s$ may without loss of generality be oriented out of $s$. Exploiting this asymmetry, we construct a **3-vertex simple directed-arc diode** $\mathrm{Diode}(a \to u)$ (`Lemma 1`) whose entry edge $\{a, d\}$ is forced to point $a \to d$ in every $2$-vertex-outconnected orientation (by deleting $u$), while carrying paths cleanly from $a$ to $u$. Combining two diodes per literal occurrence with an exact $4\mu(x)$ in-degree wheel lock on a variable cycle $B^x$ (`Lemma 2`) forces $B^x$ to orient strictly clockwise (`TRUE`) or strictly counterclockwise (`FALSE`), couples false literals to point inward from their clause vertex via a single vertex deletion $D - t_j$, and enforces clause satisfaction via a single vertex deletion $D - x_C$ directly from `3-SAT`. Completeness (`Lemma 3`) exhibits both the explicit orientation $D(\alpha)$ and an explicit pair of arc-disjoint spanning arborescences $(T_1, T_2)$ rooted at $s$.

---

## 1. Preliminaries and Exact Connectivity Characterization

Let $D = (V, A)$ be a directed graph with root $s \in V$. We say $D$ is **$k$-vertex-outconnected from $s$** (or simply **$k$-outconnected from $s$**, following `1112.2273` `orientation.tex` L752–759) if for every $v \in V \setminus \{s\}$, $D$ contains $k$ internally vertex-disjoint directed $s \to v$ paths. We say $D$ is **$k$-arc-outconnected from $s$** if for every $v \in V \setminus \{s\}$, $D$ contains $k$ arc-disjoint directed $s \to v$ paths (equivalently, $d_D^-(Y) \ge k$ for every $\emptyset \neq Y \subseteq V \setminus \{s\}$). Note that $1$-arc-outconnectedness and $1$-vertex-outconnectedness coincide: every vertex in $V$ is reachable from $s$ along a directed path.

**Proposition 1 (Menger Characterization for $k = 2$ and $\mathsf{NP}$ Membership).**
*A digraph $D = (V, A)$ with root $s \in V$ is $2$-vertex-outconnected from $s$ if and only if:*
1. *$D$ is $2$-arc-outconnected from $s$, and*
2. *for every $x \in V \setminus \{s\}$, the digraph $D - x$ is $1$-outconnected from $s$.*

*Moreover, if $D$ contains two arc-disjoint spanning arborescences $T_1, T_2$ rooted at $s$, then condition (1) holds automatically. Consequently, `2-Vertex-Outconnected Orientation` belongs to $\mathsf{NP}$.*

*Proof.*
**($\Rightarrow$):** Any two internally vertex-disjoint directed $s \to v$ paths are arc-disjoint, giving (1), and for any $x \in V \setminus \{s, v\}$ at least one of the two paths avoids $x$, giving (2).
**($\Leftarrow$):** Fix any $v \in V \setminus \{s\}$. Suppose for contradiction that $D$ has a mixed $(s, v)$-cut $(X, F)$ ($X \subseteq V \setminus \{s, v\}$, $F \subseteq A$) of size $|X| + |F| \le 1$ destroying all directed $s \to v$ paths. If $|X| = 1$ and $F = \emptyset$, say $X = \{x\}$, then $v$ is unreachable from $s$ in $D - x$, contradicting (2). If $X = \emptyset$ and $|F| \le 1$, then $D$ has fewer than $2$ arc-disjoint $s \to v$ paths, contradicting (1). By the mixed version of Menger's theorem, $D$ contains $2$ internally vertex-disjoint $s \to v$ paths.

If $T_1, T_2$ are arc-disjoint spanning arborescences of $D$ rooted at $s$, their unique $s \to v$ paths are arc-disjoint for every $v \in V \setminus \{s\}$, immediately yielding (1). Finally, given any candidate orientation $D$ of $G$, condition (1) is verified in $O(n(n + m))$ time via two unit-capacity augmenting-path BFS iterations per $v \in V \setminus \{s\}$, and condition (2) is verified in $O(n(n + m))$ time via one BFS in $D - x$ per $x \in V \setminus \{s\}$. Hence the problem lies in $\mathsf{NP}$. $\square$

---

## 2. The 3-Vertex Simple Directed-Arc Diode

**Definition 1 (Simple Diode $\mathrm{Diode}(a \to u)$).**
Given two distinct non-root vertices $a, u \in V \setminus \{s\}$, attaching a **simple diode** $\mathrm{Diode}(a \to u)$ means introducing three fresh vertices $\Delta = \{d, p, q\}$ and seven simple undirected edges:
$$\{a, d\},\quad \{d, u\},\quad \{d, q\},\quad \{q, p\},\quad \{p, d\},\quad \{u, p\},\quad \{u, q\}$$
(i.e., a $K_4$ on $\{d, p, q, u\}$ together with the single entry edge $\{a, d\}$), with no other edges incident to $\Delta$.

Its **standard orientation** $\overrightarrow{\mathrm{Diode}}(a \to u)$ directs these seven edges as:
$$(a, d),\quad (d, u),\quad (d, q),\quad (q, p),\quad (p, d),\quad (u, p),\quad (u, q).$$

**Lemma 1 (Forcing and Extension Properties of $\mathrm{Diode}(a \to u)$).**
*Let $G$ be any undirected graph with root $s$ containing $\mathrm{Diode}(a \to u)$ on fresh vertices $\Delta = \{d, p, q\}$ (with $a, u \in V(G) \setminus (\Delta \cup \{s\})$ distinct).*
1. *(Forced entry direction.)* *In every orientation $D$ of $G$ that is $2$-vertex-outconnected from $s$, the entry edge $\{a, d\}$ must be oriented $(a, d)$. In particular, $\mathrm{Diode}(a \to u)$ contributes $0$ incoming arcs to $a$.*
2. *(Standard orientation reachability.)* *In any orientation $D$ of $G$ that uses $\overrightarrow{\mathrm{Diode}}(a \to u)$:*
   - *For every vertex $x \in V(G) \setminus (\Delta \cup \{s\})$: if at least one of $a$ or $u$ is reachable from $s$ in $D - x$ (without using $\Delta$), then all three vertices $\{d, p, q\}$ are reachable from $s$ in $D - x$ (via $a \to d \to q \to p$ if $a$ is reachable, or via $u \to p \to d \to q$ if $u$ is reachable); moreover, if $a$ is reachable in $D - x$, then $u$ is also reachable via $a \to d \to u$.*
   - *Deleting any $x \in \Delta$: in $D - d$, $\{p, q\}$ is reached from $u$ via $(u, p)$ and $(u, q)$; in $D - p$, $\{d, q\}$ is reached from $a$ via $a \to d \to q$ (and $q$ from $u$ via $u \to q$); in $D - q$, $\{d, p\}$ is reached from $a$ and $u$ via $a \to d$ and $u \to p \to d$.*
3. *(Disjoint arborescence extension.)* *In $\overrightarrow{\mathrm{Diode}}(a \to u)$, the $7$ arcs partition into two edge-disjoint subsets:*
   $$F_{\mathrm{fwd}} := \{(a, d), (d, u), (d, q), (q, p)\}, \qquad F_{\mathrm{rev}} := \{(u, p), (p, d), (u, q)\}.$$
   - *If an arc-disjoint arborescence pair $(T_1, T_2)$ on the contracted digraph (where $\mathrm{Diode}(a \to u)$ is represented by the single arc $(a, u)$) uses $(a, u)$ in $T_1$ (and hence not in $T_2$), replacing $(a, u)$ in $T_1$ by $F_{\mathrm{fwd}}$ and adding $F_{\mathrm{rev}}$ to $T_2$ extends $(T_1, T_2)$ to arc-disjoint arborescences spanning $\Delta$ (symmetrically if $T_2$ uses $(a, u)$).*
   - *If neither $T_1$ nor $T_2$ uses $(a, u)$, adding $\{(a, d), (d, q), (q, p)\}$ to $T_1$ and $F_{\mathrm{rev}}$ to $T_2$ extends $(T_1, T_2)$ to arc-disjoint arborescences spanning $\Delta$.*

*Proof.*
**(1)** In $G - u$, the only edge with one endpoint in $\Delta = \{d, p, q\}$ and one endpoint in $V(G) \setminus (\Delta \cup \{u\})$ is $\{a, d\}$. Since $s \notin \Delta \cup \{u\}$ and $D - u$ is $1$-outconnected from $s$, at least one arc must enter $\Delta$ in $D - u$; hence $\{a, d\}$ must be oriented $(a, d)$.
**(2)** Direct inspection of the seven arcs of $\overrightarrow{\mathrm{Diode}}(a \to u)$: every directed path listed in the statement uses only arcs in $\overrightarrow{\mathrm{Diode}}(a \to u)$ and avoids the deleted vertex $x$.
**(3)** $F_{\mathrm{fwd}}$ and $F_{\mathrm{rev}}$ are disjoint ($|F_{\mathrm{fwd}}| = 4$, $|F_{\mathrm{rev}}| = 3$). In $F_{\mathrm{fwd}}$, $d, q, p, u$ each have in-degree $1$ and are reachable from $a$ via $a \to d \to u$ and $a \to d \to q \to p$; since $T_1$ used $(a, u)$, $a$ is not a descendant of $u$ in $T_1$, so replacing $(a, u)$ by $F_{\mathrm{fwd}}$ preserves acyclicity and spanning reachability from $s$. In $F_{\mathrm{rev}}$, $p, d, q$ each have in-degree $1$ and are reachable from $u$ via $u \to p \to d$ and $u \to q$, preserving the spanning arborescence $T_2$. The case where neither tree uses $(a, u)$ is identical using $\{(a, d), (d, q), (q, p)\}$ from $a$ and $F_{\mathrm{rev}}$ from $u$. $\square$

---

## 3. Polynomial-Time Reduction from `3-SAT`

Let $\Phi_0$ be an arbitrary instance of `3-SAT`. First perform standard $O(|\Phi_0|)$-time Boolean simplification:
1. Delete any tautological clause containing both $x$ and $\neg x$, and remove duplicate literals inside any clause.
2. Repeatedly apply unit propagation (if a clause has size $1$, assign its unique literal `TRUE` and simplify) and pure-literal elimination (if a variable occurs with only one polarity, assign that polarity `TRUE` and delete all clauses containing it).

If an empty clause is produced, $\Phi_0$ is unsatisfiable and we output the trivial NO-instance $K_2$ with root $s$. If all clauses are satisfied, $\Phi_0$ is satisfiable and we output the trivial YES-instance $K_4$ with root $s$ (oriented $s \to r_1, s \to r_2, s \to r_3, r_1 \to r_2 \to r_3 \to r_1$). Otherwise we obtain an equisatisfiable CNF formula $\Phi = (X, \mathcal{C})$ in which:
- every clause $C \in \mathcal{C}$ has size $|C| \in \{2, 3\}$ with distinct variables;
- every variable $x \in X$ occurs at least once positively and at least once negatively, so its total number of occurrences satisfies $\mu(x) \ge 2$ (and $|\mathcal{C}| \ge 2$).

From $\Phi = (X, \mathcal{C})$, construct the simple undirected graph $G(\Phi) = (V, E)$ with root $s$ as follows:

1. **Super-source $S_0$:** Create four vertices $S_0 = \{s, r_1, r_2, r_3\}$ forming a $K_4$ ($6$ edges).
2. **Clause gadgets:** For each clause $C \in \mathcal{C}$, create two vertices $x_C, c_C$ and three edges $\{s, x_C\}$, $\{r_1, x_C\}$, and $\{x_C, c_C\}$.
3. **Variable cycles and literal taps:** For each variable $x \in X$, let its $\mu(x) \ge 2$ literal occurrences in clauses of $\mathcal{C}$ be ordered arbitrarily as $1, 2, \dots, \mu(x)$, where occurrence $j$ lies in clause $C(x, j) \in \mathcal{C}$ with polarity $\mathrm{sgn}(x, j) \in \{+, -\}$.
   - For each occurrence $j \in \{1, \dots, \mu(x)\}$, create three vertices $y_{x,j}, t_{x,j}, u_{x,j}$, three simple edges $\{s, t_{x,j}\}$, $\{y_{x,j}, u_{x,j}\}$, and $\{u_{x,j}, c_{C(x,j)}\}$, and attach **two** simple diodes:
     $$\mathrm{Diode}(t_{x,j} \to u_{x,j}) \text{ on } \Delta_{x,j}^{(1)} = \{d_{x,j}^{(1)}, p_{x,j}^{(1)}, q_{x,j}^{(1)}\}, \qquad \mathrm{Diode}(y_{x,j} \to u_{x,j}) \text{ on } \Delta_{x,j}^{(2)} = \{d_{x,j}^{(2)}, p_{x,j}^{(2)}, q_{x,j}^{(2)}\}.$$
   - Form a simple undirected cycle $B^x$ of length $2\mu(x) \ge 4$ visiting all $2\mu(x)$ vertices $\{y_{x,j}, t_{x,j} : 1 \le j \le \mu(x)\}$ in cyclic order, where the pair for occurrence $j$ appears consecutively along $B^x$ in the order:
     - $(y_{x,j},\; t_{x,j})$ if $\mathrm{sgn}(x, j) = +$ (positive occurrence),
     - $(t_{x,j},\; y_{x,j})$ if $\mathrm{sgn}(x, j) = -$ (negative occurrence).

Let $L = \sum_{x \in X} \mu(x) = \sum_{C \in \mathcal{C}} |C|$ be the total number of literal occurrences. Then $|V(G(\Phi))| = 4 + 2|\mathcal{C}| + 9L$ and $|E(G(\Phi))| = 6 + 3|\mathcal{C}| + 19L$, clearly constructible in linear time $O(|\Phi|)$.

**Observation 1 (Simplicity, Minimum Degree $\ge 3$, and $2$-Vertex-Connectivity).**
*The graph $G(\Phi)$ is simple (no loops, no parallel edges), has $\delta(G(\Phi)) \ge 3$, and is $2$-vertex-connected.*

*Proof.*
Every fresh gadget vertex set ($S_0$, $\{x_C, c_C\}$, $\{y_{x,j}, t_{x,j}, u_{x,j}\}$, $\Delta_{x,j}^{(1)}$, $\Delta_{x,j}^{(2)}$) is pairwise disjoint, $B^x$ has length $2\mu(x) \ge 4$ (so no chord/parallel edge arises in $B^x$), and each occurrence $j$ has its own vertex $u_{x,j}$ connecting to $c_{C(x,j)}$; hence $G(\Phi)$ is simple. Vertex degrees are: $\deg(s) = 3 + |\mathcal{C}| + L \ge 5$, $\deg(r_1) = 3 + |\mathcal{C}| \ge 5$, $\deg(r_2) = \deg(r_3) = 3$, $\deg(x_C) = 3$, $\deg(c_C) = 1 + |C| \ge 3$, $\deg(t_{x,j}) = \deg(y_{x,j}) = 4$, $\deg(u_{x,j}) = 8$, $\deg(d) = 4$, and $\deg(p) = \deg(q) = 3$; thus $\delta(G(\Phi)) \ge 3$. For $2$-vertex-connectivity: $G(\Phi) - s$ is connected (via $r_1$–$r_2$–$r_3$, $r_1$–$x_C$–$c_C$–$u_{x,j}$–$y_{x,j}$–$t_{x,j}$ and diodes attached to $u_{x,j}$), and for any $v \neq s$ every vertex of $G(\Phi) - v$ retains an undirected path to $s$ (deleting $x_C$ leaves $c_C$ connected via $\{u_{x,j}, c_C\}$; deleting $t_{x,j}$ leaves $\{y_{x,j}, u_{x,j}\} \cup \Delta^{(1)} \cup \Delta^{(2)}$ connected via $\{u_{x,j}, c_C\}$; deleting $u_{x,j}$ leaves $\Delta^{(1)}, \Delta^{(2)}$ connected via $t_{x,j}, y_{x,j}$; deleting any other vertex leaves $s$-paths intact). $\square$

---

## 4. Soundness

**Lemma 2 (Soundness).**
*If $G(\Phi)$ admits an orientation $D$ that is $2$-vertex-outconnected from $s$, then $\Phi$ is satisfiable.*

*Proof.*
Let $D$ be a $2$-vertex-outconnected orientation of $G(\Phi)$ from $s$. By Proposition 1, every $v \in V \setminus \{s\}$ satisfies $d_D^-(v) \ge 2$, and $D - x$ is $1$-outconnected from $s$ for every $x \in V \setminus \{s\}$.

**Step 1 (Diode forcing):** By Lemma 1(1), for every $x \in X$ and $j \in \{1, \dots, \mu(x)\}$, the diode entry edges are forced to be oriented $(t_{x,j}, d_{x,j}^{(1)})$ and $(y_{x,j}, d_{x,j}^{(2)})$. Hence these edges contribute $0$ to $\sum_{v \in V(B^x)} d_D^-(v)$.

**Step 2 (Exact cycle lock on $B^x$):** Fix any $x \in X$. Because $s \notin V(B^x)$, every vertex $v \in V(B^x)$ has $d_D^-(v) \ge 2$, so
$$\sum_{v \in V(B^x)} d_D^-(v) \;\ge\; 2 |V(B^x)| \;=\; 4\mu(x).$$
Conversely, every edge of $G(\Phi)$ incident to a vertex of $V(B^x)$ belongs to one of four disjoint classes:
- the $2\mu(x)$ edges of the cycle $B^x$, each contributing exactly $1$ to $\sum_{v \in V(B^x)} d_D^-(v)$;
- the $\mu(x)$ edges $\{s, t_{x,j}\}$, each contributing at most $1$;
- the $\mu(x)$ edges $\{u_{x,j}, y_{x,j}\}$, each contributing at most $1$;
- the $2\mu(x)$ diode entry edges $\{t_{x,j}, d_{x,j}^{(1)}\}$ and $\{y_{x,j}, d_{x,j}^{(2)}\}$, each contributing $0$ by Step 1.

Therefore $\sum_{v \in V(B^x)} d_D^-(v) \le 2\mu(x) + \mu(x) + \mu(x) + 0 = 4\mu(x)$, so equality holds throughout. Consequently, for every $j \in \{1, \dots, \mu(x)\}$, $(s, t_{x,j}) \in A(D)$, $(u_{x,j}, y_{x,j}) \in A(D)$, and every vertex of $V(B^x)$ has in-degree exactly $1$ in $D[V(B^x)]$. Thus $D[V(B^x)]$ is a directed cycle—either the clockwise directed cycle $\overrightarrow{B^x}$ (following the cyclic order of Section 3) or the counterclockwise directed cycle $\overleftarrow{B^x}$. Define a truth assignment $\alpha : X \to \{\mathrm{TRUE}, \mathrm{FALSE}\}$ by setting $\alpha(x) := \mathrm{TRUE}$ if $D[V(B^x)] = \overrightarrow{B^x}$ and $\alpha(x) := \mathrm{FALSE}$ if $D[V(B^x)] = \overleftarrow{B^x}$.

**Step 3 (Literal coupling via $D - t_{x,j}$):** Fix any occurrence $j$ of $x$ in clause $C = C(x, j)$, and define the $8$-vertex set
$$W_{x,j} \;:=\; \{y_{x,j}, u_{x,j}\} \cup \Delta_{x,j}^{(1)} \cup \Delta_{x,j}^{(2)} \;\subseteq\; V \setminus \{s, t_{x,j}\}.$$
Let $w_{x,j}$ be the unique neighbor of $y_{x,j}$ on the cycle $B^x$ other than $t_{x,j}$. Inspecting all neighbors of vertices in $W_{x,j}$, the **only** edges of $G(\Phi) - t_{x,j}$ with one endpoint in $W_{x,j}$ and one endpoint outside $W_{x,j}$ are $\{w_{x,j}, y_{x,j}\}$ and $\{u_{x,j}, c_C\}$. Because $D - t_{x,j}$ is $1$-outconnected from $s \notin W_{x,j} \cup \{t_{x,j}\}$, at least one of these two edges must be oriented into $W_{x,j}$ in $D$.
- If $\mathrm{sgn}(x, j) = +$, the cycle order is $\dots - w_{x,j} - y_{x,j} - t_{x,j} - \dots$. If $\alpha(x) = \mathrm{FALSE}$, then $D[V(B^x)] = \overleftarrow{B^x}$ contains the arc $(y_{x,j}, w_{x,j})$ leaving $W_{x,j}$, forcing $(c_C, u_{x,j}) \in A(D)$.
- If $\mathrm{sgn}(x, j) = -$, the cycle order is $\dots - t_{x,j} - y_{x,j} - w_{x,j} - \dots$. If $\alpha(x) = \mathrm{TRUE}$, then $D[V(B^x)] = \overrightarrow{B^x}$ contains the arc $(y_{x,j}, w_{x,j})$ leaving $W_{x,j}$, forcing $(c_C, u_{x,j}) \in A(D)$.

Contrapositively, whenever $(u_{x,j}, c_C) \in A(D)$, the literal of occurrence $(x, j)$ evaluates to `TRUE` under $\alpha$.

**Step 4 (Clause satisfaction via $D - x_C$):** Fix any clause $C \in \mathcal{C}$. In $G(\Phi) - x_C$, the only edges incident to $c_C$ are the literal edges $\{u_{x,j}, c_C\}$ for occurrences $(x, j)$ in $C$. Since $D - x_C$ is $1$-outconnected from $s \notin \{x_C, c_C\}$, at least one literal edge must be oriented $(u_{x,j}, c_C) \in A(D)$. By Step 3, this literal is `TRUE` under $\alpha$. Hence $\alpha$ satisfies $\Phi$. $\square$

---

## 5. Completeness

**Lemma 3 (Completeness).**
*If $\Phi$ is satisfiable, then $G(\Phi)$ admits an orientation $D(\alpha)$ that is $2$-vertex-outconnected from $s$.*

*Proof.*
Let $\alpha : X \to \{\mathrm{TRUE}, \mathrm{FALSE}\}$ be a satisfying assignment for $\Phi$. Define the orientation $D = D(\alpha)$ of $G(\Phi)$ as follows:
1. On $S_0 = \{s, r_1, r_2, r_3\}$: orient $(s, r_1), (s, r_2), (s, r_3), (r_1, r_2), (r_2, r_3), (r_3, r_1)$.
2. For each clause $C \in \mathcal{C}$: orient $(s, x_C), (r_1, x_C), (x_C, c_C)$.
3. For each variable $x \in X$: orient the cycle $B^x$ as $\overrightarrow{B^x}$ if $\alpha(x) = \mathrm{TRUE}$ and as $\overleftarrow{B^x}$ if $\alpha(x) = \mathrm{FALSE}$. For each occurrence $j \in \{1, \dots, \mu(x)\}$ in clause $C = C(x, j)$:
   - orient $(s, t_{x,j})$ and $(u_{x,j}, y_{x,j})$;
   - orient $\{u_{x,j}, c_C\}$ as $(u_{x,j}, c_C)$ if occurrence $(x, j)$ evaluates to `TRUE` under $\alpha$, and as $(c_C, u_{x,j})$ if it evaluates to `FALSE`;
   - orient both diodes $\mathrm{Diode}(t_{x,j} \to u_{x,j})$ and $\mathrm{Diode}(y_{x,j} \to u_{x,j})$ using the standard orientation $\overrightarrow{\mathrm{Diode}}$ of Definition 1.

Notice that for every occurrence $(x, j)$:
- if $(x, j)$ is `TRUE` under $\alpha$, the directed cycle $D[V(B^x)]$ enters $y_{x,j}$ from its non-$t_{x,j}$ cycle neighbor $w_{x,j}$ and leaves via $(y_{x,j}, t_{x,j})$ (so $w_{x,j} \to y_{x,j} \to t_{x,j}$);
- if $(x, j)$ is `FALSE` under $\alpha$, $D[V(B^x)]$ enters $y_{x,j}$ from $t_{x,j}$ and leaves via $(y_{x,j}, w_{x,j})$ (so $t_{x,j} \to y_{x,j} \to w_{x,j}$).

By Proposition 1, it suffices to verify **(A)** $D - v$ is $1$-outconnected from $s$ for every $v \in V \setminus \{s\}$, and **(B)** $D$ contains two arc-disjoint spanning arborescences $T_1, T_2$ rooted at $s$.

### Verification of (A): $D - v$ is $1$-outconnected from $s$ for all $v \in V \setminus \{s\}$

Let $V_{\mathrm{base}} := V \setminus \bigcup_{x,j} (\Delta_{x,j}^{(1)} \cup \Delta_{x,j}^{(2)})$. By Lemma 1(2), whenever a vertex $v \in V_{\mathrm{base}} \setminus \{s\}$ is deleted, it suffices to show every vertex in $V_{\mathrm{base}} \setminus \{s, v\}$ is reachable from $s$ in $D - v$ (treating each diode $\overrightarrow{\mathrm{Diode}}(a \to u)$ as supplying the path $a \to d \to u$), and every diode interior $\Delta(a \to u)$ is then automatically reached from whichever of $a, u$ is not $v$. First note that in $D$:
- Every $r_i \in \{r_1, r_2, r_3\}$ has $(s, r_i)$, every $x_C$ has $(s, x_C)$ and $(r_1, x_C)$, and every $t_{x,j}$ has $(s, t_{x,j})$.
- Thus deleting **any** single vertex $v \in V \setminus \{s\}$ immediately leaves every vertex of $\{r_1, r_2, r_3\} \cup \{x_C : C \in \mathcal{C}\} \cup \{t_{x,j}\}$ other than $v$ reachable directly from $s$ in one hop!
- Every $c_C$ is reached via $s \to x_C \to c_C$ whenever $v \neq x_C$; and if $v = x_C$, since $\alpha$ satisfies $C$, some literal $(x, j)$ of $C$ is `TRUE` ($t_{x,j} \neq x_C$), giving the path $s \to t_{x,j} \to d_{x,j}^{(1)} \to u_{x,j} \to c_C$ in $D - x_C$. Thus every $c_C \neq v$ is reached in $D - v$ for all $v \in V \setminus \{s\}$!

It remains only to check reachability of every $y_{x,j}, u_{x,j} \neq v$ (and diode interiors when $v \in \Delta$):
- **Case 1: $v \notin \{t_{x,j}, y_{x,j}, u_{x,j}\} \cup \Delta_{x,j}^{(1)} \cup \Delta_{x,j}^{(2)}$.** Then $s \to t_{x,j} \to d_{x,j}^{(1)} \to u_{x,j} \to y_{x,j}$ reaches both $u_{x,j}$ and $y_{x,j}$ in $D - v$.
- **Case 2: $v = t_{x,j}$.**
  - If $(x, j)$ is `FALSE`: $c_C$ is already reached in $D - t_{x,j}$, so $c_C \to u_{x,j} \to y_{x,j}$ reaches both $u_{x,j}$ and $y_{x,j}$.
  - If $(x, j)$ is `TRUE`: $D[V(B^x)]$ contains $(w_{x,j}, y_{x,j})$ where $w_{x,j} \neq t_{x,j}$. Either $w_{x,j} = t_{x,j'}$ ($j' \neq j$, reached directly via $s \to t_{x,j'}$), or $w_{x,j} = y_{x,j'}$ ($j' \neq j$), in which case $(t_{x,j'}, y_{x,j'}) \in A(D)$ (since $D[V(B^x)]$ enters $y_{x,j'}$ from $t_{x,j'}$ and leaves via $(y_{x,j'}, y_{x,j})$), so $s \to t_{x,j'} \to y_{x,j'}$ reaches $w_{x,j}$ in $D - t_{x,j}$. Hence $s \leadsto w_{x,j} \to y_{x,j} \to d_{x,j}^{(2)} \to u_{x,j}$ reaches both $y_{x,j}$ and $u_{x,j}$.
- **Case 3: $v = y_{x,j}$.** Then $s \to t_{x,j} \to d_{x,j}^{(1)} \to u_{x,j}$ reaches $u_{x,j}$. (Any adjacent $y_{x,j'}$ with $(y_{x,j}, y_{x,j'}) \in A(D)$ has $j' \neq j$, so Case 1 already reaches $u_{x,j'}$ and $y_{x,j'}$ via $s \to t_{x,j'} \to d_{x,j'}^{(1)} \to u_{x,j'} \to y_{x,j'}$!)
- **Case 4: $v = u_{x,j}$.** If $(x, j)$ is `FALSE`, $s \to t_{x,j} \to y_{x,j}$ reaches $y_{x,j}$. If $(x, j)$ is `TRUE`, as in Case 2 the predecessor $w_{x,j}$ of $y_{x,j}$ on $D[V(B^x)]$ is reached via $s \to t_{x,j'}$ or $s \to t_{x,j'} \to y_{x,j'}$ ($j' \neq j$, avoiding $u_{x,j}$), so $w_{x,j} \to y_{x,j}$ reaches $y_{x,j}$.
- **Case 5: $v \in \Delta_{x,j}^{(1)} \cup \Delta_{x,j}^{(2)}$.** If $v \in \Delta_{x,j}^{(2)}$, then $s \to t_{x,j} \to d_{x,j}^{(1)} \to u_{x,j} \to y_{x,j}$ reaches both $u_{x,j}$ and $y_{x,j}$, and Lemma 1(2) reaches $\Delta_{x,j}^{(2)} \setminus \{v\}$. If $v \in \Delta_{x,j}^{(1)}$, then $y_{x,j}$ is reached in $D - \Delta_{x,j}^{(1)}$ identically to Case 4 (via $s \to t_{x,j} \to y_{x,j}$ if `FALSE`, or $s \leadsto w_{x,j} \to y_{x,j}$ if `TRUE`), whence $y_{x,j} \to d_{x,j}^{(2)} \to u_{x,j}$ reaches $u_{x,j}$, and Lemma 1(2) reaches $\Delta_{x,j}^{(1)} \setminus \{v\}$.

Thus $D - v$ is $1$-outconnected from $s$ for every $v \in V \setminus \{s\}$.

### Verification of (B): Explicit Arc-Disjoint Spanning Arborescences $(T_1, T_2)$

First construct two arc-disjoint spanning arborescences $(T_1^{\mathrm{base}}, T_2^{\mathrm{base}})$ rooted at $s$ on the contracted digraph $M(\alpha)$ (obtained from $D(\alpha)$ by replacing each $\overrightarrow{\mathrm{Diode}}(a \to u)$ by the single directed arc $(a, u)$):

1. **Super-source $S_0$:**
   - $T_1^{\mathrm{base}}$: $(s, r_1), (r_1, r_2), (r_2, r_3)$.
   - $T_2^{\mathrm{base}}$: $(s, r_2), (s, r_3), (r_3, r_1)$.
2. **Clauses:** For each $C \in \mathcal{C}$, pick one literal occurrence $(x_C^*, j_C^*)$ of $C$ that evaluates to `TRUE` under $\alpha$ (so $(u_{x_C^*, j_C^*}, c_C) \in A(M(\alpha))$).
   - $T_1^{\mathrm{base}}$: $(s, x_C), (x_C, c_C)$.
   - $T_2^{\mathrm{base}}$: $(r_1, x_C), (u_{x_C^*, j_C^*}, c_C)$.
3. **Variables:** For each $x \in X$, because $x$ occurs both positively and negatively in $\Phi$, $x$ has at least one `FALSE` occurrence $j_F \in \{1, \dots, \mu(x)\}$ and at least one `TRUE` occurrence $j_T \in \{1, \dots, \mu(x)\}$ ($j_F \neq j_T$). Let $w_T$ be the predecessor of $y_{x, j_T}$ on the directed cycle $D[V(B^x)]$ (note $w_T \neq y_{x, j_T}, t_{x, j_T}$ and $(y_{x, j_T}, t_{x, j_T}) \in A(D[V(B^x)])$ because $j_T$ is `TRUE`).
   - **$T_1^{\mathrm{base}}$ on variable $x$:**
     - for $j = j_F$: $(s, t_{x, j_F})$, $(c_{C(x, j_F)}, u_{x, j_F})$, $(u_{x, j_F}, y_{x, j_F})$;
     - for $j \notin \{j_F, j_T\}$: $(s, t_{x, j})$, $(t_{x, j}, u_{x, j})$, $(u_{x, j}, y_{x, j})$;
     - for $j = j_T$: $(w_T, y_{x, j_T})$, $(y_{x, j_T}, t_{x, j_T})$, $(y_{x, j_T}, u_{x, j_T})$.
     (Every $c_C$ is already reached from $s$ in $T_1^{\mathrm{base}}$ via $s \to x_C \to c_C$; hence every $t_{x,j}, u_{x,j}, y_{x,j}$ for $j \neq j_T$ is reached without using any cycle arc of $B^x$, so $w_T$ is reached and then $w_T \to y_{x, j_T} \to \{t_{x, j_T}, u_{x, j_T}\}$ reaches the remaining three vertices of $x$!)
   - **$T_2^{\mathrm{base}}$ on variable $x$:**
     - $(s, t_{x, j_T})$, $(t_{x, j_T}, u_{x, j_T})$, $(u_{x, j_T}, y_{x, j_T})$;
     - the entire directed path along $D[V(B^x)]$ starting at $t_{x, j_T}$ and ending at $w_T$ (containing all $2\mu(x) - 2$ cycle arcs of $D[V(B^x)]$ except $(w_T, y_{x, j_T})$ and $(y_{x, j_T}, t_{x, j_T})$, reaching every vertex of $V(B^x) \setminus \{y_{x, j_T}\}$);
     - for $j = j_F$: $(t_{x, j_F}, u_{x, j_F})$;
     - for $j \notin \{j_F, j_T\}$: $(y_{x, j}, u_{x, j})$.
     (Every $u_{x,j}$ for all $x, j$ is reached in $T_2^{\mathrm{base}}$ without using any clause vertex $c_C$, so adding $(u_{x_C^*, j_C^*}, c_C)$ reaches every $c_C$ acyclically!)

Inspection confirms $T_1^{\mathrm{base}}$ and $T_2^{\mathrm{base}}$ are arc-disjoint spanning arborescences of $M(\alpha)$ rooted at $s$. Lifting $(T_1^{\mathrm{base}}, T_2^{\mathrm{base}})$ across every diode $\mathrm{Diode}(a \to u)$ via Lemma 1(3) produces two arc-disjoint spanning arborescences $(T_1, T_2)$ of $D(\alpha)$ rooted at $s$. By Proposition 1, $D(\alpha)$ is $2$-vertex-outconnected from $s$. $\square$

---

## 6. Proof of Theorem 1 and Corollary 1

*Proof of Theorem 1.*
Membership in $\mathsf{NP}$ follows from Proposition 1. The reduction $\Phi_0 \mapsto (G(\Phi), s)$ runs in linear time $O(|\Phi_0|)$, outputs a simple undirected $2$-vertex-connected graph with $\delta(G(\Phi)) \ge 3$ (Observation 1), and preserves satisfiability by Lemmas 2 and 3. Since `3-SAT` is $\mathsf{NP}$-complete, `2-Vertex-Outconnected Orientation` on simple undirected graphs is $\mathsf{NP}$-complete. (Because every simple graph is an undirected multigraph and a mixed graph with $A = \emptyset$, $\mathsf{NP}$-completeness holds immediately for both undirected multigraphs as in `1112.2273` `orientation.tex` L79 and mixed graphs.) Finally, any $\Phi$ after Section 3 preprocessing has $|C| \ge 2$ for every $C \in \mathcal{C}$, so the half-integral proof of Corollary 1 below applies to $G(\Phi)$ as well—showing $G(\Phi)$ always admits a half-integral fractional $2$-vertex-outconnected orientation (and hence also a $2$-edge-outconnected orientation, since the $2$-edge-outconnected orientation polytope is integral by Nash-Williams/Tutte/Frank!). $\square$

*Proof of Corollary 1.*
Take the $4$-clause unsatisfiable $2$-SAT formula $\Phi_{\mathrm{unsat}} = (x_0 \vee x_1) \wedge (x_0 \vee \neg x_1) \wedge (\neg x_0 \vee x_1) \wedge (\neg x_0 \vee \neg x_1)$ ($|X| = 2, |\mathcal{C}| = 4, L = 8$). The graph $G(\Phi_{\mathrm{unsat}})$ is simple, $2$-vertex-connected, has $\delta \ge 3$, $|V| = 4 + 8 + 72 = 84$, $|E| = 6 + 12 + 152 = 170$, and admits **no** integral $2$-vertex-outconnected orientation from $s$ by Lemma 2.

Define the half-integral fractional orientation $x \in \{0, \frac{1}{2}, 1\}^E$ by setting $x_e = \frac{1}{2}$ in both directions on every cycle edge of $B^x$ and every literal edge $\{u_{x,j}, c_C\}$, and orienting all remaining edges integrally ($1$ forward, $0$ backward) exactly as in Section 5 (`s -> r_i`, `r_1 -> r_2 -> r_3 -> r_1`, `s -> x_C`, `r_1 -> x_C`, `x_C -> c_C`, `s -> t_{x,j}`, `u_{x,j} -> y_{x,j}`, and $\overrightarrow{\mathrm{Diode}}$ on every diode). Then:
- Every cut $X \subseteq V \setminus \{s\}$ receives fractional capacity $\ge 2$ (equivalently, integer max-flow $\ge 4$ in the doubled-capacity digraph $D(2x)$: every $t_{x,j}$ receives $1$ from $s$ plus $\frac{1}{2}+\frac{1}{2}$ from $B^x$; every $y_{x,j}$ receives $1$ from $u_{x,j}$ plus $\frac{1}{2}+\frac{1}{2}$ from $B^x$; every $c_C$ receives $1$ from $x_C$ plus $\frac{|C|}{2} \ge 1$ from its literals; every diode preserves flow).
- For every $w \in V \setminus \{s\}$ and $v \in V \setminus \{s, w\}$, $D(x) - w$ admits a fractional $s \to v$ flow of value $\ge 1$ (integer max-flow $\ge 2$ in $D(2x) - w$: in $D(x) - x_C$, $c_C$ receives $\frac{1}{2} + \frac{1}{2} = 1$ from its $\ge 2$ literal edges; in $D(x) - t_{x,j}$, $W_{x,j}$ receives $\frac{1}{2}$ along $\{w_{x,j}, y_{x,j}\}$ and $\frac{1}{2}$ along $\{u_{x,j}, c_C\}$, totaling $1$).

Verified exhaustively in pure integer arithmetic (`max_flow_int` on $D(2x)$ for all $83$ targets and all $83 \times 82 = 6{,}806$ pairs $(w, v)$) in `verify.py`. $\square$

---

## 7. Verification and Scope Disclosures

- **Mechanical Verification (`verify.py`):** Executed via `.venv/bin/python -B -W error -u targets/ckn-1112.2273-2outconn-orient/verify.py` (AST-verified zero floating-point constants, zero `float`, zero `/` operators):
  1. **Lemma 1 (Simple Diode):** Exhaustive verification over all $2^7 = 128$ orientations of $\mathrm{Diode}(a \to u)$ confirms $8$ valid orientations and $0$ with backward arc $(d, a)$.
  2. **Lemma 3 (Completeness):** Across $25$ diverse satisfiable `3-SAT` / `2-SAT` formulas (up to $n > 200$ vertices), literally constructs BOTH the explicit orientation $D(\alpha)$ and the explicit arc-disjoint spanning arborescences $(T_1, T_2)$, and independently verifies simplicity, $\delta \ge 3$, $2$-vertex-connectivity, arborescence validity, $2$ arc-disjoint $s \to v$ paths for all $v \neq s$, and $D - x$ reachability for all $x \neq s$.
  3. **Lemma 2 (Soundness, exact CP-SAT):** Exact CP-SAT arborescence encoding (zero unproved shortcuts) confirms `INFEASIBLE` on simple `UNSAT1` ($n = 26, m = 50$), `FEASIBLE` on simple `SAT0` ($n = 44, m = 88$), and `INFEASIBLE` on simple `UNSAT2` ($n = 84, m = 170$).
  4. **Corollary 1 (Half-Integral LP Gap):** Exact pure-integer max-flow verification on doubled capacities $2x \in \{0, 1, 2\}$ on `UNSAT2` ($n = 84, m = 170$) confirms flow $\ge 4$ for all $83$ vertices and flow $\ge 2$ in $D(2x) - w$ for all $6{,}806$ pairs $(w, v)$, while integral orientation is `INFEASIBLE`.
- **What Is Not Established:**
  - Does **not** resolve the other open questions in `1112.2273` Section 4: whether `P-Orientation` on mixed graphs parameterized by $|P|$ is $\mathsf{FPT}$ or $\mathsf{W}[1]$-hard (`orientation.tex` L748–750), approximation ratios for min-cost $2$-vertex-outconnected or element-connected orientation (`L755–757`), or true approximation for $k$-edge-connected orientation (`L761–766`).
  - Does **not** settle `2-Vertex-Outconnected Orientation` on restricted graph classes (e.g., planar graphs, Eulerian graphs, or $3$-vertex-connected graphs; note $G(\Phi)$ has vertex-connectivity $\kappa(G(\Phi)) = 2$).
  - Does **not** establish hardness for fixed $k \ge 3$ directly (though $k$-outconnected orientation for general $k$ is naturally expected to be $\mathsf{NP}$-complete via higher-connectivity diodes).
