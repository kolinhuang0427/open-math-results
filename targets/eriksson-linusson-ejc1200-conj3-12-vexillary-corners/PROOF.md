# Proof of Eriksson–Linusson (1995), Conjecture 3.12

**Theorem.** *For every fixed integer $k \ge 2$, there exists a polynomial $Q_k(n) \in \mathbb{Q}[n]$ of exact degree $k - 2$, with strictly positive leading coefficient, such that*
$$[x^{n-k}] V_n(x) = Q_k(n) \qquad \text{for all integers } n \ge k.$$

Throughout, $[a, b] := \{t \in \mathbb{Z} : a \le t \le b\}$ (empty if $a > b$). A permutation $w \in S_n$ is identified with the $n \times n$ matrix having dots at $(r, w(r))$ for $r \in [1, n]$. We write $w^{-1}(c)$ for the unique row whose dot lies in column $c$.

## 1. Definitions and Basic Characterizations

A square $(r, c) \in [1, n]^2$ is *shaded* in $w$ if either $w(r) \le c$ (dot at or west of $(r, c)$ in row $r$) or $w^{-1}(c) \le r$ (dot at or north of $(r, c)$ in column $c$). The *diagram* $D(w)$ is the set of *white* (unshaded) squares:
$$(r, c) \in D(w) \iff w(r) > c \text{ and } w^{-1}(c) > r.$$
In particular, no square in row $n$ or column $n$ is white.

Fulton's *essential set* $\mathcal{E}(w)$ is the set of *white corners* of $D(w)$: squares $(r, c) \in D(w)$ such that both $(r + 1, c)$ and $(r, c + 1)$ are shaded. For any $(r, c) \in D(w)$, the dot in column $c$ lies strictly below row $r$, so $(r + 1, c)$ is shaded if and only if $w(r + 1) \le c$ (note that $w^{-1}(c) = r + 1$ implies $w(r + 1) = c \le c$). Symmetrically, $(r, c + 1)$ is shaded if and only if $w^{-1}(c + 1) \le r$. Hence:
$$(r, c) \in \mathcal{E}(w) \iff w(r) > c,\ \ w^{-1}(c) > r,\ \ w(r + 1) \le c,\ \ w^{-1}(c + 1) \le r. \tag{1}$$

We call two squares $(r, c), (r', c') \in [1, n]^2$ *comparable* (writing $(r, c) \prec (r', c')$) if $r < r'$ and $c < c'$, and *incomparable* if neither $(r, c) \prec (r', c')$ nor $(r', c') \prec (r, c)$.

The *northwest rank* and *southeast rank* of $(r, c) \in [1, n]^2$ are
$$r_w(r, c) := \#\{r' \in [1, r] : w(r') \le c\}, \qquad r_w^{\mathrm{se}}(r, c) := \#\{r' \in [r + 1, n] : w(r') > c\}.$$
Define
$$V_n(x) := \sum_{w \in \mathcal{V}_n} \sum_{c \in \mathcal{E}(w)} x^{r_w(c)}, \qquad V_n^{\mathrm{se}}(x) := \sum_{w \in \mathcal{V}_n} \sum_{c \in \mathcal{E}(w)} x^{r_w^{\mathrm{se}}(c)},$$
where $\mathcal{V}_n \subseteq S_n$ is the set of vexillary ($2143$-avoiding) permutations.

### Lemma 1 (Fulton's white-corner characterization)

*A permutation $w \in S_n$ is $2143$-avoiding if and only if $\mathcal{E}(w)$ contains no comparable pair $(i, j) \prec (i', j')$.*

