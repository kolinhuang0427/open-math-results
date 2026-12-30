# Complete Proof of All Three Conjectures in Adžaga (arXiv:1410.0532v3, Section 2.3)

We prove all three formulas conjectured without proof in Section `\subsection{Other conjectures}` (`ge.tex:317–324`) of Nikola Adžaga, *Automated conjecturing of Frobenius numbers via grammatical evolution*, `arXiv:1410.0532v3` (*Experimental Mathematics* 26(2):247–252, 2017):

- **(C1)** For every integer $k \ge 0$, letting $x = 4k+1$, $y = 3x+2$, $z = 3y+2$, $w = 3z+2$:
  $$g(x,y,z,w) = 48k^2+16k-1 - 3(4k+1)\!\left(k + \left\lfloor\frac{2k}{13}\right\rfloor + \left\lfloor\frac{2k+6}{13}\right\rfloor - \left\lfloor\frac{2k+19}{26}\right\rfloor\right).$$
  *(Note: for $k=0$, $(x,y,z,w)=(1,5,17,53)$ and both sides equal $-1$, the standard Frobenius number of $\mathbb{Z}_{\ge 0}$.)*

- **(C2)** For every integer $k \ge 0$, letting $x = 4k+3$, $y = 3x+2$, $z = 3y+2$, $w = 3z+2$:
  $$g(x,y,z,w) = 48k^2+64k+19 - 3(4k+3)\!\left(k + \left\lfloor\frac{2k+1}{13}\right\rfloor + \left\lfloor\frac{2k+7}{13}\right\rfloor - \left\lfloor\frac{k+3}{13}\right\rfloor\right).$$

- **(C3)** For every integer $k \ge 5$:
  $$g(6k+1, 6k+4, 6k+7, 12k+3, 12k+9, 12k+15) = (6k+1)\!\left(k - \left\lfloor\frac{k}{13}\right\rfloor\right) - 1.$$

---

## Preliminaries (Brauer–Shockley Formula)

Let $a_0, a_1, \dots, a_n$ be positive integers with $\gcd(a_0, \dots, a_n) = 1$, and let $S = \langle a_0, \dots, a_n\rangle = \bigl\{\sum_{i=0}^n c_i a_i : c_i \in \mathbb{Z}_{\ge 0}\bigr\}$. For each residue $u \in \{0, 1, \dots, a_0 - 1\}$, define the Apéry-set element
$$w_u := \min\{n \in S : n \equiv u \pmod{a_0}\}.$$
Since $\gcd(a_0, \dots, a_n)=1$, every residue class modulo $a_0$ meets $S$, so each $w_u$ is well-defined and finite (with $w_0 = 0$). An integer $N \equiv u \pmod{a_0}$ belongs to $S$ if and only if $N \ge w_u$ (if $N \ge w_u$ then $N = w_u + t a_0 \in S$ for some $t \ge 0$; conversely, if $N \in S$ then $N \ge w_u$ by minimality). Hence the largest integer not in $S$ is
$$g(a_0, \dots, a_n) = \max_{0 \le u \le a_0 - 1} w_u - a_0.$$
(When $a_0 = 1$, $w_0 = 0$ and this yields $g = -1$.)

---

## Part 1: Proof of (C1) and (C2)

For any odd integer $m \ge 1$, the recursion $x=m$, $y=3x+2$, $z=3y+2$, $w=3z+2$ expands to
$$y = 3m+2, \qquad z = 9m+8, \qquad w = 27m+26.$$
Since $m$ is odd, $\gcd(m, y) = \gcd(m, 3m+2) = \gcd(m, 2) = 1$, so $\gcd(m, y, z, w) = 1$.

For every integer $s \ge 0$, define the coin-change function
$$c(s) := \min\{c_1 + c_2 + c_3 : c_1, c_2, c_3 \in \mathbb{Z}_{\ge 0},\; c_1 + 4c_2 + 13c_3 = s\}.$$

