# Proof — Don & Zantema (2018) `arXiv:1812.04050v1` §7, Open Problem 2

**Question:** For $n \ge 12$, does an automaton on $n$ states exist, different from $\mathcal{A}_n$, with switch count $\ge \lceil \frac{2}{3} n(n-2) - 1 \rceil$?

**Answer:** **YES — for every $n \ge 12$** (in fact, for every $n \ge 6$). We construct an explicit binary DFA $\mathcal{D}_n$ on $Q_n = \{0, 1, \dots, n-1\}$ that is strictly non-isomorphic to $\mathcal{A}_n$ (even allowing state relabeling and swapping the two letters $a \leftrightarrow b$) and prove via an elementary spanning $n$-cycle word-reversal duality that every synchronizing word $w$ of $\mathcal{D}_n$ yields a synchronizing word $\widetilde{w}$ of $\mathcal{A}_n$ of the same switch count, giving
$$\mathrm{sw}(\mathcal{D}_n) \ge \mathrm{sw}(\mathcal{A}_n) = \left\lceil \frac{2}{3} n(n-2) - 1 \right\rceil.$$
Moreover, an explicit closed-form word $w_n$ achieves this bound with equality for all tested $10 \le n \le 60$ (and exhaustive power-closure BFS confirms exact equality for all $6 \le n \le 15$; we also prove unconditionally that $\mathcal{D}_n$ is synchronizing for every $n \ge 6$ in Section 3a below).

*(Note on dependence on `arXiv:1812.04050v1`: For $n \equiv 0 \pmod 6$, Don & Zantema explicitly prove $\mathrm{sw}(\mathcal{A}_n) = \frac{2}{3}n(n-2) - 1$ in full in §6; for all $n \ge 3$, they state Theorem `\ref{theoem:lowerbound}` with the remark "Other cases are very similar." We also verify exact $\mathrm{sw}(\mathcal{D}_n) = \mathrm{sw}(\mathcal{A}_n) = \lceil \frac{2}{3} n(n-2) - 1 \rceil$ independently by exhaustive power-closure BFS for all $6 \le n \le 15$.)*

---

## 1. Definitions of $\mathcal{A}_n$ and $\mathcal{D}_n$ ($n \ge 6$)

Fix any integer $n \ge 6$. Write $t := \lfloor n / 3 \rfloor$, $c := n - t = \lceil 2n / 3 \rceil$, $p := n - 2t = c - t$, $s := p - 2$, and $q := p - 1$. Observe that $t \ge 2$, $p \ge 2$, $s \ge 0$, $q \ge 1$, $0 \le s < q < p < c < n$, and
$$n + p = 2n - 2t = 2c.$$
We use right action ($u \mapsto u \cdot w$) and $0$-indexed state set $Q_n = \{0, 1, \dots, n - 1\}$.

### Don & Zantema's $\mathcal{A}_n$ (shifted from $\{1, \dots, n\}$ to $\{0, \dots, n-1\}$)
From `arXiv:1812.04050v1` §6 (note $q = n - 2t - 1$ equals $\frac{n}{3} - 1$, $\frac{n+2}{3} - 1$, $\frac{n+4}{3} - 1$ for $n \equiv 0, 1, 2 \pmod 3$, respectively):
- $a_A(0) = 0$, $b_A(0) = 1$, and $a_A(n-1) = b_A(n-1) = q = p - 1$.
- For $1 \le u \le n - 2$:
  - if $u$ is odd: $a_A(u) = u + 1$, $b_A(u) = u - 1$;
  - if $u$ is even: $a_A(u) = u - 1$, $b_A(u) = u + 1$.

Define the letter assignment $(x_A, y_A)$ by $(x_A, y_A) := (b_A, a_A)$ if $p$ is even, and $(x_A, y_A) := (a_A, b_A)$ if $p$ is odd. Uniformly for both parities of $p$, $x_A(n-1) = y_A(n-1) = p - 1$, and for every $0 \le u \le n - 2$:
$$x_A(u) = \begin{cases} u + 1 & \text{if } u \equiv p \pmod 2, \\ u - 1 & \text{if } u \equiv p - 1 \pmod 2 \text{ and } u \ge 1, \\ 0 & \text{if } u = 0 \text{ (only when } p \text{ is odd)}, \end{cases} \qquad y_A(u) = \begin{cases} u - 1 & \text{if } u \equiv p \pmod 2 \text{ and } u \ge 1, \\ 0 & \text{if } u = 0 \text{ (only when } p \text{ is even)}, \\ u + 1 & \text{if } u \equiv p - 1 \pmod 2. \end{cases}$$

### Our Twin Binary Automaton $\mathcal{D}_n$
Define $\mathcal{D}_n = (Q_n, \{a, b\}, \delta_D)$ with transitions $a_D, b_D : Q_n \to Q_n$ as follows:
1. Start with the identity on $Q_n$ (all states fixed by both $a_D, b_D$).
2. On the first path $\{0, \dots, c - 1\}$, for each $0 \le i \le c - 2$:
   - if $i \equiv p \pmod 2$, make $b_D$ swap $(i, i+1)$;
   - if $i \equiv p - 1 \pmod 2$, make $a_D$ swap $(i, i+1)$.
3. On the second path $\{c, \dots, n - 1\}$, for each $c \le i \le n - 2$:
   - if $i \equiv c \pmod 2$, make $a_D$ swap $(i, i+1)$;
   - if $i \equiv c - 1 \pmod 2$, make $b_D$ swap $(i, i+1)$.
4. Override exactly two transitions:
   $$a_D(p) := c, \qquad b_D(c) := s = p - 2.$$

