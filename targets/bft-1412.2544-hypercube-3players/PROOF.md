# Proof: $(0^d, 0^{d-1}1, 1^d)$ Is a Pure Nash Equilibrium for 3 Players on $H_d$ ($d \ge 1$)

## 1. Definitions (`arXiv:1412.2544v3`, §1.3)

For $d \ge 1$, the $d$-dimensional hypercube $H_d = (V, E)$ has vertex set $V = \{0, 1\}^d$ and edges between vertices at Hamming distance $\Delta(u, v) := |\{e \in [d] : u_e \ne v_e\}| = 1$ (so $\mathrm{dist}_{H_d}(u, v) = \Delta(u, v)$).

In the $3$-player competitive diffusion game on $H_d$, a strategy profile is a triple $p = (q_1, q_2, q_3) \in V^3$. At time $t = 0$, any vertex chosen by a unique player $i$ receives color $i$, any vertex chosen by two or more players is permanently removed (standoff), and all other vertices are uncolored. At each round $t + 1$, every uncolored vertex with at least one colored neighbor receives color $i$ if all its colored neighbors have color $i$, and is permanently removed otherwise. The process terminates once no color changes. Player $i$'s payoff $U_i(p)$ is the final number of vertices of color $i$. A profile $p$ is a *pure Nash equilibrium* if $U_i(p_{-i}, q) \le U_i(p)$ for every $i \in \{1, 2, 3\}$ and every $q \in V$.

For any profile $p = (q_1, q_2, q_3)$ and player $i \in \{1, 2, 3\}$, define the *strict Voronoi count*
$$V_i(p) := \bigl|\{w \in V : \Delta(q_i, w) < \Delta(q_j, w) \text{ for all } j \ne i\}\bigr|.$$

---

## 2. Main Theorem

**Theorem 1.** *For every integer $d \ge 1$, the profile $p^* := (p_1, p_2, p_3) = (0^d,\; 0^{d-1}1,\; 1^d)$ is a pure Nash equilibrium of the $3$-player competitive diffusion game on $H_d$. Writing $m := d - 1$ and $c(t) := 2^{-2t}\binom{2t}{t}$, its exact payoffs are:*
- *if $d = 2t$ is even ($t \ge 1$): $U_1(p^*) = U_2(p^*) = 2^{d-2}$ and $U_3(p^*) = 2^{d-1} - \binom{d-1}{t-1}$;*
- *if $d = 2t + 1$ is odd ($t \ge 0$): $U_1(p^*) = 2^{d-2} + \frac{1}{2}\binom{d-1}{t}$, $U_2(p^*) = 2^{d-2} - \frac{1}{2}\binom{d-1}{t}$, and $U_3(p^*) = 2^{d-1} - \binom{d-1}{t}$.*

*(Note: for $d = 1$, $p_1 = 0$, $p_2 = 1$, $p_3 = 1$, so $p_2$ and $p_3$ collide at $1$ and $U(p^*) = (1, 0, 0)$; every deviation by player $1$ to $1$ yields $0 \le 1$, and every deviation by player $2$ or $3$ to $0$ yields $0 \le 0$. Thus $p^*$ is a pure Nash equilibrium for $d = 1$ with the formula above: $2^{-1} + \frac{1}{2}\binom{0}{0} = 1$, $2^{-1} - \frac{1}{2}\binom{0}{0} = 0$, $2^0 - \binom{0}{0} = 0$!)*

---

## 3. Lemma 1 (Voronoi Domination for $d \ge 4$)

**Lemma 1.** *Let $d \ge 4$ and $p^* = (0^d, 0^{d-1}1, 1^d)$. For every $i \in \{1, 2, 3\}$ and every $q \in V$,*
$$U_i(p^*_{-i}, q) \;\le\; V_i(p^*_{-i}, q) \qquad \text{and} \qquad V_i(p^*) \;\le\; U_i(p^*).$$

