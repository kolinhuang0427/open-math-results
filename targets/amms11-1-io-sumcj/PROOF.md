# Strong $\mathsf{NP}$-Completeness of $1 \mid \mathrm{interval\ order} \mid \sum C_j$

**Status:** Written proof, mechanically verified on exact lemmas and test instances (not peer-reviewed; pending independent audit and Gate 2/3 novelty checks).  
**Author:** `attack-d-4` · **Date:** `2026-12-14`

---

## 1. Exact Problem Statement and Main Result

### Verbatim Open Problem (`arXiv:1510.04833v3`, `oneMachine.tex`, lines 93–96)

In their survey of precedence-constrained scheduling complexity — D. Prot and O. Bellenguez-Morineau, *"A survey on how the structure of precedence constraints may change the complexity class of scheduling problems"*, *Journal of Scheduling* **21**(1):3–16 (2018), `doi:10.1007/s10951-017-0519-z` (`arXiv:1510.04833v3`, Jan. 24, 2017, §2.2 `oneMachine.tex`, L93–96) — the authors state:

> *"A wider open question is when we consider the problem with equal weights, i.e., $1|prec|\sum C_i$. The problem is still $\mathcal{NP}$-hard, even if the precedence graph is of indegree at most 2 (see [LRK78]). Nevertheless, we may hope that the problem becomes polynomial for precedence graphs with dimension larger than two. It is also possible that the problem is solvable in polynomial time if the precedence graph is an interval order graph, and even for larger classes like quasi-interval order graphs and over-interval order graphs."*

### Formal Definition ($1 \mid \mathrm{interval\ order} \mid \sum C_j$)

An instance consists of $N$ jobs $J = \{1, \dots, N\}$ with positive integer processing times $\tilde{p}_1, \dots, \tilde{p}_N \in \mathbb{Z}_{>0}$ (unit weights $w_j = 1$) and an **interval order** precedence poset $P = (J, \prec)$ represented by closed integer intervals $[l_j, r_j] \subseteq \{1, \dots, r\}$ ($l_j \le r_j$) such that
$$i \prec j \iff r_i < l_j.$$
(Equivalently, $P$ is a $(2+2)$-free poset [Fishburn 1970; Papadimitriou & Yannakakis 1979].) A feasible non-preemptive single-machine schedule without idle time is a linear extension $\pi = (\pi_1, \dots, \pi_N)$ of $P$ (i.e., a bijection $\pi : \{1, \dots, N\} \to J$ satisfying $\pi^{-1}(i) < \pi^{-1}(j)$ whenever $i \prec j$). The completion time of job $\pi_a$ is $C_{\pi_a}(\pi) = \sum_{s=1}^a \tilde{p}_{\pi_s}$, and the objective is to minimize the total completion time
$$\sum_{j=1}^N C_j(\pi) \;=\; \sum_{a=1}^N (N + 1 - a)\,\tilde{p}_{\pi_a}.$$
In the **decision version**, we are additionally given an integer threshold $T \in \mathbb{Z}_{\ge 0}$ and asked whether there exists a linear extension $\pi$ of $P$ with $\sum_{j=1}^N C_j(\pi) \le T$.

### Context and Known Boundary

- Weighted $1 \mid \mathrm{interval\ order} \mid \sum w_j C_j$ was proved $\mathsf{NP}$-hard by Ambühl, Mastrolilli, Mutsanas, and Svensson (*Math. Oper. Res.* **36**(4):653–669, 2011; `doi:10.1287/moor.1110.0512`) using exponential weights $w_j = k^i$ and exponential processing times, and admits a PTAS (Sitters, *SIAM J. Comput.* **50**(5):1580–1602, 2021; `doi:10.1137/19M126918X`).
- Unweighted $1 \mid \mathrm{prec} \mid \sum C_j$ is strongly $\mathsf{NP}$-hard even for precedence graphs of indegree at most $2$ (Lenstra & Rinnooy Kan, *Oper. Res.* **26**(1):22–35, 1978; `doi:10.1287/opre.26.1.22`; Lawler, *Ann. Discrete Math.* **2**:75–90, 1978; `doi:10.1016/S0167-5060(08)70323-6`).
- Quasi-interval order graphs (Moukrim 1999, `doi:10.1016/s0167-6377(99)00003-6`) and over-interval order graphs (Chardon & Moukrim 2005, `doi:10.1137/s0895480101394999`) strictly contain the class of interval order graphs (`arXiv:1510.04833v3`, `Graphs.tex` L132–133).

### Main Results

**Theorem 1 (Strong $\mathsf{NP}$-Completeness of $1 \mid \mathrm{interval\ order} \mid \sum C_j$).**  
*The decision problem $1 \mid \mathrm{interval\ order} \mid \sum C_j$ is **strongly $\mathsf{NP}$-complete**; equivalently, the optimization problem is strongly $\mathsf{NP}$-hard. In particular, unless $\mathsf{P} = \mathsf{NP}$, $1 \mid \mathrm{interval\ order} \mid \sum C_j$ (as well as $1 \mid \mathrm{qio} \mid \sum C_j$ and $1 \mid \mathrm{oio} \mid \sum C_j$) is not solvable in polynomial or even pseudo-polynomial time.*

As a sharp structural contrast explaining why at least four distinct processing times (in fact unboundedly many in our construction) are needed, we also establish:

**Proposition 2 (Exact $O(N \log N)$ Algorithm for $\le 3$ Distinct Processing Times).**  
*Restricted to instances of $1 \mid \mathrm{interval\ order} \mid \sum C_j$ with at most three distinct processing times ($|\{\tilde{p}_1, \dots, \tilde{p}_N\}| \le 3$), an exact optimal schedule can be computed in $O(N \log N)$ time.*

We also note in Section 6 an explicit $17$-job unweighted interval-order instance with processing times in $\{1, \dots, 17\}$ demonstrating that the standard $3$-cycle Linear Ordering LP relaxation is **not** integral for $1 \mid \mathrm{interval\ order} \mid \sum C_j$ (`LP = 1858 < 1860 = OPT`).

---

## 2. Timestamp Characterization and Copy Collapse

For any linear extension $\pi$ of $(J, \prec)$ and any unordered pair $\{i, j\} \subseteq J$,
$$\tilde{p}_i\,\mathbf{1}[\pi^{-1}(i) < \pi^{-1}(j)] + \tilde{p}_j\,\mathbf{1}[\pi^{-1}(j) < \pi^{-1}(i)] = \min(\tilde{p}_i, \tilde{p}_j) + |\tilde{p}_i - \tilde{p}_j|\,\mathbf{1}[\text{longer precedes shorter}].$$
Summing over all unordered pairs and adding $\sum_{j \in J} \tilde{p}_j$ yields the exact identity
$$\sum_{j=1}^N C_j(\pi) \;=\; C_{\mathrm{base}} + \sum_{\substack{i, j \in J \\ \tilde{p}_i > \tilde{p}_j}} (\tilde{p}_i - \tilde{p}_j)\,\mathbf{1}[\pi^{-1}(i) < \pi^{-1}(j)], \tag{1}$$
where
$$C_{\mathrm{base}} \;:=\; \sum_{j=1}^N \tilde{p}_j + \sum_{1 \le i < j \le N} \min(\tilde{p}_i, \tilde{p}_j)$$
depends only on the multiset of processing times and is independent of $\pi$.

### Lemma 1 (Timestamp / Bucket Equivalence)
*Let $P = (J, \prec)$ be an interval order given by closed integer intervals $[L_j, R_j] \subseteq \{0, 1, \dots, M\}$ ($i \prec j \iff R_i < L_j$) and processing times $\tilde{p}_j \in \mathbb{Z}_{>0}$. Define the bucket objective on $\mathcal{D} := \prod_{j=1}^N ([L_j, R_j] \cap \mathbb{Z})$ by*
$$\Phi(t) \;:=\; \sum_{\substack{i, j \in J \\ \tilde{p}_i > \tilde{p}_j}} (\tilde{p}_i - \tilde{p}_j)\,\mathbf{1}[t_i < t_j].$$
*Then*
$$\min_{\pi \in \mathcal{L}(P)} \sum_{j=1}^N C_j(\pi) \;=\; C_{\mathrm{base}} + \min_{t \in \mathcal{D}} \Phi(t).$$

