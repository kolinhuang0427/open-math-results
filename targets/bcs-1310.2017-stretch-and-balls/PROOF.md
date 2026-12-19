# Sharp $\Theta(\sqrt{n})$ Maximum Stretch for Bijections from $\{0,1\}^n$ to Two Diametrically Opposed Hamming Balls

**Target:** Benjamini, Cohen, and Shinkar, *"Bi-Lipschitz Bijection between the Boolean Cube and the Hamming Ball"* (`arXiv:1310.2017v1` / `ECCC TR13-138`, 2013), Section 5, ll. 1270–1285.

## Theorem

Let $\Phi(z) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^z e^{-u^2/2}\,du$ be the standard normal CDF, and let
$$c_0 = \frac{1}{2}\Phi^{-1}(3/4) \approx 0.337245.$$
For any integer $n \ge 1$, let $N = n + 1$, let $m = \lfloor n/2 \rfloor$, and let $r \in \{0, \dots, m\}$ be the largest integer satisfying
$$G_N(r) := \sum_{u=0}^{r} \binom{N}{u} \le 2^{n-1}.$$
Set $t := m - r$ and $d := 2^{n-1} - G_N(r) \in \bigl[0, \binom{N}{r+1}\bigr)$. Let
$$\mathcal{B}_0 = \bigl\{y \in \{0,1\}^N : |y| \le r\bigr\} \cup P_0, \qquad \mathcal{B}_1 = \bigl\{y \in \{0,1\}^N : |y| \ge N - r\bigr\} \cup P_1$$
be any two diametrically opposed Hamming balls of exact size $2^{n-1}$ each, where $P_0 \subseteq \binom{[N]}{r+1}$ and $P_1 \subseteq \binom{[N]}{N-r-1}$ are arbitrary subsets of size $d$ (note $\mathcal{B}_0 \cap \mathcal{B}_1 = \emptyset$ for $n$ sufficiently large since $r + 1 < N - r - 1$).

Then there exist absolute constants $n_0 \in \mathbb{N}$ and $K \in \mathbb{N}$ (e.g., $K = 71424$) such that for every $n \ge n_0$ (both odd and even), there exists a bijection $f : \{0,1\}^n \to \mathcal{B}_0 \cup \mathcal{B}_1$ satisfying
$$\operatorname{maxstretch}(f) := \max_{x \neq y \in \{0,1\}^n} \frac{\operatorname{dist}(f(x), f(y))}{\operatorname{dist}(x, y)} \le 2t + 2K + 8 = 2c_0\sqrt{n} + O(1).$$
In particular, $\operatorname{maxstretch}(f) = O(\sqrt{n})$, matching the lower bound
$$\operatorname{maxstretch}(f) \ge N - 2(r+1) = 2c_0\sqrt{n} - O(1)$$
to within an additive constant $O(1)$.

