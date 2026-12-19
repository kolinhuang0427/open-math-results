# Exact Optimal Parameter Tradeoff for the Majority-Certificates Lemma

**Target:** Scott Aaronson and Andrew Drucker, *"A Full Characterization of Quantum Advice"*, `arXiv:1004.0377v2` (*SIAM J. Comput.* **43**(2):508–560, 2014), Section 2 (`Lemma~\ref{majcer}`, ll. 688–703) and Section 9 (`Open Problems`, ll. 3498–3501).

**Main Result.** Letting $k = \lfloor c \log_2 |S| \rfloor$ be the allowed certificate size:
1. For fixed $c = O(1)$, Aaronson and Drucker's parameters $m = O(n)$ and $k = O(\log |S|)$ are **simultaneously optimal** — $m = \Omega_c(n)$ even for arbitrary positively weighted majorities, and $k \ge \log_2 |S|$ even for arbitrary $m \ge 1$.
2. For larger $c \ge 8$, the number of certificates **strictly improves** to $m \le \lceil 2(n+1) / \log_2(c/4) \rceil$, matching the lower bound $m > \lfloor 2(n - 3\log_2(nc)) / \log_2(4c) \rfloor$ up to a $(1 + o(1))$ factor across $c \in [8, 2^{n/8}]$ with $c = 2^{o(n)}$ (exact leading constant $2$: $m^*(n, c) = (2 + o(1)) n / \log_2 c$).

---

## 1. Definitions

For an integer $n \ge 1$, a *concept class* is a finite subset $S \subseteq \{0, 1\}^{\{0, 1\}^n}$. A *certificate* is a partial Boolean function $C : \{0, 1\}^n \to \{0, 1, *\}$; its *size* is $|C| := \#\{x \in \{0, 1\}^n : C(x) \in \{0, 1\}\}$. A function $f \in S$ is *consistent* with $C$ if $f(x) = C(x)$ whenever $C(x) \neq *$. Write $S[C] := \{f \in S : f \text{ is consistent with } C\}$. Say $C$ *isolates* $f$ in $S$ if $S[C] = \{f\}$.

Write $\mathbf{0}$ for the identically-zero function on $\{0, 1\}^n$. For $b_1, \dots, b_m \in \{0, 1\}$ and positive real weights $w_1, \dots, w_m > 0$, a *weighted majority* $\operatorname{MAJ}_w(b_1, \dots, b_m)$ outputs $1$ if $\sum_{i:b_i=1} w_i > \frac{1}{2}\sum_{i=1}^m w_i$, outputs $0$ if $\sum_{i:b_i=0} w_i > \frac{1}{2}\sum_{i=1}^m w_i$, and breaks exact ties arbitrarily. Ordinary majority $\operatorname{MAJ}$ is the unweighted case $w_1 = \dots = w_m = 1$.

---

## 2. Theorem 1 (Tight Upper Bound for All $c \ge 8$)

**Theorem 1.** *Let $n \ge 1$, let $S \subseteq \{0, 1\}^{\{0, 1\}^n}$ have $|S| \ge 2$, let $f^* \in S$, and let $c \ge 8$ be real. Set $k := \lfloor c \log_2 |S| \rfloor$ and $m := \bigl\lceil \frac{2(n + 1)}{\log_2(c / 4)} \bigr\rceil$. Then there exist certificates $C_1, \dots, C_m$ each of size $|C_i| \le k$, and functions $f_1, \dots, f_m \in S$, such that:*
1. *$S[C_i] = \{f_i\}$ for every $i \in [m]$;*
2. *for every $x \in \{0, 1\}^n$, strictly more than $m/2$ indices $i \in [m]$ satisfy $f_i(x) = f^*(x)$ (so $\operatorname{MAJ}(f_1(x), \dots, f_m(x)) = f^*(x)$ under every tie-breaking rule).*

**Proof.** We generalize Aaronson–Drucker's `Claim~\ref{heurpart}` to error threshold $q := 1/c \in (0, 1/8]$.

*Claim.* For every probability distribution $\mathcal{D}$ on $\{0, 1\}^n$, there exists a certificate $C$ of size $|C| \le k$ isolating some $f \in S$ with $\Pr_{x \sim \mathcal{D}}[f(x) \neq f^*(x)] \le q$.

