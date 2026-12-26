# Proof: $\mathrm{MS}_1$-Transduction Definability of Tutte Decomposition on Simple $2$-Connected Graphs

**Target:** Bruno Courcelle, *The Monadic Second-Order Logic of Graphs XVI: Canonical Graph Decompositions*, *Logical Methods in Computer Science* **2**(2:2), 2006, pp. 1–46, Section 3.2, Open Question (p. 27) (`doi:10.2168/LMCS-2(2:2)2006`, `arXiv:cs/0510066v3`).

**Answer:** **YES.** Under the paper's definition of monadic second-order ($\mathrm{MS}$) transductions (Appendix 1, pp. 42–43), there exists a $4$-copying, domain-extending **$\mathrm{MS}_1$ transduction** $\tau$ with $4$ vertex-set parameters (and **no** edge-set quantification, **no** auxiliary linear order or edge orientation, and **no** modulo-counting predicates $\mathrm{C}_m$) that maps every finite simple $2$-connected undirected graph $G = \langle V_G, edg_G \rangle$ to the structure
$$\mathrm{Dec}_T(G) = \langle V_G \cup N_T,\, edg_G,\, edg_T,\, box_T \rangle,$$
where $T = (N_T, edg_T)$ is the canonical Tutte decomposition tree of $G$ and $box_T(v, t)$ holds iff $v$ belongs to the component graph $G_t$. Moreover, every valid choice of parameters yields a structure isomorphic to $\mathrm{Dec}_T(G)$ via an isomorphism that is the identity on $V_G$ (so $\tau$ is functional up to isomorphism, just as in the edge-contraction example on pp. 43–44).

