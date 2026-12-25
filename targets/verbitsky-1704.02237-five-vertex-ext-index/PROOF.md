# Proof: `E[F] ≥ 4` for Every Finite Graph `F` with `|V(F)| ≥ 5`

## Reference and Definitions

From Verbitsky and Zhukovskii (*CSL 2017*, LIPIcs 82:40, `doi:10.4230/LIPIcs.CSL.2017.40`; *LMCS* 15(1:25)2019, `doi:10.23638/LMCS-15(1:25)2019`, `arXiv:1704.02237v5`, §§2–3, pp. 5–7):

- A simple undirected graph $H = (V, E)$ satisfies the **3rd extension axiom** $\mathrm{EA}_3$ (equivalently, is **2-existentially closed**, 2-e.c.) if for every pair of distinct vertices $x, y \in V$ and every disjoint partition $X \sqcup Y = \{x, y\}$, there exists $z \in V \setminus \{x, y\}$ adjacent to every vertex in $X$ and non-adjacent to every vertex in $Y$.
  (The cases $|X \cup Y| < 2$ follow automatically whenever $|V| \ge 3$ and the $|X \cup Y| = 2$ condition holds: pick any $y \neq x$, then the witnesses for $(X=\{x\}, Y=\{y\})$ and $(X=\emptyset, Y=\{x,y\})$ supply a neighbor and a non-neighbor of $x$, and any vertex supplies $|X \cup Y| = 0$.)
- For a finite graph $F$ with $|V(F)| \ge 2$, the **extension index** $E[F]$ is the minimum $k$ such that $H \models \mathrm{EA}_k \implies F \sqsubseteq_{\mathrm{ind}} H$, equivalently the maximum $k$ such that there exists a graph $H$ with $H \models \mathrm{EA}_{k-1}$ and $F \not\sqsubseteq_{\mathrm{ind}} H$.
- Lemma 3.1 gives $E[F] \le W^*[F] \le W[F] \le D[F] \le |V(F)|$, where $W^*[F]$, $W[F]$, $D[F]$ are the $L^k_{\infty\omega}$ variable width, $\mathrm{FO}^k$ variable width, and $\mathrm{FO}$ quantifier depth required to define $\mathcal{I}(F) = \{G : F \sqsubseteq_{\mathrm{ind}} G\}$.

## Main Theorem

**Theorem.** For every finite simple graph $F$ with $|V(F)| \ge 5$,
$$4 \le E[F] \le W^*[F] \le W[F] \le D[F].$$

### Proof

**Step 1 (Reduction to 5-vertex graphs).**
If $F$ has $|V(F)| \ge 5$, let $F_0$ be any induced subgraph of $F$ on exactly $5$ vertices. Any graph $H$ avoiding $F_0$ as an induced subgraph also avoids $F$ as an induced subgraph. Hence $H \models \mathrm{EA}_3$ and $F_0 \not\sqsubseteq_{\mathrm{ind}} H$ implies $F \not\sqsubseteq_{\mathrm{ind}} H$, so $E[F] \ge E[F_0]$. It therefore suffices to prove that for every one of the 34 isomorphism classes of 5-vertex simple graphs $F_0$, at least one of the three graphs $G_1, G_2, G_3$ below satisfies $\mathrm{EA}_3$ and avoids $F_0$ as an induced subgraph.

**Step 2 (Three explicit $\mathrm{EA}_3$ witness graphs).**

1. **$G_1 = K_3 \square K_3$** ($9$ vertices, the $3 \times 3$ rook graph, isomorphic to $\mathrm{Paley}(9)$).
   Vertices are $\{0,1,2\}^2$, with $(r_1, c_1) \sim (r_2, c_2)$ iff $(r_1, c_1) \neq (r_2, c_2)$ and ($r_1 = r_2$ or $c_1 = c_2$).
   *Proof of $\mathrm{EA}_3$:* Let $x = (r_1, c_1)$ and $y = (r_2, c_2)$ be distinct.
   - If $r_1 = r_2$ (same row, $c_1 \neq c_2$; same column is symmetric): let $c_3$ be the unique third column and $r' \neq r_1$ any other row. Then $(r_1, c_3)$ is adjacent to both; $(r', c_1)$ to $x$ only; $(r', c_2)$ to $y$ only; $(r', c_3)$ to neither.
   - If $r_1 \neq r_2$ and $c_1 \neq c_2$: let $r_3 \notin \{r_1, r_2\}$ and $c_3 \notin \{c_1, c_2\}$. Then $(r_1, c_2)$ is adjacent to both; $(r_1, c_3)$ to $x$ only; $(r_3, c_2)$ to $y$ only; $(r_3, c_3)$ to neither.