### Lemma 1.1 (Closed form and local bounds for $c(s)$)
For every integer $s \ge 0$, writing $s = 13q + r$ with $q = \lfloor s/13\rfloor$ and $r = s \bmod 13 \in \{0,\dots,12\}$:
1. $c(s) = q + \lfloor r/4\rfloor + (r \bmod 4)$.
2. $q \le c(s) \le q + 5$, and in particular $\frac{s-12}{13} \le c(s) \le \frac{s}{13} + 5$.
3. $c(s + 13) = c(s) + 1$.
4. For every integer $x \ge 1$, $c(x - 1) \le c(x) + 2$.

**Proof.**
1. Clearly $c(s) \le q + \lfloor r/4\rfloor + (r\bmod 4)$, achieved by $(c_1, c_2, c_3) = (r\bmod 4, \lfloor r/4\rfloor, q)$. Conversely, among all triples $(c_1, c_2, c_3) \in \mathbb{Z}_{\ge 0}^3$ with $c_1 + 4c_2 + 13c_3 = s$ that attain $c(s)$, choose one maximizing $c_3$.
   - We must have $c_1 \le 3$; otherwise $(c_1-4, c_2+1, c_3)$ gives the same sum with $c_1+c_2+c_3$ decreased by $3$.
   - We must have $c_2 \le 3$; otherwise $(c_1+3, c_2-4, c_3+1)$ gives the same sum ($3 - 16 + 13 = 0$) and the same coin count ($3 - 4 + 1 = 0$), contradicting maximality of $c_3$.
   - We cannot have both $c_2 = 3$ and $c_1 \ge 1$; otherwise $(c_1-1, 0, c_3+1)$ gives the same sum ($-1 - 12 + 13 = 0$) with coin count decreased by $3$.
   Therefore $0 \le c_1 + 4c_2 \le 12$ (if $c_2 \le 2$ then $c_1 + 4c_2 \le 3 + 8 = 11$; if $c_2 = 3$ then $c_1 = 0$). By uniqueness of Euclidean division of $s$ by $13$, we obtain $c_3 = q$ and $c_1 + 4c_2 = r$; since $0 \le c_1 \le 3$, uniqueness of division by $4$ gives $c_2 = \lfloor r/4\rfloor$ and $c_1 = r \bmod 4$. Thus $c(s) = q + \lfloor r/4\rfloor + (r\bmod 4)$.
2. For $r \in \{0,\dots,12\}$, $\lfloor r/4\rfloor \in \{0,1,2,3\}$ and $r\bmod 4 \in \{0,1,2,3\}$; when $\lfloor r/4\rfloor = 3$ we have $r = 12$ and $r\bmod 4 = 0$, so $0 \le \lfloor r/4\rfloor + (r\bmod 4) \le 2 + 3 = 5$ (attained at $r = 11$). Since $\frac{s-12}{13} \le q \le \frac{s}{13}$, the bounds follow.
3. Immediate from (1), since $s+13 = 13(q+1) + r$.
4. Take an optimal representation $x = c_1 + 4c_2 + 13c_3$ with $c_1 + c_2 + c_3 = c(x)$. Since $x \ge 1$, at least one $c_i \ge 1$:
   - If $c_1 \ge 1$, $(c_1-1, c_2, c_3)$ represents $x-1$ with cost $c(x) - 1 \le c(x) + 2$.
   - Else if $c_2 \ge 1$, $(c_1+3, c_2-1, c_3)$ represents $x-1$ with cost $c(x) + 2$.
   - Else $c_3 \ge 1$, and $(c_1, c_2+3, c_3-1)$ represents $x-1$ with cost $c(x) + 2$. $\square$

### Theorem 1.2 (Unified formula for odd $m \ge 3$)
For every odd integer $m \ge 3$,
$$g(m, 3m+2, 9m+8, 27m+26) = m\bigl(2m - 1 + c(m - 1)\bigr) - 2.$$

