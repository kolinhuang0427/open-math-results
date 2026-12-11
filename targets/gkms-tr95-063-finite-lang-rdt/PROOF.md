# Resolution of Open Problem 1 of Grigoriev–Karpinski–Meyer auf der Heide–Smolensky (`ECCC TR95-063` §9 / *Comput. Complex.* 6(4), 1996/1997): Randomized Algebraic Decision Trees for Finite Languages

## 1. Primary Source Statement and Complete Summary of Results

### 1.1 Exact Problem Statement

In Dima Grigoriev, Marek Karpinski, Friedhelm Meyer auf der Heide, and Roman Smolensky, *"A Lower Bound for Randomized Algebraic Decision Trees"*, `ECCC TR95-063` (19 December 1995), §9 ("Conclusion and Open Problems"), p. 12 — repeated verbatim (with the cross-reference updated from Theorem 2 to Lemma 7) in the journal version, *Computational Complexity* **6**(4):357–375 (1996/1997), §9, p. 373 — the authors state:

> *"We have proven that the known counting lower bounds for DTs carry over to RDTs for sets being finite unions of hyperplanes and intersections of halfspaces. Two important questions remain open:*
> - *Does our lower bound for RDTs hold also for sets of other structure, e. g. finite languages?*
>   *Using the method of Example 2 in Bürgisser, Karpinski & Lickteig (1993) on polynomial zero-tests we can construct a finite set of $n!$ points (permutations) in $\mathbb{R}^n$, for which an RDT with degree $n$ (cf. also the restriction on $M$ in Lemma 7) needs a constant time. For Randomized Computation Trees (RCTs) the above algorithm needs depth $O(n)$ and Ben-Or's (Ben-Or (1983)) lower bound $\Omega(n \log n)$ holds for deterministic CTs. Our lower bound does not give nontrivial bounds for RDTs of degree $m$ for this problem."*

*(The second open problem in §9 — extending the lower bound for arrangements and polyhedra to randomized computation trees `RCT`s — was resolved by Grigoriev–Karpinski (`TR96-058` / STOC 1997) and Grigoriev (STOC 1998 / *Discrete Comput. Geom.* 1999). In STOC 1998, p. 2, Grigoriev explicitly reiterated that a `d-RDT` lower bound for the permutation/set-equality problem remained open.)*

### 1.2 Formal Model (`TR95-063` §2; `GKMS97` §2)

- A **deterministic degree-$d$ algebraic decision tree (`d-DT`)** over $\mathbb{R}^n$ is a rooted ternary tree whose internal nodes are labeled by real polynomials $f \in \mathbb{R}[X_1, \dots, X_n]$ of total degree at most $d$ with three outgoing edges labeled $< 0$, $= 0$, $> 0$, and whose leaves are labeled `accept` or `reject`. Its **depth** is the maximum number of internal nodes on a root-to-leaf path.
- A **randomized degree-$d$ algebraic decision tree (`d-RDT`)** over $\mathbb{R}^n$ recognizing a language $S \subseteq \mathbb{R}^n$ with two-sided error $\gamma \in (0, 1/2)$ is a finite probability distribution $\{(T_\alpha, p_\alpha)\}_{\alpha \in \mathcal{A}}$ over `d-DT`s (in `GKMS97` §2, a finite collection $\{T_\alpha\}$ with equal weights; all our upper bounds use equal weights and all our lower bounds hold for arbitrary finite probability distributions) such that for every $x \in \mathbb{R}^n$,
  $$\Pr_{\alpha}\big[T_\alpha(x) = \mathbf{1}_S(x)\big] \ge 1 - \gamma.$$
  Its **depth** is $t := \max_{\alpha \in \mathcal{A}} \mathrm{depth}(T_\alpha)$.
- A **randomized algebraic computation tree (`RCT`)** is defined identically over deterministic algebraic computation trees (`CT`s), where each internal node performs either a single arithmetic operation ($+, -, \times, /$) on inputs/constants/previously computed values or a ternary sign test on a previously computed value.

### 1.3 Complete Resolution (Overview of Theorems 1–5)

We give a complete, sharp resolution of every facet of `TR95-063` §9 Bullet 1:

1. **Refutation of the naive component-counting bound — even for linear `1-RDT`s and `RCT`s (Theorem 1):**
   The deterministic component-counting bound $\Omega(\log M / \log(2d) - n)$ (Ben-Or 1983; Dobkin–Lipton 1978 for $d=1$) **does not** carry over to `d-RDT`s for arbitrary finite sets $S \subset \mathbb{R}^n$ of size $M$ — not even at degree $d = 1$ (randomized linear decision trees) and not even when **no** nonzero degree-$\le d$ polynomial vanishes on $S$. Specifically, for every $n \ge 1$ and integer $K \ge 2$, the integer grid $G_{n, K} = \{1, \dots, K\}^n$ has size $M = K^n$ (requiring deterministic `1-DT` / `d-DT` / `CT` depth $\Theta(n \log K)$ for $K \gg d$, and having no nonzero vanishing polynomial of degree $< K$), yet admits a **one-sided-error `1-RDT` (and `RCT`) of depth $O(n + \log K)$**. At $K = 2^n$ ($M = 2^{n^2}$), this gives a full $\Theta(n)$-factor randomized speedup ($\Theta(n^2)$ deterministic vs. $O(n)$ randomized linear depth). Moreover, $G_{n, d} = \{1, \dots, d\}^n$ ($M = d^n$) admits a depth-$1$ `d-RDT`.

2. **Exact universal lower bound for every finite set (Theorem 2):**
   Every finite set $S \subset \mathbb{R}^n$ of cardinality $M \ge 1$ recognized by a `d-RDT` ($d \ge 1$) of depth $t$ with error $\gamma \in (0, 1/2)$ satisfies
   $$t \;\ge\; \frac{1}{3}\!\left( \frac{\log_2 M}{n} - \log_2(d q) - \log_2\!\big(\log_2(2 d q) + 1\big) - 19 \right), \qquad q := 2\left\lceil \frac{\ln 4}{(1 - 2\gamma)^2} \right\rceil + 1.$$
   This universal bound is **tight up to a constant factor** against Theorem 1 ($G_{n, K}$ with $K \ge 2^n$ has depth $\Theta(\log K) = \Theta((\log M)/n)$), and immediately yields a **nontrivial lower bound for $\mathrm{PERM}(a)$ for every $n$-tuple of distinct reals $a = (a_1, \dots, a_n)$ and every $d = o(n / \log n)$**:
   $$t = \Omega\!\left(\log\!\left(\frac{n}{d \log(2d)}\right)\right)$$
   (in particular $t = \Omega(\log n)$ for every fixed $d$ and every $d = n^{1-\varepsilon}$), ruling out constant-depth zero-tests whenever $d \le n / (C \log n)$.