*(As a clarifying remark in Section 5, we also note that a **parameter-less** $\mathrm{MS}_1$ — or even $\mathrm{MS}_2$ — transduction cannot exist, as shown by a symmetric $2$-orbit cycle of $K_4^-$ components whose vertex orbits have sizes $2m, 2m$ and whose edge orbits have sizes $m, m, 4m$, while $|N_T| = m + 1$. Thus the paper's Appendix 1 definition of parameterized $\mathrm{MS}$ transductions is essential.)*

---

## 1. Preliminaries and Exact Definitions

We follow Courcelle (2006) verbatim:

- **Input structure:** A finite simple, loop-free, undirected $2$-connected graph $G = \langle V_G, edg_G \rangle$ with $|V_G| \ge 2$ (where $edg_G \subseteq V_G \times V_G$ is irreflexive and symmetric). Note that the property of being such a graph is itself $\mathrm{MS}_1$-definable:
  $$\mathrm{Simple2Conn} \;\equiv\; \exists x, y\,(x \neq y) \;\land\; \forall x\,\neg edg_G(x, x) \;\land\; \forall x, y\,(edg_G(x, y) \to edg_G(y, x)) \;\land\; \mathrm{Conn}(V_G) \;\land\; \forall z\,\mathrm{Conn}(V_G \setminus \{z\}),$$
  where $\mathrm{Conn}(S)$ is the standard $\mathrm{MS}_1$ formula expressing that $G[S]$ is connected:
  $$\mathrm{Conn}(S) \;\equiv\; \forall Z\,\Big[\big(Z \subseteq S \land \exists x\,(x \in Z) \land \exists y\,(y \in S \land y \notin Z)\big) \implies \exists x, y\,(x \in Z \land y \in S \land y \notin Z \land edg_G(x, y))\Big].$$
  (This accepts $K_2$, since deleting either vertex leaves a single-vertex connected graph, and rejects $K_1$, disconnected graphs, and graphs with a cut-vertex.)

- **$2$-separations and Tutte decomposition (Definition 3.7, pp. 26–27; Theorem 3.6, p. 26):**
  A *$2$-separation* of $G$ is an unordered bipartition $\{A, B\}$ of its edge set $E_G$ such that $|A| \ge 2$, $|B| \ge 2$, and exactly two vertices $u, v \in V_G$ are incident with edges from both $A$ and $B$. The family $2\mathcal{S}(G)$ of all $2$-separations of $G$ is weakly partitive (p. 27, citing Cunningham–Edmonds [18]). Let $\mathrm{Good}(2\mathcal{S}(G))$ be the subfamily of *good* $2$-separations (those that do not overlap any member of $2\mathcal{S}(G)$, Definition 3.5, p. 25), where $\{A, B\}$ and $\{A', B'\}$ *overlap* iff all four intersections $A \cap A'$, $A \cap B'$, $B \cap A'$, $B \cap B'$ are nonempty.
  - When $|E_G| \ge 3$ (i.e., $|V_G| \ge 3$, since $G$ is simple and $2$-connected), let $T^+$ be the unrooted tree $T_{\mathrm{Good}(2\mathcal{S}(G))^+}$ of the family $\mathrm{Good}(2\mathcal{S}(G))^+ = \mathrm{Good}(2\mathcal{S}(G)) \cup \{\{\{e\}, E_G \setminus \{e\}\} : e \in E_G\}$ (pp. 25–26). Its leaves are the singletons $\{e\}$ ($e \in E_G$), and its internal nodes are the components $G_t$ of Tutte's unique canonical decomposition: by Theorem 3.6(3) (p. 26) and Tutte's uniqueness theorem (p. 27), every internal node $t$ has degree $k \ge 3$ in $T^+$ and is one of:
    - **S1 (complete / bond):** $G_t$ consists of $k \ge 3$ parallel edges between two distinct vertices $\{u, v\}$ (at most one real edge of $G$, since $G$ is simple);
    - **S3 (circular / cycle):** $G_t$ is a simple cycle of length $k \ge 3$ (so $|V(G_t)| = k \ge 3$);
    - **S2 (prime / $3$-connected):** $G_t$ is a $3$-connected graph with $k \ge 3$ edges and no $2$-separations. Since two parallel edges in a graph with $\ge 4$ edges form a $2$-separation and $3$ parallel edges form a bond (S1), $G_t$ is simple, every vertex has degree $\ge 3$, and thus $|V(G_t)| \ge 4$.
    Moreover, no two bonds share a marker edge and no two cycles share a marker edge (p. 27).
  - The canonical Tutte decomposition tree $T = (N_T, edg_T)$ is obtained from $T^+$ by deleting all leaves (the real edges of $G$). Its edges are in bijection with $\mathrm{Good}(2\mathcal{S}(G))$: every internal edge $e = \{s, t\}$ of $T^+$ corresponds to a marker edge shared by $G_s$ and $G_t$, splitting the leaves (real edges of $G$) into two sets $A, B$ with $\{A, B\} \in \mathrm{Good}(2\mathcal{S}(G))$ (since every node of $T^+$ has degree $\ge 3$, each side of an internal edge contains at least $2$ leaves). Conversely, every $\{A, B\} \in \mathrm{Good}(2\mathcal{S}(G))$ has $|A| \ge 2, |B| \ge 2$, hence splits $T^+$ along an internal edge (an edge of $T$).
  - When $G \cong K_2$ ($|V_G| = 2, |E_G| = 1$), $2\mathcal{S}(G) = \emptyset$ and $T$ consists of a single node $t_0$ with $edg_T = \emptyset$ and $box_T = V_G \times \{t_0\}$.

- **$\mathrm{MS}$ transductions (Appendix 1, pp. 42–43):**
  A $(Q, R)$-definition scheme with parameter set $W$ (a finite set of monadic vertex-set variables) and copying constant $k \ge 1$ is a tuple $\Delta = (\phi, \psi_1, \dots, \psi_k, (\theta_w)_{w \in Q^*_k})$ of $\mathrm{MS}(R, W)$ formulas defining, for each $R$-structure $S$ and $W$-assignment $\gamma$ with $(S, \gamma) \models \phi$, a $Q$-structure $\mathrm{def}_\Delta(S, \gamma)$ with domain $\{(d, i) \in D_S \times [k] : (S, \gamma, d) \models \psi_i\}$ and relations interpreted by $\theta_w$. Here $R = \{edg_G\}$ and $Q = \{edg_G, edg_T, box_T\}$ (all binary), with $k = 4$, $\psi_1(x_1) \equiv \mathrm{True}$ (domain-extending), and $W = \{R_1, R_2, P_2, P_3\}$.

---

## 2. Vertex-Based $\mathrm{MS}_1$ Encoding of $2$-Separations and Good Splits

Because $G$ is simple, each edge of $G$ is uniquely identified with an unordered pair $\{x, y\}$ satisfying $edg_G(x, y)$. This lets us quantify over edge sets of $2$-separations purely using two vertices $u, v$, one vertex set $U \subseteq V_G$, and a Boolean flag $b \in \{0, 1\}$.

For $u, v \in V_G$, $U \subseteq V_G$, and $b \in \{0, 1\}$, define the $\mathrm{FO}$ formula (symmetric in $x, y$):
$$\mathrm{in}_A(x, y;\, u, v, U, b) \;\equiv\; edg_G(x, y) \;\land\; \Big(x \in U \lor y \in U \lor \big(b = 1 \land ((x = u \land y = v) \lor (x = v \land y = u))\big)\Big).$$
Write $A(u, v, U, b) := \{\{x, y\} \in E_G : G \models \mathrm{in}_A(x, y;\, u, v, U, b)\}$, and let $\mathrm{Valid2Sep}(u, v, U, b)$ be the $\mathrm{FO}$ formula (with free variables $u, v, U$, expanded over the two constant values $b \in \{0, 1\}$) asserting:
1. $u \neq v$, and $u \notin U$, $v \notin U$;
2. $\forall x, y\,\big((x \in U \land edg_G(x, y) \land y \neq u \land y \neq v) \to y \in U\big)$ (i.e., $U$ is a union of connected components of $G \setminus \{u, v\}$);
3. if $b = 1$, then $edg_G(u, v)$;
4. $|A| \ge 2$ and $|E_G \setminus A| \ge 2$, expressed directly in $\mathrm{FO}$ by asserting existence of two distinct unordered edges satisfying $\mathrm{in}_A$ and two distinct unordered edges satisfying $edg_G \land \neg \mathrm{in}_A$;
5. both $u$ and $v$ are incident with at least one edge satisfying $\mathrm{in}_A$ and at least one edge satisfying $edg_G \land \neg \mathrm{in}_A$.

**Lemma 1 (Exact $\mathrm{MS}_1$ characterization of $2\mathcal{S}(G)$).** *For every finite simple $2$-connected graph $G$,*
$$\{A : \{A, E_G \setminus A\} \in 2\mathcal{S}(G)\} \;=\; \{A(u, v, U, b) : G \models \mathrm{Valid2Sep}(u, v, U, b)\}.$$
*Moreover, for each $A \in \{A : \{A, E_G \setminus A\} \in 2\mathcal{S}(G)\}$, the unordered pair $\{u, v\}$, the vertex set $U$, and the flag $b$ satisfying $\mathrm{Valid2Sep}(u, v, U, b)$ and $A = A(u, v, U, b)$ are uniquely determined by $A$: specifically, $\{u, v\} = V(A) \cap V(E_G \setminus A)$, $U = V(A) \setminus \{u, v\}$, and $b = 1$ iff $\{u, v\} \in A$.*

*Proof.*
- ($\supseteq$) Suppose $G \models \mathrm{Valid2Sep}(u, v, U, b)$, and let $A = A(u, v, U, b)$ and $B = E_G \setminus A$. By (4), $|A| \ge 2$ and $|B| \ge 2$. By (5), both $u$ and $v$ lie in $V(A) \cap V(B)$. Consider any $w \in V_G \setminus \{u, v\}$. If $w \in U$, every edge incident with $w$ satisfies $x \in U \lor y \in U$ and hence lies in $A$, so $w \notin V(B)$. If $w \notin U \cup \{u, v\}$, then for any neighbor $z$ of $w$ in $G$, we cannot have $z \in U$ (else (2) applied to $x = z, y = w$ would give $w \in U$), and $\{w, z\} \neq \{u, v\}$, so $\{w, z\} \in B$; thus $w \notin V(A)$. Therefore $V(A) \cap V(B) = \{u, v\}$ has size exactly $2$, so $\{A, B\} \in 2\mathcal{S}(G)$.
- ($\subseteq$) Let $\{A, B\} \in 2\mathcal{S}(G)$ with $V(A) \cap V(B) = \{u, v\}$ (so $u \neq v$). Define $U := V(A) \setminus \{u, v\}$ and let $b := 1$ if $\{u, v\} \in A$ (hence $edg_G(u, v)$), else $b := 0$. Conditions (1), (3), (4), (5) hold directly. For (2), if $x \in U$ and $edg_G(x, y)$ with $y \notin \{u, v\}$, then $x \in V(A) \setminus \{u, v\}$ implies $x \notin V(B)$, so $\{x, y\} \in A$, giving $y \in V(A) \setminus \{u, v\} = U$. To verify $A = A(u, v, U, b)$, take any edge $e = \{x, y\} \in E_G$: if $x \in U$ (or $y \in U$), then $e$ meets $V(A) \setminus \{u, v\}$ and cannot lie in $B$, so $e \in A$; if $x, y \notin U$ and $\{x, y\} = \{u, v\}$, then $e \in A \iff b = 1$; if $x, y \notin U$ and $\{x, y\} \neq \{u, v\}$, then some endpoint $w \in \{x, y\} \setminus \{u, v\}$ is outside $U$, so $w \notin V(A)$ and $e \notin A$.
- *Uniqueness:* In any tuple satisfying $\mathrm{Valid2Sep}(u, v, U, b)$ with $A = A(u, v, U, b)$, the proof above shows $\{u, v\} = V(A) \cap V(E_G \setminus A)$. Every $w \in U$ has degree $\ge 2$ in $G$ (by $2$-connectivity) and all its incident edges lie in $A$, so $w \in V(A) \setminus \{u, v\}$; conversely no $w \notin U \cup \{u, v\}$ lies in $V(A)$. Thus $U = V(A) \setminus \{u, v\}$, and $b = 1 \iff \{u, v\} \in A$. $\square$

*(Remark: In all formulas below, $\exists u, v, U, b\,(\cdots)$ abbreviates $\bigvee_{b \in \{0,1\}} \exists u\,\exists v\,\exists U\,(\cdots)$, and $\forall u, v, U, b\,(\cdots)$ abbreviates $\bigwedge_{b \in \{0,1\}} \forall u\,\forall v\,\forall U\,(\cdots)$, where $u, v$ are first-order vertex variables and $U$ is a monadic vertex-set variable. Likewise, $A \subseteq A'$, $A \subsetneq A'$, and $\mathrm{Overlap}(A, A')$ are abbreviated $\mathrm{FO}$ formulas quantifying over endpoint pairs $(x, y) \in V_G^2$ using $\mathrm{in}_A$ and $\mathrm{in}_{A'}$: namely $A \cap A' \neq \emptyset$ is $\exists x, y\,(\mathrm{in}_A(x,y) \land \mathrm{in}_{A'}(x,y))$, and analogously for $A \cap (E_G \setminus A')$, $(E_G \setminus A) \cap A'$, and $(E_G \setminus A) \cap (E_G \setminus A')$.)*

Fix a root edge $e_0 = \{r_1, r_2\} \in E_G$ encoded by two singleton vertex-set parameters $R_1 = \{r_1\}$ and $R_2 = \{r_2\}$ satisfying $edg_G(r_1, r_2)$. Define the $\mathrm{MS}_1$ predicate identifying the *non-root sides* of good $2$-separations:
$$\mathrm{GoodNR}(u, v, U, b) \;\equiv\; \mathrm{Valid2Sep}(u, v, U, b) \;\land\; \neg \mathrm{in}_A(r_1, r_2;\, u, v, U, b) \;\land\; \neg \exists u', v', U', b'\,\big(\mathrm{Valid2Sep}(u', v', U', b') \land \mathrm{Overlap}(A, A')\big).$$
Let $\mathcal{G}_{e_0} := \{A(u, v, U, b) : G \models \mathrm{GoodNR}(u, v, U, b)\}$. (When $G \cong K_2$, $\mathcal{G}_{e_0} = \emptyset$.)

**Lemma 2 (Tree isomorphism).** *Let $t_0 \in N_T$ be the unique node of the canonical Tutte decomposition tree $T$ whose component $G_{t_0}$ contains the real edge $e_0 = \{r_1, r_2\}$. Root $T$ at $t_0$. Then $(\mathcal{G}_{e_0} \cup \{E_G\}, \supsetneq)$ is a rooted tree with root $E_G$, isomorphic to $(T, t_0)$ via the map sending $t_0 \mapsto E_G$ and each $t \in N_T \setminus \{t_0\}$ to the set $A_t \in \mathcal{G}_{e_0}$ of all real edges of $G$ whose leaf in $T^+$ lies in the subtree of $T^+$ rooted at $t$.*

*Proof.* For $G \cong K_2$, $\mathcal{G}_{e_0} = \emptyset$, $N_T = \{t_0\}$, and the claim is trivial. Assume $|V_G| \ge 3$ (so $|E_G| \ge 3$).

By Lemma 1, $\mathcal{G}_{e_0}$ consists precisely of those edge sets $A \subsetneq E_G$ such that $\{A, E_G \setminus A\} \in \mathrm{Good}(2\mathcal{S}(G))$ and $e_0 \notin A$. As recalled in Section 1, the map assigning to each internal edge $e = \{s, t\}$ of $T^+$ (i.e., each edge of $T$) the partition of leaves of $T^+$ induced by removing $e$ is a bijection between $edg_T$ and $\mathrm{Good}(2\mathcal{S}(G))$. For each $t \in N_T \setminus \{t_0\}$, orienting its parent edge $\{p(t), t\}$ away from $t_0$ selects the unique side $A_t$ omitting the leaf $\{e_0\}$; this establishes a bijection $t \mapsto A_t$ from $N_T \setminus \{t_0\}$ onto $\mathcal{G}_{e_0}$.

For any $t \in N_T \setminus \{t_0\}$, $e_0 \in E_G \setminus A_t$, so $A_t \subsetneq E_G$. For any two distinct nodes $t, t' \in N_T \setminus \{t_0\}$:
- If $t$ and $t'$ are incomparable in $(T, t_0)$, their subtrees in $T^+$ are disjoint, so $A_t \cap A_{t'} = \emptyset$.
- If $t$ is a strict descendant of $t'$, then $A_t \subseteq A_{t'}$. Moreover, since every internal node of $T^+$ has degree $\ge 3$ (Theorem 3.6(3)), $t'$ has at least one neighbor $q$ in $T^+$ distinct from both $p(t')$ and the child of $t'$ on the path to $t$; the subtree of $T^+$ reachable from $q$ avoiding $t'$ contains at least one leaf (real edge) $e' \in A_{t'} \setminus A_t$. Hence $A_t \subsetneq A_{t'}$.

Therefore $t$ is a strict descendant of $t'$ in $(T, t_0)$ iff $A_t \subsetneq A_{t'}$, so the Hasse diagram of $(\mathcal{G}_{e_0} \cup \{E_G\}, \supsetneq)$ is precisely $(T, t_0)$. $\square$

