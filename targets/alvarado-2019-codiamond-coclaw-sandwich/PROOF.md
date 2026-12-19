# $\mathsf{NP}$-Completeness of the $\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}$-Free Graph Sandwich Problem

## Definitions and Structural Characterization

All graphs considered are finite, simple, and undirected. For a graph $G = (V, E)$, let $N_G(v) = \{u \in V : uv \in E\}$ and let $\overline{G} = (V, \binom{V}{2} \setminus E)$ denote the complement of $G$. We write:
- $K_r$ for the complete graph on $r$ vertices, $C_4$ for the $4$-cycle, and $P_3$ for the $3$-vertex path;
- $\mathrm{diamond}$ for the unique $4$-vertex simple graph with $5$ edges ($K_4$ minus an edge), whose complement is $\overline{\mathrm{diamond}} = K_2 + 2K_1$ ($1$ edge);
- $\mathrm{claw} = K_{1,3}$ for the $4$-vertex star (degree sequence $(1,1,1,3)$), whose complement is $\overline{\mathrm{claw}} = K_3 + K_1$ (degree sequence $(0,2,2,2)$).

By complementation, $G \in \mathcal{SW}_{\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}}(G_1, G_2) \iff \overline{G} \in \mathcal{SW}_{\{\mathrm{diamond}, \mathrm{claw}\}}(\overline{G_2}, \overline{G_1})$, so the polynomial-time involution $(G_1, G_2) \mapsto (\overline{G_2}, \overline{G_1})$ reduces $\mathrm{SP}(\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}\text{-free})$ and $\mathrm{SP}(\{\mathrm{diamond}, \mathrm{claw}\}\text{-free})$ to each other.

**Fact 1 (Neighborhood characterization).** *A finite simple graph $G = (V, E)$ is $\{\mathrm{diamond}, \mathrm{claw}\}$-free if and only if for every vertex $v \in V$, the induced subgraph $G[N_G(v)]$ is a disjoint union of at most two cliques (i.e., $K_a + K_b$ for integers $a, b \ge 0$, where $K_0$ denotes the empty graph, so an edgeless neighborhood has size at most $2$).*

*Proof.* $G$ contains an induced $\mathrm{diamond}$ iff some vertex $v$ has an induced $P_3$ in $G[N_G(v)]$; a graph is $P_3$-free iff every connected component is a clique. $G$ contains an induced $\mathrm{claw}$ iff some vertex $v$ has an independent set of size $3$ in $G[N_G(v)]$; a disjoint union of cliques has independence number at most $2$ iff it has at most $2$ connected components. $\square$

**Fact 2 ($C_4$-switches and port gluing).** *Let $G$ be a $\{\mathrm{diamond}, \mathrm{claw}\}$-free graph.*
1. *(Binary state.)* If $C = (a, b, c, d)$ is a $4$-cycle in $G$ (i.e., $ab, bc, cd, da \in E$), then $ac \in E \iff bd \in E$. (Otherwise $\{a, b, c, d\}$ has exactly $5$ edges and induces $\mathrm{diamond}$.) Define $\sigma(C) := 1$ if $G[C] \cong K_4$, and $\sigma(C) := 0$ if $G[C] \cong C_4$.
2. *(Negation across a shared edge.)* Suppose two $4$-cycles $C = (a, b, c, d)$ and $C' = (a, b, c', d')$ in $G$ share the edge $ab$ (with $\{c, d\} \cap \{c', d'\} = \emptyset$) and satisfy $cc', cd', dc', dd' \notin E$. Then $\sigma(C) + \sigma(C') = 1$.
   - If $\sigma(C) = \sigma(C') = 1$, then $\{a, b, c, c'\}$ has edges $ab, ac, bc, ac', bc'$ and non-edge $cc'$, inducing $\mathrm{diamond}$.
   - If $\sigma(C) = \sigma(C') = 0$, then $\{a, b, d, d'\}$ has edges $ab, ad, ad'$ and non-edges $bd, bd', dd'$, inducing $\mathrm{claw}$ centered at $a$.

