# Refutation of Sun (2008) Conjecture 2.6 on Inverse Closure of SDR-Matrices

**Target:** Yidong Sun, *"The Star of David Rule"*, `arXiv:0805.1277v1` (2008-05-09) / *Linear Algebra Appl.* **429**(8–9):1954–1961 (2008), `doi:10.1016/j.laa.2008.05.027`, Section 2, **Conjecture 2.6** (L320–323, shared `[theorem]` counter L13–25).

**Outcome:** **FALSE** unconditionally for every $m \in \{3, 4, 5, \dots\} \cup \{\infty\}$.

---

## 1. Conventions and Index Notation

For an infinite lower-triangular matrix $\mathscr{X} = (X_{u,v})_{u \ge v \ge 0}$ (with the standard convention $X_{u,v} = 0$ for $v > u$), fix integers $p \ge 2$, $0 \le r \le p - 1$, and $n, k \ge 0$. Define the two index multisets of size $p + 1$ appearing in `Definition 1.1` (L100–111):
$$G_1 := \{(n+i,\; k+r-i) : 0 \le i \le r\}, \qquad G_2 := \{(n+p-i,\; k+r+i+1) : 0 \le i \le p-r-1\},$$
$$H_1 := \{(n+p-i,\; k+p-r+i) : 0 \le i \le r\}, \qquad H_2 := \{(n+i,\; k+p-r-i-1) : 0 \le i \le p-r-1\},$$
and set
$$\mathrm{LHS}_{p,r,n,k}(\mathscr{X}) := \prod_{(u,v)\in G_1\cup G_2} X_{u,v}, \qquad \mathrm{RHS}_{p,r,n,k}(\mathscr{X}) := \prod_{(u,v)\in H_1\cup H_2} X_{u,v}.$$
(Note that within each of $G_1, G_2, H_1, H_2$ the pairs have strictly distinct row coordinates, and rows in $G_1$ are $\le n+r < n+r+1 \le$ rows in $G_2$, while rows in $H_2$ are $\le n+p-r-1 < n+p-r \le$ rows in $H_1$; hence $G_1 \cup G_2$ and $H_1 \cup H_2$ are disjoint unions of sets of total size $p+1$.)

By `Definition 1.1`, $\mathscr{X} \in SDR_m$ means $\mathrm{LHS}_{p,r,n,k}(\mathscr{X}) = \mathrm{RHS}_{p,r,n,k}(\mathscr{X})$ for all $2 \le p \le m-1$, $0 \le r \le p-1$, and all valid $n, k \ge 0$ (both our positive proofs below hold for **all** $n, k \ge 0$ unconditionally, and our disproof witnesses have all $6$ entries strictly in the lower triangle $u \ge v \ge 0$). Also $\mathscr{X} \in SDR_\infty$ iff $\mathscr{X} \in SDR_m$ for all $m \ge 3$, so $SDR_\infty \subseteq \cdots \subseteq SDR_4 \subseteq SDR_3$.

---

## 2. Two Explicit Counterexamples

Define the infinite unit lower-triangular $\{0, 1\}$-matrix $\mathscr{M} = (M_{u,v})_{u \ge v \ge 0}$ by
$$M_{u,v} := \begin{cases} 1 & \text{if } u - v \in \{0, 1\} \text{ or } (u, v) = (3, 0), \\ 0 & \text{otherwise (including } v > u\text{)}. \end{cases}$$
Its leading $5 \times 5$ principal submatrix is
$$M_5 = \begin{pmatrix} 1 & 0 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 0 & 0 \\ 1 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 & 1 \end{pmatrix}.$$

Define also the block-diagonal infinite unit lower-triangular matrix $\mathscr{A} := M_5 \oplus \mathscr{P}$, where $\mathscr{P} = \bigl(\binom{u-5}{v-5}\bigr)_{u \ge v \ge 5}$ is the shifted Pascal triangle:
$$A_{u,v} := \begin{cases} M_{u,v} & \text{if } 0 \le v \le u \le 4, \\ \binom{u-5}{v-5} & \text{if } 5 \le v \le u, \\ 0 & \text{otherwise.} \end{cases}$$

*(Why we present both: $\mathscr{M}^{-1}$ has **every** lower-triangular entry nonzero; $\mathscr{A}$ additionally satisfies **infinitely many nonzero** Star of David identities for every $p \ge 2$ and every $0 \le r \le p-1$, eliminating any worry that a counterexample might rely on all Star-of-David products vanishing.)*

