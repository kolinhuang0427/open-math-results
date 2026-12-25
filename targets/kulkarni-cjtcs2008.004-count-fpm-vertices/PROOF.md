# Proof: Counting Vertices of $\mathrm{FPM}(G)$ on Planar Graphs Is $\#\mathbf{P}$-Complete

## 1. Problem Statement and Definitions

In *Chicago Journal of Theoretical Computer Science* **2008**, Article 4 (`doi:10.4086/cjtcs.2008.004`), §7 p. 23, Kulkarni, Mahajan, and Varadarajan ask:

> "A combinatorially interesting, though not necessarily practical, question is whether for planar graphs (or for that matter, any class of graphs where counting perfect matchings is in NC), one can count half-integral perfect matchings (vertices of FPM(G)) in NC."

For a finite simple undirected graph $K = (V(K), E(K))$, the **fractional perfect matching polytope** (§2.1, p. 3, Eq. (1)) is
$$\mathrm{FPM}(K) = \left\{ x \in \mathbb{R}^{E(K)} : x_e \ge 0 \ \forall e \in E(K), \quad \sum_{e \ni u} x_e = 1 \ \forall u \in V(K) \right\}.$$
Let $\mathrm{vert}(\mathrm{FPM}(K))$ denote the set of extreme points (vertices) of $\mathrm{FPM}(K)$, and let $\mathrm{PM}(K) \subseteq \mathrm{FPM}(K)$ be the convex hull of the indicator vectors of perfect matchings of $K$ (so $\mathrm{vert}(\mathrm{PM}(K))$ corresponds to the set of perfect matchings of $K$).

Define the counting problems:
- $\#\mathrm{VertFPM}$: given a finite simple graph $K$, output $|\mathrm{vert}(\mathrm{FPM}(K))|$.
- $\#\mathrm{StrictVertFPM}$: given a finite simple graph $K$, output $|\mathrm{vert}(\mathrm{FPM}(K)) \setminus \mathrm{vert}(\mathrm{PM}(K))|$.
- $\#\mathrm{Matchings}$: given a finite simple graph $G$, output $|\mathcal{M}(G)|$, where $\mathcal{M}(G)$ is the set of all matchings (not necessarily perfect, including $\emptyset$) of $G$.

