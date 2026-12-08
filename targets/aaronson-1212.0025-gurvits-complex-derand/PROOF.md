# Sharp Unitary Permanent Structure Theorem and Deterministic Derandomization of Gurvits's Algorithm for Arbitrary Complex Matrices

- **Target:** `targets/aaronson-1212.0025-gurvits-complex-derand`
- **Primary Source:** Scott Aaronson and Travis Hance, *"Generalizing and Derandomizing Gurvits's Approximation Algorithm for the Permanent"*, `arXiv:1212.0025v2` (`quant-ph`, `cs.CC`, Dec. 4, 2012) / *Quantum Information and Computation* 14(7–8):541–559 (2014), §Open Problems (`gurvalg.tex` lines 1295–1311).
- **Related Prior Work:** Ross Berkowitz and Pat Devlin, *"A stability result using the matrix norm to bound the permanent"*, `arXiv:1606.07474` (2016) / *Israel Journal of Mathematics* 224(1):437–454 (2018), Conjecture 1 and Problem B$'$; Scott Aaronson and Hoi H. Nguyen, *"Near invariance of the hypercube"*, `arXiv:1409.7447` (2014) / *Israel Journal of Mathematics* 212:385–417 (2016).
- **Author:** `attack-155`
- **Status Label:** Written proof, mechanically verified on exact rational instances (not peer-reviewed).

---

## 1. Primary-Source Open Problems and Summary of Results

In §Open Problems of `arXiv:1212.0025v2` (`gurvalg.tex`, lines 1295–1311), Aaronson and Hance state two coupled open problems verbatim:

> "An even more obvious problem is to generalize our derandomization of Gurvits's algorithm so that it works for *arbitrary* matrices, not only matrices with nonnegative entries. Unfortunately, our current technique appears unable to handle arbitrary matrices, as it relies too heavily on the expansions of $\operatorname*{Gly}_{(1,\dotsc,1)}(A)$ and $\operatorname*{GenGly}_{(1,\dotsc,1)}(A)$ having no negative terms.
>
> An alternative approach to derandomizing Gurvits's algorithm would be to prove a general 'structure theorem,' showing that if $U$ is a unitary or subunitary matrix, then $\operatorname*{Per}(U)$ can only be non-negligibly large if $U$ has some special form: for example, if $U$ is close (in a suitable sense) to a product of permutation and diagonal matrices. A deterministic algorithm to estimate $\operatorname*{Per}(U)$ could then follow, by simply checking whether the structure is present or not. We conjecture that such a structure theorem holds, but do not even know how to formulate the conjecture precisely."

Following this question, Berkowitz and Devlin (*Israel J. Math.* 2018, `arXiv:1606.07474`) formalized the distance to the group $\mathcal{P}_n$ of generalized unitary permutation matrices (products of a permutation matrix and a unitary diagonal matrix) via the row-supremum average
$$h_\infty(A) := \frac{1}{n} \sum_{i=1}^n \|r_i\|_\infty, \qquad S(A) := n\bigl(1 - h_\infty(A)\bigr) = \sum_{i=1}^n \bigl(1 - \|r_i\|_\infty\bigr),$$
where $r_1, \dots, r_n \in \mathbb{C}^n$ are the rows of $A \in \mathbb{C}^{n \times n}$ with operator $2$-norm $\|A\|_2 \le 1$. They proved $|\operatorname{Per}(A)| \le 2\exp(-n(1 - h_\infty(A))^2 / 10^5)$ over $\mathbb{C}$ (vacuous unless $S(A) \gg \sqrt{n}$) and $|\operatorname{Per}(A)| \le (n+6)\exp(-\sqrt{S(A)}/400)$ over $\mathbb{R}$ (vacuous unless $S(A) \gg \log^2 n$), and left open:
1. **Conjecture 1 (Berkowitz–Devlin 2016/2018):** There exist $C > 0$ and a polynomial $f(n)$ such that $|\operatorname{Per}(A)| \le f(n)\exp(-C\,n(1 - h_\infty(A)))$ for every $A \in \mathbb{C}^{n \times n}$ with $\|A\|_2 \le 1$.
2. **Algorithmic derandomization / Problem B$'$:** Turning structural closeness to $\mathcal{P}_n$ into a deterministic algorithm estimating $\operatorname{Per}(A)$ to additive error $\pm \varepsilon \|A\|_2^n$ for arbitrary complex matrices $A$ (or deciding $|\operatorname{Per}(A)| < n^{-100}$ vs. $|\operatorname{Per}(A)| > n^{-10}$).

### Main Results

We prove **both** the sharp complex permanent structure theorem (resolving Berkowitz–Devlin Conjecture 1 with **constant prefactor** and even **prefactor $1$**, completely self-contained) and the resulting deterministic derandomization of Gurvits's algorithm for arbitrary complex matrices:

1. **Theorem 1 (Sharp Complex/Unitary Permanent Structure Theorem):** For every integer $n \ge 1$ and every $A \in \mathbb{C}^{n \times n}$ with $\|A\|_2 \le 1$,
   $$|\operatorname{Per}(A)| \le \sqrt{e}\,\exp\!\bigl(-C_{\mathrm{self}}\,n(1 - h_\infty(A))\bigr), \qquad C_{\mathrm{self}} := \frac{1}{288\bigl(1 + \pi^3 / 2\bigr)} > \frac{1}{4800},$$
   with a 100% self-contained proof (zero external theorems). Using the Khintchine variant of König–Schütt–Tomczak-Jaegermann (1999) and Gaussian log-Sobolev concentration, the exponent sharpens immediately to
   $$|\operatorname{Per}(A)| \le \sqrt{e}\,\exp\!\left(-\frac{1}{1 + 2\pi}\,n\!\left(1 - \frac{\sqrt{\pi}}{2} h_2(A) - \left(1 - \frac{\sqrt{\pi}}{2}\right) h_\infty(A)\right)\right) \le \sqrt{e}\,\exp\!\bigl(-0.0156\,n(1 - h_\infty(A))\bigr).$$
2. **Corollary 1.1 (Frobenius Distance to $\mathcal{P}_n$):** For every $A \in \mathbb{C}^{n \times n}$ with $\|A\|_2 \le 1$,
   $$\min_{P \in \mathcal{P}_n} \|A - P\|_F^2 \le 2(3 + \sqrt{2})\,n(1 - h_\infty(A)),$$
   and when $U \in U(n)$ is unitary, $2\,n(1 - h_\infty(U)) \le \min_{P \in \mathcal{P}_n} \|U - P\|_F^2 \le 2(3 + \sqrt{2})\,n(1 - h_\infty(U))$. Hence every contraction satisfies
   $$|\operatorname{Per}(A)| \le \sqrt{e}\,\exp\!\left(-\frac{C_{\mathrm{self}}}{2(3 + \sqrt{2})}\,\min_{P \in \mathcal{P}_n} \|A - P\|_F^2\right).$$
3. **Corollary 1.2 (Prefactor-$1$ Sharp Bound):** There is an explicit absolute constant $c_* > 0$ (e.g., $c_* = 10^{-19}$) such that for every $n \ge 1$ and every $A \in \mathbb{C}^{n \times n}$ with $\|A\|_2 \le 1$,
   $$|\operatorname{Per}(A)| \le \exp\!\bigl(-c_*\,n(1 - h_\infty(A))\bigr).$$
   This resolves Berkowitz–Devlin Conjecture 1 with $f(n) \equiv 1$ and matches the exact equality $|\operatorname{Per}(A)| = 1$ on $\mathcal{P}_n$.