**Proof.**
Every element $n \in S = \langle m, 3m+2, 9m+8, 27m+26\rangle$ has the form
$$n = c_0 m + c_1(3m+2) + c_2(9m+8) + c_3(27m+26) = (c_0 + 3c_1 + 9c_2 + 27c_3)m + 2s,$$
where $s = c_1 + 4c_2 + 13c_3 \in \mathbb{Z}_{\ge 0}$ and $c_0, c_1, c_2, c_3 \in \mathbb{Z}_{\ge 0}$. Using the identity
$$3c_1 + 9c_2 + 27c_3 = 2(c_1 + 4c_2 + 13c_3) + (c_1 + c_2 + c_3) = 2s + (c_1 + c_2 + c_3),$$
we have $n \equiv u \pmod m$ (for $u \in \{0, \dots, m-1\}$) if and only if $2s = u + tm$ for some integer $t \ge 0$. Since $m$ is odd, this forces $t \equiv u \pmod 2$. Writing $2s = u + tm$, we obtain
$$n = \bigl(c_0 + 2s + t + (c_1 + c_2 + c_3)\bigr)m + u = \bigl(c_0 + u + t(m+1) + (c_1 + c_2 + c_3)\bigr)m + u.$$
Conversely, for any $t \ge 0$ with $t \equiv u \pmod 2$ and any $(c_1, c_2, c_3) \in \mathbb{Z}_{\ge 0}^3$ with $c_1+4c_2+13c_3 = (u+tm)/2$, choosing $c_0 = 0$ produces an element of $S$ congruent to $u \pmod m$. Minimizing over $c_0$ (forcing $c_0 = 0$) and over $(c_1, c_2, c_3)$ gives $w_u = Q_u m + u$, where
$$Q_u = \min_{\substack{t \ge 0 \\ t \equiv u \pmod 2}} F(u, t), \qquad F(u, t) := u + t(m+1) + c\!\left(\frac{u+tm}{2}\right).$$

**Step 1: The minimum is attained at $t = u \bmod 2$.**
For any admissible $t \ge 0$, let $s = (u+tm)/2 \ge 0$. Comparing $t+2$ with $t$ replaces $s$ by $s + m$. By Lemma 1.1(2),
$$c(s+m) - c(s) \ge \left\lfloor\frac{s+m}{13}\right\rfloor - \left(\left\lfloor\frac{s}{13}\right\rfloor + 5\right) \ge -5.$$
Hence, since $m \ge 3$,
$$F(u, t+2) - F(u, t) = 2(m+1) + c(s+m) - c(s) \ge 2m - 3 \ge 3 > 0.$$
Thus $F(u, t)$ is strictly increasing along admissible $t$, so $Q_u = F(u, u\bmod 2)$.

**Step 2: The unique maximizer of $w_u$ is $u^* = m - 2$.**
Since $m \ge 3$ is odd, $u^* = m - 2$ is odd and lies in $\{1, \dots, m-1\}$. Its value is given by $t = 1$ and $s = ((m-2)+m)/2 = m - 1$:
$$Q_{m-2} = (m-2) + (m+1) + c(m-1) = 2m - 1 + c(m-1).$$
Consider any other $u \in \{0, \dots, m-1\}$:

- *Case $u$ even ($0 \le u \le m-1$):* Here $t = 0$ and $s = u/2 \le (m-1)/2$.
  - For $m \ge 7$, Lemma 1.1(2) gives $c(m-1) \ge \frac{m-13}{13}$ and $c(u/2) \le \frac{m-1}{26} + 5$, so
    $$Q_{m-2} - Q_u \ge \left(2m - 1 + \frac{m-13}{13}\right) - \left(m - 1 + \frac{m-1}{26} + 5\right) = \frac{27m - 155}{26} > 0$$
    (since $27 \cdot 7 - 155 = 34 > 0$). Thus $Q_{m-2} \ge Q_u + 1$, whence $w_{m-2} = Q_{m-2}m + (m-2) \ge (Q_u+1)m + (m-2) > Q_u m + (m-1) \ge Q_u m + u = w_u$.
  - For $m = 3$: $Q_1 = 5 + c(2) = 7$ ($w_1 = 22$), while $Q_0 = 0$ ($w_0 = 0$) and $Q_2 = 2 + c(1) = 3$ ($w_2 = 11$).
  - For $m = 5$: $Q_3 = 9 + c(4) = 10$ ($w_3 = 53$), while $Q_0 = 0$ ($w_0 = 0$), $Q_2 = 2 + c(1) = 3$ ($w_2 = 17$), and $Q_4 = 4 + c(2) = 6$ ($w_4 = 34$).

