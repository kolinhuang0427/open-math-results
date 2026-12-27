# $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of `SL-SEQ-r-APPROX` for Every Fixed Rational $r > 1$ (Rothe 2000 Open Question)

**Source:** Jörg Rothe, *"Heuristics versus Completeness for Graph Coloring"*, *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp. incl. `i–ii` front matter; `doi:10.4086/cjtcs.2000.001`, published Feb. 29, 2000), §3, numbered p. 14 (PDF p. 16; `cj00-01.tex` L1203–1220).

> *What about the recognition problem for **approximating** $\chi(G)$ within a fixed factor $r \geq 1$ ($r$ rational) of optimal?*

Together with `rothe-cjtcs2000.001-sl-seq-exact-color` ($r = 1$), we resolve Rothe's question completely for `SL-SEQ` (existential nondeterministic tie-breaking, §2) across all fixed rational $r \ge 1$.

---

## 1. Definitions and Main Theorem

For any finite simple undirected graph $G = (V, E)$, let $\mathrm{SL}(G)$ be the set of all smallest-last vertex orderings $\pi = (v_1, \dots, v_n)$ (so $\delta = (v_n, \dots, v_1)$ deletes a minimum-degree alive vertex at every step), let $|\mathrm{SEQ}(G, \pi)|$ be the number of colors used by greedy sequential coloring along $\pi$, and let $\mathrm{sl}(G) = \min_{\pi \in \mathrm{SL}(G)} |\mathrm{SEQ}(G, \pi)| \ge \chi(G)$ (with $\chi(\emptyset) = \mathrm{sl}(\emptyset) = 0$).

For any fixed rational $r = p/q > 1$ (integers $p > q \ge 1$, $\gcd(p, q) = 1$), define:
$$\mathrm{SL\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX} = \{ G : \mathrm{sl}(G) \le r \cdot \chi(G) \} = \{ G : q \cdot \mathrm{sl}(G) \le p \cdot \chi(G) \}.$$

**Theorem.** *For every fixed rational $r = p/q > 1$, $\mathrm{SL\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX}$ is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete under polynomial-time many-one reductions $\le_m^p$.*

---

## 2. Building Blocks

We reuse **Lemma 1** (disjoint unions: $\chi(G_1 \sqcup G_2) = \max(\chi(G_1), \chi(G_2))$ and $\mathrm{sl}(G_1 \sqcup G_2) = \max(\mathrm{sl}(G_1), \mathrm{sl}(G_2))$), **Lemma 3** (Wagner's monotone 3-CNF tuple $(\varphi_1, \dots, \varphi_{2d})$, $d \ge 1$, with $t = |\{i : \varphi_i \in \mathrm{SAT}\}|$ odd $\iff x \in L$), **Lemma 4** (structured 4-group chromatic-gap graph $G_\varphi$ with tautological clause $C_1 = (z_1 \vee \bar{z}_1 \vee z_1)$), and the **Helper Claim** (complete alternating-pair deletion of Rothe's $D_{u, s}$) from `rothe-cjtcs2000.001-sl-seq-exact-color/PROOF.md`.

### Lemma A (`K_{A, B}` Twin-Forcing Lemma)

*Let $H$ be a graph containing two non-adjacent vertices $a, b$ and two disjoint non-empty independent sets $L, R$ (disjoint from $\{a, b\}$) such that:*
- *all edges between $L$ and $R \cup \{a, b\}$ are present (forming $K_{\{a,b\}\cup R, L}$), and no edge connects $L \cup R$ to any vertex outside $L \cup R \cup \{a, b\}$;*
- *in a sequential coloring of $H$ along an ordering $\pi$ in which $a, b$ are both colored after all previously colored neighbors of $\{a, b\}$ outside $L \cup R$, the external already-colored neighbors of $a$ and of $b$ carry the exact same set of colors $F \subseteq \mathbb{Z}_{\ge 1}$.*

*Then `SEQ` assigns $c(a) = c(b) \notin F$ (even when vertices of $L \cup R$ and $\{a, b\}$ are arbitrarily interleaved in $\pi$, and regardless of when vertices outside $L \cup R \cup \{a, b\}$ appear).*

