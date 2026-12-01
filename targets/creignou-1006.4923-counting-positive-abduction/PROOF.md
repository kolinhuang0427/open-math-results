# Proof: Counting Positive Abduction for Affine Clones is $\#\mathrm{P}$-Complete

**Status:** Complete proofs for both $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$ and $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$ across all $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$, with exact zero-float mechanical verification ([`verify.py`](verify.py)).

## 1. Theorem Statement

Let $B$ be a finite set of Boolean functions such that $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ in Post's lattice (that is, $[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}$). Then:
1. Counting **subset-minimal** positive explanations for propositional $B$-formulae with a positive literal manifestation, $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$, is **$\#\mathrm{P}$-complete** (already via a parsimonious polynomial-time / logspace many-one reduction).
2. Counting **all** positive explanations, $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$, is **$\#\mathrm{P}$-complete** (via a polynomial-time Turing reduction).

This closes the open complexity gap (`in #P`, Theorem 14 / `thm:counting-p-abd`) in Creignou, Schmidt, and Thomas (`arXiv:1006.4923v1` `L1558–1570` / *J. Logic and Computation* **22**(5):1145–1170, 2012), also highlighted in `arXiv:1009.1990v1` (`L1134–1146`) and `arXiv:2603.05055v1` (`L2316–2320`).

Since membership in $\#\mathrm{P}$ for both problems is already proved in Theorem 14 of `arXiv:1006.4923v1` (via $\mathrm{P}$-time verification of $\Gamma \cup E$ satisfiability and $\Gamma \cup E \models q$ for $[B] \subseteq \mathrm{L}$), it suffices to prove $\#\mathrm{P}$-hardness for the smallest clone $\mathrm{L}_2 = [\{\oplus_3\}]$ (where $\oplus_3(x,y,z) = x \oplus y \oplus z$). Any finite basis $B$ with $\mathrm{L}_2 \subseteq [B]$ expresses $\oplus_3$ by a fixed constant-size $B$-formula $\tau(x,y,z)$, so nesting $\tau$ to constant depth $2$ simulates the $5$-ary odd-parity connective $x_1 \oplus x_2 \oplus x_3 \oplus x_4 \oplus x_5 = \tau(x_1, x_2, \tau(x_3, x_4, x_5))$ with only constant blowup per constraint.

---

## 2. Common Affine Graph Gadget ($\mathrm{L}_2$-Bipartiteness Encoding)

Given any undirected multigraph $G = (V_G, E_G)$ (with edge labels $e \in E_G$, endpoints $\{u_e, v_e\}$ with $u_e \neq v_e$), construct an instance $\mathcal{P}(G) = (\Gamma_G, A_G, q)$ of $\mathrm{P}\text{-}\mathrm{ABD}(\mathrm{L}_2, +\mathcal{Q})$ as follows:
- **Variables:** vertex variables $\{z_v : v \in V_G\}$, edge hypothesis variables $A_G := \{x_e : e \in E_G\}$, the observation variable $q$, and four auxiliary variables $t, a, b, c$.
- **Constant-$1$ gadget in $\mathrm{L}_2$:** add the three $\mathrm{L}_2$-formulae
  $$t \oplus a \oplus b, \qquad t \oplus a \oplus c, \qquad t \oplus b \oplus c.$$
  (Satisfied iff each equals $1$ over $\mathbb{F}_2$.) Adding the three equations over $\mathbb{F}_2$ cancels $a, b, c$ and forces $t = 1$ in every model of $\Gamma_G$. Meanwhile $t = 1, a = b = c = 1$ (and $t=1, a=b=c=0$) satisfies all three.
- **Edge constraints:** for each edge $e = \{u, v\} \in E_G$, add the $\mathrm{L}_2$-formula
  $$x_e \oplus t \oplus (z_u \oplus z_v \oplus q),$$
  which under $t = 1$ is equivalent to $x_e \oplus z_u \oplus z_v \oplus q = 0$, i.e., $x_e = z_u \oplus z_v \oplus q \pmod 2$.

**Lemma 1 (Exact Equivalence to Non-Bipartiteness).** *For every subset $F \subseteq E_G$ (identified with the positive literal set $\{x_e : e \in F\} \subseteq A_G$):*
1. *$\Gamma_G \cup F$ is always satisfiable (via $t=a=b=c=1$, $q=1$, $z_v = 1$ for all $v \in V_G$, and $x_e = 1$ for all $e \in E_G$).*
2. *$\Gamma_G \cup F \models q$ holds if and only if the subgraph $(V_G, F)$ is **non-bipartite**.*

