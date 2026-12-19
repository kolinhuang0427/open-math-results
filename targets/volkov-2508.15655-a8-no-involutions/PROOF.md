# A Quadratic $\frac{1}{4} n^2 + \frac{1}{2} n - \frac{7}{4}$ Lower Bound for Binary Synchronizing Automata without Involutions (`arXiv:2508.15655v4` Item A8)

**Primary source:** M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026), §2 **Item A8** (lines 437–448), citing A. N. Trahtman (2008, Theorem 6: upper bound $(n - 1)^2$) and D. S. Ananichev (2010: prior lower bound $n + \lfloor n/2 \rfloor - 2$).

*(Scope note: This resolves the general lower-bound gap in Item A8 from linear $n + \lfloor n/2 \rfloor - 2$ to quadratic $\frac{1}{4} n^2 + \frac{1}{2} n - \frac{7}{4}$, already over a binary alphabet $|\Sigma| = 2$. Our automata have a zero state $s$ and are **not** strongly connected; whether any strongly connected involution-free synchronizing DFA has $\mathrm{rt} \ge n$ remains open.)*

---

## Theorem

For every odd integer $m \ge 3$, let $n := 2m + 1$ and define the binary complete DFA $\mathcal{I}_m = (Q, \{a, b\})$ on the state set
$$Q := T \sqcup C \sqcup \{s\}, \qquad T := \{-m, -(m - 1), \dots, -1\}, \qquad C := \{0, 1, \dots, m - 1\},$$
by
$$b(j) := \begin{cases} j + 1 & \text{if } -m \le j \le m - 2, \\ 0 & \text{if } j = m - 1, \\ s & \text{if } j = s, \end{cases}
\qquad
a(j) := \begin{cases} j & \text{if } j \in T \cup \{s\}, \\ j - m & \text{if } 0 \le j \le m - 2, \\ s & \text{if } j = m - 1. \end{cases}$$
Then:
1. $\mathcal{I}_m$ is **without involutions**: for every $q \in Q$ and every word $w \in \{a, b\}^*$, $q \cdot w^2 = q \implies q \cdot w = q$.
2. $\mathcal{I}_m$ is **synchronizing** with **exact** reset threshold
   $$\mathrm{rt}(\mathcal{I}_m) \;=\; m^2 + 2m - 1 \;=\; \frac{1}{4} n^2 + \frac{1}{2} n - \frac{7}{4}.$$

### Corollary (All $n \ge 7$)
For every integer $n \ge 7$, writing $n = 2m + 1 + r$ with $m \ge 3$ odd and $r \in \{0, 1, 2, 3\}$ (so $m = (n - 1 - r)/2 \ge (n - 4)/2$), let $\mathcal{I}_m^{(r)}$ be obtained from $\mathcal{I}_m$ by adjoining $r$ transient source states $q_r, \dots, q_1$ with $q_i \cdot a = q_i \cdot b = q_{i-1}$ for $2 \le i \le r$ and $q_1 \cdot a = q_1 \cdot b = -m$. Then $\mathcal{I}_m^{(r)}$ is a binary synchronizing DFA on $n$ states without involutions satisfying
$$\mathrm{rt}\bigl(\mathcal{I}_m^{(r)}\bigr) \;\ge\; m^2 + 2m - 1 \;=\; \tfrac{1}{4}(n - r)^2 + \tfrac{1}{2}(n - r) - \tfrac{7}{4} \;\ge\; \tfrac{1}{4} n^2 - n - 1.$$
*(Checking the exact quadratic for $r \le 3$: $m = (n - 1 - r)/2 \ge (n - 4)/2$, so $(m + 1)^2 - 2 \ge \frac{(n - 2)^2}{4} - 2 = \frac{1}{4} n^2 - n - 1$; and for every $n \ge 7$, $(m + 1)^2 - 2$ strictly exceeds $n + \lfloor n/2 \rfloor - 2$ — e.g. $n=7$: $14 > 8$; $n=8$: $14 > 10$; $n=9$: $14 > 11$; $n=10$: $14 > 13$; $n=11$: $34 > 14$! Also, for $r = 1$ ($n = 2m + 2$), $q_1$ reaches $Q(\mathcal{I}_m)$ in $1$ step; in general $\mathcal{I}_m^{(r)}$ is reset by $b^r \cdot b^m (a b^{m+1})^{m-1} a$.)*

