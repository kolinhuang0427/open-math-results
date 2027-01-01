# Complexity of Minimal Consistency for Multiplicity Tree Automata over $\mathbb{R}$

**Target:** Kiefer–Marušić–Worrell, *"Minimisation of Multiplicity Tree Automata"*, *Logical Methods in Computer Science* **13**(1:16):1–25, 2017 (`arXiv:1410.5352`, DOI `10.23638/lmcs-13(1:16)2017`), Section 7 ("Conclusions and Future Work", p. 24).

**Main Result (Theorem 1).** The minimal consistency problem for multiplicity tree automata over $\mathbb{R}$ with unbounded alphabet rank is **$\exists\mathbb{R}$-complete**, and therefore in **$\mathsf{PSPACE}$** (matching the word-automaton case). The reduction runs in polynomial time regardless of whether the state bound $n$ and the ranks of unused symbols are encoded in unary or in binary.

**Corollary 2 (Formally Real Fields & $\mathbb{Q}$).** The same Gram-matrix reduction works over every formally real field $\mathbb{F}$ (any field in which $\sum_j x_j^2 = 0$ implies $x_j = 0$ for all $j$), in particular over $\mathbb{Q}$. Consequently, the minimal consistency problem for $\mathbb{Q}$-MTAs with unbounded alphabet rank is **polynomial-time equivalent to $\exists\mathbb{Q}$** (the existential first-order theory of $(\mathbb{Q}, +, \cdot, 0, 1)$), resolving the analogous unbounded-rank question over $\mathbb{Q}$.

---

## 1. Exact Problem Statement and Definitions

From Section 2 (`Minimisation.tex`, L286–345) and Section 6 (L1216–1260) of `arXiv:1410.5352`:

- **Ranked alphabet and trees.** A *ranked alphabet* is a tuple $(\Sigma, \mathrm{rk})$ where $\Sigma$ is a nonempty finite set of symbols and $\mathrm{rk} : \Sigma \to \mathbb{N}_0$. For $k \in \mathbb{N}_0$, $\Sigma_k := \mathrm{rk}^{-1}(\{k\})$. The set $T_\Sigma$ of $\Sigma$-trees is the smallest set containing $\Sigma_0$ and closed under forming $\sigma(t_1, \dots, t_k)$ for $k \ge 1$, $\sigma \in \Sigma_k$, and $t_1, \dots, t_k \in T_\Sigma$.
- **$\mathbb{F}$-multiplicity tree automaton ($\mathbb{F}$-MTA).** For a field $\mathbb{F}$, an $\mathbb{F}$-MTA is a $4$-tuple $\mathcal{A} = (n, \Sigma, \mu, \gamma)$ consisting of:
  - the dimension (number of states) $n \in \mathbb{N}_0$;
  - a ranked alphabet $\Sigma$;
  - transition matrices $\mu(\sigma) \in \mathbb{F}^{n^{\mathrm{rk}(\sigma)} \times n}$ for every $\sigma \in \Sigma$ (with arbitrary unrestricted entries in $\mathbb{F}$; there is no sparsity, nonnegativity, or stochasticity constraint);
  - a final weight vector $\gamma \in \mathbb{F}^{n \times 1}$.

  *(Note: MTAs have no separate initial weight vector $\alpha$; for nullary $\sigma \in \Sigma_0$, $n^0 = 1$, so $\mu(\sigma) \in \mathbb{F}^{1 \times n}$ supplies the initial row vector at leaves.)*

  The tree representation $\mu$ extends inductively to $T_\Sigma$ by
  $$\mu(\sigma(t_1, \dots, t_k)) := \bigl(\mu(t_1) \otimes \cdots \otimes \mu(t_k)\bigr) \cdot \mu(\sigma)$$
  for $\sigma \in \Sigma_k$ ($k \ge 1$) and $t_1, \dots, t_k \in T_\Sigma$, where $\otimes$ is the Kronecker product of row vectors: $(x \otimes y)_{(i,j)} = x_i y_j$. The automaton recognises the tree series $\|\mathcal{A}\| : T_\Sigma \to \mathbb{F}$ given by $\|\mathcal{A}\|(t) = \mu(t) \cdot \gamma$. (For $n = 0$, $\gamma \in \mathbb{F}^{0 \times 1}$ is empty and the empty inner product yields $\|\mathcal{A}\|(t) = 0$ for all $t \in T_\Sigma$.)

- **Embedding of MWAs into MTAs.** An $\mathbb{F}$-multiplicity word automaton ($\mathbb{F}$-MWA) $\mathcal{A} = (n, \Sigma, \mu, \alpha, \gamma)$ (with $\alpha \in \mathbb{F}^{1 \times n}$, $\gamma \in \mathbb{F}^{n \times 1}$, $\mu : \Sigma \to \mathbb{F}^{n \times n}$, $\|\mathcal{A}\|(w) = \alpha \mu(w) \gamma$) is represented by the $\mathbb{F}$-MTA $(n, \Sigma \mathbin{\dot{\cup}} \{\sigma_0\}, \mu, \gamma)$ in which every $\sigma \in \Sigma$ is unary, $\sigma_0$ is nullary, and $\mu(\sigma_0) = \alpha$. Mapping each word $w = \sigma_1 \sigma_2 \cdots \sigma_d \in \Sigma^*$ to the unary tree
  $$\tau(w) := \sigma_d\bigl(\cdots \sigma_2(\sigma_1(\sigma_0))\cdots\bigr)$$
  (with $\tau(\varepsilon) := \sigma_0$) gives $\mu(\tau(w)) = \mu(\sigma_0)\mu(\sigma_1)\cdots\mu(\sigma_d) = \alpha \mu(w)$ and hence $\|\mathcal{A}\|(\tau(w)) = \|\mathcal{A}\|(w)$ for every $w \in \Sigma^*$.

- **Minimal consistency problem over $\mathbb{R}$.** Given a ranked alphabet $(\Sigma, \mathrm{rk})$ (part of the input, so its maximum rank is unbounded), a finite sample of exact rational input–output pairs
  $$S = \{(t_1, r_1), \dots, (t_m, r_m)\} \subseteq T_\Sigma \times \mathbb{Q}$$
  (consistency means exact equality $\|\mathcal{A}\|(t_i) = r_i$ for all $i \in [m]$; cf. L1220–1221 and footnote at L1255–1260), and a nonnegative integer bound $n \in \mathbb{N}_0$, decide whether there exists an $\mathbb{R}$-MTA $\mathcal{A}$ of dimension at most $n$ such that $\|\mathcal{A}\|(t_i) = r_i$ for all $i \in [m]$.

