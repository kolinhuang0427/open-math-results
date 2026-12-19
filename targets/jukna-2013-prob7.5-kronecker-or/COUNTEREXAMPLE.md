# Refutation of Jukna–Sergeev (2013) Problem 7.5 for `OR`-Circuits

- **Target:** `targets/jukna-2013-prob7.5-kronecker-or`
- **Primary Source:** Stasys Jukna and Igor Sergeev, *"Complexity of Linear Boolean Operators"*, *Foundations and Trends in Theoretical Computer Science* **9**(1):1–123 (2013), DOI `10.1561/0400000063`, **§7 ("Conclusion and Open Problems"), Problem 7.5, p. 108 (PDF p. 111)**:
  > *"We have also shown (Theorem 3.20) that $L(A \otimes B) \geqslant r \cdot |A|/k^2$ holds for every $(k+1)$-free matrix $B$, where $r$ is the $L$-rank of $A$, and $L \in \{\mathrm{SUM}, \mathrm{OR}\}$. In depth 2, we have a stronger bound $L_2(A \otimes B) \geqslant \mathrm{tr}(A) \cdot L_2(B)$ (Theorem 3.19).*
  > ***Problem 7.5 (Find et al. [30]).*** *Does $L(A \otimes B) \geqslant r \cdot L(B)$ hold?"*
  *(Note: p. 108 contains a typographical slip `$|A|/k^2$`; Theorem 3.20 on p. 43 / PDF p. 46 proves $L(A \otimes B) \geqslant r \cdot |B|/(k \cdot l)$ for every square matrix $A$ and every $(k+1, l+1)$-free matrix $B$.)*
- **Answer:** **NO.** We give a completely self-contained explicit finite refutation for $L = \mathrm{OR}$ (both unequal-size and equal-size symmetric square Boolean matrices with no zero rows or columns, valid for unbounded depth and for every depth bound $d \ge 3$), and prove that the ratio $\mathrm{OR}(A \otimes B) / (\mathrm{rk}_\vee(A) \cdot \mathrm{OR}(B))$ can be driven down to $O(1 / \log n) \to 0$, showing that the logarithmic loss in Chistikov–Iván–Lubiw–Shallit (`arXiv:1509.07588`, STACS 2017) is tight up to a constant factor.
- **Note on $L = \mathrm{SUM}$:** The companion case $L = \mathrm{SUM}$ is separately refuted in `targets/find-1304.0513-sum-or-gap/` (`status: reported`) via Watson's $5 \times 5$ matrix and $\mathrm{PG}(2, 157)$. Thus Problem 7.5 fails for **both** $L \in \{\mathrm{SUM}, \mathrm{OR}\}$. Every claim and proof below is 100% self-contained.
- **Mechanical Verification:** [`verify.py`](verify.py) (pure Python stdlib, integer arithmetic only, zero floats, passes under `.venv/bin/python -B -W error -u`).
- **Status Caveat:** Self-contained written proof with exact machine verification; **not peer reviewed** and awaiting Gate 2 novelty check, independent checker verification, and blind Pro audit.

---

## 1. Definitions (from Jukna–Sergeev 2013, §1.1–1.2, pp. 6–10)

1. **Boolean matrices and Kronecker product:** For Boolean matrices $A \in \{0,1\}^{a_1 \times a_2}$ and $B \in \{0,1\}^{b_1 \times b_2}$, $|A|$ denotes the number of $1$-entries of $A$, and $A \otimes B \in \{0,1\}^{(a_1 b_1) \times (a_2 b_2)}$ has entry $(A \otimes B)_{(i_1, i_2), (j_1, j_2)} = A_{i_1, j_1} B_{i_2, j_2}$. Note that $\otimes$ is strictly associative entry-by-entry without permuting rows or columns.
2. **$(k, l)$-free matrices:** $H$ is $(k, l)$-free ($k, l \ge 1$) if it contains no $k \times l$ all-$1$ submatrix. In particular, $(2, 2)$-free means no $2 \times 2$ all-$1$ submatrix.
3. **Boolean rank (`OR`-rank) $\mathrm{rk}_\vee(A)$:** The minimum integer $r \ge 0$ such that the $1$-entries of $A$ can be covered by $r$ all-$1$ combinatorial rectangles $R_t = U_t \times V_t$ ($A = \bigvee_{t=1}^r \widehat{R}_t$), equivalently the minimum $r$ such that $A = P Q^\top$ over the Boolean semiring $(\{0,1\}, \vee, \wedge)$ for Boolean matrices $P \in \{0,1\}^{a_1 \times r}$, $Q \in \{0,1\}^{a_2 \times r}$.
4. **`OR`-circuit complexity $\mathrm{OR}(M)$ (and $\mathrm{OR}_d(M)$):** An unbounded-fanin `OR`-circuit computing $y = M x$ over $(\{0,1\}, \vee, \wedge)$ is a directed acyclic graph (DAG) with designated input nodes $x_1, \dots, x_n$ (in-degree $0$) and designated output nodes $y_1, \dots, y_m$ such that there is a directed path from $x_j$ to $y_i$ if and only if $M_{i, j} = 1$ (with the convention that a node reaches itself via a path of length $0$). (Constant-$0$ gates carry no paths and constant-$1$ gates cannot occur since $y(\mathbf{0}) = \mathbf{0}$.) Its size is the number of directed edges (wires). $\mathrm{OR}(M)$ is the minimum edge count over all such DAGs; $\mathrm{OR}_d(M)$ restricts to leveled DAGs of depth $d$ (equivalently, minimum $\sum_{s=1}^d |A_s|$ over Boolean factorizations $M = A_d \cdots A_1$).

