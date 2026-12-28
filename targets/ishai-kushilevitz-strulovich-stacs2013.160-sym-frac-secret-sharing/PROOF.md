# Refutation of Ideal Fractional Secret Sharing for Symmetric Access Structures

**Target:** `targets/ishai-kushilevitz-strulovich-stacs2013.160-sym-frac-secret-sharing/`
**Primary Source:** Yuval Ishai, Eyal Kushilevitz, and Omer Strulovich, *"Lossy Chains and Fractional Secret Sharing"*, *30th International Symposium on Theoretical Aspects of Computer Science (STACS 2013)*, *LIPIcs* Vol. **20**, pp. 160–171 (`doi:10.4230/LIPIcs.STACS.2013.160`, VoR PDF SHA-256 `dcc40c62bc0446b64ce1a4654019ed6199dd27b3d19a6bd4436bc249414559ad`), Definitions 8–9 (p. 169) and Section 5 (p. 171).

**Status:** Written proof, exact zero-float verification (`verify.py` exit `0`, `ALL_CHECKS_PASSED`), ready for Gate 2 novelty check, independent check, and blind Pro audit.

---

## Verbatim Open Question & Definitions

From Definitions 8–9 (*STACS 2013*, p. 169):

- Let $P = \{p_1, \dots, p_n\}$ be a finite set of parties and $m$ an integer. A function $f : 2^P \to \{0, \dots, m - 1\}$ is a *fractional access structure* if $B \subseteq C \implies f(B) \ge f(C)$ and $f(\emptyset) = m - 1$. It is *symmetric* if $f(B)$ depends only on $|B|$.
- Given a finite secret-domain $S$, a randomized algorithm $D$ outputting a uniformly random $s \in S$ and an $n$-tuple of shares $(s_1, \dots, s_n) \in S_1 \times \dots \times S_n$ is a *fractional secret-sharing scheme realizing $f$ with secret-domain $S$* if there exists a positive integer $k \ge 1$ such that for every $Q \subseteq P$ and every possible share vector $s_Q$ of parties in $Q$ (i.e., $\Pr[S_Q = s_Q] > 0$), the distribution of $s$ conditioned on $S_Q = s_Q$ is uniform over a subset of $S$ of size $f(Q) \cdot k + 1$.
- *"As in the case of traditional secret sharing, we measure the complexity by comparing the size of the biggest share-domain to the size of the secret-domain."* (p. 169)

From Section 5 (*Conclusions and Open Questions*, p. 171):

> *"The most interesting open question regarding the complexity of fractional secret sharing is to settle the case of symmetric fractional access structures, which naturally generalize threshold access structures. While the latter can be realized by an ideal scheme in which the size of each share is equal to the size of the secret (for a sufficiently large secret), we do not know whether an analogous result holds in the fractional domain."*

---

## Main Theorem (Negative Answer — Exact Quantitative Separation)

**Theorem.** Let $n \ge 3$ and $r \ge 2$ be integers, let $P = \{p_1, \dots, p_n\}$, and let $m = r + 1$. Define the symmetric fractional access structure $f_{n,r} : 2^P \to \{0, \dots, r\}$ by
$$f_{n,r}(Q) = \begin{cases} r & \text{if } Q = \emptyset, \\ r - 1 & \text{if } 1 \le |Q| \le n - 1, \\ 0 & \text{if } Q = P. \end{cases}$$
Let $D$ be **any** fractional secret-sharing scheme realizing $f_{n,r}$ (under Definition 9, with **any** positive integer scaling factor $k \ge 1$, **any** finite secret-domain $S$, and **any** joint distribution over shares $S_1 \times \dots \times S_n$, not necessarily uniform). Then $|S| = r k + 1$, and **every** party $i \in \{1, \dots, n\}$ has share-domain size
$$|S_i| \ge \begin{cases} r(r + 1) = r |S| & \text{if } k = 1, \\ (r + 2)\bigl((r - 1)k + 1\bigr) = r |S| + (r - 2)k + 2 > r |S| & \text{if } k \ge 2. \end{cases}$$
In particular:
1. For every $n \ge 3$ and every $r \ge 2$, **no** ideal fractional secret-sharing scheme (with $\max_i |S_i| = |S|$) exists for $f_{n,r}$, for **any** secret-domain size (not even for arbitrarily large $k \ge 1$).
2. Every share requires strictly more bits than the secret: $\lceil \log_2 |S_i| \rceil \ge \lceil \log_2 |S| \rceil + \lfloor \log_2 r \rfloor$ (at least $+1$ bit for $r = 2$, and $\Omega(\log m)$ bits for $r = m - 1$).
3. The bound is **exact (tight)** for all $n \ge 3, r \ge 2$ at $k = 1$ (attaining $|S_i| = r|S|$), and for $n = 3, r = 2$ at $k = 2$ (attaining $|S_i| = 12 = 2|S| + 2$).