- **Existential theory of the reals ($\exists\mathbb{R}$).** The complexity class $\exists\mathbb{R}$ consists of all decision problems polynomial-time many-one reducible to `ETR`: deciding the truth in $(\mathbb{R}, +, \cdot, 0, 1)$ of an existential first-order sentence $\exists x_1 \cdots \exists x_v\, \varphi(x_1, \dots, x_v)$, where $\varphi$ is a Boolean combination of polynomial equalities and inequalities with integer coefficients encoded in binary. By Canny [Canny 1988] and Renegar [Renegar 1992], $\exists\mathbb{R} \subseteq \mathsf{PSPACE}$; see also Schaefer–Štefankovič [Schaefer–Štefankovič 2017]. (In $(\mathbb{R}, +, \cdot, 0, 1)$, inequalities are redundant because $p \ge 0 \iff \exists y\,(p - y^2 = 0)$ and $p > 0 \iff \exists y\,(p y^2 - 1 = 0)$.)

- **Verbatim Open Question** (`Minimisation.tex`, §7, L1457–1463):
  > "We have observed that the minimal consistency problem for word automata over the reals is in PSPACE, since it is directly reducible to the problem of deciding the truth of existential first-order sentences over the structure $(\mathbb{R},+,\cdot,0,1)$. For tree automata this reduction is exponential in the alphabet rank, and we leave as an open question the complexity of the minimal consistency problem for tree automata over the reals."

*(Note: A separate remark in §7, L1471–1475, mentions minimising the number of transitions rather than the number of states; this proof addresses the state-minimisation question quoted above.)*

---

## 2. Proof Overview

The direct $\exists\mathbb{R}$ encoding introduces $n^{\mathrm{rk}(\sigma)+1}$ variables for each transition matrix $\mu(\sigma)$, causing exponential blowup when $\mathrm{rk}(\sigma)$ is unbounded. The key observation is that once we fix the state row vector $v_s \in \mathbb{R}^{1 \times n}$ assigned to each distinct subtree $s$ occurring in $S$, the transition matrix $\mu(\sigma)$ only ever appears as a linear map satisfying a system $U_\sigma \mu(\sigma) = W_\sigma$, where the rows of $U_\sigma \in \mathbb{R}^{p_\sigma \times n^k}$ are pure Kronecker tensors $v_{s_1} \otimes \cdots \otimes v_{s_k}$.

Over any formally real field $\mathbb{F}$ (including $\mathbb{R}$ and $\mathbb{Q}$), $U_\sigma \mu(\sigma) = W_\sigma$ is solvable if and only if the $p_\sigma \times p_\sigma$ Gram system $(U_\sigma U_\sigma^\top) M_\sigma = W_\sigma$ is solvable. By the mixed-product property of Kronecker products, each entry of $G_\sigma := U_\sigma U_\sigma^\top$ factors as a product of $k$ ordinary inner products in $\mathbb{F}^n$, which can be evaluated with degree $\le 2$ using a chain of auxiliary variables—eliminating the $n^k$ dimension completely.

For the matching lower bound, Section 6 of Kiefer–Marušić–Worrell reduces $\exists\mathbb{F}$ to the minimal consistency problem for $3$-state $\mathbb{F}$-MWAs (rank $\le 1$) using only field axioms. We make this hardness direction completely self-contained by verifying the Hankel-fragment basis change directly and flattening arbitrary `ETR` formulas via monotone Tseitin arithmetization to degree $\le 2$ (ensuring polynomial sample size even for arbitrary Boolean combinations, inequalities, and binary exponents).

---

## 3. Upper Bound: Polynomial-Time Reduction to $\exists\mathbb{R}$

Let $(\Sigma, \mathrm{rk}, S, n)$ be an instance of the minimal consistency problem over $\mathbb{F}$, where $\mathbb{F}$ is a formally real field (specifically $\mathbb{F} = \mathbb{R}$ for Theorem 1, $\mathbb{F} = \mathbb{Q}$ for Corollary 2).

### 3.1 Preprocessing and Trivial Dimension Cap

Let $\mathcal{T} := \mathrm{Sub}(S)$ be the set of all distinct subtrees appearing in $t_1, \dots, t_m$, and let $N := |\mathcal{T}|$. Let $K := \sum_{i=1}^m |t_i|$ denote the total number of symbol occurrences (nodes) in the forest of trees appearing in $S$ (so $N \le K \le |S|$, where $|S|$ is the encoding length of $S$).

1. **Functional consistency.** If there exist $i, j \in [m]$ with $t_i = t_j$ and $r_i \neq r_j$, reject immediately (`NO`). Otherwise deduplicate identical pairs $(t_i, r_i)$.
2. **Dimension $n = 0$.** Every $0$-state automaton computes the identically zero series. Accept (`YES`) if $r_i = 0$ for all $i \in [m]$ (vacuously true when $S = \emptyset$); otherwise reject (`NO`).
3. **Empty sample or $n \ge N$.** If $S = \emptyset$ or $n \ge N$, accept (`YES`). To justify this, assume $S \neq \emptyset$ and $n \ge N$ and fix an injection $\iota : \mathcal{T} \hookrightarrow [n]$, writing $e_s \in \mathbb{F}^{1 \times n}$ for the standard basis row vector with $1$ in coordinate $\iota(s)$ and $0$ elsewhere. Construct an $n$-state $\mathbb{F}$-MTA $\mathcal{A} = (n, \Sigma, \mu, \gamma)$ as follows:
   - For each $\sigma \in \Sigma_0$: set $\mu(\sigma) := e_\sigma$ if $\sigma \in \mathcal{T}$, and $\mu(\sigma) := 0$ otherwise.
   - For each $\sigma \in \Sigma_k$ ($k \ge 1$): distinct subtrees $s = \sigma(s_1, \dots, s_k) \in \mathcal{T}$ have distinct child tuples $(s_1, \dots, s_k)$, so the pure tensors $e_{s_1} \otimes \cdots \otimes e_{s_k}$ are pairwise distinct standard basis row vectors of $\mathbb{F}^{1 \times n^k}$ (specifically, the unit vector at index $(\iota(s_1), \dots, \iota(s_k))$). Define $\mu(\sigma) \in \mathbb{F}^{n^k \times n}$ by setting row $(\iota(s_1), \dots, \iota(s_k))$ to $e_s$ for every $s = \sigma(s_1, \dots, s_k) \in \mathcal{T}$, and setting all remaining rows to $0$. (In particular, any symbol $\sigma \in \Sigma$ not occurring in $\mathcal{T}$ receives $\mu(\sigma) := 0$.)
   - Define $\gamma \in \mathbb{F}^{n \times 1}$ by $\gamma_{\iota(t_i)} := r_i$ for each $(t_i, r_i) \in S$ (well-defined by functional consistency) and $0$ in all remaining coordinates.

   By structural induction on $s \in \mathcal{T}$, $\mu(s) = e_s$: nullary leaves satisfy $\mu(\sigma) = e_\sigma$ by definition, and for $s = \sigma(s_1, \dots, s_k)$ with $k \ge 1$, the inductive hypothesis gives $\mu(s_1) \otimes \cdots \otimes \mu(s_k) = e_{s_1} \otimes \cdots \otimes e_{s_k}$, which selects row $(\iota(s_1), \dots, \iota(s_k))$ of $\mu(\sigma)$, namely $e_s$. Thus $\|\mathcal{A}\|(t_i) = e_{t_i} \gamma = r_i$ for all $i \in [m]$.
