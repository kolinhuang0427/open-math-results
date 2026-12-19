# Disproof of Lachish–Newman–Shapira Conjecture 1 (`ECCC TR06-103` §1)

*(Refutation of Oded Lachish, Ilan Newman, and Asaf Shapira, "Space Complexity vs. Query Complexity", ECCC TR06-103 (July 5, 2006), §1 Conjecture 1, p. IV; published in Computational Complexity 17(1):70–93, April 2008.)*

---

## 1. Exact Target Statement & Main Theorem

In `ECCC TR06-103` §1 (pp. II–IV, footnote 6), the authors study deterministic Turing machines with a read-only input tape over $\{0,1\}$ and a read-write work tape (counting only work-tape space), together with two-sided error adaptive $\epsilon$-testers for languages $L \subseteq \{0,1\}^*$ under normalized Hamming distance. Having proved Theorem 1 (that for any space-constructible $s(n)$, there exists a language in space $O(s(n))$ with query complexity $2^{\Omega(s(n))}$), they state:

> **Conjecture 1 (`TR06-103` §1, p. IV).** Any language in space $s(n)$ can be tested with query complexity $2^{O(s(n))}$.

We **disprove Conjecture 1** unconditionally, showing that even in deterministic space $O(\log\log n)$ — where Conjecture 1 predicts $\mathrm{poly}(\log n)$ query complexity — there are explicit binary languages whose two-sided error adaptive $\frac{1}{8}$-testing query complexity is $n^{1 - \gamma}$ for any fixed $\gamma > 0$ (and in particular $n^{1/2 - o(1)}$ for $K = 1$), refuting Conjecture 1 across the entire nontrivial space regime $\Omega(\log\log n) \le s(n) = o(\log n)$.

**Main Theorem.** *For every fixed integer $K \ge 1$, there exists an explicit binary language $L_K \subseteq \{0,1\}^*$ and an infinite strictly increasing sequence of input lengths $N_K(2) < N_K(3) < \cdots \to \infty$ such that:*
1. *(Space complexity)* *$L_K$ is decided by a deterministic Turing machine $M_K$ (with a read-only binary input tape and a work tape) that halts on every input $w \in \{0,1\}^n$ using at most $C_K \lceil \log_2\log_2(\max(4, n)) \rceil = O_K(\log\log n)$ binary work-tape cells (equivalently, $L_K \in \mathrm{DSPACE}(\log\log n)$ by linear space compression).*
2. *(Query complexity lower bound)* *For every $d \ge 2$, every randomized two-sided error adaptive $\frac{1}{8}$-tester for $L_K$ on inputs of length $N = N_K(d)$ must make at least*
   $$q(1/8, N) \;\ge\; d^{K d} \;=\; N^{\frac{K}{K+1} - o_K(1)}$$
   *queries. In fact, on inputs of length $N = N_K(d)$ there exist distributions $\mathcal{D}_{\mathrm{YES}}$ supported on $L_K \cap \{0,1\}^N$ and $\mathcal{D}_{\mathrm{NO}}$ supported on strings whose normalized Hamming distance to $L_K \cap \{0,1\}^N$ is strictly greater than $\frac{3}{20} > \frac{1}{8}$, such that every adaptive algorithm making at most $d^{Kd} - 1$ bit queries has **zero** total variation distance between its transcripts on $\mathcal{D}_{\mathrm{YES}}$ and $\mathcal{D}_{\mathrm{NO}}$.*

**Corollary (Refutation of Conjecture 1).** *Taking $K = 1$ yields $L_1 \in \mathrm{DSPACE}(O(\log\log n))$ with $q(1/8, N_1(d)) \ge N_1(d)^{1/2 - o(1)}$. For any space bound $s(n)$ satisfying $C_1 \log\log n \le s(n) = o(\log n)$, $L_1$ is decided in space $s(n)$ yet for every constant $A > 0$ (even depending arbitrarily on $L_1$ and $\epsilon = 1/8$), $2^{A s(N_1(d))} = N_1(d)^{o(1)} < N_1(d)^{1/2 - o(1)} \le q(1/8, N_1(d))$ for all sufficiently large $d$. Thus Conjecture 1 is false.*

---

## 2. Construction of the Recursive Reed–Solomon Sum-Tree Language $L_K$

Fix an integer $K \ge 1$.

### 2.1. Parameters for Each Depth $d \ge 2$

For every integer $d \ge 2$, define deterministically:
- $t = t(d) := d^K$,
- $p = p(d) := \min\{\, p' \text{ prime} : p' \ge 4 d^{K+1} + 1 \,\}$,
- $c = c(d) := p - 1$,
- $\omega = \omega(d) \in \{2, \dots, p - 1\}$, the smallest primitive root modulo $p$ (so $\omega$ has multiplicative order $c = p - 1$ in $\mathbb{F}_p^*$),
- $m = m(d) := \lceil \log_2 p \rceil$ and $q = q(d) := 2^m$,
- $\ell_{\mathrm{del}} = \ell_{\mathrm{del}}(d) := \lceil \log_2(d + 1) \rceil$.

By Bertrand's postulate (for every integer $M \ge 2$ there exists a prime in $(M, 2M)$), applied to $M = 4 d^{K+1} \ge 16$, we have
$$4 d^{K+1} + 1 \;\le\; p \;<\; 8 d^{K+1}, \qquad 4 d^{K+1} \;\le\; c \;<\; 8 d^{K+1}, \qquad p \;\le\; q \;<\; 2p \;<\; 16 d^{K+1}.$$
In particular, $c \ge 4 d t \ge 8 t > t \ge 2$ and $q \ge 32$ (since $q = 2^m \ge p \ge 17$).

### 2.2. The Recursive Reed–Solomon Sum-Tree Code $L(d)$ over $\mathbb{F}_p$

Consider the complete rooted $c$-ary tree of depth $d$ with $c^d$ leaves indexed by $\ell \in \{0, 1, \dots, c^d - 1\}$. For any leaf vector $x = (x_0, \dots, x_{c^d - 1}) \in \mathbb{F}_p^{c^d}$, each tree node $u$ at height $r \in \{0, 1, \dots, d\}$ (leaves at height $0$, root at height $d$) corresponds to a contiguous interval of leaves
$$I(u) = \bigl[a c^r,\; (a + 1) c^r - 1\bigr] \qquad (0 \le a < c^{d - r}),$$
with $c$ children $u_0, u_1, \dots, u_{c-1}$ corresponding to $I(u_i) = [a c^r + i c^{r-1},\, a c^r + (i+1) c^{r-1} - 1]$ when $r \ge 1$. Define the **subtree sum** of node $u$ in $\mathbb{F}_p$ by
$$v_u(x) \;:=\; \sum_{\ell \in I(u)} x_\ell \pmod p.$$
Thus $v_\ell(x) = x_\ell$ at height $0$, $v_u(x) = \sum_{i=0}^{c-1} v_{u_i}(x) \pmod p$ for $r \ge 1$, and $v_{\mathrm{root}}(x) = \sum_{\ell=0}^{c^d - 1} x_\ell \pmod p$.

