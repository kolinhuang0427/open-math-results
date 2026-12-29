# Exact Integrality of $2^{2m-3}$-th Roots of Preparata Code Weight Enumerators

This proves (and sharply strengthens from $\mathcal{P}_{2^{m-3}}$ to $\mathcal{P}_{2^{2m-3}} \setminus \mathcal{P}_{2^{2m-2}}$) the claim of Heninger, Rains, and Sloane (`arXiv:math/0509316v4`, *J. Combin. Theory Ser. A* 113 (2006), 1732–1745, Section 4, L738–740) that the Hamming weight enumerator of the extended Preparata code of length $4^m$ lies in $\mathcal{P}_{2^{m-3}}$.

---

## Theorem

Let $m \ge 2$ be an integer, let $N := 4^m = 2^{2m}$, and let $W_{P(2m)}(x) = \sum_{w=0}^N A_w x^w \in 1 + x\mathbb{Z}[x]$ be the Hamming weight enumerator of the extended Preparata code $P(2m)$ of length $N$ (either the classical Preparata code or the $\mathbb{Z}_4$-linear Preparata code of Hammons–Kumar–Calderbank–Sloane–Solé, which share the same weight enumerator equal to the MacWilliams transform of the Kerdock weight distribution; see `[MS77, Chap. 15, §5, Fig. 15.7]` and `[Hammons94]`). Then:

1. **Exact congruence:**
   $$W_{P(2m)}(x) \equiv (1 + x^8)^{2^{2m-3}} \pmod{2^{2m-2}}.$$
2. **Integrality of $2^{2m-3}$-th root:**
   $W_{P(2m)}(x) \in \mathcal{P}_{2^{2m-3}}$, i.e., there exists $g(x) \in 1 + x\mathbb{Z}[[x]]$ such that $W_{P(2m)}(x) = g(x)^{2^{2m-3}}$. In particular, for all $m \ge 3$, since $2^{m-3} \mid 2^{2m-3}$, we have $W_{P(2m)}(x) \in \mathcal{P}_{2^{m-3}}$ (and for $m = 2$, $2^{2m-3} = 2$ recovers the Nordstrom–Robinson case $W_{P(4)}(x) \in \mathcal{P}_2$ noted at L734–735).
3. **2-adic sharpness:**
   $A_1 = \dots = A_5 = A_7 = 0$ and $A_8 \equiv 2^{2m-3} \pmod{2^{2m-2}}$ (so $v_2(A_8) = 2m - 3$). Consequently, if $W_{P(2m)}(x) \in \mathcal{P}_n$ for a positive integer $n$, then $v_2(n) \le 2m - 3$; in particular, $W_{P(2m)}(x) \notin \mathcal{P}_{2^{2m-2}}$ for every $m \ge 2$.

---

## Proof

Write $s := 2^m$, so $N = s^2 = 2^{2m}$, $N/2 = 2^{2m-1}$, $s/2 = 2^{m-1}$, and $(N - s)/2 = 2^{2m-1} - 2^{m-1}$.

### Step 1: Exact MacWilliams Formula for $W_{P(2m)}(x)$

For every integer $m \ge 2$, the extended binary Kerdock code $K(2m)$ of length $N = 2^{2m}$ has $|K(2m)| = 2^{4m} = N^2$ codewords and weight distribution (`[MS77, Chap. 15, §5, Fig. 15.7]`, with odd parameter $r = 2m - 1 \ge 3$ so $N = 2^{r+1}$ and $s/2 = 2^{(r-1)/2} = 2^{m-1}$):

| Weight $j$ | Count $B_j$ |
| :--- | :--- |
| $0$ | $1$ |
| $N/2 - s/2$ | $2^{2m}(2^{2m-1} - 1) = \tfrac{N^2}{2} - N$ |
| $N/2$ | $2^{2m+1} - 2 = 2N - 2$ |
| $N/2 + s/2$ | $2^{2m}(2^{2m-1} - 1) = \tfrac{N^2}{2} - N$ |
| $N$ | $1$ |

