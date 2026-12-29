# Counterexample to the Entropy Continuity Conjecture for Winning Shifts (`arXiv:1310.0650v1`)

- **Target:** Ville Salo and Ilkka Törmä, *"Playing with Subshifts"*, `arXiv:1310.0650v1` (`WhoWinsJournalFinal.tex:631–633`), *Fundamenta Informaticae* `132(1):131–152` (2014), `doi:10.3233/FI-2014-1037`.
- **Verdict:** **FALSE** for every finite alphabet $S$ with $|S| \ge 3$, for **both** one-directional ($\mathbb{X} = \mathbb{N}$) and two-directional ($\mathbb{X} = \mathbb{Z}$) subshifts — even when $X$ is restricted to **mixing, downward-closed shifts of finite type (SFTs)**.
- **Exact sharp threshold (Theorem 2):** For every $|S| \ge 2$ and both $\mathbb{X} \in \{\mathbb{N}, \mathbb{Z}\}$,
  $$\lim_{\delta \to 0^+} \inf\bigl\{ h(W(X)) \;\big|\; X \subseteq S^{\mathbb{X}} \text{ subshift},\; h(X) > \log_2 |S| - \delta \bigr\} = H\!\left(\frac{1}{|S|}\right),$$
  where $H(p) := -p \log_2 p - (1 - p) \log_2(1 - p)$ is the binary Shannon entropy.
  - For $|S| = 2$, $H(1/2) = 1$, agreeing with Corollary `cor:BinaryEntropy` ($h(W(X)) = h(X)$).
  - For $|S| \ge 3$, $H(1/|S|) < 1$ (e.g., $H(1/3) = \log_2 3 - \frac{2}{3} \approx 0.9183$, and $H(1/|S|) \to 0$ as $|S| \to \infty$).
- **Scope:** Refutes Conjecture `WhoWinsJournalFinal.tex:631–633` completely for all $|S| \ge 3$ (the only non-trivial regime; $|S| = 2$ holds by `cor:BinaryEntropy`, and $|S| = 1$ gives $W(S^{\mathbb{X}}) = \{A, B\}^{\mathbb{X}}$ with $h(W(X)) = 1$). Leaves **Question 1** (characterizing the class $W(\mathrm{SFT})$) open.

## Verbatim Conjecture (`WhoWinsJournalFinal.tex:631–633`)

> Fix the alphabet $S$. For all $\epsilon > 0$ there exists $\delta > 0$ such that if $X \subset S^\mathbb{X}$ is a subshift with $h(X) > \log_2 |S| - \delta$, then $h(W(X)) > 1 - \epsilon$.

The exact negation is: *there exists $\varepsilon > 0$ such that for every $\delta > 0$, there exists a subshift $X \subseteq S^{\mathbb{X}}$ with $h(X) > \log_2 |S| - \delta$ and $h(W(X)) \le 1 - \varepsilon$.*

## Preliminary Lemma (Exact Gibbs Inequality)

For every integer $d \ge 2$ and every $t \in (0, 1)$, define the binary KL divergence (in bits)
$$D_{\mathrm{KL}}\!\left(t \,\middle\|\, \frac{1}{d}\right) := t \log_2(td) + (1 - t)\log_2\!\left(\frac{(1 - t)d}{d - 1}\right) = \log_2 d - H(t) - (1 - t)\log_2(d - 1).$$
**Proof of $D_{\mathrm{KL}}(t \| 1/d) > 0$ for $t \ne 1/d$:** Applying the strict inequality $\ln x < x - 1$ (valid for all $x > 0$, $x \ne 1$) to $x_1 := \frac{1}{td}$ and $x_2 := \frac{d-1}{(1-t)d}$ (both $\ne 1$ since $t \ne 1/d$):
$$-(\ln 2)\, D_{\mathrm{KL}}\!\left(t \,\middle\|\, \frac{1}{d}\right) = t \ln x_1 + (1 - t)\ln x_2 < t(x_1 - 1) + (1 - t)(x_2 - 1) = \frac{1}{d} + \frac{d - 1}{d} - 1 = 0.$$
In particular, setting $d = 2$ gives $1 - H(p) = D_{\mathrm{KL}}(p \| 1/2) > 0$, i.e., $H(p) < 1$ for every $p \in (0, 1/2)$.