---

## 1. Proof that $\mathcal{I}_m$ is Without Involutions

Define the projection $\rho : Q \setminus \{s\} \to \mathbb{Z}_m$ by $\rho(j) := j \bmod m$. Each fiber $\rho^{-1}(r) = \{r - m, r\}$ ($r \in \{0, \dots, m - 1\}$) has size $2$. Observe directly from the transition rules:
- $s \cdot a = s \cdot b = s$.
- For every $x \in Q \setminus \{s\}$: $x \cdot b \in Q \setminus \{s\}$ and $\rho(x \cdot b) \equiv \rho(x) + 1 \pmod m$.
- For every $x \in Q \setminus \{s\}$: either $x \cdot a = s$, or $x \cdot a \in Q \setminus \{s\}$ and $\rho(x \cdot a) \equiv \rho(x) \pmod m$.

By induction on $|w|$, for every word $w \in \{a, b\}^*$ (with $|w|_b$ occurrences of $b$) and every $x \in Q$: if $x \cdot w \ne s$, then $x \ne s$ and
$$\rho(x \cdot w) \;\equiv\; \rho(x) + |w|_b \pmod m.$$

Now suppose $q \in Q$ and $w \in \{a, b\}^*$ satisfy $q \cdot w^2 = q$.
- If $q = s$: then $q \cdot w = s = q$ since $s$ is a sink.
- If $q \ne s$: then $q \cdot w \ne s$ (otherwise $q = q \cdot w^2 = s \cdot w = s$). Hence
  $$\rho(q) = \rho(q \cdot w^2) \equiv \rho(q) + 2|w|_b \pmod m,$$
  so $2|w|_b \equiv 0 \pmod m$. Because $m$ is **odd**, $\gcd(2, m) = 1$, and therefore $|w|_b \equiv 0 \pmod m$, giving $\rho(q \cdot w) \equiv \rho(q) \pmod m$.

We now split on whether $w$ contains the letter $a$:
1. **$w$ contains no $a$ ($w = b^{|w|_b}$):** Since $b$ maps $T$ into $T \cup C$ monotonically up by $+1$ and maps $C$ to $C$, any state $x \in T$ satisfies $x \cdot b^k > x$ for all $k \ge 1$ until it enters $C$, after which it stays in $C$ forever. Thus $q \cdot b^{2|w|_b} = q$ forces either $|w|_b = 0$ (so $w = \varepsilon$ and $q \cdot w = q$) or $q \in C$. When $q \in C$ and $|w|_b \equiv 0 \pmod m$, $q \cdot w \in C$ and $\rho(q \cdot w) = \rho(q)$; since $\rho|_C$ is injective, $q \cdot w = q$.
2. **$w$ contains at least one $a$:** Write $w = u a b^d$ with $u \in \{a, b\}^*$ and $d \ge 0$. Since $a$ maps all of $Q$ into $T \cup \{s\}$, we have $(Q \setminus \{s\}) \cdot (u a) \subseteq T = [-m, -1]$. Applying $b^d$ yields $(Q \setminus \{s\}) \cdot w \subseteq \mathcal{W}_{\min(d, m)}$, where
   $$\mathcal{W}_d := [-m + d,\, d - 1] \;\;(0 \le d \le m - 1), \qquad \mathcal{W}_m := [0, m - 1] = C.$$
   *(Check by induction on $d$: for $d = 0$, $T = [-m, -1] = \mathcal{W}_0$; for $0 \le d \le m - 1$, $b$ maps $[-m + d, d - 1]$ bijectively to $[-m + d + 1, d] = \mathcal{W}_{d+1}$ since $d - 1 \le m - 2$; and $b(C) = C$.)*
   Every window $\mathcal{W}_k$ ($0 \le k \le m$) consists of $m$ **consecutive** integers, so it intersects every fiber $\rho^{-1}(r) = \{r - m, r\}$ in **at most one** (in fact, exactly one) element! Since both $q \cdot w$ and $q = (q \cdot w) \cdot w$ lie in $(Q \setminus \{s\}) \cdot w \subseteq \mathcal{W}_{\min(d, m)}$ and share the same residue $\rho(q \cdot w) = \rho(q)$, we conclude $q \cdot w = q$.

