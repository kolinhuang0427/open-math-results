# Polynomial-Time Solvability of $P3 \mid s, \text{split} \mid \sum C_j$

**Resolution:** **YES — IN $\mathbf{P}$** (specifically, solvable in $O(n^4)$ exact arithmetic operations and $O(n^4(n + B)\log n)$ bit operations on $n$-job integer instances of max bit-length $B$; polynomial in total input bit-length for arbitrary rational inputs).

**Primary Open Problem Settled:**
Frans Schalekamp, René Sitters, Suzanne van der Ster, Leen Stougie, Víctor Verdugo, and Anke van Zuylen, *"Split scheduling with uniform setup times"*, `arXiv:1212.1754v1 [cs.DS]` (2012-12-08) / *Journal of Scheduling* **18**(2):119–129 (online 2014-02-18, print 2015-04), `doi:10.1007/s10951-014-0370-4`; `SplitSchedulingArxiv.tex` Section 1 (L118–119), Section 3 (*"Troubles on more machines"*, L253–307), Section 4 (L313), and Section 7 Table 1 (L508):
> Exact computational complexity (`in P` vs `NP`-hard) of minimizing total completion time $\sum_{j=1}^n C_j$ on $m = 3$ identical parallel machines with job splitting (parts of a job may execute simultaneously on distinct machines) and uniform job-, machine-, and sequence-independent setup time $s$ per job part ($P3 \mid s, \text{split} \mid \sum C_j$).

**Explicit Non-Claims:**
This proof resolves the three-machine problem $P3 \mid s, \text{split} \mid \sum C_j$ completely. We make **no claim** regarding the complexity of $Pm \mid s, \text{split} \mid \sum C_j$ for fixed $m \ge 4$ or variable $m$ ($P \mid s, \text{split} \mid \sum C_j$), nor regarding weighted completion time (already proved weakly NP-hard for $m = 2$ in [SSSVZ12/15, Sec. 6]) or makespan minimization.

---

## 1. Model and Balanced SPT Formulation

An instance of $P3 \mid s, \text{split} \mid \sum C_j$ consists of $m = 3$ identical parallel machines $\{0, 1, 2\}$, $n \ge 0$ jobs with positive processing times $p_1, \dots, p_n > 0$, and a uniform setup time $s \ge 0$. Each job $j$ is partitioned into parts of processing times $x_{i, j} > 0$ assigned to a nonempty subset $M_j \subseteq \{0, 1, 2\}$ of machines with $\sum_{i \in M_j} x_{i, j} = p_j$. Each assigned part on machine $i \in M_j$ requires a setup of duration $s$ immediately before processing, during which machine $i$ cannot process or set up any other job. Distinct parts of the same job may execute simultaneously on distinct machines. The completion time $C_j$ of job $j$ is the maximum completion time among its parts, and the objective is to minimize $\sum_{j=1}^n C_j$.

If $s = 0$, splitting every job equally across all three machines in shortest-processing-time (SPT) order ($p_1 \le \dots \le p_n$) is trivially optimal in $O(n \log n)$ time, since $\sum_{j=1}^n C_j \ge \frac{1}{3}\sum_{j=1}^n (n - j + 1) p_j$ for every feasible schedule and equal splitting attains this lower bound [SSSVZ12/15, Sec. 1]. Henceforth assume **$s > 0$**, and sort jobs in SPT order $0 < p_1 \le p_2 \le \dots \le p_n$ (which takes $O(n \log n)$ time).

By Lemmas 1, 2, and 3 of [SSSVZ12/15] (`SplitSchedulingArxiv.tex` L130–184), every instance has an optimal schedule (with minimum number of job parts) satisfying:
1. Each machine processes at most one part of each job, with zero idle time, in index (SPT) order $1, 2, \dots, n$.
2. Every job $j$ is **balanced** on its nonempty machine subset $M_j \subseteq \{0, 1, 2\}$: all parts of job $j$ finish simultaneously at time $C_j$.

Consequently, starting from initial machine loads $\mathbf{t}^{(0)} = (t_0^{(0)}, \dots, t_{m-1}^{(0)}) \in \mathbb{R}_{\ge 0}^m$ (with $\mathbf{t}^{(0)} = (0, 0, 0)$ for the original instance), a balanced SPT schedule is uniquely determined by the sequence of nonempty subsets $\mathbf{M} = (M_1, \dots, M_n)$. Let $k_j := |M_j|$. Immediately before job $j$, machine $i$ has load $t_i^{(j-1)}$. For job $j$ to be balanced with strictly positive parts $x_{i, j} = C_j - t_i^{(j-1)} - s > 0$ summing to $p_j$, its completion time and load update must satisfy:
$$
C_j \;=\; \frac{1}{k_j}\left(\sum_{i \in M_j} t_i^{(j-1)} + p_j\right) + s,
\qquad
t_i^{(j)} \;=\; \begin{cases} C_j & \text{if } i \in M_j, \\ t_i^{(j-1)} & \text{if } i \notin M_j, \end{cases}
\tag{1}
$$
and the choice $M_j$ is **strictly feasible** if and only if
$$
C_j \;>\; \max_{i \in M_j} t_i^{(j-1)} + s
\quad\Longleftrightarrow\quad
\sum_{i \in M_j} t_i^{(j-1)} + p_j \;>\; k_j \max_{i \in M_j} t_i^{(j-1)}.
\tag{2}
$$
Conversely, any sequence $\mathbf{M} = (M_1, \dots, M_n)$ satisfying (2) at every step $j = 1, \dots, n$ defines a valid physical split schedule with part durations $x_{i, j} := C_j - t_i^{(j-1)} - s > 0$, $\sum_{i \in M_j} x_{i, j} = p_j$, and completion times $C_j$.

---

## 2. Exactness of the Linear-Balancing Relaxation and Universal Concavity

We first establish a general structural theorem holding for **any** number of machines $m \ge 1$, **any** job processing times $p_1, \dots, p_n > 0$ (not even requiring SPT order), **any** $s \ge 0$, **any** downward-closed set of allowed part counts $K \subseteq \{1, \dots, m\}$ (i.e., $k \in K$ and $k \ge 2 \implies k - 1 \in K$, such as $K = \{1, 2, 3\}$ or $K = \{1, 2\}$), and **any** per-part linear penalty $\lambda \ge 0$.

For any subset sequence $\mathbf{M} = (M_j, \dots, M_n)$ with $|M_h| \in K$, define the **unconstrained linear-balancing recurrence** $\widetilde{C}_h(\mathbf{t}; \mathbf{M})$ and $\widetilde{\mathbf{t}}^{(h)}(\mathbf{t}; \mathbf{M})$ by applying (1) from $\widetilde{\mathbf{t}}^{(j-1)} = \mathbf{t}$ **without** imposing the feasibility constraint (2), and define its relaxed penalized objective:
$$
\widetilde{\operatorname{Obj}}_j(\mathbf{t}; \mathbf{M}) \;:=\; \sum_{h=j}^n \Big(\widetilde{C}_h(\mathbf{t}; \mathbf{M}) + \lambda |M_h| s\Big).
$$
Let $F^*_j(\mathbf{t})$ be the minimum of $\sum_{h=j}^n (C_h + \lambda |M_h| s)$ over all **strictly feasible** sequences $(M_j, \dots, M_n)$ with $|M_h| \in K$, and let $\widetilde{F}_j(\mathbf{t}) := \min_{\mathbf{M}} \widetilde{\operatorname{Obj}}_j(\mathbf{t}; \mathbf{M})$ be the minimum over **all** (possibly infeasible) sequences with $|M_h| \in K$.

**Theorem 1 (Exact Linear-Balancing Relaxation and Universal Concavity).**
*For every $m \ge 1$, $p_1, \dots, p_n > 0$, $s \ge 0$, downward-closed $K \subseteq \{1, \dots, m\}$, $\lambda \ge 0$, index $j \in \{1, \dots, n + 1\}$, and initial load vector $\mathbf{t} \in \mathbb{R}_{\ge 0}^m$:*
1. $\widetilde{F}_j(\mathbf{t}) = F^*_j(\mathbf{t})$.
2. $F^*_j(\mathbf{t})$ *is concave, symmetric in the $m$ coordinates, coordinatewise nondecreasing, and translation-equivariant ($F^*_j(\mathbf{t} + c \mathbf{1}) = F^*_j(\mathbf{t}) + (n - j + 1) c$).*
3. *($F^*_j$ is weakly sub-majorization monotone / Schur-concave): if $\mathbf{a}, \mathbf{b} \in \mathbb{R}_{\ge 0}^m$ have sorted coordinates $a_{(0)} \le \dots \le a_{(m-1)}$ and $b_{(0)} \le \dots \le b_{(m-1)}$ satisfying $\sum_{i=0}^{r-1} a_{(i)} \le \sum_{i=0}^{r-1} b_{(i)}$ for all $r = 1, \dots, m$, then $F^*_j(\mathbf{a}) \le F^*_j(\mathbf{b})$.*

*Proof.*
For every fixed $\mathbf{M}$, each $\widetilde{C}_h(\mathbf{t}; \mathbf{M})$ is an affine function of $\mathbf{t}$ whose linear coefficients are nonnegative (by induction on $h$, since (1) forms convex averages of prior machine loads) and sum to $1$ (shifting $\mathbf{t} \mapsto \mathbf{t} + c\mathbf{1}$ adds $+c$ to every $\widetilde{C}_h$). Hence $\widetilde{\operatorname{Obj}}_j(\mathbf{t}; \mathbf{M})$ is affine, coordinatewise nondecreasing, and has gradient summing to $n - j + 1$. Taking the finite minimum over all $\mathbf{M}$ yields that $\widetilde{F}_j$ is concave, symmetric (as the set of all $\mathbf{M}$ is permutation-invariant), coordinatewise nondecreasing, and translation-equivariant.

