# Proof: Fixed-Alternation MSO₁ Formulas for $k$ Edge-Disjoint Paths

We answer **Question 19** of Ganian, Hliněný, and Obdržálek (*STACS 2011*, LIPIcs vol. 9, pp. 404–415, `doi:10.4230/LIPIcs.STACS.2011.404`, p. 414) in the **affirmative (`YES`)** for both finite simple digraphs (Theorem 17) and finite simple undirected graphs (Corollary 18).

Throughout, $\mathrm{MSO}_1$ is the one-sorted monadic second-order logic of graphs (Definition 16, p. 413): vertex variables $x, y, z, u, v, w, \dots$, vertex-set variables $X, Y, W, C, F, \dots$, membership $\in$, equality $=$, the binary adjacency predicate $\mathrm{arc}(x, y)$ (for digraphs) or $\mathrm{edge}(x, y)$ (for undirected graphs), Boolean connectives, and first- and second-order quantifiers $\forall, \exists$. No quantification over edges or edge sets is used.

For $k = 0$, the formula $\top$ has alternation depth $0$. Fix an integer $k \ge 1$ and free vertex variables $s_1, t_1, \dots, s_k, t_k$. Because $s_1$ is interpreted in $V(G)$, the domain $V = V(G)$ (and hence $2^V$) is nonempty. Terminals need not be distinct: any combination of $s_i = t_i$, $s_i = s_j$, $t_i = t_j$, or $s_i = t_j$ is allowed. Here a *simple path* from $s_i$ to $t_i$ is a sequence of pairwise distinct vertices $(v_0, v_1, \dots, v_m)$ with $m \ge 0$, $v_0 = s_i$, $v_m = t_i$, and each consecutive pair an arc/edge of $G$; if $s_i = t_i$, this is the unique $0$-edge path $(s_i)$. Self-loops are excluded by simplicity (VoR §2, p. 405; see Remark 2 for what happens if self-loops were permitted).

---

## Theorem 1 (Directed Simple Digraphs)

For every integer $k \ge 1$, put $C_{\mathrm{dir}} := k(k-1) + 1$. There is an $\mathrm{MSO}_1$ formula $\Phi_k^{\mathrm{dir}}(s_1, t_1, \dots, s_k, t_k)$ using $k^3 + k + 1$ existentially quantified vertex-set variables (and no edge-set variables) such that for every finite simple digraph $G = (V, E)$ and every choice of $s_1, t_1, \dots, s_k, t_k \in V$:

1. $G \models \Phi_k^{\mathrm{dir}}(s_1, t_1, \dots, s_k, t_k)$ if and only if $G$ contains $k$ pairwise arc-disjoint simple directed paths $P_1, \dots, P_k$ such that $P_i$ runs from $s_i$ to $t_i$ for each $i \in [k]$.
2. In prenex normal form, $\Phi_k^{\mathrm{dir}}$ has quantifier prefix
   $$\exists(\text{sets})\;\forall(\text{sets, verts})\;\exists(\text{sets, verts})\;\forall(\text{verts})\;\psi_{\mathrm{QF}},$$
   so its **full (FO+MSO) quantifier alternation depth is $4$** ($\Sigma_4$) and its **MSO set-quantifier alternation depth is $3$** ($\Sigma_3^{\mathrm{MSO}}$), independent of $k$.

### Formula Definition