*Proof.*
- **($\le$):** Given any $t \in \mathcal{D}$, define $\pi$ by sorting $J$ in strictly increasing lexicographic order of the triple $(t_j, \tilde{p}_j, j)$. If $i \prec j$, then $R_i < L_j$, so $t_i \le R_i < L_j \le t_j$, whence $(t_i, \tilde{p}_i, i) < (t_j, \tilde{p}_j, j)$ and $\pi^{-1}(i) < \pi^{-1}(j)$; thus $\pi \in \mathcal{L}(P)$. Moreover, for any $i, j \in J$ with $\tilde{p}_i > \tilde{p}_j$, we have $(t_i, \tilde{p}_i, i) < (t_j, \tilde{p}_j, j)$ if and only if $t_i < t_j$ (if $t_i = t_j$ then $\tilde{p}_j < \tilde{p}_i$ places $j$ before $i$). By (1), $\sum_j C_j(\pi) = C_{\mathrm{base}} + \Phi(t)$.
- **($\ge$):** Conversely, let $\pi = (\pi_1, \dots, \pi_N) \in \mathcal{L}(P)$ be any linear extension. For each $a \in \{1, \dots, N\}$, set
  $$t_{\pi_a} \;:=\; \max_{1 \le s \le a} L_{\pi_s} \;\in\; \mathbb{Z}.$$
  Clearly $t_{\pi_a} \ge L_{\pi_a}$. We claim $t_{\pi_a} \le R_{\pi_a}$: otherwise there exists $s \in \{1, \dots, a\}$ with $R_{\pi_a} < L_{\pi_s}$. Since $L_{\pi_a} \le R_{\pi_a}$, we must have $s < a$, and $R_{\pi_a} < L_{\pi_s}$ means $\pi_a \prec \pi_s$, contradicting that $\pi$ is a linear extension. Hence $t \in \mathcal{D}$. Furthermore, $t_{\pi_1} \le t_{\pi_2} \le \dots \le t_{\pi_N}$ is nondecreasing, so $t_i < t_j$ implies $\pi^{-1}(i) < \pi^{-1}(j)$. Therefore $\mathbf{1}[t_i < t_j] \le \mathbf{1}[\pi^{-1}(i) < \pi^{-1}(j)]$ for every pair $(i, j)$ with $\tilde{p}_i > \tilde{p}_j$, and (1) gives $C_{\mathrm{base}} + \Phi(t) \le \sum_j C_j(\pi)$. $\blacksquare$

*Proof of Proposition 2 ($\le 3$ distinct processing times).* Let the distinct processing times be $v_1 < v_2 < v_3$ (if fewer than three exist, omit empty classes), and partition $J = C \sqcup B \sqcup A$ with $\tilde{p}_j = v_1, v_2, v_3$ respectively. In Lemma 1's $(\ge)$ construction, every timestamp $t_{\pi_a} = \max_{1 \le s \le a} L_{\pi_s}$ belongs to the set $X = \{x_1 < \dots < x_{m'}\}$ of distinct left endpoints ($m' \le N$). Hence minimizing $\Phi(t)$ over $t \in \prod_{j=1}^N ([L_j, R_j] \cap X)$ attains the exact optimum. For each job $j$, let $L'_j \in \{1, \dots, m'\}$ be the index with $x_{L'_j} = L_j$ and $R'_j := \max\{s \in \{1, \dots, m'\} : x_s \le R_j\} \ge L'_j$. Every $a \in A$ appears only on the left of $\mathbf{1}[t_a < t_j]$, so increasing $t_a$ to $x_{R'_a}$ never increases $\Phi(t)$. Symmetrically, every $c \in C$ appears only on the right of $\mathbf{1}[t_i < t_c]$, so decreasing $t_c$ to $x_{L'_c} = L_c$ never increases $\Phi(t)$. With $A$ and $C$ thus fixed, pairs within $B \times B$ contribute $0$ (since $v_2 - v_2 = 0$), so each $b \in B$ independently chooses $s_b \in \{L'_b, \dots, R'_b\}$ minimizing the common unary function $u(s) := (v_3 - v_2)|\{a \in A : R'_a < s\}| + (v_2 - v_1)|\{c \in C : s < L'_c\}|$. Computing $u(s)$ for all $s \in \{1, \dots, m'\}$ via prefix sums and answering range-minimum queries over $[L'_b, R'_b]$ (via a static sparse table or segment tree) takes $O(N \log N)$ time. $\blacksquare$

### Lemma 2 (Identical-Copy Collapse)
*Suppose the job set $J$ is partitioned into job types $\mathcal{T}$ such that all $c_a$ copies of type $a \in \mathcal{T}$ share the same interval $[L_a, R_a]$ and the same processing time $\tilde{p}_a$. Then there exists an optimal timestamp vector $t^* \in \mathcal{D}$ minimizing $\Phi(t)$ in which all $c_a$ copies of each type $a \in \mathcal{T}$ receive the same timestamp $t^*_a \in [L_a, R_a] \cap \mathbb{Z}$.*

*Proof.* Starting from any minimizer $t \in \mathcal{D}$ of $\Phi$, process each job type $a \in \mathcal{T}$ sequentially. Because all $c_a$ copies of type $a$ have equal processing time $\tilde{p}_a$, pairs of copies of the same type $a$ contribute $0$ to $\Phi$. Holding all jobs outside type $a$ fixed, each copy $r \in \{1, \dots, c_a\}$ of type $a$ contributes the exact same function $g_a(t^{(r)})$ to $\Phi$. Moving all $c_a$ copies to a single timestamp $t^*_a \in \arg\min_{r \in \{1,\dots,c_a\}} g_a(t^{(r)}) \subseteq [L_a, R_a] \cap \mathbb{Z}$ does not increase $\Phi$. Repeating over all $a \in \mathcal{T}$ produces a collapsed minimizer. $\blacksquare$

---

## 3. Parabolic Anchor Potential and Endpoint Forcing

Fix integers $M \ge 20$, $A_{\mathrm{mult}} \ge 1$, $K \ge 1$, and set $P_{\max} := 4 M K$. We introduce two families of **anchor jobs**, each assigned a singleton interval $[k, k]$ (so its timestamp is uniquely forced to $t = k$):

- **High anchors** (processing time $\tilde{p} = P_{\max} + 1$): for each $k \in \{0, 1, \dots, M - 1\}$, place $A_{\mathrm{mult}}(2M - 2k - 1)$ jobs with interval $[k, k]$. Total count: $A_{\mathrm{mult}} \sum_{k=0}^{M-1} (2M - 2k - 1) = A_{\mathrm{mult}} M^2$.
- **Low anchors** (processing time $\tilde{p} = 1$): for each $k \in \{1, 2, \dots, M\}$, place $A_{\mathrm{mult}}(2M + 2k - 1)$ jobs with interval $[k, k]$. Total count: $A_{\mathrm{mult}} \sum_{k=1}^{M} (2M + 2k - 1) = 3 A_{\mathrm{mult}} M^2$.

The total number of anchor jobs is $4 A_{\mathrm{mult}} M^2$. Since every anchor sits at a fixed singleton bucket, the total contribution of anchor–anchor pairs to $\Phi(t)$ is the schedule-independent constant
$$C_{\mathrm{anc}} \;:=\; \sum_{k_1 = 0}^{M - 1} A_{\mathrm{mult}}(2M - 2k_1 - 1) \cdot A_{\mathrm{mult}}(3M^2 - 2M k_1 - k_1^2) \cdot P_{\max}.$$

