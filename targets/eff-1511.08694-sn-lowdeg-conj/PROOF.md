# Disproof of Conjecture `conj:main` (`arXiv:1511.08694v2`, §7)

## Theorem (Counterexample to Conjecture `conj:main`)

Conjecture `conj:main` of Ellis–Filmus–Friedgut (`arXiv:1511.08694v2`, lines 1167–1174) asserts that there exists an absolute constant $C_0 > 0$ such that for all $n \in \mathbb{N}$, all $t \in \mathbb{N}$, all $\mathcal{A} \subset S_n$ with indicator $f = \mathbf{1}_{\mathcal{A}}$ and orthogonal projection $f_t$ onto $U_t = \mathrm{Span}\{T_{IJ} : |I| = |J| = t\}$, and all $\epsilon \ge 0$ satisfying $\mathbb{E}[(f - f_t)^2] \le \epsilon \mathbb{E}[f]$, there exists a union $\mathcal{C} \subset S_n$ of $t$-cosets with
$$|\mathcal{A} \triangle \mathcal{C}| \le C_0\bigl(\epsilon + \tfrac{1}{n}\bigr)|\mathcal{A}|.$$

This conjecture is **FALSE**, even at $\epsilon = 0$ (and hence also for all arbitrarily small $\epsilon > 0$, since $0 \le \epsilon \mathbb{E}[f]$), both for growing $t$ and for every fixed $t \ge 1$ in the limit $n \to \infty$ (showing that no absolute constant $C_0$ exists even if one allows $n \ge n_0(t)$).

Specifically, for any integer $r \ge 1$ and any $n \ge 10{,}000\, r$, let $B_b := \{3b-2, 3b-1, 3b\}$ for $b = 1, \dots, r$ (pairwise disjoint $3$-element subsets of $[n]$), and define
$$\mathcal{A}_r \;:=\; \bigl\{\sigma \in S_n : |\sigma(B_b) \cap B_b| \in \{0, 3\}\ \text{for all } b \in [r]\bigr\}, \qquad f_r := \mathbf{1}_{\mathcal{A}_r}.$$
Then:
1. $f_r \in U_{2r}$, so $\mathbb{E}[(f_r - (f_r)_{2r})^2] = 0$.
2. **(Fixed-$t$ refutation, $t = 2r$ or $t = 2r + 1$):** For every integer $r \ge 4$ and every $n \ge 10{,}000\,r$, and for every union $\mathcal{C} \subset S_n$ of $t$-cosets with $t \in \{2r, 2r + 1\}$,
   $$|\mathcal{A}_r \triangle \mathcal{C}| \;\ge\; \frac{r}{50\,n}\,|\mathcal{A}_r|.$$
   Thus, for any fixed $t \ge 8$ and all $n \ge 5{,}000\,t$, any valid constant $C_0$ in Conjecture `conj:main` must satisfy $C_0 \ge \frac{\lfloor t/2 \rfloor}{50} \ge \frac{t - 1}{100} = \Omega(t)$. (For $r = 1, 2, 3$, $t = 2r$, and $n \ge 10{,}000\,r^2$, the same argument gives $|\mathcal{A}_r \triangle \mathcal{C}| \ge \frac{r}{50\,n}|\mathcal{A}_r|$. The weakened version allowing $C_0$ to depend on $t$ remains open.)
3. **(Growing-$t$ linear-factor violation):** Taking $r = \lfloor n / 10{,}000 \rfloor$ and $t = 2r$ for any $n \ge 40{,}000$ yields $\frac{r}{n} \ge \frac{1}{12{,}500}$ and hence
   $$|\mathcal{A}_r \triangle \mathcal{C}| \;\ge\; \frac{1}{625{,}000}\,|\mathcal{A}_r|$$
   for every union $\mathcal{C}$ of $t$-cosets — violating $C_0 / n \cdot |\mathcal{A}_r|$ for every $n > 625{,}000\,C_0$.

---

## Proof

