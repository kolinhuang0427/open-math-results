# Negative Resolution of Ueno's $4n^2$ Barrier Question for the Clique-LP Formula-Size Lower Bound

## 1. Problem Statement and Primary Source

In Kenya Ueno, *"A Stronger LP Bound for Formula Size Lower Bounds via Clique Constraints"*, `arXiv:0902.2146v1` (*Proc. 26th STACS*, 2009, pp. 685–696; journal version *Theor. Comput. Sci.* **434** (2012), 87–97), Ueno strengthens the Karchmer–Kushilevitz–Nisan linear programming lower bound (`KKN95`) for Boolean formula size by adding all clique constraints from the stable set polytope of the monochromatic rectangle intersection graph.

Recall that Karchmer, Kushilevitz, and Nisan (1995) proved that their original LP relaxation $\mathrm{LP}_{\mathrm{KKN}}(M_f)$ cannot prove a lower bound larger than $4n^2$ on the non-monotone De Morgan formula size $L(f)$ of any $n$-variable Boolean function $f : \{0,1\}^n \to \{0,1\}$. In the concluding section of `arXiv:0902.2146v1` (`Ueno_new.tex`, Section 6, lines 45–46), Ueno poses the following open problem:

> *"Whether our technique (or its extensions) can break the $4 n^2$ barrier and improve the best formula size lower bound remains open."*

In this proof, we **negatively resolve Ueno's open question for Ueno's Clique-LP technique**: we prove unconditionally that for every $n \ge 1$ and every non-monotone Boolean function $f : \{0,1\}^n \to \{0,1\}$, Ueno's Clique-LP lower bound satisfies
$$\mathrm{LP}_{\mathrm{clique}}(M_f) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n) \le W(T_n) \le \begin{cases} 2 & (n = 1), \\[2pt] \dfrac{3}{2} n^2 & (n \ge 2), \end{cases}$$
where $T_n$ is the balanced binary tree on $n$ leaves and $W(T_n) \le \frac{3}{2} n^2 - \frac{1}{2}$ for all $n \ge 4$. In particular, Ueno's Clique-LP bound cannot break the $4n^2$ barrier (nor even the $\frac{3}{2}n^2$ barrier for $n \ge 2$) for any non-monotone Boolean function $f$, and therefore cannot improve Håstad's $n^{3-o(1)}$ formula-size lower bound.

Along the way, we also establish:
1. **Tightness and exponential integrality gap (Corollary 1):** For every $n \ge 2$, $n^2 \le \mathrm{LP}_{\mathrm{KKN}}(\mathrm{NEQ}_n) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n) \le \frac{3}{2} n^2$, whereas the exact integer Rectangle Bound satisfies $C^D(\mathrm{NEQ}_n) \ge 2^n$, and $C^D(M_f) \ge 2^{\sqrt{n} - O(\log n)}$ for almost all $f : \{0,1\}^n \to \{0,1\}$.
2. **Necessity of tree coherence and exact boundary with Ueno's extensions (Theorem 2):**
   - Naive KKN95 parity-partition covers with non-coherent split trees across subsets $I \subseteq [n]$ violate clique constraints already at $n = 4$ (explicit $9$-rectangle clique of weight $\frac{9}{8} > 1$).
   - Our single-tree solution $\mathcal{F}(T_3)$ of weight $\frac{25}{2}$ satisfies all clique constraints but violates an explicit $13$-rectangle rank-$3$ constraint ($\frac{13}{4} > 3$).
   - Symmetrizing $T_3$ over the three rooted binary trees on $\{0,1,2\}$ yields a $66$-rectangle cover of $\mathrm{NEQ}_3$ of weight $\frac{25}{2}$ that satisfies **all orthonormal constraints** (the Lovász theta body $\mathrm{TH}(G(\mathrm{NEQ}_3))$ of Grötschel–Lovász–Schrijver `GLS88` mentioned in `Intro.tex`, line 34), certified by an explicit exact rational rank-$7$ positive semidefinite Gram matrix $Y \in \mathbb{Q}^{16 \times 16}$, while still violating a $15$-rectangle rank-$3$ constraint ($\frac{13}{4} > 3$).

### Scope Honesty (What Is Not Established)
- This proof settles the $4n^2$ barrier question for **Ueno's Clique-LP bound** (`LP_bound.tex`, Section 3) on **non-monotone** Boolean functions $f : \{0,1\}^n \to \{0,1\}$.
- It does **not** settle whether Ueno's stronger **extensions** mentioned in `Intro.tex` lines 32–34 — namely the full orthonormal-constraint SDP ($\mathrm{LP}_{\mathrm{TH}}(M_f)$) or the full rank-constraint LP ($\mathrm{LP}_{\mathrm{rank}}(M_f)$) — break the $4n^2$ barrier asymptotically as $n \to \infty$ (our Theorem 2(2) establishes $\mathrm{LP}_{\mathrm{TH}}(M_f) \le \mathrm{LP}_{\mathrm{TH}}(\mathrm{NEQ}_3) \le \frac{25}{2}$ at $n = 3$, leaving the general-$n$ asymptotic behavior of $\mathrm{LP}_{\mathrm{TH}}$ and $\mathrm{LP}_{\mathrm{rank}}$ open).
- It does **not** apply to **monotone** communication matrices (where monochromatic rectangles require $x_i = 1, y_i = 0$ rather than $x_i \neq y_i$, and where even $\mathrm{LP}_{\mathrm{KKN}}$ is already exponential, e.g. $4^h$ on $\mathbf{BRecMAJ}_3^h$). In particular, Ueno's second open problem (`Intro.tex`, lines 115–116) on the asymptotic monotone formula size $L_m(\mathbf{BRecMAJ}_3^h)$ between $4^h + \frac{13}{36}(8/3)^h$ and $5^h$ remains open.

---

## 2. Preliminaries and Exact Definitions

We follow `Intro.tex` (lines 170–193) and `LP_bound.tex` (lines 5–35) of `arXiv:0902.2146v1` verbatim.

Let $V$ be a finite nonempty set of $n = |V| \ge 1$ coordinate indices (canonically $V = [n] = \{0, 1, \dots, n-1\}$). For vectors $x, y \in \{0,1\}^V$ and a subset $I \subseteq V$, we write $x \oplus y \in \mathbb{F}_2^V$ for coordinatewise XOR and $\langle I, x \rangle := \bigoplus_{i \in I} x_i \in \mathbb{F}_2$ (with $\langle \emptyset, x \rangle := 0$).

### 2.1. Communication Matrices and Monochromatic Rectangles

Given a non-monotone Boolean function $f : \{0,1\}^V \to \{0,1\}$, let $X = f^{-1}(1)$ and $Y = f^{-1}(0)$. Its *communication matrix* $M_f$ has cells $X \times Y$; each cell $(x, y) \in X \times Y$ carries the nonempty label set $\{i \in V : x_i \neq y_i\}$.

A *combinatorial rectangle* in $M_f$ is a Cartesian product $r = A \times B$ with $A \subseteq X$ and $B \subseteq Y$. A nonempty rectangle $r = A \times B$ ($A, B \neq \emptyset$) is *monochromatic* if there exists an index $i \in V$ such that $x_i \neq y_i$ for all $(x, y) \in A \times B$. Notice that whenever $A, B \neq \emptyset$, this is equivalent to the existence of $i \in V$ and $b \in \{0, 1\}$ such that $x_i = b$ for all $x \in A$ and $y_i = 1 - b$ for all $y \in B$ (for if $A$ contained both $x$ with $x_i = 0$ and $x'$ with $x'_i = 1$, then any $y \in B$ would agree with one of them on coordinate $i$). Let $\mathcal{R}(M_f)$ denote the set of all nonempty monochromatic rectangles of $M_f$.

*(Remark on empty rectangles: Including the empty rectangle $\emptyset$ in the LP does not affect the optimal value, since $\emptyset$ covers no cells, contributes $+x_\emptyset \ge 0$ to the primal objective, and imposes the vacuous dual constraint $0 \le 1$.)*

Similarly, define the *universal non-equality communication relation* on $V$ by
$$\mathrm{NEQ}(V) := \big\{ (x, y) \in \{0,1\}^V \times \{0,1\}^V : x \neq y \big\},$$
writing $\mathrm{NEQ}_n := \mathrm{NEQ}([n])$. Each cell $(x, y) \in \mathrm{NEQ}(V)$ carries the nonempty label set $\{i \in V : x_i \neq y_i\}$. Let $\mathcal{R}(\mathrm{NEQ}(V))$ denote the set of all nonempty monochromatic combinatorial rectangles $A \times B \subseteq \mathrm{NEQ}(V)$ (i.e., $A, B \subseteq \{0,1\}^V$ nonempty such that $\exists i \in V, b \in \{0,1\}$ with $x_i = b$ for all $x \in A$ and $y_i = 1 - b$ for all $y \in B$). Note that any such rectangle automatically lies inside $\mathrm{NEQ}(V)$ since $A \cap B = \emptyset$.

### 2.2. Ueno's Clique-LP Bound and Weak Duality

For either $M = M_f$ (cell set $C = X \times Y$) or $M = \mathrm{NEQ}(V)$ (cell set $C = \mathrm{NEQ}(V)$), let $G(M) = (\mathcal{R}(M), E(M))$ be the *rectangle intersection graph*, where two distinct rectangles $r_1, r_2 \in \mathcal{R}(M)$ are adjacent if and only if $r_1 \cap r_2 \neq \emptyset$ as subsets of $C$. Let $\mathcal{Q}(M)$ be the set of all cliques of $G(M)$ (families $q \subseteq \mathcal{R}(M)$ of pairwise intersecting nonempty monochromatic rectangles).

