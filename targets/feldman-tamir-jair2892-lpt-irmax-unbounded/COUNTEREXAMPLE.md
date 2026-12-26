# Counterexample and $\Omega(m)$ Lower Bound for $\mathrm{IR}_{\max}$ of LPT Schedules

We refute the conjectured tightness of $2 - \frac{1}{m}$ (Section 4, p. 399) and the statement that $\mathrm{IR}_{\max}$ is bounded by a constant for LPT schedules (Section 8, p. 406) in Michal Feldman and Tami Tamir, *Approximate Strong Equilibrium in Job Scheduling Games*, JAIR **36** (2009), pp. 387–414 (`doi:10.1613/jair.2892`).

For every integer $m \ge 5$, we prove:
$$\sup_{s \in \mathrm{LPT}(m)} \mathrm{IR}_{\max}(s) \ge \frac{m - 1}{2},$$
realized by instances with **strictly distinct positive integer processing times** whose LPT schedule is **unique** (up to relabeling empty machines during the first $m$ placements), independent of any tie-breaking rule. Even if $\mathrm{IR}_{\max}$ is restricted to *migrating* jobs ($s_j \neq s'_j$), the exact same deviations achieve values arbitrarily close to $\frac{m - 2}{2}$ (which already exceeds $2 - \frac{1}{m}$ for all $m \ge 6$ and is unbounded in $m$).

---

## 1. Definitions (Matching Section 2.2, p. 393)

There are $m$ identical machines $M = \{M_0, M_1, \dots, M_{m-1}\}$ (zero-indexed here; the paper uses $M_1, \dots, M_m$) and $n$ jobs with positive integer processing times $p_j > 0$. A schedule $s$ assigns each job $j$ to a machine $s_j \in M$, giving machine loads $L_i(s) = \sum_{j : s_j = M_i} p_j$ and job costs $c_j(s) = L_{s_j}(s)$.

- **LPT schedule.** Sort jobs in non-increasing order of processing time and sequentially assign each job to a machine with currently minimum load.
- **Profitable coalitional deviation.** Given $s$, a coalition $\Gamma \subseteq \{1, \dots, n\}$ and alternative assignment $s' = (s_{-\Gamma}, s'_{\Gamma})$ form a *profitable deviation* if $L_{s'_j}(s') < L_{s_j}(s)$ for every $j \in \Gamma$. Every migrating job ($s_j \neq s'_j$) must belong to $\Gamma$; a non-migrating job ($s_j = s'_j$) may also belong to $\Gamma$ provided its cost strictly decreases (p. 393, explicitly used in Theorem 4.3, p. 399).
- **Maximum improvement ratio (Definition 2.2, p. 393).** For $j \in \Gamma$, $\mathrm{IR}^{s,s'}(j) = L_{s_j}(s) / L_{s'_j}(s')$. Then $\mathrm{IR}_{\max}(s, s') = \max_{j \in \Gamma} \mathrm{IR}^{s,s'}(j)$ and $\mathrm{IR}_{\max}(s) = \max_{s'=(s_{-\Gamma}, s'_{\Gamma})} \mathrm{IR}_{\max}(s, s')$.
- **Flower structure (Definition 2.5, p. 394).** Let $M^*$ be a most loaded machine in $s$ and write $P_{u,v} = 1$ iff some job migrates from $M_u$ to $M_v$. A deviation obeys the flower structure if $P_{u,v} = 0$ for all distinct $u, v \neq M^*$.

---

## 2. Concrete 17-Job Counterexample for $m = 5$

Take $m = 5$ machines $M_0, M_1, M_2, M_3, M_4$ and $n = 17$ jobs with integer processing times in $\{100, 101, 102, 103, 104\}$:

| Step | Size | Machine $s_j$ | Loads after step | Target $s'_j$ | In $\Gamma$? |
|---:|---:|---:|:---|:---:|:---:|
| 1 | 104 | $M_0$ | $(104, 0, 0, 0, 0)$ | $M_0$ | yes (stays) |
| 2 | 104 | $M_4$ | $(104, 0, 0, 0, 104)$ | $M_0$ | yes |
| 3 | 103 | $M_2$ | $(104, 0, 103, 0, 104)$ | $M_2$ | no |
| 4 | 103 | $M_3$ | $(104, 0, 103, 103, 104)$ | $M_4$ | yes |
| 5 | 102 | $M_1$ | $(104, 102, 103, 103, 104)$ | $M_3$ | yes |
| 6 | 102 | $M_1$ | $(104, 204, 103, 103, 104)$ | $M_1$ | no |
| 7 | 101 | $M_2$ | $(104, 204, 204, 103, 104)$ | $M_3$ | yes |
| 8 | 101 | $M_3$ | $(104, 204, 204, 204, 104)$ | $M_1$ | yes |
| 9 | 100 | $M_0$ | $(204, 204, 204, 204, 104)$ | $M_1$ | yes |
| 10 | 100 | $M_4$ | $(204, 204, 204, 204, 204)$ | $M_4$ | no |
| 11 | 100 | $M_0$ | $(304, 204, 204, 204, 204)$ | $M_4$ | yes |
| 12 | 100 | $M_1$ | $(304, 304, 204, 204, 204)$ | $M_1$ | no |
| 13 | 100 | $M_2$ | $(304, 304, 304, 204, 204)$ | $M_2$ | no |
| 14 | 100 | $M_3$ | $(304, 304, 304, 304, 204)$ | $M_2$ | yes |
| 15 | 100 | $M_4$ | $(304, 304, 304, 304, 304)$ | $M_3$ | yes |
| 16 | 100 | $M_0$ | $(404, 304, 304, 304, 304)$ | $M_4$ | yes |
| 17 | 100 | $M_3$ | $(404, 304, 304, 404, 304)$ | $M_2$ | yes |

- **Valid LPT schedule (and pure NE).** Job sizes are non-increasing, and before every step $t$ the chosen machine attains $\min_i L_i$. Moreover, every job satisfies $p_j \ge 100 = \max_i L_i - \min_i L_i$, so no job can strictly reduce its cost by moving unilaterally.
- **New loads.** Summing by target $s'_j$:
  - $L'_0 = 104 + 104 = 208$,
  - $L'_1 = 102 + 101 + 100 + 100 = 403$,
  - $L'_2 = 103 + 100 + 100 + 100 = 403$,
  - $L'_3 = 102 + 101 + 100 = 303$,
  - $L'_4 = 103 + 100 + 100 + 100 = 403$.
  Thus $L = (404, 304, 304, 404, 304) \to L' = (208, 403, 403, 303, 403)$.
- **Strict profitability.** The coalition $\Gamma$ consists of all $11$ migrating jobs plus the staying job of size $104$ on $M_0$ ($12$ jobs total):
  - staying on $M_0$: $404 \to 208$;
  - $M_4 \to M_0$: $304 \to 208$;
  - $M_0, M_3 \to M_1, M_2, M_4$: $404 \to 403$;
  - $M_1, M_2, M_4 \to M_3$: $304 \to 303$.
- **Improvement ratio exceeds $2 - \frac{1}{5} = \frac{9}{5}$.** The staying job on $M_0$ achieves
  $$\mathrm{IR}^{s,s'}(j_1) = \frac{404}{208} = \frac{101}{52} > \frac{9}{5} \qquad (101 \cdot 5 = 505 > 468 = 9 \cdot 52).$$
- **Non-flower structure.** For both most-loaded machines $M_0$ and $M_3$, the deviation contains non-hub edges (e.g., $P_{1,3} = P_{3,1} = 1$, $P_{2,3} = P_{3,2} = 1$, and $P_{4,0} = 1$).

*(Replacing $100$ by any integer $N \ge 5$ yields an analogous 17-job instance with $L_0 = 4N + 4$, $L'_0 = 2N + 8$, and $\mathrm{IR}_{\max} \ge \frac{4N + 4}{2N + 8} \to 2$. Below we eliminate all ties and extend the construction to all $m \ge 5$ with limit $\frac{m-1}{2}$.)*

---

## 3. Infinite Tie-Free Family for All $m \ge 5$

Fix any integers $m \ge 5$ and $K \ge m$. Set:
$$a = m - 3, \quad B = m - 2, \quad R = m - 1, \quad C = m - 1,$$
$$G = 4m^2 + 100, \quad u = 100 m G, \quad N = K u.$$
Label the machines $M_0, M_1, \dots, M_a, M_B, M_R$ (with $M_1, \dots, M_a$ also written $A_1, \dots, A_a$). We construct an instance $I_{m,K}$ with $n = m^2 - 2m + 2$ jobs, all of the form $p_j = N + t_j u + \varepsilon_j$ with integer $t_j \in \{0, 1, 2, \dots, m - 1\}$ and integer $\varepsilon_j \in [-m^2, G + m]$.

### Construction (in strictly decreasing order of processing time)

The first $2m$ jobs (Phases 1–6) are:

1. **Tier $t = C = m - 1$ (2 jobs):**
   - $j_0^*$: size $N + Cu + G$, placed on $M_0$, target $M_0$ (**in $\Gamma$**, stays);
   - $j_R^*$: size $N + Cu + G - 1$, placed on $M_R$, target $M_0$ (in $\Gamma$).
2. **Tier $t = C - 1 = m - 2$ ($a = m - 3$ jobs):**
   - size $N + (C - 1)u + G$, placed on $M_B$, target $M_R$ (in $\Gamma$);
   - for $i = 2, 3, \dots, a$ (with $k = i - 2 \in \{0, \dots, a - 2\}$): size $N + (C - 1)u + G - (k + 1)(m + 1)$, placed on $A_i$, target $A_i$ (not in $\Gamma$).
3. **Tier $t = C - 2 = m - 3$ (1 job):**
   - size $N + (C - 2)u + G + m$, placed on $A_1$, target $A_1$ (not in $\Gamma$).
4. **Tier $t = 2$ (1 job):**
   - size $N + 2u + G + m - 1$, placed on $A_1$, target $M_B$ (in $\Gamma$).
   *(When $m = 5$, $C - 2 = 2$, and this job is strictly smaller than the Phase 3 job since $G + m - 1 < G + m$.)*
5. **Tier $t = 1$ ($a = m - 3$ jobs):**
   - for $i = a, a - 1, \dots, 2$ (with $k = a - i \in \{0, \dots, a - 2\}$): size $N + u + G - m - k$, placed on $A_i$, target $M_B$ (in $\Gamma$);
   - size $N + u + m + 1$, placed on $M_B$, target $A_1$ (in $\Gamma$).
6. **Tier $t = 0$, upper pair (2 jobs):**
   - size $N + G + 1$, placed on $M_R$, target $M_B$ (in $\Gamma$);
   - size $N + 1$, placed on $M_0$, target $M_R$ (in $\Gamma$).

The remaining $(m - 4)m + 2$ jobs (Phases 7–8) all have tier $t = 0$ and strictly decreasing sizes:
$$N - 1,\; N - 2,\; \dots,\; N - ((m - 4)m + 2).$$
They are placed by the exact LPT rule (Phase 7 consists of $m - 4$ rounds of $m$ jobs; Phase 8 consists of the final $2$ jobs). Their targets $s'_j$ in the deviation $s'_{m,K}$ are:
- jobs placed on $M_0$ ($m - 3$ jobs in Phases 7–8): $1$ job to each of $A_1, \dots, A_{a-1}$ ($a - 1 = m - 4$ jobs) and $1$ job to $M_R$;
- jobs placed on $M_B$ ($m - 3$ jobs in Phases 7–8): $1$ job to each of $A_2, \dots, A_{a-1}$ ($a - 2 = m - 5$ jobs) and $2$ jobs to $A_a$;
- jobs placed on $A_1, \dots, A_a, M_R$ ($m - 4$ jobs each in Phase 7): all stay on their initial machines (not in $\Gamma$).

Total job count: $2m + (m - 4)m + 2 = m^2 - 2m + 2$.

---

### Lemma 1 (Strictly Distinct Sizes, Unique LPT Placement, and Exact Loads)

For all $m \ge 5$ and $K \ge m$:
1. All $n$ job sizes are strictly positive and strictly decreasing in the listed order.
2. Phases 1–3 assign one job to each of the $m$ empty machines ($2 + a + 1 = m$ jobs). Every subsequent job (all $n - m$ steps) encounters a **unique** minimum-load machine, matching the assignment above.
3. Every machine's initial load in $s_{m,K}$ has the exact $(N, u)$-form:
   - $M_0$ and $M_B$: $(m - 1)N + (m - 1)u + \varepsilon(L_i)$ ($m - 1$ jobs each);
   - $A_1, \dots, A_a, M_R$: $(m - 2)N + (m - 1)u + \varepsilon(L_i)$ ($m - 2$ jobs each).

**Proof.**
*(1) Strict positivity and ordering.* Since $G = 4m^2 + 100$ and $u = 100mG$, every $\varepsilon_j$ satisfies:
- in Phases 1–5: $1 < m + 1 < G - m - (a - 2) \le \varepsilon_j \le G + m$ (for Phase 2, $G - (a - 1)(m + 1) = 4m^2 + 100 - (m - 4)(m + 1) = 3m^2 + 3m + 104 > 0$; for Phase 5, $G - m - (a - 2) = 4m^2 - 2m + 105 > m + 1$);
- in Phase 6: $G + 1 > 1 > -1$;
- in Phases 7–8: $-((m - 4)m + 2) > -m^2 > -u$.
Thus all sizes are strictly decreasing between tiers (since $u > 2G > (G + m) - (-m^2)$), strictly decreasing within every phase (for Phase 3 vs. Phase 4 when $m = 5$, $G + m > G + m - 1$; for Phase 5, $G - m - (a - 2) > m + 1$; for Phase 6, $G + 1 > 1 > -1$), and strictly positive since $N = Ku \ge mu > m^2$.

*(2) Unique-minimum LPT placement.*
- Phases 1–3 give $M_0, M_R, M_B, A_2, \dots, A_a, A_1$ one job each ($2 + (m - 3) + 1 = m$ jobs). Since $u \gg G$, right after Phase 3 the loads are strictly ordered by tier (and within tier by $\varepsilon$):
  $$L_{A_1} < L_{A_a} < L_{A_{a-1}} < \dots < L_{A_2} < L_{M_B} < L_{M_R} < L_{M_0}.$$
  *(For $m = 5$, $C - 2 = 2 < 3 = C - 1$, so $A_1$ is still uniquely smallest.)*
- Phase 4: the unique minimum is $A_1$, which rises to $2N + Cu + (2G + 2m - 1)$ (note $(C - 2) + 2 = C$), exceeding all remaining 1-job machines (each $\approx N + \dots$).
- Phase 5: the remaining 1-job machines in strictly increasing order are $A_a < A_{a-1} < \dots < A_2 < M_B < M_R < M_0$ (since $A_i$'s $\varepsilon$ decreases with $i$ by $m + 1$, and $M_B$'s is $G$, above $A_2$'s $G - (m + 1)$). Therefore the $a$ jobs of tier $1$ go uniquely, in order, to $A_a, A_{a-1}, \dots, A_2, M_B$. Each rises to tier $2N + Cu + \varepsilon$.
- Phase 6: the only remaining 1-job machines are $M_R$ (with $\varepsilon = G - 1$) and $M_0$ (with $\varepsilon = G$). So $N + G + 1$ goes uniquely to $M_R$, and $N + 1$ goes uniquely to $M_0$.

After Phase 6, every machine holds exactly $2$ jobs with load $2N + Cu + r_i$, where the exact residuals $r_i$ are:
- $r_{M_0} = G + 1$,
- $r_{M_B} = G + m + 1$,
- $r_{A_i} = \bigl(G - (i - 1)(m + 1)\bigr) + \bigl(G - m - (a - i)\bigr) = 2G - 3m + 4 - (i - 2)m$ for $i = 2, \dots, a$,
- $r_{M_R} = (G - 1) + (G + 1) = 2G$,
- $r_{A_1} = (G + m) + (G + m - 1) = 2G + 2m - 1$.

Verify the consecutive differences along the ordering $\pi = (M_0, M_B, A_a, A_{a-1}, \dots, A_2, M_R, A_1)$:
- $r_{M_B} - r_{M_0} = m$;
- $r_{A_a} - r_{M_B} = (2G - 3m + 4 - (m - 5)m) - (G + m + 1) = G - m^2 + m + 3 = 3m^2 + m + 103 \ge m$;
- $r_{A_{i-1}} - r_{A_i} = m$ for $i = 3, \dots, a$;
- $r_{M_R} - r_{A_2} = 2G - (2G - 3m + 4) = 3m - 4 \ge m$ (since $2m \ge 10 > 4$);
- $r_{A_1} - r_{M_R} = 2m - 1 \ge m$.

Thus **every** consecutive gap along $\pi$ right after Phase 6 is at least $m$, and the total spread is $r_{A_1} - r_{M_0} = G + 2m - 2 < 2G \ll N$.

- Phase 7 ($m - 4$ rounds, indexed $q = 0, 1, \dots, m - 5$). We prove by induction on $q$ that at the start of round $q$, the machine loads follow the strict order $\pi = (v_0, v_1, \dots, v_{m-1})$ with consecutive gaps $L_{v_{\ell+1}} - L_{v_\ell} \ge m - q$ and spread $L_{v_{m-1}} - L_{v_0} = G + 2m - 2 - q(m - 1) < 2G$. (Base case $q = 0$ is verified above.) In round $q$, the $m$ jobs have sizes $N - qm - 1 > N - qm - 2 > \dots > N - qm - m$. For each $\ell = 0, \dots, m - 1$, after $v_0, \dots, v_{\ell-1}$ each receive one job of size $\ge N - qm - m$, every machine in $\{v_0, \dots, v_{\ell-1}\}$ has load at least $L_{v_0} + N - qm - m > L_{v_{m-1}}$ (since $N = Ku \ge 100m^2 G > 2G + m^2$), so the unique minimum among all $m$ machines is $v_\ell$. Thus $v_\ell$ receives $N - qm - 1 - \ell$. At the end of round $q$, every consecutive gap is
  $$L'_{v_{\ell+1}} - L'_{v_\ell} = (L_{v_{\ell+1}} - L_{v_\ell}) - 1 \ge m - (q + 1),$$
  and the spread decreases by $m - 1$.
- Phase 8 ($2$ jobs: $N - (m - 4)m - 1$ and $N - (m - 4)m - 2$). At the start of Phase 8 (i.e., $q = m - 4$), the loads strictly follow $\pi = (M_0, M_B, A_a, \dots, A_1)$ with every consecutive gap at least $m - (m - 4) = 4 > 0$ (and $L_{M_B} - L_{M_0} = 4$). Therefore $N - (m - 4)m - 1$ goes uniquely to $M_0$ (raising its load by $\approx N$, well above $L_{A_1}$), and $N - (m - 4)m - 2$ goes uniquely to $M_B$.

*(3) Initial loads.* After Phase 7, every machine has $2 + (m - 4) = m - 2$ jobs and $(N, u)$-load $(m - 2)N + Cu = (m - 2)N + (m - 1)u$. Phase 8 adds one tier-$0$ job each to $M_0$ and $M_B$, bringing them to $(m - 1)N + (m - 1)u$ with $m - 1$ jobs each. $\square$

---

### Lemma 2 (Pure Nash Equilibrium)

Every LPT schedule $s_{m,K}$ is a pure Nash equilibrium: when any job $j$ was assigned to machine $M_i$, $M_i$ had load $L_i^{\text{then}} \le L_k^{\text{then}} \le L_k(s_{m,K})$ for every other machine $M_k$; since $j$'s processing time adds to $L_i^{\text{then}}$ and all later jobs are nonnegative, $L_i(s_{m,K}) \le L_k(s_{m,K}) + p_j$ for the last job on $M_i$, and since LPT places non-increasing jobs, every job on $M_i$ has processing time at least that of the last job on $M_i$. $\square$

---

### Lemma 3 (Deviation Loads and Strict Profitability)

Let $s'_{m,K}$ be the schedule specified above, with coalition $\Gamma$ consisting of all migrating jobs together with the staying job $j_0^*$ on $M_0$.

1. **Exact $(N, u)$-loads in $s'_{m,K}$** (and job counts):
   - $M_0$: kept $j_0^*$ (`(1, C)`), received $j_R^*$ (`(1, C)`) $\implies 2N + 2(m - 1)u + (2G - 1)$ ($2$ jobs).
   - $M_B$: kept none, received Phase 4 from $A_1$ (`(1, 2)`), Phase 5 from $A_2, \dots, A_a$ (`(a-1, a-1)`), Phase 6 from $M_R$ (`(1, 0)`) $\implies (m - 2)N + (m - 2)u + \varepsilon(L'_B)$ ($a + 1 = m - 2$ jobs, since $2 + (a - 1) = a + 1 = m - 2$).
   - $A_1$: kept Phase 3 (`(1, C-2)`) and $m - 4$ Phase 7 jobs (`(m-4, 0)`), received Phase 5 from $M_B$ (`(1, 1)`) and $1$ job from $M_0$ (`(1, 0)`) $\implies (m - 1)N + (m - 2)u + \varepsilon(L'_{A_1})$ ($m - 1$ jobs, since $(C - 2) + 1 = m - 2$).
   - $A_i$ ($2 \le i \le a - 1$): kept Phase 2 (`(1, C-1)`) and $m - 4$ Phase 7 jobs (`(m-4, 0)`), received $1$ job from $M_0$ (`(1, 0)`) and $1$ job from $M_B$ (`(1, 0)`) $\implies (m - 1)N + (m - 2)u + \varepsilon(L'_{A_i})$ ($m - 1$ jobs).
   - $A_a$: kept Phase 2 (`(1, C-1)`) and $m - 4$ Phase 7 jobs (`(m-4, 0)`), received $2$ jobs from $M_B$ (`(2, 0)`) $\implies (m - 1)N + (m - 2)u + \varepsilon(L'_{A_a})$ ($m - 1$ jobs).
   - $M_R$: kept $m - 4$ Phase 7 jobs (`(m-4, 0)`), received Phase 2 from $M_B$ (`(1, C-1)`), Phase 6 from $M_0$ (`(1, 0)`), and $1$ Phase 7–8 job from $M_0$ (`(1, 0)`) $\implies (m - 1)N + (m - 2)u + \varepsilon(L'_{M_R})$ ($m - 1$ jobs).

2. **Uniform residual bound.** Every machine holds at most $m - 1$ jobs in both $s_{m,K}$ and $s'_{m,K}$, and every job satisfies $|\varepsilon_j| \le G + m < 2G$ (since $G = 4m^2 + 100 > m^2 + m$). Therefore, for every machine $i$,
   $$|\varepsilon(L_i)| < 2mG = \frac{u}{50} \qquad \text{and} \qquad |\varepsilon(L'_i)| < 2mG = \frac{u}{50},$$
   so $|\varepsilon(L'_i) - \varepsilon(L_j)| < \frac{u}{25}$ for all $i, j$.

3. **Strict profitability of every $j \in \Gamma$.**
   - $j_0^*$ (stays on $M_0$): $L_{M_0} - L'_{M_0} > ((m - 3)K - (m - 1) - \frac{1}{25})u \ge (2m - m + 1 - \frac{1}{25})u > 0$ (since $m \ge 5, K \ge m$).
   - $j_R^*$ ($M_R \to M_0$): $L_{M_R} - L'_{M_0} > ((m - 4)K - (m - 1) - \frac{1}{25})u \ge (m - (m - 1) - \frac{1}{25})u = \frac{24}{25}u > 0$ (since $m \ge 5, K \ge m$).
   - Jobs $A_i \to M_B$ ($i = 1, \dots, a$) and $M_R \to M_B$: $L_i - L'_{M_B} > (1 - \frac{1}{25})u = \frac{24}{25}u > 0$.
   - Jobs $M_0 \to A_i, M_R$ and $M_B \to A_i, M_R$: $L_{M_0} - L'_k > (1 - \frac{1}{25})u > 0$ and $L_{M_B} - L'_k > (1 - \frac{1}{25})u > 0$.

Every member of $\Gamma$ strictly improves its cost, so $s'_{m,K}$ is a valid profitable deviation from $s_{m,K}$. $\square$

---

### Theorem (Refutation and $\Omega(m)$ Lower Bound)

For every integer $m \ge 5$ and every integer $K \ge m$, the unique-LPT instance $I_{m,K}$ satisfies:
1. *(Including non-migrating coalition members, Definition 2.2, p. 393)*:
   $$\mathrm{IR}_{\max}(s_{m,K}) \ge \mathrm{IR}^{s_{m,K}, s'_{m,K}}(j_0^*) = \frac{L_{M_0}}{L'_{M_0}} > \frac{(m - 1)K}{2K + 2m - 1} \xrightarrow{K \to \infty} \frac{m - 1}{2}.$$
   Hence $\sup_{s \in \mathrm{LPT}(m)} \mathrm{IR}_{\max}(s) \ge \frac{m - 1}{2}$.
2. *(Even if restricted to migrating jobs $s_j \neq s'_j$ only)*:
   $$\mathrm{IR}^{s_{m,K}, s'_{m,K}}(j_R^*) = \frac{L_{M_R}}{L'_{M_0}} > \frac{(m - 2)K}{2K + 2m - 1} \xrightarrow{K \to \infty} \frac{m - 2}{2}.$$

**Proof.** From Lemmas 1 and 3:
- $L_{M_0} > (m - 1)Ku + (m - 1)u - \frac{u}{50} > (m - 1)Ku$ (since $m - 1 \ge 4 > \frac{1}{50}$);
- $L_{M_R} > (m - 2)Ku + (m - 1)u - \frac{u}{50} > (m - 2)Ku$;
- $L'_{M_0} = (2K + 2m - 2)u + (2G - 1) < (2K + 2m - 1)u$ (since $2G - 1 < 100mG = u$).

Dividing gives both inequalities immediately. Letting $K \to \infty$ yields $\sup \mathrm{IR}_{\max}(s) \ge \frac{m - 1}{2}$ (and $\ge \frac{m - 2}{2}$ for migrating jobs). Taking $K = 100m$ already yields:
- $\frac{(m - 1)K}{2K + 2m - 1} > 2 - \frac{1}{m}$ for all $m \ge 5$ (cross-multiplying: $m(m - 1)(100m) - (2m - 1)(202m - 1) = 100m^3 - 504m^2 + 204m - 1 > 0$ for all $m \ge 5$; at $m = 5$: $12500 - 12600 + 1020 - 1 = 919 > 0$);
- $\frac{(m - 2)K}{2K + 2m - 1} > 2 - \frac{1}{m}$ for all $m \ge 6$ (cross-multiplying: $m(m - 2)(100m) - (2m - 1)(202m - 1) = 100m^3 - 604m^2 + 204m - 1 > 0$ for all $m \ge 6$; at $m = 6$: $21600 - 21744 + 1224 - 1 = 1079 > 0$). $\square$

*(Remark on $m = 4$: the construction requires $m - 4 \ge 1$ so that $M_0$ loses at least $2$ net jobs and $M_R$ can profitably move to $M_0$. It yields no violation for $m = 3$ or $m = 4$, consistent with Theorem 4.2 for $m = 3$.)*

---

## 4. Scope and Non-Claims

- Refutes the conjectured tightness of $2 - \frac{1}{m}$ (Section 4, p. 399) for all $m \ge 5$.
- Refutes the Section 8 (p. 406) statement that $\mathrm{IR}_{\max}$ is bounded by a constant for LPT schedules.
- Establishes the lower bound $\sup_{s \in \mathrm{LPT}(m)} \mathrm{IR}_{\max}(s) \ge \frac{m - 1}{2} = \Omega(m)$ for all $m \ge 5$ (and $\ge \frac{m - 2}{2}$ for migrating jobs only), completely tie-free via strictly distinct integer processing times.
- Does **not** prove a matching upper bound for $m \ge 5$, does **not** settle $m = 4$, and does **not** affect Theorem 4.2 ($m = 3$), Theorem 4.3, Corollary 3.10 ($\mathrm{IR}_{\min}$), or Section 5 ($\mathrm{DR}_{\max}$).
