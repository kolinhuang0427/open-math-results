# Proof: `Edge Relabeling with Privileged Labels` with $|S| = 1$ is NP-Complete (`arXiv:0809.2236v1`)

## Statement Settled

Geir Agnarsson, Raymond Greenlaw, and Sanpawat Kantabutra, *"The Complexity of the Evolution of Graph Labelings"*, `arXiv:0809.2236v1` (2008-09-12; cf. *SNPD 2008*, `doi:10.1109/SNPD.2008.17`):

- Section 6 (`flipg-DMTCS.tex` L1217–1219):
  > We do not yet know if the {\sc Edge Relabeling with Privileged Labels Problem} with $|S| = 1$ is {\em NP}-complete.
- Section 7 (`flipg-DMTCS.tex` L1444–1445):
  > Determine if there is a version of the {\sc Edge Relabeling with Privileged Labels Problem} that is {\em NP\/}-complete.

**Theorem (Answer: YES).** The **Edge Relabeling with Privileged Labels Problem** (Definition `\ref{def:privilegededge}`, `L1173–1181`) restricted to simple, undirected, connected graphs $G = (V, E)$ with bijective labelings $L_E, L'_E \colon E \to \{1, \dots, |E|\}$ and a **single privileged label** ($|S| = 1$) is **NP-complete** (both for $t$ given in unary / linearly bounded by $t < 2|E|$, and for $t$ given in binary via the $O(|E|^3)$ diameter bound of Kornhauser–Miller–Spirakis 1984).

*(Remark: allowing disconnected graphs, adding $q - 1$ isolated edges carrying $q - 1$ additional privileged labels immediately yields NP-completeness for every fixed $|S| = q \ge 1$.)*

---

## Proof

### Part 1. Membership in NP