Quantify existentially over vertex-set variables:
- $X_i$ for $i \in [k]$ (the vertex set of $P_i$),
- $C_b$ for $b \in [C_{\mathrm{dir}}]$ (color classes of a bounded conflict coloring),
- $F_{i,b}$ for $i \in [k], b \in [C_{\mathrm{dir}}]$ (the color assigned to each vertex's successor on $P_i$).

The total number of outer existential set variables is
$$k + C_{\mathrm{dir}} + k C_{\mathrm{dir}} = k + (k^2 - k + 1) + (k^3 - k^2 + k) = k^3 + k + 1.$$

For each $i \in [k]$, abbreviate the **quantifier-free** binary relation:
$$E_i(x, y) \;\equiv\; (x \in X_i) \land (y \in X_i) \land \mathrm{arc}(x, y) \land \bigvee_{b=1}^{C_{\mathrm{dir}}} (x \in F_{i,b} \land y \in C_b).$$
Given any valuation of the outer variables, let $D_i := (X_i, \{(x, y) \in X_i \times X_i : E_i(x, y)\})$ denote the induced auxiliary digraph on $X_i$. Note that $E(D_i) \subseteq E(G)$.

Also abbreviate, for each $i \in [k]$:
$$\mathrm{cut}_i(W, u, v) \;\equiv\; (s_i \in W) \land (t_i \notin W) \land (u \in W) \land (v \notin W) \land E_i(u, v) \land \forall x, y\,\bigl(\mathrm{cross}_i(W, x, y) \to (x = u \land y = v)\bigr),$$
where $\mathrm{cross}_i(W, x, y) \equiv (x \in X_i) \land (y \in X_i) \land (x \in W) \land (y \notin W) \land E_i(x, y)$.

Define
$$\Phi_k^{\mathrm{dir}}(s_1, t_1, \dots, s_k, t_k) \;\equiv\; \exists \vec{X}\,\exists \vec{C}\,\exists \vec{F}\;\bigl(\psi_{\mathrm{term}} \land \psi_{\mathrm{reach}} \land \psi_{\mathrm{disj}} \land \psi_{\mathrm{min}}\bigr),$$
where:
1. **Terminals:**
   $$\psi_{\mathrm{term}} \;\equiv\; \bigwedge_{i=1}^k \bigl((s_i \in X_i) \land (t_i \in X_i)\bigr).$$
2. **Reachability in $D_i$:**
   $$\psi_{\mathrm{reach}} \;\equiv\; \bigwedge_{i=1}^k \forall W_i\,\Bigl((s_i \in W_i \land t_i \notin W_i) \to \exists x_i, y_i\,\mathrm{cross}_i(W_i, x_i, y_i)\Bigr).$$
3. **Edge-disjointness of unique-cut arcs:**
   $$\psi_{\mathrm{disj}} \;\equiv\; \bigwedge_{1 \le i < j \le k} \forall u_{ij}, v_{ij}, W_{ij}^a, W_{ij}^b\;\neg\bigl(\mathrm{cut}_i(W_{ij}^a, u_{ij}, v_{ij}) \land \mathrm{cut}_j(W_{ij}^b, u_{ij}, v_{ij})\bigr).$$
4. **Vertex-minimality of $D_i$:**
   $$\psi_{\mathrm{min}} \;\equiv\; \bigwedge_{i=1}^k \forall w_i\,\Bigl((w_i \in X_i \land w_i \neq s_i \land w_i \neq t_i) \to \exists W_i'\,\bigl(s_i \in W_i' \land t_i \notin W_i' \land \forall x_i', y_i'\,\neg\mathrm{cross}_i^{-w_i}(W_i', x_i', y_i')\bigr)\Bigr),$$
   where $\mathrm{cross}_i^{-w}(W', x', y') \equiv (x' \in X_i) \land (y' \in X_i) \land (x' \neq w) \land (y' \neq w) \land (x' \in W') \land (y' \notin W') \land E_i(x', y')$.

*(Notice that we do not even need to impose partition axioms on $C_b$ or $F_{i,b}$ for soundness; they hold automatically in our completeness witness.)*

### Proof of Correctness (Theorem 1)

**Soundness ($\Rightarrow$).** Suppose an assignment to $\vec{X}, \vec{C}, \vec{F}$ witnesses $\psi_{\mathrm{term}} \land \psi_{\mathrm{reach}} \land \psi_{\mathrm{disj}} \land \psi_{\mathrm{min}}$ in $G$, yielding auxiliary digraphs $D_i = (X_i, E(D_i))$ with $E(D_i) \subseteq E(G)$.

*Step 1 (Existence of a path $P_i$ in $D_i$).* Fix $i \in [k]$. By $\psi_{\mathrm{term}}$, $s_i, t_i \in X_i$. Let $R_i \subseteq X_i$ be the set of vertices reachable from $s_i$ in $D_i$ (so $s_i \in R_i$). If $t_i \notin R_i$, instantiating $\psi_{\mathrm{reach}}$ with $W_i = R_i$ yields $x \in R_i$ and $y \in X_i \setminus R_i$ with $(x, y) \in E(D_i)$, contradicting the definition of $R_i$. Hence $t_i \in R_i$, so $D_i$ contains a simple directed $s_i$–$t_i$ path $P_i = (v_0, v_1, \dots, v_m)$ with $v_0 = s_i$, $v_m = t_i$, and $m \ge 0$. (If $s_i = t_i$, then $m = 0$ and $P_i = (s_i)$ has $E(P_i) = \emptyset$.)

*Step 2 ($V(P_i) = X_i$ and $D_i$ has no forward chords).* Suppose for contradiction that some $w \in X_i \setminus V(P_i)$. Since $s_i, t_i \in V(P_i)$, we have $w \in X_i \setminus \{s_i, t_i\}$. By $\psi_{\mathrm{min}}$ at $w_i = w$, there exists $W' \subseteq V$ such that $s_i \in W'$, $t_i \notin W'$, and no arc $(x', y') \in E(D_i)$ with $x', y' \neq w$ satisfies $x' \in W'$ and $y' \notin W'$. Walking along $P_i$ from $v_0 = s_i \in W'$ to $v_m = t_i \notin W'$ (immediately impossible if $s_i = t_i$, so $m \ge 1$; every vertex of $P_i$ lies in $X_i \setminus \{w\}$), there must exist $r \in \{0, \dots, m-1\}$ with $v_r \in W'$ and $v_{r+1} \notin W'$, contradicting $\psi_{\mathrm{min}}$ since $(v_r, v_{r+1}) \in E(D_i)$. Therefore $V(P_i) = X_i$.

Next, suppose for contradiction that $D_i$ contains a forward chord $(v_r, v_q)$ with $0 \le r$ and $r + 2 \le q \le m$. Then $w := v_{r+1}$ belongs to $X_i \setminus \{s_i, t_i\}$ (since $1 \le r+1 \le m-1$ and $P_i$ is simple), and the shortcut path
$$Q := (v_0, \dots, v_r, v_q, \dots, v_m)$$
is a directed $s_i$–$t_i$ path in $D_i$ whose vertices all lie in $X_i \setminus \{w\}$. Applying the exact same cut argument to $Q$ contradicts $\psi_{\mathrm{min}}$ at $w_i = w$. Hence $D_i$ has no arc $(v_r, v_q)$ with $q \ge r + 2$.

*Step 3 (Every arc of $P_i$ admits a unique-crossing cut in $D_i$).* Take any arc $(u, v) = (v_a, v_{a+1}) \in E(P_i)$ ($0 \le a < m$), and define the prefix $W_i^* := \{v_0, \dots, v_a\} \subseteq X_i$. Since $P_i$ is simple, $s_i = v_0 \in W_i^*$, $t_i = v_m \notin W_i^*$, $u = v_a \in W_i^*$, $v = v_{a+1} \notin W_i^*$, and $(u, v) \in E(D_i)$. Now let $x, y \in X_i$ satisfy $x \in W_i^*$, $y \notin W_i^*$, and $(x, y) \in E(D_i)$. Since $V(P_i) = X_i$, write $x = v_r$ ($0 \le r \le a$) and $y = v_q$ ($a + 1 \le q \le m$). Then $q \ge r + 1$; by Step 2, $q \ge r + 2$ is impossible, so $q = r + 1$. Combined with $r \le a$ and $q \ge a + 1$, this forces $r = a$ and $q = a + 1$, i.e., $x = u$ and $y = v$. Thus $G \models \mathrm{cut}_i(W_i^*, u, v)$.

*Step 4 (Pairwise arc-disjointness).* Suppose for contradiction that some arc $(u, v)$ belongs to $E(P_i) \cap E(P_j)$ with $1 \le i < j \le k$. By Step 3, there exist sets $W_i^*, W_j^* \subseteq V$ with $G \models \mathrm{cut}_i(W_i^*, u, v) \land \mathrm{cut}_j(W_j^*, u, v)$, directly contradicting $\psi_{\mathrm{disj}}$ instantiated with $u_{ij} = u, v_{ij} = v, W_{ij}^a = W_i^*, W_{ij}^b = W_j^*$. Since $E(P_i) \subseteq E(D_i) \subseteq E(G)$, the paths $P_1, \dots, P_k$ are pairwise arc-disjoint simple directed $s_i$–$t_i$ paths in $G$.

---

**Completeness ($\Leftarrow$).** Suppose $G$ admits $k$ pairwise arc-disjoint simple directed $s_i$–$t_i$ paths. Among all such $k$-tuples, choose $(P_1, \dots, P_k)$ **minimizing the total length** $\sum_{i=1}^k |E(P_i)|$. (Note each $P_i$ is automatically simple by minimality.)

Write $P_i = (v_{i,0}, v_{i,1}, \dots, v_{i,m_i})$ with $v_{i,0} = s_i$ and $v_{i,m_i} = t_i$. For each $u = v_{i,r} \in V(P_i) \setminus \{t_i\}$ ($0 \le r < m_i$), denote its unique successor on $P_i$ by $\mathrm{succ}_i(u) := v_{i,r+1}$.

*Observation (No unused forward chords).* For any $i \in [k]$ and any indices $0 \le r$ with $r + 2 \le q \le m_i$, if $(v_{i,r}, v_{i,q}) \in E(G)$, then $(v_{i,r}, v_{i,q}) \in E(P_j)$ for some $j \neq i$.
*Proof:* Because $P_i$ is simple and $q \ge r + 2$, $(v_{i,r}, v_{i,q}) \notin E(P_i)$. If $(v_{i,r}, v_{i,q})$ were not used by any $P_j$ ($j \neq i$) either, replacing $P_i$ with the strictly shorter simple path $(v_{i,0}, \dots, v_{i,r}, v_{i,q}, \dots, v_{i,m_i})$ would preserve pairwise arc-disjointness and strictly decrease $\sum_{j=1}^k |E(P_j)|$, contradicting minimality. $\square$

*Bounded conflict coloring.* Let $H := (V, \bigcup_{i=1}^k E(P_i))$. Since each $P_i$ is a simple directed path, every vertex $v \in V$ satisfies $\deg^-_H(v) \le k$ and $\deg^+_H(v) \le k$. Define the undirected conflict graph $H^+$ on vertex set $V$ by placing an edge $\{v, w\}$ ($v \neq w$) whenever there exists $u \in V$ with both $(u, v) \in E(H)$ and $(u, w) \in E(H)$. For any $v \in V$, there are at most $k$ choices for an in-neighbor $u$ of $v$ in $H$, and for each such $u$ at most $\deg^+_H(u) - 1 \le k - 1$ out-neighbors $w \neq v$ of $u$ in $H$. Therefore
$$\Delta(H^+) \;\le\; k(k - 1),$$
so greedy coloring yields a proper vertex coloring $\mathrm{col}: V \to [C_{\mathrm{dir}}]$ of $H^+$ using $C_{\mathrm{dir}} = k(k-1) + 1$ colors.

*Witness assignment.* Define:
- $X_i := V(P_i)$ for each $i \in [k]$;
- $C_b := \{v \in V : \mathrm{col}(v) = b\}$ for each $b \in [C_{\mathrm{dir}}]$;
- $F_{i,b} := \{u \in V(P_i) \setminus \{t_i\} : \mathrm{col}(\mathrm{succ}_i(u)) = b\}$ for each $i \in [k], b \in [C_{\mathrm{dir}}]$.

Examine the resulting auxiliary digraph $D_i = (X_i, E(D_i))$:
1. For every true path arc $(u, v) = (v_{i,r}, v_{i,r+1}) \in E(P_i)$, we have $u, v \in X_i$, $(u, v) \in E(G)$, and setting $b = \mathrm{col}(v)$ gives $u \in F_{i,b}$ and $v \in C_b$. Thus $E(P_i) \subseteq E(D_i)$.
2. $D_i$ contains **no forward chord** $(v_{i,r}, v_{i,q})$ with $0 \le r$ and $r + 2 \le q \le m_i$. Indeed, suppose $(v_{i,r}, v_{i,q}) \in E(G)$. Put $u := v_{i,r}$, $v := v_{i,r+1} = \mathrm{succ}_i(u)$, and $w := v_{i,q}$. By the Observation above, $(u, w) \in E(H)$, while $(u, v) \in E(P_i) \subseteq E(H)$. Since $P_i$ is simple and $q \ge r + 2$, we have $w \neq v$. Thus $\{v, w\} \in E(H^+)$, so $\mathrm{col}(w) \neq \mathrm{col}(v)$. Because $C_1, \dots, C_{C_{\mathrm{dir}}}$ are pairwise disjoint and $u$ lies only in $F_{i, \mathrm{col}(v)}$, there is no $b$ with $u \in F_{i,b} \land w \in C_b$; hence $(u, w) \notin E(D_i)$.

(Backward arcs $(v_{i,q}, v_{i,r})$ with $q > r$ and self-loops $(v_{i,r}, v_{i,r})$ may lie in $E(D_i)$, which causes no issue.)

Now verify all four conjuncts:
- **$\psi_{\mathrm{term}}$:** $s_i, t_i \in V(P_i) = X_i$.
- **$\psi_{\mathrm{reach}}$:** For any $W_i \subseteq V$ with $s_i \in W_i$ and $t_i \notin W_i$, walking along $P_i$ from $v_{i,0} = s_i \in W_i$ to $v_{i,m_i} = t_i \notin W_i$ gives some $r \in \{0, \dots, m_i - 1\}$ with $v_{i,r} \in W_i$ and $v_{i,r+1} \notin W_i$. Since $(v_{i,r}, v_{i,r+1}) \in E(P_i) \subseteq E(D_i)$, $(x_i, y_i) = (v_{i,r}, v_{i,r+1})$ witnesses $\mathrm{cross}_i(W_i, x_i, y_i)$.
- **$\psi_{\mathrm{min}}$:** Fix $w \in X_i \setminus \{s_i, t_i\}$. Since $V(P_i) = X_i$, we have $w = v_{i,a}$ for a unique $a$ with $1 \le a \le m_i - 1$. Set $W_i' := \{v_{i,0}, \dots, v_{i,a-1}\}$. Then $s_i = v_{i,0} \in W_i'$ and $t_i = v_{i,m_i} \notin W_i'$. Suppose $x', y' \in X_i \setminus \{w\}$ satisfy $x' \in W_i'$, $y' \notin W_i'$, and $(x', y') \in E(D_i)$. Write $x' = v_{i,r}$ ($r \le a - 1$) and $y' = v_{i,q}$ ($q \ge a + 1$, since $y' \neq v_{i,a} = w$). Then $q \ge r + 2$, so $(x', y')$ is a forward chord of $P_i$ in $D_i$, impossible by (2). Thus $\psi_{\mathrm{min}}$ holds.
- **$\psi_{\mathrm{disj}}$:** Suppose for contradiction that for some $1 \le i < j \le k$, some $u, v \in V$, and some $W^a, W^b \subseteq V$, both $\mathrm{cut}_i(W^a, u, v)$ and $\mathrm{cut}_j(W^b, u, v)$ hold. Since $s_i = v_{i,0} \in W^a$ and $t_i = v_{i,m_i} \notin W^a$, some arc $(v_{i,r}, v_{i,r+1}) \in E(P_i) \subseteq E(D_i)$ crosses from $W^a$ to $X_i \setminus W^a$. Because $\mathrm{cut}_i(W^a, u, v)$ says $(u, v)$ is the *unique* arc of $D_i$ crossing from $W^a$ to $X_i \setminus W^a$, we must have $(u, v) = (v_{i,r}, v_{i,r+1}) \in E(P_i)$. By the exact same argument on $j$, $(u, v) \in E(P_j)$. This contradicts the arc-disjointness of $P_i$ and $P_j$.

