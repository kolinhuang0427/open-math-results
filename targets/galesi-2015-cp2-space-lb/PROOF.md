# Double-Exponentially Improved Space Lower Bounds for Bounded-Coefficient Cutting Planes ($\mathrm{CP}^2$, $\mathrm{CP}^k$, and $b$-Distinct-Coefficient $\mathrm{CP}$)

- **Primary Source:** Nicola Galesi, Pavel Pudlák, and Neil Thapen, *"The Space Complexity of Cutting Planes Refutations"*, *30th Conference on Computational Complexity (CCC 2015)*, LIPIcs Vol. 33, pp. 433–447 (`doi:10.4230/LIPIcs.CCC.2015.433`; preliminary version `ECCC TR14-138`, October 29, 2014).
- **Exact Open Problem Settled (§7, p. 446):**
  > *"Among the restricted systems of CP, the system $\mathrm{CP}^2$ stands out as already being strong enough to simulate resolution and to capture some of the counting available in CP, since it has efficient proofs of $\mathrm{PHP}_n$. It would be interesting to improve our results at least for this system. In particular:*
  > ***Problem 3.** Prove a better space lower bound for $\mathrm{CP}^2$."*
- **Notation Note:** The published CCC 2015 proceedings writes $\mathrm{CP}^k$ / $\mathrm{CP}^2$ with superscripts (also written $\mathrm{CP}_k$ / $\mathrm{CP}_2$ in subsequent literature). Both denote the identical system defined in §1.3 (p. 435).

---

## 1. Formal Definitions (`CCC 2015` §1.3 & §2, pp. 435–437)

Let $x_0, \dots, x_{n-1}$ be Boolean ($0/1$-valued) variables ($n \ge 1$). A *linear inequality* over $x_0, \dots, x_{n-1}$ is an expression
$$H : \sum_{i=0}^{n-1} \lambda_i x_i \ge t$$
with coefficients $\lambda_i \in \mathbb{Z}$ (or $\lambda_i \in \mathbb{R}$ in Theorem 2) and constant term $t \in \mathbb{Z}$ (or $\mathbb{R}$). An assignment $\alpha \in \{0, 1\}^n$ *satisfies* $H$ if $\sum_{i=0}^{n-1} \lambda_i \alpha_i \ge t$, and *falsifies* $H$ otherwise. For any set $M$ of linear inequalities (a *memory configuration*), write
$$\mathrm{Fals}(M) := \big\{\alpha \in \{0, 1\}^n : \alpha \text{ falsifies at least one } H \in M\big\}.$$

For a set $F$ of linear inequalities, a **semantic Cutting Planes refutation** of $F$ with respect to an allowed line family $\mathcal{I}$ is a sequence of memory configurations $M_0, M_1, \dots, M_\ell \subseteq \mathcal{I}$ such that $M_0 = \emptyset$, $\mathrm{Fals}(M_\ell) = \{0, 1\}^n$ (in particular, if $(0 \ge 1) \in M_\ell$), and for each $0 \le j < \ell$, $M_{j+1}$ is obtained from $M_j$ by one of:
1. **Axiom download:** $M_{j+1} = M_j \cup \{J\}$ for some $J \in F$.
2. **Semantic inference:** $M_{j+1} = M_j \cup \{J\}$ for some $J \in \mathcal{I}$ such that $M_j \models J$ over $\{0, 1\}^n$ (equivalently, $\mathrm{Fals}(J) \subseteq \mathrm{Fals}(M_j)$). This subsumes every syntactic linear combination rule, Gomory–Chvátal cut rule, and Boolean axiom $x_i \ge 0$, $-x_i \ge -1$ of `CCC 2015` §2 (p. 436).
3. **Erasure:** $M_{j+1} \subset M_j$.

The **inequality space** (or simply **space**) of the refutation is $c := \max_{0 \le j \le \ell} |M_j|$.
- For $k \in \mathbb{N}_{\ge 1}$, **$\mathrm{CP}^k$** (equivalently $\mathrm{CP}_k$) is the restriction in which every inequality $H \in \mathcal{I}$ has integer coefficients $|\lambda_i| \le k$ for all $i$ (with unrestricted $t \in \mathbb{Z}$; note that even real $t \in \mathbb{R}$ yields the exact same Boolean function as $\lceil t \rceil \in \mathbb{Z}$).
- For $b \in \mathbb{N}_{\ge 1}$, **$\mathcal{I}_b$** is the family of all linear inequalities with arbitrary real coefficients $\lambda_0, \dots, \lambda_{n-1} \in \mathbb{R}$ and $t \in \mathbb{R}$ such that $|\{\lambda_0, \dots, \lambda_{n-1}\}| \le b$ (at most $b$ distinct coefficient values per line).

The **complete tree contradiction** $\mathrm{CT}_n$ (`CCC 2015` §2, p. 437) is the CNF on $n$ variables consisting of all $2^n$ clauses
$$I_\alpha : \sum_{i : \alpha_i = 0} x_i + \sum_{i : \alpha_i = 1} (1 - x_i) \ge 1 \qquad (\alpha \in \{0, 1\}^n).$$
Each $I_\alpha \in \mathrm{CT}_n$ has coefficients in $\{-1, 1\}$ and satisfies $\mathrm{Fals}(\{I_\alpha\}) = \{\alpha\}$.

---

## 2. Main Results