Write $U_r^{\mathrm{pts}} := \bigcup_{b=1}^r B_b$, so $|U_r^{\mathrm{pts}}| = 3r$. For $\sigma \in S_n$ and $b \in [r]$, write $k_b(\sigma) := |\sigma(B_b) \cap B_b| \in \{0, 1, 2, 3\}$.

### Step 1: $f_r \in U_{2r} \subseteq U_{2r+1}$ (so $\epsilon = 0$)
For each $b \in [r]$, let $g_b(\sigma) := \mathbf{1}_{\{k_b(\sigma) \in \{0, 3\}\}}$. Observe that the quadratic polynomial $p(k) := 1 - k + \frac{1}{2}k(k-1)$ satisfies $p(0) = 1$, $p(1) = 0$, $p(2) = 0$, and $p(3) = 1$, so $g_b(\sigma) = p(k_b(\sigma))$ for every $\sigma \in S_n$. Since $k_b(\sigma) = \sum_{u, v \in B_b} T_{uv}(\sigma)$ and $T_{uv}(\sigma)T_{u'v'}(\sigma)$ vanishes whenever $(u = u', v \ne v')$ or $(u \ne u', v = v')$ and equals $T_{uv}(\sigma)$ when $(u, v) = (u', v')$, we obtain
$$k_b(\sigma)\bigl(k_b(\sigma) - 1\bigr) \;=\; \sum_{\substack{u_1, u_2 \in B_b \\ u_1 \ne u_2}} \sum_{\substack{v_1, v_2 \in B_b \\ v_1 \ne v_2}} T_{(u_1,u_2),(v_1,v_2)}(\sigma).$$
Hence $g_b$ is a real linear combination of $0$-, $1$-, and $2$-coset indicators (each $m$-coset indicator with $m \le 2r$ is a sum of $2r$-coset indicators whenever $n \ge 2r$).

Multiplying over $b = 1, \dots, r$ expresses $f_r(\sigma) = \prod_{b=1}^r g_b(\sigma)$ as a real linear combination of products of at most $2r$ point-pair indicators $\prod_{s=1}^\ell T_{u_s v_s}(\sigma)$ ($\ell \le 2r$). Every such product is either identically $0$ (if two factors conflict on a domain or codomain point) or, after deleting duplicate factors, equals a single $m$-coset indicator with $0 \le m \le 2r$. By Theorem `thm:characterization` of `1511.08694v2`, $U_t = \mathrm{Span}\{T_{IJ} : |I| = |J| = t\}$ contains every $m$-coset indicator for $m \le t$ (provided $n \ge t$). Therefore $f_r \in U_{2r} \subseteq U_{2r+1}$, so $(f_r)_t = f_r$ and $\mathbb{E}[(f_r - (f_r)_t)^2] = 0$ for both $t = 2r$ and $t = 2r+1$.

### Step 2: Lower bound on $|\mathcal{A}_r|$
For any single block $b \in [r]$ and uniformly random $\sigma \in S_n$:
- $\Pr[k_b(\sigma) = 1] = \binom{3}{1}\binom{3}{1}\frac{(n-3)(n-4)(n-3)!}{n!} = \frac{9(n-3)(n-4)}{n(n-1)(n-2)}$,
- $\Pr[k_b(\sigma) = 2] = \binom{3}{2}\binom{3}{2}\cdot 2!\cdot\frac{(n-3)(n-3)!}{n!} = \frac{18(n-3)}{n(n-1)(n-2)}$.
Summing gives $\Pr[k_b(\sigma) \in \{1, 2\}] = \frac{9(n-3)(n-2)}{n(n-1)(n-2)} = \frac{9(n-3)}{n(n-1)} < \frac{9}{n}$. (This agrees with `1511.08694v2` line 1178.) By the union bound, since $n \ge 10{,}000\,r$,
$$\frac{|\mathcal{A}_r|}{n!} \;=\; 1 - \Pr[\exists b \in [r] : k_b(\sigma) \in \{1, 2\}] \;\ge\; 1 - \frac{9r}{n} \;\ge\; 0.999.$$