### Prenex Normal Form and Exact Alternation Depth (Theorem 1)

Push negation inside $\psi_{\mathrm{disj}}$:
$$\neg\bigl(\mathrm{cut}_i(W^a, u, v) \land \mathrm{cut}_j(W^b, u, v)\bigr) \;\equiv\; \exists x^a, y^a, x^b, y^b\;\Bigl(\neg \alpha_i(W^a, u, v) \lor \neg \alpha_j(W^b, u, v) \lor \bigl(\mathrm{cross}_i(W^a, x^a, y^a) \land (x^a \neq u \lor y^a \neq v)\bigr) \lor \bigl(\mathrm{cross}_j(W^b, x^b, y^b) \land (x^b \neq u \lor y^b \neq v)\bigr)\Bigr),$$
where $\alpha_i(W, u, v) \equiv (s_i \in W) \land (t_i \notin W) \land (u \in W) \land (v \notin W) \land E_i(u, v)$ is quantifier-free.

Now note that $V$ and $2^V$ are both nonempty (since $k \ge 1$ and $s_1 \in V$), and all bound variables across conjuncts are given distinct names. Hence standard prenex rules ($\forall z\,A \land \forall z\,B \equiv \forall z\,(A \land B)$, $\exists z\,A \land B \equiv \exists z\,(A \land B)$ for $z$ not free in $B$, $\exists z\,A \lor B \equiv \exists z\,(A \lor B)$ for $z$ not free in $B$, and $P \to \exists z\,Q \equiv \exists z\,(P \to Q)$ for $z$ not free in $P$) pull all quantifiers directly into four blocks:
1. **$\exists$ block:** $X_i$ ($i \in [k]$), $C_b$ ($b \in [C_{\mathrm{dir}}]$), $F_{i,b}$ ($i \in [k], b \in [C_{\mathrm{dir}}]$) — $k^3 + k + 1$ set variables.
2. **$\forall$ block:** $W_i$ ($i \in [k]$), $u_{ij}, v_{ij}, W_{ij}^a, W_{ij}^b$ ($1 \le i < j \le k$), $w_i$ ($i \in [k]$) — set and vertex variables.
3. **$\exists$ block:** $x_i, y_i$ ($i \in [k]$), $x_{ij}^a, y_{ij}^a, x_{ij}^b, y_{ij}^b$ ($1 \le i < j \le k$), $W_i'$ ($i \in [k]$) — vertex and set variables.
4. **$\forall$ block:** $x_i', y_i'$ ($i \in [k]$) — vertex variables.
5. **Matrix:** $\psi_{\mathrm{QF}}$, a quantifier-free Boolean combination of atomic formulas $z \in S$, $z_1 = z_2$, and $\mathrm{arc}(z_1, z_2)$.