Ueno's **Clique-LP** (`LP_bound.tex`, lines 8–28) is the primal linear program
$$\mathrm{LP}_{\mathrm{clique}}(M) := \min \left\{ \sum_{r \in \mathcal{R}(M)} x_r \;\middle|\; \begin{aligned} &\sum_{r \in \mathcal{R}(M) :\, c \in r} x_r = 1 && \forall c \in C, \\ &\sum_{r \in q} x_r \le 1 && \forall q \in \mathcal{Q}(M), \\ &x_r \ge 0 && \forall r \in \mathcal{R}(M) \end{aligned} \right\},$$
and its dual is
$$\mathrm{LP}^*_{\mathrm{clique}}(M) := \max \left\{ \sum_{c \in C} w_c + \sum_{q \in \mathcal{Q}(M)} z_q \;\middle|\; \begin{aligned} &\sum_{c \in r} w_c + \sum_{q \in \mathcal{Q}(M) :\, r \in q} z_q \le 1 && \forall r \in \mathcal{R}(M), \\ &z_q \le 0 && \forall q \in \mathcal{Q}(M) \end{aligned} \right\}.$$
Dropping the clique constraints $\sum_{r \in q} x_r \le 1$ recovers the original KKN95 LP bound $\mathrm{LP}_{\mathrm{KKN}}(M)$, while requiring $x_r \in \{0, 1\}$ yields the integer *Rectangle Bound* (exact disjoint monochromatic rectangle partition number) $C^D(M)$. Thus
$$\mathrm{LP}_{\mathrm{KKN}}(M) \le \mathrm{LP}^*_{\mathrm{clique}}(M) = \mathrm{LP}_{\mathrm{clique}}(M) \le C^D(M) \le L(f) \qquad (\text{for } M = M_f).$$
For completeness, weak duality $\mathrm{LP}^*_{\mathrm{clique}}(M) \le \mathrm{LP}_{\mathrm{clique}}(M)$ is immediate: for any primal-feasible $x$ and dual-feasible $(w, z)$, using $z_q \le 0$ with $1 \ge \sum_{r \in q} x_r$ (hence $z_q \le z_q \sum_{r \in q} x_r$) and $x_r \ge 0$,
$$\sum_{c \in C} w_c + \sum_{q \in \mathcal{Q}(M)} z_q = \sum_{c \in C} w_c \sum_{r \ni c} x_r + \sum_{q \in \mathcal{Q}(M)} z_q \le \sum_{r \in \mathcal{R}(M)} x_r \left(\sum_{c \in r} w_c + \sum_{q \ni r} z_q\right) \le \sum_{r \in \mathcal{R}(M)} x_r.$$
Hence exhibiting a single primal-feasible vector $x$ for $\mathrm{LP}_{\mathrm{clique}}(M_f)$ unconditionally upper-bounds every formula-size lower bound provable by Ueno's Clique-LP dual.

---

## 3. Universal Reduction from $M_f$ to $\mathrm{NEQ}_n$

**Lemma 1 (Monotonicity under Restriction to $M_f$).** *For every integer $n \ge 1$ and every Boolean function $f : \{0,1\}^n \to \{0,1\}$,*
$$\mathrm{LP}_{\mathrm{clique}}(M_f) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n).$$

*Proof.* Let $X = f^{-1}(1)$ and $Y = f^{-1}(0)$. If $X = \emptyset$ or $Y = \emptyset$ ($f$ is constant), then $M_f$ has no cells and $x \equiv 0$ is feasible with value $0 \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n)$.

Assume $X, Y \neq \emptyset$. Since $X \cap Y = \emptyset$, we have $X \times Y \subseteq \mathrm{NEQ}_n$. Let $x \in \mathbb{R}_{\ge 0}^{\mathcal{R}(\mathrm{NEQ}_n)}$ be any feasible primal solution to $\mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n)$. Whenever $R = A \times B \in \mathcal{R}(\mathrm{NEQ}_n)$ has nonempty intersection with $X \times Y$, its restriction
$$R \cap (X \times Y) = (A \cap X) \times (B \cap Y)$$
is a nonempty monochromatic rectangle in $\mathcal{R}(M_f)$ (preserving the monochromatic coordinate $i$). Define $x^{(f)} \in \mathbb{R}_{\ge 0}^{\mathcal{R}(M_f)}$ by merging fibers:
$$x^{(f)}_r := \sum_{\substack{R \in \mathcal{R}(\mathrm{NEQ}_n) \\ R \cap (X \times Y) = r}} x_R \qquad \forall r \in \mathcal{R}(M_f).$$
We verify feasibility and objective bound:
1. **Nonnegativity:** $x^{(f)}_r \ge 0$ since every $x_R \ge 0$.
2. **Exact cell cover:** Fix any cell $c \in X \times Y \subseteq \mathrm{NEQ}_n$. For every $R \in \mathcal{R}(\mathrm{NEQ}_n)$, we have $c \in R \iff c \in R \cap (X \times Y)$. Hence the map $R \mapsto R \cap (X \times Y)$ partitions $\{R \in \mathcal{R}(\mathrm{NEQ}_n) : c \in R\}$ into disjoint fibers indexed by $\{r \in \mathcal{R}(M_f) : c \in r\}$, so
   $$\sum_{r \in \mathcal{R}(M_f) :\, c \in r} x^{(f)}_r = \sum_{R \in \mathcal{R}(\mathrm{NEQ}_n) :\, c \in R} x_R = 1.$$
3. **Clique constraints:** Let $q \in \mathcal{Q}(M_f)$ be any clique in $G(M_f)$, and let its preimage be
   $$Q := \big\{ R \in \mathcal{R}(\mathrm{NEQ}_n) : R \cap (X \times Y) \in q \big\}.$$
   We claim that $Q \in \mathcal{Q}(\mathrm{NEQ}_n)$. Take any two distinct rectangles $R_1, R_2 \in Q$, and set $r_1 := R_1 \cap (X \times Y) \in q$ and $r_2 := R_2 \cap (X \times Y) \in q$.
   - If $r_1 = r_2$, then because $r_1 \in \mathcal{R}(M_f)$ is nonempty, $\emptyset \neq r_1 \subseteq R_1 \cap R_2$.
   - If $r_1 \neq r_2$, then because $q$ is a clique in $G(M_f)$, $\emptyset \neq r_1 \cap r_2 \subseteq R_1 \cap R_2$.
   In both cases $R_1 \cap R_2 \neq \emptyset$, so $Q$ is a clique in $G(\mathrm{NEQ}_n)$. By feasibility of $x$,
   $$\sum_{r \in q} x^{(f)}_r = \sum_{R \in Q} x_R \le 1.$$
4. **Objective value:** Dropping rectangles with $R \cap (X \times Y) = \emptyset$ only decreases (or preserves) the sum:
   $$\sum_{r \in \mathcal{R}(M_f)} x^{(f)}_r = \sum_{\substack{R \in \mathcal{R}(\mathrm{NEQ}_n) \\ R \cap (X \times Y) \neq \emptyset}} x_R \le \sum_{R \in \mathcal{R}(\mathrm{NEQ}_n)} x_R. \qquad \square$$

---

## 4. Tree-Coherent Parity Partitions and the Main Barrier Theorem

### 4.1. Construction of the Tree-Coherent Rectangle Family $\mathcal{F}(T)$

For a finite nonempty coordinate set $V$ ($n = |V| \ge 1$), any nonempty subset $I \subseteq V$, and any $\epsilon \in \{0, 1\}$, define the *parity rectangle*
$$P_{I, \epsilon}(V) := \big\{x \in \{0,1\}^V : \langle I, x \rangle = \epsilon\big\} \times \big\{y \in \{0,1\}^V : \langle I, y \rangle = 1 - \epsilon\big\},$$
and set $P_I(V) := P_{I, 0}(V) \sqcup P_{I, 1}(V) = \{(x, y) \in \{0,1\}^V \times \{0,1\}^V : \langle I, x \oplus y \rangle = 1\}$.

For any subset $I \subseteq V$ and $a \in \{0, 1\}$, define the *equality-parity rectangle*
$$E_{I, a}(V) := H_{I, a}(V) \times H_{I, a}(V) \quad (I \neq \emptyset), \qquad E_\emptyset(V) := \{0,1\}^V \times \{0,1\}^V,$$
where $H_{I, a}(V) := \{z \in \{0,1\}^V : \langle I, z \rangle = a\}$.

When $V = V_1 \sqcup V_2$ is partitioned into two nonempty subsets, we identify $\{0,1\}^V = \{0,1\}^{V_1} \times \{0,1\}^{V_2}$ and write the *product rectangle* of $S_1 = A_1 \times B_1 \subseteq \{0,1\}^{V_1} \times \{0,1\}^{V_1}$ and $S_2 = A_2 \times B_2 \subseteq \{0,1\}^{V_2} \times \{0,1\}^{V_2}$ as
$$S_1 \boxtimes S_2 := (A_1 \times A_2) \times (B_1 \times B_2) \subseteq \{0,1\}^V \times \{0,1\}^V.$$
Note the exact intersection identity $(S_1 \boxtimes S_2) \cap (S'_1 \boxtimes S'_2) = (S_1 \cap S'_1) \boxtimes (S_2 \cap S'_2)$, and that $S_1 \boxtimes S_2 \neq \emptyset \iff S_1 \neq \emptyset \text{ and } S_2 \neq \emptyset$.

Now let $T$ be a **rooted full binary tree** whose leaves are in bijection with $V$ (every internal node has two children). For every nonempty $I \subseteq V$ and every $\epsilon \in \{0, 1\}$, we recursively define a family $\mathcal{P}_{I, \epsilon}(T) \subseteq \mathcal{R}(\mathrm{NEQ}(V))$ of monochromatic rectangles as follows, and write $\mathcal{P}_I(T) := \mathcal{P}_{I, 0}(T) \cup \mathcal{P}_{I, 1}(T)$ and $\mathcal{F}(T) := \bigcup_{\emptyset \neq I \subseteq V} \mathcal{P}_I(T)$:

- **Base case ($|V| = 1$, $V = \{v\}$, so $I = \{v\}$):**
  $$\mathcal{P}_{\{v\}, \epsilon}(T) := \big\{ P_{\{v\}, \epsilon}(\{v\}) \big\} = \big\{ \{\epsilon\} \times \{1 - \epsilon\} \big\}.$$
- **Recursive step ($T = (T_L, T_R)$ with leaf sets $V = V_1 \sqcup V_2$, $n_1 = |V_1| \ge 1$, $n_2 = |V_2| \ge 1$):**
  Write $I_1 := I \cap V_1$ and $I_2 := I \cap V_2$.
  1. If $I_2 = \emptyset$ (so $I = I_1 \neq \emptyset$):
     $$\mathcal{P}_{I, \epsilon}(T) := \big\{ R_1 \boxtimes E_\emptyset(V_2) : R_1 \in \mathcal{P}_{I_1, \epsilon}(T_L) \big\}.$$
  2. If $I_1 = \emptyset$ (so $I = I_2 \neq \emptyset$):
     $$\mathcal{P}_{I, \epsilon}(T) := \big\{ E_\emptyset(V_1) \boxtimes R_2 : R_2 \in \mathcal{P}_{I_2, \epsilon}(T_R) \big\}.$$
  3. If $I_1 \neq \emptyset$ and $I_2 \neq \emptyset$:
     $$\begin{aligned}
     \mathcal{P}_{I, \epsilon}(T) :=\; &\big\{ R_1 \boxtimes E_{I_2, \epsilon}(V_2) : R_1 \in \mathcal{P}_{I_1, 0}(T_L) \big\} \;\cup\; \big\{ R_1 \boxtimes E_{I_2, 1-\epsilon}(V_2) : R_1 \in \mathcal{P}_{I_1, 1}(T_L) \big\} \\
     \cup\; &\big\{ E_{I_1, 0}(V_1) \boxtimes R_2 : R_2 \in \mathcal{P}_{I_2, \epsilon}(T_R) \big\} \;\cup\; \big\{ E_{I_1, 1}(V_1) \boxtimes R_2 : R_2 \in \mathcal{P}_{I_2, 1-\epsilon}(T_R) \big\}.
     \end{aligned}$$