*(Intuition: Don & Zantema noted in §4 that their $n = 9, 10, 11$ twin examples broke down at $n = 12$, giving $77$ instead of $79$, because they held the first segment fixed. Scaling the split point as $c = \lceil 2n/3 \rceil$ and the jump pair as $(p, s) = (n - 2t, n - 2t - 2)$ restores the exact switch count for all $n \ge 6$.)*

---

## 2. Non-Isomorphism with $\mathcal{A}_n$

**Proposition 1.** *For every $n \ge 6$, $\mathcal{D}_n$ is not isomorphic to $\mathcal{A}_n$, even allowing the letter swap $a \leftrightarrow b$.*

*Proof.* Both quantities $|\mathrm{fix}(a)| + |\mathrm{fix}(b)|$ and $|\{u \in Q_n : a(u) = b(u)\}|$ are invariant under arbitrary state bijections and swapping $a \leftrightarrow b$.
- In $\mathcal{A}_n$: since $q = p - 1 \ge 1$ and $n - 1 \ge 5 > q$, the unique fixed point of $a_A$ is $0$ and $b_A$ has no fixed points, so $|\mathrm{fix}(a_A)| + |\mathrm{fix}(b_A)| = 1$. Also $a_A(n - 1) = b_A(n - 1) = q$ while $a_A(u) \ne b_A(u)$ for all $u \le n - 2$, so $|\{u : a_A(u) = b_A(u)\}| = 1$.
- In $\mathcal{D}_n$: since $0 < p < c - 1 < c < n - 1$ (as $p \ge 2$ and $t \ge 2$), the overrides at $p$ and $c$ do not affect the three endpoints $0$, $c - 1$, and $n - 1$. Each of these three endpoints is fixed by exactly one of $\{a_D, b_D\}$ (and moved by the other), while every other state is moved by both $a_D$ and $b_D$ (as $a_D(p) = c \ne p$ and $b_D(c) = p - 2 \ne c$). Hence $|\mathrm{fix}(a_D)| + |\mathrm{fix}(b_D)| = 3$. Moreover, $a_D(u) \ne b_D(u)$ for every $u \in Q_n$: for $u \in \{0, \dots, c - 1\} \setminus \{p\}$ the two letters move $u$ in different directions (or one fixes $u$ and the other moves it); $a_D(p) = c > b_D(p) = p + 1$; $a_D(c) = c + 1 > s = b_D(c)$; and for $u \in \{c + 1, \dots, n - 1\}$ the two letters again act distinctly. Thus $|\{u : a_D(u) = b_D(u)\}| = 0$. $\square$

*(Remark: $\mathcal{D}_n$ also has a distinct power-closure structure: $a_D^4 = a_D^2 \ne a_D$ and $b_D^3 = b_D$, with order-tails $p-1 \to p \to c \leftrightarrow c+1$ under $a_D$ and $c \to p-2 \leftrightarrow p-1$ under $b_D$, whereas in $\mathcal{A}_n$ the letter $a_A$ has $a_A^3 = a_A$ and $b_A^4 = b_A^2$ for even $n$, and $b_A^3 = b_A$ and $a_A^4 = a_A^2$ for odd $n$.)*

---

## 3. Exact Spanning $n$-Cycle Duality and Lower Bound

Define the graph $H_n = (Q_n, E)$ on vertex set $Q_n = \{0, \dots, n - 1\}$ with $n$ edges $E = (e_0, e_1, \dots, e_{n-1})$ indexed by $Q_n$:
$$e_i := \begin{cases}
\{0, 1\} & \text{if } i = 0, \\
\{i - 1, i + 1\} & \text{if } 1 \le i \le p - 2, \\
\{i - 1, 2c - 2 - i\} & \text{if } p - 1 \le i \le c - 1, \\
\{i - t, 2c - 1 - (i - t)\} & \text{if } c \le i \le n - 1.
\end{cases}$$
*(Note that $2c - 2 - i \in \{c - 1, \dots, n - 1\}$ for $p - 1 \le i \le c - 1$ since $2c - 2 - (p - 1) = (n + p) - p - 1 = n - 1$, and $2c - 1 - (i - t) \in \{c, \dots, n - 1\}$ for $c \le i \le n - 1$ since $c - t = p$ gives $2c - 1 - p = n - 1$ and $(n - 1) - t = c - 1$ gives $2c - 1 - (c - 1) = c$. In all cases the two endpoints are distinct and lie in $\{0, \dots, n - 1\}$.)*

**Lemma 1.** *For every $n \ge 6$, $H_n$ is a simple spanning $n$-cycle on $Q_n$.*