4. **Reduction to exact dimension $n$.** Any $n'$-state $\mathbb{F}$-MTA $\mathcal{A}' = (n', \Sigma, \mu', \gamma')$ with $n' < n$ can be padded to an equivalent $n$-state $\mathbb{F}$-MTA $\mathcal{A} = (n, \Sigma, \mu, \gamma)$ by placing $\mu'(\sigma)$ in the $[n']^k \times [n']$ submatrix of $\mu(\sigma)$ (with $0$ elsewhere) and appending $n - n'$ zeros to $\gamma'$. (For $k = 0$, $n'^0 = n^0 = 1$, so $\mu(\sigma) = (\mu'(\sigma), 0_{1 \times (n - n')})$.) By structural induction, $\mu(t) = (\mu'(t), 0_{1 \times (n - n')})$ for every $t \in T_\Sigma$ (since the tensor product of row vectors padded with trailing zeros vanishes on every tuple containing any coordinate $> n'$), so $\mu(t) \gamma = \mu'(t) \gamma'$.

Note that Steps 1–3 compare $n$ against $0$ and $N$ directly without constructing $\mathcal{A}$, so preprocessing runs in polynomial time whether $n$ is encoded in unary or in binary. From now on, assume $S \neq \emptyset$ and $1 \le n < N \le K$.

Note also that symbols $\sigma \in \Sigma$ that do not occur in any tree of $S$ may always be assigned $\mu(\sigma) := 0 \in \mathbb{F}^{n^{\mathrm{rk}(\sigma)} \times n}$, regardless of whether $\mathrm{rk}(\sigma)$ is encoded in unary or in binary. Let $\Sigma^{\mathrm{act}}_0 := \Sigma_0 \cap \mathcal{T}$ and let $\Sigma^{\mathrm{act}}_{\ge 1}$ be the set of symbols $\sigma \in \Sigma$ of rank $k = \mathrm{rk}(\sigma) \ge 1$ that occur as the root of at least one subtree in $\mathcal{T}$. For each $\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}$, list all distinct subtrees in $\mathcal{T}$ rooted at $\sigma$ as
$$s^{(1)} = \sigma\bigl(s^{(1)}_1, \dots, s^{(1)}_k\bigr), \;\dots,\; s^{(p_\sigma)} = \sigma\bigl(s^{(p_\sigma)}_1, \dots, s^{(p_\sigma)}_k\bigr),$$
with $p_\sigma \ge 1$. Because every subtree $s^{(a)}$ explicitly lists all $k = \mathrm{rk}(\sigma)$ children in the input $S$, every rank appearing in $\Sigma^{\mathrm{act}}_{\ge 1}$ is bounded by the size of $S$. More sharply, choosing one node occurrence in the disjoint forest $\bigsqcup_{i=1}^m t_i$ for each distinct subtree $s \in \mathcal{T}$ yields pairwise disjoint sets of outgoing child edges; since a forest of $K$ nodes and $m$ trees has $K - m$ edges,
$$\sum_{\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}} p_\sigma\, \mathrm{rk}(\sigma) \le K - m, \qquad \sum_{\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}} p_\sigma \le N \le K, \qquad p_\sigma \le N \le K.$$

### 3.2 Gram-Matrix Equivalence Lemma

**Lemma 3 (Gram-Matrix Equivalence).** Let $\mathbb{F}$ be a formally real field (i.e., $\sum_{j=1}^r x_j^2 = 0 \implies x_1 = \cdots = x_r = 0$ for all $x_j \in \mathbb{F}$). For any integers $p, D, n \ge 1$ and matrices $U \in \mathbb{F}^{p \times D}$ and $W \in \mathbb{F}^{p \times n}$,
$$\exists \mu \in \mathbb{F}^{D \times n}\;\bigl(U \mu = W\bigr) \iff \exists M \in \mathbb{F}^{p \times n}\;\bigl((U U^\top) M = W\bigr).$$

*Proof.* Set $G := U U^\top \in \mathbb{F}^{p \times p}$. Note that $G$ is symmetric ($G^\top = G$).

($\Leftarrow$) If $G M = W$ for some $M \in \mathbb{F}^{p \times n}$, define $\mu := U^\top M \in \mathbb{F}^{D \times n}$. Then $U \mu = U U^\top M = G M = W$.

($\Rightarrow$) First, we claim $\ker_{\mathbb{F}}(G) = \ker_{\mathbb{F}}(U^\top)$. Clearly $U^\top \lambda = 0$ implies $G \lambda = U(U^\top \lambda) = 0$. Conversely, if $\lambda \in \mathbb{F}^p$ satisfies $G \lambda = 0$, then
$$\sum_{j=1}^D (U^\top \lambda)_j^2 = (U^\top \lambda)^\top (U^\top \lambda) = \lambda^\top U U^\top \lambda = \lambda^\top G \lambda = 0.$$
Since $\mathbb{F}$ is formally real, every coordinate $(U^\top \lambda)_j$ is $0$, so $U^\top \lambda = 0$.

Over any field $\mathbb{F}$ (by Gaussian elimination), a vector $w \in \mathbb{F}^p$ belongs to the column space $\mathrm{col}_{\mathbb{F}}(A)$ of a matrix $A \in \mathbb{F}^{p \times q}$ if and only if $\lambda^\top w = 0$ for every $\lambda \in \ker_{\mathbb{F}}(A^\top)$. Indeed, the linear system $A x = w$ is inconsistent iff row reduction of $(A \mid w)$ produces a row $(0, \dots, 0 \mid 1)$, i.e., a row combination $\lambda^\top$ with $\lambda^\top A = 0$ and $\lambda^\top w \neq 0$. Applying this characterization to $A = U$ and to $A = G = G^\top$ yields
$$\mathrm{col}_{\mathbb{F}}(U) = \{\, w \in \mathbb{F}^p : \lambda^\top w = 0 \text{ for all } \lambda \in \ker_{\mathbb{F}}(U^\top) \,\} = \{\, w \in \mathbb{F}^p : \lambda^\top w = 0 \text{ for all } \lambda \in \ker_{\mathbb{F}}(G) \,\} = \mathrm{col}_{\mathbb{F}}(G).$$
If $U \mu = W$, each of the $n$ columns of $W$ lies in $\mathrm{col}_{\mathbb{F}}(U) = \mathrm{col}_{\mathbb{F}}(G)$, so there exists $M \in \mathbb{F}^{p \times n}$ with $G M = W$. $\square$