---

### 4.2. Structural Decomposition, Global Distinctness, and Exact Cell Cover

**Lemma 2 (Partition, Distinctness, and Exact Cover).** *For every finite nonempty $V$ ($n = |V| \ge 1$) and every rooted full binary tree $T$ on $V$:*
1. *(Partition)* *For every nonempty $I \subseteq V$ and $\epsilon \in \{0, 1\}$, $\mathcal{P}_{I, \epsilon}(T)$ is a partition of $P_{I, \epsilon}(V)$ into nonempty monochromatic rectangles of $\mathrm{NEQ}(V)$. Consequently, $\mathcal{P}_I(T) = \mathcal{P}_{I, 0}(T) \sqcup \mathcal{P}_{I, 1}(T)$ partitions $P_I(V)$.*
2. *(Global distinctness and recursive decomposition)* *The families $\{\mathcal{P}_{I, \epsilon}(T)\}_{\emptyset \neq I \subseteq V,\, \epsilon \in \{0,1\}}$ are pairwise disjoint, so every rectangle $R \in \mathcal{F}(T)$ arises from a unique pair $(I, \epsilon)$. Moreover, if $T = (T_L, T_R)$ with leaf sets $V = V_1 \sqcup V_2$ ($n_1 = |V_1|, n_2 = |V_2|$), then*
   $$\mathcal{F}(T) = \mathcal{F}_L(T) \sqcup \mathcal{F}_R(T),$$
   *where*
   $$\mathcal{F}_L(T) = \big\{ R_1 \boxtimes C_2 : R_1 \in \mathcal{F}(T_L),\; C_2 \in \mathcal{E}(V_2) \big\}, \qquad \mathcal{F}_R(T) = \big\{ C_1 \boxtimes R_2 : C_1 \in \mathcal{E}(V_1),\; R_2 \in \mathcal{F}(T_R) \big\},$$
   *with $\mathcal{E}(U) := \{E_\emptyset(U)\} \cup \{E_{J, a}(U) : \emptyset \neq J \subseteq U,\, a \in \{0, 1\}\}$ ($|\mathcal{E}(U)| = 2^{|U|+1} - 1$), and every $R \in \mathcal{F}_L(T)$ uniquely determines its factors $(R_1, C_2)$ (and hence the subset $J_2 \subseteq V_2$ and, when $J_2 \neq \emptyset$, the bit $a_2 \in \{0, 1\}$ indexing $C_2$), and symmetrically for $\mathcal{F}_R(T)$. In particular,*
   $$|\mathcal{F}(T)| = \big(2^{n_2 + 1} - 1\big) |\mathcal{F}(T_L)| + \big(2^{n_1 + 1} - 1\big) |\mathcal{F}(T_R)|.$$
3. *(Exact cell cover)* *Defining $x_R := 2^{-(n-1)}$ for every $R \in \mathcal{F}(T)$ and $x_R := 0$ for $R \in \mathcal{R}(\mathrm{NEQ}(V)) \setminus \mathcal{F}(T)$ gives*
   $$\sum_{R \in \mathcal{R}(\mathrm{NEQ}(V)) :\, c \in R} x_R = 1 \qquad \forall c \in \mathrm{NEQ}(V).$$

*Proof.* We prove (1) and (2) jointly by structural induction on $T$.

**Base case ($n = 1$, $V = \{v\}$):** $\mathcal{P}_{\{v\}, 0}(T) = \{\{0\} \times \{1\}\}$ and $\mathcal{P}_{\{v\}, 1}(T) = \{\{1\} \times \{0\}\}$ are distinct nonempty monochromatic rectangles partitioning $P_{\{v\}, 0}(\{v\})$ and $P_{\{v\}, 1}(\{v\})$, respectively, with $|\mathcal{F}(T)| = 2$.

**Inductive step ($T = (T_L, T_R)$, $V = V_1 \sqcup V_2$):**
- *Proof of (1):* In Case 1 ($I_2 = \emptyset$), $P_{I, \epsilon}(V) = P_{I_1, \epsilon}(V_1) \boxtimes E_\emptyset(V_2)$; since $\mathcal{P}_{I_1, \epsilon}(T_L)$ partitions $P_{I_1, \epsilon}(V_1)$ into nonempty monochromatic rectangles by induction, taking $\boxtimes E_\emptyset(V_2)$ yields a partition of $P_{I, \epsilon}(V)$ into nonempty monochromatic rectangles (with the same monochromatic coordinate in $V_1$). Case 2 ($I_1 = \emptyset$) is symmetric. In Case 3 ($I_1 \neq \emptyset$ and $I_2 \neq \emptyset$), a pair $((x_1, x_2), (y_1, y_2)) \in \{0,1\}^V \times \{0,1\}^V$ belongs to $P_{I, \epsilon}(V)$ iff $\langle I_1, x_1 \rangle \oplus \langle I_2, x_2 \rangle = \epsilon$ and $\langle I_1, y_1 \rangle \oplus \langle I_2, y_2 \rangle = 1 - \epsilon$. Partitioning $P_{I, \epsilon}(V)$ into four pairwise disjoint blocks according to $(\langle I_1, x_1 \rangle, \langle I_1, y_1 \rangle) \in \{0, 1\}^2$:
  - $(0, 1) \iff \langle I_2, x_2 \rangle = \epsilon = \langle I_2, y_2 \rangle$, giving $P_{I_1, 0}(V_1) \boxtimes E_{I_2, \epsilon}(V_2)$;
  - $(1, 0) \iff \langle I_2, x_2 \rangle = 1 - \epsilon = \langle I_2, y_2 \rangle$, giving $P_{I_1, 1}(V_1) \boxtimes E_{I_2, 1 - \epsilon}(V_2)$;
  - $(0, 0) \iff \langle I_2, x_2 \rangle = \epsilon$ and $\langle I_2, y_2 \rangle = 1 - \epsilon$, giving $E_{I_1, 0}(V_1) \boxtimes P_{I_2, \epsilon}(V_2)$;
  - $(1, 1) \iff \langle I_2, x_2 \rangle = 1 - \epsilon$ and $\langle I_2, y_2 \rangle = \epsilon$, giving $E_{I_1, 1}(V_1) \boxtimes P_{I_2, 1 - \epsilon}(V_2)$.
  Note that $H_{I_j, a}(V_j) \neq \emptyset$ whenever $I_j \neq \emptyset$, so all four factors $E_{I_j, a}(V_j)$ are nonempty. By the induction hypothesis on $T_L$ and $T_R$, the four unions in Case 3 partition these four disjoint blocks into nonempty monochromatic rectangles. Hence $\mathcal{P}_{I, \epsilon}(T)$ partitions $P_{I, \epsilon}(V)$. Since $P_{I, 0}(V) \cap P_{I, 1}(V) = \emptyset$, $\mathcal{P}_I(T) = \mathcal{P}_{I, 0}(T) \sqcup \mathcal{P}_{I, 1}(T)$ partitions $P_I(V)$.

- *Proof of (2):* First, we show that the $2^{|U|+1} - 1$ rectangles in $\mathcal{E}(U)$ are pairwise distinct for any nonempty $U$. Every $E_\emptyset(U)$ has row-set $\{0,1\}^U$ of size $2^{|U|}$, whereas every $E_{J, a}(U)$ ($J \neq \emptyset$) has row-set $H_{J, a}(U)$ of size $2^{|U|-1} < 2^{|U|}$. Moreover, if $H_{J, a}(U) = H_{J', a'}(U)$ for nonempty $J, J' \subseteq U$, then their parallel linear hyperplanes coincide:
  $$H_{J, 0}(U) = \{z \oplus z' : z, z' \in H_{J, a}(U)\} = \{z \oplus z' : z, z' \in H_{J', a'}(U)\} = H_{J', 0}(U).$$
  Taking orthogonal complements over $\mathbb{F}_2^U$ yields $\{0, J\} = H_{J, 0}(U)^\perp = H_{J', 0}(U)^\perp = \{0, J'\}$, forcing $J = J'$ (as $J, J' \neq 0$), and evaluating $\langle J, z \rangle$ at any $z \in H_{J, a}(U)$ forces $a = a'$. Thus $C \in \mathcal{E}(U)$ uniquely determines its index ($J = \emptyset$, or nonempty $J \subseteq U$ and $a \in \{0, 1\}$), and $|\mathcal{E}(U)| = 1 + 2(2^{|U|} - 1) = 2^{|U|+1} - 1$.

  Next, observe that $\mathcal{F}_L(T) \cap \mathcal{F}_R(T) = \emptyset$: every $R = R_1 \boxtimes C_2 \in \mathcal{F}_L(T)$ has $C_2 = H \times H$ with $H \neq \emptyset$, so picking any $(x_1, y_1) \in R_1$ and $z_2 \in H$ yields $((x_1, z_2), (y_1, z_2)) \in R$ whose $V_2$-projection is the diagonal pair $(z_2, z_2)$. By contrast, every $R' = C_1 \boxtimes R_2 \in \mathcal{F}_R(T)$ has $R_2 \subseteq \mathrm{NEQ}(V_2)$, which contains no diagonal pair $(z_2, z_2)$.

  Within $\mathcal{F}_L(T)$, every $R = R_1 \boxtimes C_2$ is a Cartesian product of two nonempty sets, so $R$ uniquely determines both $R_1 \in \mathcal{F}(T_L)$ and $C_2 \in \mathcal{E}(V_2)$. By induction, $R_1$ uniquely determines $(I_1, \epsilon_1)$ with $R_1 \in \mathcal{P}_{I_1, \epsilon_1}(T_L)$. In the definition of $\mathcal{P}_{I, \epsilon}(T)$:
  - If $C_2 = E_\emptyset(V_2)$, then $R_1 \boxtimes C_2$ occurs exclusively in Case 1 for the unique pair $(I, \epsilon) = (I_1, \epsilon_1)$.
  - If $C_2 = E_{I_2, a_2}(V_2)$ ($I_2 \neq \emptyset$), then $R_1 \boxtimes C_2$ occurs exclusively in Case 3 for the unique pair $(I, \epsilon) = (I_1 \sqcup I_2, \epsilon_1 \oplus a_2)$ (since $\epsilon_1 = 0 \implies a_2 = \epsilon$ and $\epsilon_1 = 1 \implies a_2 = 1 - \epsilon = 1 \oplus \epsilon$).
  By symmetry, every $R' = C_1 \boxtimes R_2 \in \mathcal{F}_R(T)$ occurs with multiplicity exactly $1$ across all pairs $(I, \epsilon)$ (from Case 2 when $C_1 = E_\emptyset(V_1)$, and from Case 3 with $I = I_1 \sqcup I_2$ and $\epsilon = a_1 \oplus \epsilon_2$ when $C_1 = E_{I_1, a_1}(V_1)$ and $R_2 \in \mathcal{P}_{I_2, \epsilon_2}(T_R)$).

  Thus $\mathcal{F}(T) = \bigsqcup_{\emptyset \neq I \subseteq V} \bigsqcup_{\epsilon \in \{0,1\}} \mathcal{P}_{I, \epsilon}(T) = \mathcal{F}_L(T) \sqcup \mathcal{F}_R(T)$, and
  $$|\mathcal{F}(T)| = |\mathcal{F}_L(T)| + |\mathcal{F}_R(T)| = |\mathcal{E}(V_2)| \cdot |\mathcal{F}(T_L)| + |\mathcal{E}(V_1)| \cdot |\mathcal{F}(T_R)| = (2^{n_2+1} - 1)|\mathcal{F}(T_L)| + (2^{n_1+1} - 1)|\mathcal{F}(T_R)|.$$