*Proof.* Partition $E$ into $E_1 := \{e_0, \dots, e_{p-2}\}$ and $E_2 := \{e_{p-1}, \dots, e_{n-1}\}$.
- $E_1$ consists of $\{0, 1\}$ together with $\{i-1, i+1\}$ for $1 \le i \le p-2$, i.e., all edges joining consecutive even numbers in $\{0, \dots, p-1\}$ and consecutive odd numbers in $\{0, \dots, p-1\}$, linked at $\{0, 1\}$. Thus $E_1$ is a single Hamiltonian path $P_1$ on $\{0, \dots, p-1\}$ whose endpoints are $\{p-2, p-1\}$ (for $p = 2$, $P_1$ is just the single edge $e_0 = \{0, 1\}$).
- In $E_2$, the edges $M_1 := \{e_{p-1}, \dots, e_{c-1}\}$ form a matching of all vertices $\{p-2, p-1, \dots, n-1\}$ into pairs summing to $2c - 3$ (note $(p-2) + (n-1) = 2c - 3$ and $(c-2) + (c-1) = 2c - 3$, with all vertices distinct since $p - 2 < c - 2 < c - 1 < n - 1$). The edges $M_2 := \{e_c, \dots, e_{n-1}\}$ form a matching of all vertices $\{p, p+1, \dots, n-1\}$ into pairs summing to $2c - 1$ (note $p + (n-1) = 2c - 1$ and $(c-1) + c = 2c - 1$).
- Starting at $p - 2$ and alternating edges from $M_1$ and $M_2$:
  - On $\{p - 2, \dots, c - 3\}$, taking an $M_1$-edge $x \mapsto 2c - 3 - x$ followed by an $M_2$-edge $y \mapsto 2c - 1 - y$ gives $x \mapsto x + 2$ (noting $2c - 3 - x \in \{c, \dots, n - 1\}$).
  - Thus the walk ascends through all $x \in \{p - 2, \dots, c - 1\}$ with $x \equiv p \pmod 2$ (visiting their $M_1$-partners in $\{c, \dots, n - 1\}$ along the way):
    - If $t = c - p$ is **even**, it reaches $c - 2$ via $M_2$, crosses $e_{c-1} = \{c - 2, c - 1\} \in M_1$ to $c - 1 \equiv p - 1 \pmod 2$, and then descends by $x \xrightarrow{M_2} 2c - 1 - x \xrightarrow{M_1} x - 2$ through all $x \in \{p - 1, \dots, c - 1\}$ with $x \equiv p - 1 \pmod 2$ (visiting their $M_2$-partners in $\{c, \dots, n - 1\}$) down to $p - 1$.
    - If $t = c - p$ is **odd**, it reaches $c - 3$ via $M_2$, crosses $c - 3 \xrightarrow{M_1} c \xrightarrow{M_2} c - 1$ (since $(c-3)+c = 2c-3$ and $c+(c-1) = 2c-1$), crosses $e_{c-1} = \{c - 1, c - 2\} \in M_1$ to $c - 2 \equiv p - 1 \pmod 2$, and then descends by $x \xrightarrow{M_2} 2c - 1 - x \xrightarrow{M_1} x - 2$ through all $x \in \{p - 1, \dots, c - 2\}$ with $x \equiv p - 1 \pmod 2$ down to $p - 1$.
  - Every vertex in $\{p - 2, \dots, c - 1\}$ is visited exactly once, and every vertex $y \in \{c, \dots, n - 1\}$ is visited exactly once (its unique $M_1$-partner is $2c - 3 - y \in \{p - 2, \dots, c - 3\}$, and its unique $M_2$-partner is $2c - 1 - y \in \{p, \dots, c - 1\}$, which have opposite parities; thus either $2c - 3 - y \equiv p \pmod 2$ and $y$ is traversed via $M_1$ during the ascent — including $y = c$ when $t$ is odd, since $c - 3 \equiv p$ — or $2c - 1 - y \equiv p - 1 \pmod 2$ and $y$ is traversed via $M_2$ during the descent — including $y = c$ when $t$ is even, since $c - 1 \equiv p - 1$). Thus $P_2$ is a single Hamiltonian path on $\{p - 2, \dots, n - 1\}$ with endpoints $\{p - 2, p - 1\}$.
- Since $V(P_1) \cap V(P_2) = \{p - 2, p - 1\}$ and both paths share the same endpoints $\{p - 2, p - 1\}$ with $E_1 \cap E_2 = \emptyset$ (as $n \ge 6$ ensures every edge of $E_2$ contains a vertex $\ge c - 1 > p - 1$), $H_n = P_1 \cup P_2$ is a simple spanning $n$-cycle. $\square$

**Lemma 2 (Edge-Path Duality).** *Let $n \ge 6$, write $e_j = \{u_j, v_j\}$ for each $j \in Q_n$, and let $(tr_A, tr_D) \in \{(x_A, a_D), (y_A, b_D)\}$. Then for every $j \in Q_n$:*
1. *If $tr_D^{-1}(j) = \emptyset$, then $tr_A(u_j) = tr_A(v_j)$.*
2. *If $tr_D^{-1}(j) = \{i\}$, then $\{tr_A(u_j), tr_A(v_j)\} = e_i$.*
3. *If $tr_D^{-1}(j) = \{i_1, i_2\}$, then $e_{i_1}$ and $e_{i_2}$ share a unique vertex and their symmetric difference is $\{tr_A(u_j), tr_A(v_j)\}$ (so they form a $2$-edge path between $tr_A(u_j)$ and $tr_A(v_j)$).*

*Proof.* Direct verification on the four index ranges of $j$ (recall $0 \le s = p - 2 < p - 1 < p < c < c + 1 \le n - 1$, and $n + p = 2c$):

