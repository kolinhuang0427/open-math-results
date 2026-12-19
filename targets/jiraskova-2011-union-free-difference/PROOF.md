# Proof: Exact Nondeterministic State Complexity $m 2^n$ of the Difference of Two Union-Free Regular Languages

**Target:** Conjecture of G. Jirásková and T. Masopust, *"Complexity in Union-Free Regular Languages"*, *International Journal of Foundations of Computer Science* 22(7):1639–1653 (2011), `doi:10.1142/S0129054111008933` (prelim. *DLT 2010*, LNCS 6224, `doi:10.1007/978-3-642-14455-4_24`), §5 Conclusions, p. 1652:
> *"We conjecture that for the difference of two union-free languages, nfa's need $m 2^n$ states."*

---

## 1. Preliminaries

Let $\Sigma$ be a finite alphabet, and let $w \in \Sigma^*$. For $\sigma \in \Sigma$, write $|w|_\sigma$ for the number of occurrences of $\sigma$ in $w$. A (single-initial-state) **NFA** is a tuple $A = (Q, \Sigma, \delta, s, F)$ with $\delta : Q \times \Sigma \to 2^Q$, extended to subsets $S \subseteq Q$ and words $w \in \Sigma^*$ by $S \cdot \sigma := \bigcup_{q \in S} \delta(q, \sigma)$, $S \cdot \varepsilon := S$, and $S \cdot (w\sigma) := (S \cdot w) \cdot \sigma$. Its accepted language is $L(A) = \{w \in \Sigma^* : (\{s\} \cdot w) \cap F \ne \emptyset\}$. We write $\mathrm{nsc}(M)$ for the minimum number of states in any single-initial-state NFA accepting $M$.

A regular expression is **union-free** if it does not use the union operator $+$. A regular language is **union-free** if it is denoted by a union-free regular expression. A path $p_0, p_1, \dots, p_t$ ($t \ge 0$) in an NFA $A$ (with a single accepting state $f$) is **accepting cycle-free** if $p_t = f$ and $p_i \ne p_j$ for all $0 \le i < j \le t$. An NFA $A$ is a **one-cycle-free-path (`1cfp`) NFA** if it has a single accepting state and from every state $q \in Q$ there is a unique accepting cycle-free path (by Nagy 2004, cited in JM11 p. 1641, the languages accepted by `1cfp` NFAs are precisely the union-free regular languages).

Recall the standard **fooling-set lemma** (Birget 1992; JM11 Lemma 2): if $\mathcal{F} = \{(x_\alpha, y_\alpha) : \alpha \in I\}$ satisfies
- **(F1)** $x_\alpha y_\alpha \in M$ for all $\alpha \in I$, and
- **(F2)** for all distinct $\alpha, \beta \in I$, either $x_\alpha y_\beta \notin M$ or $x_\beta y_\alpha \notin M$,

then every NFA (even with multiple initial states) accepting $M$ has at least $|I|$ states, so $\mathrm{nsc}(M) \ge |I|$.

---

## 2. Main Theorem

**Theorem 1.** *Let $m \ge 1$ and $n \ge 1$ be integers. Let $K$ and $L$ be union-free regular languages over a finite alphabet $\Sigma$ accepted by an $m$-state and an $n$-state `1cfp` NFA, respectively. Then*
$$\mathrm{nsc}(K \setminus L) \le m 2^n,$$
*and this bound is met for all $m \ge 1$ and $n \ge 1$ whenever $|\Sigma| \ge 3$. In fact, the witness $K_m$ is accepted by a deterministic `1cfp` automaton (deterministic union-free), and $\mathrm{nsc}(K_m \setminus L_n) = m 2^n$ even against NFAs with multiple initial states.*

*Proof.*

### Step 1: Upper bound.

