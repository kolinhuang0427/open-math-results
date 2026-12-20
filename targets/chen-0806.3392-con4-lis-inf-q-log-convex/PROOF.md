# Disproof of Chen (2008) Conjecture 1.4 (`arXiv:0806.3392v2`, `\label{con4}`)

**Claim (Conjecture 1.4, `0806.3392.src` L108–110):** Let $P_{n,k}$ be the number of permutations of $[n]$ whose longest increasing subsequence has length $k$, and let $P_n(x) = \sum_{k=1}^n P_{n,k} x^k$. Define $\mathcal{H}(\{A_i(x)\})_i := A_{i-1}(x) A_{i+1}(x) - A_i(x)^2$. Then $\{P_n(x)\}$ is $\infty$-$q$-log-convex, i.e., every polynomial in $\mathcal{H}^k\{P_n(x)\}$ has nonnegative coefficients for every integer $k \ge 1$.

**Verdict:** **FALSE** unconditionally already at $k = 3$ and $n = 5$. The polynomial $D_5(x) := (\mathcal{H}^3\{P_n\})_5(x)$ has degree $34$ and leading coefficient
$$[x^{34}] D_5(x) = 14 \cdot 16 - 16^2 = 224 - 256 = -32 < 0.$$
Hence $\{P_n(x)\}$ is not $3$-$q$-log-convex, and therefore not $\infty$-$q$-log-convex.

---

## 1. Self-Contained Derivation of the Top Three Coefficients of $P_2, \dots, P_8$

By the Robinson–Schensted correspondence and Schensted's theorem, permutations $\pi \in \mathfrak{S}_n$ with longest increasing subsequence of length $k$ are in bijection with pairs $(P, Q)$ of standard Young tableaux of the same partition shape $\lambda \vdash n$ with first row $\lambda_1 = k$. Therefore
$$P_{n,k} = \sum_{\substack{\lambda \vdash n \\ \lambda_1 = k}} (f^\lambda)^2,$$
where $f^\lambda$ is the number of standard Young tableaux of shape $\lambda$, computed by the hook-length formula $f^\lambda = n! / \prod_{(i,j)\in\lambda} h_\lambda(i,j)$.

For every integer $n \ge 2$, write
$$P_n(x) = x^n + a_n x^{n-1} + b_n x^{n-2} + (\text{terms of degree} \le n - 3).$$

1. **Degree $n$ ($\lambda_1 = n$):** The unique partition is $\lambda = (n)$ with $f^{(n)} = 1$, so $P_{n,n} = 1$ for all $n \ge 2$.
2. **Degree $n-1$ ($\lambda_1 = n-1$):** The unique partition is $\lambda = (n-1, 1)$. Its hook lengths are $n, n-2, n-3, \dots, 1$ in row $1$ and $1$ in row $2$, so $f^{(n-1,1)} = \frac{n!}{n (n-2)!} = n - 1$, giving
   $$a_n = P_{n,n-1} = (n - 1)^2 \qquad (n \ge 2).$$
3. **Degree $n-2$ ($\lambda_1 = n-2$):**
   - For $n = 2$: there is no term of degree $0$, so $b_2 = 0$.
   - For $n = 3$: the unique partition with $\lambda_1 = 1$ is $(1,1,1)$ with $f^{(1,1,1)} = 1$, so $b_3 = 1$.
   - For $n \ge 4$: the partitions of $n$ with $\lambda_1 = n-2$ are precisely $(n-2, 2)$ and $(n-2, 1, 1)$.
     - For $(n-2, 2)$: row $1$ has hook lengths $n-1, n-2, n-4, n-5, \dots, 1$ and row $2$ has hook lengths $2, 1$, so
       $$f^{(n-2,2)} = \frac{n!}{(n-1)(n-2)(n-4)!\cdot 2} = \frac{n(n-3)}{2}.$$
     - For $(n-2, 1, 1)$: row $1$ has hook lengths $n, n-3, n-4, \dots, 1$, row $2$ has $2$, and row $3$ has $1$, so
       $$f^{(n-2,1,1)} = \frac{n!}{n(n-3)!\cdot 2} = \frac{(n-1)(n-2)}{2}.$$
     Hence for all $n \ge 4$,
     $$b_n = P_{n,n-2} = \left(\frac{n(n-3)}{2}\right)^2 + \left(\frac{(n-1)(n-2)}{2}\right)^2.$$

Evaluating $a_n$ and $b_n$ for $2 \le n \le 8$:

| $n$ | $a_n = (n-1)^2$ | Partitions for $\lambda_1 = n-2$ | $b_n = P_{n,n-2}$ |
|---:|---:|:---|---:|
| $2$ | $1$ | none | $0$ |
| $3$ | $4$ | $(1,1,1)$: $1^2$ | $1$ |
| $4$ | $9$ | $(2,2)$: $2^2$, $(2,1,1)$: $3^2$ | $4 + 9 = 13$ |
| $5$ | $16$ | $(3,2)$: $5^2$, $(3,1,1)$: $6^2$ | $25 + 36 = 61$ |
| $6$ | $25$ | $(4,2)$: $9^2$, $(4,1,1)$: $10^2$ | $81 + 100 = 181$ |
| $7$ | $36$ | $(5,2)$: $14^2$, $(5,1,1)$: $15^2$ | $196 + 225 = 421$ |
| $8$ | $49$ | $(6,2)$: $20^2$, $(6,1,1)$: $21^2$ | $400 + 441 = 841$ |

Every value agrees with the table of $P_2(x), \dots, P_8(x)$ printed in `0806.3392.src` L172–178 (and is independently verified in `verify.py` via direct enumeration of $\mathfrak{S}_n$ for $n \le 7$ and the full hook-length formula for $n \le 8$).

---

## 2. First Iteration: Leading Two Terms of $B_n = (\mathcal{H}\{P\})_n$ ($3 \le n \le 7$)

For each $n \in \{3, 4, 5, 6, 7\}$, set $B_n(x) := P_{n-1}(x) P_{n+1}(x) - P_n(x)^2$. Expanding up to degree $2n - 2$:
- $[x^{2n}] B_n = 1 \cdot 1 - 1^2 = 0$.
- $[x^{2n-1}] B_n = (a_{n-1} + a_{n+1}) - 2 a_n = (n-2)^2 + n^2 - 2(n-1)^2 = 2$.
- $[x^{2n-2}] B_n = (b_{n-1} + a_{n-1} a_{n+1} + b_{n+1}) - (2 b_n + a_n^2) = (b_{n-1} - 2 b_n + b_{n+1}) + (a_{n-1} a_{n+1} - a_n^2)$.

Using $a_{n-1} a_{n+1} - a_n^2 = (n-2)^2 n^2 - (n-1)^4 = \bigl((n-1)^2 - 1\bigr)^2 - (n-1)^4 = -2(n-1)^2 + 1$, define $u_n := [x^{2n-2}] B_n$. Direct substitution gives:
- $u_3 = (0 - 2\cdot 1 + 13) + (-2\cdot 4 + 1) = 11 - 7 = 4$.
- $u_4 = (1 - 2\cdot 13 + 61) + (-2\cdot 9 + 1) = 36 - 17 = 19$.
- $u_5 = (13 - 2\cdot 61 + 181) + (-2\cdot 16 + 1) = 72 - 31 = 41$.
- $u_6 = (61 - 2\cdot 181 + 421) + (-2\cdot 25 + 1) = 120 - 49 = 71$.
- $u_7 = (181 - 2\cdot 421 + 841) + (-2\cdot 36 + 1) = 180 - 71 = 109$.

Thus for every $n \in \{3, 4, 5, 6, 7\}$,
$$B_n(x) = 2 x^{2n-1} + u_n x^{2n-2} + (\text{terms of degree} \le 2n - 3).$$

---

## 3. Second Iteration: Leading Term of $C_n = (\mathcal{H}^2\{P\})_n$ ($4 \le n \le 6$)

For each $n \in \{4, 5, 6\}$, set $C_n(x) := B_{n-1}(x) B_{n+1}(x) - B_n(x)^2$. Expanding up to degree $4n - 3$:
- $[x^{4n-2}] C_n = 2 \cdot 2 - 2^2 = 0$.
- $[x^{4n-3}] C_n = 2(u_{n-1} + u_{n+1}) - 4 u_n = 2(u_{n-1} - 2 u_n + u_{n+1})$.

Direct substitution gives:
- $[x^{13}] C_4 = 2(u_3 - 2 u_4 + u_5) = 2(4 - 38 + 41) = 2 \cdot 7 = 14$.
- $[x^{17}] C_5 = 2(u_4 - 2 u_5 + u_6) = 2(19 - 82 + 71) = 2 \cdot 8 = 16$.
- $[x^{21}] C_6 = 2(u_5 - 2 u_6 + u_7) = 2(41 - 142 + 109) = 2 \cdot 8 = 16$.