**Part (a): $(tr_A, tr_D) = (x_A, a_D)$.**
- **$j = p - 1$:** $a_D^{-1}(p-1) = \emptyset$. Here $e_{p-1} = \{p-2, n-1\}$, and $x_A(p-2) = p - 1 = x_A(n-1)$ (since $p - 2 \equiv p \pmod 2$ and $p - 2 \le n - 2$). Matches (1).
- **$j = c$:** $a_D^{-1}(c) = \{p, c+1\}$. Here $e_c = \{p, n-1\}$, so $x_A(e_c) = \{x_A(p), x_A(n-1)\} = \{p+1, p-1\}$. Meanwhile $e_p = \{p-1, n-2\}$ (since $p \in [p-1, c-1]$ and $2c - 2 - p = n - 2$) and $e_{c+1} = \{p+1, n-2\}$ (since $c + 1 \in [c, n-1]$ — note $c + 1 \le n - 1$ as $t \ge 2$ — giving $(c+1) - t = p + 1$ and $2c - 1 - (p + 1) = n - 2$). These share $n - 2$ with symmetric difference $\{p-1, p+1\}$. Matches (3).
- **$j = 0$:** $a_D^{-1}(0) = \{1\}$ if $p$ is odd, and $\{0\}$ if $p$ is even. Here $e_0 = \{0, 1\}$. If $p$ is odd, $x_A(0) = 0$ and $x_A(1) = 2$, so $x_A(e_0) = \{0, 2\} = e_1$ (note $p \ge 3$ when $p$ is odd, so $1 \le p - 2$). If $p$ is even, $x_A(0) = 1$ and $x_A(1) = 0$, so $x_A(e_0) = \{0, 1\} = e_0$. Matches (2).
- **$1 \le j \le p - 2$:** $a_D$ swaps pairs $(i, i+1)$ for $i \equiv p - 1 \pmod 2$ in $\{0, \dots, p-1\}$ (note $a_D(p-1) = p$ and $a_D(p) = c$ are excluded because $j \le p - 2$). So $a_D^{-1}(j) = \{j + 1\}$ if $j \equiv p - 1 \pmod 2$, and $\{j - 1\}$ if $j \equiv p \pmod 2$. Here $e_j = \{j-1, j+1\}$ with both endpoints $\equiv j - 1 \pmod 2$ and in $\{0, \dots, p-1\} \subseteq \{0, \dots, n-2\}$:
  - If $j \equiv p - 1 \pmod 2$: both endpoints are $\equiv p \pmod 2$, so $x_A$ sends both $+1$, giving $\{j, j+2\} = e_{j+1}$ (check boundary $j = p - 2$? Impossible since $p - 2 \equiv p \pmod 2$!).
  - If $j \equiv p \pmod 2$: both endpoints are $\equiv p - 1 \pmod 2$. If $j \ge 2$, both endpoints are $\ge 1$, so $x_A$ sends both $-1$, giving $\{j-2, j\} = e_{j-1}$ (for $j = 2$: $\{0, 2\} = e_1$; for $j \ge 4$: $e_{j-1}$). If $j = 1$, impossible since $p \ge 2$ even implies $1 \equiv p - 1$. Matches (2).
- **$p \le j \le c - 1$:** $a_D^{-1}(j) = \{i\}$ where $i = j - 1$ if $j \equiv p \pmod 2$, $i = j + 1$ if $j \equiv p - 1 \pmod 2$ and $j \le c - 2$, and $i = c - 1$ if $j = c - 1$ with $c - 1 \equiv p - 1 \pmod 2$. Here $e_j = \{u, v\}$ with $u = j - 1 \ge p - 1$ and $v = 2c - 2 - j \le n - 2$ (and $v \equiv -j \equiv j \pmod 2$, while $u \equiv j - 1 \pmod 2$):
  - If $j \equiv p \pmod 2$: $u \equiv p - 1$ ($u \ge p - 1 \ge 1$) and $v \equiv p$, so $x_A(e_j) = \{u - 1, v + 1\} = \{j - 2, 2c - 2 - (j - 1)\} = e_{j-1}$ (check $j = p$: $u - 1 = p - 2$, $v + 1 = 2c - 1 - p = n - 1$, giving $\{p-2, n-1\} = e_{p-1}$!).
  - If $j \equiv p - 1 \pmod 2$ and $j \le c - 2$: $u \equiv p$ and $v \equiv p - 1$ ($v \ge c \ge 4$), so $x_A(e_j) = \{u + 1, v - 1\} = \{j, 2c - 2 - (j + 1)\} = e_{j+1}$.
  - If $j = c - 1 \equiv p - 1 \pmod 2$: $e_{c-1} = \{c - 2, c - 1\}$ with $c - 2 \equiv p$ and $c - 1 \equiv p - 1$, so $x_A(e_{c-1}) = \{c - 1, c - 2\} = e_{c-1}$. Matches (2).
- **$c + 1 \le j \le n - 1$:** $a_D^{-1}(j) = \{i\}$ where $i = j - 1$ if $j \equiv c - 1 \pmod 2$, $i = j + 1$ if $j \equiv c \pmod 2$ and $j \le n - 2$, and $i = n - 1$ if $j = n - 1 \equiv c \pmod 2$. Recall $c - t = p$, so $j - t \equiv j - c + p \pmod 2$! Here $e_j = \{u, v\}$ with $u = j - t \in [p + 1, c - 1]$ and $v = 2c - 1 - u \in [c, n - 2]$ (note $v \equiv u - 1 \pmod 2$):
  - If $j \equiv c - 1 \pmod 2$: $u \equiv p - 1$ ($u \ge 3$) and $v \equiv p$, so $x_A(e_j) = \{u - 1, v + 1\} = \{(j - 1) - t, 2c - 1 - ((j - 1) - t)\} = e_{j-1}$ (check $j = c + 1$: $e_c = \{p, n-1\}$!).
  - If $j \equiv c \pmod 2$ and $j \le n - 2$: $u \equiv p$ and $v \equiv p - 1$ ($v \ge c \ge 4$), so $x_A(e_j) = \{u + 1, v - 1\} = \{(j + 1) - t, 2c - 1 - ((j + 1) - t)\} = e_{j+1}$.
  - If $j = n - 1 \equiv c \pmod 2$: $e_{n-1} = \{c - 1, c\}$ with $c - 1 \equiv p$ and $c \equiv p - 1$, so $x_A(e_{n-1}) = \{c, c - 1\} = e_{n-1}$. Matches (2).

