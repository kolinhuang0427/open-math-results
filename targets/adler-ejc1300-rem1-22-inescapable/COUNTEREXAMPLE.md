# Counterexample: $\mathcal{M}_2$ Is Not an Inescapable Submonoid of $\mathcal{A}(\mathbf{Z})$

## Theorem

Under Adler's composition law (1.2)–(1.3) on $\mathcal{A}(\mathbf{Z})$ with $u = -1$, where for an $m \times m$ array $A = (a_{ij})$ and an $n \times n$ array $B = (b_{kl})$ their product $C = A * B$ is the $mn \times mn$ array with entries
$$c_{mk+i,\,ml+j} = m^2(b_{kl} - 1) + a_{ij} \qquad (0 \le i, j \le m - 1,\ 0 \le k, l \le n - 1),$$
the submonoid $\mathcal{M}_2$ of magic squares is **not** inescapable in $\mathcal{A}(\mathbf{Z})$, nor even in the smaller submonoid of semimagic squares (arrays satisfying conditions (i), (ii), and (iii) of Definition (1.1)).

Explicitly, consider the two $4 \times 4$ integer arrays
$$A = \begin{pmatrix} 5 & 12 & 13 & 4 \\ 8 & 14 & 3 & 9 \\ 11 & 1 & 16 & 6 \\ 10 & 7 & 2 & 15 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & 13 & 16 & 4 \\ 6 & 10 & 7 & 11 \\ 12 & 9 & 8 & 5 \\ 15 & 2 & 3 & 14 \end{pmatrix}.$$
Then:
1. $A, B \notin \mathcal{M}_2$ (both satisfy conditions (i)–(iii) with magic line sum $34$, yet both violate condition (iv) on both main diagonals);
2. $C = A * B$ is a $16 \times 16$ magic square ($C \in \mathcal{M}_2$, with entries $\{1, \dots, 256\}$ and every row, column, main diagonal, and anti-diagonal summing to $2056$).

This answers Remark (1.22) (p. 7) of Adler (1997) in the **negative**.

## Proof

### 1. Checking $A$ and $B$

Both $A$ and $B$ contain each integer in $\{1, \dots, 16\}$ exactly once (condition (i)).

- **Row sums of $A$:** $5+12+13+4 = 34$, $8+14+3+9 = 34$, $11+1+16+6 = 34$, $10+7+2+15 = 34$.
- **Column sums of $A$:** $5+8+11+10 = 34$, $12+14+1+7 = 34$, $13+3+16+2 = 34$, $4+9+6+15 = 34$.
- **Diagonal sums of $A$:**
  - main diagonal: $a_{00} + a_{11} + a_{22} + a_{33} = 5 + 14 + 16 + 15 = 50 = 34 + 16 \ne 34$;
  - anti-diagonal: $a_{03} + a_{12} + a_{21} + a_{30} = 4 + 3 + 1 + 10 = 18 = 34 - 16 \ne 34$.

- **Row sums of $B$:** $1+13+16+4 = 34$, $6+10+7+11 = 34$, $12+9+8+5 = 34$, $15+2+3+14 = 34$.
- **Column sums of $B$:** $1+6+12+15 = 34$, $13+10+9+2 = 34$, $16+7+8+3 = 34$, $4+11+5+14 = 34$.
- **Diagonal sums of $B$:**
  - main diagonal: $b_{00} + b_{11} + b_{22} + b_{33} = 1 + 10 + 8 + 14 = 33 = 34 - 1 \ne 34$;
  - anti-diagonal: $b_{03} + b_{12} + b_{21} + b_{30} = 4 + 7 + 9 + 15 = 35 = 34 + 1 \ne 34$.

Hence both $A$ and $B$ satisfy (i)–(iii) and fail (iv) (in fact, even the two diagonals of $A$ are unequal, and the two diagonals of $B$ are unequal). Therefore $A \notin \mathcal{M}_2$ and $B \notin \mathcal{M}_2$.

### 2. Checking $C = A * B \in \mathcal{M}_2$

Here $m = n = 4$, so $c_{4k+i,\,4l+j} = 16(b_{kl} - 1) + a_{ij}$ for $0 \le i, j, k, l \le 3$.

- **Condition (i):** As $(k, l)$ ranges over $\{0, 1, 2, 3\}^2$, $b_{kl} - 1$ ranges bijectively over $\{0, \dots, 15\}$. As $(i, j)$ ranges over $\{0, 1, 2, 3\}^2$, $a_{ij}$ ranges bijectively over $\{1, \dots, 16\}$. By uniqueness of base-$16$ representation with digits in $\{0, \dots, 15\}$ and $\{1, \dots, 16\}$, $c_{4k+i,\,4l+j}$ ranges bijectively over $\{1, \dots, 256\}$.

- **Conditions (ii) and (iii):** For any fixed row $r = 4k + i$, using (1.15),
  $$\sum_{s=0}^{15} c_{rs} = 16 \cdot 4 \sum_{l=0}^{3} (b_{kl} - 1) + 4 \sum_{j=0}^{3} a_{ij} = 64(34 - 4) + 4 \cdot 34 = 1920 + 136 = 2056.$$
  Similarly, for any fixed column $s = 4l + j$,
  $$\sum_{r=0}^{15} c_{rs} = 16 \cdot 4 \sum_{k=0}^{3} (b_{kl} - 1) + 4 \sum_{i=0}^{3} a_{ij} = 64(34 - 4) + 4 \cdot 34 = 2056.$$

