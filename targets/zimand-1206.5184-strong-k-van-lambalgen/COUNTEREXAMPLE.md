# Refutation of Strong $K$-Randomness van Lambalgen Analog (Zimand, `arXiv:1206.5184`, p. 3)

## 1. Exact Target Statement and Formulations

On Page 3 of Marius Zimand, *"Symmetry of Information: A Closer Look"* (`arXiv:1206.5184v1` / *WTCS* 2012), Zimand writes:

> "Is there a van Lambalgen Theorem analog for prefix-free complexity? To adress this question, we note that there are two notions of randomness for the prefix-free complexity $K$, weak $K$-randomness, and strong $K$-randomness (see [DH10]). An $n$-bit string $x$ is
> (1) weakly $c$-($K$-random) if $K(x \mid n) \ge n - c$, and
> (2) strongly $c$-($K$-random) if $K(x \mid n) \ge n + K(n) - c$.
> For weak $K$-randomness, we prove in Section 4 the following analog of the van Lambalgen Theorem. For strong $K$-randomness, the question remains open."

In **Theorem 3** immediately below, the weak $K$-randomness van Lambalgen analog states that for $x, y \in \{0,1\}^n$:
$$K(x \mid n) \ge n - c \;\text{ and }\; K(y \mid x) \ge n - c \implies K(xy \mid 2n) \ge 2n - O(c).$$

We refute the strong $K$-randomness analog under **every** reading:

