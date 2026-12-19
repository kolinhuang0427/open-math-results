# Proof: Solutions to Open Questions 2 and 3 of Bollig (`ECCC TR14-167`, p. 14)

## Preliminaries (matching `TR14-167` §2)

Let $f : \{0, 1\}^n \to \{0, 1\}$ be a Boolean function on variables $X_n = \{x_1, \dots, x_n\}$, and let $\pi = (v_1, \dots, v_n)$ be a variable ordering (a permutation of $X_n$). For each level $p \in \{1, \dots, n\}$, let
$$\mathcal{S}_{\pi, p}(f) \;:=\; \bigl\{ f|_{v_1 = a_1, \dots, v_{p-1} = a_{p-1}} : (a_1, \dots, a_{p-1}) \in \{0, 1\}^{p-1} \bigr\}$$
be the set of distinct subfunctions of $f$ obtained by fixing the first $p - 1$ variables in $\pi$ (for $p = 1$, $\mathcal{S}_{\pi, 1}(f) = \{f\}$). Let $\mathcal{S}_{\pi, p}^{\mathrm{nc}}(f) := \mathcal{S}_{\pi, p}(f) \setminus \{\mathbf{0}, \mathbf{1}\}$ be the subset of non-constant subfunctions, and let $\mathcal{S}_{\pi, p}^{\mathrm{ess}}(f) := \{ g \in \mathcal{S}_{\pi, p}(f) : g|_{v_p = 0} \ne g|_{v_p = 1} \}$ be the subset of subfunctions depending essentially on $v_p$.

By the canonical characterizations recalled in `TR14-167` §2 (Definition 3):
- **Reduced $\pi$-OBDD internal node count:** $\pi\text{-OBDD}(f) = \sum_{p=1}^n \bigl|\mathcal{S}_{\pi, p}^{\mathrm{ess}}(f)\bigr|$. (Adding the $2$ sinks adds $+2$ whenever $f$ is non-constant.)
- **Quasi-reduced (complete) $\pi$-OBDD internal node count:** $\pi\text{-QOBDD}(f) = \sum_{p=1}^n \bigl|\mathcal{S}_{\pi, p}(f)\bigr|$ (counting all nodes at every level, including constant subfunctions $\mathbf{0}, \mathbf{1}$ if reachable), or $\pi\text{-QOBDD}_{\mathrm{nc}}(f) = \sum_{p=1}^n \bigl|\mathcal{S}_{\pi, p}^{\mathrm{nc}}(f)\bigr|$ (excluding constant internal nodes). Adding the $2$ sinks adds $+2$.
- **$\pi$-OBDD width:** $\pi\text{-OBDD}_w(f) = \max_{1 \le p \le n} \bigl|\mathcal{S}_{\pi, p}(f)\bigr|$ (or with $\mathcal{S}_{\pi, p}^{\mathrm{nc}}(f)$; our proofs handle both conventions simultaneously).
- $\mathrm{QOBDD}(f) := \min_\pi \pi\text{-QOBDD}(f)$ and $\mathrm{OBDD}_w(f) := \min_\pi \pi\text{-OBDD}_w(f)$.

*(Note that for every non-constant $f$ and every pair of orderings $\pi_1, \pi_2$, since $\pi_1\text{-QOBDD}(f) \le n \cdot \pi_1\text{-OBDD}(f) + 2n$ and $\pi_2\text{-OBDD}(f) \le \pi_2\text{-QOBDD}(f)$ [and every node in a complete OBDD at level $p$ represents a function reached from the root, so $\pi_1\text{-OBDD}_w(f) \le \pi_1\text{-OBDD}(f) + 2$], the ratio $\pi_1\text{-QOBDD}(f) / \pi_2\text{-QOBDD}(f)$ is at most $O(n)$ whenever $\pi_1\text{-OBDD}(f) = \Theta(\pi_2\text{-OBDD}(f))$.)*

---

## Theorem 1 (Answer to Open Question 2: `NO`, sharp $\Theta(n)$ separation)

