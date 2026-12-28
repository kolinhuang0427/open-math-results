# Proof: Deterministic IC $(4\kappa + 3)$-Competitive Mechanism $\Gamma_{\mathrm{bucket}}$ for Hybrid Online Scheduling (and Counterexamples to $\Gamma_1$)

This document proves a positive answer to the primary open problem in X. Chen, X. Hu, T.-Y. Liu, W. Ma, T. Qin, P. Tang, C. Wang, and B. Zheng, *Efficient Mechanism Design for Online Scheduling*, *Journal of Artificial Intelligence Research* **56** (2016), pp. 429–461 (`doi:10.1613/jair.5100`, §5, p. 454), via a new deterministic, dominant-strategy incentive-compatible (IC), individually rational (IR), $\kappa$-oblivious, polynomial-time, $(4\kappa + 3)$-competitive mechanism $\Gamma_{\mathrm{bucket}}$ for the hybrid resumable / non-resumable single-machine model. It also establishes two explicit counterexamples showing that Algorithm 2 ($\Gamma_1$, p. 442) fails IC both in the **pure-restart** model (refuting Theorem 3.1, p. 442, and Observation 3.3(1), p. 443) and in its mode-aware form in the **hybrid** model even at $\kappa = 1$.

---

## 1. Model (Chen et al., *JAIR* **56**, 2016, §1.1 & §5)

A single machine operates in continuous time $\mathbb{R}_{\ge 0}$ on a finite set of jobs $J$. Each job $j \in J$ belongs to a strategic agent with private type $\theta_j = (r_j, d_j, l_j, v_j, m_j)$, where:
- $r_j \ge 0$ is the release time, $d_j \ge r_j + l_j$ is the deadline,
- $l_j \in [l_{\min}, \kappa l_{\min}]$ is the processing length (for some $l_{\min} > 0$ and $\kappa \ge 1$),
- $v_j > 0$ is the value obtained upon completion, and
- $m_j \in \{\mathsf{nr}, \mathsf{r}\}$ is the execution mode (non-resumable or resumable).

Following §1.1 (pp. 430–431, including Footnote 3, p. 431), an agent may submit any valid report $\hat\theta_j = (\hat r_j, \hat d_j, \hat l_j, \hat v_j, \hat m_j)$ satisfying $\hat r_j \ge r_j$, $\hat d_j \le d_j$ (completed jobs are returned at $\hat d_j$), $\hat l_j \ge l_j$ (reporting $\hat l_j < l_j$ yields insufficient processing time to complete), $\hat v_j > 0$, and arbitrary $\hat m_j \in \{\mathsf{nr}, \mathsf{r}\}$. We distinguish *machine capability* (used in the offline benchmark $\mathrm{OPT}_{\mathrm{hybrid}}$) from *mechanism-controlled execution*:
- **Offline / checkpoint-preserving capability:** A non-resumable job ($m_j = \mathsf{nr}$) completes iff it receives $l_j$ **consecutive** units of processing within $[r_j, d_j]$; a resumable job ($m_j = \mathsf{r}$) *can* resume from a break point and thus may complete using $l_j$ **total** units of processing (measurable subset of Lebesgue measure $l_j$) within $[r_j, d_j]$ when the scheduler checkpoints its state.
- **Mechanism-controlled execution and output delivery:** The mechanism controls the machine, chooses whether preempted state is checkpointed or discarded/restarted from scratch (i.e., a job's *active*, non-discarded processing must reach $\hat l_j$ within $[\hat r_j, \hat d_j]$ for the mechanism to finish and deliver the job), and withholds completed jobs until $\hat d_j$ (Footnote 3, p. 431, explicitly addresses withholding *completed* jobs until $\hat d_j$; discarding incomplete work $< \hat l_j$ is a separate mechanism-controlled restart assumption, discussed in §8 Caveat 1).

An agent's utility is $u_j(\hat\theta_j, \hat\theta_{-j}; \theta_j) = v_j \cdot \mathbf{1}[j \text{ completes}] - p_j(\hat\theta)$. A direct mechanism is **dominant-strategy IC** if $u_j(\theta_j, \hat\theta_{-j}; \theta_j) \ge u_j(\hat\theta_j, \hat\theta_{-j}; \theta_j)$ for all $j$, $\theta_j$, valid $\hat\theta_j$, and $\hat\theta_{-j}$, and **IR** if $u_j(\theta_j, \hat\theta_{-j}; \theta_j) \ge 0$ always.

---

## 2. Mechanism $\Gamma_{\mathrm{bucket}}$

Mechanism $\Gamma_{\mathrm{bucket}}$ **ignores $\hat m_j$** and enforces **preemption-restart execution** on the machine for all jobs: whenever a running job is preempted before reaching $\hat l_j$ consecutive units of processing, its active progress resets to $0$, and a completed job is returned at $\hat d_j$. Consequently, a job $j$ (whether $m_j = \mathsf{r}$ or $m_j = \mathsf{nr}$) completes iff $\Gamma_{\mathrm{bucket}}$ completes it ($q_j(\hat\theta) = 1$). Note that $\Gamma_{\mathrm{bucket}}$ does **not** require knowledge of $\kappa$ or $l_{\min}$.

1. **Static density bucket:** Assign each job $j \in J$ the constant integer
   $$b(j) := \bigl\lfloor \log_2(\hat v_j / \hat l_j) \bigr\rfloor \in \mathbb{Z},$$
   characterized by $\hat l_j \cdot 2^{b(j)} \le \hat v_j < \hat l_j \cdot 2^{b(j)+1}$.
2. **Strict static total order $\prec$:** Write $k \prec j$ iff:
   - $b(k) > b(j)$, or
   - $b(k) = b(j)$ and $\hat r_k < \hat r_j$, or
   - $b(k) = b(j)$, $\hat r_k = \hat r_j$, and $k < j$ under a fixed report-independent agent-ID ordering.
3. **Allocation rule:** At every $t \ge 0$, let $e_j(t) := t - \inf\{s \in [0, t] : x(t') = j \text{ for all } t' \in [s, t)\}$ (so $e_j(t) = 0$ unless $j$ ran continuously up to $t$), and define the feasible set
   $$J_F(t) := \{j \in J : \hat r_j \le t,\; j \text{ has not completed by } t,\; \hat d_j - t \ge \hat l_j - e_j(t)\}.$$
   If $J_F(t) \neq \emptyset$, execute $x(t) := \min_{\prec} J_F(t)$ (right-continuous schedule); otherwise leave the machine idle.
4. **Payment rule:** If $q_j(\hat\theta) = 1$, charge the critical-value payment
   $$p_j(\hat\theta) := \inf\bigl\{v' > 0 : q_j((\hat r_j, \hat d_j, \hat l_j, v', \hat m_j), \hat\theta_{-j}) = 1\bigr\};$$
   if $q_j(\hat\theta) = 0$, charge $p_j(\hat\theta) := 0$.

