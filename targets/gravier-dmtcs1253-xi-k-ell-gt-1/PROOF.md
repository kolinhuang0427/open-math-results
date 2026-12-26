# Proof: $\liminf_{k \to \infty} \Xi(k, \ell)/k \ge \frac{1}{1 - \frac{1}{\ell}(1 - \frac{1}{\ell})^{\ell - 1}} > 1$ for Every $\ell \ge 2$

## Theorem Statement

For integers $n \ge k \ge 1$ and $\ell \ge 1$, recall that $\mathrm{Gr}(n, k, \ell)$ denotes the set of simple undirected graphs $G = (V, E)$ on $n$ vertices such that every $k$-element subset $C \subseteq V$ is a $(1, \le \ell)$-identifying set (i.e., $N_G[X] \cap C \ne N_G[Y] \cap C$ for all distinct $X, Y \subseteq V$ with $|X|, |Y| \le \ell$), and
$$\Xi(k, \ell) := \max\{n \ge k : \mathrm{Gr}(n, k, \ell) \ne \emptyset\}.$$

For every integer $\ell \ge 2$, define
$$p_\ell := \frac{1}{\ell}\left(1 - \frac{1}{\ell}\right)^{\ell - 1} \in \left(0, \tfrac{1}{4}\right].$$
(For example, $p_2 = \frac{1}{4}$, $p_3 = \frac{4}{27}$, $p_4 = \frac{27}{256}$.)

**Theorem 1.** *For every integer $\ell \ge 2$,*
$$\limsup_{k \to \infty} \frac{\Xi(k, \ell)}{k} \ge \liminf_{k \to \infty} \frac{\Xi(k, \ell)}{k} \ge \frac{1}{1 - p_\ell} > 1 + \frac{1}{e \ell} > 1.$$
*In particular, this answers the explicit yes/no question of Problem 35 (*DMTCS* **16:1**, 2014, p. 85) affirmatively for every $\ell \ge 2$. Moreover, for $\ell = 2$ we obtain*
$$\frac{4}{3} \le \liminf_{k \to \infty} \frac{\Xi(k, 2)}{k} \le \limsup_{k \to \infty} \frac{\Xi(k, 2)}{k} \le 1 + \frac{1}{\sqrt{2}},$$
*and for every $\ell \ge 2$, the witnessing graphs $G \in \mathrm{Gr}(n, k, \ell)$ may also be chosen connected (indeed, with minimum degree $\delta(G) \ge (\frac{1}{\ell} - \varepsilon) n$ and diameter $2$).*

---

## Lemma 1 (Exact Symmetric-Difference Probability Lower Bound in $G(n, 1/\ell)$)

Fix an integer $\ell \ge 2$, set $p := \frac{1}{\ell}$ and $q := 1 - p = \frac{\ell - 1}{\ell}$, and let $G \sim G(n, p)$ be the Erdős–Rényi random graph on vertex set $V = \{1, \dots, n\}$ where each pair of distinct vertices is included as an edge independently with probability $p$.

Let $X, Y \subseteq V$ be distinct subsets with $|X|, |Y| \le \ell$, and let $v \in V \setminus (X \cup Y)$. Define the event $E_v(X, Y) := \{v \in N_G[X] \triangle N_G[Y]\}$. Then:
1. *(Independence)* For fixed $X, Y$, the events $\{E_v(X, Y) : v \in V \setminus (X \cup Y)\}$ are mutually independent.
2. *(Uniform lower bound)* For every $v \in V \setminus (X \cup Y)$,
   $$\mathbb{P}\bigl(E_v(X, Y)\bigr) \ge p_\ell = p q^{\ell - 1}.$$
   Moreover, equality holds when $|X| = \ell$, $Y \subset X$, and $|Y| = \ell - 1$ (so $p = 1/\ell$ is optimal for $G(n, p)$).

*Proof.*
**(1)** Since $v \notin X \cup Y$, membership $v \in N_G[X]$ holds iff $v$ is adjacent to at least one vertex in $X$, and $v \in N_G[Y]$ holds iff $v$ is adjacent to at least one vertex in $Y$. Thus $E_v(X, Y)$ depends solely on the edge indicators for pairs in $\{\{v, w\} : w \in X \cup Y\}$. Because $v$ ranges over $V \setminus (X \cup Y)$, these pair sets are pairwise disjoint across distinct $v$, so the events $E_v(X, Y)$ are mutually independent.