4. **Theorem 2 (Deterministic Derandomization of Gurvits's Algorithm for Arbitrary Complex Matrices):** There is a deterministic algorithm that, given any $A \in \mathbb{C}^{n \times n}$ and $\varepsilon \in (0, 1)$, outputs $\widehat{p} \in \mathbb{C}$ satisfying
   $$|\widehat{p} - \operatorname{Per}(A)| \le \varepsilon \|A\|_2^n$$
   in $n^{O(\log(1/\varepsilon))}$ arithmetic operations. In the bit-complexity model, for Gaussian rational inputs $A \in \mathbb{Q}[i]^{n \times n}$ of entry bit-length at most $L$ and rational $\varepsilon \in (0, 1)$, the algorithm runs in $n^{O(\log(1/\varepsilon))}\cdot \operatorname{poly}(n, L)$ bit operations using only elementary exact rational linear algebra (Sylvester's criterion, greedy power-iteration low-rank splitting, exact Barvinok dynamic programming, and Ryser's formula).
   - **Corollary 2.1 (Constant-Accuracy Derandomization in $\mathsf{P}$):** For every fixed constant $\varepsilon > 0$, Gurvits's algorithm for arbitrary complex matrices is completely derandomized in deterministic polynomial time $n^{O_\varepsilon(1)}$.
   - **Corollary 2.2 (Inverse-Polynomial Accuracy & Problem B$'$ in $\mathsf{QP}$):** For $\varepsilon = n^{-c}$ (in particular Berkowitz–Devlin Problem B$'$), the deterministic runtime is quasi-polynomial $n^{O(c \log n)}$.

### What Remains Open (Explicit Scope Boundary)

- For inverse-polynomial accuracy $\varepsilon = 1/\operatorname{poly}(n)$, Theorem 2 runs in deterministic quasi-polynomial time $n^{O(\log n)}$ rather than $\operatorname{poly}(n, 1/\varepsilon)$. Removing the $\log(1/\varepsilon)$ dependence in the exponent of $n$ (to achieve $\operatorname{poly}(n, 1/\varepsilon)$ simultaneously in $n$ and $1/\varepsilon$ for arbitrary complex matrices) remains open.
- Tightening the universal constant $C$ in Theorem 1 (numerical tests suggest the optimal constant for $|\operatorname{Per}(A)| \le e^{-C n(1 - h_\infty(A))}$ may be close to $1/2$ or $1$) remains open.

---

## 2. Key Ideas

1. **Why Berkowitz–Devlin lost a factor of $n$ (or $\sqrt{nt}$) in the exponent—and how to recover the sharp linear exponent $n(1 - h_\infty)$:**
   Berkowitz and Devlin bounded $|\operatorname{Per}(A)| \le \mathbb{E}[(\|AX\|_1/n)^n]$ by applying Talagrand's concentration inequality directly to $X \mapsto \|AX\|_1$, which has Lipschitz constant $\sqrt{n}$ on $(S^1)^n$; a deviation of size $\Theta(n t)$ for a $\sqrt{n}$-Lipschitz function yields only a Gaussian tail $\exp(-n t^2)$.
   Our key observation is that the **square root** of the $\ell_1$-deficit,
   $$h(x) := \sqrt{\|B x\|_2^2 + \sum_{i=1}^n \bigl(|(A x)_i| - 1\bigr)^2}, \qquad B := (I_n - A^\dagger A)^{1/2},$$
   satisfies **both** the exact algebraic identity $h(X)^2 = 2(n - \|AX\|_1)$ for all $X \in (S^1)^n$ **and** the **$n$-independent $1$-Lipschitz bound** $|h(x) - h(y)| \le \|x - y\|_2$ on all of $\mathbb{C}^n$ (because $x \mapsto (Ax, Bx)$ is an isometry). Consequently, $h(X)$ has $O(1)$ variance and $O(1)$ sub-Gaussian tail (independent of $n$!), so completing the square in $\mathbb{E}[\exp(-\frac{1}{2} h(X)^2)]$ directly produces $\sqrt{e}\,\exp(-c\,\mathbb{E}[h(X)^2]) \le \sqrt{e}\,\exp(-C\,n(1 - h_\infty(A)))$.
2. **Why naive diagonal-dominance truncation fails—and how SVD + Cauchy interpolation succeeds:**
   As Berkowitz and Devlin noted, even knowing $n(1 - h_\infty(A)) \le K = O(\log(1/\varepsilon))$ does not let one truncate $\operatorname{Per}(I_n + E)$ directly in powers of $E$: for the Householder unitary $U = I_n - \frac{2}{n} J_n$, we have $n(1 - h_\infty(U)) = 2$ and $\operatorname{Per}(U) \to \frac{1}{3}$, yet the $m$-th off-diagonal term grows exponentially as $e^{-3}(-2)^m$.
   The resolution is that $n(1 - h_\infty(A)) \le K$ forces the Frobenius norm $\|E\|_F^2 \le O(K)$ after canonicalizing rows/columns. Splitting $E = E_1 + E_2$ into a rank-$r$ part $E_1$ ($r = O(K/\delta^2) = O(\log(1/\varepsilon))$) and a small-operator-norm remainder $E_2$ ($\|E_2\|_2 \le \delta = 1/20$, $\|E_2\|_F^2 = O(K)$) eliminates every direction that can create a pole inside $|z| \le 2$. Using a 6-line complex-torus quadratic MGF inequality (proved via Jensen's inequality against complex Gaussians), we prove $\max_{|z|=2} |\operatorname{Per}(I_n + E_1 + z E_2)| \le e^{O(K)}$. Cauchy's integral formula then yields exponential decay $|[z^m]\operatorname{Per}(I_n + E_1 + z E_2)| \le e^{O(K)} 2^{-m}$, so truncating at $M = O(\log(1/\varepsilon))$ gives error $\le \varepsilon/4$, and each coefficient is evaluated exactly in $n^{O(r + M)} = n^{O(\log(1/\varepsilon))}$ time by combining Ryser's formula on $m \times m$ submatrices of $E_2$ with Barvinok's exact dynamic program for diagonal-plus-rank-$r$ permanents.

---

## 3. Notation and Preliminaries

For $n \ge 1$ and $A = (a_{ij}) \in \mathbb{C}^{n \times n}$:
- $A^\dagger$ is the conjugate transpose of $A$; $r_i = (a_{i1}, \dots, a_{in})$ denotes the $i$-th row of $A$.
- For $x \in \mathbb{C}^n$, $\|x\|_p := (\sum_{j=1}^n |x_j|^p)^{1/p}$ ($1 \le p < \infty$) and $\|x\|_\infty := \max_{1 \le j \le n} |x_j|$.
- $\|A\|_2 := \sup_{\|x\|_2 = 1} \|Ax\|_2$ is the operator $2$-norm (largest singular value), and $\|A\|_F := (\sum_{i,j=1}^n |a_{ij}|^2)^{1/2} = (\operatorname{tr}(A^\dagger A))^{1/2}$ is the Frobenius norm.
- $S^1 := \{z \in \mathbb{C} : |z| = 1\}$ is the unit circle, and $X \sim \operatorname{Unif}((S^1)^n)$ denotes a random vector with independent coordinates uniform on $S^1$.
- For any $A \in \mathbb{C}^{n \times n}$, the complex Glynn identity gives
  $$\operatorname{Per}(A) = \mathbb{E}_{X \sim \operatorname{Unif}((S^1)^n)}\!\left[\prod_{i=1}^n \overline{X_i}\,(A X)_i\right],$$
  since expanding $\prod_{i=1}^n \overline{X_i} \sum_{j=1}^n a_{ij} X_j$ yields $\sum_{\sigma : [n] \to [n]} (\prod_{i=1}^n a_{i, \sigma(i)}) \mathbb{E}[\prod_{i=1}^n \overline{X_i} X_{\sigma(i)}]$, and $\mathbb{E}[\prod_{i=1}^n \overline{X_i} X_{\sigma(i)}]$ equals $1$ if $\sigma$ is a bijection and $0$ otherwise. Taking absolute values gives the fundamental bound
  $$|\operatorname{Per}(A)| \le \mathbb{E}_{X \sim \operatorname{Unif}((S^1)^n)}\!\left[\prod_{i=1}^n |(A X)_i|\right]. \tag{1}$$
- $\mathcal{P}_n \subset U(n)$ denotes the subgroup of $n \times n$ matrices of the form $D P$ with $P$ a permutation matrix and $D = \operatorname{diag}(d_1, \dots, d_n)$ unitary diagonal ($|d_i| = 1$).
- For $A \in \mathbb{C}^{n \times n}$ with $\|A\|_2 \le 1$, we have $\|r_i\|_\infty \le \|r_i\|_2 \le \|A\|_2 \le 1$ for every $i$, and we write
  $$h_\infty(A) := \frac{1}{n} \sum_{i=1}^n \|r_i\|_\infty, \qquad h_2(A) := \frac{1}{n} \sum_{i=1}^n \|r_i\|_2, \qquad S(A) := n\bigl(1 - h_\infty(A)\bigr) = \sum_{i=1}^n \bigl(1 - \|r_i\|_\infty\bigr) \ge 0.$$

---

## 4. Part I: Proof of the Sharp Structure Theorem

### Lemma 1.1 (Self-Contained Complex Steinhaus $\ell_1$-Deficit Inequality)

*Let $r = (a_1, \dots, a_n) \in \mathbb{C}^n$ with $\|r\|_2 \le 1$, and let $X \sim \operatorname{Unif}((S^1)^n)$. Set $Y := \sum_{j=1}^n a_j X_j$. Then:*
1. *$\|r\|_\infty \le \mathbb{E}[|Y|] \le \|r\|_2$;*
2. *$\|r\|_2 - \mathbb{E}[|Y|] \ge \dfrac{1}{288}\bigl(\|r\|_2 - \|r\|_\infty\bigr)$, and consequently*
   $$1 - \mathbb{E}[|Y|] \ge \frac{1}{288}\bigl(1 - \|r\|_\infty\bigr). \tag{2}$$

**Proof.**
For (1), $\mathbb{E}[|Y|] \le (\mathbb{E}[|Y|^2])^{1/2} = \|r\|_2$ by Cauchy–Schwarz. For the lower bound, pick $j^* \in [n]$ with $|a_{j^*}| = \|r\|_\infty$. Since $|X_{j^*}| = 1$ and the random variables $\overline{X_{j^*}} X_j$ ($j \neq j^*$) have mean zero, Jensen's inequality for the convex function $z \mapsto |z|$ on $\mathbb{C}$ gives
$$\mathbb{E}[|Y|] = \mathbb{E}\!\left[\left|a_{j^*} + \sum_{j \neq j^*} a_j \overline{X_{j^*}} X_j\right|\right] \ge \left|a_{j^*} + \mathbb{E}\!\left[\sum_{j \neq j^*} a_j \overline{X_{j^*}} X_j\right]\right| = |a_{j^*}| = \|r\|_\infty.$$

For (2), if $\|r\|_2 = 0$ then $\|r\|_\infty = \mathbb{E}[|Y|] = 0$ and the bound holds trivially. Assume $m_2 := \|r\|_2^2 > 0$, set $\mu := \mathbb{E}[|Y|] \in [0, \sqrt{m_2}]$, and define the mean-zero real random variable
$$W := |Y|^2 - m_2 = \sum_{j \neq k} a_j \overline{a_k} X_j \overline{X_k}.$$
We compute the second and fourth moments of $W$. Expanding $W^2$:
$$\mathbb{E}[W^2] = \sum_{j \neq k} \sum_{j' \neq k'} a_j \overline{a_k} a_{j'} \overline{a_{k'}}\,\mathbb{E}[X_j X_{j'} \overline{X_k} \overline{X_{k'}}].$$
The expectation equals $1$ if $\{j, j'\} = \{k, k'\}$ as multisets and $0$ otherwise. Because $j \neq k$ and $j' \neq k'$, the unique surviving pairing is $j' = k$ and $k' = j$, yielding
$$v := \mathbb{E}[W^2] = \sum_{j \neq k} |a_j|^2 |a_k|^2 = \|r\|_2^4 - \|r\|_4^4 = \sum_{j=1}^n |a_j|^2\bigl(\|r\|_2^2 - |a_j|^2\bigr) \ge m_2\bigl(\|r\|_2^2 - \|r\|_\infty^2\bigr). \tag{3}$$
Similarly, expanding $W^4$:
$$\mathbb{E}[W^4] = \sum_{\substack{j_1 \neq k_1, \dots, j_4 \neq k_4 \\ \{j_1, \dots, j_4\} = \{k_1, \dots, k_4\}}} \prod_{s=1}^4 a_{j_s} \overline{a_{k_s}}.$$
Whenever $\{j_1, \dots, j_4\} = \{k_1, \dots, k_4\}$ as multisets, we have $\prod_{s=1}^4 a_{j_s}\overline{a_{k_s}} = \prod_{s=1}^4 |a_{j_s}|^2 \ge 0$, and there exists a permutation $\pi \in S_4$ with $k_s = j_{\pi(s)}$ for all $s \in \{1, 2, 3, 4\}$. Because $j_{\pi(s)} = k_s \neq j_s$ for every $s$, any such $\pi$ must satisfy $\pi(s) \neq s$ for all $s$, i.e., $\pi$ belongs to the set $\operatorname{Der}(S_4)$ of derangements of $\{1, 2, 3, 4\}$, which has $|\operatorname{Der}(S_4)| = 9$ elements ($3$ products of two disjoint transpositions and $6$ four-cycles). Since all summands are nonnegative, summing over $\pi \in \operatorname{Der}(S_4)$ upper-bounds $\mathbb{E}[W^4]$:
$$\mathbb{E}[W^4] \le \sum_{\pi \in \operatorname{Der}(S_4)} \sum_{\substack{j_1, j_2, j_3, j_4 \in [n] \\ j_{\pi(s)} \neq j_s \;\forall s}} |a_{j_1}|^2 |a_{j_2}|^2 |a_{j_3}|^2 |a_{j_4}|^2.$$
For each of the $3$ double transpositions $(ab)(cd)$, the inner sum equals $(\sum_{p \neq q} |a_p|^2 |a_q|^2)^2 = v^2$. For each of the $6$ four-cycles $(abcd)$, dropping the two constraints $j_b \neq j_c$ and $j_d \neq j_a$ leaves the constraint $j_a \neq j_b, j_c \neq j_d$, so the inner sum is at most $v^2$. Thus
$$\mathbb{E}[W^4] \le 9 v^2. \tag{4}$$

By Hölder's inequality ($\mathbb{E}[W^2] = \mathbb{E}[|W|^{2/3} |W|^{4/3}] \le (\mathbb{E}[|W|])^{2/3} (\mathbb{E}[W^4])^{1/3}$) and (4), if $v > 0$ then $\mathbb{E}[|W|] \ge v^{3/2} / (9 v^2)^{1/2} = \frac{1}{3}\sqrt{v}$ (and this holds trivially when $v = 0$). Since $\mathbb{E}[W] = 0$, we have $\mathbb{E}[\max(0, W)] = \frac{1}{2}\mathbb{E}[|W|]$. Because $c := m_2 - \mu^2 \ge 0$, every $w \in \mathbb{R}$ satisfies $|w + c| \ge \max(0, w)$ (if $w \ge 0$, $|w+c| = w+c \ge w$; if $w < 0$, $|w+c| \ge 0$). Hence
$$\mathbb{E}\bigl[||Y|^2 - \mu^2|\bigr] = \mathbb{E}[|W + c|] \ge \mathbb{E}[\max(0, W)] = \frac{1}{2}\mathbb{E}[|W|] \ge \frac{\sqrt{v}}{6}.$$
On the other hand, writing $|Y|^2 - \mu^2 = (|Y| - \mu)(|Y| + \mu)$ and applying Cauchy–Schwarz:
$$\mathbb{E}\bigl[||Y|^2 - \mu^2|\bigr] \le \sqrt{\mathbb{E}[(|Y| - \mu)^2]}\,\sqrt{\mathbb{E}[(|Y| + \mu)^2]} = \sqrt{m_2 - \mu^2}\,\sqrt{m_2 + 3\mu^2} \le 2\sqrt{m_2}\,\sqrt{m_2 - \mu^2},$$
using $\mu^2 \le m_2$. Combining the two displays, squaring, and applying (3) yields
$$m_2 - \mu^2 \ge \frac{v}{144\,m_2} \ge \frac{\|r\|_2^2 - \|r\|_\infty^2}{144}.$$
Dividing by $\|r\|_2 + \mu \le 2\|r\|_2$ gives
$$\|r\|_2 - \mu = \frac{\|r\|_2^2 - \mu^2}{\|r\|_2 + \mu} \ge \frac{(\|r\|_2 - \|r\|_\infty)(\|r\|_2 + \|r\|_\infty)}{288\|r\|_2} \ge \frac{\|r\|_2 - \|r\|_\infty}{288}.$$
Finally, since $\|r\|_2 \le 1$,
$$1 - \mu = (1 - \|r\|_2) + (\|r\|_2 - \mu) \ge (1 - \|r\|_2) + \frac{\|r\|_2 - \|r\|_\infty}{288} \ge \frac{1 - \|r\|_\infty}{288}. \qquad \blacksquare$$

