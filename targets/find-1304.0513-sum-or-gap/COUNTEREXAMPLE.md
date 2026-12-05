# Refutation of the Kronecker Direct-Sum Question for `SUM`-Circuits (`arXiv:1304.0513v1` / *JCSS* 2016)

- **Target:** `targets/find-1304.0513-sum-or-gap`
- **Primary Source:** Magnus G. Find, Mika Göös, Matti Järvisalo, Petteri Kaski, Mikko Koivisto, Janne H. Korhonen, *"Separating OR, SUM, and XOR circuits"*, `arXiv:1304.0513v1` [cs.CC] (Apr 2013) / *J. Comput. Syst. Sci.* 82(5):793–801 (Aug 2016), DOI `10.1016/j.jcss.2016.01.001`.
- **Question Settled (`journal-article_flatten.tex`, Section 3.3, L395–397):**
  > **Question 1:** *"Do we have $C_{\mathrm{SUM}}(B \otimes A) \ge \mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A)$ for all $A, B$?"*
- **Answer:** **NO.** We give an explicit, self-contained finite counterexample (in both unequal-size and equal-size square forms, with no zero rows or columns) achieving strict violation already at size $124{,}035 \times 124{,}035$ (prime $q = 157$), and prove the exact asymptotic limit characterization
  $$\lim_{q \to \infty} \frac{C_{\mathrm{SUM}}(B \otimes (A \otimes H_q))}{\mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A \otimes H_q)} \;=\; \frac{\mathrm{rank}_{\mathrm{SUM}}(B \otimes A)}{\mathrm{rank}_{\mathrm{SUM}}(B) \cdot \mathrm{rank}_{\mathrm{SUM}}(A)},$$
  showing that the direct-sum ratio drops at least to $24/25 = 0.96$ (and in general to the binary-rank submultiplicativity ratio).
- **Scope Note on the Second Open Problem in `TARGET.md`:** Find et al.'s main separation conjecture $\operatorname{gap}_{\mathrm{SUM}/\mathrm{OR}}(n) = n^{1 - o(1)}$ (`L255–256`) remains **open**; in Section 5 below we record an exact structural lemma (Unambiguous $T$-Frontier Partition Lemma) and prove that no single-threshold frontier cut can yield a super-$\widetilde{\Omega}(n)$ `SUM`-circuit lower bound on the non-tensor candidate $M = R \cdot_{\mathbb{B}} L^\top$.
- **Independent Verification:** [`verify.py`](verify.py) (pure Python stdlib, AST-audited zero float literals, zero `float()`, zero `ast.Div` `/`, `EXIT=0`).

---

## 1. Definitions and Conventions (Verbatim from `arXiv:1304.0513v1`)

1. **`SUM`-Circuits (`L202`, `L273`):** A circuit $\mathcal{C}$ is a directed acyclic graph whose in-degree-$0$ vertices are *input gates* and all other vertices are *arithmetic gates*, with designated *output gates* among the arithmetic gates. Its size $|\mathcal{C}|$ is the number of edges (*wires*). For a Boolean matrix $M \in \{0, 1\}^{m \times n}$, a `SUM`-circuit computing $y = M x$ over $(\mathbb{N}, +, \cdot)$ has at most one directed path from any input gate $x_j$ to any output gate $y_i$, and has such a path if and only if $M_{i, j} = 1$. The minimum wire count of such a circuit is denoted $C_{\mathrm{SUM}}(M)$.
2. **Partition / Binary Rank $\mathrm{rank}_{\mathrm{SUM}}(M)$ (`L366`):** $\mathrm{rank}_{\mathrm{SUM}}(M)$ is the minimum $r$ such that $M = P Q^\top$ over $(\mathbb{N}, +, \cdot)$ for matrices $P \in \mathbb{N}^{m \times r}$, $Q \in \mathbb{N}^{n \times r}$. Because $M \in \{0, 1\}^{m \times n}$ and entries of $P, Q$ are nonnegative integers, every column of $P$ and $Q$ that contributes a nonzero product to $P Q^\top$ must be a $\{0, 1\}$-vector (any entry $\ge 2$ paired with a positive entry produces an entry $\ge 2$ in $M$). Hence $\mathrm{rank}_{\mathrm{SUM}}(M)$ equals the minimum number of pairwise disjoint all-1 combinatorial rectangles partitioning the $1$-entries of $M$ (also known as the *binary rank* or *biclique partition number*).
3. **Kronecker Product (`L347–363`):** For $B \in \{0, 1\}^{m_1 \times n_1}$ and $A \in \{0, 1\}^{m_2 \times n_2}$, $B \otimes A \in \{0, 1\}^{(m_1 m_2) \times (n_1 n_2)}$ has entry $(B \otimes A)_{(a, i), (b, j)} = B_{a, b} A_{i, j}$. Note that $\otimes$ is strictly associative: $(B \otimes A) \otimes H = B \otimes (A \otimes H)$ entry-by-entry with no row or column permutation needed.
4. **$(1, 1)$-Free Matrices (`L297–299`):** A Boolean matrix $H$ is *$(1, 1)$-free* if it contains no $2 \times 2$ all-1 submatrix. Let $|H|$ denote the number of $1$-entries of $H$.