We prove $\widetilde{F}_j(\mathbf{t}) = F^*_j(\mathbf{t})$ by backward induction on $j$. For $j = n + 1$, both sides equal $0$. Assume $\widetilde{F}_{j+1} = F^*_{j+1}$ on $\mathbb{R}_{\ge 0}^m$. Clearly $\widetilde{F}_j(\mathbf{t}) \le F^*_j(\mathbf{t})$. For the reverse inequality, fix $\mathbf{t} \in \mathbb{R}_{\ge 0}^m$ and choose $M_j$ ($|M_j| \in K$) minimizing $\widetilde{C}_j(\mathbf{t}, M_j) + \lambda |M_j| s + \widetilde{F}_{j+1}(\mathbf{t}'(\mathbf{t}, M_j))$, and among all minimizers choose one of **minimum cardinality** $k = |M_j|$.

Suppose for contradiction that $M_j$ violates (2). Since any $1$-machine subset is strictly feasible ($p_j > 0$), we have $k \ge 2$. Let $i^* \in \arg\max_{i \in M_j} t_i$ with $u := t_{i^*}$, and let $T := \sum_{i \in M_j} t_i$. Violation of (2) gives $T + p_j \le k u$. Set $M'_j := M_j \setminus \{i^*\}$, which has cardinality $k - 1 \in K$ (as $K$ is downward-closed). Then:
$$
\widetilde{C}'_j - \widetilde{C}_j \;=\; \frac{T - u + p_j}{k - 1} - \frac{T + p_j}{k} \;=\; \frac{T + p_j - k u}{k(k - 1)} \;\le\; 0,
$$
and the per-part penalty changes by $-\lambda s \le 0$. Let $\mathbf{t}' = \mathbf{t}'(\mathbf{t}, M_j)$ and $\mathbf{t}'' = \mathbf{t}'(\mathbf{t}, M'_j)$ be the resulting load vectors. For $i \notin M_j$, $t''_i = t'_i = t_i$. On $M_j$, $\mathbf{t}'|_{M_j}$ equals $(\widetilde{C}_j, \dots, \widetilde{C}_j)$ ($k$ copies), whereas $\mathbf{t}''|_{M_j}$ has $k - 1$ copies of $\widetilde{C}'_j$ and one copy of $u$, whose sum is
$$
(k - 1)\widetilde{C}'_j + u \;=\; T + p_j + (k - 1) s \;=\; k \widetilde{C}_j - s.
$$
Let $\pi_0, \dots, \pi_{k-1}$ be the $k$ cyclic permutations of $M_j$ (fixing all $i \notin M_j$). Then the uniform average $\frac{1}{k}\sum_{r=0}^{k-1} \pi_r(\mathbf{t}'')$ equals $\mathbf{t}' - \frac{s}{k}\mathbf{1}_{M_j} \le \mathbf{t}'$ coordinatewise. By monotonicity, concavity, and symmetry of $\widetilde{F}_{j+1}$:
$$
\widetilde{F}_{j+1}(\mathbf{t}') \;\ge\; \widetilde{F}_{j+1}\!\left(\frac{1}{k}\sum_{r=0}^{k-1} \pi_r(\mathbf{t}'')\right) \;\ge\; \frac{1}{k}\sum_{r=0}^{k-1} \widetilde{F}_{j+1}(\pi_r(\mathbf{t}'')) \;=\; \widetilde{F}_{j+1}(\mathbf{t}'').
$$
Thus $\widetilde{C}'_j + \lambda (k-1) s + \widetilde{F}_{j+1}(\mathbf{t}'') \le \widetilde{C}_j + \lambda k s + \widetilde{F}_{j+1}(\mathbf{t}') = \widetilde{F}_j(\mathbf{t})$, contradicting minimality of $|M_j|$. Hence $M_j$ is strictly feasible, and by the induction hypothesis $F^*_j(\mathbf{t}) \le \widetilde{C}_j + \lambda k s + F^*_{j+1}(\mathbf{t}') = \widetilde{F}_j(\mathbf{t})$. This proves (1) and (2).

For (3): if $\mathbf{a}$ weakly sub-majorizes $\mathbf{b}$, set $\delta := \sum_{i=0}^{m-1} (b_{(i)} - a_{(i)}) \ge 0$ and define $\hat{\mathbf{a}}$ by replacing $a_{(m-1)}$ with $a_{(m-1)} + \delta$. Then $\hat{\mathbf{a}} \ge \mathbf{a}$ coordinatewise, $\sum \hat{a}_i = \sum b_i$, and $\hat{\mathbf{a}}$ majorizes $\mathbf{b}$ (every prefix sum of sorted $\hat{\mathbf{a}}$ is $\le$ that of $\mathbf{b}$, with equality at $m$). By the Hardy–Littlewood–Pólya theorem (for $m = 3$, explicitly verified directly by at most two Robin Hood convex transfers between coordinates), $\mathbf{b}$ lies in the convex hull of permutations of $\hat{\mathbf{a}}$. Since $F^*_j$ is concave, symmetric, and coordinatewise nondecreasing, $F^*_j(\mathbf{a}) \le F^*_j(\hat{\mathbf{a}}) \le F^*_j(\mathbf{b})$. $\blacksquare$

*(Explicit elementary verification of (3) for $m = 3$, avoiding any external citation: for sorted $\hat{a}_0 \le \hat{a}_1 \le \hat{a}_2$ and $b_0 \le b_1 \le b_2$ with $\hat{a}_0 \le b_0$, $\hat{a}_0 + \hat{a}_1 \le b_0 + b_1$, and $\hat{a}_0 + \hat{a}_1 + \hat{a}_2 = b_0 + b_1 + b_2$, set $d_0 := b_0 - \hat{a}_0 \ge 0$ and $d_2 := \hat{a}_2 - b_2 = (b_0 + b_1) - (\hat{a}_0 + \hat{a}_1) \ge 0$. If $\hat{a}_1 \le b_1$, then $\mathbf{b}$ is obtained from $\hat{\mathbf{a}}$ by transferring $d_0$ from coordinate $2$ to $0$ and $b_1 - \hat{a}_1 = d_2 - d_0 \ge 0$ from coordinate $2$ to $1$; if $\hat{a}_1 > b_1$, transfer $d_2$ from coordinate $2$ to $0$ and $\hat{a}_1 - b_1 = d_0 - d_2 > 0$ from coordinate $1$ to $0$. Each transfer $\mathbf{x} \mapsto (1 - \theta)\mathbf{x} + \theta \pi(\mathbf{x})$ with $\theta \in [0, \frac{1}{2}]$ is a convex combination of $\mathbf{x}$ and a two-coordinate swap $\pi(\mathbf{x})$, hence increases any symmetric concave function!)*

**Corollary 1.1 (Convex-Dominance Principle).**
*For any $j \le k \le n$, initial state $\mathbf{t}$, and relaxed prefix schedule $B$ on jobs $j, \dots, k$ with cost $S_B$ (including $\lambda s \sum_{h=j}^k |M_h|$) and final loads $\mathbf{t}_B$: if there exist relaxed prefix schedules $A_1, \dots, A_q$ on jobs $j, \dots, k$ (with $|M_h| \in K$), weights $\alpha_1, \dots, \alpha_q \ge 0$ ($\sum_{r=1}^q \alpha_r = 1$), and machine permutations $\pi_1, \dots, \pi_q \in S_m$ such that*
$$
\sum_{r=1}^q \alpha_r S_{A_r} \;\le\; S_B
\qquad\text{and}\qquad
\sum_{r=1}^q \alpha_r \, \pi_r(\mathbf{t}_{A_r}) \;\le\; \mathbf{t}_B \quad (\text{coordinatewise}),
$$
*then $\min_{1 \le r \le q} \big(S_{A_r} + F^*_{k+1}(\mathbf{t}_{A_r})\big) \le S_B + F^*_{k+1}(\mathbf{t}_B)$ (strictly if the first inequality is strict).*

*Proof.* By Theorem 1(2), $\sum_r \alpha_r (S_{A_r} + F^*_{k+1}(\mathbf{t}_{A_r})) = \sum_r \alpha_r S_{A_r} + \sum_r \alpha_r F^*_{k+1}(\pi_r(\mathbf{t}_{A_r})) \le S_B + F^*_{k+1}(\sum_r \alpha_r \pi_r(\mathbf{t}_{A_r})) \le S_B + F^*_{k+1}(\mathbf{t}_B)$. $\blacksquare$

**Corollary 1.2 (Machine-Sensitivity Ordering).**
*For any optimal schedule $\mathbf{M}$ from $\mathbf{t} \in \mathbb{R}_{\ge 0}^m$, let $W_i := \frac{\partial}{\partial t_i}\widetilde{\operatorname{Obj}}_1(\mathbf{t}; \mathbf{M}) \ge 0$ be the linear sensitivity of $\widetilde{\operatorname{Obj}}_1(\mathbf{t}; \mathbf{M})$ to $t_i$. Then $\sum_{i=0}^{m-1} W_i = n$, and whenever $t_a < t_b$ we have $W_a \ge W_b$.*

*Proof.* Swapping machine labels $a \leftrightarrow b$ across all jobs $1, \dots, n$ yields a relaxed schedule $\mathbf{M}'$ whose objective differs from $\widetilde{\operatorname{Obj}}_1(\mathbf{t}; \mathbf{M})$ by $(t_a - t_b) W_b + (t_b - t_a) W_a = -(t_b - t_a)(W_b - W_a)$. By Theorem 1(1), optimality of $\mathbf{M}$ requires $-(t_b - t_a)(W_b - W_a) \ge 0$, so $W_a \ge W_b$. $\blacksquare$

**Proposition 1.3 (Balancing Equivalence for Penalized SPT Schedules).**
*For every $m \ge 1$, $n' \ge 0$, $p_1, \dots, p_{n'} > 0$, $s \ge 0$, downward-closed $K \subseteq \{1, \dots, m\}$, $\lambda \ge 0$, and initial loads $\mathbf{t} \in \mathbb{R}_{\ge 0}^m$, the minimum of $\Phi(\tau) := \sum_{h=1}^{n'} (C_h + \lambda |M_h| s)$ over all feasible (possibly unbalanced) physical SPT schedules $\tau$ with $|M_h| \in K$ (having part durations $x_{i, h} > 0$, $\sum_{i \in M_h} x_{i, h} = p_h$, processed in index order $1, \dots, n'$ on each machine with completion time $C_h = \max_{i \in M_h}(t_i + \sum_{\ell \le h : i \in M_\ell}(s + x_{i, \ell}))$) equals $F^*_1(\mathbf{t})$ (the minimum over balanced strictly feasible SPT schedules with $|M_h| \in K$).*

