# Complete Affirmative Resolution of Kulkarni–Podder (STACS 2016) Question 1(b): $R(f_H) = \Omega\bigl(n^2/(d_{\mathrm{avg}}(H)+1)\bigr)$ and $R(f_H) = \Omega(\alpha_H^2)$

## 1. Problem Statement and Main Results

**Primary Source.** Raghav Kulkarni and Supartha Podder, *"Quantum Query Complexity of Subgraph Isomorphism and Homomorphism"*, `arXiv:1509.06361v2 [cs.CC, quant-ph]` (submitted 2015-09-21, revised 2015-09-22), published in *STACS 2016*, LIPIcs Vol. 47, pp. 48:1–48:13 (`doi:10.4230/LIPIcs.STACS.2016.48`), Section 7 (*Conclusion & Open Ends*, `file.tex` L878–886, retained verbatim in the *STACS 2016* LIPIcs Version of Record):

> **Question 1.** Is it true that for any $n$-vertex graph $H$ we have:
> - (a) $R(f_H) = \Omega(\alpha_H \cdot n)$?
> - **(b) $R(f_H) = \Omega(n^2 / d_{\mathrm{avg}}(H))$?** *(printed in `file.tex` L882 with the literal closing-parenthesis typo `d_{avg}^H)`)*
> - (c) $R(f_H) = \Omega(n^2 / \chi_H)$?

Here $H = (V(H), E(H))$ is a fixed non-empty simple undirected graph on $n \ge 2$ vertices ($|E(H)| \ge 1$), and $f_H : \{0, 1\}^{\binom{n}{2}} \to \{0, 1\}$ is the monotone graph property outputting $1$ on an $n$-vertex input graph $G$ if and only if $G$ contains a (not-necessarily-induced) subgraph isomorphic to $H$. Denote by $\alpha_H \in \{1, \dots, n - 1\}$ the independence number of $H$, by $\nu_H := n - \alpha_H \in \{1, \dots, n - 1\}$ its minimum vertex cover size, and by $d_{\mathrm{avg}}(H) := \frac{2|E(H)|}{n} > 0$ its average degree.

**Query Complexity Models.** For any Boolean function $f : \{0, 1\}^{\Omega} \to \{0, 1\}$:
- $R_{1/3}(f)$ denotes the standard bounded-error randomized decision tree complexity: the minimum, over all randomized decision trees $\mathcal{A}$ computing $f$ with error at most $1/3$ on every input $x \in \{0, 1\}^{\Omega}$, of the worst-case number of queries over all inputs and internal random tapes.
- $R_{1/3}^{\mathrm{exp}}(f)$ denotes the expected-cost bounded-error randomized query complexity: the minimum over all such $1/3$-error randomized decision trees $\mathcal{A}$ of $\max_{x \in \{0, 1\}^{\Omega}} \mathbb{E}_R[q(\mathcal{A}_R, x)]$, where $q(\mathcal{A}_R, x)$ is the number of queries made by the deterministic tree $\mathcal{A}_R$ on input $x$.
- $R_0(f)$ denotes the zero-error (Las Vegas) worst-input expected query complexity.

Clearly $R_{1/3}^{\mathrm{exp}}(f) \le R_{1/3}(f)$ and $R_{1/3}^{\mathrm{exp}}(f) \le R_0(f)$ for every $f$.

**Main Results (Settling Question 1(b) Completely).** We prove two universal, explicit-constant lower bounds valid for **every** $n \ge 2$ and **every** non-empty $n$-vertex simple graph $H$:

- **Theorem 1 (Universal Quadratic Independence-Number Bound).**
  $$R_{1/3}(f_H) \;\ge\; R_{1/3}^{\mathrm{exp}}(f_H) \;>\; \frac{1}{48}\,\alpha_H^2.$$
  In particular, every non-empty graph $H$ with $\alpha_H = \Omega(n)$ (including every non-empty bipartite graph, planar graph, or bounded-chromatic-number graph) satisfies $R_{1/3}(f_H) = \Omega(n^2)$, and every $H$ satisfies $R_{1/3}(f_H) > \frac{1}{48} n^2 / \chi_H^2$.