**(2)** Set $S := X \cap Y$, $A := X \setminus Y$, $B := Y \setminus X$, with sizes $s := |S|$, $a := |A|$, $b := |B|$. Then $s + a = |X| \le \ell$, $s + b = |Y| \le \ell$, and $a + b \ge 1$ (as $X \ne Y$). By symmetry between $X$ and $Y$, assume $a \ge b \ge 0$, so $a \ge 1$ and $0 \le s \le \ell - 1$.

The event $E_v(X, Y)$ occurs if and only if $v$ has no neighbor in $S$ (probability $q^s$) and has a neighbor in *exactly one* of $A$ and $B$. Since $S, A, B$ are pairwise disjoint and do not contain $v$,
$$\mathbb{P}\bigl(E_v(X, Y)\bigr) = q^s \Bigl(q^b(1 - q^a) + q^a(1 - q^b)\Bigr) = q^s\bigl(q^a + q^b - 2 q^{a+b}\bigr).$$
(Note that this formula remains valid when $b = 0$, giving $q^s(1 - q^a)$, and even when $Y = \emptyset$, i.e., $s = b = 0, a \ge 1$.)

- **Case 1 ($b = 0$):** Here $1 \le a \le \ell$ and $s \le \ell - a$. Since $0 < q < 1$, we have $q^s \ge q^{\ell - a}$ and $q^{-a} \ge q^{-1}$, so
  $$\mathbb{P}\bigl(E_v(X, Y)\bigr) = q^s(1 - q^a) \ge q^{\ell - a}(1 - q^a) = q^\ell(q^{-a} - 1) \ge q^\ell(q^{-1} - 1) = q^{\ell - 1}(1 - q) = p q^{\ell - 1} = p_\ell.$$
  (Equality is attained when $s = \ell - 1$, $a = 1$, $b = 0$.)
- **Case 2 ($a \ge b \ge 1$):** Here $0 \le s \le \ell - 1$ and $L \le q^a \le q^b \le q$, where $L := q^{\ell - s} \in (0, q]$. Consider the function $h(x, y) := x + y - 2xy$ on the square $[L, q]^2$. Because $h$ is affine in $x$ for fixed $y$ and affine in $y$ for fixed $x$, it attains its minimum on $[L, q]^2$ at one of the four corners $(q, q)$, $(L, L)$, $(L, q)$, $(q, L)$. By symmetry, $h(L, q) = h(q, L)$. We check all three corner values multiplied by $q^s$, using $p = 1 - q$ and $2q = 2(1 - 1/\ell) \ge 1$ (since $\ell \ge 2$):
  1. At $(q, q)$: $q^s \cdot 2q(1 - q) = 2 p q^{s+1} \ge 2 p q^\ell = (2q) p q^{\ell - 1} \ge p_\ell$ (as $s \le \ell - 1$).
  2. At $(L, L)$: $q^s \cdot 2L(1 - L) = 2 q^\ell(1 - q^{\ell - s}) \ge 2 q^\ell(1 - q) = (2q) p q^{\ell - 1} \ge p_\ell$ (as $\ell - s \ge 1 \implies q^{\ell - s} \le q$).
  3. At $(L, q)$: if $s = \ell - 1$ then $L = q$, reducing to corner 1. If $s \le \ell - 2$, then $s + 1 \le \ell - 1$ so $q^{s+1} \ge q^{\ell - 1}$, and therefore
     $$q^s h(L, q) - p_\ell = q^s(q + q^{\ell - s} - 2 q^{\ell - s + 1}) - (1 - q) q^{\ell - 1} = (q^{s+1} - q^{\ell - 1}) + 2 q^\ell(1 - q) \ge 0.$$

Thus $\mathbb{P}(E_v(X, Y)) \ge p_\ell$ in all cases. $\blacksquare$

*(Remark: for any fixed $p \in (0, 1)$, the configuration $(s, a, b) = (\ell - 1, 1, 0)$ yields probability $p(1 - p)^{\ell - 1}$, which is uniquely maximized at $p = 1/\ell$.)*

---

## Lemma 2 (Self-Contained Lower-Tail Bound for Sums of Independent Bernoullis)