*(Corollary extension: in $\mathcal{I}_m^{(r)}$, every transient state $q_i$ satisfies $q_i \cdot w \ne q_i$ for every non-empty word $w$, since both $a$ and $b$ strictly decrease the index $i$ and enter $Q(\mathcal{I}_m)$, which is closed under $\{a, b\}$. Thus $q \cdot w^2 = q$ implies either $w = \varepsilon$ or $q \in Q(\mathcal{I}_m)$, where the result above applies.)* $\square$

---

## 2. Upper Bound: $\mathrm{rt}(\mathcal{I}_m) \le m^2 + 2m - 1$

Consider the word $W := b^m (a b^{m+1})^{m-1} a$, of length
$$|W| = m + (m - 1)(m + 2) + 1 = m^2 + 2m - 1.$$
1. Since $b^m$ maps $[-m, -1] \to [0, m - 1]$ and fixes $C$ setwise, $Q \cdot b^m = C \cup \{s\} = \{0, 1, \dots, m - 1, s\}$.
2. We prove by induction on $t \in \{0, 1, \dots, m - 1\}$ that $Q \cdot b^m (a b^{m+1})^t = \{t, t + 1, \dots, m - 1, s\}$.
   - Base $t = 0$: established in step 1.
   - Step $t \to t + 1$ ($0 \le t \le m - 2$): $a$ maps $\{t, \dots, m - 2\} \mapsto \{t - m, \dots, -2\}$, $m - 1 \mapsto s$, and $s \mapsto s$. Then $b^{m+1}$ shifts every integer $j \in [t - m, -2]$ by $+(m + 1)$ to $j + m + 1 \in [t + 1, m - 1]$ (since every intermediate value stays $\le m - 2$ before the final step, never wrapping past $m - 1$!), and fixes $s$. Thus the image is $\{t + 1, \dots, m - 1, s\}$.
3. At $t = m - 1$, $Q \cdot b^m (a b^{m+1})^{m-1} = \{m - 1, s\}$, and applying $a$ sends both $m - 1$ and $s$ to $s$.

Hence $Q \cdot W = \{s\}$ and $\mathrm{rt}(\mathcal{I}_m) \le m^2 + 2m - 1$. $\square$

---

## 3. Lower Bound: $\mathrm{rt}(\mathcal{I}_m) \ge m^2 + 2m - 1$

For every state $x \in Q \setminus \{s\} = [-m, m - 1]$, define
$$\delta(x) := m - 1 - x \;\in\; \{0, 1, \dots, 2m - 1\}.$$
For every subset $S \subseteq Q$, let $R(S) := \{\rho(x) : x \in S \setminus \{s\}\} \subseteq \mathbb{Z}_m$ be the set of surviving fibers, and set $K(S) := |R(S)|$. For each $r \in R(S)$, define the fiber distance
$$d_S(r) := \max_{x \in S \cap \rho^{-1}(r)} \delta(x) = \begin{cases} 2m - 1 - r & \text{if } r - m \in S, \\ m - 1 - r & \text{if } r - m \notin S \text{ (so only } r \in S\text{)}. \end{cases}$$
Define the potential $\Phi : 2^Q \to \mathbb{N}$ by
$$\Phi(S) := \begin{cases}
0 & \text{if } S \setminus \{s\} = \emptyset, \\
\bigl(K(S) - 1\bigr)(m + 2) + \min_{r \in R(S)} d_S(r) + 1 & \text{if } S \setminus \{s\} \ne \emptyset.
\end{cases}$$

