# Disproof of Conjecture 3.9 of Garcia-Armas (`arXiv:0912.0684v2`)

## Statement

Conjecture 3.9 of Mario Garcia-Armas, *"A Common Formula for Certain Generalized Hankel Transforms"* (`arXiv:0912.0684v2`, Section 3.1, L370–372), asserts that for the sequence of reciprocals of Catalan numbers
$$a_m = \frac{1}{C_m} = \frac{m+1}{\binom{2m}{m}} \qquad (m \ge 0),$$
or the sequence of reciprocals of even central binomial coefficients $b_m = \binom{2m}{m}^{-1}$ ($m \ge 0$), every Hankel matrix
$$H_n^{(k)} = \bigl(a_{k+i+j}\bigr)_{0 \le i,j \le n-1} \qquad (n \ge 1,\; k \ge 0)$$
defined in equation `(1.1)` (`\label{Matrix_H_n_k}`, L35–43) has an inverse whose entries are all integers.

We disprove Conjecture 3.9 unconditionally for the reciprocal Catalan sequence $(a_m)_{m \ge 0}$ — both by the minimal counterexample $(n, k) = (2, 2)$ and by a complete exact characterization of all $k \ge 0$ for which $(H_2^{(k)})^{-1} \notin \mathbb{Z}^{2\times 2}$ (yielding infinitely many counterexamples, including $k = 3^r - 1$ for every integer $r \ge 1$).

---

## Theorem 1 (Minimal Counterexample)

For $a_m = 1/C_m$ and $(n, k) = (2, 2)$, the matrix $H_2^{(2)}$ is nonsingular and
$$\bigl(H_2^{(2)}\bigr)^{-1} = \begin{pmatrix} -50/3 & 140/3 \\ 140/3 & -350/3 \end{pmatrix} \notin \mathbb{Z}^{2\times 2}.$$
Hence Conjecture 3.9 of `arXiv:0912.0684v2` is **false**.

### Proof

The Catalan numbers $C_m = \frac{1}{m+1}\binom{2m}{m}$ satisfy $C_2 = \frac{1}{3}\binom{4}{2} = 2$, $C_3 = \frac{1}{4}\binom{6}{3} = 5$, and $C_4 = \frac{1}{5}\binom{8}{4} = 14$. Therefore
$$H_2^{(2)} = \begin{pmatrix} a_2 & a_3 \\ a_3 & a_4 \end{pmatrix} = \begin{pmatrix} 1/2 & 1/5 \\ 1/5 & 1/14 \end{pmatrix}.$$
Its determinant is
$$\det H_2^{(2)} = \frac{1}{2}\cdot\frac{1}{14} - \left(\frac{1}{5}\right)^2 = \frac{1}{28} - \frac{1}{25} = -\frac{3}{700} \neq 0.$$
Consequently,
$$\bigl(H_2^{(2)}\bigr)^{-1} = -\frac{700}{3}\begin{pmatrix} 1/14 & -1/5 \\ -1/5 & 1/2 \end{pmatrix} = \begin{pmatrix} -50/3 & 140/3 \\ 140/3 & -350/3 \end{pmatrix}.$$
Direct multiplication confirms
$$\begin{pmatrix} 1/2 & 1/5 \\ 1/5 & 1/14 \end{pmatrix} \begin{pmatrix} -50/3 & 140/3 \\ 140/3 & -350/3 \end{pmatrix} = \begin{pmatrix} (-25+28)/3 & (70-70)/3 \\ (-10+10)/3 & (28-25)/3 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}.$$
Since $3 \nmid 50$, $3 \nmid 140$, and $3 \nmid 350$, none of the four entries of $(H_2^{(2)})^{-1}$ is an integer. $\square$

---

## Theorem 2 (Exact Characterization at $n = 2$)

Let $a_m = 1/C_m$ ($m \ge 0$) and let $k \ge 0$ be an integer. Then $H_2^{(k)}$ is nonsingular with exact inverse
$$\bigl(H_2^{(k)}\bigr)^{-1} = \frac{1}{3}\begin{pmatrix} -C_k(k+3)(2k+1) & 2C_k(2k+1)(2k+3) \\ 2C_k(2k+1)(2k+3) & -2C_{k+1}(2k+1)(2k+3) \end{pmatrix}. \tag{1}$$
Moreover, the following three conditions are equivalent:
1. $(H_2^{(k)})^{-1} \notin \mathbb{Z}^{2\times 2}$.
2. None of the four entries of $(H_2^{(k)})^{-1}$ is an integer (in fact, every entry has exact $3$-adic valuation $-1$).
3. $k + 1 = \sum_{i \in S} 3^i$ for some nonempty finite set $S \subset \mathbb{Z}_{\ge 1}$ (equivalently, $3 \mid (k+1)$ and every base-$3$ digit of $k+1$ belongs to $\{0,1\}$).

In particular, Conjecture 3.9 fails at $n = 2$ for infinitely many $k$, including $k = 3^r - 1$ for every integer $r \ge 1$ ($k = 2, 8, 26, 80, \dots$), as well as $k = 11, 29, 35, 38, \dots$.