1. **Literal wording of item (2)** (`K(x | n) >= n + K(n) - c`): For all $n \ge 1$ and all $x \in \{0,1\}^n$, $K(x \mid n) \le n + c_M$, so no $n$-bit string satisfies (2) once $K(n) > c + c_M$ (Proposition 1). Thus (2) as written in `arXiv:1206.5184` is a typo for the standard Downey–Hirschfeldt `[DH10]` definition (`K(x) >= n + K(n) - c`, as also cited in Bauwens–Shen, `arXiv:1202.6668`, p. 2 fn. 2).
2. **Standard `[DH10]` strong $K$-randomness** (`K(x) >= n + K(n) - c`, paired with any of the relative/unconditional hypotheses): There is a universal constant $c_0 \ge 1$ such that for infinitely many $n \in \mathbb{N}$ there exist strings $x, y \in \{0,1\}^n$ satisfying **simultaneously**:
   - $x$ is unconditionally strongly $c_0$-$K$-random: $K(x) \ge n + K(n) - c_0$;
   - $y$ is unconditionally strongly $c_0$-$K$-random: $K(y) \ge n + K(n) - c_0$;
   - $y$ is $c_0$-random relative to $x$: $K(y \mid x) \ge n - c_0$ (which is also maximal up to $O(1)$, since $K(y \mid x) \le n + O(1)$ and $K^x(n) = O(1)$, so $K^x(y) \ge n + K^x(n) - c_0'$ holds as well);
   yet their concatenation $xy \in \{0,1\}^{2n}$ satisfies
   $$K(xy) \le 2n + K(2n) - \log_2 \log_2 n + O(1).$$
   Hence $2n + K(2n) - K(xy) = \Omega(\log_2 \log_2 n) \to \infty$ while $c_0 = O(1)$ stays bounded, refuting `K(xy) >= 2n + K(2n) - O(c)` (and indeed `2n + K(2n) - g(c)` for any function $g(c)$) (Theorem 2).

*(Remark 1 in Section 5 shows by contrast that replacing the condition $K(y \mid x) \ge n - c$ with $K(y \mid x^*) \ge n - c$ makes the strong $K$-randomness analog hold cleanly via Chaitin's chain rule; thus conditioning on $x$ rather than $x^*$ is the exact obstruction.)*

---

## 2. Preliminaries and Self-Contained Lemmas

Fix a universal prefix-free Turing machine $U(\cdot \mid \cdot)$. For any string $u$ (and conditional input $v$, written with $U(p \mid v)$), let $K(u \mid v) := \min\{|p| : U(p \mid v) = u\}$ and $K(u) := K(u \mid \varepsilon)$. Let $u^*$ denote the canonical shortest prefix-free program for $u$ (the first program $p$ in a fixed dovetailed enumeration of $U$ with $|p| = K(u)$ and $U(p) = u$). Integers $n \in \mathbb{N}$ are identified with their standard binary/self-delimiting strings; logarithms $\log_2$ are base $2$.

### Proposition 1 (Upper Bounds on $K(\cdot \mid n)$ and $K(\cdot \mid x)$)
There exists a universal constant $c_M > 0$ such that for all $n \ge 1$ and all $x, y \in \{0,1\}^n$:
1. $K(x \mid n) \le n + c_M$, and
2. $K(y \mid x) \le n + c_M$, and $K^x(n) \le c_M$.

*Proof.* Define the prefix-free conditional machine $M_1(p \mid n)$ that reads $n$, consumes exactly $n$ bits $p \in \{0,1\}^n$ from the input tape, and halts returning $p$. For each fixed $n$, $\operatorname{dom}(M_1(\cdot \mid n)) = \{0,1\}^n$ is prefix-free (Kraft sum $2^n \cdot 2^{-n} = 1$), so $K(x \mid n) \le n + c_{M_1}$ by universality of $U$. Similarly, given a finite string $x \in \{0,1\}^n$, a prefix-free machine $M_2(p \mid x)$ computes $n = |x|$ from $x$, reads $n$ bits $p \in \{0,1\}^n$, and returns $p$, giving $K(y \mid x) \le n + c_{M_2}$. Taking $M_3(\varepsilon \mid x)$ outputting $n = |x|$ gives $K^x(n) \le c_{M_3}$. Let $c_M := \max(c_{M_1}, c_{M_2}, c_{M_3})$. $\blacksquare$

Because only finitely many prefix-free programs have length $\le c + c_M$, we have $K(n) > c + c_M$ for all sufficiently large $n$. Thus Proposition 1(1) shows that literal item (2) (`K(x | n) >= n + K(n) - c`) is impossible for all large $n$, and $K(y \mid x) \ge n + K(n) - c$ is likewise impossible; relative to the finite string $x$, $K^x(y) = K(y \mid x) \pm O(1)$ and $K^x(n) = O(1)$, so $K(y \mid x) \ge n - c$ is the strongest non-vacuous conditional randomness condition relative to $x$.

### Lemma 1 (Conditional Chain Rule Lower Bound)
There exists a universal constant $c_{\mathrm{ch}} > 0$ such that for all strings $W, a, b$,
$$K(a, b \mid W) \ge K(a \mid W) + K(b \mid W, a, K(a \mid W)) - c_{\mathrm{ch}},$$
where $(a, b)$ and $(W, a, k)$ denote standard computable self-delimiting pairings.

*Proof.* For any strings $W, a'$, define
$$P(a' \mid W) := \sum_{b'} 2^{-K(a', b' \mid W)}.$$
Since $U(\cdot \mid W)$ is prefix-free, Kraft's inequality gives $\sum_{a'} P(a' \mid W) = \sum_{a', b'} 2^{-K(a', b' \mid W)} \le 1$, and $P(a' \mid W)$ is lower-semicomputable uniformly in $W$. By Levin's conditional Coding Theorem given $W$, there is a universal constant $c_P \ge 0$ such that for all $W, a'$,
$$P(a' \mid W) \le 2^{-K(a' \mid W) + c_P}.$$

Now define a lower-semicomputable function $\widetilde{R}(b' \mid W, a, k)$ uniformly in $(W, a, k)$ ($k \in \mathbb{N}$) as follows. Dovetail the universal machine $U(\cdot \mid W)$ to maintain running upper bounds $k_s(a, b')$ on $K(a, b' \mid W)$ (initially $+\infty$, so $2^{-k_0(a, b')} = 0$). Whenever a new halting program lowers $k_{s}(a, b')$ to $k_{s+1}(a, b') < k_s(a, b')$, let $\delta := 2^{k - c_P}\bigl(2^{-k_{s+1}(a, b')} - 2^{-k_s(a, b')}\bigr) > 0$. If adding $\delta$ to the running sum $S_s := \sum_{b''} \widetilde{R}_s(b'' \mid W, a, k)$ keeps $S_s + \delta \le 1$, increase $\widetilde{R}(b' \mid W, a, k)$ by $\delta$; otherwise discard $\delta$.

By construction, $\widetilde{R}(\cdot \mid W, a, k)$ is lower-semicomputable uniformly in $(W, a, k)$ and satisfies $\sum_{b'} \widetilde{R}(b' \mid W, a, k) \le 1$ for **every** $(W, a, k)$. Therefore, by Levin's conditional Coding Theorem given $(W, a, k)$, there is a universal constant $c_R \ge 0$ such that for all $W, a, k, b$,
$$\widetilde{R}(b \mid W, a, k) \le 2^{-K(b \mid W, a, k) + c_R}.$$
When $k = K(a \mid W)$, the sum of all un-discarded increments over all $b'$ is bounded above by
$$2^{K(a \mid W) - c_P} \sum_{b'} 2^{-K(a, b' \mid W)} = 2^{K(a \mid W) - c_P} P(a \mid W) \le 2^{K(a \mid W) - c_P} \cdot 2^{-K(a \mid W) + c_P} = 1,$$
so **no** increment is ever discarded and $\widetilde{R}(b \mid W, a, K(a \mid W)) = 2^{K(a \mid W) - c_P} 2^{-K(a, b \mid W)}$. Substituting into the Coding Theorem bound gives
$$2^{K(a \mid W) - c_P - K(a, b \mid W)} \le 2^{-K(b \mid W, a, K(a \mid W)) + c_R},$$
and taking $-\log_2$ yields the lemma with $c_{\mathrm{ch}} := c_P + c_R$. $\blacksquare$