---

## 3. Theorem 1: $\mathscr{M} \in SDR_\infty$ and $\mathscr{A} \in SDR_\infty$

### Part (a): $\mathscr{M} \in SDR_\infty$

We show that $\mathrm{LHS}_{p,r,n,k}(\mathscr{M}) = 0 = \mathrm{RHS}_{p,r,n,k}(\mathscr{M})$ for all integers $p \ge 2$, $0 \le r \le p-1$, and $n, k \ge 0$.

1. **Proof that $\mathrm{LHS}_{p,r,n,k}(\mathscr{M}) = 0$.** Assume for contradiction that $M_{u,v} = 1$ for every $(u, v) \in G_1 \cup G_2$.
   - For $(u, v) = (n+p-i, k+r+i+1) \in G_2$ ($0 \le i \le p-r-1$), we have $v \ge k+r+1 \ge 1$, so $(3, 0) \notin G_2$ and hence $u - v \in \{0, 1\}$. As $i$ varies, $u - v = (n - k + p - r - 1) - 2i$ steps by $-2$. If $|G_2| = p - r \ge 2$, then $i = 0$ and $i = 1$ give two integers differing by $2$ in $\{0, 1\}$, impossible.
   - Therefore $p - r = 1$, i.e., $r = p - 1 \ge 1$, so $|G_1| = r + 1 = p \ge 2$.
   - For $(u, v) = (n+i, k+r-i) \in G_1$ ($0 \le i \le r$), the differences $u - v = (n - k - r) + 2i$ form a strictly increasing arithmetic progression of step $2$ and length $p \ge 2$ contained in $\{0, 1, 3\}$ (since $M_{u,v} = 1$). The only subset of $\{0, 1, 3\}$ of size at least $2$ forming an arithmetic progression of common difference $2$ is $\{1, 3\}$.
   - Hence $p = 2$, $r = 1$, the $i = 0$ element has $u - v = 1$, and the $i = 1$ element $(n+1, k)$ has $u - v = 3$, forcing $(n+1, k) = (3, 0)$, i.e., $(n, k) = (2, 0)$.
   - For $(p, r, n, k) = (2, 1, 2, 0)$, the element of $G_2$ ($i = 0$) is $(n+p, k+r+1) = (4, 2)$, which has $4 - 2 = 2$ and $(4, 2) \neq (3, 0)$, so $M_{4,2} = 0$, a contradiction.

2. **Proof that $\mathrm{RHS}_{p,r,n,k}(\mathscr{M}) = 0$.** Assume for contradiction that $M_{u,v} = 1$ for every $(u, v) \in H_1 \cup H_2$.
   - For $(u, v) = (n+p-i, k+p-r+i) \in H_1$ ($0 \le i \le r$), we have $v \ge k+p-r \ge 1$, so $(3, 0) \notin H_1$ and hence $u - v \in \{0, 1\}$. As $i$ varies, $u - v = (n - k + r) - 2i$ steps by $-2$. If $|H_1| = r + 1 \ge 2$, then $i = 0$ and $i = 1$ give two integers differing by $2$ in $\{0, 1\}$, impossible.
   - Therefore $r = 0$, so $|H_2| = p - r = p \ge 2$.
   - For $(u, v) = (n+i, k+p-1-i) \in H_2$ ($0 \le i \le p-1$), the differences $u - v = (n - k - p + 1) + 2i$ form a step-$2$ arithmetic progression of length $p \ge 2$ contained in $\{0, 1, 3\}$, forcing $p = 2$ and $\{u - v\} = \{1, 3\}$. Thus the $i = 1$ element $(n+1, k)$ must equal $(3, 0)$, so $(n, k) = (2, 0)$.
   - For $(p, r, n, k) = (2, 0, 2, 0)$, the element of $H_1$ ($i = 0$) is $(n+p, k+p-r) = (4, 2)$, where $M_{4,2} = 0$, a contradiction.

Thus $\mathrm{LHS}_{p,r,n,k}(\mathscr{M}) = 0 = \mathrm{RHS}_{p,r,n,k}(\mathscr{M})$ for all $p \ge 2$, $0 \le r \le p-1$, and $n, k \ge 0$. Therefore $\mathscr{M} \in SDR_\infty$. $\square$

