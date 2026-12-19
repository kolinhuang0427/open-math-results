# Disproof of Kowshik–Kumar's Block Computation Optimality Conjecture

**Targets:**
- Hemant Kowshik and P. R. Kumar, *"Optimal ordering of transmissions for computing Boolean threshold functions"* (`arXiv:1004.5571v1 [cs.IT]`, Apr 2010; *ISIT 2010*), Section II Conjecture (`kowshik_kumar_isit10_seqtest.tex`, ll. 196–202).
- Hemant Kowshik and P. R. Kumar, *"Optimal Computation of Symmetric Boolean Functions in Collocated Networks"* (`arXiv:1105.1242v1 [cs.IT]`, May 2011; *IEEE J. Sel. Areas Commun.* Apr 2013, `DOI:10.1109/jsac.2013.130403`), Section IV Conjecture (`ll. 594–610`).

---

## Theorem

Consider zero-error interactive block computation of Boolean threshold functions $\Pi_{n-k}(\mathbf{X}^n)$ over a collocated broadcast network with independent measurements $X_i \sim \mathrm{Bernoulli}(p_i)$ ($p_1 \le \dots \le p_n$), where every node must recover $\Pi_{n-k}(\mathbf{X}^{n,(t)})$ for all $t = 1, \dots, N$ with zero error using collision-free, prefix-free interactive transmissions.

1. **Refutation for $n = 2, k = 0$ ($\Pi_2 = \mathrm{AND}$) with $p_1 = p_2 = \frac{1}{2}$:**
   Every coherent (recursive full-block Huffman) strategy has expected total bits at least $\frac{3}{2} N$ for every $N \ge 1$ ($\mathcal{C}_U(\mathrm{AND}) = \frac{3}{2}$). By contrast, an explicit 4-round zero-error prefix-free interactive protocol on blocks of $N = 2M$ i.i.d. instances achieves
   $$\mathbb{E}\bigl[L(2M)\bigr] < \frac{52 - 3\log_2 3}{16}\, M + 5,$$
   hence asymptotic rate
   $$\mathcal{C}(\mathrm{AND}) \le \frac{52 - 3\log_2 3}{32} = \frac{3}{2} - \frac{\log_2(27/16)}{32} \approx 1.476410 < \frac{3}{2} = \mathcal{C}_U(\mathrm{AND}).$$
   In particular, for every integer $M \ge 107$ (i.e., every even block length $N \ge 214$), $\mathbb{E}[L(2M)] < 3M = \frac{3}{2} N$.

2. **Refutation of the claimed lower-bound inequality in `1105.1242` eq. (`block_lower_bound`):**
   For single-instance $\mathrm{AND}$ with $p_1 = p_2 = \frac{1}{2}$, $\mathcal{C}_L(\mathrm{AND}) = \frac{3}{2}$, so $\mathcal{C}(\mathrm{AND}) < \mathcal{C}_L(\mathrm{AND})$, showing that $\mathcal{C}_L(\Pi_{n-k}(\mathbf{X}^n))$ does **not** lower-bound the zero-error block-computation complexity $\mathcal{C}(\Pi_{n-k}(\mathbf{X}^n))$.

3. **Refutation for strictly ordered probabilities ($p_1 < p_2$):**
   For `AND` ($n = 2, k = 0$) with $(p_1, p_2) = (\frac{2}{5}, \frac{9}{20})$, the coherent strategy costs $\mathcal{C}_U(\mathrm{AND}) = h(\frac{2}{5}) + \frac{2}{5} h(\frac{9}{20}) \approx 1.368060$, whereas the exact same 4-round protocol achieves rate $R_{\mathrm{4rd}}(\frac{2}{5}, \frac{9}{20}) \approx 1.347975 < \mathcal{C}_U(\mathrm{AND})$ (saving $> 0.02008$ bits/instance; by complementing both bits $X_i \mapsto 1 - X_i$, `OR` at $p_1 = \frac{11}{20} < p_2 = \frac{3}{5}$ likewise fails).