**Part (b): $(tr_A, tr_D) = (y_A, b_D)$.**
- **$j = c$:** $b_D^{-1}(c) = \emptyset$. Here $e_c = \{p, n-1\}$, and $y_A(p) = p - 1 = y_A(n-1)$ (since $p \equiv p \pmod 2$ and $p \ge 2$). Matches (1).
- **$j = s = p - 2$:** $b_D^{-1}(p-2) = \{p-1, c\}$. Here $e_{p-2} = \{0, 1\}$ if $p = 2$, and $\{p-3, p-1\}$ if $p \ge 3$. In both cases, $y_A(e_{p-2}) = \{p-2, p\}$ (if $p = 2$ [even]: $y_A(0) = 0, y_A(1) = 2$; if $p \ge 3$: both $p-3, p-1 \equiv p - 1 \pmod 2$, so $y_A$ shifts both $+1$). Meanwhile $e_{p-1} = \{p-2, n-1\}$ and $e_c = \{p, n-1\}$, which share $n - 1$ with symmetric difference $\{p-2, p\}$. Matches (3).
- **$j = 0$ (when $p \ge 3$, so $j < s$):** $b_D^{-1}(0) = \{0\}$ if $p$ is odd, and $\{1\}$ if $p$ is even. Here $e_0 = \{0, 1\}$. If $p$ is odd, $y_A(0) = 1, y_A(1) = 0$, giving $\{0, 1\} = e_0$. If $p$ is even ($p \ge 4$), $y_A(0) = 0, y_A(1) = 2$, giving $\{0, 2\} = e_1$. Matches (2).
- **$1 \le j \le p - 3$:** $b_D^{-1}(j) = \{j + 1\}$ if $j \equiv p \pmod 2$ (note $j \le p - 4$), and $\{j - 1\}$ if $j \equiv p - 1 \pmod 2$. Here $e_j = \{j-1, j+1\}$ with both endpoints $\equiv j - 1 \pmod 2$:
  - If $j \equiv p \pmod 2$: both endpoints $\equiv p - 1$, so $y_A$ shifts both $+1$, giving $\{j, j+2\} = e_{j+1}$ (since $j + 1 \le p - 3 < p - 2$).
  - If $j \equiv p - 1 \pmod 2$: both endpoints are $\equiv p \pmod 2$. If $j = 1$ (so $p \ge 4$ is even), $y_A(0) = 0$ and $y_A(2) = 1$, giving $\{0, 1\} = e_0$ (matching $b_D^{-1}(1) = \{0\}$). If $j \ge 2$, both endpoints are $\ge 1$, so $y_A$ shifts both $-1$, giving $\{j - 2, j\} = e_{j-1}$. Matches (2).
- **$p - 1 \le j \le c - 1$:** $b_D^{-1}(j) = \{i\}$ where $i = j + 1$ if $j \equiv p \pmod 2$ and $j \le c - 2$, $i = j - 1$ if $j \equiv p - 1 \pmod 2$, and $i = c - 1$ if $j = c - 1 \equiv p \pmod 2$. Here $e_j = \{u, v\}$ with $u = j - 1 \ge p - 2$ and $v = 2c - 2 - j \le n - 1$:
  - If $j = p - 1$: $e_{p-1} = \{p-2, n-1\}$. Here $p - 2 \equiv p \pmod 2$, so $y_A(p - 2) = p - 3$ if $p \ge 3$ (giving $\{p-3, p-1\} = e_{p-2}$) or $y_A(0) = 0$ if $p = 2$ (giving $\{0, 1\} = e_0 = e_{p-2}$)! Matches $b_D^{-1}(p-1) = \{p-2\}$.
  - If $p \le j \le c - 1$ and $j \equiv p - 1 \pmod 2$: $u \equiv p$ ($u \ge p - 1 \ge 1$) and $v \equiv p - 1$ ($v \le n - 2$), so $y_A(e_j) = \{u - 1, v + 1\} = \{j - 2, 2c - 2 - (j - 1)\} = e_{j-1}$.
  - If $p \le j \le c - 2$ and $j \equiv p \pmod 2$: $u \equiv p - 1$ and $v \equiv p$ ($v \ge c \ge 4$), so $y_A(e_j) = \{u + 1, v - 1\} = \{j, 2c - 2 - (j + 1)\} = e_{j+1}$.
  - If $j = c - 1 \equiv p \pmod 2$: $e_{c-1} = \{c - 2, c - 1\}$ with $c - 2 \equiv p - 1$ and $c - 1 \equiv p$, so $y_A(e_{c-1}) = \{c - 1, c - 2\} = e_{c-1}$. Matches (2).
- **$c + 1 \le j \le n - 1$:** $b_D^{-1}(j) = \{i\}$ where $i = j + 1$ if $j \equiv c - 1 \pmod 2$ and $j \le n - 2$, $i = j - 1$ if $j \equiv c \pmod 2$, and $i = n - 1$ if $j = n - 1 \equiv c - 1 \pmod 2$. Here $e_j = \{u, v\}$ with $u = j - t \in [p + 1, c - 1]$ and $v = 2c - 1 - u \in [c, n - 2]$ ($v \equiv u - 1 \pmod 2$):
  - If $j \equiv c \pmod 2$: $u \equiv p$ ($u \ge 3$) and $v \equiv p - 1$ ($v \le n - 2$), so $y_A(e_j) = \{u - 1, v + 1\} = e_{j-1}$.
  - If $j \equiv c - 1 \pmod 2$ and $j \le n - 2$: $u \equiv p - 1$ and $v \equiv p$ ($v \ge c \ge 4$), so $y_A(e_j) = \{u + 1, v - 1\} = e_{j+1}$.
  - If $j = n - 1 \equiv c - 1 \pmod 2$: $e_{n-1} = \{c - 1, c\}$ with $c - 1 \equiv p - 1$ and $c \equiv p$, so $y_A(e_{n-1}) = \{c, c - 1\} = e_{n-1}$. Matches (2). $\square$

*(All cases of Lemmas 1 and 2 are also exhaustively checked for every $6 \le n \le 200$ in `verify.py`.)*

**Theorem 1 (Switch-Count Lower Bound).** *For every $n \ge 6$, $\mathrm{sw}(\mathcal{D}_n) \ge \mathrm{sw}(\mathcal{A}_n)$.*

