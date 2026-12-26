# Counterexample & Upper-Bound Resolution: $m^{\Omega(n)}$ Determinization Blow-Up Fails for Linear-Size Alphabets

**Answer: NO ($m^{\Omega(n)}$ is disproved for linear-size alphabets $|\Sigma| = O(m + n)$).** For complete integral $\lambda$-NDAs ($\lambda \in \mathbb{N}_{\ge 2}$) with $n$ states, maximal scaled weight difference $m$, and alphabet size $|\Sigma| = O(m + n)$, the $m^{\Omega(n)} = 2^{\Omega(n \log m)}$ lower bound of the rich-alphabet regime ($|\Sigma| = O(m^n)$) does **not** hold across all regimes of $(m, n)$:

1. **General Suffix-Determined Upper Bound (Theorem 1):** For *every* complete $\lambda$-NDA with integral $\lambda \ge 2$, $n \ge 1$ states, rational weights with least common denominator $d$ and maximal difference $T$ ($m = d T \ge 1$), and *any* alphabet $\Sigma$ ($|\Sigma| \ge 1$), Boker–Henzinger's determinization automaton $\mathcal{D}$ (§3.1, p. 8) — and hence the minimal equivalent complete $\lambda$-DDA over both finite and infinite words — has at most
   $$\sum_{t=0}^{r-1} |\Sigma|^t \;+\; |\Sigma|^r \cdot n\bigl((n+1)^n - n^n\bigr) \;<\; \sum_{t=0}^{r-1} |\Sigma|^t \;+\; |\Sigma|^r \cdot n(n+1)^n$$
   states, where $r := \lceil \log_\lambda(2m) \rceil$.
2. **Refutation of $m^{\Omega(n)}$ for $|\Sigma| = O(m + n)$ (Corollary 2):** Combining Theorem 1 with Lemma 3.2 ($(\lceil 2m/\lambda\rceil + 1)^n - \lceil 2m/\lambda\rceil^n < (m + 1)^n$), for any constant $c \ge 1$ and any $|\Sigma| \le c(m + n)$, the worst-case minimal DDA state count $f_c(n, m, \lambda)$ satisfies
   $$\log_2 f_c(n, m, \lambda) = O\!\Bigl(\min\bigl(n \log(2 + m/\lambda),\; n \log n + \log_\lambda(2m)\log(m + n)\bigr)\Bigr).$$
   In particular, throughout the intermediate regime $n^{\omega(1)} \le m \le \lambda^{o(n)}$, we have
   $$f_c(n, m, \lambda) = 2^{o(n \log m)} = m^{o(n)},$$
   with $f_c(n, m, \lambda) = 2^{O(n \log n)}$ whenever $\log_\lambda(m)\log_2 m = O(n \log n)$ (for example, $\lambda = 2$ and $m = 2^{\lceil \sqrt{n} \rceil}$, where $m^n = 2^{n^{3/2} + O(n)}$ while Theorem 1 gives $2^{O(n \log n)}$).
   Even at $m = \lambda^{\alpha n}$ with fixed $\lambda \ge 2$ and fixed $\alpha \in (0, 1)$, Theorem 1 yields $2^{(\alpha^2 + o(1)) n^2 \log_2 \lambda} = m^{(\alpha + o(1)) n}$, strictly below $m^n = 2^{(\alpha + o(1)) n^2 \log_2 \lambda}$. For fixed $|\Sigma| \ge 2$ and fixed $n$, Theorem 1 yields $O(m^{\log_\lambda |\Sigma|})$ (polynomial in $m$, rather than $m^n$); for unary $|\Sigma| = 1$, it yields $O(\log_\lambda m)$.
3. **Matching Lower Bounds Across Regimes (Theorem 3):** Using linear-size alphabets $|\Sigma| \le m + n$, we establish
   $$\log_2 f_1(n, m, \lambda) = \Omega\!\Bigl(n + \min\bigl(n \log m,\; \log_\lambda(m)\log m\bigr)\Bigr)$$
   for all $\lambda \ge 2$, $n \ge 4$, and $m \ge 2\lambda^2$ (plus $\log_2 f_c(n, m, \lambda) = \Theta(n)$ for all $1 \le m \le 2\lambda$, and hence the asymptotic bound holds for all $m \ge 1$ whenever $\lambda$ is fixed) — combining Boker–Henzinger Proposition 3.5 ($m \ge 1$), a self-contained $3$-state base-$\lambda$ counter $\mathcal{C}_{\lambda, k}$ ($2\lambda^2 \le m < 2\lambda^4$, replacing Boker–Henzinger Theorem 3.7 which omits an outer factor of $\lambda$ in its gap update), a $1$-bit clamping shift register ($2^{n-2}$ states for $m \ge \lambda^2 + 1$, $|\Sigma| = n$), and a $K$-ary shift-register family $\mathcal{B}_{\lambda, K, l}$ ($K^{n-3}$ states for $m \ge (\lambda^l + 1)K - 1$, $|\Sigma| = K + n - 3 < m + n$). Together, Theorems 1 and 3 pin down $\log_2 f_c(n, m, \lambda)$ up to constant factors in every regime with $m \ge 2\lambda^2$, $m \le 2\lambda$, or fixed $\lambda$, except the narrow window where $n \le m$ and $\log_\lambda(m)\log_2 m < n \log_2 n$ (for $\lambda = 2$, $n \le m < 2^{\sqrt{n \log_2 n}}$), where the lower bound is $\Omega(n + \log_\lambda(m)\log_2 m)$ and the upper bound is $O(n \log_2 n)$.

This resolves the $m^{\Omega(n)}$ question arising from U. Boker and T. A. Henzinger, *Exact and Approximate Determinization of Discounted-Sum Automata*, *Logical Methods in Computer Science* **10**(1:10), 2014, pp. 1–33 (`doi:10.2168/LMCS-10(1:10)2014`, `arXiv:1401.3957v2`), §3.3, p. 14:

> "The exponential dependency on the number of states ($n$) and on the weight description ($\log m$), as discussed above, provides a lower bound of $2^{\max(n, \log m)}$. For showing that the construction depends on $2^{n \log m} = m^n$, we use a rich alphabet of size in $O(m^n)$. For an alphabet of size linear in $m$ and $n$, the exact unavoidable state blow-up is left as an open problem."

---

## 1. Preliminaries (Following Boker–Henzinger, §3.1–§3.2)

Let $\mathcal{A} = \langle \Sigma, Q, q_{\mathrm{in}}, \delta, \gamma, \lambda \rangle$ be a complete $\lambda$-NDA with $Q = \{q_1, \dots, q_n\}$ ($q_{\mathrm{in}} = q_1$), integral discount factor $\lambda \in \mathbb{N}_{\ge 2}$, finite nonempty alphabet $\Sigma$, and rational transition weights $\gamma : \delta \to \mathbb{Q}$ (extended by $\gamma(\langle q_j, \sigma, q_h\rangle) = \infty$ for transitions absent from $\delta$). Let $d \in \mathbb{N}_{\ge 1}$ be the least common denominator of all weights in $\mathrm{range}(\gamma)$, let $T = \max\{|x - y| \mid x, y \in \mathrm{range}(\gamma)\}$, and let $m = d T$. Assume $m \ge 1$ (if $m = 0$, all weights are equal and $\mathcal{A}$ is equivalent to a $1$-state complete $\lambda$-DDA).

Following Lemma 3.4 (pp. 10–11), for each finite word $w \in \Sigma^*$ and state $q_h \in Q$:
- $\mathrm{cost}(q_h, \varepsilon) = 0$ if $h = 1$ and $\infty$ otherwise;
- $\mathrm{cost}(q_h, w\sigma) = \min_{1 \le j \le n} \bigl(\mathrm{cost}(q_j, w) + \gamma(\langle q_j, \sigma, q_h\rangle)/\lambda^{|w|}\bigr)$;
- $\mathcal{A}(w) = \min_{1 \le h \le n} \mathrm{cost}(q_h, w)$, and $\mathrm{gap}(q_h, w) = \lambda^{|w|}\bigl(\mathrm{cost}(q_h, w) - \mathcal{A}(w)\bigr)$.

Let $\mathcal{D} = \langle \Sigma, Q', q'_{\mathrm{in}}, \delta', \gamma', \lambda \rangle$ be the equivalent complete $\lambda$-DDA constructed in §3.1 (p. 8), where each reachable state $q'_w = \langle g_1, \dots, g_n\rangle \in Q'$ satisfies, by Lemma 3.4(ii),

$$g_h = \begin{cases} \mathrm{gap}(q_h, w) & \text{if } \mathrm{gap}(q_h, w) < 2T, \\ \infty & \text{otherwise.} \end{cases}$$

By Lemmas 3.3 and 3.4 (pp. 9–11), $\mathcal{D}$ is equivalent to $\mathcal{A}$ over both finite and infinite words.

---

## 2. Theorem 1: Suffix-Determined Upper Bound

**Theorem 1.** *Let $\mathcal{A}$ be a complete $\lambda$-NDA with integral $\lambda \ge 2$, $n = |Q| \ge 1$, $m = d T \ge 1$, and alphabet $\Sigma$ ($|\Sigma| \ge 1$). Set $r := \lceil \log_\lambda(2m) \rceil$ (the least integer $r \ge 1$ with $\lambda^r \ge 2m$). Then the determinization automaton $\mathcal{D}$ of §3.1 — and hence the minimal complete $\lambda$-DDA equivalent to $\mathcal{A}$ over finite or infinite words — has at most*

$$|Q'| \;\le\; \sum_{t=0}^{r-1} |\Sigma|^t \;+\; |\Sigma|^r \cdot n\bigl((n+1)^n - n^n\bigr)$$

*states.*

*Proof.* Define integer-scaled weights $\tilde{\gamma}(q_j, \sigma, q_h) := d \cdot \gamma(\langle q_j, \sigma, q_h\rangle) \in \mathbb{Z} \cup \{\infty\}$, and integer-scaled prefix costs $\widetilde{K}(q_h, w) := d \cdot \lambda^{|w|} \mathrm{cost}(q_h, w) \in \mathbb{Z} \cup \{\infty\}$. By the recurrence for $\mathrm{cost}$,
- $\widetilde{K}(q_1, \varepsilon) = 0$ and $\widetilde{K}(q_h, \varepsilon) = \infty$ for $h \ge 2$;
- $\widetilde{K}(q_h, w\sigma) = \lambda \cdot \min_{1 \le j \le n}\bigl(\widetilde{K}(q_j, w) + \tilde{\gamma}(q_j, \sigma, q_h)\bigr)$.

Note that $\widetilde{K}(q_h, w) \in \mathbb{Z} \cup \{\infty\}$ for all $w \in \Sigma^*$, and by Lemma 3.4(ii), for every $h \in \{1, \dots, n\}$,

$$d \cdot g_h = \widetilde{K}(q_h, w) - \min_{1 \le h' \le n} \widetilde{K}(q_{h'}, w) \quad\text{whenever this integer lies in } \{0, 1, \dots, 2m - 1\},$$

and $g_h = \infty$ otherwise.

Now define suffix transition costs $\widetilde{C}(q_j, v, q_h) \in \mathbb{Z} \cup \{\infty\}$ for $v \in \Sigma^*$ by induction on $|v|$:
- $\widetilde{C}(q_j, \varepsilon, q_h) = 0$ if $j = h$ and $\infty$ otherwise;
- $\widetilde{C}(q_j, v\sigma, q_h) = \lambda \cdot \min_{1 \le \ell \le n}\bigl(\widetilde{C}(q_j, v, q_\ell) + \tilde{\gamma}(q_\ell, \sigma, q_h)\bigr)$.