---

## Proof

Write $S = \{0, 1, \dots, |S| - 1\}$ without loss of generality. Applying Definition 9 to $Q = \emptyset$ (where the empty share vector occurs with probability $1$ and $s$ is uniform on $S$) yields $|S| = f_{n,r}(\emptyset) k + 1 = rk + 1$. Set
$$N := (r - 1)k + 1.$$
Note that $k \ge 1$ and $r \ge 2$ imply $2 \le N < rk + 1 = |S|$.

For each party $i \in \{1, \dots, n\}$, let $S_i^+ := \{u \in S_i : \Pr[S_i = u] > 0\}$ be the set of active shares, and for each $u \in S_i^+$, define the conditional secret support
$$B_i(u) := \mathrm{supp}(s \mid S_i = u) = \{x \in S : \Pr[s = x \mid S_i = u] > 0\}.$$
By Definition 9 applied to $Q = \{i\}$, we have $|B_i(u)| = f_{n,r}(\{i\}) k + 1 = N$, and $\Pr[s = x \mid S_i = u] = 1/N$ for every $x \in B_i(u)$ (and $0$ for $x \notin B_i(u)$).

### Step 1: Every active share tuple agrees on a single block $B$ of size $N$

Let $(u_1, \dots, u_n) \in S_1 \times \dots \times S_n$ be any active share vector, i.e., $\Pr[S_1 = u_1, \dots, S_n = u_n] > 0$. Fix any two distinct indices $i, j \in \{1, \dots, n\}$. Since $n \ge 3$, we have $|\{i, j\}| = 2 \le n - 1$, so $f_{n,r}(\{i, j\}) = r - 1$. Also $\Pr[S_i = u_i, S_j = u_j] \ge \Pr[S_1 = u_1, \dots, S_n = u_n] > 0$, so by Definition 9 applied to $Q = \{i, j\}$, the set
$$J := \mathrm{supp}(s \mid S_i = u_i, S_j = u_j)$$
has cardinality $f_{n,r}(\{i, j\}) k + 1 = N$. For every $x \in J$,
$$\Pr[s = x, S_i = u_i] \ge \Pr[s = x, S_i = u_i, S_j = u_j] > 0,$$
and since $\Pr[S_i = u_i] > 0$, this gives $x \in B_i(u_i)$. Hence $J \subseteq B_i(u_i)$. Because both finite sets $J$ and $B_i(u_i)$ have the exact same cardinality $N$, we conclude $B_i(u_i) = J$. By symmetry, $B_j(u_j) = J$ as well, so
$$B_i(u_i) = B_j(u_j) \qquad \text{for all } i, j \in \{1, \dots, n\}.$$

Let $\mathcal{B} := \{B_1(u) : u \in S_1^+\}$ be the family of distinct blocks attained by party $1$, and set $b := |\mathcal{B}|$. For every $i \in \{1, \dots, n\}$ and every $u \in S_i^+$, there exists an active full tuple $(u_1, \dots, u_n)$ with $u_i = u$, whence $B_i(u) = B_1(u_1) \in \mathcal{B}$; conversely, every $B \in \mathcal{B}$ occurs in some active full tuple, so $\{B_i(u) : u \in S_i^+\} = \mathcal{B}$ for all $i$.

### Step 2: Exact marginal block weights

For each $B \in \mathcal{B}$, define
$$p_B := \Pr[B_1(S_1) = B] = \sum_{\substack{u \in S_1^+ \\ B_1(u) = B}} \Pr[S_1 = u] > 0.$$
Then $\sum_{B \in \mathcal{B}} p_B = \sum_{u \in S_1^+} \Pr[S_1 = u] = 1$. For every secret $x \in S$, uniformity of $s$ and uniformity of $s \mid S_1 = u$ on $B_1(u)$ give
$$\frac{1}{|S|} = \Pr[s = x] = \sum_{u \in S_1^+} \Pr[S_1 = u] \Pr[s = x \mid S_1 = u] = \sum_{B \in \mathcal{B} : x \in B} \frac{p_B}{N},$$
and therefore
$$\sum_{B \in \mathcal{B} : x \in B} p_B = \frac{N}{|S|} = \frac{(r - 1)k + 1}{rk + 1} \qquad \text{for every } x \in S. \tag{1}$$

