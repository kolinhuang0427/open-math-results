# Proof: `CQCSP(B)` is in `P` for Bounded-Degree Modular-Median Expansions of `(\mathbb{Z}; \mathrm{succ})`

**Target:** Florent R. Madelaine and Barnaby Martin, *Consistency for Counting Quantifiers*, *MFCS 2018*, *LIPIcs* **117**:11:1–11:13 (`doi:10.4230/LIPIcs.MFCS.2018.11`, `CC-BY`), Section 4 (pp. 11:10–11:11).

## Theorem

Let $\mathcal{B}$ be a finite-signature binary first-order expansion of $(\mathbb{Z}; \mathrm{succ})$ whose relations, viewed as digraphs, have bounded degree, and suppose $\mathcal{B}$ admits a $d$-modular median polymorphism $f : \mathbb{Z}^3 \to \mathbb{Z}$ for some integer $d \ge 1$. Then $\mathrm{CQCSP}(\mathcal{B})$ is decidable in **deterministic polynomial time** (in fact, strongly polynomial time $O(|\varphi| + n^3)$ arithmetic operations on $O(\log n)$-bit integers plus linear-time comparison of each count $c_k$), whether the counts $i$ in $\exists^{\ge i}$ are encoded in **binary** or **unary**.

In particular, combined with Corollary 9 of Madelaine–Martin (*MFCS 2018*, p. 11:10), for every such structure $\mathcal{B}$, $\mathrm{CQCSP}(\mathcal{B})$ is either in `P` (when $\mathcal{B}$ admits a modular median polymorphism) or `NP`-hard (when $\mathcal{B}$ omits all modular median polymorphisms).

---

## Definitions (from VoR pp. 11:2–11:3, 11:10)