3. **Full Ben-Or-strength lower bound under hypersurface-avoiding / general position (Theorem 3):**
   For every finite $S \subset \mathbb{R}^n$ of size $M$, letting $\mu_d(S) := \max \{ |S \cap V(f)| : f \in \mathbb{R}[X_1, \dots, X_n] \setminus \{0\}, \; \deg f \le d \}$, every `d-RDT` of depth $t$ with error $\gamma \in (0, 1/2)$ satisfies
   $$t \;\ge\; \log_3\!\left(1 + \frac{2(1 - 2\gamma) M}{\mu_d(S)}\right).$$
   For every finite set in degree-$d$ general position — and explicitly for the integer point set $S_{\exp} = \{(2^k, 2^{k(d+1)}, \dots, 2^{k(d+1)^{n-1}}) : 1 \le k \le M\} \subset \mathbb{Z}^n$ — we have $\mu_d(S) \le \binom{n+d}{d} - 1$, yielding the exact lower bound $t \ge \log_3\!\left(1 + \frac{2(1 - 2\gamma) M}{\binom{n+d}{d} - 1}\right) > \frac{1}{\log_2 3}\!\left(\log_2 M - d \log_2\!\left(\frac{e(n+d)}{d}\right) + \log_2\big(2(1-2\gamma)\big)\right)$, so $t = \Omega\!\big(\log_2 M - d \log_2\!\left(\frac{e(n+d)}{d}\right) - O_\gamma(1)\big)$ whenever positive (recovering Ben-Or's $\Omega(\log M)$ bound once $\log_2 M$ exceeds $d \log_2(e(n+d)/d)$ by a constant factor).

4. **$(d+1)$-party NOF communication simulation for `d-RDT`s (Theorem 4):**
   Whenever $g_S(a^{(1)}, \dots, a^{(d+1)}) = \mathbf{1}[a^{(1)} + \dots + a^{(d+1)} \in S]$ is an additive embedding on finite integer sets $A_1, \dots, A_{d+1} \subset ([-U_0, U_0] \cap \mathbb{Z})^n$ ($U_0 \ge 1$), any `d-RDT` for $S$ of depth $t$ and constant error $\gamma \in (0, 1/2)$ yields a public-coin $(d+1)$-party Number-On-Forehead (NOF) protocol for $g_S$ with error $\le 1/3$ and communication
   $$\mathrm{R}^{\mathrm{NOF}}_{d+1, \, 1/3}(g_S) \;=\; O\!\big( t \cdot d \cdot \log L \cdot \log(d L t) \big), \qquad \log_2 L = O\!\big(d \log(n + d) + \log\log((d+1) U_0 + 2)\big).$$

5. **Polynomial and superlinear lower bounds for $\mathrm{PERM}(1, \dots, n)$, integer grids, and structured low-bit finite sets (Theorem 5):**
   - **(5a) `TR95-063` §9's permutation set $P_n = \mathrm{PERM}(1, \dots, n)$:** Via an explicit, duplicate-free $\mathrm{AND}_{d+1}$ permutation gadget of block size $2^{d+1}$ (Lemma 6.1), we embed $(d+1)$-party NOF Set Disjointness $\mathrm{DISJ}_{m, d+1}$ ($m = \lfloor n / 2^{d+1} \rfloor$) directly into $P_n$ (with every generated vector lying inside $\{1, \dots, n\}^n$). Consequently, every `d-RDT` recognizing $P_n$ with constant error $\gamma \in (0, 1/2)$ has depth:
     - $t = \Omega(n / \log^2 n)$ for $d = 1$ (via Kalyanasundaram–Schnitger 1992 / Razborov 1992);
     - $t = \Omega\!\left(\frac{\sqrt{n}}{2^{3d/2} \cdot d^4 \cdot \log^2 n}\right)$ for every $d \ge 1$ with $2^{d+1} \le n$ (via Sherstov 2013/2014; simplified in Rao–Yehudayoff 2015), giving $t = \Omega(\sqrt{n}/\log^2 n)$ for every fixed $d \ge 2$ and $t = n^{\Omega(1)}$ up to $d = c \log_2 n$ ($c < 1/3$).
   - **(5b) Sharp degree threshold on integer grids:** While $G_{n, d} = \{1, \dots, d\}^n$ (and equivalently its translate $G_{n, d} - \mathbf{1} = \{0, \dots, d-1\}^n$, by translation invariance of `d-RDT` depth) has a depth-$1$ `d-RDT`, the grid $G_{n, d+1} = \{1, \dots, d+1\}^n$ (equivalently $G_{n, d+1} - \mathbf{1} = \{0, \dots, d\}^n$, which has a depth-$1$ `(d+1)-RDT`) requires `d-RDT` depth $\Omega(n / \log^2 n)$ for $d = 1$ and $\Omega\!\left(\frac{\sqrt{n}}{2^d \cdot d^4 \cdot \log^2(n + d)}\right)$ for all $d \ge 1$.
   - **(5c) Explicit superlinear lower bounds for structured low-bit finite sets (completely self-contained via BNS 1992):** For all $n, B, d \ge 1$, the explicit finite set $S_{n, B, d} \subset \{0, \dots, (d+2)^B - 1\}^n$ of size $M = \frac{1}{2}\big((d+2)^{n B} + d^{n B}\big)$ embeds $(d+1)$-party Generalized Inner Product $\mathrm{GIP}_{n B, d+1}$ via carry-free base-$(d+2)$ addition, forcing `d-RDT` depth
     $$t = \Omega\!\left( \frac{n B}{4^d \cdot d \cdot \big(d \log(n + d) + \log B\big)^2} \right).$$
     For $B = n$ and fixed $d$, this gives **$t = \Omega(n^2 / \log^2 n)$** (superlinear, beating both Theorem 2's $\Omega(n)$ and Theorem 3's $O(n \log(d + 2))$ on $S_{n, n, d}$ by a factor of $\widetilde{\Omega}(n)$), and remains superlinear $t = \Omega(n^{1.6}/\log^5 n)$ even for superconstant degree $d = \lfloor \frac{1}{5} \log_2 n \rfloor$.

### 1.4 Scope and Remaining Open Questions

- **Label:** Written proof, internally verified on all finite/combinatorial/exact-arithmetic lemmas (`verify.py`); not externally peer reviewed.
- **External theorems cited:** Warren (1968, Theorem 2) for connected components of complements of real polynomial hypersurfaces; Rosser–Schoenfeld (1962, Theorem 3, Corollary (3.13)) for $p_m < m(\ln m + \ln\ln m)$ ($m \ge 6$); Kalyanasundaram–Schnitger (1992) / Razborov (1992) for 2-party randomized Disjointness $\mathrm{R}_2(\mathrm{DISJ}_m) = \Omega(m)$; and Sherstov (STOC 2013 / *J. ACM* 2014; simplified in Rao–Yehudayoff CCC 2015, Theorem 1.2) for $k$-party NOF randomized Disjointness $\mathrm{R}^{\mathrm{NOF}}_k(\mathrm{DISJ}_{m, k}) = \Omega(\sqrt{m}/(k 2^k))$. All other ingredients — including the VC symmetrization derandomization, the reductions to Warren's bound, the exponential-sum general-position construction, the Cramer–Hadamard integrality lemma, the prime-modulus binary search protocol, the Babai–Nisan–Szegedy (1992) cube-discrepancy lower bound for $\mathrm{GIP}$, and the duplicate-free $\mathrm{AND}_k$ permutation gadget — are proved completely self-containedly below.
- **What remains open:** Closing the gap for $P_n = \mathrm{PERM}(1, \dots, n)$ at fixed $d \ge 2$ between our $\Omega(\sqrt{n}/\log^2 n)$ lower bound and the deterministic $O(n \log n)$ upper bound (improving $\sqrt{n}$ via NOF Disjointness would require breaking the long-standing $\Omega(\sqrt{m}/(k 2^k))$ barrier for $k$-party NOF Disjointness), as well as proving $n^{\Omega(1)}$ lower bounds for $\mathrm{PERM}(a)$ for arbitrary non-arithmetic $a = (a_1, \dots, a_n)$ beyond our universal $\Omega(\log(n/(d \log d)))$ bound.

---

## 2. Theorem 1: Refutation of the Counting Bound for Linear `1-RDT`s and `RCT`s

**Theorem 1.** *Let $n \ge 1$ and $K \ge 2$ be integers, and let $G_{n, K} := \{1, 2, \dots, K\}^n \subset \mathbb{R}^n$ (so $|G_{n, K}| = K^n$).*
1. *For every $\gamma \in (0, 1/2)$, $G_{n, K}$ is recognized with one-sided error at most $\gamma$ (zero error on $G_{n, K}$) by an equal-weight `1-RDT` of depth*
   $$2n + \big\lceil \log_2(1/\gamma) \big\rceil \cdot \big(\lfloor \log_2(n K + 1) \rfloor + 1\big) \;=\; O\!\big(n + \log K\big)$$
   *(for constant $\gamma$), and also by an `RCT` of depth $O\big((n + \log K)\log(1/\gamma)\big)$.*
2. *For every $d \ge 1$ and $\gamma \in (0, 1/2)$, the grid $G_{n, d} = \{1, 2, \dots, d\}^n$ (of size $d^n$) is recognized with one-sided error at most $\gamma$ by an equal-weight `d-RDT` of depth $1$.*
3. *Whenever $K > d$, **no** nonzero polynomial of degree at most $d$ vanishes identically on $G_{n, K}$.*

*Proof.*
**(1)** Set $q := \lceil \log_2(1/\gamma) \rceil \ge 1$. Consider the finite family of $2^{n q}$ deterministic `1-DT`s $\{T_{\mathbf{r}}\}$ indexed uniformly by $\mathbf{r} = (r^{(1)}, \dots, r^{(q)}) \in (\{0, 1\}^n)^q$. On input $x = (x_1, \dots, x_n) \in \mathbb{R}^n$, tree $T_{\mathbf{r}}$ executes:
- **Phase 1 (Box test, $2n$ queries):** Deterministically test $x_i - 1 \lesseqgtr 0$ and $K - x_i \lesseqgtr 0$ for each $i \in \{1, \dots, n\}$. If $x_i < 1$ or $x_i > K$ for any $i$, immediately `reject`.
- **Phase 2 ($q$ random subset-sum integrality tests):** For each $\ell = 1, \dots, q$, let $s_\ell(x) := \sum_{i=1}^n r_i^{(\ell)} x_i$ (a linear form in $x$). Test whether $s_\ell(x) \in \{0, 1, \dots, n K\}$ by ternary binary search on the sorted integer list $I = [0, n K]$ of size $N_0 = n K + 1$: at a current sub-interval $[a, b] \subseteq [0, n K]$ (initially $a = 0, b = n K$), let $m := \lfloor (a + b) / 2 \rfloor$ and branch on the linear polynomial $s_\ell(x) - m \lesseqgtr 0$:
  - if $= 0$, this trial **passes**;
  - if $< 0$, recurse on $[a, m - 1]$ (or `reject` if $a > m - 1$);
  - if $> 0$, recurse on $[m + 1, b]$ (or `reject` if $m + 1 > b$).
  Tree $T_{\mathbf{r}}$ accepts if and only if Phase 1 and all $q$ trials of Phase 2 pass.

*Depth check:* Each step of binary search on an interval of length $L_0 = b - a + 1 \ge 1$ reduces the length of both child intervals to at most $\lfloor L_0 / 2 \rfloor$. Starting from $L_0 = n K + 1$, after $h$ queries the remaining interval length is at most $\lfloor (n K + 1) / 2^h \rfloor$. When $h = \lfloor \log_2(n K + 1) \rfloor + 1$, we have $2^h > n K + 1$, so the remaining interval is empty and the search has terminated. Hence each trial uses at most $\lfloor \log_2(n K + 1) \rfloor + 1$ linear queries, giving total `1-DT` depth at most $2n + q (\lfloor \log_2(n K + 1) \rfloor + 1)$.

*`RCT` depth check:* In an `RCT`, Phase 1 uses $2n$ subtractions and $2n$ branch nodes; each trial $\ell \in \{1, \dots, q\}$ computes $s_\ell(x)$ once using at most $n - 1$ additions, and then performs at most $\lfloor \log_2(n K + 1) \rfloor + 1$ subtractions $s_\ell(x) - m$ and branch tests, for total `RCT` depth at most $4n + q \big(n - 1 + 2(\lfloor \log_2(n K + 1) \rfloor + 1)\big) = O\big((n + \log K)\log(1/\gamma)\big)$.

*Correctness check:*
- If $x \in G_{n, K} = \{1, \dots, K\}^n$, then $x \in [1, K]^n$ and for every $r \in \{0, 1\}^n$ we have $s(x) = \sum_{i=1}^n r_i x_i \in \{0, 1, \dots, n K\}$. Thus every $T_{\mathbf{r}}$ accepts $x$ (error probability $0$).
- If $x \notin [1, K]^n$, Phase 1 rejects $x$ for every $\mathbf{r}$ (error probability $0$).
- If $x \in [1, K]^n \setminus G_{n, K}$, then there exists an index $j \in \{1, \dots, n\}$ such that $x_j \notin \mathbb{Z}$. For any single trial with uniform $r \in \{0, 1\}^n$, the involution $r \mapsto r \oplus e_j$ (flipping coordinate $j$) partitions $\{0, 1\}^n$ into $2^{n-1}$ disjoint pairs $\{r, r'\}$. For each pair,
  $$\sum_{i=1}^n r'_i x_i - \sum_{i=1}^n r_i x_i = \pm x_j \notin \mathbb{Z},$$
  so at most one of $\sum_i r_i x_i$ and $\sum_i r'_i x_i$ can be an integer (and a fortiori at most one lies in $\{0, \dots, n K\}$). Therefore, each trial passes with probability at most $1/2$. Because $r^{(1)}, \dots, r^{(q)}$ are independent, all $q$ trials pass with probability at most $2^{-q} \le \gamma$.

**(2)** Set $K_0 := \max\{1, \lceil (n - 1)/\gamma \rceil\}$. For each $t \in \{1, \dots, K_0\}$, let $T_t$ be the depth-$1$ `d-DT` that tests the degree-$d$ polynomial
$$f_t(x) := \sum_{i=1}^n t^{i - 1} \prod_{j=1}^d (x_i - j) = 0,$$
accepting iff $f_t(x) = 0$. If $x \in G_{n, d}$, then $\prod_{j=1}^d (x_i - j) = 0$ for all $i$, so $f_t(x) = 0$ for all $t$ (error $0$). If $x \notin G_{n, d}$, then $c_i := \prod_{j=1}^d (x_i - j)$ is nonzero for at least one $i \in \{1, \dots, n\}$, so $t \mapsto \sum_{i=1}^n c_i t^{i-1}$ is a nonzero univariate polynomial of degree at most $n - 1$, having at most $n - 1$ roots in $\{1, \dots, K_0\}$. Hence $T_t$ falsely accepts with probability at most $(n - 1)/K_0 \le \gamma$.

**(3)** Standard induction on $n$ (Alon's Combinatorial Nullstellensatz / Schwartz–Zippel): for $n = 1$, a nonzero univariate polynomial of degree $\le d < K$ has at most $d < K$ roots; for $n \ge 2$, write $f(X_1, \dots, X_n) = \sum_{j=0}^{d} f_j(X_1, \dots, X_{n-1}) X_n^j$, note that for every $(x_1, \dots, x_{n-1}) \in \{1, \dots, K\}^{n-1}$ the univariate polynomial $f(x_1, \dots, x_{n-1}, X_n)$ of degree $\le d < K$ vanishes on $\{1, \dots, K\}$ iff every $f_j(x_1, \dots, x_{n-1}) = 0$, and apply the induction hypothesis to each $f_j$ (of degree $\le d - j < K$). $\blacksquare$

*Remark 1.1.* By Dobkin–Lipton (1978) and Ben-Or (1983), every deterministic `1-DT`, fixed-degree `d-DT` ($K \gg d$), and `CT` recognizing $G_{n, K}$ requires depth $\Omega(n \log K)$. At $K = 2^n$ ($M = 2^{n^2}$), Theorem 1(1) gives a $\Theta(n^2)$ vs. $O(n)$ separation already for `1-RDT`s and `RCT`s, and at $K = n$ ($M = n^n > n!$) a $\Theta(n \log n)$ vs. $O(n)$ separation. (Combining Phase 2 with the $O(\log^2 n)$-depth `n-RDT` for the orthant $\mathbb{R}_+^n$ of Grigoriev–Karpinski–Smolensky 1997, Theorem 3, also yields an `n-RDT` of depth $O(\log^2 n + \log K)$ for $G_{n, K}$.)

---

## 3. Theorem 2: Exact Universal Lower Bound for Arbitrary Finite Sets

We next prove that the factor-$n$ speedup of Theorem 1 is the **maximum possible** for any finite set $S \subset \mathbb{R}^n$: every `d-RDT` recognizing $S$ must have depth $\Omega\big((\log M)/n - \log d\big)$.

We first recall Warren's theorem and record two completely elementary reductions from arbitrary sign conditions and finite sets to strict-sign complements.

**Fact 3.1 (Warren 1968, Theorem 2).** *Let $p_1, \dots, p_m \in \mathbb{R}[X_1, \dots, X_n]$ be real polynomials of degree at most $d \ge 1$. Then the number of connected components of $\mathbb{R}^n \setminus \bigcup_{i=1}^m \{x \in \mathbb{R}^n : p_i(x) = 0\}$ is at most*
$$\sum_{k=0}^n 2 (2d)^n 2^k \binom{m}{k} \;\le\; 2 \left( 4 e d \cdot \max\!\Big\{1, \frac{m}{n}\Big\} \right)^n.$$

*(Verification of the second inequality:* For $m \le n$, $\sum_{k=0}^n 2^k \binom{m}{k} = 3^m \le 3^n < (2e)^n$. For $m > n$, setting $x := n/m \in (0, 1)$, we have $\sum_{k=0}^n 2^k \binom{m}{k} \le 2^n x^{-n} \sum_{k=0}^m \binom{m}{k} x^k = 2^n (m/n)^n (1 + n/m)^m \le (2e m/n)^n$. Multiplying by $2(2d)^n$ yields the bound in both cases.)

**Lemma 3.2 (Sign patterns of $m$ polynomials).** *Let $P_1, \dots, P_m \in \mathbb{R}[X_1, \dots, X_n]$ have degree at most $d \ge 1$. The number of distinct sign vectors $\big(\mathrm{sgn}(P_1(x)), \dots, \mathrm{sgn}(P_m(x))\big) \in \{-, 0, +\}^m$ realized as $x$ ranges over $\mathbb{R}^n$ is at most*
$$2 \left( 8 e d \cdot \max\!\Big\{1, \frac{m}{n}\Big\} \right)^n.$$

*Proof.* For each realizable sign vector $\sigma \in \{-, 0, +\}^m$, choose one witness $x_\sigma \in \mathbb{R}^n$ realizing $\sigma$. The set $\Sigma$ of chosen witnesses is finite (at most $3^m$ points). If $P_j(x_\sigma) = 0$ for all $j \in [m]$ and $x_\sigma \in \Sigma$, then $|\Sigma| = 1$ and the bound holds trivially. Otherwise, let
$$\eta := \frac{1}{2} \min\big\{ |P_j(x_\sigma)| : x_\sigma \in \Sigma, \; j \in [m], \; P_j(x_\sigma) \ne 0 \big\} > 0, \qquad \delta := \frac{\eta}{2} > 0.$$
Define the $2m$ degree-$\le d$ polynomials $Q_{j, +} := P_j + \delta$ and $Q_{j, -} := P_j - \delta$ ($j = 1, \dots, m$). For every $x_\sigma \in \Sigma$ and $j \in [m]$:
- if $P_j(x_\sigma) > 0$, then $P_j(x_\sigma) \ge 2\eta = 4\delta$, so $(Q_{j,+}(x_\sigma), Q_{j,-}(x_\sigma))$ has strict signs $(+, +)$;
- if $P_j(x_\sigma) = 0$, then $(Q_{j,+}(x_\sigma), Q_{j,-}(x_\sigma)) = (+\delta, -\delta)$ has strict signs $(+, -)$;
- if $P_j(x_\sigma) < 0$, then $P_j(x_\sigma) \le -2\eta = -4\delta$, so $(Q_{j,+}(x_\sigma), Q_{j,-}(x_\sigma))$ has strict signs $(-, -)$.

Hence every $x_\sigma \in \Sigma$ lies in the open complement $U := \mathbb{R}^n \setminus \bigcup_{j=1}^m (\{Q_{j,+} = 0\} \cup \{Q_{j,-} = 0\})$, and distinct witnesses $x_\sigma \ne x_{\sigma'}$ have distinct strict-sign vectors on $\{Q_{j,\pm}\}$ and therefore lie in distinct connected components of $U$. Applying Fact 3.1 to these $2m$ polynomials of degree $\le d$ gives $|\Sigma| \le 2\big(4 e d \max\{1, 2m/n\}\big)^n \le 2\big(8 e d \max\{1, m/n\}\big)^n$. $\blacksquare$

**Lemma 3.3 (Nested continua / finite sets defined by polynomial sign patterns).** *Let $P_1, \dots, P_N \in \mathbb{R}[X_1, \dots, X_n]$ have degree at most $d \ge 1$, and suppose a finite set $S \subset \mathbb{R}^n$ is a union of sign-condition cells of $\{P_1, \dots, P_N\}$ (i.e., whenever $\mathrm{sgn}(P_j(x)) = \mathrm{sgn}(P_j(y))$ for all $j \in [N]$, we have $x \in S \iff y \in S$). Then*
$$|S| \;\le\; 2 \left( 4 e \cdot \max\{d, 2\} \cdot \max\!\Big\{1, \frac{4 N + 1}{n}\Big\} \right)^n.$$

*Proof.* If $|S| \le 1$, the bound is trivial. Suppose $|S| \ge 2$. Pick $R > \max_{p \in S} \|p\|_2$ and set $Q_0(x) := R^2 - \sum_{i=1}^n x_i^2$ (degree $2$). Let
$$\eta := \begin{cases} \frac{1}{2} \min \{ |P_j(p)| : p \in S, \; j \in [N], \; P_j(p) \ne 0 \} & \text{if some } P_j(p) \ne 0, \\ 1 & \text{otherwise.} \end{cases}$$
For each $\delta \in (0, \eta)$, consider the $4 N + 1$ polynomials of degree at most $\max\{d, 2\}$,
$$\mathcal{G}_\delta := \{Q_0\} \cup \{ P_j + \delta, \; P_j - \delta, \; P_j + \eta, \; P_j - \eta : 1 \le j \le N \},$$
and let $U_\delta := \mathbb{R}^n \setminus \bigcup_{h \in \mathcal{G}_\delta} \{h = 0\}$. For every $p \in S$ and every $\delta \in (0, \eta)$, we have $Q_0(p) > 0$, while for each $j \in [N]$: if $P_j(p) = 0$ then $P_j(p) \pm \delta = \pm \delta \ne 0$ and $P_j(p) \pm \eta = \pm \eta \ne 0$; if $P_j(p) > 0$ then $P_j(p) \ge 2\eta > \eta > \delta > 0$ so all four polynomials are $> 0$; if $P_j(p) < 0$ then $P_j(p) \le -2\eta$ so all four are $< 0$. Thus $S \subset U_\delta$ for every $\delta \in (0, \eta)$.

We claim there exists $\delta \in (0, \eta)$ such that no two distinct points of $S$ lie in the same connected component of $U_\delta$. Suppose for contradiction that for every integer $m \ge 1$ (with $\delta_m := \eta / (m + 1)$), some pair of distinct points in $S$ lies in the same connected component of $U_{\delta_m}$. Because $S$ is finite, passing to a subsequence we obtain a fixed pair $p \ne q$ in $S$ lying in the same connected component $V_m$ of $U_{\delta_m}$ for all $m \ge 1$ (re-indexing the subsequence so $\delta_m \downarrow 0$). Since every $h \in \mathcal{G}_{\delta_m}$ is nonvanishing on the connected set $V_m$, its sign is constant on $V_m$; in particular, $p$ and $q$ share the same sign vector on $\{P_1, \dots, P_N\}$. Let $Z := \{j \in [N] : P_j(p) = 0\}$ and $\epsilon_j := \mathrm{sgn}(P_j(p)) \in \{-, +\}$ for $j \notin Z$. Every $x \in V_m$ satisfies $\|x\|_2 < R$, $|P_j(x)| < \delta_m$ for all $j \in Z$, and $\epsilon_j P_j(x) > \eta$ for all $j \notin Z$, so $V_m$ is contained in the compact set
$$C_m := \Big\{ x \in \mathbb{R}^n : \|x\|_2 \le R, \;\; |P_j(x)| \le \delta_m \; (\forall j \in Z), \;\; \epsilon_j P_j(x) \ge \eta \; (\forall j \notin Z) \Big\}.$$
Let $K_m$ be the connected component of $C_m$ containing $p$. Each $K_m$ is closed in the compact set $C_m$, hence compact, contains $V_m$ (hence both $p$ and $q$), and satisfies $K_1 \supseteq K_2 \supseteq \cdots$ since $C_1 \supseteq C_2 \supseteq \cdots$.

We verify that $K := \bigcap_{m=1}^{\infty} K_m$ is connected: if $K = A \sqcup B$ with $A, B$ nonempty closed (hence compact) disjoint subsets of $\mathbb{R}^n$, choose disjoint open sets $W_A \supset A$, $W_B \supset B$ in $\mathbb{R}^n$. Then $\{K_m \setminus (W_A \cup W_B)\}_{m \ge 1}$ is a decreasing sequence of compact sets with empty intersection, so $K_{m_0} \subseteq W_A \cup W_B$ for some $m_0$; since $K_{m_0} \cap W_A \supseteq A \ne \emptyset$ and $K_{m_0} \cap W_B \supseteq B \ne \emptyset$, this contradicts the connectedness of $K_{m_0}$.

Thus $K$ is connected and contains both $p$ and $q$. Moreover, every $x \in K \subseteq \bigcap_m C_m$ satisfies $P_j(x) = 0$ for all $j \in Z$ and $\epsilon_j P_j(x) \ge \eta > 0$ for all $j \notin Z$, so $\mathrm{sgn}(P_j(x)) = \mathrm{sgn}(P_j(p))$ for all $j \in [N]$. By hypothesis on $S$, this implies $K \subseteq S$. However, the continuous function $x \mapsto \|x - p\|_2$ maps the connected set $K$ onto a connected subset of $\mathbb{R}$ containing $0$ and $\|q - p\|_2 > 0$, hence containing the entire interval $[0, \|q - p\|_2]$, which is infinite — contradicting the finiteness of $S$.

Choosing $\delta \in (0, \eta)$ as guaranteed by the claim, $|S|$ is at most the number of connected components of $U_\delta$, which by Fact 3.1 applied to $\mathcal{G}_\delta$ is at most $2 \big(4 e \max\{d, 2\} \max\{1, (4N+1)/n\}\big)^n$. $\blacksquare$

**Theorem 2 (Universal Lower Bound for Arbitrary Finite Sets).** *Let $S \subset \mathbb{R}^n$ be any finite set of cardinality $M = |S| \ge 1$, and let $T = \{(T_\alpha, p_\alpha)\}$ be a `d-RDT` ($d \ge 1$) of depth $t$ recognizing $S$ with two-sided error $\gamma \in (0, 1/2)$. Set $q := 2\lceil \ln(4)/(1 - 2\gamma)^2 \rceil + 1$. Then $t \ge 1$ and*
$$t \;\ge\; \frac{1}{3}\!\left( \frac{\log_2 M}{n} - \log_2(d q) - \log_2\!\big(\log_2(2 d q) + 1\big) - 19 \right).$$

*Proof.* First, if $t = 0$, every $T_\alpha$ is constant on $\mathbb{R}^n$, so $\Pr_\alpha[T_\alpha(x) = 1]$ is independent of $x$, impossible since $S$ is nonempty and finite (hence $\emptyset \subsetneq S \subsetneq \mathbb{R}^n$). Thus $t \ge 1$.

**Step 1 (Majority amplification preserving polynomial count).** Draw $q$ independent copies $\alpha_1, \dots, \alpha_q$ from $T$ and let $T'_{\beta}$ ($\beta = (\alpha_1, \dots, \alpha_q)$) be the majority decision tree of $T_{\alpha_1}, \dots, T_{\alpha_q}$. Note that $T'_\beta(x)$ is completely determined by the sign patterns of the polynomials occurring in $T_{\alpha_1}, \dots, T_{\alpha_q}$; since each `d-DT` of depth $t$ has at most $\frac{3^t - 1}{2} \le 3^t$ internal nodes, $T'_\beta$ depends on at most $q \cdot 3^t$ distinct polynomials of degree at most $d$. For every $x \in \mathbb{R}^n$, the number of trees among $T_{\alpha_1}, \dots, T_{\alpha_q}$ that err on $x$ is a sum of $q$ independent $\mathrm{Bernoulli}(\le \gamma)$ indicators; since $q$ is odd, $T'_\beta$ errs on $x$ iff at least $q/2$ of them err. By Hoeffding's inequality,
$$\Pr_\beta\big[T'_\beta(x) \ne \mathbf{1}_S(x)\big] \;\le\; \exp\!\Big(-2 q \big(\tfrac{1}{2} - \gamma\big)^2\Big) = \exp\!\Big(-\frac{q(1 - 2\gamma)^2}{2}\Big) \;\le\; \exp(-\ln 4) = \frac{1}{4}.$$

**Step 2 (Self-contained VC symmetrization derandomization).** Let $\mu'$ denote the distribution of $\beta$, and for each $x \in \mathbb{R}^n$ let $H_x := \{\beta : T'_\beta(x) \ne \mathbf{1}_S(x)\}$, so $\mu'(H_x) \le 1/4$ for all $x \in \mathbb{R}^n$. For any integer $m \ge 1$ and any fixed sequence $Z = (\beta_1, \dots, \beta_m)$, consider the number $\Pi(Z)$ of distinct binary vectors $\big(\mathbf{1}[\beta_1 \in H_x], \dots, \mathbf{1}[\beta_m \in H_x]\big) \in \{0, 1\}^m$ as $x$ ranges over $\mathbb{R}^n$. Partitioning into $x \in S$ (where $\mathbf{1}[\beta_j \in H_x] = \mathbf{1}[T'_{\beta_j}(x) = 0]$) and $x \in \mathbb{R}^n \setminus S$ (where $\mathbf{1}[\beta_j \in H_x] = \mathbf{1}[T'_{\beta_j}(x) = 1]$), on each half the vector is completely determined by the sign pattern of the at most $N_m := m q 3^t$ distinct degree-$\le d$ polynomials appearing in $T'_{\beta_1}, \dots, T'_{\beta_m}$. By Lemma 3.2,
$$\Pi(Z) \;\le\; 2 \cdot 2\left( 8 e d \cdot \max\!\Big\{1, \frac{m q 3^t}{n}\Big\} \right)^n \;=\; 4\left( 8 e d \cdot \max\!\Big\{1, \frac{m q 3^t}{n}\Big\} \right)^n.$$

Now set $u := t + \log_2(2 d q) \ge 2$ and $r := \lceil 2000 n u \rceil \ge 4000 n \ge 32$. Draw two independent samples $B = (\beta_1, \dots, \beta_r) \sim (\mu')^r$ and $B' = (\beta'_1, \dots, \beta'_r) \sim (\mu')^r$, and write $\hat{\mu}_B(H_x) := \frac{1}{r} \sum_{j=1}^r \mathbf{1}[\beta_j \in H_x]$. For any fixed $x \in \mathbb{R}^n$, since $\mu'(H_x) \le 1/4$, Chebyshev's inequality gives
$$\Pr_{B'}\!\big[\hat{\mu}_{B'}(H_x) > \tfrac{3}{8}\big] \;\le\; \frac{\mathrm{Var}(\hat{\mu}_{B'}(H_x))}{(1/8)^2} \;\le\; \frac{1/4}{r / 64} = \frac{16}{r} \le \frac{1}{2}.$$
Conditioning on the event $\mathcal{E} := \{\exists x \in \mathbb{R}^n : \hat{\mu}_B(H_x) \ge 1/2\}$ (and choosing one witness $x(B)$ whenever $\mathcal{E}$ occurs), independence of $B$ and $B'$ gives
$$\Pr_B[\mathcal{E}] \;\le\; 2 \Pr_{B, B'}\!\Big[\exists x \in \mathbb{R}^n : \hat{\mu}_B(H_x) \ge \tfrac{1}{2} \text{ and } \hat{\mu}_{B'}(H_x) \le \tfrac{3}{8}\Big].$$
Since the joint distribution of $(B, B')$ is invariant under independently swapping each pair $(\beta_j, \beta'_j)$ according to i.i.d. uniform signs $\sigma_j \in \{-1, +1\}$, conditioning on $(B, B')$ yields
$$\Pr_B[\mathcal{E}] \;\le\; 2 \, \mathbb{E}_{B, B'}\!\left[ \Pr_{\sigma}\!\left( \exists x \in \mathbb{R}^n : \sum_{j=1}^r \sigma_j \big(\mathbf{1}[\beta_j \in H_x] - \mathbf{1}[\beta'_j \in H_x]\big) \ge \frac{r}{8} \right) \right].$$
For fixed $(B, B')$, the vector of indicators on $Z = (B, B')$ (length $m = 2r$) takes at most $\Pi(Z)$ distinct values as $x$ varies. For each fixed vector, the summands $Y_j := \sigma_j (\mathbf{1}[\beta_j \in H_x] - \mathbf{1}[\beta'_j \in H_x])$ are independent mean-$0$ random variables in $[-1, 1]$, so by Hoeffding's inequality $\Pr_\sigma[\sum_{j=1}^r Y_j \ge r/8] \le \exp\big(-2(r/8)^2 / (4r)\big) = \exp(-r/128)$. Note that $\frac{2r q 3^t}{n} \ge 8000 \cdot 3 > 1$, so by union bound over at most $\Pi(Z)$ patterns,
$$\Pr_B[\mathcal{E}] \;\le\; 8 \left( 16 e d q \cdot 3^t \cdot \frac{r}{n} \right)^n e^{-r/128}.$$
Check that the right-hand side is strictly less than $1$: since $u \ge 2$ and $\frac{r}{n} \le 2000 u + 1 \le 2001 u$,
$$\frac{\ln 8}{n} + \ln\!\left(16 e d q \cdot 3^t \cdot \frac{r}{n}\right) \;\le\; \ln(8 \cdot 16 e \cdot 2001) + \ln(d q) + t \ln 3 + \ln u.$$
Using $\ln(8 \cdot 16 e \cdot 2001) = \ln(256128 e) < 13.5 < 7 u$, $\ln(d q) + t \ln 3 \le (\ln 3) u$, and $\ln u \le u$, this sum is strictly less than $(7 + \ln 3 + 1) u < 9.1 u < \frac{2000}{128} u \le \frac{r}{128 n}$. Hence $\Pr_B[\mathcal{E}] < 1$.

Therefore there exists a deterministic choice of $r$ amplified trees $T'_{\beta_1}, \dots, T'_{\beta_r}$ such that for **every** $x \in \mathbb{R}^n$, strictly fewer than $r/2$ of them err on $x$ — equivalently, the majority vote $T_{\mathrm{maj}}(x) := \mathbf{1}\!\left[\sum_{j=1}^r T'_{\beta_j}(x) > r/2\right]$ satisfies $T_{\mathrm{maj}}(x) = \mathbf{1}_S(x)$ for **all** $x \in \mathbb{R}^n$.

**Step 3 (Bounding $|S|$ via Lemma 3.3).** The deterministic function $T_{\mathrm{maj}}$ depends only on the sign pattern of the $N \le r q 3^t$ distinct degree-$\le d$ polynomials occurring in $T'_{\beta_1}, \dots, T'_{\beta_r}$ (note $N \ge 1$ since $S$ is nonempty and finite). Since $4N + 1 \le 5 N \le 5 r q 3^t$ and $\frac{5 r q 3^t}{n} \ge 5 \cdot 4000 > 1$, we have $\max\{1, (4N + 1)/n\} \le \frac{5 r q 3^t}{n}$, and $\max\{d, 2\} \le 2 d$. Lemma 3.3 therefore gives
$$M = |S| \;\le\; 2 \left( 4 e \cdot (2d) \cdot \frac{5 r q 3^t}{n} \right)^n \;\le\; 2 \left( 40 e \cdot 2001 \cdot d q \cdot u \cdot 3^t \right)^n.$$
Taking $\frac{1}{n} \log_2$ of both sides and noting $1 + \log_2(40 e \cdot 2001) < 18.74 < 19$ yields
$$\frac{\log_2 M}{n} \;\le\; t \log_2 3 + \log_2(d q) + \log_2(t + A) + 19, \qquad A := \log_2(2 d q) \ge 1.$$
For all $t \ge 1$ and $A \ge 1$, we have $t + A \le t(A + 1)$, so $\log_2(t + A) \le \log_2 t + \log_2(A + 1)$. Moreover, $g(t) := \frac{1}{2} t \log_2 3 - \log_2 t$ attains its minimum on $(0, \infty)$ at $t_0 = 2/\ln 3$, where $g(t_0) = \frac{1 + \ln(\ln 3) - \ln 2}{\ln 2} > 0.57 > 0$, so $\log_2 t \le \frac{1}{2} t \log_2 3$ for all $t \ge 1$. Substituting this gives
$$\frac{\log_2 M}{n} \;\le\; \frac{3 \log_2 3}{2} \, t + \log_2(d q) + \log_2(A + 1) + 19.$$
Since $\frac{3 \log_2 3}{2} < 2.38 < 3$, rearranging proves the theorem. $\blacksquare$

**Corollary 3.4 (Universal lower bound for $\mathrm{PERM}(a)$ for all distinct $a_1, \dots, a_n$ and all $d = o(n / \log n)$).** *Let $a = (a_1, \dots, a_n) \in \mathbb{R}^n$ have pairwise distinct coordinates, and let $\mathrm{PERM}(a) := \{(a_{\pi(1)}, \dots, a_{\pi(n)}) : \pi \in S_n\}$. For every constant $\gamma \in (0, 1/2)$ and every $d \ge 1$, any `d-RDT` recognizing $\mathrm{PERM}(a)$ with error $\gamma$ has depth*
$$t \;\ge\; \frac{1}{3}\!\left( \log_2 n - \log_2 e - \log_2(d q) - \log_2\!\big(\log_2(2 d q) + 1\big) - 19 \right) \;=\; \Omega\!\left( \log\!\left(\frac{n}{d \log(2d)}\right) \right).$$
*In particular, for every fixed $d$ (and every $d \le n^{1-\varepsilon}$), every `d-RDT` for $\mathrm{PERM}(a)$ requires depth $\Omega(\log n)$.*

*Proof.* Apply Theorem 2 with $M = n! \ge (n/e)^n$, so $\frac{\log_2 M}{n} \ge \log_2 n - \log_2 e$. $\blacksquare$

---

## 4. Theorem 3: Full Counting Lower Bounds for General-Position Finite Sets

**Theorem 3 (Hypersurface-Covering Lower Bound).** *For any finite set $S \subset \mathbb{R}^n$ of cardinality $M = |S| \ge 1$ and any $d \ge 1$, define*
$$\mu_d(S) := \max \Big\{ |S \cap V(f)| : f \in \mathbb{R}[X_1, \dots, X_n] \setminus \{0\}, \; \deg(f) \le d \Big\}, \qquad V(f) := \{x \in \mathbb{R}^n : f(x) = 0\}.$$
*Then every `d-RDT` $T = \{(T_\alpha, p_\alpha)\}_{\alpha \in \mathcal{A}}$ of depth $t$ recognizing $S$ with two-sided error $\gamma \in (0, 1/2)$ satisfies*
$$t \;\ge\; \log_3\!\left( 1 + \frac{2(1 - 2\gamma) M}{\mu_d(S)} \right).$$

*Proof.* Because $\mathcal{A}$ is finite, the set $\mathcal{P}_T$ of all testing polynomials appearing at internal nodes across all trees $T_\alpha$ ($\alpha \in \mathcal{A}$) is finite. Fix any point $p \in S$. The set
$$W_p := \Big\{ x \in \mathbb{R}^n : \forall g \in \mathcal{P}_T \text{ with } g(p) \ne 0, \; \mathrm{sgn}(g(x)) = \mathrm{sgn}(g(p)) \Big\} \setminus (S \setminus \{p\})$$
is a finite intersection of open sets containing $p$, hence an open neighborhood of $p$. Choose any point $q_p \in W_p \setminus \{p\}$; since $q_p \notin S$, we have $\Pr_\alpha[T_\alpha(q_p) = 0] \ge 1 - \gamma$ and $\Pr_\alpha[T_\alpha(p) = 1] \ge 1 - \gamma$, so
$$\Pr_\alpha\big[T_\alpha(p) = 1 \text{ and } T_\alpha(q_p) = 0\big] \;\ge\; 1 - 2\gamma.$$
Whenever $T_\alpha(p) = 1$ and $T_\alpha(q_p) = 0$, the computation paths of $p$ and $q_p$ in $T_\alpha$ diverge at some first internal node $v$ labeled by a testing polynomial $f_v \in \mathcal{P}_T$. By definition of $W_p$, if $f_v(p) \ne 0$ then $\mathrm{sgn}(f_v(q_p)) = \mathrm{sgn}(f_v(p))$ and the paths could not diverge at $v$. Therefore $f_v(p) = 0$ and $f_v(q_p) \ne 0$; in particular $f_v \not\equiv 0$ and $p \in V(f_v)$.

Denoting by $U_\alpha := \bigcup_{v \in \mathrm{Int}(T_\alpha), \, f_v \not\equiv 0} V(f_v)$ the union of zero sets of nonzero testing polynomials in $T_\alpha$, we have $\Pr_\alpha[p \in U_\alpha] \ge 1 - 2\gamma$ for every $p \in S$. Summing over $p \in S$ yields $\mathbb{E}_\alpha[|S \cap U_\alpha|] \ge (1 - 2\gamma) M$, so there exists $\alpha_0 \in \mathcal{A}$ with $|S \cap U_{\alpha_0}| \ge (1 - 2\gamma) M$. Since a ternary tree of depth $t$ has at most $\frac{3^t - 1}{2}$ internal nodes, and each nonzero $f_v$ of degree $\le d$ satisfies $|S \cap V(f_v)| \le \mu_d(S)$,
$$(1 - 2\gamma) M \;\le\; |S \cap U_{\alpha_0}| \;\le\; \frac{3^t - 1}{2} \cdot \mu_d(S),$$
which rearranges to $3^t \ge 1 + \frac{2(1 - 2\gamma) M}{\mu_d(S)}$. $\blacksquare$

**Corollary 4.1 (Explicit General-Position Finite Set Recovering Ben-Or's $\Omega(\log M)$ Bound).** *For any integers $n, d, M \ge 1$, set $q := d + 1$ and define the explicit integer point set*
$$S_{\exp}(n, d, M) := \Big\{ p_k := \big(2^k, \; 2^{k q}, \; 2^{k q^2}, \; \dots, \; 2^{k q^{n-1}}\big) \in \mathbb{Z}^n \;:\; 1 \le k \le M \Big\}.$$
*Then $\mu_d(S_{\exp}(n, d, M)) \le \binom{n + d}{d} - 1$, and every `d-RDT` recognizing $S_{\exp}(n, d, M)$ with error $\gamma \in (0, 1/2)$ has depth*
$$t \;\ge\; \log_3\!\left( 1 + \frac{2(1 - 2\gamma) M}{\binom{n + d}{d} - 1} \right) \;>\; \frac{1}{\log_2 3}\!\left( \log_2 M - d \log_2\!\left(\frac{e(n + d)}{d}\right) + \log_2\!\big(2(1 - 2\gamma)\big) \right),$$
*so $t = \Omega\!\big(\log_2 M - d \log_2\!\left(\frac{e(n + d)}{d}\right) - O_\gamma(1)\big)$ whenever this quantity is positive (in particular, $t = \Omega_\gamma(\log M)$ once $\log_2 M \ge 2 d \log_2\!\left(\frac{e(n + d)}{d}\right) + C_\gamma$).*

*Proof.* Write any nonzero polynomial $f \in \mathbb{R}[X_1, \dots, X_n]$ of degree $\le d$ as $f(X) = \sum_{|\alpha| \le d} c_\alpha X^\alpha$. For each multi-index $\alpha = (\alpha_1, \dots, \alpha_n) \in \mathbb{Z}_{\ge 0}^n$ with $|\alpha| \le d$, every digit satisfies $0 \le \alpha_i \le d = q - 1$, so the base-$q$ integer $\mathrm{val}_q(\alpha) := \sum_{i=1}^n \alpha_i q^{i - 1}$ is injective on $\{\alpha : |\alpha| \le d\}$. Hence the positive real numbers $\lambda_\alpha := 2^{\mathrm{val}_q(\alpha)}$ are pairwise distinct, and $f(p_k) = g(k)$ where $g(x) := \sum_{|\alpha| \le d} c_\alpha \lambda_\alpha^x$ is a nonzero linear combination of at most $D := \binom{n+d}{d}$ distinct positive exponentials.

We verify by induction on $r \ge 1$ that any nonzero sum $g(x) = \sum_{j=1}^r c_j \lambda_j^x$ with $0 < \lambda_1 < \dots < \lambda_r$ has at most $r - 1$ real roots. For $r = 1$, $c_1 \lambda_1^x \ne 0$ for all $x \in \mathbb{R}$. For $r \ge 2$, if $c_1 = 0$ apply the induction hypothesis; otherwise $h(x) := \lambda_1^{-x} g(x) = c_1 + \sum_{j=2}^r c_j (\lambda_j/\lambda_1)^x$ has the same real roots as $g(x)$, and its derivative $h'(x) = \sum_{j=2}^r (c_j \ln(\lambda_j/\lambda_1)) (\lambda_j/\lambda_1)^x$ is either identically $0$ (in which case $h \equiv c_1 \ne 0$ has $0$ roots) or a nonzero sum of $r - 1$ distinct positive exponentials, having at most $r - 2$ real roots by induction. By Rolle's theorem, $h$ has at most $r - 1$ real roots. Taking $r \le D = \binom{n+d}{d}$ gives $|S_{\exp}(n, d, M) \cap V(f)| \le D - 1$, and Theorem 3 yields the first inequality. Since $e^d > d^d / d!$, we have $\binom{n + d}{d} - 1 < \binom{n + d}{d} \le \frac{(n + d)^d}{d!} < \left(\frac{e(n + d)}{d}\right)^d$, whence $1 + \frac{2(1 - 2\gamma) M}{\binom{n + d}{d} - 1} > \frac{2(1 - 2\gamma) M}{(e(n + d)/d)^d}$; taking $\log_3(\cdot) = \frac{\log_2(\cdot)}{\log_2 3}$ gives the second inequality. $\blacksquare$

---

## 5. Theorem 4: $(d+1)$-Party NOF Communication Simulation of `d-RDT`s

Theorem 3 fails on structured finite sets where many points lie on a single low-degree hypersurface (e.g., $\mathrm{PERM}(1, \dots, n)$, where $\sum x_i = \binom{n+1}{2}$ vanishes on **all** $n!$ points, and $S_{n, B, d}$ below, where $x_1 = 0$ contains a $(d+2)^{-B}$-fraction of all points). To prove polynomial and superlinear `d-RDT` lower bounds on such structured finite sets, we establish a general simulation of `d-RDT`s by $(d+1)$-party Number-On-Forehead (NOF) randomized communication protocols.

Recall that in the public-coin $k$-party NOF model, inputs $(a^{(1)}, \dots, a^{(k)}) \in A_1 \times \dots \times A_k$ are distributed so that player $j$ sees all inputs except $a^{(j)}$; the players share a public random tape and communicate by writing bits to a shared blackboard. The cost is the worst-case number of bits written to the blackboard, and $\mathrm{R}^{\mathrm{NOF}}_{k, \varepsilon}(g)$ denotes the minimum cost of a public-coin protocol computing $g$ with error at most $\varepsilon$ on every input.

### 5.1 Integer Polynomial Replacement (Cramer–Hadamard Lemma)

**Lemma 5.1 (Exact Integer Replacement).** *Let $G \subset ([-U, U] \cap \mathbb{Z})^n$ be a finite set with $U \ge 1$, let $d \ge 1$, and set $D := \binom{n + d}{d}$. For every real polynomial $f \in \mathbb{R}[X_1, \dots, X_n]$ of degree at most $d$, there exists an integer polynomial $\tilde{f} \in \mathbb{Z}[X_1, \dots, X_n]$ of degree at most $d$ such that:*
1. *$\mathrm{sgn}(\tilde{f}(x)) = \mathrm{sgn}(f(x))$ for every $x \in G$;*
2. *every coefficient $\tilde{c}_\beta$ of $\tilde{f}$ satisfies $|\tilde{c}_\beta| \le (\sqrt{D} \cdot U^d)^D$.*

*Proof.* If $f(x) = 0$ for all $x \in G$, take $\tilde{f} \equiv 0$. Otherwise, let $\nu_d(x) \in \mathbb{Z}^D$ be the vector of all monomials of degree $\le d$ evaluated at $x$, and let $c \in \mathbb{R}^D$ be the coefficient vector of $f$, so $f(x) = \langle c, \nu_d(x) \rangle$. Since $G$ is finite, $m_0 := \min\{|f(x)| : x \in G, \; f(x) \ne 0\} > 0$ exists; replace $c$ by $c / m_0$ (preserving all signs on $G$). Partition $G = G_0 \sqcup G_+ \sqcup G_-$ by the sign of $f(x)$, and let $s_\beta \in \{-1, +1\}$ match the sign of $c_\beta$ ($s_\beta := +1$ if $c_\beta \ge 0$, $s_\beta := -1$ if $c_\beta < 0$). Consider the polyhedron $P \subset \mathbb{R}^D$ defined by the finite system of linear inequalities:
$$\langle z, \nu_d(x) \rangle = 0 \;\; (x \in G_0), \qquad \langle z, \nu_d(x) \rangle \ge 1 \;\; (x \in G_+), \qquad \langle z, \nu_d(x) \rangle \le -1 \;\; (x \in G_-),$$
together with $s_\beta z_\beta \ge 0$ for all $\beta \in [D]$. Then $P$ is nonempty (as $c \in P$) and pointed (contained in a single closed orthant, hence containing no full line). Every nonempty pointed polyhedron in $\mathbb{R}^D$ has an extreme point $z^* \in P$, which is the unique solution to a nonsingular $D \times D$ subsystem $M z^* = b$ of active constraints.

Each row of $M$ is either $\nu_d(x)$ for some $x \in G$ (integer entries of magnitude $\le U^d$) or a standard basis vector $e_\beta$ (entries in $\{0, 1\} \subseteq [-U^d, U^d]$ since $U \ge 1$), and each entry of $b$ lies in $\{-1, 0, 1\} \subseteq [-U^d, U^d]$. Set $\Delta := |\det(M)| \in \mathbb{Z}_{\ge 1}$ and $\tilde{c} := \Delta z^*$. By Cramer's rule, $\tilde{c}_\beta = \pm \det(M_\beta) \in \mathbb{Z}$, where $M_\beta$ is obtained by replacing column $\beta$ of $M$ with $b$. Every row of $M_\beta$ has $D$ entries of magnitude at most $U^d$, hence Euclidean norm at most $\sqrt{D} \cdot U^d$. By Hadamard's inequality applied to the rows of $M_\beta$,
$$|\tilde{c}_\beta| = |\det(M_\beta)| \;\le\; \big(\sqrt{D} \cdot U^d\big)^D.$$
Finally, $\tilde{f}(x) := \langle \tilde{c}, \nu_d(x) \rangle = \Delta \langle z^*, \nu_d(x) \rangle$ satisfies $\tilde{f}(x) = 0$ for $x \in G_0$, $\tilde{f}(x) \ge \Delta \ge 1$ for $x \in G_+$, and $\tilde{f}(x) \le -\Delta \le -1$ for $x \in G_-$. $\blacksquare$

### 5.2 Prime-Modulus Binary Search for $k$-Party Integer Sum Sign

**Lemma 5.2 ($k$-Party Threshold Protocol).** *Let $k \ge 1$, $L \ge 2$, and $\delta \in (0, 1/2)$. Suppose player $j \in \{1, \dots, k\}$ holds an integer $F_j \in [-2^{L-1}, 2^{L-1}]$ (Number-In-Hand; a fortiori valid in NOF). Then there is a public-coin randomized protocol computing $\mathrm{sgn}(F_1 + \dots + F_k) \in \{-, 0, +\}$ with error probability at most $\delta$ using*
$$O\!\Big( k \cdot \log\!\big(L + \log(k + 1)\big) \cdot \log\!\Big(\frac{k L}{\delta}\Big) \Big)$$
*bits of communication.*

*Proof.* Shift to nonnegative integers: each player $j$ sets $Y_j := F_j + 2^{L-1} \in [0, 2^L]$, and set $T := k \cdot 2^{L-1}$ and $Y := \sum_{j=1}^k Y_j$, so $Y - T = \sum_{j=1}^k F_j$. Define $B_{\max} := L + \lceil \log_2 k \rceil + 1$; then $0 \le Y \le k \cdot 2^L < 2^{B_{\max}}$ and $0 \le T < 2^{B_{\max}}$. For each integer $b \in \{0, 1, \dots, B_{\max}\}$, let
$$h_j(b) := \left\lfloor \frac{Y_j}{2^b} \right\rfloor, \qquad H(b) := \sum_{j=1}^k h_j(b), \qquad \tau(b) := \left\lfloor \frac{T}{2^b} \right\rfloor, \qquad D(b) := H(b) - \tau(b).$$
Note that $D(0) = Y - T$ and $D(B_{\max}) = 0$. Since $2^b H(b) \le Y < 2^b (H(b) + k)$ and $2^b \tau(b) \le T < 2^b (\tau(b) + 1)$, we have:
- if $D(b) \ge 1$, then $Y \ge 2^b(\tau(b) + 1) > T$, so $\mathrm{sgn}(Y - T) = +$;
- if $D(b) \le -k$, then $Y < 2^b(H(b) + k) \le 2^b \tau(b) \le T$, so $\mathrm{sgn}(Y - T) = -$.

Furthermore, using $h_j(b - 1) \in \{2 h_j(b), 2 h_j(b) + 1\}$ and $\tau(b - 1) \in \{2 \tau(b), 2 \tau(b) + 1\}$, we obtain for every $b \ge 1$:
$$2 D(b) - 1 \;\le\; D(b - 1) \;\le\; 2 D(b) + k.$$
Consequently:
- if $D(b) \ge 1$, then $D(b - 1) \ge 1$;
- if $D(b) \le -k$, then $D(b - 1) \le -k$;
- if $D(b) \in [-k + 1, 0]$, then $D(b - 1) \in [-2k + 1, k]$.

Thus the predicate $\Phi(b) := \mathbf{1}[D(b) \in [-k + 1, 0]]$ is **monotone non-decreasing** in $b \in \{0, \dots, B_{\max}\}$, with $\Phi(B_{\max}) = 1$.

*Mod-$p$ subroutine for $\Phi(b)$:* Set $R := \lceil \log_2 B_{\max} \rceil$ and $M_p := \lceil (R + 1) k B_{\max} / \delta \rceil$. Let $\mathcal{P}$ be the set of the first $M_p$ primes strictly greater than $3k$. To test $\Phi(b)$:
1. Using public coins, choose $p \in \mathcal{P}$ uniformly at random.
2. Each player $j \in [k]$ writes $h_j(b) \bmod p$ ($\lceil \log_2 p \rceil$ bits) to the blackboard.
3. All players compute $r := \big(\sum_{j=1}^k h_j(b) - \tau(b)\big) \bmod p \in \{0, 1, \dots, p - 1\}$. Output `YES` (together with the decoded value $\hat{v} := 0$ if $r = 0$, or $\hat{v} := r - p$ if $r \ge p - k + 1$) iff $r \in \{0\} \cup \{p - k + 1, \dots, p - 1\}$, and `NO` otherwise.

*Error of one subroutine call:* Since $p > 3k$, if $D(b) \in [-k + 1, 0]$, the subroutine outputs `YES` and $\hat{v} = D(b)$ with probability **$1$**. If $D(b) \notin [-k + 1, 0]$, then for each $c \in [-k + 1, 0]$ the integer $D(b) - c$ is nonzero and satisfies $|D(b) - c| \le k \cdot 2^L + k < 2^{B_{\max}}$, so $D(b) - c$ has at most $B_{\max}$ distinct prime divisors $> 3k$. By a union bound over the $k$ values of $c$, at most $k B_{\max}$ primes in $\mathcal{P}$ give a false `YES`; hence the error probability is at most $k B_{\max} / M_p \le \delta / (R + 1)$.

*Main protocol:*
- **Step A:** Call the subroutine at $b = 0$. If it returns `YES` with decoded value $\hat{v} \in [-k + 1, 0]$, output `0` if $\hat{v} = 0$ and `-` if $\hat{v} < 0$, and halt.
- **Step B:** Otherwise maintain $[lo, hi]$ initialized to $[0, B_{\max}]$. Repeat $R$ times (until $hi - lo = 1$): set $mid := \lfloor (lo + hi)/2 \rfloor$, call the subroutine at $mid$, and set $hi := mid$ if `YES` else $lo := mid$.
- **Step C:** Fix the smallest prime $p_0 > 3k$ deterministically. Each player writes $h_j(lo) \bmod p_0$ to the blackboard, and all compute $r_0 := (H(lo) - \tau(lo)) \bmod p_0$. Output `+` if $r_0 \in \{1, \dots, k\}$, `-` if $r_0 \in \{p_0 - 2k + 1, \dots, p_0 - k\}$, and `0` otherwise.

*Correctness and communication cost:* By a union bound over the at most $R + 1$ calls in Steps A–B, all calls return the true value of $\Phi(b)$ with probability at least $1 - (R + 1) \cdot \frac{\delta}{R + 1} = 1 - \delta$. Conditioned on this event: if $D(0) \in [-k + 1, 0]$, Step A outputs the exact sign of $D(0) = Y - T$. Otherwise $D(0) \notin [-k + 1, 0]$ and $D(B_{\max}) \in [-k + 1, 0]$, so Step B maintains $D(lo) \notin [-k + 1, 0]$ and $D(hi) \in [-k + 1, 0]$, ending with $hi = lo + 1$. Thus $D(lo) \in [-2k + 1, -k] \cup [1, k]$; because $p_0 > 3k$, the residue classes $\{1, \dots, k\} \bmod p_0$ and $\{-2k + 1, \dots, -k\} \bmod p_0$ are disjoint, so Step C recovers the exact sign of $D(lo)$ — and hence of $Y - T$ — with zero further error.

Since there are at most $3k$ primes $\le 3k$, every $p \in \mathcal{P}$ is at most the $(M_p + 3k)$-th prime. By Rosser–Schoenfeld (1962, Theorem 3, Corollary (3.13)), $p_m < m(\ln m + \ln\ln m)$ for $m \ge 6$ (and $p_m \le 2m \ln(m + 2) + 3$ for all $m \ge 1$). Since $B_{\max} = L + \lceil \log_2 k \rceil + 1 = \Theta(L + \log(k + 1)) \le 2 k L$, we have $R + 1 = \Theta(\log(L + \log(k + 1)))$ and $M_p + 3k = O(k B_{\max}^2 / \delta)$, so $\lceil \log_2 p \rceil = O(\log(M_p + 3k)) = O(\log(k L / \delta))$. Across $R + 1 = O(\log(L + \log(k + 1)))$ rounds plus Step C ($O(k \log(k + 1))$ bits), the total communication is $O\big(k \cdot \log(L + \log(k + 1)) \cdot \log(k L / \delta)\big)$ bits. $\blacksquare$

### 5.3 The NOF Simulation Theorem

**Theorem 4 (NOF Communication Simulation of `d-RDT`s).** *Let $d \ge 1$, $k := d + 1$, and let $A_1, \dots, A_k \subset ([-U_0, U_0] \cap \mathbb{Z})^n$ be finite nonempty sets with $U_0 \ge 1$. For any set $S \subseteq \mathbb{R}^n$, define the $k$-party Boolean function*
$$g_S : A_1 \times \dots \times A_k \to \{0, 1\}, \qquad g_S(a^{(1)}, \dots, a^{(k)}) := \mathbf{1}\!\big[ a^{(1)} + \dots + a^{(k)} \in S \big].$$
*If $S$ is recognized by a `d-RDT` of depth $t \ge 1$ with constant two-sided error $\gamma \in (0, 1/2)$, then*
$$\mathrm{R}^{\mathrm{NOF}}_{d+1, \, 1/3}(g_S) \;=\; O_\gamma\!\Big( t \cdot d \cdot \log L \cdot \log(d L t) \Big),$$
*where $D := \binom{n + d}{d}$, $U := k U_0$, and $L := \big\lceil \frac{D + 2}{2} \log_2 D + d \log_2 k + d(D + 1)\log_2 U \big\rceil + 2$, so that*
$$\log_2 L \;=\; O\!\big( d \log(n + d) + \log\log(k U_0 + 2) \big).$$

*Proof.* First amplify the `d-RDT` from constant error $\gamma \in (0, 1/2)$ to error at most $1/4$ by taking the majority of $q_\gamma = O_\gamma(1)$ independent draws (as in Theorem 2, Step 1), obtaining a `d-RDT` $T' = \{(T'_\beta, p'_\beta)\}$ of depth $t' = q_\gamma t = O_\gamma(t)$ and error $\le 1/4$.

We simulate $T'$ on $x = a^{(1)} + \dots + a^{(k)}$ in the public-coin $k$-party NOF model as follows:
1. Using public coins (zero communication), all $k$ players sample a single deterministic `d-DT` $T'_\beta$ from $T'$.
2. The players traverse $T'_\beta$ from the root for at most $t'$ steps, keeping track of the current node $v$ publicly. At an internal node $v$ labeled by $f_v \in \mathbb{R}[X_1, \dots, X_n]_{\le d}$, all players deterministically compute (without communication, since $G := A_1 + \dots + A_k \subset [-U, U]^n \cap \mathbb{Z}^n$ and $T'_\beta$ are publicly known) an integer polynomial $\tilde{f}_v \in \mathbb{Z}[X_1, \dots, X_n]_{\le d}$ from Lemma 5.1 with $\mathrm{sgn}(\tilde{f}_v(x)) = \mathrm{sgn}(f_v(x))$ on $G$ and every coefficient $|\tilde{c}_\alpha| \le (\sqrt{D} U^d)^D$.
3. Expand $\tilde{f}_v(a^{(1)} + \dots + a^{(k)})$ into a sum of monomials in the coordinate variables $\{a_i^{(j)}\}_{i \in [n], j \in [k]}$. Because $\deg(\tilde{f}_v) \le d = k - 1$, every monomial depends on the inputs of at most $d < k$ players; assign each monomial to the smallest player index $j \in [k]$ whose variables do not occur in it, and let $F_j \in \mathbb{Z}$ be the sum of all monomials (with coefficients) assigned to player $j$. Then player $j$ computes $F_j$ locally in the $k$-party NOF model, and $\tilde{f}_v(a^{(1)} + \dots + a^{(k)}) = F_1 + \dots + F_k$.
4. **Magnitude bound on $F_j$:** Each of the $D$ monomials of $\tilde{f}_v$ has coefficient $\le (\sqrt{D} U^d)^D$ and expands into at most $k^d$ player-monomials, each of magnitude at most $U_0^d \le U^d$. Therefore
   $$|F_j| \;\le\; D \cdot \big(\sqrt{D} U^d\big)^D \cdot k^d \cdot U^d \;=\; D^{(D+2)/2} k^d U^{d(D+1)} \;\le\; 2^{L - 1}.$$
5. The players execute Lemma 5.2 on $(F_1, \dots, F_k)$ with error parameter $\delta := \frac{1}{12 t'}$ to obtain $\mathrm{sgn}(\tilde{f}_v(x)) = \mathrm{sgn}(f_v(x))$, and follow the corresponding child edge of $v$. When a leaf is reached, output its label.

By a union bound over the at most $t'$ steps, the simulation follows the exact path of $T'_\beta(x)$ with probability at least $1 - t' \cdot \frac{1}{12 t'} = \frac{11}{12}$. Since $T'_\beta(x) = g_S(a^{(1)}, \dots, a^{(k)})$ with probability at least $3/4$, the total error is at most $\frac{1}{4} + \frac{1}{12} = \frac{1}{3}$. By Lemma 5.2 — noting that here $L > d \log_2 k \ge \log_2 k$ and $L \ge 2$, so $\log(L + \log(k + 1)) = \Theta(\log L)$ — the total communication is $O\big(t' \cdot k \cdot \log L \cdot \log(k L t')\big) = O_\gamma\big(t \cdot d \cdot \log L \cdot \log(d L t)\big)$. Since $D = \binom{n+d}{d} \le (n + d)^d$, we have $\log_2 L = O(d \log(n + d) + \log\log(k U_0 + 2))$. $\blacksquare$

*(Inverting the bound:* Whenever $C_{\mathrm{lb}} \le c_1 \cdot t \cdot A_1 \cdot \log_2(A_2 t)$ with $t > 0$, $A_1, A_2 \ge 2$, $C_{\mathrm{lb}} \ge 1$, and $c_1 \ge 1$ (more generally, $c_1 > 0$ with $c_1 A_1 \log_2(A_2 C_{\mathrm{lb}}) \ge 1$), either $t \ge C_{\mathrm{lb}} \ge \frac{C_{\mathrm{lb}}}{c_1 A_1 \log_2(A_2 C_{\mathrm{lb}})}$ or $t < C_{\mathrm{lb}}$, in which case $\log_2(A_2 t) < \log_2(A_2 C_{\mathrm{lb}})$ likewise gives $t > \frac{C_{\mathrm{lb}}}{c_1 A_1 \log_2(A_2 C_{\mathrm{lb}})}$.)

---

## 6. Theorem 5: Polynomial and Superlinear Lower Bounds for $\mathrm{PERM}(1, \dots, n)$, Grids, and Structured Finite Sets

### 6.1 Universal Duplicate-Free $\mathrm{AND}_k$ Permutation Gadget

**Lemma 6.1 (Universal Duplicate-Free $\mathrm{AND}_k$ Permutation Gadget).** *Let $k \ge 1$ be any integer, set $r := 2^k - 1$, and let $\pi : [k] \to [k]$ be the $k$-cycle $\pi(j) := (j \bmod k) + 1$. Index the $r$ proper subsets $S \subsetneq [k]$ by their binary integers $\sigma(S) := \sum_{j \in S} 2^{j - 1} \in \{0, 1, \dots, 2^k - 2\}$, and define for each $S \subsetneq [k]$ the affine linear function of $b = (b_1, \dots, b_k) \in \{0, 1\}^k$:*
$$\ell_S(b) \;:=\; \sigma(S) \;+\; \sum_{j \in \pi([k] \setminus S)} \big(1 - 2 \cdot \mathbf{1}_{j \in S}\big) \, 2^{j - 1} \, b_j.$$
*Then:*
1. *For every $S \subsetneq [k]$ and every $b \in \{0, 1\}^k$, $\ell_S(b) = \sigma\big(\Phi_b(S)\big) \in \{0, 1, \dots, 2^k - 1\}$, where $\Phi_b(S) := S \;\triangle\; \big(B \cap \pi([k] \setminus S)\big)$ and $B := \{j \in [k] : b_j = 1\}$.*
2. *For every $b \in \{0, 1\}^k \setminus \{\mathbf{1}\}$, the tuple $\big(\ell_S(b)\big)_{S \subsetneq [k]}$ is a **permutation** of $\{0, 1, \dots, 2^k - 2\}$.*
3. *For $b = \mathbf{1} = (1, \dots, 1)$, we have $\ell_\emptyset(\mathbf{1}) = 2^k - 1 \notin \{0, 1, \dots, 2^k - 2\}$.*

*Proof.*
**(1)** Let $T := B \cap \pi([k] \setminus S)$. For each $j \in [k]$: if $j \notin T$, the $j$-th bit of $S \triangle T$ equals $\mathbf{1}_{j \in S}$; if $j \in T$ (so $b_j = 1$ and $j \in \pi([k] \setminus S)$), flipping bit $j$ changes $\sigma$ by $+2^{j-1}$ when $j \notin S$ and by $-2^{j-1}$ when $j \in S$, which is precisely $(1 - 2 \cdot \mathbf{1}_{j \in S}) 2^{j-1} b_j$. Summing over $j \in [k]$ gives $\ell_S(b) = \sigma(\Phi_b(S)) \in \{0, 1, \dots, 2^k - 1\}$.

**(2)** Fix $b \in \{0, 1\}^k \setminus \{\mathbf{1}\}$, so there exists $j_0 \in [k]$ with $b_{j_0} = 0$ (i.e., $j_0 \notin B$). We prove that $\Phi_b$ maps $\mathcal{P}([k]) \setminus \{[k]\}$ bijectively to itself.
- *Well-definedness ($\Phi_b(S) \ne [k]$):* Suppose for contradiction that $\Phi_b(S) = [k]$ for some $S \subsetneq [k]$. Because $j_0 \notin B$, bit $j_0$ is never flipped, so $j_0 \in \Phi_b(S) \implies j_0 \in S$. Now if $j \in S$, then $\pi(j) \notin \pi([k] \setminus S)$, so bit $\pi(j)$ is not flipped, whence $\pi(j) \in \Phi_b(S) \implies \pi(j) \in S$. By induction around the single $k$-cycle $\pi$, we get $\pi^m(j_0) \in S$ for all $m \ge 0$, so $S = [k]$, contradiction.
- *Injectivity (hence bijectivity on the finite set $\mathcal{P}([k]) \setminus \{[k]\}$):* Given $Y = \Phi_b(S)$, we uniquely reconstruct the indicator vector $(\mathbf{1}_{j \in S})_{j \in [k]}$ around the $k$-cycle $\pi$ starting at $j_0$. First, since $b_{j_0} = 0$, we have $\mathbf{1}_{j_0 \in S} = \mathbf{1}_{j_0 \in Y}$. Inductively, once $\mathbf{1}_{j \in S}$ is determined, bit $\pi(j)$ satisfies
  $$\mathbf{1}_{\pi(j) \in Y} \;=\; \mathbf{1}_{\pi(j) \in S} \;\oplus\; \Big( b_{\pi(j)} \cdot \big(1 - \mathbf{1}_{j \in S}\big) \Big),$$
  which uniquely determines $\mathbf{1}_{\pi(j) \in S}$ from $Y$ and $\mathbf{1}_{j \in S}$. Traversing the $k$-cycle $\pi$ uniquely determines all of $S$.

Since $\sigma$ is a bijection from $\mathcal{P}([k]) \setminus \{[k]\}$ onto $\{0, 1, \dots, 2^k - 2\}$, $\big(\ell_S(b)\big)_{S \subsetneq [k]}$ is a permutation of $\{0, 1, \dots, 2^k - 2\}$.

**(3)** When $b = \mathbf{1}$ and $S = \emptyset$, $\Phi_{\mathbf{1}}(\emptyset) = \emptyset \triangle ([k] \cap \pi([k])) = [k]$, so $\ell_\emptyset(\mathbf{1}) = \sigma([k]) = 2^k - 1$. $\blacksquare$

### 6.2 Theorem 5a: Polynomial Lower Bounds for $\mathrm{PERM}(1, 2, \dots, n)$

**Theorem 5a.** *Let $P_n := \mathrm{PERM}(1, 2, \dots, n) \subset \mathbb{R}^n$ be the finite set of $n!$ permutations of $(1, \dots, n)$, and let $\gamma \in (0, 1/2)$ be any constant.*
1. *Every `1-RDT` recognizing $P_n$ with error $\gamma$ has depth $t = \Omega\!\left(\frac{n}{\log^2 n}\right)$.*
2. *For every integer $d \ge 1$ with $2^{d+1} \le n$, every `d-RDT` recognizing $P_n$ with error $\gamma$ has depth*
   $$t \;=\; \Omega\!\left( \frac{\sqrt{n}}{2^{3d/2} \cdot d^4 \cdot \log^2 n} \right).$$
   *In particular, for every fixed degree $d \ge 2$, $t = \Omega(\sqrt{n}/\log^2 n)$; and for growing degree $d = c \log_2 n$ with any constant $c < 1/3$, $t = \Omega(n^{(1 - 3c)/2}/\log^6 n) = n^{\Omega(1)}$.*

*Proof.* Set $k := d + 1$ and $m := \lfloor n / 2^k \rfloor \ge 1$. Recall the $k$-party Set Disjointness function $\mathrm{DISJ}_{m, k} : (\{0, 1\}^m)^k \to \{0, 1\}$ defined by $\mathrm{DISJ}_{m, k}(b^{(1)}, \dots, b^{(k)}) = 1 \iff \forall i \in [m], \; (b_i^{(1)}, \dots, b_i^{(k)}) \ne \mathbf{1}$.

Partition the $n$ coordinates of $\mathbb{R}^n$ into $m$ blocks of size $2^k$ — with block $i \in [m]$ indexed by $\{(i, S) : S \subsetneq [k]\} \cup \{(i, \star)\}$ — together with $n - m 2^k$ tail coordinates indexed by $r \in \{m 2^k + 1, \dots, n\}$. Write the coefficients of Lemma 6.1 as $v_{S, j} := \mathbf{1}_{j \in \pi([k] \setminus S)} (1 - 2 \cdot \mathbf{1}_{j \in S}) 2^{j-1}$ so that $\ell_S(b) = \sigma(S) + \sum_{j=1}^k v_{S, j} b_j$. Map each player's input $b^{(j)} \in \{0, 1\}^m$ to a vector $a^{(j)} \in \mathbb{Z}^n$ by setting:
- For player $1$:
  $$a^{(1)}_{i, S} := (i - 1) 2^k + 1 + \sigma(S) + v_{S, 1} b_i^{(1)}, \qquad a^{(1)}_{i, \star} := i \cdot 2^k, \qquad a^{(1)}_r := r.$$
- For each player $j \in \{2, \dots, k\}$:
  $$a^{(j)}_{i, S} := v_{S, j} b_i^{(j)}, \qquad a^{(j)}_{i, \star} := 0, \qquad a^{(j)}_r := 0.$$

Let $x := a^{(1)} + \dots + a^{(k)} \in \mathbb{Z}^n$. On each block $i \in [m]$, the coordinates are $x_{i, S} = (i - 1) 2^k + 1 + \ell_S(b_i)$ ($S \subsetneq [k]$) and $x_{i, \star} = i \cdot 2^k$, where $b_i := (b_i^{(1)}, \dots, b_i^{(k)})$; on each tail coordinate, $x_r = r$.
- If $\mathrm{DISJ}_{m, k}(b^{(1)}, \dots, b^{(k)}) = 1$, then $b_i \ne \mathbf{1}$ for all $i \in [m]$. By Lemma 6.1(2), block $i$ is a permutation of $\{(i-1) 2^k + 1, \dots, i \cdot 2^k\}$. Since these $m$ intervals and $\{m 2^k + 1, \dots, n\}$ partition $\{1, \dots, n\}$, we have $x \in P_n$.
- If $\mathrm{DISJ}_{m, k}(b^{(1)}, \dots, b^{(k)}) = 0$, then $b_{i_0} = \mathbf{1}$ for some $i_0 \in [m]$. By Lemma 6.1(3), $x_{i_0, \emptyset} = (i_0 - 1) 2^k + 1 + (2^k - 1) = i_0 \cdot 2^k = x_{i_0, \star}$. Thus $x$ has a duplicate coordinate and $x \notin P_n$.

Hence $g_{P_n}(a^{(1)}, \dots, a^{(k)}) = \mathrm{DISJ}_{m, k}(b^{(1)}, \dots, b^{(k)})$. (Note moreover that by Lemma 6.1(1), every coordinate of $x$ lies in $\{1, \dots, n\}$ for all inputs.) Notice $|v_{S, j}| \le 2^{k-1} \le n$, so every player coordinate has $|a^{(j)}| \le 2n$ (i.e. $U_0 = 2n$). Since $d < \log_2 n$, Theorem 4 gives $\log_2 L = O(d \log n)$ and
$$\mathrm{R}^{\mathrm{NOF}}_{d+1, \, 1/3}\big(\mathrm{DISJ}_{m, d+1}\big) \;=\; O\!\big( t \cdot d^2 \log n \cdot (d \log n + \log t) \big).$$
- For $d = 1$ ($k = 2$, $m = \lfloor n/4 \rfloor$), Kalyanasundaram–Schnitger (1992) and Razborov (1992) give $\mathrm{R}_2(\mathrm{DISJ}_m) = \Omega(m) = \Omega(n)$. Inverting $t \log n \cdot (\log n + \log t) = \Omega(n)$ yields $t = \Omega(n / \log^2 n)$.
- For general $d \ge 1$ with $2^{d+1} \le n$, Sherstov (STOC 2013 / *J. ACM* 2014; simplified in Rao–Yehudayoff CCC 2015, Theorem 1.2) proves $\mathrm{R}^{\mathrm{NOF}}_k(\mathrm{DISJ}_{m, k}) = \Omega(\sqrt{m} / (k 2^k)) = \Omega(\sqrt{n} / (d \cdot 2^{3d/2}))$. Since this lower bound is $\le n$, inverting gives
  $$t \;=\; \Omega\!\left( \frac{\sqrt{n} / (d \cdot 2^{3d/2})}{d^2 \log n \cdot d \log n} \right) \;=\; \Omega\!\left( \frac{\sqrt{n}}{2^{3d/2} \cdot d^4 \cdot \log^2 n} \right). \qquad \blacksquare$$

### 6.3 Theorem 5b: Sharp Degree Threshold on Integer Grids

**Theorem 5b.** *For every $d \ge 1$ and constant $\gamma \in (0, 1/2)$, the grid $G_{n, d+1} = \{1, \dots, d+1\}^n$ — and equivalently its translate $G_{n, d+1} - \mathbf{1} = \{0, 1, \dots, d\}^n$ (since coordinate translation $x \mapsto x + \mathbf{1}$ preserves polynomial degree and hence `d-RDT` depth; both admit a depth-$1$ `(d+1)-RDT` by Theorem 1(2)) — requires `d-RDT` depth*
$$t = \Omega\!\left(\frac{n}{\log^2 n}\right) \text{ for } d = 1 \quad \big(\text{in particular, for } \{0, 1\}^n = G_{n, 2} - \mathbf{1}\big), \qquad t = \Omega\!\left(\frac{\sqrt{n}}{2^d \cdot d^4 \cdot \log^2(n + d)}\right) \text{ for all } d \ge 1.$$

*Proof.* By translation invariance of `d-RDT` depth (replacing each testing polynomial $f(x)$ with $f(x + \mathbf{1})$ preserves total degree $\le d$), it suffices to prove the lower bound for the shifted grid $G_{n, d+1} - \mathbf{1} = \{0, 1, \dots, d\}^n$. Take $A_1 = \dots = A_{d+1} = \{0, 1\}^n$ ($U_0 = 1$). For $x := a^{(1)} + \dots + a^{(d+1)} \in \{0, 1, \dots, d+1\}^n$, we have $x \in \{0, 1, \dots, d\}^n \iff \forall i \in [n], \; \sum_{j=1}^{d+1} a_i^{(j)} \le d \iff \mathrm{DISJ}_{n, d+1}(a^{(1)}, \dots, a^{(d+1)}) = 1$. Applying Theorem 4 ($\log_2 L = O(d \log(n+d))$) together with Kalyanasundaram–Schnitger (1992) / Razborov (1992) for $d = 1$ and Sherstov (2013/2014) / Rao–Yehudayoff (2015) for general $d$ yields the stated bounds. $\blacksquare$

### 6.4 Theorem 5c: Self-Contained Superlinear Lower Bounds for Structured Low-Bit Finite Sets

We first include the short self-contained proof of the Babai–Nisan–Szegedy (1992) lower bound for the $k$-party Generalized Inner Product function
$$\mathrm{GIP}_{m, k}(u^{(1)}, \dots, u^{(k)}) := \sum_{r=1}^m \prod_{j=1}^k u_r^{(j)} \pmod 2 \qquad \big(u^{(1)}, \dots, u^{(k)} \in \{0, 1\}^m\big).$$

**Lemma 6.2 (Babai–Nisan–Szegedy 1992).** *For all integers $k, m \ge 1$,*
$$\mathrm{R}^{\mathrm{NOF}}_{k, \, 1/3}\big(\mathrm{GIP}_{m, k}\big) \;\ge\; \frac{2 m}{4^k \ln 2} - \log_2 3 \;>\; \frac{2 m}{4^k} - 2.$$

*Proof.* Set $f(u) := (-1)^{\mathrm{GIP}_{m, k}(u)} \in \{-1, +1\}$ and let $U$ be the uniform distribution on $(\{0, 1\}^m)^k$. A public-coin $k$-party NOF protocol $\Pi$ of cost $C$ with worst-case error $\le 1/3$ has average error $\le 1/3$ under $U$; fixing a best public coin string yields a deterministic protocol $\Pi_0$ of cost $C$ with $\Pr_{u \sim U}[\Pi_0(u) \ne \mathrm{GIP}_{m, k}(u)] \le 1/3$. The protocol $\Pi_0$ partitions $(\{0, 1\}^m)^k$ into at most $2^C$ monochromatic cylinder intersections $R_\ell = \bigcap_{j=1}^k C_{\ell, j}$ (where $\mathbf{1}_{C_{\ell, j}}$ does not depend on $u^{(j)}$). Therefore,
$$\frac{1}{3} = 1 - \frac{2}{3} \;\le\; \mathbb{E}_{u \sim U}\!\big[f(u) (-1)^{\Pi_0(u)}\big] \;\le\; 2^C \cdot \max_{R \text{ cyl.\ int.}} \big|\mathbb{E}_{u \sim U}[f(u) \mathbf{1}_R(u)]\big|.$$
We claim that for any $h : (\{0, 1\}^m)^k \to \{-1, +1\}$ and any cylinder intersection $\mathbf{1}_R(u) = \prod_{j=1}^k \phi_j(u^{(-j)})$ ($\phi_j \in \{0, 1\}$),
$$\Big|\mathbb{E}_{u \sim U}\!\big[h(u) \mathbf{1}_R(u)\big]\Big|^{2^k} \;\le\; \mathbb{E}_{a, b \sim U}\!\left[\prod_{S \subseteq [k]} h\big(c_S(a, b)\big)\right],$$
where $c_S(a, b) \in (\{0, 1\}^m)^k$ has $j$-th block $b^{(j)}$ if $j \in S$ and $a^{(j)}$ if $j \notin S$. We prove this by induction on $k \ge 1$. For $k = 1$, $\phi_1 \in \{0, 1\}$ is constant, so $|\mathbb{E}_u[h(u) \phi_1]|^2 \le (\mathbb{E}_u[h(u)])^2 = \mathbb{E}_{a, b}[h(a) h(b)]$. For $k \ge 2$, factor out $\phi_k(u^{(1)}, \dots, u^{(k-1)}) \in \{0, 1\}$ and apply Cauchy–Schwarz over $u^{(-k)} = (u^{(1)}, \dots, u^{(k-1)})$:
$$\Big|\mathbb{E}_u\big[h(u) \mathbf{1}_R(u)\big]\Big|^2 \;\le\; \mathbb{E}_{u^{(-k)}}\!\left[\Big(\mathbb{E}_{u^{(k)}}\!\big[h(u) \textstyle\prod_{j=1}^{k-1} \phi_j(u^{(-j)})\big]\Big)^2\right] \;=\; \mathbb{E}_{a^{(k)}, b^{(k)}}\mathbb{E}_{u^{(-k)}}\!\big[\tilde{h}_{a^{(k)}, b^{(k)}}(u^{(-k)}) \mathbf{1}_{\tilde{R}}(u^{(-k)})\big],$$
where $\tilde{h}_{a^{(k)}, b^{(k)}}(u^{(-k)}) := h(u^{(-k)}, a^{(k)}) h(u^{(-k)}, b^{(k)})$ and $\mathbf{1}_{\tilde{R}}(u^{(-k)}) := \prod_{j=1}^{k-1} \big(\phi_j(u^{(-j, -k)}, a^{(k)}) \phi_j(u^{(-j, -k)}, b^{(k)})\big)$ is a $(k-1)$-party cylinder intersection for each fixed pair $(a^{(k)}, b^{(k)})$. Raising both sides to the $2^{k-1}$-th power, applying Jensen's inequality $(\mathbb{E}[Z])^{2^{k-1}} \le \mathbb{E}[Z^{2^{k-1}}]$, and invoking the induction hypothesis on $\tilde{h}_{a^{(k)}, b^{(k)}}$ yields the claim.

Now substitute $h = f$. In $\mathbb{F}_2$, for each coordinate $r \in [m]$ the distributive law gives
$$\sum_{S \subseteq [k]} \prod_{j \in S} b_r^{(j)} \prod_{j \notin S} a_r^{(j)} \;=\; \prod_{j=1}^k \big(a_r^{(j)} \oplus b_r^{(j)}\big) \pmod 2.$$
Hence $\prod_{S \subseteq [k]} f(c_S(a, b)) = (-1)^{\sum_{r=1}^m \prod_{j=1}^k z_r^{(j)}}$, where $z^{(j)} := a^{(j)} \oplus b^{(j)}$ are i.i.d. uniform in $\{0, 1\}^m$. Across the $m$ independent coordinates $r \in [m]$, each factor has expectation $1 - 2 \cdot 2^{-k} = 1 - 2^{1 - k}$, so
$$\left(\frac{1}{3 \cdot 2^C}\right)^{2^k} \;\le\; \big(1 - 2^{1 - k}\big)^m \;\le\; \exp\!\big(-m \cdot 2^{1 - k}\big).$$
Taking logarithms and dividing by $2^k \ln 2$ gives $C + \log_2 3 \ge \frac{2 m}{4^k \ln 2}$. $\blacksquare$

**Theorem 5c (Explicit Superlinear Lower Bounds for Structured Finite Sets).** *For integers $n, B, d \ge 1$, set $q := d + 2$ and define the explicit finite set of cardinality $M = \frac{1}{2}\big((d + 2)^{n B} + d^{n B}\big)$:*
$$S_{n, B, d} := \left\{ x \in \{0, 1, \dots, q^B - 1\}^n : \begin{array}{l} \text{the total number of base-}q \text{ digits equal to } d + 1 \\ \text{across the } B\text{-digit expansions of } x_1, \dots, x_n \text{ is even} \end{array} \right\}.$$
*Then for any constant $\gamma \in (0, 1/2)$, every `d-RDT` recognizing $S_{n, B, d}$ with error $\gamma$ has depth*
$$t \;=\; \Omega\!\left( \frac{n B}{4^d \cdot d \cdot \big(d \log(n + d) + \log B\big)^2} \right).$$
*In particular:*
- *For fixed $d \ge 1$ and $B = n$ ($M = \frac{1}{2}((d+2)^{n^2} + d^{n^2})$): $t = \Omega(n^2 / \log^2 n)$ (superlinear, beating both Theorem 2's $\Omega(n)$ and Theorem 3's $O(n \log(d + 2))$ on $S_{n, n, d}$ by a factor of $\widetilde{\Omega}(n)$).*
- *For growing degree $d = \lfloor \frac{1}{5} \log_2 n \rfloor$ and $B = n$: $t = \Omega(n^{8/5} / \log^5 n)$ (superlinear even at superconstant degree).*
- *For fixed $d \ge 1$ and arbitrary $B \ge 1$: $t = \Omega\!\left(\frac{\log M}{(\log n + \log\log M)^2}\right)$, matching Ben-Or's $\Omega(\log M)$ bound up to polylogarithmic factors.*

*Proof.* First check the cardinality: expanding $\big((q - 1) + z\big)^{n B} = \sum_{j=0}^{n B} \binom{n B}{j}(q - 1)^{n B - j} z^j$ at $z = \pm 1$ and averaging gives $|S_{n, B, d}| = \frac{1}{2}\big(q^{n B} + (q - 2)^{n B}\big) = \frac{1}{2}\big((d+2)^{n B} + d^{n B}\big)$.

Now set $k := d + 1$ (so $q = k + 1$). Each player $j \in [k]$ receives a binary matrix $u^{(j)} \in \{0, 1\}^{n \times B}$ and encodes it as $a^{(j)} \in \{0, \dots, q^B - 1\}^n$ via
$$a_i^{(j)} := \sum_{r=0}^{B - 1} u_{i, r}^{(j)} \, q^r \qquad (1 \le i \le n).$$
Summing over $j = 1, \dots, k$ gives $x_i := \sum_{j=1}^k a_i^{(j)} = \sum_{r=0}^{B - 1} \big(\sum_{j=1}^k u_{i, r}^{(j)}\big) q^r$. Because $0 \le \sum_{j=1}^k u_{i, r}^{(j)} \le k = q - 1$, there are **no carries** in base $q$: the $r$-th base-$q$ digit of $x_i$ equals $\sum_{j=1}^k u_{i, r}^{(j)}$, which equals $k = d + 1$ if and only if $\prod_{j=1}^k u_{i, r}^{(j)} = 1$. Therefore
$$x \in S_{n, B, d} \iff \mathrm{GIP}_{n B, \, d+1}\big(u^{(1)}, \dots, u^{(d+1)}\big) = 0.$$
Here $U_0 = q^B = (d + 2)^B$, so $\log_2\log_2((d + 1) U_0 + 2) = O(\log B + \log\log(d + 2))$, and Theorem 4 gives $\log_2 L = O(d \log(n + d) + \log B)$ and
$$\mathrm{R}^{\mathrm{NOF}}_{d+1, \, 1/3}\big(\mathrm{GIP}_{n B, \, d+1}\big) \;=\; O\!\Big( t \cdot d \cdot \big(d \log(n + d) + \log B\big) \cdot \big(d \log(n + d) + \log B + \log t\big) \Big).$$
Combining this with Lemma 6.2 ($\mathrm{R}^{\mathrm{NOF}}_{d+1, \, 1/3}(\mathrm{GIP}_{n B, d+1}) = \Omega(n B / 4^d)$) and noting $\log(n B) = O(\log n + \log B)$ yields the claimed lower bound on $t$. (To verify the comparison with Theorem 3 on $S_{n, n, d}$: the single hyperplane $x_1 = 0$ contains $|S_{n-1, n, d}| = \frac{1}{2}((d+2)^{(n-1)n} + d^{(n-1)n}) \ge \frac{1}{2}(d+2)^{(n-1)n} \ge \frac{M}{2(d+2)^n}$ points of $S_{n, n, d}$, so $\mu_d(S_{n, n, d}) \ge \mu_1(S_{n, n, d}) \ge \frac{M}{2(d+2)^n}$, and Theorem 3 yields only $O(n \log(d+2))$.) $\blacksquare$

---

## 7. References

- L. Babai, N. Nisan, and M. Szegedy (1992). *Multiparty protocols, pseudorandom generators for logspace, and time-space trade-offs*. J. Comput. Syst. Sci. **45**(2):204–232.
- M. Ben-Or (1983). *Lower bounds for algebraic computation trees*. Proc. 15th ACM STOC, pp. 80–86.
- P. Bürgisser, M. Karpinski, and T. Lickteig (1993). *On Randomized Semi-algebraic Test Complexity*. J. Complexity **9**(2):231–251.
- D. Dobkin and R. J. Lipton (1978). *A lower bound of $\frac{1}{2} n^2$ on linear search programs for the knapsack problem*. J. Comput. Syst. Sci. **16**(3):413–417.
- D. Grigoriev (1998/1999). *Randomized complexity lower bounds*. Proc. 30th ACM STOC (1998), pp. 219–223; full version *Randomized Complexity Lower Bound for Arrangements and Polyhedra*, *Discrete Comput. Geom.* **21**(3):329–344 (1999).
- D. Grigoriev and M. Karpinski (1996/1997). *Randomized quadratic lower bound for knapsack*. ECCC TR96-058; Proc. 29th ACM STOC (1997), pp. 76–85.
- D. Grigoriev, M. Karpinski, F. Meyer auf der Heide, and R. Smolensky (1995/1996/1997). *A lower bound for randomized algebraic decision trees*. ECCC TR95-063 (19 Dec 1995); Proc. 28th ACM STOC (1996), pp. 612–619; *Comput. Complex.* **6**(4):357–375 (1996/1997).
- D. Grigoriev, M. Karpinski, and R. Smolensky (1997). *Randomization and the computational power of analytic and algebraic decision trees*. *Comput. Complex.* **6**(4):376–388.
- B. Kalyanasundaram and G. Schnitger (1992). *The probabilistic communication complexity of set intersection*. SIAM J. Discrete Math. **5**(4):545–557.
- A. Rao and A. Yehudayoff (2015). *Simplified lower bounds on the multiparty communication complexity of disjointness*. Proc. 30th CCC, LIPIcs **33**:88–101.
- A. A. Razborov (1992). *On the distributional complexity of disjointness*. Theor. Comput. Sci. **106**(2):385–390.
- J. B. Rosser and L. Schoenfeld (1962). *Approximate formulas for some functions of prime numbers*. Illinois J. Math. **6**(1):64–94.
- A. A. Sherstov (2013/2014). *Communication lower bounds using directional derivatives*. ECCC TR13-005; Proc. 45th ACM STOC (2013), pp. 921–930; *J. ACM* **61**(6), Art. 34 (2014).
- H. E. Warren (1968). *Lower bounds for approximation by nonlinear manifolds*. Trans. Amer. Math. Soc. **133**(1):167–178.
