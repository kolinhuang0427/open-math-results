# Proof: Undecidability of Deciding Whether $\mathrm{SP}(\mathrm{Forb}(\mathcal{F}))$ Is a CSP

**Target:** `targets/bodirsky-2510.09128-sp-csp-undecidable`  
**Primary Sources:**
- M. Bodirsky and S. Guzmán-Pro, *"A CSP approach to Graph Sandwich Problems"*, `arXiv:2510.09128v2` (Dec 10, 2026), §3 Proposition 3 (`prop:SP->CSP`, lines 669–680) and §10 Open Problems, item 2 (line 2309).
- S. Braunfeld, *"The undecidability of joint embedding and joint homomorphism for hereditary graph classes"*, *Discrete Math. Theor. Comput. Sci.* **21** (2019), `arXiv:1903.11932v2`, §§2–4.

All graphs are finite (unless noted as countable), simple, and loopless. Following `arXiv:2510.09128v2` Remark 1, two distinct vertices $u, v \in V(G)$ are *twins* (false twins) if $uv \notin E(G)$ and $N_G(u) = N_G(v)$. A graph $G$ is *point-determining* if it has no pair of twins. Note that in a simple loopless graph, $N_G(u) = N_G(v)$ automatically implies $uv \notin E(G)$ (else $u \in N_G(v) = N_G(u)$, impossible). Thus the relation $u \sim_G v \iff N_G(u) = N_G(v)$ is an equivalence relation on $V(G)$ whose classes are independent sets.

---

## Section 1: False-Twin Collapse & Distinguishing-Vertex Lemmas

**Definition 1.1 (Point-determining quotient).** For a graph $G$, let $\overline{G}$ be the simple graph whose vertex set is the set of $\sim_G$-equivalence classes $V(G)/{\sim_G}$, with $[u][v] \in E(\overline{G})$ iff $uv \in E(G)$ (well-defined because $u \sim_G u'$ and $v \sim_G v'$ imply $uv \in E \iff v \in N_G(u) = N_G(u') \iff u'v \in E \iff u' \in N_G(v) = N_G(v') \iff u'v' \in E$). Let $\pi_G : V(G) \to V(\overline{G})$ be the quotient map.

**Lemma 1.2 (False-Twin Collapse Lemma).** *Let $G$ be a graph and let $\mathcal{F}$ be any set of point-determining graphs.*
1. *$\overline{G}$ is point-determining, and choosing one representative per $\sim_G$-class realizes $\overline{G}$ as an induced subgraph of $G$.*
2. *Every induced-subgraph embedding $\alpha : H \hookrightarrow G$ of a point-determining graph $H$ composes to an induced-subgraph embedding $\pi_G \circ \alpha : H \hookrightarrow \overline{G}$.*
3. *$G \in \mathrm{Forb}(\mathcal{F}) \iff \overline{G} \in \mathrm{Forb}(\mathcal{F})$.*
4. *$\mathrm{Forb}(\mathcal{F})$ is preserved under blow-ups (iteratively adding twins), and hence under split blow-ups (taking $I = V(G)$ and $C = \emptyset$).*

*Proof.*
(1) Choosing one representative per class yields an induced subgraph isomorphic to $\overline{G}$. Suppose $[u], [v] \in V(\overline{G})$ satisfy $N_{\overline{G}}([u]) = N_{\overline{G}}([v])$. For any $w \in V(G)$, $w \in N_G(u) \iff [w] \in N_{\overline{G}}([u]) \iff [w] \in N_{\overline{G}}([v]) \iff w \in N_G(v)$, so $N_G(u) = N_G(v)$ and hence $[u] = [v]$. (Note the case $[w] = [u]$ is covered because no vertex of $G$ is adjacent to any vertex in its own $\sim_G$-class, and $\overline{G}$ is loopless.) Thus $\overline{G}$ is point-determining.

(2) Let $\alpha : H \hookrightarrow G$ be an induced-subgraph embedding with $H$ point-determining. If $\pi_G(\alpha(x)) = \pi_G(\alpha(y))$ for distinct $x, y \in V(H)$, then $N_G(\alpha(x)) = N_G(\alpha(y))$ and $\alpha(x)\alpha(y) \notin E(G)$. Restricting neighbourhoods to $\alpha(V(H))$ yields $N_H(x) = N_H(y)$ and $xy \notin E(H)$, contradicting that $H$ is point-determining. Thus $\pi_G \circ \alpha$ is injective. Since $\pi_G$ preserves and reflects adjacency between vertices in distinct classes, $\pi_G \circ \alpha$ is an induced-subgraph embedding.