*Proof of Claim.* **Stage 1:** Set $t := \lceil c \ln |S| \rceil$ and draw $x_1, \dots, x_t \sim \mathcal{D}$ independently. For any $f \in S$ with $w_f := \Pr_{x \sim \mathcal{D}}[f(x) \neq f^*(x)] > q$, we have
$$\Pr\bigl[\forall j \in [t],\; f(x_j) = f^*(x_j)\bigr] \;=\; (1 - w_f)^t \;<\; (1 - q)^t \;\le\; e^{-q t} \;\le\; e^{-\ln |S|} \;=\; \frac{1}{|S|}.$$
Since $w_{f^*} = 0 \le q$, there are at most $|S| - 1$ functions $f \in S$ with $w_f > q$. By the union bound, with strictly positive probability some fixed tuple $(x_1, \dots, x_t)$ satisfies $\exists j \in [t],\; f(x_j) \neq f^*(x_j)$ for every $f \in S$ with $w_f > q$. Initialize $C$ by setting $C(x_j) := f^*(x_j)$ for all $j \in [t]$ and $C(x) := *$ elsewhere. (If some $x_j$ repeats, $C$ is well-defined because all values come from $f^*$, and $|C| \le t$.) Then $f^* \in S[C]$ (so $|S[C]| \ge 1$) and every $f \in S[C]$ has $w_f \le q$.

**Stage 2:** While $|S[C]| \ge 2$, choose two distinct functions $f, f' \in S[C]$ and an input $x \in \{0, 1\}^n$ with $f(x) \neq f'(x)$ (note necessarily $C(x) = *$). Partition $S[C]$ into $S_0 := \{h \in S[C] : h(x) = 0\}$ and $S_1 := \{h \in S[C] : h(x) = 1\}$, both nonempty. Set $C(x) := b \in \{0, 1\}$ where $|S_b| \le |S_{1-b}|$, so $|S[C]|$ decreases to at most $\lfloor |S[C]| / 2 \rfloor \le |S[C]| / 2$. After $r$ steps, $|S[C]| \le |S| / 2^r$; hence Stage 2 terminates in at most $\lfloor \log_2 |S| \rfloor$ steps with $|S[C]| = 1$, isolating some $f \in S$ with $w_f \le q$.

**Certificate size:** Let $s := \log_2 |S| \ge 1$. Using $\ln 2 < 7/10$ and $c \ge 8$,
$$|C| \;\le\; \lceil c (\ln 2) s \rceil + \lfloor s \rfloor \;\le\; c(\ln 2) s + 1 + s \;\le\; \bigl(0.7 c + 2\bigr) s \;\le\; 0.95 c s \;<\; c s.$$
Because $|C|$ is an integer, $|C| \le \lfloor c s \rfloor = k$. This proves the Claim.

*Completing Theorem 1.* Consider the finite two-player zero-sum game in which Alice chooses a certificate $C$ of size at most $k$ isolating some $f_C \in S$, Bob chooses $x \in \{0, 1\}^n$, and Alice receives payoff $1$ if $f_C(x) = f^*(x)$ and $0$ otherwise. By the Claim, for every mixed strategy $\mathcal{D}$ of Bob there is a pure strategy of Alice achieving expected payoff at least $1 - q$. By von Neumann's Minimax Theorem, Alice has a mixed strategy $\mathcal{C}$ such that $\Pr_{C \sim \mathcal{C}}[f_C(x) \neq f^*(x)] \le q$ for **every** $x \in \{0, 1\}^n$.

