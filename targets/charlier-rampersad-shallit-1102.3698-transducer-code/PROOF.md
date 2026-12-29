# Negative Resolution of Open Problem 15 in Charlier–Rampersad–Shallit (2011)

**Target:** Émilie Charlier, Narad Rampersad, and Jeffrey Shallit, *Enumeration and Decidable Properties of Automatic Sequences*, `arXiv:1102.3698v2` (`cs.FL`, 2011; DLT 2011, `doi:10.1007/978-3-642-22321-1_15`; *IJFCS* 23(5):1035–1066, 2012, `doi:10.1142/S0129054112400448`), **Open Problem 15** (immediately following **Theorem 14**, `\label{one}`).

## Exact Problem Statement

Theorem 14 (`\label{one}`) states that for any finite alphabet $\Sigma$ and any formal series $f : \Sigma^* \to \mathbb{N}$ with $(f, \epsilon) = 0$, the following are equivalent:

- **(a)** $f$ is $\mathbb{N}$-recognizable (there exist $r \ge 0$, a row vector $u \in \mathbb{N}^{1 \times r}$, a column vector $v \in \mathbb{N}^{r \times 1}$, and a monoid morphism $\mu : \Sigma^* \to \mathbb{N}^{r \times r}$ such that $(f, w) = u \mu(w) v$ for all $w \in \Sigma^*$).
- **(b)** There exists an NFA $M = (Q, \Sigma, \delta, q_0, F)$ such that for all $w \in \Sigma^*$, there are exactly $(f, w)$ accepting paths labeled $w$.
- **(c)** There is an alphabet $\Delta$ and a regular language $L \subseteq (\Sigma \times \Delta)^*$ such that $(f, w) = |\{ z \in L : \pi_1(z) = w \}|$ for all $w \in \Sigma^*$.
- **(d)** There is an alphabet $\Delta$ and a (nondeterministic) $1$-uniform finite-state transducer $T : \Sigma^* \to \Delta^*$ such that $(f, w) = |T(w)|$ for all $w \in \Sigma^*$.

Immediately after the proof of Theorem 14, Open Problem 15 reads verbatim:

> The preceding theorem would be true if we replace the $1$-uniform finite-state transducer with any transducer where no two different paths labeled $w$ give the same output. One way to ensure this is that the output labels form a code, and this is clearly true if the outputs are all of the same length. What happens if the output labels do not form a code? Is the result still true?

## Answer

**No.** If the $1$-uniformity (or output-injectivity / code) restriction in Theorem 14(d) is dropped so that the transducer's output labels do not form a code (allowing distinct paths labeled $w$ to produce the same output), the implication $(\text{d}') \implies (\text{a})$ **fails**.

Specifically, we exhibit a $5$-state, $10$-transition, real-time, non-erasing, unary-output finite-state transducer $T : \{0,1\}^* \to \{0\}^*$ with output label set $\{0, 00\}$ (which is not a code since $0 \cdot 0 = 00$) such that:
1. The series $f(w) := |T(w)|$ satisfies $f(\epsilon) = 0$, yet $f$ is **not $K$-recognizable over any field $K$** (of characteristic $0$ or $p > 0$); in particular, $f$ is not $\mathbb{N}$-, $\mathbb{Z}$-, $\mathbb{Q}$-, $\mathbb{R}$-, $\mathbb{C}$-, or $\mathbb{F}_p$-recognizable.
2. Viewing $T$ over $\Sigma_k = \{0, 1, \ldots, k-1\}$ for any integer $k \ge 2$ (with no transitions on digits $\ge 2$), the induced numerical sequence $s_k(n) := |T((n)_k)|$ (where $(n)_k$ is the canonical base-$k$ expansion of $n$ without leading zeros, and $(0)_k = \epsilon$) is **not $(K, k)$-regular over any field $K$** (in particular, not $k$-regular over $\mathbb{N}$, $\mathbb{Z}$, or $\mathbb{Q}$).

*(Scope note on the alternate reading: if one keeps the hypothesis that no two different paths labeled $w$ produce the same output, then the first sentence of Open Problem 15 already gives the positive answer regardless of whether the output labels form a code, because $|T(w)|$ equals the number of accepting paths labeled $w$ in the underlying weighted/multigraph NFA obtained by erasing output labels while retaining parallel-edge multiplicities $\mu(a)_{i,j} = |\{y : (q_i, a, y, q_j) \in E\}|$, as in Theorem 14(d) $\implies$ (a). For the nontrivial reading that drops output-injectivity and permits non-code output labels, Theorem 14 fails because $(\text{d}') \implies (\text{a})$ is false, while $(\text{a}) \implies (\text{d}')$ holds trivially.)*

