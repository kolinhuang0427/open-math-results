# Continuum Many $\tau_{\mathrm{graphs}}$-Properties of Finite S-Rank and Finite C-Rank

We refute Open Problem 1 (`y-example.tex` `L236`) and Open Problem 1(2) (`y-oproblems.tex` `L27–28`) for both finite S-rank and finite C-rank, and resolve Open Problem 2(1) (`y-oproblems.tex` `L36`) for $\tau = \tau_{\mathrm{graphs}}$ (exact cardinality $2^{\aleph_0}$ for finite S-rank, finite C-rank, and their intersection) in Labai–Makowsky (`arXiv:1512.02507v1`, *LNCS* **9300**:237–252, 2015).

Let $\tau_{\mathrm{graphs}} = \langle E \rangle$ be the vocabulary of finite simple undirected graphs (one symmetric, irreflexive binary relation $E$).

---

## Theorem

There exists an infinite family $\mathcal{C} = \{G_{2m} : m \ge m_0\}$ of finite simple undirected graphs with $|V(G_{2m})| = 2m$ such that for **every** subset $A \subseteq \{m \in \mathbb{N} : m \ge m_0\}$, the isomorphism-closed $\tau_{\mathrm{graphs}}$-property
$$\Phi_A := \{G \in \mathrm{Str}(\tau_{\mathrm{graphs}}) : \exists m \in A,\; G \cong G_{2m}\}$$
has **both finite S-rank and finite C-rank** (with finite Boolean rank, $\mathbb{Z}_2$-rank, $\mathbb{R}$-rank, and finite $\Box$-index for every sum-like and every connection-like operation $\Box : \mathrm{Str}(\sigma) \times \mathrm{Str}(\sigma) \to \mathrm{Str}(\tau_{\mathrm{graphs}})$).

### Immediate Corollaries

1. **Cardinality (Open Problem 2(1) for $\tau = \tau_{\mathrm{graphs}}$):** Since $|V(G_{2m})| = 2m$ are pairwise distinct, $A \neq B \implies \Phi_A \neq \Phi_B$, giving at least $2^{\aleph_0}$ distinct $\tau_{\mathrm{graphs}}$-properties with both finite S-rank and finite C-rank. Conversely, there are only $\aleph_0$ finite $\tau_{\mathrm{graphs}}$-structures up to isomorphism, so at most $2^{\aleph_0}$ $\tau_{\mathrm{graphs}}$-properties exist in total. Hence there are **exactly $2^{\aleph_0}$** $\tau_{\mathrm{graphs}}$-properties of finite S-rank, **exactly $2^{\aleph_0}$** of finite C-rank, and **exactly $2^{\aleph_0}$** of both.
2. **Non-definability in $\mathrm{CMSOL}$ (Open Problem 1 & Open Problem 1(2)):** Since $\tau_{\mathrm{graphs}}$ is finite, $\mathrm{CMSOL}(\tau_{\mathrm{graphs}})$ contains only countably many ($\aleph_0$) sentences (each being a finite string over a countable alphabet). Therefore $2^{\aleph_0}$ properties $\Phi_A$ of finite S-rank and finite C-rank are **not** definable in $\mathrm{CMSOL}(\tau_{\mathrm{graphs}})$. (Moreover, taking $A$ to be an undecidable subset of $\mathbb{N}_{\ge m_0}$, $\Phi_A$ is not even computable.)

---

## Lemma 1 (Existence of $K_{2,2}$-Free Bounded-Degree Expanders)

Let $d = 48$ and set
$$m_0 := 4 \sum_{s=2}^{7} 2^s d^{s+1} s^{2s+2}.$$
For every integer $m \ge m_0$, there exists a finite simple (bipartite, undirected) graph $G_{2m}$ on $2m$ vertices satisfying:
1. $G_{2m}$ is $K_{2,2}$-free (contains no $4$-cycle $C_4$ as a subgraph),
2. $47 \le \deg_{G_{2m}}(v) \le 48$ for every $v \in V(G_{2m})$,
3. for every subset $S \subseteq V(G_{2m})$ with $|S| \le m$, $e_{G_{2m}}(S, V(G_{2m}) \setminus S) \ge |S|$.