Draw $C_1, \dots, C_m \sim \mathcal{C}$ independently (with $f_i := f_{C_i}$). For any fixed $x \in \{0, 1\}^n$, set $p_x := \Pr_{C \sim \mathcal{C}}[f_C(x) \neq f^*(x)] \le q$, and let $B_x$ be the event that at least $m/2$ indices $i \in [m]$ satisfy $f_i(x) \neq f^*(x)$. By stochastic monotonicity of the binomial distribution ($\Pr[\operatorname{Bin}(m, p_x) \ge \lceil m/2 \rceil] \le \Pr[\operatorname{Bin}(m, q) \ge \lceil m/2 \rceil]$ for $p_x \le q$) and because $q = 1/c \le 1/8 < 1/2$ implies $\frac{q}{1-q} < 1$, for every integer $j \in [\lceil m/2 \rceil, m]$,
$$q^j (1 - q)^{m - j} \;=\; \bigl(q(1 - q)\bigr)^{m/2} \left(\frac{q}{1 - q}\right)^{\!j - m/2} \;\le\; \bigl(q(1 - q)\bigr)^{m/2} \;<\; q^{m/2}.$$
Hence
$$\Pr[B_x] \;\le\; \sum_{j = \lceil m/2 \rceil}^{m} \binom{m}{j} q^j (1 - q)^{m - j} \;\le\; q^{m/2} \sum_{j = \lceil m/2 \rceil}^{m} \binom{m}{j} \;\le\; 2^m q^{m/2} \;=\; \left(\frac{4}{c}\right)^{\!m/2} \;=\; 2^{-\frac{m}{2}\log_2(c/4)}.$$
Since $m = \lceil 2(n+1)/\log_2(c/4) \rceil$ and $c \ge 8$ (so $\log_2(c/4) \ge 1$), we have $\frac{m}{2}\log_2(c/4) \ge n + 1$, giving $\Pr[B_x] \le 2^{-(n+1)}$. By the union bound over all $2^n$ inputs $x \in \{0, 1\}^n$,
$$\Pr\!\left[\bigcup_{x \in \{0, 1\}^n} B_x\right] \;\le\; 2^n \cdot 2^{-(n + 1)} \;=\; \frac{1}{2} \;<\; 1.$$
Therefore there exist fixed certificates $C_1, \dots, C_m$ of size $\le k$ isolating $f_1, \dots, f_m \in S$ such that at every $x \in \{0, 1\}^n$, fewer than $m/2$ indices disagree with $f^*(x)$, i.e., strictly more than $m/2$ agree with $f^*(x)$. $\blacksquare$

*(Remark: The same proof shows $m = O_c(n)$ for every fixed $c > 2$ by choosing any $q \in \bigl(1 - 2^{-1/(c-1)},\, 1/2\bigr)$, setting Stage 1 sample count $t := \lceil \ln |S| / (-\ln(1 - q)) \rceil$, and taking $|S|$ sufficiently large.)*

---

## 3. Theorem 2 (Matching Lower Bound for All $c \in [2, 2^{n/8}]$)

