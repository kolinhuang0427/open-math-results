# $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of `DD-SEQ-r-APPROX` for Every Fixed Rational $r > 1$ (Rothe 2000 Open Question)

**Source:** Jörg Rothe, *"Heuristics versus Completeness for Graph Coloring"* (listed on `contents.html` as *"in Graph Coloring"*), *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp. incl. `i–ii` front matter; `doi:10.4086/cjtcs.2000.001`, published Feb. 29, 2000), §3, numbered p. 14 (PDF p. 16; `cj00-01.tex` L1203–1220).

> *What about the recognition problem for **approximating** $\chi(G)$ within a fixed factor $r \geq 1$ ($r$ rational) of optimal?*

We prove that for **every** fixed rational $r = p/q > 1$ (with integers $p > q \ge 1$, $\gcd(p, q) = 1$), the recognition problem `DD-SEQ-r-APPROX` for the paper's flagship heuristic `DD-SEQ` (decreasing-degree sequential coloring with existential nondeterministic tie-breaking, §3, numbered pp. 4–5 = PDF pp. 6–7) is **$\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete ($\Theta_2^p$-complete)** under polynomial-time many-one reductions $\le_m^p$. Together with the companion exact case $r = 1$ (`rothe-cjtcs2000.001-dd-seq-exact-color`), this resolves the question for `DD-SEQ` across all fixed rational $r \ge 1$.

---

## 1. Definitions and Statement

All graphs are finite, simple, and undirected. For $G = (V, E)$ with $n = |V|$:
- $\mathrm{DD}(G)$ is the set of all permutations $\pi = (v_1, \dots, v_n)$ of $V$ satisfying $\deg_G(v_1) \ge \dots \ge \deg_G(v_n)$.
- For any finite forbidden set $F \subseteq \mathbb{Z}_{\ge 1}$ and ordering $\pi = (v_1, \dots, v_n)$, let $\mathrm{SEQ}_F(G, \pi)$ assign each $v_i$ in order the smallest positive integer in $\mathbb{Z}_{\ge 1} \setminus F$ not already assigned to any neighbor of $v_i$ in $\{v_1, \dots, v_{i-1}\}$. Write $\mathrm{SEQ} := \mathrm{SEQ}_\emptyset$, and let $|\mathrm{SEQ}_F(G, \pi)|$ denote the number of distinct colors used on $V(G)$ (so $|\mathrm{SEQ}(G, \pi)| = \max_{v \in V} \mathrm{SEQ}(G, \pi)(v)$, or $0$ if $V = \emptyset$).
- Define $\mathrm{dd}(G) = \min_{\pi \in \mathrm{DD}(G)} |\mathrm{SEQ}(G, \pi)| \ge \chi(G)$.
- Fix a rational $r = p/q > 1$ with integers $p > q \ge 1$ and $\gcd(p, q) = 1$. Define:
  $$\mathrm{DD\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX} = \{ G : \exists \pi \in \mathrm{DD}(G),\ |\mathrm{SEQ}(G, \pi)| \le r \cdot \chi(G) \} = \{ G : q \cdot \mathrm{dd}(G) \le p \cdot \chi(G) \}.$$