### Proof

**Step 1 (Closed form of $(H_2^{(k)})^{-1}$).**
Recall that for every integer $m \ge 0$,
$$C_{m+1} = \frac{1}{m+2}\binom{2m+2}{m+1} = \frac{1}{m+2}\cdot\frac{(2m+2)(2m+1)}{(m+1)^2}\binom{2m}{m} = \frac{2(2m+1)}{m+2} C_m. \tag{2}$$
In particular, $C_m > 0$ for all $m \ge 0$, so $a_m = 1/C_m$ satisfies
$$\frac{a_{k+1}}{a_k} = \frac{k+2}{2(2k+1)}, \qquad \frac{a_{k+2}}{a_k} = \frac{a_{k+1}}{a_k}\cdot\frac{a_{k+2}}{a_{k+1}} = \frac{(k+2)(k+3)}{4(2k+1)(2k+3)}.$$
Thus
$$\begin{aligned}
\det H_2^{(k)} = a_k a_{k+2} - a_{k+1}^2
&= a_k^2 \cdot \frac{(k+2)\bigl[(k+3)(2k+1) - (k+2)(2k+3)\bigr]}{4(2k+1)^2(2k+3)} \\
&= a_k^2 \cdot \frac{(k+2)\bigl[(2k^2+7k+3) - (2k^2+7k+6)\bigr]}{4(2k+1)^2(2k+3)} \\
&= \frac{-3(k+2)\,a_k^2}{4(2k+1)^2(2k+3)} \neq 0.
\end{aligned}$$
Using $a_k^{-1} = C_k$, $a_{k+2}/a_k = \frac{(k+2)(k+3)}{4(2k+1)(2k+3)}$, $a_{k+1}/a_k = \frac{k+2}{2(2k+1)}$, and $\frac{2(2k+1)}{k+2}C_k = C_{k+1}$ from $(2)$:
- Entry $(0,0)$: $\dfrac{a_{k+2}}{\det H_2^{(k)}} = -\dfrac{4(2k+1)^2(2k+3)}{3(k+2)a_k}\cdot\dfrac{(k+2)(k+3)}{4(2k+1)(2k+3)} = -\dfrac{C_k(k+3)(2k+1)}{3}$.
- Entries $(0,1)$ and $(1,0)$: $-\dfrac{a_{k+1}}{\det H_2^{(k)}} = \dfrac{4(2k+1)^2(2k+3)}{3(k+2)a_k}\cdot\dfrac{k+2}{2(2k+1)} = \dfrac{2C_k(2k+1)(2k+3)}{3}$.
- Entry $(1,1)$: $\dfrac{a_k}{\det H_2^{(k)}} = -\dfrac{4(2k+1)^2(2k+3)}{3(k+2)}\,C_k = -\dfrac{2C_{k+1}(2k+1)(2k+3)}{3}$.

This establishes $(1)$.

**Step 2 (Equivalence of (1), (2), and "$k \equiv 2 \pmod 3$ and $3 \nmid C_k$").**
Since $C_k, C_{k+1} \in \mathbb{Z}$, all four numerators in $(1)$ are integers, and the denominator is $3$.
- If $k \equiv 0 \pmod 3$, then $3 \mid (k+3)$ and $3 \mid (2k+3)$, so all four entries of $(H_2^{(k)})^{-1}$ are integers.
- If $k \equiv 1 \pmod 3$, then $3 \mid (2k+1)$, so all four entries of $(H_2^{(k)})^{-1}$ are integers.
- If $k \equiv 2 \pmod 3$, then modulo $3$ we have $k+3 \equiv 2$, $2k+1 \equiv 2$, $2k+3 \equiv 1$, $k+2 \equiv 1$, and $2 \equiv 2$, none of which is $0 \pmod 3$. From $(2)$ with $m = k$, $v_3(C_{k+1}) = v_3(C_k) + v_3(2) + v_3(2k+1) - v_3(k+2) = v_3(C_k)$. Therefore all four entries of $(H_2^{(k)})^{-1}$ have exact $3$-adic valuation $v_3(C_k) - 1$.

Thus (1) $\iff$ (2) $\iff$ ($k \equiv 2 \pmod 3$ and $3 \nmid C_k$).