---

## Construction of the Transducer $T$

Let $\Sigma = \{0, 1\}$, $\Delta = \{0\}$, $Q = \{q_0, q_1, q_2, q_3, q_4\}$, initial state $q_0$, and final states $F = \{q_2, q_4\}$. Define the transition set $E \subseteq Q \times \Sigma \times \Delta^+ \times Q$ consisting of $10$ transitions:
$$
\begin{aligned}
E = \{ &(q_0, 1, 0, q_1),\; (q_0, 1, 00, q_3), \\
       &(q_1, 0, 0, q_1),\; (q_1, 0, 00, q_1),\; (q_1, 1, 0, q_2),\; (q_2, 0, 0, q_2), \\
       &(q_3, 0, 0, q_3),\; (q_3, 1, 0, q_4),\; (q_4, 0, 0, q_4),\; (q_4, 0, 00, q_4) \}.
\end{aligned}
$$
For $w = a_1 \cdots a_t \in \Sigma^*$, an accepting path labeled $w$ is a sequence of transitions $(p_0, a_1, y_1, p_1), \ldots, (p_{t-1}, a_t, y_t, p_t) \in E$ with $p_0 = q_0$ and $p_t \in F$; its output is the concatenation $y_1 \cdots y_t \in \Delta^*$. The output set $T(w)$ is the set of all outputs of accepting paths labeled $w$, and $f(w) := |T(w)|$.

### Structural properties of $T$
- **Real-time & non-erasing:** Every transition consumes exactly one symbol of $\Sigma$ and emits a nonempty word in $\Delta^+$ (no $\epsilon$-input or $\epsilon$-output transitions).
- **Non-code output labels:** The set of output labels appearing in $E$ is $\{0, 00\}$, which is not a code because $0 \cdot 0 = 00$ gives two distinct factorizations of $00$.
- **Transition-level output determinism:** No two distinct transitions leaving the same state share both input symbol and output word (i.e., $(p, a, y)$ uniquely determines the target state $q$).
- **Trimness:** Every state is accessible from $q_0$ and co-accessible to $F$ ($q_0 \xrightarrow{1} q_1 \xrightarrow{1} q_2 \in F$ and $q_0 \xrightarrow{1} q_3 \xrightarrow{1} q_4 \in F$).
- **Empty-word condition:** Since $q_0 \notin F$ and there are no $\epsilon$-transitions, $T(\epsilon) = \emptyset$, so $f(\epsilon) = 0$.
- **Path-output collisions:** Distinct accepting paths on the same input collide in output (both cross-branch, e.g., on $w = 101$ the paths $(q_0,1,0,q_1)(q_1,0,00,q_1)(q_1,1,0,q_2)$ and $(q_0,1,00,q_3)(q_3,0,0,q_3)(q_3,1,0,q_4)$ both output $0^4$, and intra-branch, e.g., on $w = 1001$ taking $(0, 00)$ vs. $(00, 0)$ at $q_1$ both output $0^5$).
- **Output alphabet note:** Since $\Delta = \{0\} \subseteq \Sigma$, the same transducer also maps $\Sigma^* \to \Sigma^*$ (matching the alphabet convention of Theorem 17, `\label{two}`). The construction also works unchanged if $\Sigma$ is enlarged to any finite alphabet with $|\Sigma| \ge 2$ (adding no transitions on extra symbols) or $\Delta$ is enlarged to any finite alphabet with $|\Delta| \ge 1$.

---

## Proof

### Lemma 1 (Exact output sets and cardinality)
For every $w \in \Sigma^*$:
- If $w \notin 1 0^* 1 0^*$, then $T(w) = \emptyset$ and $f(w) = 0$.
- If $w = 1 0^m 1 0^n$ with integers $m, n \ge 0$, then
  $$T(1 0^m 1 0^n) = \{ 0^k : m + n + 2 \le k \le m + n + 2 + \max(m, n+1) \}$$
  and therefore
  $$f(1 0^m 1 0^n) = |T(1 0^m 1 0^n)| = \max(m, n+1) + 1.$$

