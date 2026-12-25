# Proof of Conjecture 1 of Becker, Blanchet-Sadri, Flapan, and Watkins (2017)

- Problem statement and source metadata: [TARGET.md](TARGET.md)
- Exact pure-integer verification script: [verify.py](verify.py)

Source reference: Joey Becker, F. Blanchet-Sadri, Laure Flapan, and Stephen Watkins, *Unavoidable Sets of Partial Words of Uniform Length*, *EPTCS* 252 (2017), pp. 26–40, `doi:10.4204/EPTCS.252.7` (`arXiv:1708.06459v1`). Conjecture 1 appears in Section 3.2 (p. 31 / PDF p. 6).

---

## Theorem

Let $m \ge 3$ be an integer, and let $x_1, x_2, y_1, y_2$ be nonnegative integers satisfying $x_1 + x_2 = y_1 + y_2 = m - 3$ and $y_1 \le x_2 \le x_1 \le y_2$. Then the $m$-uniform set of partial words over $\{a, b, c\}$ given by Eq. (1) (p. 30 / PDF p. 5),
$$X_2 = \{a\diamond^{m-2}a,\, b\diamond^{m-2}b,\, c\diamond^{m-2}c,\, a\diamond^{x_1}b\diamond^{x_2}b,\, b\diamond^{y_1}b\diamond^{y_2}c,\, a\diamond^{m-2}c\},$$
is avoidable by a periodic two-sided infinite word $w \in \{a, b, c\}^{\mathbb{Z}}$.

Consequently, $X_2$ is also avoidable over any alphabet containing three distinct letters $\{a, b, c\}$.

---

## Step 1: Reformulation and Reduction to Primitive Triples

Set
$$d = m - 1, \qquad s = x_1 + 1, \qquad t = y_1 + 1.$$
Since $x_1 + x_2 = y_1 + y_2 = m - 3 = d - 2$, we have $x_2 + 1 = d - s$ and $y_2 + 1 = d - t$. The hypotheses $0 \le y_1 \le x_2 \le x_1 \le y_2$ translate exactly to
$$1 \le t \le d - s \le s \le d - t. \tag{I}$$
In particular, $d \ge 2$ and $1 \le t \le s \le d - 1$ (and $t < s$ unless $d = 2s$).

A two-sided infinite word $w : \mathbb{Z} \to \{a, b, c\}$ avoids all six partial words of $X_2$ if and only if for every $i \in \mathbb{Z}$:
- (R1) $w(i) = a \implies w(i + d) = b$ (since $a\diamond^{m-2}a$ and $a\diamond^{m-2}c$ are forbidden),
- (R2) $w(i) = b \implies w(i + d) \in \{a, c\}$ (since $b\diamond^{m-2}b$ is forbidden),
- (R3) $w(i) = c \implies w(i + d) \in \{a, b\}$ (since $c\diamond^{m-2}c$ is forbidden),
- (R4) $w(i) = a \implies w(i + s) \in \{a, c\}$ (given (R1), avoiding $a\diamond^{x_1}b\diamond^{x_2}b$ is equivalent to never having $(w(i), w(i+s)) = (a, b)$),
- (R5) $w(i) = b \text{ and } w(i + t) = b \implies w(i + d) = a$ (given (R2), avoiding $b\diamond^{y_1}b\diamond^{y_2}c$ is equivalent to forbidding $(w(i), w(i+t), w(i+d)) = (b, b, c)$).

Let us call a triple $(d, s, t)$ satisfying (I) *good* if there exists a periodic word $w \in \{a, b, c\}^{\mathbb{Z}}$ satisfying (R1)–(R5).

**Lemma 1 (Reduction to primitive triples).** Let $g = \gcd(d, s, t)$, and put $(d_0, s_0, t_0) = (d/g, s/g, t/g)$. Then $(d_0, s_0, t_0)$ satisfies (I) with $\gcd(d_0, s_0, t_0) = 1$, and if $(d_0, s_0, t_0)$ is good (with period $p_0$), then $(d, s, t)$ is good (with period $g p_0$).

*Proof.* Dividing (I) by $g > 0$ preserves all inequalities. If $w_0 : \mathbb{Z} \to \{a, b, c\}$ satisfies (R1)–(R5) for $(d_0, s_0, t_0)$ and has period $p_0$, define $w(i) = w_0(\lfloor i / g \rfloor)$. Then $w(i + g p_0) = w_0(\lfloor i/g \rfloor + p_0) = w(i)$, and for every $i \in \mathbb{Z}$ and every $k \in \{d_0, s_0, t_0\}$,
$$w(i + kg) = w_0(\lfloor (i + kg)/g \rfloor) = w_0(\lfloor i/g \rfloor + k).$$
Hence $(w(i), w(i+d), w(i+s), w(i+t)) = (w_0(j), w_0(j+d_0), w_0(j+s_0), w_0(j+t_0))$ with $j = \lfloor i/g \rfloor$, so (R1)–(R5) hold for $(d, s, t)$. $\square$