*Proof.* Without loss of generality, $a$ precedes $b$ in $\pi$. Let $U_1$ be the set of colors assigned to vertices of $L$ that precede $a$ in $\pi$, and let $U_2$ be the set of colors assigned to vertices of $L$ strictly between $a$ and $b$ in $\pi$. Since $a$'s neighbors preceding $a$ have color set $F \cup U_1$, `SEQ` sets
$$c(a) = \min\bigl(\mathbb{Z}_{\ge 1} \setminus (F \cup U_1)\bigr).$$
Every vertex $x \in L$ colored between $a$ and $b$ is adjacent to $a$, so $c(x) \ne c(a)$; hence $c(a) \notin U_2$. Therefore $c(a) \notin F \cup U_1 \cup U_2$, while every integer $m \in \{1, \dots, c(a) - 1\}$ lies in $F \cup U_1 \subseteq F \cup U_1 \cup U_2$. Since $b$'s neighbors preceding $b$ have color set $F \cup U_1 \cup U_2$, `SEQ` sets
$$c(b) = \min\bigl(\mathbb{Z}_{\ge 1} \setminus (F \cup U_1 \cup U_2)\bigr) = c(a). \quad \square$$

*(Corollary — Crown Forcing Gadget $C_s^{\mathrm{forc}}$:)* For any integer $s \ge 3$, let $C_s = K_{s, s} - M_s$ have vertices $\{a_1, \dots, a_s, b_1, \dots, b_s\}$ and edges $\{\{a_i, b_j\} : 1 \le i, j \le s,\ i \ne j\}$. Note $\chi(C_s) = 2$ (color all $a_i \mapsto 1$, all $b_j \mapsto 2$). Attach disjoint bipartite blocks $H_i = (L_i, R_i)$ with $|L_i| = |R_i| = r_i$ and all edges between $L_i$ and $R_i \cup \{a_i, b_i\}$ (no other edges leaving $L_i \cup R_i$), with strict separation $r_1 \gg r_2 \gg \dots \gg r_s$ so every `SL`-ordering deletes $L_s \cup R_s \cup \{a_s, b_s\}$, then $L_{s-1} \cup R_{s-1} \cup \{a_{s-1}, b_{s-1}\}$, …, then $L_1 \cup R_1 \cup \{a_1, b_1\}$ (after the rest of the graph, whose core is joined to all of $V(C_s)$ and has no edges to any $L_i \cup R_i$).