*(Check: $1 + (\tfrac{N^2}{2} - N) + (2N - 2) + (\tfrac{N^2}{2} - N) + 1 = N^2$.)*

Because the weight enumerator of the extended Preparata code $P(2m)$ is the MacWilliams transform of the Kerdock weight enumerator,
$$W_{P(2m)}(x) = \frac{1}{|K(2m)|} \sum_{j=0}^{N} B_j (1 - x)^j (1 + x)^{N - j}.$$
Substituting the five nonzero terms of $B_j$ and using $(1 - x)^a (1 + x)^a = (1 - x^2)^a$:
$$
\begin{aligned}
W_{P(2m)}(x) &= \frac{1}{N^2}\Bigl[
  (1 + x)^N + (1 - x)^N
  + (2N - 2)(1 - x^2)^{N/2} \\
&\qquad\quad + \left(\frac{N^2}{2} - N\right)(1 - x^2)^{(N-s)/2}\bigl((1 + x)^s + (1 - x)^s\bigr)
\Bigr].
\end{aligned}
\tag{1}
$$

*(Note on `math/0509316` scope: equation (1) holds for the classical Preparata code of `[MS77, Chap. 15, §5]` and for the $\mathbb{Z}_4$-linear Preparata code of `[Hammons94]` — the exact families referenced at L731–733 of `math/0509316`. In particular, for $m = 2$, $N = 16$, (1) gives $W_{P(4)}(x) = 1 + 112x^6 + 30x^8 + 112x^{10} + x^{16}$, the Nordstrom–Robinson weight enumerator.)*

### Step 2: An Exact Recursion for $f_k$ and $g_k$

For every integer $k \ge 1$, define
$$P_k(x) := \frac{(1+x)^{2^k} + (1-x)^{2^k}}{2} \in \mathbb{Z}[x], \qquad Q_k(x) := (1 - x^2)^{2^{k-1}} \in \mathbb{Z}[x], \qquad f_k(x) := P_k(x) - Q_k(x) \in \mathbb{Z}[x].$$
(That $P_k(x) \in \mathbb{Z}[x]$ is immediate since $(1+x)^{2^k} + (1-x)^{2^k} = 2 \sum_{j=0}^{2^{k-1}} \binom{2^k}{2j} x^{2j}$.)

**Lemma 1.** For every integer $k \ge 1$,
$$f_{k+1}(x) = 4 Q_k(x) f_k(x) + 2 f_k(x)^2.$$
Hence $g_k(x) := f_k(x) / 2^{2k-1}$ lies in $\mathbb{Z}[x]$ for every $k \ge 1$, with $g_1(x) = x^2$ and
$$g_{k+1}(x) = (1 - x^2)^{2^{k-1}} g_k(x) + 2^{2k-2} g_k(x)^2 \qquad (k \ge 1). \tag{2}$$

*Proof.* Set $A := (1 + x)^{2^k}$ and $B := (1 - x)^{2^k}$. Then $A + B = 2 P_k$, $AB = (1 - x^2)^{2^k} = Q_k^2$, and $Q_{k+1} = Q_k^2$. Therefore
$$P_{k+1} = \frac{A^2 + B^2}{2} = \frac{(A + B)^2 - 2AB}{2} = \frac{4 P_k^2 - 2 Q_k^2}{2} = 2 P_k^2 - Q_k^2.$$
Subtracting $Q_{k+1} = Q_k^2$ yields
$$f_{k+1} = P_{k+1} - Q_{k+1} = 2(P_k^2 - Q_k^2) = 2(P_k - Q_k)(P_k + Q_k) = 2 f_k (2 Q_k + f_k) = 4 Q_k f_k + 2 f_k^2.$$
For $k = 1$, $P_1(x) = 1 + x^2$ and $Q_1(x) = 1 - x^2$, so $f_1(x) = 2x^2$ and $g_1(x) = f_1(x)/2 = x^2 \in \mathbb{Z}[x]$. Assuming inductively that $f_k = 2^{2k-1} g_k$ with $g_k \in \mathbb{Z}[x]$, we get
$$f_{k+1} = 4 Q_k \cdot 2^{2k-1} g_k + 2 \cdot 2^{4k-2} g_k^2 = 2^{2k+1}\bigl(Q_k g_k + 2^{2k-2} g_k^2\bigr).$$
Since $2k - 2 \ge 0$ for all $k \ge 1$, dividing by $2^{2k+1}$ gives $g_{k+1} = Q_k g_k + 2^{2k-2} g_k^2 \in \mathbb{Z}[x]$. $\square$