### Proof

Fix $m \ge m_0$. Let $L$ and $R$ be disjoint sets of size $m$, and let $V = L \sqcup R$ ($|V| = 2m$). Sample $d = 48$ independent uniformly random bijections $\pi_1, \dots, \pi_d : L \to R$, and let $H$ be the bipartite multigraph on $V$ whose multiset of edges is $\{\{u, \pi_r(u)\} : u \in L,\, 1 \le r \le d\}$ (each vertex has degree exactly $d = 48$ counting multiplicity).

**Hypergeometric tail bound.** For any $A \subseteq L$ with $|A| = a$, any $B \subseteq R$ with $|B| = b$, and any integer $T \ge 0$:
$$\Pr\!\left[\sum_{r=1}^d |\pi_r(A) \cap B| \ge T\right] \le \binom{da}{T} \left(\frac{b}{m}\right)^T. \tag{1}$$
*Proof of (1):* For a single bijection $\pi_r$ and any integer $t_r \ge 0$, if $|\pi_r(A) \cap B| \ge t_r$ then some $t_r$-element subset $A_r \subseteq A$ satisfies $\pi_r(A_r) \subseteq B$. For a fixed $A_r$ with $|A_r| = t_r$,
$$\Pr[\pi_r(A_r) \subseteq B] = \prod_{j=0}^{t_r - 1} \frac{b - j}{m - j} \le \left(\frac{b}{m}\right)^{t_r}$$
(if $t_r > b$ the probability is $0$; if $0 \le j < t_r \le b \le m$ then $m(b-j) \le b(m-j)$ since $jb \le jm$). By a union bound over $A_r \subseteq A$, $\Pr[|\pi_r(A) \cap B| \ge t_r] \le \binom{a}{t_r}(b/m)^{t_r}$. Now whenever $\sum_{r=1}^d |\pi_r(A) \cap B| \ge T$, there exist nonnegative integers $t_1, \dots, t_d$ with $\sum_{r=1}^d t_r = T$ and $|\pi_r(A) \cap B| \ge t_r$ for every $r$. By independence of $\pi_1, \dots, \pi_d$, a union bound over $(t_1, \dots, t_d)$, and Vandermonde's identity:
$$\Pr\!\left[\sum_{r=1}^d |\pi_r(A) \cap B| \ge T\right] \le \sum_{t_1+\dots+t_d = T} \prod_{r=1}^d \binom{a}{t_r}\left(\frac{b}{m}\right)^{t_r} = \binom{da}{T}\left(\frac{b}{m}\right)^T.$$
*(If $T > da$ or $T = 0$, (1) also holds trivially.)* This proves (1).

**Bad event $\mathcal{E}_1$ (expansion failure in $H$).** Call $H$ *bad for expansion* if there exists $S = A \sqcup B$ ($A \subseteq L, B \subseteq R$, $a = |A|, b = |B|$, $s = a + b$) with $1 \le s \le m$ and $e_H(S, V \setminus S) < 2s$.

Note that
$$e_H(S, V \setminus S) = \sum_{r=1}^d \bigl(|A \setminus \pi_r^{-1}(B)| + |B \setminus \pi_r(A)|\bigr) = d(a + b) - 2\sum_{r=1}^d |\pi_r(A) \cap B|.$$
If $b \ge 2a$, then $\sum_{r=1}^d |\pi_r(A) \cap B| \le da$, so $e_H(S, V \setminus S) \ge d(b - a) \ge \frac{d}{3}(a + b) = 16s \ge 2s$ deterministically. Symmetrically, if $a \ge 2b$, then $e_H(S, V \setminus S) \ge 2s$ deterministically.

Hence if $e_H(S, V \setminus S) < 2s$, then (swapping the roles of $L$ and $R$ at a factor-of-$2$ cost) we may assume $1 \le a \le b < 2a$, which gives
$$\frac{s}{3} < a \le \frac{s}{2}, \qquad \frac{s}{2} \le b < \frac{2s}{3},$$
and $2\sum_{r=1}^d |\pi_r(A) \cap B| > (d - 2)s = 46s$, so $\sum_{r=1}^d |\pi_r(A) \cap B| \ge T := 23s$. Let $k := da - T = 48a - 23s$. If $k < 0$, then $da < T$, so the event has probability $0$. If $k \ge 0$, then since $a \le s/2$, we have $da \le 24s$ and $k = 48a - 23s \le 24s - 23s = s$.

