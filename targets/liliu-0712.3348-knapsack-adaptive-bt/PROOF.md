# Complete Proof: Optimal `2^{(1-o(1))n}` Exact and Semi-Revocable Lower Bounds and `(1/ε)^{1-o(1)}` Approximation Lower Bound for Simple Knapsack in Adaptive BT

## Model and Problem Definition

We follow Alekhnovich, Borodin, Buresh-Oppenheim, Impagliazzo, Magen, and Pitassi (CCC 2005, Sections 2.2 and 4; hereafter ABBIIMP05) and Li–Liu (`arXiv:0712.3348v2`, 2007).

An instance of **Simple Knapsack** $(n, N)$ consists of $n$ labelled items with non-negative integer weights $\{x_1, \dots, x_n\} \subseteq \{0, 1, \dots, N\}$ (each item has equal weight and profit $x_i$; distinct items may share a weight, as in the $0$-weight padding of ABBIIMP05 Theorem 11) and a capacity $N \in \mathbb{Z}_{>0}$. The goal is to find a subset $S \subseteq [n]$ maximizing $\sum_{i \in S} x_i$ subject to $\sum_{i \in S} x_i \le N$.

In the **adaptive BT lower-bound game** (ABBIIMP05, Section 2.2) between Solver and Adversary for fixed $n$:
- Initially, Adversary chooses a finite set $I_0 \subseteq \{0, 1, \dots, N\}$ of labelled feasible items. Set $P_0 = \emptyset$ and $T_0 = \{\emptyset\}$.
- In round $t = 1, 2, \dots, n$:
  - Solver chooses one item $x_t \in I_{t-1}$, sets $P_t = P_{t-1} \cup \{x_t\}$, and produces a set $T_t \subseteq 2^{P_t}$ of surviving partial solutions such that for every $Q \in T_t$, either $Q \in T_{t-1}$ or $Q = Q' \cup \{x_t\}$ for some $Q' \in T_{t-1}$ (in particular, every $Q \in T_t$ satisfies $Q \cap P_k \in T_k$ for all $k \le t$).
  - Adversary removes $x_t$ and any subset of $I_{t-1} \setminus \{x_t\}$ to obtain $I_t$.
- The game ends when $I_t = \emptyset$. Solver wins (for width bound $w$, exact or $(1-\varepsilon)$-approximation) if either $|P_n| < n$ (not a valid instance of size $n$), or $|T_t| \le w$ for all $1 \le t \le n$ and $T_n$ contains an optimal (resp. $(1-\varepsilon)$-approximately optimal) solution of $P_n$.

Every adaptive BT algorithm of width $w(n)$ induces a winning Solver strategy for width $w(n)$ (ABBIIMP05, Section 2.2). The width lower bound also lower-bounds the total computation-tree size (running time) since the tree has at least $|T_t|$ nodes at depth $t$.

*(In the **semi-revocable** variant, ABBIIMP05 Remark 2, every $Q \in T_t$ must be feasible ($\sum_{x \in Q} x \le N$), and Solver may later revoke accepted items, so winning requires that $T_n$ contain a feasible set $F$ containing an optimal solution $S^*$, hence $T_k$ must contain a feasible $F \subseteq P_k$ with $S^* \cap P_k \subseteq F$.)*