*Proof.* Every balanced strictly feasible schedule is a feasible physical SPT schedule, so $\inf_\tau \Phi(\tau) \le F^*_1(\mathbf{t})$. Conversely, for each tuple $\mathbf{M} = (M_1, \dots, M_{n'})$ with $|M_h| \in K$, consider the linear program $\operatorname{LP}(\mathbf{M})$: minimize $\sum_{h=1}^{n'} C_h$ subject to $\sum_{i \in M_h} x_{i, h} = p_h$ ($\forall h$), $t_i + \sum_{\ell \le h : i \in M_\ell} (s + x_{i, \ell}) \le C_h$ ($\forall h,\, \forall i \in M_h$), and $x_{i, h} \ge 0, C_h \ge 0$. Clearly $\operatorname{LP}(\mathbf{M})$ is feasible (e.g., $x_{i, h} = p_h / |M_h|$) and bounded below by $0$, so it attains a finite minimum $\operatorname{val}(\mathbf{M})$ at a basic optimal solution, and every physical schedule with subsets $\mathbf{M}$ satisfies $\Phi(\tau) \ge \operatorname{val}(\mathbf{M}) + \lambda s \sum_{h=1}^{n'} |M_h|$. Among the finitely many tuples $\mathbf{M}$ minimizing $\operatorname{val}(\mathbf{M}) + \lambda s \sum_{h=1}^{n'} |M_h|$, choose $\mathbf{M}^*$ minimizing the total part count $P := \sum_{h=1}^{n'} |M^*_h|$, and let $(x^*, C^*)$ be an optimal basic feasible solution of $\operatorname{LP}(\mathbf{M}^*)$. No $x^*_{i, h}$ can be $0$: since $p_h > 0$, we would have $|M^*_h| \ge 2$, and deleting $i$ from $M^*_h$ yields $|M'_h| = |M^*_h| - 1 \in K$ (by downward-closure) while keeping $(x^*, C^*)$ feasible for $\operatorname{LP}(\mathbf{M}')$ (removing setup $+s$ on machine $i$ at job $h$ only slackens machine-$i$ load constraints), with $\lambda s \sum |M'_h| \le \lambda s \sum |M^*_h|$ and strictly smaller part count $P - 1$, contradicting minimality of $\mathbf{M}^*$. Since $p_h > 0$ also forces $C^*_h > 0$, all $n' + P$ variables $(x^*_{i, h}, C^*_h)$ are strictly positive. At a basic feasible solution in $\mathbb{R}^{n' + P}$ with no tight nonnegativity constraints, all $n' + P$ remaining constraints must be tight; hence $(x^*, C^*)$ is balanced and strictly feasible, giving $F^*_1(\mathbf{t}) \le \operatorname{val}(\mathbf{M}^*) + \lambda s P \le \inf_\tau \Phi(\tau)$. $\blacksquare$

---

## 3. Greedy Least-Loaded Machine Subsets ($m = 3$)

From now on fix $m = 3$, $s > 0$, and SPT order $0 < p_1 \le p_2 \le \dots \le p_n$. Call a balanced SPT schedule $\mathbf{M} = (M_1, \dots, M_n)$ **greedy** if at every step $j \in \{1, \dots, n\}$, $M_j$ consists of $|M_j|$ machines having minimum load immediately before job $j$ (i.e., $\max_{i \in M_j} t_i^{(j-1)} \le \min_{i \notin M_j} t_i^{(j-1)}$).

**Lemma 2 (Greedy Least-Loaded Subset).**
*For $m = 3$, $0 < p_1 \le \dots \le p_n$, $s > 0$, $K \in \{\{1, 2\}, \{1, 2, 3\}\}$, $\lambda \ge 0$, and any initial load vector $\mathbf{t} = (t_0, t_1, t_2) \in \mathbb{R}_{\ge 0}^3$, there exists an optimal strictly feasible schedule that is greedy.*

*Proof.*
We proceed by induction on $n$ (base case $n = 0$ is vacuous). Assume the lemma holds for all instances with fewer than $n$ jobs and all initial load vectors. By symmetry, assume $t_0 \le t_1 \le t_2$. By Theorem 1(1) and the induction hypothesis on the remaining $n - 1$ jobs, there exists an optimal strictly feasible schedule $\mathbf{M} = (M_1, M_2, \dots, M_n)$ whose suffix $(M_2, \dots, M_n)$ is greedy.

Note that whenever we produce a relaxed optimal schedule $\mathbf{M}'$ whose first subset $M'_1$ is greedy ($\{0\}$, $\{0, 1\}$, or $\{0, 1, 2\}$): if $M'_1$ is strictly feasible, applying the induction hypothesis to $\mathbf{t}'(\mathbf{t}, M'_1)$ yields an optimal strictly feasible greedy schedule; if $M'_1$ is infeasible, then $|M'_1| \ge 2$ and repeatedly dropping a heaviest machine from $M'_1$ via the proof of Theorem 1(1) strictly decreases $|M'_1|$ without increasing the relaxed objective while keeping $M'_1$ greedy (dropping the heaviest machine of $\{0, 1, 2\}$ yields $\{0, 1\}$, and of $\{0, 1\}$ yields $\{0\}$), terminating at a strictly feasible greedy first subset, after which the induction hypothesis completes the proof.

Suppose $M_1$ is not greedy. Then $|M_1| \in \{1, 2\}$, and there exist $a \notin M_1, b \in M_1$ with $t_a < t_b$. Let $c$ be the third machine, and set $\delta := t_b - t_a > 0$.
- If no job $h \ge 2$ uses $a$, replacing $b$ by $a$ in $M_1$ decreases $\widetilde{C}_1$ by $\frac{\delta}{|M_1|} > 0$, reduces $t_b^{(1)}$ from $C_1$ to $t_b < C_1$ (and reduces $t_c^{(1)}$ if $c \in M_1$), and leaves all subsequent completion times nonincreasing (as $a$ is never used after job $1$), contradicting Theorem 1(1).

Otherwise, let $h \ge 2$ be the first job after job $1$ with $a \in M_h$. Because jobs $2, \dots, h - 1$ are greedy and $t_a < t_b < C_1 = t_b^{(1)}$ while $a \notin M_q$ for all $q \in \{2, \dots, h - 1\}$, no job $q \in \{2, \dots, h - 1\}$ can use $b$ either (otherwise it would have to include the strictly lighter machine $a$). Thus every $q \in \{2, \dots, h - 1\}$ satisfies $M_q = \{c\}$.

**Case A: $|M_1| = 2$** ($M_1 = \{0, 2\}$ with $a = 1, b = 2, c = 0, t_1 < t_2$, or $M_1 = \{1, 2\}$ with $a = 0, b = 2, c = 1, t_0 < t_1 \le t_2$).
After job $1$, $t_a < C_1 = t_b^{(1)} = t_c^{(1)}$, so $a$ is uniquely the lightest machine; by greediness of job $2$, we have **$h = 2$** automatically. Since $a \in M_2$, the possibilities for $M_2$ are:
- *Subcase A0 ($M_2 = \{a, b, c\}$):* Replacing $M_1 = \{b, c\}$ by $M'_1 = \{a, c\}$ (keeping $M_2, \dots, M_n$ unchanged) decreases $\widetilde{C}_1$ by $\frac{\delta}{2} > 0$ while leaving the total load sum $\widetilde{t}'_a + \widetilde{t}'_b + \widetilde{t}'_c = t_a + t_b + t_c + p_1 + 2s$ (and hence $\widetilde{C}_2, \dots, \widetilde{C}_n$) unchanged — contradicting Theorem 1(1).
- *Subcase A1 ($|M_2| = 2$, i.e., $M_2 = \{a, c\}$ or $M_2 = \{a, b\}$):* Strict feasibility of $M_2$ gives $C_2 = \frac{t_a + C_1 + p_2}{2} + s > \max(t_a, C_1) + s > C_1$, and the sorted loads after job $2$ are $(C_1, C_2, C_2)$. Replace $(M_1, M_2)$ by the relaxed $4$-part prefix $M'_1 = \{a, c\}$ and $M'_2 = \{b, c\}$ (when $M_2 = \{a, c\}$) or $M'_2 = \{a, b\}$ (when $M_2 = \{a, b\}$). In both cases $\widetilde{C}'_1 = C_1 - \frac{\delta}{2}$, after which $b$ has load $t_b = t_a + \delta$ and both $a, c$ have load $C_1 - \frac{\delta}{2}$, so $\widetilde{C}'_2 = \frac{(t_a + \delta) + (C_1 - \frac{\delta}{2}) + p_2}{2} + s = C_2 + \frac{\delta}{4}$. Thus $(\widetilde{C}'_1 + \widetilde{C}'_2) - (C_1 + C_2) = -\frac{\delta}{4} < 0$, and the sorted final loads are $(C_1 - \frac{\delta}{2}, C_2 + \frac{\delta}{4}, C_2 + \frac{\delta}{4})$, which strictly majorizes $(C_1, C_2, C_2)$ (same sum, smallest coordinate smaller by $\frac{\delta}{2}$, sum of two smallest smaller by $\frac{\delta}{4}$). By Theorem 1(3), $F^*_3(\mathbf{t}') \le F^*_3(\mathbf{t})$, yielding a strict improvement — contradicting optimality.
- *Subcase A2 ($M_2 = \{a\}$):* Here $C_1 = \frac{t_b + t_c + p_1}{2} + s$, $C_2 = t_a + p_2 + s$, and final loads on $(b, c, a)$ are $(C_1, C_1, C_2)$. Let $S_0 = C_1 + C_2$.
  - If $M_1 = \{0, 2\}$ ($a = 1, b = 2, c = 0$, $t_0 \le t_1 < t_2$), set $\delta := t_2 - t_1 > 0$ and $\gamma := \frac{(t_1 - t_0) + (p_2 - p_1)}{2} \ge 0$. Consider two relaxed $3$-part alternatives (both greedy at step $1$):
    - $A_1$: $M'_1 = \{0, 1\}, M'_2 = \{2\}$ gives $S_{A_1} = S_0 + \frac{\delta}{2}$ and loads on $(0, 1, 2)$ equal to $(C_1 - \frac{\delta}{2}, C_1 - \frac{\delta}{2}, C_2 + \delta)$.
    - $A_2$: $M''_1 = \{0\}, M''_2 = \{1, 2\}$ gives $S_{A_2} = S_0 - \gamma$ and loads on $(1, 2, 0)$ equal to $(C_1 + \gamma, C_1 + \gamma, C_2 - 2\gamma)$.
    Taking $\alpha = \frac{2\gamma}{\delta + 2\gamma} \in [0, 1]$ gives $\alpha S_{A_1} + (1 - \alpha) S_{A_2} = S_0$ and $\alpha \mathbf{t}_{A_1} + (1 - \alpha) \mathbf{t}_{A_2} = (C_1, C_1, C_2)$ identically.
  - If $M_1 = \{1, 2\}$ ($a = 0, b = 2, c = 1$, $t_0 < t_1 \le t_2$), set $\delta := t_2 - t_0 > 0$ and $\gamma := \frac{p_2 - p_1}{2} \ge 0$. Again consider $A_1$: $M'_1 = \{0, 1\}, M'_2 = \{2\}$ ($\Delta S = +\frac{\delta}{2}$, $\Delta\mathbf{t} = (-\frac{\delta}{2}, -\frac{\delta}{2}, +\delta)$) and $A_2$: $M''_1 = \{0\}, M''_2 = \{1, 2\}$ ($\Delta S = -\gamma$, $\Delta\mathbf{t} = (+\gamma, +\gamma, -2\gamma)$). The exact same weight $\alpha = \frac{2\gamma}{\delta + 2\gamma}$ yields $\Delta S = 0, \Delta\mathbf{t} = \mathbf{0}$.
  In both cases Corollary 1.1 produces an optimal relaxed schedule whose first subset is greedy ($\{0, 1\}$ or $\{0\}$), completing Case A.

**Case B: $|M_1| = 1$** ($M_1 = \{b\}$ with $b \in \{1, 2\}$, $t_0 < t_b$; set $a = 0$ and let $c$ be the remaining machine). Since $M_2 = \dots = M_{h-1} = \{c\}$, only job $1$ among $\{1, \dots, h - 1\}$ uses $b$, and none uses $0$.
- *Subcase B0 ($b \in M_h$):* Replace $M_1 = \{b\}$ by $M'_1 = \{0\}$, keeping $M_2, \dots, M_n$ unchanged. Then $C'_1 = t_0 + p_1 + s < C_1$, jobs $2, \dots, h - 1$ on $\{c\}$ are unaffected, and immediately before job $h$ we have $\widetilde{t}'_0 + \widetilde{t}'_b = (t_0 + p_1 + s) + t_b = t_0 + (t_b + p_1 + s) = t_0^{(h-1)} + t_b^{(h-1)}$ and $\widetilde{t}'_c = t_c^{(h-1)}$. Since both $0, b \in M_h$, $\widetilde{C}'_h = C_h$ and all subsequent loads and completion times are unchanged — strictly decreasing the total objective, contradicting Theorem 1(1).
- *Subcase B1 ($b \notin M_h$, $h \ge 3$):* Since $M_2 = \{c\}$ is greedy, $t_c \le t_0$, so $t_c = t_0 < t_b$. Swap $M_1, M_2$ to $M'_1 = \{c\}, M'_2 = \{b\}$ (same parts, $2$). Then $C'_1 + C'_2 = (t_c + p_1 + s) + (t_b + p_2 + s) = C_1 + C_2$, and the loads on $\{c, b\}$ change from $\{t_c + p_2 + s, t_b + p_1 + s\}$ to $\{t_c + p_1 + s, t_b + p_2 + s\}$, which majorizes the former since $t_c < t_b$ and $p_1 \le p_2$. By Theorem 1(3), this yields an optimal schedule with greedy first subset $M'_1 = \{c\}$ (since $t_c = t_0$).
- *Subcase B2 ($b \notin M_h$, $h = 2$, $M_2 = \{0\}$):* Swap $M_1, M_2$ to $M'_1 = \{0\}, M'_2 = \{b\}$. Identical calculation to Subcase B1 gives $C'_1 + C'_2 = C_1 + C_2$ and majorizing loads after job $2$, hence an optimal schedule with greedy first subset $\{0\}$.
- *Subcase B3 ($b \notin M_h$, $h = 2$, $M_2 = \{0, c\}$):* Here $C_1 = t_b + p_1 + s$, $C_2 = \frac{t_0 + t_c + p_2}{2} + s$, $S_0 = C_1 + C_2$, and final loads on $(0, c, b)$ are $(C_2, C_2, C_1)$. Set $\delta := t_b - t_0 > 0$ and $\Delta p := p_2 - p_1 \ge 0$. Consider two relaxed $3$-part alternatives:
  - $A_1$: $M'_1 = \{0\}, M'_2 = \{b, c\}$ gives $S_{A_1} = S_0 - \frac{\delta}{2}$ and loads on $(b, c, 0)$ equal to $(C_2 + \frac{\delta}{2}, C_2 + \frac{\delta}{2}, C_1 - \delta)$.
  - $A_2$: $M''_1 = \{0, c\}, M''_2 = \{b\}$ gives $S_{A_2} = S_0 + \frac{\Delta p}{2}$ and loads on $(0, c, b)$ equal to $(C_2 - \frac{\Delta p}{2}, C_2 - \frac{\Delta p}{2}, C_1 + \Delta p)$.
  Taking $\alpha = \frac{\Delta p}{\delta + \Delta p} \in [0, 1]$ gives $\alpha S_{A_1} + (1 - \alpha) S_{A_2} = S_0$ and $\alpha \mathbf{t}_{A_1} + (1 - \alpha) \mathbf{t}_{A_2} = (C_2, C_2, C_1)$. By Corollary 1.1, at least one of $A_1, A_2$ yields an optimal relaxed schedule. For $A_1$, $M'_1 = \{0\}$ is greedy. For $A_2$, if $c = 1$ (or $t_1 = t_2$), then $M''_1 = \{0, c\}$ is greedy; if $c = 2$ and $t_1 < t_2$, then either $\{0, 2\}$ is infeasible (dropping machine $2$ via Theorem 1 yields greedy $\{0\}$) or $\{0, 2\}$ is strictly feasible, in which case applying the induction hypothesis to jobs $2, \dots, n$ puts us in **Case A** ($M''_1 = \{0, 2\}$), which we already reduced to a greedy first subset $\{0\}$ or $\{0, 1\}$.

This completes the induction. $\blacksquare$

**Reachability Invariant (used repeatedly below).**
*In any greedy strictly feasible schedule starting from equal loads $(c, c, c)$ (in particular from $(0, 0, 0)$), let $t_0^{(j)} \le t_1^{(j)} \le t_2^{(j)}$ denote the sorted loads after job $j$. Then for every $j \ge 1$:*
- *(R1) $t_2^{(j)} - t_0^{(j)} \le p_j + s$ (and hence $\le p_{j+1} + s$).*
- *(R2) If $k_j = 2$ and $C_j \ge t_2^{(j-1)}$, the state is of type $H(D) := (0, D, D)$ (up to translation) with $0 \le D = C_j - t_2^{(j-1)} \le \frac{p_j}{2} + s$.*
- *(R3) If $k_j = 2$ and $C_j < t_2^{(j-1)}$, the state is of type $L(D) := (0, 0, D)$ (up to translation) with $0 < D = t_2^{(j-1)} - C_j \le \frac{p_j}{2}$ (and $j \ge 2$).*

*Proof.* By induction on $j$: at $j = 0$, $t_2^{(0)} - t_0^{(0)} = 0$. Assume $t_2^{(j-1)} - t_0^{(j-1)} \le p_{j-1} + s \le p_j + s$ (with $p_0 := 0$).
- If $k_j = 1$: $C_j = t_0^{(j-1)} + p_j + s \ge t_2^{(j-1)}$, so $t_2^{(j)} - t_0^{(j)} = C_j - t_1^{(j-1)} \le C_j - t_0^{(j-1)} = p_j + s$.
- If $k_j = 2$: $C_j = \frac{t_0^{(j-1)} + t_1^{(j-1)} + p_j}{2} + s$. If $C_j \ge t_2^{(j-1)}$, then $t_2^{(j)} - t_0^{(j)} = C_j - t_2^{(j-1)} \le C_j - t_1^{(j-1)} = \frac{p_j - (t_1^{(j-1)} - t_0^{(j-1)})}{2} + s \le \frac{p_j}{2} + s < p_j + s$, giving (R2) and (R1). If $C_j < t_2^{(j-1)}$, then necessarily $j \ge 2$ and $t_2^{(j)} - t_0^{(j)} = t_2^{(j-1)} - C_j \le (t_0^{(j-1)} + p_{j-1} + s) - (t_0^{(j-1)} + \frac{p_j}{2} + s) = p_{j-1} - \frac{p_j}{2} \le \frac{p_j}{2} < p_j + s$, giving (R3) and (R1).
- If $k_j = 3$: $t_2^{(j)} - t_0^{(j)} = 0$. $\blacksquare$

---

## 4. All $3$-Jobs Form a Contiguous Suffix

**Lemma 3 (No Non-$3$-Job After a $3$-Job).**
*For $m = 3$, $0 < p_1 \le \dots \le p_n$, $s > 0$, starting from $(0, 0, 0)$, in every optimal greedy strictly feasible schedule $\sigma$, every $3$-job is followed exclusively by $3$-jobs (i.e., $k_j = 3 \implies k_h = 3$ for all $h > j$).*

*Proof.*
Suppose for contradiction that $\sigma$ contains a $3$-job followed by at least one non-$3$-job. Let $j < n$ be the **last** $3$-job in $\sigma$, and set $r := n - j \ge 1$, so $k_j = 3$ and $k_{j+1}, \dots, k_n \in \{1, 2\}$. Let $t_0 \le t_1 \le t_2$ be the sorted loads immediately before job $j$, so after job $j$ all three machines have load $C_j = \frac{t_0 + t_1 + t_2 + p_j}{3} + s$.

**Case $r = 1$ ($j = n - 1$, one job after $j$):**
- If $k_n = 1$ (`31`): $C_{n-1} + C_n = \frac{2}{3}(t_0 + t_1 + t_2 + p_{n-1}) + p_n + 3s$. Replacing $(k_{n-1}, k_n)$ by the relaxed schedule `13` ($M'_{n-1} = \{0\}, M'_n = \{0, 1, 2\}$) gives $\widetilde{C}'_{n-1} + \widetilde{C}'_n = t_0 + \frac{t_0 + t_1 + t_2}{3} + \frac{4}{3} p_{n-1} + \frac{1}{3} p_n + \frac{7}{3} s$, whose difference from $C_{n-1} + C_n$ is
  $$
  \frac{2 t_0 - t_1 - t_2}{3} + \frac{2}{3}(p_{n-1} - p_n) - \frac{2}{3} s \;<\; 0,
  $$
  contradicting Theorem 1(1).
- If $k_n = 2$ (`32`): $C_{n-1} + C_n = \frac{2}{3}(t_0 + t_1 + t_2 + p_{n-1}) + \frac{1}{2} p_n + 3s$. Replacing $(k_{n-1}, k_n)$ by relaxed `23` ($M'_{n-1} = \{0, 1\}, M'_n = \{0, 1, 2\}$) gives $\widetilde{C}'_{n-1} + \widetilde{C}'_n = \frac{5}{6}(t_0 + t_1) + \frac{1}{3} t_2 + \frac{5}{6} p_{n-1} + \frac{1}{3} p_n + \frac{8}{3} s$, whose difference from $C_{n-1} + C_n$ is
  $$
  \frac{t_0 + t_1 - 2 t_2}{6} + \frac{p_{n-1} - p_n}{6} - \frac{1}{3} s \;<\; 0,
  $$
  contradicting Theorem 1(1).

**Case $r \ge 2$:**
First, consider replacing $k_j = 3$ by the relaxed choice $M'_j = \{0, 1\}$ (followed by optimal $F^*_{j+1}$). Then $\widetilde{C}'_j - C_j = \frac{p_j + t_0 + t_1 - 2 t_2}{6} \le \frac{p_j}{6}$. The resulting load vector $\mathbf{t}' = (\widetilde{C}'_j, \widetilde{C}'_j, t_2)$ has sum $t_0 + t_1 + t_2 + p_j + 2s = 3 C_j - s$, so the uniform average of its $3$ cyclic permutations equals $(C_j - \frac{s}{3})\mathbf{1}$. By Theorem 1(2),
$$
F^*_{j+1}(\mathbf{t}') \;\le\; F^*_{j+1}\!\left(\left(C_j - \frac{s}{3}\right)\mathbf{1}\right) \;=\; F^*_{j+1}(C_j \mathbf{1}) - \frac{r}{3} s.
$$
By optimality of $\sigma$ and Theorem 1(1), $\frac{p_j}{6} - \frac{r}{3} s \ge 0$, which yields the key lower bound:
$$
p_j \;\ge\; 2 r s.
\tag{3}
$$
Now inspect the last two jobs $(n - 1, n)$ of $\sigma$. Let $\mathbf{v} = (v_0 \le v_1 \le v_2)$ be the sorted loads immediately before job $n - 1$, and $\mathbf{u} = (u_0 \le u_1 \le u_2)$ the sorted loads immediately before job $n$. Since the suffix $j + 1, \dots, n$ starts from equal loads $(C_j, C_j, C_j)$, the Reachability Invariant (R1)–(R3) applies to every step $h \ge j + 1$. We obtain a strict improvement (contradicting Theorem 1(1)) in all four cases of $(k_{n-1}, k_n) \in \{1, 2\}^2$:

1. **$(k_{n-1}, k_n) = (2, 1)$:** Replacing $k_n = 1$ by relaxed $k'_n = 3$ changes $C_n$ by $\widetilde{C}'_n - C_n = \frac{(u_1 - u_0) + (u_2 - u_0) - 2 p_n}{3}$. By (R2)–(R3) after $k_{n-1} = 2$, either $u_1 = u_2$ with $u_2 - u_0 \le \frac{p_{n-1}}{2} + s$, or $u_0 = u_1$ with $u_2 - u_0 \le \frac{p_{n-1}}{2}$; in either case $(u_1 - u_0) + (u_2 - u_0) \le p_{n-1} + 2s$. Using $p_{n-1} \le p_n$ and (3) with $r \ge 2$:
   $$
   \widetilde{C}'_n - C_n \;\le\; \frac{2s - p_n}{3} \;\le\; \frac{2s - 2 r s}{3} \;<\; 0.
   $$

2. **$(k_{n-1}, k_n) = (2, 2)$:** Replacing $k_n = 2$ by relaxed $k'_n = 3$ gives $\widetilde{C}'_n - C_n = \frac{2 u_2 - u_0 - u_1 - p_n}{6}$.
   - If job $n - 1$ landed in $H$ ($u_1 = u_2$, $u_2 - u_0 \le \frac{p_{n-1}}{2} + s$ by (R2)), then $2 u_2 - u_0 - u_1 = u_2 - u_0 \le \frac{p_{n-1}}{2} + s$, so $\widetilde{C}'_n - C_n \le \frac{s - p_n/2}{6} \le \frac{s - rs}{6} < 0$.
   - If job $n - 1$ landed in $L$ ($u_0 = u_1 = C_{n-1} < u_2 = v_2$), then necessarily $r \ge 3$ (at $r = 2$, $v_0 = v_1 = v_2 = C_j$ so $C_{n-1} > v_2$). By (R1) at step $n - 2$, $v_2 - v_0 \le p_{n-2} + s$, while $C_{n-1} = \frac{v_0 + v_1 + p_{n-1}}{2} + s \ge v_0 + \frac{p_{n-1}}{2} + s$, so
     $$
     2 u_2 - u_0 - u_1 \;=\; 2(v_2 - C_{n-1}) \;\le\; 2\left(p_{n-2} - \frac{p_{n-1}}{2}\right) \;\le\; p_{n-1} \;\le\; p_n.
     $$
     If any inequality is strict, $\widetilde{C}'_n < C_n$, contradiction. If all hold with equality, then $v_1 = v_0$, $v_2 = v_0 + p_{n-2} + s$, and $p_{n-2} = p_{n-1} = p_n =: P$. By (R2)–(R3), no $2$-job at step $n - 2$ can produce $v_1 = v_0$ with gap $p_{n-2} + s$; hence $k_{n-2} = 1$, and for the state immediately before job $n - 2$ to produce $(v_0, v_0, v_0 + P + s)$, all three machines before job $n - 2$ must have had equal load $v_0$. Replacing $(k_{n-2}, k_{n-1}, k_n) = (1, 2, 2)$ by $(3, 3, 3)$ on three equal jobs $P$ from $(v_0, v_0, v_0)$ changes the sum of their three completion times by
     $$
     (2 P + 6s) - \left(\frac{5}{2} P + 4s\right) \;=\; 2s - \frac{P}{2} \;\le\; 2s - r s \;\le\; -s \;<\; 0 \qquad (r \ge 3).
     $$

3. **$(k_{n-1}, k_n) = (1, 1)$:** By (R1), $v_2 - v_0 \le p_{n-2} + s \le p_{n-1} + s$, so $C_{n-1} = v_0 + p_{n-1} + s \ge v_2 \ge v_1$ and $C_n = v_1 + p_n + s$. Replacing $(1, 1)$ by relaxed $(3, 3)$ changes $C_{n-1} + C_n$ by
   $$
   \Delta \;=\; \frac{2 v_2 - v_0 - v_1}{3} - \frac{p_{n-1}}{3} - \frac{2 p_n}{3} + s.
   $$
   If $r = 2$, $v_0 = v_1 = v_2$ gives $\Delta = -\frac{p_{n-1} + 2 p_n}{3} + s \le -p_j + s \le -3s < 0$. If $r \ge 3$, $2 v_2 - v_0 - v_1 \le 2(v_2 - v_0) \le 2(p_{n-1} + s)$ gives $\Delta \le \frac{p_{n-1} - 2 p_n}{3} + \frac{5}{3} s \le -\frac{p_n}{3} + \frac{5}{3} s \le \frac{5 - 2r}{3} s < 0$.

4. **$(k_{n-1}, k_n) = (1, 2)$:** Since $C_{n-1} = v_0 + p_{n-1} + s \ge v_2$, job $n$ runs on $\{v_1, v_2\}$ with $C_n = \frac{v_1 + v_2 + p_n}{2} + s$. Replacing $(1, 2)$ by relaxed $(3, 3)$ changes $C_{n-1} + C_n$ by
   $$
   \Delta \;=\; \frac{(v_1 - v_0) + (v_2 - v_0)}{6} - \frac{p_{n-1}}{3} - \frac{p_n}{6} + s.
   $$
   - If $r = 2$: $v_0 = v_1 = v_2$ gives $\Delta \le -\frac{p_j}{2} + s \le -s < 0$.
   - If $r \ge 5$: (R1) gives $(v_1 - v_0) + (v_2 - v_0) \le 2(p_{n-1} + s)$, so $\Delta \le \frac{4}{3} s - \frac{p_n}{6} \le \frac{4 - r}{3} s < 0$.
   - If $r = 3$: job $n - 2 = j + 1$ starts at $(C_j, C_j, C_j)$, so $(v_1 - v_0) + (v_2 - v_0)$ is $p_{n-2} + s$ (if $k_{n-2} = 1$) or $p_{n-2} + 2s$ (if $k_{n-2} = 2$). In both cases $(v_1 - v_0) + (v_2 - v_0) \le p_{n-1} + 2s$, giving $\Delta \le \frac{4}{3} s - \frac{p_{n-1} + p_n}{6} \le \frac{4}{3} s - \frac{p_j}{3} \le \frac{4}{3} s - 2s = -\frac{2}{3} s < 0$.
   - If $r = 4$: $p_j \ge 8s$. If $k_{n-2} = 2$, (R2)–(R3) give $(v_1 - v_0) + (v_2 - v_0) \le p_{n-2} + 2s$, so $\Delta \le \frac{4}{3} s - \frac{p_{n-1} + p_n}{6} \le \frac{4}{3} s - \frac{8}{3} s = -\frac{4}{3} s < 0$. If $k_{n-2} = 1$ and $k_{n-3} = 2$, then before job $n - 2$ the loads are $C_j + (0, \frac{p_{n-3}}{2} + s, \frac{p_{n-3}}{2} + s)$, so after $k_{n-2} = 1$, $v_1 = v_0$ and $v_2 - v_0 = p_{n-2} - \frac{p_{n-3}}{2} \le p_{n-1}$, giving $\Delta \le s - \frac{p_{n-1} + p_n}{6} \le -\frac{5}{3} s < 0$. Finally, if $k_{n-3} = k_{n-2} = 1$, then $(v_0, v_1, v_2) = C_j + (0, p_{n-3} + s, p_{n-2} + s)$, so $\Delta \le \frac{4}{3} s - \frac{p_n}{6} \le 0$, with equality iff $p_j = p_{n-3} = p_{n-2} = p_{n-1} = p_n = 8s$; in that equality case, replacing $(k_{n-3}, k_{n-2}, k_{n-1}, k_n) = (1, 1, 1, 2)$ from $(C_j, C_j, C_j)$ by $(3, 3, 3, 3)$ reduces the sum of the last four completion times from $41s$ to $\frac{110}{3} s$, a strict improvement of $-\frac{13}{3} s < 0$.

Every case contradicts optimality of $\sigma$. $\blacksquare$

### Exact Reduction to the Penalized $\{1, 2\}$-Prefix Subproblem

By Lemmas 2 and 3, there exists an optimal greedy strictly feasible schedule in which jobs $1, \dots, r - 1$ have $k_j \in \{1, 2\}$ and jobs $r, \dots, n$ have $k_h = 3$, for some $r \in \{1, \dots, n + 1\}$. For any fixed $r$, set $e := n - r + 1$ and $\lambda_r := \frac{e}{3}$. For any $\{1, 2\}$-prefix $S_{<r} = (M_1, \dots, M_{r-1})$ starting from $(0, 0, 0)$, the total load after job $r - 1$ is $\sum_{i=0}^2 t_i^{(r-1)} = \sum_{j=1}^{r-1} (p_j + |M_j| s)$, so the relaxed full schedule $S_{<r} \cdot 3^e$ has exact relaxed objective
$$
\widetilde{\operatorname{Obj}}\!\left(S_{<r} \cdot 3^e\right) \;=\; \operatorname{const}(r) \;+\; \sum_{j=1}^{r-1} \Big(\widetilde{C}_j + \lambda_r |M_j| s\Big),
\tag{4}
$$
where $\operatorname{const}(r) := \lambda_r \sum_{j=1}^{r-1} p_j + \frac{1}{3} \sum_{h=r}^n (n - h + 1) p_h + \frac{e(e + 1)}{2} s$ depends only on $r$ and the input. By Theorem 1(1) (for $K = \{1, 2, 3\}, \lambda = 0$), $\widetilde{\operatorname{Obj}}(S_{<r} \cdot 3^e) \ge \operatorname{OPT}$ for every $r$ and every $\{1, 2\}$-prefix $S_{<r}$.

**Choice of canonical $(r^*, \sigma^*_{<r^*})$:**
Let $r^* \in \{1, \dots, n + 1\}$ be **maximal** such that $\operatorname{const}(r^*) + F^*_{\{1,2\}, \lambda_{r^*}}(0, 0, 0) = \operatorname{OPT}$ (where $F^*_{\{1,2\}, \lambda_r}$ denotes the optimal value of the penalized $\{1, 2\}$-prefix problem on jobs $1, \dots, r - 1$ with $K = \{1, 2\}$ and $\lambda = \lambda_r$). Among all optimal greedy strictly feasible schedules for this $r^*$-prefix subproblem (guaranteed to exist by Lemma 2), let $\sigma^*_{<r^*}$ be the one whose part-count sequence $(k_1, \dots, k_{r^*-1}) \in \{1, 2\}^{r^*-1}$ is **lexicographically smallest**.

**Claim (Automatic Strict $3$-Feasibility at $r^*$):**
*The combined schedule $\sigma^* := \sigma^*_{<r^*} \cdot 3^{n - r^* + 1}$ is strictly feasible at job $r^*$ (and hence at all jobs $r^*, \dots, n$), achieving $\operatorname{OPT}$.*

*Proof.* If $r^* = n + 1$, there are no $3$-jobs. If $r^* \le n$ and job $r^*$ violates (2) for $M_{r^*} = \{0, 1, 2\}$, then dropping the heaviest machine(s) from $M_{r^*}$ via Theorem 1's dropping step produces a strictly feasible greedy choice $M'_{r^*}$ of size $1$ or $2$ with $C'_{r^*} \le \widetilde{C}_{r^*}$ and total load strictly smaller by at least $s$, so extending $\sigma^*_{<r^*}$ by $M'_{r^*}$ and $3^{n - r^*}$ yields $\widetilde{\operatorname{Obj}} \le \operatorname{OPT}$ at index $r^* + 1$ (hence $= \operatorname{OPT}$ by Theorem 1(1)), contradicting maximality of $r^*$. $\blacksquare$

In Sections 5–7 we prove that $\sigma^*_{<r^*}$ avoids `211`, `2221`, and `22121`, and therefore belongs to $1^a (21)^b (221)^c 2^d$.

---

## 5. Absence of `211`

**Lemma 4 (No `211`).**
*For any $n' \ge 0$, $0 < p_1 \le \dots \le p_{n'}$, $s > 0$, and $\lambda \ge 0$, the lexicographically smallest optimal greedy strictly feasible $\{1, 2\}$-schedule $\sigma^*$ on $m = 3$ machines from $(0, 0, 0)$ (minimizing $\sum_{j=1}^{n'} (C_j + \lambda k_j s)$) contains no contiguous substring `211`.*

*Proof.*
Suppose for contradiction that $(k_j, k_{j+1}, k_{j+2}) = (2, 1, 1)$ in $\sigma^*$. Relabel these three jobs as $0, 1, 2$ (with $p_0 \le p_1 \le p_2$ and sorted prior loads $t_0 \le t_1 \le t_2$). By strict feasibility of $k_0 = 2$ on $\{0, 1\}$, we have $p_0 > t_1 - t_0$ and $C_0 = \frac{t_0 + t_1 + p_0}{2} + s > t_1 + s$.

**Case 1 ($C_0 \le t_2$):**
Both $1$-jobs run on $\{0, 1\}$: job $1$ on machine $0$ ($C_1 = C_0 + p_1 + s$) and job $2$ on machine $1$ ($C_2 = C_0 + p_2 + s$), leaving machine $2$ untouched at load $t_2$. Following Lemma 5 of [SSSVZ12/15], reschedule jobs $0, 1, 2$ within the exact same intervals $[t_0, C_1]$ on machine $0$ and $[t_1, C_2]$ on machine $1$: assign job $0$ unsplit on machine $0$ ($C'_0 = t_0 + p_0 + s$), job $1$ unsplit on machine $1$ ($C'_1 = t_1 + p_1 + s$), and split job $2$ (possibly unbalanced) across machines $0$ and $1$ to fill $[t_0 + p_0 + s, C_1]$ and $[t_1 + p_1 + s, C_2]$. Both remaining intervals have length strictly greater than $s$:
$$
C_1 - (t_0 + p_0 + s) = (C_0 - t_0) + (p_1 - p_0) > s,
\qquad
C_2 - (t_1 + p_1 + s) = (C_0 - t_1) + (p_2 - p_1) > s,
$$
and their available processing times sum to $(C_0 - t_0 - s) + (C_0 - t_1 - s) + (p_2 - p_0) = p_0 + p_2 - p_0 = p_2$. Thus job $2$ completes at $C'_2 = \max(C_1, C_2) = C_2$. Keeping all prefix jobs $< 0$ and suffix jobs $> 2$ unchanged yields a feasible (possibly unbalanced) physical SPT $\{1, 2\}$-schedule (on machine $0$ job $0$ precedes job $2$; on machine $1$ job $1$ precedes job $2$; machine $2$ is untouched) with identical machine availability times $(C_1, C_2, t_2)$ after job $2$ and identical total parts ($4$), while
$$
(C'_0 + C'_1 + C'_2) - (C_0 + C_1 + C_2)
\;=\; (t_0 + p_0 + s + t_1 + p_1 + s + C_2) - (2 C_0 + p_1 + s + C_2)
\;=\; -s \;<\; 0.
$$
By Proposition 1.3, this contradicts optimality of $\sigma^*$ over balanced strictly feasible $\{1, 2\}$-schedules.

**Case 2 ($t_2 < C_0$):**
Job $1$ runs on machine $2$ ($C_1 = t_2 + p_1 + s$). Note that $C_1 - C_0 = t_2 + p_1 - \frac{t_0 + t_1 + p_0}{2} \ge \frac{p_0}{2} > 0$, so $C_1 > C_0$, and job $2$ runs on machine $0$ ($C_2 = C_0 + p_2 + s$). Moreover, since $t_2 < C_0$ and $p_1 \le p_2$, we have **$C_0 < C_1 < C_2$**: after job $2$, machine $1$ (at $C_0$) is strictly the lightest machine, machine $2$ (at $C_1$) is strictly second, and machine $0$ (at $C_2$) is strictly heaviest.
- *Subcase 2a (job $2$ is the last job of $\sigma^*$):* Replace `211` by `111` (job $0$ on $0$, job $1$ on $1$, job $2$ on $2$). Then $C'_0 + C'_1 + C'_2 = t_0 + t_1 + t_2 + p_0 + p_1 + p_2 + 3s = (C_0 + C_1 + C_2) - s$, and total parts decrease from $4$ to $3$ (saving $-\lambda s \le 0$), strictly improving the objective.
- *Subcase 2b (there is a next job $3$ with $k_3 = 1$):* By greediness, job $3$ runs on machine $1$ ($C_3 = C_0 + p_3 + s$). Leaving job $1$ on machine $2$ completely untouched, apply the exact Case 1 rescheduling to jobs $(0, 2, 3)$ on machines $\{0, 1\}$ (using $p_0 \le p_2 \le p_3$): job $0$ unsplit on $0$, job $2$ unsplit on $1$, job $3$ split across $[t_0 + p_0 + s, C_2]$ and $[t_1 + p_2 + s, C_3]$ (both strictly $> s$, processing sum $= p_3$, SPT order preserved on every machine). Keeping all other jobs unchanged yields a feasible physical SPT $\{1, 2\}$-schedule with identical availability times $(C_2, C_3, C_1)$ after job $3$, identical parts, and objective strictly smaller by $-s < 0$, contradicting optimality of $\sigma^*$ by Proposition 1.3.
- *Subcase 2c (there is a next job $3$ with $k_3 = 2$):* Since $C_0 < C_1 < C_2$, by greediness job $3$ runs on $\{1, 2\}$, completing at $C_3 = \frac{C_0 + C_1 + p_3}{2} + s$, with final loads on $(0, 1, 2)$ equal to $\mathbf{t}_{\text{bad}} = (C_2, C_3, C_3)$, $6$ parts, and completion-time sum
  $$
  S_{\text{bad}} \;=\; \frac{5}{4}(t_0 + t_1) + \frac{3}{2} t_2 + \frac{5}{4} p_0 + \frac{3}{2} p_1 + p_2 + \frac{1}{2} p_3 + 6s.
  $$
  Define $\Delta_A := \frac{C_0 - t_2}{2} = \frac{t_0 + t_1 - 2 t_2 + p_0 + 2s}{4} > 0$ and $\Delta_B := \frac{(t_2 - t_0) + (p_1 - p_0)}{4} \ge 0$. Consider two fixed relaxed schedules on jobs $0, 1, 2, 3$:
  - $A$: `1112` with $M^A = (\{0\}, \{1\}, \{2\}, \{0, 1\})$ ($5$ parts). Direct evaluation yields $C^A_0 = t_0 + p_0 + s$, $C^A_1 = t_1 + p_1 + s$, $C^A_2 = t_2 + p_2 + s = C_2 - 2\Delta_A$, $C^A_3 = \frac{t_0 + t_1 + p_0 + p_1 + p_3}{2} + 2s = C_3 + \Delta_A - \frac{s}{2}$, so
    $$
    S_A - S_{\text{bad}} \;=\; \Delta_A - \frac{3}{2} s,
    \qquad
    \mathbf{t}_A(\text{ordered } 2, 0, 1) - \mathbf{t}_{\text{bad}} \;=\; \left(-2\Delta_A,\; \Delta_A - \frac{s}{2},\; \Delta_A - \frac{s}{2}\right).
    $$
  - $B$: `1212` with $M^B = (\{0\}, \{1, 2\}, \{1\}, \{0, 2\})$ ($6$ parts). Direct evaluation yields $C^B_0 = t_0 + p_0 + s$, $C^B_1 = \frac{t_1 + t_2 + p_1}{2} + s$, $C^B_2 = C^B_1 + p_2 + s = C_2 + 2\Delta_B$, $C^B_3 = \frac{C^B_0 + C^B_1 + p_3}{2} + s = C_3 - \Delta_B$, so
    $$
    S_B - S_{\text{bad}} \;=\; -\Delta_B,
    \qquad
    \mathbf{t}_B(\text{ordered } 1, 0, 2) - \mathbf{t}_{\text{bad}} \;=\; \left(+2\Delta_B,\; -\Delta_B,\; -\Delta_B\right).
    $$
  Form the convex combination with $\alpha := \frac{\Delta_B}{\Delta_A + \Delta_B} \in [0, 1]$ (well-defined since $\Delta_A > 0, \Delta_B \ge 0$):
  - Penalized completion cost:
    $$
    \alpha (S_A + 5\lambda s) + (1 - \alpha)(S_B + 6\lambda s) - (S_{\text{bad}} + 6\lambda s) \;=\; -\frac{\Delta_B}{\Delta_A + \Delta_B}\left(\frac{3}{2} + \lambda\right) s \;\le\; 0.
    $$
  - Machine loads:
    $$
    \alpha \mathbf{t}_A + (1 - \alpha)\mathbf{t}_B - \mathbf{t}_{\text{bad}} \;=\; \left(0,\; -\frac{\Delta_B s}{2(\Delta_A + \Delta_B)},\; -\frac{\Delta_B s}{2(\Delta_A + \Delta_B)}\right) \;\le\; \mathbf{0}.
    $$
  If $\Delta_B > 0$, then the penalized cost inequality is **strictly negative**, contradicting optimality of $\sigma^*$ by Corollary 1.1. If $\Delta_B = 0$, then $t_0 = t_1 = t_2$ and $p_0 = p_1$; in that case $B$ itself achieves $S_B = S_{\text{bad}}$, $6$ parts, and $\mathbf{t}_B = \mathbf{t}_{\text{bad}}$ (up to machine relabeling), is **strictly feasible and greedy** at all four steps (from $(t_0, t_0, t_0)$: job $0$ gives $(t_0 + p_0 + s, t_0, t_0)$; job $1$ on $\{1, 2\}$ gives $(t_0 + p_0 + s, t_0 + \frac{p_0}{2} + s, t_0 + \frac{p_0}{2} + s)$; job $2$ on $\{1\}$ gives $(t_0 + p_0 + s, t_0 + \frac{p_0}{2} + p_2 + 2s, t_0 + \frac{p_0}{2} + s)$; job $3$ on $\{0, 2\}$ has gap $\frac{p_0}{2} < p_0 \le p_3$), and replaces `(2, 1, 1, 2)` by `(1, 2, 1, 2)` — strictly smaller lexicographically, contradicting the choice of $\sigma^*$. $\blacksquare$

---

## 6. The Unit-Disparity Sensitivity Theorem

In Sections 5 and 7 we compare two schedules having the same number of parts (and hence identical total machine load $\sum_{i=0}^2 a_i = \sum_{i=0}^2 b_i$). To bound $F^*(\mathbf{a}) - F^*(\mathbf{b})$ independently of the length and processing times of the remaining tail, we prove a universal bound of $1$ on the spread of machine sensitivities.

**Lemma 5 (Unit-Disparity Sensitivity Bound).**
*Call a greedy strictly feasible $\{1, 2\}$-schedule $\mathbf{M} = (M_1, \dots, M_{n'})$ **valid** if it contains no contiguous substring `211`. For $m = 3$ machines, $n' \ge 0$ jobs $0 < p_1 \le \dots \le p_{n'}$, $s > 0$, $K = \{1, 2\}$, $\lambda \ge 0$, and any initial sorted loads $\mathbf{t} = (t_0 \le t_1 \le t_2)$ satisfying $t_2 - t_0 \le p_1 + s$ (vacuous if $n' = 0$), let $\mathbf{M} = (M_1, \dots, M_{n'})$ be an optimal schedule (among all $\{1, 2\}$-schedules from $\mathbf{t}$) that is valid. Then by suitable machine relabeling among tied machines at each step (preserving greediness, optimality, validity, and the part-count sequence $(k_1, \dots, k_{n'})$), there exists an optimal valid schedule $\widehat{\mathbf{M}}$ from $\mathbf{t}$ with the same part-count sequence $(k_1, \dots, k_{n'})$ whose linear sensitivities $(W_0, W_1, W_2)$ satisfy:*
$$
W_2 \;\le\; W_1 \;\le\; W_0 \;\le\; W_2 + 1.
\tag{5}
$$
*Moreover, if $k_1 = 2$ and $t_1 < t_2$, then $W_0 = W_1$ and $0 \le W_1 - W_2 \le 1$.*

*Proof.*
We prove (5) by induction on $n'$. For $n' = 0$, $W_0 = W_1 = W_2 = 0$. Assume $n' \ge 1$ and the statement holds for all shorter suffixes. Let $\mathbf{M} = (M_1, \dots, M_{n'})$ be optimal among all schedules (and valid) from $\mathbf{t} = (t_0 \le t_1 \le t_2)$ with $t_2 - t_0 \le p_1 + s$.

**Case 1 ($k_1 = 1$, $M_1 = \{0\}$):**
Since $t_2 - t_0 \le p_1 + s$, we have $C_1 = t_0 + p_1 + s \ge t_2$, so the sorted loads after job $1$ are $\mathbf{t}' = (t_1, t_2, C_1)$ with $t'_2 - t'_0 = C_1 - t_1 \le p_1 + s \le p_2 + s$. By the induction hypothesis applied to $\mathbf{t}'$ and the optimal valid suffix $(M_2, \dots, M_{n'})$, there exists an optimal valid continuation $\widehat{\mathbf{M}}_{>1}$ with sensitivities $(W'_0, W'_1, W'_2)$ on $(t_1, t_2, C_1)$ satisfying $W'_2 \le W'_1 \le W'_0 \le W'_2 + 1$ (placing the smallest sensitivity $W'_2$ on machine $0$ at $C_1$, which is legal even if $C_1 = t_2$). Prepending $M_1 = \{0\}$ yields sensitivities
$$
(W_0, W_1, W_2) \;=\; (1 + W'_2,\; W'_0,\; W'_1).
$$
Since $W'_2 \le W'_1 \le W'_0 \le W'_2 + 1$, we obtain $W_0 = 1 + W'_2 \ge W'_0 = W_1 \ge W'_1 = W_2$ and $W_0 - W_2 = 1 + W'_2 - W'_1 \le 1$, proving (5).

**Case 2 ($k_1 = 2$, $M_1 = \{0, 1\}$, and $C_1 \ge t_2$):**
The sorted loads after job $1$ are $\mathbf{t}' = (t_2, C_1, C_1)$ with $t'_2 - t'_0 = C_1 - t_2 \le C_1 - t_1 = \frac{p_1 - (t_1 - t_0)}{2} + s \le \frac{p_1}{2} + s < p_2 + s$. By the induction hypothesis on $\mathbf{t}'$, there exists an optimal valid continuation with sensitivities $(W'_0, W'_1, W'_2)$ on $(t_2, C_1, C_1)$ satisfying $W'_2 \le W'_1 \le W'_0 \le W'_2 + 1$. Prepending $M_1 = \{0, 1\}$ yields:
$$
W_0 \;=\; W_1 \;=\; \frac{1 + W'_1 + W'_2}{2}, \qquad W_2 \;=\; W'_0.
$$
Then $W_0 - W_2 = \frac{1 + W'_1 + W'_2 - 2 W'_0}{2} \le \frac{1}{2}$ and $W_2 - W_0 = \frac{2 W'_0 - W'_1 - W'_2 - 1}{2} \le \frac{1 + 1 - 1}{2} = \frac{1}{2}$, so $|W_0 - W_2| \le \frac{1}{2} \le 1$. If $t_0 < t_2$ (which holds in particular whenever $t_1 < t_2$), Corollary 1.2 gives $W_0 = W_1 \ge W_2$, so $W_2 \le W_1 = W_0 \le W_2 + 1$. If $t_0 = t_1 = t_2$ and $W_2 > W_0$, relabeling machines $(2, 0, 1) \mapsto (0, 1, 2)$ preserves greediness, optimality, validity, and $(k_1, \dots, k_{n'})$, while yielding $W_2 = W_1 \le W_0 \le W_2 + \frac{1}{2}$.

**Case 3 ($k_1 = 2$, $M_1 = \{0, 1\}$, and $C_1 < t_2$):**
Here necessarily $t_0 \le t_1 < t_2$, so Corollary 1.2 gives $W_0 = W_1 \ge W_2$ automatically once we show $W_0 - W_2 \le 1$. After job $1$, the sorted loads are $\mathbf{t}' = (C_1, C_1, t_2)$, and since $t_2 - t_0 \le p_1 + s$ and $C_1 \ge t_0 + \frac{p_1}{2} + s$, the gap satisfies
$$
t_2 - C_1 \;\le\; \frac{p_1}{2} \;<\; \frac{p_2}{2} + s.
\tag{6}
$$
We check all possibilities for job $2$ (note $W_0 = W_1 = \frac{1 + W'_0 + W'_1}{2}$ and $W_2 = W'_2$):
- *If $n' = 1$:* $W_0 = W_1 = \frac{1}{2}, W_2 = 0$, so $W_0 - W_2 = \frac{1}{2} \le 1$.
- *If $k_2 = 2$:* By (6), $C_2 = C_1 + \frac{p_2}{2} + s > t_2$, so job $2$ lands in **Case 2** above! Hence the optimal valid continuation from $\mathbf{t}'$ satisfies $W'_0 = W'_1$ and $W'_0 - W'_2 \le \frac{1}{2}$, giving $W_0 - W_2 = \frac{1}{2} + (W'_0 - W'_2) \le 1$.
- *If $k_2 = 1$ (on machine $0$ at $C_1$):* By (6), $C_2 = C_1 + p_2 + s > t_2$, so after job $2$ the sorted loads are $\mathbf{t}'' = (C_1, t_2, C_2)$ with machine $1$ at $C_1$, machine $2$ at $t_2$, and machine $0$ at $C_2$ (strictly heaviest: $C_2 > t_2$).
  - If $n' = 2$: $W'_0 = 1, W'_1 = W'_2 = 0$, so $W_0 = W_1 = 1, W_2 = 0$, giving $W_0 - W_2 = 1$.
  - If $n' \ge 3$: because $k_1 = 2$ and $k_2 = 1$, **validity (no `211`) forces $k_3 = 2$**. Since $C_1 < t_2 < C_2$, greediness forces job $3$ to run on $\{1, 2\}$ (the machines at $C_1$ and $t_2$). Hence the continuation from $\mathbf{t}''$ averages machines $1$ and $2$ immediately, giving equal sensitivities $W''_0 = W''_1$ on $(C_1, t_2)$, while Corollary 1.2 (using $t_2 < C_2$ strictly) gives $W''_2 \le W''_1 = W''_0$. Since $(W'_0, W'_1, W'_2) = (1 + W''_2, W''_0, W''_1)$, we obtain
    $$
    W_0 - W_2 \;=\; \frac{1}{2} + \frac{(1 + W''_2 - W''_1) + (W''_0 - W''_1)}{2} \;=\; 1 + \frac{W''_2 - W''_1}{2} \;\le\; 1.
    $$

Finally, notice that in both Case 2 ($t_1 < t_2$) and Case 3 ($C_1 < t_2 \implies t_1 < t_2$), $M_1 = \{0, 1\}$ gives $W_0 = W_1$ and $0 \le W_1 - W_2 \le 1$. $\blacksquare$

**Corollary 5.1 (Vertex Load-Difference Bound).**
*Let $\mathbf{a} = (a_0 \le a_1 \le a_2)$ and $\mathbf{b} = (b_0 \le b_1 \le b_2)$ have equal sum $a_0 + a_1 + a_2 = b_0 + b_1 + b_2$, with $b_2 - b_0 \le p_1 + s$, and let $\mathbf{M}$ be an optimal valid schedule from $\mathbf{b}$ satisfying Lemma 5. Then:*
1. $F^*(\mathbf{a}) - F^*(\mathbf{b}) \;\le\; \max(0,\; a_0 - b_0,\; b_2 - a_2)$.
2. *If $k_1(\mathbf{M}) = 2$ and $b_1 < b_2$ (or if there are no remaining jobs, $n' = 0$), then*
   $$
   F^*(\mathbf{a}) - F^*(\mathbf{b}) \;\le\; \max(0,\; b_2 - a_2).
   $$

*Proof.* By Theorem 1(1), evaluating $\mathbf{M}$ as a relaxed schedule on $\mathbf{a}$ gives $F^*(\mathbf{a}) - F^*(\mathbf{b}) \le \sum_{i=0}^2 W_i (a_i - b_i)$. Using $a_2 - b_2 = -(a_0 - b_0) - (a_1 - b_1)$ and $(a_0 + a_1) - (b_0 + b_1) = b_2 - a_2$, summation by parts yields
$$
\sum_{i=0}^2 W_i (a_i - b_i) \;=\; (W_0 - W_1)(a_0 - b_0) + (W_1 - W_2)(b_2 - a_2).
$$
Set $u := W_0 - W_1 \ge 0$ and $v := W_1 - W_2 \ge 0$. By (5), $u + v = W_0 - W_2 \le 1$, so the linear functional $u(a_0 - b_0) + v(b_2 - a_2)$ is maximized over the simplex $\{u \ge 0, v \ge 0, u + v \le 1\}$ at one of its three vertices $(0, 0), (1, 0), (0, 1)$, proving (1). If $k_1(\mathbf{M}) = 2$ and $b_1 < b_2$, Lemma 5 gives $u = 0$ and $0 \le v \le 1$, proving (2) (for $n' = 0$, $F^*(\mathbf{a}) - F^*(\mathbf{b}) = 0 \le \max(0, b_2 - a_2)$). $\blacksquare$

---

## 7. Unified `212` vs `122` Dominance and Absence of `2221` and `22121`

We now prove the single exact algebraic lemma that eliminates **both** `2221` and `22121` from $\sigma^*_{<r^*}$.

**Lemma 6 (Unified `212` vs `122` Algebraic Dominance).**
*Let $0 < p_0 \le p_1 \le p_2$, $s > 0$, and write $d_1 := p_1 - p_0 \ge 0$, $d_2 := p_2 - p_1 \ge 0$. Starting from either:*
- *(Type H): $\mathbf{t} = (0, D, D)$ with $0 \le D < p_0$ and $D \le \frac{p_0}{2} + s$, or*
- *(Type L): $\mathbf{t} = (0, 0, D)$ with $0 \le D \le \frac{p_0}{2}$,*

*let $(S_b, \mathbf{b})$ and $(S_a, \mathbf{a})$ denote the completion-time sums and sorted final loads of greedy `212` and greedy `122`, respectively, on $(p_0, p_1, p_2)$ (both using $5$ parts, hence $\sum a_i = \sum b_i$). Then:*
1. *Both `212` and `122` are strictly feasible at every step.*
2. $S_b - S_a \ge 0$, *and* $(S_b - S_a) - (a_0 - b_0) \ge 0$ *(for both Type H and Type L).*
3. *For Type H, we also have $(S_b - S_a) - (b_2 - a_2) \ge 0$.*

*Proof.*
We verify every step ordering, feasibility check, and inequality explicitly in nonnegative variables $(D, p_0, d_1, d_2, s)$ plus the stated hypothesis ($p_0 - D > 0$ and $\frac{p_0}{2} + s - D \ge 0$ for Type H; $\frac{p_0}{2} - D \ge 0$ for Type L).

### Part I: Type H ($\mathbf{t} = (0, D, D)$, $0 \le D < p_0$, $D \le \frac{p_0}{2} + s$)
**Trace of `212`:**
- Job $0$ (`2` on $\{0, 1\}$, feasible since $D < p_0$): $C_0^b = \frac{D + p_0}{2} + s > D$, giving $(D, C_0^b, C_0^b)$.
- Job $1$ (`1` on $D$): $C_1^b = D + p_1 + s$. Since $C_1^b - C_0^b = \frac{D + p_0}{2} + d_1 > 0$, sorted loads are $(C_0^b, C_0^b, C_1^b)$.
- Job $2$ (`2` on $\{C_0^b, C_0^b\}$, gap $0$): $C_2^b = C_0^b + \frac{p_2}{2} + s = \frac{D + p_0 + p_2}{2} + 2s$.
  Thus $S_b = C_0^b + C_1^b + C_2^b = 2 D + p_0 + p_1 + \frac{p_2}{2} + 4s$. Depending on $C_2^b$ vs $C_1^b$:
  - *Bad-branch 0 ($C_2^b \le C_1^b$):* $\mathbf{b} = (C_2^b, C_2^b, C_1^b)$.
  - *Bad-branch 1 ($C_2^b > C_1^b$):* $\mathbf{b} = (C_1^b, C_2^b, C_2^b)$.

**Trace of `122`:**
- Job $0$ (`1` on $0$): $C_0^a = p_0 + s > D$, giving $(D, D, C_0^a)$.
- Job $1$ (`2` on $\{D, D\}$, gap $0$): $C_1^a = D + \frac{p_1}{2} + s$. Let $\delta := C_1^a - C_0^a = D + \frac{p_1}{2} - p_0$.
  - *Alt-branch 0 ($\delta \le 0$, i.e., $C_1^a \le C_0^a$):* sorted loads $(C_1^a, C_1^a, C_0^a)$. Job $2$ (`2` on $\{C_1^a, C_1^a\}$, gap $0$) gives $C_2^{a0} = D + \frac{p_1 + p_2}{2} + 2s$. Since $C_2^{a0} - C_0^a = D + d_1 + \frac{d_2}{2} + s > 0$, $\mathbf{a} = (C_0^a, C_2^{a0}, C_2^{a0})$ and $S_a = 2D + p_0 + p_1 + \frac{p_2}{2} + 4s = S_b$.
  - *Alt-branch 1 ($\delta > 0$, i.e., $C_1^a > C_0^a$):* sorted loads $(C_0^a, C_1^a, C_1^a)$. Job $2$ (`2` on $\{C_0^a, C_1^a\}$) is strictly feasible because $p_2 - (C_1^a - C_0^a) = \frac{1}{2} p_0 + \frac{1}{2} d_1 + d_2 + (p_0 - D) > 0$, giving $C_2^{a1} = \frac{C_0^a + C_1^a + p_2}{2} + s = C_2^{a0} - \frac{\delta}{2}$. Moreover, $C_2^{a1} - C_1^a = \frac{1}{2} p_0 + \frac{1}{4} d_1 + \frac{1}{2} d_2 + \frac{1}{2} s + \frac{1}{2}(\frac{p_0}{2} + s - D) > 0$, so $\mathbf{a} = (C_1^a, C_2^{a1}, C_2^{a1})$ and $S_b - S_a = \frac{\delta}{2} > 0$.

Notice that in both Alt-branches, $S_b - S_a = \frac{1}{2}\max(0, \delta) \ge 0$, $a_0 = \max(C_0^a, C_1^a) = C_0^a + \max(0, \delta)$, and $a_2 = C_2^{a0} - \frac{1}{2}\max(0, \delta)$. Thus:
- **Check $(S_b - S_a) - (a_0 - b_0) \ge 0$:**
  - *Alt-branch 0 ($\delta \le 0$):* $S_b - S_a = 0$, $a_0 = p_0 + s$.
    - Bad-branch 0 ($b_0 = C_2^b$): $b_0 - a_0 = \frac{D + d_1 + d_2}{2} + s > 0$.
    - Bad-branch 1 ($b_0 = C_1^b$): $b_0 - a_0 = D + d_1 \ge 0$.
  - *Alt-branch 1 ($\delta > 0$):* $S_b - S_a = \frac{\delta}{2}$, $a_0 = C_1^a = D + \frac{p_1}{2} + s$.
    - Bad-branch 0 ($b_0 = C_2^b$): $\frac{\delta}{2} + b_0 - a_0 = \frac{1}{4} p_0 + \frac{1}{4} d_1 + \frac{1}{2} d_2 + s > 0$.
    - Bad-branch 1 ($b_0 = C_1^b$): $\frac{\delta}{2} + b_0 - a_0 = \frac{1}{2} D + \frac{1}{4} p_0 + \frac{3}{4} d_1 > 0$.
- **Check $(S_b - S_a) - (b_2 - a_2) \ge 0$:**
  Observe that $(S_b - S_a) + a_2 = \frac{1}{2}\max(0, \delta) + (C_2^{a0} - \frac{1}{2}\max(0, \delta)) = C_2^{a0}$ is **independent of the Alt-branch**!
  - Bad-branch 0 ($b_2 = C_1^b$): $C_2^{a0} - C_1^b = \frac{d_2}{2} + s > 0$.
  - Bad-branch 1 ($b_2 = C_2^b$): $C_2^{a0} - C_2^b = \frac{D + d_1}{2} \ge 0$.

### Part II: Type L ($\mathbf{t} = (0, 0, D)$, $0 \le D \le \frac{p_0}{2}$)
**Trace of `212`:**
- Job $0$ (`2` on $\{0, 0\}$, gap $0$): $C_0^b = \frac{p_0}{2} + s > D$ (since $C_0^b - D = s + (\frac{p_0}{2} - D) > 0$), giving $(D, C_0^b, C_0^b)$.
- Job $1$ (`1` on $D$): $C_1^b = D + p_1 + s$. Since $C_1^b - C_0^b = D + \frac{p_0}{2} + d_1 > 0$, sorted loads are $(C_0^b, C_0^b, C_1^b)$.
- Job $2$ (`2` on $\{C_0^b, C_0^b\}$, gap $0$): $C_2^b = \frac{p_0 + p_2}{2} + 2s$. Thus $S_b = D + p_0 + p_1 + \frac{p_2}{2} + 4s$, with $\mathbf{b} = (C_2^b, C_2^b, C_1^b)$ (Bad-branch 0, $C_2^b \le C_1^b$) or $\mathbf{b} = (C_1^b, C_2^b, C_2^b)$ (Bad-branch 1, $C_2^b > C_1^b$).

**Trace of `122`:**
- Job $0$ (`1` on $0$): $C_0^a = p_0 + s > D$, giving $(0, D, C_0^a)$.
- Job $1$ (`2` on $\{0, D\}$, strictly feasible since $p_1 \ge p_0 \ge 2D > D$): $C_1^a = \frac{D + p_1}{2} + s$. Let $\delta := C_1^a - C_0^a = \frac{D + p_1}{2} - p_0$.
  - *Alt-branch 0 ($\delta \le 0$):* sorted loads $(C_1^a, C_1^a, C_0^a)$. Job $2$ (`2` on $\{C_1^a, C_1^a\}$, gap $0$) gives $C_2^{a0} = \frac{D + p_1 + p_2}{2} + 2s$. Since $C_2^{a0} - C_0^a = \frac{D}{2} + d_1 + \frac{d_2}{2} + s > 0$, $\mathbf{a} = (C_0^a, C_2^{a0}, C_2^{a0})$ and $S_b - S_a = 0$.
  - *Alt-branch 1 ($\delta > 0$):* sorted loads $(C_0^a, C_1^a, C_1^a)$. Job $2$ (`2` on $\{C_0^a, C_1^a\}$) is strictly feasible since $p_2 - (C_1^a - C_0^a) = \frac{5}{4} p_0 + \frac{1}{2} d_1 + d_2 + \frac{1}{2}(\frac{p_0}{2} - D) > 0$, giving $C_2^{a1} = C_2^{a0} - \frac{\delta}{2}$. Moreover, $C_2^{a1} - C_1^a = \frac{5}{8} p_0 + \frac{1}{4} d_1 + \frac{1}{2} d_2 + s + \frac{1}{4}(\frac{p_0}{2} - D) > 0$, so $\mathbf{a} = (C_1^a, C_2^{a1}, C_2^{a1})$ and $S_b - S_a = \frac{\delta}{2} > 0$.

- **Check $(S_b - S_a) - (a_0 - b_0) \ge 0$:**
  - *Alt-branch 0 ($\delta \le 0$):* $S_b - S_a = 0$, $a_0 = p_0 + s$.
    - Bad-branch 0 ($b_0 = C_2^b$): $b_0 - a_0 = \frac{d_1 + d_2}{2} + s > 0$.
    - Bad-branch 1 ($b_0 = C_1^b$): $b_0 - a_0 = D + d_1 \ge 0$.
  - *Alt-branch 1 ($\delta > 0$):* $S_b - S_a = \frac{\delta}{2}$, $a_0 = C_1^a = \frac{D + p_1}{2} + s$.
    - Bad-branch 0 ($b_0 = C_2^b$): $\frac{\delta}{2} + b_0 - a_0 = \frac{1}{8} p_0 + \frac{1}{4} d_1 + \frac{1}{2} d_2 + s + \frac{1}{4}(\frac{p_0}{2} - D) > 0$.
    - Bad-branch 1 ($b_0 = C_1^b$): $\frac{\delta}{2} + b_0 - a_0 = \frac{3}{4} D + \frac{1}{4} p_0 + \frac{3}{4} d_1 > 0$. $\blacksquare$

**Lemma 7 (Absence of `2221` and `22121`).**
*Let $\sigma^* = \sigma^*_{<r^*}$ be the lexicographically smallest optimal greedy strictly feasible $\{1, 2\}$-schedule from $(0, 0, 0)$ (with penalty $\lambda = \lambda_{r^*} \ge 0$). Then $\sigma^*$ contains neither `2221` nor `22121`.*

*Proof.*
By Lemma 4, $\sigma^*$ avoids `211`.

**1. No `2221`:** Suppose $(k_j, k_{j+1}, k_{j+2}, k_{j+3}) = (2, 2, 2, 1)$ in $\sigma^*$. Immediately after job $j$ (`2`), by the Reachability Invariant (R2)–(R3) the state is either $H(D')$ with $0 \le D' \le \frac{p_j}{2} + s$ or $L(D')$ with $0 < D' \le \frac{p_j}{2}$. In either case, job $j + 1$ (`2`) completes strictly above the third machine: from $H(D')$ (feasible so $D' < p_{j+1}$), $C_{j+1} = \frac{D' + p_{j+1}}{2} + s > D' + s > D'$ with $D := C_{j+1} - D' = \frac{p_{j+1} - D'}{2} + s \le \frac{p_{j+1}}{2} + s$; from $L(D')$, $C_{j+1} = \frac{p_{j+1}}{2} + s > \frac{p_j}{2} \ge D'$ with $D := C_{j+1} - D' \le \frac{p_{j+1}}{2} + s$. Thus immediately before job $j + 2$, the state is **Type H** ($0 \le D \le \frac{p_{j+1}}{2} + s \le \frac{p_{j+2}}{2} + s$), and strict feasibility of job $j + 2$ (`2`) gives $D < p_{j+2}$.
- *Subcase 1a (job $j + 3$ is the last job of $\sigma^*$):* Replace the last two jobs `(2, 1)` on $(p_{j+2}, p_{j+3})$ from $H(D)$ by greedy `(1, 2)` (same $3$ parts, strictly feasible since job $j + 3$ runs on $\{D, D\}$ with gap $0$). The completion-time sum changes by
  $$
  \left(p_{j+2} + s + D + \frac{p_{j+3}}{2} + s\right) - \left(\frac{D + p_{j+2}}{2} + s + D + p_{j+3} + s\right) \;=\; \frac{p_{j+2} - p_{j+3} - D}{2} \;\le\; 0,
  $$
  yielding a feasible greedy schedule of cost $\le \operatorname{OPT}$ that is lexicographically strictly smaller (`2212 < 2221`), contradiction.
- *Subcase 1b (there is a next job $j + 4$ in $\sigma^*$):* Since $\sigma^*$ avoids `211` (Lemma 4), $k_{j+4} = 2$. Thus jobs $j + 2, j + 3, j + 4$ execute `212` from Type H state $H(D)$. Replace `212` by greedy `122` (same $5$ parts, strictly feasible by Lemma 6(1)), followed by an optimal greedy continuation on jobs $j + 5, \dots, r^* - 1$ (exists by Lemma 2). By Lemma 5 and Corollary 5.1(1) applied to the optimal valid suffix of $\sigma^*$ starting at $\mathbf{b}$ (which satisfies $b_2 - b_0 \le p_{j+4} + s \le p_{j+5} + s$ by (R1)), and Lemma 6(2)–(3):
  $$
  \big(S_a + F^*_{j+5}(\mathbf{a})\big) - \big(S_b + F^*_{j+5}(\mathbf{b})\big)
  \;\le\; S_a - S_b + \max(0,\; a_0 - b_0,\; b_2 - a_2) \;\le\; 0.
  $$
  This yields a greedy strictly feasible schedule of cost $\le \operatorname{OPT}$ with `22122` replacing `22212`, lexicographically strictly smaller (`1 < 2` at position $j + 2$), contradiction.

**2. No `22121`:** Suppose $(k_j, k_{j+1}, k_{j+2}, k_{j+3}, k_{j+4}) = (2, 2, 1, 2, 1)$ in $\sigma^*$. Immediately after job $j$ (`2`), by (R2)–(R3) the state is either **Type H** ($0 \le D \le \frac{p_j}{2} + s \le \frac{p_{j+1}}{2} + s$, with $D < p_{j+1}$ by feasibility of job $j + 1$) or **Type L** ($0 < D \le \frac{p_j}{2} \le \frac{p_{j+1}}{2}$).

Relabel jobs $j + 1, j + 2, j + 3, j + 4$ as $0, 1, 2, 3$ (with $p_0 \le p_1 \le p_2 \le p_3$, $d_3 := p_3 - p_2 \ge 0$), so they execute `2121` from this Type H or Type L state. Let $(S_b^{(3)}, \mathbf{b}^{(3)})$ and $(S_a^{(3)}, \mathbf{a}^{(3)})$ be the sums and sorted loads after the first three jobs (`212` vs `122`, Lemma 6). On job $3$ (`1`), both `2121` and `1221` finish strictly above the other two machines:
- In `2121`: $C_3^b = b_0^{(3)} + p_3 + s$. By (R1) at step $2$, $b_2^{(3)} - b_0^{(3)} \le p_2 + s$, so $C_3^b - b_2^{(3)} \ge p_3 - p_2 \ge 0$, and in fact checking directly from Lemma 6's formulas (since $p_0, s > 0$):
  - *Type H, Bad-branch 0:* $C_3^b - b_2^{(3)} = \frac{3}{4} p_0 + \frac{1}{2} d_1 + \frac{3}{2} d_2 + d_3 + \frac{3}{2} s + \frac{1}{2}(\frac{p_0}{2} + s - D) > 0$.
  - *Type H, Bad-branch 1:* $C_3^b - b_2^{(3)} = \frac{1}{2} D + p_0 + \frac{3}{2} d_1 + \frac{1}{2} d_2 + d_3 > 0$.
  - *Type L, Bad-branch 0:* $C_3^b - b_2^{(3)} = \frac{1}{2} p_0 + \frac{1}{2} d_1 + \frac{3}{2} d_2 + d_3 + 2s + (\frac{p_0}{2} - D) > 0$.
  - *Type L, Bad-branch 1:* $C_3^b - b_2^{(3)} = D + p_0 + \frac{3}{2} d_1 + \frac{1}{2} d_2 + d_3 > 0$.
  Thus **$b_2 = C_3^b = b_0^{(3)} + p_3 + s > b_1$ strictly** in all cases!
- In `1221`: $C_3^a = a_0^{(3)} + p_3 + s$. Direct check gives $C_3^a > a_2^{(3)}$ in all four cases (Type H Alt-0: $\frac{1}{2} d_2 + d_3 + (p_0 - D) > 0$; Type H Alt-1: $\frac{1}{2} p_0 + \frac{1}{2} d_1 + \frac{1}{2} d_2 + d_3 + \frac{1}{2}\delta > 0$; Type L Alt-0: $\frac{3}{4} p_0 + \frac{1}{2} d_2 + d_3 + \frac{1}{2}(\frac{p_0}{2} - D) > 0$; Type L Alt-1: $\frac{1}{4} D + \frac{1}{4} p_0 + \frac{3}{4} d_1 + \frac{1}{2} d_2 + d_3 > 0$), so **$a_2 = C_3^a = a_0^{(3)} + p_3 + s$**!

Therefore, the 4-job sums $S_b^{(4)} = S_b^{(3)} + b_2$ and $S_a^{(4)} = S_a^{(3)} + a_2$ satisfy two immediate identities:
$$
S_b^{(4)} - S_a^{(4)} \;=\; \big(S_b^{(3)} - S_a^{(3)}\big) - \big(a_0^{(3)} - b_0^{(3)}\big) \;\ge\; 0
$$
by Lemma 6(2), and
$$
\big(S_b^{(4)} - S_a^{(4)}\big) - (b_2 - a_2) \;=\; S_b^{(3)} - S_a^{(3)} \;\ge\; 0
$$
by Lemma 6(2)!

Now replace `22121` by greedy `21221` (same $8$ parts, strictly feasible by Lemma 6(1)), followed by an optimal greedy continuation on jobs $j + 5, \dots, r^* - 1$. In $\sigma^*$, either $j + 4 = r^* - 1$ (no remaining jobs in the $\{1, 2\}$-prefix), or $k_{j+5} = 2$ (because $\sigma^*$ ends at `...21` and avoids `211` by Lemma 4!). Since $b_1 < b_2$ strictly and $b_2 - b_0 \le p_{j+4} + s \le p_{j+5} + s$ by (R1), Corollary 5.1(2) applies to the optimal valid suffix of $\sigma^*$ starting at $\mathbf{b}$, yielding:
$$
\big(S_a^{(4)} + F^*_{j+5}(\mathbf{a})\big) - \big(S_b^{(4)} + F^*_{j+5}(\mathbf{b})\big)
\;\le\; S_a^{(4)} - S_b^{(4)} + \max(0,\; b_2 - a_2) \;\le\; 0.
$$
This produces a greedy strictly feasible schedule of cost $\le \operatorname{OPT}$ replacing `22121` with `21221` — lexicographically strictly smaller (`1 < 2` at position $j + 1$), contradicting the choice of $\sigma^*$. $\blacksquare$

---

## 8. Exact $O(n^4)$ Polynomial-Time Algorithm and Bit-Complexity

**Theorem 2 ($P3 \mid s, \text{split} \mid \sum C_j \in \mathbf{P}$).**
*Every instance of $P3 \mid s, \text{split} \mid \sum C_j$ with $n$ jobs ($0 < p_1 \le \dots \le p_n$) and uniform setup time $s \ge 0$ admits an optimal greedy strictly feasible balanced SPT schedule whose part-count sequence $k_1 \dots k_n \in \{1, 2, 3\}^n$ belongs to the language*
$$
\mathcal{L}_0 \;:=\; \left\{\, 1^a \cdot (21)^b \cdot (221)^c \cdot 2^d \cdot 3^e \;\middle|\; a, b, c, d, e \in \mathbb{Z}_{\ge 0},\;\; a + 2b + 3c + d + e = n \,\right\}.
$$
*Consequently, an exact optimal schedule (including all machine subsets $M_j$ and exact rational part durations $x_{i, j} > 0$) can be computed in $O(n^4)$ arithmetic operations and $O(n^4(n + B)\log n)$ bit operations for integer inputs of max bit-length $B$ (and in polynomial bit-time for arbitrary rational inputs).*

*Proof.*
For $s = 0$, $3^n \in \mathcal{L}_0$ ($a = b = c = d = 0, e = n$) is optimal. For $s > 0$, consider the canonical optimal greedy strictly feasible schedule $\sigma^* = \sigma^*_{<r^*} \cdot 3^e$ ($e = n - r^* + 1$) constructed in Section 4. By Lemmas 4 and 7, the prefix $u := (k_1, \dots, k_{r^*-1}) \in \{1, 2\}^{r^*-1}$ avoids `211`, `2221`, and `22121`.
- Strip all leading `1`s: $u = 1^a \cdot w$, where either $w = \varepsilon$ or $w$ starts with `2`.
- Strip all trailing `2`s: $w = v \cdot 2^d$, where either $v = \varepsilon$ or $v$ starts with `2` and ends with `1`.
- If $v \ne \varepsilon$, partition $v$ immediately after each `1`: $v = (2^{r_1} 1)(2^{r_2} 1) \cdots (2^{r_q} 1)$ with $r_1 \ge 1$.
  - Because $u$ avoids `211`, every $r_i \ge 1$.
  - Because $u$ avoids `2221`, every $r_i \le 2$, so each block $2^{r_i} 1$ is either `21` or `221`.
  - Because $u$ avoids `22121`, no `221` can immediately precede `21`, so $r_1 \le r_2 \le \dots \le r_q$, i.e., $v = (21)^b (221)^c$.

Hence $\sigma^* \in \mathcal{L}_0$.

**Incremental $O(n^4)$ Algorithm:**
1. Sort the jobs so $p_1 \le p_2 \le \dots \le p_n$ in $O(n \log n)$ time. Precompute the suffix weighted sums $P_{\text{suf}}(r) := \sum_{h=r}^n (n - h + 1) p_h$ for $r = 1, \dots, n + 1$ in $O(n)$ time via the recurrence $P_{\text{suf}}(n + 1) = 0$ and $P_{\text{suf}}(r) = P_{\text{suf}}(r + 1) + (n - r + 1) p_r$.
2. Enumerate $(a, b, c, d)$ incrementally in four nested loops:
   - Loop $a = 0, \dots, n$: maintain the sorted load triple $\mathbf{t}_a$ and cumulative completion sum $S_a$ of $1^a$ ($O(1)$ update per step).
   - Loop $b = 0, \dots, \lfloor(n - a)/2\rfloor$: maintain $(\mathbf{t}_{a, b}, S_{a, b})$ of $1^a (21)^b$, advancing one greedy `21`-block per step ($O(1)$ update; break if the `2`-job violates (2)).
   - Loop $c = 0, \dots, \lfloor(n - a - 2b)/3\rfloor$: maintain $(\mathbf{t}_{a, b, c}, S_{a, b, c})$ of $1^a (21)^b (221)^c$, advancing one greedy `221`-block per step ($O(1)$ update; break if either `2`-job violates (2)).
   - Loop $d = 0, \dots, n - a - 2b - 3c$: maintain $(\mathbf{t}, S)$ of $1^a (21)^b (221)^c 2^d$, advancing one greedy `2`-job per step ($O(1)$ update; break if it violates (2)). For each feasible $(a, b, c, d)$, set $r := a + 2b + 3c + d + 1$ and $e := n - r + 1$. If $e = 0$, the total completion time is $S$. If $e > 0$, test strict $3$-feasibility of job $r$: $p_r > 2 t_2 - t_0 - t_1$; if satisfied, every later $3$-job $h > r$ is automatically strictly feasible (equal loads and $p_h > 0$), and the exact total completion time is evaluated in $O(1)$ operations as
     $$
     S \;+\; \frac{e}{3}(t_0 + t_1 + t_2) \;+\; \frac{1}{3} P_{\text{suf}}(r) \;+\; \frac{e(e + 1)}{2} s.
     $$
3. Track the minimum objective and its witnessing tuple $(a^*, b^*, c^*, d^*, e^*)$, then run one $O(n)$ forward greedy simulation of $1^{a^*} (21)^{b^*} (221)^{c^*} 2^{d^*} 3^{e^*}$ to output the explicit subsets $M_j$ and part durations $x_{i, j} = C_j - t_i^{(j-1)} - s > 0$.

**Operation Count and Bit Complexity:**
The number of inner-loop iterations is at most
$$
\sum_{a=0}^n \sum_{b=0}^{\lfloor (n-a)/2 \rfloor} \sum_{c=0}^{\lfloor (n-a-2b)/3 \rfloor} (n - a - 2b - 3c + 1) \;=\; O(n^4),
$$
with $O(1)$ arithmetic operations per iteration, giving $O(n^4)$ arithmetic operations in total.

For bit complexity, first assume $p_1, \dots, p_n, s \in \mathbb{Z}_{>0}$ of max bit-length $B$ (arbitrary rational inputs of total bit-length $L$ reduce to integers of bit-length $\le L$ in $O(L^2)$ bit operations by multiplying through by the product of denominators, which leaves the problem invariant up to positive scaling). Along any prefix of at most $n$ jobs in $\{1, 2\}$, each `1`-job performs addition and each `2`-job averages two loads (dividing by $2$ at most once per step). Hence after $j$ jobs, every load $t_i^{(j)}$ and completion time $C_j$ is a dyadic rational with denominator dividing $2^j \le 2^n$, and magnitude at most $\sum_{h=1}^n (p_h + s) \le n \cdot 2^{B + 1}$. Equivalently, multiplying all inputs by $3 \cdot 2^n$ (equivalently tracking exact integer numerators over the common denominator $3 \cdot 2^n$, with $e(e + 1)/2 \in \mathbb{Z}$ precomputed for $e = 0, \dots, n$) keeps **every** intermediate quantity — including the $3$-tail objective $3 \cdot 2^n \cdot \big(S + \frac{e}{3}(t_0 + t_1 + t_2) + \frac{1}{3} P_{\text{suf}}(r) + \frac{e(e+1)}{2} s\big)$ — an exact integer of bit-length $O(n + B)$. Each iteration performs $O(1)$ additions, subtractions, comparisons, bit-shifts, and multiplications by the $O(\log n)$-bit integer $e \le n$, costing $O((n + B)\log n)$ bit operations per iteration and $O(n^4(n + B)\log n)$ deterministic bit operations in total (polynomial in the input size). $\blacksquare$

*(Remark: Empirically we also observed $b \le 2$ across all tested instances, which would further tighten the algorithm to $O(n^3)$; because arbitrary $b \ge 0$ already yields a simple, self-contained $O(n^4)$ algorithm with no extra lemma required, we do not claim or rely on $b \le 2$.)*

---

## 9. Exact Machine Verification (`verify.py`)

The companion exact-arithmetic script `verify.py` (pure Python stdlib `fractions.Fraction`, zero floats, zero `/`, `//`, or `**` operators) verifies:
1. **Primary-source benchmarks (`arXiv:1212.1754`):**
   - Section 1 example ($p = (1, 2, 3, 5, 11, 12), s = 1$): confirms $\operatorname{OPT} = 40$, matching exhaustive search over all $7^6 = 117,649$ subset sequences.
   - Section 3 examples ($p = (3, 10, 10, 10, 10, 50^5), s = \frac{7}{10}$ and $p = (3, 10, 10, 10, 10, 50^4), s = \frac{7}{10}$): confirms that both `1 2 1 2 2 3^5` and `1 2 2 1 2 3^5` attain the exact optimum on the 10-job instance (matching `SplitSchedulingArxiv.tex` L300–302) and `1 2 2 2 3^4` attains the unique optimum on the 9-job instance, matching exact greedy exhaustive search.
2. **All-7-subsets exhaustive brute force ($n = 0..6$):** Exact match between our $O(n^4)$ algorithm over $\mathcal{L}_0$ and unconstrained all-$7^n$-subset search across edge cases ($n = 0..6$, $s = 0$, equal jobs, huge/tiny $s$, geometric, Cantor subwindows, ties, and random rational instances), verifying explicit physical schedule feasibility ($x_{i, j} > 0$, $\sum_{i \in M_j} x_{i, j} = p_j$, balanced completion times).
3. **Greedy exhaustive search ($n = 7..11$):** Exact match between our $O(n^4)$ algorithm and exact greedy exhaustive search over diverse regimes (equal, bimodal, trimodal, phase-transition, geometric, Cantor, random).
4. **Symbolic exact-rational proof identities:** Machine-verifies every algebraic identity in Lemmas 2, 3, 4 (`2112` vs `A = 1112` + `B = 1212`), and 6 (all 12 nonnegative linear Farkas certificates for Type H and Type L `212` vs `122` and `2121` vs `1221`).
5. **Theorem 1 & Lemma 5 checks:** Exact `Fraction` tests of linear-relaxation exactness, concavity, Schur-concavity, and unit-disparity sensitivity bounds $W_2 \le W_1 \le W_0 \le W_2 + 1$.

---

## References

- **[SSSVZ12/15]** F. Schalekamp, R. Sitters, S. van der Ster, L. Stougie, V. Verdugo, and A. van Zuylen, *"Split scheduling with uniform setup times"*, `arXiv:1212.1754v1 [cs.DS]` (2012), published in *Journal of Scheduling* **18**(2):119–129 (2015), `doi:10.1007/s10951-014-0370-4`.