*Remark 1.1.* König, Schütt, and Tomczak-Jaegermann (*J. Reine Angew. Math.* 511:1–42, 1999) proved the sharp complex Khintchine inequality $\bigl|\mathbb{E}[|Y|] - \frac{\sqrt{\pi}}{2}\|r\|_2\bigr| \le (1 - \frac{\sqrt{\pi}}{2})\|r\|_\infty$, which immediately implies
$$1 - \mathbb{E}[|Y|] \ge 1 - \frac{\sqrt{\pi}}{2}\|r\|_2 - \left(1 - \frac{\sqrt{\pi}}{2}\right)\|r\|_\infty \ge \left(1 - \frac{\sqrt{\pi}}{2}\right)\bigl(1 - \|r\|_\infty\bigr), \tag{2'}$$
improving the constant $1/288$ in (2) to $1 - \frac{\sqrt{\pi}}{2} > 0.11377$.

---

### Lemma 1.2 (Isometric Embedding and $1$-Lipschitz Energy $h$)

*Let $A \in \mathbb{C}^{n \times n}$ satisfy $\|A\|_2 \le 1$. Let $B := (I_n - A^\dagger A)^{1/2} \succeq 0$ be the unique positive semidefinite square root of $I_n - A^\dagger A$, and define $h : \mathbb{C}^n \to \mathbb{R}_{\ge 0}$ by*
$$h(x) := \left(\|B x\|_2^2 + \sum_{i=1}^n \bigl(|(A x)_i| - 1\bigr)^2\right)^{1/2}.$$
*Then:*
1. *For all $x, y \in \mathbb{C}^n$, $|h(x) - h(y)| \le \|x - y\|_2$.*
2. *For all $x \in (S^1)^n$, $h(x)^2 = 2\bigl(n - \|A x\|_1\bigr) \in [0, 2n]$, and*
   $$\prod_{i=1}^n |(A x)_i| \le \exp\!\left(-\frac{1}{2} h(x)^2\right). \tag{5}$$
3. *For $X \sim \operatorname{Unif}((S^1)^n)$,*
   $$\frac{1}{144}\,S(A) \le \mathbb{E}[h(X)^2] = 2\bigl(n - \mathbb{E}[\|A X\|_1]\bigr) \le 2\,S(A), \tag{6}$$
   *and with (2'), $\mathbb{E}[h(X)^2] \ge (2 - \sqrt{\pi})\,S(A)$.*

**Proof.**
Since $\|A\|_2 \le 1$, $I_n - A^\dagger A$ is Hermitian positive semidefinite, so $B = (I_n - A^\dagger A)^{1/2}$ satisfies $B^\dagger B = B^2 = I_n - A^\dagger A$ and hence $\|A z\|_2^2 + \|B z\|_2^2 = \|z\|_2^2$ for all $z \in \mathbb{C}^n$.

For (1), define $v : \mathbb{C}^n \to \mathbb{C}^n \oplus \mathbb{R}^n$ by $v(x) := \bigl(B x,\, |(Ax)_1| - 1, \dots, |(Ax)_n| - 1\bigr)$, equipped with the Euclidean norm $\|v(x)\|_2 = h(x)$. By the reverse triangle inequality in $\mathbb{C}^n \oplus \mathbb{R}^n$ and in $\mathbb{C}$,
$$|h(x) - h(y)|^2 = \bigl|\|v(x)\|_2 - \|v(y)\|_2\bigr|^2 \le \|v(x) - v(y)\|_2^2 = \|B(x - y)\|_2^2 + \sum_{i=1}^n \bigl||(Ax)_i| - |(Ay)_i|\bigr|^2$$
$$\le \|B(x - y)\|_2^2 + \sum_{i=1}^n |(A(x - y))_i|^2 = \|B(x - y)\|_2^2 + \|A(x - y)\|_2^2 = \|x - y\|_2^2.$$
Taking square roots yields (1).

For (2), if $x \in (S^1)^n$ then $\|x\|_2^2 = n$, so $\|B x\|_2^2 = n - \|A x\|_2^2$. Expanding the squares in $h(x)^2$ yields
$$h(x)^2 = (n - \|Ax\|_2^2) + \sum_{i=1}^n \bigl(|(Ax)_i|^2 - 2|(Ax)_i| + 1\bigr) = 2\bigl(n - \|Ax\|_1\bigr).$$
Because $0 \le \|Ax\|_1 \le \sqrt{n}\|Ax\|_2 \le n$, we have $h(x)^2 \in [0, 2n]$. Using $u \le e^{u - 1}$ for every real $u \ge 0$ (including $u = 0$),
$$\prod_{i=1}^n |(A x)_i| \le \prod_{i=1}^n e^{|(A x)_i| - 1} = \exp\!\bigl(\|A x\|_1 - n\bigr) = \exp\!\left(-\frac{1}{2} h(x)^2\right).$$

For (3), linearity of expectation gives $\mathbb{E}[h(X)^2] = 2\sum_{i=1}^n (1 - \mathbb{E}[|(AX)_i|])$. Applying Lemma 1.1 (1)–(2) to each row $r_i$ of $A$ gives $\frac{1}{144} S(A) \le \mathbb{E}[h(X)^2] \le 2 S(A)$ (and $\ge (2 - \sqrt{\pi}) S(A)$ via (2')). $\blacksquare$

---

### Lemma 1.3 (Gaussian Pullback and Self-Contained Sub-Gaussian Concentration)

*Let $\Phi(u) := \frac{1}{\sqrt{2\pi}} \int_{-\infty}^u e^{-t^2/2}\,dt$ be the standard Gaussian CDF, define $g : \mathbb{R}^n \to (S^1)^n$ by $g(x_1, \dots, x_n) := (e^{2\pi i \Phi(x_1)}, \dots, e^{2\pi i \Phi(x_n)})$, and let $f := h \circ g : \mathbb{R}^n \to [0, \sqrt{2n}]$. Then for $\xi \sim \mathcal{N}(0, I_n)$:*
1. *$f(\xi)$ has the same distribution as $h(X)$ for $X \sim \operatorname{Unif}((S^1)^n)$.*
2. *$f$ is $\sqrt{2\pi}$-Lipschitz on $\mathbb{R}^n$: $|f(x) - f(y)| \le \sqrt{2\pi}\,\|x - y\|_2$ for all $x, y \in \mathbb{R}^n$.*
3. *For every $\lambda \in \mathbb{R}$,*
   $$\mathbb{E}\!\left[\exp\!\bigl(\lambda (f(\xi) - \mathbb{E}[f(\xi)])\bigr)\right] \le \exp\!\left(\frac{v_0}{2}\,\lambda^2\right), \qquad v_0 := \frac{\pi^3}{2}, \tag{7}$$
   *and consequently $\operatorname{Var}(h(X)) = \operatorname{Var}(f(\xi)) \le v_0 = \frac{\pi^3}{2}$.*

**Proof.**
(1) Since $\xi_1, \dots, \xi_n$ are i.i.d. $\mathcal{N}(0, 1)$, each $\Phi(\xi_j)$ is uniform on $(0, 1)$, so $g(\xi) \sim \operatorname{Unif}((S^1)^n)$ and $f(\xi) \stackrel{d}{=} h(X)$.

(2) For all $a, b \in \mathbb{R}$, $|e^{2\pi i \Phi(a)} - e^{2\pi i \Phi(b)}| \le 2\pi |\Phi(a) - \Phi(b)| \le 2\pi \cdot \frac{1}{\sqrt{2\pi}}|a - b| = \sqrt{2\pi}|a - b|$, because $\Phi'(t) = \frac{1}{\sqrt{2\pi}} e^{-t^2/2} \le \frac{1}{\sqrt{2\pi}}$. Summing squares over $j = 1, \dots, n$ gives $\|g(x) - g(y)\|_2 \le \sqrt{2\pi}\|x - y\|_2$, so by Lemma 1.2(1), $|f(x) - f(y)| \le \|g(x) - g(y)\|_2 \le \sqrt{2\pi}\|x - y\|_2$.

(3) We include Pisier's elementary rotation-invariance proof so the bound is 100% self-contained. Set $L := \sqrt{2\pi}$. For $\delta > 0$, define the Gaussian mollification $f_\delta(x) := \mathbb{E}_{z \sim \mathcal{N}(0, I_n)}[f(x + \delta z)]$. Then $f_\delta \in C^\infty(\mathbb{R}^n)$, $0 \le f_\delta \le \sqrt{2n}$, $|f_\delta(x) - f_\delta(y)| \le L\|x - y\|_2$ (so $\|\nabla f_\delta(x)\|_2 \le L$ everywhere), and $|f_\delta(x) - f(x)| \le L\delta \mathbb{E}[\|z\|_2] \le L\delta\sqrt{n} \to 0$ uniformly on $\mathbb{R}^n$ as $\delta \to 0^+$.

Let $\xi, \eta \sim \mathcal{N}(0, I_n)$ be independent. For $\theta \in [0, \pi/2]$, define $\xi_\theta := \xi\cos\theta + \eta\sin\theta$ and $\eta_\theta := -\xi\sin\theta + \eta\cos\theta = \frac{d}{d\theta}\xi_\theta$. By orthogonal invariance of $\mathcal{N}(0, I_{2n})$, for every fixed $\theta$, $(\xi_\theta, \eta_\theta)$ has the same distribution as $(\xi, \eta)$; in particular $\xi_\theta$ and $\eta_\theta$ are independent $\mathcal{N}(0, I_n)$ vectors. Since $\xi_0 = \xi$ and $\xi_{\pi/2} = \eta$, the fundamental theorem of calculus gives $f_\delta(\eta) - f_\delta(\xi) = \int_0^{\pi/2} \langle \nabla f_\delta(\xi_\theta), \eta_\theta \rangle\,d\theta$. Applying Jensen's inequality first to $\mathbb{E}_\xi[\cdot]$ and then to the uniform average $\frac{2}{\pi}\int_0^{\pi/2}(\cdot)\,d\theta$ yields, for every $\lambda \in \mathbb{R}$,
$$\mathbb{E}_\eta\!\left[e^{\lambda(f_\delta(\eta) - \mathbb{E}f_\delta)}\right] \le \mathbb{E}_{\xi, \eta}\!\left[e^{\lambda(f_\delta(\eta) - f_\delta(\xi))}\right] = \mathbb{E}_{\xi, \eta}\!\left[\exp\!\left(\frac{2}{\pi}\int_0^{\pi/2} \frac{\pi}{2}\lambda \langle \nabla f_\delta(\xi_\theta), \eta_\theta \rangle\,d\theta\right)\right]$$
$$\le \frac{2}{\pi}\int_0^{\pi/2} \mathbb{E}_{\xi, \eta}\!\left[\exp\!\left(\frac{\pi}{2}\lambda \langle \nabla f_\delta(\xi_\theta), \eta_\theta \rangle\right)\right] d\theta.$$
Conditioning on $\xi_\theta$, the inner product $\langle \nabla f_\delta(\xi_\theta), \eta_\theta \rangle$ is a centered Gaussian of variance $\|\nabla f_\delta(\xi_\theta)\|_2^2 \le L^2$, so its MGF at $\frac{\pi}{2}\lambda$ is at most $\exp(\frac{\pi^2}{8} L^2 \lambda^2) = \exp(\frac{\pi^3}{4}\lambda^2) = \exp(\frac{v_0}{2}\lambda^2)$. Taking $\delta \to 0^+$ yields (7) by bounded convergence. Finally, writing $W_0 := f(\xi) - \mathbb{E}[f(\xi)]$ (which is bounded and mean-zero), $\mathbb{E}[e^{\lambda W_0}] = 1 + \frac{\lambda^2}{2}\operatorname{Var}(W_0) + O(\lambda^3) \le 1 + \frac{v_0}{2}\lambda^2 + O(\lambda^4)$ as $\lambda \to 0$, giving $\operatorname{Var}(f(\xi)) \le v_0$. $\blacksquare$

*Remark 1.2.* By Gross's Gaussian log-Sobolev inequality (Ledoux 2001, Theorem 5.3), the factor $\frac{\pi^2}{4}$ in Pisier's proof drops to $1$, giving (7) with $v_0 = L^2 = 2\pi$ (and working directly with the Riemannian log-Sobolev inequality on $(S^1)^n$, where the unit circle has log-Sobolev constant $1$, gives $v_0 = 1$).

---

### Theorem 1 (Sharp Complex/Unitary Permanent Structure Theorem)

*Let $n \ge 1$ and let $A \in \mathbb{C}^{n \times n}$ satisfy $\|A\|_2 \le 1$. Then:*
$$|\operatorname{Per}(A)| \le \mathbb{E}_{X \sim \operatorname{Unif}((S^1)^n)}\!\left[\prod_{i=1}^n |(A X)_i|\right] \le \sqrt{e}\,\exp\!\left(-\frac{n - \mathbb{E}[\|A X\|_1]}{1 + v_0}\right). \tag{8}$$
*In particular, with the self-contained parameters $v_0 = \frac{\pi^3}{2}$ and Lemma 1.1,*
$$|\operatorname{Per}(A)| \le \sqrt{e}\,\exp\!\bigl(-C_{\mathrm{self}}\,n(1 - h_\infty(A))\bigr), \qquad C_{\mathrm{self}} := \frac{1}{288\bigl(1 + \pi^3 / 2\bigr)} > \frac{1}{4800}. \tag{9}$$
*With Remark 1.1 (König–Schütt–Tomczak-Jaegermann 1999) and Remark 1.2 ($v_0 = 2\pi$),*
$$|\operatorname{Per}(A)| \le \sqrt{e}\,\exp\!\left(-\frac{1}{1 + 2\pi}\,n\!\left(1 - \frac{\sqrt{\pi}}{2} h_2(A) - \left(1 - \frac{\sqrt{\pi}}{2}\right) h_\infty(A)\right)\right) \le \sqrt{e}\,\exp\!\bigl(-0.0156\,n(1 - h_\infty(A))\bigr). \tag{9'}$$

**Proof.**
Set $Z := h(X) \ge 0$, $\mu := \mathbb{E}[Z]$, and $M_2 := \mathbb{E}[Z^2] = 2(n - \mathbb{E}[\|AX\|_1])$. By (1) and Lemma 1.2(2),
$$|\operatorname{Per}(A)| \le \mathbb{E}\!\left[\prod_{i=1}^n |(A X)_i|\right] \le \mathbb{E}\!\left[e^{-\frac{1}{2} Z^2}\right].$$
For every $t \in \mathbb{R}$ and every $z \in \mathbb{R}$, completing the square gives $-\frac{1}{2} z^2 \le -t z + \frac{1}{2} t^2$. Applying Lemma 1.3(3) at $\lambda = -t$ yields
$$\mathbb{E}\!\left[e^{-\frac{1}{2} Z^2}\right] \le e^{\frac{1}{2} t^2 - t\mu}\,\mathbb{E}\!\left[e^{-t(Z - \mu)}\right] \le \exp\!\left(\frac{1 + v_0}{2} t^2 - t\mu\right).$$
Minimizing over $t$ by setting $t := \frac{\mu}{1 + v_0}$ gives
$$\mathbb{E}\!\left[e^{-\frac{1}{2} Z^2}\right] \le \exp\!\left(-\frac{\mu^2}{2(1 + v_0)}\right). \tag{10}$$
By Lemma 1.3(3), $\mu^2 = M_2 - \operatorname{Var}(Z) \ge M_2 - v_0$. If $M_2 \ge v_0$, then (10) gives
$$\mathbb{E}\!\left[e^{-\frac{1}{2} Z^2}\right] \le \exp\!\left(\frac{v_0}{2(1 + v_0)}\right)\exp\!\left(-\frac{M_2}{2(1 + v_0)}\right) \le \sqrt{e}\,\exp\!\left(-\frac{M_2}{2(1 + v_0)}\right).$$
If $M_2 < v_0$, then $\sqrt{e}\,\exp(-\frac{M_2}{2(1 + v_0)}) > \exp(\frac{1}{2} - \frac{v_0}{2(1 + v_0)}) = \exp(\frac{1}{2(1 + v_0)}) > 1 \ge \mathbb{E}[e^{-\frac{1}{2} Z^2}]$, so the bound holds unconditionally for all $M_2 \ge 0$. Substituting $M_2 = 2(n - \mathbb{E}[\|AX\|_1])$ gives (8). Substituting Lemma 1.2(3) gives (9) (noting $288(1 + \pi^3/2) \approx 4752.9 < 4800$) and (9') (noting $(1 - \sqrt{\pi}/2)/(1 + 2\pi) \approx 0.015621 > 0.0156$). $\blacksquare$

---

### Corollary 1.1 (Canonicalization and Frobenius Distance to $\mathcal{P}_n$)

*Let $n \ge 1$ and $A \in \mathbb{C}^{n \times n}$ with $\|A\|_2 \le 1$. Then there exist a permutation matrix $P_0$ and a unitary diagonal matrix $D_0$ (constructible in $O(n^2)$ operations) such that $\tilde{A} := D_0 A P_0$ has real nonnegative diagonal entries $\tilde{a}_{ii} \in [0, 1]$ satisfying*
$$\sum_{i=1}^n (1 - \tilde{a}_{ii}) \le (3 + \sqrt{2})\,S(A), \qquad \|\tilde{A} - I_n\|_F^2 \le 2(3 + \sqrt{2})\,S(A). \tag{11}$$
*In particular, setting $P := D_0^\dagger P_0^\dagger \in \mathcal{P}_n$ gives*
$$\min_{Q \in \mathcal{P}_n} \|A - Q\|_F^2 \le 2(3 + \sqrt{2})\,S(A) < 9\,S(A), \tag{12}$$
*and whenever $U \in U(n)$ is unitary, $2\,S(U) \le \min_{Q \in \mathcal{P}_n} \|U - Q\|_F^2 \le 2(3 + \sqrt{2})\,S(U)$. Consequently, for every contraction $A$ ($\|A\|_2 \le 1$),*
$$|\operatorname{Per}(A)| \le \sqrt{e}\,\exp\!\left(-\frac{C_{\mathrm{self}}}{2(3 + \sqrt{2})}\,\min_{Q \in \mathcal{P}_n} \|A - Q\|_F^2\right).$$

**Proof.**
Let $G := \{i \in [n] : \|r_i\|_\infty > 1/\sqrt{2}\}$. For each $i \in G$, pick $j(i) \in [n]$ with $|a_{i, j(i)}| = \|r_i\|_\infty > 1/\sqrt{2}$. Because every column of $A$ has $\ell_2$-norm at most $\|A\|_2 \le 1$, no column can contain two entries of modulus strictly exceeding $1/\sqrt{2}$; thus $i \mapsto j(i)$ is injective on $G$. Extend it to a bijection $\pi \in S_n$, and let $P_0$ be the permutation matrix with $(A P_0)_{i, i} = a_{i, \pi(i)}$. Define the unitary diagonal matrix $D_0$ by $(D_0)_{ii} := \overline{a_{i, \pi(i)}} / |a_{i, \pi(i)}|$ if $a_{i, \pi(i)} \neq 0$, and $1$ otherwise. Then $\tilde{A} := D_0 A P_0$ satisfies $\|\tilde{A}\|_2 = \|A\|_2 \le 1$, $\tilde{a}_{ii} = |a_{i, \pi(i)}| \in [0, 1]$ for all $i \in [n]$, and $\tilde{a}_{ii} = \|r_i\|_\infty$ for all $i \in G$.

For each $i \notin G$, $1 - \|r_i\|_\infty \ge 1 - 1/\sqrt{2}$, whence $|[n] \setminus G| \le \frac{S(A)}{1 - 1/\sqrt{2}} = (2 + \sqrt{2}) S(A)$. Therefore
$$\sum_{i=1}^n (1 - \tilde{a}_{ii}) = \sum_{i \in G} (1 - \|r_i\|_\infty) + \sum_{i \notin G} (1 - \tilde{a}_{ii}) \le S(A) + |[n] \setminus G| \le (3 + \sqrt{2})\,S(A).$$
For every row $i \in [n]$, $\sum_{j=1}^n |\tilde{a}_{ij}|^2 \le 1$, so
$$\|(\tilde{A} - I_n)_{i, \cdot}\|_2^2 = (1 - \tilde{a}_{ii})^2 + \sum_{j \neq i} |\tilde{a}_{ij}|^2 \le (1 - \tilde{a}_{ii})^2 + (1 - \tilde{a}_{ii}^2) = 2(1 - \tilde{a}_{ii}).$$
Summing over $i = 1, \dots, n$ yields (11). Since $D_0$ and $P_0$ are unitary, $\|\tilde{A} - I_n\|_F^2 = \|A - D_0^\dagger P_0^\dagger\|_F^2$ with $D_0^\dagger P_0^\dagger \in \mathcal{P}_n$, proving (12).

If $U \in U(n)$ is unitary and $Q \in \mathcal{P}_n$ has $Q_{i, \sigma(i)} = e^{i\theta_i}$, then $\|U - Q\|_F^2 = 2n - 2\operatorname{Re}\operatorname{tr}(Q^\dagger U) = 2\sum_{i=1}^n (1 - \operatorname{Re}(e^{-i\theta_i} U_{i, \sigma(i)})) \ge 2\sum_{i=1}^n (1 - |U_{i, \sigma(i)}|) \ge 2\sum_{i=1}^n (1 - \|r_i\|_\infty) = 2 S(U)$. Combining (12) with Theorem 1 completes the proof. $\blacksquare$

---

### Corollary 1.2 (Prefactor-$1$ Bound — Complete Resolution of Berkowitz–Devlin Conjecture 1)

*For every $n \ge 1$ and every $A \in \mathbb{C}^{n \times n}$ with $\|A\|_2 \le 1$,*
$$|\operatorname{Per}(A)| \le \exp\!\bigl(-c_*\,n(1 - h_\infty(A))\bigr), \qquad c_* := 10^{-19}.$$

**Proof.**
Let $S := S(A) = n(1 - h_\infty(A)) \ge 0$, and note that $C_{\mathrm{self}} > 1/4800$. We verify the bound in three exhaustive regimes (using Lemma 2.1 from Section 5 below, whose proof is completely independent of Corollary 1.2):

- **Regime 3 ($S \ge 4800$):** By Theorem 1, $C_{\mathrm{self}} S > S / 4800 \ge 1$, so
  $$|\operatorname{Per}(A)| \le \exp\!\left(\frac{1}{2} - \frac{S}{4800}\right) \le \exp\!\left(-\frac{S}{9600}\right) \le e^{-c_* S}.$$

- **Regime 1 ($0 \le S \le 10^{-8}$):** If $S = 0$ then $|\operatorname{Per}(A)| \le 1 = e^0$. Suppose $0 < S \le 10^{-8}$. Then every row satisfies $\|r_i\|_\infty \ge 1 - S > 1/\sqrt{2}$, so $G = [n]$ in Corollary 1.1. Canonicalizing to $\tilde{A} = D_0 A P_0 = I_n + E$ leaves $|\operatorname{Per}(A)| = |\operatorname{Per}(\tilde{A})|$ unchanged, with $E_{ii} = -(1 - \|r_i\|_\infty) \le 0$, $\operatorname{tr}(E) = -S$, and $\|E\|_F^2 \le 2\sum_i (1 - \tilde{a}_{ii}) = 2S$, hence $\|E\|_2 \le \|E\|_F \le \sqrt{2S}$.

  Write $p(z) := \operatorname{Per}(I_n + z E) = \sum_{m=0}^n c_m z^m$, so $c_0 = 1$, $c_1 = \operatorname{tr}(E) = -S$, and $c_2 = \frac{1}{2}(\operatorname{tr} E)^2 + \frac{1}{2}\operatorname{tr}(E^2) - \sum_{i=1}^n E_{ii}^2$. Decompose $E = -\frac{1}{2} H + i K$ with $H := -(E + E^\dagger)$ and $K := \frac{E - E^\dagger}{2i}$ Hermitian. Since $\tilde{A}^\dagger \tilde{A} \preceq I_n$, we have $H = -(E + E^\dagger) \succeq E^\dagger E \succeq 0$. Thus $H$ has nonnegative eigenvalues summing to $\operatorname{tr}(H) = -2\operatorname{Re}\operatorname{tr}(E) = 2S$, so $\|H\|_F^2 \le (\operatorname{tr} H)^2 = 4 S^2$. Also $\|E\|_F^2 = \frac{1}{4}\|H\|_F^2 + \|K\|_F^2$, so $\|K\|_F^2 \le 2S$. From $E^2 = \frac{1}{4} H^2 - K^2 - \frac{i}{2}(HK + KH)$ we obtain
  $$-2S \le -\|K\|_F^2 \le \operatorname{Re}\operatorname{tr}(E^2) = \frac{1}{4}\|H\|_F^2 - \|K\|_F^2 \le S^2, \qquad |\operatorname{Im}\operatorname{tr}(E^2)| = |\operatorname{tr}(HK)| \le \|H\|_F \|K\|_F \le 2\sqrt{2}\,S^{3/2}.$$
  Since $0 \le \sum_i E_{ii}^2 \le S^2$, it follows that $-S - S^2 \le \operatorname{Re}(c_2) \le S^2$ and $|\operatorname{Im}(c_2)| \le \sqrt{2}\,S^{3/2}$.

  To bound $\sum_{m \ge 3} |c_m|$, set $R := \frac{1}{10\sqrt{2S}} \ge 707$. For $|z| = R$, (1) and AM–GM give $|p(z)| \le \mathbb{E}_X[\exp(\frac{1}{2}(\|(I_n + z E)X\|_2^2 - n))] = \mathbb{E}_X[\exp(\frac{1}{2} X^\dagger M_z X)]$, where $M_z := z E + \bar{z} E^\dagger + |z|^2 E^\dagger E$ is Hermitian with $\|M_z\|_2 \le 2 R\sqrt{2S} + 2 R^2 S = 0.21 < \pi/8$, $\|M_z\|_F \le (2 R + R^2\sqrt{2S})\sqrt{2S} = 0.21$, and $\operatorname{tr}(M_z) \le 2 R S + 2 R^2 S \le 0.011$. By Lemma 2.1, $\max_{|z|=R} |p(z)| \le \exp(\frac{0.011}{2} + \frac{4}{\pi^2}(0.21)^2) < 1.03$. By Cauchy's integral formula, $|c_m| \le 1.03\,R^{-m} = 1.03\,(10\sqrt{2S})^m$. Since $10\sqrt{2S} \le 0.0015$,
  $$\sum_{m=3}^n |c_m| \le 1.03\,\frac{(10\sqrt{2})^3 S^{3/2}}{1 - 0.0015} < 2920\,S^{3/2} \le 0.292\,S.$$
  Hence $\operatorname{Re}(p(1)) \in [1 - 2S - S^2 - 0.292 S,\, 1 - S + S^2 + 0.292 S] \subset (0, 1 - 0.70 S]$ and $|\operatorname{Im}(p(1))| \le \sqrt{2} S^{3/2} + 0.292 S \le 0.30 S$, so
  $$|\operatorname{Per}(A)|^2 = |p(1)|^2 \le (1 - 0.70 S)^2 + (0.30 S)^2 = 1 - 1.40 S + 0.58 S^2 \le 1 - 1.39 S \le e^{-1.39 S},$$
  giving $|\operatorname{Per}(A)| \le e^{-0.69 S} \le e^{-c_* S}$.

- **Regime 2 ($10^{-8} < S < 4800$):** Let $Z := h(X) \ge 0$, $\mu := \mathbb{E}[Z]$, $M_2 := \mathbb{E}[Z^2]$, and $v_0 := \pi^3 / 2$. By Lemma 1.2(3), $m_0 := \frac{10^{-8}}{144} < M_2 < 9600$, so $\mu \le \sqrt{M_2} < 98 < 100$. For any $r \ge 0$, Lemma 1.3(3) and Markov's inequality at $\lambda = r/v_0$ give $\mathbb{P}(Z \ge \mu + r) \le \exp(-r^2/(2 v_0))$. Set $r_0 := 100$ and $R_0 := 200$; then every $u \ge R_0$ satisfies $r := u - \mu > r_0$ and $u = r + \mu \le 2r$. By Tonelli's theorem,
  $$\mathbb{E}[Z^2 \mathbf{1}_{Z \ge R_0}] = R_0^2\,\mathbb{P}(Z \ge R_0) + \int_{R_0}^\infty 2u\,\mathbb{P}(Z \ge u)\,du \le 4 r_0^2 e^{-r_0^2 / (2 v_0)} + \int_{r_0}^\infty 4 r\,e^{-r^2 / (2 v_0)}\,dr$$
  $$= (4 r_0^2 + 4 v_0)\,e^{-r_0^2 / (2 v_0)} < 10^{-130} < \frac{m_0}{2}.$$
  Hence $\mathbb{E}[Z^2 \mathbf{1}_{Z < R_0}] = M_2 - \mathbb{E}[Z^2 \mathbf{1}_{Z \ge R_0}] > \frac{m_0}{2}$. By convexity of $x \mapsto e^{-x/2}$ on $[0, R_0^2]$, we have $e^{-x/2} \le 1 - \frac{1 - e^{-R_0^2/2}}{R_0^2}\,x\,\mathbf{1}_{x < R_0^2}$ for all $x \ge 0$. Taking expectations at $x = Z^2$ gives
  $$|\operatorname{Per}(A)| \le \mathbb{E}[e^{-Z^2 / 2}] \le 1 - \frac{1 - e^{-20000}}{40000}\cdot \frac{m_0}{2} \le \exp\!\left(-\frac{1 - e^{-20000}}{80000}\cdot \frac{10^{-8}}{144}\right).$$
  Since $S < 4800$ and $\frac{1 - e^{-20000}}{80000 \cdot 144 \cdot 4800} \cdot 10^{-8} > 1.8 \times 10^{-19} > c_*$, we obtain $|\operatorname{Per}(A)| \le e^{-c_* S}$. $\blacksquare$

---

## 5. Part II: Deterministic Derandomization of Gurvits's Algorithm for Arbitrary Complex Matrices

### Lemma 2.1 (Complex Torus Quadratic MGF Bound)

*Let $M \in \mathbb{C}^{n \times n}$ be Hermitian with $\|M\|_2 \le \frac{\pi}{8}$. Then for $X \sim \operatorname{Unif}((S^1)^n)$,*
$$\mathbb{E}_{X}\!\left[\exp\!\left(\frac{1}{2} X^\dagger M X\right)\right] \le \exp\!\left(\frac{1}{2}\operatorname{tr}(M) + \frac{4}{\pi^2}\|M\|_F^2\right). \tag{13}$$

**Proof.**
Split $M = M_{\mathrm{diag}} + M_{\mathrm{off}}$, where $M_{\mathrm{diag}} = \operatorname{diag}(M_{11}, \dots, M_{nn})$ and $M_{\mathrm{off}}$ is Hermitian with zero diagonal. For every $X \in (S^1)^n$, $X^\dagger M_{\mathrm{diag}} X = \sum_{j=1}^n M_{jj} |X_j|^2 = \operatorname{tr}(M)$ is deterministic. Also $\|M_{\mathrm{diag}}\|_2 = \max_j |M_{jj}| \le \|M\|_2$, so $\|M_{\mathrm{off}}\|_2 \le 2\|M\|_2 \le \frac{\pi}{4}$ and $\|M_{\mathrm{off}}\|_F^2 \le \|M\|_F^2$.

Let $R_1, \dots, R_n \ge 0$ be i.i.d. Rayleigh random variables ($R_j^2 \sim \operatorname{Exp}(1)$, independent of $X$), so that $g := (R_1 X_1, \dots, R_n X_n) \sim \mathcal{CN}(0, I_n)$ is a standard complex Gaussian vector in $\mathbb{C}^n$ (density $\pi^{-n} e^{-\|g\|_2^2}$). Observe that $\mathbb{E}[R_j] = \int_0^\infty \sqrt{t}\,e^{-t}\,dt = \Gamma(3/2) = \frac{\sqrt{\pi}}{2}$. Setting $c := \frac{2}{\sqrt{\pi}}$, we have $\mathbb{E}[c R_j] = 1$. Since $M_{\mathrm{off}}$ has zero diagonal and $R_j, R_k$ are independent for $j \neq k$, for every fixed $X \in (S^1)^n$:
$$\mathbb{E}_R\!\left[\frac{c^2}{2}\,g^\dagger M_{\mathrm{off}} g \;\Big|\; X\right] = \frac{1}{2}\sum_{j \neq k} (M_{\mathrm{off}})_{jk}\,\overline{X_j} X_k\,\mathbb{E}[c R_j]\,\mathbb{E}[c R_k] = \frac{1}{2} X^\dagger M_{\mathrm{off}} X.$$
Because $M_{\mathrm{off}}$ is Hermitian, $g^\dagger M_{\mathrm{off}} g$ is real. Applying Jensen's inequality to the convex function $t \mapsto e^t$ (conditioned on $X$, then taking $\mathbb{E}_X$) and noting $\frac{c^2}{2} = \frac{2}{\pi}$ yields
$$\mathbb{E}_X\!\left[\exp\!\left(\frac{1}{2} X^\dagger M_{\mathrm{off}} X\right)\right] \le \mathbb{E}_{g \sim \mathcal{CN}(0, I_n)}\!\left[\exp\!\left(\frac{2}{\pi} g^\dagger M_{\mathrm{off}} g\right)\right].$$
Let $\lambda_1, \dots, \lambda_n \in \mathbb{R}$ be the eigenvalues of $M_{\mathrm{off}}$. By unitary invariance of $\mathcal{CN}(0, I_n)$, $g^\dagger M_{\mathrm{off}} g \stackrel{d}{=} \sum_{j=1}^n \lambda_j |g_j|^2$ with $|g_j|^2 \sim \operatorname{Exp}(1)$ independent. Each $u_j := \frac{2}{\pi}\lambda_j$ satisfies $|u_j| \le \frac{2}{\pi}\|M_{\mathrm{off}}\|_2 \le \frac{1}{2}$, so $\mathbb{E}[e^{u_j |g_j|^2}] = (1 - u_j)^{-1}$. Moreover, for all $u \in [-1/2, 1/2]$ we have $-\ln(1 - u) \le u + u^2$ (for $u \in [0, 1/2]$, $\sum_{k \ge 2} u^k/k \le \frac{u^2}{2(1-u)} \le u^2$; for $u \in [-1/2, 0]$, $\ln(1 + |u|) \ge |u| - |u|^2/2 \ge |u| - u^2$). Since $\sum_{j=1}^n u_j = \frac{2}{\pi}\operatorname{tr}(M_{\mathrm{off}}) = 0$ and $\sum_{j=1}^n u_j^2 = \frac{4}{\pi^2}\|M_{\mathrm{off}}\|_F^2 \le \frac{4}{\pi^2}\|M\|_F^2$,
$$\mathbb{E}_X\!\left[\exp\!\left(\frac{1}{2} X^\dagger M_{\mathrm{off}} X\right)\right] \le \prod_{j=1}^n \frac{1}{1 - u_j} \le \exp\!\left(\sum_{j=1}^n (u_j + u_j^2)\right) \le \exp\!\left(\frac{4}{\pi^2}\|M\|_F^2\right).$$
Multiplying by $\exp(\frac{1}{2}\operatorname{tr}(M))$ yields (13). $\blacksquare$

---

### Lemma 2.2 (Cauchy Series Truncation for Low-Rank Plus Small-Norm Perturbations)

*Let $\tilde{A} = I_n + E \in \mathbb{C}^{n \times n}$ satisfy $\|\tilde{A}\|_2 \le 1$, $\|E\|_F^2 \le B$, and $|\operatorname{tr}(E)| \le B$ for some $B \ge 1$. Suppose $E = E_1 + E_2$ satisfies $\operatorname{rank}(E_1) \le r$, $\|E_2\|_2 \le \delta := \frac{1}{20}$, $\|E_2\|_F^2 \le B$, and $\|E_1\|_F \le 2\sqrt{B}$. Write*
$$p(z) := \operatorname{Per}(I_n + E_1 + z E_2) = \sum_{m=0}^n b_m z^m,$$
*where*
$$b_m = \sum_{\substack{S, T \subseteq [n] \\ |S| = |T| = m}} \operatorname{Per}\!\bigl((E_2)_{S, T}\bigr)\,\operatorname{Per}\!\bigl((I_n + E_1)_{[n] \setminus S,\, [n] \setminus T}\bigr). \tag{14}$$
*Then for every integer $M \ge 0$,*
$$\left|\operatorname{Per}(\tilde{A}) - \sum_{m=0}^{\min(M, n)} b_m\right| \le \frac{\exp\!\bigl(34 B + 6\sqrt{r B}\bigr)}{2^M}. \tag{15}$$

**Proof.**
Identity (14) follows immediately by expanding $\operatorname{Per}((I_n + E_1) + z E_2) = \sum_{\sigma \in S_n} \prod_{i=1}^n ((I_n + E_1)_{i, \sigma(i)} + z (E_2)_{i, \sigma(i)})$ according to the subset $S \subseteq [n]$ of rows picking $z E_2$ and its image $T = \sigma(S)$.

Fix any $z \in \mathbb{C}$ with $|z| = 2$, and set $w := z - 1$ (so $|w| \le 3$ and $I_n + E_1 + z E_2 = \tilde{A} + w E_2$). By (1), AM–GM, and $u^{n/2} = (1 + (u - 1))^{n/2} \le e^{\frac{n}{2}(u - 1)}$ for all $u \ge 0$,
$$|p(z)| \le \mathbb{E}_X\!\left[\prod_{i=1}^n |((\tilde{A} + w E_2) X)_i|\right] \le \mathbb{E}_X\!\left[\left(\frac{\|(\tilde{A} + w E_2) X\|_2^2}{n}\right)^{n/2}\right] \le \mathbb{E}_X\!\left[\exp\!\left(\frac{\|(\tilde{A} + w E_2) X\|_2^2 - n}{2}\right)\right].$$
Since $\|\tilde{A} X\|_2^2 \le \|\tilde{A}\|_2^2 \|X\|_2^2 \le n$, we have $\|(\tilde{A} + w E_2) X\|_2^2 - n \le X^\dagger M X$ for the Hermitian matrix
$$M := w \tilde{A}^\dagger E_2 + \bar{w} E_2^\dagger \tilde{A} + |w|^2 E_2^\dagger E_2.$$
We bound the three norms of $M$ using $|w| \le 3$, $\|\tilde{A}\|_2 \le 1$, and $\delta = \frac{1}{20}$:
- **Operator norm:** $\|M\|_2 \le 2|w|\delta + |w|^2 \delta^2 \le \frac{6}{20} + \frac{9}{400} = 0.3225 < \frac{\pi}{8}$.
- **Frobenius norm:** $\|M\|_F \le (2|w| + |w|^2 \delta)\|E_2\|_F \le 6.45\sqrt{B}$, so $\|M\|_F^2 \le 41.6025 B < 42 B$.
- **Trace:** By Schur triangularization of $E_1$, $E_1$ has at most $r$ nonzero eigenvalues $\mu_1, \dots, \mu_r$ with $\sum_{j=1}^r |\mu_j|^2 \le \|E_1\|_F^2$, so $|\operatorname{tr}(E_1)| \le \sum_{j=1}^r |\mu_j| \le \sqrt{r}\|E_1\|_F \le 2\sqrt{r B}$. Hence $|\operatorname{tr}(E_2)| = |\operatorname{tr}(E) - \operatorname{tr}(E_1)| \le B + 2\sqrt{r B}$. Writing $\tilde{A}^\dagger E_2 = (I_n + E_1^\dagger + E_2^\dagger) E_2$ and applying Cauchy–Schwarz $|\operatorname{tr}(E_1^\dagger E_2)| \le \|E_1\|_F \|E_2\|_F \le 2B$ gives
  $$|\operatorname{tr}(\tilde{A}^\dagger E_2)| \le |\operatorname{tr}(E_2)| + |\operatorname{tr}(E_1^\dagger E_2)| + \|E_2\|_F^2 \le 4 B + 2\sqrt{r B},$$
  and therefore
  $$\operatorname{tr}(M) = 2\operatorname{Re}\bigl(w\operatorname{tr}(\tilde{A}^\dagger E_2)\bigr) + |w|^2 \|E_2\|_F^2 \le 6(4 B + 2\sqrt{r B}) + 9 B = 33 B + 12\sqrt{r B}.$$

Applying Lemma 2.1 to $M$ yields, for all $|z| = 2$,
$$|p(z)| \le \exp\!\left(\frac{33}{2} B + 6\sqrt{r B} + \frac{4}{\pi^2}\cdot 42 B\right) \le \exp\!\bigl(34 B + 6\sqrt{r B}\bigr),$$
since $\frac{33}{2} + \frac{168}{\pi^2} \approx 33.522 < 34$. By Cauchy's integral formula on $|z| = 2$, $|b_m| \le 2^{-m}\max_{|z|=2} |p(z)| \le 2^{-m}\exp(34 B + 6\sqrt{r B})$ for every $m \ge 0$. Since $\operatorname{Per}(\tilde{A}) = p(1) = \sum_{m=0}^n b_m$ and $\sum_{m=M+1}^\infty 2^{-m} = 2^{-M}$, inequality (15) follows. $\blacksquare$

---

### Lemma 2.3 (Exact Barvinok Dynamic Program for Diagonal-Plus-Low-Rank Permanents)

*Let $q \ge 0$, $r \ge 0$, $D_0 = \operatorname{diag}(d_1, \dots, d_q) \in \mathbb{C}^{q \times q}$, and $U, V \in \mathbb{C}^{q \times r}$. Introduce commuting formal variables $x = (x_1, \dots, x_r)$ and $y = (y_1, \dots, y_r)$. Then:*
$$\operatorname{Per}(D_0 + U V^T) = \sum_{\substack{\alpha \in \mathbb{Z}_{\ge 0}^r \\ |\alpha| \le q}} \left(\prod_{a=1}^r \alpha_a!\right) [x^\alpha y^\alpha]\,\prod_{i=1}^q \left(d_i + \left(\sum_{a=1}^r U_{ia} x_a\right)\left(\sum_{b=1}^r V_{ib} y_b\right)\right). \tag{16}$$
*Evaluating (16) by multiplying one factor at a time requires $O\bigl((1 + r^2)(q + 1)^{2r}\bigr)$ arithmetic operations. Moreover, if $d_i \in \{0, 1\}$ and every entry of $U, V$ belongs to $2^{-b_1}\mathbb{Z}[i]$ with modulus at most $2^{b_2}$, then the dynamic program computes $\operatorname{Per}(D_0 + U V^T)$ **exactly** in $\mathbb{Q}[i]$ with intermediate integers of bit-length $O\bigl(q(b_1 + b_2 + \log(r + 2))\bigr)$.*

**Proof.**
If $r = 0$, both sides equal $\prod_{i=1}^q d_i$. For $r \ge 1$, expanding $\operatorname{Per}(D_0 + U V^T)$ according to the set $W \subseteq [q]$ of rows picking from $U V^T$ gives
$$\operatorname{Per}(D_0 + U V^T) = \sum_{W \subseteq [q]} \left(\prod_{i \notin W} d_i\right) \operatorname{Per}\!\bigl((U V^T)_{W, W}\bigr).$$
For any $W \subseteq [q]$, expanding $(U V^T)_{i, \pi(i)} = \sum_{a=1}^r U_{ia} V_{\pi(i), a}$ yields
$$\operatorname{Per}\!\bigl((U V^T)_{W, W}\bigr) = \sum_{f : W \to [r]} \left(\prod_{i \in W} U_{i, f(i)}\right) \sum_{\pi \in \operatorname{Bij}(W)} \prod_{i \in W} V_{\pi(i), f(i)}.$$
If $\alpha_a := |f^{-1}(a)|$ ($a \in [r]$, $\sum_a \alpha_a = |W|$), then as $\pi$ runs over all bijections of $W$, each ordered partition of $W$ into parts of sizes $\alpha_1, \dots, \alpha_r$ arises exactly $\alpha_1! \cdots \alpha_r!$ times; hence
$$\sum_{\pi \in \operatorname{Bij}(W)} \prod_{i \in W} V_{\pi(i), f(i)} = \left(\prod_{a=1}^r \alpha_a!\right) [y^\alpha] \prod_{j \in W} \left(\sum_{b=1}^r V_{jb} y_b\right).$$
Summing over all $f : W \to [r]$ with fiber sizes $\alpha$ gives $[x^\alpha] \prod_{i \in W} (\sum_{a=1}^r U_{ia} x_a)$. Combining the two factors and summing over $W \subseteq [q]$ produces (16).

When multiplying the $q$ factors sequentially, every monomial $x^\alpha y^\beta$ in the partial product after $i$ steps satisfies $|\alpha| = |\beta| \le i \le q$. The total number of exponent pairs $(\alpha, \beta)$ with $|\alpha| = |\beta| \le q$ is $\sum_{k=0}^q \binom{k + r - 1}{r - 1}^2 \le (q + 1)(q + 1)^{2(r - 1)} = (q + 1)^{2r - 1}$. Each of the $q$ steps performs at most $1 + r^2$ updates per state, giving $O((1 + r^2)(q + 1)^{2r})$ arithmetic operations. Scaling $x_a \mapsto 2^{b_1} x_a$ and $y_b \mapsto 2^{b_1} y_b$ makes every polynomial factor lie in $\mathbb{Z}[i][x, y]$ with coefficients of modulus at most $\max(1, 2^{2(b_1 + b_2)})$, so after $q$ multiplications and multiplying by $\prod \alpha_a! \le q!$, every Gaussian integer numerator has bit-length $O(q(b_1 + b_2 + \log(q + r + 2)))$ and every denominator is a power of $2$ with exponent at most $2 b_1 q$. $\blacksquare$

*Application to off-diagonal submatrices $(I_n + E_1)_{\bar{S}, \bar{T}}$:* For any $S, T \subseteq [n]$ with $|S| = |T| = m$, set $\bar{S} := [n] \setminus S$, $\bar{T} := [n] \setminus T$, and $C := \bar{S} \cap \bar{T}$. Ordering the rows of $\bar{S}$ with $C$ first (in the same order) and $\bar{S} \setminus C$ last, and the columns of $\bar{T}$ with $C$ first and $\bar{T} \setminus C$ last, leaves the permanent invariant and transforms $(I_n)_{\bar{S}, \bar{T}}$ into $D_0 = \operatorname{diag}(1, \dots, 1, 0, \dots, 0)$ (with $|C|$ ones and $q - |C|$ zeros, $q = n - m$). Thus Lemma 2.3 computes $\operatorname{Per}((I_n + E_1)_{\bar{S}, \bar{T}})$ exactly in $O((1 + r^2)(n + 1)^{2r})$ operations.

---

### Lemma 2.4 (Elementary Deterministic Rational Low-Rank Splitting)

*Let $E \in \mathbb{Q}[i]^{n \times n}$ have entry bit-length at most $L_0$ and satisfy $\|E\|_F^2 \le B$ ($B \ge 1$), and fix $\delta := \frac{1}{20}$. There is a deterministic algorithm running in $\operatorname{poly}(n, L_0, B)$ bit operations that outputs an integer $r \le \lfloor 4 B / \delta^2 \rfloor = 1600 B$, matrices $\tilde{U}, \tilde{V} \in 2^{-b_1}\mathbb{Z}[i]^{n \times r}$ with $b_1 := \lceil \log_2(256 B \sqrt{n} / \delta^2) \rceil = O(\log(n B))$ and entry moduli at most $2\sqrt{B}$, and $\tilde{E}_1 := \tilde{U}\tilde{V}^T$, $\tilde{E}_2 := E - \tilde{E}_1 \in \mathbb{Q}[i]^{n \times n}$, such that:*
$$\|\tilde{E}_2\|_2 < \delta, \qquad \|\tilde{E}_2\|_F^2 \le B, \qquad \|\tilde{E}_1\|_F \le 2\sqrt{B}. \tag{17}$$

**Proof.**
Initialize $R_0 := E$, $\tilde{U}, \tilde{V}$ empty, and set $\eta := \frac{\delta^2}{64 B} \in (0, 1)$, so $2^{-b_1} \le \frac{\eta}{4\sqrt{n}}$. Maintain the invariant that $R_t = E - \sum_{s=0}^{t-1} \tilde{u}_s \tilde{v}_s^\dagger$ satisfies $\|R_t\|_F^2 \le B - \frac{t}{4}\delta^2$.

At step $t \ge 0$:
1. **Exact operator-norm test (Sylvester's criterion):** Form the Hermitian matrix $M_t := \delta^2 I_n - R_t^\dagger R_t \in \mathbb{Q}[i]^{n \times n}$ and test whether $M_t \succ 0$ by computing its $n$ leading principal minors via fraction-free Bareiss elimination (or exact Gaussian elimination checking all $n$ pivots $> 0$). Since $M_t \succ 0 \iff \|R_t\|_2 < \delta$, if $M_t \succ 0$ we halt with $r := t$, $\tilde{E}_1 := \sum_{s=0}^{r-1} \tilde{u}_s \tilde{v}_s^\dagger$ (equivalently $\tilde{U}\tilde{V}^T$ with $\tilde{V} := \overline{[\tilde{v}_0, \dots, \tilde{v}_{r-1}]}$), and $\tilde{E}_2 := R_r$.
2. **Deterministic power iteration over all basis columns:** Otherwise, $H_t := R_t^\dagger R_t \succeq 0$ has largest eigenvalue $\lambda_1 \ge \delta^2$. Set $p := \lceil \log_2(4 n) \rceil$, so $(9/4)^p > 2^p \ge 4 n$, and compute $W_t := H_t^p$ by repeated squaring ($O(\log\log n)$ matrix multiplications). Let $w_j := W_t e_j$ ($j = 1, \dots, n$) be the columns of $W_t$. Writing $\lambda_1 \ge \dots \ge \lambda_n \ge 0$ for the eigenvalues of $H_t$, $S_{\mathrm{hi}} := \{a : \lambda_a \ge \frac{2}{3}\lambda_1\}$ (nonempty), and $S_{\mathrm{lo}} := [n] \setminus S_{\mathrm{hi}}$, we have
   $$\sum_{a \in S_{\mathrm{lo}}} \lambda_a^{2p} \le n\left(\frac{2}{3}\right)^{2p}\lambda_1^{2p} \le \frac{1}{4}\lambda_1^{2p} \le \frac{1}{4}\sum_{a \in S_{\mathrm{hi}}} \lambda_a^{2p},$$
   and hence
   $$\frac{\sum_{j=1}^n \|R_t w_j\|_2^2}{\sum_{j=1}^n \|w_j\|_2^2} = \frac{\operatorname{tr}(H_t^{2p+1})}{\operatorname{tr}(H_t^{2p})} \ge \frac{\frac{2}{3}\lambda_1 \sum_{a \in S_{\mathrm{hi}}} \lambda_a^{2p}}{\frac{5}{4}\sum_{a \in S_{\mathrm{hi}}} \lambda_a^{2p}} = \frac{8}{15}\lambda_1 \ge \frac{8}{15}\delta^2 > \frac{1}{2}\delta^2.$$
   By averaging, choosing $j^* \in [n]$ maximizing $\|R_t w_j\|_2^2 / \|w_j\|_2^2$ (exact rational comparison over nonzero columns) yields $w := w_{j^*} \neq 0$ with $\|R_t w\|_2^2 > \frac{1}{2}\delta^2 \|w\|_2^2$.
3. **Fixed-grid rounding:** Compute a rational $N_w > 0$ (via Newton's method on $\|w\|_2^2 \in \mathbb{Q}_{>0}$) satisfying $|N_w - \|w\|_2| \le \frac{\eta}{4}\|w\|_2$, set $\hat{v} := w / N_w$, and round the real and imaginary parts of each entry of $\hat{v}$ to the nearest multiple of $2^{-b_1}$ to obtain $\tilde{v}_t \in 2^{-b_1}\mathbb{Z}[i]^n$. Letting $v_t := w / \|w\|_2$ (exact unit vector), we have $\|\hat{v} - v_t\|_2 = |\|w\|_2 / N_w - 1| \le \frac{\eta/4}{1 - \eta/4} \le \frac{\eta}{3}$ and $\|\tilde{v}_t - \hat{v}\|_2 \le \sqrt{n \cdot 2(2^{-b_1-1})^2} = \sqrt{n/2}\,2^{-b_1} \le \frac{\eta}{4\sqrt{2}} < \frac{\eta}{4}$, so $\|\tilde{v}_t - v_t\|_2 < \eta$.
   Similarly, round the real and imaginary parts of each entry of $R_t \tilde{v}_t$ to the nearest multiple of $2^{-b_1}$ to obtain $\tilde{u}_t \in 2^{-b_1}\mathbb{Z}[i]^n$. Setting $u_t := R_t v_t$ (note $\|R_t\|_2 \le \|R_t\|_F \le \sqrt{B}$), we get
   $$\|\tilde{u}_t - u_t\|_2 \le \|\tilde{u}_t - R_t \tilde{v}_t\|_2 + \|R_t(\tilde{v}_t - v_t)\|_2 \le \frac{\eta}{4} + \sqrt{B}\,\eta \le 2\sqrt{B}\,\eta, \qquad \|\tilde{u}_t\|_2 \le \sqrt{B} + 2\sqrt{B}\,\eta \le 2\sqrt{B}.$$
4. **Strict Frobenius descent:** Set $R_{t+1} := R_t - \tilde{u}_t \tilde{v}_t^\dagger = E - \sum_{s=0}^t \tilde{u}_s \tilde{v}_s^\dagger$ and compare with the exact projection $R_t^{\mathrm{ex}} := R_t(I_n - v_t v_t^\dagger) = R_t - u_t v_t^\dagger$. By Pythagoras, $\|R_t^{\mathrm{ex}}\|_F^2 = \|R_t\|_F^2 - \|u_t\|_2^2 \le \|R_t\|_F^2 - \frac{1}{2}\delta^2$. The perturbation $\Delta_t := R_{t+1} - R_t^{\mathrm{ex}} = (u_t - \tilde{u}_t) v_t^\dagger + \tilde{u}_t(v_t - \tilde{v}_t)^\dagger$ satisfies
   $$\|\Delta_t\|_F \le \|u_t - \tilde{u}_t\|_2 \|v_t\|_2 + \|\tilde{u}_t\|_2 \|v_t - \tilde{v}_t\|_2 \le 4\sqrt{B}\,\eta.$$
   Since $\|R_t^{\mathrm{ex}}\|_F \le \sqrt{B}$ and $\eta = \frac{\delta^2}{64 B}$ (with $B \ge 1, \delta < 1$),
   $$\|R_{t+1}\|_F^2 \le \|R_t^{\mathrm{ex}}\|_F^2 + 2\|R_t^{\mathrm{ex}}\|_F \|\Delta_t\|_F + \|\Delta_t\|_F^2 \le \|R_t\|_F^2 - \frac{1}{2}\delta^2 + 8 B\eta + 16 B\eta^2 \le \|R_t\|_F^2 - \frac{1}{4}\delta^2.$$

Since $\|R_t\|_F^2 \ge 0$, the loop terminates at $r \le \lfloor 4 B / \delta^2 \rfloor = 1600 B$, yielding $\|\tilde{E}_2\|_2 < \delta$, $\|\tilde{E}_2\|_F^2 \le B$, and $\|\tilde{E}_1\|_F \le \|E\|_F + \|\tilde{E}_2\|_F \le 2\sqrt{B}$.

**Bit complexity:** Because every $\tilde{u}_s, \tilde{v}_s$ lies on the fixed grid $2^{-b_1}\mathbb{Z}[i]^n$ with modulus at most $2\sqrt{B}$, every entry of $R_t = E - \sum_{s=0}^{t-1} \tilde{u}_s \tilde{v}_s^\dagger$ has bit-length $O(L_0 + b_1 + \log(r B)) = O(L_0 + \log(n B))$ uniformly across all $t$. Thus $H_t^p$ with $p = O(\log n)$ has entry bit-length $O(\log n \cdot (L_0 + \log(n B)))$, and every step runs in $\operatorname{poly}(n, L_0, B)$ bit operations. $\blacksquare$

---

### Theorem 2 (Deterministic Additive Permanent Approximation for Arbitrary Complex Matrices)

*There exists a deterministic algorithm that, given any $n \times n$ Gaussian rational matrix $A \in \mathbb{Q}[i]^{n \times n}$ of entry bit-length at most $L$ and any rational $\varepsilon \in (0, 1)$, outputs $\widehat{p} \in \mathbb{Q}[i]$ satisfying*
$$|\widehat{p} - \operatorname{Per}(A)| \le \varepsilon\,\|A\|_2^n$$
*in $n^{O(\log(1/\varepsilon))}\cdot \operatorname{poly}(n, L)$ bit operations. (Equivalently, in the real/complex arithmetic RAM model, the algorithm takes $n^{O(\log(1/\varepsilon))}$ arithmetic operations for any $A \in \mathbb{C}^{n \times n}$.)*

**Proof.**
If $A = 0$, output $0$; if $n = 1$, output $a_{11}$ directly. Assume $n \ge 2$ and $A \neq 0$, and proceed in four deterministic stages:

1. **Deterministic spectral-norm normalization:** Form $H := A^\dagger A \in \mathbb{Q}[i]^{n \times n}$. Its largest eigenvalue $\lambda_{\max}(H) = \|A\|_2^2$ satisfies $\frac{1}{n}\operatorname{tr}(H) \le \lambda_{\max}(H) \le \operatorname{tr}(H) < 2\operatorname{tr}(H)$. For any rational $\mu > 0$, $\lambda_{\max}(H) < \mu \iff \mu I_n - H \succ 0$, which we decide exactly in $\operatorname{poly}(n, L, \text{bits}(\mu))$ time via Bareiss leading principal minors. Binary search on $[\frac{1}{n}\operatorname{tr}(H), 2\operatorname{tr}(H)]$ for $O(\log(n/\varepsilon))$ steps followed by upward dyadic square-root rounding produces a rational $T > 0$ of bit-length $O(L + \log(n/\varepsilon))$ satisfying
   $$\|A\|_2 < T \le \left(1 + \frac{\varepsilon}{16 n}\right)\|A\|_2.$$
   Set $A_0 := A / T \in \mathbb{Q}[i]^{n \times n}$. Then $\|A_0\|_2 < 1$ and $T^n \le (1 + \frac{\varepsilon}{16 n})^n \|A\|_2^n \le e^{\varepsilon / 16}\|A\|_2^n \le (1 + \frac{\varepsilon}{8})\|A\|_2^n$.

2. **Structure-theorem cutoff:** For each row $i \in [n]$, compute a rational approximation $\rho_i \in \mathbb{Q}_{\ge 0}$ (via integer square root on $\max_j |(A_0)_{ij}|^2$) such that $\|(A_0)_{i,\cdot}\|_\infty - \frac{1}{100 n} \le \rho_i \le \|(A_0)_{i,\cdot}\|_\infty$, and set $S_{\mathrm{est}} := \sum_{i=1}^n (1 - \rho_i) \in [S(A_0), S(A_0) + \frac{1}{100}]$. Set the exact integer
   $$K := 4800\,\lceil \log_2(8/\varepsilon) \rceil = O\!\bigl(\log(1/\varepsilon)\bigr),$$
   noting that $\ln(4\sqrt{e}/\varepsilon) = \ln 4 + \frac{1}{2} + \ln(1/\varepsilon) < \ln(8/\varepsilon) < \log_2(8/\varepsilon)$.
   If $S_{\mathrm{est}} > K + 1$, then $S(A_0) > K$, so by Theorem 1 (using $C_{\mathrm{self}} > 1/4800$),
   $$|\operatorname{Per}(A_0)| \le \sqrt{e}\,\exp\!\left(-\frac{K}{4800}\right) \le \frac{\varepsilon}{4},$$
   and hence outputting $\widehat{p} := 0$ incurs error $|\operatorname{Per}(A)| = T^n |\operatorname{Per}(A_0)| \le (1 + \frac{\varepsilon}{8})\frac{\varepsilon}{4}\|A\|_2^n < \varepsilon\|A\|_2^n$.

3. **Exact rational canonicalization:** Otherwise, $S(A_0) \le K + 1$. Let $G := \{i \in [n] : \max_j |(A_0)_{ij}|^2 > \frac{1}{2}\}$ (decided exactly in $\mathbb{Q}$). For each $i \in G$, pick $j(i)$ attaining $\max_j |(A_0)_{ij}|^2$; since $\|A_0\|_2 < 1$, $i \mapsto j(i)$ is injective on $G$. Extend it to a bijection $\pi \in S_n$ and form the permutation matrix $P$ with $(A_0 P)_{i, i} = (A_0)_{i, \pi(i)}$. For each $i \in [n]$, if $z_i := (A_0)_{i, \pi(i)} = 0$ set $\tilde{d}_i := 1$; otherwise compute a dyadic rational $m_i > 0$ (of bit-length $O(L + \log(n/\varepsilon))$) with $|z_i| \le m_i \le (1 + \frac{\varepsilon}{16 n})|z_i|$ and set $\tilde{d}_i := \overline{z_i} / m_i \in \mathbb{Q}[i]$. Let $\tilde{D} := \operatorname{diag}(\tilde{d}_1, \dots, \tilde{d}_n)$ and $\tilde{A} := \tilde{D} A_0 P \in \mathbb{Q}[i]^{n \times n}$. Then:
   - $|\tilde{d}_i| \in [(1 + \frac{\varepsilon}{16 n})^{-1}, 1]$, so $\|\tilde{A}\|_2 \le \|A_0\|_2 < 1$ and $1 \le |\det \tilde{D}|^{-1} \le (1 + \frac{\varepsilon}{16 n})^n \le 1 + \frac{\varepsilon}{8}$;
   - $\operatorname{Per}(A_0) = (\det \tilde{D})^{-1} \operatorname{Per}(\tilde{A})$ holds **identically**;
   - every diagonal entry $\tilde{a}_{ii} = |z_i|^2 / m_i$ (or $0$) is real in $[0, 1]$;
   - for $i \in G$, $1 - \tilde{a}_{ii} \le 1 - \frac{|z_i|}{1 + \varepsilon/(16 n)} \le (1 - \|(A_0)_{i,\cdot}\|_\infty) + \frac{\varepsilon}{16 n}$, while $|[n] \setminus G| \le (2 + \sqrt{2}) S(A_0)$.

   Hence $E := \tilde{A} - I_n \in \mathbb{Q}[i]^{n \times n}$ has entry bit-length $L_0 = O(L + \log(n/\varepsilon))$ and satisfies
   $$|\operatorname{tr}(E)| = \sum_{i=1}^n (1 - \tilde{a}_{ii}) \le (3 + \sqrt{2}) S(A_0) + \frac{\varepsilon}{16} \le 5 K + 6, \qquad \|E\|_F^2 \le 2\sum_{i=1}^n (1 - \tilde{a}_{ii}) \le 10 K + 12 =: B.$$

4. **Greedy low-rank splitting and exact truncated Cauchy series:** Apply Lemma 2.4 to $E$ with $B = 10 K + 12$ and $\delta = \frac{1}{20}$ to obtain $E = \tilde{E}_1 + \tilde{E}_2$ with $\tilde{E}_1 = \tilde{U}\tilde{V}^T$, $r \le 1600 B = O(\log(1/\varepsilon))$, $\|\tilde{E}_2\|_2 < \frac{1}{20}$, $\|\tilde{E}_2\|_F^2 \le B$, and $\|\tilde{E}_1\|_F \le 2\sqrt{B}$. Set the exact integer
   $$M := 50 B + 9\lceil \sqrt{r B} \rceil + \lceil \log_2(4/\varepsilon) \rceil = O\!\bigl(\log(1/\varepsilon)\bigr)$$
   (since $34/\ln 2 < 50$ and $6/\ln 2 < 9$), and compute $\tilde{p} := \sum_{m=0}^{\min(M, n)} b_m \in \mathbb{Q}[i]$ **exactly** via (14), evaluating each $\operatorname{Per}((\tilde{E}_2)_{S, T})$ by Ryser's formula ($O(2^m m)$ operations) and each $\operatorname{Per}((I_n + \tilde{E}_1)_{\bar{S}, \bar{T}})$ by Lemma 2.3 ($O((1 + r^2)(n + 1)^{2r})$ operations). Output $\widehat{p} := T^n (\det \tilde{D})^{-1} \tilde{p} \in \mathbb{Q}[i]$.

**Correctness:** By Lemma 2.2, $|\tilde{p} - \operatorname{Per}(\tilde{A})| \le \frac{\varepsilon}{4}$. Since $\operatorname{Per}(A) = T^n (\det \tilde{D})^{-1} \operatorname{Per}(\tilde{A})$,
$$|\widehat{p} - \operatorname{Per}(A)| = T^n |\det \tilde{D}|^{-1} |\tilde{p} - \operatorname{Per}(\tilde{A})| \le \left(1 + \frac{\varepsilon}{8}\right)^2 \frac{\varepsilon}{4}\,\|A\|_2^n \le \frac{81}{256}\,\varepsilon\,\|A\|_2^n < \varepsilon\,\|A\|_2^n.$$

**Runtime:** Stages 1–3 and Lemma 2.4 take $\operatorname{poly}(n, L, \log(1/\varepsilon))$ bit operations. Stage 4 loops over $\sum_{m=0}^{\min(M, n)} \binom{n}{m}^2 \le (M + 1) n^{2M}$ pairs $(S, T)$, each requiring $O(2^M M + (1 + r^2)(n + 1)^{2r})$ arithmetic operations on exact Gaussian rationals of bit-length $\operatorname{poly}(n, L, \log(1/\varepsilon))$ (by Lemma 2.3). Since $n \ge 2$, $r = O(\log(1/\varepsilon))$, and $M = O(\log(1/\varepsilon))$, the total bit complexity is $n^{O(\log(1/\varepsilon))}\cdot \operatorname{poly}(n, L)$. $\blacksquare$

### Corollaries 2.1 and 2.2

- **Corollary 2.1 (Constant accuracy in $\mathsf{P}$):** For every fixed constant $\varepsilon \in (0, 1)$, $r$ and $M$ are constants depending only on $\varepsilon$, so Theorem 2 runs in deterministic polynomial time $n^{O_\varepsilon(1)}\cdot \operatorname{poly}(L)$.
- **Corollary 2.2 (Inverse-polynomial accuracy and Problem B$'$ in $\mathsf{QP}$):** For $\varepsilon = n^{-c}$ (in particular Berkowitz–Devlin Problem B$'$, taking $\varepsilon = \frac{1}{3} n^{-10}$), $r = O(c\log n)$ and $M = O(c\log n)$, so Theorem 2 runs in deterministic quasi-polynomial time $n^{O(c\log n)}\cdot \operatorname{poly}(L)$.

---

## 6. Verification Summary

The accompanying pure-stdlib exact rational script [`verify.py`](verify.py) (zero floating-point operations, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`) verifies every exact algebraic, combinatorial, and algorithmic component over $\mathbb{Q}[i]$:
1. **Lemma 1.1:** Exact symbolic/multinomial computation of $\mathbb{E}[W^2] = \|r\|_2^4 - \|r\|_4^4$ and $\mathbb{E}[W^4] \le 9 (\mathbb{E}[W^2])^2$ across 6 complex rational vectors $r \in \mathbb{Q}[i]^n$ ($n = 2, 3, 4, 5$).
2. **Lemma 1.2:** Exact verification of $A^\dagger A + B^\dagger B = I_n$, $h(x)^2 = 2(n - \|Ax\|_1)$, and $|h(x) - h(y)|^2 \le \|x - y\|_2^2$ on a $3 \times 3$ complex rational contraction with exact rational PSD square root $B$.
3. **Theorem 1 & Corollaries 1.1–1.2:** Exact Gaussian-rational Ryser permanents, $S(A) = n(1 - h_\infty(A))$, and Frobenius distance bounds to $\mathcal{P}_n$ across 11 exact matrices: Householder reflections $I_n - \frac{2}{n} J_n$ ($n = 3, 4, 5, 6$), block-diagonal Pythagorean rotations ($n = 4, 6$), Hadamard $H_4/2$, complex DFT $F_4/2$, a rank-$2$ rational reflection ($n = 6$), a doubly stochastic contraction ($n = 5$), and a non-normal upper-triangular contraction ($n = 4$).
4. **Lemma 2.3:** Exact equality $\operatorname{Per}_{\mathrm{DP}}(D_0 + U V^T) = \operatorname{Per}_{\mathrm{Ryser}}(D_0 + U V^T)$ over $\mathbb{Q}[i]$ across 5 pairs $(q, r) \in \{(3,1), (4,1), (4,2), (5,2), (6,1)\}$ with zero diagonals and complex entries.
5. **Lemma 2.4:** Exact execution of the deterministic Sylvester + power-iteration greedy low-rank decomposition over $\mathbb{Q}[i]$ on perturbed Householder ($n = 5$, $r = 1$) and rank-$2$ reflection ($n = 6$, $r = 2$) matrices, verifying exact Sylvester certification $\delta^2 I_n - \tilde{E}_2^\dagger \tilde{E}_2 \succ 0$, strict Frobenius descent $\|R_{t+1}\|_F^2 \le \|R_t\|_F^2 - \frac{1}{4}\delta^2$ at every step, and exact reconstruction $\tilde{E}_1 + \tilde{E}_2 = E$.
6. **Theorem 2 (End-to-End Exact Deterministic Algorithm):** Full execution of all four stages (Sylvester spectral-norm binary search, Structure-Theorem cutoff, exact rational canonicalization $\tilde{D} A_0 P$, greedy low-rank splitting, exact Barvinok DP + Ryser Cauchy series) over $\mathbb{Q}[i]$ on (A) a scaled, permuted, complex-phased $6 \times 6$ Householder-times-unitary matrix ($\|A\|_2 = 2$, exercising both $G$ and $[n] \setminus G$), (B) a $4 \times 4$ non-normal complex subunitary contraction, and (C) the $4 \times 4$ DFT cutoff case, certifying $|\widehat{p} - \operatorname{Per}(A)|^2 \le \varepsilon^2 \|A\|_2^{2n}$ exactly.
