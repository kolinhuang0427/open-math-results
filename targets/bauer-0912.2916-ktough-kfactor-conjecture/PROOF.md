# Disproof of the `k`-Tough to `k`-Factor Degree-Sequence Conjecture (`0912.2916`)

**Target:** Unnumbered Conjecture in D. Bauer, H. Broersma, J. van den Heuvel, N. Kahl, and E. Schmeichel, *"Degree Sequences and the Existence of $k$-Factors"*, `arXiv:0912.2916v2` (8 Mar 2011; `v1` 15 Dec 2009; `kfactor-new03.tex`, L1114–1119; *Graphs and Combinatorics* **28**(2):149–166, 2012).

**Answer:** **FALSE — unconditionally disproved.**
1. **Theorem 1 (Infinite literal family for every $k \ge 2$):** For every integer $k \ge 2$ and every even integer $n \ge 2k + 2$, the $(n-2)$-regular sequence $\pi_{k,n} = (n-2)^n$ (realized by $K_n - M$) satisfies Theorem `\ref{tough}` with $t = k$, yet fails Theorem `\ref{thm:k-factor}` at $(a, b, q) = (0, 0, 2)$. At $k = 2$, $n = 6$ ($\pi_{2,6} = 4^6$) is the smallest counterexample order.
2. **Theorem 2 (Non-vacuous and interior $a, b \ge 1$ counterexamples):** Even if Theorem `\ref{tough}` is required to apply non-vacuously and $(a, b)$ is restricted to $a \ge 1, b \ge 1$ — and even simultaneously with $q = 0$, $r \le s$, even $n$, $d_1 \ge 2k$, and $d_n = n - 1$ — the conjecture remains **false**! We give explicit graphical counterexamples at $(k, n) = (2, 8), (3, 10), (2, 15), (2, 16), (2, 17), (2, 18)$.

---

## Theorem 1 (Infinite Counterexample Family: $\pi_{k,n} = (n-2)^n$)

Let $k \ge 2$ be any integer and let $n \ge 2k + 2$ be any even integer. Consider the constant sequence $\pi_{k,n} = (d_1, \dots, d_n)$ with $d_i = n - 2$ for all $1 \le i \le n$. Then:
1. $\pi_{k,n}$ is graphical, $n > k + 1$, and $kn$ is even;
2. $\pi_{k,n}$ satisfies the hypothesis of Theorem `\ref{tough}` with $t = k$ (so $\pi_{k,n}$ is forcibly $k$-tough graphical by Theorem `\ref{tough}`);
3. $\pi_{k,n}$ fails condition `(ii)` of Theorem `\ref{thm:k-factor}` at $(a, b, q) = (0, 0, 2)$.

### Proof

1. **Hypotheses on $\pi_{k,n}, k, n$.** Since $n$ is even, $kn$ is even and $n \ge 2k + 2 > k + 1$. Take a complete graph $K_n$ on $V = \{0, \dots, n-1\}$ and delete the perfect matching $M = \{(2j, 2j+1) : 0 \le j < n/2\}$. The resulting simple graph $K_n - M$ is $(n-2)$-regular, so $\pi_{k,n}$ is graphical. (Also $d_1 = n - 2 \ge 2k \ge k$, so Theorem `\ref{thm:k-factor}`(i) holds.)
2. **Theorem `\ref{tough}` with $t = k$.** Since $t = k \ge 2$ is an integer, $(t+1)\lceil t\rceil / t = k + 1 < n$. Let $i$ be any integer with $k \le i < \frac{kn}{k+1}$. Then $\lfloor i/k \rfloor \ge 1$, so $d_{\lfloor i/k \rfloor} = n - 2$. Because $n \ge 2k + 2$,
   $$(k+1)(n - 2) - kn = n - 2(k + 1) \ge 0 \implies \frac{kn}{k+1} \le n - 2,$$
   and hence $i < \frac{kn}{k+1} \le n - 2 = d_{\lfloor i/k \rfloor}$. Thus the implication $d_{\lfloor i/k \rfloor} \le i \implies d_{n-i} \ge n - \lfloor i/k \rfloor$ holds vacuously for every $i$ in range.