### Lemma 3 (Parabolic Potential and Strict Interior Exclusion)
*Let a non-anchor job $j$ have interval $[L_j, R_j] \subseteq \{0, 1, \dots, M\}$ ($L_j < R_j$) and processing time $\tilde{p}_j = p_j + 1$ with $0 < p_j < P_{\max}$.*
1. *(Exact quadratic potential)* *When job $j$ is placed at timestamp $t \in \{0, 1, \dots, M\}$, its total pairwise contribution to $\Phi$ against all anchor jobs equals*
   $$U_{p_j}(t) \;=\; A_{\mathrm{mult}}\Big(3M^2 p_j + 2M(P_{\max} - 2p_j)\,t - P_{\max}\,t^2\Big). \tag{2}$$
2. *(Endpoint difference)* *Writing $p_j = K(2M - L_j - R_j) + \delta_j$, we have*
   $$U_{p_j}(R_j) - U_{p_j}(L_j) \;=\; -4 M A_{\mathrm{mult}}(R_j - L_j)\,\delta_j. \tag{3}$$
3. *(Strict interior exclusion)* *Let $H_j := \sum_{i \text{ non-anchor},\, i \neq j} |p_j - p_i|$. If $A_{\mathrm{mult}} P_{\max} > H_j$, then in every optimal timestamp vector $t^* \in \mathcal{D}$ minimizing $\Phi$, job $j$ must be placed at one of its two endpoints: $t^*_j \in \{L_j, R_j\}$.*

*Proof.*
1. For any $t \in \{0, \dots, M\}$, the number of high anchors strictly before $t$ is
   $$A_{\mathrm{mult}} \sum_{k=0}^{t-1} (2M - 2k - 1) = A_{\mathrm{mult}}(2Mt - t^2),$$
   each contributing $(P_{\max} + 1) - (p_j + 1) = P_{\max} - p_j$. The number of low anchors strictly after $t$ is
   $$A_{\mathrm{mult}} \sum_{k=t+1}^{M} (2M + 2k - 1) = A_{\mathrm{mult}}\big(3M^2 - (2Mt + t^2)\big) = A_{\mathrm{mult}}(3M^2 - 2Mt - t^2),$$
   each contributing $(p_j + 1) - 1 = p_j$. Summing gives
   $$U_{p_j}(t) = A_{\mathrm{mult}}\big[(P_{\max} - p_j)(2Mt - t^2) + p_j(3M^2 - 2Mt - t^2)\big] = A_{\mathrm{mult}}\big(3M^2 p_j + 2M(P_{\max} - 2p_j)t - P_{\max} t^2\big).$$
2. From (2) and $P_{\max} = 4 M K$,
   $$U_{p_j}(R_j) - U_{p_j}(L_j) = A_{\mathrm{mult}}(R_j - L_j)\big[2M(P_{\max} - 2p_j) - P_{\max}(L_j + R_j)\big] = 4 M A_{\mathrm{mult}}(R_j - L_j)\big[K(2M - L_j - R_j) - p_j\big] = -4 M A_{\mathrm{mult}}(R_j - L_j)\delta_j.$$
3. Fix the timestamps of all jobs other than $j$, and denote by $g_j(t) = U_{p_j}(t) + h_j(t)$ the total contribution of job $j$ to $\Phi$ when placed at $t \in [L_j, R_j] \cap \mathbb{Z}$, where $h_j(t)$ is its interaction with all other non-anchor jobs. Since every non-anchor job $i \neq j$ contributes a value in $[0, |p_j - p_i|]$ to $h_j(t)$, we have $0 \le h_j(t) \le H_j$ for all $t$, hence $h_j(t) \ge h_j(L_j) - H_j$ and $h_j(t) \ge h_j(R_j) - H_j$. Take any interior integer $t \in (L_j, R_j)$ and set $\lambda := \frac{R_j - t}{R_j - L_j} \in (0, 1)$, so $1 - \lambda = \frac{t - L_j}{R_j - L_j}$ and $\lambda L_j + (1 - \lambda) R_j = t$. By the quadratic identity
   $$-t^2 + \lambda L_j^2 + (1 - \lambda) R_j^2 = (t - L_j)(R_j - t),$$
   we obtain
   $$U_{p_j}(t) = \lambda U_{p_j}(L_j) + (1 - \lambda) U_{p_j}(R_j) + A_{\mathrm{mult}} P_{\max} (t - L_j)(R_j - t).$$
   Combining with $h_j(t) \ge \lambda h_j(L_j) + (1 - \lambda) h_j(R_j) - H_j$ yields
   $$g_j(t) \;\ge\; \lambda g_j(L_j) + (1 - \lambda) g_j(R_j) + A_{\mathrm{mult}} P_{\max} (t - L_j)(R_j - t) - H_j \;\ge\; \min\big(g_j(L_j), g_j(R_j)\big) + A_{\mathrm{mult}} P_{\max} - H_j.$$
   Since $(t - L_j)(R_j - t) \ge 1$ and $A_{\mathrm{mult}} P_{\max} > H_j$, we have $g_j(t) > \min(g_j(L_j), g_j(R_j))$ strictly, so $t$ cannot be optimal. $\blacksquare$

---

## 4. Polynomial-Time Reduction from `INDEPENDENT SET`

We reduce from the classical $\mathsf{NP}$-complete problem `INDEPENDENT SET` (Karp 1972, `doi:10.1007/978-1-4684-2001-2_9`; Garey & Johnson 1979, Problem GT20): given a simple undirected graph $G = (V, E)$ and an integer $k \in \{0, 1, \dots, |V|\}$, decide whether $\alpha(G) \ge k$.

### Step 0: Handling Isolated Vertices
Let $V_0 := \{v \in V : \deg_G(v) = 0\}$, $G' := G - V_0 = (V', E)$, $n := |V'|$, $m := |E|$, and $k' := k - |V_0|$. Since every isolated vertex belongs to every maximum independent set, $\alpha(G) = |V_0| + \alpha(G')$, so $\alpha(G) \ge k \iff \alpha(G') \ge k'$.
- If $k' \le 0$, output the trivial YES instance ($N = 1$, interval $[1, 1]$, $\tilde{p}_1 = 1$, $T = 1$).
- If $m = 0$ and $k' \ge 1$, or if $k' > n$, output the trivial NO instance ($N = 1$, interval $[1, 1]$, $\tilde{p}_1 = 1$, $T = 0$).

Otherwise, $m \ge 1$, $2 \le n \le 2m$, $\deg_{G'}(v) \ge 1$ for every $v \in V'$, and $1 \le k' \le n$. Order the edges arbitrarily as $e_0 = \{u_0, v_0\}, \dots, e_{m-1} = \{u_{m-1}, v_{m-1}\}$.

### Step 1: Explicit Polynomial Parameters
Set all parameters as explicit polynomials in $m$:
$$M := 10m + 10, \qquad C_P := 24 m^2 M, \qquad C_B := 1, \qquad A_{\mathrm{mult}} := 40 m C_P,$$
$$K := 50 A_{\mathrm{mult}} C_P, \qquad P_{\max} := 4 M K, \qquad R := 20 m^2 M K.$$
Note that $M \ge 20$, $C_P \ge 480$ is divisible by $4$, $K > 10^8$ is divisible by $4$, and $R$ is divisible by $10$.

### Step 2: Port and Bridge Intervals
We construct $N_{\mathrm{var}} = 2m + n_B$ variable job types $\mathcal{T} = \mathcal{P} \sqcup \mathcal{B}$ (with $n_B := \sum_{v \in V'} (\deg_{G'}(v) - 1) = 2m - n \le 2m - 2$):

1. **Port job types $\mathcal{P}$ ($2m$ types, each with multiplicity $c_a = C_P$):**  
   For each edge block $k \in \{0, \dots, m - 1\}$ with edge $e_k = \{u_k, v_k\}$:
   - Port $P_{k, 0}$ (owned by $u_k$): interval $[10k + 1, 10k + 6]$, private interior point $x(P_{k, 0}) := 10k + 2$.
   - Port $P_{k, 1}$ (owned by $v_k$): interval $[10k + 4, 10k + 9]$, private interior point $x(P_{k, 1}) := 10k + 8$.