---

## Theorem ($\mathsf{NP}$-Completeness)

**Theorem.** *The $\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}$-free Graph Sandwich Problem (decision version) — and equivalently the $\{\mathrm{diamond}, \mathrm{claw}\}$-free Graph Sandwich Problem — is $\mathsf{NP}$-complete.*

### Proof

**Membership in $\mathsf{NP}$.** Given $(G_1, G_2)$ on $n = |V|$ vertices, guess $E$ with $E(G_1) \subseteq E \subseteq E(G_2)$ and check in $O(n^4)$ deterministic time that no $4$-vertex subset induces $\overline{\mathrm{diamond}}$ ($1$ edge) or $\overline{\mathrm{claw}}$ (degree sequence $(0,2,2,2)$).

**$\mathsf{NP}$-hardness.** We reduce from **`3-SAT`** (Cook 1971 / Karp 1972). Let $\Phi$ be a `3-SAT` formula with variables $x_1, \dots, x_n$ and clauses $K_1, \dots, K_m$, where each clause is $K_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ and each literal $\ell_{j,r}$ is either $x_i$ or $\neg x_i$.

#### Step 1: Reduction to ternary relation $R(a, b, c) \iff a + b + c \neq 1$

Define $R \subseteq \{0, 1\}^3$ by
$$R := \{(0,0,0),\; (0,1,1),\; (1,0,1),\; (1,1,0),\; (1,1,1)\} = \{(a, b, c) \in \{0, 1\}^3 : a + b + c \neq 1\}.$$
For every $(a, b, c) \in \{0, 1\}^3$, we claim:
$$\exists t \in \{0, 1\} : \; (a, a, t) \in R \;\text{ and }\; (b, c, 1 - t) \in R \iff a \lor b \lor c.$$
Indeed:
- If $(a, b, c) = (0, 0, 0)$, then $(0, 0, t) \in R$ forces $t = 0$, giving $(0, 0, 1) \notin R$.
- If $a = 0$ and $b + c \ge 1$, take $t = 0$: then $(0, 0, 0) \in R$ and $b + c + 1 \ge 2 \neq 1$, so $(b, c, 1) \in R$.
- If $a = 1$ and $b + c = 0$, take $t = 1$: then $(1, 1, 1) \in R$ and $(0, 0, 0) \in R$.
- If $a = 1$ and $b + c \ge 1$, take $t = 0$: then $(1, 1, 0) \in R$ and $b + c + 1 \ge 2 \neq 1$, so $(b, c, 1) \in R$.

Thus, introducing one fresh Boolean variable $t_j$ per clause $K_j$ and replacing $K_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ by the two constraints
$$R(\ell_{j,1},\, \ell_{j,1},\, t_j) \qquad \text{and} \qquad R(\ell_{j,2},\, \ell_{j,3},\, \neg t_j)$$
yields an equisatisfiable instance $\Psi$ of $\mathrm{CSP}(\{0,1\}; R)$ with literals (positive or negated variables) over $N = n + m$ variables and $2m$ constraints.

#### Step 2: The three modular gadgets for $\mathrm{SP}(\{\mathrm{diamond}, \mathrm{claw}\}\text{-free})$

Each gadget below is defined by a vertex set, required edges (mandatory in $G_1$), optional pairs (in $E(G_2) \setminus E(G_1)$), and forbidden pairs (absent from $G_2$). Every gadget has designated **port edges** (pairwise vertex-disjoint required edges). Whenever two gadgets are **glued** along a port edge $e = uv$, we identify the two endpoints of $e$ and forbid all pairs of vertices not contained in any single gadget (so the two gadgets share only $e$, and every pair with one vertex exclusively in the first gadget and one exclusively in the second is forbidden, while internal optional pairs of a third gadget — such as $56$ inside $\mathcal{F}$ — remain optional).

