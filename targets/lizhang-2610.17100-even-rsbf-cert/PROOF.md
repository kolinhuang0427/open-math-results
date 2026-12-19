# Exact Global Certificate Complexity of Consecutive Even-Degree Monomial Rotation Symmetric Boolean Functions

## Theorem

Let $d = 2k \ge 4$ be an even integer, put $m := d + 2$, and let $n = qm + \rho$ with integers $0 \le \rho < m$ and $q \ge \max\{2, k - 1\}$. Define the consecutive degree-$d$ monomial rotation symmetric Boolean function $F_{d,n} : \{0, 1\}^n \to \{0, 1\}$ by
$$F_{d,n}(x) := \bigoplus_{i \in \mathbb{Z}_n} \prod_{j=0}^{d-1} x_{i+j},$$
with all indices interpreted modulo $n$. Then
$$C(F_{d,n}) = bs(F_{d,n}) = n - \min\left\{\left\lceil\frac{\rho}{2}\right\rceil,\; d + 2 - \rho\right\}.$$

This answers affirmatively the principal open question of Li and Zhang (`arXiv:2610.17100v2`, §Further Questions), establishing $C(F_{d,n}) = bs(F_{d,n})$ throughout the exact range $q \ge \max\{2, d/2 - 1\}$ of their block-sensitivity theorem (Theorem `thm:complete-even-bs`). For completeness, the proof below is entirely self-contained and proves both the upper bound $C(F_{d,n}) \le n - \mu$ and the matching lower bound $C(F_{d,n}) \ge bs(F_{d,n}) \ge n - \mu$, where
$$\mu := \min\left\{\left\lceil\frac{\rho}{2}\right\rceil,\; d + 2 - \rho\right\}.$$

---

## Preliminaries and Notation

For an input $x \in \{0, 1\}^n$, a *certificate* of size $n - |T|$ at $x$ is specified by fixing all coordinates in $\mathbb{Z}_n \setminus T$ to their values in $x$ such that $F_{d,n}(y) = F_{d,n}(x)$ for every $y \in \{0, 1\}^n$ agreeing with $x$ on $\mathbb{Z}_n \setminus T$. We call such a subset $T \subseteq \mathbb{Z}_n$ *jointly free* at $x$. Thus $C(F_{d,n}) \le n - \mu$ holds if and only if every $x \in \{0, 1\}^n$ admits a jointly free set $T$ of size at least $\mu$.

We write $Z_y := \{i \in \mathbb{Z}_n : y_i = 0\}$ for the zero set of $y \in \{0, 1\}^n$, and $1^n, 0^n$ for the all-one and all-zero strings.

Notice first that
$$2\mu \le d \qquad\text{for all even } d \ge 4 \text{ and all } 0 \le \rho < d + 2. \tag{1}$$
Indeed, if $\rho \le d$ then $\mu \le \lceil \rho/2 \rceil \le d/2$, while if $\rho = d + 1$ then $\mu \le d + 2 - \rho = 1 \le d/2$ since $d \ge 4$.

---

## Lemma 1 (Parity master formula)

Let $d \ge 2$ be even and let $n \ge d$. For any $y \in \{0, 1\}^n$:
- if $Z_y = \emptyset$ (i.e., $y = 1^n$), define the collection $\mathcal{I}(y) := \emptyset$;
- if $Z_y \neq \emptyset$, let $\mathcal{I}(y)$ be the multiset of $|Z_y|$ (possibly empty) maximal cyclic intervals of ones separating consecutive elements of $Z_y$ in cyclic order on $\mathbb{Z}_n$ (so two cyclically adjacent zeros bound an empty interval of length $0$).

Then
$$F_{d,n}(y) \;\equiv\; n + \sum_{\substack{I \in \mathcal{I}(y) \\ 0 \le |I| \le d - 2}} (|I| + 1) \pmod 2. \tag{2}$$

**Proof.**
If $y = 1^n$, then all $n$ cyclic length-$d$ windows evaluate to $1$, so $F_{d,n}(1^n) \equiv n \pmod 2$, matching (2).