### Step 3: Reduction of $W_{P(2m)}(x)$ Modulo $2^{2m-2}$

Notice that in (1), $(1+x)^N + (1-x)^N = 2 P_{2m}(x) = 2 Q_{2m}(x) + 2^{4m} g_{2m}(x)$ and $(1+x)^s + (1-x)^s = 2 P_m(x) = 2 Q_m(x) + 2^{2m} g_m(x)$, while $Q_{2m} = (1 - x^2)^{N/2} = (1 - x^2)^{(N-s)/2} Q_m$. Substituting these identities into (1) and using $N = 2^{2m}$ gives the exact polynomial identity
$$
\begin{aligned}
W_{P(2m)}(x)
&= \frac{1}{2^{4m}}\bigl(2 Q_{2m} + 2^{4m} g_{2m} + (2 \cdot 2^{2m} - 2) Q_{2m}\bigr) \\
&\quad + \frac{2^{4m-1} - 2^{2m}}{2^{4m}}(1 - x^2)^{(N-s)/2}\bigl(2 Q_m + 2^{2m} g_m\bigr) \\
&= \frac{2}{2^{2m}} Q_{2m} + g_{2m} + \left(1 - \frac{2}{2^{2m}}\right) Q_{2m} + \bigl(2^{2m-1} - 1\bigr)(1 - x^2)^{(N-s)/2} g_m \\
&= Q_{2m}(x) + 2^{2m-1}(1 - x^2)^{(N-s)/2} g_m(x) + \Bigl(g_{2m}(x) - (1 - x^2)^{(N-s)/2} g_m(x)\Bigr).
\end{aligned}
\tag{3}
$$
Now take $m \ge 2$ and reduce (3) modulo $2^{2m-2}$:
- The middle term is a multiple of $2^{2m-1}$, hence vanishes modulo $2^{2m-2}$.
- For every integer $k$ with $m \le k \le 2m - 1$, we have $2k - 2 \ge 2m - 2$, so (2) implies
  $$g_{k+1}(x) \equiv (1 - x^2)^{2^{k-1}} g_k(x) \pmod{2^{2m-2}}.$$
  Iterating this congruence from $k = m$ to $k = 2m - 1$ and noting that
  $$\sum_{k=m}^{2m-1} 2^{k-1} = 2^{2m-1} - 2^{m-1} = \frac{N - s}{2},$$
  we obtain
  $$g_{2m}(x) \equiv (1 - x^2)^{(N-s)/2} g_m(x) \pmod{2^{2m-2}}.$$
  Hence the third term of (3) also vanishes modulo $2^{2m-2}$.

Therefore, for every $m \ge 2$,
$$W_{P(2m)}(x) \equiv Q_{2m}(x) = (1 - x^2)^{2^{2m-1}} \pmod{2^{2m-2}}. \tag{4}$$

### Step 4: Squaring Congruence for $(1 - x^2)^{2^{2m-1}}$

**Lemma 2.** If $A, B \in \mathbb{Z}[x]$ and $r \ge 1$ satisfy $A \equiv B \pmod{2^r}$, then $A^2 \equiv B^2 \pmod{2^{r+1}}$.