2. **Bridge job types $\mathcal{B}$ ($n_B$ types, each with multiplicity $c_a = C_B = 1$):**  
   For each vertex $v \in V'$, list its incident ports in strictly increasing order of block index as $Q_{v, 1}, \dots, Q_{v, d(v)}$ (where $d(v) = \deg_{G'}(v) \ge 1$). For each $r \in \{1, \dots, d(v) - 1\}$, introduce bridge type
   $$B_{v, r} \;:=\; \big[x(Q_{v, r}),\; x(Q_{v, r+1})\big],$$
   connecting $q_1(B_{v, r}) := Q_{v, r}$ and $q_2(B_{v, r}) := Q_{v, r+1}$.

### Geometric and Parity Properties of $\mathcal{P} \sqcup \mathcal{B}$
Direct inspection of coordinates mod $10$ establishes:
- **(G1) Bounds:** Every $a \in \mathcal{T}$ has $1 \le L_a < R_a \le 10m - 1 = M - 11$, so $23 \le 2M - L_a - R_a \le 2M - 3$.
- **(G2) Lengths:** Every port $Q \in \mathcal{P}$ has $R_Q - L_Q = 5$. Every bridge $B = B_{v, r} \in \mathcal{B}$ connects ports in blocks $k_1 < k_2$, so $4 \le (10(k_1 + 1) + 2) - (10k_1 + 8) \le R_B - L_B \le 10m - 4 < M$.
- **(G3) Endpoint & parity separation:** Port endpoints lie in $\{1, 4, 6, 9\} \pmod{10}$ and every port has $L_Q + R_Q$ **odd** ($20k + 7$ or $20k + 13$, strictly increasing across all $2m$ ports). Bridge endpoints lie in $\{2, 8\} \pmod{10}$ and every bridge has $L_B + R_B$ **even**. Hence **no port and bridge share an endpoint**, and for every pair $\{a, b\} \subset \mathcal{T}$ not both in $\mathcal{B}$,
  $$\big|(L_a + R_a) - (L_b + R_b)\big| \;\ge\; 1. \tag{4}$$
- **(G4) Port–Port relations:** Two ports in different blocks are strictly disjoint ($10k + 9 < 10(k+1) + 1$). Inside block $k$, $P_{k,0}$ and $P_{k,1}$ interleave ($10k + 1 < 10k + 4 < 10k + 6 < 10k + 9$) with $(L_{P_{k,1}} + R_{P_{k,1}}) - (L_{P_{k,0}} + R_{P_{k,0}}) = 6$.
- **(G5) Port–Bridge relations:** Take any bridge $B = B_{v, r} = [x_1, x_2]$ connecting $q_1 = Q_{v, r}$ (in block $k_1$) and $q_2 = Q_{v, r+1}$ (in block $k_2 > k_1$), and any port $Q \in \mathcal{P}$:
  - If $Q = q_1$, then $L_Q < L_B < R_Q < R_B$ (left-interleaving) and
    $$\alpha_0(B) := (L_B + R_B) - (L_{q_1} + R_{q_1}) = x_2 - 10k_1 - 5 \;\ge\; (10k_1 + 12) - 10k_1 - 5 = 7.$$
  - If $Q = q_2$, then $L_B < L_Q < R_B < R_Q$ (right-interleaving) and
    $$\beta_0(B) := (L_{q_2} + R_{q_2}) - (L_B + R_B) = 10k_2 + 5 - x_1 \;\ge\; 10k_2 + 5 - (10k_2 - 2) = 7.$$
  - If $Q$ is the partner of $q_1$ in block $k_1$: when $q_1 = P_{k_1, 0}$ ($x_1 = 10k_1 + 2$), $Q = [10k_1+4, 10k_1+9]$ satisfies $L_B < L_Q < R_Q < R_B$ (strictly nested inside $B$); when $q_1 = P_{k_1, 1}$ ($x_1 = 10k_1 + 8$), $Q = [10k_1+1, 10k_1+6]$ satisfies $R_Q < L_B$ (strictly disjoint).
  - Symmetrically, the partner of $q_2$ in block $k_2$ is either strictly disjoint from $B$ (if $q_2 = P_{k_2, 0}$) or strictly nested inside $B$ (if $q_2 = P_{k_2, 1}$).
  - Any port $Q$ in a block $k$ with $k_1 < k < k_2$ is strictly nested inside $B$ ($L_B < L_Q < R_Q < R_B$), and any port in a block $k < k_1$ or $k > k_2$ is strictly disjoint from $B$.
  - Furthermore, $\alpha_0(B) + \beta_0(B) = (L_{q_2} + R_{q_2}) - (L_{q_1} + R_{q_1}) \le (20m - 7) - 7 < 2M$, so $\mu_0(B) := \min(\alpha_0(B), \beta_0(B))$ satisfies $7 \le \mu_0(B) < M$.

