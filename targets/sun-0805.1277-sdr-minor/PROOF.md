# Refutation of Sun (2008) Conjecture 2.15 on Determinantal-Minor Closure of $SDR_\infty$

**Target:** Yidong Sun, *"The Star of David Rule"*, `arXiv:0805.1277v1` (2008-05-09) / *Linear Algebra Appl.* **429**(8–9):1954–1961 (2008), `doi:10.1016/j.laa.2008.05.027`, Section 2, **Conjecture 2.15** (L523–526, shared `[theorem]` counter L13–25).

**Outcome:** **FALSE** unconditionally (already at $j = 2$, failing $SDR_3$ and hence $SDR_\infty$).

---

## 1. Conventions and Index Notation

For an infinite lower-triangular matrix $\mathscr{X} = (X_{u,v})_{u \ge v \ge 0}$ (with $X_{u,v} = 0$ for $v > u$), fix integers $p \ge 2$, $0 \le r \le p - 1$, and $n, k \ge 0$. Set
$$G_1 := \{(n+i,\; k+r-i) : 0 \le i \le r\}, \qquad G_2 := \{(n+p-i,\; k+r+i+1) : 0 \le i \le p-r-1\},$$
$$H_1 := \{(n+p-i,\; k+p-r+i) : 0 \le i \le r\}, \qquad H_2 := \{(n+i,\; k+p-r-i-1) : 0 \le i \le p-r-1\},$$
$$\mathrm{LHS}_{p,r,n,k}(\mathscr{X}) := \prod_{(u,v)\in G_1\cup G_2} X_{u,v}, \qquad \mathrm{RHS}_{p,r,n,k}(\mathscr{X}) := \prod_{(u,v)\in H_1\cup H_2} X_{u,v}.$$
Each of $G_1 \cup G_2$ and $H_1 \cup H_2$ is a disjoint union of sets of total size $p + 1$ (rows strictly increase across $G_1 < G_2$ and $H_2 < H_1$, and are distinct within each set). By `Definition 1.1` (L100–111), $\mathscr{X} \in SDR_m$ iff $\mathrm{LHS}_{p,r,n,k}(\mathscr{X}) = \mathrm{RHS}_{p,r,n,k}(\mathscr{X})$ for all $2 \le p \le m-1$, $0 \le r \le p-1$, and all valid $n, k \ge 0$, and $\mathscr{X} \in SDR_\infty$ iff $\mathscr{X} \in SDR_m$ for all $m \ge 3$ (so $SDR_\infty \subseteq SDR_3$).

By `Definition 2.12` (L463–475), for $j = 2$, the matrix $\mathscr{X}_{[2]} = (X_{u,v}^{[2]})_{u \ge v \ge 0}$ is lower triangular (for $v > u$, the first row of $\begin{pmatrix} X_{u,v} & X_{u,v+1} \\ X_{u+1,v} & X_{u+1,v+1} \end{pmatrix}$ is identically zero, so $X_{u,v}^{[2]} = 0$) with entries
$$X_{u,v}^{[2]} = \det\begin{pmatrix} X_{u,v} & X_{u,v+1} \\ X_{u+1,v} & X_{u+1,v+1} \end{pmatrix} = X_{u,v} X_{u+1,v+1} - X_{u,v+1} X_{u+1,v}.$$

---

## 2. Two Explicit Counterexamples in $SDR_\infty$

Define $\mathscr{M} = (M_{u,v})_{u \ge v \ge 0}$ and $\mathscr{A} = M_5 \oplus \mathscr{P} = (A_{u,v})_{u \ge v \ge 0}$ by
$$M_{u,v} := \begin{cases} 1 & \text{if } u - v \in \{0, 1\} \text{ or } (u, v) = (3, 0), \\ 0 & \text{otherwise (including } v > u\text{)}, \end{cases} \qquad A_{u,v} := \begin{cases} M_{u,v} & \text{if } 0 \le v \le u \le 4, \\ \binom{u-5}{v-5} & \text{if } 5 \le v \le u, \\ 0 & \text{otherwise.} \end{cases}$$
The leading $5 \times 5$ principal submatrix of both $\mathscr{M}$ and $\mathscr{A}$ is
$$M_5 = \begin{pmatrix} 1 & 0 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 0 & 0 \\ 1 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 & 1 \end{pmatrix}.$$