### Step 3: Lower bound on the number of blocks $b = |\mathcal{B}|$

Fix any $B \in \mathcal{B}$. Because $|B| = N < |S|$, the set $S \setminus B$ is nonempty; pick any $x_B \in S \setminus B$. Applying (1) to $x_B$ gives
$$\frac{N}{|S|} = \sum_{B' \in \mathcal{B} : x_B \in B'} p_{B'} \le \sum_{B' \in \mathcal{B} \setminus \{B\}} p_{B'} = 1 - p_B,$$
so
$$p_B \le 1 - \frac{N}{|S|} = \frac{|S| - N}{|S|} = \frac{k}{|S|} \qquad \text{for every } B \in \mathcal{B}. \tag{2}$$

Now fix any $x \in S$, and let $d(x) := |\{B \in \mathcal{B} : x \in B\}|$. Combining (1) and (2) gives
$$\frac{(r - 1)k + 1}{|S|} = \sum_{B \in \mathcal{B} : x \in B} p_B \le d(x) \cdot \frac{k}{|S|}.$$
Multiplying by $|S| > 0$ yields $d(x) \cdot k \ge (r - 1)k + 1 > (r - 1)k$, and since $k \ge 1$ and $d(x), r$ are integers,
$$d(x) \ge r \qquad \text{for every } x \in S.$$

Double counting pairs $(x, B) \in S \times \mathcal{B}$ with $x \in B$ yields
$$b \cdot N = \sum_{B \in \mathcal{B}} |B| = \sum_{x \in S} d(x) \ge r |S| = r(rk + 1). \tag{3}$$

- For $k = 1$, $N = r$ and $|S| = r + 1$, so (3) gives $b \ge r + 1$ and $b N \ge r(r + 1) = r|S|$.
- For every $k \ge 2$, compute directly:
  $$(r + 1) N = (r + 1)\bigl((r - 1)k + 1\bigr) = (r^2 - 1)k + r + 1 = r(rk + 1) + (1 - k) < r(rk + 1) = r|S|.$$
  Since $b$ is an integer and $b N \ge r |S| > (r + 1) N$ with $N > 0$, we must have $b \ge r + 2$, and therefore
  $$b N \ge (r + 2)\bigl((r - 1)k + 1\bigr) = (r^2 + r - 2)k + r + 2 = r(rk + 1) + (r - 2)k + 2 = r|S| + (r - 2)k + 2 > r|S|.$$

### Step 4: Each block requires at least $N$ distinct shares per party

Fix any party $i \in \{1, \dots, n\}$ and any block $B \in \mathcal{B}$. Since $\{B_i(u) : u \in S_i^+\} = \mathcal{B}$, there exists an active full tuple $(u_1, \dots, u_n)$ with $B_i(u_i) = B$. Write $u_{-i} := (u_j)_{j \ne i}$ for the share vector of the coalition $Q := P \setminus \{p_i\}$ of size $n - 1$. Then $\Pr[S_Q = u_{-i}] > 0$, and by Step 1 every active $u \in S_i^+$ occurring together with $u_{-i}$ (i.e., satisfying $\Pr[S_i = u, S_Q = u_{-i}] > 0$) satisfies $B_i(u) = B_j(u_j) = B$ (choosing any $j \ne i$), so $u$ lies in
$$S_i^+(B) := \{u \in S_i^+ : B_i(u) = B\}.$$

By Definition 9 applied to $Q = P \setminus \{p_i\}$ ($f_{n,r}(Q) = r - 1$), the support $L := \mathrm{supp}(s \mid S_Q = u_{-i})$ has cardinality $N$. For each $x \in L$, we have $\Pr[s = x, S_Q = u_{-i}] > 0$, so there exists at least one $u_x \in S_i^+$ with $\Pr[s = x, S_i = u_x, S_Q = u_{-i}] > 0$. As shown above, $u_x \in S_i^+(B)$. Moreover, by Definition 9 applied to $P$ ($f_{n,r}(P) = 0$), $|\mathrm{supp}(s \mid S_i = u_x, S_Q = u_{-i})| = 0 \cdot k + 1 = 1$. Thus if $x, x' \in L$ satisfy $u_x = u_{x'}$, both $x$ and $x'$ belong to the singleton set $\mathrm{supp}(s \mid S_i = u_x, S_Q = u_{-i})$, forcing $x = x'$. Hence $x \mapsto u_x$ is an injection from $L$ into $S_i^+(B)$, yielding
$$|S_i^+(B)| \ge |L| = N.$$