**Summary of results.** Theorems 1 and 4 establish the optimal asymptotic exponential rate $\lim_{n\to\infty}\frac{1}{n}\log_2 W_{\mathrm{opt}}(n) = 1$ (matching brute-force $2^n$ up to $2^{o(n)}$) for both standard and semi-revocable adaptive BT. Theorem 2 gives a direct $(1/\varepsilon)^{\log_3 2 - o(1)}$ lower bound for $(1-\varepsilon)$-approximation, and Theorem 3 strengthens the $(1-\varepsilon)$-approximation lower bound to $(1/\varepsilon)^{1 - O((\log(1/\varepsilon))^{-1/3})}$. Closing the remaining exponent gap $[1, 2]$ for $(1-\varepsilon)$-approximation (against Marchetti-Spaccamela's $(1/\varepsilon)^2$ upper bound in ABBIIMP05 Theorem 11) remains open.

---

## Theorem 1 (Exact Simple Knapsack — Optimal Asymptotic Exponent `1`)

**Theorem 1.** *For every integer $n \ge 2^{16} = 65{,}536$ and every integer $N \ge 4 n^{7/6} \cdot 3^n$, every adaptive BT algorithm solving Simple Knapsack $(n, N)$ has width (and hence running time) at least*
$$2^{\,n - 11 n^{2/3}} = 2^{(1 - o(1)) n}.$$

*Note:* Brute force over all $2^n$ subsets has width $2^n$, so the exponent $1$ is asymptotically optimal.

### Proof

Set the parameters
$$\delta := n^{-1/6}, \qquad \varepsilon := 6 n^{-1/3}, \qquad r := \lceil \varepsilon n \rceil, \qquad k := n - r, \qquad U := 3^n.$$
Since $n \ge 2^{16} = 65{,}536$:
- $\delta = n^{-1/6} \le 2^{-8/3} < \frac{1}{6}$ (as $6^6 = 46{,}656 < 65{,}536$),
- $\varepsilon = 6 n^{-1/3} = 6 \delta^2 \le 6 \cdot \frac{1}{6}\delta = \delta < \frac{1}{6}$,
- $6 n^{2/3} \le r \le 6 n^{2/3} + 1$, so $r \ge 6 \cdot 2^{32/3} > 10$ (in particular $r - 2 \ge 8$ and $k \le n - 10$) and $n - 6 n^{2/3} - 1 \le k \le n - 6 n^{2/3}$,
- $\frac{1}{n} = \delta^6 \le 6^{-5}\delta = \frac{\delta}{7776}$.

**Step 1 (Initial universe and Adversary deletion rule).**
Adversary sets
$$I_0 := \mathbb{Z} \cap \left[(2 - \delta)\frac{N}{n},\;\; (2 + \delta)\frac{N}{n}\right].$$
Since $0 < \delta < \frac{1}{6}$ and $n \ge 3$, every element of $I_0$ lies in $\{1, 2, \dots, N - 1\}$. Because $N \ge 4 n^{7/6} \cdot 3^n = \frac{4n}{\delta} U$, we have
$$\frac{\delta}{2} \cdot \frac{N}{n} \ge 2U = 2 \cdot 3^n \ge \tfrac{3}{2}U + 2 \qquad (\text{as } U = 3^n \ge 4), \tag{1}$$
and in particular $|I_0| \ge \frac{2\delta N}{n} - 1 \ge 8U - 1 > U$.

For any finite set $S \subseteq \mathbb{Z}$, define the forbidden set
$$D(S) := \Bigl\{\bigl|\textstyle\sum_{x \in A} x - \sum_{x \in B} x\bigr| : A, B \subseteq S\Bigr\} \cup \Bigl\{N - \textstyle\sum_{x \in A} x : A \subseteq S\Bigr\}.$$

**Claim 1 (Cardinality of $D(S)$).** *If $|S| = m \le n - 2$ (with $n \ge 2$), then $|D(S)| < 3^n = U$.*

*Proof of Claim 1.* Each element of the first set has the form $|\sum_{x \in S} c_x x|$ for some $c \in \{-1, 0, 1\}^S$ (taking $c_x = \mathbf{1}_{x \in A} - \mathbf{1}_{x \in B}$). Pairing $c$ with $-c$ leaves at most $\frac{3^m - 1}{2} + 1 = \frac{3^m + 1}{2}$ distinct values in the first set. The second set has size at most $2^m$. Hence for $m \le n - 2$ and $n \ge 2$:
$$|D(S)| \le \frac{3^m + 1}{2} + 2^m \le \frac{3^{n-2} + 1}{2} + 2^{n-2} < 3^{n-2} + 3^{n-2} < 3^n = U.$$
(For $n = 2$, $m = 0$ gives $|D(\emptyset)| = 2 < 9$; for $n \ge 3$, $\frac{3^{n-2}+1}{2} \le 3^{n-2}$ and $2^{n-2} < 3^{n-2}$.) $\square$

In each round $t = 1, 2, \dots, k$, after Solver picks $x_t \in I_{t-1}$ and forms $P_t = P_{t-1} \cup \{x_t\}$, Adversary sets
$$I_t := I_{t-1} \setminus D(P_t).$$
Since $D(P_1) \subseteq \dots \subseteq D(P_k)$, we have $I_t = I_0 \setminus D(P_t)$. For every $x \in P_t$, $x = |\sum_{\{x\}} - \sum_\emptyset| \in D(P_t)$ (as $x > 0$), so $x_t$ is removed. By Claim 1, $|I_t| \ge |I_0| - |D(P_t)| > 8U - 1 - U > 0$ for all $t \le k$.

**Step 2 (Indispensable family $\mathcal{F}_k$ and unique completion).**
Define
$$\mu := N - 2 r \frac{N}{n}, \qquad \Delta := \frac{\delta}{2} r \frac{N}{n}, \qquad \mathcal{F}_k := \Bigl\{\, Q \subseteq P_k : \bigl|\textstyle\sum_{x \in Q} x - \mu\bigr| \le \Delta \,\Bigr\}.$$

**Claim 2 (Every $Q \in \mathcal{F}_k$ is indispensable).** *For every $Q \in \mathcal{F}_k$, there exists a subset $R_Q \subseteq I_k$ of size $r = n - k$ such that $Q \cup R_Q$ is the unique subset of $P_k \cup R_Q$ summing to $N$ (hence the unique optimal solution of Simple Knapsack $(n, N)$ on $P_k \cup R_Q$).*

*Proof of Claim 2.* Fix $Q \in \mathcal{F}_k$ and set $a := \frac{N - \sum_{x \in Q} x}{r} \in \mathbb{Q}$. Dividing $|\sum_{x \in Q} x - (N - 2r\frac{N}{n})| \le \frac{\delta}{2}r\frac{N}{n}$ by $r$ gives
$$\left|a - \frac{2N}{n}\right| \le \frac{\delta}{2} \cdot \frac{N}{n}. \tag{2}$$
By (1) and (2), the interval $K_a := \bigl[a - \frac{3}{2}U - 2,\; a + \frac{3}{2}U + 2\bigr]$ satisfies $K_a \subseteq \bigl[(2 - \delta)\frac{N}{n},\; (2 + \delta)\frac{N}{n}\bigr]$, so $K_a \cap \mathbb{Z} \subseteq I_0$.

Construct $R_Q = \{y_1, \dots, y_r\}$ in two phases, letting $S_j := P_k \cup \{y_1, \dots, y_j\}$ and $w_j := \sum_{i=1}^j y_i$:
- **Phase 2a ($j = 1, \dots, r - 2$).** Maintain $|w_j - j a| \le U + 1$ (trivial at $j = 0$). Since $|S_{j-1}| = k + j - 1 \le n - 3$, Claim 1 gives $|D(S_{j-1})| < U$.
  - If $w_{j-1} \le (j - 1)a$, pick $y_j \in [\lceil a \rceil,\, \lceil a \rceil + U] \setminus D(S_{j-1})$ (among $U + 1$ consecutive integers). Then $0 \le y_j - a \le U + 1$, so $w_j - j a = (w_{j-1} - (j-1)a) + (y_j - a) \in [-U - 1,\, U + 1]$.
  - If $w_{j-1} > (j - 1)a$, pick $y_j \in [\lfloor a \rfloor - U,\, \lfloor a \rfloor] \setminus D(S_{j-1})$. Then $-(U + 1) \le y_j - a \le 0$, so $w_j - j a \in [-U - 1,\, U + 1]$.

  In both cases $y_j \in [a - U - 1,\, a + U + 1] \subseteq K_a$, so $y_j \in I_0 \setminus D(S_{j-1}) \subseteq I_0 \setminus D(P_k) = I_k$, and $y_j \notin S_{j-1}$ (as $S_{j-1} \subseteq D(S_{j-1})$).

- **Phase 2b (Final two items $y_{r-1}, y_r$).** Let $v := N - \sum_{x \in Q} x - w_{r-2} = r a - w_{r-2} = 2a - (w_{r-2} - (r - 2)a)$, so $|v - 2a| \le U + 1$. Set $m_1 := \lfloor v/2 \rfloor$ and $m_2 := \lceil v/2 \rceil$, so $m_1 + m_2 = v$ and $v - 1 \le 2m_1 \le v \le 2m_2 \le v + 1$. The $U + 1$ pairs
  $$(b_1^{(i)},\, b_2^{(i)}) := (m_1 - i,\, m_2 + i) \qquad (i = 1, 2, \dots, U + 1)$$
  contain $2(U + 1)$ pairwise distinct integers ($b_1^{(U+1)} < \dots < b_1^{(1)} < b_2^{(1)} < \dots < b_2^{(U+1)}$), so each element of $D(S_{r-2})$ hits at most one pair. Since $|S_{r-2}| = n - 2$, Claim 1 gives $|D(S_{r-2})| < U < U + 1$, so some $i^* \in \{1, \dots, U + 1\}$ yields $y_{r-1} := b_1^{(i^*)} \notin D(S_{r-2})$ and $y_r := b_2^{(i^*)} \notin D(S_{r-2})$. Moreover,
  $$y_{r-1} \ge m_1 - (U + 1) \ge \frac{v - 1}{2} - U - 1 \ge a - \tfrac{3}{2}U - 2, \qquad y_r \le m_2 + (U + 1) \le \frac{v + 1}{2} + U + 1 \le a + \tfrac{3}{2}U + 2,$$
  so $y_{r-1}, y_r \in K_a \cap \mathbb{Z} \setminus D(S_{r-2}) \subseteq I_k \setminus S_{r-2}$ with $y_{r-1} < y_r$.

Thus $R_Q \subseteq I_k$ has size $r$, $P_k \cap R_Q = \emptyset$, and $\sum_{x \in Q \cup R_Q} x = \sum_{x \in Q} x + w_{r-2} + y_{r-1} + y_r = N$.

For uniqueness, suppose $S \subseteq P_k \cup R_Q$ with $S \ne Q \cup R_Q$ satisfies $\sum_{x \in S} x = N$. Order $S_{r-2}$ in insertion order as $z_1, \dots, z_{n-2}$ (first $P_k$, then $y_1, \dots, y_{r-2}$).
- *Case 1 ($y_{r-1}, y_r \notin S$):* $S \subseteq S_{r-2}$ and $S \ne \emptyset$ (as $N > 0$). For the maximum-index element $z_m \in S$, $z_m = N - \sum_{x \in S \setminus \{z_m\}} x \in D(\{z_1, \dots, z_{m-1}\})$, contradicting the choice of $z_m$.
- *Case 2 ($y_{r-1}, y_r \in S$):* Set $S' := S \setminus \{y_{r-1}, y_r\}$ and $T' := (Q \cup R_Q) \setminus \{y_{r-1}, y_r\}$. Then $S', T' \subseteq S_{r-2}$, $S' \ne T'$, and $\sum_{x \in S'} x = \sum_{x \in T'} x$. Let $z_m$ be the maximum-index element of $S' \triangle T'$; by symmetry assume $z_m \in S' \setminus T'$. Putting $A := T' \setminus S'$ and $B := (S' \setminus \{z_m\}) \setminus T'$, we have $A, B \subseteq \{z_1, \dots, z_{m-1}\}$ and $z_m = |\sum_{x \in A} x - \sum_{x \in B} x| \in D(\{z_1, \dots, z_{m-1}\})$ (as $z_m > 0$), contradiction.
- *Case 3 (exactly one of $y_{r-1}, y_r$ in $S$):* By symmetry suppose $y_{r-1} \in S$ and $y_r \notin S$. With $S' := S \setminus \{y_{r-1}\} \subseteq S_{r-2}$ and $T' := (Q \cup R_Q) \setminus \{y_{r-1}, y_r\} \subseteq S_{r-2}$, we get $y_r = N - y_{r-1} - \sum_{x \in T'} x = |\sum_{x \in S'} x - \sum_{x \in T'} x| \in D(S_{r-2})$ (as $y_r > 0$), contradicting $y_r \notin D(S_{r-2})$.

Since all weights are integers and $N$ is uniquely achieved, $Q \cup R_Q$ is the unique optimal solution on $P_k \cup R_Q$. $\square$

Hence any winning Solver must satisfy $\mathcal{F}_k \subseteq T_k$: if some $Q \in \mathcal{F}_k$ is absent from $T_k$, Adversary replaces $I_k$ by $R_Q$ (deleting each picked item in rounds $k+1, \dots, n$), forcing final instance $P_n = P_k \cup R_Q$ of size $n$ whose unique optimal solution $Q \cup R_Q$ cannot be reached from $T_k$.

**Step 3 (Lower-bounding $|\mathcal{F}_k|$ via $p$-biased sampling).**
Let $S_k := \sum_{x \in P_k} x$. Since $P_k \subseteq I_0$, $\frac{k}{n}(2 - \delta)N \le S_k \le \frac{k}{n}(2 + \delta)N$. Set $p := \mu / S_k$, where $\mu = (1 - \frac{2r}{n})N$.

**Claim 3.** *$|p - \frac{1}{2}| \le \delta$ (and hence $p \in [\frac{1}{3}, \frac{2}{3}]$).*

*Proof of Claim 3.* Recall $0 < \varepsilon \le \delta \le \frac{1}{6}$, $1 - \varepsilon - \frac{1}{n} \le \frac{k}{n} \le 1 - \varepsilon$, $1 - 2\varepsilon - \frac{2}{n} \le \frac{\mu}{N} \le 1 - 2\varepsilon$, and $\frac{1}{n} \le \frac{\delta}{7776}$.
- For $p \ge \frac{1}{2} - \delta$:
  $$(1 - 2\varepsilon - \tfrac{2}{n}) - (\tfrac{1}{2} - \delta)(1 - \varepsilon)(2 + \delta) = (\tfrac{3}{2}\delta - \varepsilon) + \delta^2(1 - \varepsilon) - \tfrac{3}{2}\varepsilon\delta - \tfrac{2}{n} \ge \bigl(\tfrac{1}{2} - \tfrac{1}{4} - \tfrac{2}{7776}\bigr)\delta > 0.$$
- For $p \le \frac{1}{2} + \delta$:
  $$(\tfrac{1}{2} + \delta)(1 - \varepsilon - \tfrac{1}{n})(2 - \delta) - (1 - 2\varepsilon) = \tfrac{3}{2}\delta - \delta^2 + \varepsilon - \tfrac{3}{2}\varepsilon\delta + \varepsilon\delta^2 - \frac{1 + \tfrac{3}{2}\delta - \delta^2}{n} \ge \bigl(\tfrac{3}{2} - \tfrac{1}{6} - \tfrac{1}{4} - \tfrac{5}{31104}\bigr)\delta > 0.$$
Since $\delta \le \frac{1}{6}$, $p \in [\frac{1}{3}, \frac{2}{3}]$. $\square$

Sample a random subset $Q \subseteq P_k$ by including each $x \in P_k$ independently with probability $p$, and set $W := \sum_{x \in Q} x$.
1. **Concentration of $W$:** $\mathbb{E}[W] = p S_k = \mu$, and
   $$\mathrm{Var}(W) = p(1 - p)\sum_{x \in P_k} x^2 \le \frac{1}{4} \cdot k \cdot (2 + \delta)^2 \frac{N^2}{n^2} \le \frac{(13/6)^2}{4n}N^2 = \frac{169}{144n}N^2.$$
   Since $r \ge 6 n^{2/3}$, $\Delta = \frac{\delta}{2}r\frac{N}{n} \ge 3 n^{-1/2} N$, so $\Delta^2 \ge \frac{9}{n}N^2$. By Chebyshev's inequality, $\Pr[Q \notin \mathcal{F}_k] = \Pr[|W - \mu| > \Delta] \le \frac{169}{1296}$.
2. **Concentration of $|Q|$:** $\mathbb{E}[|Q|] = pk$ and $\mathrm{Var}(|Q|) = k p(1 - p) \le \frac{n}{4}$, so Chebyshev's inequality gives $\Pr[||Q| - pk| > \sqrt{n}] \le \frac{1}{4} = \frac{324}{1296}$.
3. **Combined event:** Putting $\mathcal{F}_k' := \{Q \in \mathcal{F}_k : ||Q| - pk| \le \sqrt{n}\}$, the union bound gives
   $$\Pr[Q \in \mathcal{F}_k'] \ge 1 - \frac{169}{1296} - \frac{324}{1296} = \frac{803}{1296} > \frac{1}{2}.$$
4. **Point probability bound:** Let $H_2(t) := -t\log_2 t - (1 - t)\log_2(1 - t)$. For any $Q \in \mathcal{F}_k'$ of size $q = |Q|$:
   $$\Pr[Q] = p^q(1 - p)^{k - q} = 2^{-k H_2(p)}\left(\frac{p}{1 - p}\right)^{q - pk} \le 2^{-k H_2(p) + \sqrt{n}},$$
   since $p \in [\frac{1}{3}, \frac{2}{3}]$ gives $\max\!\bigl(\frac{p}{1-p}, \frac{1-p}{p}\bigr) \le 2$. Writing $p = \frac{1}{2} + t$ with $|t| \le \delta \le \frac{1}{6}$, we have $H_2(\frac{1}{2}) = 1$, $H_2'(\frac{1}{2}) = 0$, and for all $|u| \le \frac{1}{6}$,
   $$H_2''(\tfrac{1}{2} + u) = -\frac{1}{(\ln 2)(1/4 - u^2)} \ge -\frac{9}{\ln 4} > -8$$
   (as $\ln 4 > \frac{9}{8}$, i.e., $e^9 < 4^8 = 65{,}536$, true since $e^9 < 8104 < 65536$). By Taylor's theorem, $H_2(p) \ge 1 - 4t^2 \ge 1 - 4\delta^2 = 1 - 4 n^{-1/3}$, so $\Pr[Q] \le 2^{-k(1 - 4n^{-1/3}) + \sqrt{n}}$.
5. **Counting $\mathcal{F}_k'$:**
   $$|\mathcal{F}_k| \ge |\mathcal{F}_k'| > 2^{k(1 - 4n^{-1/3}) - \sqrt{n} - 1} \ge 2^{(n - 6n^{2/3} - 1)(1 - 4n^{-1/3}) - \sqrt{n} - 1} \ge 2^{n - 10n^{2/3} - \sqrt{n} - 2} \ge 2^{\,n - 11 n^{2/3}},$$
   since $n^{2/3} - \sqrt{n} = \sqrt{n}(n^{1/6} - 1) \ge 256 \cdot 5 = 1280 > 2$ for all $n \ge 2^{16}$. Thus $|T_k| \ge |\mathcal{F}_k| \ge |\mathcal{F}_k'| \ge 2^{n - 11 n^{2/3}}$. $\square$

---

## Theorem 2 (Direct `(1 - ε)`-Approximation Lower Bound: Exponent `log_3 2 ≈ 0.6309`)

**Theorem 2.** *For every $\varepsilon \in \bigl(0,\, \lceil 4 \cdot 65536^{7/6} \cdot 3^{65536}\rceil^{-1}\bigr)$, let $u(\varepsilon) \ge 65{,}536$ be the largest integer with $\lceil 4 u^{7/6} \cdot 3^u\rceil < 1/\varepsilon$. Then for every integer $n \ge u(\varepsilon)$ (and hence in the worst case over all $n$), every adaptive BT algorithm achieving approximation ratio $1 - \varepsilon$ for Simple Knapsack instances of size $n$ requires width at least*
$$\left(\frac{1}{\varepsilon}\right)^{\log_3 2} \cdot 2^{-12(\log_3(1/\varepsilon))^{2/3}} = \left(\frac{1}{\varepsilon}\right)^{\log_3 2 - o(1)} \approx \left(\frac{1}{\varepsilon}\right)^{0.6309 - o(1)}.$$

*(For $n < u(\varepsilon)$, the width is trivially at most $2^n$.)*

### Proof

Set $u := u(\varepsilon) \ge 65{,}536$ and $N := \lceil 4 u^{7/6} \cdot 3^u\rceil < 1/\varepsilon$, and let $k := u - \lceil 6 u^{2/3}\rceil$. For any $n \ge u$, augment the initial universe $I_0$ of Theorem 1 (for parameters $(u, N)$) with $n - u$ distinct labelled dummy items of weight $0$ (as in ABBIIMP05 Theorem 11). Adversary never deletes the $0$-weight items and updates $D(P_t^{\mathrm{nz}})$ solely from the set $P_t^{\mathrm{nz}}$ of chosen non-zero items. Let $k'$ be the first round after which $|P_{k'}^{\mathrm{nz}}| = k$, and let $\mathcal{F}_k \subseteq 2^{P_{k'}^{\mathrm{nz}}}$ be the family from Theorem 1 ($|\mathcal{F}_k| \ge 2^{u - 11 u^{2/3}}$).

If some $Q \in \mathcal{F}_k$ fails to equal $S \cap P_{k'}^{\mathrm{nz}}$ for every $S \in T_{k'}$, Adversary keeps only the completion $R_Q \subseteq I_{k'}^{\mathrm{nz}}$ of size $u - k$ together with all remaining unpicked $0$-weight items $Z'$. The resulting instance $P_{k'} \cup R_Q \cup Z'$ has exactly $n$ items, optimal value $N$, and every subset whose non-zero part differs from $Q \cup R_Q$ has integer value at most $N - 1 < (1 - \frac{1}{N})N < (1 - \varepsilon)N$. Thus every $(1 - \varepsilon)$-approximate solution has non-zero part $Q \cup R_Q$, contradicting the absence of $Q$ from $\{S \cap P_{k'}^{\mathrm{nz}} : S \in T_{k'}\}$. Hence $|T_{k'}| \ge |\mathcal{F}_k| \ge 2^{u - 11 u^{2/3}}$.

By maximality of $u$, $\frac{1}{\varepsilon} \le \lceil 4(u+1)^{7/6} \cdot 3^{u+1}\rceil \le 15 u^{7/6} \cdot 3^u$ (since $12((u+1)/u)^{7/6} \le 12((u+1)/u)^2 < 14$ and $1 \le u^{7/6} \cdot 3^u$ for $u \ge 65{,}536$). Taking $\log_3$ yields
$$u \ge \log_3(1/\varepsilon) - \tfrac{7}{6}\log_3 u - \log_3 15 \ge \log_3(1/\varepsilon) - u^{2/3}$$
(at $u = 65{,}536$, $\frac{7}{6}\log_3 u + \log_3 15 < 15 \le 1625 < u^{2/3}$, and $\frac{d}{du}(u^{2/3} - \frac{7}{6}\log_3 u) = \frac{2}{3}u^{-1/3} - \frac{7}{6(\ln 3)u} > 0$ for all $u \ge 3$). Since $3^u \le N < 1/\varepsilon$, we have $u \le \log_3(1/\varepsilon)$, so $u - 11 u^{2/3} \ge \log_3(1/\varepsilon) - 12(\log_3(1/\varepsilon))^{2/3}$, giving $2^{u - 11 u^{2/3}} \ge (1/\varepsilon)^{\log_3 2} \cdot 2^{-12(\log_3(1/\varepsilon))^{2/3}}$. $\square$

---

## Theorem 3 (Sharpened `(1 - ε)`-Approximation Lower Bound: Exponent `1`)

By replacing the $3^n$-sized pairwise-difference deletion set $D(S)$ with a Markov subset-sum doubling deletion rule of size $O(2^{n + 12 n^{2/3}})$, we raise the $(1-\varepsilon)$-approximation exponent from $\log_3 2 \approx 0.6309$ to $1$. *(This improves ABBIIMP05's $(1/\varepsilon)^{0.315}$ and `cs/0606064`'s $(1/\varepsilon)^{0.420}$; the remaining gap against Marchetti-Spaccamela's $(1/\varepsilon)^2$ upper bound in ABBIIMP05 Theorem 11 is open.)*

**Theorem 3.** *For every integer $n \ge 2^{16} = 65{,}536$ and every integer $N \ge 4 n^{7/6} \cdot 2^{n + 12 n^{2/3}}$, every adaptive BT algorithm solving Simple Knapsack $(n, N)$ has width at least $2^{n - 11 n^{2/3} - 1}$. Consequently, for every*
$$\varepsilon \in \left(0,\; \left\lceil 4 \cdot 65536^{7/6} \cdot 2^{65536 + 12 \cdot 65536^{2/3}} \right\rceil^{-1}\right),$$
*letting $u'(\varepsilon) \ge 65{,}536$ be the largest integer with $\lceil 4 u^{7/6} \cdot 2^{u + 12 u^{2/3}}\rceil < 1/\varepsilon$, for every integer $n \ge u'(\varepsilon)$ (and hence in the worst case over all $n$), every adaptive BT algorithm achieving approximation ratio $1 - \varepsilon$ for Simple Knapsack instances of size $n$ requires width at least*
$$\frac{1}{\varepsilon} \cdot 2^{-25 (\log_2(1/\varepsilon))^{2/3}} = \left(\frac{1}{\varepsilon}\right)^{1 - O((\log(1/\varepsilon))^{-1/3})}.$$

*(For $n < u'(\varepsilon)$, the width is trivially at most $2^n$.)*

### Proof

Keep the parameters of Theorem 1:
$$\delta := n^{-1/6}, \quad \varepsilon_0 := 6 n^{-1/3}, \quad r := \lceil \varepsilon_0 n \rceil, \quad k := n - r, \quad \mu := N - 2r\tfrac{N}{n}, \quad \Delta := \tfrac{\delta}{2} r \tfrac{N}{n},$$
$$I_0 := \mathbb{Z} \cap \bigl[(2 - \delta)\tfrac{N}{n},\; (2 + \delta)\tfrac{N}{n}\bigr],$$
and set
$$\eta := 2^{-12 n^{2/3}}, \qquad U' := 2^{n + 12 n^{2/3}}.$$
Since $N \ge 4 n^{7/6} U' = \frac{4n}{\delta} U'$, we have $\frac{\delta}{2}\frac{N}{n} \ge 2U' \ge \frac{3}{2}U' + 2$ and $|I_0| \ge 8U' - 1$. For any finite set $S \subseteq \mathbb{Z}$, let $\Sigma(S) := \{\sum_{x \in A} x : A \subseteq S\}$ (so $|\Sigma(S)| \le 2^{|S|}$).

**Step 1 (Doubling-preserving Adversary for rounds $t = 1, \dots, k$).**
Set $D_0^{\mathrm{bad}} := \{0, N\}$ and $I_0' := I_0 \setminus D_0^{\mathrm{bad}}$. After Solver picks $x_t \in I_{t-1}'$ (forming $P_t = P_{t-1} \cup \{x_t\}$), Adversary defines
$$D_t^{\mathrm{bad}} := \bigl\{y \in \mathbb{Z} : |\Sigma(P_t) \cap (\Sigma(P_t) + y)| > \eta |\Sigma(P_t)|\bigr\} \;\cup\; \bigl\{N - s : s \in \Sigma(P_t)\bigr\} \;\cup\; P_t,$$
and sets $I_t' := I_{t-1}' \setminus D_t^{\mathrm{bad}}$.

*Bound on deleted items:* For any finite $A \subseteq \mathbb{Z}$, each ordered pair $(a, b) \in A^2$ satisfies $a - b = y$ for a unique $y \in \mathbb{Z}$, so $\sum_{y \in \mathbb{Z}} |A \cap (A + y)| = |A|^2$. By Markov's inequality, strictly fewer than $|A|/\eta$ integers $y$ satisfy $|A \cap (A + y)| > \eta |A|$. Thus for every $1 \le t \le k$,
$$|D_t^{\mathrm{bad}}| \le \left(\frac{1}{\eta} + 1\right) 2^t + t.$$
Summing over $t = 0, \dots, k$ (noting $r = \lceil 6 n^{2/3}\rceil \ge 10$ for $n \ge 65{,}536$, so $k \le n - 10$ and $2^{k+1} \le 2^{n-9} = \frac{1}{512} \cdot 2^n$):
$$|D_{\mathrm{past}}| := \left|\bigcup_{t=0}^k D_t^{\mathrm{bad}}\right| \le 2 + \left(2^{12 n^{2/3}} + 1\right) 2^{n - 9} + n^2 < \frac{1}{256} U' < \frac{1}{2} U'.$$
(In particular $|I_t'| \ge |I_0| - |D_{\mathrm{past}}| > 8U' - 1 - \frac{1}{2}U' > 0$ for all $t \le k$.)

*Subset-sum invariants:*
1. $N \notin \Sigma(P_t)$ for all $t \le k$ (induction: $N \notin \Sigma(P_0) = \{0\}$, and $x_t \notin \{N - s : s \in \Sigma(P_{t-1})\}$ preserves $N \notin \Sigma(P_t) = \Sigma(P_{t-1}) \cup (\Sigma(P_{t-1}) + x_t)$).
2. $|\Sigma(P_t)| \ge (2 - \eta)|\Sigma(P_{t-1})|$ for all $1 \le t \le k$: at $t = 1$, $|\Sigma(P_1)| = 2 > 2 - \eta$; for $t \ge 2$, $x_t \notin D_{t-1}^{\mathrm{bad}}$ implies $|\Sigma(P_{t-1}) \cap (\Sigma(P_{t-1}) + x_t)| \le \eta|\Sigma(P_{t-1})|$, so $|\Sigma(P_t)| = 2|\Sigma(P_{t-1})| - |\Sigma(P_{t-1}) \cap (\Sigma(P_{t-1}) + x_t)| \ge (2 - \eta)|\Sigma(P_{t-1})|$.

By induction (with $|\Sigma(P_0)| = 1$ and Bernoulli's inequality):
$$|\Sigma(P_k)| \ge (2 - \eta)^k = 2^k\left(1 - \frac{\eta}{2}\right)^k \ge 2^k\left(1 - \frac{k\eta}{2}\right) \ge 2^k - n\eta \cdot 2^{k-1}.$$

**Step 2 (Counting distinct target sums).**
Let $\mathcal{F}_k' \subseteq 2^{P_k}$ be the family from Step 3 of Theorem 1 ($|\mathcal{F}_k'| \ge 2^{n - 11 n^{2/3}}$), let $\sigma : 2^{P_k} \to \Sigma(P_k)$ be the sum map $\sigma(Q) := \sum_{x \in Q} x$, and let $\mathcal{S}_k := \sigma(\mathcal{F}_k') \subseteq \Sigma(P_k) \cap [\mu - \Delta, \mu + \Delta]$. Since $\sigma$ maps $2^{P_k}$ onto $\Sigma(P_k)$,
$$|\mathcal{F}_k'| - |\mathcal{S}_k| = \sum_{s \in \mathcal{S}_k}\bigl(|\sigma^{-1}(s) \cap \mathcal{F}_k'| - 1\bigr) \le \sum_{s \in \Sigma(P_k)}\bigl(|\sigma^{-1}(s)| - 1\bigr) = 2^k - |\Sigma(P_k)| \le n\eta \cdot 2^{k-1}.$$
Because $\eta = 2^{-12 n^{2/3}}$, $k \le n$, and $n \le 2^{n^{2/3}}$ for all $n \ge 1$ (at $n = 65{,}536$, $\log_2 n = 16 \le 1625 < n^{2/3}$), we have $n\eta \cdot 2^{k-1} \le \frac{1}{2} \cdot 2^{n - 11 n^{2/3}}$, hence
$$|\mathcal{S}_k| \ge 2^{n - 11 n^{2/3}} - \frac{1}{2}\cdot 2^{n - 11 n^{2/3}} = 2^{\,n - 11 n^{2/3} - 1}.$$

**Step 3 (Sum-forcing completion $R_s \subseteq I_k'$ for every $s \in \mathcal{S}_k$).**
Fix any $s \in \mathcal{S}_k$ and set $a := (N - s)/r \in \mathbb{Q}$. Since $s \in [\mu - \Delta, \mu + \Delta]$, $|a - 2N/n| \le \frac{\delta}{2}\frac{N}{n}$, so $K_a' := [a - \frac{3}{2}U' - 2,\; a + \frac{3}{2}U' + 2] \subseteq [(2 - \delta)\frac{N}{n}, (2 + \delta)\frac{N}{n}]$ and $K_a' \cap \mathbb{Z} \subseteq I_0$.

Construct $R_s = \{y_1, \dots, y_r\}$ iteratively, writing $S_j := P_k \cup \{y_1, \dots, y_j\}$ and $w_j := \sum_{i=1}^j y_i$. For each $0 \le j \le r - 2$, define
$$B_s(S_j) := \bigl\{q - (s + w_j) : q \in \Sigma(S_j)\bigr\} \;\cup\; \bigl\{N - q : q \in \Sigma(S_j)\bigr\} \;\cup\; S_j, \qquad F_s^{(j)} := D_{\mathrm{past}} \cup B_s(S_j).$$
Since $|S_j| = k + j \le n - 2$, $|\Sigma(S_j)| \le 2^{n-2}$, so $|B_s(S_j)| \le 2^{n-1} + n < \frac{1}{2}U'$, giving $|F_s^{(j)}| < \frac{1}{2}U' + \frac{1}{2}U' = U'$.

- **Phase 3a ($j = 1, \dots, r - 2$).** Maintain $|w_j - ja| \le U' + 1$ by picking $y_j \in [\lceil a \rceil, \lceil a \rceil + U'] \setminus F_s^{(j-1)}$ when $w_{j-1} \le (j - 1)a$, and $y_j \in [\lfloor a \rfloor - U', \lfloor a \rfloor] \setminus F_s^{(j-1)}$ when $w_{j-1} > (j - 1)a$. Each $y_j$ exists (since $|F_s^{(j-1)}| < U' < U' + 1$), lies in $K_a' \cap \mathbb{Z} \setminus D_{\mathrm{past}} \subseteq I_k'$, and avoids $S_{j-1}$. By induction on $j = 0, \dots, r - 2$:
  1. $N \notin \Sigma(S_j)$ (as $y_j \notin \{N - q : q \in \Sigma(S_{j-1})\}$);
  2. Every $T \subseteq S_j$ with $\sum_{x \in T} x = s + w_j$ satisfies $T \setminus P_k = \{y_1, \dots, y_j\}$ and $\sum_{x \in T \cap P_k} x = s$ (if $y_j \in T$, apply IH to $T \setminus \{y_j\}$; if $y_j \notin T$, then $y_j = \sum T - (s + w_{j-1}) \in B_s(S_{j-1}) \subseteq F_s^{(j-1)}$, contradiction).

- **Phase 3b ($y_{r-1}, y_r$).** Let $v := N - s - w_{r-2}$ (so $|v - 2a| \le U' + 1$), $m_1 := \lfloor v/2 \rfloor$, $m_2 := \lceil v/2 \rceil$, and pick $i^* \in \{1, \dots, U' + 1\}$ such that $(y_{r-1}, y_r) := (m_1 - i^*, m_2 + i^*)$ avoids $F_s^{(r-2)}$ (possible since all $2(U' + 1)$ integers are distinct and $|F_s^{(r-2)}| < U' < U' + 1$). Both lie in $K_a' \cap \mathbb{Z} \setminus D_{\mathrm{past}} \subseteq I_k'$, satisfy $y_{r-1} < y_r$, avoid $S_{r-2}$, and sum to $v$.

Take any $T \subseteq P_k \cup R_s$ with $\sum_{x \in T} x = N$:
- *Case 1 ($y_{r-1}, y_r \notin T$):* $T \subseteq S_{r-2}$ sums to $N$, contradicting $N \notin \Sigma(S_{r-2})$.
- *Case 2 ($y_{r-1}, y_r \in T$):* $T' := T \setminus \{y_{r-1}, y_r\} \subseteq S_{r-2}$ sums to $N - v = s + w_{r-2}$, so by Invariant (2) at $j = r - 2$, $\sum_{x \in T \cap P_k} x = \sum_{x \in T' \cap P_k} x = s$.
- *Case 3 (exactly one of $y_{r-1}, y_r$ in $T$):* By symmetry assume $y_{r-1} \in T$ and $y_r \notin T$. Letting $q := \sum_{x \in T \setminus \{y_{r-1}\}} x \in \Sigma(S_{r-2})$, we get $y_r = v - y_{r-1} = (N - s - w_{r-2}) - (N - q) = q - (s + w_{r-2}) \in B_s(S_{r-2}) \subseteq F_s^{(r-2)}$, contradiction.

Since $s \in \Sigma(P_k)$, some $Q \subseteq P_k$ has $\sum Q = s$, so $Q \cup R_s$ achieves the feasible maximum $N$, every other feasible sum is at most $N - 1$, and **every** subset $T \subseteq P_k \cup R_s$ summing to $N$ satisfies $\sum_{x \in T \cap P_k} x = s$. Hence any winning exact Solver satisfies $\sigma(T_k) \supseteq \mathcal{S}_k$, giving $|T_k| \ge |\mathcal{S}_k| \ge 2^{n - 11 n^{2/3} - 1}$.

**Step 4 (Padding to arbitrary $n \ge u'(\varepsilon)$ and converting to `1/ε`).**
Fix $\varepsilon$ in the stated interval, set $u := u'(\varepsilon) \ge 65{,}536$ and $N := \lceil 4 u^{7/6} \cdot 2^{u + 12 u^{2/3}} \rceil < 1/\varepsilon$, and let $k := u - \lceil 6 u^{2/3} \rceil$. For any $n \ge u$, augment the initial universe $I_0'$ (for parameters $(u, N)$) with $n - u$ distinct labelled dummy items of weight $0$, which Adversary never deletes and ignores when updating $D_t^{\mathrm{bad}}$ from the set $P_t^{\mathrm{nz}}$ of chosen non-zero items. Let $k'$ be the first round after which $|P_{k'}^{\mathrm{nz}}| = k$, and let $\mathcal{S}_k \subseteq \Sigma(P_{k'}^{\mathrm{nz}}) \cap [\mu - \Delta, \mu + \Delta]$ be the sum family of Step 2 ($|\mathcal{S}_k| \ge 2^{u - 11 u^{2/3} - 1}$).

We claim that every sum $s \in \mathcal{S}_k$ must occur as $\sum_{x \in S \cap P_{k'}^{\mathrm{nz}}} x$ for at least one $S \in T_{k'}$. Indeed, if some $s \in \mathcal{S}_k$ does not occur in $\bigl\{\sum_{x \in S \cap P_{k'}^{\mathrm{nz}}} x : S \in T_{k'}\bigr\}$, Adversary retains only the completion $R_s \subseteq I_{k'}^{\mathrm{nz}}$ of size $u - k$ together with all remaining unpicked $0$-weight items $Z'$. The resulting instance $P_{k'} \cup R_s \cup Z'$ has exactly $n$ items and optimal value $N$; since $0$-weight items contribute nothing to any sum, every subset $T$ with $\sum_{x \in T} x \ge (1 - \varepsilon)N > (1 - \frac{1}{N})N = N - 1$ must have integer sum $N$, and hence by Step 3 must satisfy $\sum_{x \in T \cap P_{k'}^{\mathrm{nz}}} x = s$. Thus no extension of any $S \in T_{k'}$ is a $(1 - \varepsilon)$-approximate solution, so Adversary wins. Therefore $|T_{k'}| \ge \bigl|\{\sum_{x \in S \cap P_{k'}^{\mathrm{nz}}} x : S \in T_{k'}\}\bigr| \ge |\mathcal{S}_k| \ge 2^{u - 11 u^{2/3} - 1}$.

Finally, by maximality of $u$,
$$\frac{1}{\varepsilon} \le \lceil 4 (u + 1)^{7/6} \cdot 2^{(u + 1) + 12(u + 1)^{2/3}} \rceil \le 18 u^{7/6} \cdot 2^{u + 12 u^{2/3}},$$
since $(u + 1)^{2/3} - u^{2/3} \le \frac{2}{3} u^{-1/3} < \frac{1}{12}$ (as $u^{1/3} \ge 2^{16/3} > 40 > 8$), giving $2^{(u+1) + 12(u+1)^{2/3}} < 4 \cdot 2^{u + 12 u^{2/3}}$, and $16 \cdot ((u+1)/u)^{7/6} < 17$ with $+1$ absorbed into $18$. Setting $L := \log_2(1/\varepsilon)$ and taking $\log_2$ gives
$$L \le u + 12 u^{2/3} + \tfrac{7}{6}\log_2 u + \log_2 18 \le u + 13 u^{2/3} \le u + 13 L^{2/3}$$
(as $\frac{7}{6}\log_2 u + \log_2 18 < 23 < 1625 < u^{2/3}$ at $u = 65{,}536$, the derivative $\frac{2}{3}u^{-1/3} - \frac{7}{6(\ln 2)u} > 0$ for all $u \ge 5$, and $2^u \le N < 1/\varepsilon \implies u \le L$). Hence $u - 11 u^{2/3} - 1 \ge L - 24 L^{2/3} - 1 \ge L - 25 L^{2/3}$, so the width is at least
$$2^{u - 11 u^{2/3} - 1} \ge \frac{1}{\varepsilon} \cdot 2^{-25(\log_2(1/\varepsilon))^{2/3}} = \left(\frac{1}{\varepsilon}\right)^{1 - O((\log(1/\varepsilon))^{-1/3})}. \qquad \square$$

---

## Theorem 4 (Semi-Revocable Adaptive BT — Optimal Asymptotic Exponent `1`)

**Theorem 4.** *Even in the semi-revocable adaptive BT model (where Solver may revoke previous accept decisions, subject to maintaining feasibility $\sum_{x \in F} x \le N$ for every $F \in T_t$), for every integer $n \ge 65{,}536$ and every $N \ge 4 n^{7/6} \cdot 3^n$, any exact algorithm for Simple Knapsack $(n, N)$ requires width at least*
$$2^{\,(1 - H_2(2 n^{-1/6})) n - 11 n^{2/3}} = 2^{\,n - O(n^{5/6} \log n)} = 2^{(1 - o(1)) n}.$$

### Proof

Run the exact same Adversary strategy as in Theorem 1, keeping the family $\mathcal{F}_k'$ of size $|\mathcal{F}_k'| \ge 2^{n - 11 n^{2/3}}$. For any winning semi-revocable Solver, every $Q \in \mathcal{F}_k'$ must be contained in some feasible partial solution $F \in T_k$ (otherwise Adversary completes $P_k$ with $R_Q$ and no $F \in T_k$ can revoke down to the unique optimal intersection $Q$).

Consider any feasible $F \subseteq P_k$ ($\sum_{x \in F} x \le N$). Since every item of $P_k$ has weight at least $(2 - \delta)\frac{N}{n}$,
$$|F| \le \frac{N}{(2 - \delta)N/n} = \frac{n}{2 - \delta} \le \left(\frac{1}{2} + \frac{\delta}{2}\right) n$$
(as $(1 + \delta)(2 - \delta) = 2 + \delta - \delta^2 \ge 2$ for $\delta \in [0, 1]$). Every $Q \in \mathcal{F}_k'$ satisfies $|Q| \ge pk - \sqrt{n} \ge (\frac{1}{2} - \delta)(n - 6n^{2/3} - 1) - \sqrt{n} \ge (\frac{1}{2} - \delta)n - 3n^{2/3} - \sqrt{n} - 1$ (using $\frac{1}{2} - \delta \le \frac{1}{2}$). Hence whenever $Q \subseteq F$ with $Q \in \mathcal{F}_k'$,
$$|F \setminus Q| = |F| - |Q| \le \tfrac{3}{2}\delta n + 3 n^{2/3} + \sqrt{n} + 1 \le 2\delta n,$$
since for $n \ge 65{,}536$, $\frac{3}{n^{1/6}} + \frac{1}{n^{1/3}} + \frac{1}{n^{5/6}} \le 0.4974 < 0.5$ (and this expression is strictly decreasing in $n$).

Therefore each $F \in T_k$ contains at most
$$\sum_{j=0}^{\lfloor 2\delta n \rfloor} \binom{|F|}{j} \le \sum_{j=0}^{\lfloor 2\delta n \rfloor} \binom{n}{j} \le 2^{H_2(2\delta) n}$$
members of $\mathcal{F}_k'$, using the standard binomial tail bound $\sum_{j=0}^{\lfloor qn \rfloor}\binom{n}{j} \le 2^{H_2(q)n}$ for $0 < q \le \frac{1}{2}$ (valid as $2\delta \le \frac{1}{3} < \frac{1}{2}$). Dividing $|\mathcal{F}_k'|$ by $2^{H_2(2\delta)n}$ yields
$$|T_k| \ge 2^{\,(1 - H_2(2 n^{-1/6})) n - 11 n^{2/3}} = 2^{n - O(n^{5/6} \log n)}. \qquad \square$$

---

## Remaining Open Questions

1. **$(1 - \varepsilon)$-approximation exponent gap:** For Simple Knapsack in adaptive BT, the width exponent now lies in $[1, 2]$ (Theorem 3 vs. Marchetti-Spaccamela's $(1/\varepsilon)^2$ upper bound in ABBIIMP05 Theorem 11). Determining the exact exponent (e.g., for $n = \Theta(1/\varepsilon)$) remains open.
2. **Lower-order factors & stronger BT models:** Closing the $2^{O(n^{2/3})}$ slack in exact Simple Knapsack (e.g., whether $2^{n - O(\sqrt{n})}$ or $\Omega(2^n / \mathrm{poly}(n))$ holds), and determining optimal exponents for **fully adaptive** BT (ABBIIMP05 Theorem 31 gives $2^{\Omega(n)}$) and memoized BT, remain open.