- *Case $u$ odd ($1 \le u \le m-4$):* Write $u = m - 2d$ with integer $d \ge 2$. Here $t = 1$ and $s = (u+m)/2 = m - d \ge 1$, so
  $$Q_u = (m - 2d) + (m + 1) + c(m - d) = Q_{m-2} - 2(d - 1) + \bigl(c(m-d) - c(m-1)\bigr).$$
  Applying Lemma 1.1(4) to $x = m-d+1, m-d+2, \dots, m-1$ and summing yields $c(m-d) - c(m-1) \le 2(d-1)$. Therefore $Q_u \le Q_{m-2}$, and since $u = m - 2d < m - 2$,
  $$w_u = Q_u m + u \le Q_{m-2} m + u < Q_{m-2} m + (m - 2) = w_{m-2}.$$

Thus $\max_{0 \le u \le m-1} w_u = w_{m-2} = (2m - 1 + c(m-1))m + (m-2)$, and Brauer–Shockley gives
$$g(m, 3m+2, 9m+8, 27m+26) = w_{m-2} - m = m\bigl(2m - 1 + c(m-1)\bigr) - 2. \qquad \square$$

### Deduction of (C1)
For $k = 0$, $x = 1 \in S$, so $g(1, 5, 17, 53) = -1$, matching $48(0)+16(0)-1 - 3(1)(0+0+0-0) = -1$.

For $k \ge 1$, set $m = 4k+1 \ge 5$ (odd). Note the polynomial identity
$$48k^2 + 16k - 1 = (4k+1)(12k+1) - 2.$$
By Theorem 1.2, (C1) is equivalent to
$$8k + 1 + c(4k) = 12k + 1 - 3\!\left(k + \left\lfloor\frac{2k}{13}\right\rfloor + \left\lfloor\frac{2k+6}{13}\right\rfloor - \left\lfloor\frac{2k+19}{26}\right\rfloor\right),$$
i.e.,
$$c(4k) = R_1(k) := k - 3\left\lfloor\frac{2k}{13}\right\rfloor - 3\left\lfloor\frac{2k+6}{13}\right\rfloor + 3\left\lfloor\frac{2k+19}{26}\right\rfloor.$$
Under $k \mapsto k + 13$:
- By Lemma 1.1(3), $c(4(k+13)) = c(4k + 52) = c(4k) + 4$.
- $R_1(k+13) = (k+13) - 3(\lfloor 2k/13\rfloor + 2) - 3(\lfloor (2k+6)/13\rfloor + 2) + 3(\lfloor (2k+19)/26\rfloor + 1) = R_1(k) + 13 - 6 - 6 + 3 = R_1(k) + 4$.

Thus it suffices to verify $c(4k) = R_1(k)$ for $k \in \{0, 1, \dots, 12\}$:

| $k$ | $4k$ | $c(4k)$ | $\lfloor\frac{2k}{13}\rfloor$ | $\lfloor\frac{2k+6}{13}\rfloor$ | $\lfloor\frac{2k+19}{26}\rfloor$ | $R_1(k)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 4 | 1 | 0 | 0 | 0 | 1 |
| 2 | 8 | 2 | 0 | 0 | 0 | 2 |
| 3 | 12 | 3 | 0 | 0 | 0 | 3 |
| 4 | 16 | 4 | 0 | 1 | 1 | 4 |
| 5 | 20 | 5 | 0 | 1 | 1 | 5 |
| 6 | 24 | 6 | 0 | 1 | 1 | 6 |
| 7 | 28 | 4 | 1 | 1 | 1 | 4 |
| 8 | 32 | 5 | 1 | 1 | 1 | 5 |
| 9 | 36 | 6 | 1 | 1 | 1 | 6 |
| 10 | 40 | 4 | 1 | 2 | 1 | 4 |
| 11 | 44 | 5 | 1 | 2 | 1 | 5 |
| 12 | 48 | 6 | 1 | 2 | 1 | 6 |