Since $u \mapsto B_i(u)$ is a well-defined function on $S_i^+$, the sets $\{S_i^+(B) : B \in \mathcal{B}\}$ are pairwise disjoint subsets of $S_i^+ \subseteq S_i$. Summing over $B \in \mathcal{B}$ gives
$$|S_i| \ge |S_i^+| = \sum_{B \in \mathcal{B}} |S_i^+(B)| \ge b \cdot N.$$
Combining with Step 3 proves the claimed lower bound for all $i \in \{1, \dots, n\}$ and all $k \ge 1$. $\blacksquare$

### Remark: Independence from the "$+1$" Convention and Share-Entropy Lower Bound

The exact same four-step argument works verbatim for **any** integers $1 < N < M$ and **any** scheme on a uniform secret domain $S$ of size $M$ whose conditional secret distribution given any active coalition $Q$ is uniform on a subset of size $N$ for $1 \le |Q| \le n - 1$ ($n \ge 3$) and size $1$ for $Q = P$:
- Step 2 gives $\sum_{B \in \mathcal{B} : x \in B} p_B = N/M$ for all $x \in S$, and Step 3 gives $p_B \le (M - N)/M$ for all $B \in \mathcal{B}$, hence $d(x) \ge \lceil N / (M - N) \rceil$ and $b N \ge \lceil N / (M - N) \rceil \cdot M$.
- Step 4 gives $|S_i^+(B)| \ge N$, so every party satisfies
  $$|S_i| \ge \left\lceil \frac{N}{M - N} \right\rceil M.$$
  In particular, even under the ratio convention $\max(1, f(Q)\cdot k)$ (without the $+1$ in Definition 9), taking $f_{n,r}$ with $n \ge 3, r \ge 3$ ($M = rk$, $N = (r - 1)k$) yields $|S_i| \ge (r - 1)|S| \ge 2|S| > |S|$ for **every** $k \ge 1$.
- **Shannon entropy of shares:** Because $B_i(S_i) = B_1(S_1)$ with probability $1$ (Step 1), $B_i(S_i)$ is a deterministic function of both $S_i$ and $S_Q$ ($Q = P \setminus \{p_i\}$). Therefore, in bits,
  $$H(S_i) = H(B_i(S_i)) + H(S_i \mid B_i(S_i)) \ge \sum_{B \in \mathcal{B}} p_B \log_2 \frac{1}{p_B} + H(S_i \mid B_i(S_i), S_Q).$$
  Using $p_B \le (M - N)/M$ and $H(S_i \mid B_i(S_i), S_Q) = H(S_i \mid S_Q) \ge I(S_i; s \mid S_Q) = H(s \mid S_Q) - H(s \mid S_i, S_Q) = \log_2 N$, we obtain
  $$H(S_i) \ge \log_2 \frac{M}{M - N} + \log_2 N = H(S) + \log_2 \frac{N}{M - N}.$$
  For $f_{n,r}$ under Definition 9, $H(S_i) \ge H(S) + \log_2\!\bigl(r - 1 + \frac{1}{k}\bigr) > H(S)$ for all $r \ge 2, k \ge 1$ (and under $\max(1, f(Q)k)$ for $r \ge 3$, $H(S_i) \ge H(S) + \log_2(r - 1) \ge H(S) + 1$).

---

## Tightness Constructions

1. **All $n \ge 3$, $r \ge 2$ at $k = 1$ ($|S| = r + 1$, $N = r$, $|S_i| = r(r + 1) = r|S|$):**
   Let $S = \{0, \dots, r\}$, and let $\mathcal{B} = \{S \setminus \{z\} : z \in S\}$ be all $r + 1$ subsets of size $r$. Sample $z \in S$ uniformly, let $B = S \setminus \{z\}$ be ordered in increasing order as $(e_0, \dots, e_{r-1})$, sample $j \in \{0, \dots, r - 1\}$ uniformly, set $s := e_j$, sample $a_1, \dots, a_{n-1} \in \{0, \dots, r - 1\}$ independently and uniformly, set $a_n := (j - \sum_{t=1}^{n-1} a_t) \bmod r$, and output share $s_i := (z, a_i) \in S \times \{0, \dots, r - 1\}$ for each $i \in \{1, \dots, n\}$.
   - Each share domain has size $(r + 1)r = r|S|$.
   - For $Q = \emptyset$: for each $j$, $e_j$ hits every element of $S$ equally often ($r$ times over $z \in S$), so $s$ is uniform on $S$ (size $r + 1$).
   - For $1 \le |Q| \le n - 1$: $s_Q$ reveals $z$ (hence $B = S \setminus \{z\}$ of size $r$) and $|Q|$ shares of an additive $(n, n)$-threshold scheme over $\mathbb{Z}_r$ hiding $j$, so $j$ (and thus $s = e_j$) is uniform on $B$ (size $r = (r-1)\cdot 1 + 1$).
   - For $Q = P$: $s_P$ reveals $z$ and $j = \sum_{i=1}^n a_i \bmod r$, determining $s = e_j$ uniquely (size $1$).