From now on, assume $(d, s, t)$ satisfies (I) and $\gcd(d, s, t) = 1$. Write $v_2(x)$ for the $2$-adic valuation of a nonzero integer $x$ (the largest integer $r \ge 0$ with $2^r \mid x$, so $v_2(-x) = v_2(x)$).

---

## Step 2: Two Auxiliary Constructions

**Lemma 2 (Odd-cycle word).** For every odd integer $n \ge 3$, write $n = 2r + 3$ ($r \ge 0$) and define the cyclic word $u_n : \mathbb{Z}/n\mathbb{Z} \to \{a, b, c\}$ corresponding to $(ab)^r abc$, i.e.,
$$u_n(j) = \begin{cases} a & \text{if } j \in \{0, 2, \dots, 2r\}, \\ b & \text{if } j \in \{1, 3, \dots, 2r + 1\}, \\ c & \text{if } j = 2r + 2. \end{cases}$$
Then for every $j \in \mathbb{Z}/n\mathbb{Z}$, the ordered pair $(u_n(j), u_n(j+1))$ is never in $\{(a, a), (b, b), (c, c), (a, c)\}$.

*Proof.* The consecutive cyclic pairs $(u_n(j), u_n(j+1))$ are $(a, b)$ for $j \in \{0, 2, \dots, 2r\}$, $(b, a)$ for $j \in \{1, 3, \dots, 2r - 1\}$ (empty when $r = 0$), $(b, c)$ for $j = 2r + 1$, and $(c, a)$ for $j = 2r + 2$. None belongs to $\{(a, a), (b, b), (c, c), (a, c)\}$. $\square$

**Lemma 3 (Half-rotation word).** Suppose there exists an odd integer $m_0$ such that, setting $\sigma = (m_0 s) \bmod 2d$ and $\tau = (m_0 t) \bmod 2d$ (with standard residues in $\{0, 1, \dots, 2d - 1\}$), we have
$$1 \le \sigma \le \tau \le d - 1.$$
Then $(d, s, t)$ is good (with period $2d$).

*Proof.* Set $L = d - \sigma$, so $1 \le L \le d - 1$. Define the $2d$-periodic word $w : \mathbb{Z} \to \{a, b, c\}$ by letting $x(i) = (m_0 i) \bmod 2d \in \{0, 1, \dots, 2d - 1\}$ and setting
$$w(i) = \begin{cases} a & \text{if } 0 \le x(i) < L, \\ c & \text{if } L \le x(i) < d, \\ b & \text{if } d \le x(i) < 2d. \end{cases}$$
Since $m_0$ is odd, $m_0 d \equiv d \pmod{2d}$, so $x(i + d) = (x(i) + d) \bmod 2d$. We check (R1)–(R5) for every $i \in \mathbb{Z}$:
- (R1) If $w(i) = a$, then $0 \le x(i) < L$, so $d \le x(i) + d < d + L < 2d$, hence $x(i + d) \in [d, 2d)$ and $w(i + d) = b$.
- (R2) If $w(i) = b$, then $d \le x(i) < 2d$, so $x(i + d) = x(i) - d \in [0, d)$, hence $w(i + d) \in \{a, c\}$.
- (R3) If $w(i) = c$, then $L \le x(i) < d$, so $d + L \le x(i) + d < 2d$, hence $x(i + d) \in [d, 2d)$ and $w(i + d) = b$.
- (R4) If $w(i) = a$, then $0 \le x(i) < L = d - \sigma$, so $\sigma \le x(i) + \sigma < d$. Thus $x(i + s) = x(i) + \sigma \in [0, d)$, so $w(i + s) \in \{a, c\}$.
- (R5) Suppose $w(i) = b$ and $w(i + d) = c$. Then $d \le x(i) < 2d$ and $L \le x(i) - d < d$, so $d + L \le x(i) < 2d$. Since $L + \tau = d + (\tau - \sigma) \ge d$ and $\tau \le d - 1$, we have
  $$2d \le d + L + \tau \le x(i) + \tau < 2d + \tau < 3d.$$
  Hence $x(i + t) = x(i) + \tau - 2d \in [0, \tau) \subset [0, d)$, so $w(i + t) \in \{a, c\} \ne b$. Therefore $(w(i), w(i+t), w(i+d)) \ne (b, b, c)$. $\square$

---

## Step 3: Exhaustive Case Analysis

We assume $(d, s, t)$ satisfies (I) and $\gcd(d, s, t) = 1$, and prove that $(d, s, t)$ is good in five exhaustive cases.