*(Remark. Formal reality is necessary for the plain-transpose Gram matrix: over $\mathbb{C}$ or $\mathbb{Q}(i)$, $U = (1, i)$ gives $U U^\top = (0)$ while $W = (1) \in \mathrm{col}(U)$; over $\mathbb{F}_5$, $U = (1, 2)$ likewise gives $U U^\top = (0)$ while $W = (1) \in \mathrm{col}(U)$. Note that Lemma 3 requires no nondegeneracy assumptions: $U$ may be singular, rank-deficient, zero, or have duplicate or linearly dependent rows.)*

**Corollary 4 (Subtree–Gram Characterization).** Let $S \neq \emptyset$ be functionally consistent and $n \ge 1$. There exists an $n$-state $\mathbb{F}$-MTA consistent with $S$ if and only if there exist row vectors $v_s \in \mathbb{F}^{1 \times n}$ ($s \in \mathcal{T}$), a column vector $\gamma \in \mathbb{F}^{n \times 1}$, and matrices $M_\sigma \in \mathbb{F}^{p_\sigma \times n}$ ($\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}$) such that:
1. for every $\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}$ of rank $k = \mathrm{rk}(\sigma)$, defining $G_\sigma \in \mathbb{F}^{p_\sigma \times p_\sigma}$ and $W_\sigma \in \mathbb{F}^{p_\sigma \times n}$ by
   $$(G_\sigma)_{a,b} := \prod_{\ell=1}^{k} \bigl(v_{s^{(a)}_\ell} \cdot v_{s^{(b)}_\ell}^\top\bigr), \qquad (W_\sigma)_{a, \cdot} := v_{s^{(a)}} \qquad (a, b \in [p_\sigma]),$$
   we have $G_\sigma M_\sigma = W_\sigma$;
2. for every $(t_i, r_i) \in S$, we have $v_{t_i} \cdot \gamma = r_i$.

*Proof.* First observe that by the mixed-product property of the Kronecker product, for any row vectors $x_1, \dots, x_k, y_1, \dots, y_k \in \mathbb{F}^{1 \times n}$,
$$(x_1 \otimes \cdots \otimes x_k)(y_1 \otimes \cdots \otimes y_k)^\top = \sum_{q_1=1}^n \cdots \sum_{q_k=1}^n \prod_{\ell=1}^k (x_{\ell, q_\ell} y_{\ell, q_\ell}) = \prod_{\ell=1}^k \sum_{q=1}^n x_{\ell, q} y_{\ell, q} = \prod_{\ell=1}^k (x_\ell y_\ell^\top).$$
Thus, letting $U_\sigma \in \mathbb{F}^{p_\sigma \times n^k}$ have $a$-th row $u_a := v_{s^{(a)}_1} \otimes \cdots \otimes v_{s^{(a)}_k}$, we have $G_\sigma = U_\sigma U_\sigma^\top$.

($\Rightarrow$) Given an $n$-state $\mathbb{F}$-MTA $\mathcal{A} = (n, \Sigma, \mu, \gamma)$ consistent with $S$, set $v_s := \mu(s) \in \mathbb{F}^{1 \times n}$ for each $s \in \mathcal{T}$. Then condition (2) holds because $v_{t_i} \gamma = \mu(t_i) \gamma = \|\mathcal{A}\|(t_i) = r_i$. For each $\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}$, the definition of $\mu$ gives $U_\sigma \mu(\sigma) = W_\sigma$, so Lemma 3 supplies $M_\sigma \in \mathbb{F}^{p_\sigma \times n}$ with $G_\sigma M_\sigma = W_\sigma$.

($\Leftarrow$) Conversely, given $(v_s)$, $\gamma$, and $(M_\sigma)$ satisfying (1)–(2), define $\mathcal{A} = (n, \Sigma, \mu, \gamma)$ by setting:
- $\mu(\sigma) := v_\sigma \in \mathbb{F}^{1 \times n}$ for every $\sigma \in \Sigma^{\mathrm{act}}_0$ (equivalently, the empty product in $(G_\sigma)_{a,b} = 1$ gives $p_\sigma = 1$, $G_\sigma = (1)$, $M_\sigma = v_\sigma$);
- $\mu(\sigma) := U_\sigma^\top M_\sigma \in \mathbb{F}^{n^k \times n}$ for every $\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}$ (so $U_\sigma \mu(\sigma) = G_\sigma M_\sigma = W_\sigma$);
- $\mu(\sigma) := 0$ for every $\sigma \in \Sigma \setminus (\Sigma^{\mathrm{act}}_0 \cup \Sigma^{\mathrm{act}}_{\ge 1})$.

By structural induction on $s \in \mathcal{T}$, we have $\mu(s) = v_s$: for nullary $s = \sigma \in \Sigma^{\mathrm{act}}_0$, $\mu(\sigma) = v_\sigma$ directly; for $s = s^{(a)} = \sigma(s^{(a)}_1, \dots, s^{(a)}_k)$ with $\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}$, the inductive hypothesis gives
$$\mu(s^{(a)}) = \bigl(v_{s^{(a)}_1} \otimes \cdots \otimes v_{s^{(a)}_k}\bigr) \mu(\sigma) = (U_\sigma \mu(\sigma))_{a, \cdot} = (W_\sigma)_{a, \cdot} = v_{s^{(a)}}.$$
Therefore $\|\mathcal{A}\|(t_i) = \mu(t_i) \gamma = v_{t_i} \gamma = r_i$ for every $(t_i, r_i) \in S$. $\square$

### 3.3 Degree-$\le 2$, Polynomial-Size $\exists\mathbb{F}$ Encoding

We translate Corollary 4 into a conjunction of polynomial equations of total degree at most $2$ in existential variables over $\mathbb{F}$:

- **State and output variables:** $v_{s, q}$ for $s \in \mathcal{T}$, $q \in [n]$ ($N n$ variables), and $\gamma_q$ for $q \in [n]$ ($n$ variables).
- **Gram witness variables:** $M_{\sigma, b, q}$ for $\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}$, $b \in [p_\sigma]$, $q \in [n]$ ($n \sum_\sigma p_\sigma$ variables).
- **Inner-product and prefix-product variables (using symmetry $G_\sigma = G_\sigma^\top$):** For each $\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}$ of rank $k = \mathrm{rk}(\sigma)$ and each pair $1 \le a \le b \le p_\sigma$:
  - introduce $\iota_{\sigma, a, b, \ell}$ ($\ell \in [k]$) with the degree-$2$ equation
    $$\iota_{\sigma, a, b, \ell} - \sum_{q=1}^n v_{s^{(a)}_\ell, q}\, v_{s^{(b)}_\ell, q} = 0;$$
  - introduce $\pi_{\sigma, a, b, \ell}$ ($\ell \in [k]$) with the degree-$\le 2$ equations
    $$\pi_{\sigma, a, b, 1} - \iota_{\sigma, a, b, 1} = 0, \qquad \pi_{\sigma, a, b, \ell} - \pi_{\sigma, a, b, \ell-1}\, \iota_{\sigma, a, b, \ell} = 0 \quad (\ell = 2, \dots, k).$$
  By induction on $\ell$, $\pi_{\sigma, a, b, k} = \prod_{\ell=1}^k \bigl(v_{s^{(a)}_\ell} \cdot v_{s^{(b)}_\ell}^\top\bigr) = (G_\sigma)_{a,b}$. Write $g_{\sigma, a, b}$ as shorthand for the variable $\pi_{\sigma, \min(a,b), \max(a,b), k}$.
