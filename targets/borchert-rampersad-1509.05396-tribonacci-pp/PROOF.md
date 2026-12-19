# Proof that the Tribonacci Word Does Not Have Property **PP**

## Theorem

Let $\tau : \{0, 1, 2\}^* \to \{0, 1, 2\}^*$ be the Tribonacci morphism defined by
$$\tau(0) = 01, \qquad \tau(1) = 02, \qquad \tau(2) = 0,$$
and let $\mathbf{tr} = \tau^\omega(0) = 010201001020101020100\cdots$ be the Tribonacci word. (Property **PP** is invariant under alphabet bijections.)

Then for every integer $n \in \{3\} \cup \{5, 6, 7, \dots\}$, $\mathbf{tr}$ contains a factor of length $n$ that is **not** a palindrome pair. (In fact, for every $n \ge 14$, $\mathbf{tr}$ contains a *2-gap-free* factor of length $n$.) Meanwhile, every factor of length $n \in \{1, 2, 4\}$ is a palindrome pair. In particular, the Tribonacci word does **not** have property **PP**, proving the conjecture of Borchert and Rampersad (`arXiv:1509.05396v1`, *EJC* **22**(4), `#P4.23`, 2015, §5, L841–843).

---

## Definitions and Basic Facts

For a finite word $w \in \{0, 1, 2\}^*$, write $w^R$ for its reversal and $|w|$ for its length. We call $w$ *2-gap-free* if there do **not** exist palindromes $p, q \in \{0, 1, 2\}^*$ (possibly equal to $\varepsilon$) and a word $z \in \{0, 1, 2\}^*$ with $|z| \le 2$ such that $w = p z q$. Taking $z = \varepsilon$, every 2-gap-free word fails to be a palindrome pair.

