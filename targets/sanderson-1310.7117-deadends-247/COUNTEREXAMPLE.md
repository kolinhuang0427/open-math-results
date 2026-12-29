# Counterexample to Sanderson's Conjecture (`arXiv:1310.7117v1`, `paper.tex` `L126–128`, `L500`)

## Counterexample Instance

- Alphabet: $A = \{0, 1\}$ ($l = |A| = 2 > 1$).
- Forbidden square lengths: $\mathbf{s} = (i_3, i_2, i_1) = (2, 4, 7)$, strictly increasing with $r = 3 > l = 2$ and $i_r = i_3 = 2 \ge 2$.
- Word length: $N = 2 i_1 = 14$.
- Bad words: $B(\mathbf{s}) = \{vv : |v| \in \{2, 4, 7\}\}$.

### Failure of Condition 3) (`paper.tex` `L126`)

The length-$l = 2$ subsequences of $\mathbf{s} = (2, 4, 7)$ are:
1. $(2, 4)$ — of the form $(k, 2k)$ with $k = 2$ (satisfies Condition 3).
2. $(2, 7)$ — **not** of the form $(k, 2k)$ (since $7 \ne 4$), and there is no $t$ with $0 < t < l - 1 = 1$ (and even under the widened index range $t = 1$, $i_{j_1} = 7 > 2 = i_{j_2}$). **Violates Condition 3.**
3. $(4, 7)$ — **not** of the form $(k, 2k)$ (since $7 \ne 8$), and there is no $t$ with $0 < t < 1$ (and even for $t = 1$, $i_{j_1} = 7 > 4 = i_{j_2}$). **Violates Condition 3.**

(Moreover, $\mathbf{s} = (2, 4, 7)$ itself satisfies Condition C of `L308–315`: $i_2 = 4 > 2 = i_3$ and $i_1 = 7 > 4 + 2 = i_2 + i_3$.)

Thus Condition 3) fails for $(A, \mathbf{s})$. To refute the conjecture, it remains to show that $G(2, 4, 7)$ has **no dead-ends** (and no dead-starts).

---

## Proof That $G(2, 4, 7)$ Has No Dead-Starts and No Dead-Ends

By reversal symmetry (`paper.tex` `L171`), a word $w = w_1 \dots w_{14} \in A^{14}$ is a dead-end (meaning $w$ is $\mathbf{s}$-squarefree and $w_2 \dots w_{14} a \in A^* B(\mathbf{s})$ for every $a \in \{0, 1\}$) if and only if its reversal $w^R = w_{14} \dots w_1$ is a dead-start (meaning $w^R$ is $\mathbf{s}$-squarefree and $a w^R_1 \dots w^R_{13} \in B(\mathbf{s}) A^*$ for every $a \in \{0, 1\}$). Notice this also matches the exact graph definition on `L159` ($w \to w'$ iff $w' = a w_1 \dots w_{13}$), where $\mathrm{outdegree}(w) = 0$ is precisely the dead-start condition.

Assume for contradiction that $w = w_1 \dots w_{14} \in \{0, 1\}^{14}$ is a dead-start of $G(2, 4, 7)$. Then:
- $w$ contains no $2$-, $4$-, or $7$-square (in particular, $w_1 \dots w_{13}$ is $\mathbf{s}$-squarefree).
- For each $a \in \{0, 1\}$, $a w_1 \dots w_{13}$ begins with a square of some length $k_a \in \{2, 4, 7\}$. (No square can start at position $\ge 2$ of $a w_1 \dots w_{13}$ because $w_1 \dots w_{13}$ is $\mathbf{s}$-squarefree.)
- For a given $k \in \{2, 4, 7\}$, the word $a w_1 \dots w_{13}$ starts with a $k$-square iff:
  $$w_k = a \qquad \text{and} \qquad w_t = w_{t + k} \quad \text{for all } 1 \le t \le k - 1. \tag{R1}$$