- **Theorem 2 (Complete Affirmative Settlement of Question 1(b)).**
  $$R_{1/3}(f_H) \;\ge\; R_{1/3}^{\mathrm{exp}}(f_H) \;>\; \frac{7}{6144}\,\frac{n^2}{d_{\mathrm{avg}}(H) + 1}.$$
  Consequently:
  1. For every $n$-vertex graph $H$ with $d_{\mathrm{avg}}(H) \ge 1$ (equivalently $|E(H)| \ge n/2$),
     $$R_{1/3}(f_H) \;\ge\; R_{1/3}^{\mathrm{exp}}(f_H) \;>\; \frac{7}{12288}\,\frac{n^2}{d_{\mathrm{avg}}(H)} \;=\; \Omega\!\left(\frac{n^2}{d_{\mathrm{avg}}(H)}\right).$$
  2. For every non-empty $n$-vertex graph $H$ with $0 < d_{\mathrm{avg}}(H) < 1$ (where the literal ratio $n^2 / d_{\mathrm{avg}}(H)$ can exceed the total input size $\binom{n}{2}$, e.g. $H = K_2 \sqcup \overline{K}_{n-2}$ has $d_{\mathrm{avg}}(H) = 2/n$ and $n^2/d_{\mathrm{avg}}(H) = n^3/2 > \binom{n}{2}$),
     $$R_{1/3}(f_H) \;\ge\; R_{1/3}^{\mathrm{exp}}(f_H) \;>\; \frac{1}{192}\,n^2 \;=\; \Omega\!\left(\binom{n}{2}\right),$$
     which is optimal up to a constant factor since $R_{1/3}(f_H) \le \binom{n}{2}$.

  *(Boundary Remark on the `+1` in Turán's Bound.)* In Kulkarni–Podder (`file.tex` L578), Corollary 1(1) ($Q(f_H) = \Omega(n / \sqrt{d_{\mathrm{avg}}(H)})$, `file.tex` L335) is derived by quoting Turán's theorem without `+1` as $\alpha_H \ge n/(2\,d_{\mathrm{avg}}(H))$, implicitly assuming $d_{\mathrm{avg}}(H) \ge 1$ (equivalently writing $d_{\mathrm{avg}}(H)$ in place of $\max(1, d_{\mathrm{avg}}(H))$ or $d_{\mathrm{avg}}(H)+1$). Theorem 2 proves the exact sharp bound $\Omega(n^2 / (d_{\mathrm{avg}}(H)+1)) = \Omega(\min(n^2, n^2/d_{\mathrm{avg}}(H)))$ across all non-empty graphs with zero omissions.

- **Corollary 3 (Bounded-Error Gröger $\Omega(n^{3/2})$ Bound and Quantile Sharpening).**
  1. For every $n \ge 2$ and every non-empty $n$-vertex graph $H$,
     $$R_{1/3}(f_H) \;\ge\; R_{1/3}^{\mathrm{exp}}(f_H) \;>\; \frac{7}{12288}\,n^{3/2},$$
     providing a short, self-contained bounded-error strengthening of Gröger's (1992) zero-error $\Omega(n^{3/2})$ bound for subgraph isomorphism.
  2. Letting $D_{3/4}(H)$ denote the $\lceil 3n/4 \rceil$-th smallest vertex degree of $H$, every non-empty $n$-vertex graph $H$ satisfies $R_{1/3}^{\mathrm{exp}}(f_H) = \Omega\bigl(n^2 / (D_{3/4}(H) + 1)\bigr)$.

**Explicit Attribution & Self-Containment.** Theorem 2 Case B3 builds on the vertex-relabeling *Swap Bound* introduced by Xiaoming Sun and Chengu Wang (`arXiv:2612.06110v2`, Lemma 6, `three-halves-revised.tex` L308–344). We explicitly attribute this lemma to Sun and Wang and include a complete, self-contained proof below (directly in the stronger $R_{1/3}^{\mathrm{exp}}$ model). All other ingredients — including the exact split-bipartite reduction to $\mathrm{OR}_a \circ \mathrm{AND}_{w^*}$ via structural locking and clique-vertex swapping in Theorem 1 Case 3 (which cleanly resolves the regime where the unsplit reduction to $\Delta(F) \ge d$ fails, e.g., on $K_{2, 4}$), the exact $\mathrm{OR}_a \circ \mathrm{AND}_{w^*}$ query bound (Lemma 3), and the Markov high-degree universal-clique reduction in Theorem 2 — are proved from scratch with zero external black boxes.

**Explicit Non-Claims.** This proof settles **Question 1(b)** completely (together with the universal $\Omega(\alpha_H^2)$ bound of Theorem 1). It does **not** settle Question 1(a) ($R(f_H) = \Omega(\alpha_H \cdot n)$), Question 1(c) ($R(f_H) = \Omega(n^2 / \chi_H)$) in the intermediate regime $\sqrt{n} \ll \alpha_H \ll n$ and $n/\alpha_H \ll d_{\mathrm{avg}}(H) \ll \alpha_H$, or Question 2 ($Q(f_H) = \Omega(n)$ for $3$-uniform hypergraphs). Those remaining questions are tracked separately in `targets/kulkarni-1509.06361-subgraph-iso-rand-query/`.

---

## 2. Preliminaries and Reusable Lemmas

For a monotone increasing Boolean function $h : \{0, 1\}^{\Omega} \to \{0, 1\}$, we freely identify inputs $x \in \{0, 1\}^{\Omega}$ with subsets $X = \{e \in \Omega : x_e = 1\} \subseteq \Omega$. A *minterm* of $h$ is an inclusion-minimal subset $P \subseteq \Omega$ with $h(P) = 1$. The *monotone dual* of $h$ is $h^*(x) := \neg h(\neg x)$, which is also monotone increasing. A *minimal $0$-certificate* of $h$ is a minterm $Z \subseteq \Omega$ of $h^*$ (equivalently, $\Omega \setminus Z$ is a maximal negative input of $h$: $h(\Omega \setminus Z) = 0$ and $h((\Omega \setminus Z) \cup \{e\}) = 1$ for every $e \in Z$).

**Basic Closure Properties.** Fixing any subset of coordinates of $h$ to constants produces a restriction $h'$ with $R_{1/3}^{\mathrm{exp}}(h') \le R_{1/3}^{\mathrm{exp}}(h)$ and $R_{1/3}(h') \le R_{1/3}(h)$ (a tree for $h$ simulates $h'$ by substituting the fixed constants without querying them). Complementing query answers and final outputs shows $R_{1/3}^{\mathrm{exp}}(h^*) = R_{1/3}^{\mathrm{exp}}(h)$ and $R_{1/3}(h^*) = R_{1/3}(h)$. Relabeling coordinates preserves both complexities.

### Lemma 1 (Minterm and Maximal-Negative-Input Query Bound)
*(See King, Ph.D. thesis, 1988, Lemma 4.2; Sun & Wang, `arXiv:2612.06110v2`, Lemma 5.)*
Let $h : \{0, 1\}^{\Omega} \to \{0, 1\}$ be monotone increasing and let $\mathcal{A}$ be a randomized decision tree computing $h$ with error at most $1/3$ on every input.
1. For every minterm $P \subseteq \Omega$ of $h$ and every coordinate $e \in P$,
   $$\Pr_R[\mathcal{A}_R \text{ queries } e \text{ on input } P] \;\ge\; \frac{1}{3},$$
   and hence $\mathbb{E}_R[q(\mathcal{A}_R, P)] \ge |P|/3$ and $R_{1/3}^{\mathrm{exp}}(h) \ge |P|/3$.
2. For every minimal $0$-certificate $Z \subseteq \Omega$ of $h$, $R_{1/3}^{\mathrm{exp}}(h) \ge |Z|/3$.

**Proof.** Fix a minterm $P$ and any $e \in P$. By minimality, $h(P) = 1$ and $h(P \setminus \{e\}) = 0$. Couple the executions of $\mathcal{A}_R$ on $P$ and on $P \setminus \{e\}$ using the same random tape $R$. Whenever $\mathcal{A}_R$ does not query $e$ on input $P$, both executions follow the identical root-to-leaf path and produce the same output. Hence
$$\Pr_R[\mathcal{A}_R \text{ queries } e \text{ on } P] \;\ge\; \Pr_R[\mathcal{A}_R(P) = 1] - \Pr_R[\mathcal{A}_R(P \setminus \{e\}) = 1] \;\ge\; \frac{2}{3} - \frac{1}{3} \;=\; \frac{1}{3}.$$
Summing over all $e \in P$ yields $\mathbb{E}_R[q(\mathcal{A}_R, P)] \ge \sum_{e \in P} \Pr_R[\mathcal{A}_R \text{ queries } e \text{ on } P] \ge |P|/3$. Taking the infimum over $\mathcal{A}$ gives $R_{1/3}^{\mathrm{exp}}(h) \ge |P|/3$. Part (2) follows immediately by applying part (1) to the monotone dual $h^*$ and using $R_{1/3}^{\mathrm{exp}}(h^*) = R_{1/3}^{\mathrm{exp}}(h)$. $\square$