Every row matches, proving **(C1)** for all $k \ge 0$. $\square$

### Deduction of (C2)
For any $k \ge 0$, set $m = 4k+3 \ge 3$ (odd). Note the polynomial identity
$$48k^2 + 64k + 19 = (4k+3)(12k+7) - 2.$$
By Theorem 1.2, (C2) is equivalent to
$$8k + 5 + c(4k+2) = 12k + 7 - 3\!\left(k + \left\lfloor\frac{2k+1}{13}\right\rfloor + \left\lfloor\frac{2k+7}{13}\right\rfloor - \left\lfloor\frac{k+3}{13}\right\rfloor\right),$$
i.e.,
$$c(4k+2) = R_2(k) := k + 2 - 3\left\lfloor\frac{2k+1}{13}\right\rfloor - 3\left\lfloor\frac{2k+7}{13}\right\rfloor + 3\left\lfloor\frac{k+3}{13}\right\rfloor.$$
Under $k \mapsto k + 13$:
- By Lemma 1.1(3), $c(4(k+13)+2) = c(4k+2+52) = c(4k+2) + 4$.
- $R_2(k+13) = (k+13) + 2 - 3(\lfloor (2k+1)/13\rfloor + 2) - 3(\lfloor (2k+7)/13\rfloor + 2) + 3(\lfloor (k+3)/13\rfloor + 1) = R_2(k) + 4$.

Thus it suffices to verify $c(4k+2) = R_2(k)$ for $k \in \{0, 1, \dots, 12\}$:

| $k$ | $4k+2$ | $c(4k+2)$ | $\lfloor\frac{2k+1}{13}\rfloor$ | $\lfloor\frac{2k+7}{13}\rfloor$ | $\lfloor\frac{k+3}{13}\rfloor$ | $R_2(k)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 2 | 0 | 0 | 0 | 2 |
| 1 | 6 | 3 | 0 | 0 | 0 | 3 |
| 2 | 10 | 4 | 0 | 0 | 0 | 4 |
| 3 | 14 | 2 | 0 | 1 | 0 | 2 |
| 4 | 18 | 3 | 0 | 1 | 0 | 3 |
| 5 | 22 | 4 | 0 | 1 | 0 | 4 |
| 6 | 26 | 2 | 1 | 1 | 0 | 2 |
| 7 | 30 | 3 | 1 | 1 | 0 | 3 |
| 8 | 34 | 4 | 1 | 1 | 0 | 4 |
| 9 | 38 | 5 | 1 | 1 | 0 | 5 |
| 10 | 42 | 6 | 1 | 2 | 1 | 6 |
| 11 | 46 | 7 | 1 | 2 | 1 | 7 |
| 12 | 50 | 8 | 1 | 2 | 1 | 8 |

Every row matches, proving **(C2)** for all $k \ge 0$. $\square$

---

## Part 2: Proof of (C3)

For any integer $k \ge 5$, set $m := 6k + 1$. The six generators are
$$a_0 = m,\quad a_1 = m+3,\quad a_2 = m+6,\quad a_3 = 2m+1,\quad a_4 = 2m+7,\quad a_5 = 2m+13.$$
Since $\gcd(a_0, a_1) = \gcd(6k+1, 3) = 1$, the semigroup $S_k = \langle a_0, \dots, a_5\rangle$ has a well-defined Frobenius number.

Every element of $S_k$ has the form
$$n = (c_0 + c_1 + c_2 + 2c_3 + 2c_4 + 2c_5)m + (3c_1 + 6c_2 + c_3 + 7c_4 + 13c_5)$$
with $c_0, \dots, c_5 \in \mathbb{Z}_{\ge 0}$. For each integer $R \ge 0$, define
$$w(R) := \min\bigl\{c_1 + c_2 + 2c_3 + 2c_4 + 2c_5 : c_1, \dots, c_5 \in \mathbb{Z}_{\ge 0},\; 3c_1 + 6c_2 + c_3 + 7c_4 + 13c_5 = R\bigr\}.$$
(Note that $w(R) < \infty$ for every $R \ge 0$ since $c_3$ contributes $1$.) For each residue $u \in \{0, \dots, m-1\}$, the elements of $S_k$ congruent to $u \pmod m$ are precisely those of the form $(c_0 + q + t)m + u$ where $t \ge 0$ and $q$ is the weight of a representation of $R = u + tm$. Minimizing over $c_0$ (setting $c_0 = 0$) and over representations yields
$$w_u = \min_{t \ge 0} \bigl((w(u + tm) + t)m + u\bigr).$$