Observe:
- On $S = Q$: $R(Q) = \mathbb{Z}_m$ ($K(Q) = m$), and $r - m \in Q$ for every $r \in \mathbb{Z}_m$, so $d_Q(r) = 2m - 1 - r$ has minimum $d_Q(m - 1) = m$. Thus
  $$\Phi(Q) = (m - 1)(m + 2) + m + 1 = m^2 + 2m - 1.$$
- Since $s$ is a sink, any reset word sends $Q$ to $\{s\}$, and $\Phi(\{s\}) = 0$.

### Lemma ($1$-Lipschitzness on ALL subsets of $Q$)
For every subset $S \subseteq Q$ and every letter $c \in \{a, b\}$, $\Phi(S \cdot c) \ge \Phi(S) - 1$.

**Proof.** If $S \setminus \{s\} = \emptyset$, then $\Phi(S) = 0$ and $\Phi(S \cdot c) = 0 > -1$. Assume $S \setminus \{s\} \ne \emptyset$ (so $K(S) \ge 1$).

1. **Letter $b$:** Since $b$ maps $Q \setminus \{s\}$ into $Q \setminus \{s\}$ and shifts $\rho$ bijectively by $+1 \pmod m$, we have $R(S \cdot b) = \{(r + 1) \bmod m : r \in R(S)\}$ and $K(S \cdot b) = K(S) \ge 1$. For each $r \in R(S)$, writing $r' := (r + 1) \bmod m$:
   - If $0 \le r \le m - 2$: for every $x \in \rho^{-1}(r) = \{r - m, r\}$, we have $x \cdot b = x + 1$, so $\delta(x \cdot b) = \delta(x) - 1$, hence $d_{S \cdot b}(r') = d_S(r) - 1$.
   - If $r = m - 1$ and $-1 \notin S$: then $d_S(m - 1) = \delta(m - 1) = 0$, and $d_{S \cdot b}(0) \ge 0 > d_S(m - 1) - 1$.
   - If $r = m - 1$ and $-1 \in S$: then $d_S(m - 1) = \delta(-1) = m$, while $(-1) \cdot b = 0 \in (S \cdot b) \cap \rho^{-1}(0)$ gives $d_{S \cdot b}(0) \ge \delta(0) = m - 1 = d_S(m - 1) - 1$.

   Thus $d_{S \cdot b}(r') \ge d_S(r) - 1$ for every $r \in R(S)$, so $\min_{r' \in R(S \cdot b)} d_{S \cdot b}(r') \ge \min_{r \in R(S)} d_S(r) - 1$, and $\Phi(S \cdot b) \ge \Phi(S) - 1$.

2. **Letter $a$:** For each $r \in R(S)$ with $0 \le r \le m - 2$, both states in $\rho^{-1}(r) = \{r - m, r\}$ map under $a$ to $r - m$, so $r \in R(S \cdot a)$ and
   $$d_{S \cdot a}(r) = \delta(r - m) = 2m - 1 - r \ge \max\bigl(d_S(r),\, m + 1\bigr).$$
   For $r = m - 1$ (if present in $R(S)$):
   - **If $-1 \in S$:** then $(-1) \cdot a = -1$, so $m - 1 \in R(S \cdot a)$ and $d_{S \cdot a}(m - 1) = \delta(-1) = m = d_S(m - 1)$. Hence (both when $m - 1 \notin R(S)$ and when $-1 \in S$) we have $R(S \cdot a) = R(S)$ and $d_{S \cdot a}(r) \ge d_S(r)$ for every $r \in R(S)$, giving $\Phi(S \cdot a) \ge \Phi(S) > \Phi(S) - 1$.
   - **If $-1 \notin S$ and $m - 1 \in R(S)$:** then $d_S(m - 1) = \delta(m - 1) = 0$, so $\min_{r \in R(S)} d_S(r) = 0$ and $\Phi(S) = (K(S) - 1)(m + 2) + 1$.
     - If $K(S) = 1$: then $\Phi(S) = 1$ and $\Phi(S \cdot a) = 0 = \Phi(S) - 1$.
     - If $K(S) \ge 2$: then $R(S \cdot a) = R(S) \setminus \{m - 1\} \subseteq \{0, \dots, m - 2\}$ has size $K(S) - 1 \ge 1$, and every $r \in R(S \cdot a)$ satisfies $d_{S \cdot a}(r) \ge m + 1$. Thus
       $$\Phi(S \cdot a) \ge (K(S) - 2)(m + 2) + (m + 1) + 1 = (K(S) - 1)(m + 2) = \Phi(S) - 1. \qquad \square$$

Consequently, for any reset word $w = c_1 \cdots c_T$ of $\mathcal{I}_m$,
$$0 = \Phi(\{s\}) = \Phi(Q \cdot w) \ge \Phi(Q) - T = (m^2 + 2m - 1) - T,$$
so $T \ge m^2 + 2m - 1$. Combined with §2, $\mathrm{rt}(\mathcal{I}_m) = m^2 + 2m - 1 = \frac{1}{4} n^2 + \frac{1}{2} n - \frac{7}{4}$. $\square$

*(Remark on the Corollary: for any $r \in \{0, 1, 2, 3\}$, since $Q(\mathcal{I}_m) \subseteq Q(\mathcal{I}_m^{(r)})$ is closed under $\{a, b\}$, every reset word of $\mathcal{I}_m^{(r)}$ must reset $Q(\mathcal{I}_m)$ and hence has length $\ge m^2 + 2m - 1$. And $b^r W$ resets $\mathcal{I}_m^{(r)}$ to $\{s\}$ since $Q(\mathcal{I}_m^{(r)}) \cdot b^r \subseteq Q(\mathcal{I}_m)$.)*

---

## 4. Verification

Run `.venv/bin/python -B -W error -u targets/volkov-2508.15655-a8-no-involutions/verify.py` (pure Python stdlib, exact integer arithmetic, zero floats). It checks:
1. Full transition-monoid involution-freeness check (`no even cycles in ANY f ∈ M(I_m)`) for $\mathcal{I}_3$ ($n = 7$, $|M| = 160$) and $\mathcal{I}_3^{(1)}$ ($n = 8$, $|M| = 212$), plus direct verification of the single-element-per-fiber window lemma $\mathcal{W}_d$ for $m = 3, 5, 7, 9, 11, 13$.
2. Exact verification of the $1$-Lipschitz lemma $\Phi(S \cdot c) \ge \Phi(S) - 1$ on **all** reachable subsets of $\mathcal{I}_m$ for $m = 3, 5, 7$ (and random $10{,}000$ arbitrary subsets $S \subseteq Q$ for $m = 3, 5, 7, 9, 11$).
3. Exact verification of the reset word $W = b^m (a b^{m+1})^{m-1} a$ and exact formula $m^2 + 2m - 1 = (n^2 + 2n - 7)/4$ for odd $m = 3, 5, \dots, 41$ ($n = 7 \dots 83$), plus full subset BFS confirming $\mathrm{rt}(\mathcal{I}_m) = m^2 + 2m - 1$ for $m = 3, 5, 7$.
4. Exact verification of Corollary $\mathcal{I}_m^{(r)}$ for every $n = 7 \dots 40$ (strictly beating Ananichev 2010's $n + \lfloor n/2 \rfloor - 2$ and satisfying $4 \cdot \mathrm{lb} \ge n^2 - 4n - 4$).