1. **Inverter / wire gadget $\mathcal{W}(p_1, p_2)$ ($4$ vertices):** A single $4$-cycle $C = (u_0, u_1, u_2, u_3)$ with required edges $u_0 u_1, u_1 u_2, u_2 u_3, u_3 u_0$, optional chords $u_0 u_2, u_1 u_3$, and two opposite port edges $p_1 = u_0 u_1$ and $p_2 = u_2 u_3$. Its state is $s = \sigma(C) \in \{0, 1\}$. (By Fact 2(2), gluing $\mathcal{W}$ to a port of state $x$ forces $s = 1 - x$, and any second gadget glued to $p_2$ receives state $1 - s = x$.)

2. **3-port fanout gadget $\mathcal{F}(p_1, p_2, p_3)$ ($10$ vertices):** Four $4$-cycles sharing edges around a central cycle $C_0$:
   $$C_0 = (0,1,2,3), \qquad C_1 = (0,1,5,4), \qquad C_2 = (1,2,7,6), \qquad C_3 = (2,3,9,8).$$
   - *Required edges:* the $13$ edges of $C_0 \cup C_1 \cup C_2 \cup C_3$.
   - *Optional pairs:* the two chords of each $C_r$ ($r = 0,1,2,3$), and all pairs between distinct petal exteriors $\{4,5\}, \{6,7\}, \{8,9\}$.
   - *Forbidden pairs:* all remaining pairs (namely $\{4,5\} \times \{2,3\}$, $\{6,7\} \times \{0,3\}$, and $\{8,9\} \times \{0,1\}$).
   - *External ports:* the three pairwise vertex-disjoint edges $p_1 = 45$, $p_2 = 67$, $p_3 = 89$.
   - *Soundness:* In any $\{\mathrm{diamond}, \mathrm{claw}\}$-free completion, Fact 2(2) applied to the shared edges $01$, $12$, and $23$ forces $\sigma(C_1) = \sigma(C_2) = \sigma(C_3) = 1 - \sigma(C_0)$. Define the gadget's value as $x_{\mathcal{F}} := \sigma(C_0) \in \{0, 1\}$. Any external $4$-cycle $C'$ glued to any port $p_r$ ($r \in \{1, 2, 3\}$) satisfies $\sigma(C') = 1 - \sigma(C_r) = x_{\mathcal{F}}$ by Fact 2(2).
   - *Completeness (internal completion for any $x_{\mathcal{F}} \in \{0, 1\}$):*
     - If $x_{\mathcal{F}} = 0$: set $\sigma(C_0) = 0$ and $\sigma(C_1) = \sigma(C_2) = \sigma(C_3) = 1$ (add chords $05, 14, 17, 26, 29, 38$; no edges between $\{4,5\},\{6,7\},\{8,9\}$).
     - If $x_{\mathcal{F}} = 1$: set $\sigma(C_0) = 1$ and $\sigma(C_1) = \sigma(C_2) = \sigma(C_3) = 0$ (add chords $02, 13$ and the two cross-edges $56$ and $78$).

3. **Ternary relation gadget $\mathcal{R}(p_1, p_2, p_3)$ ($12$ vertices):** Three disjoint $4$-cycles linked by a triangle-free ring:
   $$C_1 = (0,1,2,3), \qquad C_2 = (4,5,6,7), \qquad C_3 = (8,9,10,11).$$
   - *Required edges:* the $12$ edges of $C_1 \cup C_2 \cup C_3$, plus the three bridge edges $14, 58, 90$.
   - *Optional pairs:* the two chords of each $C_r$ ($r = 1,2,3$), and all remaining pairs inside the $6$-vertex core $S := \{0, 1, 4, 5, 8, 9\}$.
   - *Forbidden pairs:* all pairs between $\{2,3\}, \{6,7\}, \{10,11\}$ and vertices outside their own $C_r$.
   - *External ports:* the three pairwise vertex-disjoint edges $p_1 = 23$, $p_2 = 67$, $p_3 = 10\,11$.
   - *Soundness:* Write $y_r := \sigma(C_r) \in \{0, 1\}$ for $r \in \{1, 2, 3\}$. We claim $(y_1, y_2, y_3) \in R$, i.e., $y_1 + y_2 + y_3 \neq 1$. By cyclic symmetry of $(C_1, C_2, C_3)$ and the bridges $(14, 58, 90)$, suppose for contradiction that $(y_1, y_2, y_3) = (1, 0, 0)$ (so $C_1 \cong K_4$ and $C_2 \cong C_3 \cong C_4$):
     1. On $\{4, 1, 5, 7\}$: $41, 45, 47 \in E$, while $57 \notin E$ ($C_2 \cong C_4$) and $17 \notin E$ (forbidden). By $\mathrm{claw}$-freeness, **$15 \in E$**.
     2. On $\{5, 4, 6, 8\}$: $54, 56, 58 \in E$, while $46 \notin E$ ($C_2 \cong C_4$) and $68 \notin E$ (forbidden). By $\mathrm{claw}$-freeness, **$48 \in E$**.
     3. On $\{1, 4, 5, 8\}$: the five edges $14, 45, 58, 15, 48$ are all present. By $\mathrm{diamond}$-freeness, **$18 \in E$**.
     4. On $\{8, 5, 9, 11\}$: $85, 89, 8\,11 \in E$, while $9\,11 \notin E$ ($C_3 \cong C_4$) and $5\,11 \notin E$ (forbidden). By $\mathrm{claw}$-freeness, **$59 \in E$**.
     5. On $\{9, 8, 10, 0\}$: $98, 9\,10, 90 \in E$, while $8\,10 \notin E$ ($C_3 \cong C_4$) and $10\,0 \notin E$ (forbidden). By $\mathrm{claw}$-freeness, **$80 \in E$**.
     6. Now on $\{1, 0, 2, 8\}$: the five edges $01, 02, 12$ ($C_1 \cong K_4$), $18$ (step 3), and $08$ (step 5) are all present, while $28 \notin E$ (forbidden), inducing $\mathrm{diamond}$ — a contradiction!
     *(Also, any external $4$-cycle $C'$ glued to port $p_r$ satisfies $\sigma(C') = 1 - y_r$ by Fact 2(2).)*
   - *Completeness (internal completion for any $(y_1, y_2, y_3) \in R$):*
     - $(y_1, y_2, y_3) = (0, 0, 0)$: keep $C_1, C_2, C_3 \cong C_4$ and make $S = \{0,1,4,5,8,9\}$ a clique $K_6$ (add the $9$ missing pairs in $S$).
     - $(y_1, y_2, y_3) = (1, 1, 1)$: make $C_1, C_2, C_3 \cong K_4$ and add no extra edges inside $S$ (keep only the bridges $14, 58, 90$).
     - $(y_1, y_2, y_3) = (0, 1, 1)$: keep $C_1 \cong C_4$, make $C_2, C_3 \cong K_4$, and add the three core edges $04, 19, 49$ (so $\{0,1,4,9\}$ induces $K_4$, since $01, 14, 90$ are already required).
     - $(y_1, y_2, y_3) = (1, 0, 1)$ and $(1, 1, 0)$: cyclic shifts of $(0, 1, 1)$ by $1$ and $2$ (adding $48, 51, 81$ and $80, 95, 05$ respectively).