---

## 2. Main Theorems

### Theorem 1 (Explicit Finite Square Refutation of Find et al. Question 1)
Let $B \in \{0, 1\}^{5 \times 5}$ be the $5 \times 5$ matrix obtained by deleting one column from Watson's $5 \times 6$ matrix (Watson 2016, Theorem 2(2)):
$$B \;=\; \begin{pmatrix}
1 & 1 & 1 & 0 & 0 \\
1 & 0 & 0 & 1 & 1 \\
0 & 1 & 0 & 1 & 0 \\
0 & 0 & 1 & 0 & 1 \\
1 & 1 & 1 & 1 & 1
\end{pmatrix}.$$
For any prime power $q$, let $H_q \in \{0, 1\}^{N \times N}$ ($N = q^2 + q + 1$) be the point-line incidence matrix of the finite projective plane $\mathrm{PG}(2, q)$. Set
$$A_q \;:=\; B \otimes H_q \;\in\; \{0, 1\}^{(5N) \times (5N)}, \qquad\qquad \widetilde{B}_q \;:=\; I_N \otimes B \;\in\; \{0, 1\}^{(5N) \times (5N)}.$$
Then $\mathrm{rank}_{\mathrm{SUM}}(B) = 5$, $\mathrm{rank}_{\mathrm{SUM}}(\widetilde{B}_q) = 5N$, $\mathrm{rank}_{\mathrm{SUM}}(B \otimes B) \le 24$, and for every prime power $q \ge 157$ (in particular, the prime $q = 157$, where $N = 24{,}807$ and $5N = 124{,}035$):

1. **(Unequal-size square counterexample $(B, A_q)$):**
   $$C_{\mathrm{SUM}}(B \otimes A_q) \;\le\; \bigl(24 (q + 1) + 157\bigr) N \;<\; 25 (q + 1) N \;\le\; \mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A_q).$$
   At $q = 157$: $C_{\mathrm{SUM}}(B \otimes A_{157}) \le 97{,}962{,}843 < 97{,}987{,}650 \le \mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A_{157})$ (strict gap of at least $24{,}807$ wires).

2. **(Equal-size square counterexample $(\widetilde{B}_q, A_q)$, both $(5N) \times (5N)$ with no zero rows or columns):**
   $$C_{\mathrm{SUM}}(\widetilde{B}_q \otimes A_q) \;\le\; \bigl(24 (q + 1) + 157\bigr) N^2 \;<\; 25 (q + 1) N^2 \;\le\; \mathrm{rank}_{\mathrm{SUM}}(\widetilde{B}_q) \cdot C_{\mathrm{SUM}}(A_q).$$
   At $q = 157$ (both matrices $124{,}035 \times 124{,}035$):
   $$C_{\mathrm{SUM}}(\widetilde{B}_{157} \otimes A_{157}) \;\le\; 2{,}430{,}164{,}246{,}301 \;<\; 2{,}430{,}779{,}633{,}550 \;\le\; \mathrm{rank}_{\mathrm{SUM}}(\widetilde{B}_{157}) \cdot C_{\mathrm{SUM}}(A_{157}).$$

3. **(Asymptotic violation ratio):**
   $$\limsup_{q \to \infty} \frac{C_{\mathrm{SUM}}(B \otimes A_q)}{\mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A_q)} \;=\; \limsup_{q \to \infty} \frac{C_{\mathrm{SUM}}(\widetilde{B}_q \otimes A_q)}{\mathrm{rank}_{\mathrm{SUM}}(\widetilde{B}_q) \cdot C_{\mathrm{SUM}}(A_q)} \;\le\; \frac{24}{25} \;=\; 0.96.$$

### Theorem 2 (Exact Asymptotic Equivalence with Binary-Rank Submultiplicativity)
For any two Boolean matrices $B \in \{0, 1\}^{m \times m}$ and $A \in \{0, 1\}^{k \times k}$ having no zero rows or columns, let $H_q \in \{0, 1\}^{N \times N}$ be the incidence matrix of $\mathrm{PG}(2, q)$ ($N = q^2 + q + 1$), and set $A_q := A \otimes H_q$. Then:
$$\lim_{q \to \infty} \frac{C_{\mathrm{SUM}}(B \otimes A_q)}{\mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A_q)} \;=\; \frac{\mathrm{rank}_{\mathrm{SUM}}(B \otimes A)}{\mathrm{rank}_{\mathrm{SUM}}(B) \cdot \mathrm{rank}_{\mathrm{SUM}}(A)}.$$
In particular, an affirmative answer to Find et al.'s Question 1 for all Boolean matrices would imply multiplicativity of binary rank ($\mathrm{rank}_{\mathrm{SUM}}(B \otimes A) = \mathrm{rank}_{\mathrm{SUM}}(B) \cdot \mathrm{rank}_{\mathrm{SUM}}(A)$ for all $A, B$), and conversely every witness to strict submultiplicativity of binary rank yields a family of explicit counterexamples to Question 1.