### Lemma 2.1 (Exact value and small-argument bound for $w(R)$)
1. For every integer $R \ge 0$, $w(R) \ge \lceil 2R/13 \rceil$.
2. For every integer $R \ge 24$, $w(R) = \lceil 2R/13 \rceil$.
3. For every integer $R \in \{0, 1, \dots, 23\}$, $w(R) \le 5$.

**Proof.**
1. Each of the five $(r, \text{cost})$ pairs $(3,1), (6,1), (1,2), (7,2), (13,2)$ satisfies $13 \cdot \text{cost} \ge 2r$ (namely $13 \ge 6$, $13 \ge 12$, $26 \ge 2$, $26 \ge 14$, $26 \ge 26$). Summing over any representation of $R$ gives $13 w(R) \ge 2R$; since $w(R) \in \mathbb{Z}$, $w(R) \ge \lceil 2R/13 \rceil$.
2. First check the $13$ consecutive base cases $R \in \{24, \dots, 36\}$, where the listed tuple $(c_1, c_2, c_3, c_4, c_5)$ represents $R = 3c_1 + 6c_2 + c_3 + 7c_4 + 13c_5$ with cost $c_1 + c_2 + 2c_3 + 2c_4 + 2c_5 = \lceil 2R/13 \rceil$:
   - $R=24$: $(0,4,0,0,0)$, cost $4 = \lceil 48/13\rceil$;
   - $R=25$: $(0,2,0,0,1)$, cost $4 = \lceil 50/13\rceil$;
   - $R=26$: $(0,0,0,0,2)$, cost $4 = \lceil 52/13\rceil$;
   - $R=27$: $(1,4,0,0,0)$, cost $5 = \lceil 54/13\rceil$;
   - $R=28$: $(1,2,0,0,1)$, cost $5 = \lceil 56/13\rceil$;
   - $R=29$: $(1,0,0,0,2)$, cost $5 = \lceil 58/13\rceil$;
   - $R=30$: $(0,5,0,0,0)$, cost $5 = \lceil 60/13\rceil$;
   - $R=31$: $(0,3,0,0,1)$, cost $5 = \lceil 62/13\rceil$;
   - $R=32$: $(0,1,0,0,2)$, cost $5 = \lceil 64/13\rceil$;
   - $R=33$: $(1,5,0,0,0)$, cost $6 = \lceil 66/13\rceil$;
   - $R=34$: $(1,3,0,0,1)$, cost $6 = \lceil 68/13\rceil$;
   - $R=35$: $(1,1,0,0,2)$, cost $6 = \lceil 70/13\rceil$;
   - $R=36$: $(0,6,0,0,0)$, cost $6 = \lceil 72/13\rceil$.
   For any $R \ge 37$, write $R = R_0 + 13q$ with $R_0 \in \{24, \dots, 36\}$ and $q \in \mathbb{Z}_{\ge 1}$. Adding $q$ to $c_5$ in the representation of $R_0$ gives $w(R) \le w(R_0) + 2q = \lceil 2R_0/13\rceil + 2q = \lceil 2(R_0 + 13q)/13\rceil = \lceil 2R/13\rceil$. Combining with (1) gives $w(R) = \lceil 2R/13\rceil$.