*Proof.* First observe a general fact (valid for any profile $(q_1, q_2, q_3)$ on any graph): if a vertex $w$ satisfies $\Delta(q_j, w) = s < \Delta(q_r, w)$ for all $r \ne j$, then player $j$ colors $w$ at time $s$. Proof by induction on $s$: for $s = 0$, $w = q_j$ is uniquely chosen by $j$ and colored $j$ at $t = 0$. For $s \ge 1$, pick a neighbor $w'$ of $w$ with $\Delta(q_j, w') = s - 1$; by the triangle inequality, $\Delta(q_r, w') \ge \Delta(q_r, w) - 1 \ge s > s - 1$ for all $r \ne j$, so by IH player $j$ colors $w'$ at time $s - 1$. Moreover, no player $r \ne j$ can color $w$ or any neighbor of $w$ at time $\le s - 1$ (since $\Delta(q_r, w) \ge s + 1$ and every neighbor $w''$ of $w$ has $\Delta(q_r, w'') \ge s$). Hence $w$ is uncolored at time $s - 1$, sees color $j$ from $w'$, and sees no other color, so $w$ receives color $j$ at time $s$. Applying this to $p^*$ immediately gives $V_i(p^*) \le U_i(p^*)$ for all $i$.

Now fix $i \in \{1, 2, 3\}$, let $\{j, k\} = \{1, 2, 3\} \setminus \{i\}$, and consider $p = (p^*_{-i}, q)$ (so player $i$ plays $q$). If $q \in \{p_j, p_k\}$, then $q$ is removed at $t = 0$ and $U_i(p) = 0 \le V_i(p)$ trivially. Assume henceforth $q \notin \{p_j, p_k\}$. Take any vertex $w \in V$ not counted in $V_i(p)$, and set $s := \min(\Delta(p_j, w), \Delta(p_k, w)) \le \Delta(q, w)$. We show $w$ cannot receive color $i$. Since $\Delta(q, w) \ge s$, vertex $w$ cannot receive color $i$ at any time $< s$. If $s = 0$, then $w \in \{p_j, p_k\}$ is colored by $j$ or $k$ at $t = 0$. So assume $s \ge 1$. It suffices to exhibit a neighbor $w'$ of $w$ that is colored by $j$ or $k$ at time $s - 1$ (for then at time $s - 1$ vertex $w$ is either already colored/removed, or uncolored with a neighbor of color $j$ or $k$, so at time $s$ it receives color $j$ or $k$ or is removed — in every case never color $i$).

Let $A := \{e \in [d] : w_e \ne (p_j)_e\}$, $C := \{e \in [d] : w_e \ne (p_k)_e\}$, and $B := \{e \in [d] : w_e \ne q_e\}$. By the general fact above, $w' = w \oplus e$ (flipping coordinate $e$) is colored by $j$ at time $s - 1$ whenever $e \in A \setminus (C \cup B)$ and $\Delta(p_j, w) = s$ (since then $\Delta(p_j, w') = s - 1$, $\Delta(p_k, w') = \Delta(p_k, w) + 1 \ge s + 1$, and $\Delta(q, w') = \Delta(q, w) + 1 \ge s + 1$). Symmetrically, flipping $e \in C \setminus (A \cup B)$ works when $\Delta(p_k, w) = s$.

- **Case 1: $\Delta(p_j, w) \ne \Delta(p_k, w)$.** By relabeling $j \leftrightarrow k$, assume $\Delta(p_j, w) = s < \Delta(p_k, w)$, so $|A| = s < |C|$ and $|B| = \Delta(q, w) \ge s$.
  - If $A \not\subseteq B$, pick $e \in A \setminus B$. Then $w' = w \oplus e$ satisfies $\Delta(p_j, w') = s - 1$, $\Delta(p_k, w') \ge \Delta(p_k, w) - 1 \ge s > s - 1$, and $\Delta(q, w') = \Delta(q, w) + 1 \ge s + 1 > s - 1$, so $j$ colors $w'$ at time $s - 1$.
  - If $A \subseteq B$, then because $q \ne p_j$ we cannot have $A = B$, so $|B| \ge s + 1$. Pick any $e \in A$ (possible as $s \ge 1$). Then $w' = w \oplus e$ satisfies $\Delta(p_j, w') = s - 1$, $\Delta(p_k, w') \ge s > s - 1$, and $\Delta(q, w') = |B| - 1 \ge s > s - 1$, so $j$ colors $w'$ at time $s - 1$.