### Lemma 2 (Intercomputability of $n^*$ and $(n, K(n))$)
The canonical shortest program $n^*$ and the pair $(n, K(n))$ are uniformly intercomputable. Hence there exists a constant $c_* > 0$ such that for all $n$ and all strings $v$,
$$|K(v \mid n^*) - K(v \mid n, K(n))| \le c_*.$$

*Proof.* Given $n^*$, running $U(n^*)$ yields $n$ and taking $|n^*|$ yields $K(n)$. Conversely, given $(n, K(n))$, dovetailing $U(p)$ over all $p \in \{0,1\}^{K(n)}$ until the first $p$ halts with output $n$ recovers $n^*$. $\blacksquare$

---

## 3. Main Refutation

### Theorem 2 (Failure of Strong $K$-Randomness van Lambalgen)
There exists a constant $c_0 > 0$ such that for infinitely many $n \in \mathbb{N}$ there exist strings $x, y \in \{0,1\}^n$ satisfying:
1. $K(x) \ge n + K(n) - c_0$,
2. $K(y) \ge n + K(n) - c_0$,
3. $K(y \mid x) \ge n - c_0$ (and $K^x(y) \ge n + K^x(n) - c_0 - c_M$),
4. $K(xy) \le 2n + K(2n) - \log_2 \log_2 n + O(1)$.

*Proof.*

**Step 1: Choice of length $n$ and exact-width code for $K(n)$.**
By Gács (1974) (see also Bauwens–Shen, *J. Symbolic Logic* 78(3), 2013, `arXiv:1202.6668`, Corollary 6; Bauwens, `arXiv:1311.2092`, Theorem 4 and Lemma 5), there exists a constant $c_G > 0$ such that for infinitely many $n \in \mathbb{N}$,
$$K(K(n) \mid n) \ge \log_2 \log_2 n - c_G.$$
Using standard Elias delta self-delimiting coding of $n$, we have $K(n) \le \lfloor \log_2 n \rfloor + 2 \lfloor \log_2(\lfloor \log_2 n \rfloor + 1) \rfloor + c_E \le 2 \lfloor \log_2 n \rfloor$ for all sufficiently large $n$ (say $n \ge n_0$). Fix such an integer $n \ge \max(n_0, 2^{16})$ satisfying $K(K(n) \mid n) \ge \log_2 \log_2 n - c_G$, and define the computable width
$$L := L(n) := \lceil \log_2(2 \lfloor \log_2 n \rfloor + 1) \rceil.$$
Then $0 \le K(n) < 2 \lfloor \log_2 n \rfloor + 1 \le 2^L$, and $\log_2 \log_2 n \le L \le \log_2 \log_2 n + 3$ (since $2 \lfloor \log_2 n \rfloor + 1 \le 4 \log_2 n$ for $n \ge 2^{16}$), so $L < n/2$ and
$$K(K(n) \mid n) \ge L - c_G - 3.$$
Let $b \in \{0,1\}^L$ be the binary expansion of $K(n)$ padded on the left with zeros to exact length $L$. Since $n$ determines $L$, $b$ and $K(n)$ are uniformly intercomputable given $n$ (and hence given any $x \in \{0,1\}^n$, as $n = |x|$). Thus for a constant $c_b > 0$,
$$K(b \mid x) \ge K(K(n) \mid x) - c_b \qquad \text{for all } x \in \{0,1\}^n.$$

