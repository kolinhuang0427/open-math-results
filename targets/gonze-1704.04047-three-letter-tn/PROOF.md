# Proof: $\Omega(n^2)$ Reset Threshold for Three-Letter $T_n$ Automata

We refute the $o(n^2)$ suspicion of Gonze, Gusev, Gerencsér, Jungers, and Volkov (`arXiv:1704.04047v2`, Section 2.2, line 331; *IJFCS* **30**(1):93–114, 2019) and answer their Conclusion question on a three-letter lower bound for the hybrid Babai–Černý problem (`arXiv:1704.04047v2`, line 995) by constructing an explicit family of $n$-state three-letter DFAs $\mathcal{A}_n$ (for all odd $n \ge 7$) whose transition monoid is the full transformation monoid $T_n$ and whose reset threshold satisfies $\operatorname{rt}(\mathcal{A}_n) \ge 1 + \lfloor n^2/4 \rfloor \ge \frac{n^2+3}{4}$.

---

## 1. Construction of $\mathcal{A}_n$

Let $n = 2m - 1$ be any odd integer with $n \ge 7$ (so $m = \frac{n+1}{2} \ge 4$). Partition the $n$-element state set as
$$Q_n := A \sqcup B, \qquad A = \{A_0, A_1, \dots, A_{m-2}\}, \quad B = \{B_0, B_1, \dots, B_{m-1}\},$$
so $|A| = m - 1$ and $|B| = m$. Define $\mathcal{A}_n = (Q_n, \{a, b', c\}, \delta_n)$ by the following right-action transitions:

1. **Letter $a$** (a permutation):
   - $(A_0, A_1, B_0, B_1)$ is a $4$-cycle: $A_0 \cdot a = A_1$, $A_1 \cdot a = B_0$, $B_0 \cdot a = B_1$, $B_1 \cdot a = A_0$;
   - for $2 \le j \le m - 2$: $A_j \cdot a = A_{m-j}$;
   - for $2 \le j \le m - 1$: $B_j \cdot a = B_{m+1-j}$.
2. **Letter $b'$** (a permutation):
   - $(A_0, B_2, B_0, A_2)$ is a $4$-cycle: $A_0 \cdot b' = B_2$, $B_2 \cdot b' = B_0$, $B_0 \cdot b' = A_2$, $A_2 \cdot b' = A_0$;
   - $A_1 \cdot b' = A_1$ and $B_1 \cdot b' = B_1$ are fixed;
   - for $3 \le j \le m - 2$: $A_j \cdot b' = A_{m+1-j}$;
   - for $3 \le j \le m - 1$: $B_j \cdot b' = B_{m+2-j}$.
3. **Letter $c$** (rank $n - 1$):
   - $A_1 \cdot c = B_1$, and $x \cdot c = x$ for all $x \in Q_n \setminus \{A_1\}$.

*(Origin remark: $\mathcal{A}_n$ is isomorphic to the permutation automaton $\mathrsfs{F}_n$ of `arXiv:1704.04047` Section 3 with $b$ composed with the single transposition $(q_1, q_3)$ on outputs, plus the rank-$(n-1)$ contraction $c: q_2 \mapsto q_4$. In that original $q_1,\dots,q_n$ indexing, $A_1 = q_2$ and $B_1 = q_4$, while the pairs $(q_{2r+3}, q_{2r+4})$ form the two ladders.)*

---

## 2. Proof That the Transition Monoid of $\mathcal{A}_n$ Is $T_n$

We prove $\langle a, b', c \rangle = T_n$ (using right-action composition: $x \cdot (gh) := (x \cdot g) \cdot h$) for every odd $n = 2m - 1 \ge 7$. Since $T_n$ contains all constant maps, this also immediately implies $\mathcal{A}_n$ is synchronizing.

### Lemma 1 (Conveyor-Belt Decomposition of $ab'$)
For every $m \ge 4$, the permutation $ab'$ is the disjoint product of the $(m-1)$-cycle $(A_0, A_1, \dots, A_{m-2})$ and the $m$-cycle $(B_0, B_1, \dots, B_{m-1})$. Consequently:
- $g_A := (ab')^m$ acts as $(A_0, A_1, \dots, A_{m-2})$ on $A$ and fixes $B$ pointwise;
- $g_B := (ab')^{m-1}$ acts as $(B_0, B_{m-1}, \dots, B_1)$ (shifting $B_j \mapsto B_{j-1 \bmod m}$) on $B$ and fixes $A$ pointwise.

**Proof.** Direct evaluation on $A$:
- $A_0 \xrightarrow{a} A_1 \xrightarrow{b'} A_1$,
- $A_1 \xrightarrow{a} B_0 \xrightarrow{b'} A_2$,
- for $2 \le j \le m - 3$: $A_j \xrightarrow{a} A_{m-j} \xrightarrow{b'} A_{m+1-(m-j)} = A_{j+1}$ (note $m - j \ge 3$),
- $A_{m-2} \xrightarrow{a} A_2 \xrightarrow{b'} A_0$.

Direct evaluation on $B$:
- $B_0 \xrightarrow{a} B_1 \xrightarrow{b'} B_1$,
- $B_1 \xrightarrow{a} A_0 \xrightarrow{b'} B_2$,
- for $2 \le j \le m - 2$: $B_j \xrightarrow{a} B_{m+1-j} \xrightarrow{b'} B_{m+2-(m+1-j)} = B_{j+1}$ (note $m+1-j \ge 3$),
- $B_{m-1} \xrightarrow{a} B_2 \xrightarrow{b'} B_0$.

Because $\gcd(m-1, m) = 1$, $m \equiv 1 \pmod{m-1}$ and $m-1 \equiv -1 \pmod m$, yielding $g_A$ and $g_B$ as stated. $\square$

### Lemma 2 ($\langle a, b' \rangle = S_n$ and $\langle a, b', c \rangle = T_n$)
For every odd $n = 2m - 1 \ge 7$, $\langle a, b' \rangle = S_n$, and hence $\langle a, b', c \rangle = T_n$.

**Proof.** Let $G := \langle a, b' \rangle \le S_n$.

1. **Transitivity & Primitivity of $G$:** Since $a$ maps $A_1 \to B_0$, $G$ is transitive on $Q_n = A \sqcup B$. Suppose $\mathcal{B}$ is a $G$-invariant block system of block size $d \mid n$ with $1 < d < n$; since $n$ is odd, $d \le n/3 < m$. If some block $X \in \mathcal{B}$ met both $A$ and $B$, pick $x \in X \cap A$ and $y \in X \cap B$. Because $g_B \in G$ fixes $x$, we have $X \cdot g_B^r = X$ for all $r \ge 0$, so $X$ contains the entire $g_B$-orbit $B$, contradicting $|X| = d < m$. Hence every block lies entirely in $A$ or entirely in $B$, so $d \mid |A| = m - 1$ and $d \mid |B| = m$, forcing $d \mid \gcd(m - 1, m) = 1$, contradiction. Thus $G$ is primitive.

2. **Existence of a $3$-cycle in $G$:**
   - For $m = 4$ ($n = 7$): direct computation gives
     $a^2 = (A_0, B_0)(A_1, B_1)$ and $[a^2, g_B] = a^2 g_B a^2 g_B^{-1} = (A_0, B_0, B_1, B_2, A_1)$; setting $h_1 := [a^2, g_B]$, $h_2 := [h_1, g_A] = h_1 g_A h_1^{-1} g_A^{-1} = (A_0, A_2)(A_1, B_2)$, and $h_3 := [h_2, g_B] = (A_1, B_2, B_3)$ is a $3$-cycle (checked explicitly in `verify.py` for $n = 7$, where $|G| = 7! = 5040$).
   - For every $m \ge 5$: $a^2 = (A_0, B_0)(A_1, B_1)$ fixes all other states. Tracing $h_1 := a^2 g_B a^2 g_B^{-1}$:
     $A_0 \mapsto B_0 \mapsto B_{m-1} \mapsto B_{m-1} \mapsto B_0$,
     $B_0 \mapsto A_0 \mapsto A_0 \mapsto B_0 \mapsto B_1$,
     $B_1 \mapsto A_1 \mapsto A_1 \mapsto B_1 \mapsto B_2$,
     $B_2 \mapsto B_2 \mapsto B_1 \mapsto A_1 \mapsto A_1$,
     $A_1 \mapsto B_1 \mapsto B_0 \mapsto A_0 \mapsto A_0$,
     and all other states are fixed (if $x \in B \setminus \{B_0, B_1, B_2\}$, then $x \cdot g_B \in B \setminus \{B_0, B_1\}$ is fixed by $a^2$). Thus $h_1 = (A_0, B_0, B_1, B_2, A_1)$.
     Next trace $h_2 := h_1 g_A h_1^{-1} g_A^{-1}$ (using $m - 2 \ge 3$, so $A_2, A_3 \notin \{A_0, A_1\}$):
     $A_0 \mapsto B_0 \mapsto B_0 \mapsto A_0 \mapsto A_{m-2}$,
     $A_{m-2} \mapsto A_{m-2} \mapsto A_0 \mapsto A_1 \mapsto A_0$,
     $A_1 \mapsto A_0 \mapsto A_1 \mapsto B_2 \mapsto B_2$,
     $B_2 \mapsto A_1 \mapsto A_2 \mapsto A_2 \mapsto A_1$,
     and all other states are fixed ($B_0, B_1$ are fixed by $g_A$, and $A_j$ with $2 \le j \le m-3$ satisfies $A_j \cdot g_A = A_{j+1} \notin \{A_0, A_1\}$). Thus $h_2 = (A_0, A_{m-2})(A_1, B_2)$.
     Finally trace $h_3 := h_2 g_B h_2^{-1} g_B^{-1}$ (noting $h_2^{-1} = h_2$):
     $A_1 \mapsto B_2 \mapsto B_1 \mapsto B_1 \mapsto B_2$,
     $B_2 \mapsto A_1 \mapsto A_1 \mapsto B_2 \mapsto B_3$,
     $B_3 \mapsto B_3 \mapsto B_2 \mapsto A_1 \mapsto A_1$,
     while $A_0 \leftrightarrow A_{m-2}$ are fixed by $g_B$, and all other states are fixed. Thus $h_3 = (A_1, B_2, B_3)$ is an exact $3$-cycle in $G$ for all $m \ge 5$.

3. **Containment of $A_n$:** Since $G$ is primitive and contains a $3$-cycle $\sigma = (x, y, z)$, we claim $G$ contains every $3$-cycle (hence $A_n \le G$). Indeed, define $x \sim y$ on $Q_n$ iff $x = y$ or some $3$-cycle in $G$ contains both $x$ and $y$. Under our right-action convention, if $(u, v, w)$ and $(v, w, t)$ are $3$-cycles in $G$ with $t \notin \{u, v, w\}$, then $(u, v, w)^{-1}(v, w, t)(u, v, w) = (w, u, t) \in G$ (containing $u, t$), and if $(u, v, w), (v, p, q) \in G$ overlap at a single element $v$, then $(v, p, q)^{-1}(u, v, w)(v, p, q) = (u, p, w) \in G$ and $(u, v, w)^{-1}(u, p, w)(u, v, w) = (v, p, u) \in G$ (containing $u, p$). Hence $\sim$ is a $G$-invariant equivalence relation whose non-singleton equivalence class containing $\{x, y, z\}$ is a block of size $\ge 3$. By primitivity of $G$, this block equals $Q_n$, so every pair lies in a $3$-cycle of $G$. For any distinct $u, v, t \in Q_n$, choose a $3$-cycle $(u, v, w) \in G$ (if $w = t$, done) and a $3$-cycle $(w, t, z) \in G$: if $z \notin \{u, v\}$, then $(w, t, z)^{-1}(u, v, w)(w, t, z) = (u, v, t) \in G$; if $z = u$, then $(w, t, u)(u, v, w)(w, t, u)^{-1} = (u, t, v) \in G$ whose square is $(u, v, t) \in G$; if $z = v$, then $(w, t, v)(u, v, w)(w, t, v)^{-1} = (u, t, v) \in G$ whose square is $(u, v, t) \in G$. Thus $A_n \le G$.

4. **Odd permutation & $T_n$:**
   Count the disjoint transpositions of $a$: besides the $4$-cycle $(A_0, A_1, B_0, B_1)$, $a$ swaps $(m-3)$ unordered pairs across $\{A_2,\dots,A_{m-2}\}$ ($\lfloor \frac{m-3}{2} \rfloor$ pairs) and $\{B_2,\dots,B_{m-1}\}$ ($\lfloor \frac{m-2}{2} \rfloor$ pairs). Since $\lfloor \frac{m-3}{2} \rfloor + \lfloor \frac{m-2}{2} \rfloor = m - 3$, the permutation $a$ has parity $1 + (m - 3) \equiv m \pmod 2$.
   Similarly, $b'$ has the $4$-cycle $(A_0, B_2, B_0, A_2)$ plus $\lfloor \frac{m-4}{2} \rfloor + \lfloor \frac{m-3}{2} \rfloor = m - 4$ disjoint transpositions, so $b'$ has parity $1 + (m - 4) \equiv m - 1 \pmod 2$.
   Hence one of $\{a, b'\}$ is always an odd permutation, so $G = \langle a, b' \rangle = S_n$.
   Finally, $S_n$ acts $2$-transitively on $Q_n$, so for every rank-$(n-1)$ map $f: Q_n \to Q_n$ collapsing $\{u, v\}$ to $w$, there exist $\pi_1, \pi_2 \in S_n$ with $\{u, v\} \cdot \pi_1^{-1} = \{A_1, B_1\}$ and $B_1 \cdot \pi_2 = w$ (extended to agree with $f$ on $Q_n \setminus \{u, v\}$), giving $f = \pi_1 c \pi_2$; downward induction on $\operatorname{rank}(f)$ from $n$ to $1$ generates all of $T_n$ (see also Ganyushkin–Mazorchuk, *Classical Finite Transformation Semigroups*, Thm. 3.1.3). $\square$

---

## 3. Potential Function and Quadratic Lower Bound

For $n = 7$, exact subset BFS gives $\operatorname{rt}(\mathcal{A}_7) = 27 \ge \frac{7^2 + 3}{4} = 13$ (matching OEIS `A332494(7) = 27`). Now assume $m \ge 5$ ($n = 2m - 1 \ge 9$).

Define a non-negative integer potential $N(\{u, v\})$ on unordered pairs of distinct states $\{u, v\} \subset Q_n$ in three blocks:

1. **Block $A \times B$** (for pair $\{A_i, B_j\}$, $0 \le i \le m-2$, $0 \le j \le m-1$):
   Set boundary values
   $$N(A_0, B_0) = 1, \quad N(A_1, B_1) = 0, \quad N(A_0, B_1) = 2m - 1, \quad N(A_1, B_0) = 2m.$$
   For all other pairs $(i, j) \notin \{(0,0),(1,1),(0,1),(1,0)\}$, let $d := j - i$ and set
   $$N(A_i, B_j) := \min\bigl(F_{\text{diag}}(i, j), \; F_3(i, j), \; F_4(i, j)\bigr),$$
   where:
   - $F_{\text{diag}}(i, j) := \begin{cases} F_1(i, j) := 2(j - i)(m - 1) - 2i + 1 & \text{if } j > i,\\ F_2(i, j) := 2(i - j)(m - 1) + 2i - 2 + \mathbf{1}_{j=0} & \text{if } j \le i, \end{cases}$
   - $F_3(i, j) := 2(m - j + i)(m - 1) + \max(0, 2i - 2)$,
   - $F_4(i, j) := 2(j - i + m)(m - 1) - 2i + 1$.

2. **Block $A \times A$** (for $\{A_i, A_j\}$ with $0 \le i < j \le m-2$):
   Let $d_1 := j - i \ge 1$ and $d_2 := m - 1 - d_1 \ge 1$, and set
   $$N(A_i, A_j) := \min\bigl(2m d_1 - 2 + \operatorname{off}_{A1}(i, j, d_1), \; 2m d_2 + \operatorname{off}_{A2}(i, d_2)\bigr),$$
   where
   $$\operatorname{off}_{A1}(i, j, d_1) := \begin{cases} 0 & i = 0,\\ 1 & i = 1,\; d_1 = 1,\\ 3 & i = 1,\; d_1 \ge 2,\\ \min(2i - 1, \; 2(m - 1 - j) + 2) & i \ge 2, \end{cases}
   \qquad
   \operatorname{off}_{A2}(i, d_2) := \begin{cases} 0 & (i = 0 \wedge d_2 = 1) \text{ or } i = 1 \text{ or } i \ge 3,\\ 2 & i = 0 \wedge d_2 \ge 2,\\ -1 & i = 2. \end{cases}$$

3. **Block $B \times B$** (for $\{B_i, B_j\}$ with $0 \le i < j \le m-1$):
   Let $d_1 := j - i \ge 1$ and $d_2 := m - d_1 \ge 1$, and set
   $$N(B_i, B_j) := \min\bigl(2(m - 1) d_1 + \operatorname{off}_{B1}(i, j, d_1), \; 2(m - 1) d_2 - 2 + \operatorname{off}_{B2}(i)\bigr),$$
   where
   $$\operatorname{off}_{B1}(i, j, d_1) := \begin{cases} 2 & i = 0,\; d_1 = 1,\\ 3 & i = 0,\; d_1 \ge 2,\\ 1 & i = 1,\\ -1 & i = 2,\\ \min(2i - 5, \; 2(m - 1 - j)) & i \ge 3, \end{cases}
   \qquad
   \operatorname{off}_{B2}(i) := \begin{cases} 0 & i = 0,\\ 4 & i = 1,\\ 6 & i \ge 2. \end{cases}$$

### Lemma 3 (Non-negativity and $1$-Lipschitz Drop Property)
For all $m \ge 5$:
1. $N(u, v) \ge 0$ for every unordered pair $\{u, v\} \subset Q_n$ ($u \neq v$), with $N(A_1, B_1) = 0$.
2. For every unordered pair $\{u, v\} \neq \{A_1, B_1\}$ and every letter $x \in \{a, b', c\}$ with $u \cdot x \neq v \cdot x$,
   $$N(u \cdot x, v \cdot x) \ge N(u, v) - 1.$$

**Proof.**
**Part (1) (Non-negativity):**
- In $A \times B$: for $(i, j) \notin \{(0,0),(1,1),(0,1),(1,0)\}$:
  If $j > i$, $d = j - i \ge 1$ and $i \le m - 2$, so $F_1(i, j) \ge 2(m - 1) - 2(m - 2) + 1 = 3 > 0$.
  If $j \le i$, $d \le 0$ and $(i, j) \notin \{(0,0),(1,1)\}$, so $i \ge 2$ when $j = i$, giving $F_2(i, j) \ge 2i - 2 \ge 2 > 0$; when $j < i$, $i - j \ge 1$ and $F_2(i, j) \ge 2(m-1) - 2 \ge 6 > 0$.
  Also $m - j + i \ge 1$ ($i \ge 0, j \le m - 1$), so $F_3 \ge 2(m - 1) \ge 8 > 0$, and $j - i + m \ge 2$, so $F_4 \ge 4(m - 1) - 2(m - 2) + 1 = 2m + 1 > 0$.
- In $A \times A$: $d_1, d_2 \ge 1$ and $i \le j - 1 \le m - 3$ when $d_1 \ge 1$ (if $j = m-2$, $2(m-1-j)+2 = 2$; if $i \ge 2$, $2i-1 \ge 3$), so $\operatorname{off}_{A1} \ge 0$ and $\operatorname{off}_{A2} \ge -1$, giving $N \ge 2m - 2 \ge 8 > 0$.
- In $B \times B$: $d_1, d_2 \ge 1$, $\operatorname{off}_{B1} \ge -1$ (at $i = 2$, or when $i \ge 3$: $2i-5 \ge 1$ and $2(m-1-j) \ge 0$), and $\operatorname{off}_{B2} \ge 0$, so $N \ge 2(m - 1) - 2 \ge 6 > 0$.

**Part (2) (One-step inequality $N(u \cdot x, v \cdot x) \ge N(u, v) - 1$):**
Because $N = \min_\beta B_\beta$ on each non-exceptional pair, to show $N(p \cdot x) \ge N(p) - 1$ it suffices to verify that every target branch $B_\beta(p \cdot x)$ is $\ge B_\alpha(p) - 1$ for some source branch $B_\alpha(p)$ (or the exact boundary value). We verify all three letters across all interior and boundary regions for $m \ge 5$:

#### Case I: Letter $c$ ($A_1 \mapsto B_1$, all other states fixed)
Only pairs $\{A_1, w\}$ with $w \notin \{A_1, B_1\}$ move; the target is $\{B_1, w\}$.
- $w = A_0$: $N(B_1, A_0) = 2m - 1 \ge (2m - 2) - 1 = N(A_1, A_0) - 1$ (since $N(A_0, A_1) = \min(2m-2, \, 2m(m-2) + 2) = 2m - 2$).
- $w = B_0$: $N(B_1, B_0) = \min(2(m-1) + 2, 2(m-1)^2 - 2) = 2m = N(A_1, B_0)$.
- $w = A_j$ ($2 \le j \le m - 2$): $N(A_1, A_j) = \min(2m(j-1) - 2 + \operatorname{off}_{A1}(1, j, j-1), \; 2m(m - j))$, which equals $2m - 1$ for $j = 2$ and $\min(2m(j-1) + 1, 2m(m - j))$ for $j \ge 3$.
  In $A \times B$ at $(A_j, B_1)$, $d = 1 - j \le -1$, so $F_2(j, 1) = 2(j-1)(m-1) + 2j - 2 = 2m(j - 1)$, $F_3(j, 1) = 2(m - 1 + j)(m-1) + 2j - 2 > F_2(j, 1)$, and $F_4(j, 1) = 2(m + 1 - j)(m-1) - 2j + 1 = 2m(m - j) - 1$. Thus $N(A_j, B_1) = \min(2m(j-1), 2m(m - j) - 1) \ge N(A_1, A_j) - 1$ (and at $j = 2$: $2m \ge (2m-1) - 1$).
- $w = B_j$ ($2 \le j \le m - 1$): $N(A_1, B_j) = \min(2(j-1)(m-1) - 1, \; 2(m - j + 1)(m-1))$ (note $F_4(1, j) > F_1(1, j)$), whereas $N(B_1, B_j) = \min(2(m-1)(j-1) + 1, \; 2(m-1)(m + 1 - j) + 2) \ge N(A_1, B_j) + 2 > N(A_1, B_j) - 1$.

#### Case II: Block $A \times B$ under $a$ and $b'$
Let $p = \{A_i, B_j\} \neq \{A_1, B_1\}$.

1. **Interior ($i \ge 2, j \ge 2$ under $a$; and $i \ge 3, j \ge 3$ under $b'$):**
   Under $a$, $(A_i, B_j) \mapsto (A_{i'}, B_{j'}) = (A_{m-i}, B_{m+1-j})$ with $i' \ge 2, j' \ge 2$ and $d' = j' - i' = 1 - d$ (where $d = j - i$).
   - If $d \ge 1$ ($d' \le 0$):
     $F_2(i', j') = 2(d - 1)(m - 1) + 2(m - i) - 2 = 2d(m - 1) - 2i = F_1(i, j) - 1$;
     $F_3(i', j') = 2(m - 1 + d)(m - 1) + 2(m - i) - 2 = 2(d + m)(m - 1) - 2i = F_4(i, j) - 1$;
     $F_4(i', j') = 2(1 - d + m)(m - 1) - 2(m - i) + 1 = 2(m - d)(m - 1) + 2i - 1 = F_3(i, j) + 1$.
     Hence every branch of $N(A_{i'}, B_{j'})$ is at least one source branch minus $1$, so $N(A_{i'}, B_{j'}) \ge N(A_i, B_j) - 1$.
   - If $d \le 0$ ($d' \ge 1$): reversing this involution gives
     $F_1(i', j') = F_2(i, j) + 1$, $F_4(i', j') = F_3(i, j) + 1$, and $F_3(i', j') = F_4(i, j) - 1$,
     so again $N(A_{i'}, B_{j'}) \ge N(A_i, B_j) - 1$.

   Under $b'$ for $i \ge 3, j \ge 3$, $(A_i, B_j) \mapsto (A_{i'}, B_{j'}) = (A_{m+1-i}, B_{m+2-j})$ with $i' \ge 3, j' \ge 3$ and $d' = 1 - d$:
   - If $d \ge 1$ ($d' \le 0$): $F_2(i', j') = F_1(i, j) + 1$, $F_3(i', j') = F_4(i, j) + 1$, and $F_4(i', j') = F_3(i, j) - 1$, giving $N(A_{i'}, B_{j'}) \ge N(A_i, B_j) - 1$.
   - If $d \le 0$ ($d' \ge 1$): reversing this involution gives $F_1(i', j') = F_2(i, j) - 1$, $F_4(i', j') = F_3(i, j) - 1$, and $F_3(i', j') = F_4(i, j) + 1$, so $N(A_{i'}, B_{j'}) \ge N(A_i, B_j) - 1$.

2. **$A \times B$ boundaries (at least one of $i \le 2$ or $j \le 2$):**
   All $O(1)$ boundary rays are degree-$1$ linear functions in $(m, r)$ (where $r \ge 2$ or $r \ge 3$ is the remaining index):
   - **$\{A_0, B_0\}$:** $\cdot a = \{A_1, B_1\}$ ($1 \to 0$, drop $-1$); $\cdot b' = \{B_2, A_2\}$ ($1 \to 2$).
   - **$\{A_0, B_1\}$:** $\cdot a = \{A_1, A_0\}$ ($2m - 1 \to 2m - 2$); $\cdot b' = \{B_2, B_1\}$ ($2m - 1 \to 2m - 1$).
   - **$\{A_1, B_0\}$:** $\cdot a = \{B_0, B_1\}$ ($2m \to 2m$); $\cdot b' = \{A_1, A_2\}$ ($2m \to 2m - 1$).
   - **$(A_0, B_j)$ ($2 \le j \le m-1$):** $N(A_0, B_j) = \min(2j(m-1) + 1, \; 2(m-j)(m-1))$.
     - Under $a$: target is $(A_1, B_{m+1-j})$ where $N = \min(2(m - j)(m - 1) - 1, \; 2j(m - 1)) \ge N(A_0, B_j) - 1$.
      - Under $b'$: $(A_0, B_2) \mapsto (B_2, B_0)$ ($N(A_0, B_2) = 4m - 3$, $N(B_0, B_2) = 4(m-1) + 3 = 4m - 1 \ge 4m - 3$). For $j \ge 3$, target is $(B_2, B_{m+2-j})$ (in $B \times B$ with $i' = 2, j' = m+2-j \ge 3$): $d_1' = m - j$, $\text{BB1} = 2(m-1)(m-j) - 1$, $d_2' = j$, $\text{BB2} = 2(m-1)j + 4$, both $\ge N(A_0, B_j) - 1$.
   - **$(A_1, B_j)$ ($2 \le j \le m-1$):** $N(A_1, B_j) = \min(2(j-1)(m-1) - 1, \; 2(m+1-j)(m-1))$.
     - Under $a$: target is $(B_0, B_{m+1-j})$ (in $B \times B$ with $i' = 0, j' = m+1-j \ge 2$): $d_1' = m+1-j \ge 2 \implies \text{BB1} = 2(m-1)(m+1-j) + 3$, $d_2' = j-1 \implies \text{BB2} = 2(m-1)(j-1) - 2$, both $\ge N(A_1, B_j) - 1$!
     - Under $b'$: $(A_1, B_2) \mapsto (A_1, B_0)$ ($2m-3 \to 2m$); for $j \ge 3$, target is $(A_1, B_{m+2-j})$ where $F_1(1, m+2-j) = 2(m+1-j)(m-1) - 1 \ge F_3(1, j) - 1$ and $F_3(1, m+2-j) = 2(j-1)(m-1) \ge F_1(1, j) - 1$!
   - **$(A_i, B_0)$ ($2 \le i \le m-2$):** $N(A_i, B_0) = \min(2i(m-1) + 2i - 1, \; 2(m+i)(m-1)+2i-2, \; 2(m-i)(m-1)-2i+1) = \min(2mi - 1, \; 2(m-i)(m-1) - 2i + 1)$.
     - Under $a$: target is $(A_{m-i}, B_1)$ where $N = \min(2m(m - i - 1), \; 2mi - 1) = \min(2(m-i)(m-1) - 2i, \; 2mi - 1) \ge N(A_i, B_0) - 1$!
      - Under $b'$: $(A_2, B_0) \mapsto (A_0, A_2)$ ($4m-1 \to 4m - 2$); for $i \ge 3$, target is $(A_{m+1-i}, A_2)$ (in $A \times A$ with $i' = 2, j' = m+1-i$): $d_1' = m - 1 - i$, $\text{AA1} = 2m(m - 1 - i) + 1 = 2(m-i)(m-1) - 2i + 1$, and $d_2' = i$, $\text{AA2} = 2mi - 1$; both $\ge N(A_i, B_0)$.
   - **$(A_i, B_1)$ ($2 \le i \le m-2$):** $N(A_i, B_1) = \min(2m(i-1), \; 2m(m-i) - 1)$.
     - Under $a$: target is $(A_{m-i}, A_0)$ (in $A \times A$ with $i' = 0, j' = m-i$): $d_1' = m-i$, $\text{AA1} = 2m(m-i) - 2$, $d_2' = i - 1$, $\text{AA2} = 2m(i-1) + (0 \text{ if } i=2 \text{ else } 2) \ge N(A_i, B_1) - 1$!
     - Under $b'$: $(A_2, B_1) \mapsto (A_0, B_1)$ ($2m \to 2m - 1$); for $i \ge 3$, target is $(A_{m+1-i}, B_1)$ where $N = \min(2m(m-i), \; 2m(i-1) - 1) \ge N(A_i, B_1) - 1$!
    - **$(A_2, B_j)$ ($2 \le j \le m-1$) under $b'$:** $(A_2, B_2) \mapsto (A_0, B_0)$ ($2 \to 1$); for $j \ge 3$, target is $(A_0, B_{m+2-j})$ where $N = \min(2(m+2-j)(m-1) + 1, \; 2(j-2)(m-1))$; at $(A_2, B_j)$, $F_1(2, j) = 2(j-2)(m-1) - 3 \le 2(j-2)(m-1)$ and $F_3(2, j) = 2(m+2-j)(m-1) + 2 \ge 2(m+2-j)(m-1) + 1$, so $N(A_0, B_{m+2-j}) \ge N(A_2, B_j) - 1$.
    - **$(A_i, B_2)$ ($3 \le i \le m-2$) under $b'$:** target is $(A_{m+1-i}, B_0)$ where $N = \min(2m(m+1-i) - 1, \; 2(i-1)(m-1) - 2(m+1-i) + 1) = \min(2m(m+1-i) - 1, \; 2m(i-2) + 1)$; at $(A_i, B_2)$, $F_2(i, 2) = 2(i-2)(m-1) + 2i - 2 = 2m(i-2) + 2$, and $F_4(i, 2) = 2(m+2-i)(m-1) - 2i + 1 = 2m(m+1-i) - 3$. Thus $N(A_{m+1-i}, B_0) \ge N(A_i, B_2) - 1$.

#### Case III: Block $A \times A$ under $a$ and $b'$
Let $0 \le i < j \le m - 2$, $d_1 = j - i$, $d_2 = m - 1 - d_1$.
- **Under $a$ ($i \ge 2$):** $(i', j') = (m - j, m - i)$ preserves $(d_1, d_2)$ and satisfies $2 \le i' < j' \le m - 2$.
  - On branch $1$: $\operatorname{off}_{A1}(m-j, m-i, d_1) = \min(2(m-j)-1, \; 2(m-1-(m-i))+2) = \min(2(m-1-j)+1, \; 2i) \ge \min(2i - 1, \; 2(m-1-j)+2) - 1 = \operatorname{off}_{A1}(i, j, d_1) - 1$.
  - On branch $2$: $\operatorname{off}_{A2}(m-j, d_2) \in \{-1, 0\}$, while $\operatorname{off}_{A2}(i, d_2) \in \{-1, 0\}$. Hence if $i \ge 3$ and $j \le m - 3$ (so $i' \ge 3$), $\operatorname{off}_{A2}$ is unchanged ($0 \to 0$). If $j = m - 2$ (so $i' = 2$, $\operatorname{off}_{A2} = -1$) and $i \ge 3$ ($\operatorname{off}_{A2} = 0$), $\text{AA2}$ drops by $1$ ($0 \to -1$). If $i = 2$, $\operatorname{off}_{A2}(i) = -1 \le \operatorname{off}_{A2}(i')$.
- **Under $a$ ($i = 0, 1$):**
  - $(A_0, A_1) \mapsto (A_1, B_0)$ ($2m - 2 \to 2m$).
  - $(A_0, A_j)$ ($2 \le j \le m - 2$) $\mapsto (A_1, A_{m-j})$: with $i' = 1$, $j' = m - j$:
    - $d_1' = m - 1 - j = d_2$: $\text{AA1}(1, m-j) = 2m d_2 - 2 + (1 \text{ if } d_2=1 \text{ else } 3) = 2m d_2 + (-1 \text{ if } d_2=1 \text{ else } 1) \ge 2m d_2 + (0 \text{ if } d_2=1 \text{ else } 2) - 1 = \text{AA2}(0, j) - 1$!
    - $d_2' = m - 1 - (m - 1 - j) = j = d_1$: $\text{AA2}(1, m - j) = 2m d_1 = \text{AA1}(0, j) + 2 > \text{AA1}(0, j) - 1$.
  - $(A_1, A_j)$ ($2 \le j \le m - 2$) $\mapsto (B_0, A_{m-j})$: $i' = m - j, j' = 0$:
    - At $j = 2$: $N(A_1, A_2) = 2m - 1$, $N(A_{m-2}, B_0)$ has $F_2 = 2(m-2)(m-1) + 2m - 5 \ge 2m$, $F_3 = 2(2m-2)(m-1) + 2m - 6 \ge 2m$, $F_4 = 2(2)(m-1) - 2(m-2) + 1 = 2m + 1 \ge 2m-1$!
    - For $j \ge 3$: $N(A_1, A_j) = \min(2m(j-1) + 1, \; 2m(m-j))$ vs $N(A_{m-j}, B_0) = \min(2m(m-j) - 1, \; 2(j)(m-1) - 2(m-j) + 1) = \min(2m(m-j) - 1, \; 2m(j-1) + 1) \ge N(A_1, A_j) - 1$!
- **Under $b'$ ($i \ge 3$):** $(i', j') = (m+1-j, m+1-i)$ preserves $(d_1, d_2)$ and has $3 \le i' < j' \le m - 2$.
  - On branch $1$: $\operatorname{off}_{A1}(m+1-j, m+1-i, d_1) = \min(2(m+1-j)-1, \; 2(m-1-(m+1-i))+2) = \min(2(m-1-j)+3, \; 2i-2) \ge \operatorname{off}_{A1}(i, j, d_1) - 1$.
  - On branch $2$: $\operatorname{off}_{A2}(m+1-j) = 0 = \operatorname{off}_{A2}(i)$ ($0 \to 0$).
- **Under $b'$ ($i = 0, 1, 2$):**
  - $(A_0, A_1) \mapsto (B_2, A_1)$ ($2m - 2 \to 2m - 3$, drop $-1$). $(A_0, A_2) \mapsto (B_2, A_0)$ ($4m - 2 \to 4m - 3$). $(A_1, A_2) \mapsto (A_1, A_0)$ ($2m - 1 \to 2m - 2$).
  - $(A_0, A_j)$ ($j \ge 3$) $\mapsto (B_2, A_{m+1-j})$: $i' = m+1-j, j' = 2$, giving $F_2(m+1-j, 2) = 2(m-1-j)(m-1) + 2(m+1-j) - 2 = 2m(m-1-j) + 2 = 2m d_2 + 2$ and $F_4(m+1-j, 2) = 2(j+1)(m-1) - 2(m+1-j) + 1 = 2mj - 3 = 2m d_1 - 3 = \text{AA1}(0, j) - 1$; hence $N(A_{m+1-j}, B_2) \ge N(A_0, A_j) - 1$.
  - $(A_1, A_j)$ ($j \ge 3$) $\mapsto (A_1, A_{m+1-j})$: $d_1' = m - j = d_2 \ge 2$ and $d_2' = j - 1 = d_1 \ge 2$, so $\text{AA1}' = 2m d_2 + 1 = \text{AA2}(1, j) + 1$ and $\text{AA2}' = 2m d_1 = \text{AA1}(1, j) - 1$.
  - $(A_2, A_j)$ ($j \ge 3$) $\mapsto (A_0, A_{m+1-j})$: at $(A_2, A_j)$ ($j \ge 3$), $d_1 = j - 2$, $d_2 = m + 1 - j$: $\text{AA2}(2, j) = 2m(m+1-j) - 1$, $\text{AA1}(2, j) = 2m(j-2) - 2 + \min(3, 2(m-1-j)+2) \le 2m(j-2) + 1$; at $(A_0, A_{m+1-j})$, $d_1' = m+1-j = d_2$, $d_2' = j - 2 = d_1$, giving $\text{AA1}(0, m+1-j) = 2m d_2 - 2 = \text{AA2}(2, j) - 1$ and $\text{AA2}(0, m+1-j) = 2m d_1 + (0 \text{ if } d_1=1 \text{ else } 2) \ge \text{AA1}(2, j) - 1$.

#### Case IV: Block $B \times B$ under $a$ and $b'$
Let $0 \le i < j \le m - 1$, $d_1 = j - i$, $d_2 = m - d_1$.
- **Under $a$ ($i \ge 2$):** $(i', j') = (m+1-j, m+1-i)$ preserves $(d_1, d_2)$ and satisfies $2 \le i' < j' \le m - 1$.
  - On branch $2$: $\operatorname{off}_{B2}(i') = 6 = \operatorname{off}_{B2}(i)$ ($0$ change).
  - On branch $1$: if $i = 2$ and $j = m-1$, then $i' = 2$, $0$ change. If $i = 2$ and $j \le m-2$, then $i' = m+1-j \ge 3$ and $j' = m-1$, so $\operatorname{off}_{B1}(i', j') = \min(2i'-5, 0) = 0 \ge -1 = \operatorname{off}_{B1}(2)$. If $i \ge 3$ and $j = m-1$, then $i' = 2$, so $\operatorname{off}_{B1}(2) = -1 \ge \min(2i-5, 0) - 1 = -1$. If $i \ge 3$ and $j \le m-2$, then $i' \ge 3$, so $\operatorname{off}_{B1}(m+1-j, m+1-i) = \min(2(m+1-j)-5, \; 2(m-1-(m+1-i))) = \min(2(m-1-j)-1, \; 2i-4) \ge \min(2i-5, \; 2(m-1-j)) - 1$.
- **Under $a$ ($i = 0, 1$):**
  - $(B_0, B_1) \mapsto (B_1, A_0)$ ($2m \to 2m - 1$).
  - $(B_0, B_j)$ ($2 \le j \le m - 1$) $\mapsto (B_1, B_{m+1-j})$: $d_1' = m - j = d_2$, $d_2' = j = d_1$; $\text{BB1}' = 2(m-1)d_2 + 1 \ge 2(m-1)d_2 - 2 = \text{BB2}(0)$, and $\text{BB2}' = 2(m-1)d_1 + 2 \ge \text{BB1}(0, j) - 1$ (since $\text{off}_{B1}(0) \in \{2, 3\}$)!
  - $(B_1, B_j)$ ($2 \le j \le m - 1$) $\mapsto (A_0, B_{m+1-j})$: $i' = 0, j' = m+1-j$, $N(A_0, B_{m+1-j}) = \min(2(m+1-j)(m-1) + 1, \; 2(j-1)(m-1))$. Comparing with $\text{BB1}(1, j) = 2(m-1)(j-1) + 1$ and $\text{BB2}(1) = 2(m-1)(m+1-j) + 2$ gives $N(A_0, B_{m+1-j}) \ge N(B_1, B_j) - 1$!
- **Under $b'$ ($i \ge 3$):** $(i', j') = (m+2-j, m+2-i)$ preserves $(d_1, d_2)$ and satisfies $3 \le i' < j' \le m - 1$:
  - On branch $2$: $\operatorname{off}_{B2} = 6$ on both ($0$ change).
  - On branch $1$: $\operatorname{off}_{B1}(m+2-j, m+2-i) = \min(2(m+2-j)-5, \; 2(m-1-(m+2-i))) = \min(2(m-1-j)+1, \; 2i-6) \ge \min(2i-5, \; 2(m-1-j)) - 1$.
- **Under $b'$ ($i = 0, 1, 2$):**
  - $(B_0, B_1) \mapsto (A_2, B_1)$ ($2m \to 2m$). $(B_0, B_2) \mapsto (A_2, B_0)$ ($4m-1 \to 4m-1$). $(B_1, B_2) \mapsto (B_1, B_0)$ ($2m-1 \to 2m$).
  - $(B_0, B_j)$ ($j \ge 3$) $\mapsto (A_2, B_{m+2-j})$: $F_1(2, m+2-j) = 2(m-j)(m-1) - 3 = 2(m-1)d_2 - 3 = \text{BB2}(0) - 1$, and $F_3(2, m+2-j) = 2j(m-1) + 2 \ge \text{BB1}(0, j) - 1$ (since $\text{off}_{B1}(0) \le 3$).
  - $(B_1, B_j)$ ($j \ge 3$) $\mapsto (B_1, B_{m+2-j})$: swaps $d_1 \leftrightarrow d_2$, with $\text{BB1}' = 2(m-1)d_2 + 1 = \text{BB2}(1) - 1$ (since $\text{BB2}(1) = 2(m-1)d_2 + 2$) and $\text{BB2}' = 2(m-1)d_1 + 2 \ge \text{BB1}(1, j) = 2(m-1)d_1 + 1$.
  - $(B_2, B_j)$ ($j \ge 3$) $\mapsto (B_0, B_{m+2-j})$: swaps $d_1 \leftrightarrow d_2$ with $d_2 = m - (j - 2) \ge 3$; hence $\text{BB1}' = 2(m-1)d_2 + 3 = \text{BB2}(2) - 1$ (since $\text{BB2}(2) = 2(m-1)d_2 + 4$) and $\text{BB2}' = 2(m-1)d_1 - 2 = \text{BB1}(2, j) - 1$ (since $\text{off}_{B1}(2) = -1$).

This exhausts every pair $\{u, v\} \neq \{A_1, B_1\}$ and every letter $x \in \{a, b', c\}$ for all $m \ge 5$. $\square$

---

### Main Theorem (Quadratic Reset Threshold for Three-Letter $T_n$ Automata)
For every odd integer $n = 2m - 1 \ge 7$, the three-letter $n$-state DFA $\mathcal{A}_n$ has transition monoid $T_n$ (so $\mathcal{A}_n$ is synchronizing) and satisfies
$$\operatorname{rt}(\mathcal{A}_n) \ge 1 + \left\lfloor \frac{n^2}{4} \right\rfloor = \frac{n^2 + 3}{4} = \Omega(n^2)$$
(indeed, $\operatorname{rt}(\mathcal{A}_n) \ge \frac{n^2 + 7}{4}$ when $n \equiv 3 \pmod 4$, $n \ge 11$, and $\operatorname{rt}(\mathcal{A}_7) = 27$).
This refutes the $o(n^2)$ suspicion of `arXiv:1704.04047` (`L331`) and establishes a quadratic three-letter lower bound for the hybrid Babai–Černý problem (`L995`).

**Proof.**
By Lemma 2, $\mathcal{A}_n$ has transition monoid $T_n$. For $n = 7$, exact subset BFS gives $\operatorname{rt}(\mathcal{A}_7) = 27 \ge 13 = \frac{7^2+3}{4}$.

Now let $n = 2m - 1 \ge 9$ ($m \ge 5$). Choose the witness pair $p^* \subset Q_n$:
- **Case $n \equiv 3 \pmod 4$ ($m$ even, $m \ge 6$):** Take $p^* = \{B_1, B_{1 + m/2}\}$. Then $d_1 = d_2 = m/2$, $\operatorname{off}_{B1} = 1$, and $\operatorname{off}_{B2} = 4$, so
  $$N(p^*) = \min\Bigl(2(m-1)\tfrac{m}{2} + 1, \; 2(m-1)\tfrac{m}{2} + 2\Bigr) = m(m - 1) + 1 = \frac{(n+1)(n-1)}{4} + 1 = \frac{n^2 + 3}{4} > \left\lfloor \frac{n^2}{4} \right\rfloor.$$
- **Case $n \equiv 1 \pmod 4$ ($m$ odd, $m \ge 5$):** Take $p^* = \{A_1, A_{1 + (m-1)/2}\}$. Then $d_1 = d_2 = \frac{m-1}{2}$ (note $d_1 \ge 2$), $\operatorname{off}_{A1} = 3$, and $\operatorname{off}_{A2} = 0$, so
  $$N(p^*) = \min\Bigl(2m\tfrac{m-1}{2} + 1, \; 2m\tfrac{m-1}{2}\Bigr) = m(m - 1) = \frac{n^2 - 1}{4} = \left\lfloor \frac{n^2}{4} \right\rfloor.$$

In both cases $N(p^*) \ge \lfloor n^2/4 \rfloor = \frac{n^2 - 1}{4}$.

Let $w = x_1 x_2 \dots x_L \in \{a, b', c\}^*$ be any reset word for $\mathcal{A}_n$. Then $|p^* \cdot w| = 1$. Since $a$ and $b'$ are bijections and $c$ collapses **only** $\{A_1, B_1\}$ to $\{B_1\}$, there must exist an index $r \in \{1, \dots, L\}$ such that $p^* \cdot (x_1 \dots x_{r-1}) = \{A_1, B_1\}$ and $x_r = c$. Let $s \in \{0, \dots, r - 1\}$ be the **first** index such that $p_s := p^* \cdot (x_1 \dots x_s) = \{A_1, B_1\}$ (well-defined since $p_{r-1} = \{A_1, B_1\}$). For every $t \in \{0, \dots, s - 1\}$, $p_t := p^* \cdot (x_1 \dots x_t)$ is a pair of distinct states distinct from $\{A_1, B_1\}$. Applying Lemma 3(2) repeatedly gives
$$0 = N(A_1, B_1) = N(p_s) \ge N(p^*) - s,$$
so $L \ge r \ge s + 1 \ge 1 + N(p^*) \ge 1 + \frac{n^2 - 1}{4} = \frac{n^2 + 3}{4}$. $\square$

---

## 4. Computational Evidence Beyond the Lower Bound

Exhaustive subset-automaton BFS (`verify.py` Suite 3, and extended C BFS) verifies that the **actual** reset thresholds of $\mathcal{A}_n$ are even larger — matching $\frac{n^2 + n - 2}{2}$ for every tested odd $n \in \{7, 9, 11, 13, 15, 17\}$:
- $n = 7$: $\operatorname{rt}(\mathcal{A}_7) = 27 = (49 + 7 - 2)/2$ (exact match to OEIS `A332494(7)`),
- $n = 9$: $\operatorname{rt}(\mathcal{A}_9) = 44 = (81 + 9 - 2)/2$,
- $n = 11$: $\operatorname{rt}(\mathcal{A}_{11}) = 65 = (121 + 11 - 2)/2$,
- $n = 13$: $\operatorname{rt}(\mathcal{A}_{13}) = 90 = (169 + 13 - 2)/2$,
- $n = 15$: $\operatorname{rt}(\mathcal{A}_{15}) = 119 = (225 + 15 - 2)/2$,
- $n = 17$: $\operatorname{rt}(\mathcal{A}_{17}) = 152 = (289 + 17 - 2)/2$.

*(Note: $\frac{n^2+n-2}{2}$ even strictly exceeds the $n$-letter witness $\mathrsfs{V}_n$ threshold $\frac{n(n-1)}{2}$ by $n - 1$ for every odd $n \ge 7$; our proven $\frac{n^2+3}{4}$ lower bound in Section 3 is already unconditionally $\Omega(n^2)$ and suffices to refute `L331` and answer `L995`.)*