(Equivalently, one may even share $W, u, v, W^a, W^b, w$ across indices in block 2 and $x', y'$ across indices in block 4, keeping block 3 variables distinct.)

Counting quantifier blocks:
- **Full (FO+MSO) quantifier alternation depth:** $4$ ($\Sigma_4$: $\exists\forall\exists\forall$), completely independent of $k$.
- **MSO set-quantifier alternation depth** (restricting to set quantifiers in the prefix): $3$ ($\Sigma_3^{\mathrm{MSO}}$: $\exists(\text{sets})\,\forall(\text{sets})\,\exists(\text{sets})$), completely independent of $k$.

*(Note: if instead the terminals are given as singleton unary predicates $S_i, T_i$ rather than free vertex variables $s_i, t_i$, placing $\exists s_1, t_1, \dots, s_k, t_k$ in front merges into block 1—with the trivial guard $\bigwedge_i (s_i \in S_i \land t_i \in T_i)$—leaving both alternation depths unchanged.)* $\blacksquare$

---

## Theorem 2 (Undirected Simple Graphs)

For undirected simple graphs $G = (V, E)$, the formula simplifies even further because every chord of $P_i$ is symmetric (there are no "harmless backward arcs"), allowing $E(D_i^{\mathrm{und}}) = E(P_i)$ identically and eliminating $\psi_{\mathrm{min}}$ altogether.

