# Proof: Explicit Dichotomy Theorem for Non-Homogeneous Co-Boolean CSPs

**Source:** Florian Richoux, *Complexity of Homogeneous Co-Boolean Constraint Satisfaction Problems*, `arXiv:1011.4744v1` (2010), Section 4 (lines 591–595).

## 1. Setup and Reduction to Core with Constants

Let $D$ be a finite domain, and let $F$ be a finite set of **co-Boolean** unary functions $f : D \to D$, meaning $|\mathrm{im}(f)| = 2$ for every $f \in F$ (not required to share the same 2-element range). Let $\mathrm{graph}\; f = \{(x, f(x)) : x \in D\}$ and $\mathrm{graph}\; F = \{\mathrm{graph}\; f : f \in F\}$.

**Lemma 1 (Core reduction preserves co-Booleanness).** There exists a subset $D' \subseteq D$ and a finite set $G_0$ of co-Boolean unary functions $f : D' \to D'$ such that $\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'}$ is a core and
$$\mathrm{CSP}(\mathrm{graph}\; F) \equiv_p \mathrm{CSP}(\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'}),$$
where $\mathrm{cst}_{D'}$ is the set of all unary constant functions on $D'$.

*Proof.* By Theorems 4.4 and 4.7 of Bulatov–Jeavons–Krokhin (2005) (`BJK05`, cited as Lemmas `lemma:coregraph` and `lem:corecst` in `arXiv:1011.4744v1`), pick a unary polymorphism $p \in \mathrm{Pol}(\mathrm{graph}\; F)$ of minimum range $D' = p(D)$. For each $f \in F$ and $x \in D$, $(x, f(x)) \in \mathrm{graph}\; f$ implies $(p(x), p(f(x))) \in \mathrm{graph}\; f$, so $p(f(x)) = f(p(x))$. Hence $f(D') = f(p(D)) = p(f(D)) \subseteq D'$, so $f|_{D'} : D' \to D'$ is well-defined and satisfies $|f(D')| \le |f(D)| = 2$. Discard functions with $|f(D')| = 1$ (these are constants in $\mathrm{cst}_{D'}$), leaving a set $G_0$ of co-Boolean functions on $D'$. (Also check: adding constants makes the language a core and does not change complexity up to polynomial-time equivalence by `BJK05` Theorem 4.7; note equality constraints are standard in $\mathrm{CSP}$ and also allow writing $x = c$ directly.) $\blacksquare$

If $G_0 = \emptyset$ (or $|D'| \le 1$), then $\mathrm{CSP}(\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'})$ consists solely of constant and equality constraints and is trivially in $\mathsf{P}$. Assume henceforth $G_0 = \{f_1, \dots, f_k\}$ with $k \ge 1$ and $|D'| \ge 2$. Write $B_i = \mathrm{im}(f_i) \subseteq D'$ (so $|B_i| = 2$), and let $\mathcal{B} = \{B_1, \dots, B_k\}$ be the set of distinct 2-element codomains.

---

## 2. Polynomial-Time Equivalence with a Multi-Sorted Boolean CSP

Define the **codomain bijection graph** $\Gamma = (\mathcal{B}, E_\Gamma)$, where an undirected edge $\{B, B'\}$ (possibly a self-loop $B = B'$) is placed for each $h \in G_0$ with $\mathrm{im}(h) = B'$ such that $h|_B : B \to B'$ is a bijection, labeled by the bijection $\beta_{h, B} = h|_B$.

Let $\mathcal{C}_1, \dots, \mathcal{C}_s$ be the connected components of $\Gamma$. For each component $\mathcal{C}_r$ ($1 \le r \le s$), choose a representative $B_r^* \in \mathcal{C}_r$ and a bijection $\tau_{B_r^*} : B_r^* \xrightarrow{\sim} \{0, 1\}$. Using a spanning tree $T_r$ of $\mathcal{C}_r$, extend this uniquely to bijections $\tau_B : B \xrightarrow{\sim} \{0, 1\}$ for all $B \in \mathcal{C}_r$ so that every tree edge $\{B, B'\} \in T_r$ satisfies $\tau_{B'} \circ \beta_{h, B} \circ \tau_B^{-1} = \mathrm{id}_{\{0, 1\}}$. For every non-tree edge (or self-loop) $e$ labeled $\beta_{h, B} : B \to B'$ in $\mathcal{C}_r$, the conjugated map $\tau_{B'} \circ \beta_{h, B} \circ \tau_B^{-1}$ is either $\mathrm{id}_{\{0, 1\}}$ (positive) or the swap $\neg : x \mapsto 1 - x$ (negative). Let $N_{\mathrm{neg}} \subseteq \{1, \dots, s\}$ be the set of components $\mathcal{C}_r$ that contain at least one negative edge.