2. **$G_2 = \mathrm{Circ}(13, \{1, 2, 4\})$** ($13$ vertices).
   Vertices are $\mathbb{Z}/13\mathbb{Z}$, with $i \sim j$ iff $(i - j) \bmod 13 \in S = \{1, 2, 4, 9, 11, 12\}$.
   *Proof of $\mathrm{EA}_3$:* By vertex-transitivity, fix $x = 0$ and let $y = d \in \{1, \dots, 6\}$ (by symmetry $d \leftrightarrow 13 - d$). Explicit witnesses $z \in \mathbb{Z}/13\mathbb{Z} \setminus \{0, d\}$ for all four patterns $(z \sim 0, z \sim d)$ are:
     - $d = 1$: $(\text{T},\text{T})=2$, $(\text{T},\text{F})=4$, $(\text{F},\text{T})=3$, $(\text{F},\text{F})=6$;
     - $d = 2$: $(\text{T},\text{T})=1$, $(\text{T},\text{F})=9$, $(\text{F},\text{T})=3$, $(\text{F},\text{F})=5$;
     - $d = 3$: $(\text{T},\text{T})=1$, $(\text{T},\text{F})=9$, $(\text{F},\text{T})=5$, $(\text{F},\text{F})=6$;
     - $d = 4$: $(\text{T},\text{T})=2$, $(\text{T},\text{F})=1$, $(\text{F},\text{T})=3$, $(\text{F},\text{F})=7$;
     - $d = 5$: $(\text{T},\text{T})=1$, $(\text{T},\text{F})=2$, $(\text{F},\text{T})=3$, $(\text{F},\text{F})=8$;
     - $d = 6$: $(\text{T},\text{T})=2$, $(\text{T},\text{F})=1$, $(\text{F},\text{T})=5$, $(\text{F},\text{F})=3$.
   - `verify.py` checks both this table and all $\binom{13}{2} = 78$ unordered pairs exhaustively. (Note: $G_2$ is NOT a Paley graph since the quadratic residues mod 13 are $\{1,3,4,9,10,12\}$, whereas $S = \{1,2,4,9,11,12\}$.)

3. **$G_3 = C_5[C_5]$** ($25$ vertices, the lexicographic product of two 5-cycles, isomorphic to $\mathrm{Circ}(25, \{1, 4, 6, 9, 10, 11\})$ via the explicit bijection $(i, j) \mapsto (i + 5(2j \bmod 5)) \bmod 25$).
   Vertices are $(\mathbb{Z}/5\mathbb{Z})^2$, with $(i_1, j_1) \sim (i_2, j_2)$ iff $(i_1 - i_2) \bmod 5 \in \{1, 4\}$, or ($i_1 = i_2$ and $(j_1 - j_2) \bmod 5 \in \{1, 4\}$).
   *Proof of $\mathrm{EA}_3$:* Let $x = (i_1, j_1)$ and $y = (i_2, j_2)$ be distinct.
   - If $i_1 = i_2$: then $j_1 \neq j_2$ in $C_5$. Because $C_5$ has no twins (no two distinct vertices share the same neighborhood in $V(C_5) \setminus \{j_1, j_2\}$), there exist $p, q \in \mathbb{Z}/5\mathbb{Z} \setminus \{j_1, j_2\}$ with $p \sim j_1, p \not\sim j_2$ and $q \not\sim j_1, q \sim j_2$. Thus $(i_1, p)$ hits only $x$; $(i_1, q)$ hits only $y$; $(i_1 + 1, 0)$ hits both; $(i_1 + 2, 0)$ hits neither (indices mod 5).
   - If $i_1 \sim i_2$ in $C_5$ (WLOG $i_2 = i_1 + 1$): $(i_1, j_1 + 1)$ hits both (adj to $x$ in block $i_1$ and to all of block $i_1+1$); $(i_1 - 1, 0)$ hits only $x$; $(i_1 + 2, 0)$ hits only $y$; $(i_1 + 3, 0)$ hits neither.
   - If $i_1 \not\sim i_2$ in $C_5$ (WLOG $i_2 = i_1 + 2$): $(i_1 + 1, 0)$ hits both; $(i_1 - 1, 0)$ hits only $x$; $(i_1 + 3, 0)$ hits only $y$; $(i_1, j_1 + 2)$ hits neither (non-adj to $x$ in block $i_1$ and non-adj to all of block $i_1 + 2$).

