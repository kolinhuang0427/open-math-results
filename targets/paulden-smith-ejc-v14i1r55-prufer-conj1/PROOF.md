# Exact Proof of Paulden–Smith (*E-JC* 14(1), 2007, `#R55`) Conjecture 1

*Disclaimer: This proof is not externally peer-reviewed and not formalized in Lean 4.*

## Main Theorem

Let $n \ge 3$ and $\mu \in \{1, \dots, n - 2\}$. For a fixed suffix $S = (p_{\mu+1}, \dots, p_{n-2}) \in [1, n]^{n - 2 - \mu}$, let $N(\mu, n, \Delta)$ denote the number of mutation events $(P, p_\mu^*)$ with $P = (p_1, \dots, p_\mu, p_{\mu+1}, \dots, p_{n-2}) \in [1, n]^{n-2}$ and $p_\mu^* \in [1, n] \setminus \{p_\mu\}$ such that the trees $T, T^*$ corresponding to $P$ and $P^* = (p_1, \dots, p_{\mu-1}, p_\mu^*, p_{\mu+1}, \dots, p_{n-2})$ under the Prüfer bijection differ in exactly $\Delta$ edges (i.e., $|E(T) \setminus E(T^*)| = \Delta$). By Theorem 3 of Paulden–Smith (2007), $N(\mu, n, \Delta)$ is independent of $S$.

**Theorem 1 (Conjecture 1 of Paulden–Smith 2007, p. 16).** *For every integer $n \ge 3$ and every integer $\mu \in \{1, \dots, n - 2\}$,*
$$N(\mu, n, 1) = n^{\mu+1} - (2\mu + 1) n^\mu + (\mu^2 + \mu + 4) n^{\mu-1} + \sum_{i=0}^{\mu-2} (4i + 4\mu + 8) n^i,$$
*where the empty sum for $\mu = 1$ gives $N(1, n, 1) = n^2 - 3n + 6$.*

Consequently, by Theorems 4 and 5 of Paulden–Smith (2007) (§5, pp. 16–18), both Thompson's one-third conjecture ($\lim_{n\to\infty} \rho(n) = 1/3$) and Thompson's asymptotic curve conjecture ($\beta(\mu, n) \to (1 - \alpha)^2$ as $n \to \infty$ with $\mu/n \to \alpha$) follow immediately. *(Conjectures 2 and 3 of Paulden–Smith 2007 are not claimed here.)*

---

## 1. Reduction via Reverse Decoding (Algorithm D)

Recall the reverse decoding algorithm (Algorithm D in Paulden–Smith 2007; Cho et al.): given $P = (p_1, \dots, p_{n-2}) \in [1, n]^{n-2}$, set $p_{n-1} := n$, $V_{n-1} := \{n\}$, $X_{n-1} := [1, n - 1]$, and $E_{n-1} := \emptyset$. For $i = n - 2, n - 3, \dots, 1$:
- set $y_i := p_i$ if $p_i \in X_{i+1}$, and $y_i := \max X_{i+1}$ otherwise;
- add edge $\{y_i, p_{i+1}\}$, set $X_i := X_{i+1} \setminus \{y_i\}$, and $V_i := V_{i+1} \cup \{y_i\}$.

Finally (step $i = 0$), let $y_0$ be the unique element of $X_1$, and add edge $\{y_0, p_1\}$.

For fixed $S = (p_{\mu+1}, \dots, p_{n-2})$, both $P$ and $P^*$ perform the exact same steps $n - 2, \dots, \mu + 1$, producing identical $X_{\mu+1}$ (size $m := \mu + 1$), $V_{\mu+1}$ (size $n - m \ge 1$), and subtree $T_{\mu+1}$ (containing $p_{\mu+1} \in V_{\mu+1}$). By Theorem 3 of Paulden–Smith (2007) (relabeling $X_{\mu+1}$ order-isomorphically to $\{1, \dots, m\}$, $p_{\mu+1}$ to $n$, and $V_{\mu+1} \setminus \{p_{\mu+1}\}$ to $\{m + 1, \dots, n - 1\}$), $N(\mu, n, 1)$ counts the pairs $(r, r_1^*)$ with $r = (r_1, \dots, r_\mu) \in [1, n]^\mu$ and $r_1^* \in [1, n] \setminus \{r_1\}$ such that, putting $r^* := (r_1^*, r_2, \dots, r_\mu)$ and $r_0 := r_0^* := n$ and $X_0 := X_0^* := \{1, \dots, m\}$, the reduced reverse decoder (for $j = 0, \dots, \mu - 1$: $y_j := r_{j+1}$ if $r_{j+1} \in X_j$, else $y_j := \max X_j$, $X_{j+1} := X_j \setminus \{y_j\}$; and $y_\mu$ the unique element of $X_\mu$; analogously $y_j^*, X_j^*$ from $r^*$) yields edge sets
$$E(r) := \bigl\{e_j := \{y_j, r_j\} : 0 \le j \le \mu\bigr\}, \qquad E(r^*) := \bigl\{e_j^* := \{y_j^*, r_j^*\} : 0 \le j \le \mu\bigr\}$$
with $|E(r) \setminus E(r^*)| = 1$.

