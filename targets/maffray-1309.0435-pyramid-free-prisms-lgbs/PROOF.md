# Proof: `Odd prism`, `Even prism`, and `LGBS K_4` Are `NP`-Complete in Pyramid-Free Graphs

## Definitions (verbatim from `arXiv:1309.0435`, `Reco-artemis-new.tex`)
- **Pyramid** (`L293–307`): a triangle $\{b_1, b_2, b_3\}$, an apex $a$, and three chordless paths $P_1, P_2, P_3$ from $a$ to $b_1, b_2, b_3$ respectively, vertex-disjoint except at $a$, with no edges between them other than those in the triangle and the paths, and at most one path of length $1$. In particular, **the apex $a$ has three pairwise non-adjacent neighbors** (so $a$ is the center of an induced claw $K_{1,3}$), and the three paths $P_1, P_2, P_3$ are vertex-disjoint outside $\{a\}$.
- **Prism** (`L131–138`): two vertex-disjoint triangles $\{a_1, a_2, a_3\}$ and $\{b_1, b_2, b_3\}$ together with three vertex-disjoint chordless paths $P_1, P_2, P_3$ where $P_i$ joins $a_i$ to $b_i$ (length $\ge 1$), with no edges other than those in the two triangles and the three paths. A prism is **odd** (resp. **even**) if all three paths $P_1, P_2, P_3$ have odd (resp. even) length.
- **$\mathrm{LGBS}\,K_4$** (`L860–903`, `L1176–1194`): the line-graph $F = L(R)$ of a bipartite subdivision $R$ of $K_4$. The four degree-$3$ vertices $a, b, c, d$ of $R$ give four **distinct** *basic* triangles $T_x = \{v_{xy} : y \neq x\}$ in $F$ (distinct since $|T_x| = 3$ and $|T_x \cap T_y| \le 1$ for $x \neq y$, with $v_{xy} = v_{yx}$ precisely when edge $xy$ of $K_4$ is unsubdivided in $R$), joined by six pairwise vertex-disjoint chordless paths $R_{xy}$ between $v_{xy}$ and $v_{yx}$ (of length $\ge 0$ in $F$), whose only inter-path edges are the edges of the four basic triangles (`L895–903`). The subdivided edge $xy$ in $R$ has length $\ell_{xy} = |E(R_{xy})| + 1$. Since $R$ is a subdivision of $K_4$, $R$ is bipartite if and only if every cycle of $K_4$ has even total length in $R$, equivalently every triangle $\{x, y, z\} \subseteq \{a, b, c, d\}$ satisfies
  $$(|E(R_{xy})| + 1) + (|E(R_{xz})| + 1) + (|E(R_{yz})| + 1) \equiv 0 \pmod{2}.$$
  (Note also that any bipartite graph is triangle-free, so every bipartite subdivision $R$ of $K_4$ is automatically a *proper* subdivision of $K_4$, i.e., has at least one subdivided edge; and every $\mathrm{LGPS}\,K_4$ — line-graph of a proper subdivision of $K_4$ — has at least four distinct basic triangles.)

## NP Membership
All three decision problems lie in `NP`:
- For **odd/even prism**: a witness consists of two vertex-disjoint triangles and three chordless paths (at most $|V(G)|$ vertices total); verifying inducedness, endpoint matching, vertex-disjointness, and path-length parity takes polynomial time.
- For **$\mathrm{LGBS}\,K_4$**: a witness consists of six pairwise vertex-disjoint chordless paths $R_{xy}$ ($\{x, y\} \in \binom{\{a,b,c,d\}}{2}$) of length $\ge 0$ with endpoints $v_{xy}, v_{yx}$ (where length $0$ means $v_{xy} = v_{yx}$), whose only inter-path edges are the edges of the four basic triangles $T_x = \{v_{xy} : y \neq x\}$ (`Reco-artemis-new.tex:L902–903`); verifying inducedness, pairwise vertex-disjointness of the six paths, the exact edge set, and the four triangle-parity equations in $R$ takes polynomial time.

## Shared Pyramid-Freeness Criterion
**Lemma 1 (Claw-Free / 2-Cut Criterion).** *Let $G$ be obtained from a graph $H$ by adding a disjoint finite subgraph $W$ such that:*
1. *Every vertex $w \in W$ is claw-free in $G$ (i.e., $N_G(w)$ contains no independent set of size $3$).*
2. *There is a subset $S \subseteq W$ of size $|S| = 2$ such that every edge between $V(H)$ and $W$ has its endpoint in $S$ (so $S$ separates $V(H)$ from $W \setminus S$).*
3. *Every triangle of $G$ is contained in $W$.*