Let $\mathrm{RS}[c, t]_p := \bigl\{\, (P(\omega^0), P(\omega^1), \dots, P(\omega^{c-1})) \in \mathbb{F}_p^c : P \in \mathbb{F}_p[X],\; \deg P < t \,\bigr\}$ be the Reed–Solomon code of length $c$ and dimension $t$ evaluated on $\mathbb{F}_p^*$. Define the $\mathbb{F}_p$-linear subspace
$$L(d) \;:=\; \Bigl\{\, x \in \mathbb{F}_p^{c^d} \;:\; \forall r \in \{1, \dots, d\},\; \forall \text{ height-}r \text{ node } u,\;\; \bigl(v_{u_0}(x), \dots, v_{u_{c-1}}(x)\bigr) \in \mathrm{RS}[c, t]_p \,\Bigr\},$$
and its two affine hyperplanes (cosets)
$$L_0(d) \;:=\; \{\, x \in L(d) : v_{\mathrm{root}}(x) = 0 \,\}, \qquad L_1(d) \;:=\; \{\, x \in L(d) : v_{\mathrm{root}}(x) = 1 \,\}.$$

### 2.3. Explicit Binary Encoding $\mathrm{Enc}_d : \mathbb{F}_p^{c^d} \to \{0,1\}^{N_K(d)}$ and the Language $L_K$