*(Remark: When $d = 0$ and $n$ is odd, i.e. $\mathcal{B}_0 = \{|y| \le r\}$ and $\mathcal{B}_1 = \{|y| \ge N - r\}$ are exact full-slice balls of size $2^{n-1}$, the proof works with $K = 0$ and does not use any external isoperimetric inequality beyond elementary binomial log-concavity and Birkhoff–von Neumann / Hall's Marriage Theorem, yielding $\operatorname{maxstretch}(f) \le 2t + 8$.)*

*(Note on the exact relation to the prompt's $c$: For $A = \mathcal{B}_0 \cup \mathcal{B}_1$ with $\mathcal{B}_0 = \{|y| \le n/2 - c\sqrt{n}\}$ and $\mathcal{B}_1 = \{|y| \ge n/2 + c\sqrt{n}\}$ of density $1/4$ each, by the Berry–Esseen theorem (or De Moivre–Laplace), $\frac{1}{2^N} G_N(r) = \Phi\bigl(\frac{r - N/2}{\sqrt{N}/2}\bigr) + O(n^{-1/2}) = \frac{1}{4} + O(n^{-1/2})$, so $r = \frac{N}{2} - c_0\sqrt{N} + O(1)$ and $t = m - r = c_0\sqrt{n} + O(1)$, matching $c = c_0 + o(1)$. Also note $N - 2(r+1) \ge (n - 1) - 2(n/2 - c_0\sqrt{n} + O(1)) = 2c_0\sqrt{n} - O(1)$.)*

---

## Proof

### Step 0: Reduction to a Single Ball via Symmetry

Define the half-cube $D_0 \subset \{0,1\}^n$ of size $2^{n-1}$ and the coordinate embedding $\iota : \{0,1\}^n \hookrightarrow \{0,1\}^N$ as follows:
- **If $n = 2m + 1$ is odd:** set $D_0 := \{x \in \{0,1\}^n : |x| \le m\}$ and $\iota(x) := (x_1, \dots, x_n, 0)$.
- **If $n = 2m$ is even:** set $D_0 := \{(x', b) \in \{0,1\}^{n-1} \times \{0,1\} : |x'| \le m - 1\}$ and $\iota(x', b) := (x'_1, \dots, x'_{n-1}, 0, b)$.

In both cases, $|D_0| = 2^{n-1}$ and the complement $D_1 := \{0,1\}^n \setminus D_0$ satisfies $D_1 = \{\overline{x} : x \in D_0\}$, where $\overline{z}$ denotes bitwise complement. Indeed:
- for odd $n = 2m+1$, $|x| \le m \iff |\overline{x}| = n - |x| \ge m + 1$;
- for even $n = 2m$, $|x'| \le m - 1 \iff |\overline{x'}| = (n - 1) - |x'| \ge m$.

Moreover, for any adjacent $x, y \in \{0,1\}^n$ ($\operatorname{dist}(x, y) = 1$):
1. $\operatorname{dist}(\iota(x), \iota(y)) = 1$;
2. $\operatorname{dist}(\overline{\iota(\overline{x})}, \overline{\iota(\overline{y})}) = 1$;
3. $\operatorname{dist}(\iota(x), \overline{\iota(\overline{y})}) = 2$, because $\iota(x)$ has a $0$ in the inserted coordinate ($n+1$ for odd $n$; $n$ for even $n$), $\overline{\iota(\overline{y})}$ has a $1$ in that coordinate, and they agree with $x$ and $y$ respectively on all other $n$ coordinates.

Notice also that for any $z \in \{0,1\}^N$, $\overline{\mathcal{B}_1} := \{\overline{y} : y \in \mathcal{B}_1\}$ has the exact same form $\{y \in \{0,1\}^N : |y| \le r\} \cup \overline{P_1}$ with $|\overline{P_1}| = d$.

**Main Claim.** For all $n \ge n_0$, any subset $P \subseteq \binom{[N]}{r+1}$ of size $d = 2^{n-1} - G_N(r)$, and $\mathcal{B} := \mathcal{B}_N(r) \cup P$ (where $\mathcal{B}_N(r) := \{y \in \{0,1\}^N : |y| \le r\}$), there exists a bijection $H : D_0 \to \mathcal{B}$ such that
$$\operatorname{dist}\bigl(\iota(x), H(x)\bigr) \le t + 3 + K \qquad \text{for all } x \in D_0.$$

**Deduction of the Theorem from the Main Claim.** Apply the Main Claim to $\mathcal{B}_0$ (obtaining $H_0 : D_0 \to \mathcal{B}_0$) and to $\overline{\mathcal{B}_1}$ (obtaining $H_1 : D_0 \to \overline{\mathcal{B}_1}$), and define $f : \{0,1\}^n \to \mathcal{B}_0 \cup \mathcal{B}_1$ by
$$f(x) := \begin{cases} H_0(x) & \text{if } x \in D_0, \\ \overline{H_1(\overline{x})} & \text{if } x \in D_1. \end{cases}$$
Clearly $f$ is a bijection onto $\mathcal{B}_0 \cup \mathcal{B}_1$ (since $\mathcal{B}_0 \cap \mathcal{B}_1 = \emptyset$). For every edge $(x, y)$ in $\{0,1\}^n$ ($\operatorname{dist}(x, y) = 1$):
- If $x, y \in D_0$: $\operatorname{dist}(f(x), f(y)) \le \operatorname{dist}(H_0(x), \iota(x)) + \operatorname{dist}(\iota(x), \iota(y)) + \operatorname{dist}(\iota(y), H_0(y)) \le 2(t+3+K) + 1 = 2t + 2K + 7$.
- If $x, y \in D_1$: since $\operatorname{dist}(\overline{H_1(\overline{x})}, \overline{\iota(\overline{x})}) = \operatorname{dist}(H_1(\overline{x}), \iota(\overline{x})) \le t+3+K$, the same triangle inequality gives $\operatorname{dist}(f(x), f(y)) \le 2t + 2K + 7$.
- If $x \in D_0, y \in D_1$: $\operatorname{dist}(f(x), f(y)) \le \operatorname{dist}(H_0(x), \iota(x)) + \operatorname{dist}(\iota(x), \overline{\iota(\overline{y})}) + \operatorname{dist}(\overline{\iota(\overline{y})}, \overline{H_1(\overline{y})}) \le 2(t+3+K) + 2 = 2t + 2K + 8$.

By the triangle inequality along shortest paths in $\{0,1\}^n$, $\operatorname{maxstretch}(f) = \max_{\operatorname{dist}(x,y)=1} \operatorname{dist}(f(x), f(y)) \le 2t + 2K + 8$.

---

### Step 1: Log-Concavity and Bi-Regular Quantile Fractional Matching

**Lemma 1 (Log-concavity of binomial CDFs).** For any integer $q \ge 1$, let $F_q(k) := \sum_{u=0}^{k} \binom{q}{u}$ for $0 \le k \le q$ (and $F_q(k) = 0$ for $k < 0$). Then for every $1 \le k \le q - 1$,
$$F_q(k)^2 > F_q(k-1) F_q(k+1).$$
In particular, for any integer $s \ge 1$, the ratio $F_q(k-s) / F_q(k)$ is nondecreasing in $k \in \{s, \dots, q\}$.

*Proof.* Write $a_u = \binom{q}{u}$. Then $a_k/a_{k+1} = (k+1)/(q-k)$ is strictly increasing in $k$, so $a_k a_u \ge a_{k+1} a_{u-1}$ for all $1 \le u \le k$. Therefore
$$F_q(k)^2 - F_q(k-1) F_q(k+1) = a_k F_q(k) - a_{k+1} F_q(k-1) = a_k a_0 + \sum_{u=1}^{k}(a_k a_u - a_{k+1} a_{u-1}) \ge a_k a_0 > 0.$$
Thus $F_q(j-1)/F_q(j) < F_q(j)/F_q(j+1)$ for all $1 \le j \le q-1$. Multiplying over $j = k-s+1, \dots, k$ gives $F_q(k-s)/F_q(k) \le F_q(k+1-s)/F_q(k+1)$. $\square$

**Lemma 2 (Fractional matching $M$ between $D_0$ and $\mathcal{B}_N(r)$).** Let $q := n$ and $m' := m$ if $n = 2m+1$ is odd; let $q := n - 1$ and $m' := m - 1$ if $n = 2m$ is even. Let $r' := r$ if $n$ is odd, and $r' := r - 1$ if $n$ is even (so $m' - r' = m - r = t$ in both cases). Assume $r' \ge 0$ (true for all large $n$). Define
$$\mathcal{B}^{\mathrm{core}} := \begin{cases} \mathcal{B}_N(r) & \text{if } n \text{ is odd,} \\ \mathcal{B}_n(r-1) \times \{0,1\} & \text{if } n \text{ is even,} \end{cases} \qquad \gamma := \frac{|\mathcal{B}^{\mathrm{core}}|}{2^{n-1}} \in (0, 1].$$
Then $\mathcal{B}^{\mathrm{core}} \subseteq \mathcal{B}_N(r)$, and there exists a nonnegative matrix $M = (M_{x,y})_{x \in D_0,\, y \in \mathcal{B}_N(r)}$ satisfying:
1. **Support:** $M_{x,y} > 0 \implies \operatorname{dist}(\iota(x), y) \le t + 3$.
2. **Row sums:** $\sum_{y \in \mathcal{B}_N(r)} M_{x,y} = \gamma$ for every $x \in D_0$.
3. **Column sums:** $\sum_{x \in D_0} M_{x,y} = 1$ for every $y \in \mathcal{B}^{\mathrm{core}}$, and $0$ for every $y \in \mathcal{B}_N(r) \setminus \mathcal{B}^{\mathrm{core}}$.

*Proof.* First observe that in the odd case $\mathcal{B}^{\mathrm{core}} = \mathcal{B}_N(r)$ trivially, and in the even case every $(y', b) \in \mathcal{B}_n(r-1) \times \{0,1\}$ has weight $|y'| + b \le r$, so $\mathcal{B}^{\mathrm{core}} \subseteq \mathcal{B}_N(r)$.

In **both** cases, we construct a nonnegative matrix $M'$ between $D'_0 := \mathcal{B}_q(m')$ (of size $F_q(m') = 2^{q-1}$: specifically $F_n(m) = 2^{n-1}$ when $n$ odd, $F_{n-1}(m-1) = 2^{n-2}$ when $n$ even) and $\mathcal{B}_{q+1}(r')$ (of size $F_{q+1}(r')$), with:
- support on pairs $(u, v) \in D'_0 \times \mathcal{B}_{q+1}(r')$ satisfying $\operatorname{dist}(u \circ 0, v) \le t + 3$,
- every row sum equal to $\gamma = F_{q+1}(r') / F_q(m')$,
- every column sum equal to $1$.

Once $M'$ is constructed: if $n$ is odd, set $M := M'$ (here $D_0 = D'_0$, $\mathcal{B}^{\mathrm{core}} = \mathcal{B}_{q+1}(r')$, and $\iota(x) = x \circ 0$); if $n$ is even, set $M_{(x',b),(y',b')} := \mathbf{1}_{b=b'} M'_{x',y'}$ for $(y',b') \in \mathcal{B}^{\mathrm{core}} = \mathcal{B}_n(r-1)\times\{0,1\}$ and $0$ for $y \notin \mathcal{B}^{\mathrm{core}}$. Since $\iota(x',b) = (x', 0, b)$ and $(y', b)$ agree on coordinate $n+1$ when $b = b'$, we have $\operatorname{dist}(\iota(x',b), (y',b)) = \operatorname{dist}(x' \circ 0, y') \le t + 3$, and all row/column sum properties hold immediately.

It remains to construct $M'$. Note that $F_{q+1}(r') \le F_q(m')$ (for odd $n$, $G_N(r) \le 2^{n-1} = F_n(m)$ by definition of $r$; for even $n$, $2 F_n(r-1) \le F_n(r) + F_n(r-1) = G_N(r) \le 2^{n-1} = 2 F_{n-1}(m-1)$ by Pascal's identity, so $F_n(r-1) \le F_{n-1}(m-1)$). Hence $\gamma = F_{q+1}(r')/F_q(m') \in (0, 1]$.