**Step 3 (Why $G_1, G_2, G_3$ avoid all 34 five-vertex graphs).**

- First, $G_1 = K_3 \square K_3$ is self-complementary (via the bijection mapping rows/columns to the two parallel classes of slopes in $\mathbb{F}_3^2$, or directly verified in `verify.py`) and has $\omega(G_1) = \alpha(G_1) = 3$. Even more strongly, `verify.py` enumerates all $2^{10} = 1024$ labeled 5-vertex graphs, partitions them into the 34 isomorphism classes, and checks induced subgraph containment of each class in $G_1$: **29 of the 34** classes do not occur in $G_1$, leaving **exactly 5** 5-vertex induced subgraphs of $G_1$:
  1. $C_4 + K_1$ (edges $\{(0,1),(0,2),(1,3),(2,3)\}$, degree sequence $[0,2,2,2,2]$);
  2. $\overline{C_4 + K_1} = \text{bowtie}$ (two triangles sharing a vertex, degree sequence $[2,2,2,2,4]$);
  3. $P_5$ (5-vertex path, degree sequence $[1,1,2,2,2]$);
  4. $\overline{P_5} = \text{house}$ ($C_4$ and $K_3$ sharing an edge, degree sequence $[2,2,2,3,3]$);
  5. $\text{bull}$ (self-complementary triangle with two pendant leaves at distinct vertices, degree sequence $[1,1,2,3,3]$).

  *Conceptual check why only these 5 occur in $G_1$:* Every 5-vertex subset of the $3 \times 3$ grid has row-size partition $(3,2,0)$, $(3,1,1)$, or $(2,2,1)$:
  - $(3,2,0)$: up to row/col permutation, $\{(0,0),(0,1),(0,2),(1,0),(1,1)\}$, which is the **house** (complement of $P_5$).
  - $(3,1,1)$: either same column $\{(0,0),(0,1),(0,2),(1,0),(2,0)\}$ (gives **bowtie**), or distinct columns $\{(0,0),(0,1),(0,2),(1,0),(2,1)\}$ (gives **bull**).
  - $(2,2,1)$: aligned $2\times 2$ block + isolated diagonal vertex $\{(0,0),(0,1),(1,0),(1,1),(2,2)\}$ (gives **$C_4 + K_1$**); aligned $2\times 2$ block + aligned vertex $\{(0,0),(0,1),(1,0),(1,1),(2,0)\}$ (gives **house**); shifted $2\times 2$ + vertex $\{(0,0),(0,1),(1,1),(1,2),(2,0)\}$ or $\{(0,0),(0,1),(1,1),(1,2),(2,2)\}$ (both give **$P_5$**, degree sequence $[1,1,2,2,2]$), or $\{(0,0),(0,1),(1,1),(1,2),(2,1)\}$ (gives **bull**, degree sequence $[1,1,2,3,3]$).

- Second, $G_2 = \mathrm{Circ}(13, \{1, 2, 4\})$ is self-complementary via $x \mapsto 5x \bmod 13$ (mapping $S = \{1,2,4,9,11,12\}$ onto $\{5,10,7,6,3,8\} = (\mathbb{Z}/13\mathbb{Z}) \setminus (\{0\} \cup S)$) and avoids **12 of the 34** classes, in particular **$C_4 + K_1$** and **$\text{bowtie} = \overline{C_4 + K_1}$**. By vertex-transitivity, `verify.py` verifies this directly over all $\binom{12}{4} = 495$ quadruples extending vertex $0$, in addition to checking all 34 isomorphism classes via backtracking.

- Third, $G_3 = C_5[C_5]$ avoids **7 of the 34** classes, including **$P_5$**, **$\text{house}$**, and **$\text{bull}$** (plus $K_5$, $I_5$, and two others, verified exhaustively in `verify.py`).
  *Direct conceptual proof for $P_5$, $\text{house}$, $\text{bull}$:* A graph $F$ is **prime** (indecomposable) if it has no proper module (subset $M \subsetneq V(F)$ with $|M| \ge 2$ whose vertices have identical adjacencies to $V(F) \setminus M$). Every induced copy of a prime graph $F$ in a lexicographic product $A[B]$ either lies entirely within one fiber $\{a\} \times V(B)$, or meets each fiber in at most one vertex (so it induces a copy of $F$ in $A$). Indeed, if an induced copy $F$ meets some fiber in $M$ with $2 \le |M| < |V(F)|$, then $M$ is a proper module of $F$, contradiction. Since $P_5$, $\text{house}$, and $\text{bull}$ are all prime on $5$ vertices and $C_5$ is not isomorphic to any of them, induction immediately shows $C_5[C_5]$ avoids all three! (Likewise $\omega(C_5[C_5]) = \omega(C_5)^2 = 4$ and $\alpha(C_5[C_5]) = \alpha(C_5)^2 = 4$, so $C_5[C_5]$ also avoids $K_5$ and $I_5$.)