If $Z_y \neq \emptyset$, then every cyclic length-$d$ window of $y$ that evaluates to $1$ lies completely within a unique interval $I \in \mathcal{I}(y)$ (it cannot contain any element of $Z_y$). The intervals partition $\mathbb{Z}_n \setminus Z_y$, so $\sum_{I \in \mathcal{I}(y)} (|I| + 1) = |\mathbb{Z}_n \setminus Z_y| + |Z_y| = n$. An interval $I$ contains $\max(0, |I| - d + 1)$ length-$d$ windows. When $|I| \ge d - 1$, since $d$ is even we have
$$\max(0, |I| - d + 1) = |I| - d + 1 \equiv |I| + 1 \pmod 2$$
(including $|I| = d - 1$, where both sides equal $0 \equiv d \pmod 2$). When $0 \le |I| \le d - 2$, we have $\max(0, |I| - d + 1) = 0$. Therefore
$$F_{d,n}(y) \equiv \sum_{\substack{I \in \mathcal{I}(y) \\ |I| \ge d - 1}} (|I| + 1) = n - \sum_{\substack{I \in \mathcal{I}(y) \\ 0 \le |I| \le d - 2}} (|I| + 1) \equiv n + \sum_{\substack{I \in \mathcal{I}(y) \\ 0 \le |I| \le d - 2}} (|I| + 1) \pmod 2. \qquad \square$$

---

## Lemma 2 (Local invariance of short bounded segments)

Let $d \ge 2$ be even and let $n \ge d$. Suppose $y \in \{0, 1\}^n$ has two distinct zeros $u, v \in Z_y$ bounding a cyclic open interval $J = (u, v)$ of length $|J| \le d - 1$. Then the contribution to the sum in (2) of all intervals $I \in \mathcal{I}(y)$ contained in $J$ equals $|J| + 1 \pmod 2$, independent of the bits of $y$ inside $J$.

**Proof.**
Write $Z_y \cap J$ in cyclic order from $u$ to $v$ as $w_1, \dots, w_s$ ($s \ge 0$), and put $w_0 := u, w_{s+1} := v$. The intervals of $\mathcal{I}(y)$ contained in $J$ are the $s + 1$ open intervals $I_r = (w_r, w_{r+1})$ for $0 \le r \le s$, and $\sum_{r=0}^s (|I_r| + 1) = |J| + 1$.
- If every $I_r$ has $|I_r| \le d - 2$, then all $s + 1$ intervals appear in the sum of (2), contributing $\sum_{r=0}^s (|I_r| + 1) = |J| + 1 \pmod 2$.
- Otherwise some $I_r$ has $|I_r| \ge d - 1$. Since $|I_r| \le |J| \le d - 1$, this forces $s = 0$ and $|I_0| = |J| = d - 1$. Then $I_0$ is omitted from the sum of (2), contributing $0 \equiv d = |J| + 1 \pmod 2$ because $d$ is even. $\square$

---

## Proof of the Theorem

### Part 1: Upper bound $C(F_{d,n}) \le n - \mu$

If $\rho = 0$, then $\mu = 0$ and $C(F_{d,n}) \le n = n - \mu$ is trivial. Assume henceforth that $1 \le \rho \le d + 1$, so $\mu \ge 1$. Fix an arbitrary input $x \in \{0, 1\}^n$; we construct a jointly free subset $T \subseteq \mathbb{Z}_n$ at $x$ with $|T| \ge \mu$.

Call a maximal cyclic run of ones in $x$ a *long run* if its length is at least $d$, and let $r$ be the number of long runs in $x$.

#### Case 0: $x$ is constant ($0^n$ or $1^n$).