2. **Exact tightness for $n = 3, r = 2$ at $k = 2$ ($|S| = 5$, $N = 3$, $b = 4$, $|S_i| = 12 = 2|S| + 2$):**
   Let $S = \{0, 1, 2, 3, 4\}$ and take the $4$ blocks $B_0 = \{0,1,2\}$ (weight $2/5$), $B_1 = \{0,3,4\}$, $B_2 = \{1,3,4\}$, $B_3 = \{2,3,4\}$ (weight $1/5$ each). Each $x \in S$ receives total probability $(1/3) \cdot (3/5) = 1/5$ (exact uniform!). Within each chosen block $B_\ell$ (sorted ascending), share the index $j \in \{0, 1, 2\}$ via additive $(3, 3)$-sharing mod $3$, outputting $s_i = (\ell, a_i)$ with $|S_i| = 4 \times 3 = 12$. (Note this also demonstrates that non-uniform block/share distributions achieve the bound.)

---

## Verification

Command: `.venv/bin/python -B -W error -u targets/ishai-kushilevitz-strulovich-stacs2013.160-sym-frac-secret-sharing/verify.py`

Checks:
1. Strict AST self-audit (imports `['ast', 'sys']`, pure integer `+`, `-`, `*` only; zero floats, divisions, modulo, powers, bitwise, or shift ops).
2. Exact integer verification of inequalities (1)–(3) and the $k = 1$ vs. $k \ge 2$ block lower bounds for all $r \in \{2, \dots, 6\}$ and $k \in \{1, \dots, 50\}$.
3. Exhaustive subset-by-subset verification (all $Q \subseteq P$ and all active share vectors $s_Q$) of the tight $k = 1$ construction for $(n, r) \in \{(3, 2), (3, 3), (3, 4), (4, 2)\}$ and of the tight non-uniform $k = 2$ construction for $(n, r) = (3, 2)$ ($|S| = 5, |S_i| = 12$).
4. Exhaustive proof check at $(r = 2, k = 2)$ verifying all $\binom{10}{3} = 120$ triples of $3$-subsets of $\{0,1,2,3,4\}$ fail the degree-$\ge 2$ condition.

---

## Scope and Non-Claims

- **Established:** Under IKS (*STACS 2013*) Definition 9 (exact conditional-support size $f(Q)\cdot k + 1$ with finite secret domain $S$ and share domains $S_i$), ideal fractional secret sharing ($\max_i |S_i| = |S|$) is **impossible** for all symmetric structures $f_{n,r}$ ($n \ge 3$, $r \ge 2$), for **every** scaling factor $k \ge 1$ (indeed $|S_i| \ge r|S|$ for all $k \ge 1$, and $|S_i| \ge r|S| + (r-2)k + 2 > r|S|$ for all $k \ge 2$, forcing strictly more bits than the secret).
- **Not established:**
  - The Shannon-entropy relaxation (`H(S | S_Q) = α(|Q|) H(S)`, Farràs–Hansen–Kaced–Padró *CRYPTO 2014* / *Algorithmica 2017*, Yoshida–Fujiwara–Fossorier *IEEE TIT 2019*), where $(r, r-1, \dots, r-1, 0)$ *does* admit information ratio $1$: sharing $r - 1$ field elements with $(n, n)$-threshold and broadcasting $1$ field element gives $|S| = |S_i| = q^r$ and conditional support size $q^{r-1} = |S|^{(r-1)/r}$ (so $H(S|S_Q) = \frac{r-1}{r} H(S)$), which is exponential-scale in $f(Q)$ rather than Definition 9's linear support size $f(Q)\cdot k + 1$.
  - Strictly decreasing symmetric profiles $f(0) > f(1) > \dots > f(n)$.
  - Whether asymptotic share-bit ratio $\inf_k \max_i \frac{\log |S_i|}{\log |S|} = 1$ holds for every fixed symmetric $f$ (note for fixed $f_{n,r}$, $\frac{\log(r|S|)}{\log|S|} \to 1$ as $k \to \infty$ — our bound separates $|S_i|$ from $|S|$ by a multiplicative factor $r$ for every $k \ge 1$, not by a polynomial exponent $|S|^{1+c}$).
  - This proof is not externally peer-reviewed and not formalized in Lean 4.
