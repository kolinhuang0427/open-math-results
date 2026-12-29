# Proof: Problem 3 with the Price-Relative Index ($\Phi_4$) Is NP-Hard

**Target:** Open problem of Kao and Tate, *"Designing Proxies for Stock Market Indices is Computationally Hard,"* `arXiv:cs/0011016v1` (*SODA 1999*, pp. 933–934, ACM DL id `10.5555/314382.314488`; *Quantitative Finance* **1**(3):361–371, 2001, `doi:10.1088/1469-7688/1/3/307`, `doi:10.1080/713665725`), Section 4.3, `paper.tex:1201–1205`:

> *"Finally, we end this section by noting that our final problem, sacrificing return for less volatility, does not have independent column values as problems 1 and 2 did, and so the above transformation idea does not work. We leave the complexity of the combination of price-relative index and problem 3 as an open problem."*

(Also `paper.tex:80–82` conjectures that this remaining twelfth case is NP-complete.)

---

## Definitions (verbatim from `paper.tex:112–115, 194–231`)

For a nonempty set of stocks $\mathcal{B}$ of size $b \ge 1$ with prices $S_{x,t} > 0$ ($t = 0,\dots,f$):
- **Price-relative index:** $\Phi_4(\mathcal{B},t) = \left(\prod_{x \in \mathcal{B}} \frac{S_{x,t}}{S_{x,0}}\right)^{1/b}$. (Note $\Phi_4(\mathcal{B},0) = 1$.)
- **One-period return ($t \ge 1$):** $R_4(\mathcal{B},t) = \ln \frac{\Phi_4(\mathcal{B},t)}{\Phi_4(\mathcal{B},t-1)}$.
- **Average return ($s \ge 1$):** $\overline{R}_4(\mathcal{B},s) = \frac{1}{s}\sum_{t=1}^s R_4(\mathcal{B},t)$.
- **Volatility ($s \ge 2$):**
  $$\Delta_4(\mathcal{B},s) = \sqrt{\frac{\sum_{t=1}^s \bigl(R_4(\mathcal{B},t) - \overline{R}_4(\mathcal{B},s)\bigr)^2}{s-1}}.$$
- **Problem 3 (sacrificing return for less volatility, $j=4$):** Given a market $\mathcal{M}$ of $m$ stocks, prices $S_{x,t} \ge 0$ ($t=0,\dots,f$), share counts $w_x$, reals $\alpha, \beta > 0$, and integer $k > 0$, find a (nonempty) subset $\mathcal{M}_k \subseteq \mathcal{M}$ with $1 \le |\mathcal{M}_k| \le k$ such that
  $$\frac{\Phi_4(\mathcal{M}_k,t)}{\Phi_4(\mathcal{M}_k,0)} \ge \alpha \cdot \frac{\Phi_4(\mathcal{M},t)}{\Phi_4(\mathcal{M},0)} \quad \text{for all } t = 1,\dots,f, \tag{1}$$
  $$\Delta_4(\mathcal{M}_k,s) \le \beta \cdot \Delta_4(\mathcal{M},s) \quad \text{for all } s = 2,\dots,f. \tag{2}$$

*(Nonemptiness is implicit in the definition of $\Phi_4(\mathcal{B},t)$, since $1/b$ is undefined at $b=0$.)*

---

## Theorem

Let $\alpha = p_\alpha / q_\alpha > 0$ and $\beta = p_\beta / q_\beta > 0$ be rational numbers ($p_\alpha, q_\alpha, p_\beta, q_\beta \in \mathbb{Z}_{\ge 1}$) of bit length polynomial in the input size, with $1/\beta \le n^{O(1)}$. Then Problem 3 with the price-relative index $\Phi_4$ (with strictly positive integer prices $S_{x,t} \in \mathbb{Z}_{\ge 1}$ in standard binary encoding, and unit share counts $w_x = 1$) is **NP-hard** (via a polynomial-time many-one reduction from **Set Cover**).