- If $x = 0^n$, set $T := \{0, 2, 4, \dots, 2\mu - 2\}$. By (1), $2\mu - 2 \le d - 2 < n - 1$, so $|T| = \mu$ and no two elements of $T$ are cyclically adjacent. Every $y$ agreeing with $0^n$ outside $T$ has all maximal one-runs of length at most $1 < d$, so $F_{d,n}(y) = 0$.
- If $x = 1^n$, set $T := \{1, 3, \dots, 2\mu - 1\}$. By (1), $2\mu - 1 \le d - 1 < n$, so $|T| = \mu$. Let $y$ agree with $1^n$ outside $T$. If $Z_y = \emptyset$, Lemma 1 gives $F_{d,n}(y) \equiv n \pmod 2$. If $Z_y \neq \emptyset$, let $j_1 := \min Z_y$ and $j_R := \max Z_y$ (in $\{1, 3, \dots, 2\mu - 1\}$; both are odd). Every interval $I \in \mathcal{I}(y)$ between consecutive zeros inside $[j_1, j_R]$ has length at most $j_R - j_1 - 1 \le d - 3 < d - 2$, so by Lemma 2 (applied to $u = j_1, v = j_R$ if $j_1 < j_R$; empty if $j_1 = j_R$) their combined contribution to (2) is $(j_R - j_1) \equiv 0 \pmod 2$. The single wrap-around interval from $j_R$ to $j_1$ has length $n - 1 - (j_R - j_1) \ge n - (d - 1) \ge (2d + 4) - (d - 1) = d + 5 > d - 2$, so it does not appear in (2). Thus $F_{d,n}(y) \equiv n \pmod 2$.

#### Case 1: $x$ is nonconstant and has no long runs ($r = 0$).

Note that $F_{d,n}(x) = 0$. Let $u := |\{i \in \mathbb{Z}_n : x_i = 1\}| \ge 1$.
- If $u \ge \mu$, let $T$ be any $\mu$ coordinates with $x_i = 1$. Any $y$ agreeing with $x$ outside $T$ satisfies $y \le x$ coordinatewise, so it contains no length-$d$ all-one window and $F_{d,n}(y) = 0$.
- If $1 \le u \le \mu - 1$, the $u$ ones partition the $n - u$ zeros into $c$ ($1 \le c \le u$) maximal cyclic zero-runs of lengths $g_1, \dots, g_c \ge 1$ with $\sum_{i=1}^c g_i = n - u$. From each zero-run of length $g_i \ge 3$, fix both boundary zeros at $0$ and select $\lceil (g_i - 2)/2 \rceil$ pairwise non-adjacent interior zeros; let $T$ be the union of all selected zeros. For any $y$ agreeing with $x$ outside $T$, every coordinate in $T$ set to $1$ is cyclically flanked on both sides by fixed zeros, so every maximal one-run of $y$ either has length $1 < d$ or equals a maximal one-run of $x$ (length $< d$). Hence $F_{d,n}(y) = 0$. Moreover, since $\lceil (g_i - 2)/2 \rceil \ge (g_i - 2)/2$ for every $g_i \ge 1$,
  $$|T| \ge \sum_{i=1}^c \frac{g_i - 2}{2} = \frac{n - u - 2c}{2} \ge \frac{n - 3u}{2} \ge \frac{n - 3(\mu - 1)}{2}.$$
  Because $q \ge 2$, we have $n = q(d + 2) + \rho \ge 2(d + 2) + \rho$. We verify $n \ge 5\mu - 3$ in both regimes:
  - if $\mu = \lceil \rho/2 \rceil \le d + 2 - \rho$, then $d + 2 \ge \mu + \rho$ and $\rho \ge 2\mu - 1$, so $n \ge 2(\mu + \rho) + \rho = 2\mu + 3\rho \ge 8\mu - 3 \ge 5\mu - 3$;
  - if $\mu = d + 2 - \rho < \lceil \rho/2 \rceil$, then $d + 2 = \mu + \rho$ and $\lceil \rho/2 \rceil \ge \mu + 1$, whence $\rho \ge 2\mu + 1$ and $n \ge 2\mu + 3\rho \ge 8\mu + 3 > 5\mu - 3$.
  Therefore $|T| \ge \frac{(5\mu - 3) - 3(\mu - 1)}{2} = \mu$.

#### Decomposition for $x$ nonconstant with $r \ge 1$ long runs