3. **Failure of Theorem `\ref{thm:k-factor}`(ii) at $(a, b, q) = (0, 0, 2)$.**
   - Ranges: $0 \le a = 0 < n/2$ (since $n \ge 6$); $0 \le b = 0 \le n - a = n$; and $\max\{0, a(k - b) + 2\} = \max\{0, 2\} = 2 \le q = 2 \le n - a - b = n$.
   - Degree-sum hypothesis: $\sum_{i=1}^0 d_i = 0 \le k(0) + (0)(0) - k(0) + 2 - 2 = 0$.
   - Parameters: $r = a + k + q - 2 = k$, and since $k \ge 2$ gives $b - k + 1 = 1 - k \le -1 < 0$,
     $$s = n - \max\{0, 1 - k\} - \max\{0, 2 - 1\} - 1 = n - 0 - 1 - 1 = n - 2.$$
   - Comparison: $n \ge 2k + 2$ implies $s = n - 2 \ge 2k > k = r$, so $r \le s$.
   - Antecedent: using the standing convention $d_0 = 0$ (`kfactor-new03.tex`, L908, and explicitly confirmed for $b = 0$ at L1037), we have $d_b = d_0 = 0 \le k = r$.
   - Conclusion: `(*)` requires $d_{n-a} = d_n \ge \max\{r, s\} + 1 = n - 1$, contradicting $d_n = n - 2$. $\square$

*(Minimality for $k = 2$: exhaustive check in `verify.py` confirms that every graphical sequence of length $n \in \{4, 5\}$ satisfies the conjecture for $k = 2$, so $n = 6$ with $\pi_{2,6} = 4^6$ is the smallest counterexample for $k = 2$.)*

---

## Theorem 2 (Counterexamples Surviving Non-Vacuity and $a, b \ge 1, q = 0, r \le s, d_n = n - 1$)

Each sequence $\pi = (d_1 \le \dots \le d_n)$ below is graphical (certified both by the Erdős–Gallai inequalities and by an explicit Havel–Hakimi simple graph realization in `verify.py`), satisfies $n > k + 1$ with $kn$ even, satisfies Theorem `\ref{tough}` with $t = k$ **non-vacuously** (at least one $i$ triggers $d_{\lfloor i/k \rfloor} \le i$), satisfies $d_1 \ge 2k > k$, and violates Theorem `\ref{thm:k-factor}`(ii) at the stated triple $(a, b, q)$. For all $k = 2$ cases, $\pi$ also satisfies the best monotone $2$-factor condition (Theorem `\ref{thm:342}` of `arXiv:1405.5760`).

| Label | $k$ | $n$ | $\pi$ (sorted ascending, $d_1, \dots, d_n$) | Active $i$ in Thm `\ref{tough}` | Failing $(a, b, q)$ | $\sum_{i=1}^b d_i$ vs. RHS | $(r, s)$ | Active $d$-bound | Required vs. actual $d_{n-a}$ |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `C2` | $2$ | $8$ | $(5^2, 6^6)$ | $i=5$ ($d_2=5, d_3=6\ge 6$) | $(0,0,2)$ | $0 \le 0$ | $(2, 6)$ | $d_0=0 \le 2$ | $d_8 \ge 7$ vs. $6$ |
| `C4` | $3$ | $10$ | $(7^2, 8^8)$ | $i=7$ ($d_2=7, d_3=8\ge 8$) | $(0,0,2)$ | $0 \le 0$ | $(3, 8)$ | $d_0=0 \le 3$ | $d_{10} \ge 9$ vs. $8$ |
| `C3` | $2$ | $15$ | $(4^2, 8^3, 11^4, 13^6)$ | $i=4,5,8,9$ | $(7,3,5)$ | $16 \le 16$ | $(12, 8)$ | $d_5=8 \le 8$ | $d_8 \ge 13$ vs. $11$ |
| `C5` | $2$ | $16$ | $(4, 6, 8, 10^2, 11^{10}, 12)$ | $i=10$ ($d_5=10, d_6=11\ge 11$) | $(1,1,5)$ | $4 \le 4$ | $(6, 11)$ | $d_1=4 \le 6$ | $d_{15} \ge 12$ vs. $11$ |
| `C6` | $2$ | $17$ | $(4, 6^3, 13^5, 14^7, 15)$ | $i=6,7,8,9$ | $(8,4,0)$ | $22 \le 22$ | $(8, 13)$ | $d_4=6 \le 8$ | $d_9 \ge 14$ vs. $13$ |
| `C7` | $2$ | $18$ | $(4, 6^3, 12^4, 14^2, 15^6, 17^2)$ | $i=6,7,8,9$ | $(8,4,0)$ | $22 \le 22$ | $(8, 14)$ | $d_4=6 \le 8$ | $d_{10} \ge 15$ vs. $14$ |

