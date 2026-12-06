# Resolution of the Hereditary-Son $c$-Reducibility Questions (`arXiv:1210.7641v1`)

- **Target:** `de-rugy-altherre-1210.7641-hereditary-son`
- **Primary source:** Nicolas de Rugy-Altherre, *"A Dichotomy Theorem for Homomorphism Polynomials"*, `arXiv:1210.7641v1` (`cs.CC`, 29 Oct 2012), source file `2012_Arxiv_A_Dichotomy_Theorem_for_Homomorphism_Polynomials.tex`, §2 (ll. 102–118), §3 (ll. 172–209), §5.1 (*Hereditary polynomials*, ll. 271–325), and *Perspectives* (ll. 482–486).
- **Verdict:** **BOTH directions are FALSE** — unconditionally (with exponential $2^{\Omega(n)}$ oracle circuit lower bounds) over every finite field $\mathbb{F}_q$ (including $\mathbb{F}_2$, the exact motivating setting of l. 485) and over $\mathbb{Q}$ against all bounded-bit $c$-reductions (even up to $2^{\lfloor n/12\rfloor}$-bit rational constants); and for explicit $\mathrm{VNP}$ families over every infinite field $\mathbb{K}$ (including $\mathbb{Q}, \mathbb{R}, \mathbb{C}, \overline{\mathbb{F}_p}$) with arbitrary non-uniform constants, **both directions are logically equivalent to $\mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$** (hence refuted under $\mathrm{VP}_{\mathbb{K}} \neq \mathrm{VNP}_{\mathbb{K}}$ by explicit $\mathrm{VNP}_{\mathbb{K}}$-complete vs. $\mathrm{VP}_{\mathbb{K}}$ counterexamples, including Kirchhoff's spanning-tree vs. forest polynomial).
- **Label:** *written proof, with exact zero-float, zero-`/` mechanical verification of all algebraic identities, matrix-rank lemmas, exact $\mathbb{F}_2$ and $\mathbb{Z}[\zeta_3]$ Fourier checks, $p$-projections, and non-asymptotic threshold bounds (`verify.py`); not peer-reviewed*.

---

## 1. Exact Primary-Source Definitions and Questions

We quote the exact definitions from `arXiv:1210.7641v1` (`2012_Arxiv_A_Dichotomy_Theorem_for_Homomorphism_Polynomials.tex`):

1. **Arithmetic circuits, $p$-families, $\mathrm{VP}$, $\mathrm{VNP}$, and $c$-reductions (§2, ll. 102–118):**
   - Over a field $\mathbb{K}$, an *arithmetic circuit* is a directed acyclic graph with indegree-$0$ input gates labeled by variables or constants from $\mathbb{K}$, indegree-$2$ computation gates labeled by $+$ or $\times$, and one output sink; $L_{\mathbb{K}}(f)$ (written $L(f)$) is the minimal number of computation gates computing the formal polynomial $f \in \mathbb{K}[x_1,\dots,x_m]$.
   - A *$p$-family* is a sequence $(f_n)_{n \ge 1}$ of polynomials over $\mathbb{K}$ whose number of variables and total degree are polynomially bounded in $n$.
   - $\mathrm{VP}_{\mathbb{K}}$ is the class of $p$-families with $L_{\mathbb{K}}(f_n) \le \mathrm{poly}(n)$.
   - $\mathrm{VNP}_{\mathbb{K}}$ is the class of $p$-families $(f_n)$ for which there exist $(q_n) \in \mathrm{VP}_{\mathbb{K}}$ and a polynomial $m(n)$ such that $f_n(\bar x) = \sum_{\bar\epsilon \in \{0,1\}^{m(n)}} q_n(\bar x, \bar\epsilon)$.
   - $\mathrm{VAC}_0$ (l. 110) is the class of $p$-families computed by polynomial-size constant-depth unbounded-fan-in arithmetic circuits; $\mathrm{VBP}_{\mathbb{K}} \subseteq \mathrm{VP}_{\mathbb{K}}$ is the class of $p$-families computed by polynomial-size algebraic branching programs (equivalently skew circuits / determinants).
   - A polynomial $f$ is a *projection* of $g$ ($f \le_p g$) if $f(\bar x) = g(\bar a)$ with each $a_i \in \mathbb{K} \cup \{x_1,\dots,x_m\}$; $(f_n) \le_p (g_n)$ if $f_n \le_p g_{p(n)}$ for some polynomially bounded $p(n)$.
   - For oracle complexity (l. 115, Bürgisser [2000, Definition 5.14]): $L_{\mathbb{K}}^g(f)$ is the minimum number of computation gates ($+$, $\times$) and oracle gates evaluating $g$ on previously computed polynomials sufficient to compute $f$ from variables and constants in $\mathbb{K}$. A $p$-family $(f_n)$ *$c$-reduces* to $(g_n)$, written $(f_n) \le_c (g_n)$, if there exists a polynomially bounded function $p(n)$ such that $L_{\mathbb{K}}^{g_{p(n)}}(f_n)$ is polynomially bounded in $n$. Note that $\mathrm{VP}_{\mathbb{K}}$ is closed under $\le_c$: if $(a_n) \le_c (b_n)$ with $L^{b_{p(n)}}(a_n) \le q(n)$ and $L(b_m) \le r(m)$, replacing each oracle gate by a circuit for $b_{p(n)}$ yields $L(a_n) \le q(n)(r(p(n)) + 1) = \mathrm{poly}(n)$.

2. **Hereditary polynomials, pure polynomials, and hereditary sons (§5.1, ll. 274–288):**
   Let $g$ be a multilinear polynomial with $\{0,1\}$ coefficients.
   - $g$ is *hereditary* if whenever $\prod_{i \in I} x_i$ is a monomial of $g$ and $J \subseteq I$, then $\prod_{j \in J} x_j$ is also a monomial of $g$.
   - The *son* $\downarrow g$ is the smallest hereditary polynomial containing $g$ (the $\{0,1\}$-multilinear sum of all sub-monomials of monomials of $g$).
   - $g$ is *pure* if no two distinct monomials of $g$ have comparable variable-support sets (their supports form an antichain).

3. **Open Questions (*Perspectives*, ll. 483–486):**
   After proving $(g_n) \le_c (\downarrow g_n)$ for *homogeneous* multilinear $\{0,1\}$ $p$-families (§5.1, Lemma 4, ll. 279–286, via Vandermonde interpolation Lemma 2, ll. 172–209), de Rugy-Altherre states:
   > **Question 1 (Forward direction, l. 483):** *"We have left open in section~\ref{hereditarity} the question of whether a pure multilinear polynomial is always reducible to its son, though we have shown the reduction for homogeneous polynomials and in the special case of homomorphism polynomials."* That is: does every pure multilinear $\{0,1\}$ $p$-family $(g_n)$ satisfy $(g_n) \le_c (\downarrow g_n)$?
   >
   > **Question 2 (Converse direction, l. 485):** *"The opposite question, namely whether the son of a polynomial always reduces to it, is also quite interesting. For instance, $\mathrm{per}$ is in $\mathrm{VP}$ in characteristic $2$. The same result for $\mathrm{per}^*$ was implicitly solved in [Valiant 2001]. A reduction from $\downarrow f$ to $f$ in the general case would provide another proof of this result and extend our understanding of these polynomials."* That is: does every (pure) multilinear $\{0,1\}$ $p$-family $(f_n)$ satisfy $(\downarrow f_n) \le_c (f_n)$?

---

## 2. Summary of Main Results

Because `arXiv:1210.7641v1` defines $p$-families without requiring membership in $\mathrm{VNP}$ (l. 106, l. 279) while its applications live inside $\mathrm{VNP}$, we resolve **both** the literal unrestricted $p$-family questions and the $\mathrm{VNP}$-restricted questions across all fields:

| Theorem | Field / Model | Direction 1: $(g_n) \le_c (\downarrow g_n)$ (pure $g_n$) | Direction 2: $(\downarrow f_n) \le_c (f_n)$ (homog. pure $f_n$) | Assumption |
|---|---|---|---|---|
| **Theorem 1** | Every finite field $\mathbb{F}_q$ (incl. $\mathbb{F}_2$) | **FALSE** ($2^{\Omega(n)}$ oracle lower bound) | **FALSE** ($2^{\Omega(n)}$ oracle lower bound) | **UNCONDITIONAL** |
| **Theorem 2** | $\mathbb{Q}$ with bounded-bit constants ($\le 2^{\lfloor n/12\rfloor}$-bit denoms., incl. all poly-bit / uniform / $\mathbb{Z}$-constant $c$-reductions) | **FALSE** ($2^{\Omega(n)}$ oracle lower bound) | **FALSE** ($2^{\Omega(n)}$ oracle lower bound) | **UNCONDITIONAL** |
| **Theorem 3** | Every infinite field $\mathbb{K}$ (all char., incl. $\mathbb{Q}, \mathbb{R}, \mathbb{C}, \overline{\mathbb{F}_p}$), arbitrary constants, $\mathrm{VNP}$ families | **Explicit pure $g_n \in \mathrm{VNP}_{\mathbb{K}}$ is $\mathrm{VNP}_{\mathbb{K}}$-complete while $\downarrow g_n \in \mathrm{VBP}_{\mathbb{K}} \subseteq \mathrm{VP}_{\mathbb{K}}$**; universal truth $\iff \mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$ | — | **Exact equivalence with $\mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$** |
| **Theorem 4** | Every infinite field $\mathbb{K}$ (Part (a): all char.; Part (b): $\mathrm{char}(\mathbb{K}) \neq 2$), arbitrary constants, $\mathrm{VNP}$ families | — | **Part (a):** explicit $\binom{n}{2}$-monomial $f_n^{(4a)} \in \mathrm{VAC}_0$ with $\downarrow f_n^{(4a)}$ $\mathrm{VNP}_{\mathbb{K}}$-complete. **Part (b):** Kirchhoff spanning trees $T_n \in \mathrm{VBP}_{\mathbb{K}}$ with forest son $\downarrow T_n$ $\mathrm{VNP}_{\mathbb{K}}$-complete. Universal truth $\iff \mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$ | **Exact equivalence with $\mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$** |

**What is NOT established:** For arbitrary non-$\mathrm{VNP}$ $p$-families over an infinite field $\mathbb{K}$ (e.g., $\mathbb{Q}$ or $\mathbb{C}$) when oracle circuits are allowed arbitrary *unbounded-bit* (or arbitrary complex) constants that may depend non-uniformly on $n$, an unconditional separation without $\mathrm{VP}_{\mathbb{K}} \neq \mathrm{VNP}_{\mathbb{K}}$ remains open (for $\mathrm{VNP}$ families, Theorems 3 and 4 prove that an unconditional separation is equivalent to proving $\mathrm{VP}_{\mathbb{K}} \neq \mathrm{VNP}_{\mathbb{K}}$).

---

## 3. Core Structural Lemmas

### Lemma 1 (Universal Pure-Son Duality)
Let $n \ge 1$, let $X_n = \{x_1,\dots,x_n, y_1,\dots,y_n\}$, and let $z_1, z_2$ be two fresh variables (so $M := 2n + 2$ variables in total). Define the homogeneous degree-$n$ multilinear $\{0,1\}$-polynomial
$$P_n(\mathbf{x}, \mathbf{y}) := \prod_{i=1}^n (x_i + y_i) = \sum_{I \subseteq [n]} \left(\prod_{i \in I} x_i\right)\left(\prod_{i \notin I} y_i\right).$$
Let $\mathcal{M}_n := \binom{X_n}{n}$ be the set of $n$-element subsets of $X_n$ ($|\mathcal{M}_n| = \binom{2n}{n}$). For any homogeneous degree-$n$ multilinear $\{0,1\}$-polynomial $h(\mathbf{x}, \mathbf{y}) = \sum_{S \in \mathcal{M}_n} h_S (\mathbf{x}, \mathbf{y})^S$ ($h_S \in \{0,1\}$), define:
$$f_h(\mathbf{x}, \mathbf{y}, z_1, z_2) := z_1 P_n(\mathbf{x}, \mathbf{y}) + z_2 h(\mathbf{x}, \mathbf{y}),$$
$$\partial f_h := \mathrm{HC}_n(\downarrow f_h) \quad \text{(degree-}n\text{ homogeneous part of } \downarrow f_h\text{)},$$
$$g_h(\mathbf{x}, \mathbf{y}, z_1, z_2) := f_h(\mathbf{x}, \mathbf{y}, z_1, z_2) + \big(e_n(\mathbf{x}, \mathbf{y}, z_1, z_2) - \partial f_h(\mathbf{x}, \mathbf{y}, z_1, z_2)\big),$$
where $e_j$ denotes the elementary symmetric polynomial of degree $j$ in all $M = 2n + 2$ variables. Then as exact identities in $\mathbb{Z}[\mathbf{x}, \mathbf{y}, z_1, z_2]$ (and hence over every field $\mathbb{K}$):
1. $f_h$ is homogeneous of degree $n + 1$, multilinear, with $\{0,1\}$ coefficients, hence **pure**.
2. $g_h$ is multilinear, has $\{0,1\}$ coefficients, and is **pure**.
3. The hereditary son of $g_h$ is
   $$(\downarrow g_h)(\mathbf{x}, \mathbf{y}, z_1, z_2) = f_h(\mathbf{x}, \mathbf{y}, z_1, z_2) + \sum_{j = 0}^{n} e_j(\mathbf{x}, \mathbf{y}, z_1, z_2).$$
4. Setting $z_1 = z_2 = 0$, the coefficient-wise Hadamard product $(P_n \odot h)(\mathbf{x}, \mathbf{y}) := \sum_{S \in \mathrm{supp}(P_n)} h_S (\mathbf{x}, \mathbf{y})^S$ satisfies
   $$\partial f_h(\mathbf{x}, \mathbf{y}, 0, 0) = P_n(\mathbf{x}, \mathbf{y}) + h(\mathbf{x}, \mathbf{y}) - (P_n \odot h)(\mathbf{x}, \mathbf{y}),$$
   $$g_h(\mathbf{x}, \mathbf{y}, 0, 0) = e_n(\mathbf{x}, \mathbf{y}) - P_n(\mathbf{x}, \mathbf{y}) - h(\mathbf{x}, \mathbf{y}) + (P_n \odot h)(\mathbf{x}, \mathbf{y}).$$

**Proof.**
1. Every monomial of $z_1 P_n$ contains $z_1$ and not $z_2$, while every monomial of $z_2 h$ contains $z_2$ and not $z_1$, so their supports are disjoint. Both are homogeneous of degree $n + 1$, multilinear, and $\{0,1\}$-valued; hence $f_h$ is homogeneous of degree $n + 1$, multilinear, $\{0,1\}$-valued, and therefore pure.
2. Since $\mathrm{supp}(\partial f_h) \subseteq \binom{X_n \cup \{z_1, z_2\}}{n} = \mathrm{supp}(e_n)$, the difference $e_n - \partial f_h$ is a homogeneous degree-$n$ multilinear $\{0,1\}$-polynomial whose support is $\binom{X_n \cup \{z_1, z_2\}}{n} \setminus \mathrm{supp}(\partial f_h)$. Adding $f_h$ (degree $n + 1$) produces no degree collision, so $g_h$ is multilinear with $\{0,1\}$ coefficients. To verify purity: distinct monomials of the same degree ($n$ or $n+1$) are incomparable, no degree-$(n+1)$ monomial can divide a degree-$n$ monomial, and a degree-$n$ monomial $S$ divides some degree-$(n+1)$ monomial of $f_h$ if and only if $S \in \mathrm{supp}(\partial f_h)$, which is precisely excluded from $e_n - \partial f_h$. Thus $g_h$ is pure.
3. No monomial of $g_h$ has degree $> n + 1$, and its degree-$(n+1)$ monomials are precisely $\mathrm{supp}(f_h)$, so $\mathrm{HC}_{n+1}(\downarrow g_h) = f_h$. For any $n$-subset $S \subseteq X_n \cup \{z_1, z_2\}$, either $S \in \mathrm{supp}(\partial f_h)$ (so $S \subsetneq U$ for some $U \in \mathrm{supp}(f_h) \subseteq \mathrm{supp}(g_h)$) or $S \in \mathrm{supp}(e_n - \partial f_h) \subseteq \mathrm{supp}(g_h)$; in both cases $S \in \mathrm{supp}(\downarrow g_h)$, so $\mathrm{HC}_n(\downarrow g_h) = e_n$. Finally, for every $j \le n - 1$, since $j < n < 2n + 2$, every $j$-subset extends to an $n$-subset in $\mathrm{supp}(\downarrow g_h)$, so by hereditarity $\mathrm{HC}_j(\downarrow g_h) = e_j$. Summing over $0 \le j \le n + 1$ proves (3).
4. Every monomial of $f_h$ contains exactly one variable from $\{z_1, z_2\}$ and $n$ variables from $X_n$. Hence a $z$-free degree-$n$ monomial $(\mathbf{x}, \mathbf{y})^S$ ($S \in \mathcal{M}_n$) lies in $\mathrm{supp}(\partial f_h(\mathbf{x}, \mathbf{y}, 0, 0))$ if and only if either $S \cup \{z_1\} \in \mathrm{supp}(f_h)$ (i.e., $S \in \mathrm{supp}(P_n)$) or $S \cup \{z_2\} \in \mathrm{supp}(f_h)$ (i.e., $S \in \mathrm{supp}(h)$). By inclusion-exclusion on indicator functions $\mathbf{1}_{A \cup B} = \mathbf{1}_A + \mathbf{1}_B - \mathbf{1}_{A \cap B}$, we obtain $\partial f_h(\mathbf{x}, \mathbf{y}, 0, 0) = P_n + h - (P_n \odot h)$ in $\mathbb{Z}[\mathbf{x}, \mathbf{y}]$. Substituting $z_1 = z_2 = 0$ into $g_h = f_h + e_n - \partial f_h$ (using $f_h(\mathbf{x}, \mathbf{y}, 0, 0) = 0$ and $e_n(\mathbf{x}, \mathbf{y}, 0, 0) = e_n(\mathbf{x}, \mathbf{y})$) yields the second identity. $\square$

---

### Matrix-Rank Machinery for Oracle Lower Bounds

Fix $n \ge 2$ and an integer $m$ with $1 \le m < n$, and set $r := 2^m$. For any polynomial $Q(\mathbf{z}, \mathbf{w}) \in \mathbb{F}[z_1,\dots,z_n, w_1,\dots,w_n]$ over any field $\mathbb{F}$ that is homogeneous of degree $n$ and multilinear, let $M(Q)$ be the $2^n \times 2^n$ matrix over $\mathbb{F}$ whose rows are indexed by $I \subseteq [n]$ and columns by $J \subseteq [n]$, with entry $M(Q)_{I, J} := [z^I w^J] Q(\mathbf{z}, \mathbf{w})$ (which is $0$ whenever $|I| + |J| \neq n$).

For each $b = (b_1,\dots,b_m) \in \{0,1\}^m$, define the test point $\mathbf{p}^{(b)} = (x^{(b)}, y^{(b)}) \in \{0,1\}^{2n}$ by:
- for $1 \le i \le m$: $(x_i^{(b)}, y_i^{(b)}) := (1, 0)$ if $b_i = 1$, and $(0, 1)$ if $b_i = 0$;
- for $m + 1 \le i \le n$: $(x_i^{(b)}, y_i^{(b)}) := (1, 1)$.

Define the corresponding degree-$n$ multilinear polynomial
$$R_b(\mathbf{z}, \mathbf{w}) := \left(\prod_{i=1}^m \big(b_i z_i + (1 - b_i) w_i\big)\right) \cdot \left(\prod_{i=m+1}^n (z_i + w_i)\right).$$
Observe that $(P_n \odot h)(\mathbf{p}^{(b)}) = \sum_{I, J} M(R_b)_{I, J} \, h_{I, J}$, where $h_{I, J} \in \{0,1\}$ is the coefficient of $x^I y^J$ in $h$.

### Lemma 2 (Rank Lower Bound for Disjoint-Slice Combinations)
For every field $\mathbb{F}$ and every nonzero vector $v = (v_b)_{b \in \{0,1\}^m} \in \mathbb{F}^r \setminus \{\mathbf{0}\}$,
$$\mathrm{rank}_{\mathbb{F}}\!\left(M\!\left(\sum_{b \in \{0,1\}^m} v_b R_b\right)\right) \ge 2^{n - m} = \frac{2^n}{r}.$$

**Proof.** Pick $b^* \in \{0,1\}^m$ with $v_{b^*} \neq 0$, and let $I_0 := \{i \in [m] : b^*_i = 1\}$. Consider the $2^{n-m} \times 2^{n-m}$ submatrix of $M(\sum_b v_b R_b)$ indexed by rows $I = I_0 \cup A$ ($A \subseteq \{m+1,\dots,n\}$) and columns $J = ([m] \setminus I_0) \cup B$ ($B \subseteq \{m+1,\dots,n\}$). For every $b \neq b^*$, every monomial $z^I w^J$ in $R_b$ has $I \cap [m] = \{i \in [m] : b_i = 1\} \neq I_0$, so $R_b$ contributes $0$ to this submatrix. For $b = b^*$, the $(I_0 \cup A, ([m]\setminus I_0) \cup B)$ entry equals $v_{b^*} \neq 0$ if $B = \{m+1,\dots,n\} \setminus A$ and $0$ otherwise. Thus this submatrix is $v_{b^*}$ times a $2^{n-m} \times 2^{n-m}$ permutation matrix, which has rank $2^{n-m}$. $\square$

### Lemma 3 (Rank Upper Bound for Evaluation Functionals)
For every field $\mathbb{F}$ and every point $\mathbf{w} = (\alpha_1,\dots,\alpha_n, \beta_1,\dots,\beta_n) \in \mathbb{F}^{2n}$, define the evaluation polynomial
$$E_{\mathbf{w}}(\mathbf{z}, \mathbf{w}_{\mathrm{var}}) := \sum_{\substack{I, J \subseteq [n] \\ |I| + |J| = n}} \left(\prod_{i \in I} \alpha_i \prod_{j \in J} \beta_j\right) z^I w_{\mathrm{var}}^J.$$
Then $\mathrm{rank}_{\mathbb{F}}\big(M(E_{\mathbf{w}})\big) \le n + 1$.

**Proof.** Grouping by $d = |I| \in \{0, 1, \dots, n\}$ yields the exact identity
$$E_{\mathbf{w}}(\mathbf{z}, \mathbf{w}_{\mathrm{var}}) = \sum_{d = 0}^{n} e_d(\alpha_1 z_1,\dots,\alpha_n z_n) \cdot e_{n-d}(\beta_1 w_{\mathrm{var},1},\dots,\beta_n w_{\mathrm{var},n}).$$
Each of the $n + 1$ summands is a product of a polynomial solely in $\mathbf{z}$ and a polynomial solely in $\mathbf{w}_{\mathrm{var}}$, so its coefficient matrix $M(\cdot)$ has rank at most $1$. By subadditivity of matrix rank, $\mathrm{rank}_{\mathbb{F}}(M(E_{\mathbf{w}})) \le n + 1$. $\square$

### Lemma 4 (Unified Adaptive-Oracle Fourier Bound)
Let $p$ be a prime, let $E \ge 1$, and let $\mathbb{F}_Q$ ($Q = p^E$) be the finite field of order $Q$. Let $n \ge 2$, $1 \le m < n$, $r = 2^m$, and define $\Gamma : \{0,1\}^{\mathcal{M}_n} \to \mathbb{F}_p^r$ by
$$\Gamma_b(h) := (P_n \odot h)(\mathbf{p}^{(b)}) - h(\mathbf{p}^{(b)}) \pmod{p} \qquad (b \in \{0,1\}^m).$$
Let $\mathcal{A}$ be any deterministic adaptive procedure that, given oracle access to $h : \mathbb{F}_Q^{2n} \to \mathbb{F}_Q$ (for $h \in \{0,1\}^{\mathcal{M}_n}$ viewed over $\mathbb{F}_Q$), makes at most $K$ adaptive queries to $h$ and outputs a vector $\mathcal{A}(h) \in \mathbb{F}_Q^r$. Define
$$R_* := \frac{2^n}{r} - (K E + r)(n + 1).$$
If $R_* > 0$, then for $h$ drawn uniformly at random from $\{0,1\}^{\mathcal{M}_n}$:
$$\Pr_{h \sim \mathrm{Unif}(\{0,1\}^{\mathcal{M}_n})}\Big[\mathcal{A}(h) = \Gamma(h)\Big] \le p^{-r} + Q^K \cdot 2^{-2 R_* / p^2},$$
where the second term is identically $0$ when $p = 2$.

**Proof.** Without loss of generality, pad $\mathcal{A}$ with dummy queries $h(\mathbf{0})$ so it makes exactly $K$ queries. For each transcript $\tau = (\tau_1,\dots,\tau_K) \in \mathbb{F}_Q^K$, determinism of $\mathcal{A}$ fixes the sequence of query points $\mathbf{w}^{(1)}(\tau), \dots, \mathbf{w}^{(K)}(\tau) \in \mathbb{F}_Q^{2n}$ and the output vector $\mathbf{y}(\tau) \in \mathbb{F}_Q^r$. Define $\Lambda_\tau(h) := \big(h(\mathbf{w}^{(1)}(\tau)), \dots, h(\mathbf{w}^{(K)}(\tau))\big) \in \mathbb{F}_Q^K$. By induction on query index $j = 1, \dots, K$, the actual transcript $\tau(h)$ of $\mathcal{A}^h$ equals $\tau$ if and only if $\Lambda_\tau(h) = \tau$.

Hence
$$\Pr_h\big[\mathcal{A}(h) = \Gamma(h)\big] = \sum_{\tau \in \mathbb{F}_Q^K} \Pr_h\big[\Lambda_\tau(h) = \tau \;\land\; \Gamma(h) = \mathbf{y}(\tau)\big].$$
Terms with $\mathbf{y}(\tau) \notin \mathbb{F}_p^r$ contribute $0$. Fix any $\tau \in \mathbb{F}_Q^K$ with $\mathbf{y}(\tau) \in \mathbb{F}_p^r$. Let $\chi_p(x) := e^{2\pi i x / p}$ on $\mathbb{F}_p$ and $\chi_Q(z) := \chi_p\big(\mathrm{Tr}_{\mathbb{F}_Q/\mathbb{F}_p}(z)\big)$ on $\mathbb{F}_Q$, where $\mathrm{Tr}_{\mathbb{F}_Q/\mathbb{F}_p}(z) = \sum_{t=0}^{E-1} z^{p^t}$ is the field trace. Since $(u, z) \mapsto \mathrm{Tr}_{\mathbb{F}_Q/\mathbb{F}_p}(u z)$ is a nondegenerate $\mathbb{F}_p$-bilinear form on $\mathbb{F}_Q$, character orthogonality gives:
$$\mathbf{1}[\Lambda_\tau(h) = \tau] = \frac{1}{Q^K} \sum_{u \in \mathbb{F}_Q^K} \chi_Q\big(u \cdot (\Lambda_\tau(h) - \tau)\big), \qquad \mathbf{1}[\Gamma(h) = \mathbf{y}(\tau)] = \frac{1}{p^r} \sum_{v \in \mathbb{F}_p^r} \chi_p\big(v \cdot (\Gamma(h) - \mathbf{y}(\tau))\big).$$
Multiplying and taking expectation over $h \sim \mathrm{Unif}(\{0,1\}^{\mathcal{M}_n})$, the $v = \mathbf{0}$ terms sum to $p^{-r} \Pr_h[\Lambda_\tau(h) = \tau]$, leaving
$$\Pr_h\big[\Lambda_\tau(h) = \tau \;\land\; \Gamma(h) = \mathbf{y}(\tau)\big] = \frac{1}{p^r} \Pr_h[\Lambda_\tau(h) = \tau] + \frac{1}{Q^K p^r} \sum_{u \in \mathbb{F}_Q^K} \sum_{\substack{v \in \mathbb{F}_p^r \\ v \neq \mathbf{0}}} \chi_Q(-u \cdot \tau) \chi_p(-v \cdot \mathbf{y}(\tau)) \, \mathbb{E}_h\!\Big[\chi_p\big(L_{u,v}(h)\big)\Big],$$
where $L_{u,v}(h) := \mathrm{Tr}_{\mathbb{F}_Q/\mathbb{F}_p}\!\left(\sum_{j=1}^K u_j h(\mathbf{w}^{(j)}(\tau))\right) + \sum_{b \in \{0,1\}^m} v_b \big((P_n \odot h)(\mathbf{p}^{(b)}) - h(\mathbf{p}^{(b)})\big) \in \mathbb{F}_p$.

Write $L_{u,v}(h) = \sum_{S \in \mathcal{M}_n} a_S h_S$ with $a_S \in \mathbb{F}_p$, and form $A_{u,v}(\mathbf{z}, \mathbf{w}_{\mathrm{var}}) := \sum_{S \in \mathcal{M}_n} a_S (\mathbf{z}, \mathbf{w}_{\mathrm{var}})^S \in \mathbb{F}_p[\mathbf{z}, \mathbf{w}_{\mathrm{var}}] \subseteq \mathbb{F}_Q[\mathbf{z}, \mathbf{w}_{\mathrm{var}}]$. Since $\mathrm{Tr}_{\mathbb{F}_Q/\mathbb{F}_p}\big(u_j \prod_{i \in S} w_i\big) = \sum_{t=0}^{E-1} u_j^{p^t} \prod_{i \in S} w_i^{p^t}$, we have
$$A_{u,v} = \sum_{j=1}^K \sum_{t=0}^{E-1} u_j^{p^t} E_{(\mathbf{w}^{(j)}(\tau))^{p^t}} + \sum_{b \in \{0,1\}^m} v_b R_b - \sum_{b \in \{0,1\}^m} v_b E_{\mathbf{p}^{(b)}}.$$
For any $v \in \mathbb{F}_p^r \setminus \{\mathbf{0}\}$ and any $u \in \mathbb{F}_Q^K$, Lemmas 2 and 3 together with subadditivity of rank over $\mathbb{F}_Q$ yield:
$$\mathrm{nnz}\big(M(A_{u,v})\big) \ge \mathrm{rank}_{\mathbb{F}_Q}\big(M(A_{u,v})\big) \ge \frac{2^n}{r} - (K E + r)(n + 1) = R_*.$$
Here $\mathrm{nnz}(M(A_{u,v})) = |\{S \in \mathcal{M}_n : a_S \neq 0\}|$ is the number of nonzero entries of $M(A_{u,v})$, which is always at least its rank (every nonzero row contains at least one nonzero entry).

Because the coordinates $h_S \in \{0,1\}$ are independent uniform random variables,
$$\left|\mathbb{E}_h\!\Big[\chi_p\big(L_{u,v}(h)\big)\Big]\right| = \prod_{S \in \mathcal{M}_n} \left|\frac{1 + e^{2\pi i a_S / p}}{2}\right| = \prod_{S : a_S \neq 0} \left|\cos\!\left(\frac{\pi a_S}{p}\right)\right| \le \left(\cos\!\left(\frac{\pi}{p}\right)\right)^{R_*}.$$
- If $p = 2$: $\cos(\pi/2) = 0$ and $R_* > 0$, so every $v \neq \mathbf{0}$ term vanishes identically, giving $\Pr_h[\mathcal{A}(h) = \Gamma(h)] \le 2^{-r} \sum_\tau \Pr_h[\Lambda_\tau(h) = \tau] = 2^{-r}$.
- If $p \ge 3$: by Jordan's inequality $\sin x \ge \frac{2}{\pi} x$ on $[0, \pi/2]$ applied to $x = \pi/(2p) \in (0, \pi/6]$, we have $\cos(\pi/p) = 1 - 2\sin^2(\pi/(2p)) \le 1 - 2/p^2 \le e^{-2/p^2} < 2^{-2/p^2}$ (since $e > 2 \implies e^{-u} < 2^{-u}$ for $u > 0$). Thus $\big|\mathbb{E}_h[\chi_p(L_{u,v}(h))]\big| \le 2^{-2 R_* / p^2}$.

Applying the triangle inequality to the sum over all $Q^K$ values of $u$ and $p^r - 1$ nonzero values of $v$, each fixed $\tau$ has error at most $\frac{1}{Q^K p^r} \cdot Q^K (p^r - 1) \cdot 2^{-2 R_* / p^2} \le 2^{-2 R_* / p^2}$. Summing over all $Q^K$ transcripts $\tau \in \mathbb{F}_Q^K$ and using $\sum_\tau \Pr_h[\Lambda_\tau(h) = \tau] = 1$ gives
$$\Pr_h\big[\mathcal{A}(h) = \Gamma(h)\big] \le p^{-r} + Q^K \cdot 2^{-2 R_* / p^2}. \qquad \square$$

### Lemma 5 (Elementary Prime-Product Lower Bound)
For every integer $m \ge 500$, the product of all primes $p \le 2m$ satisfies
$$\prod_{p \le 2m} p > 2^m.$$

**Proof.** Since $\binom{2m}{m}$ is the largest binomial coefficient in $(1 + 1)^{2m} = 4^m$, we have $\binom{2m}{m} \ge \frac{4^m}{2m + 1}$. By Legendre's formula, for every prime $p \le 2m$,
$$v_p\!\left(\binom{2m}{m}\right) = \sum_{j \ge 1} \left(\left\lfloor \frac{2m}{p^j} \right\rfloor - 2 \left\lfloor \frac{m}{p^j} \right\rfloor\right) \le \lfloor \log_p(2m) \rfloor,$$
because each summand lies in $\{0,1\}$ and vanishes for $p^j > 2m$. Thus $p^{v_p(\binom{2m}{m})} \le 2m$ for every prime $p \le 2m$, and $p^{v_p(\binom{2m}{m})} \le p$ whenever $p > \sqrt{2m}$ (since then $p^2 > 2m \implies v_p \le 1$). As there are at most $\lfloor \sqrt{2m} \rfloor \le \lceil \sqrt{2m} \rceil$ primes $p \le \sqrt{2m}$,
$$\frac{4^m}{2m + 1} \le \binom{2m}{m} = \prod_{p \le 2m} p^{v_p(\binom{2m}{m})} \le (2m)^{\lceil \sqrt{2m} \rceil} \cdot \prod_{\sqrt{2m} < p \le 2m} p \le (2m)^{\lceil \sqrt{2m} \rceil} \cdot \prod_{p \le 2m} p.$$
Hence $\prod_{p \le 2m} p > 2^m$ holds whenever $2^m > (2m + 1)(2m)^{\lceil \sqrt{2m} \rceil}$. Define $\phi(x) := x \ln 2 - \ln(2x + 1) - (\sqrt{2x} + 1)\ln(2x)$ for $x \ge 500$. Since $\lceil \sqrt{2m} \rceil \le \sqrt{2m} + 1$, it suffices to show $\phi(x) > 0$ for all $x \ge 500$. At $x = 500$, $(2\cdot 500 + 1)(1000)^{33} = 1001 \cdot 10^{99} < 10^{103} < (2^{10})^{35} = 2^{350} < 2^{500}$, so $\phi(500) > 0$. Moreover, for all $x \ge 500$:
$$\phi'(x) = \ln 2 - \frac{2}{2x + 1} - \frac{\ln(2x)}{\sqrt{2x}} - \frac{\sqrt{2x} + 1}{x} > 0.693 - 0.002 - \frac{\ln 1000}{\sqrt{1000}} - \left(\frac{\sqrt{2}}{\sqrt{500}} + \frac{1}{500}\right) > 0.693 - 0.302 > 0$$
(using that $u \mapsto (\ln u)/\sqrt{u}$ is strictly decreasing for $u > e^2$ and $\ln 1000 < 7, \sqrt{1000} > 31$). Hence $\phi(m) \ge \phi(500) > 0$ for all $m \ge 500$. $\square$

---

## 4. Theorem 1: Unconditional Exponential Refutation of Both Directions over Every Finite Field $\mathbb{F}_q$

**Theorem 1.** *Let $\mathbb{F}_q$ ($q = p^e$, $p$ prime, $e \ge 1$) be any finite field (in particular $\mathbb{F}_2$). There exist $p$-families $(G_m)_{m \ge 1}$ and $(F_m)_{m \ge 1}$ of multilinear $\{0,1\}$-polynomials over $\mathbb{F}_q$ such that:*
1. *Every $G_m$ is **pure**, and $(G_m) \not\le_c (\downarrow G_m)$ over $\mathbb{F}_q$.*
2. *Every $F_m$ is **homogeneous** (hence **pure**), and $(\downarrow F_m) \not\le_c (F_m)$ over $\mathbb{F}_q$.*
*More strongly, there is an infinite sequence $(m_k)_{k \ge 1}$ such that for every polynomially bounded function $p : \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 1}$, $L_{\mathbb{F}_q}^{(\downarrow G)_{p(m_k)}}(G_{m_k}) > 2^{\lfloor m_k/7 \rfloor}$ and $L_{\mathbb{F}_q}^{F_{p(m_k)}}(\downarrow F_{m_k}) > 2^{\lfloor m_k/7 \rfloor}$ for all sufficiently large $k$.*