*Then $G$ is **pyramid-free**.*

*Proof.* Suppose for contradiction that $G$ contains a pyramid with base triangle $T$, apex $y$, and paths $Q_1, Q_2, Q_3$ from $y$ to the three vertices of $T$. By condition (3), $T \subseteq W$. By condition (1), no vertex of $W$ has three pairwise non-adjacent neighbors in $G$, so $y \notin W$; hence $y \in V(H)$. Since $Q_1, Q_2, Q_3$ start at $y \in V(H)$ and end at three distinct vertices of $T \subseteq W$, each path $Q_r$ must contain at least one vertex of $S$ (by condition (2)). Because $Q_1, Q_2, Q_3$ are pairwise vertex-disjoint outside $\{y\}$ and $y \notin S$, this forces $|S| \ge 3$, contradicting $|S| = 2$. $\square$

*(In all three gadget constructions below, every vertex $w \in W$ has $\deg_G(w) \le 3$, and whenever $\deg_G(w) = 3$, two of its neighbors lie in the same triangle and are adjacent; thus $\alpha(N_G(w)) \le 2$ holds trivially for every $w \in W$.)*

## Self-Contained Base Hardness (Reduction from `3SAT`)

**Lemma 2 (`3SAT` $\le_p$ Triangle-Free `Induced Odd/Even Path`).** *Given any `3SAT` formula $\Phi = C_1 \wedge \dots \wedge C_m$ over variables $x_1, \dots, x_n$ ($n \ge 1, m \ge 1$), where each clause $C_j = L_j^1 \vee L_j^2 \vee L_j^3$ is a disjunction of three literals in $\{x_1, \dots, x_n, \overline{x}_1, \dots, \overline{x}_n\}$ (allowing repeated or complementary literals), one can construct in linear time a connected **triangle-free** graph $H(\Phi)$ with distinct non-adjacent vertices $s, t \in V(H(\Phi))$ such that:*
1. *Letting $r \in [0, 3m]$ be the number of negative literal occurrences in $\Phi$,*
   $$|V(H(\Phi))| = 14n + 6m + 2r - 2, \qquad |E(H(\Phi))| = 20n + 14m + 2r - 3.$$
2. *$\Phi$ is satisfiable $\iff$ $H(\Phi)$ contains an induced **odd** $s$-$t$ path.*
3. *Letting $H^+(\Phi)$ be obtained from $H(\Phi)$ by adding one new degree-$1$ vertex $s^+$ adjacent only to $s$, $H^+(\Phi)$ is connected and triangle-free with $s^+ t \notin E(H^+(\Phi))$, $|V(H^+(\Phi))| = 14n + 6m + 2r - 1$, $|E(H^+(\Phi))| = 20n + 14m + 2r - 2$, and $\Phi$ is satisfiable $\iff$ $H^+(\Phi)$ contains an induced **even** $s^+$-$t$ path.*

*(Remark: the variable/clause chain adapts the two-vertex-hole construction of Maffray–Trotignon [`arXiv:1309.0435`, Theorem 11, `L1422–1585`] so that $H(\Phi) - \{o\}$ is bipartite while preserving all forcing properties via a $K_{2,2}$ cross-block in each variable gadget; the proof below is completely self-contained from `3SAT`.)*

*Proof.* Construct $H(\Phi)$ together with a vertex $2$-coloring $\chi : V(H(\Phi) - \{o\}) \to \{0, 1\}$ as follows:

- **Variable gadgets $G(x_i)$ ($i = 1, \dots, n$).** Create $12$ vertices partitioned by $\chi$:
  - color $0$: $u_i, w_i, f_i, \alpha'_i, \beta'_i, f'_i$;
  - color $1$: $\alpha_i, \beta_i, t_i, u'_i, w'_i, t'_i$.
  Add $16$ edges (all between color $0$ and color $1$):
  - top $6$-cycle: $u_i t_i, t_i w_i$ (length-$2$ true branch) and $u_i \alpha_i, \alpha_i f_i, f_i \beta_i, \beta_i w_i$ (length-$4$ false branch);
  - bottom $6$-cycle: $u'_i \alpha'_i, \alpha'_i t'_i, t'_i \beta'_i, \beta'_i w'_i$ (length-$4$ true branch) and $u'_i f'_i, f'_i w'_i$ (length-$2$ false branch);
  - complete bipartite cross-block $K_{2,2}$ on $\{t_i, t'_i\} \times \{f_i, f'_i\}$: edges $t_i f_i, t_i f'_i, t'_i f_i, t'_i f'_i$.
