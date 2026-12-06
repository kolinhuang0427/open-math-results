# Inexpressibility of Reachability on Undirected Trees in Plain $\mathrm{LREC}$

## 1. Primary-Source Statement, Scope, and Main Results

**Primary Source:** Martin Grohe, Berit Grußien, André Hernich, and Bastian Laubner, *"L-Recursion and a new Logic for Logarithmic Space"*, `arXiv:1212.6567v2` (28 Dec 2012; *Logical Methods in Computer Science* 9(1:15), 2013), Section 8 (*Conclusion*, `main.tex` lines 4854–4860):

> "The expressive power of $\mathrm{LREC}_=$ is not yet well-understood. For example, it is an open question whether directed graph reachability is expressible in $\mathrm{LREC}_=$, and even whether $\mathrm{LREC}_=$ has the same expressive power as $\mathrm{FP}+\mathrm{C}$. (Of course assumptions from complexity theory indicate that the answer to both questions is negative.) It is also an open question whether reachability on undirected trees is expressible in plain $\mathrm{LREC}$."

### Scope and Open-Problem Attribution

1. **Excluded (already settled in 2022):** Whether $\mathrm{LREC}_= = \mathrm{FP}+\mathrm{C}$ was resolved in the negative by Anuj Dawar and Felipe Ferreira Santos (*"Separating LREC from LFP"*, `arXiv:2107.05296` / *LICS 2022*), who proved $\mathrm{LREC}_= \subsetneq \mathrm{LFP} \subseteq \mathrm{FP}+\mathrm{C}$ via the Path Systems Problem. That subquestion is excluded here.
2. **Still open (not claimed here):** Whether directed graph reachability ($\mathbf{NL}$-complete) is expressible in $\mathrm{LREC}_=$ remains open and is **not** claimed by this proof.
3. **Resolved unconditionally here (14 years open, 2012–2026):** We settle the plain-$\mathrm{LREC}$ open question in the **negative**, unconditionally and across **all** standard formulations of reachability on undirected trees—both on **undirected forests** (acyclic undirected graphs, matching the multi-component convention of Theorem 5.1 in `1212.6567v2`) and on **connected undirected trees** (cut-vertex reachability, ternary tree betweenness, root-orientation, and rooted ancestor).

### Main Theorems

**Theorem 1 (Undirected Forest Reachability is Not Expressible in Plain $\mathrm{LREC}$).**
*There is no plain $\mathrm{LREC}[\{E\}]$-formula $\phi(x, y)$ such that for every finite undirected forest (acyclic undirected graph) $F = (V, E)$ and all vertices $u, v \in V$,*
$$F \models \phi[u, v] \iff \text{there is a path from } u \text{ to } v \text{ in } F.$$

**Theorem 2 (Cut-Vertex Reachability, Betweenness, and Root-Orientation on Connected Undirected Trees are Not Expressible in Plain $\mathrm{LREC}$).**
*On the class of finite **connected** undirected trees $T = (V, E)$, there is no plain $\mathrm{LREC}[\{E\}]$-formula defining any of the following ternary relations:*
1. *(Cut-vertex reachability)* $\mathrm{Reach}_{T \setminus \{z\}}(x, y)$: $x, y \in V \setminus \{z\}$ lie in the same connected component of $T \setminus \{z\}$;
2. *(Ternary betweenness)* $\mathrm{Between}(x, z, y)$: vertex $z$ lies on the unique simple path between $x$ and $y$ in $T$;
3. *(Root-orientation)* $\mathrm{Parent}_z(x, y)$: $\{x, y\} \in E(T)$ and $x$ is the parent of $y$ when $T$ is rooted at $z$ (equivalently, $\mathrm{dist}_T(z, x) < \mathrm{dist}_T(z, y)$);
4. *(Rooted ancestor)* $\mathrm{Anc}_z(x, y)$: $x$ lies on the unique simple path from $z$ to $y$ in $T$.

*Remark 1 (Arbitrary numerical predicates).* All proofs below apply verbatim even if the underlying counting logic $\mathrm{FO}+\mathrm{C}$ is extended with arbitrary predicates on the number sort $N(A) = [0, |V(A)|]$, because every numerical predicate on a fixed finite structure is $0$-local.

*Proof overview.* Grohe et al. (`1212.6567v2`, Section 5) proved that plain $\mathrm{LREC}$ cannot define reachability on general undirected graphs by using dense layered graphs $G_n$ whose large clone layers force high in-degrees whenever any vertex is dropped. That construction has many $4$-cycles and cannot be realized in trees. To separate plain $\mathrm{LREC}$ from tree reachability, we introduce a $D$-level recursive tree hierarchy $T_{D, d}(m)$ obtained by applying an edge-subdivision-and-bush-attachment operator $\mathrm{SubBush}_{m, d}$ $D$ times to a bush-decorated spine of length $m = (d - 1)^r$, and from it build both the $m$-component forest $F_{D, d}(m) = m \cdot T_{D, d}(m)$ and the connected tree $T^*_{D, d}(m)$ formed by attaching an apex $z^*$ to one spine endpoint of each copy. Intuitively, an `lrec` nesting depth-$1$ formula can peel off the shallowest height-$r$ bushes (in budget $(d-1)^r = m$), allowing depth-$2$ `lrec` to traverse subdivided edges of length $m$ linearly, which in turn peels level-$1$ bushes, and so on—but each `lrec` nesting level increases the formula's locality radius on $F_{D,d}(m)$ and $T^*_{D,d}(m)$ by a factor of only $O(m \log m)$:
- At nesting depth $0$ ($\mathrm{FO}+\mathrm{C}$): constant locality radius $O_\phi(1)$.
- At nesting depth $j \in \{1, \dots, D\}$: locality radius $O_\phi(m^{j-1} \log m)$, proved inductively by combining a self-contained summation-locality lemma (Lemma 3), a $5$-line subtree-merge span-closure bound at $j = 1$ (Lemma 4), an exact branch-swap isomorphism and open-cell no-emptying theorem at $j \ge 2$ (Lemmas 5–6), and a constant macro-depth truncation over far drops and far adds (Lemma 7 and Proposition 1).
- At the top depth $D$: the final locality radius is $O_\phi(m^{D-1} \log m)$, which for sufficiently large $r$ is strictly smaller than the spine spacing $\lfloor m/3 \rfloor m^D$ and spine length $m^{D+1}$, yielding Theorems 1 and 2 immediately.

---

## 2. Exact Syntax, Semantics, and Locality Definitions

We follow Grohe, Grußien, Hernich, and Laubner (`arXiv:1212.6567v2`, Sections 2–3, `main.tex` lines 210–313 and 510–588) verbatim.

### 2.1 Plain $\mathrm{LREC}[\{E\}]$

An undirected graph $G = (V(G), E(G))$ is a finite non-empty $\{E\}$-structure where $E(G) \subseteq V(G)^2$ is symmetric and irreflexive. It is equipped with the number sort $N(G) := [0, |V(G)|]$. Variables are partitioned into *structure variables* (ranging over $V(G)$) and *number variables* (ranging over $N(G)$). For a mixed tuple of variables $\bar u = (u_1, \dots, u_t)$, $\mathrm{Dom}_G(\bar u) := \prod_{i=1}^t \mathrm{Dom}_G(u_i)$, where $\mathrm{Dom}_G(u_i) = V(G)$ for structure variables and $N(G)$ for number variables. For a tuple of numbers $\bar n = (n_1, \dots, n_k) \in N(G)^k$, its encoded integer is
$$\langle \bar n \rangle_G := \sum_{i=1}^k n_i \cdot (|V(G)| + 1)^{i-1} \in \bigl[0, (|V(G)| + 1)^k - 1\bigr].$$

Plain $\mathrm{LREC}[\{E\}]$ is obtained by closing atomic formulas ($E(x, y)$, $x = y$, $p = q$, $p \le q$) under:
1. Boolean connectives $\neg, \land, \lor$ (and derived $\to, \leftrightarrow$);
2. First-order quantifiers $\exists u\,\psi$, $\forall u\,\psi$ for any structure or number variable $u$;
3. Counting formulas $\# \bar u\,\psi = \bar p$, where $\bar u$ is any tuple of structure and/or number variables and $\bar p$ is a tuple of number variables, holding in $(G, \alpha)$ iff $|\{\bar a \in \mathrm{Dom}_G(\bar u) \mid (G, \alpha[\bar a / \bar u]) \models \psi\}| = \langle \alpha(\bar p) \rangle_G$;
4. The limited-recursion operator: if $\bar u, \bar v, \bar w$ are compatible tuples of variables, $\bar p, \bar r$ are non-empty tuples of number variables, and $\phi_E, \phi_C \in \mathrm{LREC}[\{E\}]$, then
$$\phi := [\mathrm{lrec}_{\bar u, \bar v, \bar p}\, \phi_E, \phi_C](\bar w, \bar r)$$
is an $\mathrm{LREC}[\{E\}]$-formula with free variables
$$\mathrm{free}(\phi) := \bigl(\mathrm{free}(\phi_E) \setminus (\tilde u \cup \tilde v)\bigr) \cup \bigl(\mathrm{free}(\phi_C) \setminus (\tilde u \cup \tilde p)\bigr) \cup \tilde w \cup \tilde r.$$

For a structure $G$ and assignment $\alpha$, let $\mathcal{G} = (V_{\mathcal{G}}, E_{\mathcal{G}})$ be the directed graph with vertex set $V_{\mathcal{G}} := \mathrm{Dom}_G(\bar u)$ and edge set $E_{\mathcal{G}} := \phi_E[G, \alpha; \bar u, \bar v]$, and for each $\bar a \in V_{\mathcal{G}}$ let $C(\bar a) := \{\langle \bar n \rangle_G \mid \bar n \in \phi_C[G, \alpha[\bar a / \bar u]; \bar p]\}$. Writing $\bar a E_{\mathcal{G}} := \{\bar b \in V_{\mathcal{G}} \mid \bar a \bar b \in E_{\mathcal{G}}\}$ and $E_{\mathcal{G}} \bar b := \{\bar a \in V_{\mathcal{G}} \mid \bar a \bar b \in E_{\mathcal{G}}\}$, the relation $X \subseteq V_{\mathcal{G}} \times \mathbb{N}$ is defined recursively on $\ell \in \mathbb{N}$ by (`main.tex` lines 562–579):
$$(\bar a, \ell) \in X \iff \ell > 0 \;\land\; \left|\left\{ \bar b \in \bar a E_{\mathcal{G}} \;\middle|\; \left(\bar b, \left\lfloor \frac{\ell - 1}{|E_{\mathcal{G}} \bar b|} \right\rfloor\right) \in X \right\}\right| \in C(\bar a).$$
Finally, $(G, \alpha) \models \phi \iff (\alpha(\bar w), \langle \alpha(\bar r) \rangle_G) \in X$. Note that whenever $\bar b \in \bar a E_{\mathcal{G}}$, we have $\bar a \in E_{\mathcal{G}} \bar b$, so $|E_{\mathcal{G}} \bar b| \ge 1$ and $\lfloor (\ell - 1) / |E_{\mathcal{G}} \bar b| \rfloor \le \ell - 1 < \ell$ strictly decreases at every recursive call.

The *$\mathrm{lrec}$-nesting depth* $\mathrm{ldepth}(\psi)$ of a formula $\psi \in \mathrm{LREC}[\{E\}]$ is defined structurally: $\mathrm{ldepth}(\psi) = 0$ for atomic $\psi$; Boolean connectives, quantifiers, and counting take the maximum over immediate subformulas; and
$$\mathrm{ldepth}\bigl([\mathrm{lrec}_{\bar u, \bar v, \bar p}\, \phi_E, \phi_C](\bar w, \bar r)\bigr) := 1 + \max\bigl(\mathrm{ldepth}(\phi_E), \mathrm{ldepth}(\phi_C)\bigr).$$

### 2.2 Local Neighborhoods and $R$-Locality

For an undirected graph $G$, a vertex set $S \subseteq V(G)$ (or tuple $\bar a \in V(G)^t$ with underlying set $\tilde a$), and an integer $R \ge 0$, define the closed $R$-ball
$$B_R^G(S) := \{v \in V(G) \mid \exists u \in S : \mathrm{dist}_G(u, v) \le R\}$$
(with $B_R^G(\emptyset) := \emptyset$), and let $N_R^G(S)$ be the subgraph of $G$ induced by $B_R^G(S)$. We write $(N_R^G(\bar a), \bar a) \cong (N_R^G(\bar b), \bar b)$ if there is a graph isomorphism $\Phi : N_R^G(\tilde a) \xrightarrow{\sim} N_R^G(\tilde b)$ such that $\Phi(a_i) = b_i$ for all $1 \le i \le |\bar a|$.

- **($R$-locality on a fixed graph $G$).** A function $f : V(G)^t \to Y$ (for any codomain $Y$, e.g., $\{\mathrm{False}, \mathrm{True}\}$ or $\mathbb{Z}$) is *$R$-local on $G$* if for all $\bar a, \bar b \in V(G)^t$,
$$(N_R^G(\bar a), \bar a) \cong (N_R^G(\bar b), \bar b) \implies f(\bar a) = f(\bar b).$$
A formula $\psi(\bar x, \bar p)$ (with free structure variables $\bar x$ and free number variables $\bar p$) is *$R$-local on $G$* if for every fixed number assignment $\bar n \in N(G)^{|\bar p|}$, the Boolean map $\bar a \mapsto \mathbf{1}[G \models \psi[\bar a, \bar n]]$ is $R$-local on $G$.
- **($R$-locality relative to a distinguished vertex $z^*$ on $G$).** Given a fixed vertex $z^* \in V(G)$, a function $f : V(G)^t \to Y$ is *$R$-local relative to $z^*$ on $G$* if the extended map $\bar a \mapsto f(\bar a)$ satisfies
$$(N_R^G(\bar a, z^*), \bar a, z^*) \cong (N_R^G(\bar b, z^*), \bar b, z^*) \implies f(\bar a) = f(\bar b).$$
Similarly, $\psi(\bar x, \bar p)$ is *$R$-local relative to $z^*$ on $G$* if for every fixed $\bar n \in N(G)^{|\bar p|}$, $\bar a \mapsto \mathbf{1}[G \models \psi[\bar a, \bar n]]$ is $R$-local relative to $z^*$.

For a tuple $\bar a \in \mathrm{Dom}_G(\bar u)$ of mixed variables, we write $\mathrm{verts}(\bar a) \subseteq V(G)$ for the set of structure vertices occurring in $\bar a$. For a subset $S \subseteq V(T)$ of a tree (or forest) $T$, $\mathrm{Span}_T(S)$ denotes the union over all connected components $C$ of $T$ of the minimal subtree of $C$ containing $S \cap C$ (equivalently, the union of all simple paths in $T$ between pairs of vertices in $S$).

---

## 3. The $\mathrm{SubBush}$ Tree Hierarchy

Fix integers $D \ge 0$, $d \ge 3$, and $r \ge 1$, and set
$$m := (d - 1)^r.$$

### 3.1 Construction of $B_{h, d}$, $T_{D, d}(m)$, $F_{D, d}(m)$, and $T^*_{D, d}(m)$

1. **Complete $(d-1)$-ary bush $B_{h, d}$ ($h \ge 0$).** $B_{0, d}$ is a single vertex (root and leaf). For $h \ge 1$, $B_{h, d}$ is the rooted complete $(d-1)$-ary tree of height $h$: its root has $d - 1$ children, every non-root internal vertex has degree $d$, and all leaves lie at distance $h$ from the root. Its vertex count is
$$|V(B_{h, d})| = \sum_{i=0}^{h} (d - 1)^i = \frac{(d - 1)^{h+1} - 1}{d - 2} < 2 (d - 1)^h \qquad (\forall d \ge 3,\; h \ge 0).$$
*Attaching* a fresh copy of $B_{h, d}$ to a vertex $v$ adds a disjoint copy of $B_{h, d}$ and a single edge between $v$ and the root of $B_{h, d}$; all leaves of the attached bush then lie at distance $h + 1$ from $v$, and every non-leaf vertex of the bush has degree $d$.