Here we have reindexed $r_j := p_{\mu + 1 - j}$ ($1 \le j \le \mu$), so $r_j = r_j^*$ for all $j \neq 1$, while $r_1 \neq r_1^*$. The $\mu + 1$ edges of $E(r)$ are pairwise distinct (as each $y_j$ is newly attached to the already-placed vertex $r_j$), so $E(r)$ and $E(r^*)$ form rooted *forests* rooted at $V_{\mu+1} = \{m + 1, \dots, n\}$ (which combine with the common suffix subtree $T_{\mu+1}$ into trees rooted at $n$), where the *parent* of $y_j$ in $r$ is $\pi(y_j) := r_j$ and the *parent* of $y_j^*$ in $r^*$ is $\pi^*(y_j^*) := r_j^*$. In particular, $y_0, \dots, y_\mu$ and $y_0^*, \dots, y_\mu^*$ are permutations of $\{1, \dots, m\}$, and no element of $\{m + 1, \dots, n\}$ ever equals any $y_j$ or $y_j^*$.

**Degree Lemma.** For any $(r, r_1^*)$ with $|E(r) \setminus E(r^*)| = 1$, there exists a unique vertex $z \in [1, n] \setminus \{r_1, r_1^*\}$ such that
$$E(r) \setminus E(r^*) = \bigl\{\{z, r_1\}\bigr\} \qquad \text{and} \qquad E(r^*) \setminus E(r) = \bigl\{\{z, r_1^*\}\bigr\}.$$

*Proof.* Every $x \in \{1, \dots, m\}$ appears exactly once as $y_j$ and once as $y_j^*$, and every $v \in [1, n]$ appears as $r_j$ exactly as often as it appears as $r_j^*$, except that $r_1$ occurs once more in $(r_0, \dots, r_\mu)$ and $r_1^*$ occurs once more in $(r_0^*, \dots, r_\mu^*)$. Thus $\deg_{E(r)}(r_1) = \deg_{E(r^*)}(r_1) + 1$, $\deg_{E(r^*)}(r_1^*) = \deg_{E(r)}(r_1^*) + 1$, and $\deg_{E(r)}(v) = \deg_{E(r^*)}(v)$ for all $v \notin \{r_1, r_1^*\}$. Since $E(r) \setminus E(r^*) = \{e\}$ and $E(r^*) \setminus E(r) = \{e^*\}$ are singletons, $e$ and $e^*$ must share a vertex $z \notin \{r_1, r_1^*\}$ with $e = \{z, r_1\}$ and $e^* = \{z, r_1^*\}$. $\square$

---

## 2. Exact `IFF` Characterization of $\Delta = 1$

### Case 0: $y_0 = y_0^*$
This holds iff $r_1, r_1^* \in \{m, m + 1, \dots, n\}$ (distinct). Then $X_1 = X_1^*$, so $y_j = y_j^*$ for all $j$, $e_j = e_j^*$ for all $j \neq 1$, and $e_1 = \{y_1, r_1\} \neq \{y_1, r_1^*\} = e_1^*$. Hence $\Delta = 1$ **always**.
- **Exact count:** $(n - m + 1)(n - m) n^{\mu - 1} = (n - \mu)(n - \mu - 1) n^{\mu - 1}$.

### Case B: $y_0 \neq y_0^*$
By symmetry swapping $r \leftrightarrow r^*$, assume $a := y_0 < b := y_0^*$ and multiply the resulting count by $2$. Then $a \in \{1, \dots, m - 1\}$, $r_1 = a$, and either:
- **Subcase B1:** $b = m$ and $r_1^* = n$;
- **Subcase B2:** $b = m$ and $r_1^* \in \{m + 1, \dots, n - 1\}$;
- **Subcase B3:** $a < b \le m$ and $r_1^* = b$.

Note that until $X_j$ and $X_j^*$ coincide, they differ by exactly one element each: write $X_j = S_j \cup \{u_j\}$ and $X_j^* = S_j \cup \{v_j\}$ where $S_j := X_j \cap X_j^*$, starting with $u_1 = b$, $v_1 = a$. Let $c \in \{1, \dots, \mu\}$ be the unique **coalescence index**, i.e., the smallest $j \ge 1$ with $X_{j+1} = X_{j+1}^*$ (so $y_c = u_c, y_c^* = v_c$, and $e_j = e_j^*$ for all $j > c$; such $c$ exists since $S_\mu = \emptyset$).

**Transition Observation.** For any $1 \le j < c$:
- If $y_j = y_j^*$, then $y_j \in S_j$, $S_{j+1} = S_j \setminus \{y_j\}$, and $(u_{j+1}, v_{j+1}) = (u_j, v_j)$.
- If $y_j \neq y_j^*$, then letting $w_j := \max S_j$, either ($y_j = w_j$, $y_j^* = v_j$, $u_{j+1} = u_j$, $v_{j+1} = w_j$, and $w_j > u_j$) or ($y_j = u_j$, $y_j^* = w_j$, $u_{j+1} = w_j$, $v_{j+1} = v_j$, and $w_j > v_j$). In either case, $\max(u_{j+1}, v_{j+1}) = w_j > \max S_{j+1}$.

In particular, letting $g := \min\{j \ge 1 : y_j \neq y_j^*\} \in \{1, \dots, c\}$, once $j > g$ we always have $\max(u_j, v_j) > \max S_j$, so the element $w = \max(u_j, v_j)$ equals $\max X_j$ (if $w = u_j$) or $\max X_j^*$ (if $w = v_j$) for every $j \in \{g + 1, \dots, c\}$.

**Downward Forcing Lemma.** *Suppose $x \in X_k$ satisfies $x = \max X_k$, and suppose $y_{j'} = x$ with $r_{j'} = \theta$ for some $j' \ge k$ and some $\theta \notin X_k$. Then $j' = k$ (and hence $r_k = \theta$).*