- **Variable-chain connectors ($i = 1, \dots, n - 1$).** Add degree-$2$ vertices $e_i$ (color $1$) with edges $w_i e_i, e_i u_{i+1}$, and $e'_i$ (color $0$) with edges $w'_i e'_i, e'_i u'_{i+1}$.
- **Clause gadgets $G(C_j)$ ($j = 1, \dots, m$).** Create vertices $c_j, d_j$ (both color $0$). For each literal slot $p \in \{1, 2, 3\}$ of $C_j$:
  - if $L_j^p = x_i$ (positive), add vertex $\ell_{j,p}$ (color $1$), path $c_j - \ell_{j,p} - d_j$, and cross edges $\ell_{j,p} f_i, \ell_{j,p} f'_i$;
  - if $L_j^p = \overline{x}_i$ (negative), add vertices $y_{j,p}, z_{j,p}$ (color $1$) and $\ell_{j,p}$ (color $0$), path $c_j - y_{j,p} - \ell_{j,p} - z_{j,p} - d_j$, and cross edges $\ell_{j,p} t_i, \ell_{j,p} t'_i$.
- **Clause-chain connectors.** Add edge $w'_n c_1$ (colors $1, 0$). For each $j = 1, \dots, m - 1$, add degree-$2$ vertex $g_j$ (color $1$) with edges $d_j g_j, g_j c_{j+1}$.
- **Parity-switch vertex $o$ and terminals $s, t$.** Add one vertex $o$ adjacent only to $u_1$ (color $0$) and $u'_1$ (color $1$), and set $s = w_n$ and $t = d_m$.

