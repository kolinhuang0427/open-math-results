# Proof: Randomized Pairwise-Equality Query Lower Bound for `MEMORY`

In the `MEMORY` problem (`arXiv:1712.01330v2`), the input is a sequence $x = (x_1, \dots, x_{2n})$ consisting of $n$ pairs of equal cards bearing distinct symbols, defining a hidden perfect matching $M(x)$ on $[2n]$ (with $\{i, j\} \in M(x) \iff i \neq j \text{ and } x_i = x_j$). A query strategy accesses $x$ only through adaptive pairwise equality queries of the form ``is $x_i = x_j$?'' ($1 \le i < j \le 2n$) and must output all $n$ matched pairs $M(x)$.

---

## Theorem 1 (Randomized Pairwise-Equality Lower Bound)

Let $\alpha \in (0, 1]$, let $n \ge 1$ be an integer, and let $Q$ be a nonnegative integer with $Q \le \frac{\alpha}{64} n^2$. Then every randomized (possibly adaptive, unbounded-space) query strategy $\mathcal{R}$ for `MEMORY` making at most $Q$ pairwise equality queries satisfies
$$\inf_{x} \Pr_{\mathcal{R}}\big[\mathcal{R}(x) = M(x)\big] \;\le\; \frac{\alpha}{4} + \frac{4}{n}.$$
In particular:
1. For all $n > \frac{16}{3\alpha}$, any randomized strategy succeeding with probability at least $\alpha$ on every valid input must make strictly more than $\frac{\alpha}{64} n^2$ queries in the worst case. (Taking $\alpha = 2/3$ gives $Q > \frac{1}{96} n^2$ for all $n \ge 9$; taking $\alpha = 1/2$ gives $Q > \frac{1}{128} n^2$ for all $n \ge 11$.)
2. **(Zero-error / Las Vegas)** For all $n \ge 16$, every randomized strategy that outputs $M(x)$ with probability $1$ on every valid input makes at least $\frac{1}{128} n^2$ queries in expectation (on its worst-case input).
3. **(Expected-query bounded-error)** For all $n \ge 16$, every randomized strategy that outputs $M(x)$ with probability at least $2/3$ on every valid input makes at least $\frac{1}{384} n^2$ queries in expectation (on its worst-case input).

*(This settles the conjecture of Chakrabarti and Chen, `arXiv:1712.01330v2`, `concl.tex` L11, in optimal $\Omega(n^2)$ form without polylogarithmic loss.)*

**Corollary 2 (Randomized Blind-Player Model).** For all $n \ge 16$ and all $S$ with $\log_2 n \le S \le n \log_2 n$, every randomized $(S, T)$-strategy for `MEMORY` in the blind player model (whether Las Vegas with expected time $T$, or bounded-error with success probability $\ge 2/3$ and worst-case or expected time $T$) satisfies $ST = \Omega(n^2 \log n)$.

---

## Lemma 3 (Edge Probability in Almost-Complete Bipartite Graphs)

Let $H = (U_L \sqcup U_R, E)$ be a bipartite graph with $|U_L| = |U_R| = m \ge 1$, and suppose every vertex of $H$ has at most $d$ non-neighbors in the opposite part (i.e., $\delta(H) \ge m - d$), with $m > 2d$. Let $\mathcal{M}(H)$ denote the set of perfect matchings of $H$. For every edge $e = (i, j) \in E$, writing $\mathcal{M}_1(e) := \{M \in \mathcal{M}(H) : e \in M\}$ and $\mathcal{M}_0(e) := \mathcal{M}(H) \setminus \mathcal{M}_1(e)$, we have
$$|\mathcal{M}_1(e)| \cdot (m - 2d) \;\le\; |\mathcal{M}(H)|.$$
In particular, if $\mathcal{M}(H) \neq \emptyset$, then
$$\frac{|\mathcal{M}_1(e)|}{|\mathcal{M}(H)|} \;\le\; \frac{1}{m - 2d} \qquad\text{and}\qquad \frac{1}{|\mathcal{M}(H)|} \;\le\; \frac{1}{m - 2d}.$$

### Proof of Lemma 3

