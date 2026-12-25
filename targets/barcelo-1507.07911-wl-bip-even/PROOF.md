# Proof: Expressibility of Bipartiteness (B) and Connected Even-Size Graphs (C2) in Walk Logic (WL)

**Target:** P. Barceló, G. Fontaine, and A. W. Lin, *"Expressive Path Queries on Graphs with Data"*, *LMCS* **11**(4:1):1–39 (Oct. 5, 2015; `CC-BY-ND 2.0` p. 39, [`lmcs.episciences.org/1602/pdf`](https://lmcs.episciences.org/1602/pdf), `doi:10.2168/LMCS-11(4:1)2015`; `arXiv:1507.07911v4`; full version of *LPAR 2013*, `[3]`), Section 5 (*Expressive power of RL*, after Proposition 5.4, VoR p. 33) and Section 6 (*Conclusions and Future Work*, VoR p. 38).

We completely settle both open problems in both graph models:
- **Theorem 1 (Undirected graphs, exact model of Section 2, *The Data Model*, VoR p. 4):** Both `(B)` (bipartiteness) and `(C2)` (connected graphs with an even number of nodes) are **expressible in WL**, refuting the conjecture in Section 5 (p. 33) and answering Section 6 (p. 38) positively.
- **Corollary 1 (Expressive power):** On connected undirected graphs with $|V| \ge 3$, WL expresses every property definable in order-invariant monadic second-order logic ($\mathrm{MSO}_1$).
- **Theorem 2 (General directed graphs, boundary with Hellings et al., *ICDT 2013*, `[8]`):** On general (not necessarily symmetric) graph databases over $\Sigma = \{a\}$, neither underlying bipartiteness `(B)` nor weak connectivity with an even number of nodes `(C2)` is expressible in WL.

---

## 1. Preliminaries and Shorthands

Throughout, $\Sigma = \{a\}$ and $G = (V, E, \kappa)$ is a graph database over $\Sigma$ (so $V$ is finite, $E \subseteq V \times \{a\} \times V$, and $\kappa : V \to \mathcal{D}$ is injective). Thus for any two position variables $t_1^{\pi_1}, t_2^{\pi_2}$, the atom $t_1^{\pi_1} \sim t_2^{\pi_2}$ holds iff the node at position $t_1$ of $\pi_1$ equals the node at position $t_2$ of $\pi_2$. A *path* (or *walk*) in $G$ is a finite nonempty sequence $\rho = v_1 a v_2 a \cdots a v_n$ ($n \ge 1$) with $(v_i, a, v_{i+1}) \in E$ for all $1 \le i < n$. In particular, for every $v \in V$, the length-$1$ (zero-edge) sequence $(v)$ is a valid path.

We use standard derived Boolean connectives ($\wedge, \to, \leftrightarrow, \forall$) and write:
- $t_1^{\pi_1} \not\sim t_2^{\pi_2} := \neg(t_1^{\pi_1} \sim t_2^{\pi_2})$.
- Every variable introduced by a quantifier is fresh, and every position variable $t^\pi$ appears strictly inside the scope of $\exists \pi$ (so we only ever invoke clause 2 of $\exists t^\pi$ and clause 2 of $\exists \pi$ in Section 3, VoR p. 5).

For an undirected graph represented as a graph database $G = (V, E, \kappa)$ with symmetric $E$ (Section 2, VoR p. 4), let $G'$ denote the simple undirected graph on vertex set $V$ obtained by deleting self-loops: $E(G') = \{\{u, v\} \subseteq V : u \neq v \text{ and } (u, a, v) \in E\}$. We write $\deg_{G'}(v)$ for the degree of $v$ in $G'$, and for any connected component $C$ of $G$, set
$$V_2(C) := \{v \in V(C) : \deg_{C'}(v) \ge 2\}, \qquad V_1(C) := \{v \in V(C) : \deg_{C'}(v) = 1\}.$$
If $C$ is connected and $|V(C)| \ge 3$, then every vertex has $\deg_{C'}(v) \ge 1$, so $V(C) = V_2(C) \sqcup V_1(C)$.

We define the following WL helper formulas (with all auxiliary path/position variables fresh):
1. **Node quantification:**
   $$\exists v\,\psi := \exists \sigma_v \exists s_v^{\sigma_v}\,\psi, \qquad \forall v\,\psi := \neg\exists v\,\neg\psi,$$
   where any occurrence of $v$ in $\psi$ stands for the position variable $s_v^{\sigma_v}$. Since every $w \in V$ admits the length-$1$ walk $(w)$, this quantifies over all nodes $w \in V$.
2. **Edges and loopless edges:**
   $$\mathrm{Edge}(t_1, t_2) := \exists \sigma \exists s_1^\sigma \exists s_2^\sigma\bigl(E_a(s_1^\sigma, s_2^\sigma) \wedge s_1^\sigma \sim t_1 \wedge s_2^\sigma \sim t_2\bigr),$$
   $$\mathrm{NeqEdge}(t_1, t_2) := t_1 \not\sim t_2 \wedge \mathrm{Edge}(t_1, t_2).$$
   Over $\Sigma = \{a\}$, $\mathrm{Edge}(t_1, t_2)$ holds iff $(v_1, a, v_2) \in E$, and $\mathrm{NeqEdge}(t_1, t_2)$ holds iff $\{v_1, v_2\} \in E(G')$.
3. **Reachability (same connected component, symmetric $E$):**
   $$\mathrm{Reach}(t_1, t_2) := \exists \sigma \exists s_1^\sigma \exists s_2^\sigma\bigl(s_1^\sigma \sim t_1 \wedge s_2^\sigma \sim t_2\bigr).$$
   If $v_1 = v_2$, the length-$1$ walk $(v_1)$ witnesses $\mathrm{Reach}$; if $v_1 \neq v_2$, taking a subwalk between occurrences of $v_1$ and $v_2$ (and reversing if needed, using symmetry of $E$) yields a walk from $v_1$ to $v_2$ in $G$ (and dropping self-loops gives a path in $G'$).
4. **Degree at least $2$ in $G'$:**
   $$\mathrm{DegGe2}(t) := \exists u_1 \exists u_2\bigl(\mathrm{NeqEdge}(t, u_1) \wedge \mathrm{NeqEdge}(t, u_2) \wedge u_1 \not\sim u_2\bigr).$$
   Because $\mathrm{NeqEdge}$ excludes self-loops and $\kappa$ is injective, $\mathrm{DegGe2}(t)$ holds iff $\deg_{G'}(v) \ge 2$.
5. **Global structural formulas:**
   $$\mathrm{Loopless} := \neg\exists \sigma \exists s_1^\sigma \exists s_2^\sigma\bigl(E_a(s_1^\sigma, s_2^\sigma) \wedge s_1^\sigma \sim s_2^\sigma\bigr),$$
   $$\mathrm{Connected} := \forall u \forall v\,\mathrm{Reach}(u, v),$$
   $$\mathrm{Exactly2} := \bigl(\exists u_1 \exists u_2\,(u_1 \not\sim u_2)\bigr) \wedge \bigl(\forall u_1 \forall u_2 \forall u_3\,(u_1 \sim u_2 \vee u_1 \sim u_3 \vee u_2 \sim u_3)\bigr),$$
   $$\mathrm{Ge3} := \exists u_1 \exists u_2 \exists u_3\,(u_1 \not\sim u_2 \wedge u_1 \not\sim u_3 \wedge u_2 \not\sim u_3).$$
   Note that $\mathrm{Loopless}$ holds iff $G = G'$ (no $(v, a, v) \in E$); $\mathrm{Connected}$ holds iff $G$ has at most one connected component; $\mathrm{Exactly2}$ holds iff $|V| = 2$; and $\mathrm{Ge3}$ holds iff $|V| \ge 3$.

---

## 2. Theorem 1: Undirected Graphs — `(B)` and `(C2)` Are Expressible in WL

### 2.1. Core 3-Bounce Encoding Lemma

Define the two WL formulas $\mathrm{Mark}_2(\pi, x)$ (with free variables $\pi, x$, where $x$ is a position variable of some sort in scope) and $\mathrm{Mark}_1(\pi, x)$:
$$\begin{aligned}
\mathrm{Mark}_2(\pi, x) := \exists t_0^\pi \cdots \exists t_8^\pi\Bigl(&\bigwedge_{i=0}^{7} E_a(t_i^\pi, t_{i+1}^\pi) \\
&\wedge t_1^\pi \sim t_3^\pi \wedge t_3^\pi \sim t_5^\pi \wedge t_5^\pi \sim t_7^\pi \wedge t_1^\pi \sim x \\
&\wedge t_2^\pi \sim t_4^\pi \wedge t_4^\pi \sim t_6^\pi \wedge t_1^\pi \not\sim t_2^\pi \\
&\wedge t_0^\pi \not\sim t_1^\pi \wedge t_0^\pi \not\sim t_2^\pi \\
&\wedge t_8^\pi \not\sim t_7^\pi \wedge t_8^\pi \not\sim t_2^\pi\Bigr),
\end{aligned}$$
$$\begin{aligned}
\mathrm{Mark}_1(\pi, x) := \exists t_0^\pi \cdots \exists t_6^\pi\Bigl(&\bigwedge_{i=0}^{5} E_a(t_i^\pi, t_{i+1}^\pi) \\
&\wedge t_0^\pi \sim t_2^\pi \wedge t_2^\pi \sim t_4^\pi \wedge t_4^\pi \sim t_6^\pi \\
&\wedge t_1^\pi \sim t_3^\pi \wedge t_3^\pi \sim t_5^\pi \wedge t_1^\pi \sim x \wedge t_0^\pi \not\sim t_1^\pi\Bigr).
\end{aligned}$$

(In both formulas, the chain $\bigwedge_i E_a(t_i^\pi, t_{i+1}^\pi)$ forces the positions $t_0^\pi, t_1^\pi, \dots$ to be consecutive positions $p, p+1, \dots$ along $\pi$.)

**Lemma 1 (3-Bounce Subset Encoding).** *Let $C = (V(C), E(C), \kappa)$ be a connected undirected graph database (possibly with self-loops) with $|V(C)| \ge 3$, and let $C'$ be obtained by removing self-loops. Then:*
1. *For every subset $S_2 \subseteq V_2(C)$, there exists a walk $\pi_2$ in $C$ (in fact in $C'$) such that for all $v \in V(C)$,*
   $$(C, [\pi \mapsto \pi_2, x \mapsto v]) \models \mathrm{Mark}_2(\pi, x) \iff v \in S_2.$$
2. *For every subset $S_1 \subseteq V_1(C)$, there exists a walk $\pi_1$ in $C$ (in fact in $C'$) such that for all $v \in V(C)$,*
   $$(C, [\pi \mapsto \pi_1, x \mapsto v]) \models \mathrm{Mark}_1(\pi, x) \iff v \in S_1.$$

*Proof.* Write $\rho_1 \circ \rho_2$ for concatenation of walks where the last vertex of $\rho_1$ equals the first vertex of $\rho_2$ (identifying that shared vertex). Note that for any walk $\rho$ in $C'$, consecutive positions hold distinct vertices, and we classify each edge of $\rho$ by its unordered pair $\{p, q\} \in E(C')$.

**(1) Encoding $S_2 \subseteq V_2(C)$.** If $S_2 = \emptyset$, let $\pi_2$ be a length-$1$ walk $(v_0)$ for any $v_0 \in V(C)$. It has only $1 < 9$ position, so $\mathrm{Mark}_2(\pi_2, v)$ fails for all $v \in V(C)$.

Now suppose $S_2 = \{v_1, \dots, v_s\}$ with $s \ge 1$ distinct vertices in $V_2(C)$. For each $j \in \{1, \dots, s\}$, since $\deg_{C'}(v_j) \ge 2$, choose two distinct neighbors $a_j, b_j$ of $v_j$ in $C'$ (so $a_j, b_j, v_j$ are pairwise distinct and $\{v_j, a_j\}, \{v_j, b_j\} \in E(C')$). Define the $11$-position, $10$-edge closed walk in $C'$:
$$G(v_j) := (v_j, a_j, v_j, b_j, v_j, b_j, v_j, b_j, v_j, a_j, v_j).$$
For each $j \in \{1, \dots, s-1\}$, since $C'$ is connected and $v_j \neq v_{j+1}$, choose a simple path $P_j$ in $C'$ from $v_j$ to $v_{j+1}$; then $|E(P_j)| \ge 1$, and because $P_j$ is simple, no two consecutive edges of $P_j$ are equal as unordered pairs (otherwise position $k$ and position $k+2$ of $P_j$ would carry the same vertex). Set
$$\pi_2 := G(v_1) \circ P_1 \circ G(v_2) \circ P_2 \circ \cdots \circ P_{s-1} \circ G(v_s).$$
Each gadget $G(v_j)$ starts at some position $p_j$ in $\pi_2$ and consists of:
- $2$ left flank edges $[p_j, p_j+2]$, both equal to $\{v_j, a_j\}$;
- $6$ core edges $[p_j+2, p_j+8]$, all equal to $\{v_j, b_j\}$;
- $2$ right flank edges $[p_j+8, p_j+10]$, both equal to $\{v_j, a_j\}$.

*Soundness ($\Leftarrow$).* For each $j \in \{1, \dots, s\}$, choosing $t_k := p_j + 1 + k$ ($0 \le k \le 8$) visits the $9$ consecutive nodes $(a_j, v_j, b_j, v_j, b_j, v_j, b_j, v_j, a_j)$. All conditions of $\mathrm{Mark}_2$ hold: $t_1, t_3, t_5, t_7$ carry $v_j$; $t_2, t_4, t_6$ carry $b_j \neq v_j$; and $t_0, t_8$ carry $a_j \notin \{v_j, b_j\}$. Hence $\mathrm{Mark}_2(\pi_2, v_j)$ holds.

*Completeness ($\Rightarrow$).* Suppose positions $t_0, \dots, t_8$ in $\pi_2$ witness $\mathrm{Mark}_2(\pi_2, v)$. Then $t_k = t_0 + k$, and the $6$-edge subwalk $[t_1, t_7]$ alternates between $v$ and some $w \neq v$, so it is a contiguous run of $6$ identical unordered edges $e = \{v, w\}$. We bound the length of any maximal contiguous run $R$ of a single unordered edge in $\pi_2$:
- Since $a_j \neq b_j$, we have $\{v_j, a_j\} \neq \{v_j, b_j\}$. Thus every core $[p_j+2, p_j+8]$ is bounded immediately on both left and right by a different unordered edge (its two flank edges $\{v_j, a_j\}$), so a run containing any core edge must be contained in — and hence equal to — that single $6$-edge core $[p_j+2, p_j+8]$.
- Any run $R$ containing no core edge can only use right-flank edges of some $G(v_j)$ (at most $2$), connector edges of $P_j$, and left-flank edges of $G(v_{j+1})$ (at most $2$). Because no two consecutive edges of $P_j$ are equal, $R$ contains at most $1$ edge of $P_j$ (and if $|E(P_j)| \ge 2$, it cannot simultaneously touch both flanks across $P_j$). Therefore $|R| \le 2 + 1 + 2 = 5$ (attained only when $|E(P_j)| = 1$, $a_j = v_{j+1}$, and $a_{j+1} = v_j$).

Since $|[t_1, t_7]| = 6 > 5$, the subwalk $[t_1, t_7]$ must equal the exact core $[p_j+2, p_j+8]$ of some gadget $G(v_j)$. In particular $t_1 = p_j + 2$, so $v = \pi_2(t_1) = \pi_2(p_j+2) = v_j \in S_2$.

**(2) Encoding $S_1 \subseteq V_1(C)$.** If $S_1 = \emptyset$, let $\pi_1$ be a length-$1$ walk $(v_0)$; it has $1 < 7$ positions, so $\mathrm{Mark}_1(\pi_1, v)$ fails for all $v \in V(C)$.

Now suppose $S_1 = \{v_1, \dots, v_t\}$ with $t \ge 1$ distinct vertices in $V_1(C)$. For each $j \in \{1, \dots, t\}$, let $u_j$ be the unique neighbor of $v_j$ in $C'$. Since $C'$ is connected and $|V(C')| \ge 3$, we cannot have $\deg_{C'}(u_j) = 1$ (otherwise $\{u_j, v_j\}$ would form a connected component of size $2$). Thus $\deg_{C'}(u_j) \ge 2$, so we may pick a neighbor $w_j$ of $u_j$ in $C'$ with $w_j \neq v_j$ (and $w_j \neq u_j$). Define the $11$-position, $10$-edge closed walk in $C'$:
$$H(v_j) := (u_j, w_j, u_j, v_j, u_j, v_j, u_j, v_j, u_j, w_j, u_j).$$
For each $j \in \{1, \dots, t-1\}$, since $C'$ is connected, choose a simple path $P_j$ in $C'$ from $u_j$ to $u_{j+1}$ (of length $0$ if $u_j = u_{j+1}$, and length $\ge 1$ otherwise). Note that no two consecutive edges of $P_j$ are equal as unordered pairs. Set
$$\pi_1 := H(v_1) \circ P_1 \circ H(v_2) \circ P_2 \circ \cdots \circ P_{t-1} \circ H(v_t).$$
Each gadget $H(v_j)$ starts at some position $q_j$ in $\pi_1$ and consists of $2$ left flank edges $[q_j, q_j+2]$ equal to $\{u_j, w_j\}$, $6$ core edges $[q_j+2, q_j+8]$ equal to $\{u_j, v_j\}$, and $2$ right flank edges $[q_j+8, q_j+10]$ equal to $\{u_j, w_j\}$.

*Soundness ($\Leftarrow$).* For each $j \in \{1, \dots, t\}$, choosing $t_k := q_j + 2 + k$ ($0 \le k \le 6$) visits $(u_j, v_j, u_j, v_j, u_j, v_j, u_j)$. Since $u_j \neq v_j$, all conditions of $\mathrm{Mark}_1$ hold with $v = \pi_1(t_1) = v_j$.

*Completeness ($\Rightarrow$).* Suppose positions $t_0, \dots, t_6$ in $\pi_1$ witness $\mathrm{Mark}_1(\pi_1, v)$. Then $t_k = t_0 + k$, and $[t_0, t_6]$ is a contiguous run of $6$ identical unordered edges $\{u, v\}$ with $u \neq v$. Again, because $w_j \neq v_j$, we have $\{u_j, w_j\} \neq \{u_j, v_j\}$ (even if $w_j = v_k$ for some other $k \neq j$, since $H(v_k)$'s core is still shielded by its own flank edges $\{u_k, w_k\} \neq \{u_k, v_k\}$). Thus every core $[q_j+2, q_j+8]$ is isolated on both sides by a different edge, and any maximal run containing no core edge uses at most:
- $2 + 0 + 2 = 4$ edges if $|E(P_j)| = 0$ (when $u_j = u_{j+1}$ and $w_j = w_{j+1}$);
- $2 + 1 + 2 = 5$ edges if $|E(P_j)| = 1$ (when $w_j = u_{j+1}$ and $w_{j+1} = u_j$);
- $\max(2 + 1, 1 + 2, 1) = 3$ edges if $|E(P_j)| \ge 2$ (since $P_j$ has no consecutive equal edges).

Since $|[t_0, t_6]| = 6 > 5$, the subwalk $[t_0, t_6]$ must equal the exact core $[q_j+2, q_j+8]$ of some gadget $H(v_j)$. In particular $t_1 = q_j + 3$, so $v = \pi_1(t_1) = \pi_1(q_j+3) = v_j \in S_1$. $\square$

*(Remark: Even for an arbitrary walk $\pi_2$ in $G$, the left-cap conditions $t_0 \not\sim t_1, t_2 \not\sim t_1, t_0 \not\sim t_2$ force $\deg_{G'}(v) \ge 2$ whenever $\mathrm{Mark}_2(\pi_2, v)$ holds, because $t_0$ and $t_2$ supply two distinct non-loop neighbors of $t_1$.)*

---

### 2.2. Theorem 1(a): Bipartiteness `(B)` Is Expressible in WL

Define the Boolean WL sentence:
$$\phi_B := \mathrm{Loopless} \wedge \forall r\,\exists \pi_2\,\forall x \forall y\,\Bigl(\bigl(\mathrm{Reach}(r, x) \wedge \mathrm{DegGe2}(x) \wedge \mathrm{DegGe2}(y) \wedge \mathrm{NeqEdge}(x, y)\bigr) \to \bigl(\mathrm{Mark}_2(\pi_2, x) \leftrightarrow \neg\mathrm{Mark}_2(\pi_2, y)\bigr)\Bigr).$$

**Proof of correctness.** Let $G = (V, E, \kappa)$ be any undirected graph database (possibly disconnected, possibly with self-loops; including $|V| = 0, 1, 2$).

*($\Rightarrow$) Suppose $G$ is bipartite.* By Section 5, VoR p. 34, $V = S_1 \sqcup S_2$ such that every edge $(u, a, v) \in E$ joins a vertex of $S_1$ and a vertex of $S_2$. In particular, $G$ has no self-loops, so $\mathrm{Loopless}$ holds and $G = G'$. Fix any $r \in V$ (if $V = \emptyset$, $\forall r$ holds vacuously) and let $C$ be the connected component of $r$.
- If $|V(C)| \le 2$, then $V_2(C) = \emptyset$, so $\mathrm{DegGe2}(x)$ fails for all $x \in V(C)$, and choosing $\pi_2 = (r)$ satisfies the inner implication vacuously.
- If $|V(C)| \ge 3$, apply Lemma 1(1) to $S_2 \cap V_2(C) \subseteq V_2(C)$ to obtain a walk $\pi_2$ in $C$ with $\mathrm{Mark}_2(\pi_2, z) \iff z \in S_2 \cap V_2(C)$ for all $z \in V(C)$. For any $x, y \in V$ satisfying $\mathrm{Reach}(r, x) \wedge \mathrm{DegGe2}(x) \wedge \mathrm{DegGe2}(y) \wedge \mathrm{NeqEdge}(x, y)$, we have $x, y \in V_2(C)$ and $(x, a, y) \in E$. Because $(S_1, S_2)$ is a bipartition, exactly one of $x, y$ belongs to $S_2$, hence $\mathrm{Mark}_2(\pi_2, x) \leftrightarrow \neg\mathrm{Mark}_2(\pi_2, y)$ holds.

*($\Leftarrow$) Suppose $G \models \phi_B$.* Since $\mathrm{Loopless}$ holds, $G = G'$. It suffices to show every connected component $C$ of $G$ is bipartite (the union of bipartitions across components then bipartitions $G$).
- If $|V(C)| \le 2$, then since $C$ is loopless it is isomorphic to $K_1$ or $K_2$, both bipartite.
- If $|V(C)| \ge 3$, fix any $r \in V(C)$ and let $\pi_2$ be the walk guaranteed by $\phi_B$. Define a $2$-coloring $c : V_2(C) \to \{0, 1\}$ by $c(x) = 1 \iff \mathrm{Mark}_2(\pi_2, x)$. By $\phi_B$, every edge of $C[V_2(C)]$ has endpoints of distinct colors. For each leaf $v \in V_1(C)$, let $u_v$ be its unique neighbor in $C$; since $C$ is connected and $|V(C)| \ge 3$, we have $u_v \in V_2(C)$, so we set $c(v) := 1 - c(u_v)$. Every edge $\{x, y\} \in E(C)$ either lies in $C[V_2(C)]$ (so $c(x) \neq c(y)$) or connects a leaf $v \in V_1(C)$ to its unique neighbor $u_v \in V_2(C)$ (so $c(v) = 1 - c(u_v) \neq c(u_v)$). Thus $(c^{-1}(0), c^{-1}(1))$ is a bipartition of $C$. $\square$

---

### 2.3. Theorem 1(b): Connected Even-Size Graphs `(C2)` Are Expressible in WL

For a path variable $\pi$ and position variables $t^\pi, t_1^\pi, t_2^\pi$ of sort $\pi$ (with auxiliary variables fresh), define:
$$\begin{aligned}
\mathrm{CoversAll}(\pi) &:= \forall u\,\exists t^\pi\,(t^\pi \sim u), \\
\mathrm{First}(\pi, t^\pi) &:= \neg\exists s^\pi\,(s^\pi < t^\pi \wedge s^\pi \sim t^\pi), \\
\mathrm{MinFirst}(\pi, t^\pi) &:= \neg\exists s^\pi\,(s^\pi < t^\pi), \\
\mathrm{MaxFirst}(\pi, t^\pi) &:= \mathrm{First}(\pi, t^\pi) \wedge \neg\exists s^\pi\,(\mathrm{First}(\pi, s^\pi) \wedge t^\pi < s^\pi), \\
\mathrm{NextFirst}(\pi, t_1^\pi, t_2^\pi) &:= \mathrm{First}(\pi, t_1^\pi) \wedge \mathrm{First}(\pi, t_2^\pi) \wedge t_1^\pi < t_2^\pi \\
&\qquad \wedge \neg\exists s^\pi\,(\mathrm{First}(\pi, s^\pi) \wedge t_1^\pi < s^\pi \wedge s^\pi < t_2^\pi), \\
\mathrm{InS}(\pi_2, \pi_1, t^\pi) &:= \bigl(\mathrm{DegGe2}(t^\pi) \wedge \mathrm{Mark}_2(\pi_2, t^\pi)\bigr) \vee \bigl(\neg\mathrm{DegGe2}(t^\pi) \wedge \mathrm{Mark}_1(\pi_1, t^\pi)\bigr).
\end{aligned}$$
Set
$$\begin{aligned}
\mathrm{ParityEven} := \exists \pi \exists \pi_2 \exists \pi_1\Bigl(&\mathrm{CoversAll}(\pi) \\
&\wedge \forall t^\pi\bigl(\mathrm{MinFirst}(\pi, t^\pi) \to \mathrm{InS}(\pi_2, \pi_1, t^\pi)\bigr) \\
&\wedge \forall t^\pi\bigl(\mathrm{MaxFirst}(\pi, t^\pi) \to \neg\mathrm{InS}(\pi_2, \pi_1, t^\pi)\bigr) \\
&\wedge \forall t_1^\pi \forall t_2^\pi\bigl(\mathrm{NextFirst}(\pi, t_1^\pi, t_2^\pi) \to (\mathrm{InS}(\pi_2, \pi_1, t_1^\pi) \leftrightarrow \neg\mathrm{InS}(\pi_2, \pi_1, t_2^\pi))\bigr)\Bigr),
\end{aligned}$$
and define the Boolean WL sentence:
$$\phi_{C2} := (\mathrm{Connected} \wedge \mathrm{Exactly2}) \vee (\mathrm{Connected} \wedge \mathrm{Ge3} \wedge \mathrm{ParityEven}).$$

**Proof of correctness.** Let $G = (V, E, \kappa)$ be any nonempty undirected graph database (possibly with self-loops).
- If $|V| = 1$, both $\mathrm{Exactly2}$ and $\mathrm{Ge3}$ fail, so $G \not\models \phi_{C2}$ (matching that $1$ is odd).
- If $|V| = 2$, $\mathrm{Ge3}$ fails and $\mathrm{Connected} \wedge \mathrm{Exactly2}$ holds iff $G$ is connected (matching that $2$ is even; self-loops do not affect connectivity or $|V|$).
- If $|V| \ge 3$ and $G$ is disconnected, $\mathrm{Connected}$ fails, so $G \not\models \phi_{C2}$.
- If $|V| \ge 3$ and $G$ is connected:
  - *($\Rightarrow$) Suppose $|V| = 2m$ is even ($m \ge 2$).* Enumerate $V = \{w_1, \dots, w_{2m}\}$. Since $G$ is connected, for each $i \in \{1, \dots, 2m-1\}$ there is a walk from $w_i$ to $w_{i+1}$ in $G'$; concatenating these yields a walk $\pi$ in $G$ visiting every node of $V$, so $\mathrm{CoversAll}(\pi)$ holds. Because $\pi$ is finite and nonempty and $\kappa$ is injective, the set $\{p : \mathrm{First}(\pi, p)\}$ has exactly $n = 2m$ positions $p_1 < p_2 < \cdots < p_{2m}$ (one per vertex, with $p_1 = 1$). Let $u_k := \pi(p_k)$ and set
    $$S := \{u_k : k \in \{1, \dots, 2m\} \text{ is odd}\}, \qquad S_2 := S \cap V_2(G), \qquad S_1 := S \cap V_1(G).$$
    Since $G$ is connected and $|V| \ge 3$, $V(G) = V_2(G) \sqcup V_1(G)$. By Lemma 1(1)–(2), there exist walks $\pi_2, \pi_1$ in $G$ such that $\mathrm{Mark}_2(\pi_2, z) \iff z \in S_2$ and $\mathrm{Mark}_1(\pi_1, z) \iff z \in S_1$ for all $z \in V$. Hence for every position $t$ of $\pi$, $\mathrm{InS}(\pi_2, \pi_1, t) \iff \pi(t) \in S$. Thus $\mathrm{InS}(\pi_2, \pi_1, p_k)$ holds iff $k$ is odd. Since $1$ is odd, $2m$ is even, and consecutive positions $p_k, p_{k+1}$ have opposite parity, all clauses of $\mathrm{ParityEven}$ hold.
  - *($\Leftarrow$) Suppose $G \models \mathrm{ParityEven}$ via walks $\pi, \pi_2, \pi_1$.* By $\mathrm{CoversAll}(\pi)$ and injectivity of $\kappa$, every vertex $v \in V$ has a unique first-occurrence position in $\pi$; listing them in increasing order gives $p_1 < p_2 < \cdots < p_n$ with $n = |V| \ge 3$ and $p_1 = 1$. Let $b_k \in \{0, 1\}$ be the truth value of $\mathrm{InS}(\pi_2, \pi_1, p_k)$. Then $\mathrm{MinFirst}(\pi, p_1)$ gives $b_1 = 1$; $\mathrm{NextFirst}(\pi, p_k, p_{k+1})$ gives $b_{k+1} = 1 - b_k$ for all $1 \le k < n$; and $\mathrm{MaxFirst}(\pi, p_n)$ gives $b_n = 0$. By induction on $k$, $b_k = 1$ for odd $k$ and $b_k = 0$ for even $k$. Since $b_n = 0$, $n = |V|$ must be even. $\square$

*(Empty-graph convention: On $V = \emptyset$, there are no paths, so $\mathrm{Empty} := \neg\exists \sigma \exists s^\sigma\,(s^\sigma \sim s^\sigma)$ holds iff $V = \emptyset$. If the empty graph database is counted as connected with $0$ (even) nodes, replace $\phi_{C2}$ by $\mathrm{Empty} \vee \phi_{C2}$; if only nonempty graphs are allowed, $\phi_{C2}$ suffices as written. Notice also that in Section 5, VoR p. 34, the authors' RL formula for connected odd-size graphs checks for a Hamiltonian path of even edge count, which actually fails on non-Hamiltonian connected odd-size graphs such as the star $K_{1,4}$ with $5$ vertices.)*

---

### 2.4. Corollary 1: Order-Invariant $\mathrm{MSO}_1$ on Connected Undirected Graphs with $|V| \ge 3$

**Corollary 1.** *Over connected undirected graph databases $G = (V, E, \kappa)$ with $|V| \ge 3$, every sentence of order-invariant $\mathrm{MSO}_1$ (a sentence of first-order logic over $\{E, =\}$ extended with a linear order $\prec$ on $V$ and monadic second-order quantifiers $\exists X \subseteq V$ whose truth value is independent of the choice of linear order $\prec$) is expressible in WL.*

*Proof.* Bind a single outer covering walk $\exists \pi\,\bigl(\mathrm{CoversAll}(\pi) \wedge \cdots\bigr)$. Restrict all first-order node variables to positions $t^\pi$ satisfying $\mathrm{First}(\pi, t^\pi)$; this bijects with $V$ and interprets $\prec$ as $t_1^\pi < t_2^\pi$ and $E$ as $\mathrm{Edge}(t_1^\pi, t_2^\pi)$. Translate each set quantifier $\exists X\,\psi$ as $\exists \pi_{2,X} \exists \pi_{1,X}\,[\psi]^*$ and each membership atom $x \in X$ as $\mathrm{InS}(\pi_{2,X}, \pi_{1,X}, t_x^\pi)$. By Lemma 1(1)–(2), as $(\pi_{2,X}, \pi_{1,X})$ ranges over pairs of walks in $G$, the set $\{v \in V : \mathrm{InS}(\pi_{2,X}, \pi_{1,X}, v)\}$ ranges over *all* subsets $X \subseteq V$ (and conversely every pair of walks defines some subset of $V$). Because $G$ is connected and nonempty, at least one covering walk $\pi$ exists, and by order-invariance all covering walks yield the same truth value for the translated sentence. $\square$

---

## 3. Theorem 2: General Directed Graphs — Neither `(B)` Nor `(C2)` Is Expressible in WL

For each integer $m \ge 2$, define the directed graph database $H_m = (V_m, E_m, \kappa_m)$ over $\Sigma = \{a\}$ with $3m$ distinct nodes (with injective $\kappa_m$)
$$V_m := \{s_i, m_i, t_i : i \in \mathbb{Z}_m\}$$
and directed edges (indices modulo $m$):
$$E_m := \{(s_i, a, m_i),\; (m_i, a, t_i),\; (s_{i+1}, a, t_i) : i \in \mathbb{Z}_m\}.$$

Observe the basic properties of $H_m$ ($m \ge 2$):
1. $|V_m| = 3m$. Thus $|V_{2r}| = 6r$ is **even**, while $|V_{2r+1}| = 6r+3$ is **odd**.
2. The underlying undirected graph of $H_m$ is the simple cycle $C_{3m}$:
   $$s_0 - m_0 - t_0 - s_1 - m_1 - t_1 - \cdots - s_{m-1} - m_{m-1} - t_{m-1} - s_0.$$
   Hence $H_{2r}$ is **weakly connected** and **bipartite** (underlying graph $C_{6r}$), whereas $H_{2r+1}$ is **weakly connected** and **not bipartite** (underlying graph $C_{6r+3}$).
3. Every node has type $\mathrm{typ}(v) \in \{S, M, T\}$ with:
   - $\mathrm{indeg}(s_i) = 0, \mathrm{outdeg}(s_i) = 2$ (edges to $m_i, t_{i-1}$);
   - $\mathrm{indeg}(m_i) = 1$ (from $s_i$), $\mathrm{outdeg}(m_i) = 1$ (to $t_i$);
   - $\mathrm{indeg}(t_i) = 2$ (from $m_i, s_{i+1}$), $\mathrm{outdeg}(t_i) = 0$.
   Therefore, **every directed walk in $H_m$ has at most $3$ positions** (length $\ell \in \{0, 1, 2\}$ edges): the walks are $(v)$ ($\ell=0$), $(u, v)$ with $(u, a, v) \in E_m$ ($\ell=1$), and $(s_i, m_i, t_i)$ ($\ell=2$).

### 3.1. Exact WL-to-`FO(E)` Translation on $\{H_m : m \ge 2\}$

Let $\mathrm{FO}(E)$ be first-order logic over directed graphs with binary edge predicate $E(x, y)$ and equality $x = y$. For $\ell \in \{0, 1, 2\}$, define
$$\mathrm{valid}_\ell(x_1, \dots, x_{\ell+1}) := \bigwedge_{j=1}^{\ell} E(x_j, x_{j+1})$$
(empty conjunction $\top$ for $\ell = 0$).

Given a WL formula $\phi$, a partial map $\tau$ assigning each path variable in its domain a shape $\tau(\pi) \in \{0, 1, 2\}$ (representing $\pi$ by fresh FO node variables $\bar x_\pi = (x_{\pi,1}, \dots, x_{\pi,\tau(\pi)+1})$), and a partial map $\sigma$ assigning each position variable $t^\pi$ in its domain a position index $\sigma(t^\pi) \in \{1, \dots, \tau(\pi)+1\}$ (with $\pi \in \operatorname{dom}(\tau)$), define $T(\phi; \tau, \sigma) \in \mathrm{FO}(E)$ recursively:
- $T(E_a(t_1^\pi, t_2^\pi); \tau, \sigma) := \top$ if $\sigma(t_2^\pi) = \sigma(t_1^\pi) + 1$, else $\bot$.
- $T(t_1^\pi < t_2^\pi; \tau, \sigma) := \top$ if $\sigma(t_1^\pi) < \sigma(t_2^\pi)$, else $\bot$.
- $T(t_1^{\pi_1} \sim t_2^{\pi_2}; \tau, \sigma) := (x_{\pi_1, \sigma(t_1^{\pi_1})} = x_{\pi_2, \sigma(t_2^{\pi_2})})$.
- $T(\neg \psi; \tau, \sigma) := \neg T(\psi; \tau, \sigma)$, and $T(\psi_1 \vee \psi_2; \tau, \sigma) := T(\psi_1; \tau, \sigma) \vee T(\psi_2; \tau, \sigma)$.
- $T(\exists \pi\,\psi; \tau, \sigma) := T(\psi; \tau, \sigma)$ if $\pi$ is not free in $\psi$; otherwise
  $$\bigvee_{\ell \in \{0, 1, 2\}} \exists x_{\pi,1} \cdots \exists x_{\pi,\ell+1}\,\bigl(\mathrm{valid}_\ell(x_{\pi,1}, \dots, x_{\pi,\ell+1}) \wedge T(\psi; \tau[\pi \mapsto \ell], \sigma)\bigr).$$
- $T(\exists t^\pi\,\psi; \tau, \sigma)$:
  - if $t^\pi$ is not free in $\psi$: $T(\psi; \tau, \sigma)$;
  - if $t^\pi$ is free in $\psi$ and $\pi \in \operatorname{dom}(\tau)$: $\bigvee_{p=1}^{\tau(\pi)+1} T(\psi; \tau, \sigma[t^\pi \mapsto p])$;
  - if $t^\pi$ is free in $\psi$ and $\pi \notin \operatorname{dom}(\tau)$ (clause 3 of Section 3, VoR p. 5):
    $$\bigvee_{\ell \in \{0, 1, 2\}} \exists x_{\pi,1} \cdots \exists x_{\pi,\ell+1}\,\Bigl(\mathrm{valid}_\ell(x_{\pi,1}, \dots, x_{\pi,\ell+1}) \wedge \bigvee_{p=1}^{\ell+1} T(\psi; \tau[\pi \mapsto \ell], \sigma[t^\pi \mapsto p])\Bigr).$$

**Lemma 2.** *For every WL formula $\phi$, every $m \ge 2$, and every WL assignment $\alpha$ over $H_m$ whose path lengths are $\tau(\pi) + 1$ and position values are $\sigma(t^\pi)$, writing $\hat\alpha(x_{\pi,j})$ for the $j$-th node of $\alpha(\pi)$, we have $(H_m, \alpha) \models \phi \iff (H_m, \hat\alpha) \models T(\phi; \tau, \sigma)$. In particular, for every Boolean WL sentence $\phi$, $\Phi := T(\phi; \emptyset, \emptyset)$ is an $\mathrm{FO}(E)$ sentence equivalent to $\phi$ on all $H_m$ ($m \ge 2$).*

*Proof.* Immediate structural induction on $\phi$, using injectivity of $\kappa_m$, $\Sigma = \{a\}$, and the fact that every directed walk in $H_m$ has length $\ell \in \{0, 1, 2\}$ (so $\mathrm{valid}_\ell$ characterizes all valid walks of length $\ell$). (To avoid variable capture if a path variable $\pi$ is re-quantified inside its own scope, alpha-rename bound path variables first.) $\square$

### 3.2. Self-Contained $q$-Round Ehrenfeucht–Fraïssé Game

**Lemma 3.** *For every integer $q \ge 0$, setting $r := q \cdot 4^q + 1$, Duplicator wins the $q$-round Ehrenfeucht–Fraïssé game between $H_{2r}$ and $H_{2r+1}$ over $\mathrm{FO}(E)$. Hence no $\mathrm{FO}(E)$ sentence of quantifier rank $\le q$ distinguishes $H_{2r}$ from $H_{2r+1}$.*

*Proof.* Let $d(\cdot, \cdot)$ denote shortest-path distance in the underlying cycle $C_{3m}$, and for $R \ge 0$ let $B_R(u) := \{w \in V_m : d(u, w) \le R\}$. Whenever $2R + 1 < 3m$, the induced subgraph on $B_R(u)$ is a simple path of $2R+1$ vertices in $C_{3m}$ with no wraparound edge between its endpoints. For any $u \in V_{2r}$ and $v \in V_{2r+1}$ with $\mathrm{typ}(u) = \mathrm{typ}(v)$, there is a unique directed-graph isomorphism $\iota_{u,v}^R : B_R(u) \to B_R(v)$ that maps $u \mapsto v$ and preserves the cyclic orientation $s_i \to m_i \to t_i \leftarrow s_{i+1}$ (so it preserves types, distances, and directed edges, and satisfies $(\iota_{u,v}^R)^{-1} = \iota_{v,u}^R$).

For $0 \le i \le q$, set $R_i := 4^{q-i}$. Note that $R_q = 1$, $R_i = 4 R_{i+1}$, and $2 R_0 + 1 = 2 \cdot 4^q + 1 < 6q \cdot 4^q + 6 = 6r$ (so $2R_i + 1 < 6r < 6r+3$ for all $i$). Duplicator maintains the symmetric invariant $(I_i)$ on the chosen tuples $(a_1, \dots, a_i) \in V_{2r}^i$ and $(b_1, \dots, b_i) \in V_{2r+1}^i$:
1. For all $1 \le j \le i$, $\mathrm{typ}(a_j) = \mathrm{typ}(b_j)$.
2. For all $1 \le j, k \le i$, if $d(a_j, a_k) \le R_i$, then $d(b_j, b_k) = d(a_j, a_k)$ and $b_k = \iota_{a_j, b_j}^{R_i}(a_k)$.
3. For all $1 \le j, k \le i$, if $d(a_j, a_k) > R_i$, then $d(b_j, b_k) > R_i$.

*(Symmetry check:* if $d(b_j, b_k) \le R_i$, the contrapositive of (3) gives $d(a_j, a_k) \le R_i$, and then (2) yields $d(a_j, a_k) = d(b_j, b_k)$ and $a_k = (\iota_{a_j, b_j}^{R_i})^{-1}(b_k) = \iota_{b_j, a_j}^{R_i}(b_k)$.)

*Base case $i = 0$:* Vacuous.

*Inductive step ($i \to i+1$, $0 \le i < q$):* By symmetry of $(I_i)$, assume without loss of generality that Spoiler picks $a_{i+1} \in V_{2r}$ (the case Spoiler picks $b_{i+1} \in V_{2r+1}$ is identical, using $2r = 2q \cdot 4^q + 2 > q \cdot 4^q$ in Case 2 below). Notice that for existing pairs $1 \le j, k \le i$, $(I_i)$ immediately implies $(I_{i+1})$ since $R_{i+1} < R_i$: if $d(a_j, a_k) \le R_{i+1}$, then $d(a_j, a_k) \le R_i$ and $\iota_{a_j, b_j}^{R_{i+1}}$ is the restriction of $\iota_{a_j, b_j}^{R_i}$; if $d(a_j, a_k) > R_{i+1}$, then either $d(a_j, a_k) > R_i$ (so $d(b_j, b_k) > R_i > R_{i+1}$) or $R_{i+1} < d(a_j, a_k) \le R_i$ (so $d(b_j, b_k) = d(a_j, a_k) > R_{i+1}$).

- **Case 1:** There exists $j \in \{1, \dots, i\}$ with $d(a_{i+1}, a_j) \le R_{i+1}$. Set $b_{i+1} := \iota_{a_j, b_j}^{R_i}(a_{i+1})$. Then $\mathrm{typ}(b_{i+1}) = \mathrm{typ}(a_{i+1})$ and $d(b_j, b_{i+1}) = d(a_j, a_{i+1}) \le R_{i+1}$. Let $k \in \{1, \dots, i\}$:
  - If $d(a_{i+1}, a_k) \le R_{i+1}$, then by the triangle inequality, for every $w \in B_{R_{i+1}}(a_{i+1})$, $d(a_j, w) \le d(a_j, a_{i+1}) + d(a_{i+1}, w) \le 2 R_{i+1} < R_i$, so $B_{R_{i+1}}(a_{i+1}) \subseteq B_{R_i}(a_j)$ and in particular $a_k \in B_{R_i}(a_j)$. By $(I_i)$, $b_k = \iota_{a_j, b_j}^{R_i}(a_k)$. Since the restriction of $\iota_{a_j, b_j}^{R_i}$ to $B_{R_{i+1}}(a_{i+1})$ is an orientation-preserving directed-graph isomorphism onto $B_{R_{i+1}}(b_{i+1})$ mapping $a_{i+1} \mapsto b_{i+1}$, uniqueness implies it equals $\iota_{a_{i+1}, b_{i+1}}^{R_{i+1}}$; thus $d(b_{i+1}, b_k) = d(a_{i+1}, a_k)$ and $b_k = \iota_{a_{i+1}, b_{i+1}}^{R_{i+1}}(a_k)$.
  - If $d(a_{i+1}, a_k) > R_{i+1}$ and $d(a_j, a_k) \le R_i$: then $b_k = \iota_{a_j, b_j}^{R_i}(a_k)$. If for contradiction $d(b_{i+1}, b_k) \le R_{i+1}$, then every vertex on a shortest path in $C_{6r+3}$ from $b_{i+1}$ to $b_k$ has distance $\le d(b_j, b_{i+1}) + R_{i+1} \le 2R_{i+1} < R_i$ from $b_j$, so lies in $B_{R_i}(b_j)$; pulling this path back via $\iota_{b_j, a_j}^{R_i}$ yields a path in $C_{6r}$ of length $\le R_{i+1}$ from $a_{i+1}$ to $a_k$, a contradiction. Thus $d(b_{i+1}, b_k) > R_{i+1}$.
  - If $d(a_{i+1}, a_k) > R_{i+1}$ and $d(a_j, a_k) > R_i = 4R_{i+1}$: by $(I_i)$, $d(b_j, b_k) > 4R_{i+1}$, so $d(b_{i+1}, b_k) \ge d(b_j, b_k) - d(b_j, b_{i+1}) > 4R_{i+1} - R_{i+1} = 3R_{i+1} > R_{i+1}$.
  (Since $(I_{i+1})$ is symmetric, the $(k, i+1)$ conditions also hold.)

- **Case 2:** For every $j \in \{1, \dots, i\}$, $d(a_{i+1}, a_j) > R_{i+1}$. Since $i < q$ (so $q \ge 1$), we have $2R_{i+1} + 1 \le 2 \cdot 4^{q-1} + 1 \le 3 \cdot 4^{q-1} < 4^q$, and therefore
  $$\left|\bigcup_{j=1}^{i} B_{R_{i+1}}(b_j)\right| \le i(2R_{i+1} + 1) < q \cdot 4^q < 2r < 2r + 1.$$
  Since $H_{2r+1}$ contains $2r + 1$ vertices of type $\mathrm{typ}(a_{i+1})$ (and $H_{2r}$ contains $2r$ vertices of each type), there exists $b_{i+1} \in V_{2r+1}$ with $\mathrm{typ}(b_{i+1}) = \mathrm{typ}(a_{i+1})$ and $d(b_{i+1}, b_j) > R_{i+1}$ for all $1 \le j \le i$. Thus $(I_{i+1})$ holds.

*Winning condition at $i = q$:* Since $R_q = 1$, for all $1 \le j, k \le q$:
- $a_j = a_k \iff d(a_j, a_k) = 0 \iff d(b_j, b_k) = 0 \iff b_j = b_k$.
- $(a_j, a, a_k) \in E_{2r} \implies d(a_j, a_k) = 1 \le R_q \implies b_k = \iota_{a_j, b_j}^{1}(a_k) \implies (b_j, a, b_k) \in E_{2r+1}$, and symmetrically $(b_j, a, b_k) \in E_{2r+1} \implies (a_j, a, a_k) \in E_{2r}$.

Hence $(a_1, \dots, a_q) \mapsto (b_1, \dots, b_q)$ is a partial directed-graph isomorphism, so Duplicator wins. $\square$

### 3.3. Proof of Theorem 2

Suppose for contradiction that a Boolean WL sentence $\phi$ expresses either underlying bipartiteness `(B)` or weak connectivity with an even number of nodes `(C2)` over general directed graph databases over $\Sigma = \{a\}$. By Lemma 2, $\Phi := T(\phi; \emptyset, \emptyset)$ is an $\mathrm{FO}(E)$ sentence equivalent to $\phi$ on all $H_m$ ($m \ge 2$). Let $q := \mathrm{qr}(\Phi)$ and $r := q \cdot 4^q + 1$. Then $H_{2r}$ is weakly connected, bipartite, and has $6r$ (even) nodes, so $H_{2r} \models \phi$ and thus $H_{2r} \models \Phi$; whereas $H_{2r+1}$ is weakly connected, non-bipartite, and has $6r+3$ (odd) nodes, so $H_{2r+1} \not\models \phi$ and thus $H_{2r+1} \not\models \Phi$. This contradicts Lemma 3. $\square$

---

## 4. Non-Claims

- Theorem 2 addresses underlying bipartiteness and weak connectivity with even $|V|$ on general directed graphs; it does **not** settle strong connectivity with even $|V|$ or absence of directed odd cycles on arbitrary directed graphs.
- Our `verify.py` uses pure standard-library zero-float arithmetic to verify: (1) strict WL AST syntax/sort/free-variable closure of $\phi_B$ and $\phi_{C2}$; (2) constructive `Mark_2`/`Mark_1` exactness and run-length bounds $\le 5$ across all non-isomorphic connected simple graphs on $n = 3, 4, 5$ vertices (plus named $n = 6$ graphs) and all $2^{|V_2|}, 2^{|V_1|}$ subsets; (3) direct WL-AST evaluation of $\phi_B$ and $\phi_{C2}$ on witness graphs (including self-loops, disconnected graphs, and $K_1, K_2$); and (4) Theorem 2's $H_{2r}$ vs $H_{2r+1}$ properties, ball isomorphisms, and exact WL-to-`FO(E)` translation.