**Size, connectivity, triangle-freeness, and parity property.** Counting vertices and edges directly gives
$$|V(H(\Phi))| = 12n + 2(n - 1) + (5m + 2r) + (m - 1) + 1 = 14n + 6m + 2r - 2,$$
$$|E(H(\Phi))| = 16n + 4(n - 1) + (12m + 2r) + 1 + 2(m - 1) + 2 = 20n + 14m + 2r - 3,$$
and $H(\Phi)$ is clearly connected and linear-time constructible. Every edge of $H(\Phi) - \{o\}$ joins a color-$0$ vertex to a color-$1$ vertex, so $H(\Phi) - \{o\}$ is bipartite (hence triangle-free). Since $N(o) = \{u_1, u'_1\}$ and $u_1 u'_1 \notin E(H(\Phi))$, no triangle contains $o$; thus $H(\Phi)$ is **triangle-free**. Moreover, $s = w_n \neq d_m = t$ both have color $0$, so $st \notin E(H(\Phi))$.

Because $H(\Phi) - \{o\}$ is bipartite with $\chi(s) = \chi(t) = 0$:
- every $s$-$t$ path in $H(\Phi) - \{o\}$ has **even** length;
- every $s$-$t$ path in $H(\Phi)$ containing $o$ splits at $o$ into a path from $\{s, t\}$ (color $0$) to $u_1$ (color $0$, hence even length) and a path from $\{s, t\}$ (color $0$) to $u'_1$ (color $1$, hence odd length) in $H(\Phi) - \{o\}$, plus the two edges $u_1 o, o u'_1$, for total length $\text{even} + 2 + \text{odd} \equiv 1 \pmod{2}$ (**odd**).

Hence an $s$-$t$ path in $H(\Phi)$ has odd length **if and only if** it contains $o$.

**($\Rightarrow$) Satisfiability implies an induced odd $s$-$t$ path.** Let $\xi \in \{0, 1\}^n$ satisfy $\Phi$. Form a vertex subset $V(P) \subseteq V(H(\Phi))$ containing:
- $o$, all $e_i, e'_i$ ($1 \le i \le n - 1$), and all $g_j$ ($1 \le j \le m - 1$);
- for each $i = 1, \dots, n$: $\{u_i, t_i, w_i, u'_i, \alpha'_i, t'_i, \beta'_i, w'_i\}$ if $\xi_i = 1$, or $\{u_i, \alpha_i, f_i, \beta_i, w_i, u'_i, f'_i, w'_i\}$ if $\xi_i = 0$;
- for each $j = 1, \dots, m$: choose one index $p_j \in \{1, 2, 3\}$ such that $L_j^{p_j}$ evaluates to true under $\xi$, and include $\{c_j, \ell_{j,p_j}, d_j\}$ if $L_j^{p_j}$ is positive or $\{c_j, y_{j,p_j}, \ell_{j,p_j}, z_{j,p_j}, d_j\}$ if $L_j^{p_j}$ is negative.

Clearly these vertices span an $s$-$t$ path $P$ passing through $o$ (from $s = w_n$ along the top chain to $u_1$, through $u_1 - o - u'_1$, along the bottom chain to $w'_n$, across $w'_n c_1$, and along the clause chain to $d_m = t$). We verify $P$ has no chords:
- Inside each $G(x_i)$, if $\xi_i = 1$ then $f_i, f'_i \notin V(P)$, and if $\xi_i = 0$ then $t_i, t'_i \notin V(P)$, so none of the four $K_{2,2}$ cross-edges is induced, and each chosen top/bottom branch is an induced path.
- Between $G(C_j)$ and $G(x_i)$, if $L_j^{p_j} = x_i$ then $\xi_i = 1$ so $f_i, f'_i \notin V(P)$ (no edges from $\ell_{j,p_j}$ to $V(P) \cap G(x_i)$); if $L_j^{p_j} = \overline{x}_i$ then $\xi_i = 0$ so $t_i, t'_i \notin V(P)$ (again no edges from $\ell_{j,p_j}$ to $V(P) \cap G(x_i)$).
- All other edges join only consecutive vertices along $P$.

Thus $P$ is an induced $s$-$t$ path containing $o$, hence an induced **odd** $s$-$t$ path in $H(\Phi)$.

**($\Leftarrow$) An induced odd $s$-$t$ path implies satisfiability.** Let $P$ be an induced odd $s$-$t$ path in $H(\Phi)$. By the parity property above, $o \in V(P)$. Since $o \notin \{s, t\}$ and $N(o) = \{u_1, u'_1\}$, $P$ contains the $2$-edge subpath $u_1 - o - u'_1$. Deleting $o$ splits $P$ into two vertex-disjoint, **mutually anticomplete** induced paths $Q$ (starting at $u_1$) and $Q'$ (starting at $u'_1$) in $H(\Phi) - \{o\}$, whose other endpoints are $\{s, t\} = \{w_n, d_m\}$ in some order. In particular:
> **Common-Neighbor Exclusion:** *No vertex $v \in V(H(\Phi) - \{o\})$ adjacent to both a vertex of $Q$ and a vertex of $Q'$ can belong to $V(P)$* (whichever of $Q, Q'$ contained $v$ would have an edge to the other, violating anticompleteness of $Q$ and $Q'$).

*Claim A (Variable-chain forcing).* For every $i = 1, \dots, n$, $Q$ traverses $G(x_i)$ from $u_i$ to $w_i$ and $Q'$ traverses $G(x_i)$ from $u'_i$ to $w'_i$, either as
- **(True)** $Q$ uses $u_i - t_i - w_i$ and $Q'$ uses $u'_i - \alpha'_i - t'_i - \beta'_i - w'_i$, with $\alpha_i, f_i, \beta_i, f'_i \notin V(P)$ and $\ell_{j,p} \notin V(P)$ for every $(j, p)$ with $L_j^p = \overline{x}_i$; or
- **(False)** $Q$ uses $u_i - \alpha_i - f_i - \beta_i - w_i$ and $Q'$ uses $u'_i - f'_i - w'_i$, with $t_i, \alpha'_i, t'_i, \beta'_i \notin V(P)$ and $\ell_{j,p} \notin V(P)$ for every $(j, p)$ with $L_j^p = x_i$.

Moreover, for every $i < n$, $Q$ continues $w_i - e_i - u_{i+1}$ and $Q'$ continues $w'_i - e'_i - u'_{i+1}$; and at $i = n$, $Q$ terminates at $w_n = s$ while $Q'$ continues from $w'_n$ to $c_1$.

*Proof of Claim A.* Induct on $i = 1, \dots, n$. Assume the prefixes of $Q$ and $Q'$ have reached $u_i$ and $u'_i$ respectively, using only vertices in $\bigcup_{k < i} (V(G(x_k)) \cup \{e_k, e'_k\}) \cup \{u_i, u'_i\}$ (true for $i = 1$ since $Q$ starts at $u_1$ and $Q'$ starts at $u'_1$).
1. Since $u_i \notin \{s, t\}$ and $N(u_i) \setminus \{\text{pred}(u_i)\} = \{t_i, \alpha_i\}$ (where $\text{pred}(u_i)$ is $o$ for $i = 1$ or $e_{i-1}$ for $i \ge 2$), $Q$ leaves $u_i$ via exactly one of $t_i$ or $\alpha_i$ (the other cannot belong to $V(P)$, as $u_i$ already has degree $2$ in $P$). If $Q$ takes $\alpha_i$, then since $\alpha_i \notin \{s, t\}$ and $N(\alpha_i) = \{u_i, f_i\}$, $Q$ must continue $\alpha_i - f_i$. Thus $Q$ continues either $u_i - t_i$ (with $\alpha_i \notin V(P)$) or $u_i - \alpha_i - f_i$ (with $t_i \notin V(P)$).
2. Symmetrically, since $u'_i \notin \{s, t\}$ and $N(u'_i) \setminus \{\text{pred}(u'_i)\} = \{\alpha'_i, f'_i\}$, $Q'$ continues either $u'_i - \alpha'_i - t'_i$ (with $f'_i \notin V(P)$) or $u'_i - f'_i$ (with $\alpha'_i \notin V(P)$).
3. Because $Q$ and $Q'$ are anticomplete and $t_i f'_i, f_i t'_i \in E(H(\Phi))$, the mixed choices $\{t_i, f'_i\}$ and $\{f_i, t'_i\}$ are impossible. Thus either $t_i \in V(Q), t'_i \in V(Q')$ or $f_i \in V(Q), f'_i \in V(Q')$.
4. **If $t_i \in V(Q), t'_i \in V(Q')$:** By Common-Neighbor Exclusion applied to $t_i \in V(Q)$ and $t'_i \in V(Q')$, none of $f_i, f'_i$, nor any $\ell_{j,p}$ with $L_j^p = \overline{x}_i$, belongs to $V(P)$. Looking at $N(t_i) = \{u_i, w_i, f_i, f'_i\} \cup \{\ell_{j,p} : L_j^p = \overline{x}_i\}$ and $t_i \notin \{s, t\}$, the only available successor of $t_i$ in $Q$ is $w_i$. Likewise, $N(t'_i) = \{\alpha'_i, \beta'_i, f_i, f'_i\} \cup \{\ell_{j,p} : L_j^p = \overline{x}_i\}$ and $t'_i, \beta'_i \notin \{s, t\}$ force $Q'$ to continue $t'_i - \beta'_i - w'_i$. Finally, $N(\beta_i) = \{f_i, w_i\}$ with $f_i \notin V(P)$ and $\beta_i \notin \{s, t\}$, so $\beta_i$ has at most one neighbor in $V(P)$ and hence $\beta_i \notin V(P)$.
5. **If $f_i \in V(Q), f'_i \in V(Q')$:** Symmetrically, Common-Neighbor Exclusion applied to $f_i \in V(Q)$ and $f'_i \in V(Q')$ forbids $t_i, t'_i$, and every $\ell_{j,p}$ with $L_j^p = x_i$ from $V(P)$. Then $N(f_i)$ and $N(\beta_i)$ force $Q$ along $f_i - \beta_i - w_i$; $N(f'_i)$ forces $Q'$ along $f'_i - w'_i$; and $N(\beta'_i) = \{t'_i, w'_i\}$ with $t'_i \notin V(P)$ forces $\beta'_i \notin V(P)$.
6. For $i < n$, $w_i \notin \{s, t\}$ has $N(w_i) = \{t_i, \beta_i, e_i\}$ with one of $\{t_i, \beta_i\}$ its predecessor in $Q$ and the other not in $V(P)$, forcing $Q$ along $w_i - e_i - u_{i+1}$; symmetrically $N(w'_i) = \{\beta'_i, f'_i, e'_i\}$ forces $Q'$ along $w'_i - e'_i - u'_{i+1}$, completing the induction step. At $i = n$, $Q$ reaches $w_n = s$ and terminates there; hence $Q'$ must reach the remaining endpoint $t = d_m$, and since $w'_n \neq d_m$ has $N(w'_n) = \{\beta'_n, f'_n, c_1\}$ with one of $\{\beta'_n, f'_n\}$ its predecessor and the other not in $V(P)$, $Q'$ continues $w'_n - c_1$. $\square_{\text{Claim A}}$

Define $\xi \in \{0, 1\}^n$ by setting $\xi_i = 1$ in the (True) case of Claim A and $\xi_i = 0$ in the (False) case.

*Claim B (Clause-chain forcing).* $\xi$ satisfies every clause $C_j$ ($j = 1, \dots, m$).

*Proof of Claim B.* Let $U = \bigcup_{j=1}^m V(G(C_j)) \cup \{g_1, \dots, g_{m-1}\}$. Every edge between $U$ and $V(H(\Phi)) \setminus U$ is either $c_1 w'_n$ or an edge from some $\ell_{j,p}$ to $\{t_i, t'_i, f_i, f'_i\}$. By Claim A, every vertex in $\bigcup_{i=1}^n \{t_i, t'_i, f_i, f'_i\}$ is already either an internal vertex of $P$ (before $w_n, w'_n$) or excluded from $V(P)$. Therefore the suffix of $Q'$ starting at $c_1$ and ending at $d_m = t$ lies entirely inside $H(\Phi)[U]$. In $H(\Phi)[U]$, removing the three literal vertices $\{\ell_{j,1}, \ell_{j,2}, \ell_{j,3}\}$ separates $c_1$ (and $c_j$) from $d_m$ (and $d_j$) for each $j = 1, \dots, m$. Hence for every $j \in \{1, \dots, m\}$, $Q'$ must contain at least one literal vertex $\ell_{j,p_j}$ ($p_j \in \{1, 2, 3\}$). By Claim A:
- if $L_j^{p_j} = x_i$, then $\ell_{j,p_j} \in V(P)$ rules out the (False) case for $x_i$, so $\xi_i = 1$;
- if $L_j^{p_j} = \overline{x}_i$, then $\ell_{j,p_j} \in V(P)$ rules out the (True) case for $x_i$, so $\xi_i = 0$.