*(Remark on literature context: non-multiplicativity of binary rank for Watson's $5 \times 5$ matrix $B$ — $\mathrm{rank}_{\mathrm{SUM}}(B) = 5$ vs. $\mathrm{rank}_{\mathrm{SUM}}(B \otimes B) \le 24$ — was discovered in 2026 by Shitov and independently Poindexter, with Obuchi showing $\lim_k \mathrm{rank}_{\mathrm{SUM}}(B^{\otimes k})^{1/k} = 4$; by Theorem 2, the latter further implies $\inf_{A, B} C_{\mathrm{SUM}}(B \otimes A)/(\mathrm{rank}_{\mathrm{SUM}}(B) C_{\mathrm{SUM}}(A)) \le 4/5$. Every theorem proved here is 100% self-contained and verified directly from our explicit 24-rectangle partition below.)*

---

## 3. Complete Self-Contained Proof of Theorems 1 and 2

We break the proof into five elementary, self-contained lemmas.

### Lemma 1 (Projective Plane Incidence Matrix $H_q$)
For every prime power $q$, the point-line incidence matrix $H_q \in \{0, 1\}^{N \times N}$ of $\mathrm{PG}(2, q)$ (where $N = q^2 + q + 1$) satisfies:
1. Every row and every column of $H_q$ has weight exactly $q + 1$, hence $|H_q| = (q + 1) N$.
2. $H_q$ is $(1, 1)$-free.

**Proof.** Identify the $N = (q^3 - 1)/(q - 1) = q^2 + q + 1$ points and lines of $\mathrm{PG}(2, q)$ with the $1$-dimensional and $2$-dimensional subspaces of $\mathbb{F}_q^3$, respectively, represented canonically by the $N$ normalized vectors $(1, a, b)$, $(0, 1, b)$, $(0, 0, 1)$ ($a, b \in \mathbb{F}_q$), with $(H_q)_{\mathbf{v}, \mathbf{u}} = 1 \iff \mathbf{v} \cdot \mathbf{u} = 0$ in $\mathbb{F}_q$. Each $2$-dimensional subspace contains $(q^2 - 1)/(q - 1) = q + 1$ distinct $1$-dimensional subspaces (and dually each $1$-dimensional subspace lies in $q + 1$ distinct $2$-dimensional subspaces), giving row and column weight $q + 1$ and $|H_q| = (q + 1) N$. For any two distinct $2$-dimensional subspaces $L_1 \ne L_2 \subset \mathbb{F}_q^3$, $\dim(L_1 \cap L_2) = 2 + 2 - 3 = 1$, so any two distinct rows of $H_q$ share **exactly one** $1$-column. Thus $H_q$ contains no $2 \times 2$ all-1 submatrix. $\blacksquare$

---

### Lemma 2 (Self-Contained $(1, 1)$-Free Tensor Lower Bound)
For any Boolean matrix $M \in \{0, 1\}^{m \times n}$ with no zero rows and any $(1, 1)$-free matrix $H \in \{0, 1\}^{N \times N}$ whose every row has weight at least $2$:
$$C_{\mathrm{SUM}}(M \otimes H) \;\ge\; \mathrm{rank}_{\mathrm{SUM}}(M) \cdot |H|.$$

**Proof.** This is the $s = t = 1$ case of Find et al. (`arXiv:1304.0513v1`, Theorem `thm:st-free-lb`, L415–453), verified here for arbitrary (not necessarily equal) dimensions $m, n, N$.

Let $\mathcal{C}$ be any unambiguous `SUM`-circuit computing $M \otimes H$. Matching Section 1, index inputs by $(b, j) \in [n] \times [N]$ and outputs by $(a, i) \in [m] \times [N]$, so $(M \otimes H)_{(a, i), (b, j)} = M_{a, b} H_{i, j}$ and output gate $y_{a, i}$ computes the sum over all $(b, j) \in M_a \times H_i$, where $M_a := \{b \in [n] : M_{a, b} = 1\}$ and $H_i := \{j \in [N] : H_{i, j} = 1\}$. For every gate $g \in V(\mathcal{C})$, let $\mathrm{supp}(g) \subseteq [n] \times [N]$ be the set of inputs having a directed path to $g$ in $\mathcal{C}$.

Define the set of *$1$-wide $H$-column cylinder gates*:
$$F \;:=\; \bigl\{ g \in V(\mathcal{C}) \;:\; \exists j \in [N],\;\; \mathrm{supp}(g) \subseteq [n] \times \{j\} \bigr\}.$$
Every original input gate $x_{b, j}$ has $\mathrm{supp}(x_{b, j}) = \{(b, j)\} \subseteq [n] \times \{j\}$, so $x_{b, j} \in F$. Conversely, for every output gate $y_{a, i}$, we have $|H_i| \ge 2$ and $|M_a| \ge 1$ (since $M$ has no zero rows), so the $[N]$-projection of $\mathrm{supp}(y_{a, i}) = M_a \times H_i$ has size $|H_i| \ge 2$; hence **$y_{a, i} \notin F$**.

Let $W := \{w = (u \to v) \in E(\mathcal{C}) : u \in F,\; v \notin F\}$ be the set of wires crossing from $F$ to $V(\mathcal{C}) \setminus F$. Clearly $|\mathcal{C}| = |E(\mathcal{C})| \ge |W|$.

1. **Unique frontier crossing:** For any $(a, i) \in [m] \times [N]$ and $(b, j) \in M_a \times H_i$, unambiguity of $\mathcal{C}$ gives a *unique* directed path $p = (v_0 \to v_1 \to \dots \to v_\ell)$ from input $v_0 = x_{b, j} \in F$ to output $v_\ell = y_{a, i} \notin F$. Along $p$, $\mathrm{supp}(v_0) \subseteq \mathrm{supp}(v_1) \subseteq \dots \subseteq \mathrm{supp}(v_\ell)$, so the membership predicate $v_r \in F$ is monotone from true to false along $p$; hence $p$ contains a **unique** edge $w = (v_r \to v_{r+1}) \in W$.

2. **Disjointness across rows $i \in [N]$ of $H$:** For $i \in [N]$, let $W(i) \subseteq W$ be the set of wires $w = (u \to v) \in W$ such that $v$ has a directed path to $y_{a, i}$ for at least one $a \in [m]$. Because $v \notin F$, $\mathrm{supp}(v)$ contains two inputs $(b_1, j_1), (b_2, j_2)$ with $j_1 \ne j_2$. Since $v \leadsto y_{a, i}$ in a monotone circuit, $\mathrm{supp}(v) \subseteq \mathrm{supp}(y_{a, i}) = M_a \times H_i$, so $\{j_1, j_2\} \subseteq H_i$. If $w \in W(i) \cap W(i')$ for $i \ne i'$, then $\{j_1, j_2\} \subseteq H_i \cap H_{i'}$, forming a $2 \times 2$ all-1 submatrix $\{i, i'\} \times \{j_1, j_2\}$ in $H$, contradicting $(1, 1)$-freeness of $H$. Thus $W(1), \dots, W(N)$ are pairwise disjoint.

3. **Disjointness across columns $j \in H_i$ and partition of $M$:** Fix $i \in [N]$. For each $j \in H_i$, define $W_j(i) := \{w = (u \to v) \in W(i) : \mathrm{supp}_j(u) \ne \emptyset\}$, where $\mathrm{supp}_j(u) := \{b \in [n] : (b, j) \in \mathrm{supp}(u)\}$. Because $u \in F$, $\mathrm{supp}(u)$ can intersect $[n] \times \{j\}$ for at most one $j \in [N]$; hence the sets $\{W_j(i) : j \in H_i\}$ are pairwise disjoint subsets of $W(i)$.

   For each $w = (u \to v) \in W_j(i)$, define $\mathrm{cosupp}_j(w) := \{a \in [m] : v \leadsto y_{a, i}\}$ and the rectangle
   $$R_j(w) \;:=\; \mathrm{cosupp}_j(w) \times \mathrm{supp}_j(u) \;\subseteq\; [m] \times [n].$$
   - *All-1 in $M$:* If $(a, b) \in R_j(w)$, there is a path $x_{b, j} \leadsto u \xrightarrow{w} v \leadsto y_{a, i}$, so $(M \otimes H)_{(a, i), (b, j)} = 1$, hence $M_{a, b} = 1$.
   - *Exact cover (disjoint partition):* If $M_{a, b} = 1$, then $(b, j) \in M_a \times H_i$, so by (1) the unique path from $x_{b, j}$ to $y_{a, i}$ crosses a unique wire $w \in W$; necessarily $w \in W_j(i)$ and $(a, b) \in R_j(w)$. Conversely, if $(a, b) \in R_j(w_1) \cap R_j(w_2)$ for $w_1, w_2 \in W_j(i)$, there are paths $x_{b, j} \leadsto u_1 \xrightarrow{w_1} v_1 \leadsto y_{a, i}$ and $x_{b, j} \leadsto u_2 \xrightarrow{w_2} v_2 \leadsto y_{a, i}$; by unambiguity of $\mathcal{C}$ these paths are identical, and by (1) their unique edge in $W$ satisfies $w_1 = w_2$.

   Therefore $\{R_j(w) : w \in W_j(i)\}$ is an exact disjoint rectangle partition of $M$, forcing $|W_j(i)| \ge \mathrm{rank}_{\mathrm{SUM}}(M)$.

Summing over the pairwise disjoint families $\{W_j(i) : i \in [N],\; j \in H_i\}$ yields:
$$|\mathcal{C}| \;\ge\; |W| \;\ge\; \sum_{i = 1}^N |W(i)| \;\ge\; \sum_{i = 1}^N \sum_{j \in H_i} |W_j(i)| \;\ge\; \sum_{i = 1}^N |H_i| \cdot \mathrm{rank}_{\mathrm{SUM}}(M) \;=\; \mathrm{rank}_{\mathrm{SUM}}(M) \cdot |H|. \qquad \blacksquare$$

---

### Lemma 3 (3-Layer Unambiguous `SUM`-Circuit Upper Bound)
Let $M \in \{0, 1\}^{m \times n}$ have no zero rows or columns, and suppose $M = P Q^\top$ over $(\mathbb{N}, +, \cdot)$ with $P \in \{0, 1\}^{m \times R}$, $Q \in \{0, 1\}^{n \times R}$ having no zero columns. Let $H \in \{0, 1\}^{N \times N}$ have no zero rows or columns. Then:
$$C_{\mathrm{SUM}}(M \otimes H) \;\le\; R \cdot |H| \;+\; (|P| + |Q|) \cdot N.$$

**Proof.** Construct the explicit 3-layer DAG circuit $\mathcal{C}$ computing $(P \otimes I_N)(I_R \otimes H)(Q^\top \otimes I_N)$:
- **Layer 0 (input gates):** $n N$ input gates $x_{b, j}$ ($b \in [n], j \in [N]$), all of in-degree $0$.
- **Layer 1 (arithmetic gates):** $R N$ gates $u_{c, j}$ ($c \in [R], j \in [N]$), with a wire $x_{b, j} \to u_{c, j}$ whenever $Q_{b, c} = 1$. Since $Q$ has no zero columns, every $u_{c, j}$ has in-degree $\ge 1$. Wire count: $|Q| \cdot N$.
- **Layer 2 (arithmetic gates):** $R N$ gates $w_{c, i}$ ($c \in [R], i \in [N]$), with a wire $u_{c, j} \to w_{c, i}$ whenever $H_{i, j} = 1$. Since $H$ has no zero rows, every $w_{c, i}$ has in-degree $\ge 1$. Wire count: $R \cdot |H|$.
- **Layer 3 (output arithmetic gates):** $m N$ output gates $y_{a, i}$ ($a \in [m], i \in [N]$), with a wire $w_{c, i} \to y_{a, i}$ whenever $P_{a, c} = 1$. Since $M = P Q^\top$ has no zero rows, every $y_{a, i}$ has in-degree $\ge 1$. Wire count: $|P| \cdot N$.

Every wire goes strictly from Layer $\ell$ to Layer $\ell + 1$, so $\mathcal{C}$ is a valid DAG with all non-input vertices having in-degree $\ge 1$. Over $(\mathbb{N}, +, \cdot)$, the number of directed paths from input $x_{b, j}$ to output $y_{a, i}$ is
$$\sum_{c = 1}^R P_{a, c} H_{i, j} Q_{b, c} \;=\; (P Q^\top)_{a, b} H_{i, j} \;=\; M_{a, b} H_{i, j} \;=\; (M \otimes H)_{(a, i), (b, j)} \;\in\; \{0, 1\}.$$
Hence $\mathcal{C}$ is an unambiguous `SUM`-circuit computing $M \otimes H$ with exactly $R \cdot |H| + (|P| + |Q|) \cdot N$ wires. $\blacksquare$

---

### Lemma 4 (Elementary Proof that $\mathrm{rank}_{\mathrm{SUM}}(B) = 5$)
For Watson's $5 \times 5$ matrix
$$B \;=\; \begin{pmatrix}
1 & 1 & 1 & 0 & 0 \\
1 & 0 & 0 & 1 & 1 \\
0 & 1 & 0 & 1 & 0 \\
0 & 0 & 1 & 0 & 1 \\
1 & 1 & 1 & 1 & 1
\end{pmatrix},$$
we have $\mathrm{rank}_{\mathrm{SUM}}(B) = 5$.

**Proof.** Partitioning $B$ into its $5$ rows gives $\mathrm{rank}_{\mathrm{SUM}}(B) \le 5$. Suppose for contradiction that $B$ admits a partition into $4$ nonempty all-1 rectangles $R_t = U_t \times V_t$ ($t \in \{1, 2, 3, 4\}$). Let $T := B[\{1, 2, 3, 4\}, [5]]$ be the top $4 \times 5$ submatrix ($|T| = 10$). Note that $T$ is the vertex-edge incidence matrix of the simple graph $K_4 \setminus \{34\}$, so every column of $T$ has weight $2$ and $T$ is $(1, 1)$-free; in particular, for every $t \in [4]$, either $|V_t| = 1$ (*narrow*, covering at most $2$ ones of $T$) or $|V_t| \ge 2$ (*wide*, touching at most $1$ row of $T$, and covering at most $3$ ones of $T$). Let $a \in \{0, 1, 2, 3, 4\}$ be the number of narrow rectangles among $R_1, R_2, R_3, R_4$:
- **$a = 0$ (4 wide rectangles):** Each of the $4$ wide rectangles touches at most one row of $T$, and $T$ has $4$ nonempty rows, so each row of $T$ is covered by a single wide rectangle. Thus the column sets are forced to be $V_1 = \{1, 2, 3\}$, $V_2 = \{1, 4, 5\}$, $V_3 = \{2, 4\}$, $V_4 = \{3, 5\}$. To partition Row $5 = \{1, 2, 3, 4, 5\}$, a pairwise disjoint subfamily of $\{V_1, V_2, V_3, V_4\}$ must have union $\{1, 2, 3, 4, 5\}$; however, $\{1, 2, 3\}$ leaves $\{4, 5\}$ (which contains no $V_t$), $\{1, 4, 5\}$ leaves $\{2, 3\}$ (which contains no $V_t$), and omitting both leaves column $1$ uncovered. Contradiction.
- **$a = 1$ (1 narrow, 3 wide):** The single narrow rectangle touches at most $1$ entry per row of $T$. Since every row of $T$ has weight $\ge 2$ (`3, 3, 2, 2`), all $4$ rows of $T$ retain uncovered $1$-entries and must each be touched by a wide rectangle — impossible with only $3$ wide rectangles.
- **$a = 2$ (2 narrow, 2 wide):** The $2$ wide rectangles touch at most $2$ rows of $T$, leaving at least $2$ rows of $T$ to be covered entirely by the $2$ narrow rectangles (which occupy at most $2$ columns). The only rows of $T$ of weight $\le 2$ are Row $3 = \{2, 4\}$ and Row $4 = \{3, 5\}$, whose union has size $4 > 2$. Contradiction.
- **$a = 3$ (3 narrow, 1 wide):** Total $1$-entries of $T$ covered is at most $3 \cdot 2 + 1 \cdot 3 = 9 < 10 = |T|$. Contradiction.
- **$a = 4$ (4 narrow):** Total $1$-entries of $T$ covered is at most $4 \cdot 2 = 8 < 10 = |T|$. Contradiction.

Hence $\mathrm{rank}_{\mathrm{SUM}}(B) = 5$. $\blacksquare$

---

### Lemma 5 (Explicit 24-Rectangle Exact Partition of $B \otimes B$ with $|P| + |Q| = 157$)
Indexing rows and columns of $B \otimes B \in \{0, 1\}^{25 \times 25}$ by $5 i_1 + i_2 \in \{0, \dots, 24\}$ ($i_1, i_2 \in \{0, \dots, 4\}$), the following $24$ all-1 rectangles $R_c = U_c \times V_c$ ($c = 0, \dots, 23$) form an **exact pairwise-disjoint partition** of the $225$ ones of $B \otimes B$, with $|P| = \sum_{c=0}^{23} |U_c| = 59$, $|Q| = \sum_{c=0}^{23} |V_c| = 98$, and $|P| + |Q| = 157$:

| $c$ | Row set $U_c \subseteq \{0, \dots, 24\}$ | Column set $V_c \subseteq \{0, \dots, 24\}$ | $|U_c|$ | $|V_c|$ | $|U_c||V_c|$ |
|---:|---|---|---:|---:|---:|
| 0 | $\{0\}$ | $\{0, 1, 2, 5, 6, 7, 10, 11, 12\}$ | 1 | 9 | 9 |
| 1 | $\{2, 22\}$ | $\{1, 3, 6, 8, 11, 13\}$ | 2 | 6 | 12 |
| 2 | $\{3, 4, 8, 23\}$ | $\{2, 4\}$ | 4 | 2 | 8 |
| 3 | $\{1\}$ | $\{3, 4, 5, 10\}$ | 1 | 4 | 4 |
| 4 | $\{10, 11, 14, 21\}$ | $\{5, 15\}$ | 4 | 2 | 8 |
| 5 | $\{12\}$ | $\{6, 8, 16, 18\}$ | 1 | 4 | 4 |
| 6 | $\{3, 13, 23\}$ | $\{7, 9\}$ | 3 | 2 | 6 |
| 7 | $\{11, 14, 24\}$ | $\{8, 9, 18, 19\}$ | 3 | 4 | 12 |
| 8 | $\{15, 16, 19, 21\}$ | $\{10, 20\}$ | 4 | 2 | 8 |
| 9 | $\{17\}$ | $\{11, 13, 21, 23\}$ | 1 | 4 | 4 |
| 10 | $\{3, 18, 23\}$ | $\{12, 14\}$ | 3 | 2 | 6 |
| 11 | $\{16, 19, 24\}$ | $\{13, 14, 23, 24\}$ | 3 | 4 | 12 |
| 12 | $\{5, 9, 20, 24\}$ | $\{0, 1, 2, 15, 16, 17, 20, 21, 22\}$ | 4 | 9 | 36 |
| 13 | $\{7, 22\}$ | $\{16, 18, 21, 23\}$ | 2 | 4 | 8 |
| 14 | $\{8, 13, 23\}$ | $\{17, 19\}$ | 3 | 2 | 6 |
| 15 | $\{6\}$ | $\{0, 15, 18, 19, 20, 23, 24\}$ | 1 | 7 | 7 |
| 16 | $\{4, 7\}$ | $\{1, 3\}$ | 2 | 2 | 4 |
| 17 | $\{8, 18, 23\}$ | $\{22, 24\}$ | 3 | 2 | 6 |
| 18 | $\{9, 21\}$ | $\{3, 4, 18, 19, 23, 24\}$ | 2 | 6 | 12 |
| 19 | $\{15, 19\}$ | $\{11, 12, 21, 22\}$ | 2 | 4 | 8 |
| 20 | $\{4, 20, 24\}$ | $\{5, 6, 7, 10, 11, 12\}$ | 3 | 6 | 18 |
| 21 | $\{1, 4, 21\}$ | $\{0, 8, 9, 13, 14\}$ | 3 | 5 | 15 |
| 22 | $\{10, 14\}$ | $\{6, 7, 16, 17\}$ | 2 | 4 | 8 |
| 23 | $\{6, 24\}$ | $\{3, 4\}$ | 2 | 2 | 4 |
| **Sum** | | | **59** | **98** | **225** |

Thus $B \otimes B = P Q^\top$ over $(\mathbb{N}, +, \cdot)$ with $P \in \{0, 1\}^{25 \times 24}$, $Q \in \{0, 1\}^{25 \times 24}$, $|P| = 59$, $|Q| = 98$, and $\mathrm{rank}_{\mathrm{SUM}}(B \otimes B) \le 24 < 25 = \mathrm{rank}_{\mathrm{SUM}}(B)^2$. (Verified entry-by-entry on all $625$ entries in [`verify.py`](verify.py).) $\blacksquare$

---

### Proof of Theorem 1 and Theorem 2

**Proof of Theorem 2.** Let $B \in \{0, 1\}^{m \times m}$ and $A \in \{0, 1\}^{k \times k}$ have no zero rows or columns, and write $r_B := \mathrm{rank}_{\mathrm{SUM}}(B)$, $r_A := \mathrm{rank}_{\mathrm{SUM}}(A)$, $r_{BA} := \mathrm{rank}_{\mathrm{SUM}}(B \otimes A)$. Take optimal $\{0, 1\}$ factorizations $A = P_A Q_A^\top$ ($r_A$ columns) and $B \otimes A = P_{BA} Q_{BA}^\top$ ($r_{BA}$ columns) over $(\mathbb{N}, +, \cdot)$. For any prime power $q$ ($N = q^2 + q + 1$), Lemma 1 gives that $H_q$ is $(1, 1)$-free with every row and column of weight $q + 1 \ge 3$ and $|H_q| = (q + 1) N$. Applying Lemma 2 and Lemma 3 to $A_q = A \otimes H_q$ and to $B \otimes A_q = (B \otimes A) \otimes H_q$:
$$r_A (q + 1) N \;\le\; C_{\mathrm{SUM}}(A_q) \;\le\; r_A (q + 1) N + (|P_A| + |Q_A|) N,$$
$$r_{BA} (q + 1) N \;\le\; C_{\mathrm{SUM}}(B \otimes A_q) \;\le\; r_{BA} (q + 1) N + (|P_{BA}| + |Q_{BA}|) N.$$
Dividing by $r_B \cdot C_{\mathrm{SUM}}(A_q)$ and letting $q \to \infty$ gives
$$\lim_{q \to \infty} \frac{C_{\mathrm{SUM}}(B \otimes A_q)}{\mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A_q)} \;=\; \frac{r_{BA}}{r_B \cdot r_A}. \qquad \blacksquare$$

**Proof of Theorem 1.** Take $B = A$ to be the $5 \times 5$ matrix of Lemma 4 ($r_B = r_A = 5$) and use the explicit $24$-rectangle factorization $B \otimes B = P Q^\top$ of Lemma 5 ($|P| + |Q| = 157$).
1. For $(B, A_q)$ with $A_q = B \otimes H_q$: Lemma 2 gives $C_{\mathrm{SUM}}(A_q) \ge 5 (q + 1) N$, so $\mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A_q) \ge 25 (q + 1) N$. Lemma 3 gives $C_{\mathrm{SUM}}(B \otimes A_q) = C_{\mathrm{SUM}}((B \otimes B) \otimes H_q) \le (24(q + 1) + 157) N$. Whenever $q + 1 > 157$, i.e. for every prime power $q \ge 157$, we obtain $C_{\mathrm{SUM}}(B \otimes A_q) < \mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A_q)$.
2. For equal-size square matrices $\widetilde{B}_q := I_N \otimes B$ and $A_q := B \otimes H_q$ (both $(5N) \times (5N)$, with no zero rows or columns): every all-1 rectangle of $I_N \otimes B$ lies inside a single diagonal block $B$, so $\mathrm{rank}_{\mathrm{SUM}}(\widetilde{B}_q) = N \cdot \mathrm{rank}_{\mathrm{SUM}}(B) = 5N$. Hence $\mathrm{rank}_{\mathrm{SUM}}(\widetilde{B}_q) \cdot C_{\mathrm{SUM}}(A_q) \ge 25 (q + 1) N^2$. Meanwhile $\widetilde{B}_q \otimes A_q = I_N \otimes ((B \otimes B) \otimes H_q)$ consists of $N$ vertex-disjoint copies of $(B \otimes B) \otimes H_q$, so placing $N$ disjoint copies of the Lemma 3 circuit side by side yields $C_{\mathrm{SUM}}(\widetilde{B}_q \otimes A_q) \le N \cdot (24(q + 1) + 157) N = (24(q + 1) + 157) N^2 < 25(q + 1) N^2$ for all prime powers $q \ge 157$. $\blacksquare$