Given an instance $(G, L_E, L'_E, S, t)$ with $m = |E(G)|$ and $|S| = 1$, a sequence of restricted edge mutations is a sequence of edges $w_0, w_1, \dots, w_s \in E(G)$ where $w_0$ is the unique edge with $L_E(w_0) \in S$, each consecutive pair $w_{i-1}, w_i$ consists of two distinct edges sharing a vertex ($w_{i-1} \cap w_i \neq \emptyset$), and step $i$ swaps the labels on $w_{i-1}$ and $w_i$.
- When $t$ is given in unary (or bounded by any fixed polynomial in $m$ — note our reduction produces $t < 2m = O(m)$), a nondeterministic verifier guesses $s \le t$ and $w_1, \dots, w_s$, verifies adjacency at each step, executes the $s$ swaps, and checks the resulting labeling equals $L'_E$, in polynomial time.
- When $t$ is given in binary: viewing the unique privileged label as a single blank (hole) and the remaining $m - 1$ labels as distinct pebbles on the vertices of the $m$-vertex line graph $L(G)$ (edges of $G$ become vertices of $L(G)$, adjacent iff they share an endpoint in $G$), the problem is identical to the shortest-solution $(m-1)$-pebble motion problem on the connected $m$-vertex graph $L(G)$. By Kornhauser, Miller, and Spirakis (*FOCS 1984*, pp. 241–250), there is a universal constant $c > 0$ such that every reachable configuration on any connected $m$-vertex graph is reachable in at most $c m^3$ moves. (If $G$ were disconnected, the blank stays in its component of $L(G)$ and feasibility on the other components reduces to equality.) Thus replacing $t$ by $\min(t, c m^3)$ preserves the answer and bounds the certificate length polynomially in $m$, placing the problem in **NP**.

*(Note: our reduction below creates instances with $t < 2|E(G)| = O(|E(G)|)$, so NP-hardness holds already for the unary / linearly bounded version.)*

### Part 2. NP-Hardness (Reduction from Minimum Steiner Tree)

Recall the **Minimum Steiner Tree** decision problem (NP-complete; Karp 1972): given a simple undirected graph $H = (V_H, E_H)$, a nonempty terminal subset $T \subseteq V_H$, and an integer $k \ge 0$, does there exist a subtree of $H$ containing all vertices of $T$ with at most $k$ edges?

Given $(H, T, k)$, preprocess in polynomial time as follows:
1. If $|T| \le 1$, then $(H, T, k)$ is a YES-instance: output the fixed YES-instance $(K_2, L_E, L'_E, \{1\}, 1)$ with $L_E(e) = L'_E(e) = 1$.
2. If $T$ is not contained in a single connected component of $H$, then $(H, T, k)$ is a NO-instance: output the fixed NO-instance $(P_4, (1, 2, 3), (1, 3, 2), \{1\}, 1)$, which is unsolvable for all $t$ (Example A of `0809.2236` L1233–1249: the only reachable states from $(1, 2, 3)$ on $P_4$ with $S = \{1\}$ are $(1, 2, 3)$, $(2, 1, 3)$, and $(2, 3, 1)$).
3. Otherwise, replace $H$ by the connected component containing $T$ (polynomial time). Now if $k \ge |V_H| - 1$, then $(H, T, k)$ is a YES-instance (any spanning tree of this component spans $T$ using $|V_H| - 1 \le k$ edges), so output the fixed YES-instance; if $k = 0$ (with $|T| \ge 2$), then $(H, T, k)$ is a NO-instance, so output the fixed NO-instance.

Otherwise, $H = (V_H, E_H)$ satisfies:
- $H = (V_H, E_H)$ is simple, undirected, and connected;
- $|T| \ge 2$;
- $1 \le k \le |V_H| - 2 < |E_H|$ (since connectedness gives $|E_H| \ge |V_H| - 1$).

Fix an arbitrary root terminal $r \in T$. Set
$$
L \;:=\; 2 |T| \;\ge\; 4.
$$
Construct a graph $G = (V_G, E_G)$ as follows:
1. **Subdivide every host edge:** replace each edge $e = \{u, v\} \in E_H$ by a path $P_e$ of length $L$ between $u$ and $v$ (introducing $L - 1$ fresh internal vertices of degree $2$). Let $E_{\mathrm{sub}} := \bigcup_{e \in E_H} E(P_e)$, so $|E_{\mathrm{sub}}| = L |E_H|$.
2. **Root pendant edge:** add one fresh vertex $x_r$ and the edge $e_r := \{r, x_r\}$.
3. **Terminal triangles:** for each $v \in T \setminus \{r\}$, add two fresh vertices $y_v, z_v$ and the three edges $a_v := \{v, y_v\}$, $b_v := \{y_v, z_v\}$, $c_v := \{z_v, v\}$ forming a triangle $T_v$.

Clearly $G$ is simple (as $H$ is simple, $L \ge 4$, and all added vertices are fresh), undirected, and connected (as $H$ is connected and every gadget attaches to a vertex of $H$), with
$$
|V_G| \;=\; |V_H| + (L - 1)|E_H| + 1 + 2(|T| - 1), \qquad m \;:=\; |E_G| \;=\; L |E_H| + 1 + 3(|T| - 1).
$$
Define two bijective labelings $L_E, L'_E \colon E_G \to \{1, \dots, m\}$ as follows:
- Set $L_E(e_r) = L'_E(e_r) = m$, and set the privileged set to **$S := \{m\}$** ($|S| = 1$). Write $p := m$ for this unique privileged label.
- Assign distinct labels $\gamma_{e'} \in \{1, \dots, L|E_H|\}$ to all edges $e' \in E_{\mathrm{sub}}$, and set **$L'_E(e') = L_E(e') = \gamma_{e'}$** for every $e' \in E_{\mathrm{sub}}$.
- For each $v \in T \setminus \{r\}$, assign three distinct unused labels $\alpha_v, \beta_v, \gamma_v \in \{L|E_H|+1, \dots, m-1\}$ to $(a_v, b_v, c_v)$ in $L_E$, and set their cyclic rotation in $L'_E$:
  $$
  L_E(a_v, b_v, c_v) = (\alpha_v, \beta_v, \gamma_v), \qquad L'_E(a_v, b_v, c_v) = (\beta_v, \gamma_v, \alpha_v).
  $$

Finally, set the step bound
$$
t \;:=\; 2 L k + 4(|T| - 1).
$$
Since $k \le |E_H| - 1$ and $L = 2|T|$, we have $1 \le t \le 2L(|E_H| - 1) + 4(|T| - 1) = 2L|E_H| - 4 < 2m = O(m)$, and the entire instance $(G, L_E, L'_E, S, t)$ is constructed in polynomial time.

---

### Part 3. Completeness ($\Rightarrow$)

Suppose $H$ contains a Steiner tree $S^* = (V^*, E^*)$ spanning $T$ with $|E^*| \le k$. Root $S^*$ at $r$. For each $u \in V^*$, let $S^*_u$ be the subtree of $S^*$ rooted at $u$, and let $E_{\mathrm{sub}}(S^*_u) := \bigcup_{e \in E(S^*_u)} E(P_e)$. We define a recursive procedure `Process(u, f)` for $u \in V^*$ and an edge $f \in E_G$ incident to $u$ that lies outside $E_{\mathrm{sub}}(S^*_u)$ and outside all triangles $T_w$ ($w \in (T \setminus \{r\}) \cap V(S^*_u)$), with preconditions:
- the privileged label $p$ currently resides on $f$;
- every edge $e' \in E_{\mathrm{sub}}(S^*_u)$ currently carries its original label $\gamma_{e'}$;
- every triangle $T_w$ with $w \in (T \setminus \{r\}) \cap V(S^*_u)$ currently carries its initial labeling $(\alpha_w, \beta_w, \gamma_w)$.

We claim by structural induction on $S^*_u$ that `Process(u, f)` executes exactly $2L|E(S^*_u)| + 4|(T \setminus \{r\}) \cap V(S^*_u)|$ valid restricted edge mutations, leaves $p$ on $f$, leaves every $e' \in E_{\mathrm{sub}}(S^*_u)$ with label $\gamma_{e'}$, transforms every triangle $T_w$ ($w \in (T \setminus \{r\}) \cap V(S^*_u)$) to $(\beta_w, \gamma_w, \alpha_w)$, and leaves every other edge of $G$ with its exact label prior to the call.

The procedure executes as follows:
1. If $u \in T \setminus \{r\}$, perform the 4 restricted edge swaps:
   $$
   (f, a_u), \quad (a_u, b_u), \quad (b_u, c_u), \quad (c_u, f).
   $$
   These pairs are adjacent (sharing $u, y_u, z_u, u$ respectively), and at every step the first edge carries $p$:
   - Initially: $(f, a_u, b_u, c_u) \mapsto (p, \alpha_u, \beta_u, \gamma_u)$.
   - After $(f, a_u)$: $(\alpha_u, p, \beta_u, \gamma_u)$.
   - After $(a_u, b_u)$: $(\alpha_u, \beta_u, p, \gamma_u)$.
   - After $(b_u, c_u)$: $(\alpha_u, \beta_u, \gamma_u, p)$.
   - After $(c_u, f)$: $(p, \beta_u, \gamma_u, \alpha_u)$.
   Thus $T_u$ is transformed to its target labeling $(\beta_u, \gamma_u, \alpha_u)$, $p$ returns to $f$, and all other edges are unchanged.
2. For each child $v$ of $u$ in the rooted tree $S^*$, write the subdivided path $P_{\{u, v\}}$ from $u$ to $v$ as $(e_1, e_2, \dots, e_L)$, where $u \in e_1$, $e_j \cap e_{j+1} \neq \emptyset$, and $v \in e_L$.
   - **Forward walk ($L$ swaps):** execute $(f, e_1), (e_1, e_2), \dots, (e_{L-1}, e_L)$. At each step the first edge carries $p$; afterward, $p$ sits on $e_L$ and the labels $(\gamma_{e_1}, \dots, \gamma_{e_L})$ have shifted to $(f, e_1, \dots, e_{L-1})$.
   - **Recurse:** call `Process(v, e_L)`. Note that $e_L$ is incident to $v$ and lies outside $E_{\mathrm{sub}}(S^*_v)$ and outside all triangles in $S^*_v$, and all preconditions hold for $S^*_v$. By the inductive hypothesis, this call rotates all terminal triangles in $(T \setminus \{r\}) \cap V(S^*_v)$, leaves every $e' \in E_{\mathrm{sub}}(S^*_v)$ with label $\gamma_{e'}$, restores $p$ to $e_L$, leaves every other edge unchanged (in particular keeping $(\gamma_{e_1}, \dots, \gamma_{e_L})$ on $(f, e_1, \dots, e_{L-1})$ and preserving $T_u$ and previously processed sibling subtrees), and uses $2L |E(S^*_v)| + 4|(T \setminus \{r\}) \cap V(S^*_v)|$ swaps.
   - **Backward walk ($L$ swaps):** execute $(e_L, e_{L-1}), (e_{L-1}, e_{L-2}), \dots, (e_1, f)$. At each step the first edge carries $p$; afterward, $(e_1, \dots, e_L)$ hold $(\gamma_{e_1}, \dots, \gamma_{e_L})$ again, and $p$ is back on $f$!