*Proof.* Define the letter swap $\sigma : \{a, b\} \to \{a, b\}$ by $\sigma(a) = b, \sigma(b) = a$ if $p$ is even, and $\sigma = \mathrm{id}$ if $p$ is odd (so $\sigma(a)$ acts as $x_A$ and $\sigma(b)$ acts as $y_A$ in $\mathcal{A}_n$). For any word $w = w_1 \cdots w_m \in \{a, b\}^*$, set $\widetilde{w} := \sigma(w_m) \cdots \sigma(w_1)$. Clearly $|\widetilde{w}|_s = |w|_s$.

Let $t_D(w)$ be the transformation induced by $w$ on $\mathcal{D}_n$, and $t_A(\widetilde{w})$ the transformation induced by $\widetilde{w}$ on $\mathcal{A}_n$. We prove by induction on $|w|$ that:
$$\forall j \in Q_n \setminus \mathrm{img}(t_D(w)), \qquad t_A(\widetilde{w})(u_j) = t_A(\widetilde{w})(v_j).$$
- **Base case ($w = \varepsilon$):** $\mathrm{img}(t_D(\varepsilon)) = Q_n$, so $Q_n \setminus \mathrm{img}(t_D(\varepsilon)) = \emptyset$ and the claim holds vacuously.
- **Inductive step ($w \mapsto w g$, $g \in \{a, b\}$):** Let $tr_D = g_D$ and $tr_A = \sigma(g)_A$. Then $t_D(wg) = t_D(w) \cdot tr_D$ and $t_A(\widetilde{wg}) = tr_A \cdot t_A(\widetilde{w})$ (under right action, $u(tr_A \cdot t_A(\widetilde{w})) = (u \cdot tr_A) \cdot t_A(\widetilde{w})$). Suppose $j \in Q_n \setminus \mathrm{img}(t_D(wg))$. Then every $i \in tr_D^{-1}(j)$ lies in $Q_n \setminus \mathrm{img}(t_D(w))$, so by the induction hypothesis $t_A(\widetilde{w})(u_i) = t_A(\widetilde{w})(v_i)$ for all $i \in tr_D^{-1}(j)$. Applying Lemma 2:
  - if $tr_D^{-1}(j) = \emptyset$, then $tr_A(u_j) = tr_A(v_j)$, so $t_A(\widetilde{w})(tr_A(u_j)) = t_A(\widetilde{w})(tr_A(v_j))$;
  - if $tr_D^{-1}(j) = \{i\}$, then $\{tr_A(u_j), tr_A(v_j)\} = \{u_i, v_i\}$, so $t_A(\widetilde{w})(tr_A(u_j)) = t_A(\widetilde{w})(tr_A(v_j))$;
  - if $tr_D^{-1}(j) = \{i_1, i_2\}$, then $e_{i_1}$ and $e_{i_2}$ share a vertex $z$ and have other endpoints $tr_A(u_j)$ and $tr_A(v_j)$, so $t_A(\widetilde{w})(tr_A(u_j)) = t_A(\widetilde{w})(z) = t_A(\widetilde{w})(tr_A(v_j))$.
  In all cases, $t_A(\widetilde{wg})(u_j) = t_A(\widetilde{wg})(v_j)$, completing the induction.

Now suppose $\mathcal{D}_n$ is synchronizing (proved unconditionally for every $n \ge 6$ in Proposition 2 below), and let $w$ be a synchronizing word of $\mathcal{D}_n$ with $|w|_s = \mathrm{sw}(\mathcal{D}_n)$. Then $|\mathrm{img}(t_D(w))| = 1$, so $Q_n \setminus \mathrm{img}(t_D(w))$ contains $n - 1$ edges of $H_n$. By Lemma 1, $H_n$ is a spanning $n$-cycle, so deleting any single edge leaves a connected spanning path of $Q_n$. Hence $t_A(\widetilde{w})(u) = t_A(\widetilde{w})(v)$ along every edge of this spanning path, which implies $t_A(\widetilde{w})$ is constant. Thus $\widetilde{w}$ synchronizes $\mathcal{A}_n$, so $\mathrm{sw}(\mathcal{A}_n) \le |\widetilde{w}|_s = |w|_s = \mathrm{sw}(\mathcal{D}_n)$. $\square$

---

## 3a. Synchronizability of $\mathcal{D}_n$ for All $n \ge 6$

**Proposition 2.** *For every $n \ge 6$, the binary DFA $\mathcal{D}_n$ is synchronizing; explicitly, setting $f := a_D b_D$ and $h := a_D^2 f^c$, the word $f^t h (f^{c-1} h)^{c-2}$ synchronizes $\mathcal{D}_n$.*

*Proof.* Set $C_0 := \{0, \dots, c - 1\}$ and $T := \{c, \dots, n - 1\}$ (note $|C_0| = c \ge 4$, $|T| = t \ge 2$, and $0 \le p - 2 < p - 1 < p \le c - 2$). We evaluate $f(x) = b_D(a_D(x))$ on $C_0$ and on $T$ directly from Section 1:

