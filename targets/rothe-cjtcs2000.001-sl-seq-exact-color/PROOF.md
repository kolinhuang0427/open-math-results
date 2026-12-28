# $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of `SL-SEQ-EXACT-COLOR` (Rothe 2000 Open Question)

**Source:** Jörg Rothe, *"Heuristics versus Completeness for Graph Coloring"* (listed on `contents.html` as *"in Graph Coloring"*), *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp. incl. `i–ii` front matter; `doi:10.4086/cjtcs.2000.001`, published Feb. 29, 2000), §3, numbered p. 14 (PDF p. 16; `cj00-01.tex` L1203–1220).

> *What is the complexity of the related problem of recognizing those graphs $G$ for which a fixed heuristic can **find** the chromatic number $\chi(G)$ (instead of merely deciding whether $\chi(G) \leq k$ as with $\mathrm{K\text{-}Colorability}$)?*

We resolve this question completely for the paper's dynamic smallest-last heuristic `SL-SEQ` (existential nondeterministic tie-breaking, §2, `cj00-01.tex` L605–640): **`SL-SEQ-EXACT-COLOR` is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete ($\Theta_2^p$-complete)** under polynomial-time many-one reductions $\le_m^p$.

---

## 1. Definitions and Main Theorem

All graphs are finite, simple, and undirected. For $G = (V, E)$ with $n = |V|$:
- An **$\mathrm{SL}$-ordering** (smallest-last ordering, Matula–Marble–Isaacson 1972; Rothe §2) is a permutation $\pi = (v_1, \dots, v_n)$ of $V$ constructed backwards: for $i = n, n-1, \dots, 1$, choose any vertex $v_i$ of minimum degree in the induced subgraph $G[V \setminus \{v_{i+1}, \dots, v_n\}]$ (equivalently, $\delta = (v_n, v_{n-1}, \dots, v_1)$ is the **deletion order**, and $\pi$ is its reverse, the **coloring order**). Let $\mathrm{SL}(G)$ be the set of all $\mathrm{SL}$-orderings of $G$.
- Given $\pi = (v_1, \dots, v_n)$, the sequential algorithm `SEQ` assigns $v_1 \mapsto 1$, and for $i = 2, \dots, n$ assigns $v_i$ the smallest positive integer not assigned to any neighbor of $v_i$ in $\{v_1, \dots, v_{i-1}\}$. Let $|\mathrm{SEQ}(G, \pi)| = \max_{v \in V} c(v)$ (or $0$ if $V = \emptyset$).
- Define $\mathrm{sl}(G) = \min_{\pi \in \mathrm{SL}(G)} |\mathrm{SEQ}(G, \pi)| \ge \chi(G)$, and (matching Rothe's existential tie-breaking definition for `SL-SEQ-3-Colorability`, §2, L629–638):
  $$\mathrm{SL\text{-}SEQ\text{-}EXACT\text{-}COLOR} = \{ G : \exists \pi \in \mathrm{SL}(G),\ |\mathrm{SEQ}(G, \pi)| = \chi(G) \} = \{ G : \mathrm{sl}(G) = \chi(G) \}.$$

**Theorem.** *$\mathrm{SL\text{-}SEQ\text{-}EXACT\text{-}COLOR}$ is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete.*

---

## 2. Preliminaries

**Lemma 1 (Disjoint Unions for `SL-SEQ`).** *For vertex-disjoint graphs $G_1, G_2$,*
$$\chi(G_1 \sqcup G_2) = \max(\chi(G_1), \chi(G_2)) \quad \text{and} \quad \mathrm{sl}(G_1 \sqcup G_2) = \max(\mathrm{sl}(G_1), \mathrm{sl}(G_2)).$$

*Proof.* The equality for $\chi$ is standard. For $\mathrm{sl}$, no edge joins $V(G_1)$ to $V(G_2)$, so throughout backward deletion the current degree of any alive vertex $v \in V(G_i)$ equals its current degree in $G_i$ alone.
- *($\ge$)* If $\pi \in \mathrm{SL}(G_1 \sqcup G_2)$, then whenever a vertex $v \in V(G_i)$ is deleted it has minimum degree among all alive vertices in $G_1 \sqcup G_2$, hence also among all alive vertices in $G_i$; thus $\pi_i = \pi|_{V(G_i)} \in \mathrm{SL}(G_i)$. Because `SEQ` sees the exact same colored neighbors in $G_1 \sqcup G_2$ as in $G_i$, $|\mathrm{SEQ}(G_1 \sqcup G_2, \pi)| = \max(|\mathrm{SEQ}(G_1, \pi_1)|, |\mathrm{SEQ}(G_2, \pi_2)|) \ge \max(\mathrm{sl}(G_1), \mathrm{sl}(G_2))$.
- *($\le$)* Given optimal $\pi_1 \in \mathrm{SL}(G_1)$ and $\pi_2 \in \mathrm{SL}(G_2)$, simulate deletion backwards: at each step, compare the current minimum degree among remaining vertices of $G_1$ (attained by the next un-deleted vertex of $\pi_1$) and that of $G_2$ (attained by the next un-deleted vertex of $\pi_2$), and delete whichever has the smaller degree (breaking ties arbitrarily). Reversing yields $\pi \in \mathrm{SL}(G_1 \sqcup G_2)$ with $\pi|_{V(G_i)} = \pi_i$, so $|\mathrm{SEQ}(G_1 \sqcup G_2, \pi)| = \max(\mathrm{sl}(G_1), \mathrm{sl}(G_2))$. $\square$

**Lemma 2 (Complete Bipartite Coloring Invariance).** *Let $K_{A, B}$ be a complete bipartite graph with non-empty independent parts $A, B$. Under **every** vertex ordering $\pi$ of $A \cup B$, `SEQ` assigns color $1$ to all of one part and color $2$ to all of the other part.*

*Proof.* Let $v_1$ be the first vertex of $\pi$, and say $v_1 \in A$ (the case $v_1 \in B$ is symmetric). We show by induction on $i \ge 1$ that `SEQ` assigns $1$ to every $v_i \in A$ and $2$ to every $v_i \in B$. Base: $c(v_1) = 1$. Step: if $v_i \in A$, all its neighbors lie in $B$, so every previously colored neighbor has color $2$ by the induction hypothesis, hence $c(v_i) = 1$; if $v_i \in B$, then $v_1 \in A$ is a previously colored neighbor with color $1$ and all previously colored neighbors lie in $A$ (hence all have color $1$), so $c(v_i) = 2$. $\square$

**Lemma 3 (Wagner's Characterization of $\mathrm{P}^{\mathrm{NP}}_{\parallel}$).** *Let $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$. There is a deterministic polynomial-time reduction mapping each instance $x$ to a tuple of $2d$ 3-CNF formulas $(\varphi_1, \dots, \varphi_{2d})$ ($d \ge 1$) such that:*
1. *(Monotonicity)* *$\varphi_i \in \mathrm{SAT} \implies \varphi_{i-1} \in \mathrm{SAT}$ for all $2 \le i \le 2d$;*
2. *(Parity)* *$x \in L \iff t := |\{i \in \{1, \dots, 2d\} : \varphi_i \in \mathrm{SAT}\}|$ is odd.*

*(Standard proof: prepend a fixed satisfiable query $q_0$ to the $m$ parallel SAT queries so $d = m + 1 \ge 1$; let $P_{2k-1}(x, k) \equiv [\exists S, |S| \ge k, \forall j \in S.\ q_j \in \mathrm{SAT}]$, $P_{2k}(x, k) \equiv [\exists S, |S| \ge k+1, \forall j \in S.\ q_j \in \mathrm{SAT}] \lor [\exists S, |S| = k, (\forall j \in S.\ q_j \in \mathrm{SAT}) \land D(x, \mathbf{1}_S) = 0]$, and apply Cook–Levin + Tseitin conversion to 3-CNF. See `rothe-cjtcs2000.001-dd-seq-exact-color/PROOF.md`, Lemma 3, for full details.)*

**Lemma 4 (Structured Chromatic-Gap 3-SAT Reduction with Tautological Clause).** *There is a polynomial-time reduction mapping any 3-CNF formula $\varphi$ to a simple graph $G_\varphi$ with vertex partition $V(G_\varphi) = V^{(1)} \sqcup V^{(2)} \sqcup V^{(3)} \sqcup V^{(4)}$ such that:*
1. *$V^{(1)} = \{T, F_0, B\}$ is a triangle; $V^{(2)} = \{x_k, \bar{x}_k : 1 \le k \le r\}$ ($r \ge 1$) consists of $r$ variable pairs forming triangles $\{B, x_k, \bar{x}_k\}$; there are $m \ge 1$ clauses $C_1, \dots, C_m$ (each of length $3$), with $V^{(3)} = \bigsqcup_{\ell=1}^m \{a_{1,\ell}, b_{1,\ell}, w_{1,\ell}\}$ and $V^{(4)} = \bigsqcup_{\ell=1}^m \{a_{2,\ell}, b_{2,\ell}, w_{2,\ell}\}$, where for each clause $C_\ell = (\lambda_{1,\ell} \vee \lambda_{2,\ell} \vee \lambda_{3,\ell})$ we form triangles $\{a_{1,\ell}, b_{1,\ell}, w_{1,\ell}\}$ and $\{a_{2,\ell}, b_{2,\ell}, w_{2,\ell}\}$ and add the 7 edges $\{\lambda_{1,\ell}, a_{1,\ell}\}, \{\lambda_{2,\ell}, b_{1,\ell}\}, \{w_{1,\ell}, B\}, \{w_{1,\ell}, a_{2,\ell}\}, \{\lambda_{3,\ell}, b_{2,\ell}\}, \{w_{2,\ell}, B\}, \{w_{2,\ell}, F_0\}$.*
2. *Clause $C_1$ is the tautological clause $(z_1 \vee \bar{z}_1 \vee z_1)$ on a fresh variable $z_1$ (never appearing in any other clause).*
3. *$\chi(G_\varphi) = 3$ if $\varphi \in \mathrm{SAT}$, and $\chi(G_\varphi) = 4$ if $\varphi \notin \mathrm{SAT}$.*
4. *For **any** palette $\{p, p+1, p+2, c\}$ with $p < p+1 < p+2 < c$:*
   - *(SAT ordering)* *If $\varphi \in \mathrm{SAT}$, there are orderings of $V^{(1)}, V^{(2)}, V^{(3)}, V^{(4)}$ such that, when `SEQ` colors $V^{(1)}$, then $V^{(2)}$, then $V^{(3)}$, then $V^{(4)}$ (with all colors $< p$ and all colors in $\{p+3, \dots, c-1\}$ already blocked by external complete joins, and no colors $> c$ blocked), `SEQ` colors all of $G_\varphi$ using **only** $\{p, p+1, p+2\}$.*
   - *(UNSAT ordering)* *If $\varphi \notin \mathrm{SAT}$, under the fixed ordering $(T, F_0, B)$ of $V^{(1)}$, $(x_k, \bar{x}_k)_k$ of $V^{(2)}$, $(a_{1,\ell}, b_{1,\ell}, w_{1,\ell})_\ell$ of $V^{(3)}$, and $(a_{2,\ell}, b_{2,\ell}, w_{2,\ell})_\ell$ of $V^{(4)}$, `SEQ` colors all of $G_\varphi$ using **only** $\{p, p+1, p+2, c\}$, and **necessarily assigns color $c$ to $w_{1,1} \in V^{(3)}$**.*

*Proof.* First normalize $\varphi$: if $\varphi$ has an empty clause, replace $\varphi$ by $(y \vee y \vee y) \wedge (\bar{y} \vee \bar{y} \vee \bar{y})$; if $\varphi$ has no clauses, keep the empty clause list; otherwise pad any 1- or 2-literal clause to 3 literals by repeating a literal. Then add a fresh variable $z_1$ and prepend the tautological clause $C_1 = (z_1 \vee \bar{z}_1 \vee z_1)$. This preserves satisfiability and yields $r \ge 1, m \ge 1$ with simple graph $G_\varphi$ (even when $\lambda_{1,\ell} = \lambda_{2,\ell}$, vertices $a_{1,\ell}, b_{1,\ell}$ are distinct). Note that every vertex of $G_\varphi$ has degree at least $2$.

- *($\chi(G_\varphi) = 3 \iff \varphi \in \mathrm{SAT}$, and $\chi(G_\varphi) \le 4$):* The triangle $\{T, F_0, B\}$ gives $\chi(G_\varphi) \ge 3$. In any proper 3-coloring with $(T, F_0, B) \mapsto (1, 2, 3)$, each pair $(x_k, \bar{x}_k)$ takes $\{1, 2\}$, defining $\alpha(x_k) = 1 \iff c(x_k) = 1$; if some clause had all three literals colored $2$, then $\{c(a_{1,\ell}), c(b_{1,\ell})\} = \{1, 3\} \implies c(w_{1,\ell}) = 2 \implies \{c(a_{2,\ell}), c(b_{2,\ell})\} = \{1, 3\} \implies c(w_{2,\ell}) = 2 = c(F_0)$, contradiction. Conversely, the SAT and UNSAT `SEQ` colorings below exhibit proper 3- and 4-colorings directly.
- *(SAT ordering):* Fix a satisfying assignment $\alpha$ of $\varphi$ (with $\alpha(z_1) = 1$). Since all colors $< p$ are blocked and no colors $\ge p$ are used yet:
  - $V^{(1)}$ in order $(T, F_0, B)$ receives $(p, p+1, p+2)$.
  - $V^{(2)}$: for each $k$, order $(x_k, \bar{x}_k)$ if $\alpha(x_k) = 1$ and $(\bar{x}_k, x_k)$ if $\alpha(x_k) = 0$. Since both are adjacent to $B$ (color $p+2$) and to each other (and to no other vertex of $V^{(1)} \cup V^{(2)}$), the true literal gets $p$ and the false literal gets $p+1$.
  - $V^{(3)}$: for each clause $C_\ell$, writing $0, 1, 2$ for $p, p+1, p+2$, its first two literals $(\lambda_{1,\ell}, \lambda_{2,\ell})$ have colors in $\{0, 1\}^2$ (no edges connect distinct clauses inside $V^{(3)}$):
    - $(0, 0)$: order $(a_1, b_1, w_1) \mapsto (1, 2, 0)$;
    - $(1, 1)$: order $(a_1, b_1, w_1) \mapsto (0, 2, 1)$;
    - $(0, 1)$: order $(w_1, a_1, b_1) \mapsto (0, 1, 2)$;
    - $(1, 0)$: order $(w_1, b_1, a_1) \mapsto (0, 1, 2)$.
    Thus $w_{1,\ell}$ gets $0$ iff $\alpha(\lambda_{1,\ell} \vee \lambda_{2,\ell}) = 1$ (and $1$ otherwise), using only $\{0, 1, 2\}$.
  - $V^{(4)}$: no edges connect distinct clauses inside $V^{(4)}$, and since $\alpha$ satisfies $C_\ell$, $(w_{1,\ell}, \lambda_{3,\ell}) \in \{(0,0), (0,1), (1,0)\}$:
    - $(0, 0)$ or $(0, 1)$: order $(w_2, a_2, b_2) \mapsto (0, 1, 2)$;
    - $(1, 0)$: order $(w_2, b_2, a_2) \mapsto (0, 1, 2)$.
    (Every vertex sees only colors in $\{0, 1, 2\}$ and avoids its colored neighbors: $w_2$ sees $B=2, F_0=1$ so gets $0$; next $a_2$ sees $w_2=0, w_1 \in \{0,1\}$ so gets $1$ when $w_1=0$, and $b_2$ sees $w_2=0, \lambda_3=0$ so gets $1$ when $w_1=1$; the third vertex sees $\{0, 1\}$ and gets $2$.) Thus all of $G_\varphi$ uses only $\{p, p+1, p+2\}$.
- *(UNSAT ordering):* Write $0, 1, 2, 3$ for $p, p+1, p+2, c$ (with all colors outside $\{0, 1, 2, 3\}$ below $c$ blocked).
  - $V^{(1)}$: $(T, F_0, B) \mapsto (0, 1, 2)$.
  - $V^{(2)}$: for every $k$, $(x_k, \bar{x}_k) \mapsto (0, 1)$. (In particular, for $z_1$ in $C_1$, $\lambda_{1,1} = z_1 \mapsto 0$ and $\lambda_{2,1} = \bar{z}_1 \mapsto 1$.)
  - $V^{(3)}$: for each clause $C_\ell$ in order $(a_1, b_1, w_1)$, $(\lambda_{1,\ell}, \lambda_{2,\ell}) \in \{0, 1\}^2$:
    - $(0, 0) \mapsto (1, 2, 0)$;
    - $(1, 1) \mapsto (0, 2, 1)$;
    - $(0, 1) \mapsto (1, 0, 3)$ (since $w_1$ sees $a_1=1, b_1=0, B=2$);
    - $(1, 0) \mapsto (0, 1, 3)$ (since $w_1$ sees $a_1=0, b_1=1, B=2$).
    In particular, for $C_1$ (`(0, 1)`), **`w_{1,1}` receives color $3 = c$**!
  - $V^{(4)}$: for each clause $C_\ell$ in order $(a_2, b_2, w_2)$, we have $w_{1,\ell} \in \{0, 1, 3\}$ and $\lambda_{3,\ell} \in \{0, 1\}$ ($F_0 = 1, B = 2$):
    - $(w_1, \lambda_3) = (0, 0) \mapsto (1, 2, 0)$;
    - $(w_1, \lambda_3) = (0, 1) \mapsto (1, 0, 3)$;
    - $(w_1, \lambda_3) = (1, 0) \mapsto (0, 1, 3)$;
    - $(w_1, \lambda_3) = (1, 1) \mapsto (0, 2, 3)$;
    - $(w_1, \lambda_3) = (3, 0) \mapsto (0, 1, 3)$;
    - $(w_1, \lambda_3) = (3, 1) \mapsto (0, 2, 3)$.
    Every single case is properly colored and stays within $\{p, p+1, p+2, c\}$. $\square$

---

## 3. Proof of the Theorem

### 3.1. Upper Bound: $\mathrm{SL\text{-}SEQ\text{-}EXACT\text{-}COLOR} \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$

Given $G = (V, E)$ with $n = |V|$, accept immediately if $n = 0$. Otherwise, submit $2n$ non-adaptive queries to an $\mathrm{NP}$ oracle in parallel for $k = 1, \dots, n$:
- $Q_k$: "Is $\chi(G) \le k$?" (witness: a proper $k$-coloring $V \to \{1, \dots, k\}$).
- $R_k$: "Is $\mathrm{sl}(G) \le k$?" (witness: a permutation $\pi = (v_1, \dots, v_n)$ of $V$; verify in $O(n^2)$ time that for each $i = n, \dots, 1$, $v_i$ has minimum degree in $G[\{v_1, \dots, v_i\}]$, and that $|\mathrm{SEQ}(G, \pi)| \le k$).

In polynomial time, set $\chi(G) = \min\{k : Q_k = \text{YES}\}$ and $\mathrm{sl}(G) = \min\{k : R_k = \text{YES}\}$, and accept iff $\mathrm{sl}(G) = \chi(G)$.

### 3.2. Lower Bound: $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Hardness

Let $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$ and let $x$ be an instance. Apply Lemma 3 to obtain a monotone tuple of 3-CNF formulas $(\varphi_1, \dots, \varphi_{2d})$ ($d \ge 1$) with $t = |\{i : \varphi_i \in \mathrm{SAT}\}|$ odd iff $x \in L$. Apply Lemma 4 to each $\varphi_i$ to obtain pairwise vertex-disjoint graphs $G_1, \dots, G_{2d}$ with partitions $V(G_i) = V_i^{(1)} \sqcup V_i^{(2)} \sqcup V_i^{(3)} \sqcup V_i^{(4)}$ and $\chi(G_i) = 3$ if $\varphi_i \in \mathrm{SAT}$, $4$ otherwise.

Set the **uniform** scale parameter
$$N = 6 + \sum_{i=1}^{2d} |V(G_i)|, \qquad C = N + 10.$$
*(Note: $N$ and $C$ are **linear** in the input size, so the entire construction below has $O(N^2)$ vertices and is built in deterministic polynomial time!)*

Recall Rothe's graph $D_{u, s}$ (Lemma `lem:sl`, `cj00-01.tex` L730–762): for a vertex $u$ and integer $s \ge 2$, attach $2(s-1)$ fresh vertices $d_{u,1}, \dots, d_{u,2(s-1)}$ forming a complete bipartite graph $K_{s-1, s-1}$ (even vs. odd indices), each adjacent to $u$ and to **no** other vertex outside $D_{u, s}$.

**Helper Claim (Complete Deletion of $D_{u, s}$).** *Suppose $u$ is a vertex in a graph $H$ with an attached $D_{u, s}$ ($s \ge 2$), and throughout deletion of $D_{u, s} \setminus \{u\}$ the vertex $u$ has at least $1$ alive neighbor outside $D_{u, s}$ (and at most $N$ total neighbors outside $D_{u, s}$). Starting from an untouched $D_{u, s}$ (where every $d_{u, k}$ has degree $s$ and $u$ has degree $\ge 2(s-1) + 1$), we can delete all $2(s-1)$ vertices of $D_{u, s} \setminus \{u\}$ one by one while keeping every deleted vertex at degree $\le s$ (strictly $< s$ after the first step) and strictly smaller than the current degree of $u$! Immediately afterward, $u$ has degree $\le N$ (and if $s > N$, $u$ can be deleted immediately before any remaining untouched $D_{u', s'}$ with $s' \ge s$).*

*Proof.* Delete the $2(s-1)$ vertices of $D_{u, s} \setminus \{u\}$ in alternating parity pairs $(d_{u,1}, d_{u,2}, d_{u,3}, d_{u,4}, \dots, d_{u,2s-3}, d_{u,2s-2})$. When $r$ odd and $q$ even vertices remain ($q \in \{r, r+1\}$, $r \ge 1$):
- Every remaining odd vertex has degree $q + 1$, every remaining even vertex has degree $r + 1$, and $u$ has degree $r + q + \deg_{\mathrm{out}}(u) \ge r + q + 1$.
- If $q = r$, then $\deg(d_{\mathrm{odd}}) = r + 1 \le s$, while $\deg(u) \ge 2r + 1 > r + 1$ (since $r \ge 1$). Deleting an odd vertex leaves $(r - 1, q)$ with $q = (r - 1) + 1$ and reduces all even vertices to degree $r < s$.
- If $q = r + 1$, then $\deg(d_{\mathrm{even}}) = r + 1 = q \le s - 1 < s$, while $\deg(u) \ge 2r + 2 > r + 1$ (since $r \ge 1$). Deleting an even vertex drops back to $r' = q' = r$.
- At $(r, q) = (1, 1)$, deleting the last odd vertex $d_{u, 2s-3}$ (degree $2 < 2 + \deg_{\mathrm{out}}(u)$) leaves $(r, q) = (0, 1)$, where the last even vertex $d_{u, 2s-2}$ has degree $1 < 1 + \deg_{\mathrm{out}}(u) = \deg(u)$; deleting $d_{u, 2s-2}$ leaves $u$ with degree $\deg_{\mathrm{out}}(u) \le N < s$. $\square$

*(Remark: Whenever a vertex $u$ is in a core graph of size $\le N$ and has $D_{u, s}$ attached with $s > N$, every untouched $d_{u', k}$ with scale $s' \ge s$ has degree $s' \ge s$, so deleting the entire $D_{u, s} \setminus \{u\}$ followed immediately by $u$ keeps minimum degree at every single step — even when multiple vertices share the exact same scale $s$!)*

#### Construction of Core-Joined Blocks $A_0$ and $B_0$

For any non-empty subset $I \subseteq \{1, \dots, 2d\}$ (we use $I_A = \{2, 4, \dots, 2d\}$ and $I_B = \{1, 3, \dots, 2d-1\}$), define the graph $\mathcal{J}(I)$ as follows:
1. Take the **complete graph join** of the core graphs $\{G_i : i \in I\}$ (add all edges $\{u, v\}$ between $V(G_i)$ and $V(G_{i'})$ for distinct $i, i' \in I$).
2. To every vertex $u \in V_i^{(g)}$ ($i \in I$, $g \in \{1, 2, 3, 4\}$), attach a private copy of $D_{u, s_g}$ (no edges between any $d_{u, k}$ and any vertex outside $D_{u, s_g}$), with scales:
   $$s_1 = 1000 C, \qquad s_2 = 100 C, \qquad s_3 = 10 C, \qquad s_4 = C.$$

Note:
- **Chromatic number:** For every $i \in I$, $\chi(G_i) \ge 3$, so $\chi(\bigoplus_{i \in I} G_i) = \sum_{i \in I} \chi(G_i) \ge 3|I| \ge 3$. Any proper coloring of the core extends to every private $D_{u, s_g}$ using two colors from $\{1, 2, 3\} \setminus \{c(u)\}$ (one for odd $d_{u,k}$, one for even $d_{u,k}$), so $\chi(\mathcal{J}(I)) = \sum_{i \in I} \chi(G_i)$.
- Set $A_0 = \mathcal{J}(I_A)$ and $B_0 = \mathcal{J}(I_B)$. By monotonicity of $(\varphi_1, \dots, \varphi_{2d})$, writing $t = |\{i : \varphi_i \in \mathrm{SAT}\}|$:
  - If $t = 2s$ (**even**): $s$ odd-indexed and $s$ even-indexed formulas are satisfiable, so $\chi(B_0) = \chi(A_0) = 4d - s$.
  - If $t = 2s + 1$ (**odd**): $s + 1$ odd-indexed and $s$ even-indexed formulas are satisfiable, so $\chi(B_0) = 4d - s - 1$ and $\chi(A_0) = 4d - s = \chi(B_0) + 1$.

#### Gadget 1: $A_0^{\mathrm{good}}$ (with $\chi = \mathrm{sl} = \chi(A_0) + 2$)

Let $K_2 = (\{p, q\}, \{\{p, q\}\})$ be disjoint from $A_0$. Form $A_0^{\mathrm{good}}$ by adding all edges between $\{p, q\}$ and every **core** vertex $\bigcup_{i \in I_A} V(G_i)$ of $A_0$ (no edges between $\{p, q\}$ and any $d_{u, k}$), and attaching private copies $D_{p, s_0}$ and $D_{q, s_0}$ with scale $s_0 = 10^4 C$.

- **Chromatic number:** Every proper coloring assigns $2$ distinct colors to $\{p, q\}$, none of which can appear on any core vertex of $A_0$, giving $\chi(A_0^{\mathrm{good}}) \ge \chi(A_0) + 2$. Conversely, coloring $\{p, q\}$ with $\{1, 2\}$, the core of $A_0$ with $\{3, \dots, \chi(A_0)+2\}$, and every $D_{u, s_g}$ (including $D_{p, s_0}, D_{q, s_0}$) with two colors from $\{1, 2, 3\} \setminus \{c(u)\}$ gives **$\chi(A_0^{\mathrm{good}}) = \chi(A_0) + 2$**.
- **Valid $\mathrm{SL}$-ordering attaining $\chi(A_0) + 2$:** We construct the deletion order $\delta_A$ in five phases (so coloring order $\pi_A$ runs Phases 5, 4, 3, 2, 1):
  - *Phase 1 (Group 4):* For each $i \in I_A$, let $\sigma_i^{(4)}$ be the ordering of $V_i^{(4)}$ from Lemma 4 (SAT ordering if $\varphi_i \in \mathrm{SAT}$, UNSAT ordering if $\varphi_i \notin \mathrm{SAT}$). Delete $V_i^{(4)}$ (for all $i \in I_A$ in any order) in reverse order of $\sigma_i^{(4)}$, deleting $D_{u, s_4} \setminus \{u\}$ immediately before each $u$.
  - *Phase 2 (Group 3):* Delete $\bigcup_{i \in I_A} V_i^{(3)}$ in reverse order of: first the SAT indices $i \in I_A$ (in order of $\sigma_i^{(3)}$), then the UNSAT indices $i \in I_A$ in increasing index order $i = 2s_A + 2, 2s_A + 4, \dots, 2d$ (each in order of $\sigma_i^{(3)}$), deleting $D_{u, s_3} \setminus \{u\}$ immediately before each $u$.
  - *Phase 3 (Group 2):* Delete $\bigcup_{i \in I_A} V_i^{(2)}$ in reverse order of $\sigma_i^{(2)}$, deleting $D_{u, s_2} \setminus \{u\}$ immediately before each $u$.
  - *Phase 4 (Group 1):* Delete $\bigcup_{i \in I_A} V_i^{(1)}$ in reverse order of: $i = 2, 4, \dots, 2d$ (each in order of $\sigma_i^{(1)}$), deleting $D_{u, s_1} \setminus \{u\}$ immediately before each $u$.
  - *Phase 5 ($\{p, q\}$):* Delete $D_{q, s_0} \setminus \{q\}$, then $q$, then $D_{p, s_0} \setminus \{p\}$, then $p$.

  *Validity of $\delta_A$:* Throughout Phase $5 - g$ ($g \in \{1, 2, 3, 4\}$), every alive vertex in $V_i^{(g')}$ with $g' < g$ (or in $\{p, q\}$) still has its untouched $D_{u', s_{g'}}$ attached, hence has degree $\ge s_{g'} \ge 10 s_g$. Also, every core vertex $u$ in Phase $5 - g$ has at least $2$ alive neighbors outside its $D_{u, s_g}$ (namely $p, q$, which remain alive until Phase 5!) and at most $N < s_4 \le s_g$ neighbors outside $D_{u, s_g}$. By the Helper Claim, every deletion in Phases 1–4 attains the global minimum degree! In Phase 5, $p$ stays adjacent to $q$ until $q$ is deleted (so $\deg_{\mathrm{out}}(q) = 1$, Helper Claim applies to $D_{q, s_0}$); once $q$ is deleted, $D_{p, s_0}$ is a standalone $K_{s_0-1, s_0-1}$ joined to $p$, where every $d_{p,k}$ has degree $s_0 < 2(s_0-1) = \deg(p)$, so deleting pairs leaves $(r, q) = (1, 1)$, where $d_{p, \text{odd}}, d_{p, \text{even}}, p$ all have degree $2$ — delete $d_{p, \text{odd}}$ (deg 2), $d_{p, \text{even}}$ (deg 1), $p$ (deg 0). Thus $\pi_A \in \mathrm{SL}(A_0^{\mathrm{good}})$!

  *Coloring count of $\mathrm{SEQ}(A_0^{\mathrm{good}}, \pi_A)$:* Let $s_A = |\{i \in I_A : \varphi_i \in \mathrm{SAT}\}|$ and $u_A = d - s_A$ (so $\chi(A_0) = 3d + u_A$; by monotonicity, the SAT indices in $I_A$ are $2, 4, \dots, 2s_A$ and the UNSAT indices are $2s_A + 2, \dots, 2d$).
  1. Phase 5 (colored first): $p \mapsto 1$, $D_{p, s_0}$ gets $\{2, 3\}$; $q$ (adjacent to $p=1$, not to $D_{p, s_0}$) gets $2$, $D_{q, s_0}$ gets $\{1, 3\}$.
  2. Phase 4 (Group 1): all core vertices are adjacent to $p=1, q=2$ and to all other core blocks $G_{i'}$ ($i' \ne i$), and have no edges to any $D_{u, s}$. Writing $p_j = 3j$ for the $j$-th index $i_j = 2j \in I_A$ ($j = 1, \dots, d$), `SEQ` colors $V_{i_j}^{(1)}$ with $(p_j, p_j+1, p_j+2) = (3j, 3j+1, 3j+2)$. Each $D_{u, s_1}$ (no edges to $p, q$ or any other core vertex; $c(u) \ge 3$) gets $\{1, 2\}$.
  3. Phase 3 (Group 2): for each $j = 1, \dots, d$, every $u \in V_{i_j}^{(2)}$ sees $\{1, 2\}$ (from $p, q$) and $\{3j', 3j'+1, 3j'+2\}$ for all $j' \ne j$, so the smallest available colors are $\{3j, 3j+1, 3j+2\}$; by Lemma 4, `SEQ` assigns colors strictly in $\{3j, 3j+1\}$. Each $D_{u, s_2}$ gets $\{1, 2\}$.
  4. Phase 2 (Group 3):
     - First, for every SAT index $i_j$ ($j \le s_A$), the smallest available colors are $\{3j, 3j+1, 3j+2\}$; by Lemma 4 (SAT ordering), $V_{i_j}^{(3)}$ uses only $\{3j, 3j+1, 3j+2\}$, and each $D_{u, s_3}$ gets $\{1, 2\}$.
     - Next, for the UNSAT indices $i_j$ ($j = s_A + 1, \dots, d$) in increasing order, put $c_j := 3d + 2 + (j - s_A)$. By induction on $j$, when $V_{i_j}^{(3)}$ is colored, all colors in $\{1, \dots, c_j - 1\} \setminus \{3j, 3j+1, 3j+2\}$ are already blocked on $V_{i_j}$ (colors $\{1, 2\}$ by $p, q$; $\{3j', 3j'+1, 3j'+2\}$ by $V_{i_{j'}}^{(1)}$; and $\{3d+3, \dots, c_j - 1\}$ by $w_{1,1}$ of earlier UNSAT $V_{i_{j'}}^{(3)}$), while no color $\ge c_j$ has been used yet! By Lemma 4 (UNSAT ordering), `SEQ` colors all of $V_{i_j}^{(3)}$ strictly within $\{3j, 3j+1, 3j+2, c_j\}$ and **assigns $c_j$ to $w_{1,1}$**! Each $D_{u, s_3}$ gets $\{1, 2\}$.
  5. Phase 1 (Group 4): for each $j = 1, \dots, d$, every color in $\{1, \dots, 3d+2+u_A\} \setminus \{3j, 3j+1, 3j+2\}$ (if $j \le s_A$) or $\setminus \{3j, 3j+1, 3j+2, c_j\}$ (if $j > s_A$) is blocked on $V_{i_j}^{(4)}$, and all of $\{3j, 3j+1, 3j+2\}$ (resp. plus $c_j$) are already used; by Lemma 4, `SEQ` colors $V_{i_j}^{(4)}$ strictly within $\{3j, 3j+1, 3j+2\}$ (resp. plus $c_j$), and each $D_{u, s_4}$ gets $\{1, 2\}$.

  Total colors used: $3d + 2 + u_A = \chi(A_0) + 2 = \chi(A_0^{\mathrm{good}})$. Hence **$\mathrm{sl}(A_0^{\mathrm{good}}) = \chi(A_0^{\mathrm{good}}) = \chi(A_0) + 2$**.

#### Gadget 2: $B_0^{\mathrm{bad}}$ (with $\chi = \chi(B_0) + 2$ and $\mathrm{sl} = \chi(B_0) + 3$)

Let $C_6 = K_{3,3} - M$ be disjoint from $B_0$, with vertices $\{a_1, a_2, a_3, b_1, b_2, b_3\}$ and edges $\{\{a_p, b_q\} : p, q \in \{1, 2, 3\},\ p \neq q\}$. Form $B_0^{\mathrm{bad}}$ from $B_0 \sqcup C_6$ by:
1. Adding all edges between $V(C_6)$ and every **core** vertex $\bigcup_{i \in I_B} V(G_i)$ of $B_0$ (no edges between $V(C_6)$ and any $d_{u, k}$).
2. For each $p \in \{1, 2, 3\}$, attaching a forcing gadget $H_p$ consisting of two fresh independent sets $L_p, R_p$ with $|L_p| = |R_p| = r_p$, adding all edges between $L_p$ and $R_p \cup \{a_p, b_p\}$ (so $H_p \cup \{a_p, b_p\} \cong K_{\{a_p, b_p\} \cup R_p, L_p}$), and NO other edges leaving $L_p \cup R_p$. Set scales:
   $$r_3 = 10^4 C, \qquad r_2 = 10^8 C, \qquad r_1 = 10^{12} C.$$

- **Chromatic number:** Since $\chi(C_6) = 2$ and $C_6$ is completely joined to the core of $B_0$, $\chi(B_0^{\mathrm{bad}}) \ge \chi(B_0) + 2$. Conversely, color $\{a_1, a_2, a_3\} \mapsto 1$, $\{b_1, b_2, b_3\} \mapsto 2$, $L_p \mapsto 3$, $R_p \mapsto 1$ (for $p = 1, 2, 3$), the core of $B_0$ with $\{3, \dots, \chi(B_0)+2\}$, and every $D_{u, s_g}$ with two colors in $\{1, 2, 3\} \setminus \{c(u)\}$. Every edge is properly colored, so **$\chi(B_0^{\mathrm{bad}}) = \chi(B_0) + 2$**.

- **Lower bound $\mathrm{sl}(B_0^{\mathrm{bad}}) \ge \chi(B_0) + 3$ (every $\mathrm{SL}$-ordering):**
  Consider **any** $\mathrm{SL}$-ordering $\pi \in \mathrm{SL}(B_0^{\mathrm{bad}})$ (deletion order $\delta$).
  - Every vertex of $B_0$ has initial degree $\le 2 s_1 + N = 2000 C + N < 2001 C < r_3$.
  - Every vertex of $L_3 \cup R_3 \cup \{a_3, b_3\}$ has initial degree $\le r_3 + N < r_2$.
  - Every vertex of $L_2 \cup R_2 \cup \{a_2, b_2\}$ has initial degree $\le r_2 + N < r_1$.
  - Every vertex of $L_1 \cup R_1 \cup \{a_1, b_1\}$ has initial degree $\ge r_1$ (and stays $\ge r_1$ as long as no vertex of $L_1 \cup R_1 \cup \{a_1, b_1\}$ is deleted, because deletions outside $L_1 \cup R_1 \cup \{a_1, b_1\}$ do not affect edges inside $K_{\{a_1, b_1\} \cup R_1, L_1}$!).
  By the same induction for $p = 2, 3$, $\delta$ must delete **all** of $B_0$ before any vertex of $L_3 \cup R_3 \cup \{a_3, b_3\}$, all of $L_3 \cup R_3 \cup \{a_3, b_3\}$ before any vertex of $L_2 \cup R_2 \cup \{a_2, b_2\}$, and all of $L_2 \cup R_2 \cup \{a_2, b_2\}$ before any vertex of $L_1 \cup R_1 \cup \{a_1, b_1\}$.

  In reverse (coloring order $\pi$), `SEQ` therefore colors:
  1. First all of $K_{\{a_1, b_1\} \cup R_1, L_1}$. By Lemma 2, there is a color $c_1 \in \{1, 2\}$ such that $c(a_1) = c(b_1) = c_1$ (and $L_1, R_1$ receive $\{1, 2\}$, with no edges leaving $K_1$).
  2. Next all of $L_2 \cup R_2 \cup \{a_2, b_2\}$. Since $\{a_2, b_1\}, \{b_2, a_1\} \in E(C_6)$, we have $c(a_2) \ne c_1$ and $c(b_2) \ne c_1$.
  3. Next all of $L_3 \cup R_3 \cup \{a_3, b_3\}$.
     - If $c(a_2) \ne c(b_2)$, then $\{c_1, c(a_2), c(b_2)\}$ already gives $3$ distinct colors on $V(C_6)$.
     - If $c(a_2) = c(b_2) = c_2$ (with $c_2 \ne c_1$), then $a_3$ is adjacent to both $b_1$ (color $c_1$) and $b_2$ (color $c_2$), so $c(a_3) \notin \{c_1, c_2\}$, giving $3$ distinct colors $\{c_1, c_2, c(a_3)\}$ on $V(C_6)$.
  4. Finally all of $B_0$. Since every core vertex of $B_0$ is adjacent to **all** of $V(C_6)$, at least $3$ distinct colors are forbidden on the entire core of $B_0$. Hence `SEQ` uses at least $\chi(B_0)$ additional colors on the core of $B_0$, for a total of at least $\chi(B_0) + 3$ colors! Thus **$\mathrm{sl}(B_0^{\mathrm{bad}}) \ge \chi(B_0) + 3$**.

- **Upper bound $\mathrm{sl}(B_0^{\mathrm{bad}}) \le \chi(B_0) + 3$:**
  Delete $B_0$ in the exact same Phases 1–4 as in $A_0^{\mathrm{good}}$ (using $I_B$, with $V(C_6)$ remaining alive throughout, giving $\deg_{\mathrm{out}}(u) \ge 6 \ge 1$ and $\deg_{\mathrm{out}}(u) \le N < s_4$). Then delete each $H_p \cup \{a_p, b_p\}$ for $p = 3, 2, 1$ in turn. When phase $p$ starts, the remaining induced subgraph on $L_p \cup R_p \cup \{a_p, b_p\}$ has $|R_p| = |L_p| = r_p$, with each $a_p, b_p$ having $e_p = p - 1 \in \{2, 1, 0\}$ remaining edges to $\{a_{p'}, b_{p'} : p' < p\}$. Tracking $(r, l) = (|R_p|, |L_p|)$, every vertex of $R_p$ has degree $l$, every vertex of $L_p$ has degree $r + 2$, and $a_p, b_p$ each have degree $l + e_p$:
  1. Delete $2$ vertices of $R_p$: at $(r_p, r_p)$ and $(r_p - 1, r_p)$, we have $l = r_p \le r + 2$ and $l \le l + e_p$, so $R_p$ attains minimum degree (and strictly below $r_{p-1}$ for $p \in \{2, 3\}$).
  2. Alternate deleting $1$ from $L_p$ and $1$ from $R_p$ for $k = r_p, r_p - 1, \dots, 3$:
     - At $(k-2, k)$: $\deg(L_p) = k = \deg(R_p) \le k + e_p = \deg(a_p)$, so deleting $1$ from $L_p$ attains minimum degree.
     - At $(k-2, k-1)$: $\deg(R_p) = k - 1 < k = \deg(L_p)$ and $k - 1 \le k - 1 + e_p = \deg(a_p)$, so deleting $1$ from $R_p$ attains minimum degree.
  3. At $(0, 2)$: $\deg(L_p) = 2 \le 2 + e_p = \deg(a_p)$, so delete one vertex of $L_p$ to reach $(0, 1)$, where $\deg(L_p) = 2$ and $\deg(a_p) = \deg(b_p) = 1 + e_p$:
     - For $p = 3$ ($e_3 = 2$) and $p = 2$ ($e_2 = 1$): $\deg(L_p) = 2 \le 1 + e_p$, so delete the last vertex of $L_p$, then $a_p$, then $b_p$ (both degree $e_p < r_{p-1}$).
     - For $p = 1$ ($e_1 = 0$): $\deg(a_1) = \deg(b_1) = 1 < 2 = \deg(L_1)$, so delete $a_1$ (deg $1$), then $b_1$ (deg $1$), then the last vertex of $L_1$ (deg $0$).

  In reverse (coloring order), `SEQ` colors:
  - $L_1^{\mathrm{last}} \mapsto 1$, $a_1, b_1 \mapsto 2$, remaining $L_1 \mapsto 1$, $R_1 \mapsto 2$ (all edges of $K_{\{a_1,b_1\}\cup R_1, L_1}$ go between color $1$ and color $2$);
  - $a_2, b_2 \mapsto 1$ (adjacent to $b_1 = 2, a_1 = 2$, no edges to $L_1, R_1$), $L_2 \mapsto 2$ (no edges to $H_1$), $R_2 \mapsto 1$;
  - $a_3, b_3 \mapsto 3$ (adjacent to $b_1 = 2, b_2 = 1, a_1 = 2, a_2 = 1$), $L_3 \mapsto 1$, $R_3 \mapsto 2$;
  - Core of $B_0$ (seeing $\{1, 2, 3\}$ on $V(C_6)$, and no edges to any $L_p, R_p$): by the exact same Phase 4–1 argument as $A_0^{\mathrm{good}}$ (shifted by $+1$, using base color $p_j = 3j + 1$ and UNSAT colors $c_j = 3d + 3 + (j - s_B)$), uses exactly $\chi(B_0)$ colors $\{4, \dots, \chi(B_0)+3\}$, while every $D_{u, s_g}$ receives $\{1, 2\}$.

  Total colors used: $\chi(B_0) + 3$. Hence **$\mathrm{sl}(B_0^{\mathrm{bad}}) = \chi(B_0) + 3$**!

#### Final Graph $G = A_0^{\mathrm{good}} \sqcup B_0^{\mathrm{bad}}$

Output the disjoint union $G = A_0^{\mathrm{good}} \sqcup B_0^{\mathrm{bad}}$. By Lemma 1:
$$\chi(G) = \max\bigl(\chi(A_0) + 2,\ \chi(B_0) + 2\bigr), \qquad \mathrm{sl}(G) = \max\bigl(\chi(A_0) + 2,\ \chi(B_0) + 3\bigr).$$
- **If $x \in L$ ($t = 2s + 1$ odd):** $\chi(A_0) = \chi(B_0) + 1$, so $\chi(G) = \chi(B_0) + 3 = \mathrm{sl}(G)$, hence $G \in \mathrm{SL\text{-}SEQ\text{-}EXACT\text{-}COLOR}$.
- **If $x \notin L$ ($t = 2s$ even):** $\chi(A_0) = \chi(B_0)$, so $\chi(G) = \chi(B_0) + 2 < \chi(B_0) + 3 = \mathrm{sl}(G)$, hence $G \notin \mathrm{SL\text{-}SEQ\text{-}EXACT\text{-}COLOR}$.

Thus $x \in L \iff G \in \mathrm{SL\text{-}SEQ\text{-}EXACT\text{-}COLOR}$, completing the proof. $\square$

---

## 4. Verification

Run `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-sl-seq-exact-color/verify.py` (100% pure integer arithmetic, zero floats/`Fraction`/`Decimal`/division operators, AST-self-audited). It verifies:
- Lemma 1 (disjoint union) on small concrete graphs via exact enumeration of all `SL`-orderings.
- Lemma 2 (`K_{A,B}` invariance) exhaustively over all `6! = 720` permutations of `K_{4,2}` and `5! = 120` of `K_{3,2}`.
- Lemma 4 (clause gadget + tautological clause) over all 4 `(ℓ_1, ℓ_2)` patterns (SAT and UNSAT), all 3 SAT `(w_1, ℓ_3)` patterns, all 6 UNSAT `(w_1, ℓ_3)` patterns, and unsatisfiability of `(0, 0, 0)`.
- Helper Claim (`D_{u,s}` alternating-pair deletion) and `H_p` deletion schedules (`p = 1, 2, 3`), checking exact minimum-degree attainment at every single vertex deletion step!
- End-to-end exact `SL-SEQ` execution of `A_0^{good}` and `B_0^{bad}` (and `G = A_0^{good} ⊔ B_0^{bad}`) across all `5` monotonicity patterns `t ∈ {0, 1, 2, 3, 4}` for `d = 2` (using scaled-down `C` whose exact degree-separation inequalities are asserted), verifying `sl(A_0^{good}) = χ(A_0) + 2`, `sl(B_0^{bad}) = χ(B_0) + 3`, and `G ∈ SL-SEQ-EXACT-COLOR ⇔ t is odd`.
