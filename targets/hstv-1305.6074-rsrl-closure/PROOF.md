# Proof: General RSRLs Are Not Closed under Intersection, Difference, or Symmetric Difference

**Theorem.** Let $\Sigma = \{a, b, c\}$. There exist two rational sets of regular languages (RSRLs) $\mathcal{R}_1, \mathcal{R}_2$ over $\Sigma$ (in the exact sense of `arXiv:1305.6074v1`, Definition `\ref{def:rational-set}`) such that **none** of the three sets
$$\mathcal{R}_1 \cap \mathcal{R}_2, \qquad \mathcal{R}_1 - \mathcal{R}_2, \qquad \mathcal{R}_1 \Delta \mathcal{R}_2$$
is a rational set of regular languages over $\Sigma$.

Consequently, all three open entries (`?`) in the "General" column of `Theorem \ref{thm:closure-properties}` (`include/closure.tex` L139, L143, L146) are **not closed (`-`)**.

*(Note: By the "Unifying Alphabets" remark in `include/closure.tex` L191–211, $\mathcal{R}_1$ and $\mathcal{R}_2$ can equivalently be presented over a single unified alphabet $\Delta = \{\alpha, \beta, \gamma, \delta\}$ and a single regular language substitution $\varphi_0$, with $K_1 = \alpha^+ \beta^+$ and $K_2 = \gamma^+ \delta^+$. Thus non-closure holds both with independent substitutions and with a fixed shared substitution.)*

---

## 1. Construction of $\mathcal{R}_1$ and $\mathcal{R}_2$

Let $\Sigma = \{a, b, c\}$ and define the regular language
$$I := \Sigma^* \setminus (\{a, b\}^* \cup \{c\}^*) = \{ w \in \Sigma^* \mid (|w|_a + |w|_b \ge 1) \land (|w|_c \ge 1) \}.$$
Here $|w|_\sigma$ denotes the number of occurrences of symbol $\sigma \in \Sigma$ in $w$.

**Observation 1 (Two-sided ideal).** $I$ is a two-sided ideal of $\Sigma^*$: for all $x, y \in \Sigma^*$ and $w \in I$, we have $xwy \in I$. Indeed, $xwy$ contains every symbol occurring in $w$, so it contains both a symbol from $\{a, b\}$ and the symbol $c$. Moreover, $I$ is regular because $\{a, b\}^*$ and $\{c\}^*$ are regular and regular languages are closed under union and complement.

**Lemma 1 (Ideal projection).** For any $k \ge 1$ and any languages $X_1, \dots, X_k \subseteq \Sigma^*$,
$$(X_1 \cdots X_k) \setminus I = \bigl((X_1 \setminus I) \cdots (X_k \setminus I)\bigr) \setminus I.$$
In particular, if $w = x_1 \cdots x_k \notin I$ with $x_q \in X_q$ for all $1 \le q \le k$, then $x_q \in X_q \setminus I$ for all $1 \le q \le k$.

*Proof.* If $x_q \in I$ for some $q$, then $x_1 \cdots x_k \in \Sigma^* I \Sigma^* \subseteq I$ by Observation 1, a contradiction. Hence every factorization $w = x_1 \cdots x_k$ of $w \notin I$ with $x_q \in X_q$ has $x_q \in X_q \setminus I$ for all $q$. The reverse inclusion is immediate since $X_q \setminus I \subseteq X_q$. $\square$

Also note that for any subsets $P, Q \subseteq a^* \cup c^*$:
$$(P \cdot Q) \setminus I \subseteq a^* \cup c^*.$$
Indeed, for $x \in P$ and $y \in Q$, if both $x$ and $y$ are in $a^*$ then $xy \in a^*$; if both are in $c^*$ then $xy \in c^*$; otherwise one contains $a$ and the other contains $c$, so $xy \in I$. By induction, for any $P_1, \dots, P_k \subseteq a^* \cup c^*$, we have $(P_1 \cdots P_k) \setminus I \subseteq a^* \cup c^*$.

