# Improved Upper Bound $\mathrm{NRD}(\mathrm{BCK}, n) = O(n^{6/5})$: Refuting Tightness of Theorem 1.1 of `arXiv:2610.38664v1`

## 1. Exact Statement, Primary Source, and Scope

**Primary source:** Joshua Brakensiek, David Conlon, Venkatesan Guruswami, Xiaoyu He, Jiaxi Nie, Maya Sankar, and Hung-Hsun Hans Yu, *"Upper Bounds for CSP Non-redundancy via Locally Decodable Codes"*, `arXiv:2610.38664v1` (`2026-10-28`), Section 1 (`main.tex` L185–208, Theorem 1.1 / `thm:BCK`), Section 2 (`main.tex` L284–309, Definitions 2.1–2.3 and Proposition 2.4), Section 3 (`main.tex` L467–534, Lemma 3.1 / `lem:3-uniform-4/3`), and Section 5 *Conclusion* (`main.tex` L939).

**Definitions (`main.tex` L187, L284–296, L471):**
- For a finite domain $D$, arity $r \ge 1$, and non-trivial predicate $R \subseteq D^r$, an instance of $\mathrm{CSP}(R)$ is $(V, E)$ with $|V| = n$ variables and clauses $E \subseteq V^r$. It is *non-redundant* if for every $e \in E$ there exists a witness assignment $f_e : V \to D$ such that $f_e(e) \notin R$ and $f_e(e') \in R$ for all $e' \in E \setminus \{e\}$. The *non-redundancy* $\mathrm{NRD}(R, n)$ is the maximum $|E|$ over all non-redundant instances on $n$ variables.
- For a promise relation $P \subsetneq Q \subseteq D^r$, $(V, E)$ is a non-redundant instance of $\mathrm{CSP}(P \mid Q)$ if for every $e \in E$ there exists $f_e : V \to D$ such that (1) $f_e(e') \in Q$ for all $e' \in E$, (2) $f_e(e') \in P$ for all $e' \in E \setminus \{e\}$, and (3) $f_e(e) \notin P$. Denote the maximum $|E|$ on $n$ variables by $\mathrm{NRD}(P \mid Q, n)$.
- The $\mathrm{BCK}$ predicate and its completion $\mathrm{BCK}^+$ over $D = \{0, 1, 2\}$ ($r = 3$) are:
  $$\mathrm{BCK} = \{(0,2,1), (1,0,2), (1,2,0), (2,0,1), (2,1,0)\} \subseteq \{0,1,2\}^3,$$
  $$\mathrm{BCK}^+ = \mathrm{BCK} \cup \{(0,1,2)\} = S_3 \subseteq \{0,1,2\}^3.$$
- **Theorem 1.1 (`thm:BCK`, `main.tex` L206–208):** $\mathrm{NRD}(\mathrm{BCK}, n) = O(n^{4/3})$.

**Verbatim open question (`main.tex` L939):**
> We conclude with two open questions. First, is Theorem 1.1 tight? If not, is it possible that $\mathrm{NRD}(\mathrm{BCK}, n) = O(n)$?

**What is settled here and what remains open:**
- **Settled (unconditional negative answer to *"First, is Theorem 1.1 tight?"*):** We prove **Theorem 1** below: for every integer $n \ge 1$,
  $$\mathrm{NRD}(\mathrm{BCK}, n) < 8 \cdot 3^{6/5} \, n^{6/5} + 2n + 1 < 33 \, n^{6/5},$$
  so $\mathrm{NRD}(\mathrm{BCK}, n) = O(n^{6/5}) = o(n^{4/3})$. Thus Theorem 1.1 of `arXiv:2610.38664v1` is **not tight**, and its exponent is strictly improved from $4/3$ to $6/5$ via a completely elementary, self-contained proof that avoids the Dvir–Saraf–Wigderson design-matrix theorem (`DSW14`).
- **Not settled (explicitly left open):** The follow-up question *"is it possible that $\mathrm{NRD}(\mathrm{BCK}, n) = O(n)$?"* remains open; the true growth rate is now narrowed to $\Omega(n) \le \mathrm{NRD}(\mathrm{BCK}, n) \le O(n^{6/5})$. In Section 4 (**Proposition 2**), we exhibit an explicit family of connected, $q$-regular, linear, $3$-partite, $(6,3)$-free hypergraphs with $C_4$-free shadows achieving $\dim \ker_{\mathbb{R}}(A) = \Omega(N/d^2)$, showing that the fourth-moment spectral kernel bound is asymptotically tight and pinpointing the barrier to further improvement.

---

## 2. Main Result

**Theorem 1.** *For every integer $n \ge 1$,*
$$\mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n) < 8 \cdot 3^{6/5} \, n^{6/5} < 30 \, n^{6/5},$$
*and*
$$\mathrm{NRD}(\mathrm{BCK}, n) < 30 \, n^{6/5} + 2n + 1 \le 33 \, n^{6/5}.$$
*In particular, $\mathrm{NRD}(\mathrm{BCK}, n) = O(n^{6/5})$, so Theorem 1.1 of `arXiv:2610.38664v1` ($\mathrm{NRD}(\mathrm{BCK}, n) = O(n^{4/3})$) is not tight.*

### Proof Overview

Brakensiek et al. (`2610.38664v1`, Lemma 3.1) reduce $\mathrm{NRD}(\mathrm{BCK}, n)$ to a linear $3$-partite $3$-uniform hypergraph $H = (V_1 \sqcup V_2 \sqcup V_3, E)$ on $N = 3n$ vertices, peel to minimum degree $d = |E|/(2N)$, apply the Dvir–Saraf–Wigderson 2-query LCC rank bound (`DSW14`) to bound $\dim W_i = O(N/d)$, and take the Hadamard product $|E'| \le \dim W_0 \cdot \dim W_1 = O(N^2/d^2)$, yielding $|E| = O(N^{4/3})$.

Our proof exploits two observations together:
1. All three bipartite shadow graphs $G_{12}, G_{23}, G_{13}$ of $H$ are **$C_4$-free** (an elementary consequence of the unique-extension property of $\mathrm{BCK} = S_3 \setminus \{(0,1,2)\}$, extending the projection argument of Brakensiek–Guruswami–Jansen–Lagerkvist–Wahlström `arXiv:2507.07942v3`).
2. For the vertex–edge incidence matrix $A \in \{0,1\}^{E' \times V'}$ of the peeled linear hypergraph $H'$, we have the exact identity
   $$A^T A = D + B = D^{1/2}(I + M)D^{1/2},$$
   where $D = \operatorname{diag}(d_v)_{v \in V'}$ is the diagonal degree matrix, $B$ is the adjacency matrix of the simple 2-section graph $G_2(H')$, and $M = D^{-1/2} B D^{-1/2}$ is real symmetric. Hence $\dim \ker_{\mathbb{R}}(A)$ equals the multiplicity of the eigenvalue $-1$ of $M$, while $y = (\sqrt{d_v})_{v \in V'}$ is an eigenvector of $M$ with eigenvalue $+2$. Therefore $\dim \ker_{\mathbb{R}}(A) + 16 \le \operatorname{Tr}(M^4)$. Using $C_4$-freeness of all three shadows $G'_{12}, G'_{23}, G'_{13}$, every non-degenerate closed $4$-walk in $G_2(H')$ visits all three parts and is counted via at most one common neighbor per pair, giving $\operatorname{Tr}(M^4) < \frac{32 N}{d^2}$ (a factor-$d$ improvement over $O(N/d)$). Plugging $\dim W_i < \frac{32 N}{d^2}$ into $|E'| \le \dim W_0 \cdot \dim W_1$ yields $|E| < 8 N^{6/5}$.

---

## 3. Complete Self-Contained Proof of Theorem 1

### Lemma 1 (Linear Upper Bound for $\mathrm{BCK}^+$ and Triangle Inequality)

*For every integer $n \ge 1$,*
$$\mathrm{NRD}(\mathrm{BCK}^+, n) \le 2n + 1 \qquad \text{and} \qquad \mathrm{NRD}(\mathrm{BCK}, n) \le \mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n) + 2n + 1.$$

*Proof.* First, let $(V, E)$ be any non-redundant instance of $\mathrm{CSP}(\mathrm{BCK}^+)$ on $|V| = n$ variables with witnesses $\{f_e : V \to \{0,1,2\}\}_{e \in E}$ (note that clauses $e = (a,b,c) \in V^3$ may a priori have repeated variables). Index $\mathbb{R}^{2n+1}$ by $(V \times \{0,1\}) \sqcup \{\star\}$. For each triple $e = (a,b,c) \in V^3$ and each $i \in \{0,1\}$, define
$$r_{e, i} := \mathbf{e}_{(a,i)} + \mathbf{e}_{(b,i)} + \mathbf{e}_{(c,i)} - \mathbf{e}_{\star} \in \mathbb{R}^{2n+1},$$
where $\mathbf{e}_p$ denotes the $p$-th standard basis vector (so repeated variables simply add their coefficients). For any assignment $f : V \to \{0,1,2\}$, define $w(f) \in \{0,1\}^{2n+1}$ by $w(f)_{(v,i)} := \mathbf{1}[f(v) = i]$ and $w(f)_{\star} := 1$. Then for every $e' = (a,b,c) \in V^3$ and $i \in \{0,1\}$,
$$r_{e', i} \cdot w(f) = \mathbf{1}[f(a) = i] + \mathbf{1}[f(b) = i] + \mathbf{1}[f(c) = i] - 1.$$
Observe that $r_{e', 0} \cdot w(f) = 0$ and $r_{e', 1} \cdot w(f) = 0$ hold simultaneously if and only if among the three values $f(a), f(b), f(c) \in \{0,1,2\}$ there is exactly one $0$ and exactly one $1$ — which forces the third value to be $2$, i.e., $(f(a), f(b), f(c)) \in S_3 = \mathrm{BCK}^+$.

Consequently, for each $e \in E$, since $f_e(e) \notin \mathrm{BCK}^+$, there exists $i(e) \in \{0,1\}$ with $r_{e, i(e)} \cdot w(f_e) \neq 0$, whereas for every $e' \in E \setminus \{e\}$, $f_e(e') \in \mathrm{BCK}^+$ gives $r_{e', i(e')} \cdot w(f_e) = 0$. Let $R \in \mathbb{R}^{E \times (2n+1)}$ have rows $r_{e, i(e)}$ and $W \in \mathbb{R}^{(2n+1) \times E}$ have columns $w(f_e)$. Then $RW \in \mathbb{R}^{E \times E}$ is diagonal with all diagonal entries nonzero, so
$$|E| = \operatorname{rank}_{\mathbb{R}}(RW) \le \operatorname{rank}_{\mathbb{R}}(R) \le 2n + 1.$$
Hence $\mathrm{NRD}(\mathrm{BCK}^+, n) \le 2n + 1$.

Second, let $(V, E)$ be any non-redundant instance of $\mathrm{CSP}(\mathrm{BCK})$ on $|V| = n$ variables with witnesses $\{f_e\}_{e \in E}$. Partition $E = E_1 \sqcup E_2$, where
$$E_1 := \{e \in E : f_e(e) \in \mathrm{BCK}^+ \setminus \mathrm{BCK}\} = \{e \in E : f_e(e) = (0,1,2)\}, \qquad E_2 := \{e \in E : f_e(e) \notin \mathrm{BCK}^+\}.$$
For every $e \in E_1$, $f_e$ satisfies all $e' \in E_1 \setminus \{e\}$ under $\mathrm{BCK} \subset \mathrm{BCK}^+$, satisfies $e$ under $\mathrm{BCK}^+$, and falsifies $e$ under $\mathrm{BCK}$; thus $(V, E_1)$ is a non-redundant instance of $\mathrm{CSP}(\mathrm{BCK} \mid \mathrm{BCK}^+)$, so $|E_1| \le \mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n)$. For every $e \in E_2$, $f_e$ falsifies $e$ under $\mathrm{BCK}^+$ and satisfies all $e' \in E_2 \setminus \{e\}$ under $\mathrm{BCK} \subset \mathrm{BCK}^+$; thus $(V, E_2)$ is a non-redundant instance of $\mathrm{CSP}(\mathrm{BCK}^+)$, so $|E_2| \le \mathrm{NRD}(\mathrm{BCK}^+, n) \le 2n + 1$. Therefore $|E| = |E_1| + |E_2| \le \mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n) + 2n + 1$. $\square$

---

### Lemma 2 (3-Lift Reduction to 3-Partite Linear Hypergraphs)

*Let $(V, E)$ be a non-redundant instance of $\mathrm{CSP}(\mathrm{BCK} \mid \mathrm{BCK}^+)$ on $|V| = n$ variables. Define its $3$-lift $H = (V_{\mathrm{lift}}, E_{\mathrm{lift}})$ by $V_j := V \times \{j\}$ ($j \in \{1,2,3\}$), $V_{\mathrm{lift}} := V_1 \sqcup V_2 \sqcup V_3$ (so $|V_{\mathrm{lift}}| = 3n$), and*
$$E_{\mathrm{lift}} := \{((e_1, 1), (e_2, 2), (e_3, 3)) : (e_1, e_2, e_3) \in E\} \subseteq V_1 \times V_2 \times V_3.$$
*Then $|E_{\mathrm{lift}}| = |E|$, and for every $\tilde{e} \in E_{\mathrm{lift}}$ there exists a witness map $\tilde{f}_{\tilde{e}} : V_{\mathrm{lift}} \to \{0,1,2\}$ such that $\tilde{f}_{\tilde{e}}(\tilde{e}) = (0,1,2)$ and $\tilde{f}_{\tilde{e}}(\tilde{e}') \in \mathrm{BCK}$ for all $\tilde{e}' \in E_{\mathrm{lift}} \setminus \{\tilde{e}\}$. Moreover, $H$ is a linear $3$-uniform hypergraph (no two distinct hyperedges share two vertices).*

*Proof.* The map $(e_1, e_2, e_3) \mapsto ((e_1, 1), (e_2, 2), (e_3, 3))$ is a bijection $E \to E_{\mathrm{lift}}$, so $|E_{\mathrm{lift}}| = |E|$. Given a witness $f_e : V \to \{0,1,2\}$ for $e \in E$ in $\mathrm{CSP}(\mathrm{BCK} \mid \mathrm{BCK}^+)$, we have $f_e(e) \in \mathrm{BCK}^+ \setminus \mathrm{BCK} = \{(0,1,2)\}$ and $f_e(e') \in \mathrm{BCK}$ for all $e' \in E \setminus \{e\}$. Setting $\tilde{f}_{\tilde{e}}(v, j) := f_e(v)$ yields $\tilde{f}_{\tilde{e}}(\tilde{e}) = (0,1,2)$ and $\tilde{f}_{\tilde{e}}(\tilde{e}') = f_e(e') \in \mathrm{BCK}$ for all $\tilde{e}' \in E_{\mathrm{lift}} \setminus \{\tilde{e}\}$.

To verify linearity, suppose two distinct edges $e = (u, v, w)$ and $e' = (u', v', w')$ in $E_{\mathrm{lift}}$ share two vertices. Because $H$ is $3$-partite, they agree in the same two coordinates:
- If $u = u'$ and $v = v'$ (with $w \neq w'$), then $\tilde{f}_e(u') = 0$ and $\tilde{f}_e(v') = 1$, which is impossible since no triple in $\mathrm{BCK}$ begins with $(0, 1)$.
- If $u = u'$ and $w = w'$ (with $v \neq v'$), then $\tilde{f}_e(u') = 0$ and $\tilde{f}_e(w') = 2$, impossible since no triple in $\mathrm{BCK}$ has pattern $(0, \cdot, 2)$.
- If $v = v'$ and $w = w'$ (with $u \neq u'$), then $\tilde{f}_e(v') = 1$ and $\tilde{f}_e(w') = 2$, impossible since no triple in $\mathrm{BCK}$ ends with $(1, 2)$.

Hence $|e \cap e'| \le 1$ for all distinct $e, e' \in E_{\mathrm{lift}}$. $\square$

---

### Lemma 3 ($C_4$-Freeness of All Three Bipartite Shadows)

*Let $H = (V_1 \sqcup V_2 \sqcup V_3, E)$ be a $3$-partite $3$-uniform hypergraph equipped with witness maps $\{f_e : V_1 \sqcup V_2 \sqcup V_3 \to \{0,1,2\}\}_{e \in E}$ satisfying $f_e(e) = (0,1,2)$ and $f_e(e') \in \mathrm{BCK}$ for all $e' \in E \setminus \{e\}$. For each $\{a, b\} \subset \{1,2,3\}$ with $a < b$, define the bipartite shadow graph $G_{ab}$ on $V_a \sqcup V_b$ with edge set*
$$E(G_{ab}) := \{\{x, y\} : x \in V_a,\ y \in V_b,\ \exists e \in E \text{ with } e_a = x \text{ and } e_b = y\}.$$
*Then $G_{12}$, $G_{13}$, and $G_{23}$ are all $C_4$-free.*

*Proof.* Note first that $\mathrm{BCK}$ has the following unique-extension property for every coordinate matching $(0,1,2)$:
- The unique triple in $\mathrm{BCK}$ with first coordinate $0$ is $(0, 2, 1)$.
- The unique triple in $\mathrm{BCK}$ with second coordinate $1$ is $(2, 1, 0)$.
- The unique triple in $\mathrm{BCK}$ with third coordinate $2$ is $(1, 0, 2)$.

We now check each of the three shadows explicitly:
1. **$G_{12}$ is $C_4$-free.** Suppose for contradiction that $u_1 \neq u_2 \in V_1$ and $v_1 \neq v_2 \in V_2$ form a $4$-cycle $u_1 - v_1 - u_2 - v_2 - u_1$ in $G_{12}$. Then $E$ contains four edges $e_{11} = (u_1, v_1, w_{11})$, $e_{12} = (u_1, v_2, w_{12})$, $e_{21} = (u_2, v_1, w_{21})$, and $e_{22} = (u_2, v_2, w_{22})$, which are pairwise distinct since their projections onto $V_1 \times V_2$ are pairwise distinct. Consider $f := f_{e_{11}}$:
   - $f(u_1) = 0$ and $f(v_1) = 1$.
   - Since $e_{12} \neq e_{11}$ and $f(u_1) = 0$, $f(e_{12}) \in \mathrm{BCK}$ forces $f(e_{12}) = (0, 2, 1)$, so $f(v_2) = 2$.
   - Since $e_{21} \neq e_{11}$ and $f(v_1) = 1$, $f(e_{21}) \in \mathrm{BCK}$ forces $f(e_{21}) = (2, 1, 0)$, so $f(u_2) = 2$.
   - On $e_{22} \neq e_{11}$, we now have $f(u_2) = 2 = f(v_2)$, contradicting $f(e_{22}) \in \mathrm{BCK} \subseteq S_3$.
2. **$G_{13}$ is $C_4$-free.** Suppose $u_1 \neq u_2 \in V_1$ and $w_1 \neq w_2 \in V_3$ give four distinct edges $e_{11} = (u_1, v_{11}, w_1)$, $e_{12} = (u_1, v_{12}, w_2)$, $e_{21} = (u_2, v_{21}, w_1)$, $e_{22} = (u_2, v_{22}, w_2)$ in $E$. Under $f := f_{e_{11}}$: $f(u_1) = 0$ and $f(w_1) = 2$; $e_{12} \neq e_{11}$ forces $f(e_{12}) = (0, 2, 1)$ so $f(w_2) = 1$; $e_{21} \neq e_{11}$ forces $f(e_{21}) = (1, 0, 2)$ so $f(u_2) = 1$; thus $f(u_2) = 1 = f(w_2)$ on $e_{22}$, contradicting $f(e_{22}) \in \mathrm{BCK}$.
3. **$G_{23}$ is $C_4$-free.** Suppose $v_1 \neq v_2 \in V_2$ and $w_1 \neq w_2 \in V_3$ give four distinct edges $e_{11} = (u_{11}, v_1, w_1)$, $e_{12} = (u_{12}, v_1, w_2)$, $e_{21} = (u_{21}, v_2, w_1)$, $e_{22} = (u_{22}, v_2, w_2)$ in $E$. Under $f := f_{e_{11}}$: $f(v_1) = 1$ and $f(w_1) = 2$; $e_{12} \neq e_{11}$ forces $f(e_{12}) = (2, 1, 0)$ so $f(w_2) = 0$; $e_{21} \neq e_{11}$ forces $f(e_{21}) = (1, 0, 2)$ so $f(v_2) = 0$; thus $f(v_2) = 0 = f(w_2)$ on $e_{22}$, contradicting $f(e_{22}) \in \mathrm{BCK}$. $\square$

---

### Lemma 4 (Fourth-Moment Spectral Kernel Bound for Linear 3-Partite Hypergraphs with $C_4$-Free Shadows)

*Let $H' = (V', E')$ be a nonempty linear $3$-partite $3$-uniform hypergraph with tripartition $V' = V'_1 \sqcup V'_2 \sqcup V'_3$ such that:*
1. *Every vertex $v \in V'$ has degree $d_v := \deg_{H'}(v) \ge d$ for some real number $d > 0$ (hence $d_v \ge 1$ for all $v \in V'$).*
2. *All three bipartite shadow graphs $G'_{12}, G'_{13}, G'_{23}$ are $C_4$-free.*

*Let $A \in \{0,1\}^{E' \times V'}$ be the vertex–edge incidence matrix of $H'$ ($A_{e, v} = 1$ if $v \in e$ and $0$ otherwise). Then*
$$\dim \ker_{\mathbb{R}}(A) + 16 < \frac{8 |V'|}{d^2} + \frac{12 |E'|}{d^3}.$$

*Proof.* Let $G_2(H')$ be the simple $2$-section graph on vertex set $V'$, in which distinct vertices $u, v \in V'$ are adjacent (written $u \sim v$) iff they lie in a common hyperedge of $E'$. Since $H'$ is $3$-partite and linear:
- Every pair of vertices lies in at most one hyperedge of $E'$, so $G_2(H')$ is the edge-disjoint union of the three simple bipartite graphs $G'_{12}, G'_{13}, G'_{23}$ (in particular, $G_2(H')$ is loopless and $3$-partite).
- For every $u \in V'_a$ and each $b \in \{1,2,3\} \setminus \{a\}$, each of the $d_u$ hyperedges containing $u$ contributes a distinct neighbor in $V'_b$, so $|N_{G'_{ab}}(u)| = d_u$ and $\deg_{G_2(H')}(u) = 2 d_u$.

Let $B \in \{0,1\}^{V' \times V'}$ be the adjacency matrix of $G_2(H')$, and let $D := \operatorname{diag}(d_v)_{v \in V'}$. For any $u, v \in V'$,
$$(A^T A)_{v, v} = \sum_{e \in E'} A_{e, v}^2 = d_v, \qquad (A^T A)_{u, v} = |\{e \in E' : u, v \in e\}| = B_{u, v} \quad (u \neq v),$$
where the second equality uses linearity of $H'$. Thus $A^T A = D + B$.

Since $d_v \ge d > 0$ for all $v \in V'$, the diagonal matrix $D^{1/2}$ is invertible, and the matrix
$$M := D^{-1/2} B D^{-1/2} \in \mathbb{R}^{V' \times V'}$$
is real symmetric, with entries $M_{u, v} = (d_u d_v)^{-1/2}$ if $u \sim v$ and $0$ otherwise. Furthermore,
$$D^{-1/2} A^T A D^{-1/2} = I + M.$$
For any $x \in \mathbb{R}^{V'}$,
$$A x = 0 \iff \|A x\|_2^2 = x^T A^T A x = 0 \iff A^T A x = 0 \iff (I + M)(D^{1/2} x) = 0 \iff M (D^{1/2} x) = -(D^{1/2} x).$$
Since $D^{1/2}$ is invertible, $\dim \ker_{\mathbb{R}}(A)$ equals the multiplicity of the eigenvalue $-1$ of $M$.

In addition, let $y \in \mathbb{R}^{V'}$ be defined by $y_v := \sqrt{d_v} > 0$. Because $E' \neq \emptyset$, $V'$ is nonempty and $y \neq 0$. For every $u \in V'$,
$$(M y)_u = \sum_{v \sim u} \frac{1}{\sqrt{d_u d_v}} \sqrt{d_v} = \frac{\deg_{G_2(H')}(u)}{\sqrt{d_u}} = \frac{2 d_u}{\sqrt{d_u}} = 2 y_u.$$
Hence $+2$ is an eigenvalue of $M$ (with multiplicity at least $1$, distinct from $-1$). By the spectral theorem for real symmetric matrices, all eigenvalues $\lambda_1, \dots, \lambda_{|V'|}$ of $M$ are real, so $\lambda_j^4 \ge 0$ for every $j$ and therefore
$$\operatorname{Tr}(M^4) = \sum_{j=1}^{|V'|} \lambda_j^4 \ge 2^4 + \dim \ker_{\mathbb{R}}(A) \cdot (-1)^4 = 16 + \dim \ker_{\mathbb{R}}(A). \tag{1}$$

We now upper-bound $\operatorname{Tr}(M^4)$ directly from its closed $4$-walk expansion:
$$\operatorname{Tr}(M^4) = \sum_{(x_0, x_1, x_2, x_3) \in (V')^4} M_{x_0 x_1} M_{x_1 x_2} M_{x_2 x_3} M_{x_3 x_0} = \sum_{\substack{(x_0, x_1, x_2, x_3) \in (V')^4 \\ x_0 \sim x_1 \sim x_2 \sim x_3 \sim x_0}} \frac{1}{d_{x_0} d_{x_1} d_{x_2} d_{x_3}}. \tag{2}$$
Partition the closed $4$-walks $(x_0, x_1, x_2, x_3)$ in (2) into two disjoint sets:

**Set 1 (degenerate $4$-walks: $x_0 = x_2$ or $x_1 = x_3$).** Since every summand is positive, the total contribution of Set 1 is at most the sum over $x_0 = x_2$ plus the sum over $x_1 = x_3$. For $x_0 = x_2$, using $d_{x_1} \ge d$ and $\deg_{G_2(H')}(x_0) = 2 d_{x_0}$,
$$\sum_{x_0 \in V'} \sum_{x_1 \sim x_0} \sum_{x_3 \sim x_0} \frac{1}{d_{x_0}^2 d_{x_1} d_{x_3}} = \sum_{x_0 \in V'} \frac{1}{d_{x_0}^2} \left( \sum_{x_1 \sim x_0} \frac{1}{d_{x_1}} \right)^2 \le \sum_{x_0 \in V'} \frac{1}{d_{x_0}^2} \left( \frac{2 d_{x_0}}{d} \right)^2 = \frac{4 |V'|}{d^2}.$$
By the cyclic relabeling $(x_0, x_1, x_2, x_3) \mapsto (x_1, x_2, x_3, x_0)$, the sum over $x_1 = x_3$ is likewise at most $\frac{4 |V'|}{d^2}$. Hence Set 1 contributes at most $\frac{8 |V'|}{d^2}$.

**Set 2 (non-degenerate $4$-cycles: $x_0 \neq x_2$ and $x_1 \neq x_3$).** Since $G_2(H')$ is loopless, consecutive vertices in any walk are distinct, so every $(x_0, x_1, x_2, x_3)$ in Set 2 consists of four pairwise distinct vertices forming a $C_4$ in $G_2(H')$. For each $x \in V'$, let $p(x) \in \{1,2,3\}$ denote the unique index with $x \in V'_{p(x)}$. Because $G_2(H')$ is $3$-partite, $p(x_0) \neq p(x_1)$, $p(x_1) \neq p(x_2)$, $p(x_2) \neq p(x_3)$, and $p(x_3) \neq p(x_0)$.

By the pigeonhole principle, some part appears at least twice among $(p(x_0), p(x_1), p(x_2), p(x_3))$; since adjacent entries differ, repeated parts can occur only at opposite pairs $\{0, 2\}$ or $\{1, 3\}$. Moreover, we cannot have both $p(x_0) = p(x_2)$ and $p(x_1) = p(x_3)$, because then $x_0 - x_1 - x_2 - x_3 - x_0$ would be a $4$-cycle in the bipartite shadow $G'_{p(x_0) p(x_1)}$, contradicting hypothesis (2). Consequently, exactly one opposite pair lies in a repeated part $a \in \{1,2,3\}$ ($3$ choices for $a$, $2$ choices for $\{0,2\}$ vs. $\{1,3\}$), and the other two vertices occupy the two remaining distinct parts $\{b, c\} = \{1,2,3\} \setminus \{a\}$ ($2$ choices for ordering $(b, c)$), yielding exactly $3 \times 2 \times 2 = 12$ valid part-signatures in $\{1,2,3\}^4$.

Fix one such part-signature, say $(p(x_0), p(x_1), p(x_2), p(x_3)) = (a, b, a, c)$ with $\{a, b, c\} = \{1,2,3\}$. Writing $u_1 = x_0$, $v = x_1$, $u_2 = x_2$, $w = x_3$, the contribution of this signature to (2) is
$$S_{(a,b,a,c)} = \sum_{v \in V'_b} \frac{1}{d_v} \sum_{\substack{u_1, u_2 \in N_{G'_{ab}}(v) \\ u_1 \neq u_2}} \sum_{w \in N_{G'_{ac}}(u_1) \cap N_{G'_{ac}}(u_2)} \frac{1}{d_{u_1} d_{u_2} d_w}.$$
For every ordered pair $(u_1, u_2)$ of distinct vertices in $V'_a$, we have $|N_{G'_{ac}}(u_1) \cap N_{G'_{ac}}(u_2)| \le 1$, since two distinct common neighbors $w_1, w_2 \in V'_c$ would form a $C_4$ in $G'_{ac}$. For any such $w$, hypothesis (1) gives $(d_{u_1} d_{u_2} d_w)^{-1} \le d^{-3}$. Since $|N_{G'_{ab}}(v)| = d_v$, there are $d_v(d_v - 1)$ ordered pairs $(u_1, u_2)$ with $u_1 \neq u_2$. Furthermore, every hyperedge of $E'$ contains exactly one vertex of $V'_b$, so $\sum_{v \in V'_b} d_v = |E'|$, and $E' \neq \emptyset$ implies $|V'_b| \ge 1$. Therefore
$$S_{(a,b,a,c)} \le \sum_{v \in V'_b} \frac{d_v(d_v - 1)}{d_v \, d^3} = \sum_{v \in V'_b} \frac{d_v - 1}{d^3} = \frac{|E'| - |V'_b|}{d^3} < \frac{|E'|}{d^3}.$$
By relabeling indices, each of the $12$ valid part-signatures contributes strictly less than $|E'|/d^3$, so Set 2 contributes strictly less than $12 |E'| / d^3$.

Combining Set 1, Set 2, and (1) gives
$$\dim \ker_{\mathbb{R}}(A) + 16 \le \operatorname{Tr}(M^4) < \frac{8 |V'|}{d^2} + \frac{12 |E'|}{d^3}. \quad \square$$

---

### Lemma 5 (Extremal Bound for 3-Partite $\mathrm{BCK} \mid \mathrm{BCK}^+$ Hypergraphs)

*Let $H = (V, E)$ be a $3$-partite $3$-uniform hypergraph with tripartition $V = V_1 \sqcup V_2 \sqcup V_3$ and $N := |V| \ge 3$, equipped with witness maps $\{f_e : V \to \{0,1,2\}\}_{e \in E}$ such that $f_e(e) = (0,1,2)$ and $f_e(e') \in \mathrm{BCK}$ for all $e' \in E \setminus \{e\}$. Then*
$$|E| < 8 N^{6/5}.$$

*Proof.* Set $m := |E|$. If $m = 0$, the bound holds trivially since $N \ge 3$. Assume $m \ge 1$, and define $d := \frac{m}{2N} > 0$.

**Step 1 (Peeling).** Repeatedly delete any vertex whose degree in the current hypergraph is strictly less than $d$, along with all hyperedges incident to it, until every remaining vertex has degree at least $d$. Let $H' = (V', E')$ be the resulting induced subhypergraph. Because each vertex deletion removes strictly fewer than $d$ edges and at most $N$ vertices are deleted, the total number of deleted edges is strictly less than $N d = m/2$ (if $0$ vertices are deleted, $0 < m/2$ still holds since $m \ge 1$). Thus
$$|E'| > \frac{m}{2} > 0, \qquad |V'| \le N, \qquad \deg_{H'}(v) \ge d > 0 \quad \forall v \in V'.$$
In particular $E' \neq \emptyset$. Moreover, $H'$ inherits $3$-partiteness ($V'_j = V_j \cap V'$), linearity (Lemma 2), $C_4$-freeness of all three shadows $G'_{12}, G'_{13}, G'_{23}$ (Lemma 3), and restricted witness maps $f_e|_{V'}$ ($e \in E'$).

**Step 2 (Rank bound via Lemma 4).** Let $A \in \{0,1\}^{E' \times V'}$ be the vertex–edge incidence matrix of $H'$. By Lemma 4, using $|V'| \le N$ and $|E'| \le m = 2 N d$,
$$\dim \ker_{\mathbb{R}}(A) + 16 < \frac{8 |V'|}{d^2} + \frac{12 |E'|}{d^3} \le \frac{8 N}{d^2} + \frac{12 (2 N d)}{d^3} = \frac{32 N}{d^2} = \frac{128 N^3}{m^2}. \tag{3}$$
For each $i \in \{0,1\}$, define the indicator matrix $X_i \in \{0,1\}^{V' \times E'}$ by $(X_i)_{v, e} := \mathbf{1}[f_e(v) = i]$, let $x_{(v, i)} \in \mathbb{R}^{E'}$ denote row $v$ of $X_i$, and let $W_i := \operatorname{span}\{x_{(v, i)} : v \in V'\} \subseteq \mathbb{R}^{E'}$ be the row space of $X_i$, so $\dim W_i = \operatorname{rank}_{\mathbb{R}}(X_i)$.

For every hyperedge $e_0 = (u, v, w) \in E'$ and every $e \in E'$, we have $f_e(e_0) \in \mathrm{BCK}^+ = S_3$, so precisely one of $f_e(u), f_e(v), f_e(w)$ equals $i$. Thus
$$(A X_i)_{e_0, e} = \mathbf{1}[f_e(u) = i] + \mathbf{1}[f_e(v) = i] + \mathbf{1}[f_e(w) = i] = 1 = \left(A \cdot \tfrac{1}{3}\mathbf{1}_{V'} \mathbf{1}_{E'}^T\right)_{e_0, e},$$
where $\mathbf{1}_{V'}$ and $\mathbf{1}_{E'}$ denote all-ones column vectors. Hence $A(X_i - \frac{1}{3}\mathbf{1}_{V'}\mathbf{1}_{E'}^T) = 0$, meaning every column of $Y_i := X_i - \frac{1}{3}\mathbf{1}_{V'}\mathbf{1}_{E'}^T$ lies in $\ker_{\mathbb{R}}(A)$. Consequently $\operatorname{rank}_{\mathbb{R}}(Y_i) \le \dim \ker_{\mathbb{R}}(A)$. Since $\operatorname{rank}_{\mathbb{R}}(\frac{1}{3}\mathbf{1}_{V'}\mathbf{1}_{E'}^T) = 1$, subadditivity of rank and (3) give, for each $i \in \{0, 1\}$,
$$\dim W_i = \operatorname{rank}_{\mathbb{R}}(X_i) \le \operatorname{rank}_{\mathbb{R}}(Y_i) + 1 \le \dim \ker_{\mathbb{R}}(A) + 1 < \frac{128 N^3}{m^2} - 15 < \frac{128 N^3}{m^2}. \tag{4}$$

**Step 3 (Hadamard product bound).** Define the bilinear Hadamard product map $\phi : W_0 \times W_1 \to \mathbb{R}^{E'}$ by $\phi(w_0, w_1)_e := (w_0)_e (w_1)_e$. If $\{b_1, \dots, b_r\}$ is a basis of $W_0$ and $\{c_1, \dots, c_s\}$ is a basis of $W_1$, then by bilinearity every element of $\phi(W_0 \times W_1)$ is a linear combination of the $rs$ vectors $\{\phi(b_p, c_q) : 1 \le p \le r,\ 1 \le q \le s\}$, so
$$\dim \operatorname{span}(\phi(W_0 \times W_1)) \le \dim W_0 \cdot \dim W_1.$$
For each edge $e = (e_1, e_2, e_3) \in E'$, consider $y_e := \phi(x_{(e_1, 0)}, x_{(e_2, 1)}) \in \phi(W_0 \times W_1)$. For any $e' \in E'$,
$$(y_e)_{e'} = \mathbf{1}[f_{e'}(e_1) = 0 \text{ and } f_{e'}(e_2) = 1].$$
- When $e' = e$, $f_e(e) = (0, 1, 2)$, so $(y_e)_e = 1$.
- When $e' \neq e$, $f_{e'}(e) \in \mathrm{BCK} = \{(0,2,1), (1,0,2), (1,2,0), (2,0,1), (2,1,0)\}$. None of these five triples begins with $(0, 1)$, so $(y_e)_{e'} = 0$.

Thus $y_e$ is the $e$-th standard basis vector of $\mathbb{R}^{E'}$. Therefore $\operatorname{span}(\phi(W_0 \times W_1)) = \mathbb{R}^{E'}$, and combining this with $|E'| > m/2$ and (4) yields
$$\frac{m}{2} < |E'| \le \dim W_0 \cdot \dim W_1 < \left(\frac{128 N^3}{m^2}\right)^2 = \frac{16384 N^6}{m^4}.$$
Multiplying both sides by $2 m^4 > 0$ gives
$$m^5 < 32768 \, N^6 = 8^5 N^6 \implies m < 8 N^{6/5}. \quad \square$$

---

### Completion of the Proof of Theorem 1

Let $n \ge 1$ be any integer. Given any non-redundant instance $(V, E)$ of $\mathrm{CSP}(\mathrm{BCK} \mid \mathrm{BCK}^+)$ on $n$ variables, its $3$-lift (Lemma 2) is a $3$-partite $3$-uniform hypergraph on $N = 3n \ge 3$ vertices with $|E|$ edges satisfying the hypotheses of Lemma 5. Hence
$$\mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n) < 8 (3n)^{6/5} = 8 \cdot 3^{6/5} \, n^{6/5}.$$
Since $(8 \cdot 3^{6/5})^5 = 8^5 \cdot 3^6 = 32768 \cdot 729 = 23{,}887{,}872 < 24{,}300{,}000 = 30^5$, we have $8 \cdot 3^{6/5} < 30$, and thus $\mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n) < 30 \, n^{6/5}$.

By Lemma 1,
$$\mathrm{NRD}(\mathrm{BCK}, n) \le \mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n) + 2n + 1 < 30 \, n^{6/5} + 2n + 1.$$
Finally, for every integer $n \ge 1$, $2n + 1 \le 3n \le 3 n^{6/5}$, whence $\mathrm{NRD}(\mathrm{BCK}, n) < 33 \, n^{6/5}$. $\square$

---

## 4. Sharpness Barrier for the Spectral Kernel Bound

To explain why improving Theorem 1 beyond $O(n^{6/5})$ (in particular, deciding $\mathrm{NRD}(\mathrm{BCK}, n) \stackrel{?}{=} O(n)$) cannot come from sharpening Lemma 4 alone, we show that $\dim \ker_{\mathbb{R}}(A) = \Omega(N/d^2)$ is achieved even by connected, $d$-regular, linear, $3$-partite, $(6,3)$-free hypergraphs whose three bipartite shadows are all $C_4$-free.

**Proposition 2 (Sharpness of Lemma 4).** *For every prime power $q \ge 2$, let $U := \mathbb{F}_q^2$, set $V_1 = V_2 = V_3 := U \times U$ (disjoint copies, so $N := |V_1 \sqcup V_2 \sqcup V_3| = 3 q^4$), and define the $3$-partite $3$-uniform hypergraph $H_q$ with edge set*
$$E(H_q) := \{((b, c), (c, a), (a, b)) \in V_1 \times V_2 \times V_3 : P(a, b, c) = 0\},$$
*where for $a = (a_1, a_2)$, $b = (b_1, b_2)$, $c = (c_1, c_2) \in \mathbb{F}_q^2$,*
$$P(a, b, c) := (a_1 - b_1)(b_1 - c_1) + a_2 + b_2 + c_2 = a_1 b_1 - a_1 c_1 - b_1^2 + b_1 c_1 + a_2 + b_2 + c_2 \in \mathbb{F}_q.$$
*Then $H_q$ is $q$-regular ($|E(H_q)| = q^5$), linear, $(6,3)$-free (every triangle in $G_2(H_q)$ is a hyperedge), has connected $2$-section $G_2(H_q)$, has $C_4$-free bipartite shadows $G_{12}, G_{13}, G_{23}$, and its incidence matrix $A = A(H_q)$ satisfies*
$$\dim \ker_{\mathbb{R}}(A) \ge 3 q^2 - 1 = \frac{N}{q^2} - 1.$$

*Proof.*
1. **$q$-regularity and linearity:** Given $(b, c) \in V_1$, each of the $q$ choices of $a_1 \in \mathbb{F}_q$ uniquely determines $a_2 = -(a_1 - b_1)(b_1 - c_1) - b_2 - c_2$, so $\deg(b, c) = q$. By the identical linearity in $b_2$ and $c_2$, every vertex in $V_2$ and $V_3$ also has degree $q$, giving $|E(H_q)| = q^4 \cdot q = q^5$. Any two vertices in distinct parts determine $a, b, c \in U$ completely, hence determine the third vertex uniquely; thus $H_q$ is linear.
2. **$C_4$-freeness of $G_{12}, G_{13}, G_{23}$:** In $G_{12}$, adjacency $(b, c) \sim (c', a)$ requires $c = c'$. Thus any $4$-cycle in $G_{12}$ has the form $(b, c) - (c, a) - (b', c) - (c, a') - (b, c)$ with $a \neq a'$ and $b \neq b'$. Evaluating the alternating sum of $P = 0$ over the four edges cancels all terms not depending jointly on $(a, b)$:
   $$0 = P(a, b, c) - P(a, b', c) - P(a', b, c) + P(a', b', c) = (a_1 - a'_1)(b_1 - b'_1).$$
   Since $\mathbb{F}_q$ is a field, either $a_1 = a'_1$ (then $P(a,b,c) - P(a',b,c) = a_2 - a'_2 = 0 \implies a = a'$, contradiction) or $b_1 = b'_1$ (then $P(a,b,c) - P(a,b',c) = b_2 - b'_2 = 0 \implies b = b'$, contradiction). Hence $G_{12}$ is $C_4$-free. In $G_{23}$ ($a$ fixed), the sole $(b,c)$ cross term is $+b_1 c_1$, giving $(b_1 - b'_1)(c_1 - c'_1) = 0$; in $G_{13}$ ($b$ fixed), the sole $(a,c)$ cross term is $-a_1 c_1$, giving $-(a_1 - a'_1)(c_1 - c'_1) = 0$. Thus $G_{23}$ and $G_{13}$ are also $C_4$-free.
3. **$(6,3)$-freeness:** If $(b, c) \in V_1$, $(c', a) \in V_2$, $(a', b') \in V_3$ form a triangle in $G_2(H_q)$, then pairwise adjacencies force $c = c'$, $a = a'$, $b = b'$; the adjacency $(b, c) \sim_{12} (c, a)$ already witnesses $P(a, b, c) = 0$, so $((b, c), (c, a), (a, b)) \in E(H_q)$.
4. **Connectivity of $G_2(H_q)$:** Fix $a \in U$ and any $b, b' \in U$ with $b_1 \neq b'_1$. The equation $P(a, b, c) - P(a, b', c) = (b_1 - b'_1) c_1 + a_1(b_1 - b'_1) - (b_1^2 - (b'_1)^2) + (b_2 - b'_2) = 0$ has a unique solution $c_1 \in \mathbb{F}_q$, and setting $c_2 := -(a_1 - b_1)(b_1 - c_1) - a_2 - b_2$ yields $P(a,b,c) = P(a,b',c) = 0$, so $(a, b) - (c, a) - (a, b')$ is a path in $G_2(H_q)$. If $b_1 = b'_1$, since $q \ge 2$ pick $b''_1 \in \mathbb{F}_q \setminus \{b_1\}$ and $b'' = (b''_1, 0)$ to connect $(a, b)$ to $(a, b'')$ to $(a, b')$. Symmetrically, for any fixed $b \in U$ and $a, a' \in U$ with $a_1 \neq a'_1$, $P(a, b, c) - P(a', b, c) = (a_1 - a'_1)(b_1 - c_1) + (a_2 - a'_2) = 0$ solves uniquely for $c_1$ (and then $c_2$), connecting $(a, b) - (b, c) - (a', b)$; and if $a_1 = a'_1$, step via $a''_1 \neq a_1$. Thus any $(a, b), (a', b') \in V_3$ are connected via $(a, b) \leadsto (a, b') \leadsto (a', b')$, and every vertex in $V_1 \cup V_2$ has degree $q \ge 2$ and hence touches $V_3$.
5. **Kernel lower bound:** Define the linear map $\Phi : \mathbb{R}^U \times \mathbb{R}^U \times \mathbb{R}^U \to \mathbb{R}^{V_1 \sqcup V_2 \sqcup V_3}$ by
   $$(\Phi(\alpha, \beta, \gamma))_{(b, c)} := \beta(b) - \gamma(c), \quad (\Phi(\alpha, \beta, \gamma))_{(c, a)} := \gamma(c) - \alpha(a), \quad (\Phi(\alpha, \beta, \gamma))_{(a, b)} := \alpha(a) - \beta(b).$$
   For every edge $e = ((b, c), (c, a), (a, b)) \in E(H_q)$, $(A \Phi(\alpha, \beta, \gamma))_e = (\beta(b)-\gamma(c))+(\gamma(c)-\alpha(a))+(\alpha(a)-\beta(b)) = 0$, so $\operatorname{im}(\Phi) \subseteq \ker_{\mathbb{R}}(A)$. Moreover, $\Phi(\alpha, \beta, \gamma) = 0$ iff $\alpha(a) = \beta(b) = \gamma(c)$ for all $a, b, c \in U$, i.e., $\dim \ker(\Phi) = 1$. By rank-nullity, $\dim \ker_{\mathbb{R}}(A) \ge \dim \operatorname{im}(\Phi) = 3 |U| - 1 = 3 q^2 - 1 = N/q^2 - 1$. $\square$

---

## 5. Exact Mechanical Verification (`verify.py`)

The accompanying zero-float exact-arithmetic script `verify.py` (using only Python's standard library: `int` and `fractions.Fraction`) certifies all finite algebraic identities, constants, and lemmas of this proof across 5 suites:
1. **Suite 1 (Finite Predicate Tables — Lemmas 1, 2, 3, 5):** Exhaustively verifies over $\{0,1,2\}^3$ the linear characterization of $\mathrm{BCK}^+$ (Lemma 1), the 2-coordinate projection obstruction for linearity (Lemma 2), the unique-extension forcing for $G_{12}, G_{13}, G_{23}$ $C_4$-freeness (Lemma 3), and the Hadamard indicator identity $\mathbf{1}[a=0]\mathbf{1}[b=1] = \mathbf{1}[(a,b,c)=(0,1,2)]$ on $\mathrm{BCK}^+$ (Lemma 5).
2. **Suite 2 (Exact Constant & Combinatorial Identities):** Verifies $32768 = 8^5$, $8^5 \cdot 3^6 = 23{,}887{,}872 < 24{,}300{,}000 = 30^5$, $30 n^{6/5} + 2n + 1 \le 33 n^{6/5}$ for $n = 1..200$, and exhaustively enumerates the exact $12$ valid 3-part $C_4$ part-signatures in $\{1,2,3\}^4$ (Lemma 4).
3. **Suite 3 (End-to-End Lemma Verification on Non-Redundant 3-Partite Instances):** Verifies exact witnesses, linearity, $C_4$-free shadows, peeling, exact rational identity $A^T A = D + B$, exact eigenvectors of $L := D^{-1}B$ (similar to $M$) at eigenvalues $+2$ and $-1$, exact rational $\operatorname{Tr}(L^4) = \operatorname{Tr}(M^4)$ split into Set 1 + Set 2 walks, $\dim \ker_{\mathbb{Q}}(A) + 16 \le \operatorname{Tr}(L^4) < \frac{8|V'|}{d^2} + \frac{12|E'|}{d^3} \le \frac{32N}{d^2}$, exact ranks $\dim W_0, \dim W_1$, Hadamard basis identity, and $|E|^5 < 8^5 N^6$ on six explicit instances (including non-regular instances with degrees $1..4$): `(3,3,3)` ($N=9, m=6$), `(5,5,5)` ($N=15, m=11$), `(6,6,6)` ($N=18, m=12$), `(7,7,7)` ($N=21, m=16$), `CapSet_F3^2_MAXSUB` ($N=27, m=21$), and `RS_Z5` ($N=15, m=10$).
4. **Suite 4 (Non-3-Partite & Boundary Cases):** Verifies boundary cases $n = 1, 2$ ($\mathrm{NRD}(\mathrm{BCK}, n) = 1$, $\mathrm{NRD}(\mathrm{BCK}\mid\mathrm{BCK}^+, n) = 0$), the explicit non-3-partite $\mathrm{BCK}\mid\mathrm{BCK}^+$ instances at $n = 3$ ($m=6$), $n = 6$ ($m=10$), and $n = 8$ ($m=11$) through the Lemma 2 $3$-lift and Lemmas 3–5, and a mixed full-$\mathrm{BCK}$ instance ($n = 6$, $E = E_1 \sqcup E_2$) checking the Lemma 1 partition and $RW$ diagonal non-vanishing.
5. **Suite 5 (Sharpness Family $H_q$ — Proposition 2):** Verifies $q$-regularity, linearity, $C_4$-freeness of $G_{12}, G_{13}, G_{23}$, $(6,3)$-freeness, connectivity of $G_2(H_q)$, exact coboundary condition $A C = 0$ and $\operatorname{rank}_{\mathbb{Q}}(C) = 3q^2 - 1$ (for $q = 2, 3$, plus combinatorial checks for $q = 5$), and exact $\operatorname{Tr}((D^{-1}B)^4) < \frac{8N}{q^2} + \frac{12|E|}{q^3}$ for $q = 2, 3$.