- *Proof of (3):* Fix any cell $c = (x, y) \in \mathrm{NEQ}(V)$, and let $d := x \oplus y \in \mathbb{F}_2^V \setminus \{0\}$. By (1) and (2), $\mathcal{F}(T) = \bigsqcup_{\emptyset \neq I \subseteq V} \mathcal{P}_I(T)$ where each $\mathcal{P}_I(T)$ partitions $P_I(V) = \{(x', y') : \langle I, x' \oplus y' \rangle = 1\}$. Therefore,
  $$\#\{R \in \mathcal{F}(T) : c \in R\} = \#\{\emptyset \neq I \subseteq V : \langle I, d \rangle = 1\} = 2^{n-1},$$
  because $I \mapsto \langle I, d \rangle$ is a nonzero $\mathbb{F}_2$-linear functional on $\mathbb{F}_2^V$ (since $d \neq 0$) and hence takes the value $1$ on exactly half of $\mathbb{F}_2^V$ (all of which are nonempty, as $\langle \emptyset, d \rangle = 0$). Multiplying by $x_R = 2^{-(n-1)}$ yields $\sum_{R \ni c} x_R = 2^{n-1} \cdot 2^{-(n-1)} = 1$. $\square$

---

### 4.3. The Tree-Coherent Clique Bound

**Lemma 3 (Tree-Coherent Clique Bound).** *For every finite nonempty coordinate set $V$ ($n = |V| \ge 1$), every rooted full binary tree $T$ on $V$, and every clique $Q \subseteq \mathcal{F}(T)$ in the rectangle intersection graph $G(\mathrm{NEQ}(V))$,*
$$|Q| \le 2^{n - 1}.$$
*Consequently, the uniform weight assignment $x_R = 2^{-(n-1)}$ on $\mathcal{F}(T)$ (and $0$ outside $\mathcal{F}(T)$) satisfies every clique constraint $\sum_{r \in q} x_r \le 1$ of $\mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}(V))$.*

*Proof.* We proceed by structural induction on $T$.

**Base case ($n = 1$):** $\mathcal{F}(T) = \{\{0\} \times \{1\}, \{1\} \times \{0\}\}$ consists of two disjoint rectangles, so any clique $Q \subseteq \mathcal{F}(T)$ satisfies $|Q| \le 1 = 2^{1 - 1}$.

**Inductive step ($T = (T_L, T_R)$ with leaf sets $V = V_1 \sqcup V_2$, $n_1 = |V_1| \ge 1$, $n_2 = |V_2| \ge 1$, $n = n_1 + n_2$):**
By Lemma 2(2), $\mathcal{F}(T) = \mathcal{F}_L(T) \sqcup \mathcal{F}_R(T)$, so we may partition $Q = Q_L \sqcup Q_R$ where $Q_L := Q \cap \mathcal{F}_L(T)$ and $Q_R := Q \cap \mathcal{F}_R(T)$.

By Lemma 2(2), every $R \in Q_L$ factors uniquely as $R = R_1 \boxtimes C_2$ with $R_1 \in \mathcal{P}_{I_1}(T_L)$ for a unique nonempty $I_1 \subseteq V_1$ and $C_2 \in \mathcal{E}(V_2)$ indexed by a unique subset $I_2 \subseteq V_2$ (plus a bit $a_2 \in \{0,1\}$ if $I_2 \neq \emptyset$). Symmetrically, every $R' \in Q_R$ factors uniquely as $R' = C_1 \boxtimes R_2$ with $C_1 \in \mathcal{E}(V_1)$ indexed by a unique $I'_1 \subseteq V_1$ (plus $a'_1 \in \{0,1\}$ if $I'_1 \neq \emptyset$) and $R_2 \in \mathcal{P}_{I'_2}(T_R)$ for a unique nonempty $I'_2 \subseteq V_2$.

Define the four subset families:
$$\begin{aligned}
\mathcal{A}_1 &:= \big\{ I_1 \subseteq V_1 : \exists (R_1 \boxtimes C_2) \in Q_L \text{ with } R_1 \in \mathcal{P}_{I_1}(T_L) \big\} \subseteq 2^{V_1} \setminus \{\emptyset\}, \\
\mathcal{B}_2 &:= \big\{ I_2 \subseteq V_2 : \exists (R_1 \boxtimes C_2) \in Q_L \text{ with } C_2 \text{ indexed by } I_2 \big\} \subseteq 2^{V_2}, \\
\mathcal{B}_1 &:= \big\{ I'_1 \subseteq V_1 : \exists (C_1 \boxtimes R_2) \in Q_R \text{ with } C_1 \text{ indexed by } I'_1 \big\} \subseteq 2^{V_1}, \\
\mathcal{A}_2 &:= \big\{ I'_2 \subseteq V_2 : \exists (C_1 \boxtimes R_2) \in Q_R \text{ with } R_2 \in \mathcal{P}_{I'_2}(T_R) \big\} \subseteq 2^{V_2} \setminus \{\emptyset\}.
\end{aligned}$$
Set $a_1 := |\mathcal{A}_1|$, $b_1 := |\mathcal{B}_1|$, $a_2 := |\mathcal{A}_2|$, $b_2 := |\mathcal{B}_2|$. We establish four claims:

1. **Injective product bound ($|Q_L| \le a_1 b_2$ and $|Q_R| \le b_1 a_2$):**
   Take any two rectangles $R = R_1 \boxtimes C_2$ and $\widetilde{R} = \widetilde{R}_1 \boxtimes \widetilde{C}_2$ in $Q_L$. Since $Q$ is a clique, $\emptyset \neq R \cap \widetilde{R} = (R_1 \cap \widetilde{R}_1) \boxtimes (C_2 \cap \widetilde{C}_2)$, which implies both $R_1 \cap \widetilde{R}_1 \neq \emptyset$ and $C_2 \cap \widetilde{C}_2 \neq \emptyset$.
   - If $R_1, \widetilde{R}_1 \in \mathcal{P}_{I_1}(T_L)$ for the same $I_1 \in \mathcal{A}_1$, then since $\mathcal{P}_{I_1}(T_L)$ is a pairwise disjoint family (Lemma 2(1)), $R_1 \cap \widetilde{R}_1 \neq \emptyset$ forces $R_1 = \widetilde{R}_1$. Thus each $I_1 \in \mathcal{A}_1$ determines a **unique** rectangle $R_1(I_1) \in \mathcal{P}_{I_1}(T_L)$ occurring as a left factor in $Q_L$.
   - If $C_2, \widetilde{C}_2 \in \mathcal{E}(V_2)$ are indexed by the same subset $I_2 \in \mathcal{B}_2$, then either $I_2 = \emptyset$ (so $C_2 = E_\emptyset(V_2) = \widetilde{C}_2$) or $I_2 \neq \emptyset$, in which case $E_{I_2, 0}(V_2) \cap E_{I_2, 1}(V_2) = \emptyset$ (because $H_{I_2, 0}(V_2) \cap H_{I_2, 1}(V_2) = \emptyset$), so $C_2 \cap \widetilde{C}_2 \neq \emptyset$ forces $C_2 = \widetilde{C}_2$. Thus each $I_2 \in \mathcal{B}_2$ determines a **unique** right factor $C_2(I_2) \in \mathcal{E}(V_2)$ occurring in $Q_L$.
   Hence the map $R_1 \boxtimes C_2 \mapsto (I_1, I_2)$ is injective from $Q_L$ into $\mathcal{A}_1 \times \mathcal{B}_2$, yielding $|Q_L| \le a_1 b_2$. By symmetry, $|Q_R| \le b_1 a_2$.