Now define four regular languages over $\Sigma$:
$$A := I \cup \{a, c, \varepsilon\}, \qquad B := I \cup \{b, \varepsilon\}, \qquad C := I \cup \{a, \varepsilon\}, \qquad D := I \cup \{b, c, \varepsilon\}.$$
Define two RSRLs $\mathcal{R}_1 = (K_1, \varphi_1)$ and $\mathcal{R}_2 = (K_2, \varphi_2)$ (with $K_i \subseteq \Delta_i^+$ regular, as required by Definition `\ref{def:rational-set}`):
- $\Delta_1 = \{\alpha, \beta\}$, $K_1 = \alpha^+ \beta^+$, $\varphi_1(\alpha) = A$, $\varphi_1(\beta) = B$.
- $\Delta_2 = \{\gamma, \delta\}$, $K_2 = \gamma^+ \delta^+$, $\varphi_2(\gamma) = C$, $\varphi_2(\delta) = D$.

For all integers $m, n, r \ge 1$, define the regular language
$$L(m, n, r) := I \cup \{ a^i b^j \mid 0 \le i \le m,\; 0 \le j \le n \} \cup \{ c^k \mid 0 \le k \le r \}.$$

**Lemma 2 (Exact characterization of $\mathcal{R}_1$ and $\mathcal{R}_2$).**
1. For all $m, n \ge 1$, $A^m B^n = L(m, n, m)$ and $C^m D^n = L(m, n, n)$.
2. For all $m, n, r, m', n', r' \ge 1$, $L(m, n, r) = L(m', n', r') \iff (m, n, r) = (m', n', r')$.
3. Consequently:
   - $\mathcal{R}_1 = \{ L(m, n, m) \mid m, n \ge 1 \}$ and $\mathcal{R}_2 = \{ L(m, n, n) \mid m, n \ge 1 \}$.
   - $\mathcal{R}_1 \cap \mathcal{R}_2 = \{ L(n, n, n) \mid n \ge 1 \}$.
   - $\mathcal{R}_1 - \mathcal{R}_2 = \{ L(m, n, m) \mid m, n \ge 1,\; m \ne n \}$.
   - $\mathcal{R}_1 \Delta \mathcal{R}_2 = \{ L(m, n, m) \mid m, n \ge 1,\; m \ne n \} \cup \{ L(m, n, n) \mid m, n \ge 1,\; m \ne n \}$.

*Proof.*
1. By induction on $m \ge 1$, we first show $A^m = I \cup \{a^i \mid 0 \le i \le m\} \cup \{c^k \mid 0 \le k \le m\}$. The base case $m = 1$ holds by definition. For the inductive step, every product involving $I$ belongs to $I$, and conversely $I = I \cdot \{\varepsilon\} \subseteq A^m A$. Outside $I$, Lemma 1 yields
   $$A^{m+1} \setminus I = \bigl((\{a^i \mid 0 \le i \le m\} \cup \{c^k \mid 0 \le k \le m\}) \cdot \{a, c, \varepsilon\}\bigr) \setminus I.$$
   Products $a^i c$ with $i \ge 1$ and $c^k a$ with $k \ge 1$ lie in $I$; the remaining products are precisely $\{a^i \mid 0 \le i \le m+1\} \cup \{c^k \mid 0 \le k \le m+1\}$. The same argument gives $D^n = I \cup \{b^j \mid 0 \le j \le n\} \cup \{c^k \mid 0 \le k \le n\}$, $B^n = I \cup \{b^j \mid 0 \le j \le n\}$, and $C^m = I \cup \{a^i \mid 0 \le i \le m\}$ for all $m, n \ge 1$.

   Now compute $A^m B^n$ ($m, n \ge 1$): since $I \subseteq A^m$ and $\varepsilon \in B^n$, we have $I \subseteq A^m B^n$. Outside $I$, Lemma 1 gives
   $$(A^m B^n) \setminus I = \bigl((\{a^i \mid 0 \le i \le m\} \cup \{c^k \mid 0 \le k \le m\}) \cdot \{b^j \mid 0 \le j \le n\}\bigr) \setminus I.$$
   Products $c^k b^j$ with $k, j \ge 1$ lie in $I$. The remaining products are $a^i b^j$ ($0 \le i \le m$, $0 \le j \le n$) and $c^k \varepsilon = c^k$ ($0 \le k \le m$; note $c^0 b^j = a^0 b^j$ is already included). Hence $A^m B^n = L(m, n, m)$.

   Similarly, $I \subseteq C^m D^n$ (as $I \subseteq C^m$ and $\varepsilon \in D^n$), and outside $I$,
   $$(C^m D^n) \setminus I = \bigl(\{a^i \mid 0 \le i \le m\} \cdot (\{b^j \mid 0 \le j \le n\} \cup \{c^k \mid 0 \le k \le n\})\bigr) \setminus I.$$
   Products $a^i c^k$ with $i, k \ge 1$ lie in $I$; the remaining products are $a^i b^j$ ($0 \le i \le m$, $0 \le j \le n$) and $\varepsilon c^k = c^k$ ($0 \le k \le n$; note $a^i c^0 = a^i b^0$ is already included). Hence $C^m D^n = L(m, n, n)$.

2. Notice that every word $a^i b^j \in \{a, b\}^*$ and every word $c^k \in \{c\}^*$ is disjoint from $I$. Thus
   $$L(m, n, r) \setminus I = \{a^i b^j \mid 0 \le i \le m,\; 0 \le j \le n\} \cup \{c^k \mid 0 \le k \le r\}.$$
   Therefore $m = \max\{|x|_a : x \in L(m,n,r) \setminus I\}$, $n = \max\{|x|_b : x \in L(m,n,r) \setminus I\}$, and $r = \max\{|x|_c : x \in L(m,n,r) \setminus I\}$, uniquely recovering $(m, n, r)$.

3. Immediate from (1), (2), and the definitions of $\mathcal{R}_1, \mathcal{R}_2$: a language $L(m, n, r)$ lies in $\mathcal{R}_1 \cap \mathcal{R}_2$ iff $r = m = n$; it lies in $\mathcal{R}_1 - \mathcal{R}_2$ iff $r = m$ and $m \ne n$; and it lies in $\mathcal{R}_1 \Delta \mathcal{R}_2 = (\mathcal{R}_1 - \mathcal{R}_2) \cup (\mathcal{R}_2 - \mathcal{R}_1)$ iff $m \ne n$ and $r \in \{m, n\}$. $\square$

---

## 2. Unified Non-Rationality Proof

Let $\mathcal{M}$ be any of $\mathcal{R}_1 \cap \mathcal{R}_2$, $\mathcal{R}_1 - \mathcal{R}_2$, or $\mathcal{R}_1 \Delta \mathcal{R}_2$.
Note from Lemma 2(3) that:
- every language in $\mathcal{M}$ is of the form $L(m, n, r)$ with $m, n, r \ge 1$ (and hence contains $\varepsilon = a^0 b^0$);
- if $\mathcal{M} = \mathcal{R}_1 \cap \mathcal{R}_2$, every $L(m, n, r) \in \mathcal{M}$ satisfies $m = n$, and $L(N, N, N) \in \mathcal{M}$ for all $N \ge 1$;
- if $\mathcal{M} \in \{\mathcal{R}_1 - \mathcal{R}_2, \mathcal{R}_1 \Delta \mathcal{R}_2\}$, every $L(m, n, r) \in \mathcal{M}$ satisfies $m \ne n$, and $L(N_1, N_2, N_1) \in \mathcal{M}$ for all distinct $N_1, N_2 \ge 1$.

Suppose for contradiction that $\mathcal{M} = (K, \varphi)$ is an RSRL over $\Sigma$, where $\Delta$ is a finite alphabet, $K \subseteq \Delta^+$ is a regular language, and $\varphi : \Delta \to 2^{\Sigma^*}$ is a regular language substitution.

**Step 1 (Trim $\Delta$, $\varepsilon$-membership, and finite bound $M$).**
By replacing $\Delta$ with the subset of letters occurring in at least one word of $K$, we assume without loss of generality that every $\tau \in \Delta$ occurs in some word $w_\tau \in K$. (Note $\Delta \ne \emptyset$ since $\mathcal{M} \ne \emptyset$.)

For every $\tau \in \Delta$, we have $\varepsilon \in \varphi(w_\tau)$ (as $\varphi(w_\tau) \in \mathcal{M}$). Since the only factorization of $\varepsilon$ into words is $\varepsilon = \varepsilon \cdots \varepsilon$, it follows that $\varepsilon \in \varphi(\tau')$ for every letter $\tau'$ appearing in $w_\tau$; in particular, $\varepsilon \in \varphi(\tau)$.

Because $\varepsilon \in \varphi(\tau')$ for all $\tau' \in \Delta$, every letter $\tau \in \Delta$ satisfies $\varphi(\tau) \subseteq \varphi(w_\tau)$. Writing $\varphi(w_\tau) = L(m_\tau, n_\tau, r_\tau)$, we obtain
$$\varphi(\tau) \setminus I \subseteq L(m_\tau, n_\tau, r_\tau) \setminus I,$$
which is finite. Therefore the positive integer
$$M := \max\bigl(\{1\} \cup \{ |x| : \tau \in \Delta,\; x \in \varphi(\tau) \setminus I \}\bigr)$$
is well-defined and finite.

**Step 2 (Choosing parameters and a minimal-length witness $w$).**
Let $D = (Q, \Delta, \hat{\delta}, q_0, F)$ be a complete deterministic finite automaton (DFA) accepting $K$, and set $p := |Q| \ge 1$. Define
$$S := (p M)! \ge 1, \qquad N_1 := (p + 3) M, \qquad N_2 := \begin{cases} N_1 & \text{if } \mathcal{M} = \mathcal{R}_1 \cap \mathcal{R}_2, \\ N_1 + S & \text{if } \mathcal{M} \in \{\mathcal{R}_1 - \mathcal{R}_2,\; \mathcal{R}_1 \Delta \mathcal{R}_2\}. \end{cases}$$
In all three cases, $N_2 \ge N_1 \ge 4$ and $L(N_1, N_2, N_1) \in \mathcal{M}$. Thus the set
$$W := \{ w \in K \mid \exists r \ge 1 : \varphi(w) = L(N_1, N_2, r) \}$$
is nonempty. Choose a word $w = \tau_1 \cdots \tau_\ell \in W$ of **minimum length** $|w| = \ell$, and let $r_0 \ge 1$ be such that $\varphi(w) = L(N_1, N_2, r_0)$.

**Step 3 (Isolating a pumpable factor $v$ in the $a$-region).**
Since $a^{N_1} b^{N_2} \in L(N_1, N_2, r_0) \setminus I \subseteq \varphi(w)$, we can write $a^{N_1} b^{N_2} = x_1 \cdots x_\ell$ with $x_q \in \varphi(\tau_q)$ for $1 \le q \le \ell$. By Lemma 1, $x_q \in \varphi(\tau_q) \setminus I$ and hence $|x_q| \le M$ for every $q$.

Since $|x_1 \cdots x_\ell| = N_1 + N_2 \ge 2 N_1 > N_1$, there exists a smallest index $s \in \{1, \dots, \ell\}$ with $|x_1 \cdots x_s| > N_1$. Then $|x_1 \cdots x_{s-1}| \le N_1$, so every $x_q$ with $1 \le q \le s - 1$ is a prefix/factor of $a^{N_1}$ and hence belongs to $a^*$. Moreover,
$$|x_1 \cdots x_{s-1}| = |x_1 \cdots x_s| - |x_s| > N_1 - M = (p + 2) M.$$
In particular, the set $\{q \in \{1, \dots, s - 1\} : |x_q| \ge 1\}$ has at least $2$ elements (if it had at most $1$ element, then $|x_1 \cdots x_{s-1}| \le M < (p + 2) M$). Let
$$t_{\min} := \min\{q \in \{1, \dots, s - 1\} : |x_q| \ge 1\}, \qquad t_{\max} := \max\{q \in \{1, \dots, s - 1\} : |x_q| \ge 1\}.$$
Then $1 \le t_{\min} < t_{\max} \le s - 1$, both $x_{t_{\min}}$ and $x_{t_{\max}}$ lie in $a^+$, and
$$\sum_{q = t_{\min} + 1}^{t_{\max} - 1} |x_q| = |x_1 \cdots x_{s-1}| - |x_{t_{\min}}| - |x_{t_{\max}}| > (p + 2) M - 2 M = p M.$$
Because each $|x_q| \le M$, this gives $t_{\max} - t_{\min} - 1 \ge p + 1$, hence
$$t_{\min} + p \le t_{\max} - 2 < t_{\max} - 1.$$

*Claim A.* For every $q \in \{1, \dots, t_{\max} - 1\}$, we have $\varphi(\tau_q) \setminus I \subseteq a^* \cup c^*$.

*Proof of Claim A.* Let $y \in \varphi(\tau_q) \setminus I$. Since $\varepsilon \in \varphi(\tau')$ for all $\tau' \in \Delta$, we have $y x_{t_{\max}} \in \varphi(w) = L(N_1, N_2, r_0)$. Also $y \in \varphi(w) \setminus I = L(N_1, N_2, r_0) \setminus I \subseteq a^* b^* \cup c^*$. If $y$ contained $b$, then $y = a^i b^j$ with $j \ge 1$; since $x_{t_{\max}} = a^e$ with $e \ge 1$, the word $y x_{t_{\max}} = a^i b^j a^e$ lies in $\{a, b\}^*$ (hence outside $I$) yet contains $b$ before $a$, contradicting $y x_{t_{\max}} \in L(N_1, N_2, r_0) \setminus I \subseteq a^* b^* \cup c^*$. Thus $y$ contains no $b$, so $y \in a^* \cup c^*$. $\square$

Now consider the $p + 1$ DFA states $\hat{\delta}(q_0, \tau_1 \cdots \tau_k)$ for $k = t_{\min}, t_{\min} + 1, \dots, t_{\min} + p$. By the pigeonhole principle (as $|Q| = p$), there exist indices $\mu, \nu$ with $t_{\min} \le \mu < \nu \le t_{\min} + p$ such that
$$\hat{\delta}(q_0, \tau_1 \cdots \tau_\mu) = \hat{\delta}(q_0, \tau_1 \cdots \tau_\nu).$$
Set $i := \mu + 1$ and $j := \nu$, and decompose $w = u v z$ where
$$u := \tau_1 \cdots \tau_{i-1}, \qquad v := \tau_i \cdots \tau_j, \qquad z := \tau_{j+1} \cdots \tau_\ell.$$
Then:
1. $2 \le t_{\min} + 1 \le i \le j \le t_{\min} + p \le t_{\max} - 2 \le \ell - 3$, so $|u| \ge 1$, $1 \le |v| = j - i + 1 \le p$, and $|z| \ge 3$.
2. Since $\hat{\delta}(q_0, u) = \hat{\delta}(q_0, u v)$, induction on $t \ge 0$ gives $\hat{\delta}(q_0, u v^t) = \hat{\delta}(q_0, u)$, so $\hat{\delta}(q_0, u v^t z) = \hat{\delta}(q_0, w) \in F$ and hence $u v^t z \in K$ (and $u v^t z \in \Delta^+$) for every integer $t \ge 0$.

Set $U := \varphi(u) \setminus I$, $V := \varphi(v) \setminus I$, and $Z := \varphi(z) \setminus I$.
- Since $\varepsilon \in \varphi(\tau)$ for all $\tau \in \Delta$, we have $\varepsilon \in U, V, Z$.
- By Claim A and Lemma 1 (plus $(a^* \cup c^*)^* \setminus I = a^* \cup c^*$), we have $U \subseteq a^* \cup c^*$ and $V \subseteq a^* \cup c^*$.
- For every integer $t \ge 0$, since $u v^t z \in K$, there exist integers $m_t, n_t, r_t \ge 1$ such that $\varphi(u v^t z) = L(m_t, n_t, r_t)$, and Lemma 1 gives
  $$(U V^t Z) \setminus I = L(m_t, n_t, r_t) \setminus I.$$
  In particular, $U, V, Z \subseteq (U V Z) \setminus I = L(N_1, N_2, r_0) \setminus I$ are all finite (and $m_1 = N_1$, $n_1 = N_2$).

**Step 4 (Exact linear growth of $m_t$ and constancy of $n_t$).**
Define the finite nonnegative integers
$$u_a := \max\{|x|_a : x \in U\}, \qquad d_a := \max\{|x|_a : x \in V\}, \qquad z_a := \max\{|x|_a : x \in Z\}, \qquad z_b := \max\{|x|_b : x \in Z\}.$$
(Each maximum is well-defined because $\varepsilon \in U, V, Z$ and $U, V, Z$ are finite.)

*Claim B.* For every integer $t \ge 0$, we have $n_t = z_b = N_2$ and $m_t = u_a + t d_a + z_a$.

*Proof of Claim B.*
- **For $n_t$:** Every word $y \in (U V^t Z) \setminus I$ factors by Lemma 1 as $y = y_0 y_1 \cdots y_t y_{t+1}$ with $y_0 \in U$, $y_1, \dots, y_t \in V$, and $y_{t+1} \in Z$. Since $U, V \subseteq a^* \cup c^*$, we have $|y_0|_b = |y_1|_b = \dots = |y_t|_b = 0$, so $|y|_b = |y_{t+1}|_b \le z_b$. Thus $n_t \le z_b$. Conversely, since $\varepsilon \in U, V$, we have $Z \subseteq (U V^t Z) \setminus I$, so $n_t \ge z_b$. Hence $n_t = z_b$ for all $t \ge 0$; setting $t = 1$ gives $z_b = n_1 = N_2$.
- **For $m_t$:** Every word $y = y_0 y_1 \cdots y_t y_{t+1} \in (U V^t Z) \setminus I$ satisfies $|y|_a = |y_0|_a + \sum_{q=1}^t |y_q|_a + |y_{t+1}|_a \le u_a + t d_a + z_a$, so $m_t \le u_a + t d_a + z_a$. For the reverse inequality:
  - Since $U \subseteq a^* \cup c^*$ and $\varepsilon \in U$, the word attaining $|x|_a = u_a$ is $a^{u_a} \in U$ (for $u_a \ge 1$ it cannot lie in $c^*$; for $u_a = 0$ take $\varepsilon$).
  - Similarly, $a^{d_a} \in V$.
  - For $Z$: if $z_a = 0$, take $x_Z := \varepsilon = a^0 b^0 \in Z$. If $z_a \ge 1$, pick $x_Z \in Z \subseteq L(N_1, N_2, r_0) \setminus I \subseteq a^* b^* \cup c^*$ with $|x_Z|_a = z_a$; since $x_Z$ contains $a$, it cannot lie in $c^*$, so $x_Z = a^{z_a} b^{j'}$ for some $j' \ge 0$.
  Then $a^{u_a} (a^{d_a})^t x_Z = a^{u_a + t d_a + z_a} b^{j'} \in \{a, b\}^*$ does not lie in $I$, so it lies in $(U V^t Z) \setminus I = L(m_t, n_t, r_t) \setminus I$. Thus $m_t \ge u_a + t d_a + z_a$, proving $m_t = u_a + t d_a + z_a$. $\square$

From Claim B at $t = 1$, we have $u_a + d_a + z_a = m_1 = N_1$, and therefore
$$m_t = N_1 + (t - 1) d_a \qquad \text{and} \qquad n_t = N_2 \qquad \text{for all } t \ge 0.$$

**Step 5 (Bounding $1 \le d_a \le p M$ and deriving the contradiction).**
- **Lower bound $d_a \ge 1$:** If $d_a = 0$, then Claim B at $t = 0$ gives $m_0 = u_a + z_a = N_1$ and $n_0 = N_2$. Thus $\varphi(u z) = L(N_1, N_2, r_0')$ with $r_0' \ge 1$, meaning $u z \in W$. Since $|u z| = |w| - |v| < |w|$, this contradicts the choice of $w \in W$ of minimum length! Hence $d_a \ge 1$.
- **Upper bound $d_a \le p M$:** Every word $y \in V = \varphi(v) \setminus I$ factors by Lemma 1 as $y = y_i \cdots y_j$ with $y_q \in \varphi(\tau_q) \setminus I$, so $|y|_a \le |y| = \sum_{q=i}^j |y_q| \le |v| \cdot M \le p M$. Hence $1 \le d_a \le p M$, and in particular $d_a$ divides $S = (p M)!$.

We now reach a contradiction in all three cases:
1. **Intersection ($\mathcal{M} = \mathcal{R}_1 \cap \mathcal{R}_2$):** Take $t = 2$. Then $\varphi(u v^2 z) = L(m_2, n_2, r_2) \in \mathcal{R}_1 \cap \mathcal{R}_2$, yet
   $$m_2 = N_1 + d_a > N_1 = N_2 = n_2,$$
   contradicting Lemma 2(3) (every language in $\mathcal{R}_1 \cap \mathcal{R}_2$ has $m = n$).
2. **Difference ($\mathcal{M} = \mathcal{R}_1 - \mathcal{R}_2$):** Since $d_a \mid S$ and $1 \le d_a \le S$, let $t := 1 + S / d_a \in \mathbb{N}_{\ge 2}$. Then $\varphi(u v^t z) = L(m_t, n_t, r_t) \in \mathcal{R}_1 - \mathcal{R}_2$, yet
   $$m_t = N_1 + (t - 1) d_a = N_1 + S = N_2 = n_t,$$
   contradicting Lemma 2(3) (every language in $\mathcal{R}_1 - \mathcal{R}_2$ has $m \ne n$).
3. **Symmetric Difference ($\mathcal{M} = \mathcal{R}_1 \Delta \mathcal{R}_2$):** With the exact same $t := 1 + S / d_a \in \mathbb{N}_{\ge 2}$, we get $\varphi(u v^t z) = L(m_t, n_t, r_t) \in \mathcal{R}_1 \Delta \mathcal{R}_2$ with $m_t = N_1 + S = N_2 = n_t$, contradicting Lemma 2(3) (every language in $\mathcal{R}_1 \Delta \mathcal{R}_2$ has $m \ne n$).

Thus none of $\mathcal{R}_1 \cap \mathcal{R}_2$, $\mathcal{R}_1 - \mathcal{R}_2$, or $\mathcal{R}_1 \Delta \mathcal{R}_2$ is a rational set of regular languages. $\blacksquare$

---

## 3. Computational Verification

See [`verify.py`](verify.py) (zero-float, zero-`/`, zero-`random`, AST-checked). Run with:
```bash
.venv/bin/python -B -W error -u targets/hstv-1305.6074-rsrl-closure/verify.py
```
It exhaustively checks:
- Observation 1 (ideal closure) exhaustively for $|x| + |w| + |y| \le 6$ and Lemma 1 (ideal projection) on concrete sets containing ideal words;
- Lemma 2(1)–(3) ($A^m$, $B^n$, $C^m$, $D^n$, $A^m B^n = L(m,n,m)$, $C^m D^n = L(m,n,n)$, uniqueness of $(m,n,r)$, and exact set characterizations of $\mathcal{R}_1 \cap \mathcal{R}_2$, $\mathcal{R}_1 - \mathcal{R}_2$, $\mathcal{R}_1 \Delta \mathcal{R}_2$) exact (without length truncation) for all $1 \le m, n, r \le 6$;
- Non-closure of $a^* \cup c^*$ mixed products (i.e. $(a^* \cup c^*)^* \setminus I = a^* \cup c^*$);
- Every step of Claims A, B, and Step 5 (including $c$-containing words in $U, V, Z$ and $b$-containing words in $Z$, exact $n_t = N_2$, exact $m_t = N_1 + (t-1)d_a$, and the exact contradiction witnesses $t = 2$ and $t = 1 + S // d_a$ with $d_a \mid S$) on concrete synthetic instances.