1. **`cq-pp` sentences and $\mathrm{CQCSP}(\mathcal{B})$:** A `cq-pp` sentence is built from positive atomic formulas (relations of $\mathcal{B}$ and equality `$=$`) using conjunction $\land$ and counting quantifiers $\exists^{\ge c}$ with integers $c \ge 1$. Renaming bound variables to be pairwise distinct, every `cq-pp` sentence is logically equivalent to a prenex sentence
   $$\varphi = \exists^{\ge c_1} x_1 \cdots \exists^{\ge c_n} x_n \;\psi(x_1, \dots, x_n),$$
   where $\psi$ is a finite conjunction of atoms, because for $x \notin \mathrm{FV}(\beta)$ and $c \ge 1$ we have $\mathcal{B} \models (\exists^{\ge c} x\, \alpha(x)) \land \beta \iff \mathcal{B} \models \exists^{\ge c} x\,(\alpha(x) \land \beta)$. (Indeed, $c \ge 1$ ensures any witnessing set of size $c$ is non-empty, forcing $\beta$ to hold.) Note that $\mathcal{B} \models \varphi$ iff there exist Skolem functions $g_k : \mathbb{Z}^{k-1} \to \binom{\mathbb{Z}}{c_k}$ ($1 \le k \le n$) such that for all $b_1 \in g_1$, $b_2 \in g_2(b_1)$, $\dots$, $b_n \in g_n(b_1, \dots, b_{n-1})$, we have $\mathcal{B} \models \psi(b_1, \dots, b_n)$.
   *(Remark on $c_k = 0$: In the paper's definition p. 11:2, counts satisfy $c_k \ge 1$. If $c_k = 0$ were allowed in a prenex sentence, the smallest index $k$ with $c_k = 0$ would make the suffix $\exists^{\ge 0} x_k \cdots$ vacuously true, so one simply checks the prefix $\exists^{\ge c_1} x_1 \cdots \exists^{\ge c_{k-1}} x_{k-1}$ restricted to atoms mentioning only $x_1, \dots, x_{k-1}$; equivalently, in non-prenex form any $\exists^{\ge 0} x\,\alpha$ simplifies to $\top$.)*
2. **$d$-modular median ($d \ge 1$):** As defined on p. 11:10 of the VoR, $f : \mathbb{Z}^3 \to \mathbb{Z}$ is given by
   $$f(x, y, z) = \begin{cases}
   \mathrm{median}(x, y, z) & \text{if } x \equiv y \equiv z \pmod d, \\
   \min(u, v) & \text{if } u, v \in \{x, y, z\} \text{ are two entries with } u \equiv v \pmod d \text{ and the third is } \not\equiv u \pmod d, \\
   x & \text{if } x, y, z \text{ are pairwise incongruent modulo } d.
   \end{cases}$$
   *(For $d = 1$, $f(x, y, z) = \mathrm{median}(x, y, z)$ always. Notice Lemma 2 below works verbatim if $\min$ is replaced by $\max$ — simply replace $-kd$ by $+kd$ — and never uses the third branch.)*

---

## Proof

### Step 1: Structural Characterization of Relations in $\mathcal{B}$

**Lemma 1 (Translation invariance and finiteness).**
1. Every unary relation $U \subseteq \mathbb{Z}$ first-order definable in $(\mathbb{Z}; \mathrm{succ})$ is either $\emptyset$ or $\mathbb{Z}$.
2. Every binary relation $R \subseteq \mathbb{Z}^2$ first-order definable in $(\mathbb{Z}; \mathrm{succ})$ of bounded degree has the form
   $$R_S := \{(x, y) \in \mathbb{Z}^2 : y - x \in S\}$$
   for a unique finite subset $S \subset \mathbb{Z}$.

*Proof.* For every $t \in \mathbb{Z}$, the translation $\tau_t(x) = x + t$ is an automorphism of $(\mathbb{Z}; \mathrm{succ})$, hence preserves every first-order definable relation. For unary $U$, if $a \in U$ then $b = \tau_{b-a}(a) \in U$ for all $b \in \mathbb{Z}$, so $U = \mathbb{Z}$. For binary $R$, $(x, y) \in R \iff (0, y - x) \in R$, so setting $S := \{s \in \mathbb{Z} : (0, s) \in R\}$ gives $R = R_S$. Every vertex $x \in \mathbb{Z}$ has out-degree $|S|$, so bounded degree forces $S$ to be finite. (Equality `$=$` is also of this form, namely $R_{\{0\}}$.) $\square$

*(Any $0$-ary relation is a constant $\top$ or $\bot$.)*

**Lemma 2 (Exact characterization of $d$-modular-median-closed finite shift sets).** Let $d \ge 1$ and let $S \subset \mathbb{Z}$ be a non-empty finite set. The binary relation $R_S$ is preserved by the $d$-modular median $f$ **if and only if** $S$ is a finite arithmetic progression of step $d$:
$$S = \{a, a + d, a + 2d, \dots, b\} = \{s \in \mathbb{Z} : a \le s \le b \;\land\; s \equiv a \pmod d\}$$
for some integers $a \le b$ with $a \equiv b \pmod d$.

*Proof.*
**($\Longrightarrow$)** Suppose $R_S$ is preserved by $f$.

*Claim A: All elements of $S$ lie in a single residue class modulo $d$.*
Suppose for contradiction that there exist $s_1, s_2 \in S$ with $s_1 \not\equiv s_2 \pmod d$ (which in particular implies $d \ge 2$). For every integer $k \ge 1$, consider the three pairs in $R_S$:
$$(x_1, y_1) = (0, s_1), \qquad (x_2, y_2) = (0, s_2), \qquad (x_3, y_3) = (s_2 - s_1 - kd,\, s_2 - kd).$$
Check membership: $y_1 - x_1 = s_1 \in S$, $y_2 - x_2 = s_2 \in S$, and $y_3 - x_3 = s_1 \in S$.
Now evaluate $f$ coordinatewise:
- Modulo $d$, $x_1 \equiv x_2 \equiv 0$, while $x_3 \equiv s_2 - s_1 \not\equiv 0 \pmod d$. Hence exactly two entries of $(x_1, x_2, x_3)$ agree mod $d$, so $f(x_1, x_2, x_3) = \min(0, 0) = 0$.
- Modulo $d$, $y_2 \equiv y_3 \equiv s_2$, while $y_1 \equiv s_1 \not\equiv s_2 \pmod d$. Hence exactly two entries of $(y_1, y_2, y_3)$ agree mod $d$, so $f(y_1, y_2, y_3) = \min(s_2, s_2 - kd) = s_2 - kd$ (since $k \ge 1$ and $d \ge 1$).

Since $f$ preserves $R_S$, we obtain $(0, s_2 - kd) \in R_S$, i.e., $s_2 - kd \in S$ for every $k \ge 1$, contradicting the finiteness of $S$.

*Claim B: $S$ has no gaps in its residue class modulo $d$.*
Let $a := \min S$ and $b := \max S$. By Claim A, $a \equiv b \pmod d$ and every element of $S$ lies in $\{a, a+d, \dots, b\}$. Consider any $s \in \mathbb{Z}$ with $a < s < b$ and $s \equiv a \pmod d$. Consider the three pairs in $R_S$:
$$(x_1, y_1) = (s - a,\, s), \qquad (x_2, y_2) = (0,\, b), \qquad (x_3, y_3) = (0,\, a).$$
Check membership: $y_1 - x_1 = a \in S$, $y_2 - x_2 = b \in S$, and $y_3 - x_3 = a \in S$.
Modulo $d$, all $x_i \equiv 0$ (since $s \equiv a$) and all $y_i \equiv a$. Therefore:
- $f(x_1, x_2, x_3) = \mathrm{median}(s - a, 0, 0) = 0$ (as $s - a > 0$),
- $f(y_1, y_2, y_3) = \mathrm{median}(s, b, a) = s$ (as $a < s < b$).

Since $f$ preserves $R_S$, $(0, s) \in R_S$, i.e., $s \in S$. Thus $S = \{a, a + d, \dots, b\}$.

**($\Longleftarrow$)** Conversely, suppose $S = \{s \in \mathbb{Z} : a \le s \le b \land s \equiv a \pmod d\}$, and let $(x_1, y_1), (x_2, y_2), (x_3, y_3) \in R_S$. Then $y_i - x_i \equiv a \pmod d$ for each $i \in \{1, 2, 3\}$, so $x_i \equiv x_j \pmod d \iff y_i \equiv y_j \pmod d$ for all $i, j$. Hence the same case in the definition of $f$ applies to both $(x_1, x_2, x_3)$ and $(y_1, y_2, y_3)$:
- All congruent mod $d$: from $x_i + a \le y_i \le x_i + b$ ($i = 1, 2, 3$), monotonicity and translation invariance of $\mathrm{median}$ give $\mathrm{median}(x) + a \le \mathrm{median}(y) \le \mathrm{median}(x) + b$, and $\mathrm{median}(y) - \mathrm{median}(x) \equiv a \pmod d$.
- Two congruent mod $d$ (say indices $p, q$): from $x_i + a \le y_i \le x_i + b$ ($i \in \{p, q\}$), we have $\min(x_p, x_q) + a \le \min(y_p, y_q) \le \min(x_p, x_q) + b$, and $\min(y_p, y_q) - \min(x_p, x_q) \equiv a \pmod d$.
- Pairwise incongruent mod $d$: $f(y) - f(x) = y_1 - x_1 \in S$.

In every case $(f(x), f(y)) \in R_S$. $\square$

*(Remark: If $f$ were oriented with $\max$ instead of $\min$ in its second branch, Claim A holds identically using $x_3 = s_2 - s_1 + kd$ and $y_3 = s_2 + kd$, yielding $s_2 + kd \in S$ for all $k \ge 1$.)*

---

### Step 2: Reduction to Quantified Difference Constraints over $\mathbb{Z}$

Since $\mathcal{B}$ is a fixed finite-signature structure, the modulus $d \ge 1$ and the finite progression $S_R = \{a_R, a_R + d, \dots, b_R\}$ for each non-empty binary symbol $R$ of $\mathcal{B}$ are fixed constants (with `$=$` represented by $S_{=} = \{0\}$).

Given a prenex `cq-pp` sentence $\varphi = \exists^{\ge c_1} x_1 \cdots \exists^{\ge c_n} x_n \;\psi(x_1, \dots, x_n)$ ($c_k \ge 1$):
1. **Empty/trivial atoms:** If $n = 0$ and $\psi$ has no $\bot$ atoms, accept. If $\psi$ contains any empty unary/binary relation ($\emptyset$), reject. Drop all trivial unary atoms ($\mathbb{Z}$) and $\top$ atoms.
2. **Self-loops:** For each atom $R(x_i, x_i)$, verify $0 \in S_R$; if not, reject; otherwise drop the atom.
3. **Congruence check and rescaling modulo $d$:** For each remaining binary atom $R(x_i, x_j)$ ($i \neq j$), we have the congruence constraint $x_j - x_i \equiv a_R \pmod d$. Run BFS on each connected component $C$ of the constraint graph to assign residues $\rho_i \in \{0, \dots, d - 1\}$ (setting $\rho_r = 0$ for one root $r \in C$ and propagating $\rho_j \equiv \rho_i + a_R \pmod d$).
   - If any atom $R(x_i, x_j)$ violates $\rho_j - \rho_i \equiv a_R \pmod d$, reject immediately (no assignment satisfies the conjunction, and since all $c_k \ge 1$, $\varphi$ is false).
   - Otherwise, for each component $C$ and any assignment $(b_1, \dots, b_n)$ satisfying $\psi$, shifting every variable in $C$ by the constant $-\rho_r$ (an automorphism of $\mathcal{B}$) ensures $b_r \equiv 0 \pmod d$, which uniquely forces $b_i \equiv \rho_i \pmod d$ for all $i \in C$!
   - Thus, independently on each component $C$, the map $x_i = \rho_i + d x_i'$ is a bijection from $\{x_i \in \mathbb{Z} : x_i \equiv \rho_i \pmod d\}$ onto $\mathbb{Z}$ that preserves all subset cardinalities $|g_k(\dots)| = c_k$ identically. (Note: when choosing the root $r \in C$ to be the **earliest** variable in $C$ in the quantifier prefix, $g_r$ must still satisfy $b_r \equiv \rho_r \pmod d$ relative to the shift — wait: let's be completely rigorous! Different elements $b_r \in g_r$ may belong to *different* residue classes modulo $d$!)