2. **Inductive half-space bounds ($a_1 \le 2^{n_1 - 1}$ and $a_2 \le 2^{n_2 - 1}$):**
   Let $Q_1 := \{R_1(I_1) : I_1 \in \mathcal{A}_1\} \subseteq \mathcal{F}(T_L)$. Since $\mathcal{P}_{I_1}(T_L) \cap \mathcal{P}_{I'_1}(T_L) = \emptyset$ for $I_1 \neq I'_1$ (Lemma 2(2)), we have $|Q_1| = |\mathcal{A}_1| = a_1$. For any $I_1, I'_1 \in \mathcal{A}_1$, choose $R = R_1(I_1) \boxtimes C_2 \in Q_L$ and $\widetilde{R} = R_1(I'_1) \boxtimes \widetilde{C}_2 \in Q_L$; since $Q$ is a clique, $R \cap \widetilde{R} \neq \emptyset \implies R_1(I_1) \cap R_1(I'_1) \neq \emptyset$. Thus $Q_1$ is a clique in $\mathcal{F}(T_L)$, so the induction hypothesis on $T_L$ gives $a_1 = |Q_1| \le 2^{n_1 - 1}$. By symmetry, $a_2 \le 2^{n_2 - 1}$.

3. **Cross-disjointness ($\mathcal{A}_1 \cap \mathcal{B}_1 = \emptyset$ and $\mathcal{A}_2 \cap \mathcal{B}_2 = \emptyset$):**
   Suppose toward a contradiction that $I_1 \in \mathcal{A}_1 \cap \mathcal{B}_1$. Note $I_1 \neq \emptyset$ because $\mathcal{A}_1 \subseteq 2^{V_1} \setminus \{\emptyset\}$. Pick $R = R_1 \boxtimes C_2 \in Q_L$ with $R_1 \in \mathcal{P}_{I_1}(T_L)$ and $R' = C_1 \boxtimes R_2 \in Q_R$ with $C_1 = E_{I_1, a_1}(V_1)$ for some $a_1 \in \{0, 1\}$. Since $Q$ is a clique, $\emptyset \neq R \cap R' = (R_1 \cap E_{I_1, a_1}(V_1)) \boxtimes (C_2 \cap R_2)$, so there exists $(x_1, y_1) \in R_1 \cap E_{I_1, a_1}(V_1)$. Since $R_1 \subseteq P_{I_1}(V_1)$, we have $\langle I_1, x_1 \rangle \neq \langle I_1, y_1 \rangle$; yet since $(x_1, y_1) \in E_{I_1, a_1}(V_1)$, we have $\langle I_1, x_1 \rangle = a_1 = \langle I_1, y_1 \rangle$, a contradiction. Therefore $\mathcal{A}_1 \cap \mathcal{B}_1 = \emptyset$, and symmetrically $\mathcal{A}_2 \cap \mathcal{B}_2 = \emptyset$.

4. **Bilinear inequality:**
   Since $\mathcal{A}_1, \mathcal{B}_1 \subseteq 2^{V_1}$ are disjoint and $\mathcal{A}_2, \mathcal{B}_2 \subseteq 2^{V_2}$ are disjoint, we have $b_1 \le 2^{n_1} - a_1$ and $b_2 \le 2^{n_2} - a_2$. Using Claim 2 ($2^{n_1 - 1} - a_1 \ge 0$ and $2^{n_2 - 1} - a_2 \ge 0$), Claim 1 gives
   $$\begin{aligned}
   |Q| = |Q_L| + |Q_R| &\le a_1 (2^{n_2} - a_2) + (2^{n_1} - a_1) a_2 \\
   &= a_1 2^{n_2} + a_2 2^{n_1} - 2 a_1 a_2 \\
   &= 2^{n_1 + n_2 - 1} - 2 \big(2^{n_1 - 1} - a_1\big)\big(2^{n_2 - 1} - a_2\big) \\
   &\le 2^{n_1 + n_2 - 1} = 2^{n - 1}.
   \end{aligned}$$
   *(Note that the algebra also holds verbatim if $Q_L = \emptyset$ or $Q_R = \emptyset$, where $a_1 = 0$ or $a_2 = 0$.)*

Finally, for any clique $q \in \mathcal{Q}(\mathrm{NEQ}(V))$, setting $Q := q \cap \mathcal{F}(T)$ gives a clique $Q \subseteq \mathcal{F}(T)$, so $\sum_{r \in q} x_r = |Q| \cdot 2^{-(n-1)} \le 1$. $\square$

---

### 4.4. Weight Recurrence and Main Theorem

**Lemma 4 (Quadratic Upper Bound on $W(T_n)$).** *For any rooted full binary tree $T$ on $n$ leaves, let $W(T) := |\mathcal{F}(T)| \cdot 2^{-(n-1)}$ be the total primal weight of $\mathcal{F}(T)$. Then $W(\text{leaf}) = 2$, and for $T = (T_L, T_R)$ with $|V_1| = n_1, |V_2| = n_2$:*
$$W(T) = \big(2 - 2^{-n_2}\big) W(T_L) + \big(2 - 2^{-n_1}\big) W(T_R).$$
*In particular, letting $T_n$ be the balanced binary tree defined recursively by $n_1 = \lfloor n/2 \rfloor$, $n_2 = \lceil n/2 \rceil$ for $n \ge 2$, we have:*
- $W(T_1) = 2$, $W(T_2) = 6$, $W(T_3) = \frac{25}{2}$, $W(T_4) = 21$, $W(T_5) = \frac{265}{8}$, $W(T_6) = \frac{375}{8}$, $W(T_7) = \frac{2035}{32}$;
- $W(T_n) \le \frac{3}{2} n^2 - \frac{1}{2}$ for all $n \ge 4$, and therefore $W(T_n) \le \frac{3}{2} n^2$ for all $n \ge 2$;
- *Along powers of two ($n = 2^k$, $k \ge 0$),*
  $$\frac{W(T_{2^k})}{(2^k)^2} = 2 \prod_{j=0}^{k-1} \left(1 - 2^{-(2^j + 1)}\right) \xrightarrow[k \to \infty]{} 2 \prod_{j=0}^{\infty} \left(1 - 2^{-(2^j + 1)}\right) \approx 1.268991.$$

*Proof.* Dividing the cardinality recurrence of Lemma 2(2) by $2^{n-1} = 2^{n_1 + n_2 - 1}$ gives
$$W(T) = \frac{2^{n_2 + 1} - 1}{2^{n_2}} \cdot \frac{|\mathcal{F}(T_L)|}{2^{n_1 - 1}} + \frac{2^{n_1 + 1} - 1}{2^{n_1}} \cdot \frac{|\mathcal{F}(T_R)|}{2^{n_2 - 1}} = \big(2 - 2^{-n_2}\big) W(T_L) + \big(2 - 2^{-n_1}\big) W(T_R).$$
Direct evaluation yields:
- $W(T_1) = 2$;
- $W(T_2) = 2(2 - \frac{1}{2}) \cdot 2 = 6 = \frac{3}{2} \cdot 2^2$;
- $W(T_3) = (2 - \frac{1}{4}) \cdot 2 + (2 - \frac{1}{2}) \cdot 6 = \frac{7}{2} + 9 = \frac{25}{2} < \frac{3}{2} \cdot 3^2 = \frac{27}{2}$;
- $W(T_4) = 2(2 - \frac{1}{4}) \cdot 6 = 21 \le \frac{3}{2} \cdot 4^2 - \frac{1}{2} = \frac{47}{2}$;
- $W(T_5) = (2 - \frac{1}{8}) \cdot 6 + (2 - \frac{1}{4}) \cdot \frac{25}{2} = \frac{45}{4} + \frac{175}{8} = \frac{265}{8} \le \frac{3}{2} \cdot 5^2 - \frac{1}{2} = 37$;
- $W(T_6) = 2(2 - \frac{1}{8}) \cdot \frac{25}{2} = \frac{375}{8} \le \frac{3}{2} \cdot 6^2 - \frac{1}{2} = \frac{107}{2}$;
- $W(T_7) = (2 - \frac{1}{16}) \cdot \frac{25}{2} + (2 - \frac{1}{8}) \cdot 21 = \frac{775}{32} + \frac{315}{8} = \frac{2035}{32} \le \frac{3}{2} \cdot 7^2 - \frac{1}{2} = 73$.

Now prove $W(T_n) \le \frac{3}{2} n^2 - \frac{1}{2}$ for all $n \ge 4$ by strong induction on $n$. The base cases $n \in \{4, 5, 6, 7\}$ are checked above. For $n \ge 8$, both $n_1 = \lfloor n/2 \rfloor \ge 4$ and $n_2 = \lceil n/2 \rceil \ge 4$. Note that $n_1^2 + n_2^2 = \frac{1}{2}(n^2 + (n \bmod 2)) \le \frac{1}{2}(n^2 + 1)$ (for $n = 2k$, $2k^2 = \frac{1}{2} n^2$; for $n = 2k+1$, $k^2 + (k+1)^2 = \frac{1}{2}(n^2 + 1)$). Since $2 - 2^{-n_j} < 2$, the induction hypothesis gives
$$W(T_n) < 2 W(T_{n_1}) + 2 W(T_{n_2}) \le 2\left(\frac{3}{2} n_1^2 - \frac{1}{2}\right) + 2\left(\frac{3}{2} n_2^2 - \frac{1}{2}\right) = 3(n_1^2 + n_2^2) - 2 \le \frac{3}{2}(n^2 + 1) - 2 = \frac{3}{2} n^2 - \frac{1}{2}.$$
Finally, for $n = 2^k$ ($k \ge 1$), $W(T_{2^k}) = 2(2 - 2^{-2^{k-1}}) W(T_{2^{k-1}}) = 4(1 - 2^{-(2^{k-1}+1)}) W(T_{2^{k-1}})$; dividing by $4^k$ and iterating down to $k = 0$ ($W(T_1) = 2$) yields the product formula. $\square$

---

**Theorem 1 (Quadratic Barrier for Ueno's Clique-LP Bound).** *For every integer $n \ge 1$ and every non-monotone Boolean function $f : \{0,1\}^n \to \{0,1\}$,*
$$\mathrm{LP}_{\mathrm{clique}}(M_f) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n) \le W(T_n) \le \begin{cases} 2 & (n = 1), \\[2pt] \dfrac{3}{2} n^2 & (n \ge 2). \end{cases}$$
*In particular, for every $n \ge 1$ and every non-monotone Boolean function $f : \{0,1\}^n \to \{0,1\}$, $\mathrm{LP}_{\mathrm{clique}}(M_f) < 4n^2$. Thus Ueno's Clique-LP technique cannot break the $4n^2$ barrier and cannot improve Håstad's $n^{3-o(1)}$ formula-size lower bound.*

*Proof.* By Lemma 2(3) and Lemma 3, the vector $x$ assigning weight $2^{-(n-1)}$ to every rectangle in $\mathcal{F}(T_n)$ and $0$ elsewhere is primal-feasible for $\mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n)$, with total weight $W(T_n)$. Combining with Lemma 1 and Lemma 4 yields $\mathrm{LP}_{\mathrm{clique}}(M_f) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n) \le W(T_n) \le \frac{3}{2}n^2 < 4n^2$ for all $n \ge 2$, and $W(T_1) = 2 < 4 \cdot 1^2$ for $n = 1$. $\square$

---

**Corollary 1 (Pinning $\mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n)$ and Exponential Integrality Gap to the Rectangle Bound $C^D$).**
1. *For every $n \ge 2$,*
   $$n^2 \le \mathrm{LP}_{\mathrm{KKN}}(\mathrm{PARITY}_n) \le \mathrm{LP}_{\mathrm{KKN}}(\mathrm{NEQ}_n) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n) \le \frac{3}{2} n^2.$$