(3) ($\Rightarrow$) $\overline{G}$ embeds into $G$ by (1). ($\Leftarrow$) If some $F \in \mathcal{F}$ embeds into $G$, then $F$ embeds into $\overline{G}$ by (2).

(4) If $G'$ is obtained from $G$ by blowing up vertices into twin classes, then $\overline{G'} \cong \overline{G}$ (since adding a twin to $u$ only enlarges the $\sim$-class of $u$ without changing adjacencies between classes). By (3), $G \in \mathrm{Forb}(\mathcal{F}) \implies \overline{G} \in \mathrm{Forb}(\mathcal{F}) \implies \overline{G'} \in \mathrm{Forb}(\mathcal{F}) \implies G' \in \mathrm{Forb}(\mathcal{F})$. $\square$

**Lemma 1.3 (Distinguishing-Vertex Lemma).** *Let $K$ be a finite point-determining graph with no isolated vertices, and let $R \subseteq V(K)$ be any subset (in our application, $K = W_{2i+5}$ and $R$ is the rim cycle). Let $\mathcal{H}_1(K, R)$ be the finite set of graphs on vertex set $V(K) \cup \{x\}$ ($x \notin V(K)$) whose induced subgraph on $V(K)$ equals $K$ and such that $N(x) \cap R \ne \emptyset$. Define $\mathcal{H}_1^{\mathrm{pd}+}(K, R) := \mathcal{H}_1^{\mathrm{pd}}(K, R) \cup \mathcal{E}(K)$, where:*
- *$\mathcal{H}_1^{\mathrm{pd}}(K, R) := \{F \in \mathcal{H}_1(K, R) : F \text{ is point-determining}\}$, and*
- *$\mathcal{E}(K)$ consists of all graphs $F_{v, S}$ (for $v \in V(K)$ and $S \subseteq V(K) \setminus \{v\}$) on vertex set $V(K) \cup \{x, w\}$ ($x, w$ distinct new vertices) obtained from $K$ by setting $N(x) = N_K(v)$ (so $x$ is a twin of $v$ in $K \cup \{x\}$) and $N(w) = \{x\} \cup S$ (so $wx \in E$ and $wv \notin E$).*

*Then:*
1. *Every graph in $\mathcal{H}_1^{\mathrm{pd}+}(K, R)$ is finite and point-determining.*
2. *If $K$ is point-determining and every vertex $v \in V(K)$ satisfies $N_K(v) \cap R \ne \emptyset$, then a point-determining graph $G$ belongs to $\mathrm{Forb}(\mathcal{H}_1(K, R))$ if and only if $G$ belongs to $\mathrm{Forb}(\mathcal{H}_1^{\mathrm{pd}+}(K, R))$.*
3. *Every graph $F \in \mathcal{H}_1^{\mathrm{pd}+}(K, R)$ contains an induced copy of a graph in $\mathcal{H}_1(K, R)$ (under the hypothesis of (2)).*

*Proof.*
(1) Graphs in $\mathcal{H}_1^{\mathrm{pd}}(K, R)$ are point-determining by definition. Fix $v \in V(K)$ and $S \subseteq V(K) \setminus \{v\}$, and let $F' = F_{v, S} \in \mathcal{E}(K)$. We check that every pair of distinct vertices $\{y, z\} \subseteq V(K) \cup \{x, w\}$ satisfies $N_{F'}(y) \ne N_{F'}(z)$:
- **$y, z \in V(K)$:** Since $K$ is point-determining, $N_{F'}(y) \cap V(K) = N_K(y) \ne N_K(z) = N_{F'}(z) \cap V(K)$.
- **$\{x, v\}$:** $w \in N_{F'}(x) \setminus N_{F'}(v)$.
- **$\{x, w\}$:** $xw \in E(F')$, so $x \in N_{F'}(w) \setminus N_{F'}(x)$.
- **$\{v, w\}$:** $x \in N_{F'}(w) \setminus N_{F'}(v)$ (since $xv \notin E(F')$).
- **$\{x, u\}$ with $u \in V(K) \setminus \{v\}$:** If $uv \in E(K)$, then $u \in N_K(v) = N_{F'}(x) \cap V(K)$, so $xu \in E(F')$ and thus $N_{F'}(x) \ne N_{F'}(u)$. If $uv \notin E(K)$, then since $K$ is point-determining, there exists $t \in V(K)$ distinguishing $N_K(u)$ and $N_K(v)$; since $uv \notin E(K)$ and $K$ is loopless, $t \in V(K) \setminus \{u, v\}$. Because $N_{F'}(x) \cap V(K) = N_K(v)$, we have $tx \in E(F') \iff tv \in E(K) \iff tu \notin E(K) \iff tu \notin E(F')$, so $t$ distinguishes $N_{F'}(x)$ and $N_{F'}(u)$.
- **$\{w, u\}$ with $u \in V(K) \setminus \{v\}$:** If $u \in S$, then $wu \in E(F')$, so $N_{F'}(w) \ne N_{F'}(u)$. Assume $u \notin S$. If $u \notin N_K(v)$, then $ux \notin E(F')$ while $wx \in E(F')$, so $x \in N_{F'}(w) \setminus N_{F'}(u)$. If $u \in N_K(v)$, then $uv \in E(F')$ while $wv \notin E(F')$, so $v \in N_{F'}(u) \setminus N_{F'}(w)$.

Hence $F_{v, S}$ is point-determining.

(3) Every $F \in \mathcal{H}_1^{\mathrm{pd}}(K, R)$ is in $\mathcal{H}_1(K, R)$. Every $F_{v, S} \in \mathcal{E}(K)$ contains $F_{v, S}[V(K) \cup \{x\}]$, where $N(x) \cap R = N_K(v) \cap R \ne \emptyset$ by hypothesis, so $F_{v, S}[V(K) \cup \{x\}] \in \mathcal{H}_1(K, R)$.

(2) The ($\Rightarrow$) direction is immediate from (3). For ($\Leftarrow$), let $G$ be a point-determining graph containing an induced copy $F$ of a graph in $\mathcal{H}_1(K, R)$, on vertex set $H \cup \{x\}$ with $G[H] \cong K$ and $N_G(x) \cap R_H \ne \emptyset$ (where $R_H$ corresponds to $R$). If $F$ is point-determining, then $F \in \mathcal{H}_1^{\mathrm{pd}}(K, R) \subseteq \mathcal{H}_1^{\mathrm{pd}+}(K, R)$. Otherwise, since $G[H] \cong K$ is point-determining, no two vertices of $H$ have equal neighbourhoods in $F$, so the unique twin pair in $F$ must be $\{x, v\}$ for some $v \in H$, satisfying $xv \notin E(G)$ and $N_G(x) \cap H = N_G(v) \cap H$. Because $G$ is point-determining, $x$ and $v$ are not twins in $G$, so there exists $w \in V(G) \setminus (H \cup \{x\})$ adjacent to exactly one of $x$ and $v$. If $wx \in E(G)$ and $wv \notin E(G)$, put $H' := H$, $x' := x$, $v' := v$; if instead $wv \in E(G)$ and $wx \notin E(G)$, put $H' := (H \setminus \{v\}) \cup \{x\}$, $x' := v$, $v' := x$. In both cases, $G[H'] \cong K$ (since $x$ and $v$ have identical adjacencies to $H \setminus \{v\}$ and $xv \notin E(G)$), $x'v' \notin E(G)$, $N_G(x') \cap H' = N_G(v') \cap H'$, $wx' \in E(G)$, and $wv' \notin E(G)$. Letting $S := N_G(w) \cap H' \subseteq H' \setminus \{v'\}$, the induced subgraph $G[H' \cup \{x', w\}]$ is isomorphic to $F_{v', S} \in \mathcal{E}(K) \subseteq \mathcal{H}_1^{\mathrm{pd}+}(K, R)$. $\square$

---

## Section 2: Adapting Braunfeld (2019) to Point-Determining Forbidden Sets

Given an arbitrary instance $\mathcal{T}$ of the $\mathbb{N}^2$ tiling problem (undecidable by Berger 1966), recall Braunfeld's (`arXiv:1903.11932v2`, §§3–4) encoding:
- Language with $k := 12$ unary predicates (colours $1, \dots, k$): $O^0, O^1, P'^0, P'^1, G^0, G^1, T^1, C_1, C_2, C_3, C_4$, and a dummy colour $D$ assigned index $k = 12$.
- Wheel graphs $G_i := W_{2i+5}$ for $i = 1, \dots, k$ (an odd cycle $R_i \cong C_{2i+5}$ of length $n_i := 2i + 5 \ge 7$ plus a unique hub/basepoint $a_i$ adjacent to all of $R_i$; so $|V(G_i)| = 2i + 6 \ge 8$).
- Coloured class $\mathcal{G}_\mathcal{T}^*$ (`arXiv:1903.11932v2`, §3.4 & Theorem 4.11, line 728): all finite $k$-coloured graphs (colours partitioning the vertices) satisfying constraints (1)–(9) of §3.4, together with:
  - **(10)** No edge between two grid vertices ($G^0$–$G^0$, $G^1$–$G^1$, or $G^0$–$G^1$).
  - **(11)** No coloured copy of any $G_i$ ($i \in [k]$).
  - **(12)** *(Explicit closure of the minor triangle-freedom edge case in `1903.11932v2` line 730.)* No edge $t E t'$ between two vertices $t, t' \in T^1$ such that $\tau_j(h, t)$ and $\tau_j(h', t')$ for some $j \in [|\mathrm{Tiles}|]$ (allowing $h = h'$ or $h \ne h'$), and no copy of $K_3$ whose three vertices all have non-dummy colours in $\{1, \dots, k - 1\}$.

**Verification of Braunfeld's proof with constraint (12).**
- The canonical models $A^*$ and $B^*$ are triangle-free, have no edges between grid vertices, and in $B^*$ every tile set is an induced path $g E t_{g,1} E \dots E t_{g,|\mathrm{Tiles}|}$ with no edges between distinct tile sets; hence $A^*, B^* \in \mathcal{G}_\mathcal{T}^*$.
- Given a tiling solution $\theta : \mathbb{N}^2 \to [|\mathrm{Tiles}|]$ and any $A, B \in \mathcal{G}_\mathcal{T}^*$, Braunfeld's joint embedding $C$ starts from $A \sqcup B$ and adds only edges between $g \in G^0$ (in one factor) and $t \in T^1$ (in the other factor) such that $t$ has type $\theta_*(g)$.
  - Constraint (12) is preserved: no $T^1$–$T^1$ or $G^1$–$T^1$ edges are added, so no same-type $T^1$–$T^1$ edge is created. Any new triangle in $C$ must contain a new edge $g E t$ ($g \in G^0, t \in T^1$ in opposite factors) and a third vertex $z$ adjacent by old edges to one endpoint and by a new edge to the other: if $z$ is in $g$'s factor, then $z \in G^0$ with $g E z$ old, contradicting (10); if $z$ is in $t$'s factor, then $z \in T^1$ has the same type $\theta_*(g)$ as $t$ (since $g E z$ was added) with $z E t$ old, contradicting (12). Thus $C$ contains no non-dummy $K_3$.
  - To preserve the exact hypothesis of Braunfeld Lemma 4.8 (lines 683, 696: the only forbidden graphs in $\mathcal{G}_\mathcal{T}^{\mathrm{forb}}$ containing the dummy colour $k$ are multicoloured single vertices and coloured copies of $\{G_i\}$), constraint (12) forbids $K_3$ only on non-dummy colours $\{1, \dots, k - 1\}$. Constraint (11) still holds in $C$: any copy of $G_i$ in $C$ containing a new edge $g E t$ ($g \in G^0, t \in T^1$, both non-dummy) must place $g E t$ inside a triangle $(g, t, z)$ in $C$ (since every edge of $W_{2i+5}$ lies in a triangle), forcing either $z \in G^0$ with $g E z$ old (contradicting (10)) or $z \in T^1$ of type $\theta_*(g)$ with $z E t$ old (contradicting (12)); and any copy of $G_i$ in $C$ containing no new edges already lies in $A$ or $B$, contradicting (11).
- Therefore, by Braunfeld's Proposition 3.2 and Lemma 4.9 (`\ref{lemma:transfer}`), letting $\mathcal{F}_\mathcal{T} := \widehat{\mathcal{G}}_\mathcal{T}^{\mathrm{forb}} \cup \mathcal{H}_1 \cup \mathcal{H}_2$ (where $\mathcal{G}_\mathcal{T}^{\mathrm{forb}}$ is the finite set of forbidden coloured graphs defining $\mathcal{G}_\mathcal{T}^*$, $\mathcal{H}_1 := \bigcup_{i=1}^k \mathcal{H}_1(G_i, R_i)$, and $\mathcal{H}_2$ consists of all free joins $G_i \vee_{a_i = a_j} G_j$ for $1 \le i \le j \le k$), we have:
  $$\mathcal{T} \text{ has a solution} \iff \mathcal{G}_\mathcal{T}^* \text{ has the JEP} \iff \mathrm{Forb}(\mathcal{F}_\mathcal{T}) \text{ has the JEP}.$$
  *(Note: In $\mathcal{G}_\mathcal{T}^{\mathrm{forb}}$, "multicoloured single vertices" are realized directly by $\mathcal{H}_2$ and are omitted from $\widehat{\mathcal{G}}_\mathcal{T}^{\mathrm{forb}}$, since $\wedge$ is defined on $\mathcal{C}_k^*$, where each vertex carries a single colour in $[k]$. Also, every graph in $\mathcal{F}_\mathcal{T}$ is finite and explicitly computable from $\mathcal{T}$: the constraints (2)–(12) bound the vertex count of every forbidden coloured graph in terms of $|\mathrm{Tiles}|$ and $k = 12$, and $\mathcal{H}_1, \mathcal{H}_2$ depend only on $k = 12$.)*

Now define the modified finite set of graphs:
$$\mathcal{F}_\mathcal{T}^{\mathrm{pd}+} := \widehat{\mathcal{G}}_\mathcal{T}^{\mathrm{forb}} \cup \mathcal{H}_1^{\mathrm{pd}+} \cup \mathcal{H}_2, \qquad \mathcal{H}_1^{\mathrm{pd}+} := \bigcup_{i=1}^k \mathcal{H}_1^{\mathrm{pd}+}(G_i, R_i).$$

**Lemma 2.1 (Point-determination of all graphs in $\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}$ and $\widehat{\mathcal{C}_k^*}$).**
1. *For every $i \in [k]$, $G_i = W_{2i+5}$ is point-determining and every $v \in V(G_i)$ satisfies $N_{G_i}(v) \cap R_i \ne \emptyset$.*
2. *For every coloured graph $H \in \mathcal{C}_k^*$, the graph $\widehat{H}$ is point-determining.*
3. *Every graph in $\mathcal{H}_2$ is point-determining.*
4. *Every graph in $\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}$ is finite, point-determining, and has at least $8$ vertices.*

*Proof.*
(1) Since $n_i = 2i + 5 \ge 7$, the hub $a_i$ has degree $n_i \ge 7$ (with $N_{G_i}(a_i) = R_i \ne \emptyset$), while every rim vertex $r \in R_i$ has degree $3$, adjacent to $a_i$ and its two neighbours on the cycle $C_{n_i}$. Two distinct rim vertices cannot share both cycle neighbours because $n_i \ge 7 > 4$. Thus $G_i$ is point-determining and every vertex has a neighbour in $R_i$.

(2) In $\widehat{H}$, every vertex $v \in V(H)$ has a private attached copy $W^{(v)} \cong G_{c(v)}$ (with rim $R^{(v)}$ of size $\ge 7$) joined freely at $v$. Consider any two distinct vertices $y, z \in V(\widehat{H})$:
- $y, z \in V(H)$: any vertex of $R^{(y)}$ belongs to $N_{\widehat{H}}(y) \setminus N_{\widehat{H}}(z)$.
- $y \in V(H)$ and $z \in R^{(v)}$: $\deg_{\widehat{H}}(y) \ge |R^{(y)}| \ge 7 > 3 = \deg_{\widehat{H}}(z)$.
- $y \in R^{(u)}$ and $z \in R^{(v)}$ with $u \ne v$: $u \in N_{\widehat{H}}(y) \setminus N_{\widehat{H}}(z)$.
- $y, z \in R^{(v)}$ distinct: their two cycle neighbours in $R^{(v)}$ differ since $|R^{(v)}| \ge 7 > 4$.
Hence $\widehat{H}$ is point-determining.

(3) In $G_i \vee_{a_i = a_j} G_j$, the shared hub $a$ has degree $n_i + n_j \ge 14 > 3$, while each rim vertex in $R_i$ (resp. $R_j$) has degree $3$ and unique pair of cycle neighbours within $R_i$ (resp. $R_j$). Hence it is point-determining.

(4) Follows from (1)–(3) and Lemma 1.3(1), since every graph in $\mathcal{G}_\mathcal{T}^{\mathrm{forb}}$ is in $\mathcal{C}_k$ (single-coloured vertices in $[k]$, so $|\widehat{H}| \ge |V(G_1)| = 8$; Lemma 2.1(2) applies to all $H \in \mathcal{C}_k$), every graph in $\mathcal{H}_1^{\mathrm{pd}+}$ contains $G_i$ ($|V(G_i)| \ge 8$), and every graph in $\mathcal{H}_2$ has size $n_i + n_j + 1 \ge 15$. $\square$

---

## Section 3: Main Theorems

**Theorem 3.1 (Point-Determining JEP Undecidability).** *There is no algorithm that, given a finite set $\mathcal{F}$ of finite point-determining graphs (with $|V(F)| \ge 8$ for all $F \in \mathcal{F}$), decides whether $\mathrm{Forb}(\mathcal{F})$ has the joint embedding property.*

*Proof.* Given a tiling problem $\mathcal{T}$, compute the finite set $\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}$ of finite point-determining graphs (Lemma 2.1(4)). By Berger's theorem and Braunfeld's reduction (Section 2), it suffices to show that
$$\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}) \text{ has the JEP} \iff \mathrm{Forb}(\mathcal{F}_\mathcal{T}) \text{ has the JEP}.$$