For every integer $k \ge 1$, put $C_{\mathrm{und}} := 2k(2k - 1) + 1 = 4k^2 - 2k + 1$. Quantify existentially over $X_i$ ($i \in [k]$), $C_b$ ($b \in [C_{\mathrm{und}}]$), and $F_{i,b}$ ($i \in [k], b \in [C_{\mathrm{und}}]$) — a total of $k + C_{\mathrm{und}} + k C_{\mathrm{und}} = 4k^3 + 2k^2 + 1$ vertex-set variables. Abbreviate the symmetric quantifier-free binary relation:
$$E_i^{\mathrm{und}}(x, y) \;\equiv\; (x \in X_i) \land (y \in X_i) \land \mathrm{edge}(x, y) \land \Bigl(\bigvee_{b=1}^{C_{\mathrm{und}}} (x \in F_{i,b} \land y \in C_b)\Bigr) \land \Bigl(\bigvee_{b=1}^{C_{\mathrm{und}}} (y \in F_{i,b} \land x \in C_b)\Bigr).$$
Define
$$\Phi_k^{\mathrm{und}}(s_1, t_1, \dots, s_k, t_k) \;\equiv\; \exists \vec{X}\,\exists \vec{C}\,\exists \vec{F}\;\bigl(\psi_{\mathrm{term}}^{\mathrm{und}} \land \psi_{\mathrm{reach}}^{\mathrm{und}} \land \psi_{\mathrm{disj}}^{\mathrm{und}}\bigr),$$
where:
- $\psi_{\mathrm{term}}^{\mathrm{und}} \equiv \bigwedge_{i=1}^k (s_i \in X_i \land t_i \in X_i)$,
- $\psi_{\mathrm{reach}}^{\mathrm{und}} \equiv \bigwedge_{i=1}^k \forall W_i\,\bigl((s_i \in W_i \land t_i \notin W_i) \to \exists x_i, y_i\,(x_i \in X_i \land y_i \in X_i \land x_i \in W_i \land y_i \notin W_i \land E_i^{\mathrm{und}}(x_i, y_i))\bigr)$,
- $\psi_{\mathrm{disj}}^{\mathrm{und}} \equiv \bigwedge_{1 \le i < j \le k} \forall u_{ij}, v_{ij}\,\neg\bigl(E_i^{\mathrm{und}}(u_{ij}, v_{ij}) \land E_j^{\mathrm{und}}(u_{ij}, v_{ij})\bigr)$.