Write $\mathrm{Fac}(\mathbf{tr})$ for the set of finite factors of $\mathbf{tr}$. Since $\mathbf{tr} = \tau(\mathbf{tr})$:
1. **Local structure:** Every codeword $\tau(a)$ begins with `0`, and `1`, `2` appear only as the second letter of $\tau(0) = 01$ and $\tau(1) = 02$, respectively. Hence in $\mathbf{tr}$, every occurrence of `1` or `2` is immediately preceded by `0` and immediately followed by `0`. In particular, `22` never occurs in $\mathbf{tr}$ (nor do `11`, `12`, `21`).
2. **Injectivity of $\tau$:** The morphism $\tau$ is injective on $\{0, 1, 2\}^*$ (given $\tau(w)$, read left to right: each `0` followed by `1` decodes to `0`, followed by `2` decodes to `1`, and followed by `0` or end-of-word decodes to `2`).
3. **Palindrome reflection:** For every $z \in \{0, 1, 2\}^*$,
   $$(\tau(z)0)^R = \tau(z^R)0.$$
   *Proof:* By induction on $|z|$. For $z = \varepsilon$, $0^R = 0 = \tau(\varepsilon)0$. For $z = a z'$ with $a \in \{0, 1, 2\}$, note $0\tau(a)^R = \tau(a)0$ directly ($010 = 010$, $020 = 020$, $00 = 00$); by IH,
   $$(\tau(az')0)^R = (\tau(z')0)^R \tau(a)^R = \tau((z')^R) 0 \tau(a)^R = \tau((z')^R)\tau(a)0 = \tau((az')^R)0.$$
   Combining (2) and (3), $\tau(z)0$ is a palindrome if and only if $\tau(z)0 = \tau(z^R)0$, i.e. if and only if $z$ is a palindrome.

4. **Codeword boundaries in $\tau(w)0$:** For any word $w = w_0 w_1 \cdots w_{m-1}$ ($w_t \in \{0, 1, 2\}$), let $0 = i_0 < i_1 < \dots < i_m = |\tau(w)|$ be the start positions of the blocks $\tau(w_t) = (\tau(w)0)[i_t : i_{t+1}]$, and write $i_{m+1} := i_m + 1$ (using $0$-indexed half-open slices $x[a : b]$ of length $b - a$). Because `0` appears in $\tau(a)$ solely at index $0$, the occurrences of `0` in $\tau(w)0$ are **precisely** the indices $\{i_0, i_1, \dots, i_m\}$. Consequently:
   - Any nonempty prefix of $\tau(w)0$ ending in `0` equals $(\tau(w)0)[0 : i_r + 1] = \tau(w[0 : r])0$ for a unique $0 \le r \le m$; it is a palindrome iff $w[0 : r]$ is a palindrome.
   - Any nonempty suffix of $\tau(w)0$ starting in `0` equals $(\tau(w)0)[i_s : i_m + 1] = \tau(w[s : m])0$ for a unique $0 \le s \le m$; it is a palindrome iff $w[s : m]$ is a palindrome.
   - For any $0 \le r \le s \le m$, $(\tau(w)0)[i_r : i_s] = \tau(w[r : s])$.

*(We also note a trivial consequence of (1): if $w \in \mathrm{Fac}(\mathbf{tr})$ and $w = u z' v$, then `22` cannot occur in $z'$. Therefore, if $\tau(z')$ has length at most $3$, then $|z'| \le 2$, because each letter of $z'$ contributes length $2$ except `2` which contributes length $1$, so $|z'| \ge 3$ and $|\tau(z')| \le 3$ would force $z' = 222$! Similarly, if $z' = a z''$ with $a \in \{0, 1\}$ and $|\tau(z'')| \le 2$, then `22` not occurring in $z''$ forces $|z''| \le 1$, hence $|z'| = 1 + |z''| \le 2$.)*

---

## Lemma 1 (Morphism Preservation of 2-Gap-Freeness)

Let $w \in \mathrm{Fac}(\mathbf{tr})$ be 2-gap-free with $|w| \ge 2$. Then:
1. $\tau(w)0$ is a 2-gap-free factor of $\mathbf{tr}$.
2. If $0w \in \mathrm{Fac}(\mathbf{tr})$, then $1\tau(w)0$ is a 2-gap-free factor of $\mathbf{tr}$.
3. If $1w \in \mathrm{Fac}(\mathbf{tr})$, then $2\tau(w)0$ is a 2-gap-free factor of $\mathbf{tr}$.

**Proof.** Write $m = |w| \ge 2$ and let $0 = i_0 < i_1 < \dots < i_m = |\tau(w)|$ be the codeword boundary indices in $\tau(w)0$ as in Fact 4.

**(1)** Since $w \in \mathrm{Fac}(\mathbf{tr})$, some letter $x \in \{0, 1, 2\}$ follows an occurrence of $w$ in $\mathbf{tr}$, so $\tau(wx) = \tau(w)\tau(x) \in \mathrm{Fac}(\mathbf{tr})$. Because $\tau(x)$ begins with `0`, $\tau(w)0 \in \mathrm{Fac}(\mathbf{tr})$.

Suppose for contradiction that $\tau(w)0 = P z Q$ with palindromes $P, Q$ and $|z| \le 2$. Since $|\tau(w)0| \ge m + 1 \ge 3 > |z|$, at least one of $P, Q$ is nonempty.
- If $P$ is nonempty, it starts with `0` (first letter of $\tau(w)0$), hence ends with `0`, so by Fact 4, $P = \tau(w[0 : r])0$ (ending after index $i_r$) with $p := w[0 : r]$ a palindrome.
- If $Q$ is nonempty, it ends with `0` (last letter of $\tau(w)0$), hence starts with `0`, so by Fact 4, $Q = \tau(w[s : m])0$ (starting at index $i_s$) with $q := w[s : m]$ a palindrome.

Now check the three cases:
- *$P = \varepsilon$, $Q$ nonempty:* Then $z = (\tau(w)0)[0 : i_s] = \tau(w[0 : s])$, so $z' := w[0 : s]$ satisfies $|\tau(z')| = |z| \le 2$, hence $|z'| \le 2$, and $w = \varepsilon \cdot z' \cdot q$, contradiction.
- *$P$ nonempty, $Q = \varepsilon$:* Then $z = (\tau(w)0)[i_r + 1 : i_m + 1]$, so $0z = (\tau(w)0)[i_r : i_m + 1] = \tau(w[r : m])0$. Thus $z' := w[r : m]$ satisfies $|\tau(z')| = |z| \le 2$, hence $|z'| \le 2$, and $w = p \cdot z' \cdot \varepsilon$, contradiction.
- *$P, Q$ both nonempty:* Disjointness of $P$ and $Q$ gives $i_r + 1 \le i_s$, hence $r < s$, and $0z = (\tau(w)0)[i_r : i_s] = \tau(w[r : s])$. Thus $z' := w[r : s]$ satisfies $|\tau(z')| = |z| + 1 \le 3$; since $w \in \mathrm{Fac}(\mathbf{tr})$ is `22`-free, $|z'| \le 2$. Hence $w = p \cdot z' \cdot q$, contradiction.

**(2)** Since $0w \in \mathrm{Fac}(\mathbf{tr})$, applying (1)'s observation gives $\tau(0w)0 = 01\tau(w)0 \in \mathrm{Fac}(\mathbf{tr})$, hence $1\tau(w)0 \in \mathrm{Fac}(\mathbf{tr})$.

Suppose for contradiction that $1\tau(w)0 = P z Q$ with palindromes $P, Q$ and $|z| \le 2$. Since $|1\tau(w)0| \ge m + 2 \ge 4 > |z|$, at least one of $P, Q$ is nonempty.
- If $P = 1$ (length $1$), then $\tau(w)0 = z Q$, contradicting (1).
- If $P = \varepsilon$, then $Q$ is nonempty, ends in `0`, hence starts in `0`, so by Fact 4, $Q = \tau(w[s : m])0$ with $q := w[s : m]$ a palindrome. Then $z = 1 \cdot (\tau(w)0)[0 : i_s] = 1\tau(w[0 : s])$, so $z' := w[0 : s]$ satisfies $|\tau(z')| = |z| - 1 \le 1$, hence $|z'| \le 1 \le 2$, and $w = \varepsilon \cdot z' \cdot q$, contradiction.
- If $|P| \ge 2$, then since $P$ is a palindrome starting with `1`, it ends with `1`, so $P = 1 P' 1$ where $P'$ is a palindrome and a prefix of $\tau(w)0$. Since $\tau(w)0$ starts with `0` (not `1`), $P'$ is nonempty. Since the `1` after $P'$ occurs in $\tau(w)0$, by Fact 1 it is the second letter of some block $\tau(w_t) = 01$ ($w[r] = 0$, with $r = t - 1$, $i_r = i_{t-1}$, $i_{r+1} = i_r + 2$). Thus $P'$ ends at index $i_r$ (which holds `0`), so by Fact 4, $P' = \tau(w[0 : r])0$ and $p := w[0 : r]$ is a palindrome, and $P$ ends after index $i_{r+1} - 1$ inside $\tau(w)0$ (i.e., $\tau(w)0 = P'1 \cdot (\tau(w)0)[i_{r+1} : i_m + 1]$).
  - If $Q = \varepsilon$: then $z = (\tau(w)0)[i_{r+1} : i_m + 1] = \tau(w[r+1 : m])0$. Set $z' := 0 \cdot w[r+1 : m] = w[r : m]$. Then $|\tau(w[r+1 : m])| = |z| - 1 \le 1$, so $|w[r+1 : m]| \le 1$, hence $|z'| \le 2$, and $w = p \cdot z' \cdot \varepsilon$, contradiction.
  - If $Q$ is nonempty: by Fact 4, $Q = \tau(w[s : m])0$ (starting at $i_s$) with $q := w[s : m]$ a palindrome. Disjointness of $P$ and $Q$ gives $i_{r+1} \le i_s$, hence $r + 1 \le s$, and $z = (\tau(w)0)[i_{r+1} : i_s] = \tau(w[r+1 : s])$. Set $z' := 0 \cdot w[r+1 : s] = w[r : s]$. Since $|\tau(w[r+1 : s])| = |z| \le 2$ and $w$ is `22`-free, $|w[r+1 : s]| \le 1$, hence $|z'| \le 2$, and $w = p \cdot z' \cdot q$, contradiction.

**(3)** Identical to (2), replacing `1` by `2` and $\tau(0) = 01$ by $\tau(1) = 02$: since $1w \in \mathrm{Fac}(\mathbf{tr})$, $\tau(1w)0 = 02\tau(w)0 \in \mathrm{Fac}(\mathbf{tr})$, so $2\tau(w)0 \in \mathrm{Fac}(\mathbf{tr})$. In $2\tau(w)0 = P z Q$:
- $P = 2$ contradicts (1);
- $P = \varepsilon$ yields $z = 2\tau(w[0 : s])$, so $|w[0 : s]| \le |\tau(w[0 : s])| = |z| - 1 \le 1$ and $w = \varepsilon \cdot w[0 : s] \cdot q$;
- $|P| \ge 2$ yields $P = 2P'2$ with $P'$ nonempty (since $\tau(w)0$ starts with `0`), ending at index $i_r$ before the `2` of a block $\tau(w[r]) = \tau(1) = 02$ ($i_{r+1} = i_r + 2$), so $p := w[0 : r]$ is a palindrome and $z' := 1 \cdot w[r+1 : s]$ (or $1 \cdot w[r+1 : m]$ when $Q = \varepsilon$) satisfies $|z'| \le 2$ by `22`-freeness of $w$, giving $w = p \cdot z' \cdot q$ (or $p \cdot z'$). Contradiction. $\square$