Label the $r$ long runs in cyclic order as $R_1, \dots, R_r$, with lengths $|R_i| = d + a_i$ ($a_i \ge 0$). Between $R_i$ and $R_{i+1}$ (indices mod $r$; if $r = 1$, the complement $\mathbb{Z}_n \setminus R_1$) lies a nonempty cyclic interval $U_i$ that begins and ends with a $0$ and contains no one-run of length $\ge d$. Call $U_i$ a *plain gap* if it contains only zeros (length $g_i := |U_i| \ge 1$), and a *cluster* if it contains at least one $1$ (length $|U_i| = e_i + 2$ with $e_i \ge 1$, since its first and last coordinates are distinct zeros). Define
$$A := \sum_{i=1}^r a_i, \qquad E := \sum_{U_i \text{ cluster}} e_i, \qquad P := \sum_{U_i \text{ plain gap}} \max(g_i - 2, 0), \qquad N_1 := \#\{U_i : U_i \text{ plain gap of length } 1\}.$$
Because $|R_i| = d + a_i$, $|U_i| = 2 + e_i$ for each cluster, and $|U_i| = 2 + \max(g_i - 2, 0) - \mathbf{1}[g_i = 1]$ for each plain gap, summing over all $i = 1, \dots, r$ yields the exact length identity
$$n = r(d + 2) + A + E + P - N_1. \tag{3}$$

#### Case 2: $r \ge q + 1$.

Note $r \ge q + 1 \ge 3$. By (3) and $A, E, P \ge 0$,
$$N_1 = r(d + 2) - n + A + E + P \ge (q + 1)(d + 2) - \bigl(q(d + 2) + \rho\bigr) = d + 2 - \rho \ge \mu.$$
Let $T$ be the set of all $N_1$ coordinates forming plain length-$1$ gaps. For any $y$ agreeing with $x$ outside $T$, every long run $R_i$ consists entirely of ones in $y$ (as $T \cap R_i = \emptyset$), so every interval $I \in \mathcal{I}(y)$ either lies strictly inside some cluster/plain gap of length $\ge 2$ (where $y$ agrees identically with $x$) or contains at least one entire long run $R_i$ (hence has length $\ge d > d - 2$ and is omitted from (2)). If $Z_y = \emptyset$, the sum in (2) is empty, matching the case where all bridge intervals are omitted. Hence (2) gives $F_{d,n}(y) = F_{d,n}(x)$ for all $y$ agreeing with $x$ outside $T$, and $|T| = N_1 \ge \mu$.

#### Case 3: $1 \le r \le q$.

**Subcase 3a: Some cluster $U_i$ has $e_i = |U_i| - 2 \ge d$.**
Index the cyclic interval $U_i$ locally in order as $0, 1, \dots, e_i + 1$, so $x_0 = x_{e_i + 1} = 0$ and the interior $\{1, \dots, e_i\}$ contains no run of $d$ consecutive ones.
- If $\{1, \dots, e_i\}$ contains at least $\mu$ ones, let $T$ be any $\mu$ of them. Flipping any subset of $T$ to $0$ leaves all coordinates outside $\{1, \dots, e_i\}$ unchanged, creates no new ones, and keeps all runs in $U_i$ of length $< d$; hence $F_{d,n}(y) = F_{d,n}(x)$.
- Otherwise $\{1, \dots, e_i\}$ contains at most $\mu - 1$ ones. Consider the $\mu$ indices $\{d - \mu + 1, d - \mu + 2, \dots, d\}$. By (1), $d - \mu + 1 \ge \mu + 1 \ge 2$, and since $e_i \ge d$, this set is contained in $\{1, \dots, e_i\}$. By the pigeonhole principle, it contains some index $j_1$ with $x_{j_1} = 0$. Set $T := \{1, 2, \dots, j_1 - 1\}$. Then $|T| = j_1 - 1 \ge d - \mu \ge \mu$ (by (1)), and $|T| = j_1 - 1 \le d - 1$. Both boundary coordinates $0$ and $j_1$ are fixed at $0$ for every $y$ agreeing with $x$ outside $T$, and no coordinate outside $T$ changes. By Lemma 2 (applied to $J = (0, j_1)$), the contribution to (2) from all intervals inside $J$ is $j_1 \pmod 2$ independently of $y|_T$, while all intervals of $\mathcal{I}(y)$ outside $J$ are unchanged. Thus $F_{d,n}(y) = F_{d,n}(x)$ for all $y$ agreeing with $x$ outside $T$.