### Step 3: Bounding permutations with many hits inside $U_r^{\mathrm{pts}}$
Let $r \ge 4$, $n \ge 10{,}000\,r$, and let $k := \lceil r / 2 \rceil$ (so $r/2 \le k \le \frac{5}{8}r$). Define the bad event $\mathcal{E} := \{\sigma \in S_n : |\sigma(U_r^{\mathrm{pts}}) \cap U_r^{\mathrm{pts}}| \ge k\}$. Every $\sigma \in \mathcal{E}$ maps some $k$-subset $X \subseteq U_r^{\mathrm{pts}}$ bijectively onto some $k$-subset $Y \subseteq U_r^{\mathrm{pts}}$. By a union bound over all choices of $(X, Y)$ and bijections $X \to Y$,
$$\frac{|\mathcal{E}|}{n!} \;\le\; \binom{3r}{k}^2 k! \cdot \frac{(n-k)!}{n!} \;=\; \binom{3r}{k} \prod_{j=0}^{k-1} \frac{3r - j}{n - j} \;\le\; 2^{3r} \left(\frac{3r}{n - k}\right)^k.$$
Since $n \ge 10{,}000\,r$ and $k < r$, we have $\frac{3r}{n - k} \le \frac{3}{9{,}999} < 0.0004 = (0.02)^2$, and since $k \ge r/2$, we get $(0.0004)^k \le (0.02)^r$. Therefore
$$\frac{|\mathcal{E}|}{n!} \;\le\; 8^r \cdot (0.02)^r \;=\; (0.16)^r \;\le\; (0.16)^4 \;=\; 0.00065536 \;<\; 0.001.$$
*(For $r \in \{1, 2, 3\}$ and $n \ge 10{,}000\,r^2$, taking $k = 1$ gives $|\mathcal{E}|/n! \le (3r)^2 / n \le 9/10{,}000 < 0.001$.)*

### Step 4: Double-counting flip transitions out of $\mathcal{C} \cap \mathcal{A}_r$
Fix $t \in \{2r, 2r+1\}$ with $r \ge 4$ and $n \ge 10{,}000\,r$ (or $r \in \{1,2,3\}$, $t = 2r$, and $n \ge 10{,}000\,r^2$), and let $\mathcal{C} \subset S_n$ be **any** union of $t$-cosets.

If $|\mathcal{A}_r \triangle \mathcal{C}| \ge 0.001\,n!$, then since $|\mathcal{A}_r| \le n!$ and $r/n \le 1/10{,}000$, we immediately have
$$|\mathcal{A}_r \triangle \mathcal{C}| \;\ge\; 0.001\,|\mathcal{A}_r| \;\ge\; \frac{r}{50\,n}\,|\mathcal{A}_r|.$$
(And for $r \in \{1,2,3\}$, $0.001 \ge \frac{r}{50\,n}$ holds for all $n \ge 50\,r$, hence all $n \ge 10{,}000\,r^2$.)

Assume therefore that $|\mathcal{A}_r \triangle \mathcal{C}| < 0.001\,n!$. Then $|\mathcal{C} \cap \mathcal{A}_r| \ge |\mathcal{A}_r| - |\mathcal{A}_r \setminus \mathcal{C}| > 0.999\,n! - 0.001\,n! = 0.998\,n!$. Let
$$\mathcal{G} \;:=\; (\mathcal{C} \cap \mathcal{A}_r) \setminus \mathcal{E},$$
so $|\mathcal{G}| > (0.998 - 0.001)\,n! = 0.997\,n!$.