Using the elementary bound $\binom{n}{j} \le (en/j)^j$ for $1 \le j \le n$ (since $e^j > j^j/j!$):
- Since $a > s/3$ and $b > s/3$,
  $$\binom{m}{a}\binom{m}{b} \le \left(\frac{em}{a}\right)^a\left(\frac{em}{b}\right)^b \le \left(\frac{3em}{s}\right)^{a+b} = \left(\frac{3em}{s}\right)^s.$$
- For $\binom{da}{T} = \binom{da}{k} \le \binom{24s}{k}$: if $k = 0$ then $\binom{24s}{0} = 1 \le (24e)^s$; if $1 \le k \le s$, then $\binom{24s}{k} \le (24es/k)^k \le (24e)^s$, because the function $x \mapsto x\ln(24es/x)$ has derivative $\ln(24s/x) > 0$ on $(0, s]$ and hence attains its maximum on $(0, s]$ at $x = s$.
- Since $b < 2s/3$, $(b/m)^{23s} \le \left(\frac{2s}{3m}\right)^{23s}$.

Applying (1) and summing over $s \in \{1, \dots, m\}$ and the at most $s$ choices of $a$ with $1 \le a \le s/2$ (times $2$ for the symmetry between $L$ and $R$):
$$\Pr[\mathcal{E}_1] \le 2 \sum_{s=1}^m s \cdot \left(\frac{3em}{s}\right)^s (24e)^s \left(\frac{2s}{3m}\right)^{23s} = 2 \sum_{s=1}^m s \cdot \left[72 e^2 \left(\frac{2}{3}\right)^{23} \left(\frac{s}{m}\right)^{22}\right]^s.$$
Since $e < 3$ and $s/m \le 1$,
$$72 e^2 \left(\frac{2}{3}\right)^{23} < 648 \cdot \frac{2^{23}}{3^{23}} = \frac{5{,}435{,}817{,}984}{94{,}143{,}178{,}827} < \frac{1}{15}$$
(indeed $15 \times 648 \times 2^{23} = 81{,}537{,}269{,}760 < 94{,}143{,}178{,}827 = 3^{23}$). Using $\sum_{s=1}^\infty s x^s = x/(1-x)^2$ for $x = 1/15$:
$$\Pr[\mathcal{E}_1] < 2 \cdot \frac{1/15}{(14/15)^2} = \frac{15}{98} < \frac{1}{4}.$$

**Bad event $\mathcal{E}_2$ (two short cycles share a vertex).** Here a *short cycle* in the bipartite multigraph $H$ is either a $2$-cycle (two parallel edges between the same $u \in L, v \in R$) or a $4$-cycle (four edges forming a simple cycle on two vertices of $L$ and two of $R$). Note that $H$ has no self-loops or $3$-cycles (being bipartite).

If two distinct short cycles $C_1, C_2$ in $H$ share at least one vertex, let $S = V(C_1) \cup V(C_2)$. Then $2 \le |S| \le 7$ (since $|V(C_i)| \in \{2, 4\}$ and $|V(C_1) \cap V(C_2)| \ge 1$). Moreover, $C_1 \cap C_2$ is a nonempty proper subgraph of $C_1$ (if $E(C_1) = E(C_2)$ then $C_1 = C_2$ as edge-multisets), so every connected component of $C_1 \cap C_2$ is a tree (if $C_1 \cap C_2$ contained a cycle it would contain all of $C_1$ since $C_1$ is a cycle), whence $|E(C_1 \cap C_2)| \le |V(C_1 \cap C_2)| - 1$. Therefore:
$$e_H(S) \ge |E(C_1) \cup E(C_2)| = |E(C_1)| + |E(C_2)| - |E(C_1 \cap C_2)| \ge |V(C_1)| + |V(C_2)| - |V(C_1 \cap C_2)| + 1 = |S| + 1.$$
(Counting edge multiplicity; if three parallel edges connect the same pair $\{u,v\}$, take $C_1 = \{e_1, e_2\}$ and $C_2 = \{e_1, e_3\}$, giving $S = \{u, v\}$, $|S| = 2$, $e_H(S) \ge 3 = |S| + 1$.)