### Case 1: $v_2(s) > v_2(d)$

Put $p = 2^{v_2(d)}$ and take $w = (a^p b^p)^{\mathbb{Z}}$ (period $2p$). Then $d \equiv p \pmod{2p}$ and $s \equiv 0 \pmod{2p}$. For every $i \in \mathbb{Z}$:
- $w(i) = a \implies w(i + d) = b$ and $w(i + s) = a \ne b$, giving (R1) and (R4);
- $w(i) = b \implies w(i + d) = a$, giving (R2) and (R5) (since $w$ never takes value $c$);
- (R3) holds vacuously (since $w$ never takes value $c$).

### Case 2: $v_2(t) = v_2(d)$

Put $p = 2^{v_2(d)}$ and take $w = (b^p c^p)^{\mathbb{Z}}$ (period $2p$). Then $d \equiv p \pmod{2p}$ and $t \equiv p \pmod{2p}$. For every $i \in \mathbb{Z}$:
- (R1) and (R4) hold vacuously (since $w$ never takes value $a$);
- $w(i) = b \implies w(i + d) = c$ and $w(i + t) = c \ne b$, giving (R2) and (R5);
- $w(i) = c \implies w(i + d) = b$, giving (R3).

### Case 3: $s = 2t$ (with Cases 1 and 2 excluded)

Because Case 1 is excluded, $v_2(t) + 1 = v_2(s) \le v_2(d)$, so $d$ is even ($v_2(d) \ge 1$) and $v_2(t) < v_2(d)$. Since $\gcd(d, s, t) = \gcd(d, t) = 1$ and $d$ is even, $t$ is odd.

- **Subcase 3a: $t = 1$.** Then $s = 2$. By (I), $d - 2 \le 2$, so $d \le 4$, and $1 \le d - 2$, so $d \ge 3$. Since $d$ is even, $(d, s, t) = (4, 2, 1)$. Take $w = (abc)^{\mathbb{Z}}$ (period $3$). Since $d \equiv 1 \pmod 3$, $s \equiv 2 \pmod 3$, and $t \equiv 1 \pmod 3$, we have $(w(i), w(i+d)) \in \{(a,b), (b,c), (c,a)\}$ (giving (R1)–(R3)), $w(i)=a \implies w(i+s)=c$ (giving (R4)), and $w(i)=b \implies w(i+t)=c$ (giving (R5)).
- **Subcase 3b: $t \ge 3$ (odd).** Since $d$ is even and $\gcd(d, t) = 1$, we have $\gcd(d/2, t) = 1$. Choose an integer $r$ such that $(d/2) r \equiv 1 \pmod t$, and let $u_t : \mathbb{Z}/t\mathbb{Z} \to \{a, b, c\}$ be the odd-cycle word of Lemma 2. Define $w : \mathbb{Z} \to \{a, b, c\}$ by
  $$w(i) = \begin{cases} u_t\bigl((i/2) r \bmod t\bigr) & \text{if } i \text{ is even,} \\ u_t\bigl((((i - t)/2) r + 1) \bmod t\bigr) & \text{if } i \text{ is odd.} \end{cases}$$
  (Notice that $i/2$ is an integer for even $i$, and $(i - t)/2$ is an integer for odd $i$ because $t$ is odd.)
  - *Period $s = 2t$:* Adding $2t$ preserves parity and shifts $i/2$ (resp. $(i - t)/2$) by $t$, which leaves the index modulo $t$ unchanged. Thus $w(i + s) = w(i)$, establishing (R4).
  - *Shift by $d$:* Since $d$ is even, $i + d$ has the same parity as $i$, and the index of $u_t$ advances by $(d/2) r \equiv 1 \pmod t$ in both parities. By Lemma 2, (R1)–(R3) hold.
  - *Shift by $t$:* Since $t$ is odd, $i + t$ has the opposite parity to $i$.
    - If $i$ is even with $j = (i/2)r \bmod t$, then $w(i) = u_t(j)$ and $w(i + t) = u_t((((i+t)-t)/2)r + 1 \bmod t) = u_t((j + 1) \bmod t)$.
    - If $i$ is odd with $j = ((i - t)/2)r \bmod t$, then $w(i) = u_t((j + 1) \bmod t)$ and $w(i + t) = u_t(((i+t)/2)r \bmod t) = u_t(((i-t)/2 + t)r \bmod t) = u_t(j)$.
    In both cases $(w(i), w(i+t))$ is either $(u_t(j), u_t(j+1))$ or $(u_t(j+1), u_t(j))$, which is never $(b, b)$ by Lemma 2. Thus (R5) holds.

### Case 4: $2s = d + t$ (with Cases 1 and 2 excluded)