- **Case 2: $\Delta(p_j, w) = \Delta(p_k, w) = s$.** Then $|A| = |C| = s \le |B|$. Since $p_j \ne p_k$ and $|A| = |C|$, the symmetric difference $A \triangle C = \{e \in [d] : (p_j)_e \ne (p_k)_e\}$ is nonempty (and equals the set of coordinates where $p_j$ and $p_k$ differ, so $|A \triangle C| = \Delta(p_j, p_k)$).
  - If $|B| \ge s + 1$, pick any $e \in A \setminus C$; then $w' = w \oplus e$ satisfies $\Delta(p_j, w') = s - 1$, $\Delta(p_k, w') = s + 1 > s - 1$, and $\Delta(q, w') \ge |B| - 1 \ge s > s - 1$, so $j$ colors $w'$ at time $s - 1$.
  - If $|B| = s$ and $(A \triangle C) \not\subseteq B$, pick $e \in (A \triangle C) \setminus B$; flipping $e$ gives $\Delta(p_j, w') = s - 1$ (or $\Delta(p_k, w') = s - 1$), while the other two distances are $s + 1$, so $j$ (or $k$) colors $w'$ at time $s - 1$.
  - Finally, $|B| = s$ and $A \triangle C \subseteq B$ would force $\Delta(p_j, p_k) = |A \triangle C| \le |B| = s$. Check all three values of $i$ for $d \ge 4$:
    - $i = 3$: $\Delta(p_1, p_2) = 1$, so $\Delta(p_1, w)$ and $\Delta(p_2, w)$ have opposite parity and can never be equal (Case 2 is vacuous).
    - $i = 2$: $p_1 = 0^d$, $p_3 = 1^d$, so $\Delta(p_1, p_3) = d$, while $s = \Delta(0^d, w) = \Delta(1^d, w) = d/2 < d$. Contradiction.
    - $i = 1$: $p_2 = 0^{d-1}1$, $p_3 = 1^{d-1}1$, so $\Delta(p_2, p_3) = d - 1$. Equality $\Delta(p_2, w) = \Delta(p_3, w)$ forces $d - 1 = 2t$ even (so $d \ge 5$, hence $t \ge 2$) and the first $d - 1$ bits of $w$ to have weight $t$, giving $s \in \{t, t + 1\}$. Since $t \ge 2$, $2t > t + 1 \ge s$, so $\Delta(p_2, p_3) = 2t > s$. Contradiction.

Thus $U_i(p) \le V_i(p)$ in every case. $\square$

---

## 4. Lemma 2 (Binomial Tail Identities & Log-Convexity)

Define for every integer $t \ge 0$ the central binomial probability $c(t) := 2^{-2t}\binom{2t}{t}$. Clearly $c(0) = 1$, $0 < c(t) \le 1$, and
$$c(t + 1) = \frac{2t + 1}{2t + 2}\, c(t) < c(t),$$
so $c$ is strictly decreasing.

**Fact A (Supermultiplicativity).** *For all integers $a, b \ge 0$, $c(a)\, c(b) \le c(a + b)$.*

*Proof.* By induction on $a$: for $a = 0$, $c(0) c(b) = c(b)$. For the step $a \to a + 1$,
$$c(a + 1)\, c(b) = \frac{2a + 1}{2a + 2}\, c(a)\, c(b) \le \frac{2a + 1}{2a + 2}\, c(a + b) \le \frac{2(a + b) + 1}{2(a + b) + 2}\, c(a + b) = c(a + b + 1),$$
since $x \mapsto \frac{2x + 1}{2x + 2} = 1 - \frac{1}{2x + 2}$ is increasing on $\mathbb{Z}_{\ge 0}$. $\square$

For every integer $n \ge 0$, define the three binomial half-tail probabilities
$$p(n) := \frac{1}{2^n}\sum_{\substack{0 \le r \le n \\ 2r > n}} \binom{n}{r}, \qquad p^-(n) := \frac{1}{2^n}\sum_{\substack{0 \le r \le n \\ 2r > n + 1}} \binom{n}{r}, \qquad p^+(n) := \frac{1}{2^n}\sum_{\substack{0 \le r \le n \\ 2r \ge n}} \binom{n}{r}.$$
Using $\binom{n}{r} = \binom{n}{n - r}$, $\sum_{r=0}^n \binom{n}{r} = 2^n$, and $2\binom{2t - 1}{t} = \binom{2t}{t}$:
- For $n = 2t$ even ($t \ge 0$): $p(2t) = p^-(2t) = \dfrac{1 - c(t)}{2}$ and $p^+(2t) = \dfrac{1 + c(t)}{2}$.
- For $n = 2t - 1$ odd ($t \ge 1$): $p(2t - 1) = p^+(2t - 1) = \dfrac{1}{2}$ and $p^-(2t - 1) = \dfrac{1}{2} - c(t)$.