**Subcase 3b: Every cluster $U_i$ satisfies $e_i \le d - 1$.**
Construct $T \subseteq \mathbb{Z}_n$ as the disjoint union of the following four sets:
1. $T_{\mathrm{gap},1}$: the unique coordinate of every plain gap $U_i$ of length $g_i = 1$ ($|T_{\mathrm{gap},1}| = N_1$).
2. $T_{\mathrm{gap},\ge 3}$: inside each plain gap $U_i$ of length $g_i \ge 3$, fix both boundary zeros at $0$ and pick $\lceil (g_i - 2)/2 \rceil$ pairwise non-adjacent interior zeros ($|T_{\mathrm{gap},\ge 3}| = \sum_{g_i \ge 3} \lceil (g_i - 2)/2 \rceil \ge P/2$).
3. $T_{\mathrm{cl}}$: inside each cluster $U_i$ (length $e_i + 2$), fix both boundary zeros at $0$ and include all $e_i$ interior coordinates ($|T_{\mathrm{cl}}| = E$).
4. $T_{\mathrm{run}} := \bigcup_{i=1}^r T_i$: indexing each long run $R_i$ locally in cyclic order as $0, 1, \dots, d + a_i - 1$, set
   $$t_i := \min\left\{\left\lceil\frac{a_i}{2}\right\rceil,\; \mu\right\}, \qquad T_i := \{1, 3, \dots, 2t_i - 1\}$$
   (with $T_i = \emptyset$ when $a_i = 0$).

Observe the key endpoint bounds for each $T_i$ with $t_i \ge 1$:
- By (1), $2t_i - 1 \le 2\mu - 1 \le d - 1$, so every element of $T_i$ is odd and lies in $\{1, \dots, d - 1\}$.
- Since $t_i \le \lceil a_i/2 \rceil$, we have $2t_i \le a_i + 1$, so the suffix $\{2t_i, 2t_i + 1, \dots, d + a_i - 1\}$ of $R_i$ has length $d + a_i - 2t_i \ge d - 1 \ge 3$.
- In particular, both boundary positions $0$ and $d + a_i - 1$ of every long run $R_i$ lie outside $T_i$ (this also holds trivially when $t_i = 0$, since $|R_i| = d \ge d - 1$).