### Part (b): $\mathscr{A} = M_5 \oplus \mathscr{P} \in SDR_\infty$

Fix any $p \ge 2$, $0 \le r \le p-1$, and $n, k \ge 0$. Notice that every $(u, v) \in G_1 \cup G_2 \cup H_1 \cup H_2$ satisfies $u \ge n$ and $v \ge k$.

- **Case 1: $n \ge 5$ and $k \ge 5$.** Then all $2(p+1)$ indices lie in the region $u, v \ge 5$, so $A_{u,v} = P_{u-5, v-5}$ (with $P_{a,b} = \binom{a}{b}$ for $a \ge b \ge 0$ and $0$ for $b > a$). Since $\mathscr{P} \in SDR_\infty$ (`Example 2.4` of `0805.1277v1`),
  $$\mathrm{LHS}_{p,r,n,k}(\mathscr{A}) = \mathrm{LHS}_{p,r,n-5,k-5}(\mathscr{P}) = \mathrm{RHS}_{p,r,n-5,k-5}(\mathscr{P}) = \mathrm{RHS}_{p,r,n,k}(\mathscr{A}).$$
  *(Moreover, for every $p \ge 2$ and $0 \le r \le p-1$, taking any $k \ge 5$ and any $n \ge k + p$ places all $2(p+1)$ entries in $5 \le v \le u$, so both sides are strictly positive integers; hence $\mathscr{A}$ obeys infinitely many nonzero Star of David identities for every $(p, r)$.)*

- **Case 2: $\min(n, k) \le 4$.** We prove both $\mathrm{LHS}_{p,r,n,k}(\mathscr{A}) = 0$ and $\mathrm{RHS}_{p,r,n,k}(\mathscr{A}) = 0$.

  - *For $\mathrm{LHS}_{p,r,n,k}(\mathscr{A})$:* Suppose for contradiction that $A_{u,v} \neq 0$ for all $(u, v) \in G_1 \cup G_2$. Thus every $(u, v) \in G_1 \cup G_2$ satisfies either $0 \le v \le u \le 4$ (block $M_5$) or $5 \le v \le u$ (block $\mathscr{P}$). Consider $(n, k+r) \in G_1$ ($i=0$) and $(n+r, k) \in G_1$ ($i=r$):
    - If $n \le 4$, then $(n, k+r)$ cannot lie in $\mathscr{P}$, so it lies in $M_5$, giving $k + r \le 4$ and thus $k \le 4$.
    - If $k \le 4$, then $(n+r, k)$ cannot lie in $\mathscr{P}$, so it lies in $M_5$, giving $n + r \le 4$ and thus $n \le 4$.
    Hence **both** $n + r \le 4$ and $k + r \le 4$ hold, so every $(n+i, k+r-i) \in G_1$ satisfies $u \le 4$ and $v \le 4$ and therefore lies in $M_5$.
    If every element of $G_2$ also lies in $M_5$, then $A_{u,v} = M_{u,v}$ for all $(u, v) \in G_1 \cup G_2$, so $\mathrm{LHS}_{p,r,n,k}(\mathscr{A}) = \mathrm{LHS}_{p,r,n,k}(\mathscr{M}) = 0$ by Part (a), a contradiction.
    Otherwise, some $(n+p-i, k+r+i+1) \in G_2$ lies in $\mathscr{P}$, so $n + p \ge n + p - i \ge 5$. Since the $i = 0$ element $(n+p, k+r+1) \in G_2$ has row $n + p \ge 5$, it cannot lie in $M_5$, so it lies in $\mathscr{P}$ and satisfies $k + r + 1 \ge 5$. Combined with $k + r \le 4$, this forces $k + r = 4$.
    Now consider the $i = p - r - 1$ element $(n+r+1, k+p) \in G_2$. Its column satisfies $k + p \ge k + r + 1 = 5$, so it cannot lie in $M_5$; it must lie in $\mathscr{P}$ and satisfy $n + r + 1 \ge k + p$.
    - If $r \le p - 2$, then $k + p \ge k + r + 2 = 6 > 5 \ge n + r + 1$, contradiction.
    - If $r = p - 1$, then $n + r + 1 \ge k + p = k + r + 1 = 5$ combined with $n + r \le 4$ gives $n + r = 4$, hence $n = 4 - r = 5 - p$. Because $p \ge 2$, the $i = 0$ element $(n, k+r) = (5 - p, 4) \in G_1$ satisfies $5 - p \le 3 < 4$, so $A_{5-p, 4} = 0$, contradiction.

  - *For $\mathrm{RHS}_{p,r,n,k}(\mathscr{A})$:* Suppose for contradiction that $A_{u,v} \neq 0$ for all $(u, v) \in H_1 \cup H_2$. Consider $(n, k+p-r-1) \in H_2$ ($i=0$) and $(n+p-r-1, k) \in H_2$ ($i=p-r-1$):
    - If $n \le 4$, then $(n, k+p-r-1)$ lies in $M_5$, so $k + p - r - 1 \le 4$ and thus $k \le 4$.
    - If $k \le 4$, then $(n+p-r-1, k)$ lies in $M_5$, so $n + p - r - 1 \le 4$ and thus $n \le 4$.
    Hence **both** $n + p - r - 1 \le 4$ and $k + p - r - 1 \le 4$, so all of $H_2$ lies in $M_5$.
    If all of $H_1$ also lies in $M_5$, then $\mathrm{RHS}_{p,r,n,k}(\mathscr{A}) = \mathrm{RHS}_{p,r,n,k}(\mathscr{M}) = 0$ by Part (a), contradiction.
    Otherwise, some element of $H_1$ lies in $\mathscr{P}$, so $n + p \ge 5$, forcing the $i = 0$ element $(n+p, k+p-r) \in H_1$ to lie in $\mathscr{P}$, whence $k + p - r \ge 5$. Combined with $k + p - r - 1 \le 4$, this gives $k + p - r = 5$.
    Now consider the $i = r$ element $(n+p-r, k+p) \in H_1$. Its column satisfies $k + p \ge k + p - r = 5$, so it must lie in $\mathscr{P}$ and satisfy $n + p - r \ge k + p$.
    - If $r \ge 1$, then $k + p \ge k + p - r + 1 = 6 > 5 \ge n + p - r$, contradiction.
    - If $r = 0$, then $n + p \ge k + p = 5$ combined with $n + p - 1 \le 4$ gives $n + p = 5$, hence $n = 5 - p$. Because $p \ge 2$, the $i = 0$ element $(n, k+p-1) = (5 - p, 4) \in H_2$ satisfies $5 - p \le 3 < 4$, so $A_{5-p, 4} = 0$, contradiction.