#### Step 3: Assembling the global sandwich instance $(G_1, G_2)$

Given the equisatisfiable $\mathrm{CSP}(\{0,1\}; R)$ instance $\Psi$ with $2m$ constraints over $N = n + m$ variables:
1. For each constraint $c_q = R(\ell_{q,1}, \ell_{q,2}, \ell_{q,3})$ ($q = 1, \dots, 2m$), instantiate one copy $\mathcal{R}_q$ of the relation gadget $\mathcal{R}$.
2. For each variable $v$ appearing $k_v \ge 1$ times across all constraints of $\Psi$, instantiate a rooted binary tree of $\mathcal{F}$ (fanout) gadgets providing at least $k_v$ free, pairwise vertex-disjoint external ports:
   - Start with one root gadget $\mathcal{F}_{v,\mathrm{root}}$ (representing value $x_v$, having $3$ free ports $p_1, p_2, p_3$ of parity $\pi(p_r) = 0$).
   - Whenever more free ports are needed, take a fresh gadget $\mathcal{F}'$ and glue its port **$p_1' = 4'5'$** onto a free port $p$ of an existing gadget $\mathcal{F}$ (this consumes $1$ free port and creates $2$ new free ports $p_2' = 6'7'$ and $p_3' = 8'9'$ — a net gain of $+1$ free port!). By Fact 2(2) applied to the shared edge $p = p_1'$, petal $C_1'$ of $\mathcal{F}'$ is forced to state $x_v \oplus \pi(p)$, so $\mathcal{F}'$'s central cycle $C_0'$ gets value $x_{\mathcal{F}'} = 1 - (x_v \oplus \pi(p)) = x_v \oplus (1 - \pi(p))$. Thus the two new free ports $p_2', p_3'$ have parity $\pi(p_2') = \pi(p_3') = 1 - \pi(p)$ (meaning any $4$-cycle glued directly to $p_2'$ or $p_3'$ is forced to state $x_v \oplus (1 - \pi(p))$).
   - For each of the $k_v$ literal occurrences $\ell_{q,r}$ of variable $v$ (with desired sign $\beta = 0$ if $\ell_{q,r} = v$, $\beta = 1$ if $\ell_{q,r} = \neg v$), pick a distinct free port $p$ of $v$'s fanout tree and connect it to port $p_r$ of $\mathcal{R}_q$ using **one or two fresh inverter gadgets $\mathcal{W}$** (never identifying $p$ directly with $p_r$, so no two ports of $\mathcal{F}$ ever touch the same $\mathcal{R}_q$ and no two gadgets ever share more than a single port edge!):
     - If $\pi(p) \neq \beta$: insert **one** inverter $\mathcal{W}(p, p_r)$, forcing $\sigma(\mathcal{W}) = x_v \oplus \pi(p)$ and hence $y_{q,r} = 1 - \sigma(\mathcal{W}) = x_v \oplus (1 - \pi(p)) = x_v \oplus \beta$.
     - If $\pi(p) = \beta$: introduce a fresh required edge $m = (m_1, m_2)$ and insert **two** inverters $\mathcal{W}_1(p, m)$ and $\mathcal{W}_2(m, p_r)$ in series, forcing $\sigma(\mathcal{W}_1) = x_v \oplus \pi(p)$, $\sigma(\mathcal{W}_2) = 1 - (x_v \oplus \pi(p))$, and hence $y_{q,r} = 1 - \sigma(\mathcal{W}_2) = x_v \oplus \pi(p) = x_v \oplus \beta$.
   - Any unused free port of any fanout tree is simply left unglued.
3. All pairs of vertices not belonging to the same gadget instance are **forbidden** (absent from $G_2$). (Because every connection between a fanout port and a relation gadget goes through one or two $\mathcal{W}$ gadgets, the intra-gadget forbidden pairs of every gadget are pairwise compatible: two distinct gadgets share at most one required port edge $e = uv$, and every required/optional edge inside either gadget either equals $e$ or has at least one endpoint outside the other gadget.)

The total number of vertices is $O(n + m)$, and constructing $(G_1, G_2)$ (or its complement $(\overline{G_2}, \overline{G_1})$ for $\mathrm{SP}(\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}\text{-free})$) takes polynomial time. Notice that every port edge of every gadget is shared by at most two $4$-cycles, and no two gadgets share any vertex outside their unique glued port edge.