2. **Base tree $T_0 := T_{0, d}(m)$.** Take a *spine path* $v_0 - v_1 - \dots - v_m$ of length $m$ ($m + 1$ vertices). Attach $d - 2$ fresh copies of $B_{r, d}$ to each interior spine vertex $v_1, \dots, v_{m-1}$, and attach $d - 1$ fresh copies of $B_{r, d}$ to each endpoint $v_0$ and $v_m$. Every vertex of $T_0$ has degree $1$ or $d$, and every spine vertex has distance $r + 1$ to the leaves of its attached bushes.

3. **Recursive operator $\mathrm{SubBush}_{m, d}$.** Given a tree $T$ whose vertices all have degree $1$ or $d$, form $T' = \mathrm{SubBush}_{m, d}(T)$ together with the canonical embedding $\iota_T : V(T) \hookrightarrow V(T')$:
   - Copy all vertices of $T$ via $\iota_T$.
   - Replace every edge $\{u, v\} \in E(T)$ by a path of $m$ edges ($m - 1$ new *subdivision vertices* between $\iota_T(u)$ and $\iota_T(v)$), and attach $d - 2$ fresh copies of $B_{r, d}$ to each new subdivision vertex.
   - To every old leaf $u \in V(T)$ ($\deg_T(u) = 1$), attach $d - 1$ fresh copies of $B_{r-1, d}$ at $\iota_T(u)$ (raising its degree to $d$ and placing its new leaves at distance $r$ from $\iota_T(u)$).

   Every vertex of $T'$ again has degree $1$ or $d$. Inductively define $T_{t+1} := \mathrm{SubBush}_{m, d}(T_t)$ for $t = 0, \dots, D - 1$, and write $T_{D, d}(m) := T_D$. For each $0 \le t \le D$, let $\iota_{t \to D} : V(T_t) \hookrightarrow V(T_D)$ be the composed embedding (and write $\iota := \iota_{0 \to D}$ on the spine $v_0, \dots, v_m$).

4. **Level-$j$ hub vertices $\mathcal{H}_j$ ($j \in \{2, \dots, D\}$).** For each $j \in \{2, \dots, D\}$, set $s := j - 1 \in \{1, \dots, D - 1\}$ and $t := D - s \in \{0, \dots, D - 1\}$, and define
$$\mathcal{H}_j := \bigl\{\iota_{t \to D}(u) \;\big|\; u \in V(T_t),\; \deg_{T_t}(u) = d\bigr\} \subseteq V(T_D).$$
(At $j = D + 1$, when $D \ge 1$, the embedded spine vertices $\iota(v_0), \dots, \iota(v_m)$ also satisfy the same degree-$d$ property in $T_0$ under $s = D$ applications of $\mathrm{SubBush}_{m, d}$.)

5. **Forest $F_{D, d}(m)$ and connected tree $T^*_{D, d}(m)$.**
   - $F_{D, d}(m)$ is the disjoint union of $m$ isomorphic copies $T^{(1)}, \dots, T^{(m)}$ of $T_{D, d}(m)$.
   - $T^*_{D, d}(m)$ is the **connected** undirected tree obtained from $F_{D, d}(m)$ by adding a single fresh apex vertex $z^*$ and adding the $m$ edges $\{z^*, \iota^{(i)}(v_0)\}$ for $i = 1, \dots, m$, where $\iota^{(i)}(v_q)$ denotes the copy of $\iota(v_q)$ in $T^{(i)}$.
   In $T^*_{D, d}(m)$, we set $\mathcal{H}_j^* := \{z^*\} \cup \bigcup_{i=1}^m \mathcal{H}_j^{(i)}$ for $j \in \{2, \dots, D\}$. Notice that $z^*$ has degree $m$, each $\iota^{(i)}(v_0)$ has degree $d + 1$, and every other vertex of $T^*_{D, d}(m)$ has degree $1$ or $d$.

### 3.2 Structural Symmetry and Metric Lemmas

**Lemma 1 (Exact $\mathcal{I}(m^s)$ Branch-Symmetry Scaling).**
*For an integer $L \ge 1$, say two rooted trees $(A, \rho_A)$ and $(B, \rho_B)$ satisfy invariant $\mathcal{I}(L)$ if there is a rooted graph isomorphism $\theta : N_L^A(\rho_A) \xrightarrow{\sim} N_L^B(\rho_B)$ sending $\rho_A \mapsto \rho_B$ such that $\deg_A(x) = \deg_B(\theta(x))$ for every $x \in V(A)$ with $\mathrm{dist}_A(\rho_A, x) < L$.*
1. *If $(A, \rho_A)$ and $(B, \rho_B)$ satisfy $\mathcal{I}(L)$ (and all vertices have degree $1$ or $d$, except possibly at $\rho_A, \rho_B$), then $(\mathrm{SubBush}_{m, d}(A), \iota_A(\rho_A))$ and $(\mathrm{SubBush}_{m, d}(B), \iota_B(\rho_B))$ satisfy $\mathcal{I}(m L)$.*
2. *For every $j \in \{2, \dots, D\}$ (setting $s = j - 1$) and every $w \in \mathcal{H}_j$, all $d$ branches of $w$ in $T_{D, d}(m)$ satisfy $\mathcal{I}(m^{j-1})$ (rooted at $w$): specifically, for any two neighbors $u_1, u_2$ of $w$, the induced subtrees $T_{w \to u_1}^{\le m^{j-1}} \cup \{w\}$ and $T_{w \to u_2}^{\le m^{j-1}} \cup \{w\}$ are rooted-isomorphic fixing $w$. The exact same statement holds in $T^*_{D, d}(m)$ for all $d$ internal branches inside $T^{(i)}$ of every $w \in \mathcal{H}_j^{(i)}$, including $w = \iota^{(i)}(v_0)$ (whose $(d+1)$-st neighbor is $z^*$).*
3. *Likewise, for $D \ge 1$, all $d$ internal branches inside $T^{(i)}$ of every embedded spine vertex $\iota^{(i)}(v_q)$ ($0 \le q \le m$) satisfy $\mathcal{I}(m^D)$. For $D = 0$, the two spine branches of $v_{\lfloor m/3 \rfloor}$ inside $T_0$ satisfy $\mathcal{I}(\lfloor m/3 \rfloor)$.*
4. *In $T^*_{D, d}(m)$, all $m$ full branches $T^{(1)}, \dots, T^{(m)}$ of $z^*$ are pairwise isomorphic.*