**Step 2: Picking $x \in \{0,1\}^n$ that hides $K(n)$ while remaining strongly random.**
Define for each $n \ge 1$ and $v \in \mathbb{N}$:
$$Q(v \mid n) := 2^{-n} \sum_{x \in \{0,1\}^n} 2^{-K(v \mid x)}.$$
Since $Q(\cdot \mid n)$ is lower-semicomputable uniformly in $n$ and satisfies $\sum_v Q(v \mid n) = 2^{-n} \sum_{x \in \{0,1\}^n} \sum_v 2^{-K(v \mid x)} \le 1$ by Kraft's inequality, Levin's conditional Coding Theorem gives a universal constant $c_Q \ge 0$ such that $Q(v \mid n) \le 2^{-K(v \mid n) + c_Q}$ for all $n, v$. Setting $v = K(n)$ yields
$$2^{-n} \sum_{x \in \{0,1\}^n} 2^{-K(K(n) \mid x)} \le 2^{-K(K(n) \mid n) + c_Q}.$$
By Markov's inequality, the number of strings $x \in \{0,1\}^n$ with $K(K(n) \mid x) \le K(K(n) \mid n) - (c_Q + 2)$ (for which $2^{-K(K(n) \mid x)} \ge 2^{-K(K(n) \mid n) + c_Q + 2}$) is at most $2^{n-2} = \frac{1}{4} 2^n$.

Meanwhile, for any fixed $W$, the set of halting programs $p \in \operatorname{dom}(U(\cdot \mid W))$ with $|p| \le n - 3$ is prefix-free, so extending each such $p$ with $0^{n - 3 - |p|}$ gives an injection into $\{0,1\}^{n-3}$; hence at most $2^{n-3} = \frac{1}{8} 2^n$ strings $x \in \{0,1\}^n$ satisfy $K(x \mid n^*) \le n - 3$.

Since $\frac{1}{4} + \frac{1}{8} = \frac{3}{8} < 1$, there exists $x \in \{0,1\}^n$ satisfying BOTH:
$$\begin{aligned}
K(x \mid n^*) &\ge n - 2, \\
K(K(n) \mid x) &> K(K(n) \mid n) - c_Q - 2 \ge L - c_1,
\end{aligned}$$
where $c_1 := c_G + c_Q + 5$. Fix such a string $x \in \{0,1\}^n$.

Since $n = |x|$ is computable from $x$, $x \leftrightarrow (n, x)$ is computable, so Lemma 1 (with $W = \varepsilon$) and Lemma 2 yield
$$K(x) \ge K(n, x) - c_{nx} \ge K(n) + K(x \mid n, K(n)) - c_{\mathrm{ch}} - c_{nx} \ge K(n) + K(x \mid n^*) - c_* - c_{\mathrm{ch}} - c_{nx} \ge n + K(n) - c_x,$$
where $c_x := 2 + c_* + c_{\mathrm{ch}} + c_{nx} = O(1)$. Also, prefix-freeness of $M_0(q w) = w$ (where $n = U(q)$ and $|w| = n$) gives $K(x) \le n + K(n) + c_{M_0}$. Thus $\Delta := n + K(n) - K(x)$ satisfies $-c_{M_0} \le \Delta \le c_x$.

