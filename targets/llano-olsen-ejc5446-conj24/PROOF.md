# Proof of Conjecture 24 of Llano and Olsen (2017)

Problem specification and metadata: [TARGET.md](TARGET.md).
Zero-float executable checker: [verify.py](verify.py).

**Theorem.** *For every integer $s \ge 3$ and every integer $R \ge 2b(s - 1) - 1$, there exists an infinite set of circulant tournaments (of pairwise distinct orders) in $\mathcal{F}_{R,s}$ (and hence in $\widetilde{\mathcal{F}}_{R,s}$). In particular, the least integer $B(s)$ such that $\mathcal{F}_{R,s}$ is infinite for all $R \ge B(s)$ satisfies $B(s) \le 2b(s - 1) - 1$ for every $s \ge 3$.*

---

## 1. Definitions and Cited Preliminaries

All definitions match Llano and Olsen (*Electron. J. Combin.* **24**(4) (2017), `#P4.5`):

- For a digraph $D = (V, A)$, $\operatorname{dc}(D)$ is the minimum number of colors in a vertex coloring of $D$ such that every color class induces an acyclic subdigraph; $\vec{\omega}_3(D)$ is the maximum number of colors in a surjective vertex coloring of $D$ with no rainbow directed $3$-cycle; $\vec{\omega}(D)$ is the maximum number of colors in a surjective vertex coloring with no properly colored directed cycle. $D$ is *tight* if $\vec{\omega}_3(D) = 2$.
- A digraph $D$ is *$\vec{\omega}_3$-keen* if it has a $\overrightarrow{C}_3$-free coloring using $\vec{\omega}_3(D)$ colors with exactly one singleton color class.
- For a digraph $D$, $\beta(D)$ is the maximum cardinality of an acyclic vertex subset of $D$, and $H_1(D)$ is the hypergraph on $V(D)$ whose edges are the maximal acyclic subsets of $D$. For $1 \le t \le n$, $\Lambda_{n,t}$ is the circulant $t$-uniform hypergraph on $\mathbb{Z}_n$ with edges $\alpha_j = \{j, j + 1, \dots, j + t - 1\} \pmod n$ for $j \in \mathbb{Z}_n$.
- For digraphs $T$ and $U$, the *composition* $T[U]$ has vertex set $V(T) \times V(U)$ with $((v, u), (v', u')) \in A(T[U])$ iff either $(v, v') \in A(T)$, or $v = v'$ and $(u, u') \in A(U)$. For each $v \in V(T)$, write $U_v = \{v\} \times V(U) \cong U$.
- For $n = 2m + 1$ ($m \ge 1$) and $J \subseteq \mathbb{Z}_n \setminus \{0\}$ satisfying $|\{-j, j\} \cap J| = 1$ for every $j \in \mathbb{Z}_n \setminus \{0\}$, the circulant tournament $\overrightarrow{C}_{2m+1}(J)$ has vertex set $\mathbb{Z}_n$ and arc set $\{(i, j) : j - i \in J \pmod n\}$. It is vertex-transitive.
- $\mathcal{F}_{r,s}$ is the set of circulant tournaments $T$ with $\operatorname{dc}(T) = r$ and $\vec{\omega}_3(T) = s$; $\widetilde{\mathcal{F}}_{r,s}$ replaces $\vec{\omega}_3$ by $\vec{\omega}$.
- $D_1 = 2$, $D_n = \lceil \tfrac{3}{2} D_{n-1} \rceil$ for $n \ge 2$, and $b(s) = D_{s-1}$ for $s \ge 2$. (Notice $b(2) = 2$, $b(3) = 3$, $b(4) = 5$, and $b(s)$ is strictly increasing.)

We use the following published facts cited directly in Llano–Olsen (2017):

- **(F1) Closure under composition** (Proposition 4, citing [13] Prop. 3.3): if $T$ and $U$ are circulant tournaments, then $T[U]$ is a circulant tournament.
- **(F2) $\vec{\omega}_3$-keenness** (Lemma 7, citing [6] Thms. 17–18): every circulant tournament is $\vec{\omega}_3$-keen.
- **(F3) Additivity of $\vec{\omega}_3$** (Proposition 12, citing [13] Prop. 3.6(i)): if $T$ is $\vec{\omega}_3$-keen and $U$ is any tournament, then $\vec{\omega}_3(T[U]) = \vec{\omega}_3(T) + \vec{\omega}_3(U) - 1$.
- **(F4) Tight base families** (Corollary 10, from [1] Thm. 5 and Thm. 9 of Llano–Olsen 2017): for every integer $r \ge 2$, $\mathcal{F}_{r,2}$ contains infinitely many circulant tournaments of pairwise distinct orders (namely, $\overrightarrow{C}_{2t+1}\langle\emptyset\rangle$ of order $2t+1$ for $t \ge 1$ when $r = 2$, and $\overrightarrow{C}_{(r-1)(p+1)+1}(J)$ with $p = (r-2)(t+1)+1$ of strictly increasing order $(r-1)(p+1)+1$ for $t \ge 0$ when $r \ge 3$).
- **(F5) Equality of disconnections** (Theorem 2, citing [6] Thm. 19 and Cor. 22): $\vec{\omega}_3(T) = \vec{\omega}(T)$ for every circulant tournament $T$.

For completeness, we prove the exact composition formula for $\operatorname{dc}(T[U])$ directly (corresponding to the second part of Proposition 11 in Llano–Olsen 2017).

---

## 2. Exact Dichromatic Number of a Composition

**Lemma 1.** *Let $T$ be a circulant tournament of order $n \ge 3$ with vertex set $\mathbb{Z}_n$. Suppose that $\beta(T) = t$ with $1 \le t < n$ and $\Lambda_{n,t} \subseteq H_1(T)$. Then for every tournament $U$ with $\operatorname{dc}(U) = r \ge 1$,*
$$\operatorname{dc}(T[U]) = \left\lceil \frac{r n}{t} \right\rceil.$$

*Proof.* Set $K = \lceil r n / t \rceil$, so $K t \ge r n$ and $K \ge r + 1$ (since $t < n$ and $r \ge 1$ give $rn/t > r$).

*Lower bound.* Let $\varphi : V(T[U]) \to \{0, \dots, M - 1\}$ be any acyclic $M$-coloring of $T[U]$. For each color $c$, let $S_c = \{v \in \mathbb{Z}_n : \varphi^{-1}(c) \cap U_v \neq \emptyset\}$. Then $S_c$ must be acyclic in $T$: if $v_0 \to v_1 \to \dots \to v_{\ell-1} \to v_0$ were a directed cycle in $T[S_c]$, choosing any $(v_i, u_i) \in \varphi^{-1}(c) \cap U_{v_i}$ would produce a directed cycle of color $c$ in $T[U]$, a contradiction. Thus $|S_c| \le \beta(T) = t$ for every color $c$. On the other hand, for each $v \in \mathbb{Z}_n$, restricting $\varphi$ to $U_v \cong U$ gives an acyclic coloring of $U_v$, which uses at least $r$ distinct colors. Double-counting pairs $(v, c)$ with $\varphi^{-1}(c) \cap U_v \neq \emptyset$ yields
$$M t \ge \sum_{c=0}^{M-1} |S_c| = \sum_{v \in \mathbb{Z}_n} |\varphi(U_v)| \ge r n,$$
so $M \ge \lceil r n / t \rceil = K$.

*Upper bound.* For each $c \in \{0, 1, \dots, K - 1\}$, let $j_c = \lfloor c n / K \rfloor \in \{0, 1, \dots, n - 1\}$ and define the cyclic interval
$$I_c = \{j_c, j_c + 1, \dots, j_c + t - 1\} \pmod n.$$
Since $\Lambda_{n,t} \subseteq H_1(T)$, each $I_c$ induces an acyclic subtournament of $T$.

We claim that every $v \in \{0, 1, \dots, n - 1\}$ belongs to $I_c$ for at least $r$ distinct indices $c \in \{0, \dots, K - 1\}$. Fix $v$ and define the real numbers
$$L = \frac{K(v - t + 1)}{n}, \qquad R = \frac{K(v + 1)}{n}.$$
Because $K t \ge r n$, we have $R - L = K t / n \ge r$. Let $x_0 = \lceil L \rceil$, so $L \le x_0 < L + 1$. Then for every $i \in \{0, 1, \dots, r - 1\}$,
$$L \le x_0 + i < L + 1 + (r - 1) = L + r \le R.$$
Write $x_0 + i = q_i K + c_i$ with $q_i \in \mathbb{Z}$ and $c_i \in \{0, 1, \dots, K - 1\}$. Since $x_0, x_0 + 1, \dots, x_0 + r - 1$ are $r$ consecutive integers and $r < K$, the remainders $c_0, \dots, c_{r-1}$ are pairwise distinct. Moreover, for each $i$, subtracting $q_i K$ from $L \le q_i K + c_i < R$ and multiplying by $n / K > 0$ gives
$$v - q_i n - t + 1 \le \frac{c_i n}{K} < v - q_i n + 1.$$
Since both $v - q_i n - t + 1$ and $v - q_i n$ are integers, this implies
$$v - q_i n - t + 1 \le \left\lfloor \frac{c_i n}{K} \right\rfloor \le v - q_i n,$$
i.e., $v - q_i n = j_{c_i} + d$ for some $d \in \{0, 1, \dots, t - 1\}$. Hence $v \equiv j_{c_i} + d \pmod n$, so $v \in I_{c_i}$.

Now fix an acyclic $r$-coloring $\psi : V(U) \to \{0, 1, \dots, r - 1\}$ of $U$. For each $v \in \mathbb{Z}_n$, select $r$ distinct colors $c_{v,0}, \dots, c_{v,r-1} \in \{0, \dots, K - 1\}$ such that $v \in I_{c_{v,i}}$ for all $0 \le i < r$, and set $\varphi(v, u) = c_{v, \psi(u)}$. Suppose for contradiction that some color class $\varphi^{-1}(c)$ contains a directed cycle $\Gamma$ in $T[U]$. Its projection onto the first coordinate is a closed directed walk in $T[\{v \in \mathbb{Z}_n : c \in \{c_{v,0}, \dots, c_{v,r-1}\}\}] \subseteq T[I_c]$. Because $T[I_c]$ is acyclic, it contains no closed directed walk of length $\ge 2$ (as any closed directed walk contains a directed cycle). Therefore $\Gamma$ lies entirely inside a single copy $U_v$. Since $c_{v,0}, \dots, c_{v,r-1}$ are distinct, $\varphi^{-1}(c) \cap U_v$ is a single color class of $\psi$ in $U_v$, which is acyclic—a contradiction. Thus $\varphi$ is an acyclic coloring of $T[U]$ using at most $K$ colors, so $\operatorname{dc}(T[U]) \le K$. Together with the lower bound, $\operatorname{dc}(T[U]) = K$. $\square$

---

## 3. The Tight Circulant Tournament Family $T_{k,a}$

For integers $k \ge 1$ and $0 \le a \le \lfloor k/2 \rfloor$, set $m = k + a$ and $n = 2m + 1 = 2k + 2a + 1$, and partition $\mathbb{Z}_n \setminus \{0\} = \{1, \dots, 2m\}$ into four pairwise disjoint sets (with $B = C = \emptyset$ when $a = 0$):
$$A = \{1, \dots, k\}, \quad C = \{k + 1, \dots, m\}, \quad B = \{m + 1, \dots, m + a\}, \quad D = \{m + a + 1, \dots, 2m\}.$$
Define $J_{k,a} = A \cup B$ and $T_{k,a} = \overrightarrow{C}_n(J_{k,a})$.

Check that $T_{k,a}$ is a valid circulant tournament: since $m = k + a$, we have $n - x = 2k + 2a + 1 - x$, so $n - A = \{k + 2a + 1, \dots, 2k + 2a\} = \{m + a + 1, \dots, 2m\} = D$ and $n - B = \{k + 1, \dots, k + a\} = C$. Hence $-J_{k,a} = C \cup D$, so $J_{k,a}$ and $-J_{k,a}$ partition $\mathbb{Z}_n \setminus \{0\}$.

Notice that $T_{1,0} = \overrightarrow{C}_3$ (with $n = 3$, $J_{1,0} = \{1\}$) satisfies $\vec{\omega}_3(\overrightarrow{C}_3) = 2$, $\beta(\overrightarrow{C}_3) = 2$, and $\Lambda_{3,2} \subseteq H_1(\overrightarrow{C}_3)$.

**Lemma 2 (Tightness).** *For all integers $k \ge 2$ and $0 \le a \le \lfloor k/2 \rfloor$, the circulant tournament $T_{k,a}$ is tight, i.e., $\vec{\omega}_3(T_{k,a}) = 2$.*

*Proof.* Any $2$-coloring of $V(T_{k,a})$ is surjective and trivially $\overrightarrow{C}_3$-free, so $\vec{\omega}_3(T_{k,a}) \ge 2$. Suppose for contradiction that $\vec{\omega}_3(T_{k,a}) \ge 3$. Let $\phi : \mathbb{Z}_n \to \{0, 1, \dots, \vec{\omega}_3(T_{k,a}) - 1\}$ be an optimal $\overrightarrow{C}_3$-free coloring. By (F2) and vertex-transitivity, we may assume $\phi(0) = 0$ and $\{0\}$ is a singleton color class. Observe that *every* pair $(u, v)$ with $u \in J_{k,a}$, $v \in -J_{k,a}$, and $v - u \in J_{k,a} \pmod n$ must satisfy $\phi(u) = \phi(v)$. Indeed, for any such pair, $(0, u), (u, v), (v, 0) \in A(T_{k,a})$ (since $u \in J_{k,a}$, $v - u \in J_{k,a}$, and $-v \in J_{k,a}$), so $(0, u, v)$ is a directed $3$-cycle; since $\phi(0) = 0$ appears nowhere else and $\phi$ is $\overrightarrow{C}_3$-free, we must have $\phi(u) = \phi(v)$. We call such a pair *linked* and write $u \sim v$. We show that all vertices of $\mathbb{Z}_n \setminus \{0\}$ receive the same color under $\phi$, contradicting $\vec{\omega}_3(T_{k,a}) \ge 3$ (since $\phi$ is surjective).

- *Case $a = 0$.* Here $m = k$, $n = 2k + 1$, $J_{k,0} = A = \{1, \dots, k\}$, and $-J_{k,0} = D = \{k + 1, \dots, 2k\}$. For every $u \in A$, we have $(k + 1) - u \in \{1, \dots, k\} = A = J_{k,0}$, so $u \sim k + 1$ and $\phi(u) = \phi(k + 1)$. For every $v \in D$, we have $v - k \in \{1, \dots, k\} = A$, so $v - k \sim v$ and $\phi(v) = \phi(v - k) = \phi(k + 1)$. Thus $\mathbb{Z}_n \setminus \{0\}$ is monochromatic.
- *Case $1 \le a \le \lfloor k/2 \rfloor$.* Then $a \le k$ and all four sets $A, C, B, D$ are nonempty:
  1. For every $v \in C = \{k + 1, \dots, k + a\}$, taking $u = k \in A$ gives $v - k \in \{1, \dots, a\} \subseteq A \subseteq J_{k,a}$, so $k \sim v$ and $\phi(v) = \phi(k)$.
  2. For every $u \in A = \{1, \dots, k\}$, taking $v = k + 1 \in C$ gives $(k + 1) - u \in \{1, \dots, k\} = A \subseteq J_{k,a}$, so $u \sim k + 1$ and $\phi(u) = \phi(k + 1) = \phi(k)$. Hence $A \cup C$ is monochromatic of color $\phi(k)$.
  3. For every $v \in D = \{m + a + 1, \dots, 2m\}$, taking $u = m + a \in B$ gives $v - (m + a) \in \{1, \dots, m - a\} = \{1, \dots, k\} = A \subseteq J_{k,a}$, so $m + a \sim v$ and $\phi(v) = \phi(m + a)$.
  4. For every $u \in B = \{m + 1, \dots, m + a\}$, taking $v = m + a + 1 \in D$ gives $(m + a + 1) - u \in \{1, \dots, a\} \subseteq A \subseteq J_{k,a}$, so $u \sim m + a + 1$ and $\phi(u) = \phi(m + a + 1) = \phi(m + a)$. Hence $B \cup D$ is monochromatic of color $\phi(m + a)$.
  5. Taking $u = 1 \in A \subseteq J_{k,a}$ and $v = m + a + 1 \in D \subseteq -J_{k,a}$ gives $v - u = m + a \in B \subseteq J_{k,a}$, so $1 \sim m + a + 1$ and $\phi(k) = \phi(1) = \phi(m + a + 1) = \phi(m + a)$.

Thus $\mathbb{Z}_n \setminus \{0\} = A \cup C \cup B \cup D$ is monochromatic, contradicting surjectivity of $\phi$ onto at least $3$ colors. $\square$

*(Remark on the proof of Lemma 2: the exact argument works for all $1 \le a \le k$, and we only apply it with $0 \le a \le \lfloor k/2 \rfloor$.)*

**Lemma 3 (Acyclic sets).** *For all integers $k \ge 2$ and $0 \le a \le \lfloor k/2 \rfloor$, we have $\beta(T_{k,a}) = k + 1$ and $\Lambda_{n, k+1} \subseteq H_1(T_{k,a})$, where $n = 2(k + a) + 1$.*

*Proof.* First, consider the set $\alpha_0 = \{0, 1, \dots, k\}$ of cardinality $k + 1$. For any $0 \le i < j \le k$, we have $j - i \in \{1, \dots, k\} = A \subseteq J_{k,a}$, so $(i, j) \in A(T_{k,a})$. Thus $T_{k,a}[\alpha_0]$ is a transitive (hence acyclic) tournament, showing $\beta(T_{k,a}) \ge k + 1$. Once we prove $\beta(T_{k,a}) \le k + 1$, it follows that $\alpha_0$ is a maximal acyclic set, and by cyclic symmetry (vertex-transitivity) every $\alpha_j = \{j, j + 1, \dots, j + k\} \pmod n$ belongs to $E(H_1(T_{k,a}))$, giving $\Lambda_{n, k+1} \subseteq H_1(T_{k,a})$.

To show $\beta(T_{k,a}) \le k + 1$, let $U \subseteq \mathbb{Z}_n$ be any acyclic vertex set. Since $T_{k,a}[U]$ is a finite transitive tournament, it has a unique source. By vertex-transitivity we may assume $0$ is the source of $U$. Then $U' := U \setminus \{0\} \subseteq N^+(0) = J_{k,a} = A \cup B$, and it suffices to prove $|U'| \le k$.

If $U' \cap B = \emptyset$ (which includes the case $a = 0$), then $U' \subseteq A$, so $|U'| \le |A| = k$.

Assume now that $a \ge 1$ and $U' \cap B \neq \emptyset$. Note that for any $x \in A = \{1, \dots, k\}$ and $y = m + v \in B$ (with $1 \le v \le a$), using $m = k + a$, the integer $y - x = k + a + v - x$ satisfies:
- If $v \le x \le v + a - 1$, then $k + 1 \le y - x \le k + a = m$, so $y - x \in C \subseteq -J_{k,a}$, hence $(y, x) \in A(T_{k,a})$.
- If $v + a \le x \le k$, then $a + v \le y - x \le k$, and since $a + v \ge 2 > 0$, we have $y - x \in A \subseteq J_{k,a}$, hence $(x, y) \in A(T_{k,a})$.

Also observe that $k \ge 2a$ gives $v + a - 1 \le 2a - 1 \le k - 1 < k$ for every $v \in \{1, \dots, a\}$.

Let $v_{\min} = \min\{v \in \{1, \dots, a\} : m + v \in U'\}$ and $v_{\max} = \max\{v \in \{1, \dots, a\} : m + v \in U'\}$. Since $U' \cap B \subseteq \{m + v_{\min}, \dots, m + v_{\max}\}$, we have $|U' \cap B| \le v_{\max} - v_{\min} + 1$. Set $I_1 = \{v_{\min}, \dots, v_{\min} + a - 1\} \subseteq A$.

- **Subcase 1:** $U' \cap I_1 \neq \emptyset$. Choose $x_0 \in U' \cap I_1$. For any $x' \in \{v_{\min} + a, \dots, k\}$, we have:
  - $(m + v_{\min}, x_0) \in A(T_{k,a})$ (since $v_{\min} \le x_0 \le v_{\min} + a - 1$),
  - $(x_0, x') \in A(T_{k,a})$ (since $1 \le x' - x_0 \le k - 1$, so $x' - x_0 \in A \subseteq J_{k,a}$),
  - $(x', m + v_{\min}) \in A(T_{k,a})$ (since $v_{\min} + a \le x' \le k$).

  Hence $(m + v_{\min}, x_0, x')$ is a directed $3$-cycle, so $x' \notin U'$ because $U$ is acyclic. Therefore $U' \cap A \subseteq \{1, \dots, v_{\min} + a - 1\}$, giving $|U' \cap A| \le v_{\min} + a - 1$. Using $v_{\max} \le a$, we get $|U' \cap B| \le a - v_{\min} + 1$, and thus
  $$|U'| = |U' \cap A| + |U' \cap B| \le (v_{\min} + a - 1) + (a - v_{\min} + 1) = 2a \le k.$$

- **Subcase 2:** $U' \cap I_1 = \emptyset$. Consider the interval $I_2 = \{v_{\min} + a, \dots, v_{\max} + a - 1\}$ (empty if $v_{\max} = v_{\min}$). Since $v_{\max} \le a$ and $k \ge 2a$, we have $v_{\max} + a - 1 \le 2a - 1 < k$, so $I_2 \subseteq A$. If $v_{\max} > v_{\min}$, then for any $x \in I_2$:
  - $(m + v_{\min}, m + v_{\max}) \in A(T_{k,a})$ (since $1 \le v_{\max} - v_{\min} \le a - 1 < k$, so $v_{\max} - v_{\min} \in A \subseteq J_{k,a}$),
  - $(m + v_{\max}, x) \in A(T_{k,a})$ (since $x \ge v_{\min} + a \ge a + 1 > v_{\max}$ and $x \le v_{\max} + a - 1$),
  - $(x, m + v_{\min}) \in A(T_{k,a})$ (since $v_{\min} + a \le x \le k$).

  Hence $(m + v_{\min}, m + v_{\max}, x)$ is a directed $3$-cycle, so $x \notin U'$. Combining $U' \cap I_1 = \emptyset$ and $U' \cap I_2 = \emptyset$, the set $U' \cap A$ is disjoint from $I_1 \cup I_2 = \{v_{\min}, \dots, v_{\max} + a - 1\} \subseteq A$, which has cardinality $v_{\max} - v_{\min} + a$ (this holds equally when $v_{\max} = v_{\min}$, where $I_1 \cup I_2 = I_1$ has size $a$). Therefore
  $$|U'| = |U' \cap A| + |U' \cap B| \le \bigl(k - (v_{\max} - v_{\min} + a)\bigr) + (v_{\max} - v_{\min} + 1) = k - a + 1 \le k.$$

In all cases $|U'| \le k$, so $|U| \le k + 1$. $\square$

---

## 4. Proof of the Theorem (Conjecture 24)

First observe that for every $s \ge 2$, the set $\mathcal{F}_{b(s), s}$ contains infinitely many circulant tournaments of pairwise distinct orders: for $s = 2$ this is (F4) with $r = b(2) = 2$; inductively, given infinitely many $\alpha \in \mathcal{F}_{b(s-1), s-1}$ of pairwise distinct orders, the compositions $\overrightarrow{C}_3[\alpha]$ are circulant tournaments of pairwise distinct orders $3|V(\alpha)|$ by (F1), satisfy $\operatorname{dc}(\overrightarrow{C}_3[\alpha]) = \lceil 3 b(s-1) / 2 \rceil = b(s)$ by Lemma 1 (since $\beta(\overrightarrow{C}_3) = 2$ and $\Lambda_{3,2} \subseteq H_1(\overrightarrow{C}_3)$), and satisfy $\vec{\omega}_3(\overrightarrow{C}_3[\alpha]) = 2 + (s - 1) - 1 = s$ by (F2)–(F3).

Also note the general composition step: if $k \ge 2$, $0 \le a \le \lfloor k/2 \rfloor$, and $\mathcal{F}_{q, s-1}$ contains infinitely many circulant tournaments of pairwise distinct orders (with $q \ge 2$), then the family
$$\mathcal{G} = \{T_{k,a}[\alpha] : \alpha \in \mathcal{F}_{q, s-1}\}$$
consists of circulant tournaments of pairwise distinct orders $(2k + 2a + 1)|V(\alpha)|$ by (F1), satisfies
$$\vec{\omega}_3(T_{k,a}[\alpha]) = \vec{\omega}_3(T_{k,a}) + \vec{\omega}_3(\alpha) - 1 = 2 + (s - 1) - 1 = s$$
by (F2), (F3), and Lemma 2, and satisfies
$$\operatorname{dc}(T_{k,a}[\alpha]) = \left\lceil \frac{q(2k + 2a + 1)}{k + 1} \right\rceil$$
by Lemmas 1 and 3. In particular, when $k = 2q - 1$ (which satisfies $k \ge 2$ for every $q \ge 2$) and $0 \le a \le q - 1$ (which satisfies $2a \le 2q - 2 < k$, hence $0 \le a \le \lfloor k/2 \rfloor$), we have $k + 1 = 2q$ and $2k + 2a + 1 = 4q + 2a - 1$, so
$$q(2k + 2a + 1) = q(4q + 2a - 1) = (2q)(2q + a) - q.$$
Since $0 < q < 2q$, this gives
$$\operatorname{dc}(T_{2q-1, a}[\alpha]) = \left\lceil \frac{(2q)(2q + a) - q}{2q} \right\rceil = 2q + a.$$

We now prove by induction on $s \ge 3$ that for every integer $R \ge 2b(s - 1) - 1$, the set $\mathcal{F}_{R,s}$ contains infinitely many circulant tournaments of pairwise distinct orders.

**Base case $s = 3$.** Here $b(2) = 2$ and $2b(2) - 1 = 3$. Let $R \ge 3$.
- If $R = 3$: take $\{\overrightarrow{C}_3[\alpha] : \alpha \in \mathcal{F}_{2,2}\}$ (using the infinite subset of pairwise distinct orders from (F4)). By (F1)–(F3) and Lemma 1, each member is a circulant tournament with $\vec{\omega}_3 = 2 + 2 - 1 = 3$ and $\operatorname{dc} = \lceil 2 \cdot 3 / 2 \rceil = 3$, with pairwise distinct orders $3|V(\alpha)|$.
- If $R \ge 4$: set $q = \lfloor R/2 \rfloor \ge 2$ and $a = R - 2q \in \{0, 1\}$. Since $a \le 1 \le q - 1$, applying the construction above with $T_{2q-1, a}$ to the infinite subset of $\mathcal{F}_{q,2}$ from (F4) yields infinitely many circulant tournaments of pairwise distinct orders in $\mathcal{F}_{2q+a, 3} = \mathcal{F}_{R,3}$.

(Together with $b(3) = 3$, this gives $B(3) = 3 = 2b(2) - 1$.)

**Inductive step.** Let $s \ge 4$, and assume that for every integer $q \ge 2b(s - 2) - 1$, the set $\mathcal{F}_{q, s-1}$ contains infinitely many circulant tournaments of pairwise distinct orders. Set $r = b(s - 1)$. Since $s \ge 4$, we have $r = D_{s-2} \ge D_2 = 3$. Let $R \ge 2r - 1$ be any integer.

- **Case 1: $R = 2r - 1$.** Take $k = r - 1 \ge 2$ and $a = 0$, and apply $T_{r-1, 0}$ to the infinite subset of pairwise distinct orders in $\mathcal{F}_{r, s-1} = \mathcal{F}_{b(s-1), s-1}$. Here $k + 1 = r$ and $2k + 2a + 1 = 2r - 1$, so by Lemmas 1–3 and (F1)–(F3), every $T_{r-1, 0}[\alpha]$ lies in $\mathcal{F}_{R,s}$ with $\operatorname{dc} = \lceil r(2r - 1)/r \rceil = 2r - 1 = R$, and the orders $(2r - 1)|V(\alpha)|$ are pairwise distinct.

- **Case 2: $2r \le R \le 3r - 1$.** Write $a = R - 2r$, so $0 \le a \le r - 1$. Applying the construction above with $q = r$ and $T_{2r-1, a}$ to the infinite subset of pairwise distinct orders in $\mathcal{F}_{r, s-1} = \mathcal{F}_{b(s-1), s-1}$ yields infinitely many circulant tournaments of pairwise distinct orders in $\mathcal{F}_{2r+a, s} = \mathcal{F}_{R,s}$.

- **Case 3: $R \ge 3r$.** Set $q = \lfloor R/2 \rfloor$ and $a = R - 2q \in \{0, 1\}$. Since $r = b(s - 1) = \lceil \tfrac{3}{2} b(s - 2) \rceil$, we have $3b(s - 2) \le 2r$, and since $2q \ge R - 1 \ge 3r - 1$, we obtain
  $$6q - 6(2b(s - 2) - 1) = 6q - 12b(s - 2) + 6 \ge (9r - 3) - 8r + 6 = r + 3 > 0.$$
  Thus $q > 2b(s - 2) - 1$, and also $q \ge \lfloor 3 \cdot 3 / 2 \rfloor = 4 \ge 2$, so $a \le 1 \le q - 1$. By the induction hypothesis, $\mathcal{F}_{q, s-1}$ contains infinitely many circulant tournaments of pairwise distinct orders. Applying the construction above with $T_{2q-1, a}$ to this subset yields infinitely many circulant tournaments of pairwise distinct orders in $\mathcal{F}_{2q+a, s} = \mathcal{F}_{R,s}$.

This completes the induction. Therefore, for every $s \ge 3$, the least positive integer $B(s)$ such that $\mathcal{F}_{R,s}$ is infinite for all $R \ge B(s)$ satisfies $B(s) \le 2b(s - 1) - 1$, proving Conjecture 24. Finally, by (F5), $\widetilde{\mathcal{F}}_{R,s} = \mathcal{F}_{R,s}$ for every pair $(R, s)$, so the exact same bound holds for acyclic disconnection $\vec{\omega}$. $\square$

---

## 5. Remarks

1. **Table entry $B(7) = 25$ on p. 14 of Llano–Olsen (2017):** Our theorem yields $B(7) \le 2b(6) - 1 = 23$ (for instance, $T_{11,0}[\mathcal{F}_{12,6}] \subseteq \mathcal{F}_{23,7}$ and $T_{23,0}[\mathcal{F}_{12,6}] \subseteq \mathcal{F}_{24,7}$). In fact, even the paper's own Proposition 21(iii)–(iv) already gives $\{\overrightarrow{C}_3[\alpha] : \alpha \in \mathcal{F}_{15,6}\} \subseteq \mathcal{F}_{23,7}$ and $\{\overrightarrow{C}_3[\alpha] : \alpha \in \mathcal{F}_{16,6}\} \subseteq \mathcal{F}_{24,7}$ because $\mathcal{F}_{r,6}$ is infinite for all $r \ge 14$.
2. **Relation to $W_1$ and Lemma 17:** For $a = 1$, $T_{k,1} = \overrightarrow{C}_{2k+3}\langle k + 1 \rangle$ is the tournament denoted $W_1$ in Section 4 (p. 10) of Llano–Olsen (2017), used there only when the inner dichromatic number has the form $qk + q + 1$. Note also that Lemma 17 of Llano–Olsen (2017) contains a small index typo at $m = 2$, where $\overrightarrow{C}_5\langle 1 \rangle \cong \overrightarrow{C}_5\langle\emptyset\rangle$ has $\beta = 3 \neq m - 1 = 1$; our proof bypasses Lemma 17 and Corollary 18 completely.

---

## Scope and Non-Claims

- Proves Conjecture 24 ($B(s) \le 2b(s - 1) - 1$ for all $s \ge 3$) for circulant tournaments and both $\vec{\omega}_3$ and $\vec{\omega}$, using published results (F1)–(F5) cited directly in Llano–Olsen (2017).
- Does **not** determine the exact minimum $B(s)$ for $s \ge 5$, nor whether $B(s) = b(s)$ for $s \ge 6$ (e.g., $\mathcal{F}_{13,6}$ is not resolved here, since $T_{k,a}$ always has $|V(T_{k,a})|/\beta(T_{k,a}) \ge 5/3$ while $13/8 < 5/3$).
- Does **not** address non-circulant regular tournaments.
- [verify.py](verify.py) validates finite instances, exact integer arithmetic, explicit Lemma 1 colorings, and mutation checks; it is not a formal proof-assistant development.