In both cases $L_j^{p_j}$ evaluates to true under $\xi$, so $\xi$ satisfies $\Phi$. $\square_{\text{Claim B}}$

Finally, attaching a degree-$1$ vertex $s^+$ adjacent only to $s = w_n$ produces $H^+(\Phi)$, which remains connected and triangle-free with $s^+ t \notin E(H^+(\Phi))$ (since $s^+ \neq t$ and $N(s^+) = \{s\} \not\ni t$). Induced $s$-$t$ paths $P$ in $H(\Phi)$ correspond bijectively to induced $s^+$-$t$ paths $s^+ - s - P$ in $H^+(\Phi)$, shifting length by $+1$ and flipping parity. This proves (3) and completes Lemma 2. $\square$

## Main Reductions (from Triangle-Free `(H, s, t)` with $st \notin E(H)$)

For any triangle-free graph $H$ and distinct non-adjacent vertices $s, t \in V(H)$, we build three graphs $G_{\mathrm{Odd}}(H, s, t)$, $G_{\mathrm{Even}}(H, s, t)$, and $G_{\mathrm{LGBS}}(H, s, t)$ by adding a disjoint constant-size gadget $W$ to $H$.

### 1. `Odd prism` in pyramid-free (even $(\text{pyramid}, \mathrm{LGPS}\,K_4)$-free) graphs
Define $G_{\mathrm{Odd}}(H, s, t)$ by adding six fresh vertices $W = \{a_1, a_2, a_3, b_1, b_2, b_3\}$ with $10$ edges forming two disjoint triangles $A = \{a_1, a_2, a_3\}$ and $B = \{b_1, b_2, b_3\}$, plus the four edges $a_1 s$, $b_1 t$, $a_2 b_2$, $a_3 b_3$.