*Proof.* Under $t = 1, q = 1, z \equiv 1$, every equation gives $x_e = 1 \oplus 1 \oplus 1 = 1$, proving (1). For (2), $\Gamma_G \cup F \models q$ holds iff $\Gamma_G \cup F \cup \{q = 0\}$ is unsatisfiable. Setting $q = 0$ and $t = 1$ forces $z_u \oplus z_v = x_e$ for all $e \in E_G$; setting $x_e = 1$ for $e \in F$ requires $z_u \neq z_v$ for all $\{u, v\} \in F$ (while edges $e \notin F$ leave $x_e$ free to equal $z_u \oplus z_v$, and $a=b=c=0$ satisfies the $t=1$ gadget). Thus $\Gamma_G \cup F \cup \{q=0\}$ has a model iff $(V_G, F)$ admits a proper $2$-coloring $z : V_G \to \{0,1\}$, i.e., iff $(V_G, F)$ is bipartite. $\square$

---

## 3. Proof of $\#\mathrm{P}$-Completeness for $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$

**Parsimonious reduction from $\#\text{-}s\text{-}t\text{ Simple Paths}$ (Valiant 1979):**
Given an undirected graph $K = (V_K, E_K)$ and distinct vertices $s, t \in V_K$ (with $\{s, t\} \notin E_K$; if $\{s, t\} \in E_K$, keep it in $E_K$ — subdivision handles it identically!):
1. Construct a graph $G = (V_G, E_G)$ by subdividing every edge $e = \{u, v\} \in E_K$ with a fresh midpoint vertex $w_e$ into two edges $\{u, w_e\}, \{w_e, v\}$, and adding one new edge $e^* = \{s, t\}$.
2. Let $K_{\mathrm{sub}} = (V_G, E_G \setminus \{e^*\})$. Since $K_{\mathrm{sub}}$ is bipartite with bipartition $(V_K, \{w_e : e \in E_K\})$, every cycle inside $K_{\mathrm{sub}}$ has even length, and $s, t \in V_K$ lie in the same part.
3. By Lemma 1, a subset $F \subseteq A_G$ is a positive explanation of $\mathcal{P}(G)$ iff $(V_G, F)$ is non-bipartite, iff $(V_G, F)$ contains an odd cycle. Hence the **subset-minimal** positive explanations of $\mathcal{P}(G)$ are **precisely** the edge sets of simple odd cycles of $G$.
4. Every simple odd cycle $C$ of $G$ cannot lie in the bipartite graph $K_{\mathrm{sub}}$, so $C$ must contain the edge $e^* = \{s, t\}$. Removing $e^*$ from $C$ leaves a simple $s$-$t$ path in $K_{\mathrm{sub}}$, which corresponds bijectively (by contracting each degree-2 midpoint $w_e$) to a simple $s$-$t$ path in $K$. Conversely, every simple $s$-$t$ path in $K$ subdivides into an even-length simple $s$-$t$ path in $K_{\mathrm{sub}}$, which together with $e^*$ forms a simple odd cycle of $G$.

Therefore,
$$\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](\mathcal{P}(G)) = \#\text{Simple-}s\text{-}t\text{-Paths}(K).$$
Because $\#\text{-}s\text{-}t\text{ Simple Paths}$ is $\#\mathrm{P}$-complete (Valiant 1979) and the map $K \mapsto \mathcal{P}(G)$ runs in deterministic polynomial time (and logarithmic space) for any finite $B$ with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$, $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$ is $\#\mathrm{P}$-complete. $\square$

---

## 4. Proof of $\#\mathrm{P}$-Completeness for $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$

**Polynomial-time Turing reduction from $\#\mathrm{VertexCovers}$ ($\#\mathrm{MONOTONE}\text{-}2\mathrm{SAT}$, Valiant 1979):**
Given a simple graph $H = (V_H, E_H)$, isolated vertices multiply $\#\mathrm{VertexCovers}(H)$ by $2$ each, so we strip all isolated vertices first and assume every vertex in $V_H$ has degree $\ge 1$ (if $E_H = \emptyset$, return $2^{|V_H|}$). Let $m_H = |E_H| \ge 1$.

