# Disproof of Ferguson's Partizan $2 \times 2$ Matrix Nim Conjecture

## Statement Refuted

In Thomas S. Ferguson, *"Another Form of Matrix Nim"*, *Electron. J. Combin.* **8(2)** (2001), `#R9`, pp. 1–9 (`doi:10.37236/1608`), Section 7 (p. 9) states:

> Conjecture: For $a < c$ and for $b$ and $d$ sufficiently large (say, $d > 2c$ and $b > a + c$), we have $v = \min\{b - c, a + d - 2c\} \pm a$.

Under the rules of Section 2 (p. 2), positions are $2 \times 2$ matrices $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ of nonnegative integers; Left subtracts a positive integer $k$ from a column, Right subtracts a positive integer $k$ from a row, all entries must remain nonnegative, and normal play applies (last move wins). For any integer $m$ and positive integer $a$, the switch $m \pm a$ is $\{m + a \mid m - a\}$, so its negative is $-(m \pm a) = \{-m + a \mid -m - a\}$.

We recall **Theorem 5** (pp. 7–8): for $b \ge c$, the value of $\begin{pmatrix} 0 & b \\ c & d \end{pmatrix}$ is
1. $*d$ if $d \le c$;
2. $0$ if $b = c$ and $c < d$;
3. $2^{-(2c + 1 - d)}$ if $b > c$ and $c < d \le 2c$;
4. $\min\{d - 2c, b - c\}$ if $b > c$ and $2c < d$.

We also recall the transposition identity (p. 7) $\begin{pmatrix} a & b \\ c & d \end{pmatrix} = -\begin{pmatrix} a & c \\ b & d \end{pmatrix}$ and row/column permutation invariance (p. 2).

## Main Result

**Theorem.** *Let $a = 2$, and let $c, b, d$ be any integers satisfying*
$$c \ge 3, \qquad b \ge c + 3 \quad (\text{i.e., } b > a + c), \qquad d \ge 2c + 1 \quad (\text{i.e., } d > 2c).$$
*Set $m = \min\{b - c,\, 2 + d - 2c\}$ and $G = \begin{pmatrix} 2 & b \\ c & d \end{pmatrix}$. Then $m \ge 3$ and $G \parallel (m \pm 2)$ (i.e., $G \not\le m \pm 2$ and $G \not\ge m \pm 2$). In particular, $G \neq m \pm 2$.*

Because $b$ and $d$ may be chosen arbitrarily large (for example, $a = 2, c = 3$, and any $b \ge 6, d \ge 7$), Ferguson's conjecture is **false** for every interpretation of "$b$ and $d$ sufficiently large" (whether the explicit thresholds $d > 2c, b > a + c$ or arbitrarily larger bounds $b, d \ge N_0(a, c)$).

*Smallest concrete instance with $a = 2, c = 3$:*
$$G = \begin{pmatrix} 2 & 6 \\ 3 & 7 \end{pmatrix}, \qquad m = \min\{6 - 3,\, 2 + 7 - 6\} = 3, \qquad m \pm 2 = \{5 \mid 1\}.$$
Note that $G$ fails to equal $\{5 \mid 1\}$ even though $b = 6 > 5 = a + c$ and $d = 7 > 6 = 2c$.

## Proof

Write $S = -(m \pm 2) = \{-m + 2 \mid -m - 2\}$. By the fundamental criterion of normal-play combinatorial game theory, $G \not\le m \pm 2$ iff Left wins moving first in $G + S$, and $G \not\ge m \pm 2$ iff Right wins moving first in $G + S$.

First note that $b - c \ge 3$ and $2 + d - 2c \ge 2 + 1 = 3$, so $m = \min\{b - c, d - 2c + 2\} \ge 3$.

### Part 1: Left wins moving first in $G + S$ (so $G \not\le m \pm 2$)

Left opens in $G$ by subtracting $k = 1$ from Column 1, reaching
$$G_1 + S, \qquad G_1 = \begin{pmatrix} 1 & b \\ c - 1 & d \end{pmatrix}.$$
It is Right's turn. Every legal move of Right from $G_1 + S$ is one of the following four types (Row 1 has entries $(1, b)$ with $b \ge 1$, so only $k = 1$ is legal; Row 2 has entries $(c - 1, d)$ with $d > 2c > c - 1$, so $1 \le k \le c - 1$):

