# Complete Characterization of Borda 1-Manipulability by Cloning the Preferred Candidate (Odd Number of Voters)

**Target:** E. Elkind, P. Faliszewski, and A. Slinko, *Cloning in Elections: Finding the Possible Winners*, *Journal of Artificial Intelligence Research* **42** (2011), pp. 529–573, §5.1, p. 545 (`doi:10.1613/jair.3468`, `jair:10733`, `arXiv:1401.4602`).

**Open Remark (p. 545):**
> "Proposition 5.3. *If an election with an odd number of voters can be $1$-manipulated with respect to Borda by cloning the manipulator's preferred candidate $c$, then $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$.*"
>
> "We remark that it is not clear if the converse direction of Proposition 5.3 holds: the condition $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$ is weaker than $\lceil r^+ \rceil \le \lfloor r^- \rfloor$, and we were unable to prove that it is sufficient for $1$-manipulability with respect to Borda."

**Outcome:** **YES (Proved).** The converse of Proposition 5.3 holds unconditionally, yielding an exact if-and-only-if characterization (and exact minimum clone count $k^* = 1 + \lceil \hat{r}^+ \rceil$, computable in linear time) for odd $n$.

---

## 1. Setup and Notation

Let $E = (A, R)$ be an election with finite candidate set $A$, profile $R = (R_1, \dots, R_n)$ of strict linear orders with **$n$ odd**, and a preferred candidate $c \in A$ with original Borda score $s = \mathrm{Sc}_B(c) = \sum_{i=1}^n |\{x \in A : c \succ_i x\}|$. As in Section 2 (pp. 532–533) and Section 3 (pp. 534–535):
- Winners are the alternatives achieving the maximum Borda score (**non-unique winner model**).
- A cloning replaces $c$ with $k \ge 1$ consecutive clones $c^{(1)}, \dots, c^{(k)}$ in every vote (leaving all other candidates uncloned; $k = 1$ leaves the election unchanged).
- A cloning is **$1$-successful** if (a) $c$ is not a winner of $E$, and (b) in *every* profile $R'$ obtained by choosing an arbitrary linear order on $\{c^{(1)}, \dots, c^{(k)}\}$ within each voter's clone block, at least one clone $c^{(j)}$ achieves the maximum Borda score in $R'$.