- **Condition (iv):**
  - *Main diagonal* ($r = s$, i.e., $k = l$ and $i = j$):
    $$\sum_{r=0}^{15} c_{rr} = \sum_{k=0}^{3} \sum_{i=0}^{3} \bigl(16(b_{kk} - 1) + a_{ii}\bigr) = 64 \sum_{k=0}^{3} (b_{kk} - 1) + 4 \sum_{i=0}^{3} a_{ii} = 64(33 - 4) + 4 \cdot 50 = 1856 + 200 = 2056.$$
  - *Anti-diagonal* ($r + s = 15$, i.e., $k + l = 3$ and $i + j = 3$):
    $$\sum_{r=0}^{15} c_{r,15-r} = \sum_{k=0}^{3} \sum_{i=0}^{3} \bigl(16(b_{k,3-k} - 1) + a_{i,3-i}\bigr) = 64 \sum_{k=0}^{3} (b_{k,3-k} - 1) + 4 \sum_{i=0}^{3} a_{i,3-i} = 64(35 - 4) + 4 \cdot 18 = 1984 + 72 = 2056.$$

(The same cancellation works because $m^3(\mathrm{md}_B - 34) + n(\mathrm{md}_A - 34) = 64(-1) + 4(16) = 0$ and $m^3(\mathrm{ad}_B - 34) + n(\mathrm{ad}_A - 34) = 64(1) + 4(-16) = 0$.)

Thus $C = A * B \in \mathcal{M}_2$, while $A, B \notin \mathcal{M}_2$. Therefore $\mathcal{M}_2$ is not an inescapable submonoid of $\mathcal{A}(\mathbf{Z})$.

## Remarks

1. **Shifted $u = 0$ convention:** Under the alternative convention on page 5 of Adler (1997) ($u = 0$, entries $0, \dots, n^2 - 1$, product $c_{mk+i,ml+j} = m^2 b_{kl} + a_{ij}$), subtracting $1$ from every entry of $A$, $B$, and $C$ gives an equally valid counterexample with line sum $30$ for $A_0, B_0$, diagonal sums $(46, 14)$ and $(29, 31)$, and magic sum $2040$ for $C_0 = A_0 * B_0$.
2. **Trivial gauge shift in $\mathcal{A}(\mathbf{Z})$:** Without requiring condition (i) on the factors, $\mathcal{A}(\mathbf{Z})$ admits an even simpler failure of inescapability via shifting a constant multiple of $m^2$: for any magic square $M$ of order $m \ge 3$ and any nonzero integer $t$, setting $A' = M - m^2 t J_m$ and $B' = M + t J_m$ (where $J_m$ is the all-ones matrix) yields $A' * B' = M * M \in \mathcal{M}_2$ while $A', B' \notin \mathcal{M}_2$ (since their entries leave $\{1, \dots, m^2\}$). The $4 \times 4$ pair $(A, B)$ above avoids this degeneracy entirely and shows that $\mathcal{M}_2$ is not even inescapable inside the submonoid of semimagic squares satisfying conditions (i)–(iii).
3. **Minimality among semimagic factorizations:** No product $C = A * B \in \mathcal{M}_2$ of order $mn < 16$ can have non-magic semimagic factors $A, B$. Indeed, $m = 1$ or $n = 1$ makes one factor the identity $(1)$ and the other equal to $C$; no $2 \times 2$ semimagic square with entries $\{1, 2, 3, 4\}$ exists (row sum must be $5$, leaving no valid column sum); and for $(m, n) \in \{(3,3), (3,4), (4,3), (3,5), (5,3)\}$, the identity $m^3(d_B - S_B) + n(d_A - S_A) = 0$ (for each diagonal $d \in \{\mathrm{md}, \mathrm{ad}\}$) forces $d_A - S_A = 0$ and $d_B - S_B = 0$ (checked exhaustively by [verify.py](verify.py) for $3 \times 3$ and by divisibility bounds on $|d_A - S_A|$ for the remaining pairs).

## Verification

[verify.py](verify.py) performs an exact pure-integer verification (with an AST self-audit rejecting floats, complex numbers, division, floor division, exponentiation, `divmod`, and non-allowlisted imports). It verifies:
- $A$ and $B$ satisfy conditions (i)–(iii) with line sum $34$ and fail condition (iv) on both diagonals;
- all $256$ entries, $16$ row sums, $16$ column sums, and both main diagonal sums of $C = A * B$ satisfy Definition (1.1) with magic sum $2056$;
- the shifted $u = 0$ variant $(A_0, B_0, C_0)$ with magic sum $2040$;
- the trivial gauge-shift remark at $m = 3, t = 1$;
- the nonexistence of any semimagic counterexample of order $mn < 16$.

## Scope and Non-Claims

- We refute inescapability of $\mathcal{M}_2$ in $\mathcal{A}(\mathbf{Z})$ (and in the submonoid of semimagic squares) for $N = 2$ (Remark (1.22), p. 7). We make no claim about whether $\mathcal{M}_N$ is inescapable for $N \ge 3$ (though the same mechanism naturally generalizes).
- This does **not** affect Theorem (1.26) (that $\mathcal{M}_2$ is a free monoid): Adler's proof uses only persuasiveness (Lemma (1.14)), not inescapability.
- No claim is made about any other question or estimate in Adler (1997).
