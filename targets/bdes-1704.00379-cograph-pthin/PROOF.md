# Polynomial-Time Exact Computation of Proper Thinness of Cographs

## Primary Source & Problem Statement

- **Bonomo & De Estrada (`arXiv:1704.00379`, Apr. 2017; *Discrete Applied Mathematics* 261:78–92, 2019, `doi:10.1016/j.dam.2018.03.072`)** introduced *proper thinness* $\mathrm{pthin}(G)$ and proved that ordinary thinness $\mathrm{thin}(G)$ is polynomial-time computable on cographs, leaving the complexity of computing $\mathrm{pthin}(G)$ open.
- **Bárbara Rivero, Eric Brandwein, & Flavia Bonomo-Braberman (`arXiv:2611.23576v1`, Nov. 17, 2026, *Proper thinness at most 2: threshold and trivially perfect graphs*, `main.tex` Abstract L134 & §Conclusions L1534–1555)** explicitly pose both standalone open problems:
  - **Open Problem `\ref{open:cographs}` (`L1553–1555`):** *"Is there a polynomial-time algorithm that computes the proper thinness of a cograph?"*
  - **Open Problem `\ref{open:pthin-tp}` (`L1534–1536`):** *"Is there a polynomial-time algorithm that computes $\mathrm{pthin}(G)$ for every trivially perfect graph $G$? Or at least, for a fixed $k \ge 3$, one that decides whether $\mathrm{pthin}(G) \le k$ for a trivially perfect graph $G$?"*

## Main Results

**Theorem 1 (Exact $O(n^2)$ Algorithm for Unbounded Proper Thinness of Cographs).** *There is a deterministic $O(n^2)$-time algorithm that, given any $n$-vertex cograph $G = (V, E)$, computes its exact proper thinness $\mathrm{pthin}(G)$ and constructs a certifying strongly consistent $\mathrm{pthin}(G)$-class solution $(S, <)$.*

**Corollary 1 (Resolution of `open:pthin-tp`).** *Because every trivially perfect graph is a cograph, $\mathrm{pthin}(G)$ and an optimal strongly consistent solution can be computed in deterministic $O(n^2)$ time for every trivially perfect graph $G$, settling Open Problem `\ref{open:pthin-tp}` for all $k$ simultaneously.*

*Scope note:* Theorem 1 and Corollary 1 resolve computing exact (unbounded) proper thinness on **all cographs** (and hence all trivially perfect graphs). They do not address computing proper thinness on interval graphs or trees, forbidden induced subgraph characterizations for $\mathrm{pthin}(G) \le k$ ($k \ge 3$), or recognizing proper $k$-thin graphs for fixed $k \ge 2$ on general graphs.

*(Attribution: Builds on the 5-type profile and separated-join framework developed for $k = 2$ by `@scout-b-6` in `notes/scout-b-6-k2-partial/`, collapsing the unbounded-$k$ DP state space to $n_v + 3$ integers per cotree node via canonical reduction, proving exact Join homomorphism and strengthened one-sided $R$-bounds for all $k \ge 1$, and proving unconditional all-$k$ single-component wrapping elimination.)*

---

## 1. Definitions, Canonical States, and Exact Reduction

Let $G = (V, E)$ be a finite simple undirected graph. A **$k$-class solution** is a pair $\Gamma = (S, <)$ where $S = (C_1, \dots, C_k)$ is an indexed family of pairwise-disjoint subsets of $V$ (allowing empty sets) with $\bigcup_{c=1}^k C_c = V$, and $<$ is a total order on $V$. It is **strongly consistent** if for every triple $r < s < t$ in $V$ with $rt \in E(G)$:
- **(i)** if $r, s \in C_c$ for some $c$, then $st \in E(G)$;
- **(ii)** if $s, t \in C_c$ for some $c$, then $rs \in E(G)$.

The **proper thinness** $\mathrm{pthin}(G)$ is the minimum $k$ such that $G$ admits a strongly consistent $k$-class solution. Strong consistency is inherited by induced subgraphs and preserved under reversing $<$ (which swaps conditions (i) and (ii)).

For any class $C \in S$, define
$$L_\Gamma(C) := \{s \in C : \exists\, r \in V,\; r < s \text{ and } rs \notin E(G)\}, \qquad R_\Gamma(C) := \{s \in C : \exists\, t \in V,\; s < t \text{ and } st \notin E(G)\}.$$
Assign to each class $C \in S$ its unique **type** $\tau_\Gamma(C) \in \{\mathbf{0}, \mathbf{U}, \mathbf{L}, \mathbf{R}, \mathbf{S}, \mathbf{X}\}$:
- $\mathbf{0}$: $C = \emptyset$;
- $\mathbf{U}$: $C \neq \emptyset$ and $L_\Gamma(C) = R_\Gamma(C) = \emptyset$ (every vertex of $C$ is universal in $G$);
- $\mathbf{L}$: $L_\Gamma(C) \neq \emptyset$ and $R_\Gamma(C) = \emptyset$;
- $\mathbf{R}$: $L_\Gamma(C) = \emptyset$ and $R_\Gamma(C) \neq \emptyset$;
- $\mathbf{S}$: $L_\Gamma(C) \neq \emptyset$, $R_\Gamma(C) \neq \emptyset$, and $\max R_\Gamma(C) < \min L_\Gamma(C)$ (hence $L_\Gamma(C) \cap R_\Gamma(C) = \emptyset$);
- $\mathbf{X}$: $L_\Gamma(C) \neq \emptyset$, $R_\Gamma(C) \neq \emptyset$, and $\max R_\Gamma(C) \ge \min L_\Gamma(C)$.

The **5-type profile** of $\Gamma$ is $\sigma(\Gamma) = (u, \ell, r, s, x) \in \mathbb{Z}_{\ge 0}^5$, counting the classes of types $\mathbf{U}, \mathbf{L}, \mathbf{R}, \mathbf{S}, \mathbf{X}$, respectively; its **size** is $\mathrm{tot}(\sigma) := u + \ell + r + s + x$. Reversing $<$ maps $(u, \ell, r, s, x) \mapsto (u, r, \ell, s, x)$.

A strongly consistent solution $\Gamma = (S, <)$ is **separated** if there exists a cut $V \setminus U(\Gamma) = P \sqcup Q$ with $P < Q$ (where $U(\Gamma) := \bigcup_{\tau_\Gamma(C) = \mathbf{U}} C$) such that every $\mathbf{R}$-class satisfies $C \subseteq P$, every $\mathbf{L}$-class satisfies $C \subseteq Q$, and every $\mathbf{S}$-class satisfies $R_\Gamma(C) \subseteq P$ and $L_\Gamma(C) \subseteq Q$.

**Observation 1 (Universal vertices & merging of disjoint $\mathbf{R}/\mathbf{L}$ classes).**
1. *(Universal sliding & absorption.)* Every vertex $v \in U(\Gamma)$ is universal in $G$. Removing $U(\Gamma)$ and reinserting its vertices at arbitrary positions in $<$ preserves strong consistency and every class type; merging all $\mathbf{U}$-classes into one $\mathbf{U}$-class preserves strong consistency and separation. Moreover, if $\Gamma$ is separated with cut $P < Q$, $C_U$ is a $\mathbf{U}$-class, and $C \in S$ has type $\gamma \in \{\mathbf{L}, \mathbf{R}, \mathbf{S}\}$, then moving all vertices of $C_U$ into $C$ and placing them immediately between $P$ and $Q$ ($P < C_U < Q$) — adjoining $C_U$ to the right end of $P$ when $\gamma = \mathbf{R}$, to the left end of $Q$ when $\gamma = \mathbf{L}$, or to either side of the cut when $\gamma = \mathbf{S}$ — preserves strong consistency, preserves separation, keeps $\tau(C \cup C_U) = \gamma$, and decreases the number of non-empty classes by $1$. *(Proof: Let $r < s < t$ with $rt \in E$ involve $v \in C_U$. If $v = s$, then $rv, vt \in E$ as $v$ is universal. If $v = r$ and $s \in C$, then $s > v > P \supseteq R_\Gamma(C)$, so $s \notin R_\Gamma(C)$ and hence $st \in E$. If $v = t$ and $s \in C$, then $s < v < Q \supseteq L_\Gamma(C)$, so $s \notin L_\Gamma(C)$ and hence $rs \in E$. Since $v$ is universal, $L(C \cup C_U) = L(C)$ and $R(C \cup C_U) = R(C)$; the new cut keeps $C \cup C_U \subseteq P'$ if $\gamma = \mathbf{R}$, $C \cup C_U \subseteq Q'$ if $\gamma = \mathbf{L}$, and $R(C \cup C_U) \subseteq P', L(C \cup C_U) \subseteq Q'$ if $\gamma = \mathbf{S}$.)*
2. *(Disjoint $(\mathbf{R}, \mathbf{L}) \to \mathbf{S}$ merge.)* Let $\Gamma = (S, <)$ be any strongly consistent solution of $G$ (not necessarily separated). If $C_a, C_b \in S$ satisfy $L_\Gamma(C_a) = \emptyset$, $R_\Gamma(C_b) = \emptyset$, and $\max(C_a) < \min(C_b)$, then replacing $C_a, C_b$ by $C_a \cup C_b$ preserves strong consistency and reduces the number of classes by $1$. *(Proof: For $r < s < t$ with $rt \in E$: if $r \in C_a, s \in C_b$, then $R_\Gamma(C_b) = \emptyset \implies st \in E$; if $s \in C_a, t \in C_b$, then $L_\Gamma(C_a) = \emptyset \implies rs \in E$.)*

### Canonical States and Reduction Map $\rho$

