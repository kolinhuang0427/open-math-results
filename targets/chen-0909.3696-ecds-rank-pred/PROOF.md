# Error-Correcting Data Structures for Sparse Rank and Predecessor

**Target:** Victor Chen, Elena Grigorescu, and Ronald de Wolf, *"Efficient and Error-Correcting Data Structures for Membership and Polynomial Evaluation"*, arXiv:`0909.3696v2` (*STACS 2010*, pp. 203–214, `doi:10.4230/LIPIcs.STACS.2010.2455`; merged with `0802.1471` / `doi:10.4230/LIPIcs.STACS.2009.1802` into the journal version *"Error-Correcting Data Structures"*, *SIAM J. Comput.* 42(1):84–111, 2013, `doi:10.1137/110834949`), **Section 4 ("Conclusion and future work")**.

## Verbatim Open Problem (`0909.3696.src`)

> The problem of computing *rank* within a sparse ordered set is a good target. Suppose we are given a universe $[n]$, some nonnegative integer $s \le n$, and a subset $S \subseteq [n]$ of size at most $s$. The rank problem is to store $S$ compactly so that on input $i \in [n]$, the value $|\{j \in S : j \le i\}|$ can be computed efficiently. For easy information-theoretic reasons, any data structure for this problem needs length at least $\Omega(s\log n)$ and makes $\Omega(\log s)$ bit-probes for each query. If $s = O(\log n)$, one can trivially obtain an error-correcting data structure of optimal length $O(s\log n)$ with $O(\log^2 n)$ bit-probes, which is only quadratically worse than optimal: write down $S$ as a string of $s\log n$ bits, encode it with a good error-correcting code, and read the entire encoding when an index is queried. However, it may be possible to do something smarter and more involved. We leave the construction of near-optimal error-correcting data structures for rank with small $s$ (as well as for related problems such as *predecessor*) as challenging open problems.

*(In Definition 1 of `0909.3696`, a $(t, \delta, \varepsilon, \lambda)$-data structure of length $N$ for $f: D \times Q \to A$ consists of $\mathcal{E}: D \to \{0,1\}^N$ and randomized $\mathcal{D}$ such that for every $x \in D$ and every $w \in \{0,1\}^N$ with $\Delta(w, \mathcal{E}(x)) \le \delta N$: (1) $\mathcal{D}$ makes at most $t$ bit-probes to $w$; (2) $\Pr[\mathcal{D}^w(q) \in \{f(x,q), \perp\}] \ge 1 - \varepsilon$ for every $q \in Q$; (3) $G = \{q \in Q : \Pr[\mathcal{D}^w(q) = f(x,q)] \ge 1 - \varepsilon\}$ has size $\ge (1-\lambda)|Q|$; (4) if $w = \mathcal{E}(x)$, then $G = Q$. All logarithms $\log$ are base $2$.)*

## Main Theorem

Define $\mathrm{rank}_{n,s}(S, i) := |\{j \in S : j \le i\}| \in \{0, \dots, s\}$ and $\mathrm{pred}_{n,s}(S, i) := \max(\{0\} \cup \{j \in S : j \le i\}) \in \{0, \dots, n\}$ for $D = \{S \subseteq [n] : |S| \le s\}$ and $Q = [n]$.

