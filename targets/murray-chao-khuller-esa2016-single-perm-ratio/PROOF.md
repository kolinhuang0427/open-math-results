# Exact Supremum Worst-Case Ratio of Single-Permutation Schedules for $CC \mid v \equiv 1 \mid \sum w_j C_j$

- **Target:** [`TARGET.md`](TARGET.md) — Riley Murray, Megan Chao, and Samir Khuller *(title-page byline, VoR PDF p. 68:1; copyright footer, running heads, DataCite metadata, and Algorithmica 2018 print Riley Murray, Samir Khuller, and Megan Chao)*, *"Scheduling Distributed Clusters of Parallel Machines: Primal-Dual and LP-based Approximation Algorithms"*, *24th Annual European Symposium on Algorithms (ESA 2016)*, *LIPIcs* **57**, pp. 68:1–68:17, 2016, DOI `10.4230/LIPIcs.ESA.2016.68` (`arXiv:1610.09058`; later paywalled *Algorithmica* 2018 journal version DOI `10.1007/s00453-017-0345-x` not inspected — see Section 4).
- **Verbatim open problem (Section 7, *Closing Remarks*, ESA 2016 VoR PDF p. 68:16; also matching `arXiv:1610.09058`):**
  > "In addition, it would be of broad interest to determine the worst-case loss to optimality incurred by assuming single-permutation schedules for $CC|v\equiv 1|\sum w_j C_j$. The simple example above shows that an optimal single-$\sigma$ schedule can have objective 1.2 times the globally optimal objective. Meanwhile, Theorem 14 shows that there always exists a single-$\sigma$ schedule with objective no more than 3 times the globally optimal objective. Thus, we know that the worst-case performance ratio is in the interval $[1.2,3]$, but we do not know its precise value."
- **Answer:** **Exact supremum $= 2$** (never attained by any finite instance). More precisely:
  1. For every instance $I$ with maximum cluster size $m_{\max} := \max_{i \in M} m_i \ge 1$, there exists a permutation $\sigma^*$ such that `List-LPT(`$\sigma^*$`)` achieves objective at most $\bigl(2 - \frac{1}{m_{\max}}\bigr)\,\mathrm{OPT}(I)$ (even relative to globally optimal schedules that allow distinct permutations per cluster, arbitrary idle time, and preemption).
  2. For every fixed $M \ge 1$ and every $k \ge 2$, there exists a unit-weight ($w_j \equiv 1$) instance $I_{k, M}$ with $k$ jobs and $k(k - 1)$ clusters of $M$ identical unit-speed machines whose exact ratio is $2 - \frac{1}{k} - \frac{1}{M} + \frac{1}{kM}$. Thus for every fixed $M \ge 1$, the supremum ratio over instances with $m_{\max} = M$ is exactly $2 - \frac{1}{M}$ (recovering $1$ for concurrent open shop when $M = 1$), and over all instances the supremum is exactly $2$.

---

## 1. Model Scope and Definitions

