# Exact $\Omega(n^{4/3})$ Lower Bound for Synchronizing Automata with a Letter of Small Rank (Volkov Item A7)

**Primary-source problem:** M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026; `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`), §2 Item **A7** (lines `423–433`), referencing J.-E. Pin (1978b) and M. V. Berlinkov & M. Szykuła (2016, Corollary 13). Class **A7** consists of synchronizing DFAs $\langle Q, \Sigma \rangle$ having a letter $c \in \Sigma$ with $|Q \cdot c| \le \sqrt[3]{6|Q| - 6}$. The upper bound is $(n - 1)^2$; the lower bound is listed as **Unknown**.

*(Honest scope: we establish the first superlinear lower bound $\Omega(n^{4/3})$ — indeed $(6^{1/3} - o(1))\, n^{4/3}$, and $(1 - o(1))\, n \log_2 n$ under Pin's stricter bound $|Q \cdot c| \le 1 + \log_2 n$ — via a binary, strongly connected, circular family whose reset threshold we compute exactly. Closing the gap between $\Omega(n^{4/3})$ and $(n - 1)^2$ remains open.)*

---

## Construction

For integers $r \ge 2$ and $k \ge 1$, set $n := k r + 1$ and define the binary DFA $\mathcal{A}_{r, k} := \langle Q, \{a, c\} \rangle$ on $Q := \{0, 1, \dots, n - 1\}$ by
$$i \cdot a := (i + 1) \bmod n, \qquad i \cdot c := i \bmod r \in \{0, 1, \dots, r - 1\}.$$
Immediately:
1. $a$ is a single $n$-cycle, so $\mathcal{A}_{r, k}$ is **circular** and hence **strongly connected**.
2. $Q \cdot c = \{0, 1, \dots, r - 1\}$ has cardinality $r$, and $c$ is idempotent ($i \cdot c = i$ for all $i \in \{0, \dots, r - 1\}$).

---

## Theorem 1 (Exact Reset Threshold)

*For all integers $r \ge 2$ and $k \ge 1$ ($n = kr + 1$), the DFA $\mathcal{A}_{r, k}$ is synchronizing with exact reset threshold*
$$\mathrm{rt}(\mathcal{A}_{r, k}) = (r - 1) n + 1.$$

### Proof

**Upper bound ($\le$).**
Consider the word $w^* := c (a^{n - 1} c)^{r - 1}$ of length $1 + (r - 1) n$. First $Q \cdot c = \{0, 1, \dots, r - 1\}$. We claim by induction on $j = 0, 1, \dots, r - 1$ that $S_j := Q \cdot c (a^{n - 1} c)^j = \{0, 1, \dots, r - 1 - j\}$. The base $j = 0$ holds. For $j < r - 1$, on $x \in S_j$:
- If $x = 0$: $0 \cdot a^{n - 1} = n - 1 = k r$, so $0 \cdot a^{n - 1} c = 0$.
- If $1 \le x \le r - 1 - j$: $x \cdot a^{n - 1} = x - 1 \in \{0, \dots, r - 2 - j\}$, so $x \cdot a^{n - 1} c = x - 1$.

Thus $S_{j + 1} = \{0\} \cup \{0, \dots, r - 2 - j\} = \{0, \dots, r - 1 - (j + 1)\}$. At $j = r - 1$, $S_{r - 1} = \{0\}$, so $w^*$ is a reset word of length $(r - 1) n + 1$.

**Lower bound ($\ge$).**
Let $w$ be a shortest reset word for $\mathcal{A}_{r, k}$.
- Since $a$ is a bijection on $Q$, $w$ cannot end in $a$ (stripping a trailing $a$ preserves rank $1$), and $w$ must contain at least one $c$.
- Writing $w = a^{s} c u$ ($s \ge 0$), since $Q \cdot a^s = Q$, the word $c u$ also resets $\mathcal{A}_{r, k}$, so by minimality $s = 0$ and $w$ starts with $c$.
- Since $c^2 = c$ and $a^n = \mathrm{id}$, any block of consecutive $a$'s between two $c$'s has length $t$ satisfying $1 \le t \le n - 1$ (if $t = 0$, $c^2$ shortens to $c$; if $t \ge n$, reducing $t$ by $n$ preserves the action).

Hence $w = c\, a^{t_1} c\, a^{t_2} c \cdots a^{t_m} c$ with $m \ge 1$ and $1 \le t_j \le n - 1$ for all $j$, so $|w| = 1 + \sum_{j = 1}^m (t_j + 1)$.

Define the cyclic arc $[p, q]_{\mathbb{Z}_r} := \{p, p + 1, \dots, q\} \pmod r$ of length $\ell(p, q) := (q - p) \bmod r \in \{0, \dots, r - 1\}$. For every pair $(p, q) \in \{0, \dots, r - 1\}^2$ with $\ell(p, q) \ge 1$, set
$$f(p, q) := \ell(p, q) \cdot n + \mathrm{off}(p, q), \qquad \mathrm{off}(p, q) := \begin{cases} -p & \text{if } p < q, \\ r - p + 1 & \text{if } p > q. \end{cases}$$
*(Observe that $\ell(p, q) = q - p$ when $p < q$, and $\ell(p, q) = r + q - p$ when $p > q$; in particular $f(p, q) \ge n - (r - 1) > 0$ since $n = kr + 1 \ge r + 1$.)*

Define the potential $\Phi$ on nonempty subsets $S \subseteq \{0, \dots, r - 1\}$ by
$$\Phi(S) := \begin{cases} 0 & \text{if } |S| = 1, \\ \min\{ f(p, q) : p, q \in \{0, \dots, r - 1\},\; p \ne q,\; S \subseteq [p, q]_{\mathbb{Z}_r} \} & \text{if } |S| \ge 2. \end{cases}$$

**Claim 1 (Initial value).** $\Phi(\{0, \dots, r - 1\}) = (r - 1) n$.
*Proof.* Any arc $[p, q]_{\mathbb{Z}_r}$ containing all of $\mathbb{Z}_r$ must have $\ell(p, q) = r - 1$. If $p = 0, q = r - 1$, then $f(0, r - 1) = (r - 1) n + 0 = (r - 1) n$. If $p \ge 1$, then $q = p - 1 < p$, so $f(p, q) = (r - 1) n + (r - p + 1) \ge (r - 1) n + 2 > (r - 1) n$. $\blacksquare$

**Claim 2 (1-Lipschitz step bound).** For every $S \subseteq \{0, \dots, r - 1\}$ with $|S| \ge 2$ and every $t \in \{1, \dots, n - 1\}$, letting $S' := S \cdot a^t c \subseteq \{0, \dots, r - 1\}$, we have
$$\Phi(S) - \Phi(S') \le t + 1.$$

*Proof.* We analyze the action of $a^t c$ on $x \in S$:
- **Case 1: $1 \le t \le n - r$.**
  For all $x \in \{0, \dots, r - 1\}$, $0 < x + t \le n - 1$, so $x \cdot a^t c = (x + t) \bmod r$. This is a bijection on $\mathbb{Z}_r$, so $|S'| = |S| \ge 2$. Write $t = q r + u$ with $q \ge 0$ and $0 \le u \le r - 1$; note $u \le t$. Let $(p', q')$ achieve $\Phi(S') = f(p', q')$ with $S' \subseteq [p', q']_{\mathbb{Z}_r}$ and $\ell' := \ell(p', q') \ge 1$. Set $p := (p' - u) \bmod r$ and $q := (q' - u) \bmod r$; then $S \subseteq [p, q]_{\mathbb{Z}_r}$ and $\ell(p, q) = \ell'$, so $\Phi(S) - \Phi(S') \le \mathrm{off}(p, q) - \mathrm{off}(p', q')$. Checking all relative positions of $u$ with respect to $p', q'$:
  - $p' \ge u, p' < q'$: $p = p' - u < q' - u = q$, so $\mathrm{off}(p, q) - \mathrm{off}(p', q') = -(p' - u) + p' = u \le t + 1$.
  - $p' \ge u, p' > q', q' \ge u$: $p = p' - u > q' - u = q$, so diff $= (r - p' + u + 1) - (r - p' + 1) = u \le t + 1$.
  - $p' \ge u, p' > q', q' < u$: $p = p' - u < r - u \le r + q' - u = q$, so diff $= -(p' - u) - (r - p' + 1) = u - r - 1 < 0 < t + 1$.
  - $p' < u, p' < q', q' \ge u$: $p = r + p' - u > q' - u = q$ (since $q' < r$), so diff $= (r - (r + p' - u) + 1) - (-p') = u + 1 \le t + 1$.
  - $p' < u, p' < q', q' < u$: $p = r + p' - u < r + q' - u = q$, so diff $= -(r + p' - u) + p' = u - r < 0 < t + 1$.
  - $p' < u, p' > q'$: $q' < p' < u$, so $p = r + p' - u > r + q' - u = q$, so diff $= (r - (r + p' - u) + 1) - (r - p' + 1) = u - r < 0 < t + 1$.

  In every subcase, $\Phi(S) - \Phi(S') \le t + 1$.

- **Case 2: $n - r + 1 \le t \le n - 1$.**
  Set $d := n - t \in \{1, \dots, r - 1\}$, so $t + 1 = n - d + 1$. Partition $S$ into $L := S \cap \{0, \dots, d - 1\}$ and $R := S \cap \{d, \dots, r - 1\}$. Since $n = kr + 1$:
  - For $x \in L$: $x + t = x + n - d < n$, so $x \cdot a^t c = (x + 1 - d) \bmod r$.
  - For $x \in R$: $x + t - n = x - d \in \{0, \dots, r - 1 - d\}$, so $x \cdot a^t c = (x - d) \bmod r$.

  Thus $T' := (S' + d) \bmod r = (L + 1) \cup R$, where $L + 1 \subseteq \{1, \dots, d\}$ and $R \subseteq \{d, \dots, r - 1\}$. Notice that $x \mapsto x + 1$ on $L$ and $x \mapsto x$ on $R$ are injective and their images meet at most in $\{d\}$.

  - **Subcase 2.0 ($|S'| = 1$).** Then $|T'| = 1$. Since $|S| \ge 2$ and $|T'| \ge |L| + |R| - 1 = |S| - 1$, we must have $|S| = 2$ and $(L + 1) \cap R = \{d\}$, forcing $L = \{d - 1\}$ and $R = \{d\}$, i.e., $S = \{d - 1, d\}$. Thus $\Phi(S) - \Phi(S') \le f(d - 1, d) - 0 = n - (d - 1) = n - d + 1 = t + 1$.

  - **Subcase 2.1 ($|S'| \ge 2$).** Let $(p', q')$ achieve $\Phi(S') = f(p', q')$ with $S' \subseteq [p', q']_{\mathbb{Z}_r}$ and $\ell' := \ell(p', q') \ge 1$. Note that we may assume **$p', q' \in S'$** (if $p' \notin S'$, advancing $p'$ by $1 \bmod r$ strictly decreases $\ell$ by $1$ and changes $\mathrm{off}$ by at most $0$ [from $-p'$ to $-p'-1$, from $r-p'+1$ to $r-p'$, or from $2$ to $0$], lowering $f$; if $q' \notin S'$, retreating $q'$ by $1 \bmod r$ strictly decreases $\ell$ by $1$ and changes $\mathrm{off}$ by at most $0$ [if $q' = 0 \to r - 1$, $p' < r - 1$ turns $\mathrm{off}$ from $r - p' + 1$ to $-p'$], lowering $f$).
    Set $\tilde{p} := (p' + d) \bmod r$ and $\tilde{q} := (q' + d) \bmod r$, so $\tilde{p}, \tilde{q} \in T' \subseteq [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r}$ and $\ell(\tilde{p}, \tilde{q}) = \ell'$. Also note that every element of $\{0, \dots, r - 1\} \setminus [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r}$ is absent from $T'$. In particular, if $y \in \{1, \dots, d\} \setminus [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r}$, then $y - 1 \notin L$, and since $y - 1 \in \{0, \dots, d - 1\}$, we have $y - 1 \notin S$.

    We exhibit $(p, q)$ with $p \ne q$, $S \subseteq [p, q]_{\mathbb{Z}_r}$, and $f(p, q) - f(p', q') \le n - d + 1$ in every case:

    1. **$\tilde{p} < \tilde{q}$ and $p' + d < r$** (so $\tilde{p} = p' + d \ge d \ge 1$).
       Since $\tilde{p} \ge 1$, every $x \in L$ has $x + 1 \in [\tilde{p}, \tilde{q}] \implies x \in [\tilde{p} - 1, \tilde{q} - 1] \subseteq [\tilde{p} - 1, \tilde{q}]$, and every $x \in R$ has $x \in [\tilde{p}, \tilde{q}] \subseteq [\tilde{p} - 1, \tilde{q}]$. Choose $(p, q) := (\tilde{p} - 1, \tilde{q})$: then $0 \le p < q \le r - 1$ and $\ell(p, q) = \ell' + 1$, so $f(p, q) = (\ell' + 1) n - (\tilde{p} - 1) = (\ell' + 1) n - p' - d + 1$. Since $\mathrm{off}(p', q') \ge -p'$ (both when $p' < q'$, giving $-p'$, and when $p' > q'$, giving $r - p' + 1 > -p'$), we get
       $$f(p, q) - f(p', q') \le n - d + 1.$$

    2. **$\tilde{p} < \tilde{q}$ and $p' + d \ge r$** (so $\tilde{p} = p' + d - r$).
       - If $p' < q'$: then $q' + d > p' + d \ge r$, so $\tilde{q} = q' + d - r < d$ (since $q' \le r - 1$). Thus $R = \emptyset$ (as $R \subseteq [\tilde{p}, \tilde{q}] \cap \{d, \dots, r - 1\} = \emptyset$) and $S = L$. Since $|S| \ge |S'| \ge 2$ and $L + 1 \subseteq [\tilde{p}, \tilde{q}] \cap \{1, \dots, d\}$, we have $\tilde{p} \ge 1$ (if $\tilde{p} = 0$, $L + 1 \subseteq [1, \tilde{q}]$, so $L \subseteq [0, \tilde{q} - 1]$, and taking $(p, q) := (0, \tilde{q} - 1)$ has $\ell = \ell' - 1$ and $f(p, q) - f(p', q') = -n + p' < 0 < n - d + 1$). Taking $(p, q) := (\tilde{p} - 1, \tilde{q} - 1)$ gives $0 \le p < q \le r - 1$, $S = L \subseteq [p, q]$, $\ell(p, q) = \ell'$, and
         $$f(p, q) - f(p', q') = -(\tilde{p} - 1) - (-p') = r - d + 1 \le n - d + 1$$
         (using $n \ge r + 1$).
       - If $p' > q'$: then $\mathrm{off}(p', q') = r - p' + 1$. Note that $0 \in [\tilde{p}, \tilde{q}]$ only if $\tilde{p} = 0$.
         - If $\tilde{p} = 0$: then $L + 1 \subseteq [1, \tilde{q}]$ (so $L \subseteq [0, \tilde{q} - 1] \subseteq [0, \tilde{q}]$) and $R \subseteq [0, \tilde{q}]$. Choose $(p, q) := (0, \tilde{q})$: $\ell(p, q) = \ell'$, $\mathrm{off}(p, q) = 0$, so $f(p, q) - f(p', q') = -(r - p' + 1) < 0 < n - d + 1$.
         - If $\tilde{p} \ge 1$: choose $(p, q) := (\tilde{p} - 1, \tilde{q})$ (non-wrapping, $\ell(p, q) = \ell' + 1$, $S \subseteq [p, q]$ as in item 1). Then
           $$f(p, q) - f(p', q') = n - (\tilde{p} - 1) - (r - p' + 1) = n - (p' + d - r - 1) - r + p' - 1 = n - d < n - d + 1.$$

    3. **$\tilde{p} > \tilde{q}$ and $\tilde{p} > d$.**
       Then $\{1, \dots, d\} \cap [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r} = \{1, \dots, \tilde{q}\}$ (empty if $\tilde{q} = 0$), so $L \subseteq \{0, \dots, \tilde{q} - 1\} \subseteq [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r}$, and $R \subseteq \{\tilde{p}, \dots, r - 1\} \subseteq [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r}$. Choose $(p, q) := (\tilde{p}, \tilde{q})$ (wrapping, $\ell(p, q) = \ell'$, $\mathrm{off}(p, q) = r - \tilde{p} + 1$).
       - If $p' + d < r$: $\tilde{p} = p' + d$, and $\mathrm{off}(p', q') \ge -p'$, so $f(p, q) - f(p', q') \le (r - p' - d + 1) - (-p') = r - d + 1 \le n - d + 1$.
       - If $p' + d \ge r$: since $\tilde{q} < \tilde{p} = p' + d - r$, we cannot have $p' < q'$ (else $q' + d > p' + d \ge r$, giving $\tilde{q} = q' + d - r > \tilde{p}$). Hence $p' > q'$, $\mathrm{off}(p', q') = r - p' + 1$, and $f(p, q) - f(p', q') = (r - (p' + d - r) + 1) - (r - p' + 1) = r - d < n - d + 1$.

    4. **$\tilde{p} > \tilde{q}$ and $\tilde{q} \ge d$.**
       Then $\{1, \dots, d\} \subseteq \{1, \dots, \tilde{q}\}$, so $L \subseteq \{0, \dots, d - 1\} \subseteq \{0, \dots, \tilde{q}\} \subseteq [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r}$, while $R \subseteq [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r}$ automatically. Choose $(p, q) := (\tilde{p}, \tilde{q})$ (wrapping, $\ell(p, q) = \ell'$). By the exact same two lines as item 3, $f(p, q) - f(p', q') \le r - d + 1 \le n - d + 1$.

    5. **$\tilde{p} > \tilde{q}$ and $\tilde{q} < \tilde{p} \le d$.**
       Then $\tilde{q} + 1 \in \{1, \dots, d\} \setminus [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r}$ (in fact the entire interval $\{\tilde{q} + 1, \dots, \tilde{p} - 1\}$ is disjoint from $T'$ and contained in $\{1, \dots, d - 1\}$!). Therefore $\{\tilde{q}, \dots, \tilde{p} - 2\} \cap L = \emptyset$, hence $\{\tilde{q}, \dots, \tilde{p} - 2\} \cap S = \emptyset$!
       Consequently $S \subseteq [\tilde{p} - 1, (\tilde{q} - 1) \bmod r]_{\mathbb{Z}_r}$ (note $\tilde{p} - 1 \ge 0$ since $\tilde{p} > \tilde{q} \ge 0$):
       indeed, any $x \in L$ has $x + 1 \in T' \subseteq [\tilde{p}, \tilde{q}]_{\mathbb{Z}_r}$ and $x + 1 \in \{1, \dots, d\}$, so either $x + 1 \in \{1, \dots, \tilde{q}\}$ (giving $x \in \{0, \dots, \tilde{q} - 1\}$; empty if $\tilde{q} = 0$) or $x + 1 \in \{\tilde{p}, \dots, d\}$ (giving $x \in \{\tilde{p} - 1, \dots, d - 1\}$), while any $x \in R$ has $x \in \{d, \dots, r - 1\} \subseteq \{\tilde{p} - 1, \dots, r - 1\}$.
       Hence $S \subseteq \{\tilde{p} - 1, \dots, r - 1\} \cup \{0, \dots, \tilde{q} - 1\} = [\tilde{p} - 1, (\tilde{q} - 1) \bmod r]_{\mathbb{Z}_r}$.
       And since $\tilde{p} > \tilde{q}$ and $\ell' = r + \tilde{q} - \tilde{p} \ge 1$, the endpoints $p := \tilde{p} - 1$ and $q := (\tilde{q} - 1) \bmod r$ are distinct with $\ell(p, q) = \ell'$!
       - If $\tilde{q} = 0$: then $q = r - 1 > p = \tilde{p} - 1$ (non-wrapping!), so $\mathrm{off}(p, q) = -(\tilde{p} - 1) = 1 - \tilde{p}$.
         - Note $q' = (0 - d) \bmod r = r - d$, and since $\tilde{p} \le d$, $p' = (\tilde{p} - d) \bmod r = r + \tilde{p} - d$ (if $\tilde{p} < d$, so $p' > r - d = q'$, giving $\mathrm{off}(p', q') = r - p' + 1 = d - \tilde{p} + 1$) or $p' = 0$ (if $\tilde{p} = d$, so $p' = 0 < q' = r - d$, giving $\mathrm{off}(p', q') = 0$).
         - In the first case ($\tilde{p} < d$): $f(p, q) - f(p', q') = (1 - \tilde{p}) - (d - \tilde{p} + 1) = -d < 0 < n - d + 1$.
         - In the second case ($\tilde{p} = d$): $f(p, q) - f(p', q') = (1 - d) - 0 = 1 - d \le 0 < n - d + 1$.
       - If $\tilde{q} \ge 1$: then $q = \tilde{q} - 1 < \tilde{p} - 1 = p$ (wrapping!), so $\mathrm{off}(p, q) = r - (\tilde{p} - 1) + 1 = r - \tilde{p} + 2$.
         - If $p' + d < r$: then $\tilde{p} = p' + d$, and $\mathrm{off}(p', q') \ge -p'$, so
           $$f(p, q) - f(p', q') \le (r - p' - d + 2) - (-p') = r - d + 2 \le n - d + 1$$
           (using $n \ge r + 1$).
         - If $p' + d \ge r$: as in item 3, $\tilde{q} < \tilde{p} = p' + d - r$ forces $p' > q'$, so $\mathrm{off}(p', q') = r - p' + 1$, giving
           $$f(p, q) - f(p', q') = (r - (p' + d - r) + 2) - (r - p' + 1) = r - d + 1 \le n - d + 1.$$

This exhausts all possibilities and proves Claim 2. $\blacksquare$

Now sum Claim 2 along the reset word $w = c\, a^{t_1} c \cdots a^{t_m} c$, setting $S_0 := Q \cdot c = \{0, \dots, r - 1\}$ and $S_j := S_{j - 1} \cdot a^{t_j} c$ (with $|S_m| = 1$, and by minimality $|S_j| \ge 2$ for all $j < m$):
$$(r - 1) n = \Phi(S_0) - \Phi(S_m) = \sum_{j = 1}^m \big(\Phi(S_{j - 1}) - \Phi(S_j)\big) \le \sum_{j = 1}^m (t_j + 1) = |w| - 1.$$
Hence $|w| \ge (r - 1) n + 1$. Combined with the upper bound $w^*$, we obtain $\mathrm{rt}(\mathcal{A}_{r, k}) = (r - 1) n + 1$. $\square$

---

## Corollaries

**Corollary 1 (Class A7, Strongly Connected & Circular).**
*For every $r \ge 2$ and every $k \ge \lceil (r^3 + 6) / (6r) \rceil$ ($n := kr + 1$), the binary, circular, strongly connected DFA $\mathcal{A}_{r, k}$ belongs to class **A7** (since $|Q \cdot c| = r \le \sqrt[3]{6n - 6}$) and has exact reset threshold $\mathrm{rt}(\mathcal{A}_{r, k}) = (r - 1) n + 1$. In particular, for infinitely many $n$ (setting $r := \lfloor \sqrt[3]{6n - 6} \rfloor$ whenever $n \equiv 1 \pmod r$),*
$$\mathfrak{C}_{\mathbf{A7}}(n) \ge (r - 1) n + 1 = (6^{1/3} - o(1))\, n^{4/3}.$$

**Corollary 2 (Class A7, All $n \ge 6$).**
*For every integer $n \ge 6$, set $r := \lfloor \sqrt[3]{6n - 6} \rfloor \ge 2$, $k := \lfloor (n - 1) / r \rfloor \ge 1$, and $m := k r + 1 \in [n - r + 1, n]$. Form $\mathcal{B}_n$ on $\{0, \dots, n - 1\}$ from $\mathcal{A}_{r, k}$ on $\{0, \dots, m - 1\}$ by setting $j \cdot a := 0$ and $j \cdot c := 0$ for all $j \in \{m, \dots, n - 1\}$. Then $\mathcal{B}_n \in \mathbf{A7}$ (since $|Q \cdot c| = r \le \sqrt[3]{6n - 6}$), and because $\{0, \dots, m - 1\}$ is invariant under $\{a, c\}$ while $Q \cdot c = \{0, \dots, r - 1\}$ and $Q \cdot a = \{0, \dots, m - 1\}$, we have*
$$\mathrm{rt}(\mathcal{B}_n) = \mathrm{rt}(\mathcal{A}_{r, k}) = (r - 1) m + 1 \ge (r - 1)(n - r + 1) + 1 = (6^{1/3} - o(1))\, n^{4/3}.$$
*(Indeed, a shortest reset word of $\mathcal{B}_n$ cannot be empty and its first letter maps $Q$ onto either $\{0, \dots, m - 1\}$ [for $a$] or $\{0, \dots, r - 1\}$ [for $c$], reducing directly to $\mathcal{A}_{r, k}$! Note $\mathcal{B}_n$ is binary for all $n \ge 6$, and strongly connected when $n = m$.)*

**Corollary 3 (Pin 1978b Class).**
*Taking $r := \lfloor 1 + \log_2 n \rfloor$ yields binary synchronizing DFAs with $|Q \cdot c| \le 1 + \log_2 n$ and exact reset threshold $\mathrm{rt} = (r - 1) m + 1 = (1 - o(1))\, n \log_2 n$ for all sufficiently large $n$ (and strongly connected circular DFAs whenever $n \equiv 1 \pmod r$).*

---

## Verification

Run `.venv/bin/python -B -W error -u targets/volkov-2508.15655-a7-small-rank/verify.py` (pure Python stdlib, exact integer arithmetic, zero floats, zero `Div`). It checks:
1. Full-$Q$ exact subset BFS confirming $\mathrm{rt}(\mathcal{A}_{r, k}) = (r - 1) n + 1$ on $(r, k) \in \{(2, 1..5), (3, 1..4), (4, 1..3), (5, 1..2)\}$ (up to $n = 16$, plus $\mathbb{Z}_r$ exact weighted Dijkstra confirming $(r - 1) n + 1$ for all $r = 2..10$, $k = 1, 2, 3, 5, 10$).
2. Exhaustive verification of Claim 1 and Claim 2 ($\Phi(S) - \Phi(S') \le t + 1$) and the exact endpoint-minimality reduction ($p', q' \in S'$) across **all** $2^r - 1$ nonempty subsets $S \subseteq \mathbb{Z}_r$ and **all** $t \in \{1, \dots, n - 1\}$ for $r = 2..9$ ($k = 1, 2, 3$).
3. Direct simulation of the explicit reset word $w^* = c (a^{n - 1} c)^{r - 1}$ for $r = 2..20, k = 1..20$, verifying $|w^*| = (r - 1) n + 1$, $|Q \cdot w^*| = 1$, strong connectivity, circularity, and the exact integer inequality $r^3 \le 6n - 6$ for Corollary 1 and Corollary 2 (all $n = 6..200$; plus full-$Q$ BFS on $\mathcal{B}_n$ for $n = 6..18$).