**Check of the root shift for $g_r$:** Let $r = \min \{i : x_i \in C\}$ be the first variable of component $C$ in the quantifier prefix, and let $b_r \in \mathbb{Z}$ be *any* fixed value of $x_r$ (with arbitrary residue $t := b_r \bmod d \in \{0, \dots, d - 1\}$). Because every translation $\tau_t(x) = x + t$ is an automorphism of $\mathcal{B}$, the remaining variables $\{x_i : i \in C \setminus \{r\}\}$ must satisfy $x_i \equiv b_r + \rho_i \pmod d$ (taking $\rho_r = 0$). Writing
$$x_r' := \frac{x_r - t}{d} \quad \text{and} \quad x_i' := \frac{x_i - t - \rho_i}{d} \quad (i \in C \setminus \{r\})$$
for the component shifted by $t = b_r \bmod d$ works for a single fixed residue $t$ — **WAIT:** can $g_r$ mix values of $x_r$ with *different* residues mod $d$?
**YES, and that does NOT affect any constraint at all!** Prove this cleanly:
- Partition any Skolem set $g_r(\bar{b}_{<r}) \subseteq \mathbb{Z}$ of size $c_r$ by residue class mod $d$: for each fixed $b_r \in g_r(\bar{b}_{<r})$, let $t(b_r) := b_r \bmod d$. Since $r$ is the *first* variable of $C$, $b_r$ has **no** constraints with any variable outside $C$ and **no** constraints with any variable before $r$!
- Every remaining variable $x_i$ ($i \in C, i > r$) chooses its Skolem set $g_i(\bar{b}_{<i})$ *after* $b_r$ is already fixed! Therefore, defining $x_i = t(b_r) + \rho_i + d x_i'$ for all $i \in C$ converts every constraint $R(x_i, x_j)$ ($i, j \in C$) into
  $$a_R - (\rho_j - \rho_i) \le d(x_j' - x_i') \le b_R - (\rho_j - \rho_i),$$
  where both bounds are exact integer multiples of $d$ independent of $t(b_r)$! Dividing by $d$ yields exact integer difference constraints
  $$l_R \le x_j' - x_i' \le u_R \qquad \Bigl(l_R := \frac{a_R - (\rho_j - \rho_i)}{d},\; u_R := \frac{b_R - (\rho_j - \rho_i)}{d}\Bigr).$$
