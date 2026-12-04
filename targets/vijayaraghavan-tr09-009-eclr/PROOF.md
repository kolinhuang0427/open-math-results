# Proof: Complexity Dichotomy for $\mathrm{ECLR}[\mathbb{F}_3]$ and $\mathrm{ECLR}[\mathbb{Q}]$

We settle the complexity of checking equality of matroid linear representations (`ECLR[F]`, `ECCC TR09-009` Rev. 2, pp. 3, 6) for the smallest non-binary field $\mathbb{F}_3$ and for the rational field $\mathbb{Q}$:

1. **Theorem 1 ($\mathbb{F} = \mathbb{F}_3$):** $\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-complete under logspace many-one reductions, and therefore lies in $\mathbf{NC}^2 \subseteq \mathbf{P}$.
2. **Theorem 2 ($\mathbb{F} = \mathbb{Q}$):** $\mathrm{ECLR}[\mathbb{Q}]$ is $\mathbf{coNP}$-complete under polynomial-time (indeed $\mathrm{TC}^0$ / logspace) many-one reductions, even when the second matrix is a fixed integer Vandermonde matrix. Consequently, $\mathrm{ECLR}[\mathbb{Q}] \notin \mathbf{P}$ (and $\notin \mathbf{NC}$) unless $\mathbf{P} = \mathbf{NP}$.

---

## 1. Proof of Theorem 1: $\mathrm{ECLR}[\mathbb{F}_3]$ Is $\mathrm{Mod}_3\mathbf{L}$-Complete

Recall that $\mathrm{Mod}_3\mathbf{L}$ is the class of languages $L$ for which there exists a nondeterministic logspace Turing machine $N$ such that $x \in L \iff \#\mathrm{acc}_N(x) \not\equiv 0 \pmod 3$. By Buntrock, Damm, Hertrampf, and Meinel (1992, cited as `[4]` in `TR09-009`), determinant evaluation modulo $3$, matrix rank over $\mathbb{F}_3$, solving linear systems over $\mathbb{F}_3$, and finding a maximal linearly independent subset are in $\mathrm{Mod}_3\mathbf{L} \subseteq \mathbf{NC}^2 \subseteq \mathbf{P}$, and $\mathrm{co}\text{-}\mathrm{Mod}_3\mathbf{L} = \mathrm{Mod}_3\mathbf{L}$. By Hertrampf, Reith, and Vollmer (2000, cited as `[8]` in `TR09-009`), $\mathrm{Mod}_3\mathbf{L}^{\mathrm{Mod}_3\mathbf{L}} = \mathrm{Mod}_3\mathbf{L}$ under deterministic-query (Ruzzo–Simon–Tompa) oracle access.

### 1.1 Self-Contained Characterization for Standard-Form Matrices over $\mathbb{F}_3$

For matrices $A_1, A_2 \in \mathbb{F}_3^{r \times k}$, write $A_1 \approx_{\pm} A_2$ if there exist diagonal matrices $D_R \in \{1, 2\}^{r \times r}$ and $D_C \in \{1, 2\}^{k \times k}$ (i.e., diagonal entries in $\mathbb{F}_3^* = \{+1, -1\}$) such that $A_2 = D_R A_1 D_C$ over $\mathbb{F}_3$.

**Lemma 1 (Chordless-Cycle Criterion over $\mathbb{F}_3$).** *Let $r \ge 1$, $k \ge 0$, and $n = r + k$. Two matrices $M'_1 = [I_r \mid A_1]$ and $M'_2 = [I_r \mid A_2]$ in $\mathbb{F}_3^{r \times n}$ represent the same matroid over $\mathbb{F}_3$ if and only if $A_1 \approx_{\pm} A_2$.*

*Proof.* If $k = 0$, both matrices equal $I_r$ and the claim is trivial. Assume $k \ge 1$.

$(\Leftarrow)$ If $A_2 = D_R A_1 D_C$, then $M'_2 = D_R M'_1 \mathrm{diag}(D_R^{-1}, D_C)$ is obtained from $M'_1$ by invertible row and column scaling, which preserves linear independence of every column subset.