If $d$ were odd, then $2s = d + t$ would force $t$ to be odd, so $v_2(t) = 0 = v_2(d)$, placing $(d, s, t)$ in Case 2. Thus $d$ is even, and hence $t = 2s - d$ is also even. Since $\gcd(d, s, t) = 1$, $s$ is odd. Moreover, $\gcd(d, s) = \gcd(d, s, 2s - d) = \gcd(d, s, t) = 1$. Since $t \ge 1$ is even, $t \ge 2$, and by (I), $s \ge t \ge 2$; since $s$ is odd, $s \ge 3$.

Choose $r$ with $d r \equiv 1 \pmod s$, let $u_s$ be the odd-cycle word of Lemma 2, and define $w(i) = u_s((ir) \bmod s)$ (period $s$).
- Since $w(i + s) = w(i)$, (R4) holds.
- Since $(i + d)r \equiv ir + 1 \pmod s$, $(w(i), w(i+d)) = (u_s(j), u_s(j+1))$ with $j = (ir) \bmod s$, so (R1)–(R3) hold by Lemma 2.
- Since $t = 2s - d \equiv -d \pmod s$, $(i + t)r \equiv ir - 1 \pmod s$, so $(w(i+t), w(i)) = (u_s((j-1)\bmod s), u_s(j))$, which is never $(b, b)$ by Lemma 2. Thus (R5) holds.

### Case 5: All remaining primitive triples

Cases 1–4 are excluded, so:
1. $v_2(s) \le v_2(d)$,
2. $v_2(t) \ne v_2(d)$ (in particular, if $d$ is odd then $s$ is odd and $t$ is even),
3. $s \ne 2t$,
4. $2s \ne d + t$.

We show that Lemma 3 applies (i.e., there exists an odd integer $m_0$ with $1 \le (m_0 s \bmod 2d) \le (m_0 t \bmod 2d) \le d - 1$) in every remaining instance.

Let $N = 2d$ and define
$$u = s, \qquad v = t - s, \qquad w_0 = -t,$$
so that $u + v + w_0 = 0$. (To avoid notation clash with the word $w$, we write $w_0$ for $-t$.) Note that $\gcd(u, v, d) = \gcd(s, t - s, d) = \gcd(d, s, t) = 1$.

- **Subcase 5a: $s = t$ or $v_2(s - t) > v_2(d)$.**
  (Note this can only occur when $d$ is even, since when $d$ is odd both $s$ and $t - s$ are odd.) Because $s \equiv t \pmod{2^{v_2(d)+1}}$ and $v_2(s) \le v_2(d)$ (Case 1 excluded), we have $v_2(t) = v_2(s) \le v_2(d)$; since $v_2(t) \ne v_2(d)$ (Case 2 excluded), it follows that $v_2(t) = v_2(s) < v_2(d)$. Put $m_1 = d / 2^{v_2(d)}$, which is odd. Then $m_1 (s - t) \equiv 0 \pmod{2d}$, so $\sigma_1 = (m_1 s) \bmod 2d$ equals $\tau_1 = (m_1 t) \bmod 2d$. Since $v_2(s) < v_2(d)$, we have $d \nmid m_1 s$ (and hence $2d \nmid m_1 s$), so $\sigma_1 = \tau_1 \notin \{0, d\}$. Setting $m_0 = m_1$ if $\sigma_1 < d$ and $m_0 = 2d - m_1$ (still odd) if $\sigma_1 > d$, we get $1 \le (m_0 s \bmod 2d) = (m_0 t \bmod 2d) \le d - 1$. Lemma 3 applies.

Henceforth assume $s > t$ and $v_2(s - t) \le v_2(d)$ (so $v \not\equiv 0, d \pmod N$ because $-d < t - s < 0$). Notice that $u \not\equiv 0, d \pmod N$ (since $0 < s < d$) and $w_0 \not\equiv 0, d \pmod N$ (since $-d < -t < 0$).

- **Subcase 5b: $2 \le d \le 15$.**
  There are exactly $46$ primitive triples $(d, s, t)$ satisfying (I) with $2 \le d \le 15$ that fall outside Cases 1–4 and Subcase 5a. The table below exhibits an explicit odd multiplier $m_0$ with $1 \le \sigma \le \tau \le d - 1$ (where $\sigma = (m_0 s) \bmod 2d$, $\tau = (m_0 t) \bmod 2d$, $L = d - \sigma$) for each of them; Lemma 3 applies to every entry (and all 46 are independently verified in [verify.py](verify.py)).