The parent-child relation in $(\mathcal{G}_{e_0} \cup \{E_G\}, \supsetneq)$ is therefore $\mathrm{MS}_1$-definable:
- For a non-root parent $A = A(u, v, U, b) \in \mathcal{G}_{e_0}$ and $A_c = A(u_c, v_c, U_c, b_c)$:
  $$\mathrm{IsChild}(u_c, v_c, U_c, b_c;\, u, v, U, b) \;\equiv\; \mathrm{GoodNR}(u_c, v_c, U_c, b_c) \land \mathrm{GoodNR}(u, v, U, b) \land A_c \subsetneq A \land \neg\exists u'', v'', U'', b''\,\big(\mathrm{GoodNR}(u'', v'', U'', b'') \land A_c \subsetneq A'' \land A'' \subsetneq A\big).$$
- For the root parent $E_G$ and $A_c = A(u_c, v_c, U_c, b_c)$:
  $$\mathrm{IsChildRoot}(u_c, v_c, U_c, b_c) \;\equiv\; \mathrm{GoodNR}(u_c, v_c, U_c, b_c) \land \neg\exists u'', v'', U'', b''\,\big(\mathrm{GoodNR}(u'', v'', U'', b'') \land A_c \subsetneq A''\big).$$

---

## 3. Bag Formula, Private Vertices, and Bond-Child Injection