In particular, this holds for every fixed constant pair $\alpha, \beta > 0$, as well as for all $2^{-n^{O(1)}} \le \alpha \le 2^{n^{O(1)}}$ and $\beta \ge n^{-O(1)}$ — strictly subsuming the parameter range ($0 < \alpha \le n^{O(1)}$, $\beta = \Omega(\log k / \log n)$) used in Kao and Tate's Problem 3 hardness proofs for $\Phi_1, \Phi_2, \Phi_3$.

*(Precision / encoding notes: (a) We claim **NP-hard** rather than NP-complete because for general integer prices, verifying (2) compares quadratic forms in logarithms of rationals, whose polynomial-time decidability is not established here; on the reduced instances, all prices are powers of $2$, so $\ln 2$ cancels and verification is exact integer arithmetic. (b) As in Kao and Tate's Section 4.3 reductions for Problems 1 and 2 with $\Phi_4$—which set $S''_{i,t} = 2^{S'_{i,t}}$ at `paper.tex:1129`—the constructed prices $S_{x,t} = 2^{r_{x,t}}$ are integers of polynomial **bit length**; strong NP-hardness with polynomially bounded unary prices is not claimed here.)*

---

## Construction (Reduction from Set Cover)

Given an instance $(U, \mathcal{C}, k)$ of Set Cover with universe $U = \{1,\dots,u\}$, collection $\mathcal{C} = \{C_1,\dots,C_n\}$ of subsets of $U$, and budget $k$: trivial cases ($u = 0$ or $k > n$) are handled directly, so assume $u \ge 1$, $n \ge 1$, and $1 \le k \le n$.

Let $q = \lfloor \log_2 \alpha \rfloor \in \mathbb{Z}$, and write $\log_2 \alpha = q + \gamma$ with $\gamma \in [0, 1)$. (From $p_\alpha, q_\alpha$, $q$ is computed in polynomial time from the bit lengths of $p_\alpha$ and $q_\alpha$: if $b_p = \lfloor \log_2 p_\alpha \rfloor$ and $b_q = \lfloor \log_2 q_\alpha \rfloor$, then $q = b_p - b_q$ if $p_\alpha \cdot 2^{b_q} \ge q_\alpha \cdot 2^{b_p}$, and $q = b_p - b_q - 1$ otherwise. In particular, $|q|$ is bounded by the bit length of $\alpha$ plus $1$.)

Define the positive integer parameters:
$$f = u + k + 3,$$
$$S = \max\!\left(2k(k+2)(|q| + 2),\; \left\lceil \frac{\sqrt{18 f k^2}}{\beta} \right\rceil\right),$$
$$M_0 = 2n(3k + |q| + 2), \qquad M = (k + 1) M_0, \qquad m = n + M.$$
(Note that $\lceil \sqrt{18 f k^2}/\beta \rceil$ is the smallest integer $S \ge 1$ satisfying $p_\beta^2 S^2 \ge 18 f k^2 q_\beta^2$, computable in polynomial time by binary search.)

Construct a market $\mathcal{M}$ of $m$ stocks partitioned into:
- **$n$ coding stocks** $i \in \{1,\dots,n\}$ (corresponding to $C_i \in \mathcal{C}$), and
- **$k + 1$ dummy blocks** $D_1,\dots,D_{k+1}$, each consisting of $M_0$ identical stocks.

Set all share counts $w_x = 1$, and define prices $S_{x,t} = 2^{r_{x,t}}$ for $t = 0,\dots,f$, with $r_{x,0} = 0$ (so $S_{x,0} = 1$) for all $x \in \mathcal{M}$, and for $t \ge 1$:

- **Coding stock $i \in \{1,\dots,n\}$:**
  $$r_{i,t} = \begin{cases}
    S & t = 1, \\
    2S & t = 2, \\
    tS + 3k \cdot \mathbf{1}[t - 2 \in C_i] & t \in \{3,\dots,u+2\}, \\
    tS & t \in \{u+3,\dots,f\}.
  \end{cases}$$