| $(d,s,t)$ | $m_0$ | $(\sigma,\tau)$ | $(d,s,t)$ | $m_0$ | $(\sigma,\tau)$ | $(d,s,t)$ | $m_0$ | $(\sigma,\tau)$ |
|---|---:|---|---|---:|---|---|---:|---|
| $(4,3,1)$ | $3$ | $(1,3)$ | $(10,7,1)$ | $3$ | $(1,3)$ | $(13,9,2)$ | $3$ | $(1,6)$ |
| $(5,3,2)$ | $7$ | $(1,4)$ | $(11,7,2)$ | $13$ | $(3,4)$ | $(13,9,4)$ | $3$ | $(1,12)$ |
| $(6,3,1)$ | $5$ | $(3,5)$ | $(11,7,4)$ | $7$ | $(5,6)$ | $(13,11,2)$ | $5$ | $(3,10)$ |
| $(7,5,2)$ | $3$ | $(1,6)$ | $(11,9,2)$ | $3$ | $(5,6)$ | $(14,7,1)$ | $9$ | $(7,9)$ |
| $(8,4,1)$ | $5$ | $(4,5)$ | $(12,6,1)$ | $9$ | $(6,9)$ | $(14,7,4)$ | $9$ | $(7,8)$ |
| $(8,4,3)$ | $13$ | $(4,7)$ | $(12,6,5)$ | $21$ | $(6,9)$ | $(14,7,5)$ | $13$ | $(7,9)$ |
| $(8,5,1)$ | $7$ | $(3,7)$ | $(12,7,1)$ | $7$ | $(1,7)$ | $(14,9,3)$ | $13$ | $(5,11)$ |
| $(8,5,3)$ | $7$ | $(3,5)$ | $(12,7,3)$ | $11$ | $(5,9)$ | $(14,10,1)$ | $3$ | $(2,3)$ |
| $(8,6,1)$ | $3$ | $(2,3)$ | $(12,7,5)$ | $7$ | $(1,11)$ | $(14,10,3)$ | $3$ | $(2,9)$ |
| $(8,7,1)$ | $5$ | $(3,5)$ | $(12,9,2)$ | $3$ | $(3,6)$ | $(14,11,1)$ | $11$ | $(9,11)$ |
| $(9,5,2)$ | $11$ | $(1,4)$ | $(12,10,1)$ | $5$ | $(2,5)$ | $(15,9,2)$ | $7$ | $(3,14)$ |
| $(9,5,4)$ | $11$ | $(1,8)$ | $(12,11,1)$ | $7$ | $(5,7)$ | $(15,9,4)$ | $11$ | $(9,14)$ |
| $(9,7,2)$ | $3$ | $(3,6)$ | $(13,7,2)$ | $5$ | $(9,10)$ | $(15,11,2)$ | $3$ | $(3,6)$ |
| $(10,5,3)$ | $9$ | $(5,7)$ | $(13,7,4)$ | $15$ | $(1,8)$ | $(15,11,4)$ | $3$ | $(3,12)$ |
| $(10,5,4)$ | $17$ | $(5,8)$ | $(13,7,6)$ | $15$ | $(1,12)$ | $(15,13,2)$ | $5$ | $(5,10)$ |
| $(10,6,1)$ | $7$ | $(2,7)$ | | | | | | |