*Proof.* Inspecting $E$, the state graph decomposes into two disjoint branches after $q_0$:
- Branch 1: $\{q_1, q_2\}$ (entered only via $(q_0, 1, 0, q_1)$, exited nowhere, accepting only at $q_2$).
- Branch 2: $\{q_3, q_4\}$ (entered only via $(q_0, 1, 00, q_3)$, exited nowhere, accepting only at $q_4$).

In Branch 1, $q_1$ loops on $0$ (with outputs $0$ and $00$) and moves to $q_2$ on $1$ (with output $0$); $q_2$ loops only on $0$ (with output $0$) and has no transition on $1$. Thus an accepting path ending in $q_2$ exists iff $w = 1 0^m 1 0^n$ for some $m, n \ge 0$, and it consists of:
1. $(q_0, 1, 0, q_1)$ (output length $1$),
2. $m$ self-loops on $q_1$, each choosing output length $1$ or $2$ (total length $r$ ranges over every integer in $[m, 2m]$: choosing $t$ loops of length $2$ and $m - t$ loops of length $1$ for $t \in \{0, \ldots, m\}$ achieves $r = m + t$),
3. $(q_1, 1, 0, q_2)$ (output length $1$),
4. $n$ self-loops on $q_2$ (output length $n$).

Hence the set of outputs from Branch 1 on $1 0^m 1 0^n$ is
$$S_1(m, n) = \{ 0^k : A \le k \le A + m \}, \qquad A := m + n + 2.$$

In Branch 2, $q_3$ loops on $0$ (with output $0$) and moves to $q_4$ on $1$ (with output $0$); $q_4$ loops on $0$ (with outputs $0$ and $00$) and has no transition on $1$. Thus an accepting path ending in $q_4$ exists iff $w = 1 0^m 1 0^n$ for some $m, n \ge 0$, and its output length equals $2 + m + 1 + s = 2 + m + 1 + (n + t) = (A + 1) + t$, where $s = n + t$ ranges over every integer in $[n, 2n]$ as $t$ ranges over $\{0, \ldots, n\}$ (choosing $t$ loops of length $2$ and $n - t$ loops of length $1$ achieves $s = n + t$). Hence the set of outputs from Branch 2 on $1 0^m 1 0^n$ is
$$S_2(m, n) = \{ 0^k : A + 1 \le k \le A + n + 1 \}.$$

Since $m \ge 0$ and $n \ge 0$, we have $0^A \in S_1(m, n)$, every $0^k$ with $k \in [A + 1, A + m]$ belongs to $S_1(m, n)$, and every $0^k$ with $k \in [A + 1, A + n + 1]$ belongs to $S_2(m, n)$. Therefore
$$T(1 0^m 1 0^n) = S_1(m, n) \cup S_2(m, n) = \{ 0^k : A \le k \le A + \max(m, n+1) \}.$$
The number of integers in this interval is $(A + \max(m, n+1)) - A + 1 = \max(m, n+1) + 1$. For any $w \notin 1 0^* 1 0^*$, neither branch has an accepting path labeled $w$, so $T(w) = \emptyset$. $\square$

---

### Lemma 2 (Nonvanishing Hankel minors over every field)
For every integer $N \ge 1$, define the $N \times N$ integer matrix $H_N$ by
$$(H_N)_{i, j} := \max(i, j) + 1 \qquad (1 \le i, j \le N).$$
Then, over $\mathbb{Z}$ (and hence in every commutative ring with $1$, in particular every field $K$),
$$\det(H_N) = (-1)^{N-1} (N + 1).$$

*Proof.* Perform the sequence of $N - 1$ elementary row operations: for $i = 1, 2, \ldots, N - 1$ in increasing order, replace row $R_i$ by $R_i - R_{i+1}$. Because $i$ increases, row $R_{i+1}$ has not yet been modified when it is subtracted from $R_i$. Each such operation preserves the determinant. Let $L_N$ be the resulting matrix. For $1 \le i \le N - 1$ and $1 \le j \le N$:
- If $j \le i$, then $(L_N)_{i, j} = (\max(i, j) + 1) - (\max(i+1, j) + 1) = (i + 1) - (i + 2) = -1$.
- If $j > i$ (so $j \ge i + 1$), then $(L_N)_{i, j} = (\max(i, j) + 1) - (\max(i+1, j) + 1) = (j + 1) - (j + 1) = 0$.