1. Form a multigraph $G_H$ on vertex set $V_H \cup \{r\}$ ($r \notin V_H$) by adding, for each edge $e = \{u, v\} \in E_H$, a triangle of $3$ labeled edges $(u, v), (u, r), (v, r)$. Thus $M := |E(G_H)| = 3 m_H$.
2. For each integer $w \in \{1, 2, \dots, M + 1\}$, let $G_H^{(w)}$ be the multigraph obtained by replacing every edge $e \in E(G_H)$ with $w$ parallel copies $e^{(1)}, \dots, e^{(w)}$ (so $|E(G_H^{(w)})| = w M$, polynomial in $|H|$).
3. Query the $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$ oracle on $\mathcal{P}(G_H^{(w)})$ for $w = 1, \dots, M + 1$. By Lemma 1, the number of bipartite edge subsets of $G_H^{(w)}$ is
   $$B(w) := 2^{w M} - \#\mathrm{ABD}[+P](\mathcal{P}(G_H^{(w)})).$$
4. A subset $F' \subseteq E(G_H^{(w)})$ is bipartite on $V_H \cup \{r\}$ iff its shadow $F = \{e \in E(G_H) : F' \text{ uses at least one copy of } e\}$ is bipartite on $V_H \cup \{r\}$. Each $e \in F$ offers $2^w - 1$ non-empty choices among its $w$ copies, so
   $$B(w) = \sum_{j=0}^{M} c_j \,(2^w - 1)^j, \qquad\text{where } c_j := \#\{F \subseteq E(G_H) : |F| = j \text{ and } F \text{ is bipartite}\}.$$
5. Since $x_w := 2^w - 1$ takes $M+1$ distinct integer values for $w = 1, \dots, M+1$, exact rational polynomial interpolation (e.g., Newton divided differences in exact $\mathbb{Q}$-arithmetic; all $x_w \le 2^{3 m_H + 2}$ have polynomial bit-length) uniquely recovers every integer coefficient $c_0, c_1, \dots, c_M$ in polynomial time.

**Lemma 2.** *$c_j = 0$ for all $j > 2 m_H$, and $c_{2 m_H} = \#\mathrm{VertexCovers}(H)$.*

*Proof.* The edges of $G_H$ partition into $m_H$ triangles $\{u, v, r\}$ ($\{u, v\} \in E_H$). Any bipartite subgraph $F \subseteq E(G_H)$ contains at most $2$ edges from each triangle, so $|F| \le 2 m_H$ and $c_j = 0$ for $j > 2 m_H$.

For $|F| = 2 m_H$, $F$ must contain **exactly $2$** edges from each of the $m_H$ triangles. Fix any proper $2$-coloring $z : V_H \cup \{r\} \to \{0,1\}$ of $(V_H \cup \{r\}, F)$, normalized by replacing $z$ with $1 \oplus z$ if necessary so that $z_r = 0$. In each triangle $\{u, v, r\}$, every edge in $F$ must be bichromatic under $z$; a triangle on $\{0, 1\}$-colors has at most $2$ bichromatic edges, and achieves $2$ bichromatic edges iff $\{z_u, z_v\} \neq \{0, 0\}$, i.e., $z_u = 1$ or $z_v = 1$. Therefore $S := \{v \in V_H : z_v = 1\}$ is a vertex cover of $H$, and $F$ equals the exact set $F_S$ of all cut edges of $G_H$ between $S$ and $(V_H \setminus S) \cup \{r\}$.

Finally, for every vertex cover $S$ of $H$, $(V_H \cup \{r\}, F_S)$ is **connected**: since $H$ has no isolated vertices, every $v \in V_H$ lies on some edge $\{u, v\} \in E_H$; either $v \in S$ (so $(v, r) \in F_S$) or $v \notin S$ whence $u \in S$ (so $(u, v), (u, r) \in F_S$, giving the path $v - u - r$). Hence $(V_H \cup \{r\}, F_S)$ has a unique $2$-coloring with $z_r = 0$, proving that $S \mapsto F_S$ is a bijection between vertex covers of $H$ and bipartite subgraphs $F \subseteq E(G_H)$ of size $2 m_H$. $\square$

Since $\#\mathrm{VertexCovers}$ ($\#\mathrm{MONOTONE}\text{-}2\mathrm{SAT}$) is $\#\mathrm{P}$-complete (Valiant 1979), $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$ is $\#\mathrm{P}$-complete for every finite $B$ with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$. $\square$