Let $Z_1, \dots, Z_m$ be independent Bernoulli random variables with $\pi_i := \mathbb{P}(Z_i = 1) \ge p_0$ for some $p_0 \in (0, 1]$, and let $W := \sum_{i=1}^m Z_i$. Then for every $\varepsilon \in (0, p_0)$ and every real $n \ge m$,
$$\mathbb{P}\bigl(W < (p_0 - \varepsilon) n\bigr) \le \exp\!\Bigl(-\frac{\varepsilon^2}{2 p_0} n + (n - m) p_0\Bigr).$$

*Proof.* Set $\lambda := \frac{\varepsilon}{p_0} > 0$. Notice $1 - e^{-\lambda} \in (0, 1)$. For each $i \in \{1, \dots, m\}$, using $\pi_i \ge p_0$ and $1 + x \le e^x$ gives
$$\mathbb{E}\bigl[e^{-\lambda Z_i}\bigr] = 1 - \pi_i(1 - e^{-\lambda}) \le 1 - p_0(1 - e^{-\lambda}) \le \exp\!\bigl(-p_0(1 - e^{-\lambda})\bigr).$$
By independence and Markov's inequality,
$$\mathbb{P}\bigl(W < (p_0 - \varepsilon) n\bigr) \le \mathbb{P}\bigl(e^{-\lambda W} \ge e^{-\lambda(p_0 - \varepsilon) n}\bigr) \le \exp\!\bigl(\lambda(p_0 - \varepsilon) n - m p_0(1 - e^{-\lambda})\bigr).$$
Writing $-m p_0(1 - e^{-\lambda}) = -n p_0(1 - e^{-\lambda}) + (n - m) p_0(1 - e^{-\lambda}) \le -n p_0(1 - e^{-\lambda}) + (n - m) p_0$, and using the elementary bound $e^{-\lambda} \le 1 - \lambda + \frac{\lambda^2}{2}$ for all $\lambda \ge 0$ (since $g(\lambda) := 1 - \lambda + \frac{\lambda^2}{2} - e^{-\lambda}$ satisfies $g(0) = g'(0) = 0$ and $g''(\lambda) = 1 - e^{-\lambda} \ge 0$), we get $1 - e^{-\lambda} \ge \lambda - \frac{\lambda^2}{2}$ and hence
$$\lambda(p_0 - \varepsilon) - p_0(1 - e^{-\lambda}) \le \lambda(p_0 - \varepsilon) - p_0\Bigl(\lambda - \frac{\lambda^2}{2}\Bigr) = -\lambda \varepsilon + \frac{p_0 \lambda^2}{2} = -\frac{\varepsilon^2}{2 p_0}.$$
Substituting back yields the claimed inequality. $\blacksquare$

---

## Proof of Theorem 1

Fix any integer $\ell \ge 2$ and any real $\varepsilon \in (0, p_\ell / 2)$. (Note $p_\ell \le p_2 = \frac{1}{4}$: by AM–GM or checking $(1 - \frac{1}{\ell})^{\ell - 1} < 1$, we have $p_\ell < \frac{1}{\ell} \le \frac{1}{3}$ for $\ell \ge 3$ and $p_2 = \frac{1}{4}$.)

### Step 1: Existence of $G \in \mathrm{Gr}(n, k(n), \ell)$ for all sufficiently large $n$

For any integer $n \ge \max\{2\ell + 1, \lceil 2/\varepsilon \rceil\}$, define
$$k(n) := \bigl\lceil (1 - p_\ell + \varepsilon) n \bigr\rceil + 1.$$
Check bounds on $k(n)$:
- $k(n) \ge (1 - p_\ell + \varepsilon) n + 1 \implies n - k(n) + 1 \le (p_\ell - \varepsilon) n$.
- $k(n) \le (1 - p_\ell + \varepsilon) n + 2 \le (1 - p_\ell + 2\varepsilon) n < n$ (since $n \ge 2/\varepsilon$ and $2\varepsilon < p_\ell$).

In particular, $1 \le k(n) < n$. Sample $G \sim G(n, 1/\ell)$ on $V = \{1, \dots, n\}$.

By Theorem 7 of Gravier–Janson–Laihonen–Ranto (*DMTCS* **16:1**, 2014, p. 75), $G \in \mathrm{Gr}(n, k(n), \ell)$ if and only if every pair of distinct subsets $X, Y \subseteq V$ with $|X|, |Y| \le \ell$ satisfies $|N_G[X] \triangle N_G[Y]| \ge n - k(n) + 1$.

Fix any such pair $(X, Y)$, and set $U := V \setminus (X \cup Y)$ and $m := |U| \ge n - 2\ell \ge 1$. Let $W := |U \cap (N_G[X] \triangle N_G[Y])| = \sum_{v \in U} \mathbf{1}_{E_v(X, Y)}$. Clearly $|N_G[X] \triangle N_G[Y]| \ge W$. By Lemma 1, the indicators are independent Bernoullis with success probabilities $\ge p_\ell$, so Lemma 2 (with $p_0 = p_\ell$ and $n - m \le 2\ell$) gives
$$\mathbb{P}\bigl(|N_G[X] \triangle N_G[Y]| < n - k(n) + 1\bigr) \le \mathbb{P}\bigl(W < (p_\ell - \varepsilon) n\bigr) \le \exp\!\Bigl(-\frac{\varepsilon^2}{2 p_\ell} n + 2\ell p_\ell\Bigr) \le e^{2\ell} \exp\!\Bigl(-\frac{\varepsilon^2}{2 p_\ell} n\Bigr).$$

The number of subsets of $V$ of size at most $\ell$ is $\sum_{j=0}^\ell \binom{n}{j} \le (\ell + 1) n^\ell$, so there are at most $(\ell + 1)^2 n^{2\ell}$ ordered pairs $(X, Y)$ of distinct subsets of size at most $\ell$. By the union bound,
$$\mathbb{P}\bigl(G \notin \mathrm{Gr}(n, k(n), \ell)\bigr) \le (\ell + 1)^2 e^{2\ell} n^{2\ell} \exp\!\Bigl(-\frac{\varepsilon^2}{2 p_\ell} n\Bigr).$$
Furthermore, for connectivity (optional strengthening): the probability that some pair of distinct vertices $u, v \in V$ has no common neighbor is at most $\binom{n}{2} (1 - p^2)^{n - 2} \le \frac{n^2}{2} e^{2/\ell^2} e^{-n / \ell^2} \le n^2 e^{-n / \ell^2}$ (since $\frac{1}{2} e^{2/\ell^2} \le \frac{1}{2} e^{1/2} < 1$ for $\ell \ge 2$), and by Lemma 2 applied to $\deg_G(u)$ (with $p_0 = 1/\ell$, $m = n - 1$), $\mathbb{P}(\delta(G) < (1/\ell - \varepsilon) n) \le n e^{1/\ell} e^{-\ell \varepsilon^2 n / 2}$.

Let $\alpha := \frac{\varepsilon^2}{2 p_\ell} > 0$. By the Taylor series of $e^{\alpha n}$, $e^{\alpha n} > \frac{(\alpha n)^{2\ell + 1}}{(2\ell + 1)!}$, so
$$(\ell + 1)^2 e^{2\ell} n^{2\ell} e^{-\alpha n} < \frac{(\ell + 1)^2 e^{2\ell} (2\ell + 1)!}{\alpha^{2\ell + 1} n} \le \frac{1}{2}$$
for all integers $n \ge n_1(\ell, \varepsilon) := \left\lceil \frac{2(\ell + 1)^2 e^{2\ell} (2\ell + 1)!}{\alpha^{2\ell + 1}} \right\rceil$. Similarly, the probability that $\operatorname{diam}(G) > 2$ or $\delta(G) < (1/\ell - \varepsilon) n$ is strictly less than $\frac{1}{2}$ for all $n \ge n_2(\ell, \varepsilon)$ (explicitly, $n^2 e^{-n/\ell^2} < \frac{1}{4}$ for $n \ge 4 \cdot 3! \ell^6 = 24 \ell^6$ via $e^{n/\ell^2} > \frac{(n/\ell^2)^3}{6}$, and $n e^{1/\ell} e^{-\ell \varepsilon^2 n / 2} < \frac{1}{4}$ for $n \ge \frac{4 e \cdot 2}{(\ell \varepsilon^2 / 2)^2} = \frac{32 e}{\ell^2 \varepsilon^4}$ via $e^x > \frac{x^2}{2}$).

Setting $n_0(\ell, \varepsilon) := \max\{2\ell + 1, \lceil 2/\varepsilon \rceil, n_1(\ell, \varepsilon), n_2(\ell, \varepsilon)\}$, for **every** integer $n \ge n_0(\ell, \varepsilon)$, the union bound gives failure probability $< \frac{1}{2} + \frac{1}{2} = 1$. Hence there exists a connected graph $G \in \mathrm{Gr}(n, k(n), \ell)$ (with $\operatorname{diam}(G) = 2$ and $\delta(G) \ge (1/\ell - \varepsilon) n$).

### Step 2: Passing to every sufficiently large integer $K$

Note that $\mathrm{Gr}(n, k, \ell)$ is monotone upward in $k$: if $G \in \mathrm{Gr}(n, k, \ell)$ and $k \le K \le n$, then every $K$-subset of $V$ contains a $k$-subset and is therefore $(1, \le \ell)$-identifying, so $G \in \mathrm{Gr}(n, K, \ell)$.

Now let $K$ be any integer large enough that
$$n := \left\lfloor \frac{K - 2}{1 - p_\ell + 2\varepsilon} \right\rfloor \ge n_0(\ell, \varepsilon).$$
(Since $1 - p_\ell + 2\varepsilon \in (0, 1)$, this holds for all $K \ge n_0(\ell, \varepsilon) + 3$.) Then:
1. $n \ge n_0(\ell, \varepsilon)$, so by Step 1 there exists a connected graph $G \in \mathrm{Gr}(n, k(n), \ell)$.
2. By definition of $n$, $(1 - p_\ell + 2\varepsilon) n \le K - 2 < K$, and from Step 1 we have $k(n) \le (1 - p_\ell + 2\varepsilon) n$, so $k(n) \le K$.
3. Also $n > \frac{K - 2}{1 - p_\ell + 2\varepsilon} - 1$. Since $1 - p_\ell + 2\varepsilon < 1$, let $\delta := p_\ell - 2\varepsilon > 0$. Then for all $K \ge \lceil 3/\delta \rceil$, we have $K - 2 > (1 - \delta)(K + 1)$, i.e., $\frac{K - 2}{1 - \delta} - 1 > K$, so $n \ge K$!

Thus $k(n) \le K \le n$, so by monotonicity $G \in \mathrm{Gr}(n, K, \ell)$, which witnesses
$$\Xi(K, \ell) \ge n > \frac{K - 2}{1 - p_\ell + 2\varepsilon} - 1.$$
Dividing by $K$ and taking $\liminf_{K \to \infty}$ yields
$$\liminf_{K \to \infty} \frac{\Xi(K, \ell)}{K} \ge \frac{1}{1 - p_\ell + 2\varepsilon}.$$
Since $\varepsilon \in (0, p_\ell / 2)$ was arbitrary, letting $\varepsilon \to 0^+$ gives
$$\liminf_{k \to \infty} \frac{\Xi(k, \ell)}{k} \ge \frac{1}{1 - p_\ell}.$$

### Step 3: Quantitative lower bounds

- For $\ell = 2$: $p_2 = \frac{1}{2}(1 - \frac{1}{2})^1 = \frac{1}{4}$, so $\frac{1}{1 - p_2} = \frac{4}{3}$. Combining with Corollary 34 of *DMTCS* **16:1** (2014, p. 85) gives $\frac{4}{3} \le \liminf_{k \to \infty} \Xi(k, 2)/k \le \limsup_{k \to \infty} \Xi(k, 2)/k \le 1 + \frac{1}{\sqrt{2}}$.
- For every integer $\ell \ge 2$: since $1 + x < e^x$ for all $x > 0$, we have
  $$\left(1 - \frac{1}{\ell}\right)^{\ell - 1} = \left(\frac{\ell}{\ell - 1}\right)^{-(\ell - 1)} = \left(1 + \frac{1}{\ell - 1}\right)^{-(\ell - 1)} > e^{-1}.$$
  Hence $p_\ell = \frac{1}{\ell}(1 - \frac{1}{\ell})^{\ell - 1} > \frac{1}{e\ell}$, and since $0 < p_\ell < 1$,
  $$\frac{1}{1 - p_\ell} = 1 + \frac{p_\ell}{1 - p_\ell} > 1 + p_\ell > 1 + \frac{1}{e\ell} > 1.$$

This completes the proof of Theorem 1. $\blacksquare$
