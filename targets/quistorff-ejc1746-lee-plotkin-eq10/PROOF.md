# Proof of Equality in Equation (10) of Quistorff (2003)

**Theorem.** Let $q \ge 3$ be an odd integer, let $u \ge 0$ be an integer, and write $u = aq + b$ with integers $a \ge 0$ and $0 \le b < q$. Then

$$P_q^L(u) = a(u + b)\frac{q^2 - 1}{8} + P_q^L(b),$$

where $P_q^L(0) = P_q^L(1) = 0$ and, for $u \ge 2$,

$$P_q^L(u) = \max \left\{ \sum_{\{j,k\} \subseteq \{0,\dots,u-1\}} d_L(v^{(j)}, v^{(k)}) \;\middle|\; (v^{(0)}, \dots, v^{(u-1)}) \in (\mathbb{Z}/q\mathbb{Z})^u \right\}.$$

Equivalently,

$$P_q^L(u) = \begin{cases} \dfrac{q u^2 - (q a^2 + 2ab + 2b)}{8} & \text{if } b \text{ is even}, \\[10pt] \dfrac{q u^2 - (q a^2 + q + 2ab)}{8} & \text{if } b \text{ is odd}. \end{cases}$$

*(This settles the conjecture stated on p. 7 of Quistorff, E-JC 10 (2003), #N6, right after Theorem 6.)*

---

## Proof

For $u \in \{0, 1\}$, we have $a = 0$ and $b = u$, so both sides equal $0$ by convention. Assume now that $u \ge 2$, and write $q = 2m + 1$ with integer $m \ge 1$.

The lower bound

$$P_q^L(u) \ge a(u + b)\frac{q^2 - 1}{8} + P_q^L(b)$$

is Theorem 6 (eq. (10), p. 6) of Quistorff (2003). (For completeness, when $b \ge 2$ we have $f(b)q \ge q > b - 1$, so Theorem 5 gives $P_q^L(b) = N_q^L(b)$ achieved by $v^{(j)} = \lfloor jq/b \rfloor$; when $b \in \{0, 1\}$, $P_q^L(b) = 0$. Taking $a$ copies of each element of $\mathbb{Z}/q\mathbb{Z}$ together with an optimal $b$-tuple yields the stated lower bound: $a^2 P_q^L(q) + P_q^L(b) + ab \cdot 2\sum_{i=0}^{m} i = a^2 q \frac{q^2-1}{8} + P_q^L(b) + ab \frac{q^2-1}{4} = a(u+b)\frac{q^2-1}{8} + P_q^L(b)$.)

It remains to prove the matching upper bound for an arbitrary tuple $(v^{(0)}, \dots, v^{(u-1)}) \in (\mathbb{Z}/q\mathbb{Z})^u$.

### Step 1: Multiplicity form and alternating cyclic transform

For each $r \in \{0, \dots, q-1\}$, let $c_r := |\{i \in \{0, \dots, u-1\} : v^{(i)} = r\}| \in \mathbb{Z}_{\ge 0}$, so that $\sum_{r=0}^{q-1} c_r = u$. Since $d_L(r, r) = 0$ and $d_L(r, s) = d_L(s, r)$, we have

$$2 \sum_{\{j,k\} \subseteq \{0,\dots,u-1\}} d_L(v^{(j)}, v^{(k)}) = \sum_{r=0}^{q-1} \sum_{s=0}^{q-1} c_r c_s d_L(r, s). \tag{1}$$

Extend the sequence $c$ periodically modulo $q$ (so $c_r := c_{r \bmod q}$ for all $r \in \mathbb{Z}$), and define $q$ integers $Z_0, \dots, Z_{q-1}$ by

$$Z_j := \sum_{t=0}^{q-1} (-1)^t c_{j + mt} \qquad (j = 0, \dots, q-1).$$

### Step 2: Sum and parity of $Z_0, \dots, Z_{q-1}$

**Claim 1.** $\sum_{j=0}^{q-1} Z_j = u$, and $Z_j \equiv u \pmod 2$ for every $j \in \{0, \dots, q-1\}$.

*Proof.* For each fixed $t$, the map $j \mapsto (j + mt) \bmod q$ is a bijection on $\{0, \dots, q-1\}$, so $\sum_{j=0}^{q-1} c_{j+mt} = u$. Because $q$ is odd, $\sum_{t=0}^{q-1} (-1)^t = 1$, giving

$$\sum_{j=0}^{q-1} Z_j = \sum_{t=0}^{q-1} (-1)^t \sum_{j=0}^{q-1} c_{j + mt} = u \sum_{t=0}^{q-1} (-1)^t = u.$$

Next, since $q - 2m = 1$, we have $\gcd(m, q) = 1$. Therefore, for each fixed $j$, the map $t \mapsto (j + mt) \bmod q$ is a bijection on $\{0, \dots, q-1\}$. Since $(-1)^t \equiv 1 \pmod 2$ for every $t$,

$$Z_j = \sum_{t=0}^{q-1} (-1)^t c_{j + mt} \equiv \sum_{t=0}^{q-1} c_{j + mt} = \sum_{r=0}^{q-1} c_r = u \pmod 2.$$
$\square$

### Step 3: Exact quadratic identity

**Claim 2.**

$$\sum_{j=0}^{q-1} Z_j^2 = q u^2 - 8 \sum_{\{j,k\} \subseteq \{0,\dots,u-1\}} d_L(v^{(j)}, v^{(k)}).$$

*Proof.* Expanding the squares gives

$$\sum_{j=0}^{q-1} Z_j^2 = \sum_{t=0}^{q-1} \sum_{t'=0}^{q-1} (-1)^{t + t'} \sum_{j=0}^{q-1} c_{j + mt} c_{j + mt'}.$$

For each pair $(t, t') \in \{0, \dots, q-1\}^2$, substitute $r := (j + mt) \bmod q$; as $j$ runs over $\{0, \dots, q-1\}$, $r$ runs over $\{0, \dots, q-1\}$ once, and $(j + mt') \bmod q = (r + m(t' - t)) \bmod q$. Grouping pairs $(t, t')$ by the unique $h \in \{0, \dots, q-1\}$ satisfying $t' - t \equiv h \pmod q$, we obtain

$$\sum_{j=0}^{q-1} Z_j^2 = \sum_{h=0}^{q-1} \alpha_h \sum_{r=0}^{q-1} c_r c_{r + mh}, \qquad \alpha_h := \sum_{\substack{0 \le t, t' \le q-1 \\ t' - t \equiv h \pmod q}} (-1)^{t + t'}.$$

For a fixed $h \in \{0, \dots, q-1\}$, each $t \in \{0, \dots, q-1\}$ determines a unique $t' \in \{0, \dots, q-1\}$ with $t' \equiv t + h \pmod q$:

- For $0 \le t \le q - 1 - h$ ($q - h$ values of $t$), we have $t' = t + h$, so $t + t' = 2t + h$ and $(-1)^{t+t'} = (-1)^h$.
- For $q - h \le t \le q - 1$ ($h$ values of $t$; empty when $h = 0$), we have $t' = t + h - q$, so $t + t' = 2t + h - q$ and $(-1)^{t+t'} = -(-1)^h$ because $q$ is odd.

Summing the two ranges yields

$$\alpha_h = (-1)^h (q - h) - (-1)^h h = (-1)^h (q - 2h) \qquad (0 \le h \le q-1).$$

Now fix any ordered pair $(r, s) \in \{0, \dots, q-1\}^2$. Because $\gcd(m, q) = 1$, there is a unique $h \in \{0, \dots, q-1\}$ such that $mh \equiv s - r \pmod q$, so the coefficient of $c_r c_s$ in $\sum_{j=0}^{q-1} Z_j^2$ is $\alpha_h$. Let $d := d_L(r, s) = \min\{|r - s|, q - |r - s|\} \in \{0, 1, \dots, m\}$. There are three cases:

1. **$d = 0$:** Then $s - r \equiv 0 \pmod q$, so $h = 0$ and $\alpha_0 = (-1)^0 q = q = q - 4d$.
2. **$1 \le d \le m$ and $s - r \equiv -d \pmod q$:** Since $2m = q - 1$, we have $2d \in \{2, 4, \dots, q - 1\} \subseteq \{0, \dots, q - 1\}$ and $m(2d) = (q - 1)d \equiv -d \equiv s - r \pmod q$. By uniqueness, $h = 2d$ (even), so
   $$\alpha_h = (-1)^{2d}(q - 4d) = q - 4d.$$
3. **$1 \le d \le m$ and $s - r \equiv +d \pmod q$:** We have $q - 2d \in \{1, 3, \dots, q - 2\} \subseteq \{0, \dots, q - 1\}$ and $m(q - 2d) \equiv -m(2d) \equiv +d \equiv s - r \pmod q$. By uniqueness, $h = q - 2d$ (odd, since $q$ is odd), so
   $$\alpha_h = (-1)^{q - 2d}\bigl(q - 2(q - 2d)\bigr) = -(4d - q) = q - 4d.$$

Thus $\alpha_h = q - 4 d_L(r, s)$ for every pair $(r, s) \in \{0, \dots, q-1\}^2$. Combining this with (1) and $\sum_{r=0}^{q-1} c_r = u$ gives

$$\sum_{j=0}^{q-1} Z_j^2 = \sum_{r=0}^{q-1} \sum_{s=0}^{q-1} c_r c_s \bigl(q - 4 d_L(r, s)\bigr) = q u^2 - 4 \sum_{r=0}^{q-1} \sum_{s=0}^{q-1} c_r c_s d_L(r, s) = q u^2 - 8 \sum_{\{j,k\} \subseteq \{0,\dots,u-1\}} d_L(v^{(j)}, v^{(k)}).$$
$\square$

### Step 4: Exact lower bound on $\sum_{j=0}^{q-1} Z_j^2$

**Claim 3.** Let $p := u \bmod 2 \in \{0, 1\}$, and write $s := \frac{u - qp}{2} \in \mathbb{Z}$ as $s = q x_0 + r_0$ with $x_0 \in \mathbb{Z}$ and $0 \le r_0 < q$. Then

$$\sum_{j=0}^{q-1} Z_j^2 \ge (q - r_0)(p + 2x_0)^2 + r_0(p + 2x_0 + 2)^2.$$

*Proof.* First, since $q$ is odd, $qp \equiv p \equiv u \pmod 2$, so $s$ is indeed an integer. By Claim 1, each $Z_j$ satisfies $Z_j \equiv p \pmod 2$, so we may write $Z_j = p + 2 x_j$ with $x_j \in \mathbb{Z}$. Then $qp + 2\sum_{j=0}^{q-1} x_j = \sum_{j=0}^{q-1} Z_j = u$, giving $\sum_{j=0}^{q-1} x_j = s = q x_0 + r_0$.

For every integer $x_j$, the product $(x_j - x_0)(x_j - x_0 - 1)$ of two consecutive integers is nonnegative, i.e.,

$$x_j^2 \ge (2x_0 + 1) x_j - x_0(x_0 + 1).$$

Summing over $j = 0, \dots, q - 1$ gives

$$\sum_{j=0}^{q-1} x_j^2 \ge (2x_0 + 1)(q x_0 + r_0) - q x_0(x_0 + 1) = q x_0^2 + r_0(2x_0 + 1) = (q - r_0) x_0^2 + r_0 (x_0 + 1)^2.$$

Consequently,

$$\begin{aligned}
\sum_{j=0}^{q-1} Z_j^2
&= \sum_{j=0}^{q-1} (p + 2x_j)^2
= q p^2 + 4p s + 4 \sum_{j=0}^{q-1} x_j^2 \\
&\ge q p^2 + 4p\bigl((q - r_0)x_0 + r_0(x_0 + 1)\bigr) + 4\bigl((q - r_0)x_0^2 + r_0(x_0 + 1)^2\bigr) \\
&= (q - r_0)(p + 2x_0)^2 + r_0(p + 2x_0 + 2)^2.
\end{aligned}$$
$\square$

### Step 5: Evaluating the bound for $u = aq + b$

Write $u = aq + b$ with $a \in \mathbb{Z}_{\ge 0}$ and $0 \le b < q$. We consider the parity of $b$.

**Case 1: $b$ is even** ($0 \le b \le q - 1$).
Let $\varepsilon := a \bmod 2 \in \{0, 1\}$. Since $q$ is odd and $b$ is even, $u = aq + b \equiv a \equiv \varepsilon \pmod 2$, so $p = \varepsilon$. Then

$$s = \frac{u - qp}{2} = \frac{(a - \varepsilon)q + b}{2} = q \cdot \frac{a - \varepsilon}{2} + \frac{b}{2}.$$

Since $\frac{a - \varepsilon}{2} \in \mathbb{Z}$ and $0 \le \frac{b}{2} \le \frac{q-1}{2} < q$, the unique Euclidean division parameters in Claim 3 are $x_0 = \frac{a - \varepsilon}{2}$ and $r_0 = \frac{b}{2}$. Hence $p + 2x_0 = a$ and $p + 2x_0 + 2 = a + 2$, so Claim 3 gives

$$\sum_{j=0}^{q-1} Z_j^2 \ge \left(q - \frac{b}{2}\right) a^2 + \frac{b}{2}(a + 2)^2 = q a^2 + 2ab + 2b.$$

By Claim 2,

$$\sum_{\{j,k\} \subseteq \{0,\dots,u-1\}} d_L(v^{(j)}, v^{(k)}) = \frac{q u^2 - \sum_{j=0}^{q-1} Z_j^2}{8} \le \frac{q(aq + b)^2 - (q a^2 + 2ab + 2b)}{8}.$$

Expanding the numerator,

$$\begin{aligned}
q(aq + b)^2 - (q a^2 + 2ab + 2b)
&= a^2 q^3 + 2ab q^2 + b^2 q - q a^2 - 2ab - 2b \\
&= a(aq + 2b)(q^2 - 1) + (b^2 q - 2b) \\
&= a(u + b)(q^2 - 1) + (b^2 q - 2b).
\end{aligned}$$

Finally, check that $\frac{b^2 q - 2b}{8} = P_q^L(b)$:

- If $b = 0$, then $\frac{0}{8} = 0 = P_q^L(0)$.
- If $b \ge 2$ (even), then since $b < q$ we have $f(b)q = 2q > b - 1$, so Theorem 5 of Quistorff (2003) gives (using $\lfloor q/2 \rfloor = (q - 1)/2$ for odd $q$)
  $$P_q^L(b) = N_q^L(b) = \frac{b(b - 2)}{8} q + \frac{b}{2} \cdot \frac{q - 1}{2} = \frac{b^2 q - 2bq + 2bq - 2b}{8} = \frac{b^2 q - 2b}{8}.$$

*(Note: setting $a = 0$ in the bound above also directly implies $P_q^L(b) \le \frac{b^2 q - 2b}{8}$ without relying on Theorem 2.)*

Therefore,

$$\sum_{\{j,k\} \subseteq \{0,\dots,u-1\}} d_L(v^{(j)}, v^{(k)}) \le a(u + b)\frac{q^2 - 1}{8} + P_q^L(b).$$

**Case 2: $b$ is odd** ($1 \le b \le q - 2$).
Let $\varepsilon := (a - 1) \bmod 2 \in \{0, 1\}$. Since $q$ and $b$ are both odd, $u = aq + b \equiv a + 1 \equiv a - 1 \equiv \varepsilon \pmod 2$, so $p = \varepsilon$. Then

$$s = \frac{u - qp}{2} = \frac{(a - \varepsilon)q + b}{2} = \frac{(a - 1 - \varepsilon)q + (q + b)}{2} = q \cdot \frac{a - 1 - \varepsilon}{2} + \frac{q + b}{2}.$$

Here $a - 1 - \varepsilon$ is even, $q + b$ is even, and $1 \le \frac{q+b}{2} \le \frac{2q-2}{2} = q - 1 < q$, so the unique Euclidean division parameters in Claim 3 are $x_0 = \frac{a - 1 - \varepsilon}{2}$ and $r_0 = \frac{q + b}{2}$ (with $q - r_0 = \frac{q - b}{2}$). Hence $p + 2x_0 = a - 1$ and $p + 2x_0 + 2 = a + 1$, so Claim 3 gives

$$\sum_{j=0}^{q-1} Z_j^2 \ge \frac{q - b}{2}(a - 1)^2 + \frac{q + b}{2}(a + 1)^2 = q(a^2 + 1) + 2ab.$$

By Claim 2,

$$\sum_{\{j,k\} \subseteq \{0,\dots,u-1\}} d_L(v^{(j)}, v^{(k)}) = \frac{q u^2 - \sum_{j=0}^{q-1} Z_j^2}{8} \le \frac{q(aq + b)^2 - (q a^2 + q + 2ab)}{8}.$$

Expanding the numerator,

$$\begin{aligned}
q(aq + b)^2 - (q a^2 + q + 2ab)
&= a^2 q^3 + 2ab q^2 + b^2 q - q a^2 - q - 2ab \\
&= a(aq + 2b)(q^2 - 1) + (b^2 - 1)q \\
&= a(u + b)(q^2 - 1) + (b^2 - 1)q.
\end{aligned}$$

Finally, check that $\frac{(b^2 - 1)q}{8} = P_q^L(b)$:

- If $b = 1$, then $\frac{0}{8} = 0 = P_q^L(1)$.
- If $b \ge 3$ (odd), then since $b < q$ we have $f(b)q = q > b - 1$, so Theorem 5 of Quistorff (2003) gives
  $$P_q^L(b) = N_q^L(b) = \frac{b^2 - 1}{8} q.$$

Therefore,

$$\sum_{\{j,k\} \subseteq \{0,\dots,u-1\}} d_L(v^{(j)}, v^{(k)}) \le a(u + b)\frac{q^2 - 1}{8} + P_q^L(b).$$

---

### Conclusion

In both cases, every tuple $(v^{(0)}, \dots, v^{(u-1)}) \in (\mathbb{Z}/q\mathbb{Z})^u$ satisfies

$$\sum_{\{j,k\} \subseteq \{0,\dots,u-1\}} d_L(v^{(j)}, v^{(k)}) \le a(u + b)\frac{q^2 - 1}{8} + P_q^L(b).$$

Taking the maximum over all tuples yields $P_q^L(u) \le a(u + b)\frac{q^2 - 1}{8} + P_q^L(b)$. Combining this with the lower bound (10) from Theorem 6 proves exact equality for all odd $q \ge 3$ and all $u \ge 0$. $\blacksquare$

---

## Numerical Checks

- Paper examples (p. 7): $P_3^L(5) = 8 < 9 = N_3^L(5)$ ($a = 1, b = 2$) and $P_3^L(8) = 21 < 22 = N_3^L(8)$ ($a = 2, b = 2$).
- Strict improvement over the floored Wyner–Graham bound for $u > q$: at $q = 11, u = 16$ ($a = 1, b = 5$), equality in (10) gives $P_{11}^L(16) = 1 \cdot 21 \cdot 15 + 33 = 348$, whereas $\lfloor Q_{11}^L(16) \rfloor = \lfloor 16^2 \cdot 120 / 88 \rfloor = \lfloor 3840 / 11 \rfloor = 349$.
- All algebraic identities, Claims 1–3, exhaustive brute-force evaluations of $P_q^L(u)$ over all multiplicity vectors, and explicit Theorem 6 extremal tuples are checked with pure integer arithmetic in [verify.py](verify.py).