1. **Right moves in $S$ to $-m - 2$**, leaving $G_1 + (-m - 2)$.
   Left subtracts $k = 1$ from Column 1 of $G_1$ to reach $\begin{pmatrix} 0 & b \\ c - 2 & d \end{pmatrix} + (-m - 2)$. Since $c - 2 \ge 1$, $b \ge c + 3 > c - 2$, and $d \ge 2c + 1 > 2(c - 2)$, Theorem 5 Part 4 gives
   $$\begin{pmatrix} 0 & b \\ c - 2 & d \end{pmatrix} = \min\{d - 2(c - 2),\, b - (c - 2)\} = \min\{(d - 2c + 2) + 2,\, (b - c) + 2\} = m + 2.$$
   Thus the resulting sum has value $(m + 2) + (-m - 2) = 0$ with Right to move, so Left wins.

2. **Right subtracts $k = 1$ from Row 1 of $G_1$**, leaving $\begin{pmatrix} 0 & b - 1 \\ c - 1 & d \end{pmatrix} + S$.
   Left replies in $S$ by moving to $-m + 2$. Since $b - 1 \ge c + 2 > c - 1$ and $d \ge 2c + 1 > 2(c - 1)$, Theorem 5 Part 4 gives
   $$\begin{pmatrix} 0 & b - 1 \\ c - 1 & d \end{pmatrix} = \min\{d - 2(c - 1),\, (b - 1) - (c - 1)\} = \min\{d - 2c + 2,\, b - c\} = m.$$
   The resulting sum has value $m + (-m + 2) = +2 > 0$, so Left wins.

3. **Right subtracts $k = c - 1$ from Row 2 of $G_1$**, leaving $\begin{pmatrix} 1 & b \\ 0 & d - c + 1 \end{pmatrix} + S$.
   Left replies in $S$ by moving to $-m + 2$. Swapping the two rows gives $\begin{pmatrix} 0 & d - c + 1 \\ 1 & b \end{pmatrix}$. We have $d - c + 1 \ge c + 2 \ge 5 > 1$ and $b \ge c + 3 \ge 6 > 2$, so Theorem 5 Part 4 gives
   $$\begin{pmatrix} 0 & d - c + 1 \\ 1 & b \end{pmatrix} = \min\{b - 2,\, (d - c + 1) - 1\} = \min\{b - 2,\, d - c\} = \min\{(b - c) + (c - 2),\, (d - 2c + 2) + (c - 2)\} = m + c - 2 \ge m + 1.$$
   The resulting sum has value $(m + c - 2) + (-m + 2) = c \ge 3 > 0$, so Left wins.

4. **Right subtracts $k \in \{1, \dots, c - 2\}$ from Row 2 of $G_1$**, leaving $\begin{pmatrix} 1 & b \\ c - 1 - k & d - k \end{pmatrix} + S$.
   Since $c - 1 - k \ge 1$, Left subtracts $1$ from Column 1 to reach
   $$\begin{pmatrix} 0 & b \\ c - 2 - k & d - k \end{pmatrix} + S.$$
   Put $c' = c - 2 - k \ge 0$ and $d' = d - k$. Notice $b \ge c + 3 > c'$ and
   $$d' - 2c' = (d - k) - 2(c - 2 - k) = (d - 2c + 2) + 2 + k > 0.$$
   - If $c' \ge 1$, Theorem 5 Part 4 gives $\begin{pmatrix} 0 & b \\ c' & d' \end{pmatrix} = \min\{d' - 2c',\, b - c'\} = \min\{(d - 2c + 2) + 2 + k,\, (b - c) + 2 + k\} = m + 2 + k$.
   - If $c' = 0$ (so $k = c - 2$), row 1 has a zero in Column 1 and row 2 has a zero in Column 1, so Right has no moves in $\begin{pmatrix} 0 & b \\ 0 & d' \end{pmatrix}$ and Left has $\min\{b, d'\}$ moves in Column 2; hence its value is $\min\{b, d'\} = \min\{(b - c) + c,\, (d - 2c + 2) + c\} = m + c = m + 2 + k$.

   In both cases, the resulting position has game value
   $$(m + 2 + k) + \{-m + 2 \mid -m - 2\}.$$
   To see that Left wins with Right to move, observe that for any integer $n = m + 2 + k$ and any switch $S = \{-m + 2 \mid -m - 2\}$, the game $n + S$ is strictly positive (the canonical form of the positive integer $n$ has no Right options, so Right's only option is $n + (-m - 2) = k \ge 1 > 0$; Left's option $n + (-m + 2) = 4 + k > 0$ is also positive). By the fundamental invariance of normal-play outcomes under game-value equality, Left wins from $\begin{pmatrix} 0 & b \\ c' & d' \end{pmatrix} + S$ with Right to move.