---

## 2. Main Theorems

### Theorem 1 (Explicit Finite Symmetric Counterexamples for `L = OR`)

Let $C_4 := J_4 - I_4 \in \{0,1\}^{4 \times 4}$ be the complement of the $4 \times 4$ identity matrix (zeros on the diagonal, ones elsewhere). For any prime $q$, let $H_q \in \{0,1\}^{N \times N}$ ($N = q^2 + q + 1$) be the symmetric point-line incidence matrix of $\mathrm{PG}(2, q)$ defined in Lemma 1 below. Set $q = 29$, so $N = 29^2 + 29 + 1 = 871$ and $|H_{29}| = 30 \cdot 871 = 26{,}130$, and define:
$$A := C_4 \in \{0,1\}^{4 \times 4}, \qquad B := C_4 \otimes H_{29} \in \{0,1\}^{3484 \times 3484}, \qquad A' := I_{871} \otimes C_4 \in \{0,1\}^{3484 \times 3484}.$$
All three matrices are **symmetric** Boolean matrices with **no zero rows or columns**. We have $\mathrm{rk}_\vee(A) = 4$, $\mathrm{rk}_\vee(A') = 3{,}484$, $\mathrm{OR}(B) \ge 104{,}520$, and for every depth bound $d \ge 3$ as well as for unbounded depth:

1. **Unequal-size symmetric counterexample $(A, B)$:**
   $$\mathrm{OR}(A \otimes B) \;\le\; \mathrm{OR}_d(A \otimes B) \;\le\; \mathrm{OR}_3(A \otimes B) \;\le\; 397{,}176 \;<\; 418{,}080 \;\le\; \mathrm{rk}_\vee(A) \cdot \mathrm{OR}(B) \;\le\; \mathrm{rk}_\vee(A) \cdot \mathrm{OR}_d(B).$$
   (Exact ratio $\le 397{,}176 / 418{,}080 = 19/20 = 0.95$; strict gap of at least $20{,}904$ wires.)

2. **Equal-size symmetric counterexample $(A', B)$ (both $3{,}484 \times 3{,}484$):**
   $$\mathrm{OR}(A' \otimes B) \;\le\; \mathrm{OR}_d(A' \otimes B) \;\le\; \mathrm{OR}_3(A' \otimes B) \;\le\; 345{,}940{,}296 \;<\; 364{,}147{,}680 \;\le\; \mathrm{rk}_\vee(A') \cdot \mathrm{OR}(B) \;\le\; \mathrm{rk}_\vee(A') \cdot \mathrm{OR}_d(B).$$
   (Exact ratio $\le 19/20 = 0.95$; strict gap of at least $18{,}207{,}384$ wires.)

Moreover, the same construction works for every prime $q \ge 29$ (and prime power $q \ge 25$), yielding
$$\lim_{q \to \infty} \frac{\mathrm{OR}(C_4 \otimes (C_4 \otimes H_q))}{\mathrm{rk}_\vee(C_4) \cdot \mathrm{OR}(C_4 \otimes H_q)} \;\le\; \frac{12}{16} \;=\; \frac{3}{4}.$$

*(In fact, $\mathrm{OR}(M \otimes H_q) / |H_q| \to \mathrm{rk}_\vee(M)$ as $q \to \infty$ for every Boolean matrix $M$ with no zero rows or columns, so the limit above equals $\mathrm{rk}_\vee(C_4 \otimes C_4) / \mathrm{rk}_\vee(C_4)^2 = 12/16 = 3/4$.)*

### Theorem 2 (Asymptotic Unbounded Failure — Tightness of CILS17)

For every integer $n \ge 2$, let $C_n := J_n - I_n \in \{0,1\}^{n \times n}$. There exists a prime $q_n$ such that, setting $A_n := C_n$ and $B_n := C_n \otimes H_{q_n}$,
$$\frac{\mathrm{OR}(A_n \otimes B_n)}{\mathrm{rk}_\vee(A_n) \cdot \mathrm{OR}(B_n)} \;\le\; \frac{\lceil 64 \ln n \rceil + 1}{(\log_2 n)^2} \;=\; O\!\left(\frac{1}{\log n}\right) \;\xrightarrow{n \to \infty}\; 0.$$
Consequently, the $\Omega(1 / \log(m_1 n_1))$ factor in Chistikov–Iván–Lubiw–Shallit (`arXiv:1509.07588`, STACS 2017, Corollary 15 / Theorem `th:dirprod`) cannot be replaced by any constant or any $o(1 / \log n)$ loss — it is tight up to a constant factor.

*(The same holds for equal-size symmetric pairs $(I_{N_{q_n}} \otimes C_n, C_n \otimes H_{q_n})$.)*

---

## 3. Complete Self-Contained Proofs

### Lemma 1 (Symmetric $(2, 2)$-Free Matrix $H_q$ from $\mathrm{PG}(2, q)$)
For every prime $q$, let $V_q \subset \mathbb{F}_q^3$ be the set of $N := q^2 + q + 1$ canonical normalized nonzero vectors of the form $(1, a, b)$, $(0, 1, b)$, or $(0, 0, 1)$ ($a, b \in \mathbb{F}_q$). Define $H_q \in \{0,1\}^{N \times N}$ by
$$(H_q)_{\mathbf{v}, \mathbf{u}} = 1 \iff \mathbf{v} \cdot \mathbf{u} = v_0 u_0 + v_1 u_1 + v_2 u_2 = 0 \text{ in } \mathbb{F}_q.$$
Then:
1. $H_q$ is symmetric ($H_q^\top = H_q$).
2. Every row and every column of $H_q$ has weight exactly $q + 1 \ge 3$, so $|H_q| = (q + 1) N$ and $H_q$ has no zero rows or columns.
3. $H_q$ is $(2, 2)$-free (in fact, every pair of distinct rows shares exactly one $1$-column).

**Proof.** Symmetry follows from commutativity of the dot product. The $N = (q^3 - 1)/(q - 1)$ vectors in $V_q$ are unique representatives of all $1$-dimensional subspaces of $\mathbb{F}_q^3$. For each $\mathbf{v} \in V_q$, its orthogonal complement $\mathbf{v}^\perp = \{\mathbf{x} \in \mathbb{F}_q^3 : \mathbf{v} \cdot \mathbf{x} = 0\}$ is a $2$-dimensional subspace, which contains $(q^2 - 1)/(q - 1) = q + 1$ distinct $1$-dimensional subspaces, hence exactly $q + 1$ vectors in $V_q$. Thus every row (and by symmetry every column) has weight $q + 1 \ge 3$ and $|H_q| = (q + 1) N$. For any two distinct $\mathbf{v}_1, \mathbf{v}_2 \in V_q$, $\mathbf{v}_1^\perp$ and $\mathbf{v}_2^\perp$ are distinct $2$-dimensional subspaces of $\mathbb{F}_q^3$, so $\dim(\mathbf{v}_1^\perp \cap \mathbf{v}_2^\perp) = 2 + 2 - 3 = 1$, meaning they contain a unique common vector $\mathbf{u} \in V_q$. Therefore no $2 \times 2$ all-$1$ submatrix exists. $\blacksquare$

---

### Lemma 2 (`OR`-Circuit Lower Bound for $M \otimes H_q$; JS13 Theorem 3.20(ii), $k = l = 1$)
For any Boolean matrix $M \in \{0,1\}^{m \times n}$ with no zero rows and any prime $q$:
$$\mathrm{OR}(M \otimes H_q) \;\ge\; \mathrm{rk}_\vee(M) \cdot |H_q| \;=\; \mathrm{rk}_\vee(M) \cdot (q + 1) N.$$

**Proof.** Let $\mathcal{C} = (V, E)$ be any DAG `OR`-circuit computing $M \otimes H_q$ over $(\{0,1\}, \vee, \wedge)$. Index the input nodes by $(b, j) \in [n] \times [N]$ and the output nodes by $(a, i) \in [m] \times [N]$, so there is a directed path $x_{b, j} \leadsto y_{a, i}$ iff $M_{a, b} (H_q)_{i, j} = 1$.

For every vertex $v \in V$, define its reachable input set and type set:
$$\mathrm{supp}(v) := \{(b, j) \in [n] \times [N] : x_{b, j} \leadsto v\}, \qquad \mathrm{types}(v) := \{j \in [N] : \exists b \in [n],\; (b, j) \in \mathrm{supp}(v)\}.$$
(Here $x_{b, j} \leadsto x_{b, j}$ via the path of length $0$, so $\mathrm{types}(x_{b, j}) = \{j\}$.) Define
$$F := \{v \in V : |\mathrm{types}(v)| \le 1\}, \qquad W := \{(u, v) \in E : u \in F \text{ and } v \notin F\}.$$
Every input satisfies $|\mathrm{types}(x_{b, j})| = 1$, so $x_{b, j} \in F$. Every output satisfies $\mathrm{supp}(y_{a, i}) = \{b \in [n] : M_{a, b} = 1\} \times \{j \in [N] : (H_q)_{i, j} = 1\}$. Because $M$ has no zero rows, the first factor is nonempty, so $\mathrm{types}(y_{a, i}) = \{j \in [N] : (H_q)_{i, j} = 1\} =: H_i$, which has size $q + 1 \ge 3 \ge 2$ by Lemma 1. Hence $y_{a, i} \notin F$ for all $(a, i)$.

For each pair $(i, j) \in [N]^2$ with $(H_q)_{i, j} = 1$, define
$$W_{i, j} := \{(u, v) \in W : j \in \mathrm{types}(u) \text{ and } \exists a \in [m],\; v \leadsto y_{a, i}\}.$$

1. **Pairwise disjointness of $\{W_{i, j} : (H_q)_{i, j} = 1\}$:** Take any $w = (u, v) \in W_{i, j} \cap W_{i', j'}$.
   - Since $u \in F$, $|\mathrm{types}(u)| \le 1$. Because $j, j' \in \mathrm{types}(u)$, we must have $j = j'$.
   - Since $v \leadsto y_{a, i}$ and $v \leadsto y_{a', i'}$ for some $a, a' \in [m]$, monotonicity of reachability gives $\mathrm{types}(v) \subseteq \mathrm{types}(y_{a, i}) = H_i$ and $\mathrm{types}(v) \subseteq \mathrm{types}(y_{a', i'}) = H_{i'}$. Hence $\mathrm{types}(v) \subseteq H_i \cap H_{i'}$. Because $v \notin F$, $|\mathrm{types}(v)| \ge 2$, so $|H_i \cap H_{i'}| \ge 2$. By Lemma 1(3), $H_q$ is $(2, 2)$-free, forcing $i = i'$.

   *(Notice this argument holds even if output nodes have outgoing edges to other output nodes, if direct input-to-output edges exist, if fanin-$1$ or isolated/constant-$0$ gates exist, or if parallel edges exist.)*

2. **Lower bound $|W_{i, j}| \ge \mathrm{rk}_\vee(M)$ for every $(i, j)$ with $(H_q)_{i, j} = 1$:** For each $w = (u, v) \in W_{i, j}$, define the rectangle $R_w := U_w \times V_w \subseteq [m] \times [n]$ by
   $$U_w := \{a \in [m] : v \leadsto y_{a, i}\}, \qquad V_w := \{b \in [n] : x_{b, j} \leadsto u\}.$$
   - *All-$1$ in $M$:* If $(a, b) \in R_w$, concatenating $x_{b, j} \leadsto u \xrightarrow{w} v \leadsto y_{a, i}$ gives a directed path from $x_{b, j}$ to $y_{a, i}$, so $M_{a, b} (H_q)_{i, j} = 1$. Since $(H_q)_{i, j} = 1$, $M_{a, b} = 1$.
   - *Covers all $1$-entries of $M$:* If $M_{a, b} = 1$, then $M_{a, b} (H_q)_{i, j} = 1$, so there exists a directed path $p = (v_0, v_1, \dots, v_\ell)$ with $v_0 = x_{b, j} \in F$ and $v_\ell = y_{a, i} \notin F$. Since $v_0 \in F$ and $v_\ell \notin F$, there exists an index $r \in \{0, \dots, \ell - 1\}$ with $v_r \in F$ and $v_{r+1} \notin F$. Set $w := (v_r, v_{r+1}) \in W$. Then $x_{b, j} \leadsto v_r$ (so $j \in \mathrm{types}(v_r)$ and $b \in V_w$) and $v_{r+1} \leadsto y_{a, i}$ (so $a \in U_w$). Hence $w \in W_{i, j}$ and $(a, b) \in R_w$.

   Thus $\{R_w : w \in W_{i, j}\}$ is a Boolean rectangle cover of $M$, forcing $|W_{i, j}| \ge \mathrm{rk}_\vee(M)$.

By disjointness (1) and the cover bound (2):
$$|E| \;\ge\; |W| \;\ge\; \sum_{(i, j) : (H_q)_{i, j} = 1} |W_{i, j}| \;\ge\; |H_q| \cdot \mathrm{rk}_\vee(M) \;=\; \mathrm{rk}_\vee(M) \cdot (q + 1) N. \qquad \blacksquare$$

---

### Lemma 3 (3-Layer `OR`-Circuit Upper Bound for $M \otimes H_q$)
Let $M \in \{0,1\}^{m \times n}$ have no zero rows or columns, and suppose $M = P Q^\top$ over $(\{0,1\}, \vee, \wedge)$ with $P \in \{0,1\}^{m \times R}$, $Q \in \{0,1\}^{n \times R}$ having no zero columns. For every prime $q$:
$$\mathrm{OR}(M \otimes H_q) \;\le\; \mathrm{OR}_3(M \otimes H_q) \;\le\; R \cdot |H_q| + (|P| + |Q|) \cdot N \;=\; \bigl(R (q + 1) + |P| + |Q|\bigr) N.$$

**Proof.** Define the leveled 3-layer Boolean matrix factorization
$$A_3 := P \otimes I_N \in \{0,1\}^{(mN) \times (RN)}, \quad A_2 := I_R \otimes H_q \in \{0,1\}^{(RN) \times (RN)}, \quad A_1 := Q^\top \otimes I_N \in \{0,1\}^{(RN) \times (nN)}.$$
By the mixed-product property over the Boolean semiring $(\{0,1\}, \vee, \wedge)$ (where $(X \otimes Y)(Z \otimes W) = (XZ) \otimes (YW)$ since $\wedge$ distributes over $\vee$):
$$A_3 A_2 A_1 \;=\; (P \otimes I_N)(I_R \otimes H_q)(Q^\top \otimes I_N) \;=\; (P I_R Q^\top) \otimes (I_N H_q I_N) \;=\; (P Q^\top) \otimes H_q \;=\; M \otimes H_q.$$
(Equivalently, in the 4-level DAG with inputs $x_{b,j}$, Layer-1 gates $u_{t,j} = \bigvee_{b : Q_{b,t}=1} x_{b,j}$, Layer-2 gates $w_{t,i} = \bigvee_{j : (H_q)_{i,j}=1} u_{t,j}$, and outputs $y_{a,i} = \bigvee_{t : P_{a,t}=1} w_{t,i}$, every non-input node has in-degree $\ge 1$ because $Q$, $H_q$, and $M = PQ^\top$ have no zero columns/rows, respectively.) The edge count is
$$|A_1| + |A_2| + |A_3| \;=\; |Q| \cdot N + R \cdot |H_q| + |P| \cdot N \;=\; \bigl(R (q + 1) + |P| + |Q|\bigr) N. \qquad \blacksquare$$

*(Note: for any depth $d \ge 3$, padding with no extra claim is not even needed because $\mathrm{OR}_d$ denotes depth **at most** $d$ in JS13 §1.2, p. 9, so $\mathrm{OR}(M) \le \mathrm{OR}_d(M) \le \mathrm{OR}_3(M)$ for all $d \ge 3$.)*

---

### Lemma 4 (Boolean Rank of $C_n$ and $C_n \otimes C_n$)

1. **Lower bound on $\mathrm{rk}_\vee(C_n)$ ($n \ge 2$):** If $\mathrm{rk}_\vee(C_n) = k$, then $n \le \binom{k}{\lfloor k/2 \rfloor} < 2^k$, and in particular $\mathrm{rk}_\vee(C_n) > \log_2 n$. For $n = 4$, **$\mathrm{rk}_\vee(C_4) = 4$**.
   *Proof.* Let $R_t = U_t \times V_t$ ($t = 1, \dots, k$) be any rectangle cover of $C_n$. Since $(C_n)_{i, i} = 0$, we have $U_t \cap V_t = \emptyset$, so $V_t \subseteq [n] \setminus U_t$. Thus replacing $V_t$ by $[n] \setminus U_t$ still yields a cover of $C_n$. For each $i \in [n]$, set $S_i := \{t \in [k] : i \in U_t\} \subseteq [k]$. For every $i \ne j$, $(C_n)_{i, j} = 1$ implies some $t$ satisfies $i \in U_t$ and $j \notin U_t$, i.e., $t \in S_i \setminus S_j$, so $S_i \not\subseteq S_j$. Hence $\{S_1, \dots, S_n\}$ is an antichain of $n$ distinct subsets of $[k]$.
   By the LYM inequality (for each $S \in \mathcal{A}$, there are $|S|!(k - |S|)!$ maximal chains of $2^{[k]}$ containing $S$, and these sets of chains are pairwise disjoint across an antichain inside the $k!$ total maximal chains),
   $$\sum_{i=1}^n \frac{1}{\binom{k}{|S_i|}} \;\le\; 1 \implies n \;\le\; \max_{0 \le s \le k} \binom{k}{s} \;=\; \binom{k}{\lfloor k/2 \rfloor} \;<\; \sum_{s=0}^k \binom{k}{s} \;=\; 2^k,$$
   where the strict inequality holds since $k \ge 1$ (as $n \ge 2$). Thus $k > \log_2 n$.
   For $n = 4$: $\binom{3}{1} = 3 < 4$, so $k \ge 4$; conversely, the four rectangles $\{i\} \times ([4] \setminus \{i\})$ ($i \in [4]$) cover $C_4$, giving $\mathrm{rk}_\vee(C_4) = 4$. $\blacksquare$

2. **Explicit $12$-rectangle cover of $C_4 \otimes C_4$:** There exist $P, Q \in \{0,1\}^{16 \times 12}$ with $C_4 \otimes C_4 = P Q^\top$ over $(\{0,1\}, \vee, \wedge)$, $|P| = |Q| = 48$, every column of $P, Q$ of weight $4$, and every row of $P, Q$ of weight $3$. In particular, $\mathrm{rk}_\vee(C_4 \otimes C_4) \le 12$ (in fact equality holds, recovering Watts 2001).
   *Proof.* Index $[4] = \{0, 1, 2, 3\}$, and consider the $3$ partitions of $[4]$ into two disjoint pairs (the $3$ perfect matchings of $K_4$):
   $$M_1 = \bigl\{\{0,1\},\{2,3\}\bigr\}, \qquad M_2 = \bigl\{\{0,2\},\{1,3\}\bigr\}, \qquad M_3 = \bigl\{\{0,3\},\{1,2\}\bigr\}.$$
   For each partition $M_s = \{X, Y\}$ ($s \in \{1, 2, 3\}$) and each of the $4$ ordered choices $(U, U') \in \{(X, Y), (Y, X)\}$ and $(V, V') \in \{(X, Y), (Y, X)\}$, form the rectangle
   $$R_{s, U, V} \;:=\; (U \times V) \times (U' \times V') \;\subseteq\; [4]^2 \times [4]^2.$$
   This gives $3 \cdot 4 = 12$ rectangles.
   - *All-$1$ in $C_4 \otimes C_4$:* For any $(i_1, i_2) \in U \times V$ and $(j_1, j_2) \in U' \times V'$, since $U \cap U' = \emptyset$ and $V \cap V' = \emptyset$, we have $i_1 \ne j_1$ and $i_2 \ne j_2$, so $(C_4 \otimes C_4)_{(i_1,i_2),(j_1,j_2)} = 1$.
   - *Covers all $1$-entries:* Let $((i_1, i_2), (j_1, j_2))$ satisfy $i_1 \ne j_1$ and $i_2 \ne j_2$. The unordered pair $e_1 = \{i_1, j_1\}$ belongs to exactly one matching $M_{s_1}$, and $e_2 = \{i_2, j_2\}$ belongs to exactly one matching $M_{s_2}$. Since there are $3$ matchings, there exists $s \in \{1, 2, 3\} \setminus \{s_1, s_2\}$. In partition $M_s$, the elements $i_1, j_1$ lie in opposite pairs (pick $(U, U')$ with $i_1 \in U, j_1 \in U'$), and $i_2, j_2$ lie in opposite pairs (pick $(V, V')$ with $i_2 \in V, j_2 \in V'$). Then $((i_1, i_2), (j_1, j_2)) \in R_{s, U, V}$.
   - *Weights:* Each rectangle has $|U \times V| = 2 \cdot 2 = 4$ and $|U' \times V'| = 2 \cdot 2 = 4$, giving $|P| = |Q| = 12 \cdot 4 = 48$ and every column weight $4$. Each pair $(i_1, i_2) \in [4]^2$ belongs to a unique $U \times V$ for each $s \in \{1, 2, 3\}$, so every row of $P$ and $Q$ has weight $3$ (in particular, no zero rows or columns). $\blacksquare$

3. **Probabilistic upper bound on $\mathrm{rk}_\vee(C_n \otimes C_n)$ ($n \ge 2$):** $\mathrm{rk}_\vee(C_n \otimes C_n) \le \lceil 64 \ln n \rceil$.
   *Proof.* Choose subsets $U, V \subseteq [n]$ independently by including each element of $[n]$ independently with probability $1/2$, and form the all-$1$ rectangle $R = (U \times V) \times (([n] \setminus U) \times ([n] \setminus V))$ in $C_n \otimes C_n$. For any fixed $1$-entry $((i_1, i_2), (j_1, j_2))$ (so $i_1 \ne j_1$ and $i_2 \ne j_2$), the four events $i_1 \in U$, $j_1 \notin U$, $i_2 \in V$, $j_2 \notin V$ are mutually independent, each of probability $1/2$, so this $1$-entry lies in $R$ with probability $(1/2)^4 = 1/16$.
   Drawing $r := \lceil 64 \ln n \rceil$ independent copies $R_1, \dots, R_r$, a fixed $1$-entry misses all $r$ rectangles with probability $(15/16)^r < e^{-r/16} \le n^{-4}$ (using the strict inequality $1 - x < e^{-x}$ for $x = 1/16 > 0$). Since $C_n \otimes C_n$ has $(n(n-1))^2 < n^4$ one-entries, by the union bound the probability that some $1$-entry is uncovered is strictly less than $n^4 \cdot n^{-4} = 1$. Hence a cover of size at most $r$ exists. Discarding any empty rectangle yields $P_n, Q_n$ with no zero columns and width $r_n \le \lceil 64 \ln n \rceil$ (and no zero rows since $C_n \otimes C_n$ has no zero rows for $n \ge 2$). $\blacksquare$

---

### Proof of Theorem 1
Apply Lemma 2 to $M = C_4$ and $q = 29$ ($N = 871$, $|H_{29}| = 30 \cdot 871 = 26{,}130$):
$$\mathrm{OR}(B) = \mathrm{OR}(C_4 \otimes H_{29}) \;\ge\; \mathrm{rk}_\vee(C_4) \cdot |H_{29}| \;=\; 4 \cdot 26{,}130 \;=\; 104{,}520.$$
For **Part (1)** ($A = C_4$, $\mathrm{rk}_\vee(A) = 4$):
$$\mathrm{rk}_\vee(A) \cdot \mathrm{OR}(B) \;\ge\; 4 \cdot 104{,}520 \;=\; 418{,}080.$$
By associativity of $\otimes$, $A \otimes B = (C_4 \otimes C_4) \otimes H_{29}$. Applying Lemma 3 to the factorization $C_4 \otimes C_4 = P Q^\top$ from Lemma 4(2) ($R = 12$, $|P| = |Q| = 48$):
$$\mathrm{OR}(A \otimes B) \;\le\; \mathrm{OR}_3(A \otimes B) \;\le\; \bigl(12 \cdot 30 + 48 + 48\bigr) \cdot 871 \;=\; 456 \cdot 871 \;=\; 397{,}176 \;<\; 418{,}080.$$
Note $397{,}176 / 418{,}080 = 456 / 480 = 19 / 20$. For any prime $q$, the same bound gives $\bigl(12(q+1) + 96\bigr) N$ vs. $16(q+1) N$, which is strictly smaller whenever $q + 1 > 24$ (i.e., $q \ge 29$) and has limit $\le 12/16 = 3/4$ as $q \to \infty$.

For **Part (2)** ($A' = I_N \otimes C_4$, $B = C_4 \otimes H_{29}$, both $4N \times 4N = 3{,}484 \times 3{,}484$):
- **Boolean rank of $A'$:** $A'$ is block-diagonal with $N$ diagonal blocks equal to $C_4$ and zeros elsewhere. Every all-$1$ rectangle $U \times V$ of $A'$ must lie entirely within a single diagonal block (if $(u_1, v_1)$ lies in block $s$ and $(u_2, v_2)$ lies in block $t \ne s$, then $(u_1, v_2)$ lies in an off-diagonal zero block, contradiction). Hence every rectangle cover of $A'$ decomposes into disjoint rectangle covers of the $N$ diagonal blocks, so $\mathrm{rk}_\vee(A') = N \cdot \mathrm{rk}_\vee(C_4) = 4N = 3{,}484$.
- **Lower bound:** $\mathrm{rk}_\vee(A') \cdot \mathrm{OR}(B) \ge 3{,}484 \cdot 104{,}520 = 364{,}147{,}680$.
- **Upper bound:** By strict associativity of $\otimes$, $A' \otimes B = (I_N \otimes C_4) \otimes (C_4 \otimes H_{29}) = I_N \otimes ((C_4 \otimes C_4) \otimes H_{29})$. Taking $N = 871$ vertex-disjoint copies of the 3-layer circuit from Part (1) gives a valid 3-layer `OR`-circuit of exact wire count $N \cdot 397{,}176 = 345{,}940{,}296 < 364{,}147{,}680$ (exact ratio $19/20$).

For any depth bound $d \ge 3$, since $\mathrm{OR}(M) \le \mathrm{OR}_d(M) \le \mathrm{OR}_3(M)$ for all matrices $M$, both inequalities hold with $\mathrm{OR}_d$ in place of $\mathrm{OR}$ as well. Finally, every matrix $A, B, A'$ is symmetric with no zero rows or columns (and every internal gate in the constructed 3-layer circuits has in-degree $\ge 3$ and out-degree $\ge 3$, and every output gate has in-degree $\ge 3$ and out-degree $0$). $\blacksquare$

---

### Proof of Theorem 2
Fix any integer $n \ge 2$. By Lemma 4(3), $C_n \otimes C_n = P_n Q_n^\top$ for Boolean matrices $P_n, Q_n$ with no zero columns and width $r_n \le \lceil 64 \ln n \rceil$. Choose any prime $q_n > |P_n| + |Q_n|$ (which exists by Euclid's theorem), and set $A_n := C_n$, $B_n := C_n \otimes H_{q_n}$, and $N_n := q_n^2 + q_n + 1$. By Lemma 2, $\mathrm{OR}(B_n) \ge \mathrm{rk}_\vee(C_n) (q_n + 1) N_n$. By Lemma 3 and associativity of $\otimes$, $\mathrm{OR}(A_n \otimes B_n) \le \bigl(r_n(q_n + 1) + |P_n| + |Q_n|\bigr) N_n$. Since $|P_n| + |Q_n| < q_n + 1$ and $\mathrm{rk}_\vee(C_n) > \log_2 n > 0$ by Lemma 4(1):
$$\frac{\mathrm{OR}(A_n \otimes B_n)}{\mathrm{rk}_\vee(A_n) \cdot \mathrm{OR}(B_n)} \;\le\; \frac{r_n(q_n + 1) + (|P_n| + |Q_n|)}{\mathrm{rk}_\vee(C_n)^2 (q_n + 1)} \;<\; \frac{r_n + 1}{\mathrm{rk}_\vee(C_n)^2} \;<\; \frac{\lceil 64 \ln n \rceil + 1}{(\log_2 n)^2} \;=\; O\!\left(\frac{1}{\log n}\right) \;\xrightarrow{n \to \infty}\; 0.$$
Notice that for $A_n = C_n$ ($n \times n$), Chistikov–Iván–Lubiw–Shallit's lower bound gives $\frac{\mathrm{OR}(A_n \otimes B)}{\mathrm{rk}_\vee(A_n) \cdot \mathrm{OR}(B)} \ge \frac{\mathrm{rk}_\vee^*(C_n)}{\mathrm{rk}_\vee(C_n)} = \Omega(1 / \log n)$ (since $\mathrm{rk}_\vee^*(C_n) \ge 2$ and $\mathrm{rk}_\vee(C_n) = O(\log n)$), so the logarithmic factor in their corollary is tight up to a constant factor. $\blacksquare$

---

## 4. What Is Not Established

- This does **not** determine the exact value of $\mathrm{OR}(C_4 \otimes H_{29})$ or $\mathrm{OR}((C_4 \otimes C_4) \otimes H_{29})$; only the lower bound $\mathrm{OR}(B) \ge 104{,}520$ and upper bound $\mathrm{OR}(A \otimes B) \le 397{,}176$ are proved (and these suffice for strict refutation).
- This does **not** address the companion `SUM` case (separately refuted in `targets/find-1304.0513-sum-or-gap/`), nor the depth-2 case (which holds by JS13 Theorem 3.19: $L_2(A \otimes B) \ge \mathrm{tr}(A) \cdot L_2(B) \ge \mathrm{rk}_\vee(A) \cdot L_2(B)$), nor fanin-2 gate count (though Theorem 2's $O(1/\log n)$ ratio likely adapts to fanin-2 gate count too, this is not claimed here).
- Not formalized in Lean yet; awaiting independent check, Gate 2 novelty check, and blind Pro audit.

## 5. Verification

```bash
.venv/bin/python -B -W error -u targets/jukna-2013-prob7.5-kronecker-or/verify.py
```
`verify.py` verifies every finite claim in pure integer arithmetic (zero floats): $\mathrm{rk}_\vee(C_4) = 4$, the explicit 12-rectangle factorization $C_4 \otimes C_4 = P Q^\top$ ($|P| = |Q| = 48$), primality of $29$, symmetry and exhaustive $(2,2)$-freeness of $H_{29}$ over all $\binom{871}{2} = 378{,}885$ row pairs, node degrees and wire count $397{,}176$ of the 3-layer `OR`-circuit, full end-to-end reachability of all $13{,}936$ outputs via $13{,}936$-bit integer bitmasks, and all integer inequalities for both Theorem 1(1) and Theorem 1(2).