*Proof.* Write $A = B + 2^r C$ with $C \in \mathbb{Z}[x]$. Then $A^2 - B^2 = 2^{r+1} BC + 2^{2r} C^2$, and $2r \ge r + 1$ since $r \ge 1$. $\square$

We compute directly:
$$(1 - x^2)^4 = 1 - 4x^2 + 6x^4 - 4x^6 + x^8 \equiv 1 + 2x^4 + x^8 = (1 + x^4)^2 \pmod{4},$$
$$(1 + x^4)^2 = 1 + 2x^4 + x^8 \equiv 1 + x^8 \pmod{2}.$$
Applying Lemma 2 once to each congruence gives
$$(1 - x^2)^8 \equiv (1 + x^4)^4 \pmod{8} \quad\text{and}\quad (1 + x^4)^4 \equiv (1 + x^8)^2 \pmod{4},$$
so $(1 - x^2)^8 \equiv (1 + x^8)^2 \pmod{4}$. Applying Lemma 2 inductively $j$ times yields, for every integer $j \ge 0$,
$$(1 - x^2)^{2^{j+3}} \equiv (1 + x^8)^{2^{j+1}} \pmod{2^{j+2}}.$$
Setting $j := 2m - 4 \ge 0$ (valid for all $m \ge 2$) gives
$$(1 - x^2)^{2^{2m-1}} \equiv (1 + x^8)^{2^{2m-3}} \pmod{2^{2m-2}}. \tag{5}$$

Combining (4) and (5) proves **Part 1**:
$$W_{P(2m)}(x) \equiv (1 + x^8)^{2^{2m-3}} \pmod{2^{2m-2}} \qquad \text{for all } m \ge 2. \tag{6}$$

### Step 5: Integrality of the $2^{2m-3}$-th Root (Part 2)

For any $m \ge 2$, let $n := 2^{2m-3} \ge 2$. Its parameter in `math/0509316` is $\mu_n = n \prod_{p \mid n} p = 2n = 2^{2m-2}$. Clearly $(1 + x^8)^n \in \mathcal{P}_n$, and by (6), $W_{P(2m)}(x) \equiv (1 + x^8)^n \pmod{\mu_n}$.

For self-containment we recall the 4-line proof of Theorem `\ref{ThTaylor}` (`math/0509316`, L265–297) in the case $n = 2^a$ ($a \ge 1$, $\mu_n = 2^{a+1}$): for any $f \in \mathcal{R}$ and $k \ge 1$, Taylor's theorem gives
$$(f + 2^{a+1} x^k)^{1/n} = f^{1/n} \sum_{r=0}^{\infty} c_r \frac{x^{kr}}{f^r}, \qquad c_r := 2^{r(a+1)} \binom{1/n}{r} = \frac{2^r}{r!} \prod_{i=0}^{r-1} (1 - i n).$$
Because $v_2(r!) < r$ for every $r \ge 1$ (since $v_2(r!) = r - s_2(r) \le r - 1$, where $s_2(r) \ge 1$ is the binary digit sum of $r$), and $r!$ is divisible by no higher power of any odd prime $p$ than $\prod_{i=0}^{r-1}(1 - in)$ (since $\gcd(p, n) = 1$, $1/n \in \mathbb{Z}_p$ implies $\binom{1/n}{r} \in \mathbb{Z}_p$), we have $c_r \in \mathbb{Z}$ for all $r \ge 0$. Since $f^{-r} \in \mathcal{R}$, adjusting coefficients of $f$ inductively modulo $2^{a+1}$ preserves membership in $\mathcal{P}_n$. Applying this step-by-step to the finitely many coefficients of $W_{P(2m)}(x) - (1 + x^8)^n \in 2^{2m-2} x \mathbb{Z}[x]$ gives $W_{P(2m)}(x) \in \mathcal{P}_{2^{2m-3}}$.