### Proof of Correctness (Theorem 2)

**Soundness ($\Rightarrow$).** Let $D_i^{\mathrm{und}} = (X_i, \{\{x, y\} : E_i^{\mathrm{und}}(x, y)\})$. By $\psi_{\mathrm{term}}^{\mathrm{und}}$ and $\psi_{\mathrm{reach}}^{\mathrm{und}}$, the same reachable-set argument as Theorem 1 Step 1 shows that $D_i^{\mathrm{und}}$ contains a simple $s_i$–$t_i$ path $P_i$ for each $i \in [k]$ (if $s_i = t_i$, $P_i = (s_i)$ with $E(P_i) = \emptyset$). By $\psi_{\mathrm{disj}}^{\mathrm{und}}$, the edge sets $E(D_1^{\mathrm{und}}), \dots, E(D_k^{\mathrm{und}})$ are pairwise disjoint; since $E(P_i) \subseteq E(D_i^{\mathrm{und}}) \subseteq E(G)$, the paths $P_1, \dots, P_k$ are pairwise edge-disjoint simple $s_i$–$t_i$ paths in $G$.

**Completeness ($\Leftarrow$).** Choose $k$ pairwise edge-disjoint simple $s_i$–$t_i$ paths $(P_1, \dots, P_k)$ minimizing $\sum_{i=1}^k |E(P_i)|$. Let $H := (V, \bigcup_{i=1}^k E(P_i))$; then $\deg_H(v) \le 2k$ for every $v \in V$. Define the conflict graph $H^+$ on $V$ by putting $\{v, w\} \in E(H^+)$ ($v \neq w$) whenever $v$ and $w$ share a common neighbor $u$ in $H$. For each $v \in V$, there are at most $2k$ choices for $u \in N_H(v)$ and at most $2k - 1$ choices for $w \in N_H(u) \setminus \{v\}$, so $\Delta(H^+) \le 2k(2k-1) = 4k^2 - 2k$. Thus greedy coloring yields a proper coloring $\mathrm{col}: V \to [C_{\mathrm{und}}]$ of $H^+$ with $C_{\mathrm{und}} = 4k^2 - 2k + 1$ colors.