4. **Refutation for all $n \ge 2$ and all $0 \le k \le n - 1$:**
   At $p_1 = \dots = p_n = \frac{1}{2}$, replacing every 2-node $\mathrm{AND}$ or $\mathrm{OR}$ leaf of the coherent protocol tree with the 4-round protocol yields asymptotic rate at most
   $$\mathcal{C}_U(\Pi_{n-k}) - 2^{-(n-2)} \cdot \frac{\log_2(27/16)}{32} < \mathcal{C}_U(\Pi_{n-k})$$
   (and by continuity of both rates in $(p_1, \dots, p_n)$, the strict inequality persists for strictly ordered probabilities $p_1 < \dots < p_n$ sufficiently close to $\frac{1}{2}$).

---

## Proof

Throughout, $h(p) := -p\log_2 p - (1-p)\log_2(1-p)$ denotes the binary entropy function, and $H(P) := -\sum_x P(x)\log_2 P(x)$ denotes the Shannon entropy of a discrete distribution $P$. We use the standard Huffman / Shannon prefix-coding bound: for any probability distribution $P$ on a finite set $\mathcal{X}$, an optimal prefix-free (Huffman) code $c : \mathcal{X} \to \{0, 1\}^*$ satisfies $\mathbb{E}_{X \sim P}[|c(X)|] < H(P) + 1$ (and conversely, any prefix-free code for $X$ satisfies $\mathbb{E}[|c(X)|] \ge H(P)$).

### Part 1: Exact Lower Bound on the Conjectured Strategy

In the conjectured strategy of `1004.5571` §II (`ll. 198–202`) and `1105.1242` §IV (`dyn_prog_eqn_block`), for $n = 2, k = 0$ ($\Pi_2(X_1, X_2) = X_1 \land X_2$, with $p_1 \le p_2$), node 1 first transmits its entire $N$-bit block $X_1^N \in \{0, 1\}^N$ using a prefix-free (Huffman) code. Then, on the random subset $I(X_1^N) := \{t \in \{1, \dots, N\} : X_{1, t} = 1\}$ of size $W := |X_1^N|_1$, node 2 must reveal $X_{2, t}$ for every $t \in I(X_1^N)$ with zero error (because changing a single bit $X_{2, t}$ flips $X_{1, t} \land X_{2, t}$ when $X_{1, t} = 1$). Since $X_1^N$ and $X_2^N$ are independent:
- Node 1's prefix-free message has expected length at least $H(X_1^N) = N h(p_1)$.
- Conditioned on any realization $X_1^N = x_1^N$, node 2's subsequent prefix-free message uniquely determines the $W$-bit vector $(X_{2, t})_{t \in I(x_1^N)} \sim \mathrm{Bernoulli}(p_2)^{\otimes W}$, so its conditional expected length is at least $W h(p_2)$.

Taking expectations over $X_1^N$ ($\mathbb{E}[W] = N p_1$) yields, for **every** $N \ge 1$:
$$\mathbb{E}\bigl[L_{\mathrm{conj}}(N)\bigr] \ge N\bigl(h(p_1) + p_1 h(p_2)\bigr) = N\,\mathcal{C}_U(\mathrm{AND}).$$
In particular, at $p_1 = p_2 = \frac{1}{2}$, $\mathbb{E}[L_{\mathrm{conj}}(N)] \ge \frac{3}{2} N$ for every $N \ge 1$.

---

### Part 2: The 4-Round Zero-Error Prefix-Free Protocol for `AND` ($N = 2M$)

Group the $N = 2M$ i.i.d. instances into $M$ disjoint pairs $j = 1, \dots, M$. Write $X_1^{(j)}, X_2^{(j)} \in \{00, 01, 10, 11\}$ for node 1's and node 2's pairs of bits in pair $j$. Both nodes seek the bitwise AND $Z^{(j)} := X_1^{(j)} \land X_2^{(j)} \in \{00, 01, 10, 11\}$ for all $j = 1, \dots, M$.

Let $(p_1, p_2) \in (0, 1)^2$ be arbitrary, and define the shorthand probabilities:
$$q_i := (1 - p_i)^2 = \Pr\bigl[X_i^{(j)} = 00\bigr], \qquad a_i := \frac{p_i(1 - p_i)}{1 - q_i}, \qquad b_i := \frac{p_i^2}{1 - q_i} \qquad (i = 1, 2).$$
Note that conditioned on $X_i^{(j)} \neq 00$, the distribution $Q_i$ of $X_i^{(j)}$ on $\{01, 10, 11\}$ assigns probabilities $(a_i, a_i, b_i)$ (with $2a_i + b_i = 1$). Denote its entropy by $H(Q_i) := -2a_i\log_2 a_i - b_i\log_2 b_i$.