First observe that for **any** point-determining graph $M$:
$$M \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}) \iff M \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}), \tag{$\star$}$$
because the two families agree on $\widehat{\mathcal{G}}_\mathcal{T}^{\mathrm{forb}} \cup \mathcal{H}_2$, and agree on point-determining graphs with respect to $\mathcal{H}_1^{\mathrm{pd}+}$ vs. $\mathcal{H}_1$ by Lemma 1.3(2) and Lemma 2.1(1).

Also note that every graph in $\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}$ contains an induced copy of some graph in $\mathcal{F}_\mathcal{T}$ (by Lemma 1.3(3)), so
$$\mathrm{Forb}(\mathcal{F}_\mathcal{T}) \subseteq \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}). \tag{$\star\star$}$$

- **($\Leftarrow$)** Suppose $\mathrm{Forb}(\mathcal{F}_\mathcal{T})$ has the JEP, and let $A, B \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$. Their point-determining quotients $\overline{A}, \overline{B}$ are induced subgraphs of $A, B$, so $\overline{A}, \overline{B} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$, and hence $\overline{A}, \overline{B} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T})$ by ($\star$). Choose $C \in \mathrm{Forb}(\mathcal{F}_\mathcal{T})$ with induced-subgraph embeddings $\alpha : \overline{A} \hookrightarrow C$ and $\beta : \overline{B} \hookrightarrow C$. Construct a blow-up $\widetilde{C}$ of $C$ by replacing each vertex $z \in V(C)$ with an independent set $I_z$ of twins of size
  $$s(z) := \max\bigl(\{1\} \cup \{|\pi_A^{-1}(u)| : \alpha(u) = z\} \cup \{|\pi_B^{-1}(v)| : \beta(v) = z\}\bigr),$$
  making two vertices in distinct fibres $I_z, I_{z'}$ adjacent iff $zz' \in E(C)$. Mapping each $\sim_A$-class $\pi_A^{-1}(u)$ injectively into $I_{\alpha(u)}$ embeds $A$ as an induced subgraph of $\widetilde{C}$, and similarly $B$ embeds as an induced subgraph of $\widetilde{C}$. By ($\star\star$), $C \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$, and by Lemma 1.2(4) (since every graph in $\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}$ is point-determining), $\widetilde{C} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$. Thus $\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ has the JEP.