- **Triangles:** $H$ is triangle-free; $N(a_1) \cap V(H) = \{s\}$, $N(b_1) \cap V(H) = \{t\}$, $N(a_2, a_3, b_2, b_3) \cap V(H) = \emptyset$; and $s \neq t$, $st \notin E(H)$. Thus no triangle contains a vertex of $H$ or mixes $A$ and $B$. Hence the **only** triangles of $G_{\mathrm{Odd}}$ are $A$ and $B$ (so $G_{\mathrm{Odd}}$ is trivially $\mathrm{LGPS}\,K_4$-free, as every $\mathrm{LGPS}\,K_4$ has four distinct basic triangles).
- **Pyramid-free:** Every vertex of $W$ has degree $3$ with two adjacent neighbors in its triangle ($\alpha(N(w)) = 2$), and $S = \{a_1, b_1\}$ separates $V(H)$ from $W \setminus S$. By Lemma 1, $G_{\mathrm{Odd}}$ is pyramid-free.
- **Equivalence:** Any prism in $G_{\mathrm{Odd}}$ must use the unique two triangles $A$ and $B$. For $i \in \{2, 3\}$, $N(a_i) \setminus A = \{b_i\}$, so the chordless path leaving $a_i$ towards $B$ must terminate immediately at $b_i$, forcing $P_2 = a_2 b_2$ (length $1$, odd) and $P_3 = a_3 b_3$ (length $1$, odd), and forcing $P_1$ to connect $a_1$ to $b_1$ internally inside $V(H)$ (since $N(a_2, a_3, b_2, b_3) \cap V(H) = \emptyset$). Since $N(a_1) \cap V(H) = \{s\}$ and $N(b_1) \cap V(H) = \{t\}$, induced $a_1$-$b_1$ paths avoiding $\{a_2, a_3, b_2, b_3\}$ correspond bijectively to induced $s$-$t$ paths $P$ in $H$ via $P_1 = a_1 - s - P - t - b_1$, with $|E(P_1)| = |E(P)| + 2$. Thus $G_{\mathrm{Odd}}$ contains an **odd prism** $\iff$ $H$ contains an induced **odd** $s$-$t$ path.

