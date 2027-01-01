# Counterexample to Open Question `§4 L655` of Chen–Coffman–Dereniowski–Kubiak (`arXiv:1502.04600v1`)

- **Target:** Bo Chen, Ed Coffman, Dariusz Dereniowski, and Wiesław Kubiak, *Structural Properties of an Open Problem in Preemptive Scheduling* (`arXiv:1502.04600v1`, Feb 2015; *Journal of Scheduling* **19**:701–728, Dec 2016, `doi:10.1007/s10951-015-0446-9`).
- **Question settled (verbatim, `normal_v34_arxiv.tex` `§4 L655`):**
  > "The proof works for in-trees, however, it does not for general precedence constraints. The question whether there is an $\mathcal{A}$-free maximal schedule for each $\mathcal{J}$ and general precedence constraints remains open."
- **Answer:** **NO** (unconditional pure-unweighted 12-job counterexample $\mathcal{J}_{12}$ — and weakly connected 13-edge variant $\mathcal{J}_{12}^+ = \mathcal{J}_{12} \cup \{0 \prec 5\}$ — in $P2 \mid pmtn, \mathrm{prec}, r_j, p_j = 1 \mid \sum C_j$).
- **Label:** Counterexample, verified by exact computation ([verify.py](verify.py)). Not externally peer reviewed and not formalized in Lean 4.

## Exact Scope (Non-Overclaims)