In particular, $0 \le p^-(n) \le p(n) \le \frac{1}{2} \le p^+(n) \le 1$ for all $n \ge 0$, and $p(n) = 1 - p^+(n)$.

**Fact B (Three Product Inequalities).** *For all integers $k, l \ge 0$ with $m := k + l$:*
1. $p^+(k)\, p^+(l) + p^-(k)\, p^-(l) \le p^+(m)$ and $2\, p(k)\, p(l) \le p^+(m)$.
2. $p(k)\bigl(p^+(l) + p^-(l)\bigr) \le p(m)$.
3. $p(k) + p^-(k) \le p(m) + p^-(m)$.

*Proof.*
1. For the second inequality, $2\, p(k)\, p(l) \le 2 \cdot \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{2} \le p^+(m)$. For the first, check the parity of $(k, l)$ (symmetric in $k, l$):
   - $k = 2a,\, l = 2b$ ($m = 2(a + b)$):
     $$\frac{(1 + c(a))(1 + c(b)) + (1 - c(a))(1 - c(b))}{4} = \frac{1 + c(a) c(b)}{2} \le \frac{1 + c(a + b)}{2} = p^+(m)$$
     by Fact A.
   - $k = 2a - 1,\, l = 2b - 1$ ($a, b \ge 1$, $m = 2(a + b - 1)$): since $c(a), c(b) \in (0, 1]$, $c(a) c(b) \le \frac{c(a) + c(b)}{2}$, so
     $$\frac{1}{4} + \left(\frac{1}{2} - c(a)\right)\left(\frac{1}{2} - c(b)\right) = \frac{1}{2} - \frac{c(a) + c(b)}{2} + c(a) c(b) \le \frac{1}{2} \le p^+(m).$$
   - $k = 2a,\, l = 2b - 1$ ($b \ge 1$, $m$ odd):
     $$\frac{1 + c(a)}{4} + \frac{1 - c(a)}{2}\left(\frac{1}{2} - c(b)\right) = \frac{1}{2} - \frac{(1 - c(a)) c(b)}{2} \le \frac{1}{2} = p^+(m),$$
     since $c(a) \le 1$ and $c(b) > 0$.
2. Note that $p^+(l) + p^-(l) = 1$ if $l$ is even, and $p^+(l) + p^-(l) = 1 - c(b)$ if $l = 2b - 1$ ($b \ge 1$).
   - If $m$ is odd, then $p(k)(p^+(l) + p^-(l)) \le \frac{1}{2} \cdot 1 = \frac{1}{2} = p(m)$.
   - If $k = 2a$ and $l = 2b$ ($m = 2(a + b)$), then $p(k) \cdot 1 = \frac{1 - c(a)}{2} \le \frac{1 - c(a + b)}{2} = p(m)$ since $c$ decreases.
   - If $k = 2a - 1$ and $l = 2b - 1$ ($a, b \ge 1$, $m = 2(a + b - 1)$), then $\frac{1}{2}(1 - c(b)) = \frac{1 - c(b)}{2} \le \frac{1 - c(a + b - 1)}{2} = p(m)$ since $b \le a + b - 1$ and $c$ decreases.
3. For every $n \ge 0$, $p(n) + p^-(n) = 1 - c(\lceil n/2 \rceil)$ (at $n = 0$: $0 + 0 = 1 - c(0) = 0$; at $n = 2t$ ($t \ge 1$): $\frac{1 - c(t)}{2} + \frac{1 - c(t)}{2} = 1 - c(t)$; at $n = 2t - 1$ ($t \ge 1$): $\frac{1}{2} + (\frac{1}{2} - c(t)) = 1 - c(t)$). Since $k \le m$ implies $\lceil k/2 \rceil \le \lceil m/2 \rceil$ and $c$ decreases, $p(k) + p^-(k) \le p(m) + p^-(m)$. $\square$