- **Subcase 5c: $d \ge 16$.**
  Observe that finding an odd $m_0$ with $1 \le (m_0 s \bmod N) \le (m_0 t \bmod N) \le d - 1$ follows whenever there exists an odd $m_0$ such that
  $$0 < a < d, \qquad 0 < b < d, \qquad d < c < N, \tag{II}$$
  where $a = (m_0 u) \bmod N$, $b = (m_0 v) \bmod N$, and $c = (m_0 w_0) \bmod N$. Indeed, since $a + b + c \equiv 0 \pmod N$ and $d < a + b + c < 4d$, we must have $a + b + c = 2d$, so $\sigma = a \in \{1, \dots, d - 1\}$, $\tau = (m_0 t) \bmod N = 2d - c = a + b \in \{2, \dots, d - 1\}$, and $\sigma < \tau$.

  Note that (II) is completely symmetric in $u$ and $v$. Set $g_u = \gcd(u, d)$ and $g_v = \gcd(v, d)$. Since $\gcd(u, v, d) = 1$, we have $\gcd(g_u, g_v) = 1$.

  We first note a small elementary claim:

  > **Claim A.** For every integer $d \ge 16$ and every integer $k \in \{3, 4, \dots, d - 2\} \cup \{d + 2, \dots, 2d - 2\}$, there exists an odd integer $m$ with $1 \le m \le d - 1$ such that
  > $$d + m < (mk) \bmod 2d < 2d.$$

  *Proof of Claim A.*
  - If $d + 2 \le k \le 2d - 2$, take $m = 1$: then $1 \le 1 \le d - 1$ and $d + 1 < k < 2d$.
  - If $\frac{d}{3} + 1 < k < \frac{2d}{3}$, take $m = 3$: since $d \ge 16$, $1 \le 3 \le d - 1$ and $d + 3 < 3k < 2d$.
  - If $3 \le k \le \frac{d}{3} + 1$, let $m$ be the smallest odd positive integer with $m(k - 1) > d$. Then $m \ge 3$ (as $k - 1 \le d/3 < d$) and $m(k - 1) \ge d + 1$, so $mk \ge d + m + 1 > d + m$. By minimality of $m$, $(m - 2)(k - 1) \le d$, so $m \le \frac{d}{k - 1} + 2 \le \frac{d}{2} + 2 \le d - 1$ (since $d \ge 6$). We check $mk < 2d$:
    - If $m = 3$, then $3k \le d + 3 < 2d$ (since $d \ge 16$).
    - If $m = 5$, then $5k \le \frac{5d}{3} + 5 < 2d$ (since $d > 15$).
    - If $m \ge 7$, then $5(k - 1) \le d$, so $k \in [3, \frac{d}{5} + 1]$. Thus $mk \le (\frac{d}{k - 1} + 2)k = d + \frac{d}{k - 1} + 2k$. The function $f(x) = \frac{d}{x - 1} + 2x$ has $f''(x) = \frac{2d}{(x-1)^3} > 0$, so it is strictly convex on $[3, \frac{d}{5} + 1]$ and attains its maximum at an endpoint: $f(3) = \frac{d}{2} + 6 < d$ (since $d > 12$) and $f(\frac{d}{5} + 1) = \frac{2d}{5} + 7 < d$ (since $d > \frac{35}{3}$). Hence $mk < 2d$.
    Therefore $d + m < mk < 2d$, so $(mk) \bmod 2d = mk \in (d + m, 2d)$.
  - If $\frac{2d}{3} \le k \le d - 2$, set $k' = d - k$, so $2 \le k' \le \frac{d}{3}$. Let $m$ be the smallest odd positive integer with $mk' > d$. Since $k' \le d/3$, $3k' \le d$, so $m \ge 5$. By minimality, $(m - 2)k' \le d$, so $m \le \frac{d}{k'} + 2 \le \frac{d}{2} + 2 \le d - 1$. We check $m(k' + 1) < 2d$:
    - If $m = 5$, then $5(k' + 1) \le \frac{5d}{3} + 5 < 2d$ (since $d > 15$).
    - If $m \ge 7$, then $5k' \le d$, so $k' \in [2, \frac{d}{5}]$. Thus $m(k' + 1) \le (\frac{d}{k'} + 2)(k' + 1) = d + \frac{d}{k'} + 2k' + 2$. The function $g(x) = \frac{d}{x} + 2x + 2$ has $g''(x) = \frac{2d}{x^3} > 0$, so it is strictly convex on $[2, \frac{d}{5}]$ with endpoint values $g(2) = \frac{d}{2} + 6 < d$ and $g(\frac{d}{5}) = \frac{2d}{5} + 7 < d$ (both true for $d \ge 16$). Hence $m(k' + 1) < 2d$.
    Thus $d < mk' < 2d - m$, so $d + m < 3d - mk' < 2d$. Because $m$ is odd, $mk = m(d - k') \equiv d - mk' \equiv 3d - mk' \pmod{2d}$, so $(mk) \bmod 2d = 3d - mk' \in (d + m, 2d)$.

  Since these four ranges cover all integers in $\{3, \dots, d - 2\} \cup \{d + 2, \dots, 2d - 2\}$, Claim A is proved. $\square$

  Now choose a pair $(\alpha, \beta) \in \{(u, v), (v, u)\}$ as follows:
  - If $d$ is even: note that $v_2(u) = v_2(d)$ and $v_2(v) = v_2(d)$ cannot both hold (otherwise $2 \mid g_u$ and $2 \mid g_v$, contradicting $\gcd(g_u, g_v) = 1$).
    - If $v_2(u) = v_2(d)$, then $g_v$ is odd, so $v_2(v) = 0 < v_2(d)$; set $(\alpha, \beta) = (v, u)$.
    - If $v_2(v) = v_2(d)$, then $g_u$ is odd, so $v_2(u) = 0 < v_2(d)$; set $(\alpha, \beta) = (u, v)$.
    - If $v_2(u) < v_2(d)$ and $v_2(v) < v_2(d)$, then since $\gcd(g_u, g_v) = 1$, $g_u$ and $g_v$ cannot both equal $2$; choose $(\alpha, \beta) \in \{(u, v), (v, u)\}$ so that $g_\alpha = \gcd(\alpha, d) \ne 2$.
  - If $d$ is odd: both $u$ and $v$ are odd, so $g_u$ and $g_v$ are odd (hence neither equals $2$); set $(\alpha, \beta) = (u, v)$.

  In every case, $g = \gcd(\alpha, d) \ne 2$, and either $d$ is odd (with $\alpha$ odd) or $v_2(\alpha) < v_2(d)$. Also $\alpha + \beta + w_0 = 0$, $\gcd(\beta, g) = 1$ (since $g \mid \alpha, g \mid d$, and $\gcd(\alpha, \beta, d) = 1$), and $d \nmid \alpha$ (since $0 < s < d$ and $-d < t - s < 0$).

  - **Subcase 5c(i): $g = 1$.**
    Then $\alpha$ is odd (if $d$ is even, $v_2(\alpha) < v_2(d)$ and $2 \nmid g$ force $\alpha$ odd; if $d$ is odd, $\alpha$ is already odd), so $\gcd(\alpha, 2d) = 1$. Let $\alpha^{-1}$ be the (odd) multiplicative inverse of $\alpha$ modulo $2d$, and let $k = (-\beta \alpha^{-1}) \bmod 2d \in \{0, 1, \dots, 2d - 1\}$.
    We verify that $k \notin \{0, 1, 2, d - 1, d, d + 1, 2d - 1\}$:
    - $k \equiv 0, d \pmod{2d} \iff \beta \equiv 0, d \pmod{2d}$, impossible since $\beta \in \{u, v\}$ and neither $u$ nor $v$ is $\equiv 0, d \pmod{2d}$.
    - $k \equiv 1, d + 1 \pmod{2d} \iff \alpha + \beta \equiv 0, d \pmod{2d} \iff w_0 \equiv 0, d \pmod{2d}$, impossible since $-d < w_0 = -t < 0$.
    - $k \equiv 2d - 1 \pmod{2d} \iff \alpha \equiv \beta \pmod{2d} \iff u \equiv v \pmod{2d} \iff 2s \equiv t \pmod{2d}$, impossible since $0 < s < 2s - t < 2d$ (as $0 < t < s < d$).
    - $k \equiv 2 \pmod{2d} \iff \alpha \equiv w_0 \pmod{2d}$:
      - if $\alpha = u$: $s + t \equiv 0 \pmod{2d}$, impossible since $0 < s + t \le d < 2d$;
      - if $\alpha = v$: $t - s \equiv -t \pmod{2d} \iff s \equiv 2t \pmod{2d}$, impossible since $0 < s < d$, $0 < 2t \le d$ (as $t \le d - s \le d/2$), and $s \ne 2t$ (Case 3 excluded).
    - $k \equiv d - 1 \pmod{2d} \iff \beta \equiv \alpha + d \pmod{2d} \iff u - v \equiv d \pmod{2d}$ (since $2d \equiv 0$, swapping $\alpha, \beta$ preserves the congruence mod $2d$ up to $d$), i.e., $2s - t \equiv d \pmod{2d}$. Since $0 < s < 2s - t < 2d$, this forces $2s = d + t$, impossible (Case 4 excluded).

    Therefore $k \in \{3, \dots, d - 2\} \cup \{d + 2, \dots, 2d - 2\}$. By Claim A, choose an odd $m \in \{1, \dots, d - 1\}$ such that $d + m < (mk) \bmod 2d < 2d$. Set $m_0 = (m \alpha^{-1}) \bmod 2d$, which is odd. Then:
    - $(m_0 \alpha) \bmod 2d = m \in (0, d)$,
    - $(m_0 \beta) \bmod 2d = (-mk) \bmod 2d = 2d - ((mk) \bmod 2d) \in (0, d - m) \subset (0, d)$,
    - $(m_0 \alpha \bmod 2d) + (m_0 \beta \bmod 2d) < m + (d - m) = d$, so $(m_0 w_0) \bmod 2d = 2d - ((m_0 \alpha \bmod 2d) + (m_0 \beta \bmod 2d)) \in (d, 2d)$.
    Thus (II) holds, and Lemma 3 applies.

  - **Subcase 5c(ii): $g \ge 3$.**
    Write $\alpha = g \alpha'$ and $d = g d'$, so $\gcd(\alpha', d') = 1$ and $d' > 1$ (since $d \nmid \alpha$). Moreover, $\alpha'$ is odd: if $d$ is odd then $\alpha$ is odd; if $d$ is even then $v_2(\alpha) < v_2(d)$ forces $v_2(\alpha) = v_2(g)$, so $\alpha' = \alpha/g$ is odd and $d' = d/g$ is even. Thus $\gcd(\alpha', 2d') = 1$.

    Choose $m_1$ such that $m_1 \alpha' \equiv 1 \pmod{2d'}$; since $2d'$ is even, $m_1$ is odd, and multiplying by $g$ yields $m_1 \alpha \equiv g \pmod{2d}$. For each $j \in \{0, 1, \dots, g - 1\}$, set $m_j = (m_1 + 2d' j) \bmod 2d$. Then every $m_j$ is odd and satisfies $(m_j \alpha) \bmod 2d = g \in (0, d)$ (since $g \le d/d' \le d/2$).

    Write $m_1 \beta = 2d' q_0 + r_0$ with $0 \le r_0 < 2d'$. Then
    $$m_j \beta \equiv r_0 + 2d'(q_0 + j\beta) \pmod{2d}.$$
    Because $\gcd(\beta, g) = 1$, as $j$ ranges over $\{0, 1, \dots, g - 1\}$, the residue $(q_0 + j\beta) \bmod g$ covers all of $\{0, 1, \dots, g - 1\}$. In particular, some $j^*$ yields $(m_{j^*} \beta) \bmod 2d = r_0$ if $r_0 > 0$, or $(m_{j^*} \beta) \bmod 2d = 2d'$ if $r_0 = 0$. In either case,
    $$0 < (m_{j^*} \beta) \bmod 2d \le 2d' = \frac{2d}{g}.$$
    We verify that $\frac{2d}{g} < d - g$, i.e., $d(g - 2) > g^2$:
    - If $d$ is even, then $d'$ is even, so $d' \ge 2$ and $d \ge 2g$. For $g = 3$, $d(3 - 2) = d > 9$ (as $d \ge 16$). For $g = 4$, $2d > 16$ (as $d \ge 16$). For $g = 5$, $3d > 25$ (as $d \ge 16$). For $g \ge 6$, $d(g - 2) \ge 2g(g - 2) = g^2 + g(g - 4) > g^2$.
    - If $d$ is odd, then $d'$ is odd and $d' > 1$, so $d' \ge 3$ and $d \ge 3g$ (with $g \ge 3$ odd). For $g = 3$, $d(3 - 2) = d > 9$ (as $d \ge 16$). For $g \ge 5$, $d(g - 2) \ge 3g(g - 2) = g^2 + 2g(g - 3) > g^2$.

    Hence, setting $m_0 = m_{j^*}$, we have $0 < (m_0 \alpha) \bmod 2d = g < d$ and $0 < (m_0 \beta) \bmod 2d < d - g$, so their sum lies in $(0, d)$ and therefore $(m_0 w_0) \bmod 2d \in (d, 2d)$. Thus (II) holds, and Lemma 3 applies.

This completes all five cases and proves Conjecture 1 for every $m \ge 3$ and every admissible $(x_1, x_2, y_1, y_2)$. $\square$

---

## Immediate Consequence (via Theorem 4 of the Paper)

In Section 4 (Theorem 4, pp. 37–39 / PDF pp. 12–14), Becker, Blanchet-Sadri, Flapan, and Watkins prove that for all integers $k \ge 3$ and $m \ge 4$, if Conjecture 1 holds, then the maximum number of holes that can be filled in an $m$-uniform unavoidable set of size $k + \binom{k}{2}$ over a $k$-letter alphabet $A_k$ while preserving unavoidability is $m - 1$ if $m$ is even and $m$ if $m$ is odd, i.e.,
$$H^k_{m, k+\binom{k}{2}} = \begin{cases} \bigl(k + \binom{k}{2}\bigr)(m - 2) - (m - 1) & \text{if } m \ge 4 \text{ is even,} \\ \bigl(k + \binom{k}{2}\bigr)(m - 2) - m & \text{if } m \ge 4 \text{ is odd.} \end{cases}$$
Combining our theorem with their proof of Theorem 4 makes this formula unconditional.

---

## Scope and Non-Claims

- This proof settles Conjecture 1 (Section 3.2, p. 31 / PDF p. 6) completely and unconditionally for all $m \ge 3$ and all nonnegative integers $x_1, x_2, y_1, y_2$ with $x_1 + x_2 = y_1 + y_2 = m - 3$ and $y_1 \le x_2 \le x_1 \le y_2$.
- For the finite list of $46$ primitive triples in Subcase 5b ($2 \le d \le 15$), an explicit odd multiplier $m_0$ is tabulated above and checked in [verify.py](verify.py); the proof for all $d \ge 16$ and for Cases 1–4 and Subcase 5a is completely analytic and requires no computer assistance.
- The deduction of the unconditional formula for $H^k_{m, k+\binom{k}{2}}$ ($k \ge 3, m \ge 4$) relies on the authors' proof of Theorem 4 (pp. 37–39), which we do not re-verify here.
- We do not claim minimality of the periods of the constructed avoiding words, nor any results for set sizes larger than $k + \binom{k}{2}$ or non-uniform partial word lengths.