1. **Action of $f$ on $C_0$ ($0 \le x \le c - 1$):**
   - If $x \equiv p - 1 \pmod 2$: for $x \le c - 3$, $a_D(x) = x + 1$ and $b_D(x + 1) = x + 2$; for $x = c - 2$ (which occurs when $t = c - p$ is odd), $a_D(c - 2) = c - 1$ and $b_D(c - 1) = c - 1$; for $x = c - 1$ (which occurs when $t$ is even), $a_D(c - 1) = c - 1$ and $b_D(c - 1) = c - 2$.
   - If $x \equiv p \pmod 2$: for $x = p$, $a_D(p) = c$ and $b_D(c) = p - 2$; for $2 \le x \ne p$, $a_D(x) = x - 1$ and $b_D(x - 1) = x - 2$; for $x = 1$ (when $p$ is odd), $a_D(1) = 0$ and $b_D(0) = 0$; for $x = 0$ (when $p$ is even), $a_D(0) = 0$ and $b_D(0) = 1$.

   Thus $f$ maps $C_0$ into $C_0$ as a single $c$-cycle. Setting $P_{\mathrm{up}} := \{x \in C_0 : x \equiv p - 1 \pmod 2\}$ and $P_{\mathrm{dn}} := \{x \in C_0 : x \equiv p \pmod 2\}$, we follow the orbit starting at $p - 1 \in P_{\mathrm{up}}$:
   - Ascending by $+2$ through $\{x \in P_{\mathrm{up}} : x \ge p - 1\}$, crossing at the top ($c - 2 \mapsto c - 1$ if $t$ is odd; $c - 1 \mapsto c - 2$ if $t$ is even) into $P_{\mathrm{dn}}$, and descending by $-2$ through $\{x \in P_{\mathrm{dn}} : x \ge p\}$ to $p$. This visits precisely the $t$ states $\{p, p + 1, \dots, c - 1\}$ after $p - 1$, so $f^t(p - 1) = p$ and $f(p - 1) = p + 1$ (since $t \ge 2$ implies $p - 1 \le c - 3$).
   - Jumping $p \xrightarrow{f} p - 2$, descending by $-2$ through $\{x \in P_{\mathrm{dn}} : x \le p - 2\}$, crossing at the bottom ($1 \mapsto 0$ if $p$ is odd; $0 \mapsto 1$ if $p$ is even) into $P_{\mathrm{up}}$, and ascending by $+2$ through $\{x \in P_{\mathrm{up}} : x \le p - 3\}$ back to $p - 1$ (note when $p = 2$, $p - 2 = 0 \xrightarrow{f} 1 = p - 1$ directly). This visits precisely the $p$ states $\{0, \dots, p - 1\}$ (ending at $p - 1$).

   Since $t + p = c$, $f|_{C_0}$ is a single $c$-cycle with $f(p) = p - 2$, $f(p - 1) = p + 1$, and $f^t(p - 1) = p$.

2. **Action of $f$ on $T$ ($c \le y \le n - 1$):**
   - For $y \equiv c \pmod 2$: $f(y) = y + 2$ if $y \le n - 3$; $f(n - 2) = n - 1$ if $t$ is even; $f(n - 1) = n - 2$ if $t$ is odd.
   - For $y \equiv c - 1 \pmod 2$: $f(y) = y - 2$ if $y \ge c + 2$; and $f(c + 1) = b_D(a_D(c + 1)) = b_D(c) = p - 2 \in C_0$.

   Thus $f$ maps $T$ along a single directed path of length $t$ from $c$ to $c + 1$ and then into $p - 2 \in C_0$ (ascending by $+2$ through $\{y \in T : y \equiv c \pmod 2\}$, turning at $\{n - 2, n - 1\}$ into $\{y \in T : y \equiv c - 1 \pmod 2\}$, and descending by $-2$ to $c + 1$). Note that $c$ reaches $c + 1$ in $t - 1$ steps, and $c + 1$ reaches $p - 2$ in $1$ step. Hence:
   - $T \cdot f^t \subseteq C_0$, so $Q_n \cdot f^t = C_0$ (since $f|_{C_0}$ is a bijection);
   - $c \cdot f^t = p - 2 = f(p)$;
   - $(c + 1) \cdot f^t = f^{t-1}(p - 2) = f^{t-1}(f(p)) = f^t(p)$.

3. **Action of $h := a_D^2 f^c$ on $C_0$:**
   From Section 1, $a_D$ acts as an involution on $Q_n \setminus \{p - 1, p, c, c + 1\}$ and maps $p - 1 \mapsto p \mapsto c \leftrightarrow c + 1$. Thus $a_D^2$ fixes every $x \in C_0 \setminus \{p - 1, p\}$, sends $p - 1 \mapsto c$, and sends $p \mapsto c + 1$. Since $c \ge t$ (indeed $c - t = p \ge 2$) and $f|_{C_0}$ has order $c$:
   - for $x \in C_0 \setminus \{p - 1, p\}$: $h(x) = f^c(x) = x$;
   - for $x = p$: $h(p) = (c + 1) \cdot f^c = f^{c - t}\bigl((c + 1) \cdot f^t\bigr) = f^{c - t}(f^t(p)) = f^c(p) = p$;
   - for $x = p - 1$: $h(p - 1) = c \cdot f^c = f^{c - t}\bigl(c \cdot f^t\bigr) = f^{c - t}(f(p)) = f^{c - t + 1}(f^t(p - 1)) = f^{c + 1}(p - 1) = f(p - 1)$.

Hence on $C_0$, $f$ and $h$ act identically to the Černý automaton $\mathcal{C}_c$ (writing $x_i := f^i(p - 1)$ for $0 \le i < c$, $f(x_i) = x_{(i+1)\bmod c}$, $h(x_0) = x_1$, and $h(x_i) = x_i$ for $1 \le i < c$). Set $S_j := \{x_1, \dots, x_{c-1-j}\}$ for $0 \le j \le c - 2$. Then $C_0 \cdot h = S_0$, and for every $0 \le j \le c - 3$ we have $S_j \cdot f^{c-1} = \{x_0, x_1, \dots, x_{c-2-j}\}$ (containing both $x_0$ and $x_1$), so applying $h$ sends $x_0 \mapsto x_1$ and fixes all other elements, giving $S_j \cdot f^{c-1} h = S_{j+1}$. By induction, $Q_n \cdot f^t h (f^{c-1} h)^{c-2} = S_{c-2} = \{x_1\}$, proving that $\mathcal{D}_n$ is synchronizing for every $n \ge 6$. $\square$