### Step 3: Target Biases and Integer Jacobi Calibration of Processing Times
For each bridge $B \in \mathcal{B}$, define the even positive integer
$$\gamma_B \;:=\; \frac{1}{2} C_P \mu_0(B) K \;\in\; 2\mathbb{Z}_{>0}.$$
Define the target linear coefficient vector $L^{\mathrm{target}} \in \mathbb{Z}^{\mathcal{T}}$ by:
- $L^{\mathrm{target}}_B := -\gamma_B$ for every bridge $B \in \mathcal{B}$;
- $L^{\mathrm{target}}_Q := -\sum_{B \in \mathcal{B} : Q \in \{q_1(B), q_2(B)\}} \frac{1}{2}\gamma_B \;-\; R \cdot \mathbf{1}[Q = Q_{v, 1} \text{ for some } v \in V']$ for every port $Q \in \mathcal{P}$.

Set the baseline processing parameter $p^{(0)}_a := K(2M - L_a - R_a)$ for every $a \in \mathcal{T}$. We seek integers $\hat{\delta}_a \in \mathbb{Z}$ with $|\hat{\delta}_a| < K/50$ and set $p_a := p^{(0)}_a + \hat{\delta}_a$ (and actual job processing times $\tilde{p}_a := p_a + 1$). Notice that for any $\delta \in \mathbb{R}^{\mathcal{T}}$ with $\|\delta\|_\infty < K/50$, property (G3) implies $|p^{(0)}_a - p^{(0)}_b| \ge K > |\delta_a - \delta_b|$ for every pair $\{a, b\} \subset \mathcal{T}$ not both in $\mathcal{B}$, so $\operatorname{sgn}(p_a - p_b) = \operatorname{sgn}(p^{(0)}_a - p^{(0)}_b) \neq 0$, and property (G1) gives $22 K < p_a < (2M - 2) K < \frac{1}{2} P_{\max}$.

For any binary endpoint assignment $z \in \{0, 1\}^{\mathcal{T}}$ — setting all $c_a$ copies of type $a$ to $t_a(z_a) := L_a + (R_a - L_a) z_a \in \{L_a, R_a\}$ — decompose $\Phi(t(z))$ as
$$\Phi(t(z)) \;=\; C_{\mathrm{anc}} + \Phi_{\mathrm{AV}}(z) + \Phi_{\mathrm{PP}}(z) + \Phi_{\mathrm{PB}}(z) + \Phi_{\mathrm{BB}}(z), \tag{5}$$
where the four variable terms are anchor–variable, port–port, port–bridge, and bridge–bridge pairwise sums. Let us expand $\Phi_{\mathrm{AV}} + \Phi_{\mathrm{PP}} + \Phi_{\mathrm{PB}}$ as a polynomial in $z \in \{0, 1\}^{\mathcal{T}}$:

1. **Anchor–Variable:** By Lemma 3(2), setting $D_a := 4 M A_{\mathrm{mult}} c_a (R_a - L_a)$,
   $$\Phi_{\mathrm{AV}}(z) = \sum_{a \in \mathcal{T}} c_a U_{p_a}(L_a) - \sum_{a \in \mathcal{T}} D_a \delta_a z_a.$$
2. **Port–Port:** By (G4), disjoint blocks contribute constants. In block $k$, writing $i = P_{k,0}, j = P_{k,1}$ (with $p_i > p_j$ and $L_i < L_j < R_i < R_j$), checking the four cases of $(z_i, z_j) \in \{0, 1\}^2$ gives $\mathbf{1}[t_i < t_j] = 1 - z_i + z_i z_j$, contributing
   $$C_P^2 (p_i - p_j) - C_P^2 (p_i - p_j) z_i + C_P^2 (p_i - p_j) z_i z_j.$$
3. **Port–Bridge:** For any $Q \in \mathcal{P}$ and $B \in \mathcal{B}$, by (G5) and (G3):
   - *Disjoint:* constant contribution ($0$ linear, $0$ quadratic).
   - *Left-interleaving ($Q = q_1(B)$):* $L_Q < L_B < R_Q < R_B$ and $p_Q > p_B$, so $\mathbf{1}[t_Q < t_B] = 1 - z_Q + z_Q z_B$, contributing $C_P(p_Q - p_B)(1 - z_Q + z_Q z_B)$ (linear term on $z_Q$, quadratic $+C_P(p_Q - p_B) z_Q z_B$).
   - *Right-interleaving ($Q = q_2(B)$):* $L_B < L_Q < R_B < R_Q$ and $p_B > p_Q$, so $\mathbf{1}[t_B < t_Q] = 1 - z_B + z_B z_Q$, contributing $C_P(p_B - p_Q)(1 - z_B + z_B z_Q)$ (linear term on $z_B$, quadratic $+C_P(p_B - p_Q) z_B z_Q$).
   - *Strictly nested ($L_B < L_Q < R_Q < R_B$):* If $p_B > p_Q$, then $\mathbf{1}[t_B < t_Q] = 1 - z_B$, contributing $C_P(p_B - p_Q)(1 - z_B)$; if $p_Q > p_B$, then $\mathbf{1}[t_Q < t_B] = z_B$, contributing $C_P(p_Q - p_B) z_B$. In **both** nested subcases there is **zero** quadratic term, and the linear term falls exclusively on $z_B$!

Collecting all linear coefficients of $z_a$ in $\Phi_{\mathrm{AV}}(z) + \Phi_{\mathrm{PP}}(z) + \Phi_{\mathrm{PB}}(z)$ gives an exact affine function of $\delta$:
$$L_a(\delta) \;=\; -D_a \delta_a + L^{\mathrm{nat}}_a(p^{(0)}) + (E \delta)_a, \tag{6}$$
where $E \in \mathbb{Z}^{\mathcal{T} \times \mathcal{T}}$ and $L^{\mathrm{nat}}(p^{(0)}) \in \mathbb{Z}^{\mathcal{T}}$ are explicitly determined by the port–port and port–bridge linear terms above. Setting $b_a := L^{\mathrm{nat}}_a(p^{(0)}) - L^{\mathrm{target}}_a \in \mathbb{Z}$, the calibration equation $L_a(\delta) = L^{\mathrm{target}}_a$ becomes $(D - E)\delta = b$, where $D = \operatorname{diag}(D_a)_{a \in \mathcal{T}}$.

### Lemma 4 (Strict Diagonal Dominance and Pure-Integer Jacobi Calibration)
*Define $\hat{\delta} := \hat{\delta}^{(S)} \in \mathbb{Z}^{\mathcal{T}}$ by $S := \lceil \log_2(2K) \rceil$ steps of exact integer Jacobi iteration starting from $\hat{\delta}^{(0)} := \mathbf{0}$:*
$$\hat{\delta}^{(s+1)}_a \;:=\; \left\lfloor \frac{b_a + (E \hat{\delta}^{(s)})_a}{D_a} + \frac{1}{2} \right\rfloor \qquad (a \in \mathcal{T},\; s = 0, \dots, S - 1). \tag{7}$$
*Then $\hat{\delta}$ is computable in $O(m^2 \log m)$ integer operations, and satisfies:*
1. $\|\hat{\delta}\|_\infty < K / 50$ *(so all strict orderings $\operatorname{sgn}(p_a - p_b) = \operatorname{sgn}(p^{(0)}_a - p^{(0)}_b)$ on non-$\mathcal{B}^2$ pairs are preserved, and $22K < p_a < 2MK < \frac{1}{2} P_{\max}$);*
2. *the linear-bias residuals $\rho_a := L_a(\hat{\delta}) - L^{\mathrm{target}}_a$ satisfy $|\rho_a| < 2 D_a$ for every $a \in \mathcal{T}$, and*
   $$\sum_{a \in \mathcal{T}} |\rho_a| \;<\; \frac{1}{10} R. \tag{8}$$

*Proof.* We bound $\epsilon := \max_{a \in \mathcal{T}} \frac{1}{D_a}\sum_{j \in \mathcal{T}} |E_{a,j}|$ and $\max_{a \in \mathcal{T}} \frac{|b_a|}{D_a}$ separately for ports and bridges:
- **Port $a \in \mathcal{P}$:** Here $D_a = 20 M A_{\mathrm{mult}} C_P = 800 m M C_P^2$. The only natural linear terms falling on $z_a$ come from its partner port in the same block (at most one pair, weight $C_P^2$, $p^{(0)}$-gap $6K$) and at most one left-interleaving bridge $B$ with $q_1(B) = a$ (weight $C_P$, $p^{(0)}$-gap $< 2MK$). Thus
  $$\sum_{j \in \mathcal{T}} |E_{a,j}| \le 2 C_P^2 + 2 C_P \le 3 C_P^2 \implies \frac{1}{D_a}\sum_{j \in \mathcal{T}} |E_{a,j}| \le \frac{3}{800 m M} < \frac{1}{100}.$$
  Moreover, $|L^{\mathrm{nat}}_a(p^{(0)})| \le 6 C_P^2 K + 2 M C_P K$, and since $a$ is an endpoint of at most two bridges (each with $\frac{1}{2}\gamma_B < \frac{1}{4} C_P M K$) and $R = 20 m^2 M K < C_P M K$, we have $|L^{\mathrm{target}}_a| < \frac{3}{2} C_P M K$. Since $C_P = 24 m^2 M \ge 24 M$,
  $$|b_a| \le |L^{\mathrm{nat}}_a(p^{(0)})| + |L^{\mathrm{target}}_a| < 6 C_P^2 K + \frac{7}{2} M C_P K < 7 C_P^2 K \implies \frac{|b_a|}{D_a} < \frac{7 K}{800 m M} < \frac{K}{128}.$$
- **Bridge $a \in \mathcal{B}$:** By (G2), $R_a - L_a \ge 4$, so $D_a = 4 M A_{\mathrm{mult}}(R_a - L_a) \ge 16 M A_{\mathrm{mult}} = 640 m M C_P$. Only the $2m$ ports contribute to row $a$ of $E$ and $L^{\mathrm{nat}}_a(p^{(0)})$, each with weight $C_P$ and $p^{(0)}$-gap $< 2MK$, while $|L^{\mathrm{target}}_a| = \gamma_a < \frac{1}{2} C_P M K$. Hence
  $$\sum_{j \in \mathcal{T}} |E_{a,j}| \le 4 m C_P \implies \frac{1}{D_a}\sum_{j \in \mathcal{T}} |E_{a,j}| \le \frac{4 m C_P}{640 m M C_P} = \frac{1}{160 M} < \frac{1}{100},$$
  $$|b_a| < 4 m M C_P K + \frac{1}{2} C_P M K < 5 m M C_P K \implies \frac{|b_a|}{D_a} < \frac{5 m M C_P K}{640 m M C_P} = \frac{K}{128}.$$

Thus $\|D^{-1} E\|_\infty = \epsilon < \frac{1}{100}$ and $\|D^{-1} b\|_\infty < \frac{K}{128}$. Since $\|D^{-1} E\|_\infty < 1$, the matrix $I - D^{-1} E$ is invertible with $\|(I - D^{-1} E)^{-1}\|_\infty \le \frac{1}{1 - \epsilon}$, so $(D - E)\delta^* = b$ has a unique real solution $\delta^* \in \mathbb{R}^{\mathcal{T}}$ satisfying
$$\|\delta^*\|_\infty \;\le\; \frac{1}{1 - \epsilon}\|D^{-1} b\|_\infty \;<\; \frac{100}{99} \cdot \frac{K}{128} \;<\; \frac{K}{100}.$$
Set $e_s := \|\hat{\delta}^{(s)} - \delta^*\|_\infty$. Because $\delta^*_a = (b_a + (E\delta^*)_a)/D_a$ and $|\lfloor x + \frac{1}{2}\rfloor - x| \le \frac{1}{2}$, each Jacobi step (7) satisfies
$$|\hat{\delta}^{(s+1)}_a - \delta^*_a| \;\le\; \frac{1}{2} + \frac{|(E(\hat{\delta}^{(s)} - \delta^*))_a|}{D_a} \;\le\; \frac{1}{2} + \epsilon e_s.$$
By induction, $e_s \le \frac{1}{2(1 - \epsilon)} + \epsilon^s e_0$. Since $\epsilon < \frac{1}{100} < \frac{1}{2}$, $e_0 = \|\delta^*\|_\infty < \frac{K}{100}$, and $2^S \ge 2K$,
$$e_S \;<\; \frac{50}{99} + \left(\frac{1}{2}\right)^S \frac{K}{100} \;\le\; \frac{50}{99} + \frac{1}{200} \;<\; 1.$$
Consequently $\|\hat{\delta}\|_\infty < \|\delta^*\|_\infty + 1 < \frac{K}{100} + 1 < \frac{K}{50}$ (using $K > 10^8$). For the residuals, since $\rho_a = b_a - ((D - E)\hat{\delta})_a = ((D - E)(\delta^* - \hat{\delta}))_a$, we have
$$|\rho_a| \;\le\; (1 + \epsilon) D_a e_S \;<\; 2 D_a.$$
Finally, summing $2 D_a$ over the $2m$ ports ($D_a = 20 M A_{\mathrm{mult}} C_P$) and $n_B < 2m$ bridges ($D_a = 4 M A_{\mathrm{mult}}(R_a - L_a) < 4 M^2 A_{\mathrm{mult}}$) and using $16 M < 24 m^2 M = C_P$ and $K = 50 A_{\mathrm{mult}} C_P$ yields
$$\sum_{a \in \mathcal{T}} |\rho_a| \;<\; 2m(40 M A_{\mathrm{mult}} C_P) + 2m(8 M^2 A_{\mathrm{mult}}) \;<\; 81 m M A_{\mathrm{mult}} C_P \;<\; 100 m^2 M A_{\mathrm{mult}} C_P = 2 m^2 M K = \frac{1}{10} R. \quad \blacksquare$$

### Step 4: Output Instance and Decision Threshold
Output the scheduling instance with:
- All $4 A_{\mathrm{mult}} M^2$ anchor jobs (with intervals $[k + 1, k + 1] \subseteq \{1, \dots, M + 1\}$ and processing times $P_{\max} + 1$ for high anchors, $1$ for low anchors);
- For each variable job type $a \in \mathcal{T}$, $c_a$ identical copies with interval $[L_a + 1, R_a + 1] \subseteq \{1, \dots, M + 1\}$ and processing time $\tilde{p}_a := p_a + 1 = p^{(0)}_a + \hat{\delta}_a + 1 \in \{2, \dots, P_{\max}\}$;
- Decision threshold
  $$T(G', k') \;:=\; C_{\mathrm{base}} + C_{\mathrm{anc}} + C_0 - \sum_{B \in \mathcal{B}} \gamma_B - k' R + \frac{3}{10} R \;\in\; \mathbb{Z}, \tag{9}$$
  where $C_0 := \Phi_{\mathrm{AV}}(\mathbf{0}) + \Phi_{\mathrm{PP}}(\mathbf{0}) + \Phi_{\mathrm{PB}}(\mathbf{0})$ is the exact integer value of the non-bridge–bridge variable terms at $z = \mathbf{0}$ ($t_a = L_a$ for all $a \in \mathcal{T}$).

Note that shifting all intervals by $+1$ preserves $r_i < l_j \iff R_i < L_j$, so Lemma 1 applies identically.

---

## 5. Correctness and Polynomiality Proof of Theorem 1

### Step 5a: Endpoint Restriction and Exact QUBO Representation
First verify interior exclusion (Lemma 3(3)) for every non-anchor job $j$ of type $a \in \mathcal{T}$: since $22K < p_b < 2MK$ for every $b \in \mathcal{T}$ and copies of the same type $a$ contribute $0$, we have
$$H_j \;=\; \sum_{b \in \mathcal{T} \setminus \{a\}} c_b |p_a - p_b| \;<\; (2m C_P + n_B) \cdot 2 M K \;<\; 5 m C_P M K \;<\; 160 m C_P M K = A_{\mathrm{mult}} P_{\max}.$$
Therefore, by Lemmas 1, 2, and 3(3), there exists an optimal timestamp vector minimizing $\Phi$ that is collapsed across identical copies and satisfies $t_a \in \{L_a, R_a\}$ for every $a \in \mathcal{T}$, i.e., $t_a = L_a + (R_a - L_a) z_a$ for some $z \in \{0, 1\}^{\mathcal{T}}$.

Collecting the expansion (5)–(6) with $\rho_a = L_a(\hat{\delta}) - L^{\mathrm{target}}_a$, for every $z \in \{0, 1\}^{\mathcal{T}}$ we have the exact identity
$$\Phi(t(z)) \;=\; C_{\mathrm{anc}} + C_0 + \sum_{a \in \mathcal{T}} (L^{\mathrm{target}}_a + \rho_a) z_a + \sum_{k=0}^{m-1} C_P^2 (p_{P_{k,0}} - p_{P_{k,1}}) z_{P_{k,0}} z_{P_{k,1}} + \sum_{B \in \mathcal{B}} C_P z_B\big(\alpha_B z_{q_1(B)} + \beta_B z_{q_2(B)}\big) + \Phi_{\mathrm{BB}}(z), \tag{10}$$
where $\alpha_B := p_{q_1(B)} - p_B$ and $\beta_B := p_B - p_{q_2(B)}$.

Record the four key numerical inequalities (valid for all $m \ge 1$):
1. **Bridge–Bridge noise:** Since $n_B < 2m$ and $|p_{B_1} - p_{B_2}| < 2 M K$ for all $B_1, B_2 \in \mathcal{B}$,
   $$0 \;\le\; \Phi_{\mathrm{BB}}(z) \;\le\; \binom{n_B}{2} \cdot 2 M K \;<\; 2 m^2 \cdot 2 M K = 4 m^2 M K = \frac{1}{5} R. \tag{11}$$
2. **Bridge weights exceed $\gamma_B$:** By Lemma 4(1) and $\mu_0(B) \ge 7$,
   $$\alpha_B = \alpha_0(B) K + \hat{\delta}_{q_1(B)} - \hat{\delta}_B > \left(\mu_0(B) - \frac{1}{25}\right) K > \frac{1}{2} \mu_0(B) K \implies C_P \alpha_B > \gamma_B,$$
   and symmetrically $C_P \beta_B > \gamma_B$.
3. **Wire penalties exceed $2R$:** For every bridge $B \in \mathcal{B}$,
   $$\frac{1}{2} \gamma_B \;=\; \frac{1}{4} C_P \mu_0(B) K \;\ge\; \frac{7}{4}(24 m^2 M) K = 42 m^2 M K \;>\; 40 m^2 M K = 2 R. \tag{12}$$
4. **Edge penalties exceed $2R$:** For every block $k \in \{0, \dots, m - 1\}$, $p_{P_{k,0}} - p_{P_{k,1}} = 6K + \hat{\delta}_{P_{k,0}} - \hat{\delta}_{P_{k,1}} > 5K$, so
   $$C_P^2 (p_{P_{k,0}} - p_{P_{k,1}}) \;>\; 5 C_P^2 K = 2880 m^4 M^2 K \;>\; 40 m^2 M K = 2 R. \tag{13}$$

### Step 5b: Completeness ($\alpha(G') \ge k' \implies \mathrm{OPT} \le T(G', k')$)
Suppose $G'$ contains an independent set $I \subseteq V'$ of size $|I| \ge k'$. Define $z \in \{0, 1\}^{\mathcal{T}}$ by setting
$$z_Q := \mathbf{1}[v(Q) \in I] \quad (Q \in \mathcal{P}), \qquad z_B := \mathbf{1}[v(B) \notin I] \quad (B \in \mathcal{B}),$$
where $v(Q), v(B) \in V'$ denote the vertices owning port $Q$ and bridge $B$. Evaluate every term of (10):
- **Edge terms:** Since $I$ is independent, $z_{P_{k,0}} z_{P_{k,1}} = \mathbf{1}[u_k \in I \text{ and } v_k \in I] = 0$ for every $k$.
- **Bridge and port-compensation terms:** For each bridge $B \in \mathcal{B}$ of vertex $v = v(B)$ connecting $q_1, q_2$:
  - if $v \in I$, then $z_{q_1} = z_{q_2} = 1$ and $z_B = 0$, so $z_B(C_P \alpha_B z_{q_1} + C_P \beta_B z_{q_2} - \gamma_B) - \frac{1}{2}\gamma_B(z_{q_1} + z_{q_2}) = -\gamma_B$;
  - if $v \notin I$, then $z_{q_1} = z_{q_2} = 0$ and $z_B = 1$, so the same expression equals $-\gamma_B$.
  Summing over all $B \in \mathcal{B}$ gives $-\sum_{B \in \mathcal{B}} \gamma_B$.
- **Vertex rewards:** $-R \sum_{v \in V'} z_{Q_{v, 1}} = -|I| R \le -k' R$.
- **Residuals and bridge–bridge noise:** By (8) and (11), $\sum_a \rho_a z_a \le \sum_a |\rho_a| < \frac{1}{10} R$ and $\Phi_{\mathrm{BB}}(z) < \frac{1}{5} R$.

Therefore, by Lemma 1 and (9)–(10),
$$\mathrm{OPT} \;\le\; C_{\mathrm{base}} + \Phi(t(z)) \;<\; C_{\mathrm{base}} + C_{\mathrm{anc}} + C_0 - \sum_{B \in \mathcal{B}} \gamma_B - k' R + \frac{1}{10} R + \frac{1}{5} R \;=\; T(G', k').$$

### Step 5c: Soundness ($\alpha(G') \le k' - 1 \implies \mathrm{OPT} > T(G', k')$)
Let $z \in \{0, 1\}^{\mathcal{T}}$ be an optimal binary endpoint vector minimizing $\Phi(t(z))$. By (8) and (11), $\sum_a \rho_a z_a > -\frac{1}{10} R$ and $\Phi_{\mathrm{BB}}(z) \ge 0$. Grouping the terms of (10) belonging to each bridge $B \in \mathcal{B}$, check all four assignments to $(z_{q_1(B)}, z_{q_2(B)}) \in \{0, 1\}^2$ using $C_P \alpha_B > \gamma_B$ and $C_P \beta_B > \gamma_B$:
- $(0, 0)$: $\min_{z_B \in \{0, 1\}} (-\gamma_B z_B) = -\gamma_B$;
- $(1, 0)$: $\min_{z_B \in \{0, 1\}} (C_P \alpha_B - \gamma_B) z_B - \frac{1}{2}\gamma_B = -\frac{1}{2}\gamma_B = -\gamma_B + \frac{1}{2}\gamma_B$;
- $(0, 1)$: $\min_{z_B \in \{0, 1\}} (C_P \beta_B - \gamma_B) z_B - \frac{1}{2}\gamma_B = -\frac{1}{2}\gamma_B = -\gamma_B + \frac{1}{2}\gamma_B$;
- $(1, 1)$: $\min_{z_B \in \{0, 1\}} (C_P(\alpha_B + \beta_B) - \gamma_B) z_B - \gamma_B = -\gamma_B$.

Thus every bridge $B \in \mathcal{B}$ satisfies the exact lower bound
$$z_B\big(C_P \alpha_B z_{q_1(B)} + C_P \beta_B z_{q_2(B)} - \gamma_B\big) - \frac{1}{2}\gamma_B\big(z_{q_1(B)} + z_{q_2(B)}\big) \;\ge\; -\gamma_B + \frac{1}{2}\gamma_B\,\mathbf{1}[z_{q_1(B)} \neq z_{q_2(B)}]. \tag{14}$$

Let $S := \{v \in V' : z_{Q_{v, 1}} = 1\}$, let $w := |\{B \in \mathcal{B} : z_{q_1(B)} \neq z_{q_2(B)}\}|$ be the number of broken wires, and let $e := |\{k \in \{0, \dots, m - 1\} : z_{P_{k, 0}} = z_{P_{k, 1}} = 1\}|$ be the number of violated edge blocks. We extract a valid independent set $I \subseteq S$ as follows:
1. Delete from $S$ every vertex $v$ that owns at least one broken wire $B_{v, r}$. Since each bridge belongs to a unique vertex, at most $w$ vertices are deleted; let $S'$ be the remaining subset ($|S'| \ge |S| - w$).
2. Every vertex $v \in S'$ has $z_{Q_{v, 1}} = 1$ and no broken wire along its chain $Q_{v, 1}, \dots, Q_{v, d(v)}$, so $z_Q = 1$ for **every** port $Q$ of $v$. Consequently, any edge $e_k = \{u_k, v_k\}$ with both $u_k, v_k \in S'$ must satisfy $z_{P_{k, 0}} = z_{P_{k, 1}} = 1$, i.e., block $k$ is violated.
3. For each violated edge block $k$ with both endpoints in $S'$, delete one endpoint from $S'$ (at most $e$ deletions).

The resulting set $I \subseteq S'$ is an independent set of $G'$, whence
$$\alpha(G') \;\ge\; |I| \;\ge\; |S| - w - e \implies |S| \;\le\; \alpha(G') + w + e. \tag{15}$$

Substituting (12), (13), (14), and (15) into (10) gives
$$\begin{aligned}
\Phi(t(z)) &\;>\; C_{\mathrm{anc}} + C_0 - \sum_{B \in \mathcal{B}} \gamma_B - R|S| + 2R\,w + 2R\,e - \frac{1}{10} R \\
&\;\ge\; C_{\mathrm{anc}} + C_0 - \sum_{B \in \mathcal{B}} \gamma_B - R\,\alpha(G') + R(w + e) - \frac{1}{10} R \\
&\;\ge\; C_{\mathrm{anc}} + C_0 - \sum_{B \in \mathcal{B}} \gamma_B - R\,\alpha(G') - \frac{1}{10} R.
\end{aligned}$$
In particular, if $\alpha(G') \le k' - 1$, then
$$\mathrm{OPT} = C_{\mathrm{base}} + \Phi(t(z)) \;>\; C_{\mathrm{base}} + C_{\mathrm{anc}} + C_0 - \sum_{B \in \mathcal{B}} \gamma_B - (k' - 1)R - \frac{1}{10} R \;=\; T(G', k') + \frac{6}{10} R \;>\; T(G', k').$$
(Incidentally, the $+R(w + e)$ term also shows that every optimal binary assignment has $w = e = 0$ and directly encodes a maximum independent set of $G'$!)

### Step 5d: Membership in $\mathsf{NP}$ and Strong Polynomiality
- **Membership in $\mathsf{NP}$:** Given a permutation $\pi$ of $\{1, \dots, N\}$, verifying $r_i < l_j \implies \pi^{-1}(i) < \pi^{-1}(j)$ for all pairs and checking $\sum_{a=1}^N (N + 1 - a)\tilde{p}_{\pi_a} \le T$ takes $O(N^2)$ arithmetic operations.
- **Polynomial time and unary-bounded numbers (Strong $\mathsf{NP}$-hardness):**
  - Total number of jobs: $N = 4 A_{\mathrm{mult}} M^2 + 2m C_P + n_B = 3840 m^3 M^3 + 48 m^3 M + (2m - n) = O(m^6)$.
  - Maximum processing time: $P_{\max} + 1 = 4 M K + 1 = 4{,}608{,}000 m^5 M^3 + 1 = O(m^8)$.
  - Maximum interval endpoint: $M + 1 = 10m + 11 = O(m)$.
  - All constants $C_{\mathrm{base}}, C_{\mathrm{anc}}, C_0, \gamma_B, T(G', k')$ and the Jacobi iterates $\hat{\delta}^{(s)}$ ($S = \lceil \log_2(2K)\rceil = O(\log m)$ steps) are computed in $O(m^2 \log m)$ integer operations on $O(\log m)$-bit integers; outputting the $N = O(m^6)$ jobs takes $O(m^6)$ time.

Because both the number of jobs and the largest processing time (and interval endpoint) are bounded by fixed polynomials in $|V| + |E|$, $1 \mid \mathrm{interval\ order} \mid \sum C_j$ is **strongly $\mathsf{NP}$-complete**. Since every interval order graph is a quasi-interval order graph and an over-interval order graph, strong $\mathsf{NP}$-hardness holds for those larger classes as well. $\blacksquare$

---

## 6. Remark: Non-Integrality of the 3-Cycle Linear Ordering LP

Consider the standard $3$-cycle Linear Ordering LP relaxation of $1 \mid P \mid \sum C_j$ with variables $x_{ij} \in [0, 1]$ ($x_{ij} + x_{ji} = 1$, $x_{ij} = 1$ for $i \prec j$, $0 \le x_{ij} + x_{jk} - x_{ik} \le 1$ for all distinct $i, j, k$) minimizing $\sum_j \tilde{p}_j + \sum_{i \neq j} \tilde{p}_i x_{ij}$.

On the $17$-job interval order from the $C_5$ gadget of Ambühl–Mastrolilli–Mutsanas–Svensson (2011) — intervals $[-2, 0], [0, 2], [2, 4], [4, 6], [6, 8], [8, 10]$ ($s_0, \dots, s_5$), $[2i - 1, 10 + 2i]$ ($m_1, \dots, m_5$), $[10 + 2i, 12 + 2i]$ ($e_1, \dots, e_5$), and $[2, 9]$ ($b_{1,5}$), shifted by $+3$ into $[1, 25]$ — with unit weights $w_j = 1$ and positive integer processing times
$$\tilde{p} = (17, 16, 15, 14, 13, 12;\; 12, 11, 10, 9, 8;\; 9, 7, 5, 3, 1;\; 13),$$
the midpoint assignment $x_{ij} := \mathbf{1}[i \prec j] + \frac{1}{2}\mathbf{1}[i \parallel j]$ satisfies every precedence and triangle inequality and achieves LP objective **$1858$**, whereas exact dynamic programming over all $342$ order ideals of the poset shows that the integral optimum is **$1860$** (strict integrality gap $2$). Thus the $3$-cycle Linear Ordering LP fails to be integral even for unweighted interval orders with tiny processing times.

---

## 7. Verification Summary

The standalone pure-integer / `Fraction` script `verify.py` (no floating point, no third-party imports, verified under `.venv/bin/python -B -W error -u`) checks:
1. **Lemma 1 (Timestamp Equivalence)** and **Proposition 2 ($\le 3$ processing times)** against exhaustive linear-extension enumeration on $50$ diverse interval orders (including the $8$-job `Sidney+SPT` failure witness).
2. **Literal expanded-job schedule verification** on full expanded job lists ($N > 2000$ individual jobs) confirming $(2+2)$-freeness, linear-extension feasibility, and exact bit-for-bit equality between $\sum_{a=1}^N (N + 1 - a)\tilde{p}_{\pi_a}$ and $C_{\mathrm{base}} + C_{\mathrm{anc}} + \Phi_{\mathrm{AV}} + \Phi_{\mathrm{PP}} + \Phi_{\mathrm{PB}} + \Phi_{\mathrm{BB}}$.
3. **Lemma 3 (Parabolic potential, concavity identity, interior exclusion)** and **Lemma 4 (strict diagonal dominance, pure-integer Jacobi convergence, residual and noise bounds)** across $14$ test graphs including $K_2, P_3, K_3, C_4, C_5, K_4, C_5+\text{chord}, K_{2,3}, K_{3,3}, \text{Prism}_6, C_7$, the Petersen graph ($n = 10, m = 15$), and graphs with isolated vertices ($K_2 \sqcup K_1$, $K_3 \sqcup 2 K_1$).
4. **Exhaustive verification over all $2^{N_{\mathrm{var}}}$ binary assignments** on $K_2, P_3, K_3, C_4$, and $C_5$ ($2^{15} = 32{,}768$ states), confirming both $\mathrm{OPT} \le T(G', \alpha(G')) < \mathrm{OPT}_{\text{no}}$ and that every global minimizer encodes a valid maximum independent set of size $\alpha(G')$.
5. **Exact `AMMS C_5` unweighted `LOP-LP` integrality gap** (`1858 < 1860`) via exact `Fraction`/integer triangle-inequality verification and exact $342$-state order-ideal DP.

---

## References

1. C. Ambühl, M. Mastrolilli, N. Mutsanas, and O. Svensson, *On the Approximability of Single-Machine Scheduling with Precedence Constraints*, Mathematics of Operations Research **36**(4):653–669 (2011), `doi:10.1287/moor.1110.0512`.
2. M. Chardon and A. Moukrim, *The Coffman–Graham Algorithm Optimally Solves UET Task Systems with Overinterval Orders*, SIAM Journal on Discrete Mathematics **19**(1):109–121 (2005), `doi:10.1137/s0895480101394999`.
3. P. C. Fishburn, *Intransitive Indifference with Unequal Indifference Intervals*, Journal of Mathematical Psychology **7**(1):144–149 (1970), `doi:10.1016/0022-2496(70)90062-3`.
4. M. R. Garey and D. S. Johnson, *Computers and Intractability: A Guide to the Theory of NP-Completeness*, W. H. Freeman, New York (1979).
5. R. M. Karp, *Reducibility among Combinatorial Problems*, in *Complexity of Computer Computations*, Plenum Press, New York, pp. 85–103 (1972), `doi:10.1007/978-1-4684-2001-2_9`.
6. E. L. Lawler, *Sequencing Jobs to Minimize Total Weighted Completion Time Subject to Precedence Constraints*, Annals of Discrete Mathematics **2**:75–90 (1978), `doi:10.1016/S0167-5060(08)70323-6`.
7. J. K. Lenstra and A. H. G. Rinnooy Kan, *Complexity of Scheduling under Precedence Constraints*, Operations Research **26**(1):22–35 (1978), `doi:10.1287/opre.26.1.22`.
8. A. Moukrim, *Optimal Scheduling on Parallel Machines for a New Order Class*, Operations Research Letters **24**(1–2):91–95 (1999), `doi:10.1016/s0167-6377(99)00003-6`.
9. C. H. Papadimitriou and M. Yannakakis, *Scheduling Interval-Ordered Tasks*, SIAM Journal on Computing **8**(3):405–409 (1979), `doi:10.1137/0208031`.
10. D. Prot and O. Bellenguez-Morineau, *A survey on how the structure of precedence constraints may change the complexity class of scheduling problems*, Journal of Scheduling **21**(1):3–16 (2018), `doi:10.1007/s10951-017-0519-z` (`arXiv:1510.04833v3`, Jan. 24, 2017).
11. R. Sitters, *Polynomial Time Approximation Schemes for the Traveling Repairman and Other Minimum Latency Problems*, SIAM Journal on Computing **50**(5):1580–1602 (2021), `doi:10.1137/19M126918X`.