**Proof.**

**Step 1 (Single-$n$ exponential oracle lower bound).** Fix $n \ge 4$, $M := 2n + 2$, $s := 2^{\lfloor n/6 \rfloor}$, $m := \lfloor n/4 \rfloor$, and $r := 2^m$. Let $\ell := \lceil \log_2(n + 1) \rceil = \lfloor \log_2 n \rfloor + 1$, so $Q := q^\ell = p^{e\ell} \ge 2^\ell \ge n + 1$, and set $E := e \ell$.

Consider any fixed oracle circuit $C$ over $\mathbb{F}_q$ of size $t \le s$ with $M = 2n + 2$ variable inputs, $q$ field-constant inputs, binary gates $+, \times$, and arity-$M$ oracle gates:

- **Direction 1 ($C^{\downarrow g_h} \equiv g_h$):** Define the adaptive procedure $\mathcal{A}_C^{(1)}$ over $\mathbb{F}_q$ (here we may use $\mathbb{F}_q \subseteq \mathbb{F}_Q$, i.e. $E_1 = e \le E$) that evaluates $C^{\downarrow g_h}(\mathbf{p}^{(b)}, 0, 0)$ for each $b \in \{0,1\}^m$. By Lemma 1(3), each oracle gate $(\downarrow g_h)(\mathbf{A}, \mathbf{B}, Z_1, Z_2) = Z_1 P_n(\mathbf{A}, \mathbf{B}) + Z_2 h(\mathbf{A}, \mathbf{B}) + \sum_{j=0}^n e_j(\mathbf{A}, \mathbf{B}, Z_1, Z_2)$ requires only a **single** query $h(\mathbf{A}, \mathbf{B}) \in \mathbb{F}_q$ (since $P_n$ and $\sum_{j \le n} e_j$ do not depend on $h$). Thus $\mathcal{A}_C^{(1)}$ makes at most $K_1 = r s \le K := r(n + 1) s$ queries to $h$ and outputs $y_b := C^{\downarrow g_h}(\mathbf{p}^{(b)}, 0, 0) - e_n(\mathbf{p}^{(b)}) + P_n(\mathbf{p}^{(b)})$. By Lemma 1(4), $C^{\downarrow g_h} \equiv g_h$ implies $y_b = \Gamma_b(h) = (P_n \odot h)(\mathbf{p}^{(b)}) - h(\mathbf{p}^{(b)}) \pmod p$ for all $b \in \{0,1\}^m$.
- **Direction 2 ($C^{f_h} \equiv \downarrow f_h$):** Because $|\mathbb{F}_Q| \ge n + 1$, fix $n + 1$ distinct scalars $\alpha_0, \dots, \alpha_n \in \mathbb{F}_Q$ and the unique row $(\beta_0, \dots, \beta_n) \in \mathbb{F}_Q^{n+1}$ of the inverse Vandermonde matrix satisfying $\sum_{t=0}^n \beta_t \alpha_t^d = \delta_{d, n}$ for $0 \le d \le n$. If $C^{f_h} \equiv \downarrow f_h$ in $\mathbb{F}_q[\mathbf{x}, \mathbf{y}, z_1, z_2]$, the same formal polynomial identity holds over $\mathbb{F}_Q[\mathbf{x}, \mathbf{y}, z_1, z_2]$. Since $(\downarrow f_h)(\mathbf{x}, \mathbf{y}, 0, 0)$ has total degree at most $n$ in $(\mathbf{x}, \mathbf{y})$, its degree-$n$ homogeneous component $\partial f_h(\mathbf{x}, \mathbf{y}, 0, 0)$ satisfies
  $$\partial f_h(\mathbf{x}, \mathbf{y}, 0, 0) = \sum_{t=0}^n \beta_t \cdot (\downarrow f_h)(\alpha_t \mathbf{x}, \alpha_t \mathbf{y}, 0, 0) = \sum_{t=0}^n \beta_t \cdot C^{f_h}(\alpha_t \mathbf{x}, \alpha_t \mathbf{y}, 0, 0).$$
  Define the adaptive procedure $\mathcal{A}_C^{(2)}$ over $\mathbb{F}_Q$ that runs $C^{f_h}(\alpha_t \mathbf{p}^{(b)}, 0, 0)$ for all $b \in \{0,1\}^m$ and $t \in \{0,\dots,n\}$ and outputs $y_b := P_n(\mathbf{p}^{(b)}) - \sum_{t=0}^n \beta_t C^{f_h}(\alpha_t \mathbf{p}^{(b)}, 0, 0)$. Since $f_h(\mathbf{A}, \mathbf{B}, Z_1, Z_2) = Z_1 P_n(\mathbf{A}, \mathbf{B}) + Z_2 h(\mathbf{A}, \mathbf{B})$, each oracle gate uses only **one** query $h(\mathbf{A}, \mathbf{B}) \in \mathbb{F}_Q$, so $\mathcal{A}_C^{(2)}$ makes at most $K = r(n + 1) s$ queries to $h$. By Lemma 1(4), $C^{f_h} \equiv \downarrow f_h$ implies $y_b = \Gamma_b(h)$ for all $b \in \{0,1\}^m$.