For each $t \in N_T \setminus \{t_0\}$, write $(u_t, v_t, U_t, b_t)$ for the (unique up to swapping $u_t, v_t$) tuple satisfying $\mathrm{GoodNR}$ and $A(u_t, v_t, U_t, b_t) = A_t$, so by Lemma 1, $U_t = V(A_t) \setminus \{u_t, v_t\}$. Define the *private vertex set* of $t \in N_T \setminus \{t_0\}$ by
$$I(t) \;:=\; U_t \setminus \bigcup_{c \text{ child of } t} U_c.$$
Both membership in $I(t)$ and membership in $V(G_t)$ are directly $\mathrm{MS}_1$-definable:
$$\mathrm{InPriv}(x;\, u, v, U, b) \;\equiv\; x \in U \land \forall u_c, v_c, U_c, b_c\,\big(\mathrm{IsChild}(u_c, v_c, U_c, b_c;\, u, v, U, b) \to x \notin U_c\big),$$
$$\mathrm{InBag}(x;\, u, v, U, b) \;\equiv\; (x \in U \lor x = u \lor x = v) \land \forall u_c, v_c, U_c, b_c\,\big(\mathrm{IsChild}(u_c, v_c, U_c, b_c;\, u, v, U, b) \to x \notin U_c\big),$$
$$\mathrm{InBagRoot}(x) \;\equiv\; \forall u_c, v_c, U_c, b_c\,\big(\mathrm{IsChildRoot}(u_c, v_c, U_c, b_c) \to x \notin U_c\big).$$

**Lemma 3 (Bags, private vertices, and bond children).** *Let $G$ be a finite simple $2$-connected graph with root edge $e_0 = \{r_1, r_2\}$ and rooted canonical Tutte tree $(T, t_0)$.*
1. *(Exact bags)* *For $t_0$, $V(G_{t_0}) = \{x \in V_G : G \models \mathrm{InBagRoot}(x)\}$. For every $t \in N_T \setminus \{t_0\}$, $V(G_t) = \{x \in V_G : G \models \mathrm{InBag}(x;\, u_t, v_t, U_t, b_t)\}$, and $I(t) = V(G_t) \setminus \{u_t, v_t\}$.*
2. *(Disjointness & minimality)* *The sets $I(t)$ ($t \in N_T \setminus \{t_0\}$) are pairwise disjoint. Moreover, for every $w \in I(t)$, $A_t$ is the unique inclusion-minimal element of $\mathcal{G}_{e_0}$ satisfying $w \in V(A) \setminus \{u_A, v_A\}$.*
3. *(Non-bond vs. bond characterization)* *For every $t \in N_T \setminus \{t_0\}$, $I(t) = \emptyset$ if and only if $G_t$ is a bond (S1). Equivalently, $I(t) \neq \emptyset$ if and only if $G_t$ is a cycle (S3) or a $3$-connected component (S2).*
4. *(Non-bond child of every bond)* *Every non-root bond node $t \in N_T \setminus \{t_0\}$ has at least one child $c$ in $(T, t_0)$ that is not a bond (so $I(c) \neq \emptyset$).*

*Proof.*
1. If $G \cong K_2$, there are no children of $t_0$ and $\mathrm{InBagRoot}(x)$ selects all of $V_G = V(G_{t_0})$. Assume $|V_G| \ge 3$. For any $t \in N_T$, the edge set of component $G_t$ consists of the real edges $E^{\mathrm{real}}_t := A_t \setminus \bigcup_{c} A_c$ (with $A_{t_0} := E_G$, union over all children $c$ of $t$) together with the marker edges $m_c = \{u_c, v_c\}$ for each child $c$ of $t$, plus the parent marker edge $m_t = \{u_t, v_t\}$ if $t \neq t_0$. Since $G_t$ has no isolated vertices, $V(G_t) = V(E(G_t))$.
   - Note that for every child $c$ of $t$, $V(G_t) \cap U_c = \emptyset$: every edge in $E^{\mathrm{real}}_t$ lies in $E_G \setminus A_c$ and hence misses $U_c = V(A_c) \setminus \{u_c, v_c\}$; for any other child $c' \neq c$, $A_{c'} \subseteq E_G \setminus A_c$, so $m_{c'} \subseteq V(A_{c'}) \subseteq V(E_G \setminus A_c)$ misses $U_c$; $m_c = \{u_c, v_c\}$ misses $U_c$ by definition; and if $t \neq t_0$, both $u_t$ and $v_t$ are incident with $E_G \setminus A_t \subseteq E_G \setminus A_c$, so $m_t = \{u_t, v_t\}$ misses $U_c$.
   - Since $A_c \subseteq A_t$, we have $V(A_c) \subseteq V(A_t)$ and $E^{\mathrm{real}}_t \subseteq A_t$, so $V(G_t) \subseteq V(A_t) \setminus \bigcup_c U_c$.
   - Conversely, let $x \in V(A_t) \setminus \bigcup_c U_c$. Pick a real edge $e \in A_t$ incident with $x$. If $e \in E^{\mathrm{real}}_t$, then $x \in V(E^{\mathrm{real}}_t) \subseteq V(G_t)$. Otherwise $e \in A_c$ for some child $c$ of $t$, so $x \in V(A_c)$; since $x \notin U_c = V(A_c) \setminus \{u_c, v_c\}$, we must have $x \in \{u_c, v_c\} = m_c \subseteq V(G_t)$.
   - Thus $V(G_t) = V(A_t) \setminus \bigcup_c U_c$. For $t = t_0$, $V(E_G) = V_G$ (no isolated vertices), giving $\mathrm{InBagRoot}$. For $t \neq t_0$, $V(A_t) = U_t \cup \{u_t, v_t\}$ by Lemma 1, giving $\mathrm{InBag}$; subtracting $\{u_t, v_t\}$ (which misses every $U_c$) gives $I(t) = U_t \setminus \bigcup_c U_c = V(G_t) \setminus \{u_t, v_t\}$.