*For every integer $m \ge 1$, let $n := 3m + 1$ and define $f_m : \{0, 1\}^n \to \{0, 1\}$ on variables $s$, $X = (x_1, \dots, x_m)$, $Y = (y_1, \dots, y_m)$, $Z = (z_1, \dots, z_m)$ by*
$$f_m(s, X, Y, Z) \;:=\; \bigl(\neg s \land \mathrm{EQ}_m(X, Y)\bigr) \;\lor\; \bigl(s \land \mathrm{AND}_m(Z)\bigr),$$
*where $\mathrm{EQ}_m(X, Y) := \bigwedge_{i=1}^m (x_i = y_i)$ and $\mathrm{AND}_m(Z) := \bigwedge_{j=1}^m z_j$. Then:*
1. *$f_m$ depends essentially on all $n = 3m + 1$ variables.*
2. *For $\pi_1 := (s, x_1, \dots, x_m, z_1, \dots, z_m, y_1, \dots, y_m)$ and $\pi_2 := (s, x_1, \dots, x_m, y_1, \dots, y_m, z_1, \dots, z_m)$:*
   - *$\pi_1\text{-OBDD}(f_m) = \pi_2\text{-OBDD}(f_m) = 3 \cdot 2^m + m - 2$ (exact equality; $+2$ with sinks).*
   - *$\pi_1\text{-QOBDD}(f_m) = (m + 3) 2^m + 5m - 3$ and $\pi_2\text{-QOBDD}(f_m) = 3 \cdot 2^m + 6m - 3$ (excluding sinks, including constant internal nodes).*
   - *$\pi_1\text{-QOBDD}_{\mathrm{nc}}(f_m) = (m + 3) 2^m + 2m - 2$ and $\pi_2\text{-QOBDD}_{\mathrm{nc}}(f_m) = 3 \cdot 2^m + 3m - 2$ (excluding both constant internal nodes and sinks).*
   *Hence, under either convention (and with or without sinks), $\pi_1\text{-OBDD}(f_m) = \pi_2\text{-OBDD}(f_m)$ while*
   $$\frac{\pi_1\text{-QOBDD}(f_m)}{\pi_2\text{-QOBDD}(f_m)} \;=\; \frac{m}{3} + \Theta(1) \;=\; \Theta(n).$$

### Proof of Theorem 1

**(1) Essentiality.**
- $s$: setting $X = Y = 0^m$ and $Z = 0^m$ gives $f_m(0, \cdot) = 1 \ne 0 = f_m(1, \cdot)$.
- $x_i$ (resp. $y_i$): setting $s = 0$ and $X = Y = 0^m$, flipping $x_i$ (resp. $y_i$) changes $f_m$ from $1$ to $0$.
- $z_j$: setting $s = 1$ and $Z = 1^m$, flipping $z_j$ changes $f_m$ from $1$ to $0$.

**(2) Subfunction counts by level.**
Note that at level $1$, $\mathcal{S}_{\pi_1, 1}(f_m) = \mathcal{S}_{\pi_2, 1}(f_m) = \{f_m\}$, which depends essentially on $s$ (so level $1$ contributes $1$ to every count). For every level $p \ge 2$, the variable $s$ has already been fixed, so $\mathcal{S}_{\pi, p}(f_m) = \mathcal{S}^{(0)}_{\pi, p} \cup \mathcal{S}^{(1)}_{\pi, p}$ is the union of subfunctions reachable from $s = 0$ (which equal subfunctions of $\mathrm{EQ}_m(X, Y)$) and from $s = 1$ (which equal subfunctions of $\mathrm{AND}_m(Z)$).

Every non-constant function in $\mathcal{S}^{(0)}_{\pi, p}$ depends essentially on at least one variable in $X \cup Y$ (and no variable in $Z$), whereas every non-constant function in $\mathcal{S}^{(1)}_{\pi, p}$ depends essentially on at least one variable in $Z$ (and no variable in $X \cup Y$). Thus their non-constant parts are always disjoint!
As for constant functions:
- $\mathbf{1}$ is reachable from $s = 0$ only after all of $X \cup Y$ are fixed (on $X = Y$), and from $s = 1$ only after all of $Z$ are fixed (on $Z = 1^m$).
- $\mathbf{0}$ is reachable from $s = 0$ only after at least one $y_i$ (or $x_i, y_i$ pair) is fixed, and from $s = 1$ as soon as any $z_j$ is set to $0$.

We now compute the exact count of each block for $\pi_1$ and $\pi_2$:

**Ordering $\pi_1 = (s,\; x_1, \dots, x_m,\; z_1, \dots, z_m,\; y_1, \dots, y_m)$:**
- *Level $p = 1$ ($s$):* $\{f_m\}$: $1$ total, $1$ non-const, $1$ ess.
- *Levels $x_k$ ($k = 1, \dots, m$, after fixing $x_1, \dots, x_{k-1}$):*
  - From $s = 0$: $2^{k-1}$ distinct functions $g_a(x_k..x_m, Y) = \bigwedge_{i=1}^{k-1}(a_i = y_i) \land \bigwedge_{i=k}^m (x_i = y_i)$ ($a \in \{0,1\}^{k-1}$). All are non-constant and depend essentially on $x_k$.
  - From $s = 1$: only $\{\mathrm{AND}_m(Z)\}$ (1 non-const function, does not depend on $x_k$).
  - Totals summed over $k = 1, \dots, m$: total $= \sum_{k=1}^m (2^{k-1} + 1) = (2^m - 1) + m$; non-const $= (2^m - 1) + m$; ess $= 2^m - 1$.
- *Levels $z_k$ ($k = 1, \dots, m$, after fixing $X$ and $z_1, \dots, z_{k-1}$):*
  - From $s = 0$: $2^m$ distinct functions $h_a(Y) = \bigwedge_{i=1}^m (a_i = y_i)$ ($a \in \{0, 1\}^m$). All $2^m$ are non-constant, and none depends on $z_k$.
  - From $s = 1$: if $z_1 = \dots = z_{k-1} = 1$, we get $\bigwedge_{j=k}^m z_j$ (non-constant, depends essentially on $z_k$); if $k \ge 2$ and some $z_j = 0$, we get $\mathbf{0}$ (constant, not ess).
  - Totals summed over $k = 1, \dots, m$: total $= m \cdot 2^m + m + (m - 1) = m \cdot 2^m + 2m - 1$; non-const $= m \cdot 2^m + m$; ess $= m$.
- *Levels $y_k$ ($k = 1, \dots, m$, after fixing $X, Z, y_1, \dots, y_{k-1}$):*
  - From $s = 0$: the $2^{m-k+1}$ distinct non-constant functions $\bigwedge_{i=k}^m (a_i = y_i)$ ($a_k, \dots, a_m \in \{0, 1\}$), all depending essentially on $y_k$, **plus** $\mathbf{0}$ (for all $k \ge 2$, since some $y_j \ne a_j$ occurs).
  - From $s = 1$: $\{\mathbf{0}, \mathbf{1}\}$ (both constants; $\mathbf{0}$ already coincides with $\mathbf{0}$ from $s = 0$ for $k \ge 2$).
  - Totals summed over $k = 1, \dots, m$: total $= \sum_{k=1}^m (2^{m-k+1} + 2) = (2^{m+1} - 2) + 2m$; non-const $= 2^{m+1} - 2$; ess $= 2^{m+1} - 2$.

Summing all levels for $\pi_1$:
- $\pi_1\text{-OBDD}(f_m) = 1 + (2^m - 1) + m + (2^{m+1} - 2) = 3 \cdot 2^m + m - 2$.
- $\pi_1\text{-QOBDD}_{\mathrm{nc}}(f_m) = 1 + (2^m - 1 + m) + (m \cdot 2^m + m) + (2^{m+1} - 2) = (m + 3) 2^m + 2m - 2$.
- $\pi_1\text{-QOBDD}(f_m) = 1 + (2^m - 1 + m) + (m \cdot 2^m + 2m - 1) + (2^{m+1} - 2 + 2m) = (m + 3) 2^m + 5m - 3$.

**Ordering $\pi_2 = (s,\; x_1, \dots, x_m,\; y_1, \dots, y_m,\; z_1, \dots, z_m)$:**
- *Level $p = 1$ ($s$):* $1$ total, $1$ non-const, $1$ ess.
- *Levels $x_k$ ($k = 1, \dots, m$):* identical to $\pi_1$: total $= 2^m - 1 + m$; non-const $= 2^m - 1 + m$; ess $= 2^m - 1$.
- *Levels $y_k$ ($k = 1, \dots, m$, after fixing $X$ and $y_1, \dots, y_{k-1}$):*
  - From $s = 0$: $2^{m-k+1}$ distinct non-constant functions $\bigwedge_{i=k}^m (a_i = y_i)$ (all ess on $y_k$), plus $\mathbf{0}$ for $k \ge 2$.
  - From $s = 1$: $\{\mathrm{AND}_m(Z)\}$ (1 non-constant function, not ess on $y_k$).
  - Totals summed over $k = 1, \dots, m$: total $= (2^{m+1} - 2) + (m - 1) + m = 2^{m+1} + 2m - 3$; non-const $= (2^{m+1} - 2) + m$; ess $= 2^{m+1} - 2$.