Row $N$ is unchanged, so $(L_N)_{N, N} = \max(N, N) + 1 = N + 1$. Thus $L_N$ is lower triangular with diagonal entries $(-1, \ldots, -1, N+1)$ ($N - 1$ copies of $-1$ and one copy of $N + 1$). Therefore
$$\det(H_N) = \det(L_N) = (-1)^{N-1}(N + 1).$$
Since this derivation uses only addition and subtraction in $\mathbb{Z}$, the identity holds identically after applying the canonical ring homomorphism $\mathbb{Z} \to K$ to any commutative ring $K$ with unity. $\square$

---

### Theorem 1 (Failure of $\mathbb{N}$-recognizability and $K$-recognizability)
Let $f(w) := |T(w)|$ for $w \in \Sigma^*$. For every field $K$ (of any characteristic), the image of $f$ in $K$ is not $K$-recognizable. In particular, $f$ is not $\mathbb{N}$-recognizable (nor $\mathbb{Z}$-, $\mathbb{Q}$-, $\mathbb{R}$-, $\mathbb{C}$-, or $\mathbb{F}_p$-recognizable for any prime $p$).

*Proof.* Suppose for contradiction that $f$ (viewed in $K$) admits a linear representation $(u, \mu, v)$ of rank $r \ge 0$ over $K$, so $(f, w) = u \mu(w) v$ for all $w \in \Sigma^*$, where $u \in K^{1 \times r}$, $v \in K^{r \times 1}$, and $\mu : \Sigma^* \to K^{r \times r}$ is a monoid morphism. (We treat $r = 0$ uniformly below, where the empty matrix product gives $f(w) = 0$ for all $w$.)

Choose $N \ge r + 1$ such that $N + 1 \neq 0$ in $K$:
- If $\operatorname{char}(K) = 0$, take $N = r + 1$.
- If $\operatorname{char}(K) = p > 0$ (a prime $p \ge 2$), take $N = r + 1$ if $p \nmid (r + 2)$, and $N = r + 2$ if $p \mid (r + 2)$ (since $p \ge 2$, $p$ cannot divide both $r + 2$ and $r + 3$).

For $1 \le i, j \le N$, define words $x_i := 1 0^i$ and $y_j := 1 0^{j-1}$ in $\Sigma^*$. Then $x_i y_j = 1 0^i 1 0^{j-1}$, so by Lemma 1,
$$f(x_i y_j) = \max(i, (j - 1) + 1) + 1 = \max(i, j) + 1 = (H_N)_{i, j}.$$
On the other hand, by the linear representation,
$$(H_N)_{i, j} = u \mu(x_i y_j) v = (u \mu(x_i)) (\mu(y_j) v).$$
Hence $H_N = U V$ over $K$, where $U \in K^{N \times r}$ has $i$-th row $u \mu(x_i)$ and $V \in K^{r \times N}$ has $j$-th column $\mu(y_j) v$ (and if $r = 0$, then $H_N$ is the zero matrix). Therefore $\operatorname{rank}_K(H_N) \le r < N$, which implies $\det_K(H_N) = 0$.

By Lemma 2, however, $\det_K(H_N) = (-1)^{N-1} (N + 1) \neq 0$ in $K$, a contradiction.

Finally, if $f$ were $\mathbb{N}$-recognizable with linear representation $(u, \mu, v)$ over $\mathbb{N}$, then embedding $\mathbb{N} \hookrightarrow \mathbb{Q}$ would yield a $\mathbb{Q}$-linear representation of $f$, contradicting the theorem for $K = \mathbb{Q}$ (and similarly for $\mathbb{Z}, \mathbb{R}, \mathbb{C}$, and reducing mod $p$ for $\mathbb{F}_p$). $\square$

---

### Corollary 1 (Failure of $k$-regularity for induced sequences)
Fix any integer $k \ge 2$, and extend $T$ to $\Sigma_k = \{0, 1, \ldots, k-1\}$ with the same $10$ transitions (no transitions on digits $\ge 2$). Define $s_k : \mathbb{N} \to \mathbb{N}$ by $s_k(n) := |T((n)_k)|$, where $(n)_k$ is the canonical base-$k$ expansion of $n$ without leading zeros (and $(0)_k = \epsilon$, so $s_k(0) = 0$). Then for every field $K$, the sequence $s_k$ (viewed in $K$) is not $(K, k)$-regular (in particular, not $k$-regular over $\mathbb{N}$, $\mathbb{Z}$, or $\mathbb{Q}$).