Note that for planar graphs, counting perfect matchings $|\mathrm{vert}(\mathrm{PM}(K))|$ is in $\mathbf{NC}$ (Kasteleyn 1967; Little 1974; Vazirani 1989; Mahajan–Subramanya–Vinay 2004, cited in KMV'08 §1 p. 2).

---

## 2. Main Result

**Theorem.** Both $\#\mathrm{VertFPM}$ and $\#\mathrm{StrictVertFPM}$ are $\#\mathbf{P}$-complete even when restricted to simple planar graphs $H$ of maximum degree at most $7$ that possess a unique perfect matching ($|\mathrm{vert}(\mathrm{PM}(H))| = 1$). The same $\#\mathbf{P}$-completeness holds when $H$ is additionally required to be connected (under $\mathbf{NC}$-computable / polynomial-time Turing reductions).

**Corollary (Negative answer to KMV'08 §7, p. 23).** Neither $\#\mathrm{VertFPM}$ nor $\#\mathrm{StrictVertFPM}$ on planar graphs (a class where counting perfect matchings is in $\mathbf{NC}$) lies in $\mathbf{NC}$ — or even in $\mathbf{FP}$ — unless $\mathbf{FP} = \#\mathbf{P}$ (which implies $\mathbf{P} = \mathbf{PP}$ and $\mathbf{P} = \mathbf{PH} = \mathbf{P}^{\#\mathbf{P}}$ by Toda's theorem).

*(Remark: For any class of **bipartite** graphs where counting perfect matchings is in $\mathbf{NC}$, $\mathrm{FPM}(G) = \mathrm{PM}(G)$, so $|\mathrm{vert}(\mathrm{FPM}(G))| = |\mathrm{vert}(\mathrm{PM}(G))|$ is trivially in $\mathbf{NC}$ and $|\mathrm{vert}(\mathrm{FPM}(G)) \setminus \mathrm{vert}(\mathrm{PM}(G))| = 0$.)*

---

## 3. Lemma 1: Self-Contained Characterization of $\mathrm{vert}(\mathrm{FPM}(K))$

*(This standard theorem from Lovász–Plummer [23] is already stated in KMV'08 §2.1 p. 3 and Lemma 14 p. 22; we include a complete self-contained proof for full rigor.)*

**Lemma 1.** Let $K = (V, E)$ be a finite simple graph and $y \in \mathrm{FPM}(K)$. Then $y \in \mathrm{vert}(\mathrm{FPM}(K))$ if and only if $y_e \in \{0, 1/2, 1\}$ for every $e \in E$ and the subgraph $K_F = (V_F, F)$ formed by the edges $F = \{e \in E : y_e = 1/2\}$ (with no isolated vertices) is a vertex-disjoint union of simple odd cycles. In that case, $\{e \in E : y_e = 1\}$ is a partial matching covering exactly $V \setminus V_F$, and $y$ is uniquely determined by its pair $(M, \mathcal{C})$ of matching edges $M = \{e : y_e = 1\}$ and odd cycles $\mathcal{C}$ (components of $K_F$).

*Proof.* Note that every $y \in \mathrm{FPM}(K)$ satisfies $0 \le y_e \le 1$ for all $e \in E$, since $y \ge 0$ and the incident sum at each endpoint equals $1$.

**($\Rightarrow$)** Suppose $y \in \mathrm{vert}(\mathrm{FPM}(K))$, and let $F = \{e \in E : 0 < y_e < 1\}$ with subgraph $K_F = (V_F, F)$ (no isolated vertices). Put $\varepsilon = \min_{e \in F} \min(y_e, 1 - y_e) > 0$ (if $F = \emptyset$, then $y \in \{0, 1\}^E$ and $\{e : y_e = 1\}$ is a perfect matching, so the claim holds).

1. *Minimum degree $\ge 2$:* If $u \in V_F$ had a unique incident edge $e \in F$, then $y_e = 1 - \sum_{e' \ni u,\, e' \notin F} y_{e'} \in \mathbb{Z}$, contradicting $0 < y_e < 1$. Thus $\delta(K_F) \ge 2$.
2. *No even cycle in $K_F$:* Suppose $C = (e_1, e_2, \dots, e_{2r})$ is a simple even cycle in $K_F$ (with $r \ge 2$ since $K$ is simple). Define $d \in \mathbb{R}^E$ by $d(e_i) = (-1)^i \varepsilon$ for $1 \le i \le 2r$ and $d(e) = 0$ otherwise. At every vertex of $C$ one incident edge receives $+\varepsilon$ and the other $-\varepsilon$, so $\sum_{e \ni u} d(e) = 0$ for all $u \in V$. By definition of $\varepsilon$, $0 \le y_e \pm d(e) \le 1$ for all $e \in E$, hence $y \pm d \in \mathrm{FPM}(K)$. Since $d \neq 0$ and $y = \frac{1}{2}(y+d) + \frac{1}{2}(y-d)$, this contradicts extremality of $y$.
3. *Every connected component $D$ of $K_F$ is a single simple odd cycle:* Since $\delta(D) \ge 2$, $D$ contains a simple cycle $C$, which must be odd by (2). Suppose for contradiction that $D \neq C$.
   - *Subcase 3a ($V(D) = V(C)$):* There is a chord $e = (u, u') \in E(D) \setminus E(C)$ between two distinct vertices $u, u' \in V(C)$. The vertices $u, u'$ partition $C$ into two internally disjoint paths $Q_1, Q_2$ with $|E(Q_1)| + |E(Q_2)| = |E(C)|$ odd, so one of $Q_1, Q_2$ has odd length; together with $e$ it forms a simple even cycle in $D$, contradicting (2).
   - *Subcase 3b ($V(D) \neq V(C)$):* Since $D$ is connected, pick an edge $(p_0, p_1) \in E(D)$ with $p_0 \in V(C)$ and $p_1 \notin V(C)$. Extend greedily to a walk $p_0, p_1, p_2, \dots$ in $D$ without immediately backtracking ($p_{i+1} \neq p_{i-1}$), which is always possible because $\delta(D) \ge 2$. Stop at the first index $t \ge 2$ such that $p_t \in V(C) \cup \{p_0, \dots, p_{t-1}\}$.
     - If $p_t \in V(C) \setminus \{p_0\}$: then $P = (p_0, p_1, \dots, p_t)$ is a simple path of length $\ge 2$ with distinct endpoints $p_0, p_t \in V(C)$ and all internal vertices outside $V(C)$. The endpoints split $C$ into two paths $Q_1, Q_2$ of opposite parity (since $|E(C)|$ is odd). Choosing $Q_j$ of the same parity as $P$, the union $P \cup Q_j$ is a simple even cycle in $D$, contradicting (2).
     - Otherwise $p_t = p_s$ for a unique $0 \le s \le t - 3$ (since $K$ is simple and the walk does not backtrack, $t - s \ge 3$). Set $C' = (p_s, p_{s+1}, \dots, p_t)$ (a simple cycle in $D$, edge-disjoint from $C$, which must be odd by (2)) and $P = (p_0, \dots, p_s)$ (a simple path of length $\ell = s \ge 0$ meeting $C$ only at $u = p_0$ and $C'$ only at $v = p_s$; when $\ell = 0$, $u = v$ is the unique shared vertex of $C$ and $C'$).
     - Set $\eta = \varepsilon / 2 > 0$ and define $d \in \mathbb{R}^E$ supported on $E(C) \cup E(P) \cup E(C')$ as follows:
       - Along the odd cycle $C = (e_1, \dots, e_{2a+1})$ starting and ending at $u$: $d(e_i) = (-1)^{i-1} \eta$ (so both edges incident to $u$ get $+\eta$, and every other vertex of $C$ sums to $0$).
       - If $\ell = 0$: along $C' = (f_1, \dots, f_{2b+1})$ starting and ending at $u = v$: $d(f_j) = (-1)^j \eta$ (so both edges incident to $u$ get $-\eta$). Sum at $u$ is $(+\eta + \eta) + (-\eta - \eta) = 0$.
       - If $\ell \ge 1$: along $P = (g_1, \dots, g_\ell)$ from $u$ to $v$: $d(g_k) = (-1)^k \cdot 2\eta$ (so $g_1$ at $u$ gets $-2\eta$, making the sum at $u$ equal $+\eta + \eta - 2\eta = 0$; every internal vertex of $P$ sums to $0$; and $g_\ell$ at $v$ gets $(-1)^\ell \cdot 2\eta$). Along $C' = (f_1, \dots, f_{2b+1})$ starting and ending at $v$: $d(f_j) = (-1)^{\ell + j} \eta$ (so both edges of $C'$ incident to $v$ get $-(-1)^\ell \eta$, making the sum at $v$ equal $(-1)^\ell \cdot 2\eta - (-1)^\ell \eta - (-1)^\ell \eta = 0$, and every other vertex of $C'$ sums to $0$).
     - In both cases $\sum_{e \ni w} d(e) = 0$ for all $w \in V$, $d \neq 0$, and $|d(e)| \le 2\eta = \varepsilon \le \min(y_e, 1 - y_e)$ for all $e \in F$ (and $d(e) = 0$ for $e \notin F$). Thus $y \pm d \in \mathrm{FPM}(K)$ and $y = \frac{1}{2}(y+d) + \frac{1}{2}(y-d)$, contradicting extremality of $y$.
4. *Exact edge weights:* For any odd cycle component $C = (e_1, \dots, e_{2a+1})$ of $K_F$, every vertex $w \in V(C)$ has two incident edges in $F$ (both positive weight), so no edge outside $F$ incident to $w$ can have weight $1$ (else the sum at $w$ would exceed $1$). Thus $y_{e_i} + y_{e_{i+1}} = 1$ for all $i \pmod{2a+1}$. Writing $y_{e_1} = \frac{1}{2} + \delta$, induction gives $y_{e_i} = \frac{1}{2} + (-1)^{i-1}\delta$. At $i = 2a+1$ we get $y_{e_{2a+1}} = \frac{1}{2} + \delta$, so $1 = y_{e_{2a+1}} + y_{e_1} = 1 + 2\delta$, forcing $\delta = 0$ and $y_{e_i} = 1/2$ for all $e_i \in E(C)$. Finally, every vertex $w \in V \setminus V_F$ has all incident weights in $\{0, 1\}$ summing to $1$, so it is incident to exactly one edge with $y_e = 1$.

**($\Leftarrow$)** Suppose $y \in \mathrm{FPM}(K)$ has $y_e \in \{0, 1/2, 1\}$ and $K_F = (V_F, \{e : y_e = 1/2\})$ is a vertex-disjoint union of simple odd cycles. Suppose $y = \frac{1}{2}(y^{(1)} + y^{(2)})$ with $y^{(1)}, y^{(2)} \in \mathrm{FPM}(K)$.
- If $y_e = 0$, then $y^{(1)}_e, y^{(2)}_e \ge 0$ forces $y^{(1)}_e = y^{(2)}_e = 0$.
- If $y_e = 1$, then $y^{(1)}_e, y^{(2)}_e \le 1$ forces $y^{(1)}_e = y^{(2)}_e = 1$.
- For each odd cycle component $C = (e_1, \dots, e_{2a+1})$ of $K_F$, every vertex $w \in V(C)$ has all incident edges outside $E(C)$ equal to $0$ in both $y^{(1)}$ and $y^{(2)}$. Hence $y^{(1)}_{e_i} + y^{(1)}_{e_{i+1}} = 1$ for all $i \pmod{2a+1}$. Writing $y^{(1)}_{e_1} = \frac{1}{2} + \delta$ yields $y^{(1)}_{e_{2a+1}} = \frac{1}{2} + \delta$ and $1 + 2\delta = 1$, so $\delta = 0$ and $y^{(1)}_{e_i} = 1/2 = y^{(2)}_{e_i}$.

Therefore $y^{(1)} = y^{(2)} = y$, proving $y \in \mathrm{vert}(\mathrm{FPM}(K))$. $\square$

---

## 4. Membership in $\#\mathbf{P}$

Given a finite simple graph $K = (V, E)$, design a nondeterministic polynomial-time Turing machine $N$ that orders $E = (e_1, \dots, e_m)$, branches over $z(e_i) \in \{0, 1, 2\}$ for each $i = 1, \dots, m$ (representing $y(e_i) = z(e_i)/2$), and deterministically accepts if and only if:
1. For every $u \in V$, $\sum_{e \ni u} z(e) = 2$.
2. In the subgraph $K_F = (V_F, F)$ formed by $F = \{e \in E : z(e) = 1\}$ (no isolated vertices), every vertex has degree $2$ and every connected component has an odd number of vertices.

Check (2) holds iff $K_F$ is a vertex-disjoint union of simple odd cycles (a finite simple graph has all degrees equal to $2$ iff it is a vertex-disjoint union of simple cycles). By Lemma 1, valid vectors $z$ are in exact bijection with $\mathrm{vert}(\mathrm{FPM}(K))$, and each $z$ corresponds to a unique nondeterministic path. All checks take polynomial (in fact linear) time. Hence $\#\mathrm{VertFPM} \in \#\mathbf{P}$. Adding the condition $F \neq \emptyset$ puts $\#\mathrm{StrictVertFPM} \in \#\mathbf{P}$ as well.

---

## 5. The Paw Reduction and $\#\mathbf{P}$-Hardness

### 5.1. Construction

Given any finite simple planar bipartite graph $G = (V, E)$ (possibly empty or disconnected), define $H = \mathrm{Paw}(G)$ by attaching a private 4-vertex **paw** gadget to each vertex $v \in V$:
$$V(H) = V \sqcup \bigsqcup_{v \in V} \{a_v, b_v, c_v\}, \qquad E(H) = E \sqcup \bigsqcup_{v \in V} \{va_v,\ a_vb_v,\ b_vc_v,\ c_va_v\}.$$
Here $T_v = \{a_v, b_v, c_v\}$ induces a private triangle $C_3$ connected to $G$ solely by the bridge $va_v$.

### 5.2. Structural Properties of $H = \mathrm{Paw}(G)$

1. **Size and complexity:** $|V(H)| = 4|V|$, $|E(H)| = |E| + 4|V|$. The transformation $G \mapsto H$ runs in deterministic linear time, logspace, and $\mathbf{AC}^0$ (hence $\mathbf{NC}$).
2. **Simplicity:** $H$ has no self-loops or parallel edges because $G$ is simple and each $T_v$ consists of fresh vertices private to $v$.
3. **Planarity:** Fix any planar embedding of $G$. Around each $v \in V$, choose a small open disk $B_v$ meeting no other vertex and no edge not incident to $v$, and embed the paw $(v, a_v, b_v, c_v)$ strictly inside a single face sector of $B_v$ incident to $v$ (if $\deg_G(v) = 0$, embed it arbitrarily in $B_v$). No crossings are introduced, so $H$ is planar.
4. **Maximum degree:** $\deg_H(v) = \deg_G(v) + 1$, $\deg_H(a_v) = 3$, and $\deg_H(b_v) = \deg_H(c_v) = 2$. Thus for $\Delta(G) \le 6$, we have $\Delta(H) \le 7$ (note: if $|V| = 0$, $\Delta(H) = 0$).
5. **Connectedness:** $H$ is connected if and only if $G$ is connected.
6. **Unique perfect matching ($|\mathrm{vert}(\mathrm{PM}(H))| = 1$):** The edge set $M_0 = \{va_v, b_vc_v : v \in V\}$ is a perfect matching of $H$. Conversely, let $P$ be any perfect matching of $H$. For each $v \in V$, the vertex subset $T_v = \{a_v, b_v, c_v\}$ has odd cardinality $3$, and its cut $\delta_H(T_v) = \{va_v\}$ contains a single edge; parity forces $va_v \in P$. Then $b_v$ and $c_v$ have only the edge $b_vc_v$ remaining available, forcing $b_vc_v \in P$. Thus $M_0 \subseteq P$, and since $M_0$ covers all of $V(H)$, $P = M_0$.

### 5.3. Exact Bijection $\mathcal{M}(G) \xrightarrow{\sim} \mathrm{vert}(\mathrm{FPM}(H))$

**Lemma 2.** For every finite simple **bipartite** graph $G = (V, E)$, setting $H = \mathrm{Paw}(G)$, we have
$$|\mathrm{vert}(\mathrm{FPM}(H))| = |\mathcal{M}(G)| \qquad\text{and}\qquad |\mathrm{vert}(\mathrm{FPM}(H)) \setminus \mathrm{vert}(\mathrm{PM}(H))| = |\mathcal{M}(G)| - 1.$$

*Proof.* Define $\Phi : \mathcal{M}(G) \to \mathbb{R}^{E(H)}$ as follows. For a matching $M \in \mathcal{M}(G)$, let $y = \Phi(M)$ be given by:
- For $e \in E$: $y(e) = 1$ if $e \in M$, and $y(e) = 0$ otherwise.
- For each $v \in V$:
  - If $v$ is **unmatched** by $M$: $y(va_v) = 1$, $y(b_vc_v) = 1$, and $y(a_vb_v) = y(c_va_v) = 0$.
  - If $v$ is **matched** by $M$: $y(va_v) = 0$, and $y(a_vb_v) = y(b_vc_v) = y(c_va_v) = 1/2$.

1. *Well-defined into $\mathrm{vert}(\mathrm{FPM}(H))$:* Every edge of $H$ has weight in $\{0, 1/2, 1\}$. Each vertex $v \in V$ either has a unique weight-$1$ edge in $M$ (with $y(va_v)=0$, sum $1$) or no edge in $M$ (with $y(va_v)=1$, sum $1$). On each $T_v$, if $v$ is unmatched then $va_v$ and $b_vc_v$ are disjoint weight-$1$ edges covering $v, a_v, b_v, c_v$; if $v$ is matched then $(a_v, b_v, c_v)$ is a private weight-$1/2$ triangle covering $T_v$ (sum $1$ at each of $a_v, b_v, c_v$). Thus $\Phi(M) \in \mathrm{FPM}(H)$ and its support consists of pairwise vertex-disjoint weight-$1$ edges and weight-$1/2$ triangles. By Lemma 1($\Leftarrow$), $\Phi(M) \in \mathrm{vert}(\mathrm{FPM}(H))$.
2. *Injective:* For every $M \in \mathcal{M}(G)$, $M = \{e \in E : \Phi(M)(e) = 1\}$. Thus $\Phi(M) = \Phi(M') \implies M = M'$.
3. *Surjective:* Let $y \in \mathrm{vert}(\mathrm{FPM}(H))$. By Lemma 1($\Rightarrow$), $y \in \{0, 1/2, 1\}^{E(H)}$, and the edges of weight $1/2$ form vertex-disjoint simple odd cycles.
   - For each $v \in V$, the edge $va_v$ is a bridge of $H$ (removing it separates $T_v$ from $V(H) \setminus T_v$). No simple cycle can contain a bridge, so $y(va_v) \in \{0, 1\}$.
   - *Case A ($y(va_v) = 1$):* Since $\sum_{e \ni v} y(e) = 1$, we have $y(e) = 0$ for every $e \in E$ incident to $v$. Since $\sum_{e \ni a_v} y(e) = 1$, we have $y(a_vb_v) = y(c_va_v) = 0$, and then $\sum_{e \ni b_v} y(e) = 1$ forces $y(b_vc_v) = 1$.
   - *Case B ($y(va_v) = 0$):* Then $\sum_{e \in E,\, e \ni v} y(e) = 1$. On $T_v$, all three incident sums equal $1$ using only the three edges $a_vb_v, b_vc_v, c_va_v$:
     $$y(a_vb_v) + y(c_va_v) = y(a_vb_v) + y(b_vc_v) = y(b_vc_v) + y(c_va_v) = 1,$$
     whose unique solution is $y(a_vb_v) = y(b_vc_v) = y(c_va_v) = 1/2$.
   - Now consider the restriction $y|_E$. Every edge $e \in E$ with $y(e) = 1/2$ lies on a simple odd cycle $C$ of $H$ formed by weight-$1/2$ edges. Since no bridge $va_v$ has weight $1/2$, $C$ cannot enter any $T_v$, so $C$ lies completely inside $G$. **Because $G$ is bipartite, $G$ contains no odd cycles.** Hence no edge of $E$ has weight $1/2$, i.e., $y(e) \in \{0, 1\}$ for all $e \in E$.
   - Let $M = \{e \in E : y(e) = 1\}$. By the degree sum at each $v \in V$, $M$ is a matching of $G$, and a vertex $v \in V$ is matched by $M$ iff $\sum_{e \in E,\, e \ni v} y(e) = 1$ iff $y(va_v) = 0$. Cases A and B then force $y = \Phi(M)$.

Thus $\Phi$ is a bijection, giving $|\mathrm{vert}(\mathrm{FPM}(H))| = |\mathcal{M}(G)|$. Finally, $\Phi(\emptyset) = \mathbf{1}_{M_0}$ is the unique perfect matching of $H$ (property 6 of §5.2), and every nonempty $M \in \mathcal{M}(G)$ yields $\Phi(M)$ with weight $1/2$ on the triangle $T_v$ for each matched $v$, so $\Phi(M) \notin \mathrm{vert}(\mathrm{PM}(H))$. Hence $|\mathrm{vert}(\mathrm{FPM}(H)) \setminus \mathrm{vert}(\mathrm{PM}(H))| = |\mathcal{M}(G)| - 1$. $\square$

### 5.4. Completing the Proof of the Theorem and Corollary

**Hardness theorem invoked (Vadhan 2001).** Counting all matchings ($\#\mathrm{Matchings}$) is $\#\mathbf{P}$-complete even when restricted to simple planar bipartite graphs of maximum degree $6$:
- S. P. Vadhan, *"The Complexity of Counting in Sparse, Regular, and Planar Graphs"*, *SIAM Journal on Computing* **31**(2):398–427, 2001 (`doi:10.1137/S0097539797321602`).

*(Provenance note: The SIAM journal PDF is paywalled and `dash.harvard.edu` was gated by an AWS WAF verification challenge, so we did not inspect Vadhan's PDF text directly. The exact result — that counting all matchings in planar bipartite graphs of maximum degree $6$ is $\#\mathbf{P}$-complete — was cross-verified across multiple independent academic sources: the `uec.ac.jp` excerpt stating `"by Vadhan [16] showing that counting all matchings in a bipartite graph of maximum degree 4 and in a planar bipartite graph of maximum degree 6 is #P-complete"`, and `arXiv:2001.01493` [Miklós & Krész, withdrawn March 2021 with comment `"The presented result is not new. A proof of the main theorem appeared in Vadhan (2001)"`]. We therefore intentionally omit any unverified theorem number from Vadhan 2001.)*

- **General (possibly disconnected) simple planar graphs with $\Delta \le 7$ and $|\mathrm{vert}(\mathrm{PM}(H))| = 1$:** Given a simple planar bipartite graph $G$ of maximum degree $6$, compute $H = \mathrm{Paw}(G)$ in $\mathbf{AC}^0$ / logspace / linear time. By §5.2, $H$ is a simple planar graph with $\Delta(H) \le 7$ and unique perfect matching. By Lemma 2, $|\mathcal{M}(G)| = |\mathrm{vert}(\mathrm{FPM}(H))| = |\mathrm{vert}(\mathrm{FPM}(H)) \setminus \mathrm{vert}(\mathrm{PM}(H))| + 1$. Thus both $\#\mathrm{VertFPM}$ and $\#\mathrm{StrictVertFPM}$ are $\#\mathbf{P}$-hard (and by §4, $\#\mathbf{P}$-complete) on this class.
- **Connected restriction:** If $G = G_1 \sqcup \cdots \sqcup G_c$ has connected components $G_1, \dots, G_c$, then each $H_i = \mathrm{Paw}(G_i)$ is a **connected** simple planar graph with $\Delta(H_i) \le 7$ and $|\mathrm{vert}(\mathrm{PM}(H_i))| = 1$, and
  $$|\mathcal{M}(G)| = \prod_{i=1}^{c} |\mathcal{M}(G_i)| = \prod_{i=1}^{c} |\mathrm{vert}(\mathrm{FPM}(H_i))| = \prod_{i=1}^{c} \bigl(|\mathrm{vert}(\mathrm{FPM}(H_i)) \setminus \mathrm{vert}(\mathrm{PM}(H_i))| + 1\bigr).$$
  Computing the connected components, building each $H_i$, querying the oracle in parallel, and multiplying the $c \le |V(G)|$ integers (each of $O(|V(G)|)$ bits) is a polynomial-time (and $\mathbf{NC}$) Turing reduction. Thus both problems remain $\#\mathbf{P}$-complete even on connected simple planar graphs of maximum degree $\le 7$ with a unique perfect matching.
- **Consequence for KMV'08 §7 p. 23:** If $\#\mathrm{VertFPM}$ (or $\#\mathrm{StrictVertFPM}$) on planar graphs were in $\mathbf{NC}$ — or even in $\mathbf{FP}$ — then $\#\mathrm{Matchings}$ on planar bipartite graphs of maximum degree $6$ would lie in $\mathbf{FP}$ (even $\mathbf{NC}$), whence $\#\mathbf{P} = \mathbf{FP}$. This directly yields $\mathbf{P} = \mathbf{PP}$ and $\mathbf{P} = \mathbf{PH} = \mathbf{P}^{\#\mathbf{P}}$ (by Toda's theorem). $\square$

---

## 6. Side Remark: Triangle Gadget (No-New-Bridges Variant)

If one instead attaches a private triangle $(v, a_v, b_v)$ (2 new vertices, 3 new edges $va_v, vb_v, a_vb_v$) to each vertex $v \in V$ of a simple planar bipartite graph $G = (V, E)$, giving $H' = \mathrm{Tri}(G)$, the same analysis yields $|\mathrm{vert}(\mathrm{FPM}(H'))| = |\mathcal{M}(G)|$ and $|\mathrm{PM}(H')| = |\mathrm{PM}(G)|$, introducing no new bridges (so $H'$ is bridgeless whenever $G$ is bridgeless, though each $v$ remains a cut-vertex): for each $v$, $\deg_{H'}(a_v) = \deg_{H'}(b_v) = 2$ gives $y(va_v) = y(vb_v) = 1 - y(a_vb_v)$; setting $y(va_v) = 1$ yields $y(va_v) = y(vb_v) = 1$, contradicting $\sum_{e \ni v} y(e) = 1$, leaving only $y(va_v) = y(vb_v) = 0, y(a_vb_v) = 1$ ($v$ matched in $G$) or $y(va_v) = y(vb_v) = y(a_vb_v) = 1/2$ ($v$ unmatched in $G$); and because each $v$ is a cut-vertex separating $\{a_v, b_v\}$ from the rest of $H'$, any weight-$1/2$ odd cycle containing an edge of $E$ would have to lie entirely in the bipartite graph $G$, which is impossible. (The paw gadget $H = \mathrm{Paw}(G)$ is preferred for the main theorem because it guarantees $|\mathrm{PM}(H)| = 1$ unconditionally, even when $G$ has no perfect matching.)
