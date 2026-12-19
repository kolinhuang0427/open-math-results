# Sharpness of the State Complexity Bound for Unique Concatenation

**Primary-source statement** (N. Rampersad, B. Ravikumar, N. Santean, and J. Shallit, *"A Study on Unique Rational Operations"*, IU South Bend `TR-20071222-1` (2007) / *Theoret. Comput. Sci.* 410 (2009), pp. 2431–2441, Definition 1, Theorem 2, Section 7; also Gao–Moreira–Reis–Yu, `arXiv:1509.03254v1` (2015), Section 4.2, lines `1464–1467`):

For languages $L_1, L_2 \subseteq \Sigma^*$, their *unique concatenation* is
$$L_1 \circ L_2 := \{ w \in \Sigma^* \mid \exists!\, (u, v) \in L_1 \times L_2 \text{ with } w = uv \}.$$
Given complete minimal DFAs $A_1 = (Q_1, \Sigma, \delta_1, q_{0,1}, F_1)$ with $|Q_1| = m$, $|F_1| = k$, and $A_2 = (Q_2, \Sigma, \delta_2, q_{0,2}, F_2)$ with $|Q_2| = n$, Theorem 2 proves
$$\mathrm{sc}(L(A_1) \circ L(A_2)) \le m 3^n - k 3^{n-1}.$$
Here $\mathrm{sc}(L)$ denotes the number of states of the minimal complete DFA accepting $L$. For a minimal complete DFA $A_1$ accepting a nonempty language, $1 \le k \le m - 1$ whenever $m \ge 2$, and $k = 1$ when $m = 1$ (where $L(A_1) = \Sigma^*$).

---

## Theorem

Let $m, n, k$ be positive integers with $1 \le k \le m - 1$ if $m \ge 2$, and $k = 1$ if $m = 1$.

1. **($n \ge 2$, all valid $m, k$):** There exist minimal complete DFAs $A_1$ ($m$ states, $k$ final) and $A_2$ ($n$ states, $1$ final) over a common finite alphabet $\Sigma$ such that
   $$\mathrm{sc}(L(A_1) \circ L(A_2)) = m 3^n - k 3^{n-1}.$$
   Specifically, $|\Sigma| = k + 2$ suffices when $m \ge 2$ (in particular, $|\Sigma| = 3$ when $k = 1$), and $|\Sigma| = n + 1$ suffices when $m = k = 1$.
2. **($n = 1$, boundary cases):**
   - If $m = k = n = 1$, then $\Sigma^* \circ \Sigma^* = \{\varepsilon\}$ has $\mathrm{sc} = 2 = 1 \cdot 3^1 - 1 \cdot 3^0$.
   - If $m \ge 2$, $n = 1$, and $1 \le k \le m - 1$, then $\mathrm{sc}(L(A_1) \circ L(A_2)) \le 2m - k + 1 < 3m - k$, and this sharper bound is tight (over an alphabet of size $1$ for $k = 1$, and size $m + k - 1$ for $k \ge 2$).
3. **(Alphabet-size necessity for $m \ge 2, n \ge 2$):** Any pair of complete DFAs $(A_1, A_2)$ over $\Sigma$ with $|Q_1| = m$, $|F_1| = k$, $|Q_2| = n$ achieving $\mathrm{sc}(L(A_1) \circ L(A_2)) = m 3^n - k 3^{n-1}$ satisfies $|\Sigma| \ge \lceil (k - 1)/(m - k) \rceil$ (and $|\Sigma| \ge \lceil k/(m - k) \rceil$ if $q_{0,1} \notin F_1$). Thus a growing alphabet is necessary as $k/(m-k) \to \infty$.

*(For the excluded cases: if $k = 0$, $L_1 = \emptyset$ gives $m = 1$ and $\mathrm{sc}(\emptyset \circ L_2) = 1 < 3^n$; if $k = m \ge 2$, $A_1$ is not minimal since $L(A_1) = \Sigma^*$.)*

---

## 1. The Product-Multiplicity DFA $C$