- **($\Rightarrow$)** Suppose $\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ has the JEP. By Braunfeld Lemma 4.9 (`\ref{lemma:transfer}`), to prove $\mathrm{Forb}(\mathcal{F}_\mathcal{T})$ has the JEP it suffices to prove $\mathcal{G}_\mathcal{T}^*$ has the JEP. Let $A, B \in \mathcal{G}_\mathcal{T}^*$. Then $\widehat{A}, \widehat{B} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}) \subseteq \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ (by ($\star\star$); indeed, in $\widehat{A}$ every copy of $G_i$ is an attached copy by Braunfeld Lemma 4.4, so no external vertex is adjacent to any rim vertex of $G_i$, preventing any copy of $\mathcal{H}_1$ and hence any copy of $\mathcal{H}_1^{\mathrm{pd}+}$). Choose $C \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ with induced-subgraph embeddings $\alpha : \widehat{A} \hookrightarrow C$ and $\beta : \widehat{B} \hookrightarrow C$. Take the point-determining quotient $\overline{C}$. By Lemma 1.2(1) and (3), $\overline{C} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$, so $\overline{C} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T})$ by ($\star$). Because $\widehat{A}$ and $\widehat{B}$ are point-determining (Lemma 2.1(2)), Lemma 1.2(2) yields induced-subgraph embeddings $\widehat{A} \hookrightarrow \overline{C}$ and $\widehat{B} \hookrightarrow \overline{C}$. By Braunfeld Lemma 4.8, $\overline{C}$ extends to $\overline{C}^+ \in \widehat{\mathcal{G}_\mathcal{T}^*}$ (still embedding $\widehat{A}$ and $\widehat{B}$). By Braunfeld Lemmas 4.5–4.6, $\vee(\overline{C}^+) \in \mathcal{G}_\mathcal{T}^*$ embeds both $A$ and $B$. Thus $\mathcal{G}_\mathcal{T}^*$, and hence $\mathrm{Forb}(\mathcal{F}_\mathcal{T})$, has the JEP. $\square$