*(Explicitly, writing $W_{P(2m)}(x) = (1 + x^8)^n + 2^{2m-2} x H(x)$ with $H(x) \in \mathbb{Z}[x]$, since $(1 + x^8)^{-n} \in \mathcal{R}$, we even have $W_{P(2m)}(x)^{1/n} = (1 + x^8) \sum_{r=0}^{\infty} c_r \bigl(x H(x) / (1 + x^8)^n\bigr)^r \in 1 + x\mathbb{Z}[[x]]$ in one single step.)*

For every $m \ge 3$, $2^{2m-3} = 2^m \cdot 2^{m-3}$ with $2^m, 2^{m-3} \in \mathbb{Z}_{>0}$, so if $W_{P(2m)}(x) = g(x)^{2^{2m-3}}$ with $g \in \mathcal{R}$, then $W_{P(2m)}(x) = \bigl(g(x)^{2^m}\bigr)^{2^{m-3}}$ with $g(x)^{2^m} \in \mathcal{R}$, hence $W_{P(2m)}(x) \in \mathcal{P}_{2^{m-3}}$. This proves **Part 2**.

### Step 6: 2-adic Sharpness (Part 3)

For every $m \ge 2$, the minimum Hamming distance of $P(2m)$ is $6$, and all weights in $P(2m)$ are even. Directly from (1), replacing $x$ by $-x$ preserves $W_{P(2m)}(x)$, so all odd-weight coefficients vanish. For $w = 2$ and $w = 4$, setting $s = 2^m$ and $N = s^2$, direct binomial expansion of $g_k(x) = \bigl(\frac{(1+x)^{2^k}+(1-x)^{2^k}}{2} - (1-x^2)^{2^{k-1}}\bigr)/2^{2k-1}$ gives $[x^2] g_k = 1$ for all $k \ge 1$ and
$$[x^4] g_k = \frac{\binom{2^k}{4} - \binom{2^{k-1}}{2}}{2^{2k-1}} = \frac{2(2^{k-1}-1)(2^{k-2}-1)}{3} \qquad (k \ge 2).$$
Substituting into decomposition (3) gives:
- $[x^2] W_{P(2m)} = -2^{2m-1} + (2^{2m-1} - 1)\cdot 1 + 1 = 0$, and
- $[x^4] W_{P(2m)} = \frac{N}{4}\bigl(\frac{N}{2}-1\bigr) + \bigl(\frac{N}{2}-1\bigr)\frac{2(s/2-1)(s/4-1)}{3} - \frac{N}{2}\bigl(\frac{N-s}{2}\bigr) + \frac{2}{3}\bigl(\frac{N}{2}-1\bigr)\bigl(\frac{N}{4}-1\bigr) + \frac{N-s}{2}$.
Combining the two terms with denominator $3$ yields
$$\frac{(N-2)(s-2)(s-4)}{24} + \frac{(N-2)(N-4)}{12} = \frac{(N-2)(N-2s)}{8},$$
while the remaining three terms equal
$$\frac{N(N-2) - 2N(N-s) + 4(N-s)}{8} = -\frac{(N-2)(N-2s)}{8},$$
so $A_4 = 0$ identically. Thus $A_1 = A_2 = A_3 = A_4 = A_5 = 0$.

Now suppose $W_{P(2m)}(x) = h(x)^n$ for some $h(x) = 1 + \sum_{k \ge 1} c_k x^k \in \mathcal{R}$ and integer $n \ge 1$.
- Inductively for $k = 1, 2, 3, 4, 5$: since $c_1 = \dots = c_{k-1} = 0$, the coefficient of $x^k$ in $h(x)^n$ is $n c_k = A_k = 0$, so $c_k = 0$.
- For $k = 7$: since $c_1 = \dots = c_5 = 0$, no sum of two or more elements of $\{6, 7, \dots\}$ equals $7$, so $n c_7 = A_7 = 0$, giving $c_7 = 0$.
- For $k = 8$: since $c_1 = \dots = c_5 = c_7 = 0$ and $6 + 6 = 12 > 8$, the unique term contributing to $[x^8] h(x)^n$ is $n c_8$, so $A_8 = n c_8$ and therefore $n \mid A_8$.