Set $\widetilde{F}(k) := \gamma F_q(k)$ for $0 \le k \le m'$ (and $\widetilde{F}(-1) := 0$), and $G(k') := F_{q+1}(k')$ for $0 \le k' \le r'$ (and $G(-1) := 0$). Both $\widetilde{F}$ and $G$ partition the interval $[0, F_{q+1}(r')]$.

- **Upper bound on $k'$:** By Pascal's identity, $G(k) = F_q(k) + F_q(k-1) \ge F_q(k) \ge \gamma F_q(k) = \widetilde{F}(k)$ for every $0 \le k \le m'$.
- **Lower bound on $k'$:** For every $j \ge 0$, $G(j) = F_q(j) + F_q(j-1) \le 2 F_q(j)$. At $j = m' - t - 1 = r' - 1$, we have
  $$2 F_q(m' - t - 1) = F_q(r' - 1) + F_q(r' - 1) \le F_q(r' - 1) + F_q(r') = G(r') = \widetilde{F}(m').$$
  By Lemma 1 applied to $F_q$ with $s = t + 1$, for every $k \in \{t + 1, \dots, m'\}$,
  $$G(k - t - 1) \le 2 F_q(k - t - 1) \le F_q(k) \cdot \frac{2 F_q(m' - t - 1)}{F_q(m')} = \gamma F_q(k) \cdot \frac{2 F_q(m' - t - 1)}{G(r')} \le \widetilde{F}(k).$$

Consequently, whenever two intervals $[\widetilde{F}(k-1), \widetilde{F}(k))$ ($0 \le k \le m'$) and $[G(k'-1), G(k'))$ ($0 \le k' \le r'$) have positive overlap $\omega_{k,k'} := \min(\widetilde{F}(k), G(k')) - \max(\widetilde{F}(k-1), G(k'-1)) > 0$:
1. $G(k' - 1) < \widetilde{F}(k) \le G(k)$, so $k' \le k$.
2. If $k \ge t + 2$, then $G(k - t - 2) \le \widetilde{F}(k - 1) < G(k')$, so $k' \ge k - t - 1$; if $k \le t + 1$, then $k' \ge 0 \ge k - t - 1$ trivially.

Hence **$0 \le k - k' \le t + 1$** for every pair $(k, k')$ with $\omega_{k,k'} > 0$.

Now write $L_k := \binom{[q]}{k}$ and $L'_{k'} := \binom{[q+1]}{k'} = (L_{k'} \circ 0) \sqcup (L_{k'-1} \circ 1)$ (with $L_{-1} = \emptyset$). For each $(k, k')$ with $\omega_{k,k'} > 0$, split $\omega_{k,k'}$ proportionally:
$$\omega^{(0)}_{k,k'} := \omega_{k,k'} \frac{|L_{k'}|}{|L'_{k'}|}, \qquad \omega^{(1)}_{k,k'} := \omega_{k,k'} \frac{|L_{k'-1}|}{|L'_{k'}|}.$$
- For $u \in L_k$ and $v = w \circ 0 \in L_{k'} \circ 0$ with $w \subseteq u$ (here $0 \le k - k' \le t + 1$), add weight $\omega^{(0)}_{k,k'} / \bigl(\binom{q}{k}\binom{k}{k'}\bigr)$ to $M'_{u,v}$. Note $\operatorname{dist}(u \circ 0, w \circ 0) = k - k' \le t + 1$.
- If $k' \ge 1$, for $u \in L_k$ and $v = w \circ 1 \in L_{k'-1} \circ 1$ with $w \subseteq u$ (here $1 \le k - (k'-1) \le t + 2$), add weight $\omega^{(1)}_{k,k'} / \bigl(\binom{q}{k}\binom{k}{k'-1}\bigr)$ to $M'_{u,v}$. Note $\operatorname{dist}(u \circ 0, w \circ 1) = (k - k' + 1) + 1 \le t + 3$.

For each fixed $(k, k')$:
- Each $u \in L_k$ receives outgoing weight $\omega^{(0)}_{k,k'} / \binom{q}{k} + \omega^{(1)}_{k,k'} / \binom{q}{k} = \omega_{k,k'} / |L_k|$. Summing over $k'$ gives $\sum_{k'} \omega_{k,k'} / |L_k| = (\widetilde{F}(k) - \widetilde{F}(k-1)) / |L_k| = \gamma$.
- Each $w \circ 0 \in L_{k'} \circ 0$ has exactly $\binom{q - k'}{k - k'}$ supersets $u \in L_k$; using $\binom{q - k'}{k - k'} / \bigl(\binom{q}{k}\binom{k}{k'}\bigr) = 1/\binom{q}{k'}$, it receives weight $\omega^{(0)}_{k,k'} / |L_{k'}| = \omega_{k,k'} / |L'_{k'}|$. Similarly each $w \circ 1 \in L_{k'-1} \circ 1$ receives weight $\omega^{(1)}_{k,k'} / |L_{k'-1}| = \omega_{k,k'} / |L'_{k'}|$. Summing over $k$ gives $\sum_k \omega_{k,k'} / |L'_{k'}| = (G(k') - G(k'-1)) / |L'_{k'}| = 1$.

This proves Lemma 2. $\square$

*(Note on $d = 0$, $n$ odd: here $\gamma = 1$, so $M$ is already a doubly stochastic matrix supported on $\operatorname{dist}(\iota(x), y) \le t + 3$. By the Birkhoff–von Neumann theorem, the Main Claim holds immediately with $K = 0$!)*

---

### Step 2: Deficit Estimate and External Isoperimetric Input

Recall the standard upper bound $\binom{N}{\lfloor N/2 \rfloor} \le 2^N / \sqrt{N}$ for all $N \ge 1$. Indeed, for even $N = 2j$, $\binom{2j}{j}/2^{2j} \le 1/\sqrt{2j+1} < 1/\sqrt{2j}$ holds at $j=0$ and follows by induction since $\frac{2j+1}{2j+2} \le \sqrt{\frac{2j+1}{2j+3}}$ (as $(2j+1)(2j+3) = 4j^2+8j+3 < (2j+2)^2$); for odd $N = 2j+1$, $\binom{2j+1}{j}/2^{2j+1} = \binom{2j+2}{j+1}/2^{2j+2} \le 1/\sqrt{2j+3} < 1/\sqrt{2j+1}$.

Thus in both parities:
- $|\mathcal{B}_N(r) \setminus \mathcal{B}^{\mathrm{core}}| \le \binom{n}{r}$ (0 for odd $n$; $G_N(r) - 2F_n(r-1) = \binom{n}{r}$ for even $n$),
- $d = 2^{n-1} - G_N(r) < \binom{N}{r+1}$.

Hence
$$2^{n-1} - |\mathcal{B}^{\mathrm{core}}| = d + |\mathcal{B}_N(r) \setminus \mathcal{B}^{\mathrm{core}}| \le \binom{N}{r+1} + \binom{n}{r} \le 2 \binom{N}{\lfloor N/2 \rfloor} \le \frac{2 \cdot 2^N}{\sqrt{N}} = \frac{8}{\sqrt{N}} \cdot 2^{n-1}.$$
Therefore, for all $N \ge 256$ (so $8/\sqrt{N} \le 1/2$),
$$1 - \gamma \le \frac{8}{\sqrt{N}} \qquad \text{and} \qquad \frac{1}{\gamma} \le 1 + \frac{16}{\sqrt{N}} \le 2.$$

We use two classical vertex-isoperimetric theorems:
- **Harper's theorem (1966):** For any $q \ge 1$ and any $\mathcal{A} \subseteq \{0,1\}^q$, $|N_1(\mathcal{A})| \ge |N_1(\mathcal{H}_{|\mathcal{A}|})|$, where $\mathcal{H}_M$ is the first $M$ vertices in the simplicial ordering of $\{0,1\}^q$ (by weight, then lexicographically). Moreover, by Kruskal–Katona, the 1-neighborhood of an initial segment of simplicial order is again an initial segment of simplicial order, so by induction on $s \ge 1$, $|N_s(\mathcal{A})| \ge |N_s(\mathcal{H}_{|\mathcal{A}|})|$.
- **Jiang–Yehudayoff (2022), Theorem 1** (*Electron. J. Combin.* 29(1):P1.15, `arXiv:1807.00626v3`): For every $\rho \in (0, 1/2)$, there exists $N_0(\rho)$ such that for all $N \ge N_0(\rho)$, all $r \le N/2$, and all $\mathcal{A} \subseteq \mathcal{B}_N(r)$ satisfying $|\mathcal{B}_N(\lfloor \rho N \rfloor)| \le |\mathcal{A}| \le |\mathcal{B}_N(r)| - |\mathcal{B}_N(\lfloor \rho N \rfloor)|$,
  $$\bigl|\partial_{B_N(r)} \mathcal{A}\bigr| \ge \frac{\rho^{3/2}}{18\sqrt{N}} \min\bigl(|\mathcal{A}|,\, |\mathcal{B}_N(r) \setminus \mathcal{A}|\bigr).$$

*(Note: For all sufficiently large $n$, we have $r \le N/2$, because $G_N(r) \le 2^{n-1} = \frac{1}{4} 2^N$ while $G_N(\lfloor N/2 \rfloor) \ge \frac{1}{2} 2^N > \frac{1}{4} 2^N$. Also $r = \frac{N}{2} - c_0\sqrt{N} + O(1) \in [0.495 N, 0.500 N]$ for all large $n$.)*

---

### Step 3: Verification of Hall's Marriage Condition

Set $K := 71424$ and $R := t + 3 + K$. Consider the bipartite graph $\mathcal{G}$ between $D_0$ and $\mathcal{B} = \mathcal{B}_N(r) \cup P$ with an edge $(x, y)$ iff $\operatorname{dist}(\iota(x), y) \le R$. Since $|D_0| = |\mathcal{B}| = 2^{n-1}$, by Hall's Marriage Theorem the Main Claim holds iff
$$\bigl|N_R^{\mathcal{G}}(S)\bigr| \ge |S| \qquad \text{for every } S \subseteq D_0.$$
Here $N_R^{\mathcal{G}}(S) := \{y \in \mathcal{B} : \exists x \in S,\ \operatorname{dist}(\iota(x), y) \le R\}$.

Fix any nonempty $S \subseteq D_0$ and let $T := \mathcal{B} \setminus N_R^{\mathcal{G}}(S)$, so $\operatorname{dist}(\iota(S), T) > R$ and $|S| + |T| > 2^{n-1} \iff |T| > |D_0 \setminus S|$ (assuming for contradiction that $|N_R^{\mathcal{G}}(S)| < |S|$). Let $n_0$ be sufficiently large so that $N = n + 1 \ge \max(N_0(1/4), 65536)$, $r - 19 \ge 0.49 N$, $t \ge 4$, $N$ is large enough for the Berry–Esseen estimate in Case 2, and $|\mathcal{B}_N(\lfloor N/4 \rfloor)| \le 2^{0.82 N} \le \frac{1}{32} 2^{n-1}$.

We derive a contradiction in three exhaustive cases:

#### Case 1: $|S| \le \frac{15}{16} \cdot 2^{n-1}$.

Define $U := \{y \in \mathcal{B}_N(r) : \exists x \in S,\ \operatorname{dist}(\iota(x), y) \le t + 3\} \subseteq \mathcal{B}_N(r)$. By Lemma 2 (row sums $\gamma$, column sums $\le 1$, support at distance $\le t + 3$):
$$|U| \ge \sum_{y \in U} \sum_{x \in S} M_{x,y} = \sum_{x \in S} \sum_{y \in \mathcal{B}_N(r)} M_{x,y} = \gamma |S|.$$
If $|U| \ge |S|$, then $|N_R^{\mathcal{G}}(S)| \ge |U| \ge |S|$, contradiction. Thus assume $|U| < |S| \le \frac{15}{16} \cdot 2^{n-1}$. Note also $U \neq \emptyset$ since $\gamma |S| > 0$.

Let $U^{(i)} := N_i(U) \cap \mathcal{B}_N(r)$ for $0 \le i \le K$. By the triangle inequality, $U^{(K)} \subseteq N_R^{\mathcal{G}}(S) \cap \mathcal{B}_N(r) \subseteq N_R^{\mathcal{G}}(S)$, so it suffices to show $|U^{(K)}| \ge |S|$.

- **Subcase 1a: $|U| < |\mathcal{B}_N(\lfloor N/4 \rfloor)|$.** We show $|U^{(20)}| \ge 2|U| \ge \frac{1}{\gamma}|U| \ge |S|$ (since $K \ge 20$ and $\gamma \ge 1/2$).
  - If $|V| \ge \frac{1}{10}|U|$ where $V := U \cap \mathcal{B}_N(r - 20)$: then $N_{20}(V) \subseteq \mathcal{B}_N(r)$, so $|U^{(20)}| \ge |N_{20}(V)|$. Let $j \in \{0, \dots, \lfloor N/4 \rfloor - 1\}$ satisfy $|\mathcal{B}_N(j)| \le |V| < |\mathcal{B}_N(j+1)|$. By Harper's theorem iterated 20 times, $|N_{20}(V)| \ge |\mathcal{B}_N(j + 20)|$. For every integer $0 \le i \le \lfloor N/4 \rfloor + 19$ and $N \ge 65536$, we have $\frac{i+1}{N-i} \le \frac{0.26}{0.74} < 0.36$, so $\binom{N}{i'}/\binom{N}{i} \le 0.36^{i-i'}$ for $i' \le i$, giving $|\mathcal{B}_N(i)| \le \frac{1}{0.64}\binom{N}{i} \le \frac{0.36}{0.64}\binom{N}{i+1} < 0.6 \binom{N}{i+1}$ and hence $|\mathcal{B}_N(i+1)| / |\mathcal{B}_N(i)| > 2$. Therefore $|\mathcal{B}_N(j+20)| \ge 2^{19} |\mathcal{B}_N(j+1)| > 2^{19} |V| \ge \frac{2^{19}}{10} |U| > 2|U|$.
  - If $|U \cap \mathcal{B}_N(r - 20)| < \frac{1}{10}|U|$: then $|U \cap \bigcup_{j=r-19}^r \binom{[N]}{j}| > \frac{9}{10}|U|$. By the pigeonhole principle, some $j \in \{r-19, \dots, r\}$ has $U_j := U \cap \binom{[N]}{j}$ of size $|U_j| \ge \frac{9}{200}|U| = 0.045|U|$. Write $|U_j| = \binom{x}{j}$ with real $x \in [j, N)$ (possible since $1 \le |U_j| \le |\mathcal{B}_N(\lfloor N/4 \rfloor)| \le 2^{0.82 N} < \binom{N}{j}$ for large $N$, as $H(1/4) \approx 0.81128 < 0.82$ and $j \in [0.49 N, 0.50 N]$). Let $k_x := \lfloor x \rfloor$. From the binomial expansion $1 = (p + (1-p))^{k_x} \le (k_x+1) \binom{k_x}{j} p^j (1-p)^{k_x - j}$ at $p = j/k_x$ (since $u = j$ maximizes $\binom{k_x}{u} p^u (1-p)^{k_x - u}$), we have $\binom{k_x}{j} \ge \frac{1}{k_x+1} 2^{k_x H(j/k_x)}$. Writing $\alpha = k_x/N$ and $\beta = j/N \in [0.49, 0.50]$, we get
    $$\alpha H(\beta/\alpha) \le \frac{\log_2((N+1)|U_j|)}{N} \le 0.82 + \frac{\log_2(N+1)}{N} \le 0.825$$
    for large $N$. For all $\alpha \in (\beta, 1]$, $\frac{\partial}{\partial \alpha}(\alpha H(\beta/\alpha)) = \log_2 \frac{\alpha}{\alpha - \beta} > 0$, and at $\alpha = 0.85$ we have $\beta \ge 0.49 > \alpha/2$, so $\frac{\partial}{\partial \beta}(\alpha H(\beta/\alpha)) = \log_2\frac{\alpha - \beta}{\beta} < 0$; hence for all $\alpha > 0.85$ and $\beta \in [0.49, 0.50]$, $\alpha H(\beta/\alpha) > 0.85 H(\beta/0.85) \ge 0.85 H(0.50/0.85) \approx 0.8308 > 0.825$. Thus $k_x \le 0.85 N$, so $x < 0.85 N + 1 \le 0.86 N$. By Lovász's form of the Kruskal–Katona theorem iterated 20 times, the 20-down-shadow $\partial^{-20} U_j \subseteq \binom{[N]}{j-20} \subseteq \mathcal{B}_N(r)$ satisfies
    $$\frac{|U^{(20)}|}{|U_j|} \ge \frac{|\partial^{-20} U_j|}{|U_j|} \ge \frac{\binom{x}{j-20}}{\binom{x}{j}} = \prod_{i=0}^{19} \frac{j - i}{x - j + 1 + i} \ge \left(\frac{0.48 N}{0.38 N}\right)^{20} = \left(\frac{24}{19}\right)^{20} > 101$$
    (since $j - 19 \ge 0.49 N - 19 \ge 0.48 N$ and $x - j + 20 \le 0.37 N + 20 \le 0.38 N$ for $N \ge 2000$). Therefore $|U^{(20)}| \ge 101 \cdot 0.045 |U| = 4.545 |U| > 2 |U| \ge |S|$.

- **Subcase 1b: $|\mathcal{B}_N(\lfloor N/4 \rfloor)| \le |U| < |S| \le \frac{15}{16} \cdot 2^{n-1}$.**
  Suppose for contradiction that $|U^{(i)}| < |S|$ for all $0 \le i < K$. For $N \ge 65536$ we have $8/\sqrt{N} \le 1/32$, so $|\mathcal{B}_N(r)| \ge |\mathcal{B}^{\mathrm{core}}| = \gamma 2^{n-1} \ge \frac{31}{32} \cdot 2^{n-1}$, and therefore for every $0 \le i < K$:
  $$|\mathcal{B}_N(\lfloor N/4 \rfloor)| \le |U^{(i)}| < \frac{15}{16} \cdot 2^{n-1} \le \frac{30}{31} |\mathcal{B}_N(r)| < |\mathcal{B}_N(r)| - |\mathcal{B}_N(\lfloor N/4 \rfloor)|$$
  (since $\frac{1}{31}|\mathcal{B}_N(r)| \ge \frac{1}{32} \cdot 2^{n-1} \ge |\mathcal{B}_N(\lfloor N/4 \rfloor)|$). Moreover, $|\mathcal{B}_N(r) \setminus U^{(i)}| \ge \frac{1}{31} |\mathcal{B}_N(r)| > \frac{1}{31} |U^{(i)}|$. Applying Jiang–Yehudayoff (2022, Theorem 1) with $\rho = 1/4$ gives
  $$|U^{(i+1)}| = |U^{(i)}| + |\partial_{B_N(r)} U^{(i)}| \ge \left(1 + \frac{(1/4)^{3/2}}{18 \cdot 31 \sqrt{N}}\right) |U^{(i)}| = \left(1 + \frac{1}{4464 \sqrt{N}}\right) |U^{(i)}|.$$
  Iterating $K = 71424 = 16 \cdot 4464$ times and applying Bernoulli's inequality $(1 + \alpha)^K \ge 1 + K\alpha$ yields
  $$|U^{(K)}| \ge \left(1 + \frac{16}{\sqrt{N}}\right) |U| \ge \frac{1}{\gamma} |U| \ge |S|,$$
  a contradiction. Thus $|U^{(K)}| \ge |S|$, contradicting $|N_R^{\mathcal{G}}(S)| < |S|$.

#### Case 2: $|S| > \frac{15}{16} \cdot 2^{n-1}$ and $|T| \le \frac{1}{8} \cdot 2^{n-1}$.

Recall $q = n$ (odd $n$) or $q = n - 1$ (even $n$), and $m' = m$ (odd $n$) or $m' = m - 1$ (even $n$).
- For odd $n$: let $T' \subseteq \{0,1\}^n$ be obtained from $T$ by deleting coordinate $n+1$ (the inserted coordinate). Then $|T'| \ge \frac{1}{2}|T|$, every $u \in T'$ has $|u| \le r + 1$, and $N_{t-1}(T') \subseteq \mathcal{B}_n(m) = D_0$ (since $r + 1 + (t - 1) = m$). Moreover, every $z \in N_{t-1}(T')$ has $\operatorname{dist}(\iota(z), T) \le (t - 1) + 1 = t \le R$.
- For even $n$: split $T = T_0 \sqcup T_1$ by coordinate $n+1$ ($b \in \{0,1\}$), and let $T'_b \subseteq \{0,1\}^{n-1}$ be obtained from $T_b$ by deleting coordinate $n$ (the inserted coordinate). Then $|T'_b| \ge \frac{1}{2}|T_b|$, every $u \in T'_b$ has $|u| \le r + 1$, and $N_{t-2}(T'_b) \subseteq \mathcal{B}_{n-1}(m-1)$ (since $r + 1 + (t - 2) = m - 1$). Every $(z', b)$ with $z' \in N_{t-2}(T'_b)$ lies in $D_0$ and satisfies $\operatorname{dist}(\iota(z', b), T_b) \le (t - 2) + 1 = t - 1 \le R$, and the two sets $N_{t-2}(T'_0) \times \{0\}$ and $N_{t-2}(T'_1) \times \{1\}$ are disjoint.

In both cases, it suffices to show that for any $A \subseteq \mathcal{B}_q(r+1)$ with $|A| \le \frac{1}{8} \cdot 2^{q}$ (check: for odd $n$, $|T'| \le |T| \le 2^{n-4} = \frac{1}{16} 2^n \le \frac{1}{8} 2^q$; for even $n$, $|T'_b| \le |T_b| \le |T| \le 2^{n-4} = \frac{1}{8} 2^{n-1} = \frac{1}{8} 2^q$), setting $s := t - 2$ (which satisfies $s \le t - 1$ and $r + 1 + s = m - 1 \le m' < q/2$ in both cases), we have
$$|N_s(A)| \ge 2|A| \qquad \text{in } \{0,1\}^q.$$
Indeed, then letting $S' := \{x \in D_0 : \operatorname{dist}(\iota(x), T) \le R\} \subseteq D_0 \setminus S$, for odd $n$ we get $|S'| \ge |N_s(T')| \ge 2|T'| \ge |T|$, and for even $n$ we get $|S'| \ge |N_s(T'_0)| + |N_s(T'_1)| \ge 2|T'_0| + 2|T'_1| \ge |T_0| + |T_1| = |T|$. Either way, $|D_0 \setminus S| \ge |S'| \ge |T|$, contradicting $|T| > |D_0 \setminus S|$.

*Proof of $|N_s(A)| \ge 2|A|$ for $A \subseteq \mathcal{B}_q(r+1)$ with $1 \le |A| \le \frac{1}{8} 2^q$:*
Let $k_0 := \max\{j : F_q(j) \le \frac{1}{8} 2^q\}$. Note that $k_0 + 1 + s \le m'$ for all large $n$, since $k_0 = \frac{q}{2} - (\frac{1}{2}\Phi^{-1}(7/8) + o(1))\sqrt{q} \approx \frac{q}{2} - 0.575\sqrt{q}$ while $s = t - 2 = c_0\sqrt{q} + O(1) \approx 0.337\sqrt{q}$.
If $|A| = F_q(r + 1)$, then $|N_s(A)| \ge F_q(r + 1 + s) \ge 2 F_q(r + 1) = 2|A|$ once $F_q(j + s) \ge 2 F_q(j)$ holds for all $0 \le j \le k_0 + 1$. Otherwise $1 \le |A| < F_q(r + 1)$, so the unique integer $k$ with $F_q(k) \le |A| < F_q(k+1)$ satisfies $k \le k_0$ and $k + 1 \le r + 1$ (hence $k + 1 + s \le m' < q/2$). Write $\lambda := (|A| - F_q(k)) / \binom{q}{k+1} \in [0, 1)$, and let $\mathcal{H}_{|A|} = \mathcal{B}_q(k) \cup A_1$ be the first $|A|$ vertices of $\{0,1\}^q$ in simplicial order, where $A_1 \subseteq \binom{[q]}{k+1}$ has size $|A| - F_q(k)$. By Harper's theorem iterated $s$ times and the normalized matching property (iterated Proposition 3 of Jiang–Yehudayoff, i.e., $|\partial^{+s} A_1| \ge \frac{\binom{q}{k+1+s}}{\binom{q}{k+1}} |A_1|$):
$$|N_s(A)| \ge |N_s(\mathcal{H}_{|A|})| = F_q(k + s) + |\partial^{+s} A_1| \ge F_q(k + s) + \lambda \binom{q}{k + 1 + s} = (1 - \lambda) F_q(k + s) + \lambda F_q(k + 1 + s).$$
Thus in all cases it suffices to prove $F_q(j + s) \ge 2 F_q(j)$ for every integer $j \in \{0, \dots, k_0 + 1\}$.

By Lemma 1 (log-concavity of $F_q$), $F_q(j) / F_q(j + s)$ is nondecreasing in $j \in \{0, \dots, k_0 + 1\}$, so it suffices to check the single endpoint $j = k_0 + 1$:
$$\frac{F_q(k_0 + 1 + s)}{F_q(k_0 + 1)} \ge 2.$$
By the Berry–Esseen theorem, since $F_q(k_0) \le \frac{1}{8} 2^q$ and $\binom{q}{k_0+1} = O(2^q/\sqrt{q})$, we have
$$\frac{F_q(k_0 + 1)}{2^q} = \frac{1}{8} + O(q^{-1/2}), \qquad \frac{k_0 + 1 - q/2}{\sqrt{q}/2} = \Phi^{-1}(1/8) + O(q^{-1/2}),$$
and since $s = t - 2 = c_0\sqrt{n} + O(1) = c_0\sqrt{q} + O(1)$,
$$\frac{k_0 + 1 + s - q/2}{\sqrt{q}/2} = \Phi^{-1}(1/8) + 2c_0 + O(q^{-1/2}) = \Phi^{-1}(1/8) + \Phi^{-1}(3/4) + O(q^{-1/2}).$$
Numerically, $\Phi^{-1}(1/8) \approx -1.15035$, $\Phi^{-1}(3/4) \approx 0.67449$, so $\Phi^{-1}(1/8) + \Phi^{-1}(3/4) \approx -0.47586$, and
$$\Phi\bigl(\Phi^{-1}(1/8) + \Phi^{-1}(3/4)\bigr) \approx 0.31709 > 0.25 = 2 \cdot \frac{1}{8}.$$
Therefore, for all sufficiently large $n$, $F_q(k_0 + 1 + s) / 2^q \ge 0.30 > 0.26 \ge 2 F_q(k_0 + 1) / 2^q$, establishing $F_q(k_0 + 1 + s) \ge 2 F_q(k_0 + 1)$ and completing Case 2.

#### Case 3: $|S| > \frac{15}{16} \cdot 2^{n-1}$ and $|T| > \frac{1}{8} \cdot 2^{n-1}$.

Let $T_{\mathrm{core}} := T \cap \mathcal{B}^{\mathrm{core}}$. Then $|T \setminus T_{\mathrm{core}}| \le |\mathcal{B} \setminus \mathcal{B}^{\mathrm{core}}| = 2^{n-1} - |\mathcal{B}^{\mathrm{core}}| \le \frac{8}{\sqrt{N}} \cdot 2^{n-1}$. By Lemma 2 (column sums $= 1$ on $\mathcal{B}^{\mathrm{core}}$, row sums $\gamma \le 1$ on $D_0$, support at distance $\le t + 3 \le R$), letting $S' := \{x \in D_0 : \operatorname{dist}(\iota(x), T) \le R\} \subseteq D_0 \setminus S$:
$$|D_0 \setminus S| \ge |S'| \ge \sum_{x \in S'} \sum_{y \in T_{\mathrm{core}}} M_{x,y} = \sum_{y \in T_{\mathrm{core}}} \sum_{x \in D_0} M_{x,y} = |T_{\mathrm{core}}| \ge |T| - \frac{8}{\sqrt{N}} \cdot 2^{n-1}.$$
For $N \ge 65536$, $\frac{8}{\sqrt{N}} \le \frac{1}{32}$, so
$$|D_0 \setminus S| > \left(\frac{1}{8} - \frac{1}{32}\right) 2^{n-1} = \frac{3}{32} \cdot 2^{n-1} > \frac{1}{16} \cdot 2^{n-1} > |D_0 \setminus S|,$$
a contradiction!

Since all three cases lead to a contradiction, Hall's condition holds, proving the Main Claim and hence the Theorem. $\blacksquare$
