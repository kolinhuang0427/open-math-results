# Disproof of Chen (2008) Conjecture 1.8 (`arXiv:0806.3392v2`, `\label{conj8}`)

**Claim (Conjecture 1.8, `0806.3392.src` L125–129):** Let $M_{2n,k}$ be the number of perfect matchings on $[2n]$ whose crossing number (maximum number of pairwise crossing edges in the standard representation) equals $k$, and let $M_{2n}(x) = \sum_{k=1}^n M_{2n,k} x^k$. Define $\mathcal{H}(\{A_i(x)\})_i := A_{i-1}(x) A_{i+1}(x) - A_i(x)^2$. Then $\{M_{2n}(x)\}$ is $\infty$-$q$-log-convex (every polynomial in $\mathcal{H}^k\{M_{2n}(x)\}$ has nonnegative coefficients for every integer $k \ge 1$), and moreover log-concave of any order with respect to $\infty$-$q$-log-convexity (requiring positivity and log-concavity of every polynomial in $\mathcal{H}^k\{M_{2n}(x)\}$ for every $k \ge 1$, L367–374).

**Verdict:** **FALSE** unconditionally already at $k = 3$ and $n = 5$. The polynomial $D_5(x) := (\mathcal{H}^3\{M_{2n}\})_5(x)$ has degree $34$ and leading coefficient
$$[x^{34}] D_5(x) = 60 \cdot 128 - 148^2 = 7{,}680 - 21{,}904 = -14{,}224 < 0.$$
Hence $\{M_{2n}(x)\}$ is not $3$-$q$-log-convex, refuting both sentences of Conjecture 1.8.

---

## 1. Exact Top Three Coefficients of $M_4(x), \dots, M_{16}(x)$

By the Grabiner–Magyar / Goulden determinant theorem (`0806.3392.src` L312–316, citing [gra] and [gou]), the cumulative counts $v_k(n) := \sum_{j=1}^k M_{2n,j}$ of matchings on $[2n]$ with crossing number at most $k$ satisfy
$$\sum_{n \ge 0} v_k(n) \frac{x^{2n}}{(2n)!} = \det\bigl(I_{i-j}(2x) - I_{i+j}(2x)\bigr)_{i,j=1}^k, \qquad I_r(2x) = \sum_{m \ge 0} \frac{x^{2m+r}}{m!(m+r)!},$$
with $I_{-r}(2x) = I_r(2x)$ and $M_{2n,k} = v_k(n) - v_{k-1}(n)$ (equivalently, by Chen–Deng–Du–Stanley–Yan [chen], $v_k(n)$ counts oscillating tableaux of length $2n$ from $\emptyset$ to $\emptyset$ whose Young diagrams all have at most $k$ columns, i.e. $\lambda_1 \le k$). Note that `0806.3392.src` L305 prints $x^n / n!$ as a harmless typo for $x^{2n} / (2n)!$; the printed polynomials $M_2, \dots, M_{16}$ at L322–330 match the exact formula above for every $1 \le k \le n \le 8$.

