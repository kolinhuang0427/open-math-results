# Proof: `MemberPN(w)` Runs in Average-Case $O(n)$ Time

**Target:** `arXiv:1404.2824v1 [cs.FL]` (*FUN 2014*, LNCS 8496:74–88, `doi:10.1007/978-3-319-07890-8_7`), `PNF_enumeration_arxiv.tex` L627–629; restated verbatim for `MemberPNF(w)` in `arXiv:2003.03222v2` (*Theor. Comput. Sci.* **842**:86–99, 2020, `doi:10.1016/j.tcs.2020.07.035`), `Final_JV_genalgo-els_final.tex` L833–835 & L849–864.

## Theorem

Under the uniform distribution over all $2^n$ binary words $w \in \{0, 1\}^n$ (in the unit-cost word-RAM model matching the paper's $O(n)$ Phase I and $O(n^2)$ Phase II specification), the two-phase membership tester **`MemberPN(w)`** (and **`MemberPNF(w)`**) runs in **average-case $O(n)$ time**.

Specifically, letting $M_a(n)$ be the number of words $w \in \{0, 1\}^n$ passing Test (a) alone and $M(n)$ be the number passing both Test (a) and Test (b), we prove that for **every** integer $n \ge 1$,
$$M(n) \le M_a(n) < \frac{50 \cdot 2^n}{n}.$$
*(Empirically, $n M_a(n) / 2^n$ approaches $\frac{2}{\ln 2} \approx 2.885$ rather than diverging; the elementary bound $50$ requires no asymptotic analysis or external theorems.)*

## Proof

### Step 1: Exact Characterization and Soundness of Phase I

Write any nonempty binary word $w \in \{0, 1\}^n$ ($n \ge 1$) uniquely as a concatenation of $c \ge 1$ maximal blocks of the form $1^{s_i} 0^{t_i}$ ($1 \le i \le c$), where $s_1 \ge 0$, $t_1 \ge 0$, $s_i \ge 1$ for all $2 \le i \le c$, $t_i \ge 1$ for all $1 \le i \le c - 1$, and $t_c \ge 0$. (In particular, if $w$ starts with $0$, then $s_1 = 0$ and $t_1 \ge 1$; if $w = 0^n$, then $c = 1, s_1 = 0, t_1 = n$.)

- **Phase I time:** A single left-to-right scan constructs the list of pairs $(s_i, t_i)$ with $c \le n$ and checks for each $i = 2, \dots, c$:
  - **Test (a):** reject if $s_i > s_1$;
  - **Test (b):** reject if $s_{i-1} + t_{i-1} + s_i \le s_1 + t_1$ and $s_{i-1} + s_i > s_1$.
  Since $s_i, t_i \in [0, n]$, each block takes $O(1)$ unit-cost RAM operations, so Phase I runs in at most $C_1 n$ time for every $w \in \{0, 1\}^n$.
- **Soundness:** If $s_i > s_1$ for some $i \ge 2$, then $w$ contains the factor $1^{s_i}$ which has strictly more $1$s than the prefix of length $s_i$ (which contains at most $s_1$ ones), so $w$ is not prefix normal. If $s_{i-1} + t_{i-1} + s_i \le s_1 + t_1$ and $s_{i-1} + s_i > s_1$, then the factor $1^{s_{i-1}} 0^{t_{i-1}} 1^{s_i}$ has length $\ell \le s_1 + t_1$ and contains $s_{i-1} + s_i > s_1$ ones, whereas the prefix of length $\ell$ (being a prefix of $1^{s_1} 0^{t_1}$) contains at most $s_1$ ones, so $w$ is not prefix normal.
- **Surviving set of Test (a):** Let $S_a(n) \subseteq \{0, 1\}^n$ be the set of words surviving Test (a), and let $M_a(n) = |S_a(n)|$.
  - If $s_1 = n$, then $w = 1^n \in S_a(n)$ ($1$ word).
  - If $s_1 = L \in \{0, 1, \dots, n - 1\}$, then $w$ begins with $1^L 0$, followed by a word $u \in \{0, 1\}^{n - L - 1}$. Condition "no $s_i > L$ for $i \ge 2$" holds if and only if $u$ contains no contiguous factor $1^{L+1}$! (Check $L = 0$: $w = 0u$ has no $s_i > 0$ for $i \ge 2$ iff $u = 0^{n-1}$, i.e., $u$ contains no factor $1^1$.)
  - Letting $a_r(m)$ denote the number of binary words of length $m$ containing no factor $1^r$ (with $r = L + 1$), we obtain the exact disjoint-union formula
    $$M_a(n) = 1 + \sum_{r=1}^{n} a_r(n - r). \tag{1}$$
  - Since Test (b) only rejects additional words, $M(n) \le M_a(n)$. *(This inequality also holds under the stricter reading of Test (a) that rejects ties $s_i = s_1$ for $i \ge 2$, or rejects $0^n$.)*

### Step 2: Elementary Exponential Bound on $p_r(m) = a_r(m) / 2^m$

Fix any integer $r \ge 1$. For every integer $m \ge 0$, set $p_r(m) = a_r(m) / 2^m \in [0, 1]$, and define
$$q_r := 1 - 2^{-(r+1)} \in (0, 1).$$

**Lemma.** *For all integers $r \ge 1$ and $m \ge 0$,*
$$p_r(m) \le 2 q_r^m \le 2 \exp\!\bigl(-m \cdot 2^{-(r+1)}\bigr). \tag{2}$$

*Proof of Lemma.* First observe that $p_r(m) = 1$ for $0 \le m \le r - 1$. For $m \ge r$, every word $u \in \{0, 1\}^m$ avoiding $1^r$ ends with a maximal trailing run of $j - 1$ ones for a unique $j \in \{1, \dots, r\}$, preceded by a $0$ and a word of length $m - j$ avoiding $1^r$. Since these $r$ classes partition the words counted by $a_r(m)$, we have the exact recurrence
$$a_r(m) = \sum_{j=1}^{r} a_r(m - j), \qquad\text{so}\qquad p_r(m) = \sum_{j=1}^{r} 2^{-j} p_r(m - j) \qquad (m \ge r). \tag{3}$$

We prove $p_r(m) \le 2 q_r^m$ by strong induction on $m$:

- *Base cases ($0 \le m \le r - 1$):* By Bernoulli's inequality (valid since $-2^{-(r+1)} \ge -1$ and $r - 1 \ge 0$),
  $$q_r^{r-1} = \bigl(1 - 2^{-(r+1)}\bigr)^{r-1} \ge 1 - \frac{r - 1}{2^{r+1}}.$$
  Because $2^r = (1 + 1)^r \ge 1 + r > r - 1$ for every $r \ge 1$, we have $\frac{r - 1}{2^{r+1}} < \frac{1}{2}$, hence $q_r^{r-1} > \frac{1}{2}$. Since $0 < q_r < 1$ and $m \le r - 1$, it follows that $2 q_r^m \ge 2 q_r^{r-1} > 1 = p_r(m)$.
- *Inductive step ($m \ge r$):* Assume $p_r(k) \le 2 q_r^k$ for all $0 \le k < m$. By (3),
  $$p_r(m) \le \sum_{j=1}^{r} 2^{-j} \cdot 2 q_r^{m-j} = 2 q_r^m \sum_{j=1}^{r} (2 q_r)^{-j}.$$
  Since $2 q_r = 2 - 2^{-r} \ge \frac{3}{2} > 1$, the finite geometric sum equals
  $$\sum_{j=1}^{r} (2 q_r)^{-j} = \frac{1 - (2 q_r)^{-r}}{2 q_r - 1} = \frac{1 - 2^{-r} q_r^{-r}}{1 - 2^{-r}}.$$
  Because $0 < q_r < 1$ and $r \ge 1$, we have $q_r^{-r} > 1$, so $2^{-r} q_r^{-r} > 2^{-r}$ and therefore $1 - 2^{-r} q_r^{-r} < 1 - 2^{-r}$. Dividing by $1 - 2^{-r} > 0$ gives $\sum_{j=1}^{r} (2 q_r)^{-j} < 1$, whence $p_r(m) < 2 q_r^m$.

Finally, $1 - x \le e^{-x}$ for all $x \in \mathbb{R}$ gives $q_r^m = (1 - 2^{-(r+1)})^m \le \exp(-m \cdot 2^{-(r+1)})$. $\square$

### Step 3: Uniform Bound on $n M_a(n) / 2^n$

Divide (1) by $2^n$ and split the sum at $h := \lfloor n / 2 \rfloor$:
$$\frac{M_a(n)}{2^n} = 2^{-n} + \sum_{r=1}^{h} 2^{-r} p_r(n - r) + \sum_{r=h+1}^{n} 2^{-r} p_r(n - r).$$

1. **Tail sum ($r > h$):** Since $p_r(n - r) \le 1$,
   $$\sum_{r=h+1}^{n} 2^{-r} p_r(n - r) \le \sum_{r=h+1}^{\infty} 2^{-r} = 2^{-h}.$$
2. **Main sum ($1 \le r \le h$):** For $1 \le r \le h \le n/2$, we have $n - r \ge n/2$, so $(n - r) 2^{-(r+1)} \ge n \cdot 2^{-(r+2)}$. Set $x_r := n \cdot 2^{-(r+2)} > 0$. Then $2^{-r} = \frac{4 x_r}{n}$, and applying (2) yields
   $$n \sum_{r=1}^{h} 2^{-r} p_r(n - r) \le n \sum_{r=1}^{h} \frac{4 x_r}{n} \cdot 2 e^{-x_r} = 8 \sum_{r=1}^{h} x_r e^{-x_r}.$$
   Every $x_r$ belongs to the bi-infinite geometric set $A = \{n \cdot 2^k : k \in \mathbb{Z}\}$, with distinct $r$ giving distinct elements of $A$. Partition $A = A_- \sqcup A_+$ with $A_- = \{u \in A : u \le 1\}$ and $A_+ = \{u \in A : u > 1\}$.
   - Let $u_0 = \max A_- \in (\frac{1}{2}, 1]$. Since $A_- = \{u_0 2^{-j} : j \ge 0\}$ and $e^{-u} \le 1$ for $u > 0$,
     $$\sum_{u \in A_-} u e^{-u} \le \sum_{j=0}^{\infty} u_0 2^{-j} = 2 u_0 \le 2.$$
   - Let $u_1 = \min A_+ = 2 u_0 \in (1, 2]$. Since $A_+ = \{u_1 2^j : j \ge 0\}$ and $e^u = \sum_{\ell=0}^{\infty} \frac{u^\ell}{\ell!} > \frac{u^2}{2}$ (hence $u e^{-u} < \frac{2}{u}$) for all $u > 0$,
     $$\sum_{u \in A_+} u e^{-u} < \sum_{j=0}^{\infty} \frac{2}{u_1 2^j} = \frac{4}{u_1} < 4.$$
   Combining both parts gives $\sum_{r=1}^{h} x_r e^{-x_r} < 2 + 4 = 6$, and thus (including the empty sum when $n = 1, h = 0$)
   $$n \sum_{r=1}^{h} 2^{-r} p_r(n - r) < 48.$$
3. **Small-$n$ terms:** For all $n \ge 1$, $2^n \ge 2n$ (base $n=1$: $2 \ge 2$; step: $2^{n+1} \ge 4n \ge 2(n+1)$), so $n / 2^n \le \frac{1}{2}$. Also $n / 2^{\lfloor n/2 \rfloor} \le \frac{3}{2}$ for all $n \ge 1$ (check $n = 1, 2, 3, 4, 5$: $1, 1, \frac{3}{2}, 1, \frac{5}{4}$; for $n \ge 6$, $n \le 2(n-2)$ gives $\frac{n}{2^{\lfloor n/2 \rfloor}} = \frac{n}{2(n-2)} \cdot \frac{n-2}{2^{\lfloor (n-2)/2 \rfloor}} \le \frac{n-2}{2^{\lfloor (n-2)/2 \rfloor}}$, so by induction it stays $\le \frac{5}{4}$). Thus $\frac{n}{2^n} + \frac{n}{2^{\lfloor n/2 \rfloor}} \le \frac{1}{2} + \frac{3}{2} = 2$.

Adding (1)–(3) yields, for **every** integer $n \ge 1$,
$$\frac{n M(n)}{2^n} \le \frac{n M_a(n)}{2^n} < 2 + 48 = 50.$$

### Step 4: Average-Case $O(n)$ Running Time

Phase I takes at most $C_1 n$ time on every word $w \in \{0, 1\}^n$. Phase II invokes a worst-case $O(n^2)$ membership test (taking at most $C_2 n^2$ time) solely on the $M(n)$ surviving words. Therefore, the average running time over all $2^n$ binary words of length $n$ ($n \ge 1$) satisfies
$$T_{\mathrm{avg}}(n) \le C_1 n + \frac{M(n)}{2^n} \cdot C_2 n^2 = C_1 n + C_2 n \cdot \frac{n M(n)}{2^n} < (C_1 + 50 C_2) n = O(n).$$
For $n = 0$ (empty word), `MemberPN` terminates in $O(1)$ time. This proves the conjecture unconditionally. $\square$

## Non-Claims & Remarks

- **Model scope:** As stated in `arXiv:1404.2824v1` (L591, L595, L616) and `arXiv:2003.03222v2` (L764, L772, L854), Phase I is $O(n)$ and Phase II is $O(n^2)$ in the standard unit-cost word-RAM model (where block lengths $s_i, t_i \in [0, n]$ fit in $O(1)$ machine words). Worst-case running time of `MemberPN` remains $O(n^2)$.
- **Exact Table (b) typo in `1404.2824v1`:** In Table `tab:ratios`(b) (`L605`), the entry `1.106` at $n = 16$ is a typographical error for `2.106`; this does not affect the proof (which bounds Test (a) directly).
- **Exact arithmetic verification:** `verify.py` verifies Step 1 (brute-force $\{0,1\}^n$ for $n=1..14$, soundness, Tables (a)/(b)), Step 2 (exact integer induction inequalities for $r=1..20, m=0..40$), and Step 3 ($n M_a(n) < 50 \cdot 2^n$ for $n=1..200$, and Table (a) exact ratios for $n=10,12,\dots,24$), using zero floating-point arithmetic.