Partition $A \setminus \{c\}$ into
$$A^+ = \{a \in A \setminus \{c\} : \mathrm{Sc}_B(a) > s\}, \qquad A^- = \{b \in A \setminus \{c\} : \mathrm{Sc}_B(b) \le s\}.$$
For each $a \in A^+$, set $s_a = \mathrm{Sc}_B(a) - s \ge 1$ and $n_a = W(c, a) - W(a, c)$. For each $b \in A^-$, set $s_b = s - \mathrm{Sc}_B(b) \ge 0$ and $n_b = W(b, c) - W(c, b)$. (Notice we write $n_b, s_b$ for $b \in A^-$ to avoid shadowing $a \in A^+$.) Define
$$\hat{r}^+ = \begin{cases} +\infty & \text{if } n_a \le 0 \text{ for some } a \in A^+, \\ \max\bigl\{\frac{2s_a - 1}{n_a} \mid a \in A^+\bigr\} & \text{otherwise,} \end{cases} \qquad \hat{r}^- = \min\Bigl\{\frac{2s_b + 1}{n_b} \;\Big|\; b \in A^-,\; n_b > 0\Bigr\},$$
with the standard convention $\min \emptyset = +\infty$. (Following the paper's convention in Theorem 5.2, p. 545—*"Since $\lceil r^+ \rceil \le \lfloor r^- \rfloor$, we have $r^+ < +\infty$"*—the condition $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$ entails $\hat{r}^+ < +\infty$, which handles the degenerate case where $n_a \le 0$ for some $a \in A^+$ and $\{b \in A^- : n_b > 0\} = \emptyset$.)

---

## 2. Main Theorem (Converse of Proposition 5.3)

**Theorem 1.** *An election $E = (A, R)$ with an odd number $n$ of voters can be $1$-manipulated with respect to Borda by cloning the manipulator's preferred candidate $c$ alone if and only if $c$ is not a winner of $E$, $\hat{r}^+ < +\infty$, and $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$.*

*Moreover, whenever these conditions hold, replacing $c$ with $k = 1 + m$ clones is $1$-successful for every integer $m$ satisfying $\lceil \hat{r}^+ \rceil \le m \le \lfloor \hat{r}^- \rfloor$ (with $\lfloor +\infty \rfloor = +\infty$), and $k^* = 1 + \lceil \hat{r}^+ \rceil$ is the exact minimum number of clones required.*

*Proof.* **($\Rightarrow$)** Suppose cloning $c$ into $k$ clones is $1$-successful. By Definition 3.2 (p. 535), $c$ is not a winner of $E$ (so $A^+ \neq \emptyset$ and $k \ge 2$). By Proposition 5.3 (and its proof in Appendix A, pp. 562–563), Case 1 rules out $\hat{r}^+ = +\infty$ (even if $\{b \in A^- : n_b > 0\} = \emptyset$, because any $a \in A^+$ with $n_a \le 0$ strictly beats every clone of $c$ in the worst-case profile), and Case 2 yields
$$\lceil \hat{r}^+ \rceil \le k - 1 \le \lfloor \hat{r}^- \rfloor.$$
In particular, $\hat{r}^+ < +\infty$, $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$, and $k \ge 1 + \lceil \hat{r}^+ \rceil$.

**($\Leftarrow$)** Suppose $c$ is not a winner of $E$ (so $A^+ \neq \emptyset$), $\hat{r}^+ < +\infty$, and $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$. Note that $n \ge 3$: if $n = 1$, then any $a \in A^+$ satisfies $a \succ_1 c$, giving $n_a = -1 \le 0$ and contradicting $\hat{r}^+ < +\infty$.

Because $n$ is odd, for every $x \in A \setminus \{c\}$ the integer $n_x = \pm(W(c, x) - W(x, c)) = \pm(2 W(c, x) - n)$ is **odd** (in particular, $n_x \neq 0$). Since $\hat{r}^+ < +\infty$ and $A^+ \neq \emptyset$, every $a \in A^+$ satisfies $n_a \ge 1$ and $s_a \ge 1$, so $\frac{2s_a - 1}{n_a} \ge \frac{1}{n} > 0$, whence $\lceil \hat{r}^+ \rceil \ge 1$.

Now let $m$ be *any* integer with $\lceil \hat{r}^+ \rceil \le m \le \lfloor \hat{r}^- \rfloor$ (so $m \ge 1$; in particular, $m = \lceil \hat{r}^+ \rceil$ always exists), set $k = 1 + m \ge 2$, and replace $c$ with $k$ clones $c^{(1)}, \dots, c^{(k)}$. Let $R'$ be **any** profile obtained by choosing an arbitrary ordering of $\{c^{(1)}, \dots, c^{(k)}\}$ inside each voter's clone block, and write $\mathrm{Sc}'_B(\cdot)$ for Borda scores in $R'$.

**Step 1 (Lower bound on the best clone of $c$).** Consider any voter $i \in [n]$ who ranks $j$ candidates below $c$ in $R$. In $R'$, the $k$ clones of $c$ are ranked consecutively with $j, j + 1, \dots, j + k - 1$ candidates below them respectively (in some order), so they receive a combined score of
$$\sum_{t=0}^{k-1} (j + t) = k j + \frac{k(k - 1)}{2} = k j + \frac{k m}{2}$$
from voter $i$. Summing over all $n$ voters yields
$$\sum_{t=1}^k \mathrm{Sc}'_B(c^{(t)}) = k s + \frac{k n m}{2}.$$
By averaging (pigeonhole principle), at least one clone $c^* \in \{c^{(1)}, \dots, c^{(k)}\}$ has score $\mathrm{Sc}'_B(c^*) \ge s + \frac{n m}{2}$. Because $\mathrm{Sc}'_B(c^*)$ and $s$ are integers,
$$\mathrm{Sc}'_B(c^*) \ge s + \left\lceil \frac{n m}{2} \right\rceil.$$
Since $n$ is odd, $n m$ has the same parity as $m$, so
$$2 \left\lceil \frac{n m}{2} \right\rceil = n m + \varepsilon_m, \qquad \text{where } \varepsilon_m = \begin{cases} 0 & \text{if } m \text{ is even,} \\ 1 & \text{if } m \text{ is odd.} \end{cases}$$

**Step 2 (Exact score of every other candidate).** For any $x \in A \setminus \{c\}$ and any voter $i \in [n]$: if $c \succ_i x$, then all $k$ clones lie above $x$ in $R'_i$, so $x$ gains $0$ points; if $x \succ_i c$, then the single candidate $c$ below $x$ is replaced by $k$ clones below $x$, so $x$ gains $k - 1 = m$ points. Thus $\mathrm{Sc}'_B(x) = \mathrm{Sc}_B(x) + W(x, c) \cdot m$. Since $W(c, x) + W(x, c) = n$:
- for every $a \in A^+$, $W(a, c) = \frac{n - n_a}{2}$, so $\mathrm{Sc}'_B(a) = s + s_a + \frac{n - n_a}{2} m$;
- for every $b \in A^-$, $W(b, c) = \frac{n + n_b}{2}$, so $\mathrm{Sc}'_B(b) = s - s_b + \frac{n + n_b}{2} m$.

**Step 3 (Beating or tying every $a \in A^+$).** Fix $a \in A^+$. Since $m \ge \lceil \hat{r}^+ \rceil \ge \frac{2s_a - 1}{n_a}$ and $n_a > 0$, we have $n_a m \ge 2s_a - 1$.
- If $m$ is **odd**, then $\varepsilon_m = 1$, so $n_a m + \varepsilon_m = n_a m + 1 \ge 2s_a$.
- If $m$ is **even**, then $n_a m$ is even while $2s_a - 1$ is odd, so $n_a m \ge 2s_a - 1$ forces $n_a m \ge 2s_a$; hence $n_a m + \varepsilon_m = n_a m \ge 2s_a$.

In both cases,
$$2\bigl(\mathrm{Sc}'_B(c^*) - \mathrm{Sc}'_B(a)\bigr) \ge (n m + \varepsilon_m) - \bigl(2s_a + (n - n_a) m\bigr) = n_a m + \varepsilon_m - 2s_a \ge 0,$$
so $\mathrm{Sc}'_B(c^*) \ge \mathrm{Sc}'_B(a)$.

**Step 4 (Beating or tying every $b \in A^-$).** Fix $b \in A^-$.
- If $n_b \le 0$ (in fact $n_b \le -1$), then since $s_b \ge 0$ and $m \ge 1$,
  $$2\bigl(\mathrm{Sc}'_B(c^*) - \mathrm{Sc}'_B(b)\bigr) \ge (n m + \varepsilon_m) - \bigl(-2s_b + (n + n_b) m\bigr) = 2s_b + (-n_b) m + \varepsilon_m > 0.$$
- If $n_b > 0$, then $m \le \lfloor \hat{r}^- \rfloor \le \frac{2s_b + 1}{n_b}$ yields $n_b m \le 2s_b + 1$.
  - If $m$ is **odd**, then $\varepsilon_m = 1$, so $2s_b + \varepsilon_m - n_b m = (2s_b + 1) - n_b m \ge 0$.
  - If $m$ is **even**, then $n_b m$ is even while $2s_b + 1$ is odd, so $n_b m \le 2s_b + 1$ forces $n_b m \le 2s_b$; hence $2s_b + \varepsilon_m - n_b m = 2s_b - n_b m \ge 0$.

  In both cases,
  $$2\bigl(\mathrm{Sc}'_B(c^*) - \mathrm{Sc}'_B(b)\bigr) \ge 2s_b + \varepsilon_m - n_b m \ge 0,$$
  so $\mathrm{Sc}'_B(c^*) \ge \mathrm{Sc}'_B(b)$.

Thus $\mathrm{Sc}'_B(c^*) \ge \mathrm{Sc}'_B(x)$ for every $x \in A \setminus \{c\}$, so $c^*$ is a winner of $R'$ (and any clone of $c$ with maximum score among clones is a winner). Since $R'$ was arbitrary, cloning $c$ into $k = 1 + m$ clones is $1$-successful. Minimality of $k^* = 1 + \lceil \hat{r}^+ \rceil$ follows directly from the ($\Rightarrow$) bound $k - 1 \ge \lceil \hat{r}^+ \rceil$. $\blacksquare$

*(Corollary — Complexity: computing all Borda scores, pairwise margins $n_x$, and exact integer ceilings/floors $\lceil (2s_a - 1)/n_a \rceil$ and $\lfloor (2s_b + 1)/n_b \rfloor$ decides $1$-manipulability by cloning $c$ alone and outputs the exact minimum clone count $k^* = 1 + \lceil \hat{r}^+ \rceil$ in time linear in the input size $O(n |A|)$.)*

---

## 3. Concrete Separating Examples (Strictly Stronger Than Theorem 5.2's Criterion)

The condition $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$ is strictly weaker than Theorem 5.2's even-$n$ condition $\lceil r^+ \rceil \le \lfloor r^- \rfloor$ (where $r^+ = \max\{\frac{2s_a}{n_a}\}$, $r^- = \min\{\frac{2s_b}{n_b}\}$):

1. **Odd $m = 1$ ($k^* = 2$): $n = 3$, $A = \{c, x, a, b\}$:**
   - $R_1: b \succ c \succ a \succ x$,
   - $R_2: c \succ a \succ b \succ x$,
   - $R_3: a \succ x \succ b \succ c$.
   Original Borda scores are $\mathrm{Sc}_B(c) = 5$, $\mathrm{Sc}_B(x) = 2$, $\mathrm{Sc}_B(a) = 6$ (unique winner), $\mathrm{Sc}_B(b) = 5$. Thus $A^+ = \{a\}$ ($s_a = 1, n_a = 1$) and $A^- = \{x, b\}$ ($s_x = 3, n_x = -1$; $s_b = 0, n_b = 1$). We have
   $$\lceil r^+ \rceil = 2 > 0 = \lfloor r^- \rfloor, \qquad \lceil \hat{r}^+ \rceil = 1 = \lfloor \hat{r}^- \rfloor.$$
   Cloning $c$ into $k^* = 2$ clones yields $\mathrm{Sc}'_B(a) = 7$, $\mathrm{Sc}'_B(b) = 7$, $\mathrm{Sc}'_B(x) = 3$, and $\max(\mathrm{Sc}'_B(c^{(1)}), \mathrm{Sc}'_B(c^{(2)})) \ge \lceil 5 + 3/2 \rceil = 7$ on *all* $2^3 = 8$ clone orderings (all $8/8$ win). By contrast, $k = 3$ ($m = 2$) fails on the Appendix A profile $R'_1: c^{(3)} \succ c^{(1)} \succ c^{(2)}$, $R'_2: c^{(2)} \succ c^{(3)} \succ c^{(1)}$, $R'_3: c^{(1)} \succ c^{(2)} \succ c^{(3)}$ (every clone scores $8 < 9 = \mathrm{Sc}'_B(b)$).

2. **Even $m = 2$ ($k^* = 3$):** `verify.py` also verifies an exact integer parameter sweep over all odd $n \in \{3, 5, 7, 9, 11\}$ (covering both even $m$ and odd $m$ at both endpoints $\lceil \hat{r}^+ \rceil$ and $\lfloor \hat{r}^- \rfloor$), together with a concrete $n = 5$, $8$-candidate real Borda profile with $m^* = \lceil \hat{r}^+ \rceil = 2$ ($k^* = 3$ succeeds against Appendix A's worst-case ordering while $k = 2$ fails).

---

## 4. Scope and Non-Claims

- This proof has **not** been externally peer-reviewed and has **not** been formalized in Lean 4 or another proof assistant.
- Theorem 1 covers $1$-manipulability under **Borda** in the **non-unique winner model** when cloning **only** the preferred candidate $c$, for an **odd** number of voters $n$, following the paper's convention (Theorem 5.2, p. 545) that $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$ entails $\hat{r}^+ < +\infty$ (and $\hat{r}^- = +\infty$ when $\{b \in A^- : n_b > 0\} = \emptyset$).
- Arbitrary-candidate $1$-manipulability under Borda (p. 546), Borda $q$-Cloning for $q \in (0, 1)$, the unique-winner model, and `Plurality q-Cloning` for $q \in (0, 1)$ (p. 537) are **not** claimed here.
- The `verify.py` script tests finite odd-$n$ instances and profiles; it is a sanity check and does not replace the general proof above.