Define a set of pairs $\mathcal{S} \subseteq \mathcal{M}_1(e) \times \mathcal{M}_0(e)$ as follows: $(M, M') \in \mathcal{S}$ if and only if there exists an edge $(u, v) \in M \setminus \{e\}$ (with $u \in U_L, v \in U_R$) such that $(i, v) \in E$, $(u, j) \in E$, and
$$M' = \big(M \setminus \{(i, j), (u, v)\}\big) \cup \{(i, v), (u, j)\}.$$
(Since $M$ is a perfect matching, $u \neq i$ and $v \neq j$, so $M'$ is indeed a perfect matching of $H$ not containing $e$.)

- **Lower bound on $|\mathcal{S}|$:** Fix any $M \in \mathcal{M}_1(e)$. There are $m - 1$ edges $(u, v) \in M \setminus \{e\}$. At most $d$ of these satisfy $(i, v) \notin E$ (since $i$ has at most $d$ non-neighbors in $U_R$, and distinct edges of $M$ have distinct right endpoints $v$), and at most $d$ satisfy $(u, j) \notin E$ (since $j$ has at most $d$ non-neighbors in $U_L$, and distinct edges of $M$ have distinct left endpoints $u$). Different choices of $(u, v)$ yield distinct matchings $M'$ (since $M'(i) = v$). Thus $M$ participates in at least $m - 1 - 2d$ pairs in $\mathcal{S}$, giving
  $$|\mathcal{S}| \;\ge\; (m - 1 - 2d)\, |\mathcal{M}_1(e)|.$$
- **Upper bound on $|\mathcal{S}|$:** Fix any $M' \in \mathcal{M}_0(e)$. Let $v$ be the unique partner of $i$ in $M'$, and let $u$ be the unique partner of $j$ in $M'$. Since $(i, j) \notin M'$, we have $u \neq i$ and $v \neq j$. Any $M \in \mathcal{M}_1(e)$ with $(M, M') \in \mathcal{S}$ must equal $(M' \setminus \{(i, v), (u, j)\}) \cup \{(i, j), (u, v)\}$. Thus $M'$ participates in at most $1$ pair in $\mathcal{S}$, giving
  $$|\mathcal{S}| \;\le\; |\mathcal{M}_0(e)| = |\mathcal{M}(H)| - |\mathcal{M}_1(e)|.$$

Combining the two inequalities gives $(m - 1 - 2d)|\mathcal{M}_1(e)| \le |\mathcal{M}(H)| - |\mathcal{M}_1(e)|$, i.e., $(m - 2d)|\mathcal{M}_1(e)| \le |\mathcal{M}(H)|$. When $\mathcal{M}(H) \neq \emptyset$, dividing by $(m - 2d)|\mathcal{M}(H)| > 0$ yields $|\mathcal{M}_1(e)| / |\mathcal{M}(H)| \le 1/(m - 2d)$. For the final inequality, choose any $M^* \in \mathcal{M}(H)$ and any edge $e^* \in M^*$ (possible since $m \ge 1$); then $1 \le |\mathcal{M}_1(e^*)|$, so $1/|\mathcal{M}(H)| \le |\mathcal{M}_1(e^*)| / |\mathcal{M}(H)| \le 1/(m - 2d)$. $\blacksquare$

*(Note: Lemma 3 does not even require $\mathcal{M}_1(e) \neq \emptyset$ for the first inequality; if $\mathcal{M}_1(e) = \emptyset$ then $0 \le |\mathcal{M}(H)|$ holds trivially.)*

---

## Proof of Theorem 1

### Step 1: Hard distribution and Yao's minimax principle

Let $L = \{1, \dots, n\}$ and $R = \{n+1, \dots, 2n\}$. Sample a bijection $\pi : L \to R$ uniformly at random, and set the input card values to $x_i := \pi(i) - n$ for $i \in L$ and $x_{n+j} := j$ for $j \in [n]$; the hidden matching is $M_\pi = \{\{i, \pi(i)\} : i \in L\}$. (As in `blind.tex` L8, any valid instance satisfies $x_i = x_j$ iff $\{i, j\} \in M_\pi$, so queries with both endpoints in $L$ or both in $R$ always return ``No'' and need not be charged.)

By Yao's minimax principle (averaging over the internal random coins of $\mathcal{R}$), there exists a **deterministic** adaptive query strategy $\mathcal{A}$ making at most $Q$ pairwise equality queries such that
$$\Pr_{\pi}[\mathcal{A}(x_\pi) = M_\pi] \;\ge\; \inf_{x} \Pr_{\mathcal{R}}[\mathcal{R}(x) = M(x)].$$
It suffices to prove that $\Pr_{\pi}[\mathcal{A}(x_\pi) = M_\pi] \le \frac{\alpha}{4} + \frac{4}{n}$.

### Step 2: Threshold-reveal simulation $\mathcal{A}'$

Set the degree threshold $\tau := \lceil n/8 \rceil$ and the non-neighbor bound $d := \lfloor n/8 \rfloor$. Note that $\tau \ge n/8$, $d \le n/8$, and $\tau - 1 \le d$ for every integer $n \ge 1$. (Verify: if $n = 8q$, $\tau - 1 = q - 1 < q = d$; if $n = 8q + r$ with $1 \le r \le 7$, $\tau - 1 = q = d$.)

We augment $\mathcal{A}$ to an algorithm $\mathcal{A}'$ that simulates $\mathcal{A}$ with the aid of an oracle maintaining:
- sets of currently unmatched vertices $U_L \subseteq L$ and $U_R \subseteq R$ (initially $U_L = L$, $U_R = R$),
- the set $N \subseteq U_L \times U_R$ of pairs known to be non-edges (initially $N = \emptyset$),
- the bipartite knowledge graph $H = (U_L \sqcup U_R,\; (U_L \times U_R) \setminus N)$,
- the set $P$ of already-revealed matched pairs (initially $P = \emptyset$),
- a counter $c(v) \in \mathbb{Z}_{\ge 0}$ for each vertex $v \in L \cup R$ (initially $0$), and
- sets $B_L \subseteq L$, $B_R \subseteq R$ of vertices that triggered threshold reveals (initially $\emptyset$).

Whenever $\mathcal{A}$ issues a query ``is $x_i = x_j$?'' (with $i < j$):
- If $i, j$ lie in the same part ($L$ or $R$), $\mathcal{A}'$ answers ``No'' internally (not charged).
- Otherwise relabel so $i \in L, j \in R$.
  - If either $i \notin U_L$ or $j \notin U_R$, its match is already in $P$, so $\mathcal{A}'$ answers ``Yes'' or ``No'' internally (not charged).
  - If $(i, j) \in N$, $\mathcal{A}'$ answers ``No'' internally (not charged).
  - Otherwise $(i, j) \in E(H)$ is a **charged query**. The oracle answers ``Yes'' iff $\pi(i) = j$, increments both $c(i)$ and $c(j)$ by $1$, and updates the state as follows:
    1. If $\pi(i) = j$: add $(i, j)$ to $P$ and remove $i$ from $U_L$ and $j$ from $U_R$ (and remove any edges incident to $i$ or $j$ from $N$). If additionally $c(i) = \tau$, record $i$ in $B_L$; if $c(j) = \tau$, record $j$ in $B_R$.
    2. If $\pi(i) \neq j$: add $(i, j)$ to $N$. Then:
       - If $c(i) = \tau$: add $i$ to $B_L$, reveal $v := \pi(i) \in U_R$, add $(i, v)$ to $P$, and remove $i$ from $U_L$ and $v$ from $U_R$ (and incident edges from $N$).
       - If $c(j) = \tau$ and $j$ is still in $U_R$: add $j$ to $B_R$, reveal $u := \pi^{-1}(j) \in U_L$, add $(u, j)$ to $P$, and remove $u$ from $U_L$ and $j$ from $U_R$ (and incident edges from $N$).

When $\mathcal{A}$ halts and outputs a matching $\widehat{M}$, $\mathcal{A}'$ outputs the same matching $\widehat{M}$. Since $\mathcal{A}'$ simulates every query answer of $\mathcal{A}$ identically and makes at most $Q$ charged queries (each charged query corresponds to a distinct query of $\mathcal{A}$), we have $\Pr_\pi[\mathcal{A}'(x_\pi) = M_\pi] = \Pr_\pi[\mathcal{A}(x_\pi) = M_\pi]$.

Index the charged queries by $t = 1, 2, \dots, Q$, and let $\mathcal{H}_t$ denote the complete history after the $t$-th charged query (consisting of the sequence of all oracle answers and revealed pairs up to step $t$, stopping if $\mathcal{A}$ has already halted), with state $(U_L^{(t)}, U_R^{(t)}, N^{(t)}, H_t, P^{(t)}, c^{(t)}, B_L^{(t)}, B_R^{(t)})$.

### Step 3: Exact invariants

1. **Non-neighbor bound:** At every step $t$, every vertex $v \in U_L^{(t)} \cup U_R^{(t)}$ has $c^{(t)}(v) \le \tau - 1 \le d$, because any vertex reaching $c(v) = \tau$ is immediately removed from $U_L \cup U_R$. Since every pair added to $N$ between vertices in $U_L^{(t)} \cup U_R^{(t)}$ incremented both endpoints' counters by $1$, every vertex of $H_t$ has at most $d$ non-neighbors in $H_t$ (i.e., $\delta(H_t) \ge |U_L^{(t)}| - d$).

2. **Threshold-set bound:** Every vertex placed in $B_L$ had its counter reach $\tau$ via distinct charged queries while in $U_L$, and once placed in $B_L$ is never in $U_L$ again. Since each charged query increments $c(i)$ for exactly one $i \in U_L$, we have $|B_L^{(t)}| \cdot \tau \le t \le Q \le \frac{\alpha}{64} n^2 \le \frac{1}{64} n^2$, so $|B_L^{(t)}| \le \frac{n^2/64}{n/8} = \frac{n}{8}$. Symmetrically, $|B_R^{(t)}| \le \frac{n}{8}$. Thus $|B_L^{(t)}| + |B_R^{(t)}| \le \frac{n}{4}$ always.

3. **Pair-removal bound:** Define $I_t := 1$ if $\mathcal{A}'$ makes a $t$-th charged query $(i_t, j_t)$ with $m_{t-1} := |U_L^{(t-1)}| \ge n/2$ and $\pi(i_t) = j_t$, and $I_t := 0$ otherwise. Set $Y_t := \sum_{s=1}^t I_s$ and $Y := Y_Q$.
   Every step $s$ removes either $1$ pair (in rule 1, where $\pi(i_s) = j_s$, or in rule 2 if only one of $i_s, j_s$ triggers) or $2$ pairs (in rule 2 if both $i_s$ and $j_s$ trigger). Every pair removed in rule 2 increases $|B_L| + |B_R|$ by $1$, and every pair removed in rule 1 while $m_{s-1} \ge n/2$ increases $Y$ by $1$. Consequently, on the event $Y < n/4$, we prove by induction on $t = 0, 1, \dots, Q$ that $m_t > n/2$:
   - Base $t = 0$: $m_0 = n > n/2$.
   - Step $t - 1 \to t$: By induction $m_{t-1} > n/2$, so every pair removed in steps $1, \dots, t$ was counted in $|B_L^{(t)}| + |B_R^{(t)}| + Y_t$. Hence
     $$m_t = n - |P^{(t)}| \;\ge\; n - \big(|B_L^{(t)}| + |B_R^{(t)}|\big) - Y_t \;\ge\; n - \frac{n}{4} - Y \;>\; \frac{n}{2}.$$
   In particular, on the event $Y < n/4$, the final graph $H_{\mathrm{end}} = H_Q$ has $m_{\mathrm{end}} := |U_L^{(Q)}| > n/2$ vertices on each side.

4. **Conditional uniformity:** We prove by induction on $t = 0, 1, \dots, Q$ that for every reachable history $\mathcal{H}_t$, conditioned on $\mathcal{H}_t$, the restriction $\pi|_{U_L^{(t)}} : U_L^{(t)} \to U_R^{(t)}$ is uniformly distributed over $\mathcal{M}(H_t)$.
   - Base $t = 0$: $H_0 = K_{n, n}$, $P^{(0)} = \emptyset$, and $\pi$ is uniform on $S_n = \mathcal{M}(K_{n, n})$.
   - Step $t - 1 \to t$: Condition on $\mathcal{H}_{t-1}$. Since $\mathcal{A}$ is deterministic, whether a $t$-th charged query occurs, which edge $(i_t, j_t) \in E(H_{t-1})$ it asks, and the updated counters $c^{(t)}(i_t) = c^{(t-1)}(i_t) + 1$, $c^{(t)}(j_t) = c^{(t-1)}(j_t) + 1$ are all completely determined by $\mathcal{H}_{t-1}$. Thus the set of pairs $P^{(t)} \setminus P^{(t-1)}$ revealed at step $t$ and the indicator of whether $(i_t, j_t)$ was answered ``No'' are determined by $\pi|_{U_L^{(t-1)}}$, and conditioning on their realized values restricts $\mathcal{M}(H_{t-1})$ to precisely the matchings agreeing with $P^{(t)} \setminus P^{(t-1)}$ and avoiding $(i_t, j_t)$ (when answered ``No''), which are in exact bijection with $\mathcal{M}(H_t)$ (via deleting $P^{(t)} \setminus P^{(t-1)}$). Hence $\pi|_{U_L^{(t)}}$ is uniform over $\mathcal{M}(H_t)$.

### Step 4: Finishing the bound

Fix any $t \in \{1, \dots, Q\}$ and any reachable history $\mathcal{H}_{t-1}$. If $\mathcal{A}'$ halts before making a $t$-th charged query or if $m_{t-1} < n/2$, then $I_t = 0$. Otherwise $m_{t-1} \ge n/2$, so $m_{t-1} - 2d \ge \frac{n}{2} - \frac{n}{4} = \frac{n}{4} > 0$. By Invariants 1 and 4 and Lemma 3 (applied to $H_{t-1}$ and $e = (i_t, j_t) \in E(H_{t-1})$), noting that $\mathcal{M}(H_{t-1}) \neq \emptyset$ since the realized $\pi|_{U_L^{(t-1)}}$ belongs to it:
$$\Pr[I_t = 1 \mid \mathcal{H}_{t-1}] \;=\; \frac{|\mathcal{M}_1((i_t, j_t))|}{|\mathcal{M}(H_{t-1})|} \;\le\; \frac{1}{m_{t-1} - 2d} \;\le\; \frac{4}{n}.$$
Taking expectations over $\mathcal{H}_{t-1}$ and summing over $t = 1, \dots, Q$ yields
$$\mathbb{E}[Y] \;=\; \sum_{t=1}^Q \mathbb{E}[I_t] \;\le\; \frac{4Q}{n} \;\le\; \frac{4}{n} \cdot \frac{\alpha n^2}{64} \;=\; \frac{\alpha n}{16}.$$
By Markov's inequality,
$$\Pr\!\left[Y \ge \frac{n}{4}\right] \;\le\; \frac{\alpha n / 16}{n / 4} \;=\; \frac{\alpha}{4}.$$

Now consider any complete transcript $\mathcal{H}_Q$ (at termination of $\mathcal{A}'$) on which $Y < n/4$. By Invariants 1 and 3, $H_Q$ has $m_{\mathrm{end}} > n/2$ vertices on each side and every vertex has at most $d \le n/8$ non-neighbors, so $m_{\mathrm{end}} - 2d > \frac{n}{2} - \frac{n}{4} = \frac{n}{4} > 0$. Because $\mathcal{A}$ is deterministic, $\mathcal{A}'$ outputs a single fixed matching $\widehat{M}$ determined by $\mathcal{H}_Q$. By Invariant 4, conditioned on $\mathcal{H}_Q$, $\pi|_{U_L^{(Q)}}$ is uniform over $\mathcal{M}(H_Q)$ (which is nonempty since $\mathcal{H}_Q$ is reachable), so $\Pr[\widehat{M} = M_\pi \mid \mathcal{H}_Q]$ is either $0$ or $1/|\mathcal{M}(H_Q)|$. Applying Lemma 3 to $H_Q$ gives
$$\Pr[\mathcal{A}'(x_\pi) = M_\pi \mid \mathcal{H}_Q] \;\le\; \frac{1}{|\mathcal{M}(H_Q)|} \;\le\; \frac{1}{m_{\mathrm{end}} - 2d} \;\le\; \frac{4}{n}.$$
(Note that if $n < 4$, $\frac{4}{n} > 1$ so the theorem bound holds trivially.)

Therefore,
$$\Pr_{\pi}[\mathcal{A}(x_\pi) = M_\pi] = \Pr_{\pi}[\mathcal{A}'(x_\pi) = M_\pi] \;\le\; \Pr\!\left[Y \ge \frac{n}{4}\right] + \Pr\!\left[\mathcal{A}'(x_\pi) = M_\pi \;\wedge\; Y < \frac{n}{4}\right] \;\le\; \frac{\alpha}{4} + \frac{4}{n}.$$

### Step 5: Consequences (1)–(3) and Corollary 2

1. If $n > \frac{16}{3\alpha}$, then $\frac{\alpha}{4} + \frac{4}{n} < \frac{\alpha}{4} + \frac{3\alpha}{4} = \alpha$, so no randomized strategy making at most $\frac{\alpha}{64} n^2$ queries can succeed with probability at least $\alpha$ on all valid inputs. (For $\alpha = 2/3$: $n > 8$, i.e., $n \ge 9$; for $\alpha = 1/2$: $n > 32/3$, i.e., $n \ge 11$.)
2. Take $\alpha = 1$ and $Q = \lfloor n^2 / 64 \rfloor$. For $n \ge 16$, we have $\frac{1}{4} + \frac{4}{n} \le \frac{1}{2}$. If a zero-error randomized strategy had $\mathbb{E}[Q_{\mathrm{used}}] < \frac{n^2}{128}$ on every valid input, then since $\lfloor n^2/64 \rfloor + 1 > n^2/64$, Markov's inequality gives $\Pr[Q_{\mathrm{used}} > \lfloor n^2/64 \rfloor] = \Pr[Q_{\mathrm{used}} \ge \lfloor n^2/64 \rfloor + 1] \le \frac{\mathbb{E}[Q_{\mathrm{used}}]}{\lfloor n^2/64 \rfloor + 1} < \frac{n^2/128}{n^2/64} = \frac{1}{2}$ on every input. Thus truncating the strategy at $Q = \lfloor n^2/64 \rfloor$ queries (outputting an arbitrary matching if it has not halted) succeeds with probability $> \frac{1}{2}$ on every input, contradicting $\le \frac{1}{2}$.
3. Similarly, for $n \ge 16$, if a randomized strategy with success probability $\ge 2/3$ had $\mathbb{E}[Q_{\mathrm{used}}] < \frac{n^2}{384}$ on every input, then $\Pr[Q_{\mathrm{used}} > \lfloor n^2/64 \rfloor] \le \frac{\mathbb{E}[Q_{\mathrm{used}}]}{\lfloor n^2/64 \rfloor + 1} < \frac{n^2/384}{n^2/64} = \frac{1}{6}$, so truncating at $Q = \lfloor n^2/64 \rfloor$ succeeds with probability $> \frac{2}{3} - \frac{1}{6} = \frac{1}{2}$ on every input, again contradicting $\le \frac{1}{2}$.
4. **Proof of Corollary 2:** In the blind player model (`blind.tex` L4), a strategy with $S$ bits of memory stores a working set of size at most $s = \lfloor S / \log_2 n \rfloor$ (with $s \ge 1$ when $S \ge \log_2 n$). Examining one card reveals the answers to at most $s$ pairwise equality queries (comparing the newly examined card against all cards currently in memory). Thus any randomized $(S, T)$-strategy (Las Vegas or bounded-error $2/3$, worst-case or expected $T$) yields a randomized pairwise-equality query strategy making at most $sT$ (worst-case or expected) queries with the same success probability. By Theorem 1(1)–(3), $sT \ge \frac{1}{384} n^2$ for all $n \ge 16$, so $ST \ge s T \log_2 n \ge \frac{1}{384} n^2 \log_2 n = \Omega(n^2 \log n)$. $\blacksquare$