Therefore $\mathrm{LHS}_{p,r,n,k}(\mathscr{A}) = \mathrm{RHS}_{p,r,n,k}(\mathscr{A})$ for all $p \ge 2$, $0 \le r \le p-1$, and $n, k \ge 0$, so $\mathscr{A} \in SDR_\infty$. $\square$

---

## 4. Theorem 2: Explicit Inverses and Failure of $SDR_3$ (Hence All $SDR_m$)

Since $\mathscr{M}$ and $\mathscr{A}$ are unit lower-triangular integer matrices ($M_{u,u} = A_{u,u} = 1$ for all $u \ge 0$), both possess unique two-sided inverses in the ring of infinite lower-triangular integer (hence rational, real, and complex) matrices.

Define the infinite lower-triangular matrix $\mathscr{B} = (B_{u,v})_{u \ge v \ge 0}$ by
$$B_{u,v} := \begin{cases} (-1)^{u-v} & \text{if } u \ge v \ge 1, \\ 1 & \text{if } (u, v) \in \{(0, 0), (2, 0)\}, \\ -1 & \text{if } (u, v) = (1, 0), \\ 2(-1)^u & \text{if } u \ge 3 \text{ and } v = 0, \\ 0 & \text{if } v > u. \end{cases}$$
Every lower-triangular entry of $\mathscr{B}$ is nonzero ($\in \{-2, -1, 1, 2\}$).