*Proof.* If $j' > k$, then at step $j' - 1 \ge k$ we have $x \in X_{j'-1} \subseteq X_k$ (so $x = \max X_{j'-1}$) and $r_{j'} = \theta \notin X_{j'-1}$. Thus the decoder selects $y_{j'-1} = \max X_{j'-1} = x$, contradicting $y_{j'} = x$. $\square$

*(The identical statement holds for $X_k^*, y_{j'}^*, r_{j'}^*$.)*

**Lemma 1 (Exact Characterization for Subcases B1, B2, B3).** *Assume $a = y_0 < b = y_0^*$ and $r_1 = a$.*
1. **Subcase B2 ($b = m$, $r_1^* \in \{m+1, \dots, n-1\}$):** *$\Delta = 1$ never occurs.*
2. **Subcase B1 ($b = m$, $r_1^* = n$):** *$\Delta = 1$ if and only if $r_2 = \dots = r_c = n$ (vacuous when $c = 1$).*
3. **Subcase B3 ($a < b \le m$, $r_1^* = b$):** *$\Delta = 1$ if and only if:*
   - *when $g = 1$:* *either $c = 1$, or $r_2 = \dots = r_c = \theta$ for some $\theta \in \{a, b\}$;*
   - *when $g \ge 2$:* *$r_g = r_{g+1} = \dots = r_c = \theta$ for some $\theta \in \{y_1, n\}$.*

*Proof.* **Sufficiency ($\Leftarrow$):**
- In **B1** with $r_2 = \dots = r_c = n$: since $u_1 = m = \max X_1$, at each step $1 \le j < c$ we have $r_{j+1} = n \notin X_j \cup X_j^*$, so $y_j = m + 1 - j$ and $y_j^* = m - j$, and at step $c$, $y_c = m + 1 - c$ and $y_c^* = a$. Thus $e_0 = \{a, n\} = e_c^*$, $e_j = \{m + 1 - j, n\} = e_{j-1}^*$ for $2 \le j \le c$, and only $e_1 = \{m, a\}$ and $e_0^* = \{m, n\}$ fail to match. So $\Delta = 1$.
- In **B3** with $g = 1, c = 1$: $y_1 = b, y_1^* = a$, so $e_1 = \{b, a\} = e_1^*$, leaving only $e_0 = \{a, n\}$ vs $e_0^* = \{b, n\}$. So $\Delta = 1$.
- In **B3** with $g = 1, c \ge 2$, and $r_2 = \dots = r_c = \theta \in \{a, b\}$: assume $\theta = a$ (the case $\theta = b$ is symmetric). Since $a \notin X_j \cup X_j^*$ for $j \ge 2$ and $r_2 = a \in X_1^* \setminus X_1$, we get $y_1^* = a$ and $y_1 = w_1 := \max S_1 > b$; then for $2 \le j < c$, $y_j^* = w_{j-1}$ and $y_j = w_j$ (where $w_1 > w_2 > \dots > w_{c-1} > b$); and at $j = c$, $y_c^* = w_{c-1}$ and $y_c = b$. Thus $\{e_1, \dots, e_c\} = \{\{w_1, a\}, \dots, \{w_{c-1}, a\}, \{b, a\}\} = \{\{a, b\}, \{w_1, a\}, \dots, \{w_{c-1}, a\}\} = \{e_1^*, \dots, e_c^*\}$, leaving only $e_0 = \{a, n\}$ vs $e_0^* = \{b, n\}$. So $\Delta = 1$.
- In **B3** with $g \ge 2$ and $r_g = \dots = r_c = \theta \in \{w, n\}$ (where $w := y_1 = y_1^*$): note $\theta \notin X_j \cup X_j^*$ for all $j \ge g$ (as $w = y_1 = y_1^*$ is already removed and $n \in V_{\mu+1}$). At step $g$, if $g = c$, coalescence gives $y_c^* = a, y_c = b$; if $g < c$, by the Transition Observation with $r_{g+1} = \theta \notin X_g \cup X_g^*$ and $a < b$, we have $y_g = b$ and $y_g^* = w_1 := \max S_g > a$ (or symmetrically $y_g^* = a$ and $y_g = w_1 := \max S_g > b$ under the $a \leftrightarrow b$ swap, which cancels edges identically — written here in the $(y_g^* = a, y_g = w_1)$ convention). For $g < j < c$, $r_{j+1} = \theta$ picks $y_j^* = w_{j-g}$ and $y_j = w_{j-g+1}$; at $j = c$, $y_c^* = w_{c-g}$ and $y_c = b$. All intermediate edges $\{w_t, \theta\}$ cancel between $\{e_g, \dots, e_c\}$ and $\{e_g^*, \dots, e_c^*\}$, and $e_j = e_j^*$ for $2 \le j < g$ and $j > c$, leaving only $\{e_0, e_1, \{b, \theta\}\} = \{\{a, n\}, \{w, a\}, \{b, \theta\}\}$ vs $\{e_0^*, e_1^*, \{a, \theta\}\} = \{\{b, n\}, \{w, b\}, \{a, \theta\}\}$. If $\theta = w$, only $\{a, n\}$ vs $\{b, n\}$ remain; if $\theta = n$, only $\{w, a\}$ vs $\{w, b\}$ remain. So $\Delta = 1$.

**Necessity ($\Rightarrow$):** Assume $\Delta = 1$, and let $z \notin \{r_1, r_1^*\}$ be given by the Degree Lemma.
1. **B2 ($r_1 = a$, $r_1^* = v \in \{m + 1, \dots, n - 1\}$):** Since $v \notin \{m, n\}$, edge $e_0^* = \{m, n\}$ must belong to $E(r)$. As $n$ is never any $y_j$, the step $j' \ge 1$ with $y_{j'} = m$ must have $r_{j'} = n$. Since $m = \max X_1$ and $n \notin X_1$, the Downward Forcing Lemma gives $j' = 1$, so $r_1 = n$, contradicting $r_1 = a < m$.
2. **B1 ($r_1 = a$, $r_1^* = n$):** If $z \neq m$, then $e_0^* = \{m, n\} \in E(r)$, yielding the exact same contradiction $r_1 = n$ via the Downward Forcing Lemma. Thus $z = m$, so $E(r) \setminus E(r^*) = \{\{m, a\}\}$ and $E(r^*) \setminus E(r) = \{\{m, n\}\}$.
   - First, $y_1 = m$: otherwise $r_2 = y_1 \in S_1$, so $y_1^* = y_1$ as well; then $e_1 = \{y_1, a\} \in E(r^*)$, which is impossible since $\pi^*(y_1) = n \neq a$ and $\pi^*(a) = n \neq y_1$ (as $e_0 = \{a, n\} \neq \{m, a\}$ implies $e_0 \in E(r^*)$).
   - Now we prove $r_j = n$ and $y_j = m + 1 - j$ (with $y_{j-1}^* = m + 1 - j$) for every $j = 2, \dots, c$ by induction on $j$: since $y_1 = m$, we have $r_2 \notin S_1$, and since $1 < c$ implies $y_1^* \neq a$, we get $r_2 \neq a$, so $y_1^* = \max X_1^* = m - 1$. At step $j \ge 2$, the induction hypothesis gives $y_{j-1}^* = m + 1 - j$ and $X_j = \{1, \dots, m + 1 - j\} \setminus \{a\}$ (so $m + 1 - j = \max X_j$ since $a < m + 1 - j$). Edge $e_{j-1}^* = \{m + 1 - j, n\} \in E(r^*) \setminus \{\{m, n\}\} \subseteq E(r)$ implies $\pi(m + 1 - j) = n$, so the step $j' \ge j$ with $y_{j'} = m + 1 - j$ has $r_{j'} = n$. By the Downward Forcing Lemma on $X_j$, $j' = j$, so $r_j = n$ and $y_j = m + 1 - j$. If $j < c$, then $r_{j+1} \notin S_j$ (else $y_j = y_j^* \in S_j$, contradicting $y_j = m + 1 - j \notin X_j^*$, as $m + 1 - j = y_{j-1}^*$ was already removed from $X_j^*$), and $r_{j+1} \neq a$ (else $y_j^* = a$, contradicting $j < c$); hence $y_j^* = \max X_j^* = m - j$, completing the induction and giving $r_2 = \dots = r_c = n$.
3. **B3 ($r_1 = a < b = r_1^* \le m$):**
   - *Subcase $g = 1$ and $c \ge 2$:* By the Transition Observation, WLOG $y_1^* = a$ and $y_1 = w_1 := \max S_1 > b$ (the case $y_1 = b, y_1^* = w_1 > a$ is completely symmetric, yielding $r_2 = \dots = r_c = b$). Since $\pi^*(a) = b \neq n$, edge $e_0 = \{a, n\}$ cannot belong to $E(r^*)$ (as $n$ is never a $y_j^*$). Hence $e_0 = \{z, r_1\}$, forcing $z = n$, so $E(r) \setminus E(r^*) = \{\{a, n\}\}$ and $E(r^*) \setminus E(r) = \{\{b, n\}\}$. We now prove $r_j = a$, $y_{j-1} = w_{j-1}$, and $y_j^* = w_{j-1}$ for all $j = 2, \dots, c$ by induction on $j$: at step $j$, $y_{j-1} = w_{j-1} = \max S_{j-1} > \max S_j$ and $u_j = b < w_{j-1}$, so $w_{j-1} = \max X_j^*$ and $a \notin X_j^*$ (since $y_1^* = a$). Edge $e_{j-1} = \{w_{j-1}, a\} \in E(r) \setminus \{\{a, n\}\} \subseteq E(r^*)$, and $\pi^*(a) = b \neq w_{j-1}$, so $\pi^*(w_{j-1}) = a$. By the Downward Forcing Lemma on $X_j^*$, the step removing $w_{j-1}$ in $r^*$ is $j$, giving $r_j = a$ and $y_j^* = w_{j-1}$. If $j < c$, then $y_j \neq b$ (else $X_{j+1} = X_{j+1}^* = S_j$), and since $r_{j+1} \notin S_j$ (else $y_j^* = r_{j+1} \in S_j$, contradicting $y_j^* = w_{j-1} \notin S_j$) and $r_{j+1} \neq b$ (else $y_j = b$), we get $y_j = \max S_j =: w_j > b$, completing the induction.
   - *Subcase $g \ge 2$:* Put $w := y_1 = y_1^* \in S_1$ (so $w \notin \{a, b\}$, $e_1 = \{w, a\}$, and $e_1^* = \{w, b\}$).
     - If $z = w$: then $e_0 = \{a, n\} \in E(r^*)$ and $e_0^* = \{b, n\} \in E(r)$. At step $g$, by the Transition Observation, WLOG $y_g^* = a$ and $y_g = w_1 := \max S_g > b$ (if $g = c$, simply $y_c^* = a, y_c = b$; the case $y_g = b, y_g^* = w_1 > a$ is symmetric). Since $e_0 = \{a, n\} \in E(r^*)$ and $y_g^* = a$, we get $r_g = \pi^*(a) = n$. If $g < c$, for each $j = g + 1, \dots, c$ inductively, $w_{j-g} = y_{j-1} = \max X_j^*$ and $n \notin X_j^*$, while $e_{j-1} = \{w_{j-g}, n\} \in E(r) \setminus \{\{w, a\}\} \subseteq E(r^*)$ implies $\pi^*(w_{j-g}) = n$, so the Downward Forcing Lemma gives $r_j = n$ and $y_j^* = w_{j-g}$; and if $j < c$, $y_j^* \notin S_j$ forces $r_{j+1} \notin S_j$ and $j < c$ forces $r_{j+1} \neq b$, so $y_j = \max S_j =: w_{j-g+1} > b$. Thus $r_g = \dots = r_c = n$.
     - If $z \neq w$: then $e_1 = \{w, a\} \in E(r^*)$ and $e_1^* = \{w, b\} \in E(r)$. Since $\pi^*(w) = b \neq a$ and $\pi(w) = a \neq b$, we get $\pi^*(a) = w$ and $\pi(b) = w$. Since $\pi^*(a) = w \neq n$, $e_0 = \{a, n\} \notin E(r^*)$, forcing $z = n$, so $E(r) \setminus E(r^*) = \{\{a, n\}\}$ and $E(r^*) \setminus E(r) = \{\{b, n\}\}$. At step $g$, WLOG $y_g^* = a$ (and $y_g = b$ if $g = c$, or $y_g = w_1 := \max S_g > b$ if $g < c$; the case $y_g = b$ is symmetric). Thus $r_g = \pi^*(a) = w$. For each $j = g + 1, \dots, c$ inductively, $w_{j-g} = y_{j-1} = \max X_j^*$ and $w \notin X_j^*$ (since $w = y_1^*$), while $e_{j-1} = \{w_{j-g}, w\} \in E(r) \setminus \{\{a, n\}\} \subseteq E(r^*)$ and $\pi^*(w) = b \neq w_{j-g}$ give $\pi^*(w_{j-g}) = w$, so the Downward Forcing Lemma gives $r_j = w$ and $y_j^* = w_{j-g}$; and if $j < c$, $r_{j+1} \notin S_j \cup \{b\}$ gives $y_j = \max S_j =: w_{j-g+1} > b$. Thus $r_g = \dots = r_c = w$. $\square$

---

## 3. Exact Counting of Every Case

In every count below for $a < b$, the suffix $(r_{c+2}, \dots, r_\mu)$ (empty when $c \ge \mu - 1$) is completely unconstrained, contributing a factor of $n^{\mu - c - 1}$ when $c < \mu$ (and $1$ when $c = \mu$). We also use the following elementary identity repeatedly:

**Tail Identity.** *For any set $X$ of size $s + 1$ ($s \ge 0$) with elements $x_1 < x_2 < \dots < x_{s+1}$, the number of pairs $(x, q)$ with $x \in X$ and $q \in [1, n]$ (where $X \subseteq [1, n]$) such that the reverse decoder on $X$ given input $q$ selects $x$ is exactly $n$ (and when $s = 0$ with no input $q$, i.e., at step $c = \mu$, the single choice $x = x_1$ gives count $1$; with an input $q \in [1, n]$, there are $n$ pairs $(x_1, q)$).*

*Proof.* For $x = x_{s+1} = \max X$, the decoder selects $x$ iff $q \notin \{x_1, \dots, x_s\}$ ($n - s$ choices). For each $x = x_i$ with $1 \le i \le s$ ($s$ choices), the decoder selects $x$ iff $q = x_i$ ($1$ choice). Total: $(n - s) + s = n$. $\square$

1. **Case 0 ($y_0 = y_0^*$):** $(n - \mu)(n - \mu - 1) n^{\mu - 1}$.

2. **Subcase B1 ($r_1 = a < m$, $r_1^* = n$, $r_2 = \dots = r_c = n$), $1 \le c \le \mu$:**
   For fixed $c$, $r_2 = \dots = r_c = n$ removes $m - 1, \dots, m - c + 1$ from $X_1^*$, leaving $X_c^* = \{1, \dots, m - c\}$ of size $s + 1 = \mu - c + 1$ (since $a$ is not removed before $c$, $a \in X_c^*$ is arbitrary). At step $c$, we require $y_c^* = a$:
   - if $c = \mu$: $X_\mu^* = \{1\}$, giving $a = 1$ (count $1 = n^0$);
   - if $c < \mu$: by the Tail Identity on $X_c^*$ with $q = r_{c+1}$, there are $n$ choices for $(a, r_{c+1})$, times $n^{\mu - c - 1}$ choices for $(r_{c+2}, \dots, r_\mu)$, giving $n^{\mu - c}$.
   **Total (B1, $a < b$):** $\displaystyle\sum_{c=1}^{\mu} n^{\mu - c} = \sum_{i=0}^{\mu - 1} n^i$.

3. **Subcase B3, $g = 1$ ($r_1 = a < b = r_1^* \le m$):**
   - *$c = 1$:* We need $y_1 = b$ and $y_1^* = a$, so $b = m$ (as $a < b \le m$ and at least one equals $m$ when $c = 1$). Then $X_1^* = \{1, \dots, m - 1\}$ (size $\mu$), and $y_1 = m$ holds automatically whenever $y_1^* = a$ (since $r_2 \notin X_1^* \setminus \{a\} \implies r_2 \notin X_1 \setminus \{m\}$). By the Tail Identity on $X_1^*$ (or $a = 1$ if $\mu = 1$), count is **$n^{\mu - 1}$**.
   - *$c \in \{2, \dots, \mu\}$:* By Lemma 1, either $\theta = a$ ($r_2 = \dots = r_c = a$) or $\theta = b$ ($r_2 = \dots = r_c = b$). Put $s := \mu - c + 1$ (so $m - c + 1 = s + 1$, and $c = \mu \iff s = 1$).
     - For $\theta = a$: $r^*$ removes $a$ at step $1$ and the top $c - 1$ elements of $\{1, \dots, m\} \setminus \{a, b\}$ at steps $2, \dots, c$. Coalescence occurs at step $c$ (and not earlier) iff $1 \le a < b \le m - c + 1 = s + 1$, and (when $c < \mu$) step $c$ picks $y_c = b$ from $X_c = \{1, \dots, s + 1\} \setminus \{a\}$ (where $y_c^* = w_{c-1} = \max X_c^*$ holds automatically iff $r_{c+1} \notin S_c$, i.e., iff $y_c = b$).
       - If $c = \mu$ ($s = 1$): $(a, b) = (1, 2)$, count **$1$**.
       - If $c < \mu$ ($s \ge 2$): for $b = s + 1$ ($s$ choices of $a \in \{1, \dots, s\}$), $r_{c+1} \notin S_c$ (size $s - 1$) gives $n - s + 1$ choices; for each of the $\binom{s}{2}$ pairs $1 \le a < b \le s$, $r_{c+1} = b$ gives $1$ choice. Total before $n^{\mu - c - 1}$:
         $$s(n - s + 1) + \frac{s(s - 1)}{2} = sn - \frac{s(s - 1)}{2}.$$
     - For $\theta = b$: $r$ removes $b$ at step $1$ and the top $c - 1$ elements of $\{1, \dots, m\} \setminus \{a, b\}$ at steps $2, \dots, c$. Coalescence occurs at step $c$ (and not earlier) iff $a$ is strictly smaller than the top $c - 1$ elements of $\{1, \dots, m\} \setminus \{b\}$.
       - If $c = \mu$ ($s = 1$): $a = 1$ and $b \in \{2, \dots, m\}$, count **$\mu$**.
       - If $c < \mu$ ($s \ge 2$):
         - For each $b \in \{s + 2, \dots, m\}$ ($c - 1$ choices), the top $c - 1$ elements are $\{s + 1, \dots, m\} \setminus \{b\}$, leaving $a \in \{1, \dots, s\}$ (the bottom $s$ elements), and $y_c^* = a$ gives $n$ choices for $(a, r_{c+1})$ by the Tail Identity. Subtotal: $(c - 1)n$.
         - For $b \in \{2, \dots, s + 1\}$, the top $c - 1$ elements are $\{s + 2, \dots, m\}$, leaving all $\binom{s + 1}{2}$ pairs $1 \le a < b \le s + 1$: the unique pair $(a, b) = (s, s + 1)$ gives $n - s + 1$ choices for $r_{c+1} \notin S_c$ (size $s - 1$), and the remaining $\binom{s + 1}{2} - 1$ pairs give $1$ choice ($r_{c+1} = a$). Subtotal: $(n - s + 1) + \frac{(s + 1)s}{2} - 1 = n + \frac{s(s - 1)}{2}$.
         - Total for $\theta = b$ before $n^{\mu - c - 1}$: $cn + \frac{s(s - 1)}{2}$.
     - Summing $\theta = a$ and $\theta = b$ cancels $\frac{s(s - 1)}{2}$ identically:
       - for $c = \mu$: $1 + \mu = \mu + 1 = (\mu + 1) n^0$;
       - for $2 \le c < \mu$: $(sn + cn) n^{\mu - c - 1} = (s + c) n^{\mu - c} = (\mu + 1) n^{\mu - c}$ (as $s + c = \mu + 1$).
   **Total (B3, $g = 1$, $a < b$):** $\displaystyle n^{\mu - 1} + (\mu + 1) \sum_{c=2}^{\mu} n^{\mu - c}$.

4. **Subcase B3, $g = 2$ ($a < b \le m$, $y_1 = y_1^* = w$, $r_2 = \dots = r_c = \theta \in \{w, n\}$, $2 \le c \le \mu$):**
   Notice $g = 2$ means $y_1 = y_1^* = w$ and $y_2 \neq y_2^*$.
   - *Case $\theta = n$:* Then $r_2 = n$ forces $w = m$ and $b < m$ (since $y_1 = y_1^* = m$). Then $r_3 = \dots = r_c = n$ (or, for $c = 2$, coalescence $y_2 = b, y_2^* = a$ on $X_2 = \{1, \dots, m - 1\} \setminus \{a\}$ and $X_2^* = \{1, \dots, m - 1\} \setminus \{b\}$) forces $b = m - 1$ (otherwise $y_2 = y_2^* = m - 1$, contradicting $g = 2$), and steps $2, \dots, c$ act on $X_2 = \{1, \dots, m - 1\} \setminus \{a\}$ (size $m - 2$) and $X_2^* = \{1, \dots, m - 1\} \setminus \{m - 1\} = \{1, \dots, m - 2\}$ with $r_3 = \dots = r_c = n$ and $a \in \{1, \dots, m - c\}$ (size $\mu - c + 1$). By the exact same Tail Identity as B1 (or $a = 1$ if $c = \mu$), this gives **$n^{\mu - c}$**.
   - *Case $\theta = w$:* Either:
     - $w = m$: then $r_2 = m$ (since $r_2 = \theta = w = m$), $b = m - 1$, and $r_3 = \dots = r_c = m \notin X_2 \cup X_2^*$, which is identical to $\theta = n$, giving **$n^{\mu - c}$**.
     - $w \in \{1, \dots, m - 1\}$ ($\mu$ choices of $w$): then $r_2 = w$, and $y_2 \neq y_2^*$ with $r_3 = \dots = r_c = w$ (or, for $c = 2$, coalescence $y_2 = b, y_2^* = a$ as in Count 5 for $g = c$) forces $b = m$ (otherwise $y_2 = y_2^* = m$, contradicting $g = 2$), leaving $a \in \{1, \dots, m - 1\} \setminus \{w\}$. Relabeling $\{1, \dots, m\} \setminus \{w\}$ order-isomorphically to $\{1, \dots, m - 1\}$ sends $b = m \mapsto m - 1$, maps $a$ into $\{1, \dots, m - 2\}$ (and, avoiding removal before step $c$, into the bottom $m - c = \mu - c + 1$ elements), and keeps $r_3 = \dots = r_c = w$ outside $\{1, \dots, m\} \setminus \{w\}$. Again by the Tail Identity (with $r_{c+1} \in [1, n]$ unconstrained outside $S_c$, noting $w \notin S_c$ is valid) or the unique bottom element if $c = \mu$, each choice of $w \in \{1, \dots, m - 1\}$ contributes $n^{\mu - c}$, giving **$\mu n^{\mu - c}$**.
   *(For $c = 2$, $r_2 = \theta$ suffices, and in both cases above $b = m - 1$ — resp. $b = m$ — follows from coalescence $y_2 = b, y_2^* = a$ rather than from $r_3 = \theta$: if $\max(\{1, \dots, m\} \setminus \{w\}) \notin \{a, b\}$, no input $r_3$ can simultaneously yield $y_2 = b$ and $y_2^* = a$.)*
   **Total (B3, $g = 2$, $a < b$):** $\displaystyle (1 + 1 + \mu) \sum_{c=2}^{\mu} n^{\mu - c} = (\mu + 2) \sum_{c=2}^{\mu} n^{\mu - c}$.

5. **Subcase B3, $g \ge 3$ ($3 \le g \le c \le \mu$, $a < b \le m$, $r_g = \dots = r_c = \theta \in \{w, n\}$):**
   Fix $g \in \{3, \dots, \mu\}$, $c \in \{g, \dots, \mu\}$, and a binary choice $\varepsilon \in \{0, 1\}$ (where $\varepsilon = 0$ selects $\theta = w = y_1$ and $\varepsilon = 1$ selects $\theta = n$; note $w \in \{1, \dots, m\}$ and $n > m$, so $w \neq n$ always).
   Consider the map sending a valid tuple $(a, b, r_2, \dots, r_\mu)$ to $(r_2, \dots, r_{g-1}) \in [1, n]^{g - 2}$:
   - Given **any** $(r_2, \dots, r_{g-1}) \in [1, n]^{g - 2}$ ($n^{g - 2}$ choices), run the reverse decoder on $X_0 = \{1, \dots, m\}$ for $g - 2$ steps with inputs $r_2, \dots, r_{g-1}$, producing removed elements $z_1, \dots, z_{g-2}$ and remaining set $R := \{1, \dots, m\} \setminus \{z_1, \dots, z_{g-2}\}$ of size $m - g + 2 \ge 3$. Put $y := \max R$, $R' := R \setminus \{y\}$ (size $\mu - g + 2 \ge 2$), and $b := \max R'$. Set $w := z_1$ and $\theta := w$ if $\varepsilon = 0$, else $\theta := n$ (note $\theta \notin R$).
   - **Equivalence check:** A pair $(a, b')$ with $1 \le a < b' \le m$ and $r_g = \dots = r_c = \theta$ satisfies $y_j = y_j^*$ ($1 \le j \le g - 1$) and $y_g \neq y_g^*$ with coalescence at $c$ **if and only if** $b' = b$, $a \in R' \setminus \{b\}$ (size $\mu - g + 1$), and steps $g, \dots, c$ on $R' \setminus \{a\}$ and $R' \setminus \{b\}$ with input $\theta$ coalesce at step $c$:
     - ($\Rightarrow$) If $y_j = y_j^*$ for $1 \le j \le g - 2$, then $y_j \notin \{a, b'\}$, so running the decoder on $X_0$ yields the exact same $z_j = y_j$ for all $1 \le j \le g - 2$, whence $a, b' \in R$. Since $r_g = \theta \notin R$, step $g - 1$ picks $\max(R \setminus \{a\}) = \max(R \setminus \{b'\})$, forcing $y = \max R \notin \{a, b'\}$, so $a, b' \in R'$. For step $g$: if $g < c$, then step $g$ reads $r_{g+1} = \theta \notin R'$ and $y_g \neq y_g^*$ forces $\max R' \in \{a, b'\}$; if $g = c$, then coalescence $y_c = b', y_c^* = a$ on $R' \setminus \{a\}$ and $R' \setminus \{b'\}$ likewise forces $\max R' \in \{a, b'\}$ (if $\max R' > b' > a$, then $|R'| \ge 3$ excludes $c = \mu$, and for $c < \mu$ no input $r_{c+1}$ can simultaneously yield $y_c = b'$ and $y_c^* = a$). In both cases, $b' = \max R' = b$ (as $a < b'$).
     - ($\Leftarrow$) Conversely, if $b' = b$ and $a \in R' \setminus \{b\}$, then at each step $1 \le j \le g - 2$, letting $U \supseteq R$ be the remaining set of the $X_0$-decoder before step $j$, either $r_{j+1} = z_j \in U \setminus R$ (so $r_{j+1} \in X_j \cap X_j^*$) or $r_{j+1} \notin U$ (so $r_{j+1} \notin X_j \cup X_j^*$, and $z_j = \max U \notin R \supseteq \{a, b\}$, whence $\max(U \setminus \{a\}) = \max(U \setminus \{b\}) = z_j$). Thus $y_j = y_j^* = z_j$ for all $1 \le j \le g - 2$; at step $g - 1$, $r_g = \theta \notin R$ picks $y_{g-1} = y_{g-1}^* = y = \max R$. At step $g$: when $g < c$, input $r_{g+1} = \theta \notin R'$ picks $y_g = b$ and $y_g^* = \max(R' \setminus \{b\}) \neq a$ (as $a$ lies in the bottom $m - c < m - g$ elements); when $g = c < \mu$, input $r_{g+1}$ is chosen so that the decoder on $X_g^* = R' \setminus \{b\}$ selects $y_g^* = a$ (i.e., $r_{g+1} = a$ if $a < \max(R' \setminus \{b\})$, or $r_{g+1} \notin R' \setminus \{a, b\}$ if $a = \max(R' \setminus \{b\})$), which automatically selects $y_g = \max(R' \setminus \{a\}) = b$ and coalesces at $c = g$; and when $g = c = \mu$, $|R'| = 2$ gives $y_\mu = b$ and $y_\mu^* = a$ directly.
   - Finally, writing $R' \setminus \{b\} = \{a_1 < \dots < a_{\mu - g + 1}\}$, coalescence at step $c$ means $a$ lies in the bottom $m - c = \mu - c + 1$ elements $\{a_1, \dots, a_{\mu - c + 1}\}$ and (when $c < \mu$) step $c$ selects $y_c^* = a$ from $X_c^* = \{a_1, \dots, a_{\mu - c + 1}\}$. By the Tail Identity (or $a = a_1$ if $c = \mu$), the number of choices for $(a, r_{c+1}, \dots, r_\mu)$ is $n^{\mu - c}$ (for all $g \le c \le \mu$, including $c = \mu$ where $n^0 = 1$).
   - Multiplying by $2$ (for $\varepsilon \in \{0, 1\}$) and $n^{g - 2}$ (for $(r_2, \dots, r_{g-1})$) gives $2 n^{g - 2 + \mu - c} = 2 n^{\mu - 2 - (c - g)}$.
   **Total (B3, $g \ge 3$, $a < b$):** $\displaystyle\sum_{g=3}^{\mu} \sum_{t=0}^{\mu - g} 2 n^{\mu - 2 - t}$ (putting $t := c - g$).

---

## 4. Summation to Conjecture 1

- **When $\mu = 1$:** Case 0 gives $(n - 1)(n - 2) = n^2 - 3n + 2$; Subcase B1 gives $1$; Subcase B3 ($g = 1$) gives $1$; Subcases B3 ($g = 2, \ge 3$) are empty. Hence
  $$N(1, n, 1) = (n^2 - 3n + 2) + 2(1 + 1) = n^2 - 3n + 6.$$
- **When $\mu \ge 2$:** Change variables $i := \mu - 2 - t$ in Subcase B3 ($g \ge 3$): the range $3 \le g \le \mu$, $0 \le t \le \mu - g$ is equivalent to $0 \le i \le \mu - 2$, $3 \le g \le i + 2$ (as $i \le \mu - 2 \implies i + 2 \le \mu$), which has exactly $i$ values of $g$ for each $i$ (zero when $i = 0$). Summing Case 0 plus twice Cases B1 and B3:
  $$\begin{aligned}
  N(\mu, n, 1)
  &= (n - \mu)(n - \mu - 1) n^{\mu - 1}
     + 2 \sum_{i=0}^{\mu - 1} n^i
     + 2 n^{\mu - 1}
     + 2(\mu + 1) \sum_{i=0}^{\mu - 2} n^i
     + 2(\mu + 2) \sum_{i=0}^{\mu - 2} n^i
     + \sum_{i=0}^{\mu - 2} 4i\, n^i \\
  &= n^{\mu + 1} - (2\mu + 1) n^\mu + (\mu^2 + \mu + 4) n^{\mu - 1}
     + \sum_{i=0}^{\mu - 2} (4i + 4\mu + 8) n^i.
  \end{aligned}$$
This proves Conjecture 1 for all $n \ge 3$ and all $\mu \in \{1, \dots, n - 2\}$. $\square$

---

## 5. Verification (`verify.py`)

Executed `/usr/bin/time -p .venv/bin/python -B -W error -u targets/paulden-smith-ejc-v14i1r55-prufer-conj1/verify.py` (SHA-256 `05ddd07de2d2b40bd11454daf5a1019dedf8a23c2d089aa805238bb1ded9a4cc`, exit `0`, `real 0.33`, `user 0.32`, `sys 0.00`):
```text
AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3187
EJC_V14I1R55_VERIFY_OK dec_checked=1440 iff_pairs=125732 d1_matched=40036 iff_fp=0 iff_fn=0 alg_checks=50 ALL_CHECKS_PASSED
```
Checks: equivalence of forward and reverse Prüfer decoding on all $n^{n-2}$ strings ($n = 3, 4, 5, 6$; `1,440` strings), Theorem 3 suffix independence on $n = 5, \mu \in \{1, 2\}$, exact `IFF` predicate and individual 5-case closed-form counts across all $12$ pairs $(\mu, n) \in \{(1,3), (1,4), (1,5), (2,4), (2,5), (2,6), (3,5), (3,6), (3,7), (4,6), (4,7), (5,7)\}$ (`125,732` mutation pairs, `40,036` $\Delta = 1$ matches, `0` false positives, `0` false negatives), and exact algebraic identity between the summed case formulas and Conjecture 1's polynomial across $1 \le \mu \le 10$, $\mu + 2 \le n \le \mu + 6$ (`50` pairs).