For any fixed $S = A \sqcup B$ with $s = |S| = a + b \in \{2, \dots, 7\}$, the event $e_H(S) \ge s + 1$ is $\sum_{r=1}^d |\pi_r(A) \cap B| \ge s + 1$. By (1) with $T = s + 1$ (and $\binom{da}{s+1} \le (da)^{s+1} \le (ds)^{s+1}$, $b \le s$):
$$\Pr[e_H(S) \ge s + 1] \le (ds)^{s+1} \left(\frac{s}{m}\right)^{s+1}.$$
Summing over all $\binom{2m}{s} \le (2m)^s$ subsets $S \subseteq V$ of size $s \in \{2, \dots, 7\}$:
$$\Pr[\mathcal{E}_2] \le \sum_{s=2}^7 (2m)^s (ds)^{s+1} \left(\frac{s}{m}\right)^{s+1} = \frac{1}{m} \sum_{s=2}^7 2^s d^{s+1} s^{2s+2} = \frac{m_0}{4m} \le \frac{1}{4}$$
since $m \ge m_0$.

**Conclusion of Lemma 1.** Since $\Pr[\mathcal{E}_1 \cup \mathcal{E}_2] < \frac{1}{4} + \frac{1}{4} = \frac{1}{2} < 1$, there exists a multigraph $H$ avoiding both $\mathcal{E}_1$ and $\mathcal{E}_2$. In $H$, all short cycles ($2$-cycles and $4$-cycles) are pairwise vertex-disjoint. Form $G_{2m}$ from $H$ by deleting exactly one edge from each $2$-cycle and each $4$-cycle.
1. $G_{2m}$ is simple (no parallel edges remain; if three existed, two $2$-cycles would share $\{u,v\}$, forbidden by $\neg\mathcal{E}_2$) and contains no $4$-cycle (every $4$-cycle in $H$ lost an edge, and deleting edges creates no new cycles), hence is $K_{2,2}$-free.
2. Each vertex of $H$ belongs to at most one short cycle, so loses at most $1$ incident edge; thus $47 = d - 1 \le \deg_{G_{2m}}(v) \le d = 48$ for all $v \in V(G_{2m})$.
3. For every $S \subseteq V(G_{2m})$ with $|S| \le m$, each vertex of $S$ is incident to at most $1$ deleted edge, so at most $|S|$ deleted edges cross $(S, V \setminus S)$; hence $e_{G_{2m}}(S, V \setminus S) \ge e_H(S, V \setminus S) - |S| \ge 2|S| - |S| = |S|$. $\square$

---

## Lemma 2 (Finite Rank Under Every Sum-Like and Connection-Like Operation)