**Verification that $\mathscr{M}\mathscr{B} = \mathscr{B}\mathscr{M} = I$:**
- For $(\mathscr{M}\mathscr{B})_{u,v}$ ($u \ge v \ge 0$):
  - If $v \ge 1$: $M_{3,0}$ is never multiplied with a nonzero entry of column $v$ since $B_{0,v} = 0$, so $(\mathscr{M}\mathscr{B})_{u,v} = B_{u,v} + B_{u-1,v}$ (with $B_{v-1,v} = 0$), which equals $1$ if $u = v$ and $(-1)^{u-v} + (-1)^{u-1-v} = 0$ if $u > v$.
  - If $v = 0$: $(\mathscr{M}\mathscr{B})_{0,0} = B_{0,0} = 1$; $(\mathscr{M}\mathscr{B})_{1,0} = B_{1,0} + B_{0,0} = -1 + 1 = 0$; $(\mathscr{M}\mathscr{B})_{2,0} = B_{2,0} + B_{1,0} = 1 - 1 = 0$; $(\mathscr{M}\mathscr{B})_{3,0} = B_{3,0} + B_{2,0} + B_{0,0} = -2 + 1 + 1 = 0$; and for $u \ge 4$, $(\mathscr{M}\mathscr{B})_{u,0} = B_{u,0} + B_{u-1,0} = 2(-1)^u + 2(-1)^{u-1} = 0$.
- For $(\mathscr{B}\mathscr{M})_{u,v}$ ($u \ge v \ge 0$):
  - If $v \ge 1$: column $v$ of $\mathscr{M}$ has ones precisely at rows $v$ and $v+1$, so $(\mathscr{B}\mathscr{M})_{u,v} = B_{u,v} + B_{u,v+1}$ (with $B_{u,u+1} = 0$), which equals $1$ if $u = v$ and $(-1)^{u-v} + (-1)^{u-v-1} = 0$ if $u > v$.
  - If $v = 0$: column $0$ of $\mathscr{M}$ has ones precisely at rows $0, 1, 3$. Thus $(\mathscr{B}\mathscr{M})_{0,0} = B_{0,0} = 1$; $(\mathscr{B}\mathscr{M})_{1,0} = B_{1,0} + B_{1,1} = -1 + 1 = 0$; $(\mathscr{B}\mathscr{M})_{2,0} = B_{2,0} + B_{2,1} = 1 - 1 = 0$; and for $u \ge 3$, $(\mathscr{B}\mathscr{M})_{u,0} = B_{u,0} + B_{u,1} + B_{u,3} = 2(-1)^u + (-1)^{u-1} + (-1)^{u-3} = 2(-1)^u - (-1)^u - (-1)^u = 0$.

Therefore $\mathscr{M}^{-1} = \mathscr{B}$. Similarly, $\mathscr{A}^{-1} = B_5 \oplus \mathscr{P}^{-1}$, where $B_5 = (B_{u,v})_{0 \le u,v \le 4}$ is the leading $5 \times 5$ principal submatrix of $\mathscr{B}$ and $(\mathscr{P}^{-1})_{u,v} = (-1)^{u-v}\binom{u-5}{v-5}$ for $u \ge v \ge 5$ (standard binomial inversion).

**Failure of `Definition 1.1` at $(p, r, n, k) = (2, 0, 2, 0)$:**
For both $\mathscr{X} = \mathscr{M}^{-1} = \mathscr{B}$ and $\mathscr{X} = \mathscr{A}^{-1} = B_5 \oplus \mathscr{P}^{-1}$, all $6$ indices lie in $\{0, 1, 2, 3, 4\}$ with $u \ge v \ge 0$, and all $6$ entries agree with $B_5$:
- $G_1 \cup G_2 = \{(2, 0)\} \cup \{(4, 1), (3, 2)\}$,
- $H_1 \cup H_2 = \{(4, 2)\} \cup \{(2, 1), (3, 0)\}$.

Evaluating:
$$\mathrm{LHS}_{2,0,2,0}(\mathscr{X}) = B_{2,0}\, B_{4,1}\, B_{3,2} = (1)(-1)(-1) = 1,$$
$$\mathrm{RHS}_{2,0,2,0}(\mathscr{X}) = B_{4,2}\, B_{2,1}\, B_{3,0} = (1)(-1)(-2) = 2.$$
Since $1 \neq 2$, neither $\mathscr{M}^{-1}$ nor $\mathscr{A}^{-1}$ belongs to $SDR_3$. (Evaluating $(p, r, n, k) = (2, 1, 2, 0)$ swaps the two sides and gives $2 \neq 1$.) Since $SDR_m \subseteq SDR_3$ for all $m \ge 3$ and $SDR_\infty \subseteq SDR_3$, neither inverse lies in $SDR_m$ for any $m \in \{3, 4, 5, \dots\} \cup \{\infty\}$.

Combining Theorems 1 and 2, **Conjecture 2.6 of `arXiv:0805.1277v1` is FALSE for every $m \in \{3, 4, 5, \dots\} \cup \{\infty\}$.** $\square$

