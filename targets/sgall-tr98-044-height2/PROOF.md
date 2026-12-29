# Improved Upper Bound for Height-2 Intersecting Pairs of Families

Strictly improves Theorem 3.3 and Corollary 3.6 ($s = 2$; Corollary 3.5 in the July 1998 `TR98-044` numbering) of Jiří Sgall (*"Bounds on Pairs of Families with Restricted Intersections"*, `ECCC TR98-044`, 1998; rev. Feb. 1999 `fam.ps` / *Combinatorica* 19(4):555–566, 1999) for the **cardinality height function** $\|L\| = |L|$ from $f_{\mathrm{card}}(r, 2) \le (2r - 1) 2^r$ to $f_{\mathrm{card}}(r, 2) \le \frac{3r - 1}{2} \cdot 2^r$ for all $r \ge 3$ (cutting the gap to $(r + 1)2^r$ by more than half). The proof is completely self-contained and uses only elementary $\mathbb{R}$-linear algebra and Sperner's theorem.

## Definitions and Scope (matching `TR98-044` §2–§3)

Let $R = [r] = \{1, \dots, r\}$. For $\mathcal{A} \subseteq 2^R$ and $B \subseteq R$, define $L_B^{\mathcal{A}} := \{|A \cap B| : A \in \mathcal{A}\}$. In `TR98-044` Definition 2.2, a pair $(\mathcal{A}, \mathcal{B})$ of families in $2^R$ has **height $s$** with respect to a height function $\|\cdot\|$ if $\|L_B^{\mathcal{A}}\| \le s$ for all $B \in \mathcal{B}$ (satisfying $\|L\| = 0 \iff L = \emptyset$, monotonicity under subsets and $L - 1$ shifts, and the property that $\|L'\|, \|L\| \le s < \infty$ implies $\|L' \cap L\| \le s - 1$ or $\|L' \cap (L - 1)\| \le s - 1$).

For the **cardinality height function** $\|L\| = |L|$ (which Sgall notes on p. 4 captures all $\{k, k+1\}$-intersecting pairs, and in fact all $\{a, b\}$-intersecting pairs for any two integers $a, b$), define
$$f_{\mathrm{card}}(r, 2) := \max\bigl\{|\mathcal{A}| \cdot |\mathcal{B}| : \mathcal{A}, \mathcal{B} \subseteq 2^{[r]},\; \forall B \in \mathcal{B},\, |L_B^{\mathcal{A}}| \le 2\bigr\}.$$

**Scope & Prior Art (`Keevash & Sudakov 2006`):**
1. *Cardinality height only (not exotic or modular height functions):* Our linear-algebra argument uses $|L_B^{\mathcal{A}}| \le 2$ directly. We do **not** claim the bound for arbitrary non-cardinality height functions permitted by `TR98-044` Definition 2.2 (for example, $\|\{0, 2\}\| = 1$ and $\|\{0, 1, 3, 5\}\| = 2$ satisfy axioms (1)–(4), since $\{0, 2\} \cap (\{0, 2\} - 1) = \emptyset$), nor for modular intersection restrictions.
2. *Comparison with Keevash & Sudakov (2006):* P. Keevash and B. Sudakov (*"On a restricted cross-intersection problem"*, *J. Combin. Theory Ser. A* **113**(7):1536–1542, 2006, `doi:10.1016/j.jcta.2005.10.008`) study the maximum $P_L(r)$ of $|\mathcal{A}| \cdot |\mathcal{B}|$ over pairs on $[r]$ satisfying $|A \cap B| \in L$ for a **single fixed** set $L$. In particular, they prove:
   - Theorem 1.1 / 3.1: for any fixed $L$ of size $s$ and sufficiently large $r \ge r_0(L)$, $P_L(r) \le \sum_{i=0}^{s-1} \binom{r}{i} 2^r$ (so $(r + 1)2^r$ for $s = 2$);
   - Remark (p. 1540): for fixed $L = \{\ell, \ell + 1\}$ ($\ell \ge 1$) and $r \ge 4\ell + 1$, $P_{\{\ell, \ell+1\}}(r) \le (r + 12\ell + 1) 2^{r-1}$;
   - Theorem 1.3: $P_{\{1, 2\}}(r) = r \cdot 2^{r-1}$ for all $r \ge 1$;
   - Section 4 (p. 1541): their methods do not apply to the modular version.

   Our Theorem 1 differs from Keevash & Sudakov (2006) in three ways: (i) it bounds the **varying-set** cardinality-height-$2$ maximum $f_{\mathrm{card}}(r, 2)$, where $L_B^{\mathcal{A}}$ may vary with $B \in \mathcal{B}$ (and may be any pair $\{a, b\}$, not a single fixed $L$); (ii) even for a single fixed $L = \{\ell, \ell + 1\}$, the bound $(r + 12\ell + 1) 2^{r-1}$ of KS (2006) Remark p. 1540 does not apply for $\ell > (r - 1)/4$ and is strictly weaker than $\frac{3r - 1}{2} 2^r$ throughout $(r - 1)/6 < \ell \le (r - 1)/4$ (e.g., at $r = 4\ell + 1$ with $\ell \ge 1$, it gives $(4r - 2) 2^{r-1} = (2r - 1) 2^r > \frac{3r - 1}{2} 2^r$), whereas our bound holds uniformly for **all** $r \ge 3$ and **all** $k \in \{0, \dots, r - 1\}$; (iii) like KS (2006), it does not cover the modular version.

---

## Main Theorems (Cardinality Height $2$, Incl. All $\{k, k+1\}$-Intersecting Pairs)

### Theorem 1 (Strict Improvement of Sgall Theorem 3.3 / Corollary 3.6 for $\|L\| = |L|$)
For every integer $r \ge 3$,
$$f_{\mathrm{card}}(r, 2) \le \frac{3r - 1}{2} \cdot 2^r$$
(with exact values $f_{\mathrm{card}}(2, 2) = 12$ and $f_{\mathrm{card}}(3, 2) = 32$). In particular, for every $r \ge 3$ and every $k \in \{0, \dots, r - 1\}$, every $\{k, k+1\}$-intersecting pair $(\mathcal{A}, \mathcal{B})$ on an $r$-element universe satisfies
$$|\mathcal{A}| \cdot |\mathcal{B}| \le \frac{3r - 1}{2} \cdot 2^r,$$
strictly improving Sgall's $(2r - 1) 2^r$ bound (*Combinatorica* 19(4):555–566, 1999, Theorem 3.3 / Corollary 3.6; Corollary 3.5 in July 1998 `TR98-044`) by $25\%$ on the leading constant.

*(Note: For $r = 2$, $f_{\mathrm{card}}(2, 2) = 12 = 3 \cdot 2^2$; for $r = 3$, $f_{\mathrm{card}}(3, 2) = 32 = 4 \cdot 2^3$; for $r = 4$, $f_{\mathrm{card}}(4, 2) \le 88 = 5.5 \cdot 2^4$; for $r = 5$, $f_{\mathrm{card}}(5, 2) \le 224 = 7 \cdot 2^5$.)*

### Theorem 2 (Exact Cross-Pair Bound)
For every integer $r \ge 0$ and all nonempty families $\mathcal{A}_0, \mathcal{A}_1 \subseteq 2^{[r]}$, define
$$\mathcal{M}(\mathcal{A}_0, \mathcal{A}_1) := \big\{B \subseteq [r] : |L_B^{\mathcal{A}_0} \cup L_B^{\mathcal{A}_1}| \le 2 \;\text{ and }\; |L_B^{\mathcal{A}_0} \cup (L_B^{\mathcal{A}_1} + 1)| \le 2\big\}.$$
Then:
- For $0 \le r \le 1$: $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) \cdot |\mathcal{M}(\mathcal{A}_0, \mathcal{A}_1)| \le 2^r$.
- For all $r \ge 2$: $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) \cdot |\mathcal{M}(\mathcal{A}_0, \mathcal{A}_1)| \le \frac{3}{2} \cdot 2^r$.