*Proof.* Recall (e.g., Theorem 11 / Definition 12 of `arXiv:1102.3698v2`) that a sequence $s : \mathbb{N} \to K$ is $(K, k)$-regular if and only if the $K$-vector space spanned by its $k$-kernel
$$\mathcal{K}_k(s) := \{ n \mapsto s(k^e n + c) : e \ge 0,\; 0 \le c < k^e \}$$
is finite-dimensional. Suppose for contradiction that $\dim_K \operatorname{span}_K(\mathcal{K}_k(s_k)) = r < \infty$. Choose $N \ge r + 1$ with $N + 1 \neq 0$ in $K$ as in Theorem 1.

For each $j \in \{1, \ldots, N\}$, consider the sequence $t_j(n) := s_k(k^j n + k^{j-1})$. Since $k \ge 2$ and $j \ge 1$, we have $0 < k^{j-1} < k^j$, so $t_j \in \mathcal{K}_k(s_k)$. Because $N > r$, the $N$ sequences $t_1, \ldots, t_N$ are linearly dependent over $K$: there exist $\alpha_1, \ldots, \alpha_N \in K$, not all zero, such that
$$\sum_{j=1}^N \alpha_j t_j(n) = 0 \qquad \text{for all } n \in \mathbb{N}.$$
For each $i \in \{1, \ldots, N\}$, evaluate at $n = k^i$. The integer
$$k^j \cdot k^i + k^{j-1} = k^{i+j} + k^{j-1}$$
has canonical base-$k$ expansion (MSD-first, no leading zeros) equal to $1 0^i 1 0^{j-1}$ (total length $i + j + 1$, with digit $1$ in positions $j - 1$ and $i + j$, and $0$ in the $i$ intermediate positions and $j - 1$ trailing positions). By Lemma 1,
$$t_j(k^i) = |T(1 0^i 1 0^{j-1})| = \max(i, j) + 1 = (H_N)_{i, j}.$$
Thus $H_N \alpha = 0$ over $K$ for the nonzero vector $\alpha = (\alpha_1, \ldots, \alpha_N)^T \in K^N$, contradicting $\det_K(H_N) = (-1)^{N-1}(N+1) \neq 0$ (Lemma 2).

By embedding $\mathbb{N} \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q}$, any finitely generated $\mathbb{N}$- or $\mathbb{Z}$-submodule containing $\mathcal{K}_k(s_k)$ spans a finite-dimensional $\mathbb{Q}$-vector space, so $s_k$ is not $(\mathbb{N}, k)$-regular, $(\mathbb{Z}, k)$-regular, or $(\mathbb{Q}, k)$-regular either. (By Lemma 8, `\label{rev}` of `arXiv:1102.3698v2`, the reversed-word series $w \mapsto |T(w^R)|$ likewise fails to be $K$-recognizable, so the same negative result applies to LSD-first base-$k$ canonical representations $(n)_k^R$ via the reversed transducer $T^R$ implementing $w \mapsto |T(w^R)|$.) $\square$

---

## Independent Verification

[verify.py](verify.py) (pure Python stdlib, zero floats, zero division/modulo/exponentiation/shift/bitwise operators, AST-self-audited, run under `.venv/bin/python -B -W error -u`) verifies:
1. All structural properties of $T$ (real-time, non-erasing, transition-level determinism in $(p, a, y)$, trimness, non-code output labels $\{0, 00\}$, explicit cross-branch and intra-branch output collisions, $T(\epsilon) = \emptyset$).
2. Exact set equality $T(w) = \{0^k : m+n+2 \le k \le m+n+2+\max(m,n+1)\}$ and $|T(w)| = \max(m, n+1)+1$ for all $w \in \{0, 1\}^*$ of length $\le 12$ ($8191$ words total, including $w \notin 1 0^* 1 0^*$ giving $\emptyset$).
3. Exact integer determinant $\det(H_N) = (-1)^{N-1}(N+1)$ via division-free elementary row reduction for $N = 1, \ldots, 25$, cross-checked against the exact permutation Leibniz determinant for $N = 1, \ldots, 7$.
4. Explicit check of $N \in \{r+1, r+2\}$ non-divisibility $p \nmid (N+1)$ for all $r = 0, \ldots, 20$ and all primes $p \le 47$ (using division-free stepping).
5. Exact canonical base-$k$ expansion and $k$-kernel matrix equality $s_k(k^j \cdot k^i + k^{j-1}) = (H_N)_{i, j}$ for $k \in \{2, 3, 4, 5\}$ and $1 \le i, j \le 6$ (using division-free base-$k$ evaluation and repeated multiplication).