For each $\sigma \in \mathcal{G}$, since $\sigma \in \mathcal{C}$ and $\mathcal{C}$ is a union of $t$-cosets, fix one $t$-coset $T_{I, J} \subseteq \mathcal{C}$ containing $\sigma$ (where we abuse notation slightly to identify the tuples $I, J$ with their underlying $t$-element subsets of $[n]$, so $\sigma(I) = J$ and $|I| = |J| = t$). Define the sets of blocks:
- $S_1 := \{b \in [r] : B_b \subseteq I \text{ and } k_b(\sigma) = 3\}$ (so $\sigma(B_b) = B_b$ and $B_b \subseteq I \cap J$),
- $S_2 := \{b \in [r] : B_b \subseteq I \text{ and } k_b(\sigma) = 0\}$ (so $\sigma(B_b) \cap B_b = \emptyset$),
- $S_3 := \{b \in [r] : B_b \subseteq J \text{ and } k_b(\sigma) = 0\}$ (so $\sigma^{-1}(B_b) \cap B_b = \emptyset$),
- $U(\sigma) := [r] \setminus (S_1 \cup S_2 \cup S_3)$.

Because $\sigma \in \mathcal{A}_r$, every block $b \in [r]$ has $k_b(\sigma) \in \{0, 3\}$. Thus every $b \in U(\sigma)$ satisfies both $|I \cap B_b| \le 2$ and $|J \cap B_b| \le 2$.

We lower-bound $|U(\sigma)|$: set $A := \bigcup_{b \in S_1 \cup S_2} B_b \subseteq I$ and $B := \sigma^{-1}(\bigcup_{b \in S_3} B_b) \subseteq I$. Since the blocks $B_b$ are pairwise disjoint and $S_1 \cap S_2 = \emptyset$, we have $|A| = 3|S_1| + 3|S_2|$ and $|B| = 3|S_3|$. Since $S_1 \cap S_3 = \emptyset$ and $\sigma(B_b) = B_b$ for all $b \in S_1$, every element $x \in A \cap B$ belongs to $\bigcup_{b \in S_2} B_b \subseteq U_r^{\mathrm{pts}}$ and satisfies $\sigma(x) \in \bigcup_{b \in S_3} B_b \subseteq U_r^{\mathrm{pts}}$. Because $\sigma \notin \mathcal{E}$, we have $|A \cap B| \le |\sigma(U_r^{\mathrm{pts}}) \cap U_r^{\mathrm{pts}}| < k$. Therefore
$$t \;=\; |I| \;\ge\; |A \cup B| \;=\; |A| + |B| - |A \cap B| \;>\; 3(|S_1| + |S_2| + |S_3|) - k \;\ge\; 3|S_1 \cup S_2 \cup S_3| - k.$$
Because $|S_1 \cup S_2 \cup S_3|$ is an integer strictly less than $(t + k)/3$, we have $|S_1 \cup S_2 \cup S_3| \le \lfloor (t + k - 1)/3 \rfloor$ and therefore $|U(\sigma)| \ge r - \lfloor (t + k - 1)/3 \rfloor$. For $r \ge 4$ and $t \in \{2r, 2r+1\}$ (with $k = \lceil r/2 \rceil \le \frac{r+1}{2}$): when $r \ge 12$, $(t + k)/3 \le \frac{2r + 1 + (r+1)/2}{3} = \frac{5r+3}{6} \le \frac{7r}{8}$, so $|U(\sigma)| > \frac{r}{8}$; when $4 \le r \le 11$, direct evaluation of $r - \lfloor (2r + 1 + \lceil r/2 \rceil - 1)/3 \rfloor$ gives $(r, \text{LB}) = (4,1),(5,1),(6,1),(7,1),(8,2),(9,2),(10,2),(11,2)$, every entry strictly exceeding $r/8$ (and since $t = 2r < 2r+1$, the same holds for $t = 2r$). For $r \in \{1, 2, 3\}$, $t = 2r$, and $k = 1$, we have $\sigma(U_r^{\mathrm{pts}}) \cap U_r^{\mathrm{pts}} = \emptyset$, so $A \cap B = \emptyset$ and $S_1 = \emptyset$, yielding $3|S_1 \cup S_2 \cup S_3| \le 2r$ and hence $|U(\sigma)| \ge \frac{1}{3}r > \frac{1}{8}r$.