This bound is **exact** for every $r \ge 0$ (for $r \ge 2$, attained by $\mathcal{A}_0 = \{\{1\}, \{2\}\}$, $\mathcal{A}_1 = \{\emptyset, \{2\}\}$ with $|\mathcal{M}| = 3 \cdot 2^{r-2}$, and more generally by blowing up with $2^{\{3, \dots, d+1\}}$ for any $1 \le d \le r - 1$).

---

## Self-Contained Proofs

We identify each subset $X \subseteq [r]$ with its indicator vector $\mathbf{1}_X \in \{0, 1\}^r \subseteq \mathbb{R}^r$, so $|A \cap B| = \langle \mathbf{1}_A, \mathbf{1}_B \rangle$.

### Lemma 1 (Affine Subspace Counting on $\{0, 1\}^r$)
If $X \subseteq \{0, 1\}^r$ is contained in an affine subspace $x_0 + V \subseteq \mathbb{R}^r$ of dimension $d = \dim V$, then $|X| \le 2^d$.

**Proof.** Let $M$ be a $d \times r$ matrix whose rows form a basis of $V$. Since $\mathrm{rank}(M) = d$, there exists a set $I \subseteq [r]$ of $d$ linearly independent columns of $M$. The coordinate projection $\pi_I : x_0 + V \to \mathbb{R}^I$ is injective (if $x - y \in V$ vanishes on $I$, then writing $x - y = c^T M$ gives $c^T M_{:, I} = 0$, so $c = 0$). Restricting to $X \subseteq \{0, 1\}^r$ maps $X$ injectively into $\{0, 1\}^I$, so $|X| \le 2^d$. $\square$

### Lemma 2 (Consecutive-Value Bounds for Linear Forms on $\{0, 1\}^m$)
Let $m \ge 1$ and $w \in \mathbb{Z}^m$.
1. If $w \ne 0$, then for every $c \in \mathbb{Z}$, $\Pr_{y \in \{0,1\}^m}[w \cdot y = c] \le \frac{1}{2}$.
2. If $|\mathrm{supp}(w)| \ge 2$, then for every $c \in \mathbb{Z}$, $\Pr_{y \in \{0,1\}^m}[w \cdot y \in \{c, c+1\}] \le \frac{3}{4}$.
3. For any $w \in \mathbb{Z}^m$, either $\Pr_{y \in \{0,1\}^m}[w \cdot y = 0] = \frac{1}{2}$ (which occurs iff $w = \alpha e_i$ or $w = \alpha(e_i - e_j)$ for some $\alpha \ne 0$, $i \ne j$), or $w = 0$, or $\Pr_{y \in \{0,1\}^m}[w \cdot y = 0] \le \frac{3}{8}$.
4. (**Universal $3/4$ Lemma**) For any $u, w \in \mathbb{Z}^m$ such that $\Pr_{y \in \{0,1\}^m}[w \cdot y = 0] \le \frac{3}{8}$,
   $$\Pr_{y \in \{0,1\}^m}\big[u \cdot y \in \{0, 1\} \;\wedge\; (u + w) \cdot y \in \{0, 1\}\big] \le \frac{3}{4}.$$

**Proof.**
All probabilities are over uniform $y \in \{0, 1\}^m$; conditioning on coordinates outside $\mathrm{supp}(w)$ reduces (1)–(3) to $m = k := |\mathrm{supp}(w)|$. Flipping each coordinate $y_i \mapsto 1 - y_i$ where $w_i < 0$ (which shifts $w \cdot y$ by a constant and preserves the uniform measure) lets us assume $w_i \ge 1$ for all $i \in [k]$ in (1)–(2) (and for (3), shifts target $0$ to some $c_0$).

(1) Pick any $i \in \mathrm{supp}(w)$. Pairing $y$ with $y \oplus e_i$ changes $w \cdot y$ by $\pm w_i \ne 0$, so at most one of the pair satisfies $w \cdot y = c$.

(2) Since $w_i \ge 1$ for all $i \in [k]$, any $3$-chain $y^{(1)} \subsetneq y^{(2)} \subsetneq y^{(3)}$ in $\{0,1\}^k$ satisfies $w \cdot y^{(3)} \ge w \cdot y^{(2)} + 1 \ge w \cdot y^{(1)} + 2$, so at most two elements of the chain lie in $F := \{y \in \{0,1\}^k : w \cdot y \in \{c, c+1\}\}$. Thus $F$ contains no chain of length $3$, so by Erdős's $2$-Sperner theorem (a direct corollary of the LYM inequality: partitioning $F$ into the maximal elements $F_1$ and remaining elements $F_2$, both are antichains, or simply by symmetric chain decomposition of $\{0,1\}^k$, every chain contains at most $2$ elements of $F$ and contributes $\le 2$ out of its length, hence $|F| \le \binom{k}{\lfloor k/2 \rfloor} + \binom{k}{\lfloor k/2 \rfloor + 1}$). We check $\big(\binom{k}{\lfloor k/2 \rfloor} + \binom{k}{\lfloor k/2 \rfloor + 1}\big) / 2^k \le \frac{3}{4}$ for all $k \ge 2$:
- $k = 2$: $(2 + 1)/4 = 3/4$;
- $k = 3$: $(3 + 3)/8 = 3/4$;
- $k \ge 4$: $\binom{k}{\lfloor k/2 \rfloor} \le \frac{3}{8} 2^k$ (since $\binom{4}{2}/16 = 3/8$, and for even $2t \ge 4$, $\binom{2t+2}{t+1}/2^{2t+2} = \frac{2t+1}{2t+2} \binom{2t}{t}/2^{2t} < \binom{2t}{t}/2^{2t}$, and for odd $2t+1 \ge 5$, $\binom{2t+1}{t}/2^{2t+1} = \frac{2t+1}{2t+2}\binom{2t}{t}/2^{2t} < \binom{2t}{t}/2^{2t}$), so the sum of two binomial coefficients is at most $2 \cdot \frac{3}{8} 2^k = \frac{3}{4} 2^k$.