### 2. `Even prism` in pyramid-free (even $(\text{pyramid}, \mathrm{LGPS}\,K_4)$-free) graphs
Define $G_{\mathrm{Even}}(H, s, t)$ from $G_{\mathrm{Odd}}(H, s, t)$ by subdividing each of $a_2 b_2$ and $a_3 b_3$ once: replace them by paths $a_2 - x_2 - b_2$ and $a_3 - x_3 - b_3$ ($W = A \cup B \cup \{x_2, x_3\}$, adding $8$ vertices and $12$ edges to $H$).

- **Triangles:** Again $A$ and $B$ are the **only** triangles of $G_{\mathrm{Even}}$ (hence $\mathrm{LGPS}\,K_4$-free).
- **Pyramid-free:** Every vertex of $A \cup B$ has degree $3$ with two adjacent neighbors in its triangle, and $x_2, x_3$ have degree $2$; $S = \{a_1, b_1\}$ separates $V(H)$ from $W \setminus S$. By Lemma 1, $G_{\mathrm{Even}}$ is pyramid-free.
- **Equivalence:** Any prism must use triangles $A$ and $B$. For $i \in \{2, 3\}$, $N(a_i) \setminus A = \{x_i\}$ and $N(x_i) = \{a_i, b_i\}$, so the path $P_i$ leaving $a_i$ must traverse $a_i - x_i - b_i$ and terminate immediately at $b_i$ (otherwise $x_i b_i$ would be a forbidden edge to $B$), giving $|E(P_2)| = |E(P_3)| = 2$ (both even). Therefore $P_1$ must join $a_1$ to $b_1$ internally inside $V(H)$, i.e., $P_1 = a_1 - s - P - t - b_1$ for an induced $s$-$t$ path $P$ in $H$, with $|E(P_1)| = |E(P)| + 2$. Thus $G_{\mathrm{Even}}$ contains an **even prism** $\iff$ $H$ contains an induced **even** $s$-$t$ path.

### 3. `LGBS K_4` in pyramid-free graphs
Define $G_{\mathrm{LGBS}}(H, s, t)$ by adding fourteen fresh vertices $W$ and $21$ edges to $H$:
- Four disjoint triangles $T_x = \{v_{xy} : y \in \{a, b, c, d\} \setminus \{x\}\}$ for $x \in \{a, b, c, d\}$ ($12$ vertices, $12$ edges);
- Two degree-$2$ vertices $x_{ac}, x_{ad}$ with edges $v_{ac} x_{ac}, x_{ac} v_{ca}$ and $v_{ad} x_{ad}, x_{ad} v_{da}$ ($4$ edges);
- Three edges $v_{bc} v_{cb}$, $v_{bd} v_{db}$, $v_{cd} v_{dc}$ ($3$ edges);
- Two attachment edges $v_{ab} s$ and $v_{ba} t$ ($2$ edges).