For each $n \in \{2, 3, 4, 5, 6, 7, 8\}$, write
$$M_{2n}(x) = x^n + a_n x^{n-1} + b_n x^{n-2} + (\text{terms of degree} \le n - 3).$$
The exact values (verified in `verify.py` by four independent methods: exact scaled-integer Grabiner–Magyar determinant for $1 \le k \le n \le 8$, oscillating-tableau DP for $1 \le n \le 8$, brute-force enumeration of all $(2n-1)!!$ matchings for $1 \le n \le 6$, and Chen's printed table `0806.3392.src` L322–330) are:

| $n$ | $M_{2n,n}$ | $a_n = M_{2n,n-1} = n(2n-3)$ | $b_n = M_{2n,n-2}$ |
|---:|---:|---:|---:|
| $2$ | $1$ | $2$ | $0$ |
| $3$ | $1$ | $9$ | $5$ |
| $4$ | $1$ | $20$ | $70$ |
| $5$ | $1$ | $35$ | $315$ |
| $6$ | $1$ | $54$ | $891$ |
| $7$ | $1$ | $77$ | $2002$ |
| $8$ | $1$ | $104$ | $3900$ |

*(Note: $M_{2n,n} = 1$ because the unique matching on $[2n]$ with $n$ pairwise crossing edges is $\{(i, i+n) : 1 \le i \le n\}$.)*

---

## 2. First Iteration: Leading Two Terms of $B_n = (\mathcal{H}\{M_{2m}\})_n$ ($3 \le n \le 7$)

For each $n \in \{3, 4, 5, 6, 7\}$, set $B_n(x) := M_{2(n-1)}(x) M_{2(n+1)}(x) - M_{2n}(x)^2$. Expanding down to degree $2n - 2$:
- $[x^{2n}] B_n = 1 \cdot 1 - 1^2 = 0$.
- $[x^{2n-1}] B_n = (a_{n-1} + a_{n+1}) - 2 a_n = \bigl(2(n-1)^2 - 3(n-1)\bigr) + \bigl(2(n+1)^2 - 3(n+1)\bigr) - 2(2n^2 - 3n) = 4$.
- $[x^{2n-2}] B_n = (b_{n-1} - 2 b_n + b_{n+1}) + (a_{n-1} a_{n+1} - a_n^2)$.

Define $u_n := [x^{2n-2}] B_n$. Direct integer evaluation yields:
- $u_3 = (0 - 2\cdot 5 + 70) + (2\cdot 20 - 9^2) = 60 + (40 - 81) = 60 - 41 = 19$.
- $u_4 = (5 - 2\cdot 70 + 315) + (9\cdot 35 - 20^2) = 180 + (315 - 400) = 180 - 85 = 95$.
- $u_5 = (70 - 2\cdot 315 + 891) + (20\cdot 54 - 35^2) = 331 + (1080 - 1225) = 331 - 145 = 186$.
- $u_6 = (315 - 2\cdot 891 + 2002) + (35\cdot 77 - 54^2) = 535 + (2695 - 2916) = 535 - 221 = 314$.
- $u_7 = (891 - 2\cdot 2002 + 3900) + (54\cdot 104 - 77^2) = 787 + (5616 - 5929) = 787 - 313 = 474$.

Thus for every $n \in \{3, 4, 5, 6, 7\}$,
$$B_n(x) = 4 x^{2n-1} + u_n x^{2n-2} + (\text{terms of degree} \le 2n - 3).$$

---

## 3. Second Iteration: Leading Term of $C_n = (\mathcal{H}^2\{M_{2m}\})_n$ ($4 \le n \le 6$)

For each $n \in \{4, 5, 6\}$, set $C_n(x) := B_{n-1}(x) B_{n+1}(x) - B_n(x)^2$. Expanding down to degree $4n - 3$:
- $[x^{4n-2}] C_n = 4 \cdot 4 - 4^2 = 0$.
- $[x^{4n-3}] C_n = 4(u_{n-1} + u_{n+1}) - 8 u_n = 4(u_{n-1} - 2 u_n + u_{n+1})$.

Direct integer evaluation yields:
- $[x^{13}] C_4 = 4(u_3 - 2 u_4 + u_5) = 4(19 - 190 + 186) = 4 \cdot 15 = 60$.
- $[x^{17}] C_5 = 4(u_4 - 2 u_5 + u_6) = 4(95 - 372 + 314) = 4 \cdot 37 = 148$.
- $[x^{21}] C_6 = 4(u_5 - 2 u_6 + u_7) = 4(186 - 628 + 474) = 4 \cdot 32 = 128$.

Hence $\deg C_4 = 13$ with leading term $60 x^{13}$, $\deg C_5 = 17$ with leading term $148 x^{17}$, and $\deg C_6 = 21$ with leading term $128 x^{21}$.

---

## 4. Third Iteration: Refutation at $D_5 = (\mathcal{H}^3\{M_{2m}\})_5$

Set $D_5(x) := C_4(x) C_6(x) - C_5(x)^2$. Since $\deg(C_4 C_6) = 13 + 21 = 34$ and $\deg(C_5^2) = 17 + 17 = 34$, all terms of degree exceeding $34$ vanish identically, and
$$[x^{34}] D_5(x) = [x^{13}] C_4(x) \cdot [x^{21}] C_6(x) - \bigl([x^{17}] C_5(x)\bigr)^2 = 60 \cdot 128 - 148^2 = 7{,}680 - 21{,}904 = -14{,}224 < 0.$$

Therefore $D_5(x)$ has a strictly negative leading coefficient, so $\mathcal{H}^3\{M_{2n}(x)\}$ is not coefficientwise nonnegative. Thus $\{M_{2n}(x)\}$ is not $3$-$q$-log-convex, and hence neither $\infty$-$q$-log-convex nor log-concave of any order with respect to $\infty$-$q$-log-convexity (since positivity of $\mathcal{H}^k$ fails already at $k = 3$). Conjecture 1.8 is **FALSE**. $\blacksquare$

---

## 5. Additional Exact Data and Invariance Remarks

1. **All negative coefficients of $D_5(x)$** (verified in `verify.py` from the full exact polynomials $M_4, \dots, M_{16}$): $D_5(x)$ has degree $34$ and $9$ negative coefficients:
   - $[x^{26}] D_5 = -2{,}905{,}300{,}995{,}989{,}576$
   - $[x^{27}] D_5 = -591{,}200{,}499{,}735{,}596$
   - $[x^{28}] D_5 = -63{,}723{,}354{,}472{,}882$
   - $[x^{29}] D_5 = -4{,}551{,}401{,}444{,}754$
   - $[x^{30}] D_5 = -225{,}446{,}564{,}618$
   - $[x^{31}] D_5 = -7{,}701{,}372{,}776$
   - $[x^{32}] D_5 = -173{,}770{,}524$
   - $[x^{33}] D_5 = -2{,}337{,}200$
   - $[x^{34}] D_5 = -14{,}224$
   (Every coefficient of degree $\le 25$ is nonnegative; $[x^{25}] D_5 = 6{,}372{,}770{,}058{,}715{,}566$.)

2. **Invariance under indexing and shifting:**
   - $D_5(x)$ depends only on $M_4, M_6, M_8, M_{10}, M_{12}, M_{14}, M_{16}$. It is unaffected by prepending any $M_0(x)$ term (e.g., $M_0(x) = 1$), by including or omitting $M_2(x)$, or by any boundary convention at the endpoints of the sequence.
   - Dividing each $M_{2n}(x)$ by $x$ (setting $\widetilde{M}_{2n}(x) := M_{2n}(x)/x$) scales $\mathcal{H}^1, \mathcal{H}^2, \mathcal{H}^3$ by $x^{-2}, x^{-4}, x^{-8}$, respectively, leaving $[x^{26}](\mathcal{H}^3\{\widetilde{M}_{2n}\})_5 = -14{,}224 < 0$ (and the same $9$ negative coefficients shifted down by $8$ degrees).

3. **Uniqueness among small $n$:** Among $n \in \{4, 5, 6, 7\}$ (computed from the true polynomials $M_2, \dots, M_{20}$ — noting an unrelated typo in `0806.3392.src` L333 where $[x^4] M_{20}$ is printed as $250{,}367{,}036$ instead of $250{,}367{,}636$, whereas $\sum_k M_{20,k} = 19!! = 654{,}729{,}075$ and $D_5$ does not depend on $M_{20}$), only $n = 5$ has negative coefficients in $\mathcal{H}^3\{M_{2m}\}_n$ ($D_4, D_6, D_7$ are all coefficientwise nonnegative; leading terms $592 x^{27}$, $2560 x^{42}$, $168960 x^{49}$).