---

## 4. Concrete Numerical Audit at $q = 157$

For the smallest prime $q = 157$ ($N = 157^2 + 157 + 1 = 24{,}807$, $|H_{157}| = 158 \cdot 24{,}807 = 3{,}919{,}506$, dimension $5N = 124{,}035$):
- **Unequal-size square pair $(B, A_{157})$ ($5 \times 5$ and $124{,}035 \times 124{,}035$):**
  - Upper bound: $C_{\mathrm{SUM}}(B \otimes A_{157}) \le (24 \cdot 158 + 157) \cdot 24{,}807 = 3{,}949 \cdot 24{,}807 = \mathbf{97{,}962{,}843}$.
  - Lower bound: $\mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A_{157}) \ge 25 \cdot 158 \cdot 24{,}807 = 3{,}950 \cdot 24{,}807 = \mathbf{97{,}987{,}650}$.
  - Strict gap: $\mathbf{24{,}807}$ wires.
- **Equal-size square pair $(\widetilde{B}_{157}, A_{157})$ (both $124{,}035 \times 124{,}035$):**
  - Upper bound: $C_{\mathrm{SUM}}(\widetilde{B}_{157} \otimes A_{157}) \le 3{,}949 \cdot 24{,}807^2 = \mathbf{2{,}430{,}164{,}246{,}301}$.
  - Lower bound: $\mathrm{rank}_{\mathrm{SUM}}(\widetilde{B}_{157}) \cdot C_{\mathrm{SUM}}(A_{157}) \ge 3{,}950 \cdot 24{,}807^2 = \mathbf{2{,}430{,}779{,}633{,}550}$.
  - Strict gap: $\mathbf{615{,}387{,}249}$ wires.