2. *For the universal matrix $\mathrm{NEQ}_n$, the exact integer Rectangle Bound satisfies $C^D(\mathrm{NEQ}_n) \ge 2^n$, giving an exponential integrality gap $\dfrac{C^D(\mathrm{NEQ}_n)}{\mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n)} \ge \dfrac{2^{n+1}}{3n^2}$.*
3. *For almost all non-monotone Boolean functions $f : \{0,1\}^n \to \{0,1\}$, $C^D(M_f) \ge 2^{\sqrt{n} - O(\log n)}$, giving a stretched-exponential integrality gap $\dfrac{C^D(M_f)}{\mathrm{LP}_{\mathrm{clique}}(M_f)} \ge \dfrac{2^{\sqrt{n} - O(\log n)}}{\frac{3}{2} n^2}$ between Ueno's Clique-LP and the integer Rectangle Bound even on Boolean function communication matrices.*

*Proof.*
1. For $f = \mathrm{PARITY}_n$ ($X = \{x \in \{0,1\}^n : \bigoplus_i x_i = 1\}$, $Y = \{y \in \{0,1\}^n : \bigoplus_i y_i = 0\}$, $|X| = |Y| = 2^{n-1}$), define the KKN95 dual weights $w(x,y) := \frac{2n}{2^{n-1}} - \frac{n^2}{4^{n-1}}$ when $d_H(x,y) = 1$, and $w(x,y) := -\frac{n^2}{4^{n-1}}$ when $d_H(x,y) \ge 3$. In any monochromatic rectangle $A \times B \subseteq X \times Y$ (monochromatic on some coordinate $i$), a pair $(x,y) \in A \times B$ has $d_H(x,y) = 1$ if and only if $y = x \oplus e_i$; hence the number $m_1$ of distance-$1$ pairs in $A \times B$ satisfies $m_1 \le \min(|A|, |B|)$, so $|A||B| \ge m_1^2$. Thus
   $$\sum_{(x,y) \in A \times B} w(x,y) = m_1 \frac{2n}{2^{n-1}} - |A||B| \frac{n^2}{4^{n-1}} \le m_1 \frac{2n}{2^{n-1}} - m_1^2 \frac{n^2}{4^{n-1}} = 1 - \left(1 - \frac{m_1 n}{2^{n-1}}\right)^2 \le 1.$$
   Since $M_{\mathrm{PARITY}_n}$ has $4^{n-1}$ total cells, of which $n \cdot 2^{n-1}$ have $d_H(x,y) = 1$, the dual objective is $(n \cdot 2^{n-1})\frac{2n}{2^{n-1}} - 4^{n-1}\frac{n^2}{4^{n-1}} = 2n^2 - n^2 = n^2$, giving $\mathrm{LP}_{\mathrm{KKN}}(\mathrm{PARITY}_n) \ge n^2$. By the same restriction argument as Lemma 1 (without clique constraints), $\mathrm{LP}_{\mathrm{KKN}}(\mathrm{PARITY}_n) \le \mathrm{LP}_{\mathrm{KKN}}(\mathrm{NEQ}_n)$, and Theorem 1 completes the chain of inequalities.
2. Let $N := 2^n \ge 2$. The adjacency matrix of $\mathrm{NEQ}_n$ is $J_N - I_N$, which is invertible over $\mathbb{R}$ with explicit inverse $(J_N - I_N)^{-1} = \frac{1}{N - 1} J_N - I_N$, so $\mathrm{rank}_{\mathbb{R}}(J_N - I_N) = N = 2^n$. Any disjoint monochromatic rectangle partition $\mathrm{NEQ}_n = \bigsqcup_{t=1}^s (A_t \times B_t)$ expresses $J_N - I_N = \sum_{t=1}^s \mathbf{1}_{A_t} \mathbf{1}_{B_t}^T$ as a sum of $s$ rank-$1$ matrices, forcing $s \ge \mathrm{rank}_{\mathbb{R}}(J_N - I_N) = 2^n$.
3. Suppose $M_f = \bigsqcup_{t=1}^s (A_t \times B_t)$ is a disjoint monochromatic rectangle partition of size $s = C^D(M_f) \ge 1$. We construct a deterministic Karchmer–Wigderson communication protocol for $f$ (following Aho–Ullman–Yannakakis, 1983). Alice holds $x \in f^{-1}(1)$ and Bob holds $y \in f^{-1}(0)$; let $t^* \in [s]$ be the unique index with $(x, y) \in A_{t^*} \times B_{t^*}$. The players maintain an active set $U \subseteq [s]$ with $t^* \in U$ (initially $U = [s]$). For $t \in U$, define $\mathrm{Row}(t, U) := \{t' \in U : A_t \cap A_{t'} \neq \emptyset\}$ and $\mathrm{Col}(t, U) := \{t' \in U : B_t \cap B_{t'} \neq \emptyset\}$. Because the rectangles are pairwise disjoint, $\mathrm{Row}(t, U) \cap \mathrm{Col}(t, U) = \{t\}$, so $|\mathrm{Row}(t, U)| + |\mathrm{Col}(t, U)| \le |U| + 1$.
   - While $|U| \ge 2$: if there exists $t \in U$ with $x \in A_t$ and $|\mathrm{Row}(t, U)| \le \lfloor(|U|+1)/2\rfloor$, Alice sends a flag bit `1` followed by $t$ ($\lceil \log_2 |U| \rceil$ bits); since $x \in A_t \cap A_{t^*}$, we have $t^* \in \mathrm{Row}(t, U)$, and both players update $U \leftarrow \mathrm{Row}(t, U)$. Otherwise Alice sends `0`; then in particular $|\mathrm{Row}(t^*, U)| > (|U|+1)/2$, forcing $|\mathrm{Col}(t^*, U)| \le \lfloor(|U|+1)/2\rfloor$, so Bob picks any $t \in U$ with $y \in B_t$ and $|\mathrm{Col}(t, U)| \le \lfloor(|U|+1)/2\rfloor$ (guaranteed to exist since $t^*$ qualifies) and sends $t$ ($\lceil \log_2 |U| \rceil$ bits); since $y \in B_t \cap B_{t^*}$, $t^* \in \mathrm{Col}(t, U)$, and both players update $U \leftarrow \mathrm{Col}(t, U)$.
   Since $\lfloor(2^k + 1)/2\rfloor = 2^{k-1}$, an easy induction shows that $|U| \le 2^k$ drops to $1$ in at most $k$ rounds, so the loop terminates in at most $\lceil \log_2 s \rceil$ rounds using at most $1 + \lceil \log_2 s \rceil$ bits per round, when $U = \{t^*\}$ reveals the monochromatic coordinate of $R_{t^*}$. Thus the protocol has depth $d \le \lceil \log_2 s \rceil (1 + \lceil \log_2 s \rceil)$ and at most $2^d$ leaves. By Karchmer–Wigderson (1990),
   $$L(f) \le 2^{\lceil \log_2 s \rceil (1 + \lceil \log_2 s \rceil)}.$$
   On the other hand, for $n \ge 1$ and $L \ge 1$, the number of De Morgan formulas on $n$ variables of size $\ell \ge 1$ is at most $C_{\ell-1} 2^{\ell-1} (2n)^\ell \le 4^{\ell-1} 2^{\ell-1} (2n)^\ell = \frac{1}{8}(16n)^\ell$ (using the Catalan bound $C_{\ell-1} = \frac{1}{\ell}\binom{2\ell-2}{\ell-1} \le 4^{\ell-1}$ for full binary trees with $\ell$ leaves, $2^{\ell-1}$ for $\wedge/\vee$ gate labels, and $(2n)^\ell$ for literal labels). Including the $2$ constant functions, the number of Boolean functions on $n$ variables of formula size at most $L$ is at most
   $$2 + \sum_{\ell=1}^L \frac{1}{8}(16n)^\ell \le 2 + \frac{1}{4}(16n)^L \le (16n)^L.$$
   Out of $2^{2^n}$ Boolean functions on $n$ variables, setting $L_0 := \lfloor 2^{n-1} / \log_2(16n) \rfloor$ gives at most $(16n)^{L_0} \le 2^{2^{n-1}}$ functions of size $\le L_0$, so a $1 - 2^{-2^{n-1}}$ fraction of Boolean functions satisfy $L(f) > L_0$, hence $\log_2 L(f) \ge n - 1 - \log_2 \log_2(16n)$ (for $n \ge 2$). Setting $k := \lceil \log_2 C^D(M_f) \rceil$, we obtain $k(k+1) \ge n - 1 - \log_2 \log_2(16n)$, whence $k \ge \sqrt{n} - O(1)$ and $C^D(M_f) > 2^{k-1} \ge 2^{\sqrt{n} - O(1)}$ (in particular $2^{\sqrt{n} - O(\log n)}$). $\square$

---

## 5. Sharpness of Tree Coherence and Exact Boundary with Ueno's Extensions

To show that Lemma 3 is genuinely sharp — and to clarify the exact boundary with the **orthonormal constraints** (`GLS88`) and **rank constraints** (`BRecMAJ.tex`) noted by Ueno in `Intro.tex`, lines 32–34 — we establish three complementary results.

### 5.1. Necessity of Tree Coherence (Explicit $n = 4$ Counterexample)

Suppose that instead of inducing all parity partitions $\mathcal{P}_I$ from a single global binary tree $T$, we choose a fixed binary split tree $T_I$ separately for each nonempty subset $I \subseteq [4]$ (using the *same* split tree $T_I$ for both $\epsilon = 0$ and $\epsilon = 1$, so Lemma 2(1) and exact cell cover $\sum_{R \ni c} x_R = 1$ with $x_R = \frac{1}{8}$ still hold identically). Define the $5$ split trees on subsets of size $|I| \ge 3$ by:
- $I = \{0, 1, 2\}$: $\{0\} \sqcup \{1, 2\}$;
- $I = \{0, 1, 3\}$: $\{0, 1\} \sqcup \{3\}$;
- $I = \{0, 2, 3\}$: $\{2\} \sqcup \{0, 3\}$;
- $I = \{1, 2, 3\}$: $\{3\} \sqcup \{1, 2\}$;
- $I = \{0, 1, 2, 3\}$: $\{1\} \sqcup \{0, 2, 3\}$, then $\{0\} \sqcup \{2, 3\}$
(all subsets of size $2$ have a unique split). Then the resulting exact fractional cover of $\mathrm{NEQ}_4$ (each rectangle at weight $\frac{1}{8}$) **violates a clique constraint**: as verified directly in `verify.py` (Suite 4), its intersection graph contains a $9$-rectangle clique $Q_9$ of total weight $\frac{9}{8} > 1$. Thus **global tree coherence is essential** for Lemma 3.