**Step 3: Splitting $x$ and masking $K(n)$ into $z$.**
Write $x = u w$ with $u := x[0 : L] \in \{0,1\}^L$ and $w := x[L : n] \in \{0,1\}^{n - L}$. Define
$$z := b \oplus u \in \{0,1\}^L \quad \text{(bitwise XOR)}.$$
- **Lower bound on $K(u \mid n^*)$ and $K(z \mid n^*)$:** Consider the prefix-free machine $M_4(p w' \mid n^*)$ that runs $U(p \mid n^*)$ to obtain $u'$, checks $|u'| = L(U(n^*))$, reads the next $n - L$ bits $w'$, and outputs $u' w'$. Feeding a shortest $n^*$-program for $u$ followed by $w$ outputs $x$, so $K(x \mid n^*) \le K(u \mid n^*) + (n - L) + c_{M_4}$. Combined with $K(x \mid n^*) \ge n - 2$, this gives $K(u \mid n^*) \ge L - 2 - c_{M_4}$. Since $n^*$ computes $n$, $K(n) = |n^*|$, and $b$, we have $u = b \oplus z$ computable from $(n^*, z)$, so
  $$K(z \mid n^*) \ge K(u \mid n^*) - c_{\oplus} \ge L - c_z, \qquad c_z := 2 + c_{M_4} + c_{\oplus}.$$
- **Lower bound on $K(z \mid x)$:** From $x$ one computes $n = |x|$, $L$, and $u = x[0 : L]$, so $b = z \oplus u$ is computable from $(x, z)$. Thus
  $$K(z \mid x) \ge K(b \mid x) - c_{\oplus}' \ge K(K(n) \mid x) - c_b - c_{\oplus}' \ge L - c_z', \qquad c_z' := c_1 + c_b + c_{\oplus}'.$$

**Step 4: Completing $y = z r$ and checking randomness of $y$ and $y \mid x$.**
Let $m := n - L$, $W_1 := (n^*, z, K(z \mid n^*))$, and $W_2 := (x, z, K(z \mid x))$. By the same prefix-free counting argument as in Step 2, at most $2^{m-2} = \frac{1}{4} 2^m$ strings $r \in \{0,1\}^m$ have $K(r \mid W_1) \le m - 2$, and at most $2^{m-2} = \frac{1}{4} 2^m$ have $K(r \mid W_2) \le m - 2$. Since $\frac{1}{4} + \frac{1}{4} = \frac{1}{2} < 1$, there exists $r \in \{0,1\}^m$ satisfying BOTH
$$K(r \mid n^*, z, K(z \mid n^*)) \ge m - 1 \qquad\text{and}\qquad K(r \mid x, z, K(z \mid x)) \ge m - 1.$$
Define $y := z r \in \{0,1\}^n$.
- Since $L$ is computable from $n^*$ (and from $x$), $(z, r)$ and $y = zr$ are uniformly intercomputable given $n^*$ and given $x$. Applying Lemma 1 with $W = n^*$ gives
  $$K(y \mid n^*) \ge K(z, r \mid n^*) - c_{zr} \ge K(z \mid n^*) + K(r \mid n^*, z, K(z \mid n^*)) - c_{\mathrm{ch}} - c_{zr} \ge (L - c_z) + (n - L - 1) - c_{\mathrm{ch}} - c_{zr} = n - c_{y,0}.$$
  Applying Lemma 1 again with $W = \varepsilon$ and Lemma 2 yields
  $$K(y) \ge K(n, y) - c_{nx} \ge K(n) + K(y \mid n^*) - c_* - c_{\mathrm{ch}} - c_{nx} \ge n + K(n) - c_y,$$
  where $c_y := c_{y,0} + c_* + c_{\mathrm{ch}} + c_{nx} = O(1)$.
- Applying Lemma 1 with $W = x$ gives
  $$K(y \mid x) \ge K(z, r \mid x) - c_{zr}' \ge K(z \mid x) + K(r \mid x, z, K(z \mid x)) - c_{\mathrm{ch}} - c_{zr}' \ge (L - c_z') + (n - L - 1) - c_{\mathrm{ch}} - c_{zr}' = n - c_{y|x},$$
  where $c_{y|x} := c_z' + 1 + c_{\mathrm{ch}} + c_{zr}' = O(1)$.

Setting $c_0 := \max(c_x, c_y, c_{y|x}) = O(1)$ (independent of $n$) establishes properties (1), (2), and (3).

**Step 5: Compressing $xy$.**
Define a prefix-free machine $M'$ that, on input tape:
1. Simulates $U$ on a prefix $p$ of the input tape to obtain $x = U(p)$, recording $|p|$.
2. Computes $n = |x|$, $L = L(n)$, and $u = x[0:L]$.
3. Reads a self-delimiting signed integer code $\operatorname{code}(\Delta)$ (sign bit plus Elias gamma encoding of $|\Delta| + 1$).
4. Sets $K := |p| - n + \Delta$; verifies $0 \le K < 2^L$, forms $b = \operatorname{pad}_L(K)$, and computes $z := b \oplus u$.
5. Reads the next $n - L$ raw bits $r \in \{0,1\}^{n-L}$ and outputs $x z r$.

Because $p \in \operatorname{dom}(U)$ is self-delimiting, $\operatorname{code}(\Delta)$ is self-delimiting, and $n - L$ is uniquely fixed by $x = U(p)$, no halting input to $M'$ is a strict prefix of another; thus $M'$ is prefix-free. On input $x^* \cdot \operatorname{code}(\Delta) \cdot r$ with $\Delta = n + K(n) - K(x)$, Step 4 computes $K = K(x) - n + (n + K(n) - K(x)) = K(n)$, recovers $z = b \oplus u = y[0:L]$, and Step 5 outputs $x z r = xy$. Since $|\Delta| \le \max(c_x, c_{M_0}) = O(1)$, we have $|\operatorname{code}(\Delta)| = O(1)$, and therefore
$$K(xy) \le |x^*| + |\operatorname{code}(\Delta)| + (n - L) + c_{M'} = K(x) + n - L + O(1) \le 2n + K(n) - L + O(1).$$
Finally, since $n \mapsto 2n$ and $2n \mapsto n$ are computable on even integers, $|K(2n) - K(n)| = O(1)$, and $L \ge \log_2 \log_2 n$. Hence
$$K(xy) \le 2n + K(2n) - \log_2 \log_2 n + O(1).$$
Since $n$ can be chosen arbitrarily large while $c_0$ stays constant, $2n + K(2n) - K(xy) = \Omega(\log_2 \log_2 n)$ grows without bound, refuting any van Lambalgen bound $K(xy) \ge 2n + K(2n) - O(c)$ (or $- g(c)$). $\blacksquare$

---

## 4. Note on Optimality of the Deficit

Can the deficit $2n + K(2n) - K(xy)$ exceed $O(\log_2 \log_2 n)$? Because $K(x) \le n + K(n) + O(1)$ and knowing $xy$ determines $(x, y)$ and $n$, Chaitin's chain rule gives
$$K(xy) \ge K(x) + K(y \mid x^*) - O(1) \ge K(x) + K(y \mid x) - K(K(x) \mid x) - O(1),$$
where $K(K(x) \mid x) \le \log_2 n + O(\log_2 \log_2 n)$ (in fact, by Bauwens–Shen, `arXiv:1202.6668`, Theorem 2, $K(K(x) \mid x) = \log_2 n + O(1)$ is achievable, whereas encoding only $K(n)$ instead of $K(x)$ in our construction targets the $\Omega(\log_2 \log_2 n)$ gap directly via $K(K(n) \mid n)$). Either way, the $\Omega(\log_2 \log_2 n)$ gap already grows unboundedly with $n$ while $c_0 = O(1)$, which suffices to refute any van Lambalgen analog for strong $K$-randomness.

### Section 5 — Remark 1: Why Conditioning on $x^*$ Restores Strong $K$-Randomness
If the conditional hypothesis $K(y \mid x) \ge n - c$ is strengthened to $K(y \mid x^*) \ge n - c$ (equivalently $K(y \mid x, K(x)) \ge n - c$), then $K(x) \ge n + K(n) - c$ and $K(y \mid x^*) \ge n - c$ **do** imply
$$K(xy) \ge K(x, y) - O(1) \ge K(x) + K(y \mid x^*) - O(1) \ge 2n + K(n) - 2c - O(1) \ge 2n + K(2n) - 2c - O(1)$$
by Lemma 1 and Lemma 2 (using $n = |xy|/2$ to recover $(x,y)$ from $xy$). Thus Zimand's open question fails specifically because $y$'s randomness is conditioned on $x$ rather than $x^*$.

## References

- M. Zimand, *"Symmetry of Information: A Closer Look"*, `arXiv:1206.5184v1` / *WTCS 2012*, LNCS 7160, DOI `10.1007/978-3-642-27654-5_18`.
- R. G. Downey and D. R. Hirschfeldt, *Algorithmic Randomness and Complexity*, Springer, 2010 (`[DH10]`).
- P. Gács, *"On the symmetry of algorithmic information"*, *Soviet Math. Dokl.* **15** (1974), 1477–1480.
- B. Bauwens and A. Shen, *"Complexity of complexity and maximal plain versus prefix-free Kolmogorov complexity"*, *J. Symbolic Logic* **78**(3) (2013), 835–851 (`arXiv:1202.6668`).
- B. Bauwens, *"Relating and contrasting plain and prefix Kolmogorov complexity"*, `arXiv:1311.2092` (2013/2014; *Theory Comput. Syst.* `doi:10.1007/s00224-015-9636-2`).