**Theorem 1.** *For every $\varepsilon, \lambda, \eta \in (0, 1)$, there exists $\tau \in (0, 1)$ such that for all integers $n \ge 1$, $0 \le s \le n$, and every $\delta \in [0, \tau]$, both $\mathrm{rank}_{n,s}$ and $\mathrm{pred}_{n,s}$ admit a $(t, \delta, \varepsilon, \lambda)$-error-correcting data structure of length*
$$N = O_{\lambda, \eta}\!\bigl((s \log(n+1))^{1+\eta}\bigr)$$
*and worst-case bit-probe complexity*
$$t = O_{\varepsilon, \eta}\!\left(\log(n+1) \cdot \left(1 + \frac{\log(s+2)}{\log\log(n+4)}\right)\right)$$
*(with $N = 0, t = 0$ when $s = 0$, or dummy $t = 1$ to match Definition 1's $t > 0$). In particular:*
1. *For $s = O(\log n)$ (indeed all $s = (\log n)^{O(1)}$), the probe complexity is $t = O_{\varepsilon, \eta}(\log n)$ and the length is $O_{\lambda, \eta}((s\log n)^{1+\eta})$ — improving the trivial $O(\log^2 n)$-probe bound for $\mathrm{rank}_{n,s}$ by a full $\log n$ factor, and achieving information-theoretically optimal probe complexity $O(\log n)$ (matching the $\lceil \log(n+1) \rceil$ output size) for $\mathrm{pred}_{n,s}$.*
2. *For all $1 \le s \le n$, the length matches Theorem `thm:poly eval` of `0909.3696` ($O((s\log n)^{1+\eta})$) and the probe complexity is at most $O(\log^2 n / \log\log n)$ (exponentially below the trivial $O(s\log n)$ scan for $s = n^{\Omega(1)}$).*
3. *On every constant-rank grid interval (covering at least a $(1-\lambda)$-fraction of $Q = [n]$ under corruption), the decoder makes only $O_\eta(\log n)$ bit-probes.*

The construction is **fully self-contained** given only the two standard coding blocks already stated in `0909.3696`: **Theorem `thm:bghsv`** (BGHSV06 RLDCs) and **Fact `fact:good code`** (asymptotically good binary linear codes). It requires no external fusion-tree / word-RAM multiplication theorems.

---

## Building Block 1: Trie-Projection Static B-Tree (Lemma 1)

Let $b = \lceil \log(n+1) \rceil \ge 16$ and $B = \lfloor \sqrt{b} \rfloor \ge 4$. Fix a nonempty set $S \subseteq [n]$ of size $s' = |S| \le s$. Represent integers in $[n]$ as $b$-bit big-endian binary strings (bit $1$ is MSB, bit $b$ is LSB). For $u, v \in \{0,1\}^b$, let $\mathrm{lcp}(u, v) \in \{0, \dots, b\}$ denote the length of their longest common prefix.

### Local Node Routing Lemma

Let $x_1 < x_2 < \dots < x_k$ ($1 \le k \le B$) be sorted keys in $[n]$. Call a bit position $d \in \{1, \dots, b\}$ *branching* for $\{x_1, \dots, x_k\}$ if there exist $1 \le u < v \le k$ such that $\mathrm{lcp}(x_u, x_v) = d - 1$. Let $D = \{d_1 < \dots < d_r\}$ be the set of all branching positions.

1. **Size bound $|D| \le k - 1$:** In the binary trie of $\{x_1, \dots, x_k\}$ (a rooted binary tree with $k$ leaves), each branching position $d$ corresponds to at least one internal node of degree $2$ at depth $d - 1$. Since there are exactly $k - 1$ internal nodes of degree $2$ in total (and distinct nodes at the same depth share one element of $D$), we have $r = |D| \le k - 1$.
2. **Routing procedure on query $i \in [n]$:** Given only $D$ and the projections $x_t|_D := ((x_t)_{d_1}, \dots, (x_t)_{d_r}) \in \{0,1\}^r$ for all $t \in [k]$:
   - Compute $i|_D \in \{0,1\}^r$ and choose any $j \in [k]$ maximizing $\mathrm{lcp}(i|_D, x_j|_D)$.
   - Read the single full key $x_j \in \{0,1\}^b$ and compute $p := \mathrm{lcp}(i, x_j) \in \{0, \dots, b\}$.
   - If $p = b$, then $i = x_j$; return `EXACT(j)`.
   - Otherwise, let $I := \{t \in [k] : \forall d \in D,\; d \le p \implies (x_t)_d = i_d\}$.
     - If $i_{p+1} = 0$, return `CHILD(min(I) - 1)`.
     - If $i_{p+1} = 1$, return `CHILD(max(I))`.

**Proof of correctness.**
- *Claim A: $p = \max_{t \in [k]} \mathrm{lcp}(i, x_t)$.* Suppose for contradiction that some $t \in [k]$ has $\mathrm{lcp}(i, x_t) > p$. Then $x_t$ agrees with $i$ on bits $1, \dots, p+1$, whereas $x_j$ agrees with $i$ on bits $1, \dots, p$ and disagrees at bit $p+1$. Thus $\mathrm{lcp}(x_t, x_j) = p$, so $p + 1 \in D$. Let $m = |\{d \in D : d \le p\}|$; then $d_{m+1} = p + 1$. Both $x_t|_D$ and $x_j|_D$ agree with $i|_D$ on the first $m$ coordinates, while $(x_t)_{d_{m+1}} = i_{p+1} \ne (x_j)_{d_{m+1}}$. Hence $\mathrm{lcp}(i|_D, x_t|_D) \ge m + 1 > m = \mathrm{lcp}(i|_D, x_j|_D)$, contradicting the choice of $j$.
- *Claim B: $I = \{t \in [k] : \mathrm{lcp}(i, x_t) \ge p\}$.* The inclusion $\supseteq$ is immediate. Conversely, if $\mathrm{lcp}(i, x_t) < p$, let $q = \mathrm{lcp}(i, x_t) + 1 \le p$. Since $x_j$ agrees with $i$ on bits $1, \dots, p$, we have $\mathrm{lcp}(x_t, x_j) = q - 1$, so $q \in D$ with $q \le p$ and $(x_t)_q \ne i_q$, proving $t \notin I$.
- *Claim C: Output equals the unique $c \in \{0, \dots, k\}$ with $x_c < i < x_{c+1}$ (setting $x_0 = 0, x_{k+1} = n+1$).* Note $j \in I$, so $I$ is nonempty. Because $x_1 < \dots < x_k$ are sorted and every $t \in I$ agrees with $i$ on prefix $1..p$, $I$ is a contiguous interval $[l, r] \subseteq [k]$. By Claims A and B, every $t \in I$ satisfies $\mathrm{lcp}(i, x_t) = p$, hence $(x_t)_{p+1} = 1 - i_{p+1}$. For every $t < l$, letting $q = \mathrm{lcp}(i, x_t) + 1 \le p$, since $x_t < x_l$ and $x_l$ agrees with $i$ on $1..p$, we must have $(x_t)_q = 0 < 1 = i_q$, so $x_t < i$. Symmetrically, every $t > r$ satisfies $x_t > i$.
  - If $i_{p+1} = 0$, then $(x_t)_{p+1} = 1$ for all $t \in [l, r]$, so $i < x_l$ and $x_{l-1} < i$, hence $c = l - 1 = \min(I) - 1$.
  - If $i_{p+1} = 1$, then $(x_t)_{p+1} = 0$ for all $t \in [l, r]$, so $x_r < i$ and $i < x_{r+1}$, hence $c = r = \max(I)$. $\square$

### B-Tree Layout in $b$-Bit Words

- **Single-node case ($1 \le s' \le B$):** Store one node with $k = s'$ keys: header word `k, r`, $2$ words for $D$, $1$ word for projections $(x_t|_D)_{t=1}^k$, and $k$ words for $x_1, \dots, x_k$. Since $(B-1)\lceil \log(b+1) \rceil \le 2b$ (for $b \ge 16$, $\lceil \log(b+1)\rceil \le \log(b+1) + 1 \le 2\sqrt{b}$ since $f(b) = 2\sqrt{b} - \log(b+1) - 1$ satisfies $f(16) = 7 - \log 17 > 2$ and $f'(b) = \frac{1}{\sqrt{b}} - \frac{1}{(b+1)\ln 2} > 0$ for all $b \ge 1$) and $B(B-1) < b$, $D$ fits in $2$ $b$-bit words and projections fit in $1$ $b$-bit word. Total: $4 + s' \le 5 s'$ words. Routing reads at most $5$ words (plus $x_c$ if $c \ge 1$ for $\mathrm{pred}$, so at most $6$ words) and returns $c$ (for $\mathrm{rank}$, or $j$ on `EXACT(j)`) or $x_c$ (for $\mathrm{pred}$, with $x_0 = 0$).
- **Multi-node case ($s' > B$):** Construct a standard B-tree storing all $s'$ elements of $S$ with max keys per node $B$ (max children $B+1$) and min keys per non-root node $t_B - 1 := \lfloor B/2 \rfloor \ge 2$ (min children $t_B = \lfloor B/2 \rfloor + 1 \ge 3$ for internal non-root nodes). Every node occupies a fixed block of $M_{\mathrm{node}} = 3B + 5$ words of $b$ bits each:
  - Word $0$: $(k, r)$ (since $k, r \le B < b < 2^{b/2}$ for $b \ge 16$).
  - Words $1, 2$: $D$ ($r$ indices in $\{1, \dots, b\}$, each $\lceil \log(b+1) \rceil$ bits).
  - Word $3$: projections $x_1|_D, \dots, x_k|_D$ ($k \cdot r \le B(B-1) < b$ bits).
  - Words $4, \dots, 4+B-1$: sorted keys $x_1, \dots, x_k$ (padded with $0$).
  - Words $4+B, \dots, 4+2B-1$: exact global ranks $\mathrm{rank}_S(x_1), \dots, \mathrm{rank}_S(x_k) \in [s'] \subseteq [n]$ (padded with $0$).
  - Words $4+2B, \dots, 4+3B$: child node IDs $\mathrm{ptr}[0], \dots, \mathrm{ptr}[k] \in \{0, 1, \dots, n\}$ ($0$ = null; note number of nodes $\le s' \le n$).
- **Space bound:** Each non-root node contains at least $\lfloor B/2 \rfloor \ge B/3$ keys (check: for $B \ge 4$, $3\lfloor B/2 \rfloor \ge B$: $B=4 \to 6 \ge 4$, $B=5 \to 6 \ge 5$, and for $B \ge 6$, $3\lfloor B/2 \rfloor \ge 3(B-1)/2 = B + (B-3)/2 > B$). Hence there are at most $1 + \frac{3s'}{B}$ nodes total (since the root has $\ge 1$ key and the sum of keys is $s'$). With $3B + 5 \le 5B$ (true for $B \ge 3$), the total number of $b$-bit words is at most
  $$\left(1 + \frac{3s'}{B}\right) \cdot 5B = 5B + 15s' < 20s' \le 20s.$$
  (Pad unused trailing words with $0$ so the $T$-block always has exact length $20s$ words.)
- **Height bound:** Every leaf lies at the same depth $h \ge 1$. For $h \ge 2$, the root has at least $1$ key ($\ge 2$ children), and each subsequent internal level branches by at least $t_B \ge 3$, so $s' \ge 1 + 2(t_B - 1)\sum_{j=0}^{h-2} t_B^j = 2 t_B^{h-1} - 1$. Hence
  $$h \le 1 + \left\lfloor \log_{t_B}\!\frac{s' + 1}{2} \right\rfloor = O\!\left(1 + \frac{\log(s+2)}{\log\log(n+4)}\right).$$
  Note also $h \le 1 + \log_2(s') \le 1 + b$ (in fact $h \le b$ for $b \ge 16$ since $t_B \ge 3 \implies 2 \cdot 3^{h-1} - 1 \le 2^b \implies h \le b$).
- **Query procedure and word-probe count:** Maintain `(last_rank, last_key) = (0, 0)` and start at `node = 1`. At each node:
  - Read words $0, 1, 2, 3$ and run Local Node Routing, reading $x_j$ (1 more word).
  - On `EXACT(j)`: read $\mathrm{rank}_S(x_j)$ (1 word) and return $\mathrm{rank}_S(x_j)$ (for $\mathrm{rank}$) or $x_j$ (for $\mathrm{pred}$; note $x_j$ is already read!).
  - On `CHILD(c)`: read $\mathrm{ptr}[c]$ (1 word). If $c \ge 1$, update `last_rank` by reading $\mathrm{rank}_S(x_c)$ (for $\mathrm{rank}$) or `last_key` by reading $x_c$ (for $\mathrm{pred}$; 1 word — note for `c = j`, $x_j$ is already read). If $\mathrm{ptr}[c] = 0$, return `last_rank` (for $\mathrm{rank}$) or `last_key` (for $\mathrm{pred}$); otherwise recurse to `node = ptr[c]`.
  - **Total $b$-bit words read:** at most $7$ words per level, hence at most $7h \le 7b$ words (even with word $0$ of $T$ not needed because `s' = r_K` tells us whether $s' = 0$, $1 \le s' \le B$, or $s' > B$!).

*(Remark: replacing `D, proj` with plain binary search on $x_1, \dots, x_{s'}$ also works identically, giving $h \le \lceil \log(s+1) \rceil$ words and $O(\log n \cdot \log s)$ bit-probes.)*

---

## Building Block 2: Grid + Single RLDC + Cell Decoder (Proof of Theorem 1)

Fix $\varepsilon, \lambda, \eta \in (0, 1)$.

### Small Cases
- If $s = 0$, both $\mathrm{rank}_{n,0}$ and $\mathrm{pred}_{n,0}$ are identically $0$; output $0$ with $N = 0, t = 0$ (or dummy $t = 1$ per Definition 1).
- If $1 \le s \le n$ and $n < n_0(\varepsilon) := \max\bigl(2^{15},\; \lceil (4/\varepsilon)^{1/3} \rceil\bigr)$: let $b = \lceil \log(n+1) \rceil \ge 1$ and $M = s b = s \lceil \log(n+1) \rceil$. Represent $S$ as its sorted elements padded with zeros to length $s$: $(x_1, \dots, x_{s'}, 0, \dots, 0) \in \{0, \dots, n\}^s$ ($M$ bits). By Fact `fact:good code` with relative distance $\delta_0 = 1/4$, there is an absolute constant $R_0 \in (0, 1)$ and a binary linear code of block length $N = \lceil (M + 1)/R_0 \rceil$ and information length $\ge \lfloor R_0 N \rfloor \ge M$ (pad the $M$-bit string with $\lfloor R_0 N \rfloor - M$ zeros). Encode this padded string to length $N = O(s\log(n+1))$ (with an **absolute** constant independent of $\varepsilon, \lambda, \eta$), and on every query $i \in [n]$ read and uniquely decode the entire codeword, then compute $\mathrm{rank}_S(i) = |\{t \in [s] : 1 \le x_t \le i\}|$ or $\mathrm{pred}_S(i) = \max(\{0\} \cup \{x_t : 1 \le x_t \le i\})$. For any $\delta \le \tau \le 1/16 < 1/8$, strictly fewer than $N/8$ bits are corrupted, so unique decoding succeeds with zero error on every $i \in [n]$ ($\lambda = 0$), and $t = N = O(s\log(n+1)) \le O(n_0(\varepsilon)\log(n_0(\varepsilon)+1)) = O_\varepsilon(1)$.
- If $n \ge n_0(\varepsilon)$ and $s > \frac{\lambda}{8} n$: encode the entire $n$-entry answer table $(f(S, 1), \dots, f(S, n)) \in (\{0,1\}^b)^n$ ($b = \lceil \log(n+1) \rceil \ge 16$) cell-by-cell in $E_0$ (defined immediately below, giving $M_{\mathrm{cells}} = n$ and $L = n\ell'$) and wrap $y(S)$ in the single outer RLDC of Theorem `thm:bghsv` with $\varepsilon_R = 1/64$, exponent $\eta$, and $\tau = \min(\frac{1}{16}, \tau_0, \frac{\lambda}{2048 c_0})$. On query $i \in [n]$, output $\mathrm{DecodeCell}(w, i)$ (defined immediately below). Since $n < \frac{8}{\lambda} s$, the length is $N = O_\eta((n\ell')^{1+\eta}) = O_{\lambda, \eta}((s\log(n+1))^{1+\eta})$. All four conditions of Definition 1 follow directly from the Cell-Decoding Lemma below:
  1. **Condition 1:** $t = t_R \ell' = O_\eta(\log(n+1))$.
  2. **Condition 2:** By Part (1) of the Cell-Decoding Lemma (which holds for every cell $i$, good or bad), $\Pr[\mathcal{D}^w(i) \notin \{f(S, i), \perp\}] \le (n+1)^{-4} \le \varepsilon$ for every $i \in [n]$ (since $n \ge n_0(\varepsilon) \ge (4/\varepsilon)^{1/3}$).
  3. **Condition 3:** Here $L = n\ell'$; with $\delta \le \tau \le \frac{\lambda}{2048 c_0}$, Condition 3 of the RLDC ensures at most $c_0 \delta L \le \frac{\lambda}{2048} n\ell'$ bit indices of $y(S)$ lie outside $G_R$. Since every bad cell has strictly more than $\ell'/32$ RLDC-bad bits, Markov's inequality implies at most $\frac{\lambda}{64} n < \lambda n$ cells are bad. Every remaining (good) cell $i$ satisfies $\Pr[\mathcal{D}^w(i) \ne f(S, i)] \le 2(n+1)^{-4} \le \varepsilon$ by Part (2) of the Cell-Decoding Lemma, so $|G| \ge (1 - \frac{\lambda}{64}) n > (1 - \lambda) n$.
  4. **Condition 4:** When $w = \mathcal{E}(S)$, Condition 4 of the RLDC gives $G_R = [L]$, so every cell $i \in [n]$ is good; Part (2) yields $\Pr[\mathcal{D}^{\mathcal{E}(S)}(i) \ne f(S, i)] \le 2(n+1)^{-4} \le \varepsilon$ for all $i \in [n]$, giving $G = [n]$.

### Main Case: $n \ge n_0(\varepsilon)$ and $1 \le s \le \frac{\lambda}{8} n$

Let $b = \lceil \log(n+1) \rceil \ge 16$, $B = \lfloor \sqrt{b} \rfloor \ge 4$, and $K = \lceil 4s / \lambda \rceil$. Define evenly spaced grid points
$$g_u := \left\lfloor \frac{u \cdot n}{K} \right\rfloor, \qquad u = 0, 1, \dots, K,$$
so $0 = g_0 \le g_1 \le \dots \le g_K = n$ (in fact strictly increasing since $K \le \frac{4s}{\lambda} + 1 \le \frac{n}{2} + 1 < n$). Partition $Q = [n]$ into $K$ disjoint intervals $I_u := \{g_u + 1, \dots, g_{u+1}\}$ ($u = 0, \dots, K-1$), each of size $|I_u| = g_{u+1} - g_u \le \frac{n}{K} + 1$.

Define the grid values:
- For $\mathrm{rank}_{n,s}$: $r_u := \mathrm{rank}_S(g_u) \in \{0, \dots, s\} \subseteq \{0, \dots, n\}$ (note $r_0 = 0$ and $r_K = |S| = s'$).
- For $\mathrm{pred}_{n,s}$: $p_u := \mathrm{pred}_S(g_u) \in \{0, \dots, n\}$ (store $s' = |S|$ alongside $p_K$, or as an extra cell $r_{\mathrm{sz}} = s'$ — let's include an explicit extra cell $r_{\mathrm{sz}} = s'$ for $\mathrm{pred}_{n,s}$ so the decoder always learns $s'$ in $1$ cell read!).

**Monotonicity property:** For every $u \in \{0, \dots, K-1\}$ and every $i \in I_u$, we have $g_u < i \le g_{u+1}$. Since both $\mathrm{rank}_S$ and $\mathrm{pred}_S$ are non-decreasing, if $r_u = r_{u+1}$ (resp. $p_u = p_{u+1}$), then $\mathrm{rank}_S(i) = r_u$ (resp. $\mathrm{pred}_S(i) = p_u$) for all $i \in I_u$. Moreover, since $\mathrm{rank}_S$ is integer-valued and $\sum_{u=0}^{K-1} (r_{u+1} - r_u) = s' \le s$, **at most $s$ intervals $I_u$** satisfy $r_u < r_{u+1}$ (and likewise at most $s$ intervals satisfy $p_u < p_{u+1}$, because $p_u < p_{u+1}$ implies some element of $S$ lies in $(g_u, g_{u+1}]$, hence $r_u < r_{u+1}$!).

### Encoding $\mathcal{E}(S)$

1. **Inner word ECC $E_0$:** By Fact `fact:good code` of `0909.3696` with relative distance $\delta_0 = 1/4$, there exists a constant $R_0 \in (0, 1)$ and a binary linear code of block length $\ell_0 = \lceil (b + 1) / R_0 \rceil$, information length $\lfloor R_0 \ell_0 \rfloor \ge b$ (pad each $b$-bit word with $\lfloor R_0 \ell_0 \rfloor - b$ zeros), and minimum distance $\ge \ell_0 / 4$. Repeating each codeword $m_E = \lceil 10000 R_0 \rceil$ times yields a binary linear code $E_0 : \{0,1\}^b \to \{0,1\}^{\ell'}$ with exact relative distance $\ge 1/4$ and block length $\ell' = m_E \ell_0$ satisfying $10000 b \le \ell' = O(b)$, equipped with a unique decoder $D_0$ that recovers any codeword from strictly fewer than $\ell' / 8$ bit errors.
2. **Unencoded cell vector $y(S)$:** Concatenate:
   - Grid block $R$: $E_0(r_0), \dots, E_0(r_K)$ (for $\mathrm{rank}_{n,s}$, $M_{\mathrm{grid}} = K + 1$ cells) or $E_0(p_0), \dots, E_0(p_K), E_0(s')$ (for $\mathrm{pred}_{n,s}$, $M_{\mathrm{grid}} = K + 2$ cells).
   - Tree block $T$: the $20s$ words of the trie-projection B-tree from Lemma 1 (single-node layout if $1 \le s' \le B$, multi-node layout if $s' > B$, all zeros if $s' = 0$), each encoded with $E_0$; exact length $20s$ cells.
   Setting $M_{\mathrm{cells}} := M_{\mathrm{grid}} + 20s \le K + 2 + 20s$, the total bit-length of $y(S)$ is
   $$L := M_{\mathrm{cells}}\,\ell' \le (K + 2 + 20s)\,\ell' \le 8 K \ell' = O_\lambda(s \log(n+1)),$$
   since $K = \lceil 4s/\lambda \rceil \ge 4s/\lambda > 4s$ implies $20s \le 5\lambda K \le 5K$, and $K \ge 5 \implies K + 2 \le 2K$ (so $K + 2 + 20s \le 7K \le 8K$).
3. **Outer RLDC:** Apply **Theorem `thm:bghsv`** of `0909.3696` with error parameter $\varepsilon_R := 1/64$ and length exponent $\eta > 0$. This yields constants $t_R \in \mathbb{N}$, $c_0 > 0$, $\tau_0 > 0$ such that for all $\delta \le \tau_0$, there is a $(t_R, \delta, \varepsilon_R, c_0 \delta)$-RLDC $(\mathcal{E}_R, \mathcal{D}_R)$ mapping $\{0,1\}^L \to \{0,1\}^N$ with
   $$N = O_\eta(L^{1+\eta}) = O_{\lambda, \eta}\!\bigl((s \log(n+1))^{1+\eta}\bigr).$$
   Set $\mathcal{E}(S) := \mathcal{E}_R(y(S))$, and define
   $$\tau := \min\!\left(\frac{1}{16},\; \tau_0,\; \frac{\lambda}{2048 c_0}\right) \in (0, 1).$$

### Cell Decoder `DecodeCell(w, m)`

Given oracle access to $w \in \{0,1\}^N$ and cell index $m \in [M_{\mathrm{cells}}]$ (where $L = M_{\mathrm{cells}}\ell'$, so $M_{\mathrm{cells}} = n$ in the $s > \frac{\lambda}{8}n$ branch and $M_{\mathrm{cells}} = M_{\mathrm{grid}} + 20s$ in the main case):
1. For each $j \in [\ell']$, run $\mathcal{D}_R^w((m-1)\ell' + j)$ using **fresh independent random coins** to obtain $\hat{y}_j \in \{0, 1, \perp\}$.
2. If $n_\perp := |\{j \in [\ell'] : \hat{y}_j = \perp\}| > \ell' / 16$, output $\perp$.
3. Otherwise, form $\tilde{y} \in \{0,1\}^{\ell'}$ by replacing each $\perp$ with $0$. If there is a unique message $v \in \{0,1\}^b$ with $\Delta(\tilde{y}, E_0(v)) < \ell'/8$, output $v$; otherwise output $\perp$.

**Cell-decoding lemma.** Fix $S \in D$ and any $w \in \{0,1\}^N$ with $\Delta(w, \mathcal{E}(S)) \le \delta N$ ($\delta \le \tau$). For any cell $m \in [M_{\mathrm{cells}}]$ with true value $y_m \in \{0,1\}^b$, let $n_\perp := |\{j \in [\ell'] : \hat{y}_j = \perp\}|$ and $n_{\mathrm{err}} := |\{j \in [\ell'] : \hat{y}_j \notin \{E_0(y_m)_j, \perp\}\}|$. Call cell $m$ *good* if at most $\ell'/32$ of its $\ell'$ bit indices lie outside the RLDC's good set $G_R$.
1. *(Every cell $m$, good or bad)* $\Pr[n_{\mathrm{err}} \ge \ell'/16] \le (n+1)^{-4}$, and hence $\Pr[\mathrm{DecodeCell}(w, m) \notin \{y_m, \perp\}] \le (n+1)^{-4}$.
   *Proof:* By Condition 2 of the RLDC and independence of the random coins across $j \in [\ell']$, the indicators $\mathbf{1}[\hat{y}_j \notin \{E_0(y_m)_j, \perp\}]$ are independent Bernoullis of mean $\le \varepsilon_R = 1/64$. By Hoeffding's inequality,
   $$\Pr[n_{\mathrm{err}} \ge \ell'/16] \le \exp\!\left(-2 \left(\frac{1}{16} - \frac{1}{64}\right)^2 \ell'\right) = \exp\!\left(-\frac{9}{2048}\ell'\right) \le \exp\!\left(-\frac{90000}{2048} b\right) < e^{-4b} < 2^{-4b} \le (n+1)^{-4}.$$
   For `DecodeCell` to output a value $v \notin \{y_m, \perp\}$, we must have $n_\perp \le \ell'/16$ and $\Delta(\tilde{y}, E_0(y_m)) \ge \ell'/8$ (since $E_0$ has minimum distance $\ge \ell'/4$, any string at distance $< \ell'/8$ from $E_0(y_m)$ uniquely decodes to $y_m$). Because $\Delta(\tilde{y}, E_0(y_m)) \le n_\perp + n_{\mathrm{err}}$, this forces $n_{\mathrm{err}} \ge \ell'/8 - \ell'/16 = \ell'/16$, so $\Pr[\mathrm{DecodeCell}(w, m) \notin \{y_m, \perp\}] \le \Pr[n_{\mathrm{err}} \ge \ell'/16] \le (n+1)^{-4}$.
2. *(Every good cell $m$)* $\Pr[\mathrm{DecodeCell}(w, m) \ne y_m] \le 2(n+1)^{-4}$.
   *Proof:* On the $\ge \frac{31}{32}\ell'$ RLDC-good coordinates $G_m$ of cell $m$, let $W_j = \mathbf{1}[\hat{y}_j = \perp]$; these are independent Bernoullis of mean $\le 1/64$. For $n_\perp > \ell'/16$ to occur, since $|\overline{G_m}| \le \ell'/32$, we need $\sum_{j \in G_m} W_j > \ell'/32$. Since $|G_m| \le \ell'$, we have $\frac{\ell'/32}{|G_m|} - \frac{1}{64} \ge \frac{1}{64}$, so by Hoeffding's inequality,
   $$\Pr[n_\perp > \ell'/16] \le \Pr\!\left[\sum_{j \in G_m} W_j > \frac{\ell'}{32}\right] \le \exp\!\left(-2\left(\frac{1}{64}\right)^2 |G_m|\right) \le \exp\!\left(-\frac{31}{65536}\ell'\right) \le \exp\!\left(-\frac{310000}{65536} b\right) < e^{-4b} < (n+1)^{-4}.$$
   Whenever both $n_\perp \le \ell'/16$ and $n_{\mathrm{err}} < \ell'/16$ hold, Step 2 does not abort and $\Delta(\tilde{y}, E_0(y_m)) \le n_\perp + n_{\mathrm{err}} < \ell'/8$, so Step 3 uniquely outputs $y_m$. By a union bound with $\Pr[n_{\mathrm{err}} \ge \ell'/16] \le (n+1)^{-4}$ from part (1), $\Pr[\mathrm{DecodeCell}(w, m) \ne y_m] \le \Pr[n_\perp > \ell'/16] + \Pr[n_{\mathrm{err}} \ge \ell'/16] \le 2(n+1)^{-4}$. $\square$

### Full Decoder $\mathcal{D}^w(i)$

Define the decoder-known height upper bound (depending only on $n$ and $s$, never on $S$ or $s'$):
$$h_{\max}(s) := \max\!\left(1,\; 1 + \left\lfloor \log_{t_B}\!\frac{s + 1}{2} \right\rfloor\right).$$
By Lemma 1, every valid B-tree on $1 \le s' \le s$ keys has height $h \le h_{\max}(s)$, and since $t_B \ge 3$ and $s \le n \le 2^b - 1$ ($b \ge 16$), we have $\frac{s+1}{2} \le 2^{b-1}$ and thus $h_{\max}(s) \le b$. Also let $P_{\max}(s) := \lfloor 20s / (3B + 5) \rfloor$ denote the maximum valid multi-node ID (when $s' > B$, Lemma 1 guarantees the total number of nodes is at most $P_{\max}(s)$, and $P_{\max}(s) \ge 1$ since $s \ge s' > B \ge 4 \implies 20s > 3B+5$).

On input $i \in [n]$:
1. Compute the unique $u \in \{0, \dots, K-1\}$ with $g_u < i \le g_{u+1}$ (zero probes).
2. Run `DecodeCell` on grid cells $r_u$ and $r_{u+1}$ (resp. $p_u$ and $p_{u+1}$). If either returns $\perp$, output $\perp$.
3. If $r_u > r_{u+1}$ (resp. $p_u > p_{u+1}$), output $\perp$. If $r_u = r_{u+1}$ (resp. $p_u = p_{u+1}$), output $r_u$ (resp. $p_u$) immediately.
4. Otherwise ($r_u < r_{u+1}$ or $p_u < p_{u+1}$), decode $s'$ from $r_K$ (for $\mathrm{rank}$) or $r_{\mathrm{sz}}$ (for $\mathrm{pred}$). If this returns $\perp$, or if $s' = 0$ or $s' > s$, output $\perp$ (since the decoded cells are inconsistent). Otherwise run the B-tree lookup from Lemma 1 on block $T$ (single-node if $1 \le s' \le B$, multi-node if $s' > B$), replacing each word read with `DecodeCell` and immediately outputting $\perp$ if any call returns $\perp$ or if any decoded tree metadata violates its syntactic invariants:
   - $k \notin [1, B]$ or $r \notin [0, k-1]$;
   - in the single-node layout, $k \ne s'$;
   - the $r$ decoded entries of $D$ fail $1 \le d_1 < \dots < d_r \le b$;
   - in the multi-node layout, any decoded `ptr[c]` satisfies $\mathrm{ptr}[c] > P_{\max}(s)$ (guaranteeing that every nonzero `ptr[c]` addresses a node strictly inside the $20s$-word block $T$, so every cell index passed to `DecodeCell` lies in $[M_{\mathrm{cells}}]$);
   - traversal exceeds $h_{\max}(s)$ levels.

*(Under corruption, any syntactic failure can only occur if some `DecodeCell` call returned a wrong non-$\perp$ value.)*

### Verification of All Four Conditions of Definition 1

Fix $S \in D$ and $w \in \{0,1\}^N$ with $\Delta(w, \mathcal{E}(S)) \le \delta N$ ($\delta \le \tau$).

1. **Condition 1 (bit-probes):** Step 2 makes $2$ cell decodes; step 4 makes $1$ cell decode (for $r_K$ or $r_{\mathrm{sz}}$) plus at most $7 h_{\max}(s)$ cell decodes in the B-tree lookup (the single-node layout uses at most $6 \le 7 h_{\max}(s)$). Total: at most $3 + 7 h_{\max}(s) \le 7b + 3$ cell decodes. Each `DecodeCell` makes $t_R \cdot \ell' = O_\eta(b)$ bit-probes, so total bit-probes are at most
   $$(3 + 7 h_{\max}(s)) \cdot t_R \ell' = O_\eta\!\left(\log(n+1) \cdot \left(1 + \frac{\log(s+2)}{\log\log(n+4)}\right)\right).$$
2. **Condition 2 (every $i \in [n]$):** Model the decoder's fresh randomness as independent coin tapes $\omega_1, \dots, \omega_{T_{\max}}$ where $T_{\max} := 3 + 7 h_{\max}(s) \le 7b + 3$, using $\omega_t$ for the $t$-th `DecodeCell` call (if reached). For each $t \in [T_{\max}]$, let $E_t$ be the event that the decoder executes a $t$-th `DecodeCell` call and that call returns a value outside $\{y_{m_t}, \perp\}$. Conditioned on $(\omega_1, \dots, \omega_{t-1})$, both whether step $t$ is reached and the queried cell index $m_t$ are fully determined, and the syntactic checks ensure $m_t \in [M_{\mathrm{cells}}]$ whenever step $t$ is reached. By independence of $\omega_t$ and part (1) of the cell-decoding lemma, $\Pr[E_t \mid \omega_1, \dots, \omega_{t-1}] \le (n+1)^{-4}$ on every history reaching step $t$ (and $0$ otherwise). Taking expectation over $(\omega_1, \dots, \omega_{t-1})$ and applying a union bound over $t \in [T_{\max}]$ yields
   $$\Pr\!\left[\bigcup_{t=1}^{T_{\max}} E_t\right] \le \frac{3 + 7 h_{\max}(s)}{(n+1)^4} \le \frac{7b + 3}{(n+1)^4} \le \frac{1}{(n+1)^3} \le \varepsilon$$
   (since for $b \ge 16$, $7b + 3 \le 2^{b-1} < n + 1$, and $n \ge n_0(\varepsilon) \ge (4/\varepsilon)^{1/3}$). On the complement $\bigcap_t E_t^c$, every executed cell decode returns either its exact true value or $\perp$: in the latter case $\mathcal{D}$ outputs $\perp$, and in the former case every decoded cell is exact (so no syntactic check fails and any tree traversal follows the true noiseless path of length $h \le h_{\max}(s)$), and monotonicity (step 3) or Lemma 1 (step 4) outputs the exact value $f(S, i)$. Thus $\Pr[\mathcal{D}^w(i) \in \{f(S, i), \perp\}] \ge 1 - \varepsilon$.
3. **Condition 3 ($|G| \ge (1-\lambda)n$):** By Condition 3 of the RLDC, at most $c_0 \delta L \le c_0 \tau \cdot 8 K \ell' \le \frac{\lambda}{256} K \ell'$ bit indices of $y(S)$ are RLDC-bad. Since a bad cell has $> \ell'/32$ RLDC-bad bits, by Markov's inequality at most $\frac{\lambda}{8} K$ cells in grid block $R$ are bad (including $r_{\mathrm{sz}}$ if used).
   - Non-constant intervals: at most $s$ intervals $I_u$ have $r_u < r_{u+1}$ (resp. $p_u < p_{u+1}$), covering at most $s(\frac{n}{K} + 1) \le \frac{\lambda}{4} n + s \le \frac{3\lambda}{8} n$ queries (since $K \ge 4s/\lambda$ and $s \le \frac{\lambda}{8} n$).
   - Intervals touching a bad grid cell $r_u$ (resp. $p_u$): each bad cell touches at most $2$ intervals $I_{u-1}, I_u$, so at most $\frac{\lambda}{4} K$ intervals are affected, covering at most
     $$\frac{\lambda}{4} K \left(\frac{n}{K} + 1\right) = \frac{\lambda}{4} n + \frac{\lambda}{4} K \le \frac{\lambda}{4} n + s + \frac{\lambda}{4} \le \frac{\lambda}{4} n + \frac{\lambda}{8} n + \frac{\lambda}{32} n = \frac{13\lambda}{32} n$$
     queries (using $K \le \frac{4s}{\lambda} + 1$, $s \le \frac{\lambda}{8} n$, and $n \ge 8$).
   - Total excluded queries: at most $\frac{12\lambda}{32} n + \frac{13\lambda}{32} n = \frac{25\lambda}{32} n < \lambda n$.
   - For every remaining query $i \in I_u$ (at least $(1-\lambda)n$ queries), both $r_u$ and $r_{u+1}$ (resp. $p_u$ and $p_{u+1}$) are good cells and $r_u = r_{u+1} = f(S, i)$ (resp. $p_u = p_{u+1} = f(S, i)$). By part (2) of the cell-decoding lemma and a union bound over the 2 good cells, $\Pr[\mathcal{D}^w(i) = f(S, i)] \ge 1 - \frac{4}{(n+1)^4} \ge 1 - \varepsilon$. Hence $i \in G$, and $|G| \ge (1-\lambda)n$.
4. **Condition 4 ($w = \mathcal{E}(S) \implies G = [n]$):** When $w = \mathcal{E}(S)$, the RLDC has $G_R = [L]$ (Condition 4 of the RLDC), so **every** cell of $y(S)$ is good. Letting $F_t$ be the event that step $t \in [T_{\max}]$ is reached and returns a value $\ne y_{m_t}$, the same conditioning argument with part (2) of the cell-decoding lemma gives $\Pr[F_t \mid \omega_1, \dots, \omega_{t-1}] \le 2(n+1)^{-4}$, so for every $i \in [n]$,
   $$\Pr[\mathcal{D}^{\mathcal{E}(S)}(i) \ne f(S, i)] \le \Pr\!\left[\bigcup_{t=1}^{T_{\max}} F_t\right] \le \frac{2(3 + 7 h_{\max}(s))}{(n+1)^4} \le \frac{2(7b + 3)}{(n+1)^4} \le \frac{2}{(n+1)^3} \le \varepsilon.$$
   Thus $G = [n]$. $\square$

---

## Explicit Non-Claims and Scope Notes

1. **Space exponent $1 + \eta$ (not strict $O(s\log n)$):** Our length is $O_{\lambda, \eta}((s\log(n+1))^{1+\eta})$, matching the benchmark set by Theorem `thm:poly eval` of `0909.3696`, rather than strictly linear $O(s\log n)$.
2. **Rank probe complexity vs. $\Omega(\log s)$ output-size LB:** For $s = O(\log n)$, we reduce the trivial $O(\log^2 n)$-probe bound for $\mathrm{rank}_{n,s}$ to $O(\log n)$ (a full $\log n$ speedup) and achieve optimal $O(\log n)$ probes for $\mathrm{pred}_{n,s}$ (matching the $\lceil \log(n+1) \rceil$-bit output size); we do **not** achieve $O(\log s) = O(\log\log n)$ probes for $\mathrm{rank}_{n,s}$ at $s = O(\log n)$.
3. **Black-box coding blocks from `0909.3696`:** We invoke `Theorem \ref{thm:bghsv}` (BGHSV06 RLDCs) and `Fact \ref{fact:good code}` exactly as stated in `0909.3696`; we do not re-prove BGHSV06.
4. **Constant-factor dependence on $\varepsilon, \lambda, \eta$:** Constants in $N$ depend only on $\lambda, \eta$ (independent of $\varepsilon$, including the $n < n_0(\varepsilon)$ branch); constants in $t$ and $\tau$ depend on $\varepsilon, \lambda, \eta$ (same quantifier order as `Theorem \ref{thm:poly eval}`). For fixed constants $\varepsilon, \lambda, \eta \in (0, 1)$, all hidden constants are absolute.