Applying Lemma 4 to both $\mathcal{A}_C^{(1)}$ and $\mathcal{A}_C^{(2)}$ (bounding $K_1 \le K$ and $E_1 \le E$), with $R_* := 2^{n - \lfloor n/4 \rfloor} - (K E + r)(n + 1)$:
- Notice $2^{n - \lfloor n/4 \rfloor} \ge 2^{3n/4}$ while $(K E + r)(n + 1) \le (n + 1)^2 (e \lceil \log_2(n+1) \rceil + 1) 2^{5n/12}$. Since $3/4 - 5/12 = 1/3 > 0$, for all sufficiently large $n$ we have $R_* \ge \frac{1}{2} 2^{3n/4} > 0$ and the Fourier error inequality
  $$2 R_* \ge p^2 (K E + r) \lceil \log_2 p \rceil \qquad \text{(I)}$$
  which implies $Q^K \cdot 2^{-2 R_* / p^2} = p^{K E} \cdot 2^{-2 R_* / p^2} \le p^{-r}$. Hence for every fixed circuit $C$ of size $\le s$ over $\mathbb{F}_q$,
  $$\Pr_h\big[C^{\downarrow g_h} \equiv g_h\big] \le 2 p^{-r} \le 2 \cdot 2^{-r}, \qquad \Pr_h\big[C^{f_h} \equiv \downarrow f_h\big] \le 2 p^{-r} \le 2 \cdot 2^{-r}.$$

