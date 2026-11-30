# Proof of Affirmative Settlement: Constructive $\nu$-$s$-Gales and $\nu$-$s$-Supergales Coincide for All Computable Strictly Positive Measures (`fenner-cs0208044-gales-supergales-balance`)

*(Settling Stephen A. Fenner, `"Gales and supergales are equivalent for defining constructive Hausdorff dimension"`, `arXiv:cs/0208044v1`, Section 4 "Further Research", ll. 359–367; and generalizing Theorem 3.2 `thm:main`, ll. 244–249.)*

---

## 1. Main Results

Recall from `arXiv:cs/0208044v1` §2 (`L102–158`, `L200–207`, `L361–367`):
- A probability measure $\nu : \{0,1\}^* \to [0, 1]$ satisfies $\nu(\lambda) = 1$ and $\nu(w) = \nu(w0) + \nu(w1)$ for all $w \in \{0,1\}^*$. It is *computable* if there is a computable $\nu' : \{0,1\}^* \times \mathbb{N} \to \mathbb{Q}$ with $|\nu'(x, r) - \nu(x)| \le 2^{-r}$ for all $x, r$.
- For $s \in [0, \infty)$, a $\nu$-$s$-supergale is a function $d : \{0,1\}^* \to [0, \infty)$ satisfying $\nu(w)^s d(w) \ge \nu(w0)^s d(w0) + \nu(w1)^s d(w1)$ for all $w \in \{0,1\}^*$; a $\nu$-$s$-gale satisfies equality for all $w$. It is *constructive* (lower semicomputable) if there is a computable $h : \{0,1\}^* \times \mathbb{N} \to \mathbb{Q}$ such that $h(w, r) \le h(w, r+1) < d(w)$ and $\lim_{r \to \infty} h(w, r) = d(w)$ for all $w, r$. Its success set is $S^\infty[d] := \{ z \in \{0,1\}^\infty \mid \limsup_{w \sqsubset z} d(w) = \infty \}$.
- A computable strictly positive measure $\nu > 0$ is *weakly balanced* (`L361–365`) if there exists $\epsilon > 0$ such that $S^\infty[f] = \emptyset$ where $f(w) := 2^{\epsilon |w|} \nu(w)$.

**Theorem 1 (Complete Elimination of the Balance Condition for $\nu > 0$).**
*Let $\nu : \{0,1\}^* \to (0, 1]$ be any computable strictly positive probability measure on $\mathbf{C} = \{0,1\}^\infty$ (in particular, any weakly balanced measure $\nu$), let $s \in [0, \infty)$, let $d$ be any constructive $\nu$-$s$-supergale, and let $s' > s$ be computable. Then there exists a constructive $\nu$-$s'$-gale $d'$ such that $S^\infty[d] \subseteq S^\infty[d']$.*

**Corollary 1 (Affirmative Answer to Section 4 `L359–367` & Constructive $\nu$-Dimension Equivalence).**
*Theorem 3.2 of `arXiv:cs/0208044v1` holds for all weakly balanced computable probability measures $\nu$ (and all computable strictly positive probability measures $\nu > 0$). Consequently, for every computable strictly positive $\nu > 0$ and every $X \subseteq \mathbf{C}$,*
$$\dim_\nu(X) = \inf \bigl\{ s \in [0, \infty) \mid \exists \text{ constructive }\nu\text{-}s\text{-gale } d' \text{ with } X \subseteq S^\infty[d'] \bigr\}.$$