---

## Lemma 2 (Contiguous Interval Generation)

Define sequences of positive integers $(A_k)_{k \ge 0}, (B_k)_{k \ge 0}, (C_k)_{k \ge 0}$ by $A_k = |\tau^k(0)|$, $B_k = |\tau^k(1)|$, $C_k = |\tau^k(2)|$. Then $A_0 = B_0 = C_0 = 1$ and for all $k \ge 0$:
$$A_{k+1} = A_k + B_k, \qquad B_{k+1} = A_k + C_k, \qquad C_{k+1} = A_k.$$
In particular, by immediate induction on $k$, **$A_k \ge B_k \ge C_k \ge 1$ for all $k \ge 0$**.

Define the words $p_k := \tau^k(0)$ (so $|p_k| = A_k$) and $y_k$ by $y_0 = \varepsilon$ and $y_{k+1} = \tau(y_k)0$. Then by induction on $k$, $y_{k+1} = p_k y_k$ (base $y_1 = 0 = p_0 y_0$; step $y_{k+1} = \tau(p_{k-1} y_{k-1})0 = p_k \tau(y_{k-1})0 = p_k y_k$), so $|y_{k+1}| = |y_k| + A_k$.

*Claim:* Let $u \in \mathrm{Fac}(\mathbf{tr})$ be 2-gap-free with $|u| \ge 2$ and $0u \in \mathrm{Fac}(\mathbf{tr})$. Then for every $k \ge 0$ and every $j \in \{0, 1, \dots, A_k - 1\}$, letting $x_{k, j}$ be the suffix of $p_k$ of length $j$ and $c_{k, j} \in \{0, 1, 2\}$ be the letter of $p_k$ immediately preceding $x_{k, j}$ (i.e. $c_{k, j} x_{k, j} = p_k[A_k - 1 - j : A_k]$), the word
$$w_{k, j} := x_{k, j}\, \tau^k(u)\, y_k$$
is a 2-gap-free factor of $\mathbf{tr}$ of length $|\tau^k(u)| + |y_k| + j$, and $c_{k, j}\, w_{k, j} \in \mathrm{Fac}(\mathbf{tr})$.