2. Let $w \in I(t)$ and let $s \in N_T \setminus \{t_0\}$ be any node with $w \in U_s$. Could $s$ be incomparable to $t$ in $(T, t_0)$? No: $A_s \cap A_t = \emptyset$, and every edge incident with $w \in U_t$ lies in $A_t$, so $w \notin V(A_s)$, hence $w \notin U_s$. Could $s$ be a strict descendant of $t$? Let $c$ be the child of $t$ on the path from $t$ to $s$; then $A_s \subseteq A_c$, so $w \in U_s \subseteq V(A_s) \subseteq V(A_c)$. Because $w \in I(t) = U_t \setminus \bigcup_{c'} U_{c'}$, we have $w \notin U_c$, forcing $w \in \{u_c, v_c\}$; since $w \in V(A_c) \cap V(E_G \setminus A_c)$ and $A_s \subseteq A_c$, $w$ is also incident with $E_G \setminus A_c \subseteq E_G \setminus A_s$, so $w \in V(A_s) \cap V(E_G \setminus A_s) = \{u_s, v_s\}$, contradicting $w \in U_s = V(A_s) \setminus \{u_s, v_s\}$. Therefore every $s \in N_T \setminus \{t_0\}$ with $w \in U_s$ is an ancestor of $t$ (possibly $s = t$), so $A_t \subseteq A_s$ by Lemma 2. In particular, $A_t$ is the unique inclusion-minimal member of $\mathcal{G}_{e_0}$ with $w \in U_A$, and hence $w \notin I(s)$ for any $s \neq t$.

3. If $G_t$ is a bond (S1), all its edges lie between the two ends of its parent marker edge $m_t = \{u_t, v_t\}$, so $V(G_t) = \{u_t, v_t\}$ and $I(t) = \emptyset$. If $G_t$ is a cycle (S3), $|V(G_t)| \ge 3$, so $|I(t)| = |V(G_t)| - 2 \ge 1$. If $G_t$ is $3$-connected (S2), $|V(G_t)| \ge 4$, so $|I(t)| = |V(G_t)| - 2 \ge 2$.

4. A non-root bond $t$ has degree $k \ge 3$ in $T^+$ (Theorem 3.6(3)): one edge is the parent marker edge $\{p(t), t\}$, and at most one edge is a leaf (the real edge $u_t v_t$, since $G$ is simple). Hence $t$ has at least $k - 2 \ge 1$ children in $(T, t_0)$. No child $c$ of $t$ can be a bond, because no two bonds share a marker edge (p. 27; directly, if $c$ were a bond with $V(G_c) = V(G_t) = \{u_t, v_t\}$, choosing distinct non-shared edges $e_1, e_2$ of $t$ with edge sets $F_1, F_2$ on their $T^+$-sides and distinct non-shared edges $f_1, f_2$ of $c$ with edge sets $H_1, H_2$ on their $T^+$-sides gives $\{F_1 \cup H_1, E_G \setminus (F_1 \cup H_1)\} \in 2\mathcal{S}(G)$ overlapping $\{A_c, E_G \setminus A_c\}$ since all four intersections contain $H_1, F_1, F_2, H_2$ respectively, contradicting goodness of $\{A_c, E_G \setminus A_c\}$). Thus $c$ is non-bond, so $I(c) \neq \emptyset$ by (3). $\square$

---

## 4. The $4$-Copying, Domain-Extending $\mathrm{MS}_1$ Transduction $\Delta$

We specify $\Delta = (\phi, \psi_1, \psi_2, \psi_3, \psi_4, (\theta_w))$ over input vocabulary $R = \{edg_G\}$, output vocabulary $Q = \{edg_G, edg_T, box_T\}$, copying constant $k = 4$, and vertex-set parameter set $W = \{R_1, R_2, P_2, P_3\}$:

- **Auxiliary $\mathrm{MS}_1$ formulas:**
  - $\mathrm{IsNonBond}(u, v, U, b) \;\equiv\; \mathrm{GoodNR}(u, v, U, b) \land \exists x\,\mathrm{InPriv}(x;\, u, v, U, b)$.
  - $\mathrm{IsBond}(u, v, U, b) \;\equiv\; \mathrm{GoodNR}(u, v, U, b) \land \neg\exists x\,\mathrm{InPriv}(x;\, u, v, U, b)$.
  - $\mathrm{IsRep}(w;\, u, v, U, b) \;\equiv\; \mathrm{GoodNR}(u, v, U, b) \land w \in U \land \forall u', v', U', b'\,\big((\mathrm{GoodNR}(u', v', U', b') \land w \in U') \to A \subseteq A'\big)$.
  - $\mathrm{Rep}_2(x;\, u, v, U, b) \;\equiv\; \mathrm{IsRep}(x;\, u, v, U, b)$.
  - $\mathrm{Rep}_3(x;\, u, v, U, b) \;\equiv\; \exists u_c, v_c, U_c, b_c\,\big(\mathrm{IsRep}(x;\, u_c, v_c, U_c, b_c) \land \mathrm{IsChild}(u_c, v_c, U_c, b_c;\, u, v, U, b)\big)$.

- **Precondition $\phi(R_1, R_2, P_2, P_3)$** (conjunction of):
  1. $\mathrm{Simple2Conn}$;
  2. $\exists r_1, r_2\,\big(R_1 = \{r_1\} \land R_2 = \{r_2\} \land edg_G(r_1, r_2)\big)$ (writing $R_1 = \{r_1\}$ as $r_1 \in R_1 \land \forall z\,(z \in R_1 \to z = r_1)$);
  3. $\forall u, v, U, b\,\big(\mathrm{IsNonBond}(u, v, U, b) \to \exists! w\,(w \in P_2 \land \mathrm{InPriv}(w;\, u, v, U, b))\big)$;
  4. $\forall w\,\big(w \in P_2 \to \exists u, v, U, b\,(\mathrm{IsNonBond}(u, v, U, b) \land \mathrm{InPriv}(w;\, u, v, U, b))\big)$;
  5. $P_3 \subseteq P_2$;
  6. $\forall u, v, U, b\,\big(\mathrm{IsBond}(u, v, U, b) \to \exists! w\,(w \in P_3 \land \mathrm{Rep}_3(w;\, u, v, U, b))\big)$;
  7. $\forall w\,\big(w \in P_3 \to \exists u, v, U, b\,(\mathrm{IsBond}(u, v, U, b) \land \mathrm{Rep}_3(w;\, u, v, U, b))\big)$.

- **Domain formulas $\psi_1, \psi_2, \psi_3, \psi_4$:**
  - $\psi_1(x_1) \equiv \mathrm{True}$ (copy $1$ retains $V_G$ identically — domain-extending);
  - $\psi_2(x_1) \equiv x_1 \in P_2$ (represents non-root non-bond nodes of $T$);
  - $\psi_3(x_1) \equiv x_1 \in P_3$ (represents non-root bond nodes of $T$);
  - $\psi_4(x_1) \equiv x_1 \in R_1$ (represents the root node $t_0$ of $T$).

- **Relation formulas $\theta_{(q, (i, j))}(x_1, x_2)$:**
  - For $q = edg_G$: $\theta_{(edg_G, (1, 1))}(x_1, x_2) \equiv edg_G(x_1, x_2)$, and $\mathrm{False}$ for all $(i, j) \neq (1, 1)$.
  - For $q = edg_T$: define the directed parent-to-child formula $\mathrm{ParCh}_{i, j}(x_1, x_2)$ for $i, j \in \{2, 3, 4\}$ by:
    - if $i = 4, j \in \{2, 3\}$: $\exists u_c, v_c, U_c, b_c\,(\mathrm{Rep}_j(x_2;\, u_c, v_c, U_c, b_c) \land \mathrm{IsChildRoot}(u_c, v_c, U_c, b_c))$;
    - if $i, j \in \{2, 3\}$: $\exists u, v, U, b, u_c, v_c, U_c, b_c\,(\mathrm{Rep}_i(x_1;\, u, v, U, b) \land \mathrm{Rep}_j(x_2;\, u_c, v_c, U_c, b_c) \land \mathrm{IsChild}(u_c, v_c, U_c, b_c;\, u, v, U, b))$;
    - otherwise ($j = 4$): $\mathrm{False}$.
    Then set $\theta_{(edg_T, (i, j))}(x_1, x_2) \equiv \mathrm{ParCh}_{i, j}(x_1, x_2) \lor \mathrm{ParCh}_{j, i}(x_2, x_1)$ for $i, j \in \{2, 3, 4\}$, and $\mathrm{False}$ whenever $i = 1$ or $j = 1$.
  - For $q = box_T$: for $i = 1$ and $j \in \{2, 3, 4\}$, set
    - $\theta_{(box_T, (1, 4))}(x_1, x_2) \equiv \mathrm{InBagRoot}(x_1)$;
    - $\theta_{(box_T, (1, j))}(x_1, x_2) \equiv \exists u, v, U, b\,(\mathrm{Rep}_j(x_2;\, u, v, U, b) \land \mathrm{InBag}(x_1;\, u, v, U, b))$ for $j \in \{2, 3\}$;
    and $\mathrm{False}$ for all other pairs $(i, j)$.

**Theorem 1.** *The definition scheme $\Delta$ defines a $4$-copying, domain-extending $\mathrm{MS}_1$ transduction (with $4$ vertex-set parameters and no edge-set quantification, linear order, or modulo-counting predicates) such that:*
1. *For every finite simple $2$-connected graph $G = \langle V_G, edg_G \rangle$, there exists at least one parameter assignment $\gamma = (R_1, R_2, P_2, P_3)$ with $(G, \gamma) \models \phi$.*
2. *For every finite simple $2$-connected graph $G$ and every $\gamma$ with $(G, \gamma) \models \phi$, the structure $\mathrm{def}_\Delta(G, \gamma)$ is isomorphic to $\mathrm{Dec}_T(G) = \langle V_G \cup N_T, edg_G, edg_T, box_T \rangle$ via an isomorphism that sends $(v, 1) \mapsto v$ for every $v \in V_G$.*

*Proof.*
1. *(Existence of valid parameters)* Since $G$ is simple and $2$-connected with $|V_G| \ge 2$, it has at least one edge $e_0 = \{r_1, r_2\}$; set $R_1 = \{r_1\}, R_2 = \{r_2\}$. Let $(T, t_0)$ be the canonical Tutte tree rooted at the unique node $t_0$ containing $e_0$. By Lemma 3(3), every non-root non-bond node $t$ has $I(t) \neq \emptyset$; choose one vertex $w_t \in I(t)$ and let $P_2$ be the set of chosen vertices. By Lemma 3(2), the sets $I(t)$ are pairwise disjoint, so $P_2$ satisfies clauses (3) and (4) of $\phi$. By Lemma 3(4), every non-root bond node $t$ has at least one non-bond child $c_t$; choose one such child $c_t$ and put $w_{c_t} \in P_3$. Since every node of $(T, t_0)$ has a unique parent, the children $c_t$ are pairwise distinct (and hence their representatives $w_{c_t} \in P_2$ are pairwise distinct), so by Lemma 3(2), $\mathrm{Rep}_2(w_{c_t}; u, v, U, b)$ uniquely picks out $A_{c_t}$ and $\mathrm{Rep}_3(w_{c_t}; u, v, U, b)$ uniquely picks out the parent $A_t$ of $A_{c_t}$. Thus $P_3$ satisfies clauses (5)–(7) of $\phi$. (For $G \cong K_2$, $P_2 = P_3 = \emptyset$ satisfies (3)–(7) vacuously.)

2. *(Correctness and isomorphism)* Let $(G, \gamma) \models \phi$ with $R_1 = \{r_1\}$, $R_2 = \{r_2\}$, $e_0 = \{r_1, r_2\} \in E_G$, and let $(T, t_0)$ be the canonical Tutte tree rooted at the unique node $t_0$ containing $e_0$. Define $h : D_{\mathrm{def}_\Delta(G, \gamma)} \to V_G \cup N_T$ as follows:
   - On copy $1$: $h(v, 1) := v$ for every $v \in V_G$ (bijection onto $V_G$).
   - On copy $4$: $h(r_1, 4) := t_0$ (bijection onto $\{t_0\}$).
   - On copy $2$: for each $w \in P_2$, by clause (4) and Lemma 3(2)–(3), there is a unique non-root non-bond node $t \in N_T \setminus \{t_0\}$ with $w \in I(t)$, and $\mathrm{Rep}_2(w; u, v, U, b)$ holds iff $A(u, v, U, b) = A_t$ (so $\{u, v\}, U, b$ are uniquely determined by Lemma 1). Set $h(w, 2) := t$. By clauses (3)–(4) and disjointness of $I(t)$ (Lemma 3(2)), $h$ maps $P_2 \times \{2\}$ bijectively onto the non-root non-bond nodes of $T$.
   - On copy $3$: for each $w \in P_3 \subseteq P_2$, $h(w, 2) = c$ is a non-root non-bond node whose representative relation $\mathrm{Rep}_2(w; u_c, v_c, U_c, b_c)$ uniquely selects $A_c$. By Lemma 2, $A_c$ has a unique parent in $(\mathcal{G}_{e_0} \cup \{E_G\}, \supsetneq)$, so $\mathrm{Rep}_3(w; u, v, U, b)$ holds iff $A(u, v, U, b) = A_{p(c)}$ (note this holds even when $U_c = U_{p(c)}$ and $b_c = 0, b_{p(c)} = 1$, because $\mathrm{IsRep}$ minimizes by edge-set inclusion $A \subseteq A'$ rather than vertex-set inclusion $U \subseteq U'$, and $\mathrm{IsChild}$ uses strict edge-set inclusion $A_c \subsetneq A$). By clauses (6)–(7), $p(c)$ is a non-root bond node, and $h(w, 3) := p(c)$ maps $P_3 \times \{3\}$ bijectively onto the non-root bond nodes of $T$.

   Since every node in $N_T$ is either $t_0$, a non-root non-bond node, or a non-root bond node (mutually exclusive), and $V_G$ is disjoint from $N_T$, $h$ is a bijection from $D_{\mathrm{def}_\Delta(G, \gamma)}$ onto $V_G \cup N_T$.

   Finally, $h$ preserves and reflects all three relations:
   - $edg_G$: immediate since $\theta_{(edg_G, (1, 1))}(x_1, x_2) \equiv edg_G(x_1, x_2)$ and all other $(i, j)$ are $\mathrm{False}$.
   - $edg_T$: for any $a, b \in P_2 \times \{2\} \cup P_3 \times \{3\} \cup \{(r_1, 4)\}$, $\mathrm{ParCh}$ holds iff $h(b)$ is a child of $h(a)$ in $(T, t_0)$ by Lemma 2 and the unique characterization of $\mathrm{Rep}_2, \mathrm{Rep}_3$. Symmetrizing yields $edg_T(h(a), h(b))$.
   - $box_T$: for any $v \in V_G$ and $a \in P_2 \times \{2\} \cup P_3 \times \{3\} \cup \{(r_1, 4)\}$, $\theta_{(box_T, (1, j))}(v, x_2)$ holds iff $v \in V(G_{h(a)})$ by Lemma 3(1) and the unique characterization of $\mathrm{Rep}_2, \mathrm{Rep}_3$.

   All formulas use only first-order vertex variables and monadic vertex-set variables over $\{edg_G\}$; no edge-set quantification, auxiliary linear order, edge orientation, or counting predicates occur. $\square$

*(Remark: Even the component-type labels S1/bond, S2/$3$-connected, S3/cycle can be added as unary relations in $\mathrm{MS}_1$: for $|V_G| \ge 3$ (excluding the degenerate single-edge graph $G \cong K_2$ whose unique node also has $|V(G_{t_0})| = 2$), bonds satisfy $|V(G_t)| = 2$, cycles satisfy $|V(G_t)| \ge 3$ and every vertex of $G_t$ has degree $2$ in the reconstructed torso graph $G_t$, and $3$-connected components are the remaining nodes. Likewise, the edge-to-bag incidence or torso adjacency is definable in $\mathrm{MS}_1$ from $\mathrm{Dec}_T(G)$ since $G$ is simple.)*

---

## 5. Necessity of Set Parameters (Parameter-Less Impossibility)

For completeness, we confirm that "$\mathrm{MS}$ transduction" in the open question (p. 27) cannot be strengthened to a *parameter-less* $\mathrm{MS}_1$ (or even $\mathrm{MS}_2$) transduction. For any integer $m \ge 3$, form the simple $2$-connected "necklace" graph $N_m$ on $4m$ vertices and $6m$ edges, with vertex set $\{a_i, b_i, x_i, y_i : i \in \mathbb{Z}_m\}$, by placing a $K_4^-$ on $\{a_i, b_i, x_i, y_i\}$ (missing the edge $a_i b_i$) for each $i$, together with the cycle edges $b_i a_{i+1}$ for each $i \in \mathbb{Z}_m$.

- Its canonical Tutte tree $T$ has exactly $|N_T| = m + 1$ nodes: one central cycle node of length $2m$ (with $m$ real edges $b_i a_{i+1}$ and $m$ marker edges $a_i b_i$) and $m$ prime $K_4$ nodes (each with $5$ real edges and $1$ marker edge $a_i b_i$).
- Its automorphism group contains the cyclic shifts $i \mapsto i + 1$, the reflections $a_i \leftrightarrow b_{-i}, x_i \leftrightarrow y_{-i}$, and the local swaps $x_i \leftrightarrow y_i$. These act transitively on $O_A = \{a_i, b_i : i \in \mathbb{Z}_m\}$ and on $O_B = \{x_i, y_i : i \in \mathbb{Z}_m\}$, while triangle count ($1$ for $O_A$, $2$ for $O_B$) separates the two sets. Hence $V(N_m)$ splits into exactly two vertex orbits, each of size $2m$. On the edge set $E(N_m)$, the same generators partition the $6m$ edges into exactly three orbits (separated by their endpoint-orbit pairs): $\{x_i y_i : i \in \mathbb{Z}_m\}$ of size $m$, $\{b_i a_{i+1} : i \in \mathbb{Z}_m\}$ of size $m$, and $\{a_i x_i, a_i y_i, b_i x_i, b_i y_i : i \in \mathbb{Z}_m\}$ of size $4m$.
- Any parameter-less isomorphism-invariant $k$-copying transduction on $\langle V(N_m), edg_{N_m} \rangle$ (including every parameter-less $\mathrm{MS}_1$ transduction) must satisfy $\psi_j(u) \iff \psi_j(v)$ whenever $u, v$ lie in the same vertex orbit of $\mathrm{Aut}(N_m)$, so every copy $j \in [k]$ contributes $0$, $2m$, or $4m$ elements to $N_T$, forcing $2m \mid |N_T|$. On the incidence structure $\mathrm{Inc}(N_m)$ with domain $V(N_m) \cup E(N_m)$ (covering every parameter-less $\mathrm{MS}_2$ transduction), every copy $j \in [k]$ selects a union of vertex orbits (sizes $2m, 2m$) and edge orbits (sizes $m, m, 4m$), forcing $m \mid |N_T|$. Since $|N_T| = m + 1 \equiv 1 \pmod m$ (i.e., $m < m + 1 < 2m$) for every $m \ge 3$ (indeed $m \ge 2$), neither $2m$ nor $m$ divides $|N_T|$; hence no parameter-less $\mathrm{MS}_1$ or $\mathrm{MS}_2$ transduction can produce $\mathrm{Dec}_T(N_m)$.

---

## 6. Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/courcelle-lmcs2006-tutte-ms1-transduction/verify.py
```

The exact pure-integer script (imports only `ast`; zero floats, complex numbers, division, floor division, exponentiation, modulo, bitwise, or shift operations) retains the original checks (`TUTTE_2SEP_OK`, `K4_ORIENT_SYM_OK`, `THEOREM36_OK`) and adds two end-to-end checks of the $\mathrm{MS}_1$ transduction $\Delta$:
1. **`MS1_TUTTE_TRANSDUCTION_OK`:** Across $14$ finite simple $2$-connected test graphs covering every structural case — $K_2$, $C_3$, $C_4$, $C_5$, $K_4$, $K_4^-$ (diamond), $K_{2,3}$, $K_{2,4}$, two $K_4$'s glued along a deleted edge, two $K_4$'s glued along a kept edge, a bond of two $K_4^-$'s plus a length-$2$ path, a bond of two $K_4^-$'s plus a kept edge, a $C_3$ of three $K_4^-$'s, and a $K_4$ with all five non-root edges replaced by $K_4^-$'s — verifies Lemma 1 (`Valid2Sep` equals brute-force $2\mathcal{S}(G)$ on all $12$ graphs with $|E_G| \le 12$, plus exact uniqueness of $(\{u, v\}, U, b)$), computes $\mathcal{G}_{e_0}$ (across *every* root edge $e_0$ for $K_2, C_3, C_4, C_5, K_4, K_4^-, K_{2,3}$, glued-$K_4$ deleted/kept; $56$ root runs total), evaluates $\mathrm{IsChild}$, $\mathrm{IsChildRoot}$, $\mathrm{InPriv}$, $\mathrm{InBag}$, $\mathrm{InBagRoot}$, $\mathrm{IsNonBond}$, $\mathrm{IsBond}$, $\mathrm{IsRep}$, $\mathrm{Rep}_2$, $\mathrm{Rep}_3$, verifies clauses (1)–(7) of $\phi$ (including checking every bond has a non-bond child and handling $U_c = U_{p(c)}$ when $b_c = 0, b_{p(c)} = 1$; $133$ nodes and $22$ bonds checked), and checks the output $\langle V_G \cup N_T, edg_G, edg_T, box_T \rangle$ matches the canonical Tutte decomposition (tree connectivity, no adjacent bonds, no adjacent cycles, component types, exact edge partition, and bag vertex sets).
2. **`NECKLACE_NO_PARAMLESS_OK`:** Verifies for $m = 3$ ($12$ vertices, $18$ edges) that $N_3$ is simple $2$-connected, has $2$ vertex orbits of size $6 = 2m$ (separated by triangle counts $1$ vs. $2$), has $3$ edge orbits of sizes $3, 3, 12$ ($m, m, 4m$), and has $|N_T| = 4 = m + 1$ Tutte nodes ($1$ central $C_6$ + $3$ prime $K_4$'s), which is divisible by neither $2m = 6$ nor $m = 3$.

Stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=6494
TUTTE_2SEP_OK k4=0 c4=2 c5=5 k23=3 glued_k4=1
K4_ORIENT_SYM_OK aut=24 directed_edge_orbit=12
THEOREM36_OK s1=14 s2=8 s3=12
MS1_TUTTE_TRANSDUCTION_OK graphs=14 lemma1_bf=12 root_runs=56 nodes_checked=133 bonds_checked=22
NECKLACE_NO_PARAMLESS_OK m=3 verts=12 edges=18 nt=4 orbit_sizes=6,6 edge_orbits=3,3,12
ALL_CHECKS_PASSED
```

---

## 7. Scope and Non-Claims

- This proof resolves Courcelle (*LMCS* **2**(2:2), 2006, §3.2, p. 27) affirmatively under Courcelle's own Appendix 1 (pp. 42–43) definition of a parameterized $\mathrm{MS}$ transduction (here a $4$-copying, domain-extending $\mathrm{MS}_1$ transduction with $4$ vertex-set parameters, no edge-set quantification, no linear order or orientation, and no counting predicates $\mathrm{C}_m$). As proved in Section 5, a *parameter-less* $\mathrm{MS}_1$ (or $\mathrm{MS}_2$) transduction does not exist.
- Note that this result does **not** settle whether modular decomposition, split decomposition, or bi-join decomposition admit $\mathrm{MS}_1$ transductions without $\mathrm{C}_2$ (asked in Campbell–Guillon–Kanté–Kim–Köhler, *LMCS* **22**(4:29), 2026, §7, p. 29:38): the construction relies crucially on the Tutte-specific facts that every non-bond component has a nonempty private vertex set and no two bonds share a marker edge.
- We do not address the companion question in §5 (p. 39, Question 1) on split decomposition of general connected directed graphs.
- This proof and `verify.py` are not externally peer-reviewed and not formalized in Lean 4.