Running `Process(r, e_r)` executes exactly $2L |E^*| + 4(|T| - 1) \le 2Lk + 4(|T| - 1) = t$ valid restricted edge mutations, leaves $p$ on $e_r$, leaves every $e' \in E_{\mathrm{sub}}$ with label $\gamma_{e'}$, and rotates every triangle $T_v$ ($v \in T \setminus \{r\}$) to $(\beta_v, \gamma_v, \alpha_v)$, achieving $L'_E$ exactly.

---

### Part 4. Soundness ($\Leftarrow$)

Suppose $L_E$ can evolve into $L'_E$ in at most $t$ restricted edge mutations. Choose a **minimum-length** valid sequence of restricted edge mutations, represented by the sequence of edges $W = (w_0, w_1, \dots, w_s)$ occupied by the unique privileged label $p$, where:
- $s \le t$;
- $w_0 = e_r$ (as $L_E(e_r) = p$) and $w_s = e_r$ (as $L'_E(e_r) = p$);
- for each $i \in \{1, \dots, s\}$, $w_{i-1}$ and $w_i$ are distinct edges sharing an endpoint in $G$, and step $i$ swaps the labels on $w_{i-1}$ and $w_i$.

For each edge $e \in E_G$, define its arrival count
$$
c(e) \;:=\; \#\{i \in \{1, \dots, s\} \mid w_i = e\},
$$
so that $\sum_{e \in E_G} c(e) = s$. Let
$$
F_G \;:=\; \{e' \in E_{\mathrm{sub}} \mid c(e') \ge 1\} \;=\; \{w_0, w_1, \dots, w_s\} \cap E_{\mathrm{sub}}.
$$