- Since $w_{k_0} = 0 \ne 1 = w_{k_1}$, we must have $k_0 \ne k_1$. Let $T = \{k_0, k_1\} \subset \{2, 4, 7\}$; then $w$ satisfies **(R1)** for both elements of $T$ and $w_{k_0} \ne w_{k_1}$ (**R2**).

We eliminate all three possibilities for $T$ (using 1-indexed positions $w_1, \dots, w_{14}$ and writing "$\text{$k$-sq @}p$" for the factor $w_p \dots w_{p+2k-1}$):

### Case 1: $T = \{2, 4\}$

Condition **(R1)** gives $w_1 = w_3$ ($k=2$) and $w_1 = w_5$, $w_2 = w_6$, $w_3 = w_7$ ($k=4$). Hence $w_1 = w_3 = w_5 = w_7$ and $w_2 = w_6$.
- Avoiding **$2$-sq @1** ($w_1 w_2 w_3 w_4 = w_1 w_2 w_1 w_4$) forces $w_4 \ne w_2$.
- Avoiding **$2$-sq @5** ($w_5 w_6 w_7 w_8 = w_1 w_2 w_1 w_8$) forces $w_8 \ne w_2$.
- Since $|A| = 2$, $w_4 \ne w_2$ and $w_8 \ne w_2$ force $w_4 = w_8$.
- Then $w_1 \dots w_8 = (w_1 w_2 w_1 w_4)^2$ is a **$4$-sq @1**, contradiction.

### Case 2: $T = \{2, 7\}$

Condition **(R1)** gives $w_1 = w_3$ ($k=2$) and $w_t = w_{t+7}$ for $1 \le t \le 6$ ($k=7$).
Let $(a, b, c, d, e, f, g) = (w_1, w_2, w_4, w_5, w_6, w_7, w_{14})$, so:
$$w = (a, b, a, c, d, e, f, a, b, a, c, d, e, g).$$
By symmetry of the alphabet $\{0, 1\}$, assume without loss of generality that $b = 0$.
1. **(R2)** ($w_2 \ne w_7$) forces $f = 1$.
2. Avoiding **$7$-sq @1** ($w_1 \dots w_7 = a0acde1$ vs. $w_8 \dots w_{14} = a0acdeg$) forces $g \ne f$, so $g = 0$.
3. Avoiding **$2$-sq @1** ($a0ac$) forces $c \ne b = 0$, so $c = 1$.

Thus $w = (a, 0, a, 1, d, e, 1, a, 0, a, 1, d, e, 0)$ with $(a, d, e) \in \{0, 1\}^3$. All $8$ assignments contain a $2$- or $4$-square:

| $(a, d, e)$ | $w_1 \dots w_{14}$ | Forbidden square |
| :---: | :---: | :---: |
| $(0, 0, 0)$ | `00010010001000` | $4$-sq @5 (`0010`$^2$) |
| $(0, 0, 1)$ | `00010110001010` | $2$-sq @3 (`01`$^2$) |
| $(0, 1, 0)$ | `00011010001100` | $2$-sq @5 (`10`$^2$) |
| $(0, 1, 1)$ | `00011110001110` | $2$-sq @4 (`11`$^2$) |
| $(1, 0, 0)$ | `10110011011000` | $4$-sq @2 (`0110`$^2$) |
| $(1, 0, 1)$ | `10110111011010` | $2$-sq @11 (`10`$^2$) |
| $(1, 1, 0)$ | `10111011011100` | $4$-sq @1 (`1011`$^2$) |
| $(1, 1, 1)$ | `10111111011110` | $2$-sq @3 (`11`$^2$) |

(Even more concisely: in $w = (a, 0, a, 1, d, e, 1, a, 0, a, 1, d, e, 0)$, avoiding $2$-sq @4 (`1de1`) forbids $(d,e)=(1,1)$; if $e=1$ then $d=0$, giving $2$-sq @3 (`01`$^2$) for $a=0$ or $2$-sq @11 (`10`$^2$) for $a=1$; if $e=0$ then $d=1$ gives $2$-sq @5 (`10`$^2$) for $a=0$ or $4$-sq @1 (`1011`$^2$) for $a=1$, while $d=0$ gives $4$-sq @5 (`0010`$^2$) for $a=0$ or $4$-sq @2 (`0110`$^2$) for $a=1$.) Contradiction.