---

## 3. Theorem 1: $\mathscr{M} \in SDR_\infty$ and $\mathscr{A} \in SDR_\infty$

*(Self-contained proof so this target stands alone.)*

### Part (a): $\mathscr{M} \in SDR_\infty$

Fix any $p \ge 2$, $0 \le r \le p - 1$, and $n, k \ge 0$.
1. Suppose for contradiction that $M_{u,v} = 1$ for all $(u, v) \in G_1 \cup G_2$. Every $(u, v) = (n+p-i, k+r+i+1) \in G_2$ has column $v \ge k+r+1 \ge 1$, so $(3, 0) \notin G_2$ and hence $u - v \in \{0, 1\}$. Since $u - v = (n - k + p - r - 1) - 2i$ steps by $-2$, $|G_2| = p - r \ge 2$ is impossible; thus $r = p - 1 \ge 1$ and $|G_1| = p \ge 2$. On $G_1$, $u - v = (n - k - r) + 2i$ forms a step-$2$ arithmetic progression of length $p \ge 2$ inside $\{0, 1, 3\}$, forcing $p = 2$, $r = 1$, $\{u - v\} = \{1, 3\}$, and hence $(n+1, k) = (3, 0)$, i.e., $(n, k) = (2, 0)$. Then the $i = 0$ element of $G_2$ is $(4, 2)$, where $M_{4,2} = 0$, a contradiction. Thus $\mathrm{LHS}_{p,r,n,k}(\mathscr{M}) = 0$.
2. Suppose for contradiction that $M_{u,v} = 1$ for all $(u, v) \in H_1 \cup H_2$. Every $(u, v) = (n+p-i, k+p-r+i) \in H_1$ has column $v \ge k+p-r \ge 1$, so $(3, 0) \notin H_1$ and $u - v \in \{0, 1\}$. Since $u - v = (n - k + r) - 2i$ steps by $-2$, $|H_1| = r + 1 \ge 2$ is impossible; thus $r = 0$ and $|H_2| = p \ge 2$. On $H_2$, $u - v = (n - k - p + 1) + 2i$ forms a step-$2$ arithmetic progression of length $p \ge 2$ inside $\{0, 1, 3\}$, forcing $p = 2$, $(n+1, k) = (3, 0)$, i.e., $(n, k) = (2, 0)$. Then the $i = 0$ element of $H_1$ is $(4, 2)$, where $M_{4,2} = 0$, a contradiction. Thus $\mathrm{RHS}_{p,r,n,k}(\mathscr{M}) = 0$.

Therefore $\mathrm{LHS}_{p,r,n,k}(\mathscr{M}) = 0 = \mathrm{RHS}_{p,r,n,k}(\mathscr{M})$ for all $p \ge 2$, $0 \le r \le p - 1$, $n, k \ge 0$, so $\mathscr{M} \in SDR_\infty$. $\square$

### Part (b): $\mathscr{A} = M_5 \oplus \mathscr{P} \in SDR_\infty$