### 5.2. Orthonormal Constraints (Lovász Theta Body $\mathrm{TH}(G)$) at $n = 3$

Recall from Grötschel–Lovász–Schrijver (`GLS88`, §9.3) that an *orthonormal representation* of a graph $G = (V, E)$ is a collection of unit vectors $\{u_v\}_{v \in V}$ in a real Euclidean space such that $\langle u_v, u_w \rangle = 0$ for all non-adjacent distinct pairs $vw \notin E$. For any unit vector $c$ and any independent set $I$ of $G$, Bessel's inequality gives $\sum_{v \in I} \langle c, u_v \rangle^2 \le \|c\|^2 = 1$, so the *orthonormal constraint* $\sum_{v \in V} \langle c, u_v \rangle^2 x_v \le 1$ is valid for $\mathrm{STAB}(G)$ (and subsumes all clique constraints by setting $u_v = c$ on a clique $q$ and pairwise orthogonal unit vectors perpendicular to $c$ outside $q$). The *Lovász theta body* $\mathrm{TH}(G) \subseteq \mathbb{R}_{\ge 0}^V$ is the set of all nonnegative vectors satisfying all orthonormal constraints. Denote by $\mathrm{LP}_{\mathrm{TH}}(M)$ the SDP obtained from $\mathrm{LP}_{\mathrm{KKN}}(M)$ by adding $x \in \mathrm{TH}(G(M))$.

