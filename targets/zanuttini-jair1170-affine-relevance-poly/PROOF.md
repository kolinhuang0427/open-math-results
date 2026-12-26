# Proof: Polynomial-Time Relevance of Abducibles for Affine Propositional Abduction

**Target:** Bruno Zanuttini, *"New Polynomial Classes for Logic-Based Abduction"*, *Journal of Artificial Intelligence Research* **19** (2003), pp. 1–10 (`doi:10.1613/jair.1170`), Proposition 2 (p. 6) and Section 7 (p. 8).

## Main Theorem

**Theorem 1.** Let $\Pi = (\Sigma, \alpha, A)$ be an abduction problem in the affine class of Zanuttini (2003, Proposition 2):
- $V = \{x_1, \dots, x_n\}$ is a finite set of Boolean variables (identified with coordinates of $\mathbb{F}_2^n$),
- $\Sigma$ is a satisfiable conjunction of $k$ linear equations over $\mathbb{F}_2$ on $V$,
- $\alpha = \bigvee_{t=1}^{k'} \ell_t$ is a satisfiable disjunction of $k'$ linear equations over $\mathbb{F}_2$ on $V$ with $\mathit{Var}(\alpha) \subseteq V$,
- $A \subseteq V$ is the set of abducibles (so hypotheses are consistent conjunctions of signed literals over $A$, i.e., partial assignments $E = (S, v)$ with $S \subseteq A$ and $v : S \to \mathbb{F}_2$, fixing $x_j = v_j$ for each $j \in S$).

Then there is a deterministic polynomial-time algorithm running in $O((k + k') n \min(k + k', n) + n^3)$ bit operations that decides, for any given $x_0 \in A$, whether $x_0$ is **relevant** to $\Pi$ (i.e., whether there exists a subset-minimal explanation $E$ of $\Pi$ containing $x_0$ or $\neg x_0$).

Moreover, the set of all relevant abducibles is characterized exactly as follows. Let $U_A = \{x \in \mathbb{F}_2^A : \exists y \in \mathbb{F}_2^{V \setminus A},\, (x, y) \models \Sigma\}$ and $W_A = \{x \in \mathbb{F}_2^A : \exists y \in \mathbb{F}_2^{V \setminus A},\, (x, y) \models \Sigma \land \neg \alpha\}$.
1. If $W_A = \emptyset$ (equivalently, $\Sigma \models \alpha$), then $\emptyset$ is the unique best explanation and no abducible is relevant.
2. If $W_A = U_A$, then no explanation exists and no abducible is relevant.
3. Otherwise $\emptyset \subsetneq W_A \subsetneq U_A$. Write $U_A = \{x \in \mathbb{F}_2^A : R x = r\}$ with $R \in \mathbb{F}_2^{r_0 \times |A|}$ of full row rank $r_0$, and write $W_A = \{x \in \mathbb{F}_2^A : R x = r \land C x = d\}$ with $C \in \mathbb{F}_2^{m \times |A|}$ ($m \ge 1$) such that $\binom{R}{C} \in \mathbb{F}_2^{(r_0 + m) \times |A|}$ has full row rank $r_0 + m$. Define
   $$H = \begin{pmatrix} R & 0 \\ C & I_m \end{pmatrix} \in \mathbb{F}_2^{(r_0 + m) \times (|A| + m)},$$
   with columns indexed by $A \sqcup Z$, where $Z = \{z_1, \dots, z_m\}$ are fresh indices. Let $B$ be the reduced row echelon form (RREF) of $H$ over $\mathbb{F}_2$ (with respect to any ordering of the columns $A \sqcup Z$), and let $G_B$ be the bipartite graph between the rows of $B$ and the columns $A \sqcup Z$ in which row $\rho$ is adjacent to column $c$ iff $B_{\rho, c} = 1$. Then an abducible $x_0 \in A$ is relevant to $\Pi$ **if and only if** $x_0$ lies in the same connected component of $G_B$ as some $z_t \in Z$.

*(Remark: in matroid terms, the set of relevant abducibles is precisely $A \cap \bigcup_{z \in Z} K(z)$, where $K(z)$ is the connected component of $z$ in the binary matroid $\mathcal{M}(H)$ whose circuits are the inclusion-minimal nonempty supports of vectors in $\operatorname{rowspan}(H)$.)*

---

## Proof

All arithmetic below is over $\mathbb{F}_2$ (so addition and subtraction coincide, denoted $+$ or $\oplus$). For a vector $u \in \mathbb{F}_2^I$, write $\operatorname{supp}(u) = \{i \in I : u_i = 1\}$, and for $S \subseteq I$ and $v \in \mathbb{F}_2^S$, write $\langle u, v \rangle = \sum_{j \in S} u_j v_j \in \mathbb{F}_2$ when $\operatorname{supp}(u) \subseteq S$.

### Step 1: Projection onto $A$ and Reduction to $(R, r, C, d)$

Note that a hypothesis $E$ containing complementary literals $\{x_j, \neg x_j\}$ makes $\Sigma \land E$ unsatisfiable, so every explanation is a consistent set of literals over $A$, which we identify with a pair $(S, v)$ where $S \subseteq A$ and $v \in \mathbb{F}_2^S$ (setting $x_j = 1$ for $x_j \in E$ and $x_j = 0$ for $\neg x_j \in E$). Note also that if $A = \emptyset$, there is no $x_0 \in A$ to test and $W_A \in \{\emptyset, U_A\}$ holds automatically.

Since $\alpha = \bigvee_{t=1}^{k'} \ell_t$ is a disjunction of linear equations over $\mathbb{F}_2$, its negation $\neg \alpha = \bigwedge_{t=1}^{k'} \neg \ell_t$ is a conjunction of $k'$ linear equations over $\mathbb{F}_2$ (flipping the right-hand side of each $\ell_t$; if some $\ell_t$ is $0 = 1$, then $\neg \ell_t$ is $0 = 0$, which is dropped; if some $\ell_t$ is $0 = 0$, then $\neg \ell_t$ is $0 = 1$, making $\Sigma \land \neg \alpha$ unsatisfiable). Thus both $\Sigma$ and $\Sigma \land \neg \alpha$ are affine formulas over $V$, with $k$ and $k + k'$ equations respectively.

Using Gaussian elimination (Zanuttini 2003, Lemma 1) with variables of $V \setminus A$ placed before variables of $A$:
- Putting the augmented matrix of $\Sigma$ into RREF yields a consistent system (since $\Sigma$ is satisfiable). Keeping exactly the nonzero rows whose entries on $V \setminus A$ are all zero yields a full-row-rank system $R x = r$ on $\mathbb{F}_2^A$ defining $U_A$. (Indeed, for any $x \in \mathbb{F}_2^A$, the substitution of $x$ into the remaining pivot equations on $V \setminus A$ always has a unique solution for the pivot variables in $V \setminus A$ once the free variables in $V \setminus A$ are set arbitrarily.)
- Putting the augmented matrix of $\Sigma \land \neg \alpha$ into RREF detects whether $W_A = \emptyset$ (a row $(0, \dots, 0 \mid 1)$ occurs). If $W_A = \emptyset$, then $\Sigma \models \alpha$, so the empty hypothesis $\emptyset$ is an explanation and hence the unique subset-minimal explanation; thus no $x_0 \in A$ is relevant.
- Otherwise $W_A \ne \emptyset$. Keeping the nonzero rows supported entirely on $A$ yields an affine system $R' x = r'$ defining $W_A$. Since $W_A \subseteq U_A$ and $W_A \ne \emptyset$, every equation of $R x = r$ holds on all of $W_A$ and is therefore a linear combination of the equations of $R' x = r'$ (in particular, $\operatorname{rowspan}(R) \subseteq \operatorname{rowspan}(R')$). Starting from the $r_0$ linearly independent rows of $(R \mid r)$, append each row $(w \mid \gamma)$ of $(R' \mid r')$ whose linear part $w$ is not in the span of the previously selected linear parts; let $(C \mid d)$ be the $m$ appended rows. For every discarded row $(w \mid \gamma)$ of $(R' \mid r')$, $w$ is a linear combination of the rows of $\binom{R}{C}$, and since $W_A \ne \emptyset$ the right-hand side $\gamma$ must equal the same linear combination of $\binom{r}{d}$. Hence
  $$W_A = \{x \in \mathbb{F}_2^A : R x = r \land C x = d\},$$
  and $\binom{R}{C}$ has full row rank $r_0 + m \le |A|$.
- If $m = 0$, then $W_A = U_A$. For every hypothesis $E = (S, v)$ such that $\Sigma \land E$ is satisfiable, there exists $x \in U_A = W_A$ extending $E$, so there exists $y \in \mathbb{F}_2^{V \setminus A}$ with $(x, y) \models \Sigma \land E \land \neg \alpha$, hence $\Sigma \land E \not\models \alpha$. Thus no explanation exists and no $x_0 \in A$ is relevant.

Assume henceforth that $m \ge 1$ (so $\emptyset \subsetneq W_A \subsetneq U_A$ and $|A| \ge 1$). Note that if $E = (S, v)$ is a hypothesis on $A$:
- $\Sigma \land E$ is satisfiable iff $E$ extends to some $x \in U_A$ (iff $R x = r \land x|_S = v$ is consistent),
- $\Sigma \land E \models \alpha$ iff $E$ extends to no $x \in W_A$ (iff $R x = r \land C x = d \land x|_S = v$ is inconsistent).

---

### Step 2: Algebraic Characterization of Explanations

Define the augmented matrix of $H$:
$$H_{\mathrm{aug}} = \begin{pmatrix} R & 0 & r \\ C & I_m & d \end{pmatrix} \in \mathbb{F}_2^{(r_0 + m) \times (|A| + m + 1)}.$$
Every element $(a, q, \beta) \in \operatorname{rowspan}(H_{\mathrm{aug}})$ satisfies $a = p^T R + q^T C$ and $\beta = p^T r + q^T d$ for a unique pair $(p, q) \in \mathbb{F}_2^{r_0} \times \mathbb{F}_2^m$ (uniqueness follows from full row rank of $\binom{R}{C}$). In particular:
1. If $(a, q) = (0, 0)$, then $\beta = 0$.
2. If $a = 0$, then $p^T R + q^T C = 0$, which forces $p = 0$ and $q = 0$ (again by full row rank of $\binom{R}{C}$). Hence **no nonzero vector of the form $(0, q)$ lies in $\operatorname{rowspan}(H)$**.
3. For every $x \in W_A$ and every $(a, q, \beta) \in \operatorname{rowspan}(H_{\mathrm{aug}})$, we have $\langle a, x \rangle = p^T (Rx) + q^T (Cx) = p^T r + q^T d = \beta$.
4. For every $x \in U_A$ and every $(a, 0, \beta) \in \operatorname{rowspan}(H_{\mathrm{aug}})$, we have $q = 0$ so $a = p^T R$, $\beta = p^T r$, and $\langle a, x \rangle = p^T (Rx) = \beta$.

**Lemma 1.** Let $E = (S, v)$ be a hypothesis on $A$ such that $\Sigma \land E$ is satisfiable (i.e., $E$ extends to $U_A$). Then $E$ is an explanation for $\Pi$ if and only if there exists $(a, q, \beta) \in \operatorname{rowspan}(H_{\mathrm{aug}})$ such that $q \ne 0$, $\operatorname{supp}(a) \subseteq S$, and $\langle a, v \rangle = \beta \oplus 1$.

*Proof.* ($\Leftarrow$): If such $(a, q, \beta)$ exists, then by (3) every $x \in W_A$ satisfies $\langle a, x|_S \rangle = \beta \ne \beta \oplus 1 = \langle a, v \rangle$, so no $x \in W_A$ extends $E$; thus $\Sigma \land E \models \alpha$.

($\Rightarrow$): If $E$ is an explanation, then the linear system $(R x = r \land C x = d \land x|_S = v)$ over $\mathbb{F}_2^A$ is inconsistent. By the standard linear-algebraic criterion over $\mathbb{F}_2$ (Gaussian elimination produces a row $(0 \mid 1)$), there exist $p \in \mathbb{F}_2^{r_0}$, $q \in \mathbb{F}_2^m$, and $\lambda \in \mathbb{F}_2^A$ with $\operatorname{supp}(\lambda) \subseteq S$ such that
$$p^T R + q^T C + \lambda = 0 \qquad \text{and} \qquad p^T r + q^T d + \langle \lambda, v \rangle = 1.$$
Setting $a = \lambda = p^T R + q^T C$ and $\beta = p^T r + q^T d$, we have $(a, q, \beta) \in \operatorname{rowspan}(H_{\mathrm{aug}})$, $\operatorname{supp}(a) \subseteq S$, and $\langle a, v \rangle = \beta \oplus 1$. We must have $q \ne 0$: otherwise $a = p^T R$ and $\beta = p^T r$, so any $x \in U_A$ extending $E$ would satisfy $\beta = \langle a, x \rangle = \langle a, v \rangle = \beta \oplus 1$, a contradiction. $\square$

---

### Step 3: Connected Components of $G_B$ and Circuits of $\mathcal{M}(H)$

Call a subset $K \subseteq A \sqcup Z$ a **circuit** of $\operatorname{rowspan}(H)$ if $K$ is an inclusion-minimal nonempty element of $\{\operatorname{supp}(w) : w \in \operatorname{rowspan}(H)\}$.

**Lemma 2.** Every nonzero vector $w \in \operatorname{rowspan}(H)$ is supported on a disjoint union of circuits; in particular, for every $e \in \operatorname{supp}(w)$, there exists a circuit $K \subseteq \operatorname{supp}(w)$ with $e \in K$.

*Proof.* By strong induction on $|\operatorname{supp}(w)|$. If $\operatorname{supp}(w)$ is already a circuit, we are done. Otherwise there exists a nonzero $u \in \operatorname{rowspan}(H)$ with $\operatorname{supp}(u) \subsetneq \operatorname{supp}(w)$. Over $\mathbb{F}_2$, $\operatorname{supp}(w + u) = \operatorname{supp}(w) \setminus \operatorname{supp}(u)$, so $\operatorname{supp}(w) = \operatorname{supp}(u) \sqcup \operatorname{supp}(w + u)$, with both $u$ and $w + u$ nonzero elements of $\operatorname{rowspan}(H)$ of strictly smaller support. Applying the induction hypothesis to $u$ and $w + u$ partitions $\operatorname{supp}(w)$ into disjoint circuits. $\square$

**Lemma 3.** Let $B$ be the RREF of $H$ over $\mathbb{F}_2$ (under any column ordering of $A \sqcup Z$), and let $G_B$ be the bipartite row–column incidence graph of $B$. For any $x_0 \in A$ and $z_t \in Z$, the vertices $x_0$ and $z_t$ lie in the same connected component of $G_B$ if and only if there exists a circuit $K$ of $\operatorname{rowspan}(H)$ containing both $x_0$ and $z_t$.

*Proof.* ($\Leftarrow$): Partition $A \sqcup Z$ into the column sets $P_1, \dots, P_s$ of the connected components of $G_B$. Each row of $B$ is supported inside a single $P_\ell$, so every $w \in \operatorname{rowspan}(H)$ (being a sum of rows of $B$) splits uniquely as $w = \sum_{\ell=1}^s w^{(\ell)}$ where each $w^{(\ell)} \in \operatorname{rowspan}(H)$ is supported on $P_\ell$. If a circuit $K = \operatorname{supp}(w)$ met two distinct $P_\ell$'s, some nonzero $w^{(\ell)}$ would satisfy $\emptyset \ne \operatorname{supp}(w^{(\ell)}) \subsetneq K$, contradicting minimality. Hence every circuit lies inside a single $P_\ell$.

($\Rightarrow$): Because $B$ is in RREF, each nonzero row $\rho$ of $B$ has a unique pivot column $p_\rho$ that occurs in no other row of $B$. Thus $C_\rho = \operatorname{supp}(\rho)$ is a circuit: if $u = \sum_{\sigma} \alpha_\sigma \sigma \in \operatorname{rowspan}(H)$ is nonzero and satisfies $\operatorname{supp}(u) \subseteq C_\rho$, then for every row $\sigma \ne \rho$ we have $p_\sigma \notin C_\rho$ and hence $\alpha_\sigma = u_{p_\sigma} = 0$, leaving $u = \rho$ and $\operatorname{supp}(u) = C_\rho$.

Since $x_0$ and $z_t$ lie in the same connected component of $G_B$, any path in $G_B$ from $x_0$ to $z_t$ yields a sequence of columns $x_0 = u_0, u_1, \dots, u_d = z_t$ ($d \ge 1$, as $x_0 \in A$ and $z_t \in Z$ are distinct) such that each consecutive pair $\{u_i, u_{i+1}\}$ lies in a common row $\rho_i$ of $B$, hence in the common circuit $C_{\rho_i}$.

We prove by induction on $d$ that there exists a circuit containing $\{u_0, u_d\}$. For $d = 1$, $C_{\rho_0}$ works. For $d \ge 2$, the induction hypothesis gives a circuit containing $\{u_0, u_{d-1}\}$, and $C_{\rho_{d-1}}$ contains $\{u_{d-1}, u_d\}$. Thus the family of pairs of circuits $(K_1, K_2)$ with $u_0 \in K_1$, $u_d \in K_2$, and $K_1 \cap K_2 \ne \emptyset$ is nonempty. Choose such a pair $(K_1, K_2)$ minimizing $|K_1 \cup K_2|$. If $u_d \in K_1$ or $u_0 \in K_2$, we are done. Otherwise pick $y \in K_1 \cap K_2$ and let $w_1, w_2 \in \operatorname{rowspan}(H)$ have supports $K_1, K_2$. Over $\mathbb{F}_2$, the vector $w = w_1 + w_2 \in \operatorname{rowspan}(H)$ satisfies $w_{u_0} = 1$ (since $u_0 \in K_1 \setminus K_2$) and $w_y = 0$ (since $y \in K_1 \cap K_2$), so $u_0 \in \operatorname{supp}(w) \subseteq (K_1 \cup K_2) \setminus \{y\}$. By Lemma 2, there exists a circuit $K_3 \subseteq \operatorname{supp}(w)$ with $u_0 \in K_3$ (let $w_3 \in \operatorname{rowspan}(H)$ have support $K_3$). If $u_d \in K_3$, we are done. Otherwise $u_d \notin K_3$. First, $K_3$ cannot be contained in $K_1$ (since $y \in K_1 \setminus K_3$ and $K_1$ is a circuit), so there exists $y' \in K_3 \cap (K_2 \setminus K_1)$. Second, we claim $K_1 \setminus K_2 \not\subseteq K_3$: indeed, if $K_1 \setminus K_2 \subseteq K_3$, then since $u_0 \in K_1 \setminus K_2$ and $y \in K_1 \setminus K_3$ we have $K_3 \ne K_1$, so $w_1 + w_3 \in \operatorname{rowspan}(H)$ is nonzero, while every element of $K_1 \setminus K_2$ cancels in $K_1 \triangle K_3$, leaving
$$\emptyset \ne \operatorname{supp}(w_1 + w_3) = K_1 \triangle K_3 \subseteq (K_1 \cup K_3) \setminus (K_1 \setminus K_2) \subseteq K_2 \setminus \{u_d\} \subsetneq K_2$$
(using $K_3 \subseteq K_1 \cup K_2$ and $u_d \notin K_1 \cup K_3$), contradicting the circuit minimality of $K_2$. Hence there exists $x \in (K_1 \setminus K_2) \setminus K_3$. Then $(K_3, K_2)$ satisfies $u_0 \in K_3$, $u_d \in K_2$, $y' \in K_3 \cap K_2 \ne \emptyset$, and
$$K_3 \cup K_2 \subseteq (K_1 \cup K_2) \setminus \{x\} \subsetneq K_1 \cup K_2,$$
contradicting the minimality of $|K_1 \cup K_2|$. $\square$

---

### Step 4: Necessity ($\Rightarrow$): Every Relevant Abducible Connects to $Z$

Let $P_* \subseteq A \sqcup Z$ be the union of the column sets of all connected components of $G_B$ that intersect $Z$, and let $A_* = P_* \cap A$. Let $\bar{A} = A \setminus A_*$ be the remaining abducibles, lying in connected components disjoint from $Z$.

Because every row of $B$ is supported either wholly in $P_*$ or wholly in $\bar{A}$, the row space $\operatorname{rowspan}(H)$ decomposes as $\mathcal{V}_* \oplus \bar{\mathcal{V}}$, where $\mathcal{V}_* \subseteq \mathbb{F}_2^{A_* \sqcup Z}$ and $\bar{\mathcal{V}} \subseteq \mathbb{F}_2^{\bar{A}}$. Let us verify that $U_A$ and $W_A$ decouple across $A = A_* \sqcup \bar{A}$:

Take any $x = (x_*, \bar{x}) \in U_A$ (with $x_* \in \mathbb{F}_2^{A_*}$, $\bar{x} \in \mathbb{F}_2^{\bar{A}}$) and any $x' = (x'_*, \bar{x}') \in U_A$. We claim that $(x_*, \bar{x}') \in U_A$, AND that $(x_*, \bar{x}) \in W_A \iff (x_*, \bar{x}') \in W_A$!

*Proof of claim.*
1. To show $(x_*, \bar{x}') \in U_A$, we must verify $\langle a, (x_*, \bar{x}') \rangle = \beta$ for every $(a, 0, \beta) \in \operatorname{rowspan}(H_{\mathrm{aug}})$. Write $(a, 0) = w_* + \bar{w}$ with $w_* \in \mathcal{V}_*$ (supported on $A_* \sqcup Z$) and $\bar{w} \in \bar{\mathcal{V}}$ (supported on $\bar{A}$). Since $(a, 0)$ has zero entries on $Z$ and $\bar{w}$ has zero entries on $Z$, $w_*$ also has zero entries on $Z$. Thus both $w_* = (a_*, 0)$ and $\bar{w} = (\bar{a}, 0)$ belong to $\operatorname{rowspan}(H)$ with $q = 0$, so they correspond to $(a_*, 0, \beta_*), (\bar{a}, 0, \bar{\beta}) \in \operatorname{rowspan}(H_{\mathrm{aug}})$ summing to $(a, 0, \beta)$ (by Step 2(1), the RHS is uniquely determined and linear in $(a, q)$). Since $x, x' \in U_A$, Step 2(4) gives $\langle a_*, x_* \rangle = \beta_*$ and $\langle \bar{a}, \bar{x}' \rangle = \bar{\beta}$. Summing gives $\langle a, (x_*, \bar{x}') \rangle = \beta_* + \bar{\beta} = \beta$.
2. To show $(x_*, \bar{x}) \in W_A \implies (x_*, \bar{x}') \in W_A$ (the converse follows by symmetry), take any $(a, q, \beta) \in \operatorname{rowspan}(H_{\mathrm{aug}})$. Write $(a, q) = w_* + \bar{w}$ with $w_* = (a_*, q) \in \mathcal{V}_*$ and $\bar{w} = (\bar{a}, 0) \in \bar{\mathcal{V}}$. Again they lift uniquely to $(a_*, q, \beta_*), (\bar{a}, 0, \bar{\beta}) \in \operatorname{rowspan}(H_{\mathrm{aug}})$ with $\beta = \beta_* + \bar{\beta}$. Since $(x_*, \bar{x}) \in W_A$, Step 2(3) gives $\langle a_*, x_* \rangle + \langle \bar{a}, \bar{x} \rangle = \beta$. Since $x, x' \in U_A$ and $\bar{w} = (\bar{a}, 0)$ has $q = 0$, Step 2(4) gives $\langle \bar{a}, \bar{x} \rangle = \bar{\beta} = \langle \bar{a}, \bar{x}' \rangle$. Hence $\langle a, (x_*, \bar{x}') \rangle = \langle a_*, x_* \rangle + \langle \bar{a}, \bar{x}' \rangle = \langle a_*, x_* \rangle + \langle \bar{a}, \bar{x} \rangle = \beta$. Thus $(x_*, \bar{x}') \in W_A$. $\square$

*(Equivalently, $U_A = U_* \times \bar{U}$ and $W_A = W_* \times \bar{U}$ for affine subspaces $U_*, W_* \subseteq \mathbb{F}_2^{A_*}$ and $\bar{U} \subseteq \mathbb{F}_2^{\bar{A}}$.)*

Now suppose $E = (S, v)$ is any explanation of $\Pi$. Write $S = S_* \sqcup \bar{S}$ with $S_* = S \cap A_*$ and $\bar{S} = S \cap \bar{A}$, and let $E_* = (S_*, v|_{S_*})$.
- Since $\Sigma \land E$ is satisfiable, some $x = (x_*, \bar{x}) \in U_A$ extends $E$, hence also extends $E_*$; thus $\Sigma \land E_*$ is satisfiable.
- Suppose for contradiction that some $x' = (x'_*, \bar{x}') \in W_A$ extended $E_*$. Since $x = (x_*, \bar{x}) \in U_A$ and $x' \in W_A \subseteq U_A$, applying the claim to $(x', x)$ yields $(x'_*, \bar{x}) \in W_A$. Yet $(x'_*, \bar{x})$ matches $E_*$ on $S_*$ (since $x'$ does) and matches $v|_{\bar{S}}$ on $\bar{S}$ (since $x$ does), so $(x'_*, \bar{x}) \in W_A$ extends $E$, contradicting that $E$ is an explanation.

Therefore $E_*$ is already an explanation of $\Pi$. If $E$ is a **best** (subset-minimal) explanation, we must have $E = E_*$, i.e., $\bar{S} = \emptyset$ and $S \subseteq A_*$. Hence every relevant abducible lies in $A_*$. $\square$

---

### Step 5: Sufficiency ($\Leftarrow$): Every $x_0 \in A_*$ Is Relevant

Let $x_0 \in A_*$. By definition of $A_*$, $x_0$ lies in the same connected component of $G_B$ as some $z_t \in Z$. By Lemma 3, there exists a circuit $K$ of $\operatorname{rowspan}(H)$ containing both $x_0$ and $z_t$. Let $(a_K, q_K) \in \operatorname{rowspan}(H)$ be a vector with $\operatorname{supp}(a_K, q_K) = K$. Then:
1. $x_0 \in \operatorname{supp}(a_K)$,
2. $q_K \ne 0$ (since $(q_K)_t = 1$), and
3. no nonzero $(a', 0) \in \operatorname{rowspan}(H)$ satisfies $x_0 \in \operatorname{supp}(a') \subsetneq \operatorname{supp}(a_K)$ (for then $\emptyset \ne \operatorname{supp}(a', 0) \subsetneq K$, contradicting that $K$ is a circuit).

Let $\mathcal{S}$ be the set of all vectors $(a, q) \in \operatorname{rowspan}(H)$ satisfying conditions (1)–(3) (with $a_K$ replaced by $a$). Since $(a_K, q_K) \in \mathcal{S}$, the set $\mathcal{S}$ is nonempty. Choose $(a, q) \in \mathcal{S}$ minimizing $|S|$, where $S = \operatorname{supp}(a) \subseteq A$. Note $x_0 \in S$ and $q \ne 0$.

**Claim 1.** No nonzero vector $(a', 0) \in \operatorname{rowspan}(H)$ satisfies $\operatorname{supp}(a') \subsetneq S$.

*Proof.* Suppose for contradiction that $(a', 0) \in \operatorname{rowspan}(H)$ is nonzero with $\operatorname{supp}(a') \subsetneq S$. If $x_0 \in \operatorname{supp}(a')$, this contradicts condition (3) for $(a, q)$. Otherwise $x_0 \notin \operatorname{supp}(a')$. Over $\mathbb{F}_2$, the vector $(a + a', q) \in \operatorname{rowspan}(H)$ satisfies $\operatorname{supp}(a + a') = S \setminus \operatorname{supp}(a') \subsetneq S$ (since $\operatorname{supp}(a') \subseteq S$), still satisfies $x_0 \in \operatorname{supp}(a + a')$ and $q \ne 0$, and still satisfies (3) (since any proper subset of $S \setminus \operatorname{supp}(a')$ is a proper subset of $S$). Thus $(a + a', q) \in \mathcal{S}$ with $|\operatorname{supp}(a + a')| < |S|$, contradicting the minimality of $|S|$. $\square$

Define
$$\mathcal{L} = \{a' \in \mathbb{F}_2^S : \exists q' \in \mathbb{F}_2^m,\; (a', q') \in \operatorname{rowspan}(H) \text{ and } \operatorname{supp}(a') \subsetneq S\},$$
identifying vectors in $\mathbb{F}_2^A$ supported inside $S$ with vectors in $\mathbb{F}_2^S$, and similarly view $a|_S \in \mathbb{F}_2^S$ (written simply $a$).

**Claim 2.** $a \notin \operatorname{span}(\mathcal{L})$ in $\mathbb{F}_2^S$.

*Proof.* Suppose for contradiction that $a = \sum_{i=1}^\ell a^{(i)}$ with each $a^{(i)} \in \mathcal{L}$, witnessed by $(a^{(i)}, q^{(i)}) \in \operatorname{rowspan}(H)$ with $\operatorname{supp}(a^{(i)}) \subsetneq S$. Since $a_{x_0} = 1$, there exists some index $i$ with $(a^{(i)})_{x_0} = 1$, i.e., $x_0 \in \operatorname{supp}(a^{(i)})$. In particular $a^{(i)} \ne 0$, so by Claim 1 we must have $q^{(i)} \ne 0$. Condition (3) holds for $(a^{(i)}, q^{(i)})$ because $\operatorname{supp}(a^{(i)}) \subsetneq S$ and $(a, q)$ satisfies (3). Therefore $(a^{(i)}, q^{(i)}) \in \mathcal{S}$ with $|\operatorname{supp}(a^{(i)})| < |S|$, contradicting the minimality of $|S|$. $\square$

**Claim 3.** Let $\beta \in \mathbb{F}_2$ be the unique element such that $(a, q, \beta) \in \operatorname{rowspan}(H_{\mathrm{aug}})$, and let
$$\mathcal{E} = \{(a', \beta') \in \mathbb{F}_2^S \times \mathbb{F}_2 : \exists q' \in \mathbb{F}_2^m,\; (a', q', \beta') \in \operatorname{rowspan}(H_{\mathrm{aug}}) \text{ and } \operatorname{supp}(a') \subsetneq S\}.$$
Then there exists $v \in \mathbb{F}_2^S$ such that $\langle a', v \rangle = \beta'$ for all $(a', \beta') \in \mathcal{E}$ and $\langle a, v \rangle = \beta \oplus 1$.

*Proof.* Since $W_A \ne \emptyset$, pick any $x^* \in W_A$ and set $v^* = x^*|_S \in \mathbb{F}_2^S$. By Step 2(3), $\langle a', v^* \rangle = \beta'$ for all $(a', \beta') \in \mathcal{E}$ and $\langle a, v^* \rangle = \beta$. Because $a \notin \operatorname{span}(\mathcal{L})$ (Claim 2), the linear map $h \mapsto (\langle a', h \rangle)_{a' \in \mathcal{L}}$ has a strictly smaller rank than $h \mapsto ((\langle a', h \rangle)_{a' \in \mathcal{L}}, \langle a, h \rangle)$; concretely, choosing a basis $u_1, \dots, u_r$ of $\operatorname{span}(\mathcal{L})$, the vectors $u_1, \dots, u_r, a$ are linearly independent in $\mathbb{F}_2^S$, so the linear system $\langle u_1, h \rangle = \dots = \langle u_r, h \rangle = 0,\; \langle a, h \rangle = 1$ has full row rank and therefore admits a solution $h \in \mathbb{F}_2^S$. Then $\langle a', h \rangle = 0$ for all $a' \in \mathcal{L}$ (since every $a' \in \mathcal{L}$ is a linear combination of $u_1, \dots, u_r$) and $\langle a, h \rangle = 1$. Setting $v = v^* + h \in \mathbb{F}_2^S$ yields $\langle a', v \rangle = \langle a', v^* \rangle + 0 = \beta'$ for all $(a', \beta') \in \mathcal{E}$ and $\langle a, v \rangle = \langle a, v^* \rangle + 1 = \beta \oplus 1$. $\square$

Let $E = (S, v)$ be the hypothesis given by Claim 3.
1. **$E$ contains $x_0$ or $\neg x_0$:** immediate since $x_0 \in S$.
2. **$\Sigma \land E$ is satisfiable:** Suppose for contradiction that $E$ does not extend to $U_A$, i.e., $(R x = r \land x|_S = v)$ is inconsistent. Then there exist $p \in \mathbb{F}_2^{r_0}$ and $a' \in \mathbb{F}_2^A$ with $\operatorname{supp}(a') \subseteq S$ such that $a' = p^T R$ and $\langle a', v \rangle = p^T r \oplus 1$. Put $\beta' = p^T r$, so $(a', 0, \beta') \in \operatorname{rowspan}(H_{\mathrm{aug}})$. We must have $a' \ne 0$ (since $U_A \ne \emptyset$ implies $p^T r = 0$ whenever $p^T R = 0$). By Claim 1, $\operatorname{supp}(a')$ cannot be a proper subset of $S$, so $\operatorname{supp}(a') = S$. Over $\mathbb{F}_2$, two vectors with the same support are equal, so $a' = a$. Hence $(a, 0) - (a, q) = (0, q) \in \operatorname{rowspan}(H)$ with $q \ne 0$, contradicting Step 2(2).
3. **$\Sigma \land E \models \alpha$:** Immediate from Lemma 1 using $(a, q, \beta) \in \operatorname{rowspan}(H_{\mathrm{aug}})$, since $q \ne 0$, $\operatorname{supp}(a) = S \subseteq S$, and $\langle a, v \rangle = \beta \oplus 1$.
4. **$E$ is subset-minimal (a best explanation):** Let $S' \subsetneq S$ be any proper subset, and let $E' = (S', v|_{S'})$ be the corresponding proper subconjunction of $E$. Since $E$ extends to $U_A$, so does $E'$, hence $\Sigma \land E'$ is satisfiable. If $E'$ were an explanation, Lemma 1 would produce $(a', q', \beta') \in \operatorname{rowspan}(H_{\mathrm{aug}})$ with $q' \ne 0$, $\operatorname{supp}(a') \subseteq S' \subsetneq S$, and $\langle a', v|_{S'} \rangle = \beta' \oplus 1$. Then $(a'|_S, \beta') \in \mathcal{E}$, contradicting $\langle a', v \rangle = \beta'$ from Claim 3.

Thus $E$ is a best explanation of $\Pi$ containing $x_0$ or $\neg x_0$, so $x_0$ is relevant. $\square$

---

### Step 6: Algorithm and Running Time

Given $\Pi = (\Sigma, \alpha, A)$ ($k$ equations in $\Sigma$, $k'$ equations in $\alpha$, $n = |V|$ variables, $|A| \le n$) and $x_0 \in A$:
1. Compute the RREF of the $k \times (n + 1)$ augmented matrix of $\Sigma$ with columns of $V \setminus A$ placed before $A$, extracting $R x = r$ ($r_0 \le |A| \le n$ rows): $O(k n \min(k, n))$ bit operations.
2. Compute the RREF of the $(k + k') \times (n + 1)$ augmented matrix of $\Sigma \land \neg \alpha$ with columns of $V \setminus A$ placed before $A$: $O((k + k') n \min(k + k', n))$ bit operations. If an inconsistent row $(0 \mid 1)$ appears, return `NOT RELEVANT`. Otherwise extract $R' x = r'$ ($r_1 \le |A| \le n$ rows).
3. Extend the row-echelon basis of $R$ by testing each row of $R'$ for linear independence (via reducing it against the current basis of length $\le |A|$ and recording pivots) to obtain $C x = d$ ($m \le |A| - r_0 \le n$ rows): $O(r_1 |A|^2) = O(n^3)$ bit operations. If $m = 0$, return `NOT RELEVANT`.
4. Form $H = \begin{pmatrix} R & 0 \\ C & I_m \end{pmatrix}$ of size $(r_0 + m) \times (|A| + m)$ (at most $n \times 2n$) and compute its RREF $B$: $O(n^3)$ bit operations.
5. Run BFS (or union-find) on the bipartite incidence graph $G_B$ (at most $3n$ vertices and $2n^2$ edges) starting from $Z$, returning `RELEVANT` iff $x_0$ is reached: $O(n^2)$ bit operations.

The total running time is $O((k + k') n \min(k + k', n) + n^3)$ bit operations, which is polynomial in the input size (note that in Zanuttini's presentation, the input size is $\Omega((k + k') + n)$). This completes the proof of Theorem 1. $\blacksquare$
