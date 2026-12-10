# Tight Polytime Synchronized-Bit Complexity and Round-Communication Tradeoffs for `Strategy` and `Median`

## Abstract & Main Results

We resolve the open problem posed by Karolina Sołtys (*TAMC* 2011, `DOI:10.1007/978-3-642-20877-5_40`; `arXiv:1102.1208`, `median3.tex` §Conclusions L168–171), extending Russell Impagliazzo and Ryan Williams (*CCC* 2010, pp. 259–269, `DOI:10.1109/ccc.2010.32`), by establishing tight matching lower bounds for $\mathrm{Strategy}$ and $\mathrm{Median}$ in both the standard bounded-round communication model and the synchronized bit communication model, deterministically and with public-coin randomness, even for the single-bit Boolean versions $\mathrm{StrategyBit}$ and $\mathrm{Median} \bmod 2$.

Previously, Impagliazzo and Williams (*CCC* 2010) proved the general upper bound $PB(\Pi) = O\bigl(D(\Pi)/\log\log n\bigr)$ in the polytime synchronized bit model—yielding $PB(\mathrm{Median}) = O(\log n / \log\log n)$ and $PB(\mathrm{Strategy}) = O(\log n / \log\log n)$—while Sołtys (*TAMC* 2011) proved $PB(\mathrm{Median}) \neq O(\log^{1-\varepsilon} n)$ for every constant $\varepsilon > 0$. We close the remaining $\log^\varepsilon n$ vs. $\log\log n$ gap completely and unconditionally via a direct, self-contained round-elimination framework on alternating binary trees:

1. **Theorem 1 (Exact Deterministic Round-Communication Tradeoff for $\mathrm{StrategyBit}_H$ and $\mathrm{Strategy}_H$).**
   Let $H \ge 2$ and $R \ge 1$. Consider any deterministic $R$-round two-party protocol computing $\mathrm{StrategyBit}_H$ (the last bit of the reached leaf in a height-$H$ alternating binary tree of size $n = 2^{H+1} - 1$), allowing adaptive prefix-free per-round message lengths and one-sided output, with worst-case total communication $C$ bits. Then:
   - **(Adaptive total communication):**
     $$2R \log_2\!\left(\frac{C}{R} + 1\right) + 21R > H - 2, \qquad\text{hence}\qquad C + R > R \cdot 2^{\frac{H - 2}{2R} - \frac{21}{2}} = \Omega\!\left(R \cdot 2^{\frac{H}{2R}}\right).$$
   - **(Per-round budgets):** If round $r$ sends at most $B_r$ bits ($1 \le r \le R$), then
     $$\sum_{r=1}^{R} \bigl(2 \lceil \log_2(B_r + 1) \rceil + 19\bigr) \ge H - 2.$$
     In particular, if every round sends at most $B$ bits, then
     $$R \ge \frac{H - 2}{2 \lceil \log_2(B + 1) \rceil + 19} = \left(\frac{1}{2} - o(1)\right)\frac{H}{\log_2 B} \qquad (\text{as } H, B \to \infty).$$
   - **(Matching deterministic upper bound):** Conversely, for every $H \ge 1$ and $s \ge 0$, $\mathrm{Strategy}_H$ (outputting the full $H$-bit leaf index) is solved deterministically in $R = \lceil H / (2s + 1) \rceil$ rounds using at most $2^{s+1} - 1$ bits in Round 1 and $2^{s+1} + s - 1$ bits in every subsequent round. This achieves $C = O\bigl(R \cdot 2^{\frac{H}{2R}}\bigr)$ for every $R \in [1, H]$ and $R \le \bigl(\frac{1}{2} + o(1)\bigr)\frac{H}{\log_2 B}$ as $B \to \infty$ and $H/\log_2 B \to \infty$, matching the lower bound to the **exact leading constant $\frac{1}{2}$**.

2. **Theorem 2 (Public-Coin Randomized Round-Communication Tradeoff for $\mathrm{StrategyBit}_H$).**
   Let $H \ge 2$, $R \ge 1$, and $\varepsilon_0 \in [0, \frac{1}{4})$. Any public-coin randomized $R$-round protocol computing $\mathrm{StrategyBit}_H$ with worst-case error at most $\varepsilon_0$ and per-round communication budgets $B_1, \dots, B_R$ (with $C = \sum_{r=1}^R B_r$) satisfies, for every sequence of integers $s_1, \dots, s_R \ge 0$ with $2 \sum_{r=1}^R s_r + R + 3 \le H$,
   $$\sum_{r=1}^{R} \sqrt{\frac{\ln 2}{2} \cdot \frac{B_r}{2^{s_r}}} \ge \frac{1}{4} - \varepsilon_0.$$
   In particular, whenever $H \ge R + 3$, $C > \frac{(\frac{1}{4} - \varepsilon_0)^2}{\sqrt{2}\ln 2} \cdot \frac{2^{(H - 3)/(2R)}}{R}$. Moreover, for any $1/3$-error public-coin randomized $R$-round protocol for $\mathrm{StrategyBit}_H$ with a fixed alternating speaker schedule sending at most $B$ bits per round (via $7$-fold parallel amplification to error $\frac{379}{2187} < \frac{1}{4}$; if the starting speaker varies with public coins, prepending one empty round aligns all realizations to a fixed schedule in $R + 1$ rounds, replacing $R$ by $R + 1$ below),
   $$R \cdot \bigl(2 \lceil 2 \log_2 R + \log_2(B + 1) \rceil + 19\bigr) \ge H - 2, \qquad\text{so}\qquad R \ge \frac{H - 2}{4 \log_2 H + 2 \log_2(B + 1) + 21} = \Omega\!\left(\frac{H}{\log_2(H(B + 1))}\right).$$
   For adaptive randomized $R$-round protocols (with a fixed alternating speaker schedule) of worst-case total communication $C$, substituting $B = C$ yields $R \ge \frac{H - 2}{4 \log_2 H + 2 \log_2(C + 1) + 21}$.

3. **Theorem 3 (Tight Complexity of $\mathrm{Median}$, $\mathrm{Median} \bmod 2$, and Synchronized Bit Communication).**
   Consider $\mathrm{Median}$ on disjoint subsets $A, B \subseteq \{1, \dots, n\}$ (and equivalently on equal-sized disjoint subsets $|A| = |B| = m$ of $\{1, \dots, 4m\}$ with lower or upper median), and even the single-bit decision problem $\mathrm{Median} \bmod 2$.
   - **(Round-communication tradeoffs):** Setting $H = \lfloor \log_3(n / 2) \rfloor + 1 = \frac{\log_2 n}{\log_2 3} - O(1)$ (or $H = \lfloor \log_3 m \rfloor + 1$ for equal-sized sets of size $m$), every deterministic $R$-round protocol for $\mathrm{Median} \bmod 2$ with total communication $C$ satisfies $C + R = \Omega\bigl(R \cdot n^{\frac{1}{2(\log_2 3) R}}\bigr)$, and with at most $B \ge 1$ bits per round requires $R \ge \frac{H - 2}{2 \lceil \log_2(B+1) \rceil + 19} = \Omega(\log n / \log(B + 1))$. Every $1/3$-error public-coin randomized $R$-round protocol with at most $B \ge 1$ bits per round requires $R = \Omega\bigl(\log n / \log((B + 1) \log n)\bigr)$. When $B = O(\log n)$ (or $C = \mathrm{poly}(\log n)$), both models require $R = \Omega(\log n / \log \log n)$ rounds.
   - **(Synchronized bit communication tradeoffs & tight polytime complexity):** Every deterministic synchronized bit protocol for $\mathrm{Median}$ (even $\mathrm{Median} \bmod 2$) or $\mathrm{Strategy}$ of size $n$ running in $T \ge 1$ clock steps uses
     $$b \ge \frac{1}{2}\left(\frac{\lfloor \log_3(n/2) \rfloor - 1}{2 \lceil \log_2(\lceil \log_2 T \rceil + 5) \rceil + 19} - 2\right) = \Omega\!\left(\frac{\log n}{\log \log(T + 2)}\right)$$
     non-blank bits; every $1/3$-error randomized synchronized bit protocol uses $b = \Omega\bigl(\frac{\log n}{\log(\log(T + 2) \cdot \log n)}\bigr)$ non-blank bits. In particular, for all polynomial time bounds $T = \mathrm{poly}(n)$,
     $$PB(\mathrm{Median}) = PB(\mathrm{Median} \bmod 2) = PB(\mathrm{Strategy}) = PB(\mathrm{StrategyBit}) = \Theta\!\left(\frac{\log n}{\log \log n}\right),$$
     and the same tight $\Theta(\log n / \log \log n)$ bound holds in the bounded-error randomized synchronized bit model. Since $D(\mathrm{Median}) = \Theta(\log n)$, this proves that Impagliazzo and Williams's general bound $PB(\Pi) = O\bigl(D(\Pi)/\log\log n\bigr)$ (*CCC* 2010) is asymptotically unimprovable.

**Historical and Literature Candor.**
- *Pointer-Jumping Remark (`median3.tex` L107, L124–134):* As we verify explicitly in Section 6, after fixing a missing factor of $2$ in the binary-subtree height of Lemma 1 of Sołtys (*TAMC* 2011, `median3.tex` L107), Sołtys's own reduction from $k$-Pointer-Jumping via Nisan–Wigderson (*SIAM J. Comput.* 1993) **already** yields deterministic and randomized $PB(\mathrm{Median}) = \Omega(\log n / \log \log n)$ when evaluated at $r(m) = c \frac{\log m}{\log \log m}$ for a small constant $c > 0$ (e.g., $k = \lfloor N^{1/5} \rfloor$ and $c < 1/10$; or in her $m = N^k$ formulation at $k = \sqrt{N / \log N}$ for $c < 1/2$). In `median3.tex` L134, Sołtys mistakenly tested only the leading coefficient $c = 1$, for which one of the two inequalities indeed always holds. Our direct KL-divergence/Pinsker round-elimination theorems are strictly stronger and completely self-contained (requiring no external Pointer-Jumping lower bounds from Nisan–Wigderson 1993, Ponzio–Radhakrishnan–Venkatesh 2001, Yehudayoff 2020, or Mao–Yang–Zhang 2025): they yield the **exact leading constant $\frac{1}{2}$** in deterministic round complexity, the **tight factor of $R$** in $C + R = \Omega(R \cdot 2^{H/(2R)})$ even for adaptive round lengths, explicit non-asymptotic bounds for all $(H, R, B, T)$, and apply directly to the single-bit Boolean functions $\mathrm{StrategyBit}_H$ and $\mathrm{Median} \bmod 2$.
- *Distinction from Random-Partition Median:* Beame, Liew, and Pătraşcu (*ICALP* 2015, `arXiv:1505.00090`, Theorem 2) proved a lower bound of $\Omega(\log \log_m n) = \Omega(\log \log n)$ rounds (for $m \ge \log n$ bits per message) for **randomly partitioned** $\mathrm{MedianBit}$ (applied to oblivious branching programs and random-order streaming). In contrast, our fixed-partition lower bound $\Omega(\log n / \log \log n)$ is exponentially larger and matches the worst-case two-party upper bound.

---

## 1. Formal Definitions and Self-Contained Information-Theoretic Preliminaries

### 1.1 The $\mathrm{Strategy}_H$ and $\mathrm{StrategyBit}_H$ Problems

For an integer $H \ge 1$, let $T_H$ be the complete rooted binary tree of height $H$. Vertices at depth $d \in \{0, 1, \dots, H\}$ are indexed by binary strings $w \in \{0, 1\}^d$: the root is the empty string $\lambda$ at depth $0$, the children of $w$ are $w0$ and $w1$, and the leaves are $\{0, 1\}^H$. Thus $T_H$ has $n = 2^{H+1} - 1$ vertices ($2^H - 1$ internal vertices and $2^H$ leaves).