Let $\sigma$ be any finite relational vocabulary with $k \ge 0$ constant symbols $c_1, \dots, c_k$, and let $\Box : \mathrm{Str}(\sigma) \times \mathrm{Str}(\sigma) \to \mathrm{Str}(\tau_{\mathrm{graphs}})$ be any sum-like or connection-like operation (`y-qrank.tex` `L99–125`), defined by a disjoint union (or connection operation identifying $c_i^{\mathfrak{A}}$ with $c_i^{\mathfrak{B}}$ for $i \in I \subseteq \{1, \dots, k\}$; take $I = \emptyset$ in the sum-like case) followed by a quantifier-free scalar $(\sigma' - \tau_{\mathrm{graphs}})$-transduction $T = (\phi(x); \phi_E(x, y))$.

Let $M$ be the (finite) number of quantifier-free $1$-types in one variable $x$ over $\sigma$ with parameters $c_1, \dots, c_k$:
$$M \le 2^{k + \sum_{R \in \sigma} (1 + k)^{r(R)}}$$
(where $r(R) \ge 1$ is the arity of $R$, counting equality atoms $x = c_i$ and all atoms $R(t_1, \dots, t_{r(R)})$ with each $t_j \in \{x, c_1, \dots, c_k\}$). Define the finite constant
$$B := (M + k) \cdot 48.$$

Then for every subset $A \subseteq \mathbb{N}_{\ge m_0}$, the Hankel matrix $H(\Phi_A, \Box)$ has finite Boolean rank, finite $\mathbb{Z}_2$-rank, finite $\mathbb{R}$-rank, and finite $\Box$-index.

### Proof

Let $\mathfrak{A}, \mathfrak{B} \in \mathrm{Str}(\sigma)$, with universes $U_A, U_B$ and constant tuples $\mathbf{c}_A = (c_1^{\mathfrak{A}}, \dots, c_k^{\mathfrak{A}})$, $\mathbf{c}_B = (c_1^{\mathfrak{B}}, \dots, c_k^{\mathfrak{B}})$. (If $\sigma$ has $0$-ary relation symbols, include their truth values in the diagrams below.)

Let $\Delta$ be the finite set of all quantifier-free atomic diagrams on $k$ constant symbols $c_1, \dots, c_k$ over $\sigma$ (i.e., complete truth assignments to all equalities $c_i = c_j$ and all atomic formulas $R(c_{i_1}, \dots, c_{i_{r(R)}})$ for $R \in \sigma$). Let $\delta(\mathfrak{A}) \in \Delta$ denote the atomic diagram of $\mathbf{c}_A$ in $\mathfrak{A}$. Partition the rows and columns of $H(\Phi_A, \Box)$ by $\delta(\mathfrak{A})$ and $\delta(\mathfrak{B})$, decomposing $H(\Phi_A, \Box)$ into $|\Delta|^2$ blocks $H_{\delta_A, \delta_B}$ (one for each $(\delta_A, \delta_B) \in \Delta^2$).

Fix a single pair $(\delta_A, \delta_B) \in \Delta^2$, and consider any $\mathfrak{A}, \mathfrak{B}$ with $\delta(\mathfrak{A}) = \delta_A$ and $\delta(\mathfrak{B}) = \delta_B$. Let $\mathfrak{U} = \mathfrak{A} \sqcup_I \mathfrak{B}$ be the disjoint union (with $I = \emptyset$ for sum-like) or $k$-sum (identifying $c_i^{\mathfrak{A}} \sim c_i^{\mathfrak{B}}$ for all $i \in I$, generating an equivalence relation $\sim$ whose restriction to the constant symbols $\{c_1, \dots, c_k, c_1', \dots, c_k'\}$ is completely determined by $(\delta_A, \delta_B)$).

Let $C \subseteq U_{\mathfrak{U}}$ be the set of equivalence classes containing at least one element of $U_A$ and at least one element of $U_B$ (so $C = \emptyset$ for sum-like, and $|C| \le |I| \le k$ for connection-like). Every non-constant element is untouched by $\sim$, so the universe of $\mathfrak{U}$ partitions as
$$U_{\mathfrak{U}} = A_0 \sqcup B_0 \sqcup C,$$
where $A_0 = U_A \setminus \pi^{-1}(C)$ and $B_0 = U_B \setminus \pi^{-1}(C)$.

**Key structural property of $\mathfrak{U}$:**
- Every atomic $\sigma'$-formula mentioning **both** a variable $x \in A_0$ and a variable $y \in B_0$ (plus any constants from $\sigma'$) evaluates to **false** in $\mathfrak{U}$ (since $x \neq y$ and no tuple in any relation of $\mathfrak{A}$ or $\mathfrak{B}$ meets both $A_0$ and $B_0$).
- Every atomic $\sigma'$-formula mentioning $x \in A_0$ and constants from $\sigma'$ (with no $y \in B_0$) is either identically false (if it mentions a constant in $B_0$) or equivalent (given the fixed constant identifications of $(\delta_A, \delta_B)$) to a quantifier-free atomic $\sigma$-formula in $x$ and $c_1, \dots, c_k$ evaluated in $\mathfrak{A}$. Symmetrically for $y \in B_0$ and $\mathfrak{B}$.
- Every atomic $\sigma'$-formula mentioning only constants is determined solely by $(\delta_A, \delta_B)$.