Fix any $p \ge 2$, $0 \le r \le p - 1$, and $n, k \ge 0$. Every $(u, v) \in G_1 \cup G_2 \cup H_1 \cup H_2$ satisfies $u \ge n$ and $v \ge k$.
- If $n \ge 5$ and $k \ge 5$, all $2(p+1)$ indices satisfy $u, v \ge 5$, where $A_{u,v} = P_{u-5, v-5}$; since $\mathscr{P} \in SDR_\infty$ (`Example 2.4` of `0805.1277v1`), $\mathrm{LHS}_{p,r,n,k}(\mathscr{A}) = \mathrm{RHS}_{p,r,n,k}(\mathscr{A})$. *(Taking any $k \ge 5$ and $n \ge k + p$ places all $2(p+1)$ entries in $5 \le v \le u$, so $\mathscr{A}$ satisfies infinitely many strictly positive Star of David identities for every $(p, r)$.)*
- If $\min(n, k) \le 4$:
  - Suppose $\mathrm{LHS}_{p,r,n,k}(\mathscr{A}) \neq 0$, so every $(u, v) \in G_1 \cup G_2$ lies in $M_5$ ($0 \le v \le u \le 4$) or $\mathscr{P}$ ($5 \le v \le u$). Checking $(n, k+r) \in G_1$ ($i=0$) and $(n+r, k) \in G_1$ ($i=r$) shows that $n \le 4 \implies k+r \le 4$ (hence $k \le 4$) and $k \le 4 \implies n+r \le 4$ (hence $n \le 4$). Thus both $n+r \le 4$ and $k+r \le 4$, so all of $G_1$ lies in $M_5$. If all of $G_2$ also lies in $M_5$, then $\mathrm{LHS}_{p,r,n,k}(\mathscr{A}) = \mathrm{LHS}_{p,r,n,k}(\mathscr{M}) = 0$ by Part (a), contradiction. Otherwise some element of $G_2$ lies in $\mathscr{P}$, giving $n+p \ge 5$; hence $(n+p, k+r+1) \in G_2$ ($i=0$) lies in $\mathscr{P}$, giving $k+r+1 \ge 5$ and thus $k+r = 4$. Then $(n+r+1, k+p) \in G_2$ ($i=p-r-1$) has column $k+p \ge k+r+1 = 5$, so it lies in $\mathscr{P}$ and satisfies $n+r+1 \ge k+p$. If $r \le p-2$, then $k+p \ge k+r+2 = 6 > 5 \ge n+r+1$, contradiction; if $r = p-1$, then $n+r+1 \ge 5$ with $n+r \le 4$ yields $n = 4-r = 5-p \le 3 < 4 = k+r$, so $(n, k+r) = (5-p, 4) \in G_1$ lies strictly above the diagonal ($A_{5-p,4} = 0$), contradiction.
  - Symmetrically, suppose $\mathrm{RHS}_{p,r,n,k}(\mathscr{A}) \neq 0$. Checking $(n, k+p-r-1) \in H_2$ ($i=0$) and $(n+p-r-1, k) \in H_2$ ($i=p-r-1$) yields both $n+p-r-1 \le 4$ and $k+p-r-1 \le 4$, so all of $H_2$ lies in $M_5$. If all of $H_1$ also lies in $M_5$, Part (a) gives a contradiction. Otherwise some element of $H_1$ lies in $\mathscr{P}$, giving $n+p \ge 5$, so $(n+p, k+p-r) \in H_1$ ($i=0$) lies in $\mathscr{P}$, forcing $k+p-r = 5$. Then $(n+p-r, k+p) \in H_1$ ($i=r$) has column $k+p \ge 5$, so $n+p-r \ge k+p$. If $r \ge 1$, then $k+p \ge 6 > 5 \ge n+p-r$, contradiction; if $r = 0$, then $n+p = 5$, so $n = 5-p \le 3 < 4 = k+p-1$, and $(n, k+p-1) = (5-p, 4) \in H_2$ gives $A_{5-p,4} = 0$, contradiction.

Therefore $\mathscr{A} \in SDR_\infty$. $\square$

---

## 4. Theorem 2: Failure of $\mathscr{M}_{[2]}$ and $\mathscr{A}_{[2]}$ in $SDR_3$ (Hence $SDR_\infty$)

For $\mathscr{X} \in \{\mathscr{M}, \mathscr{A}\}$ and any $(u, v)$ with $0 \le v \le u \le 3$, all four entries of the $2 \times 2$ determinant defining $X_{u,v}^{[2]}$ lie in the leading $5 \times 5$ submatrix $M_5$ (since $u + 1 \le 4$ and $v + 1 \le 4$), where $\mathscr{M}$ and $\mathscr{A}$ coincide. Computing the six required entries directly from $M_5$:
- $X_{1,0}^{[2]} = \det\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} = 1$,
- $X_{1,1}^{[2]} = \det\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix} = 1$,
- $X_{2,0}^{[2]} = \det\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = -1$,
- $X_{2,2}^{[2]} = \det\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix} = 1$,
- $X_{3,1}^{[2]} = \det\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} = 0$,
- $X_{3,2}^{[2]} = \det\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} = 1$.

Now evaluate `Definition 1.1` on $\mathscr{X}_{[2]}$ at $(p, r, n, k) = (2, 0, 1, 0)$ (all six indices lie strictly in the lower triangle $0 \le v \le u \le 3$):
- $G_1 \cup G_2 = \{(1, 0)\} \cup \{(3, 1), (2, 2)\}$,
- $H_1 \cup H_2 = \{(3, 2)\} \cup \{(1, 1), (2, 0)\}$.