Partition the internal vertices of $T_H$ by depth parity:
$$V_{\mathrm{even}}(T_H) := \bigcup_{0 \le 2j < H} \{0, 1\}^{2j}, \qquad V_{\mathrm{odd}}(T_H) := \bigcup_{0 \le 2j + 1 < H} \{0, 1\}^{2j+1}.$$
Let $\mathcal{X}_H := \{0, 1\}^{V_{\mathrm{even}}(T_H)}$ and $\mathcal{Y}_H := \{0, 1\}^{V_{\mathrm{odd}}(T_H)}$. Player $0$ (Alice) receives $x \in \mathcal{X}_H$ and Player $1$ (Bob) receives $y \in \mathcal{Y}_H$. *(In Sołtys's Definition 1, Alice holds odd depths and Bob holds even depths; swapping player names leaves all communication and round complexities unchanged.)* Starting at $u_0 := \lambda$, define recursively $u_{d+1} := u_d \, b_d$ for $d = 0, \dots, H - 1$, where $b_d := x(u_d)$ for even $d$ and $b_d := y(u_d)$ for odd $d$. Define:
$$\mathrm{Strategy}_H(x, y) := u_H = (b_0, b_1, \dots, b_{H-1}) \in \{0, 1\}^H, \qquad \mathrm{StrategyBit}_H(x, y) := b_{H-1} \in \{0, 1\}.$$
Identifying $\{0, 1\}^H$ with $\{0, \dots, 2^H - 1\}$ in binary, $\mathrm{StrategyBit}_H(x, y) = \mathrm{Strategy}_H(x, y) \bmod 2$.

### 1.2 Alternating Bounded-Round Communication Protocols

We formulate bounded-round protocols inductively so that both **adaptive prefix-free round lengths** and **one-sided output** (the stronger model in which only one designated player must compute the output from the transcript and their own private input) are covered directly:

- A **$0$-round deterministic protocol** $\Pi$ on $\mathcal{X} \times \mathcal{Y}$ specifies an outputting player $p \in \{0, 1\}$ and either a function $g_0 : \mathcal{X} \to \{0, 1\}$ (if $p = 0$) or $g_1 : \mathcal{Y} \to \{0, 1\}$ (if $p = 1$). Its communication cost is $0$.
- For $R \ge 1$, an **$R$-round deterministic protocol** $\Pi$ on $\mathcal{X} \times \mathcal{Y}$ with starting speaker $p \in \{0, 1\}$ specifies:
  1. a finite nonempty prefix-free set $\mathcal{M}_1 \subseteq \{0, 1\}^*$ of Round-$1$ messages (allowing $\mathcal{M}_1 = \{\lambda\}$, a single $0$-bit empty message) together with a message function $\Pi_1$ mapping Player $p$'s input to $\mathcal{M}_1$;
  2. for each $m_1 \in \mathcal{M}_1$, an $(R - 1)$-round deterministic protocol $\Pi^{(m_1)}$ (with starting speaker $1 - p$ if $R \ge 2$).

Every standard Yao deterministic binary communication tree of depth $C$ with at most $R - 1$ speaker alternations along every root-to-leaf path is an $R$-round protocol in this sense: consecutive nodes owned by the same player form a binary tree whose leaves define a prefix-free set of round messages, any path ending in fewer than $R$ alternations is padded with empty rounds $\mathcal{M}_r = \{\lambda\}$, and a constant leaf output is a special case of a $0$-round protocol.
- The **worst-case total communication** of $\Pi$ is $C := \max_{(x, y) \in \mathcal{X} \times \mathcal{Y}} \sum_{r=1}^R |m_r(x, y)|$, where $m_r(x, y)$ is the Round-$r$ message sent on input $(x, y)$.
- We say $\Pi$ has **per-round budgets $(B_1, \dots, B_R)$** (with integers $B_r \ge 0$) if every Round-$r$ message set $\mathcal{M}_r$ encountered in $\Pi$ either consists of binary strings of length at most $B_r$ (prefix-free) or has cardinality $|\mathcal{M}_r| \le 2^{B_r}$ (which trivially encodes into fixed-length $B_r$-bit strings).
- A **public-coin randomized $R$-round protocol** with worst-case error $\le \varepsilon_0$ is a probability distribution over deterministic $R$-round protocols (each satisfying the same round and communication bounds) such that $\Pr_{\Pi}[\Pi(x, y) \neq f(x, y)] \le \varepsilon_0$ for every $(x, y) \in \mathcal{X} \times \mathcal{Y}$.

### 1.3 Elementary Information-Theoretic Tools

All logarithms $\log_2$ are base $2$, and $\ln$ denotes the natural logarithm. For a random variable $Z$ with distribution $P$ on a finite set $\Omega$, write $H(Z) = H(P) := -\sum_{\omega \in \operatorname{supp}(P)} P(\omega) \log_2 P(\omega)$ for its Shannon entropy, $U_\Omega$ for the uniform distribution on $\Omega$, and define its **deficiency** (base-$2$ KL divergence from uniform) by
$$\operatorname{def}(P) = \operatorname{def}(Z) := D_{\mathrm{KL}}(P \| U_\Omega) = \log_2 |\Omega| - H(P) \ge 0.$$
More generally, for distributions $P, Q$ on $\Omega$ with $\operatorname{supp}(P) \subseteq \operatorname{supp}(Q)$,
$$D_{\mathrm{KL}}(P \| Q) := \sum_{\omega \in \operatorname{supp}(P)} P(\omega) \log_2 \frac{P(\omega)}{Q(\omega)}, \qquad \|P - Q\|_{\mathrm{TV}} := \frac{1}{2} \sum_{\omega \in \Omega} |P(\omega) - Q(\omega)| = \sum_{\omega : P(\omega) > Q(\omega)} \bigl(P(\omega) - Q(\omega)\bigr).$$

**Proposition 1.1 (Pinsker's Inequality and Rational Bound on $\ln 2$).**
1. For any probability distributions $P, Q$ on a finite set $\Omega$ with $\operatorname{supp}(P) \subseteq \operatorname{supp}(Q)$,
   $$\|P - Q\|_{\mathrm{TV}} \le \sqrt{\frac{\ln 2}{2} \, D_{\mathrm{KL}}(P \| Q)}.$$
2. For every function $e : \Omega \to [0, 1]$, $\bigl|\mathbb{E}_P[e] - \mathbb{E}_Q[e]\bigr| \le \|P - Q\|_{\mathrm{TV}}$.
3. $\ln 2 < \frac{7}{10}$.

*Proof.*
(1) Let $E := \{\omega \in \Omega : P(\omega) > Q(\omega)\}$, $p := P(E)$, and $q := Q(E)$, so $\|P - Q\|_{\mathrm{TV}} = p - q \ge 0$. If $p = q$ (or $q \in \{0, 1\}$ with $p = q$), the inequality is trivial; otherwise $0 < q < p \le 1$ (since $\operatorname{supp}(P) \subseteq \operatorname{supp}(Q)$ ensures $q > 0$ whenever $p > 0$, and if $q = 1$ then $p \le 1 = q$). By convexity of $\phi(t) = t \ln t$ on $[0, \infty)$ (log-sum inequality),
$$\sum_{\omega \in E} P(\omega) \ln \frac{P(\omega)}{Q(\omega)} = \sum_{\omega \in E} Q(\omega)\,\phi\!\left(\frac{P(\omega)}{Q(\omega)}\right) \ge Q(E)\,\phi\!\left(\frac{P(E)}{Q(E)}\right) = p \ln \frac{p}{q},$$
and similarly over $E^c$, giving $(\ln 2) D_{\mathrm{KL}}(P \| Q) \ge p \ln \frac{p}{q} + (1 - p) \ln \frac{1 - p}{1 - q}$ (with $0 \ln 0 = 0$). For fixed $q \in (0, 1)$, consider $f(x) := x \ln \frac{x}{q} + (1 - x) \ln \frac{1 - x}{1 - q} - 2(x - q)^2$ on $(0, 1)$. Then $f(q) = 0$, $f'(x) = \ln \frac{x}{q} - \ln \frac{1 - x}{1 - q} - 4(x - q)$ satisfies $f'(q) = 0$, and
$$f''(x) = \frac{1}{x} + \frac{1}{1 - x} - 4 = \frac{(1 - 2x)^2}{x(1 - x)} \ge 0 \qquad \forall x \in (0, 1).$$
Hence $f(x) \ge 0$ on $(0, 1)$, and by continuity at $x = 1$, $f(p) \ge 0$. Thus $(\ln 2) D_{\mathrm{KL}}(P \| Q) \ge 2(p - q)^2 = 2 \|P - Q\|_{\mathrm{TV}}^2$, yielding (1).

(2) Since $\sum_{\omega} (P(\omega) - Q(\omega)) = 0$ and $0 \le e(\omega) \le 1$,
$$\mathbb{E}_P[e] - \mathbb{E}_Q[e] = \sum_{\omega \in E} (P(\omega) - Q(\omega))\,e(\omega) + \sum_{\omega \notin E} (P(\omega) - Q(\omega))\,e(\omega) \le \sum_{\omega \in E} (P(\omega) - Q(\omega)) = \|P - Q\|_{\mathrm{TV}},$$
and applying the same inequality to $1 - e$ yields $|\mathbb{E}_P[e] - \mathbb{E}_Q[e]| \le \|P - Q\|_{\mathrm{TV}}$.

(3) Truncating the power series of $e^{7/10} = \sum_{k=0}^{\infty} \frac{(7/10)^k}{k!}$ at $k = 3$ gives
$$e^{7/10} > 1 + \frac{7}{10} + \frac{49}{200} + \frac{343}{6000} = \frac{12013}{6000} > 2,$$
whence $\ln 2 < \frac{7}{10}$. $\square$

**Proposition 1.2 (Deficiency Identities and Prefix-Free Entropy Bound).**
1. *(Chain rule)* For random variables $(A, B)$ on $\Omega_A \times \Omega_B$, $\operatorname{def}(A, B) = \operatorname{def}(A) + \mathbb{E}_{a}[\operatorname{def}(B \mid A = a)] \ge \mathbb{E}_{a}[\operatorname{def}(B \mid A = a)]$, and $\operatorname{def}(A) \le \operatorname{def}(A, B)$.
2. *(Superadditivity)* For random variables $(Z_1, \dots, Z_K)$ on $\Omega_1 \times \dots \times \Omega_K$, subadditivity $H(Z_1, \dots, Z_K) \le \sum_{i=1}^K H(Z_i)$ yields $\sum_{i=1}^K \operatorname{def}(Z_i) \le \operatorname{def}(Z_1, \dots, Z_K)$.
3. *(Conditioning on a deterministic function)* If $M = \psi(X)$, then $H(X \mid M) = H(X, M) - H(M) = H(X) - H(M)$, so $\mathbb{E}_{m}[\operatorname{def}(X \mid M = m)] = \operatorname{def}(X) + H(M)$.
4. *(Prefix-free entropy bound)* If $M$ takes values in a finite prefix-free set $\mathcal{M} \subseteq \{0, 1\}^*$, then $H(M) \le \mathbb{E}[|M|]$.
5. *(Product KL divergence)* For product distributions $P \times Q$ and $U_1 \times U_2$, $D_{\mathrm{KL}}(P \times Q \| U_1 \times U_2) = \operatorname{def}(P) + \operatorname{def}(Q)$.

*Proof.* (1)–(3) and (5) follow directly from the chain rule, nonnegativity, and subadditivity of Shannon entropy. For (4), Kraft's inequality gives $\sum_{m \in \mathcal{M}} 2^{-|m|} \le 1$ (including the degenerate case $\mathcal{M} = \{\lambda\}$, where $2^0 = 1$). By concavity of $\log_2$ (Jensen's inequality),
$$H(M) - \mathbb{E}[|M|] = \sum_{m \in \operatorname{supp}(M)} P(m) \log_2 \frac{2^{-|m|}}{P(m)} \le \log_2 \left(\sum_{m \in \operatorname{supp}(M)} 2^{-|m|}\right) \le \log_2 1 = 0. \qquad \square$$

---

## 2. Base Case and Balanced Reachability Structure

**Lemma 2.1 ($0$-Round Base Case).**
Let $H \ge 2$, and let $(X, Y) \sim U_{\mathcal{X}_H} \times U_{\mathcal{Y}_H}$. For every deterministic $0$-round protocol $\Pi$ (whether Player $0$ outputs $g_0(X)$ or Player $1$ outputs $g_1(Y)$),
$$\Pr_{X, Y}\bigl[\Pi(X, Y) \neq \mathrm{StrategyBit}_H(X, Y)\bigr] \ge \frac{1}{4}.$$

*Proof.* Let $q \in \{0, 1\}$ be the player who owns depth $H - 1$ (so $q = 0$ if $H - 1$ is even and $q = 1$ if $H - 1$ is odd), and let $p \in \{0, 1\}$ be the player who outputs in $\Pi$.

- *Case 1: $p \neq q$.* Condition on all of Player $p$'s input and all of Player $q$'s input at depths strictly less than $H - 1$. This uniquely determines the vertex $u_{H-1}$ reached at depth $H - 1$, as well as Player $p$'s output $\Pi(X, Y)$. Conditioned on these variables, the bit at $u_{H-1}$ (owned by Player $q$) remains uniformly distributed on $\{0, 1\}$, so the conditional error probability is $\frac{1}{2}$. Averaging gives $\Pr[\Pi(X, Y) \neq \mathrm{StrategyBit}_H(X, Y)] = \frac{1}{2} \ge \frac{1}{4}$.

- *Case 2: $p = q$.* Since $H \ge 2$, depth $H - 2 \ge 0$ exists and is owned by the other player $1 - p$. Write $Z_{\mathrm{all}}$ for Player $p$'s entire input, $W_{< H-2}$ for Player $(1 - p)$'s input at depths strictly less than $H - 2$, and $W_{H-2}$ for Player $(1 - p)$'s bits at depth $H - 2$.
  First condition on $Z_{< H-2}$ (Player $p$'s bits at depths $< H - 2$) and $W_{< H-2}$: this uniquely determines the vertex $u_{H-2}$ reached at depth $H - 2$, and hence its two children $u_{H-2}0, u_{H-2}1$ at depth $H - 1$ (both owned by Player $p$). Since the bits $Z(u_{H-2}0)$ and $Z(u_{H-2}1)$ are independent uniform bits independent of $(Z_{< H-2}, W_{< H-2})$, the event $E_{\neq} := \{Z(u_{H-2}0) \neq Z(u_{H-2}1)\}$ has probability $\frac{1}{2}$.
  Now condition further on the entire tuple $(Z_{\mathrm{all}}, W_{< H-2})$ such that $E_{\neq}$ holds. This fixes Player $p$'s output $\Pi(X, Y)$ and fixes $\{Z(u_{H-2}0), Z(u_{H-2}1)\} = \{0, 1\}$, while Player $(1 - p)$'s bit $W_{H-2}(u_{H-2})$ remains uniformly distributed on $\{0, 1\}$ and independent of $(Z_{\mathrm{all}}, W_{< H-2})$. Hence $\mathrm{StrategyBit}_H(X, Y) = Z\bigl(u_{H-2}\, W_{H-2}(u_{H-2})\bigr)$ is uniform on $\{0, 1\}$ conditioned on $(Z_{\mathrm{all}}, W_{< H-2}) \in E_{\neq}$, giving conditional error probability $\frac{1}{2}$. Therefore,
  $$\Pr_{X, Y}\bigl[\Pi(X, Y) \neq \mathrm{StrategyBit}_H(X, Y)\bigr] \ge \Pr[E_{\neq}] \cdot \frac{1}{2} = \frac{1}{4}. \qquad \square$$

Now fix an integer $s \ge 0$ with $2s + 1 < H$, and partition $T_H$ at depth $2s + 1$:
- Let $T_{\mathrm{top}}$ denote the top $2s + 1$ layers (depths $0, 1, \dots, 2s$), with $X_{\mathrm{top}} \in \{0, 1\}^{V_{\mathrm{even}}(T_{\mathrm{top}})}$ (depths $0, 2, \dots, 2s$) and $Y_{\mathrm{top}} \in \{0, 1\}^{V_{\mathrm{odd}}(T_{\mathrm{top}})}$ (depths $1, 3, \dots, 2s - 1$).
- Let $L_{2s+1} := \{0, 1\}^{2s+1}$ be the set of $2^{2s+1}$ vertices at depth $2s + 1$. For each $v \in L_{2s+1}$, let $T_v$ be the complete binary subtree of height $H' := H - (2s + 1)$ rooted at $v$. Notice that $v$ has **odd** depth $2s + 1$, so Player $1$ owns relative even depths of $T_v$ (including the root $v$) and Player $0$ owns relative odd depths of $T_v$. Write $X^{(v)}, Y^{(v)}$ for Player $0$'s and Player $1$'s bits inside $T_v$, and $X_{\mathrm{bot}} := (X^{(v)})_{v \in L_{2s+1}}$, $Y_{\mathrm{bot}} := (Y^{(v)})_{v \in L_{2s+1}}$.
- Let $V(x_{\mathrm{top}}, y_{\mathrm{top}}) \in L_{2s+1}$ be the unique depth-$(2s + 1)$ vertex reached from $\lambda$ under $(x_{\mathrm{top}}, y_{\mathrm{top}})$, and let $R(x_{\mathrm{top}}) := \{V(x_{\mathrm{top}}, y_{\mathrm{top}}) : y_{\mathrm{top}} \in \mathcal{Y}_{\mathrm{top}}\}$.

**Lemma 2.2 (Balanced Reachability and Listener Deficiency).**
For every $s \ge 0$ with $2s + 1 < H$ and every fixed $x_{\mathrm{top}} \in \mathcal{X}_{\mathrm{top}}$:
1. $|R(x_{\mathrm{top}})| = 2^s$, and every $v \in R(x_{\mathrm{top}})$ has the exact same number of preimages $\bigl|\{y_{\mathrm{top}} \in \mathcal{Y}_{\mathrm{top}} : V(x_{\mathrm{top}}, y_{\mathrm{top}}) = v\}\bigr| = |\mathcal{Y}_{\mathrm{top}}| / 2^s$.
2. For any probability distribution $Q$ on $\mathcal{Y}_H$, letting $Y \sim Q$, $Q_V$ be the distribution of $V := V(x_{\mathrm{top}}, Y_{\mathrm{top}})$ on $R(x_{\mathrm{top}})$, and $Q^{(v)}_{x_{\mathrm{top}}}$ be the marginal distribution of $Y^{(v)}$ conditioned on $V = v$ (for $v \in \operatorname{supp}(Q_V)$),
   $$\operatorname{def}(Q_V) + \mathbb{E}_{v \sim Q_V}\!\left[\operatorname{def}\bigl(Q^{(v)}_{x_{\mathrm{top}}}\bigr)\right] \le \operatorname{def}(Q).$$

*Proof.*
(1) We induct on $s \ge 0$. For $s = 0$, $V(x_{\mathrm{top}}, y_{\mathrm{top}}) = x_{\mathrm{top}}(\lambda)$ is a single vertex in $L_1$ and $\mathcal{Y}_{\mathrm{top}}$ is empty (size $1$), so $|R(x_{\mathrm{top}})| = 1 = 2^0$ and the preimage count is $1$. For the step $s - 1 \to s$, by induction the path reaches a vertex $w$ in a set $R_{2s-1}$ of size $2^{s-1}$ at depth $2s - 1$, where each $w \in R_{2s-1}$ depends only on Player $1$'s $s - 1$ bits along the path to $w$. At depth $2s - 1$ (owned by Player $1$), the independent bit $y_{\mathrm{top}}(w) \in \{0, 1\}$ splits each $w$ into its two distinct children $w0, w1$ at depth $2s$; then $x_{\mathrm{top}}$ deterministically chooses one child of each, yielding $2 \cdot 2^{s-1} = 2^s$ distinct vertices in $L_{2s+1}$. Each $v \in R(x_{\mathrm{top}})$ fixes precisely the $s$ bits of $y_{\mathrm{top}}$ on the root-to-$v$ path and leaves all remaining $|V_{\mathrm{odd}}(T_{\mathrm{top}})| - s$ bits of $y_{\mathrm{top}}$ completely unconstrained, giving exactly $|\mathcal{Y}_{\mathrm{top}}| / 2^s$ preimages per $v$.

(2) Since $V = V(x_{\mathrm{top}}, Y_{\mathrm{top}})$ is a deterministic function of $Y$, $H(Y) = H(V) + H(Y \mid V)$. By (1), for every $v \in R(x_{\mathrm{top}})$, the set $\Omega_v := \{y \in \mathcal{Y}_H : V(x_{\mathrm{top}}, y_{\mathrm{top}}) = v\}$ is a Cartesian product $S_v \times \mathcal{Y}^{(v)} \times \mathcal{Y}^{(-v)}$ of cardinality $|\Omega_v| = |\mathcal{Y}_H| / 2^s$. Subtracting $H(V) + H(Y \mid V)$ from $\log_2 |\mathcal{Y}_H| = s + \log_2(|\mathcal{Y}_H| / 2^s)$ gives
$$\operatorname{def}(Q) = \bigl(s - H(V)\bigr) + \mathbb{E}_{v \sim Q_V}\!\left[\log_2 |\Omega_v| - H(Y \mid V = v)\right] = \operatorname{def}(Q_V) + \mathbb{E}_{v \sim Q_V}\!\left[\operatorname{def}(Y \mid V = v)\right],$$
where $\operatorname{def}(Y \mid V = v)$ is measured on $\Omega_v$. Since $\Omega_v = \mathcal{Y}^{(v)} \times (S_v \times \mathcal{Y}^{(-v)})$, Proposition 1.2(1) yields $\operatorname{def}(Q^{(v)}_{x_{\mathrm{top}}}) = \operatorname{def}(Y^{(v)} \mid V = v) \le \operatorname{def}(Y \mid V = v)$ for every $v \in \operatorname{supp}(Q_V)$. Taking expectation over $v \sim Q_V$ completes the proof. $\square$

---

## 3. Proof of Theorem 1 (Deterministic Exact Tradeoff)

### 3.1 The Deterministic KL-Potential Round Elimination Lemma

**Lemma 3.1 (Deterministic KL-Potential Round Elimination).**
Let $H \ge 2$ and $R \ge 1$. Let $\Pi$ be a deterministic $R$-round protocol for $\mathrm{StrategyBit}_H$ in which Player $0$ speaks first (matching the root owner of $T_H$) with worst-case total communication $C$. Let $P$ on $\mathcal{X}_H$ and $Q$ on $\mathcal{Y}_H$ be probability distributions satisfying:
1. $\Pi(x, y) = \mathrm{StrategyBit}_H(x, y)$ for **every** $(x, y) \in \operatorname{supp}(P) \times \operatorname{supp}(Q)$;
2. $\operatorname{def}(P) \le \alpha$ and $\operatorname{def}(Q) \le \beta$, where $\alpha \ge 0$ and $0 \le \beta \le \frac{1}{32}$.

Then there exists a Round-$1$ message $m_1^* \in \mathcal{M}_1$ of length $\ell^* := |m_1^*| \in \{0, 1, \dots, C\}$ (and if $\Pi$ has Round-$1$ budget $B_1$, then $\ell^* \le B_1$) such that, for **every** integer $s \ge 0$ with $H' := H - (2s + 1) \ge 2$, there exist:
- a deterministic $(R - 1)$-round protocol $\Pi'$ on $T_{H'}$ (with Player $1$ owning the root of $T_{H'}$ and speaking first if $R \ge 2$) of worst-case total communication at most $C - \ell^*$ (and per-round budgets $B_2, \dots, B_R$ if $\Pi$ has per-round budgets $B_1, \dots, B_R$),
- distributions $Q'$ on Player $1$'s inputs in $T_{H'}$ and $P'$ on Player $0$'s inputs in $T_{H'}$,

such that:
1. $\Pi'(y', x') = \mathrm{StrategyBit}_{H'}(y', x')$ for **every** $(y', x') \in \operatorname{supp}(Q') \times \operatorname{supp}(P')$;
2. $\operatorname{def}(Q') \le \frac{8}{3} \beta$;
3. $\operatorname{def}(P') \le \frac{16}{3} \cdot \frac{\alpha + \ell^*}{2^s}$.

*Proof.*
**Step 1 (Choosing $m_1^*$ before $s$ via Kraft averaging).**
Let $X \sim P$ and $M_1 := \Pi_1(X) \in \mathcal{M}_1$. By Proposition 1.2(3)–(4) (since $\mathcal{M}_1$ is prefix-free),
$$\mathbb{E}_{m_1 \sim M_1}\!\bigl[\operatorname{def}(X \mid M_1 = m_1)\bigr] = \operatorname{def}(P) + H(M_1) \le \alpha + \mathbb{E}\bigl[|M_1|\bigr].$$
Therefore $\mathbb{E}_{m_1 \sim M_1}\bigl[\operatorname{def}(X \mid M_1 = m_1) - (\alpha + |m_1|)\bigr] \le 0$. Since the distribution of $M_1$ is supported on $\operatorname{supp}(M_1) \subseteq \mathcal{M}_1$, there exists $m_1^* \in \operatorname{supp}(M_1)$ such that, setting $\ell^* := |m_1^*|$,
$$\operatorname{def}(X \mid M_1 = m_1^*) \le \alpha + \ell^*. \tag{1}$$
Notice that $\ell^* \le C$ (and $\ell^* \le B_1$ whenever Round $1$ has budget $B_1$, encoding an alphabet of size $\le 2^{B_1}$ as fixed-length $B_1$-bit strings if needed), and $m_1^*$ has been chosen **prior to** fixing $s$.

**Step 2 (Choosing $x_{\mathrm{top}}^*$ at depth $2s + 1$).**
Now let $s \ge 0$ be any integer with $H' := H - (2s + 1) \ge 2$, and decompose $X = (X_{\mathrm{top}}, X_{\mathrm{bot}})$ at depth $2s + 1$. By Proposition 1.2(1) applied to the conditional distribution of $X$ given $M_1 = m_1^*$,
$$\mathbb{E}_{x_{\mathrm{top}} \sim P_{X_{\mathrm{top}} \mid M_1 = m_1^*}}\!\bigl[\operatorname{def}(X_{\mathrm{bot}} \mid X_{\mathrm{top}} = x_{\mathrm{top}}, M_1 = m_1^*)\bigr] \le \operatorname{def}(X \mid M_1 = m_1^*) \le \alpha + \ell^*.$$
Fix $x_{\mathrm{top}}^* \in \operatorname{supp}(P_{X_{\mathrm{top}} \mid M_1 = m_1^*})$ minimizing this conditional deficiency; then $\Pr_P[X_{\mathrm{top}} = x_{\mathrm{top}}^*, M_1 = m_1^*] > 0$, and for $P^{(v)} := P_{X^{(v)} \mid X_{\mathrm{top}} = x_{\mathrm{top}}^*, M_1 = m_1^*}$ ($v \in L_{2s+1}$), Proposition 1.2(1)–(2) gives
$$\sum_{v \in R(x_{\mathrm{top}}^*)} \operatorname{def}\bigl(P^{(v)}\bigr) \le \operatorname{def}\!\left((X^{(v)})_{v \in R(x_{\mathrm{top}}^*)} \;\middle|\; X_{\mathrm{top}} = x_{\mathrm{top}}^*, M_1 = m_1^*\right) \le \operatorname{def}(X_{\mathrm{bot}} \mid X_{\mathrm{top}} = x_{\mathrm{top}}^*, M_1 = m_1^*) \le \alpha + \ell^*. \tag{2}$$

**Step 3 (Heavy-vertex truncation on $R(x_{\mathrm{top}}^*)$).**
Let $Y \sim Q$ and $V := V(x_{\mathrm{top}}^*, Y_{\mathrm{top}}) \in R(x_{\mathrm{top}}^*)$ with distribution $Q_V$. By Lemma 2.2(2),
$$\operatorname{def}(Q_V) \le \beta \qquad\text{and}\qquad \sum_{v \in \operatorname{supp}(Q_V)} Q_V(v)\,\operatorname{def}\bigl(Q^{(v)}_{x_{\mathrm{top}}^*}\bigr) \le \beta. \tag{3}$$
Let $U$ denote the uniform distribution on $R(x_{\mathrm{top}}^*)$ (so $U(v) = 2^{-s}$ by Lemma 2.2(1)), and define the good vertex set
$$G := \left\{v \in R(x_{\mathrm{top}}^*) : 0 < Q_V(v) \le \frac{2}{2^s}\right\}.$$
Every $v \in R(x_{\mathrm{top}}^*) \setminus G$ either satisfies $Q_V(v) = 0$ or $Q_V(v) > 2 U(v)$; in the latter case $Q_V(v) - U(v) > \frac{1}{2} Q_V(v)$. Summing over all $v \notin G$,
$$1 - Q_V(G) = \sum_{v : Q_V(v) > 2 U(v)} Q_V(v) \le 2 \sum_{v : Q_V(v) > U(v)} \bigl(Q_V(v) - U(v)\bigr) = 2 \|Q_V - U\|_{\mathrm{TV}}.$$
By Proposition 1.1(1) & (3), since $\beta \le \frac{1}{32}$,
$$2 \|Q_V - U\|_{\mathrm{TV}} \le 2 \sqrt{\frac{\ln 2}{2} \operatorname{def}(Q_V)} \le \sqrt{2 \cdot \frac{7}{10} \cdot \frac{1}{32}} = \sqrt{\frac{7}{160}} < \sqrt{\frac{1}{16}} = \frac{1}{4}.$$
Hence $Q_V(G) > \frac{3}{4} > 0$, so $G$ is nonempty.

**Step 4 (Weighted averaging on $G$ to choose $v^*$).**
Define the probability distribution $w(v) := Q_V(v) / Q_V(G)$ on $G$, and abbreviate $a(v) := \operatorname{def}(P^{(v)}) \ge 0$ and $b(v) := \operatorname{def}(Q^{(v)}_{x_{\mathrm{top}}^*}) \ge 0$ for $v \in G$ (well-defined since $Q_V(v) > 0$ on $G$). Using $Q_V(G) > \frac{3}{4}$, $Q_V(v) \le 2/2^s$ on $G$, (2), and (3):
$$\sum_{v \in G} w(v)\, a(v) = \frac{1}{Q_V(G)} \sum_{v \in G} Q_V(v)\, a(v) \le \frac{4}{3} \cdot \frac{2}{2^s} \sum_{v \in R(x_{\mathrm{top}}^*)} a(v) \le \frac{8}{3} \cdot \frac{\alpha + \ell^*}{2^s},$$
$$\sum_{v \in G} w(v)\, b(v) = \frac{1}{Q_V(G)} \sum_{v \in G} Q_V(v)\, b(v) \le \frac{4}{3} \sum_{v \in \operatorname{supp}(Q_V)} Q_V(v)\, b(v) \le \frac{4}{3} \beta.$$
We find $v^* \in G$ satisfying $a(v^*) \le \frac{16}{3} \frac{\alpha + \ell^*}{2^s}$ and $b(v^*) \le \frac{8}{3} \beta$ in all cases:
- If $\beta = 0$, then $b(v) = 0$ for every $v \in G$ (since $w(v) > 0$), so choosing $v^* \in G$ minimizing $a(v)$ gives $a(v^*) \le \frac{8}{3}\frac{\alpha + \ell^*}{2^s}$ and $b(v^*) = 0$.
- If $\beta > 0$ and $\alpha + \ell^* = 0$, then $a(v) = 0$ for every $v \in G$, so choosing $v^* \in G$ minimizing $b(v)$ gives $a(v^*) = 0$ and $b(v^*) \le \frac{4}{3} \beta$.
- If $\beta > 0$ and $\alpha + \ell^* > 0$, define $F(v) := \frac{a(v)}{\frac{16}{3}(\alpha + \ell^*)/2^s} + \frac{b(v)}{\frac{8}{3}\beta}$. Then $\sum_{v \in G} w(v) F(v) \le \frac{1}{2} + \frac{1}{2} = 1$, so there exists $v^* \in G$ with $F(v^*) \le 1$, implying both $a(v^*) \le \frac{16}{3} \frac{\alpha + \ell^*}{2^s}$ and $b(v^*) \le \frac{8}{3} \beta$.

**Step 5 (Constructing $\Pi'$ via deterministic support completions).**
Set $P' := P^{(v^*)}$ and $Q' := Q^{(v^*)}_{x_{\mathrm{top}}^*}$, which immediately satisfy conclusions (2) and (3).
- For every $x' \in \operatorname{supp}(P')$, by definition of marginal support there exists at least one completion $x^{(-v^*)} \in \mathcal{X}^{(-v^*)}$ such that $\widetilde{x}(x') := (x_{\mathrm{top}}^*, x', x^{(-v^*)}) \in \operatorname{supp}(P)$ and $\Pi_1(\widetilde{x}(x')) = m_1^*$; fix the lexicographically first such $\widetilde{x}(x')$. For $x' \notin \operatorname{supp}(P')$, fix $\widetilde{x}(x') := \widetilde{x}(x'_0)$ for an arbitrarily chosen $x'_0 \in \operatorname{supp}(P')$ (which is nonempty), so $\Pi_1(\widetilde{x}(x')) = m_1^*$ holds for **every** $x' \in \mathcal{X}^{(v^*)}$ and hence $\Pi^{(m_1^*)}(\widetilde{x}(x'), \widetilde{y}(y'))$ always obeys the worst-case remaining communication bound $C - \ell^*$.
- For every $y' \in \operatorname{supp}(Q')$, since $Q_V(v^*) > 0$, there exists at least one completion $(y_{\mathrm{top}}, y^{(-v^*)})$ such that $\widetilde{y}(y') := (y_{\mathrm{top}}, y', y^{(-v^*)}) \in \operatorname{supp}(Q)$ and $V(x_{\mathrm{top}}^*, y_{\mathrm{top}}) = v^*$; fix the lexicographically first such $\widetilde{y}(y')$ (and fix $\widetilde{y}(y') := \widetilde{y}(y'_0)$ for a chosen $y'_0 \in \operatorname{supp}(Q')$ whenever $y' \notin \operatorname{supp}(Q')$).

Define the $(R - 1)$-round deterministic protocol $\Pi'$ on $T_{v^*} \cong T_{H'}$ by running the sub-protocol $\Pi^{(m_1^*)}$ on $(\widetilde{x}(x'), \widetilde{y}(y'))$. Because $\widetilde{x}$ depends only on $x'$ and $\widetilde{y}$ depends only on $y'$, $\Pi'$ is a valid deterministic $(R - 1)$-round protocol (with Player $1$ speaking first if $R \ge 2$) of worst-case communication at most $C - \ell^*$ (and budgets $B_2, \dots, B_R$). For every $(y', x') \in \operatorname{supp}(Q') \times \operatorname{supp}(P')$, we have $(\widetilde{x}(x'), \widetilde{y}(y')) \in \operatorname{supp}(P) \times \operatorname{supp}(Q)$, $\Pi_1(\widetilde{x}(x')) = m_1^*$, and $V(x_{\mathrm{top}}^*, y_{\mathrm{top}}(y')) = v^*$, whence
$$\Pi'(y', x') = \Pi^{(m_1^*)}\bigl(\widetilde{x}(x'), \widetilde{y}(y')\bigr) = \Pi\bigl(\widetilde{x}(x'), \widetilde{y}(y')\bigr) = \mathrm{StrategyBit}_H\bigl(\widetilde{x}(x'), \widetilde{y}(y')\bigr) = \mathrm{StrategyBit}_{H'}(y', x'). \qquad \square$$

### 3.2 Proof of Theorem 1

**Part 1 (Lower bounds).**
Let $\Pi$ be a deterministic $R$-round protocol computing $\mathrm{StrategyBit}_H$ with worst-case total communication $C$ (and, if applicable, per-round budgets $B_1, \dots, B_R$).

*Root alignment:* If Player $0$ speaks first in $\Pi$, set $H_0 := H$ and $\Pi_0 := \Pi$. If Player $1$ speaks first in $\Pi$, fix Player $0$'s root bit $x(\lambda) = 0$ and fix all bits outside the left child subtree $T_0 \cong T_{H-1}$ to $0$; restricting $\Pi$ to $T_0$ yields a deterministic $R$-round protocol $\Pi_0$ for $\mathrm{StrategyBit}_{H-1}$ with total communication $\le C$ (and budgets $\le B_1, \dots, B_R$) whose starting speaker (Player $1$) owns the root of $T_0$. Set $H_0 := H - 1$ and swap player labels so the starting speaker is Player $0$. In both cases $H_0 \ge H - 1$.

Suppose for contradiction that
$$2R \log_2\!\left(\frac{C}{R} + 1\right) + 21R \le H - 2 \tag{4}$$
(or, in the per-round-budget statement, that $\sum_{r=1}^R (2 \lceil \log_2(B_r + 1) \rceil + 19) \le H - 3$).

We inductively construct, for $r = 0, 1, \dots, R$, a height $H_r \ge 2$, an $(R - r)$-round deterministic protocol $\Pi_r$ on $T_{H_r}$ (starting with the root owner of $T_{H_r}$ if $r < R$) with worst-case remaining communication at most $C_r := C - \sum_{j=1}^r \ell_j^* \ge 0$, and distributions $P_r^{\mathrm{spk}}$ (on the root owner's inputs in $T_{H_r}$) and $Q_r^{\mathrm{lst}}$ (on the other player's inputs in $T_{H_r}$) satisfying:
- $\Pi_r$ has zero error on $\operatorname{supp}(P_r^{\mathrm{spk}}) \times \operatorname{supp}(Q_r^{\mathrm{lst}})$;
- $\operatorname{def}(P_r^{\mathrm{spk}}) \le \frac{1}{32}$ and $\operatorname{def}(Q_r^{\mathrm{lst}}) \le \frac{1}{96}$.

*Base $r = 0$:* Take $P_0^{\mathrm{spk}} = U_{\mathcal{X}_{H_0}}$ and $Q_0^{\mathrm{lst}} = U_{\mathcal{Y}_{H_0}}$ (both have deficiency $0$). Note that $H_0 \ge H - 1 \ge 2$ (if $H = 2$, (4) cannot hold since $21R \ge 21 > 0$).

*Step $r - 1 \to r$ ($1 \le r \le R$):* Apply Lemma 3.1 to $\Pi_{r-1}$ with $\alpha = \frac{1}{32}$ and $\beta = \frac{1}{96} < \frac{1}{32}$. We first obtain a Round-$r$ message $m_r^*$ of length $\ell_r^* = |m_r^*| \le C_{r-1}$ (and $\ell_r^* \le B_r$ in the per-round case), so $\sum_{j=1}^r \ell_j^* \le C$. Set
$$s_r := 9 + \lceil \log_2(\ell_r^* + 1) \rceil,$$
so $2 s_r + 1 = 2 \lceil \log_2(\ell_r^* + 1) \rceil + 19 < 2 \log_2(\ell_r^* + 1) + 21$. Let us verify that $H_r := H_{r-1} - (2 s_r + 1) \ge 2$:
- In the per-round-budget case, $\ell_j^* \le B_j$ for $1 \le j \le r$, so
  $$\sum_{j=1}^r (2 s_j + 1) \le \sum_{j=1}^R \bigl(2 \lceil \log_2(B_j + 1) \rceil + 19\bigr) \le H - 3 \le H_0 - 2.$$
- In the adaptive total-communication case, since $\sum_{j=1}^r \ell_j^* \le C$ and $\log_2$ is concave,
  $$\sum_{j=1}^r (2 s_j + 1) < \sum_{j=1}^r \bigl(2 \log_2(\ell_j^* + 1) + 21\bigr) \le 2r \log_2\!\left(\frac{C}{r} + 1\right) + 21r.$$
  Consider $g(t) := t \log_2(C/t + 1)$ for $t > 0$ (with $C \ge 0$). Writing $u := C/t \ge 0$, its derivative is
  $$g'(t) = \frac{1}{\ln 2}\left(\ln(1 + u) - \frac{u}{1 + u}\right) \ge 0,$$
  because $1 - \frac{1}{x} \le \ln x$ holds for all $x = 1 + u \ge 1$. Hence $2t \log_2(C/t + 1) + 21t$ is strictly increasing in $t > 0$, so for every $r \in \{1, \dots, R\}$,
  $$\sum_{j=1}^r (2 s_j + 1) < 2R \log_2\!\left(\frac{C}{R} + 1\right) + 21R \le H - 2.$$
  Since both $\sum_{j=1}^r (2 s_j + 1)$ and $H - 2$ are integers, the strict inequality forces $\sum_{j=1}^r (2 s_j + 1) \le H - 3 \le H_0 - 2$!

Thus $H_r = H_0 - \sum_{j=1}^r (2 s_j + 1) \ge 2$ holds at every step $r \in \{1, \dots, R\}$, so Lemma 3.1 applies with $s = s_r$. Note that $2^{s_r} = 512 \cdot 2^{\lceil \log_2(\ell_r^* + 1) \rceil} \ge 512(\ell_r^* + 1) > 512 \ell_r^* + 16$. The resulting $(R - r)$-round protocol $\Pi_r$ has remaining budget $\le C_{r-1} - \ell_r^* = C_r$, zero error on $\operatorname{supp}(P_r^{\mathrm{spk}}) \times \operatorname{supp}(Q_r^{\mathrm{lst}})$ (where $P_r^{\mathrm{spk}} := Q'$ is the old listener and $Q_r^{\mathrm{lst}} := P'$ is the old speaker), and deficiencies:
$$\operatorname{def}(P_r^{\mathrm{spk}}) \le \frac{8}{3} \cdot \frac{1}{96} = \frac{1}{36} < \frac{1}{32}, \qquad \operatorname{def}(Q_r^{\mathrm{lst}}) \le \frac{16}{3} \cdot \frac{\frac{1}{32} + \ell_r^*}{512 \ell_r^* + 16} = \frac{16}{3} \cdot \frac{1}{512} = \frac{1}{96}.$$
The invariant is preserved identically!

*Final contradiction at $r = R$:* We obtain a deterministic $0$-round protocol $\Pi_R$ on $T_{H_R}$ ($H_R \ge 2$) that has **zero** error on $\operatorname{supp}(P_R^{\mathrm{spk}}) \times \operatorname{supp}(Q_R^{\mathrm{lst}})$, while by Proposition 1.2(5),
$$D_{\mathrm{KL}}\!\left(P_R^{\mathrm{spk}} \times Q_R^{\mathrm{lst}} \,\middle\|\, U\right) = \operatorname{def}(P_R^{\mathrm{spk}}) + \operatorname{def}(Q_R^{\mathrm{lst}}) \le \frac{1}{32} + \frac{1}{96} = \frac{1}{24}.$$
By Proposition 1.1(1) & (3),
$$\left\|P_R^{\mathrm{spk}} \times Q_R^{\mathrm{lst}} - U\right\|_{\mathrm{TV}} \le \sqrt{\frac{\ln 2}{2} \cdot \frac{1}{24}} < \sqrt{\frac{7}{480}} < \sqrt{\frac{1}{64}} = \frac{1}{8}.$$
By Lemma 2.1, the error event $E := \{\Pi_R(x, y) \neq \mathrm{StrategyBit}_{H_R}(x, y)\}$ has $U(E) \ge \frac{1}{4}$. Hence by Proposition 1.1(2),
$$\bigl(P_R^{\mathrm{spk}} \times Q_R^{\mathrm{lst}}\bigr)(E) \ge U(E) - \left\|P_R^{\mathrm{spk}} \times Q_R^{\mathrm{lst}} - U\right\|_{\mathrm{TV}} > \frac{1}{4} - \frac{1}{8} = \frac{1}{8} > 0,$$
contradicting zero error on $\operatorname{supp}(P_R^{\mathrm{spk}}) \times \operatorname{supp}(Q_R^{\mathrm{lst}})$. This proves both lower bounds of Theorem 1.

**Part 2 (Matching deterministic upper bound for $\mathrm{Strategy}_H$).**
Fix any $H \ge 1$ and $s \ge 0$, and set $h := 2s + 1$. We solve $\mathrm{Strategy}_H$ in $R := \lceil H / h \rceil$ alternating rounds as follows. Maintain the current depth $d_r := (r - 1)h$ ($1 \le r \le R$) and the vertex $v_{r-1} \in \{0, 1\}^{d_{r-1}}$ reached at depth $d_{r-1}$ (with $v_0 = \lambda$). Because $h = 2s + 1$ is odd, the player owning $v_{r-1}$ alternates at every round ($r = 1$: Player $0$; $r = 2$: Player $1$; etc.).
- At Round $r$, let $h_r := \min(h, H - d_{r-1}) \le 2s + 1$. The speaking player $P$ knows $v_{r-1}$ (for $r = 1$, $v_0 = \lambda$; for $r \ge 2$, $P$ was the receiver of Round $r - 1$ and computed $v_{r-1}$ locally).
- For $r \ge 2$, $P$ first sends the $s$ bits of $P$'s own input along the path from $v_{r-2}$ to $v_{r-1}$ (letting the listener $Q$ also learn $v_{r-1}$).
- Next, $P$ sends $P$'s input bits on all **reachable** $P$-owned vertices in the height-$h_r$ subtree rooted at $v_{r-1}$: at relative depth $0$ there is $1$ node ($1$ bit, fixing its child at relative depth $1$); at relative depth $2$ there are at most $2$ reachable nodes ($2$ bits); inductively at relative depth $2j < h_r$ there are $2^j$ reachable nodes ($2^j$ bits). In total, $P$ sends at most $\sum_{j=0}^s 2^j = 2^{s+1} - 1$ bits of subtree data.
- Upon receiving this message, $Q$ knows both $v_{r-1}$ and every reachable $P$-bit in the next $h_r$ layers, and therefore locally descends $h_r$ steps to compute $v_r$ (and the full path from $v_{r-1}$ to $v_r$).

After $R = \lceil H / (2s + 1) \rceil$ rounds, the receiver of Round $R$ knows the entire root-to-leaf path $u_H = \mathrm{Strategy}_H(x, y)$. Round $1$ uses at most $2^{s+1} - 1$ bits, and each Round $r \ge 2$ uses at most $2^{s+1} + s - 1$ bits.
- Given a round target $R \in [1, H]$, choosing $s := \max\bigl(0, \lceil \frac{H/R - 1}{2} \rceil\bigr)$ achieves $R$ rounds with total communication $O\bigl(R \cdot 2^{\frac{H}{2R}}\bigr)$.
- Given a per-round budget $B \ge 4$, choosing $s := \lfloor \log_2((B + 1)/3) \rfloor$ satisfies $2^{s+1} + s - 1 \le 3 \cdot 2^s - 1 \le B$ (since $s \le 2^s$ for all $s \ge 0$), yielding $R = \lceil H / (2s + 1) \rceil \le \bigl(\frac{1}{2} + o(1)\bigr) \frac{H}{\log_2 B}$ as $B \to \infty$ and $H/\log_2 B \to \infty$. $\square$

---

## 4. Proof of Theorem 2 (Randomized Round-Communication Tradeoff)

### 4.1 Distributional Pinsker Round Elimination Lemma

**Lemma 4.1 (Distributional Pinsker Round Elimination).**
Let $H \ge 2$, $R \ge 1$, and $s \ge 0$ satisfy $H' := H - (2s + 1) \ge 2$. Suppose $\Pi$ is a deterministic $R$-round protocol for $\mathrm{StrategyBit}_H$ (starting speaker = Player $0$, owning the root of $T_H$) with per-round budgets $(B_1, \dots, B_R)$ and distributional error
$$\varepsilon := \Pr_{(X, Y) \sim U_{\mathcal{X}_H} \times U_{\mathcal{Y}_H}}\bigl[\Pi(X, Y) \neq \mathrm{StrategyBit}_H(X, Y)\bigr].$$
Then there exists a deterministic $(R - 1)$-round protocol $\Pi'$ for $\mathrm{StrategyBit}_{H'}$ (starting speaker = Player $1$, owning the root of $T_{H'}$, if $R \ge 2$) with per-round budgets $(B_2, \dots, B_R)$ and uniform distributional error
$$\varepsilon' \le \varepsilon + \sqrt{\frac{\ln 2}{2} \cdot \frac{B_1}{2^s}}.$$

*Proof.*
Let $(X, Y) \sim U_{\mathcal{X}_H} \times U_{\mathcal{Y}_H}$, decompose $(X, Y)$ at depth $2s + 1$, let $M_1 := \Pi_1(X)$, and let $V := V(X_{\mathrm{top}}, Y_{\mathrm{top}}) \in R(X_{\mathrm{top}}) \subseteq L_{2s+1}$.

**Step 1 (Mutual information and TV distance bound).**
Fix any $x_{\mathrm{top}} \in \mathcal{X}_{\mathrm{top}}$. Conditioned on $X_{\mathrm{top}} = x_{\mathrm{top}}$, the random variables $\{X^{(v)} : v \in R(x_{\mathrm{top}})\}$ are mutually independent and uniform. Ordering $R(x_{\mathrm{top}}) = \{v_1, \dots, v_K\}$ ($K = 2^s$, Lemma 2.2(1)), the chain rule of mutual information and the fact that conditioning reduces entropy give
$$\begin{aligned}
\sum_{j=1}^{K} I\bigl(M_1 ; X^{(v_j)} \mid X_{\mathrm{top}} = x_{\mathrm{top}}\bigr)
&\le \sum_{j=1}^{K} I\bigl(M_1 ; X^{(v_j)} \mid X^{(v_1)}, \dots, X^{(v_{j-1})}, X_{\mathrm{top}} = x_{\mathrm{top}}\bigr) \\
&= I\bigl(M_1 ; (X^{(v)})_{v \in R(x_{\mathrm{top}})} \mid X_{\mathrm{top}} = x_{\mathrm{top}}\bigr) \le H(M_1 \mid X_{\mathrm{top}} = x_{\mathrm{top}}) \le B_1,
\end{aligned}$$
where $H(M_1 \mid X_{\mathrm{top}} = x_{\mathrm{top}}) \le B_1$ holds both when $|\mathcal{M}_1| \le 2^{B_1}$ and when $\mathcal{M}_1$ is prefix-free of maximum length $\le B_1$ (Proposition 1.2(4)).
Because $X$ and $Y$ are independent and uniform, conditioned on $X_{\mathrm{top}} = x_{\mathrm{top}}$ the variables $M_1$ and $V$ are independent and $V$ is uniform on $R(x_{\mathrm{top}})$ (Lemma 2.2(1)). Recalling that $I(M_1 ; X^{(v)} \mid X_{\mathrm{top}} = x_{\mathrm{top}}) = \mathbb{E}_{m_1 \sim P_{M_1 \mid x_{\mathrm{top}}}} [D_{\mathrm{KL}}(P_{X^{(v)} \mid x_{\mathrm{top}}, m_1} \| U_{\mathcal{X}^{(v)}})]$, averaging over $(X_{\mathrm{top}}, V, M_1)$ gives
$$\mathbb{E}_{X_{\mathrm{top}}, V, M_1}\!\left[D_{\mathrm{KL}}\!\left(P_{X^{(V)} \mid X_{\mathrm{top}}, M_1} \,\middle\|\, U_{\mathcal{X}^{(V)}}\right)\right] = \mathbb{E}_{X_{\mathrm{top}}}\!\left[\frac{1}{2^s} \sum_{v \in R(X_{\mathrm{top}})} I\bigl(M_1 ; X^{(v)} \mid X_{\mathrm{top}}\bigr)\right] \le \frac{B_1}{2^s}.$$
Applying Proposition 1.1(1) and Jensen's inequality (concavity of $\sqrt{\cdot}$) yields
$$\mathbb{E}_{X_{\mathrm{top}}, V, M_1}\!\left[\left\|P_{X^{(V)} \mid X_{\mathrm{top}}, M_1} - U_{\mathcal{X}^{(V)}}\right\|_{\mathrm{TV}}\right] \le \sqrt{\frac{\ln 2}{2} \cdot \frac{B_1}{2^s}}. \tag{5}$$

**Step 2 (Private-coin simulation and coupling).**
For each triple $(x_{\mathrm{top}}, v, m_1) \in \operatorname{supp}(X_{\mathrm{top}}, V, M_1)$, define a private-coin randomized $(R - 1)$-round protocol $\widetilde{\Pi}_{x_{\mathrm{top}}, v, m_1}$ on inputs $(y', x')$ for $T_v \cong T_{H'}$ as follows:
- Player $1$ sets $Y^{(v)} := y'$, samples $Y_{\mathrm{top}}$ uniformly from $\{y_{\mathrm{top}} : V(x_{\mathrm{top}}, y_{\mathrm{top}}) = v\}$ and $Y^{(-v)}$ uniformly from $\mathcal{Y}^{(-v)}$ using private coins $r_1$, and forms $\widetilde{Y} := (Y_{\mathrm{top}}, y', Y^{(-v)})$.
- Player $0$ sets $X^{(v)} := x'$; if $x' \in \operatorname{supp}(P_{X^{(v)} \mid x_{\mathrm{top}}, m_1})$, Player $0$ samples $X^{(-v)}$ from the exact conditional distribution $P_{X^{(-v)} \mid X_{\mathrm{top}} = x_{\mathrm{top}}, M_1 = m_1, X^{(v)} = x'}$ using private coins $r_0$ and forms $\widetilde{X} := (x_{\mathrm{top}}, x', X^{(-v)})$; otherwise Player $0$ sets $\widetilde{X}$ to an arbitrary fixed element of $\mathcal{X}_H$.
- Players execute the $(R - 1)$-round sub-protocol $\Pi^{(m_1)}$ on $(\widetilde{X}, \widetilde{Y})$.

For fixed $(x_{\mathrm{top}}, v, m_1)$, define $e(y', x') := \Pr_{r_0, r_1}[\widetilde{\Pi}_{x_{\mathrm{top}}, v, m_1}(y', x') \neq \mathrm{StrategyBit}_{H'}(y', x')] \in [0, 1]$. Let $P_{x_{\mathrm{top}}, v, m_1} := P_{X^{(v)} \mid x_{\mathrm{top}}, m_1}$.
When $(Y', X') \sim U_{\mathcal{Y}^{(v)}} \times P_{x_{\mathrm{top}}, v, m_1}$, the pair $(\widetilde{X}, \widetilde{Y})$ has the exact conditional distribution of $(X, Y)$ given $(X_{\mathrm{top}} = x_{\mathrm{top}}, V = v, M_1 = m_1)$, with $\Pi_1(\widetilde{X}) = m_1$ and $V(x_{\mathrm{top}}, Y_{\mathrm{top}}) = v$ almost surely; hence
$$\mathbb{E}_{(Y', X') \sim U_{\mathcal{Y}^{(v)}} \times P_{x_{\mathrm{top}}, v, m_1}}[e(Y', X')] = \Pr_{X, Y}\bigl[\Pi(X, Y) \neq \mathrm{StrategyBit}_H(X, Y) \mid X_{\mathrm{top}} = x_{\mathrm{top}}, V = v, M_1 = m_1\bigr].$$
By Proposition 1.1(2) applied to $e \in [0, 1]$, replacing $U_{\mathcal{Y}^{(v)}} \times P_{x_{\mathrm{top}}, v, m_1}$ with $U_{\mathcal{Y}^{(v)}} \times U_{\mathcal{X}^{(v)}}$ changes the expected error by at most $\|U_{\mathcal{Y}^{(v)}} \times P_{x_{\mathrm{top}}, v, m_1} - U_{\mathcal{Y}^{(v)}} \times U_{\mathcal{X}^{(v)}}\|_{\mathrm{TV}} = \|P_{x_{\mathrm{top}}, v, m_1} - U_{\mathcal{X}^{(v)}}\|_{\mathrm{TV}}$. Thus
$$\mathbb{E}_{(Y', X') \sim U}[e(Y', X')] \le \Pr\bigl[\Pi(X, Y) \neq \mathrm{StrategyBit}_H(X, Y) \mid x_{\mathrm{top}}, v, m_1\bigr] + \left\|P_{x_{\mathrm{top}}, v, m_1} - U_{\mathcal{X}^{(v)}}\right\|_{\mathrm{TV}}.$$
Taking expectation over $(X_{\mathrm{top}}, V, M_1)$ and applying (5) gives
$$\mathbb{E}_{X_{\mathrm{top}}, V, M_1, r_0, r_1}\!\left[\Pr_{(Y', X') \sim U}\bigl[\widetilde{\Pi}_{X_{\mathrm{top}}, V, M_1; r_0, r_1}(Y', X') \neq \mathrm{StrategyBit}_{H'}(Y', X')\bigr]\right] \le \varepsilon + \sqrt{\frac{\ln 2}{2} \cdot \frac{B_1}{2^s}}.$$
Fixing a single tuple $(x_{\mathrm{top}}^*, v^*, m_1^*, r_0^*, r_1^*)$ attaining at most the expectation yields the desired deterministic $(R - 1)$-round protocol $\Pi'$ with uniform error $\varepsilon' \le \varepsilon + \sqrt{\frac{\ln 2}{2} \cdot \frac{B_1}{2^s}}$. $\square$

### 4.2 Proof of Theorem 2

Let $\Pi_{\mathrm{rand}}$ be a public-coin randomized $R$-round protocol for $\mathrm{StrategyBit}_H$ with worst-case error $\le \varepsilon_0 \in [0, \frac{1}{4})$ and per-round budgets $(B_1, \dots, B_R)$. By Yao's minimax principle (averaging over the public coins under the uniform input distribution $U_{\mathcal{X}_H} \times U_{\mathcal{Y}_H}$), there exists a deterministic $R$-round protocol $\Pi^{(0)}$ with budgets $(B_1, \dots, B_R)$ and uniform distributional error $\le \varepsilon_0$.

If Player $1$ speaks first in $\Pi^{(0)}$, average over $X(\lambda) \in \{0, 1\}$ and over all bits outside the reached child subtree of height $H - 1$: fixing the best realization aligns the starting speaker with the root owner at height $H_0 = H - 1$ with uniform distributional error still $\le \varepsilon_0$. Otherwise set $H_0 = H$.

Now let $s_1, \dots, s_R \ge 0$ be any integers satisfying $2 \sum_{r=1}^R s_r + R + 3 \le H$. Then $H_R := H_0 - \sum_{r=1}^R (2 s_r + 1) \ge (H - 1) - (H - 3) = 2$. Applying Lemma 4.1 $R$ times produces a deterministic $0$-round protocol on $T_{H_R}$ ($H_R \ge 2$) with uniform distributional error at most
$$\varepsilon_R \le \varepsilon_0 + \sum_{r=1}^{R} \sqrt{\frac{\ln 2}{2} \cdot \frac{B_r}{2^{s_r}}}.$$
By Lemma 2.1, $\varepsilon_R \ge \frac{1}{4}$, proving the first inequality of Theorem 2:
$$\sum_{r=1}^{R} \sqrt{\frac{\ln 2}{2} \cdot \frac{B_r}{2^{s_r}}} \ge \frac{1}{4} - \varepsilon_0. \tag{6}$$

*Total-communication bound:* Whenever $H \ge R + 3$, set $s_1 = \dots = s_R = s := \lfloor \frac{H - R - 3}{2R} \rfloor \ge 0$, which satisfies $2Rs + R + 3 \le H$ and $s > \frac{H - 3}{2R} - \frac{3}{2}$, so $2^s > \frac{1}{2\sqrt{2}} 2^{(H - 3)/(2R)}$. By Cauchy–Schwarz, $\sum_{r=1}^R \sqrt{B_r} \le \sqrt{R C}$, so (6) implies
$$\sqrt{\frac{\ln 2}{2} \cdot \frac{R C}{2^s}} \ge \frac{1}{4} - \varepsilon_0 \implies C \ge \frac{2(\frac{1}{4} - \varepsilon_0)^2}{\ln 2} \cdot \frac{2^s}{R} > \frac{(\frac{1}{4} - \varepsilon_0)^2}{\sqrt{2} \ln 2} \cdot \frac{2^{\frac{H - 3}{2R}}}{R}.$$

*Amplification for $1/3$-error protocols:* Let $\Pi$ be any public-coin randomized $R$-round protocol for $\mathrm{StrategyBit}_H$ with a fixed alternating speaker schedule, worst-case error $\le \frac{1}{3}$, and per-round budget $B \ge 0$. (If the starting speaker varies with public coins, prepending one $0$-bit empty round aligns all realizations to a fixed alternating schedule of at most $R + 1$ rounds, replacing $R$ by $R + 1$ below.) To ensure the same designated player outputs in every coin/transcript realization without adding a round, whenever the Round-$R$ speaker would be the outputting player they append their $1$-bit output to their Round-$R$ message so that the Round-$R$ receiver always knows the output bit; this keeps the round count strictly equal to $R$ and increases each round budget to at most $B + 1$ (specifically $B$ in Rounds $1, \dots, R - 1$ and $B + 1$ in Round $R$). Running $7$ independent copies in parallel preserves the round count $R$ (with the Round-$R$ receiver outputting the majority of the $7$ bits), gives per-round budgets $B'_r \le B' := 7(B + 1)$, and reduces the worst-case error to at most
$$\varepsilon_0 := \sum_{j=4}^{7} \binom{7}{j} \left(\frac{1}{3}\right)^j \left(\frac{2}{3}\right)^{7-j} = \frac{280 + 84 + 14 + 1}{2187} = \frac{379}{2187} < \frac{1}{5} < \frac{1}{4}.$$
Let $\Delta := \frac{1}{4} - \varepsilon_0 = \frac{671}{8748} > \frac{1}{14}$ (since $671 \cdot 14 = 9394 > 8748$). Using $\ln 2 < \frac{7}{10}$ (Proposition 1.1(3)),
$$\frac{\ln 2}{2 \Delta^2} < \frac{7/10}{2(1/14)^2} = \frac{343}{5} < 69.$$
Set $s := \lceil \log_2(512 R^2 (B + 1)) \rceil = 9 + \lceil 2 \log_2 R + \log_2(B + 1) \rceil$. For all $R \ge 1$ and $B \ge 0$, since $B' = 7(B + 1) \ge 7 > 0$, we have $2^s \ge 512 R^2 (B + 1) > 483 R^2 (B + 1) = 69 R^2 B' > \frac{\ln 2}{2 \Delta^2} R^2 B'$, whence
$$\sum_{r=1}^{R} \sqrt{\frac{\ln 2}{2} \cdot \frac{B'_r}{2^s}} \le R \sqrt{\frac{\ln 2}{2} \cdot \frac{B'}{2^s}} < \Delta = \frac{1}{4} - \varepsilon_0.$$
By (6), this choice $s_1 = \dots = s_R = s$ cannot satisfy $2Rs + R + 3 \le H$; hence $2Rs + R + 3 > H$, i.e.,
$$R \cdot \bigl(2 \lceil 2 \log_2 R + \log_2(B + 1) \rceil + 19\bigr) \ge H - 2.$$
If $R \ge H$, then trivially $R \ge \frac{H - 2}{4 \log_2 H + 2 \log_2(B + 1) + 21}$; if $R < H$, then $2 \lceil 2 \log_2 R + \log_2(B + 1) \rceil + 19 < 4 \log_2 H + 2 \log_2(B + 1) + 21$, giving
$$R \ge \frac{H - 2}{4 \log_2 H + 2 \log_2(B + 1) + 21}.$$
Finally, for any adaptive $1/3$-error randomized $R$-round protocol (with a fixed alternating speaker schedule) of worst-case total communication $C$, every round sends a prefix-free message of length at most $C$, so setting $B := C$ gives $R \ge \frac{H - 2}{4 \log_2 H + 2 \log_2(C + 1) + 21}$. $\square$

---

## 5. Proof of Theorem 3 ($\mathrm{Median}$, Parity, and Synchronized Bit Complexity)

### 5.1 Reduction from $\mathrm{Strategy}_k$ and $\mathrm{StrategyBit}_k$ to $\mathrm{Median}$

We verify and sharpen Sołtys's inductive reduction (*TAMC* 2011, Proposition 1, `median3.tex` L137–162) to track exact sizes, exact parity preservation, and equal-sized subsets.

**Proposition 5.1 (Exact $\mathrm{Strategy}_k \to \mathrm{Median}$ Reduction and Equal-Sized Extension).**
For every integer $k \ge 1$, there is a zero-communication local reduction mapping any input $(x, y) \in \mathcal{X}_k \times \mathcal{Y}_k$ of $\mathrm{Strategy}_k$ to disjoint subsets $A_k(x), B_k(y) \subseteq \{1, \dots, l_k\}$ with $l_k = 2 \cdot 3^{k-1}$ and $|A_k(x) \cup B_k(y)| = w_k = 3^{k-1}$ (always odd), such that:
1. The unique median $M_k := \operatorname{Median}(A_k(x) \cup B_k(y))$ (the $\frac{w_k + 1}{2}$-th smallest element) uniquely determines $\mathrm{Strategy}_k(x, y)$, and its least significant bit satisfies
   $$M_k \equiv k + \mathrm{StrategyBit}_k(x, y) \pmod{2}.$$
2. The individual cardinalities $|A_k(x)|$ and $|B_k(y)|$ are independent of $(x, y)$ and satisfy $|A_k| - |B_k| = d_k := \frac{3^{k-1} + 4(-2)^{k-1}}{5}$ (always odd, with $|d_k| \le w_k$).
3. *(Equal-sized extension)* Setting $m_k := \max(|A_k|, |B_k|) = \frac{w_k + |d_k|}{2} \le 3^{k-1}$, $q_k := \frac{|d_k| - 1}{2}$, and $l'_k := l_k + |d_k| = 4 m_k - |d_k| < 4 m_k$ (note $l'_k \le 3^k$), shifting $A_k, B_k$ by $+q_k$ and adding $\{1, \dots, q_k\} \cup \{q_k + l_k + 1, \dots, l'_k\}$ to the smaller set yields disjoint subsets $A'_k(x), B'_k(y) \subseteq \{1, \dots, l'_k\}$ with $|A'_k| = |B'_k| = m_k$ whose **lower median** (the $m_k$-th smallest element of $A'_k \cup B'_k$) equals $M_k + q_k$ (and swapping $q_k$ with $q_k + 1$ yields the same for the **upper median**, the $(m_k + 1)$-th smallest element).

*Proof.*
We construct $(A_k, B_k)$ by induction on $k \ge 1$ (with Player $0$ holding the root bit $f(\lambda)$).
- *Base $k = 1$:* $w_1 = 1$, $l_1 = 2$, $B_1 = \emptyset$, and $A_1 = \{1\}$ if $f(\lambda) = 0$ or $A_1 = \{2\}$ if $f(\lambda) = 1$. Then $M_1 = 1 + f(\lambda) \equiv 1 + \mathrm{StrategyBit}_1(x, y) \pmod 2$, $|A_1| = 1$, $|B_1| = 0$, $d_1 = 1 = \frac{1 + 4}{5}$.
- *Inductive step $k - 1 \to k$ ($k \ge 2$):* On the left and right height-$(k - 1)$ subtrees $T_l, T_r$, Player $1$ owns the roots, so Player $1$ locally computes $A_l, A_r \subseteq \{1, \dots, l_{k-1}\}$ and Player $0$ locally computes $B_l, B_r \subseteq \{1, \dots, l_{k-1}\}$, with $A_l \cap B_l = A_r \cap B_r = \emptyset$ and $|A_l \cup B_l| = |A_r \cup B_r| = w_{k-1}$. Set $l_k := 2 w_{k-1} + 2 l_{k-1} = 6 \cdot 3^{k-2} = 2 \cdot 3^{k-1}$ and $w_k := 3 w_{k-1} = 3^{k-1}$, and define (writing $S + c := \{s + c : s \in S\}$):
  $$A_k := (B_l + w_{k-1}) \cup (B_r + w_{k-1} + l_{k-1}) \cup \begin{cases} \{1, \dots, w_{k-1}\} & \text{if } f(\lambda) = 0, \\ \{l_k - w_{k-1} + 1, \dots, l_k\} & \text{if } f(\lambda) = 1, \end{cases}$$
  $$B_k := (A_l + w_{k-1}) \cup (A_r + w_{k-1} + l_{k-1}).$$
  The four intervals $\{1, \dots, w_{k-1}\}$, $\{w_{k-1} + 1, \dots, w_{k-1} + l_{k-1}\}$, $\{w_{k-1} + l_{k-1} + 1, \dots, w_{k-1} + 2 l_{k-1}\}$, and $\{l_k - w_{k-1} + 1, \dots, l_k\}$ partition $\{1, \dots, l_k\}$, so $A_k \cap B_k = \emptyset$ and $|A_k \cup B_k| = 3 w_{k-1} = w_k$. Since $\frac{w_k + 1}{2} = w_{k-1} + \frac{w_{k-1} + 1}{2}$:
  - if $f(\lambda) = 0$, $M_k = \operatorname{Median}(A_l \cup B_l) + w_{k-1} \in \{w_{k-1} + 1, \dots, 3^{k-1}\}$;
  - if $f(\lambda) = 1$, $M_k = \operatorname{Median}(A_r \cup B_r) + w_{k-1} + l_{k-1} \in \{3^{k-1} + 1, \dots, 5 \cdot 3^{k-2}\}$.

  Testing $M_k \le 3^{k-1}$ recovers $f(\lambda)$ and recursively recovers the entire leaf $\mathrm{Strategy}_k(x, y)$. Moreover, $w_{k-1} = 3^{k-2}$ is odd and $l_{k-1} = 2 \cdot 3^{k-2}$ is even, so both shifts $w_{k-1}$ and $w_{k-1} + l_{k-1}$ are **odd**! Hence $M_k \equiv \operatorname{Median}_{\text{child}} + 1 \equiv (k - 1) + \mathrm{StrategyBit}_{k-1} + 1 = k + \mathrm{StrategyBit}_k(x, y) \pmod 2$.

  For (2), $|A_k| = 2 |B_{k-1}| + w_{k-1}$ and $|B_k| = 2 |A_{k-1}|$ are independent of $(x, y)$, so $d_k = |A_k| - |B_k|$ satisfies $d_k = 3^{k-2} - 2 d_{k-1}$ with $d_1 = 1$, whose unique solution is $d_k = \frac{3^{k-1} + 4(-2)^{k-1}}{5}$ (checked: $d_k + 2 d_{k-1} = \frac{(3^{k-1} + 2 \cdot 3^{k-2}) + 4((-2)^{k-1} + 2(-2)^{k-2})}{5} = 3^{k-2}$). Since $|A_k| + |B_k| = w_k$ is odd, $d_k$ is odd and $|d_k| \le w_k$.

  For (3), $q_k = \frac{|d_k| - 1}{2}$ is a nonnegative integer and $q_k + (q_k + 1) = |d_k|$, so adding $\{1, \dots, q_k\} \cup \{q_k + l_k + 1, \dots, l_k + |d_k|\}$ to the smaller of $A_k + q_k, B_k + q_k$ equalizes both sizes to $m_k = \frac{w_k + |d_k|}{2}$. The $m_k$-th smallest element of $A'_k \cup B'_k$ has rank $m_k = q_k + \frac{w_k + 1}{2}$, which skips the $q_k$ elements below $q_k + 1$ and lands on the $\frac{w_k + 1}{2}$-th smallest element of $(A_k \cup B_k) + q_k$, namely $M_k + q_k$. Finally, $l'_k = 2 w_k + |d_k| = 2(2m_k - |d_k|) + |d_k| = 4 m_k - |d_k| < 4 m_k$ and $l'_k \le 3 w_k = 3^k$. $\square$

*(Remark: `median3.tex` L161 writes that the reduction from `Strategy` on a tree of size $N_{\mathrm{tree}} = \Theta(2^k)$ produces an instance of `Median` of size $O(N_{\mathrm{tree}})$; in fact $l_k = 2 \cdot 3^{k-1} = \Theta(N_{\mathrm{tree}}^{\log_2 3})$. This polynomial change affects $\log n$ only by the constant factor $\log_2 3$, so for any universe size $n \ge 6$, setting $H := \lfloor \log_3(n / 2) \rfloor + 1 = \frac{\log_2 n}{\log_2 3} - O(1)$ embeds $\mathrm{Strategy}_H$ into $\mathrm{Median}$ on $\{1, \dots, n\}$!)*

### 5.2 Synchronized Bit Model and Exact Round Simulation

In the **synchronized bit communication model** (Impagliazzo–Williams, *CCC* 2010), Alice and Bob share a common clock running for discrete time steps $t = 1, 2, \dots, T$. At each step $t \in [T]$, Alice outputs $a_t \in \{0, 1, \bot\}$ (a function of $x$ and $(b_1, \dots, b_{t-1})$) and Bob outputs $b_t \in \{0, 1, \bot\}$ (a function of $y$ and $(a_1, \dots, a_{t-1})$), where $\bot$ denotes silence (blank). *(Any turn-based restriction where at most one designated player may speak per step is a special case.)* The **communication cost** is the worst-case total number of non-blank bits sent:
$$b := \max_{x, y} \Bigl(\bigl|\{t \in [T] : a_t \in \{0, 1\}\}\bigr| + \bigl|\{t \in [T] : b_t \in \{0, 1\}\}\bigr|\Bigr).$$
After step $T$, a designated player outputs the answer as a function of the transcript and their own input. The **polytime bit complexity** $PB(\Pi)$ is the minimum $b$ over all synchronized bit protocols running in $T = \mathrm{poly}(n)$ steps (and $PB_{\mathrm{rand}}(\Pi)$ is the analogous quantity for $1/3$-error public-coin randomized synchronized bit protocols).

**Lemma 5.2 (Exact Synchronized-Bit-to-Rounds Simulation).**
Every deterministic synchronized bit protocol $\Sigma$ running in $T \ge 1$ steps and sending at most $b \ge 0$ non-blank bits can be simulated identically by a deterministic alternating protocol $\Pi$ using at most $R \le 2b + 2$ rounds and at most $B := \lceil \log_2 T \rceil + 4$ bits per round, such that at termination both players know the exact synchronized transcript of $\Sigma$ through step $T$.

*Proof.*
Maintain a public state $(\tau, h, k, \mathrm{prop})$ known to both players at the start of Round $r \ge 1$, where $\tau \in \{0, \dots, T\}$, $h$ is the exact transcript of $\Sigma(x, y)$ through step $\tau$ containing $k \in \{0, \dots, b\}$ non-blank bits, and $\mathrm{prop} \in \{0, 1\}$ indicates whether the previous speaker $Q$ has a pending proposal $(t_Q, c_Q)$ specifying the earliest step $t_Q \in \{\tau + 1, \dots, T\} \cup \{\infty\}$ at which $Q$ would emit a non-blank bit $c_Q \in \{0, 1\}$ assuming $P$ emits $\bot$ on steps $\tau + 1, \dots, t_Q - 1$. Initialize $(\tau_0, h_0, k_0, \mathrm{prop}_0) = (0, \emptyset, 0, 0)$ with Round-$1$ speaker $P = \text{Alice}$.

In Round $r$, the active speaker $P$ locally computes $P$'s earliest non-blank step $t_P \in \{\tau + 1, \dots, T\} \cup \{\infty\}$ (and bit $c_P$ if $t_P \le T$) from $h$ assuming $Q$ stays silent:
- **If $\mathrm{prop} = 0$:** $P$ sends `("PROP", t_P, c_P)` (or `("PROP", \infty)`). Public state updates to $(\tau, h, k, 1)$ with pending proposal $(t_P, c_P)$. *(Alphabet size: $2T + 1$.)*
- **If $\mathrm{prop} = 1$** (with pending proposal $(t_Q, c_Q)$ from $Q$):
  1. *$t_P = t_Q = \infty$:* Both players emit $\bot$ on $\tau + 1, \dots, T$. $P$ sends `("DONE")`; both players now know the entire transcript through step $T$ and terminate. *($1$ message.)*
  2. *$t_P < t_Q$:* Both emit $\bot$ on $\tau + 1, \dots, t_P - 1$, and at $t_P$ player $P$ emits $c_P$ while $Q$ emits $\bot$. $P$ sends `("P_WINS", t_P, c_P)`. State updates to $(t_P, h', k + 1, 0)$. *($2T$ messages.)*
  3. *$t_Q < t_P$:* Both emit $\bot$ on $\tau + 1, \dots, t_Q - 1$, and at $t_Q$ player $Q$ emits $c_Q$ while $P$ emits $\bot$. $P$ updates to $(t_Q, h', k + 1)$, computes $P$'s next earliest non-blank step $t'_P \in \{t_Q + 1, \dots, T\} \cup \{\infty\}$ (and $c'_P$) from $h'$, and sends `("Q_WINS", t'_P, c'_P)` (or `("Q_WINS", \infty)`). State updates to $(t_Q, h', k + 1, 1)$ with pending proposal $(t'_P, c'_P)$. *($2T + 1$ messages.)*
  4. *$t_P = t_Q \le T$:* Both emit $\bot$ on $\tau + 1, \dots, t_Q - 1$, and at $t_Q$ they simultaneously emit $(c_P, c_Q)$. $P$ updates to $(t_Q, h', k + 2)$, computes $P$'s next $(t'_P, c'_P)$ after $t_Q$, and sends `("TIE", c_P, t'_P, c'_P)` (or `("TIE", c_P, \infty)`). State updates to $(t_Q, h', k + 2, 1)$ with pending proposal $(t'_P, c'_P)$. *($2(2T + 1) = 4T + 2$ messages.)*

*Correctness:* By induction on $r$, $h_r$ matches $\Sigma(x, y)$ through $\tau_r$, and upon `("DONE")` both players possess the exact full transcript through step $T$.

*Round bound:* Define the potential $\Phi_r := 2 k_r + \mathrm{prop}_r$. Initially $\Phi_0 = 0$. Every non-terminal round increases $\Phi$ by at least $1$: `PROP` has $\Delta \Phi = +1$; `P_WINS` has $\Delta \Phi = 2(+1) - 1 = +1$; `Q_WINS` has $\Delta \Phi = 2(+1) + 0 = +2$; `TIE` has $\Delta \Phi = 2(+2) + 0 = +4$. Since $k_r \le b$ and $\mathrm{prop}_r \le 1$, every non-terminal round has $\Phi_r \le 2b + 1$, so there are at most $2b + 1$ non-terminal rounds plus $1$ terminal round `("DONE")`, giving $R \le 2b + 2$ rounds in total.

*Per-round bit bound:* Since $\mathrm{prop}_{r-1}$ is public, the Round-$r$ message set has size $2T + 1$ when $\mathrm{prop}_{r-1} = 0$ and $1 + 2T + (2T + 1) + (4T + 2) = 8T + 4$ when $\mathrm{prop}_{r-1} = 1$. For every $T \ge 1$, $2^{\lceil \log_2 T \rceil + 4} \ge 16 T \ge 8T + 4 \ge 2T + 1$, so every message encodes in fixed length $B = \lceil \log_2 T \rceil + 4$ bits. $\square$

### 5.3 Completion of the Proof of Theorem 3

1. **Round-communication bounds for $\mathrm{Median}$ and $\mathrm{Median} \bmod 2$:**
   Given universe size $n \ge 6$, set $H := \lfloor \log_3(n / 2) \rfloor + 1 \ge 2$; then $l_H = 2 \cdot 3^{H-1} \le n$. By Proposition 5.1(1), any deterministic or public-coin randomized $R$-round protocol for $\mathrm{Median}$ or $\mathrm{Median} \bmod 2$ on disjoint subsets of $\{1, \dots, n\}$ immediately solves $\mathrm{StrategyBit}_H$ with identical rounds, communication, and error probability. (Similarly, for equal-sized disjoint subsets of any size $m \ge 3$ in $\{1, \dots, 4m\}$, set $H := \lfloor \log_3 m \rfloor + 1 \ge 2$; then $m_H \le 3^{H-1} \le m$. Writing $r := m - m_H \ge 0$, shift $A'_H, B'_H$ from Proposition 5.1(3) by $+r$, set $A'' := (A'_H + r) \cup \{1, \dots, r\}$ and $B'' := (B'_H + r) \cup \{r + l'_H + 1, \dots, 2r + l'_H\}$. Then $A'', B''$ are disjoint, $|A''| = |B''| = m$, every element lies in $\{1, \dots, 2r + l'_H\} = \{1, \dots, 2m + 2m_H - |d_H|\} \subseteq \{1, \dots, 4m\}$, and the lower median of $A'' \cup B''$ is $M_H + q_H + r$, preserving exact decoding and parity; similarly for the upper median.) Applying Theorems 1 and 2 gives all claimed round-communication tradeoffs for $\mathrm{Median}$ and $\mathrm{Median} \bmod 2$.

2. **Synchronized bit complexity lower bounds:**
   - *Deterministic:* Let $\Sigma$ be any deterministic synchronized bit protocol for $\mathrm{Median} \bmod 2$ on $\{1, \dots, n\}$ running in $T \ge 1$ steps and using $b$ non-blank bits. By Lemma 5.2 and Proposition 5.1, we obtain a deterministic protocol for $\mathrm{StrategyBit}_H$ ($H = \lfloor \log_3(n / 2) \rfloor + 1$) with $R \le 2b + 2$ rounds and $B = \lceil \log_2 T \rceil + 4$ bits per round. By Theorem 1,
     $$2b + 2 \ge R \ge \frac{H - 2}{2 \lceil \log_2(\lceil \log_2 T \rceil + 5) \rceil + 19} = \frac{\lfloor \log_3(n/2) \rfloor - 1}{2 \lceil \log_2(\lceil \log_2 T \rceil + 5) \rceil + 19} = \Omega\!\left(\frac{\log n}{\log \log(T + 2)}\right).$$
     For any polynomial time bound $T = n^{O(1)}$, $\log_2 T = O(\log n)$, yielding $PB(\mathrm{Median} \bmod 2) = \Omega(\log n / \log \log n)$ (and identically for $\mathrm{StrategyBit}$ with $H = \lfloor \log_2(n + 1) \rfloor - 1$).
   - *Randomized:* Let $\Sigma$ be any $1/3$-error public-coin randomized synchronized bit protocol running in $T \ge 1$ steps and using at most $b$ non-blank bits (on every coin string and input). Applying Lemma 5.2 to each coin realization produces a $1/3$-error public-coin randomized protocol with $R \le 2b + 2$ rounds (padding early termination with dummy messages so all copies share the same $R$-round alternating schedule) and $B = \lceil \log_2 T \rceil + 4$ bits per round. By Theorem 2,
     $$2b + 2 \ge R \ge \frac{H - 2}{4 \log_2 H + 2 \log_2(\lceil \log_2 T \rceil + 5) + 21} = \Omega\!\left(\frac{\log n}{\log\bigl(\log(T + 2) \cdot \log n\bigr)}\right).$$
     For $T = n^{O(1)}$, this gives $PB_{\mathrm{rand}}(\mathrm{Median} \bmod 2) = \Omega(\log n / \log \log n)$ (and identically for $\mathrm{StrategyBit}$).

3. **Matching polytime synchronized bit upper bound:**
   Since $D(\mathrm{Median}) = O(\log n)$ and $D(\mathrm{Strategy}) = O(\log n)$, Impagliazzo–Williams (*CCC* 2010) already gives $PB(\mathrm{Median}) = O(\log n / \log \log n)$ and $PB(\mathrm{Strategy}) = O(\log n / \log \log n)$. Concretely, our deterministic protocol in Theorem 1 (Part 2) for $\mathrm{Strategy}_H$ with $s := \lfloor \log_2((\log_2 n)/3) \rfloor$ uses $R = \lceil H / (2s + 1) \rceil = O(\log n / \log \log n)$ alternating rounds, sending at most $\log_2 n$ bits per round. Encoding each $(\le \log_2 n)$-bit message $m \in \{0, \dots, n - 1\}$ in the synchronized bit model by waiting $m$ blank steps and sending a single `1` (ending the round immediately upon receipt) uses **exact cost $b = R = O(\log n / \log \log n)$ non-blank bits** and total time $T \le R \cdot n = O(n \log n / \log \log n) = \mathrm{poly}(n)$. Combining upper and lower bounds yields $PB(\mathrm{Median}) = PB(\mathrm{Strategy}) = \Theta(\log n / \log \log n)$ in both deterministic and bounded-error randomized models. $\square$

---

## 6. Remark on Sołtys's Pointer-Jumping Approach (`median3.tex` L107, L124–134)

For full mathematical candor, we document an oversight in `median3.tex` §3 alongside why our direct method is strictly stronger:

1. **Subtree height in Lemma 1 (`median3.tex` L107):** When embedding a $k(N)$-Level-Strategy tree of degree $N = 2^t$ into `Strategy` (where Alice and Bob alternate every level) by fixing the non-owning player's vertices to $0$, each $N$-way node requires $t$ layers of the owning player interleaved with $t - 1$ layers of the non-owning player, i.e., a binary subtree of height $2t - 1$ (rather than $t$), yielding total Strategy height $H_{\mathrm{used}} = k(2t - 1)$ and tree size $m = 2^{k(2t - 1) + 1} - 1 = 2(N^2 / 2)^k - 1 = \Theta((N^2 / 2)^k) \le 2 N^{2k}$.
2. **Small leading constant in `median3.tex` L125–134:** By Nisan–Wigderson (*SIAM J. Comput.* 1993, Theorems 2–3), any $(k - 1)$-round protocol (wrong player first) for $k$-step Pointer Jumping of size $N$ requires $\Omega(N - k \log N)$ bits deterministically and $\Omega(N / k^2 - k \log N)$ bits with $1/3$-error randomness (improved to $\Omega(N/k + k)$ by Yehudayoff 2020 and Mao–Yang–Zhang *ITCS* 2025). In `median3.tex` L134, Sołtys observed that testing $r(m) = \frac{\log m}{\log \log m}$ with **leading constant $1$** always satisfies either $r(N^k) \ge k$ (when $k \le N/\log N$) or $r(N^k) \log(N^k) \ge \Omega(N)$ (when $k > N / \log N$). However, to rule out $o(\log m / \log \log m)$ (or prove $\Omega(\log m / \log \log m)$), one tests $r(m) = c \frac{\log_2 m}{\log_2 \log_2 m}$ for a **small constant $c > 0$**: taking $N = 2^t$ and $k = \lfloor N^{1/5} \rfloor$ gives $\log_2 m \le 2 k t$ and $\log_2 \log_2 m \ge \frac{1}{5} t$, so
   $$r(m) \le 10 c \cdot k \le k - 2 < k - 1 \quad (\text{for any } c < 1/10 \text{ and sufficiently large } k; \text{ if } \mathrm{Strategy} \text{ starts with the right player, prepending an empty round gives } r(m) + 1 \le k - 1),$$
   while $O(r(m) \log_2 m) = O(k^2 \log N) = O(N^{2/5} \log N) = o(N / k^2)$, already contradicting both the deterministic and randomized Nisan–Wigderson bounds! (Even in Sołtys's own $m = N^k$ inequalities at $k = \sqrt{N / \log N}$, $\log_2 \log_2 m \sim \frac{1}{2} \log_2 N$, so $r(m) \sim 2 c k < k$ for any $c < 1/2$ while $r(m) \log m = O(c N)$ fails $\Omega(N)$ for small $c$.)
3. **Strict advantages of our direct KL-divergence/Pinsker method (Theorems 1–2):**
   - Completely self-contained (zero reliance on NW93, PRV01, Yehudayoff 2020, or Mao–Yang–Zhang 2025).
   - Recovers the **exact leading constant $\frac{1}{2}$** in deterministic round complexity $R \ge (\frac{1}{2} - o(1))\frac{H}{\log_2 B}$, matching the upper bound $(\frac{1}{2} + o(1))\frac{H}{\log_2 B}$ (Pointer Jumping bounds total communication $C = R B = \Omega(N)$ rather than per-round communication $B = \Omega(N)$, inherently losing a factor of $\ge 2$ in the leading constant because $\log_2(R B) \approx 2 \log_2 H$).
   - Establishes the **tight total-communication tradeoff $C + R = \Omega(R \cdot 2^{H/(2R)})$** across all round counts $R \in [1, \Theta(H)]$, including adaptive prefix-free round lengths (Pointer Jumping loses the factor of $R$).

---

## 7. Exact Computational Verification

All finite combinatorial lemmas, rational constants, reductions, protocols, and simulations are independently verified using exact integer and `Fraction` arithmetic (zero floats, zero `ast.Div`, zero negative powers, zero randomness) in [verify.py](verify.py):
1. Exhaustive verification of the $0$-round base case (Lemma 2.1) for $H = 2, 3, 4$ (exact optimal errors $(\frac{1}{2}, \frac{1}{4})$, $(\frac{1}{4}, \frac{1}{2})$, $(\frac{1}{2}, \frac{5}{16})$, all $\ge \frac{1}{4}$).
2. Exact verification of balanced $2^s$-reachability (Lemma 2.2(1)) for $s = 0, 1, 2$ (full brute force for $s = 0, 1$; all $2^7$ reachable strategies $\times$ all $2^{10}$ Player-$1$ inputs plus unreachable-bit invariance for $s = 2$).
3. Exact rational verification of $\ln 2 < \frac{7}{10}$ ($e^{7/10} > \frac{12013}{6000} > 2$), Lemma 3.1 heavy-vertex bound ($\frac{7}{160} < \frac{1}{16}$), inductive deficiency invariants ($\frac{8}{3} \cdot \frac{1}{96} = \frac{1}{36} < \frac{1}{32}$ and exact cancellation $\frac{16}{3}\frac{1/32 + \ell}{512\ell + 16} = \frac{1}{96}$), final Pinsker bound ($\frac{7}{480} < \frac{1}{64}$), and Theorem 2 $7$-fold amplification ($\frac{379}{2187} < \frac{1}{5} < \frac{1}{4}$, gap $\frac{671}{8748} > \frac{1}{14}$, $483 R^2 B + 1 < 512 R^2 (B + 1)$).
4. Exhaustive verification of the matching deterministic upper-bound protocol for $\mathrm{Strategy}_H$ across all inputs for $H = 2, 3, 4$ and $s = 0, 1, 2$.
5. Closed-form verification ($k = 1, \dots, 30$) and exhaustive input verification ($k = 1, 2, 3, 4$, up to $32{,}768$ inputs) of Proposition 5.1: disjointness, exact median decoding of $\mathrm{Strategy}_k$, exact parity $M_k \equiv k + \mathrm{StrategyBit}_k \pmod 2$, and equal-sized padding $|A'_k| = |B'_k| = m_k$ in $\{1, \dots, 4m_k - |d_k|\} \subseteq \{1, \dots, 3^k\}$.
6. Exact verification of Lemma 5.2's simultaneous-capable synchronized-bit simulation (`PROP`, `P_WINS`, `Q_WINS`, `TIE`, `DONE`) on silence-only ($b = 0$) and adaptive simultaneous-tie protocols ($T = 6, b = 4$), checking exact transcript equivalence, strict potential increase $\Delta \Phi \ge 1$, $R \le 2b + 2$, and alphabet bound $8T + 4 \le 2^{\lceil \log_2 T \rceil + 4}$ ($T = 1, \dots, 1000$).
7. Exact verification of the Pointer-Jumping remark inequalities at $t = 50, 100, 200$.
8. Self-AST purity check confirming zero float/complex literals, zero `ast.Div`, zero negative `ast.Pow`, and zero forbidden imports.

---

## References

- **[IW10]** Russell Impagliazzo and Ryan Williams. *Communication complexity with synchronized clocks.* In Proc. 25th IEEE Conference on Computational Complexity (CCC 2010), pp. 259–269, 2010. `DOI:10.1109/ccc.2010.32`.
- **[Soł11]** Karolina Sołtys. *The hardness of Median in the synchronized bit communication model.* In Proc. 8th Theory and Applications of Models of Computation (TAMC 2011), LNCS 6648, pp. 409–415, Springer, 2011 (`DOI:10.1007/978-3-642-20877-5_40`); preprint `arXiv:1102.1208`.
- **[NW93]** Noam Nisan and Avi Wigderson. *Rounds in communication complexity revisited.* SIAM J. Comput. 22(1):211–219, 1993.
- **[PRV01]** Stephen J. Ponzio, Jaikumar Radhakrishnan, and S. Venkatesh. *The communication complexity of pointer chasing.* J. Comput. Syst. Sci. 62(2):323–355, 2001.
- **[BLP15]** Paul Beame, Vincent Liew, and Mihai Pătraşcu. *Finding the Median (Obliviously) with Bounded Space.* In Proc. 42nd ICALP 2015, Part I, pp. 103–115, 2015 (`arXiv:1505.00090`).
- **[Yeh20]** Amir Yehudayoff. *Pointer chasing via triangular discrimination.* Combinatorics, Probability and Computing 29(4):485–494, 2020. `DOI:10.1017/S0963548320000085`.
- **[MYZ25]** Xinyu Mao, Guangxu Yang, and Jiapeng Zhang. *Gadgetless lifting beats round elimination: Improved lower bounds for pointer chasing.* In Proc. 16th ITCS 2025, LIPIcs 325, 75:1–75:14, 2025 (`arXiv:2411.10996`).