Following Sections 1.1 and 3 of Murray, Chao, and Khuller (2016):
- An instance $I$ of $CC \mid v \equiv 1 \mid \sum w_j C_j$ consists of a finite set of jobs $N = \{1, \dots, n\}$, a finite set of clusters $M$, cluster sizes $m_i \ge 1$ (identical unit-speed machines, $v_{\ell i} \equiv 1$, aggregate speed $\mu_i = m_i$, average speed $\bar{v}_i = \mu_i / m_i = 1$), zero release dates $r_{ji} \equiv 0$, nonnegative job weights $w_j \ge 0$, and for each pair $(j, i) \in N \times M$ a finite (possibly empty) multiset $T_{ji}$ of tasks with processing times $p_{jit} \ge 0$. Write $p_{ji} := \sum_{t \in T_{ji}} p_{jit}$ for the total processing demand of subjob $(j, i)$, and (when $T_{ji} \neq \emptyset$) write $p_{ji1} := \max_{t \in T_{ji}} p_{jit}$ for its longest task.
- In any feasible schedule, each individual task runs on unit-speed machine(s) without executing simultaneously on two distinct machines (standard scheduling semantics; empty subjobs finish at time $0$). A job's completion time is $C_j := \max_{i \in M} C_{ji}$ (with $C_{ji} := 0$ when $T_{ji} = \emptyset$), and the objective is $\sum_{j \in N} w_j C_j$. Write $\mathrm{OPT}(I)$ for the globally optimal objective (allowing different schedules/permutations per cluster, arbitrary idle time, and preemption).
- **Single-$\sigma$ schedules (`List-LPT($\sigma$)`):** Given a permutation $\sigma : \{1, \dots, n\} \to N$, `List-LPT($\sigma$)` schedules each cluster $i \in M$ independently by listing the tasks of $\sigma(1), \dots, \sigma(n)$ in job order (breaking order within each subjob by longest processing time first) and placing each task on whichever machine allows it to complete earliest without moving previously placed tasks. Write $C^\sigma_{ji}$ and $C^\sigma_j := \max_{i \in M} C^\sigma_{ji}$ for the resulting completion times. *(Note that this matches the single-$\sigma$ vs. multi-$\sigma$ example in Section 7 of Murray, Chao, and Khuller (2016) — **Figure 4**, ESA 2016 VoR PDF p. 68:16, with $J_1 = ([1], [1])$, $J_2 = ([1], [2])$, $J_3 = ([2], [1])$ on two $2$-machine clusters: multi-$\sigma$ achieves $1 + 2 + 2 = 5$, whereas every one of the $6$ permutations under `List-LPT` yields objective $6$, ratio $6/5 = 1.2$. On cluster $2$, `List-LPT`$(J_1, J_2, J_3)$ already places $J_2$ during $[0, 2]$ on machine $2$ (yielding cluster-$2$ completion times $(1, 2, 2)$); the bottleneck is cluster $1$, where `List-LPT` places $J_1, J_2$ on $[0, 1]$ and delays $J_3$ to $[1, 3]$. Attaining objective $5$ while keeping non-decreasing completion times $(1, 2, 2)$ along $\sigma = (J_1, J_2, J_3)$ would require a non-LPT gap-inserting schedule on cluster $1$ that places $J_2$ on machine $1$ during $[1, 2]$ behind $J_1$ and leaves machine $2$ free for $J_3$ during $[0, 2]$.)*

---

## 2. Upper Bound: $\min_\sigma \sum_{j \in N} w_j C^\sigma_j \le \bigl(2 - \frac{1}{m_{\max}}\bigr)\,\mathrm{OPT}(I)$