Now define a directed bipartite edge set $E \subseteq \mathcal{G} \times (\mathcal{C} \setminus \mathcal{A}_r)$ as follows. For each $\sigma \in \mathcal{G}$ and each block $b \in U(\sigma)$, choose an element $x^* \in B_b \setminus I$ (which exists since $|I \cap B_b| \le 2$) and an element $y^*$ as follows:
- **Case A ($k_b(\sigma) = 0$):** Choose $y^* \in B_b \setminus J$ (which exists since $|J \cap B_b| \le 2$), and put $w := \sigma^{-1}(y^*)$. Since $\sigma(I) = J$ and $y^* \notin J$, we have $w \notin I$. Since $\sigma(B_b) \cap B_b = \emptyset$ and $\sigma(w) = y^* \in B_b$, we have $w \notin B_b$ (in particular $w \ne x^*$). Put $\tau := \sigma \circ (x^*, w)$, so $\tau(x^*) = y^* \in B_b$, $\tau(w) = \sigma(x^*) \notin B_b$, and $\tau(u) = \sigma(u)$ for all $u \notin \{x^*, w\}$. Then:
  - $\tau|_I = \sigma|_I$ (since $x^*, w \notin I$), so $\tau \in T_{I, J} \subseteq \mathcal{C}$;
  - $k_b(\tau) = k_b(\sigma) + 1 = 1$, so $\tau \notin \mathcal{A}_r$ (i.e., $\tau \in \mathcal{C} \setminus \mathcal{A}_r$).
- **Case B ($k_b(\sigma) = 3$):** Since $|J \cup U_r^{\mathrm{pts}}| \le t + 3r \le 6r < n$, choose $y^* \in [n] \setminus (J \cup U_r^{\mathrm{pts}})$ and put $w := \sigma^{-1}(y^*)$. Then $w \notin I$ (since $y^* \notin J$) and $w \notin B_b$ (since $\sigma(B_b) = B_b \subseteq U_r^{\mathrm{pts}}$ while $y^* \notin U_r^{\mathrm{pts}}$; in particular $w \ne x^*$). Put $\tau := \sigma \circ (x^*, w)$. Then:
  - $\tau|_I = \sigma|_I$ (since $x^*, w \notin I$), so $\tau \in T_{I, J} \subseteq \mathcal{C}$;
  - $k_b(\tau) = k_b(\sigma) - 1 = 2$, so $\tau \notin \mathcal{A}_r$ (i.e., $\tau \in \mathcal{C} \setminus \mathcal{A}_r$).

Include the pair $(\sigma, \tau)$ in $E$.

1. **Lower bound on $|E|$:** Fix $\sigma \in \mathcal{G}$. If two blocks $b_1 \ne b_2 \in U(\sigma)$ yield the same permutation $\tau$, then the transpositions $(x_1^*, w_1)$ and $(x_2^*, w_2)$ coincide, so $\{x_1^*, w_1\} = \{x_2^*, w_2\}$. Since $x_1^* \in B_{b_1}$, $x_2^* \in B_{b_2}$, and $B_{b_1} \cap B_{b_2} = \emptyset$, this forces $x_1^* = w_2$ and $x_2^* = w_1$; hence at most $2$ blocks $b \in U(\sigma)$ can yield the same $\tau$. Therefore each $\sigma \in \mathcal{G}$ has out-degree at least $|U(\sigma)|/2 > r / 16$, so
   $$|E| \;\ge\; |\mathcal{G}| \cdot \frac{r}{16} \;>\; \frac{0.997}{16}\,r\,n!.$$