Set $X_i := V(P_i)$, $C_b := \{v \in V : \mathrm{col}(v) = b\}$, and $F_{i,b} := \{u \in X_i : \exists v \in N_{P_i}(u),\;\mathrm{col}(v) = b\}$.
- Clearly every edge $\{u, v\} \in E(P_i)$ satisfies $E_i^{\mathrm{und}}(u, v)$ (since $v \in N_{P_i}(u)$ and $u \in N_{P_i}(v)$).
- Conversely, take any edge $\{u, w\} \in E(G)$ with $u, w \in X_i$ and $\{u, w\} \notin E(P_i)$. (Since $G$ is simple, $u \neq w$.) Then $\{u, w\}$ is a chord between two non-adjacent vertices of the simple path $P_i$, so replacing the subpath of $P_i$ between $u$ and $w$ by $\{u, w\}$ strictly reduces $|E(P_i)|$. By minimality of $\sum_{j=1}^k |E(P_j)|$, the edge $\{u, w\}$ must belong to $E(P_j)$ for some $j \neq i$, hence $\{u, w\} \in E(H)$. Since $u$ lies on $P_i$ and $P_i$ has length at least $2$ (it contains two non-adjacent vertices $u, w$), $u$ has at least one neighbor $v \in N_{P_i}(u) \subseteq N_H(u)$, and every such $v$ satisfies $v \neq w$ (because $\{u, w\} \notin E(P_i)$). Thus $\{v, w\} \in E(H^+)$ for every $v \in N_{P_i}(u)$, so $\mathrm{col}(w) \neq \mathrm{col}(v)$ for all $v \in N_{P_i}(u)$. Hence $u \notin F_{i, \mathrm{col}(w)}$, and because $C_1, \dots, C_{C_{\mathrm{und}}}$ are pairwise disjoint, $E_i^{\mathrm{und}}(u, w)$ is false.