**Lemma 5 (Self-Contained Gram Sufficiency and Monotonicity for $\mathrm{TH}$).**
1. *If there exist vectors $v_0$ and $\{v_r\}_{r \in \mathcal{R}(M)}$ in a real inner-product space such that $\|v_0\|^2 = 1$, $\langle v_0, v_r \rangle = \|v_r\|^2 = x_r$ for all $r$, and $\langle v_r, v_{r'} \rangle = 0$ whenever $r \neq r'$ and $r \cap r' \neq \emptyset$, then $x \in \mathrm{TH}(G(M))$.*
2. *For every $f : \{0,1\}^n \to \{0,1\}$, $\mathrm{LP}_{\mathrm{TH}}(M_f) \le \mathrm{LP}_{\mathrm{TH}}(\mathrm{NEQ}_n)$.*

*Proof.*
1. Let $c$ be any unit vector and $\{u_r\}$ any orthonormal representation of $G(M)$ ($\|u_r\| = 1$, $\langle u_r, u_{r'} \rangle = 0$ whenever $r \neq r'$ and $r \cap r' = \emptyset$). Form the tensor-product vectors $w_0 := c \otimes v_0$ and $w_r := u_r \otimes v_r$. For every $r \neq r'$, either $r \cap r' \neq \emptyset$ (so $\langle v_r, v_{r'} \rangle = 0$) or $r \cap r' = \emptyset$ (so $\langle u_r, u_{r'} \rangle = 0$); in either case $\langle w_r, w_{r'} \rangle = \langle u_r, u_{r'} \rangle \langle v_r, v_{r'} \rangle = 0$. Moreover, for each $r$ with $x_r > 0$, $\|w_r\|^2 = \|u_r\|^2 \|v_r\|^2 = x_r > 0$ and $\langle w_0, w_r \rangle = \langle c, u_r \rangle \langle v_0, v_r \rangle = \langle c, u_r \rangle x_r$. By Bessel's inequality applied to $w_0$ and the pairwise orthogonal nonzero vectors $\{w_r : x_r > 0\}$,
   $$\sum_{r :\, x_r > 0} \langle c, u_r \rangle^2 x_r = \sum_{r :\, x_r > 0} \frac{\langle w_0, w_r \rangle^2}{\|w_r\|^2} \le \|w_0\|^2 = \|c\|^2 \|v_0\|^2 = 1.$$
2. If $f$ is constant, $\mathrm{LP}_{\mathrm{TH}}(M_f) = 0 \le \mathrm{LP}_{\mathrm{TH}}(\mathrm{NEQ}_n)$. Otherwise let $X = f^{-1}(1) \neq \emptyset$, $Y = f^{-1}(0) \neq \emptyset$, and let $x \in \mathrm{TH}(G(\mathrm{NEQ}_n))$ be any feasible solution to $\mathrm{LP}_{\mathrm{TH}}(\mathrm{NEQ}_n)$. Define $x^{(f)}_r := \sum_{R \cap (X \times Y) = r} x_R$ for $r \in \mathcal{R}(M_f)$ as in Lemma 1 (which already verifies nonnegativity, exact cell cover, and $\sum_r x^{(f)}_r \le \sum_R x_R$). To verify $x^{(f)} \in \mathrm{TH}(G(M_f))$, let $c$ be any unit vector and $\{u_r\}_{r \in \mathcal{R}(M_f)}$ any orthonormal representation of $G(M_f)$ in a Euclidean space $E$. Extend $E$ orthogonally by fresh mutually orthogonal unit vectors $\{e_R\}$ (also orthogonal to $E$) for all $R \in \mathcal{R}(\mathrm{NEQ}_n)$ with $R \cap (X \times Y) = \emptyset$, and define
   $$\widetilde{u}_R := \begin{cases} u_{R \cap (X \times Y)} & \text{if } R \cap (X \times Y) \neq \emptyset, \\ e_R & \text{if } R \cap (X \times Y) = \emptyset. \end{cases}$$
   For any distinct $R_1, R_2 \in \mathcal{R}(\mathrm{NEQ}_n)$ with $R_1 \cap R_2 = \emptyset$: if either misses $X \times Y$, then $\langle \widetilde{u}_{R_1}, \widetilde{u}_{R_2} \rangle = 0$ by construction; otherwise $r_1 := R_1 \cap (X \times Y)$ and $r_2 := R_2 \cap (X \times Y)$ are nonempty and disjoint (since $r_1 \cap r_2 \subseteq R_1 \cap R_2 = \emptyset$), hence distinct and non-adjacent in $G(M_f)$, so $\langle \widetilde{u}_{R_1}, \widetilde{u}_{R_2} \rangle = \langle u_{r_1}, u_{r_2} \rangle = 0$. Thus $\{\widetilde{u}_R\}$ is an orthonormal representation of $G(\mathrm{NEQ}_n)$, and since $\langle c, e_R \rangle = 0$,
   $$\sum_{r \in \mathcal{R}(M_f)} \langle c, u_r \rangle^2 x^{(f)}_r = \sum_{\substack{R \in \mathcal{R}(\mathrm{NEQ}_n) \\ R \cap (X \times Y) \neq \emptyset}} \langle c, \widetilde{u}_R \rangle^2 x_R = \sum_{R \in \mathcal{R}(\mathrm{NEQ}_n)} \langle c, \widetilde{u}_R \rangle^2 x_R \le 1. \qquad \square$$

---

**Theorem 2 (Exact Boundary with Orthonormal and Rank Constraints at $n = 3$).**
1. *(Rank-$3$ violation of $\mathcal{F}(T_3)$)* *Although $\mathcal{F}(T_3)$ satisfies all clique constraints on $\mathrm{NEQ}_3$ with total weight $\frac{25}{2}$, the $13$-rectangle induced subgraph $g_{13} \subset \mathcal{F}(T_3)$ consisting of all six $4 \times 4$ rectangles together with the seven $2 \times 2$ rectangles in $\mathcal{F}(T_3)$ whose row-set contains $000$ satisfies $\alpha(g_{13}) = 3$, whereas $\sum_{R \in g_{13}} x_R = \frac{13}{4} > 3$.*
2. *(Exact $\mathrm{TH}$ feasibility of symmetrized $T_3$ and strict separation from Rank-LP)* *Let $x^{\mathrm{sym}}$ be the average of the three uniform tree-coherent covers corresponding to the three rooted binary trees on $\{0, 1, 2\}$ (isolating leaf $0$, $1$, or $2$ at the root). Then $x^{\mathrm{sym}}$ is supported on $66$ monochromatic rectangles of $\mathrm{NEQ}_3$ (partitioned into $15$ disjoint-rectangle pattern classes $P_0, \dots, P_{14}$), achieves exact cell cover $\sum_{R \ni c} x^{\mathrm{sym}}_R = 1$ on all $56$ cells of $\mathrm{NEQ}_3$ with total weight $\frac{25}{2}$, and lies in the Lovász theta body $\mathrm{TH}(G(\mathrm{NEQ}_3))$. Consequently,*
   $$\mathrm{LP}_{\mathrm{TH}}(M_f) \le \mathrm{LP}_{\mathrm{TH}}(\mathrm{NEQ}_3) \le \frac{25}{2} \qquad \forall f : \{0,1\}^3 \to \{0,1\}$$
   *(note that this lies strictly below the integer Rectangle Bound $C^D(\mathrm{NEQ}_3) = 14$ computed independently via HiGHS MILP in `notes/scout-1-probe.md`). Nevertheless, $x^{\mathrm{sym}}$ violates the $15$-rectangle rank-$3$ constraint $g_{15}$ (all six $4 \times 4$ rectangles plus the nine $2 \times 2$ rectangles in $\mathrm{supp}(x^{\mathrm{sym}})$ with $000 \in X$), which satisfies $\alpha(g_{15}) = 3$ while $\sum_{R \in g_{15}} x^{\mathrm{sym}}_R = 6 \cdot \frac{1}{4} + 6 \cdot \frac{1}{4} + 3 \cdot \frac{1}{12} = \frac{13}{4} > 3$.*

*Proof.*
Every rectangle $R$ generated by any rooted tree on $\{0, 1, 2\}$ is uniquely determined by its *pattern* $P = (i, \mathcal{B})$ (monochromatic leaf coordinate $i \in \{0, 1, 2\}$ and set $\mathcal{B}$ of pairwise disjoint sibling subsets of $\{0, 1, 2\} \setminus \{i\}$) together with a bit assignment $(b_0, (a_B)_{B \in \mathcal{B}}) \in \{0, 1\}^{1 + |\mathcal{B}|}$ specifying $x_i = b_0, y_i = 1 - b_0$ and $\langle B, x \rangle = \langle B, y \rangle = a_B$ for each $B \in \mathcal{B}$. Notice that any two distinct rectangles sharing the same pattern $P$ differ in at least one bit assignment and are therefore **disjoint**. Two distinct patterns $P_a = (i_a, \mathcal{B}_a)$ and $P_b = (i_b, \mathcal{B}_b)$ have some intersecting pair of rectangles if and only if the affine subspaces $D(P_a) := \{d \in \mathbb{F}_2^3 : d_{i_a} = 1,\, \langle B, d \rangle = 0\;\forall B \in \mathcal{B}_a\}$ and $D(P_b)$ intersect.

Listing the $15$ patterns of $x^{\mathrm{sym}}$ in the order (encoding subsets $B \subseteq \{0, 1, 2\}$ as bitmasks $\sum_{j \in B} 2^j$):
$$\begin{aligned}
&P_0=(0,\emptyset),\; P_1=(0,\{2\}),\; P_2=(0,\{2,4\}),\; P_3=(0,\{4\}),\; P_4=(0,\{6\}),\\
&P_5=(1,\emptyset),\; P_6=(1,\{1\}),\; P_7=(1,\{1,4\}),\; P_8=(1,\{4\}),\; P_9=(1,\{5\}),\\
&P_{10}=(2,\emptyset),\; P_{11}=(2,\{1\}),\; P_{12}=(2,\{1,2\}),\; P_{13}=(2,\{2\}),\; P_{14}=(2,\{3\}),
\end{aligned}$$
their respective per-rectangle weights $w_a$ are
$$24 w = (6, 6, 4, 6, 2,\; 6, 6, 4, 6, 2,\; 6, 6, 4, 6, 2)$$
(i.e. $\frac{1}{4}$ for $|\mathcal{B}| \le 1$ with single-bit $B$, $\frac{1}{6}$ for $|\mathcal{B}| = 2$, and $\frac{1}{12}$ for $B$ of size $2$; the total weight across all $66$ rectangles is $3 \cdot 2 \cdot \frac{1}{4} + 6 \cdot 4 \cdot \frac{1}{4} + 3 \cdot 8 \cdot \frac{1}{6} + 3 \cdot 4 \cdot \frac{1}{12} = \frac{3}{2} + 6 + 4 + 1 = \frac{25}{2}$).

Consider the explicit symmetric rational $16 \times 16$ matrix $Y = \frac{1}{24} M$ indexed by $\{0\} \cup \{P_0, \dots, P_{14}\}$, where $M \in \mathbb{Z}^{16 \times 16}$ is:
$$M = \begin{pmatrix}
24 & 6 & 6 & 4 & 6 & 2 & 6 & 6 & 4 & 6 & 2 & 6 & 6 & 4 & 6 & 2 \\
6 & 6 & 0 & 0 & 0 & 0 & 0 & 3 & 3 & 0 & 0 & 0 & 3 & 3 & 0 & 0 \\
6 & 0 & 6 & 0 & 0 & 0 & 3 & 0 & -1 & 3 & 1 & 0 & 3 & 1 & 0 & 2 \\
4 & 0 & 0 & 4 & 0 & 0 & 3 & -1 & 2 & 1 & -1 & 3 & -1 & 2 & 1 & -1 \\
6 & 0 & 0 & 0 & 6 & 0 & 0 & 3 & 1 & 0 & 2 & 3 & 0 & -1 & 3 & 1 \\
2 & 0 & 0 & 0 & 0 & 2 & 0 & 1 & -1 & 2 & 0 & 0 & 1 & -1 & 2 & 0 \\
6 & 0 & 3 & 3 & 0 & 0 & 6 & 0 & 0 & 0 & 0 & 0 & 0 & 3 & 3 & 0 \\
6 & 3 & 0 & -1 & 3 & 1 & 0 & 6 & 0 & 0 & 0 & 0 & 0 & 1 & 3 & 2 \\
4 & 3 & -1 & 2 & 1 & -1 & 0 & 0 & 4 & 0 & 0 & 3 & 1 & 2 & -1 & -1 \\
6 & 0 & 3 & 1 & 0 & 2 & 0 & 0 & 0 & 6 & 0 & 3 & 3 & -1 & 0 & 1 \\
2 & 0 & 1 & -1 & 2 & 0 & 0 & 0 & 0 & 0 & 2 & 0 & 2 & -1 & 1 & 0 \\
6 & 0 & 0 & 3 & 3 & 0 & 0 & 0 & 3 & 3 & 0 & 6 & 0 & 0 & 0 & 0 \\
6 & 3 & 3 & -1 & 0 & 1 & 0 & 0 & 1 & 3 & 2 & 0 & 6 & 0 & 0 & 0 \\
4 & 3 & 1 & 2 & -1 & -1 & 3 & 1 & 2 & -1 & -1 & 0 & 0 & 4 & 0 & 0 \\
6 & 0 & 0 & 1 & 3 & 2 & 3 & 3 & -1 & 0 & 1 & 0 & 0 & 0 & 6 & 0 \\
2 & 0 & 2 & -1 & 1 & 0 & 0 & 2 & -1 & 1 & 0 & 0 & 0 & 0 & 0 & 2
\end{pmatrix}.$$
As verified in pure exact rational arithmetic (`verify.py`, Suite 5):
1. $Y_{0,0} = 1$, and $Y_{0, a+1} = Y_{a+1, 0} = Y_{a+1, a+1} = w_a$ for all $0 \le a \le 14$.
2. $Y_{a+1, b+1} = 0$ for every pair $(a, b)$ such that $D(P_a) \cap D(P_b) \neq \emptyset$ (i.e. whenever some rectangle of pattern $P_a$ intersects some rectangle of pattern $P_b$).
3. Exact complete-pivoting rational $LDL^T$ elimination proves $Y \succeq 0$ with exact rank $7$ and strictly positive rational pivots
   $$\left(1,\; \frac{3}{16},\; \frac{1}{6},\; \frac{5}{32},\; \frac{3}{20},\; \frac{1}{12},\; \frac{1}{16}\right)$$
   and identically zero remaining $9 \times 9$ Schur complement.

Hence $Y$ is the Gram matrix of vectors $v_0, v_{P_0}, \dots, v_{P_{14}} \in \mathbb{R}^7$. Assigning $v_R := v_{P(R)}$ to each of the $66$ rectangles $R \in \mathrm{supp}(x^{\mathrm{sym}})$ (and $0$ outside $\mathrm{supp}(x^{\mathrm{sym}})$) satisfies all hypotheses of Lemma 5(1): distinct rectangles with the same pattern are disjoint, while intersecting rectangles $R_1 \cap R_2 \neq \emptyset$ have distinct patterns with $D(P(R_1)) \cap D(P(R_2)) \neq \emptyset$ and hence $\langle v_{R_1}, v_{R_2} \rangle = 0$. Therefore $x^{\mathrm{sym}} \in \mathrm{TH}(G(\mathrm{NEQ}_3))$, and Lemma 5(2) gives $\mathrm{LP}_{\mathrm{TH}}(M_f) \le \mathrm{LP}_{\mathrm{TH}}(\mathrm{NEQ}_3) \le \frac{25}{2}$ for every $f : \{0,1\}^3 \to \{0,1\}$.

Finally, exhaustive enumeration in `verify.py` (Suite 5) checks all $\binom{13}{4} = 715$ four-element subsets of $g_{13}$ and all $\binom{15}{4} = 1365$ four-element subsets of $g_{15}$, verifying that neither subgraph contains an independent set of size $4$, while both admit an independent set of size $3$, establishing $\alpha(g_{13}) = \alpha(g_{15}) = 3 < \frac{13}{4}$. $\square$

---

## 6. Independent Computational Verification

The standalone pure-stdlib, zero-float, AST self-audited verification script [`verify.py`](verify.py) (run via `.venv/bin/python -W error -u targets/ueno-0902.2146-clique-lp-formula/verify.py`) independently verifies every finite construction, recurrence, counterexample, and exact rational certificate in this proof:
- **Suite 0 (AST Self-Audit):** Confirms zero `float` literals/calls, zero `/` (`ast.Div`) operators, and zero non-stdlib imports.
- **Suite 1 (Tree-Coherent Family $\mathcal{F}(T)$):** Exhaustively builds $\mathcal{F}(T_n)$ on $\mathrm{NEQ}_n$ for $n = 1, 2, 3, 4, 5$ (and an unbalanced caterpillar tree at $n = 4$), verifying monotonicity, global distinctness, exact cell cover $= 1$ on every cell of $\mathrm{NEQ}_n$, and exact maximum clique weight $= 1$ via exact branch-and-bound on the full rectangle intersection graph for $n = 1, 2, 3, 4$ (and on the collapsed pattern intersection graph for $n = 5$).
- **Suite 2 (Universal Restriction Lemma 1):** Exhaustively checks ALL $14$ non-constant Boolean functions on $n = 2$ and ALL $254$ non-constant Boolean functions on $n = 3$ (plus explicit $n = 4$ benchmarks $\mathrm{PARITY}_4, \mathrm{MAJ}_3, \mathrm{AND}_4, \mathrm{TH}_2^4$ and pseudorandom $n = 4$ functions), verifying exact cell cover $= 1$, exact maximum clique weight $\le 1$, and total weight $\le W(T_n) \le \frac{3}{2} n^2$.
- **Suite 3 (Exact Recurrence & Closed-Form Bound):** Verifies Lemma 4's exact rational values for $n = 1..7$, verifies $W(T_n) \le \frac{3}{2} n^2 - \frac{1}{2}$ for all $n = 4..200$, and verifies the exact power-of-two product formula for $k = 0..8$.
- **Suite 4 (Necessity of Tree Coherence):** Verifies the explicit non-coherent $n = 4$ parity partition cover (exact cell cover $= 1$ on all $240$ cells) and checks pairwise intersection of the explicit $9$-rectangle clique of weight $\frac{9}{8} > 1$.
- **Suite 5 (Exact Rational $\mathrm{TH}(G(\mathrm{NEQ}_3))$ Gram Certificate & Rank-$3$ Separations):** Verifies exact cell cover and total weight $\frac{25}{2}$ of $x^{\mathrm{sym}}$, checks all orthogonality conditions of $Y = \frac{1}{24} M$ against all $66 \times 66$ rectangle pairs, executes exact rational complete-pivoting $LDL^T$ proving $Y \succeq 0$ of exact rank $7$, and exhaustively proves $\alpha(g_{13}) = \alpha(g_{15}) = 3 < \frac{13}{4}$.
- **Suite 6 (Exponential Integrality Gap Checks):** Verifies exact invertibility $(J_{2^n} - I_{2^n})^{-1} = \frac{1}{2^n - 1} J_{2^n} - I_{2^n}$ for $n = 1..5$, verifies the explicit KKN95 dual of value $n^2$ for $\mathrm{PARITY}_n$ ($n = 2..5$), and verifies the Aho–Ullman–Yannakakis halving bound for all $m = 1..1000$.