**Step 2 (Circuit count and union bound).** Let $N_{\mathrm{circ}, \mathbb{F}_q}(\le s)$ be the number of oracle circuits over $\mathbb{F}_q$ of size $\le s$ with $M = 2n + 2$ inputs and arity-$M$ oracle gates (assuming without loss of generality that the last gate is the output gate, since any unused gates after the output gate can be dropped). There are $M + q$ size-$0$ circuits; for size $1 \le t \le s$, each of the $t$ gates chooses its type ($+, \times$, or oracle) and its $2$ or $M$ predecessors among at most $M + q + s$ earlier nodes, giving at most $2(M + q + s)^2 + (M + q + s)^M \le 2(M + q + s)^M$ choices per gate (since $M \ge 4$ and $M + q + s \ge 6 \implies 2 X^2 \le X^M$). Summing the geometric series $t = 0, \dots, s$ gives
$$N_{\mathrm{circ}, \mathbb{F}_q}(\le s) \le (M + q) + \sum_{t=1}^s \Big(2(M + q + s)^M\Big)^t \le 2 \cdot \Big(2(2n + 2 + q + s)^{2n + 2}\Big)^s.$$
Therefore, the probability that $h \sim \mathrm{Unif}(\{0,1\}^{\mathcal{M}_n})$ fails to satisfy **both** $L_{\mathbb{F}_q}^{\downarrow g_h}(g_h) > s$ and $L_{\mathbb{F}_q}^{f_h}(\downarrow f_h) > s$ simultaneously is at most
$$4 \cdot N_{\mathrm{circ}, \mathbb{F}_q}(\le s) \cdot 2^{-r} \le 8 \cdot \Big(2(2n + 2 + q + s)^{2n + 2}\Big)^s \cdot 2^{-r}.$$
The base-$2$ logarithm of the numerator is $3 + s\big(1 + (2n + 2)\log_2(2n + 2 + q + s)\big) = O_q(n^2 \cdot 2^{n/6})$, whereas $r = 2^{\lfloor n/4 \rfloor} > \frac{1}{2} 2^{n/4}$. Because $1/4 > 1/6$ (and $3/4 > 5/12$ in Step 1), there exists a threshold $n_0(q) \ge 4$ such that for **every** $n \ge n_0(q)$, both Inequality (I) and the union bound $< 1$ hold strictly (`verify.py` checks these exact integer inequalities across all $n \in [164, 200]$ for $q \in \{2, 3, 4, 5, 7, 8, 9\}$). Thus for every $n \ge n_0(q)$, there exists $h^{(n)} \in \{0,1\}^{\mathcal{M}_n}$ with
$$L_{\mathbb{F}_q}^{\downarrow g_{h^{(n)}}}(g_{h^{(n)}}) > 2^{\lfloor n/6 \rfloor} \qquad \text{and} \qquad L_{\mathbb{F}_q}^{f_{h^{(n)}}}(\downarrow f_{h^{(n)}}) > 2^{\lfloor n/6 \rfloor}.$$

**Step 3 (Sparse-indexed $p$-families handling arbitrary polynomial index shift $p(m)$).** Define $m_1 := n_0(q)$ and $m_{k+1} := 2^{m_k}$ for all $k \ge 1$. Define $(G_m)_{m \ge 1}$ and $(F_m)_{m \ge 1}$ by:
- for $1 \le m < m_1$: $G_m := x_1$ and $F_m := x_1$ (pure, homogeneous, multilinear, $\{0,1\}$);
- for $m \in [m_k, m_{k+1} - 1]$ ($k \ge 1$): $G_m := g_{h^{(m_k)}}$ and $F_m := f_{h^{(m_k)}}$.

For every $m \in [m_k, m_{k+1} - 1]$, $m_k \le m$, so $G_m$ and $F_m$ have $2m_k + 2 \le 2m + 2$ variables and degree $m_k + 1 \le m + 1$. Thus $(G_m)$ and $(F_m)$ are valid $p$-families, with $G_m$ pure and $F_m$ homogeneous pure for all $m \ge 1$.

Now let $p : \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 1}$ be any polynomially bounded function. Because $m_{k+1} = 2^{m_k}$, $m_{k-1} = \log_2 m_k$ for $k \ge 2$, and $1/6 - 1/7 = 1/42 > 0$, there exists $k_0 = k_0(p, q) \ge 2$ such that for **every** $k \ge k_0$:
$$p(m_k) < 2^{m_k} = m_{k+1} \qquad \text{and} \qquad 2^{\lfloor m_k/7 \rfloor} \cdot \big(1 + 4 (2 m_{k-1} + 2) m_k^2\big) \le 2^{\lfloor m_k/6 \rfloor}$$
(the factor $1 + 4(2 \log_2 m_k + 2) m_k^2 = O(m_k^2 \log m_k)$ is strictly smaller than $2^{\lfloor m_k/6 \rfloor - \lfloor m_k/7 \rfloor} \ge 2^{m_k/42 - 1}$ for all sufficiently large $k$). Fix any $k \ge k_0$ and suppose for contradiction that $L_{\mathbb{F}_q}^{(\downarrow G)_{p(m_k)}}(G_{m_k}) \le 2^{\lfloor m_k/7 \rfloor}$, witnessed by an oracle circuit $C$ of size $S \le 2^{\lfloor m_k/7 \rfloor}$. There are two cases:
- **Case A ($p(m_k) \ge m_k$):** Since $m_k \le p(m_k) < m_{k+1}$, we have $(\downarrow G)_{p(m_k)} = \downarrow g_{h^{(m_k)}}$, giving $L_{\mathbb{F}_q}^{\downarrow g_{h^{(m_k)}}}(g_{h^{(m_k)}}) \le S \le 2^{\lfloor m_k/7 \rfloor} \le 2^{\lfloor m_k/6 \rfloor}$, contradicting Step 2.
- **Case B ($p(m_k) < m_k$):** Then $(\downarrow G)_{p(m_k)}$ is a multilinear $\{0,1\}$-polynomial on $v \le 2 m_{k-1} + 2$ variables (including $v = 1 \le 2 m_{k-1} + 2$ if $p(m_k) < m_1$), so it has at most $2^v \le 2^{2 m_{k-1} + 2} = 4 m_k^2$ monomials, each of degree $\le v$. Evaluating $(\downarrow G)_{p(m_k)}$ naively as a sum of products uses at most $4 m_k^2 \cdot v \le 4(2 m_{k-1} + 2) m_k^2$ arithmetic gates and $0$ oracle calls. Substituting this oracle-free circuit for every oracle gate of $C$ yields an oracle-free circuit (a fortiori using oracle $\downarrow g_{h^{(m_k)}}$ zero times) of size at most $S \cdot \big(1 + 4(2 m_{k-1} + 2) m_k^2\big) \le 2^{\lfloor m_k/7 \rfloor} \cdot \big(1 + 4(2 m_{k-1} + 2) m_k^2\big) \le 2^{\lfloor m_k/6 \rfloor}$ computing $g_{h^{(m_k)}}$, contradicting Step 2.