Given complete DFAs $A_1 = (Q_1, \Sigma, \delta_1, 0, F_1)$ ($Q_1 = \{0,\dots,m-1\}$, $|F_1|=k$) and $A_2 = (Q_2, \Sigma, \delta_2, 0, F_2)$ ($Q_2 = \{0,\dots,n-1\}$, $F_2 = \{n-1\}$), let $x \oplus y := \min(x + y, 2)$ on $\{0, 1, 2\}$, and write $e_j \in \{0,1,2\}^n$ for the vector with $1$ at index $j$ and $0$ elsewhere. Define the complete DFA $C = (Q_C, \Sigma, \delta_C, q_C, F_C)$ by:
- $Q_C := \{ (p, v) \in Q_1 \times \{0,1,2\}^n : p \in F_1 \implies v_0 \ge 1 \}$, so $|Q_C| = m 3^n - k 3^{n-1}$;
- $q_C := (0, e_0)$ if $0 \in F_1$, and $q_C := (0, \mathbf{0})$ if $0 \notin F_1$;
- for $(p, v) \in Q_C$ and $\sigma \in \Sigma$, let $p' := \delta_1(p, \sigma)$, let $u_r := \bigoplus_{j : \delta_2(j, \sigma) = r} v_j$ for each $r \in Q_2$ (empty sum $= 0$), and set
  $$\delta_C((p, v), \sigma) := \begin{cases} (p', u \oplus e_0) & \text{if } p' \in F_1,\\ (p', u) & \text{if } p' \notin F_1; \end{cases}$$
- $F_C := \{ (p, v) \in Q_C : v_{n-1} = 1 \}$ (since $F_2 = \{n-1\}$).

**Invariant.** By induction on $|w|$, for every $w \in \Sigma^*$, writing $\delta_C(q_C, w) = (p, v)$, we have $p = \delta_1(0, w)$ and for every $r \in Q_2$,
$$v_r = \min\!\big(2,\; |\{ u \text{ prefix of } w : u \in L(A_1) \text{ and } \delta_2(0, u^{-1}w) = r \}|\big).$$
For $w = \varepsilon$, the only prefix is $\varepsilon$, giving $e_0$ if $0 \in F_1$ and $\mathbf{0}$ otherwise. For the step $w \mapsto w\sigma$, a prefix $u$ of $w\sigma$ is either a prefix of $w$ (whose remainder transitions via $\sigma$ from $j = \delta_2(0, u^{-1}w)$ to $\delta_2(j, \sigma)$) or $u = w\sigma$ itself (which lies in $L(A_1)$ iff $p' = \delta_1(0, w\sigma) \in F_1$, contributing $1$ at $r = 0$). Since $\oplus$ is associative, commutative, and satisfies $\min(2, \sum_i \min(2, c_i)) = \min(2, \sum_i c_i)$, the formula holds.

Setting $r = n - 1$ shows $L(C) = L(A_1) \circ L(A_2)$. To prove $\mathrm{sc}(L(A_1) \circ L(A_2)) = |Q_C|$, it suffices to show that every state in $Q_C$ is reachable from $q_C$ and that all pairs of distinct states in $Q_C$ are distinguishable.

---

## 2. Case 1: $m \ge 2$, $n \ge 2$, and $1 \le k \le m - 1$

Let $Q_1 = \{0,\dots,m-1\}$, $F_1 := \{m-k, \dots, m-1\}$, $Q_2 = \{0,\dots,n-1\}$, $F_2 := \{n-1\}$, and
$$\Sigma := \{a, b, c\} \cup \{e_r : r \in F_1 \setminus \{m-k\}\}$$
(so $|\Sigma| = k + 2$; in particular, $\Sigma = \{a, b, c\}$ when $k = 1$). Define the transitions of $A_1$ and $A_2$ by:

| Letter | $\delta_1$ on $Q_1$ | $\delta_2$ on $Q_2$ |
| :---: | :--- | :--- |
| $a$ | $i \mapsto (i + 1) \bmod m$ | $\mathrm{id}$ |
| $b$ | $\mathrm{id}$ | $j \mapsto (j + 1) \bmod n$ |
| $c$ | $\mathrm{id}$ | $0 \mapsto 1$, and $j \mapsto j$ for $j \ge 1$ |
| $e_r$ ($r \in F_1 \setminus \{m-k\}$) | $0 \mapsto r$, and $i \mapsto i$ for $i \ge 1$ | $\mathrm{id}$ |

Thus, on any state $(p, v) \in Q_C$:
- $\delta_C((p, v), a) = (p', v \oplus \mathbf{1}_{p' \in F_1} e_0)$, where $p' = (p + 1) \bmod m$.
- $\delta_C((p, v), b) = (p, (v_{n-1}, v_0, v_1, \dots, v_{n-2}) \oplus \mathbf{1}_{p \in F_1} e_0)$.
- $\delta_C((p, v), c) = (p, (0, v_0 \oplus v_1, v_2, \dots, v_{n-1}) \oplus \mathbf{1}_{p \in F_1} e_0)$ (well-defined since $n \ge 2$). In particular, the $0$-th coordinate of $\delta_C((p, v), c)$ equals $\mathbf{1}_{p \in F_1}$, independently of $v$.
- For $p = 0$ and $r \in F_1 \setminus \{m-k\}$, $\delta_C((0, v), e_r) = (r, v \oplus e_0)$.

### 2.1. Minimality of $A_1$ and $A_2$
Every state $i \in Q_1$ is reached from $0$ by $a^i$, and every $j \in Q_2$ is reached from $0$ by $b^j$.
- In $A_1$, since $F_1 = \{m-k, \dots, m-1\}$ satisfies $1 \le k \le m - 1$, $m - k$ is the unique element $x \in F_1$ with $(x - 1) \bmod m \notin F_1$. For any distinct $p, q \in Q_1$, the nonzero shift $d := (q - p) \bmod m$ cannot preserve this unique element, so $F_1 + d \ne F_1$ in $\mathbb{Z}_m$. Hence there exists $x \in F_1$ with $(x + d) \bmod m \notin F_1$; setting $t := (x - p) \bmod m$ gives $\delta_1(p, a^t) = x \in F_1$ and $\delta_1(q, a^t) = (x + d) \bmod m \notin F_1$.
- In $A_2$, for distinct $i, j \in Q_2$, the word $b^{(n-1-i) \bmod n}$ maps $i$ to $n - 1 \in F_2$ and $j$ to a state outside $F_2$.

Thus $A_1$ and $A_2$ are minimal complete DFAs with $m$ ($k$ final) and $n$ ($1$ final) states.

### 2.2. Reachability of all $m 3^n - k 3^{n-1}$ states of $C$
Since $0 \notin F_1$, the start state is $q_C = (0, \mathbf{0})$. Define
$$w_+ := \begin{cases} a^m & \text{if } k = 1,\\ e_{m-1} a & \text{if } k \ge 2. \end{cases}$$
(When $k \ge 2$, $m - 1 \in F_1 \setminus \{m-k\}$, so $e_{m-1} \in \Sigma$.) For every $v \in \{0,1,2\}^n$, we have $\delta_C((0, v), w_+) = (0, v \oplus e_0)$:
- if $k = 1$, $a^m$ moves $0 \to 1 \to \dots \to m - 2$ (all outside $F_1$), then $m - 1 \in F_1$ (adding $e_0$), then $0 \notin F_1$ (adding $\mathbf{0}$);
- if $k \ge 2$, $e_{m-1}$ maps $(0, v) \mapsto (m - 1, v \oplus e_0)$, and $a$ maps $m - 1 \mapsto 0 \notin F_1$ (adding $\mathbf{0}$).

1. **Every $(0, v)$ with $v \in \{0,1,2\}^n$ is reachable:** Apply the word
   $$w_+^{v_{n-1}}\, b\, w_+^{v_{n-2}}\, b\, \cdots\, b\, w_+^{v_1}\, b\, w_+^{v_0}$$
   to $q_C = (0, \mathbf{0})$. By induction on $s = 0, 1, \dots, n - 1$, after reading $w_+^{v_{n-1}} b \cdots b w_+^{v_{n-1-s}}$ the automaton is in state $(0, (v_{n-1-s}, \dots, v_{n-1}, 0, \dots, 0))$: for $s = 0$, $w_+^{v_{n-1}}$ adds $v_{n-1} \in \{0,1,2\}$ to coordinate $0$; at each step, $b$ shifts the vector right by one position (fixing $p = 0 \notin F_1$ and placing $0$ in coordinate $0$), and $w_+^{v_{n-1-s}}$ adds $v_{n-1-s}$ into coordinate $0$ without modifying coordinates $1, \dots, n - 1$. At $s = n - 1$, we reach $(0, v)$.
2. **Every $(p, v) \in Q_C$ with $p \in Q_1 \setminus F_1 = \{0, \dots, m - k - 1\}$ is reachable:** Apply $a^p$ to $(0, v)$. The states $1, \dots, p$ all lie outside $F_1$, so $\delta_C((0, v), a^p) = (p, v)$.
3. **Every $(p, v) \in Q_C$ with $p \in F_1 = \{m - k, \dots, m - 1\}$ is reachable:** By definition of $Q_C$, $v_0 \ge 1$. Let $v' := (v_0 - 1, v_1, \dots, v_{n-1}) \in \{0,1,2\}^n$, so $v' \oplus e_0 = v$. From the reachable state $(0, v')$:
   - if $p = m - k$, reading $a^{m-k}$ visits $1, \dots, m - k - 1 \notin F_1$ and ends at $m - k \in F_1$, reaching $(m - k, v' \oplus e_0) = (p, v)$;
   - if $p \in F_1 \setminus \{m-k\}$, reading $e_p$ maps $(0, v')$ directly to $(p, v' \oplus e_0) = (p, v)$.

Hence all $m 3^n - k 3^{n-1}$ states in $Q_C$ are reachable.

### 2.3. Pairwise distinguishability of all states of $C$
Let $(p, v)$ and $(q, w)$ be two distinct states in $Q_C$.

- **Case A: $p \ne q$.**
  By Section 2.1 (swapping $(p, v)$ and $(q, w)$ if needed), there exists $r \in \{0, \dots, m-1\}$ such that $(p + r) \bmod m \in F_1$ and $(q + r) \bmod m \notin F_1$. Set $s := (r - 1) \bmod m$, $p' := (p + s) \bmod m$, and $q' := (q + s) \bmod m$, so that $\delta_1(p', a) = (p + r) \bmod m \in F_1$ and $\delta_1(q', a) = (q + r) \bmod m \notin F_1$.

  Applying $a^s c$ to $(p, v)$ and $(q, w)$ brings them to $(p', u)$ and $(q', u')$ with $u_0 = \mathbf{1}_{p' \in F_1}$ and $u'_0 = \mathbf{1}_{q' \in F_1}$ (since $n \ge 2$, the old $0$-th coordinate is shifted to position $1 \ne 0$).
  - If $\mathbf{1}_{p' \in F_1} \ne \mathbf{1}_{q' \in F_1}$, then $\{u_0, u'_0\} = \{0, 1\}$. Reading $b^{n-1}$ moves the entry originally at coordinate $0$ through positions $1, 2, \dots, n - 1$ without ever landing on coordinate $0$, so even if the first-component state lies in $F_1$, that entry is never incremented. Hence $a^s c b^{n-1}$ yields final $(n-1)$-th coordinates $u_0$ and $u'_0$ (i.e., $\{0, 1\}$), distinguishing $(p, v)$ from $(q, w)$.
  - If $\mathbf{1}_{p' \in F_1} = \mathbf{1}_{q' \in F_1}$, then $u_0 = u'_0 = \beta \in \{0, 1\}$. Reading $a$ maps $(p', u)$ and $(q', u')$ to states whose $0$-th coordinates are $\beta \oplus 1$ (since $\delta_1(p', a) \in F_1$) and $\beta$ (since $\delta_1(q', a) \notin F_1$), respectively. This pair is $(1, 0)$ when $\beta = 0$ and $(2, 1)$ when $\beta = 1$; in both cases, exactly one entry equals $1$. Reading $b^{n-1}$ then moves coordinate $0$ through $1, 2, \dots, n - 1$ without landing on coordinate $0$, leaving those values unchanged at coordinate $n - 1$. Thus $a^s c a b^{n-1}$ distinguishes $(p, v)$ from $(q, w)$.

- **Case B: $p = q$ and $v \ne w$.**
  Choose $j \in \{0, \dots, n - 1\}$ with $v_j \ne w_j$.
  - If $1 \in \{v_j, w_j\}$, apply $b^{(n-1-j) \bmod n}$. As the tracked entry moves along $j, j+1, \dots, n - 1$ (never wrapping through $0$), its value is untouched even if $p \in F_1$, so coordinate $n - 1$ receives $v_j$ and $w_j$. Since exactly one of them equals $1$, $b^{(n-1-j) \bmod n}$ distinguishes $(p, v)$ from $(p, w)$.
  - Otherwise $\{v_j, w_j\} = \{0, 2\}$; swapping if needed, assume $v_j = 0$ and $w_j = 2$.
    - If $p \in F_1$, then necessarily $j \ge 1$ (since $(p, v) \in Q_C$ requires $v_0 \ge 1$). Apply $b^{2n - 1 - j} = b^{n - j} b^{n - 1}$: during $b^{n - j}$, the tracked entry moves through $j+1, \dots, n-1$ (unchanged) and lands at $0$ on the last step, receiving $+1$ (so $0 \mapsto 1$ and $2 \mapsto 2$); during $b^{n - 1}$, it moves through $1, \dots, n-1$ (unchanged) and arrives at $n - 1$ with values $1$ and $2$, distinguishing $(p, v)$ from $(p, w)$.
    - If $p \notin F_1$ (so $0 \le p \le m - k - 1$), apply $b^{(-j) \bmod n}$ to move coordinate $j$ to coordinate $0$ without any addition, obtaining $(p, v')$ and $(p, w')$ with $v'_0 = 0$ and $w'_0 = 2$. Now apply $a^{m - k - p}$: starting from $p$, the visited states are $p + 1, \dots, m - k - 1 \notin F_1$ and finally $m - k \in F_1$, adding exactly $1$ to coordinate $0$. Hence $v'_0$ becomes $0 \oplus 1 = 1$ and $w'_0$ becomes $2 \oplus 1 = 2$. Finally, $b^{n - 1}$ moves coordinate $0$ through $1, \dots, n - 1$ without hitting $0$, leaving values $1$ and $2$ at coordinate $n - 1$ and distinguishing $(p, v)$ from $(p, w)$.

Therefore every pair of distinct states in $Q_C$ is distinguishable, so $\mathrm{sc}(L(A_1) \circ L(A_2)) = m 3^n - k 3^{n-1}$. $\square$

---

## 3. Case 2: $m = 1$, $k = 1$, and $n \ge 2$

Let $Q_1 = \{0\}$, $F_1 = \{0\}$, $Q_2 = \{0,\dots,n-1\}$, $F_2 = \{n-1\}$, and $\Sigma := \{a, b\} \cup \{f_1, \dots, f_{n-1}\}$ (size $n + 1$). Every letter fixes $0 \in Q_1$ (so $L(A_1) = \Sigma^*$); on $Q_2$:
- $\delta_2(\cdot, a) = \mathrm{id}$;
- $\delta_2(j, b) = (j + 1) \bmod n$;
- for each $r \in \{1, \dots, n - 1\}$, $\delta_2(0, f_r) = r$ and $\delta_2(j, f_r) = j$ for $j \ge 1$.

Clearly $A_1$ is minimal ($m=1, k=1$) and $A_2$ is minimal ($n$ states, via powers of $b$). Here $Q_C = \{(0, v) : v \in \{1, 2\} \times \{0, 1, 2\}^{n-1}\}$ has size $2 \cdot 3^{n-1} = 1 \cdot 3^n - 1 \cdot 3^{n-1}$, start state $q_C = (0, e_0)$, and $F_C = \{(0, v) : v_{n-1} = 1\}$.

- **Reachability:** For any $v = (v_0, v_1, \dots, v_{n-1}) \in \{1,2\} \times \{0,1,2\}^{n-1}$, applying $f_1^{v_1} f_2^{v_2} \cdots f_{n-1}^{v_{n-1}} a^{v_0 - 1}$ to $(0, e_0)$ reaches $(0, v)$: each $f_r$ maps $(0, u)$ to $(0, u')$ with $u'_0 = 1$, $u'_r = u_r \oplus u_0$, and $u'_j = u_j$ for $j \notin \{0, r\}$, so when $u_0 = 1$ and $u_r = 0$, $f_r^{v_r}$ sets position $r$ to $v_r$ while preserving $u_0 = 1$ and all other coordinates; finally $a^{v_0 - 1}$ adds $v_0 - 1 \in \{0,1\}$ to position $0$ without altering positions $1, \dots, n - 1$.
- **Distinguishability:** Let $(0, v) \ne (0, w)$ in $Q_C$, differing at index $j \in \{0, \dots, n - 1\}$.
  - If $1 \in \{v_j, w_j\}$, apply $b^{(n-1-j) \bmod n}$: the entry at $j$ shifts through $j+1, \dots, n - 1$ without hitting $0$, arriving unchanged at $n - 1$ and distinguishing the two states.
  - Otherwise $\{v_j, w_j\} = \{0, 2\}$ (so $j \ge 1$, since $v_0, w_0 \ge 1$). Apply $b^{2n - 1 - j} = b^{n - j} b^{n - 1}$: during $b^{n - j}$, the entry at $j$ passes through $j + 1, \dots, n - 1$ (unchanged) and lands at $0$ on the last step, receiving $+1$ (so $0 \mapsto 1$ and $2 \mapsto 2$); during the subsequent $b^{n - 1}$, it passes through $1, \dots, n - 1$ (unchanged) and arrives at $n - 1$ with values $1$ and $2$. Hence $b^{2n - 1 - j}$ distinguishes $(0, v)$ from $(0, w)$.

Thus $\mathrm{sc}(L(A_1) \circ L(A_2)) = 2 \cdot 3^{n-1} = 1 \cdot 3^n - 1 \cdot 3^{n-1}$. $\square$

---

## 4. Boundary Case $n = 1$ and Alphabet-Size Lower Bound

### 4.1. $n = 1$
- If $m = k = n = 1$, then $L_1 = L_2 = \Sigma^*$, so $L_1 \circ L_2 = \{\varepsilon\}$ (every nonempty word has $|w| + 1 \ge 2$ factorizations), giving $\mathrm{sc} = 2 = 1 \cdot 3^1 - 1 \cdot 3^0$.
- If $m \ge 2$, $n = 1$, and $1 \le k \le m - 1$: if $L_2 = \emptyset$, $\mathrm{sc} = 1$; if $L_2 = \Sigma^*$, then in $C$ every state has scalar $v \in \{0, 1, 2\}$, and all $m$ states $(p, 2)$ remain at $v = 2$ forever and reject, so they merge into one dead state. This leaves at most $(m - k) + m + 1 = 2m - k + 1 < 3m - k$ states. This sharper bound is tight:
  - For $k = 1$, take $Q_1 = \{0,\dots,m-1\}$, $F_1 = \{m-1\}$, $\Sigma = \{a\}$, $\delta_1(i, a) = (i+1)\bmod m$, and $L_2 = \Sigma^*$. From $(0, 0)$ we reach $(p, 0)$ ($0 \le p \le m-2$) via $a^p$, $(m-1, 1)$ via $a^{m-1}$, $(p, 1)$ ($0 \le p \le m-2$) via $a^{m + p}$, and the dead state via $a^{2m-1}$. The dead state rejects $\Sigma^*$; every $(p, 1)$ accepts $\varepsilon$ and has shortest rejected word $a^{m-1-p}$ for $0 \le p \le m-2$ (lengths $1, \dots, m - 1$) and $a^m$ for $p = m - 1$ (length $m$); every $(p, 0)$ rejects $\varepsilon$ and has shortest accepted word $a^{m-1-p}$ (distinct lengths $1, \dots, m-1$). Hence $\mathrm{sc} = 2m$.
  - For $k \ge 2$, take $Q_1 = \{0,\dots,m-1\}$, $F_1 = \{m-k, \dots, m-1\}$, $L_2 = \Sigma^*$, and $\Sigma = \{a\} \cup \{e_r : r \in F_1 \setminus \{m-k\}\} \cup \{d_r : 1 \le r \le m-1\}$ (size $m + k - 1$), where $a, e_r$ are as in Section 2 and $d_r$ maps $r \mapsto m - k$ and all other states to $0$. Then $A_1$ is minimal, all $2m - k + 1$ states are reachable (using $a^p$, $e_r$, $w_+ = e_{m-1}a$, and $w_+^2$), and they are pairwise distinguishable: the dead state rejects $\Sigma^*$; $(p, 1)$ accepts $\varepsilon$ while $(p, 0)$ rejects $\varepsilon$; for distinct $p, q \in Q_1$ with $q \ge 1$, $d_q$ sends $(q, 0) \mapsto (m-k, 1)$ (accepts $\varepsilon$) and $(p, 0) \mapsto (0, 0)$ (rejects $\varepsilon$), and sends $(q, 1) \mapsto (m-k, 2)$ (rejects $\varepsilon$) and $(p, 1) \mapsto (0, 1)$ (accepts $\varepsilon$). Hence $\mathrm{sc} = 2m - k + 1$.

### 4.2. Necessity of a growing alphabet for $m \ge 2, n \ge 2, 1 \le k \le m - 1$
Suppose complete DFAs $A_1, A_2$ over $\Sigma$ with $|Q_1|=m$, $|F_1|=k$, $|Q_2|=n$ achieve $\mathrm{sc}(L(A_1) \circ L(A_2)) = m 3^n - k 3^{n-1}$. Then every state $(p, e_0)$ with $p \in F_1$ must be reachable from $q_C$. If $(p, e_0) = \delta_C((p', v'), \sigma)$ for some $(p', v') \in Q_C$ and $\sigma \in \Sigma$, then because $p \in F_1$, the vector $u$ obtained by pushing $v'$ through $\delta_2(\cdot, \sigma)$ must satisfy $u \oplus e_0 = e_0$, forcing $u = \mathbf{0}$. By completeness of $A_2$, $v' = \mathbf{0}$, which forces $p' \in Q_1 \setminus F_1$ by definition of $Q_C$. Therefore every $p \in F_1$ (except possibly $p = q_{0,1}$, when $q_{0,1} \in F_1$ so $(q_{0,1}, e_0) = q_C$) lies in $\delta_1((Q_1 \setminus F_1) \times \Sigma)$. Counting pairs yields
$$|\Sigma|(m - k) \ge \begin{cases} k & \text{if } q_{0,1} \notin F_1,\\ k - 1 & \text{if } q_{0,1} \in F_1, \end{cases}$$
so $|\Sigma| \ge \lceil (k - 1)/(m - k) \rceil$ in general (and $|\Sigma| \ge \lceil k/(m - k) \rceil$ when $q_{0,1} \notin F_1$).

---

## 5. Verification

Run `.venv/bin/python targets/rampersad-2009-unique-catenation-sc/verify.py` (pure Python stdlib, exact integer arithmetic, zero floats). It checks brute-force language agreement with the definition of $L_1 \circ L_2$, minimality of $A_1, A_2$, exact reachability and minimized state counts for Cases 1, 2, and $n = 1$, and all constructive reachability and distinguishing word formulas in Sections 2 and 3.