*Correctness.* Let $y \in \{0, 1\}^n$ be any input agreeing with $x$ outside $T$. If $Z_y = \emptyset$, then $y = 1^n$ and (2) gives $F_{d,n}(y) \equiv n \pmod 2$. Otherwise $Z_y \neq \emptyset$. Every interval $I \in \mathcal{I}(y)$ falls into exactly one of the following four disjoint types:
- *Type (i): $I$ lies strictly between the two fixed boundary zeros of a cluster $U_i$.* Since $U_i$ has interior length $e_i \le d - 1$, Lemma 2 implies that all Type (i) intervals in $U_i$ together contribute $e_i + 1 \pmod 2$ to (2), independent of $y|_T$.
- *Type (ii): $I$ lies strictly between the two fixed boundary zeros of a plain gap $U_i$ of length $g_i \ge 2$.* If $g_i = 2$, there is a single empty interval of length $0 \le d - 2$, contributing $0 + 1 = 1 = g_i - 1$. If $g_i \ge 3$, because the coordinates in $T_{\mathrm{gap},\ge 3} \cap U_i$ are pairwise non-adjacent interior coordinates, every interval $I$ inside $U_i$ has length $0$ or $1$ (both $\le d - 2$ since $d \ge 4$), so all Type (ii) intervals in $U_i$ together contribute $\sum (|I| + 1) = (g_i - 2) + 1 = g_i - 1 \pmod 2$ to (2), independent of $y|_T$.
- *Type (iii): Both bounding zeros of $I$ lie in $S_i := Z_y \cap R_i$ for the same long run $R_i$ (with $|S_i| \ge 2$).* Write $j_{1,i} := \min S_i$ and $j_{R,i} := \max S_i$ in the local indexing of $R_i$. Both are odd integers in $\{1, \dots, d - 1\}$, so the open interval $(j_{1,i}, j_{R,i})$ has length $j_{R,i} - j_{1,i} - 1 \le d - 3 < d - 1$. By Lemma 2, all Type (iii) intervals inside $R_i$ together contribute $(j_{R,i} - j_{1,i}) \equiv 0 \pmod 2$ to (2).
- *Type (iv): All remaining intervals $I \in \mathcal{I}(y)$.* Since every cluster and every plain gap of length $\ge 2$ begins and ends with fixed zeros, and every plain gap of length $1$ is flanked by fixed ones (the boundary coordinates of its adjacent long runs), any Type (iv) interval starts just after a zero that is either (a) the right boundary of a cluster/plain gap of length $\ge 2$, (b) a plain gap of length $1$ kept at $0$, or (c) $j_{R,i} = \max S_i$ for some long run $R_i$.
  - In case (c), $I$ contains the entire suffix $\{j_{R,i} + 1, \dots, d + a_i - 1\}$ of $R_i$, which has length $\ge d + a_i - 2t_i \ge d - 1$, so $I$ is omitted from (2).
  - In cases (a) and (b), $I$ begins at local coordinate $0$ of some long run $R_i$. If $S_i = \emptyset$, then $I$ contains all of $R_i$ (length $\ge d > d - 2$) and is omitted from (2). If $S_i \neq \emptyset$, then $I$ is precisely the prefix $\{0, 1, \dots, j_{1,i} - 1\}$ of $R_i$, of length $j_{1,i} \in \{1, 3, \dots, d - 1\}$: if $j_{1,i} \le d - 2$ it contributes $j_{1,i} + 1 \equiv 0 \pmod 2$ (as $j_{1,i}$ is odd), and if $j_{1,i} = d - 1$ it is omitted from (2).
  Thus every Type (iv) interval contributes $0 \pmod 2$ to (2).

Summing all four types in (2), we obtain
$$F_{d,n}(y) \equiv n + \sum_{U_i \text{ cluster}} (e_i + 1) + \sum_{\substack{U_i \text{ plain gap} \\ g_i \ge 2}} (g_i - 1) \pmod 2$$
for every $y$ agreeing with $x$ outside $T$ (note that if $Z_y = \emptyset$, then there are no clusters and no plain gaps of length $\ge 2$, so both sums are empty and the formula again gives $n \pmod 2$). Hence $F_{d,n}(y) = F_{d,n}(x)$, so $T$ is jointly free at $x$.

*Size.* If $t_i = \mu$ for some $i \in \{1, \dots, r\}$, then $|T| \ge |T_i| = t_i = \mu$. Otherwise $t_i = \lceil a_i/2 \rceil \ge a_i/2$ for every $i = 1, \dots, r$. Using $r \le q$ in (3), we have $A + E + P = n - r(d + 2) + N_1 \ge \rho + N_1$, and therefore
$$|T| = N_1 + |T_{\mathrm{gap},\ge 3}| + E + \sum_{i=1}^r t_i \ge N_1 + \frac{P}{2} + E + \frac{A}{2} \ge \frac{A + E + P}{2} + N_1 \ge \frac{\rho + N_1}{2} + N_1 \ge \frac{\rho}{2}.$$
Because $|T|$ is an integer, $|T| \ge \lceil \rho/2 \rceil \ge \mu$.

In all cases we have found a jointly free set $T$ of size at least $\mu$, proving $C(F_{d,n}) \le n - \mu$.

---

### Part 2: Matching lower bound $C(F_{d,n}) \ge bs(F_{d,n}) \ge n - \mu$

By standard Boolean complexity, $s(f) \le bs(f) \le C(f)$ for every Boolean function $f$. (The exact value $bs(F_{d,n}) = n - \mu$ is already given by Theorem `thm:complete-even-bs` of `arXiv:2610.17100v2`; we include explicit witnesses below for full self-containment.)