**Why Theorem 14 lost an additive $+1$.** In Section 5.2 (Lemma 13 and Theorem 14) of Murray, Chao, and Khuller (2016), the algorithm `CC-TSPT` runs `List-LPT` with the permutation $\sigma = \mathrm{MUSSQ}(I')$ computed on the transformed concurrent open shop instance $I' = \mathrm{TSPT}(I)$, which incurs a factor-$2$ bound $\sum_j w_j C^{PD, I'}_j \le 2\,\mathrm{OPT}(I)$ on top of the additive $1 \cdot \mathrm{OPT}(I)$ term. Choosing $\sigma^*$ directly from an optimal schedule $\mathcal{S}^*$ eliminates that extra factor of $1$.

**Theorem 1.** *Let $I$ be any instance of $CC \mid v \equiv 1 \mid \sum w_j C_j$ with $m_{\max} := \max_{i \in M} m_i \ge 1$. There exists a permutation $\sigma^*$ of $N$ such that*
$$\sum_{j \in N} w_j C^{\sigma^*}_j \;\le\; \left(2 - \frac{1}{m_{\max}}\right)\,\mathrm{OPT}(I),$$
*where $\mathrm{OPT}(I)$ is the globally optimal objective (even allowing preemption, idle time, and distinct permutations per cluster). This bound holds independently of tie-breaking in both $\sigma^*$ and `List-LPT`.*

*Proof.* Let $\mathcal{S}^*$ be a globally optimal schedule for $I$ with job completion times $C^*_j$ and objective $\mathrm{OPT}(I) = \sum_{j \in N} w_j C^*_j$. (If $N = \emptyset$ or $M = \emptyset$, both sides equal $0$.) Choose any permutation $\sigma^*$ ordering the jobs by non-decreasing optimal completion time:
$$C^*_{\sigma^*(1)} \le C^*_{\sigma^*(2)} \le \cdots \le C^*_{\sigma^*(n)}.$$
Fix any $j \in \{1, \dots, n\}$ and any cluster $i \in M$.

- **Degenerate case ($T_{\sigma^*(j), i} = \emptyset$ or $p_{\sigma^*(j), i} = 0$):** All tasks of subjob $(\sigma^*(j), i)$ have processing time $0$ (or there are none), so $C^{\sigma^*}_{\sigma^*(j), i} = 0 \le \bigl(2 - \frac{1}{m_{\max}}\bigr) C^*_{\sigma^*(j)}$ trivially. (In particular, if $C^*_{\sigma^*(j)} = 0$, then every task in $T_{\sigma^*(j), i}$ must have $p_{\sigma^*(j), i, t} = 0$, so $C^{\sigma^*}_{\sigma^*(j), i} = 0$ as well — handling $\mathrm{OPT}(I) = 0$ and zero-length tasks cleanly. Even under an alternative append-to-least-loaded-machine convention, a $0$-length subjob finishes at $\min_\ell D_\ell \le \frac{1}{m_i}\sum_{a=1}^{j-1} p_{\sigma^*(a), i} \le C^*_{\sigma^*(j)} \le \bigl(2 - \frac{1}{m_{\max}}\bigr) C^*_{\sigma^*(j)}$.)

- **General case ($T_{\sigma^*(j), i} \neq \emptyset$ and $p_{\sigma^*(j), i} > 0$):** Apply Lemma 7 (Section 3) of Murray, Chao, and Khuller (2016) to cluster $i$ with $r_{ai} \equiv 0$, $v_{\ell i} \equiv 1$, $\mu_i = m_i$, and $\bar{v}_i = 1$:
  $$C^{\sigma^*}_{\sigma^*(j), i} \;\le\; p_{\sigma^*(j), i, 1} + \frac{1}{m_i}\left(\sum_{a=1}^{j} p_{\sigma^*(a), i} - p_{\sigma^*(j), i, 1}\right) \;=\; \left(1 - \frac{1}{m_i}\right) p_{\sigma^*(j), i, 1} + \frac{1}{m_i}\sum_{a=1}^{j} p_{\sigma^*(a), i}.$$
  *(Self-contained justification: if $t^* \in T_{\sigma^*(j), i}$ is a task of $(\sigma^*(j), i)$ finishing last at start time $s$, gap-free earliest-completion placement implies all $m_i$ unit-speed machines are continuously busy on $[0, s)$ with tasks from $\bigcup_{a=1}^{j} T_{\sigma^*(a), i} \setminus \{t^*\}$, giving $m_i s \le \sum_{a=1}^j p_{\sigma^*(a), i} - p_{\sigma^*(j), i, t^*}$, hence $s + p_{\sigma^*(j), i, t^*} \le (1 - 1/m_i) p_{\sigma^*(j), i, t^*} + \frac{1}{m_i}\sum_{a=1}^j p_{\sigma^*(a), i}$; bounding $p_{\sigma^*(j), i, t^*} \le p_{\sigma^*(j), i, 1}$ yields the inequality.)*

  Now bound both terms using feasibility of $\mathcal{S}^*$ (noting that $1 - \frac{1}{m_i} \ge 0$):
  1. **Single-task bound:** The longest task of subjob $(\sigma^*(j), i)$ executes for $p_{\sigma^*(j), i, 1}$ time units on unit-speed machine(s) without running concurrently on two machines, and finishes by $C^*_{\sigma^*(j)}$. Hence $p_{\sigma^*(j), i, 1} \le C^*_{\sigma^*(j)}$.
  2. **Volume bound:** Every job $\sigma^*(a)$ with $1 \le a \le j$ satisfies $C^*_{\sigma^*(a)} \le C^*_{\sigma^*(j)}$, so all tasks in $\bigcup_{a=1}^{j} T_{\sigma^*(a), i}$ complete within $[0, C^*_{\sigma^*(j)}]$ across the $m_i$ unit-speed machines of cluster $i$. Hence $\sum_{a=1}^{j} p_{\sigma^*(a), i} \le m_i C^*_{\sigma^*(j)}$, i.e., $\frac{1}{m_i}\sum_{a=1}^{j} p_{\sigma^*(a), i} \le C^*_{\sigma^*(j)}$.

  Substituting (1) and (2) gives
  $$C^{\sigma^*}_{\sigma^*(j), i} \;\le\; \left(1 - \frac{1}{m_i}\right) C^*_{\sigma^*(j)} + C^*_{\sigma^*(j)} \;=\; \left(2 - \frac{1}{m_i}\right) C^*_{\sigma^*(j)} \;\le\; \left(2 - \frac{1}{m_{\max}}\right) C^*_{\sigma^*(j)}.$$

Since this holds for every cluster $i \in M$, taking $\max_{i \in M}$ yields $C^{\sigma^*}_{\sigma^*(j)} \le \bigl(2 - \frac{1}{m_{\max}}\bigr) C^*_{\sigma^*(j)}$ for every $j \in \{1, \dots, n\}$. Multiplying by $w_{\sigma^*(j)} \ge 0$ and summing over $j$ gives
$$\min_\sigma \sum_{j \in N} w_j C^\sigma_j \;\le\; \sum_{j \in N} w_j C^{\sigma^*}_j \;\le\; \left(2 - \frac{1}{m_{\max}}\right) \sum_{j \in N} w_j C^*_j \;=\; \left(2 - \frac{1}{m_{\max}}\right)\,\mathrm{OPT}(I).$$
In particular, for every instance with $\mathrm{OPT}(I) > 0$, the ratio is strictly less than $2$, so the supremum $2$ is never attained by any finite instance. $\square$

---

## 3. Tight Lower Bound Family $I_{k, M}$

**Theorem 2.** *For every integer $k \ge 2$ and every integer $M \ge 1$, there exists a unit-weight ($w_j \equiv 1$) instance $I_{k, M}$ of $CC \mid v \equiv 1 \mid \sum w_j C_j$ with $k$ jobs and $k(k - 1)$ clusters, each having $m_i = M$ identical unit-speed machines, such that (under any tie-breaking rule in `List-LPT`):*
$$\mathrm{OPT}(I_{k, M}) = kM, \qquad \min_\sigma \sum_{j=1}^k C^\sigma_j = M + (k - 1)(2M - 1),$$
*and therefore*
$$\frac{\min_\sigma \sum_{j=1}^k C^\sigma_j}{\mathrm{OPT}(I_{k, M})} \;=\; 2 - \frac{1}{k} - \frac{1}{M} + \frac{1}{kM}.$$

*Proof.* Define $I_{k, M}$ on jobs $N = \{1, \dots, k\}$ with $w_j := 1$ and $r_{ji} := 0$, and clusters $\{C_{u, v} : u, v \in N,\ u \neq v\}$, each with $M$ identical unit-speed machines. On cluster $C_{u, v}$:
- job $u$ has $M(M - 1)$ tasks of processing time $1$ (empty when $M = 1$);
- job $v$ has $1$ task of processing time $M$;
- every job $c \notin \{u, v\}$ has $T_{c, C_{u, v}} = \emptyset$.

1. **Exact optimal value $\mathrm{OPT}(I_{k, M}) = kM$:**
   Every job $v \in N$ has a task of size $M$ on cluster $C_{u, v}$ (for any $u \neq v$, which exists since $k \ge 2$), so $C^*_v \ge M$ in every feasible schedule and hence $\mathrm{OPT}(I_{k, M}) \ge kM$. Conversely, on every cluster $C_{u, v}$, place job $v$'s single size-$M$ task on machine $1$ during $[0, M]$, and (when $M \ge 2$) place $M$ of job $u$'s unit tasks on each of machines $2, \dots, M$ during $[0, M]$ (total $M(M - 1)$ unit tasks). Every job finishes at time $M$ on every cluster where it has tasks, so $\mathrm{OPT}(I_{k, M}) = kM$.

2. **Exact cost of every single-$\sigma$ `List-LPT` schedule:**
   Fix any permutation $\sigma$ of $N$ and let $i := \sigma(1)$. Fix any job $j \in N \setminus \{i\}$. Let us compute the exact completion time of every job on every cluster $C_{u, v}$ under `List-LPT($\sigma$)` (noting all tasks of any given subjob have equal size, so subjob tie-breaking is vacuous):
   - **Case 1: Clusters $C_{i, b}$ ($b \neq i$).** Since $i = \sigma(1)$ precedes $b$, `List-LPT` spreads job $i$'s $M(M - 1)$ unit tasks evenly across all $M$ machines, filling $[0, M - 1]$ on every machine (when $M = 1$, $i$ has no tasks and completes at $0 = M - 1$). Thus job $i$ completes at $M - 1$, and job $b$'s single size-$M$ task starts at $M - 1$ and completes at $2M - 1$.
   - **Case 2: Clusters $C_{b, i}$ ($b \neq i$).** Since $i = \sigma(1)$ precedes $b$, job $i$'s single size-$M$ task occupies machine $1$ during $[0, M]$, leaving machines $2, \dots, M$ idle throughout $[0, M]$ (when $M = 1$, $b$ has no tasks and completes at $0$). When $M \ge 2$, `List-LPT` greedily assigns job $b$'s $M(M - 1)$ unit tasks across the $M - 1$ idle machines $2, \dots, M$ (placing $M$ tasks on each, since every machine $2, \dots, M$ reaches load $M$ before machine $1$ becomes free at $M$!). Thus job $i$ completes at $M$ and job $b$ completes at **exactly $M$** (when $M \ge 2$; $0$ when $M = 1$).
   - **Case 3: Clusters $C_{a, b}$ ($a, b \in N \setminus \{i\}$, $a \neq b$).**
     - If $a$ precedes $b$ in $\sigma$: as in Case 1, job $a$ completes at $M - 1$ and job $b$ completes at $2M - 1$.
     - If $b$ precedes $a$ in $\sigma$: as in Case 2, job $b$ completes at $M$ and job $a$ completes at exactly $M$ (when $M \ge 2$; $0$ when $M = 1$).

   Taking the maximum across all clusters for each job:
   - For $i = \sigma(1)$: $C^\sigma_i = \max(M - 1, M) = M$ (since $k \ge 2$, at least one cluster $C_{b, i}$ exists).
   - For every $j \in N \setminus \{i\}$: $C^\sigma_j = \max(2M - 1, M, M - 1) = 2M - 1$ (attained on $C_{i, j}$, and since $M \ge 1$ we have $M \le 2M - 1$).

   Summing over all $k$ jobs gives $\sum_{j=1}^k C^\sigma_j = M + (k - 1)(2M - 1)$ for **every** permutation $\sigma$. Dividing by $\mathrm{OPT}(I_{k, M}) = kM$ yields
   $$\frac{\min_\sigma \sum_{j=1}^k C^\sigma_j}{\mathrm{OPT}(I_{k, M})} \;=\; \frac{M + (k - 1)(2M - 1)}{kM} \;=\; \frac{2kM - M - k + 1}{kM} \;=\; 2 - \frac{1}{k} - \frac{1}{M} + \frac{1}{kM}. \quad \square$$

**Corollary.** *For every fixed $M \ge 1$, letting $k \to \infty$ in Theorem 2 and combining with Theorem 1 gives*
$$\sup_{I : m_{\max}(I) = M} \frac{\min_\sigma \sum_{j \in N} w_j C^\sigma_j}{\mathrm{OPT}(I)} \;=\; 2 - \frac{1}{M}$$
*(with $\mathrm{OPT}(I) > 0$). In particular, for $M = 1$ this equals $1$ (recovering single-permutation optimality for concurrent open shop), and over all instances of $CC \mid v \equiv 1 \mid \sum w_j C_j$ the exact supremum worst-case ratio is $2$ (never attained).* $\square$

---

## 4. What Is Not Established

- **Published *Algorithmica* 2018 version of record (uninspected):** A later paywalled *Algorithmica* (2018) journal extension (`doi:10.1007/s00453-017-0345-x`) was not directly inspected; only the published ESA 2016 VoR PDF `LIPIcs.ESA.2016.68` and `arXiv:1610.09058` (both stating the $[1.2, 3]$ interval verbatim) were read directly.
- **Other open problems in Section 7:** The factor-$2$ purely combinatorial algorithm for constant-size tasks and the survey of implicit primal-dual modifications in the style of `CC-ATSPT` are not addressed here.
- **Formalization and external review:** This proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review.
- **Companion executable verification:** A standalone pure-integer verifier [verify.py](verify.py) (SHA-256 prefix `e4de678f`, `2800` AST nodes, `373` lines, `14726` B, `0` `//` ops, `RC=0`, `DET=True`) independently checks finite scheduling instances and exact rational ratio bounds; finite computational checks are separate from and do not replace the general proof above.

---

## References

- T. Gonzalez, O. Ibarra, and S. Sahni, *Bounds for LPT Schedules on Uniform Processors*, *SIAM Journal on Computing* **6**(1), pp. 155–166, 1977.
- M. Mastrolilli, M. Queyranne, A. S. Schulz, O. Svensson, and N. A. Uhan, *Minimizing the Sum of Weighted Completion Times in a Concurrent Open Shop*, *Operations Research Letters* **38**(5), pp. 390–395, 2010, DOI `10.1016/j.orl.2010.04.011`.
- R. Murray, M. Chao, and S. Khuller *(title-page byline, VoR PDF p. 68:1; copyright footer, running heads, DataCite metadata, and Algorithmica 2018 print R. Murray, S. Khuller, and M. Chao)*, *Scheduling Distributed Clusters of Parallel Machines: Primal-Dual and LP-based Approximation Algorithms*, *ESA 2016*, *LIPIcs* **57**, pp. 68:1–68:17, 2016, DOI `10.4230/LIPIcs.ESA.2016.68` (`arXiv:1610.09058`).
- C. Sriskandarajah and E. Wagneur, *Openshops with Jobs Overlap*, *European Journal of Operational Research* **71**, pp. 366–378, 1993.