**Theorem 1 (Bounded-Coefficient $\mathrm{CP}^k$ and $\mathrm{CP}^2$ Lower Bounds — settling `CCC 2015` Problem 3 and sharpening Theorem 6.6).**
*Let $n \ge 1$, $k \ge 1$, and suppose $\mathrm{CT}_n$ has a (possibly semantic) $\mathrm{CP}^k$ refutation of inequality space $c$. Then $c \ge 2$ and, setting $B := \frac{(2k+1)^{c-1} + 1}{2}$,*
$$\binom{n + B - 1}{B - 1} \cdot (nk + 1)(2nk)^{c - 2} \ge 2^n. \tag{1}$$
*Consequently, uniformly for every $n \ge 2048$ (and indeed every $n \ge 628$ by direct finite verification of (1)), every $k \ge 1$, and every $c \ge 2$,*
$$(2k + 1)^{c - 1} > \frac{n}{2} + 1. \tag{2}$$
*In particular, for all $n \ge 628$:*
1. ***$\mathrm{CP}^2$ space on $\mathrm{CT}_n$ (Problem 3):*** $c > 1 + \log_5\!\left(\frac{n}{2} + 1\right) = \Omega(\log n)$, *double-exponentially improving `CCC 2015` Theorem 6.6's $\Omega(\log\log\log n)$. (Concretely from (1), $\mathrm{CP}^2$ cannot refute $\mathrm{CT}_n$ in space $2$ for $n \ge 11$, space $3$ for $n \ge 59$, space $4$ for $n \ge 249$, space $5$ for $n \ge 1129$, or space $6$ for $n \ge 5419$.)*
2. ***General $\mathrm{CP}^k$ space on $\mathrm{CT}_n$:*** $c > 1 + \frac{\log_2(n/2 + 1)}{\log_2(2k+1)} = \Omega\!\left(\frac{\log n}{\log(2k+1)}\right)$.
3. ***Constant-space coefficient lower bound:*** *For any fixed space $c \ge 2$, every semantic space-$c$ refutation of $\mathrm{CT}_n$ requires max coefficient*
   $$k > \frac{1}{2}\left(\left(\frac{n}{2} + 1\right)^{\frac{1}{c - 1}} - 1\right) = \Omega\!\left(n^{\frac{1}{c - 1}}\right),$$
   *improving `CCC 2015`'s $(\log\log n)^{1/(2c)}$ from double-logarithmic to polynomial in $n$.*

**Corollary 1 (Linear-Size CNFs with Linear-Size Resolution Refutations — sharpening `CCC 2015` Corollary 6.7).**
*For every $m \ge 628$, let $F_m$ be the CNF on $N = 2^m$ variables obtained by combining $\mathrm{CT}_m$ on $x_0, \dots, x_{m-1}$ with $2^m - m$ unit clauses $y_j \ge 1$ on disjoint variables $y_1, \dots, y_{2^m - m}$ (as in `CCC 2015` Corollary 6.7; $2N - \log_2 N$ clauses, linear-size Resolution refutation of size $O(N)$). Then for every $k \ge 1$, every (possibly semantic) $\mathrm{CP}^k$ refutation of $F_m$ requires inequality space*
$$c > 1 + \frac{\log_2(m/2 + 1)}{\log_2(2k + 1)} = \Omega\!\left(\frac{\log\log N}{\log(2k + 1)}\right),$$
*and in particular $\Omega(\log\log N)$ in $\mathrm{CP}^2$, double-exponentially improving `CCC 2015`'s $\Omega(\log\log\log\log N)$. (Padding instead with $m 2^m - m$ unit clauses yields literal formula symbol length $\Theta(N')$ in $N' = m 2^m$ variables with the same $\Omega(\log\log N' / \log(2k+1))$ lower bound.)*