3. Explicit witnesses $(c_1, c_2, c_3, c_4, c_5)$ with cost $\le 5$ for every $R \in \{0, \dots, 23\}$:
   - $0$: $(0,0,0,0,0)$ cost $0$; $1$: $(0,0,1,0,0)$ cost $2$; $2$: $(0,0,2,0,0)$ cost $4$; $3$: $(1,0,0,0,0)$ cost $1$;
   - $4$: $(1,0,1,0,0)$ cost $3$; $5$: $(1,0,2,0,0)$ cost $5$; $6$: $(0,1,0,0,0)$ cost $1$; $7$: $(0,0,0,1,0)$ cost $2$;
   - $8$: $(0,0,1,1,0)$ cost $4$; $9$: $(1,1,0,0,0)$ cost $2$; $10$: $(1,0,0,1,0)$ cost $3$; $11$: $(1,0,1,1,0)$ cost $5$;
   - $12$: $(0,2,0,0,0)$ cost $2$; $13$: $(0,0,0,0,1)$ cost $2$; $14$: $(0,0,1,0,1)$ cost $4$; $15$: $(1,2,0,0,0)$ cost $3$;
   - $16$: $(1,0,0,0,1)$ cost $3$; $17$: $(1,0,1,0,1)$ cost $5$; $18$: $(0,3,0,0,0)$ cost $3$; $19$: $(0,1,0,0,1)$ cost $3$;
   - $20$: $(0,0,0,1,1)$ cost $4$; $21$: $(1,3,0,0,0)$ cost $4$; $22$: $(1,1,0,0,1)$ cost $4$; $23$: $(1,0,0,1,1)$ cost $5$. $\square$

### Completion of Proof of (C3)
Let $k \ge 5$, $m = 6k+1$, and define
$$M_k := k - \left\lfloor\frac{k}{13}\right\rfloor = \left\lceil k - \frac{k}{13}\right\rceil = \left\lceil\frac{12k}{13}\right\rceil = \left\lceil\frac{2(m-1)}{13}\right\rceil.$$
(The second equality holds because for any integer $k$ and real $\alpha$, $\lceil k - \alpha\rceil = k - \lfloor \alpha\rfloor$.) Writing $k = 13q + r$ with $q \ge 0$ and $0 \le r \le 12$, we have $M_k = 12q + r$: if $q = 0$ then $r = k \ge 5$, and if $q \ge 1$ then $12q + r \ge 12 > 5$. Hence $M_k \ge 5$ for all $k \ge 5$.

1. **Evaluation of $w_{m-1}$:** For every $t \ge 0$, Lemma 2.1(1) gives
   $$w(m - 1 + tm) + t \ge \left\lceil\frac{2(m - 1 + tm)}{13}\right\rceil + t \ge \left\lceil\frac{2(m-1)}{13}\right\rceil = M_k.$$
   On the other hand, since $k \ge 5$, we have $m - 1 = 6k \ge 30 \ge 24$, so Lemma 2.1(2) gives $w(m-1) = \lceil 2(m-1)/13\rceil = M_k$, attaining equality at $t = 0$. Therefore
   $$w_{m-1} = M_k m + (m - 1).$$

2. **Upper bound for $0 \le u \le m-2$:** Setting $t = 0$ yields $w_u \le w(u) m + u$.
   - If $24 \le u \le m - 2$, Lemma 2.1(2) gives $w(u) = \lceil 2u/13\rceil \le \lceil 2(m-1)/13\rceil = M_k$.
   - If $0 \le u \le 23$, Lemma 2.1(3) gives $w(u) \le 5 \le M_k$.
   In both cases, $w_u \le M_k m + u < M_k m + (m - 1) = w_{m-1}$.

Therefore $\max_{0 \le u \le m-1} w_u = w_{m-1} = M_k m + (m-1)$, and by Brauer–Shockley,
$$g(6k+1, 6k+4, 6k+7, 12k+3, 12k+9, 12k+15) = w_{m-1} - m = (6k+1)\!\left(k - \left\lfloor\frac{k}{13}\right\rfloor\right) - 1$$
for every integer $k \ge 5$. $\square$

*(Remark: This also explains why (C3) requires $k \ge 5$: at $k = 4$, $M_4 = 4$, while $w(23) = 5 > 4$ gives $w_{23} = 5\cdot 25 + 23 = 148$ and $g = 123 \ne 4\cdot 25 - 1 = 99$.)*