- **What IS unconditionally refuted:** Open Question `§4 L655` verbatim (for arbitrary DAGs — whether connectedness is required or not).
- **What is NOT refuted:**
  1. The general-DAG analogue of `Proposition \ref{pro:no-A-configurations}` (`L682–683`), which explicitly assumes *"If any maximal schedule has an abnormality point $i \neq \infty$, then there exists an $\mathcal{A}$-free maximal schedule."* (Section 4's statement does **not** assert existence of an $\mathcal{A}$-free maximal schedule when $i = \infty$; it assumes $i \neq \infty$ — so the $i \neq \infty$ general-DAG analogue remains explicitly open.)
  2. Conjecture `§1 L103` (existence of an unweighted general-DAG instance with no normal optimal schedule).
  3. Main Open Problem `§6 L2154–2156` (generalizing Corollary `\ref{cor:main}`'s $1/2^{2n}$-resolution bound to unweighted general DAGs).

## Exact Source Definitions Checked (`normal_v34_arxiv.tex`)

1. **Instance (`L127–138`):** $n$ unit-length jobs ($p_j = 1$, $w_j = 1$), integer release dates $r(a) \in \mathbb{Z}_{\ge 0}$, arbitrary precedence DAG $\prec$ (zero occurrences of `"connect"` or `"weakly"` anywhere in `normal_v34_arxiv.tex`). Two jobs $a, b$ are *independent* iff $a \nprec b$ and $b \nprec a$.
2. **Events and blocks (`L144–155`, `L173`):** $\{e_1 < \dots < e_q\} = \{0\} \cup \{\mathrm{start}_{\mathcal{P}}(a), C_{\mathcal{P}}(a) : a \in \mathcal{J}\}$; block $i$ is $[e_i, e_{i+1}]$ (with no job in $\mathcal{J}(\xi_i)$ starting or completing in $(e_i, e_{i+1})$); $\xi_i(a)$ is the Lebesgue measure of job $a$ executed in $[e_i, e_{i+1}]$; $\mathcal{J}(\xi_i) = \{a : \xi_i(a) \neq 0\}$.
3. **Normal and maximal (`L490–532`):** Block $k$ ($k \in \{1,\dots,q-1\}$) is $k$-normal if $e_{k+1} - e_k \in 2^{-k}\mathbb{Z}$ and $\xi_k(a) \in 2^{-(k+1)}\mathbb{Z}$ for all $a$. A schedule is *normal* ($i = \infty$) if every block $k$ is $k$-normal. Under $\trianglelefteq$, whenever a normal optimal schedule exists, the maximal schedules are precisely the normal optimal schedules (hence a subset of all optimal schedules).
4. **$\mathcal{A}$-configuration (`L659–666`):** A schedule $(\mathcal{P}, \mathbf{e}, \boldsymbol{\xi})$ has an $\mathcal{A}$-configuration of length $\ell > 0$ starting at $e_j$ if there exist jobs $a, b$ such that:
   - (i) $C_{\mathcal{P}}(a) = e_j$ and $C_{\mathcal{P}}(b) = e_{j'}$ for some $j' > j$;
   - (ii) $[e_j - \ell, e_j]$ is a maximal interval where $a$ executes non-preemptively;
   - (iii) $b$ executes non-preemptively in $[e_j, e_{j'}]$ and does not execute in $[e_j - \ell, e_j]$;
   - (iv) $\mathrm{start}_{\mathcal{P}}(b) < e_j - \ell$;
   - (v) $a$ and each job in $\mathcal{J}(\xi_j) \cup \dots \cup \mathcal{J}(\xi_{j'})$ are independent.

## Theorem and Complete Self-Contained Proof

**Theorem.** Let $\mathcal{J}_{12}$ be the 12-job unweighted instance of $P2 \mid pmtn, \mathrm{prec}, r_j, p_j = 1 \mid \sum C_j$ with $V = \{0,\dots,11\}$, release dates $r_5 = r_6 = 2$ and $r_j = 0$ otherwise, and 12 precedence edges (maximum out-degree $2$):
$$\{0, 1, 2\} \prec \{3, 4\}, \qquad \{5, 6\} \prec 7 \prec 8 \prec 9 \prec 10 \prec 11.$$
Let $\mathcal{J}_{12}^+$ be obtained by adding the single edge $0 \prec 5$ (weakly connected, 13 edges). Then for both $\mathcal{J}_{12}$ and $\mathcal{J}_{12}^+$:
1. $\mathrm{OPT} = \frac{95}{2}$, achieved by a normal optimal schedule $\mathcal{P}^*$ ($i = \infty$), so every maximal schedule is optimal.
2. Every optimal schedule (identifying schedules that agree almost everywhere in Lebesgue measure) — and hence every maximal schedule — contains an $\mathcal{A}$-configuration of length $\ell = \frac{1}{2}$ starting at $e_7 = \frac{7}{2}$, formed by $\{3, 4\}$.

*Proof.* **1. Feasibility and normality of $\mathcal{P}^*$.**
On the $12$-point event vector $e = (0, \frac{1}{2}, 1, \frac{3}{2}, 2, 3, \frac{7}{2}, 4, 5, 6, 7, 8)$, set the $11$ blocks (each containing at most $2$ jobs, directly realizable on $2$ machines with zero intra-block preemptions):
- Block 1 $[0,\frac{1}{2}]$: $\{0:\frac{1}{2},\, 1:\frac{1}{2}\}$ ($\mathrm{start}(0) = \mathrm{start}(1) = 0$);
- Block 2 $[\frac{1}{2},1]$: $\{0:\frac{1}{2},\, 2:\frac{1}{2}\}$ ($\mathrm{start}(2) = \frac{1}{2}$, $C_0 = 1$);
- Block 3 $[1,\frac{3}{2}]$: $\{1:\frac{1}{2},\, 2:\frac{1}{2}\}$ ($C_1 = C_2 = \frac{3}{2}$);
- Block 4 $[\frac{3}{2},2]$: $\{3:\frac{1}{2},\, 4:\frac{1}{2}\}$ ($\mathrm{start}(3) = \mathrm{start}(4) = \frac{3}{2}$);
- Block 5 $[2,3]$: $\{5:1,\, 6:1\}$ ($\mathrm{start}(5) = \mathrm{start}(6) = 2$, $C_5 = C_6 = 3$);
- Block 6 $[3,\frac{7}{2}]$: $\{3:\frac{1}{2},\, 7:\frac{1}{2}\}$ ($\mathrm{start}(7) = 3$, $C_3 = \frac{7}{2}$);
- Block 7 $[\frac{7}{2},4]$: $\{4:\frac{1}{2},\, 7:\frac{1}{2}\}$ ($C_4 = C_7 = 4$);
- Blocks 8–11 $[4,5]: \{8:1\},\; [5,6]: \{9:1\},\; [6,7]: \{10:1\},\; [7,8]: \{11:1\}$ ($C_8..C_{11} = 5, 6, 7, 8$).

The exact set $\{0\} \cup \{\mathrm{start}_{\mathcal{P}^*}(a), C_{\mathcal{P}^*}(a) : a \in V\}$ equals $e = (0, \frac{1}{2}, 1, \frac{3}{2}, 2, 3, \frac{7}{2}, 4, 5, 6, 7, 8)$, with no job starting or completing in any open block $(e_k, e_{k+1})$. Every block satisfies $\xi_k(a) \le \Delta_k$, $|\mathcal{J}(\xi_k)| \le 2$, and $\sum_a \xi_k(a) \le 2\Delta_k$; every job receives work $1$; all release dates and all 13 precedences of $\mathcal{J}_{12}^+$ (in particular $C_0 = 1 \le 2 = r_5$) hold. Every $\Delta_k$ and $\xi_k(a)$ lies in $\{\frac{1}{2}, 1\} \subseteq 2^{-k}\mathbb{Z} \cap 2^{-(k+1)}\mathbb{Z}$ for all $k \in \{1,\dots,11\}$, so $\mathcal{P}^*$ is normal ($i = \infty$). Its objective value is $(1 + \frac{3}{2} + \frac{3}{2}) + (\frac{7}{2} + 4) + (3 + 3 + 4 + 5 + 6 + 7 + 8) = 4 + \frac{15}{2} + 36 = \frac{95}{2}$.

**2. Unconditional lower bound for $\mathcal{J}_{12}$ (hence also for $\mathcal{J}_{12}^+$).**
Let $\mathcal{P}$ be any feasible Lebesgue-measurable schedule for $\mathcal{J}_{12}$ with completion times $C_0,\dots,C_{11}$. Since adding $0 \prec 5$ only shrinks the feasible set, any lower bound for $\mathcal{J}_{12}$ holds automatically for $\mathcal{J}_{12}^+$.

- *Jobs $\{0, 1, 2\}$:* Let $c_1 \le c_2 \le c_3 =: t^*$ be the sorted values of $\{C_0, C_1, C_2\}$. Then $c_1 \ge 1$ and $t^* \ge \frac{3}{2}$. On $[0, c_2]$ total work of $\{0,1,2\}$ is at most $2c_2$, and on $[c_2, c_3]$ at most one job among $\{0,1,2\}$ remains, contributing at most $c_3 - c_2$. Hence $c_2 + c_3 \ge 3$ and $C_0 + C_1 + C_2 = c_1 + c_2 + c_3 \ge 4$.
- *Jobs $\{5,\dots,11\}$:* Since $r_5 = r_6 = 2$, write $\max(C_5, C_6) = 3 + \alpha$ ($\alpha \ge 0$); with $\min(C_5, C_6) \ge 3$, we have $C_5 + C_6 \ge 6 + \alpha$. Since $\{5,6\} \prec 7$, write $C_7 = 4 + \alpha + \gamma$ ($\gamma \ge 0$); the chain $7 \prec 8 \prec 9 \prec 10 \prec 11$ yields $C_{7+m} \ge 4 + m + \alpha + \gamma$ ($m = 0,\dots,4$). Thus $\sum_{j=5}^{11} C_j \ge 36 + 6\alpha + 5\gamma$.
- *Jobs $\{3, 4\}$:* Let $u_1 \le u_2$ be the sorted values of $\{C_3, C_4\}$. Since $\{0,1,2\} \prec \{3,4\}$, jobs $3, 4$ do zero work before $t^* \ge \frac{3}{2}$, so $u_1 \ge t^* + 1 \ge \frac{5}{2}$ and their work $w_3, w_4$ on $[0, 2]$ satisfies $w_3, w_4 \le \max(0, 2 - t^*) \le \frac{1}{2}$. Let $v_1 \le v_2$ be the sorted amounts of work performed by jobs $3, 4$ during $[2, 3 + \alpha]$. Because jobs $5, 6$ must complete $2$ units of work in $[2, 3 + \alpha]$ (capacity $2 + 2\alpha$), $v_1 + v_2 \le 2\alpha$.

Three exhaustive cases:
- **Case 1 ($\alpha \ge \frac{1}{2}$):** Using $u_1 + u_2 \ge 5$, $\sum C_j \ge 4 + 5 + 36 + 6\alpha + 5\gamma = 45 + 6\alpha + 5\gamma \ge 48 > \frac{95}{2}$.
- **Case 2 ($0 \le \alpha < \frac{1}{2}$ and $v_2 < \frac{1}{2}$):** At $t = 3 + \alpha$, each $a \in \{3, 4\}$ has remaining work $rem_a = 1 - w_a - v_a \ge \frac{1}{2} - v_a > 0$, and $rem_3 + rem_4 \ge 1 - (v_1 + v_2) \ge 1 - 2\alpha$.
  - $u_1 \ge (3 + \alpha) + \min(rem_3, rem_4) \ge 3 + \alpha + (\frac{1}{2} - v_2) \ge \frac{7}{2} - \alpha$ (as $v_2 \le 2\alpha$).
  - If $u_2 > C_7 = 4 + \alpha + \gamma$, then $u_2 > 4 - \alpha - \gamma$. If $u_2 \le C_7$, then job $7$ (executing only in $[3+\alpha, C_7]$) does at most $C_7 - u_2$ work after $u_2$ and hence at least $1 - (C_7 - u_2) = u_2 - 3 - \alpha - \gamma$ work in $[3 + \alpha, u_2]$, alongside at least $rem_3 + rem_4 \ge 1 - 2\alpha$ work from $\{3, 4\}$; capacity of $[3 + \alpha, u_2]$ gives $2(u_2 - 3 - \alpha) \ge (1 - 2\alpha) + (u_2 - 3 - \alpha - \gamma)$, i.e., $u_2 \ge 4 - \alpha - \gamma$.
  - Summing gives $u_1 + u_2 \ge \frac{15}{2} - 2\alpha - \gamma$ and $\sum C_j \ge \frac{95}{2} + 4\alpha + 4\gamma \ge \frac{95}{2}$.
- **Case 3 ($0 \le \alpha < \frac{1}{2}$ and $v_2 \ge \frac{1}{2}$):** Then $2\alpha \ge v_1 + v_2 \ge \frac{1}{2}$ forces $\alpha \ge \frac{1}{4}$, and $v_1 \le 2\alpha - \frac{1}{2}$. The job with work $v_1$ in $[2, 3+\alpha]$ has remaining work $\ge \frac{1}{2} - v_1 \ge 1 - 2\alpha > 0$ at $3 + \alpha$, so $u_2 \ge (3 + \alpha) + (1 - 2\alpha) = 4 - \alpha$. With $u_1 \ge \frac{5}{2}$, $\sum C_j \ge 4 + (\frac{13}{2} - \alpha) + 36 + 6\alpha + 5\gamma = \frac{93}{2} + 5\alpha + 5\gamma \ge \frac{191}{4} > \frac{95}{2}$.

**3. Forced $\mathcal{A}$-configuration in every optimal schedule.**
Equality $\sum C_j = \frac{95}{2}$ forces Case 2 with $\alpha = \gamma = 0$, hence:
- $C_5, C_6 \le 3$ with $r_5 = r_6 = 2$ forces jobs $5, 6$ to fill both machines a.e. on $[2, 3]$; hence $v_1 = v_2 = 0$.
- $C_7 = 4$ forces job $7$ to occupy one full machine a.e. on $[3, 4]$, and $C_8, C_9, C_{10}, C_{11} = 5, 6, 7, 8$.
- $u_1 = \frac{7}{2}$ forces $t^* = \frac{3}{2}$ (otherwise $w_3, w_4 \le 2 - t^* < \frac{1}{2}$, so $u_1 > \frac{7}{2}$), and $u_2 = 4$ forces $w_3 = w_4 = \frac{1}{2}$ (otherwise $rem_3 + rem_4 > 1$, so $u_2 > 4$). Thus jobs $3, 4$ execute a.e. on $[\frac{3}{2}, 2]$ and cannot run before $\frac{3}{2}$, giving $\mathrm{start}_{\mathcal{P}}(3) = \mathrm{start}_{\mathcal{P}}(4) = \frac{3}{2}$.
- Relabeling $\{3, 4\}$ if needed so $C_3 = \frac{7}{2} = e_j$ and $C_4 = 4 = e_{j'}$ (in $\mathcal{P}^*$, $j = 7$ and $j' = 8$): job $3$ has remaining work $\frac{1}{2}$ at $t = 3$ and completes at $e_j = \frac{7}{2}$, so it executes non-preemptively (a.e.) on $[3, \frac{7}{2}]$ and cannot execute on $[2, 3]$ (full with $5, 6$), making $[3, \frac{7}{2}]$ a maximal non-preemptive interval for job $3$ ($\ell = \frac{1}{2}$).
- On $[3, \frac{7}{2}]$, jobs $3$ and $7$ fill both machines a.e., so job $4$ does zero work on $[3, \frac{7}{2}]$. At $t = \frac{7}{2}$, job $4$ has remaining work $\frac{1}{2}$ and completes at $e_{j'} = 4$ ($j' > j$), so job $4$ executes non-preemptively on $[\frac{7}{2}, 4]$.
- $\mathrm{start}_{\mathcal{P}}(4) = \frac{3}{2} < 3 = e_j - \ell$.
- Every job executing in $[\frac{7}{2}, 5]$ belongs to $\{4, 7, 8\}$ (since $C_0, C_1, C_2 \le \frac{3}{2}$, $C_3 = \frac{7}{2}$, $C_5, C_6 \le 3$, and $C_9, C_{10}, C_{11}$ start at $\ge 5$). In both $\mathcal{J}_{12}$ and $\mathcal{J}_{12}^+$ (even with $0 \prec 5$), job $3$ has ancestors $\{0, 1, 2\}$ and no descendants, so job $3$ is independent of every job in $\{4, 5, 6, 7, 8, 9, 10, 11\}$ — covering both $\mathcal{J}(\xi_j) \cup \dots \cup \mathcal{J}(\xi_{j'-1})$ and verbatim `L664` $\mathcal{J}(\xi_j) \cup \dots \cup \mathcal{J}(\xi_{j'})$.

All five conditions of `L659–666` hold in every optimal schedule. *(Note also where Section 4's in-tree proof fails on $\mathcal{J}_{12}$: in `Case 1` of `lem:swapping_chains`, `L1057` / `L1089–1090`, both jobs $1, 2$ in Block 3 $[1, \frac{3}{2}]$ are predecessors of both $a_1 = 3$ and $b_1 = 4$, violating "some job $d$ that is not a predecessor of $a_1$"; likewise `Case 2a`, `L1234`, invokes `"since c' \nprec b_1 for in-trees"`.)* $\square$

## Exact Verification Receipt

Re-run command: `.venv/bin/python -B -W error -u targets/chen-1502.04600-p2-afree-l655/verify.py` ([verify.py](verify.py), pure `Fraction` arithmetic, AST-audited with zero floats, zero complex numbers, and zero `ast.Div` nodes, `signal.alarm(30)`). Confirmed exit code `0` for `PYTHONHASHSEED=1, 2, 3`: `AST_SELF_AUDIT: PASS`, `J_12: PASS`, `J_12_conn: PASS`, `CASE1_SHARED_PREDECESSOR_CHECK: PASS`, `ALL CHECKS PASSED`.