---

## 5. Proof of Theorem 1

- **Small dimensions $d \in \{1, 2, 3\}$.** For $d = 1$, verified in §2. For $d = 2$ ($H_2 = C_4$, $p^* = (00, 01, 11)$, $U(p^*) = (1, 1, 1)$) and $d = 3$ ($p^* = (000, 001, 111)$, $U(p^*) = (3, 1, 2)$), exhaustive direct propagation over all $3 \cdot 2^d$ single-player deviations confirms $U_i(p^*_{-i}, q) \le U_i(p^*)$ (verified in `verify.py`).
  *(By hand for $d = 2$: $p_1 = 00$ gets $\{00\}$ (1), $p_2 = 01$ gets $\{01\}$ (1), $p_3 = 11$ gets $\{11\}$ (1), while $10$ is a standoff between $p_1$ and $p_3$; moving any player to an opponent's vertex gives $0$, and moving to $10$ gives at most $1$ — e.g. $(10, 01, 11)$ colors $10$ for $p_1$ while $00$ and $11$ block it; $(00, 10, 11)$ colors $10$ for $p_2$ while $00$ and $11$ block it; $(00, 01, 10)$ colors $10$ for $p_3$ while $00$ and $01$ block it.)*
  *(By hand for $d = 3$: $p^* = (000, 001, 111)$ gives colors $p_1:\{000, 010, 100\}$, $p_2:\{001\}$, $p_3:\{110, 111\}$ and standoffs $\{011, 101\}$, so $U(p^*) = (3, 1, 2)$. Each deviation $q \notin \{p_j, p_k\}$ gives at most $U_i(p^*)$: by symmetry in the first two coordinates, for $i = 1$ test $q \in \{010(1), 011(2), 110(3)\}$; for $i = 2$ test $q \in \{010(1), 011(1), 110(1)\}$; for $i = 3$ test $q \in \{010(2), 011(2), 110(2)\}$; all satisfy $U_i \le U_i(p^*)$.)*

- **General dimensions $d \ge 4$.** Set $m := d - 1 \ge 3$. Write every vertex $v \in V$ as $(x, c)$ with $x \in \{0, 1\}^m$ and $c \in \{0, 1\}$, so $p_1 = (0^m, 0)$, $p_2 = (0^m, 1)$, and $p_3 = (1^m, 1)$. For any deviating vertex $q = (u, b)$ with $k := |u| \in \{0, \dots, m\}$ and $l := m - k$, parameterize $x \in \{0, 1\}^m$ by $r := |\{e \in [m] : x_e = u_e = 1\}| \in \{0, \dots, k\}$ and $s' := |\{e \in [m] : x_e = u_e = 0\}| \in \{0, \dots, l\}$. Note that $(r, s')$ has multiplicity $\binom{k}{r}\binom{l}{s'}$, and writing $s := l - s'$:
  $$\Delta(u, x) = (k - r) + (l - s'), \qquad |x| = r + (l - s'), \qquad m - |x| = (k - r) + s'.$$
  Thus:
  - $\Delta(q, (x, c)) = (k - r) + (l - s') + |b - c|$,
  - $\Delta(p_1, (x, c)) = r + (l - s') + c$,
  - $\Delta(p_2, (x, c)) = r + (l - s') + (1 - c)$,
  - $\Delta(p_3, (x, c)) = (k - r) + s' + (1 - c)$.

  By Lemma 1, it suffices to show $V_i(p^*_{-i}, q) \le V_i(p^*)$ for every $i \in \{1, 2, 3\}$ and every $q = (u, b) \in V$.

  1. **Player 1 ($i = 1$, base $q = (0^m, 0)$ with $k = 0, l = m, b = 0$):**
     - For $b = 0$: at $c = 0$, $q$ beats $p_2$ iff $2r \ge k$ and beats $p_3$ iff $2s' \ge l$; at $c = 1$, $q$ beats $p_2$ iff $2r > k + 1$ and beats $p_3$ iff $2s' > l + 1$. Since $r$ and $s'$ vary independently with weights $\binom{k}{r}$ and $\binom{l}{s'}$,
       $$\frac{V_1(p^*_{-1}, (u, 0))}{2^m} = p^+(k)\, p^+(l) + p^-(k)\, p^-(l).$$
       At $(k, l) = (0, m)$, since $p^+(0) = 1$ and $p^-(0) = 0$, this equals $p^+(m)$.
     - For $b = 1$: at both $c = 0$ and $c = 1$, $q$ beats $p_2$ iff $2r > k$ and beats $p_3$ iff $2s' > l$. Hence
       $$\frac{V_1(p^*_{-1}, (u, 1))}{2^m} = 2\, p(k)\, p(l).$$
     By Fact B(1), $V_1(p^*_{-1}, q) \le 2^m p^+(m) = V_1(p^*)$ for all $q \in V$.

  2. **Player 2 ($i = 2$, base $q = (0^m, 1)$ with $k = 0, l = m, b = 1$):**
     The automorphism $(x, c) \mapsto (\bar x, 1 - c)$ swaps $p_1$ and $p_3$ and maps $(k, b) \mapsto (m - k, 1 - b)$, so WLOG $b = 0$ (under which the base profile maps to $(k, l, b) = (m, 0, 0)$). For $b = 0$:
     - at $c = 0$, $q$ beats $p_1$ iff $2r > k$ and beats $p_3$ iff $2s' \ge l$;
     - at $c = 1$, $q$ beats $p_1$ iff $2r > k$ and beats $p_3$ iff $2s' > l + 1$.
     Hence
     $$\frac{V_2(p^*_{-2}, (u, 0))}{2^m} = p(k)\bigl(p^+(l) + p^-(l)\bigr).$$
     At $(k, l) = (m, 0)$, since $p^+(0) = 1$ and $p^-(0) = 0$, this equals $p(m)$. By Fact B(2), $V_2(p^*_{-2}, q) \le 2^m p(m) = V_2(p^*)$ for all $q \in V$.

  3. **Player 3 ($i = 3$, base $q = (1^m, 1)$ with $k = m, l = 0, b = 1$):**
     The automorphism $(x, c) \mapsto (x, 1 - c)$ swaps $p_1$ and $p_2$ and maps $b \mapsto 1 - b$, so WLOG $b = 1$. For $b = 1$:
     - at $c = 0$, $q$ beats $p_1$ iff $2r > k + 1$ (which implies beating $p_2$);
     - at $c = 1$, $q$ beats $p_2$ iff $2r > k$ (which implies beating $p_1$).
     In both halves $s'$ is unconstrained (contributing $2^l$), so
     $$\frac{V_3(p^*_{-3}, (u, 1))}{2^m} = p(k) + p^-(k).$$
     At $k = m$, this equals $p(m) + p^-(m)$. By Fact B(3), $V_3(p^*_{-3}, q) \le 2^m(p(m) + p^-(m)) = V_3(p^*)$ for all $q \in V$.

Finally, evaluating the base payoffs $V_i(p^*)$ (and noting $U_i(p^*) = V_i(p^*)$ since Lemma 1 gives $V_i(p^*) \le U_i(p^*) \le V_i(p^*)$ with $q = p_i$):
- When $d = 2t$ ($m = 2t - 1$ odd): $U_1 = 2^m p^+(m) = 2^{d-2}$, $U_2 = 2^m p(m) = 2^{d-2}$, and $U_3 = 2^m(1 - c(t)) = 2^{d-1} - 2^{2t-1} \cdot 2^{-2t}\binom{2t}{t} = 2^{d-1} - \frac{1}{2}\binom{2t}{t} = 2^{d-1} - \binom{d-1}{t-1}$.
- When $d = 2t + 1$ ($m = 2t$ even, $d \ge 3$): $U_1 = 2^{2t} \cdot \frac{1 + c(t)}{2} = 2^{d-2} + \frac{1}{2}\binom{d-1}{t}$, $U_2 = 2^{2t} \cdot \frac{1 - c(t)}{2} = 2^{d-2} - \frac{1}{2}\binom{d-1}{t}$, and $U_3 = 2^{2t}(1 - c(t)) = 2^{d-1} - \binom{d-1}{t}$. (For $d = 1$, $t = 0$, this also evaluates to $(1, 0, 0) = U(p^*)$.) $\square$