Note that $\widetilde{C}(q_j, v, q_h)$ depends **only** on $(q_j, v, q_h)$ and not on any prefix $u$. An immediate induction on $|v|$ (using distributivity of addition and multiplication by $\lambda > 0$ over $\min$) gives, for all $u, v \in \Sigma^*$ and all $1 \le h \le n$,

$$\widetilde{K}(q_h, uv) = \min_{1 \le j \le n}\bigl(\lambda^{|v|} \widetilde{K}(q_j, u) + \widetilde{C}(q_j, v, q_h)\bigr). \tag{1}$$

Every reachable state of $\mathcal{D}$ equals $q'_w$ for some word $w \in \Sigma^*$.
- **Short words ($|w| < r$):** There are at most $\sum_{t=0}^{r-1} |\Sigma|^t$ such words, hence at most $\sum_{t=0}^{r-1} |\Sigma|^t$ distinct states $q'_w$.
- **Long words ($|w| \ge r$):** Factor $w = uv$ with $u \in \Sigma^*$ and $v \in \Sigma^r$. Since $\mathcal{A}$ is complete, $\widetilde{K}(q_{h'}, w) < \infty$ for at least one $h'$. Pick $h^* \in \{1, \dots, n\}$ minimizing $\widetilde{K}(q_{h'}, w)$, and pick $j^* \in \{1, \dots, n\}$ attaining the minimum in (1) for $h^*$ (so $\widetilde{K}(q_{j^*}, u) < \infty$ and $\widetilde{C}(q_{j^*}, v, q_{h^*}) < \infty$). We claim that

  $$\widetilde{C}(q_{j^*}, v, q_{h^*}) = \min_{1 \le h' \le n} \widetilde{C}(q_{j^*}, v, q_{h'}) =: \widetilde{C}_{\min}(q_{j^*}, v).$$

  Indeed, if some $h'$ satisfied $\widetilde{C}(q_{j^*}, v, q_{h'}) < \widetilde{C}(q_{j^*}, v, q_{h^*})$, then (1) would give $\widetilde{K}(q_{h'}, w) \le \lambda^r \widetilde{K}(q_{j^*}, u) + \widetilde{C}(q_{j^*}, v, q_{h'}) < \widetilde{K}(q_{h^*}, w)$, contradicting the minimality of $h^*$.

  For each $h \in \{1, \dots, n\}$, define $j_h \in \{1, \dots, n, \bot\}$ by:
  - if $g_h = \infty$, set $j_h := \bot$;
  - if $g_h < \infty$, set $j_h := j^*$ when $h = h^*$, and otherwise choose any $j_h \in \{1, \dots, n\}$ attaining the minimum in (1) for $h$ (so $\widetilde{K}(q_{j_h}, u) < \infty$ and $\widetilde{C}(q_{j_h}, v, q_h) < \infty$).

  Now fix any $h \in \{1, \dots, n\}$ with $j_h \neq \bot$. By (1) and the choice of $j_h, j^*, h^*$,

  $$d \cdot g_h = \widetilde{K}(q_h, w) - \widetilde{K}(q_{h^*}, w) = \lambda^r\bigl(\widetilde{K}(q_{j_h}, u) - \widetilde{K}(q_{j^*}, u)\bigr) + \bigl(\widetilde{C}(q_{j_h}, v, q_h) - \widetilde{C}_{\min}(q_{j^*}, v)\bigr). \tag{2}$$

  Because $\widetilde{K}(q_{j_h}, u) - \widetilde{K}(q_{j^*}, u) \in \mathbb{Z}$, equation (2) yields

  $$d \cdot g_h \equiv \widetilde{C}(q_{j_h}, v, q_h) - \widetilde{C}_{\min}(q_{j^*}, v) \pmod{\lambda^r}.$$

  Since $0 \le d \cdot g_h < 2m \le \lambda^r$, the integer $d \cdot g_h$ — and hence $g_h$ — is **uniquely determined** as the least non-negative residue of $\widetilde{C}(q_{j_h}, v, q_h) - \widetilde{C}_{\min}(q_{j^*}, v)$ modulo $\lambda^r$! (And if $j_h = \bot$, then $g_h = \infty$.)

  Consequently, the entire state tuple $q'_w = \langle g_1, \dots, g_n\rangle$ is uniquely determined by the triple $\bigl(v, j^*, (j_1, \dots, j_n)\bigr)$, where $v \in \Sigma^r$, $j^* \in \{1, \dots, n\}$, and $(j_1, \dots, j_n) \in \{1, \dots, n, \bot\}^n$ contains $j^*$ at least once (at coordinate $h^*$). The number of such triples is $|\Sigma|^r \cdot n\bigl((n+1)^n - n^n\bigr)$.

Summing the short-word and long-word bounds yields the stated inequality. $\square$

*(Remark: Notice that by Lemma 3.2, every finite $d \cdot g_h$ is in fact divisible by $\lambda$, and $\widetilde{C}$ is also divisible by $\lambda$ for $r \ge 1$; this is automatically consistent with (2) and requires no extra hypothesis. The proof never uses any upper bound on $|\Sigma|$, and remains valid for arbitrary rational weights!)*

---

## 3. Corollary 2: Refutation of $m^{\Omega(n)}$ for Linear-Size Alphabets

**Corollary 2.** *Fix any constant $c \ge 1$, and let $f_c(n, m, \lambda)$ denote the maximum, over all complete $\lambda$-NDAs with $n$ states, scaled weight difference $m$, and alphabet size $|\Sigma| \le c(m + n)$, of the minimum number of states of an equivalent complete $\lambda$-DDA (over finite or infinite words). Then:*
1. *(Combined upper bound.) For all $\lambda \ge 2$, $n \ge 1$, $m \ge 1$,*
   $$f_c(n, m, \lambda) \le \min\!\Bigl(\bigl(\lceil 2m/\lambda\rceil + 1\bigr)^n - \lceil 2m/\lambda\rceil^n,\; \sum_{t=0}^{r-1} \bigl(c(m+n)\bigr)^t + \bigl(c(m+n)\bigr)^r \cdot n\bigl((n+1)^n - n^n\bigr)\Bigr), \qquad r = \lceil \log_\lambda(2m)\rceil.$$
   *(Note: Lemma 3.2, p. 9, gives $|\bar{G}| = \lceil 2m/\lambda\rceil + 1 \le m + 1$; Boker–Henzinger Theorem 3.1 wrote $m^n$ omitting the $+1$ for $\{0, \infty\}$, which fails at $m = 1$ and at $\lambda = 2, m = 2, n = 2$ where a $2$-state $2$-NDA has minimal $2$-DDA size $5 > 2^2$.) Hence*
   $$\log_2 f_c(n, m, \lambda) = O\!\Bigl(\min\bigl(n \log(2 + m/\lambda),\; n \log n + \log_\lambda(2m)\log(m + n)\bigr)\Bigr).$$
2. *(Disproof of $m^{\Omega(n)}$.) Whenever $m = m(n)$ satisfies $n^{\omega(1)} \le m \le \lambda^{o(n)}$, we have*
   $$\log_2 f_c(n, m, \lambda) = o(n \log m),$$
   *so $f_c(n, m, \lambda) = 2^{o(n \log m)} = m^{o(n)}$ and $m^{\Omega(n)}$ is **false** for linear-size alphabets. In the subregime $\log_\lambda(m)\log_2 m = O(n \log n)$ — explicitly, for any fixed $\lambda \ge 2$ and $m(n) = \lambda^{\lceil \sqrt{n}\rceil}$ — we obtain $\log_2 f_c(n, m, \lambda) = O(n \log n) = o(n \log m)$.*
3. *(Strict improvement below $m^n$ even at $m = \lambda^{\alpha n}$.) For fixed $\lambda \ge 2$, fixed $\alpha \in (0, 1)$, and $m = \lfloor \lambda^{\alpha n} \rfloor$, Theorem 1 yields $\log_2 f_c(n, m, \lambda) \le (\alpha^2 + o(1)) n^2 \log_2 \lambda = (\alpha + o(1)) n \log_2 m$, strictly below $m^n = 2^{(\alpha + o(1)) n^2 \log_2 \lambda}$.*
4. *(Fixed alphabet.) For fixed $|\Sigma| \ge 2$ and fixed $n$, Theorem 1 yields $f = O(m^{\log_\lambda |\Sigma|})$ (e.g., $O(m)$ for $|\Sigma| = \lambda$), polynomial in $m$ rather than $m^n$. For unary $|\Sigma| = 1$ and fixed $n$, Theorem 1 yields $O(\log_\lambda m)$.*

*Proof.* (1) combines Boker–Henzinger Lemma 3.2 (where at least one state has gap $0$, giving $|\bar{G}|^n - (|\bar{G}| - 1)^n = (\lceil 2m/\lambda\rceil + 1)^n - \lceil 2m/\lambda\rceil^n < (m + 1)^n$) with Theorem 1 (noting $r = \lceil \log_\lambda(2m) \rceil \le \log_\lambda(2m) + 1$, and since $c(m+n) \ge 2$, $\sum_{t=0}^{r-1} (c(m+n))^t < (c(m+n))^r$). For (2), $m \ge n^{\omega(1)}$ implies $\log m = \omega(\log n)$ (so $n \log n = o(n \log m)$) and $\log(m + n) = (1 + o(1))\log m$; together with $\log_\lambda(2m) = (1 + o(1))\log_\lambda(m) = o(n)$, we obtain $\log_\lambda(2m)\log(m + n) = o(n \log m)$ (and when $\log_\lambda(m)\log_2 m = O(n \log n)$, this simplifies to $O(n \log n)$). Explicitly, for $m = \lambda^{\lceil \sqrt{n}\rceil}$ with fixed $\lambda \ge 2$, we have $r = \lceil \sqrt{n}\rceil + \lceil \log_\lambda 2\rceil = \sqrt{n} + O(1)$ and $\log_2(c(m+n)) = (\sqrt{n} + O(1))\log_2\lambda$, so $r \log_2(c(m+n)) = (n + O(\sqrt{n}))\log_2\lambda = O(n)$, while $\log_2(n(n+1)^n) = n \log_2 n + O(n)$; hence $\log_2 f_c = O(n \log n) = o(n^{3/2}) = o(n \log m)$. For (3), $\log_2 m = \alpha n \log_2 \lambda + O(1)$, $r = \alpha n + O(1)$, and $\log_2(c(m+n)) = \alpha n \log_2 \lambda + O(1)$, giving $r \log_2(c(m+n)) = (\alpha^2 + o(1)) n^2 \log_2 \lambda = (\alpha + o(1)) n \log_2 m$, while $\log_2(n(n+1)^n) = O(n \log n) = o(n^2)$, strictly below $n \log_2 m = (\alpha + o(1)) n^2 \log_2 \lambda$. (4) follows immediately from $|\Sigma|^r \le |\Sigma|^{\log_\lambda(2m) + 1} = |\Sigma| \cdot (2m)^{\log_\lambda |\Sigma|}$ when $|\Sigma| \ge 2$, and from $\sum_{t=0}^{r-1} 1 + 1 \cdot n(n+1)^n = r + O(1) = O(\log_\lambda m)$ when $|\Sigma| = 1$. $\square$

---

## 4. Theorem 3: Matching Linear-Alphabet Lower Bounds Across Regimes

We pair Theorem 1 with three explicit linear-alphabet lower-bound constructions (all valid over both finite and infinite words by Lemma 3.3 and Lemma 3.6):

**Theorem 3.** *For all integers $\lambda \ge 2$, $n \ge 4$, and $m \ge 1$, there exists a complete $\lambda$-NDA with $n$ states, integer weights with maximal difference $\le m$ ($d = 1$), and alphabet size $|\Sigma| \le m + n$, such that every equivalent complete $\lambda$-DDA (over finite or infinite words) has state count $L$ satisfying:*
1. *(All $m \ge 1$, $n \ge 4$, via Boker–Henzinger Proposition 3.5, p. 12):* $L \ge 2^{n - 3}$, with weights in $\{0, 1\}$ (diff $1 \le m$) and $|\Sigma| = 3 \le m + n$.
2. *(All $m \ge \lambda^2 + 1$, $n \ge 3$, 1-bit clamping shift register):* $L \ge 2^{n - 2}$, with weights in $\{-\lambda^2, 0, 1\}$ (diff $\lambda^2 + 1 \le m$) and $|\Sigma| = n < m + n$.
3. *(All $l \ge 2$, $K \ge 2$, $n = l + 2$, $m \ge (\lambda^l + 1)K - 1$, $K$-ary shift register $\mathcal{B}_{\lambda, K, l}$):* $L \ge K^{l - 1} = K^{n - 3}$, with weights in $\{-\lambda^l K, 0, 1, \dots, K - 1\}$ (diff $(\lambda^l + 1)K - 1 \le m$) and $|\Sigma| = K + l - 1 = K + n - 3 < m + n$.

4. *(All $\lambda \ge 2$, $n \ge 3$, $m \ge \lambda + 2$, 3-state base-$\lambda$ counter $\mathcal{C}_{\lambda, k}$):* Setting $k = m - \lambda + 1$, $L \ge \lceil k / \lambda \rceil = \lfloor (k - 1)/\lambda \rfloor + 1$, with weights in $\{-k, 0, 1, \dots, \lambda - 1\}$ (exact diff $m$, $d = 1$) and $|\Sigma| = \lambda + 2 < m + n$.

*Consequently, for all integers $\lambda \ge 2$, $n \ge 4$, and $m \ge 2\lambda^2$ (and for all $m \ge 1$ whenever $\lambda$ is fixed),*

$$\log_2 f_1(n, m, \lambda) = \Omega\!\Bigl(n + \min\bigl(n \log m,\; \log_\lambda(m)\log m\bigr)\Bigr),$$

*while $\log_2 f_c(n, m, \lambda) = \Theta(n)$ holds unconditionally for all $1 \le m \le 2\lambda$ (combining Proposition 3.5's $2^{n-3}$ lower bound with Lemma 3.2's $5^n$ upper bound). (Exact maximal weight difference $m$ is achieved in (2) when $m > \lambda^2 + 1$ by adding the unused transition $\langle q_{\mathrm{in}}, d_1, q_1\rangle$ of weight $m - \lambda^2$, and in (3) when $m > (\lambda^l + 1)K - 1$ by adding $\langle q_{\mathrm{in}}, d_2, q_1\rangle$ of weight $m - \lambda^l K$; neither edge is reachable along any word $u_{\mathbf{b}}, u_{\mathbf{v}}$ or after any nonempty prefix.)*

*Proof.*
- **(1):** Direct citation of Proposition 3.5 (p. 12; taking $k = n - 3$ gives $n$ states, alphabet $\{a, b, \#\}$ of size $3 \le m + n$, weights in $\{0, 1\}$, and lower bound $2^{n-3}$ over both infinite words and finite words).
- **(2):** Let $Q = \{q_{\mathrm{in}}, q_0, q_1, \dots, q_{n-2}\}$ ($n$ states), $\Sigma = \{a, b, d_1, \dots, d_{n-2}\}$ ($|\Sigma| = n$), and weights in $\{-\lambda^2, 0, 1\}$:
  - On $a$: $q_{\mathrm{in}} \xrightarrow{0} q_0, q_1$; $q_0 \xrightarrow{0} q_0, q_1$; for $1 \le i \le n - 3$, $q_i \xrightarrow{0} q_{i+1}$ and $q_0 \xrightarrow{1} q_{i+1}$; $q_{n-2} \xrightarrow{0} q_0$.
  - On $b$: identical to $a$, except $q_{\mathrm{in}} \xrightarrow{1} q_1$ and $q_0 \xrightarrow{1} q_1$.
  - On $d_j$ ($1 \le j \le n - 2$): $q_{\mathrm{in}} \xrightarrow{0} q_0$; $q_i \xrightarrow{0} q_i$ for $i \neq j$; $q_j \xrightarrow{-\lambda^2} q_j$.

  Every state has at least one outgoing edge on every symbol, so the automaton is complete. For every $\mathbf{b} = (b_1, \dots, b_{n-2}) \in \{a, b\}^{n-2}$, set $u_{\mathbf{b}} := a b_1 \cdots b_{n-2}$ (length $n - 1$). Note that $q_{n-2} \xrightarrow{0} q_0$ never lowers $q_0$ below $0$ because all gaps and $\{a, b\}$-weights are $\ge 0$ and $q_0 \xrightarrow{0} q_0$ is present. By induction on $t = 1, \dots, n - 1$, using $\mathrm{gap}'(q_h) = \lambda(\min_p (\mathrm{gap}(q_p) + \gamma(q_p, b_t, q_h)) - c)$ with $c = 0$:
  - At $t = 1$ (after $a$): $g(q_0) = g(q_1) = 0$ and $g(q_j) = \infty$ for $j \ge 2$.
  - At $t \to t + 1$ (reading $b_t$): $g'(q_0) = 0$, $g'(q_1) = \lambda \cdot \mathbf{1}_{b_t = b}$, and for $2 \le j \le n - 2$, $g'(q_j) = \lambda \cdot \min(g(q_{j-1}), 1) = \lambda \cdot \mathbf{1}_{g(q_{j-1}) > 0}$ (since $g(q_{j-1}) \in \{0, \lambda, \infty\}$ and $\lambda \ge 2 > 1$).
  Thus at $t = n - 1$, $g(q_0) = 0$ and $g(q_j) = \lambda \cdot \mathbf{1}_{b_{n-1-j} = b}$ for all $1 \le j \le n - 2$ (all $2^{n-2}$ vectors in $\{0, \lambda\}^{n-2}$ realized).
  For any $\mathbf{b} \neq \mathbf{b}'$, pick $s$ with $b_s \neq b'_s$ and set $j := n - 1 - s \in \{1, \dots, n - 2\}$. With $z = \varepsilon$ (finite) or $z = a^\omega$ (infinite), $\mathcal{A}(u_{\mathbf{b}} z) = \mathcal{A}(u_{\mathbf{b}}) = 0$ (and similarly for $\mathbf{b}'$). With $w = d_j$ (finite) or $w = d_j^\omega$ (infinite), all states $q_i$ with $i \neq j$ loop with weight $0$ (giving value $g(q_i)/\lambda^{n-1} \ge 0$), while $q_j$ loops with weight $-\lambda^2$, giving value $(g(q_j) - \lambda^2)/\lambda^{n-1} \le (\lambda - \lambda^2)/\lambda^{n-1} < 0$ (finite) and $(g(q_j) - \lambda^3/(\lambda - 1))/\lambda^{n-1} < 0$ (infinite; note even $(\lambda - 1)\lambda < \lambda^2$ holds for all $\lambda \ge 2$, so $q_j$ dominates even under a $1/\lambda$ first-step suffix convention). Since $\mathrm{gap}(q_j, u_{\mathbf{b}}) \neq \mathrm{gap}(q_j, u_{\mathbf{b}'})$, Lemma 3.6 forces every equivalent complete $\lambda$-DDA to reach distinct states on $u_{\mathbf{b}}$ and $u_{\mathbf{b}'}$, giving $\ge 2^{n-2}$ states.

- **(3):** Define $\mathcal{B}_{\lambda, K, l}$ with $Q = \{q_{\mathrm{in}}, q_0, q_1, \dots, q_l\}$ ($n = l + 2$ states), $M = \lambda^l K$, weights in $\{-M, 0, 1, \dots, K - 1\}$ (maximal difference $(\lambda^l + 1)K - 1$), and $\Sigma = \{0, 1, \dots, K - 1\} \sqcup \{d_2, \dots, d_l\}$ ($|\Sigma| = K + l - 1 = K + n - 3 < m + n$):
  - On $v \in \{0, \dots, K - 1\}$: $q_{\mathrm{in}} \xrightarrow{0} q_0, q_1$; $q_0 \xrightarrow{0} q_0, q_1$; $q_1 \xrightarrow{v} q_2$; $q_j \xrightarrow{0} q_{j+1}$ ($2 \le j \le l - 1$); $q_l \xrightarrow{0} q_l$.
  - On $d_j$ ($2 \le j \le l$): $q_{\mathrm{in}} \xrightarrow{0} q_0$; $q_i \xrightarrow{0} q_i$ ($i \neq j$); $q_j \xrightarrow{-M} q_j$.

  Every state has at least one outgoing edge on every letter, so $\mathcal{B}_{\lambda, K, l}$ is complete. For every $\mathbf{v} = (v_1, \dots, v_{l-1}) \in \{0, \dots, K - 1\}^{l-1}$, set $u_{\mathbf{v}} := 0 \cdot v_1 \cdots v_{l-1}$ (length $l$). By induction on $t = 1, \dots, l$ (with $c = 0$ at every step):
  - At $t = 1$ (after $0$): $\mathrm{gap}(q_0) = \mathrm{gap}(q_1) = 0$, $\mathrm{gap}(q_j) = \infty$ for $j \ge 2$.
  - At $t = s + 1$ ($1 \le s \le l - 1$, after $v_s$): $\mathrm{gap}(q_0) = \mathrm{gap}(q_1) = 0$, $\mathrm{gap}(q_j) = \lambda^{j-1} v_{s + 2 - j}$ for $2 \le j \le s + 1$, and $\infty$ for $j > s + 1$.
  Thus after $u_{\mathbf{v}}$, $\mathcal{B}_{\lambda, K, l}(u_{\mathbf{v}}) = 0$ and $\mathrm{gap}(q_j, u_{\mathbf{v}}) = \lambda^{j-1} v_{l + 1 - j} \le \lambda^{l-1}(K - 1) < M/\lambda < M$ for all $2 \le j \le l$. Any $\mathbf{v} \neq \mathbf{v}'$ differ at some $s$; putting $j = l + 1 - s \in \{2, \dots, l\}$, with $z = \varepsilon$ (or $0^\omega$) and $w = d_j$ (or $d_j^\omega$), we have $\mathrm{gap}(q_j, u_{\mathbf{v}}) - M < 0$ and $(\lambda - 1)\mathrm{gap}(q_j, u_{\mathbf{v}}) < M\lambda$, so $q_j$ strictly beats all other runs on both finite and infinite words. Lemma 3.6 yields $\ge K^{l-1} = K^{n-3}$ states.

- **(4):** Define the $3$-state complete $\lambda$-NDA $\mathcal{C}_{\lambda, k}$ ($Q = \{q_{\mathrm{in}}, q_0, q_1\}$, padded to $n \ge 3$ states with $n - 3$ dummy states carrying $0$-self-loops on all symbols) with $k = m - \lambda + 1 \ge 3$, weights $\{-k, 0, 1, \dots, \lambda - 1\}$ (exact difference $k + \lambda - 1 = m$, $d = 1$), and $\Sigma = \{a, d\} \sqcup \{0, 1, \dots, \lambda - 1\}$ ($|\Sigma| = \lambda + 2 \le m < m + n$):
  - On $a$: $q_{\mathrm{in}} \xrightarrow{0} q_0, q_1$; $q_0 \xrightarrow{0} q_0$; $q_1 \xrightarrow{0} q_1$.
  - On $v \in \{0, \dots, \lambda - 1\}$: $q_{\mathrm{in}} \xrightarrow{0} q_0$; $q_0 \xrightarrow{0} q_0$; $q_1 \xrightarrow{v} q_1$.
  - On $d$: $q_{\mathrm{in}} \xrightarrow{0} q_0$; $q_0 \xrightarrow{0} q_0$; $q_1 \xrightarrow{-k} q_1$.

  For every integer $x \in \{0, 1, \dots, \lfloor (k - 1)/\lambda \rfloor\}$, write $x$ in base $\lambda$ as $v_1 \cdots v_t$ ($t \ge 0$) and set $u_x := a v_1 \cdots v_t$. By induction on $t$, $\mathcal{C}_{\lambda, k}(u_x) = 0$, $\mathrm{gap}(q_0, u_x) = 0$, and $\mathrm{gap}(q_1, u_x) = \lambda x < k$. On $z = \varepsilon$ (finite) or $z = a^\omega$ (infinite), $q_0$ achieves value $0$. On $w = d$ (finite) or $w = d^\omega$ (infinite), $q_0$ gives $0$ while $q_1$ gives $(\lambda x - k)/\lambda^{t+1} < 0$ (finite) and $(\lambda x - \frac{\lambda k}{\lambda - 1})/\lambda^{t+1} < 0$ (infinite, using the $0$-indexed convention of §1). Since $\mathrm{gap}(q_1, u_x) = \lambda x$ are pairwise distinct, Lemma 3.6 forces every equivalent complete $\lambda$-DDA to have $L \ge \lfloor (k - 1)/\lambda \rfloor + 1 = \lceil k/\lambda \rceil$ states.

- **Asymptotic bound:** Proposition 3.5 gives $\log_2 f_1(n, m, \lambda) \ge n - 3 \ge n/4$ for all $\lambda \ge 2$, $n \ge 4$, $m \ge 1$.
  - *Case $m \ge 2\lambda^4$:* Set $l := \min\bigl(n - 2,\, \lfloor \tfrac{1}{2}\log_\lambda(m/2)\rfloor\bigr)$ and $K := \lfloor m / (\lambda^l + 1)\rfloor$. Since $m/2 \ge \lambda^4$ and $n \ge 4$, we have $l \ge 2$ and $\lambda^l + 1 \le 2\lambda^l \le \sqrt{2m}$, so $K \ge \lfloor \sqrt{m/2}\rfloor \ge \lambda^2 \ge 4$. Moreover, $m^{1/4} \ge 32^{1/4} > 2.3$ implies $K \ge \sqrt{m/2} - 1 \ge m^{1/4}$, hence $\log_2 K \ge \tfrac{1}{4}\log_2 m$. Also $n - 2 \ge n/2$, and since $\log_\lambda m \ge 4 + \log_\lambda 2 > 4$, we have $\lfloor \tfrac{1}{2}\log_\lambda(m/2)\rfloor \ge \tfrac{1}{2}(\log_\lambda m - 1) - 1 \ge \tfrac{1}{8}\log_\lambda m$. Thus $l - 1 \ge l/2 \ge \tfrac{1}{16}\min(n, \log_\lambda m)$. Padding $\mathcal{B}_{\lambda, K, l}$ from $l + 2$ to $n$ states using $n - (l + 2)$ dummy states with $0$-weight self-loops on every letter (which preserves completeness, $m$, $|\Sigma|$, and all word values) yields
    $$\log_2 f_1(n, m, \lambda) \ge (l - 1)\log_2 K \ge \frac{1}{64}\min(n, \log_\lambda m)\log_2 m.$$
    Combining with $\log_2 f_1 \ge n/4$ gives $\log_2 f_1(n, m, \lambda) \ge \tfrac{1}{128}\bigl(n + \min(n\log_2 m, \log_\lambda(m)\log_2 m)\bigr)$.
  - *Case $2\lambda^2 \le m < 2\lambda^4$:* By (4) with $k = m - \lambda + 1$, we have $\lambda \le m / (2\lambda) \le m/4$ (since $\lambda \ge 2$), hence $k > 3m/4$ and $k^2 > \frac{9}{16} m^2 \ge \frac{9}{8}\lambda^2 m > \lambda^2 m$, giving $L \ge k/\lambda > \sqrt{m}$ and thus $\log_2 L \ge \tfrac{1}{2}\log_2 m$. Since $m < 2\lambda^4$, we have $\log_\lambda m < 4 + \log_\lambda 2 \le 5$, so $\min(n\log_2 m, \log_\lambda(m)\log_2 m) \le 5\log_2 m \le 10\log_2 L$. Combining with $\log_2 f_1 \ge n/4$ gives $\log_2 f_1(n, m, \lambda) \ge \tfrac{1}{20}\bigl(n + \min(n\log_2 m, \log_\lambda(m)\log_2 m)\bigr)$. *(Note: this avoids Boker–Henzinger Theorem 3.7, p. 14, which omits an outer factor of $\lambda$ in its gap update; for $n = 4$ and $m = 2\lambda + 2$, Lemma 3.2 bounds $|\bar{G}| \le 6$ and $\log_2 f_c(4, 2\lambda + 2, \lambda) \le \log_2(6^4 - 5^4) < 9.4 = O(1)$.)*
  - *Case $1 \le m \le 2\lambda$:* Lemma 3.2 yields $|\bar{G}| = \lceil 2m/\lambda\rceil + 1 \le 5$, so $\log_2 f_c(n, m, \lambda) \le n \log_2 5$; together with Proposition 3.5 ($\log_2 f_1 \ge n - 3$), this pins down $\log_2 f_c(n, m, \lambda) = \Theta(n)$ unconditionally. For fixed $\lambda$, the remaining finite range $2\lambda < m < 2\lambda^2$ has $m = O(1)$, so $\log_2 f_1 \ge n/4 = \Omega\bigl(n + \min(n\log m, \log_\lambda(m)\log m)\bigr)$ holds for all $m \ge 1$. $\square$

---

## 5. Computational Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/boker-henzinger-lmcs2014-nda-det-blowup/verify.py
```

Verbatim stdout:

```text
SHIFT_REG_OK configs=6 total_tuples=61 sep_checks=463
DET_CHECK_OK lam=2 K=2 l=3 det_states=49 min_required=4
THM1_SUFFIX_BOUND_OK fig1_res=42 fig1_states=5 nda3_res=48 nda3_states=3 boundary_ok=4
ONEBIT_SHIFT_REG_OK configs=3 total_vecs=16 sep_checks=40
BASE_LAM_COUNTER_OK configs=4 total_vals=28
COROLLARY2_REFUTATION_OK n_checked=5 strict_below_mn=4
AST_SELF_AUDIT=PASS nodes=5456
ALL_CHECKS_PASSED
```

The pure-integer script (`imports: ast, sys`; zero floats, division, exponentiation, modulo, bitwise, or shift operations, checked with tightened `AugAssign`/`complex`/banned-call AST audit) checks:
- The original `SHIFT_REG_OK` and `DET_CHECK_OK` assertions for $\mathcal{B}_{\lambda, K, l}$;
- Theorem 1's exact residue identity $d \cdot g_h = (\widetilde{C}(q_{j_h}, v, q_h) - \widetilde{C}_{\min}(q_{j^*}, v)) \bmod \lambda^r$ (over all words of lengths $r$ and $r+1$) and full BFS-saturated state count on actual Boker–Henzinger Figure 1 (p. 8: $\lambda = 3$, $n = 2$, $d = 3$, $m = 9$, $r = 3$, `5` states), a complete $3$-state $2$-NDA ($d = 1$, $m = 3$, $r = 3$, `3` states), and `4` boundary cases (exact $2m = \lambda^r$, negative fractional weights, $m = 1$, and $n = 1$);
- Theorem 3(2)'s $1$-bit clamping shift register for $(\lambda = 2, n = 4)$, $(\lambda = 2, n = 5)$, and $(\lambda = 3, n = 4)$, verifying completeness, $|\Sigma| = n$, exact gap vectors $\{0, \lambda\}^{n-2}$, and Lemma 3.6 distinguishability on both finite $d_j$ and infinite $d_j^\omega$;
- Theorem 3(4)'s $3$-state base-$\lambda$ counter $\mathcal{C}_{\lambda, k}$ for $\lambda \in \{2, 3, 4, 5\}$ at $m = 2\lambda^2$ ($k = m - \lambda + 1$, `28` total values), verifying completeness, $|\Sigma| = \lambda + 2 < m + 4$, exact gaps $\lambda x < k$, strict finite/infinite recovery, and $\lceil k/\lambda\rceil > \sqrt{m}$;
- Corollary 2(2)'s asymptotic collapse ($f_c \ll m^n$) for $\lambda = 2$, $c = 2$, and $m = 2^{\lceil \sqrt{n}\rceil}$ at $n = 16, 64, 100, 256, 1024$ (exact integer comparisons showing the Theorem 1 bound is strictly smaller than $m^n$ at all four tested $n \ge 64$).

---

## Scope and Non-Claims

- **Proved / disproved:** We prove the suffix-determined upper bound Theorem 1 for all complete integral $\lambda$-NDAs, **disprove** the $m^{\Omega(n)} = 2^{\Omega(n \log m)}$ lower bound for linear-size alphabets $|\Sigma| = O(m + n)$ across $n^{\omega(1)} \le m \le \lambda^{o(n)}$ (e.g. $m = \lambda^{\lceil \sqrt{n}\rceil}$ gives $2^{O(n \log n)} = m^{o(n)}$), strictly beat $m^n$ at $m = \lambda^{\alpha n}$ ($0 < \alpha < 1$, giving $m^{(\alpha + o(1))n}$), and match $\log_2 f_1(n, m, \lambda)$ up to constant factors across $m = O(1)$, $m \ge \lambda^{\varepsilon n}$, and $\log_\lambda(m)\log_2 m \ge n \log_2 n$.
- **Not claimed:** We do **not** close the remaining $O(\log n)$ multiplicative gap in $\log_2 f_c(n, m, \lambda)$ within the narrow window where $n \le m$ and $\log_\lambda(m)\log_2 m < n \log_2 n$ (for $\lambda = 2$, $n \le m < 2^{\sqrt{n \log_2 n}}$; lower bound $\Omega(n + \log_\lambda(m)\log_2 m)$ vs. upper bound $O(n \log_2 n)$), nor the constant factor $1/4$ vs. $1$ in the exponent at $m = \lambda^{\alpha n}$ ($0 < \alpha < 1$, where Theorem 3 gives $\tfrac{1}{4}\alpha^2 n^2 \log_2 \lambda$ and Theorem 1 gives $\alpha^2 n^2 \log_2 \lambda$), nor the constant factor at $m = \lambda^{c n}$ ($c > 1$: taking $l = n - 2$ yields $1 - 1/c$, optimal for $c \ge 2$, while $l = \lfloor \frac{1}{2} c n \rfloor$ yields $c/4 > 1 - 1/c$ for $1 < c < 2$), nor the regime $2\lambda < m < 2\lambda^2$ with unbounded $\lambda$. We do **not** address non-integral or incomplete NDAs (§4) or approximate determinization (§5).
- **Peer-review / formalization status:** This proof is **not externally peer-reviewed** and is **not formalized in Lean 4**.