Recall $d = 2k \ge 4$, $n = q(d + 2) + \rho$ with $0 \le \rho < d + 2$, and $q \ge \max\{2, k - 1\}$.

1. **If $\rho = 0$ ($\mu = 0$):** Take $x := (1^d 00)^q$ of length $n$. Every $1$ lies in a maximal one-run of length $d$ (which contains exactly one length-$d$ window), so flipping it changes $F_{d,n}$ by $1$. Every $0$ lies adjacent to a run of length $d$ and a zero, so flipping it extends that run to length $d + 1$ (creating one new length-$d$ window), changing $F_{d,n}$ by $1$. Thus $s(F_{d,n}, x) = n = n - \mu$.

2. **If $\mu = d + 2 - \rho$ (put $h := \mu$):** Note $1 \le h \le d/2 = k \le q + 1$ by (1) and $q \ge k - 1$. Take
   $$x := (1^d 0)^h (1^d 00)^{q + 1 - h},$$
   whose length is $h(d + 1) + (q + 1 - h)(d + 2) = (q + 1)(d + 2) - h = q(d + 2) + \rho = n$. As above, every $1$ (in a $1^d$ run) and every $0$ belonging to a $00$ gap is individually sensitive. Only the $h$ zeros in the length-$1$ gaps fail to be sensitive, so $s(F_{d,n}, x) \ge n - h = n - \mu$.

3. **If $1 \le \rho$ and $\mu = \lceil \rho/2 \rceil < d + 2 - \rho$:** Put $t := \mu = \lceil \rho/2 \rceil$. We first verify $q \ge t$:
   - From $t \le d + 1 - \rho$ and $\rho \ge 2t - 1$, we get $3t \le d + 2 = 2k + 2$, so $t \le \lfloor (2k + 2)/3 \rfloor$.
   - For $k = 2, 3, 4$, $\lfloor (2k + 2)/3 \rfloor = 2, 2, 3 = \max\{2, k - 1\} \le q$.
   - For $k \ge 5$, $3(k - 1) = 3k - 3 \ge 2k + 2$, so $t \le \lfloor (2k + 2)/3 \rfloor \le k - 1 \le q$.

   Now consider the parity of $\rho$:
   - **If $\rho = 2t$ is even:** take $x := (1^{d+2} 00)^t (1^d 00)^{q - t}$, of length $t(d + 4) + (q - t)(d + 2) = n$. All zeros and all $1^d$ ones are individually sensitive. In each $1^{d+2}$ run (indexed $0, 1, \dots, d + 1$), there are $3$ all-one length-$d$ windows ($[0, d-1], [1, d], [2, d+1]$): the $d$ positions $0, 2, 3, \dots, d - 1, d + 1$ each lie in $1$ or $3$ windows (individually sensitive), while flipping the disjoint pair $\{1, d\}$ together kills all $3$ windows (an odd number), giving a sensitive block of size $2$. Thus $bs(F_{d,n}, x) \ge n - t = n - \mu$.
   - **If $\rho = 2t - 1$ is odd:** take $x := (1^{d+2} 00)^{t-1} (1^d 000) (1^d 00)^{q - t}$, of length $(t - 1)(d + 4) + (d + 3) + (q - t)(d + 2) = n$. Every $1^d$ run has all $d$ ones sensitive, every $00$ gap has both zeros sensitive, the $000$ gap has both boundary zeros sensitive (leaving only its middle zero insensitive), and each of the $t - 1$ blocks $1^{d+2}$ gives $d$ sensitive singletons plus the sensitive pair $\{1, d\}$. Thus $bs(F_{d,n}, x) \ge n - 1 - (t - 1) = n - t = n - \mu$.

Combining Parts 1 and 2 yields
$$n - \mu \le bs(F_{d,n}) \le C(F_{d,n}) \le n - \mu,$$
so $C(F_{d,n}) = bs(F_{d,n}) = n - \mu$. $\blacksquare$
