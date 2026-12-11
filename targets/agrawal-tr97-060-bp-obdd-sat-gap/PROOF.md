# Settling the Agrawal–Thierauf Satisfiability Error Gap for Bounded-Width Probabilistic OBDDs: Exact Sharp Threshold at $\epsilon = \Theta(W^{-1/2})$

## 1. Exact Target Statement and Summary of Main Results

### Primary Source (Verbatim)

From Manindra Agrawal and Thomas Thierauf, *"The Satisfiability Problem for Probabilistic Ordered Branching Programs"*, ECCC TR97-060 (2 December 1997), §5, p. 12 (preliminary version in *CCC 1998*, pp. 81–90; journal version in *Theory Comput. Syst.* **34**(5):471–487, 2001, `DOI:10.1007/s00224-001-1011-9`):

> *"The error is $\Theta(n/k)$. This is somewhat larger than $1/W^{1/3}$. This shows that neither the above polynomial-time algorithm can be generalized to significantly larger error bounds, nor can the NP-completeness proof be generalized to significantly smaller errors, unless $\mathrm{P} = \mathrm{NP}$. **It remains an open question to settle the satisfiability problem for errors in the range $O(\frac{1}{W^{1/3}}) \cap \omega(\frac{1}{W})$.**"*

*(In the 23-page author preprint `SAT-for-ProbOBDDs.pdf`, §5, p. 20, the first two sentences read "The error can be as large as $\Theta(n/k)$. Hence we get $\epsilon \ge n/W^{1/3} > 1/W^{1/3} > 1/(W+2)$.", while the open-question sentence is verbatim identical.)*

Previously known bounds (Agrawal–Thierauf 1997/2001):
- **Tractable regime (`TR97-060` Theorem 5.1):** `BOUNDED-WIDTH-BP-OBDD-SAT` for width-$W$ layered `BP-OBDD`s with error $\epsilon < \frac{1}{W+2}$ is in $\mathrm{P}$ (and by Corollary 5.3, equivalence is in $\mathrm{P}$ for $2\epsilon < \frac{1}{W^2+2}$).
- **Intractable regime (`TR97-060` §4–5):** Promise satisfiability is $\mathrm{NP}$-complete for width $W = \sum_{i=1}^k p_i^2 \ge k^3$ and error $\epsilon = \Theta(n/k) > W^{-1/3}$ (via binary quadratics modulo the first $k$ primes).

### Main Resolution

We pinpoint the **exact sharp complexity phase transition** inside the open range $O(W^{-1/3}) \cap \omega(W^{-1})$ at **$\epsilon = \Theta(W^{-1/2})$** (for both the uniform-coin model of `TR97-060` §1 and the binary-rational probability model of `TR97-060` §5):

1. **Theorem 1 (Deterministic Algorithm and Tractability up to $\epsilon = O(W^{-1/2})$):**
   Let $B$ be a layered `BP-OBDD` of width $W \ge 1$ and total binary encoding size $S$ (allowing arbitrary rational edge probabilities given in binary) promised to have error $\epsilon \in [0, 1/2)$ (with rational error bound $\tilde{\epsilon} \in \mathbb{Q} \cap [\epsilon, 1/2)$). Agrawal–Thierauf's layer-by-layer LP-pruning algorithm decides satisfiability of $B$ deterministically in time $\operatorname{poly}(S, R(W, \tilde{\epsilon}))$, where (setting $d := \max(1, \lceil 32 W \tilde{\epsilon}^2 \rceil)$ whenever $0 < \tilde{\epsilon} \le \frac{1}{4}$)
   $$R(W, \tilde{\epsilon}) = \begin{cases} W & \text{if } \tilde{\epsilon} = 0, \\ \min\!\left(\left\lfloor \frac{40}{9} W \right\rfloor,\; 2\left(\frac{4}{3}\right)^d \binom{W + d - 1}{d},\; \left(1 + \frac{1}{1 - 2\tilde{\epsilon}}\right)^W\right) & \text{if } 0 < \tilde{\epsilon} \le \min\!\big(\frac{1}{\sqrt{W}}, \frac{1}{4}\big), \\ \min\!\left(2 \left(\frac{4}{3}\right)^d \binom{W + d - 1}{d},\; \left(1 + \frac{1}{1 - 2\tilde{\epsilon}}\right)^W\right) & \text{if } \frac{1}{\sqrt{W}} < \tilde{\epsilon} \le \frac{1}{4}, \\ \left(1 + \frac{1}{1 - 2\tilde{\epsilon}}\right)^W & \text{if } \frac{1}{4} < \tilde{\epsilon} < \frac{1}{2}, \end{cases}$$
   whose four cases partition $[0, 1/2)$ disjointly (the third case being empty for $W \le 16$), with $R(W, \tilde{\epsilon}) \le 2 \left(\frac{4}{3}\right)^d \binom{W + d - 1}{d} \le 2\left(\frac{1}{\tilde{\epsilon}^2}\right)^d$ throughout $0 < \tilde{\epsilon} \le \frac{1}{4}$ and $R(W, \tilde{\epsilon}) \le \left\lfloor \frac{40}{9} W \right\rfloor$ throughout $0 < \tilde{\epsilon} \le \min\!\big(\frac{1}{\sqrt{W}}, \frac{1}{4}\big)$.
   In particular:
   - **Corollary 1.1 (Lower half of the open range is in $\mathrm{P}$):** For every pair of constants $C > 0$ and $\delta \in (0, 1/2)$, `BOUNDED-WIDTH-BP-OBDD-SAT` restricted to $\epsilon \le \min(C/\sqrt{W}, 1/2 - \delta)$ is in **$\mathrm{P}$**. This settles the entire subrange $\omega(W^{-1}) \cap O(W^{-1/2})$ in $\mathrm{P}$ (with linear surviving width $r \le \lfloor \frac{40}{9} W \rfloor$ for all $\epsilon \le \min(W^{-1/2}, 1/4)$).
   - **Corollary 1.2 (Quasi-polynomial / subexponential upper bounds just above $W^{-1/2}$):** For any constant $k \ge 0$, `BOUNDED-WIDTH-BP-OBDD-SAT` with $\epsilon \le \min((\log_2 W)^k/\sqrt{W}, 1/4)$ lies in **$\mathrm{QP} = \mathrm{DTIME}(2^{\operatorname{polylog}(S)})$**. More generally, for any subpolynomial function $g(W) = W^{o(1)}$, `BOUNDED-WIDTH-BP-OBDD-SAT` with $\epsilon \le \min(g(W)/\sqrt{W}, 1/4)$ (with $\epsilon \in \mathbb{Q}$ given as input, or $g$ efficiently computable) lies in **$\mathrm{SUBEXP} = \bigcap_{\gamma > 0} \mathrm{DTIME}(2^{S^\gamma})$**, and hence cannot be $\mathrm{NP}$-complete under polynomial-time reductions unless $\mathrm{NP} \subseteq \mathrm{SUBEXP}$ (which contradicts ETH).
   - **Corollary 1.3 (Improved Equivalence Algorithm):** For every $C > 0$ and $\delta \in (0, 1/4)$, the promise equivalence problem for same-order width-$W$ `BP-OBDD`s with error $\epsilon \le \min(C/W, 1/4 - \delta)$ is in **$\mathrm{P}$**, quadratically improving `TR97-060` Corollary 5.3 ($2\epsilon < 1/(W^2+2)$).

2. **Theorem 2 ($\mathrm{NP}$-Completeness for Every $\epsilon \le W^{-(1/2 - \delta)}$):**
   For every constant $\delta \in (0, 1/2)$, `BOUNDED-WIDTH-BP-OBDD-SAT` restricted to width-$W$ layered `BP-OBDD`s with error $\epsilon \le \min(W^{-(1/2 - \delta)}, 1/4)$ is **$\mathrm{NP}$-complete** under deterministic polynomial-time many-one reductions from `3-SAT`. Moreover, hardness holds even when restricted to **uniform-coin** `BP-OBDD`s with **one-sided error**, **no parallel edges**, and a **single probabilistic node** (the root). This settles the entire upper half $\bigcup_{\delta > 0} \Omega(W^{-1/2 + \delta})$ of the open range (including every $\epsilon = \Theta(W^{-\alpha})$ with $\alpha \in [1/3, 1/2)$) as $\mathrm{NP}$-complete, and yields $\mathrm{coNP}$-completeness of equivalence in the same regime.

3. **Theorem 3 (Sharpness of the $\Theta(W^{-1/2})$ Phase Transition):**
   - **(a) ETH barrier right above $W^{-1/2}$:** For *every* function $g : \mathbb{N} \to \mathbb{R}_{>0}$ with $\lim_{W \to \infty} g(W) = \infty$ (regardless of how slowly $g$ grows or whether $g$ is computable), `BOUNDED-WIDTH-BP-OBDD-SAT` with error $\epsilon \le \min(g(W)/\sqrt{W}, 1/4)$ (even for uniform-coin, one-sided-error, single-probabilistic-root programs) is **not in $\mathrm{P}$** unless the Exponential Time Hypothesis (ETH) fails (i.e., `3-SAT` $\in \mathrm{DTIME}(2^{o(n)})$).
   - **(b) Unconditional tightness of LP-pruning at $\epsilon = \Theta(W^{-1/2})$:** For every prime $p \ge 3$ and integer $1 \le k < p/2$, we exhibit an explicit uniform-coin, one-sided-error layered `BP-OBDD` $B_{\mathrm{RS}}(p, k)$ of width $W = p^2$ and error $\epsilon = k/\sqrt{W}$ on which Agrawal–Thierauf's LP-pruning algorithm makes **zero** deletions across the first $L = \lfloor \log_2 p \rfloor (k+1)$ layers, retaining exactly $2^L > (\sqrt{W}/2)^{k+1} = W^{\Omega(\sqrt{W}\epsilon)}$ nodes — super-polynomial in $W$ for every $\epsilon = \omega(W^{-1/2})$.

| Error regime $\epsilon(W)$ | Complexity of `BOUNDED-WIDTH-BP-OBDD-SAT` | Status / Reference |
|---|---|---|
| $\epsilon < \frac{1}{W+2}$ | $\mathrm{P}$ | Agrawal–Thierauf (1997/2001) |
| $\epsilon \in \omega(W^{-1}) \cap O(W^{-1/2})$ (with $\epsilon \le \frac{1}{2}-\delta$) | **$\mathrm{P}$** (linear surviving width up to $\min(W^{-1/2}, \frac{1}{4})$) | **Theorem 1 & Cor. 1.1** |
| $\epsilon = \frac{g(W)}{\sqrt{W}}$, $g(W) = \omega(1) \cap W^{o(1)}$ | **$\mathrm{SUBEXP}$** ($\mathrm{QP}$ if $g = \operatorname{polylog}$); **not in $\mathrm{P}$ under ETH**; **not $\mathrm{NP}$-complete unless $\mathrm{NP} \subseteq \mathrm{SUBEXP}$** | **Cor. 1.2 & Theorem 3(a),(b)** |
| $\epsilon = W^{-(1/2 - \delta)}$ (any constant $\delta > 0$) | **$\mathrm{NP}$-complete** (uniform coins, one-sided error, 1 prob. node) | **Theorem 2** |
| $\epsilon = \Theta(n/k) > W^{-1/3}$ | $\mathrm{NP}$-complete | Agrawal–Thierauf (1997/2001) |

---

## 2. Preliminaries and Exact Model Definitions

Following `TR97-060` §1, §5 and `AT01` §1, §5:

**Definition 2.1 (Layered Probabilistic Ordered Branching Program).**
A *layered probabilistic ordered branching program* (`BP-OBDD`) $B$ over $n \ge 0$ Boolean variables $x_1, \dots, x_n$ with variable ordering $\pi$ (reindexed without loss of generality as $x_1, x_2, \dots, x_n$) is a directed acyclic graph whose vertices are partitioned into $2n + 1$ alternating layers
$$U_0,\; V_1,\; U_2,\; V_3,\; \dots,\; V_{2n-1},\; U_{2n}$$
together with two terminal sink nodes $\{\mathrm{accept}, \mathrm{reject}\}$ (at layer $2n+1$):
- **Probabilistic layers** $U_{2t}$ ($0 \le t \le n$), with $|U_0| = 1$ (the unique initial node $u_0$). Each node $u \in U_{2t}$ ($t < n$) has outgoing edges to nodes $v \in V_{2t+1}$ labeled by rational probabilities $p_{u, v} \in \mathbb{Q}_{\ge 0}$ with $\sum_{v \in V_{2t+1}} p_{u, v} = 1$. Each node $w \in U_{2n}$ has outgoing probabilities $p_{w, \mathrm{acc}} \in \mathbb{Q} \cap [0, 1]$ to $\mathrm{accept}$ and $1 - p_{w, \mathrm{acc}}$ to $\mathrm{reject}$. *(Note: this subsumes programs ending directly at two sinks $\{\mathrm{accept}, \mathrm{reject}\}$ at layer $2n$, by taking $U_{2n} = \{\mathrm{accept}, \mathrm{reject}\}$ with $p_{\mathrm{acc}, \mathrm{acc}} = 1$ and $p_{\mathrm{rej}, \mathrm{acc}} = 0$. If the root of an input program is deterministic, prepending a single dummy probabilistic root with one probability-$1$ edge leaves the width unchanged.)*
- **Deterministic layers** $V_{2t-1}$ ($1 \le t \le n$). Every node $v \in V_{2t-1}$ queries $x_t$ and has two outgoing edges labeled $0$ and $1$ leading to nodes $e(v, 0), e(v, 1) \in U_{2t}$.
- **Uniform-coin restriction (`TR97-060` §1 Def. 1.5):** $B$ is *uniform-coin* (without parallel edges) if every probabilistic node $u$ with $d_u \ge 1$ outgoing edges to distinct successors assigns probability $1/d_u$ to each outgoing edge.
- **Width and size:** The *width* of $B$ is $W = \max\big(\max_{0 \le t \le n} |U_{2t}|,\; \max_{1 \le t \le n} |V_{2t-1}|\big)$. The *encoding bit-size* $S$ of $B$ is the total binary representation length of its layers, edges, and rational edge probabilities (each written as a pair of binary integers). In particular, $W \le S$, $n \le S$, and $\sum_{e \in E_{\mathrm{prob}}(B)} \log_2 \operatorname{denom}(p_e) \le S$.

**Definition 2.2 (Acceptance Probability, Error, and Promise Satisfiability).**
For an input $a = (a_1, \dots, a_n) \in \{0, 1\}^n$, $\Pr[B(a) \text{ accepts}]$ is the probability of reaching $\mathrm{accept}$ starting from $u_0$ when taking the $a_t$-edge at every node of $V_{2t-1}$ and sampling an outgoing edge according to the edge probabilities at every node of $U_{2t}$.
- $B$ has *error* $\epsilon \in [0, 1/2)$ if for **every** $a \in \{0, 1\}^n$,
  $$\Pr[B(a) \text{ accepts}] \in [0, \epsilon] \cup [1 - \epsilon, 1].$$
  The error is *one-sided* if $\Pr[B(a) \text{ accepts}] \in [0, \epsilon] \cup \{1\}$ for every $a \in \{0, 1\}^n$.
- $B$ is *satisfiable* if there exists $a \in \{0, 1\}^n$ such that $\Pr[B(a) \text{ accepts}] \ge 1 - \epsilon$.
- The promise problem `BOUNDED-WIDTH-BP-OBDD-SAT` with error bound $\epsilon(W)$ asks: given a layered `BP-OBDD` $B$ of width $W$ promised to have error at most $\epsilon(W)$ (optionally together with an explicit rational error bound $\epsilon \in \mathbb{Q} \cap [0, \epsilon(W)]$), decide whether $B$ is satisfiable.
- Two `BP-OBDD`s $B_0, B_1$ with error $\epsilon < 1/2$ are *equivalent* ($B_0 \equiv B_1$) if they compute the same Boolean function, i.e., for all $a \in \{0, 1\}^n$, $\Pr[B_0(a) \text{ accepts}] \ge 1 - \epsilon \iff \Pr[B_1(a) \text{ accepts}] \ge 1 - \epsilon$.

---

## 3. Structural Rank Bounds for Perturbed-Identity Factorizations

The core bottleneck in Agrawal–Thierauf's Theorem 5.1 (`TR97-060` pp. 10–11) is bounding the maximum number $r$ of surviving nodes whose probability vectors $q_1, \dots, q_r \in \Delta_{m-1}$ and LP witnesses $y_1, \dots, y_r \in [0, 1]^m$ satisfy $q_i \cdot y_i \ge 1 - \epsilon$ and $q_j \cdot y_i \le \epsilon$ ($j \neq i$). Agrawal–Thierauf used affine hyperplane separation (`Lemma 5.2`), which requires $\epsilon < 1/(W+2)$ to force $r \le m+1$.