**Theorem 2 (Arbitrary Real Coefficients with $\le b$ Distinct Values per Line — sharpening `CCC 2015` Theorem 6.5).**
*Let $n \ge 1$, $b \ge 1$, and suppose $\mathrm{CT}_n$ has a (possibly semantic) Cutting Planes refutation in inequality space $c$ using lines from $\mathcal{I}_b$ (at most $b$ distinct real coefficients per inequality). Then $c \ge 2$ and*
$$\binom{n + b^{c-1} - 1}{b^{c-1} - 1} \cdot \left(2 \binom{n + b}{b}^b\right)^{c - 1} \ge 2^n. \tag{3}$$
*Consequently, at least one of the following holds:*
$$b^{c - 1} > \frac{n}{4} + 1 \qquad \text{or} \qquad (c - 1)\big(1 + b^2 \log_2(n + 1)\big) > \frac{n}{16}. \tag{4}$$
*In particular (double-exponentially sharpening `CCC 2015` Theorem 6.5's $b^c \ge \sqrt{\log\log n}$):*
- *For any fixed $b \ge 2$, $c > 1 + \log_b(n/4 + 1) = \Omega(\log_b n)$ for all sufficiently large $n$.*
- *For any fixed space $c \in \{2, 3\}$, $b = \Omega\!\left(\sqrt{n / \log n}\right)$; and for any fixed space $c \ge 4$, $b = \Omega\!\left(n^{1/(c-1)}\right)$.*

*(Remark on simultaneous download+erase models: If a blackboard model permits downloading an axiom and erasing an existing line in the same step, replace $c - 1$ by $c$ in Lemma 1 and Theorems 1–2; all asymptotic lower bounds are identical up to an additive shift of $1$ in $c$.)*

---

## 3. Complete Self-Contained Proof

### Lemma 1 (Exact Intermediate-Value Lemma on $\{0, 1\}^n$)
*Let $n \ge 1$, and let $\Pi = (M_0, \dots, M_\ell)$ be a (possibly semantic) Cutting Planes refutation of $\mathrm{CT}_n$ of inequality space $c$ using lines from a family $\mathcal{I}$. Then $c \ge 2$, and for every integer $r \in \{0, 1, \dots, 2^n - 1\}$ there exists a configuration $M \subseteq \mathcal{I}$ with $|M| \le c - 1$ such that $|\mathrm{Fals}(M)| = r$. Consequently, letting*
$$\mathcal{C}(n, \mathcal{I}, m) := \big\{|\mathrm{Fals}(M)| : M \subseteq \mathcal{I},\; |M| \le m,\; |\mathrm{Fals}(M)| < 2^n\big\},$$
*we have $|\mathcal{C}(n, \mathcal{I}, c - 1)| = 2^n$.*

**Proof.**
First, if $c \le 1$, an immediate induction on $j = 0, \dots, \ell$ shows $|\mathrm{Fals}(M_j)| \le 1$: this holds at $j = 0$ ($M_0 = \emptyset$), is preserved by erasure ($\mathrm{Fals}(M_{j+1}) \subseteq \mathrm{Fals}(M_j)$) and semantic inference ($\mathrm{Fals}(M_{j+1}) = \mathrm{Fals}(M_j)$), and at any axiom download $M_{j+1} = M_j \cup \{I_\alpha\}$ with $|M_{j+1}| \le 1$ either $I_\alpha \in M_j$ (no change) or $M_j = \emptyset$ and $|\mathrm{Fals}(\{I_\alpha\})| = 1$. Since $|\mathrm{Fals}(M_\ell)| = 2^n \ge 2$, this is impossible; hence $c \ge 2$.

Now fix any $r \in \{0, 1, \dots, 2^n - 1\}$. Because $|\mathrm{Fals}(M_0)| = 0 \le r < r + 1 \le 2^n = |\mathrm{Fals}(M_\ell)|$, there exists a least index $j \in \{1, \dots, \ell\}$ such that $|\mathrm{Fals}(M_j)| \ge r + 1$. By minimality of $j$,
$$|\mathrm{Fals}(M_{j-1})| \le r < r + 1 \le |\mathrm{Fals}(M_j)|.$$
Since erasure cannot increase $|\mathrm{Fals}|$ and semantic inference leaves $\mathrm{Fals}$ unchanged, the transition $M_{j-1} \to M_j$ must be an axiom download $M_j = M_{j-1} \cup \{I_\alpha\}$ for some $I_\alpha \in \mathrm{CT}_n$ with $I_\alpha \notin M_{j-1}$. Therefore $|M_{j-1}| = |M_j| - 1 \le c - 1$, and because $\mathrm{Fals}(\{I_\alpha\}) = \{\alpha\}$,
$$r + 1 \le |\mathrm{Fals}(M_j)| = |\mathrm{Fals}(M_{j-1}) \cup \{\alpha\}| \le |\mathrm{Fals}(M_{j-1})| + 1 \le r + 1.$$
Hence $|\mathrm{Fals}(M_{j-1})| = r$, with $M_{j-1} \subseteq \mathcal{I}$ and $|M_{j-1}| \le c - 1$. $\blacksquare$

---

### Lemma 2 (Profile-Multiset and Sign-Flip Counting Bound for $\mathrm{CP}^k$)
*Let $n \ge 1$, $k \ge 1$, and $m \ge 1$. Let $\mathcal{I}_{\mathrm{CP}^k}$ be the family of linear inequalities on $n$ variables with integer coefficients in $\{-k, \dots, k\}$ (and arbitrary constant term in $\mathbb{Z}$, or even $\mathbb{R}$). Setting $B := \frac{(2k+1)^m + 1}{2}$,*
$$|\mathcal{C}(n, \mathcal{I}_{\mathrm{CP}^k}, m)| \le \binom{n + B - 1}{B - 1} \cdot (nk + 1) \cdot (2nk)^{m - 1}.$$

**Proof.**
Let $M \subseteq \mathcal{I}_{\mathrm{CP}^k}$ satisfy $|M| \le m$ and $|\mathrm{Fals}(M)| < 2^n$. Replace any real constant term $t$ by $\lceil t \rceil \in \mathbb{Z}$ (which preserves $\mathrm{Fals}$ over $\{0, 1\}^n$ because all coefficients are integers). Remove every tautological inequality $H \in M$ ($\mathrm{Fals}(H) = \emptyset$), which does not change $\mathrm{Fals}(M)$. No remaining inequality $H$ can satisfy $\mathrm{Fals}(H) = \{0, 1\}^n$, as otherwise $|\mathrm{Fals}(M)| = 2^n$. Pad the remaining inequalities with copies of the tautological inequality $0 \ge 0$ (all coefficients $0 \in \{-k, \dots, k\}$, constant term $0$) to form an ordered $m$-tuple $M_{\mathrm{ord}} = (H_1, \dots, H_m)$ with $\mathrm{Fals}(M_{\mathrm{ord}}) = \mathrm{Fals}(M)$, where $H_u : \sum_{i=0}^{n-1} \lambda_{u,i} x_i \ge t_u$.

Define the canonical half-set of column profiles
$$P_{m, k} := \big\{p \in \{-k, \dots, k\}^m : p = \mathbf{0} \text{ or the first nonzero coordinate of } p \text{ is strictly positive}\big\}.$$
The nonzero vectors in $\{-k, \dots, k\}^m$ partition into pairs $\{p, -p\}$ with opposite signs in their first nonzero coordinate, so $|P_{m, k}| = \frac{(2k+1)^m - 1}{2} + 1 = \frac{(2k+1)^m + 1}{2} = B$.

For each variable $i \in \{0, \dots, n-1\}$, let $p_i := (\lambda_{1,i}, \dots, \lambda_{m,i}) \in \{-k, \dots, k\}^m$, and set $\epsilon_i := 1$ if $p_i \notin P_{m, k}$ (i.e., the first nonzero entry of $p_i$ is negative) and $\epsilon_i := 0$ otherwise. Applying the coordinate involution $\sigma : \{0, 1\}^n \to \{0, 1\}^n$ defined by $\sigma(x)_i := x_i \oplus \epsilon_i$ (substituting $x_i = 1 - x'_i$ when $\epsilon_i = 1$) converts each $H_u$ into
$$H'_u : \sum_{i=0}^{n-1} \lambda'_{u, i} x'_i \ge t'_u, \qquad \lambda'_{u,i} := (-1)^{\epsilon_i} \lambda_{u,i} \in \{-k, \dots, k\}, \quad t'_u := t_u - \sum_{i : \epsilon_i = 1} \lambda_{u,i} \in \mathbb{Z}.$$
Because $\sigma$ is a bijection on $\{0, 1\}^n$, $|\mathrm{Fals}(M')| = |\mathrm{Fals}(M)|$ where $M' = (H'_1, \dots, H'_m)$, and every new column profile $p'_i = (\lambda'_{1,i}, \dots, \lambda'_{m,i})$ belongs to $P_{m, k}$.

We now bound the possible values of $(t'_1, \dots, t'_m)$:
- For every $u \in \{1, \dots, m\}$, $-nk \le \sum_{i=0}^{n-1} \lambda'_{u,i} x'_i \le nk$ for all $x' \in \{0, 1\}^n$. If $H_u$ was a padding copy $0 \ge 0$, then $t'_u = 0 \in \{-nk + 1, \dots, nk\}$ (since $nk \ge 1$). Otherwise $H'_u$ is neither tautological nor unsatisfiable over $\{0, 1\}^n$: if $t'_u \le -nk$ then $H'_u$ holds for all $x'$, and if $t'_u \ge nk + 1$ then $H'_u$ fails for all $x'$. Thus $t'_u \in \{-nk + 1, \dots, nk\}$ ($2nk$ choices) for every $u \in \{2, \dots, m\}$.
- For $u = 1$, every $p'_i \in P_{m, k}$ has first coordinate $\lambda'_{1, i} \in \{0, 1, \dots, k\}$ (if $\lambda_{1, i} = 0$ then $\lambda'_{1, i} = 0$; if $\lambda_{1, i} > 0$ then $\epsilon_i = 0$ and $\lambda'_{1, i} = \lambda_{1, i}$; if $\lambda_{1, i} < 0$ then $\epsilon_i = 1$ and $\lambda'_{1, i} = -\lambda_{1, i}$). Hence $0 \le \sum_{i=0}^{n-1} \lambda'_{1,i} x'_i \le nk$ for all $x' \in \{0, 1\}^n$. If $H_1$ was padding $0 \ge 0$ then $t'_1 = 0$; otherwise $H'_1$ is neither tautological nor unsatisfiable, forcing $1 \le t'_1 \le nk$. In all cases, $t'_1 \in \{0, 1, \dots, nk\}$ ($nk + 1$ choices).

Finally, if two normalized tuples $M', M''$ have the same unordered multiset of column profiles $\{p'_0, \dots, p'_{n-1}\} = \{p''_0, \dots, p''_{n-1}\}$ (i.e., the same frequency vector $(n_p)_{p \in P_{m,k}} \in \mathbb{Z}_{\ge 0}^B$ with $\sum_{p \in P_{m,k}} n_p = n$) and the same constant-term tuple $(t'_1, \dots, t'_m) = (t''_1, \dots, t''_m)$, then there exists a permutation $\pi \in S_n$ such that $p''_{\pi(i)} = p'_i$ for all $i$. Then $x \mapsto (x_{\pi^{-1}(0)}, \dots, x_{\pi^{-1}(n-1)})$ is a bijection between $\mathrm{Fals}(M')$ and $\mathrm{Fals}(M'')$, so $|\mathrm{Fals}(M')| = |\mathrm{Fals}(M'')|$.

By stars-and-bars, there are $\binom{n + B - 1}{B - 1}$ choices for $(n_p)_{p \in P_{m, k}}$, at most $nk + 1$ choices for $t'_1$, and at most $(2nk)^{m - 1}$ choices for $(t'_2, \dots, t'_m)$. Therefore $|\mathcal{C}(n, \mathcal{I}_{\mathrm{CP}^k}, m)| \le \binom{n + B - 1}{B - 1}(nk + 1)(2nk)^{m - 1}$. $\blacksquare$

---

### Lemma 3 (Elementary Binomial Bound)
*For all integers $n \ge 1$ and $B \ge 1$ satisfying $4(B - 1) \le n$,*
$$\binom{n + B - 1}{B - 1} < \left(\frac{4}{5}\right)^{n/4} \cdot 2^n.$$

**Proof.**
By the binomial theorem applied to $(1 + \tfrac{1}{4})^{n + B - 1}$, retaining only the $(B - 1)$-th term gives
$$\binom{n + B - 1}{B - 1} \left(\frac{1}{4}\right)^{B - 1} \le \left(\frac{5}{4}\right)^{n + B - 1}.$$
Multiplying both sides by $4^{B - 1}$ and using $B - 1 \le n/4$ yields
$$\binom{n + B - 1}{B - 1} \le \left(\frac{5}{4}\right)^n 5^{B - 1} \le \left(\frac{5}{4}\right)^n 5^{n/4} = \left(\frac{5^5}{4^4}\right)^{n/4} = \left(\frac{3125}{4096}\right)^{n/4} \cdot 2^n < \left(\frac{4}{5}\right)^{n/4} \cdot 2^n,$$
where the final strict inequality holds because $5 \cdot 3125 = 15625 < 16384 = 4 \cdot 4096$ and $n/4 > 0$. $\blacksquare$

---

### Proof of Theorem 1 and Corollary 1

**Proof of Theorem 1.**
Combining Lemma 1 and Lemma 2 with $m = c - 1 \ge 1$ immediately yields (1).

Now let $n \ge 2048$, $k \ge 1$, $c \ge 2$, and suppose for contradiction that $(2k + 1)^{c - 1} \le \frac{n}{2} + 1$. Then $B = \frac{(2k+1)^{c-1} + 1}{2}$ satisfies $4(B - 1) = 2(2k + 1)^{c - 1} - 2 \le n$. Applying Lemma 3 to (1) and cancelling $2^n$ gives
$$\left(\frac{5}{4}\right)^{n/4} < (nk + 1)(2nk)^{c - 2}. \tag{5}$$
For the left-hand side of (5), since $(5/4)^4 = \frac{625}{256} > 2$, we have $(5/4)^{n/4} > 2^{n/16}$.
For the right-hand side of (5), because $n \ge 2048$ and $k \ge 1$, we have $nk + 1 \le 2nk$ and $\frac{n}{2} + 1 < n$, so
$$(nk + 1)(2nk)^{c - 2} \le (2nk)^{c - 1} = n^{c - 1}(2k)^{c - 1} < n^{c - 1}(2k + 1)^{c - 1} \le n^{c - 1}\!\left(\frac{n}{2} + 1\right) < n^c.$$
Moreover, $3^{c - 1} \le (2k + 1)^{c - 1} \le \frac{n}{2} + 1 < n$, so $c - 1 < \log_3 n = \frac{\log_2 n}{\log_2 3}$. Because $3^2 = 9 > 8 = 2^3$, we have $\log_2 3 > \frac{3}{2}$ and hence $\frac{1}{\log_2 3} < \frac{2}{3}$. Since $n \ge 2048 \ge 8$ (so $\log_2 n \ge 3$),
$$c < \frac{2}{3}\log_2 n + 1 \le \log_2 n,$$
which yields $(nk + 1)(2nk)^{c - 2} < n^{\log_2 n} = 2^{(\log_2 n)^2}$. Comparing with the lower bound $2^{n/16}$ gives
$$n < 16(\log_2 n)^2.$$
Set $t := \log_2 n \ge 11$ (as $n \ge 2048 = 2^{11}$) and $g(t) := t - 4 - 2\log_2 t$. At $t = 11$, $2^{11 - 4} = 128 > 121 = 11^2$, so $g(11) > 0$. Since $e = \sum_{j=0}^\infty \frac{1}{j!} \le 2 + \sum_{j=2}^\infty 2^{-(j-1)} = 3 < 4 = 2^2$, we have $\ln 2 > \frac{1}{2}$, and therefore for all $t \ge 11$:
$$g'(t) = 1 - \frac{2}{t \ln 2} > 1 - \frac{2}{11 \cdot (1/2)} = \frac{7}{11} > 0.$$
Hence $g(t) > 0$ for all $t \ge 11$, i.e. $2^{t - 4} > t^2$, equivalently $n > 16(\log_2 n)^2$, contradicting $n < 16(\log_2 n)^2$. Thus (2) holds for all $n \ge 2048$.

For the finite range $628 \le n \le 2047$, `verify.py` (Suite 3) checks in exact integer arithmetic that $4^n \cdot \big((nk + 1)(2nk)^{c - 2}\big)^4 < 5^n$ holds for every $(n, c, k)$ with $628 \le n \le 2047$, $c \ge 2$, $k \ge 1$, and $2(2k + 1)^{c - 1} - 2 \le n$, refuting (5) and hence establishing (2) for all $n \ge 628$. Consequences (1)–(3) follow directly by solving $(2k + 1)^{c - 1} > \frac{n}{2} + 1$ for $c$ and $k$.

For the concrete small-space impossibility thresholds $n \ge n_{\min}$ quoted in (1), let $A(n) := \binom{n + B - 1}{B - 1}(nk + 1)(2nk)^{c - 2}$. For fixed $k \ge 1$ and $c \ge 2$ (so $B \ge 2$), the ratio
$$\frac{A(n + 1) / 2^{n + 1}}{A(n) / 2^n} = \frac{1}{2}\!\left(1 + \frac{B - 1}{n + 1}\right)\!\left(1 + \frac{k}{nk + 1}\right)\!\left(1 + \frac{1}{n}\right)^{c - 2}$$
is strictly decreasing in $n \ge 1$. Hence whenever $A(n_{\min}) < 2^{n_{\min}}$ and $A(n_{\min} + 1) < 2 A(n_{\min})$ (verified in exact integer arithmetic by `verify.py` Suite 4), $A(n) / 2^n$ is strictly decreasing for all $n \ge n_{\min}$, so (1) fails for every $n \ge n_{\min}$. $\blacksquare$

**Proof of Corollary 1.**
Let $\Pi = (M_0, \dots, M_\ell)$ be any (possibly semantic) $\mathrm{CP}^k$ refutation of $F_m = \mathrm{CT}_m \cup \{y_1 \ge 1, \dots, y_{2^m - m} \ge 1\}$ in space $c$. Let $\rho$ be the partial restriction substituting $y_j \mapsto 1$ for every $j \in \{1, \dots, 2^m - m\}$: each inequality $J : \sum_{i=0}^{m-1} \lambda_i x_i + \sum_j \mu_j y_j \ge t$ maps to $\rho(J) : \sum_{i=0}^{m-1} \lambda_i x_i \ge t - \sum_j \mu_j$, preserving every coefficient $\lambda_i \in \{-k, \dots, k\}$. Set $M'_r := \{\rho(J) : J \in M_r\}$ for $0 \le r \le \ell$. Then $M'_0 = \emptyset$, $\mathrm{Fals}_{\{0,1\}^m}(M'_\ell) = \{0, 1\}^m$ (since $(\alpha, \mathbf{1}) \in \mathrm{Fals}(M_\ell)$ for every $\alpha \in \{0, 1\}^m$), and $|M'_r| \le |M_r| \le c$. Every transition $M_r \to M_{r+1}$ either stutters ($M'_{r+1} = M'_r$) or maps to a valid semantic $\mathrm{CP}^k$ step on $\mathrm{CT}_m$: erasures map to $M'_{r+1} \subset M'_r$; semantic inferences $M_r \models J$ over $\{0, 1\}^N$ restrict on $\{(\alpha, \mathbf{1}) : \alpha \in \{0,1\}^m\}$ to $M'_r \models \rho(J)$ over $\{0, 1\}^m$; downloads of $I_\alpha \in \mathrm{CT}_m$ map to $I_\alpha$; and downloads of $y_j \ge 1$ map to the tautology $0 \ge 0$ (a valid semantic inference). Discarding stuttering steps where $M'_{r+1} = M'_r$ yields a valid semantic $\mathrm{CP}^k$ refutation of $\mathrm{CT}_m$ in space $\le c$. Applying Theorem 1 to $\mathrm{CT}_m$ ($m = \log_2 N \ge 628$) yields $c > 1 + \frac{\log_2(m/2 + 1)}{\log_2(2k+1)} = \Omega(\log\log N / \log(2k+1))$. (The same argument applies verbatim when $m 2^m - m$ unit clauses are added so that both variable count and symbol length are $\Theta(N')$ with $m = \Theta(\log N')$.) $\blacksquare$

---

### Lemma 4 (Self-Contained Schläfli–Cover Halfspace Count on Any Finite Set)
*Let $b \ge 1$, and let $X \subset \mathbb{R}^b$ be any finite set of size $M := |X| \ge 1$. Then the number of distinct Boolean functions $f : X \to \{0, 1\}$ of the form $f(z) = \mathbf{1}[\langle \lambda, z \rangle \ge t]$ (as $\lambda$ ranges over $\mathbb{R}^b$ and $t$ over $\mathbb{R}$) is at most*
$$R(M, b + 1) := 2 \sum_{i=0}^{b} \binom{M - 1}{i} \le 2 M^b.$$

**Proof.**
*Step 1 (Strict $\varepsilon$-perturbation from $\ge$ to $>$).* Given any $\lambda \in \mathbb{R}^b$ and $t \in \mathbb{R}$, let $X_- := \{z \in X : \langle \lambda, z \rangle < t\}$. If $X_- = \emptyset$, put $t' := \min_{z \in X} \langle \lambda, z \rangle - 1$; otherwise put $\varepsilon := \frac{1}{2} \min_{z \in X_-} (t - \langle \lambda, z \rangle) > 0$ and $t' := t - \varepsilon$. Then for every $z \in X$:
- if $\langle \lambda, z \rangle \ge t$, then $\langle \lambda, z \rangle > t'$ (so $\langle (\lambda, t'), (z, -1) \rangle > 0$);
- if $\langle \lambda, z \rangle < t$, then $t - \langle \lambda, z \rangle \ge 2\varepsilon > \varepsilon$, so $\langle \lambda, z \rangle < t'$ (so $\langle (\lambda, t'), (z, -1) \rangle < 0$).

Thus every function $f(z) = \mathbf{1}[\langle \lambda, z \rangle \ge t]$ is realized by some vector $v = (\lambda, t') \in \mathbb{R}^{b+1} \setminus \bigcup_{z \in X} H_z$, where $H_z := \{v \in \mathbb{R}^{b+1} : \langle v, (z, -1) \rangle = 0\}$ is a central hyperplane through the origin in $\mathbb{R}^{b+1}$ (since $(z, -1) \neq \mathbf{0}$). If $v_1, v_2$ belong to the same connected component of $\mathbb{R}^{b+1} \setminus \bigcup_{z \in X} H_z$, then for every $z \in X$ the continuous non-vanishing map $v \mapsto \langle v, (z, -1) \rangle$ has constant sign on that connected component, so $v_1$ and $v_2$ induce the same Boolean function on $X$. Hence the number of realizable functions is at most the number of connected components of $\mathbb{R}^{b+1} \setminus \bigcup_{z \in X} H_z$.

*Step 2 (Schläfli upper bound on central hyperplane arrangements).* We prove by induction on $M + d$ that for all integers $M \ge 1$ and $d \ge 1$, any arrangement of $M$ central hyperplanes $H_1, \dots, H_M$ in $\mathbb{R}^d$ divides $\mathbb{R}^d \setminus \bigcup_{j=1}^M H_j$ into at most $R(M, d) := 2 \sum_{i=0}^{d-1} \binom{M - 1}{i}$ connected components (with $\binom{a}{i} = 0$ for $i > a$):
- *Base cases:* For $d = 1$, every central hyperplane in $\mathbb{R}^1$ is $\{0\}$, leaving $2 = 2\binom{M-1}{0} = R(M, 1)$ open rays. For $M = 1$ and any $d \ge 1$, a single hyperplane leaves $2 = 2\binom{0}{0} = R(1, d)$ open halfspaces.
- *Inductive step ($M \ge 2, d \ge 2$):* Let $\mathcal{U}$ be the set of connected components of $\mathbb{R}^d \setminus \bigcup_{j=1}^{M-1} H_j$; by the induction hypothesis $|\mathcal{U}| \le R(M - 1, d)$. Each $U \in \mathcal{U}$ is a non-empty open convex cone (an intersection of $M - 1$ open halfspaces). Writing $H_M = \{x \in \mathbb{R}^d : \langle a_M, x \rangle = 0\}$ ($a_M \neq \mathbf{0}$), the set $U \setminus H_M$ is the disjoint union of the two open convex (hence connected) sets $U \cap \{\langle a_M, x \rangle > 0\}$ and $U \cap \{\langle a_M, x \rangle < 0\}$. If $U \cap H_M \neq \emptyset$, openness of $U$ guarantees both pieces are non-empty, so $U \setminus H_M$ has $2$ connected components; if $U \cap H_M = \emptyset$, $U \setminus H_M = U$ remains $1$ connected component. Thus the total number of components after adding $H_M$ is $|\mathcal{U}| + |\{U \in \mathcal{U} : U \cap H_M \neq \emptyset\}|$.
  - If $H_M = H_{j_0}$ for some $j_0 < M$, then no $U \in \mathcal{U}$ intersects $H_M$, adding $0 \le R(M - 1, d - 1)$ components.
  - Otherwise, for every $j < M$, $H_j \neq H_M$ implies $H'_j := H_j \cap H_M$ has dimension $d - 2$, hence is a central hyperplane inside the $(d - 1)$-dimensional Euclidean space $H_M \cong \mathbb{R}^{d-1}$. For each $U \in \mathcal{U}$ with $U \cap H_M \neq \emptyset$, $U \cap H_M$ is a non-empty open convex (hence connected) subset of $H_M \setminus \bigcup_{j=1}^{M-1} H'_j$ (in fact, a distinct connected component, determined by the same sign vector over $H_1, \dots, H_{M-1}$), and distinct $U_1 \neq U_2 \in \mathcal{U}$ yield disjoint connected components $U_1 \cap H_M$ and $U_2 \cap H_M$. By the induction hypothesis in $H_M \cong \mathbb{R}^{d-1}$, there are at most $R(M - 1, d - 1)$ such components.

  Hence, by Pascal's identity $\binom{M-2}{i} + \binom{M-2}{i-1} = \binom{M-1}{i}$,
  $$|\mathcal{U}| + |\{U \in \mathcal{U} : U \cap H_M \neq \emptyset\}| \le R(M-1, d) + R(M-1, d-1) = 2\sum_{i=0}^{d-1}\binom{M-1}{i} = R(M, d).$$

*Step 3 (Elementary bound $R(M, b + 1) \le 2 M^b$).* For every $0 \le i \le b$ and $M \ge 1$, $\binom{M-1}{i} \le (M-1)^i \le \binom{b}{i}(M-1)^i$ (with $0^0 := 1$, since $\binom{b}{i} \ge 1$). Summing over $i = 0, \dots, b$ via the binomial theorem gives
$$R(M, b + 1) = 2 \sum_{i=0}^{b} \binom{M - 1}{i} \le 2 \sum_{i=0}^{b} \binom{b}{i} (M - 1)^i = 2 M^b. \qquad \blacksquare$$

---

### Proof of Theorem 2

**Proof.**
By Lemma 1, $c \ge 2$ and $|\mathcal{C}(n, \mathcal{I}_b, m)| = 2^n$ where $m := c - 1 \ge 1$. Let $M \subseteq \mathcal{I}_b$ satisfy $|M| \le m$ and $|\mathrm{Fals}(M)| < 2^n$. Pad $M$ with copies of $0 \ge 0 \in \mathcal{I}_b$ to form an ordered $m$-tuple $(H_1, \dots, H_m)$ with the same falsified set.

For each line $u \in \{1, \dots, m\}$, choose real numbers $\lambda_{u, 1}, \dots, \lambda_{u, b} \in \mathbb{R}$ containing all coefficients of $H_u$ and a map $\tau_u : \{0, \dots, n-1\} \to \{1, \dots, b\}$ such that the coefficient of $x_i$ in $H_u$ equals $\lambda_{u, \tau_u(i)}$. Define the joint block-type map $\tau(i) := (\tau_1(i), \dots, \tau_m(i)) \in \{1, \dots, b\}^m$. Let $B := b^m$, and for each $\gamma \in \{1, \dots, b\}^m$ let $C_\gamma := \{i : \tau(i) = \gamma\}$ and $n_\gamma := |C_\gamma|$, so $\sum_\gamma n_\gamma = n$.

For any assignment $x \in \{0, 1\}^n$, set $y_\gamma(x) := \sum_{i \in C_\gamma} x_i \in \{0, \dots, n_\gamma\}$. The number of assignments $x \in \{0, 1\}^n$ having a given vector $y = (y_\gamma)$ is $\prod_\gamma \binom{n_\gamma}{y_\gamma}$, depending only on $(n_\gamma)$. For each line $u \in \{1, \dots, m\}$ and each $r \in \{1, \dots, b\}$, define the aggregated block sum
$$z_{u, r}(y) := \sum_{\gamma \in [b]^m : \gamma_u = r} y_\gamma.$$
Since every variable $i$ lies in exactly one block $\gamma$ and $\gamma_u \in \{1, \dots, b\}$, the vector $z_u(y) := (z_{u, 1}(y), \dots, z_{u, b}(y))$ belongs to the integer simplex
$$\Delta_{n, b} := \big\{z \in \mathbb{Z}_{\ge 0}^b : z_1 + \dots + z_b \le n\big\},$$
whose cardinality is $M := |\Delta_{n, b}| = \binom{n + b}{b}$ (by stars-and-bars, adding the slack coordinate $z_0 := n - \sum_{r=1}^b z_r \ge 0$). Moreover, $x$ satisfies $H_u$ if and only if
$$f_u\big(z_u(y(x))\big) = 1, \qquad \text{where } f_u(z) := \mathbf{1}\!\left[\sum_{r=1}^b \lambda_{u, r} z_r \ge t_u\right] \text{ on } \Delta_{n, b}.$$
Hence $|\mathrm{Fals}(M)|$ is completely determined by the block-size vector $(n_\gamma)_{\gamma \in [b]^m}$ and the $m$-tuple of linear threshold functions $(f_1, \dots, f_m)$ on $\Delta_{n, b}$.

There are $\binom{n + B - 1}{B - 1}$ choices for $(n_\gamma)$, and by Lemma 4 there are at most $2 M^b = 2 \binom{n + b}{b}^b$ choices for each $f_u$. Multiplying across all $m = c - 1$ lines gives
$$2^n = |\mathcal{C}(n, \mathcal{I}_b, c - 1)| \le \binom{n + b^{c-1} - 1}{b^{c-1} - 1} \cdot \left(2 \binom{n + b}{b}^b\right)^{c - 1},$$
proving (3).

To deduce (4), observe first that $\binom{n + b}{b} = \prod_{j=1}^b \frac{n + j}{j} \le (n + 1)^b$ because $\frac{n + j}{j} = \frac{n}{j} + 1 \le n + 1$ for every $j \ge 1$. Suppose both inequalities in (4) fail:
1. $b^{c - 1} \le \frac{n}{4} + 1$, so $4(b^{c - 1} - 1) \le n$, and Lemma 3 yields $\binom{n + b^{c-1} - 1}{b^{c-1} - 1} < (4/5)^{n/4} \cdot 2^n$;
2. $(c - 1)(1 + b^2 \log_2(n + 1)) \le \frac{n}{16}$, so using $(5/4)^4 = 625/256 > 2$,
   $$\left(2 \binom{n + b}{b}^b\right)^{c - 1} \le \left(2(n + 1)^{b^2}\right)^{c - 1} = 2^{(c - 1)(1 + b^2 \log_2(n + 1))} \le 2^{n/16} < \left(\frac{5}{4}\right)^{n/4}.$$
Multiplying these two bounds gives $\binom{n + b^{c-1} - 1}{b^{c-1} - 1} \cdot \left(2 \binom{n + b}{b}^b\right)^{c - 1} < 2^n$, contradicting (3). Thus (4) must hold.

Finally, the asymptotic consequences follow immediately from (4):
- For fixed $b \ge 2$, if $c \le 1 + \log_b(n/4 + 1)$ then the second inequality of (4) requires $\log_b(n/4 + 1) \cdot (1 + b^2 \log_2(n + 1)) > n / 16$, which fails for all sufficiently large $n$; hence $c > 1 + \log_b(n/4 + 1) = \Omega(\log_b n)$.
- For fixed $c \in \{2, 3\}$, the first inequality of (4) gives $b > (n/4 + 1)^{1/(c-1)} \ge \sqrt{n/4}$, while the second gives $b > \sqrt{\frac{n / (16(c-1)) - 1}{\log_2(n+1)}} = \Omega(\sqrt{n / \log n})$; thus $b = \Omega(\sqrt{n / \log n})$.
- For fixed $c \ge 4$, the first inequality gives $b > (n/4 + 1)^{1/(c-1)} = \Omega(n^{1/(c-1)})$ and the second gives $b = \Omega(\sqrt{n / \log n}) \gg n^{1/(c-1)}$; thus $b = \Omega(n^{1/(c-1)})$. $\blacksquare$