Given an $m$-state NFA $A_K = (Q_K, \Sigma, \delta_K, s_K, F_K)$ for $K$ and an $n$-state NFA $A_L = (Q_L, \Sigma, \delta_L, s_L, F_L)$ for $L$, let $D_L^c = (2^{Q_L}, \Sigma, \delta_L', \{s_L\}, \{S \subseteq Q_L : S \cap F_L = \emptyset\})$ be the complemented subset DFA accepting $L^c$ (with $2^n$ states and $\delta_L'(S, \sigma) := S \cdot \sigma$). The product NFA $P = (Q_K \times 2^{Q_L}, \Sigma, \delta_P, (s_K, \{s_L\}), F_K \times \{S \subseteq Q_L : S \cap F_L = \emptyset\})$ with
$$\delta_P((p, S), \sigma) := \{(p', \delta_L'(S, \sigma)) : p' \in \delta_K(p, \sigma)\}$$
has $m 2^n$ states and accepts $K \cap L^c = K \setminus L$. (For any $w \in \Sigma^*$, by induction on $|w|$, $\delta_P((s_K, \{s_L\}), w) = (\{s_K\} \cdot w) \times \{\{s_L\} \cdot w\}$, which intersects $F_P$ iff $w \in K$ and $w \notin L$.) Hence $\mathrm{nsc}(K \setminus L) \le m 2^n$.

### Step 2: Ternary union-free witnesses $K_m$ and $L_n$.

Assume $\Sigma \supseteq \{a, b, c\}$; we define the witnesses over $\Sigma_3 := \{a, b, c\}$.

1. **Automaton $A_{K,m}$:** Let $Q_K = \{0, 1, \dots, m - 1\}$, initial state $0$, unique accepting state $m - 1$, and transitions:
   - $p \cdot a = \{p\}$ and $p \cdot b = \{p\}$ for all $p \in Q_K$;
   - $p \cdot c = \{(p + 1) \bmod m\}$ for all $p \in Q_K$.

   *(Note: $A_{K,m}$ is a complete DFA, so $K_m := L(A_{K,m})$ is deterministic union-free.)*
   - **Accepted language:** $K_m = \{w \in \Sigma_3^* : |w|_c \equiv m - 1 \pmod m\}$.
   - **`1cfp` check:** From any $p \in Q_K$, the only non-self-loop outgoing transition is $p \xrightarrow{c} (p + 1) \bmod m$. In any cycle-free path from $p$ to $m - 1$, we can never leave $m - 1$ (since returning to $m - 1$ creates a cycle) and can never take a self-loop, so the unique accepting cycle-free path from $p$ is $p, p + 1, \dots, m - 1$. (Directly, $K_m$ is also denoted by the union-free expression $((a^* b^*)^* c)^{m-1}(((a^* b^*)^* c)^m)^*(a^* b^*)^*$.)

2. **Automaton $A_{L,n}$ (JM11 Theorem 6(7)):** Let $Q_L = \{0, 1, \dots, n - 1\}$, initial state $0$, unique accepting state $n - 1$, and transitions:
   - $q \cdot a = \{q + 1\}$ for $0 \le q \le n - 2$, and $(n - 1) \cdot a = \emptyset$;
   - $q \cdot b = \{0, q\}$ for all $q \in Q_L$;
   - $q \cdot c = \{q\}$ for $0 \le q \le n - 2$, and $(n - 1) \cdot c = Q_L$.

   Let $L_n := L(A_{L,n})$.
   - **`1cfp` check:** From $n - 1$, the empty path of length $0$ is the unique accepting cycle-free path. From any $q \in \{0, \dots, n - 2\}$, consider any accepting cycle-free path $p_0, p_1, \dots, p_t$ with $p_0 = q$ and $p_t = n - 1$. Every transition leaving a state $r \in \{0, \dots, n - 2\}$ either is a self-loop (forbidden by cycle-freeness), goes to $0$, or goes to $r + 1$. Thus the path cannot visit $0$ at any index $s \ge 1$: if it did, it could never visit $0$ again, so from $p_s = 0$ to $p_t = n - 1$ it would have to step by $+1$ each time, visiting $0, 1, \dots, q, \dots, n - 1$, which revisits $q$ (contradicting cycle-freeness if $q > 0$, and revisiting $0$ if $q = 0$). Hence every step must increment by $+1$, so $q, q + 1, \dots, n - 1$ is the unique accepting cycle-free path (with unique edge label $a$ at each step). By Nagy's theorem (JM11 p. 1641), $L_n$ is union-free. *(If $\Sigma \supsetneq \Sigma_3$, add no transitions on extra symbols in $\Sigma \setminus \Sigma_3$; the `1cfp` property is unchanged and $K_m \setminus L_n$ is unchanged.)*

*(Check boundary cases: when $m = 1$, $K_1 = \Sigma_3^*$ and $A_{K,1}$ has 1 state with self-loops on $a, b, c$; when $n = 1$, $Q_L = \{0\}$, $0 \cdot a = \emptyset$, $0 \cdot b = 0 \cdot c = \{0\}$, so $L_1 = \{b, c\}^*$ and $A_{L,1}$ has 1 state, trivially `1cfp`.)*

### Step 3: Reachability strings $x_S$ and distinguishing strings $y_S$ for $A_{L,n}$.

1. **Reachability strings $x_S \in \{a, b\}^*$ (JM11 Theorem 2):** For every subset $S \subseteq Q_L$, we define $x_S \in \{a, b\}^*$ such that $\{0\} \cdot x_S = S$ in $A_{L,n}$:
   - $x_\emptyset := a^n$ (since $\{0\} \cdot a^n = \emptyset$);
   - for $S = \{i\}$ ($0 \le i \le n - 1$), $x_{\{i\}} := a^i$ (since $\{0\} \cdot a^i = \{i\}$);
   - for $S = \{i_1, i_2, \dots, i_k\}$ with $0 \le i_1 < i_2 < \dots < i_k \le n - 1$ and $k \ge 2$, set $S' := \{i_2 - i_1, i_3 - i_1, \dots, i_k - i_1\}$ (of size $k - 1$, non-empty, contained in $Q_L$) and define $x_S := x_{S'} b a^{i_1}$.

   By induction on $|S|$: since $S'$ is non-empty, $S' \cdot b = \{0\} \cup S' = \{0, i_2 - i_1, \dots, i_k - i_1\}$. Because $i_k \le n - 1$, every element $r \in S' \cdot b$ satisfies $r + i_1 \le n - 1$, so $(S' \cdot b) \cdot a^{i_1} = \{i_1, i_2, \dots, i_k\} = S$. Notice also $|x_S|_c = 0$ for all $S \subseteq Q_L$.

2. **Complement strings $y_S \in \{a, c\}^*$ (JM11 Theorem 6(7)):** Put $E := \{0, 1, \dots, n - 2\}$ (when $n = 1$, $E = \emptyset$). For every subset $T \subseteq Q_L$:
   - if $T = E$, set $y_T := c$;
   - if $T \ne E$, set $y_T := y_1 y_2 \cdots y_n$, where for each $t \in \{1, \dots, n\}$:
     $$y_t := \begin{cases} a & \text{if } n - t \in T, \\ ca & \text{if } n - t \notin T. \end{cases}$$

**Lemma 1.** *For all $n \ge 1$ and all $S, T \subseteq Q_L$:*
1. *$n - 1 \notin S \cdot y_S$ (in $A_{L,n}$).*
2. *If $S \ne T$, then either $n - 1 \in S \cdot y_T$ or $n - 1 \in T \cdot y_S$.*

*Proof of Lemma 1.*
1. If $S = E$, then $n - 1 \notin E$, so $E \cdot c = E \not\ni n - 1$. Now suppose $S \ne E$, and let $S_0 := S$ and $S_t := S_{t-1} \cdot y_t$ for $1 \le t \le n$. We prove by induction on $t \in \{0, 1, \dots, n\}$ that $S_t = \{q + t : q \in S,\; q + t \le n - 1\}$. The base $t = 0$ holds. For $t \ge 1$:
   - If $n - t \in S$, then $y_t = a$, and $S_{t-1} \cdot a = \{r + 1 : r \in S_{t-1},\; r \le n - 2\} = \{q + t : q \in S,\; q + t \le n - 1\}$.
   - If $n - t \notin S$, then by the induction hypothesis $n - 1 \notin S_{t-1}$ (since $q + (t - 1) = n - 1 \iff q = n - t$). Because $c$ acts as the identity on $E = Q_L \setminus \{n - 1\}$, we have $S_{t-1} \cdot c = S_{t-1}$, so $S_{t-1} \cdot y_t = S_{t-1} \cdot (ca) = S_{t-1} \cdot a = \{q + t : q \in S,\; q + t \le n - 1\}$.

   At $t = n$, every $q \in S$ has $q + n \ge n > n - 1$, so $S \cdot y_S = S_n = \emptyset \not\ni n - 1$.

2. Let $S, T \subseteq Q_L$ with $S \ne T$. By symmetry, assume without loss of generality that $S \setminus T \ne \emptyset$, and fix $j_0 \in S \setminus T$.
   - **Case $T = E$:** Then $S \setminus E \subseteq \{n - 1\}$, so $j_0 = n - 1 \in S$. Hence $S \cdot y_T = S \cdot c = Q_L \ni n - 1$.
   - **Case $T \ne E$:** We claim $E \setminus T \ne \emptyset$. Indeed, if $E \subseteq T$, then since $T \ne E$ we must have $T = Q_L$, contradicting $S \setminus T \ne \emptyset$. (Note this also covers $n = 1$, where $E = \emptyset$ and $T \ne E$ forces $T = Q_L$.) So $n \ge 2$ and $j_1 := \min(E \setminus T)$ is well defined, with $0 \le j_1 \le n - 2$. Moreover, **$j_1 \le j_0$**: if $j_0 = n - 1$ then $j_1 \le n - 2 < j_0$, and if $j_0 \le n - 2$ then $j_0 \in E \setminus T$ so $j_1 \le j_0$.

     Write $y_T = y_1 \cdots y_n$, and let $S_0 := S$ and $S_t := S_{t-1} \cdot y_t$ for $1 \le t \le n$. Observe that for every $R \subseteq Q_L$ and every $t \in \{1, \dots, n\}$, we have $R \subseteq R \cdot c$, so $\{r + 1 : r \in R,\; r \le n - 2\} \subseteq R \cdot y_t$. Put $t_0 := n - j_0 \in \{1, \dots, n\}$ and $t_1 := n - j_1 \in \{2, \dots, n\}$; note $1 \le t_0 \le t_1 \le n$.
     - By induction on $t \in \{0, \dots, t_0 - 1\}$, $j_0 + t \in S_t$ (since $j_0 + t \le j_0 + (t_0 - 1) = n - 1$). In particular, $n - 1 \in S_{t_0 - 1}$.
     - Since $j_0 = n - t_0 \notin T$, we have $y_{t_0} = ca$, so $S_{t_0} = (S_{t_0 - 1} \cdot c) \cdot a = Q_L \cdot a = \{1, 2, \dots, n - 1\}$.
     - Next, by induction on $t \in \{t_0, \dots, t_1 - 1\}$, we have $\{t - t_0 + 1, \dots, n - 1\} \subseteq S_t$. (The base $t = t_0$ is $S_{t_0} = \{1, \dots, n - 1\}$, and each step $y_{t+1}$ shifts every element $\le n - 2$ up by $+1$.) For $t = t_1 - 1$, since $t_1 - 1 - t_0 + 1 = t_1 - t_0 = j_0 - j_1 \le j_0 \le n - 1$, this set contains $n - 1$; hence $n - 1 \in S_{t_1 - 1}$.
     - Since $j_1 = n - t_1 \notin T$, we have $y_{t_1} = ca$, so $S_{t_1} = (S_{t_1 - 1} \cdot c) \cdot a = Q_L \cdot a = \{1, 2, \dots, n - 1\}$.
     - Finally, by minimality of $j_1$ in $E \setminus T$, every $j \in \{0, \dots, j_1 - 1\}$ lies in $T$, so $y_{t_1 + 1} \cdots y_n = a^{j_1}$. Since $0 \le j_1 \le n - 2$, we have $n - 1 - j_1 \in \{1, \dots, n - 1\} = S_{t_1}$, and therefore $n - 1 = (n - 1 - j_1) + j_1 \in S_{t_1} \cdot a^{j_1} = S_n = S \cdot y_T$. $\square$

### Step 4: Fooling set of size $m 2^n$ for $K_m \setminus L_n$.

For every $i \in \{0, 1, \dots, m - 1\}$ and every $S \subseteq Q_L$, set $r_S := |y_S|_c$ and define:
$$x_{i, S} := c^i x_S, \qquad y_{i, S} := y_S c^{p(i, S)}, \quad \text{where } p(i, S) := (m - 1 - i - r_S) \bmod m \in \{0, \dots, m - 1\}.$$

Consider $\mathcal{F} := \{(x_{i, S}, y_{i, S}) : 0 \le i \le m - 1,\; S \subseteq Q_L\}$, which has size $m 2^n$. Notice that in $A_{L,n}$, $0 \cdot c = \{0\}$ (when $n \ge 2$) and $0 \cdot c = \{0\}$ (when $n = 1$), so $\{0\} \cdot c^i = \{0\}$ for all $i \ge 0$, and hence $\{0\} \cdot x_{i, S} = \{0\} \cdot x_S = S$. Moreover, for any $R \subseteq Q_L$ and any $p \ge 0$, since $c$ acts as the identity on $E$ and maps $n - 1$ to $Q_L \ni n - 1$, we have:
$$n - 1 \in R \cdot c^p \iff n - 1 \in R.$$

- **(F1):** For every $(i, S)$, we have $|x_{i, S} y_{i, S}|_c = i + |x_S|_c + r_S + p(i, S) = i + r_S + ((m - 1 - i - r_S) \bmod m) \equiv m - 1 \pmod m$, so $x_{i, S} y_{i, S} \in K_m$. Meanwhile, $\{0\} \cdot (x_{i, S} y_{i, S}) = (S \cdot y_S) \cdot c^{p(i, S)}$. By Lemma 1(1), $n - 1 \notin S \cdot y_S$, so $n - 1 \notin (S \cdot y_S) \cdot c^{p(i, S)}$, i.e., $x_{i, S} y_{i, S} \notin L_n$. Thus $x_{i, S} y_{i, S} \in K_m \setminus L_n$.
- **(F2):** Let $(i, S) \ne (j, T)$.
  - **If $S = T$ and $i \ne j$:** Then $r_S = r_T$ and $p(j, S) = (m - 1 - j - r_S) \bmod m$, so
    $$|x_{i, S} y_{j, S}|_c = i + r_S + p(j, S) \equiv m - 1 + (i - j) \not\equiv m - 1 \pmod m$$
    (since $0 < |i - j| < m$). Thus $x_{i, S} y_{j, S} \notin K_m$, and hence $x_{i, S} y_{j, S} \notin K_m \setminus L_n$.
  - **If $S \ne T$:** By Lemma 1(2), either $n - 1 \in S \cdot y_T$ or $n - 1 \in T \cdot y_S$. In the first case, $n - 1 \in (S \cdot y_T) \cdot c^{p(j, T)} = \{0\} \cdot (x_{i, S} y_{j, T})$, so $x_{i, S} y_{j, T} \in L_n$ and hence $x_{i, S} y_{j, T} \notin K_m \setminus L_n$; in the second case, symmetrically, $x_{j, T} y_{i, S} \in L_n$ and hence $x_{j, T} y_{i, S} \notin K_m \setminus L_n$.

By the fooling-set lemma, $\mathrm{nsc}(K_m \setminus L_n) \ge m 2^n$ (even for NFAs with multiple initial states). Combined with Step 1, $\mathrm{nsc}(K_m \setminus L_n) = m 2^n$. $\blacksquare$

---

## 3. Remarks and Verification

- **Remark (`m = 1` and `|\Sigma| = 2`):** Setting $m = 1$ gives $K_1 = \Sigma_3^*$, recovering `JM11` Theorem 6(7) ($\mathrm{nsc}(L_n^c) = 2^n$ for ternary union-free languages). Whether $m 2^n$ is attainable over a binary alphabet $|\Sigma| = 2$ (already open for $m = 1$ in `JM11`) is not addressed here.
- **Verification (`verify.py`, pure integer, `0` floats, `0` `ast.Div`, `.venv/bin/python -B -W error -u`):**
  1. Exhaustively verifies the `1cfp` property of $A_{K,m}$ and $A_{L,n}$ (every state has literally `1` simple path to the unique accepting state) for $1 \le m, n \le 6$.
  2. Verifies the explicit union-free regular expression equivalence for $K_m$ (all words up to length 8 for $m = 1..4$).
  3. Verifies Lemma 1(1) and Lemma 1(2) exhaustively for all $n \in \{1, 2, 3, 4, 5\}$ and all pairs $(S, T) \in 2^{Q_L} \times 2^{Q_L}$.
  4. Verifies the exact fooling-set conditions (F1) and (F2) on all $m 2^n$ word pairs $(x_{i,S}, y_{i,S})$ for all $1 \le m \le 5, 1 \le n \le 4$ (up to $5 \cdot 2^4 = 80$ pairs, $3160$ cross-pairs, plus $(m, n) = (2, 5)$ with $64$ pairs).
  5. Verifies the product upper bound automaton $P = A_{K,m} \times D_{L,n}^c$ accepts $K_m \setminus L_n$ with exactly $m 2^n$ states.
