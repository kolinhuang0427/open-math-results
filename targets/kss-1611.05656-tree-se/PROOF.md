# Proof of Kliemann–Shirazi Sheykhdarabadi–Srivastav Conjecture (ii): No Tree on $n \ge 6$ Vertices Is a Swap Equilibrium under Extreme Vertex Destruction

We unconditionally prove Conjecture (ii) of Kliemann, Shirazi Sheykhdarabadi, and Srivastav (`arXiv:1611.05656v1`, `swap-article.tex` L200–207; identically in *Games* 8(1):14, 2017, §2.2), establishing the exact classification for every $n \ge 3$:

> **Theorem.** Under extreme vertex destruction, no tree on $n \ge 6$ vertices is a swap equilibrium (SE). Moreover, for $n \in \{3, 4, 5\}$, the path $P_n$ is the unique tree SE.

*(The case $n \ge 8$ is proved completely analytically with zero computer assistance; $n \in \{3, \dots, 7\}$ are checked by exact enumeration in `verify.py`. Note also that Lemma 2(1) below includes a self-contained proof fixing a gap in the published $m = 1, k \ge 3$ argument.)*

---

## 1. Preliminaries and Notation

Let $T = (V, E)$ be a tree on $n \ge 3$ vertices. For each $v \in V$, let $\mathrm{cc}(T - v)$ be the set of connected components of $T - v$, and define
$$s_T(v) := \sum_{C \in \mathrm{cc}(T - v)} |C|^2.$$
By `eq:sep-beta` (`swap-article.tex` L298), the separation of $v$ is $\mathrm{sep}_T(v) = n^2 - 1 - s_T(v)$. Hence the set of max-sep vertices is
$$V_{\max}(T) := \arg\min_{v \in V} s_T(v), \qquad m := |V_{\max}(T)|, \qquad s_{\min}(T) := \min_{v \in V} s_T(v).$$
For any $a, u \in V$, let $K_{u, a}$ be the connected component of $T - u$ containing $a$ (for $u \neq a$). Since $T$ is a tree, $\mathrm{rel}_T(a, a) = n - 1$, and for $u \neq a$, $\mathrm{rel}_T(u, a) = n - |K_{u, a}|$. The extreme vertex destruction cost of player $a$ is
$$\mathrm{cost}_T(a) := \frac{1}{|V_{\max}(T)|} \sum_{u \in V_{\max}(T)} \mathrm{rel}_T(u, a).$$
When writing a swap $T' = T + (a, b, c)$, we abbreviate $s' = s_{T'}$, $s'_{\min} = s_{\min}(T')$, $V'_{\max} = V_{\max}(T')$, $\mathrm{rel}' = \mathrm{rel}_{T'}$, $\mathrm{cost}' = \mathrm{cost}_{T'}$, and $K'_{u, v}$ for the component of $T' - u$ containing $v$. Note that removing any edge disconnects $T$ (yielding cost $\infty$), so a tree $T$ is an SE if and only if no valid swap $(a, b, c)$ yields $\mathrm{cost}'(a) < \mathrm{cost}_T(a)$. For any vertex subset $U$ inducing a forest and $v \in U$, write $s_U(v) := \sum_{C \in \mathrm{cc}(T[U] - v)} |C|^2$.

Notice the elementary convexity inequality used throughout: for any nonnegative integers $c_1, \dots, c_r$ summing to $S$, we have $\sum_{i=1}^r c_i^2 \le S^2$; if $r \ge 2$ and every $c_i \ge 1$, then $\sum_{i=1}^r c_i^2 \le (S - 1)^2 + 1$.

---

## 2. Three Elementary Lemmas

**Lemma 0 (Path Swap Formula).** *Let $(a, b, c)$ be a valid swap in a tree $T$ such that $c$ lies in the component $B$ of $T - ab$ containing $b$ ($c \neq b$), and set $A := V \setminus B$, $\alpha := |A|$, $\beta := |B| = n - \alpha$. Let $T' := T + (a, b, c)$, and let $Q = (b = x_0, x_1, \dots, x_r = c)$ ($r \ge 1$) be the unique $b$-$c$ path in $B$. For each $x_i \in Q$, let $L_i$ be the size of the component of $B - x_i$ containing $b$ (with $L_0 = 0$) and $R_i$ the size of the component of $B - x_i$ containing $c$ (with $R_r = 0$). Then:*
1. *$T'$ is a tree on $V$.*
2. *For all $z \in V \setminus Q$: $s'(z) = s_T(z)$ and $\mathrm{rel}'(z, a) = \mathrm{rel}_T(z, a)$.*
3. *For all $x_i \in Q$: $s'(x_i) = s_T(x_i) + 2\alpha(R_i - L_i)$ and $\mathrm{rel}'(x_i, a) = \beta - R_i$.*

*Proof.* Deleting $ab$ splits $T$ into two trees $A \ni a$ and $B \ni b, c$; adding $ac$ reconnects them into a tree $T'$. For $z = a$, the component $B$ is unchanged as a vertex set, so $s'(a) = s_T(a)$ and $\mathrm{rel}'(a, a) = n - 1 = \mathrm{rel}_T(a, a)$. For $z \in A \setminus \{a\}$, $B$ lies wholly inside $K_{z, a}$ in both $T$ and $T'$. For $z \in B \setminus Q$, the path $Q$ avoids $z$, so $b$ and $c$ lie in the same component of $B - z$, and moving the attachment of $A$ from $b$ to $c$ preserves every component of $T - z$ as a vertex set. This proves (2).

For $x_i \in Q$, let $\mathcal{O}_i$ be the components of $B - x_i$ containing neither $b$ nor $c$, and set $\sigma_i := \sum_{C \in \mathcal{O}_i} |C|^2$. In $T - x_i$, the components are $\mathcal{O}_i$ together with: for $0 < i < r$, sizes $L_i + \alpha$ and $R_i$; for $i = 0$, sizes $\alpha$ and $R_0$; for $i = r$, size $L_r + \alpha$. In $T' - x_i$, the components are $\mathcal{O}_i$ together with: for $0 < i < r$, sizes $L_i$ and $R_i + \alpha$; for $i = 0$, size $R_0 + \alpha$; for $i = r$, sizes $L_r$ and $\alpha$. In all three cases,
$$s'(x_i) - s_T(x_i) = \bigl(L_i^2 + (R_i + \alpha)^2\bigr) - \bigl((L_i + \alpha)^2 + R_i^2\bigr) = 2\alpha(R_i - L_i).$$
Moreover, in $T' - x_i$, the component $K'_{x_i, a}$ is precisely $A$ (size $\alpha$) union the $R_i$-component (empty when $i = r$), so $|K'_{x_i, a}| = \alpha + R_i$ and $\mathrm{rel}'(x_i, a) = n - (\alpha + R_i) = \beta - R_i$. $\square$

---

**Lemma 1 (Centroid Bound).** *For every tree $T$ on $n \ge 3$ vertices, $s_{\min}(T) \le \frac{(n - 1)^2 + 1}{2}$.*

*Proof.* Let $z^*$ be a centroid of $T$, so every component of $T - z^*$ has size at most $\lfloor n/2 \rfloor$ and their sizes sum to $n - 1$. Among all tuples of nonnegative integers summing to $n - 1$ with each entry at most $\lfloor n/2 \rfloor$, replacing two entries $1 \le c_1 \le c_2 < \lfloor n/2 \rfloor$ by $(c_1 - 1, c_2 + 1)$ strictly increases the sum of squares by $2(c_2 - c_1 + 1) > 0$. Thus the maximum is attained with at most one entry strictly between $0$ and $\lfloor n/2 \rfloor$: for $n = 2k + 1$, at $(k, k)$ giving $2k^2 = \frac{(n - 1)^2}{2}$; for $n = 2k$, at $(k, k - 1)$ giving $k^2 + (k - 1)^2 = \frac{(n - 1)^2 + 1}{2}$. Hence $s_{\min}(T) \le s_T(z^*) \le \frac{(n - 1)^2 + 1}{2}$. $\square$

---

**Lemma 2 (Multiplicity and Collinearity of $V_{\max}$).** *Suppose $T$ is a tree SE on $n \ge 8$ vertices under extreme vertex destruction. Then:*
1. *$m = |V_{\max}(T)| \ge 2$.*
2. *$V_{\max}(T)$ lies on a single path in $T$.*

*Proof of (1).* Suppose for contradiction $V_{\max}(T) = \{u\}$. Let $K_1, \dots, K_k$ be the components of $T - u$ ordered $1 \le n_1 \le \dots \le n_k$ ($n_i := |K_i|$, $\sum_{i=1}^k n_i = n - 1$). Note that $k \ge 2$, since any leaf $v$ with neighbor $w$ satisfies $s_T(v) = (n - 1)^2 > 1 + (n - 2)^2 \ge s_T(w)$ for $n \ge 3$. Let $r_i$ be the neighbor of $u$ in $K_i$.

- **Case $k = 2$:** Since $n \ge 8$, $n_2 \ge \lceil(n - 1)/2\rceil \ge 4$. If $\deg_T(r_2) \ge 3$, then $s_{K_2}(r_2) \le (n_2 - 2)^2 + 1$, giving
  $$s_T(r_2) \le (n_1 + 1)^2 + (n_2 - 2)^2 + 1 = s_T(u) + 2(n_1 - 2n_2 + 3) \le s_T(u) + 2(3 - n_2) < s_T(u),$$
  contradicting $V_{\max}(T) = \{u\}$. Hence $\deg_T(r_2) = 2$ (as $n_2 \ge 4$), so $r_2$ has a unique neighbor $w \in K_2 \setminus \{r_2\}$ with $\deg_T(w) \ge 2$. Consider $T' := T + (u, r_2, w)$ (Lemma 0 with $A = K_1 \cup \{u\}$, $Q = (r_2, w)$). Then $s'(u) = s_T(u)$, $s'(r_2) = (n - 1)^2 > s_T(u)$, $s'(z) = s_T(z) > s_T(u)$ for $z \notin \{u, r_2, w\}$, and
  $$s'(w) = (n_1 + 1)^2 + 1 + s_{K_2 - \{r_2\}}(w) \le (n_1 + 1)^2 + 1 + (n_2 - 2)^2 = s_T(u) + 2(n_1 - 2n_2 + 3) < s_T(u).$$
  Thus $V'_{\max} = \{w\}$ and $\mathrm{cost}'(u) = \mathrm{rel}'(w, u) = n_2 < n - 1 = \mathrm{cost}_T(u)$, contradiction.

- **Case $k \ge 3$:** Let $w$ be a leaf of $T$ in $K_2$, and set $T' := T + (r_1, u, w)$ (moving $K_1$ to $w$). For every $z \in V \setminus (K_1 \cup \{w\})$, we have $\mathrm{rel}'(z, r_1) \le n - n_1 - 1 < n - n_1 = \mathrm{rel}_T(u, r_1)$ (for $z = u$, $|K'_{u, r_1}| = n_1 + n_2$; for $z \in K_3 \cup \dots \cup K_k$, $K_1 \cup K_2 \cup \{u\} \subseteq K'_{z, r_1}$; for $z \in K_2 \setminus \{w\}$, $K_1 \cup \{w\} \subseteq K'_{z, r_1}$). Thus $T'$ contradicts SE whenever $V'_{\max} \cap (K_1 \cup \{w\}) = \emptyset$.

  If $n_1 = 1$, then $K_1 = \{r_1\}$, $s'(r_1) = (n - 1)^2 > s'(u)$, and since $n - 2 = n_2 + \sum_{i=3}^k n_i \ge 6$ with $n_3 \ge n_2$, we have $\sum_{i=3}^k n_i \ge 2$ and hence
  $$s'(w) - s'(u) = \bigl(1 + (n - 2)^2\bigr) - \Bigl((n_2 + 1)^2 + \sum_{i=3}^k n_i^2\Bigr) = 2n_2\Bigl(\sum_{i=3}^k n_i - 1\Bigr) + 2\sum_{3 \le i < j \le k} n_i n_j > 0.$$
  Hence $s'(r_1) > s'(w) > s'(u)$, so $V'_{\max} \cap (K_1 \cup \{w\}) = \emptyset$, contradiction.

  If $n_1 \ge 2$, let $a$ be a leaf of $T$ in $K_1$ with unique neighbor $b$, and consider $T'' := T + (a, b, w)$ (moving $\{a\}$ to $w$), whose path $Q''$ passes through $u$ and $K_2$ to $w$. Observe:
  - $s''(u) = (n_1 - 1)^2 + (n_2 + 1)^2 + \sum_{i=3}^k n_i^2$.
  - For every $z \in K_1$, $T'' - z$ has a component containing $V \setminus K_1$ of size $n - n_1 = (n_2 + 1) + \sum_{i=3}^k n_i$, so since $n_3 \ge n_2 \ge n_1$:
    $$s''(z) - s''(u) \ge (n - n_1)^2 - s''(u) = 2(n_2 + 1)\sum_{i=3}^k n_i + 2\sum_{3 \le i < j \le k} n_i n_j - (n_1 - 1)^2 \ge 2(n_1 + 1)n_1 - (n_1 - 1)^2 > 0.$$
  - For $z = w$, since $n_2 + 1 \ge 3$ and $n_3 \ge 2$ are two parts summing to at most $n - 1$, $s''(u) \le (n - 3)^2 + 4 < (n - 2)^2 + 1 = s''(w)$.
  - Hence $V''_{\max} \subseteq V \setminus (K_1 \cup \{w\})$. For every $z \in V \setminus (K_1 \cup \{w\})$ not in $Q'' \cap K_2 \setminus \{w\}$, we have $\mathrm{rel}''(z, a) \le n - n_1 - 1 < n - n_1 = \mathrm{rel}_T(u, a)$ (for $z = u$, $|K''_{u, a}| = n_2 + 1$; for $z \in K_3 \cup \dots \cup K_k$, $|K''_{z, a}| \ge n_1 + n_2 + 1$; for $z \in K_2 \setminus Q''$, $K_1 \cup \{u, w\} \subseteq K''_{z, a}$). Thus, if $s''(x) > s''(u)$ for all $x \in Q'' \cap K_2 \setminus \{w\}$, then $\mathrm{cost}''(a) < \mathrm{cost}_T(a)$, contradiction.
  - Otherwise, there exists $x \in Q'' \cap K_2 \setminus \{w\}$ with $s''(x) \le s''(u)$. Now examine $T' = T + (r_1, u, w)$ at this same vertex $x$. In $T'' - x$, the component containing $u$ has size $L'' \ge n_1 + \sum_{i=3}^k n_i \ge n_1 + n_2$ (it contains $u, K_1 \setminus \{a\}, K_3, \dots, K_k$), and the component containing $w$ has size $R'' \le n_2$ (it is contained in $\{a\} \cup (K_2 \setminus \{x\})$). Passing from $T''$ to $T'$ moves the $n_1 - 1 \ge 1$ vertices of $K_1 \setminus \{a\}$ from the $L''$-component to the $R''$-component, so
    $$s'(x) - s''(x) = 2(n_1 - 1)(R'' - L'' + n_1 - 1) \le 2(n_1 - 1)(-1) < 0.$$
    Therefore $s'(x) < s''(x) \le s''(u)$. Since $s''(u) < (n - n_1)^2 \le s'(z)$ for all $z \in K_1$, and since $T' - w$ has components $K_1$ (size $n_1$) and $V \setminus (K_1 \cup \{w\})$ (size $n - n_1 - 1 = n_2 + \sum_{i=3}^k n_i$), giving
    $$s'(w) - s''(u) = \bigl(n_1^2 + (n - n_1 - 1)^2\bigr) - s''(u) = 2n_2\Bigl(\sum_{i=3}^k n_i - 1\Bigr) + 2\sum_{3 \le i < j \le k} n_i n_j + 2(n_1 - 1) > 0,$$
    we conclude $V'_{\max} \cap (K_1 \cup \{w\}) = \emptyset$, and hence $\mathrm{cost}'(r_1) < \mathrm{cost}_T(r_1)$, contradiction!

  *(Remark: The original proof in `swap-article.tex` L878–890 uses only $s'(w) \le s'(u)$ in $T' = T + (r_1, u, w)$ and omits ruling out $z \in K_1 \cap V'_{\max}$; indeed, when $K_1 \cong K_{1,11}$, $K_2 \cong P_{12}$, $K_3 \cong P_{12}$ on $n = 37$ vertices, $V'_{\max} = \{r_1\}$ and $\mathrm{cost}'(r_1) = 36 > 25 = \mathrm{cost}_T(r_1)$. The two-swap argument above closes that gap completely.)*

*Proof of (2).* Suppose three vertices $u, v, w \in V_{\max}(T)$ do not lie on a single path. Then there is a unique vertex $r \notin \{u, v, w\}$ such that $u, v, w$ lie in three distinct components of $T - r$, of sizes $x \le y \le z$. Let $t := n - 1 - x - y - z \ge 0$ be the total size of any remaining components of $T - r$. Then $s_T(r) \le x^2 + y^2 + z^2 + t^2 \le x^2 + y^2 + (z + t)^2$, whereas $T - u$ has a component (containing $r$) of size $n - x = y + z + t + 1$, giving
$$s_T(u) \ge (y + z + t + 1)^2 > y^2 + (z + t)^2 + 2y(z + t) \ge y^2 + (z + t)^2 + 2x^2 \ge s_T(r),$$
contradicting $u \in V_{\max}(T)$. $\square$

---

## 3. Main Proof ($n \ge 8$)

Assume for contradiction that $T = (V, E)$ is a tree SE on $n \ge 8$ vertices. By Lemma 2, $V_{\max}(T) = \{u_1, u_2, \dots, u_m\}$ with $m \ge 2$, ordered along the unique path $P$ from $u_1$ to $u_m$.

Define:
- $A_1$: $\{u_1\}$ union all components of $T - u_1$ not containing $u_m$, with $\alpha_1 := |A_1|$ and $d_1 := \deg_T(u_1) - 1$;
- $A_m$: $\{u_m\}$ union all components of $T - u_m$ not containing $u_1$, with $\alpha_m := |A_m|$ and $d_m := \deg_T(u_m) - 1$;
- $M := V \setminus (A_1 \cup A_m)$, with $L := |M| = n - \alpha_1 - \alpha_m \ge 0$ (note $L = 0 \iff u_1 u_m \in E(T)$, which implies $m = 2$).

By symmetry between $u_1$ and $u_m$, assume without loss of generality that **$\alpha_1 \le \alpha_m$**. Note that neither $u_1$ nor $u_m$ is a leaf, so $d_1, d_m \ge 1$.

### Step 1: Ruling out $d_1 = 1$

Suppose $d_1 = 1$. Write $n_1 := \alpha_1 - 1 = |A_1 \setminus \{u_1\}|$ and $n_0 := n - \alpha_1 = |V \setminus A_1|$, so $s_T(u_1) = n_0^2 + n_1^2$. Let $w_0$ be the neighbor of $u_1$ in $V \setminus A_1$.

- **If $n_1 \le n_0 - 2$:** $s_T(w_0) = (n_1 + 1)^2 + s_{V \setminus A_1}(w_0) \le (n_1 + 1)^2 + (n_0 - 1)^2 = s_T(u_1) + 2(n_1 - n_0 + 1) < s_T(u_1)$, contradicting $u_1 \in V_{\max}(T)$.
- Thus $n_1 \ge n_0 - 1$, i.e., $\alpha_1 \ge n/2$. Since $\alpha_1 \le \alpha_m$ and $\alpha_1 + \alpha_m \le n$, equality holds everywhere: $n = 2\alpha_1$ is even, $\alpha_1 = \alpha_m = n_0 = n/2$, $n_1 = n/2 - 1 \ge 3$ (as $n \ge 8$), $L = 0$, $u_1 u_m \in E(T)$ (so $w_0 = u_m$), and $V_{\max}(T) = \{u_1, u_m\}$ ($m = 2$).
- **Check $\deg_T(u_m)$:** Since $|A_m \setminus \{u_m\}| = n_1 \ge 3$, we have $\deg_T(u_m) \ge 2$. If $\deg_T(u_m) \ge 3$, then $s_{A_m}(u_m) \le (n_1 - 1)^2 + 1$; since $n_0 = n_1 + 1$ and $n_1 \ge 3$, this gives
  $$s_T(u_m) \le n_0^2 + (n_1 - 1)^2 + 1 = n_0^2 + n_1^2 - 2n_1 + 2 = s_T(u_1) + 2(1 - n_1) < s_T(u_1),$$
  contradicting $s_T(u_m) = s_T(u_1)$. Hence $\deg_T(u_m) = 2$.
- Let $c$ be the unique neighbor of $u_m$ in $A_m \setminus \{u_m\}$, and consider $T' := T + (u_1, u_m, c)$ (Lemma 0 with $A = A_1$, $\alpha = \beta = n_0$, $Q = (u_m, c)$). Then $s'(u_m) = s_T(u_m) + 2 n_0 n_1 > s_{\min}(T)$, $s'(z) = s_T(z) > s_{\min}(T)$ for $z \notin \{u_1, u_m, c\}$, $s'(u_1) = s_T(u_1)$, and
  $$s'(c) = n_0^2 + 1 + s_{A_m - \{u_m\}}(c) \le n_0^2 + 1 + (n_1 - 1)^2 = s_T(u_1) + 2(1 - n_1) < s_T(u_1).$$
  Thus $V'_{\max} = \{c\}$, and $\mathrm{cost}'(u_1) = \mathrm{rel}'(c, u_1) = n_0 < \frac{(n - 1) + n_0}{2} = \mathrm{cost}_T(u_1)$ (as $n_0 = n/2 > 1$), contradiction!

### Step 2: $d_1 \ge 2$

Let $K_1, \dots, K_{d_1}$ be the components of $A_1 - u_1$, ordered $1 \le n_1 \le n_2 \le \dots \le n_{d_1}$ ($n_i := |K_i|$, $\sum_{i=1}^{d_1} n_i = \alpha_1 - 1$), and let $r_i$ be the neighbor of $u_1$ in $K_i$. Set $K_0 := V \setminus A_1$ and $n_0 := |K_0| = n - \alpha_1 = L + \alpha_m$. Note that $\{u_2, \dots, u_m\} \subseteq K_0$.

Since $u_m \in V_{\max}(T)$, $T - u_m$ has a component (containing $A_1$) of size $\alpha_1 + L = 1 + L + \sum_{i=1}^{d_1} n_i$, so
$$n_0^2 + \sum_{i=1}^{d_1} n_i^2 = s_T(u_1) = s_T(u_m) \ge \Bigl(1 + L + \sum_{i=1}^{d_1} n_i\Bigr)^2 > \sum_{i=1}^{d_1} n_i^2 + 2\sum_{1 \le i < j \le d_1} n_i n_j,$$
yielding the fundamental inequality
$$n_0^2 > 2\sum_{1 \le i < j \le d_1} n_i n_j. \tag{1}$$

Also note the following **common elimination criterion**: if a swap $T' = T + (a, b, c)$ with $a \in K_i$ ($i \ge 1$) and path $Q \subseteq A_1$ (i.e., $c \in A_1$) satisfies $V'_{\max} = V_{\max}(T) \setminus \{u_1\}$, then by Lemma 0(2) every $u_j \in V_{\max}(T) \setminus \{u_1\} \subseteq K_0$ lies in $V \setminus Q$ and satisfies $\mathrm{rel}'(u_j, a) = \mathrm{rel}_T(u_j, a)$. Moreover, in $T - u_j$, the component $K_{u_j, a}$ contains $K_i \cup \{u_1\} \cup K_{i'}$ for any $i' \in \{1, \dots, d_1\} \setminus \{i\}$, while $K_{u_1, a} = K_i$, so $\mathrm{rel}'(u_j, a) = \mathrm{rel}_T(u_j, a) \le n - |K_{u_1, a}| - 2 < \mathrm{rel}_T(u_1, a)$; averaging over $V'_{\max}$ gives $\mathrm{cost}'(a) < \mathrm{cost}_T(a)$, a contradiction.

We now exhaust all possibilities for $(d_1, n_1, n_2)$:

#### Subcase 2a: $n_1 = 1$ (any $d_1 \ge 2$).
Write $K_1 = \{c_1\}$ and swap $(r_2, u_1, c_1)$ (Lemma 0 with $A = K_2$, $\alpha = n_2$, $Q = (u_1, c_1)$). Then:
- $s'(u_1) = s_T(u_1) + 2 n_2 \cdot 1 > s_{\min}(T)$.
- $s'(c_1) = n_2^2 + (n - 1 - n_2)^2$. Since $n - 1 - n_2 = n_0 + 1 + \sum_{i=3}^{d_1} n_i$, we have
  $$(n - 1 - n_2)^2 \ge (n_0 + 1)^2 + \sum_{i=3}^{d_1} n_i^2 > n_0^2 + 1^2 + \sum_{i=3}^{d_1} n_i^2,$$
  so $s'(c_1) > s_T(u_1) = s_{\min}(T)$.
- All $z \notin \{u_1, c_1\}$ have $s'(z) = s_T(z)$.

Hence $V'_{\max} = V_{\max}(T) \setminus \{u_1\}$, contradiction by the common elimination criterion.

#### Subcase 2b: $d_1 \ge 3$ and $n_1 \ge 2$.
By (1), $n_0^2 > 2(n_1 n_2 + n_1 n_3 + n_2 n_3) \ge 6 n_1^2$, so $n_0 > 2 n_1$. Let $c_1$ be any leaf of $T$ in $K_1$, and swap $(r_2, u_1, c_1)$ ($A = K_2$, $Q \subseteq \{u_1\} \cup K_1$). Then:
- $s'(u_1) = s_T(u_1) + 2 n_2 n_1 > s_{\min}(T)$.
- For every $x \in Q \cap K_1$ (including $x = c_1$), $T' - x$ has a component containing $K_0 \cup \{u_1\} \cup \bigcup_{i=3}^{d_1} K_i$ (size $\ge S := n_0 + \sum_{i=3}^{d_1} n_i$) and a disjoint component containing $K_2$ (size $\ge n_2$). Therefore
  $$s'(x) \ge S^2 + n_2^2 \ge \Bigl(n_0^2 + \sum_{i=3}^{d_1} n_i^2 + 2 n_0 n_3\Bigr) + n_2^2 = s_T(u_1) - n_1^2 + 2 n_0 n_3 > s_T(u_1) + 3 n_1^2 > s_{\min}(T).$$
- All $z \notin Q$ have $s'(z) = s_T(z)$.

Hence $V'_{\max} = V_{\max}(T) \setminus \{u_1\}$, contradiction by the common elimination criterion.

#### Subcase 2c: $d_1 = 2$, $2 \le n_1 \le n_2$, and $n_2 \le 2 n_1$.
By (1), $n_0^2 > 2 n_1 n_2$. Since $n_2 \le 2 n_1$, we have $n_2^3 \le 8 n_1^3$, so $(2 n_0 n_1)^2 = 4 n_0^2 n_1^2 > 8 n_1^3 n_2 \ge n_2^4$, giving $2 n_0 n_1 > n_2^2$. Let $a$ be any leaf of $T$ in $K_1$ (with unique neighbor $b$), let $c_2$ be any leaf of $T$ in $K_2$, and swap $(a, b, c_2)$ ($A = \{a\}$, $\alpha = 1$, $Q \subseteq K_1 \cup \{u_1\} \cup K_2$). Then:
- At $u_1$: $L_{u_1} = n_1 - 1$ and $R_{u_1} = n_2 \ge n_1$, so $s'(u_1) = s_T(u_1) + 2(n_2 - n_1 + 1) > s_{\min}(T)$.
- At every $x \in Q \cap K_1$: $L_x \le n_1 - 1$ while $R_x \ge n_0 + n_2 + 1 \ge n_1 + 2 > L_x$, so $s'(x) = s_T(x) + 2(R_x - L_x) > s_T(x) \ge s_{\min}(T)$.
- At every $x \in Q \cap K_2$ (including $x = c_2$): $T' - x$ has a component containing $K_0 \cup \{u_1\} \cup (K_1 \setminus \{a\})$ (size $\ge n_0 + n_1$) and a disjoint component containing $a$ (size $\ge 1$). Therefore
  $$s'(x) \ge (n_0 + n_1)^2 + 1 = n_0^2 + n_1^2 + 2 n_0 n_1 + 1 > n_0^2 + n_1^2 + n_2^2 = s_T(u_1) = s_{\min}(T).$$
- All $z \notin Q$ have $s'(z) = s_T(z)$.

Hence $V'_{\max} = V_{\max}(T) \setminus \{u_1\}$, contradiction by the common elimination criterion.

#### Subcase 2d: $d_1 = 2$, $2 \le n_1$, and $n_2 > 2 n_1$.
Let $w_0$ be the unique neighbor of $u_1$ in $K_0$.

- **Case (i): $m \ge 3$ or $\alpha_m > \alpha_1$.**
  Swap $(w_0, u_1, r_2)$ (Lemma 0 with $A = K_0$, $\alpha = n_0$, $B = A_1$, $\beta = \alpha_1$, $Q = (u_1, r_2)$). Then $s'(u_1) = s_T(u_1) + 2 n_0 n_2 > s_{\min}(T)$, all $z \notin \{u_1, r_2\}$ have $s'(z) = s_T(z)$, and since $n_2 \ge 2 n_1 + 1 \ge n_1 + 3$ (as $n_1 \ge 2$):
  $$s'(r_2) = n_0^2 + (n_1 + 1)^2 + s_{K_2}(r_2) \le n_0^2 + (n_1 + 1)^2 + (n_2 - 1)^2 = s_T(u_1) + 2(n_1 - n_2 + 1) < s_T(u_1).$$
  Thus $V'_{\max} = \{r_2\}$ and $\mathrm{cost}'(w_0) = \mathrm{rel}'(r_2, w_0) = \beta = \alpha_1$.

  On the other hand, in $T$:
  - $\mathrm{rel}_T(u_1, w_0) = n - n_0 = \alpha_1$.
  - For $u_m$: if $w_0 = u_m$ (i.e., $L = 0$), then $\mathrm{rel}_T(u_m, w_0) = n - 1 > \alpha_1$ (as $\alpha_1 \le n/2$); if $w_0 \neq u_m$, then $K_{u_m, w_0} = V \setminus A_m$, so $\mathrm{rel}_T(u_m, w_0) = \alpha_m \ge \alpha_1$.
  - For every $u_j$ with $2 \le j \le m - 1$: if $u_j = w_0$, then $\mathrm{rel}_T(w_0, w_0) = n - 1 > \alpha_1$ (as $\alpha_1 \le n/2$); if $u_j \neq w_0$, then $u_j$ separates $w_0$ from $A_m$ with $u_j \notin A_m$, so $\mathrm{rel}_T(u_j, w_0) \ge \alpha_m + 1 > \alpha_1$.

  Since either $m \ge 3$ or $\alpha_m > \alpha_1$, at least one term in $\sum_{j=1}^m \mathrm{rel}_T(u_j, w_0)$ is strictly greater than $\alpha_1$ and all terms are at least $\alpha_1$. Therefore $\mathrm{cost}_T(w_0) > \alpha_1 = \mathrm{cost}'(w_0)$, contradiction!

- **Case (ii): $m = 2$, $\alpha_m = \alpha_1$, and $L \ge 1$.**
  Then $n = 2\alpha_1 + L$, $n_0 = \alpha_1 + L$, and $w_0 \neq u_m$. By Cauchy–Schwarz, $n_1^2 + n_2^2 \ge \frac{(\alpha_1 - 1)^2}{2}$, so Lemma 1 gives
  $$(\alpha_1 + L)^2 + \frac{(\alpha_1 - 1)^2}{2} \le s_T(u_1) \le \frac{(2\alpha_1 + L - 1)^2 + 1}{2}.$$
  Multiplying by $2$ and rearranging yields
  $$(\alpha_1 - 1)^2 - (L + 1)^2 + 1 \ge 0.$$
  If $L \ge \alpha_1 - 1$, then $(L + 1)^2 \ge \alpha_1^2 = (\alpha_1 - 1)^2 + 2\alpha_1 - 1$, so the left-hand side is at most $2 - 2\alpha_1 < 0$ (as $\alpha_1 \ge 2$), impossible. Hence $L \le \alpha_1 - 2$.

  Now swap $(u_1, w_0, u_m)$ (Lemma 0 with $A = A_1$, $\alpha = \alpha_1$, $\beta = n_0 = \alpha_1 + L$, $Q = (w_0, \dots, u_m)$ of length $\ge 1$). At $x_r = u_m$, we have $R_r = 0$ and $L_r = |M| = L \ge 1$, so $s'(u_m) = s_T(u_m) - 2\alpha_1 L < s_{\min}(T)$. At $x_0 = w_0$, $s'(w_0) = s_T(w_0) + 2\alpha_1 R_0 > s_{\min}(T)$, and all $z \notin Q$ have $s'(z) = s_T(z) \ge s_{\min}(T)$. Thus $V'_{\max} \subseteq Q \setminus \{w_0\}$, and every $x_i \in Q \setminus \{w_0\}$ satisfies $\mathrm{rel}'(x_i, u_1) = \beta - R_i \le \alpha_1 + L$. Hence $\mathrm{cost}'(u_1) \le \alpha_1 + L$, whereas in $T$,
  $$\mathrm{cost}_T(u_1) = \frac{(n - 1) + \alpha_m}{2} = \frac{(2\alpha_1 + L - 1) + \alpha_1}{2} = \alpha_1 + L + \frac{\alpha_1 - 1 - L}{2} > \alpha_1 + L \ge \mathrm{cost}'(u_1),$$
  contradiction!

- **Case (iii): $m = 2$, $\alpha_m = \alpha_1$, and $L = 0$.**
  Then $u_1 u_m \in E(T)$, $n = 2\alpha_1$, and $n_0 = \alpha_1$. Let $K'_1, \dots, K'_{d_m}$ be the components of $A_m - u_m$ ordered $1 \le n'_1 \le \dots \le n'_{d_m}$ (summing to $\alpha_1 - 1$), with neighbors $r'_i$ of $u_m$ in $K'_i$.
  - If $d_m = 1$, then $s_T(u_m) = \alpha_1^2 + (\alpha_1 - 1)^2 > \alpha_1^2 + n_1^2 + n_2^2 = s_T(u_1)$, contradicting $s_T(u_m) = s_T(u_1)$.
  - If $d_m \ge 3$, or $n'_1 = 1$, or ($d_m = 2$ and $n'_2 \le 2 n'_1$), apply Subcase 2a, 2b, or 2c symmetrically to $u_m$ (valid since $\alpha_m = \alpha_1$ and $n_0 = \alpha_1$).
  - Otherwise, $d_m = 2$, $2 \le n'_1$, and $n'_2 > 2 n'_1$. Consider two swaps:
    1. **Swap 1:** $T_1 := T + (u_1, u_m, r'_1)$ ($A = A_1$, $Q = (u_m, r'_1)$). Then $s_{T_1}(u_m) = s_T(u_m) + 2\alpha_1 n'_1 > s_{\min}(T)$, all $z \notin \{u_m, r'_1\}$ have $s_{T_1}(z) = s_T(z)$, and $s_{T_1}(r'_1) = \alpha_1^2 + (n'_2 + 1)^2 + s_{K'_1}(r'_1)$. If $s_{T_1}(r'_1) < s_{\min}(T)$, then $V_{\max}(T_1) = \{r'_1\}$ and
       $$\mathrm{cost}_{T_1}(u_1) = \mathrm{rel}_{T_1}(r'_1, u_1) = \alpha_1 < \frac{(2\alpha_1 - 1) + \alpha_1}{2} = \mathrm{cost}_T(u_1),$$
       contradiction!
    2. **Swap 2:** Otherwise, $s_{T_1}(r'_1) \ge s_{\min}(T)$. Form $T_2 := T + (r'_2, u_m, r'_1)$ ($A = K'_2$, $Q = (u_m, r'_1)$). Then $s_{T_2}(u_m) = s_T(u_m) + 2 n'_2 n'_1 > s_{\min}(T)$, all $z \notin \{u_m, r'_1\}$ have $s_{T_2}(z) = s_T(z)$, and
       $$s_{T_2}(r'_1) = (\alpha_1 + 1)^2 + (n'_2)^2 + s_{K'_1}(r'_1) = s_{T_1}(r'_1) + 2(\alpha_1 - n'_2) = s_{T_1}(r'_1) + 2(n'_1 + 1) > s_{\min}(T).$$
       Hence $V_{\max}(T_2) = \{u_1\}$, and since $A_m$ remains a single component of $T_2 - u_1$ of size $\alpha_1$, we have
       $$\mathrm{cost}_{T_2}(r'_2) = \mathrm{rel}_{T_2}(u_1, r'_2) = \alpha_1 < \frac{\alpha_1 + (n - n'_2)}{2} = \mathrm{cost}_T(r'_2)$$
       (as $n - n'_2 = \alpha_1 + n'_1 + 1 > \alpha_1$), contradiction!

Every case yields a contradiction. Hence no tree on $n \ge 8$ vertices is an SE under extreme vertex destruction.

---

## 4. Small Cases ($3 \le n \le 7$)

Exact enumeration over all non-isomorphic trees on $3 \le n \le 7$ vertices (verified with pure `fractions.Fraction` arithmetic and direct BFS definitions in `verify.py`) yields:
- $n = 3$ ($1$ tree): $P_3$ is the unique tree SE ($V_{\max}$ has size $1$).
- $n = 4$ ($2$ trees): $P_4$ is the unique tree SE ($V_{\max}$ has size $2$).
- $n = 5$ ($3$ trees): $P_5$ is the unique tree SE ($V_{\max}$ has size $1$).
- $n = 6$ ($6$ trees): $0$ tree SEs.
- $n = 7$ ($11$ trees): $0$ tree SEs.

Combining Sections 3 and 4 proves that no tree on $n \ge 6$ vertices is a swap equilibrium under extreme vertex destruction, settling Conjecture (ii) of `arXiv:1611.05656v1` / *Games* 8(1):14 (2017) unconditionally and sharply. $\square$