### Direct arithmetic check of `C7` (strengthened case: even $n$, $a \ge 1, b \ge 1, q = 0, r \le s, d_n = n - 1$)

For $k = 2, n = 18$, $\pi = (4, 6, 6, 6, 12, 12, 12, 12, 14, 14, 15, 15, 15, 15, 15, 15, 17, 17)$:
- Degree sum: $4 + 3(6) + 4(12) + 2(14) + 6(15) + 2(17) = 4 + 18 + 48 + 28 + 90 + 34 = 222$ (even), and Erdős–Gallai / Havel–Hakimi confirm graphicality.
- Theorem `\ref{tough}` with $t = 2$: the integer range is $2 \le i < 36/3 = 12$, i.e., $i \in \{2, \dots, 11\}$:
  - $i \in \{2, 3\}$: $\lfloor i/2 \rfloor = 1$, $d_1 = 4 > i$ (vacuous).
  - $i \in \{4, 5\}$: $\lfloor i/2 \rfloor = 2$, $d_2 = 6 > i$ (vacuous).
  - $i \in \{6, 7\}$: $\lfloor i/2 \rfloor = 3$, $d_3 = 6 \le i$; required $d_{18-i} \ge 15$. Minimum index is $18 - 7 = 11$, and $d_{11} = 15 \ge 15$ (holds, non-vacuously).
  - $i \in \{8, 9\}$: $\lfloor i/2 \rfloor = 4$, $d_4 = 6 \le i$; required $d_{18-i} \ge 14$. Minimum index is $18 - 9 = 9$, and $d_9 = 14 \ge 14$ (holds, non-vacuously).
  - $i \in \{10, 11\}$: $\lfloor i/2 \rfloor = 5$, $d_5 = 12 > i$ (vacuous).
- Failure of Theorem `\ref{thm:k-factor}`(ii) at $(a, b, q) = (8, 4, 0)$:
  - $0 \le 8 < 9 = n/2$; $0 \le 4 \le 10 = n - a$; $\max\{0, 8(2 - 4) + 2\} = \max\{0, -14\} = 0 \le 0 \le 6 = n - a - b$.
  - $\sum_{i=1}^4 d_i = 4 + 6 + 6 + 6 = 22 \le 2(4) + 8(4) - 2(8) + 0 - 2 = 8 + 32 - 16 - 2 = 22$.
  - $r = 8 + 2 + 0 - 2 = 8$, and $s = 18 - \max\{0, 4 - 2 + 1\} - \max\{0, 0 - 1\} - 1 = 18 - 3 - 0 - 1 = 14$.
  - Since $r = 8 \le 14 = s$ and $d_4 = 6 \le 8 = r$, condition `(*)` requires $d_{18-8} = d_{10} \ge \max\{8, 14\} + 1 = 15$, contradicting $d_{10} = 14$. $\square$

*(All remaining rows `C2`–`C6` are verified with exact integer arithmetic by `verify.py`.)*

*(Additional note on `C3`: `C3` also fails Theorem `\ref{thm:k-factor}`(ii) at $(7, 4, 4)$, with $r = 11 > s = 8$, $d_4 = 8 \le 8$, and $d_8 = 11 < 12$, as well as at $(0, 0, 2)$.)*