Hence $L_{\mathbb{F}_q}^{(\downarrow G)_{p(m_k)}}(G_{m_k}) > 2^{\lfloor m_k/7 \rfloor}$ for all $k \ge k_0$, and in particular $(G_m) \not\le_c (\downarrow G_m)$ over $\mathbb{F}_q$. The identical two-case argument applied to $(F_m)$ and $(\downarrow F_m)$ proves $L_{\mathbb{F}_q}^{F_{p(m_k)}}(\downarrow F_{m_k}) > 2^{\lfloor m_k/7 \rfloor}$ for all $k \ge k_0$, and hence $(\downarrow F_m) \not\le_c (F_m)$ over $\mathbb{F}_q$. $\square$

---

## 5. Theorem 2: Unconditional Exponential Refutation over $\mathbb{Q}$ Against Bounded-Bit $c$-Reductions

**Theorem 2.** *There exist $p$-families $(G_m)_{m \ge 1}$ (pure) and $(F_m)_{m \ge 1}$ (homogeneous pure) of multilinear $\{0,1\}$-polynomials over $\mathbb{Q}$ such that neither $(G_m) \le_c (\downarrow G_m)$ nor $(\downarrow F_m) \le_c (F_m)$ holds via any family of oracle circuits over $\mathbb{Q}$ of size $\le \mathrm{poly}(m)$ whose rational constants have denominators of bit-length $\le \mathrm{poly}(m)$ (in particular, via any uniform, polynomial-bit, integer-constant, or constant-free $c$-reduction). More strongly, there is an infinite sequence $(m_k)_{k \ge 1}$ such that for every polynomially bounded function $p : \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 1}$ and all sufficiently large $k$, no oracle circuit over $\mathbb{Q}$ of size $\le 2^{\lfloor m_k/13 \rfloor}$ with rational constants having denominators $\le 2^{2^{\lfloor m_k/12 \rfloor}}$ can compute $G_{m_k}$ from $(\downarrow G)_{p(m_k)}$ or $\downarrow F_{m_k}$ from $F_{p(m_k)}$.*

**Proof.** Fix $n \ge 6$, $M := 2n + 2$, $s := 2^{\lfloor n/12 \rfloor}$, $B := 2^{\lfloor n/12 \rfloor}$, $r := 2^{\lfloor n/6 \rfloor}$, $p_{\max} := 2^{\lfloor n/5 \rfloor}$, and $\ell := \lceil \log_2(n + 1) \rceil$.

Let $C$ be any oracle circuit over $\mathbb{Q}$ of size $\le s$ with arity-$M$ oracle gates in which every rational constant $a/b$ (in lowest terms, $b \ge 1$) satisfies $b \le 2^B$. Since each of the $\le s$ gates has at most $M$ inputs (and a size-$0$ circuit has at most $1 \le M s$ constant), $C$ uses at most $M s$ constant inputs. Let $D_{\mathrm{all}} \ge 1$ be the product of all denominators of the rational constants occurring in $C$; then $D_{\mathrm{all}} \le 2^{M s B}$.

Set $m_0 := M s B + 500 \ge 500$. By Lemma 5, $\prod_{p \le 2 m_0} p > 2^{m_0} > 2^{M s B} \ge D_{\mathrm{all}}$, so there exists a prime $p \le 2 m_0 = 2(2n + 2) s B + 1000$ such that $p \nmid D_{\mathrm{all}}$. Since $2(2n + 2) s B + 1000 \le (4n + 4) 2^{n/6} + 1000$ while $p_{\max} = 2^{\lfloor n/5 \rfloor} > \frac{1}{2} 2^{n/5}$ ($1/5 > 1/6$), we have $p \le p_{\max}$ for all sufficiently large $n$ (verified in `verify.py` for $n \in [325, 360]$).

Because $p \nmid D_{\mathrm{all}}$, every constant of $C$ lies in the local ring $\mathbb{Z}_{(p)} = \{a/b \in \mathbb{Q} : p \nmid b\}$, and reducing every constant modulo $p$ via the ring homomorphism $\pi_p : \mathbb{Z}_{(p)}[\mathbf{x}, \mathbf{y}, z_1, z_2] \to \mathbb{F}_p[\mathbf{x}, \mathbf{y}, z_1, z_2]$ yields a size-$\le s$ oracle circuit $\overline{C}$ over $\mathbb{F}_p$. Because $f_h, \downarrow f_h, g_h, \downarrow g_h$ have coefficients in $\{0,1\}$ and $0 \not\equiv 1 \pmod p$ for every prime $p \ge 2$, reduction modulo $p$ preserves their exact supports and commutes with $\downarrow$. Hence if $C^{\downarrow g_h} \equiv g_h$ (resp. $C^{f_h} \equiv \downarrow f_h$) over $\mathbb{Q}$, then $\overline{C}^{\downarrow g_h \bmod p} \equiv g_h \pmod p$ (resp. $\overline{C}^{f_h \bmod p} \equiv \downarrow f_h \pmod p$) over $\mathbb{F}_p$.

Now apply Lemma 4 over $\mathbb{F}_{p^\ell}$ (with $e = 1, E = \ell, Q = p^\ell \ge 2^\ell \ge n + 1, K = r(n + 1)s$) simultaneously to **all** primes $p \le p_{\max}$:
- $R_* = 2^{n - \lfloor n/6 \rfloor} - (K \ell + r)(n + 1) \ge 2^{5n/6} - O(n^2 \log n \cdot 2^{n/4}) = \Omega(2^{5n/6})$.
- For every prime $p \le p_{\max} = 2^{\lfloor n/5 \rfloor}$, we compare $2 R_* = \Omega(2^{5n/6})$ against $p^2 (K \ell + r) \lceil \log_2 p \rceil \le O(n^2 \log n \cdot 2^{2n/5 + n/4}) = O(n^2 \log n \cdot 2^{13n/20})$. Since $5/6 - 13/20 = 11/60 > 0$, we have $2 R_* \ge p^2 (K \ell + r) \lceil \log_2 p \rceil$ for all sufficiently large $n$ (verified in `verify.py` for $n \in [325, 360]$), whence $Q^K \cdot 2^{-2 R_* / p^2} \le p^{-r} \le 2^{-r}$.
- Summing the failure probability over all $\le p_{\max}$ primes $p \le p_{\max}$, all $N_{\mathrm{circ}, \mathbb{F}_p}(\le s) \le 2 \cdot \big(2(2n + 2 + p_{\max} + s)^{2n+2}\big)^s$ circuits over $\mathbb{F}_p$, and both directions gives total failure probability at most
  $$p_{\max} \cdot 8 \cdot \Big(2(2n + 2 + p_{\max} + s)^{2n+2}\Big)^s \cdot 2^{-r}.$$
  The base-$2$ logarithm of the prefactor is $\lfloor n/5 \rfloor + 3 + O(n^2 \cdot 2^{n/12})$, whereas $r = 2^{\lfloor n/6 \rfloor} > \frac{1}{2} 2^{n/6}$. Because $1/5 > 1/6$, $5/6 > 13/20$, and $1/6 > 1/12$, there exists a threshold $n_0 \ge 6$ such that for every $n \ge n_0$, all three inequalities (prime existence $2(2n+2)sB + 1000 \le p_{\max}$, Fourier error bound, and union bound $< 1$) hold strictly (`verify.py` checks these exact integer inequalities for all $n \in [325, 360]$).