Therefore, for every 5-vertex graph $F_0$, at least one of $G_1, G_2, G_3$ satisfies $\mathrm{EA}_3$ and omits $F_0$ as an induced subgraph. Hence $E[F_0] \ge 4$.

**Step 4 (Conclusion).**
Combining Step 1 with Lemma 3.1 of Verbitsky–Zhukovskii gives
$$4 \le E[F_0] \le E[F] \le W^*[F] \le W[F] \le D[F]$$
for every finite simple graph $F$ with $|V(F)| \ge 5$. $\square$

## Remarks

1. **Relationship to `arXiv:1902.03648` (*Sb. Math.* 2021).** Kudryavtsev, Makarov, Shlychkova, and Zhukovskii proved $D[F] \ge 4$ for all 5-vertex graphs $F$ (Theorem 4) using case-by-case Ehrenfeucht–Fraïssé games on graphs with universal vertices (which fail $\mathrm{EA}_3$). The theorem above strictly strengthens this to $E[F] \ge 4$ (hence also $W^*[F] \ge 4$ and $W[F] \ge 4$) for all $|V(F)| \ge 5$, using three elementary $\mathrm{EA}_3$ graphs.
2. **Minimality of the witness triple.** No two of $\{G_1, G_2, G_3\}$ suffice: $G_1$ and $G_2$ both contain $\{P_5, \text{house}, \text{bull}\}$; $G_1$ and $G_3$ both contain $\{C_4 + K_1, \text{bowtie}\}$; and $G_2$ and $G_3$ share 19 of the 34 classes.
3. **Consequence for Problem 7.3 (`E[F]` vs `W*[F]`).** On $\ell \in \{2, 3\}$ vertices, $E[F] = W^*[F] = \ell$ (VoR §3 p. 25:7 defines $E[F]$ for $|V(F)| \ge 2$). On $\ell = 4$ vertices, Verbitsky–Zhukovskii §4 establish $E[F] = W^*[F] = 3$ for $\{P_4, \text{paw}, \text{co-paw}\}$; `verify.py` verifies $E[F] = 4$ via $G_1 = K_3 \square K_3$ for six of the remaining eight classes ($\{K_4, I_4, K_3+K_1, K_{1,3}, K_4-e, K_2+2K_1\}$), and via the explicit 12-vertex $\mathrm{EA}_3$ graph
   $$G_4 = [2634, 721, 1384, 1093, 1666, 2820, 15, 1298, 3236, 2099, 412, 801]$$
   (bitmask adjacency lists on $\{0, \dots, 11\}$), which is $C_4$-free, for $C_4$ and (by complementation, since $\mathrm{EA}_3$ is complement-invariant) $\overline{C_4} = 2K_2$. Hence $E[F] = W^*[F]$ for **every** graph $F$ with $|V(F)| \le 4$. Combined with our main theorem ($E[F] \ge 4$ for all $|V(F)| \ge 5$), we obtain
   $$E[F] = 3 \iff W^*[F] = 3$$
   for every finite simple graph $F$ with $|V(F)| \ge 2$. Therefore, any graph separating $E[F]$ from $W^*[F]$ (Problem 7.3) must have $|V(F)| \ge 5$, $E[F] \ge 4$, and $W^*[F] \ge 5$.

## Scope and Non-Claims

- **Settled:** $4 \le E[F] \le W^*[F] \le W[F] \le D[F]$ for every finite simple graph $F$ with $|V(F)| \ge 5$; $E[C_4] = E[2K_2] = 4$; $E[F] = W^*[F]$ for all $|V(F)| \in \{2, 3, 4\}$; and $E[F] = 3 \iff W^*[F] = 3$ for all $|V(F)| \ge 2$.
- **Open / not claimed (from §7 Items 3 & 5, p. 25:23):** whether any 5-vertex graph satisfies $W[F] = 4$ (vs. $5$) or $E[F] = 4$ (vs. $5$); whether $E[F] < W^*[F]$ or $W[F] < D[F]$ occurs for some $|V(F)| \ge 5$; whether $E[F] = (1 - o(1))\ell$; external peer review; or formalization in Lean 4.