- *Levels $z_k$ ($k = 1, \dots, m$, after fixing $X, Y, z_1, \dots, z_{k-1}$):*
  - From $s = 0$: $\{\mathbf{0}, \mathbf{1}\}$ (both constants).
  - From $s = 1$: $\bigwedge_{j=k}^m z_j$ (non-constant, ess on $z_k$), plus $\mathbf{0}$ (already counted from $s = 0$).
  - Totals summed over $k = 1, \dots, m$: total $= 3m$; non-const $= m$; ess $= m$.

Summing all levels for $\pi_2$:
- $\pi_2\text{-OBDD}(f_m) = 1 + (2^m - 1) + (2^{m+1} - 2) + m = 3 \cdot 2^m + m - 2 = \pi_1\text{-OBDD}(f_m)$.
- $\pi_2\text{-QOBDD}_{\mathrm{nc}}(f_m) = 1 + (2^m - 1 + m) + (2^{m+1} - 2 + m) + m = 3 \cdot 2^m + 3m - 2$.
- $\pi_2\text{-QOBDD}(f_m) = 1 + (2^m - 1 + m) + (2^{m+1} + 2m - 3) + 3m = 3 \cdot 2^m + 6m - 3$.

In both conventions (and with or without $+2$ sinks), $\pi_1\text{-OBDD}(f_m) = \pi_2\text{-OBDD}(f_m) = 3 \cdot 2^m + m - 2$ while
$$\lim_{m \to \infty} \frac{\pi_1\text{-QOBDD}(f_m)}{m \cdot \pi_2\text{-QOBDD}(f_m)} \;=\; \lim_{m \to \infty} \frac{\pi_1\text{-QOBDD}_{\mathrm{nc}}(f_m)}{m \cdot \pi_2\text{-QOBDD}_{\mathrm{nc}}(f_m)} \;=\; \frac{1}{3} \;=\; \Theta(1),$$
so $\pi_1\text{-QOBDD}(f_m) / \pi_2\text{-QOBDD}(f_m) = \Theta(m) = \Theta(n)$. $\blacksquare$

---

## Theorem 2 (Answer to Open Question 3: `YES`, $\mathrm{QOBDD}(f_n) / \mathrm{OBDD}_w(f_n) \le 32 = O(1) = o(n)$ for every $n \ge 6$)

*For every integer $n \ge 6$, there exists a Boolean function $f_n : \{0, 1\}^n \to \{0, 1\}$ depending essentially on all $n$ variables such that, under every standard convention (with or without constant internal nodes, and with or without the $2$ sinks),*
$$\frac{\mathrm{QOBDD}(f_n)}{\mathrm{OBDD}_w(f_n)} \;\le\; 32 \;=\; O(1) \;=\; o(n).$$
*(In fact, when constant internal nodes are included in $\mathrm{OBDD}_w(f_n)$, the ratio is at most $16$.)*

### Proof of Theorem 2

Fix any integer $n \ge 6$. Since the intervals $[2^t + t,\, 2^{t+1} + t]$ for $t = 2, 3, \dots$ partition $\{6, 7, 8, \dots\}$ (check: $t=2$ gives $[6, 10]$, $t=3$ gives $[11, 19]$, and $(2^{t+1} + t) + 1 = 2^{t+1} + (t + 1)$), there exist unique integers $t \ge 2$ and $s \in \{0, 1, \dots, 2^t\}$ such that
$$n \;=\; 2^t + t + s.$$

Define the critical level $p^* \in \{1, \dots, n\}$, the number of remaining variables $k := n - p^* + 1$, the prefix count $M := 2^{p^* - 1}$, and the total number of Boolean functions on $k$ variables $B := 2^{2^k}$ by:
- **Case 1 ($s = 0$, so $n = 2^t + t$):** set $p^* := n - t + 1 = 2^t + 1$, $k := t$, so $M = 2^{2^t} = B$.
- **Case 2 ($1 \le s \le 2^t$, so $n = 2^t + t + s$):** set $p^* := n - t = 2^t + s$, $k := t + 1$, so $M = 2^{2^t + s - 1}$ and $B = 2^{2^{t+1}}$. Notice that since $1 \le s \le 2^t$,
  $$2^{2^t} \;\le\; M \;\le\; 2^{2^t + 2^t - 1} \;=\; \frac{B}{2}.$$

