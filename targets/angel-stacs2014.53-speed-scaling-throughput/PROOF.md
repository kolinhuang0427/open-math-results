# Weak $\mathsf{NP}$-Hardness of Offline Preemptive Speed-Scaling Throughput Maximization ($1 \mid pmtn, r_j, E \mid \sum U_j$)

## 1. Problem Statement and Main Theorem

This document resolves the open question posed by Eric Angel, Evripidis Bampis, and Vincent Chau in *"Throughput Maximization in the Speed-Scaling Setting"*, *31st Symposium on Theoretical Aspects of Computer Science (STACS 2014)*, LIPIcs **25**, pp. 53–62 (`doi:10.4230/LIPIcs.STACS.2014.53`, `arXiv:1309.1732v1`).

**Model (`equal_length.tex`, lines 86–104; VoR p. 54).** An instance consists of $N$ jobs $J = \{J_1, \dots, J_N\}$, each given by integer processing requirement (work) $p_j$, integer release date $r_j$ (with $r_{\min} = 0$), and integer deadline $d_j$ (binary encoded), together with an energy budget $E$. A single speed-scalable processor executes at most one job at any time $t$ at any non-negative speed $s(t)$, performing $\int_t^{t'} s(\tau)\,d\tau$ units of work and consuming $\int_t^{t'} s(\tau)^\alpha\,d\tau$ units of energy over $[t, t')$, where $\alpha > 1$ is a fixed constant. Preemption is allowed; a job $J_j$ is completed on time if it is entirely executed within $[r_j, d_j)$. The optimization problem $1 \mid pmtn, r_j, E \mid \sum U_j$ maximizes the number of jobs completed on time subject to total energy at most $E$; its decision version asks whether there exists a feasible preemptive schedule completing at least $U$ jobs on time with energy at most $E$.

**Verbatim open problem (`equal_length.tex`, line 1011; VoR p. 61, §4 *Conclusion*; see also Abstract, VoR p. 53).**

> *"In this paper, we proved that there is a pseudo-polynomial time algorithm for solving the problem optimally. This result is a first (partial) answer to the complexity status of the throughput maximization problem in the offline setting. Our result shows that the problem is not strongly NP-hard, but the question of whether there is a polynomial time algorithm for it remains a challenging open question."*

*(The authors' dynamic program runs in $O(N^6 L^9 P^9)$ time and $O(N L^6 P^6)$ space, where $L = d_{\max} - r_{\min}$ and $P = \sum_j p_j$.)*

**Theorem 1 (Main Result).** *For every fixed rational constant $\alpha = u/v > 1$ (with integers $u > v \ge 1$), the decision version of $1 \mid pmtn, r_j, E \mid \sum U_j$ is weakly $\mathsf{NP}$-hard (even with strictly positive integer $p_j$, integer $r_j, d_j$ with $r_{\min} = 0$, and integer energy budget $E$). Moreover, for every fixed integer $\alpha \ge 2$, the problem is weakly $\mathsf{NP}$-complete. Consequently, $1 \mid pmtn, r_j, E \mid \sum U_j$ admits no polynomial-time algorithm unless $\mathsf{P} = \mathsf{NP}$.*

*(Remark on irrational constants: the same construction extends to any fixed polynomial-time computable real constant $\alpha > 1$ by taking $s_1 = 2$ and computing rational approximations of $\alpha$, the target $p_i$, and $E_{\mathrm{budget}}$ to sufficiently small additive error; we restrict the formal statement and proof to fixed rational $\alpha = u/v > 1$ so that all parameters and rounding steps remain exact in integer arithmetic.)*

---

## 2. Preliminaries

We use the exact characterization of minimum-energy preemptive schedules from Yao, Demers, and Shenker (*FOCS 1995*) and Bansal, Kimbrel, and Pruhs (*J. ACM 2007*), cited as Theorem 1 in Angel–Bampis–Chau (`equal_length.tex`, lines 198–207; VoR p. 55):

**Theorem 2 (YDS Optimality Characterization).** *Let $t_1 < t_2 < \dots < t_K$ be the sorted distinct release dates and deadlines of a job set $S$. A feasible preemptive schedule for $1 \mid pmtn, r_j, d_j \mid E$ on $S$ has minimum energy if and only if:*
1. *Each job $J_j \in S$ is executed at a constant speed $s_j^*$.*
2. *The processor is not idle at any time $t \in (r_j, d_j]$ for any $J_j \in S$.*
3. *The processor runs at a constant speed during each interval $(t_i, t_{i+1}]$, $1 \le i \le K - 1$.*
4. *If another job is scheduled in the span $[r_j, d_j]$ of $J_j$, then its speed is greater than or equal to $s_j^*$.*

*In particular, among schedules of $1 \mid pmtn, r_j, E \mid \sum U_j$ completing a fixed subset $S$, the minimum-energy schedule satisfies Properties (1)–(4) on $S$.*

We reduce from **Equal-Cardinality Partition**:

- **Input:** An even number $n = 2r \ge 2$ of non-negative integers $a_1, \dots, a_n \ge 0$ with $\sum_{i=1}^n a_i = 2B_0$ (binary encoded). We may assume $B_0 \ge 1$ (if $B_0 = 0$, every $a_i = 0$ and the instance is trivially a YES instance, mapping to a fixed YES instance).
- **Question:** Does there exist a subset $S \subseteq [n]$ such that $|S| = r$ and $\sum_{i \in S} a_i = B_0$?

Equal-Cardinality Partition is $\mathsf{NP}$-complete by an immediate polynomial-time reduction from standard Partition (given $b_1, \dots, b_r \in \mathbb{Z}_{\ge 0}$, append $r$ zeros to form $a_1, \dots, a_{2r}$).

---

## 3. The Polynomial-Time Reduction

Fix a rational constant $\alpha = u/v > 1$ with integers $u > v \ge 1$. Given an Equal-Cardinality Partition instance $(a_1, \dots, a_n)$ with $n = 2r \ge 2$, $\sum_{i=1}^n a_i = 2B_0$, and $B_0 \ge 1$, define:
$$s_1 := 2^v \ge 2, \qquad s_1^\alpha = 2^u \ge 4, \qquad M := 100 \lceil \alpha \rceil s_1^\alpha B_0,$$
$$Q := \left\lceil \frac{100 n M s_1^\alpha v}{u - v} \right\rceil, \qquad \Lambda := Q n v, \qquad \varepsilon := \alpha s_1^{\alpha - 1} = \frac{u}{v} 2^{u - v} \in \mathbb{Q}_{>0}.$$

Construct a $1 \mid pmtn, r_j, E \mid \sum U_j$ instance with $N = 2n$ jobs:

1. **Item jobs $J_1, \dots, J_n$.** For each $i \in [n]$, set $\ell_i := (M + a_i)\Lambda$, $t_0 := 0$, and $t_i := \sum_{j=1}^i \ell_j$. Assign job $J_i$ release date $r_i := t_{i-1}$ and deadline $d_i := t_i$, so the intervals $I_i := [t_{i-1}, t_i)$ are pairwise disjoint and satisfy $I_i \subsetneq [0, T]$ (hence non-agreeable with the global jobs below), where
   $$T := t_n = (nM + 2B_0)\Lambda, \qquad B := (rM + B_0)\Lambda = \frac{T}{2}.$$
   For each $i \in [n]$, define the target energy and exact target work:
   $$e_i^* := \bigl(s_1^\alpha M v - (u - v) a_i\bigr) Q n, \qquad p_i^* := \bigl(\ell_i^{u - v} (e_i^*)^v\bigr)^{1/u},$$
   and set the integer processing requirement $p_i$ to the nearest integer to $p_i^*$ (ties broken arbitrarily), computed exactly via binary search over integers using $u$-th powers.

2. **Global jobs $G_1, \dots, G_n$.** Create $n$ jobs each having release date $0$, deadline $T$, and integer work
   $$g := (rM + B_0) Q v = \frac{B}{n} \in \mathbb{Z}_{>0}.$$
   *(Remark on distinctness: if distinct processing requirements are preferred, one may replace $g$ by $g + \mathrm{off}_j$ with distinct integers $\mathrm{off}_j \in [-n, n]$ summing to $0$, preserving $\sum_{j=1}^n g_j = B$; in Case 2 below this changes $P_G'$ by at most $O(n^2)$, which is negligible compared to $M\Lambda$. Note that the proof in §5 treats identical $g$ directly.)*

Set the target throughput and integer energy budget to:
$$U := n + r, \qquad E^* := r s_1^\alpha M v Q n - (u - v) B_0 Q n + B, \qquad E_{\mathrm{budget}} := \lceil E^* + n \varepsilon \rceil.$$

### Integrality, Positivity, and Polynomial Size

- **Time horizon & intervals:** $r_{\min} = 0$, every $r_j, d_j, \ell_i, g, T, B$ is a strictly positive integer (except $r_j = 0$), and $r_j < d_j$ for every job.
- **Bounds on $e_i^*$ and $p_i$:** Since $0 \le a_i \le 2B_0$ and $M = 100 \lceil \alpha \rceil s_1^\alpha B_0$,
  $$(u - v) a_i \le 2 (u - v) B_0 < 2 \lceil \alpha \rceil v B_0 < \frac{1}{2} s_1^\alpha M v,$$
  so $\frac{1}{2} s_1^\alpha M \Lambda < e_i^* \le s_1^\alpha M \Lambda \le s_1^\alpha \ell_i$. Because $\alpha > 1$ and $s_1^\alpha \ge 4$, we also have
  $$e_i^* > \frac{1}{2} s_1^\alpha M \Lambda \ge 2 M \Lambda > (M + 2B_0)\Lambda \ge \ell_i,$$
  whence $\ell_i < p_i^* \le s_1 \ell_i$. Since $\ell_i \ge 1$ and $s_1 \ell_i$ are integers, rounding $p_i^*$ to the nearest integer gives
  $$1 \le \ell_i \le p_i \le s_1 \ell_i \qquad \text{and} \qquad |p_i - p_i^*| \le 1.$$
  Notice also $E^* > B > 0$, so $E_{\mathrm{budget}} \in \mathbb{Z}_{>0}$, and for any subset $S \subseteq [n]$ with $|S| = r$ and $\sum_{i \in S} a_i = B_0$,
  $$\sum_{i \in S} e_i^* + B = r s_1^\alpha M v Q n - (u - v) B_0 Q n + B = E^*.$$
- **Polynomial encoding size:** Because $\alpha = u/v$ is a fixed constant, $s_1, s_1^\alpha, \lceil \alpha \rceil, u, v, \varepsilon$ are constants, so $M = O(B_0)$, $Q = O(n B_0)$, $\Lambda = O(n^2 B_0)$, and $T, B, \ell_i, p_i, g, E^*, E_{\mathrm{budget}}$ are all $O(n^3 B_0^2)$ — hence have bit-length $O(\log n + \log B_0)$, polynomial in the binary input length of $(a_1, \dots, a_n)$. Computing each $p_i$ by integer binary search performs $O(\log(s_1 \ell_i)) = O(\log n + \log B_0)$ comparisons of integers of bit-length $O(u(\log n + \log B_0))$, taking polynomial time. There are $2n$ jobs.

---

## 4. Rounding and Margin Inequalities

For each item job $J_i$, define its isolated speed $s_i := p_i / \ell_i$ and isolated energy $e_i := \ell_i s_i^\alpha = p_i^\alpha / \ell_i^{\alpha - 1}$.

1. **Rounding error:** On $h(p) := p^\alpha / \ell_i^{\alpha - 1}$ for $p \in (0, s_1 \ell_i]$, we have $0 < h'(p) = \alpha (p / \ell_i)^{\alpha - 1} \le \alpha s_1^{\alpha - 1} = \varepsilon$. Since $\max(p_i, p_i^*) \le s_1 \ell_i$ and $|p_i - p_i^*| \le 1$, the Mean Value Theorem yields
   $$|e_i - e_i^*| \le \varepsilon \qquad \forall i \in [n].$$

2. **Speed lower bound:** Write $x_i := a_i / M \in [0, 2B_0 / M]$ and $c := (\alpha - 1) / s_1^\alpha = (u - v) / (v 2^u)$. Since $u - v \le u - 1$ and $4(u - 1) \le 2^u$ for all integers $u \ge 2$ (equality at $u = 2, 3$; induction for $u \ge 4$), we have $0 < c \le 1/4$. Therefore,
   $$\frac{e_i^*}{s_1^\alpha \ell_i} = \frac{1 - c x_i}{1 + x_i} = 1 - \frac{(1 + c) x_i}{1 + x_i} \ge 1 - (1 + c) x_i \ge 1 - \frac{5}{4} \cdot \frac{2B_0}{M} > 1 - \frac{3B_0}{M} = 1 - \frac{3}{100 \lceil \alpha \rceil s_1^\alpha}.$$
   Furthermore, using $M \ge 100 \lceil \alpha \rceil s_1^\alpha$, $Q \ge 100 n M s_1^\alpha v / (u - v)$, $\lceil \alpha \rceil v \ge u$, and $2^u > u > u - v$,
   $$\frac{\ell_i}{100 \lceil \alpha \rceil \varepsilon} \ge \frac{M \Lambda}{100 \lceil \alpha \rceil \varepsilon} = \frac{M Q n v}{100 \lceil \alpha \rceil \cdot \frac{u}{v} 2^{u - v}} \ge \frac{10^4 n \lceil \alpha \rceil 2^{2u + v} v^3}{u(u - v)} \ge 10^4 n > 1,$$
   which gives both:
   $$\frac{\varepsilon}{s_1^\alpha \ell_i} \le \frac{1}{100 \lceil \alpha \rceil s_1^\alpha} \qquad \text{and} \qquad M \Lambda \ge 10^6 n \lceil \alpha \rceil \varepsilon > 100 n \varepsilon.$$
   Combining the two bounds on $e_i^*$ and $\varepsilon$ yields
   $$s_i^\alpha = \frac{e_i}{\ell_i} \ge \frac{e_i^* - \varepsilon}{\ell_i} \ge s_1^\alpha \left(1 - \frac{4}{100 \lceil \alpha \rceil s_1^\alpha}\right) > \frac{9}{10} s_1^\alpha \qquad \forall i \in [n].$$

3. **Global auxiliary bounds:**
   - Since $r M v Q n = B - B_0 \Lambda < B = T/2$, we have
     $$E^* = s_1^\alpha r M v Q n - (u - v) B_0 Q n + B < \frac{1}{2}(s_1^\alpha + 1) T.$$
   - Since $n \ge 2$, $u/v > 1$, and $u - v \ge 1$ (so $2^{u-v} \ge 2$), we have
     $$n \varepsilon = n \frac{u}{v} 2^{u - v} > 4 > 1,$$
     and $E_{\mathrm{budget}} = \lceil E^* + n \varepsilon \rceil < E^* + n \varepsilon + 1$.
   - $T = 2B > n M \Lambda > 100 n^2 \varepsilon > n \varepsilon + 1$.

---

## 5. Proof of Correctness

### Soundness (YES $\implies$ feasible schedule of throughput $U$ with energy $\le E_{\mathrm{budget}}$)

Suppose $S \subseteq [n]$ satisfies $|S| = r$ and $\sum_{i \in S} a_i = B_0$. Then
$$x := \sum_{i \in S} \ell_i = (rM + B_0)\Lambda = B,$$
so the complement $C := [0, T) \setminus \bigcup_{i \in S} I_i$ has total measure $T - x = B$. Schedule the $U = n + r$ jobs $\{J_i : i \in S\} \cup \{G_1, \dots, G_n\}$ as follows:
- Execute each $J_i$ ($i \in S$) exclusively and continuously on $I_i = [r_i, d_i)$ at constant speed $s_i = p_i / \ell_i$, completing work $\ell_i s_i = p_i$ with energy $\ell_i s_i^\alpha = e_i$.
- Partition $C$ (which is a finite union of half-open intervals of total length $B$) into $n$ consecutive pieces (possibly preempted across the gaps $I_i$) of total length $g = B / n$ each, and execute $G_1, \dots, G_n$ at constant speed $1$, completing work $g$ for each $G_j$ with total energy $B \cdot 1^\alpha = B$.

The intervals are disjoint, all release dates and deadlines are respected, every selected job finishes on time, and the total energy satisfies
$$\sum_{i \in S} e_i + B \le \sum_{i \in S} (e_i^* + \varepsilon) + B = E^* + r\varepsilon \le E^* + n\varepsilon \le E_{\mathrm{budget}}.$$

### Completeness (feasible schedule of throughput $\ge U$ with energy $\le E_{\mathrm{budget}} \implies$ YES)

Suppose there exists a feasible preemptive schedule of energy at most $E_{\mathrm{budget}}$ completing at least $U = n + r$ jobs on time. By discarding excess jobs (which cannot increase minimum energy), we obtain a selection consisting of a subset $S \subseteq [n]$ of item jobs and $k_G$ global jobs with $|S| + k_G = n + r$. Write $k_G = n - t$; since $k_G \le n$ and $|S| \le n$, we have $t \in \{0, 1, \dots, r\}$, $|S| = r + t$, and $k_G \ge r \ge 1$.

Let $O$ be a minimum-energy preemptive schedule for this selection, so $E(O) \le E_{\mathrm{budget}} < E^* + n\varepsilon + 1$. Let $P_G' := (n - t)g = (1 - t/n)B$ be the total work of the selected global jobs, and let $x := \sum_{i \in S} \ell_i$. Because all selected global jobs share the span $[0, T]$, Theorem 2(1) and (4) force them to execute at a common constant speed $s_m$. Let $S_m \subseteq S$ be the set of selected item jobs $J_j$ such that some selected global job executes for positive measure inside $I_j = [r_j, d_j)$, and set $S_0 := S \setminus S_m$. We consider three exhaustive cases.

**Case 1: $S_m \ne \emptyset$.** Pick any $j \in S_m$, and let $s_j^*$ be the constant speed of $J_j$ in $O$. Because a global job is scheduled in $[r_j, d_j]$, Theorem 2(4) applied to $J_j$ yields $s_m \ge s_j^*$. Since $J_j$ finishes inside $I_j$ of length $\ell_j$, we have $s_j^* \ge p_j / \ell_j = s_j$, so $s_m^\alpha \ge s_j^\alpha > \frac{9}{10} s_1^\alpha$. By Theorem 2(4) applied to the global jobs, every job executed anywhere in $[0, T]$ runs at speed at least $s_m$, and by Theorem 2(2) there is no idle time in $(0, T]$. Hence, using $s_1^\alpha \ge 4$ and $E^* < \frac{1}{2}(s_1^\alpha + 1)T$,
$$E(O) \ge T s_m^\alpha > \frac{9}{10} s_1^\alpha T, \qquad E(O) - E^* > \left(\frac{2}{5} s_1^\alpha - \frac{1}{2}\right) T \ge \frac{11}{10} T > T > n\varepsilon + 1,$$
contradicting $E(O) < E^* + n\varepsilon + 1$.

**Case 2: $S_m = \emptyset$ and $t \ge 1$.** Since $S_m = \emptyset$, no global job runs inside any $I_i$ ($i \in S$), so the selected global jobs must complete within $[0, T) \setminus \bigcup_{i \in S} I_i$ of total length $T - x$. In particular $t = r$ is impossible, because then $S = [n]$, $T - x = 0$, and $P_G' = r g > 0$. Thus $1 \le t \le r - 1$ (which is vacuous when $n = 2$, where $r = 1$).

By Theorem 2(2) and the pairwise disjointness of the $I_i$, each $J_i$ ($i \in S$) runs alone on $I_i$ with energy $e_i$, and the global jobs consume energy $E_G' = P_G' (P_G' / (T - x))^{\alpha - 1}$ on $[0, T) \setminus \bigcup_{i \in S} I_i$. Using $\sum_{i \notin S} a_i \le 2B_0$ and $B = (rM + B_0)\Lambda$ (and noting $1 \le t \le r - 1$ implies $\frac{2t}{n} = \frac{t}{r} < 1$, so $1 + \frac{2t}{n} < 2$),
$$T - x = \sum_{i \notin S} \ell_i \le (r - t) M \Lambda + 2B_0 \Lambda = \left(1 - \frac{2t}{n}\right) B + \left(1 + \frac{2t}{n}\right) B_0 \Lambda < \left(1 - \frac{2t}{n}\right) B + 2B_0 \Lambda,$$
so
$$P_G' - (T - x) \ge \frac{t}{n} B - 2B_0 \Lambda \ge \left(\frac{M}{2} - 2B_0\right) \Lambda > 0.$$
Thus $P_G' / (T - x) > 1$, which implies $E_G' > P_G' = B - \frac{t}{n} B$. On the other hand, since $|S| = r + t$ and $\sum_{i \in S} a_i \le 2B_0$,
$$\sum_{i \in S} e_i^* - (E^* - B) = t s_1^\alpha M \Lambda - (u - v)\left(\sum_{i \in S} a_i - B_0\right) Q n \ge t s_1^\alpha M \Lambda - (u - v) B_0 Q n.$$
Using $|e_i - e_i^*| \le \varepsilon$ and $|S|\varepsilon \le n\varepsilon$, we add these bounds:
$$E(O) - E^* > t \left(s_1^\alpha M \Lambda - \frac{B}{n}\right) - (u - v) B_0 Q n - n\varepsilon.$$
Now observe that $B/n = \bigl(\frac{1}{2}M + \frac{B_0}{n}\bigr)\Lambda \le \frac{3}{5} M\Lambda$ (so $s_1^\alpha M\Lambda - B/n \ge (4 - \frac{3}{5})M\Lambda > 3M\Lambda$ since $s_1^\alpha \ge 4$), $(u - v)B_0 Q n = (\alpha - 1)B_0\Lambda < \alpha B_0\Lambda \le \frac{1}{100}M\Lambda$, and $M\Lambda > 100 n\varepsilon$. Since $t \ge 1$ and $n\varepsilon > 1$,
$$E(O) - E^* > 3 M\Lambda - \frac{1}{100} M\Lambda - n\varepsilon > 2 M\Lambda - n\varepsilon > 199 n\varepsilon > n\varepsilon + 1,$$
contradicting $E(O) < E^* + n\varepsilon + 1$.

**Case 3: $S_m = \emptyset$ and $t = 0$.** Then $|S| = r$, $k_G = n$, and $P_G' = B$. As in Case 2, each $J_i$ ($i \in S$) runs alone on $I_i$ with energy $e_i$, and the global jobs run on $[0, T) \setminus \bigcup_{i \in S} I_i$ (length $T - x = B - \delta$), where
$$\delta := x - B = \left(\sum_{i \in S} a_i - B_0\right) \Lambda, \qquad w := \frac{\delta}{B}.$$
Notice $\sum_{i \in S} e_i^* + B = E^* - (\alpha - 1)\delta$, and $|e_i - e_i^*| \le \varepsilon$ with $r\varepsilon \le n\varepsilon$. Hence
$$E(O) = \sum_{i \in S} e_i + \frac{B^\alpha}{(B - \delta)^{\alpha - 1}} \ge E^* - n\varepsilon + B \cdot f(w),$$
where $f(w) := (1 - w)^{-(\alpha - 1)} - 1 - (\alpha - 1)w$. We have $f(0) = f'(0) = 0$ and
$$f''(w) = \alpha(\alpha - 1)(1 - w)^{-(\alpha + 1)}.$$
Since $|\sum_{i \in S} a_i - B_0| \le B_0$ and $B > rM\Lambda \ge M\Lambda = 100 \lceil \alpha \rceil s_1^\alpha B_0 \Lambda$, we have $|w| \le \frac{1}{100\lceil\alpha\rceil} \le \frac{1}{100\alpha} < 1$. For all such $w$, using $1 + z \le e^z$ and $\alpha > 1$,
$$(1 - w)^{-(\alpha + 1)} \ge \left(1 + \frac{1}{100\alpha}\right)^{-(\alpha + 1)} \ge \exp\!\left(-\frac{\alpha + 1}{100\alpha}\right) > e^{-0.02} > \frac{1}{2}.$$
By Taylor's theorem with Lagrange remainder, $f(w) \ge \frac{1}{4}\alpha(\alpha - 1)w^2$ for all $|w| \le \frac{1}{100\alpha}$.

Suppose for contradiction that $\sum_{i \in S} a_i \ne B_0$. Then $|\delta| \ge \Lambda$. Since $B = (rM + B_0)\Lambda \le nM\Lambda$ (as $n \ge 2$ and $B_0 \le M$), substituting $Q \ge 100 n M s_1^\alpha v / (u - v)$ and $s_1^\alpha = 2^u \ge 2^{u - v}$ yields
$$B \cdot f(w) \ge \frac{1}{4}\alpha(\alpha - 1)\frac{\Lambda^2}{B} \ge \frac{1}{4}\cdot\frac{u(u - v)}{v^2}\cdot\frac{Qv}{M} \ge 25 n u s_1^\alpha \ge 25 n v \varepsilon \ge 25 n \varepsilon.$$
Because $n\varepsilon > 1$, it follows that
$$E(O) - E^* \ge 25 n \varepsilon - n \varepsilon = 24 n \varepsilon > n \varepsilon + 1,$$
contradicting $E(O) < E^* + n\varepsilon + 1$. Therefore $\sum_{i \in S} a_i = B_0$, so $S$ is a valid solution to the Equal-Cardinality Partition instance.

---

## 6. $\mathsf{NP}$-Membership for Fixed Integer $\alpha \ge 2$

When $\alpha \ge 2$ is a fixed integer, a certificate for a YES instance is simply a subset $S$ of at least $U$ jobs. Running the YDS algorithm (Yao–Demers–Shenker, *FOCS 1995*) in polynomial time on $S$ partitions the timeline into $m \le 2N$ critical intervals of positive integer lengths $L_1, \dots, L_m \le d_{\max} - r_{\min}$ and positive integer works $w_1, \dots, w_m \le \sum_{j \in S} p_j$, producing exact minimum energy
$$E_{\min}(S) = \sum_{k=1}^m \frac{w_k^\alpha}{L_k^{\alpha - 1}}.$$
Clearing denominators via $\prod_{k=1}^m L_k^{\alpha - 1}$ compares $E_{\min}(S)$ against the binary-encoded energy budget $E$ using integers of bit-length $O(\log E + N \alpha \log(d_{\max} - r_{\min}) + \alpha \log(\sum_j p_j))$, which is polynomial in the input size for fixed integer $\alpha \ge 2$. Hence $1 \mid pmtn, r_j, E \mid \sum U_j$ is weakly $\mathsf{NP}$-complete for every fixed integer $\alpha \ge 2$.

*(For non-integer rational $\alpha = u/v$ with $v \ge 2$, comparing $\sum_{k=1}^m w_k^{u/v} / L_k^{(u-v)/v} \le E$ encounters the sum-of-radicals / `PosSLP` comparison barrier, so Theorem 1 claims weak $\mathsf{NP}$-hardness rather than $\mathsf{NP}$-completeness in that case.)*

---

## 7. Relationship to Special Cases and Verification

- **Tightness with known tractable cases:** Angel, Bampis, Chau, and Letsios (*TAMC 2013*) solved $1 \mid pmtn, r_j, E \mid \sum U_j$ in polynomial time when deadlines are agreeable ($r_i \le r_j \iff d_i \le d_j$), and Angel–Bampis–Chau (*STACS 2014*) gave an $O(N^6 L^9 P^9)$ pseudo-polynomial time algorithm for general instances. Our reduction uses binary-encoded $p_j, r_j, d_j, E$ and pairwise disjoint intervals $I_i \subsetneq [0, T]$ nested inside the global jobs' span $[0, T]$, pinpointing non-agreeability plus binary-encoded work as the exact source of weak $\mathsf{NP}$-hardness.
- **Standalone verification:** The companion pure-integer verifier [verify.py](verify.py) (using only `ast`, `signal`, and `sys`, with exact `(num, den)` integer rational tuples reduced by `gcd` and zero floating point) checks the reduction construction, analytic/Taylor bounds across 8 rational exponents $\alpha \in \{2/1, 3/1, 4/1, 3/2, 5/2, 11/10, 1001/1000, 10/1\}$, 42 instance checks for integer $\alpha \in \{2, 3, 4\}$ (36 exhaustive exact YDS runs over all subsets of size $\ge U$, plus 6 odd-sum NO instances filtered before YDS), and 4 distinct-perturbed-global-job runs.