Thus for every $n \ge n_0$, there exists a single $h^{(n)} \in \{0,1\}^{\mathcal{M}_n}$ that simultaneously satisfies $L_{\mathbb{F}_p}^{\downarrow g_{h^{(n)}}}(g_{h^{(n)}}) > 2^{\lfloor n/12 \rfloor}$ and $L_{\mathbb{F}_p}^{f_{h^{(n)}}}(\downarrow f_{h^{(n)}}) > 2^{\lfloor n/12 \rfloor}$ for **all** primes $p \le 2^{\lfloor n/5 \rfloor}$. Define $(G_m)$ and $(F_m)$ via the exact sparse indexing $m_1 := n_0$, $m_{k+1} := 2^{m_k}$ from Theorem 1 Step 3. For any polynomially bounded function $p : \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 1}$, choose $k_0 = k_0(p) \ge 2$ so that for every $k \ge k_0$, $p(m_k) < 2^{m_k} = m_{k+1}$ and $2^{\lfloor m_k/13 \rfloor} \cdot \big(1 + 4(2 m_{k-1} + 2) m_k^2\big) \le 2^{\lfloor m_k/12 \rfloor}$ (possible since $m_{k-1} = \log_2 m_k$ and $1/12 - 1/13 = 1/156 > 0$). For any $k \ge k_0$ and any oracle circuit $C$ over $\mathbb{Q}$ of size $S \le 2^{\lfloor m_k/13 \rfloor}$ with all rational constant denominators $\le 2^{2^{\lfloor m_k/12 \rfloor}}$:
- **Case A ($p(m_k) \ge m_k$):** $(\downarrow G)_{p(m_k)} = \downarrow g_{h^{(m_k)}}$ (resp. $F_{p(m_k)} = f_{h^{(m_k)}}$) and $S \le 2^{\lfloor m_k/13 \rfloor} \le 2^{\lfloor m_k/12 \rfloor}$, so the modulo-$p$ reduction of $C$ for a prime $p \le 2^{\lfloor m_k/5 \rfloor}$ not dividing $D_{\mathrm{all}}(C)$ directly contradicts the simultaneous finite-field lower bound above.
- **Case B ($p(m_k) < m_k$):** Replacing every oracle gate of $C$ by the naive oracle-free circuit for $(\downarrow G)_{p(m_k)}$ (resp. $F_{p(m_k)}$) yields an oracle-free circuit $C'$ over $\mathbb{Q}$ of size $S' \le S \cdot \big(1 + 4(2 m_{k-1} + 2) m_k^2\big) \le 2^{\lfloor m_k/12 \rfloor}$ whose newly introduced constants are all the integer $1$ (denominator $1 \le 2^{2^{\lfloor m_k/12 \rfloor}}$). Thus $C'$ satisfies the size-$\le s$ and denominator-$\le 2^B$ hypotheses at $n = m_k$, so reducing $C'$ modulo a prime $p \le 2^{\lfloor m_k/5 \rfloor}$ not dividing $D_{\mathrm{all}}(C')$ produces an oracle-free circuit of size $\le 2^{\lfloor m_k/12 \rfloor}$ over $\mathbb{F}_p$ computing $g_{h^{(m_k)}}$ (resp. $\downarrow f_{h^{(m_k)}}$), again contradicting the simultaneous lower bound. $\square$

---

## 6. Theorem 4: Explicit $\mathrm{VP}$ Families with $\mathrm{VNP}$-Complete Sons (Direction 2 over Every Infinite Field $\mathbb{K}$)

We present Theorem 4 before Theorem 3 because Theorem 3 reuses the exact $c$-reduction chain constructed in Theorem 4(a). (Throughout Sections 6 and 7, we adopt the trivial pure multilinear $\{0,1\}$ base cases $f_1^{(4a)} := 1$, $T_1 := 1$, and $g_1 := x_1$ at $n = 1$.)

### Lemma 6 (Exact $p$-Projections from $\mathrm{HC}_m$ and $\mathrm{Per}_m$ to $\mathrm{Clique}_{N, k}$)
For integers $N \ge k \ge 2$, define the $k$-clique polynomial on $K_N$ with edge variables $\mathbf{y} = (y_e)_{e \in E(K_N)}$:
$$\mathrm{Clique}_{N, k}(\mathbf{y}) := \sum_{\substack{S \subseteq [N] \\ |S| = k}} \prod_{e \in \binom{S}{2}} y_e.$$
Then over $\mathbb{Z}$ (and hence over every field $\mathbb{K}$ of any characteristic):
1. For every $m \ge 2$, the directed Hamiltonian cycle polynomial $\mathrm{HC}_m(X) := \sum_{\text{cyclic }\sigma \in S_m} \prod_{u=1}^m X_{u, \sigma(u)}$ satisfies $\mathrm{HC}_m \le_p \mathrm{Clique}_{(m-1)^2 + 2,\; m + 1}$.
2. For every $m \ge 1$, the permanent polynomial $\mathrm{Per}_m(X) := \sum_{\sigma \in S_m} \prod_{i=1}^m X_{i, \sigma(i)}$ satisfies $\mathrm{Per}_m \le_p \mathrm{Clique}_{m^2 + 1,\; m + 1}$.

**Proof.**
1. Set $N := (m - 1)^2 + 2$ and label the vertices of $K_N$ as $\{v_{\mathrm{start}}, v_{\mathrm{end}}\} \cup \big(\{1,\dots,m-1\} \times \{2,\dots,m\}\big)$. Define the projection $\mathbf{y}(X)$ on $E(K_N)$ by:
   - $y_{\{v_{\mathrm{start}}, v_{\mathrm{end}}\}} := 1$;
   - $y_{\{v_{\mathrm{start}}, (1, v)\}} := X_{1, v}$ and $y_{\{v_{\mathrm{start}}, (t, v)\}} := 1$ for $2 \le t \le m - 1$;
   - $y_{\{(m-1, v), v_{\mathrm{end}}\}} := X_{v, 1}$ and $y_{\{(t, v), v_{\mathrm{end}}\}} := 1$ for $1 \le t \le m - 2$;
   - for $1 \le t_1 \le t_2 \le m - 1$ and $v_1, v_2 \in \{2,\dots,m\}$ with $(t_1, v_1) \neq (t_2, v_2)$: set $y_{\{(t_1, v_1), (t_2, v_2)\}} := 0$ if $t_1 = t_2$ or $v_1 = v_2$; set $y_{\{(t_1, v_1), (t_1+1, v_2)\}} := X_{v_1, v_2}$ when $v_1 \neq v_2$; and set $y_{\{(t_1, v_1), (t_2, v_2)\}} := 1$ when $t_2 \ge t_1 + 2$ and $v_1 \neq v_2$.

   Because vertices sharing the same time coordinate $t \in \{1,\dots,m-1\}$ are non-adjacent (weight $0$), any nonzero-weight $(m + 1)$-clique must pick **both** $v_{\mathrm{start}}$ and $v_{\mathrm{end}}$, plus **exactly one** vertex $(t, v_t)$ from each layer $t = 1, \dots, m - 1$; furthermore $v_1, \dots, v_{m-1} \in \{2,\dots,m\}$ must be pairwise distinct (since $y_{\{(t_1, v), (t_2, v)\}} = 0$). Each such clique corresponds bijectively to a directed Hamiltonian cycle $1 \to v_1 \to v_2 \to \dots \to v_{m-1} \to 1$, and its edge-weight product is $X_{1, v_1} X_{v_1, v_2} \cdots X_{v_{m-2}, v_{m-1}} X_{v_{m-1}, 1}$ (all non-consecutive edges have weight $1$). Thus $\mathrm{Clique}_{N, m+1}(\mathbf{y}(X)) = \mathrm{HC}_m(X)$.
2. Set $N := m^2 + 1$ with vertices $\{v_0\} \cup ([m] \times [m])$. Set $y_{\{v_0, (i, j)\}} := X_{i, j}$; for distinct $(i_1, j_1), (i_2, j_2) \in [m]^2$, set $y_{\{(i_1, j_1), (i_2, j_2)\}} := 0$ if $i_1 = i_2$ or $j_1 = j_2$, and $1$ otherwise. Every nonzero-weight $(m + 1)$-clique must contain $v_0$ and exactly one vertex $(i, \sigma(i))$ per row and per column ($\sigma \in S_m$), with weight $\prod_{i=1}^m X_{i, \sigma(i)}$. Thus $\mathrm{Clique}_{m^2+1, m+1}(\mathbf{y}(X)) = \mathrm{Per}_m(X)$. $\square$

### Theorem 4 (Direction 2 over Every Infinite Field $\mathbb{K}$)
*Let $\mathbb{K}$ be any infinite field (of any characteristic, including $\mathbb{Q}, \mathbb{R}, \mathbb{C}, \overline{\mathbb{F}_p}$).*

**(a) Explicit $\binom{n}{2}$-monomial $\mathrm{VAC}_0$ family (all characteristics).** *For $n \ge 2$, on variables $\mathbf{x} = (x_1,\dots,x_n)$ and $\mathbf{y} = (y_e)_{e \in E(K_n)}$, define*
$$f_n^{(4a)}(\mathbf{x}, \mathbf{y}) := \sum_{e = \{u,v\} \in E(K_n)} \left(\prod_{w \in [n] \setminus \{u,v\}} x_w\right)\left(\prod_{e' \in E(K_n) \setminus \{e\}} y_{e'}\right).$$
*Then:*
1. *$(f_n^{(4a)})$ is a homogeneous (degree $\binom{n}{2} + n - 3$), **pure**, multilinear $\{0,1\}$ $p$-family with only $\binom{n}{2}$ monomials, hence $(f_n^{(4a)}) \in \mathrm{VAC}_0 \subseteq \mathrm{VP}_{\mathbb{K}}$.*
2. *Its hereditary son $(\downarrow f_n^{(4a)})$ is **$\mathrm{VNP}_{\mathbb{K}}$-complete** under $c$-reductions over $\mathbb{K}$ (for every infinite field $\mathbb{K}$, including $\mathrm{char}(\mathbb{K}) = 2$).*

**(b) Kirchhoff Spanning-Tree vs. Forest family ($\mathrm{char}(\mathbb{K}) \neq 2$).** *For $n \ge 2$, let $T_n((x_e)_{e \in E(K_n)}) := \sum_{T \text{ spanning tree of } K_n} \prod_{e \in E(T)} x_e$. Then:*
1. *$(T_n)$ is a homogeneous (degree $n - 1$), **pure**, multilinear $\{0,1\}$ $p$-family in $\mathrm{VBP}_{\mathbb{K}} \subseteq \mathrm{VP}_{\mathbb{K}}$ (over every field $\mathbb{K}$).*
2. *Its hereditary son $(\downarrow T_n)$ is the forest polynomial $F_n^{\mathrm{forest}}(\mathbf{x}) := \sum_{F \subseteq E(K_n) \text{ acyclic}} \prod_{e \in F} x_e$, which is in $\mathrm{VNP}_{\mathbb{K}}$ and is **$\mathrm{VNP}_{\mathbb{K}}$-complete** under $c$-reductions over every infinite field $\mathbb{K}$ with $\mathrm{char}(\mathbb{K}) \neq 2$.*

**(c) Exact Equivalence.** *Over every infinite field $\mathbb{K}$:*
$$\Big(\forall \text{ (pure) multilinear } \{0,1\}\text{-family } (f_n) \in \mathrm{VP}_{\mathbb{K}} \text{ with } (\downarrow f_n) \in \mathrm{VNP}_{\mathbb{K}},\; (\downarrow f_n) \le_c (f_n)\Big) \iff \mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}.$$

**Proof.**

**Part (a).**
1. Distinct edges $e_1 \neq e_2 \in E(K_n)$ yield distinct monomials $M_{e_1} \neq M_{e_2}$ (since $y_e$ is the unique $y$-variable absent from $M_e$), each of degree $(n - 2) + (\binom{n}{2} - 1) = \binom{n}{2} + n - 3$. Thus $f_n^{(4a)}$ is homogeneous, pure, multilinear, $\{0,1\}$-valued, and computed by a depth-$2$ $\Sigma\Pi$ circuit of $\binom{n}{2}$ terms and $O(n^4)$ wires, so $(f_n^{(4a)}) \in \mathrm{VAC}_0 \subseteq \mathrm{VP}_{\mathbb{K}}$.
2. A monomial $x^I y^Y$ ($I \subseteq [n], Y \subseteq E(K_n)$) belongs to $\downarrow f_n^{(4a)}$ if and only if there exists $e \in E(K_n)$ with $I \subseteq [n] \setminus e$ (i.e., $e \cap I = \emptyset$) and $Y \subseteq E(K_n) \setminus \{e\}$ (i.e., $e \notin Y$). Passing to the complement $H_n(\mathbf{x}, \mathbf{y}) := \prod_{i=1}^n (1 + x_i) \prod_{e \in E(K_n)} (1 + y_e) - (\downarrow f_n^{(4a)})(\mathbf{x}, \mathbf{y})$: a monomial $x^I y^Y$ appears in $H_n$ (with coefficient $1$) if and only if for all $e \in E(K_n)$, $e \cap I = \emptyset \implies e \in Y$. Setting $S := [n] \setminus I$, we have $e \cap I = \emptyset \iff e \subseteq S$, so the condition is precisely $\binom{S}{2} \subseteq Y$. Summing over $S \subseteq [n]$ and $Y \supseteq \binom{S}{2}$ yields the exact identity in $\mathbb{Z}[\mathbf{x}, \mathbf{y}]$:
   $$H_n(\mathbf{x}, \mathbf{y}) = \sum_{S \subseteq [n]} \left(\prod_{i \notin S} x_i\right)\left(\prod_{e \subseteq S} y_e\right)\left(\prod_{e \not\subseteq S} (1 + y_e)\right).$$
   - **Membership in $\mathrm{VNP}_{\mathbb{K}}$:** Encoding $S \subseteq [n]$ by its indicator vector $\alpha \in \{0,1\}^n$ ($\alpha_i = 1 \iff i \in S$), we obtain the explicit Valiant witness representation over $\mathbb{Z}$ (hence over every field $\mathbb{K}$):
     $$(\downarrow f_n^{(4a)})(\mathbf{x}, \mathbf{y}) = \prod_{i=1}^n (1 + x_i)\prod_{e \in E(K_n)}(1 + y_e) - \sum_{\alpha \in \{0,1\}^n} \left(\prod_{i=1}^n \big(\alpha_i + (1 - \alpha_i) x_i\big)\right)\left(\prod_{e = \{u,v\} \in E(K_n)} \big(y_e + 1 - \alpha_u \alpha_v\big)\right),$$
     whose summand has degree $O(n^2)$ and circuit size $O(n^2)$. Thus $(\downarrow f_n^{(4a)}) \in \mathrm{VNP}_{\mathbb{K}}$.
   - **$\mathrm{VNP}_{\mathbb{K}}$-hardness under $\le_c$:** First, $H_n$ reduces to $\downarrow f_n^{(4a)}$ using one oracle call and $O(n^2)$ gates (to compute $\prod(1+x_i)\prod(1+y_e)$). Substituting $x_1 = \dots = x_n = t$ gives
     $$H_n(t,\dots,t, \mathbf{y}) = \sum_{S \subseteq [n]} t^{n - |S|} \left(\prod_{e \subseteq S} y_e\right)\left(\prod_{e \not\subseteq S} (1 + y_e)\right).$$
     Since $\mathbb{K}$ is infinite, Vandermonde interpolation on $n + 1$ distinct scalars in $\mathbb{K}$ (Lemma 2 of `1210.7641v1`) extracts the degree-$(n - k)$ component in $t$ (at $t = 1$):
     $$H_{n, k}(\mathbf{y}) := \mathrm{HC}_{n-k}^t\big(H_n(t,\dots,t, \mathbf{y})\big)\Big|_{t=1} = \sum_{\substack{S \subseteq [n] \\ |S| = k}} \left(\prod_{e \subseteq S} y_e\right)\left(\prod_{e \not\subseteq S} (1 + y_e)\right).$$
     Every summand on the right has minimum $\mathbf{y}$-degree $\binom{k}{2}$, achieved uniquely by choosing the $1$ term from every factor $(1 + y_e)$ ($e \not\subseteq S$). Scaling $\mathbf{y} \mapsto u \mathbf{y}$ and applying Vandermonde interpolation on $\binom{n}{2} + 1$ distinct scalars in $\mathbb{K}$ extracts the degree-$\binom{k}{2}$ homogeneous component in $\mathbf{y}$:
     $$\mathrm{HC}_{\binom{k}{2}}^{\mathbf{y}}\big(H_{n, k}(\mathbf{y})\big) = \sum_{\substack{S \subseteq [n] \\ |S| = k}} \prod_{e \subseteq S} y_e = \mathrm{Clique}_{n, k}(\mathbf{y}),$$
     using $(n + 1)\big(\binom{n}{2} + 1\big) = O(n^3)$ oracle calls to $\downarrow f_n^{(4a)}$ and $O(n^5)$ gates. (Note also that $1 + \sum_{k=2}^n \mathrm{Clique}_{n, k}(\mathbf{y}) = \mathrm{GF}(K_n, \mathrm{clique})(\mathbf{y})$.) Setting $n = (m - 1)^2 + 2$ and $k = m + 1$, Lemma 6(1) yields $(\mathrm{HC}_m) \le_c (\downarrow f_n^{(4a)})$. Because $(\mathrm{HC}_m)$ is $\mathrm{VNP}_{\mathbb{K}}$-complete over **every** field $\mathbb{K}$ (Valiant 1979; Bürgisser [2000, Theorem 2.10]), $(\downarrow f_n^{(4a)})$ is $\mathrm{VNP}_{\mathbb{K}}$-complete under $c$-reductions over every infinite field $\mathbb{K}$.