1. **Lower bound (every `SL`-ordering):** In reverse coloring order, block $1, 2, \dots, s$ are colored in sequence (with no vertex of the core colored yet). By induction on $i = 1, \dots, s$ and Lemma A (with $F_i = \{c_1, \dots, c_{i-1}\}$ since $a_i$ is adjacent to $\{b_1, \dots, b_{i-1}\}$ and $b_i$ to $\{a_1, \dots, a_{i-1}\}$), we get $c(a_i) = c(b_i) = c_i \notin \{c_1, \dots, c_{i-1}\}$. Hence $V(C_s)$ uses **$s$ distinct colors** $\{c_1, \dots, c_s\}$ (all forbidden on the core)!
2. **Upper bound (witness `SL`-ordering):** For $i = s, s-1, \dots, 1$, when block $i$ starts, $(|R_i|, |L_i|) = (r_i, r_i)$ and each $a_i, b_i$ has $e_i = i - 1$ remaining edges to $\{a_{i'}, b_{i'} : i' < i\}$. Tracking $(r, l) = (|R_i|, |L_i|)$, we have $\deg(R_i) = l$, $\deg(L_i) = r + 2$, $\deg(a_i) = \deg(b_i) = l + e_i$:
   - Delete $2$ vertices from $R_i$ (at $(r_i, r_i)$ and $(r_i - 1, r_i)$, $l = r_i \le r + 2$ and $l \le l + e_i$).
   - For $m = r_i, r_i - 1, \dots, 3$, alternate deleting $1$ from $L_i$ (at $(m-2, m)$: $\deg(L_i) = m = \deg(R_i) \le m + e_i$) and $1$ from $R_i$ (at $(m-2, m-1)$: $\deg(R_i) = m - 1 < m = \deg(L_i)$ and $\le m - 1 + e_i$).
   - At $(0, 2)$, delete $1$ from $L_i$ ($2 \le 2 + e_i$).
   - At $(0, 1)$, if $i \ge 2$ ($e_i \ge 1$), delete the last vertex of $L_i$ ($2 \le 1 + e_i$), then $a_i$, then $b_i$ (degree $e_i < r_{i-1}$); if $i = 1$ ($e_1 = 0$), delete $a_1$ (deg $1$), then $b_1$ (deg $1$), then the last vertex of $L_1$ (deg $0$).

   In reverse coloring order: $L_1^{\mathrm{last}} \mapsto 1$, $a_1, b_1 \mapsto 2$, remaining $L_1 \mapsto 1$, $R_1 \mapsto 2$; $a_2, b_2 \mapsto 1$, $L_2 \mapsto 2$, $R_2 \mapsto 1$; and for every $i \in \{3, \dots, s\}$, $a_i, b_i \mapsto i$ (seeing $\{1, \dots, i-1\}$ on $C_s$ and no edges to any $H_{i'}$ with $i' < i$), $L_i \mapsto 1$, $R_i \mapsto 2$. Thus $V(C_s)$ receives **exactly $\{1, \dots, s\}$**, and all $L_i, R_i$ receive $\{1, 2\} \subseteq \{1, \dots, s\}$!

### Lemma B (Exact $3/2$-Amplifier $D_3^{\circ k}$ on Layered Graphs)

For any fixed integer $k \ge 0$ and any finite graph $G$, define the **abstract layered graph** $\mathcal{D}_3^{\circ k}(G)$ recursively:
- $\mathcal{D}_3^{\circ 0}(G) = G$ (one layer, containing $G$).
- Given $\mathcal{D}_3^{\circ (k-1)}(G)$ with $3^{k-1}$ ordered layers, construct $\mathcal{D}_3^{\circ k}(G)$ from $6$ vertex-disjoint copies $G'_{i, c}$ ($i \in \{1, 2, 3\}$, $c \in \{a, b\}$) of $\mathcal{D}_3^{\circ (k-1)}(G)$ by adding all edges between $G'_{i, c}$ and $G'_{j, c'}$ whenever $i \ne j$ and $c \ne c'$. Order its $3^k$ layers so that layer $(i - 1) \cdot 3^{k-1} + j$ ($i \in \{1, 2, 3\}$, $j \in \{1, \dots, 3^{k-1}\}$) pairs the $j$-th layer of $G'_{i, a}$ with the $j$-th layer of $G'_{i, b}$ (grouping layers $(i-1)\cdot 3^{k-1}+1, \dots, i\cdot 3^{k-1}$ as meta-layer $i$).

*(In the concrete `SL-SEQ` graph below, each leaf copy of $G$ is replaced by a core copy of $B_0^{\mathrm{core}} = \bigoplus_{i \in I_B} G_i$, with private $D_{u, s}$ attachments scaled by an $O(1)$ factor per meta-layer so **every** `SL`-ordering colors meta-layer $1$ completely before meta-layer $2$, and meta-layer $2$ completely before meta-layer $3$, recursively at all $k$ levels — while `D_{u, s}` attachments have zero edges to any other vertex and always receive colors in $\{1, 2\}$!)*

**Claims:** Let $X = \chi(B_0^{\mathrm{core}}) \ge 3$, and let $F \subseteq \mathbb{Z}_{\ge 1}$ be any finite set of colors already blocked on **every** core vertex of $\mathcal{D}_3^{\circ k}(B_0^{\mathrm{core}})$ (and no colors outside $F$ are blocked). Let $\iota : \mathbb{Z}_{\ge 1} \xrightarrow{\sim} \mathbb{Z}_{\ge 1} \setminus F$ be the unique strictly increasing bijection.

1. **Chromatic number:** $\chi(\mathcal{D}_3^{\circ k}(B_0^{\mathrm{core}})) = 2^k X$.
   *Proof (induction on $k$):* Base $k = 0$ is immediate. Step $k \ge 1$: writing $Y = \chi(\mathcal{D}_3^{\circ (k-1)}(B_0^{\mathrm{core}})) = 2^{k-1} X$, coloring all three $c = a$ copies with $\{1, \dots, Y\}$ and all three $c = b$ copies with $\{Y+1, \dots, 2Y\}$ gives $\chi \le 2Y$ (since edges only link $c = a$ to $c = b$). For the lower bound, take any proper coloring with color sets $S_{i, c}$ ($|S_{i, c}| \ge Y$); set $U = \bigcup_{i, c} S_{i, c}$ and $T = (\bigcup_i S_{i, a}) \cap (\bigcup_i S_{i, b})$. Any color in $T$ can appear in only **one** index $i$ (since $S_{i, a} \cap S_{j, b} = \emptyset$ for $i \ne j$), hence in at most $2$ of the six sets $S_{i, c}$; any color in $U \setminus T$ lies in at most $3$ of them. Thus $6Y \le \sum_{i, c} |S_{i, c}| \le 3|U \setminus T| + 2|T| = 3|U| - |T| \le 3|U|$, so $|U| \ge 2Y = 2^k X$. $\square$

2. **Lower bound on `SEQ` (every meta-layer-respecting ordering):** In **every** coloring ordering $\pi$ in which every vertex of meta-layer $1$ precedes every vertex of meta-layer $2$, which precedes every vertex of meta-layer $3$ (recursively within each $G'_{i, c}$), `SEQ` uses **at least $3^k X$ distinct colors** on $\mathcal{D}_3^{\circ k}(B_0^{\mathrm{core}})$!
   *Proof (induction on $k$, simultaneously for all finite blocked sets $F$):* Notice first that shifting via the order-isomorphism $\iota : \mathbb{Z}_{\ge 1} \xrightarrow{\sim} \mathbb{Z}_{\ge 1} \setminus F$ maps every `SEQ` decision identically, so it suffices to prove the claim for $F = \emptyset$.
   - Base $k = 0$: any proper coloring of $B_0^{\mathrm{core}}$ uses $\ge \chi(B_0^{\mathrm{core}}) = X$ colors.
   - Step $k \ge 1$: let $Y = 3^{k-1} X$, and let $S_{i, c}$ be the set of colors assigned by `SEQ` to $G'_{i, c}$. Because no edges connect $G'_{1, a}$ and $G'_{1, b}$, both are colored with $F = \emptyset$ blocked; by the induction hypothesis, $|S_{1, a}| \ge Y$ and $|S_{1, b}| \ge Y$. Moreover, any `SEQ` coloring with $F = \emptyset$ produces a gap-free initial segment of $\mathbb{Z}_{\ge 1}$ (if a vertex receives color $m > 1$, it must have neighbors of every color $1, \dots, m-1$), so $S_{1, a} = \{1, \dots, \alpha\}$ and $S_{1, b} = \{1, \dots, \beta\}$ with $\alpha, \beta \ge Y$.
   - By symmetry between $a$ and $b$, assume without loss of generality that **$\alpha \ge \beta$**.
   - When $G'_{2, b}$ is colored, its only already-colored external neighbors lie in $G'_{1, a}$ (no edges to $G'_{1, b}$ or $G'_{2, a}$), so the blocked set is exactly $S_{1, a} = \{1, \dots, \alpha\}$. By the induction hypothesis (with $F = \{1, \dots, \alpha\}$), $|S_{2, b}| \ge Y$, and every color in $S_{2, b}$ is $\ge \alpha + 1 > \beta$, so **$S_{1, b} \cap S_{2, b} = \emptyset$**!
   - When $G'_{3, a}$ is colored, its already-colored external neighbors are all of $G'_{1, b}$ and all of $G'_{2, b}$ (no edges to $G'_{1, a}, G'_{2, a}, G'_{3, b}$), so the blocked set is $S_{1, b} \cup S_{2, b}$. By the induction hypothesis (with $F = S_{1, b} \cup S_{2, b}$), $|S_{3, a}| \ge Y$, and $S_{3, a}$ is disjoint from both $S_{1, b}$ and $S_{2, b}$.
   - Therefore $S_{1, b}$, $S_{2, b}$, and $S_{3, a}$ are **pairwise disjoint**, giving
     $$|S_{1, b} \cup S_{2, b} \cup S_{3, a}| = |S_{1, b}| + |S_{2, b}| + |S_{3, a}| \ge 3Y = 3^k X. \quad \square$$

3. **Upper bound on `SEQ` (witness ordering):** Given any ordering $\pi_0$ of $B_0^{\mathrm{core}}$ on which `SEQ` uses exactly $X$ colors (namely our Phase 4–1 ordering from `sl-seq-exact-color`), recursively color $G'_{1, a}$ and $G'_{1, b}$ (each uses $\iota(\{1, \dots, 3^{k-1} X\})$), then $G'_{2, a}$ and $G'_{2, b}$ (both see $\iota(\{1, \dots, 3^{k-1} X\})$ blocked, so both use $\iota(\{3^{k-1} X + 1, \dots, 2 \cdot 3^{k-1} X\})$), then $G'_{3, a}$ and $G'_{3, b}$ (both see $\iota(\{1, \dots, 2 \cdot 3^{k-1} X\})$ blocked, so both use $\iota(\{2 \cdot 3^{k-1} X + 1, \dots, 3^k X\})$). Thus `SEQ` uses **exact** color set $\iota(\{1, \dots, 3^k X\})$! $\square$

*(Remark: Notice that in part 3, we allow `G'_{i, a}` and `G'_{i, b}` within the same meta-layer to be colored sequentially — and in part 2, they can be arbitrarily interleaved because there are zero edges between them!)*

---

## 3. Proof of the Theorem

### 3.1. Upper Bound ($\in \mathrm{P}^{\mathrm{NP}}_{\parallel}$)

Given $G = (V, E)$ with $n = |V|$, accept immediately if $n = 0$. Otherwise, submit $2n$ non-adaptive parallel `NP` queries for $k = 1, \dots, n$: `χ(G) ≤ k` (witness: proper $k$-coloring) and `sl(G) ≤ k` (witness: permutation $\pi$ passing `SL` min-degree checks in $O(n^2)$ time with $|\mathrm{SEQ}(G, \pi)| \le k$). Recover both minima and accept iff $q \cdot \mathrm{sl}(G) \le p \cdot \chi(G)$.

### 3.2. Lower Bound ($\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Hardness)

Fix rational $r = p/q > 1$ ($p > q \ge 1$, $\gcd(p, q) = 1$). Since $(3/2)^k \to \infty$, let $k \ge 1$ be the smallest integer with $q \cdot 3^k \ge p \cdot 2^k$. Set constants (depending **only** on $r$):
$$M = 3^k - 2^k \ge 1, \qquad a = p - q \ge 1, \qquad b = q \cdot 3^k - p \cdot 2^k \ge 0, \qquad s = \lfloor 2p/q \rfloor + 1 \ge 3.$$
Notice the two exact identities:
$$a \cdot 2^k + b = qM, \qquad a \cdot 3^k + b = pM,$$
and the two exact inequalities:
$$0 < qs - 2p \le q < 2q \le pqM.$$
(The last uses $p \ge 2$ and $M \ge 1$; the second uses $s \le 2p/q + 1 \implies qs - 2p \le q$.)

Given $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$ and instance $x$, apply Lemma 3 to get monotone 3-CNF formulas $(\varphi_1, \dots, \varphi_{2d})$ ($d \ge 1$) with $t = |\{i : \varphi_i \in \mathrm{SAT}\}|$ odd iff $x \in L$, and Lemma 4 to get graphs $G_1, \dots, G_{2d}$. Let:
- $B_0^{\mathrm{core}} = \bigoplus_{j=1}^d G_{2j-1}$, with $X = \chi(B_0^{\mathrm{core}}) \ge 3d \ge 3$;
- $A_0^{\mathrm{core}} = \bigoplus_{j=1}^d G_{2j}$, with $Y = \chi(A_0^{\mathrm{core}}) \in \{X, X+1\}$, where **$Y - X = 1 \iff t$ is odd**.

Let $T = a \cdot 3^k + b \ge 1$ be the total number of layers in the core of $B_0^{\mathrm{bad}}$ below. Set the total core-vertex bound
$$N = 2s + (a \cdot 6^k + b)|V(B_0^{\mathrm{core}})| + 2 + qM|V(A_0^{\mathrm{core}})|, \qquad C = N + 10.$$
Since $k, a, b, s, q, M$ are fixed constants for fixed $r$, $N$ and $C$ are **linear** in the input size!

#### Gadget 1: $B_0^{\mathrm{bad}}$ (with $\chi = qMX + 2$ and $\mathrm{sl} = pMX + s$)

Form the core of $B_0^{\mathrm{bad}}$ by taking:
- $a$ vertex-disjoint copies of $\mathcal{D}_3^{\circ k}(B_0^{\mathrm{core}})$ (each contributing $3^k$ ordered layers) and $b$ vertex-disjoint copies of $B_0^{\mathrm{core}}$ (each contributing $1$ layer), for $T = a \cdot 3^k + b$ ordered layers $\mathcal{L}_1, \dots, \mathcal{L}_T$ in total;
- complete graph joins between every pair of distinct blocks (among the $a + b$ blocks);
- a disjoint crown graph $C_s = K_{s, s} - M_s$ completely joined to **all** core vertices in $\mathcal{L}_1 \cup \dots \cup \mathcal{L}_T$.

Now attach degree-forcing gadgets (with **zero** edges to any vertex outside their own attachment):
1. To every vertex $u \in V_i^{(g)}$ ($g \in \{1, 2, 3, 4\}$) inside layer $\mathcal{L}_\ell$ ($\ell \in \{1, \dots, T\}$), attach a private Rothe gadget $D_{u, s_{\ell, g}}$ with scale
   $$s_{\ell, g} = 10^{4(T - \ell) + (4 - g)} C.$$
   *(Notice $s_{\ell, 4} = 10^{4(T-\ell)} C$, $s_{\ell, 3} = 10 s_{\ell, 4}$, $s_{\ell, 2} = 10 s_{\ell, 3}$, $s_{\ell, 1} = 10 s_{\ell, 2}$, and $s_{\ell-1, 4} = 10 s_{\ell, 1}$! Since $T$ is a fixed constant depending only on $r$, $s_{1, 1} = 10^{4T - 1} C = O_r(N)$, so $B_0^{\mathrm{bad}}$ has $O_r(N^2)$ vertices!)*
2. To each pair $\{a_i, b_i\}$ of $C_s$ ($i \in \{1, \dots, s\}$), attach a crown forcing block $H_i = (L_i, R_i)$ of size $|L_i| = |R_i| = r_i$, with scale
   $$r_i = 10^{4T + 4(s - i + 1)} C.$$

*(Degree-separation check: for every $\ell \in \{1, \dots, T\}$ and $g \in \{1, 2, 3, 4\}$, every vertex in layer $\mathcal{L}_\ell$ with group $g$ has initial degree $\le 2 s_{\ell, g} + N < 10 s_{\ell, g}$ [the minimum initial degree of any vertex in higher group $g - 1$ or earlier layer $\mathcal{L}_{\ell - 1}$]; every vertex in $\mathcal{L}_1$ has initial degree $\le 2 s_{1, 1} + N < 10 s_{1, 1} < r_s$; and for $i \ge 2$, every vertex in $H_i \cup \{a_i, b_i\}$ has initial degree $\le r_i + N < 10^4 r_i = r_{i-1}$!)*

- **Chromatic number:** By Lemma B(1) and additivity of complete joins, $\chi(B_0^{\mathrm{bad}}) = \chi(C_s) + a \cdot 2^k X + b \cdot X = 2 + qMX$. (Each $D_{u, s_{\ell, g}}$ extends with two colors in $\{1, 2, 3\} \setminus \{c(u)\}$, and each $L_i, R_i$ with $L_i \mapsto 3, R_i \mapsto 1$, since $qMX + 2 \ge 3$.)
- **Lower bound $\mathrm{sl}(B_0^{\mathrm{bad}}) \ge pMX + s$ (every `SL`-ordering):** By the strict scale separation above, every `SL`-ordering deletes $\mathcal{L}_T, \mathcal{L}_{T-1}, \dots, \mathcal{L}_1$ strictly in order, then $H_s \cup \{a_s, b_s\}, \dots, H_1 \cup \{a_1, b_1\}$ strictly in order! In reverse coloring order:
  1. First $V(C_s)$ receives at least $s$ distinct colors $F_0$ (Lemma A Corollary).
  2. Next the $a + b$ blocks are colored strictly sequentially (each block sees the exact color set $F$ of all earlier blocks plus $F_0$ blocked, with no edges from any $D_{u, s_{\ell, g}}$ to any other core vertex). By Lemma B(2) (applied with the blocked set $F$ accumulated from $C_s$ and all previous blocks!), each $\mathcal{D}_3^{\circ k}(B_0^{\mathrm{core}})$ block introduces at least $3^k X$ **new** colors not in $F$, and each $B_0^{\mathrm{core}}$ block introduces at least $X$ **new** colors not in $F$.
  3. Total colors used: $\ge s + a \cdot 3^k X + b \cdot X = pMX + s$!
- **Upper bound $\mathrm{sl}(B_0^{\mathrm{bad}}) \le pMX + s$ (witness `SL`-ordering):** Delete each layer $\mathcal{L}_\ell$ ($\ell = T, \dots, 1$) in Phases 1–4 (Groups 4, 3, 2, 1, deleting $D_{u, s_{\ell, g}} \setminus \{u\}$ before each $u$ via the Helper Claim — every core vertex stays adjacent to all $2s \ge 6$ vertices of $C_s$ throughout, so $\deg_{\mathrm{out}}(u) \in [6, N]$ and $N < C \le s_{\ell, g}$!). Within each layer $\mathcal{L}_\ell$, order each core copy $B_0^{\mathrm{core}}$ identically to `sl-seq-exact-color` (Groups 1–4 with SAT indices first in Group 3, then UNSAT indices in increasing order, triggering reserved colors on $w_{1,1}$). Wait: **check Group 3 color reservation when a block $\mathcal{D}_3^{\circ k}(B_0^{\mathrm{core}})$ contains $2^k$ copies of $B_0^{\mathrm{core}}$ in the SAME layer $\mathcal{L}_\ell$!**
  - Within a single layer $\mathcal{L}_\ell$, all core copies $B_0^{\mathrm{core}}$ lying in $\mathcal{L}_\ell$ are **pairwise non-adjacent** (remember in $\mathcal{D}_3$, edges only join distinct meta-layers $i \ne j$!). Therefore they do **not** interfere with each other at all — each copy sees the **exact same** blocked set $F$ (from $C_s$ and strictly earlier layers $\mathcal{L}_1, \dots, \mathcal{L}_{\ell - 1}$), so each copy independently runs the exact `sl-seq-exact-color` witness order using the first $X$ elements of $\mathbb{Z}_{\ge 1} \setminus F$!
  - And within each $B_0^{\mathrm{core}}$ copy, every $D_{u, s_{\ell, g}}$ (no edges to $C_s$ or any other core vertex; $c(u) \ge s + 1 \ge 4$) receives colors from $\{1, 2\} \subseteq \{1, \dots, s\}$!
  - Finally delete $H_s \cup \{a_s, b_s\}, \dots, H_1 \cup \{a_1, b_1\}$ via the Lemma A Corollary schedule ($C_s$ gets $\{1, \dots, s\}$, all $L_i, R_i$ get $\{1, 2\}$).
  - By Lemma B(3), the $a$ blocks of $\mathcal{D}_3^{\circ k}(B_0^{\mathrm{core}})$ and $b$ blocks of $B_0^{\mathrm{core}}$ use exact disjoint slices of sizes $3^k X$ and $X$ above $\{1, \dots, s\}$, for a total of **$s + a \cdot 3^k X + b \cdot X = pMX + s$** colors!

#### Gadget 2: $A_0^{\mathrm{good}}$ (with $\chi = \mathrm{sl} = qMY + 2$)

Take $qM$ copies of $A_0^{\mathrm{core}}$ (i.e., $qMd$ graphs $G_{2j}$ repeated $qM$ times, sorted in monotone order with all $qM \cdot s_A$ SAT copies first and all $qM \cdot u_A$ UNSAT copies last), completely joined to each other and to $K_2 = \{p_0, q_0\}$, with uniform `D_{u, s_g}` scales $s_4 = C, s_3 = 10C, s_2 = 100C, s_1 = 1000C, s_0 = 10^4 C$ (exact copy of Gadget 1 of `rothe-cjtcs2000.001-sl-seq-exact-color` with $d' = qMd$!). This immediately gives:
$$\chi(A_0^{\mathrm{good}}) = \mathrm{sl}(A_0^{\mathrm{good}}) = qMY + 2.$$

#### Final Graph $H = B_0^{\mathrm{bad}} \sqcup A_0^{\mathrm{good}}$

By Lemma 1:
$$\chi(H) = \max(qMX + 2,\ qMY + 2) = qMY + 2, \qquad \mathrm{sl}(H) = \max(pMX + s,\ qMY + 2).$$
Since $q \cdot (qMY + 2) \le p \cdot (qMY + 2)$ always (as $q < p$):
$$H \in \mathrm{SL\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX} \iff q(pMX + s) \le p(qMY + 2) \iff qs - 2p \le pqM(Y - X).$$
- **If $x \in L$ ($t$ odd):** $Y - X = 1$, and $qs - 2p \le q < pqM = pqM(Y - X)$, so $H \in \mathrm{SL\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX}$.
- **If $x \notin L$ ($t$ even):** $Y - X = 0$, and $qs - 2p > 0 = pqM(Y - X)$, so $H \notin \mathrm{SL\text{-}SEQ\text{-}r\mathrm{\text{-}APPROX}}$.

Thus $x \in L \iff H \in \mathrm{SL\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX}$, completing the proof. $\square$

---

## 4. Verification

Run `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-sl-seq-approx-theta2p/verify.py` (pure integer arithmetic, zero floats/`Fraction`/`Decimal`/division operators, AST-self-audited). It verifies:
- Lemma A (Twin-Forcing Lemma) exhaustively over all `6! = 720` permutations of `K_{4, 2}` for arbitrary external color sets `F ∈ {∅, {1}, {2}, {1, 3}, {2, 4}}`.
- Lemma A Corollary (`C_s^{forc}` explicit graph with `H_1, ..., H_s` attached, `s ∈ {3, 4, 5}`): exact `is_valid_sl_order` and `SEQ` color count `= s` on `C_s` and `{1, 2}` on all `L_i, R_i`.
- Lemma B (`D_3^{\circ k}` for `k = 1` and `k = 2` on `K_3`, `C_5`, `P_4`, and `K_2` cores, across shifted blocked sets `F ∈ {∅, {1}, {2}, {1, 3, 5}}`): verifies the `6`-coloring upper bound for `D_3(K_3)` and exact layered `SEQ` counts (`9` for `D_3(K_3)` and `D_3(C_5)`, `6` for asymmetric `P_4`, `18` for `D_3^{\circ 2}(K_2)`; the `χ` lower bounds follow from Lemma B(1)).
- Rational parameter identities and exact parity threshold `qs - 2p ≤ pqM(Y - X) ⇔ Y - X = 1` across `12` fixed rationals `r = p/q ∈ {3/2, 4/3, 5/4, 7/5, 5/3, 2/1, 7/3, 5/2, 3/1, 10/3, 4/1, 11/2}` and `X = 3..20`, plus exact degree-separation inequalities for `s_{\ell, g}` and `r_i`.