#### Step 4: Soundness (yes-instance $\implies \Phi$ is satisfiable)

Suppose $G \in \mathcal{SW}_{\{\mathrm{diamond}, \mathrm{claw}\}}(G_1, G_2)$. For each variable $v$ occurring in $\Psi$, define $x_v := \sigma(C_0(\mathcal{F}_{v,\mathrm{root}})) \in \{0, 1\}$ (and assign unused variables arbitrarily). By induction down $v$'s fanout tree using $\mathcal{F}$'s soundness (each child $\mathcal{F}'$ attached via $p_1' = 4'5'$ has value $1 - (x_v \oplus \pi(p))$ and new free ports of parity $1 - \pi(p)$), every free port $p$ of parity $\pi(p)$ forces any $4$-cycle glued to $p$ to have state $x_v \oplus \pi(p)$. Passing through one inverter $\mathcal{W}$ (when $\pi(p) \neq \beta$) or two inverters $\mathcal{W}_1, \mathcal{W}_2$ (when $\pi(p) = \beta$) forces the corresponding $C_r$ inside $\mathcal{R}_q$ to have state $y_{q,r} = x_v \oplus \beta$, matching the literal $\ell_{q,r}$. By $\mathcal{R}$'s soundness, every constraint $c_q$ satisfies $(y_{q,1}, y_{q,2}, y_{q,3}) \in R$. Thus $(x_v)$ satisfies $\Psi$, so restricting to $x_1, \dots, x_n$ satisfies $\Phi$.