---

## 5. Companion Structural Result on the Open Separation Conjecture ($\operatorname{gap}_{\mathrm{SUM}/\mathrm{OR}}(n) = n^{1 - o(1)}$)

Find et al.'s second open problem (`L255–256`), improving $\operatorname{gap}_{\mathrm{SUM}/\mathrm{OR}}(n)$ beyond $\Omega(n^{1/2}/\log^2 n)$ to $n^{1 - o(1)}$, remains open. To guide future attacks beyond Kronecker products, we record a clean general frontier-cut decomposition and its exact barrier on `scout-7`'s non-tensor candidate $M = R \cdot_{\mathbb{B}} L^\top$ ($R, L \in \{0, 1\}^{N \times s}$ with $s = \Theta(\log^2 N)$ and row weight $k = \Theta(\log N)$, so $C_{\mathrm{OR}}(M) \le 2 N k = O(N \log N)$):

- **Proposition (Unambiguous $T$-Frontier Partition & Single-Threshold Barrier):**
  1. For any `SUM`-circuit $\mathcal{C}$ computing $M \in \{0, 1\}^{N \times N}$ (all rows of weight $> T$) and any threshold $T \ge 1$, let $W_T := \{e = (u \to v) \in E(\mathcal{C}) : |\mathrm{supp}(u)| \le T < |\mathrm{supp}(v)|\}$. By unambiguity and monotonicity of $|\mathrm{supp}(\cdot)|$ along every input-to-output path, the wire rectangles $\{\mathrm{Out}(v) \times \mathrm{supp}(u) : (u \to v) \in W_T\}$ form an **exact disjoint partition** of $M$ into all-1 rectangles of width $\le T$ whose row-sets each lie in a width-$(> T)$ all-1 rectangle of $M$.
  2. **Barrier on $M = R \cdot_{\mathbb{B}} L^\top$:** For every threshold $T \in [1, N]$, $M$ admits such a valid $T$-frontier rectangle partition of size only $O(N \log N)$: for $T < \min_t |L_t| = \Theta(N / \log N)$, partitioning each column $j$ into $\le k$ disjoint $1$-wide pieces inside its planted sets $R_{t_1}, \dots, R_{t_k}$ uses at most $N k = O(N \log N)$ rectangles; for $T \ge \min_t |L_t|$, partitioning each row $i$ into $\lceil |M_{i, \cdot}| / T \rceil = O(\log N)$ height-$1$ blocks of width $\le T$ uses at most $O(N \log N)$ rectangles. Hence proving $C_{\mathrm{SUM}}(M) = \omega(N \log N)$ requires a multi-threshold or middle-layer routing argument rather than any single-threshold frontier cut.
