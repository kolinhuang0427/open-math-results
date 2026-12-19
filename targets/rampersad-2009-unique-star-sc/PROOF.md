# Exact State Complexity of Unique Star (Refuting Sharpness of Theorem 3 for $k \ge 3$)

**Primary-source statement** (N. Rampersad, B. Ravikumar, N. Santean, and J. Shallit, *"A Study on Unique Rational Operations"*, IU South Bend `TR-20071222-1` (2007) / *Theoret. Comput. Sci.* 410 (2009), pp. 2431–2441, Definition 2, Theorem 3, Section 7; also Gao–Moreira–Reis–Yu, `arXiv:1509.03254v1` (2015), Section 4.2, lines `1472–1474`):

For a language $L \subseteq \Sigma^*$, its *unique star* is
$$L^\circ := \{\varepsilon\} \cup \{ w \in \Sigma^+ \mid \exists!\, t \ge 1,\; \exists!\, (u_1, \dots, u_t) \in (L \setminus \{\varepsilon\})^t \text{ with } w = u_1 \cdots u_t \}.$$
(Note that $L^\circ = (L \setminus \{\varepsilon\})^\circ$.) Theorem 3 states: if $L \setminus \{\varepsilon\}$ is accepted by a complete DFA $A = (Q, \Sigma, \delta, q_0, F)$ with $|Q| = m$ and $|F| = k$, then $\mathrm{sc}(L^\circ) \le U(m, k)$, where
$$U(m, k) := 3^{m-1} + (k + 2) 3^{m-k-1} - (2^{m-1} + 2^{m-k-1} - 2).$$
Because $\varepsilon \notin L(A) = L \setminus \{\varepsilon\}$, we necessarily have $q_0 \notin F$, so for any nonempty $L \setminus \{\varepsilon\}$ we have $m \ge 2$ and $1 \le k \le m - 1$.

---

## Main Theorem

For all integers $m \ge 2$ and $1 \le k \le m - 1$, define
$$f(m, k) := U(m, k) - \sum_{j = m - k + 2}^{m - 1} \binom{m - 1}{j} 2^{m - 1 - j}$$
(where the empty sum for $k \in \{1, 2\}$ is $0$). Then:

1. **(Improved universal upper bound):** For every language $L$ such that $L \setminus \{\varepsilon\}$ is accepted by a complete DFA of $m$ states with $k$ final states,
   $$\mathrm{sc}(L^\circ) \le f(m, k).$$
   In particular, $U(m, k)$ is **not** sharp whenever $m \ge 4$ and $3 \le k \le m - 1$ (e.g., $f(4, 3) = 24 < 25 = U(4, 3)$, $f(5, 4) = 63 < 72 = U(5, 4)$, $f(6, 5) = 168 < 219 = U(6, 5)$). At $k = m - 1$,
   $$f(m, m - 1) = m + 2 + (m - 1)(m + 2) 2^{m - 4} = \Theta(m^2 2^m) = o(3^m),$$
   which is exponentially smaller than $U(m, m - 1) = 3^{m-1} - 2^{m-1} + m + 2 = \Theta(3^m)$.
2. **(Exact sharpness for all $m \ge 2, 1 \le k \le m - 1$):** There exists a minimal complete DFA $A$ of $m$ states with $k$ final states (and $q_0 \notin F$) such that $\mathrm{sc}(L(A)^\circ) = f(m, k)$. In particular, $U(m, k)$ is sharp if and only if $k \in \{1, 2\}$.

*(Note: For $k = 0$, $L \setminus \{\varepsilon\} = \emptyset$, so $L^\circ = \{\varepsilon\}$ has $\mathrm{sc} = 2$.)*

---

## 1. The Multiplicity DFA $B$ and Proof of the Upper Bound $f(m, k)$