## Theorem 1 (Disproof of the Conjecture for Every $|S| \ge 3$)

Let $S$ be any finite alphabet with $d := |S| \ge 3$, fix a distinguished letter $b \in S$, and fix any letter $a \in S \setminus \{b\}$. Fix any $\eta \in \left(0, \frac{1}{2} - \frac{1}{d}\right)$ (for instance, $\eta := \frac{d - 2}{4d} > 0$, or $\eta := \frac{1}{30}$ when $d = 3$), and set
$$p := \frac{1}{d} + \eta \in \left(\frac{1}{d}, \frac{1}{2}\right), \qquad \varepsilon := 1 - H(p) > 0.$$
(For $d = 3$ and $\eta = \frac{1}{30}$, we have $p = \frac{11}{30}$ and $H(\frac{11}{30}) < \frac{19}{20}$, which is witnessed by the exact integer inequality $30^{60} < 2^{57} \cdot 11^{22} \cdot 19^{38}$; thus $\varepsilon = \frac{1}{20}$ suffices.)

Given any $\delta > 0$, define positive integers
$$s := \left\lceil \frac{2}{\eta} \right\rceil, \qquad L := \max\!\left\{\left\lceil \frac{1}{\delta} \right\rceil + 1,\; \left\lceil \frac{8(d - 1)}{d^2 \eta^2} \right\rceil\right\}, \qquad m := sL.$$
Define the finite forbidden set $F_m := \{ w \in S^m \mid |w|_b > p m \}$ and let $X_m := \mathcal{X}_{F_m} \subseteq S^{\mathbb{X}}$ (for either $\mathbb{X} = \mathbb{N}$ or $\mathbb{X} = \mathbb{Z}$).

### Step 1: $X_m$ is a nonempty, mixing, downward-closed SFT
- Since $F_m \subseteq S^m$ is finite, $X_m$ is an SFT (closed and shift-invariant). It is nonempty because $a^{\mathbb{X}} \in X_m$ (as $|a^m|_b = 0 \le pm$).
- **Mixing:** Given any $u, v \in \mathcal{B}(X_m)$ and any integer $k \ge m$, every length-$m$ factor $w$ of $u a^k v$ either lies wholly inside $u$, lies wholly inside $a^k$ (so $|w|_b = 0$), lies wholly inside $v$, or equals a subword of $u$ padded with $a$'s, or a subword of $v$ padded with $a$'s. Since $u, v \in \mathcal{B}(X_m)$, every subword of length $\le m$ of $u$ or $v$ has at most $pm$ occurrences of $b$ (extending it to length $m$ in $X_m$ only adds $\ge 0$ occurrences of $b$). Thus $u a^k v \in \mathcal{B}(X_m)$ for all $k \ge m$ (extending to $a^{\infty}$ on the right, and on the left if $\mathbb{X} = \mathbb{Z}$).
- **Downward closed:** Ordering $S$ so that $b$ is the largest element, replacing any coordinate by a smaller letter cannot increase $|w|_b$.

### Step 2: $h(X_m) > \log_2 d - \delta$
Define the block set
$$G_L := \left\{ u \in S^L \;\middle|\; |u|_b \le \left(\frac{1}{d} + \frac{\eta}{2}\right) L \right\}$$
(note $a^L \in G_L$), and define the block-concatenation set
$$Y_L := \left\{ x \in S^{\mathbb{X}} \;\middle|\; \forall j \in \mathbb{X},\; x_{[jL, (j+1)L - 1]} \in G_L \right\}.$$

1. **Inclusion $Y_L \subseteq X_m$:** Let $x \in Y_L$ and let $w = x_{[i, i + m - 1]}$ be any factor of length $m = sL$ ($i \in \mathbb{X}$). Write $i = j_0 L + r$ with $j_0 = \lfloor i / L \rfloor \in \mathbb{X}$ and $r \in \{0, \dots, L - 1\}$.
   - If $r = 0$, $w$ is the concatenation of $s$ blocks from $G_L$, so
     $$|w|_b \le s\left(\frac{1}{d} + \frac{\eta}{2}\right) L < \left(\frac{1}{d} + \eta\right) sL = pm.$$
   - If $1 \le r \le L - 1$, $w$ consists of a suffix of length $L - r$ of block $j_0$ (at most $L - r$ occurrences of $b$), followed by $s - 1$ complete blocks from $G_L$, followed by a prefix of length $r$ of block $j_0 + s$ (at most $r$ occurrences of $b$). Since $(L - r) + r = L$ and $s \ge 2/\eta$ implies $1/s \le \eta/2$,
     $$|w|_b \le L + (s - 1)\left(\frac{1}{d} + \frac{\eta}{2}\right) L \le \left(1 + s\left(\frac{1}{d} + \frac{\eta}{2}\right)\right) L = sL\left(\frac{1}{d} + \frac{\eta}{2} + \frac{1}{s}\right) \le \left(\frac{1}{d} + \eta\right) sL = pm.$$
   Hence $w \notin F_m$ for every length-$m$ factor $w$ of $x$, so $Y_L \subseteq X_m$.