### Lemma 2 (Swap Bound on Interchangeable Vertices)
*(Attributed to Sun & Wang, `arXiv:2612.06110v2`, Lemma 6; stated and proved below for expected-cost $R_{1/3}^{\mathrm{exp}}$.)*
Let $S$ be a set of $s \ge 2$ vertices and let $h : \{0, 1\}^{\binom{S}{2}} \to \{0, 1\}$ be a monotone increasing graph property invariant under all permutations of $S$. Suppose $P \subseteq \binom{S}{2}$ is a minterm of $h$ having $k$ non-isolated vertices in $S$ and maximum degree $\Delta(P) \le D$ (for an integer $D \ge 1$). Then
$$k (s - D - 1) \;\le\; 24 \, D \, R_{1/3}^{\mathrm{exp}}(h).$$

**Proof.** If $s - D - 1 \le 0$, the inequality holds trivially since the right-hand side is non-negative. Assume henceforth that $s - D - 1 \ge 1$. Let $\mathcal{A}$ be any $1/3$-error randomized decision tree for $h$ with $\max_X \mathbb{E}_R[q(\mathcal{A}_R, X)] \le T$.

Draw a uniformly random permutation $\pi$ of $S$ and set $Q := \pi(P)$; by $S$-invariance of $h$, $Q$ is always a minterm of $h$ with $k$ non-isolated vertices and maximum degree at most $D$. Independently choose a uniformly random ordered pair $(u, v)$ of distinct vertices in $S$ ($s(s - 1)$ equiprobable choices), and let $Q'$ be the graph obtained from $Q$ by swapping the labels of $u$ and $v$. Independently draw the random tape $R$ of $\mathcal{A}$, and run $\mathcal{A}_R$ on both $Q$ and $Q'$.