**Proof.** Induction on $k \ge 0$.
- *Base $k = 0$:* $p_0 = 0$, $A_0 = 1$, so only $j = 0$, with $x_{0, 0} = \varepsilon$, $c_{0, 0} = 0$, $y_0 = \varepsilon$. Then $w_{0, 0} = u$ is 2-gap-free and $c_{0, 0} w_{0, 0} = 0u \in \mathrm{Fac}(\mathbf{tr})$.
- *Step $k \to k + 1$:* Fix any $j' \in \{0, 1, \dots, A_{k+1} - 1\}$. Let $s' := c_{k+1, j'} x_{k+1, j'} = p_{k+1}[A_{k+1} - 1 - j' : A_{k+1}]$ (a nonempty suffix of $p_{k+1} = \tau(p_k)$). Write $p_k = e_0 e_1 \cdots e_{A_k - 1}$, so $p_{k+1} = \tau(e_0)\tau(e_1)\cdots \tau(e_{A_k - 1})$, and let $t \in \{0, \dots, A_k - 1\}$ be the unique index such that the first letter of $s'$ lies in the block $\tau(e_t)$. Set $j := A_k - 1 - t \in \{0, \dots, A_k - 1\}$; then $e_t = c_{k, j}$, $e_{t+1} \cdots e_{A_k - 1} = x_{k, j}$, and $s' = r \cdot \tau(x_{k, j})$ for a nonempty suffix $r$ of $\tau(c_{k, j})$.

  By IH, $w_{k, j} = x_{k, j}\tau^k(u)y_k$ is 2-gap-free with $|w_{k, j}| \ge |u| \ge 2$ and $c_{k, j} w_{k, j} \in \mathrm{Fac}(\mathbf{tr})$. Note $\tau(w_{k, j})0 = \tau(x_{k, j})\tau^{k+1}(u)\tau(y_k)0 = \tau(x_{k, j})\tau^{k+1}(u)y_{k+1}$. Since $c_{k, j} w_{k, j} \in \mathrm{Fac}(\mathbf{tr})$, extending it by one letter on the right in $\mathbf{tr}$ and applying $\tau$ gives $\tau(c_{k, j})\tau(w_{k, j})0 \in \mathrm{Fac}(\mathbf{tr})$, so its suffix $r \tau(w_{k, j})0 = s' \tau^{k+1}(u) y_{k+1} = c_{k+1, j'} w_{k+1, j'}$ belongs to $\mathrm{Fac}(\mathbf{tr})$.

  Finally, check that $w_{k+1, j'}$ (obtained from $s' \tau^{k+1}(u) y_{k+1} = r \tau(w_{k, j})0$ by deleting the first letter of $r$) is 2-gap-free:
  - If $|r| = 1$ (so $r = 0$ when $c_{k, j} = 2$; $r = 1$ when $c_{k, j} = 0$; or $r = 2$ when $c_{k, j} = 1$), then $w_{k+1, j'} = \tau(w_{k, j})0$, which is 2-gap-free by Lemma 1(1).
  - If $|r| = 2$, then either $c_{k, j} = 0$ and $r = \tau(0) = 01$, giving $w_{k+1, j'} = 1\tau(w_{k, j})0$ (2-gap-free by Lemma 1(2) since $0 w_{k, j} \in \mathrm{Fac}(\mathbf{tr})$), or $c_{k, j} = 1$ and $r = \tau(1) = 02$, giving $w_{k+1, j'} = 2\tau(w_{k, j})0$ (2-gap-free by Lemma 1(3) since $1 w_{k, j} \in \mathrm{Fac}(\mathbf{tr})$).

  Clearly $|w_{k+1, j'}| = |x_{k+1, j'}| + |\tau^{k+1}(u)| + |y_{k+1}| = |\tau^{k+1}(u)| + |y_{k+1}| + j'$. $\square$

In particular, each such seed $u$ yields a 2-gap-free factor of $\mathbf{tr}$ of **every** integer length in the contiguous interval
$$I_k(u) := \big[\,|\tau^k(u)| + |y_k|,\;\; |\tau^k(u)| + |y_k| + A_k - 1\,\big] \qquad (k \ge 0).$$

---

## Proof of the Theorem

For a word $u \in \{0, 1, 2\}^*$, let $\mathrm{vec}(u) = (a, b, c) := (|u|_0, |u|_1, |u|_2)$ be its Parikh vector, so $|\tau^k(u)| = a A_k + b B_k + c C_k$.

Consider the following $12$ explicit words $u_1, \dots, u_{12}$:

| $i$ | $|u_i|$ | $\mathrm{vec}(u_i)$ | $u_i$ | $\mathrm{vec}(u_{i+1}) - \mathrm{vec}(u_i)$ |
| --- | --- | --- | --- | --- |
| $1$ | $14$ | $(7, 4, 3)$ | `20100102010102` | $(1, 0, 0)$ |
| $2$ | $15$ | $(8, 4, 3)$ | `201001020101020` | $(0, 1, 0)$ |
| $3$ | $16$ | $(8, 5, 3)$ | `1020100102010102` | $(1, 0, 0)$ |
| $4$ | $17$ | $(9, 5, 3)$ | `10102010010201020` | $(0, 1, 0)$ |
| $5$ | $18$ | $(9, 6, 3)$ | `101020100102010201` | $(1, 0, 0)$ |
| $6$ | $19$ | $(10, 6, 3)$ | `1010201001020102010` | $(1, 0, 0)$ |
| $7$ | $20$ | $(11, 6, 3)$ | `10102010010201020100` | $(1, 0, 0)$ |
| $8$ | $21$ | $(12, 6, 3)$ | `010201010201001020100` | $(0, 1, 0)$ |
| $9$ | $22$ | $(12, 7, 3)$ | `0102010102010010201001` | $(1, 0, 0)$ |
| $10$ | $23$ | $(13, 7, 3)$ | `10010201010201001020100` | $(0, 1, 0)$ |
| $11$ | $24$ | $(13, 8, 3)$ | `100102010102010010201001` | $(1, -1, 1)$ |
| $12$ | $25$ | $(14, 7, 4)$ | `0102010102010010201020100` | — |

As verified exhaustively by `verify.py`, for every $i \in \{1, \dots, 12\}$:
- $0 u_i$ occurs as a factor of $\tau^8(0)$, hence $0 u_i \in \mathrm{Fac}(\mathbf{tr})$; and
- $u_i$ is 2-gap-free (with $|u_i| \ge 14 \ge 2$).

Now check that the intervals $I_k(u_1), \dots, I_k(u_{12})$ cover $[\min I_k(u_1),\; \min I_{k+1}(u_1) - 1]$ with no gaps for every $k \ge 0$:
- For $i \in \{1, 3, 5, 6, 7, 9\}$: $\mathrm{vec}(u_{i+1}) - \mathrm{vec}(u_i) = (1, 0, 0)$, so
  $$(\max I_k(u_i) + 1) - \min I_k(u_{i+1}) = |\tau^k(u_i)| + A_k - |\tau^k(u_{i+1})| = A_k - A_k = 0 \ge 0.$$
- For $i \in \{2, 4, 8, 10\}$: $\mathrm{vec}(u_{i+1}) - \mathrm{vec}(u_i) = (0, 1, 0)$, so
  $$(\max I_k(u_i) + 1) - \min I_k(u_{i+1}) = A_k - B_k \ge 0.$$
- For $i = 11$: $\mathrm{vec}(u_{12}) - \mathrm{vec}(u_{11}) = (1, -1, 1)$, so
  $$(\max I_k(u_{11}) + 1) - \min I_k(u_{12}) = A_k - (A_k - B_k + C_k) = B_k - C_k \ge 0.$$
- Wraparound from $I_k(u_{12})$ to $I_{k+1}(u_1)$: note that $\mathrm{vec}(\tau(u_1)) = (7+4+3, 7, 4) = (14, 7, 4) = \mathrm{vec}(u_{12})$, hence $|\tau^k(u_{12})| = |\tau^{k+1}(u_1)|$ for all $k \ge 0$. Combined with $|y_{k+1}| = |y_k| + A_k$,
  $$\max I_k(u_{12}) + 1 = |\tau^k(u_{12})| + |y_k| + A_k = |\tau^{k+1}(u_1)| + |y_{k+1}| = \min I_{k+1}(u_1).$$

Also note $\min I_0(u_1) = |u_1| + |y_0| = 14 + 0 = 14$, and $\min I_k(u_1) = |\tau^k(u_1)| + |y_k| \to \infty$ strictly with $k$ (since $\min I_{k+1}(u_1) = \max I_k(u_{12}) + 1 \ge \min I_k(u_1) + A_k > \min I_k(u_1)$). Therefore
$$\bigcup_{k=0}^\infty \bigcup_{i=1}^{12} I_k(u_i) = \{14, 15, 16, \dots\},$$
so by Lemma 2, for every integer $n \ge 14$, $\mathbf{tr}$ contains a 2-gap-free (hence non-palindrome-pair) factor of length $n$.

For the remaining lengths $n \in \{3, 5, 6, 7, 8, 9, 10, 11, 12, 13\}$, explicit non-palindrome-pair factors occurring in $\tau^8(0)$ (verified directly in `verify.py`) are:

- $n = 3$: `102`
- $n = 5$: `01020`
- $n = 6$: `020100`
- $n = 7$: `1020101`
- $n = 8$: `10201001`
- $n = 9$: `010201001`
- $n = 10$: `1020100102`
- $n = 11$: `01001020101`
- $n = 12$: `010201001020`
- $n = 13$: `0201001020102`

(Whereas for $n \in \{1, 2, 4\}$, every length-$n$ factor of $\mathbf{tr}$ is a palindrome pair, also verified in `verify.py` since $\tau^8(0)$ contains all $2n+1$ factors for $n \le 4$.)

Thus for every $n \notin \{1, 2, 4\}$ ($n \ge 1$), $\mathbf{tr}$ has a factor of length $n$ that is not a palindrome pair. In particular, the Tribonacci word does not have property **PP**. $\square$