Hence
$$\mathrm{LHS}_{2,0,1,0}(\mathscr{X}_{[2]}) = X_{1,0}^{[2]}\, X_{3,1}^{[2]}\, X_{2,2}^{[2]} = (1)(0)(1) = 0,$$
$$\mathrm{RHS}_{2,0,1,0}(\mathscr{X}_{[2]}) = X_{3,2}^{[2]}\, X_{1,1}^{[2]}\, X_{2,0}^{[2]} = (1)(1)(-1) = -1.$$
Since $0 \neq -1$ (and at $(p, r, n, k) = (2, 1, 1, 0)$ the two sides swap, giving $-1 \neq 0$), neither $\mathscr{M}_{[2]}$ nor $\mathscr{A}_{[2]}$ belongs to $SDR_3$, and therefore neither belongs to $SDR_\infty$ (nor to any $SDR_m$ for $m \ge 3$).

Combining Theorems 1 and 2, **Conjecture 2.15 of `arXiv:0805.1277v1` is FALSE** (already at $j = 2$). $\square$

---

## 5. Complementary Positive Characterization

**Proposition.** *Let $\mathscr{X} = (X_{u,v})_{u \ge v \ge 0}$ be an infinite lower-triangular matrix over any field $\mathbb{K}$ such that $X_{u,v} \neq 0$ for all $u \ge v \ge 0$. If $\mathscr{X} \in SDR_3$, then $X_{n,k} = a_k b_{n-k} c_n$ for sequences $(a_k), (b_d), (c_n)$ in $\mathbb{K}^\times$ with $b_0 = 1$. Consequently, $\mathscr{X}_{[j]} \in SDR_\infty$ for every integer $j \ge 1$.*

*Proof.* Set $Q_{r,c} := X_{r+1,c} / X_{r,c} \in \mathbb{K}^\times$ for all $r \ge c \ge 0$. For any $n > k \ge 0$, `Definition 1.1` at $(p, r, n, k) = (2, 1, n, k)$ (all $6$ indices satisfy $u \ge v \ge 0$, since $n + 1 \ge k + 2$) gives
$$X_{n,k+1}\, X_{n+1,k}\, X_{n+2,k+2} = X_{n+2,k+1}\, X_{n+1,k+2}\, X_{n,k}.$$
Dividing by $X_{n,k}\, X_{n,k+1}\, X_{n+1,k+2} \neq 0$ and inserting $X_{n+1,k+1}/X_{n+1,k+1}$ on the right yields $Q_{n,k}/Q_{n,k+1} = Q_{n+1,k+1}/Q_{n+1,k+2}$. Thus $\alpha_d := Q_{n,n-d}/Q_{n,n-d+1} \in \mathbb{K}^\times$ is independent of $n \ge d$ for every $d \ge 1$. Telescoping gives $Q_{r,c} = Q_{r,r}\prod_{j=1}^{r-c}\alpha_j$ for all $r \ge c \ge 0$, and then
$$X_{n,k} = X_{k,k}\prod_{r=k}^{n-1} Q_{r,k} = a_k\, b_{n-k}\, c_n,$$
where $c_m := \prod_{r=0}^{m-1} Q_{r,r}$, $a_m := X_{m,m}/c_m$, and $b_m := \prod_{j=1}^{m-1}\alpha_j^{m-j}$ ($b_0 = b_1 = 1$, empty products $= 1$, all nonzero). By `Theorem 2.13` (`\label{theo 3}`) of `0805.1277v1`, $\mathscr{X}_{[j]} \in SDR_\infty$ for all $j \ge 1$. $\square$

---

## 6. Non-Claims

- We do not claim Conjecture 2.15 fails under the unstated extra assumption $A_{n,k} \neq 0$ for all $n \ge k \ge 0$; indeed, §5 proves it holds under that assumption.
- We do not claim $\mathscr{M}_{[j]} \notin SDR_\infty$ or $\mathscr{A}_{[j]} \notin SDR_\infty$ for all $j \ge 3$ (e.g., `Conjecture 2.15` asks "for any integer $j \ge 1$", so disproving $j = 2$ suffices completely).
- This proof is verified programmatically in `verify.py` (pure stdlib, exact integer and rational (`Fraction`) arithmetic, zero floats) and audited internally, not peer-reviewed or Lean 4 formalized.