Now let $G = (V, E) = T^\star(\mathfrak{U}) = \mathfrak{A} \Box \mathfrak{B}$, where $V = \{u \in U_{\mathfrak{U}} : \mathfrak{U} \models \phi(u)\}$ and $E = \{(u, v) \in V^2 : \mathfrak{U} \models \phi_E(u, v)\}$. Set
$$D_1 := V \cap A_0, \qquad D_2 := V \cap B_0, \qquad D_C := V \cap C.$$
By the structural property above:
- $D_1 = \{x \in A_0 : (\mathfrak{A}, \delta_B) \models \phi(x)\}$ depends **only** on $\mathfrak{A}$ (since $\delta_B$ is fixed),
- $D_2 = \{y \in B_0 : (\mathfrak{B}, \delta_A) \models \phi(y)\}$ depends **only** on $\mathfrak{B}$ (since $\delta_A$ is fixed),
- $|D_C| \le |C| \le k$.

**Claim 1 (No large–large entry is $1$).** If $|D_1| > B$ and $|D_2| > B$, then $G = \mathfrak{A} \Box \mathfrak{B} \notin \mathcal{C}$ (hence $H_{\delta_A, \delta_B}(\mathfrak{A}, \mathfrak{B}) = 0$).

*Proof of Claim 1:* Suppose for contradiction that $G \cong G_{2m} \in \mathcal{C}$ while $|D_1| > B$ and $|D_2| > B$. By symmetry between $D_1$ and $D_2$, assume $|D_1| \le |D_2|$. Then $|D_1| \le (|D_1| + |D_2|)/2 \le |V|/2 = m$. By Lemma 1(3),
$$|D_1| \le e_G(D_1, D_2 \sqcup D_C) = e_G(D_1, D_2) + e_G(D_1, D_C).$$
By Lemma 1(2), $e_G(D_1, D_C) \le \sum_{c \in D_C} \deg_G(c) \le k \cdot 48$.

For $e_G(D_1, D_2)$: by the structural property above (with $\delta_A, \delta_B$ fixed), whether $\{x, y\} \in E(G)$ for $x \in D_1$ and $y \in D_2$ is a Boolean function of the quantifier-free $\sigma$-type $\mathrm{tp}_1^{\mathfrak{A}}(x)$ (with parameters $c_1, \dots, c_k$) and $\mathrm{tp}_1^{\mathfrak{B}}(y)$. Partition $D_1$ into at most $M$ classes $T_1, \dots, T_r$ ($r \le M$) according to $\mathrm{tp}_1^{\mathfrak{A}}(x)$. For each class $T_j$, all vertices in $T_j$ share the **exact same neighborhood** $N_j \subseteq D_2$ inside $D_2$:
- If $|N_j| = 0$: $e_G(T_j, N_j) = 0$.
- If $|N_j| = 1$, say $N_j = \{w\}$: $e_G(T_j, N_j) = |T_j| \le \deg_G(w) \le 48$.
- If $|N_j| \ge 2$: since $G$ is $K_{2,2}$-free (Lemma 1(1)), we cannot have $|T_j| \ge 2$ (two vertices in $T_j$ and two in $N_j$ would form a $K_{2,2}$ subgraph in $G$). Hence $|T_j| \le 1$, so $e_G(T_j, N_j) \le \deg_G(v) \le 48$ (where $T_j = \{v\}$).

Summing over all $r \le M$ classes yields $e_G(D_1, D_2) \le M \cdot 48$. Therefore
$$|D_1| \le M \cdot 48 + k \cdot 48 = B,$$
contradicting $|D_1| > B$. This proves Claim 1.

**Claim 2 (Finitely many distinct rows with $|D_1| \le B$, and symmetrically columns with $|D_2| \le B$).** For each $\mathfrak{A}$ with $\delta(\mathfrak{A}) = \delta_A$ and $|D_1| \le B$, let $s_{\delta_B}(\mathfrak{A})$ be the isomorphism type of the finite $\sigma$-structure $\mathfrak{A}[D_1 \cup \{c_1^{\mathfrak{A}}, \dots, c_k^{\mathfrak{A}}\}]$ (with named constants $c_1, \dots, c_k$ and one extra unary predicate marking membership in $D_1$). Since $|D_1 \cup \{c_1^{\mathfrak{A}}, \dots, c_k^{\mathfrak{A}}\}| \le B + k$ and $\sigma$ is finite, the set of possible isomorphism types $s_{\delta_B}(\mathfrak{A})$ is finite, of some cardinality $R < \infty$ (depending only on $\sigma, \Box$).

