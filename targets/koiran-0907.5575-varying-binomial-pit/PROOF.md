# Settlement of Koiran (2009) §6 Item 2 (Varying Binomials) & Kaltofen's $(X^n-1)/(X-1)$ Question

## 1. Exact Primary-Source Statements

**Primary source:** Pascal Koiran, *"A Hitting Set Construction, with Applications to Arithmetic Circuit Lower Bounds"*, `arXiv:0907.5575v2` (December 8, 2009; cached at `tools/.arxiv_cache/eprint/0907.5575/main.tex`; note arXiv/DBLP metadata lists the singular *"Application"*). No formal journal or conference publication exists under this title.

In Section 1 (Equation `(1)`, label `\ref{expression}`, lines 91–94), Koiran studies univariate polynomials represented in the **fixed-binomial form**
$$\sum_{j=0}^t c_j X^{\alpha_j}(a + b X)^{\beta_j}, \tag{1}$$
with $c_j, a, b \in \mathbb{Q}$ and nonnegative integer exponents $\alpha_j, \beta_j \in \mathbb{Z}_{\ge 0}$ given in binary. Three explicit open questions appear in Section 6 (*Further Remarks*) and the *Acknowledgments*:

1. **Kaltofen's Question (*Acknowledgments*, line 667):**
   > *"This work was to a large extent triggered by a question of Erich Kaltofen: can the polynomial $(X^n-1)/(X-1)$ be represented efficiently under form (\ref{expression}) ?"*

2. **Varying-Binomial PIT and Lower Bounds (Section 6, Item 2, lines 657–663):**
   > *"2. Consider now expressions of the form*
   > $$\sum_{j=0}^t c_j X^{\alpha_j}(a_j + b_j X)^{\beta_j}.$$
   > *In (\ref{expression}) we have $a_j = a$ and $b_j = b$ for all $j$. Is deterministic identity testing feasible, either in a black-box or non-black-box way? Is it possible to derive lower bounds for this form of polynomial representation?"*

3. **Sibling Gap for $\prod_i(X^i - 1)$ under Two Fixed Binomials (Section 6, Item 1, lines 636–645):**
   > *"1. Consider expressions of the form $\sum_{j=0}^t c_j (a+bX)^{\alpha_j}(c+dX)^{\beta_j}$. ... Unfortunately, the change of variable $Y = a + bX$ is non-black-box and as a result we do not have a lower bound for polynomials of the form $\prod_i (X^i - 1)$."*

### Context of Prior Work (`KaKoi05`, `GKPS11`, `KPT12/15`, `CGKPS13/21`, `Lenstra99`)
- For the fixed-binomial form `(1)`, Kaltofen–Koiran (2005, `[KaKoi05]`) gave a deterministic white-box PIT algorithm, and Koiran (`0907.5575v2`, Theorem 1 / `Theorem \ref{main}`) proved exponential lower bounds for $\prod_{i=1}^{2^n}(X^i-1)$ under `(1)` assuming $c_j, a, b \in \mathbb{Q}$ and explicit bounds on $\log\alpha_j, \log\beta_j$, and projective coefficient height $H(c)$; this did **not** resolve Kaltofen's $(X^n-1)/(X-1)$ question (which has only $n$-th roots of unity) nor complex coefficients.
- For varying binomials (§6 Item 2) and more general sums of products of powers of univariate polynomials:
  - **Real-root & black-box PIT (`KPT12/15`):** Koiran–Portier–Tavenas (`arXiv:1205.1015v3`, *J. Symb. Comput.* **68**, 2015, pp. 137–156) bounded the number of **distinct real roots** $Z_{\mathbb{R}}(f) = O(t^4)$ (`Thm_model2`), yielding an $O(t^4)$-query black-box hitting set over $\mathbb{R}$ in the unit-cost arithmetic model (`cor_blackbox2`, whose evaluations at integers $\ge 2$ have exponential bit-size $\Omega(\beta_{\max})$) and a white-box PIT algorithm running in time $\tilde{O}(C 2^{4 m k^2 \log t})$ (`pro_whitebox1`, exponential in $t^3$), while leaving both $(X^n-1)/(X-1)$ and $\prod_{i=1}^M(X^i-1)$ untouched (they have $\le 1$ and $2$ distinct real roots, respectively) and leaving $\mathbb{C}$ untouched. Grenet–Koiran–Portier–Strozecki (`arXiv:1107.1434`, FSTTCS 2011, `GKPS11`) gave white-box PIT polynomial in $\max\alpha_{ij}$ (unary in exponents) and exponential in $k, m$.
  - **Monic & non-monic-oracle white-box PIT (`CGKPS13/21`):** Chattopadhyay, Grenet, Koiran, Portier, and Strozecki (*"Computing the multilinear factors of lacunary polynomials without heights"*, `arXiv:1311.5694v2`, Apr. 2020; preliminary bivariate version `arXiv:1206.4224v3` / ISSAC 2013; published in *J. Symb. Comput.* **104**, 2021, pp. 183–206, **Theorem 3.7**) proved deterministic polynomial-time white-box PIT over any number field for arbitrary **monic** sums of products of powers $\sum_{j=1}^k a_j \prod_{i=1}^m f_i^{\alpha_{i,j}}$ (already settling monic varying binomials in strictly greater generality), and showed that with an oracle deciding $\sum_j a_j \prod_i \lambda_i^{\alpha_{i,j}} = 0$ the algorithm extends to arbitrary non-monic $f_i$ (settling the unrestricted $\mathsf{MultiPowSumZero}$ upper reduction for varying binomials). Combined with Lenstra (1999) (invoked in `CGKPS13/21` Theorem 3.5 to decide $\sum_j a_j v^{\beta_j} = 0$ in deterministic polynomial time over any number field), `CGKPS13/21` also implies deterministic $\mathsf{P}$ white-box PIT for single-base varying binomials. However, `CGKPS13/21` does **not** prove complex/char-$0$ lower bounds for $(X^N-1)/(X-1)$ or $\prod_{i=1}^M(X^i-1)$, does **not** eliminate oracle calls on non-degenerate non-monic multi-root/mixed components or $\le 2$-base single-root components, and does **not** establish the shared-exponent $\mathsf{PowSumZero}$ reduction or matching lower reductions.

---

## 2. Main Results Summary

All proofs below are **100% self-contained** over any field $K$ of characteristic $0$ (passing to its algebraic closure $\overline{K}$), built from two short Wronskian theorems for $S$-units (Theorems 1 and 2, following the classical Wronskian $S$-unit / multiplicity lineage of Voloch 1985, Brownawell–Masser 1986, Zannier 1993/1995, Kayal–Saha 2011, and `CGKPS13/21` Theorem 2.6):

1. **Unconditional Negative Settlement of Kaltofen's Question (Theorem 3 — *Acknowledgments*, L667; novel):**
   Over **any** field $K$ of characteristic $0$ (including $\mathbb{C}$), with **no** bit-size or height restrictions on $c_j, a_j, b_j, \alpha_j, \beta_j$, any representation of $(X^N - 1)/(X - 1)$ ($N \ge 1$) satisfies:
   - **$N \le 2(t+1)^2$, i.e., $t \ge \sqrt{N/2} - 1 = \Omega(N^{1/2})$** under Koiran's fixed-binomial form `(1)` (exact at $t=0$: $N \le 2$);
   - **$N \le (t+1)^2(t+2)$, i.e., $t > N^{1/3} - 2 = \Omega(N^{1/3})$** under Koiran's varying-binomial form §6 Item 2 (also exact at $t=0$: $N \le 2$).
   More generally, for any $c \in \overline{K}^\times$ and nonconstant divisor $Q \mid (X^N - c)$ of degree $d \ge 1$, representing $(X^N - c)/Q(X)$ requires $N \le (t+1)^2(d+1)$ (fixed binomial) and $N \le (t+1)^2(t+d+1)$ (varying binomials). In particular, prime cyclotomic polynomials $\Phi_p(X)$ require $t = \Omega(p^{1/3})$ terms, and Koiran's varying-binomial class fails dramatically to be closed under division by a single linear factor $(X - 1)$ ($X^N - 1$ has $t = 1$ vs. $\Omega(N^{1/3})$ for $(X^N - 1)/(X - 1)$).