2. **Block-count lower bound:** For every integer $q \ge 1$, every concatenation $u_1 \cdots u_q \in (G_L)^q$ extends (by padding with $a^L \in G_L$ on the right, and on the left when $\mathbb{X} = \mathbb{Z}$) to a point of $Y_L \subseteq X_m$, hence lies in $\mathcal{B}_{qL}(X_m)$. Since each $u_t$ has length $L$, distinct tuples yield distinct words, so $|\mathcal{B}_{qL}(X_m)| \ge |G_L|^q$.

3. **Chebyshev lower bound $|G_L| \ge \frac{1}{2} d^L$:** For $u = (u_0, \dots, u_{L-1}) \in S^L$, write $Z_t(u) := \mathbf{1}[u_t = b]$ and $|u|_b = \sum_{t=0}^{L-1} Z_t(u)$. Under the uniform sum over $S^L$,
   $$\sum_{u \in S^L} \left(Z_t(u) - \frac{1}{d}\right) = 0, \qquad \sum_{u \in S^L} \left(Z_t(u) - \frac{1}{d}\right)^2 = \frac{d - 1}{d^2} d^L,$$
   and distinct coordinates are orthogonal ($\sum_u (Z_t(u) - 1/d)(Z_{t'}(u) - 1/d) = 0$ for $t \ne t'$). Therefore,
   $$\sum_{u \in S^L} \left(|u|_b - \frac{L}{d}\right)^2 = \frac{L(d - 1)}{d^2} d^L.$$
   Every $u \in S^L \setminus G_L$ satisfies $|u|_b - \frac{L}{d} > \frac{\eta}{2} L$, hence $(|u|_b - L/d)^2 > \frac{\eta^2 L^2}{4}$. Thus
   $$|S^L \setminus G_L| \cdot \frac{\eta^2 L^2}{4} \le \frac{L(d - 1)}{d^2} d^L \implies |S^L \setminus G_L| \le \frac{4(d - 1)}{d^2 \eta^2 L} d^L \le \frac{1}{2} d^L$$
   since $L \ge \frac{8(d - 1)}{d^2 \eta^2}$. Consequently $|G_L| = d^L - |S^L \setminus G_L| \ge \frac{1}{2} d^L$.

4. **Entropy bound:** Because the limit $h(X_m) = \lim_{n \to \infty} \frac{1}{n} \log_2 |\mathcal{B}_n(X_m)|$ exists, evaluating along $n = qL$ gives
   $$h(X_m) = \lim_{q \to \infty} \frac{1}{qL} \log_2 |\mathcal{B}_{qL}(X_m)| \ge \frac{1}{L} \log_2 |G_L| \ge \frac{1}{L} \log_2\!\left(\frac{d^L}{2}\right) = \log_2 d - \frac{1}{L} > \log_2 d - \delta,$$
   since $L \ge \lceil 1/\delta \rceil + 1 > 1/\delta$.

### Step 3: $h(W(X_m)) \le H(p) = 1 - \varepsilon$
Consider any $u \in \mathcal{B}_m(W(X_m))$:
- If $\mathbb{X} = \mathbb{N}$: by definition of $W(X_m)$ (`WhoWinsJournalFinal.tex:98, 173`), $u \in W(\mathcal{B}_m(X_m))$, so Player $A$ has a winning strategy $s_A$ in $(S, m, \mathcal{B}_m(X_m), u)$.
- If $\mathbb{X} = \mathbb{Z}$: by `WhoWinsJournalFinal.tex:179`, $W(X_m) = \mathcal{X}_F$ with $F = \{A, B\}^* \setminus W(\mathcal{B}(X_m))$, so again $u \in W(\mathcal{B}_m(X_m))$ (noting $\mathcal{B}_m(X_m) \subseteq S^m \setminus F_m$).

Let Player $B$ follow the constant strategy $s_B \equiv b$ (always playing $b$ on every $B$-turn). The resulting play $w = p((S, m, \mathcal{B}_m(X_m), u), s_A, s_B)$ lies in $\mathcal{B}_m(X_m) \subseteq S^m \setminus F_m$ and satisfies $w_j = b$ whenever $u_j = B$. Therefore
$$|u|_B \le |w|_b \le pm,$$
so $|u|_B \le r := \lfloor pm \rfloor$. Thus $|\mathcal{B}_m(W(X_m))| \le \sum_{j=0}^{r} \binom{m}{j}$.

Since $0 < p < \frac{1}{2}$, we have $0 < \frac{p}{1 - p} < 1$, so for every $0 \le j \le r \le pm$,
$$p^j (1 - p)^{m - j} = (1 - p)^m \left(\frac{p}{1 - p}\right)^j \ge (1 - p)^m \left(\frac{p}{1 - p}\right)^{pm} = p^{pm} (1 - p)^{(1 - p)m}.$$
Summing over $j = 0, \dots, r$:
$$1 = (p + (1 - p))^m \ge \sum_{j=0}^{r} \binom{m}{j} p^j (1 - p)^{m - j} \ge p^{pm}(1 - p)^{(1 - p)m} \sum_{j=0}^{r} \binom{m}{j},$$
which gives
$$|\mathcal{B}_m(W(X_m))| \le \sum_{j=0}^{r} \binom{m}{j} \le p^{-pm} (1 - p)^{-(1 - p)m} = 2^{H(p) m}.$$
Splitting any word in $\mathcal{B}_{qm}(W(X_m))$ into $q$ consecutive factors of length $m$ yields $|\mathcal{B}_{qm}(W(X_m))| \le |\mathcal{B}_m(W(X_m))|^q \le 2^{q m H(p)}$ for every $q \ge 1$. Taking $\frac{1}{qm}\log_2$ and letting $q \to \infty$:
$$h(W(X_m)) \le H(p) = 1 - \varepsilon.$$
This refutes the conjecture for every $|S| \ge 3$ and both $\mathbb{X} = \mathbb{N}$ and $\mathbb{X} = \mathbb{Z}$. $\square$

*(Remark: Even the simple example $d = 3, \eta = \frac{1}{30}, s = 60, L = \max(\lceil 1/\delta \rceil + 1, 1600), m = 60L$ satisfies $pm = 22L$ and $h(W(X_m)) \le H(11/30) < 19/20 = 1 - 1/20$, because $30^{60} < 2^{57} \cdot 11^{22} \cdot 19^{38}$. Also, the shift-closure $Z_{s,L} := \bigcup_{r=0}^{L-1} \sigma^r(Y_L) \subseteq X_m$ gives a sofic counterexample with the exact same bounds.)*

## Theorem 2 (Exact Sharp Asymptotic Value $H(1/|S|)$)

For every finite alphabet $S$ with $d := |S| \ge 2$ and both $\mathbb{X} \in \{\mathbb{N}, \mathbb{Z}\}$,
$$\lim_{\delta \to 0^+} \inf\bigl\{ h(W(X)) \;\big|\; X \subseteq S^{\mathbb{X}} \text{ subshift},\; h(X) > \log_2 d - \delta \bigr\} = H\!\left(\frac{1}{d}\right).$$

**Proof:**
- **Upper bound ($\le H(1/d)$):** For $d = 2$, take $X = S^{\mathbb{X}}$ ($h(X) = 1$, $h(W(X)) = 1 = H(1/2)$). For $d \ge 3$, Theorem 1 shows that for every $\delta > 0$ and every $\eta \in (0, \frac{1}{2} - \frac{1}{d})$, the infimum is at most $H(\frac{1}{d} + \eta)$. Letting $\eta \to 0^+$ yields $\le H(1/d)$ for every $\delta > 0$.
- **Lower bound ($\ge H(1/d)$):** Fix any $\varepsilon > 0$. Choose $\gamma \in (0, 1/d)$ small enough that $\gamma \log_2(d - 1) < \varepsilon / 2$, set $t := \frac{1}{d} - \gamma \in (0, 1/d)$, and set $\delta := \min\{\varepsilon / 2,\; \frac{1}{2} D_{\mathrm{KL}}(t \| 1/d)\} > 0$ (strictly positive by the Preliminary Lemma). Let $X \subseteq S^{\mathbb{X}}$ be any subshift with $h(X) > \log_2 d - \delta$.
  1. By Proposition~\ref{prop:IlkkasGeneralization} and its Corollary (`WhoWinsJournalFinal.tex:583, 605`), replace $X$ by the downward-closed subshift $\tilde X := \tilde W(X) \subseteq \{1, \dots, d\}^{\mathbb{X}}$, which satisfies $h(\tilde X) = h(X)$ and $W(\tilde X) = W(X)$.
  2. Define $\pi: \{1, \dots, d\} \to \{A, B\}$ by $\pi(d) = B$ and $\pi(c) = A$ for $c \in \{1, \dots, d - 1\}$. We verify $\pi(\mathcal{B}_n(\tilde X)) \subseteq \mathcal{B}_n(W(\tilde X))$ for both $\mathbb{X} \in \{\mathbb{N}, \mathbb{Z}\}$: given $w \in \mathcal{B}_n(\tilde X)$, by shift-invariance pick $x \in \tilde X$ with $x_{[0, n-1]} = w$. For every $i \in \mathbb{X}$, in the one-directional game on $\pi(x)_{[i, \infty)}$ with target $\tilde X_{\mathbb{N}}$ (where $\tilde X_{\mathbb{N}} = \tilde X$ if $\mathbb{X} = \mathbb{N}$), Player $A$ wins by always playing $1$: any resulting play $y$ satisfies $y_j = 1 \le x_{i+j}$ when $\pi(x_{i+j}) = A$ and $y_j \le d = x_{i+j}$ when $\pi(x_{i+j}) = B$, so $y \le x_{[i, \infty)} \in \tilde X_{\mathbb{N}}$, hence $y \in \tilde X_{\mathbb{N}}$ by downward closure. Thus $\pi(x) \in W(\tilde X)$ (by definition for $\mathbb{X} = \mathbb{N}$ and by `WhoWinsJournalFinal.tex:182` for $\mathbb{X} = \mathbb{Z}$), so $\pi(w) = \pi(x)_{[0, n-1]} \in \mathcal{B}_n(W(\tilde X)) = \mathcal{B}_n(W(X))$.
  3. For each $n \ge 1$, partition $\mathcal{B}_n(\tilde X) = A_n \sqcup B_n$ where $A_n := \{ w \in \mathcal{B}_n(\tilde X) \mid |w|_d \le tn \}$ and $B_n := \{ w \in \mathcal{B}_n(\tilde X) \mid |w|_d > tn \}$.
  4. **Bounding $|A_n|$:** Put $P(u) := t^{|u|_d} \left(\frac{1 - t}{d - 1}\right)^{n - |u|_d}$ on $\{1, \dots, d\}^n$. Then $\sum_{u \in \{1, \dots, d\}^n} P(u) = \left(t + (d - 1)\frac{1 - t}{d - 1}\right)^n = 1$. Since $0 < t < \frac{1}{d}$, we have $0 < \frac{t(d - 1)}{1 - t} < 1$, so for every $u \in A_n$,
     $$P(u) = \left(\frac{1 - t}{d - 1}\right)^n \left(\frac{t(d - 1)}{1 - t}\right)^{|u|_d} \ge \left(\frac{1 - t}{d - 1}\right)^n \left(\frac{t(d - 1)}{1 - t}\right)^{tn} = t^{tn} \left(\frac{1 - t}{d - 1}\right)^{(1 - t)n}.$$
     Summing over $u \in A_n$ gives
     $$|A_n| \le t^{-tn} (1 - t)^{-(1 - t)n} (d - 1)^{(1 - t)n} = 2^{(H(t) + (1 - t)\log_2(d - 1))n} = 2^{(\log_2 d - D_{\mathrm{KL}}(t \| 1/d))n} \le 2^{(\log_2 d - 2\delta)n}.$$
  5. **Bounding $|B_n|$:** For every $w \in B_n$, $\pi(w) \in \mathcal{B}_n(W(X))$ has $|\pi(w)|_B = |w|_d > tn$, so the fiber $\pi^{-1}(\pi(w)) \subseteq \{1, \dots, d\}^n$ has size $(d - 1)^{n - |w|_d} \le (d - 1)^{(1 - t)n}$. Therefore $|B_n| \le |\mathcal{B}_n(W(X))| \cdot (d - 1)^{(1 - t)n}$.
  6. Since $h(\tilde X) > \log_2 d - \delta$, for all sufficiently large $n$ we have $|\mathcal{B}_n(\tilde X)| \ge 2^{(\log_2 d - \delta)n}$ and $2^{-\delta n} \le \frac{1}{2}$, so $|A_n| \le 2^{-\delta n} |\mathcal{B}_n(\tilde X)| \le \frac{1}{2}|\mathcal{B}_n(\tilde X)|$, yielding $|B_n| \ge \frac{1}{2} \cdot 2^{(\log_2 d - \delta)n}$ and hence
     $$|\mathcal{B}_n(W(X))| \ge \frac{1}{2} \cdot 2^{\bigl(\log_2 d - \delta - (1 - t)\log_2(d - 1)\bigr)n}.$$
     Taking $\frac{1}{n}\log_2$, letting $n \to \infty$, and using $\log_2 d - \left(1 - \frac{1}{d}\right)\log_2(d - 1) = \frac{1}{d}\log_2 d + \frac{d - 1}{d}\log_2 \frac{d}{d - 1} = H(1/d)$ gives
     $$h(W(X)) \ge H\!\left(\frac{1}{d}\right) - \delta - \gamma \log_2(d - 1) > H\!\left(\frac{1}{d}\right) - \varepsilon.$$
  Combining upper and lower bounds completes the proof. $\square$

## Computational Verification
See exact zero-float [verify.py](verify.py) (AST clean: zero floats, zero `/`, zero `float()`). It verifies:
1. All existing finite winning-shift identities (`GoldenMean`, `Forbid000`, `Forbid01`, `DownwardClosed`, product identity).
2. Exact minimax verification of $W(\mathcal{B}_n(X_m)) = \{ u \in \{A, B\}^n \mid \text{every } m\text{-factor has } |v|_B \le \lfloor pm \rfloor \}$ on concrete ternary SFTs ($d = 3$, $(m, r) \in \{(2, 1), (3, 1), (4, 1), (4, 2)\}$), plus mixing check with $a^m$.
3. Exact bigint verification of the binomial variance identity $\sum_{j=0}^L \binom{L}{j}(d - 1)^{L - j}(dj - L)^2 = L(d - 1)d^L$ ($d \in \{3, 4, 5\}$, $L \le 12$), the universal window bound $L + (s - 1)(1/d + \eta/2)L \le (1/d + \eta)sL$, and Chebyshev $|G_L| \ge \frac{1}{2} d^L$ directly at $(d = 3, \eta = 1/30, s = 60, L = 1600, m = 96000)$ (confirming $2|G_L| \ge 3^L$).
4. Exact bigint verification of $H(11/30) < 19/20$ ($30^{60} < 2^{57} \cdot 11^{22} \cdot 19^{38}$), $H(1/3) < 23/25$ ($3^{75} < 2^{119}$), $\sum_{j=0}^{22L} \binom{60L}{j} < 2^{57L}$ at $L = 10$ ($m = 600$), and $H(\frac{d+2}{4d}) < 1$ via exact integer inequalities for $d = 3, 4, 5, 6, 8, 10$.
5. Exact `Fraction` verification of the Theorem 2 KL-tail probability identity $\sum_{u \in \{1, \dots, d\}^n} P(u) = 1$, exact $|A_n| \le t^{-tn}(1 - t)^{-(1 - t)n}(d - 1)^{(1 - t)n}$ bound, and exact downward-closed projection inequality $|\mathcal{B}_n(\tilde X)| \le |A_n| + |\mathcal{B}_n(W(\tilde X))| (d - 1)^{(1 - t)n}$ (with $\pi(\mathcal{B}_n(\tilde X)) = \mathcal{B}_n(W(\tilde X))$) on concrete ternary downward-closed languages ($n \le 4$) and randomized downward-closed languages ($n = 4, 5$).