**Step 3 (Base-$3$ characterization of $k \equiv 2 \pmod 3$ and $3 \nmid C_k$).**
For any nonnegative integer $N$, let $s_3(N)$ denote the sum of its base-$3$ digits. By Legendre's formula, $v_3(N!) = (N - s_3(N))/2$, so
$$v_3\!\binom{2k}{k} = v_3((2k)!) - 2v_3(k!) = \frac{2s_3(k) - s_3(2k)}{2}.$$
When adding $k$ to $k$ in base $3$, let $c_j \in \{0, 1\}$ denote the carry into position $j \ge 0$ (with $c_0 = 0$ and $c_j = 0$ for all sufficiently large $j$), and let $k_j \in \{0, 1, 2\}$ and $t_j \in \{0, 1, 2\}$ be the position-$j$ digits of $k$ and $2k$, respectively. Then $2k_j + c_j = t_j + 3c_{j+1}$ for all $j \ge 0$. Summing over $j \ge 0$ gives $2s_3(k) + \sum_{j \ge 1} c_j = s_3(2k) + 3\sum_{j \ge 1} c_j$, so $v_3\binom{2k}{k} = \sum_{j \ge 1} c_j$ (Kummer's theorem for $p = 3$). Note also $c_j \in \{0, 1\}$ because by induction $2k_j + c_j \le 2\cdot 2 + 1 = 5 < 6$.

Now assume $k \equiv 2 \pmod 3$, which is equivalent to $v := v_3(k+1) \ge 1$. Write $k + 1 = 3^v m$ with $m \in \mathbb{Z}_{\ge 1}$ and $3 \nmid m$, so $k = (m-1)3^v + (3^v - 1)$. Then $k_0 = k_1 = \dots = k_{v-1} = 2$. By induction, $c_1 = 1$ (since $2\cdot 2 + 0 = 4 = 1 + 3\cdot 1$) and $c_{j+1} = 1$ for $1 \le j \le v-1$ (since $2\cdot 2 + 1 = 5 = 2 + 3\cdot 1$). Thus $\sum_{j=1}^v c_j = v$, and since $v_3(C_k) = v_3\binom{2k}{k} - v_3(k+1)$, we obtain
$$v_3(C_k) = \sum_{j \ge v+1} c_j.$$
Hence $3 \nmid C_k$ holds if and only if $c_j = 0$ for all $j \ge v+1$.

Write $m - 1 = \sum_{r \ge 0} d_r 3^r$ with $d_r = k_{v+r} \in \{0, 1, 2\}$. Since $3 \nmid m$, we have $d_0 \not\equiv 2 \pmod 3$, so $d_0 \in \{0, 1\}$.
- ($\Rightarrow$) Suppose $c_j = 0$ for all $j \ge v+1$. At $j = v$, $c_v = 1$ and $c_{v+1} = 0$ imply $2d_0 + 1 < 3$, so $d_0 = 0$. For every $r \ge 1$, $c_{v+r} = c_{v+r+1} = 0$ implies $2d_r < 3$, so $d_r \in \{0, 1\}$. Therefore $m = 1 + \sum_{r \ge 1} d_r 3^r$ has all base-$3$ digits in $\{0, 1\}$ with units digit $1$, so $k + 1 = 3^v m = \sum_{i \in S} 3^i$ for a nonempty finite set $S \subset \mathbb{Z}_{\ge 1}$ (with $\min S = v \ge 1$).
- ($\Leftarrow$) Conversely, suppose $k + 1 = \sum_{i \in S} 3^i$ for a nonempty finite set $S \subset \mathbb{Z}_{\ge 1}$. Let $v = \min S \ge 1$. Then $m = (k+1)/3^v = 1 + \sum_{i \in S \setminus \{v\}} 3^{i-v}$ satisfies $3 \nmid m$, and $m - 1 = \sum_{r \ge 0} d_r 3^r$ has $d_0 = 0$ and $d_r \in \{0, 1\}$ for all $r \ge 1$. Then at $j = v$, $2d_0 + c_v = 1 < 3$ gives $c_{v+1} = 0$; by induction for each $r \ge 1$, $2d_r + c_{v+r} = 2d_r \le 2 < 3$ gives $c_{v+r+1} = 0$. Hence $v_3(C_k) = \sum_{j \ge v+1} c_j = 0$, so $3 \nmid C_k$.

This proves (2) $\iff$ (3) and completes the proof. $\square$

---

## Remark (Scope and Other Subcases)

- Conjecture 3.9 states integrality for all $H_n^{(k)}$ ($n \ge 1$, $k \ge 0$) of both sequences $(1/C_m)$ and $(1/\binom{2m}{m})$. Theorem 1 already refutes the exact conjecture unconditionally.
- For the reciprocal even central binomial sequence $b_m = \binom{2m}{m}^{-1}$ at $n = 2$, the analogous computation yields
  $$\bigl(H_2^{(k)}(b)\bigr)^{-1} = \begin{pmatrix} -\binom{2k}{k}(k+2)(2k+1) & 2\binom{2k}{k}(2k+1)(2k+3) \\ 2\binom{2k}{k}(2k+1)(2k+3) & -4C_k(2k+1)^2(2k+3) \end{pmatrix} \in \mathbb{Z}^{2\times 2}$$
  for all $k \ge 0$ (since $b_{k+1}/b_k = \frac{k+1}{2(2k+1)}$, $b_{k+2}/b_k = \frac{(k+1)(k+2)}{4(2k+1)(2k+3)}$, $\det H_2^{(k)}(b) = \frac{-(k+1)b_k^2}{4(2k+1)^2(2k+3)}$, and $b_k^{-1}/(k+1) = C_k \in \mathbb{Z}$).
- No claim is made here regarding the reciprocal Catalan sequence restricted to $k = 1$ or the reciprocal even central binomial sequence for $n \ge 3$ (the $k = 0$ reciprocal Catalan subcase was proved in `arXiv:2005.08939`).