*Proof.* (This is Fulton's characterization, cited on p. 15 of Eriksson–Linusson; we include a short proof for completeness.)

Suppose $(i, j), (i', j') \in \mathcal{E}(w)$ satisfy $i < i'$ and $j < j'$. By (1), $w(i + 1) \le j$ and $w^{-1}(j + 1) \le i$, while $w(i') > j'$ and $w^{-1}(j') > i'$. Set
$$a_1 := w^{-1}(j + 1), \quad a_2 := i + 1, \quad a_3 := i', \quad a_4 := w^{-1}(j').$$
Then $a_1 \le i < a_2 \le a_3 < a_4$. Equality $a_2 = a_3$ is impossible because it would give $w(i') = w(i + 1) \le j < j'$, contradicting $w(i') > j'$. Thus $a_1 < a_2 < a_3 < a_4$. For the values, $w(a_2) = w(i + 1) \le j < j + 1 = w(a_1)$ and $w(a_4) = j' < w(i') = w(a_3)$. Since $a_1 < a_4$, we have $j + 1 = w(a_1) \neq w(a_4) = j'$, and since $j < j'$ are integers, $j + 1 < j'$. Hence $w(a_2) < w(a_1) < w(a_4) < w(a_3)$, a $2143$-pattern.

Conversely, suppose $a_1 < a_2 < a_3 < a_4$ satisfy $w(a_2) < w(a_1) < w(a_4) < w(a_3)$. Then $(a_1, w(a_2)) \in D(w)$, because $w(a_1) > w(a_2)$ and $w^{-1}(w(a_2)) = a_2 > a_1$. Starting at $(a_1, w(a_2))$, repeatedly step east or south to a white square whenever possible. Because row $a_2$ is shaded in all columns $\ge w(a_2)$ and column $w(a_1)$ is shaded in all rows $\ge a_1$, the walk stays inside $[a_1, a_2 - 1] \times [w(a_2), w(a_1) - 1]$ and terminates at some $(i, j) \in \mathcal{E}(w)$ with $i \le a_2 - 1$ and $j \le w(a_1) - 1$. Similarly, $(a_3, w(a_4)) \in D(w)$, and a greedy east/south walk terminates at some $(i', j') \in \mathcal{E}(w)$ with $i' \ge a_3 > a_2 - 1 \ge i$ and $j' \ge w(a_4) > w(a_1) - 1 \ge j$. Thus $(i, j) \prec (i', j')$. $\square$

### Lemma 2 (Rotation reduction)

*For every $n \ge 1$, $V_n(x) = V_n^{\mathrm{se}}(x)$.*

*Proof.* (Lemma 3.11 of Eriksson–Linusson.) The $180^\circ$ rotation $(\mathrm{rt}\,w)(r) := n + 1 - w(n + 1 - r)$ is an involution on $S_n$. For any $(i, j) \in [1, n - 1]^2$, condition (1) holds for $(i, j)$ in $w$ if and only if it holds for $(n - i, n - j)$ in $\mathrm{rt}\,w$, because the four inequalities rewrite as $(\mathrm{rt}\,w)(n - i) > n - j$, $(\mathrm{rt}\,w)^{-1}(n - j) > n - i$, $(\mathrm{rt}\,w)(n - i + 1) \le n - j$, and $(\mathrm{rt}\,w)^{-1}(n - j + 1) \le n - i$. Thus $(i, j) \mapsto (n - i, n - j)$ is a bijection $\mathcal{E}(w) \to \mathcal{E}(\mathrm{rt}\,w)$. It reverses the relation $\prec$, so $\mathrm{rt}$ preserves $\mathcal{V}_n$ by Lemma 1. Finally, $r' \in [1, i]$ with $w(r') \le j$ corresponds bijectively via $r'' = n + 1 - r'$ to $r'' \in [n - i + 1, n]$ with $(\mathrm{rt}\,w)(r'') > n - j$, giving $r_w(i, j) = r_{\mathrm{rt}\,w}^{\mathrm{se}}(n - i, n - j)$. $\square$

## 2. Quadrant Structure and Core Compression

Fix an integer $k \ge 2$, let $n \ge k$, and set $m := n - k \ge 0$. By Lemma 2, $[x^{n-k}] V_n(x)$ counts the set $\mathcal{P}_{k, n}$ of pairs $(w, (i, j))$ with $w \in \mathcal{V}_n$, $(i, j) \in \mathcal{E}(w)$, and $r_w^{\mathrm{se}}(i, j) = m$.

### Lemma 3 (Quadrant counts and increasing southeast dots)

*For every $(w, (i, j)) \in \mathcal{P}_{k, n}$, let $d_{NW}, d_{NE}, d_{SW}, d_{SE}$ denote the numbers of dots of $w$ in*
$$NW := [1, i - 1] \times [1, j - 1], \quad NE := [1, i - 1] \times [j + 1, n],$$
$$SW := [i + 1, n] \times [1, j - 1], \quad SE := [i + 1, n] \times [j + 1, n],$$
*respectively. Then:*
1. $d_{SE} = m$, $d_{NW} + d_{NE} + d_{SW} = k - 2$, $i = 1 + d_{NW} + d_{NE}$, and $j = 1 + d_{NW} + d_{SW}$.
2. $1 \le i \le k - 1$ and $1 \le j \le k - 1$; setting $a := k - i$ and $b := k - j$, we have $a = d_{SW} + 1 \ge 1$ and $b = d_{NE} + 1 \ge 1$.
3. *The $m$ dots in $SE$ can be ordered as $(x_1, y_1), \dots, (x_m, y_m)$ with*
   $$i + 1 < x_1 < x_2 < \dots < x_m \le n \qquad \text{and} \qquad j + 1 < y_1 < y_2 < \dots < y_m \le n.$$

*Proof.* By (1), $w(i) > j$ and $w^{-1}(j) > i$, so row $i$ contains a unique dot in column $> j$, column $j$ contains a unique dot in row $> i$, and these two dots are distinct since $(i, j)$ is white. Every other dot lies in one of $NW, NE, SW, SE$. Thus
$$n = 2 + d_{NW} + d_{NE} + d_{SW} + d_{SE}.$$
Since $d_{SE} = r_w^{\mathrm{se}}(i, j) = m = n - k$, we obtain $d_{NW} + d_{NE} + d_{SW} = k - 2$. Counting dots in rows $[1, i - 1]$ yields $i - 1 = d_{NW} + d_{NE}$ (no dot lies in $([1, i - 1] \times \{j\})$ because $w^{-1}(j) > i$), and counting dots in columns $[1, j - 1]$ yields $j - 1 = d_{NW} + d_{SW}$. This proves (1). Since $d_{NW}, d_{NE}, d_{SW} \ge 0$, we get $1 \le i = 1 + d_{NW} + d_{NE} \le k - 1$, $1 \le j \le k - 1$, $a = k - i = 1 + d_{SW} \ge 1$, and $b = k - j = 1 + d_{NE} \ge 1$, proving (2).

For (3), order the $m$ dots of $SE$ by increasing row as $(x_1, y_1), \dots, (x_m, y_m)$ with $i + 1 \le x_1 < \dots < x_m \le n$. By (1), $w(i + 1) \le j$ and $w^{-1}(j + 1) \le i$, so no dot lies in $(\{i + 1\} \times [j + 1, n])$ or $([i + 1, n] \times \{j + 1\})$; hence $x_1 > i + 1$ and every $y_u > j + 1$. If $y_u > y_v$ for some $u < v$, then $x_u < x_v$ and $y_v < y_u$, so $(x_u, y_v) \in D(w)$ (since $w(x_u) = y_u > y_v$ and $w^{-1}(y_v) = x_v > x_u$). A greedy east/south walk from $(x_u, y_v)$ inside the finite matrix terminates at some $(i', j') \in \mathcal{E}(w)$ with $i' \ge x_u > i$ and $j' \ge y_v > j$, so $(i, j) \prec (i', j')$, contradicting Lemma 1. Hence $y_1 < y_2 < \dots < y_m$. $\square$

### Core set $\mathcal{K}_k$

Define $\mathcal{K}_k$ to be the finite set of triples $(\sigma, i, j)$ with $\sigma \in S_k$ and $i, j \in [1, k - 1]$ such that:
- (K1) $\sigma(i) > j$ and $\sigma^{-1}(j) > i$;
- (K2) $\sigma(r) \le j$ for all $r \in [i + 1, k]$ (equivalently, $\sigma^{-1}(c) \le i$ for all $c \in [j + 1, k]$);
- (K3) $\mathcal{E}(\sigma) \cap ([1, i - 1] \times [1, j - 1]) = \emptyset$.

(Notice that (K2) includes $\sigma(i + 1) \le j$ and $\sigma^{-1}(j + 1) \le i$, so (K1)–(K2) imply $(i, j) \in \mathcal{E}(\sigma)$.)

### Lemma 4 (Core compression bijection)

*For every $m \ge 0$ (with $n = k + m$), let $\mathcal{Q}_{k, n}$ be the set of all pairs $(w, (i, j))$ such that $w \in S_n$, $(i, j) \in \mathcal{E}(w)$, $r_w^{\mathrm{se}}(i, j) = m$, the dots of $w$ in $SE$ are increasing, and $\mathcal{E}(w) \cap NW = \emptyset$. (In particular, $\mathcal{P}_{k, n} \subseteq \mathcal{Q}_{k, n}$ by Lemmas 1 and 3.)*

*There is a bijection between $\mathcal{Q}_{k, n}$ and the set of tuples $(\sigma, i, j, \alpha, \beta)$ where $(\sigma, i, j) \in \mathcal{K}_k$, $\alpha = (\alpha_1, \dots, \alpha_{k-i}) \in \mathbb{Z}_{\ge 0}^{k-i}$, $\beta = (\beta_1, \dots, \beta_{k-j}) \in \mathbb{Z}_{\ge 0}^{k-j}$, and $\sum_{p=1}^{k-i} \alpha_p = \sum_{q=1}^{k-j} \beta_q = m$. Moreover, under this bijection, every square of $SE$ is shaded in $w$.*

*Proof.* Set $a := k - i$ and $b := k - j$.

*Forward map.* Given $(w, (i, j)) \in \mathcal{Q}_{k, n}$, write the $m$ dots in $SE$ as $(x_1, y_1), \dots, (x_m, y_m)$ with $i + 1 < x_1 < \dots < x_m \le n$ and $j + 1 < y_1 < \dots < y_m \le n$ (as in Lemma 3(3)). Let
$$R_{\mathrm{core}} := [1, n] \setminus \{x_1, \dots, x_m\}, \qquad C_{\mathrm{core}} := [1, n] \setminus \{y_1, \dots, y_m\},$$
both of size $k$, with $[1, i + 1] \subseteq R_{\mathrm{core}}$ and $[1, j + 1] \subseteq C_{\mathrm{core}}$. Let $\rho : [1, k] \to R_{\mathrm{core}}$ and $\gamma : [1, k] \to C_{\mathrm{core}}$ be the unique strictly increasing bijections; then $\rho(r) = r$ for $r \in [1, i + 1]$ and $\gamma(c) = c$ for $c \in [1, j + 1]$. Because $w$ maps $\{x_1, \dots, x_m\}$ bijectively to $\{y_1, \dots, y_m\}$, there is a unique $\sigma \in S_k$ satisfying $w(\rho(r)) = \gamma(\sigma(r))$ for all $r \in [1, k]$.

Set $r_p := \rho(i + p)$ for $p \in [0, a]$, $r_{a+1} := n + 1$, $c_q := \gamma(j + q)$ for $q \in [0, b]$, and $c_{b+1} := n + 1$. Define
$$\alpha_p := \#\big(\{x_1, \dots, x_m\} \cap (r_p, r_{p+1})\big) \quad (p \in [1, a]), \qquad \beta_q := \#\big(\{y_1, \dots, y_m\} \cap (c_q, c_{q+1})\big) \quad (q \in [1, b]).$$
Since $r_1 = i + 1 < x_1 < \dots < x_m < r_{a+1}$, the intervals $(r_p, r_{p+1})$ partition all $x_u$, so $\sum_{p=1}^a \alpha_p = m$; symmetrically $\sum_{q=1}^b \beta_q = m$.

*Inverse map.* Given $(\sigma, i, j) \in \mathcal{K}_k$ and $\alpha \in \mathbb{Z}_{\ge 0}^a$, $\beta \in \mathbb{Z}_{\ge 0}^b$ summing to $m$, define strictly increasing maps $\rho : [1, k] \to [1, n]$ and $\gamma : [1, k] \to [1, n]$ by
$$\rho(r) := r \ (r \le i), \qquad \rho(i + p) := i + p + \sum_{t=1}^{p-1} \alpha_t \ (p \in [1, a]),$$
$$\gamma(c) := c \ (c \le j), \qquad \gamma(j + q) := j + q + \sum_{t=1}^{q-1} \beta_t \ (q \in [1, b]).$$
Note that $\rho(i + 1) = i + 1$, $\rho(k) = k + (m - \alpha_a) = n - \alpha_a \le n$, and for each $p \in [1, a]$ the gap $(r_p, r_{p+1}) \cap \mathbb{Z}$ (with $r_p = \rho(i + p)$, $r_{a+1} = n + 1$) has exact size $\alpha_p$; analogously for $\gamma$ and $\beta$. Let $x_1 < \dots < x_m$ be the elements of $[1, n] \setminus \rho([1, k])$ and $y_1 < \dots < y_m$ the elements of $[1, n] \setminus \gamma([1, k])$. Define $w \in S_n$ by $w(\rho(r)) := \gamma(\sigma(r))$ for $r \in [1, k]$ and $w(x_u) := y_u$ for $u \in [1, m]$.

*Verification of conditions and mutual inverses.* Clearly the two constructions are mutual inverses once we verify that $(\sigma, i, j) \in \mathcal{K}_k$ corresponds exactly to the defining conditions of $\mathcal{Q}_{k, n}$:
- Since $\rho(t) = t$ for $t \le i + 1$ and $\gamma(s) = s$ for $s \le j + 1$, we have $w(i) > j \iff \sigma(i) > j$, $w^{-1}(j) > i \iff \sigma^{-1}(j) > i$, $w(i + 1) \le j \iff \sigma(i + 1) \le j$, and $w^{-1}(j + 1) \le i \iff \sigma^{-1}(j + 1) \le i$.
- For any $r \in [i + 1, k]$, $w(\rho(r)) = \gamma(\sigma(r)) \le j \iff \sigma(r) \le j$. Hence $w$ has no core dots in $SE$ if and only if (K2) holds, in which case the dots of $w$ in $SE$ are precisely the increasing pairs $\{(x_1, y_1), \dots, (x_m, y_m)\}$ and $r_w^{\mathrm{se}}(i, j) = m$.
- For any $(r, c) \in [1, i - 1] \times [1, j - 1]$, we have $r, r + 1 \le i$ and $c, c + 1 \le j$, so the four inequalities of (1) in $w$ are identical to those in $\sigma$. Thus $\mathcal{E}(w) \cap NW = \mathcal{E}(\sigma) \cap NW$, so $\mathcal{E}(w) \cap NW = \emptyset \iff$ (K3).

Finally, let $(x, y) \in SE = [i + 1, n] \times [j + 1, n]$ be arbitrary. If $x = \rho(r)$ for some $r \in [i + 1, k]$, then by (K2), $w(x) = \gamma(\sigma(r)) = \sigma(r) \le j < y$, so $(x, y)$ is shaded. If $y = \gamma(c)$ for some $c \in [j + 1, k]$, then by (K2), $w^{-1}(y) = \rho(\sigma^{-1}(c)) = \sigma^{-1}(c) \le i < x$, so $(x, y)$ is shaded. Otherwise $(x, y) = (x_u, y_v)$ for some $u, v \in [1, m]$: if $u \le v$ then $w(x_u) = y_u \le y_v = y$, and if $u > v$ then $w^{-1}(y_v) = x_v < x_u = x$; in both cases $(x, y)$ is shaded. Thus $\mathcal{E}(w) \cap SE = \emptyset$. $\square$

## 3. Exact Decoupling and Three-Type Classification

For any $(w, (i, j)) \in \mathcal{Q}_{k, n}$, partition $[1, n]^2$ into the five disjoint regions
$$NW, \qquad SE, \qquad \{(i, j)\}, \qquad Z_N := ([1, i - 1] \times [j, n]) \cup (\{i\} \times [j + 1, n]), \qquad Z_W := ([i, n] \times [1, j - 1]) \cup ([i + 1, n] \times \{j\}).$$
Since $\mathcal{E}(w) \cap NW = \emptyset$ and $\mathcal{E}(w) \cap SE = \emptyset$ by Lemma 4, every white corner of $w$ lies in $\{(i, j)\} \cup Z_N \cup Z_W$. Moreover:
- $(i, j)$ is incomparable with every $(r, c) \in Z_N$ (since $r \le i$ and $c \ge j$) and with every $(r, c) \in Z_W$ (since $r \ge i$ and $c \le j$);
- every $(r_1, c_1) \in Z_N$ is incomparable with every $(r_2, c_2) \in Z_W$ (since $r_1 \le i \le r_2$ and $c_1 \ge j \ge c_2$).

By Lemma 1, it follows that $(w, (i, j)) \in \mathcal{P}_{k, n}$ if and only if
$$\text{$\mathcal{E}(w) \cap Z_N$ has no comparable pair} \qquad \text{and} \qquad \text{$\mathcal{E}(w) \cap Z_W$ has no comparable pair.} \tag{2}$$

### Lemma 5 (Three-type classification of $\mathcal{E}(w) \cap Z_N$)

*For any $(\sigma, i, j) \in \mathcal{K}_k$ and any subset $S_B \subseteq [1, k - j]$ (where $b := k - j$), define the finite set $\mathcal{C}_N(\sigma, i, j, S_B) \subseteq [1, i] \times [0, 2b - 1]$ as the union of:*
- **Type 0 ($t = 0$):** *$(r, 0)$ with $r \in [1, i - 1]$ such that $\sigma(r) > j$, $\sigma(r + 1) \le j$, and $\sigma^{-1}(j + 1) \le r$.*
- **Type 1 ($t = 2q$ for $q \in [1, b - 1] \setminus S_B$):** *$(r, 2q)$ with $r \in [1, i - 1]$ such that $\sigma(r) > j + q$, $\sigma^{-1}(j + q) > r$, $\sigma(r + 1) \le j + q$, and $\sigma^{-1}(j + q + 1) \le r$.*
- **Type 2 ($t = 2q + 1$ for $q \in [1, b - 1] \cap S_B$):** *$(r, 2q + 1)$ with $r \in [1, i]$ such that $\sigma(r) \ge j + q + 1$, $\sigma(r + 1) \le j + q$, and $\sigma^{-1}(j + q + 1) \le r$.*

*Let $Z_N(\sigma, i, j, S_B) \in \{0, 1\}$ equal $1$ if $\mathcal{C}_N(\sigma, i, j, S_B)$ contains no comparable pair and $0$ otherwise. Then:*
1. *For any $(w, (i, j)) \in \mathcal{Q}_{k, n}$ corresponding to $(\sigma, i, j, \alpha, \beta)$ under Lemma 4, letting $S_B := \{q \in [1, b] : \beta_q > 0\}$, the set $\mathcal{E}(w) \cap Z_N$ has no comparable pair if and only if $Z_N(\sigma, i, j, S_B) = 1$.*
2. *For any $(w, (i, j)) \in \mathcal{Q}_{k, n}$ corresponding to $(\sigma, i, j, \alpha, \beta)$, letting $S_A := \{p \in [1, k - i] : \alpha_p > 0\}$, the set $\mathcal{E}(w) \cap Z_W$ has no comparable pair if and only if $Z_W(\sigma, i, j, S_A) := Z_N(\sigma^{-1}, j, i, S_A) = 1$.*
3. *For every $T \subseteq [1, b - 1]$, $Z_N(\sigma, i, j, T \cup \{b\}) = Z_N(\sigma, i, j, T)$; symmetrically, for every $T \subseteq [1, k - i - 1]$, $Z_W(\sigma, i, j, T \cup \{k - i\}) = Z_W(\sigma, i, j, T)$.*

*Proof.* Keep the notation $c_q = \gamma(j + q)$ ($q \in [0, b]$), $c_{b+1} = n + 1$, and let $G_q := (c_q, c_{q+1}) \cap \mathbb{Z}$ for $q \in [1, b]$. Then $|G_q| = \beta_q$, so $G_q \neq \emptyset \iff q \in S_B$. The column set $[j, n]$ of $Z_N$ decomposes disjointly as $\{c_0\} \sqcup \bigsqcup_{q=1}^b \{c_q\} \sqcup \bigsqcup_{q=1}^b G_q$.

For every $r \in [1, i]$, we have $r, r + 1 \le i + 1$, so $\rho(r) = r$, $\rho(r + 1) = r + 1$, and hence $w(r) = \gamma(\sigma(r)) \in C_{\mathrm{core}}$ and $w(r + 1) = \gamma(\sigma(r + 1)) \in C_{\mathrm{core}}$. In particular, $w(r) \le \gamma(k) = c_b$ for all $r \in [1, i]$. Moreover, for $q \in [1, b]$:
- by (K2), $\sigma^{-1}(j + q) \le i$, so $w^{-1}(c_q) = \rho(\sigma^{-1}(j + q)) = \sigma^{-1}(j + q)$;
- every $c \in G_q$ lies in $\{y_1, \dots, y_m\}$, so $w^{-1}(c) \in \{x_1, \dots, x_m\}$ and hence $w^{-1}(c) > i + 1 > r$;
- for every $c \in G_q$ and $s \in [1, i + 1]$, since $w(s) \in C_{\mathrm{core}}$, we have $w(s) > c \iff w(s) \ge c_{q+1} \iff \sigma(s) \ge j + q + 1$ (false if $q = b$) and $w(s) \le c \iff w(s) \le c_q \iff \sigma(s) \le j + q$.

We now evaluate condition (1) on each column class of $Z_N$:
- **Column $c = c_0 = j$ ($r \in [1, i - 1]$):** Here $c_0 + 1 = j + 1 = c_1$. Since $\sigma^{-1}(j) > i > r$, we have $w^{-1}(j) = \rho(\sigma^{-1}(j)) > r$ automatically. The remaining three inequalities of (1) are $\sigma(r) > j$, $\sigma(r + 1) \le j$, and $\sigma^{-1}(j + 1) \le r$, matching **Type 0**.
- **Column $c = c_q$, $q \in [1, b]$ ($r \in [1, i]$):**
  - If $q = b$, then $w(r) \le c_b$, so $(r, c_b)$ is shaded.
  - If $r = i$, then $w^{-1}(c_q) = \sigma^{-1}(j + q) \le i = r$, so $(i, c_q)$ is shaded.
  - If $q \in [1, b - 1] \cap S_B$, then $c_q + 1 \in G_q$, so $w^{-1}(c_q + 1) > r$, violating the fourth inequality of (1).
  - If $q \in [1, b - 1] \setminus S_B$ and $r \in [1, i - 1]$, then $G_q = \emptyset$, so $c_q + 1 = c_{q+1}$, and (1) becomes $\sigma(r) > j + q$, $\sigma^{-1}(j + q) > r$, $\sigma(r + 1) \le j + q$, and $\sigma^{-1}(j + q + 1) \le r$, matching **Type 1**.
- **Column $c \in G_q$, $q \in [1, b] \cap S_B$ ($r \in [1, i]$):**
  - If $q = b$, then $w(r) \le c_b < c$, so $(r, c)$ is shaded.
  - If $q \in [1, b - 1]$ and $c < c_{q+1} - 1$, then $c + 1 \in G_q$, so $w^{-1}(c + 1) > r$, violating the fourth inequality of (1).
  - If $q \in [1, b - 1]$ and $c = c_{q+1} - 1$, then $c + 1 = c_{q+1}$ and $w^{-1}(c) > r$ holds automatically; the remaining three inequalities of (1) are $\sigma(r) \ge j + q + 1$, $\sigma(r + 1) \le j + q$, and $\sigma^{-1}(j + q + 1) \le r$, matching **Type 2**.

For each $q \in [1, b - 1]$, at most one of Type 1 ($q \notin S_B$) and Type 2 ($q \in S_B$) occurs. Set $u_0 := c_0$, and for $q \in [1, b - 1]$ set $u_q := c_q$ (code $t_q := 2q$) if $q \notin S_B$ and $u_q := c_{q+1} - 1$ (code $t_q := 2q + 1$) if $q \in S_B$ (with $t_0 := 0$). Because $G_q \neq \emptyset$ implies $c_q < c_{q+1} - 1$, we have $u_0 < u_1 < \dots < u_{b-1}$ and $t_0 < t_1 < \dots < t_{b-1}$. Thus $(r, u_q) \mapsto (r, t_q)$ is a bijection from $\mathcal{E}(w) \cap Z_N$ onto $\mathcal{C}_N(\sigma, i, j, S_B)$ that strictly preserves both row and column order, proving (1).

For (2), matrix transposition $w \mapsto w^{-1}$ maps $(i, j) \in \mathcal{E}(w)$ to $(j, i) \in \mathcal{E}(w^{-1})$, maps $\mathcal{E}(w) \cap Z_W$ bijectively and order-preservingly onto $\mathcal{E}(w^{-1}) \cap Z_N(w^{-1}, j, i)$, swaps $(\sigma, i, j) \leftrightarrow (\sigma^{-1}, j, i)$, and swaps $\alpha \leftrightarrow \beta$ (hence $S_A \leftrightarrow S_B$). Applying (1) to $(w^{-1}, (j, i))$ proves (2).

Part (3) is immediate because the index $b$ never appears in Type 0, Type 1, or Type 2, so $\mathcal{C}_N(\sigma, i, j, T \cup \{b\}) = \mathcal{C}_N(\sigma, i, j, T)$ for every $T \subseteq [1, b - 1]$ (and symmetrically for $k - i$ in $Z_W$). $\square$

## 4. Exact Polynomial Formula, Boundary Case $n = k$, and Exact Degree

For each fixed integer $k \ge 2$, define the polynomial $Q_k(n) \in \mathbb{Q}[n]$ by
$$Q_k(n) := \sum_{(\sigma, i, j) \in \mathcal{K}_k} \left( \sum_{\substack{\emptyset \neq S_A \subseteq [1, k - i] \\ Z_W(\sigma, i, j, S_A) = 1}} \binom{n - k - 1}{|S_A| - 1} \right) \left( \sum_{\substack{\emptyset \neq S_B \subseteq [1, k - j] \\ Z_N(\sigma, i, j, S_B) = 1}} \binom{n - k - 1}{|S_B| - 1} \right), \tag{3}$$
where for any integer $r \ge 0$, $\binom{X}{r} := \frac{X(X - 1)\cdots(X - r + 1)}{r!} \in \mathbb{Q}[X]$ (with $\binom{X}{0} := 1$).

### Proof of the Theorem

**Case $n \ge k + 1$ ($m = n - k \ge 1$).** By Lemma 2, Lemma 4, (2), and Lemma 5,
$$[x^{n-k}] V_n(x) = |\mathcal{P}_{k, n}| = \sum_{(\sigma, i, j) \in \mathcal{K}_k} \left(\sum_{\substack{\alpha \in \mathbb{Z}_{\ge 0}^{k-i},\ \sum \alpha_p = m \\ Z_W(\sigma, i, j, \operatorname{supp}(\alpha)) = 1}} 1\right) \left(\sum_{\substack{\beta \in \mathbb{Z}_{\ge 0}^{k-j},\ \sum \beta_q = m \\ Z_N(\sigma, i, j, \operatorname{supp}(\beta)) = 1}} 1\right).$$
Since $m \ge 1$, the support $S_A = \operatorname{supp}(\alpha)$ is a nonempty subset of $[1, k - i]$. For any fixed nonempty subset $S_A$ of size $s := |S_A| \ge 1$, the tuples $\alpha \in \mathbb{Z}_{\ge 0}^{k-i}$ with $\operatorname{supp}(\alpha) = S_A$ and $\sum \alpha_p = m$ are precisely the compositions of $m$ into $s$ positive integer parts; by stars-and-bars there are $\binom{m - 1}{s - 1}$ such compositions (note that if $1 \le m < s$, both the count and the polynomial $\binom{m - 1}{s - 1}$ equal $0$). Applying the same count to $\beta$ and substituting $m = n - k$ gives $[x^{n-k}] V_n(x) = Q_k(n)$ for every $n \ge k + 1$.

**Case $n = k$ ($m = 0$).** When $m = 0$, the unique tuples $\alpha = 0$ and $\beta = 0$ have empty supports $S_A = S_B = \emptyset$, so by Lemma 2, Lemma 4, (2), and Lemma 5,
$$[x^0] V_k(x) = \sum_{(\sigma, i, j) \in \mathcal{K}_k} Z_W(\sigma, i, j, \emptyset)\, Z_N(\sigma, i, j, \emptyset).$$
On the other hand, for every integer $s \ge 1$, $\binom{-1}{s - 1} = \frac{(-1)(-2)\cdots(-(s - 1))}{(s - 1)!} = (-1)^{s - 1}$. Let $b := k - j \ge 1$. Partitioning the nonempty subsets $S_B \subseteq [1, b]$ into $\{b\}$ and pairs $\{T, T \cup \{b\}\}$ with $\emptyset \neq T \subseteq [1, b - 1]$ (an empty collection if $b = 1$), Lemma 5(3) yields
$$\sum_{\emptyset \neq S_B \subseteq [1, b]} (-1)^{|S_B| - 1}\, Z_N(\sigma, i, j, S_B) = Z_N(\sigma, i, j, \{b\}) + \sum_{\emptyset \neq T \subseteq [1, b - 1]} (-1)^{|T| - 1}\big(Z_N(\sigma, i, j, T) - Z_N(\sigma, i, j, T \cup \{b\})\big) = Z_N(\sigma, i, j, \emptyset).$$
Symmetrically, the first inner sum in (3) at $n = k$ equals $Z_W(\sigma, i, j, \emptyset)$. Thus $Q_k(k) = [x^0] V_k(x)$ as well.

**Exact degree $k - 2$.** Consider any term in the expanded sum (3), indexed by $(\sigma, i, j) \in \mathcal{K}_k$ and nonempty $S_A \subseteq [1, k - i]$, $S_B \subseteq [1, k - j]$. Applying the quadrant dot-counting identities of Lemma 3(1) to $(\sigma, i, j)$ (with $m = d_{SE} = 0$, noting that those identities use only $(i, j) \in \mathcal{E}(\sigma)$ and not vexillarity) gives $i + j = (1 + d_{NW} + d_{NE}) + (1 + d_{NW} + d_{SW}) = k + d_{NW} \ge k$. Therefore, the degree of $\binom{n - k - 1}{|S_A| - 1}\binom{n - k - 1}{|S_B| - 1}$ is
$$(|S_A| - 1) + (|S_B| - 1) \le (k - i - 1) + (k - j - 1) = 2k - 2 - (i + j) = k - 2 - d_{NW} \le k - 2.$$
Hence $\deg Q_k \le k - 2$.

Moreover, every summand $\binom{n - k - 1}{s - 1}\binom{n - k - 1}{t - 1}$ has strictly positive leading coefficient $\frac{1}{(s - 1)!(t - 1)!} > 0$, so terms of degree $k - 2$ cannot cancel. It remains to exhibit a single valid tuple achieving degree $k - 2$: take
$$\sigma := (2, 3, \dots, k, 1) \in S_k, \qquad (i, j) := (k - 1, 1), \qquad S_A := \{1\}, \qquad S_B := [1, k - 1].$$
We check every condition:
- $\sigma(i) = \sigma(k - 1) = k > 1 = j$ and $\sigma^{-1}(j) = \sigma^{-1}(1) = k > k - 1 = i$, giving (K1).
- The only row in $[i + 1, k]$ is $r = k$, where $\sigma(k) = 1 \le 1 = j$, giving (K2).
- The box $[1, i - 1] \times [1, j - 1] = [1, k - 2] \times \emptyset$ is empty, giving (K3). Thus $(\sigma, i, j) \in \mathcal{K}_k$.
- For $Z_N(\sigma, k - 1, 1, [1, k - 1])$, since $b = k - 1$ and $S_B = [1, b]$, Type 1 is empty. In Type 0 ($r \in [1, k - 2]$), $\sigma(r + 1) = r + 2 > 1 = j$, so Type 0 is empty. In Type 2 ($q \in [1, k - 2]$, $r \in [1, k - 1]$), $\sigma(r) \ge 2 + q$ requires $r + 1 \ge q + 2$, i.e., $r \ge q + 1$; for $r \le k - 2$, $\sigma(r + 1) \le 1 + q$ requires $r + 2 \le q + 1$, i.e., $r \le q - 1$, a contradiction. Thus every element of $\mathcal{C}_N(\sigma, k - 1, 1, [1, k - 1])$ lies in row $r = k - 1$, so no two are comparable and $Z_N = 1$.
- For $Z_W(\sigma, k - 1, 1, \{1\}) = Z_N(\sigma^{-1}, 1, k - 1, \{1\})$, we have $i' = 1$ (so Types 0 and 1 are empty) and $b' = k - (k - 1) = 1$ (so Type 2 ranges over $q \in [1, 0] = \emptyset$). Thus $\mathcal{C}_N(\sigma^{-1}, 1, k - 1, \{1\}) = \emptyset$ and $Z_W = 1$.

This tuple contributes $\binom{n - k - 1}{0}\binom{n - k - 1}{k - 2} = \binom{n - k - 1}{k - 2}$, which has degree $k - 2$ and leading coefficient $\frac{1}{(k - 2)!} > 0$. Therefore $[n^{k-2}] Q_k(n) \ge \frac{1}{(k - 2)!} > 0$, so $Q_k(n)$ has exact degree $k - 2$. $\square$

## 5. Worked Cases and Explicit Polynomials for $k = 2, \dots, 6$

### Case $k = 2$
The only triple in $\mathcal{K}_2$ is $\sigma = (2, 1)$, $(i, j) = (1, 1)$, with $a = b = 1$ and $S_A = S_B = \{1\}$. Both $\mathcal{C}_N$ sets are empty, giving
$$Q_2(n) = \binom{n - 3}{0}\binom{n - 3}{0} = 1.$$

### Case $k = 3$
The triples in $\mathcal{K}_3$ satisfy $d_{NW} + d_{NE} + d_{SW} = 1$:
- $(i, j) = (2, 2)$: unique $\sigma = (1, 3, 2)$, with $a = b = 1$, $S_A = S_B = \{1\}$, and empty Type 0 sets (since $\sigma(1) = 1 \not> 2$). Contribution: $1$.
- $(i, j) = (2, 1)$: $\sigma \in \{(2, 3, 1), (3, 2, 1)\}$, with $a = 1$, $b = 2$. In both cases $S_A = \{1\}$ has empty $\mathcal{C}_N$, and for each of $S_B \in \{\{1\}, \{2\}, \{1, 2\}\}$ the set $\mathcal{C}_N$ contains at most one element: for $(2, 3, 1)$ it is empty for $S_B = \{2\}$ and $\{(2, 3)\}$ for $1 \in S_B$; for $(3, 2, 1)$ it is $\{(1, 2)\}$ for $S_B = \{2\}$ (Type 1, $q = 1, r = 1$) and $\{(1, 3)\}$ for $1 \in S_B$ (Type 2, $q = 1, r = 1$). Each $\sigma$ contributes $1 \cdot \big(\binom{n-4}{0} + \binom{n-4}{0} + \binom{n-4}{1}\big) = n - 2$, giving $2n - 4$.
- $(i, j) = (1, 2)$: by transposition symmetry, also $2n - 4$.

Summing gives $Q_3(n) = 1 + (2n - 4) + (2n - 4) = 4n - 7$.

### Explicit polynomials for $k = 2, \dots, 6$

Evaluating (3) directly (verified in exact integer arithmetic by [verify.py](verify.py)) yields:

| $k$ | $|\mathcal{K}_k|$ | Exact polynomial $Q_k(n)$ |
|---:|---:|---|
| $2$ | $1$ | $1$ |
| $3$ | $5$ | $4n - 7$ |
| $4$ | $25$ | $9n^2 - 41n + 45$ |
| $5$ | $137$ | $\frac{44}{3}n^3 - 124n^2 + \frac{1027}{3}n - 312$ |
| $6$ | $833$ | $\frac{229}{12}n^4 - \frac{515}{2}n^3 + \frac{15473}{12}n^2 - 2862n + 2390$ |

(At $n = k$, evaluating $Q_k(k)$ gives $1, 5, 25, 133, 749 = [x^0] V_k(x)$, matching Table 5 of the paper; starting at $k = 5$, some triples in $\mathcal{K}_k$ violate $Z_N(\emptyset) = 1$ or $Z_W(\emptyset) = 1$, accounting for $137 - 133 = 4$ and $833 - 749 = 84$.)