- **Gram system equations:** For each $\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}$, $a \in [p_\sigma]$, and $q \in [n]$, add the degree-$2$ equation
  $$\sum_{b=1}^{p_\sigma} g_{\sigma, a, b}\, M_{\sigma, b, q} - v_{s^{(a)}, q} = 0.$$
- **Sample equations:** For each $(t_i, r_i) \in S$, write $r_i = \alpha_i / \beta_i$ in lowest terms with $\alpha_i \in \mathbb{Z}$ and $\beta_i \in \mathbb{Z}_{>0}$, and add the degree-$2$ equation
  $$\beta_i \sum_{q=1}^n v_{t_i, q}\, \gamma_q - \alpha_i = 0.$$
  *(Pure $(\mathbb{F}, +, \cdot, 0, 1)$ syntax without integer literals: introduce $z_i$ with $z_i - \sum_{q=1}^n v_{t_i, q} \gamma_q = 0$, represent any $B$-bit integer $c \ge 1$ in binary $(c_{B-1} \cdots c_0)_2$ with $c_{B-1} = 1$ using $B$ variables $h_0 = 1$ and $h_j = h_{j-1} + h_{j-1} + c_{B-1-j}$ for $j = 1, \dots, B-1$ (and $0$ for $c = 0$, or $h^- = -h$ for $c < 0$), and enforce $c_{\beta_i} z_i - c_{\alpha_i} = 0$. Every equation still has degree $\le 2$ and adds $O(\mathrm{bits}(r_i))$ variables and symbols.)*

**Polynomial size bound.** Using $1 \le n < N \le K$, $p_\sigma \le N$, $\sum_{\sigma} p_\sigma \le N$, and $\sum_{\sigma} p_\sigma \mathrm{rk}(\sigma) \le K - m$:
- **Inner-product and prefix-product variables:**
  $$2 \sum_{\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}} \frac{p_\sigma(p_\sigma + 1)}{2}\, \mathrm{rk}(\sigma) \le (N + 1) \sum_{\sigma \in \Sigma^{\mathrm{act}}_{\ge 1}} p_\sigma\, \mathrm{rk}(\sigma) \le (N + 1)(K - m) < 2 K^2.$$
- **Total variables:** $N n + n + n \sum_\sigma p_\sigma + 2 K^2 + O(\mathrm{bits}(S)) = O(K^2 + \mathrm{bits}(S))$.
- **Total equation length (number of monomials/terms):**
  - inner-product equations: $\sum_\sigma \frac{p_\sigma(p_\sigma+1)}{2} \mathrm{rk}(\sigma) \cdot (n + 1) \le K^2 (n + 1) = O(K^3)$;
  - prefix-product equations: $\le 2 K^2$;
  - Gram equations: $\sum_\sigma p_\sigma n (p_\sigma + 1) \le n(N + 1) \sum_\sigma p_\sigma \le n(N + 1)N = O(K^3)$;
  - sample equations: $O(m n + \mathrm{bits}(S)) = O(K^2 + \mathrm{bits}(S))$.

Thus the sentence has total bit-length $O(K^3 \log K + \mathrm{bits}(S))$ and is constructed in polynomial time. By Corollary 4, it is true over $\mathbb{F}$ if and only if there exists an $\mathbb{F}$-MTA of dimension at most $n$ consistent with $S$.

For $\mathbb{F} = \mathbb{R}$, this places unbounded-rank $\mathbb{R}$-MTA minimal consistency in $\exists\mathbb{R}$, hence in $\mathsf{PSPACE}$ [Canny 1988; Renegar 1992]. For $\mathbb{F} = \mathbb{Q}$, it places unbounded-rank $\mathbb{Q}$-MTA minimal consistency in $\exists\mathbb{Q}$.

---

## 4. Lower Bound: $\exists\mathbb{R}$-Hardness (Already at Rank $1$) and $\exists\mathbb{Q}$-Hardness

We show that even restricted to maximum alphabet rank $1$ (i.e., MWAs embedded into MTAs via $\tau$) and fixed state bound $n = 3$, the minimal consistency problem over $\mathbb{R}$ is $\exists\mathbb{R}$-hard, and over $\mathbb{Q}$ is $\exists\mathbb{Q}$-hard. This follows Section 6 of `arXiv:1410.5352` (`Proposition \ref{prop:consistency}` and `Theorem \ref{thm-min-consis}`), made completely self-contained below.

### 4.1 Flattening `ETR` (and $\exists\mathbb{Q}$) to Degree-$\le 2$ Systems

**Lemma 5 (Flattening).** Every sentence $\exists x_1 \cdots \exists x_d\, \varphi(x_1, \dots, x_d)$ of `ETR` (a Boolean combination of polynomial equalities and inequalities $=, \neq, \ge, >$ with binary-encoded integer coefficients, possibly given as arithmetic circuits and/or with binary exponents) is polynomial-time equivalent over $\mathbb{R}$ to a conjunction
$$\exists y_1 \cdots \exists y_\nu \bigwedge_{i=1}^m f_i(y_1, \dots, y_\nu) = 0, \tag{1}$$
where each $f_i$ has total degree at most $2$, contains $l_i \in \{1, 2, 3\}$ monomials, and has integer coefficients of total bit-length polynomial in the input size. Over $\mathbb{Q}$, the same reduction applies to every Boolean combination of polynomial equations and disequations $=, \neq$.

*Proof.* First push all negations in $\varphi$ down to atomic formulas via De Morgan's laws ($\neg(p = 0) \mapsto p \neq 0$, $\neg(p \ge 0) \mapsto -p > 0$, $\neg(p > 0) \mapsto -p \ge 0$), yielding a negation-free Boolean formula over atomic comparisons. Next flatten each polynomial (or arithmetic circuit) into total defining equations of the form $z - x - y = 0$, $z - x + y = 0$, $z - x y = 0$, or $z - c = 0$ ($c \in \mathbb{Z}$), each of degree $\le 2$ with at most $3$ monomials; any binary exponent $x^E$ is expanded by repeated squaring in $O(\log E)$ equations $s_0 - x = 0$, $s_{r+1} - s_r^2 = 0$, and multiplications. Notice that these arithmetic defining equations are total (always uniquely satisfiable for any choice of $x_1, \dots, x_d$).