- **Dummy stock $d \in D_j$ ($j \in \{1,\dots,k+1\}$):** writing $t_{j'} = u + 2 + j'$ for $j' \in \{1,\dots,k+1\}$,
  $$r_{d,t} = \begin{cases}
    0 & t = 1, \\
    2S - q - 2 & t = 2, \\
    tS - q + 1 & t \in \{3,\dots,u+2\}, \\
    0 & t = t_j, \\
    t_{j'} S & t = t_{j'} \text{ with } j' \neq j.
  \end{cases}$$

Keep the same budget $k$ and parameters $\alpha, \beta$.

### Positivity and Polynomial Size

Since $k \ge 1$ and $|q| \ge 0$, we have $S \ge 2k(k+2)(|q|+2) \ge 6(|q|+2) \ge 12$. Hence:
- For all coding stocks, $r_{i,t} \ge 0$.
- For all dummy stocks, $r_{d,2} = 2S - q - 2 \ge 11(|q|+2) > 0$, and for $t \in \{3,\dots,u+2\}$, $r_{d,t} = tS - q + 1 \ge 17(|q|+2) > 0$.

Thus $S_{x,t} = 2^{r_{x,t}} \in \mathbb{Z}_{\ge 1}$ for every $x \in \mathcal{M}$ and $t \in \{0,\dots,f\}$.

For size: $f = u + k + 3$, $m = n + 2n(k+1)(3k + |q| + 2)$, and $S$ is polynomial in $u, n, k, |q|, 1/\beta$ (hence polynomial in the input size since $|q|$ is linear in the bit length of $\alpha$ and $1/\beta \le n^{O(1)}$). Every price $S_{x,t} = 2^{r_{x,t}}$ has binary length $r_{x,t} + 1 \le fS + 3k + 1$, which is polynomial in the input size. The entire construction runs in polynomial time.

---

## Proof of Correctness

For any nonempty subset $\mathcal{B} \subseteq \mathcal{M}$ of size $b = |\mathcal{B}| \ge 1$, define its average exponent $\bar{r}(\mathcal{B},t) = \frac{1}{b}\sum_{x \in \mathcal{B}} r_{x,t}$ and step difference $\Delta r(\mathcal{B},t) = \bar{r}(\mathcal{B},t) - \bar{r}(\mathcal{B},t-1)$ ($t \ge 1$). Because $S_{x,0} = 1$ for all $x \in \mathcal{M}$:
1. $\Phi_4(\mathcal{B},0) = 1$ and $\Phi_4(\mathcal{B},t) = 2^{\bar{r}(\mathcal{B},t)}$, so the performance bound (1) at time $t$ is equivalent to
   $$\bar{r}(\mathcal{B},t) \ge \bar{r}(\mathcal{M},t) + \log_2 \alpha = \bar{r}(\mathcal{M},t) + q + \gamma. \tag{1'}$$
2. $R_4(\mathcal{B},t) = (\ln 2)\,\Delta r(\mathcal{B},t)$ and $\overline{R}_4(\mathcal{B},s) = (\ln 2)\,\overline{\Delta r}(\mathcal{B},s)$, where $\overline{\Delta r}(\mathcal{B},s) = \frac{1}{s}\sum_{t=1}^s \Delta r(\mathcal{B},t) = \frac{\bar{r}(\mathcal{B},s)}{s}$. Canceling the positive factor $(\ln 2)/\sqrt{s-1}$ and squaring, the volatility bound (2) at $s \in \{2,\dots,f\}$ is equivalent to
   $$\sum_{t=1}^s \bigl(\Delta r(\mathcal{B},t) - \overline{\Delta r}(\mathcal{B},s)\bigr)^2 \le \beta^2 \sum_{t=1}^s \bigl(\Delta r(\mathcal{M},t) - \overline{\Delta r}(\mathcal{M},s)\bigr)^2. \tag{2'}$$

Note the basic fraction bounds (using $k \ge 1$ and $|q| \ge 0$):
$$\frac{n}{m} < \frac{n}{M} = \frac{1}{2(k+1)(3k + |q| + 2)} \le \frac{1}{20}, \qquad \frac{M}{m} = 1 - \frac{n}{m} > \frac{19}{20},$$
$$\frac{1}{k+2} < \frac{M_0}{n + (k+1)M_0} = \frac{M_0}{m} < \frac{1}{k+1},$$
since $n/M_0 = \frac{1}{2(3k+|q|+2)} < 1$. Also recall $S \ge 2k(k+2)(|q|+2) \ge 6(|q|+2)$ and $\gamma \in [0, 1)$.

### Lemma 1 (No feasible $k$-proxy contains a dummy stock)

Let $\mathcal{B} \subseteq \mathcal{M}$ have $1 \le |\mathcal{B}| = b \le k$ and contain at least one stock from some dummy block $D_j$ ($j \in \{1,\dots,k+1\}$). Then $\mathcal{B}$ violates (1') at $t_j = u + 2 + j$.

**Proof.** At time $t_j$, the $M_0$ stocks in $D_j$ have exponent $0$, and all other $m - M_0$ stocks have exponent $t_j S$. Thus
$$\bar{r}(\mathcal{M},t_j) = \left(1 - \frac{M_0}{m}\right) t_j S.$$
Since $\mathcal{B}$ contains at least one stock from $D_j$ and every stock has exponent at most $t_j S$ at $t_j$,
$$\bar{r}(\mathcal{B},t_j) \le \frac{b-1}{b} t_j S \le \frac{k-1}{k} t_j S = \left(1 - \frac{1}{k}\right) t_j S.$$
Using $M_0/m < 1/(k+1)$, $t_j \ge 4 > 1$, $q + \gamma > -(|q| + 1)$, and $S \ge 2k(k+2)(|q|+2) > k(k+1)(|q|+1)$:
$$\bigl(\bar{r}(\mathcal{M},t_j) + q + \gamma\bigr) - \bar{r}(\mathcal{B},t_j) \ge \left(\frac{1}{k} - \frac{M_0}{m}\right) t_j S + q + \gamma > \frac{t_j S}{k(k+1)} - (|q| + 1) > 0.$$
Hence $\bar{r}(\mathcal{B},t_j) < \bar{r}(\mathcal{M},t_j) + q + \gamma$. $\square$

### Lemma 2 (Performance characterization for coding subsets)

Let $\mathcal{B}$ be a nonempty subset of coding stocks with $1 \le |\mathcal{B}| = b \le k$. Then $\mathcal{B}$ satisfies (1') for all $t \in \{1,\dots,f\}$ if and only if $\{C_i : i \in \mathcal{B}\}$ covers $U$.

**Proof.** Check each time regime:

- **$t = 1$:** $\bar{r}(\mathcal{M},1) = \frac{n}{m} S < \frac{S}{4}$. Since $S \ge 6(|q|+2) > 4(|q|+1)$ and $\gamma < 1$,
  $$\bar{r}(\mathcal{M},1) + q + \gamma < \frac{S}{4} + |q| + 1 < \frac{S}{2} < S = \bar{r}(\mathcal{B},1).$$
  So (1') holds for every coding subset $\mathcal{B}$.

- **$t = 2$:** $\bar{r}(\mathcal{M},2) = \frac{n(2S) + M(2S - q - 2)}{m} = 2S - \frac{M}{m}(q + 2)$, so
  $$\bar{r}(\mathcal{M},2) + q + \gamma = 2S + \frac{n}{m}q - \frac{2M}{m} + \gamma.$$
  Since $\frac{n}{m}|q| \le \frac{|q|}{4(|q|+2)} < \frac{1}{4}$, $\frac{2M}{m} > \frac{19}{10}$, and $\gamma < 1$,
  $$\bar{r}(\mathcal{M},2) + q + \gamma < 2S + \frac{1}{4} - \frac{19}{10} + 1 = 2S - \frac{13}{20} < 2S = \bar{r}(\mathcal{B},2).$$
  So (1') holds for every coding subset $\mathcal{B}$.

- **$t = t_j = u + 2 + j$ ($j \in \{1,\dots,k+1\}$):** From Lemma 1, $\bar{r}(\mathcal{M},t_j) = (1 - M_0/m)t_j S$. Since $M_0/m > 1/(k+2)$, $t_j \ge 4 > 1$, and $S \ge 2k(k+2)(|q|+2) > (k+2)(|q|+1)$,
  $$\frac{M_0}{m} t_j S > |q| + 1 > q + \gamma,$$
  so $\bar{r}(\mathcal{M},t_j) + q + \gamma < t_j S = \bar{r}(\mathcal{B},t_j)$. Thus (1') holds for every coding subset $\mathcal{B}$.

- **$t \in \{3,\dots,u+2\}$:** Let $e = t - 2 \in U$, and let $c_e = |\{i \in \{1,\dots,n\} : e \in C_i\}| \in \{0,\dots,n\}$. Then
  $$\bar{r}(\mathcal{M},t) = tS + \frac{3k c_e}{m} - \frac{M}{m}(q - 1) = tS - q + 1 + \frac{3k c_e + n(q - 1)}{m}.$$
  Since $c_e \le n$ and $M = (k+1)M_0 \ge 2M_0 = 4n(3k + |q| + 2)$,
  $$\left|\frac{3k c_e + n(q - 1)}{m}\right| \le \frac{n(3k + |q| + 1)}{m} < \frac{n(3k + |q| + 2)}{M} \le \frac{1}{4}.$$
  As $0 \le \gamma < 1$, it follows that
  $$tS + \frac{3}{4} < \bar{r}(\mathcal{M},t) + q + \gamma < tS + \frac{9}{4}.$$
  Meanwhile, for $\mathcal{B}$ of size $b \in \{1,\dots,k\}$:
  - If some $i \in \mathcal{B}$ satisfies $e \in C_i$, then $\bar{r}(\mathcal{B},t) \ge tS + \frac{3k}{b} \ge tS + 3 > tS + \frac{9}{4} > \bar{r}(\mathcal{M},t) + q + \gamma$, so (1') holds.
  - If no $i \in \mathcal{B}$ satisfies $e \in C_i$, then $\bar{r}(\mathcal{B},t) = tS < tS + \frac{3}{4} < \bar{r}(\mathcal{M},t) + q + \gamma$, so (1') fails.

Hence (1') holds for all $t = 1,\dots,f$ if and only if every $e \in U$ belongs to some $C_i$ with $i \in \mathcal{B}$. $\square$

### Lemma 3 (Volatility bound holds for every coding subset)

Every nonempty subset $\mathcal{B}$ of coding stocks satisfies (2') for all $s \in \{2,\dots,f\}$.

**Proof.** For any coding stock $i$, $r_{i,t} = tS + \eta_{i,t}$ with $\eta_{i,t} \in \{0, 3k\}$ for all $t \in \{0,\dots,f\}$ (and $\eta_{i,0} = 0$). Averaging over $\mathcal{B}$, $\bar{r}(\mathcal{B},t) = tS + \eta_t$ with $\eta_t \in [0, 3k]$, so $\Delta r(\mathcal{B},t) = S + (\eta_t - \eta_{t-1})$ and $|\Delta r(\mathcal{B},t) - S| \le 3k$ for all $t \ge 1$. Because the mean minimizes the sum of squared deviations, for every $s \in \{2,\dots,f\}$,
$$\sum_{t=1}^s \bigl(\Delta r(\mathcal{B},t) - \overline{\Delta r}(\mathcal{B},s)\bigr)^2 \le \sum_{t=1}^s \bigl(\Delta r(\mathcal{B},t) - S\bigr)^2 \le s (3k)^2 \le 9 f k^2.$$

For the market $\mathcal{M}$, we have $\Delta r(\mathcal{M},1) = \bar{r}(\mathcal{M},1) = \frac{n}{m}S < \frac{S}{4}$, and
$$\Delta r(\mathcal{M},2) = \bar{r}(\mathcal{M},2) - \bar{r}(\mathcal{M},1) = \left(2 - \frac{n}{m}\right)S - \frac{M}{m}(q + 2).$$
Using $n/m < 1/20$, $0 < M/m < 1$, and $q + 2 \le |q| + 2 \le S/6$ (so $\frac{M}{m}(q + 2) \le \frac{M}{m}(|q| + 2) < S/6$), we obtain
$$\Delta r(\mathcal{M},2) > \left(2 - \frac{1}{20}\right)S - \frac{S}{6} = \frac{107}{60}S > \frac{11}{8}S.$$
Hence $\Delta r(\mathcal{M},2) - \Delta r(\mathcal{M},1) > \frac{11}{8}S - \frac{1}{4}S = \frac{9}{8}S > S$. By the identity $(a - c)^2 + (b - c)^2 = \frac{1}{2}(a - b)^2 + \frac{1}{2}(a + b - 2c)^2 \ge \frac{1}{2}(a - b)^2$, for every $s \in \{2,\dots,f\}$,
$$\sum_{t=1}^s \bigl(\Delta r(\mathcal{M},t) - \overline{\Delta r}(\mathcal{M},s)\bigr)^2 \ge \bigl(\Delta r(\mathcal{M},1) - \overline{\Delta r}(\mathcal{M},s)\bigr)^2 + \bigl(\Delta r(\mathcal{M},2) - \overline{\Delta r}(\mathcal{M},s)\bigr)^2 \ge \frac{1}{2}\bigl(\Delta r(\mathcal{M},2) - \Delta r(\mathcal{M},1)\bigr)^2 > \frac{S^2}{2}.$$

Finally, since $S \ge \lceil \sqrt{18 f k^2}/\beta \rceil$, we have $S^2 \ge 18 f k^2 / \beta^2$, and therefore
$$\sum_{t=1}^s \bigl(\Delta r(\mathcal{B},t) - \overline{\Delta r}(\mathcal{B},s)\bigr)^2 \le 9 f k^2 \le \beta^2 \cdot \frac{S^2}{2} < \beta^2 \sum_{t=1}^s \bigl(\Delta r(\mathcal{M},t) - \overline{\Delta r}(\mathcal{M},s)\bigr)^2.$$
Thus (2') holds strictly for all $s \in \{2,\dots,f\}$. $\square$

### Equivalence

- **($\Rightarrow$)** If $\{C_i : i \in \mathcal{B}\}$ is a Set Cover with $1 \le |\mathcal{B}| \le k$, then $\mathcal{B}$ satisfies (1') for all $t = 1,\dots,f$ by Lemma 2 and (2') for all $s = 2,\dots,f$ by Lemma 3. Hence $\mathcal{B}$ is a valid $k$-proxy.
- **($\Leftarrow$)** If $\mathcal{M}_k$ is a valid $k$-proxy ($1 \le |\mathcal{M}_k| \le k$), then by Lemma 1 it contains no dummy stock, so $\mathcal{M}_k$ consists solely of coding stocks. By Lemma 2, $\{C_i : i \in \mathcal{M}_k\}$ covers $U$.

Since Set Cover is NP-complete, Problem 3 with the price-relative index $\Phi_4$ is NP-hard. $\blacksquare$

---

## Verification Scope

Not formalized in Lean. Independently checked with pure-stdlib, zero-float, zero-div, zero-bitop, AST-audited script [`verify.py`](verify.py) using exact integer arithmetic across 10 diverse `(Set Cover instance, alpha, beta)` test cases (covering $\alpha \in \{1, 3/2, 1/4, 5, 1/10, 7/3\}$, $\beta \in \{1, 1/5, 1/3, 1/2, 10, 1/10\}$, $k \in \{1,2,3\}$, YES and NO instances), exhaustively verifying all nonempty coding subsets of size $\le k$, all dummy-exclusion bounds at $t_1,\dots,t_{k+1}$, and all intermediate variance inequalities, plus 4 extreme-$\alpha$ exponent-band checks ($\alpha \in \{2^{100}, 2^{-100}, (2^{50}+1)/3, 3/(2^{50}+1)\}$).