2. **Unconditional Complex/Char-$0$ Lower Bounds for Koiran's $\prod_{i=1}^M(X^i - 1)$ and All Its Nonzero Multiples (Theorem 4 & Proposition 5 — §6 Item 2 Lower Bounds & §6 Item 1 L643–644; novel):**
   Over **any** field $K$ of characteristic $0$ (including $\mathbb{C}$), with **no** bit-size or height restrictions, any representation of **any nonzero multiple** $f(X) = h(X)\prod_{i=1}^M(X^i - 1)$ ($M \ge 1$) satisfies:
   - **$M < 12(t+1)^{3/2}$, i.e., $t > (M/12)^{2/3} - 1 = \Omega(M^{2/3})$** under fixed binomials `(1)` **and** under §6 Item 1 $\sum_{j=0}^t c_j(a+bX)^{\alpha_j}(c+dX)^{\beta_j}$ (directly closing Koiran's gap at L643–644);
   - **$M < 10(t+1)^2$, i.e., $t > \sqrt{M/10} - 1 = \Omega(M^{1/2})$** under varying binomials §6 Item 2.
   We also show (Proposition 5) that over $\mathbb{C}$, $f_N(X) = (1 + iX)^N - (1 - iX)^N$ has $t = 1$ yet $N$ distinct real roots for every odd $N$, demonstrating that `KPT12/15`'s real-root bound breaks down completely at $t = 1$ over $\mathbb{C}$.

3. **Non-Monic White-Box PIT Refinements and Exact $\mathsf{P}$-Turing Equivalences for §6 Item 2 (Theorems 6, 7, 8 — §6 Item 2 PIT):**
   In the standard binary-exponent bit-complexity model over $\mathbb{Q}$ (input bit-length $B$), refining `CGKPS13/21` Theorem 3.7 on non-monic varying binomials:
   - **Structural Height-Gap Reduction (Theorem 6; novel non-monic folding for Type 1/Type 2):** Partitioning surviving terms into connected components of $\operatorname{ht}(u_i/u_j) \le H_{\max} = (m-2)^2 R = O(t^3)$ and factoring out each component's common $X^{A_{\min}}$ (and $(X-r)^{B_{\min}}$ for single-root Type-1 components) bounds **all** Case-4 exponents by $B_j \le D_C = O(t^4)$ in every **Type-2** component (multi-root or mixed with monomials), and collapses every **Type-1** component (single nonzero root) to polynomial degree $\le 2 D_C$ with a **single shared exponent** $B_{\min}$ across the component.
   - **Deterministic $\mathsf{P}$ Classes (Theorem 7):**
     - **(c) Novel non-monic $\mathsf{P}$ regime:** White-box PIT runs in **unconditional deterministic $\mathsf{P}$** for all **non-degenerate** varying binomials ($a_j b_j \neq 0$ whenever $\beta_j > 0$) whose every Type-1 component has $\le 2$ distinct scaling magnitudes $|b_j|$ — in particular, **every non-degenerate Type-2 component is decided unconditionally in $\mathsf{P}$ even with arbitrarily many distinct non-monic scaling factors $b_j$** (eliminating `CGKPS13/21` Theorem 3.7's oracle calls on all such components).
     - **(a)–(b) Unified recovery of prior $\mathsf{P}$ regimes:** Our framework also recovers deterministic $\mathsf{P}$ PIT for **(a)** monic/unit-base varying binomials (already settled in greater generality by `CGKPS13/21` Theorem 3.7) and **(b)** single-base/fixed-base varying binomials (already implied by `CGKPS13/21` Theorems 3.5 & 3.7 + Lenstra 1999, here given an elementary 7-line factor-free rational proof via Lemma 4).
   - **Exact $\mathsf{P}$-Turing Equivalences (Theorem 8; novel equivalence & shared-exponent sharpening):**
     - **(1)** White-box PIT for non-degenerate varying binomials ($a_j b_j \neq 0$ whenever $\beta_j > 0$) is **$\mathsf{P}$-Turing-equivalent to shared-exponent $\mathsf{PowSumZero}$** (deciding $\sum_{j=1}^m E_j \gamma_j^N = 0$ for a single binary $N \in \mathbb{Z}_{\ge 0}$ — sharpening `CGKPS13/21`'s multi-exponent oracle on non-degenerate inputs and providing the matching $\mathsf{P}$-many-one lower reduction);
     - **(2)** White-box PIT for unrestricted varying binomials (allowing $a_j = 0$ or $b_j = 0$ with binary $\beta_j > 0$) is **$\mathsf{P}$-Turing-equivalent to $\mathsf{MultiPowSumZero}$** (arbitrary binary $N_j$: upper reduction already in `CGKPS13/21` Theorem 3.7; matching $\mathsf{P}$-many-one lower reduction proved here).
     - Both problems lie in $\mathsf{EqSLP} \subseteq \mathsf{coRP} \cap \mathsf{CH}$; putting either in deterministic $\mathsf{P}$ for $m \ge 3$ bases remains an open arithmetic-circuit barrier.

---

## 3. Preliminaries and Core Wronskian Engine

Throughout this section, let $K$ be a field of characteristic $0$, let $\overline{K}$ be an algebraic closure of $K$, and consider the rational function field $\overline{K}(X)$ with standard formal derivation $f \mapsto f' = \frac{d}{dX} f$. The Wronskian height bounds for function-field $S$-unit equations descend classically from Voloch (1985), Brownawell–Masser (1986), and Zannier (1993/1995), and Wronskian multiplicity factorization for sums of powers of polynomials appears in Kayal–Saha (2011) and `CGKPS13/21` (`arXiv:1311.5694v2` Theorem 2.6 / `1206.4224v3` Theorem 13). For complete self-containment, we prove both Theorems 1 and 2 from scratch in elementary terms (using a short shortest-hyperedge-path argument in Theorem 1 to handle arbitrary rank $r \le m - 1$).

### Valuations, $S$-Units, and Height
Every nonzero rational function $f \in \overline{K}(X)^\times$ has a discrete valuation $\operatorname{ord}_P(f) \in \mathbb{Z}$ at every place $P \in \mathbb{P}^1(\overline{K}) = \overline{K} \cup \{\infty\}$:
- At a finite point $P \in \overline{K}$, write $f(X) = (X - P)^e A(X)/B(X)$ with $A, B \in \overline{K}[X]$ and $A(P)B(P) \neq 0$; then $\operatorname{ord}_P(f) := e$.
- At $P = \infty$, writing $f = A/B$ with $A, B \in \overline{K}[X] \setminus \{0\}$, define $\operatorname{ord}_\infty(f) := \deg B - \deg A$.
- By convention $\operatorname{ord}_P(0) := +\infty$.

Because $\overline{K}$ is algebraically closed, $A$ and $B$ factor completely into linear factors, giving the **product (sum-of-orders) formula**:
$$\sum_{P \in \mathbb{P}^1(\overline{K})} \operatorname{ord}_P(f) = 0 \qquad \text{for all } f \in \overline{K}(X)^\times.$$
For every $P \in \mathbb{P}^1(\overline{K})$, $\operatorname{ord}_P$ satisfies the **ultrametric inequality**: $\operatorname{ord}_P(f + g) \ge \min(\operatorname{ord}_P(f), \operatorname{ord}_P(g))$ and $\operatorname{ord}_P(\lambda f) = \operatorname{ord}_P(f)$ for all $\lambda \in \overline{K}^\times$.

Let $S_0 \subseteq \overline{K}$ be a finite set of points and set $S := S_0 \cup \{\infty\}$. A rational function $f \in \overline{K}(X)^\times$ is an **$S$-unit** if $\operatorname{ord}_P(f) = 0$ for all $P \in \mathbb{P}^1(\overline{K}) \setminus S$ (equivalently, every zero and pole of $f$ in $\overline{K}$ lies in $S_0$).

The **height** of $g \in \overline{K}(X)^\times$ is
$$\operatorname{ht}(g) := \sum_{P \in \mathbb{P}^1(\overline{K})} \max\bigl(0,\, \operatorname{ord}_P(g)\bigr).$$
Writing $g = P/Q$ with coprime $P, Q \in \overline{K}[X]$, $\operatorname{ht}(g) = \max(\deg P, \deg Q)$. For all $g, h \in \overline{K}(X)^\times$, $\operatorname{ht}(g^{-1}) = \operatorname{ht}(g)$ (since $\sum_P \operatorname{ord}_P(g) = 0$) and the **triangle inequality** holds:
$$\operatorname{ht}(g h) = \sum_P \max\bigl(0,\, \operatorname{ord}_P(g) + \operatorname{ord}_P(h)\bigr) \le \sum_P \max(0, \operatorname{ord}_P(g)) + \sum_P \max(0, \operatorname{ord}_P(h)) = \operatorname{ht}(g) + \operatorname{ht}(h).$$
For any tuple $(f_1, \dots, f_m) \in (\overline{K}(X)^\times)^m$, its **projective height** is
$$H(f_1 : \dots : f_m) := -\sum_{P \in \mathbb{P}^1(\overline{K})} \min_{1 \le i \le m} \operatorname{ord}_P(f_i).$$
For any pair $a, b \in \{1, \dots, m\}$, using $\max(0, x - y) = x - \min(x, y)$ and $\sum_P \operatorname{ord}_P(f_a) = 0$:
$$\operatorname{ht}\!\left(\frac{f_a}{f_b}\right) = \sum_P \bigl(\operatorname{ord}_P(f_a) - \min(\operatorname{ord}_P(f_a), \operatorname{ord}_P(f_b))\bigr) = -\sum_P \min\bigl(\operatorname{ord}_P(f_a), \operatorname{ord}_P(f_b)\bigr) \le H(f_1 : \dots : f_m). \tag{2}$$

### Lemma 1 (Wronskian Nonvanishing in Characteristic $0$)
*For $g_1, \dots, g_r \in \overline{K}(X)$ ($r \ge 1$), the Wronskian*
$$W(g_1, \dots, g_r) := \det\bigl(g_i^{(k)}\bigr)_{0 \le k \le r-1,\; 1 \le i \le r}$$
*vanishes identically if and only if $g_1, \dots, g_r$ are linearly dependent over $\overline{K}$.*

**Proof.**
($\Leftarrow$) If $\sum_{i=1}^r \lambda_i g_i = 0$ with not all $\lambda_i = 0$, differentiating $k$ times ($0 \le k \le r-1$) gives $\sum_{i=1}^r \lambda_i g_i^{(k)} = 0$, so the columns of the Wronskian matrix are linearly dependent over $\overline{K}$, hence $W(g_1, \dots, g_r) \equiv 0$.

($\Rightarrow$) We proceed by induction on $r \ge 1$. For $r = 1$, $W(g_1) = g_1 = 0$ directly gives dependence. Assume $r \ge 2$ and $W(g_1, \dots, g_r) \equiv 0$. If $g_1 \equiv 0$, we are done; otherwise set $h_i := g_i / g_1$ ($1 \le i \le r$), so $h_1 = 1$.

We first note the scaling identity $W(g_1 h_1, \dots, g_1 h_r) = g_1^r W(h_1, \dots, h_r)$: by Leibniz's rule, $(g_1 h_i)^{(k)} = g_1 h_i^{(k)} + \sum_{j=0}^{k-1} \binom{k}{j} g_1^{(k-j)} h_i^{(j)}$. For $k = 0, 1, \dots, r-1$ sequentially, subtracting $\sum_{j=0}^{k-1} \binom{k}{j}(g_1^{(k-j)}/g_1)$ times the (already reduced) row $j$ from row $k$ preserves the determinant and turns row $k$ into $(g_1 h_1^{(k)}, \dots, g_1 h_r^{(k)})$. Factoring $g_1$ from each of the $r$ rows yields $g_1^r W(h_1, \dots, h_r)$.

Since $h_1 = 1$, the first column of $W(1, h_2, \dots, h_r)$ is $(1, 0, \dots, 0)^T$, so expanding along column $1$ gives
$$0 \equiv W(g_1, \dots, g_r) = g_1^r W(1, h_2, \dots, h_r) = g_1^r W(h_2', \dots, h_r').$$
Since $g_1 \neq 0$, $W(h_2', \dots, h_r') \equiv 0$. By the induction hypothesis, there exist $\lambda_2, \dots, \lambda_r \in \overline{K}$, not all zero, such that $\left(\sum_{i=2}^r \lambda_i h_i\right)' = \sum_{i=2}^r \lambda_i h_i' = 0$. Let $u := \sum_{i=2}^r \lambda_i h_i = P/Q$ with $P, Q \in \overline{K}[X]$ coprime and $Q$ monic. Then $u' = (P'Q - PQ')/Q^2 = 0 \implies P'Q = PQ' \implies Q \mid Q'$. Because $\operatorname{char}(\overline{K}) = 0$, any nonconstant polynomial has $0 \le \deg Q' < \deg Q$, forcing $\deg Q = 0$, $Q = 1$, and $P' = 0 \implies u = P \in \overline{K}$. Setting $\lambda_1 := -u \in \overline{K}$ and multiplying by $g_1$ yields $\sum_{i=1}^r \lambda_i g_i = 0$ with not all $\lambda_i = 0$. $\square$

### Lemma 2 (Logarithmic Wronskian Valuation Bounds)
*Let $g_1, \dots, g_r \in \overline{K}(X)^\times$ ($r \ge 1$) be $S$-units ($S = S_0 \cup \{\infty\}$) that are linearly independent over $\overline{K}$, and define the logarithmic Wronskian*
$$L(g_1, \dots, g_r) := \frac{W(g_1, \dots, g_r)}{\prod_{i=1}^r g_i} = \det\!\left(\frac{g_i^{(k)}}{g_i}\right)_{0 \le k \le r-1,\; 1 \le i \le r} \in \overline{K}(X)^\times.$$
*Then:*
1. $\operatorname{ord}_P(L) \ge 0$ *for every* $P \in \overline{K} \setminus S_0$;
2. $\operatorname{ord}_P(L) \ge -\binom{r}{2}$ *for every* $P \in S_0$;
3. $\operatorname{ord}_\infty(L) \ge +\binom{r}{2}$.

**Proof.**
By Lemma 1, $W(g_1, \dots, g_r) \neq 0$, so $L \in \overline{K}(X)^\times$. For any $f \in \overline{K}(X)^\times$ and any $k \ge 0$:
- **At finite $P \in \overline{K}$:** Write any $g \in \overline{K}(X)^\times$ as $g(X) = (X-P)^d U(X)/V(X)$ with $d = \operatorname{ord}_P(g)$ and $U(P)V(P) \neq 0$. Differentiating yields $g'(X) = d(X-P)^{d-1}\frac{U}{V} + (X-P)^d \frac{U'V - UV'}{V^2}$. Hence $\operatorname{ord}_P(g') \ge d - 1$ for all $d \in \mathbb{Z}$, and whenever $d \ge 0$ (in particular when $d = 0$, where the first term vanishes), $\operatorname{ord}_P(g') \ge 0$. By induction on $k$, $\operatorname{ord}_P(f^{(k)}) \ge \operatorname{ord}_P(f) - k$ always, and if $\operatorname{ord}_P(f) = 0$ then $\operatorname{ord}_P(f^{(k)}) \ge 0$. Thus $\operatorname{ord}_P(f^{(k)}/f) \ge -k$ for all $P \in \overline{K}$, and $\operatorname{ord}_P(f^{(k)}/f) \ge 0$ whenever $P \notin S_0$.
- **At $P = \infty$:** Write $g = A/B$ with $A, B \in \overline{K}[X] \setminus \{0\}$. Then $g' = (A'B - AB')/B^2$ satisfies $\deg(A'B - AB') \le \deg A + \deg B - 1$ (with $\deg 0 = -\infty$), so $\operatorname{ord}_\infty(g') \ge 2\deg B - (\deg A + \deg B - 1) = \operatorname{ord}_\infty(g) + 1$. By induction on $k$, $\operatorname{ord}_\infty(f^{(k)}) \ge \operatorname{ord}_\infty(f) + k$, hence $\operatorname{ord}_\infty(f^{(k)}/f) \ge k$.

Expanding $L = \sum_{\sigma \in S_r} \operatorname{sgn}(\sigma) \prod_{k=0}^{r-1} \frac{g_{\sigma(k+1)}^{(k)}}{g_{\sigma(k+1)}}$ and applying the ultrametric inequality gives $\operatorname{ord}_P(L) \ge 0$ for $P \notin S$, $\operatorname{ord}_P(L) \ge -\sum_{k=0}^{r-1} k = -\binom{r}{2}$ for $P \in S_0$, and $\operatorname{ord}_\infty(L) \ge \sum_{k=0}^{r-1} k = \binom{r}{2}$. $\square$

### Lemma 3 (Full-Rank $S$-Unit Projective Height Bound)
*Let $f_1, \dots, f_m \in \overline{K}(X)^\times$ ($m \ge 2$) be $S$-units ($S = S_0 \cup \{\infty\}$) satisfying $f_1 + \dots + f_m = 0$ such that $f_1, \dots, f_{m-1}$ are linearly independent over $\overline{K}$. Then*
$$H(f_1 : \dots : f_m) \le \binom{m - 1}{2} \max\bigl(0,\, |S_0| - 1\bigr).$$

**Proof.**
If $m = 2$, $f_2 = -f_1$, so $H(f_1 : f_2) = -\sum_P \operatorname{ord}_P(f_1) = 0 = \binom{1}{2}\max(0, |S_0|-1)$.
Assume $m \ge 3$ (so $m - 1 \ge 2$; note $|S_0| \ge 1$ since if $S_0 = \emptyset$ every $S$-unit is constant, contradicting independence of $f_1, \dots, f_{m-1}$). Let $W := W(f_1, \dots, f_{m-1}) \in \overline{K}(X)^\times$ (nonzero by Lemma 1). For any $j \in \{1, \dots, m - 1\}$, adding all other columns $i \in \{1, \dots, m - 1\} \setminus \{j\}$ to column $j$ in $W(f_1, \dots, f_{m-1})$ replaces column $j$ by $\sum_{i=1}^{m-1} f_i = -f_m$ without changing the determinant; factoring out $-1$ and moving column $j$ past columns $j+1, \dots, m-1$ gives
$$W(f_1, \dots, \widehat{f_j}, \dots, f_m) = (-1)^{m-j} W \qquad \text{for all } j \in \{1, \dots, m\}.$$
Setting $L^{(j)} := L(f_1, \dots, \widehat{f_j}, \dots, f_m) = (-1)^{m-j} W f_j / \prod_{i=1}^m f_i$, taking $\operatorname{ord}_P$ yields
$$-\operatorname{ord}_P(f_j) = \operatorname{ord}_P(W) - \sum_{i=1}^m \operatorname{ord}_P(f_i) - \operatorname{ord}_P\bigl(L^{(j)}\bigr).$$
At each place $P \in \mathbb{P}^1(\overline{K})$, choose $j_P \in \{1, \dots, m\}$ achieving $\operatorname{ord}_P(f_{j_P}) = \min_{1 \le i \le m} \operatorname{ord}_P(f_i)$. Summing over all $P \in \mathbb{P}^1(\overline{K})$ and using the product formula $\sum_P \operatorname{ord}_P(W) = \sum_P \operatorname{ord}_P(f_i) = 0$ together with Lemma 2 (for $r = m - 1$) yields
$$H(f_1 : \dots : f_m) = -\sum_{P \in \mathbb{P}^1(\overline{K})} \operatorname{ord}_P\bigl(L^{(j_P)}\bigr) \le |S_0|\binom{m-1}{2} - \binom{m-1}{2} = \binom{m-1}{2}(|S_0| - 1). \quad \square$$

### Theorem 1 (Self-Contained Quadratic Pairwise $S$-Unit Height Bound)
*Let $f_1, \dots, f_m \in \overline{K}(X)^\times$ ($m \ge 2$) be $S$-units ($S = S_0 \cup \{\infty\}$) satisfying $f_1 + \dots + f_m = 0$ with **no proper nonempty vanishing subsum** ($\sum_{i \in I} f_i \neq 0$ for all $\emptyset \subsetneq I \subsetneq \{1, \dots, m\}$). Then for all $a, b \in \{1, \dots, m\}$:*
$$\operatorname{ht}\!\left(\frac{f_a}{f_b}\right) \le (m - 2)^2 \max\bigl(0,\, |S_0| - 1\bigr).$$

**Proof.**
If $f_a$ and $f_b$ are linearly dependent over $\overline{K}$, then $f_a/f_b \in \overline{K}^\times$ and $\operatorname{ht}(f_a/f_b) = 0 \le (m-2)^2 \max(0, |S_0|-1)$. Assume henceforth that $f_a, f_b$ are linearly independent over $\overline{K}$; in particular $r := \dim_{\overline{K}} \operatorname{span}_{\overline{K}}(f_1, \dots, f_m) \ge 2$, and since $\sum_{i=1}^m f_i = 0$ we have $r \le m - 1$ and $m \ge 3$.

Extend $\{a, b\}$ to an index set $B \subseteq \{1, \dots, m\}$ such that $\{f_s : s \in B\}$ is a $\overline{K}$-basis of $V := \operatorname{span}_{\overline{K}}(f_1, \dots, f_m)$, so $|B| = r$ and $a, b \in B$. For each $k \in \{1, \dots, m\} \setminus B$, write the unique expansion $f_k = \sum_{s \in B} \lambda_{k, s} f_s$ ($\lambda_{k, s} \in \overline{K}$) and define its support $S_k := \{s \in B : \lambda_{k, s} \neq 0\} \subseteq B$.

1. **Circuit height bound on each $S_k$:** Because $f_k \neq 0$, $S_k \neq \emptyset$. The $|S_k| + 1$ nonzero $S$-units $\{f_k\} \cup \{-\lambda_{k,s} f_s : s \in S_k\}$ sum to $0$ and the $|S_k|$ terms $\{-\lambda_{k,s} f_s : s \in S_k\}$ are linearly independent over $\overline{K}$. By Lemma 3 and `(2)`, for all $u, v \in S_k$:
   $$\operatorname{ht}\!\left(\frac{f_u}{f_v}\right) \le \binom{|S_k|}{2} \max\bigl(0,\, |S_0| - 1\bigr). \tag{3}$$

2. **Covering and connectedness of the hypergraph $\{S_k : k \notin B\}$ on $B$:** Substituting $f_k = \sum_{s \in B} \lambda_{k,s} f_s$ into $\sum_{i=1}^m f_i = 0$ yields $\sum_{s \in B} \bigl(1 + \sum_{k \notin B} \lambda_{k,s}\bigr) f_s = 0$. Linear independence of $\{f_s : s \in B\}$ gives $\sum_{k \notin B} \lambda_{k,s} = -1 \neq 0$, so every $s \in B$ belongs to at least one $S_k$. Moreover, $\{S_k : k \notin B\}$ is connected on $B$: if $B = B_1 \sqcup B_2$ ($B_1, B_2 \neq \emptyset$) with every $S_k$ contained wholly in $B_1$ or wholly in $B_2$, set $I_1 := B_1 \cup \{k \notin B : S_k \subseteq B_1\}$ and $I_2 := B_2 \cup \{k \notin B : S_k \subseteq B_2\}$. Then $\{1, \dots, m\} = I_1 \sqcup I_2$ ($I_1, I_2 \neq \emptyset$), $\sum_{i \in I_1} f_i \in \operatorname{span}(B_1)$, and $\sum_{i \in I_2} f_i \in \operatorname{span}(B_2)$. Since $\operatorname{span}(B_1) \cap \operatorname{span}(B_2) = \{0\}$ and their sum is $0$, $\sum_{i \in I_1} f_i = 0$, contradicting minimality.

3. **Shortest hyperedge path from $a$ to $b$:** Choose a minimum-length sequence $S_{k_1}, S_{k_2}, \dots, S_{k_p}$ ($p \ge 1$) such that $a \in S_{k_1}$, $b \in S_{k_p}$, and $S_{k_\ell} \cap S_{k_{\ell+1}} \neq \emptyset$ for $1 \le \ell \le p - 1$. By minimality of $p$:
   - $k_1, \dots, k_p \in \{1, \dots, m\} \setminus B$ are pairwise distinct, so $p \le m - r$, i.e., $r \le m - p$;
   - $a \notin S_{k_\ell}$ for all $\ell \ge 2$, and $b \notin S_{k_\ell}$ for all $\ell \le p - 1$;
   - $S_{k_u} \cap S_{k_w} = \emptyset$ whenever $w - u \ge 2$.

   Pick $v_0 := a$, $v_p := b$, and $v_\ell \in S_{k_\ell} \cap S_{k_{\ell+1}}$ for $1 \le \ell \le p - 1$. By the triangle inequality for $\operatorname{ht}$ applied to $f_a/f_b = \prod_{\ell=1}^p (f_{v_{\ell-1}}/f_{v_\ell})$ and `(3)`:
   $$\operatorname{ht}\!\left(\frac{f_a}{f_b}\right) \le \left(\sum_{\ell=1}^p \binom{|S_{k_\ell}|}{2}\right) \max\bigl(0,\, |S_0| - 1\bigr).$$
   Recall that for any nonnegative integers $x_1, \dots, x_q$ with $\sum_{i=1}^q x_i \le N$, $\sum_{i=1}^q \binom{x_i}{2} \le \binom{N}{2}$ (since $N(N-1) - \sum x_i(x_i-1) \ge \sum_{i \neq j} x_i x_j \ge 0$). We bound $\Sigma := \sum_{\ell=1}^p \binom{|S_{k_\ell}|}{2}$ in three cases:
   - **Case $p = 1$:** $\Sigma = \binom{|S_{k_1}|}{2} \le \binom{r}{2} \le \binom{m-1}{2} = \frac{(m-1)(m-2)}{2} \le (m-2)^2$ (using $m \ge 3$).
   - **Case $p \ge 2$ even:** The odd-indexed sets $\{S_{k_\ell} : \ell \text{ odd}\}$ are pairwise disjoint subsets of $B \setminus \{b\}$ (size sum $\le r - 1$), and the even-indexed sets $\{S_{k_\ell} : \ell \text{ even}\}$ are pairwise disjoint subsets of $B \setminus \{a\}$ (size sum $\le r - 1$). Also $v_1 \in S_{k_1} \cap S_{k_2}$ is distinct from $a$ and $b$, so $r \ge 3$ and $r \le m - p \le m - 2$ (hence $m \ge 5$). Thus
     $$\Sigma \le 2\binom{r-1}{2} = (r-1)(r-2) \le (m-3)(m-4) < (m-2)^2.$$
   - **Case $p \ge 3$ odd:** The even-indexed sets are pairwise disjoint subsets of $B \setminus \{a, b\}$ (size sum $\le r - 2$), contributing $\le \binom{r-2}{2}$. The odd-indexed sets are pairwise disjoint subsets of $B$, with $|S_{k_1}| \ge 2$ (containing $a \neq v_1$) and $|S_{k_p}| \ge 2$ (containing $b \neq v_{p-1}$), so $r \ge 4$ and $r \le m - p \le m - 3$. Letting $x_q := |S_{k_p}| \ge 2$ and $Y := \sum_{\ell \text{ odd},\, \ell < p} |S_{k_\ell}| \ge |S_{k_1}| \ge 2$ (so $Y + x_q \le r$), we have
     $$\sum_{\ell \text{ odd}} \binom{|S_{k_\ell}|}{2} \le \binom{Y}{2} + \binom{x_q}{2} = \binom{Y + x_q - 2}{2} + 1 - (Y - 2)(x_q - 2) \le \binom{r - 2}{2} + 1.$$
     Therefore $\Sigma \le 2\binom{r-2}{2} + 1 = (r-2)(r-3) + 1 < (r-1)(r-2)$ (since $2r - 5 \ge 3$ for $r \ge 4$), and since $r \le m - 3$, $\Sigma < (m-4)(m-5) < (m-2)^2$.

In all cases $\Sigma \le (m-2)^2$, completing the proof. $\square$

### Theorem 2 (Wronskian High-Multiplicity Root Bound over Characteristic $0$)
*Let $S_0 \subseteq \overline{K}$ be finite, let $f_1, \dots, f_m \in \overline{K}[X] \setminus \{0\}$ be polynomials whose roots all lie in $S_0$, and suppose $f(X) = \sum_{j=1}^m f_j(X) \not\equiv 0$. Let $r := \dim_{\overline{K}} \operatorname{span}_{\overline{K}}(f_1, \dots, f_m)$ ($1 \le r \le m$). Then*
$$\sum_{\xi \in \overline{K} \setminus S_0} \max\bigl(0,\, \operatorname{ord}_\xi(f) - (r - 1)\bigr) \le \binom{r}{2} \max\bigl(0,\, |S_0| - 1\bigr).$$

**Proof.**
Choose a $\overline{K}$-basis $\{g_1, \dots, g_r\} \subseteq \{f_1, \dots, f_m\}$ of $\operatorname{span}_{\overline{K}}(f_1, \dots, f_m)$ and write $f = \sum_{i=1}^r \lambda_i g_i$ ($\lambda_i \in \overline{K}$). Since $f \not\equiv 0$, reorder so $\lambda_1 \neq 0$.

If $r = 1$, $f = \lambda_1 g_1$ has all roots in $S_0$, so $\operatorname{ord}_\xi(f) = 0$ for all $\xi \notin S_0$ and both sides equal $0$. Assume $r \ge 2$ (which forces $|S_0| \ge 1$). By Lemma 1, $W := W(g_1, \dots, g_r) \in \overline{K}[X] \setminus \{0\}$. By column linearity of the determinant,
$$W(f, g_2, \dots, g_r) = \lambda_1 W(g_1, g_2, \dots, g_r) = \lambda_1 W.$$
Fix any $\xi \in \overline{K} \setminus S_0$ and let $\mu := \operatorname{ord}_\xi(f) \ge 0$. In the $r \times r$ matrix of $W(f, g_2, \dots, g_r)$, every entry in columns $2, \dots, r$ is a polynomial (hence has $\operatorname{ord}_\xi \ge 0$), while the $(k, 1)$-entry $f^{(k)}$ ($0 \le k \le r-1$) satisfies $\operatorname{ord}_\xi(f^{(k)}) \ge \max(0, \mu - k) \ge \max(0, \mu - (r - 1))$. Expanding along column $1$ gives $\operatorname{ord}_\xi(W) = \operatorname{ord}_\xi(\lambda_1 W) \ge \max(0, \mu - (r - 1))$.

For $L := W / \prod_{i=1}^r g_i$, every $g_i$ satisfies $\operatorname{ord}_\xi(g_i) = 0$ at $\xi \notin S_0$, so $\operatorname{ord}_\xi(L) = \operatorname{ord}_\xi(W) \ge \max(0, \operatorname{ord}_\xi(f) - (r - 1))$. Summing over all $\xi \in \overline{K} \setminus S_0$ and applying the product formula $\sum_{P \in \mathbb{P}^1} \operatorname{ord}_P(L) = 0$ together with Lemma 2 yields
$$\sum_{\xi \in \overline{K} \setminus S_0} \max\bigl(0,\, \operatorname{ord}_\xi(f) - (r - 1)\bigr) \le \sum_{\xi \in \overline{K} \setminus S_0} \operatorname{ord}_\xi(L) = -\operatorname{ord}_\infty(L) - \sum_{P \in S_0} \operatorname{ord}_P(L) \le \binom{r}{2}(|S_0| - 1). \quad \square$$

---

## 4. Unconditional Lower Bounds over Any Characteristic-$0$ Field

### Theorem 3 (Settlement of Kaltofen's Question & Sparse-Multiple Lower Bounds)
*Let $K$ be any field of characteristic $0$, let $N \ge 1$, $c \in \overline{K}^\times$, and let $Q \in \overline{K}[X]$ be any nonconstant divisor of $X^N - c$ of degree $d = \deg Q \ge 1$. Suppose $P(X) := (X^N - c)/Q(X)$ is represented as*
$$P(X) = \sum_{j=0}^t c_j X^{\alpha_j}(a_j + b_j X)^{\beta_j} \qquad (c_j, a_j, b_j \in \overline{K},\; \alpha_j, \beta_j \in \mathbb{Z}_{\ge 0}).$$
*Then:*
1. ***(Koiran's fixed-binomial form `(1)`: $a_j = a, b_j = b$ for all $j$)*** $N \le (t + 1)^2(d + 1)$. *In particular, for Kaltofen's polynomial $(X^N - 1)/(X - 1)$ ($c = 1, Q(X) = X - 1, d = 1$),*
   $$N \le 2(t + 1)^2, \qquad \text{hence} \qquad t \ge \sqrt{\frac{N}{2}} - 1 = \Omega\bigl(N^{1/2}\bigr).$$
2. ***(Koiran's varying-binomial form §6 Item 2)*** $N \le (t + 1)^2(t + d + 1)$. *In particular, for Kaltofen's polynomial $(X^N - 1)/(X - 1)$ ($d = 1$),*
   $$N \le (t + 1)^2(t + 2), \qquad \text{hence} \qquad t > N^{1/3} - 2 = \Omega\bigl(N^{1/3}\bigr).$$

**Proof.**
Drop all indices $j \in \{0, \dots, t\}$ whose summand $c_j X^{\alpha_j}(a_j + b_j X)^{\beta_j}$ is identically zero (i.e. $c_j = 0$, or $a_j = b_j = 0$ with $\beta_j > 0$), leaving a subset $J \subseteq \{0, \dots, t\}$ of size $|J| \le t + 1$. Multiply both sides by $Q(X)$ **without expanding**:
$$X^N + (-c) + \sum_{j \in J} \bigl(-c_j Q(X) X^{\alpha_j}(a_j + b_j X)^{\beta_j}\bigr) \equiv 0.$$
Write $f_{\mathrm{top}} := X^N$, $f_{\mathrm{const}} := -c$, and $w_j := -c_j Q(X) X^{\alpha_j}(a_j + b_j X)^{\beta_j}$ ($j \in J$). Every term in $\mathcal{T} := \{\mathrm{top}, \mathrm{const}\} \cup J$ is a nonzero polynomial.

Among all subsets $I \subseteq \mathcal{T}$ containing $\mathrm{const}$ whose terms sum to $0$, choose one, $I_1$, of **minimum cardinality**. Then $I_1$ has **no** proper nonempty vanishing subsum: any proper vanishing subsum $I_2 \subsetneq I_1$ could not contain $\mathrm{const}$ (by minimality of $|I_1|$), whence $I_1 \setminus I_2$ would still contain $\mathrm{const}$, sum to $0$, and have strictly smaller cardinality, a contradiction.

Next, we show $\mathrm{top} \in I_1$. Because $\deg Q = d \ge 1$ and $\overline{K}$ is algebraically closed, $Q$ has a root $\zeta \in \overline{K}$. Evaluating $\sum_{i \in I_1} f_i(X) \equiv 0$ at $X = \zeta$, every $w_j(\zeta) = 0$ ($j \in J$), while $f_{\mathrm{const}}(\zeta) = -c \neq 0$. If $\mathrm{top} \notin I_1$, the sum at $X = \zeta$ would equal $-c \neq 0$, a contradiction. Thus $\mathrm{top}, \mathrm{const} \in I_1$.

Let $m' := |I_1|$ and $J_1 := I_1 \cap J$, so $m' = |J_1| + 2 \le t + 3$ (and $m' \ge 3$ since $X^N - c \not\equiv 0$ for $N \ge 1$). Every term in $I_1$ has all its roots in
$$S_0(I_1) := \{0\} \cup Z_{\overline{K}}(Q) \cup \{-a_j/b_j : j \in J_1,\; b_j \neq 0,\; \beta_j > 0\}.$$
Since $Q \mid (X^N - c)$ and $c \neq 0$, we have $Q(0) \neq 0$ and $|Z_{\overline{K}}(Q)| \le \deg Q = d$. Hence:
- Under fixed binomials `(1)`: there is at most $1$ distinct ratio $-a/b$, so $|S_0(I_1)| \le 1 + d + 1 = d + 2$, i.e., $|S_0(I_1)| - 1 \le d + 1$.
- Under varying binomials §6 Item 2: $|S_0(I_1)| \le 1 + d + |J_1| = d + m' - 1 \le d + t + 2$, i.e., $|S_0(I_1)| - 1 \le t + d + 1$.

Applying Theorem 1 to the minimal vanishing $S(I_1)$-unit sum $I_1$ at the pair $(\mathrm{top}, \mathrm{const})$ gives
$$N = \operatorname{ht}\!\left(\frac{X^N}{-c}\right) = \operatorname{ht}\!\left(\frac{f_{\mathrm{top}}}{f_{\mathrm{const}}}\right) \le (m' - 2)^2 \bigl(|S_0(I_1)| - 1\bigr) \le (t + 1)^2 \bigl(|S_0(I_1)| - 1\bigr).$$
Substituting the two bounds on $|S_0(I_1)| - 1$ gives $N \le (t + 1)^2(d + 1)$ and $N \le (t + 1)^2(t + d + 1)$, respectively. For $d = 1$, $N \le 2(t+1)^2 \implies t \ge \sqrt{N/2} - 1$, and $N \le (t+1)^2(t+2) < (t+2)^3 \implies t > N^{1/3} - 2$. $\square$

*Remark (Tightness at $t = 0$ and Cyclotomic Consequences):* At $t = 0$, both bounds give $N \le 2$, which is tight: $(X^2 - 1)/(X - 1) = X + 1$ has $t = 0$, whereas $(X^3 - 1)/(X - 1) = X^2 + X + 1$ has two distinct nonzero roots and thus requires $t \ge 1$. For any prime $p$, the cyclotomic polynomial $\Phi_p(X) = (X^p - 1)/(X - 1)$ requires $t > p^{1/3} - 2$ varying binomial terms over $\mathbb{C}$. Moreover, the exact same proof applies to the even broader 2-factor varying-binomial model $\sum_{j=0}^t c_j (a_j + b_j X)^{\alpha_j}(c'_j + d_j X)^{\beta_j}$ (with $|S_0(I_1)| \le d + 1 + 2|J_1|$, yielding $N \le (t+1)^2(2t + d + 2)$ and $t = \Omega(N^{1/3})$ for Kaltofen's polynomial).

### Theorem 4 (Unconditional Char-$0$ Lower Bounds for $P_M(X) = \prod_{i=1}^M(X^i - 1)$ and All Its Multiples)
*Let $K$ be any field of characteristic $0$, let $M \ge 1$, and let $f(X) = h(X)\prod_{i=1}^M(X^i - 1)$ be any nonzero polynomial multiple of $P_M(X) := \prod_{i=1}^M(X^i - 1)$ over $\overline{K}$. Then:*
1. ***(Fixed binomial `(1)` and §6 Item 1 $\sum_{j=0}^t c_j (a + bX)^{\alpha_j}(c + dX)^{\beta_j}$)*** *Any representation of $f$ with $t + 1$ terms satisfies*
   $$M < 12(t + 1)^{3/2}, \qquad \text{hence} \qquad t > \left(\frac{M}{12}\right)^{2/3} - 1 = \Omega\bigl(M^{2/3}\bigr).$$
2. ***(Varying binomial §6 Item 2 $\sum_{j=0}^t c_j X^{\alpha_j}(a_j + b_j X)^{\beta_j}$)*** *Any representation of $f$ with $t + 1$ terms satisfies*
   $$M < 10(t + 1)^2, \qquad \text{hence} \qquad t > \sqrt{\frac{M}{10}} - 1 = \Omega\bigl(M^{1/2}\bigr).$$

**Proof.**
We first establish an elementary lower bound on the totient summatory function $\Phi(Q) := \sum_{q=1}^Q \phi(q)$: **$\Phi(Q) > Q^2 / 8$ for every integer $Q \ge 1$**. Indeed, for $Q = 1, 2$, $\Phi(1) = 1 > 1/8$ and $\Phi(2) = 2 > 1/2$. For $Q \ge 3$, partitioning $\{1, \dots, Q\}^2$ by $g = \gcd(a, b) \in \{1, \dots, Q\}$ counts the coprime pairs $(x, y) \in \{1, \dots, n\}^2$ as $2\Phi(n) - 1 \le n^2$, so
$$Q^2 = (2\Phi(Q) - 1) + \sum_{g=2}^Q \bigl(2\Phi(\lfloor Q/g \rfloor) - 1\bigr) \le 2\Phi(Q) - 1 + Q^2 \sum_{g=2}^Q \frac{1}{g^2}.$$
Using $\sum_{g=2}^Q \frac{1}{g^2} \le \frac{1}{4} + \sum_{g=3}^Q \left(\frac{1}{g-1} - \frac{1}{g}\right) = \frac{3}{4} - \frac{1}{Q} < \frac{3}{4}$ gives $2\Phi(Q) > \frac{1}{4} Q^2 + 1 > \frac{1}{4} Q^2$, hence $\Phi(Q) > Q^2/8$.

Because $\operatorname{char}(\overline{K}) = 0$, for every integer $q \ge 1$ the polynomial $X^q - 1$ has derivative $q X^{q-1}$ coprime to $X^q - 1$, so the roots of $X^q - 1$ form a cyclic subgroup $\mu_q \subseteq \overline{K}^\times$ of order $q$, containing exactly $\phi(q)$ primitive $q$-th roots of unity. Thus there are exactly $\Phi(Q)$ pairwise distinct elements $\zeta \in \overline{K}^\times$ of multiplicative order $q \le Q$. For each such $\zeta$ of order $q$, $\zeta^i = 1 \iff q \mid i$, and each $X^i - 1$ has simple roots, so
$$\operatorname{ord}_\zeta(f) \ge \operatorname{ord}_\zeta(P_M) = \left\lfloor \frac{M}{q} \right\rfloor \ge \left\lfloor \frac{M}{Q} \right\rfloor.$$

Drop any identically zero terms from the representation of $f$; the remaining $m \le t + 1$ terms span a subspace of dimension $r \le t + 1$ and have all roots in a finite set $S_0 \subseteq \overline{K}$. Set $Q := \left\lfloor \frac{M}{2(t + 1)} \right\rfloor$. Whenever $Q \ge 1$, every root of unity $\zeta$ of order $q \le Q$ satisfies $Q \le \frac{M}{2(t+1)} \implies t + 1 \le \frac{M}{2Q}$, hence
$$\operatorname{ord}_\zeta(f) - (r - 1) \ge \left\lfloor \frac{M}{Q} \right\rfloor - t > \frac{M}{Q} - (t + 1) \ge \frac{M}{2Q} > 0.$$

- **Part 1 (Fixed binomial `(1)` or §6 Item 1):** Every surviving term has roots in $S_0$ of size $|S_0| \le 2$ (namely $S_0 \subseteq \{0, -a/b\}$ for `(1)` or $S_0 \subseteq \{-a/b, -c/d\}$ for §6 Item 1), so $\max(0, |S_0| - 1) \le 1$ and $|S_0 \setminus \{0\}| \le 2$. Theorem 2 gives
  $$\sum_{\xi \in \overline{K} \setminus S_0} \max\bigl(0,\, \operatorname{ord}_\xi(f) - (r - 1)\bigr) \le \binom{t + 1}{2} \cdot 1 < \frac{(t + 1)^2}{2}.$$
  If $Q < 6$, then $\frac{M}{2(t+1)} < 6 \implies M < 12(t + 1) \le 12(t + 1)^{3/2}$. If $Q \ge 6$, then $Q^2/16 \ge 36/16 > 2$, so at least $\Phi(Q) - 2 > Q^2/8 - Q^2/16 = Q^2/16$ roots of unity of order $\le Q$ lie outside $S_0$. Summing over them yields
  $$\frac{Q^2}{16} \cdot \frac{M}{2Q} < \frac{(t + 1)^2}{2} \implies Q M < 16(t + 1)^2.$$
  Since $Q \ge 6$, $\frac{M}{2(t+1)} < Q + 1 \le \frac{7}{6} Q \implies Q > \frac{3M}{7(t+1)}$, giving $\frac{3M^2}{7(t+1)} < 16(t+1)^2 \implies M^2 < \frac{112}{3}(t+1)^3 < 38(t+1)^3 \implies M < 7(t+1)^{3/2} < 12(t+1)^{3/2}$.

- **Part 2 (Varying binomial §6 Item 2):** Here $S_0 \subseteq \{0\} \cup \{-a_j/b_j : b_j \neq 0, \beta_j > 0\}$ satisfies $|S_0 \setminus \{0\}| \le t + 1$ and $\max(0, |S_0| - 1) \le t + 1$. Theorem 2 gives
  $$\sum_{\xi \in \overline{K} \setminus S_0} \max\bigl(0,\, \operatorname{ord}_\xi(f) - (r - 1)\bigr) \le \binom{t + 1}{2}(t + 1) \le \frac{(t + 1)^3}{2}.$$
  If $Q < 4(t + 1)$, then $\frac{M}{2(t+1)} < 4(t+1) + 1 \implies M < 8(t+1)^2 + 2(t+1) \le 10(t+1)^2$. If $Q \ge 4(t+1) \ge 4$, then $Q^2/16 \ge (t+1)^2 \ge t + 1$, so at least $\Phi(Q) - (t+1) > Q^2/16$ roots of unity of order $\le Q$ lie outside $S_0$. Summing over them gives
  $$\frac{Q^2}{16} \cdot \frac{M}{2Q} < \frac{(t + 1)^3}{2} \implies Q M < 16(t + 1)^3.$$
  Since $Q \ge 4$, $\frac{M}{2(t+1)} < Q + 1 \le \frac{5}{4} Q \implies Q > \frac{2M}{5(t+1)}$, giving $\frac{2M^2}{5(t+1)} < 16(t+1)^3 \implies M^2 < 40(t+1)^4 \implies M < 7(t+1)^2 < 10(t+1)^2$. $\square$

### Proposition 5 (Failure of Real-Root Bounds over $\mathbb{C}$ at $t = 1$)
*For every odd integer $N \ge 1$, the varying-binomial expression $f_N(X) := (1 + i X)^N - (1 - i X)^N \in \mathbb{C}[X]$ has $t = 1$ (two terms), is nonzero, and has exactly $N$ distinct real roots $X_k = \tan(k\pi/N)$ ($k \in \{-\frac{N-1}{2}, \dots, \frac{N-1}{2}\}$).*

**Proof.**
For $x \in \mathbb{R}$, $|1 + ix| = |1 - ix| = \sqrt{1 + x^2} > 0$, and writing $x = \tan\theta$ with $\theta \in (-\pi/2, \pi/2)$ gives $(1 + ix)/(1 - ix) = e^{2i\theta}$. Thus $f_N(x) = 0 \iff e^{2iN\theta} = 1 \iff \theta = \frac{k\pi}{N}$ for $k \in \mathbb{Z}$ with $-\frac{N}{2} < k < \frac{N}{2}$. When $N$ is odd, there are exactly $N$ such integers $k \in \{-\frac{N-1}{2}, \dots, \frac{N-1}{2}\}$, giving $N$ distinct real roots $x_k = \tan(k\pi/N)$. Since $f_N(X) = 2i \sum_{j=0}^{(N-1)/2} (-1)^j \binom{N}{2j+1} X^{2j+1}$ has degree $N$, these are all of its roots. $\square$

---

## 5. Deterministic White-Box PIT and Complexity Classification for §6 Item 2

We now work over $\mathbb{Q}$ in the standard **binary-exponent bit-complexity model**: an input consists of $t + 1$ tuples $(c_j, a_j, b_j, \alpha_j, \beta_j)$ ($0 \le j \le t$) with $c_j, a_j, b_j \in \mathbb{Q}$ (numerators and denominators in binary) and $\alpha_j, \beta_j \in \mathbb{Z}_{\ge 0}$ (in binary), representing
$$f(X) = \sum_{j=0}^t c_j X^{\alpha_j}(a_j + b_j X)^{\beta_j}$$
with standard convention $(a_j + b_j X)^0 \equiv 1$. Let $B$ denote the total input bit-length (so $t + 1 \le B$, every rational input's numerator and denominator have magnitude $\le 2^B$, and $\log_2(\alpha_j + 2), \log_2(\beta_j + 2) \le B$).

### Canonical Normalization and Exact Pairwise Height Formula
Discard all terms $j \in \{0, \dots, t\}$ that are identically $0$ (i.e. $c_j = 0$, or $a_j = b_j = 0$ with $\beta_j > 0$), leaving $J \subseteq \{0, \dots, t\}$ of size $m := |J| \le t + 1$. Every surviving term $T_j(X) = c_j X^{\alpha_j}(a_j + b_j X)^{\beta_j}$ writes canonically as
$$T_j(X) = c_j \gamma_j^{e_j} u_j(X), \qquad u_j(X) = X^{A_j}(X - r_j)^{B_j},$$
according to four mutually exclusive cases:
1. $\beta_j = 0$: $\gamma_j = 1,\; e_j = 0,\; A_j = \alpha_j,\; B_j = 0,\; r_j = \bot$ ($u_j = X^{\alpha_j}$);
2. $\beta_j > 0,\; b_j = 0,\; a_j \neq 0$: $\gamma_j = a_j,\; e_j = \beta_j,\; A_j = \alpha_j,\; B_j = 0,\; r_j = \bot$ ($u_j = X^{\alpha_j}$);
3. $\beta_j > 0,\; a_j = 0,\; b_j \neq 0$: $\gamma_j = b_j,\; e_j = \beta_j,\; A_j = \alpha_j + \beta_j,\; B_j = 0,\; r_j = \bot$ ($u_j = X^{\alpha_j + \beta_j}$);
4. $\beta_j > 0,\; a_j \neq 0,\; b_j \neq 0$: $\gamma_j = b_j,\; e_j = \beta_j,\; A_j = \alpha_j,\; B_j = \beta_j,\; r_j = -a_j/b_j \in \mathbb{Q}^\times$.

Call an input **non-degenerate** if no surviving term falls in Cases 2 or 3 (i.e. $a_j b_j \neq 0$ whenever $\beta_j > 0$, so every powered factor $a_j + b_j X$ is a genuine binomial).

**Exact Pairwise Height Formula:** For any $i, j \in J$, write $u_i / u_j = P / Q$ in lowest terms (coprime $P, Q \in \mathbb{Q}[X]$), so $\operatorname{ht}(u_i / u_j) = \max(\deg P, \deg Q)$:
- **Same nonzero root or at least one $B = 0$** (i.e. $B_i = 0$ or $B_j = 0$ or $r_i = r_j$): cancelling $X^{\min(A_i, A_j)}(X - r)^{\min(B_i, B_j)}$ with $\Delta A := A_i - A_j$ and $\Delta B := B_i - B_j$ gives
  $$\operatorname{ht}(u_i / u_j) = \max(0, \Delta A) + \max(0, \Delta B) + \max(0, -\Delta A - \Delta B) = \max\bigl(|\Delta A|,\, |\Delta B|,\, |\Delta A + \Delta B|\bigr). \tag{4}$$
- **Distinct nonzero roots** ($B_i > 0, B_j > 0, r_i \neq r_j$): cancelling only $X^{\min(A_i, A_j)}$ leaves coprime $X^{\max(0, A_i - A_j)}(X - r_i)^{B_i}$ and $X^{\max(0, A_j - A_i)}(X - r_j)^{B_j}$, so
  $$\operatorname{ht}(u_i / u_j) = \max\bigl(B_i,\, B_j,\, A_i - A_j + B_i,\, A_j - A_i + B_j\bigr). \tag{5}$$

In **both** `(4)` and `(5)`:
- $|A_i - A_j| \le \operatorname{ht}(u_i / u_j)$ always (in `(5)`, $\max(A_i - A_j + B_i, A_j - A_i + B_j) > |A_i - A_j|$ since $B_i, B_j > 0$);
- if $B_i > 0$ and either $B_j = 0$ or $r_j \neq r_i$, then **$B_i \le \operatorname{ht}(u_i / u_j)$**;
- $\operatorname{ht}(u_i / u_j)$ is computable in $\operatorname{poly}(B)$ bit operations (specifically $O(B^2)$ with schoolbook integer multiplication or $\tilde{O}(B)$ with fast integer multiplication for testing $r_i = r_j$ via $a_i b_j = a_j b_i$, plus $O(B)$ integer additions and comparisons).

### Theorem 6 (Deterministic Polynomial-Time Height-Gap Component Reduction)
*Let $f(X) = \sum_{j \in J} c_j \gamma_j^{e_j} u_j(X)$ have $m = |J| \ge 2$ surviving terms, let $R := |\{r_j : j \in J,\; B_j > 0\}| \le m$, and set*
$$H_{\max} := (m - 2)^2 R \le (m - 2)^2 m.$$
*Define the undirected graph $G(J) := \bigl(J,\; \{\{i, j\} : \operatorname{ht}(u_i / u_j) \le H_{\max}\}\bigr)$ and let $C_1, \dots, C_q$ be its connected components. Then:*
1. **$f(X) \equiv 0 \iff f_{C_\ell}(X) := \sum_{j \in C_\ell} T_j(X) \equiv 0$ for every $\ell \in \{1, \dots, q\}$.**
2. *For each component $C = C_\ell$ of size $m_C := |C|$, let $D_C := (m_C - 1) H_{\max} = O(t^4)$ and $A_{\min} := \min_{j \in C} A_j$. Factoring out $g_C(X)$ leaves polynomials $\tilde{u}_j(X) := u_j(X)/g_C(X) \in \mathbb{Q}[X]$ of degree $\le 2 D_C$, classified into three types:*
   - **Type 0** *(all $j \in C$ have $B_j = 0$)*: $g_C(X) = X^{A_{\min}}$, $\tilde{u}_j(X) = X^{A_j - A_{\min}}$ with $0 \le A_j - A_{\min} \le D_C$.
   - **Type 1** *(all $j \in C$ have $B_j > 0$ and the same nonzero root $r$)*: letting $B_{\min} := \min_{j \in C} B_j$, $g_C(X) = X^{A_{\min}}(X - r)^{B_{\min}}$ and $\tilde{u}_j(X) = X^{A_j - A_{\min}}(X - r)^{B_j - B_{\min}}$ with $0 \le A_j - A_{\min}, B_j - B_{\min} \le D_C$. Moreover, every $j \in C$ comes from Case 4, so $\gamma_j^{e_j} = \gamma_j^{B_j - B_{\min}} \cdot \gamma_j^{B_{\min}}$, where $B_j - B_{\min} \le D_C$ is polynomial and all terms in $C$ share the **single** exponent $B_{\min}$.
   - **Type 2** *(at least two distinct nonzero roots, or both $B_j > 0$ and $B_k = 0$ terms)*: $g_C(X) = X^{A_{\min}}$ and every $j \in C$ satisfies $0 \le A_j - A_{\min} \le D_C$ and **$0 \le B_j \le D_C$**. In particular, every Case-4 term $j \in C$ has polynomial exponent $e_j = B_j \le D_C$.
3. *Expanding $\tilde{u}_j(X) = \sum_{d=0}^{2 D_C} u_{j, d} X^d$ in deterministic $\operatorname{poly}(t, B)$ time reduces $f_C(X) \equiv 0$ to the $2 D_C + 1$ rational power-sum zero tests*
   $$\sum_{j \in C} E_{j, d}\, \gamma_j^{\tilde{e}_j} = 0 \qquad (d = 0, 1, \dots, 2 D_C), \tag{6}$$
   *where every $E_{j, d} \in \mathbb{Q}$ has bit-size $O(D_C B) = \operatorname{poly}(t, B)$, and in Type 1 (resp. non-degenerate Type 2) we have $\tilde{e}_j = B_{\min}$ shared across $C$ (resp. $\tilde{e}_j = 0$, i.e. $\gamma_j^{e_j}$ is already folded into $E_{j, d}$).*

**Proof.**
1. ($\Leftarrow$) Immediate from $f = \sum_{\ell=1}^q f_{C_\ell}$. ($\Rightarrow$) If $\sum_{j \in J} T_j \equiv 0$, repeatedly extract a minimal nonempty vanishing subsum $I \subseteq J$ and delete $I$, partitioning $J = I_1 \sqcup \dots \sqcup I_s$ into disjoint minimal vanishing subsums. For each $I_k$, its terms are $S_0$-units with $S_0 = \{0\} \cup \{r_j : j \in J, B_j > 0\}$ ($|S_0| - 1 = R$), and $|I_k| \le m$. Since $c_j \gamma_j^{e_j} \in \mathbb{Q}^\times$ are nonzero constants, $\operatorname{ht}(T_i / T_j) = \operatorname{ht}(u_i / u_j)$. By Theorem 1, every pair $i, j \in I_k$ satisfies $\operatorname{ht}(u_i/u_j) \le (|I_k| - 2)^2 R \le H_{\max}$, so $I_k$ is a clique in $G(J)$ and lies wholly inside one connected component $C_\ell$. Hence each $f_{C_\ell}$ is a sum of vanishing subsums $I_k$, so $f_{C_\ell} \equiv 0$.

2. Let $T_C$ be a spanning tree of $C$ (having $m_C - 1$ edges, each of height $\le H_{\max}$). Since $|A_u - A_v| \le \operatorname{ht}(u_u/u_v) \le H_{\max}$ on every edge of $T_C$, the path from any $j \in C$ to an index achieving $A_{\min}$ has $\le m_C - 1$ edges, giving $0 \le A_j - A_{\min} \le (m_C - 1)H_{\max} = D_C$.
   - In Type 0, $B_j = 0$ for all $j \in C$, so $\tilde{u}_j = X^{A_j - A_{\min}}$ has degree $\le D_C$.
   - In Type 1, every edge in $T_C$ satisfies $|B_u - B_v| \le \operatorname{ht}(u_u/u_v) \le H_{\max}$ by `(4)`, so $0 \le B_j - B_{\min} \le D_C$ and $\deg \tilde{u}_j \le 2 D_C$. Every $j \in C$ has $B_j > 0$, hence came from Case 4 ($e_j = B_j$), giving $\gamma_j^{e_j} = \gamma_j^{B_j - B_{\min}} \gamma_j^{B_{\min}}$.
   - In Type 2, let $j \in C$ have $B_j > 0$ (with nonzero root $r_j$). By definition of Type 2, there exists $k \in C$ not satisfying ($B_k > 0$ and $r_k = r_j$). Along the unique simple path $v_0 = j, v_1, \dots, v_s = k$ in $T_C$ ($1 \le s \le m_C - 1$), let $\{v_{i-1}, v_i\}$ ($1 \le i \le s$) be the first edge whose endpoint $v_i$ does not satisfy ($B_{v_i} > 0$ and $r_{v_i} = r_j$). Then $v_0, \dots, v_{i-1}$ all have $B > 0$ and root $r_j$, so $|B_{v_{a-1}} - B_{v_a}| \le H_{\max}$ for $1 \le a \le i - 1$, while on $\{v_{i-1}, v_i\}$ our exact height formulas `(4)`–`(5)` give $B_{v_{i-1}} \le \operatorname{ht}(u_{v_{i-1}}/u_{v_i}) \le H_{\max}$. Summing gives $B_j \le B_{v_{i-1}} + (i - 1)H_{\max} \le i H_{\max} \le (m_C - 1)H_{\max} = D_C$.

3. Each $\tilde{u}_j(X) = X^{\tilde{A}_j}(X - r_j)^{\tilde{B}_j}$ has $\tilde{A}_j, \tilde{B}_j \le D_C = O(t^4)$. If $\tilde{B}_j = 0$, then $u_{j, d} = 1$ for $d = \tilde{A}_j$ and $0$ otherwise; if $\tilde{B}_j > 0$, by the binomial theorem $u_{j, d} = \binom{\tilde{B}_j}{d - \tilde{A}_j}(-r_j)^{\tilde{B}_j - (d - \tilde{A}_j)}$ for $\tilde{A}_j \le d \le \tilde{A}_j + \tilde{B}_j$ and $0$ otherwise, so every $u_{j, d}$ has numerator and denominator of bit-size $O(D_C B)$. Folding $c_j$ (and in Type 1, $\gamma_j^{\tilde{B}_j}$, or in Type 2 for Case-4 terms, $\gamma_j^{B_j}$, both with exponent $\le D_C$) into $E_{j, d}$ keeps the bit-size $O(D_C B) = \operatorname{poly}(t, B)$. Since $g_C(X) \not\equiv 0$, $f_C(X) \equiv 0 \iff \sum_{j \in C} c_j \gamma_j^{e_j} \tilde{u}_j(X) \equiv 0$, which is equivalent to `(6)` for all $0 \le d \le 2 D_C$. $\square$

### Lemma 4 (Single-Base Rational Power-Sum Gap Lemma)
*Let $\gamma = p / q \in \mathbb{Q}$ in lowest terms ($\gcd(p, q) = 1$, $p > q \ge 1$, so $p \ge 2$). Let $E_1, \dots, E_k \in \mathbb{Q}^\times$ ($k \ge 2$) written in lowest terms $E_j = N_j / D_j$ ($D_j \ge 1$) with $\max_j \max(|N_j|, D_j) \le 2^L$ ($L \in \mathbb{Z}_{\ge 0}$), and let $0 \le e_1 < e_2 < \dots < e_k$ be integers such that $\sum_{j=1}^k E_j \gamma^{e_j} = 0$. If $r \in \{1, \dots, k - 1\}$ satisfies*
$$e_{r+1} - e_r > k L + \lceil \log_2 r \rceil,$$
*then $\sum_{j=1}^r E_j \gamma^{e_j} = 0$ (and hence also $\sum_{j=r+1}^k E_j \gamma^{e_j} = 0$).*

**Proof.**
Dividing by $\gamma^{e_1}$ preserves the gaps $e_{r+1} - e_r$ and reduces to $e_1 = 0$. Let $D_{\mathrm{low}} := \prod_{j=1}^r D_j \le 2^{r L}$ and $D_{\mathrm{high}} := \prod_{j=r+1}^k D_j \le 2^{(k-r)L}$. Multiplying $\sum_{j=1}^k \frac{N_j}{D_j}\frac{p^{e_j}}{q^{e_j}} = 0$ by $D_{\mathrm{low}} D_{\mathrm{high}} q^{e_k}$ gives
$$D_{\mathrm{high}} q^{e_k - e_r} M_r + p^{e_{r+1}} M_{\mathrm{high}} = 0,$$
where
$$M_r := \sum_{j=1}^r N_j \frac{D_{\mathrm{low}}}{D_j} p^{e_j} q^{e_r - e_j} \in \mathbb{Z}, \qquad M_{\mathrm{high}} := D_{\mathrm{low}} \sum_{j=r+1}^k N_j \frac{D_{\mathrm{high}}}{D_j} p^{e_j - e_{r+1}} q^{e_k - e_j} \in \mathbb{Z}.$$
Hence $p^{e_{r+1}} \mid D_{\mathrm{high}} q^{e_k - e_r} M_r$. Because $\gcd(p, q) = 1$, we have $\gcd(p^{e_{r+1}}, q^{e_k - e_r}) = 1$, so $p^{e_{r+1}} \mid D_{\mathrm{high}} M_r$.

Suppose for contradiction that $\sum_{j=1}^r E_j \gamma^{e_j} \neq 0$, i.e. $M_r \neq 0$, so $D_{\mathrm{high}} M_r$ is a nonzero integer divisible by $p^{e_{r+1}}$, whence $p^{e_{r+1}} \le D_{\mathrm{high}} |M_r|$. Since $p > q \ge 1$, every term in $M_r$ satisfies $p^{e_j} q^{e_r - e_j} \le p^{e_r}$, and $|N_j|(D_{\mathrm{low}}/D_j) \le 2^L \cdot 2^{(r-1)L} = 2^{r L}$, so $|M_r| \le r \cdot 2^{r L} p^{e_r}$. Thus
$$p^{e_{r+1}} \le D_{\mathrm{high}} |M_r| \le 2^{(k-r)L} \cdot r \cdot 2^{r L} p^{e_r} = r \cdot 2^{k L} p^{e_r}.$$
Dividing by $p^{e_r} > 0$ gives $p^{e_{r+1} - e_r} \le r \cdot 2^{k L}$. Yet $p \ge 2$ and $e_{r+1} - e_r \ge k L + \lceil \log_2 r \rceil + 1$ imply $p^{e_{r+1} - e_r} \ge 2^{kL + \lceil \log_2 r \rceil + 1} \ge 2 r \cdot 2^{kL} > r \cdot 2^{kL}$, a contradiction. $\square$

### Theorem 7 (Deterministic $\mathsf{P}$ White-Box PIT for Structured Varying Binomials)
*In the binary-exponent bit-complexity model over $\mathbb{Q}$, white-box PIT for $f(X) = \sum_{j=0}^t c_j X^{\alpha_j}(a_j + b_j X)^{\beta_j}$ is decidable in **deterministic polynomial time** $\operatorname{poly}(t, B)$ for each of the following classes:*
- **(a) Monic / unit-base varying binomials *(prior art: already settled in strictly greater generality over number fields by `CGKPS13/21` Theorem 3.7; recovered here uniformly via Theorem 6)*:** *every surviving term has $|\gamma_j| = 1$ (in particular, all monic varying binomials $\sum_{j=0}^t c_j X^{\alpha_j}(X - r_j)^{\beta_j}$ with arbitrary $r_j \in \mathbb{Q}$).*
- **(b) Single-base / fixed-base varying binomials *(prior art: implied by `CGKPS13/21` Theorems 3.5 & 3.7 + Lenstra 1999; proved self-containedly over $\mathbb{Q}$ here without factoring via Lemma 4)*:** *there exists $\gamma \in \mathbb{Q}^\times$ such that every surviving term has $|\gamma_j| \in \{1, |\gamma|\}$ (subsuming Koiran's `(1)` for all $a, b \in \mathbb{Q}$ and extending `KaKoi05` to varying roots $r_j$).*
- **(c) Non-degenerate varying binomials with $\le 2$ distinct scaling magnitudes per single-root component *(novel refinement over `CGKPS13/21` Theorem 3.7)*:** *every surviving term with $\beta_j > 0$ satisfies $a_j b_j \neq 0$, and every Type-1 component $C$ of $G(J)$ has $|\{|b_j| : j \in C\}| \le 2$ (in particular, all non-degenerate multi-root/mixed Type-2 components are decided unconditionally in $\mathsf{P}$ even with arbitrarily many distinct non-monic scaling factors $b_j$, and all non-degenerate expressions with $\le 2$ distinct values of $|b_j|$).*

**Proof.**
If $m \le 1$, decide immediately ($m = 0 \iff f \equiv 0$). Otherwise run Theorem 6 to obtain $O(t^5)$ queries of the form `(6)` of bit-size $L_0 = O(t^4 B)$:
- **Class (a):** Every $\gamma_j = \pm 1$, so $\gamma_j^{\tilde{e}_j} = (\gamma_j)^{\tilde{e}_j \bmod 2} \in \{\pm 1\}$; evaluate each `(6)` directly in exact rational arithmetic.
- **Class (b):** In each query `(6)` (from component $C$ of size $m_C \le t + 1$), if $|\gamma| = 1$ we are in Class (a). Otherwise $|\gamma| \neq 1$. Absorb $(\operatorname{sgn}(\gamma_j))^{\tilde{e}_j \bmod 2}$ into $E_{j, d}$, set the exponent of any term with $|\gamma_j| = 1$ to $0$, and if $|\gamma| < 1$ multiply through by $|\gamma|^{-\tilde{e}_{\max}}$ (replacing $|\gamma|$ by $|\gamma|^{-1} > 1$ and $\tilde{e}_j$ by $\tilde{e}_{\max} - \tilde{e}_j$). Merge equal exponents and drop zero terms, leaving $\sum_{i=1}^k \tilde{E}_i \rho^{e_i} = 0$ with $\rho = p/q > 1$ and $0 \le e_1 < \dots < e_k$. If $k = 0$ the query vanishes; if $k = 1$ it does not vanish. For $k \ge 2$, each $\tilde{E}_i$ is a sum of at most $m_C$ rationals of numerator/denominator $\le 2^{L_0}$, so its reduced numerator and denominator are bounded by $m_C \cdot 2^{m_C L_0} \le 2^{L'}$ where $L' := m_C L_0 + \lceil \log_2 m_C \rceil = \operatorname{poly}(t, B)$. Set $G := k L' + \lceil \log_2 k \rceil$, and split $\{1, \dots, k\}$ into maximal contiguous clusters separated by gaps $e_{r+1} - e_r > G$. By induction on the number of gaps using Lemma 4 (since $G \ge k' L' + \lceil \log_2 k' \rceil$ for every suffix of length $k' \le k$), the full sum vanishes iff **every cluster vanishes independently**. Each cluster has span $e_{\max} - e_{\min} \le (k - 1)G = O(k^2 L') = \operatorname{poly}(t, B)$, so factoring out $\rho^{e_{\min}}$ and evaluating each cluster in exact rational arithmetic runs in deterministic $\operatorname{poly}(t, B)$ time.
- **Class (c):** Because the input is non-degenerate, Type-0 components have $e_j = 0$ and Type-2 components have $\tilde{e}_j = 0$ (all $e_j = B_j \le D_C$ are already folded into $E_{j, d}$), so both are decided directly by exact summation. In any Type-1 component $C$, all terms share $N := B_{\min} \ge 1$; absorbing $(\operatorname{sgn}(b_j))^{N \bmod 2}$ into $E_{j, d}$ and grouping by $|b_j|$ (dropping zero coefficients) leaves at most two nonzero terms. If $0$ terms remain the query vanishes; if $1$ term remains ($E_1 \rho_1^N$ with $E_1 \neq 0, \rho_1 > 0$) it does not vanish. If $2$ nonzero terms remain, $E_1 \rho_1^N + E_2 \rho_2^N = 0$ ($\rho_1, \rho_2 > 0$, $\rho_1 \neq \rho_2$): swap so $\rho := \rho_1/\rho_2 = p/q > 1$ in lowest terms ($p > q \ge 1, p \ge 2$), and write $R := -E_2/E_1 = u/v$ in lowest terms ($v \ge 1$). Then $E_1 \rho_1^N + E_2 \rho_2^N = 0 \iff u > 0$ and $p^N v = u q^N$. Since $\gcd(p, q) = 1$, $p^N v = u q^N \implies p^N \mid u \implies 2^N \le p^N \le u \implies N \le \lfloor \log_2 u \rfloor$. If $u \le 0$ or $N > \lfloor \log_2 u \rfloor$, return `NONZERO`; otherwise verify $p^N v = u q^N$ directly in exact integer arithmetic in $\operatorname{poly}(t, B)$ time. $\square$

### Theorem 8 (Exact $\mathsf{P}$-Turing Equivalence for General Varying Scaling Factors)
*Define two rational power-sum zero-testing problems (all rationals and exponents given in binary):*
- $\mathsf{PowSumZero}$: *given $E_1, \dots, E_m \in \mathbb{Q}$, $\gamma_1, \dots, \gamma_m \in \mathbb{Q}^\times$, and a single $N \in \mathbb{Z}_{\ge 0}$, decide whether $\sum_{j=1}^m E_j \gamma_j^N = 0$.*
- $\mathsf{MultiPowSumZero}$: *given $E_1, \dots, E_m \in \mathbb{Q}$, $\gamma_1, \dots, \gamma_m \in \mathbb{Q}^\times$, and $N_1, \dots, N_m \in \mathbb{Z}_{\ge 0}$, decide whether $\sum_{j=1}^m E_j \gamma_j^{N_j} = 0$.*

*Then in the binary-exponent bit-complexity model over $\mathbb{Q}$:*
1. *White-box PIT for non-degenerate varying binomials ($a_j b_j \neq 0$ whenever $\beta_j > 0$) is **$\mathsf{P}$-Turing-equivalent to shared-exponent $\mathsf{PowSumZero}$** (refining `CGKPS13/21` Theorem 3.7's multi-exponent oracle on non-degenerate inputs and establishing the matching lower reduction).*
2. *White-box PIT for unrestricted varying binomials is **$\mathsf{P}$-Turing-equivalent to $\mathsf{MultiPowSumZero}$** (the upper reduction is already implied in greater generality by `CGKPS13/21` Theorem 3.7; the matching $\mathsf{P}$-many-one lower reduction is proved below).*
3. *Both problems belong to $\mathsf{EqSLP} \subseteq \mathsf{coRP} \cap \mathsf{CH}$.*

**Proof.**
- **Upper reductions ($\le_T^{\mathsf{P}}$):** Directly by Theorem 6, white-box PIT reduces in deterministic $\operatorname{poly}(t, B)$ time to $O(t^5)$ queries of the form `(6)` of polynomial bit-size. For non-degenerate inputs, Type-0 and Type-2 queries have $\tilde{e}_j = 0$ (decided directly without the oracle), and Type-1 queries share the single binary exponent $B_{\min}$, so every oracle query is an instance of $\mathsf{PowSumZero}$. For unrestricted inputs, every query `(6)` is an instance of $\mathsf{MultiPowSumZero}$.
- **Lower reductions ($\ge_m^{\mathsf{P}}$):**
  - Given an instance $(E_j, \gamma_j, N)$ of $\mathsf{PowSumZero}$ ($\gamma_j \in \mathbb{Q}^\times$), form the non-degenerate varying binomial $f(X) := \sum_{j=1}^m E_j X^0 (\gamma_j + \gamma_j X)^N = \left(\sum_{j=1}^m E_j \gamma_j^N\right)(1 + X)^N$. Every factor has $a_j = b_j = \gamma_j \neq 0$, and $f \equiv 0 \iff \sum_{j=1}^m E_j \gamma_j^N = 0$.
  - Given an instance $(E_j, \gamma_j, N_j)$ of $\mathsf{MultiPowSumZero}$, form the unrestricted varying binomial $f(X) := \sum_{j=1}^m E_j X^0 (\gamma_j + 0 \cdot X)^{N_j} = \sum_{j=1}^m E_j \gamma_j^{N_j}$, which satisfies $f \equiv 0 \iff \sum_{j=1}^m E_j \gamma_j^{N_j} = 0$.
- **$\mathsf{EqSLP} \subseteq \mathsf{coRP} \cap \mathsf{CH}$ containment:** Write $E_j = u_j / v_j$ and $\gamma_j = p_j / q_j$ in lowest terms, and let $V := \prod_{j=1}^m v_j$. Clearing denominators multiplies $\sum_{j=1}^m E_j \gamma_j^{N_j}$ by $V \prod_{j=1}^m q_j^{N_j} \neq 0$, yielding the integer expression
  $$\sum_{j=1}^m \left(u_j \frac{V}{v_j}\right) p_j^{N_j} \prod_{i \neq j} q_i^{N_i},$$
  which is computed by a division-free integer straight-line program of length $O(m^2 + m \log(N_{\max} + 2) + B)$ using repeated squaring for each $p_j^{N_j}$ and $q_j^{N_j}$. Testing whether this integer SLP outputs $0$ is an instance of $\mathsf{EqSLP} \subseteq \mathsf{coRP} \cap \mathsf{CH}$ (Schönhage 1979; Allender–Bürgisser–Kjeldgaard-Pedersen–Miltersen 2009). $\square$

---

## 6. Verification & Scope Notes

- **Executable zero-floating-point verification:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/koiran-0907.5575-varying-binomial-pit/verify.py) independently checks (with strict `ast`-enforced zero floating-point arithmetic, `int` and `fractions.Fraction` only):
  1. Exact Wronskian valuations (Lemma 2), quadratic pairwise height bounds including rank-deficient ($r < m - 1$) minimal vanishing $S$-unit sums (Theorem 1), and high-multiplicity bounds (Theorem 2);
  2. Tight small-$t$ Kaltofen checks, exact integer verification of $8\Phi(Q) > Q^2$ for $1 \le Q \le 500$ (Theorem 4), and exact rational Sturm-sequence verification that $(1 + iX)^N - (1 - iX)^N$ has $N$ distinct real roots for odd $N \le 15$ (Proposition 5);
  3. Full implementation of the deterministic white-box PIT algorithm (Theorems 6–7) tested on $10^{100}$-scale binary exponents (monic, fixed-base including $\gamma = (2^{50}+1)/2^{50}$, degenerate $a_j = 0$ / $b_j = 0$, two-base Type 1) and cross-checked 100% against brute-force polynomial expansion on 120 randomized instances, plus exact reduction checks for Theorem 8.
- **Honest scope & novelty summary:**
  - **Novel unconditional settlements:** Kaltofen's $(X^n-1)/(X-1)$ question (`Theorem 3`, Acknowledgments L667), unconditional characteristic-$0$/$\mathbb{C}$ lower bounds for $P_M(X) = \prod_{i=1}^M(X^i-1)$ and all its multiples (`Theorem 4`, closing §6 Item 1 L643–644 and §6 Item 2 lower bounds, together with `Proposition 5` breaking `KPT12/15`'s real-root bound at $t=1$ over $\mathbb{C}$), and the non-monic white-box PIT refinements over `CGKPS13/21` Theorem 3.7 (`Theorems 6, 7(c), 8`: unconditional deterministic $\mathsf{P}$ for all non-degenerate Type-2 components with arbitrary distinct scaling factors $b_j$ and all non-degenerate inputs with $\le 2$ distinct $|b_j|$ per Type-1 component, plus exact $\mathsf{P}$-Turing equivalences to shared-exponent $\mathsf{PowSumZero}$ for non-degenerate inputs and $\mathsf{MultiPowSumZero}$ for unrestricted inputs).
  - **Recovered prior art (not claimed as new):** Monic/unit-base white-box PIT (`Theorem 7(a)`) and the unrestricted $\mathsf{MultiPowSumZero}$ upper reduction (`Theorem 8(2)`) are already settled in greater generality by `CGKPS13/21` (`arXiv:1311.5694v2` / *J. Symb. Comput.* **104**, 2021, Theorem 3.7); single-base PIT (`Theorem 7(b)`) follows from `CGKPS13/21` Theorems 3.5 & 3.7 + Lenstra (1999) (with Lemma 4 providing an elementary self-contained rational proof).
  - **Remaining open barrier:** For general non-monic varying scaling factors $b_j$ with $\ge 3$ distinct bases per single-root component in the binary bit-complexity model, placing $\mathsf{PowSumZero}$ or $\mathsf{MultiPowSumZero}$ in deterministic $\mathsf{P}$ remains an open problem inside $\mathsf{EqSLP} \subseteq \mathsf{coRP} \cap \mathsf{CH}$.