*(Scope note: Applies to all fixed rational $r > 1$ for `DD-SEQ` under Rothe's existential tie-breaking convention; `r = 1` is settled in sibling `rothe-cjtcs2000.001-dd-seq-exact-color`. Does not claim `SL-SEQ`, `DD-SEQINT_i`, `WOOD`, or universal/fixed tie-breaking.)*

**Theorem.** *For every fixed rational $r = p/q > 1$, $\mathrm{DD\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX}$ is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete.*

---

## 2. Structural Lemmas (Exact Order-Isomorphism, Ordered Join, and $3/2$-Amplifier)

For any nonempty graph $G$, write $\delta(G) = \min_{v \in V(G)} \deg_G(v)$ and $\Delta(G) = \max_{v \in V(G)} \deg_G(v)$. Say $G$ is **non-isolated** if $\delta(G) \ge 1$.

**Lemma 1 (Forbidden-Set Isomorphism & Greediness).** *Let $G$ be any finite simple graph, let $F \subseteq \mathbb{Z}_{\ge 1}$ be finite, and let $f_1 < f_2 < f_3 < \cdots$ be the strictly increasing enumeration of $\mathbb{Z}_{\ge 1} \setminus F$. Then for every permutation $\pi$ of $V(G)$:*
1. $\mathrm{SEQ}_F(G, \pi)(v) = f_{\mathrm{SEQ}(G, \pi)(v)}$ *for all $v \in V(G)$.*
2. *The set of colors used by $\mathrm{SEQ}(G, \pi)$ is the contiguous interval $\{1, 2, \dots, |\mathrm{SEQ}(G, \pi)|\}$. In particular, if $F = \{1, \dots, m\}$, then the set of colors used by $\mathrm{SEQ}_F(G, \pi)$ is the contiguous interval $\{m+1, \dots, m + |\mathrm{SEQ}(G, \pi)|\}$.*
3. *If $\pi \in \mathrm{DD}(G)$, then $|\mathrm{SEQ}_F(G, \pi)| = |\mathrm{SEQ}(G, \pi)| \ge \mathrm{dd}(G)$.*

*Proof.* (1) follows by immediate induction along $\pi$, since $i \mapsto f_i$ is an order isomorphism $(\mathbb{Z}_{\ge 1}, <) \to (\mathbb{Z}_{\ge 1} \setminus F, <)$ preserving membership and minima. For (2), if $\mathrm{SEQ}(G, \pi)$ assigns color $c$ to some vertex $v$, then every smaller positive integer $1, \dots, c-1$ must already appear on some neighbor of $v$; the second sentence follows from (1) with $f_i = m + i$. (3) follows immediately from (1) and the definition of $\mathrm{dd}(G)$. $\square$

*(Note also the standard disjoint-union identity: for vertex-disjoint $G_1, G_2$, $\chi(G_1 \sqcup G_2) = \max(\chi(G_1), \chi(G_2))$ and $\mathrm{dd}(G_1 \sqcup G_2) = \max(\mathrm{dd}(G_1), \mathrm{dd}(G_2))$, because degrees are unchanged and `SEQ` colors each component independently; restricting any $\pi \in \mathrm{DD}(G_1 \sqcup G_2)$ gives $\ge$, and degree-sorted merging of optimal $\pi_1, \pi_2$ gives $\le$.)*

**Lemma 2 (Degree-Separated Join $G_1 \triangleright G_2$).** *Let $G_1, G_2$ be vertex-disjoint nonempty non-isolated graphs with $\chi(G_1) + \chi(G_2) \ge 2$. Form $G_1 \triangleright G_2$ from the graph join $G_1 \oplus G_2$ by attaching to every vertex $u \in V(G_1)$ exactly*
$$\ell = \max\bigl(0,\ |V(G_1)| + \Delta(G_2) + 1 - |V(G_2)|\bigr)$$
*fresh degree-$1$ pendant leaves (adjacent only to $u$). Then $G_1 \triangleright G_2$ is non-isolated, has $|V(G_1 \triangleright G_2)| = |V(G_1)|(1 + \ell) + |V(G_2)|$, and satisfies:*
$$\chi(G_1 \triangleright G_2) = \chi(G_1) + \chi(G_2) \qquad \text{and} \qquad \mathrm{dd}(G_1 \triangleright G_2) = \mathrm{dd}(G_1) + \mathrm{dd}(G_2).$$

*Proof.* Every vertex $u \in V(G_1)$ has degree $\deg_{G_1}(u) + |V(G_2)| + \ell \ge 1 + |V(G_1)| + \Delta(G_2) + 1 > |V(G_1)| + \Delta(G_2) \ge \deg_{G_2}(v) + |V(G_1)| = \deg_{G_1 \triangleright G_2}(v)$ for every $v \in V(G_2)$, and every $v \in V(G_2)$ has degree $\ge 1 + |V(G_1)| \ge 2 > 1 = \deg(\text{leaf})$. Thus $G_1 \triangleright G_2$ is non-isolated.

- *Chromatic number:* $G_1 \oplus G_2$ is an induced subgraph, so $\chi(G_1 \triangleright G_2) \ge \chi(G_1) + \chi(G_2)$. Conversely, an optimal $(\chi(G_1) + \chi(G_2))$-coloring of $G_1 \oplus G_2$ extends to every leaf using a color in $\{1, 2\}$ distinct from its unique neighbor (valid since $\chi(G_1) + \chi(G_2) \ge 2$).
- *$\mathrm{dd}$ lower bound:* Let $\pi \in \mathrm{DD}(G_1 \triangleright G_2)$ be arbitrary. By the strict degree inequalities above, $\pi$ visits all of $V(G_1)$ first, then all of $V(G_2)$, then all new leaves. Because every $u \in V(G_1)$ receives the same degree shift $|V(G_2)| + \ell$, $\pi_1 := \pi|_{V(G_1)} \in \mathrm{DD}(G_1)$; similarly every $v \in V(G_2)$ receives shift $|V(G_1)|$, so $\pi_2 := \pi|_{V(G_2)} \in \mathrm{DD}(G_2)$. By Lemma 1(2), $V(G_1)$ receives the contiguous interval $\{1, \dots, c_1\}$ with $c_1 \ge \mathrm{dd}(G_1)$. Every $v \in V(G_2)$ is adjacent to all of $V(G_1)$, so $V(G_2)$ is colored by $\mathrm{SEQ}_{\{1, \dots, c_1\}}(G_2, \pi_2)$, which by Lemma 1(2)–(3) uses $\{c_1 + 1, \dots, c_1 + c_2\}$ with $c_2 \ge \mathrm{dd}(G_2)$. Thus $|\mathrm{SEQ}(G_1 \triangleright G_2, \pi)| \ge c_1 + c_2 \ge \mathrm{dd}(G_1) + \mathrm{dd}(G_2)$.
- *$\mathrm{dd}$ upper bound:* Taking optimal $\pi_1^* \in \mathrm{DD}(G_1)$ and $\pi_2^* \in \mathrm{DD}(G_2)$ and concatenating $\pi^* = (\pi_1^*, \pi_2^*, \text{all leaves})$ yields a valid $\mathrm{DD}$-ordering on which $V(G_1)$ uses $\{1, \dots, \mathrm{dd}(G_1)\}$, $V(G_2)$ uses $\{\mathrm{dd}(G_1)+1, \dots, \mathrm{dd}(G_1)+\mathrm{dd}(G_2)\}$, and every leaf (degree $1$) receives color $1$ or $2$ (since $\mathrm{dd}(G_1) + \mathrm{dd}(G_2) \ge 2$). Hence $\mathrm{dd}(G_1 \triangleright G_2) = \mathrm{dd}(G_1) + \mathrm{dd}(G_2)$. $\square$

*(Remark: $\triangleright$ is non-associative only in leaf counts, not in $(\chi, \mathrm{dd})$: for any sequence $G_1, \dots, G_m$, parenthesizing right-to-left as $G_1 \triangleright (G_2 \triangleright \cdots \triangleright G_m)$ yields $\chi = \sum \chi(G_i)$ and $\mathrm{dd} = \sum \mathrm{dd}(G_i)$ in time polynomial in $\sum |V(G_i)|$ for any fixed constant $m$.)*

**Lemma 3 (Exact $3/2$-Amplification Gadget $D_3(G)$).** *Let $G$ be any nonempty non-isolated graph with $\chi(G) \ge 2$ (hence $\mathrm{dd}(G) \ge 2$). Define a graph $D_3(G)$ as follows:*
- *Core vertices:* $V_{\mathrm{core}} = V(G) \times \{1, 2, 3\} \times \{a, b\}$ (six disjoint copies $G_{i, c}$ of $G$, for $i \in \{1, 2, 3\}$, $c \in \{a, b\}$).
- *Core edges:* (i) inside each $G_{i, c}$, place an isomorphic copy of $E(G)$: $\{(u, i, c), (v, i, c)\}$ for all $\{u, v\} \in E(G)$; (ii) between distinct layers and distinct columns, add all cross-edges $\{(u, i, c), (v, j, c')\}$ whenever $i \neq j$ and $c \neq c'$ (for all $u, v \in V(G)$).
- *Degree-forcing pendant leaves:* Let $n = |V(G)|$ and $\Delta = \Delta(G)$. Define $L_3 = 2n + 2$, $L_2 = L_3 + \Delta + 1$, and $L_1 = L_2 + \Delta + 1$. For each $i \in \{1, 2, 3\}$, $c \in \{a, b\}$, and $u \in V(G)$, attach exactly $L_i - 2n \ge 2$ fresh degree-$1$ pendant leaves to $(u, i, c)$ (adjacent only to $(u, i, c)$).

*Then $D_3(G)$ is a non-isolated finite simple graph of size $|V(D_3(G))| = O(n^2)$ satisfying:*
$$\chi(D_3(G)) = 2\,\chi(G) \qquad \text{and} \qquad \mathrm{dd}(D_3(G)) = 3\,\mathrm{dd}(G).$$

*Proof.* Notice that every core vertex $(u, i, c)$ has exactly $\deg_G(u)$ neighbors inside $G_{i, c}$, exactly $2n$ cross-neighbors (in the two slices $G_{j, c'}$ with $j \neq i$ and $c' \neq c$), and exactly $L_i - 2n$ pendant leaves. Hence its total degree is
$$\deg_{D_3(G)}(u, i, c) = L_i + \deg_G(u).$$
Since $1 \le \deg_G(u) \le \Delta$ for all $u \in V(G)$, we have the strict layer separation:
$$L_1 + \delta(G) > L_2 + \Delta \ge L_2 + \delta(G) > L_3 + \Delta \ge L_3 + \delta(G) \ge 2n + 3 > 1 = \deg(\text{leaf}).$$
Also, since $L_1 = 2n + 2\Delta + 4 \le 4n + 2$, the total number of vertices is $6n + 2n\bigl((L_1 - 2n) + (L_2 - 2n) + (L_3 - 2n)\bigr) = O(n^2)$.

- **Chromatic number:** The induced subgraph on $G_{1, a} \cup G_{2, b}$ is isomorphic to $G \oplus G$, so $\chi(D_3(G)) \ge 2\chi(G)$. Conversely, fix an optimal coloring $\psi : V(G) \to \{1, \dots, \chi(G)\}$, color every $(u, i, a)$ by $\psi(u) \in \{1, \dots, \chi(G)\}$, color every $(u, i, b)$ by $\chi(G) + \psi(u) \in \{\chi(G)+1, \dots, 2\chi(G)\}$, and color every pendant leaf with a color in $\{1, 2\}$ distinct from its unique neighbor (valid since $2\chi(G) \ge 4 \ge 2$). Every edge inside $G_{i, c}$ is proper since $\psi$ is proper, and every cross-edge joins column $a$ (colors $\le \chi(G)$) to column $b$ (colors $> \chi(G)$). Thus $\chi(D_3(G)) = 2\chi(G)$.

- **$\mathrm{dd}$ lower bound ($\mathrm{dd}(D_3(G)) \ge 3\,\mathrm{dd}(G)$):** Write $d = \mathrm{dd}(G)$, and let $\pi \in \mathrm{DD}(D_3(G))$ be **arbitrary**. By the strict layer inequalities, $\pi$ visits all of layer $1$ ($G_{1, a} \cup G_{1, b}$), then all of layer $2$ ($G_{2, a} \cup G_{2, b}$), then all of layer $3$ ($G_{3, a} \cup G_{3, b}$), then all new pendant leaves. Because every vertex in $G_{i, c}$ receives the constant degree shift $L_i$, the restriction $\pi_{i, c} := \pi|_{G_{i, c}}$ belongs to $\mathrm{DD}(G)$ for every $i \in \{1, 2, 3\}$ and $c \in \{a, b\}$. Let $U_i$ and $V_i$ denote the sets of colors assigned by $\mathrm{SEQ}(D_3(G), \pi)$ to $G_{i, a}$ and $G_{i, b}$ respectively.
  1. **Layer 1:** There are no edges between $G_{1, a}$ and $G_{1, b}$, and no vertices are colored prior to layer $1$. Regardless of how $\pi$ interleaves $G_{1, a}$ and $G_{1, b}$, `SEQ` runs independently as $\mathrm{SEQ}(G, \pi_{1, a})$ on $G_{1, a}$ and as $\mathrm{SEQ}(G, \pi_{1, b})$ on $G_{1, b}$. By Lemma 1(2)–(3),
     $$U_1 = \{1, \dots, a_1\} \quad \text{and} \quad V_1 = \{1, \dots, b_1\}, \qquad \text{with } a_1 \ge d,\ b_1 \ge d.$$
  2. **Layer 2:** There are no edges between $G_{2, a}$ and $G_{2, b}$. Every vertex of $G_{2, a}$ is adjacent to all of $G_{1, b}$ (colors $V_1$) and to no vertex of $G_{1, a}$. Hence `SEQ` colors $G_{2, a}$ as $\mathrm{SEQ}_{V_1}(G, \pi_{2, a})$, and symmetrically colors $G_{2, b}$ as $\mathrm{SEQ}_{U_1}(G, \pi_{2, b})$. By Lemma 1(2)–(3),
     $$U_2 = \{b_1 + 1, \dots, b_1 + a_2\} \quad \text{and} \quad V_2 = \{a_1 + 1, \dots, a_1 + b_2\}, \qquad \text{with } a_2 \ge d,\ b_2 \ge d.$$
  3. **Layer 3:** Every vertex of $G_{3, a}$ is adjacent to all of $G_{1, b} \cup G_{2, b}$ (colors $F_B := V_1 \cup V_2$) and to no vertex of $G_{1, a} \cup G_{2, a} \cup G_{3, b}$. Thus `SEQ` colors $G_{3, a}$ as $\mathrm{SEQ}_{F_B}(G, \pi_{3, a})$, giving $U_3 \cap F_B = \emptyset$ and $|U_3| \ge d$ by Lemma 1(3). Symmetrically, letting $F_A := U_1 \cup U_2$, we have $V_3 \cap F_A = \emptyset$ and $|V_3| \ge d$.
  4. **Exact interval count:** Assume without loss of generality that $a_1 \le b_1$ (the case $b_1 < a_1$ is identical with $(a, U, F_A, V_3)$ and $(b, V, F_B, U_3)$ swapped). Since $a_1 + 1 \le b_1 + 1$, the two intervals $V_1 = \{1, \dots, b_1\}$ and $V_2 = \{a_1 + 1, \dots, a_1 + b_2\}$ overlap or are adjacent, so their union is the contiguous interval
     $$F_B = V_1 \cup V_2 = \{1, \dots, \max(b_1,\ a_1 + b_2)\}.$$
     Therefore $|F_B| = \max(b_1, a_1 + b_2) \ge a_1 + b_2 \ge d + d = 2d$. Since $U_3$ is disjoint from $F_B$ and $|U_3| \ge d$,
     $$|\mathrm{SEQ}(D_3(G), \pi)| \ge |F_B \cup U_3| = |F_B| + |U_3| \ge 2d + d = 3d.$$

- **$\mathrm{dd}$ upper bound ($\mathrm{dd}(D_3(G)) \le 3\,\mathrm{dd}(G)$):** Fix an optimal $\pi^* = (u_1, \dots, u_n) \in \mathrm{DD}(G)$ using colors $\{1, \dots, d\}$. For each layer $i \in \{1, 2, 3\}$, order layer $i$ as
  $$\sigma_i = \bigl((u_1, i, a),\ (u_1, i, b),\ (u_2, i, a),\ (u_2, i, b),\ \dots,\ (u_n, i, a),\ (u_n, i, b)\bigr),$$
  and form $\widehat{\pi} = (\sigma_1, \sigma_2, \sigma_3, \text{all new leaves in any order})$. Because $\deg_{D_3(G)}(u_r, i, a) = \deg_{D_3(G)}(u_r, i, b) = L_i + \deg_G(u_r)$ is non-increasing in $r$ and strictly ordered across layers $1 > 2 > 3 > \text{leaves}$, $\widehat{\pi} \in \mathrm{DD}(D_3(G))$. Tracing `SEQ`:
  - $\sigma_1$ assigns colors $\{1, \dots, d\}$ to both $G_{1, a}$ and $G_{1, b}$;
  - $\sigma_2$ avoids $\{1, \dots, d\}$ and assigns colors $\{d+1, \dots, 2d\}$ to both $G_{2, a}$ and $G_{2, b}$;
  - $\sigma_3$ avoids $\{1, \dots, 2d\}$ and assigns colors $\{2d+1, \dots, 3d\}$ to both $G_{3, a}$ and $G_{3, b}$;
  - each new leaf has degree $1$ and receives color $1$ or $2$ (valid since $3d \ge 6 \ge 2$).

  Thus $|\mathrm{SEQ}(D_3(G), \widehat{\pi})| \le 3d$, proving $\mathrm{dd}(D_3(G)) = 3\,\mathrm{dd}(G)$. $\square$

**Corollary 4.** *For any fixed integer $k \ge 0$ and any nonempty non-isolated graph $G$ with $\chi(G) \ge 2$, the $k$-fold iterate $D_3^{\circ k}(G)$ (with $D_3^{\circ 0}(G) = G$) is constructible in time polynomial in $|V(G)|$ (of size $|V(G)|^{O(2^k)}$) and satisfies $\chi(D_3^{\circ k}(G)) = 2^k \chi(G)$ and $\mathrm{dd}(D_3^{\circ k}(G)) = 3^k \mathrm{dd}(G)$.*

**Lemma 5 (Forced Crown Gadget $C_s^{\mathrm{forc}}$).** *For any integer $s \ge 3$, let $C_s = K_{s, s} - M_s$ be the crown graph on $2s$ vertices $\{a_1, \dots, a_s, b_1, \dots, b_s\}$ with edges $\{\{a_i, b_j\} : 1 \le i, j \le s,\ i \neq j\}$. Then $C_s$ is $(s-1)$-regular and bipartite ($\chi(C_s) = 2$). Given any nonempty non-isolated graph $G_0$, define $C_s^{\mathrm{forc}} \triangleright G_0$ by forming $C_s \oplus G_0$ and attaching fresh degree-$1$ pendant leaves (each adjacent only to its parent) so that, setting $M_0 = \max(|V(G_0)| + s - 1,\ \Delta(G_0) + 2s)$:*
- *$\deg(a_i) = \deg(b_i) = M_0 + (s + 1 - i)$ for each $i = 1, \dots, s$ (adding $M_0 + (s + 1 - i) - (|V(G_0)| + s - 1) \ge 1$ leaves to each $a_i, b_i$);*
- *no new leaves are added to $G_0$ (so every $v \in V(G_0)$ has degree $\deg_{G_0}(v) + 2s \le M_0$).*

*Then $\chi(C_s^{\mathrm{forc}} \triangleright G_0) = \chi(G_0) + 2$ and $\mathrm{dd}(C_s^{\mathrm{forc}} \triangleright G_0) = \mathrm{dd}(G_0) + s$.*

*Proof.* We have $M_0 + s > M_0 + s - 1 > \cdots > M_0 + 1 > M_0 \ge \deg(v) \ge 2s + 1 > 1 = \deg(\text{leaf})$ for all $v \in V(G_0)$. For $\chi$: $\chi(C_s \oplus G_0) = \chi(C_s) + \chi(G_0) = \chi(G_0) + 2 \ge 3$, and leaves take colors in $\{1, 2\}$. For $\mathrm{dd}$: in **any** $\mathrm{DD}$-ordering $\pi$, the pairs $\{a_1, b_1\}, \{a_2, b_2\}, \dots, \{a_s, b_s\}$ must appear in that exact order in positions $1, \dots, 2s$ (with arbitrary order within each pair). By induction on $i = 1, \dots, s$, since $\{a_i, b_i\}$ is a non-edge, each of $a_i, b_i$ is adjacent to every $b_j$ (resp. $a_j$) for $1 \le j < i$ (which have colors $1, \dots, i-1$ by induction), and no other vertices have been colored yet, `SEQ` necessarily assigns $a_i \mapsto i$ and $b_i \mapsto i$. Next, all of $V(G_0)$ appears (with $\pi|_{V(G_0)} \in \mathrm{DD}(G_0)$, since every $v \in V(G_0)$ received constant shift $2s$), and every $v \in V(G_0)$ is adjacent to all of $C_s$ (colors $\{1, \dots, s\}$). By Lemma 1(2)–(3), $V(G_0)$ uses $\{s + 1, \dots, s + c\}$ with $c \ge \mathrm{dd}(G_0)$, giving $|\mathrm{SEQ}| \ge \mathrm{dd}(G_0) + s$. Ordering $a_1, b_1, \dots, a_s, b_s$, then an optimal $\pi^* \in \mathrm{DD}(G_0)$, then all leaves (colors $\{1, 2\}$, since $s \ge 3$) achieves exact equality $\mathrm{dd}(G_0) + s$. $\square$

---

## 3. Proof of the Theorem

### 3.1. Upper Bound ($\in \mathrm{P}^{\mathrm{NP}}_{\parallel}$)

Given a graph $G$ with $n = |V(G)|$, accept immediately if $n = 0$. Otherwise submit $2n$ non-adaptive queries to an $\mathrm{NP}$ oracle in parallel for $k = 1, \dots, n$: $Q_k$ ("is $\chi(G) \le k$?") and $R_k$ ("is $\mathrm{dd}(G) \le k$?"). Recover $\chi(G) = \min\{k : Q_k = \text{YES}\}$ and $\mathrm{dd}(G) = \min\{k : R_k = \text{YES}\}$ in polynomial time, and accept iff $q \cdot \mathrm{dd}(G) \le p \cdot \chi(G)$. Thus $\mathrm{DD\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX} \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$.

### 3.2. Lower Bound ($\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Hardness)

Let $r = p/q > 1$ be fixed ($p > q \ge 1$, $\gcd(p, q) = 1$). Fix the following constants depending **only** on $(p, q)$:
- $k \ge 1$: the smallest positive integer such that $(3/2)^k \ge p/q$, i.e., $q \cdot 3^k \ge p \cdot 2^k$ (exists since $3/2 > 1$);
- $M = 3^k - 2^k \ge 1$;
- $a = p - q \ge 1$;
- $b = q \cdot 3^k - p \cdot 2^k \ge 0$;
- $s = \lfloor 2p / q \rfloor + 1$ (so $2p < q s \le 2p + q$, and since $2p/q > 2$, we have $s \ge 3$).

Verify the two exact Diophantine identities:
$$a \cdot 2^k + b = (p - q)2^k + q \cdot 3^k - p \cdot 2^k = q(3^k - 2^k) = qM,$$
$$a \cdot 3^k + b = (p - q)3^k + q \cdot 3^k - p \cdot 2^k = p(3^k - 2^k) = pM.$$

Now let $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$ and let $x$ be an instance. Exactly as in the companion proof for $r = 1$ (`rothe-cjtcs2000.001-dd-seq-exact-color`, Lemmas 3–4 — proved completely from first principles via Wagner's monotone parity characterization and the explicit 6-vertex-per-clause `3-SAT → 3-COLOR` gadget), compute in deterministic polynomial time a monotone tuple of 3-CNF formulas $(\varphi_1, \dots, \varphi_{2d})$ ($d \ge 1$, $\varphi_i \in \mathrm{SAT} \implies \varphi_{i-1} \in \mathrm{SAT}$) such that $t := |\{i : \varphi_i \in \mathrm{SAT}\}|$ is odd iff $x \in L$, and convert each $\varphi_i$ into a disjoint simple graph $F_i$ with $|V(F_i)| \ge 3$, $\Delta(F_i) \ge 2$, and $\chi(F_i) = 3$ if $\varphi_i \in \mathrm{SAT}$ and $4$ otherwise.

Form the iterated joins
$$B_0 = F_1 \oplus F_3 \oplus \cdots \oplus F_{2d-1}, \qquad A_0 = F_2 \oplus F_4 \oplus \cdots \oplus F_{2d},$$
and write $X := \chi(B_0)$ and $Y := \chi(A_0)$. By monotonicity of $(\varphi_1, \dots, \varphi_{2d})$:
- $X \ge 3d \ge 3$ and $Y \ge 3d \ge 3$;
- if $t = 2j$ is **even**, then $Y = X$;
- if $t = 2j + 1$ is **odd**, then $Y = X + 1$.

Notice also that for any nonempty graph $G$ with $\chi(G) \ge 2$ and $\Delta(G) \ge 2$, its **leaf-equalization** $G^{\mathrm{eq}}$ (attaching $\Delta(G) - \deg_G(v)$ fresh degree-$1$ pendant leaves to every $v \in V(G)$) is non-isolated, has size $\le |V(G)|(1 + \Delta(G))$, and satisfies $\chi(G^{\mathrm{eq}}) = \mathrm{dd}(G^{\mathrm{eq}}) = \chi(G)$ (every $v \in V(G)$ has equal degree $\Delta(G) \ge 2$, so ordering the color classes $V_1, \dots, V_{\chi(G)}$ of an optimal coloring followed by all leaves yields a valid $\mathrm{DD}$-ordering on which `SEQ` uses $\le \chi(G)$ colors, with leaves receiving colors in $\{1, 2\}$).

Now construct two vertex-disjoint graphs:

1. **Good component $A_0^{\mathrm{good}}$:** Form $A_0^{\oplus (qM)} \oplus K_2$ (the join of $qM$ disjoint copies of $A_0$ and a single edge $K_2$), and equalize it to obtain $A_0^{\mathrm{good}} = \bigl(A_0^{\oplus (qM)} \oplus K_2\bigr)^{\mathrm{eq}}$. Then:
   $$\chi(A_0^{\mathrm{good}}) = \mathrm{dd}(A_0^{\mathrm{good}}) = qMY + 2.$$

2. **Bad component $B_0^{\mathrm{bad}}$:** Equalize $B_0$ to obtain $B_0^{\mathrm{eq}}$ (non-isolated, $\chi(B_0^{\mathrm{eq}}) = \mathrm{dd}(B_0^{\mathrm{eq}}) = X \ge 3$). Let $G^{(k)} := D_3^{\circ k}(B_0^{\mathrm{eq}})$ (Corollary 4: $\chi = 2^k X$, $\mathrm{dd} = 3^k X$). Form the right-associated degree-separated join (Lemma 2) of $a$ disjoint copies of $G^{(k)}$ and $b$ disjoint copies of $B_0^{\mathrm{eq}}$:
   $$G_0 = \underbrace{G^{(k)} \triangleright \cdots \triangleright G^{(k)}}_{a\text{ copies}} \triangleright \underbrace{B_0^{\mathrm{eq}} \triangleright \cdots \triangleright B_0^{\mathrm{eq}}}_{b\text{ copies}}.$$
   By Lemma 2, Corollary 4, and the two Diophantine identities above:
   $$\chi(G_0) = (a \cdot 2^k + b)X = qMX, \qquad \mathrm{dd}(G_0) = (a \cdot 3^k + b)X = pMX.$$
   Finally apply Lemma 5 with parameter $s = \lfloor 2p/q \rfloor + 1 \ge 3$ to form $B_0^{\mathrm{bad}} = C_s^{\mathrm{forc}} \triangleright G_0$, which satisfies:
   $$\chi(B_0^{\mathrm{bad}}) = qMX + 2, \qquad \mathrm{dd}(B_0^{\mathrm{bad}}) = pMX + s.$$

Output the disjoint union
$$H = B_0^{\mathrm{bad}} \sqcup A_0^{\mathrm{good}}.$$
Because $k, M, a, b, q, s$ are constants depending solely on the fixed rational $r = p/q$, $H$ is a finite simple graph constructible in deterministic polynomial time. By the disjoint-union identities for $\chi$ and $\mathrm{dd}$, and since $X \le Y$:
$$\chi(H) = \max(qMX + 2,\ qMY + 2) = qMY + 2,$$
$$\mathrm{dd}(H) = \max(pMX + s,\ qMY + 2).$$

Check both parity cases:
- **Case 1: $x \notin L$ ($t$ even, so $Y = X$).**
  Here $\chi(H) = qMX + 2$. Since $p > q$ and $s \ge 3 > 2$, we have $pMX + s > qMX + 2$, so $\mathrm{dd}(H) = pMX + s$. Compare $q \cdot \mathrm{dd}(H)$ with $p \cdot \chi(H)$:
  $$q \cdot \mathrm{dd}(H) = pqMX + qs > pqMX + 2p = p(qMX + 2) = p \cdot \chi(H),$$
  using $qs > 2p$. Thus $\mathrm{dd}(H) > r \cdot \chi(H)$, so $H \notin \mathrm{DD\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX}$.

- **Case 2: $x \in L$ ($t$ odd, so $Y = X + 1$).**
  Here $\chi(H) = qM(X + 1) + 2 = qMX + qM + 2$. We check that both arguments of $\max(pMX + s,\ qMY + 2)$ are at most $r \cdot \chi(H)$:
  1. $q \cdot (qMY + 2) < p \cdot (qMY + 2) = p \cdot \chi(H)$, since $q < p$.
  2. Using $qs \le 2p + q$ and $1 \le pM$ (since $p \ge 2$ and $M \ge 1$), so $q \le pqM$:
     $$q \cdot (pMX + s) = pqMX + qs \le pqMX + 2p + q \le pqMX + pqM + 2p = p(qMX + qM + 2) = p \cdot \chi(H).$$
  Hence $q \cdot \mathrm{dd}(H) \le p \cdot \chi(H)$, i.e., $\mathrm{dd}(H) \le r \cdot \chi(H)$, so $H \in \mathrm{DD\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX}$.

Therefore $L \le_m^p \mathrm{DD\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX}$, establishing $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-completeness for every fixed rational $r > 1$. $\square$