Hence $\deg C_4 = 13$ with leading term $14 x^{13}$, $\deg C_5 = 17$ with leading term $16 x^{17}$, and $\deg C_6 = 21$ with leading term $16 x^{21}$.

---

## 4. Third Iteration: Refutation at $D_5 = (\mathcal{H}^3\{P\})_5$

Set $D_5(x) := C_4(x) C_6(x) - C_5(x)^2$. Since $\deg(C_4 C_6) = 13 + 21 = 34$ and $\deg(C_5^2) = 17 + 17 = 34$, all terms of degree exceeding $34$ vanish identically, and
$$[x^{34}] D_5(x) = [x^{13}] C_4(x) \cdot [x^{21}] C_6(x) - \bigl([x^{17}] C_5(x)\bigr)^2 = 14 \cdot 16 - 16^2 = 224 - 256 = -32 < 0.$$

Therefore $D_5(x)$ has a strictly negative coefficient, so $\mathcal{H}^3\{P_n(x)\}$ is not coefficientwise nonnegative. Thus $\{P_n(x)\}$ is not $3$-$q$-log-convex, and Conjecture 1.4 is **FALSE**. $\blacksquare$

---

## 5. Additional Exact Data and Invariance Remarks

1. **All negative coefficients of $D_5(x)$** (verified in `verify.py` from the full exact polynomials $P_2, \dots, P_8$): $D_5(x)$ has degree $34$ and $8$ negative coefficients:
   - $[x^{27}] D_5 = -2{,}761{,}419{,}280$
   - $[x^{28}] D_5 = -1{,}085{,}759{,}197$
   - $[x^{29}] D_5 = -177{,}129{,}586$
   - $[x^{30}] D_5 = -17{,}588{,}136$
   - $[x^{31}] D_5 = -1{,}166{,}764$
   - $[x^{32}] D_5 = -54{,}676$
   - $[x^{33}] D_5 = -1{,}800$
   - $[x^{34}] D_5 = -32$
   (Every coefficient of degree $\le 26$ is nonnegative; the next degree with a nonnegative coefficient is $[x^{26}] D_5 = 13{,}282{,}714{,}407$.)

2. **Invariance under indexing and shifting:**
   - $D_5(x)$ depends only on $P_2, P_3, P_4, P_5, P_6, P_7, P_8$. It is completely independent of whether a $P_0(x)$ term (e.g., $P_0(x) = 1$) is prepended and of any boundary convention at the endpoints of the sequence.
   - If one divides out the common factor $x$ and defines $\widetilde{P}_n(x) := P_n(x)/x$, then $\mathcal{H}^1, \mathcal{H}^2, \mathcal{H}^3$ scale every polynomial by $x^{-2}, x^{-4}, x^{-8}$ respectively, giving $[x^{26}](\mathcal{H}^3\{\widetilde{P}_n\})_5 = -32 < 0$ (and the same $8$ negative coefficients shifted down by $8$ degrees).

3. **Remark on the paper's empirical statement (`0806.3392.src` L288–292):** The paper states that for $1 \le n \le 16$, $\{P_n(x)\}$ was found to be "log-concave of order 3 with respect to $3$-$q$-log-convex". Our exact calculation refutes the $3$-$q$-log-convexity of $\{P_n(x)\}_{n=1}^8$ (hence also of $\{P_n(x)\}_{n=1}^{16}$) at $n = 5$; separately, $B_6(x) = (\mathcal{H}\{P_n\})_6(x)$ is not even coefficientwise log-concave, since $[x^3] B_6 = 207$, $[x^4] B_6 = 2018$, $[x^5] B_6 = 23373$, and $2018^2 - 207 \cdot 23373 = 4{,}072{,}324 - 4{,}838{,}211 = -765{,}887 < 0$.

4. **Structural reason for $14$ vs $16$:** For $n \ge 4$, $b_n = \frac{1}{2}\bigl((n^2 - 3n + 1)^2 + 1\bigr)$ agrees with the quartic polynomial $q(n) := \frac{1}{2}(n^4 - 6n^3 + 11n^2 - 6n + 2)$ at $n = 3$ as well ($q(3) = 1 = b_3$), while $q(2) = 1 \neq 0 = b_2$. Consequently $u_n = 4n^2 - 14n + 11$ holds for $n = 5, 6, 7$ (and in fact all $n \ge 5$), giving $2\Delta^2 u_n = 16$ for $n = 5, 6$, whereas $u_3 = 4 = (4\cdot 9 - 42 + 11) - 1$ is lower by $1$, giving $2\Delta^2 u_4 = 16 - 2 = 14$.