**Well-definedness & runtime.** Once a job $g$ starts at $t_0$ (with $\hat d_g - t_0 \ge \hat l_g$), it remains feasible until either completing at $t_0 + \hat l_g \le \hat d_g$ or being preempted by a newly released job $h \prec g$ at $\hat r_h$. Hence the schedule is piecewise constant with at most $2|J|$ events (releases and completions), and a single event-driven simulation runs in $O(|J| \log |J|)$ time using a priority queue keyed by $\prec$. Moreover, the relative order of $j$ against $J \setminus \{j\}$ changes only as $b(j)$ crosses $\{b(k), b(k) + 1 : k \in J \setminus \{j\}\}$ (at most $2|J|$ sorted thresholds). Using bucket monotonicity (Claims 1–2 below), binary search over these thresholds computes each critical-value payment in $O(|J| \log^2 |J|)$ time, so allocation and all critical-value payments run deterministically in **$O(|J|^2 \log^2 |J|)$** time (and a naive linear threshold scan runs in $O(|J|^3 \log |J|)$ time).

---

## 3. Theorem 1: Determinism, IC, and IR in the Hybrid Model

**Theorem 1.** *$\Gamma_{\mathrm{bucket}}$ is deterministic, dominant-strategy IC, and IR in the hybrid model simultaneously across all five coordinates $(r_j, d_j, l_j, v_j, m_j)$.*

*Proof.* Fix an agent $j \in J$ with true type $\theta_j = (r_j, d_j, l_j, v_j, m_j)$, arbitrary reports $\hat\theta_{-j}$ of the remaining agents, and any valid report $\hat\theta_j = (\hat r_j, \hat d_j, \hat l_j, \hat v_j, \hat m_j)$ with $\hat r_j \ge r_j$, $\hat d_j \le d_j$, $\hat l_j \ge l_j$, $\hat v_j > 0$, and $\hat m_j \in \{\mathsf{nr}, \mathsf{r}\}$.

For any subset $H \subseteq J \setminus \{j\}$, let $U(H) \subseteq \mathbb{R}_{\ge 0}$ denote the union of half-open intervals during which $\Gamma_{\mathrm{bucket}}$ executes some job in $H$ when run on $H$ alone.