**Part (b).**
1. Each spanning tree of $K_n$ has $n - 1$ edges, so $T_n$ is homogeneous of degree $n - 1$, pure, multilinear, and $\{0,1\}$-valued. By Kirchhoff's Matrix-Tree Theorem, $T_n(\mathbf{x}) = \det(L^{(n)}(\mathbf{x}))$ in $\mathbb{Z}[\mathbf{x}]$, where $L^{(n)}(\mathbf{x})$ is the $(n - 1) \times (n - 1)$ principal minor of the weighted Laplacian of $K_n$ ($L_{ii} = \sum_{j \neq i} x_{\{i,j\}}$, $L_{ij} = -x_{\{i,j\}}$ for $i \neq j$). By Berkowitz's division-free determinant algorithm (over $\mathbb{Z}$, hence over every field $\mathbb{K}$), $(T_n) \in \mathrm{VBP}_{\mathbb{K}} \subseteq \mathrm{VP}_{\mathbb{K}}$.
2. Every subgraph of a spanning tree is acyclic, and every acyclic edge set (forest) $F \subseteq E(K_n)$ with $c$ connected components extends to a spanning tree of $K_n$ by adding $c - 1$ edges connecting the components. Hence $(\downarrow T_n)(\mathbf{x}) = F_n^{\mathrm{forest}}(\mathbf{x})$. Because acyclicity of $F \subseteq E(K_n)$ is decidable in $\mathrm{P}$ (e.g., DFS/BFS), Valiant's criterion (Bürgisser [2000, Proposition 2.20]) places $(F_n^{\mathrm{forest}}) \in \mathrm{VNP}_{\mathbb{K}}$ over every field $\mathbb{K}$.

   To prove $\mathrm{VNP}_{\mathbb{K}}$-hardness when $\mathbb{K}$ is infinite and $\mathrm{char}(\mathbb{K}) \neq 2$, let $n \ge 1$ and partition the vertices of $K_{2n+1}$ into $L = \{1,\dots,n\}$, $R = \{n+1,\dots,2n\}$, and an apex vertex $a = 2n + 1$. Define the substitution $\sigma(X)$ on $E(K_{2n+1})$ by:
   - $x_{\{i, n+j\}} := X_{i, j}$ for $1 \le i, j \le n$;
   - $x_{\{a, v\}} := -1$ for $1 \le v \le 2n$;
   - $x_{\{u, v\}} := 0$ for all edges inside $L$ or inside $R$.

   Let $Q_n(X) := (\downarrow T_{2n+1})(\sigma(X))$. Every nonzero-weight forest $F$ decomposes uniquely as $F = F_0 \cup \{\{a, v\} : v \in S\}$ with $F_0 \subseteq E(K_{n,n})$ and $S \subseteq [2n]$. Such $F$ is acyclic if and only if $F_0$ is acyclic and $|S \cap C| \le 1$ for every connected component $C$ of $([2n], F_0)$: indeed, any cycle in $F$ must pass through $a$ using two distinct edges $\{a, u\}, \{a, v\}$ whose endpoints are joined by a path in $F_0$. Summing $(-1)^{|S|}$ over all valid $S$ for a fixed forest $F_0 \subseteq E(K_{n,n})$ with connected components $C_1, \dots, C_c$ ($c = 2n - |F_0|$) gives:
   $$Q_n(X) = \sum_{\substack{F_0 \subseteq E(K_{n,n}) \\ F_0 \text{ acyclic}}} \left(\prod_{r=1}^{2n - |F_0|} (1 - |C_r|)\right) \prod_{e \in F_0} X_e.$$
   Consider the degree-$n$ homogeneous component $\mathrm{HC}_n^X(Q_n(X))$, summing over all $n$-edge forests $F_0$ of $K_{n,n}$. Each such $F_0$ has $c = 2n - n = n$ connected components $C_1, \dots, C_n$ satisfying $|C_r| \ge 1$ and $\sum_{r=1}^n |C_r| = 2n$. If any component has $|C_r| = 1$, then $1 - |C_r| = 0$ kills the term. Otherwise $|C_r| \ge 2$ for all $r = 1,\dots,n$, which together with $\sum_{r=1}^n |C_r| = 2n$ forces $|C_r| = 2$ for every $r$; hence $F_0$ is a perfect matching of $K_{n,n}$, with coefficient $\prod_{r=1}^n (1 - 2) = (-1)^n$. Therefore, as an exact polynomial identity in $\mathbb{Z}[X]$:
   $$\mathrm{HC}_n^X\big((\downarrow T_{2n+1})(\sigma(X))\big) = (-1)^n \mathrm{Per}_n(X).$$
   Since every forest on $2n$ vertices has at most $2n - 1$ edges, $\deg_X(Q_n) \le 2n - 1$. Over any infinite field $\mathbb{K}$, Vandermonde interpolation on $2n$ distinct scalars extracts $\mathrm{HC}_n^X(Q_n(X))$ using $2n$ oracle calls to $\downarrow T_{2n+1}$ and $O(n^3)$ arithmetic gates, proving $(\mathrm{Per}_n) \le_c (\downarrow T_n)$. Since $(\mathrm{Per}_n)$ is $\mathrm{VNP}_{\mathbb{K}}$-complete whenever $\mathrm{char}(\mathbb{K}) \neq 2$ (Valiant 1979; Bürgisser [2000, Theorem 2.10]), $(\downarrow T_n)$ is $\mathrm{VNP}_{\mathbb{K}}$-complete under $c$-reductions.

**Part (c).**
- ($\Leftarrow$) If $\mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$, then every $(f_n) \in \mathrm{VP}_{\mathbb{K}}$ with $(\downarrow f_n) \in \mathrm{VNP}_{\mathbb{K}}$ satisfies $(\downarrow f_n) \in \mathrm{VP}_{\mathbb{K}}$, so $(\downarrow f_n) \le_c (f_n)$ via an oracle-free polynomial-size circuit.
- ($\Rightarrow$) Applying the hypothesis to the pure family $(f_n^{(4a)}) \in \mathrm{VP}_{\mathbb{K}}$ from Part (a) gives $(\downarrow f_n^{(4a)}) \le_c (f_n^{(4a)}) \in \mathrm{VP}_{\mathbb{K}}$. Since $\mathrm{VP}_{\mathbb{K}}$ is closed under $\le_c$ and $(\downarrow f_n^{(4a)})$ is $\mathrm{VNP}_{\mathbb{K}}$-complete under $\le_c$, it follows that $\mathrm{VNP}_{\mathbb{K}} \subseteq \mathrm{VP}_{\mathbb{K}}$, i.e. $\mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$. $\square$

---

## 7. Theorem 3: Explicit Pure $\mathrm{VNP}$-Complete Family with Easy Son (Direction 1 over Every Infinite Field $\mathbb{K}$)

**Theorem 3.** *Let $\mathbb{K}$ be any infinite field (of any characteristic, including $\mathbb{Q}, \mathbb{R}, \mathbb{C}, \overline{\mathbb{F}_p}$). For $n \ge 2$, introduce $M := 2n + 3\binom{n}{2}$ variables: $\mathbf{x} = (x_1,\dots,x_n)$, $\bar{\mathbf{x}} = (\bar{x}_1,\dots,\bar{x}_n)$, $\mathbf{y} = (y_e)_{e \in E(K_n)}$, $\bar{\mathbf{y}} = (\bar{y}_e)_{e \in E(K_n)}$, and $\mathbf{z} = (z_e)_{e \in E(K_n)}$, and set $D := n + \binom{n}{2}$. For each $e = \{u,v\} \in E(K_n)$, define the homogeneous degree-$D$ polynomial*
$$P_e(\mathbf{x}, \bar{\mathbf{x}}, \mathbf{y}, \bar{\mathbf{y}}) := \bar{x}_u \bar{x}_v \left(\prod_{w \in [n] \setminus \{u,v\}} (x_w + \bar{x}_w)\right) \cdot \bar{y}_e \left(\prod_{e' \in E(K_n) \setminus \{e\}} (y_{e'} + \bar{y}_{e'})\right),$$
*set $f_n^{(3)}(\mathbf{x}, \bar{\mathbf{x}}, \mathbf{y}, \bar{\mathbf{y}}, \mathbf{z}) := \sum_{e \in E(K_n)} z_e P_e(\mathbf{x}, \bar{\mathbf{x}}, \mathbf{y}, \bar{\mathbf{y}})$, and define*
$$g_n := f_n^{(3)} + \big(e_D - \partial f_n^{(3)}\big),$$
*where $e_D$ is the degree-$D$ elementary symmetric polynomial in all $M$ variables and $\partial f_n^{(3)} := \mathrm{HC}_D(\downarrow f_n^{(3)})$. Then:*
1. *Every $g_n$ is a **pure** multilinear $\{0,1\}$-polynomial, and $(g_n) \in \mathrm{VNP}_{\mathbb{K}}$.*
2. *Its hereditary son $(\downarrow g_n) = f_n^{(3)} + \sum_{j=0}^D e_j$ lies in $\mathrm{VBP}_{\mathbb{K}} \subseteq \mathrm{VP}_{\mathbb{K}}$ (circuit size $O(n^4)$ over every field $\mathbb{K}$).*
3. *$(g_n)$ is **$\mathrm{VNP}_{\mathbb{K}}$-complete** under $c$-reductions over every infinite field $\mathbb{K}$.*
4. *Consequently, over every infinite field $\mathbb{K}$:*
   $$\Big(\forall \text{ pure multilinear } \{0,1\}\text{-family } (g_n) \in \mathrm{VNP}_{\mathbb{K}},\; (g_n) \le_c (\downarrow g_n)\Big) \iff \mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}.$$

**Proof.**

**1. Purity, $\{0,1\}$-ness, and $\downarrow g_n \in \mathrm{VBP}_{\mathbb{K}} \subseteq \mathrm{VP}_{\mathbb{K}}$.**
Each $P_e$ is a product of $D$ linear forms on pairwise disjoint variable sets (each $\{0,1\}$-valued), so $P_e$ is homogeneous of degree $D$, multilinear, with $\{0,1\}$ coefficients. Because the variables $z_e$ ($e \in E(K_n)$) are distinct, $f_n^{(3)} = \sum_{e \in E(K_n)} z_e P_e$ is homogeneous of degree $D + 1$, multilinear, with $\{0,1\}$ coefficients. By the exact same proof as Lemma 1(2)–(3) (noting $D = n + \binom{n}{2} < 2n + 3\binom{n}{2} = M$), $g_n = f_n^{(3)} + (e_D - \partial f_n^{(3)})$ is **pure**, multilinear, with $\{0,1\}$ coefficients, and its hereditary son is
$$\downarrow g_n = f_n^{(3)} + \sum_{j = 0}^{D} e_j.$$
For circuit complexity over any field $\mathbb{K}$: $f_n^{(3)}$ is a sum of $\binom{n}{2}$ products of $D + 1$ variables/2-variable sums (an explicit depth-$3$ formula / ABP of size $O(n^4)$), and $\sum_{j=0}^D e_j(v_1,\dots,v_M)$ is computed by the standard Ben-Or / dynamic-programming ABP $E(i, j) = E(i-1, j) + v_i E(i-1, j-1)$ ($0 \le i \le M$, $0 \le j \le D$) of size $O(M D) = O(n^4)$. Hence $(\downarrow g_n) \in \mathrm{VBP}_{\mathbb{K}} \subseteq \mathrm{VP}_{\mathbb{K}}$.

**2. Explicit membership $(g_n) \in \mathrm{VNP}_{\mathbb{K}}$ (over every field $\mathbb{K}$).**
Since $f_n^{(3)}, e_D \in \mathrm{VP}_{\mathbb{K}} \subseteq \mathrm{VNP}_{\mathbb{K}}$, it suffices to show $(\partial f_n^{(3)}) \in \mathrm{VNP}_{\mathbb{K}}$. Partition $\mathrm{supp}(\partial f_n^{(3)})$ into two disjoint parts according to whether a $D$-element support $S$ contains a $z$-variable:
- **Case 1 ($S$ contains no $z$-variable):** $S \in \mathrm{supp}(\partial f_n^{(3)})$ iff $\exists e \in E(K_n)$ with $S \cup \{z_e\} \in \mathrm{supp}(f_n^{(3)})$, i.e., $S \in \bigcup_{e \in E(K_n)} \mathrm{supp}(P_e)$. Every such $S$ picks exactly one of $\{x_w, \bar{x}_w\}$ for each $w \in [n]$ (indicator $\alpha_w \in \{0,1\}$: $1$ for $x_w$, $0$ for $\bar{x}_w$) and exactly one of $\{y_{e'}, \bar{y}_{e'}\}$ for each $e' \in E(K_n)$ (indicator $\beta_{e'} \in \{0,1\}$: $1$ for $y_{e'}$, $0$ for $\bar{y}_{e'}$), subject to $\exists e = \{u,v\} \in E(K_n)$ with $\alpha_u = \alpha_v = \beta_e = 0$. Over $\mathbb{Z}$ (and every field $\mathbb{K}$), the polynomial
  $$\Phi_n(\alpha, \beta) := 1 - \prod_{e = \{u,v\} \in E(K_n)} \Big(1 - (1 - \alpha_u)(1 - \alpha_v)(1 - \beta_e)\Big)$$
  evaluates on $\{0,1\}^D$ to $1$ if such an edge $e$ exists and $0$ otherwise, and has circuit size $O(n^2)$ and degree $3\binom{n}{2}$. Therefore
  $$(\partial f_n^{(3)})_{\mathrm{case1}} = \sum_{\alpha \in \{0,1\}^n} \sum_{\beta \in \{0,1\}^{\binom{n}{2}}} \Phi_n(\alpha, \beta) \left(\prod_{w=1}^n \big(\alpha_w x_w + (1 - \alpha_w)\bar{x}_w\big)\right)\left(\prod_{e \in E(K_n)} \big(\beta_e y_e + (1 - \beta_e)\bar{y}_e\big)\right) \in \mathrm{VNP}_{\mathbb{K}}.$$