Define the **$k$-ary multi-sorted Boolean relation**
$$R = \bigl\{ \bigl(\tau_{B_1}(f_1(d)), \dots, \tau_{B_k}(f_k(d))\bigr) \;\big|\; d \in D' \bigr\} \subseteq \{0, 1\}^k,$$
where coordinate $i \in \{1, \dots, k\}$ has **sort** $\sigma(i) = r$ for the unique $r$ with $B_i \in \mathcal{C}_r$. Let $\mathcal{M}(G_0)$ be the multi-sorted Boolean constraint language on sorts $S_1, \dots, S_s$ (each domain $\{0, 1\}$) consisting of:
- the relation $R$ (with coordinate $i$ typed as sort $\sigma(i)$),
- the unary constant relations $C_0^{(r)} = \{0\}$ and $C_1^{(r)} = \{1\}$ on each sort $S_r$, and
- the binary negation relation $\mathrm{NEQ}^{(r)} = \{(0, 1), (1, 0)\}$ on each sort $S_r$ with $r \in N_{\mathrm{neg}}$.
(As usual in CSPs, equality $x = y$ between variables of the same sort is permitted.)

**Theorem 1.** $\mathrm{CSP}(\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'}) \equiv_p \mathrm{CSP}(\mathcal{M}(G_0))$.

*Proof.*
**($\mathcal{M}(G_0) \le_p \mathrm{CSP}(\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'})$):**
We encode each variable $y$ of sort $S_r$ by a variable $\hat{y}$ restricted to $B_r^*$, and show that every relation of $\mathcal{M}(G_0)$ is pp-definable in $\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'}$ (with constants written as $\mathrm{cst}_d(z) = z$):
- For each $B \in \mathcal{C}_r$, the bijection $\tau_B^{-1} \circ \tau_{B_r^*} : B_r^* \to B$ is realized by composing the tree-edge bijections $\mathrm{graph}(h_t|_{B_t})$ along the path in $T_r$ from $B_r^*$ to $B$; each single edge $\mathrm{graph}(h|_{B}) = \{(a, h(a)) : a \in B\}$ is pp-defined by $\exists u\, (f(u) = x \land h(x) = y)$ where $\mathrm{im}(f) = B$ (since $f(u) = x$ forces $x \in B$).
- The relation $R(y_1, \dots, y_k)$ is pp-defined by $\exists x\, \bigwedge_{i=1}^k (f_i(x) = \tilde{y}_i)$, where $\tilde{y}_i \in B_i$ is linked to $\hat{y}_i \in B_{\sigma(i)}^*$ via the bijection chain above.
- Constants $C_b^{(r)}(y)$ ($b \in \{0, 1\}$) are pp-defined by $\mathrm{cst}_d(\hat{y}) = \hat{y}$ where $d = \tau_{B_r^*}^{-1}(b)$.
- For $r \in N_{\mathrm{neg}}$, a negative edge $e$ labeled $\beta_{h, B} : B \to B'$ gives $\mathrm{NEQ}^{(r)}(y, y')$ by linking $\hat{y} \in B_r^*$ to $x \in B$, applying $h(x) = x'$, and linking $x' \in B'$ back to $\hat{y}' \in B_r^*$.
(Note that if an instance uses the same equality relation on sort $S_r$, it is simply variable identification.) Hence $\mathrm{CSP}(\mathcal{M}(G_0)) \le_p \mathrm{CSP}(\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'})$.

**($\mathrm{CSP}(\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'}) \le_p \mathcal{M}(G_0)$):**
Given an instance $\mathcal{I}$ over variables $V$ with constraints of the form $x = d$ ($d \in D'$), $x = y$, and $f_i(x) = y$ ($f_i \in G_0$):
1. Merge equated variables $x = y$ (keeping all constraints; reject if conflicting constants).
2. Repeatedly perform **domain-intersection / constant propagation**:
   - Track for each non-terminal variable $v$ the set of outputs $O(v) = \{B_i : \text{some constraint } f_i(u) = v \text{ appears}\}$.
   - If $v$ is fixed to a constant $d \in D'$: remove $v$; for each self-constraint $f_i(v) = v$, reject if $f_i(d) \neq d$ and otherwise drop it; for each $f_i(v) = w$ ($w \neq v$), if $w$ is a terminal constant leaf $c_{j, d'}$ reject if $f_i(d) \neq d'$ (else drop it), otherwise assert $w = f_i(d)$; for each $f_i(u) = v$ ($u \neq v$), if $d \notin B_i$ reject, otherwise replace $f_i(u) = v$ by $f_i(u) = c_{i,d}$ where $c_{i,d}$ is a fresh **terminal constant leaf** fixed to $d$ (terminal leaves are never re-processed by this rule, and map in $\mathcal{M}(G_0)$ to a sort-$\sigma(i)$ variable constrained by $C_{\tau_{B_i}(d)}^{(\sigma(i))}$).
   - If $|O(v)| \ge 2$: let $I_v = \bigcap_{B \in O(v)} B$. Since distinct 2-element sets intersect in at most $1$ element, $|I_v| \le 1$. If $I_v = \emptyset$, reject; if $I_v = \{d\}$, fix $v = d$ and continue propagating.
   - If $|O(v)| = 1$ (say $O(v) = \{B\}$) and some constraint $h(v) = w$ uses $v$ as input: if $h|_B$ is **constant** (say $h(B) = \{d\}$), drop $h(v) = w$; if $w$ is a terminal constant leaf $c_{j, d'}$, reject if $d \neq d'$ and otherwise continue; if $w$ is non-terminal, fix $w = d$ (checking $d \in B$ if $w = v$) and continue propagating.
   - If a non-terminal variable $v$ has no remaining input or output constraints, remove it (unconstrained over nonempty $D'$).
   Because each propagation step either rejects, fixes a non-terminal variable (at most $|V|$ times), or eliminates a constraint (at most $|\mathcal{I}|$ times, as terminal leaves are never re-processed), this loop terminates in polynomial time ($\le |V| + |\mathcal{I}|$ steps).
3. Upon termination, the remaining non-terminal variables partition into two disjoint sets:
   - **Boolean variables $Y$:** variables $v$ with $|O(v)| = 1$ (say $O(v) = \{B_v\}$). Every input constraint $h(v) = w$ on $v \in Y$ (where $w$ is either in $Y$ or a terminal constant leaf $c_{h, d'}$ with $d' \in B_h$) is a **bijection** $h|_{B_v} : B_v \to B_h$, hence represents an edge of $\Gamma$ in component $\mathcal{C}_r$ ($B_v \in \mathcal{C}_r$), which translates to either $z_v = z_w$ (positive edge) or $\mathrm{NEQ}^{(r)}(z_v, z_w)$ (negative edge, so $r \in N_{\mathrm{neg}}$) between sort-$S_r$ variables $z_v, z_w$ representing $\tau_{B_v}(v)$ and $\tau_{B_h}(w)$ (with $C_{\tau_{B_h}(d')}^{(r)}(z_w)$ if $w = c_{h, d'}$).
   - **Domain variables $X$:** variables $u$ with $O(u) = \emptyset$. Every constraint mentioning $u \in X$ has the form $f_i(u) = y$ where $y$ is either in $Y$ (mapped to $z_y$ of sort $\sigma(i)$) or a fixed constant $d \in B_i$ (mapped to a constant variable $z$ with $C_{\tau_{B_i}(d)}^{(\sigma(i))}(z)$). For each $u \in X$, if some $f_i \in G_0$ does not appear on $u$, introduce a fresh unconstrained existential variable $z_{u,i}$ of sort $\sigma(i)$; if $f_i$ appears multiple times ($f_i(u) = y$ and $f_i(u) = y'$), identify $z_y$ with $z_{y'}$ (or keep one and equate with equality). Impose the single constraint $R(z_{u,1}, \dots, z_{u,k})$ for each $u \in X$.
4. Clearly the resulting $\mathcal{M}(G_0)$-instance has polynomial size and is satisfiable **if and only if** $\mathcal{I}$ is satisfiable: any solution of $\mathcal{I}$ maps via $v \mapsto \tau_{B_v}(v)$ to a solution of the $\mathcal{M}(G_0)$-instance, and conversely any solution of the $\mathcal{M}(G_0)$-instance assigns $v = \tau_{B_v}^{-1}(z_v) \in B_v$ for $v \in Y$ and chooses for each $u \in X$ any witness $d_u \in D'$ with $(\tau_{B_1}(f_1(d_u)), \dots, \tau_{B_k}(f_k(d_u))) = (z_{u,1}, \dots, z_{u,k}) \in R$ (such $d_u$ exists by definition of $R$). *(Check edge case: if two constraints $f_i(u) = y$ and $f_i(u) = y'$ occurred with $y, y'$ both constants $d \neq d'$, we already equate them and reject during step 1/3.)* $\blacksquare$

---

## 3. Explicit `3-WNU` Dichotomy Theorem

A **multi-sorted polymorphism** of $\mathcal{M}(G_0)$ of arity $t$ is a tuple $\mathbf{p} = (p_1, \dots, p_s)$ of operations $p_r : \{0, 1\}^t \to \{0, 1\}$ such that:
1. each $p_r$ is **idempotent** ($p_r(0,\dots,0) = 0$ and $p_r(1,\dots,1) = 1$, forced by $C_0^{(r)}, C_1^{(r)}$),
2. for each $r \in N_{\mathrm{neg}}$, $p_r$ is **self-dual** ($p_r(1 - x_1, \dots, 1 - x_t) = 1 - p_r(x_1, \dots, x_t)$, forced by $\mathrm{NEQ}^{(r)}$), and
3. for any $a^{(1)}, \dots, a^{(t)} \in R$, the tuple $b$ with $b[i] = p_{\sigma(i)}(a^{(1)}[i], \dots, a^{(t)}[i])$ belongs to $R$.

Let $\mathrm{Pol}(\mathcal{M}(G_0))$ be the multi-sorted clone of all multi-sorted polymorphisms of $\mathcal{M}(G_0)$. Note that the **four** idempotent Boolean ternary weak near-unanimity (`3-WNU`) operations (satisfying $w(a,a,b) = w(a,b,a) = w(b,a,a)$ for all $a, b \in \{0,1\}$) are:
$$\land_3(x,y,z) = x \land y \land z, \quad \lor_3(x,y,z) = x \lor y \lor z, \quad \mathrm{maj}_3(x,y,z), \quad \mathrm{xor}_3(x,y,z) = x \oplus y \oplus z.$$
(Indeed, any idempotent symmetric-on-2-1 Boolean ternary operation is uniquely determined by $(w(0,0,1), w(0,1,1)) \in \{0,1\}^2$, yielding exactly these four operations.) We call a tuple $\mathbf{w} = (w_1, \dots, w_s) \in \{\land_3, \lor_3, \mathrm{maj}_3, \mathrm{xor}_3\}^s$ a **Boolean `3-WNU`**.

### Lemma 2 (Non-Projection on Every Sort $\implies$ Boolean `3-WNU`)
Let $\mathcal{C} = \mathrm{Pol}(\mathcal{M}(G_0))$, and for each sort $r \in \{1, \dots, s\}$ let $\mathcal{C}_r = \{q_r : \mathbf{q} \in \mathcal{C}\}$ be the idempotent Boolean clone induced on sort $S_r$. If $\mathcal{C}_r \neq I_2$ (the projection clone) for every $r \in \{1, \dots, s\}$, then $\mathcal{C}$ contains a Boolean `3-WNU` tuple $\mathbf{w} \in \{\land_3, \lor_3, \mathrm{maj}_3, \mathrm{xor}_3\}^s$.

*Proof.* First classify every idempotent Boolean clone $\mathcal{C}_r \neq I_2$:
- If $\mathcal{C}_r$ contains a **non-self-dual** $t$-ary operation $f$, pick $a \in \{0, 1\}^t$ with $f(\bar{a}) = f(a)$ (where $\bar{a} = (1 - a_1, \dots, 1 - a_t)$; by idempotency $a \notin \{(0,\dots,0), (1,\dots,1)\}$). Identifying all coordinates $j$ with $a_j = 0$ to $x$ and all $j$ with $a_j = 1$ to $y$ yields an idempotent binary operation $g(x, y) \in \mathcal{C}_r$ with $g(0, 1) = f(a) = f(\bar{a}) = g(1, 0)$, so $g = \land$ (if $f(a) = 0$) or $g = \lor$ (if $f(a) = 1$).
- Otherwise $\mathcal{C}_r$ consists solely of self-dual idempotent operations, i.e. $I_2 \subsetneq \mathcal{C}_r \subseteq SD_2$. By **Post's lattice** (1941), the only non-projection subclones of $SD_2$ are:
  - $D_2 = \langle \mathrm{maj}_3 \rangle$ (whose ternary operations are precisely $\{x, y, z, \mathrm{maj}_3\}$),
  - $L_2 = \langle \mathrm{xor}_3 \rangle$ (whose ternary operations are precisely $\{x, y, z, \mathrm{xor}_3\}$), and
  - $SD_2 = \langle \mathrm{pix} \rangle = \langle \mathrm{maj}_3, \mathrm{xor}_3 \rangle$, where $\mathrm{pix}(x, y, z) = \mathrm{maj}_3(\neg x, y, z)$ (whose ternary operations are precisely the 8 self-dual idempotent operations $\{x, y, z, \mathrm{maj}_3, \mathrm{xor}_3, \mathrm{pix}(x,y,z), \mathrm{pix}(y,z,x), \mathrm{pix}(z,x,y)\}$).
  Note that every binary operation in $SD_2$ is a projection (since $g(0,0)=0, g(1,1)=1, g(1,0) = 1 - g(0,1)$ leaves only $x$ and $y$).

Partition $\{1, \dots, s\} = S_{\mathrm{red}} \sqcup S_{\mathrm{yellow}} \sqcup S_{\mathrm{blue}}$ as follows:
- $S_{\mathrm{red}} = \{r : \land \in \mathcal{C}_r \text{ or } \lor \in \mathcal{C}_r\}$,
- $S_{\mathrm{yellow}} = \{r \notin S_{\mathrm{red}} : \mathcal{C}_r = D_2\}$,
- $S_{\mathrm{blue}} = \{r \notin S_{\mathrm{red}} : \mathcal{C}_r \in \{L_2, SD_2\}\}$.

We construct $\mathbf{w} \in \mathcal{C}$ in five elementary steps (all compositions are coordinate-wise in $\mathcal{C}$):

1. **Binary semilattice term $\mathbf{s} \in \mathcal{C}$ for $S_{\mathrm{red}}$:** Start with $\mathbf{s}(x, y) = x$. While some $r_0 \in S_{\mathrm{red}}$ has $s_{r_0} \notin \{\land, \lor\}$: first replace $\mathbf{s}(x, y)$ by $\mathbf{s}(x, \mathbf{s}(y, x))$. Note this leaves every $r$ with $s_r \in \{\land, \lor\}$ unchanged (since $x \land (y \land x) = x \land y$ and $x \lor (y \lor x) = x \lor y$) and turns every projection into the first projection $x$. Next choose $\mathbf{f} \in \mathcal{C}$ with $f_{r_0} \in \{\land, \lor\}$, and replace $\mathbf{s}(x, y)$ by $\mathbf{f}(\mathbf{s}(x, y), \mathbf{s}(y, x))$. For every $r$ where $s_r$ was already in $\{\land, \lor\}$, commutativity of $s_r$ and idempotency of $f_r$ keep $s_r$ unchanged; at $r_0$, $f_{r_0}(x, y) \in \{\land, \lor\}$; and on $S_{\mathrm{yellow}} \cup S_{\mathrm{blue}}$, all binary operations are projections, so $s_r$ remains a projection. At termination, apply $\mathbf{s}(x, \mathbf{s}(y, x))$ once more and define $\mathbf{s}_3(x, y, z) = \mathbf{s}(\mathbf{s}(x, y), z)$. Then $s_{3,r} \in \{\land_3, \lor_3\}$ for all $r \in S_{\mathrm{red}}$, and $s_{3,r}(x, y, z) = x$ for all $r \in S_{\mathrm{yellow}} \cup S_{\mathrm{blue}}$.

2. **Ternary majority term $\mathbf{m} \in \mathcal{C}$ for $S_{\mathrm{yellow}}$:** Start with $\mathbf{m}(x, y, z) = x$. While some $r_0 \in S_{\mathrm{yellow}}$ has $m_{r_0} \neq \mathrm{maj}_3$, we have $m_{r_0} \in \{x, y, z\}$ (since $\mathcal{C}_{r_0} = D_2$). Pick $\mathbf{g} \in \mathcal{C}$ with $g_{r_0} = \mathrm{maj}_3$, and replace $\mathbf{m}(x, y, z)$ by $\mathbf{g}(\mathbf{m}(x, y, z), \mathbf{m}(y, z, x), \mathbf{m}(z, x, y))$. For every $r \in S_{\mathrm{yellow}}$ already equal to $\mathrm{maj}_3$, symmetry of $\mathrm{maj}_3$ and idempotency of $g_r$ preserve $\mathrm{maj}_3$; at $r_0$, the three cyclic shifts give a permutation of $(x, y, z)$, yielding $\mathrm{maj}_3(x, y, z)$. At termination, $m_r = \mathrm{maj}_3$ for all $r \in S_{\mathrm{yellow}}$.

3. **Ternary minority term $\mathbf{a} \in \mathcal{C}$ for $S_{\mathrm{blue}}$:** Start with $\mathbf{a}(x, y, z) = x$. While some $r_0 \in S_{\mathrm{blue}}$ has $a_{r_0} \neq \mathrm{xor}_3$, pick $\mathbf{h} \in \mathcal{C}$ with $h_{r_0} = \mathrm{xor}_3$, and set
   $$\mathbf{b}(x, y, z) = \mathbf{h}(\mathbf{a}(x, y, z),\, \mathbf{a}(y, z, x),\, \mathbf{a}(z, x, y)), \qquad \mathbf{a}'(x, y, z) = \mathbf{b}(\mathbf{b}(x, y, z),\, \mathbf{h}(x, y, z),\, \mathbf{h}(x, y, z)).$$
   - For every $r \in S_{\mathrm{blue}}$ already having $a_r = \mathrm{xor}_3$: symmetry of $\mathrm{xor}_3$ and idempotency of $h_r$ give $b_r = \mathrm{xor}_3$, and then $\mathrm{xor}_3(X, H, H) = X$ gives $a'_r = \mathrm{xor}_3$ regardless of $h_r$.
   - At $r_0$ (where $h_{r_0} = \mathrm{xor}_3$ and $a_{r_0}$ is one of the 8 self-dual idempotent ternary ops): direct evaluation gives $b_{r_0} = \mathrm{xor}_3$ if $a_{r_0} \in \{x, y, z, \mathrm{xor}_3\}$, and $b_{r_0} = \mathrm{maj}_3$ if $a_{r_0} \in \{\mathrm{maj}_3, \mathrm{pix}(x,y,z), \mathrm{pix}(y,z,x), \mathrm{pix}(z,x,y)\}$. In both cases, $\mathrm{xor}_3(X, X, X) = X$ and $\mathrm{maj}_3(M, X, X) = X$ yield $a'_{r_0} = \mathrm{xor}_3$.
   - For every $r \in S_{\mathrm{yellow}}$: $\mathcal{C}_r = D_2$ is closed under composition, so $a'_r \in \{x, y, z, \mathrm{maj}_3\}$.
   At termination, $a_r = \mathrm{xor}_3$ for all $r \in S_{\mathrm{blue}}$ and $a_r \in \{x, y, z, \mathrm{maj}_3\}$ for all $r \in S_{\mathrm{yellow}}$.

4. **Combined term $\mathbf{u} \in \mathcal{C}$ for $S_{\mathrm{yellow}} \cup S_{\mathrm{blue}}$:** Define $\mathbf{u}(x, y, z) = \mathbf{m}(\mathbf{a}(x, y, z), \mathbf{a}(y, z, x), \mathbf{a}(z, x, y))$.
   - For $r \in S_{\mathrm{blue}}$: $a_r = \mathrm{xor}_3$ is symmetric, so idempotency of $m_r$ yields $u_r = \mathrm{xor}_3$.
   - For $r \in S_{\mathrm{yellow}}$: $m_r = \mathrm{maj}_3$ and $a_r \in \{x, y, z, \mathrm{maj}_3\}$, so $u_r = \mathrm{maj}_3$ in all four cases.

5. **Final Boolean `3-WNU` $\mathbf{w} \in \mathcal{C}$:** Define $\mathbf{w}(x, y, z) = \mathbf{s}_3(\mathbf{u}(x, y, z), \mathbf{u}(y, z, x), \mathbf{u}(z, x, y))$.
   - For $r \in S_{\mathrm{yellow}}$: $u_r = \mathrm{maj}_3$ is symmetric and $s_{3,r}(t, t, t) = t$, so $w_r = \mathrm{maj}_3$.
   - For $r \in S_{\mathrm{blue}}$: $u_r = \mathrm{xor}_3$ is symmetric and $s_{3,r}(t, t, t) = t$, so $w_r = \mathrm{xor}_3$.
   - For $r \in S_{\mathrm{red}}$: $s_{3,r} \in \{\land_3, \lor_3\}$ is totally symmetric, so $w_r(x, y, z) = w_r(y, z, x) = w_r(z, x, y)$ for all $x, y, z \in \{0,1\}$. In particular $w_r(a, a, b) = w_r(a, b, a) = w_r(b, a, a)$ for all $a, b \in \{0,1\}$, and $w_r$ is idempotent; hence $w_r \in \{\land_3, \lor_3, \mathrm{maj}_3, \mathrm{xor}_3\}$. $\blacksquare$

### Lemma 3 (Elementary Polynomial-Time Algorithm from a Boolean `3-WNU`)
If $\mathcal{M}(G_0)$ admits a Boolean `3-WNU` polymorphism $\mathbf{w} = (w_1, \dots, w_s) \in \{\land_3, \lor_3, \mathrm{maj}_3, \mathrm{xor}_3\}^s$, then $\mathrm{CSP}(\mathcal{M}(G_0)) \in \mathsf{P}$.

*Proof.* Rename $0 \leftrightarrow 1$ on every sort $r$ with $w_r = \lor_3$ (this is an isomorphism of the CSP turning $\lor_3$ into $\land_3$ and preserving $C_0^{(r)}, C_1^{(r)}, \mathrm{NEQ}^{(r)}$). Partition the sorts into:
$$A = \{r : w_r = \land_3\}, \qquad B = \{r : w_r = \mathrm{maj}_3\}, \qquad C = \{r : w_r = \mathrm{xor}_3\}.$$
Note that every relation $P$ in the language (including $R$, constants, and $\mathrm{NEQ}^{(r)}$ for $r \in N_{\mathrm{neg}} \subseteq B \cup C$) is closed under $\mathbf{w}$. Writing a tuple of $P$ as $(x, y, z)$ grouped by sorts $(A, B, C)$, define the binary term $q(u, v) = \mathbf{w}(u, v, v)$:
$$q\bigl((x_1, y_1, z_1),\, (x_2, y_2, z_2)\bigr) = (x_1 \land x_2,\; y_2,\; z_1). \tag{$\star$}$$
Moreover, for any relation $P$ restricted to a fixed $A$-tuple $x_0$, the residual relation $P|_{x = x_0}$ on $(B, C)$ is closed under $(\mathrm{maj}_3, \mathrm{xor}_3)$, hence satisfies $q((y_1, z_1), (y_2, z_2)) = (y_2, z_1)$; therefore $P|_{x = x_0}$ decomposes as a **Cartesian product** $P^{\mathrm{maj}}_{x_0} \times P^{\mathrm{aff}}_{x_0}$, where $P^{\mathrm{maj}}_{x_0}$ is closed under $\mathrm{maj}_3$ (hence pp-definable by a conjunction of 2-CNF clauses — a standard Schaefer lemma!) and $P^{\mathrm{aff}}_{x_0}$ is closed under $\mathrm{xor}_3$ (hence an affine subspace over $\mathbb{F}_2$, definable by a conjunction of linear equations mod 2!).

**Algorithm** on any instance $\mathcal{I}$ of $\mathrm{CSP}(\mathcal{M}(G_0))$ (with variables partitioned into $V_A, V_B, V_C$):
1. Project every constraint $P$ of $\mathcal{I}$ onto its $A$-coordinates: $P_A = \mathrm{proj}_A(P)$. Each $P_A$ is closed under coordinate-wise $\land$, hence is definable by a conjunction of Horn clauses (by Schaefer's theorem; explicitly computed in $O(|P|)$ time since $\mathcal{M}(G_0)$ is a fixed finite template). Solve the resulting Horn-SAT instance on $V_A$ by unit propagation to obtain its **unique coordinate-wise minimum solution** $x^* : V_A \to \{0, 1\}$, or return `UNSAT` if no solution exists.
2. For every constraint $P$ of $\mathcal{I}$, substitute $x = x^*|_{P_A}$ into $P$, yielding the Cartesian product $P^{\mathrm{maj}}_{x^*} \times P^{\mathrm{aff}}_{x^*}$ on the $B$- and $C$-variables of $P$.
3. Solve the resulting `2-SAT` instance $\bigwedge P^{\mathrm{maj}}_{x^*}$ on $V_B$ (in polynomial time) and the resulting $\mathbb{F}_2$-linear system $\bigwedge P^{\mathrm{aff}}_{x^*}$ on $V_C$ (by Gaussian elimination in polynomial time). Return `SAT` iff both are satisfiable.

**Correctness:**
- ($\Leftarrow$) If $y : V_B \to \{0, 1\}$ and $z : V_C \to \{0, 1\}$ satisfy all $P^{\mathrm{maj}}_{x^*}$ and $P^{\mathrm{aff}}_{x^*}$, then $(x^*, y, z)$ satisfies every constraint $P$ of $\mathcal{I}$.
- ($\Rightarrow$) Suppose $(x, y, z)$ is any solution of $\mathcal{I}$. Then $x$ satisfies every projected constraint $P_A$, so by minimality of $x^*$ we have $x^* \le x$ coordinate-wise (i.e., $x^* \land x = x^*$). For each constraint $P$ of $\mathcal{I}$, since $x^*|_P \in P_A = \mathrm{proj}_A(P)$, there exists some $(x^*|_P, y_0, z_0) \in P$. Applying $(\star)$ twice gives:
  $$u = q\bigl((x^*|_P, y_0, z_0),\, (x|_P, y|_P, z|_P)\bigr) = (x^*|_P,\; y|_P,\; z_0) \in P,$$
  $$q\bigl((x|_P, y|_P, z|_P),\, u\bigr) = (x^*|_P,\; y|_P,\; z|_P) \in P.$$
  Thus $(x^*, y, z)$ satisfies every constraint $P$ of $\mathcal{I}$, so $y$ satisfies all $P^{\mathrm{maj}}_{x^*}$ and $z$ satisfies all $P^{\mathrm{aff}}_{x^*}$. $\blacksquare$

*(Note: verify $q((x, y, z), (x^*, y, z_0))$! Using $(\star)$: $x$-coord is $x \land x^* = x^*$, $y$-coord is $y$, $z$-coord is $z$! Exact! And if $V_A = \emptyset$, skip Step 1; if $V_B = \emptyset$ or $V_C = \emptyset$, that factor is vacuously true.)*

### Theorem 2 (Complete Dichotomy)
Let $F$ be a finite set of non-homogeneous co-Boolean unary functions on a finite domain $D$, and let $\mathcal{M}(G_0)$ be constructed as in §1–2 (if $G_0 = \emptyset$, $\mathrm{CSP}(\mathrm{graph}\; F) \in \mathsf{P}$). Then:
- If $\mathrm{Pol}(\mathcal{M}(G_0))$ contains a Boolean `3-WNU` tuple $\mathbf{w} \in \{\land_3, \lor_3, \mathrm{maj}_3, \mathrm{xor}_3\}^s$, then $\mathrm{CSP}(\mathrm{graph}\; F) \in \mathsf{P}$ (by Theorem 1 and Lemma 3).
- Otherwise, $\mathrm{CSP}(\mathrm{graph}\; F)$ is **`NP`-complete** (by Theorem 1, Lemma 2, and Geiger 1968 / BKKR 1969 + Jeavons 1998 + Schaefer 1978, or equivalently Bulatov–Jeavons–Krokhin 2005 Corollary 7.3).

*Proof of intractability.* Suppose $\mathrm{Pol}(\mathcal{M}(G_0))$ contains no Boolean `3-WNU` tuple. By Lemma 2, there exists a sort $r^* \in \{1, \dots, s\}$ whose induced Boolean clone is the projection clone $\mathcal{C}_{r^*} = I_2$. Form the single-sorted finite relational structure $\mathcal{U}$ on the disjoint union $U = \bigsqcup_{r=1}^s S_r$ (of size $2s$) equipped with the unary sort predicates $S_1, \dots, S_s$, all singleton constants $\{d\}$ ($d \in U$), the relation $R \subseteq U^k$, and the binary relations $\mathrm{NEQ}^{(r)} \subseteq S_r^2$ ($r \in N_{\mathrm{neg}}$). Then $\mathrm{CSP}(\mathcal{U}) \equiv_p \mathrm{CSP}(\mathcal{M}(G_0))$: in one direction attach $S_r(v)$ to every variable $v$ of sort $S_r$; in the reverse direction, any variable constrained to two distinct sorts ($S_r \cap S_{r'} = \emptyset$) makes the instance immediately `UNSAT`, any completely unconstrained variable is dropped (as $U \neq \emptyset$), and all remaining constraints translate directly to $\mathcal{M}(G_0)$.

For **every** $t$-ary polymorphism $p : U^t \to U$ of $\mathcal{U}$, preservation of $S_1, \dots, S_s$, $\{d\}$, $R$, and $\mathrm{NEQ}^{(r)}$ implies that the restriction tuple $(p|_{S_1^t}, \dots, p|_{S_s^t})$ belongs to $\mathrm{Pol}(\mathcal{M}(G_0))$. In particular, $p|_{S_{r^*}^t} \in \mathcal{C}_{r^*} = I_2$ is a projection $\pi_j : S_{r^*}^t \to S_{r^*}$ on the 2-element set $S_{r^*}$. Consequently, **every** nonempty relation $Q \subseteq S_{r^*}^m$ on $S_{r^*}$ — and in particular the ternary `1-in-3 SAT` relation $R_{1/3} = \{(1, 0, 0), (0, 1, 0), (0, 0, 1)\} \subseteq S_{r^*}^3$ (under $S_{r^*} \cong \{0, 1\}$) — is preserved by every polymorphism of $\mathcal{U}$ (since evaluating $p$ coordinatewise on tuples in $R_{1/3} \subseteq S_{r^*}^3$ only evaluates $p|_{S_{r^*}^t} = \pi_j$, returning the $j$-th input tuple). By the Galois correspondence of Geiger (1968) and Bodnarchuk–Kaluzhnin–Kotov–Romov (1969), $R_{1/3}$ is pp-definable in $\mathcal{U}$; hence by Jeavons (1998, Theorem `th:jeavons` in `arXiv:1011.4744v1`) and Schaefer (1978), `1-in-3 SAT` $= \mathrm{CSP}(\{R_{1/3}\}) \le_p \mathrm{CSP}(\mathcal{U})$ is **`NP`-complete** (equivalently, Bulatov–Jeavons–Krokhin 2005 Corollary 7.3 applies directly to the 2-element subalgebra $(S_{r^*}; \mathrm{Pol}(\mathcal{U})|_{S_{r^*}})$ whose term operations are all projections). By Theorem 1, $\mathrm{CSP}(\mathrm{graph}\; F)$ is **`NP`-complete**. $\blacksquare$