**Theorem 3.2 (Answer to `arXiv:2510.09128v2` §10, Question 2).** *There is no algorithm that, given a finite set $\mathcal{F}$ of finite graphs (even restricted to finite sets of finite point-determining graphs), decides whether the graph sandwich problem $\mathrm{SP}(\mathrm{Forb}(\mathcal{F}))$ is a CSP (i.e., equals $\mathrm{CSP}(V, B, R)$ for some $2$-edge-coloured graph $(V, B, R)$, equivalently $\mathrm{CSP}(H^*)$ for some countable graph $H$).*

*Proof.* For any finite set $\mathcal{F}$ of finite point-determining graphs with $|V(F)| \ge 8$ for all $F \in \mathcal{F}$, the class $\mathcal{C} := \mathrm{Forb}(\mathcal{F})$ is nonempty ($K_1 \in \mathcal{C}$), hereditary, and preserved under blow-ups (hence under split blow-ups) by Lemma 1.2(4).

By Proposition 3 (`prop:SP->CSP`) of Bodirsky–Guzmán-Pro (`arXiv:2510.09128v2`, lines 669–680), $\mathrm{SP}(\mathcal{C})$ equals $\mathrm{CSP}(V, B, R)$ for some $2$-edge-coloured graph $(V, B, R)$ (equivalently $\mathrm{CSP}(H^*)$ for some countable graph $H$) if and only if $\mathcal{C}$ is hereditary, has the JEP, and is preserved under split blow-ups. (Explicitly: if $\mathcal{C}$ has the JEP, then taking a countable universal graph $H$ for $\mathcal{C}$, any homomorphism $f : (V, E, N) \to H^*$ pulls back to a valid $\mathcal{C}$-completion by placing edges between distinct $u, v$ iff $f(u) \ne f(v)$ and $f(u)f(v) \in E(H)$, making each fibre an independent set and thus a blow-up of $H[f(V)] \in \mathcal{C}$; conversely, if $\mathrm{SP}(\mathcal{C}) = \mathrm{CSP}(V, B, R)$ and $G_1, G_2 \in \mathcal{C}$, then $G_1^*, G_2^* \in \mathrm{CSP}(V, B, R)$, so their disjoint union $G_1^* + G_2^* \in \mathrm{CSP}(V, B, R) = \mathrm{SP}(\mathcal{C})$, yielding a graph in $\mathcal{C}$ containing both $G_1$ and $G_2$ as induced subgraphs.)

Therefore, for the computable family $\{\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}\}$ of Theorem 3.1, $\mathrm{SP}(\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}))$ is a CSP if and only if $\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ has the JEP, which is undecidable by Theorem 3.1. $\square$