Therefore $E(D_i^{\mathrm{und}}) = E(P_i)$ identically for every $i \in [k]$. Since $P_1, \dots, P_k$ are pairwise edge-disjoint $s_i$–$t_i$ paths, $\psi_{\mathrm{term}}^{\mathrm{und}}$, $\psi_{\mathrm{reach}}^{\mathrm{und}}$, and $\psi_{\mathrm{disj}}^{\mathrm{und}}$ all hold.

### Prenex Normal Form and Exact Alternation Depth (Theorem 2)

Pulling quantifiers across the three conjuncts yields the prenex prefix:
$$\exists(\vec{X}, \vec{C}, \vec{F})\;\forall(W_1, \dots, W_k, u_{ij}, v_{ij})\;\exists(x_1, y_1, \dots, x_k, y_k)\;\psi_{\mathrm{QF}}^{\mathrm{und}}.$$
- **Full (FO+MSO) quantifier alternation depth:** $3$ ($\Sigma_3$: $\exists\forall\exists$), independent of $k$.
- **MSO set-quantifier alternation depth:** $2$ ($\Sigma_2^{\mathrm{MSO}}$: $\exists(\text{sets})\,\forall(\text{sets})$), independent of $k$. $\blacksquare$

---

## Remark on Algorithmic Consequence and Non-Claims

1. While both $\Phi_k^{\mathrm{dir}}$ and $\Phi_k^{\mathrm{und}}$ achieve **constant** quantifier alternation depth (hence bounded tower height when converted to tree automata via Courcelle–Makowsky–Rotics (2000; Ref. [3] of Ganian et al.)), the number of existentially quantified vertex sets is $O(k^3)$, so the resulting automaton state space still depends exponentially (with a fixed, $k$-independent tower height) on $k^3$ and the clique-width. We do not claim a single-exponential $2^{O(k)} n$ algorithm (Question 19 asks strictly for fixed quantifier alternation depth of an $\mathrm{MSO}_1$ description).
2. As in Theorem 17 / Corollary 18 of Ganian–Hliněný–Obdržálek, the theorem applies to finite simple (di)graphs (excluding self-loops and parallel edges, VoR §2, p. 405); multigraphs with parallel edges are outside the scope of $\mathrm{MSO}_1$ (which has only the binary vertex-adjacency predicate). If self-loops were permitted, Theorem 1 would hold verbatim, while in Theorem 2 a self-loop $(u, u)$ can satisfy $E_i^{\mathrm{und}}(u, u)$ (so $E(D_i^{\mathrm{und}}) = E(P_i)$ requires simplicity), though it can enter at most one $D_i^{\mathrm{und}}$ (since $N_{P_i}(u) \cap N_{P_j}(u) = \emptyset \implies \mathrm{col}(N_{P_i}(u)) \cap \mathrm{col}(N_{P_j}(u)) = \emptyset$) and is trivially excluded by conjoining $x \neq y$ to $E_i^{\mathrm{und}}(x, y)$ at zero alternation cost.