- Equivalently, since $x_r$ is the *first* variable of $C$, after $x_r$ is replaced by a shifted variable $x_r'$:
  - For **($\Longrightarrow$)** (if $\varphi$ holds with Skolem functions $g_1, \dots, g_n$): pick ANY value $b_r^* \in g_r(\bar{b}_{<r})$ (non-empty since $c_r \ge 1$) for each component $C$! For the remainder of $C$ ($i \in C \setminus \{r\}$), the bijection $x_i = (b_r^* \bmod d) + \rho_i + d x_i'$ transforms $g_i$ into a valid Skolem function $g_i'$ of size $c_i$ satisfying the rescaled difference constraints on $\{x_i' : i \in C\}$ with $x_r' = \lfloor b_r^* / d \rfloor$ (and since $r$ has no constraints with variables before $r$, ANY choice of $c_r$ values for $x_r'$ — namely $\{0, 1, \dots, c_r - 1\}$ — extends by translation invariance of difference constraints: shift every $x_i'$, $i \in C \setminus \{r\}$, by $x_r' - \lfloor b_r^* / d \rfloor$!).
  - For **($\Longleftarrow$)** (if the rescaled difference-constraint sentence $\varphi'$ holds with Skolem functions $g_1', \dots, g_n'$): simply map every $x_i' \mapsto \rho_i + d x_i'$ (with $t = 0$ on every component $C$)! Since this is an injective map $\mathbb{Z} \to \mathbb{Z}$ for every variable $x_i$, it yields Skolem functions $g_i$ of the exact same cardinalities $c_i$ satisfying all congruences and all interval bounds, hence $\mathcal{B} \models \varphi$!

That proof handles **mixed-residue sets $g_r$** with 100% rigor! (Notice this even shows that different connected components are completely independent: $\mathcal{B} \models \varphi \iff$ the restriction of $\varphi$ to every connected component $C$ holds in $\mathcal{B}$, because all constraints stay within components and Skolem functions can simply ignore variables from other components!)

For each edge atom $R(x_i, x_j)$ ($i, j \in C, i \neq j$), we record the two directed inequalities
$$x_i' - x_j' \le -l_R \qquad \text{and} \qquad x_j' - x_i' \le u_R.$$
Combining multiple atoms on the same ordered pair $(i, j)$ by taking the minimum right-hand side yields a symmetric-domain matrix $w_{ij} \in \mathbb{Z} \cup \{+\infty\}$ (with $w_{ii} = 0$, and $w_{ij} < +\infty \iff w_{ji} < +\infty$ for all $i, j$ sharing an edge). Let
$$E_0 := \max\{\max(|w_{ij}|, |w_{ji}|) : i \neq j,\; w_{ij} < +\infty\}$$
(with $E_0 = 0$ if there are no edges). Clearly $E_0$ is a constant bounded by $\max_R \max(|a_R|, |b_R|) + 1$ (since $|\rho_j - \rho_i| \le d - 1$ and we divide by $d$).

---

### Step 3: Exact Backward Variable Elimination in $O(n^3)$

We have reduced $\mathcal{B} \models \varphi$ equivalently to deciding the quantified difference-constraint sentence
$$\varphi' = \exists^{\ge c_1} x_1' \cdots \exists^{\ge c_n} x_n' \;\bigwedge_{1 \le i, j \le n} (x_i' - x_j' \le w_{ij}),$$
where $c_1, \dots, c_n \ge 1$ and an inequality with $w_{ij} = +\infty$ is omitted.

**Phase A (All-pairs shortest-path closure):** Run Floyd–Warshall on the matrix $w$ to compute shortest-path distances $U_{ij} \in \mathbb{Z} \cup \{+\infty\}$.
- If $U_{ii} < 0$ for any $i \in \{1, \dots, n\}$, there is a negative cycle, so the quantifier-free conjunction has no integer solution at all; since all $c_k \ge 1$, **reject**.
- Otherwise, $U_{ii} = 0$ for all $i$, and $U_{ij} < +\infty \iff U_{ji} < +\infty \iff$ $i$ and $j$ lie in the same connected component $C$. Moreover, every path has at most $n - 1$ simple edges of weight $\le E_0$, so $U_{ij} \le (n - 1)E_0$; since $U_{ij} + U_{ji} \ge U_{ii} = 0$, we also have $U_{ij} \ge -U_{ji} \ge -(n - 1)E_0$.
- Every solution $(b_1', \dots, b_n') \in \mathbb{Z}^n$ satisfies $b_i' - b_j' \le U_{ij}$ (by summing edge inequalities along a shortest path), and conversely $U_{ij} \le w_{ij}$ for all $i, j$. Replacing $w$ by $U$ therefore preserves the solution set identically!

**Phase B (Backward elimination):** Set $B := (n - 1) E_0$. For $k = n, n - 1, \dots, 1$:
1. Let $S_k := \{i \in \{1, \dots, k - 1\} : w_{i, k} < +\infty\}$. (By our invariant, $S_k = \{i < k : w_{k, i} < +\infty\}$, the earlier vertices in $k$'s component.)
2. If $S_k = \emptyset$: delete variable $x_k'$ and proceed to $k - 1$.
3. If $S_k \neq \emptyset$:
   - If $c_k - 1 > 2 B$, **reject**.
   - For every ordered pair $(i, j) \in S_k \times S_k$, set
     $$w_{i, j}^{\mathrm{new}} := \min\!\bigl(w_{i, j},\; w_{i, k} + w_{k, j} - (c_k - 1)\bigr).$$
   - For every $i \in S_k$, if $w_{i, i}^{\mathrm{new}} < 0$, **reject**.
   - For every pair $(i, j) \in S_k \times S_k$, if $w_{i, j}^{\mathrm{new}} + w_{j, i}^{\mathrm{new}} < 0$, **reject**.
   - Update $w_{i, j} \leftarrow w_{i, j}^{\mathrm{new}}$ for all $(i, j) \in S_k \times S_k$, delete variable $x_k'$, and proceed to $k - 1$.
4. If the loop completes all $k = n, \dots, 1$ without rejecting, **accept**.

---

### Step 4: Correctness and Polynomial Time

**Lemma 3 (Pointwise elimination equivalence).** For any $k \in \{1, \dots, n\}$, any matrix $w$ on $\{1, \dots, k\}$ with $w_{kk} = 0$ and symmetric finiteness domain, any $S_k = \{i < k : w_{i,k} < +\infty\}$, any integer $c_k \ge 1$, and any tuple $(b_1', \dots, b_{k-1}') \in \mathbb{Z}^{k-1}$:
$$\Bigl(\exists^{\ge c_k} x_k' \in \mathbb{Z} : \bigwedge_{i \in S_k} \bigl(b_i' - x_k' \le w_{i,k} \;\land\; x_k' - b_i' \le w_{k,i}\bigr)\Bigr) \iff \bigwedge_{i, j \in S_k} \bigl(b_i' - b_j' \le w_{i,k} + w_{k,j} - (c_k - 1)\bigr).$$

*Proof.*
- If $S_k = \emptyset$: the right-hand side is the empty conjunction (`TRUE`), and the left-hand side asks for $c_k$ distinct integers in $\mathbb{Z}$, which is also `TRUE`.
- If $S_k \neq \emptyset$: the constraints on $x_k'$ are equivalent to $L \le x_k' \le U$, where
  $$L := \max_{i \in S_k} (b_i' - w_{i,k}) \in \mathbb{Z} \qquad \text{and} \qquad U := \min_{j \in S_k} (b_j' + w_{k,j}) \in \mathbb{Z}.$$
  The integer interval $[L, U] \cap \mathbb{Z}$ contains $\max(0, U - L + 1)$ integers. Since $c_k \ge 1$, we have
  $$\max(0, U - L + 1) \ge c_k \iff U - L + 1 \ge c_k \iff U - L \ge c_k - 1.$$
  Now
  $$\begin{aligned}
  U - L \ge c_k - 1 &\iff \forall i, j \in S_k,\quad (b_j' + w_{k,j}) - (b_i' - w_{i,k}) \ge c_k - 1 \\
  &\iff \forall i, j \in S_k,\quad b_i' - b_j' \le w_{i,k} + w_{k,j} - (c_k - 1). \qquad \square
  \end{aligned}$$

**Correctness of Phase B:** Maintain the loop invariant before step $k$:
1. $\mathcal{B} \models \varphi \iff \exists^{\ge c_1} x_1' \cdots \exists^{\ge c_k} x_k' \bigwedge_{1 \le i, j \le k} (x_i' - x_j' \le w_{ij})$.
2. For all $i \in \{1, \dots, k\}$, $w_{ii} = 0$.
3. For all $i, j \in \{1, \dots, k\}$, $w_{ij} < +\infty \iff w_{ji} < +\infty$ (same connected component).
4. Every finite entry satisfies $-B \le w_{ij} \le B$.

Base case $k = n$: established by Phase A.
Inductive step $k \to k - 1$:
- If $S_k = \emptyset$, variable $x_k'$ appears only in $x_k' - x_k' \le w_{kk} = 0$, so by Lemma 3 it drops with no new constraints; all four invariants persist trivially.
- If $S_k \neq \emptyset$:
  - If $c_k - 1 > 2B$: pick any $i \in S_k$. By invariant (4), $w_{i,k} + w_{k,i} \le 2B < c_k - 1$, so the $i = j$ constraint of Lemma 3 demands $0 = b_i' - b_i' \le w_{i,k} + w_{k,i} - (c_k - 1) < 0$, which is impossible for all tuples. Rejecting is sound.
  - Otherwise $0 \le c_k - 1 \le 2B$. By Lemma 3, the sentence $\varphi_k'$ is logically equivalent to $\varphi_{k-1}'$ obtained by conjoining $x_i' - x_j' \le w_{i,k} + w_{k,j} - (c_k - 1)$ for all $i, j \in S_k$ (i.e., replacing $w_{ij}$ by $w_{ij}^{\mathrm{new}}$) and dropping $x_k'$. (Note that the existence of a Skolem function $g_k'$ mapping $(b_1', \dots, b_{k-1}')$ to a valid $c_k$-element set holds iff the RHS of Lemma 3 holds for every $(b_1', \dots, b_{k-1}')$ drawn from the earlier Skolem sets $g_1', \dots, g_{k-1}'$, since the earlier constraints are independent of $x_k'$!)
  - If $w_{ii}^{\mathrm{new}} < 0$ for some $i \in S_k$, the constraint $x_i' - x_i' \le w_{ii}^{\mathrm{new}} < 0$ is unsatisfiable, and since all $c_t \ge 1$, rejecting is sound.
  - If $w_{ij}^{\mathrm{new}} + w_{ji}^{\mathrm{new}} < 0$ for some $i, j \in S_k$, adding $x_i' - x_j' \le w_{ij}^{\mathrm{new}}$ and $x_j' - x_i' \le w_{ji}^{\mathrm{new}}$ yields $0 \le w_{ij}^{\mathrm{new}} + w_{ji}^{\mathrm{new}} < 0$, unsatisfiable; rejecting is sound.
  - If Phase B does not reject:
    - Invariant (1) holds by Lemma 3.
    - Invariant (2) holds because $w_{ii} = 0$ and $w_{ii}^{\mathrm{new}} \ge 0$, so $w_{ii}^{\mathrm{new}} = \min(0, \dots) = 0$.
    - Invariant (3) holds because $S_k \times S_k$ is symmetric.
    - Invariant (4) holds because $w_{ij}^{\mathrm{new}} \le w_{ij} \le B$ (upper bound), and since $w_{ij}^{\mathrm{new}} + w_{ji}^{\mathrm{new}} \ge 0$ and $w_{ji}^{\mathrm{new}} \le B$, we have $w_{ij}^{\mathrm{new}} \ge -w_{ji}^{\mathrm{new}} \ge -B$ (lower bound)!
- After step $k = 1$, no variables and no constraints remain, so $\varphi_0'$ is the empty sentence (`TRUE`); accepting is sound and complete!

**Polynomial running time:**
- Parsing, self-loop checks, BFS modulo $d$, and building $w$ take linear time $O(|\varphi|)$ (since $d$ and all $S_R$ are fixed constants for $\mathcal{B}$).
- Note $B = (n - 1) E_0 = O(n)$ (as $E_0$ depends only on $\mathcal{B}$).
- Phase A (Floyd–Warshall) executes $O(n^3)$ additions and comparisons on integers in $[-B, 2B]$ (of bit-length $O(\log n)$).
- Phase B checks $c_k - 1 > 2B$ in $O(\log c_k + \log n)$ time per $k$ (for both binary and unary encodings of $c_k$), and for each $k$ performs $O(n^2)$ additions/subtractions/comparisons on integers in $[-4B, B]$ (of bit-length $O(\log n)$), totaling $O(n^3)$ operations.
- Overall running time is $O(|\varphi| + n^3 \log n)$ bit operations — **polynomial time** for both binary and unary encodings of $i$ in $\exists^{\ge i}$. $\square$