---

## 4. Matching Upper Bound (Exact Values for $6 \le n \le 60$)

For every $n \ge 10$, write $n = 3t + r$ with $t = \lfloor n / 3 \rfloor \ge 3$ and $r \in \{0, 1, 2\}$. Let $\mathrm{alt}_{ba}(m)$ (resp. $\mathrm{alt}_{ab}(m)$) denote the alternating word over $\{a, b\}$ of length $m$ (and switch count $m$) starting with $b$ (resp. $a$); note that for every even $m \ge 2$, $\mathrm{alt}_{ba}(m)$ ends with $a$ and $\mathrm{alt}_{ab}(m)$ ends with $b$, while for every odd $m \ge 1$, $\mathrm{alt}_{ba}(m)$ ends with $b$ (so adjacent runs below always begin and end with opposite letters). Define $w_n$ over $\{a, b\}$ by:
- $r = 0$: $w_n := a^2 \Bigl(\prod_{j=0}^{t-2} \mathrm{alt}_{ba}(2t+1+2j)\, a^2\Bigr) \mathrm{alt}_{ba}(4t-3)\, a^3 \Bigl(\prod_{j=t-2}^{1} \mathrm{alt}_{ba}(2t-2)\, b^2\, \mathrm{alt}_{ab}(2j)\, a^3\Bigr) \mathrm{alt}_{ba}(2t-2)$.
- $r = 1$: $w_n := a^2 \Bigl(\prod_{j=0}^{t-1} \mathrm{alt}_{ba}(2t+1+2j)\, a^2\Bigr) \Bigl(\prod_{j=t-1}^{1} \mathrm{alt}_{ba}(2t-2)\, b^2\, \mathrm{alt}_{ab}(2j)\, a^3\Bigr) \mathrm{alt}_{ba}(2t-2)$.
- $r = 2$: $w_n := a^2 \Bigl(\prod_{j=0}^{t-1} \mathrm{alt}_{ba}(2t+1+2j)\, a^2\Bigr) \mathrm{alt}_{ba}(2t-2)\, b^2\, \mathrm{alt}_{ab}(2t)\, a^2 \Bigl(\prod_{j=t-1}^{1} \mathrm{alt}_{ba}(2t-2)\, b^2\, \mathrm{alt}_{ab}(2j)\, a^3\Bigr) \mathrm{alt}_{ba}(2t-2)$.

*(In each product $\prod_{j=t-2}^{1}$ or $\prod_{j=t-1}^{1}$, factors are concatenated in descending order of $j$.)*

Its switch counts are:
- $r = 0$: $1 + \sum_{j=0}^{t-2} (2t+2+2j) + (4t-2) + \sum_{j=1}^{t-2} (2t+2j) + (2t-2) = 6t^2 - 4t - 1 = \lceil \frac{2}{3}n(n-2) - 1 \rceil$.
- $r = 1$: $1 + \sum_{j=0}^{t-1} (2t+2+2j) + \sum_{j=1}^{t-1} (2t+2j) + (2t-2) = 6t^2 - 1 = \lceil \frac{2}{3}n(n-2) - 1 \rceil$.
- $r = 2$: $1 + \sum_{j=0}^{t-1} (2t+2+2j) + (4t) + \sum_{j=1}^{t-1} (2t+2j) + (2t-2) = 6t^2 + 4t - 1 = \lceil \frac{2}{3}n(n-2) - 1 \rceil$.

Combining Propositions 1–2 and Theorem 1 with Don & Zantema's Theorem `\ref{theoem:lowerbound}` ($\mathrm{sw}(\mathcal{A}_n) = \lceil \frac{2}{3} n(n-2) - 1 \rceil$, explicitly proved for $6 \mid n$ in `arXiv:1812.04050v1` §6) gives:

**Corollary.** *For every $n \ge 12$ (and in fact every $n \ge 6$), $\mathcal{D}_n$ is a binary synchronizing automaton non-isomorphic to $\mathcal{A}_n$ with $\mathrm{sw}(\mathcal{D}_n) \ge \mathrm{sw}(\mathcal{A}_n) = \lceil \frac{2}{3} n(n-2) - 1 \rceil$, answering Open Problem 2 of Don & Zantema (`arXiv:1812.04050v1` §7) in the affirmative. Moreover, in `verify.py`, $w_n$ is verified to synchronize $\mathcal{D}_n$ (yielding exact equality $\mathrm{sw}(\mathcal{D}_n) = \lceil \frac{2}{3} n(n-2) - 1 \rceil$) for all $10 \le n \le 60$, and exhaustive power-closure BFS confirms exact equality for all $6 \le n \le 15$.*

*(Disclosure: For $n \not\equiv 0 \pmod 6$, our lower bound $\lceil \frac{2}{3} n(n-2) - 1 \rceil$ invokes Don & Zantema's Theorem `\ref{theoem:lowerbound}`, whose proof in `arXiv:1812.04050v1` §6 is written out explicitly for $6 \mid n$ with "Other cases are very similar"; for $6 \mid n$ — e.g. $n = 12, 18, 24, \dots$ — the lower bound follows directly from their published proof without any unprinted cases, and for $6 \le n \le 15$ both $\mathrm{sw}(\mathcal{A}_n)$ and $\mathrm{sw}(\mathcal{D}_n)$ are verified directly by exhaustive BFS. Exact equality for $n > 60$ is not proved here (only the lower bound $\mathrm{sw}(\mathcal{D}_n) \ge \mathrm{sw}(\mathcal{A}_n)$ required by Open Problem 2, together with synchronizability for all $n \ge 6$). Also, we do not check whether $\mathcal{D}_n$ is the only other extremal automaton, nor do we address Open Problems 1, 3, or 4.)*