*Lower bound on transcript divergence.* For every pair $(Q, u)$ such that $u$ is non-isolated in $Q$, fix deterministically one edge $ux \in E(Q)$ depending only on $(Q, u)$ (not on $v$ or $R$). For a fixed $Q$, there are $k$ choices of a non-isolated vertex $u \in S$; for each such $u$, the chosen neighbor $x \in S \setminus \{u\}$ has degree at most $D$ in $Q$, so at most $D - 1$ neighbors in $Q$ other than $u$. Excluding $u$, $x$, and $N_Q(x) \setminus \{u\}$ leaves at least $(s - 1) - 1 - (D - 1) = s - D - 1$ choices of $v \in S \setminus \{u\}$ satisfying $v \neq x$ and $vx \notin E(Q)$. Call such a triple $(Q, u, v)$ *good*; by the above count,
$$\Pr[(Q, u, v) \text{ is good}] \;\ge\; \frac{k (s - D - 1)}{s (s - 1)}.$$
On every good triple $(Q, u, v)$, swapping $u$ and $v$ maps $ux$ to $vx$, so $ux \in E(Q)$ whereas $ux \notin E(Q')$. Because $R$ is independent of $(Q, u, v)$ and $Q$ is a minterm of $h$, Lemma 1(1) gives $\Pr_R[\mathcal{A}_R \text{ queries } ux \text{ on } Q \mid Q, u, v] \ge 1/3$. Whenever $\mathcal{A}_R$ queries $ux$ on $Q$, the executions on $Q$ and $Q'$ cannot produce identical query transcripts. Therefore, letting $\mathcal{E}_{\mathrm{diff}}$ denote the event that the query transcripts of $\mathcal{A}_R$ on $Q$ and $Q'$ differ,
$$\Pr[\mathcal{E}_{\mathrm{diff}}] \;\ge\; \frac{k (s - D - 1)}{3 s (s - 1)}.$$

*Symmetry of the first differing query.* Because $Q = \pi(P)$ is uniformly distributed over all relabelings of $P$ and swapping $u$ and $v$ is an involution preserving the uniform distribution on ordered pairs $(u, v)$, the triple $(Q, Q', R)$ has the exact same joint distribution as $(Q', Q, R)$. Whenever $\mathcal{E}_{\mathrm{diff}}$ occurs, $\mathcal{A}_R$ follows identical queries on $Q$ and $Q'$ up to and including the first queried edge $e_{\mathrm{first}}$ on which $Q$ and $Q'$ disagree. By the symmetry $(Q, Q', R) \stackrel{d}{=} (Q', Q, R)$, the events $\{e_{\mathrm{first}} \notin E(Q) \text{ and } e_{\mathrm{first}} \in E(Q')\}$ and $\{e_{\mathrm{first}} \in E(Q) \text{ and } e_{\mathrm{first}} \notin E(Q')\}$ have equal probability. Thus, letting $\mathcal{E}_{0 \to 1}$ be the event that some query $e$ made by $\mathcal{A}_R$ on $Q$ satisfies $e \notin E(Q)$ and $e \in E(Q')$,
$$\Pr[\mathcal{E}_{0 \to 1}] \;\ge\; \Pr[\mathcal{E}_{\mathrm{diff}} \wedge e_{\mathrm{first}} \notin E(Q)] \;=\; \frac{1}{2} \Pr[\mathcal{E}_{\mathrm{diff}}] \;\ge\; \frac{k (s - D - 1)}{6 s (s - 1)}.$$

*Upper bound via union bound over queries.* Condition now on $(Q, R)$. The sequence of $q(\mathcal{A}_R, Q)$ pairs queried by $\mathcal{A}_R$ on input $Q$ is completely fixed, while the unordered pair $\{u, v\}$ remains uniformly distributed over $\binom{S}{2}$. Consider any fixed queried pair $yz \notin E(Q)$. Under the transposition swapping $u$ and $v$, the pair $yz$ becomes an edge of $Q'$ if and only if either:
- $\{u, v\} = \{y, w\}$ for some $w \in N_Q(z)$ (at most $\deg_Q(z) \le D$ unordered pairs), or
- $\{u, v\} = \{z, w\}$ for some $w \in N_Q(y)$ (at most $\deg_Q(y) \le D$ unordered pairs).
*(If $\{u, v\} = \{y, z\}$ or $\{u, v\} \cap \{y, z\} = \emptyset$, then $yz$ maps to itself and remains absent in $Q'$.)* Thus at most $2D$ of the $\binom{s}{2}$ unordered pairs $\{u, v\}$ turn $yz$ into an edge of $Q'$. A union bound over the at most $q(\mathcal{A}_R, Q)$ queries made by $\mathcal{A}_R$ on $Q$ gives
$$\Pr[\mathcal{E}_{0 \to 1} \mid Q, R] \;\le\; \frac{2 D \cdot q(\mathcal{A}_R, Q)}{\binom{s}{2}} \;=\; \frac{4 D \cdot q(\mathcal{A}_R, Q)}{s (s - 1)}.$$
Taking expectation over $(Q, R)$ and using $\mathbb{E}_{Q, R}[q(\mathcal{A}_R, Q)] \le T$,
$$\frac{k (s - D - 1)}{6 s (s - 1)} \;\le\; \Pr[\mathcal{E}_{0 \to 1}] \;\le\; \frac{4 D T}{s (s - 1)},$$
so $k(s - D - 1) \le 24 D T$. Taking the infimum over $\mathcal{A}$ yields $k(s - D - 1) \le 24 D R_{1/3}^{\mathrm{exp}}(h)$. $\square$

### Lemma 3 (Exact Query Lower Bound for $\mathrm{OR}_a \circ \mathrm{AND}_w$)
Let $a \ge 1$ and $w \ge 1$ be integers, and let $\mathrm{OR}_a \circ \mathrm{AND}_w : \{0, 1\}^{a \times w} \to \{0, 1\}$ evaluate to $1$ if and only if some row $i \in [a]$ is identically $1$. Then
$$R_{1/3}^{\mathrm{exp}}(\mathrm{OR}_a \circ \mathrm{AND}_w) \;\ge\; \frac{1}{6}\,a(w + 1) \;>\; \frac{1}{6}\,a w.$$

**Proof.** Define two distributions $\nu_0, \nu_1$ on $\{0, 1\}^{a \times w}$ coupled as follows:
- Under $\nu_0$, independently for each row $i \in [a]$, pick a uniformly random column $c_i \in [w]$ and set entry $(i, c_i) := 0$ and all other $w - 1$ entries of row $i$ to $1$.
- Independently pick a uniformly random row $i^* \in [a]$, and form $Y_1$ from $Y_0 \sim \nu_0$ by flipping the single entry $(i^*, c_{i^*})$ from $0$ to $1$; write $\nu_1$ for the law of $Y_1$.

Every $Y \in \mathrm{supp}(\nu_0)$ has $(\mathrm{OR}_a \circ \mathrm{AND}_w)(Y) = 0$, while every $Y \in \mathrm{supp}(\nu_1)$ has $(\mathrm{OR}_a \circ \mathrm{AND}_w)(Y) = 1$.

Fix any deterministic decision tree $\mathcal{D}$ on $\{0, 1\}^{a \times w}$. On any realization of $(Y_0, i^*)$, we can have $\mathcal{D}(Y_1) \neq \mathcal{D}(Y_0)$ only if $\mathcal{D}$ queries the unique differing entry $(i^*, c_{i^*})$ when run on $Y_0$. For each $i \in [a]$, let $Z_i \in \{0, 1\}$ be the indicator that $\mathcal{D}$ queries $(i, c_i)$ on input $Y_0$, and let $Q_i \in \mathbb{Z}_{\ge 0}$ be the number of queries $\mathcal{D}$ makes in row $i$ on input $Y_0$. Since $i^*$ is uniform on $[a]$ and independent of $Y_0$,
$$\Pr[\mathcal{D}(Y_1) = 1] - \Pr[\mathcal{D}(Y_0) = 1] \;\le\; \Pr[\mathcal{D}(Y_1) \neq \mathcal{D}(Y_0)] \;\le\; \Pr[Z_{i^*} = 1] \;=\; \frac{1}{a} \sum_{i=1}^{a} \mathbb{E}[Z_i].$$

Fix any row $i \in [a]$ and condition on all other rows $Y_0^{(-i)} = (c_j)_{j \neq i}$. As long as every query $\mathcal{D}$ makes in row $i$ receives the answer $1$, the execution of $\mathcal{D}$ is completely deterministic (since $Y_0^{(-i)}$ is fixed). Let $j_1, j_2, \dots, j_r \in [w]$ ($0 \le r \le w$) be the distinct columns of row $i$ queried by $\mathcal{D}$ (in order) along the path where every query in row $i$ answers $1$. Because $c_i$ is uniformly random in $[w]$ independently of $Y_0^{(-i)}$:
- $Z_i = 1$ if and only if $c_i \in \{j_1, \dots, j_r\}$, so $\mathbb{E}[Z_i \mid Y_0^{(-i)}] = \frac{r}{w}$.
- If $c_i \notin \{j_1, \dots, j_r\}$ ($w - r$ outcomes), $\mathcal{D}$ queries all $r$ entries $j_1, \dots, j_r$ in row $i$, so $Q_i = r$. If $c_i = j_\ell$ ($\ell \in \{1, \dots, r\}$), $\mathcal{D}$ queries at least $j_1, \dots, j_\ell$ in row $i$, so $Q_i \ge \ell$.

Averaging over $c_i \in [w]$ and using $r \le w$,
$$\mathbb{E}[Q_i \mid Y_0^{(-i)}] \;\ge\; \frac{1}{w}\left((w - r)r + \sum_{\ell=1}^{r} \ell\right) \;=\; \frac{r(2w - r + 1)}{2w} \;\ge\; \frac{r(w + 1)}{2w} \;=\; \frac{w + 1}{2}\,\mathbb{E}[Z_i \mid Y_0^{(-i)}].$$
Taking expectation over $Y_0^{(-i)}$ and summing over all $i \in [a]$ yields, for every deterministic tree $\mathcal{D}$,
$$\mathbb{E}_{Y_0 \sim \nu_0}[q(\mathcal{D}, Y_0)] \;=\; \sum_{i=1}^{a} \mathbb{E}[Q_i] \;\ge\; \frac{w + 1}{2}\sum_{i=1}^{a} \mathbb{E}[Z_i] \;\ge\; \frac{a(w + 1)}{2}\Bigl(\Pr_{Y \sim \nu_1}[\mathcal{D}(Y) = 1] - \Pr_{Y \sim \nu_0}[\mathcal{D}(Y) = 1]\Bigr).$$

Now let $\mathcal{A}$ be any $1/3$-error randomized decision tree for $\mathrm{OR}_a \circ \mathrm{AND}_w$ with worst-input expected query cost at most $T$. Taking expectation of the inequality above over the random tape $R$ of $\mathcal{A}$ gives
$$T \;\ge\; \mathbb{E}_{Y_0 \sim \nu_0}\mathbb{E}_R[q(\mathcal{A}_R, Y_0)] \;\ge\; \frac{a(w + 1)}{2}\Bigl(\Pr_{R, Y \sim \nu_1}[\mathcal{A}_R(Y) = 1] - \Pr_{R, Y \sim \nu_0}[\mathcal{A}_R(Y) = 1]\Bigr) \;\ge\; \frac{a(w + 1)}{2}\left(\frac{2}{3} - \frac{1}{3}\right) \;=\; \frac{a(w + 1)}{6}.$$
Taking the infimum over $\mathcal{A}$ establishes $R_{1/3}^{\mathrm{exp}}(\mathrm{OR}_a \circ \mathrm{AND}_w) \ge \frac{1}{6}a(w + 1) > \frac{1}{6}aw$. $\square$

---

## 3. Proof of Theorem 1: Universal Quadratic Bound $R_{1/3}^{\mathrm{exp}}(f_H) > \frac{1}{48}\alpha_H^2$

Let $H$ be any non-empty simple graph on $n \ge 2$ vertices, with $\alpha := \alpha_H \in \{1, \dots, n - 1\}$ and $\nu := n - \alpha \in \{1, \dots, n - 1\}$. Fix a maximum independent set $I \subseteq V(H)$ of size $|I| = \alpha$, and set $C := V(H) \setminus I$ ($|C| = \nu \ge 1$). For each $c \in C$, let $\deg_I(c) := |N_H(c) \cap I|$. Note that $\deg_I(c) \ge 1$ for every $c \in C$ (otherwise $I \cup \{c\}$ would be an independent set of size $\alpha + 1 > \alpha_H$). Define
$$r_0 \;:=\; \min_{c \in C} \deg_I(c) \;\ge\; 1,$$
and choose $c^* \in C$ with $\deg_I(c^*) = r_0$.

Set $t := \alpha + 1 = n - \nu + 1 \in \{2, \dots, n\}$. Partition the $n$-vertex host set as $V(G) = D \sqcup S$ with $|D| = \nu - 1$ and $|S| = t$, and define the **split restriction** $\mathcal{P}_H : \{0, 1\}^{\binom{S}{2}} \to \{0, 1\}$ by setting $G(F)$ to have clique $G[D] = K_{\nu - 1}$, complete bipartite graph $G[D, S] = K_{\nu - 1, t}$, and free edges $F \subseteq \binom{S}{2}$, with $\mathcal{P}_H(F) := f_H(G(F))$. Then $\mathcal{P}_H$ is monotone increasing, invariant under all permutations of $S$, and satisfies $R_{1/3}^{\mathrm{exp}}(f_H) \ge R_{1/3}^{\mathrm{exp}}(\mathcal{P}_H)$. Furthermore:
1. $\mathcal{P}_H(\emptyset) = 0$: in $G(\emptyset)$, the set $S$ is an independent set of size $\alpha + 1$, whereas $H$ has no independent set of size $\alpha + 1$, so $H \not\subseteq G(\emptyset)$.
2. $\mathcal{P}_H(K_{1, r_0}) = 1$: mapping $C \setminus \{c^*\}$ bijectively onto the universal clique $D$, $c^*$ to the center of $K_{1, r_0} \subseteq S$, $N_H(c^*) \cap I$ to its $r_0$ leaves, and $I \setminus N_H(c^*)$ to the remaining $\alpha - r_0$ vertices of $S$ embeds every edge of $H$ into $G(K_{1, r_0})$ (since $I$ is independent in $H$).

We partition into three exhaustive cases.

### Case 1: $r_0 \le \frac{7}{8}\alpha$
Let $Z \subseteq \binom{S}{2}$ be any minimal $0$-certificate of $\mathcal{P}_H$, and let $\overline{Z} := \binom{S}{2} \setminus Z$ be the corresponding maximal negative input. Since $\mathcal{P}_H(\overline{Z}) = 0$ while $\mathcal{P}_H(K_{1, r_0}) = 1$ and $\mathcal{P}_H$ is $S$-invariant, $\overline{Z}$ contains no $K_{1, r_0}$. Thus every vertex $v \in S$ satisfies $\deg_{\overline{Z}}(v) \le r_0 - 1$, hence
$$\deg_Z(v) \;=\; (t - 1) - \deg_{\overline{Z}}(v) \;\ge\; \alpha - r_0 + 1 \;\ge\; \frac{1}{8}\alpha + 1.$$
Summing over all $t = \alpha + 1$ vertices of $S$ gives
$$|Z| \;=\; \frac{1}{2}\sum_{v \in S} \deg_Z(v) \;\ge\; \frac{(\alpha + 1)(\alpha/8 + 1)}{2} \;>\; \frac{1}{16}\alpha^2.$$
By Lemma 1(2),
$$R_{1/3}^{\mathrm{exp}}(f_H) \;\ge\; R_{1/3}^{\mathrm{exp}}(\mathcal{P}_H) \;\ge\; \frac{|Z|}{3} \;>\; \frac{1}{48}\alpha^2.$$

### Case 2: $r_0 > \frac{7}{8}\alpha$ and $\nu \ge \frac{1}{8}n$
Every $c \in C$ satisfies $\deg_I(c) \ge r_0 > \frac{7}{8}\alpha$. Because $I$ and $C$ are disjoint,
$$|E(H)| \;\ge\; \sum_{c \in C} \deg_I(c) \;>\; \nu \cdot \frac{7}{8}\alpha \;\ge\; \frac{7}{64}\alpha n \;>\; \frac{7}{64}\alpha^2.$$
Since $H$ itself is a minterm of $f_H$ (deleting any edge of $H$ leaves $|E(H)| - 1$ edges, which cannot contain a copy of $H$), Lemma 1(1) yields
$$R_{1/3}^{\mathrm{exp}}(f_H) \;\ge\; \frac{|E(H)|}{3} \;>\; \frac{7}{192}\alpha n \;>\; \frac{7}{192}\alpha^2 \;>\; \frac{1}{48}\alpha^2.$$

### Case 3: $r_0 > \frac{7}{8}\alpha$ and $\nu < \frac{1}{8}n$
Since $\nu \ge 1$ and $\nu < n/8$, we have $n \ge 9$ and $\alpha = n - \nu > \frac{7}{8}n$ (hence $\alpha \ge 8$). For every $c \in C$,
$$\deg_H(c) \;\ge\; \deg_I(c) \;\ge\; r_0 \;>\; \frac{7}{8}\alpha \;>\; \frac{49}{64}n.$$
Partition $S$ ($|S| = t = \alpha + 1 = n - \nu + 1$) into $S = A' \sqcup B'$ with
$$a \;:=\; |A'| \;=\; \left\lfloor \frac{\alpha + 1}{2} \right\rfloor, \qquad b \;:=\; |B'| \;=\; \left\lceil \frac{\alpha + 1}{2} \right\rceil.$$
Note that $\frac{\alpha}{2} \le a \le \frac{\alpha + 1}{2}$ (so $a - 1 \le \frac{\alpha - 1}{2} < \frac{1}{2}\alpha$) and $a + b = \alpha + 1$. Further restrict $\mathcal{P}_H$ by fixing $G[A'] = K_a$ (all pairs inside $A'$ set to $1$) and $G[B'] = \overline{K}_b$ (all pairs inside $B'$ set to $0$), leaving only the bipartite edges $F \subseteq A' \times B'$ free. Denote this restricted monotone function by $g(F) := \mathcal{P}_H(\mathrm{Split}(B', A') + F) = f_H(G(F))$, where $G(F)$ consists of the clique $D \cup A'$, the independent set $B'$, complete bipartite edges $D \times B'$, and free edges $F \subseteq A' \times B'$.

*Step 3.1 (Structural Locking of Embeddings).* Even when $F = A' \times B'$ is full, every vertex $v \in B'$ has degree at most
$$|D| + |A'| \;=\; (\nu - 1) + \left\lfloor \frac{n - \nu + 1}{2} \right\rfloor \;\le\; \frac{n + \nu - 1}{2} \;<\; \frac{n + n/8}{2} \;=\; \frac{9}{16}n \;=\; \frac{36}{64}n.$$
Since every $c \in C$ has $\deg_H(c) > \frac{49}{64}n > \frac{36}{64}n$, no embedding $\phi : V(H) \to V(G(F))$ can map any vertex of $C$ into $B'$. Therefore, **for every $F \subseteq A' \times B'$ and every embedding $\phi$ of $H$ into $G(F)$**,
$$\phi(C) \;\subseteq\; D \cup A' \qquad\text{and}\qquad B' \;\subseteq\; \phi(I).$$

*Step 3.2 (Exact Characterization $g(F) \equiv \bigl[\max_{u \in A'} \deg_F(u) \ge w^*\bigr]$).* Set
$$w^* \;:=\; r_0 - (a - 1).$$
Since $r_0 > \frac{7}{8}\alpha$, $a - 1 < \frac{1}{2}\alpha$, and $r_0 \le \alpha$, we have
$$\frac{3}{8}\alpha \;<\; w^* \;\le\; \alpha + 1 - a \;=\; b.$$
We claim that for **every** $F \subseteq A' \times B'$,
$$g(F) = 1 \;\iff\; \max_{u \in A'} \deg_F(u) \;\ge\; w^*.$$

- *($\Leftarrow$) Sufficiency:* Suppose some $u_0 \in A'$ satisfies $\deg_F(u_0) \ge w^*$. Since $r_0 > \frac{7}{8}\alpha > \frac{1}{2}\alpha > a - 1$, vertex $c^* \in C$ has $r_0 \ge a - 1$ neighbors in $I$. Define a bijection $\phi : V(H) \to D \sqcup A' \sqcup B'$ by mapping $C \setminus \{c^*\}$ onto $D$ (size $\nu - 1$), mapping $c^*$ to $u_0$, mapping $a - 1$ arbitrary neighbors of $c^*$ in $I$ onto $A' \setminus \{u_0\}$, mapping the remaining $r_0 - (a - 1) = w^*$ neighbors of $c^*$ in $I$ onto $w^*$ neighbors of $u_0$ in $B'$ under $F$, and mapping the remaining $\alpha - r_0 = b - w^*$ vertices of $I \setminus N_H(c^*)$ onto the remaining $b - w^*$ vertices of $B'$. Every edge of $H$ incident to $C \setminus \{c^*\}$ lands on the universal clique $D$; every edge $\{c^*, y\}$ ($y \in I$) lands either inside the clique $A'$ or inside $F$ at row $u_0$; and $I$ has no internal edges. Hence $H \subseteq G(F)$, i.e., $g(F) = 1$.

- *($\Rightarrow$) Necessity:* Suppose $g(F) = 1$, witnessed by an embedding $\phi : V(H) \to V(G(F))$. By Step 3.1, $\phi(C) \subseteq D \cup A'$ and $B' \subseteq \phi(I)$. Since $|C| = \nu > \nu - 1 = |D|$, there exists at least one $c_0 \in C$ with $u_0 := \phi(c_0) \in A'$. Let $R' := \phi(C \setminus \{c_0\}) \cap A'$ and $D_I := D \setminus \phi(C \setminus \{c_0\})$. Because $\phi(c_0) = u_0 \notin D$ and $\phi(C \setminus \{c_0\}) \subseteq D \cup A'$, we have $D_I = D \cap \phi(I)$ and
  $$|R'| \;=\; |C \setminus \{c_0\}| - |\phi(C \setminus \{c_0\}) \cap D| \;=\; |D| - |\phi(C \setminus \{c_0\}) \cap D| \;=\; |D_I|.$$
  Choose any bijection $\tau : R' \to D_I$, and let $\sigma$ be the involution of $V(G(F))$ swapping each $u \in R'$ with $\tau(u) \in D_I$ and fixing every other vertex (in particular fixing $u_0$ and every vertex of $B'$). Define $\phi' := \sigma \circ \phi$. Then $\phi'(c_0) = u_0$, $\phi'(C \setminus \{c_0\}) = D$, and $\phi'(I) = (A' \setminus \{u_0\}) \sqcup B'$. Observe that for every $y \in N_H(c_0) \cap I$ with $\phi'(y) \in B'$, we have $\phi'(y) = \phi(y)$ (as $\sigma$ fixes $B'$) and $\phi'(c_0) = \phi(c_0) = u_0$, so $\{u_0, \phi'(y)\} = \{\phi(c_0), \phi(y)\} \in F$. Since $|N_H(c_0) \cap I| = \deg_I(c_0) \ge r_0$ and at most $|A' \setminus \{u_0\}| = a - 1$ vertices of $N_H(c_0) \cap I$ map into $A' \setminus \{u_0\}$ under $\phi'$, at least $r_0 - (a - 1) = w^*$ vertices of $N_H(c_0) \cap I$ map into $B'$. Therefore $\deg_F(u_0) \ge w^*$.

*Step 3.3 (Reduction to $\mathrm{OR}_a \circ \mathrm{AND}_{w^*}$).* Fix any $b - w^*$ columns of $B'$ identically to $0$, leaving an $a \times w^*$ matrix of free variables. By Step 3.2, the resulting restricted function is identically $\mathrm{OR}_a \circ \mathrm{AND}_{w^*}$. Applying Lemma 3 and using $a \ge \frac{1}{2}\alpha$ and $w^* > \frac{3}{8}\alpha$:
$$R_{1/3}^{\mathrm{exp}}(f_H) \;\ge\; R_{1/3}^{\mathrm{exp}}(g) \;\ge\; R_{1/3}^{\mathrm{exp}}(\mathrm{OR}_a \circ \mathrm{AND}_{w^*}) \;>\; \frac{1}{6}\,a w^* \;>\; \frac{1}{6}\cdot \frac{1}{2}\alpha \cdot \frac{3}{8}\alpha \;=\; \frac{1}{32}\alpha^2 \;>\; \frac{1}{48}\alpha^2.$$

Combining Cases 1, 2, and 3 completes the proof of Theorem 1. $\square$

---

## 4. Proof of Theorem 2: Complete Resolution of Question 1(b)

Let $H$ be any non-empty simple graph on $n \ge 2$ vertices, with $d := d_{\mathrm{avg}}(H) = \frac{2|E(H)|}{n} > 0$. We split into three exhaustive cases.

### Case B1: $\alpha_H \ge \frac{n}{2}$
By Theorem 1,
$$R_{1/3}^{\mathrm{exp}}(f_H) \;>\; \frac{1}{48}\,\alpha_H^2 \;\ge\; \frac{1}{192}\,n^2 \;>\; \frac{1}{192}\,\frac{n^2}{d + 1} \;>\; \frac{7}{6144}\,\frac{n^2}{d + 1}.$$

### Case B2: $\alpha_H < \frac{n}{2}$ and $d \ge \frac{n}{16}$
Then $|E(H)| = \frac{1}{2} n d \ge \frac{1}{32} n^2$. Since $H$ is a minterm of $f_H$, Lemma 1(1) gives
$$R_{1/3}^{\mathrm{exp}}(f_H) \;\ge\; \frac{|E(H)|}{3} \;\ge\; \frac{1}{96}\,n^2 \;>\; \frac{1}{96}\,\frac{n^2}{d + 1} \;>\; \frac{7}{6144}\,\frac{n^2}{d + 1}.$$

### Case B3: $\alpha_H < \frac{n}{2}$ and $d < \frac{n}{16}$
First observe that $d > 1$: fixing a maximum independent set $I$ of $H$, every vertex in $V(H) \setminus I$ has at least one neighbor in $I$, so $|E(H)| \ge n - \alpha_H > n/2$, hence $d = \frac{2|E(H)|}{n} > 1$. Combined with $d < n/16$, this implies $n > 16$, i.e., $n \ge 17$.

Define the integer degree threshold
$$D \;:=\; \lfloor 4 d \rfloor.$$
Because $1 < d < n/16$, we have $4 \le D \le 4d < n/4$ and $D + 1 > 4d$. Partition $V(H)$ into
$$V_{\mathrm{high}} \;:=\; \{v \in V(H) : \deg_H(v) > D\}, \qquad S \;:=\; V(H) \setminus V_{\mathrm{high}}.$$
Since every vertex in $V_{\mathrm{high}}$ has degree at least $D + 1 > 4d$, Markov's inequality yields
$$(D + 1)|V_{\mathrm{high}}| \;\le\; \sum_{v \in V_{\mathrm{high}}} \deg_H(v) \;\le\; \sum_{v \in V(H)} \deg_H(v) \;=\; n d \implies |V_{\mathrm{high}}| \;<\; \frac{n d}{4 d} \;=\; \frac{n}{4}.$$
Hence $s := |S| = n - |V_{\mathrm{high}}| > \frac{3}{4}n$ (in particular $s \ge 13$).

Define the restriction $g_S : \{0, 1\}^{\binom{S}{2}} \to \{0, 1\}$ by fixing $G[V_{\mathrm{high}}] = K_{|V_{\mathrm{high}}|}$ and $G[V_{\mathrm{high}}, S] = K_{|V_{\mathrm{high}}|, s}$ (making every vertex in $V_{\mathrm{high}}$ adjacent to all other vertices of $G$), leaving only the $\binom{s}{2}$ pairs inside $S$ free, and setting $g_S(X) := f_H(G(X))$. Clearly $g_S$ is monotone increasing, invariant under all permutations of $S$, and satisfies $R_{1/3}^{\mathrm{exp}}(f_H) \ge R_{1/3}^{\mathrm{exp}}(g_S)$. Moreover:
- $g_S(\emptyset) = 0$, because $S$ is an independent set of size $s > \frac{3}{4}n > \frac{n}{2} > \alpha_H$ in $G(\emptyset)$, so $H \not\subseteq G(\emptyset)$.
- $g_S(H[S]) = 1$, witnessed by the identity embedding of $V(H) = V_{\mathrm{high}} \sqcup S$ into $G(H[S])$.

Choose any minterm $P_0 \subseteq H[S]$ of $g_S$. Its maximum degree satisfies
$$\Delta(P_0) \;\le\; \Delta(H[S]) \;\le\; \max_{v \in S} \deg_H(v) \;\le\; D.$$
Let $I_0 \subseteq S$ be the set of isolated vertices of $P_0$. Inside $G(P_0)$, no edge joins any two vertices of $I_0$, so $I_0$ is an independent set in $G(P_0)$. Since $g_S(P_0) = 1$, there exists an embedding $\phi : V(H) \to V(G(P_0))$, and $\phi^{-1}(I_0)$ is an independent set in $H$; thus $|I_0| \le \alpha_H < \frac{n}{2}$. Therefore the number of non-isolated vertices of $P_0$ in $S$ satisfies
$$k \;=\; s - |I_0| \;>\; \frac{3}{4}n - \frac{1}{2}n \;=\; \frac{1}{4}n.$$
Furthermore, since $s > \frac{3}{4}n$, $D < \frac{n}{4}$, and $n \ge 17$,
$$s - D - 1 \;>\; \frac{3}{4}n - \frac{1}{4}n - 1 \;=\; \frac{1}{2}n - 1 \;=\; \frac{7}{16}n + \frac{n - 16}{16} \;>\; \frac{7}{16}n.$$
Applying Lemma 2 (the Swap Bound) to $g_S$ and $P_0$ yields
$$R_{1/3}^{\mathrm{exp}}(f_H) \;\ge\; R_{1/3}^{\mathrm{exp}}(g_S) \;\ge\; \frac{k (s - D - 1)}{24 D} \;>\; \frac{\frac{1}{4}n \cdot \frac{7}{16}n}{24 \cdot 4 d} \;=\; \frac{7}{6144}\,\frac{n^2}{d} \;>\; \frac{7}{6144}\,\frac{n^2}{d + 1}.$$
Comparing constants across all three cases ($\frac{7}{6144} < \frac{1}{192} = \frac{32}{6144} < \frac{1}{96} = \frac{64}{6144}$) establishes
$$R_{1/3}(f_H) \;\ge\; R_{1/3}^{\mathrm{exp}}(f_H) \;>\; \frac{7}{6144}\,\frac{n^2}{d_{\mathrm{avg}}(H) + 1}$$
for all $n \ge 2$ and all non-empty $n$-vertex graphs $H$. Finally:
- When $d_{\mathrm{avg}}(H) \ge 1$, $d_{\mathrm{avg}}(H) + 1 \le 2\,d_{\mathrm{avg}}(H)$, so $R_{1/3}^{\mathrm{exp}}(f_H) > \frac{7}{12288}\,\frac{n^2}{d_{\mathrm{avg}}(H)}$.
- When $0 < d_{\mathrm{avg}}(H) < 1$, we have $|E(H)| < n/2$, so $\alpha_H \ge n/2$ (by the 2-line argument in Case B3) and Case B1 directly yields $R_{1/3}^{\mathrm{exp}}(f_H) > \frac{1}{192}\,n^2$. $\square$

---

## 5. Proof of Corollary 3

1. *(Bounded-error Gröger $\Omega(n^{3/2})$ bound.)* Let $d := d_{\mathrm{avg}}(H)$. If $d \ge \sqrt{n}$, then Lemma 1(1) applied to the minterm $H$ gives $R_{1/3}^{\mathrm{exp}}(f_H) \ge \frac{1}{3}|E(H)| = \frac{1}{6}nd \ge \frac{1}{6}n^{3/2} > \frac{7}{12288}n^{3/2}$. If $d < \sqrt{n}$, then since $n \ge 2$ we have $d + 1 < \sqrt{n} + 1 < 2\sqrt{n}$, so Theorem 2 gives
   $$R_{1/3}^{\mathrm{exp}}(f_H) \;>\; \frac{7}{6144}\,\frac{n^2}{d + 1} \;>\; \frac{7}{12288}\,n^{3/2}.$$
2. *(Degree-quantile sharpening.)* Order $V(H)$ by non-decreasing degree $\deg_H(v_1) \le \dots \le \deg_H(v_n)$ and set $D_{3/4}(H) := \deg_H(v_{\lceil 3n/4 \rceil})$. If $\alpha_H \ge n/2$, Theorem 1 gives $R_{1/3}^{\mathrm{exp}}(f_H) > \frac{1}{192}n^2$. If $\alpha_H < n/2$ and $D_{3/4}(H) \ge n/4$, then $|E(H)| \ge \frac{1}{2}\lfloor n/4 \rfloor D_{3/4}(H) = \Omega(n^2)$ (for $n \ge 4$, and for $n \in \{2, 3\}$ $\alpha_H < n/2$ implies $H = K_3$ with $|E(H)| = 3$), so Lemma 1(1) gives $\Omega(n^2)$. Otherwise $\alpha_H < n/2$ and $D_{3/4}(H) < n/4$: setting $S := \{v_1, \dots, v_{\lceil 3n/4 \rceil}\}$ ($s = \lceil 3n/4 \rceil$) and $V_{\mathrm{high}} := V(H) \setminus S$ and applying Lemma 2 to a minterm $P_0 \subseteq H[S]$ of $g_S$ identically to Case B3 yields $R_{1/3}^{\mathrm{exp}}(f_H) = \Omega\bigl(n^2 / (D_{3/4}(H) + 1)\bigr)$. $\square$

---

## 6. Verification Summary

The companion pure-exact-arithmetic script [`verify.py`](file:///Users/kolin/Documents/open-math/targets/kulkarni-1509.06361-subgraph-iso-davg/verify.py) (zero floating-point operations, zero `/` divisions, zero `**` operators, passing `.venv/bin/python -B -W error -u`) independently verifies:
1. **Suite 1 (Exact Constant & Inequality Audit):** Exhaustive exact-rational verification of every arithmetic constant, floor/ceiling estimate, and case boundary across all valid parameter tuples $(n, \alpha, \nu, r_0)$ and $(n, |E(H)|)$ for $2 \le n \le 120$.
2. **Suite 2 (Exact Structural Locking & $g(F) \equiv [\max \deg_F \ge w^*]$ Verification on Concrete Graphs):** Independent exact backtracking subgraph-isomorphism checks on concrete graphs spanning Theorem 1 Cases 1–3 (including $K_{2, 4}$ where $F = K_{2, 3}$ refutes the unsplit $\Delta(F) \ge r_0$ equivalence, exhaustive check of $g(F) = 1 \iff \max \deg_F \ge w^*$ on $K_{1, 8}$ and asymmetric $n = 17$ graphs with $\nu = 2$, and $C_6$ Case-1 certificates).
3. **Suite 3 (Exact Decision-Tree Verification of Lemma 3):** Exact rational DP computation of the maximum distinguishing advantage $\Pr_{\nu_1}[\mathcal{D} = 1] - \Pr_{\nu_0}[\mathcal{D} = 1]$ over all deterministic decision trees of bounded depth $M$ for $(a, w) \in \{(2, 2), (2, 3), (3, 2), (3, 3)\}$, plus exhaustive verification of the single-row conditioning inequality for all $1 \le w \le 50$, $0 \le r \le w$.
4. **Suite 4 (Exact Swap-Bound & Restriction Verification for Theorem 2):** Independent exact subgraph-isomorphism verification of $g_S$, inclusion-minimal minterms $P_0 \subseteq H[S]$, non-isolated count $k \ge s - \alpha_H$, exact swap counts ($\ge s - D - 1$ good swaps per non-isolated vertex and $\le 2D$ hitting swaps per $0$-edge), and exact orbit transposition symmetry $(Q, Q') \stackrel{d}{=} (Q', Q)$.

---

## References

1. R. Kulkarni and S. Podder, *"Quantum Query Complexity of Subgraph Isomorphism and Homomorphism"*, `arXiv:1509.06361v2` (2015); in *STACS 2016*, LIPIcs Vol. 47, pp. 48:1–48:13, `doi:10.4230/LIPIcs.STACS.2016.48`.
2. X. Sun and C. Wang, *"An $\Omega(n^{3/2})$ Randomized Query Lower Bound for Monotone Graph Properties"*, `arXiv:2612.06110v2` (December 2026), Lemmas 5 and 6 (`three-halves-revised.tex` L289–344).
3. H.-D. Gröger, *"On the randomized complexity of monotone graph properties"*, *Acta Cybernetica* 10(3):119–127 (1992).
4. V. King, *"Lower bounds on the complexity of graph properties"*, Ph.D. thesis, University of California, Berkeley (1988), Lemma 4.2.
5. A. C.-C. Yao, *"Probabilistic computations: Toward a unified measure of complexity"*, in *FOCS 1977*, pp. 222–227, `doi:10.1109/SFCS.1977.24`.
6. E. Friedgut, J. Kahn, and A. Wigderson, *"Computing graph properties by randomized subcube partitions"*, in *RANDOM 2002*, LNCS 2483, pp. 105–113, `doi:10.1007/3-540-45726-7_9`.