### Case 3: $T = \{4, 7\}$

Condition **(R1)** gives $w_1 = w_5$, $w_2 = w_6$, $w_3 = w_7$ ($k=4$) and $w_t = w_{t+7}$ for $1 \le t \le 6$ ($k=7$).
Chaining these equalities yields:
- $w_1 = w_5 = w_{12}$ and $w_8 = w_1$,
- $w_2 = w_6 = w_{13}$ and $w_9 = w_2$,
- $w_3 = w_7 = w_{10}$,
- $w_4 = w_{11}$.

Writing $(a, b, c, d, g) = (w_1, w_2, w_3, w_4, w_{14})$, we obtain:
$$w = (a, b, c, d, a, b, c, a, b, c, d, a, b, g).$$
- **(R2)** ($w_4 \ne w_7$) forces $d \ne c$.
- Avoiding **$4$-sq @1** ($abcd$ vs. $abca$) forces $d \ne a$.
- Since $|A| = 2$, $d \ne c$ and $d \ne a$ force $a = c$.
- Now if $b = a$, then $w_5 w_6 w_7 w_8 = (a, a, a, a)$ is a **$2$-sq @5**; if $b \ne a$, then $b = d$, so $w_1 w_2 w_3 w_4 = (a, d, a, d)$ is a **$2$-sq @1**.

Contradiction.

---

## Conclusion

All three cases fail, so $G(2, 4, 7)$ over $A = \{0, 1\}$ has no dead-starts and, by reversal (`L171`), no dead-ends, even though $\mathbf{s} = (2, 4, 7)$ fails Condition 3) of Theorem~\ref{thm-main} (`L126`). Thus the conjecture stated at `paper.tex` `L128` and `L500` is **false**.

*(Remark: The mechanism is exactly the one identified by Sanderson in `Remark` `L500` for $\mathbf{s} = (2, 4, 5)$, where `2`-squarefreeness killed the `(4, 5)` candidates while `(2, 5)` survived. For $\mathbf{s} = (2, 4, 7)$, `4`-squarefreeness kills all `(2, 7)` candidates, `2`-squarefreeness kills all `(4, 7)` candidates, and `(2, 4)` already has no binary dead-starts.)*

## Exact Verification Summary

[`verify.py`](verify.py) (zero imports, zero floating-point/division/power operations) exhaustively checks:
1. All $2^{14} = 16,384$ binary words of length $14$ for $\mathbf{s} = (2, 4, 7)$: exactly **$852$** are $(2, 4, 7)$-squarefree, **$0$** are dead-starts (under `L159`/`L171`), and **$0$** are dead-ends (under `L170`).
2. Direct mechanical replay of Cases 1–3 (`T = {2, 4}`, `{2, 7}`, `{4, 7}`), verifying every single forced equality and every square cited above.
3. Exact Condition 3) and Condition C checks on $\mathbf{s} = (2, 4, 7)$ ($l = 2$, $r = 3$, $i_r = 2$).
4. Contrast checks on Sanderson's own examples from `paper.tex` `L500` and Theorem 2:
   - $\mathbf{s} = (4, 5)$: $w = \texttt{aaabaaaaba}$ (`L500` text) actually contains the $5$-square $(\texttt{aaaba})^2$; the corrected word $w' = \texttt{aaabaaaabb}$ is a genuine $(4, 5)$ dead-start that is not $2$-squarefree (`aa`$^2$ at pos $5$).
   - $\mathbf{s} = (2, 4, 5)$, $v = \texttt{bbbaabbbab}$ (`b^3 a^2 b^3 a b`): confirmed dead-start (`pre a` creates $5$-sq @1, `pre b` creates $2$-sq @1).
   - $\mathbf{s} = (2, 4)$, all $2^8 = 256$ binary words: confirmed $0$ dead-starts and $0$ dead-ends (Theorem 2).