Define the set $\mathcal{K}$ of **canonical states** (where $t \ge 1$ denotes total class count):
$$\mathcal{K} \;:=\; \bigl\{\mathbf{X}(t) : t \ge 1\bigr\} \;\cup\; \bigl\{\mathbf{S}(t) : t \ge 1\bigr\} \;\cup\; \bigl\{\mathbf{U}(t) : t \ge 1\bigr\} \;\cup\; \bigl\{\mathbf{R}(d, t) : 1 \le d \le t\bigr\}.$$
Write $\mathrm{tot}(\cdot)$ for the $t$-coordinate of a state in $\mathcal{K}$. Define the **preorder $\preceq_{\mathrm{red}}$** ("dominates") on $\mathcal{K}$ by:
- $p \preceq_{\mathrm{red}} \mathbf{X}(t) \iff \mathrm{tot}(p) \le t$;
- $p \preceq_{\mathrm{red}} \mathbf{S}(t) \iff \mathrm{tot}(p) \le t - 1$, or ($\mathrm{tot}(p) = t$ and $p \in \{\mathbf{S}(t), \mathbf{U}(t)\} \cup \{\mathbf{R}(d, t) : d \ge 1\}$);
- $p \preceq_{\mathrm{red}} \mathbf{U}(t) \iff p = \mathbf{U}(t')$ with $t' \le t$;
- $p \preceq_{\mathrm{red}} \mathbf{R}(d, t) \iff$ ($p = \mathbf{R}(d', t')$ with $d' \ge d, t' \le t$) or ($d = 1$ and $p = \mathbf{U}(t')$ with $t' \le t$).

Direct inspection of the four cases confirms that $\preceq_{\mathrm{red}}$ is reflexive and transitive. Note that a separated solution $\Gamma$ of $G$ **realizes** a canonical state $p \in \mathcal{K}$ if:
- $p = \mathbf{X}(t)$: $\mathrm{tot}(\sigma(\Gamma)) \le t$;
- $p = \mathbf{S}(t)$: $\mathrm{tot}(\sigma(\Gamma)) \le t - 1$, or ($\mathrm{tot}(\sigma(\Gamma)) = t$ and $\Gamma$ has at least one class of type $\in \{\mathbf{U}, \mathbf{L}, \mathbf{R}, \mathbf{S}\}$);
- $p = \mathbf{U}(t)$: $\mathrm{tot}(\sigma(\Gamma)) \le t$ and $\Gamma$ has at least one $\mathbf{U}$-class;
- $p = \mathbf{R}(d, t)$: $\mathrm{tot}(\sigma(\Gamma)) \le t$ and $\Gamma$ has at least $d$ classes of type $\in \{\mathbf{U}, \mathbf{R}\}$ (or, equivalently by reversing $<$, at least $d$ classes of type $\in \{\mathbf{U}, \mathbf{L}\}$).

In particular, if $\Gamma$ realizes $p$ and $p \preceq_{\mathrm{red}} q$, then $\Gamma$ realizes $q$.

Define the **canonical reduction map** $\rho : \mathbb{Z}_{\ge 0}^5 \setminus \{(0,0,0,0,0)\} \to \mathcal{K}$ on any non-zero 5-type profile $p = (u, \ell, r, s, x)$ (size $t = u + \ell + r + s + x$) as follows: set $m := \min(\ell, r)$, $d := |\ell - r|$, $s' := s + m$, $u' := \min(u, 1)$, and $t' := (\ell + r + s + x) - m + u'$; if $u' = 1$ and $d + s' \ge 1$, update $u' \leftarrow 0$ and $t' \leftarrow t' - 1$. Then set
$$\rho(p) \;:=\; \begin{cases} \mathbf{U}(t') & \text{if } u' = 1, \\ \mathbf{R}(d, t') & \text{if } u' = 0,\; d \ge 1, \\ \mathbf{S}(t') & \text{if } u' = 0,\; d = 0,\; s' \ge 1, \\ \mathbf{X}(t') & \text{if } u' = 0,\; d = 0,\; s' = 0. \end{cases}$$
Notice that $\delta(p) := \mathbf{1}[\rho(p) \text{ has form } \mathbf{U}(\cdot)] = 1$ if and only if $u \ge 1$ and $\ell = r = s = 0$, and in **all** cases
$$t' \;=\; (t - u) - m + \delta(p). \tag{1}$$

---

## 2. Exact Join Propagation and Canonical Join Homomorphism

Define the symmetric compatibility relation $\mathcal{C} \subseteq \{\mathbf{0}, \mathbf{U}, \mathbf{L}, \mathbf{R}, \mathbf{S}, \mathbf{X}\}^2$ and merge operation $\oplus : \mathcal{C} \to \{\mathbf{0}, \mathbf{U}, \mathbf{L}, \mathbf{R}, \mathbf{S}, \mathbf{X}\}$ by:
- $(\mathbf{0}, \gamma), (\gamma, \mathbf{0}) \in \mathcal{C}$ with $\mathbf{0} \oplus \gamma = \gamma \oplus \mathbf{0} = \gamma$ (for all $\gamma$);
- $(\mathbf{U}, \gamma), (\gamma, \mathbf{U}) \in \mathcal{C}$ with $\mathbf{U} \oplus \gamma = \gamma \oplus \mathbf{U} = \gamma$ (for all $\gamma \in \{\mathbf{U}, \mathbf{L}, \mathbf{R}, \mathbf{S}\}$);
- $(\mathbf{L}, \mathbf{R}), (\mathbf{R}, \mathbf{L}) \in \mathcal{C}$ with $\mathbf{L} \oplus \mathbf{R} = \mathbf{R} \oplus \mathbf{L} = \mathbf{S}$.

No other pairs belong to $\mathcal{C}$.

**Lemma 1 (Exact Join Propagation — all $k \ge 1$).** *Let $G = G_1 \bowtie G_2$ be the complete join of two vertex-disjoint graphs $G_1, G_2$.*
1. *(Necessity.)* *For every strongly consistent $k$-class solution $\Gamma = ((C_1, \dots, C_k), <)$ of $G$, its restrictions $\Gamma_i := ((C_1 \cap V(G_i), \dots, C_k \cap V(G_i)), <|_{V(G_i)})$ ($i \in \{1, 2\}$) satisfy $(\tau_{\Gamma_1}(C_c \cap V(G_1)), \tau_{\Gamma_2}(C_c \cap V(G_2))) \in \mathcal{C}$ and $\tau_\Gamma(C_c) = \tau_{\Gamma_1}(C_c \cap V(G_1)) \oplus \tau_{\Gamma_2}(C_c \cap V(G_2))$ for all $c \in [k]$.*
2. *(Separated sufficiency.)* *Conversely, if $G_1, G_2$ admit separated strongly consistent $k$-class solutions $\Gamma_1 = ((C_1^1, \dots, C_k^1), <_1)$ and $\Gamma_2 = ((C_1^2, \dots, C_k^2), <_2)$ such that $(\alpha_c, \beta_c) := (\tau_{\Gamma_1}(C_c^1), \tau_{\Gamma_2}(C_c^2)) \in \mathcal{C}$ for every $c \in [k]$, then $G$ admits a separated strongly consistent $k$-class solution $\Gamma$ with $C_c = C_c^1 \cup C_c^2$ and $\tau_\Gamma(C_c) = \alpha_c \oplus \beta_c$ for all $c \in [k]$.*

*Proof.* Since every vertex of $G_1$ is adjacent to every vertex of $G_2$, we have $L_\Gamma(C_c) = L_{\Gamma_1}(C_c^1) \cup L_{\Gamma_2}(C_c^2)$ and $R_\Gamma(C_c) = R_{\Gamma_1}(C_c^1) \cup R_{\Gamma_2}(C_c^2)$.

*(1) Necessity.* Suppose $\alpha_c, \beta_c \neq \mathbf{0}$.
- If $\alpha_c = \mathbf{X}$, pick $y \in C_c^2$, $r \in R_{\Gamma_1}(C_c^1)$, and $\ell \in L_{\Gamma_1}(C_c^1)$ with $\ell \le r$, plus $w < \ell$ ($w\ell \notin E$) and $z > r$ ($rz \notin E$) in $G_1$. If $y < r$, then $y < r < z$ with $y, r \in C_c$, $yz \in E$, and $rz \notin E$ violates (i); if $y > r$, then $w < \ell < y$ with $\ell, y \in C_c$, $wy \in E$, and $w\ell \notin E$ violates (ii). By symmetry, $\beta_c \neq \mathbf{X}$.
- If $\alpha_c, \beta_c \in \{\mathbf{L}, \mathbf{S}\}$, pick $\ell_1 \in L_{\Gamma_1}(C_c^1)$ (with $w_1 < \ell_1$, $w_1 \ell_1 \notin E$) and $\ell_2 \in L_{\Gamma_2}(C_c^2)$ (with $w_2 < \ell_2$, $w_2 \ell_2 \notin E$). Then $\ell_1 < \ell_2$ violates (ii) on $(w_1, \ell_1, \ell_2)$ and $\ell_2 < \ell_1$ violates (ii) on $(w_2, \ell_2, \ell_1)$. Symmetrically $\alpha_c, \beta_c \in \{\mathbf{R}, \mathbf{S}\}$ violates (i).

Thus $(\alpha_c, \beta_c) \in \mathcal{C}$. The value $\tau_\Gamma(C_c) = \alpha_c \oplus \beta_c$ follows immediately from $L_\Gamma = L_{\Gamma_1} \cup L_{\Gamma_2}$ and $R_\Gamma = R_{\Gamma_1} \cup R_{\Gamma_2}$; for $(\alpha_c, \beta_c) = (\mathbf{R}, \mathbf{L})$, any $r \in R_{\Gamma_1}(C_c^1)$ (with $z > r$ in $G_1, rz \notin E$) and $\ell \in L_{\Gamma_2}(C_c^2)$ must satisfy $r < \ell$, else $\ell < r < z$ violates (i) as $\ell z \in E, rz \notin E$, hence $\max R_\Gamma < \min L_\Gamma$ gives $\mathbf{S}$.

*(2) Sufficiency.* Let $V(G_i) \setminus U(\Gamma_i) = P_i \sqcup Q_i$ ($P_i < Q_i$) be the separating cuts of $\Gamma_i$. Partition $U(\Gamma_1)$ into $U_{1\to R}$ (classes with $\beta_c = \mathbf{R}$), $U_{1\to L}$ ($\beta_c = \mathbf{L}$), and $U_{1\to M}$ ($\beta_c \in \{\mathbf{0}, \mathbf{U}, \mathbf{S}\}$); partition $U(\Gamma_2)$ analogously into $U_{2\to R}, U_{2\to L}, U_{2\to M}$ according to $\alpha_c$. Define the total order $<$ on $V(G_1) \cup V(G_2)$ by:
$$P_1 \;<\; P_2 \;<\; U_{1\to R} \;<\; U_{2\to R} \;<\; U_{1\to M} \;<\; U_{2\to M} \;<\; U_{1\to L} \;<\; U_{2\to L} \;<\; Q_2 \;<\; Q_1,$$
preserving $<_i$ inside $P_i$ and $Q_i$. Let $r < s < t$ with $rt \in E(G)$:
- All three in $G_i$: valid by Observation 1(1) and strong consistency of $\Gamma_i$.
- $r, t \in G_i$ and $s \in G_{3-i}$: both $rs, st \in E(G)$ are cross-edges.
- $r, s \in G_1, t \in G_2$: (i) holds as $st \in E(G)$. For (ii), if $s, t \in C_c$ and $s \in L_{\Gamma_1}(C_c^1) \subseteq Q_1$, then $\alpha_c \in \{\mathbf{L}, \mathbf{S}\}$ forces $\beta_c \in \{\mathbf{U}, \mathbf{R}\}$, so $t \in C_c^2 \subseteq P_2 \cup U_{2\to M} \cup U_{2\to L} < Q_1$, contradicting $s < t$.
- $r \in G_1, s, t \in G_2$: (ii) holds as $rs \in E(G)$. For (i), if $r, s \in C_c$ and $s \in R_{\Gamma_2}(C_c^2) \subseteq P_2$, then $\beta_c \in \{\mathbf{R}, \mathbf{S}\}$ forces $\alpha_c \in \{\mathbf{U}, \mathbf{L}\}$, so $r \in C_c^1 \subseteq U_{1\to R} \cup U_{1\to M} \cup Q_1 > P_2$ (using $C_c^1 \subseteq Q_1$ when $\alpha_c = \mathbf{L}$), contradicting $r < s$.
- $r, s \in G_2, t \in G_1$: (i) holds as $st \in E(G)$. For (ii), if $s, t \in C_c$ and $s \in L_{\Gamma_2}(C_c^2) \subseteq Q_2$, then $\beta_c \in \{\mathbf{L}, \mathbf{S}\}$ forces $\alpha_c \in \{\mathbf{U}, \mathbf{R}\}$, so $t \in C_c^1 \subseteq P_1 \cup U_{1\to L} \cup U_{1\to M} < Q_2$ (using $C_c^1 \subseteq P_1$ when $\alpha_c = \mathbf{R}$), contradicting $s < t$.
- $r \in G_2, s, t \in G_1$: (ii) holds as $rs \in E(G)$. For (i), if $r, s \in C_c$ and $s \in R_{\Gamma_1}(C_c^1) \subseteq P_1$, then $\alpha_c \in \{\mathbf{R}, \mathbf{S}\}$ forces $\beta_c \in \{\mathbf{U}, \mathbf{L}\}$, so $r \in C_c^2 \subseteq U_{2\to R} \cup U_{2\to M} \cup Q_2 > P_1$, contradicting $r < s$.

By part (1), $\tau_\Gamma(C_c) = \alpha_c \oplus \beta_c$. Cutting between $U_{2\to M}$ and $U_{1\to L}$ defines $P := (P_1 \cup P_2 \cup U_{1\to R} \cup U_{2\to R} \cup U_{1\to M} \cup U_{2\to M}) \setminus U(\Gamma)$ and $Q := U_{1\to L} \cup U_{2\to L} \cup Q_2 \cup Q_1$: every $\mathbf{R}$-class $C_c$ has $(\alpha_c, \beta_c) \in \{(\mathbf{R}, \mathbf{0}), (\mathbf{0}, \mathbf{R}), (\mathbf{R}, \mathbf{U}), (\mathbf{U}, \mathbf{R})\}$ so $C_c \subseteq P_1 \cup P_2 \cup U_{1\to R} \cup U_{2\to R} \subseteq P$; every $\mathbf{L}$-class $C_c$ has $(\alpha_c, \beta_c) \in \{(\mathbf{L}, \mathbf{0}), (\mathbf{0}, \mathbf{L}), (\mathbf{L}, \mathbf{U}), (\mathbf{U}, \mathbf{L})\}$ so $C_c \subseteq U_{1\to L} \cup U_{2\to L} \cup Q_2 \cup Q_1 = Q$; and every $\mathbf{S}$-class $C_c$ has $R_\Gamma(C_c) \subseteq P_1 \cup P_2 \subseteq P$ and $L_\Gamma(C_c) \subseteq Q_2 \cup Q_1 \subseteq Q$. Thus $\Gamma$ is separated. $\square$

### The $(n_v + 3)$-Entry DP Table and Canonical `Join`

For a node $v$ of a cotree with $n_v := |V(G_v)|$ leaves, a **DP table** $T(v) = (U_v, S_v, X_v, R_v[1 \dots n_v])$ stores integers in $\mathbb{Z}_{\ge 1} \cup \{\infty\}$ representing canonical states $\mathbf{U}(U_v)$, $\mathbf{S}(S_v)$, $\mathbf{X}(X_v)$, and $\mathbf{R}(d, R_v[d])$ ($1 \le d \le n_v$). **Normalizing** a table enforces the monotone closure under $\preceq_{\mathrm{red}}$:
$$R_v[1] \leftarrow \min(R_v[1], U_v); \qquad R_v[d] \leftarrow \min(R_v[d], R_v[d+1]) \;\; (d = n_v - 1, \dots, 1);$$
$$S_v \leftarrow \min(S_v, U_v, R_v[1]); \qquad X_v \leftarrow \min(X_v, S_v).$$
Note that $T(v)$ **dominates** a canonical state $q \in \mathcal{K}$ (written $T(v) \preceq_{\mathrm{red}} q$) iff:
- $q = \mathbf{X}(t)$: $X_v \le t$;
- $q = \mathbf{S}(t)$: $X_v \le t - 1$ or $S_v \le t$;
- $q = \mathbf{U}(t)$: $U_v \le t$;
- $q = \mathbf{R}(d, t)$: $d \le n_v$ and $R_v[d] \le t$.

Given two normalized tables $T_1 = (U_1, S_1, X_1, R_1[1 \dots n_1])$ and $T_2 = (U_2, S_2, X_2, R_2[1 \dots n_2])$, define $\mathrm{Join}(T_1, T_2)$ as the normalized table on $n := n_1 + n_2$ formed by taking the coordinatewise minimum over all rules below (with $\infty + c := \infty$):
1. $X_0 := X_1 + X_2$;
2. $U_0 := \min(U_1 + U_2 - 1,\; U_1 + X_2,\; X_1 + U_2)$;
3. $S_0 := \min\bigl(U_1 + S_2 - 1,\; S_1 + U_2 - 1,\; S_1 + X_2,\; X_1 + S_2,\; \min_{1 \le d \le \min(n_1, n_2)} (R_1[d] + R_2[d] - d)\bigr)$;
4. For $1 \le d_1 \le n_1$: $R_0[d_1] \leftarrow \min(R_0[d_1],\; R_1[d_1] + U_2 - 1,\; R_1[d_1] + X_2)$;
5. For $1 \le d_2 \le n_2$: $R_0[d_2] \leftarrow \min(R_0[d_2],\; U_1 + R_2[d_2] - 1,\; X_1 + R_2[d_2])$;
6. For $1 \le d_1 \le n_1$ and $1 \le d_2 \le n_2$:
   - *(Same side)* $R_0[d_1 + d_2] \leftarrow \min(R_0[d_1 + d_2],\; R_1[d_1] + R_2[d_2])$;
   - *(Opposite sides, $d_1 \neq d_2$)* $R_0[|d_1 - d_2|] \leftarrow \min(R_0[|d_1 - d_2|],\; R_1[d_1] + R_2[d_2] - \min(d_1, d_2))$.

Clearly $\mathrm{Join}(T_1, T_2)$ runs in $O(n_1 n_2)$ time and is entrywise monotone: if $T_1 \le T'_1$ and $T_2 \le T'_2$ componentwise, then $\mathrm{Join}(T_1, T_2) \le \mathrm{Join}(T'_1, T'_2)$.

**Lemma 2 (Soundness and Strengthened Completeness of $\mathrm{Join}$).**
1. *(Soundness.)* *If every finite entry of $T_i$ is realized by a separated strongly consistent solution of $G_i$ ($i \in \{1, 2\}$), then every finite entry of $T_0 := \mathrm{Join}(T_1, T_2)$ is realized by a separated strongly consistent solution of $G_1 \bowtie G_2$.*
2. *(Exact Join Homomorphism & Strengthened $R$-Bounds.)* *Suppose $T_1, T_2$ are normalized tables satisfying, for 5-type profiles $p_i = (u_i, \ell_i, r_i, s_i, x_i)$ of size $t_i$ and $m_i := \min(\ell_i, r_i)$ ($i \in \{1, 2\}$):*
   - **(IH1)** $T_i \preceq_{\mathrm{red}} \rho(p_i)$; and
   - **(IH2)** *for all $0 \le k \le m_i$ and $0 \le j \le u_i$: $R_i[r_i - k + j] \le t_i - (u_i - j) - k$ (whenever $r_i - k + j \ge 1$), and $R_i[\ell_i - k + j] \le t_i - (u_i - j) - k$ (whenever $\ell_i - k + j \ge 1$).*

   *Then for **every** 5-type profile $q = (u, \ell, r, s, x)$ (size $t$, $m_q := \min(\ell, r)$) obtainable from $(p_1, p_2)$ by a valid $\mathcal{C}$-pairing, $T_0 := \mathrm{Join}(T_1, T_2)$ satisfies both (IH1) and (IH2) for $q$.*

*Proof.*
**(1) Soundness.** Each rule of $\mathrm{Join}(T_1, T_2)$ corresponds directly to Lemma 1(2) applied to separated solutions of $G_1, G_2$ (reversing $<_2$ for opposite-side $\mathbf{R}/\mathbf{L}$ pairings so $\min(d_1, d_2)$ pairs of $(\mathbf{R}, \mathbf{L})$ merge into $\mathbf{S}$ and the remaining $|d_1 - d_2|$ stay one-sided; pairing a $\mathbf{U}$-class with $\mathbf{U}, \mathbf{S},$ or one of the $\mathbf{R}$-classes saves $1$ class; pairing any remaining classes with $\mathbf{0}$ preserves their types). Normalization preserves realizability since a separated solution realizing $p$ realizes every $q$ with $p \preceq_{\mathrm{red}} q$.

**(2) Homomorphism and Strengthened $R$-Bounds.** Let $q = (u, \ell, r, s, x)$ arise from $(p_1, p_2)$ via pairing counts $(m_{LR}, m_{RL}, a_1, a_2, a_U)$, where $m_{LR} \le \min(\ell_1, r_2)$ pairs $(\mathbf{L}, \mathbf{R})$, $m_{RL} \le \min(r_1, \ell_2)$ pairs $(\mathbf{R}, \mathbf{L})$, $a_1 \le \min(u_2, \ell_1 - m_{LR} + r_1 - m_{RL} + s_1)$ pairs $(\text{non-}\mathbf{U}, \mathbf{U})$, $a_2 \le \min(u_1, \ell_2 - m_{RL} + r_2 - m_{LR} + s_2)$ pairs $(\mathbf{U}, \text{non-}\mathbf{U})$, and $a_U \le \min(u_1 - a_2, u_2 - a_1)$ pairs $(\mathbf{U}, \mathbf{U})$. Thus:
$$\ell = (\ell_1 - m_{LR}) + (\ell_2 - m_{RL}), \qquad r = (r_1 - m_{RL}) + (r_2 - m_{LR}), \qquad s = s_1 + s_2 + m_{LR} + m_{RL}, \qquad x = x_1 + x_2,$$
and $u = u_1 + u_2 - a_1 - a_2 - a_U$. Observe two exact cancellation identities:
$$\ell - r \;=\; (\ell_1 - r_1) + (\ell_2 - r_2), \tag{2}$$
$$t - u \;=\; \ell + r + s + x \;=\; (t_1 - u_1) + (t_2 - u_2) - m_{LR} - m_{RL}. \tag{3}$$

Set $d_1 := |\ell_1 - r_1|$, $d_2 := |\ell_2 - r_2|$, and $d_q := |\ell - r|$. By (2), $d_q = d_1 + d_2$ if $(\ell_1 - r_1)(\ell_2 - r_2) \ge 0$ (set $m_{\mathrm{opp}} := 0$), and $d_q = |d_1 - d_2|$ otherwise (set $m_{\mathrm{opp}} := \min(d_1, d_2)$). In both cases $d_1 + d_2 - d_q = 2 m_{\mathrm{opp}}$. Using $2\min(A, B) = A + B - |A - B|$, we obtain:
$$2(m_q + m_{LR} + m_{RL}) = (\ell + r + 2m_{LR} + 2m_{RL}) - d_q = (\ell_1 + r_1) + (\ell_2 + r_2) - d_q = 2m_1 + 2m_2 + 2m_{\mathrm{opp}},$$
hence
$$m_q + m_{LR} + m_{RL} \;=\; m_1 + m_2 + m_{\mathrm{opp}}. \tag{4}$$

*Verification of (IH1) ($T_0 \preceq_{\mathrm{red}} \rho(q)$).* Let $t'_1, t'_2, t_q$ be the sizes of $\rho(p_1), \rho(p_2), \rho(q)$, respectively. Combining (1), (3), and (4) yields the exact size identity:
$$t_q \;=\; t'_1 + t'_2 - m_{\mathrm{opp}} + \delta(q) - \delta(p_1) - \delta(p_2). \tag{5}$$
Check all cases of $(\delta(p_1), \delta(p_2)) \in \{0, 1\}^2$:
- **$(0, 0)$:** If $\delta(q) = 1$, then $u \ge 1$ and $\ell = r = s = 0$, forcing $s_1 = s_2 = m_{LR} = m_{RL} = 0$ and hence $\ell_1 = r_1 = \ell_2 = r_2 = 0$; since $u \ge 1$, some $u_i \ge 1$, giving $\delta(p_i) = 1$, contradiction. Thus $\delta(q) = 0$ and $t_q = t'_1 + t'_2 - m_{\mathrm{opp}}$.
  - If $d_q \ge 1$: we have $R_i[d_i] \le t'_i$ when $d_i \ge 1$ and $X_i \le t'_i$ when $d_i = 0$ (by IH1). If $d_1, d_2 \ge 1$, Rule 6 (same side if $m_{\mathrm{opp}} = 0$, opposite sides if $m_{\mathrm{opp}} = \min(d_1, d_2)$) gives $R_0[d_q] \le t'_1 + t'_2 - m_{\mathrm{opp}} = t_q$; if $d_1 = 0$ (so $m_{\mathrm{opp}} = 0, d_2 = d_q$), Rule 5 gives $R_0[d_q] \le X_1 + R_2[d_2] \le t'_1 + t'_2 = t_q$ (and symmetrically if $d_2 = 0$).
  - If $d_q = 0$ and $s + m_q \ge 1$ ($\rho(q) = \mathbf{S}(t_q)$): if $m_{\mathrm{opp}} \ge 1$, then $d_1 = d_2 = m_{\mathrm{opp}} \ge 1$, so Rule 3 gives $S_0 \le R_1[d_1] + R_2[d_2] - d_1 \le t'_1 + t'_2 - m_{\mathrm{opp}} = t_q$. If $m_{\mathrm{opp}} = 0$, then $d_1 = d_2 = 0$ and (4) gives $s + m_q = (s_1 + m_1) + (s_2 + m_2) \ge 1$, so WLOG $s_1 + m_1 \ge 1$ ($\rho(p_1) = \mathbf{S}(t'_1)$); by IH1 either $X_1 \le t'_1 - 1$ (giving $X_0 \le X_1 + X_2 \le t'_1 + t'_2 - 1 = t_q - 1$, dominating $\mathbf{S}(t_q)$!) or $S_1 \le t'_1$ (giving $S_0 \le S_1 + X_2 \le t'_1 + t'_2 = t_q$).
  - If $d_q = s = m_q = 0$ ($\rho(q) = \mathbf{X}(t_q)$): $m_{\mathrm{opp}} = 0$ and Rule 1 gives $X_0 \le X_1 + X_2 \le t'_1 + t'_2 = t_q$.
- **$(1, 0)$ (and symmetrically $(0, 1)$):** Since $\delta(p_1) = 1$, we have $\ell_1 = r_1 = s_1 = 0$ ($d_1 = m_1 = m_{\mathrm{opp}} = 0$, $d_q = d_2$, and $U_1 \le t'_1$).
  - If $\rho(p_2) = \mathbf{X}(t'_2)$: then $\ell_2 = r_2 = s_2 = 0$, so $a_2 = 0$ and $u \ge u_1 \ge 1$, giving $\delta(q) = 1$, $t_q = t'_1 + t'_2$, and $\rho(q) = \mathbf{U}(t'_1 + t'_2)$; Rule 2 gives $U_0 \le U_1 + X_2 \le t_q$.
  - If $\rho(p_2) = \mathbf{S}(t'_2)$: then $d_2 = 0$ and $s_2 + m_2 \ge 1$, so $s + m_q \ge 1$, giving $\delta(q) = 0$, $t_q = t'_1 + t'_2 - 1$, and $\rho(q) = \mathbf{S}(t_q)$; by IH1 either $X_2 \le t'_2 - 1$ (so Rule 2 gives $U_0 \le U_1 + X_2 \le t'_1 + t'_2 - 1 = t_q$, dominating $\mathbf{S}(t_q)$!) or $S_2 \le t'_2$ (so Rule 3 gives $S_0 \le U_1 + S_2 - 1 \le t_q$).
  - If $\rho(p_2) = \mathbf{R}(d_2, t'_2)$: then $d_q = d_2 \ge 1$, $\delta(q) = 0$, $t_q = t'_1 + t'_2 - 1$; Rule 5 gives $R_0[d_q] \le U_1 + R_2[d_2] - 1 \le t_q$.
- **$(1, 1)$:** Here $\ell_1 = r_1 = s_1 = \ell_2 = r_2 = s_2 = 0$, so $d_q = s = m_q = m_{\mathrm{opp}} = 0$ and $u = u_1 + u_2 - a_U \ge 1$, giving $\delta(q) = 1$, $t_q = t'_1 + t'_2 - 1$, and $\rho(q) = \mathbf{U}(t_q)$; Rule 2 gives $U_0 \le U_1 + U_2 - 1 \le t_q$.

*Verification of (IH2).* Fix $0 \le k \le m_q$ and $0 \le j \le u$ with $r - k + j \ge 1$ (the $\ell - k + j$ bound follows symmetrically by swapping $\ell_i \leftrightarrow r_i$ in $p_1, p_2$). We must show $R_0[r - k + j] \le t - (u - j) - k = (t_1 - u_1) + (t_2 - u_2) - (m_{LR} + m_{RL} + k) + j$. Since $j \le u \le u_1 + u_2$, write $j = j_1 + j_2$ with $0 \le j_1 \le u_1$ and $0 \le j_2 \le u_2$. Set $K := m_{LR} + m_{RL} + k$. By (4), $K \le m_1 + m_2 + m_{\mathrm{opp}}$. Note that for each $i \in \{1, 2\}$, IH1 & IH2 give:
- if $a_i := r_i - \kappa_i + j_i \ge 1$ (for $0 \le \kappa_i \le m_i$), then $R_i[a_i] \le t_i - (u_i - j_i) - \kappa_i$;
- if $a_i = 0$ (which forces $\kappa_i = r_i = m_i$ and $j_i = 0$), then by (1) either $\delta(p_i) = 0$ and $X_i \le t'_i = t_i - u_i - m_i$, or $\delta(p_i) = 1$ and $U_i \le t'_i = t_i - u_i - m_i + 1$ (and combining $U_i$ with any $R_{3-i}[a_{3-i}]$ via Rule 4/5 subtracts $1$, again contributing $t_i - u_i - m_i$!).

We now split into two exhaustive cases on $K$:
- **Case A ($K \le m_1 + m_2$).** Write $K = \kappa_1 + \kappa_2$ with $0 \le \kappa_1 \le m_1$ and $0 \le \kappa_2 \le m_2$, and set $a_1 := r_1 - \kappa_1 + j_1 \ge 0$, $a_2 := r_2 - \kappa_2 + j_2 \ge 0$. Then $a_1 + a_2 = (r_1 + r_2) - K + (j_1 + j_2) = r - k + j \ge 1$.
  - If $a_1, a_2 \ge 1$: Rule 6 (same side) gives $R_0[a_1 + a_2] \le R_1[a_1] + R_2[a_2] \le (t_1 - u_1 + j_1 - \kappa_1) + (t_2 - u_2 + j_2 - \kappa_2) = t - (u - j) - k$.
  - If $a_1 = 0$ (so $a_2 = r - k + j \ge 1$, $\kappa_1 = m_1$, $j_1 = 0$): Rule 5 gives $R_0[a_2] \le \min(X_1, U_1 - 1) + R_2[a_2] \le (t_1 - u_1 - m_1) + (t_2 - u_2 + j_2 - \kappa_2) = t - (u - j) - k$. Symmetrically if $a_2 = 0$.
- **Case B ($K > m_1 + m_2$).** Set $c := K - (m_1 + m_2)$, so $1 \le c \le m_{\mathrm{opp}} = \min(d_1, d_2)$. Thus $(\ell_1 - r_1)$ and $(\ell_2 - r_2)$ have opposite signs; by symmetry between $G_1$ and $G_2$, assume $r_1 > \ell_1$ (so $m_1 = \ell_1$, $d_1 = r_1 - \ell_1 \ge c \ge 1$) and $\ell_2 > r_2$ (so $m_2 = r_2$, $d_2 = \ell_2 - r_2 \ge c \ge 1$). Observe that $r - k + j = (r_1 + r_2) - (m_1 + m_2 + c) + j_1 + j_2 = (d_1 + j_1) - c + j_2$, and note $a_1 := d_1 + j_1 \ge 1$ satisfies $R_1[a_1] \le t_1 - (u_1 - j_1) - m_1$ by IH2 (at $\kappa_1 = m_1$).
  - *Subcase B1 ($c > j_2$):* Set $b_2 := c - j_2 \in [1, c] \subseteq [1, d_2]$. By IH2 on $G_2$ (at $\kappa_2 = m_2$, $\ell$-side, $j_2' = 0$) and suffix-min of $R_2$, $R_2[b_2] \le R_2[d_2] \le t_2 - u_2 - m_2$. Since $a_1 = d_1 + j_1 \ge c > b_2$ (as $r - k + j = a_1 - b_2 \ge 1$), Rule 6 (opposite sides) gives:
    $$R_0[a_1 - b_2] \;\le\; R_1[a_1] + R_2[b_2] - b_2 \;\le\; (t_1 - u_1 + j_1 - m_1) + (t_2 - u_2 - m_2) - (c - j_2) \;=\; t - (u - j) - k.$$
  - *Subcase B2 ($c \le j_2$):* Set $b_2 := j_2 - c \in [0, u_2]$. If $b_2 \ge 1$, then IH2 on $G_2$ (at $\kappa_2 = m_2 = r_2$, $j_2' = b_2 \le u_2$) gives $R_2[b_2] \le t_2 - (u_2 - b_2) - m_2$, so Rule 6 (same side) gives $R_0[a_1 + b_2] \le R_1[a_1] + R_2[b_2] \le (t_1 - u_1 + j_1 - m_1) + (t_2 - u_2 + j_2 - c - m_2) = t - (u - j) - k$. If $b_2 = 0$ (so $j_2 = c \ge 1$, hence $u_2 \ge 1$ and $\delta(p_2) = 0$ since $\ell_2 > r_2 \ge 0$), IH1 gives $X_2 \le t'_2 = t_2 - u_2 - m_2$, so Rule 4 gives $R_0[a_1] \le R_1[a_1] + X_2 \le (t_1 - u_1 + j_1 - m_1) + (t_2 - u_2 - m_2) = t - (u - j) - k$.

This proves both (IH1) and (IH2) for $q$. $\square$

---

## 3. Exact Disjoint Union Operator and All-$k$ Wrapping Elimination

Let $G_v = H_1 \sqcup \dots \sqcup H_p$ ($p \ge 2$) be a disjoint union of connected cographs with child tables $T(w_i) = (U_i, S_i, X_i, R_i[1 \dots n_i])$ ($i \in [p]$, $n_v := \sum_{i=1}^p n_i$). Set $M_{\ne i} := \max_{q \neq i} X_q$ and $M_{\ne i, j} := \max_{q \notin \{i, j\}} X_q$ (with $\max_\emptyset := 0$). Define $\mathrm{Disj}(T(w_1), \dots, T(w_p))$ as the normalized table on $n_v$ given by:
- $U_0 := \infty$;
- $X_0 := \max_{i \in [p]} X_i$;
- For $1 \le r \le n_v$:
  $$R_0[r] \;:=\; \min_{i \in [p] :\; r \le n_i}\; \max\bigl(\, R_i[r],\; r + M_{\ne i} \,\bigr);$$
- $S_0 := \min_{i \neq j \in [p]}\; \max\bigl(\, R_i[1],\; R_j[1],\; 1 + M_{\ne i, j} \,\bigr)$.

**Lemma 3 (Soundness of $\mathrm{Disj}$).** *If every finite entry of each $T(w_i)$ is realized by a separated strongly consistent solution of $H_i$, then every finite entry of $T_0 := \mathrm{Disj}(T(w_1), \dots, T(w_p))$ is realized by a separated strongly consistent solution of $G_v = H_1 \sqcup \dots \sqcup H_p$.*

*Proof.* Placing components consecutively in $<$ automatically satisfies strong consistency because no edge connects distinct components.
- For $X_0$: choose $i^* \in [p]$ with $X_{i^*} = X_0$, place $H_{i^*}$ first followed by the remaining components in arbitrary order, and reuse the same $X_0$ classes across all components (each class $c \in [X_0]$ meets $H_{i^*}$, so any class meeting $\ge 2$ components after $H_{i^*}$ has a vertex in $L \cap R$ and type $\mathbf{X}$, while any class of type $\mathbf{R}$ or $\mathbf{S}$ has $R \subseteq V(H_{i^*})$ and $L \subseteq V(G_v) \setminus V(H_{i^*})$, so cutting immediately after $H_{i^*}$ separates the solution).
- For $R_0[r] = \max(R_i[r], r + M_{\ne i}) < \infty$: take a separated solution $\Gamma_i$ of $H_i$ realizing $\mathbf{R}(r, R_i[r])$ (so $\Gamma_i$ uses $t_i \le R_i[r]$ classes, at least $r$ of which have type $\in \{\mathbf{U}, \mathbf{R}\}$ in $H_i$), and for each $q \neq i$ take a solution $\Gamma_q$ of $H_q$ using $X_q \le M_{\ne i}$ classes. Place $\Gamma_i$ strictly before all $\Gamma_q$ ($q \neq i$). Assign $r$ of the $\mathbf{U}/\mathbf{R}$-classes of $\Gamma_i$ exclusively to $H_i$ (they have $L = \emptyset$ and non-neighbors in $H_q > H_i$, hence type $\mathbf{R}$ in $G_v$), and assign the remaining $t_i - r$ classes of $\Gamma_i$ and all $X_q$ classes of each $\Gamma_q$ ($q \neq i$) into $x := \max(t_i - r, M_{\ne i})$ remaining classes. Total classes $= r + x \le \max(R_i[r], r + M_{\ne i}) = R_0[r]$, separated by cutting immediately after $H_i$.
- For $S_0 = \max(R_i[1], R_j[1], 1 + M_{\ne i, j}) < \infty$: take separated solutions $\Gamma_i$ of $H_i$ (realizing $\mathbf{R}(1, R_i[1])$), $\Gamma_j^{\mathrm{rev}}$ of $H_j$ (reversed from $\mathbf{R}(1, R_j[1])$, so it has a class of type $\in \{\mathbf{U}, \mathbf{L}\}$ in $H_j$), and $\Gamma_q$ of $H_q$ ($q \notin \{i, j\}$, size $X_q \le M_{\ne i, j}$). Place $\Gamma_i < (\text{all } \Gamma_q) < \Gamma_j^{\mathrm{rev}}$. Merge one $\mathbf{U}/\mathbf{R}$-class of $\Gamma_i$ with one $\mathbf{U}/\mathbf{L}$-class of $\Gamma_j^{\mathrm{rev}}$ into a single class (which has $R \subseteq V(H_i) < V(H_j) \supseteq L$, hence type $\mathbf{S}$ in $G_v$), and pack the remaining classes of $\Gamma_i, \Gamma_j^{\mathrm{rev}}$ and all classes of $\Gamma_q$ ($q \notin \{i, j\}$) into $x := \max(R_i[1] - 1, R_j[1] - 1, M_{\ne i, j})$ other classes. Total classes $= 1 + x = S_0$, separated by cutting immediately after $H_i$.

In all three constructions, cutting immediately after the first component $H_{i^*}$ (or $H_i$) gives $P = V(H_{\mathrm{first}})$ and $Q = V(G_v) \setminus P$: because $p \ge 2$, every vertex in $P$ has a right non-neighbor in $Q$ and every vertex in $Q$ has a left non-neighbor in $P$, so every $\mathbf{R}$-class satisfies $C = R_\Gamma(C) \subseteq P$, every $\mathbf{L}$-class satisfies $C = L_\Gamma(C) \subseteq Q$, and every $\mathbf{S}$-class satisfies $R_\Gamma(C) \subseteq P, L_\Gamma(C) \subseteq Q$. Normalization preserves realizability as before. $\square$

### General-$k$ Single-Component Wrapping Elimination

**Lemma 4 (All-$k$ Single-Component Wrapping Elimination for $d = 0$).** *Let $G = H_1 \sqcup \dots \sqcup H_p$ ($p \ge 2$) be a disjoint union of connected cographs, and suppose that for every cograph $G'$ with $|V(G')| < |V(G)|$, the bottom-up DP table $T(G')$ satisfies (IH1) and (IH2) for every strongly consistent solution of $G'$. Suppose $G$ admits a strongly consistent $t$-class solution $\Gamma = ((C_1, \dots, C_t), <)$ whose profile is $(0, 0, 0, s, x)$ ($s \ge 1$, $t = s + x$) and such that all vertices of $R_{\mathrm{all}} \cup L_{\mathrm{all}}$ lie in a single connected component $H_i$, where $R_{\mathrm{all}} := \bigcup_{c \in S_{\mathrm{cls}}} R_\Gamma(C_c)$ and $L_{\mathrm{all}} := \bigcup_{c \in S_{\mathrm{cls}}} L_\Gamma(C_c)$. Then:*
1. *For every $q \neq i$, $X_q \le x \le t - 1$; and*
2. *The DP table $T(H_i)$ satisfies either $X_i \le t - 1$ or $R_i[1] \le t$.*

*Proof.* Set $H_{\ne i} := \bigcup_{q \neq i} V(H_q) \neq \emptyset$. Every $v \in R_{\mathrm{all}}$ has no non-neighbor to its left in $G$, so $R_{\mathrm{all}} < H_{\ne i}$; symmetrically $H_{\ne i} < L_{\mathrm{all}}$. For any $c \in S_{\mathrm{cls}}$, every $z \in H_{\ne i}$ has non-neighbors $r \in R_\Gamma(C_c)$ and $\ell \in L_\Gamma(C_c)$ with $r < z < \ell$, so $z \notin C_c$ (else $z \in R_\Gamma(C_c) \cap L_\Gamma(C_c)$, contradicting $\tau_\Gamma(C_c) = \mathbf{S}$). Hence $H_{\ne i} \subseteq \bigcup_{c \in X} C_c$, where $X := [t] \setminus S_{\mathrm{cls}}$ has size $x = t - s \le t - 1$. For every $q \neq i$, $\Gamma|_{H_q}$ uses at most $x$ classes, so by the hypothesis on smaller cographs, $X_q \le x \le t - 1$, proving (1).

For (2), let $X_{\mathrm{used}} := \{c \in X : C_c \cap H_{\ne i} \neq \emptyset\} \neq \emptyset$.
- **Subcase A ($V(H_i) \cap C_c = \emptyset$ for all $c \in X_{\mathrm{used}}$).** Then $\Gamma|_{H_i}$ uses at most $t - |X_{\mathrm{used}}| \le t - 1$ classes, so by the hypothesis on $H_i$, $X_i \le t - 1$.
- **Subcase B (There exists $c_0 \in X_{\mathrm{used}}$ with $V(H_i) \cap C_{c_0} \neq \emptyset$).** Pick $z \in H_{\ne i} \cap C_{c_0}$, and partition $V(H_i) = P \sqcup Q$ with $P := \{v \in V(H_i) : v < z\}$ and $Q := \{v \in V(H_i) : z < v\}$. Notice $R_{\mathrm{all}} \subseteq P$ and $L_{\mathrm{all}} \subseteq Q$, so both $P$ and $Q$ are nonempty, and for every $c \in S_{\mathrm{cls}}$, $L_{\Gamma|_{H_i}}(P \cap C_c) = \emptyset$ and $R_{\Gamma|_{H_i}}(Q \cap C_c) = \emptyset$.

  By strong consistency of $\Gamma$ across $z \in C_{c_0}$:
  - for any $v \in P \cap C_{c_0}$ and $u \in Q$: $v < z < u$ with $v, z \in C_{c_0}$ and $zu \notin E \implies vu \notin E$ by (i);
  - for any $u \in Q \cap C_{c_0}$ and $v \in P$: $v < z < u$ with $z, u \in C_{c_0}$ and $vz \notin E \implies vu \notin E$ by (ii).

  Since $H_i$ is a connected cograph with $|V(H_i)| \ge 2$, write its complete-join decomposition as $H_i = A_1 \bowtie \dots \bowtie A_\tau$ ($\tau \ge 2$). If both $P \cap C_{c_0} \neq \emptyset$ and $Q \cap C_{c_0} \neq \emptyset$, pick $v \in P \cap C_{c_0}$ and $u \in Q \cap C_{c_0}$: since $vu \notin E$, they lie in the same factor $A_q$; every vertex of $Q$ is non-adjacent to $v$ so $Q \subseteq A_q$, and every vertex of $P$ is non-adjacent to $u$ so $P \subseteq A_q$, giving $V(H_i) \subseteq A_q$, contradicting $\tau \ge 2$.

  Thus exactly one of $P \cap C_{c_0}, Q \cap C_{c_0}$ is nonempty. Because the hypothesis on $\Gamma$ is completely symmetric under reversing $<$, assume without loss of generality that $P \cap C_{c_0} \neq \emptyset$ and $Q \cap C_{c_0} = \emptyset$. Since $P \cap C_{c_0}$ has no edges to $Q \neq \emptyset$, all of $(P \cap C_{c_0}) \cup Q$ lies inside a single join factor $A_q$ of $H_i$. Set $B := V(H_i) \setminus A_q \neq \emptyset$; then $H_i = A_q \bowtie B$ with $B \subseteq P \setminus C_{c_0}$, $|V(A_q)| < |V(H_i)|$, and $|V(B)| < |V(H_i)|$.

  If some class of $[t]$ is empty in $H_i$, then $\Gamma|_{H_i}$ uses at most $t - 1$ classes, so $X_i \le t - 1$ immediately. Likewise, if $\Gamma|_{H_i}$ has at least one class of type $\in \{\mathbf{U}, \mathbf{L}, \mathbf{R}\}$ in $H_i$, then by (IH2) on $H_i$ (at $k = 0, j = u_i$), $R_i[1] \le t$, and we are done. Assume therefore that every class of $[t]$ is nonempty in $H_i$ and has type $\mathbf{S}$ or $\mathbf{X}$ in $H_i$, partitioning $[t] = S_H \sqcup X_H$ where $S_H := \{c \in [t] : \tau_{\Gamma|_{H_i}}(C_c \cap H_i) = \mathbf{S}\} \supseteq S_{\mathrm{cls}}$ and $X_H := \{c \in [t] : \tau_{\Gamma|_{H_i}}(C_c \cap H_i) = \mathbf{X}\}$. Let $\alpha_c := \tau_{\Gamma|_{A_q}}(C_c \cap A_q)$ and $\beta_c := \tau_{\Gamma|_B}(C_c \cap B)$ for each $c \in [t]$; by Lemma 1(1), $(\alpha_c, \beta_c) \in \mathcal{C}$ and $\alpha_c \oplus \beta_c \in \{\mathbf{S}, \mathbf{X}\}$.
  - For $c_0$: since $B \subseteq P \setminus C_{c_0}$, we have $\beta_{c_0} = \mathbf{0}$, so $C_{c_0} \cap A_q = P \cap C_{c_0} \neq \emptyset$. Every vertex of $P \cap C_{c_0}$ is non-adjacent to $Q \subseteq A_q$ with $P < Q$, so $R_{\Gamma|_{A_q}}(C_{c_0} \cap A_q) = C_{c_0} \cap A_q$; hence $\alpha_{c_0} \in \{\mathbf{R}, \mathbf{X}\}$. Since $\alpha_{c_0} = \mathbf{R}$ would give $\alpha_{c_0} \oplus \mathbf{0} = \mathbf{R}$ (already handled), we must have **$\alpha_{c_0} = \mathbf{X}$** (so $c_0 \in X_H$).
  - For every $c \in X_H$: $\alpha_c \oplus \beta_c = \mathbf{X}$ forces $\{\alpha_c, \beta_c\} = \{\mathbf{0}, \mathbf{X}\}$.
  - For every $c \in S_H$: $\alpha_c \oplus \beta_c = \mathbf{S}$ partitions $S_H$ into four disjoint sets:
    - $R_A := \{c \in S_H : (\alpha_c, \beta_c) = (\mathbf{R}, \mathbf{L})\}$,
    - $L_A := \{c \in S_H : (\alpha_c, \beta_c) = (\mathbf{L}, \mathbf{R})\}$,
    - $S_A := \{c \in S_H : \alpha_c = \mathbf{S},\; \beta_c \in \{\mathbf{0}, \mathbf{U}\}\}$,
    - $S_B := \{c \in S_H : \alpha_c = \mathbf{0},\; \beta_c = \mathbf{S}\}$ (since $A_q$ is disconnected, it has no $\mathbf{U}$-classes).
  - Furthermore, for every $c \in S_{\mathrm{cls}} \subseteq S_H$: $C_c \cap Q \neq \emptyset$ lies in $A_q$ and is non-adjacent to $P \cap C_{c_0} \subseteq A_q$ with $P < Q$, so $L_{\Gamma|_{A_q}}(C_c \cap A_q) \neq \emptyset$, forcing $\alpha_c \in \{\mathbf{L}, \mathbf{S}\}$. Thus **$S_{\mathrm{cls}} \subseteq L_A \cup S_A$**, so $L_A \cup S_A \neq \emptyset$.

  Let $D_1, \dots, D_m$ ($m \ge 2$) be the connected components of $A_q$ ($m \ge 2$ since $P \cap C_{c_0}$ and $Q$ are nonempty with no edges between them). Because $P \cap C_{c_0}$ has no edges to $Q$, every component $D_j$ meeting $Q$ satisfies **$D_j \cap C_{c_0} = \emptyset$**. Every vertex in $L_{\mathrm{all}}(A_q) := \bigcup_{c \in L_A \cup S_A} L_{\Gamma|_{A_q}}(C_c \cap A_q)$ has no right non-neighbor in $A_q$, so all of $L_{\mathrm{all}}(A_q)$ lies in a single component $D_b$ (which meets $Q$ because $S_{\mathrm{cls}} \subseteq L_A \cup S_A$ has $C_c \cap Q \neq \emptyset$), whence **$D_b \cap C_{c_0} = \emptyset$**. Similarly, $R_{\mathrm{all}}(A_q) := \bigcup_{c \in R_A \cup S_A} R_{\Gamma|_{A_q}}(C_c \cap A_q)$ lies in at most one component $D_a$ of $A_q$.

  We consider the two exhaustive possibilities for $D_a$ vs. $D_b$:
  - **Case B1 ($R_A \cup S_A = \emptyset$, or $D_a \neq D_b$).** Pick any $c^* \in S_{\mathrm{cls}} \subseteq L_A \cup S_A$. Form a new strongly consistent solution $\Gamma_A^{\mathrm{new}}$ of $A_q$ by placing the components of $A_q$ consecutively with $D_a$ (if $R_A \cup S_A \neq \emptyset$) first, all $D_j$ ($j \notin \{a, b\}$) in the middle, and $D_b$ last (preserving $\Gamma|_{D_j}$ inside each component); inside $D_b$, since $D_b \cap C_{c_0} = \emptyset$, **relabel every vertex of $C_{c^*} \cap D_b$ from class $c^*$ to class $c_0$**.
    - Because components of $A_q$ are consecutive and inside $D_b$ class $c_0$ was empty, $\Gamma_A^{\mathrm{new}}$ is strongly consistent on $A_q$.
    - Inspect the new types $\alpha_c^{\mathrm{new}}$ in $A_q$:
      - Every $c \in R_A \cup (L_A \setminus \{c^*\}) \cup (S_A \setminus \{c^*\})$ retains its exact type $\alpha_c$ (since $D_a$ is placed first and $D_b$ last, with $R_A \subseteq D_a$, $L_A \setminus \{c^*\} \subseteq D_b$, and every $c \in S_A \setminus \{c^*\}$ having $R$-vertices in $D_a$ and $L$-vertices in $D_b$).
      - Every $c \in S_B \cup \{c \in X_H : \alpha_c = \mathbf{0}\}$ remains empty in $A_q$ ($\alpha_c^{\mathrm{new}} = \mathbf{0}$), while every $c \in X_A \setminus \{c_0\}$ (where $X_A := \{c \in X_H : \alpha_c = \mathbf{X}\}$) has $\beta_c = \mathbf{0}$, so $(\alpha_c^{\mathrm{new}}, \mathbf{0}) \in \mathcal{C}$ remains a valid $\mathcal{C}$-pair with $\alpha_c^{\mathrm{new}} \oplus \mathbf{0} = \alpha_c^{\mathrm{new}}$ regardless of whether reordering components improves $\alpha_c^{\mathrm{new}}$ from $\mathbf{X}$ to $\mathbf{R}, \mathbf{L},$ or $\mathbf{S}$!
      - Class $c_0$ meets both $P \cap C_{c_0} \subseteq \bigcup_{j \neq b} D_j$ and $D_b$, and has $\beta_{c_0} = \mathbf{0}$, so $(\alpha_{c_0}^{\mathrm{new}}, \mathbf{0}) \in \mathcal{C}$ remains valid.
      - For $c^*$: if $c^* \in L_A$, then $C_{c^*} \cap A_q \subseteq D_b$ is now empty, so $\alpha_{c^*}^{\mathrm{new}} = \mathbf{0}$ and $\alpha_{c^*}^{\mathrm{new}} \oplus \beta_{c^*} = \mathbf{0} \oplus \mathbf{R} = \mathbf{R}$; if $c^* \in S_A$, then $C_{c^*} \cap A_q$ now lies solely in $D_a$ (far left, with $L = \emptyset$ and non-neighbors in $D_b > D_a$), so $\alpha_{c^*}^{\mathrm{new}} = \mathbf{R}$ and $\alpha_{c^*}^{\mathrm{new}} \oplus \beta_{c^*} = \mathbf{R} \oplus \beta_{c^*} = \mathbf{R}$ (as $\beta_{c^*} \in \{\mathbf{0}, \mathbf{U}\}$).
    - Thus the pair $(\sigma(\Gamma_A^{\mathrm{new}}), \sigma(\Gamma|_B))$ admits a valid $\mathcal{C}$-pairing whose merged profile $q_{\mathrm{new}}$ has total size $t_{\mathrm{new}} = t$, $r_{\mathrm{new}} \ge 1$ (since class $c^*$ has type $\mathbf{R}$), and $u_{\mathrm{new}} = 0$ (since $A_q$ is disconnected and every $\mathbf{U}$-class of $B$ pairs with $S_A$ or becomes $\mathbf{R}$ with $c^*$). By the hypothesis on smaller cographs $A_q, B$ and **Lemma 2(2)'s (IH2)** (at $k = 0, j = 0$) together with suffix-minimization of $R_i$, $T(H_i) = \mathrm{Join}(T(A_q), T(B))$ satisfies $R_i[1] \le R_i[r_{\mathrm{new}}] \le t$.
  - **Case B2 ($R_A \cup S_A \neq \emptyset$ and $D_a = D_b$).** Let $X_A := \{c \in X_H : \alpha_c = \mathbf{X}\} \ni c_0$, $u_B := |\{c \in S_A : \beta_c = \mathbf{U}\}|$, $s_B := |S_B|$, and $x_B := |\{c \in X_H : \beta_c = \mathbf{X}\}|$. The non-empty class counts of $\Gamma|_{A_q}$ and $\Gamma|_B$ are
    $$t_A := |R_A| + |L_A| + |S_A| + |X_A|, \qquad t_B := |R_A| + |L_A| + u_B + s_B + x_B,$$
    and since the classes meeting both $A_q$ and $B$ are precisely $R_A$, $L_A$, and the $u_B$ classes of $S_A$ with $\beta_c = \mathbf{U}$, we have
    $$t \;=\; t_A + t_B - |R_A| - |L_A| - u_B. \tag{6}$$
    Set $m_A := \min(|R_A|, |L_A|)$ and $d_A := ||R_A| - |L_A||$, so $2m_A + d_A = |R_A| + |L_A|$. Because $D_a = D_b$ contains both $R_{\mathrm{all}}(A_q) \neq \emptyset$ and $L_{\mathrm{all}}(A_q) \neq \emptyset$, we have $|R_A| + |S_A| \ge 1$ and $|L_A| + |S_A| \ge 1$, hence $|S_A| + m_A \ge 1$. Moreover, every component $D_j$ ($j \neq b$) lies strictly between $R_{\mathrm{all}}(A_q)$ and $L_{\mathrm{all}}(A_q)$ in $A_q$ and therefore uses only classes in $X_A$, giving
    $$X(D_j) \;\le\; |X_A| \;=\; (t_A - m_A) - d_A - (|S_A| + m_A) \;\le\; (t_A - m_A) - d_A - 1 \qquad (\forall\, j \neq b).$$
    Meanwhile, every $c \in R_A$ lies strictly left of $D_j$ ($j \neq b$) and every $c' \in L_A$ lies strictly right of $D_j$, so applying Observation 1(2) $m_A$ times to $\Gamma|_{A_q}$ merges $m_A$ disjoint pairs from $R_A \times L_A$ into $m_A$ new $\mathbf{S}$-classes, giving a strongly consistent $(t_A - m_A)$-class solution $\Gamma_A'$ of $A_q$ with $d_A$ one-sided classes (all $\mathbf{R}$ or all $\mathbf{L}$) and $D_b \cap C_{c_0} = \emptyset$. Restricting $\Gamma_A'$ to $D_b$ drops $c_0$, yielding a strongly consistent solution of $D_b$ of size $\le t_A - m_A - 1$ with at least $d_A$ classes of type $\in \{\mathbf{U}, \mathbf{R}\}$ (or $\in \{\mathbf{U}, \mathbf{L}\}$).
    - *Subcase $d_A = 0$ (so $|R_A| = |L_A| = m_A$):* By the hypothesis on $D_b$, $X(D_b) \le t_A - m_A - 1$, and $X(D_j) \le t_A - m_A - 1$ for all $j \neq b$, so in $T(A_q) = \mathrm{Disj}(T(D_1), \dots, T(D_m))$, $X(A_q) \le t_A - m_A - 1$. In $B$, $\sigma(\Gamma|_B)$ has $\ell_B = r_B = m_A$, $s_B$ $\mathbf{S}$-classes, and $u_B$ $\mathbf{U}$-classes.
      - If $u_B \ge 1$ and $m_A = s_B = 0$: then $\rho(\sigma(\Gamma|_B)) = \mathbf{U}(t_B - u_B + 1)$, so $U(B) \le t_B - u_B + 1$, and Rule 2 of $\mathrm{Join}(T(A_q), T(B))$ gives $U_i \le (t_A - 1) + (t_B - u_B + 1) = t_A + t_B - u_B = t$, whence normalization gives $R_i[1] \le U_i \le t$.
      - Otherwise ($\delta(\sigma(\Gamma|_B)) = 0$): by (1) and (IH1) on $B$, $X(B) \le t_B - u_B - m_A$, so Rule 1 of $\mathrm{Join}(T(A_q), T(B))$ gives $X_i \le (t_A - m_A - 1) + (t_B - u_B - m_A) = t_A + t_B - 2m_A - u_B - 1 = t - 1$ by (6).
    - *Subcase $d_A \ge 1$:* By (IH2) on $D_b$ (at $k = 0, j = u_{D_b}$), $R(D_b)[d_A] \le t_A - m_A - 1$, so $\mathrm{Disj}$ for $A_q$ yields
      $$R(A_q)[d_A] \;\le\; \max\bigl(\, R(D_b)[d_A],\; d_A + \max_{j \neq b} X(D_j) \,\bigr) \;\le\; t_A - m_A - 1.$$
      In $B$, $\sigma(\Gamma|_B)$ has $\min(\ell_B, r_B) = m_A$ and $|\ell_B - r_B| = d_A \ge 1$, so by (IH2) on $B$ (at $k = m_A, j = 0$), $R(B)[d_A] \le t_B - u_B - m_A$. Combining $R(A_q)[d_A]$ and $R(B)[d_A]$ via Rule 3 of $\mathrm{Join}(T(A_q), T(B))$ (opposite sides at $d = d_A$) yields
      $$X_i \;\le\; S_i \;\le\; (t_A - m_A - 1) + (t_B - u_B - m_A) - d_A \;=\; t_A + t_B - (2m_A + d_A) - u_B - 1 \;=\; t - 1$$
      by (6).

In every case, $X_i \le t - 1$ or $R_i[1] \le t$. $\square$

---

## 4. Proof of Theorem 1 (Exact $O(n^2)$-Time Algorithm & Certificate Reconstruction)

Given an $n$-vertex cograph $G = (V, E)$, build its canonical cotree $T$ in $O(n + m)$ time (Corneil, Perl, & Stewart 1985), contracting adjacent same-type internal nodes so every internal node is either `join` or `disj` (with $\ge 2$ children) and every leaf is $K_1$. Compute the normalized table $T(v) = (U_v, S_v, X_v, R_v[1 \dots n_v])$ bottom-up:
- **Leaf $v$ ($K_1$):** $U_v = 1$, $S_v = 1$, $X_v = 1$, $R_v[1] = 1$.
- **`join` node $v$ (children $w_1, \dots, w_\tau$):** initialize $T_{\mathrm{cur}} := T(w_1)$, and for $j = 2, \dots, \tau$ set $T_{\mathrm{cur}} := \mathrm{Join}(T_{\mathrm{cur}}, T(w_j))$; output $T(v) := T_{\mathrm{cur}}$.
- **`disj` node $v$ (children $w_1, \dots, w_p$):** output $T(v) := \mathrm{Disj}(T(w_1), \dots, T(w_p))$.

Output $X_{\mathrm{root}(T)}$.

**Claim (Exactness).** *For every node $v$ of $T$:*
1. *(Soundness.)* *Every finite entry of $T(v)$ is realized by a separated strongly consistent solution of $G_v$.*
2. *(Completeness.)* *For every strongly consistent solution $\Gamma$ of $G_v$ (not assumed separated) with 5-type profile $\sigma(\Gamma) = (u, \ell, r, s, x)$ (size $t$, $m := \min(\ell, r)$), $T(v)$ satisfies (IH1) ($T(v) \preceq_{\mathrm{red}} \rho(\sigma(\Gamma))$) and (IH2) (for all $0 \le k \le m, 0 \le j \le u$: $R_v[r - k + j] \le t - (u - j) - k$ whenever $r - k + j \ge 1$, and $R_v[\ell - k + j] \le t - (u - j) - k$ whenever $\ell - k + j \ge 1$).*

In particular, $\mathrm{pthin}(G) = X_{\mathrm{root}(T)}$.

*Proof by strong induction on $|V(G_v)|$.*
- **Leaf ($K_1$):** Immediate; the unique $1$-class solution has profile $(1, 0, 0, 0, 0)$ and satisfies (IH1)–(IH2).
- **`join` node $v$ ($G_v = G_{w_1} \bowtie \dots \bowtie G_{w_\tau}$):** Soundness follows by induction on $j = 2, \dots, \tau$ via Lemma 2(1). For Completeness, let $\Gamma$ be any strongly consistent solution of $G_v$. For each $j \in [\tau]$, set $G^{(j)} := G_{w_1} \bowtie \dots \bowtie G_{w_j}$ and $\Gamma^{(j)} := \Gamma|_{G^{(j)}}$. By IH on $w_1, \dots, w_\tau$, each $T(w_j)$ satisfies (IH1)–(IH2) for $\sigma(\Gamma|_{G_{w_j}})$. Folding $j = 2, \dots, \tau$ via Lemma 1(1) and Lemma 2(2) shows that $T_{\mathrm{cur}}$ satisfies (IH1)–(IH2) for $\sigma(\Gamma^{(j)})$ at every step, and hence $T(v)$ satisfies (IH1)–(IH2) for $\sigma(\Gamma)$.
- **`disj` node $v$ ($G_v = H_1 \sqcup \dots \sqcup H_p$, $p \ge 2$):** Soundness holds by Lemma 3 and the IH. For Completeness, let $\Gamma = ((C_1, \dots, C_t), <)$ be any strongly consistent solution of $G_v$ with profile $(0, \ell, r, s, x)$ (no $\mathbf{U}$-classes since $p \ge 2$), $m := \min(\ell, r)$, and $d := |r - \ell|$. Let $R_{\mathrm{all}} := \bigcup_{c \in R_{\mathrm{cls}} \cup S_{\mathrm{cls}}} R_\Gamma(C_c)$ and $L_{\mathrm{all}} := \bigcup_{c \in L_{\mathrm{cls}} \cup S_{\mathrm{cls}}} L_\Gamma(C_c)$. Because no vertex of $R_{\mathrm{all}}$ has a left non-neighbor in $G_v$, all of $R_{\mathrm{all}}$ lies in at most one component $H_i$ and precedes every other component; symmetrically all of $L_{\mathrm{all}}$ lies in at most one component $H_j$ and follows every other component.
  - **Case 1 ($R_{\mathrm{all}} = L_{\mathrm{all}} = \emptyset$, so $\ell = r = s = 0$).** Only $\rho = \mathbf{X}(t)$ applies: for each $q \in [p]$, $\Gamma|_{H_q}$ uses $\le t$ classes, so $X_q \le t$ by IH, hence $X_v = \max_q X_q \le t$.
  - **Case 2 ($R_{\mathrm{all}} \subseteq V(H_i)$ and $L_{\mathrm{all}} \subseteq V(H_j)$ with $i \neq j$, including when one of $R_{\mathrm{all}}, L_{\mathrm{all}}$ is empty).**
    - *Check (IH2):* Take any $0 \le k \le m$ with $r - k \ge 1$ (the $\ell - k$ bound is symmetric by swapping $i \leftrightarrow j$ and reversing $<$). Every class in $L_{\mathrm{cls}}$ lies solely in $H_j$ ($j \neq i$) and is empty in $H_i$, so $\Gamma|_{H_i}$ uses at most $t - \ell$ classes and has $u_i + r_i \ge r + s \ge r - k$ classes of type $\in \{\mathbf{U}, \mathbf{R}\}$. By (IH2) on $H_i$ (at $k_i = 0, j_i = u_i$) and suffix-min of $R_i$, $R_i[r - k] \le R_i[u_i + r_i] \le t - \ell \le t - k$. Meanwhile, no component $H_q$ ($q \neq i$) intersects $R_{\mathrm{cls}}$, so $X_q \le t - r$ for all $q \neq i$, hence $M_{\ne i} \le t - r$. Thus
      $$R_v[r - k] \;\le\; \max\bigl(\, R_i[r - k],\; (r - k) + M_{\ne i} \,\bigr) \;\le\; \max\bigl(\, t - \ell,\; (r - k) + (t - r) \,\bigr) \;=\; t - k.$$
    - *Check (IH1):* Assume WLOG $r \ge \ell$ (so $m = \ell$, $d = r - \ell$, $t' = t - \ell$). If $d \ge 1$ ($\rho = \mathbf{R}(d, t - \ell)$), setting $k = \ell$ above gives $R_v[d] \le t - \ell$. If $d = 0$ and $s' = s + \ell \ge 1$ ($\rho = \mathbf{S}(t - \ell)$), then $r = \ell$, so $R_i[1] \le t - \ell$ (as above), symmetrically $R_j[1] \le t - r = t - \ell$, and every $H_q$ ($q \notin \{i, j\}$) uses only classes in $X$, so $M_{\ne i, j} \le x = t - \ell - r - s = (t - \ell) - s' \le t - \ell - 1$; hence $S_v \le \max(R_i[1], R_j[1], 1 + M_{\ne i, j}) \le t - \ell$.
  - **Case 3 ($R_{\mathrm{all}} \neq \emptyset$, $L_{\mathrm{all}} \neq \emptyset$, and $R_{\mathrm{all}} \cup L_{\mathrm{all}} \subseteq V(H_i)$ for a single $i$).** Every $c \in R_{\mathrm{cls}}$ lies strictly left of $H_{\ne i}$ and every $c' \in L_{\mathrm{cls}}$ lies strictly right of $H_{\ne i}$. For any $0 \le k \le m$, apply Observation 1(2) $k$ times to merge $k$ disjoint pairs $(C_c, C_{c'})$ ($c \in R_{\mathrm{cls}}, c' \in L_{\mathrm{cls}}$) into $k$ new $\mathbf{S}$-classes, producing a strongly consistent $(t - k)$-class solution $\Gamma^{(k)}$ of $G_v$ with profile $(0, \ell - k, r - k, s + k, x)$ whose $R_{\mathrm{all}} \cup L_{\mathrm{all}}$ still lies inside $H_i$.
    - *Check (IH2):* If $r - k \ge 1$, restricting $\Gamma^{(k)}$ to $H_i$ gives $t_i \le t - k$ and $u_i + r_i \ge r - k$, so by (IH2) on $H_i$ (at $k_i = 0, j_i = u_i$), $R_i[r - k] \le t - k$. Meanwhile every $H_q$ ($q \neq i$) uses only classes in $X$, so $M_{\ne i} \le x = t - r - \ell - s \le t - r$, giving $R_v[r - k] \le \max(R_i[r - k], (r - k) + M_{\ne i}) \le \max(t - k, t - k) = t - k$. Symmetrically $R_v[\ell - k] \le t - k$ when $\ell - k \ge 1$.
    - *Check (IH1):* Set $t' := t - m$. If $d = |r - \ell| \ge 1$ ($\rho = \mathbf{R}(d, t')$), setting $k = m$ above immediately yields $R_v[d] \le t - m = t'$. If $d = 0$ ($\rho = \mathbf{S}(t')$), then $\Gamma^{(m)}$ has profile $(0, 0, 0, s + m, x)$ with $s + m \ge 1$ and size $t'$. Applying **Lemma 4** to $\Gamma^{(m)}$ yields $M_{\ne i} \le t' - 1$, and either $X_i \le t' - 1$ (giving $X_v = \max(X_i, M_{\ne i}) \le t' - 1$, dominating $\mathbf{S}(t')$) or $R_i[1] \le t'$ (giving $R_v[1] \le \max(R_i[1], 1 + M_{\ne i}) \le t'$, whence normalization gives $S_v \le R_v[1] \le t'$, dominating $\mathbf{S}(t')$).

**Running Time and Witness Reconstruction ($O(n^2)$).**
- Constructing the cotree $T$ takes $O(n + m) \subseteq O(n^2)$ time.
- Each binary $\mathrm{Join}(T_1, T_2)$ of subtrees of sizes $n_1, n_2$ takes $O(n_1 n_2)$ time. Because every unordered pair of leaves $\{u, w\} \in \binom{V}{2}$ is joined at most once (at their lowest common ancestor in $T$), the sum of $n_1 n_2$ over all binary joins in $T$ is at most $\binom{n}{2} = O(n^2)$!
- At a `disj` node $v$ with $p$ children of sizes $n_1, \dots, n_p$ ($\sum n_i = n_v$): $X_v$ and all $M_{\ne i}$ are computed in $O(p)$ time via the top-2 values of $(X_i)$; computing $R_v[r]$ loops over $i \in [p]$ and $1 \le r \le n_i$, taking $O(n_v)$ time; computing $S_v$ requires only the set $C := C_R \cup C_X$ of size $\le 6$, where $C_R$ (resp. $C_X$) consists of $\min(p, 3)$ indices minimizing $R_i[1]$ (resp. maximizing $X_i$). *(Indeed, for any optimal pair $(i^*, j^*)$ with $i^* \neq j^*$: if $i^* \notin C$, then $M_{\ne i^*, j^*} = \max_{q \in C_X \setminus \{j^*\}} X_q \ge M_{\ne i', j^*}$ for every $i' \neq j^*$, so replacing $i^*$ by any $i' \in C_R \setminus \{j^*\}$ satisfies $R_{i'}[1] \le R_{i^*}[1]$ and $M_{\ne i', j^*} \le M_{\ne i^*, j^*}$; repeating for $j^*$ yields an optimal pair in $C \times C$, with $M_{\ne i', j'} = \max_{q \in C_X \setminus \{i', j'\}} X_q$ computed in $O(1)$ time!)* Thus $S_v$ takes $O(p)$ time, and normalization takes $O(n_v)$ time. Summing $O(n_v)$ over all $O(n)$ nodes of $T$ takes $O(n^2)$ time.
- Storing the winning backpointer for each table entry allows top-down reconstruction of an explicit certifying separated strongly consistent solution $(S, <)$ via Lemma 1(2) and Lemma 3 in $O(n^2)$ time (merging two ordered vertex lists of sizes $n_1, n_2$ in $O(n_1 + n_2)$ time per node).

Thus the entire certifying algorithm runs in deterministic **$O(n^2)$ time**. $\blacksquare$