In **both** cases, we have:
1. $M \ge 2^{2^t} \ge 16$ (since $t \ge 2$),
2. $M \le B$ (with $B = M$ in Case 1 and $B \ge 2M$ in Case 2), and
3. $2^{2^{k - 1}} \le M$ (in Case 1, $2^{2^{t-1}} < 2^{2^t} = M$; in Case 2, $2^{2^t} \le M$).

**Step 1: Universal upper bound on $\pi\text{-QOBDD}(f)$ for every $f$ and every $\pi \in S_n$.**
For every level $p \in \{1, \dots, n\}$, each subfunction in $\mathcal{S}_{\pi, p}(f)$ is determined by one of $2^{p-1}$ prefixes and is a Boolean function on $n - p + 1$ variables, so $|\mathcal{S}_{\pi, p}(f)| \le \min(2^{p-1}, 2^{2^{n-p+1}})$ (this includes constant subfunctions $\mathbf{0}, \mathbf{1}$ as well!). Splitting the sum at $p^*$:
- $\sum_{p=1}^{p^*} 2^{p-1} = 2^{p^*} - 1 = 2M - 1$.
- For $p = p^* + 1, \dots, n$, set $j := n - p + 1 \in \{1, \dots, k - 1\}$. Note that for all $1 \le j \le k - 1$, $2^{k-1} - 2^j \ge k - 1 - j$ (since $2^{k-1} - 2^j = 2^j(2^{k-1-j} - 1) \ge 2^{k-1-j} - 1 \ge k - 1 - j$), so
  $$\sum_{j=1}^{k-1} 2^{2^j} \;\le\; 2^{2^{k-1}} \sum_{i=0}^{k-2} 2^{-i} \;<\; 2 \cdot 2^{2^{k-1}} \;\le\; 2M.$$

Therefore, for **every** $f : \{0, 1\}^n \to \{0, 1\}$ and **every** $\pi \in S_n$,
$$\pi\text{-QOBDD}(f) \;\le\; (2M - 1) + (2M - 1) \;=\; 4M - 2,$$
and even counting the $2$ sinks, $\pi\text{-QOBDD}(f) + 2 \le 4M$! (A fortiori, $\mathrm{QOBDD}_{\mathrm{nc}}(f) \le \mathrm{QOBDD}(f) \le 4M - 2$.)

**Step 2: Probabilistic lower bound on $\mathrm{OBDD}_w(f)$ over all $n!$ orderings.**
Choose $f : \{0, 1\}^n \to \{0, 1\}$ uniformly at random (i.e., each of the $2^n$ truth-table entries is an independent fair coin flip). Fix any ordering $\pi \in S_n$. At level $p^*$, the $M = 2^{p^* - 1}$ prefixes partition $\{0, 1\}^n$ into $M$ disjoint subcubes of dimension $k$, so the $M$ subfunctions $g_1, \dots, g_M \in \mathcal{F}_k := \{0, 1\}^{\{0,1\}^k}$ ($|\mathcal{F}_k| = B$) are **i.i.d. uniform** on $\mathcal{F}_k$.

Let $r := \lfloor M / 4 \rfloor = M / 4$ (an exact integer since $M \ge 16$ is a power of $2$). If $|\mathcal{S}_{\pi, p^*}(f)| \le r$, then all $M$ values $g_1, \dots, g_M$ fall into some subset $T \subseteq \mathcal{F}_k$ of size $r$. By a union bound over all $\binom{B}{r}$ subsets $T$:
$$\Pr\bigl[|\mathcal{S}_{\pi, p^*}(f)| \le M / 4\bigr] \;\le\; \binom{B}{r} \left(\frac{r}{B}\right)^M.$$
We bound the right-hand side by $2^{-M}$ using only the elementary inequality $\binom{B}{r} \le (e B / r)^r$ (since $r! \ge (r/e)^r$ from $e^r = \sum_{j \ge 0} r^j/j! \ge r^r/r!$):
$$\binom{B}{r} \left(\frac{r}{B}\right)^M \;\le\; e^r \left(\frac{r}{B}\right)^{M - r} \;=\; e^{M/4} \left(\frac{M}{4B}\right)^{3M/4} \;\le\; \left(\frac{e}{4^3}\right)^{M/4} \;<\; \left(\frac{4}{64}\right)^{M/4} \;=\; \left(\frac{1}{16}\right)^{M/4} \;=\; 2^{-M},$$
where we used $M \le B$ and $e < 4$!