- **Triangles:** Since $H$ is triangle-free, $st \notin E(H)$, $N(v_{ab}) \cap V(H) = \{s\}$, $N(v_{ba}) \cap V(H) = \{t\}$, no other vertex of $W$ meets $H$, and all edges between distinct $T_x, T_y$ are either isolated matching edges or pass through a degree-$2$ vertex $x_{ac}, x_{ad}$, the **only** triangles of $G_{\mathrm{LGBS}}$ are $T_a, T_b, T_c, T_d$.
- **Pyramid-free:** Every vertex in $T_a \cup T_b \cup T_c \cup T_d$ has degree $3$ with two adjacent neighbors in its triangle, and $x_{ac}, x_{ad}$ have degree $2$ (so every $w \in W$ is claw-free). Moreover, $S = \{v_{ab}, v_{ba}\}$ separates $V(H)$ from $W \setminus S$. By Lemma 1, $G_{\mathrm{LGBS}}$ is pyramid-free.
- **Equivalence:** Any induced $\mathrm{LGBS}\,K_4$ subgraph $F$ of $G_{\mathrm{LGBS}}$ has four **distinct** basic triangles, which must be the unique four triangles $\{T_a, T_b, T_c, T_d\}$ of $G_{\mathrm{LGBS}}$; since these four triangles are pairwise vertex-disjoint in $G_{\mathrm{LGBS}}$, all six rungs $R_{xy}$ must have length $\ge 1$ in $G_{\mathrm{LGBS}}$. For each pair $\{x, y\} \in \{\{b, c\}, \{b, d\}, \{c, d\}\}$, $N(v_{xy}) \setminus T_x = \{v_{yx}\}$, forcing $R_{xy}$ to be the single edge $v_{xy} v_{yx}$ (length $1$ in $F$, hence length $2$ in the root graph $R$). For $\{x, y\} \in \{\{a, c\}, \{a, d\}\}$, $N(v_{xy}) \setminus T_x = \{x_{xy}\}$ and $N(x_{xy}) = \{v_{xy}, v_{yx}\}$, forcing $R_{xy}$ to be the path $v_{xy} - x_{xy} - v_{yx}$ (length $2$ in $F$, hence length $3$ in $R$; otherwise $x_{xy} v_{yx}$ would be a forbidden edge to $T_y$). Hence the remaining vertices $v_{ab} \in T_a$ and $v_{ba} \in T_b$ must be connected by $R_{ab}$, internally disjoint from and anticomplete to $W \setminus \{v_{ab}, v_{ba}\}$. Since $N(v_{ab}) \setminus T_a = \{s\}$ and $N(v_{ba}) \setminus T_b = \{t\}$, the valid paths $R_{ab}$ are precisely $v_{ab} - s - P - t - v_{ba}$ where $P$ is an induced $s$-$t$ path in $H$, giving length $|E(P)| + 2$ in $F$ and length $\ell_{ab} = |E(P)| + 3$ in $R$.
- Checking the four triangle parities in $R$ (with $\ell_{bc} = \ell_{bd} = \ell_{cd} = 2$ and $\ell_{ac} = \ell_{ad} = 3$):
  - $\ell_{bc} + \ell_{bd} + \ell_{cd} = 2 + 2 + 2 = 6$ (even);
  - $\ell_{ac} + \ell_{ad} + \ell_{cd} = 3 + 3 + 2 = 8$ (even);
  - $\ell_{ab} + \ell_{ac} + \ell_{bc} = |E(P)| + 8 \equiv |E(P)| \pmod{2}$;
  - $\ell_{ab} + \ell_{ad} + \ell_{bd} = |E(P)| + 8 \equiv |E(P)| \pmod{2}$.
  (Equivalently, the bipartition of $R$ puts $a$ in class $0$ and $b, c, d$ in class $1$.)
  Therefore $R$ is bipartite if and only if $|E(P)|$ is **even**. Thus $G_{\mathrm{LGBS}}$ contains an induced $\mathrm{LGBS}\,K_4$ $\iff$ $H$ contains an induced **even** $s$-$t$ path.

## Concluding the Linear-Size Many-One Reductions
Given any `3SAT` instance $\Phi$ with $n \ge 1$ variables, $m \ge 1$ clauses, and $r \in [0, 3m]$ negative literal occurrences (if $m = 0$, $\Phi$ is trivially satisfiable and we output the constant-size pyramid-free yes-instance $G_{\mathrm{Odd}}(P_4, v_0, v_3)$, $G_{\mathrm{Even}}(P_3, v_0, v_2)$, or $G_{\mathrm{LGBS}}(P_3, v_0, v_2)$ respectively), construct $(H(\Phi), s, t)$ and $(H^+(\Phi), s^+, t)$ by Lemma 2 and output the single **connected**, pyramid-free graph:
1. $G_{\mathrm{Odd}}(H(\Phi), s, t)$ for `Odd prism` in pyramid-free (even $(\text{pyramid}, \mathrm{LGPS}\,K_4)$-free) graphs:
   $$|V| = 14n + 6m + 2r + 4 = O(n + m), \qquad |E| = 20n + 14m + 2r + 7 = O(n + m);$$
2. $G_{\mathrm{Even}}(H^+(\Phi), s^+, t)$ for `Even prism` in pyramid-free (even $(\text{pyramid}, \mathrm{LGPS}\,K_4)$-free) graphs:
   $$|V| = 14n + 6m + 2r + 7 = O(n + m), \qquad |E| = 20n + 14m + 2r + 10 = O(n + m);$$
3. $G_{\mathrm{LGBS}}(H^+(\Phi), s^+, t)$ for `LGBS K_4` in pyramid-free graphs:
   $$|V| = 14n + 6m + 2r + 13 = O(n + m), \qquad |E| = 20n + 14m + 2r + 19 = O(n + m).$$

Each reduction runs in linear (hence polynomial) time, outputs a pyramid-free graph, and preserves membership by Lemma 2 and Sections 1–3 above. Combined with `NP` membership, all three `?` cells in `arXiv:1309.0435` Section 9 are `NP`-complete. $\blacksquare$