$(\Rightarrow)$ Suppose $M'_1$ and $M'_2$ represent the same matroid over $\mathbb{F}_3$.
1. **Common bipartite support graph:** For each $(i, j) \in [r] \times [k]$, replacing the $i$-th column of $I_r$ with the $j$-th column of $A_s$ yields an $r \times r$ submatrix whose determinant is $\pm (A_s)_{i, j}$. Hence $(A_1)_{i, j} \neq 0 \iff (A_2)_{i, j} \neq 0$. Let $G = (R \sqcup C, E)$ be the resulting common bipartite support graph ($|R| = r$, $|C| = k$, $(i, j) \in E \iff (A_1)_{i,j} \neq 0$).
2. **Chordless-cycle invariant:** Let $Z$ be any chordless (induced) cycle of $G$, of length $2t$ ($t \ge 2$), visiting $R_Z = (r_1, \dots, r_t) \subseteq R$ and $C_Z = (c_1, \dots, c_t) \subseteq C$ in cyclic order $(r_1, c_1, r_2, c_2, \dots, r_t, c_t, r_1)$. Consider the $r$-element column subset $S_Z := (R \setminus R_Z) \cup C_Z$ of $[I_r \mid A_s]$. Expanding along the $r - t$ unit columns in $R \setminus R_Z$ shows $\det(M'_s[:, S_Z]) = \pm \det(A_s[R_Z, C_Z])$. Because $Z$ is induced (has no chords), the only nonzero entries in $A_s[R_Z, C_Z]$ are the cycle edges $(r_u, c_u)$ and $(r_{u+1}, c_u)$ (indices modulo $t$). Thus the Leibniz determinant expansion of $A_s[R_Z, C_Z]$ has only two nonzero permutations—the identity permutation (sign $+1$) and the $t$-cycle $(1 \mapsto 2 \mapsto \dots \mapsto t \mapsto 1)$ (sign $(-1)^{t-1}$):
   $$\det(A_s[R_Z, C_Z]) \equiv \prod_{u=1}^t (A_s)_{r_u, c_u} + (-1)^{t-1} \prod_{u=1}^t (A_s)_{r_{u+1}, c_u} \pmod 3.$$
   Since every entry along $Z$ lies in $\mathbb{F}_3^* = \{+1, -1\}$, both products lie in $\{+1, -1\}$, so $\det(A_s[R_Z, C_Z]) \equiv 0 \pmod 3$ if and only if
   $$\prod_{e \in Z} A_s(e) \equiv (-1)^t \pmod 3.$$
   Because $M'_1$ and $M'_2$ share the same bases, $\det(A_1[R_Z, C_Z]) = 0 \iff \det(A_2[R_Z, C_Z]) = 0$, so the ratio $\rho(e) := (A_2(e) / A_1(e)) \bmod 3 \in \{+1, -1\}$ satisfies $\prod_{e \in Z} \rho(e) \equiv +1 \pmod 3$ for every chordless cycle $Z$ in $G$.
3. **Extension to all cycles and potentials:** Suppose for contradiction that some simple cycle $C'$ in $G$ satisfies $\prod_{e \in C'} \rho(e) = -1$, and choose $C'$ of minimum length. Since every chordless cycle has product $+1$, $C'$ must possess a chord $e^* = (u, v)$ splitting $C'$ into two edge-disjoint paths $P_1, P_2$ between $u$ and $v$, yielding two strictly shorter simple cycles $C_1 = P_1 \cup \{e^*\}$ and $C_2 = P_2 \cup \{e^*\}$. Since $\rho(e^*)^2 = 1$,
   $$\left(\prod_{e \in C_1} \rho(e)\right)\left(\prod_{e \in C_2} \rho(e)\right) = \rho(e^*)^2 \prod_{e \in C'} \rho(e) = -1,$$
   so at least one of $C_1, C_2$ is a strictly shorter simple cycle with $\rho$-product $-1$, contradicting minimality. Hence $\prod_{e \in C'} \rho(e) = +1$ for every cycle $C'$ in $G$. Choosing a spanning forest $F$ of $G$, setting $d_R(i_0) = 1$ at the root of each tree of $F$, and propagating $d(v) = d(u) \rho(uv)$ along edges of $F$ yields $D_R, D_C$ with entries in $\{+1, -1\}$ such that $(A_2)_{i,j} = d_R(i) (A_1)_{i,j} d_C(j)$ for all $(i, j) \in E$ (and trivially $0 = 0$ outside $E$). $\square$

*(Remark: Lemma 1 matches the classical ternary unique-representability theorem of Brylawski and Lucas 1976, proved here self-contained.)*

### 1.2 Membership of $\mathrm{ECLR}[\mathbb{F}_3]$ in $\mathrm{Mod}_3\mathbf{L}$

Given $M_1, M_2 \in \mathbb{F}_3^{m \times n}$, a deterministic logspace oracle machine with RST access to $\mathrm{Mod}_3\mathbf{L}$ executes:
1. Compute $r_1 = \mathrm{rank}_{\mathbb{F}_3}(M_1)$ and $r_2 = \mathrm{rank}_{\mathbb{F}_3}(M_2)$ in $\mathrm{Mod}_3\mathbf{L}$ (`[4]`). If $r_1 \neq r_2$, reject. If $r_1 = r_2 = 0$, accept (both represent the rank-$0$ matroid of loops).
2. Let $r = r_1 \ge 1$. For $s \in \{1, 2\}$, compute the lexicographically first column basis $B_s \subseteq [n]$ of $M_s$: column $j \in B_s$ iff $\mathrm{rank}_{\mathbb{F}_3}(M_s[:, 1..j]) > \mathrm{rank}_{\mathbb{F}_3}(M_s[:, 1..j-1])$. Check $B_1 = B_2 =: B$ (if $B_1 \neq B_2$, reject).
3. For $s \in \{1, 2\}$, compute the lexicographically first row basis $R_s \subseteq [m]$ of $M_s[:, B]$ (`|R_s| = r`). Then $Y_s := M_s[R_s, B] \in GL_r(\mathbb{F}_3)$ is invertible, and since $\mathrm{rank}_{\mathbb{F}_3}(M_s[R_s, :]) = r = \mathrm{rank}_{\mathbb{F}_3}(M_s)$, every row of $M_s$ is a linear combination of rows $R_s$; hence $M_s[R_s, :]$ represents the same matroid as $M_s$ (`TR09-009` Theorem 3.1), and multiplying on the left by $Y_s^{-1}$ brings $M_s[R_s, :]$ (after reordering columns to $B \sqcup ([n] \setminus B)$) to $[I_r \mid A_s]$ where each entry $(A_s)_{u, v}$ is computed in $\mathrm{Mod}_3\mathbf{L}$ via Cramer's rule $\det(Y_s^{(u \leftarrow M_s[R_s, v])}) / \det(Y_s) \pmod 3$.
4. Check $(A_1)_{u,v} = 0 \iff (A_2)_{u,v} = 0$ for all $(u, v) \in [r] \times [k]$ ($k = n - r$).
5. Build the signed double-cover graph $H$ on vertices $\{u^+, u^- : u \in [r]\} \cup \{v^+, v^- : v \in [k]\}$: for each $(u, v)$ with $(A_1)_{u, v} \neq 0$, add edges $(u^+, v^+), (u^-, v^-)$ if $(A_1)_{u,v} = (A_2)_{u,v}$, and $(u^+, v^-), (u^-, v^+)$ if $(A_1)_{u,v} \equiv -(A_2)_{u,v} \pmod 3$. By Lemma 1, $[I_r \mid A_1]$ and $[I_r \mid A_2]$ represent the same matroid iff no $u^+$ is reachable from $u^-$ in $H$ for any $u \in [r]$. By Reingold's theorem (`[16]` in `TR09-009`), this undirected $st$-connectivity check runs in $\mathbf{L}$.

Using RST oracle composition (`[8]`: $\mathrm{Mod}_3\mathbf{L}^{\mathrm{Mod}_3\mathbf{L}} = \mathrm{Mod}_3\mathbf{L}$), $\mathrm{ECLR}[\mathbb{F}_3] \in \mathrm{Mod}_3\mathbf{L} \subseteq \mathbf{NC}^2 \subseteq \mathbf{P}$.

### 1.3 $\mathrm{Mod}_3\mathbf{L}$-Hardness of $\mathrm{ECLR}[\mathbb{F}_3]$

Given $M \in \mathbb{F}_3^{n \times n}$, output $(M, I_n)$ in $\mathbf{L}$ (in fact $\mathbf{AC}^0$). Then $(M, I_n) \in \mathrm{ECLR}[\mathbb{F}_3]$ iff $M$ has rank $n$, i.e., $\det(M) \not\equiv 0 \pmod 3$. Since testing singularity over $\mathbb{F}_3$ is $\mathrm{Mod}_3\mathbf{L}$-complete (`[4]`) and $\mathrm{co}\text{-}\mathrm{Mod}_3\mathbf{L} = \mathrm{Mod}_3\mathbf{L}$, $\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-hard under logspace many-one reductions. Together with Section 1.2, $\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-complete.

---

## 2. Proof of Theorem 2: $\mathrm{ECLR}[\mathbb{Q}]$ Is $\mathbf{coNP}$-Complete

### 2.1 Membership in $\mathbf{coNP}$ and Logspace-Arithmetic Hypothesis

First note that $(\mathbb{Q}, +, \cdot, (\cdot)^{-1})$ in standard binary numerator/denominator encoding satisfies the $O(\log(|\alpha| + |\beta|))$-space arithmetic condition of `TR09-009` Open Problem (p. 3): integer addition, integer multiplication, and rational inversion $(p/q)^{-1} = q/p$ run in $\mathrm{TC}^0 \subseteq \mathrm{L}$ space.

To see $\mathrm{ECLR}[\mathbb{Q}] \in \mathbf{coNP}$: given $M_1, M_2 \in \mathbb{Q}^{m \times n}$, compute $r_1 = \mathrm{rank}_{\mathbb{Q}}(M_1)$ and $r_2 = \mathrm{rank}_{\mathbb{Q}}(M_2)$ in polynomial time via exact Gaussian elimination. If $r_1 \neq r_2$, then $(M_1, M_2) \notin \mathrm{ECLR}[\mathbb{Q}]$ (any basis of the higher-rank matrix has size $\max(r_1, r_2)$ and is dependent in the lower-rank matrix). If $r_1 = r_2 = 0$, both represent the rank-$0$ matroid (`YES`). If $r_1 = r_2 = r \ge 1$, then $(M_1, M_2) \notin \mathrm{ECLR}[\mathbb{Q}]$ iff there exists a column subset $S \subseteq [n]$ of size $r$ that is a basis in one matrix and dependent in the other (`TR09-009` Corollary 2.7), i.e., $\mathrm{rank}_{\mathbb{Q}}(M_1[:, S]) \neq \mathrm{rank}_{\mathbb{Q}}(M_2[:, S])$. Such a witness $S$ has bit-length $O(r \log n)$ and is verified deterministically in polynomial time. Thus $\mathrm{ECLR}[\mathbb{Q}] \in \mathbf{coNP}$.

### 2.2 Reduction from `FULL-SPARK(\mathbb{Q})`

Consider the problem `FULL-SPARK(\mathbb{Q})`: given an integer/rational matrix $A \in \mathbb{Q}^{r \times n}$ with $1 \le r \le n$, decide whether $\mathrm{rank}_{\mathbb{Q}}(A) = r$ and every $r \times r$ submatrix of $A$ is nonsingular (equivalently, $A$ has no singular $r \times r$ submatrix). By Khachiyan (1995, *J. Complexity* 11:138–153, Theorem 1), Chistov, Fournier, Gurvits, and Koiran (2003, *Found. Comput. Math.* 3(4):421–427, Proposition 4, `NULLDET`), and Tillmann and Pfetsch (2014, *IEEE Trans. Inform. Theory* 60(2):1248–1259 / `arXiv:1205.2081`, Corollary 4), `FULL-SPARK(\mathbb{Q})` is $\mathbf{coNP}$-complete.

Given an instance $A \in \mathbb{Q}^{r \times n}$ ($1 \le r \le n$), construct $M_1 := A$ and $M_2 := V_{r, n} \in \mathbb{Z}^{r \times n}$ where
$$(V_{r, n})_{i, j} := j^i \qquad (0 \le i \le r - 1,\; 1 \le j \le n).$$

- **Complexity of construction:** Every entry of $V_{r, n}$ is a positive integer at most $n^{r-1}$, with binary length $O(r \log n)$. Hence $V_{r, n}$ has bit-length $O(r^2 n \log n)$ and is computable in deterministic polynomial time (indeed in $\mathrm{TC}^0 \subseteq \mathrm{L}$ space, since integer powering $j^i$ for $i < r \le n$ fits in $O(r \log n)$ bits).
- **Correctness:** For every $r$-element column subset $S = \{j_1 < j_2 < \dots < j_r\} \subseteq \{1, \dots, n\}$, $V_{r, n}[:, S]$ is a square Vandermonde matrix with determinant
  $$\det(V_{r, n}[:, S]) = \prod_{1 \le a < b \le r} (j_b - j_a) \neq 0.$$
  Hence $\mathrm{rank}_{\mathbb{Q}}(V_{r, n}) = r$ and $V_{r, n}$ represents the uniform matroid $U_{r, n}$ over $\mathbb{Q}$. Therefore:
  $$(A, V_{r, n}) \in \mathrm{ECLR}[\mathbb{Q}] \iff \text{every } r \times r \text{ submatrix of } A \text{ is nonsingular} \iff A \in \mathrm{FULL\text{-}SPARK}(\mathbb{Q}).$$
  (Note that if $\mathrm{rank}_{\mathbb{Q}}(A) < r$, then every $r \times r$ minor of $A$ is zero, so both sides of the equivalence are false.)

Hence $\mathrm{ECLR}[\mathbb{Q}]$ is $\mathbf{coNP}$-complete. In particular, $\mathrm{ECLR}[\mathbb{Q}] \notin \mathbf{P}$ and $\mathrm{ECLR}[\mathbb{Q}] \notin \mathbf{NC}$ unless $\mathbf{P} = \mathbf{NP}$. $\blacksquare$