We replace affine separation with an elementary matrix-rank analysis via the Frobenius–trace inequality and Hadamard powers (inspired by Alon's rank bound for perturbed identity matrices, specialized with zero spectral overhead to asymmetric nonnegative factorizations).

### Lemma 3.1 (Frobenius–Trace Rank Inequality for Arbitrary Real Matrices)
*For every matrix $A \in \mathbb{R}^{r \times r}$,*
$$(\operatorname{tr} A)^2 \le \operatorname{rank}(A) \cdot \|A\|_F^2 = \operatorname{rank}(A) \sum_{i=1}^r \sum_{j=1}^r A_{i,j}^2.$$

*Proof.*
Let $k := \operatorname{rank}(A)$. If $k = 0$, then $A = 0$ and both sides vanish. Assume $k \ge 1$, and let $u_1, \dots, u_k \in \mathbb{R}^r$ be an orthonormal basis of the column space $\operatorname{col}(A)$ (obtained via Gram–Schmidt). Define the orthogonal projection matrix
$$P := \sum_{a=1}^k u_a u_a^T \in \mathbb{R}^{r \times r}.$$
Since every column $A_{\cdot, j}$ lies in $\operatorname{span}(u_1, \dots, u_k)$, we have $P A_{\cdot, j} = \sum_{a=1}^k u_a (u_a^T A_{\cdot, j}) = A_{\cdot, j}$ for all $j$, hence $P A = A$. Moreover, $P^T = P$ and $P^2 = \sum_{a,b=1}^k u_a (u_a^T u_b) u_b^T = \sum_{a=1}^k u_a u_a^T = P$, so
$$\|P\|_F^2 = \sum_{i,j=1}^r P_{i,j}^2 = \operatorname{tr}(P^T P) = \operatorname{tr}(P) = \sum_{a=1}^k \operatorname{tr}(u_a u_a^T) = \sum_{a=1}^k \|u_a\|_2^2 = k.$$
Therefore, by the Cauchy–Schwarz inequality on $\mathbb{R}^{r^2}$,
$$(\operatorname{tr} A)^2 = (\operatorname{tr}(P^T A))^2 = \left(\sum_{i,j=1}^r P_{i,j} A_{i,j}\right)^2 \le \left(\sum_{i,j=1}^r P_{i,j}^2\right)\left(\sum_{i,j=1}^r A_{i,j}^2\right) = k \|A\|_F^2. \qquad \square$$

### Lemma 3.2 (Rank of Hadamard Powers)
*Let $M = Q Y^T \in \mathbb{R}^{r \times r}$ where $Q, Y \in \mathbb{R}^{r \times m}$ ($m \ge 1$). For every integer $d \ge 1$, the $d$-th entrywise (Hadamard) power $M^{\circ d}$, defined by $(M^{\circ d})_{i,j} := (M_{i,j})^d$, satisfies*
$$\operatorname{rank}(M^{\circ d}) \le \binom{m + d - 1}{d}.$$

*Proof.*
By the multinomial theorem, for every $i, j \in \{1, \dots, r\}$,
$$(M_{i,j})^d = \left(\sum_{t=1}^m Q_{i,t} Y_{j,t}\right)^d = \sum_{\substack{\alpha = (\alpha_1, \dots, \alpha_m) \in \mathbb{Z}_{\ge 0}^m \\ \alpha_1 + \dots + \alpha_m = d}} \frac{d!}{\alpha_1! \cdots \alpha_m!} \left(\prod_{t=1}^m Q_{i,t}^{\alpha_t}\right)\left(\prod_{t=1}^m Y_{j,t}^{\alpha_t}\right).$$
The number of weak compositions $\alpha \in \mathbb{Z}_{\ge 0}^m$ of $d$ into $m$ nonnegative parts is exactly $\binom{m + d - 1}{d}$. Each summand is a rank-at-most-$1$ matrix in $\mathbb{R}^{r \times r}$, so by subadditivity of rank, $\operatorname{rank}(M^{\circ d}) \le \binom{m + d - 1}{d}$. $\square$

### Lemma 3.3 (Surviving-Node Cardinality Bound)
*Let $1 \le m \le W$, $r \ge 1$, and $\epsilon \in [0, 1/2)$. Let $q_1, \dots, q_r \in \Delta_{m-1} = \{q \in \mathbb{R}_{\ge 0}^m : \sum_{t=1}^m q_t = 1\}$ and $y_1, \dots, y_r \in [0, 1]^m$ satisfy*
$$q_i \cdot y_i \ge 1 - \epsilon \quad (\forall i \in [r]), \qquad q_j \cdot y_i \le \epsilon \quad (\forall i \neq j \in [r]).$$
*Then:*
1. *(Zero error)* If $\epsilon = 0$, then $r \le m \le W$.
2. *(Linear-width regime)* If $0 < \epsilon \le \min\!\big(\frac{1}{\sqrt{W}}, \frac{1}{4}\big)$, then $r \le \left\lfloor \frac{40}{9} W \right\rfloor$.
3. *(General small-error regime)* If $0 < \epsilon \le \frac{1}{4}$, setting $d := \max\!\big(1, \lceil 32 W \epsilon^2 \rceil\big)$, then
   $$r < 2\left(\frac{4}{3}\right)^d \binom{W + d - 1}{d} \le 2\left(\frac{1}{\epsilon^2}\right)^d.$$
4. *(All-error $\ell_1$-packing bound)* For every $\epsilon \in [0, \frac{1}{2})$,
   $$r \le \left(1 + \frac{1}{1 - 2\epsilon}\right)^W.$$

*Proof.*
Let $Q, Y \in \mathbb{R}^{r \times m}$ have rows $q_i^T$ and $y_j^T$ respectively, and set $M := Q Y^T \in \mathbb{R}^{r \times r}$ so $M_{i,j} = q_i \cdot y_j$. Because $q_i \in \Delta_{m-1}$ and $y_j \in [0, 1]^m$, every entry satisfies $0 \le M_{i,j} \le 1$, with $1 - \epsilon \le M_{i,i} \le 1$ and $0 \le M_{i,j} \le \epsilon$ for $i \neq j$.

**Part 1 ($\epsilon = 0$).** Here $M = I_r$, so $r = \operatorname{rank}(I_r) = \operatorname{rank}(Q Y^T) \le m \le W$.

**Part 2 ($0 < \epsilon \le \min(W^{-1/2}, 1/4)$).**
Define $\widetilde{M}_{i,j} := M_{i,j} - \frac{\epsilon}{2}$. Since $q_i \cdot \mathbf{1} = 1$ for every $i$, we have $\widetilde{M}_{i,j} = q_i \cdot (y_j - \frac{\epsilon}{2}\mathbf{1})$, so $\widetilde{M} = Q \widetilde{Y}^T$ has $\operatorname{rank}(\widetilde{M}) \le m$. Set $u := 1 - \frac{3}{2}\epsilon$. Since $\epsilon \le 1/4$, we have $u \ge \frac{5}{8} > 0$, and for every $i \in [r]$:
$$u \le \widetilde{M}_{i,i} \le 1 - \frac{\epsilon}{2} < 1 \implies \widetilde{M}_{i,i}^2 \le \widetilde{M}_{i,i}.$$
For every $i \neq j$, $0 \le M_{i,j} \le \epsilon$ implies $|\widetilde{M}_{i,j}| \le \frac{\epsilon}{2}$. Let $T := \operatorname{tr}(\widetilde{M}) = \sum_{i=1}^r \widetilde{M}_{i,i} \ge r u > 0$. By Lemma 3.1:
$$T^2 \le m \|\widetilde{M}\|_F^2 = m\left(\sum_{i=1}^r \widetilde{M}_{i,i}^2 + \sum_{i \neq j} \widetilde{M}_{i,j}^2\right) \le m\left(T + r(r-1)\frac{\epsilon^2}{4}\right).$$
Dividing by $T > 0$ and using $T \ge r u$ (which lowers the left side and raises the right side) together with $r - 1 < r$:
$$r u \le T \le m + m\frac{r(r-1)\epsilon^2}{4 T} \le m + r \cdot \frac{m \epsilon^2}{4 u}.$$
Rearranging gives $r \left(u - \frac{m \epsilon^2}{4 u}\right) \le m \le W$. Since $u \ge \frac{5}{8}$ and $\frac{m \epsilon^2}{4} \le \frac{W \epsilon^2}{4} \le \frac{1}{4}$,
$$u - \frac{m \epsilon^2}{4 u} \ge \frac{5}{8} - \frac{1/4}{5/8} = \frac{5}{8} - \frac{2}{5} = \frac{9}{40} > 0,$$
whence $r \le \frac{40}{9} W$, and since $r$ is an integer, $r \le \lfloor \frac{40}{9} W \rfloor$.

**Part 3 ($0 < \epsilon \le 1/4$).**
Let $d := \max(1, \lceil 32 W \epsilon^2 \rceil)$, $A := M^{\circ d}$, and $N_{m,d} := \binom{m + d - 1}{d} \le \binom{W + d - 1}{d}$. By Lemma 3.2, $\operatorname{rank}(A) \le N_{m,d}$. Every diagonal entry satisfies $(1 - \epsilon)^d \le A_{i,i} \le 1$, so $A_{i,i}^2 \le A_{i,i}$ and $T := \operatorname{tr}(A) \ge r(1 - \epsilon)^d > 0$. Every off-diagonal entry satisfies $0 \le A_{i,j} \le \epsilon^d$. Applying Lemma 3.1:
$$T^2 \le N_{m,d}\left(T + r(r-1)\epsilon^{2d}\right).$$
Dividing by $T > 0$, substituting $T \ge r(1 - \epsilon)^d$, and multiplying by $(1 - \epsilon)^d > 0$:
$$r(1 - \epsilon)^{2d} \le N_{m,d}(1 - \epsilon)^d + N_{m,d}(r - 1)\epsilon^{2d} \le N_{m,d}(1 - \epsilon)^d + N_{m,d} r \epsilon^{2d},$$
so
$$r\Big((1 - \epsilon)^{2d} - N_{m,d}\epsilon^{2d}\Big) \le N_{m,d}(1 - \epsilon)^d. \tag{1}$$
From the Taylor expansion $e^d = \sum_{k=0}^\infty \frac{d^k}{k!} > \frac{d^d}{d!}$ and $e < 3$, we have $d! > (d/3)^d$, and hence
$$N_{m,d} \le \binom{W + d - 1}{d} \le \frac{(W + d - 1)^d}{d!} < \left(\frac{3(W + d - 1)}{d}\right)^d. \tag{2}$$
Because $\epsilon \le 1/4$, we have $(1 - \epsilon)^2 \ge 9/16$ and $\frac{\epsilon^2}{(1-\epsilon)^2} \le \frac{1}{9}$. Moreover, $d \ge 32 W \epsilon^2$ implies $\frac{W - 1}{d} < \frac{W}{d} \le \frac{1}{32 \epsilon^2}$. Therefore:
$$\frac{3(W + d - 1)\epsilon^2}{d(1 - \epsilon)^2} = \frac{3\epsilon^2}{(1 - \epsilon)^2} \cdot \frac{W - 1}{d} + \frac{3\epsilon^2}{(1 - \epsilon)^2} < \frac{3}{9/16} \cdot \frac{1}{32} + \frac{3}{9} = \frac{1}{6} + \frac{1}{3} = \frac{1}{2}.$$
Raising to the $d$-th power ($d \ge 1$) and combining with (2):
$$N_{m,d} \epsilon^{2d} < \left(\frac{1}{2}(1 - \epsilon)^2\right)^d = \frac{1}{2^d}(1 - \epsilon)^{2d} \le \frac{1}{2}(1 - \epsilon)^{2d}.$$
Thus $(1 - \epsilon)^{2d} - N_{m,d}\epsilon^{2d} > \frac{1}{2}(1 - \epsilon)^{2d} > 0$. Substituting into (1) and using $1 - \epsilon \ge 3/4$:
$$r < \frac{2 N_{m,d}}{(1 - \epsilon)^d} \le 2\left(\frac{4}{3}\right)^d \binom{W + d - 1}{d}.$$
Finally, substituting (2) and $\frac{W - 1}{d} < \frac{1}{32\epsilon^2}$ into this bound:
$$r < 2\left(\frac{4}{3} \cdot 3\left(\frac{W - 1}{d} + 1\right)\right)^d < 2\left(\frac{1}{8\epsilon^2} + 4\right)^d \le 2\left(\frac{1}{\epsilon^2}\right)^d,$$
where the final inequality holds because $\epsilon \le 1/4 \implies 4 \le \frac{1}{4\epsilon^2} \implies \frac{1}{8\epsilon^2} + 4 \le \frac{3}{8\epsilon^2} < \frac{1}{\epsilon^2}$.

**Part 4 ($0 \le \epsilon < 1/2$).**
Let $\delta := \frac{1}{2} - \epsilon > 0$. For any $i \neq j \in [r]$, since $y_i \in [0, 1]^m$ and $\sum_{t=1}^m (q_{i,t} - q_{j,t}) = 1 - 1 = 0$:
$$2\delta = 1 - 2\epsilon \le (q_i - q_j) \cdot y_i = \sum_{t=1}^m (q_{i,t} - q_{j,t}) y_{i,t} \le \sum_{t : q_{i,t} > q_{j,t}} (q_{i,t} - q_{j,t}) = \frac{1}{2}\|q_i - q_j\|_1,$$
so $\|q_i - q_j\|_1 \ge 4\delta$. Hence the open $\ell_1$-balls $B_1(q_i, 2\delta) = \{x \in \mathbb{R}^m : \|x - q_i\|_1 < 2\delta\}$ ($i = 1, \dots, r$) are pairwise disjoint. By the triangle inequality and $\|q_i\|_1 = 1$, every $B_1(q_i, 2\delta)$ is contained in $B_1(0, 1 + 2\delta)$. Comparing $m$-dimensional Lebesgue volumes ($\operatorname{vol}_m(B_1(x, \rho)) = \rho^m \operatorname{vol}_m(B_1(0, 1))$ with $\operatorname{vol}_m(B_1(0, 1)) = 2^m/m! > 0$):
$$r \cdot (2\delta)^m \le (1 + 2\delta)^m \implies r \le \left(1 + \frac{1}{2\delta}\right)^m = \left(1 + \frac{1}{1 - 2\epsilon}\right)^m \le \left(1 + \frac{1}{1 - 2\epsilon}\right)^W. \qquad \square$$

---

## 4. Proof of Theorem 1 and Corollaries 1.1–1.3

### Theorem 1 (Parameterized Deterministic Satisfiability Algorithm)
*Given a layered `BP-OBDD` $B$ of width $W \ge 1$ and binary encoding size $S$ (with arbitrary binary rational edge probabilities) promised to have error $\epsilon \in [0, 1/2)$, together with a rational bound $\tilde{\epsilon} \in \mathbb{Q} \cap [\epsilon, 1/2)$ of binary length $b_{\tilde{\epsilon}}$, satisfiability of $B$ can be decided deterministically in time $\operatorname{poly}(S, b_{\tilde{\epsilon}}, R(W, \tilde{\epsilon}))$, where $R(W, \tilde{\epsilon})$ is the piecewise bound defined in §1 (validated by Lemma 3.3).*

*Proof.*
If $n = 0$, $B$ has a single root $u_0 \in U_0$ branching directly to $\mathrm{accept}$ with probability $p_{u_0, \mathrm{acc}}$; we accept iff $p_{u_0, \mathrm{acc}} \ge 1 - \tilde{\epsilon}$. Assume $n \ge 1$.

For each $s \in \{0, 1, \dots, n\}$, let $L_s$ be the least common multiple of the denominators of all edge probabilities leaving layer $U_{2s}$ in the input program $B$, and let $\Delta_t := \prod_{s=0}^t L_s$. Note that
$$\Delta_t \le \prod_{e \in E_{\mathrm{prob}}(B)} \operatorname{denom}(p_e) \implies \log_2 \Delta_t \le \sum_{e \in E_{\mathrm{prob}}(B)} \log_2 \operatorname{denom}(p_e) \le S.$$

We inductively construct layered `BP-OBDD`s $B^{(0)}, B^{(1)}, \dots, B^{(n-1)}$ with $B^{(0)} := B$. For each $t \in \{0, \dots, n - 1\}$, $B^{(t)}$ consists of:
- a deterministic OBDD prefix $D^{(t)}$ over $x_1, \dots, x_t$ whose leaves map into $P^{(t)} \cup \{\mathrm{reject}\}$, where $P^{(t)}$ is a set of active probabilistic nodes;
- rational edge probabilities $p^{(t)}_{u, v} \in \mathbb{Q}_{\ge 0}$ ($\sum_{v \in V_{2t+1}} p^{(t)}_{u, v} = 1$) from each $u \in P^{(t)}$ to the original deterministic layer $V_{2t+1}$ of $B$;
- the original layers $V_{2t+1}, U_{2t+2}, \dots, U_{2n}, \{\mathrm{accept}, \mathrm{reject}\}$ of $B$ unchanged below $P^{(t)}$.

We maintain five invariants for $t = 0, \dots, n - 1$:
- **(I0) Reachability:** Every $u \in P^{(t)}$ is reachable from the root of $B^{(t)}$ by at least one prefix $a \in \{0, 1\}^t$ in $D^{(t)}$.
- **(I1) Exactness on active paths:** For every prefix $a \in \{0, 1\}^t$ and suffix $z \in \{0, 1\}^{n-t}$: if $D^{(t)}(a) = \mathrm{reject}$ then $\Pr[B^{(t)}(az) \text{ accepts}] = 0$; if $D^{(t)}(a) = u \in P^{(t)}$ then $\Pr[B^{(t)}(az) \text{ accepts}] = \Pr[B(az) \text{ accepts}]$.
- **(I2) Satisfiability preservation:** $B^{(t)}$ is satisfiable iff $B$ is satisfiable.
- **(I3) Bounded active width:** $|P^{(t)}| \le R(W, \tilde{\epsilon})$.
- **(I4) Bounded denominators:** Every edge probability $p^{(t)}_{u, v}$ ($u \in P^{(t)}, v \in V_{2t+1}$) is an integer multiple of $1/\Delta_t$.

At $t = 0$, $D^{(0)}$ is empty, $P^{(0)} = \{u_0\}$ has size $1 \le R(W, \tilde{\epsilon})$, and all five invariants hold trivially.

**Round $t \to t + 1$ ($0 \le t \le n - 1$):**
If $P^{(t)} = \emptyset$, then by (I1) every input has acceptance probability $0$ in $B^{(t)}$, so by (I2) we halt and output `UNSATISFIABLE`. Otherwise let $P^{(t)} = \{u_1, \dots, u_k\}$ with $1 \le k \le R(W, \tilde{\epsilon})$. Let $U_{2t+2} = \{w_1, \dots, w_m\}$ ($1 \le m \le W$).

1. **Layer swap ($P^{(t)}$ past $V_{2t+1}$):**
   Convert each $u_i \in P^{(t)}$ into a deterministic node querying $x_{t+1}$, with $0$-edge to a fresh node $v_i^0$ and $1$-edge to a fresh node $v_i^1$. Let $V_{\mathrm{cand}} := \{v_i^b : i \in [k],\; b \in \{0, 1\}\}$ ($|V_{\mathrm{cand}}| = 2k$). For each $v_i^b \in V_{\mathrm{cand}}$ and each $w_s \in U_{2t+2}$, set
   $$q_{v_i^b, s} := \sum_{\substack{v \in V_{2t+1} \\ e(v, b) = w_s}} p^{(t)}_{u_i, v}.$$
   Then $q_{v_i^b} = (q_{v_i^b, 1}, \dots, q_{v_i^b, m}) \in \Delta_{m-1}$ is an integer multiple of $1/\Delta_t$ in every coordinate. Every $v_i^b \in V_{\mathrm{cand}}$ is reachable by appending $b$ to a prefix reaching $u_i$ (by (I0)), and for any suffix $z \in \{0, 1\}^{n-t-1}$, letting $y_z \in [0, 1]^m$ denote the vector of acceptance probabilities of $B$ on $z$ starting from $w_1, \dots, w_m \in U_{2t+2}$, we have $q_{v_i^b} \cdot y_z = \Pr[B^{(t)}(abz) \text{ accepts}] = \Pr[B(abz) \text{ accepts}]$ for any prefix $a$ reaching $u_i$.

2. **Final round ($t = n - 1$):**
   Here $U_{2n} = \{w_1, \dots, w_m\}$ branches directly to $\mathrm{accept}$ with known rational vector $y_\emptyset = (p_{w_1, \mathrm{acc}}, \dots, p_{w_m, \mathrm{acc}}) \in [0, 1]^m$. For every $v_i^b \in V_{\mathrm{cand}}$, compute the exact acceptance probability $p_{\mathrm{acc}}(v_i^b) := q_{v_i^b} \cdot y_\emptyset$. Output `SATISFIABLE` iff at least one $v_i^b \in V_{\mathrm{cand}}$ satisfies $p_{\mathrm{acc}}(v_i^b) \ge 1 - \tilde{\epsilon}$.
   *Correctness:* By (I0)–(I2) and the promise $\Pr[B(x) \text{ accepts}] \in [0, \epsilon] \cup [1 - \epsilon, 1]$ with $\epsilon \le \tilde{\epsilon} < 1/2$, we have $\Pr[B(x) \text{ accepts}] \ge 1 - \epsilon \iff \Pr[B(x) \text{ accepts}] \ge 1 - \tilde{\epsilon}$. Every reachable leaf of the swapped program is a node $v_i^b \in V_{\mathrm{cand}}$ (or $\mathrm{reject}$), so $B^{(n-1)}$ (hence $B$) is satisfiable iff some $v_i^b$ has $q_{v_i^b} \cdot y_\emptyset \ge 1 - \tilde{\epsilon}$.

3. **LP pruning (for $t < n - 1$):**
   Initialize $V_{\mathrm{cur}} := V_{\mathrm{cand}}$. Repeatedly scan $v \in V_{\mathrm{cur}}$ and test feasibility over $y \in \mathbb{R}^m$ of the rational linear program $\mathrm{LP}(v; V_{\mathrm{cur}}, \tilde{\epsilon})$:
   $$q_v \cdot y \ge 1 - \tilde{\epsilon}, \qquad q_{v'} \cdot y \le \tilde{\epsilon} \;\; (\forall v' \in V_{\mathrm{cur}} \setminus \{v\}), \qquad 0 \le y_s \le 1 \;\; (\forall s \in [m]). \tag{3}$$
   Whenever $\mathrm{LP}(v; V_{\mathrm{cur}}, \tilde{\epsilon})$ is infeasible, delete $v$ from $V_{\mathrm{cur}}$ and redirect the unique incoming edge of $v$ (from its parent $u_i$) to $\mathrm{reject}$, then restart the scan. Stop when every $v \in V_{\mathrm{cur}}$ has a feasible LP (or $V_{\mathrm{cur}} = \emptyset$).

   *Verification of invariants across each deletion:*
   - **(I0) & (I1):** Deleting $v$ only redirects the single edge entering $v$ to $\mathrm{reject}$; all remaining $v' \in V_{\mathrm{cur}}$ retain their incoming edges and exact probabilities to $U_{2t+2}$.
   - **(I2):** Suppose before deleting $v$, some $v^* \in V_{\mathrm{cur}}$ and suffix $z^*$ satisfied $q_{v^*} \cdot y_{z^*} \ge 1 - \epsilon$. If $v \neq v^*$, then $v^*$ remains. If $v = v^*$, then $y_{z^*} \in [0, 1]^m$ satisfies $q_{v^*} \cdot y_{z^*} \ge 1 - \epsilon \ge 1 - \tilde{\epsilon}$. Because $\mathrm{LP}(v^*; V_{\mathrm{cur}}, \tilde{\epsilon})$ is infeasible, there must exist $v' \in V_{\mathrm{cur}} \setminus \{v^*\}$ such that $q_{v'} \cdot y_{z^*} > \tilde{\epsilon} \ge \epsilon$. Since $v'$ is reachable from the root by some prefix $a'b'$ in the current program, (I1) and the promise on $B$ give $q_{v'} \cdot y_{z^*} = \Pr[B(a'b'z^*) \text{ accepts}] \in [0, \epsilon] \cup [1 - \epsilon, 1]$. As $\epsilon < 1/2$, we have $\epsilon < 1 - \epsilon$, forcing $q_{v'} \cdot y_{z^*} \ge 1 - \epsilon$. Thus $v'$ witnesses satisfiability after deleting $v^*$.
   - **(I3) at termination:** Let $V_{\mathrm{cur}} = \{v_1, \dots, v_r\}$. If $r = 0$, $|V_{\mathrm{cur}}| = 0 \le R(W, \tilde{\epsilon})$. If $r \ge 1$, each $v_i$ has a feasible solution $y_i \in [0, 1]^m$ to (3), so $q_{v_i} \cdot y_i \ge 1 - \tilde{\epsilon}$ and $q_{v_j} \cdot y_i \le \tilde{\epsilon}$ for all $j \neq i$. By Lemma 3.3 (with dimension $m \le W$ and parameter $\tilde{\epsilon} \in [0, 1/2)$), $r \le R(W, \tilde{\epsilon})$.

4. **Layer merge ($P^{(t+1)} := V_{\mathrm{cur}}$ merged with $U_{2t+2}$):**
   For each $v \in P^{(t+1)}$ and each node $z \in V_{2t+3}$, define
   $$p^{(t+1)}_{v, z} := \sum_{s=1}^m q_{v, s} \cdot p^{\mathrm{orig}}_{w_s, z},$$
   where $p^{\mathrm{orig}}_{w_s, z}$ is the edge probability from $w_s \in U_{2t+2}$ to $z \in V_{2t+3}$ in $B$. This preserves all path probabilities (hence (I0)–(I3)), and since each $q_{v, s}$ is an integer multiple of $1/\Delta_t$ and each $p^{\mathrm{orig}}_{w_s, z}$ is an integer multiple of $1/L_{t+1}$, every $p^{(t+1)}_{v, z}$ is an integer multiple of $1/(\Delta_t L_{t+1}) = 1/\Delta_{t+1}$, maintaining (I4).

**Running time:**
At each round $t \in \{0, \dots, n - 2\}$, we start with $2k \le 2 R(W, \tilde{\epsilon})$ candidate nodes. Each LP feasibility test has $m \le W \le S$ variables, at most $2 R(W, \tilde{\epsilon}) + 2W$ constraints, and rational coefficients with binary encoding length $O(\log \Delta_t + b_{\tilde{\epsilon}}) = O(S + b_{\tilde{\epsilon}})$ (by (I4) and $\log_2 \Delta_t \le S$). Each deletion reduces $|V_{\mathrm{cur}}|$ by $1$, so at most $\sum_{j=1}^{2k} j \le 2 R(W, \tilde{\epsilon})^2 + R(W, \tilde{\epsilon})$ LPs are solved per round. Solving each rational LP via Khachiyan's ellipsoid method (L. G. Khachiyan, *Dokl. Akad. Nauk SSSR* **244**(5):1093–1096 / *Soviet Math. Dokl.* **20**(1):191–194, 1979) takes deterministic time $\operatorname{poly}(S, b_{\tilde{\epsilon}}, R(W, \tilde{\epsilon}))$. Across all $n \le S$ rounds, the total deterministic running time is $\operatorname{poly}(S, b_{\tilde{\epsilon}}, R(W, \tilde{\epsilon}))$. $\square$

---

### Corollary 1.1 ($\mathrm{P}$ for $\epsilon = O(W^{-1/2})$ Bounded Away from $1/2$)
*For every pair of constants $C > 0$ and $\delta \in (0, 1/2)$, `BOUNDED-WIDTH-BP-OBDD-SAT` restricted to width-$W$ layered `BP-OBDD`s with error $\epsilon \le \min(C/\sqrt{W}, 1/2 - \delta)$ is in $\mathrm{P}$.*

*Proof.*
Fix rational constants $C_0 \in \mathbb{Q}_{>0}$ with $C_0 \ge C$ and $\delta_0 \in \mathbb{Q} \cap (0, \delta]$. Given $B$ of width $W \ge 1$, compute the exact integer square root $s := \lfloor \sqrt{W} \rfloor \ge 1$ in $O(\log^2(W + 1))$ time, and set the rational parameter
$$\tilde{\epsilon} := \min\!\left(\frac{C_0}{s},\; \frac{1}{2} - \delta_0\right) \in \mathbb{Q}.$$
Because $s \le \sqrt{W} < s + 1 \le 2s$, we have $\frac{C}{\sqrt{W}} \le \frac{C_0}{s} < \frac{2 C_0}{\sqrt{W}}$, so $\epsilon \le \tilde{\epsilon} \le \frac{1}{2} - \delta_0 < \frac{1}{2}$ and $b_{\tilde{\epsilon}} = O_{C,\delta}(\log(W + 1))$.
- If $W > 64 C_0^2$, then $2s \ge s + 1 > \sqrt{W} > 8 C_0$, so $s > 4 C_0$ and hence $0 < \tilde{\epsilon} \le \frac{C_0}{s} < \min\!\big(\frac{2C_0}{\sqrt{W}}, \frac{1}{4}\big)$. Therefore $d := \max(1, \lceil 32 W \tilde{\epsilon}^2 \rceil) \le \max(1, \lceil 128 C_0^2 \rceil) =: d_0$ (a constant depending only on $C$), and the piecewise definition of $R(W, \tilde{\epsilon})$ (whose branches on $0 < \tilde{\epsilon} \le \frac{1}{4}$ both include the Lemma 3.3(3) bound) gives $R(W, \tilde{\epsilon}) \le 2(4/3)^d\binom{W + d - 1}{d} \le 2(4/3)^{d_0}\binom{W + d_0 - 1}{d_0} = O_C(W^{d_0}) = \operatorname{poly}(W)$ (using monotonicity of $(4/3)^d\binom{W+d-1}{d}$ in $d \ge 1$, since $\frac{4}{3}\frac{W+d}{d+1} > 1$).
- If $W \le 64 C_0^2$, then Lemma 3.3(4) directly gives $R(W, \tilde{\epsilon}) \le (1 + \frac{1}{2\delta_0})^{64 C_0^2} = O_{C,\delta}(1)$.

In both cases $R(W, \tilde{\epsilon}) = O_{C,\delta}(W^{d_0}) = \operatorname{poly}(S)$, so Theorem 1 decides satisfiability in deterministic polynomial time. (Note that if $\epsilon \le \min(W^{-1/2}, 1/4)$ is given directly, Lemma 3.3(2) yields linear surviving width $R(W, \epsilon) \le \lfloor \frac{40}{9} W \rfloor$.) $\square$

---

### Corollary 1.2 (Quasi-Polynomial and Subexponential Bounds for $\epsilon = W^{o(1)}/\sqrt{W}$)
*Let $g : \mathbb{N} \to \mathbb{R}_{>0}$ be any function, and consider `BOUNDED-WIDTH-BP-OBDD-SAT` on instances $(B, \epsilon)$ (with rational $\epsilon \in \mathbb{Q}$ given in binary, width $W$, encoding size $S$) promised to satisfy $\epsilon \le \min(g(W)/\sqrt{W}, 1/4)$.*
1. *If $g(W) = O((\log_2(W+2))^k)$ for a constant $k \ge 0$, then the problem is in $\mathrm{QP} = \mathrm{DTIME}(2^{\operatorname{polylog}(S)})$. Hence it is not $\mathrm{NP}$-hard under polynomial-time reductions unless $\mathrm{NP} \subseteq \mathrm{QP}$.*
2. *If $g(W) = W^{o(1)}$ (i.e., $\lim_{W \to \infty} \frac{\log g(W)}{\log W} = 0$), then the problem is in $\mathrm{SUBEXP} = \bigcap_{\gamma > 0} \mathrm{DTIME}(2^{S^\gamma})$. Hence it is not $\mathrm{NP}$-hard under polynomial-time reductions unless $\mathrm{NP} \subseteq \mathrm{SUBEXP}$ (which contradicts ETH).*

*Proof.*
Run Theorem 1 with $\tilde{\epsilon} = \epsilon$ (so $b_{\tilde{\epsilon}} \le S$). If $\epsilon = 0$, $R(W, 0) = W \le S$. If $0 < \epsilon \le \min(g(W)/\sqrt{W}, 1/4)$, then $d = \max(1, \lceil 32 W \epsilon^2 \rceil) \le \max(1, \lceil 32 g(W)^2 \rceil) \le 1 + 32 g(W)^2$, and by the piecewise definition of $R(W, \epsilon)$ (both the $0 < \epsilon \le \min(W^{-1/2}, \frac{1}{4})$ and $W^{-1/2} < \epsilon \le \frac{1}{4}$ branches include the Lemma 3.3(3) bound),
$$R(W, \epsilon) \le 2\left(\frac{4}{3}\right)^d \binom{W + d - 1}{d} \le 2\left(\frac{4}{3}(W + d)\right)^d.$$
- In (1), $d = O((\log_2(W+2))^{2k})$, so $R(W, \epsilon) = 2^{O((\log_2(W+2))^{2k+1})} \le 2^{O((\log_2(S+2))^{2k+1})}$, giving total time $\operatorname{poly}(S, R(W, \epsilon)) = 2^{O((\log_2(S+2))^{2k+1})}$.
- In (2), fix any $\gamma > 0$. Since $g(W) = W^{o(1)}$, there exists $W_1(\gamma) \ge 2$ such that for all $W \ge W_1(\gamma)$, both $1 + 32 g(W)^2 \le W$ and $(1 + 32 g(W)^2)\log_2(3W) \le W^{\gamma/2}$ hold. For $W < W_1(\gamma)$, since $\epsilon \le 1/4$, we have $d \le \max(1, \lceil 2 W_1(\gamma) \rceil) = O_\gamma(1)$, so $R(W, \epsilon) = O_\gamma(1)$. For $W \ge W_1(\gamma)$, $d \le W$ implies $\frac{4}{3}(W + d) \le \frac{8}{3}W < 3W$, so $R(W, \epsilon) \le 2 \cdot 2^{d \log_2(3W)} \le 2 \cdot 2^{W^{\gamma/2}} \le 2 \cdot 2^{S^{\gamma/2}}$. Thus the running time $\operatorname{poly}(S, R(W, \epsilon))$ is $O_\gamma(2^{S^\gamma})$ for every $\gamma > 0$, placing the problem in $\mathrm{SUBEXP}$. If a language $L \in \mathrm{NP}$ reduced to it in polynomial time, mapping an input of bit-length $N$ to an instance of size $S \le c_0 N^K$, then for every $\eta > 0$, running the $\mathrm{SUBEXP}$ algorithm with $\gamma = \eta/(2K)$ would decide $L$ in time $O_\eta(2^{(c_0 N^K)^{\eta/(2K)}}) = O_\eta(2^{c_0^{\eta/(2K)} N^{\eta/2}}) = O_\eta(2^{N^\eta})$, placing $\mathrm{NP} \subseteq \mathrm{SUBEXP}$. In particular, deduplicating any $n$-variable 3-CNF formula gives input bit-length $N = O(n^3 \log n)$, so choosing $\gamma = 1/(8K)$ yields $S^\gamma = O(n^{3/8} (\log n)^{1/8})$ and solves `3-SAT` in deterministic time $O(2^{O(n^{3/8} (\log n)^{1/8})}) = 2^{o(n)}$, refuting ETH. *(If $\epsilon$ is not part of the input and $g(W)$ is polynomial-time computable, the same argument applies with $\tilde{\epsilon} = \min(\lceil g(W) \rceil / \lfloor \sqrt{W} \rfloor, 1/4)$.)* $\square$

---

### Corollary 1.3 (Equivalence in $\mathrm{P}$ up to $\epsilon = O(W^{-1})$)
*For every pair of constants $C > 0$ and $\delta \in (0, 1/4)$, the promise equivalence problem for pairs $(B_0, B_1)$ of same-order layered `BP-OBDD`s of width at most $W$ and error $\epsilon \le \min(C/W, 1/4 - \delta)$ is in $\mathrm{P}$.*

*Proof.*
Form the standard layered cross-product $B := B_0 \oplus B_1$ (`TR97-060` §2 & Cor. 5.3): each layer $\ell \in \{0, \dots, 2n\}$ of $B$ is $L_\ell(B_0) \times L_\ell(B_1)$ of size at most $W' := W^2$; probabilistic transitions multiply edge probabilities $(u, u') \to (v, v')$ with probability $p^{(0)}_{u, v} p^{(1)}_{u', v'}$; deterministic transitions route $(v, v')$ on $x_t = b$ to $(e_0(v, b), e_1(v', b))$; and each final node $(w, w') \in U_{2n}(B)$ accepts with probability
$$p^{\oplus}_{(w, w'), \mathrm{acc}} := p^{(0)}_{w, \mathrm{acc}}(1 - p^{(1)}_{w', \mathrm{acc}}) + (1 - p^{(0)}_{w, \mathrm{acc}}) p^{(1)}_{w', \mathrm{acc}}.$$
For every input $a \in \{0, 1\}^n$, letting $p_i := \Pr[B_i(a) \text{ accepts}] \in [0, \epsilon] \cup [1 - \epsilon, 1]$, independence of the two coordinates gives $\Pr[B(a) \text{ accepts}] = p_0(1 - p_1) + (1 - p_0)p_1$:
- If $B_0(a) = B_1(a)$ (either $p_0, p_1 \le \epsilon$, or $1-p_0, 1-p_1 \le \epsilon$), then $\Pr[B(a) \text{ accepts}] \le 2\epsilon$.
- If $B_0(a) \neq B_1(a)$ (one $\ge 1 - \epsilon$ and the other $\le \epsilon$), then $\Pr[B(a) \text{ accepts}] \ge (1 - \epsilon)^2 \ge 1 - 2\epsilon$.

Hence $B$ has width at most $W' = W^2$, encoding size polynomial in $|B_0| + |B_1|$, and error $\epsilon' \le 2\epsilon \le \min\!\big(\frac{2C}{\sqrt{W'}}, \frac{1}{2} - 2\delta\big)$. Moreover, $B_0 \equiv B_1$ iff $B$ is unsatisfiable. Applying Corollary 1.1 (with constants $2C$ and $2\delta$) decides equivalence in deterministic polynomial time. $\square$

---

## 5. Reed–Solomon Witness-Consistency Construction and Proof of Theorem 2

We now prove that the exponent $1/2$ in Theorem 1 is **exact**: for every constant $\delta > 0$, `BOUNDED-WIDTH-BP-OBDD-SAT` with error $\epsilon \le W^{-(1/2 - \delta)}$ is $\mathrm{NP}$-complete, even for uniform-coin, one-sided-error `BP-OBDD`s with a single probabilistic node.

### Construction 5.1 (The Reed–Solomon 3-SAT `BP-OBDD` $B_{\Phi, p}$)
Let $\Phi$ be a 3-CNF formula over Boolean variables $x_1, \dots, x_n$ ($n \ge 1$) with $m \ge 1$ clauses $C_1, \dots, C_m$, where clause $C_j = \ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3}$ (if any clause has fewer than $3$ literals, repeat one literal). For each $k = 3(j-1) + (t-1) \in \{0, 1, \dots, 3m - 1\}$ ($1 \le j \le m$, $1 \le t \le 3$), let $\mathrm{var}(k) \in \{1, \dots, n\}$ and $\mathrm{pol}(k) \in \{0, 1\}$ denote the variable index and polarity of literal $\ell_{j, t}$ ($\mathrm{pol}(k) = 1$ for $x_{\mathrm{var}(k)}$, $\mathrm{pol}(k) = 0$ for $\neg x_{\mathrm{var}(k)}$).

Let $p \ge 3$ be a prime. Since $p$ is an odd prime, it is not a power of $2$, so
$$b := \lfloor \log_2 p \rfloor \ge 1 \qquad \text{satisfies} \qquad 2^b \le p - 1 < p.$$
Set $L := 3m$, $D := \lceil L / b \rceil \ge 1$, and $N := n + L$. Introduce $N$ Boolean variables in fixed order:
$$x_1, \dots, x_n,\; y_0, y_1, \dots, y_{L-1}.$$
Partition $\{0, \dots, L-1\}$ into $D$ blocks of size at most $b$, writing each $k \in \{0, \dots, L-1\}$ uniquely as $k = u b + v$ with $u = \lfloor k / b \rfloor \in \{0, \dots, D-1\}$ and $v = k \bmod b \in \{0, \dots, b-1\}$. For any $(x, y) \in \{0, 1\}^n \times \{0, 1\}^L$ and $u \in \{0, \dots, D-1\}$, define the block integers
$$Y_u(y) := \sum_{\substack{0 \le v < b \\ u b + v < L}} y_{u b + v} 2^v, \qquad X_u(x) := \sum_{\substack{0 \le v < b \\ u b + v < L}} x_{\mathrm{var}(u b + v)} 2^v,$$
and the polynomial $P_{x, y}(Z) \in \mathbb{F}_p[Z]$ of degree at most $D - 1$:
$$P_{x, y}(Z) := \sum_{u=0}^{D-1} \big(Y_u(y) - X_u(x)\big) Z^u \pmod p.$$
For each fixed $r \in \mathbb{F}_p = \{0, 1, \dots, p-1\}$, precompute the constant weights (with $0^0 := 1$):
$$\beta_k(r) := 2^v r^u \bmod p \quad (0 \le k = ub + v < L), \qquad \alpha_i(r) := \left(- \sum_{\substack{0 \le k < L \\ \mathrm{var}(k) = i}} \beta_k(r)\right) \bmod p \quad (1 \le i \le n).$$
By linearity, for every $(x, y) \in \{0, 1\}^{n+L}$ and every $r \in \mathbb{F}_p$:
$$P_{x, y}(r) \equiv \sum_{i=1}^n \alpha_i(r) x_i + \sum_{k=0}^{L-1} \beta_k(r) y_k \pmod p. \tag{4}$$

We define the layered uniform-coin `BP-OBDD` $B_{\Phi, p}$ on variables $(x_1, \dots, x_n, y_0, \dots, y_{L-1})$ as follows:
- **Layer $U_0$ (probabilistic root, size $1$):** A single node $u_0$ with $p$ outgoing edges (uniform probability $1/p$, no parallel edges) to the $p$ distinct nodes $(r, 0)$ in $V_1$, for $r \in \mathbb{F}_p$.
- **Phase 1 — Reading $x_1, \dots, x_n$:**
  - $V_1$ (querying $x_1$, size $p$) has nodes $\{(r, 0) : r \in \mathbb{F}_p\}$; $V_{2i-1}$ ($2 \le i \le n$, querying $x_i$, size $p^2$) has nodes $\{(r, s) : r, s \in \mathbb{F}_p\}$.
  - At $V_{2i-1}$, node $(r, s)$ transitions on $x_i = 0$ to $(r, s)$ and on $x_i = 1$ to $(r, (s + \alpha_i(r)) \bmod p)$.
  - Each intermediate probabilistic layer $U_{2i}$ ($1 \le i \le n$, size $p^2$) is an identity layer: every node $(r, s)$ has a single outgoing edge (probability $1$) to $(r, s)$ in the next deterministic layer.
- **Phase 2 — Reading $y_0, \dots, y_{3m-1}$ clause by clause ($j = 1, \dots, m$):**
  Let $k_0 = 3(j-1)$, $k_1 = 3(j-1) + 1$, $k_2 = 3(j-1) + 2$, and include a single clause-failure state $\bot$ in each layer below $U_{2n}$ (with $\bot \to \bot$ on both $0$ and $1$).
  - *Literal $1$ ($y_{k_0}$):* Deterministic layer has nodes $\{(r, s) : r, s \in \mathbb{F}_p\}$ (for $j=1$, size $p^2$) or $\{(r, s) : r, s \in \mathbb{F}_p\} \cup \{\bot\}$ (for $j > 1$, size $p^2 + 1$). On $y_{k_0} = c \in \{0, 1\}$, node $(r, s)$ moves to $(r, (s + c\beta_{k_0}(r)) \bmod p,\; \sigma_1)$ where $\sigma_1 := \mathbf{1}[c = \mathrm{pol}(k_0)] \in \{0, 1\}$. Followed by an identity probabilistic layer of size $2p^2 + 1$ with nodes $\{(r, s, \sigma) : r, s \in \mathbb{F}_p, \sigma \in \{0, 1\}\} \cup \{\bot\}$.
  - *Literal $2$ ($y_{k_1}$):* Deterministic layer of size $2p^2 + 1$. On $y_{k_1} = c \in \{0, 1\}$, node $(r, s, \sigma)$ moves to $(r, (s + c\beta_{k_1}(r)) \bmod p,\; \sigma')$ where $\sigma' := \max(\sigma, \mathbf{1}[c = \mathrm{pol}(k_1)])$. Followed by an identity probabilistic layer of size $2p^2 + 1$.
  - *Literal $3$ ($y_{k_2}$):* Deterministic layer of size $2p^2 + 1$. On $y_{k_2} = c \in \{0, 1\}$:
    - Let $\mathrm{sat} := (\sigma = 1) \lor (c = \mathrm{pol}(k_2))$ and $s' := (s + c\beta_{k_2}(r)) \bmod p$.
    - If $j < m$: $(r, s, \sigma)$ moves to $(r, s')$ if $\mathrm{sat}$ holds, and to $\bot$ otherwise; followed by an identity probabilistic layer of size $p^2 + 1$ with nodes $\{(r, s)\} \cup \{\bot\}$.
    - If $j = m$: $(r, s, \sigma)$ moves to the sink $\mathrm{accept}$ if ($\mathrm{sat}$ holds and $s' = 0$), and to the sink $\mathrm{reject}$ otherwise; $\bot$ moves to $\mathrm{reject}$. Final layer $U_{2N} = \{\mathrm{accept}, \mathrm{reject}\}$ (size $2$).

### Lemma 5.2 (Exact Properties of $B_{\Phi, p}$)
*For every 3-CNF formula $\Phi$ with $n \ge 1$ variables, $m \ge 1$ clauses, and every prime $p \ge 3$:*
1. $B_{\Phi, p}$ is a strictly layered uniform-coin `BP-OBDD` with no parallel edges, a single non-trivial probabilistic node (the root $u_0$), exact width $W = 2 p^2 + 1$, and binary encoding size $O((n + m) p^2 \log((n + m) p))$. It is constructible in deterministic time $O((n + m) p^2 \operatorname{poly}(\log((n + m) p)))$.
2. For every $(x, y) \in \{0, 1\}^{n + 3m}$:
   - If $y_k = x_{\mathrm{var}(k)}$ for all $k \in \{0, \dots, 3m-1\}$ and every clause $C_j(y_{3j-3}, y_{3j-2}, y_{3j-1}) = 1$, then $\Pr[B_{\Phi, p}(x, y) \text{ accepts}] = 1$.
   - Otherwise, $\Pr[B_{\Phi, p}(x, y) \text{ accepts}] \le \frac{D - 1}{p} < \frac{3m}{p \lfloor \log_2 p \rfloor}$.
3. Consequently, whenever $\frac{D - 1}{p} < \frac{1}{2}$, $B_{\Phi, p}$ has one-sided error at most $\epsilon = \frac{D - 1}{p}$, and $B_{\Phi, p}$ is satisfiable if and only if $\Phi$ is satisfiable.

*Proof.*
1. Every layer size lies in $\{1, 2, p, p^2, p^2 + 1, 2p^2 + 1\}$, so the exact width is $W = 2p^2 + 1$ (since $p \ge 3 \implies 2p^2 + 1 \ge 19 > p^2 + 1$). There are $2(n + 3m) + 1$ layers, and each transition table entry is computed by elementary arithmetic modulo $p$.
2. Fix any $(x, y) \in \{0, 1\}^{n + 3m}$. Notice that in branch $r \in \mathbb{F}_p$, the deterministic path avoids $\bot$ and satisfies the last clause iff every clause $C_j$ is satisfied by $(y_{3j-3}, y_{3j-2}, y_{3j-1})$; when it does, the final residue is $s' = P_{x, y}(r) \bmod p$ by (4), so branch $r$ reaches $\mathrm{accept}$ iff $P_{x, y}(r) \equiv 0 \pmod p$.
   - If every clause is satisfied by $y$ and $y_k = x_{\mathrm{var}(k)}$ for all $k$, then $Y_u(y) = X_u(x)$ for all $u$, so $P_{x, y}(Z) \equiv 0$ identically; all $p$ branches reach $\mathrm{accept}$, giving probability $1$.
   - If some clause $C_j$ is falsified by $y$, then every branch enters $\bot$ at clause $j$ and reaches $\mathrm{reject}$, giving probability $0 \le \frac{D - 1}{p}$.
   - If every clause is satisfied by $y$ but $y_k \neq x_{\mathrm{var}(k)}$ for some $k = ub + v$, then because $0 \le Y_u(y), X_u(x) \le 2^b - 1 < p$ and binary representations on $\{0, \dots, 2^b - 1\}$ are unique, $Y_u(y) \neq X_u(x)$ and $|Y_u(y) - X_u(x)| < p$, hence $Y_u(y) - X_u(x) \not\equiv 0 \pmod p$. Thus $P_{x, y}(Z) \in \mathbb{F}_p[Z]$ is a nonzero polynomial of degree at most $D - 1$. Over the field $\mathbb{F}_p$, it has at most $D - 1$ roots, so at most $D - 1$ branches accept, giving probability at most $\frac{D - 1}{p}$. Since $D - 1 = \lceil 3m/b \rceil - 1 < 3m/b = \frac{3m}{\lfloor \log_2 p \rfloor}$, the second inequality follows.
3. If $\Phi$ has a satisfying assignment $x^* \in \{0, 1\}^n$, setting $y^*_k := x^*_{\mathrm{var}(k)}$ yields $\Pr[B_{\Phi, p}(x^*, y^*) \text{ accepts}] = 1$. Conversely, if $\Phi$ is unsatisfiable, no pair $(x, y)$ can simultaneously satisfy all clauses on $y$ and satisfy $y_k = x_{\mathrm{var}(k)}$ for all $k$, so every $(x, y)$ has acceptance probability $\le \frac{D - 1}{p} < 1 - \frac{D - 1}{p}$. $\square$

*Remark (Literal `TR97-060` Def. 1.1 reachability).* Deleting all unreachable (in-degree-$0$) non-root internal nodes from $B_{\Phi, p}$ layer by layer in linear time yields a layered uniform-coin `BP-OBDD` $B'_{\Phi, p}$ with $u_0$ as its unique source (satisfying `TR97-060` Def. 1.1 literally), identical acceptance probabilities on every input, no parallel edges, and the single probabilistic root $u_0$ (since all $p$ nodes of $V_1$ are directly reached from $u_0$, and every other probabilistic node has out-degree $1$). Its width $W'$ satisfies $p \le W' \le 2p^2 + 1$, preserving every error and size bound in Theorems 2 and 3(a) (in Theorem 2, $(W')^{-(1/2 - \delta)} \ge W^{-(1/2 - \delta)} > \epsilon$ and $\epsilon < 1/4$ continue to hold; in Theorem 3(a), the choice $2^{\beta n_0} \ge W_0$ ensures $W' \ge p \ge W_0$ as well as $\sqrt{W'} < 2p$).

### Theorem 2 ($\mathrm{NP}$-Completeness for Every $\epsilon \le W^{-(1/2 - \delta)}$)
*For every constant $\delta \in (0, 1/2)$, the promise problem `BOUNDED-WIDTH-BP-OBDD-SAT` for layered `BP-OBDD`s of width $W$ and error $\epsilon \le \min(W^{-(1/2 - \delta)}, 1/4)$ is $\mathrm{NP}$-complete (even restricted to uniform-coin, one-sided-error programs with no parallel edges and a single probabilistic node). Moreover, the corresponding equivalence problem is $\mathrm{coNP}$-complete.*

*Proof.*
**Membership in (promise) $\mathrm{NP}$:** Given a layered `BP-OBDD` $B$ of encoding size $S$ (with arbitrary binary rational probabilities) promised to have error $\epsilon \le 1/4 < 1/2$, an assignment $a \in \{0, 1\}^n$ serves as a witness. Computing the reaching probability distribution layer by layer produces rationals whose denominators divide $\prod_{e \in E_{\mathrm{prob}}(B)} \operatorname{denom}(p_e) \le 2^S$, so exact rational verification of $\Pr[B(a) \text{ accepts}] \ge \frac{1}{2}$ (which holds iff $\Pr[B(a) \text{ accepts}] \ge 1 - \epsilon$, by the promise $\epsilon < 1/2$) runs in deterministic polynomial time.

**$\mathrm{NP}$-hardness:** Fix a constant $\delta \in (0, 1/2)$, and let $K_1 := \lceil 1/(2\delta) \rceil$ and $K_2 := \lceil 1/(1 - 2\delta) \rceil$ (both fixed positive integers depending only on $\delta$). Given a 3-CNF formula $\Phi$ on $n$ variables with $m$ clauses (if $m = 0$, output a trivial width-$1$ always-accepting deterministic `BP-OBDD`; otherwise assume $n, m \ge 1$):
1. Compute the integer $M := \max\!\big(7,\; (6m)^{K_1},\; 4^{K_2}\big) = O_\delta(m^{K_1})$.
2. Find the smallest prime $p \ge M$ deterministically by trial division. By Bertrand's postulate, $M \le p \le 2M$, so trial division inspects at most $M$ integers up to $\sqrt{2M}$, taking time $O(M^{3/2}\operatorname{poly}(\log M)) = \operatorname{poly}(m)$.
3. Construct and output $B_{\Phi, p}$ from Construction 5.1 (optionally pruning unreachable in-degree-$0$ non-root nodes as in the remark above, together with the exact rational error $\epsilon := \frac{D - 1}{p}$ if the problem expects an explicit error parameter).

Since $p \le 2M = O_\delta(m^{K_1})$, the construction runs in deterministic polynomial time in $n + m$. By Lemma 5.2, $B_{\Phi, p}$ has width $W = 2p^2 + 1$ and one-sided error at most $\epsilon = \frac{D - 1}{p}$. Verify both error bounds:
- Since $p \ge 7$, $2p^2 + 1 < 3p^2$, and since $1/2 - \delta \in (0, 1/2)$,
  $$W^{1/2 - \delta} = (2p^2 + 1)^{1/2 - \delta} < (3p^2)^{1/2 - \delta} = 3^{1/2 - \delta} p^{1 - 2\delta} < 2 p^{1 - 2\delta}.$$
  Because $p \ge (6m)^{K_1} \ge (6m)^{1/(2\delta)}$, we have $6m \le p^{2\delta}$, and since $b = \lfloor \log_2 p \rfloor \ge 2$,
  $$\epsilon = \frac{D - 1}{p} < \frac{3m}{p b} < \frac{3m}{p} \le \frac{p^{2\delta}/2}{p} = \frac{1}{2 p^{1 - 2\delta}} < \frac{1}{W^{1/2 - \delta}}.$$
- Because $p \ge 4^{K_2} \ge 4^{1/(1 - 2\delta)}$, we have
  $$W^{1/2 - \delta} > (p^2)^{1/2 - \delta} = p^{1 - 2\delta} \ge 4 \implies \epsilon < \frac{1}{W^{1/2 - \delta}} < \frac{1}{4}.$$

By Lemma 5.2(3), $\Phi \in \text{3-SAT} \iff B_{\Phi, p}$ is satisfiable.

**$\mathrm{coNP}$-completeness of equivalence:** $B_{\Phi, p}$ is unsatisfiable iff $B_{\Phi, p} \equiv B_{\mathbf{0}}$, where $B_{\mathbf{0}}$ is the width-$1$, error-$0$ deterministic `BP-OBDD` over the same variable order rejecting all inputs. Membership in (promise) $\mathrm{coNP}$ follows from guessing an input $a$ witnessing $\Pr[B_0(a)=1] \ge 1-\epsilon$ and $\Pr[B_1(a)=1] \le \epsilon$ (or vice versa). $\square$

---

## 6. Proof of Theorem 3: Exact Sharpness of the $\Theta(W^{-1/2})$ Phase Transition

### Theorem 3(a) (ETH Lower Bound for Every $\epsilon = \omega(W^{-1/2})$)
*Let $g : \mathbb{N} \to \mathbb{R}_{>0}$ be any function satisfying $\lim_{W \to \infty} g(W) = \infty$. If `BOUNDED-WIDTH-BP-OBDD-SAT` restricted to uniform-coin, one-sided-error, single-probabilistic-root layered `BP-OBDD`s with error $\epsilon \le \min(g(W)/\sqrt{W}, 1/4)$ is in $\mathrm{P}$, then the Exponential Time Hypothesis (ETH) is false: for every $\gamma > 0$, `3-SAT` on $n$ variables is solvable in deterministic time $O(2^{\gamma n})$.*

*Proof.*
Suppose there is a deterministic algorithm $\mathcal{A}$ running in time at most $A_0 S^c$ (for constants $A_0 \ge 1$, $c \ge 1$) that solves `BOUNDED-WIDTH-BP-OBDD-SAT` on all layered uniform-coin `BP-OBDD`s of encoding bit-size $S$, width $W$, and one-sided error $\epsilon \le \min(g(W)/\sqrt{W}, 1/4)$ (whether or not the exact rational $\epsilon$ is provided alongside $B$).

Fix any constant $\gamma > 0$. By the deterministic Sparsification Lemma of Impagliazzo, Paturi, and Zane (2001, *"Which Problems Have Strongly Exponential Complexity?"*, *J. Comput. Syst. Sci.* **63**(4):512–530, `DOI:10.1006/jcss.2001.1774`, Corollary 1, p. 523 — deduced from Theorem 1 for $k$-Set Cover, p. 520; prelim. *FOCS 1998*, pp. 653–662), for $\eta := \gamma / 3$ there exists a constant $C_\eta \ge 1$ such that any 3-CNF formula $\Phi$ on $n$ variables can be written in deterministic time $O(n^{O(1)} 2^{\frac{\gamma}{3} n})$ as a disjunction $\bigvee_{j=1}^t \Phi_j$ of $t \le 2^{\frac{\gamma}{3} n}$ 3-CNF formulas on $n$ variables, each having $m_j \le C_\eta n$ clauses.

Choose a positive rational constant $\beta \in \mathbb{Q}_{>0}$ satisfying $\beta \le \min\!\big(\frac{\gamma}{6c}, \frac{\gamma}{6}\big)$. Since $\lim_{W \to \infty} g(W) = \infty$, there exists $W_0 \in \mathbb{N}$ such that
$$\forall W \ge W_0, \qquad g(W) \ge \frac{6 C_\eta}{\beta}.$$
Choose a constant integer $n_0 \ge 1$ large enough that $\beta n_0 \ge 3$, $2^{\beta n_0} \ge W_0$, and $2^{\beta n_0} \ge \frac{12 C_\eta}{\beta}$.

Given a 3-CNF formula $\Phi$ on $n$ variables (first deduplicating repeated clauses in linear time):
1. If $n < n_0$, decide satisfiability by brute force over $\{0, 1\}^n$ in $O(1)$ time.
2. If $n \ge n_0$, run the Sparsification Lemma ($\eta = \gamma/3$) to produce $\Phi_1, \dots, \Phi_t$ ($t \le 2^{\frac{\gamma}{3} n}$, $m_j \le C_\eta n$). If any $\Phi_j$ has $m_j = 0$ clauses, accept immediately.
3. Let $M := 2^{\lceil \beta n \rceil}$ (computed in exact integer arithmetic since $\beta \in \mathbb{Q}_{>0}$, satisfying $2^{\beta n} \le M < 2 \cdot 2^{\beta n}$), and find the smallest prime $p \ge M$ deterministically by trial division. By Bertrand's postulate, $M \le p \le 2M < 4 \cdot 2^{\beta n}$, and finding $p$ takes time $O(M^{3/2}\operatorname{poly}(\log M)) = O(n^{O(1)} 2^{\frac{3}{2}\beta n}) = O(n^{O(1)} 2^{\frac{\gamma}{4} n})$ (as $\frac{3}{2}\beta \le \frac{\gamma}{4}$).
4. For each $j = 1, \dots, t$, construct $B_{\Phi_j, p}$ via Construction 5.1 (and exact rational $\epsilon_j := \frac{D_j - 1}{p}$). Check its parameters:
   - Width: $W = 2p^2 + 1 \ge p \ge 2^{\beta n} \ge 2^{\beta n_0} \ge W_0$, and $W = 2p^2 + 1 < 4p^2 \implies \sqrt{W} < 2p$. (As remarked in §5, pruning unreachable in-degree-$0$ non-root nodes yields width $W' \in [p, 2p^2 + 1]$, which likewise satisfies $W' \ge W_0$ and $\sqrt{W'} < 2p$, preserving all bounds below.)
   - Block size: since $p \ge M = 2^{\lceil \beta n \rceil}$, we have $b = \lfloor \log_2 p \rfloor \ge \lceil \beta n \rceil \ge \beta n$.
   - Number of blocks: $D_j = \lceil 3 m_j / b \rceil$, so
     $$D_j - 1 < \frac{3 m_j}{b} \le \frac{3 C_\eta n}{\beta n} = \frac{3 C_\eta}{\beta}.$$
   - Error bound:
     $$\epsilon_j = \frac{D_j - 1}{p} < \frac{3 C_\eta / \beta}{p} < \frac{6 C_\eta / \beta}{\sqrt{W}} \le \frac{g(W)}{\sqrt{W}},$$
     and also $\epsilon_j < \frac{3 C_\eta / \beta}{2^{\beta n_0}} \le \frac{1}{4}$.
   - Encoding size: $S_j = O((n + m_j) p^2 \log((n + m_j) p)) = O(n^2 \cdot 2^{2 \beta n})$.
   - Running $\mathcal{A}$ on $B_{\Phi_j, p}$ (with $\epsilon_j$ if needed) takes time $A_0 S_j^c = O(n^{2c} \cdot 2^{2 c \beta n}) = O(n^{2c} \cdot 2^{\frac{\gamma}{3} n})$ (as $2c\beta \le \frac{\gamma}{3}$) and correctly decides whether $\Phi_j$ is satisfiable (Lemma 5.2(3)).
5. Accept $\Phi$ iff $\mathcal{A}$ accepts at least one $B_{\Phi_j, p}$.

The total deterministic running time for all $n$ is
$$O\!\left(n^{O(1)} 2^{\frac{\gamma}{3} n} + n^{O(1)} 2^{\frac{\gamma}{4} n} + 2^{\frac{\gamma}{3} n} \cdot n^{2c} 2^{\frac{\gamma}{3} n}\right) = O\!\left(n^{O(1)} 2^{\frac{2\gamma}{3} n}\right) = O(2^{\gamma n}).$$
Since $\gamma > 0$ was arbitrary, `3-SAT` violates ETH. $\square$

---

### Theorem 3(b) (Unconditional Tightness of LP-Pruning at $\epsilon = \Theta(W^{-1/2})$)
*For every prime $p \ge 3$ and every integer $1 \le k < p/2$, there exists an explicit layered uniform-coin `BP-OBDD` $B_{\mathrm{RS}}(p, k)$ of width $W = p^2$, one-sided error $\epsilon = k / \sqrt{W} < 1/2$, no parallel edges, and a single probabilistic node (the root), on which Agrawal–Thierauf's LP-pruning algorithm (Theorem 1, run at any error parameter $\tilde{\epsilon} \in [\epsilon, 1/2)$) deletes **zero** nodes during the first $L := \lfloor \log_2 p \rfloor (k + 1)$ rounds, retaining exactly*
$$|P^{(L)}| = 2^L = 2^{\lfloor \log_2 p \rfloor (k+1)} > \left(\frac{\sqrt{W}}{2}\right)^{k+1} = \left(\frac{\sqrt{W}}{2}\right)^{\sqrt{W}\epsilon + 1}$$
*active nodes at layer $2L$. In particular, for any function $\epsilon(W) = \omega(W^{-1/2})$, the LP-pruning algorithm's width blows up super-polynomially in $W$.*

*Proof.*
Let $b := \lfloor \log_2 p \rfloor \ge 1$ (so $p/2 < 2^b \le p - 1$), $L := b(k + 1)$, and $N := 2L$. Order the $2L$ Boolean input variables as $u_0, \dots, u_{L-1}, v_0, \dots, v_{L-1}$. Interpret $u$ and $v$ as two $(k+1)$-tuples of integers in $\{0, \dots, 2^b - 1\} \subset \mathbb{F}_p$:
$$c_j(u) := \sum_{\tau=0}^{b-1} u_{jb + \tau} 2^\tau, \qquad d_j(v) := \sum_{\tau=0}^{b-1} v_{jb + \tau} 2^\tau \qquad (0 \le j \le k),$$
defining the degree-$\le k$ polynomials $f_u(X) := \sum_{j=0}^k c_j(u) X^j$ and $g_v(X) := \sum_{j=0}^k d_j(v) X^j$ in $\mathbb{F}_p[X]$.

Construct $B_{\mathrm{RS}}(p, k)$ as follows:
- Layer $U_0$: single root branching uniformly ($1/p$) to $p$ nodes $(r, 0)$ in $V_1$ ($r \in \mathbb{F}_p$).
- Reading $u_{jb+\tau}$ ($0 \le j \le k$, $0 \le \tau < b$): deterministic transitions map $(r, s) \to (r, s)$ on $0$ and $(r, s) \to (r, (s + 2^\tau r^j) \bmod p)$ on $1$ (with identity probabilistic layers of size $p^2$ in between).
- Reading $v_{jb+\tau}$ ($0 \le j \le k$, $0 \le \tau < b$): deterministic transitions map $(r, s) \to (r, s)$ on $0$ and $(r, s) \to (r, (s - 2^\tau r^j) \bmod p)$ on $1$, except at the final variable $v_{L-1}$ where the updated state $(r, s')$ transitions to $\mathrm{accept}$ iff $s' = 0$ and to $\mathrm{reject}$ otherwise.

**Width and error:** Every layer has size in $\{1, 2, p, p^2\}$, so the exact width is $W = p^2$. On input $(u, v)$, branch $r$ accepts iff $f_u(r) - g_v(r) \equiv 0 \pmod p$. If $u = v$, all $p$ branches accept (probability $1$). If $u \neq v$, uniqueness of binary representations on $\{0, \dots, 2^b - 1\} \subset \{0, \dots, p-1\}$ ensures $f_u - g_v \in \mathbb{F}_p[X]$ is a nonzero polynomial of degree at most $k$, which has at most $k$ roots in $\mathbb{F}_p$; hence $\Pr[B_{\mathrm{RS}}(p, k)(u, v) \text{ accepts}] \le k/p = k/\sqrt{W} = \epsilon < 1/2$.

**Zero deletions across rounds $t = 0, \dots, L - 1$:**
We show by induction on $t \in \{0, 1, \dots, L\}$ that $P^{(t)}$ has exactly $2^t$ nodes $\{w_\alpha : \alpha \in \{0, 1\}^t\}$, reached uniquely by the prefixes $\alpha \in \{0, 1\}^t$ of $(u_0, \dots, u_{t-1})$. This is trivial for $t = 0$.

Assume it holds at round $t < L$. After swapping $P^{(t)}$ past $V_{2t+1}$ (querying $u_t$), $V_{\mathrm{cand}}$ consists of $2^{t+1}$ nodes $\{v_\alpha : \alpha \in \{0, 1\}^{t+1}\}$, one for each prefix $\alpha \in \{0, 1\}^{t+1}$. For any fixed $\alpha \in \{0, 1\}^{t+1}$, define the explicit suffix
$$z_\alpha := \big(0^{L - (t+1)},\; \alpha 0^{L - (t+1)}\big) \in \{0, 1\}^{2L - (t+1)},$$
and let $y^{(\alpha)} := y_{z_\alpha} \in \{0, 1\}^{p^2} \subseteq [0, 1]^{p^2}$ be the true acceptance-probability vector of $B_{\mathrm{RS}}(p, k)$ on suffix $z_\alpha$ starting from layer $U_{2t+2}$. For every $\alpha' \in \{0, 1\}^{t+1}$:
- If $\alpha' = \alpha$, then $\alpha' z_\alpha = (\alpha 0^{L-(t+1)}, \alpha 0^{L-(t+1)})$ has $u = v$, so $q_{v_\alpha} \cdot y^{(\alpha)} = 1 \ge 1 - \tilde{\epsilon}$.
- If $\alpha' \neq \alpha$, then $\alpha' z_\alpha = (\alpha' 0^{L-(t+1)}, \alpha 0^{L-(t+1)})$ has $u \neq v$, so $q_{v_{\alpha'}} \cdot y^{(\alpha)} \le \frac{k}{p} = \epsilon \le \tilde{\epsilon}$.

Thus $y = y^{(\alpha)}$ is a feasible solution to $\mathrm{LP}(v_\alpha; V_{\mathrm{cand}}, \tilde{\epsilon})$ for **every** $\alpha \in \{0, 1\}^{t+1}$. Consequently, the LP-pruning loop terminates immediately with zero deletions, giving $|P^{(t+1)}| = 2^{t+1}$. At $t = L$,
$$|P^{(L)}| = 2^L = 2^{b(k+1)} > \left(\frac{p}{2}\right)^{k+1} = \left(\frac{\sqrt{W}}{2}\right)^{k+1} = \left(\frac{\sqrt{W}}{2}\right)^{\sqrt{W}\epsilon + 1}.$$

*(Literal `TR97-060` Def. 1.1 reachability: pruning unreachable in-degree-$0$ non-root nodes layer by layer from $B_{\mathrm{RS}}(p, k)$ leaves every input's acceptance probability and every LP feasibility test unchanged — unreachable nodes in $U_{2t+2}$ carry probability $0$ in every candidate vector $q_v$ — and preserves exact width $W = p^2$: because $p$ is odd and $2^b > p/2$, we have $2^b - 1 \ge (p - 1)/2$, so for every $(r, s) \in \mathbb{F}_p^2$ either $0 \le s \le 2^b - 1$ (take $c_0 = s, d_0 = 0$) or $2^b \le s \le p - 1$ (take $c_0 = 0, d_0 = p - s \le 2^b - 1$), showing with $c_1 = \dots = c_k = 0$ that all $p^2$ nodes of the intermediate layer $U_{2(L+b)}$ — valid since $k \ge 1 \implies L + b < 2L$ — are reachable from the root.)* $\square$

---

## 7. Verification Summary

The standalone exact-arithmetic verifier [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/agrawal-tr97-060-bp-obdd-sat-gap/verify.py) (pure Python standard library `int`/`Fraction`/`itertools`/`math`, with zero floating-point operations) independently verifies:
1. Lemmas 3.1–3.2 (Frobenius–trace and Hadamard-power rank inequalities via exact rational Gaussian elimination) and Lemma 3.3 (all four regimes, consistency of the non-overlapping piecewise bound $R(W, \tilde{\epsilon})$, and explicit polynomial-graph families).
2. Theorem 1 end-to-end via an exact-`Fraction` Bland's-rule Phase-I Simplex implementation of the layer-by-layer LP-pruning algorithm on multi-layer binary-rational and uniform-coin `BP-OBDD`s with error strictly inside the formerly open range $(1/(W+2), 1/\sqrt{W}]$ (both SAT and UNSAT, plus edge cases $n \in \{0, 1\}$ SAT/UNSAT, $W = 1$ SAT/UNSAT, $\epsilon = 0$, and duplicate-$q$ pruning), checking exact invariants (I0)–(I4) and exact agreement with exhaustive $2^n$ evaluation.
3. Corollary 1.1 rational error approximation $\tilde{\epsilon} = \min(C_0/\lfloor\sqrt{W}\rfloor, \frac{1}{2} - \delta_0)$ for integer and fractional constants $C_0 \in \{1/10, 7/16, 1, 11/10, 2, 5\}$ across boundary widths around $64 C_0^2$, and Corollary 1.3 via exact cross-product $B_0 \oplus B_1$ equivalence testing beyond `TR97-060` Corollary 5.3's $1/(2(W^2+2))$ threshold.
4. Theorem 2 & Lemma 5.2 via exact construction and exhaustive $2^{n + 3m}$ evaluation of $B_{\Phi, p}$ on SAT and UNSAT 3-CNF formulas (including repeated-variable clauses, unused variables, and reachable-width bounds $p \le W' \le 2p^2 + 1$), plus exact integer-power verification of the parameter inequalities $\epsilon < W^{-(1/2 - \delta)} < 1/4$.
5. Theorem 3(b) via exhaustive $2^{2L}$ verification of $B_{\mathrm{RS}}(p, k)$, verification that pruning unreachable nodes preserves exact width $W = p^2$, and exact LP-pruning execution confirming zero deletions and exact surviving node count $2^{\lfloor \log_2 p \rfloor (k+1)}$.

---

## References

- **[AT97 / AT01]** M. Agrawal and T. Thierauf, *"The Satisfiability Problem for Probabilistic Ordered Branching Programs"*, ECCC TR97-060 (2 December 1997); prelim. *Proc. 13th IEEE Conf. on Computational Complexity (CCC 1998)*, pp. 81–90; journal version *Theory Comput. Syst.* **34**(5):471–487 (2001), `DOI:10.1007/s00224-001-1011-9` (23-page author preprint `SAT-for-ProbOBDDs.pdf`).
- **[IP01]** R. Impagliazzo and R. Paturi, *"On the Complexity of $k$-SAT"*, *J. Comput. Syst. Sci.* **62**(2):367–375 (2001), `DOI:10.1006/jcss.2000.1727`.
- **[IPZ01]** R. Impagliazzo, R. Paturi, and F. Zane, *"Which Problems Have Strongly Exponential Complexity?"*, *J. Comput. Syst. Sci.* **63**(4):512–530 (2001), `DOI:10.1006/jcss.2001.1774` (Corollary 1, p. 523; from Theorem 1, p. 520; prelim. *FOCS 1998*, pp. 653–662).
- **[Kha79]** L. G. Khachiyan, *"A Polynomial Algorithm in Linear Programming"*, *Dokl. Akad. Nauk SSSR* **244**(5):1093–1096 (1979); English translation *Soviet Math. Dokl.* **20**(1):191–194 (1979).