If $\mathfrak{A}, \mathfrak{A}'$ both satisfy $\delta(\mathfrak{A}) = \delta(\mathfrak{A}') = \delta_A$, $|D_1|, |D_1'| \le B$, and $s_{\delta_B}(\mathfrak{A}) = s_{\delta_B}(\mathfrak{A}')$, let $\alpha$ be a $\sigma$-isomorphism from $\mathfrak{A}[D_1 \cup \mathbf{c}_A]$ to $\mathfrak{A}'[D_1' \cup \mathbf{c}_{A'}]$ mapping $D_1$ onto $D_1'$ and fixing each $c_i$. For **any** $\mathfrak{B}$ with $\delta(\mathfrak{B}) = \delta_B$, extending $\alpha|_{D_1 \cup D_C}$ by $\mathrm{id}_{D_2}$ (which is well-defined on $D_C$ because $\delta(\mathfrak{A}) = \delta(\mathfrak{A}') = \delta_A$ and $\delta(\mathfrak{B}) = \delta_B$ fix the exact same constant identifications on $C$ and the exact same membership $D_C = V \cap C$) yields a bijection $\widehat{\alpha} : V(\mathfrak{A} \Box \mathfrak{B}) \to V(\mathfrak{A}' \Box \mathfrak{B})$. By the structural property of $\mathfrak{U}$ and quantifier-freeness of $\phi_E$, $\widehat{\alpha}$ preserves $\phi_E$ on every pair $(u, v) \in (D_1 \cup D_C \cup D_2)^2$:
- for $u, v \in D_1 \cup D_C$: preserved since $\alpha$ preserves all $\sigma$-relations on $D_1 \cup \mathbf{c}_A$ and $(\delta_A, \delta_B)$ fixes all relations on $\mathbf{c}_B$;
- for $u, v \in D_2 \cup D_C$: preserved since $\mathrm{id}_{D_2}$ preserves all $\sigma$-relations on $D_2 \cup \mathbf{c}_B$ and $\delta_A$ fixes all relations on $\mathbf{c}_A$;
- for $u \in D_1, v \in D_2$ (and vice versa): preserved since all mixed atomic formulas are false in both structures, unary atoms on $u$ are preserved by $\alpha$, unary atoms on $v$ are preserved by $\mathrm{id}_{D_2}$, and constant atoms are fixed by $(\delta_A, \delta_B)$.

Thus $\mathfrak{A} \Box \mathfrak{B} \cong \mathfrak{A}' \Box \mathfrak{B}$. Since $\Phi_A$ is isomorphism-closed, $H_{\delta_A, \delta_B}(\mathfrak{A}, \mathfrak{B}) = H_{\delta_A, \delta_B}(\mathfrak{A}', \mathfrak{B})$ for every $\mathfrak{B}$ with $\delta(\mathfrak{B}) = \delta_B$. Symmetrically, defining $s'_{\delta_A}(\mathfrak{B})$ for columns with $|D_2| \le B$ gives at most $R$ distinct column profiles.

**Rank bound.** Permute rows and columns of $H_{\delta_A, \delta_B}$ to put $|D_1| \le B$ before $|D_1| > B$ and $|D_2| \le B$ before $|D_2| > B$:
$$H_{\delta_A, \delta_B} = \begin{pmatrix} X_1 & X_2 \\ Y & 0 \end{pmatrix},$$
where the bottom-right block is identically $0$ by Claim 1. The row-block $(X_1 \;\; X_2)$ has at most $R$ distinct rows, so it factors as $P_1 Q_1 = P_1 (Q_{11} \;\; Q_{12})$ over $\{0, 1\}$ with inner dimension $\le R$ (each row of $P_1$ is a single standard basis vector selecting its representative row in $Q_1$). The column-block $Y$ has at most $R$ distinct columns, so it factors as $P_2 Q_2$ over $\{0, 1\}$ with inner dimension $\le R$ (each column of $Q_2$ is a single standard basis vector selecting its representative column in $P_2$). Thus
$$H_{\delta_A, \delta_B} = \begin{pmatrix} P_1 & 0 \\ 0 & P_2 \end{pmatrix} \begin{pmatrix} Q_{11} & Q_{12} \\ Q_2 & 0 \end{pmatrix}$$
has inner dimension $\le 2R$, and each row of $P_1, P_2$ / column of $Q_1, Q_2$ has at most one $1$, so this factorization is exact over **the Boolean semiring $(\{0,1\}, \lor, \land)$, $\mathbb{Z}_2$, and $\mathbb{R}$ simultaneously**.

Decomposing $H(\Phi_A, \Box)$ as the sum of $|\Delta|^2$ matrices $E_{\delta_A, \delta_B}$ (each equal to $H_{\delta_A, \delta_B}$ on its block and $0$ elsewhere; the blocks have pairwise disjoint supports), subadditivity of rank (valid over the Boolean semiring $(\{0,1\}, \lor, \land)$, $\mathbb{Z}_2$, and $\mathbb{R}$ alike, by concatenating factors) gives every rank (Boolean, $\mathbb{Z}_2$, and $\mathbb{R}$) at most $2R |\Delta|^2 < \infty$. (And the $\Box$-index is at most $2^{2R|\Delta|^2} < \infty$ by Proposition~\ref{prop:index}, and directly at most $|\Delta| \cdot (R + 2^R)^{|\Delta|} < \infty$: inside each block $H_{\delta_A, \delta_B}$, rows with $|D_1| \le B$ yield at most $R$ distinct rows via $s_{\delta_B}(\mathfrak{A})$, while rows with $|D_1| > B$ are $0$ on all columns with $|D_2| > B$ and thus yield at most $2^R$ distinct rows determined by their Boolean values on the at most $R$ distinct column profiles of $Y$.) $\square$

*(Remark: Even if $\phi_E$ were non-symmetric on some inputs, any $\mathfrak{A} \Box \mathfrak{B} \in \Phi_A \subseteq \mathcal{C}$ is necessarily a simple undirected graph, so symmetry and irreflexivity hold whenever an entry is $1$; in Claim 2, isomorphism preserves directed edges as well, so the proof works whether $\tau_{\mathrm{graphs}}$ denotes simple undirected graphs or arbitrary directed graphs.)*

---

## Exact Verification Summary

[`verify.py`](verify.py) (zero imports, zero floating-point/division/power operations) verifies in exact integer arithmetic:
1. Every numerical inequality in Lemma 1 with $d = 48$:
   - $d/3 = 16 \ge 2$, $(d-2)/2 = 23$, $da \le 24s$, $24 - 23 = 1$,
   - $e < 3$ (checked via $e \le 1 + 1 + 1/2 + 1/6 + 1/24 + \dots < 3$), $15 \cdot 648 \cdot 2^{23} < 3^{23}$,
   - $2 \cdot (1/15) / (14/15)^2 = 15/98 < 1/4$,
   - exact computation of $m_0 = 4 \sum_{s=2}^7 2^s \cdot 48^{s+1} \cdot s^{2s+2}$ and exact check of $\Pr[\mathcal{E}_2] \le 1/4$ for $m = m_0$.
2. Direct check of the small-$m$ hypergeometric tail inequality (1) and Vandermonde identity for small $(m, a, b, d, T)$.
3. Direct verification of the $K_{2,2}$-free expander properties ($C_4$-free, bounded degree, edge expansion $h \ge 1$) on the concrete Petersen graph ($n=10$, $3$-regular, girth $5$) and Heawood graph ($n=14$, $3$-regular, bipartite, girth $6$), plus the core bipartite-twin edge bound $e_G(D_1, D_2) \le M \cdot \Delta$ and the Claim 2 block-rank factorization over Boolean, $\mathbb{Z}_2$, and $\mathbb{R}$ arithmetic on concrete sum-like (`disjoint union + 1-label edge`) and connection-like (`1-sum with 1-label edge`) operations.