Let $A = (Q, \Sigma, \delta, 0, F)$ be a complete DFA accepting $L \setminus \{\varepsilon\}$, with $Q = \{0, \dots, m - 1\}$, $0 \notin F$, and $|F| = k$ ($1 \le k \le m - 1$). On $\{0, 1, 2\}$ write $x \oplus y := \min(x + y, 2)$; write $e_r \in \{0, 1, 2\}^m$ for the $r$-th standard basis vector. For $v \in \{0, 1, 2\}^m$, set
$$S_k(v) := \bigoplus_{r \in F} v_r = \min\!\Big(2, \sum_{r \in F} v_r\Big), \qquad g_1(v) := |\{r \in \{1, \dots, m - 1\} : v_r = 1\}|.$$

Recall the DFA $B = (V \cup \{\mathrm{init}\}, \Sigma, \delta_B, \mathrm{init}, F_B)$ from the proof of Theorem 3, where $V := \{0, 1, 2\}^m$, $F_B := \{\mathrm{init}\} \cup \{v \in V : S_k(v) = 1\}$, and for $a \in \Sigma$:
- $\delta_B(\mathrm{init}, a) := e_{\delta(0, a)} \oplus \mathbf{1}_{\delta(0, a) \in F} e_0$;
- for $v \in V$, letting $v'_r := \bigoplus_{j : \delta(j, a) = r} v_j$ (empty sum $= 0$), set $\delta_B(v, a) := v' \oplus S_k(v') e_0$.

By induction on $|w|$, for every $w \in \Sigma^+$ with $\delta_B(\mathrm{init}, w) = v$, each entry $v_r$ equals $\min(2, N_r(w))$, where $N_r(w)$ is the number of factorizations $w = u_1 \cdots u_t z$ with $t \ge 0$, $u_1, \dots, u_t \in L \setminus \{\varepsilon\}$, and $z \in \Sigma^*$ such that $\delta(0, z) = r$ and either $z \ne \varepsilon$ or $t \ge 1$ (equivalently, $(t, z) \ne (0, \varepsilon)$). For $|w| = 1$, say $w = a \in \Sigma$, the factorizations are $(t=0, z=a)$ (contributing $1$ at $r = \delta(0, a)$) and, iff $a \in L \setminus \{\varepsilon\}$ (i.e., $\delta(0, a) \in F$), $(t=1, u_1=a, z=\varepsilon)$ (contributing $1$ at $r = 0$), matching $\delta_B(\mathrm{init}, a)$. For the step $w \mapsto wa$, appending $a$ sends each factorization $(u_1, \dots, u_t, z)$ with $\delta(0, z) = j$ to $(u_1, \dots, u_t, za)$ ending at $\delta(j, a)$; whenever $\delta(j, a) \in F$, we have $za \in L \setminus \{\varepsilon\}$ (since $|za| \ge 1$), yielding one additional factorization $(u_1, \dots, u_t, za, \varepsilon)$ ending at $r = 0$. Since $\oplus$ is associative, commutative, and satisfies $\min(2, \sum_j \min(2, c_j)) = \min(2, \sum_j c_j)$, this yields $\delta_B(v, a) = v' \oplus S_k(v') e_0$. In particular, $S_k(v)$ equals the number of factorizations of $w \in \Sigma^+$ into words of $L \setminus \{\varepsilon\}$, capped at $2$ (corresponding to $z' = \varepsilon$ after closing off the last factor in $F$), so $L(B) = L^\circ$.

**Invariants of reachable states in $V$.**
1. *(Theorem 3 invariant)* Every reachable $v \in V$ is nonzero and satisfies $v_0 \ge S_k(v)$ (immediate from the transition rule, since $S_k(v')$ is added into coordinate $0$ and $A$ is complete).
2. *(Sink equivalence)* Every $v \in V \cap \{0, 2\}^m$ is rejecting (since $S_k(v) \in \{0, 2\}$) and transitions only into $V \cap \{0, 2\}^m$ (since $\{0, 2\}$ is closed under $\oplus$). Hence all reachable vectors in $V \cap \{0, 2\}^m$ are equivalent to a single dead state `sink`.
3. *(New invariant)* **Every reachable $v \in V$ satisfies $g_1(v) \le m - k + 1$.**
   - *Base case:* For any $a \in \Sigma$, $\delta_B(\mathrm{init}, a) = e_{\delta(0,a)} \oplus \mathbf{1}_{\delta(0,a) \in F} e_0$ has at most one nonzero coordinate in $\{1, \dots, m - 1\}$, so $g_1(\delta_B(\mathrm{init}, a)) \le 1 < 2 \le m - k + 1$ (as $k \le m - 1$).
   - *Inductive step:* Let $s \in V$ be reachable with $g_1(s) \le m - k + 1$, let $a \in \Sigma$, and let $v = \delta_B(s, a) = v' \oplus S_k(v') e_0$. Since adding $S_k(v') e_0$ affects only coordinate $0$, we have $g_1(v) = g_1(v')$. Each $r \in \{1, \dots, m - 1\}$ with $v'_r = 1$ satisfies $\bigoplus_{j : \delta(j, a) = r} s_j = 1$, which implies there is a unique $j_r \in Q$ with $\delta(j_r, a) = r$ and $s_{j_r} = 1$. These preimages $j_r$ are pairwise distinct, so
     $$g_1(v) = g_1(v') \le |\{j \in Q : s_j = 1\}|.$$
     - If $s_0 = 2$, then $0 \notin \{j \in Q : s_j = 1\}$, so $|\{j \in Q : s_j = 1\}| = g_1(s) \le m - k + 1$.
     - If $s_0 \le 1$, then by invariant 1, $S_k(s) \le s_0 \le 1$, so $|\{j \in F : s_j = 1\}| \le 1$. Since $|Q \setminus F| = m - k$, it follows that $|\{j \in Q : s_j = 1\}| \le (m - k) + 1 = m - k + 1$.

   In both cases $g_1(v) \le m - k + 1$, completing the induction.

**Counting.** Let $\mathcal{S} \subseteq V$ denote the set of all non-sink valid vectors:
$$\mathcal{S} := \{ v \in \{0, 1, 2\}^m \setminus \{0, 2\}^m : v_0 \ge S_k(v) \text{ and } g_1(v) \le m - k + 1 \}.$$
As in Theorem 3, the set $\mathcal{S}_0 := \{v \in \{0,1,2\}^m \setminus \{0,2\}^m : v_0 \ge S_k(v)\}$ has cardinality $U(m, k) - 2$:
- $S_k(v) = 0$: $3^{m-k} - 2^{m-k}$ vectors (all vectors in $\{0,1,2\}^{m-k} \setminus \{0,2\}^{m-k}$, extended by $0$ on $F$);
- $S_k(v) = 1$: $2 k \cdot 3^{m-k-1}$ vectors ($v_0 \in \{1, 2\}$, $k$ choices of a single $1$ in $F$ with remaining $F$-entries $0$, and $3^{m-k-1}$ choices on $(Q \setminus F) \setminus \{0\}$; none lies in $\{0,2\}^m$);
- $S_k(v) = 2$: $(3^k - k - 1) 3^{m-k-1} - (2^k - 1) 2^{m-k-1}$ vectors ($v_0 = 2$, $3^{m-k-1}$ choices on $(Q \setminus F)\setminus\{0\}$, $3^k - k - 1$ choices on $F$ with sum $\ge 2$, minus the $(2^k - 1) 2^{m-k-1}$ vectors in $\{0,2\}^m$).
Adding these plus $2$ (for `init` and `sink`) yields
$$2 + (3^{m-k} - 2^{m-k}) + 2k \cdot 3^{m-k-1} + (3^k - k - 1)3^{m-k-1} - (2^k - 1)2^{m-k-1} = 3^{m-1} + (k + 2)3^{m-k-1} - (2^{m-1} + 2^{m-k-1} - 2) = U(m, k).$$

Now count $\mathcal{S}_0 \setminus \mathcal{S}$: a vector $v \in \{0,1,2\}^m$ with $g_1(v) = j \ge m - k + 2$ has $j$ ones in $\{1, \dots, m - 1\}$; since $|(Q \setminus F) \setminus \{0\}| = m - k - 1$, at least $j - (m - k - 1) \ge 3$ of those ones lie in $F$. Thus automatically $S_k(v) = 2$ and $v \notin \{0, 2\}^m$. Hence $v \in \mathcal{S}_0$ iff $v_0 = 2$. For each $j \in \{m - k + 2, \dots, m - 1\}$, there are $\binom{m-1}{j}$ choices for the $j$ positions equal to $1$ and $2^{m-1-j}$ choices in $\{0, 2\}$ for the remaining $m - 1 - j$ positions of $\{1, \dots, m - 1\}$. Therefore
$$|\mathcal{S}_0 \setminus \mathcal{S}| = \sum_{j = m - k + 2}^{m - 1} \binom{m - 1}{j} 2^{m - 1 - j},$$
and thus $\mathrm{sc}(L^\circ) \le |\mathcal{S}| + 2 = f(m, k)$.

When $m \ge 4$ and $3 \le k \le m - 1$, we have $m - k + 2 \le m - 1$, so the sum is strictly positive (the $j = m - 1$ term alone is $1$, corresponding to $(2, 1, \dots, 1)$). When $k = m - 1$, $m - k + 2 = 3$, and by the binomial theorem:
$$\sum_{j=3}^{m-1} \binom{m-1}{j} 2^{m-1-j} = 3^{m-1} - 2^{m-1} - (m-1)2^{m-2} - \binom{m-1}{2} 2^{m-3},$$
giving $f(m, m-1) = (3^{m-1} - 2^{m-1} + m + 2) - \big(3^{m-1} - 2^{m-1} - (m-1)2^{m-2} - \binom{m-1}{2}2^{m-3}\big) = m + 2 + (m-1)(m+2)2^{m-4}$. This proves Part 1. $\square$

---

## 2. Sharpness: The Minimal Witness Family $D_{m,k}$

For $m \ge 2$ and $1 \le k \le m - 1$, let $Q = \{0, \dots, m - 1\}$, $q_0 = 0$, $F := \{m - k, \dots, m - 1\}$, and $N := Q \setminus (F \cup \{0\}) = \{1, \dots, m - k - 1\}$ (so $|N| = m - k - 1$ and $|F| = k$). Let
$$\Sigma := \{\mathrm{id}, c\} \cup \{e_{i \to j} : i, j \in Q,\; i \ne j\},$$
where $\mathrm{id}$ is the identity map, $c(i) = (i + 1) \bmod m$, and $e_{i \to j}(i) = j$ with $e_{i \to j}(r) = r$ for all $r \ne i$.

**Minimality of $D_{m,k}$.** Every state $i$ is reached from $0$ by $c^i$. Since $F = \{m-k, \dots, m-1\}$ is a proper nonempty cyclic interval in $\mathbb{Z}_m$, its unique element $m - k$ with $(x - 1) \bmod m \notin F$ prevents any nonzero cyclic shift from fixing $F$; hence for any distinct $p, q \in Q$, some power $c^t$ maps exactly one of $p, q$ into $F$. Thus $D_{m,k}$ is a minimal complete DFA with $m$ states and $k$ final states (and $0 \notin F$).

We prove that in the automaton $B$ for $L(D_{m,k})^\circ$, every state in $\{\mathrm{init}, \mathrm{sink}\} \cup \mathcal{S}$ is reachable from $\mathrm{init}$ and all states in $\{\mathrm{init}, \mathrm{sink}\} \cup \mathcal{S}$ are pairwise distinguishable. (Throughout, $v \in V$ is written as $(v_0, v_N, v_F)$ when convenient, and we fix $t^* := m - 1 \in F$.)

### 2.1. Reachability of $\{\mathrm{init}, \mathrm{sink}\} \cup \mathcal{S}$

First, `init` is reached by $\varepsilon$, and $e_0 = \delta_B(\mathrm{init}, \mathrm{id})$.

- **Group 1: All $v \in \mathcal{S}$ with $S_k(v) = 0$ (i.e., $v_F = \mathbf{0}$).**
  1. For any $v_N \in \{0,1,2\}^N$, the state $(1, v_N, \mathbf{0})$ is reachable from $e_0 = (1, \mathbf{0}, \mathbf{0})$: for each $r \in N$, the 2-letter word $e_{0 \to t^*} e_{t^* \to r}$ maps any $(1, u_N, \mathbf{0})$ to $(1, u_N \oplus e_r, \mathbf{0})$ (the first letter sends $1$ from $0$ to $t^* \in F$, giving $S_k = 1$ and restoring $v_0 = 1$; the second letter moves that $1$ from $t^*$ into $r \in N$, restoring $v_F = \mathbf{0}$ and preserving $v_0 = 1$). Applying $(e_{0 \to t^*} e_{t^* \to r})^{v_r}$ for all $r \in N$ reaches $(1, v_N, \mathbf{0})$.
  2. For any $v_N \in \{0,1,2\}^N$ with $v_N \notin \{0, 2\}^N$ (i.e., $(2, v_N, \mathbf{0}) \in \mathcal{S}$), applying $e_{0 \to t^*} e_{t^* \to 0}$ to $(1, v_N, \mathbf{0})$ gives $(1, v_N, e_{t^*}) \mapsto (2, v_N, \mathbf{0})$.
  3. For any $v_N \in \{0,1,2\}^N$ with $v_N \notin \{0, 2\}^N$ (so $v_r \ge 1$ for some $r \in N$), let $u_N$ be obtained from $v_N$ by replacing $v_r$ with $v_r - 1 \in \{0, 1\}$. Applying $e_{0 \to r}$ to the reachable state $(1, u_N, \mathbf{0})$ yields $(0, v_N, \mathbf{0})$.

  Also, `sink` is reachable: apply $e_{0 \to t^*} e_{t^* \to 0}$ to $e_0 = (1, \mathbf{0}, \mathbf{0})$ to reach $(2, \mathbf{0}, \mathbf{0}) \in V \cap \{0, 2\}^m$.

- **Group 2: All $v \in \mathcal{S}$ with $S_k(v) = 1$ (so $v_0 \in \{1, 2\}$ and $v_F = e_t$ for some $t \in F$).**
  1. From $(1, v_N, \mathbf{0})$ (Group 1), applying $e_{0 \to t}$ moves $1$ from $0$ to $t \in F$, giving $S_k = 1$ and restoring coordinate $0$ to $1$, yielding $(1, v_N, e_t)$.
  2. From $(1, v_N, e_t)$, applying $\mathrm{id}$ adds $S_k = 1$ to coordinate $0$, yielding $(2, v_N, e_t)$.

- **Group 3: All $v \in \mathcal{S}$ with $S_k(v) = 2$ (so $v_0 = 2$, $v \notin \{0, 2\}^m$, and $g_1(v) \le m - k + 1 = |N| + 2$).**
  We induct on $c_2(v) := |\{r \in \{1, \dots, m - 1\} : v_r = 2\}|$.

  - *Base case $c_2(v) = 0$:* All entries of $v_N$ and $v_F$ lie in $\{0, 1\}$. Let $A := \{r \in N : v_r = 1\}$ and $B := \{r \in F : v_r = 1\}$, so $|B| \ge 2$ (since $S_k(v) = 2$) and $|A| + |B| = g_1(v) \le |N| + 2$, i.e., $|B| - 2 \le |N \setminus A|$.
    - If $|B| - 1 \le |N \setminus A|$, pick $t_1 \in B$, choose a subset $S \subseteq N \setminus A$ of size $|B| - 1$, and fix a bijection $\pi : S \to B \setminus \{t_1\}$. Start from $(1, \mathbf{1}_{A \cup S}, e_{t_1})$ (Group 2), and apply $e_{j \to \pi(j)}$ successively for each $j \in S$. Each letter empties $j \in S$ and sets $\pi(j) \in B \setminus \{t_1\}$ to $1$ while keeping all of $A$ and $\{t_1\}$ equal to $1$. Since $|B| - 1 \ge 1$, after the first letter (and every subsequent letter) at least two positions in $F$ equal $1$, so $S_k = 2$ and coordinate $0$ becomes and stays $2$. At the end we reach $(2, \mathbf{1}_A, \mathbf{1}_B) = v$.
    - If $|B| - 1 > |N \setminus A|$, then $|B| - 2 = |N \setminus A|$. Pick distinct $t_1, t_2 \in B$ and fix a bijection $\pi : N \setminus A \to B \setminus \{t_1, t_2\}$. Start from $(1, \mathbf{1}_N, e_{t_1})$ (Group 2). First apply $e_{0 \to t_2}$, moving $1$ from $0$ to $t_2 \in F$; now $F$ has ones at $\{t_1, t_2\}$, so $S_k = 2$ and coordinate $0$ becomes $2$, yielding $(2, \mathbf{1}_N, e_{t_1} + e_{t_2})$. Then apply $e_{j \to \pi(j)}$ successively for each $j \in N \setminus A$; each leaves coordinate $0$ at $2$ (since $t_1, t_2$ remain $1$, so $S_k = 2$) and transfers $1$ from $j$ to $\pi(j)$, reaching $(2, \mathbf{1}_A, \mathbf{1}_B) = v$.

  - *Inductive step $c_2(v) \ge 1$:* Pick any $t \in \{1, \dots, m - 1\}$ with $v_t = 2$, and let $v'$ be obtained from $v$ by changing coordinate $t$ from $2$ to $0$. Note that $v'_0 = 2 \ge S_k(v')$, $v' \notin \{0, 2\}^m$ (since $v \notin \{0, 2\}^m$ and changing a $2$ to $0$ preserves all $1$s), $g_1(v') = g_1(v) \le m - k + 1$, and $c_2(v') = c_2(v) - 1$. Thus $v' \in \mathcal{S}$, so $v'$ is reachable (by Group 1 if $S_k(v') = 0$, by Group 2 if $S_k(v') = 1$, or by the induction hypothesis if $S_k(v') = 2$). Now apply $e_{0 \to t}$ to $v'$: since $v'_0 = 2$ and $v'_t = 0$, the vector $v''$ before adding $S_k$ agrees with $v$ on all coordinates $\{1, \dots, m - 1\}$ (in particular $v''_t = 2$), and satisfies $S_k(v'') = S_k(v) = 2$, so coordinate $0$ is reset to $2$. Hence $\delta_B(v', e_{0 \to t}) = v$.

Thus all states in $\{\mathrm{init}, \mathrm{sink}\} \cup \mathcal{S}$ are reachable.

### 2.2. Pairwise distinguishability of $\{\mathrm{init}, \mathrm{sink}\} \cup \mathcal{S}$

First observe that `sink` accepts no words ($\emptyset$), whereas every other state accepts at least one word:
- `init` accepts $\varepsilon$;
- for any $v \in \mathcal{S}$, pick $j \in Q$ with $v_j = 1$ (exists since $v \notin \{0, 2\}^m$):
  - if $j \in F$, applying $\prod_{r \in F \setminus \{j\}} e_{r \to 0}$ (in any order) clears all other coordinates of $F$ while leaving $v_j = 1$, producing $S_k = 1$ (accepting);
  - if $j \in N$, applying $(\prod_{r \in F} e_{r \to 0})\, e_{j \to t^*}$ clears $F$ and then moves $v_j = 1$ to $t^* \in F$, producing $S_k = 1$ (accepting);
  - if $j = 0$, then $S_k(v) \le v_0 = 1$: if $S_k(v) = 1$, $v$ accepts $\varepsilon$; if $S_k(v) = 0$, applying $e_{0 \to t^*}$ moves $v_0 = 1$ to $t^* \in F$, producing $S_k = 1$ (accepting).

Hence `sink` is distinguishable from every state in $\{\mathrm{init}\} \cup \mathcal{S}$.

Next, distinguish `init` from any $v \in \mathcal{S}$:
- if $S_k(v) \ne 1$, then $\varepsilon$ distinguishes `init` (accepts) from $v$ (rejects);
- if $S_k(v) = 1$, then $\delta_B(\mathrm{init}, \mathrm{id}) = e_0$ has $S_k(e_0) = 0$ (rejects), whereas $\delta_B(v, \mathrm{id}) = (2, v_N, v_F)$ still has $S_k = 1$ (accepts). Thus $\mathrm{id}$ distinguishes `init` from $v$.

Finally, let $v, w \in \mathcal{S}$ be distinct, and pick $j \in Q$ with $v_j \ne w_j$. Note that any two states $(x, y)$ where one lies in $\mathcal{S}$ and the other is `sink` are already distinguishable by the argument above.

- **Case 1: $1 \in \{v_j, w_j\}$.**
  - *If $j \in F$:* Apply $W := \prod_{r \in F \setminus \{j\}} e_{r \to 0}$ (in any order). This zeroes every entry of $F \setminus \{j\}$ and leaves coordinate $j$ untouched, so the resulting states have $S_k = v_j$ and $S_k = w_j$. Since exactly one equals $1$, $W$ distinguishes $v$ from $w$.
  - *If $j \in N$:* Apply $W := (\prod_{r \in F} e_{r \to 0})\, e_{j \to t^*}$. This zeroes $F$ without altering $N$ and then places $v_j, w_j$ as the sole nonzero entry of $F$ (at $t^*$), giving $S_k = v_j$ and $S_k = w_j$. Since exactly one equals $1$, $W$ distinguishes $v$ from $w$.
  - *If $j = 0$:* Swapping if needed, assume $v_0 = 1$ and $w_0 \in \{0, 2\}$. Note $S_k(v) \le v_0 = 1$.
    - If $S_k(v) \ne S_k(w)$ and $1 \in \{S_k(v), S_k(w)\}$, then $\varepsilon$ distinguishes $v$ from $w$.
    - If $w_0 = 0$: then $S_k(w) = 0$ (since $w \in \mathcal{S}$), so the only remaining subcase is $S_k(v) = S_k(w) = 0$. Applying $e_{0 \to t^*}$ gives $S_k = 1$ for $v$ (accepts) and $S_k = 0$ for $w$ (rejects).
    - If $w_0 = 2$ and $S_k(v) = 0$ (with $S_k(w) \in \{0, 2\}$): applying $e_{0 \to t^*}$ moves $v_0 = 1$ into $F = \mathbf{0}$ (giving $S_k = 1$, accepts), while moving $w_0 = 2$ into $F$ (giving $S_k = 2$, rejects).
    - If $w_0 = 2$ and $S_k(v) = S_k(w) = 1$: let $t_v, t_w \in F$ be the unique positions where $v_{t_v} = 1$ and $w_{t_w} = 1$ (all other entries of $F$ are $0$). If $t_v \ne t_w$, then $v_{t_v} = 1 \ne 0 = w_{t_v}$ with $t_v \in F$, already handled by the "$j \in F$" case. Thus assume $t_v = t_w =: t$.
      - If $m = 2$ (so $k = 1$, $F = \{1\}$): then $v = (1, 1)$ and $w = (2, 1)$. Reading $c$ yields $\delta_B((1, 1), c) = (1, 1) \oplus e_0 = (2, 1)$ (accepts) and $\delta_B((2, 1), c) = (1, 2) \oplus 2 e_0 = (2, 2)$ (rejects).
      - If $m \ge 3$ and $k = 1$ (so $F = \{t^*\}$, $1 \in N$): reading $e_{t^* \to 1} e_{0 \to t^*}$ first clears $F$ without changing coordinate $0$ (leaving $v'_0 = 1, w'_0 = 2$ and $v'_F = w'_F = \mathbf{0}$), and then moves coordinate $0$ into $t^* \in F$, giving $S_k = 1$ (accepts) for $v$ and $S_k = 2$ (rejects) for $w$.
      - If $m \ge 3$ and $k \ge 2$: pick $t' \in F \setminus \{t\}$. Reading $e_{0 \to t'} e_{t \to 0}$ first moves coordinate $0$ into $t' \in F$ (giving $v'_{t'} = 1, w'_{t'} = 2$ while keeping $v'_t = w'_t = 1$ and all other entries of $F$ equal to $0$), and then clears coordinate $t$ into $0$, leaving $t'$ as the sole nonzero entry of $F$, with values $1$ (accepts) for $v$ and $2$ (rejects) for $w$.

- **Case 2: $\{v_j, w_j\} = \{0, 2\}$.**
  Swapping if needed, assume $v_j = 0$ and $w_j = 2$. Since $v \in \mathcal{S}$ is non-sink, there exists $i \in Q$ with $v_i = 1$; clearly $i \ne j$. If $w_i \ne 1$, then $1 \in \{v_i, w_i\}$ and Case 1 applies directly. Otherwise $v_i = w_i = 1$. Apply $e_{i \to j}$ to both $v$ and $w$:
  - If $j \ge 1$, then adding $S_k e_0$ does not affect coordinate $j$, so the resulting vectors $v' := \delta_B(v, e_{i \to j})$ and $w' := \delta_B(w, e_{i \to j})$ satisfy $v'_j = 0 \oplus 1 = 1$ and $w'_j = 2 \oplus 1 = 2$. Note $v'$ is non-sink (as $v'_j = 1$); if $w'$ is sink then $v'$ and $w'$ are already distinguishable, and otherwise Case 1 applies at coordinate $j$.
  - If $j = 0$, then $v_0 = 0$ forces $S_k(v) = 0$ (i.e., $v_F = \mathbf{0}$), so necessarily $i \in N$. Applying $e_{i \to 0}$ leaves $v'_F = \mathbf{0}$ (hence $S_k(v') = 0$, no bonus at $0$), yielding $v'_0 = 0 \oplus 1 = 1$ and $w'_0 = 2 \oplus 1 = 2$. Again $v'$ is non-sink (as $v'_0 = 1$); if $w'$ is sink then $v'$ and $w'$ are already distinguishable, and otherwise Case 1 applies at coordinate $0$.

Every pair of distinct states in $\{\mathrm{init}, \mathrm{sink}\} \cup \mathcal{S}$ is distinguishable. Therefore $\mathrm{sc}(L(D_{m,k})^\circ) = |\mathcal{S}| + 2 = f(m, k)$. $\square$

---

## 3. Verification

Run `.venv/bin/python targets/rampersad-2009-unique-star-sc/verify.py` (pure Python stdlib, exact integer arithmetic, zero floats). It checks:
1. Agreement of the DFA $B$ with the exact brute-force definition of $L(A)^\circ$ (enumerating all factorizations into $L(A) \setminus \{\varepsilon\}$) on all words up to length $5$ for $(m, k) \in \{(2, 1), (3, 1), (3, 2), (4, 3)\}$ (restricted to a 3-letter sub-DFA for speed where $|\Sigma|$ is large).
2. Minimality of $D_{m,k}$, exact reachability, exact invariant $g_1(v) \le m - k + 1$, exact minimized state count $\mathrm{sc}(L(D_{m,k})^\circ) = f(m, k)$ for ALL $m \in \{2, 3, 4, 5, 6\}$ and ALL $1 \le k \le m - 1$ (confirming strict gap $U(m,k) - f(m,k) > 0$ for all $k \ge 3$, and closed form $f(m, m-1) = m + 2 + (m-1)(m+2)2^{m-4}$).
3. Exhaustive check over ALL $4^4 = 256$ transformations in $T_4$ for $(m, k) = (4, 3)$ confirming $\mathrm{sc} \le 24 = f(4, 3) < 25 = U(4, 3)$, and direct verification of every constructive reachability and distinguishing word in Section 2 on $(m, k) \in \{(2,1), (3,1), (3,2), (4,1), (4,2), (4,3)\}$.