- **Case 2 ($S$ contains some $z_e$):** Because every monomial of $f_n^{(3)}$ has degree $1$ in $\mathbf{z}$, $S$ contains a unique $z_e$, and $S \setminus \{z_e\} \in \mathrm{supp}(\partial P_e)$. Write $P_e = \prod_{b=1}^D L_{e,b}$ as the product of its $D$ linear factors on pairwise disjoint variable supports. Deleting one variable from a monomial of $P_e$ omits a unique factor $L_{e,a}$, so $\partial P_e = \sum_{a=1}^D \prod_{b \neq a} L_{e,b}$ as an exact identity in $\mathbb{Z}[\mathbf{x}, \bar{\mathbf{x}}, \mathbf{y}, \bar{\mathbf{y}}]$. Thus
  $$(\partial f_n^{(3)})_{\mathrm{case2}} = \sum_{e \in E(K_n)} z_e \sum_{a=1}^D \prod_{b \neq a} L_{e,b} \in \mathrm{VP}_{\mathbb{K}} \subseteq \mathrm{VNP}_{\mathbb{K}}$$
  (circuit size $O(n^6)$).

Combining both cases gives $\partial f_n^{(3)} = (\partial f_n^{(3)})_{\mathrm{case1}} + (\partial f_n^{(3)})_{\mathrm{case2}} \in \mathrm{VNP}_{\mathbb{K}}$, hence $(g_n) \in \mathrm{VNP}_{\mathbb{K}}$.

**3. $\mathrm{VNP}_{\mathbb{K}}$-completeness of $(g_n)$ under $\le_c$.**
Setting $\mathbf{z} = \mathbf{0}$ in $g_n$ annihilates both $f_n^{(3)}$ and $(\partial f_n^{(3)})_{\mathrm{case2}}$, yielding
$$g_n(\mathbf{x}, \bar{\mathbf{x}}, \mathbf{y}, \bar{\mathbf{y}}, \mathbf{0}) = e_D(\mathbf{x}, \bar{\mathbf{x}}, \mathbf{y}, \bar{\mathbf{y}}) - (\partial f_n^{(3)})_{\mathrm{case1}}(\mathbf{x}, \bar{\mathbf{x}}, \mathbf{y}, \bar{\mathbf{y}}).$$
Since $e_D(\mathbf{x}, \bar{\mathbf{x}}, \mathbf{y}, \bar{\mathbf{y}})$ has circuit size $O(n^4)$, one oracle call to $g_n$ plus $O(n^4)$ gates computes $(\partial f_n^{(3)})_{\mathrm{case1}}(\mathbf{x}, \bar{\mathbf{x}}, \mathbf{y}, \bar{\mathbf{y}})$. Now substitute $\bar{x}_w = 1$ for all $w \in [n]$ and $\bar{y}_e = 1$ for all $e \in E(K_n)$. Because every monomial of $(\partial f_n^{(3)})_{\mathrm{case1}}$ encodes a unique pair $(I, Y) \subseteq [n] \times E(K_n)$ (via $I = \{w : \alpha_w = 1\}$, $Y = \{e : \beta_e = 1\}$) satisfying $\exists e \notin Y : e \cap I = \emptyset$, setting $\bar{\mathbf{x}} = \mathbf{1}, \bar{\mathbf{y}} = \mathbf{1}$ causes zero collisions and recovers **exact** equality:
$$(\partial f_n^{(3)})_{\mathrm{case1}}(\mathbf{x}, \mathbf{1}, \mathbf{y}, \mathbf{1}) = \sum_{\substack{I \subseteq [n],\; Y \subseteq E(K_n) \\ \exists e \notin Y : e \cap I = \emptyset}} x^I y^Y = (\downarrow f_n^{(4a)})(\mathbf{x}, \mathbf{y}).$$
Thus $(\downarrow f_n^{(4a)}) \le_c (g_n)$. By Theorem 4(a), $(\downarrow f_n^{(4a)})$ is $\mathrm{VNP}_{\mathbb{K}}$-complete under $\le_c$ over every infinite field $\mathbb{K}$, so by transitivity of $\le_c$, $(g_n)$ is $\mathrm{VNP}_{\mathbb{K}}$-complete under $\le_c$.

**4. Exact Equivalence.**
- ($\Leftarrow$) If $\mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$, then every pure $(g_n) \in \mathrm{VNP}_{\mathbb{K}}$ lies in $\mathrm{VP}_{\mathbb{K}}$, so $(g_n) \le_c (\downarrow g_n)$ with $0$ oracle calls.
- ($\Rightarrow$) Applying $(g_n) \le_c (\downarrow g_n)$ to the explicit pure family $(g_n) \in \mathrm{VNP}_{\mathbb{K}}$ constructed above, since $(\downarrow g_n) \in \mathrm{VP}_{\mathbb{K}}$ and $\mathrm{VP}_{\mathbb{K}}$ is closed under $\le_c$, we obtain $(g_n) \in \mathrm{VP}_{\mathbb{K}}$. By $\mathrm{VNP}_{\mathbb{K}}$-completeness of $(g_n)$ under $\le_c$, this implies $\mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$. $\square$

---

## 8. Exact Mechanical Verification (`verify.py`)

Running `.venv/bin/python -W error -u targets/de-rugy-altherre-1210.7641-hereditary-son/verify.py` executes six independent exact-arithmetic checks (pure stdlib `ast`, `fractions`, `itertools`, `pathlib`; zero floating-point literals or calls, zero `ast.Div` `/`, exit code `0`):

1. **`CHECK_0_AST_ZERO_FLOAT_AND_TRUEDIV_OK`:** Self-AST audit confirming zero `ast.Div` (`/`), zero float/complex constants, and zero `float()`/`complex()` calls.
2. **`CHECK_1_UNIVERSAL_DUALITY_OK`:** Exhaustive verification of Lemma 1 over all $2^6 = 64$ binary homogeneous degree-$2$ polynomials $h$ at $n = 2$ plus $12$ diverse polynomials at $n = 3$ (purity, $\{0,1\}$-ness, exact $\downarrow g_h = f_h + \sum_{j \le n} e_j$, and exact $z_1 = z_2 = 0$ Hadamard identities).
3. **`CHECK_2_RANK_FOURIER_AND_THRESHOLDS_OK`:**
   - Exact Gaussian elimination verifying Lemma 2 ($\mathrm{rank}_{\mathbb{F}}(\sum_b v_b M(R_b)) \ge 2^{n-m}$) over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5, \mathbb{Q}$ for $(n,m) \in \{(2,1),(3,1),(3,2),(4,1),(4,2)\}$ and Lemma 3 ($\mathrm{rank}_{\mathbb{F}}(M(E_{\mathbf{w}})) \le n + 1$ plus exact rank-$1$ decomposition) for $n \in \{2,3,4\}$.
   - Exact verification of Lemma 4 over $\mathbb{F}_2$ (all $16$ query points $\mathbf{w} \in \mathbb{F}_2^4$ across all $64$ binary polynomials $h$) and over $\mathbb{F}_3$ via exact cyclotomic arithmetic in $\mathbb{Z}[\zeta_3]$ (verifying the exact Fourier expansion and exact norm-vs-rank bound $|\mathbb{E}_h[\chi_3(L_{u,v}(h))]|^2 = 4^{-\mathrm{nnz}(a)} \le 4^{-\mathrm{rank}(M(a))}$).
   - Exact integer verification of Lemma 5 ($m \in \{500, 501, 1000, 10000\}$) and non-asymptotic threshold inequalities of Theorem 1 ($q \in \{2,3,4,5,7,8,9\}$, all $n \in [164, 200]$) and Theorem 2 (all $n \in [325, 360]$).
4. **`CHECK_3_THM4A_AND_CLIQUE_PROJECTIONS_OK`:** Exact symbolic verification of Theorem 4(a) for $n = 2, 3, 4$ ($f_n^{(4a)}$, $\downarrow f_n^{(4a)}$, $H_n$, $\mathrm{VNP}$ Boolean-witness identity, exact `Fraction` double-Vandermonde extraction of $\mathrm{Clique}_{n,k}$ and $\mathrm{GF}(K_n, \mathrm{clique})$) and exact symbolic verification of Lemma 6 ($\mathrm{HC}_m = \mathrm{Clique}_{(m-1)^2+2, m+1}(\mathbf{y}(X))$ for $m = 2, 3, 4$; $\mathrm{Per}_m = \mathrm{Clique}_{m^2+1, m+1}(\mathbf{y}(X))$ for $m = 2, 3$).
5. **`CHECK_4_THM3_EXPLICIT_PURE_FAMILY_OK`:** Exact symbolic verification of Theorem 3 for $n = 2, 3$ ($f_n^{(3)}$, exact $\mathrm{VNP}$ Case 1 + Case 2 decomposition of $\partial f_n^{(3)}$, purity and $\{0,1\}$-ness of $g_n$, exact $\downarrow g_n = f_n^{(3)} + \sum_{j \le D} e_j$, and exact recovery of $\downarrow f_n^{(4a)}$ from $g_n$).
6. **`CHECK_5_KIRCHHOFF_TREES_VS_FORESTS_OK`:** Exact symbolic verification of Theorem 4(b): Kirchhoff's Matrix-Tree Theorem $\det(L^{(n)}(\mathbf{x})) = T_n(\mathbf{x})$ ($n = 2, 3, 4$ symbolically; $n = 5$ on exact rationals), exact $\downarrow T_n = F_n^{\mathrm{forest}}$ ($n = 2, 3, 4$), and exact brute-force + component-formula + $2n$-node `Fraction` Vandermonde verification of $\mathrm{HC}_n^X((\downarrow T_{2n+1})(\sigma(X))) = (-1)^n \mathrm{Per}_n(X)$ for $n = 1, 2, 3$.

---

## 9. References

1. N. de Rugy-Altherre, *"A Dichotomy Theorem for Homomorphism Polynomials"*, `arXiv:1210.7641v1` [cs.CC], 29 Oct 2012.
2. P. Bürgisser, *Completeness and Reduction in Algebraic Complexity Theory*, Algorithms and Computation in Mathematics, Vol. 7, Springer, 2000 (Theorem 2.10, Proposition 2.20, Definition 5.14).
3. L. G. Valiant, *"Completeness classes in algebra"*, Proc. 11th ACM STOC, 1979, pp. 249–261.
4. S. J. Berkowitz, *"On computing the determinant in small parallel time using a small number of processors"*, Information Processing Letters 18 (1984), pp. 147–150.