#### Step 5: Completeness ($\Phi$ is satisfiable $\implies$ yes-instance)

Suppose $(x_1, \dots, x_n)$ satisfies $\Phi$. Extend it to a satisfying assignment $(x_v)$ of $\Psi$ via Step 1. Set each gadget's state accordingly:
- Each fanout gadget $\mathcal{F}$ in $v$'s tree gets value $x_v \oplus (\mathrm{depth}(\mathcal{F}) \bmod 2)$ and its prescribed internal completion from Step 2(2).
- Each single inverter $\mathcal{W}(p, p_r)$ gets state $x_v \oplus \pi(p)$; each double inverter pair $\mathcal{W}_1(p, m), \mathcal{W}_2(m, p_r)$ gets states $x_v \oplus \pi(p)$ and $1 - (x_v \oplus \pi(p))$ respectively (adding a cycle's two chords iff its state is $1$).
- Each relation gadget $\mathcal{R}_q$ gets states $(y_{q,1}, y_{q,2}, y_{q,3}) \in R$ matching the values of its three literals under $(x_v)$, and its prescribed internal completion from Step 2(3).

Every required edge is present, no forbidden pair is added (by Step 3(3), no two distinct gadgets share any non-port pair, and each gadget's own completion respects its internal forbidden pairs), and at every glued port edge $e = uv$ joining two $4$-cycles $C_a, C_b$, we have $\sigma(C_a) + \sigma(C_b) = 1$.

To verify that $G$ is $\{\mathrm{diamond}, \mathrm{claw}\}$-free, by Fact 1 it suffices to check that for **every vertex $w \in V(G)$**, the open neighborhood $G[N_G(w)]$ is a disjoint union of at most two cliques ($K_a + K_b$ with $a, b \ge 0$). We check every vertex type explicitly:

1. **Internal (non-port) vertices** (all neighbors lie inside one gadget):
   - In $\mathcal{F}$ at state $0$ ($C_0=C_4$, petals $K_4$): $N_G(0) = \{1, 4, 5\} \sqcup \{3\}$ ($K_3 + K_1$); $N_G(1) = \{0, 4, 5\} \sqcup \{2, 6, 7\}$ ($K_3 + K_3$); $N_G(2) = \{1, 6, 7\} \sqcup \{3, 8, 9\}$ ($K_3 + K_3$); $N_G(3) = \{2, 8, 9\} \sqcup \{0\}$ ($K_3 + K_1$).
   - In $\mathcal{F}$ at state $1$ ($C_0=K_4$, petals $C_4$, extra $56, 78$): $N_G(0) = \{1, 2, 3\} \sqcup \{4\}$ ($K_3 + K_1$); $N_G(1) = \{0, 2, 3\} \sqcup \{5, 6\}$ ($K_3 + K_2$, since $56 \in E$); $N_G(2) = \{0, 1, 3\} \sqcup \{7, 8\}$ ($K_3 + K_2$, since $78 \in E$); $N_G(3) = \{0, 1, 2\} \sqcup \{9\}$ ($K_3 + K_1$).
   - In $\mathcal{R}$ at $(0, 0, 0)$ ($S = K_6$, $C_r = C_4$): $N_G(0) = \{1, 4, 5, 8, 9\} \sqcup \{3\}$ ($K_5 + K_1$), and symmetrically $K_5 + K_1$ for all $w \in S$.
   - In $\mathcal{R}$ at $(1, 1, 1)$ (bridges $14, 58, 90$, $C_r = K_4$): $N_G(0) = \{1, 2, 3\} \sqcup \{9\}$ ($K_3 + K_1$), and symmetrically $K_3 + K_1$ for all $w \in S$.
   - In $\mathcal{R}$ at $(0, 1, 1)$ ($C_1 = C_4, C_2 = C_3 = K_4$, core edges $04, 19, 49$, so $\{0,1,4,9\} \cong K_4$):
     $N_G(0) = \{1, 4, 9\} \sqcup \{3\}$ ($K_3 + K_1$);
     $N_G(1) = \{0, 4, 9\} \sqcup \{2\}$ ($K_3 + K_1$);
     $N_G(4) = \{0, 1, 9\} \sqcup \{5, 6, 7\}$ ($K_3 + K_3$);
     $N_G(5) = \{4, 6, 7\} \sqcup \{8\}$ ($K_3 + K_1$);
     $N_G(8) = \{5\} \sqcup \{9, 10, 11\}$ ($K_1 + K_3$);
     $N_G(9) = \{0, 1, 4\} \sqcup \{8, 10, 11\}$ ($K_3 + K_3$).
     (And $(1, 0, 1)$, $(1, 1, 0)$ follow by cyclic symmetry.)

2. **Port vertices** $w$ on a glued port edge $e = ww'$ shared by two $4$-cycles $C_a$ (state $0$) and $C_b$ (state $1$, so $G[C_b] = \{w, w', b_1, b_2\} \cong K_4$):
   - From $C_b$ (and its own gadget): because a gadget whose port cycle is in state $1$ has no extra cross-edges incident to that port, $w$'s neighbors in $C_b$'s gadget are exactly the clique $\{w', b_1, b_2\} \cong K_3$, with no edges from $\{b_1, b_2\}$ to anything outside $C_b$'s gadget.
   - From $C_a$ (state $0$) and its gadget: $w$ sees $w'$ (already counted) and one vertex $a_1 \in C_a \setminus e$ (non-adjacent to $w'$), plus at most one extra neighbor $z$ inside $C_a$'s gadget (occurring only when $C_a$ is a petal of $\mathcal{F}$ at state $1$: $(w, a_1, z) \in \{(5,1,6), (6,1,5), (7,2,8), (8,2,7)\}$). In every one of those four cases, $a_1 z \in E$, while $z$ has no edges to $\{w', b_1, b_2\}$.
   - Hence $G[N_G(w)]$ is either $\{w', b_1, b_2\} \sqcup \{a_1\} \cong K_3 + K_1$ or $\{w', b_1, b_2\} \sqcup \{a_1, z\} \cong K_3 + K_2$.
   - Any **unglued** port vertex $w$ has its open neighborhood equal to an induced subgraph of the above (deleting $\{b_1, b_2\}$), hence a disjoint union of at most two cliques.

By Fact 1, $G$ is $\{\mathrm{diamond}, \mathrm{claw}\}$-free! Therefore $G \in \mathcal{SW}_{\{\mathrm{diamond}, \mathrm{claw}\}}(G_1, G_2)$ (and $\overline{G} \in \mathcal{SW}_{\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}}(\overline{G_2}, \overline{G_1})$).

Since the reduction runs in polynomial time, both $\mathrm{SP}(\{\mathrm{diamond}, \mathrm{claw}\}\text{-free})$ and $\mathrm{SP}(\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}\text{-free})$ are $\mathsf{NP}$-complete. $\square$