2. **Upper bound on in-degree in $E$:** Fix any $\tau \in \mathcal{C} \setminus \mathcal{A}_r$, and consider any $(\sigma, \tau) \in E$ produced from some block $b \in [r]$ and transposition $(x^*, w)$ with $x^* \in B_b$ and $w \notin B_b$. Because $\sigma = \tau \circ (x^*, w) \in \mathcal{A}_r$, every block $b' \in [r]$ with $k_{b'}(\tau) \in \{1, 2\}$ must contain either $x^*$ or $w$ (otherwise $k_{b'}(\tau) = k_{b'}(\sigma) \in \{0, 3\}$). Thus $\tau$ has at most $2$ blocks $b'$ with $k_{b'}(\tau) \in \{1, 2\}$, so there are at most $2$ choices for $b$ (namely those with $k_b(\tau) \in \{1, 2\}$). Once $b$ is chosen:
   - If $k_b(\tau) = 1$ (Case A), then $x^*$ is the **unique** element of $B_b$ with $\tau(x^*) \in B_b$ ($1$ choice), and $w \in [n] \setminus B_b$ has at most $n - 3 < n$ choices.
   - If $k_b(\tau) = 2$ (Case B), then $x^*$ is the **unique** element of $B_b$ with $\tau(x^*) \notin B_b$ ($1$ choice), and since $\tau(w) = \sigma(x^*)$ is the **unique** element of $B_b \setminus \tau(B_b)$, $w$ is uniquely determined ($1 < n$ choice).
   - In both cases, $\sigma = \tau \circ (x^*, w)$ is uniquely determined by $(b, x^*, w)$.
   Hence the in-degree of every $\tau \in \mathcal{C} \setminus \mathcal{A}_r$ is at most $2(n - 3) < 2n$.

Combining (1) and (2) gives
$$|\mathcal{A}_r \triangle \mathcal{C}| \;\ge\; |\mathcal{C} \setminus \mathcal{A}_r| \;\ge\; \frac{|E|}{2n} \;>\; \frac{0.997}{32}\,\frac{r}{n}\,n! \;>\; \frac{r}{50\,n}\,|\mathcal{A}_r|.$$
*(Note: $\frac{0.997}{32} = 0.03115625 > 0.02 = \frac{1}{50}$, and $n! \ge |\mathcal{A}_r|$.)*

For $r = \lfloor n / 10{,}000 \rfloor$, $t = 2r$, and any $n \ge 40{,}000$, we have $r \ge 4$ and $r/n \ge 1/12{,}500$, so $|\mathcal{A}_r \triangle \mathcal{C}| \ge \frac{1}{625{,}000}|\mathcal{A}_r|$, contradicting $|\mathcal{A}_r \triangle \mathcal{C}| \le \frac{C_0}{n}|\mathcal{A}_r|$ for every $n > 625{,}000\,C_0$. For any fixed $t \ge 8$, setting $r = \lfloor t / 2 \rfloor \ge 4$ (so $t \in \{2r, 2r+1\}$) and taking any $n \ge 5{,}000\,t \ge 10{,}000\,r$ gives $C_0 \ge \frac{r}{50} \ge \frac{t - 1}{100} = \Omega(t)$ (and similarly for $t = 2, 4, 6$ with $r = t/2$ and $n \ge 10{,}000\,r^2$, $C_0 \ge r/50$). Note that the weakened statement allowing $C_0$ to depend on $t$ (or replacing $1/n$ by $t/n$) remains open. $\blacksquare$

---

## Remark (Why the Conjecture Failed)
In `1511.08694v2` L1176, the authors exhibited $\mathcal{A}_1 = \{\sigma \in S_n : |\sigma([3]) \cap [3]| \in \{0, 3\}\} \in U_2$ to show that the error term must be at least $\Omega(1/n)|\mathcal{A}|$. Taking the intersection of $r = \lfloor t/2 \rfloor$ independent disjoint copies yields a Boolean function in $U_{2r} \subseteq U_t$ whose distance to every union of $t$-cosets scales as $\Theta(t/n)|\mathcal{A}|$ (achieved up to constants by $\mathcal{C} = S_n$ when $n \ge 18r$, since $|S_n \setminus \mathcal{A}_r| \le \frac{9r}{n}n!$), **not** $O(1/n)|\mathcal{A}|$. Thus Conjecture `conj:main` requires replacing $C_0(\epsilon + 1/n)$ by at least $\Omega(t/n)$ (or allowing $C_0$ to depend on $t$).