Now apply monotone Tseitin arithmetization: for each subformula $\psi$, introduce a fresh Boolean variable $b_\psi$ constrained by $b_\psi^2 - b_\psi = 0$ (so $b_\psi \in \{0, 1\}$), add $b_\varphi - 1 = 0$ for the root formula $\varphi$, and add:
- **Atom $z = 0$:** $b_\psi z = 0$.
- **Atom $z \neq 0$:** fresh $u_\psi$, constraint $b_\psi (u_\psi z - 1) = 0$, flattened as $t_\psi - u_\psi z + 1 = 0$ and $b_\psi t_\psi = 0$.
- **Atom $z \ge 0$ (over $\mathbb{R}$):** fresh $u_\psi$, constraint $b_\psi (z - u_\psi^2) = 0$, flattened as $s_\psi - u_\psi^2 = 0$, $t_\psi - z + s_\psi = 0$, and $b_\psi t_\psi = 0$.
- **Atom $z > 0$ (over $\mathbb{R}$):** fresh $u_\psi, s_\psi, t_\psi$, constraints $s_\psi - u_\psi^2 = 0$, $t_\psi - z s_\psi + 1 = 0$, and $b_\psi t_\psi = 0$.
- **Conjunction $\psi = \psi_1 \wedge \psi_2$:** $b_\psi - b_\psi b_{\psi_1} = 0$ and $b_\psi - b_\psi b_{\psi_2} = 0$.
- **Disjunction $\psi = \psi_1 \vee \psi_2$:** fresh $p_\psi, q_\psi, d_\psi$, constraints $p_\psi + b_{\psi_1} - 1 = 0$, $q_\psi + b_{\psi_2} - 1 = 0$, $d_\psi - p_\psi q_\psi = 0$, and $b_\psi d_\psi = 0$.

Every emitted equation has degree $\le 2$ and at most $3$ monomials.

If $\varphi(x)$ holds in $\mathbb{F}$, evaluate all arithmetic nodes, set $b_\psi = 1$ iff $\psi(x)$ holds, pick a witnessing $u_\psi$ for each true atom ($1/z$, $\sqrt{z}$, or $1/\sqrt{z}$, respectively) and set $u_\psi = 0$ for each false atom (where $b_\psi = 0$ makes $b_\psi t_\psi = 0$ vacuous and all helper equations are total), and evaluate $p_\psi, q_\psi, d_\psi$ directly; then every equation holds and $b_\varphi = 1$. Conversely, if (1) holds in $\mathbb{F}$, structural induction shows $b_\psi = 1 \implies \psi(x)$: for $z \neq 0$, $u_\psi z = 1$ forces $z \neq 0$; for $z \ge 0$, $z = u_\psi^2 \ge 0$; for $z > 0$, $z u_\psi^2 = 1$ forces $u_\psi \neq 0$ and $z = 1/u_\psi^2 > 0$; for $\wedge$, $b_\psi = 1$ forces $b_{\psi_1} = b_{\psi_2} = 1$; for $\vee$, $b_\psi = 1$ forces $(1 - b_{\psi_1})(1 - b_{\psi_2}) = 0$, so $b_{\psi_1} = 1$ or $b_{\psi_2} = 1$ since $\mathbb{F}$ is an integral domain and $b_{\psi_1}, b_{\psi_2} \in \{0, 1\}$. Since $b_\varphi = 1$, $\varphi(x)$ holds. $\square$

### 4.2 Rank-$1$ Hankel-Fragment Reduction (Self-Contained)

Fix a system (1) of the form
$$f_i(y_1, \dots, y_\nu) = \sum_{j=1}^{l_i} c_{i,j} \prod_{r=1}^\nu y_r^{k_{i,j,r}} = 0 \qquad (i \in [m])$$
with $l_i \in \{1, 2, 3\}$, $c_{i,j} \in \mathbb{Z}$, and $k_{i,j,r} \in \{0, 1, 2\}$ with $\sum_{r=1}^\nu k_{i,j,r} \le 2$.