We work over the 4-symbol intermediate alphabet $\Gamma = \{\mathtt{0}, \mathtt{1}, \mathtt{\#}, \mathtt{\$}\}$ encoded into binary $\{0,1\}^2$ via the fixed 2-bit bijection:
$$\mathtt{0} \mapsto 00, \qquad \mathtt{1} \mapsto 01, \qquad \mathtt{\#} \mapsto 10, \qquad \mathtt{\$} \mapsto 11.$$
For any integer $r \ge 1$ and $v \in \{0, \dots, 2^r - 1\}$, let $\mathrm{bin}_r(v) \in \{\mathtt{0}, \mathtt{1}\}^r$ be the standard $r$-bit big-endian binary representation of $v$.

1. **Incremental Counter Prefix $P_d \in \Gamma^*$:** For each $r \ge 1$, define the $r$-bit binary counter string
   $$B_r \;:=\; \mathrm{bin}_r(0)\,\mathtt{\#}\,\mathrm{bin}_r(1)\,\mathtt{\#}\,\cdots\,\mathtt{\#}\,\mathrm{bin}_r(2^r - 1) \;\in\; \{\mathtt{0}, \mathtt{1}, \mathtt{\#}\}^{(r+1)2^r - 1},$$
   and define the prefix
   $$P_d \;:=\; B_1\,\mathtt{\$}\,B_2\,\mathtt{\$}\,\cdots\,\mathtt{\$}\,B_d\,\mathtt{\$}\mathtt{\$} \;\in\; \Gamma^{|P_d|_\Gamma},$$
   whose exact length over $\Gamma$ is
   $$|P_d|_\Gamma \;=\; 1 + \sum_{r=1}^d \bigl((r + 1)2^r - 1 + 1\bigr) \;=\; 1 + \sum_{r=1}^d (r + 1)2^r \;=\; d \cdot 2^{d+1} + 1.$$
   (The identity $\sum_{r=1}^d (r+1)2^r = d \cdot 2^{d+1}$ follows immediately by induction on $d$: at $d = 1$, $2 \cdot 2 = 4 = 1 \cdot 2^2$; adding $(d+2)2^{d+1}$ to $d \cdot 2^{d+1}$ gives $(2d+2)2^{d+1} = (d+1)2^{d+2}$.)

2. **Hadamard Leaf Encoding:** For each $a \in \mathbb{F}_p = \{0, 1, \dots, p - 1\} \subset \{0, \dots, 2^m - 1\}$, define its $q$-symbol binary Hadamard codeword
   $$\mathrm{Had}_m(a) \;:=\; \bigl(\langle a, u \rangle_{\mathbb{F}_2}\bigr)_{u = 0}^{2^m - 1} \;\in\; \{\mathtt{0}, \mathtt{1}\}^q,$$
   where $\langle a, u \rangle_{\mathbb{F}_2} = \mathrm{popcount}(a \mathbin{\&} u) \bmod 2$ is the $\mathbb{F}_2$-inner product of the $m$-bit binary representations of $a$ and $u$. Note that at power-of-two positions $u = 2^b$ ($0 \le b < m$), the $u$-th symbol of $\mathrm{Had}_m(a)$ equals bit $b$ of $a$.

3. **Tree Delimiters and Encoded Tree $T_d(x) \in \{\mathtt{0}, \mathtt{1}, \mathtt{\#}\}^*$:** For each level $s \in \{0, 1, \dots, d\}$, define the fixed-width delimiter
   $$\mathrm{Del}_d(s) \;:=\; \mathtt{\#}\,\mathrm{bin}_{\ell_{\mathrm{del}}}(s)\,\mathtt{\#} \;\in\; \{\mathtt{0}, \mathtt{1}, \mathtt{\#}\}^{\ell_{\mathrm{del}} + 2}.$$
   For each leaf boundary $\ell \in \{1, \dots, c^d - 1\}$, let $\nu_c(\ell) := \max\{s \ge 0 : c^s \mid \ell\} \in \{0, 1, \dots, d - 1\}$ be the $c$-adic valuation of $\ell$. For $x = (x_0, \dots, x_{c^d - 1}) \in \mathbb{F}_p^{c^d}$, define
   $$T_d(x) \;:=\; \mathrm{Del}_d(d)\,\mathrm{Had}_m(x_0)\,\mathrm{Del}_d(\nu_c(1))\,\mathrm{Had}_m(x_1)\,\cdots\,\mathrm{Del}_d(\nu_c(c^d - 1))\,\mathrm{Had}_m(x_{c^d - 1})\,\mathrm{Del}_d(d).$$
   Notice that $\mathtt{\$}$ does not occur anywhere in $T_d(x)$, and the exact $\Gamma$-length of $T_d(x)$ is $c^d q + (c^d + 1)(\ell_{\mathrm{del}} + 2)$.

4. **Binary Encoding & Counterexample Language:** Let $\mathrm{Enc}_d(x) \in \{0,1\}^{N_K(d)}$ be the 2-bit binary encoding of $P_d \, T_d(x)$, where
   $$N_K(d) \;:=\; 2\Bigl(d \cdot 2^{d+1} + 1 + c^d q + (c^d + 1)(\ell_{\mathrm{del}} + 2)\Bigr).$$
   Define the binary language
   $$L_K \;:=\; \bigcup_{d = 2}^{\infty} \bigl\{\, \mathrm{Enc}_d(x) \;:\; x \in L_0(d) \,\bigr\} \;\subseteq\; \{0, 1\}^*.$$

---

## 3. Proof of the Main Theorem

### Lemma 1 (Strict Length Monotonicity)
*For every fixed $K \ge 1$ and every $d \ge 2$, $N_K(d + 1) > N_K(d)$. Consequently, for each $d \ge 2$, every string $w \in L_K \cap \{0,1\}^{N_K(d)}$ has unique depth parameter $d$, i.e., $L_K \cap \{0,1\}^{N_K(d)} = \{\mathrm{Enc}_d(x) : x \in L_0(d)\}$.*

*Proof.* Since $4(d+1)^{K+1} + 1 > 4 d^{K+1} + 1$, the set of primes $\ge 4(d+1)^{K+1} + 1$ is a subset of the primes $\ge 4 d^{K+1} + 1$, so $p(d+1) \ge p(d)$. Thus $c(d+1) \ge c(d) \ge 16$, $q(d+1) \ge q(d) \ge 32$, and $\ell_{\mathrm{del}}(d+1) \ge \ell_{\mathrm{del}}(d) \ge 2$. Therefore every summand in $N_K(d) = 2\bigl(d \cdot 2^{d+1} + 1 + c^d q + (c^d + 1)(\ell_{\mathrm{del}} + 2)\bigr)$ strictly increases from $d$ to $d + 1$ (since $(d+1)2^{d+2} > d \cdot 2^{d+1}$ and $c(d+1)^{d+1} \ge 16 c(d)^d > c(d)^d$), yielding $N_K(d + 1) > N_K(d)$. $\square$

---

### Lemma 2 (Exact DFT Parity-Check Characterization of $\mathrm{RS}[c, t]_p$)
*Let $p$ be prime, $c = p - 1$, $\omega \in \mathbb{F}_p^*$ a primitive root modulo $p$, and $1 \le t < c$. A vector $v = (v_0, \dots, v_{c-1}) \in \mathbb{F}_p^c$ belongs to $\mathrm{RS}[c, t]_p$ if and only if*
$$\sum_{i = 0}^{c - 1} \omega^{i j} v_i \;\equiv\; 0 \pmod p \qquad \text{for all } j \in \{1, 2, \dots, c - t\}. \tag{1}$$
*Moreover, if $v = (P(\omega^0), \dots, P(\omega^{c-1})) \in \mathrm{RS}[c, t]_p$ with $\deg P < t$, then*
$$\sum_{i = 0}^{c - 1} v_i \;\equiv\; -P(0) \pmod p. \tag{2}$$

*Proof.* Since $\omega$ has multiplicative order $c$ in $\mathbb{F}_p^*$, for every integer $r$ we have the geometric-sum identity
$$\sum_{i = 0}^{c - 1} \omega^{i r} \;\equiv\; \begin{cases} c \equiv -1 \pmod p & \text{if } c \mid r, \\ 0 \pmod p & \text{if } c \nmid r. \end{cases}$$
If $v_i = P(\omega^i) = \sum_{e=0}^{t-1} a_e \omega^{i e}$, then for any $j \in \{1, \dots, c - t\}$ and $e \in \{0, \dots, t - 1\}$ we have $1 \le j + e \le c - 1 < c$, so $c \nmid (j + e)$ and hence
$$\sum_{i=0}^{c-1} \omega^{i j} v_i \;=\; \sum_{e=0}^{t-1} a_e \sum_{i=0}^{c-1} \omega^{i(j + e)} \;\equiv\; 0 \pmod p.$$
At $j = 0$, the only term with $c \mid e$ is $e = 0$, giving $\sum_{i=0}^{c-1} v_i \equiv c \cdot a_0 \equiv -P(0) \pmod p$, proving (2). For the converse of (1), the $(c - t) \times c$ parity-check matrix $H_{j, i} = \omega^{i j}$ ($1 \le j \le c - t$, $0 \le i \le c - 1$) is a Vandermonde matrix with distinct column generators $\omega^0, \dots, \omega^{c-1} \in \mathbb{F}_p^*$ (up to scaling column $i$ by $\omega^i \neq 0$), so $\mathrm{rank}(H) = c - t$ and $\dim_{\mathbb{F}_p} \ker(H) = t$. Since $\mathrm{RS}[c, t]_p \subseteq \ker(H)$ and evaluation at $c > t$ distinct points is injective on polynomials of degree $< t$, $\dim_{\mathbb{F}_p} \mathrm{RS}[c, t]_p = t = \dim_{\mathbb{F}_p} \ker(H)$, so $\mathrm{RS}[c, t]_p = \ker(H)$. $\square$

---

### Lemma 3 (Exact Tree Skeleton Uniqueness)
*Let $c \ge 2$, $d \ge 1$, and let $(s_0, s_1, \dots, s_L) \in \{0, 1, \dots, d\}^{L+1}$ ($L \ge 1$) satisfy:*
- *(a) $s_0 = s_L = d$, and $s_\ell < d$ for all $1 \le \ell \le L - 1$;*
- *(b) for every $r \in \{1, \dots, d\}$ and every consecutive pair $a < b$ with $s_a \ge r$, $s_b \ge r$, and $s_i < r$ for all $a < i < b$, the set $\{i \in (a, b) : s_i = r - 1\}$ has cardinality exactly $c - 1$.*

*Then $L = c^d$ and $s_\ell = \nu_c(\ell)$ for all $1 \le \ell \le c^d - 1$.*

*Proof.* By induction on $d \ge 1$. For $d = 1$, (a) gives $s_0 = s_L = 1$ and $s_i = 0$ for all $0 < i < L$; applying (b) with $r = 1$ to $(a, b) = (0, L)$ gives $L - 1 = c - 1$, so $L = c$ and $s_\ell = 0 = \nu_c(\ell)$ for $1 \le \ell \le c - 1$.

For $d \ge 2$, by (a), $0$ and $L$ are the unique indices with $s_i \ge d$. By (b) with $r = d$, there are exactly $c - 1$ indices $0 < i_1 < \dots < i_{c-1} < L$ with $s_{i_k} = d - 1$. Setting $i_0 := 0$ and $i_c := L$, each segment $(s_{i_k}, s_{i_k + 1}, \dots, s_{i_{k+1}})$ ($0 \le k \le c - 1$), with its endpoints relabeled to $d - 1$, satisfies (a) and (b) for depth $d - 1$. By the induction hypothesis, $i_{k+1} - i_k = c^{d-1}$ for every $k$ and $s_{i_k + j} = \nu_c(j)$ for every $1 \le j \le c^{d-1} - 1$. Thus $i_k = k c^{d-1}$ for all $k$, $L = i_c = c^d$, and for every $1 \le \ell \le c^d - 1$: if $c^{d-1} \mid \ell$ then $\ell = i_k$ ($1 \le k \le c - 1$) so $s_\ell = d - 1 = \nu_c(\ell)$; otherwise $\ell = k c^{d-1} + j$ with $1 \le j < c^{d-1}$ so $s_\ell = \nu_c(j) = \nu_c(\ell)$. $\square$

---

### Lemma 4 (Space Complexity: $L_K \in \mathrm{DSPACE}(O_K(\log\log n))$)
*There is a deterministic Turing machine $M_K$ with a read-only binary input tape and a read-write work tape that decides $L_K$ and halts on every input $w \in \{0,1\}^n$ using at most $C_K \lceil \log_2 \log_2(\max(4, n)) \rceil$ binary work-tape cells (for an explicit constant $C_K$ depending only on $K$).*

*Proof.* On input $w \in \{0,1\}^n$, $M_K$ treats consecutive bit-pairs $(w_{2i}, w_{2i+1})$ as symbols of $\Gamma = \{\mathtt{0}, \mathtt{1}, \mathtt{\#}, \mathtt{\$}\}$; any attempt to read a symbol when only 1 bit remains before the right endmarker $\dashv$ returns `ODD` and causes immediate rejection. $M_K$ executes six sequential phases:

1. **Phase 1 (Incremental Counter Prefix Verification).** Starting at the left endmarker with register $r \leftarrow 1$, $M_K$ verifies $B_1, B_2, \dots, B_r$ sequentially without ever counting past $r$:
   - Verify the first block of $B_r$ is $\mathtt{0}^r$ followed by $\mathtt{\#}$ (using a counter $\mathrm{cnt} \le r$; if $> r$ zeros or any other symbol appears, reject immediately).
   - Maintain the input head on the $\mathtt{\#}$ separating the already-verified $r$-symbol block $u$ (on the left) from the next block $v$ (on the right).
   - Walk left at most $r$ symbols into $u$ to count its number $z \in \{0, \dots, r\}$ of trailing $\mathtt{1}$s, then walk right back to $\mathtt{\#}$. If $z = r$ (so $u = \mathtt{1}^r$), reject immediately (since $\mathtt{1}^r$ must be followed by $\mathtt{\$}$, not $\mathtt{\#}$).
   - Verify $v$ has exact length $r$ over $\{\mathtt{0}, \mathtt{1}\}$ followed by $\mathtt{\#}$ or $\mathtt{\$}$, then walk back $r + 1$ symbols to $\mathtt{\#}$.
   - For each bit index $b = 1, \dots, r$ from the right (stored in $\lceil \log_2(r+1) \rceil$ bits), walk left $b$ symbols to read $u[-b]$, return to $\mathtt{\#}$, walk right $r + 1 - b$ symbols to read $v[-b]$, return to $\mathtt{\#}$, and verify the binary-increment carry rule ($v[-b] = \mathtt{0}$ for $b \le z$, $v[-b] = \mathtt{1}$ for $b = z + 1$, and $v[-b] = u[-b]$ for $b > z + 1$).
   - Advance $r + 1$ symbols right to the delimiter after $v$. If it is $\mathtt{\#}$, repeat for the next block. If it is $\mathtt{\$}$, walk left $r$ symbols to verify $v = \mathtt{1}^r$ (else reject), walk right $r$ symbols back to $\mathtt{\$}$, and step right 1 symbol:
     - If the next symbol is $\mathtt{\$}$ (completing $\mathtt{\$}\mathtt{\$}$): if $r < 2$, reject; otherwise set $d \leftarrow r$, step right 1 symbol to the start of $T$, and proceed to Phase 2.
     - Otherwise, increment $r \leftarrow r + 1$ and continue the outer loop to verify $B_r$.

   *Space invariant in Phase 1:* At $r = 1$, $M_K$ uses $O(1)$ cells. $M_K$ enters iteration $r \ge 2$ **only after** verifying that $B_{r-1}$ occurs as a substring of $w$. Since the binary length of $B_{r-1}$ is $2(r \cdot 2^{r-1} - 1) = r \cdot 2^r - 2 \ge 2^r$ for all $r \ge 2$, we necessarily have $n \ge 2^r$, hence $r \le \log_2 n$. Every active register in iteration $r$ ($r, \mathrm{cnt}, z, b$) is bounded by $r$, so Phase 1 uses at most $O(\log r) = O(\log\log n)$ work-tape bits on **every** input $w \in \{0,1\}^n$ (accepted or rejected). Moreover, if Phase 1 succeeds with output $d \ge 2$, then $B_d$ was verified in $w$, guaranteeing $n \ge 2((d+1)2^d - 1) > 2^{d+1}$, so $d < \log_2 n$ and $\log_2 d < \log_2\log_2 n$.

2. **Phase 2 (Parameter Computation).** From $d$, $M_K$ computes $t = d^K$, finds $p = p(d) < 8 d^{K+1}$ by trial division, sets $c = p - 1$, finds the smallest primitive root $\omega \in \{2, \dots, p - 1\}$ by checking $\omega^e \not\equiv 1 \pmod p$ for $e = 1, \dots, c - 1$, and computes $m = \lceil \log_2 p \rceil$, $q = 2^m < 16 d^{K+1}$, and $\ell_{\mathrm{del}} = \lceil \log_2(d + 1) \rceil$. All integers and multiplication scratchpad values are bounded by $O(d^{2(K+1)})$, using $O_K(\log d) = O_K(\log\log n)$ work-tape bits.

3. **Phase 3 (Format, Absence of $\mathtt{\$}$, and Hadamard Leaf Verification).** Starting at the first symbol after $\mathtt{\$}\mathtt{\$}$, $M_K$ verifies that $T$ begins with $\mathrm{Del}_d(d)$ and strictly alternates between $q$-symbol leaves over $\{\mathtt{0}, \mathtt{1}\}$ and delimiters $\mathrm{Del}_d(s)$ ($0 \le s \le d$), terminating at the first subsequent $\mathrm{Del}_d(d)$ which must be immediately followed by the right endmarker $\dashv$ (rejecting any `ODD` or extra symbols). For each leaf:
   - Scan $u = 0, \dots, q - 1$, rejecting any non-$\{\mathtt{0}, \mathtt{1}\}$ symbol, and record the symbol at each power-of-two index $u = 2^b$ ($0 \le b < m$) as bit $b$ of register $\mathrm{val}$; verify $\mathrm{val} < p$.
   - Walk left $q$ symbols (counting $q$ steps in $O(m)$ space) and scan forward $u = 0, \dots, q - 1$, verifying that the $u$-th symbol equals $\langle \mathrm{val}, u \rangle_{\mathbb{F}_2}$.
   This uses $O(m + \log d) = O_K(\log d)$ space and guarantees that $\mathtt{\$}$ never appears inside $T$ and that `Del_d(d)` appears solely at the start and end of $T$. Consequently, in Phases 4–6, $M_K$ rewinds to the start of $T$ with $0$ extra space by moving left until reading $\mathtt{\$}$ and stepping right one symbol.

4. **Phase 4 (Exact Tree Skeleton Verification).** For each height $r_h = 1, \dots, d$, $M_K$ rewinds to the start of $T$, reads the opening $\mathrm{Del}_d(d)$, sets $\mathrm{child\_delims} \leftarrow 0$, and scans left-to-right across all leaves (skipping $q$ symbols per leaf) and delimiters $\mathrm{Del}_d(s)$:
   - If $s = r_h - 1$: increment $\mathrm{child\_delims}$; if $\mathrm{child\_delims} > c - 1$, reject immediately.
   - If $s \ge r_h$: verify $\mathrm{child\_delims} = c - 1$ (else reject), reset $\mathrm{child\_delims} \leftarrow 0$, and if $s = d$ end the pass.
   By Lemma 3, Phase 4 accepts if and only if $T$ has exact skeleton length $c^d$ leaves with delimiter levels $s_\ell = \nu_c(\ell)$ for all $1 \le \ell \le c^d - 1$. Space: $O(\log c + \log q + \log d) = O_K(\log d)$.

5. **Phase 5 (Reed–Solomon Parity Checks at Every Height).** For each $r_h = 1, \dots, d$ and each $j = 1, \dots, c - t$, $M_K$ rewinds to the start of $T$, computes $\mathrm{step} \leftarrow \omega^j \bmod p$, initializes $\mathrm{weight} \leftarrow 1$ and $\mathrm{acc} \leftarrow 0$, and scans $T$ left-to-right:
   - At each leaf, decode its value $\mathrm{val} \in \mathbb{F}_p$ from positions $u = 2^b$ ($0 \le b < m$) and update $\mathrm{acc} \leftarrow (\mathrm{acc} + \mathrm{weight} \cdot \mathrm{val}) \bmod p$.
   - At each delimiter $\mathrm{Del}_d(s)$:
     - If $s < r_h - 1$: leave $\mathrm{weight}$ and $\mathrm{acc}$ unchanged (still within the same height-$(r_h - 1)$ child).
     - If $s = r_h - 1$: advance to the next child by updating $\mathrm{weight} \leftarrow (\mathrm{weight} \cdot \mathrm{step}) \bmod p$.
     - If $s \ge r_h$: end of the current height-$r_h$ node $u$; check $\mathrm{acc} = 0$ (else reject), reset $\mathrm{weight} \leftarrow 1$ and $\mathrm{acc} \leftarrow 0$, and if $s = d$ end the pass.
   During child $i \in \{0, \dots, c - 1\}$ of any height-$r_h$ node $u$, $\mathrm{weight} \equiv (\omega^j)^i = \omega^{i j} \pmod p$, so $\mathrm{acc} \equiv \sum_{i=0}^{c-1} \omega^{i j} v_{u_i}(x) \pmod p$. By Lemma 2, Phase 5 accepts if and only if $x \in L(d)$. Space: $O(\log p + \log d) = O_K(\log d)$.

6. **Phase 6 (Root Sum Check).** Rewind to the start of $T$, sum all decoded leaf values modulo $p$ in a single left-to-right pass, and accept if and only if the final sum is $0 \pmod p$ (i.e., $x \in L_0(d)$). Space: $O(\log p) = O_K(\log d)$.

Every phase terminates cleanly in finite time (each pass moves monotonically right except bounded local rewinds of length $\le r$ or $q$, and full rewinds stop at $\mathtt{\$}$), accepts precisely $L_K$, and uses at most $O_K(\log\log n)$ work-tape bits on every input $w \in \{0,1\}^n$. $\square$

---

### Lemma 5 (Exact Binary Hamming Distance Bound: Every $y \in L_1(d)$ Is $\frac{3}{20}$-Far from $L_K$)
*For every $K \ge 1$, every $d \ge 2$, and every $y \in L_1(d)$,*
$$\mathrm{dist}_{\{0,1\}}\bigl(\mathrm{Enc}_d(y),\; L_K \cap \{0,1\}^{N_K(d)}\bigr) \;\ge\; \frac{q}{2}\,(c - t + 1)^d \;>\; \frac{3}{20}\, N_K(d) \;>\; \frac{1}{8}\, N_K(d).$$

*Proof.* Let $w' \in L_K \cap \{0,1\}^{N_K(d)}$ be arbitrary. By Lemma 1, $w' = \mathrm{Enc}_d(x)$ for some $x \in L_0(d)$ with the exact same depth parameter $d$, hence identical prefix and delimiter positions. Set $z := y - x \in \mathbb{F}_p^{c^d}$. Since $L(d)$ is an $\mathbb{F}_p$-linear subspace, $z \in L(d)$, and $v_{\mathrm{root}}(z) = v_{\mathrm{root}}(y) - v_{\mathrm{root}}(x) = 1 - 0 = 1 \not\equiv 0 \pmod p$.

**Claim (Primal Minimum Weight).** *Any $z \in L(d)$ with $v_{\mathrm{root}}(z) \neq 0$ has at least $(c - t + 1)^d$ nonzero leaves.*
*Proof of Claim.* By induction on $d \ge 0$. For $d = 0$, $v_{\mathrm{root}}(z) = z_0 \neq 0$ gives $1 = (c - t + 1)^0$ nonzero leaf. For $d \ge 1$, the vector of root-child sums $(v_{u_0}(z), \dots, v_{u_{c-1}}(z))$ belongs to $\mathrm{RS}[c, t]_p$ and has nonzero sum $v_{\mathrm{root}}(z) \neq 0$, so it is a nonzero codeword of $\mathrm{RS}[c, t]_p$. Since a nonzero polynomial of degree $< t$ over the field $\mathbb{F}_p$ has at most $t - 1$ roots among the $c$ distinct points $\omega^0, \dots, \omega^{c-1}$, at least $c - (t - 1) = c - t + 1$ children $u_i$ have $v_{u_i}(z) \neq 0$. Applying the induction hypothesis to the depth-$(d-1)$ subtree rooted at each such child yields at least $(c - t + 1) \cdot (c - t + 1)^{d-1} = (c - t + 1)^d$ nonzero leaves. $\blacksquare$

Now, at each leaf $\ell$ where $y_\ell \neq x_\ell$, the $\mathbb{F}_2$-linear map $u \mapsto \langle y_\ell, u \rangle_{\mathbb{F}_2} \oplus \langle x_\ell, u \rangle_{\mathbb{F}_2}$ is nonzero on $\mathbb{F}_2^m$, hence equals $1$ on exactly half of $\mathbb{F}_2^m$, i.e., $2^{m-1} = q/2$ indices $u$. Under the 2-bit encoding ($\mathtt{0} \mapsto 00$, $\mathtt{1} \mapsto 01$), each disagreeing symbol contributes exactly $1$ binary bit difference. Because leaves occupy pairwise disjoint bit intervals at identical positions in $\mathrm{Enc}_d(y)$ and $\mathrm{Enc}_d(x)$,
$$\mathrm{dist}_{\{0,1\}}\bigl(\mathrm{Enc}_d(y),\, \mathrm{Enc}_d(x)\bigr) \;\ge\; \frac{q}{2}\,(c - t + 1)^d.$$

Finally, write
$$\frac{\frac{q}{2}(c - t + 1)^d}{N_K(d)} \;=\; \frac{1}{4}\left(1 - \frac{t - 1}{c}\right)^d \cdot \frac{1}{1 + \alpha(d)}, \qquad \alpha(d) \;:=\; \frac{(c^d + 1)(\ell_{\mathrm{del}} + 2) + d \cdot 2^{d+1} + 1}{c^d q}.$$
For all $d \ge 2$ and $K \ge 1$:
- Since $t = d^K$ and $c \ge 4 d^{K+1} = 4 d t$, we have $\frac{t - 1}{c} < \frac{1}{4 d}$, so by Bernoulli's inequality:
  $$\left(1 - \frac{t - 1}{c}\right)^d \;>\; \left(1 - \frac{1}{4 d}\right)^d \;\ge\; 1 - d \cdot \frac{1}{4 d} \;=\; \frac{3}{4}.$$
- For the first term of $\alpha(d)$: $c^d \ge 16^2 = 256$ gives $\frac{c^d + 1}{c^d} \le \frac{257}{256}$. At $d = 2$, $\ell_{\mathrm{del}} + 2 = 4$ and $q \ge 32$, giving $\frac{\ell_{\mathrm{del}} + 2}{q} \le \frac{1}{8}$. For $d \ge 3$, since $4^{d-1} \ge d + 1$ we have $\ell_{\mathrm{del}} = \lceil \log_2(d + 1) \rceil \le 2 d - 2$, so $\ell_{\mathrm{del}} + 2 \le 2 d$, while $q \ge 4 d^2 + 1$, giving $\frac{\ell_{\mathrm{del}} + 2}{q} \le \frac{2 d}{4 d^2 + 1} < \frac{1}{2 d} \le \frac{1}{6}$. Hence $\frac{c^d + 1}{c^d} \cdot \frac{\ell_{\mathrm{del}} + 2}{q} \le \frac{257}{256} \cdot \frac{1}{6} < \frac{1}{5}$.
- For the second term of $\alpha(d)$: since $d \le 2^{d-1}$ for all $d \ge 2$, $d \cdot 2^{d+1} + 1 \le 2^{2d} + 1 \le 2 \cdot 4^d$, while $c^d q \ge 16^d \cdot 32$, so $\frac{d \cdot 2^{d+1} + 1}{c^d q} \le \frac{2 \cdot 4^d}{32 \cdot 16^d} = \frac{1}{16 \cdot 4^d} \le \frac{1}{256}$.

Therefore $\alpha(d) < \frac{1}{5} + \frac{1}{256} < \frac{1}{4}$, and consequently
$$\frac{\frac{q}{2}(c - t + 1)^d}{N_K(d)} \;>\; \frac{1}{4} \cdot \frac{3}{4} \cdot \frac{1}{1 + \frac{1}{4}} \;=\; \frac{3}{20} \;>\; \frac{1}{8}. \qquad \square$$

---

### Lemma 6 (Heavy-Child Witness Lemma & Exact Adaptive Query Lower Bound)
*For every $K \ge 1$, every $d \ge 2$, and every subset of leaves $Q \subseteq \{0, 1, \dots, c^d - 1\}$ of cardinality $|Q| < t^d$, there exists a vector $z \in L_1(d)$ such that $z_\ell = 0$ for all $\ell \in Q$.*

*Proof.* We prove the claim by induction on the tree depth $r \ge 0$ (holding $p, c, \omega, t$ fixed with $1 \le t < c$): for every $Q \subseteq \{0, \dots, c^r - 1\}$ with $|Q| < t^r$, there exists $z \in L(r)$ with $v_{\mathrm{root}}(z) = 1$ and $z|_Q = 0$.

- **Base case $r = 0$:** $|Q| < t^0 = 1$ forces $Q = \emptyset$; take $z = (1) \in \mathbb{F}_p^1$.
- **Inductive step ($r \ge 1$):** Partition $Q = Q_0 \sqcup Q_1 \sqcup \dots \sqcup Q_{c-1}$ across the $c$ depth-$(r-1)$ subtrees of the root. Define the set of *heavy* children
  $$H \;:=\; \bigl\{\, i \in \{0, 1, \dots, c - 1\} \;:\; |Q_i| \ge t^{r - 1} \,\bigr\}.$$
  Because $|Q| < t^r$, we have $|H| \cdot t^{r-1} \le \sum_{i \in H} |Q_i| \le |Q| < t^r$, so $|H| \le t - 1$. Consider the explicit polynomial
  $$P(X) \;:=\; (-1) \cdot \prod_{i \in H} \bigl(1 - \omega^{-i} X\bigr) \;\in\; \mathbb{F}_p[X].$$
  Then $\deg P = |H| \le t - 1 < t$, so $(P(\omega^0), \dots, P(\omega^{c-1})) \in \mathrm{RS}[c, t]_p$; $P(\omega^i) = 0$ for every $i \in H$; and $P(0) = -1 \pmod p$, so by Lemma 2 equation (2),
  $$\sum_{i = 0}^{c - 1} P(\omega^i) \;\equiv\; -P(0) \;\equiv\; 1 \pmod p.$$
  Now define $z = (z^{(0)}, \dots, z^{(c-1)}) \in \mathbb{F}_p^{c^r}$ on the $c$ subtrees as follows:
  - For every heavy child $i \in H$: set $z^{(i)} := \mathbf{0} \in \mathbb{F}_p^{c^{r-1}}$. Clearly $z^{(i)} \in L(r - 1)$, $v_{\mathrm{root}}(z^{(i)}) = 0 = P(\omega^i)$, and $z^{(i)}|_{Q_i} = 0$.
  - For every light child $i \notin H$: since $|Q_i| < t^{r-1}$, by the induction hypothesis there exists $w^{(i)} \in L(r - 1)$ with $v_{\mathrm{root}}(w^{(i)}) = 1$ and $w^{(i)}|_{Q_i} = 0$. Set $z^{(i)} := P(\omega^i) \cdot w^{(i)}$. By $\mathbb{F}_p$-linearity of $L(r - 1)$, $z^{(i)} \in L(r - 1)$, $v_{\mathrm{root}}(z^{(i)}) = P(\omega^i)$, and $z^{(i)}|_{Q_i} = 0$.

  Then $z$ satisfies all RS parity checks at heights $1, \dots, r - 1$ (since each $z^{(i)} \in L(r - 1)$), its root-child sums are $(P(\omega^0), \dots, P(\omega^{c-1})) \in \mathrm{RS}[c, t]_p$, its root sum is $\sum_{i=0}^{c-1} P(\omega^i) = 1$, and $z|_Q = 0$. $\square$

**Proof of the Adaptive Two-Sided Error Lower Bound (Part 2 of Main Theorem).**
Fix $d \ge 2$ and set $N := N_K(d)$. Note that $L_0(d)$ and $L_1(d)$ are nonempty cosets of the same subspace $L_0(d)$ inside $L(d)$ (nonemptiness of $L_1(d)$ follows from Lemma 6 with $Q = \emptyset$, and $\mathbf{0} \in L_0(d)$), so $|L_0(d)| = |L_1(d)| \ge 1$. Define:
- $\mathcal{D}_{\mathrm{YES}}$: sample $x \sim \mathrm{Unif}(L_0(d))$ and output $\mathrm{Enc}_d(x) \in L_K \cap \{0,1\}^N$;
- $\mathcal{D}_{\mathrm{NO}}$: sample $y \sim \mathrm{Unif}(L_1(d))$ and output $\mathrm{Enc}_d(y) \in \{0,1\}^N$.

By Lemma 5, every string in $\mathrm{supp}(\mathcal{D}_{\mathrm{NO}})$ is $\frac{1}{8}$-far from $L_K \cap \{0,1\}^N$.

Now let $A$ be any randomized adaptive algorithm on $\{0,1\}^N$ making at most $t^d - 1$ bit queries in the worst case. Conditioning on $A$'s internal random coins $\rho$, $A$ reduces to a deterministic adaptive decision tree $\mathcal{T}_\rho$ of depth at most $t^d - 1$. Consider any leaf $\lambda$ of $\mathcal{T}_\rho$. Along the unique root-to-$\lambda$ path, $\mathcal{T}_\rho$ queries a fixed set of bit indices $I_\lambda \subseteq \{0, \dots, N - 1\}$ with $|I_\lambda| \le t^d - 1$ and observes a fixed bit vector $a_\lambda \in \{0,1\}^{I_\lambda}$; an input $w \in \{0,1\}^N$ reaches $\lambda$ if and only if $w|_{I_\lambda} = a_\lambda$.

Let $Q_\lambda \subseteq \{0, \dots, c^d - 1\}$ be the set of tree leaves whose bit positions in $\mathrm{Enc}_d(\cdot)$ intersect $I_\lambda$. Because the bit positions of distinct tree leaves are disjoint, $|Q_\lambda| \le |I_\lambda| < t^d$. By Lemma 6, there exists $z_\lambda \in L_1(d)$ such that $(z_\lambda)_\ell = 0$ for every $\ell \in Q_\lambda$. The translation $\Phi_\lambda(x) := x + z_\lambda$ is a bijection from $L_0(d)$ onto $L_1(d)$ (with inverse $y \mapsto y - z_\lambda$). Moreover, for every $x \in L_0(d)$:
- $\mathrm{Enc}_d(x)$ and $\mathrm{Enc}_d(x + z_\lambda)$ are identical on all prefix and delimiter bit positions;
- for every $\ell \in Q_\lambda$, $(x + z_\lambda)_\ell = x_\ell$, so $\mathrm{Enc}_d(x)$ and $\mathrm{Enc}_d(x + z_\lambda)$ are identical on all bit positions belonging to leaf $\ell$.

Hence $\mathrm{Enc}_d(\Phi_\lambda(x))|_{I_\lambda} = \mathrm{Enc}_d(x)|_{I_\lambda}$ for all $x \in L_0(d)$, so $\Phi_\lambda$ restricts to a bijection between $\{x \in L_0(d) : \mathcal{T}_\rho(\mathrm{Enc}_d(x)) \text{ reaches } \lambda\}$ and $\{y \in L_1(d) : \mathcal{T}_\rho(\mathrm{Enc}_d(y)) \text{ reaches } \lambda\}$. Since $|L_0(d)| = |L_1(d)|$,
$$\Pr_{w \sim \mathcal{D}_{\mathrm{YES}}}[\mathcal{T}_\rho(w) \text{ reaches } \lambda] \;=\; \Pr_{w \sim \mathcal{D}_{\mathrm{NO}}}[\mathcal{T}_\rho(w) \text{ reaches } \lambda]$$
for every leaf $\lambda$ of $\mathcal{T}_\rho$. Summing over all accepting leaves $\lambda$ and averaging over $\rho$ yields
$$\Pr_{w \sim \mathcal{D}_{\mathrm{YES}}}[A(w) = \mathrm{ACCEPT}] \;=\; \Pr_{w \sim \mathcal{D}_{\mathrm{NO}}}[A(w) = \mathrm{ACCEPT}].$$
A valid two-sided error $\frac{1}{8}$-tester must accept every string in $\mathrm{supp}(\mathcal{D}_{\mathrm{YES}})$ with probability $\ge 2/3$ and every string in $\mathrm{supp}(\mathcal{D}_{\mathrm{NO}})$ with probability $\le 1/3$, requiring a difference of at least $1/3 > 0$ — contradiction. Therefore $q(1/8, N_K(d)) \ge t^d = d^{K d}$.

---

### Lemma 7 (Asymptotic Rate of $d^{Kd}$ vs. $N_K(d)$ and $2^{O(s(N_K(d)))}$)
*For every fixed $K \ge 1$, as $d \to \infty$,*
$$\frac{\log_2(d^{Kd})}{\log_2 N_K(d)} \;\ge\; \frac{K}{(K + 1)\bigl(1 + \frac{1}{d}\bigr) + \frac{3}{\log_2 d} + \frac{6}{d \log_2 d}} \;\longrightarrow\; \frac{K}{K + 1},$$
*so $q(1/8, N_K(d)) \ge d^{Kd} = N_K(d)^{\frac{K}{K+1} - o_K(1)}$.*

*Proof.* From Lemma 5 we have $\alpha(d) < 1/4$, and from Bertrand's postulate we have $c < 8 d^{K+1}$ and $q < 16 d^{K+1}$. Hence
$$N_K(d) \;=\; 2 c^d q (1 + \alpha(d)) \;<\; \frac{5}{2} \cdot (8 d^{K+1})^d \cdot 16 d^{K+1} \;=\; 40 \cdot 8^d \cdot d^{(K+1)(d+1)} \;<\; 2^{3 d + 6} \cdot d^{(K+1)(d+1)}.$$
Taking base-$2$ logarithms gives $\log_2 N_K(d) < (K+1)(d+1)\log_2 d + 3 d + 6$, while $\log_2(d^{Kd}) = K d \log_2 d$. Dividing yields the claimed inequality. In particular, for any space bound $s(n)$ with $C_K \log\log n \le s(n) = o(\log n)$, we have $L_K \in \mathrm{DSPACE}(s(n))$, while for every constant $A > 0$, $2^{A s(N_K(d))} = N_K(d)^{o(1)} < N_K(d)^{\frac{K}{K+1} - o_K(1)} \le q(1/8, N_K(d))$ for all sufficiently large $d$. This completes the disproof of Conjecture 1. $\square$

---

## 4. Remarks on Structural Barriers & Verification

1. **Why this bypasses linear-code dual-distance and uniform-entropy obstructions (`notes/scout-3-analysis.md`):** Although $L_0(d)$ is built from an $\mathbb{F}_p$-linear code $L(d)$ of small cut communication complexity ($O_K(d^{K+1}\log d) = \mathrm{polylog}(N)$ bits across every prefix/suffix cut, and dual distance $t + 1$ at height $1$, since $\mathrm{RS}[c, t]_p^\perp$ is an MDS code of dimension $c - t$ and minimum distance $t + 1$), the hard NO distribution $\mathcal{D}_{\mathrm{NO}}$ is **not** uniform over $\{0,1\}^N$ — it is the structured coset $L_1(d)$, which satisfies all low-weight parity checks of $L(d)$ and differs only on the global root-sum functional $\mathbf{1}$. While $\min_{w \in L(d)^\perp \setminus \{0\}} |w| = t + 1 = O_K(\mathrm{polylog}\, N)$, the relative dual distance $\min_{w \in \mathbf{1} + L(d)^\perp} |w|$ equals $t^d = d^{Kd} = N^{\frac{K}{K+1} - o(1)}$.
2. **Mechanical verification (`verify.py`):** The companion pure-exact zero-float script [`verify.py`](verify.py) (run via `.venv/bin/python -B -W error -u targets/lachish-newman-shapira-tr06-103-space-query/verify.py`) independently verifies:
   - Exact DFT parity-check equivalence, exact dimension $\dim_{\mathbb{F}_p} L(d) = 1 + (t-1)\sum_{r=0}^{d-1} c^r$, exact primal minimum weight $\min_{z \in L_1(d)} |z| = (c - t + 1)^d$, and exact coset dual weight $\min_{w \in \mathbf{1} + L(d)^\perp} |w| = t^d$ over $\mathbb{F}_p$;
   - Constructive Lemma 6 witnesses $z \in L_1(d)$ avoiding **all** $\binom{16}{3} = 560$ subsets $Q$ of size $t^d - 1 = 3$ for $(p,t,d)=(5,2,2)$ and structured/random subsets of size $t^d - 1$ for $(5,3,2)$, $(5,2,3)$, $(7,3,2)$, and the actual $d=2, K=1$ instance $(17,2,2)$;
   - Exhaustive check of exact Tree Skeleton Uniqueness (Lemma 3) on small $(c, d)$ and exact pairwise binary Hadamard distance $2^{m-1}$;
   - Exact rational (`fractions.Fraction`) verification of $N_K(d) < N_K(d+1)$ and $\frac{(q/2)(c-t+1)^d}{N_K(d)} > \frac{3}{20} > \frac{1}{8}$ for $d = 2, \dots, 30$ and $K = 1, 2, 3$;
   - End-to-end execution of an instrumented single-head read-only-input Turing machine simulator `SpaceBoundedTM` implementing Phases 1–6 verbatim on actual $N_1(2) = 18{,}474$-bit binary inputs (YES words, NO words in $L_1(2)$, and 14 adversarial/malformed inputs), confirming exact acceptance/rejection and exact work-tape bit usage $O(\log\log n)$.