**Lemma (Backtrack-Free Return Bound).** *Every edge $e' \in F_G$ satisfies $c(e') \ge 2$.*

*Proof.* Suppose for contradiction that some $e' \in F_G$ has $c(e') = 1$, and let $i \in \{1, \dots, s\}$ be the unique index with $w_i = e'$. Since $w_s = e_r \notin E_{\mathrm{sub}}$, we have $i \le s - 1$; since $w_0 = e_r \notin E_{\mathrm{sub}}$, $e'$ does not appear among $w_0, \dots, w_{i-1}$.
- Immediately before step $i$, edge $e'$ still carries its initial label $\gamma_{e'}$, and edge $w_{i-1}$ carries $p$.
- Step $i$ swaps $w_{i-1}$ and $e'$, leaving $\gamma_{e'}$ on $w_{i-1}$ and $p$ on $e'$.
- Step $i + 1$ swaps $e'$ and $w_{i+1}$, moving whatever label $q$ currently sits on $w_{i+1}$ onto $e'$, and moving $p$ onto $w_{i+1}$.
- Because $w_j \neq e'$ for all $j \in \{0, \dots, s\} \setminus \{i\}$, edge $e'$ participates in no step other than $i$ and $i + 1$ (step $j$ involves only $w_{j-1}$ and $w_j$). Hence the final label on $e'$ is $q$.
- Since $L'_E(e') = \gamma_{e'}$, we must have $q = \gamma_{e'}$. Because all labels remain pairwise distinct throughout the sequence and $\gamma_{e'}$ resides on $w_{i-1}$ immediately before step $i + 1$, it follows that $w_{i+1} = w_{i-1}$.
- Therefore steps $i$ and $i + 1$ are inverse swaps $(w_{i-1}, e')$ and $(e', w_{i-1})$, leaving every edge's label (and the location $w_{i-1}$ of $p$) identical to immediately before step $i$. Removing $(w_i, w_{i+1})$ produces a valid sequence $W' = (w_0, \dots, w_{i-1}, w_{i+2}, \dots, w_s)$ (or $(w_0, \dots, w_{i-1})$ if $i = s - 1$, in which case $w_{i-1} = w_{i+1} = w_s = e_r$) of length $s - 2$ transforming $L_E$ into $L'_E$, contradicting minimality of $s$. $\square$

Now define
$$
F_H \;:=\; \{e \in E_H \mid E(P_e) \subseteq F_G\}.
$$

**Claim.** *The subgraph $(V_H, F_H)$ contains a connected component containing all of $T$.*

*Proof.* Let $E_{\mathrm{vis}} := \{w_0, w_1, \dots, w_s\} \subseteq E_G$ and let $V_{\mathrm{vis}} := \bigcup_{e \in E_{\mathrm{vis}}} e \subseteq V_G$. Because $w_{i-1} \cap w_i \neq \emptyset$ for all $1 \le i \le s$, the subgraph $(V_{\mathrm{vis}}, E_{\mathrm{vis}})$ of $G$ is connected. Moreover, $r \in e_r = w_0 \subseteq V_{\mathrm{vis}}$, and for every $v \in T \setminus \{r\}$, since $L'_E(a_v) = \beta_v \neq \alpha_v = L_E(a_v)$, we must have $a_v \in E_{\mathrm{vis}}$ and hence $v \in a_v \subseteq V_{\mathrm{vis}}$.

Fix any $v \in T \setminus \{r\}$ and take a simple path $Q$ from $r$ to $v$ in $(V_{\mathrm{vis}}, E_{\mathrm{vis}})$.
- $Q$ cannot use $e_r = \{r, x_r\}$, since $x_r$ has degree $1$ in $G$ and $x_r \notin \{r, v\}$.
- For any $u \in T \setminus \{r\}$, $Q$ cannot enter $\{y_u, z_u\}$, since $u$ is a cut-vertex separating $\{y_u, z_u\}$ from $V_G \setminus \{y_u, z_u\}$ and $r, v \notin \{y_u, z_u\}$.
Hence $Q$ uses only edges of $E_{\mathrm{vis}} \cap E_{\mathrm{sub}} = F_G$. Because every internal vertex of each subdivided path $P_e$ ($e \in E_H$) has degree $2$ in $G$, whenever the simple path $Q$ (with endpoints $r, v \in V_H$) uses any edge of $P_e$, it must traverse the entire path $P_e$, so $E(P_e) \subseteq F_G$ and thus $e \in F_H$. Contracting each path $P_e$ along $Q$ to the edge $e$ yields a path from $r$ to $v$ in $(V_H, F_H)$. Since this holds for all $v \in T \setminus \{r\}$, the component of $(V_H, F_H)$ containing $r$ contains all of $T$. $\square$

Finally, since the subdivided paths $P_e$ ($e \in F_H$) are pairwise edge-disjoint subsets of $F_G$ each of size $L$, the Lemma gives
$$
2 L |F_H| \;\le\; 2 |F_G| \;\le\; \sum_{e' \in F_G} c(e') \;\le\; \sum_{e \in E_G} c(e) \;=\; s \;\le\; t \;=\; 2 L k + 4(|T| - 1).
$$
Since $L = 2|T|$, we have $4(|T| - 1) = 2L - 4 < 2L$, so $2 L |F_H| < 2 L (k + 1)$. Dividing by $2L > 0$ gives $|F_H| < k + 1$, and because $|F_H|$ and $k$ are integers, $|F_H| \le k$. Taking any spanning tree of the connected component of $(V_H, F_H)$ containing $T$ yields a Steiner tree for $T$ in $H$ with at most $|F_H| \le k$ edges. $\square$

This settles both `L1217–1219` ($|S| = 1$) and `L1444–1445` of `arXiv:0809.2236v1` unconditionally in the affirmative.

---

## Verification

`targets/agnarsson-0809.2236-edge-relabel-privileged/verify.py` (exact pure Python, AST-audited zero-float / zero-`Div` / zero-`Pow` / zero-`random`) verifies:
1. Full construction invariants (simplicity, connectedness, bijective labelings onto $\{1, \dots, m\}$, $|S| = 1$, $t < 2m = O(m)$) and **exact step-by-step swap simulation** of `Process(r, e_r)` across 5 Steiner Tree instances (path, path with non-terminal, triangle, 6-vertex graph with degree-3 Steiner vertex, 7-vertex graph with cycles + non-terminals), confirming exact swap count $2L|E^*| + 4(|T|-1)$ and exact final labeling $L'_E$.
2. Exact **BFS** shortest-swap checks on small unsubdivided (`L = 1`) and `L = 2` instances (`P_2` at `L = 1`, `P_2` at `L = 2`, `P_3` with non-terminal, `K_3` with non-terminal, `P_3` all-terminal, `K_{1,2}` all-terminal) confirming zero shortcuts beat `2L k^* + 4(|T|-1)` (and confirming the fixed NO-instance $(P_4, (1,2,3), (1,3,2), \{1\}, 1)$ is unsolvable for ALL $t$).
3. Exhaustive **DFS** check of the backtrack-free Token-Return Lemma on $K_3$, $C_4$, and $K_4 - e$ (confirming every non-trivial closed walk restoring all edge labels has length $\ge 2|F_G|$).
4. Exact integer inequality $4(|T| - 1) < 2L$ and `2 L |F_H| <= 2 L k + 4(|T|-1) < 2 L (k+1)` for all $2 \le |T| \le 30$, $1 \le k \le 30$.