*Proof.*
(1) Let $A' := \mathrm{SubBush}_{m, d}(A)$, $B' := \mathrm{SubBush}_{m, d}(B)$, and let $\theta : N_L^A(\rho_A) \xrightarrow{\sim} N_L^B(\rho_B)$ witness $\mathcal{I}(L)$. Every edge $\{x, y\}$ of $A$ is replaced by a path of length $m$, so $\mathrm{dist}_{A'}(\iota_A(\rho_A), \iota_A(x)) = m \cdot \mathrm{dist}_A(\rho_A, x)$. Consequently, a vertex $z \in V(A')$ satisfies $\mathrm{dist}_{A'}(\iota_A(\rho_A), z) \le m L$ if and only if $z$ is one of:
- $\iota_A(x)$ for some $x \in B_L^A(\rho_A)$;
- an interior subdivision vertex (or a vertex in its attached $B_{r, d}$ bushes within total distance $\le m L$ of $\iota_A(\rho_A)$) on an edge $\{x, y\} \in E(A)$ with $\min(\mathrm{dist}_A(\rho_A, x), \mathrm{dist}_A(\rho_A, y)) \le L - 1$ (which forces both $x, y \in B_L^A(\rho_A)$); or
- a vertex in a $B_{r-1, d}$ bush attached to an old leaf $x \in V(A)$ with $\mathrm{dist}_A(\rho_A, x) \le L - 1$ (within distance $\le m L$ of $\iota_A(\rho_A)$).

Crucially, no edge $\{y, z\} \in E(A)$ with $\mathrm{dist}_A(\rho_A, y) = L$, $\mathrm{dist}_A(\rho_A, z) = L + 1$, and no $B_{r-1, d}$ bush attached to an old leaf $y$ at distance $L$ from $\rho_A$, can contribute any vertex at distance $\le m L$ from $\iota_A(\rho_A)$ (every such vertex lies at distance $\ge m L + 1$). Since $\theta$ preserves all edges inside $B_L^A(\rho_A)$ and preserves $\deg_A(x) = \deg_B(\theta(x))$ (hence old-leaf status!) for every $x$ with $\mathrm{dist}_A(\rho_A, x) < L$, $\theta$ extends canonically to a rooted isomorphism $\theta' : N_{m L}^{A'}(\iota_A(\rho_A)) \xrightarrow{\sim} N_{m L}^{B'}(\iota_B(\rho_B))$. Finally, for any $v \in V(A')$ with $\mathrm{dist}_{A'}(\iota_A(\rho_A), v) < m L$, every neighbor of $v$ in $A'$ lies in $B_{m L}^{A'}(\iota_A(\rho_A))$, so $\theta'$ maps $N_{A'}(v)$ bijectively onto $N_{B'}(\theta'(v))$, giving $\deg_{A'}(v) = \deg_{B'}(\theta'(v))$. Thus $(A', \iota_A(\rho_A))$ and $(B', \iota_B(\rho_B))$ satisfy $\mathcal{I}(m L)$.

(2)–(3) For any vertex $u \in V(T_t)$ of degree $d$ and any two neighbors $x_1, x_2$ of $u$ in $T_t$, the rooted single-branch subtrees $T_{t, u \to x_1} \cup \{u\}$ and $T_{t, u \to x_2} \cup \{u\}$ (rooted at $u$, where $u$ has degree $1$ inside each branch) trivially satisfy $\mathcal{I}(1)$ (each $N_1$-ball is a single edge $\{u, x_i\}$). Applying part (1) $s$ times (where $s = j - 1$ for $T_t = T_{D-(j-1)}$, or $s = D$ for $T_t = T_0$) yields $\mathcal{I}(m^s)$. Note that attaching $z^*$ to $\iota^{(i)}(v_0)$ in $T^*_{D, d}(m)$ adds an edge outside all $d$ internal branches of $\iota^{(i)}(v_0)$, so all $d$ internal branches remain unchanged. For $D = 0$, the reflection $v_k \mapsto v_{2\lfloor m/3 \rfloor - k}$ on the spine interval $[0, 2\lfloor m/3 \rfloor]$ witnesses $\mathcal{I}(\lfloor m/3 \rfloor)$ between the two spine branches of $v_{\lfloor m/3 \rfloor}$.

(4) Immediate from constructing $T^*_{D, d}(m)$ out of $m$ isomorphic copies $T^{(1)}, \dots, T^{(m)}$ joined symmetrically at $\iota^{(i)}(v_0)$ to $z^*$. $\blacksquare$

**Lemma 2 (Vertex Counts, Spine Distances, Leaf Distances, and Closed-Cell Diameters).**
*For all $D \ge 0$, $d \ge 3$, $r \ge 1$, and $m = (d - 1)^r$:*
1. *(Vertex counts)* $|V(T_{D, d}(m))| \le (4 d m^2)^{D + 1}$, $|V(F_{D, d}(m))| = m |V(T_{D, d}(m))| \le m (4 d m^2)^{D + 1}$, and $|V(T^*_{D, d}(m))| = 1 + m |V(T_{D, d}(m))| \le 2 m (4 d m^2)^{D + 1}$. In particular, whenever $m \ge 8 d$, both $N = |V(F_{D, d}(m))|$ and $N = |V(T^*_{D, d}(m))|$ satisfy $N + 1 \le m^{3 D + 5}$.
2. *(Spine distances)* For all $0 \le a, b \le m$, $\mathrm{dist}_{T_D}(\iota(v_a), \iota(v_b)) = |b - a| \cdot m^D$; in particular, $\mathrm{dist}_{T_D}(\iota(v_0), \iota(v_m)) = m^{D+1}$.
3. *(Leaf distances)* Let $\Lambda(G)$ denote the set of degree-$1$ vertices (leaves) of $G$.
   - In $T_{0, d}(m)$, every spine vertex $v_q$ satisfies $\mathrm{dist}_{T_0}(v_q, \Lambda(T_0)) = r + 1$.
   - In $T_{D, d}(m)$ for $D \ge 1$, every embedded old leaf of $T_{D-1}$ has distance $r$ to $\Lambda(T_D)$, every step-$D$ subdivision vertex has distance $r + 1$ to $\Lambda(T_D)$, and every embedded degree-$d$ vertex of $T_{D-1}$ has distance $r + 2$ to $\Lambda(T_D)$.
   - Consequently, in $T^*_{D, d}(m)$, $\mathrm{dist}_{T^*}(z^*, \Lambda(T^*)) = r + 3$ for $D \ge 1$ (and $r + 2$ for $D = 0$).
4. *(Closed-cell diameters at level $j \in \{2, \dots, D\}$)* Let $s := j - 1 \ge 1$ and $t := D - s$. Every connected component $C$ (*open cell*) of $T_{D, d}(m) \setminus \mathcal{H}_j$ corresponds to a unique edge $e \in E(T_t)$ and has boundary $\partial C := \{w \in \mathcal{H}_j \mid \exists u \in C : \{w, u\} \in E(T_D)\}$ of size $|\partial C| \in \{1, 2\}$ (size $2$ if $e$ joins two degree-$d$ vertices of $T_t$, which lie at distance $m^s$ in $T_D$; size $1$ if $e$ is incident to a leaf of $T_t$). Moreover, writing $\overline{C} := C \cup \partial C$,
$$\mathrm{diam}_{T_D}(\overline{C}) \le m^s + 2 h_s, \qquad \text{where } h_s := (r + 1) m^{s - 1} + r \sum_{i=0}^{s - 2} m^i \le (r + 2) m^{s - 1}.$$
In particular, whenever $m \ge 4(r + 2)$, every closed cell satisfies $\mathrm{diam}_{T_D}(\overline{C}) \le 2 m^{j-1}$. Furthermore, deleting $\mathcal{H}_j^*$ from $T^*_{D, d}(m)$ yields the exact same collection of open cells as deleting $\bigcup_i \mathcal{H}_j^{(i)}$ from $F_{D, d}(m)$.

*Proof.*
(1) Since $|V(B_{r, d})| < 2 m$ and $m \ge 2$ (for $r \ge 1, d \ge 3$), $|V(T_0)| \le (m + 1)(1 + 2(d - 1)m) \le 4 d m^2$. Under one application of $\mathrm{SubBush}_{m, d}$ to a tree $T$ with $|V(T)| - 1$ edges and at most $|V(T)|$ leaves, each edge adds $(m - 1)(1 + (d - 2) |V(B_{r, d})|) \le (m - 1)(1 + 2(d - 2)m)$ vertices and each leaf adds at most $(d - 1) \cdot 2 m$ vertices, so
$$|V(\mathrm{SubBush}_{m, d}(T))| \le \bigl(1 + (m - 1)(1 + 2(d - 2)m) + 2(d - 1)m\bigr) |V(T)| \le 4 d m^2 |V(T)|.$$
By induction, $|V(T_D)| \le (4 d m^2)^{D + 1}$. If $m \ge 8 d$, then $4 d m^2 \le m^3 / 2$, so $2 m (4 d m^2)^{D + 1} + 1 \le 2 m \cdot 2^{-(D + 1)} m^{3 D + 3} + 1 \le m^{3 D + 4} + 1 \le m^{3 D + 5}$.

(2) Each $\mathrm{SubBush}_{m, d}$ replaces every edge by a path of length $m$, multiplying pairwise distances between embedded vertices by $m$; induction over $D$ steps gives $\mathrm{dist}_{T_D}(\iota(v_a), \iota(v_b)) = |b - a| \cdot m^D$.

(3) Direct from the attachment heights: $B_{r, d}$ places leaves at distance $r + 1$ from its attachment vertex, and $B_{r-1, d}$ places leaves at distance $r$ from an old leaf of $T_{D-1}$. Every old degree-$d$ vertex of $T_{D-1}$ is adjacent in $T_D$ only to step-$D$ subdivision vertices (distance $r + 1$ to leaves), so its distance to $\Lambda(T_D)$ is $r + 2$. In $T^*$, $z^*$ is adjacent only to $\iota^{(i)}(v_0)$, adding $+1$.

(4) Every vertex of $T_t$ has degree $1$ or $d$, and no two leaves of $T_t$ are adjacent (as $T_t$ has internal vertices), so removing all degree-$d$ vertices from $T_t$ breaks $T_t$ into open edges and leaf-edges. Applying $\mathrm{SubBush}_{m, d}$ $s$ times replaces each edge $e = \{u, v\} \in E(T_t)$ by a path $P_e$ of length $m^s$ between $\iota_{t \to D}(u)$ and $\iota_{t \to D}(v)$ together with bushes grown off interior vertices of $P_e$ (and off $\iota_{t \to D}(v)$ if $v$ was a leaf of $T_t$). Let $h_q$ ($q = 1, \dots, s$) be the maximum distance in $T_{t + q}$ from any vertex of the subdivided path of $e$ (including $\iota_{t \to t+q}(v)$ if $v$ is a leaf of $T_t$) to any vertex in the bushes attached during those $q$ steps. At $q = 1$, attached bushes $B_{r, d}$ have leaf distance $r + 1$ and $B_{r-1, d}$ at an old leaf has leaf distance $r$, so $h_1 = r + 1$. From $q$ to $q + 1$, every existing bush edge is scaled by $m$ and new $B_{r-1, d}$ bushes at old leaves add distance $r$ (while new $B_{r, d}$ bushes at subdivision vertices have height $r + 1 \le m h_q + r$), giving $h_{q+1} = m h_q + r$. Unrolling yields
$$h_s = (r + 1) m^{s - 1} + r \sum_{i=0}^{s - 2} m^i \le (r + 1) m^{s - 1} + r \cdot \frac{m^{s-1} - 1}{m - 1} \le (r + 2) m^{s - 1}.$$
Since every vertex of $\overline{C}$ is within distance $h_s$ of $P_e$ and $\mathrm{diam}(P_e) = m^s$, we obtain $\mathrm{diam}_{T_D}(\overline{C}) \le m^s + 2 h_s$. When $m \ge 4(r + 2)$, $2 h_s \le 2(r + 2) m^{s-1} \le m^s / 2$, so $\mathrm{diam}_{T_D}(\overline{C}) \le \frac{3}{2} m^s < 2 m^{j-1}$. Finally, in $T^*_{D, d}(m)$, every edge incident to $z^*$ connects $z^* \in \mathcal{H}_j^*$ directly to $\iota^{(i)}(v_0) \in \mathcal{H}_j^{(i)} \subseteq \mathcal{H}_j^*$, so deleting $\mathcal{H}_j^*$ leaves the exact same open cells as in $F_{D, d}(m)$. $\blacksquare$

---

## 4. Core Combinatorial and Logical Lemmas

### 4.1 Self-Contained Summation-Locality Lemma

**Lemma 3 (1-Variable and $c$-Variable Summation-Locality on a Fixed Structure).**
*Let $G$ be any finite graph, let $\sigma \ge 0$ be an integer, and let $f : V(G) \times V(G)^t \to \mathbb{Z}$ be a $\sigma$-local function on $G$ (respectively, $\sigma$-local relative to a fixed vertex $z^* \in V(G)$). Define $S : V(G)^t \to \mathbb{Z}$ by*
$$S(\bar y) := \sum_{x \in V(G)} f(x, \bar y).$$
*Then $S$ is $(3\sigma + 1)$-local on $G$ (respectively, $(3\sigma + 1)$-local relative to $z^*$). Consequently, for any $c \ge 0$, summing a $\sigma$-local function $g : V(G)^c \times V(G)^t \to \mathbb{Z}$ over all $\bar x \in V(G)^c$ yields a function that is $3^c(\sigma + 1)$-local (respectively, relative to $z^*$).*

*Proof.*
We prove the relative-to-$z^*$ version (the plain version is identical by omitting $z^*$). Fix $\bar y_1, \bar y_2 \in V(G)^t$ and let $\rho := 3\sigma + 1$. Suppose $\Phi : (N_\rho^G(\bar y_1, z^*), \bar y_1, z^*) \xrightarrow{\sim} (N_\rho^G(\bar y_2, z^*), \bar y_2, z^*)$ is a pointed graph isomorphism. Set $Y_1 := \tilde y_1 \cup \{z^*\}$ and $Y_2 := \tilde y_2 \cup \{z^*\}$, and define the near sets
$$A_1 := B_{2\sigma + 1}^G(Y_1), \qquad A_2 := B_{2\sigma + 1}^G(Y_2).$$
1. *Near sum:* Because $\Phi$ is an isomorphism on $N_{3\sigma + 1}^G(Y_1) \to N_{3\sigma + 1}^G(Y_2)$ preserving distances from $Y_1$ up to $3\sigma + 1$, $\Phi$ maps $A_1$ bijectively onto $A_2$. For every $x \in A_1$, the triangle inequality gives $B_\sigma^G(x) \subseteq B_{3\sigma + 1}^G(Y_1)$ and $B_\sigma^G(Y_1) \subseteq B_{3\sigma + 1}^G(Y_1)$, so $\Phi$ restricts to a pointed isomorphism
$$(N_\sigma^G(x, \bar y_1, z^*), x, \bar y_1, z^*) \xrightarrow{\;\sim\;} (N_\sigma^G(\Phi(x), \bar y_2, z^*), \Phi(x), \bar y_2, z^*).$$
By $\sigma$-locality of $f$ relative to $z^*$, $f(x, \bar y_1) = f(\Phi(x), \bar y_2)$ for all $x \in A_1$, hence $\sum_{x \in A_1} f(x, \bar y_1) = \sum_{x' \in A_2} f(x', \bar y_2)$.

2. *Far sum:* For every $x \in V(G) \setminus A_1$, $\mathrm{dist}_G(x, Y_1) \ge 2\sigma + 2$, so $N_\sigma^G(x)$ is disjoint from and has no edges to $N_\sigma^G(Y_1)$. Thus $(N_\sigma^G(x, \bar y_1, z^*), x, \bar y_1, z^*)$ is the disjoint union of $(N_\sigma^G(x), x)$ and $(N_\sigma^G(\bar y_1, z^*), \bar y_1, z^*)$. The analogous statement holds for all $x' \in V(G) \setminus A_2$. Since $(N_\sigma^G(\bar y_1, z^*), \bar y_1, z^*) \cong (N_\sigma^G(\bar y_2, z^*), \bar y_2, z^*)$, for every isomorphism type $\tau$ of a pointed $\sigma$-ball $(N_\sigma^G(x), x)$, there is a single integer $v(\tau)$ such that $f(x, \bar y_1) = v(\tau)$ for all $x \in V(G) \setminus A_1$ of type $\tau$ and $f(x', \bar y_2) = v(\tau)$ for all $x' \in V(G) \setminus A_2$ of type $\tau$. Moreover, because $\Phi : A_1 \to A_2$ is a bijection preserving $(N_\sigma^G(x), x)$ for every $x \in A_1$ (as $B_\sigma^G(x) \subseteq B_{3\sigma+1}^G(Y_1)$), we have $|\{x \in A_1 : \mathrm{tp}_\sigma^G(x) = \tau\}| = |\{x' \in A_2 : \mathrm{tp}_\sigma^G(x') = \tau\}|$, whence
$$\bigl|\{x \in V(G) \setminus A_1 : \mathrm{tp}_\sigma^G(x) = \tau\}\bigr| = \bigl|\{x \in V(G) : \mathrm{tp}_\sigma^G(x) = \tau\}\bigr| - \bigl|\{x \in A_1 : \mathrm{tp}_\sigma^G(x) = \tau\}\bigr|$$
equals $|\{x' \in V(G) \setminus A_2 : \mathrm{tp}_\sigma^G(x') = \tau\}|$ for every $\tau$. Summing $v(\tau)$ over all $\tau$ gives $\sum_{x \in V(G) \setminus A_1} f(x, \bar y_1) = \sum_{x' \in V(G) \setminus A_2} f(x', \bar y_2)$.

Adding near and far sums yields $S(\bar y_1) = S(\bar y_2)$. For $c$ variables, iterating $\sigma_0 = \sigma$, $\sigma_{i+1} = 3\sigma_i + 1$ gives $\sigma_c = 3^c \sigma + (3^c - 1)/2 \le 3^c(\sigma + 1)$ (also valid for $c = 0$, since $\sigma \le \sigma + 1$). $\blacksquare$

*Immediate consequences.*
- If $\psi(x, \bar y, \bar p)$ is $R$-local (or relative to $z^*$), then $\exists x\,\psi$ and $\forall x\,\psi$ are $(3 R + 1)$-local (taking $f = \mathbf{1}[\psi]$ and checking $S \ge 1$ or $S = |V(G)|$).
- If $\psi(\bar u, \bar y, \bar p)$ is $R$-local and $\bar u$ contains $c_u$ structure variables and $k_u$ number variables, then for each fixed assignment to $\bar p$, counting $|\{\bar a \in \mathrm{Dom}_G(\bar u) \mid \psi(\bar a, \bar y)\}| = \sum_{\bar n \in N(G)^{k_u}} \sum_{\bar a_{\mathrm{str}} \in V(G)^{c_u}} \mathbf{1}[\psi(\bar a_{\mathrm{str}}, \bar n, \bar y)]$ is $3^{c_u}(R + 1)$-local. In particular, if $\phi_E(\bar u, \bar v, \bar z)$ is $R$-local, then the in-degree function $(\bar v, \bar z) \mapsto |E_{\mathcal{G}(\bar z)} \bar v|$ (for fixed number components) is $\sigma_{\mathrm{deg}}$-local where
$$\sigma_{\mathrm{deg}} := 3^{c_u}(R + 1).$$

### 4.2 Five-Line Subtree-Merge $M$-Span-Closure Bound

For any tree $T$ and integer $M \ge 0$, call a subset $S \subseteq V(T)$ *$M$-span-closed* if for every $x \in V(T)$,
$$x \in \mathrm{Span}_T\bigl(S \cap B_M^T(x)\bigr) \implies x \in S.$$
For any finite $P \subseteq V(T)$, let $\mathrm{cl}_M^T(P)$ be the unique smallest $M$-span-closed superset of $P$.

**Lemma 4 (Subtree-Merge $M$-Span-Closure Bound).**
*Let $T$ be any tree, $M \ge 0$, and $P \subseteq V(T)$ finite and non-empty.*
1. *For every $x \in \mathrm{cl}_M^T(P)$, $\min_{v \in P} \mathrm{dist}_T(x, v) \le (|P| - 1) M$.*
2. *(Monotonicity under simultaneous multi-pebble transitions)* *If $P_{\mathrm{old}}, P_{\mathrm{new}} \subseteq V(T)$ satisfy $b \in \mathrm{Span}_T(P_{\mathrm{new}} \cap B_M^T(b))$ for every $b \in P_{\mathrm{old}} \setminus P_{\mathrm{new}}$, then $\mathrm{cl}_M^T(P_{\mathrm{old}}) \subseteq \mathrm{cl}_M^T(P_{\mathrm{new}})$.*

*Proof.*
(1) Initialize a family $\mathcal{F}$ of $|P|$ singleton subtrees $\{\{v\} : v \in P\}$. While there exist distinct $T_1, T_2 \in \mathcal{F}$ with $\mathrm{dist}_T(T_1, T_2) \le 2 M$, replace $T_1, T_2$ by the single subtree $\mathrm{Span}_T(T_1 \cup T_2) = T_1 \cup T_2 \cup \mathrm{path}_T(a_1, a_2)$, where $a_1 \in T_1, a_2 \in T_2$ achieve $\mathrm{dist}_T(a_1, a_2) = \mathrm{dist}_T(T_1, T_2) \le 2 M$. Since $|\mathcal{F}|$ drops by $1$ per merge, the process terminates at a family $\mathcal{F}^*$ of pairwise disjoint subtrees with $\mathrm{dist}_T(T'_1, T'_2) > 2 M$ for all distinct $T'_1, T'_2 \in \mathcal{F}^*$. We maintain two invariants at every merge (letting $k(T') := |P \cap T'| \ge 1$):
- *Radius invariant:* $\max_{x \in T'} \min_{v \in P \cap T'} \mathrm{dist}_T(x, v) \le (k(T') - 1) M$. Indeed, at initialization $k = 1$ and the distance is $0$. When merging $T_1, T_2$ along $\mathrm{path}_T(a_1, a_2)$ of length $\le 2 M$, any $x \in \mathrm{path}_T(a_1, a_2)$ lies within distance $M$ of either $a_1$ or $a_2$, so its distance to $P \cap (T_1 \cup T_2)$ is at most $M + \max(k(T_1) - 1, k(T_2) - 1) M \le (k(T_1) + k(T_2) - 1) M$ (as $k(T_1), k(T_2) \ge 1$).
- *Closure of $U^* := \bigcup_{T' \in \mathcal{F}^*} T'$:* If $x \in \mathrm{Span}_T(U^* \cap B_M^T(x))$, then $x \in \mathrm{path}_T(y, z)$ for some $y, z \in U^* \cap B_M^T(x)$, so $\mathrm{dist}_T(y, z) \le 2 M$. Because distinct trees in $\mathcal{F}^*$ are separated by distance $> 2 M$, $y$ and $z$ lie in the same subtree $T' \in \mathcal{F}^*$; by convexity of subtrees in $T$, $x \in T' \subseteq U^*$.

Hence $U^*$ is $M$-span-closed, so $\mathrm{cl}_M^T(P) \subseteq U^*$, and every $x \in \mathrm{cl}_M^T(P)$ lies in some $T' \in \mathcal{F}^*$ and satisfies $\min_{v \in P} \mathrm{dist}_T(x, v) \le (k(T') - 1) M \le (|P| - 1) M$.

(2) Let $C := \mathrm{cl}_M^T(P_{\mathrm{new}})$. Then $P_{\mathrm{new}} \subseteq C$, and for every $b \in P_{\mathrm{old}} \setminus P_{\mathrm{new}}$ we have $b \in \mathrm{Span}_T(P_{\mathrm{new}} \cap B_M^T(b)) \subseteq \mathrm{Span}_T(C \cap B_M^T(b))$, whence $b \in C$ because $C$ is $M$-span-closed. Thus $P_{\mathrm{old}} \subseteq C$, and taking $\mathrm{cl}_M^T$ yields $\mathrm{cl}_M^T(P_{\mathrm{old}}) \subseteq \mathrm{cl}_M^T(C) = C = \mathrm{cl}_M^T(P_{\mathrm{new}})$. $\blacksquare$

### 4.3 Branch-Swap Isomorphism and In-Degree Lower Bounds

Fix $G \in \{F_{D, d}(m), T^*_{D, d}(m)\}$, an `lrec`-operator $\psi = [\mathrm{lrec}_{\bar u, \bar v, \bar p}\, \phi_E, \phi_C](\bar w, \bar r)$ with free parameter assignment $\bar z$, an integer $c_{\max} \ge |\bar u_{\mathrm{str}}| + |\bar z_{\mathrm{str}}| + 1$, and set
$$d := 2 c_{\max} + 3.$$
Assume $\phi_E(\bar u, \bar v, \bar z)$ is $R$-local on $G = F_{D, d}(m)$ (respectively, $R$-local relative to $z^*$ on $G = T^*_{D, d}(m)$), and set
$$M := 4 c_{\max} R + 2 c_{\max}.$$
For any edge $(\bar a_{\mathrm{old}}, \bar a_{\mathrm{new}}) \in E_{\mathcal{G}(\bar z)}$, define the active vertex sets
$$P_{\mathrm{old}} := \begin{cases} \mathrm{verts}(\bar a_{\mathrm{old}}) \cup \mathrm{verts}(\bar z) & \text{if } G = F_{D, d}(m), \\ \mathrm{verts}(\bar a_{\mathrm{old}}) \cup \mathrm{verts}(\bar z) \cup \{z^*\} & \text{if } G = T^*_{D, d}(m), \end{cases} \qquad P_{\mathrm{new}} := \begin{cases} \mathrm{verts}(\bar a_{\mathrm{new}}) \cup \mathrm{verts}(\bar z) & \text{if } G = F_{D, d}(m), \\ \mathrm{verts}(\bar a_{\mathrm{new}}) \cup \mathrm{verts}(\bar z) \cup \{z^*\} & \text{if } G = T^*_{D, d}(m). \end{cases}$$
Then $|P_{\mathrm{old}}| \le c_{\max}$, $|P_{\mathrm{new}}| \le c_{\max}$, and $|P_{\mathrm{old}} \cup P_{\mathrm{new}}| \le 2 c_{\max}$. Let $K$ be any connected component of $N_R^G(P_{\mathrm{old}} \cup P_{\mathrm{new}})$, and write $C_K := (P_{\mathrm{old}} \cup P_{\mathrm{new}}) \cap K$, $B_K := (P_{\mathrm{old}} \setminus P_{\mathrm{new}}) \cap K$, and $S_K := P_{\mathrm{new}} \cap K$. Note that any two centers in $C_K$ are linked by a chain of at most $|C_K| - 1 \le 2 c_{\max} - 1$ steps of distance $\le 2 R + 1$, so for all $x, y \in K$:
$$\mathrm{dist}_G(x, y) \le (2 c_{\max} - 1)(2 R + 1) + 2 R = 4 c_{\max} R + 2 c_{\max} - 1 < M.$$
In particular, $\mathrm{diam}_G(K) < M$, and every $w \in \mathrm{Span}_G(C_K)$ lies in $K$ (since $K$ is a connected, hence convex, subgraph of the forest/tree $G$) and satisfies $\mathrm{dist}_G(w, v) < M$ for all $v \in K$.

Call the step $(\bar a_{\mathrm{old}}, \bar a_{\mathrm{new}})$ a **Far Drop** if there exists a connected component $K$ of $N_R^G(P_{\mathrm{old}} \cup P_{\mathrm{new}})$ such that $B_K \neq \emptyset$ and $S_K = \emptyset$.

**Lemma 5 (Far Drop and Branch-Swap In-Degree Lower Bounds).**
*Let $(\bar a_{\mathrm{old}}, \bar a_{\mathrm{new}}) \in E_{\mathcal{G}(\bar z)}$ under the assumptions above.*
1. *(Far Drop)* *If $(\bar a_{\mathrm{old}}, \bar a_{\mathrm{new}})$ is a Far Drop, then $|E_{\mathcal{G}(\bar z)} \bar a_{\mathrm{new}}| \ge m - 2 c_{\max}$.*
2. *(Branch-Swap Isomorphism $\Psi$)* *Suppose $K$ is a connected component of $N_R^G(P_{\mathrm{old}} \cup P_{\mathrm{new}})$ with $S_K \neq \emptyset$, and $w \in \mathrm{Span}_G(C_K)$ has two distinct neighbors $u_1, u_2 \in N_G(w)$ such that:*
   - *(i)* $B^* := B_K \cap T_{w \to u_1} \neq \emptyset$ and $S_K \cap T_{w \to u_1} = \emptyset$ (where $T_{w \to u}$ denotes the component of $G \setminus \{w\}$ containing $u$);
   - *(ii)* $T_{w \to u_2} \cap (P_{\mathrm{old}} \cup P_{\mathrm{new}}) = \emptyset$; and
   - *(iii)* *there is a rooted isomorphism $\pi : T_{w \to u_1}^{\le M} \cup \{w\} \xrightarrow{\sim} T_{w \to u_2}^{\le M} \cup \{w\}$ fixing $w$.*

   *Then $|E_{\mathcal{G}(\bar z)} \bar a_{\mathrm{new}}| \ge 2$.*

*Proof.*
(1) Let $K$ be a component with $B_K \neq \emptyset$ and $S_K = \emptyset$. On $T^*_{D, d}(m)$, since $z^* \in P_{\mathrm{new}}$ and $S_K = P_{\mathrm{new}} \cap K = \emptyset$, we have $z^* \notin K$ and in fact $N_R^{T^*}(z^*)$ is disjoint from (and has no edges to) $K$, so $K$ lies strictly inside a single copy $T^{(i)}$ at distance $\ge R + 2$ from $z^*$ (and $B_K$ lies at distance $\ge 2 R + 2$ from $z^*$). On $F_{D, d}(m)$, $K$ trivially lies in a single copy $T^{(i)}$. At most $|P_{\mathrm{old}} \cup P_{\mathrm{new}}| \le 2 c_{\max}$ copies $T^{(q)}$ contain any vertex of $P_{\mathrm{old}} \cup P_{\mathrm{new}}$, leaving at least $m - 2 c_{\max}$ empty copies $T^{(q)}$. For each empty copy $T^{(q)}$, let $\gamma_q : T^{(i)} \xrightarrow{\sim} T^{(q)}$ be the canonical isomorphism (fixing $z^*$ on $T^*$). Replacing every occurrence of $x \in B_K$ in $\bar a_{\mathrm{old}}$ by $\gamma_q(x)$ (and leaving all other coordinates of $\bar a_{\mathrm{old}}$, including all number entries, unchanged) produces a tuple $\bar a^{(q)}_{\mathrm{old}}$. Because $B_K \subseteq P_{\mathrm{old}} \setminus P_{\mathrm{new}}$ is non-empty, the tuples $\bar a^{(q)}_{\mathrm{old}}$ are pairwise distinct (and distinct from $\bar a_{\mathrm{old}}$). Because $N_R^G(\gamma_q(B_K))$ lies strictly inside the empty copy $T^{(q)}$ at distance $\ge R + 2$ from $z^*$ (on $T^*$), it is completely disjoint from and has no edges to $N_R^G((P_{\mathrm{old}} \cup P_{\mathrm{new}}) \setminus B_K)$. Hence $\gamma_q$ on $K$ together with $\mathrm{id}$ elsewhere is a pointed isomorphism
$$(N_R^G(\bar a_{\mathrm{old}}, \bar a_{\mathrm{new}}, \bar z, [z^*]), \bar a_{\mathrm{old}}, \bar a_{\mathrm{new}}, \bar z, [z^*]) \xrightarrow{\;\sim\;} (N_R^G(\bar a^{(q)}_{\mathrm{old}}, \bar a_{\mathrm{new}}, \bar z, [z^*]), \bar a^{(q)}_{\mathrm{old}}, \bar a_{\mathrm{new}}, \bar z, [z^*]).$$
By $R$-locality of $\phi_E$, $(\bar a^{(q)}_{\mathrm{old}}, \bar a_{\mathrm{new}}) \in E_{\mathcal{G}(\bar z)}$ for all $\ge m - 2 c_{\max}$ empty copies (and plus $\bar a_{\mathrm{old}}$ itself), giving $|E_{\mathcal{G}(\bar z)} \bar a_{\mathrm{new}}| \ge m - 2 c_{\max}$.

(2) Let $V_0 := B_R^G(P_{\mathrm{old}} \cup P_{\mathrm{new}})$. Because $\mathrm{dist}_G(w, v) < M$ for all $v \in K$, both $K_1 := K \cap T_{w \to u_1}$ and $K_2 := K \cap T_{w \to u_2}$ lie inside the domain/codomain of $\pi$ (at distance $\le M - 1$ from $w$). First verify two non-collision facts:
- **Fact A:** For every other connected component $K' \neq K$ of $N_R^G(P_{\mathrm{old}} \cup P_{\mathrm{new}})$, $K' \cap T_{w \to u_2} = \emptyset$. Indeed, by assumption (ii) $T_{w \to u_2}$ contains no center of $K'$; hence any vertex $v \in K' \cap T_{w \to u_2}$ has a path of length $\le R$ to a center $x' \in K' \setminus T_{w \to u_2}$ that must pass through $w$, putting $w \in B_R^G(x') \subseteq K'$, contradicting $w \in K$ and $K \cap K' = \emptyset$.
- **Fact B:** $\pi^{-1}(K_2) \subseteq K_1$. Indeed, by (ii) $T_{w \to u_2}$ contains no center of $K$, so any $v \in K_2$ is within distance $R$ of some center $x \in C_K \setminus T_{w \to u_2}$, whose shortest path to $v$ passes through $w$. Because $\pi^{-1}$ preserves distances to $w$, $\mathrm{dist}_G(x, \pi^{-1}(v)) = \mathrm{dist}_G(x, w) + \mathrm{dist}_G(w, \pi^{-1}(v)) = \mathrm{dist}_G(x, w) + \mathrm{dist}_G(w, v) = \mathrm{dist}_G(x, v) \le R$, so $\pi^{-1}(v) \in B_R^G(x) \cap T_{w \to u_1} \subseteq K_1$.

Now define $\Psi : V_0 \to V(G)$ by
$$\Psi(v) := \begin{cases} \pi(v) & \text{if } v \in K_1, \\ \pi^{-1}(v) & \text{if } v \in K_2, \\ v & \text{if } v \in V_0 \setminus (K_1 \cup K_2). \end{cases}$$
Check injectivity and image of $\Psi$:
- On $K_1$, $\pi(K_1) \subseteq T_{w \to u_2}$, which is disjoint from $V_0 \setminus K_2$ by Fact A, and also disjoint from $\pi^{-1}(K_2) \subseteq T_{w \to u_1}$.
- On $K_2$, $\pi^{-1}(K_2) \subseteq K_1$ by Fact B, which is disjoint from $V_0 \setminus (K_1 \cup K_2)$ and from $T_{w \to u_2}$.
- On $V_0 \setminus (K_1 \cup K_2)$, $\Psi = \mathrm{id}$.

Thus $\Psi$ is injective on $V_0$. Let $\bar a'_{\mathrm{old}}$ be obtained by applying $\Psi$ vertex-wise to $\bar a_{\mathrm{old}}$ (keeping number components unchanged). Since $S_K \cap T_{w \to u_1} = \emptyset$, $T_{w \to u_2} \cap (P_{\mathrm{old}} \cup P_{\mathrm{new}}) = \emptyset$, and $K$ is disjoint from all $K' \neq K$, $\Psi$ fixes every vertex of $P_{\mathrm{new}}$ (including $\bar z$ and, on $T^*$, $z^*$) and every vertex of $P_{\mathrm{old}} \setminus B^*$, while mapping $B^* \neq \emptyset$ bijectively into $T_{w \to u_2}$, so $\bar a'_{\mathrm{old}} \neq \bar a_{\mathrm{old}}$. Let $P'_{\mathrm{old}} := \Psi(P_{\mathrm{old}})$.

Next verify $\Psi(V_0) = B_R^G(P'_{\mathrm{old}} \cup P_{\mathrm{new}})$:
- For any center $x \in (P_{\mathrm{old}} \cup P_{\mathrm{new}}) \setminus K$, $B_R^G(x) \subseteq V_0 \setminus K$, where $\Psi = \mathrm{id}$ and $\Psi(x) = x$.
- For any center $x \in C_K \setminus B^*$ (which lies outside $T_{w \to u_1} \cup T_{w \to u_2}$ since $S_K \cap T_{w \to u_1} = \emptyset$ and $C_K \cap T_{w \to u_2} = \emptyset$): $\Psi(x) = x$, and $B_R^G(x)$ enters $T_{w \to u_1}$ and $T_{w \to u_2}$ to the exact same depth $R - \mathrm{dist}_G(x, w)$ around $w$, which $\pi$ and $\pi^{-1}$ swap bijectively.
- For any center $x \in B^* \subseteq K_1$: $\Psi(x) = \pi(x) \in T_{w \to u_2}$. For any $v \in B_R^G(x) \cap T_{w \to u_1} \subseteq K_1$, $\mathrm{dist}_G(\pi(x), \pi(v)) = \mathrm{dist}_G(x, v) \le R$. For any $v \in B_R^G(x) \setminus T_{w \to u_1}$, the path from $x$ to $v$ crosses $w$: if $v \in T_{w \to u_2}$ (hence $v \in K_2$), then $\pi(x) \in T_{w \to u_2}$ and $\pi^{-1}(v) \in T_{w \to u_1}$ lie in distinct branches of $w$, so their unique path also crosses $w$ and $\mathrm{dist}_G(\pi(x), \pi^{-1}(v)) = \mathrm{dist}_G(\pi(x), w) + \mathrm{dist}_G(w, \pi^{-1}(v)) = \mathrm{dist}_G(x, w) + \mathrm{dist}_G(w, v) = \mathrm{dist}_G(x, v) \le R$; and if $v \notin T_{w \to u_1} \cup T_{w \to u_2}$, $\Psi(v) = v$ and $\mathrm{dist}_G(\pi(x), v) = \mathrm{dist}_G(x, w) + \mathrm{dist}_G(w, v) = \mathrm{dist}_G(x, v) \le R$. Conversely, any $y \in B_R^G(\pi(x))$ has distance $\le R$ from $\pi(x) \in T_{w \to u_2}$: if $y \in T_{w \to u_2}$, then $\mathrm{dist}_G(w, y) \le \mathrm{dist}_G(w, \pi(x)) + R = \mathrm{dist}_G(w, x) + R < M$, so $\pi^{-1}(y) \in B_R^G(x) \cap T_{w \to u_1} \subseteq K_1$ and $\Psi(\pi^{-1}(y)) = y$; if $y \in T_{w \to u_1}$, its path to $\pi(x)$ crosses $w$, so $\mathrm{dist}_G(w, y) < R < M$, giving $\pi(y) \in B_R^G(x) \cap T_{w \to u_2} \subseteq K_2$ and $\Psi(\pi(y)) = y$; if $y \notin T_{w \to u_1} \cup T_{w \to u_2}$, $\mathrm{dist}_G(x, y) = \mathrm{dist}_G(\pi(x), y) \le R$ so $y \in K \setminus (K_1 \cup K_2)$ and $\Psi(y) = y$.

Finally verify $\Psi$ preserves all edges and non-edges between vertices $a, b \in V_0$:
- Inside $K$: $\Psi$ acts on $K$ by the restriction of the tree automorphism swapping $T_{w \to u_1}^{\le M}$ with $T_{w \to u_2}^{\le M}$ fixing $w$ and all other branches, which preserves all edges and non-edges within $K$.
- Inside $V_0 \setminus K$: $\Psi = \mathrm{id}$, preserving all edges and non-edges.
- Between $a \in K$ and $b \in V_0 \setminus K$: there is no edge $\{a, b\}$ in $G$ (since $K$ is a connected component of $N_R^G$). Could there be an edge $\{\Psi(a), b\}$ in $G$?
  - If $a \in K \setminus (K_1 \cup K_2)$, $\Psi(a) = a$, no edge to $b$.
  - If $a \in K_1$, then $\Psi(a) = \pi(a) \in T_{w \to u_2}$. By Fact A, $b \notin T_{w \to u_2}$; since $T_{w \to u_2}$ connects to $G \setminus T_{w \to u_2}$ only via $w \in K$ and $b \neq w$, there is no edge between $\Psi(a)$ and $b$.
  - If $a \in K_2$, then $\Psi(a) = \pi^{-1}(a) \in K_1 \subseteq K$ by Fact B; since $K$ has no edge to $V_0 \setminus K$, there is no edge between $\Psi(a) \in K$ and $b \in V_0 \setminus K$.

Therefore $\Psi : N_R^G(P_{\mathrm{old}} \cup P_{\mathrm{new}}) \xrightarrow{\sim} N_R^G(P'_{\mathrm{old}} \cup P_{\mathrm{new}})$ is an exact pointed isomorphism sending $(\bar a_{\mathrm{old}}, \bar a_{\mathrm{new}}, \bar z, [z^*]) \mapsto (\bar a'_{\mathrm{old}}, \bar a_{\mathrm{new}}, \bar z, [z^*])$. By $R$-locality of $\phi_E$, $(\bar a'_{\mathrm{old}}, \bar a_{\mathrm{new}}) \in E_{\mathcal{G}(\bar z)}$, so $|E_{\mathcal{G}(\bar z)} \bar a_{\mathrm{new}}| \ge 2$. $\blacksquare$

### 4.4 Cheap-Segment Tracking at Level $1$ and Levels $j \ge 2$

Call a step $(\bar a_{\mathrm{old}}, \bar a_{\mathrm{new}}) \in E_{\mathcal{G}(\bar z)}$ **cheap** if $|E_{\mathcal{G}(\bar z)} \bar a_{\mathrm{new}}| = 1$.

**Lemma 6 (Cheap-Segment Tracking: Level-1 Contraction & Level-$j \ge 2$ No-Emptying).**
*Let $G \in \{F_{D, d}(m), T^*_{D, d}(m)\}$ with $d = 2 c_{\max} + 3$, $m = (d - 1)^r \ge 4 c_{\max}$, and let $\phi_E$ be $R$-local on $G$ (relative to $z^*$ when $G = T^*_{D, d}(m)$), with $M := 4 c_{\max} R + 2 c_{\max}$. Let $P_0 \to P_1 \to \dots \to P_L$ be any sequence of active vertex sets along a path of cheap (in-degree-$1$) edges in $\mathcal{G}(\bar z)$.*
1. *(Level $j = 1$)* *Assume $4 M + 10 < r$. Then for every $x_0 \in P_0$ and every $0 \le i \le L$,*
$$\min_{v \in P_i} \mathrm{dist}_G(x_0, v) \le (c_{\max} + 11) M + 2 =: D_1.$$
2. *(Level $j \in \{2, \dots, D\}$)* *Assume $M < m^{j-1}$ and $m \ge 4(r + 2)$. Then:*
   - *(No-Emptying)* *For every open cell $C$ of $G \setminus \mathcal{H}_j$ (or $G \setminus \mathcal{H}_j^*$ on $T^*$) and every cheap step $P_{i-1} \to P_i$, if $C \cap P_{i-1} \neq \emptyset$ then $C \cap P_i \neq \emptyset$.*
   - *(Tracking)* *For every $x_0 \in P_0$ and every $0 \le i \le L$,*
$$\min_{v \in P_i} \mathrm{dist}_G(x_0, v) \le 2 m^{j-1} =: D_j.$$

*Proof.*
First note that since $m \ge 4 c_{\max} \ge 4$, $m - 2 c_{\max} \ge 2$, so by Lemma 5(1) no cheap step can be a Far Drop. Thus for every cheap step $P_{\mathrm{old}} \to P_{\mathrm{new}}$ and every component $K$ of $N_R^G(P_{\mathrm{old}} \cup P_{\mathrm{new}})$ intersecting $P_{\mathrm{old}} \setminus P_{\mathrm{new}}$, we have $S_K = P_{\mathrm{new}} \cap K \neq \emptyset$.

**(1) Level $j = 1$ ($4 M + 10 < r$).**
Define the contraction map $\pi_1 : V(G) \to V(\widehat{G})$ as follows:
- On $G = F_{D, d}(m)$: let $\mathcal{B}_{\mathrm{bot}}$ be the family of all maximal rooted complete $(d-1)$-ary subtrees of height $2 M$ whose leaves are leaves of $G$ (i.e., vertices at distance $\le 2 M$ from $\Lambda(G)$). Because $2 M < r$, by Lemma 2(3) every old leaf of $T_{D-1}$ (distance $r$ to $\Lambda$), every step-$D$ subdivision vertex (distance $r+1$), and every spine vertex (distance $\ge r+1$) lies outside all $T_{\mathrm{bot}} \in \mathcal{B}_{\mathrm{bot}}$, so the subtrees in $\mathcal{B}_{\mathrm{bot}}$ are pairwise disjoint and each has diameter $4 M$. Contract each $T_{\mathrm{bot}} \in \mathcal{B}_{\mathrm{bot}}$ to a single super-leaf vertex of the forest $\widehat{G}$.
- On $G = T^*_{D, d}(m)$: contract BOTH each $T_{\mathrm{bot}} \in \mathcal{B}_{\mathrm{bot}}$ (diameter $4 M$) AND the ball $B_{2 M + 1}^{T^*}(z^*)$ (diameter $4 M + 2$) to a single vertex $\hat z^*$ of the tree $\widehat{G}$. By Lemma 2(3), $\mathrm{dist}_{T^*}(z^*, \Lambda(T^*)) \ge r + 2 > 4 M + 12$, so $B_{2 M + 1}^{T^*}(z^*)$ and all $T_{\mathrm{bot}} \in \mathcal{B}_{\mathrm{bot}}$ are pairwise disjoint and non-adjacent.

In both cases, $\widehat{G}$ is a tree/forest, $\pi_1$ never increases distances, $\pi_1$ preserves paths, and any simple path in $\widehat{G}$ can touch super-leaves $T_{\mathrm{bot}}$ only at its two endpoints and can pass through $\hat z^*$ at most once; therefore for all $u, v \in V(G)$ in the same component,
$$\mathrm{dist}_{\widehat{G}}(\pi_1(u), \pi_1(v)) \le \mathrm{dist}_G(u, v) \le \mathrm{dist}_{\widehat{G}}(\pi_1(u), \pi_1(v)) + 4 M + (4 M + 2) + 4 M = \mathrm{dist}_{\widehat{G}}(\pi_1(u), \pi_1(v)) + 12 M + 2.$$

Now consider any cheap step $P_{\mathrm{old}} \to P_{\mathrm{new}}$ and any dropped vertex $b \in P_{\mathrm{old}} \setminus P_{\mathrm{new}}$; let $K$ be its $N_R^G$-component ($S_K \neq \emptyset$). We claim that either $\pi_1(b) \in \pi_1(P_{\mathrm{new}})$ or $\pi_1(b) \in \mathrm{Span}_{\widehat{G}}(\pi_1(P_{\mathrm{new}}) \cap B_M^{\widehat{G}}(\pi_1(b)))$:
- If $b \in \mathrm{Span}_G(S_K)$: then $b$ lies on $\mathrm{path}_G(s_1, s_2)$ for some $s_1, s_2 \in S_K \subseteq K$, with $\mathrm{dist}_G(b, s_1), \mathrm{dist}_G(b, s_2) < M$. Applying $\pi_1$ gives $\pi_1(b) \in \mathrm{Span}_{\widehat{G}}(\pi_1(P_{\mathrm{new}}) \cap B_M^{\widehat{G}}(\pi_1(b)))$.
- Otherwise $b \notin \mathrm{Span}_G(S_K)$. Let $w \in \mathrm{Span}_G(S_K) \subseteq \mathrm{Span}_G(C_K)$ be the unique vertex of $\mathrm{Span}_G(S_K)$ closest to $b$, and let $u_1$ be the first neighbor of $w$ on the path from $w$ to $b$. Then $b \in B^* := B_K \cap T_{w \to u_1} \neq \emptyset$ and $S_K \cap T_{w \to u_1} = \emptyset$. Examine all five cases for $w$:
  1. *$w = z^*$ (on $T^*$):* $z^*$ has $m$ isomorphic branches, of which at least $m - 2 c_{\max} \ge 2$ contain no vertex of $P_{\mathrm{old}} \cup P_{\mathrm{new}}$; Lemma 5(2) gives in-degree $\ge 2$, contradiction.
  2. *$w = \iota^{(q)}(v_0)$ (on $T^*$):* Since $z^* \in P_{\mathrm{new}}$ and $\mathrm{dist}(w, z^*) = 1 \le 2 R + 1$, $z^* \in S_K$, so $u_1 \neq z^*$ (as $S_K \cap T_{w \to u_1} = \emptyset$). Thus $u_1$ enters one of the $d$ internal branches of $w$ inside $T^{(q)}$, all $d$ of which are complete $(d-1)$-ary trees up to depth $r + 1 > M$. Since $d = 2 c_{\max} + 3$, at least $3$ of these $d$ branches contain no vertex of $P_{\mathrm{old}} \cup P_{\mathrm{new}}$, so Lemma 5(2) gives in-degree $\ge 2$, contradiction.
  3. *$w \in T^{(q)} \setminus \{\iota^{(q)}(v_0)\}$ with $\mathrm{dist}_{T^*}(w, z^*) \le M + 1$ (on $T^*$):* Every vertex in $B_M^{T^*}(w)$ has distance $\le 2 M + 1 < r + 2 \le \mathrm{dist}(z^*, \Lambda)$ from $z^*$, so $B_M^{T^*}(w)$ contains no leaves. Of the $d$ branches of $w$, $1$ leads toward $z^*$ and the remaining $d - 1 = 2 c_{\max} + 2$ lead away from $z^*$ and are all complete $(d-1)$-ary trees up to depth $M$. At least $2$ of these $d - 1$ away-branches avoid $P_{\mathrm{old}} \cup P_{\mathrm{new}}$; hence if $u_1$ were an away-branch, Lemma 5(2) would give in-degree $\ge 2$. Therefore $u_1$ must be the branch toward $z^*$. Since $\mathrm{dist}_G(w, b) < M$ and $\mathrm{dist}_{T^*}(w, z^*) \le M + 1$, we have $b \in B_{2 M + 1}^{T^*}(z^*)$, so $\pi_1(b) = \hat z^* = \pi_1(z^*) \in \pi_1(P_{\mathrm{new}})$.
  4. *$\mathrm{dist}_G(w, \Lambda(G)) > M$ (and on $T^*$, $\mathrm{dist}_{T^*}(w, z^*) > M + 1$):* Then $B_M^G(w)$ contains neither leaves nor $z^*$ nor $\iota^{(q)}(v_0)$, so all $d$ branches of $w$ up to depth $M$ are complete $(d-1)$-ary trees; since $d = 2 c_{\max} + 3$, an empty branch exists and Lemma 5(2) gives in-degree $\ge 2$, contradiction.
  5. *$\mathrm{dist}_G(w, \Lambda(G)) \le M$:* Because $4 M + 10 < r$, $w$ lies strictly inside a unique $T_{\mathrm{bot}} \in \mathcal{B}_{\mathrm{bot}}$ at height $h \le M$ above $\Lambda(G)$. If $h = 0$ ($w \in \Lambda(G)$), the sole neighbor of $w$ is its parent in $T_{\mathrm{bot}}$. If $1 \le h \le M$, its $d - 1 = 2 c_{\max} + 2$ child branches are all isomorphic complete $(d-1)$-ary trees of height $h - 1$, and at least $2$ avoid $P_{\mathrm{old}} \cup P_{\mathrm{new}}$, so by Lemma 5(2) $u_1$ cannot be a child branch. Hence in all cases $u_1$ is the parent neighbor of $w$ in $T_{\mathrm{bot}}$. Since $\mathrm{dist}_G(w, b) < M$, $b$ lies at height $\le 2 M$ inside the same $T_{\mathrm{bot}}$, and because $w$ is the projection of $b$ onto $\mathrm{Span}_G(S_K)$ while $b$ lies in the parent direction of $w$, all of $S_K$ lies in the subtree below $w$, hence inside the same $T_{\mathrm{bot}}$. Thus $\pi_1(b) = \pi_1(w) \in \pi_1(S_K) \subseteq \pi_1(P_{\mathrm{new}})$.

Therefore every vertex $\hat b \in \pi_1(P_{\mathrm{old}}) \setminus \pi_1(P_{\mathrm{new}})$ satisfies $\hat b \in \mathrm{Span}_{\widehat{G}}(\pi_1(P_{\mathrm{new}}) \cap B_M^{\widehat{G}}(\hat b))$. Applying Lemma 4(2) inductively along $P_0 \to \dots \to P_L$ on each connected component of $\widehat{G}$ gives $\pi_1(x_0) \in \mathrm{cl}_M^{\widehat{G}}(\pi_1(P_i))$, so by Lemma 4(1) $\min_{\hat v \in \pi_1(P_i)} \mathrm{dist}_{\widehat{G}}(\pi_1(x_0), \hat v) \le (c_{\max} - 1) M$. Uncontracting yields $\min_{v \in P_i} \mathrm{dist}_G(x_0, v) \le (c_{\max} - 1) M + 12 M + 2 = (c_{\max} + 11) M + 2 = D_1$.

**(2) Level $j \in \{2, \dots, D\}$ ($M < m^{j-1}$ and $m \ge 4(r + 2)$).**
*Proof of No-Emptying:* Suppose for contradiction that $C$ is an open cell of $G \setminus \mathcal{H}_j$ (or $G \setminus \mathcal{H}_j^*$ on $T^*$), $b \in C \cap P_{\mathrm{old}}$, and $C \cap P_{\mathrm{new}} = \emptyset$ in a cheap step $P_{\mathrm{old}} \to P_{\mathrm{new}}$. Let $K$ be the $N_R^G$-component of $b$ ($S_K \neq \emptyset$, and $S_K \subseteq K \setminus C$). By Lemma 2(4), $C \subseteq T^{(q)}$ for some copy $q$, and $|\partial C| \in \{1, 2\}$, where if $|\partial C| = 2$ its two vertices in $\mathcal{H}_j^{(q)}$ lie at distance $m^{j-1} > M > \mathrm{diam}_G(K)$. Hence $K$ contains at most one vertex of $\partial C$. Because $K$ is connected in the tree $G$, every path from $b \in C \cap K$ to $S_K \subseteq K \setminus C$ must exit $C$ through a unique vertex $w^* \in \partial C \cap K \subseteq \mathrm{Span}_G(C_K) \cap \mathcal{H}_j^{(q)}$. Let $u_1$ be the unique neighbor of $w^*$ in $C$. Then $b \in B^* := B_K \cap T_{w^* \to u_1} \neq \emptyset$. Moreover, $S_K \cap T_{w^* \to u_1} = \emptyset$: indeed, $S_K \cap C = \emptyset$; if $|\partial C| = 1$ then $T_{w^* \to u_1} = C$, while if $|\partial C| = 2$ any vertex $y \in T_{w^* \to u_1} \setminus C$ is separated from $w^*$ by the second boundary vertex $w^{**} \in \partial C$ at distance $m^{j-1} > \mathrm{diam}_G(K)$, so $y \notin K$. Because $w^* \in \mathcal{H}_j^{(q)}$ and $u_1 \in C \subseteq T^{(q)}$, by Lemma 1(2) all $d$ internal branches of $w^*$ inside $T^{(q)}$ satisfy $\mathcal{I}(m^{j-1})$ (and $M < m^{j-1}$). Since $d = 2 c_{\max} + 3$, at least $3$ of these $d$ internal branches avoid $P_{\mathrm{old}} \cup P_{\mathrm{new}}$; choosing one such empty branch $T_{w^* \to u_2}$, Lemma 5(2) yields $|E_{\mathcal{G}(\bar z)} \bar a_{\mathrm{new}}| \ge 2$, contradicting cheapness.

*Proof of Tracking ($D_j = 2 m^{j-1}$):* Pick any $x_0 \in P_0$.
- If $x_0 = z^*$ (on $T^*$): $z^* \in P_i$ for all $i$, so distance is $0 \le 2 m^{j-1}$.
- If $x_0 \in C$ for an open cell $C$: by No-Emptying, $C \cap P_i \neq \emptyset$ for all $i \in [0, L]$, so by Lemma 2(4) $\min_{v \in P_i} \mathrm{dist}_G(x_0, v) \le \mathrm{diam}_G(\overline{C}) \le 2 m^{j-1}$.
- If $x_0 = w^* \in \mathcal{H}_j^{(q)}$: while $w^* \in P_i$, distance is $0$. Let $i_1 \in [1, L]$ be the first step where $w^* \notin P_{i_1}$, and let $K$ be the $N_R^G$-component of $w^*$ at step $i_1$ ($S_K \neq \emptyset$). We claim $S_K$ contains a vertex $y$ in some open cell $C$ incident to $w^*$:
  - Every vertex $y \in S_K \setminus \{z^*\}$ has $1 \le \mathrm{dist}_G(w^*, y) < M < m^{j-1}$, so $y$ cannot reach any other vertex of $\mathcal{H}_j^{(q)}$ and must lie in an open cell $C \subseteq T^{(q)}$ incident to $w^*$.
  - On $T^*$, could $S_K = \{z^*\}$ (which is only possible when $w^* = \iota^{(q)}(v_0)$)? No: if $S_K \cap T^{(q)} = \emptyset$, then $w^* \in B_K \cap T_{z^* \to w^*} \neq \emptyset$ and $S_K \cap T_{z^* \to w^*} = \emptyset$; since $z^*$ has $m$ isomorphic branches (Lemma 1(4)) of which at least $m - 2 c_{\max} \ge 2$ avoid $P_{i_1 - 1} \cup P_{i_1}$, Lemma 5(2) at $w = z^*$ yields in-degree $\ge 2$, contradicting cheapness.

  Thus $P_{i_1} \cap C \neq \emptyset$ for some open cell $C$ incident to $w^*$. By No-Emptying, $P_i \cap C \neq \emptyset$ for all $i \ge i_1$, whence by Lemma 2(4) $\min_{v \in P_i} \mathrm{dist}_G(w^*, v) \le \mathrm{diam}_G(\overline{C}) \le 2 m^{j-1}$. $\blacksquare$

### 4.5 Far-Drop-Free Tracking, Far-Event Count, and Stay-Inside-$B_j$ Lemma

Retain the setup of Section 4.3–4.4 for a level-$j$ `lrec`-operator $\psi$ with resource tuple length $|\bar r| \le k_{\max}$, where $N = |V(G)|$ and every initial budget satisfies $\ell_0 \le \ell_{\max} := (N + 1)^{k_{\max}} - 1$. Define exact integers:
$$H_{\max} := \lfloor \log_2(\ell_{\max} + 1) \rfloor, \qquad F_{\max} := \bigl\lfloor \log_{\lfloor m / 2 \rfloor}(\ell_{\max} + 1) \bigr\rfloor \quad (\text{for } m \ge 4 c_{\max}),$$
$$W_j := (H_{\max} + 2)(D_j + M), \qquad L_0 := 3 W_j + 1,$$
$$M_{\max} := (F_{\max} + 1) + (F_{\max} + 2) c_{\max}, \qquad B_j := c_{\max}(5 W_j + 2).$$
Call an edge $(\bar a_{\mathrm{old}}, \bar a_{\mathrm{new}}) \in E_{\mathcal{G}(\bar z)}$ a **Far-Event** if EITHER:
- **(F1: Far Drop)** some component $K$ of $N_R^G(P_{\mathrm{old}} \cup P_{\mathrm{new}})$ has $B_K \neq \emptyset$ and $S_K = \emptyset$; OR
- **(F2: Far Add)** some vertex $y \in P_{\mathrm{new}} \setminus P_{\mathrm{old}}$ satisfies $\mathrm{dist}_G(y, P_{\mathrm{old}}) > L_0$ (with $\mathrm{dist}_G(y, \emptyset) := \infty > L_0$).

Recall that a path $(\bar a_0, \ell_0) \to (\bar a_1, \ell_1) \to \dots \to (\bar a_L, \ell_L)$ in the $\ell_0$-unravelling $\mathcal{G}^{(\bar a_0, \ell_0)}$ satisfies $(\bar a_{i-1}, \bar a_i) \in E_{\mathcal{G}(\bar z)}$ and $\ell_i = \lfloor (\ell_{i-1} - 1) / |E_{\mathcal{G}(\bar z)} \bar a_i| \rfloor$ for each $i \in [L]$, with $\ell_{L-1} \ge 1$ (allowing $\ell_L \ge 0$, including $\ell_L = 0$ at the terminal step).

**Lemma 7 (Far-Drop-Free Tracking, Constant Far-Event Bound, and Stay-Inside-$B_j$).**
*Under the hypotheses of Lemma 6 (for level $j = 1$ or $j \in \{2, \dots, D\}$), let $(\bar a_0, \ell_0) \to \dots \to (\bar a_L, \ell_L)$ be any path in $\mathcal{G}^{(\bar a_0, \ell_0)}$ with $\ell_0 \le \ell_{\max}$ and $\ell_{L-1} \ge 1$.*
1. *(Far-Drop-Free Tracking)* *If no edge $(\bar a_{i-1}, \bar a_i)$ ($1 \le i \le L$) is a Far Drop, then for every $x_0 \in P_0$, there exists $v \in P_L$ with $\mathrm{dist}_G(x_0, v) \le W_j$.*
2. *(Far-Event Bound)* *The total number of Far-Events along $(\bar a_0, \ell_0) \to \dots \to (\bar a_L, \ell_L)$ is at most $M_{\max}$. Moreover, for $m \ge \max(8 d, 4 c_{\max}, 6)$, $F_{\max} \le 2 k_{\max}(3 D + 5)$ and therefore $M_{\max}$ is bounded by a constant depending only on $D, c_{\max}, k_{\max}$ (independent of $r$ and $m$).*
3. *(Stay-Inside-$B_j$)* *If no edge $(\bar a_{i-1}, \bar a_i)$ ($1 \le i \le L$) is a Far-Event, then $P_i \subseteq B_{B_j}^G(P_0)$ for every $0 \le i \le L$.*

*Proof.*
(1) At any step $i \in [1, L - 1]$ with $|E_{\mathcal{G}(\bar z)} \bar a_i| \ge 2$, we have $\ell_i \le \lfloor (\ell_{i-1} - 1) / 2 \rfloor < \ell_{i-1} / 2$. Since $\ell_{L-1} \ge 1$, at most $H_{\max} = \lfloor \log_2(\ell_{\max} + 1) \rfloor$ steps in $[1, L - 1]$ can have in-degree $\ge 2$, hence at most $H_{\max} + 1$ steps in $[1, L]$ have in-degree $\ge 2$. These at most $H_{\max} + 1$ non-cheap steps partition the path into at most $H_{\max} + 2$ cheap (in-degree-$1$) segments. Along each cheap segment, Lemma 6 preserves an anchor within distance $D_j$. Across each non-cheap, non-Far-Drop step $P_{t-1} \to P_t$, every vertex $u \in P_{t-1}$ either stays in $P_t$ (distance $0$) or is dropped inside an $N_R^G$-component $K$ with $S_K = P_t \cap K \neq \emptyset$, so $\mathrm{dist}_G(u, P_t) \le \mathrm{diam}_G(K) < M$. By the triangle inequality, tracking $x_0$ across all segments and steps yields $v \in P_L$ with
$$\mathrm{dist}_G(x_0, v) \le (H_{\max} + 2) D_j + (H_{\max} + 1) M \le (H_{\max} + 2)(D_j + M) = W_j.$$

(2) By Lemma 5(1), every Far Drop has in-degree at least $m - 2 c_{\max} \ge \lfloor m / 2 \rfloor$ (as $m \ge 4 c_{\max}$). Because $\ell_{L-1} \ge 1$, at most $F_{\max} = \lfloor \log_{\lfloor m / 2 \rfloor}(\ell_{\max} + 1) \rfloor$ Far Drops occur in $[1, L - 1]$, and at most $F_{\max} + 1$ in $[1, L]$. These divide $[1, L]$ into at most $F_{\max} + 2$ Far-Drop-free sub-paths. Within any single Far-Drop-free sub-path, suppose Far Adds occur at steps $i_1 < i_2 < \dots < i_s$, introducing vertices $y_1, \dots, y_s$ with $\mathrm{dist}_G(y_b, P_{i_b - 1}) > L_0 = 3 W_j + 1$. For every $1 \le a < b \le s$, applying part (1) from step $i_a$ to step $i_b - 1$ gives a vertex $v \in P_{i_b - 1}$ with $\mathrm{dist}_G(y_a, v) \le W_j$; by the triangle inequality,
$$\mathrm{dist}_G(y_a, y_b) \ge \mathrm{dist}_G(y_b, v) - \mathrm{dist}_G(y_a, v) > (3 W_j + 1) - W_j = 2 W_j + 1.$$
Hence the closed balls $B_{W_j}^G(y_1), \dots, B_{W_j}^G(y_s)$ are pairwise disjoint. Applying part (1) from each $i_a$ to $i_s$ shows $P_{i_s}$ contains at least one vertex in each $B_{W_j}^G(y_a)$ (and $y_s \in B_{W_j}^G(y_s)$ itself). Since $|P_{i_s}| \le c_{\max}$, we get $s \le c_{\max}$. Thus the total number of Far-Events is at most $(F_{\max} + 1) + (F_{\max} + 2) c_{\max} = M_{\max}$. When $m \ge \max(8 d, 4 c_{\max}, 6)$, Lemma 2(1) gives $\ell_{\max} + 1 = (N + 1)^{k_{\max}} \le m^{k_{\max}(3 D + 5)}$, and since $\lfloor m / 2 \rfloor \ge (m - 1) / 2$ satisfies $\lfloor m / 2 \rfloor^2 \ge (m^2 - 2 m + 1) / 4 \ge m$ for all $m \ge 6$, we obtain $\lfloor m / 2 \rfloor^{2 k_{\max}(3 D + 5)} \ge m^{k_{\max}(3 D + 5)} \ge \ell_{\max} + 1$, whence $F_{\max} \le 2 k_{\max}(3 D + 5)$.

(3) Fix $i \in [0, L]$ and $z \in P_i$. If $P_0 = \emptyset$, any first added vertex would be a Far Add ($\mathrm{dist}_G(y, \emptyset) = \infty > L_0$), so $P_i = \emptyset = B_{B_j}^G(\emptyset)$. Assume $P_0 \neq \emptyset$ and pick any $x_0 \in P_0$. Set $S_{\mathrm{step}} := L_0 + 2 W_j + 1 = 5 W_j + 2$. Suppose for contradiction that $\mathrm{dist}_G(z, P_0) > c_{\max} \cdot S_{\mathrm{step}}$. For each $q = 1, \dots, c_{\max}$, let $s_q \in [1, i]$ be the smallest index such that some vertex $w_q \in P_{s_q}$ satisfies $\mathrm{dist}_G(w_q, P_0) > q \cdot S_{\mathrm{step}}$. By minimality of $s_q$, $w_q \in P_{s_q} \setminus P_{s_q - 1}$ and every vertex of $P_{s_q - 1}$ has distance $\le q \cdot S_{\mathrm{step}}$ from $P_0$. Because step $s_q$ is not a Far Add, $\mathrm{dist}_G(w_q, P_{s_q - 1}) \le L_0$, so
$$q \cdot S_{\mathrm{step}} < \mathrm{dist}_G(w_q, P_0) \le q \cdot S_{\mathrm{step}} + L_0 \qquad (1 \le q \le c_{\max}).$$
Then for every $1 \le a < b \le c_{\max}$,
$$\mathrm{dist}_G(w_b, w_a) \ge \mathrm{dist}_G(w_b, P_0) - \mathrm{dist}_G(w_a, P_0) > b S_{\mathrm{step}} - (a S_{\mathrm{step}} + L_0) \ge S_{\mathrm{step}} - L_0 = 2 W_j + 1,$$
and for every $q \ge 1$, $\mathrm{dist}_G(w_q, x_0) \ge \mathrm{dist}_G(w_q, P_0) > S_{\mathrm{step}} > 2 W_j + 1$. Thus the $c_{\max} + 1$ closed balls $B_{W_j}^G(x_0), B_{W_j}^G(w_1), \dots, B_{W_j}^G(w_{c_{\max}})$ are pairwise disjoint. Because the path $0 \to \dots \to i$ has no Far Drops, part (1) guarantees that $P_i$ contains at least one vertex in each of these $c_{\max} + 1$ disjoint balls, contradicting $|P_i| \le c_{\max}$. Hence $\mathrm{dist}_G(z, P_0) \le c_{\max} \cdot S_{\mathrm{step}} = B_j$. $\blacksquare$

---

## 5. Structural-Induction Locality and Proofs of Theorems 1 and 2

**Proposition 1 (Inductive Locality of Plain $\mathrm{LREC}$ on $F_{D, d}(m)$ and $T^*_{D, d}(m)$).**
*Let $\phi \in \mathrm{LREC}[\{E\}]$ be any formula with $D := \mathrm{ldepth}(\phi)$. Let $c_{\max}$ be $1$ plus the total number of structure variable occurrences in $\phi$ (so every subformula and `lrec`-operator uses at most $c_{\max} - 1$ simultaneously active structure variables), let $k_{\max} := \max(1, \max\{|\bar r| : \mathrm{lrec}_{\dots}(\bar w, \bar r) \text{ occurs in } \phi\})$, and set $d := 2 c_{\max} + 3$.*

*Then for every subformula $\psi$ of $\phi$, there exist integers $A_\psi \ge 1$ and $r_\psi \ge 1$ (depending only on $\phi$ and $\psi$, independent of $r$) such that for every integer $r \ge r_\psi$ and $m := (d - 1)^r$, $\psi$ is $R_\psi(m)$-local on $F_{D, d}(m)$ and $R_\psi(m)$-local relative to $z^*$ on $T^*_{D, d}(m)$, where:*
$$R_\psi(m) \le \begin{cases} A_\psi & \text{if } \mathrm{ldepth}(\psi) = 0, \\ A_\psi \cdot m^{\mathrm{ldepth}(\psi) - 1} \cdot r & \text{if } \mathrm{ldepth}(\psi) \ge 1. \end{cases}$$

*Proof.*
We proceed by structural induction on $\psi$, treating $G = F_{D, d}(m)$ (plain locality) and $G = T^*_{D, d}(m)$ (locality relative to $z^*$) simultaneously.
- **Atomic formulas** ($\mathrm{ldepth}(\psi) = 0$): $E(x, y)$, $x = y$, $p = q$, $p \le q$ are $0$-local (take $A_\psi = 1, r_\psi = 1$).
- **Boolean connectives** ($\neg \psi_1$, $\psi_1 \land \psi_2$, $\psi_1 \lor \psi_2$): locality radius is preserved under negation and takes $\max(R_{\psi_1}, R_{\psi_2})$ under $\land, \lor$ (taking $A_\psi = \max(A_{\psi_1}, A_{\psi_2})$ and $r_\psi = \max(r_{\psi_1}, r_{\psi_2})$).
- **Number quantifiers** ($\exists p\,\psi_1$, $\forall p\,\psi_1$): on a fixed structure $G$, the range $N(G) = [0, |V(G)|]$ is fixed, so quantifying over $p$ preserves the exact locality radius $R_{\psi_1}(m)$.
- **Structure quantifiers** ($\exists x\,\psi_1$, $\forall x\,\psi_1$): by Lemma 3 (with $c = 1$), the radius increases from $R_{\psi_1}(m)$ to $3 R_{\psi_1}(m) + 1 \le (3 A_{\psi_1} + 1) \cdot (\text{same } m, r \text{ factor})$.
- **Counting formulas** ($\# \bar u\,\psi_1 = \bar p$, with $c_u$ structure variables in $\bar u$): by Lemma 3, the radius increases from $R_{\psi_1}(m)$ to $3^{c_u}(R_{\psi_1}(m) + 1) \le 3^{c_u}(A_{\psi_1} + 1) \cdot (\text{same } m, r \text{ factor})$.
- **Limited recursion** ($\psi = [\mathrm{lrec}_{\bar u, \bar v, \bar p}\, \phi_E, \phi_C](\bar w, \bar r)$ with $j := \mathrm{ldepth}(\psi) \in \{1, \dots, D\}$):
  By the induction hypothesis, for $r \ge \max(r_{\phi_E}, r_{\phi_C})$, both $\phi_E$ and $\phi_C$ are $R$-local on $G$ (relative to $z^*$ on $T^*$), where
  $$R := \max\bigl(R_{\phi_E}(m), R_{\phi_C}(m)\bigr) \le \begin{cases} A_{\mathrm{in}} & \text{if } j = 1, \\ A_{\mathrm{in}} \cdot m^{j - 2} \cdot r & \text{if } j \ge 2, \end{cases}$$
  for $A_{\mathrm{in}} := \max(A_{\phi_E}, A_{\phi_C})$. Let $c_u := |\bar u_{\mathrm{str}}| \le c_{\max} - 1$, let $\bar z$ enumerate the free variables of $\phi_E, \phi_C$ outside $\tilde u \cup \tilde v \cup \tilde p$, and recall $M = 4 c_{\max} R + 2 c_{\max}$. Choose $r_\psi \ge \max(r_{\phi_E}, r_{\phi_C})$ large enough that for all $r \ge r_\psi$ and $m = (d - 1)^r$:
  1. $m \ge \max(8 d, 4 c_{\max}, 4(r + 2), 6)$;
  2. if $j = 1$, $4 M + 10 = 4(4 c_{\max} A_{\mathrm{in}} + 2 c_{\max}) + 10 < r$;
  3. if $j \ge 2$, $M \le 4 c_{\max} A_{\mathrm{in}} m^{j-2} r + 2 c_{\max} < m^{j-1}$ (which holds for all sufficiently large $r$ because $m = (d - 1)^r$ grows exponentially in $r$ while $r$ is linear).

  Then all hypotheses of Lemmas 6 and 7 hold. Using the exact integer quantities $H_{\max}, F_{\max}, D_j, W_j, L_0, M_{\max}, B_j$ of Section 4.5, define the *macro-depth-$t$ truncated relation* $X^{(t)}_{\bar z} \subseteq V_{\mathcal{G}} \times \mathbb{N}$ for $t \in \{-1, 0, 1, \dots, M_{\max}\}$ by $X^{(-1)}_{\bar z} := \emptyset$ and, for $t \ge 0$ by recursion on $\ell \in \mathbb{N}$:
  $$(\bar a, \ell) \in X^{(t)}_{\bar z} \iff \ell > 0 \;\land\; \Bigl(N^{\mathrm{loc}}_{t}(\bar a, \bar z, \ell) + N^{\mathrm{far}}_{t - 1}(\bar a, \bar z, \ell)\Bigr) \in C_{\bar z}(\bar a),$$
  where, writing $\ell'(\bar b) := \lfloor (\ell - 1) / |E_{\mathcal{G}(\bar z)} \bar b| \rfloor$:
  $$N^{\mathrm{loc}}_t(\bar a, \bar z, \ell) := \Bigl|\bigl\{\bar b \in \bar a E_{\mathcal{G}(\bar z)} \;\big|\; (\bar a, \bar b) \text{ is NOT a Far-Event and } (\bar b, \ell'(\bar b)) \in X^{(t)}_{\bar z}\bigr\}\Bigr|,$$
  $$N^{\mathrm{far}}_{t - 1}(\bar a, \bar z, \ell) := \Bigl|\bigl\{\bar b \in \bar a E_{\mathcal{G}(\bar z)} \;\big|\; (\bar a, \bar b) \text{ IS a Far-Event and } (\bar b, \ell'(\bar b)) \in X^{(t - 1)}_{\bar z}\bigr\}\Bigr|.$$

  **Claim A (Exactness at $t = M_{\max}$).** *For every $\bar a \in V_{\mathcal{G}}$ and $\ell \le \ell_{\max}$, $(\bar a, \ell) \in X^{(M_{\max})}_{\bar z} \iff (\bar a, \ell) \in X_{\bar z}$.*
  *Proof of Claim A.* More generally, for every node $(\bar a_i, \ell_i)$ on a path $(\bar a_0, \ell_0) \to \dots \to (\bar a_i, \ell_i)$ in $\mathcal{G}^{(\bar a_0, \ell_0)}$ that has experienced $e \le M_{\max}$ Far-Events so far, we prove $(\bar a_i, \ell_i) \in X^{(M_{\max} - e)}_{\bar z} \iff (\bar a_i, \ell_i) \in X_{\bar z}$ by induction on $\ell_i$. For $\ell_i = 0$ both sides are $\mathrm{False}$. For $\ell_i \ge 1$, every out-neighbor $\bar b \in \bar a_i E_{\mathcal{G}(\bar z)}$ extends the path to $(\bar b, \ell'(\bar b))$ with $\ell_i \ge 1$; by Lemma 7(2), the extended path has at most $M_{\max}$ Far-Events, so if $(\bar a_i, \bar b)$ is a Far-Event then $e + 1 \le M_{\max}$ (whence $M_{\max} - e - 1 \ge 0$). Since $\ell'(\bar b) < \ell_i$, the induction hypothesis applies to every out-neighbor $\bar b$, establishing the equivalence. Taking $i = 0, e = 0$ gives Claim A.

  **Claim B (Inductive Locality of $X^{(t)}_{\bar z}$).** *Define $\sigma_{\mathrm{deg}} := 3^{c_u}(R + 1)$, $\rho_{-1} := 0$, and for $t = 0, 1, \dots, M_{\max}$:*
  $$\tau_{t - 1} := \max(R, L_0, \sigma_{\mathrm{deg}}, \rho_{t - 1}), \qquad \mu_{t - 1} := 3^{c_u}(\tau_{t - 1} + 1), \qquad \rho_t := B_j + \mu_{t - 1}.$$
  *Then for every $t \in \{-1, 0, \dots, M_{\max}\}$ and every $\ell \in [0, \ell_{\max}]$ (and every fixed assignment to the number components of $\bar a, \bar z$), the predicate $(\bar a, \bar z) \mapsto \mathbf{1}[(\bar a, \ell) \in X^{(t)}_{\bar z}]$ is $\rho_t$-local on $G$ (relative to $z^*$ on $T^*$).*

  *Proof of Claim B.* Base case $t = -1$ is trivial ($X^{(-1)}_{\bar z} = \emptyset$, $\rho_{-1} = 0$). Fix $t \ge 0$ and assume the claim holds for $t - 1$.
  First determine the locality radius of $(\bar u, \bar z) \mapsto N^{\mathrm{far}}_{t - 1}(\bar u, \bar z, \ell_u)$ for any fixed $\ell_u \in [1, \ell_{\max}]$ and fixed number components:
  - "$(\bar u, \bar v) \in E_{\mathcal{G}(\bar z)}$" is $R$-local.
  - "$(\bar u, \bar v)$ is a Far-Event" is $\max(R, L_0)$-local (Far Drop depends only on $N_R^G(\bar u, \bar v, \bar z, [z^*])$; Far Add tests $\mathrm{dist}_G(y, x) \le L_0$, which depends only on $N_{L_0}^G(\bar u, \bar v, \bar z, [z^*])$).
  - By Lemma 3, $|E_{\mathcal{G}(\bar z)} \bar v|$ (and hence $\ell'(\bar v) = \lfloor (\ell_u - 1) / |E_{\mathcal{G}(\bar z)} \bar v| \rfloor$) is $\sigma_{\mathrm{deg}}$-local.
  - By the induction hypothesis on $t - 1$, $(\bar v, \ell'(\bar v)) \in X^{(t - 1)}_{\bar z}$ is $\max(\sigma_{\mathrm{deg}}, \rho_{t - 1})$-local.

  Hence the indicator inside $N^{\mathrm{far}}_{t - 1}(\bar u, \bar z, \ell_u)$ (for each fixed number tuple $\bar v_{\mathrm{num}}$) is $\tau_{t - 1}$-local, so by Lemma 3 summing over $\bar v_{\mathrm{str}} \in V(G)^{c_u}$ (and summing over $\bar v_{\mathrm{num}}$) shows that $(\bar u, \bar z) \mapsto N^{\mathrm{far}}_{t - 1}(\bar u, \bar z, \ell_u)$ is $\mu_{t - 1}$-local!

  Now let $(\bar a, \bar z)$ and $(\bar b, \bar z')$ have the same number components and satisfy
  $$\Phi : \bigl(N_{\rho_t}^G(\bar a, \bar z, [z^*]), \bar a, \bar z, [z^*]\bigr) \xrightarrow{\;\sim\;} \bigl(N_{\rho_t}^G(\bar b, \bar z', [z^*]), \bar b, \bar z', [z^*]\bigr).$$
  Write $U_{\bar a} := B_{B_j}^G(P_{\bar a})$ and $U_{\bar b} := B_{B_j}^G(P_{\bar b})$, where $P_{\bar a} = \mathrm{verts}(\bar a) \cup \mathrm{verts}(\bar z) \;(\cup \{z^*\} \text{ on } T^*)$ and $P_{\bar b} = \Phi(P_{\bar a})$. Since $\rho_t = B_j + \mu_{t-1}$ and $\mu_{t-1} \ge \max(R, L_0, \sigma_{\mathrm{deg}}) + 1$, $\Phi$ maps $U_{\bar a}$ bijectively onto $U_{\bar b}$, and for every $\bar u, \bar v$ with $\mathrm{verts}(\bar u), \mathrm{verts}(\bar v) \subseteq U_{\bar a}$:
  - $B_{\mu_{t-1}}^G(\bar u, \bar z, [z^*]) \subseteq B_{\rho_t}^G(P_{\bar a})$, so $\Phi$ preserves $C_{\bar z}(\bar u) = C_{\bar z'}(\Phi(\bar u))$, $|E_{\mathcal{G}(\bar z)} \bar u| = |E_{\mathcal{G}(\bar z')} \Phi(\bar u)|$, and $N^{\mathrm{far}}_{t-1}(\bar u, \bar z, \ell_u) = N^{\mathrm{far}}_{t-1}(\Phi(\bar u), \bar z', \ell_u)$;
  - $B_R^G(\bar u, \bar v, \bar z, [z^*]) \subseteq B_{\rho_t}^G(P_{\bar a})$ and every shortest path of length $\le L_0$ between vertices in $U_{\bar a}$ lies inside $B_{B_j + L_0}^G(P_{\bar a}) \subseteq B_{\rho_t}^G(P_{\bar a})$, so $(\bar u, \bar v) \in E_{\mathcal{G}(\bar z)} \iff (\Phi(\bar u), \Phi(\bar v)) \in E_{\mathcal{G}(\bar z')}$, and $(\bar u, \bar v)$ is a Far-Event iff $(\Phi(\bar u), \Phi(\bar v))$ is a Far-Event.

  We now prove by inner induction on $\ell_u \in [0, \ell]$ that for every node $(\bar u, \ell_u)$ reachable from $(\bar a, \ell)$ in $\mathcal{G}^{(\bar a, \ell)}$ via a Far-Event-Free path (with $\ell_u \ge 0$, and with the predecessor budget $\ge 1$ if $\ell_u = 0$):
  1. $\mathrm{verts}(\bar u) \subseteq U_{\bar a}$ and $(\Phi(\bar u), \ell_u)$ is reachable from $(\bar b, \ell)$ via the $\Phi$-image Far-Event-Free path in $\mathcal{G}^{(\bar b, \ell)}$ with identical intermediate budgets; and
  2. $(\bar u, \ell_u) \in X^{(t)}_{\bar z} \iff (\Phi(\bar u), \ell_u) \in X^{(t)}_{\bar z'}$.

  Indeed, (1) follows immediately from Lemma 7(3) (Stay-Inside-$B_j$) and in-degree preservation by $\Phi$. For (2), if $\ell_u = 0$ both sides are $\mathrm{False}$. For $\ell_u \ge 1$:
  - Every non-Far-Event out-neighbor $\bar v \in \bar u E_{\mathcal{G}(\bar z)}$ extends the Far-Event-Free path from $(\bar a, \ell)$ with predecessor budget $\ell_u \ge 1$, so by Lemma 7(3) $\mathrm{verts}(\bar v) \subseteq U_{\bar a}$; symmetrically, every non-Far-Event out-neighbor $\bar v' \in \Phi(\bar u) E_{\mathcal{G}(\bar z')}$ satisfies $\mathrm{verts}(\bar v') \subseteq U_{\bar b}$, hence $\bar v' = \Phi(\bar v)$ for a unique non-Far-Event out-neighbor $\bar v \in \bar u E_{\mathcal{G}(\bar z)}$. Thus $\Phi$ induces a bijection between the non-Far-Event out-neighbors of $\bar u$ and those of $\Phi(\bar u)$, preserving in-degrees and hence child budgets $\ell'(\bar v) < \ell_u$. By the inner induction hypothesis on $\ell'(\bar v) < \ell_u$, we obtain $N^{\mathrm{loc}}_t(\bar u, \bar z, \ell_u) = N^{\mathrm{loc}}_t(\Phi(\bar u), \bar z', \ell_u)$.
  - As shown above, $N^{\mathrm{far}}_{t-1}(\bar u, \bar z, \ell_u) = N^{\mathrm{far}}_{t-1}(\Phi(\bar u), \bar z', \ell_u)$ and $C_{\bar z}(\bar u) = C_{\bar z'}(\Phi(\bar u))$.

  Hence $(\bar u, \ell_u) \in X^{(t)}_{\bar z} \iff (\Phi(\bar u), \ell_u) \in X^{(t)}_{\bar z'}$. Setting $\bar u = \bar a, \ell_u = \ell$ completes Claim B.

  Finally, bound $\rho_{M_{\max}}$ asymptotically in $m$ and $r$ (for $r \ge r_\psi$):
  - By Lemma 2(1), $\ell_{\max} + 1 = (N + 1)^{k_{\max}} \le m^{k_{\max}(3 D + 5)} = (d - 1)^{k_{\max}(3 D + 5) r}$, so $H_{\max} = \lfloor \log_2(\ell_{\max} + 1) \rfloor \le C_H \cdot r$ where $C_H := k_{\max}(3 D + 5) \lceil \log_2(d - 1) \rceil$.
  - By Lemma 7(2), $F_{\max} \le 2 k_{\max}(3 D + 5)$, so $M_{\max} = (F_{\max} + 1) + (F_{\max} + 2) c_{\max}$ is bounded by a constant $M^* := (2 k_{\max}(3 D + 5) + 1) + (2 k_{\max}(3 D + 5) + 2) c_{\max}$ independent of $r$ and $m$.
  - For $j = 1$: $D_1, M, \sigma_{\mathrm{deg}}$ are constants independent of $r$, so $W_1 = (H_{\max} + 2)(D_1 + M) = O_\psi(r)$, $L_0 = O_\psi(r)$, and $B_1 = O_\psi(r)$.
  - For $j \ge 2$: $D_j = 2 m^{j-1}$, $M < m^{j-1}$, and $\sigma_{\mathrm{deg}} = 3^{c_u}(R + 1) = O_\psi(m^{j-2} r) = O_\psi(m^{j-1})$, so $W_j = O_\psi(m^{j-1} r)$, $L_0 = O_\psi(m^{j-1} r)$, and $B_j = O_\psi(m^{j-1} r)$.
  - Iterating the affine recurrence $\rho_t = B_j + 3^{c_u}(\max(R, L_0, \sigma_{\mathrm{deg}}, \rho_{t-1}) + 1)$ at most $M^*$ (a constant!) times multiplies the driving scale $\max(R, L_0, \sigma_{\mathrm{deg}}, B_j)$ by at most a constant $(3^{c_u} + 1)^{M^* + 2}$.

  Therefore there is a constant $A_\psi \ge 1$ (independent of $r$ and $m$) such that $\rho_{M_{\max}} \le A_\psi \cdot m^{j - 1} \cdot r$ for all $r \ge r_\psi$. By Claim A and Claim B (and substituting $\bar w$ for $\bar u$, which only restricts an isomorphism on $N_{\rho_{M_{\max}}}^G(\mathrm{free}_{\mathrm{str}}(\psi), [z^*])$), $\psi$ is $\rho_{M_{\max}}$-local on $F_{D, d}(m)$ and relative to $z^*$ on $T^*_{D, d}(m)$. This completes the structural induction. $\blacksquare$

---

### Proof of Theorem 1 (Undirected Forests)

Suppose for contradiction that $\phi(x, y) \in \mathrm{LREC}[\{E\}]$ defines reachability on all finite undirected forests. Let $D := \mathrm{ldepth}(\phi)$ and let $d, A_\phi, r_\phi$ be given by Proposition 1. Choose $r \ge r_\phi$ sufficiently large that, with $m := (d - 1)^r$,
$$2 R_\phi(m) + 1 \le 2 A_\phi m^{\max(D - 1, 0)} r + 1 < m^{D + 1}$$
(which holds for all large $r$ since $m = (d - 1)^r$ grows exponentially in $r$, so $m^{D + 1} / (m^{\max(D - 1, 0)} r) \ge m / r \to \infty$!). Consider the forest $F := F_{D, d}(m)$ with $m \ge 2$ copies $T^{(1)}, \dots, T^{(m)}$ of $T_{D, d}(m)$, and pick:
$$x := \iota^{(1)}(v_0) \in T^{(1)}, \qquad y_1 := \iota^{(1)}(v_m) \in T^{(1)}, \qquad y_2 := \iota^{(2)}(v_m) \in T^{(2)}.$$
By Lemma 2(2), $\mathrm{dist}_F(x, y_1) = m^{D + 1} > 2 R_\phi(m) + 1$, and $\mathrm{dist}_F(x, y_2) = \infty > 2 R_\phi(m) + 1$. Thus in both pairs $(x, y_1)$ and $(x, y_2)$, the $R_\phi(m)$-balls around the two vertices are disjoint with no crossing edges, and $(N_{R_\phi(m)}^F(y_1), y_1) \cong (N_{R_\phi(m)}^F(y_2), y_2)$ via the canonical isomorphism $T^{(1)} \xrightarrow{\sim} T^{(2)}$. Therefore
$$(N_{R_\phi(m)}^F(x, y_1), x, y_1) \cong (N_{R_\phi(m)}^F(x, y_2), x, y_2).$$
By Proposition 1, $F \models \phi[x, y_1] \iff F \models \phi[x, y_2]$. Yet $x$ and $y_1$ lie in the same connected component $T^{(1)}$ whereas $x$ and $y_2$ lie in distinct components—contradiction! $\blacksquare$

---

### Proof of Theorem 2 (Connected Undirected Trees)

Suppose for contradiction that a plain $\mathrm{LREC}[\{E\}]$-formula $\phi(x, y, z)$ defines one of the four ternary queries on all finite connected undirected trees. Let $D := \mathrm{ldepth}(\phi)$ and let $d, A_\phi, r_\phi$ be given by Proposition 1. Choose $r \ge r_\phi$ large enough that, with $m := (d - 1)^r \ge 6$:
$$2 R_\phi(m) + 2 < \lfloor m / 3 \rfloor \cdot m^D \qquad \text{and (if } D \ge 1\text{)}\quad R_\phi(m) + 1 < m^D$$
(both hold for all large $r$ because $R_\phi(m) \le A_\phi m^{D-1} r$ for $D \ge 1$ and $R_\phi(m) \le A_\phi$ for $D = 0$, while $m / r \to \infty$). Consider the **connected** undirected tree $T^* := T^*_{D, d}(m)$ with apex $z^*$.

1. **Cut-vertex reachability $\mathrm{Reach}_{T \setminus \{z\}}(x, y)$ and ternary betweenness $\mathrm{Between}(x, z, y)$:**
   Set $z := z^*$, $x := \iota^{(1)}(v_{\lfloor m/3 \rfloor})$, $y_1 := \iota^{(1)}(v_m)$, and $y_2 := \iota^{(2)}(v_m)$. By Lemma 2(2),
   - $\mathrm{dist}_{T^*}(z^*, x) = 1 + \lfloor m/3 \rfloor m^D > 2 R_\phi(m) + 1$;
   - $\mathrm{dist}_{T^*}(z^*, y_1) = \mathrm{dist}_{T^*}(z^*, y_2) = 1 + m^{D + 1} > 2 R_\phi(m) + 1$;
   - $\mathrm{dist}_{T^*}(x, y_1) = (m - \lfloor m/3 \rfloor) m^D \ge \lfloor m/3 \rfloor m^D > 2 R_\phi(m) + 1$;
   - $\mathrm{dist}_{T^*}(x, y_2) = 2 + (\lfloor m/3 \rfloor + m) m^D > 2 R_\phi(m) + 1$.

   Hence all three balls $N_{R_\phi(m)}^{T^*}(z^*)$, $N_{R_\phi(m)}^{T^*}(x)$, and $N_{R_\phi(m)}^{T^*}(y_q)$ ($q \in \{1, 2\}$) are pairwise disjoint with no crossing edges. Since $(N_{R_\phi(m)}^{T^*}(y_1), y_1) \cong (N_{R_\phi(m)}^{T^*}(y_2), y_2)$ via $T^{(1)} \xrightarrow{\sim} T^{(2)}$, we have
   $$(N_{R_\phi(m)}^{T^*}(x, y_1, z^*), x, y_1, z^*) \cong (N_{R_\phi(m)}^{T^*}(x, y_2, z^*), x, y_2, z^*).$$
   By Proposition 1, $T^* \models \phi[x, y_1, z^*] \iff T^* \models \phi[x, y_2, z^*]$. Yet $x$ and $y_1$ lie in the same component of $T^* \setminus \{z^*\}$ (so $z^*$ is NOT on the path between $x$ and $y_1$), whereas $x$ and $y_2$ lie in different components of $T^* \setminus \{z^*\}$ (so $z^*$ IS on the path between $x$ and $y_2$)—contradiction for both $\mathrm{Reach}_{T \setminus \{z\}}$ and $\mathrm{Between}$!

2. **Root-orientation $\mathrm{Parent}_z(x, y)$ and rooted ancestor $\mathrm{Anc}_z(x, y)$:**
   Set $z := z^*$, $x := \iota^{(1)}(v_{\lfloor m/3 \rfloor})$, let $y_{\mathrm{left}}$ be the unique neighbor of $x$ on the path from $x$ toward $z^*$, and let $y_{\mathrm{right}}$ be the unique neighbor of $x$ on the path from $x$ toward $\iota^{(1)}(v_m)$.
   - Since $\mathrm{dist}_{T^*}(z^*, x) = 1 + \lfloor m/3 \rfloor m^D > 2 R_\phi(m) + 2$, we have $\mathrm{dist}_{T^*}(z^*, \{x, y_{\mathrm{left}}, y_{\mathrm{right}}\}) > 2 R_\phi(m) + 1$, so $N_{R_\phi(m)}^{T^*}(z^*)$ is disjoint from and has no edges to $N_{R_\phi(m)}^{T^*}(x, y_{\mathrm{left}})$ and $N_{R_\phi(m)}^{T^*}(x, y_{\mathrm{right}})$.
   - Notice $N_{R_\phi(m)}^{T^*}(x, y_{\mathrm{left}}) \subseteq B_{R_\phi(m) + 1}^{T^*}(x)$ and $N_{R_\phi(m)}^{T^*}(x, y_{\mathrm{right}}) \subseteq B_{R_\phi(m) + 1}^{T^*}(x)$. By Lemma 1(3), the two branches $T_{x \to y_{\mathrm{left}}}$ and $T_{x \to y_{\mathrm{right}}}$ satisfy $\mathcal{I}(m^D)$ if $D \ge 1$ (with $R_\phi(m) + 1 < m^D$) and $\mathcal{I}(\lfloor m/3 \rfloor)$ if $D = 0$ (with $R_\phi(m) + 1 < \lfloor m/3 \rfloor$). Swapping the truncated branches $T_{x \to y_{\mathrm{left}}}^{\le R_\phi(m) + 1}$ and $T_{x \to y_{\mathrm{right}}}^{\le R_\phi(m) + 1}$ while fixing $x$, all other branches of $x$, and $N_{R_\phi(m)}^{T^*}(z^*)$ yields
   $$(N_{R_\phi(m)}^{T^*}(y_{\mathrm{left}}, x, z^*), y_{\mathrm{left}}, x, z^*) \cong (N_{R_\phi(m)}^{T^*}(y_{\mathrm{right}}, x, z^*), y_{\mathrm{right}}, x, z^*).$$
   By Proposition 1, $T^* \models \phi[y_{\mathrm{left}}, x, z^*] \iff T^* \models \phi[y_{\mathrm{right}}, x, z^*]$. Yet when $T^*$ is rooted at $z^*$, $y_{\mathrm{left}}$ IS the parent (and an ancestor) of $x$, whereas $y_{\mathrm{right}}$ is a child (neither parent nor ancestor) of $x$—contradiction for both $\mathrm{Parent}_z$ and $\mathrm{Anc}_z$!

   *(Alternative reduction check: if $\mathrm{Parent}_z(x, y)$ were expressible in plain $\mathrm{LREC}$, then since every vertex $y \neq z$ has in-degree $1$ in $\mathrm{Parent}_z$, the depth-$1$ $\mathrm{lrec}$ formula with $\phi_E(u, v) := \mathrm{Parent}_z(u, v)$, $\phi_C(u, p) := (u = y) \lor (p \ge 1)$, and budget $\ell = |V(T)|$ would define $\mathrm{Anc}_z(x, y)$, which in turn defines $\mathrm{Reach}_{T \setminus \{z\}}(x, y) \equiv \exists w\,(E(z, w) \land \mathrm{Anc}_z(w, x) \land \mathrm{Anc}_z(w, y))$—again contradicting Part 1.)* $\blacksquare$

---

## 6. Exact Mechanical Verification

The self-contained pure-stdlib Python verifier [verify.py](verify.py) (zero float literals, zero `float()` calls, zero `ast.Div` `/` operators, verified via self-AST audit and executed under `.venv/bin/python -W error -u targets/grohe-1212.6567-lrec-reachability/verify.py`) mechanically verifies:

1. **Suite 0 (AST Audit):** Zero non-integer numeric literals, zero `float()`/`complex()` calls, zero `/` (`ast.Div`) operators.
2. **Suite 1 (Tree Hierarchy, Lemmas 1–2):** Exact construction of $T_{D, d}(m)$, $F_{D, d}(m)$, and $T^*_{D, d}(m)$ across four parameter profiles $(d, r, D) \in \{(3, 2, 1), (4, 1, 2), (3, 1, 3), (5, 1, 1)\}$; verifies tree connectivity, exact degree spectra, vertex count bound $(4 d m^2)^{D+1}$, exact spine distances $|b-a|m^D$ and $m^{D+1}$, exact leaf distances ($r$, $r+1$, $r+2$, $r+3$), exact $\mathcal{I}(m^{j-1})$ branch symmetry at every $w \in \mathcal{H}_j$ and at $\iota^{(i)}(v_0)$ in $T^*_{D, d}(m)$, and exact closed-cell diameters $\le m^{j-1} + 2 h_{j-1}$ for every open cell.
3. **Suite 2 (Lemma 3 — Summation-Locality):** Exhaustively verifies 1-variable summation-locality (radius $3\sigma + 1$) for $\sigma \in \{0, 1, 2\}$ on a $28$-vertex forest and 2-variable summation-locality (radius $3^2(\sigma + 1)$) on a $14$-vertex forest for arbitrary $\sigma$-local integer functions.
4. **Suite 3 (Lemma 4 — Subtree-Merge $M$-Span-Closure Bound):** Verifies the star-graph example where naive $2 M$-clustering fails while the subtree-merge closure $U^*(P)$ captures $\mathrm{cl}_M(P)$, verifies $\min_{v \in P} \mathrm{dist}(x, v) \le (|P| - 1) M$ and $\mathrm{diam}(T') \le 2(|P \cap T'| - 1) M$, and exhaustively BFS-verifies $\mathrm{cl}_M(P_{\mathrm{old}}) \subseteq \mathrm{cl}_M(P_{\mathrm{new}})$ under simultaneous multi-pebble additions and multi-pebble $M$-span deletions.
5. **Suite 4 (Lemmas 5–6 — Branch-Swap Isomorphism $\Psi$):** Explicitly constructs $\Psi$ on connected $T^*_{1, 7}(6)$ ($c_{\max} = 2, d = 7$) at both $\iota^{(0)}(v_0)$ (degree $d + 1 = 8$) and an interior $\mathcal{H}_2$ vertex (degree $d = 7$) with simultaneous multi-pebble drops and an unrelated component $K'$ inside the same branch $T_{w^* \to u_1}$, verifying exact bijection and preservation of all edges and non-edges on $N_R(P_{\mathrm{old}} \cup P_{\mathrm{new}})$.
6. **Suite 5 (Exact Plain-$\mathrm{LREC}$ Semantics Evaluator):** Implements the verbatim Grohe–Grußien–Hernich–Laubner Section 3 semantics (`(l - 1) // |Eb|`) on $T_{1, 3}(4)$ and $T^*_{1, 3}(4)$, confirming depth-$1$ exponential budget collapse vs. depth-$2$ linear-budget traversal after symmetric depth-$1$ bush pruning.
7. **Suite 6 (Exact Integer Arithmetic Audit of Proposition 1, Lemma 7, and Theorems 1–2):** Verifies strictly in exact arbitrary-precision integer arithmetic that all required inequalities ($m \ge 4 c_{\max}$, $m \ge 4(r + 2)$, $4 M_1 + 10 < r$, $M_j < m^{j-1}$, $2 R_{\mathrm{final}} + 2 < \lfloor m/3 \rfloor m^D$, $2 R_{\mathrm{final}} + 1 < m^{D+1}$, and $R_{\mathrm{final}} + 1 < m^D$ for $D \ge 1$) hold simultaneously for concrete profiles $D \in \{0, 1, 2, 3\}$.

*Verification status note:* This is a written mathematical proof with mechanical verification of its constructions, combinatorial lemmas, exact $\mathrm{LREC}$ semantics examples, and parameter-hierarchy inequalities (`verify.py`); it has not undergone external peer review.