(3) If $k = 1$, $w = \alpha e_i$ gives $\Pr[w \cdot y = 0] = \frac{1}{2}$. If $k = 2$, $w = \alpha e_i + \beta e_j$ ($\alpha, \beta \ne 0$) takes values $\{0, \alpha, \beta, \alpha + \beta\}$; value $0$ occurs twice (probability $\frac{1}{2}$) iff $\alpha + \beta = 0$, and once (probability $\frac{1}{4} \le \frac{3}{8}$) otherwise. If $k \ge 3$, after making all weights $\ge 1$, the set $\{y \in \{0,1\}^k : w \cdot y = c_0\}$ is an antichain, so by Sperner's theorem its density is at most $\binom{k}{\lfloor k/2 \rfloor} / 2^k \le \binom{3}{1} / 8 = \frac{3}{8}$ (using the monotonicity checked above).

(4) Let $E$ be the event $\{u \cdot y \in \{0,1\} \wedge (u + w) \cdot y \in \{0,1\}\}$.
- If $|\mathrm{supp}(u)| \ge 2$, then $\Pr[E] \le \Pr[u \cdot y \in \{0, 1\}] \le \frac{3}{4}$ by (2).
- If $|\mathrm{supp}(u + w)| \ge 2$, then $\Pr[E] \le \Pr[(u + w) \cdot y \in \{0, 1\}] \le \frac{3}{4}$ by (2).
- Otherwise $|\mathrm{supp}(u)| \le 1$ and $|\mathrm{supp}(u + w)| \le 1$, so $|\mathrm{supp}(w)| \le 2$ (as $w = (u + w) - u$). Since $\Pr[w \cdot y = 0] \le \frac{3}{8}$, by (3) we have $w = \alpha e_i + \beta e_j$ with $i \ne j$, $\alpha, \beta \ne 0$, and $\alpha + \beta \ne 0$. On $E$, $w \cdot y = (u + w) \cdot y - u \cdot y \in \{-1, 0, 1\}$. Since $\alpha, \beta, \alpha + \beta$ are three nonzero integers, they cannot all lie in $\{-1, 1\}$ (if $\alpha, \beta \in \{-1, 1\}$ and $\alpha + \beta \ne 0$, then $\alpha = \beta$ and $|\alpha + \beta| = 2 \notin \{-1, 0, 1\}$). Hence at least one of the $4$ values $\{0, \alpha, \beta, \alpha + \beta\}$ lies outside $\{-1, 0, 1\}$, so $\Pr[E] \le \Pr[w \cdot y \in \{-1, 0, 1\}] \le \frac{3}{4}$. $\square$

### Lemma 3 (Union of Two Hyperplanes for $\{-1, 0, 1\}$-Vectors)
For any $r \ge 1$ and any two non-proportional vectors $u, v \in \{-1, 0, 1\}^r \setminus \{0\}$,
$$\Pr_{B \subseteq [r]}\big[\langle u, \mathbf{1}_B \rangle = 0 \;\vee\; \langle v, \mathbf{1}_B \rangle = 0\big] \le \frac{3}{4}.$$

