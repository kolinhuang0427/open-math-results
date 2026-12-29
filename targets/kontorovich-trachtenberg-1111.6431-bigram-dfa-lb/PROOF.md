# Exact Growth Rate of the Minimum DFA for $L_{\mathrm{uniq}}$

## Setup and Definitions

Let $n \ge 1$ be an integer, let $\Sigma_n = \{0, 1, \dots, n - 1\}$ be an $n$-letter alphabet, and let $\# \notin \Sigma_n$ be a fresh delimiter symbol. Set $\Sigma_{n,\#} := \Sigma_n \cup \{\#\}$.

For any string $x = x_0 x_1 \cdots x_{m-1} \in \Sigma_{n,\#}^*$, the **bigram-count vector** $\Phi(x) \in \mathbb{N}^{\Sigma_{n,\#} \times \Sigma_{n,\#}}$ records in coordinate $(a, b)$ the number of indices $0 \le r \le m - 2$ such that $x_r = a$ and $x_{r+1} = b$. The **bigram multigraph** $G(\#w\#)$ of a string $w \in \Sigma_n^*$ is the directed multigraph on vertex set $\Sigma_{n,\#}$ containing exactly $\Phi(\#w\#)_{a,b}$ directed edges from $a$ to $b$.

A string $w \in \Sigma_n^*$ is **uniquely decodable** (written $w \in L_{\mathrm{uniq}}$) if
$$\Phi^{-1}(\Phi(\#w\#)) = \{\#w\#\}.$$
Equivalently, viewing each string $x \in \Sigma_n^*$ with $\Phi(\#x\#) = \Phi(\#w\#)$ as a directed walk in $G(\#w\#)$ of length $|w| + 1$ (using $|w| + 1$ edges and $|w| + 2$ vertex visits), note that $\# \notin \Sigma_n$ has out-degree $1$ and in-degree $1$ in $G(\#w\#)$. Thus:
- Every $x \in \Sigma_n^*$ with $\Phi(\#x\#) = \Phi(\#w\#)$ starts at $\#$, ends at $\#$, never visits $\#$ at an intermediate step, and traverses every edge of $G(\#w\#)$ with its exact multiplicity (an **Eulerian trail** from $\#$ to $\#$).
- Conversely, every Eulerian trail from $\#$ to $\#$ in $G(\#w\#)$ cannot visit $\#$ strictly in the interior (since $\#$ has in-degree $1$ and out-degree $1$: returning to $\#$ leaves no unused outgoing edge from $\#$, so the walk must terminate there). Hence deleting the initial and final $\#$ yields a string $x \in \Sigma_n^*$ with $\Phi(\#x\#) = \Phi(\#w\#)$.

Therefore, $w \in L_{\mathrm{uniq}}$ if and only if $G(\#w\#)$ has a **unique** Eulerian trail from $\#$ to $\#$. (Note: for $w = \varepsilon$, $\#\varepsilon\# = \#\#$ has the single edge $(\#, \#)$, which gives a unique trail of length $1$, so $\varepsilon \in L_{\mathrm{uniq}}$.)

Let $M_{\min}(\Sigma_n)$ denote the minimum deterministic finite automaton recognizing $L_{\mathrm{uniq}} \subseteq \Sigma_n^*$. By the Myhill–Nerode theorem, $|M_{\min}(\Sigma_n)|$ equals the number of equivalence classes of the relation $\sim$ on $\Sigma_n^*$ defined by
$$u \sim v \iff \forall t \in \Sigma_n^*,\; (ut \in L_{\mathrm{uniq}} \iff vt \in L_{\mathrm{uniq}}).$$
We write $u \not\sim v$ if there exists a distinguishing suffix $t \in \Sigma_n^*$ such that exactly one of $ut, vt$ belongs to $L_{\mathrm{uniq}}$.

For a string $w = w_0 w_1 \cdots w_{m-1} \in \Sigma_n^*$, let $D_n \subseteq \Sigma_n^*$ denote the set of all $n!$ **permutations** of $\Sigma_n$ (strings of length $n$ in which every letter of $\Sigma_n$ occurs exactly once). For $u \in D_n$ and $c \in \Sigma_n$, let $\mathrm{pos}_u(c) \in \{0, 1, \dots, n-1\}$ denote the unique index $k$ such that $u_k = c$.

---

## Lemma 1 (Exact Characterization of $uab \in L_{\mathrm{uniq}}$ for Permutations)

Let $n \ge 2$, let $u = u_0 u_1 \cdots u_{n-1} \in D_n$, and let $a, b \in \Sigma_n$ be distinct letters with $i = \mathrm{pos}_u(a)$ and $j = \mathrm{pos}_u(b)$. Then
$$uab \in L_{\mathrm{uniq}} \iff j \le i + 1.$$

### Proof

Throughout, for a nonempty string $S$, let $S[0]$ and $S[-1]$ denote its first and last letters, respectively.

#### Direction 1: $j \ge i + 2 \implies uab \notin L_{\mathrm{uniq}}$.

Write $u = P a Q b R$ with $P, Q, R \in \Sigma_n^*$. Since $u \in D_n$, the letters occurring in $P, Q, R$ are pairwise disjoint and none equals $a$ or $b$. Because $j - i \ge 2$, the string $Q$ is nonempty ($|Q| = j - i - 1 \ge 1$), so $Q[0] \neq b$.

Define $w' := P a b R a Q b \in \Sigma_n^*$.

1. **Distinctness ($w' \neq uab$):** Both $uab = P a Q b R a b$ and $w' = P a b R a Q b$ begin with the prefix $Pa$ of length $i + 1$. At index $i + 1$, $uab$ has the letter $Q[0]$, whereas $w'$ has the letter $b \neq Q[0]$. Hence $w' \neq uab$.

2. **Equal bigram counts ($\Phi(\#w'\#) = \Phi(\#uab\#)$):** Partition the consecutive pairs (bigrams) of $\#uab\# = \# P a Q b R a b \#$ and $\#w'\# = \# P a b R a Q b \#$ as follows:
   - The bigrams of $\#Pa$ appear identically in both strings (if $P = \varepsilon$, this is just $(\#, a)$; if $P \neq \varepsilon$, it is $(\#, P[0])$, the interior bigrams of $P$, and $(P[-1], a)$).
   - The bigrams $(a, Q[0])$, the interior bigrams of $Q$ (empty if $|Q| = 1$), and $(Q[-1], b)$ appear identically in both strings: in $\#uab\#$ as the slice $aQb$, and in $\#w'\#$ as the slice $aQb$.
   - The bigrams of $bRa$ appear identically in both strings: if $R = \varepsilon$, this is just $(b, a)$; if $R \neq \varepsilon$, it is $(b, R[0])$, the interior bigrams of $R$, and $(R[-1], a)$.
   - The bigram $(a, b)$ appears once in each string: at the end of $uab$ in $\#uab\#$, and immediately after $Pa$ in $\#w'\#$.
   - The bigram $(b, \#)$ appears once at the end of each string.

   Checking the total bigram counts:
   - $|\#uab\#| - 1 = (|P| + 1) + (|Q| + 1) + (|R| + 1) + 1 + 1 = |P| + |Q| + |R| + 5 = n + 3$,
   - $|\#w'\#| - 1 = (|P| + 1) + 1 + (|R| + 1) + (|Q| + 1) + 1 = n + 3$.
   Thus the five listed groups partition all $n + 3$ bigrams of $\#uab\#$ and all $n + 3$ bigrams of $\#w'\#$ into identical multisets, so $\Phi(\#w'\#) = \Phi(\#uab\#)$.

Since $w' \neq uab$ and $\Phi(\#w'\#) = \Phi(\#uab\#)$, we conclude $uab \notin L_{\mathrm{uniq}}$.

#### Direction 2: $j \le i + 1 \implies uab \in L_{\mathrm{uniq}}$.

Since $a \neq b$, we have $i \neq j$, so either $j = i + 1$ or $j < i$. Let $G = G(\#uab\#)$, and let $T$ be any Eulerian trail from $\#$ to $\#$ in $G$ (which has $n + 3$ edges and $n + 4$ vertex visits). We show $T$ must spell $\#uab\#$.

**Subcase A: $j = i + 1$.** Write $u = P a b R$ with $P, R \in \Sigma_n^*$ (possibly empty), so $\#uab\# = \# P a b R a b \#$. Let $z := R[0]$ if $R \neq \varepsilon$, and $z := a$ if $R = \varepsilon$. The complete multiset of edges of $G$ is:
- The path $\# \to P \to a$ (consisting of $(\#, a)$ if $P = \varepsilon$, or $(\#, P[0])$, interior edges of $P$, and $(P[-1], a)$ if $P \neq \varepsilon$), each edge of multiplicity $1$;
- $(a, b)$ with multiplicity $2$;
- $(b, z)$ with multiplicity $1$;
- If $R \neq \varepsilon$, the interior edges of $R$ and $(R[-1], a)$, each of multiplicity $1$;
- $(b, \#)$ with multiplicity $1$.

Because the letters of $P$ and $R$ are pairwise distinct and disjoint from $\{a, b\}$, every vertex in $P \cup R \cup \{\#\}$ has out-degree $1$, vertex $a$ has only the single outgoing edge target $b$ (multiplicity $2$), and vertex $b$ has out-degree $2$ with distinct outgoing edges $(b, z)$ and $(b, \#)$.
Trace $T$ starting from $\#$:
1. From $\#$, every vertex before the first arrival at $b$ has only one available outgoing edge target, so $T$ must begin with the walk $\# P a b$ (using $|P| + 2$ edges and one copy of $(a, b)$).
2. At this first arrival at $b$, taking $(b, \#)$ would end the trail at $\#$ after $|P| + 3$ edges; since $|R| \ge 0$ and $|P| + |R| + 2 = n$, we have $|P| + 3 = n + 1 - |R| < n + 3$, contradicting that $T$ uses all $n + 3$ edges (indeed, the second copy of $(a, b)$ would remain unused). Hence $T$ must take $(b, z)$.
3. From $z$, if $R \neq \varepsilon$, every vertex of $R$ has out-degree $1$, forcing $T$ along $R$ to $a$; if $R = \varepsilon$, then $z = a$ directly.
4. At $a$, the only remaining unused outgoing edge is the second copy of $(a, b)$, forcing $T$ to $b$.
5. At $b$, the only remaining unused outgoing edge is $(b, \#)$, forcing $T$ to $\#$.

Hence $T = \# P a b R a b \# = \#uab\#$.

**Subcase B: $j < i$.** Write $u = P b Q a R$ with $P, Q, R \in \Sigma_n^*$ (any of which may be empty), so $\#uab\# = \# P b Q a R a b \#$. Let
$$y := \begin{cases} Q[0] & \text{if } Q \neq \varepsilon, \\ a & \text{if } Q = \varepsilon, \end{cases} \qquad z := \begin{cases} R[0] & \text{if } R \neq \varepsilon, \\ a & \text{if } R = \varepsilon. \end{cases}$$
The complete multiset of edges of $G$ (each of multiplicity $1$) is:
- The path $\# \to P \to b$ (just $(\#, b)$ if $P = \varepsilon$);
- $(b, y)$, and if $Q \neq \varepsilon$, the interior edges of $Q$ and $(Q[-1], a)$;
- $(a, z)$, and if $R \neq \varepsilon$, the interior edges of $R$ and $(R[-1], a)$;
- $(a, b)$ and $(b, \#)$.

(Note that when $R = \varepsilon$, the edge $(a, z)$ is the self-loop $(a, a)$, which is distinct from $(a, b)$ because $a \neq b$; when $Q = \varepsilon$, the edge $(b, y)$ is $(b, a)$, which is distinct from $(b, \#)$ because $a \neq \#$. No edge has multiplicity $> 1$.)

Every vertex in $P \cup Q \cup R \cup \{\#\}$ has out-degree $1$; vertex $b$ has out-degree $2$ with distinct outgoing edges $(b, y)$ and $(b, \#)$; vertex $a$ has out-degree $2$ with distinct outgoing edges $(a, z)$ and $(a, b)$.
Trace $T$ starting from $\#$:
1. Every vertex along $\# \to P \to b$ (before $b$) has out-degree $1$, so $T$ must begin with $\# P b$ (using $|P| + 1$ edges).
2. At this first arrival at $b$, taking $(b, \#)$ would terminate the trail at $\#$ after $|P| + 2 < n + 3$ edges (leaving $(a, b)$ unused). Hence $T$ must take $(b, y)$.
3. From $y$, if $Q \neq \varepsilon$, every vertex of $Q$ has out-degree $1$, forcing $T$ along $Q$ to $a$; if $Q = \varepsilon$, then $y = a$ directly. Note that $(b, y)$ has now been consumed, so the **only** remaining unused outgoing edge of $b$ is $(b, \#)$.
4. At this first arrival at $a$, both $(a, z)$ and $(a, b)$ are unused. Suppose for contradiction that $T$ takes $(a, b)$. Because $(b, \#)$ is the unique remaining unused outgoing edge of $b$, the very next edge of $T$ must be $(b, \#)$, terminating the trail at $\#$ while the edge $(a, z)$ remains unused (total edges used: $|P| + |Q| + 4 = n + 2 - |R| < n + 3$) — a contradiction. Hence $T$ must take $(a, z)$.
5. From $z$, if $R \neq \varepsilon$, every vertex of $R$ has out-degree $1$, forcing $T$ along $R$ to $a$; if $R = \varepsilon$, then $z = a$ directly.
6. At $a$, the only remaining unused outgoing edge is $(a, b)$, forcing $T$ to $b$.
7. At $b$, the only remaining unused outgoing edge is $(b, \#)$, forcing $T$ to $\#$.

Hence $T = \# P b Q a R a b \# = \#uab\#$.

In both subcases, $G(\#uab\#)$ has a unique Eulerian trail from $\#$ to $\#$, so $uab \in L_{\mathrm{uniq}}$. $\blacksquare$

---

## Lemma 2 (Pairwise Distinguishability of All $n!$ Permutations for $n \ge 3$)

Let $n \ge 3$, and let $u, v \in D_n$ be two distinct permutations of $\Sigma_n$. Then $u \not\sim v$; in fact, there exist distinct $a, b \in \Sigma_n$ such that exactly one of $uab, vab$ belongs to $L_{\mathrm{uniq}}$.

### Proof

For each permutation $w \in D_n$, define the binary relation
$$\mathcal{R}(w) := \{(a, b) \in \Sigma_n^2 : \mathrm{pos}_w(b) \ge \mathrm{pos}_w(a) + 2\}.$$
Note that every $(a, b) \in \mathcal{R}(w)$ satisfies $a \neq b$. By Lemma 1, for all distinct $a, b \in \Sigma_n$,
$$wab \notin L_{\mathrm{uniq}} \iff (a, b) \in \mathcal{R}(w).$$
Thus, if $\mathcal{R}(u) \neq \mathcal{R}(v)$, any pair $(a, b)$ in the symmetric difference $\mathcal{R}(u) \triangle \mathcal{R}(v)$ gives a distinguishing suffix $t = ab$.

Suppose for contradiction that $\mathcal{R}(u) = \mathcal{R}(v)$. For any $w \in D_n$, consider the simple undirected graph $H(w)$ on vertex set $\Sigma_n$ with edge set
$$E(H(w)) := \{\{x, y\} \subseteq \Sigma_n : x \neq y,\; (x, y) \notin \mathcal{R}(w),\; \text{and}\; (y, x) \notin \mathcal{R}(w)\}.$$
For distinct $x, y \in \Sigma_n$, the condition $(x, y) \notin \mathcal{R}(w)$ and $(y, x) \notin \mathcal{R}(w)$ holds if and only if $|\mathrm{pos}_w(x) - \mathrm{pos}_w(y)| = 1$. Therefore $H(w)$ is precisely the path graph on vertices $w_0 - w_1 - \cdots - w_{n-1}$.

Because $\mathcal{R}(u) = \mathcal{R}(v)$, we have $H(u) = H(v)$. Since $n \ge 3$, the path graph $H(u)$ has exactly two vertices of degree $1$ (namely $u_0$ and $u_{n-1}$) and all other vertices have degree $2$. Any permutation $v \in D_n$ inducing the same path graph must start at one of the two degree-$1$ vertices ($v_0 \in \{u_0, u_{n-1}\}$), and then each subsequent vertex $v_{k+1}$ is uniquely forced to be the unique neighbor of $v_k$ in $H(u)$ other than $v_{k-1}$ (for $k = 0$, the unique neighbor of $v_0$). Thus either $v = u$ or $v = u_{n-1} u_{n-2} \cdots u_1 u_0$.

Since $v \neq u$, we must have $v = u_{n-1} u_{n-2} \cdots u_1 u_0$. Set $a := u_0$ and $b := u_{n-1}$. Because $n \ge 3$, we have $\mathrm{pos}_u(b) = n - 1 \ge 2 = \mathrm{pos}_u(a) + 2$, so $(a, b) \in \mathcal{R}(u)$. On the other hand, $\mathrm{pos}_v(b) = 0 < n - 1 = \mathrm{pos}_v(a)$, so $(a, b) \notin \mathcal{R}(v)$. This contradicts $\mathcal{R}(u) = \mathcal{R}(v)$. $\blacksquare$

---

## Theorem 1 (Factorial Lower Bound on $|M_{\min}(\Sigma_n)|$)

For every integer $n \ge 1$, the minimum DFA $M_{\min}(\Sigma_n)$ recognizing $L_{\mathrm{uniq}} \subseteq \Sigma_n^*$ satisfies
$$|M_{\min}(\Sigma_n)| \ge n!.$$
Moreover, for every $n \ge 3$, $|M_{\min}(\Sigma_n)| \ge n! + 1$.

### Proof

- **Case $n = 1$:** For $\Sigma_1 = \{0\}$ and any $m \ge 0$, the string $\# 0^m \#$ has a unique Eulerian trail in its bigram multigraph (for $m = 0$, just $(\#, \#)$; for $m \ge 1$, start at $\#$, take $(\#, 0)$, traverse the self-loop $(0, 0)$ exactly $m - 1$ times, and take $(0, \#)$). Thus $L_{\mathrm{uniq}} = \Sigma_1^*$ and $|M_{\min}(\Sigma_1)| = 1 = 1!$.
- **Case $n = 2$:** For $\Sigma_2 = \{0, 1\}$, consider $u = 01$, $v = 10$, and $t = 001$. Then:
  - $ut = 01001 \notin L_{\mathrm{uniq}}$ because $00101 \neq 01001$ has the exact same bigram counts: $\{(\#,0):1, (0,0):1, (0,1):2, (1,0):1, (1,\#):1\}$.
  - $vt = 10001 \in L_{\mathrm{uniq}}$ because in $G(\#10001\#)$, vertex $1$ has outgoing edges $(1,0)$ and $(1,\#)$ (multiplicity $1$ each), and vertex $0$ has outgoing edges $(0,0)$ (multiplicity $2$) and $(0,1)$ (multiplicity $1$). Any Eulerian trail from $\#$ must take $(\#,1)$, cannot take $(1,\#)$ (leaves $(0,1)$ unused), takes $(1,0)$, cannot take $(0,1)$ before exhausting both copies of $(0,0)$ (since taking $(0,1)$ forces $(1,\#)$ and leaves $(0,0)$ unused), so takes $(0,0)$ twice, $(0,1)$, and $(1,\#)$.
  Hence $01 \not\sim 10$, giving $|M_{\min}(\Sigma_2)| \ge 2 = 2!$. (In fact, exact minimization gives $|M_{\min}(\Sigma_2)| = 15$, verified in `verify.py`.)
- **Case $n \ge 3$:** By Lemma 2, all $n!$ permutations in $D_n$ belong to pairwise distinct Myhill–Nerode equivalence classes of $L_{\mathrm{uniq}}$, so $|M_{\min}(\Sigma_n)| \ge n!$.
  Furthermore, every $u \in D_n$ lies in $L_{\mathrm{uniq}}$ (every vertex of $G(\#u\#)$ has in-degree $1$ and out-degree $1$, yielding a unique Eulerian trail from $\#$ to $\#$), whereas the string $w_{\mathrm{dead}} := 01202 \in \Sigma_n^*$ satisfies $w_{\mathrm{dead}} \notin L_{\mathrm{uniq}}$ because $02012 \neq 01202$ has the identical bigram counts $\{(\#,0):1, (0,1):1, (1,2):1, (2,0):1, (0,2):1, (2,\#):1\}$. Since $w_{\mathrm{dead}} \notin L_{\mathrm{uniq}}$ and $u \in L_{\mathrm{uniq}}$ for all $u \in D_n$, the empty suffix $\varepsilon$ distinguishes $w_{\mathrm{dead}}$ from every element of $D_n$. Therefore $|M_{\min}(\Sigma_n)| \ge n! + 1$. $\blacksquare$

*(Note: for $n = 3$, exact minimization yields $|M_{\min}(\Sigma_3)| = 84$, matching Footnote 3 of `arXiv:1111.6431v1`, verified in `verify.py`.)*

---

## Corollary (Exact Leading Asymptotic Growth Rate of $f(n)$)

Writing $|M_{\min}(\Sigma_n)| = 2^{f(n)}$, i.e., $f(n) := \log_2 |M_{\min}(\Sigma_n)|$, combine Theorem 1 with the Li–Xie (2008) upper bound (*J. Comput. Syst. Sci.* **74(5)**:870–874, cited as Eq. (1) / `\eqref{eq:lia08}` in `arXiv:1111.6431v1`):
$$|M_{\min}(\Sigma_n)| \le 2^n (n + 1)(n + 1)^{n+1} = 2^n (n + 1)^{n+2}.$$
Then for every integer $n \ge 1$:
$$n! \le |M_{\min}(\Sigma_n)| \le 2^n (n + 1)^{n+2}.$$

Using the elementary inequalities (for all integers $n \ge 1$):
- $n! \ge (n/e)^n$ (since $e^n = \sum_{k=0}^{\infty} n^k / k! \ge n^n / n!$), and
- $(n + 1)^{n+2} = n^{n+2}\bigl(1 + \tfrac{1}{n}\bigr)^{n+2} \le n^{n+2} e^{(n+2)/n} \le n^{n+2} e^3$ (since $1 + x \le e^x$ for all $x \in \mathbb{R}$ and $(n+2)/n = 1 + 2/n \le 3$ for $n \ge 1$),

taking base-$2$ logarithms yields, for every integer $n \ge 1$:
$$n \log_2 n - (\log_2 e)\, n \;\le\; f(n) \;\le\; n \log_2 n + n + 2 \log_2 n + 3 \log_2 e.$$
(The weaker rational constants $n! \ge (n/3)^n$ and $(n+1)^{n+2} \le 12\, n^{n+2}$, verified directly in integer arithmetic for $n = 1..50$ in `verify.py`, follow from $(1 + 1/n)^n < e < 3$ and $(1 + 1/n)^2 \le 4$.)

Dividing by $n \log_2 n$ (for $n \ge 2$) and letting $n \to \infty$ gives
$$\lim_{n \to \infty} \frac{f(n)}{n \log_2 n} = 1,$$
that is,
$$f(n) = (1 + o(1))\, n \log_2 n = n \log_2 n + O(n),$$
improving the lower bound of `arXiv:1111.6431v1` from $n - 1$ to $n \log_2 n - (\log_2 e)\, n$ and determining the exact leading asymptotic growth rate of $f(n)$ (with constant $1$). $\blacksquare$

### Remark on the Remaining Lower-Order Term

The upper and lower bounds above differ only in the linear term:
$$-(\log_2 e)\, n \;\le\; f(n) - n \log_2 n \;\le\; n + O(\log n),$$
where $\log_2 e \approx 1.4427$. Determining the exact coefficient of the secondary $O(n)$ term (if a limit exists) is a separate, finer refinement beyond the $n - 1 \le f(n) \le C n \log n$ growth-rate gap posed in `arXiv:1111.6431v1`.