Hence Left wins every branch from $G_1 + S$, so Left wins moving first in $G + S$, i.e., $G \not\le m \pm 2$.

### Part 2: Right wins moving first in $G + S$ (so $G \not\ge m \pm 2$)

Right opens in $G$ by subtracting $k = 1$ from Row 1, reaching
$$H_1 + S, \qquad H_1 = \begin{pmatrix} 1 & b - 1 \\ c & d \end{pmatrix}.$$
It is Left's turn. Every legal move of Left from $H_1 + S$ is one of the following three types (Column 1 has entries $(1, c)$ with $c \ge 3$, so only $k = 1$ is legal; Column 2 has entries $(b - 1, d)$, so $1 \le k \le \min\{b - 1, d\}$):

1. **Left moves in $S$ to $-m + 2$**, leaving $H_1 + (-m + 2)$.
   Right subtracts $k = 1$ from Row 1 of $H_1$ to reach $\begin{pmatrix} 0 & b - 2 \\ c & d \end{pmatrix} + (-m + 2)$. Since $b - 2 \ge c + 1 > c$ and $d \ge 2c + 1 > 2c$, Theorem 5 Part 4 gives
   $$\begin{pmatrix} 0 & b - 2 \\ c & d \end{pmatrix} = \min\{d - 2c,\, (b - 2) - c\} = \min\{(d - 2c + 2) - 2,\, (b - c) - 2\} = m - 2.$$
   Thus the sum has value $(m - 2) + (-m + 2) = 0$ with Left to move, so Right wins.

2. **Left subtracts $k = 1$ from Column 1 of $H_1$**, leaving $\begin{pmatrix} 0 & b - 1 \\ c - 1 & d \end{pmatrix} + S$.
   Right replies in $S$ by moving to $-m - 2$. As computed in Part 1(2), $\begin{pmatrix} 0 & b - 1 \\ c - 1 & d \end{pmatrix} = m$, so the sum has value $m + (-m - 2) = -2 < 0$, and Right wins.