By (6),
$$A_8 \equiv [x^8](1 + x^8)^{2^{2m-3}} = \binom{2^{2m-3}}{1} = 2^{2m-3} \pmod{2^{2m-2}}.$$
Hence $v_2(A_8) = 2m - 3$. Since $n \mid A_8$, we conclude $v_2(n) \le 2m - 3$. In particular, $W_{P(2m)}(x) \notin \mathcal{P}_{2^{2m-2}}$ for every $m \ge 2$. $\square$

---

## Verification

Run `.venv/bin/python -B -W error -u targets/heninger-math0509316-preparata-roots/verify.py`.
It uses pure Python built-ins only (`IMPORTS: []`, zero floats, zero complex, zero `ast.Div`, zero `ast.FloorDiv`, zero `ast.Pow`) to verify:
1. Kerdock weight distribution sums to $N^2 = 2^{4m}$ and its exact MacWilliams transform yields $W_{P(2m)}(x)$ with $A_1 = \dots = A_5 = 0$, all odd weights $0$, palindromicity $A_{N-w} = A_w$, and $360 A_6 = N(N-1)(N-2)(N-4)$ for $m = 2, 3, 4, 5$ (full degree $N \le 1024$).
2. Exact Lemma 1 identity $g_k \in \mathbb{Z}[x]$ and recursion (2) for $k = 1, \dots, 6$.
3. Exact algebraic decomposition (3) for $m = 2, 3, 4, 5$.
4. Exact telescoping congruence $g_{2m}(x) \equiv (1-x^2)^{(N-s)/2} g_m(x) \pmod{2^{2m-2}}$ for $m = 2, 3, 4, 5$.
5. Exact Lemma 2 squaring congruence (5) for $j = 0, \dots, 6$ (covering $m = 2, 3, 4, 5$).
6. Exact Part 1 congruence (6) $W_{P(2m)}(x) \equiv (1 + x^8)^{2^{2m-3}} \pmod{2^{2m-2}}$ for ALL $w = 0, \dots, N$ on $m = 2, 3, 4, 5$.
7. Exact formal power-series $2^{2m-3}$-th root extraction (verifying $h(x)^{2^{2m-3}} \equiv W_{P(2m)}(x) \pmod{x^{\min(N,64)+1}}$ with integer coefficients $h \in 1 + x\mathbb{Z}[x]$ for $m = 2, 3, 4, 5$, full $N$ for $m = 2, 3$), full-degree mod-$\mu_r$ membership check for $m = 2, 3, 4, 5$, and `ThTaylor` coefficient integrality check for $a = 1..6, r = 1..18$.
8. Exact Part 3 sharpness: $A_8 \equiv 2^{2m-3} \pmod{2^{2m-2}}$, $v_2(A_8) = 2m - 3$, and non-integrality of the $2^{2m-2}$-th root (failing at $x^8$) for $m = 2, 3, 4, 5$, plus full-degree mod-$\mu_{2^{m-3}}$ literal $2^{m-3}$ membership check for $m = 4, 5$ ($m = 3$ is trivial since $2^{3-3} = 1$).

## Non-Claims & Scope

- This does not classify odd prime divisors $p$ for which $W_{P(2m)}(x) \in \mathcal{P}_p$ (for $m = 2$, $A_6 = 112$ and $A_8 = 30$ give $\gcd(A_6, A_8) = 2$, so no odd $p$ works for $m = 2$; for general $m$, odd divisors are not claimed here).
- The formal dual relation (1) relies on the classical weight distribution of the Kerdock and Preparata codes (`[MS77, Chap. 15, §5, Fig. 15.7]`, `[Hammons94]`).
- `ConjBCH` (L744–752 of `math/0509316`) is already settled elsewhere (2026 Zenodo records found in Gate 1) and is not claimed here.