Define the unary alphabet
$$\Sigma := \{s, t\} \cup \{\#_i : i \in [m]\} \cup \{\bar{c}_{i,j} : i \in [m],\, j \in [l_i]\} \cup \{\bar{y}_r : r \in [\nu]\},$$
and let $\Sigma' := \Sigma \mathbin{\dot{\cup}} \{\sigma_0\}$ be the ranked alphabet with $\mathrm{rk}(\sigma_0) = 0$ and $\mathrm{rk}(\sigma) = 1$ for all $\sigma \in \Sigma$. For any tuple $a = (a_1, \dots, a_\nu) \in \mathbb{F}^\nu$, define the $3$-state $\mathbb{F}$-MWA $\mathcal{A}_a = (3, \Sigma, \mu_a, \alpha, \gamma)$ (Figure 1(b) of `arXiv:1410.5352`) with $\alpha := (1, 0, 0)$, $\gamma := (0, 0, 1)^\top$, and
$$\mu_a(s) = \begin{pmatrix}0&1&0\\0&0&0\\0&0&0\end{pmatrix},\quad \mu_a(t) = \begin{pmatrix}0&0&0\\0&0&1\\0&0&0\end{pmatrix},\quad \mu_a(\#_i) = \begin{pmatrix}1&1&0\\0&0&1\\0&0&1\end{pmatrix},$$
$$\mu_a(\bar{c}_{i,j}) = \begin{pmatrix}1&0&0\\0&c_{i,j}&0\\0&0&1\end{pmatrix},\quad \mu_a(\bar{y}_r) = \begin{pmatrix}1&0&0\\0&a_r&0\\0&0&1\end{pmatrix}.$$

Let $X := \{\varepsilon, s, st\}$ and $Y := \{st, t, \varepsilon\}$ (in these fixed orders). Let $H^{(a)}$ be the Hankel matrix of $\|\mathcal{A}_a\|$, i.e., $H^{(a)}_{u,v} = \alpha \mu_a(u) \mu_a(v) \gamma$. Direct computation yields:
- $\alpha \mu_a(\varepsilon) = (1, 0, 0)$, $\alpha \mu_a(s) = (0, 1, 0)$, $\alpha \mu_a(st) = (0, 0, 1)$;
- $\mu_a(st) \gamma = (1, 0, 0)^\top$, $\mu_a(t) \gamma = (0, 1, 0)^\top$, $\mu_a(\varepsilon) \gamma = (0, 0, 1)^\top$.

Consequently, $H^{(a)}_{X,Y} = I_3$, and for every $\sigma \in \Sigma$, $H^{(a)}_{X\sigma, Y} = \mu_a(\sigma)$. In particular, every entry $H^{(a)}_{u,v}$ with $u \in X \cup X\Sigma$ and $v \in Y$ is independent of $a = (a_1, \dots, a_\nu)$, *except* for the $\nu$ entries $(s\bar{y}_r, t)$ ($r \in [\nu]$), which equal $a_r$. (Indeed, for $\sigma = \bar{y}_r$, the other two entries in row $s\bar{y}_r$ are $\mu_a(\bar{y}_r)_{2,1} = 0$ and $\mu_a(\bar{y}_r)_{2,3} = 0$, and rows $1$ and $3$ of $\mu_a(\bar{y}_r)$ are $(1, 0, 0)$ and $(0, 0, 1)$.)

For each $i \in [m]$, encode the polynomial $f_i$ by the word
$$w_i := \#_i b_{i,1} \#_i b_{i,2} \#_i \cdots \#_i b_{i,l_i} \#_i, \qquad b_{i,j} := \bar{c}_{i,j} \bar{y}_1^{k_{i,j,1}} \cdots \bar{y}_\nu^{k_{i,j,\nu}}.$$
Because $l_i \in \{1, 2, 3\}$ and $\sum_r k_{i,j,r} \le 2$, we have $|w_i| \le 4 l_i + 1 \le 13$.

Define the sample $S := S_1 \cup S_2 \subseteq T_{\Sigma'} \times \mathbb{Q}$ (via the unary-tree embedding $\tau$) by:
- $S_1 := \bigl\{\, (\tau(uv), H^{(0)}_{u,v}) : u \in X \cup X\Sigma,\; v \in Y,\; (u, v) \notin \{(s\bar{y}_r, t) : r \in [\nu]\} \,\bigr\}$;
- $S_2 := \bigl\{\, (\tau(w_i), 0) : i \in [m] \,\bigr\}$.

Notice that $S$ is well-defined and functionally consistent: all entries of $S_1$ agree with the single series $\|\mathcal{A}_0\|$, and no word $w_i$ occurs in $S_1$ (since $l_i \ge 1$ implies $w_i$ has length at least $3$, starts with $\#_i$, and ends with $\#_i$, whereas the only words in $S_1$ starting with $\#_i$ are $\#_i st$, $\#_i t$, and $\#_i$). Also $S$ has size polynomial in the size of (1): $|S_1| \le 3(3 + 3|\Sigma|)$ with tree heights $\le 5$, $|S_2| = m$ with tree heights $\le 13$, and the rational entries belong to $\{0, 1\} \cup \{c_{i,j}\}$.

**Proposition 6.** Over any field $\mathbb{F}$, there exists an $\mathbb{F}$-MTA of dimension at most $3$ over $\Sigma'$ consistent with $S$ if and only if system (1) has a solution in $\mathbb{F}^\nu$.

*Proof.* First compute $\|\mathcal{A}_a\|(\tau(w_i)) = \alpha \mu_a(w_i) \gamma$ for any $a \in \mathbb{F}^\nu$ and $i \in [m]$. Writing $m_{i,j} := c_{i,j} \prod_{r=1}^\nu a_r^{k_{i,j,r}}$, we have $\mu_a(b_{i,j}) = \mathrm{diag}(1, m_{i,j}, 1)$, so
$$\mu_a(\#_i) \mu_a(b_{i,j}) = \begin{pmatrix}1 & m_{i,j} & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 1\end{pmatrix}.$$
By induction on $p \in [l_i]$ (using $\bigl(\begin{smallmatrix}1 & A & C \\ 0 & 0 & 1 \\ 0 & 0 & 1\end{smallmatrix}\bigr)\bigl(\begin{smallmatrix}1 & B & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 1\end{smallmatrix}\bigr) = \bigl(\begin{smallmatrix}1 & B & A+C \\ 0 & 0 & 1 \\ 0 & 0 & 1\end{smallmatrix}\bigr)$),
$$\mu_a(\#_i b_{i,1} \#_i b_{i,2} \cdots \#_i b_{i,p}) = \begin{pmatrix}1 & m_{i,p} & \sum_{j=1}^{p-1} m_{i,j} \\ 0 & 0 & 1 \\ 0 & 0 & 1\end{pmatrix}.$$
Multiplying on the right by $\mu_a(\#_i) = \bigl(\begin{smallmatrix}1&1&0\\0&0&1\\0&0&1\end{smallmatrix}\bigr)$ gives $\bigl(\begin{smallmatrix}1 & 1 & \sum_{j=1}^{l_i} m_{i,j} \\ 0 & 0 & 1 \\ 0 & 0 & 1\end{smallmatrix}\bigr)$, so
$$\|\mathcal{A}_a\|(\tau(w_i)) = (1, 0, 0)\, \mu_a(w_i)\, (0, 0, 1)^\top = \sum_{j=1}^{l_i} m_{i,j} = f_i(a_1, \dots, a_\nu).$$

($\Leftarrow$) If $a \in \mathbb{F}^\nu$ solves (1), then the $3$-state $\mathbb{F}$-MTA corresponding to $\mathcal{A}_a$ matches $S_1$ (since $H^{(a)}_{u,v} = H^{(0)}_{u,v}$ for all $(u, v)$ in $S_1$) and satisfies $\|\mathcal{A}_a\|(\tau(w_i)) = f_i(a) = 0$ for all $i \in [m]$, matching $S_2$.

($\Rightarrow$) Conversely, let $\mathcal{A}' = (n', \Sigma', \mu', \gamma')$ be an $\mathbb{F}$-MTA with $n' \le 3$ consistent with $S$. Set $\alpha' := \mu'(\sigma_0) \in \mathbb{F}^{1 \times n'}$, so $\mathcal{A}'$ corresponds to the $n'$-state $\mathbb{F}$-MWA $(n', \Sigma, \mu', \alpha', \gamma')$. Let $P \in \mathbb{F}^{3 \times n'}$ have rows $\alpha' \mu'(u)$ ($u \in X$) and let $Q \in \mathbb{F}^{n' \times 3}$ have columns $\mu'(v) \gamma'$ ($v \in Y$). Because none of the $7$ distinct words in $X Y = \{st, t, \varepsilon, sst, s, stst, stt\}$ (where $st$ arises from $\varepsilon \cdot st$, $s \cdot t$, and $st \cdot \varepsilon$) equals $s\bar{y}_r t$, consistency with $S_1$ gives $P Q = H^{(0)}_{X,Y} = I_3$. Therefore $3 = \mathrm{rank}(I_3) \le n' \le 3$, forcing $n' = 3$ and $Q = P^{-1}$.

Conjugate $\mathcal{A}'$ by $P$ to obtain the equivalent $3$-state $\mathbb{F}$-MWA $\mathcal{A}'' = (3, \Sigma, \mu'', \alpha'', \gamma'')$ with $\alpha'' := \alpha' P^{-1}$, $\gamma'' := P \gamma'$, and $\mu''(\sigma) := P \mu'(\sigma) P^{-1}$ for $\sigma \in \Sigma$. (Equivalence holds because $\alpha'' \mu''(w) \gamma'' = \alpha' \mu'(w) \gamma'$ for all $w \in \Sigma^*$.) Then:
- Since $\varepsilon$ is the first element of $X$, $\alpha' = (1, 0, 0) P$, so $\alpha'' = (1, 0, 0) = \alpha$.
- Since $\varepsilon$ is the third element of $Y$, $\gamma' = Q (0, 0, 1)^\top = P^{-1}(0, 0, 1)^\top$, so $\gamma'' = (0, 0, 1)^\top = \gamma$.
- For every $\sigma \in \Sigma$, $\mu''(\sigma) = P \mu'(\sigma) Q$ has $(u, v)$-entry $\alpha' \mu'(u \sigma v) \gamma' = \|\mathcal{A}'\|(\tau(u \sigma v))$.

Define $a_r := \|\mathcal{A}'\|(\tau(s \bar{y}_r t)) \in \mathbb{F}$ for $r \in [\nu]$. By consistency with $S_1$, every entry of $\mu''(\sigma)$ other than $\mu''(\bar{y}_r)_{2,2} = a_r$ equals $H^{(0)}_{u\sigma, v} = \mu_a(\sigma)_{u,v}$, so $\mathcal{A}'' = \mathcal{A}_a$ identically. Finally, consistency with $S_2$ gives $f_i(a_1, \dots, a_\nu) = \|\mathcal{A}_a\|(\tau(w_i)) = \|\mathcal{A}'\|(\tau(w_i)) = 0$ for every $i \in [m]$. $\square$

---

## 5. Conclusion

- **Proof of Theorem 1.** Section 3 gives a polynomial-time many-one reduction from unbounded-rank $\mathbb{R}$-MTA minimal consistency to $\exists\mathbb{R}$ (and hence places the problem in $\mathsf{PSPACE}$ via [Canny 1988; Renegar 1992]). Lemma 5 and Proposition 6 (with $\mathbb{F} = \mathbb{R}$ and fixed bound $n = 3$) give a polynomial-time many-one reduction from $\exists\mathbb{R}$ to minimal consistency for $\mathbb{R}$-MTAs of rank $1$. Thus the problem is $\exists\mathbb{R}$-complete for every maximum rank bound (bounded or unbounded).
- **Proof of Corollary 2.** Since $\mathbb{Q}$ is formally real, Section 3 reduces unbounded-rank $\mathbb{Q}$-MTA minimal consistency to $\exists\mathbb{Q}$ in polynomial time; Lemma 5 and Proposition 6 (with $\mathbb{F} = \mathbb{Q}$) give the converse polynomial-time reduction (extending `Theorem \ref{thm-min-consis}` of `arXiv:1410.5352` from word automata and fixed-rank tree automata to unbounded-rank tree automata). $\square$

---

## 6. Verification

Exact zero-float mechanical verification is implemented in [verify.py](verify.py) (all rational arithmetic via `fractions.Fraction`, quadratic extensions via exact `(p, q)` pairs, AST-checked free of floats and floating-point division). Running `.venv/bin/python targets/kiefer-lmcs13-1-16-mta-min-consist/verify.py` verifies:

1. **Preprocessing and edge cases** (`n = 0`, `S = ∅`, matching/conflicting duplicate trees, unused symbols with huge binary-encoded rank `rk = 2^1000`, nullary-only alphabets, basis realization for `n >= N`, zero-padding equivalence `n' < n -> n`).
2. **Gram-Matrix Equivalence Lemma** over exact `Fraction` up to `n = 3, k = 6` (`n^k = 729`), covering full-rank, singular, zero, duplicate, linearly dependent, and infeasible systems, factored inner-product identity, and explicit reconstruction `μ(σ) = U_σ^⊤ M_σ`.
3. **Formal-reality necessity controls** over `ℚ(i)` and `𝔽_5`, where plain-transpose `U U^⊤` fails.
4. **Degree-$\le 2$ polynomial-size `∃ℝ` encoder** auditing exact variable/term bounds across ranks `0..12` (including binary `n = 2^200` and unused `rk = 2^1000`) plus Horner binary integer-constant encoding.
5. **End-to-end `Z3` solving** of encoded `∃ℝ` sentences (rank-3 and rank-4 `n = 1` vs `n = 2` separations, rank-4 `n = 1` product instance, duplicate-child/linearly-dependent `n = 2` instance, and an irrational `x^2 = 2` instance).
6. **Self-contained `∃ℝ`-hardness reduction** verifying `H_{X,Y} = I_3`, zero collisions in `S_1`, `S_1`/`S_2` disjointness, `a`-independence of `S_1`, basis-change recovery under an explicit fixed invertible `P ∈ GL_3(ℚ)` (`L945`), monotone Tseitin flattening (exercising `=`, `!=`, `>`, `∧`, `∨`; `>=` and `¬` are proved in Lemma 5) with degree `<= 2`, `l_i <= 3`, `|w_i| <= 13`, exact `ℚ(√2)` evaluation on `x^2 - 2 = 0 ∧ x^2 - 1 > 0` (`eqs_t2`, real-satisfiable, rationally unsatisfiable), and `Z3` checks on `x^2 - 2 = 0 ∧ x > 0` (`eqs_t`, `SAT`), `eqs_t2` (`SAT`), `x^2 + 1 = 0` (`UNSAT`), and `(x = 1 ∨ x = 2) ∧ (x != 1)` with `x = 1` (`UNSAT`) and `x = 2` (`SAT`).

---

## References

- **Kiefer, Marušić, Worrell (2017).** S. Kiefer, I. Marušić, and J. Worrell, *"Minimisation of Multiplicity Tree Automata"*, *Logical Methods in Computer Science* **13**(1:16):1–25, 2017 (`arXiv:1410.5352`, DOI `10.23638/lmcs-13(1:16)2017`). Preliminary version in *FoSSaCS 2015*, LNCS, pp. 297–311 (DOI `10.1007/978-3-662-46678-0_19`).
- **Canny (1988).** J. Canny, *"Some algebraic and geometric computations in PSPACE"*, *Proceedings of the 20th Annual ACM Symposium on Theory of Computing (STOC)*, pp. 460–469, 1988 (DOI `10.1145/62212.62257`).
- **Renegar (1992).** J. Renegar, *"On the computational complexity and geometry of the first-order theory of the reals. Part I: Introduction. Preliminaries. The geometry of semi-algebraic sets. The decision problem for the existential theory of the reals"*, *Journal of Symbolic Computation* **13**(3):255–299, 1992 (DOI `10.1016/s0747-7171(10)80003-3`).
- **Schaefer–Štefankovič (2017).** M. Schaefer and D. Štefankovič, *"Fixed Points, Nash Equilibria, and the Existential Theory of the Reals"*, *Theory of Computing Systems* **60**(2):172–193, 2017 (online Nov. 2015, DOI `10.1007/s00224-015-9662-0`).