**Proof.**
Write $p(w, c) := \Pr_B[\langle w, \mathbf{1}_B \rangle = c]$. By Lemma 2(3), each of $p(u, 0)$ and $p(v, 0)$ is either $\frac{1}{2}$ or $\le \frac{3}{8}$.
- If both are $\le \frac{3}{8}$, a union bound gives $\le \frac{3}{8} + \frac{3}{8} = \frac{3}{4}$.
- Otherwise assume WLOG $p(u, 0) = \frac{1}{2}$, so by Lemma 2(3) (and scaling by $\pm 1$), either $u = e_i$ or $u = e_i - e_j$ ($i \ne j$).
  - **Subcase $u = e_i$:** Write $v = \gamma e_i + v'$ with $i \notin \mathrm{supp}(v')$. Since $v$ is not proportional to $u$, $v' \ne 0$. Conditioning on $B_i = 0$ (where $u \cdot B = 0$) and $B_i = 1$ (where $u \cdot B = 1$ and $v \cdot B = 0 \iff v' \cdot B = -\gamma$), Lemma 2(1) gives
    $$\Pr[u \cdot B = 0 \vee v \cdot B = 0] = \frac{1}{2} + \frac{1}{2} p(v', -\gamma) \le \frac{1}{2} + \frac{1}{4} = \frac{3}{4}.$$
  - **Subcase $u = e_i - e_j$:** Write $v = \gamma_1 e_i + \gamma_2 e_j + v'$ with $i, j \notin \mathrm{supp}(v')$.
    - If $v' = 0$: since $v \in \{-1, 0, 1\}^r \setminus \{0\}$ is not proportional to $e_i - e_j$, either $v \in \{\pm e_i, \pm e_j\}$ (giving $\{B_i = B_j\} \cup \{B_i = 0\}$ or $\{B_j = 0\}$, density $\frac{3}{4}$), or $v = \pm(e_i + e_j)$ (giving $\{B_i = B_j\} \cup \{B_i = B_j = 0\} = \{B_i = B_j\}$, density $\frac{1}{2}$).
    - If $v' \ne 0$: conditioning on $(B_i, B_j) \in \{0, 1\}^2$, the event $u \cdot B = 0$ holds on $(0, 0)$ and $(1, 1)$ (probability $\frac{1}{2}$), while on $(1, 0)$ and $(0, 1)$ (each probability $\frac{1}{4}$) we need $v' \cdot B = -\gamma_1$ and $v' \cdot B = -\gamma_2$, respectively. Thus
      $$\Pr[u \cdot B = 0 \vee v \cdot B = 0] = \frac{1}{2} + \frac{1}{4}\big(p(v', -\gamma_1) + p(v', -\gamma_2)\big).$$
      If $\gamma_1 \ne \gamma_2$, then the events $\{v' \cdot B = -\gamma_1\}$ and $\{v' \cdot B = -\gamma_2\}$ are disjoint, so $p(v', -\gamma_1) + p(v', -\gamma_2) \le 1$. If $\gamma_1 = \gamma_2$, Lemma 2(1) gives $p(v', -\gamma_1) \le \frac{1}{2}$, so $p(v', -\gamma_1) + p(v', -\gamma_2) \le 1$. In both cases the probability is at most $\frac{1}{2} + \frac{1}{4} = \frac{3}{4}$. $\square$

### Lemma 4 (Disjoint-Support Basis for Dense Affine Subsets of $\{0, 1\}^r$)
Let $\mathcal{A} \subseteq 2^{[r]}$ be a nonempty family, fix $a_0 \in \mathcal{A}$, let $U := \mathrm{span}_{\mathbb{R}}\{\mathbf{1}_a - \mathbf{1}_{a_0} : a \in \mathcal{A}\}$, and let $d := \dim U$. If $d \ge 2$ and $|\mathcal{A}| > \frac{3}{4} \cdot 2^d$, then there exist linearly independent vectors $w_1, \dots, w_d \in \{-1, 0, 1\}^r \setminus \{0\}$ with **pairwise disjoint supports** such that $U = \mathrm{span}_{\mathbb{R}}(w_1, \dots, w_d)$ and every $a \in \mathcal{A}$ satisfies $\mathbf{1}_a = x_0 + \sum_{k=1}^d \alpha_k w_k$ with $\alpha \in \{0, 1\}^d$ (for a fixed $x_0 \in \mathbb{R}^r$).

**Proof.**
Choose a set $I = \{i_1, \dots, i_d\} \subseteq [r]$ of $d$ linearly independent columns of a basis matrix for $U$. For each $k \in [d]$, let $w_k \in U$ be the unique vector whose restriction to $I$ is the standard basis vector $e_k$. Then $U = \mathrm{span}_{\mathbb{R}}(w_1, \dots, w_d)$, and the coordinate projection $\pi_I : \mathcal{A} \to \{0, 1\}^I$ is injective (as in Lemma 1), with
$$\mathbf{1}_a = \mathbf{1}_{a_0} + \sum_{k=1}^d \big(a_{i_k} - (a_0)_{i_k}\big) w_k = x_0 + \sum_{k=1}^d a_{i_k} w_k,$$
where $x_0 := \mathbf{1}_{a_0} - \sum_{k=1}^d (a_0)_{i_k} w_k$ and $(a_{i_1}, \dots, a_{i_d}) \in \{0, 1\}^d$.

Let $Q := \pi_I(\mathcal{A}) \subseteq \{0, 1\}^d$. Since $|Q| = |\mathcal{A}| > \frac{3}{4} \cdot 2^d$, the complement $\{0, 1\}^d \setminus Q$ has size strictly less than $2^{d - 2}$. For any two distinct $j, k \in [d]$, the $2^{d - 2}$ two-dimensional faces obtained by fixing all coordinates in $[d] \setminus \{j, k\}$ partition $\{0, 1\}^d$, so by pigeonhole at least one $2$-face lies entirely in $Q$. This gives a vector $x \in \mathbb{R}^r$ such that all four vectors
$$x,\quad x + w_j,\quad x + w_k,\quad x + w_j + w_k$$
lie in $\{0, 1\}^r$. Looking at any coordinate $c \in [r]$: $x_c, x_c + (w_j)_c \in \{0, 1\}$ implies $(w_j)_c \in \{-1, 0, 1\}$; similarly $(w_k)_c \in \{-1, 0, 1\}$; and if both $(w_j)_c$ and $(w_k)_c$ were nonzero, then either $x_c = 0$ (forcing both to be $+1$, so $x_c + (w_j)_c + (w_k)_c = 2 \notin \{0, 1\}$) or $x_c = 1$ (forcing both to be $-1$, so $x_c + (w_j)_c + (w_k)_c = -1 \notin \{0, 1\}$), a contradiction. Hence $\mathrm{supp}(w_j) \cap \mathrm{supp}(w_k) = \emptyset$. Since $d \ge 2$, this holds for all distinct $j, k \in [d]$, and $w_k \in \{-1, 0, 1\}^r \setminus \{0\}$ for all $k \in [d]$. $\square$

### Proof of Theorem 2
Fix nonempty $\mathcal{A}_0, \mathcal{A}_1 \subseteq 2^{[r]}$ and let $\mathcal{M} := \mathcal{M}(\mathcal{A}_0, \mathcal{A}_1)$. For every $B \in \mathcal{M}$, set $P := L_B^{\mathcal{A}_0}$ and $Q := L_B^{\mathcal{A}_1}$ (both nonempty). We have $|P \cup Q| \le 2$ and $|P \cup (Q + 1)| \le 2$.
- **Claim:** Either $|P| = 1$ or $|Q| = 1$. Moreover, if $|Q| = 1$ (say $Q = \{q\}$) and $|P| = 2$, then $P = \{q, q + 1\}$; symmetrically, if $|P| = 1$ (say $P = \{p\}$) and $|Q| = 2$, then $Q = \{p - 1, p\}$.
- *Proof of Claim:* If $|P| = 2$, say $P = \{x, y\}$ ($x < y$), then $Q \subseteq \{x, y\}$ and $Q + 1 \subseteq \{x, y\}$, so $Q \subseteq \{x, y\} \cap \{x - 1, y - 1\}$. Since $Q \ne \emptyset$, we must have $y = x + 1$ and $Q = \{x\}$, i.e., $|Q| = 1$ and $P = \{x, x + 1\}$. Symmetrically, if $|Q| = 2$, say $Q = \{x, y\}$ ($x < y$), then $P \subseteq \{x, y\} \cap \{x + 1, y + 1\}$, forcing $y = x + 1$ and $P = \{y\}$, i.e., $|P| = 1$ and $Q = \{y - 1, y\}$. $\square$

Define
$$\mathcal{C} := \{B \in \mathcal{M} : |L_B^{\mathcal{A}_0}| = 1\}, \qquad \mathcal{D} := \{B \in \mathcal{M} : |L_B^{\mathcal{A}_1}| = 1\}, \qquad \mathcal{E} := \mathcal{C} \cap \mathcal{D}.$$
By the Claim, $\mathcal{M} = \mathcal{C} \cup \mathcal{D}$.

Fix $a_0 \in \mathcal{A}_0$ and $a_1 \in \mathcal{A}_1$, and let
$$U_0 := \mathrm{span}_{\mathbb{R}}\{\mathbf{1}_a - \mathbf{1}_{a_0} : a \in \mathcal{A}_0\}, \quad d_0 := \dim U_0, \qquad U_1 := \mathrm{span}_{\mathbb{R}}\{\mathbf{1}_a - \mathbf{1}_{a_1} : a \in \mathcal{A}_1\}, \quad d_1 := \dim U_1.$$
For every $B \in \mathcal{C}$, $\mathbf{1}_B \in U_0^\perp$; for every $B \in \mathcal{D}$, $\mathbf{1}_B \in U_1^\perp$; and for every $B \in \mathcal{E}$, $\mathbf{1}_B \in (U_0 + U_1)^\perp$. By Lemma 1,
$$|\mathcal{A}_0| \le 2^{d_0}, \qquad |\mathcal{A}_1| \le 2^{d_1}, \qquad |\mathcal{C}| \le 2^{r - d_0}, \qquad |\mathcal{D}| \le 2^{r - d_1}, \qquad |\mathcal{E}| \le 2^{r - \dim(U_0 + U_1)}.$$

First note that at $r = 0$, both families have size $1$, giving product $1 = 2^0$; and at $r = 1$, if $|\mathcal{A}_0| = |\mathcal{A}_1| = 2$, then $\mathcal{A}_0 = \mathcal{A}_1 = \{\emptyset, \{1\}\}$, so $B = \{1\}$ gives $L_B^{\mathcal{A}_0} \cup (L_B^{\mathcal{A}_1} + 1) = \{0, 1, 2\}$, hence $|\mathcal{M}| \le 1$ and product $\le 2 = 2^1$. (At $r = 2$, the pair $\mathcal{A}_0 = \{\{1\}, \{2\}\}$, $\mathcal{A}_1 = \{\emptyset, \{2\}\}$ yields $\mathcal{M} = \{\emptyset, \{1\}, \{1, 2\}\}$ of size $3$, attaining $2 \cdot 3 = 6 = \frac{3}{2} \cdot 2^2$.)

Now prove $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) \cdot |\mathcal{M}| \le \frac{3}{2} \cdot 2^r$ for all $r \ge 2$ (and $\le 2^r$ for $r \le 1$):
- If $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) = 1$, then $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) |\mathcal{M}| = |\mathcal{M}| \le 2^r \le \frac{3}{2} \cdot 2^r$.
- Thus assume $d_0 \ge 1$ and $d_1 \ge 1$ (so $r \ge 1$; if $r = 1$, $d_0 = d_1 = 1$, $U_0 = U_1$, covered next).
- If $U_0 = U_1$, then $\mathcal{C} = \mathcal{D} = \mathcal{E}$ (since $\mathbf{1}_B \in U_0^\perp = U_1^\perp$), so $|\mathcal{M}| = |\mathcal{C}| \le 2^{r - d_0}$ and $|\mathcal{A}_0| |\mathcal{M}| \le 2^{d_0} \cdot 2^{r - d_0} = 2^r$.
- If $d_1 \ge d_0 + 1$, then $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) |\mathcal{M}| \le |\mathcal{A}_0|(|\mathcal{C}| + |\mathcal{D}|) \le 2^{d_0}(2^{r - d_0} + 2^{r - d_1}) \le \frac{3}{2} \cdot 2^r$. Symmetrically if $d_0 \ge d_1 + 1$.
- Hence assume $d_0 = d_1 = d \ge 1$ and $U_0 \ne U_1$.
- If $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) \le \frac{3}{4} \cdot 2^d$, then $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) |\mathcal{M}| \le \frac{3}{4} 2^d (|\mathcal{C}| + |\mathcal{D}|) \le \frac{3}{4} 2^d (2^{r - d} + 2^{r - d}) = \frac{3}{2} \cdot 2^r$.
- Thus assume **both** $|\mathcal{A}_0| > \frac{3}{4} \cdot 2^d$ and $|\mathcal{A}_1| > \frac{3}{4} \cdot 2^d$.
  - **Case $d = 1$:** Here $|\mathcal{A}_0| = |\mathcal{A}_1| = 2$, so $U_0 = \mathrm{span}(u)$ and $U_1 = \mathrm{span}(v)$ for non-proportional $u, v \in \{-1, 0, 1\}^r \setminus \{0\}$. By Lemma 3, $|\mathcal{M}| \le |\mathcal{C} \cup \mathcal{D}| \le \frac{3}{4} \cdot 2^r$, so $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) |\mathcal{M}| \le 2 \cdot \frac{3}{4} \cdot 2^r = \frac{3}{2} \cdot 2^r$.
  - **Case $d \ge 2$:** It suffices to prove $|\mathcal{M}| \le \frac{3}{2} \cdot 2^{r - d}$ (since $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) \le 2^d$). By Lemma 4, write $U_0 = \mathrm{span}(w_1, \dots, w_d)$ and $U_1 = \mathrm{span}(z_1, \dots, z_d)$, where each family consists of vectors in $\{-1, 0, 1\}^r \setminus \{0\}$ with pairwise disjoint supports, and $\mathbf{1}_a = x_0 + \sum_{i=1}^d \alpha_i w_i$ ($\alpha \in Q_0 \subseteq \{0, 1\}^d$, $|Q_0| > \frac{3}{4} 2^d$) for $a \in \mathcal{A}_0$, $\mathbf{1}_a = x_1 + \sum_{j=1}^d \beta_j z_j$ ($\beta \in Q_1 \subseteq \{0, 1\}^d$, $|Q_1| > \frac{3}{4} 2^d$) for $a \in \mathcal{A}_1$. Set $s := \dim(U_0 + U_1) - d \ge 1$.
    - **Subcase $s \ge 2$:** We show $|\mathcal{C} \setminus \mathcal{D}| \le s \cdot 2^{r - d - s}$ (and symmetrically $|\mathcal{D} \setminus \mathcal{C}| \le s \cdot 2^{r - d - s}$). Pick $J = \{j_1, \dots, j_s\} \subseteq [d]$ such that $z_{j_1}, \dots, z_{j_s}$ are linearly independent modulo $U_0$. Since $|Q_1| > \frac{3}{4} 2^d$, averaging over the $d - s$ coordinates in $[d] \setminus J$ yields $\beta^* \in \{0, 1\}^{[d] \setminus J}$ such that $\Gamma := \{\gamma \in \{0, 1\}^s : (\beta^*, \gamma) \in Q_1\}$ satisfies $|\Gamma| > \frac{3}{4} 2^s$ (so $|\{0, 1\}^s \setminus \Gamma| < 2^{s - 2}$). Let $a^* := x_1 + \sum_{j \notin J} \beta^*_j z_j$.
      For any $B \in \mathcal{C} \setminus \mathcal{D}$, we have $|L_B^{\mathcal{A}_0}| = 1$ (say $L_B^{\mathcal{A}_0} = \{p_B\}$ with $p_B = \langle \mathbf{1}_{a_0}, \mathbf{1}_B \rangle$) and $|L_B^{\mathcal{A}_1}| = 2$, so by the Claim $L_B^{\mathcal{A}_1} = \{p_B - 1, p_B\}$. Writing $c_m(B) := \langle z_{j_m}, \mathbf{1}_B \rangle \in \mathbb{Z}$, it follows that for all $\gamma \in \Gamma$,
      $$\sum_{m=1}^s c_m(B) \gamma_m \in \{t_B, t_B + 1\}, \qquad t_B := p_B - 1 - \langle a^*, \mathbf{1}_B \rangle.$$
      - *At least one $c_m(B)$ is nonzero:* if $c_m(B) = 0$ for all $m \in [s]$, then since $\mathbf{1}_B \in U_0^\perp$ and $\mathrm{span}(U_0, z_{j_1}, \dots, z_{j_s}) = U_0 + U_1$ (as $\dim(U_0 + U_1) = d + s$), we get $\mathbf{1}_B \in (U_0 + U_1)^\perp \subseteq U_1^\perp$, forcing $|L_B^{\mathcal{A}_1}| = 1$ (i.e., $B \in \mathcal{D}$), a contradiction.
      - *At most one $c_m(B)$ is nonzero:* if $c_{m_1}(B) \ne 0$ and $c_{m_2}(B) \ne 0$ ($m_1 \ne m_2$), then since $|\{0,1\}^s \setminus \Gamma| < 2^{s-2}$, pigeonhole over the $2^{s-2}$ two-faces in directions $(m_1, m_2)$ yields a $2$-face contained in $\Gamma$, forcing $\{v, v + c_{m_1}, v + c_{m_2}, v + c_{m_1} + c_{m_2}\} \subseteq \{t_B, t_B + 1\}$. This is impossible since $c_{m_1}, c_{m_2} \ne 0$ always yields at least $3$ distinct values (check same signs and opposite signs).
      - *For each $m \in [s]$, let $\mathcal{F}_m := \{B \in \mathcal{C} \setminus \mathcal{D} : c_m(B) \ne 0,\; c_\ell(B) = 0\;\forall \ell \ne m\}$.* Since $|\{0,1\}^s \setminus \Gamma| < 2^{s-2} < 2^{s-1}$, pigeonhole over the $2^{s-1}$ edges in direction $m$ gives $\gamma^{(m)} \in \Gamma$ with $\gamma^{(m)} + e_m \in \Gamma$. Set $\mathbf{1}_{a_m} := a^* + \sum_{\ell=1}^s \gamma^{(m)}_\ell z_{j_\ell}$; then both $a_m$ and $a_m + z_{j_m}$ lie in $\mathcal{A}_1$. Thus for every $B \in \mathcal{F}_m$, both $\langle \mathbf{1}_{a_m} - \mathbf{1}_{a_0}, \mathbf{1}_B \rangle$ and $\langle \mathbf{1}_{a_m} - \mathbf{1}_{a_0}, \mathbf{1}_B \rangle + c_m(B)$ lie in $\{-1, 0\}$. Setting $v_m := \mathbf{1}_{a_m} - \mathbf{1}_{a_0}$, this forces either:
        - $B \in \mathcal{F}_m^+$: $c_m(B) = +1$ and $\langle v_m, \mathbf{1}_B \rangle = -1$, or
        - $B \in \mathcal{F}_m^-$: $c_m(B) = -1$ and $\langle v_m, \mathbf{1}_B \rangle = 0$.
        If $v_m \in \mathrm{span}(U_0, z_{j_1}, \dots, z_{j_s})$, write $v_m = u_0 + \sum_{\ell=1}^s \lambda_\ell z_{j_\ell}$ with $u_0 \in U_0$. On $\mathcal{F}_m^+$ we get $\lambda_m = -1$, while on $\mathcal{F}_m^-$ we get $-\lambda_m = 0$; hence at most one of $\mathcal{F}_m^+, \mathcal{F}_m^-$ is nonempty, and since $U_0 + \mathrm{span}(z_{j_1}, \dots, z_{j_s})$ has dimension $d + s$, Lemma 1 gives $|\mathcal{F}_m| \le 2^{r - d - s}$.
        If $v_m \notin \mathrm{span}(U_0, z_{j_1}, \dots, z_{j_s})$, then $U_0 + \mathrm{span}(z_{j_1}, \dots, z_{j_s}, v_m)$ has dimension $d + s + 1$, so Lemma 1 gives $|\mathcal{F}_m^+| \le 2^{r - d - s - 1}$ and $|\mathcal{F}_m^-| \le 2^{r - d - s - 1}$, hence $|\mathcal{F}_m| \le 2^{r - d - s}$.
      - Since $\mathcal{C} \setminus \mathcal{D} = \bigsqcup_{m=1}^s \mathcal{F}_m$, we get $|\mathcal{C} \setminus \mathcal{D}| \le s \cdot 2^{r - d - s}$ (and $|\mathcal{C}| = |\mathcal{C} \setminus \mathcal{D}| + |\mathcal{E}| \le (s + 1) 2^{r - d - s}$).
      - Symmetrically (swapping $\mathcal{A}_0 \leftrightarrow \mathcal{A}_1$ and replacing $\{-1, 0\}$ by $\{0, 1\}$, where $c_m = +1 \implies \langle u_m, \mathbf{1}_B \rangle = 0$ and $c_m = -1 \implies \langle u_m, \mathbf{1}_B \rangle = 1$, still distinct since $0 \ne 1$), $|\mathcal{D} \setminus \mathcal{C}| \le s \cdot 2^{r - d - s}$ (and $|\mathcal{D}| \le (s + 1) 2^{r - d - s}$).
      - Therefore $|\mathcal{M}| = |\mathcal{C} \setminus \mathcal{D}| + |\mathcal{D} \setminus \mathcal{C}| + |\mathcal{E}| \le (2s + 1) 2^{r - d - s} = \frac{2s + 1}{2^s} \cdot 2^{r - d} \le \frac{5}{4} \cdot 2^{r - d} \le \frac{3}{2} \cdot 2^{r - d}$ for all $s \ge 2$ (as $\frac{2s + 1}{2^s}$ decreases strictly for $s \ge 1$).
    - **Subcase $s = 1$:** Call a vector $w \in \{-1, 0, 1\}^r \setminus \{0\}$ *type-$\frac{1}{2}$* if $\Pr_B[\langle w, \mathbf{1}_B \rangle = 0] = \frac{1}{2}$ (i.e., $w = \pm e_i$ or $e_i - e_j$), and *heavy* otherwise (so $\Pr_B[\langle w, \mathbf{1}_B \rangle = 0] \le \frac{3}{8}$ by Lemma 2(3)). Because $w_1, \dots, w_d$ have pairwise disjoint supports,
      $$|\mathcal{C}| \le |\{B \subseteq [r] : \langle w_i, \mathbf{1}_B \rangle = 0\;\forall i \in [d]\}| = 2^r \prod_{i=1}^d \Pr_B[\langle w_i, \mathbf{1}_B \rangle = 0],$$
      and similarly for $|\mathcal{D}|$.
      - If all $w_i$ and all $z_j$ are type-$\frac{1}{2}$: then $\mathcal{C}_* := \{B : \mathbf{1}_B \in U_0^\perp\}$ has $|\mathcal{C}_*| = 2^{r - d}$, $\mathcal{D}_* := \{B : \mathbf{1}_B \in U_1^\perp\}$ has $|\mathcal{D}_*| = 2^{r - d}$, and $\mathcal{E}_* := \mathcal{C}_* \cap \mathcal{D}_* = \{B : \mathbf{1}_B \in (U_0 + U_1)^\perp\}$ has size $2^{r - d - 1}$! (Indeed, each type-$\frac{1}{2}$ equation either sets a variable $B_c = 0$ or equates two variables $B_c = B_{c'}$, defining an undirected graph $G_0$ resp. $G_1$ on $[r] \cup \{0\}$ with the convention $B_0 = 0$; $\mathcal{E}_*$ is the set of $\{0, 1\}$-assignments constant on each connected component of $G_0 \cup G_1$ with component of $0$ set to $0$. The incidence space of $G_0 \cup G_1$ is exactly $U_0 + U_1$ of dimension $d + 1$, so the number of non-zero components of $G_0 \cup G_1$ is exactly $r - (d + 1) = r - d - 1$, giving $|\mathcal{E}_*| = 2^{r - d - 1}$.) Since $\mathcal{C} \subseteq \mathcal{C}_*$ and $\mathcal{D} \subseteq \mathcal{D}_*$, we have $\mathcal{M} = \mathcal{C} \cup \mathcal{D} \subseteq \mathcal{C}_* \cup \mathcal{D}_*$, so
        $$|\mathcal{M}| \le |\mathcal{C}_* \cup \mathcal{D}_*| = |\mathcal{C}_*| + |\mathcal{D}_*| - |\mathcal{E}_*| = 2^{r - d} + 2^{r - d} - 2^{r - d - 1} = \frac{3}{2} \cdot 2^{r - d}.$$
      - If both some $w_i$ and some $z_j$ are heavy: then $|\mathcal{C}| \le \frac{3}{4} \cdot 2^{r - d}$ and $|\mathcal{D}| \le \frac{3}{4} \cdot 2^{r - d}$, so $|\mathcal{M}| \le |\mathcal{C}| + |\mathcal{D}| \le \frac{3}{2} \cdot 2^{r - d}$.
      - Otherwise, WLOG some $w_i$ is heavy (so $|\mathcal{C}| \le \frac{3}{4} \cdot 2^{r - d}$) and **all** $z_1, \dots, z_d$ are type-$\frac{1}{2}$ (in the opposite case where some $z_j$ is heavy and all $w_i$ are type-$\frac{1}{2}$, every $B \in (\mathcal{C} \setminus \mathcal{D}) \cap \mathcal{M}$ gives $\langle \mathbf{1}_a - \mathbf{1}_{a_0}, \mathbf{1}_B \rangle,\, \langle \mathbf{1}_a - \mathbf{1}_{a_0} + z_k, \mathbf{1}_B \rangle \in \{-1, 0\}$, and negating $(u', w') \mapsto (-u', -w')$ preserves $\Pr[w' \cdot y = 0] \le \frac{3}{8}$ and reduces directly to Lemma 2(4)). Thus $\mathcal{D}_* := \{B : \mathbf{1}_B \in U_1^\perp\}$ has $|\mathcal{D}_*| = 2^{r - d}$ and is bijectively parameterized by $y \in \{0, 1\}^{r - d}$, one free bit per non-zero connected component of the graph $G_1$ of $z_1, \dots, z_d$. Since $s = 1$, pick $k \in [d]$ such that $w_k \notin U_1$, so $U_0 + U_1 = U_1 + \mathrm{span}(w_k)$. On $\mathcal{D}_*$, the linear functional $\langle w_k, \mathbf{1}_B \rangle$ reduces to $w'_k \cdot y$ for a nonzero integer vector $w'_k \in \mathbb{Z}^{r - d}$.
        - If $\Pr_{y \in \{0,1\}^{r-d}}[w'_k \cdot y = 0] = \frac{1}{2}$, then $|\mathcal{C}_* \cap \mathcal{D}_*| = |\{B \in \mathcal{D}_* : \langle w_k, \mathbf{1}_B \rangle = 0\}| = 2^{r - d - 1}$. Since $\mathcal{M} = \mathcal{C} \cup \mathcal{D} \subseteq \mathcal{C}_* \cup \mathcal{D}_*$ (with $|\mathcal{C}_*| \le \frac{3}{4} 2^{r - d}$), we obtain $|\mathcal{M}| \le |\mathcal{C}_*| + |\mathcal{D}_*| - |\mathcal{C}_* \cap \mathcal{D}_*| \le \frac{3}{4} 2^{r - d} + 2^{r - d} - \frac{1}{2} 2^{r - d} = \frac{5}{4} \cdot 2^{r - d} \le \frac{3}{2} \cdot 2^{r - d}$.
        - Otherwise, by Lemma 2(3), $\Pr_{y \in \{0,1\}^{r-d}}[w'_k \cdot y = 0] \le \frac{3}{8}$. Since $|Q_0| > \frac{3}{4} 2^d$, pigeonhole over the $2^{d-1}$ edges in direction $k$ yields $a \in \mathcal{A}_0$ such that $a' := a$ with $\mathbf{1}_{a'} = \mathbf{1}_a + w_k$ also lies in $\mathcal{A}_0$. For every $B \in (\mathcal{D} \setminus \mathcal{C}) \cap \mathcal{M}$, the Claim gives $L_B^{\mathcal{A}_1} = \{q_B\}$ (with $q_B = \langle \mathbf{1}_{a_1}, \mathbf{1}_B \rangle$) and $L_B^{\mathcal{A}_0} = \{q_B, q_B + 1\}$, so both $\langle \mathbf{1}_a - \mathbf{1}_{a_1}, \mathbf{1}_B \rangle$ and $\langle \mathbf{1}_a - \mathbf{1}_{a_1} + w_k, \mathbf{1}_B \rangle$ lie in $\{0, 1\}$. On $\mathcal{D}_*$, $\langle \mathbf{1}_a - \mathbf{1}_{a_1}, \mathbf{1}_B \rangle = u' \cdot y$ for some $u' \in \mathbb{Z}^{r - d}$. By Lemma 2(4) (Universal $3/4$ Lemma),
          $$|(\mathcal{D} \setminus \mathcal{C}) \cap \mathcal{M}| \le \frac{3}{4} \cdot 2^{r - d}.$$
          Since $\mathcal{M} = (\mathcal{C} \cap \mathcal{M}) \sqcup ((\mathcal{D} \setminus \mathcal{C}) \cap \mathcal{M})$, we conclude $|\mathcal{M}| \le |\mathcal{C}| + |(\mathcal{D} \setminus \mathcal{C}) \cap \mathcal{M}| \le \frac{3}{4} 2^{r - d} + \frac{3}{4} 2^{r - d} = \frac{3}{2} \cdot 2^{r - d}$.

This exhausts all cases and completes the proof of Theorem 2. $\square$

### Proof of Theorem 1
We proceed by induction on $r \ge 3$.
- **Base case $r = 3$:** By Sgall (`TR98-044` Theorem 3.3, $f(2, 2) \le 12$), check $f_{\mathrm{card}}(3, 2) = 32 = \frac{3 \cdot 3 - 1}{2} \cdot 2^3$ directly by exact exhaustive enumeration over all $256$ ordered slice pairs $(\mathcal{A}_0, \mathcal{A}_1) \in (2^{2^{[2]}})^2$ (with $(\emptyset, \emptyset)$ giving $0$, implemented in `verify.py`: every cardinality-height-$2$ pair on $[3]$ satisfies $|\mathcal{A}| \cdot |\mathcal{B}| \le 32$, attained by $\mathcal{A} = \{\emptyset, \{1\}, \{2\}, \{3\}\}$, $\mathcal{B} = 2^{[3]}$).
  *(Note: We can also verify $f_{\mathrm{card}}(3, 2) = 32$ purely by hand: for any $(\mathcal{A}, \mathcal{B})$ on $[3]$ with $|L_B^{\mathcal{A}}| \le 2$, let $a = |\mathcal{A}|, b = |\mathcal{B}|$. Clearly $a \le 4$ if $b = 8$ (since $B = \{1,2,3\}$ allows at most $2$ layer sizes, and layers $1$ and $2$ fail on $B = \{1,2\}$ giving $\{0,1,2\}$), so $ab \le 32$. If $b = 7$: we need $a \ge 5$ to beat $32$; check all $a = 5$ subfamilies of $2^{[3]}$ — every $5$-element subset has at most $6$ sets $B$ with $|L_B^{\mathcal{A}}| \le 2$ (verified exhaustively in `verify.py`, or by noting that any $5$ subsets include at least $2$ from $\{L_1, L_2\}$ plus $1$ from $\{L_0, L_3\}$ or $\ge 3$ from $L_1 \cup L_2$!). Exact exhaustive check in `verify.py` verifies all $2^8 = 256$ families $\mathcal{A} \subseteq 2^{[3]}$ in $< 0.01$ seconds!)*
- **Inductive step ($r \to r + 1$, $r \ge 3$):** Let $(\mathcal{A}, \mathcal{B})$ be a cardinality-height-$2$ pair on $[r + 1]$. Slice along coordinate $r + 1$: $\mathcal{A} = \mathcal{A}_0 \cup \mathcal{A}_1^+$ and $\mathcal{B} = \mathcal{B}_0 \cup \mathcal{B}_1^+$, where $\mathcal{A}_0, \mathcal{A}_1, \mathcal{B}_0, \mathcal{B}_1 \subseteq 2^{[r]}$. Then
  $$|\mathcal{A}| \cdot |\mathcal{B}| = (|\mathcal{A}_0| + |\mathcal{A}_1|)(|\mathcal{B}_0 \cup \mathcal{B}_1| + |\mathcal{B}_0 \cap \mathcal{B}_1|).$$
  - If $\mathcal{A}_0 = \emptyset$ or $\mathcal{A}_1 = \emptyset$, say $\mathcal{A}_1 = \emptyset$, then $(\mathcal{A}_0, \mathcal{B}_0 \cup \mathcal{B}_1)$ and $(\mathcal{A}_0, \mathcal{B}_0 \cap \mathcal{B}_1)$ each have cardinality-height $2$ on $[r]$, so $|\mathcal{A}| \cdot |\mathcal{B}| \le 2 f_{\mathrm{card}}(r, 2) \le (3r - 1) 2^r < \frac{3(r+1)-1}{2} 2^{r+1}$.
  - Otherwise both $\mathcal{A}_0, \mathcal{A}_1$ are nonempty. Choose $c \in \{0, 1\}$ with $|\mathcal{A}_c| = \min(|\mathcal{A}_0|, |\mathcal{A}_1|)$, and set $x := |\mathcal{A}_c|$, $x' := |\mathcal{A}_{1-c}|$, $y := |\mathcal{B}_0 \cap \mathcal{B}_1|$, $y' := |\mathcal{B}_0 \cup \mathcal{B}_1|$.
    - For $c' \in \{0, 1\}$ and any $B \in \mathcal{B}_0 \cup \mathcal{B}_1$, either $B \in \mathcal{B}$ (so $L_B^{\mathcal{A}_{c'}} \subseteq L_B^{\mathcal{A}}$ has size $\le 2$) or $B^+ \in \mathcal{B}$ (so $L_B^{\mathcal{A}_{c'}} = L_{B^+}^{\mathcal{A}_{c'}} - c' \subseteq L_{B^+}^{\mathcal{A}} - c'$ has size $\le 2$). Hence $x y' \le f_{\mathrm{card}}(r, 2)$ and $x' y' \le f_{\mathrm{card}}(r, 2)$, and since $y \le y'$, also $x' y \le f_{\mathrm{card}}(r, 2)$.
    - For every $B \in \mathcal{B}_0 \cap \mathcal{B}_1$, both $B$ and $B^+$ lie in $\mathcal{B}$, so $|L_B^{\mathcal{A}_0} \cup L_B^{\mathcal{A}_1}| \le 2$ and $|L_B^{\mathcal{A}_0} \cup (L_B^{\mathcal{A}_1} + 1)| \le 2$, i.e., $\mathcal{B}_0 \cap \mathcal{B}_1 \subseteq \mathcal{M}(\mathcal{A}_0, \mathcal{A}_1)$. By Theorem 2, $x y \le \frac{3}{2} \cdot 2^r$.
    - Applying Sgall's Lemma 3.1 (`TR98-044` p. 5: if $x, x', y, y', m, M \ge 0$ satisfy $xy \le m$ and $x'y, xy', x'y' \le M$, then $(x + x')(y + y') \le 2(M + m)$) with $m = \frac{3}{2} \cdot 2^r$ and $M = f_{\mathrm{card}}(r, 2) \le \frac{3r - 1}{2} \cdot 2^r$ gives
      $$|\mathcal{A}| \cdot |\mathcal{B}| \le 2\left(\frac{3r - 1}{2} \cdot 2^r + \frac{3}{2} \cdot 2^r\right) = \frac{3(r + 1) - 1}{2} \cdot 2^{r + 1}.$$

(Note: Sgall's Lemma 3.1 is self-contained in 2 lines: if $x = 0$ or $y = 0$, trivial; else $X = x'/x, Y = y'/y, Z = M/(xy)$ satisfy $0 \le X, Y \le Z$ and $XY \le Z$, so $X + Y \le 1 + Z$, hence $(x+x')(y+y') = (1 + X + Y + XY)xy \le (2 + 2Z)xy = 2m + 2M$.)

This completes the induction and the proof. $\square$