*(Remark: This bound works simultaneously for both Case 1 [$B = M$] and Case 2 [$B \ge 2M$], in a single line!)*

Also, for each variable $x_i \in X_n$, the event that $x_i$ is inessential ($f|_{x_i = 0} = f|_{x_i = 1}$) has probability $2^{-2^{n-1}}$. By the union bound over all $n!$ orderings $\pi \in S_n$ and all $n$ variables $x_i$:
$$\Pr\bigl[(\exists\, \pi \in S_n,\; |\mathcal{S}_{\pi, p^*}(f)| \le M/4) \;\lor\; (\exists\, i \in [n],\; x_i \text{ inessential})\bigr] \;\le\; n! \cdot 2^{-M} + n \cdot 2^{-2^{n-1}}.$$

We verify $n! \cdot 2^{-M} + n \cdot 2^{-2^{n-1}} < 1$ for every $n \ge 6$:
- For **$t = 2$ ($6 \le n \le 10$):** exact integer check in `verify.py`:
  - $n = 6$ ($M = 16$): $6! / 2^{16} = 720 / 65536 < 1/2$;
  - $n = 7$ ($M = 16$): $7! / 2^{16} = 5040 / 65536 < 1/2$;
  - $n = 8$ ($M = 32$): $8! / 2^{32} < 1/2$;
  - $n = 9$ ($M = 64$): $9! / 2^{64} < 1/2$;
  - $n = 10$ ($M = 128$): $10! / 2^{128} < 1/2$.
  And for all $n \ge 6$, $n \cdot 2^{-2^{n-1}} \le 6 \cdot 2^{-32} < 1/2$.
- For **$t \ge 3$ ($n = 2^t + t + s$, $0 \le s \le 2^t$):** we have $n \le 2^{t+1} + t < 2^{t+2}$, so $n! < n^n < 2^{(t+2) 2^{t+2}}$, whereas $M \ge 2^{2^t}$. We claim $(t + 2) 2^{t+2} \le 2^{2^t} - 1$ for all $t \ge 3$:
  - Base $t = 3$: $5 \cdot 32 = 160 \le 255 = 2^8 - 1$. **True!**
  - Step $t \to t + 1$ ($t \ge 3$): $(t + 3) 2^{t+3} = 2 \cdot \frac{t+3}{t+2} \cdot (t+2) 2^{t+2} \le 3 \cdot (2^{2^t} - 1) < (2^{2^t})^2 - 1 = 2^{2^{t+1}} - 1$ (since $2^{2^t} \ge 256 > 3$). **True!**
  Thus $n! \cdot 2^{-M} \le 2^{-1} = \frac{1}{2}$ for all $t \ge 3$, and $n \cdot 2^{-2^{n-1}} < 2^n \cdot 2^{-2^{n-1}} < \frac{1}{2}$ (since $2^{n-1} > n + 1$ for all $n \ge 6$).

Therefore $n! \cdot 2^{-M} + n \cdot 2^{-2^{n-1}} < 1$ for **every** $n \ge 6$! Hence there exists $f_n : \{0, 1\}^n \to \{0, 1\}$ depending essentially on all $n$ variables such that for every $\pi \in S_n$,
$$\bigl|\mathcal{S}_{\pi, p^*}(f_n)\bigr| \;>\; \frac{M}{4}, \qquad \text{and hence} \qquad \bigl|\mathcal{S}_{\pi, p^*}^{\mathrm{nc}}(f_n)\bigr| \;\ge\; \frac{M}{4} - 2 \;\ge\; \frac{M}{8}$$
(using $M \ge 16 \implies M/4 - 2 \ge M/8$). Combining with Step 1 yields (even counting the $2$ sinks, and whether or not constant internal nodes are counted):
$$\frac{\mathrm{QOBDD}(f_n)}{\mathrm{OBDD}_w(f_n)} \;\le\; \frac{4M}{M/8} \;=\; 32 \;<\; 33 \;=\; O(1) \;=\; o(n).$$
*(And if constant internal nodes are included in $\mathrm{OBDD}_w(f_n)$, the ratio is even at most $\frac{4M}{M/4} = 16$!)* $\blacksquare$