Execute the following 4-round interactive broadcast protocol (with no length headers needed — every message's distribution and block size are common knowledge from earlier broadcasts; whenever an active count equals $0$, the round sends the empty string of $0$ bits):

1. **Round 1 (Node 1 broadcasts):** Send the $M$-bit indicator vector $m_1 = (m_1^{(1)}, \dots, m_1^{(M)}) \in \{0, 1\}^M$ where $m_1^{(j)} := \mathbf{1}[X_1^{(j)} \neq 00]$, encoded with an optimal Huffman code for $\mathrm{Bernoulli}(1 - q_1)^{\otimes M}$.
   - Both nodes decode $m_1$ uniquely and determine the active index set $S_1 := \{j \in [M] : m_1^{(j)} = 1\}$ of size $K_1 := |S_1|$.
   - For every $j \notin S_1$, both nodes output $Z^{(j)} = 00$ (since $X_1^{(j)} = 00$).

2. **Round 2 (Node 2 broadcasts):** If $K_1 > 0$, send the $K_1$-bit indicator vector $m_2 = (\mathbf{1}[X_2^{(j)} \neq 00])_{j \in S_1}$, encoded with an optimal Huffman code for $\mathrm{Bernoulli}(1 - q_2)^{\otimes K_1}$.
   - Both nodes decode $m_2$ uniquely and determine $S_2 := \{j \in S_1 : m_2^{(j)} = 1\}$ of size $K_2 := |S_2|$.
   - For every $j \in S_1 \setminus S_2$, both nodes output $Z^{(j)} = 00$ (since $X_2^{(j)} = 00$).

3. **Round 3 (Node 1 broadcasts):** If $K_2 > 0$, send the tuple $(X_1^{(j)})_{j \in S_2} \in \{01, 10, 11\}^{K_2}$, encoded with an optimal Huffman code for $Q_1^{\otimes K_2}$.
   - Both nodes decode $(X_1^{(j)})_{j \in S_2}$ uniquely and partition $S_2 = S_{11} \sqcup S_{\mathrm{other}}$, where $S_{11} := \{j \in S_2 : X_1^{(j)} = 11\}$ (size $K_{11}$) and $S_{\mathrm{other}} := \{j \in S_2 : X_1^{(j)} \in \{01, 10\}\}$ (size $K_{\mathrm{other}} = K_2 - K_{11}$).

4. **Round 4 (Node 2 broadcasts two messages):**
   - **(4a)** If $K_{11} > 0$, send $(X_2^{(j)})_{j \in S_{11}} \in \{01, 10, 11\}^{K_{11}}$ using an optimal Huffman code for $Q_2^{\otimes K_{11}}$. For each $j \in S_{11}$, both nodes know $X_1^{(j)} = 11$ and $X_2^{(j)}$, hence output $Z^{(j)} = X_2^{(j)}$.
   - **(4b)** If $K_{\mathrm{other}} > 0$, for each $j \in S_{\mathrm{other}}$, let $\overline{X}_1^{(j)} \in \{01, 10\}$ denote the bitwise complement of $X_1^{(j)}$ (so $\overline{01} = 10$ and $\overline{10} = 01$). Send the $K_{\mathrm{other}}$-bit vector $m_{4b} := (\mathbf{1}[X_2^{(j)} = \overline{X}_1^{(j)}])_{j \in S_{\mathrm{other}}}$ using an optimal Huffman code for $\mathrm{Bernoulli}(a_2)^{\otimes K_{\mathrm{other}}}$. For each $j \in S_{\mathrm{other}}$:
     - if $m_{4b}^{(j)} = 1$, then $X_2^{(j)} = \overline{X}_1^{(j)}$, so $Z^{(j)} = X_1^{(j)} \land \overline{X}_1^{(j)} = 00$;
     - if $m_{4b}^{(j)} = 0$, then $X_2^{(j)} \in \{X_1^{(j)}, 11\}$, so $Z^{(j)} = X_1^{(j)}$ (both nodes know $X_1^{(j)}$ from Round 3!).

**Correctness (Zero-error & prefix-free):** Every pair $j \in [M]$ falls into exactly one of the 9 disjoint combinatorial rectangles (for each $j$, the protocol specifies a valid deterministic zero-error communication tree on $\{0, 1\}^2 \times \{0, 1\}^2$):
- $\{00\} \times \{00, 01, 10, 11\} \mapsto 00$,
- $\{01, 10, 11\} \times \{00\} \mapsto 00$,
- $\{01\} \times \{10\} \mapsto 00$, $\quad \{01\} \times \{01, 11\} \mapsto 01$,
- $\{10\} \times \{01\} \mapsto 00$, $\quad \{10\} \times \{10, 11\} \mapsto 10$,
- $\{11\} \times \{01\} \mapsto 01$, $\quad \{11\} \times \{10\} \mapsto 10$, $\quad \{11\} \times \{11\} \mapsto 11$.

Each round's codeword is self-delimiting (prefix-free) conditioned on the common-knowledge active subset from prior rounds, and the protocol is strictly collision-free (one designated speaker per round depending only on prior broadcasts). Every node recovers $Z^{(j)}$ for all $j \in [M]$ with zero error.

**Exact expected bit length:** Because pairs are i.i.d. and $X_1^{(j)} \perp X_2^{(j)}$:
- $m_1 \sim \mathrm{Bern}(1 - q_1)^{\otimes M}$ unconditionally ($\mathbb{E}[K_1] = M(1 - q_1)$);
- conditioned on $m_1$, the entries of $m_2$ on $S_1$ are i.i.d. $\mathrm{Bern}(1 - q_2)$ ($\mathbb{E}[K_2] = M(1 - q_1)(1 - q_2)$);
- conditioned on $(m_1, m_2)$, the tuples $(X_1^{(j)})_{j \in S_2}$ and $(X_2^{(j)})_{j \in S_2}$ are independent, with $X_1^{(j)} \stackrel{\text{i.i.d.}}{\sim} Q_1$ and $X_2^{(j)} \stackrel{\text{i.i.d.}}{\sim} Q_2$ ($\mathbb{E}[K_{11}] = M(1 - q_1)(1 - q_2) b_1$, $\mathbb{E}[K_{\mathrm{other}}] = M(1 - q_1)(1 - q_2)(2a_1)$);
- conditioned on $(m_1, m_2, (X_1^{(j)})_{j \in S_2})$, $(X_2^{(j)})_{j \in S_{11}} \stackrel{\text{i.i.d.}}{\sim} Q_2$, and for each $j \in S_{\mathrm{other}}$ (since $X_1^{(j)} \in \{01, 10\}$ is a single element of $\{01, 10\}$ and $\Pr[X_2^{(j)} = 01 \mid X_2^{(j)} \neq 00] = \Pr[X_2^{(j)} = 10 \mid X_2^{(j)} \neq 00] = a_2$), the bits $m_{4b}^{(j)} = \mathbf{1}[X_2^{(j)} = \overline{X}_1^{(j)}]$ are i.i.d. $\mathrm{Bern}(a_2)$!

Applying the Huffman bound $\mathbb{E}[|c(X)|] < H(X) + 1$ to each of the 5 messages (1, 2, 3, 4a, 4b; sending $0$ bits when the count is $0$) and taking expectations gives, for **every** $M \ge 1$:
$$\mathbb{E}\bigl[L(2M)\bigr] < M \cdot E_{\mathrm{4rd}}(p_1, p_2) + 5,$$
where
$$E_{\mathrm{4rd}}(p_1, p_2) := h(q_1) + (1 - q_1) h(q_2) + (1 - q_1)(1 - q_2)\bigl(H(Q_1) + b_1 H(Q_2) + 2a_1 h(a_2)\bigr).$$
(By the chain rule for entropy, $E_{\mathrm{4rd}}(p_1, p_2)$ equals the exact Shannon entropy of the 9-rectangle partition above.) Thus the asymptotic zero-error block rate satisfies $\mathcal{C}(\mathrm{AND}) \le R_{\mathrm{4rd}}(p_1, p_2) := \frac{1}{2} E_{\mathrm{4rd}}(p_1, p_2)$.

---

### Part 3: Evaluation at $p_1 = p_2 = \frac{1}{2}$, Finite Block $N = 214$, and General $(n, k)$

1. **Exact evaluation at $p_1 = p_2 = \frac{1}{2}$:**
   Here $q_1 = q_2 = \frac{1}{4}$, $1 - q_i = \frac{3}{4}$, $a_1 = a_2 = b_1 = b_2 = \frac{1}{3}$, so $h(\frac{1}{4}) = 2 - \frac{3}{4}\log_2 3$, $H(Q_i) = \log_2 3$, and $h(\frac{1}{3}) = \log_2 3 - \frac{2}{3}$. Thus
   $$\begin{aligned}
   E_{\mathrm{4rd}}\!\left(\tfrac{1}{2}, \tfrac{1}{2}\right)
   &= \frac{7}{4}\left(2 - \frac{3}{4}\log_2 3\right) + \frac{9}{16}\left(\log_2 3 + \frac{1}{3}\log_2 3 + \frac{2}{3}\left(\log_2 3 - \frac{2}{3}\right)\right) \\
   &= \left(\frac{7}{2} - \frac{21}{16}\log_2 3\right) + \left(\frac{9}{8}\log_2 3 - \frac{1}{4}\right) \\
   &= \frac{13}{4} - \frac{3}{16}\log_2 3 = \frac{52 - 3\log_2 3}{16} = 3 - \frac{\log_2(27/16)}{16}.
   \end{aligned}$$
   Since $\left(\frac{27}{16}\right)^4 = \frac{531441}{65536} > 8 = 2^3$ (as $27^4 = 531441 > 524288 = 8 \cdot 16^4$), we have $\log_2(27/16) > \frac{3}{4}$, and therefore
   $$E_{\mathrm{4rd}}\!\left(\tfrac{1}{2}, \tfrac{1}{2}\right) < 3 - \frac{3}{64}.$$
   Hence for every $M \ge 107$ ($N = 2M \ge 214$):
   $$\mathbb{E}\bigl[L(2M)\bigr] < \left(3 - \frac{3}{64}\right) M + 5 = 3M - \frac{3M - 320}{64} \le 3M - \frac{1}{64} < 3M = \frac{3}{2} N \le \mathbb{E}\bigl[L_{\mathrm{conj}}(N)\bigr].$$
   Dividing by $2M$ and letting $M \to \infty$ gives $\mathcal{C}(\mathrm{AND}) \le \frac{52 - 3\log_2 3}{32} \approx 1.476410 < \frac{3}{2} = \mathcal{C}_U(\mathrm{AND})$. This disproves `1004.5571` §II Conjecture and the optimality claim of `1105.1242` §IV Conjecture.

2. **Refutation of $\mathcal{C}_L(\mathrm{AND}) \le \mathcal{C}(\mathrm{AND})$ in `1105.1242` eq. (`block_lower_bound`):**
   For single-instance $\mathrm{AND}$ ($n = 2, k = 0$), the fooling set $E_{2, 2} = \{(0, 1), (1, 0), (1, 1)\}$ has size $3$. Any monochromatic rectangle partition of $\{0, 1\}^2$ keeping elements of $E_{2, 2}$ in distinct rectangles has at least $3$ rectangles; since the only $1$-input is $(1, 1)$, it must isolate $(1, 1)$ (prob $\frac{1}{4}$), isolate $(0, 1)$ and $(1, 0)$ in separate $0$-rectangles, and place $(0, 0)$ (prob $\frac{1}{4}$) into at most one of those two $0$-rectangles (or a separate rectangle). The distribution on rectangles is either $(\frac{1}{2}, \frac{1}{4}, \frac{1}{4})$ (entropy $\frac{3}{2}$) or $(\frac{1}{4}, \frac{1}{4}, \frac{1}{4}, \frac{1}{4})$ (entropy $2$), so $\mathcal{C}_L(\mathrm{AND}) = \frac{3}{2}$. Since $\mathcal{C}(\mathrm{AND}) \le \frac{52 - 3\log_2 3}{32} < \frac{3}{2} = \mathcal{C}_L(\mathrm{AND})$, eq. (`block_lower_bound`) of `1105.1242` fails for block computation. *(Why: although $E_{2,2}^2 = \{(X_1, X_2) \in \{0,1\}^2 \times \{0,1\}^2 : X_1 \lor X_2 = 11\}$ is a $9$-element fooling set for $\mathrm{AND}^{\otimes 2}$ — with exactly one element in each of our $9$ rectangles! — minimum partition entropy is strictly subadditive: the non-product distribution $\frac{1}{16}(4, 3, 2, 2, 1, 1, 1, 1, 1)$ has entropy $\frac{52 - 3\log_2 3}{16} < 3 = 2 \cdot \mathcal{C}_L(\mathrm{AND})$.)*

3. **Strictly ordered case ($p_1 < p_2$):**
   Take $(p_1, p_2) = (\frac{2}{5}, \frac{9}{20})$ for `AND` ($n = 2, k = 0$). Then $q_1 = \frac{9}{25}$, $q_2 = \frac{121}{400}$, $1 - q_1 = \frac{16}{25}$, $1 - q_2 = \frac{279}{400}$, $a_1 = \frac{3}{8}$, $b_1 = \frac{1}{4}$, $a_2 = \frac{11}{31}$, $b_2 = \frac{9}{31}$. We obtain
   $$\mathcal{C}_U(\mathrm{AND}) = h\!\left(\tfrac{2}{5}\right) + \frac{2}{5} h\!\left(\tfrac{9}{20}\right) \approx 1.368060, \qquad R_{\mathrm{4rd}}\!\left(\tfrac{2}{5}, \tfrac{9}{20}\right) \approx 1.347975 < \mathcal{C}_U(\mathrm{AND}) - 0.020,$$
   so for all sufficiently large $M$ (indeed all $M \ge 125$), $\mathbb{E}[L(2M)] < 2M \cdot \mathcal{C}_U(\mathrm{AND}) \le \mathbb{E}[L_{\mathrm{conj}}(2M)]$. (The certified rational inequality is verified directly in `verify.py` via exact Taylor/rational enclosures for $\log_2$.) By complementing both inputs ($X_i \mapsto 1 - X_i$), $\mathrm{OR}$ ($n = 2, k = 1$) with $p_1 = \frac{11}{20} < p_2 = \frac{3}{5}$ achieves the exact same saving $> 0.020$ bits/instance over $\mathcal{C}_U(\mathrm{OR})$.

4. **Extension to all $n \ge 2$ and all $0 \le k \le n - 1$:**
   At $p_1 = \dots = p_n = \frac{1}{2}$, consider the coherent recursion tree for $\Pi_{n-k}(\mathbf{X}^n)$ down to depth $n - 2$, where $2$ active nodes remain and the remaining threshold is $\theta' = (n - k) - s \in \{2 - k, \dots, n - k\}$ (where $s \in \{0, \dots, n - 2\}$ is the number of $1$s revealed along the root-to-leaf path).
   - If $k \le n - 2$, choose $s = n - k - 2 \in \{0, \dots, n - 2\}$: the remaining function is $\Pi_2 = \mathrm{AND}$ on 2 nodes (probability $\binom{n-2}{s} 2^{-(n-2)} \ge 2^{-(n-2)}$).
   - If $k = n - 1$, choose $s = 0$: the remaining function is $\Pi_1 = \mathrm{OR}$ on 2 nodes (probability $2^{-(n-2)}$).
   Replacing every remaining 2-node $\mathrm{AND}$ or $\mathrm{OR}$ subblock (by applying our 4-round protocol, or its bit-complemented version for $\mathrm{OR}$, on disjoint pairs of instances within that subblock, plus at most $2$ bits for a leftover instance if the subblock size is odd — expected overhead $\le 7$ bits per leaf, i.e. $O_n(1/N) = o(1)$ per instance!) yields a valid zero-error prefix-free interactive strategy for $\Pi_{n-k}(\mathbf{X}^n)$ with asymptotic rate at most
   $$\mathcal{C}_U(\Pi_{n-k}) - 2^{-(n-2)} \cdot \frac{\log_2(27/16)}{32} < \mathcal{C}_U(\Pi_{n-k}).$$
   *(For strictly ordered $p_1 < \dots < p_n$, since $\mathcal{C}_U(\Pi_{n-k})$ and the rate of the modified protocol are both continuous functions of $(p_1, \dots, p_n)$ on $(0, 1)^n$ — the threshold $n - 2$ recursion tree being fixed to the conjectured ordering $k+1$ — the strict inequality holds for all sufficiently small perturbations $\frac{1}{2} - \varepsilon < p_1 < \dots < p_n < \frac{1}{2} + \varepsilon$ as well!)* $\blacksquare$