**Theorem 2.** *Let $n \ge 64$ and let $c \in [2, 2^{n/8}]$ be real. Set $r := \lceil 4\log_2(nc) \rceil$, $M := 2^r$, and*
$$m \;:=\; \left\lfloor \frac{2\bigl(n - 3\log_2(nc)\bigr)}{\log_2(4c)} \right\rfloor.$$
*Then $m \ge 1$, and there exists a concept class $S \subseteq \{0, 1\}^{\{0, 1\}^n}$ with $|S| = M + 1$ and $\mathbf{0} \in S$ such that for **every** integer $1 \le m' \le m$, **every** choice of certificates $C_1, \dots, C_{m'}$ each of size $|C_i| \le k := \lfloor c \log_2 |S| \rfloor$ isolating functions $f_1, \dots, f_{m'} \in S$, and **every** choice of positive real weights $w_1, \dots, w_{m'} > 0$ and tie-breaking rule, there exists $x \in \{0, 1\}^n$ with $\operatorname{MAJ}_w(f_1(x), \dots, f_{m'}(x)) \neq 0$.*

**Proof.** First check parameter sanity for $n \ge 64$ and $2 \le c \le 2^{n/8}$:
- $X := nc \ge 128$, and $\log_2 X = \log_2 n + \log_2 c \le \log_2 n + \frac{n}{8}$.
- For $n \ge 64$, $\log_2 n < \frac{n}{8}$ (at $n = 64$, $\log_2 64 = 6 < 8 = 64/8$, and $\frac{d}{dn}(\frac{n}{8} - \log_2 n) = \frac{1}{8} - \frac{1}{n\ln 2} > 0$ for all $n \ge 12$).
- Hence $\log_2 X < \frac{n}{4}$, so $n - 3\log_2 X > \frac{n}{4}$, and $\log_2(4c) \le 2 + \frac{n}{8} \le \frac{n}{2}$, giving $\frac{2(n - 3\log_2 X)}{\log_2(4c)} > 1$, hence $m \ge 1$!
- Also $r = \lceil 4\log_2 X \rceil < 4 \cdot \frac{n}{4} + 1 = n + 1$, so $r \le n$ (as $r$ is an integer!).
- Also $m \le \frac{2n}{\log_2 8} < n$, and $k = \lfloor c \log_2(M+1) \rfloor \le c(r + 1) \le (n+1) 2^{n/8} < 2^n$ (check $n = 64$: $65 \cdot 256 = 16640 \ll 2^{64}$, and $(n+1)2^{n/8} < 2^n$ for all $n \ge 8$!).

Set $q := \frac{1}{4c} \in (0, 1/8]$. Construct a random concept class $S := \{\mathbf{0}\} \cup \{g_1, \dots, g_M\}$ by sampling $g_1, \dots, g_M : \{0, 1\}^n \to \{0, 1\}$ independently, with all entries $g_i(x) \sim \operatorname{Bernoulli}(q)$ mutually independent. Define three bad events:

- **$\mathcal{E}_0$ ($|S| < M + 1$):** Some $g_i = \mathbf{0}$ or some $g_i = g_j$ ($i \neq j$).
  Since $\Pr[g_i(x) = g_j(x)] = q^2 + (1-q)^2 = 1 - 2q(1-q) \le 1 - q$ (as $q \le 1/8 \implies 2(1-q) \ge 7/4 > 1$) and $\Pr[g_i(x) = 0] = 1 - q$, each pair/singleton fails with probability at most $(1 - q)^{2^n} \le e^{-q 2^n}$. By the union bound over $M + \binom{M}{2} \le M^2 = 2^{2r}$ events,
  $$\Pr[\mathcal{E}_0] \;\le\; 2^{2r} \exp\!\left(-\frac{2^n}{4c}\right) \;\le\; 2^{2n} \exp\!\bigl(-2^{7n/8 - 2}\bigr) \;<\; \frac{1}{4}$$
  (since for $n \ge 64$, $2^{7n/8 - 2} \ge 2^{54} \gg 2n\ln 2 + 2$).

- **$\mathcal{E}_1$ ($\mathbf{0}$ is isolated in $S$ by some certificate of size $\le k$):**
  If a certificate $C$ of size $\le k$ isolates $\mathbf{0}$ in $S$, then $C(x) = 0$ on its domain; extending $C$ arbitrarily with $0$s (possible since $k < 2^n$) produces a subset $D \subseteq \{0, 1\}^n$ of size exactly $k$ such that no $g_i$ ($i \in [M]$) is identically $0$ on $D$.
  Note the elementary inequality $1 - q \ge 4^{-q}$ for all $q \in [0, 1/2]$ (by concavity of $\phi(q) := 1 - q - 4^{-q}$, since $\phi''(q) = -(\ln 4)^2 4^{-q} < 0$ and $\phi(0) = \phi(1/2) = 0$). Hence
  $$(1 - q)^k \;\ge\; 4^{-q k} \;=\; 2^{-2 q k} \;\ge\; 2^{-2 \cdot \frac{1}{4c} \cdot c(r+1)} \;=\; 2^{-(r + 1)/2}.$$
  For any fixed $D \in \binom{\{0,1\}^n}{k}$,
  $$\Pr\bigl[\forall i \in [M],\; g_i|_D \not\equiv 0\bigr] \;=\; \bigl(1 - (1 - q)^k\bigr)^{2^r} \;\le\; \exp\!\bigl(-2^r \cdot 2^{-(r+1)/2}\bigr) \;=\; \exp\!\bigl(-2^{(r-1)/2}\bigr).$$
  By the union bound over $\binom{2^n}{k} \le 2^{nk} \le 2^{nc(r+1)} = 2^{X(r+1)}$ subsets $D$:
  $$\Pr[\mathcal{E}_1] \;\le\; \exp\!\Bigl(X(r + 1)\ln 2 - 2^{(r-1)/2}\Bigr).$$
  Since $r = \lceil 4\log_2 X \rceil$, we have $2^{(r-1)/2} \ge 2^{2\log_2 X - 1/2} = X^2 / \sqrt{2} > \frac{1}{2} X^2$, while $(r + 1)\ln 2 < (4\log_2 X + 2)\cdot 0.7 < 3\log_2 X + 2$. For $X \ge 128$, the function $h(X) := \frac{1}{2} X - 3\log_2 X - 2$ satisfies $h(128) = 64 - 21 - 2 = 41 > 1$ and $h'(X) = \frac{1}{2} - \frac{3}{X\ln 2} > 0$, so $X h(X) > 128 > \ln 4$. Hence $\Pr[\mathcal{E}_1] < \frac{1}{4}$.

- **$\mathcal{E}_2$ (there exists a nonempty subset $A \subseteq [M]$ of size $|A| \le s_{\max} := \lfloor m/2 \rfloor + 1$ such that no $x \in \{0, 1\}^n$ has $g_i(x) = 1$ for all $i \in A$):**
  For any fixed nonempty $A \subseteq [M]$ of size $s := |A| \le s_{\max}$, the $2^n$ events $\{\forall i \in A,\; g_i(x) = 1\}$ are mutually independent, each occurring with probability $q^s \ge q^{s_{\max}}$. Therefore
  $$\Pr\bigl[\nexists x \in \{0, 1\}^n : \forall i \in A,\; g_i(x) = 1\bigr] \;=\; \bigl(1 - q^s\bigr)^{2^n} \;\le\; \exp\!\bigl(-2^n q^{s_{\max}}\bigr).$$
  By the definition of $m$, $s_{\max} = \lfloor m/2 \rfloor + 1 \le \frac{n - 3\log_2 X}{\log_2(4c)} + 1$, so
  $$2^n q^{s_{\max}} \;=\; 2^{\,n - s_{\max}\log_2(4c)} \;\ge\; 2^{\,3\log_2 X - \log_2(4c)} \;=\; \frac{X^3}{4c} \;=\; \frac{n^3 c^2}{4}.$$
  The number of nonempty subsets $A \subseteq [M]$ of size $\le s_{\max}$ is at most $\sum_{s=1}^{s_{\max}} M^s \le 2 M^{s_{\max}} = 2^{r s_{\max} + 1}$ (as $M \ge 2$). Since $s_{\max} \le \frac{m}{2} + 1 \le n$ and $r \le n$, we have $(r s_{\max} + 1)\ln 2 \le (n^2 + 1)\ln 2 < n^2$. For $n \ge 64$ and $c \ge 2$, $\frac{n^3 c^2}{4} \ge n^3 \ge 64 n^2 > n^2 + \ln 4$. Hence
  $$\Pr[\mathcal{E}_2] \;\le\; \exp\!\Bigl((r s_{\max} + 1)\ln 2 - 2^n q^{s_{\max}}\Bigr) \;<\; \frac{1}{4}.$$

By the union bound, $\Pr[\mathcal{E}_0 \cup \mathcal{E}_1 \cup \mathcal{E}_2] < \frac{3}{4} < 1$, so there exists a fixed concept class $S = \{\mathbf{0}\} \cup \{g_1, \dots, g_M\}$ avoiding all three bad events.

We claim $S$ satisfies the theorem. First, by $\neg\mathcal{E}_0$, $|S| = M + 1$, so $k = \lfloor c\log_2 |S| \rfloor$. Now suppose for contradiction that for some $1 \le m' \le m$, there exist certificates $C_1, \dots, C_{m'}$ of size $\le k$ isolating functions $f_1, \dots, f_{m'} \in S$, and positive weights $w_1, \dots, w_{m'} > 0$, such that $\operatorname{MAJ}_w(f_1(x), \dots, f_{m'}(x)) = 0$ for all $x \in \{0, 1\}^n$.

By $\neg\mathcal{E}_1$, none of $f_1, \dots, f_{m'}$ equals $\mathbf{0}$, so each $f_\ell$ equals $g_{i_\ell}$ for some $i_\ell \in [M]$. Aggregate multiplicities by setting, for each distinct index $i \in \{i_1, \dots, i_{m'}\}$, $W_i := \sum_{\ell : i_\ell = i} w_\ell > 0$. Order these distinct indices $j_1, \dots, j_t$ ($1 \le t \le m' \le m$) so that $W_{j_1} \ge W_{j_2} \ge \dots \ge W_{j_t} > 0$, and let $s := \lfloor t/2 \rfloor + 1$ and $A := \{j_1, \dots, j_s\}$. Then $1 \le |A| = s \le \lfloor m/2 \rfloor + 1 = s_{\max}$.

Observe that $s > t - s$ (for even $t = 2u$, $s = u + 1 > u - 1 = t - s$; for odd $t = 2u + 1$, $s = u + 1 > u = t - s$). Since $W_{j_1} \ge \dots \ge W_{j_s} \ge W_{j_{s+1}} \ge \dots \ge W_{j_t} > 0$, we have
$$\sum_{a=1}^{s} W_{j_a} \;\ge\; s\,W_{j_s} \;>\; (t - s)\,W_{j_s} \;\ge\; \sum_{b=s+1}^{t} W_{j_b},$$
so $\sum_{i \in A} W_i > \frac{1}{2}\sum_{a=1}^t W_{j_a} = \frac{1}{2}\sum_{\ell=1}^{m'} w_\ell$. By $\neg\mathcal{E}_2$, there exists $x^* \in \{0, 1\}^n$ such that $g_i(x^*) = 1$ for every $i \in A$. At $x^*$, the total weight of $1$-votes is at least $\sum_{i \in A} W_i > \frac{1}{2}\sum_{\ell=1}^{m'} w_\ell$, forcing $\operatorname{MAJ}_w(f_1(x^*), \dots, f_{m'}(x^*)) = 1 \neq 0$ (regardless of tie-breaking!), contradiction! $\blacksquare$

---

## 4. Theorem 3 (Certificate-Size Optimality for Every $m \ge 1$)

**Theorem 3.** *For every integer $n \ge 1$ and every integer $s \in \{1, \dots, 2^n\}$, there exists a concept class $S \subseteq \{0, 1\}^{\{0, 1\}^n}$ of size $|S| = 2^s$ such that **every** certificate $C$ isolating **any** function $f \in S$ satisfies $|C| \ge s = \log_2 |S|$. In particular, no constant $c < 1$ suffices in $k = \lfloor c \log_2 |S| \rfloor$, regardless of how large $m$ is permitted to be.*

**Proof.** Fix any subset $T \subseteq \{0, 1\}^n$ of size $|T| = s$, and set $S := \{f : \{0, 1\}^n \to \{0, 1\} : f(x) = 0 \text{ for all } x \notin T\}$. Clearly $|S| = 2^s$. Let $f \in S$ and let $C$ be any certificate consistent with $f$ of size $|C| < s = |T|$. Then there exists $x_0 \in T$ with $C(x_0) = *$. Define $f' \in \{0, 1\}^{\{0, 1\}^n}$ by $f'(x_0) := 1 - f(x_0)$ and $f'(x) := f(x)$ for all $x \neq x_0$. Since $x_0 \in T$, we have $f' \in S$; since $C(x_0) = *$, $f'$ is consistent with $C$; and $f' \neq f$. Thus $\{f, f'\} \subseteq S[C]$, so $C$ does not isolate $f$. $\blacksquare$

---

## 5. Exact Comparison & Scope Boundaries

- **Simultaneous optimality for $k = O(\log |S|)$:** For every constant $c \ge 8$, Theorem 1 yields $m = O_c(n)$ while Theorem 2 forces $m = \Omega_c(n)$ (and Theorem 3 forces $k \ge \log_2 |S|$ for all $m \ge 1$).
- **Exact asymptotic tradeoff:** For all $c \in [8, 2^{n/8}]$ with $\log_2 c = o(n)$ (and $c \to \infty$), Theorems 1 and 2 yield
  $$\frac{2n - 6\log_2(nc)}{\log_2(4c)} - 1 \;<\; m^*(n, c) \;\le\; \frac{2n + 2}{\log_2(c/4)} + 1, \qquad\text{i.e.,}\qquad m^*(n, c) \;=\; \bigl(2 + o(1)\bigr)\frac{n}{\log_2 c}.$$
  *(Note: for $c = 2^{\varepsilon n}$ with $\varepsilon \in (0, 1/8]$, Theorems 1 and 2 still match up to a constant factor: $\frac{2(1 - 3\varepsilon)}{\varepsilon} \le m^*(n, c) \le \lceil \frac{2}{\varepsilon} \rceil + 1 = O(1/\varepsilon)$.)*
- **Not claimed:** The open problem on the *real-valued* majority-certificates lemma (`1004.0377v2` §9, ll. 3501–3504, asking whether the error tolerance $\alpha$ can depend only on $\varepsilon$ rather than $n$ or the fat-shattering dimension) is outside the scope of this proof.
- **Note on $S$ dependence in Theorem 2:** Theorem 2 constructs $S$ with $|S| = \Theta((nc)^4)$, which grows polynomially in $nc$ (hence $\log_2 |S| = O(\log(nc))$). We leave open whether $m = \Omega(n / \log c)$ also holds when $|S|$ is prescribed to be arbitrary (e.g., $|S| = 2^n$).