---

## 5. Complementary Positive Characterization (Why Zero Entries Are Exact)

**Proposition.** *Let $\mathscr{X} = (X_{u,v})_{u \ge v \ge 0}$ be an infinite lower-triangular matrix over any field $\mathbb{K}$ such that $X_{u,v} \neq 0$ for all $u \ge v \ge 0$. If $\mathscr{X} \in SDR_3$, then there exist sequences $(a_k)_{k\ge 0}$, $(b_d)_{d\ge 0}$, $(c_n)_{n\ge 0}$ in $\mathbb{K}^\times$ with $b_0 = 1$ such that $X_{n,k} = a_k b_{n-k} c_n$ for all $n \ge k \ge 0$. Consequently, $\mathscr{X} \in SDR_\infty$ and $\mathscr{X}^{-1} \in SDR_\infty$.*

*Proof.* Set $Q_{r,c} := X_{r+1,c} / X_{r,c} \in \mathbb{K}^\times$ for all $r \ge c \ge 0$. For any integers $n > k \ge 0$, all $6$ entries in `Definition 1.1` at $(p, r, n, k) = (2, 1, n, k)$ satisfy $u \ge v \ge 0$ (in particular $n + 1 \ge k + 2$ because $n \ge k + 1$), giving
$$X_{n,k+1}\, X_{n+1,k}\, X_{n+2,k+2} = X_{n+2,k+1}\, X_{n+1,k+2}\, X_{n,k}.$$
Dividing both sides by $X_{n,k}\, X_{n,k+1}\, X_{n+1,k+2} \neq 0$ and rewriting $\frac{X_{n+2,k+1}}{X_{n,k+1}} = \frac{X_{n+1,k+1}}{X_{n,k+1}}\cdot\frac{X_{n+2,k+1}}{X_{n+1,k+1}}$ gives
$$Q_{n,k}\, Q_{n+1,k+2} = Q_{n,k+1}\, Q_{n+1,k+1}, \qquad \text{i.e.,} \qquad \frac{Q_{n,k}}{Q_{n,k+1}} = \frac{Q_{n+1,k+1}}{Q_{n+1,k+2}}.$$
Hence for every integer $d \ge 1$, the ratio $\alpha_d := Q_{n,n-d} / Q_{n,n-d+1} \in \mathbb{K}^\times$ is independent of $n \ge d$. Telescoping over $j = 1, \dots, r - c$ yields $Q_{r,c} = Q_{r,r}\prod_{j=1}^{r-c}\alpha_j$ for all $r \ge c \ge 0$ (empty product $= 1$). Telescoping over $r = k, \dots, n - 1$ yields
$$X_{n,k} = X_{k,k} \prod_{r=k}^{n-1} Q_{r,k} = X_{k,k}\left(\prod_{r=k}^{n-1} Q_{r,r}\right)\left(\prod_{t=0}^{n-k-1}\prod_{j=1}^t \alpha_j\right) = a_k\, b_{n-k}\, c_n,$$
where $c_m := \prod_{r=0}^{m-1} Q_{r,r}$, $a_m := X_{m,m}/c_m$, and $b_m := \prod_{j=1}^{m-1}\alpha_j^{m-j}$ (with $b_0 = b_1 = 1$, all nonzero). By `Theorem 2.5` (`\label{theo 0}`) of `0805.1277v1`, $\mathscr{X} \in SDR_\infty$ and $\mathscr{X}^{-1} \in SDR_\infty$. $\square$

---

## 6. Non-Claims

- We do not claim Conjecture 2.6 fails if the unstated extra hypothesis $A_{n,k} \neq 0$ for all $n \ge k \ge 0$ is added; indeed, the Proposition in §5 proves it holds under that hypothesis.
- Note in passing that the same matrices $\mathscr{M}$ and $\mathscr{A}$ also yield counterexamples to `Conjecture 2.15` (L523–526, $\mathscr{A}_{[j]} \in SDR_\infty$) at $j = 2$, $(p, r, n, k) = (2, 0, 1, 0)$ ($0 \neq -1$); we do not merge `Conjecture 2.15` into the scope of this target.
- This proof is verified programmatically in `verify.py` (pure stdlib, exact integer and rational (`Fraction`) arithmetic, zero floats) and audited internally, not peer-reviewed or Lean 4 formalized.