3. **Left subtracts $k \in \{1, \dots, \min\{b - 1, d\}\}$ from Column 2 of $H_1$**, leaving $\begin{pmatrix} 1 & b - 1 - k \\ c & d - k \end{pmatrix} + S$.
   - *Subcase 3a: $b - 1 - k \ge 1$.* Right subtracts $1$ from Row 1 to reach $X + S$ with $X = \begin{pmatrix} 0 & b' \\ c & d' \end{pmatrix}$, where $b' = b - 2 - k \ge 0$ and $d' = d - k \ge 0$, leaving Left to move. We show $X < m - 2$ in every regime of Theorem 5:
     - If $b' > c$ and $d' > 2c$: Theorem 5 Part 4 gives $X = \min\{d - k - 2c, b - 2 - k - c\} = m - 2 - k \le m - 3 < m - 2$.
     - If $b' > c$ and $c < d' \le 2c$: Theorem 5 Part 3 gives $X = 2^{-(2c + 1 - d')} \le 1/2 < 1 \le m - 2$ (since $m \ge 3$).
     - If $b' = c$ and $d' > c$: Theorem 5 Part 2 gives $X = 0 < 1 \le m - 2$.
     - If $b' \ge c$ and $d' \le c$: Theorem 5 Part 1 gives $X = *d' < 1 \le m - 2$.
     - If $0 < b' < c$: by transposition, $X = -\begin{pmatrix} 0 & c \\ b' & d' \end{pmatrix}$. By Theorem 5 applied to $\begin{pmatrix} 0 & c \\ b' & d' \end{pmatrix}$ (with $c > b'$), that matrix is either $*d'$, a positive dyadic rational, or a positive integer, so $X$ is either $*d'$ or a strictly negative number; in every case $X < 1 \le m - 2$.
     - If $b' = 0$: both columns have a zero in Row 1, so Left has no moves in $X$ and Right has $\min\{c, d'\}$ moves in Row 2; thus $X = -\min\{c, d'\} \le 0 < 1 \le m - 2$.

     (Here $*t < 1$ holds for every $t \ge 0$ because in $*t - 1$, Left has no move in $-1$ and moving $*t \to *s$ with $s < t$ leaves $*s - 1 < 0$ by induction on $t$, while Right wins moving first via $*t \to 0$, leaving $-1 < 0$.) Every matrix $X$ with a zero in the top-left entry has value equal to either a number or a nimber (Theorem 5, p. 8). For a number $x < m - 2$, by the Number Translation Theorem (since $S$ is not a number) we have $x + S = \{x - m + 2 \mid x - m - 2\} < 0$ since both options are strictly negative; for a nimber $*t$ and $m \ge 3$, in $*t + S$ with Left to move, moving in $S$ leaves $*t - (m - 2) \le *t - 1 < 0$, and moving in $*t$ to $*s$ ($s < t$) allows Right to answer in $S$ to $*s - (m + 2) < 0$. Thus Right wins $X + S$ with Left to move in all cases.

   - *Subcase 3b: $b - 1 - k = 0$ (so $k = b - 1 \le d$).* Left has reached $Y + S$ with $Y = \begin{pmatrix} 1 & 0 \\ c & d - b + 1 \end{pmatrix}$ and Right to move. Right replies immediately in $S$ by moving to $-m - 2$, leaving $Y - m - 2$. Swapping columns and transposing gives
     $$Y = \begin{pmatrix} 0 & 1 \\ d - b + 1 & c \end{pmatrix} = -\begin{pmatrix} 0 & d - b + 1 \\ 1 & c \end{pmatrix}.$$
     - If $d - b + 1 = 0$: $Y = \begin{pmatrix} 0 & 1 \\ 0 & c \end{pmatrix} = \min\{1, c\} = 1$ (since $c \ge 3$, Right has no moves and Left has one move in Column 2). Then $Y - m - 2 = 1 - m - 2 \le -4 < 0$ (as $m \ge 3$), so Right wins.
     - If $d - b + 1 \ge 1$: by Theorem 5 applied to $\begin{pmatrix} 0 & d - b + 1 \\ 1 & c \end{pmatrix}$ (with $c \ge 3 > 2$), its value is $0$ (if $d - b + 1 = 1$) or $\min\{c - 2, d - b\} \ge 1$ (if $d - b + 1 \ge 2$). Hence $Y \le 0$, so $Y - m - 2 \le -m - 2 \le -5 < 0$, and Right wins.

Therefore Right wins every branch from $H_1 + S$, so Right wins moving first in $G + S$, i.e., $G \not\ge m \pm 2$.

Combining Parts 1 and 2, $G \parallel (m \pm 2)$, so $G \neq m \pm 2$. $\blacksquare$

## Verification Summary

[verify.py](verify.py) (pure integer arithmetic, zero floats/rationals/external packages) independently verifies:
1. Exact normal-play minimax outcome of $G + \{-m + a \mid -m - a\}$ (with both Left first and Right first) for all $a = 2, c \in \{3, 4, 5\}, b \in \{c+3, c+4, c+5\}, d \in \{2c+1, 2c+2, 2c+3\}$ ($27$ instances), confirming Left wins first **and** Right wins first ($G \parallel m \pm 2$) on every instance (and confirms $a = 1$ gives equality on $c \in \{2, 3, 4\}, b \in \{c+2, c+3, c+4\}, d \in \{2c+1, 2c+2, 2c+3\}$, $27$ instances).
2. Theorem 5 (exact dyadic/nimber value via integer pair encoding) against direct normal-play game comparison on all $\begin{pmatrix} 0 & b \\ c & d \end{pmatrix}$ with $0 \le b, c, d \le 6$ ($343$ instances).
3. Every algebraic case and inequality in Parts 1 and 2 of the proof above over $3 \le c \le 10$, $c + 3 \le b \le c + 10$, $2c + 1 \le d \le 2c + 10$ (including every $k$ in Part 1(4) and Part 2(3a, 3b)), plus the concrete instance $G = \begin{pmatrix} 2 & 6 \\ 3 & 7 \end{pmatrix}$ ($m = 3$, $m \pm 2 = \{5 \mid 1\}$).

## Scope and Non-Claims

- Refutes Ferguson's p. 9 conjecture for every $(a, c, b, d)$ with $a = 2, c \ge 3, b > c + 2, d > 2c$, including arbitrarily large $b$ and $d$.
- Does not establish a proof (or disproof) for $a = 1$ across all $c \ge 2, b > c + 1, d > 2c$, nor for $a \ge 3$ analytically (though finite minimax checks in [verify.py](verify.py) also show $G \parallel (m \pm a)$ for sample $a = 3$ instances).
- Does not determine the canonical form of $G = \begin{pmatrix} 2 & b \\ c & d \end{pmatrix}$.
- Internal proof and finite verification are not external peer review or a Lean formalization.