*(Boundary remark on measures vanishing on some strings: if $\nu(w) = 0$ is permitted—explicitly excluded in Fenner's definition of weakly balanced at `L364`—Fenner's eq. (1) divides by $\nu(w)^{s'}$ and the zero set $\{w : \nu(w) = 0\}$ is only $\Pi_1^0$.)*

**Proposition 2 (Strict Separation & Divergence of Fenner's Original $U_i$ Construction on Weakly Balanced Measures).**
*There exist a computable strictly positive weakly balanced probability measure $\nu$ (that is not well-balanced) and, for every computable $0 < s < s' < \infty$, a computable $\nu$-$s$-supergale $d$ such that Fenner's level-set sum $\sum_{w \in U_i} \nu(w)^{s'}$ over $U_i = \{w \in \{0,1\}^* \mid d(w) > 2^i\}$ diverges to $+\infty$ for every $i \in \mathbb{N}$, proving that the measure-threshold cutset modification in Theorem 1 is genuinely necessary.*

---

## 2. Proof of Theorem 1 and Corollary 1

### 2.1. Prefix-Free Supergale Conservation

**Lemma 1 (Prefix-Free Conservation).**
*Let $\nu : \{0,1\}^* \to (0, 1]$ be a probability measure, $s \in [0, \infty)$, and $d$ be a $\nu$-$s$-supergale. For every prefix-free subset $P \subseteq \{0,1\}^*$,*
$$\sum_{w \in P} \nu(w)^s d(w) \le d(\lambda).$$

*Proof.* First assume $F \subseteq \{0,1\}^*$ is finite and prefix-free, and induct on $L := \max_{w \in F} |w|$ (setting $L = 0$ if $F = \emptyset$). If $L = 0$, then $F \subseteq \{\lambda\}$ and $\sum_{w \in F} \nu(w)^s d(w) \le \nu(\lambda)^s d(\lambda) = d(\lambda)$ (since $\nu(\lambda)=1$). For $L \ge 1$, let $S_L := \{u \in \{0,1\}^{L-1} \mid u0 \in F \text{ or } u1 \in F\}$ and form $F' := (F \setminus \{u0, u1 : u \in S_L\}) \cup S_L$. Because $F$ is prefix-free, no $u \in S_L$ has a proper prefix in $F$ and no element of $F \setminus \{u0, u1 : u \in S_L\}$ extends any $u \in S_L$; hence $F'$ is prefix-free with $\max_{w \in F'} |w| \le L - 1$. Using non-negativity of $d$ and the supergale inequality $\nu(u0)^s d(u0) + \nu(u1)^s d(u1) \le \nu(u)^s d(u)$ for each $u \in S_L$, we get $\sum_{w \in F} \nu(w)^s d(w) \le \sum_{w \in F'} \nu(w)^s d(w) \le d(\lambda)$. For an arbitrary (possibly infinite) prefix-free set $P$, taking the supremum over all finite subsets $F \subseteq P$ gives $\sum_{w \in P} \nu(w)^s d(w) \le d(\lambda)$. $\square$

### 2.2. Computable Monotone Measure-Threshold Cutsets

Let $\nu' : \{0,1\}^* \times \mathbb{N} \to \mathbb{Q}$ satisfy $|\nu'(x, r) - \nu(x)| \le 2^{-r}$ for all $x \in \{0,1\}^*$ and $r \in \mathbb{N}$. For each integer $m \ge 1$, define $\hat{\nu}_m : \{0,1\}^* \to \mathbb{Q}$ recursively on string length by:
$$\hat{\nu}_m(\lambda) := 1, \qquad \hat{\nu}_m(wb) := \min\Bigl(\hat{\nu}_m(w),\; \nu'(wb,\, |wb| + m + 2) + 2^{-|wb|-m-2}\Bigr) \quad (b \in \{0,1\}).$$
Define the cutset
$$C_m := \bigl\{ w \in \{0,1\}^* \mid \hat{\nu}_m(w) \le 2^{-m} \text{ and } \forall u \sqsubset w,\; \hat{\nu}_m(u) > 2^{-m} \bigr\}.$$

**Lemma 2 (Cutset Invariants & $4^s$ Inter-Cutset Bound).**
*For every integer $m \ge 1$:*
1. $\hat{\nu}_m$ *is total computable in $\mathbb{Q}$ uniformly in $m$, monotone non-increasing along every branch ($\hat{\nu}_m(wb) \le \hat{\nu}_m(w)$), and satisfies*
   $$\nu(x) \le \hat{\nu}_m(x) \le \nu(x) + 2^{-|x|-m-1} \qquad (\forall x \in \{0,1\}^*).$$
2. $C_m$ *is decidable (uniformly in $m$), strictly prefix-free, $\lambda \notin C_m$, and every $w \in C_m$ satisfies $\nu(w) \le 2^{-m}$.*
3. *For any $u \in \{0,1\}^*$ having no prefix in $C_{m+1}$, we have $\nu(u) > 2^{-(m+2)}$.*
4. *For any non-atomic sequence $z \in \{0,1\}^\infty$ (meaning $\lim_{u \sqsubset z} \nu(u) = 0$), every $m \ge 1$ admits a unique prefix $w_m \sqsubset z$ in $C_m$, and these prefixes satisfy $w_1 \sqsubseteq w_2 \sqsubseteq w_3 \sqsubseteq \cdots$. Moreover, for every $u \in \{0,1\}^*$ with $w_m \sqsubseteq u \sqsubset w_{m+1}$, we have $\nu(w_m) / \nu(u) < 4$, and therefore any $\nu$-$s$-supergale $d$ satisfies*
   $$d(u) \le 4^s\, d(w_m).$$

*Proof.*
1. Computability and $\hat{\nu}_m(wb) \le \hat{\nu}_m(w)$ are immediate from the recursive definition. For $r = |wb| + m + 2$, $|\nu'(wb, r) - \nu(wb)| \le 2^{-r}$ gives $\nu(wb) \le \nu'(wb, r) + 2^{-r} \le \nu(wb) + 2^{-|wb|-m-1}$. By induction on $|x|$: at $x = \lambda$, $\hat{\nu}_m(\lambda) = 1 = \nu(\lambda) \in [\nu(\lambda), \nu(\lambda) + 2^{-m-1}]$; for $x = wb$, the inductive hypothesis yields $\hat{\nu}_m(w) \ge \nu(w) \ge \nu(wb)$, so $\hat{\nu}_m(wb)$ is the minimum of two quantities at least $\nu(wb)$, giving $\hat{\nu}_m(wb) \ge \nu(wb)$, while $\hat{\nu}_m(wb) \le \nu'(wb, r) + 2^{-r} \le \nu(wb) + 2^{-|wb|-m-1}$.
2. Decidability and prefix-freeness follow from total computability of $\hat{\nu}_m$ and minimal-prefix selection. Since $\hat{\nu}_m(\lambda) = 1 > 2^{-m}$ for $m \ge 1$, $\lambda \notin C_m$. Every $w \in C_m$ has $\nu(w) \le \hat{\nu}_m(w) \le 2^{-m}$.
3. If $u$ has no prefix in $C_{m+1}$, then monotonicity of $\hat{\nu}_{m+1}$ forces $\hat{\nu}_{m+1}(u) > 2^{-(m+1)}$. By (1) for $m+1$,
   $$\nu(u) \ge \hat{\nu}_{m+1}(u) - 2^{-|u|-(m+1)-1} > 2^{-(m+1)} - 2^{-(m+2)} = 2^{-(m+2)}.$$
4. If $\lim_{u \sqsubset z} \nu(u) = 0$, then $\hat{\nu}_m(u) \le \nu(u) + 2^{-|u|-m-1} \to 0$ along $z$, so the shortest prefix $w_m \sqsubset z$ with $\hat{\nu}_m(w_m) \le 2^{-m}$ exists and is unique. Since $\lambda \notin C_{m+1}$, $|w_{m+1}| \ge 1$. Using $\nu(w_{m+1}) \le 2^{-(m+1)}$ from (2) and applying (1) to $w_{m+1}$ at index $m$ gives
   $$\hat{\nu}_m(w_{m+1}) \le \nu(w_{m+1}) + 2^{-|w_{m+1}| - m - 1} \le 2^{-(m+1)} + 2^{-m-2} = \frac{3}{4} \cdot 2^{-m} < 2^{-m}.$$
   By minimal-prefix choice of $w_m$, $w_m \sqsubseteq w_{m+1}$. For any $u$ with $w_m \sqsubseteq u \sqsubset w_{m+1}$, $u$ has no prefix in $C_{m+1}$, so (3) gives $\nu(u) > 2^{-(m+2)}$ while $\nu(w_m) \le 2^{-m}$; hence $\nu(w_m)/\nu(u) < 4$. Iterating the supergale condition $\nu(vb)^s d(vb) \le \nu(v)^s d(v)$ along the path from $w_m$ to $u$ yields $\nu(u)^s d(u) \le \nu(w_m)^s d(w_m)$, and thus $d(u) \le (\nu(w_m)/\nu(u))^s d(w_m) \le 4^s d(w_m)$ (which holds trivially at $s = 0$ as $d(u) \le d(w_m)$). $\square$

### 2.3. Construction and Verification of the Constructive $\nu$-$s'$-Gale $d'$

*Proof of Theorem 1.*
First handle edge cases for $d(\lambda)$:
- If $d(\lambda) = 0$, since $\nu(w) > 0$ for all $w$ and $s \ge 0$, $\nu(w)^s > 0$, so induction via $\nu(w)^s d(w) \ge \nu(w0)^s d(w0) + \nu(w1)^s d(w1)$ gives $d(w) = 0$ everywhere and $S^\infty[d] = \emptyset$; any constructive $\nu$-$s'$-gale (e.g. $d_{\{\lambda\}}^{s'}$ below) suffices.
- If $d(\lambda) > 0$, choose $K \in \mathbb{N}$ with $2^K \ge d(\lambda)$ and replace $d$ by the rational rescaling $\tilde{d} := 2^{-K} d$, which is a constructive $\nu$-$s$-supergale with $\tilde{d}(\lambda) \le 1$ and $S^\infty[\tilde{d}] = S^\infty[d]$. Thus we assume $d(\lambda) \le 1$ below. (Note $s' > s \ge 0$, so $s' > 0$.)

For each $i \ge 1$, define
$$U_i' := \bigcup_{m=1}^{\infty} \bigl\{ w \in C_m \mid d(w) > 2^i \bigr\}.$$
Since $C_m$ is uniformly decidable and $d$ is lower semicomputable, $\{(i, w) \mid w \in U_i'\}$ is c.e.

1. **Convergence of $\sum_{w \in U_i'} \nu(w)^{s'}$:**
   For each fixed $m \ge 1$, Lemma 1 applied to the prefix-free set $C_m$ gives $\sum_{w \in C_m} \nu(w)^s d(w) \le d(\lambda) \le 1$. By Lemma 2(2), every $w \in C_m$ has $\nu(w) \le 2^{-m}$. Since $s' - s > 0$,
   $$\sum_{w \in C_m \cap U_i'} \nu(w)^{s'} \le 2^{-(s'-s)m} \sum_{w \in C_m \cap U_i'} \nu(w)^s \le 2^{-(s'-s)m - i} \sum_{w \in C_m} \nu(w)^s d(w) \le 2^{-(s'-s)m - i}.$$
   Summing over all $m \ge 1$ (overcounting strings appearing in multiple $C_m$ can only increase the bound):
   $$M_i := \sum_{w \in U_i'} \nu(w)^{s'} \le \sum_{m=1}^{\infty} 2^{-(s'-s)m - i} = 2^{-i} \frac{2^{-(s'-s)}}{1 - 2^{-(s'-s)}} < \infty.$$

2. **Exact $\nu$-$s'$-gale equality for $d_U^{s'}$:**
   For any $U \subseteq \{0,1\}^*$ with $\sum_{x \in U} \nu(x)^{s'} < \infty$, define Fenner's function (`cs/0208044` eq. (1), `L256–259`):
   $$d_U^{s'}(w) := \frac{1}{\nu(w)^{s'}} \left( \sum_{u : wu \in U} \nu(wu)^{s'} + \sum_{n < |w| : w[0..(n-1)] \in U} \frac{\nu(w[0..(n-1)])^{s'}}{2^{|w|-n}} \right),$$
   where $w[0..(-1)] := \lambda$ for $n = 0$. Note $d_U^{s'}(\lambda) = \sum_{x \in U} \nu(x)^{s'} < \infty$. Partition $U = \bigsqcup_{j=0}^\infty V_j$ into prefix-free sets $V_j := \{x \in U \mid |\{y \in U : y \sqsubset x\}| = j\}$. For each prefix-free $V_j$ and every $w \in \{0,1\}^*$:
   - If some proper prefix $v = w[0..(n-1)]$ ($n < |w|$) lies in $V_j$, then no other prefix or extension of $w$ lies in $V_j$, so $\nu(w)^{s'} d_{V_j}^{s'}(w) = \nu(v)^{s'} 2^{-(|w|-n)} = \nu(w0)^{s'} d_{V_j}^{s'}(w0) + \nu(w1)^{s'} d_{V_j}^{s'}(w1)$.
   - If $w \in V_j$, then $\nu(w)^{s'} d_{V_j}^{s'}(w) = \nu(w)^{s'}$, while $w$ is the unique prefix of $w0$ and $w1$ in $V_j$, so $\nu(w0)^{s'} d_{V_j}^{s'}(w0) + \nu(w1)^{s'} d_{V_j}^{s'}(w1) = \frac{1}{2}\nu(w)^{s'} + \frac{1}{2}\nu(w)^{s'} = \nu(w)^{s'}$.
   - Otherwise, $\{y \in V_j : w \sqsubseteq y\} = \{y \in V_j : w0 \sqsubseteq y\} \sqcup \{y \in V_j : w1 \sqsubseteq y\}$, giving $\nu(w)^{s'} d_{V_j}^{s'}(w) = \nu(w0)^{s'} d_{V_j}^{s'}(w0) + \nu(w1)^{s'} d_{V_j}^{s'}(w1)$.
   Because every term is non-negative and $\sum_{x \in U} \nu(x)^{s'} < \infty$, Tonelli's theorem gives $d_U^{s'}(w) = \sum_{j=0}^\infty d_{V_j}^{s'}(w) < \infty$ and $\nu(w)^{s'} d_U^{s'}(w) = \nu(w0)^{s'} d_U^{s'}(w0) + \nu(w1)^{s'} d_U^{s'}(w1)$ for all $w \in \{0,1\}^*$.

3. **Definition of $d'$ and constructivity:**
   Include the baseline $d_{\{\lambda\}}^{s'}(w) = 2^{-|w|} \nu(w)^{-s'} > 0$ (`d_{\{\lambda\}}^{s'}(\lambda) = 1`), and define
   $$d'(w) := d_{\{\lambda\}}^{s'}(w) + \sum_{i=1}^{\infty} i \cdot d_{U_i'}^{s'}(w).$$
   At the root, $d'(\lambda) = 1 + \sum_{i=1}^\infty i M_i \le 1 + \frac{2^{-(s'-s)}}{1 - 2^{-(s'-s)}} \sum_{i=1}^\infty i 2^{-i} < \infty$. By linearity and Tonelli's theorem, $d'$ is a well-defined $\nu$-$s'$-gale with $d'(w) \ge 2^{-|w|} \nu(w)^{-s'} > 0$ everywhere.

   To verify constructivity (`L108–117`), observe that because $\nu > 0$ and $s' > 0$ are computable, for every $x \in \{0,1\}^*$ we can find $r_0$ with $\nu'(x, r_0) - 2^{-r_0} > 0$, obtaining a computable positive lower bound $l_x \in \mathbb{Q}_{>0}$ with $\nu(x) \in [l_x, 1]$; since $(a, b) \mapsto a^b$ has a computable modulus of uniform continuity on $[l_x, 1] \times [0, \lceil s' \rceil + 1]$, rational bounds $0 < \underline{p}_r(x) \le \nu(x)^{s'} \le \overline{p}_r(x)$ with $\overline{p}_r(x) - \underline{p}_r(x) \le 2^{-r}$ are uniformly computable in $(x, r)$. Let $h : \{0,1\}^* \times \mathbb{N} \to \mathbb{Q}$ witness lower semicomputability of $d$, and at stage $r \in \mathbb{N}$ form the finite computable set
   $$U_{i, r}' := \bigcup_{m=1}^{r} \bigl\{ x \in C_m \mid |x| \le r \text{ and } h(x, r) > 2^i \bigr\} \qquad (1 \le i \le r).$$
   Substituting finite sums over $U_{i, r}'$, replacing $\nu(y)^{s'}$ in the numerators by $\underline{p}_{r + |y| + 4}(y)$ and $\nu(w)^{s'}$ in the denominator by $\overline{p}_{r + |w| + 4}(w)$ yields a computable rational lower bound $S_r(w) \le d_{\{\lambda\}}^{s'}(w) + \sum_{i=1}^r i \cdot d_{U_{i,r}'}^{s'}(w) \le d'(w)$ with $\lim_{r \to \infty} S_r(w) = d'(w)$. Since $d'(w) > 0$ and $S_r(w) > 0$ (via the $d_{\{\lambda\}}^{s'}$ term), setting $A_r(w) := (1 - 2^{-r-2}) S_r(w)$ and $d''(w, r) := \max_{0 \le k \le r} A_k(w)$ satisfies $d''(w, r) \le d''(w, r+1) < d'(w)$ strictly and $\lim_{r \to \infty} d''(w, r) = d'(w)$. Hence $d'$ is constructive.

4. **Success set inclusion $S^\infty[d] \subseteq S^\infty[d']$:**
   Let $z \in S^\infty[d]$. First, $z$ cannot be an atom of $\nu$: if $\nu(u) \ge \alpha > 0$ for all $u \sqsubset z$, then $\nu(u)^s d(u) \le d(\lambda) \le 1$ yields $d(u) \le \alpha^{-s}$ for all $u \sqsubset z$, contradicting $\limsup_{u \sqsubset z} d(u) = \infty$. Thus $\lim_{u \sqsubset z} \nu(u) = 0$. By Lemma 2(4), $z$ has a chain of prefixes $w_1 \sqsubseteq w_2 \sqsubseteq \cdots$ with $w_m \in C_m$. For every $u \sqsupseteq w_1$ along $z$, $m^*(u) := \max\{m \ge 1 : w_m \sqsubseteq u\}$ is finite (as $\nu(u) > 0$ prevents $u \in C_m$ for $2^{-m} < \nu(u)$), so $w_{m^*(u)} \sqsubseteq u \sqsubset w_{m^*(u)+1}$, and Lemma 2(4) gives $d(u) \le 4^s d(w_{m^*(u)})$.

   Fix any $i \ge 1$. Because $\limsup_{u \sqsubset z} d(u) = \infty$, there exists $u \sqsupseteq w_1$ along $z$ with $d(u) > 4^s \cdot 2^i$, whence $m := m^*(u)$ satisfies $d(w_m) \ge 4^{-s} d(u) > 2^i$. Therefore $w_m \in U_i'$, so $d_{U_i'}^{s'}(w_m) \ge 1$ and $d'(w_m) \ge i$. Because $d'(v) \le \nu(v)^{-s'} d'(\lambda) < \infty$ at every finite prefix $v$, the values $d'(w_{m(i)}) \ge i$ cannot all occur at bounded string lengths; hence $|w_{m(i)}| \to \infty$ (or infinitely many distinct prefixes have arbitrarily large $d'$) and $\limsup_{v \sqsubset z} d'(v) = \infty$, i.e. $z \in S^\infty[d']$. $\blacksquare$

*Proof of Corollary 1.* Every $\nu$-$s$-gale is a $\nu$-$s$-supergale, so $\dim_\nu(X) \le \inf \{s \ge 0 \mid \exists \text{ constructive }\nu\text{-}s\text{-gale } d' \text{ with } X \subseteq S^\infty[d']\}$. Conversely, for any $s \ge 0$ witnessed by a constructive $\nu$-$s$-supergale $d$ with $X \subseteq S^\infty[d]$ and any rational $s' > s$ (hence computable), Theorem 1 gives a constructive $\nu$-$s'$-gale $d'$ with $X \subseteq S^\infty[d] \subseteq S^\infty[d']$. Note that Theorem 1 never requires $s$ itself to be computable (only $s'$). Taking the infimum over rational $s' > s$ yields the reverse inequality. $\square$

---

## 3. Proof of Proposition 2 (Explicit Weakly Balanced Separation)

Define $\nu : \{0,1\}^* \to (0, 1]$ recursively by $\nu(\lambda) := 1$ and:
- On the spine $0^n$ ($n \ge 0$): $\nu(0^{n+1}) := 2^{-(n+1)}$ and $\nu(0^n 1) := 2^{-(n+1)}$.
- Let $p_n := 0^n 1$ ($n \ge 1$), $L_n := 2^{n^2}$, and $\delta_n := 2^{-(n^2+1)}$. Along the $n$-th plateau $w = p_n 0^m$ ($0 \le m < L_n$), set
  $$\nu(w0) := (1 - \delta_n) \nu(w), \qquad \nu(w1) := \delta_n \nu(w).$$
- At every other string $w \in \{0,1\}^*$ (including $w = p_n 0^{L_n}$, every off-plateau tooth $p_n 0^m 1$, and $p_0 = 1$), split uniformly: $\nu(w0) := \frac{1}{2}\nu(w)$ and $\nu(w1) := \frac{1}{2}\nu(w)$.

1. **Computability, positivity, and weak balance:** All branching probabilities are exact dyadic rationals in $(0, 1)$ summing to $1$ at every node, so $\nu > 0$ is computable. Fix any $\epsilon \in (0, 1)$ and let $f(w) := 2^{\epsilon |w|} \nu(w)$. For $z = 0^\infty$, $f(0^k) = 2^{-(1-\epsilon)k} \to 0$. Any other $z \in \{0,1\}^\infty$ has a unique prefix $p_n = 0^n 1$ for some $n \ge 0$; beyond length $N_n := n + 1 + L_n$ (setting $L_0 := 0$), $\nu$ splits uniformly $1/2$-$1/2$ along $z$, so $\nu(z[0..k-1]) \le 2^{-(k - N_n)} \nu(p_n)$ and hence $f(z[0..k-1]) \le 2^{\epsilon N_n} 2^{-(1-\epsilon)(k - N_n)} \to 0$ as $k \to \infty$. Thus $S^\infty[f] = \emptyset$, so $\nu$ is **weakly balanced**.
2. **Failure of well-balancedness:** By Bernoulli's inequality, $\nu(p_n 0^{L_n}) = 2^{-(n+1)}(1 - 2^{-(n^2+1)})^{2^{n^2}} \ge 2^{-(n+1)}(1 - \frac{1}{2}) = 2^{-(n+2)}$, while $|p_n 0^{L_n}| = n + 1 + 2^{n^2}$. Hence for every $\alpha \in (0, 1)$ and $C > 0$, $\nu(p_n 0^{L_n}) / (C \alpha^{|p_n 0^{L_n}|}) \to \infty$ as $n \to \infty$.
3. **Divergence of Fenner's $U_i$ sum for every $0 < s < s' < \infty$:** Define $d$ on $\{0,1\}^*$ by:
   - $d(0^n) := \frac{2^{ns}}{n+2}$ ($n \ge 0$),
   - $d(p_n 0^m) := \frac{2^{(n+1)s}}{(n+2)(n+3)}$ for all $n \ge 1$ and $0 \le m \le L_n$,
   - $d(w) := 0$ at all other strings $w$ (including $1$, $p_n 0^m 1$, and all proper extensions of $p_n 0^{L_n}$).
   Check the $\nu$-$s$-supergale condition: at $0^n$ ($n \ge 1$),
   $$\nu(0^{n+1})^s d(0^{n+1}) + \nu(p_n)^s d(p_n) = \frac{1}{n+3} + \frac{1}{(n+2)(n+3)} = \frac{1}{n+2} = \nu(0^n)^s d(0^n)$$
   (and at $\lambda$, $\frac{1}{3} + 0 < \frac{1}{2} = d(\lambda)$); along $w = p_n 0^m$ ($0 \le m < L_n$), $\nu(w0) < \nu(w)$ and $d(w0) = d(w)$ with $d(w1) = 0$ give $\nu(w0)^s d(w0) + \nu(w1)^s d(w1) < \nu(w)^s d(w)$; elsewhere the RHS is $0$. Since $s$ is computable, $d$ is computable (hence constructive). Yet for every $i \in \mathbb{N}$ and all sufficiently large $n \ge N_i$, $\frac{2^{(n+1)s}}{(n+2)(n+3)} > 2^i$, so all $L_n + 1$ strings $p_n 0^m$ ($0 \le m \le L_n$) lie in Fenner's $U_i = \{w : d(w) > 2^i\}$, and each satisfies $\nu(p_n 0^m) \ge 2^{-(n+2)}$. Therefore, for every $s' > s$,
   $$\sum_{w \in U_i} \nu(w)^{s'} \ge \sum_{n \ge N_i} (2^{n^2} + 1)\, 2^{-(n+2)s'} = \infty. \qquad \blacksquare$$

---

## 4. Exact Rational Verification Summary (`verify.py`)

Executed `.venv/bin/python -u targets/fenner-cs0208044-gales-supergales-balance/verify.py` (exact `fractions.Fraction`, AST check `floats=[]`, `truedivs=[]`; exit `0`, prints `PASS`):
- **Suite 1 (`Proposition 2`):** On exact dyadic plateau trees with `L in {4, 16, 64, 256}` (`eps = 1/(4L)`), verifies that Fenner's `U_0` sum (`s' = 1`) exceeds `3(L+1)/8` (`15/8, 51/8, 195/8, 771/8`) while the `C_m` plateau entry mass stays `1/2`; also checks exact spine telescoping `1/(n+2) = 1/(n+3) + 1/((n+2)(n+3))` for `n=1..20` and the exact Bernoulli plateau-end lower bound `(1 - 2^{-(n^2+1)})^{2^{n^2}} >= 1/2` for `n=1..3`.
- **Suite 2 (`Lemma 2`):** On an adversarial depth-7 binary tree featuring exact dyadic ties $\nu(w) = 2^{-m}$, `127/128` plateaus, `1/64` drops, and worst-case oscillating $\pm 2^{-r}$ measurement noise, verifies monotonicity and tight error bounds of $\hat{\nu}_m$, strict prefix-freeness of $C_m$, `625` prefix nestings $w_m \sqsubseteq w_{m+1}$, and $\nu(w_m)/\nu(u) < 4$ across all `441` inter-cutset nodes.
- **Suite 3 (`Lemma 1` & `Theorem 1`):** On a depth-6 Pythagorean-ratio (`399^2 + 40^2 = 401^2`, `3^2 + 4^2 = 5^2`) exact rational supergale (`s=1/2, s'=1`) with deep-first adversarial lower-semicomputable stages, verifies prefix-free conservation on all $C_m$, exact $\nu$-$1$-gale equality at all `63` internal nodes, strict monotone lower convergence $0 < d''_t < d'$, and `48` cutset covers across `i=0..3`.
- **Suite 4 (`AST purity`):** `floats=[]`, `truedivs=[]` — `PASS`.