**Claim 1 (Prefix monotonicity).** *If $H_1 \subseteq H_2 \subseteq J \setminus \{j\}$ are downward-closed prefixes of $(J \setminus \{j\}, \prec)$ (every job in $H_2 \setminus H_1$ succeeds every job in $H_1$ under $\prec$), then $U(H_1) \subseteq U(H_2)$.*

*Proof of Claim 1.* Because $\prec$ depends only on static reports $(b, \hat r, \mathrm{ID})$ and never on elapsed time $e_k(t)$, no job in $H_2 \setminus H_1$ ever preempts or delays any job in $H_1$. By induction over event times, every job in $H_1$ executes on the exact same intervals in the run on $H_2$ as in the run on $H_1$, so $U(H_1) \subseteq U(H_2)$. $\square$

**Claim 2 (Gap characterization).** *For any $(r', d', l')$ with $d' - r' \ge l' > 0$ and any bucket $b \in \mathbb{Z}$, let $H(r', b) := \{k \in J \setminus \{j\} : k \prec_{(r', b)} j\}$ (where $j$ is given bucket $b$ and release time $r'$). Then $\Gamma_{\mathrm{bucket}}$ completes $j$ on $((r', d', l', v', \hat m_j), \hat\theta_{-j})$ (for any $v'$ with $\lfloor \log_2(v'/l') \rfloor = b$) iff $[r', d') \setminus U(H(r', b))$ contains a half-open interval $[a, c)$ of length $c - a \ge l'$.*

*Proof of Claim 2.* Every job in $(J \setminus \{j\}) \setminus H(r', b)$ strictly follows $j$ under $\prec_{(r', b)}$, so neither $H(r', b)$ nor $j$ is ever preempted or delayed by it; thus $H(r', b)$ executes identically to its standalone run, occupying exactly $U(H(r', b))$.
- ($\Rightarrow$) If $j$ completes at time $t_c \le d'$, then $j$ runs uninterruptedly on $[t_c - l', t_c) \subseteq [r', d')$, during which no job of $H(r', b)$ runs; hence $[t_c - l', t_c) \subseteq [r', d') \setminus U(H(r', b))$.
- ($\Leftarrow$) Suppose $[a, c) \subseteq [r', d') \setminus U(H(r', b))$ with $c - a \ge l'$. If $j$ has already completed before $a$, we are done. Otherwise, let $t_c := a + l' - e_j(a)$ (note $0 \le e_j(a) < l'$, so $a < t_c \le a + l' \le d'$). For every $t \in [a, t_c) \subseteq [a, c)$, no job in $H(r', b)$ executes, $j$ satisfies $r' \le t$ and $d' - t \ge (a + l') - t = l' - (t - a) \ge l' - (e_j(a) + t - a) = l' - e_j(t)$ (so $j \in J_F(t)$), and $j$ precedes every remaining job outside $H(r', b) \cup \{j\}$. Hence $j$ runs uninterruptedly on $[a, t_c)$ and completes at $t_c \le a + l' \le d'$. $\square$

For any $(r', d', l')$ with $d' - r' \ge l' > 0$, define $b^*(r', d', l') := \inf\{b \in \mathbb{Z} : j \text{ completes at bucket } b\} \in \{-\infty\} \cup \mathbb{Z} \cup \{+\infty\}$ (for a degenerate report with $d' - r' < l'$, $j$ is never feasible, so $q_j = 0$, $p_j = 0$, and we set $b^*(r', d', l') := +\infty$). Notice that if $b_1 < b_2$, then $H(r', b_2) \subseteq H(r', b_1)$ are both prefixes of $(J \setminus \{j\}, \prec)$, so $U(H(r', b_2)) \subseteq U(H(r', b_1))$ by Claim 1, and therefore by Claim 2 the set of winning buckets is upward-closed. Since $J \setminus \{j\}$ is finite, the critical-value payment (with convention $2^{-\infty} := 0$) equals
$$p_j(r', d', l') = l' \cdot 2^{b^*(r', d', l')}$$
whenever $b^*(r', d', l') < +\infty$, and $j$ completes at bid $v'$ iff $\lfloor \log_2(v'/l') \rfloor \ge b^*(r', d', l')$.

Now compare true $(r_j, d_j, l_j)$ with valid misreport $(\hat r_j, \hat d_j, \hat l_j)$. If $\hat d_j - \hat r_j < \hat l_j$, then $b^*(\hat r_j, \hat d_j, \hat l_j) = +\infty$ and losing gives utility $0 \le u_j^{\mathrm{true}}$ (since IR below guarantees $u_j^{\mathrm{true}} \ge 0$). Otherwise $\hat d_j - \hat r_j \ge \hat l_j$ (and $d_j - r_j \ge l_j$), so Claim 2 applies to both. Because $\hat r_j \ge r_j$, for every $b \in \mathbb{Z}$ both $H(r_j, b)$ and $H(\hat r_j, b)$ are prefixes of $(J \setminus \{j\}, \prec)$ satisfying $H(r_j, b) \subseteq H(\hat r_j, b)$ (if $k \prec_{(r_j, b)} j$, then either $b(k) > b$, or $b(k) = b$ and $\hat r_k < r_j \le \hat r_j$, or $b(k) = b$ and $\hat r_k = r_j$ with $k < j$, which yields either $\hat r_k < \hat r_j$ if $\hat r_j > r_j$ or the same tie-break if $\hat r_j = r_j$). By Claim 1, $U(H(r_j, b)) \subseteq U(H(\hat r_j, b))$. Together with $[\hat r_j, \hat d_j) \subseteq [r_j, d_j)$ and $\hat l_j \ge l_j$, any gap of length $\ge \hat l_j$ in $[\hat r_j, \hat d_j) \setminus U(H(\hat r_j, b))$ is contained in $[r_j, d_j) \setminus U(H(r_j, b))$ and has length $\ge l_j$. By Claim 2, every bucket winning for $(\hat r_j, \hat d_j, \hat l_j)$ also wins for $(r_j, d_j, l_j)$, so $b^*(r_j, d_j, l_j) \le b^*(\hat r_j, \hat d_j, \hat l_j)$. Therefore, whenever $b^*(\hat r_j, \hat d_j, \hat l_j) < +\infty$,
$$p_j^{\mathrm{true}} = l_j \cdot 2^{b^*(r_j, d_j, l_j)} \le \hat l_j \cdot 2^{b^*(\hat r_j, \hat d_j, \hat l_j)} = p_j^{\mathrm{false}}.$$

Since $\hat m_j$ is ignored and restart execution ensures $j$ completes iff $q_j = 1$, letting $b_j := \lfloor \log_2(v_j / l_j) \rfloor$:
- If truthful reporting wins ($b_j \ge b^*(r_j, d_j, l_j)$), then $p_j^{\mathrm{true}} = l_j 2^{b^*(r_j, d_j, l_j)} \le l_j 2^{b_j} \le v_j$, giving $u_j^{\mathrm{true}} = v_j - p_j^{\mathrm{true}} \ge 0$ (IR). Under any misreport, losing gives $0 \le u_j^{\mathrm{true}}$, and winning gives $v_j - p_j^{\mathrm{false}} \le v_j - p_j^{\mathrm{true}} = u_j^{\mathrm{true}}$.
- If truthful reporting loses ($b_j < b^*(r_j, d_j, l_j)$), then $u_j^{\mathrm{true}} = 0$ and $b^*(r_j, d_j, l_j) \ge b_j + 1$, so $v_j < l_j 2^{b_j + 1} \le l_j 2^{b^*(r_j, d_j, l_j)} = p_j^{\mathrm{true}}$. Under any misreport, losing gives $0 = u_j^{\mathrm{true}}$, and winning gives $v_j - p_j^{\mathrm{false}} \le v_j - p_j^{\mathrm{true}} < 0 = u_j^{\mathrm{true}}$.

Hence $\Gamma_{\mathrm{bucket}}$ is dominant-strategy IC and IR. $\square$

---

## 4. Theorem 2: $(4\kappa + 3)$-Competitiveness in the Hybrid Model

**Theorem 2.** *Under truthful reporting (Theorem 1), for every finite hybrid job set $J$ with processing lengths $l_j \in [l_{\min}, \kappa l_{\min}]$ (for any $l_{\min} > 0, \kappa \ge 1$),*
$$W(\mathrm{OPT}_{\mathrm{hybrid}}, J) \le (4\kappa + 3) \cdot W(\Gamma_{\mathrm{bucket}}, J),$$
*where $\mathrm{OPT}_{\mathrm{hybrid}}$ is any feasible offline schedule (which may preempt and resume resumable jobs across arbitrary measurable subsets of $[r_j, d_j]$ of total measure $l_j$, while running non-resumable jobs consecutively).*

*Proof.* If $J = \emptyset$, both sides equal $0$. Otherwise, let $(1, 2, \dots, F)$ be the jobs completed by $\Gamma_{\mathrm{bucket}}$ in increasing order of completion time $0 < t_1 < t_2 < \dots < t_F$ (setting $t_0 := 0$). Note $F \ge 1$ because the $\prec$-minimum job runs uninterruptedly to completion, and in fact no job can remain feasible at or after $t_F$ (otherwise the earliest feasible instant $\ge t_F$ would start a non-empty busy interval that, since $J$ is finite and each preemption strictly raises the job in $\prec$, must terminate in another completion after $t_F$). Partition $[0, t_F)$ into half-open intervals $I_f := [t_{f-1}, t_f)$ for $f = 1, \dots, F$.

**Claim 3 (Strict bucket monotonicity in $I_f$).** *For each $f \in \{1, \dots, F\}$, the set of busy instants in $I_f$ is a single suffix $[t_b, t_f)$ partitioned into uninterrupted runs of distinct jobs $g_1, g_2, \dots, g_s, f$ ($s \ge 0$) on $[t_0', t_1'), [t_1', t_2'), \dots, [t_{s-1}', t_s'), [t_s', t_f)$ (with $t_0' = t_b$) such that:*
1. $b(g_1) < b(g_2) < \dots < b(g_s) < b(f)$ *(strictly increasing buckets)*;
2. $t_i' - t_{i-1}' < l_{g_i} \le \kappa l_{\min}$ *for every $1 \le i \le s$, and $t_f - t_s' = l_f$.*

*Proof of Claim 3.* Once any job $g$ begins executing at $t_b \in I_f$ (with $d_g - t_b \ge l_g$), it stays feasible until either completing (impossible strictly before $t_f$ by definition of $I_f$) or being preempted at some $t_i' > t_b$ by a newly arriving job $h \prec g$ with $r_h = t_i'$. Thus no idle instant occurs in $[t_b, t_f)$, and each preempted run satisfies $t_i' - t_{i-1}' < l_{g_i} \le \kappa l_{\min}$. Moreover, because $g$ was already running at $t_i'^-$, we have $r_g < t_i' = r_h$. If $b(h) = b(g)$, then $r_g < r_h$ would force $g \prec h$, contradicting that $h$ preempts $g$; hence $b(h) > b(g)$ strictly (which also ensures the jobs $g_1, \dots, g_s, f$ are pairwise distinct). Finally, $f$ completes at $t_f$ under restart execution, so its final uninterrupted run has length $t_f - t_s' = l_f$. $\square$

**Charging scheme.** For every job $j$ completed by $\mathrm{OPT}_{\mathrm{hybrid}}$, define its value density $\rho_j := v_j / l_j$ (so $\rho_j < 2 \cdot 2^{b(j)}$), its latest start time $t_j^* := d_j - l_j \ge r_j$, and the measurable set $E_j \subseteq [r_j, d_j]$ of times during which $\mathrm{OPT}_{\mathrm{hybrid}}$ executes $j$ (with Lebesgue measure $|E_j| = l_j$, pairwise disjoint across jobs $j$).

- **Self-charge:** If $j \in \{1, \dots, F\}$ (also completed by $\Gamma_{\mathrm{bucket}}$), charge $v_j$ directly to $j$.
- **Uncompleted job ($j \notin \{1, \dots, F\}$):** Charge each instant $t \in E_j$ with density $\rho_j\,dt$ as follows:
  - **Case A ($t \le t_j^*$):** Since $r_j \le t \le d_j - l_j$ and $j$ never completes under $\Gamma_{\mathrm{bucket}}$, we have $j \in J_F(t)$. Thus $\Gamma_{\mathrm{bucket}}$ is busy at $t$, so $t \in I_f$ for a unique $f \in \{1, \dots, F\}$, executing $x(t)$ with $x(t) \preceq j$ (allowing $x(t) = j$ when $j$ itself is running as a preempted run $g_i$ in $I_f$), hence $b(j) \le b(x(t))$ and $\rho_j < 2 \cdot 2^{b(x(t))}$. Charge $\rho_j\,dt$ to $f$ at time $t$.
  - **Case B ($t > t_j^*$):** Since $r_j \le t_j^* = d_j - l_j$ and $j$ never completes under $\Gamma_{\mathrm{bucket}}$, we have $j \in J_F(t_j^*)$. Thus $\Gamma_{\mathrm{bucket}}$ is busy at $t_j^*$, so $t_j^* \in I_f$ for a unique $f \in \{1, \dots, F\}$, with $b(j) \le b(x(t_j^*)) \le b(f)$ (by Claim 3). Charge $\rho_j\,dt$ to $f$, splitting into two subcases:
    - **Subcase B1 ($t < t_f$):** Since $t_{f-1} \le t_j^* < t < t_f$ and the busy set of $I_f$ is a suffix $[t_b, t_f)$, $\Gamma_{\mathrm{bucket}}$ is busy at $t$ as well, and Claim 3 yields $b(x(t_j^*)) \le b(x(t))$, so $\rho_j < 2 \cdot 2^{b(x(t))}$. Associate this charge with instant $t \in [t_b, t_f)$.
    - **Subcase B2 ($t \ge t_f$):** Since $t \le d_j = t_j^* + l_j$ and $t_j^* < t_f$ while $l_j \le \kappa l_{\min}$, we have $t \in [t_f, t_f + \kappa l_{\min})$ and $\rho_j < 2 \cdot 2^{b(f)}$. Associate this charge with instant $t \in [t_f, t_f + \kappa l_{\min})$.

Every job $j$ completed by $\mathrm{OPT}_{\mathrm{hybrid}}$ has its entire value $\int_{E_j} \rho_j\,dt = v_j$ charged to $\{1, \dots, F\}$. Now fix any $f \in \{1, \dots, F\}$, and observe $v_f \ge l_f \cdot 2^{b(f)} \ge l_{\min} \cdot 2^{b(f)}$. Because the execution sets $E_j$ are pairwise disjoint, each instant $t$ receives at most one charge from Case A + Subcase B1, and at most one charge from Subcase B2:
1. **Self-charge:** at most $v_f$.
2. **Case A + Subcase B1:** integrated over the busy suffix $[t_b, t_f)$ of $I_f$, using Claim 3 ($b(g_i) \le b(f) - (s + 1 - i)$):
   $$\int_{t_b}^{t_f} 2 \cdot 2^{b(x(t))}\,dt \le 2 l_f 2^{b(f)} + \sum_{i=1}^{s} 2 \kappa l_{\min} 2^{b(g_i)} \le 2 v_f + 2 \kappa l_{\min} \sum_{m=1}^{\infty} 2^{b(f) - m} = 2 v_f + 2 \kappa l_{\min} 2^{b(f)} \le (2 + 2\kappa) v_f.$$
3. **Subcase B2:** integrated over $[t_f, t_f + \kappa l_{\min})$:
   $$\int_{t_f}^{t_f + \kappa l_{\min}} 2 \cdot 2^{b(f)}\,dt = 2 \kappa l_{\min} 2^{b(f)} \le 2\kappa v_f.$$

Summing yields total charge to $f$ at most $(1 + 2 + 2\kappa + 2\kappa) v_f = (4\kappa + 3) v_f$. Summing over $f = 1, \dots, F$ gives $W(\mathrm{OPT}_{\mathrm{hybrid}}, J) \le (4\kappa + 3) W(\Gamma_{\mathrm{bucket}}, J)$. $\square$

*(Remark: Generalizing the bucket base from $2$ to any $\alpha > 1$ yields $1 + \alpha + (\alpha + \frac{\alpha}{\alpha - 1})\kappa$, whose $\kappa$-coefficient is uniquely minimized at $\alpha = 2$, yielding $4\kappa + 3$.)*

---

## 5. Refutations of $\Gamma_1$ (Theorem 3 & Theorem 4)

These two finite counterexamples explain why $\Gamma_1$ (Algorithm 2, p. 442, priority $\hat v_j \beta^{\hat l_j - e_j(\hat\theta, t)}$, ties to smaller $\hat r_j$) cannot be repaired directly in the hybrid model — and expose a bug in Theorem 3.1 (p. 442) even in the pure-restart model.

**Theorem 3 (Refutation of Theorem 3.1 in the pure-restart model).** *At $\kappa = 3$ and $\beta = \kappa/(\kappa + 1) = 3/4$, pure-restart $\Gamma_1$ is NOT IC.*

*Proof.* Consider three non-resumable jobs ($l_{\min} = 1, \kappa = 3$, $d_j - r_j \ge l_j$ for all $j$):
$$j_0 = (0, 6, 3, 28),\qquad j_1 = (1, 5, 1, 20),\qquad j_2 = (2, 5, 1, 30).$$
*(Scores below are exact fractions over denominator $64$.)*
- **Truthful ($\hat r_0 = 0, \hat v_0 = 28$):**
  - $[0, 1)$: only $j_0$ is feasible; runs $j_0$ ($e_0: 0 \to 1$).
  - $[1, 2)$: $j_0$ has score $28 \cdot (3/4)^2 = 1008/64 > j_1$: $20 \cdot (3/4) = 960/64$; runs $j_0$ ($e_0: 1 \to 2$).
  - $[2, 3)$: $j_2$ has score $30 \cdot (3/4) = 1440/64 > j_0$: $28 \cdot (3/4) = 1344/64 > j_1$: $960/64$; runs and completes $j_2$. **Preemption resets $e_0$ to $0$.**
  - $[3, 4)$: $j_1$ has score $960/64 > j_0$: $28 \cdot (3/4)^3 = 756/64$; runs and completes $j_1$.
  - $[4, 6)$: $j_0$ is infeasible ($d_0 - 4 = 2 < 3$); machine idles.
  - Thus $j_0$ fails (utility $0$). Note that here $t^a = \inf\{t : e_0(t) + d_0 - t < l_0\} = 3$, so $P_1 = [t_1^p, t^a] = [2, 3]$ (with right-continuous $x(3) = j_1$), and $j_1 \in \mathcal{I} \cap \mathcal{J}$ violates both Lemma 3.2(1) (p. 443) and Observation 3.3(1) (p. 443) because $j_1$ was released at $r_1 = 1 < t_p = 2$.
- **Delayed arrival ($\hat r_0 = 1, \hat v_0 = 28$):** Schedule is `[-, j_1, j_2, j_0, j_0, j_0]`; $j_0$ runs on $[3, 6)$ and completes. Even with $\hat v_0 = 1$, $j_0$ still completes on $[3, 6)$ (critical-value payment $0$), raising $j_0$'s utility from $0$ to $28$.
- **Underreported value ($\hat r_0 = 0, \hat v_0 = 1$):** Schedule is `[j_0, j_1, j_2, j_0, j_0, j_0]`; $j_0$ completes, violating even value-monotonicity. $\square$

**Theorem 4 (Refutation of mode-aware $\Gamma_1$ in the hybrid model at $\kappa = 1$).** *With $\kappa = 1$ (all $l_j = 2$) and $\beta = 1/2$ (equivalent under normalization $l = 1$ to $\beta_{\mathrm{norm}} = 1/4$; the same instance also refutes Corollary 4.15's $\beta_{\mathrm{norm}} = 1/2$), mode-aware $\Gamma_1$ is NOT IC even without mode misreporting.*

*Proof.* Consider $j = (0, 6, 2, 100, \mathsf{nr})$, $q = (0, 6, 2, 90, \mathsf{r})$, $b = (1, 3, 2, 210, \mathsf{nr})$, $q_2 = (3, 5, 2, 105, \mathsf{nr})$:
- **Truthful ($\hat r_j = 0$):** $[0, 1)$ runs $j$ ($25 > 22.5$); $[1, 3)$ runs $b$ ($52.5 > 50 > 22.5$), resetting $e_j = 0$ and completing $b$; $[3, 5)$ runs $q_2$ ($26.25 > 25 > 22.5$), completing $q_2$; at $t = 5$, neither $j$ nor $q$ is feasible ($6 - 5 = 1 < 2$). Thus $j$ fails (utility $0$).
- **Delayed arrival ($\hat r_j = 3$):** $[0, 1)$ runs $q$ ($e_q = 1$); $[1, 3)$ runs $b$ ($52.5 > 45$), while resumable $q$ retains $e_q = 1$; $[3, 4)$ runs $q$ ($45 > 26.25 > 25$), completing $q$ at $t = 4$ and rendering $q_2$ infeasible ($5 - 4 = 1 < 2$); $[4, 6)$ completes $j$. Even with $\hat r_j = 3, \hat v_j = 1$, $j$ still completes on $[4, 6)$ (payment $0$), raising utility from $0$ to $100$. On this same instance, neither the all-$\mathsf{nr}$ nor the all-$\mathsf{r}$ variant exhibits this violation.
- **Check at Corollary 4.15's $\beta_{\mathrm{norm}} = 1/2$:** Rescaling $l = 1$ and $t \mapsto t/2$ gives unexecuted score $v \cdot (1/2) = v/2$ and half-executed score $v \cdot (1/2)^{1/2} = v / \sqrt{2}$. Comparing squares yields $210^2/4 = 11025 > 100^2/2 = 5000 > 90^2/2 = 4050 > 105^2/4 = 2756.25$ (and $100^2/4 = 2500 > 90^2/4 = 2025$), so the exact same schedule transitions occur under both truthful reporting ($j$ fails) and delayed $\hat r_j = 3/2, \hat v_j = 1$ ($q$ completes at $t = 2$, $j$ completes on $[2, 3)$ with payment $0$). $\square$

---

## 6. Relation to Prior Work

The nearest related mechanism in the literature is **Algorithm `AT`** of Y. Azar, I. Kalp-Shaltiel, B. Lucier, I. Menache, J. Naor, and J. Yaniv (*Truthful Online Scheduling with Commitments*, *EC 2015*, `arXiv:1507.00773`, pp. 7–10), which also partitions jobs into geometric value-density classes $\lfloor \log_\gamma(\rho_j) \rfloor$. However, `AT` operates in the **preemption-resume** model, requires **strict deadline slackness** ($s > 1$ for non-committed single-server `AT`, §3 Theorem 3.5, p. 9; $s > 4$ for the committed single-server reduction, §4, p. 10), and layers a simulator/EDF commitment wrapper to achieve a constant ratio under slackness. By contrast, $\Gamma_{\mathrm{bucket}}$ operates with **zero slackness** ($s = 1$, $d_j - r_j \ge l_j$), enforces **preemption-restart**, uses smaller-$\hat r_j$ tie-breaking with the strict-bucket-increase proof (Claim 3) to achieve a $\kappa$-oblivious $(4\kappa + 3)$ competitive ratio, and solves the **hybrid** resumable / non-resumable model.

Other classical benchmarks include Porter (*EC 2004*, resume model with bounded max value-density ratio $\rho$), Hajiaghayi, Kleinberg, Mahdian, and Parkes (*EC 2005*, unit-length $\kappa = 1$ only), Ting (*TCS* 2008, non-strategic restart), and Bar-Noy, Guha, Naor, and Schieber (*SICOMP* 2001, offline/LP/non-preemptive).

---

## 7. Exact Verification & AST Audit

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/chen-hu-liu-jair5100-hybrid-online-sched/verify.py
```

`verify.py` is strictly deterministic (no `random`), uses only exact Python integers, and enforces an internal AST self-audit rejecting all imports outside `['ast', 'sys']`, all floating-point/complex constants, and all division, floor-division, modulo, exponentiation, shift, and bitwise operators. It verifies:
- Corollary 4.15 rational identities, resume-vs.-restart divergence, and the naive 2x protection disguise failure;
- Theorem 3 (pure-restart $\Gamma_1$ IC refutation at $\kappa = 3, \beta = 3/4$, testing truthful, $\hat r_0 = 1$, $\hat v_0 = 1$, and $(\hat r_0, \hat v_0) = (1, 1)$);
- Theorem 4 (mode-aware $\Gamma_1$ hybrid IC refutation at $\kappa = 1, \beta = 1/2$, plus all-$\mathsf{nr}$ / all-$\mathsf{r}$ non-violation);
- Exact bucket invariant $l \cdot 2^b \le v < l \cdot 2^{b+1}$ across $400$ pairs $(v, l) \in [1..40] \times [1..10]$;
- Deterministic LCG suite of `1000` hybrid instances verifying IC, IR, critical-value payment monotonicity, strict bucket increase inside every $I_f$, preempted run duration $< l_g \le \kappa$, and the exact $(4\kappa + 3) v_f$ charge inequality across `2002` completion intervals.

Verbatim stdout (`exit 0`):
```text
AST_SELF_AUDIT=PASS nodes=4307 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | COR415_OK=True DISGUISE_P1=12 PURE_RESTART_REFUTED=True HYBRID_GAMMA1_REFUTED=True | B_CHECKS=400 IC_TESTS=130 PAY_TESTS=2002 CHARGE_INTERVALS=2002 | ALL_CHECKS_PASSED
```

---

## 8. Scope, Caveats, and Non-Claims

1. **Execution model caveat:** $\Gamma_{\mathrm{bucket}}$ relies on the mechanism being permitted to enforce preemption-restart execution (discarding partial progress of preempted resumable jobs) and to withhold completed jobs until $\hat d_j$ (output withholding is explicitly noted in §1.1, Footnote 3, p. 431; discarding incomplete work is a separate mechanism-controlled restart assumption). It does **not** apply to a strict allocation-only variant in which a resumable job's interrupted partial runs automatically accumulate toward completion regardless of mechanism restart: e.g., on $j = (0, 5, 2, 1000, \mathsf{r})$, $h_1 = (1, 2, 1, 300, \mathsf{nr})$, $h_2 = (3, 4, 1, 300, \mathsf{nr})$, truthful reporting ($b = 8$) runs $j$ on $[0, 2)$ with $p_j = 512$ ($u_j = 488$), whereas misreporting $\hat v_j = 256$ ($b = 7$) yields fragments $[0, 1) \cup [2, 3)$ of total measure $2 = l_j$ with $q_j = 0, p_j = 0$, breaking IC ($1000 > 488$) if partial fragments counted as completion.
2. **Ratio optimality:** $(4\kappa + 3) = O(\kappa)$ is $\kappa$-oblivious and linear in $\kappa$ (matching the order of Corollary 4.15), but does **not** achieve the optimal constant `5` at $\kappa = 1$ (it achieves `7`) or the asymptotic lower bound $\Theta(\kappa / \ln \kappa)$ of Theorem 2.5 (p. 439).
3. **Second open problem in §5:** This proof does **not** address the secondary conjecture in §5 (p. 454) regarding the tighter resume-model bound $1/(1-\beta) + 1/(\beta\kappa) + 1$ for $\Gamma_1$.
4. **Disclaimer:** Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
