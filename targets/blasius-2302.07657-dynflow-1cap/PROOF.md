# Polynomial-Time Algorithm for Dynamic Minimum Cut with Infinite Considered Time and a Single Capacity Change

## Verdict

**PROVED (Conjecture Confirmed).** Conjecture `cjt:infTimeSingleCapacityChange_poly` of Bläsius, Feilhauer, and Westenfelder (`arXiv:2302.07657v1`, *CIAC 2023*) is **true**: for every dynamic flow network with constant non-negative rational transit times and a single edge experiencing a single capacity change under infinite considered time, a minimum dynamic cut (with at most one transition per vertex, all in the same direction) and its exact renormalized capacity can be computed in **strongly polynomial time**.

The proof has two self-contained parts:
1. **Structural Optimality (Theorem 1):** Using exact Fubini time discretization, boundary monotonicity on finite time-expanded networks $G_{[-M_1, M_2]}$, and a 3-line single-edge capacity-change monotonicity lemma, we prove from scratch that there always exists an infinite-time minimum dynamic cut in which every vertex changes partition at most once and all transitions occur in the same direction ($d = 0$: $\bar{S} \to S$, or $d = 1$: $S \to \bar{S}$), confirming the paper's unproved structural remark (`L480–L482`).
2. **Strongly Polynomial Algorithm (Theorems 2–3):**
   - The optimal $d = 0$ cut is computed directly by at most **eight** static minimum-cost flow problems on $n + 1$ vertices (four 2-phase symbolic-$M$ pairs solving the $4$ sign-branched difference-constraint duals without needing a numeric big-$M$ or knowing the asymptotic partitions $(S^-, S^+)$).
   - The optimal $d = 1$ cut reduces to minimizing a **submodular** function $f(S^-, S^+)$ (evaluated via a **six**-minimum-cost-flow value oracle) over the Birkhoff distributive lattice $\mathcal{L} = \{(S^-, S^+) \in \mathcal{M}_1 \times \mathcal{M}_2 : S^+ \subseteq S^-\}$ represented by an explicit poset $\mathcal{P}$ of size at most $2n - 4$. A self-contained monotone-shift extension reduces minimization over $\mathcal{L}$ to unconstrained submodular function minimization on $2^{\mathcal{P}}$, which runs in strongly polynomial time (Schrijver 2000; Orlin 2009) with strongly polynomial minimum-cost flow oracle calls (Tardos 1985).

---

## 1. Exact Problem Statement and Definitions

From `arXiv:2302.07657v1` (`MaximumDynamicFlowTimeDependentCapacities_arXiv.tex`, lines 484–487):

> **Conjecture (`cjt:infTimeSingleCapacityChange_poly`).** *The minimum cut problem in a dynamic flow network with only a single change in capacity and infinite considered time can be solved in polynomial time.*

*Source provenance disclosure.* The conference version of record (*CIAC 2023*) is paywalled and unread; all verbatim statements, notations, and definitions below were verified directly from `arXiv:2302.07657v1` (`MaximumDynamicFlowTimeDependentCapacities_arXiv.tex`, lines 191–351 and 480–487).

Recall the formal model (`L191–L240`, `L337–L351`):
- Input: a directed multigraph $G = (V, E)$ with $n = |V| \ge 2$, $m = |E|$, distinct source $s \in V$ and target $t \in V$, constant non-negative rational transit times $\tau_e \in \mathbb{Q}_{\ge 0}$ for all $e \in E$ (covering both the paper's $\tau_e > 0$ and the degenerate case $\tau_e = 0$), constant non-negative rational capacities $u_e \in \mathbb{Q}_{\ge 0}$ for all $e \in E \setminus \{e^*\}$, and a single designated edge $e^* = (a, b) \in E$ whose capacity changes once at time $\Theta_0$ (without loss of generality $\Theta_0 = 0$ by time translation) from $u_1 \in \mathbb{Q}_{\ge 0}$ for $\Theta < 0$ to $u_2 \in \mathbb{Q}_{\ge 0}$ for $\Theta \ge 0$.
- Denote by $G^{(1)}$ and $G^{(2)}$ the static networks obtained by setting $u_{e^*} \equiv u_1$ and $u_{e^*} \equiv u_2$, respectively, with static minimum $s$-$t$ cut values $F_1, F_2 \in \mathbb{Q}_{\ge 0}$ and static minimum-cut families $\mathcal{M}_1, \mathcal{M}_2 \subseteq \{S \subseteq V : s \in S,\, t \notin S\}$.
- For a finite considered time interval $K = [-M_1, M_2]$ ($M_1, M_2 > 0$), a **dynamic cut** on $K$ is a collection of measurable functions $C_v : [-M_1, M_2] \to \{0, 1\}$ ($v \in V$) with $C_s(\Theta) \equiv 1$, $C_t(\Theta) \equiv 0$ on $K$, and the right-boundary convention $C_v(\Theta) := 1$ for all $v \in V$ (including $t$) whenever $\Theta > M_2$ (`L226–L231`). Its capacity is
  $$\mathrm{cap}_K(C) := \int_{-M_1}^{M_2} \sum_{e = (v, w) \in E} u_e(\Theta)\, C_v(\Theta)\bigl(1 - C_w(\Theta + \tau_e)\bigr)\, d\Theta.$$
  Write $\mathrm{OPT}(K) := \inf_C \mathrm{cap}_K(C)$.
- **Infinite considered time (`L345–L349`):** A dynamic cut $S : V \times \mathbb{R} \to \{0, 1\}$ (with $S_s \equiv 1$, $S_t \equiv 0$) is a **minimum dynamic cut with infinite considered time** if there exists a finite interval $I = [-L, L]$ such that $S$ is constant on $(-\infty, -L)$ and constant on $(L, +\infty)$, and for every larger interval $J \supset I$ there exists a large enough finite interval $K = [-M_1, M_2] \supset J$ admitting a minimum dynamic cut $C^*$ on $K$ that agrees with $S$ on $J$.

---

## 2. Proof of Monotone Single-Transition Optimality

Let $Q \in \mathbb{Z}_{>0}$ be the least common multiple of the denominators of all transit times $\tau_e$ ($e \in E$). Scaling the time coordinate by $Q$ replaces each $\tau_e$ by the non-negative integer $Q\tau_e \in \mathbb{Z}_{\ge 0}$, keeps the capacity change at $\Theta = 0$, and scales all cut capacities by the fixed positive constant $Q$. *(This scaling is used solely in the structural proof of Theorem 1; our polynomial-time algorithm in Sections 4–5 operates directly on the unscaled rational transit times $\tau_e$.)* Thus, throughout Section 2, assume $\tau_e \in \mathbb{Z}_{\ge 0}$ for all $e \in E$.

For integers $M_1, M_2 \ge 1$, define the finite **discrete time-expanded flow network** $G_{[-M_1, M_2]}$:
- Vertex set: $\{s^*, t^*\} \cup \bigl(V \times \{-M_1, \dots, M_2 - 1\}\bigr)$.
- Infinite-capacity arcs $(s^*, (s, \theta))$ and $((t, \theta), t^*)$ for all $\theta \in \{-M_1, \dots, M_2 - 1\}$.
- For every $e = (v, w) \in E$ and every integer $\theta \in \{-M_1, \dots, M_2 - 1\}$ with $\theta + \tau_e \le M_2 - 1$, a directed arc $((v, \theta), (w, \theta + \tau_e))$ of capacity $u_e(\theta)$ (equal to $u_1$ if $e = e^*$ and $\theta < 0$, $u_2$ if $e = e^*$ and $\theta \ge 0$, and $u_e$ if $e \neq e^*$).

Every $s^*$-$t^*$ cut $C : V \times \{-M_1, \dots, M_2 - 1\} \to \{0, 1\}$ (with $C_s \equiv 1$, $C_t \equiv 0$) has discrete capacity
$$\mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(C) = \sum_{\theta = -M_1}^{M_2 - 1} \sum_{\substack{e=(v,w)\in E \\ \theta + \tau_e \le M_2 - 1}} u_e(\theta)\, C_v(\theta)\bigl(1 - C_w(\theta + \tau_e)\bigr).$$

### Lemma 1 (Exact Time Discretization by Fubini Averaging)

*For all integers $M_1, M_2 \ge 1$, $\mathrm{OPT}([-M_1, M_2]) = \min_C \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(C)$, and every optimal discrete cut $C$ extends via $S_v(\Theta) := C_v(\lfloor \Theta \rfloor)$ ($\Theta \in [-M_1, M_2)$) to an optimal continuous dynamic cut on $[-M_1, M_2]$.*

*Proof.* For any discrete cut $C$, its piecewise-constant extension $S_v(\Theta) = C_v(\lfloor \Theta \rfloor)$ has $S_w(\Theta + \tau_e) = 1$ whenever $\lfloor \Theta \rfloor + \tau_e \ge M_2$ (since $\Theta + \tau_e > M_2$ for a.e. $\Theta \in [\lfloor \Theta \rfloor, \lfloor \Theta \rfloor + 1)$), so $\mathrm{cap}_{[-M_1, M_2]}(S) = \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(C)$. Conversely, let $S$ be any measurable dynamic cut on $[-M_1, M_2]$. Because $u_e(\theta + r) = u_e(\theta)$ is constant on $r \in (0, 1)$ and $\theta + \tau_e + r > M_2 \iff \theta + \tau_e \ge M_2$ for all integers $\theta, \tau_e, M_2$ and $r \in (0, 1)$, Tonelli's theorem gives
$$\mathrm{cap}_{[-M_1, M_2]}(S) = \int_0^1 \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}\bigl(S(\cdot + r)\bigr)\, dr \;\ge\; \min_C \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(C). \qquad \square$$

By submodularity of $s^*$-$t^*$ cut capacity in the finite network $G_{[-M_1, M_2]}$, the set of minimum cuts of $G_{[-M_1, M_2]}$ is closed under pointwise meet ($\wedge$) and join ($\vee$) and therefore possesses a **unique pointwise-minimal minimum cut**, denoted $C_{\min}(M_1, M_2) : V \times \{-M_1, \dots, M_2 - 1\} \to \{0, 1\}$.

### Lemma 2 (Single-Edge Capacity-Change Monotonicity)

*Let $N = (U, A, s^*, t^*, c)$ and $N' = (U, A, s^*, t^*, c')$ be two finite directed flow networks on the same vertex and arc sets whose non-negative capacities agree on every arc except a single arc $e_0 = (x, y) \in A$. Let $X_{\min}$ and $X'_{\min}$ be the unique pointwise-minimal minimum $s^*$-$t^*$ cuts of $N$ and $N'$, respectively. Then either $X_{\min} \subseteq X'_{\min}$ or $X'_{\min} \subseteq X_{\min}$.*

*Proof.* By symmetry, assume $c'(e_0) \ge c(e_0)$ (if $c'(e_0) = c(e_0)$, then $X_{\min} = X'_{\min}$). Let $X := X_{\min}$ and $X' := X'_{\min}$, and define the indicators
$$p := \mathbf{1}_{e_0 \in \delta^+(X)}, \quad q := \mathbf{1}_{e_0 \in \delta^+(X')}, \quad r := \mathbf{1}_{e_0 \in \delta^+(X \cap X')}, \quad s_0 := \mathbf{1}_{e_0 \in \delta^+(X \cup X')}.$$
For every arc $e \in A$ (including $e_0$), pointwise submodularity of $a(1 - b)$ on $\{0, 1\}^2$ gives
$$\mathbf{1}_{e \in \delta^+(X \cap X')} + \mathbf{1}_{e \in \delta^+(X \cup X')} \;\le\; \mathbf{1}_{e \in \delta^+(X)} + \mathbf{1}_{e \in \delta^+(X')},$$
so in particular $r + s_0 \le p + q$. Since $p, q, r, s_0 \in \{0, 1\}$, we cannot have both $r > q$ and $s_0 > q$ (that would require $q = 0$ and $r = s_0 = 1$, contradicting $r + s_0 \le p + 0 \le 1$). Hence $\min(r, s_0) \le q$, leaving two cases:
- **Case 1 ($s_0 \le q$):** Since $c(e) = c'(e)$ for $e \neq e_0$ and $c'(e_0) - c(e_0) \ge 0$,
  $$\bigl(c(X \cap X') + c'(X \cup X')\bigr) - \bigl(c(X) + c'(X')\bigr) \;\le\; c(e_0)(r + s_0 - p - q) + \bigl(c'(e_0) - c(e_0)\bigr)(s_0 - q) \;\le\; 0.$$
  By optimality of $X$ in $N$ and $X'$ in $N'$, $X \cap X'$ is a minimum cut of $N$. Minimality of $X = X_{\min}$ yields $X \subseteq X \cap X'$, so $X_{\min} \subseteq X'_{\min}$.
- **Case 2 ($r \le q$):** Symmetrically,
  $$\bigl(c(X \cup X') + c'(X \cap X')\bigr) - \bigl(c(X) + c'(X')\bigr) \;\le\; c(e_0)(r + s_0 - p - q) + \bigl(c'(e_0) - c(e_0)\bigr)(r - q) \;\le\; 0.$$
  Hence $X \cap X'$ is a minimum cut of $N'$. Minimality of $X' = X'_{\min}$ yields $X' \subseteq X \cap X'$, so $X'_{\min} \subseteq X_{\min}$. $\square$

### Lemma 3 (Boundary Monotonicity in $M_1$ and $M_2$)

*For all integers $M_1, M_2 \ge 1$, pointwise on $V \times \{-M_1, \dots, M_2 - 1\}$:*
$$C_{\min}(M_1, M_2) \;\le\; C_{\min}(M_1 + 1, M_2) \qquad \text{and} \qquad C_{\min}(M_1, M_2 + 1) \;\le\; C_{\min}(M_1, M_2).$$

*Proof.*
1. **Left boundary ($M_1 \to M_1 + 1$):** Set $X := C_{\min}(M_1, M_2)$ and $Y := C_{\min}(M_1 + 1, M_2)$. Extend $X$ to layer $\theta = -M_1 - 1$ by setting $X_s(-M_1 - 1) := 1$ and $X_v(-M_1 - 1) := 0$ for all $v \in V \setminus \{s\}$. Then $X \wedge Y$ and $X \vee Y$ are valid cuts on $[-M_1, M_2]$ and $[-M_1 - 1, M_2]$, respectively. Compare
   $$\mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(X \wedge Y) + \mathrm{cap}^{\mathrm{disc}}_{[-M_1 - 1, M_2]}(X \vee Y) \quad \text{vs.} \quad \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(X) + \mathrm{cap}^{\mathrm{disc}}_{[-M_1 - 1, M_2]}(Y).$$
   - Every arc originating at $\theta \ge -M_1$ appears with identical capacity in both networks, so its LHS contribution is $\le$ its RHS contribution by pointwise submodularity.
   - Every arc $e = ((u, -M_1 - 1), (w, \theta'))$ originating at layer $-M_1 - 1$ contributes $0$ to $\mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}$. For its contribution to $\mathrm{cap}^{\mathrm{disc}}_{[-M_1 - 1, M_2]}$: if $u = s$, then $(X \vee Y)_s = Y_s = 1$, and $1 - (X \vee Y)_w(\theta') = (1 - X_w(\theta'))(1 - Y_w(\theta')) \le 1 - Y_w(\theta')$; if $u \neq s$, then $X_u(-M_1 - 1) = 0$, so $(X \vee Y)_u(-M_1 - 1) = Y_u(-M_1 - 1)$, and again $(X \vee Y)_u(1 - (X \vee Y)_w(\theta')) \le Y_u(1 - Y_w(\theta'))$.

   Hence LHS $\le$ RHS. By optimality of $X$ and $Y$, $X \wedge Y$ is optimal on $[-M_1, M_2]$, and minimality of $X = C_{\min}(M_1, M_2)$ gives $X \le X \wedge Y$, i.e. $X \le Y$ on $[-M_1, M_2]$.

2. **Right boundary ($M_2 \to M_2 + 1$):** Set $X := C_{\min}(M_1, M_2)$ and $Y := C_{\min}(M_1, M_2 + 1)$. Extend $X$ to layer $\theta = M_2$ by setting $X_v(M_2) := 1$ for all $v \in V$ (including $v = t$, matching the right-boundary condition $S_v(\Theta) = 1$ for $\Theta > M_2$; note that $X \wedge Y$ has $(X \wedge Y)_t(M_2) = 1 \cdot 0 = 0$ and $(X \wedge Y)_s(M_2) = 1 \cdot 1 = 1$, so $X \wedge Y$ is a valid cut on $[-M_1, M_2 + 1]$!). Compare
   $$\mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(X \vee Y) + \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2 + 1]}(X \wedge Y) \quad \text{vs.} \quad \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(X) + \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2 + 1]}(Y).$$
   - Every arc entering $\theta' \le M_2 - 1$ appears with identical capacity in both networks, so LHS $\le$ RHS by pointwise submodularity.
   - Every arc $e = ((u, \theta), (w, M_2))$ entering layer $M_2$ contributes $0$ to $\mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}$. For its contribution to $\mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2 + 1]}$: since $X_w(M_2) = 1$, we have $(X \wedge Y)_w(M_2) = Y_w(M_2)$, while $(X \wedge Y)_u(\theta) = X_u(\theta) Y_u(\theta) \le Y_u(\theta)$ (with equality when $\theta = M_2$, i.e. $\tau_e = 0$!). Hence $(X \wedge Y)_u(\theta)(1 - (X \wedge Y)_w(M_2)) \le Y_u(\theta)(1 - Y_w(M_2))$.

   Hence LHS $\le$ RHS. By optimality of $X$ and $Y$, $X \wedge Y$ is optimal on $[-M_1, M_2 + 1]$, and minimality of $Y = C_{\min}(M_1, M_2 + 1)$ gives $Y \le X \wedge Y$, i.e. $Y \le X$ on $[-M_1, M_2]$. $\square$

### Theorem 1 (Existence of a Globally Monotone Infinite-Time Minimum Cut)

*Every dynamic flow network with rational transit times and a single capacity change admits a minimum dynamic cut $S^*$ with infinite considered time (in the exact sense of `L345–L349`) in which each vertex changes partition at most once on $\mathbb{R}$ and all partition changes occur in the same direction (either all $\bar{S} \to S$ [$d = 0$], or all $S \to \bar{S}$ [$d = 1$]).*

*Proof.* Work in integer-scaled time ($\tau_e \in \mathbb{Z}_{\ge 0}$). By Lemma 3, for every fixed $M_2 \ge 1$ and every $(v, \theta) \in V \times \mathbb{Z}$, the binary sequence $M_1 \mapsto C_{\min}(M_1, M_2)_v(\theta)$ is non-decreasing, so its pointwise limit $C_{\min}(\infty, M_2)_v(\theta) := \lim_{M_1 \to \infty} C_{\min}(M_1, M_2)_v(\theta)$ exists and is attained for all sufficiently large $M_1$ on any finite set of vertices and times. By Lemma 3 again, $M_2 \mapsto C_{\min}(\infty, M_2)_v(\theta)$ is non-increasing, so the double limit
$$S^*_v(\theta) := \lim_{M_2 \to \infty} C_{\min}(\infty, M_2)_v(\theta) \in \{0, 1\} \qquad (v \in V,\; \theta \in \mathbb{Z})$$
exists, satisfies $S^*_s \equiv 1$ and $S^*_t \equiv 0$, and for every integer $H \ge 1$ there exist $M_2 \ge \max(H + 1, \tau_{\max} + 1)$ and $M_1 \ge H + 1$ such that:
1. $C_{\min}(M_1, M_2)$ agrees with $S^*$ on $B_H := V \times [-H - 1, H + 1]$, and
2. $C_{\min}(M_1 + 1, M_2 - 1)$ agrees with $S^*$ on $B_H$.

(Indeed, because $B_H$ is finite, there exists $M_2^{(0)} \ge \max(H + 2, \tau_{\max} + 2)$ such that $C_{\min}(\infty, m_2)|_{B_H} = S^*|_{B_H}$ for all $m_2 \ge M_2^{(0)}$; picking $M_2 := M_2^{(0)} + 1$ ensures both $M_2$ and $M_2 - 1$ lie in this range, and then picking $M_1 \ge H + 1$ large enough satisfies (1) and (2) simultaneously.)

Now fix such a pair $(M_1, M_2)$ and consider the shifted network $N' := G'_{[-M_1, M_2]}$ on $V \times \{-M_1, \dots, M_2 - 1\}$ identical to $N := G_{[-M_1, M_2]}$ except that $e^*$ switches capacity from $u_1$ to $u_2$ at $\theta = +1$ rather than $\theta = 0$.
- $N$ and $N'$ differ on **at most one single arc**, namely $e_0 = ((a, 0), (b, \tau_{e^*}))$ (whose capacity changes from $u_2$ in $N$ to $u_1$ in $N'$).
- Shifting the time index by $+1$ is an isomorphism $G_{[-M_1 - 1, M_2 - 1]} \xrightarrow{\sim} N'$, so the unique pointwise-minimal minimum cut of $N'$ is $X'_v(\theta) = C_{\min}(M_1 + 1, M_2 - 1)_v(\theta - 1)$.

By Lemma 2 applied to $N$ and $N'$, either $C_{\min}(M_1, M_2)_v(\theta) \le C_{\min}(M_1 + 1, M_2 - 1)_v(\theta - 1)$ for all $(v, \theta) \in V \times [-M_1, M_2 - 1]$, or the reverse inequality holds everywhere. Restricting to $V \times [-H, H]$ yields that for every integer $H \ge 1$, either
$$\text{(i)}\;\; S^*_v(\theta) \le S^*_v(\theta - 1) \;\;\forall\, (v, \theta) \in V \times [-H, H], \qquad\text{or}\qquad \text{(ii)}\;\; S^*_v(\theta - 1) \le S^*_v(\theta) \;\;\forall\, (v, \theta) \in V \times [-H, H].$$
At least one of (i) or (ii) holds for infinitely many $H \ge 1$, hence on all of $V \times \mathbb{Z}$.
- If (ii) holds on $V \times \mathbb{Z}$, then every $S^*_v$ is non-decreasing ($d = 0$, changing $0 \to 1$ at most once).
- If (i) holds on $V \times \mathbb{Z}$, then every $S^*_v$ is non-increasing ($d = 1$, changing $1 \to 0$ at most once).

Since $V$ is finite, $S^*$ has at most $n - 2$ total breakpoints on $\mathbb{Z}$, so its piecewise-constant continuous extension $S^*_v(\Theta) := S^*_v(\lfloor \Theta \rfloor)$ is constant outside some finite interval $I = [-L, L]$. For every $J = [-H, H] \supset I$, the window $K = [-M_1, M_2]$ above has the optimal continuous cut $C_{\min}(M_1, M_2)$ (Lemma 1) agreeing with $S^*$ on $J$. Thus $S^*$ is a globally monotone minimum dynamic cut with infinite considered time. $\square$

---

## 3. Exact Three-Zone Decomposition and Renormalized Objective $J_0$

Return to the original unscaled rational transit times $\tau_e \in \mathbb{Q}_{\ge 0}$, and set $\tau_{\max} := \max_{e \in E} \tau_e$ (or $0$ if $E = \emptyset$).

For any static $s$-$t$ cut $S^- \in \mathcal{M}_1$ of $G^{(1)}$ and any static $s$-$t$ cut $S^+ \in \mathcal{M}_2$ of $G^{(2)}$, define the static left and right boundary-transient values:
$$\mathrm{Left}(S^-) := \inf_{\substack{\pi^- \in \mathbb{R}_{\ge 0}^{S^-} \\ \pi^-_s = 0}} \left[ -\sum_{\substack{e=(u,v)\in E \\ u \in S^-,\, v \notin S^-}} u_e^{(1)} \pi^-_u \;+\; \sum_{\substack{e=(u,v)\in E \\ u, v \in S^-}} u_e^{(1)} \max\bigl(0,\, \pi^-_v - \pi^-_u - \tau_e\bigr) \right],$$
$$\mathrm{Right}(S^+) := \inf_{\substack{\pi^+ \in \mathbb{R}_{\ge 0}^{\bar{S}^+} \\ \pi^+_t = 0}} \left[ -\sum_{\substack{e=(u,v)\in E \\ u \in S^+,\, v \notin S^+}} u_e^{(2)} (\pi^+_v + \tau_e) \;+\; \sum_{\substack{e=(u,v)\in E \\ u, v \notin S^+}} u_e^{(2)} \max\bigl(0,\, \pi^+_u - \pi^+_v - \tau_e\bigr) \right],$$
where $u_e^{(1)}, u_e^{(2)}$ denote capacities in $G^{(1)}, G^{(2)}$. For any dynamic cut $S : V \times \mathbb{R} \to \{0, 1\}$ that is constant $= S^- \in \mathcal{M}_1$ on $(-\infty, -L]$ and constant $= S^+ \in \mathcal{M}_2$ on $[L, +\infty)$, define its **renormalized middle transition cost** and **total renormalized infinite-horizon objective**:
$$\mathrm{Mid}_0(S) := \int_{-\infty}^{0} \Bigl(\sum_{e=(v,w)\in E} u_e^{(1)} S_v(\Theta)\bigl(1 - S_w(\Theta + \tau_e)\bigr) - F_1\Bigr)\, d\Theta + \int_{0}^{+\infty} \Bigl(\sum_{e=(v,w)\in E} u_e^{(2)} S_v(\Theta)\bigl(1 - S_w(\Theta + \tau_e)\bigr) - F_2\Bigr)\, d\Theta,$$
$$J_0(S) := \mathrm{Left}(S^-) + \mathrm{Mid}_0(S) + \mathrm{Right}(S^+).$$
*(Note that both integrands vanish identically outside $[-L - \tau_{\max}, L]$, so $\mathrm{Mid}_0(S)$ is a finite well-defined integral.)*

### Lemma 4 (Three-Zone Separation and Exact Characterization of Optimal Infinite-Time Cuts)

*1. For every $S^- \in \mathcal{M}_1$ and $S^+ \in \mathcal{M}_2$, the infima defining $\mathrm{Left}(S^-)$ and $\mathrm{Right}(S^+)$ are finite and attained at optimal potentials with $\pi^-_v \in [0, (n - 1)\tau_{\max}]$ and $\pi^+_v \in [0, (n - 1)\tau_{\max}]$. Moreover, for any $H \ge 0$, the minimum of $\mathrm{cap}_{\mathrm{left}}(C) := \int_{-M_1}^{-H} \sum_{e=(v,w)} u_e^{(1)} C_v(\Theta)(1 - C_w(\Theta + \tau_e))\, d\Theta$ over all measurable cuts $C$ agreeing with $S^-$ on $[-H - \tau_{\max}, -H + \tau_{\max}]$ is exactly $F_1(M_1 - H) + \mathrm{Left}(S^-)$ whenever $M_1 - H \ge n\tau_{\max} + 1$; symmetrically, the minimum of $\mathrm{cap}_{\mathrm{right}}(C) := \int_{H}^{M_2} \sum_{e=(v,w)} u_e^{(2)} C_v(\Theta)(1 - C_w(\Theta + \tau_e))\, d\Theta$ over all measurable cuts $C$ agreeing with $S^+$ on $[H, H + \tau_{\max}]$ is exactly $F_2(M_2 - H) + \mathrm{Right}(S^+)$ whenever $M_2 - H \ge (n + 2)\tau_{\max} + 1$.*

*2. If $S^*$ is any minimum dynamic cut with infinite considered time (constant $= S^-$ on $(-\infty, -L]$ and $= S^+$ on $[L, +\infty)$), then $S^- \in \mathcal{M}_1$, $S^+ \in \mathcal{M}_2$, and for every sufficiently large $H$ and matching window $K = [-M_1, M_2]$ on which an optimal cut agrees with $S^*$ on $[-H - \tau_{\max}, H + \tau_{\max}]$,*
$$\mathrm{OPT}(K) = F_1 M_1 + F_2 M_2 + J_0(S^*).$$
*Conversely, if $S_{\mathrm{alg}}$ minimizes $J_0(S)$ over all monotone ($d \in \{0, 1\}$) dynamic cuts with asymptotics $(S^-, S^+) \in \mathcal{M}_1 \times \mathcal{M}_2$, then $S_{\mathrm{alg}}$ is a minimum dynamic cut with infinite considered time.*

*Proof.*
1. **Duality, potential bound, and exact zone optimality for $\mathrm{Left}(S^-)$ and $\mathrm{Right}(S^+)$.** Fix $S^- \in \mathcal{M}_1$ and let $f^*$ be any static maximum $s$-$t$ flow in $G^{(1)}$ (of value $F_1$). Because $S^-$ is a static minimum cut of $G^{(1)}$, $f^*$ saturates every $e \in \delta^+(S^-)$ and sends $0$ on every $e \in \delta^-(S^-)$. Restricting $f^*$ to edges inside $S^-$ yields a feasible static flow $x$ in $G^{(1)}[S^-]$ with net inflow $\mathrm{in}_x(v) - \mathrm{out}_x(v) = d_v := \sum_{e \in \delta^+(v) \cap \delta^+(S^-)} u_e^{(1)}$ at every $v \in S^- \setminus \{s\}$ and $0 \le x_e \le u_e^{(1)}$. By Section 4.1, $\mathrm{Left}(S^-)$ is bounded below and dualizes to $-\min_x \sum_{e \in E(S^-)} \tau_e x_e$ over flows in $G^{(1)}[S^-]$ with $\mathrm{in}_x(v) - \mathrm{out}_x(v) \ge d_v$ ($v \in S^- \setminus \{s\}$). Because $\tau_e \ge 0$, reducing any excess inflow along backward flow paths to $s$ and removing any directed cycles preserves or decreases $\sum \tau_e x_e$, so there is an acyclic optimal flow $x^*$ with exact balance $\mathrm{in}_{x^*}(v) - \mathrm{out}_{x^*}(v) = d_v$ for all $v \in S^- \setminus \{s\}$. Every basic optimal primal potential $\pi^-$ is determined by a spanning forest of tight constraints ($\pi^-_v - \pi^-_u = \tau_e$ or $\pi^-_v = 0$) rooted at $0$-valued pins, giving $\pi^-_v \in [0, (n - 1)\tau_{\max}]$.

   On $[-M_1, -H]$ with $M_1 - H \ge n\tau_{\max} + 1$, the monotone cut $C_v(\Theta) := \mathbf{1}[v \in S^- \land \Theta \ge -M_1 + \pi^-_v]$ agrees with $S^-$ on $[-H - \tau_{\max}, -H + \tau_{\max}]$ and attains $\mathrm{cap}_{\mathrm{left}}(C) = F_1(M_1 - H) + \mathrm{Left}(S^-)$. For the matching lower bound, let $C$ be any measurable cut agreeing with $S^-$ on $[-H - \tau_{\max}, -H + \tau_{\max}]$. By pointwise submodularity of $a(1 - b)$,
   $$\mathrm{cap}_{\mathrm{left}}(C \wedge S^-) + \mathrm{cap}_{\mathrm{left}}(C \vee S^-) \;\le\; \mathrm{cap}_{\mathrm{left}}(C) + \mathrm{cap}_{\mathrm{left}}(S^-) = \mathrm{cap}_{\mathrm{left}}(C) + F_1(M_1 - H).$$
   Set $D := C \vee S^-$ (so $D \equiv 1$ on $S^- \times [-M_1, -H]$ and $D = S^-$ on $[-H - \tau_{\max}, -H + \tau_{\max}]$). Decompose $f^*|_{\delta^+(S^-) \cup E(\bar{S}^-)}$ (removing any cycles in $\bar{S}^-$) into simple directed paths $Q = (u_0, e_0, w_1, e_1, \dots, e_r, t)$ with $e_0 \in \delta^+(S^-)$, carrying flows $f_Q > 0$ summing to $F_1$. (If $\tau_{\max} = 0$, every time slice $\Theta$ is independent and $\mathrm{cap}_{\mathrm{left}}(D) \ge F_1(M_1 - H)$ immediately.) For $\tau_{\max} > 0$, each path $Q$ and departure time $\Theta \in [-M_1, -H)$ define arrival times $t_0(\Theta) = \Theta$ and $t_j(\Theta) = \Theta + \sum_{i=0}^{j-1} \tau_{e_i}$. Because each step satisfies $\tau_{e_i} \le \tau_{\max}$, the trajectory cannot jump over $[-H - \tau_{\max}, -H + \tau_{\max}]$: letting $j^* \ge 1$ be the first index with either $j^* = r + 1$ (reaching $t$, where $D_t = 0$) or $t_{j^*}(\Theta) \in [-H - \tau_{\max}, -H + \tau_{\max}]$ (where $D_{w_{j^*}} = S^-_{w_{j^*}} = 0$), every preceding edge $e_0, \dots, e_{j^*-1}$ departs in $[-M_1, -H)$ and at least one is cut by $D$. Integrating over $\Theta \in [-M_1, -H)$ and summing $f_Q$ (using $\sum_{Q \ni e} f_Q \le u_e^{(1)}$ and the translation $t_i(\Theta) \in [-M_1, -H)$) gives $\mathrm{cap}_{\mathrm{left}}(D) \ge F_1(M_1 - H)$, hence $\mathrm{cap}_{\mathrm{left}}(C \wedge S^-) \le \mathrm{cap}_{\mathrm{left}}(C)$. Now $C' := C \wedge S^-$ vanishes identically on $\bar{S}^- \times [-M_1, -H + \tau_{\max}]$. Decomposing the acyclic optimal flow $x^*$ plus saturated cut edges $\delta^+(S^-)$ into simple paths $P = (s = v_0, e_1, \dots, e_k, v_k, e_{k+1}, w)$ with $v_i \in S^-$, $e_{k+1} \in \delta^+(S^-)$, flow $f_P > 0$ summing to $F_1$, and internal transit time $\tau(P) = \sum_{j=1}^k \tau_{e_j} \le (n - 1)\tau_{\max} < M_1 - H$, every departure $\Theta \in [-M_1, -H - \tau(P))$ starts at $C'_s(\Theta) = 1$, stays within $[-M_1, -H)$ at every edge departure, and ends at $C'_w = 0$. Integrating over $[-M_1, -H - \tau(P))$ and summing $f_P$ yields
   $$\mathrm{cap}_{\mathrm{left}}(C) \;\ge\; \mathrm{cap}_{\mathrm{left}}(C') \;\ge\; \sum_P f_P\bigl(M_1 - H - \tau(P)\bigr) = F_1(M_1 - H) - \sum_{e \in E(S^-)} \tau_e x^*_e = F_1(M_1 - H) + \mathrm{Left}(S^-).$$

   The proof for $\mathrm{Right}(S^+)$ is completely symmetric: for any cut $C$ agreeing with $S^+$ on $[H, H + \tau_{\max}]$ (with $M_2 - H \ge (n + 2)\tau_{\max} + 1$), pointwise submodularity with static $S^+$ (which satisfies $\mathrm{cap}_{\mathrm{right}}(S^+) = F_2(M_2 - H) - \sum_{e \in \delta^+(S^+)} u_e^{(2)} \tau_e$) gives $\mathrm{cap}_{\mathrm{right}}(C \vee S^+) + \mathrm{cap}_{\mathrm{right}}(C \wedge S^+) \le \mathrm{cap}_{\mathrm{right}}(C) + \mathrm{cap}_{\mathrm{right}}(S^+)$. Decomposing a static max-flow of $G^{(2)}$ on $S^+ \cup \delta^+(S^+)$ and walking backward from cut-edge departures $\Theta \in [H, M_2 - \tau_{e_{r+1}})$ into $[H, H + \tau_{\max}]$ (or $s$) proves $\mathrm{cap}_{\mathrm{right}}(C \wedge S^+) \ge \mathrm{cap}_{\mathrm{right}}(S^+)$, hence $\mathrm{cap}_{\mathrm{right}}(C \vee S^+) \le \mathrm{cap}_{\mathrm{right}}(C)$. Finally, decomposing an acyclic optimal dual flow $y^*$ in $G^{(2)}[\bar{S}^+]$ (minimizing $\sum_{e \in E(\bar{S}^+)} \tau_e y_e$ with net outflow $\sum_{e \in \delta^-(v) \cap \delta^+(S^+)} u_e^{(2)}$ at $v \in \bar{S}^+ \setminus \{t\}$) plus $\delta^+(S^+)$ into simple paths $P$ to $t$ of transit time $\tau(P) \le n\tau_{\max} < M_2 - H$ and integrating over $[H, M_2 - \tau(P))$ gives $\mathrm{cap}_{\mathrm{right}}(C) \ge \mathrm{cap}_{\mathrm{right}}(C \vee S^+) \ge F_2(M_2 - H) + \mathrm{Right}(S^+)$, matched by $C_v(\Theta) := \mathbf{1}[v \in S^+ \lor \Theta \ge M_2 - \pi^+_v]$.

2. **Three-zone identity and converse.** Suppose $S^*$ agrees with an optimal cut $C^*$ on $K = [-M_1, M_2]$ over $[-H - \tau_{\max}, H + \tau_{\max}]$ with $H \ge L + \tau_{\max}$ and $M_1, M_2 \ge H + (n + 2)\tau_{\max} + 1$. If $\mathrm{cap}_{G^{(1)}}(S^-) > F_1$, replacing $C^*$ on $[-H + \tau_{\max}, -L - \tau_{\max}]$ by any static min-cut $S_1 \in \mathcal{M}_1$ would strictly decrease $\mathrm{cap}_K(C^*)$ for sufficiently large $H$ (saving $(H - L - 2\tau_{\max})(\mathrm{cap}_{G^{(1)}}(S^-) - F_1)$ at $O(1)$ splice cost), contradicting optimality of $C^*$; hence $S^- \in \mathcal{M}_1$, and symmetrically $S^+ \in \mathcal{M}_2$. Because $C^*$ equals $S^-$ on $[-H - \tau_{\max}, -H + \tau_{\max}]$ and $S^+$ on $[H, H + \tau_{\max}]$, $\mathrm{cap}_K(C^*)$ decomposes identically into the sum of three independent minimizations over $[-M_1, -H]$, $[-H, H]$, and $[H, M_2]$:
   $$\mathrm{OPT}(K) = \bigl(F_1(M_1 - H) + \mathrm{Left}(S^-)\bigr) + \bigl(F_1 H + F_2 H + \mathrm{Mid}_0(S^*)\bigr) + \bigl(F_2(M_2 - H) + \mathrm{Right}(S^+)\bigr) = F_1 M_1 + F_2 M_2 + J_0(S^*).$$
   For the converse, let $S^*$ be the monotone infinite-time minimum cut from Theorem 1, and let $S_{\mathrm{alg}}$ minimize $J_0$ over all monotone cuts with asymptotics in $\mathcal{M}_1 \times \mathcal{M}_2$ (so $J_0(S_{\mathrm{alg}}) \le J_0(S^*)$). Let $I_{\mathrm{alg}} = [-L', L']$ contain all breakpoints of $S_{\mathrm{alg}}$ and $S^*$. For any larger interval $J = [-H, H] \supset I_{\mathrm{alg}}$ (with $H \ge L' + \tau_{\max}$), pick $K = [-M_1, M_2]$ (with $M_1, M_2 \ge H + (n + 2)\tau_{\max} + 1$) such that $\mathrm{OPT}(K) = F_1 M_1 + F_2 M_2 + J_0(S^*)$. Extending $S_{\mathrm{alg}}|_J$ to $K$ by the optimal left transient for $S^-_{\mathrm{alg}}$ on $[-M_1, -H]$ and the optimal right transient for $S^+_{\mathrm{alg}}$ on $[H, M_2]$ yields a valid dynamic cut $C_{\mathrm{alg}}$ on $K$ agreeing with $S_{\mathrm{alg}}$ on $J$ with
   $$\mathrm{cap}_K(C_{\mathrm{alg}}) = F_1 M_1 + F_2 M_2 + J_0(S_{\mathrm{alg}}) \;\le\; F_1 M_1 + F_2 M_2 + J_0(S^*) = \mathrm{OPT}(K).$$
   Thus $C_{\mathrm{alg}}$ is optimal on $K$, proving that $S_{\mathrm{alg}}$ is a minimum dynamic cut with infinite considered time. $\square$

---

## 4. Strongly Polynomial Algorithm for Direction $d = 0$ (2-Phase Symbolic-$M$ Minimum-Cost Flows)

### 4.1 General Difference-Constraint LP / Minimum-Cost Flow Duality

Every LP arising in Sections 4 and 5 has the exact **difference-constraint form** on variables $x_0 = 0, x_1, \dots, x_q \in \mathbb{R}$ and $z_a \ge 0$ ($a \in A$):
$$\min_{x, z \ge 0} \quad \sum_{v = 1}^{q} b_v x_v + \sum_{a \in A} c_a z_a \qquad \text{s.t.} \qquad x_v - x_u - z_a \le d_a \quad \forall\, a = (u, v) \in A, \quad x_0 = 0,$$
where $c_a \in \mathbb{Q}_{\ge 0} \cup \{+\infty\}$ ($c_a = +\infty$ encodes a hard constraint $z_a = 0$, i.e. $x_v - x_u \le d_a$). Setting $b_0 := -\sum_{v=1}^q b_v$ (so $\sum_{v=0}^q b_v = 0$), introducing dual variables $f_a \ge 0$ for each constraint gives the exact Lagrangian dual:
$$-\min_{f} \sum_{a \in A} d_a f_a \qquad \text{s.t.} \qquad 0 \le f_a \le c_a \;(\forall\, a \in A), \quad \sum_{a \in \delta^+(v)} f_a - \sum_{a \in \delta^-(v)} f_a = b_v \;(\forall\, v \in \{0, \dots, q\}).$$
This is a static minimum-cost circulation/flow problem with arbitrary signed rational arc costs $d_a$, solvable in **strongly polynomial time** (independent of the bit-lengths of $b_v, c_a, d_a$) by Tardos's algorithm (1985, *Combinatorica* **5**(3):247–255, DOI `10.1007/BF02579369`), which also returns optimal primal potentials $x_v$ via shortest paths in the residual network (whenever the hard constraints contain no negative-cost cycle, checked in $O(q|A|)$ by Bellman–Ford).

### 4.2 Exact 2-Phase Symbolic-$M$ Formulation for $d = 0$

In a $d = 0$ dynamic cut, the left boundary transient ($\bar{S} \to S$), middle transition ($\bar{S} \to S$), and right boundary transient ($\bar{S} \to S$) all move in the **same** direction $0 \to 1$. Hence on $[-M, M]$ (treating $M > 0$ as a **symbolic** asymptotic parameter $M \to +\infty$, requiring **no** numeric choice of $M$), every $d = 0$ cut with its optimal boundary transients has a single transition time $\alpha_v \in [-M, M]$ per vertex:
$$C_v(\Theta) := \mathbf{1}[\Theta \ge \alpha_v] \quad (\Theta \in [-M, M]), \qquad \alpha_s = -M, \quad \alpha_t = +M.$$
An edge $e = (v, w)$ contributes at $\Theta \in [-M, M]$ if and only if $\Theta \in [\alpha_v, \alpha_w - \tau_e)$ (automatically incorporating $C_w(\Theta + \tau_e) = 1$ for $\Theta + \tau_e > M$ because $\alpha_w \le M$). Thus:
- Every non-star edge $e = (v, w) \neq e^*$ contributes $u_e \max(0,\, \alpha_w - \alpha_v - \tau_e)$.
- Splitting $[\alpha_a, \alpha_b - \tau_{e^*})$ at $\Theta = 0$ into four linear regions indexed by $(r_a, r_b) \in \{0, 1\}^2$ — where $r_a = 0 \iff \alpha_a \le 0$ ($r_a = 1 \iff \alpha_a \ge 0$) and $r_b = 0 \iff \alpha_b - \tau_{e^*} \le 0$ ($r_b = 1 \iff \alpha_b - \tau_{e^*} \ge 0$) — the star edge $e^* = (a, b)$ contributes:
  - $(0, 0)$: $u_1 \max(0,\, \alpha_b - \alpha_a - \tau_{e^*})$;
  - $(1, 1)$: $u_2 \max(0,\, \alpha_b - \alpha_a - \tau_{e^*})$;
  - $(1, 0)$: $0$ (since $\alpha_b - \tau_{e^*} \le 0 \le \alpha_a$);
  - $(0, 1)$: $-u_1 \alpha_a + u_2 (\alpha_b - \tau_{e^*})$.

In each branch $(r_a, r_b)$, the hard constraints (box bounds $\alpha_s = -M$, $\alpha_t = +M$, $-M \le \alpha_v \le M$ plus the two sign constraints on $a, b$) and soft edge constraints have the difference-constraint form of Section 4.1 with right-hand sides affine in $M$:
$$d_a(M) = d_a^{(1)} M + d_a^{(0)}, \qquad d_a^{(1)} \in \{-1, 0, +1\}, \quad d_a^{(0)} \in \mathbb{Q},$$
where $d_a^{(1)} = -1$ on $(0, s)$ and $(t, 0)$, $d_a^{(1)} = +1$ on $(s, 0)$, $(0, t)$, and $(0, v), (v, 0)$ ($v \notin \{s, t\}$), and $d_a^{(1)} = 0$ on all graph-edge and sign-constraint arcs. Notice that the dual feasible flow polytope $\mathcal{F}$ is completely **independent** of $M$.

We first check in $O(n^2)$ whether the hard constraints contain a negative cycle under the lexicographic cost $(d^{(1)}, d^{(0)})$ (which rejects infeasible cases such as $a = t$ with $r_a = 0$, $a = s$ with $r_a = 1$, $b = t$ with $r_b = 0$, $b = s$ with $r_b = 1$, or $a = b$ with $(r_a, r_b) = (0, 1)$ and $\tau_{e^*} > 0$). For each feasible branch, a flow $f \in \mathcal{F}$ minimizes $\sum_{a \in A} (d_a^{(1)} M + d_a^{(0)}) f_a$ for all sufficiently large $M$ if and only if $f$ minimizes $\sum_a d_a^{(0)} f_a$ over the Phase-1 optimal face $\mathcal{F}^* := \arg\min_{f' \in \mathcal{F}} \sum_a d_a^{(1)} f'_a$, which we solve in **two standard strongly polynomial MCF phases**:

1. **Phase 1 (Exact leading $M$-coefficient):** Solve $\min_{f \in \mathcal{F}} \sum_{a \in A} d_a^{(1)} f_a$ by Tardos's algorithm (1985), obtaining an optimal flow $f^{(1)}$ and shortest-path residual potentials $x^{(1)} \in \mathbb{Z}^{n+1}$ (with $x^{(1)}_0 = 0$). Because every $d_a^{(1)} \in \{-1, 0, +1\}$ is integral and every variable obeys the hard box $-1 \le x^{(1)}_v \le +1$, we automatically have $x^{(1)}_v \in \{-1, 0, +1\}$ for all $v \in V$. Set $K(r_a, r_b) := -\sum_a d_a^{(1)} f^{(1)}_a$ and compute reduced costs $\bar{d}_a^{(1)} := d_a^{(1)} + x^{(1)}_u - x^{(1)}_v$ for each $a = (u, v) \in A$. For every $f \in \mathcal{F}$, conservation gives
   $$\sum_{a \in A} d_a^{(1)}\bigl(f_a - f^{(1)}_a\bigr) = \sum_{\bar{d}_a^{(1)} > 0} \bar{d}_a^{(1)} f_a + \sum_{\bar{d}_a^{(1)} < 0} \bigl(-\bar{d}_a^{(1)}\bigr)(c_a - f_a) \;\ge\; 0,$$
   so $f \in \mathcal{F}^*$ if and only if $f_a = 0$ whenever $\bar{d}_a^{(1)} > 0$ and $f_a = c_a$ whenever $\bar{d}_a^{(1)} < 0$ (hard arcs have $c_a = +\infty$ and necessarily $\bar{d}_a^{(1)} \ge 0$). Moreover, $K(r_a, r_b) \ge F_1 + F_2$ always, with equality if and only if branch $(r_a, r_b)$ admits a $d = 0$ cut with asymptotic partitions $(S^-, S^+) \in \mathcal{M}_1 \times \mathcal{M}_2$. If $K(r_a, r_b) > F_1 + F_2$, this branch is asymptotically suboptimal by $\Omega(M)$ and skipped.

2. **Phase 2 (Exact $O(1)$ renormalized value $J_0$):** Whenever $K(r_a, r_b) = F_1 + F_2$, restrict to the face $\mathcal{F}^*$ by deleting all arcs with $\bar{d}_a^{(1)} > 0$, fixing all arcs with $\bar{d}_a^{(1)} < 0$ to flow $c_a$ (adjusting node supplies and recording their constant cost $\sum_{\bar{d}_a^{(1)} < 0} d_a^{(0)} c_a$), and solving $\min_{f \in \mathcal{F}^*} \sum_{\bar{d}_a^{(1)} = 0} d_a^{(0)} f_a$ via a second call to Tardos's algorithm (1985), returning optimal residual potentials $x^{(2)} \in \mathbb{Q}^{n+1}$ ($x^{(2)}_0 = 0$).

For every sufficiently large $M$, setting $\alpha_v(M) := x^{(1)}_v M + x^{(2)}_v$ satisfies all primal constraints and exact complementary slackness with the Phase-2 optimal flow $f^{(2)}$ on every arc $a \in A$ (strictly positive reduced cost $\bar{d}_a^{(1)} M + O(1) > 0$ when $\bar{d}_a^{(1)} > 0$, strictly negative when $\bar{d}_a^{(1)} < 0$, and exact Phase-2 reduced cost $\bar{d}_a^{(0)}$ when $\bar{d}_a^{(1)} = 0$). Decoding $S^- := \{v \in V : x^{(1)}_v = -1\}$, $S^+ := \{v \in V : x^{(1)}_v \le 0\}$, and middle transition times $\alpha^*_v := x^{(2)}_v$ for $v \in S^+ \setminus S^- = \{v : x^{(1)}_v = 0\}$ yields exact asymptotic capacity $\mathrm{cap}_{G^{(1)}}(S^-) + \mathrm{cap}_{G^{(2)}}(S^+) = K(r_a, r_b) = F_1 + F_2$ (forcing $S^- \in \mathcal{M}_1$, $S^+ \in \mathcal{M}_2$, $S^- \subseteq S^+$ even for arbitrarily small rational cut gaps!) and exact renormalized value $J_0$. Taking the minimum over all branches with $K(r_a, r_b) = F_1 + F_2$ yields $\mathrm{OPT}_{d=0}$ and an optimal $d = 0$ cut $S_0$ (or certifies $\mathcal{L}_0 := \{(S^-, S^+) \in \mathcal{M}_1 \times \mathcal{M}_2 : S^- \subseteq S^+\} = \emptyset$, setting $\mathrm{OPT}_{d=0} := +\infty$).

---

## 5. Strongly Polynomial Algorithm for Direction $d = 1$ (Birkhoff Lattice SFM)

In a $d = 1$ dynamic cut, the asymptotic static min-cuts satisfy $S^+ \subseteq S^-$. Define the ring family (finite distributive lattice)
$$\mathcal{L} := \bigl\{ (S^-, S^+) \in \mathcal{M}_1 \times \mathcal{M}_2 \;\big|\; S^+ \subseteq S^- \bigr\}$$
ordered coordinatewise: $(A^-, A^+) \preceq (B^-, B^+) \iff A^- \subseteq B^- \land A^+ \subseteq B^+$, with meet $(A^- \cap B^-, A^+ \cap B^+)$ and join $(A^- \cup B^-, A^+ \cup B^+)$.

### Proposition 1 (Compact $\le 2n$-Element Birkhoff Representation of $\mathcal{L}$)

*In $O(n m + n^2)$ strongly polynomial time, we can decide whether $\mathcal{L} = \emptyset$, and when $\mathcal{L} \neq \emptyset$ construct a finite poset $\mathcal{P}$ of size $|\mathcal{P}| \le 2n - 4$ whose order ideals (closed subsets) are in exact order-preserving bijection with $\mathcal{L}$.*

*Proof.* Compute one static maximum $s$-$t$ flow $f^{(1)}$ in $G^{(1)}$ and one static maximum $s$-$t$ flow $f^{(2)}$ in $G^{(2)}$ (strongly polynomial, e.g. Dinic/Edmonds–Karp), and form their residual digraphs $R_1, R_2$ on $V$ (containing arc $(u, v)$ whenever $u_e - f_e > 0$ for $e = (u, v)$, or $f_e > 0$ for $e = (v, u)$). By the classic characterization of Picard and Queyranne (1980, *Math. Program. Study* **13**:8–16, DOI `10.1007/BFb0120902`; 1982, *Math. Program.* **22**:121, DOI `10.1007/BF01581031`), an $s$-$t$ cut $S \subseteq V$ belongs to $\mathcal{M}_i$ ($i \in \{1, 2\}$) if and only if $f^{(i)}$ saturates every arc in $\delta^+(S)$ and sends $0$ on every arc in $\delta^-(S)$, which holds if and only if $S$ is closed under outgoing arcs of $R_i$ (i.e. $(u, v) \in R_i \land u \in S \implies v \in S$).

Form the combined digraph $D$ on the disjoint union $V^{(1)} \sqcup V^{(2)}$ ($2n$ vertices, where $v^{(1)}$ encodes $v \in S^-$ and $v^{(2)}$ encodes $v \in S^+$):
- include all arcs of $R_1$ on $V^{(1)}$ and all arcs of $R_2$ on $V^{(2)}$;
- for every $v \in V$, add the directed arc $v^{(2)} \longrightarrow v^{(1)}$.

Then a subset $U = S^- \sqcup S^+ \subseteq V^{(1)} \sqcup V^{(2)}$ containing $\{s^{(1)}, s^{(2)}\}$ and excluding $\{t^{(1)}, t^{(2)}\}$ is closed under outgoing arcs of $D$ if and only if $S^- \in \mathcal{M}_1$, $S^+ \in \mathcal{M}_2$, and $\forall v \in V,\, v \in S^+ \implies v \in S^-$ (i.e. $(S^-, S^+) \in \mathcal{L}$).

Let $I_{\mathrm{in}}$ be the set of vertices reachable from $\{s^{(1)}, s^{(2)}\}$ in $D$, and $I_{\mathrm{out}}$ the set of vertices that can reach $\{t^{(1)}, t^{(2)}\}$ in $D$. Then $\mathcal{L} = \emptyset \iff I_{\mathrm{in}} \cap I_{\mathrm{out}} \neq \emptyset$. When $I_{\mathrm{in}} \cap I_{\mathrm{out}} = \emptyset$, contracting the strongly connected components of $D \setminus (I_{\mathrm{in}} \cup I_{\mathrm{out}})$ yields a DAG (poset $\mathcal{P}$) on at most $2n - 4$ elements (since $s^{(1)}, s^{(2)} \in I_{\mathrm{in}}$ and $t^{(1)}, t^{(2)} \in I_{\mathrm{out}}$ are removed) whose closed subsets are in exact order-preserving bijection with $\mathcal{L}$. $\square$

### Proposition 2 (Exact 6-MCF Value Oracle for $f(S^-, S^+)$)

*For every $(S^-, S^+) \in \mathcal{L}$, define*
$$f(S^-, S^+) := \inf_{\beta \in \mathbb{R}^{S^- \setminus S^+}} J_0\bigl(S_{\beta}\bigr) = \mathrm{Left}(S^-) + \mathrm{Mid}_0^*(S^-, S^+) + \mathrm{Right}(S^+),$$
*where $S_{\beta}(v, \Theta) := 1$ if $v \in S^+$, $0$ if $v \notin S^-$, and $\mathbf{1}[\Theta < \beta_v]$ if $v \in S^- \setminus S^+$. Then $f(S^-, S^+)$ is finite, attained at transition times $\beta_v \in [-(n - 1)\tau_{\max}, n\tau_{\max}]$, and computable in strongly polynomial time by at most **six** static minimum-cost flow problems.*

*Proof.* Set $V_0 := S^- \setminus S^+$. By Lemma 4(1), $\mathrm{Left}(S^-)$ and $\mathrm{Right}(S^+)$ are each solved by **one** static minimum-cost flow problem (on $|S^-|$ and $|\bar{S}^+|$ vertices, respectively). For $\mathrm{Mid}_0(S_\beta)$, integrate edge-by-edge on $[-H, H]$ ($H > \max_v |\beta_v| + \tau_{\max}$) and subtract the static asymptotics $F_1 H + F_2 H = \sum_{e \in \delta^+(S^-)} u_e^{(1)} H + \sum_{e \in \delta^+(S^+)} u_e^{(2)} H$; $H$ cancels identically, leaving:
- **Non-star edges $e = (u, v) \neq e^*$:**
  - $u \notin S^-$ or $v \in S^+$ or ($u \in S^+, v \notin S^-$): renormalized contribution is $0$.
  - $u \in V_0, v \notin S^-$: $+u_e \beta_u$.
  - $u \in S^+, v \in V_0$: $-u_e \beta_v + u_e \tau_e$.
  - $u, v \in V_0$: $u_e \max(0,\, \beta_u - \beta_v + \tau_e)$ (note: for a self-loop $u = v \in V_0$, this simplifies to the constant $u_e \tau_e$).
- **Star edge $e^* = (a, b)$:** Branch on $(r_a, r_b) \in \{0, 1\}^2$, where $r_a = 0 \iff \beta_a \le 0$ ($r_a = 1 \iff \beta_a \ge 0$, fixed to $1$ if $a \in S^+$ and $0$ if $a \notin S^-$) and $r_b = 0 \iff \beta_b - \tau_{e^*} \le 0$ ($r_b = 1 \iff \beta_b - \tau_{e^*} \ge 0$, fixed to $1$ if $b \in S^+$ and $0$ if $b \notin S^-$). When $a \in S^-$ and $b \notin S^+$:
  - $a \in S^+, b \notin S^-$: $0$.
  - $a \in V_0, b \notin S^-$: $u_1 \beta_a$ if $r_a = 0$, else $u_2 \beta_a$.
  - $a \in S^+, b \in V_0$: $-u_1 \beta_b + u_1 \tau_{e^*}$ if $r_b = 0$, else $-u_2 \beta_b + u_2 \tau_{e^*}$.
  - $a, b \in V_0$:
    - $(0, 0)$: $u_1 \max(0,\, \beta_a - \beta_b + \tau_{e^*})$;
    - $(1, 1)$: $u_2 \max(0,\, \beta_a - \beta_b + \tau_{e^*})$;
    - $(0, 1)$: $0$ (empty interval $[\beta_b - \tau_{e^*}, \beta_a)$ since $\beta_a \le 0 \le \beta_b - \tau_{e^*}$);
    - $(1, 0)$: $u_2 \beta_a - u_1 \beta_b + u_1 \tau_{e^*}$.

Each of the $\le 4$ branches is a difference-constraint LP on $|V_0| + 1$ variables with constraints $\beta_u - \beta_v - z_e \le -\tau_e$ (capacity $u_e < \infty$, dual arc $(v, u)$ of cost $-\tau_e$) plus at most two hard sign constraints on $a$ and $b$ relative to $0$ and $\tau_{e^*}$.

**Boundedness and extreme-point range.** To verify that $\mathrm{Mid}_0(S_\beta)$ is bounded below on $\mathbb{R}^{V_0}$, consider moving any nonempty subset $W \subseteq V_0$ simultaneously to $+\infty$ (holding $V_0 \setminus W$ fixed): for large positive $\beta_W$, every edge touching $W$ uses $G^{(2)}$ capacities and the rate of change of $\mathrm{Mid}_0(S_\beta)$ is $\mathrm{cap}_{G^{(2)}}(S^+ \cup W) - \mathrm{cap}_{G^{(2)}}(S^+) \ge 0$ because $S^+ \in \mathcal{M}_2$ is a minimum cut of $G^{(2)}$! Symmetrically, moving any $W \subseteq V_0$ simultaneously to $-\infty$ changes $\mathrm{Mid}_0(S_\beta)$ at rate $\mathrm{cap}_{G^{(1)}}(S^- \setminus W) - \mathrm{cap}_{G^{(1)}}(S^-) \ge 0$ because $S^- \in \mathcal{M}_1$ is a minimum cut of $G^{(1)}$! Thus every feasible branch is bounded below; its optimal value is attained at an extreme point determined by a spanning forest of tight constraints rooted at $0$ or $\tau_{e^*}$ (shifting any unpinned zero-slope component to hit $0$), yielding $\beta^*_v \in [-(n - 1)\tau_{\max}, n\tau_{\max}]$. Since every negative-cost arc in the dual has finite capacity $u_e < \infty$ (the at most two infinite-capacity sign arcs form a negative cycle only when $a = b, \tau_{e^*} > 0, (r_a, r_b) = (0, 1)$, which is primal-infeasible and skipped), Tardos's algorithm solves each branch in strongly polynomial time. $\square$

### Theorem 2 (Exact Submodularity of $f$ on $\mathcal{L}$)

*For all $(A^-, A^+), (B^-, B^+) \in \mathcal{L}$,*
$$f(A^- \cap B^-,\, A^+ \cap B^+) + f(A^- \cup B^-,\, A^+ \cup B^+) \;\le\; f(A^-, A^+) + f(B^-, B^+).$$

*Proof.* Set $M := 4(n + 1)(\tau_{\max} + 1)$. Let $(\pi^-_1, \beta_1, \pi^+_1)$ and $(\pi^-_2, \beta_2, \pi^+_2)$ be optimal potentials attaining $f(A^-, A^+)$ and $f(B^-, B^+)$ with $\pi^\pm_{i, v} \in [0, (n - 1)\tau_{\max}]$ and $\beta_{i, v} \in [-(n - 1)\tau_{\max}, n\tau_{\max}]$ (Lemma 4(1) and Proposition 2). For $i \in \{1, 2\}$, define the corresponding $d = 1$ dynamic cut $C_i$ on $K = [-M, M]$ by:
$$C_i(v, \Theta) := \begin{cases} \mathbf{1}\bigl[\Theta \ge -M + \pi^-_{i,v}\bigr] & \text{if } v \in S_i^+, \\ \mathbf{1}\bigl[\Theta \in [-M + \pi^-_{i,v},\, \beta_{i,v}) \cup [M - \pi^+_{i,v},\, M]\bigr] & \text{if } v \in S_i^- \setminus S_i^+, \\ \mathbf{1}\bigl[\Theta \ge M - \pi^+_{i,v}\bigr] & \text{if } v \notin S_i^-, \end{cases}$$
where $(S_1^-, S_1^+) := (A^-, A^+)$ and $(S_2^-, S_2^+) := (B^-, B^+)$. Because all left transitions lie in $[-M, -3M/4]$, all middle transitions lie in $[-M/4, M/4]$, and all right transitions lie in $[3M/4, M]$, consecutive zones are separated by $> M/2 > \tau_{\max}$, so
$$\mathrm{cap}_K(C_1) = (F_1 + F_2) M + f(A^-, A^+), \qquad \mathrm{cap}_K(C_2) = (F_1 + F_2) M + f(B^-, B^+).$$

Now form the pointwise meet $C_\wedge := C_1 \wedge C_2$ and pointwise join $C_\vee := C_1 \vee C_2$ on $[-M, M]$. Because $u_e(\Theta) \ge 0$ and $(x, y) \mapsto x(1 - y)$ is submodular on $\{0, 1\}^2$,
$$\mathrm{cap}_K(C_\wedge) + \mathrm{cap}_K(C_\vee) \;\le\; \mathrm{cap}_K(C_1) + \mathrm{cap}_K(C_2).$$
Inspect $C_\wedge$ and $C_\vee$ in each of the three separated zones:
1. **Left zone $[-M, -M/2)$:** $C_i(v, \Theta) = \mathbf{1}[v \in S_i^- \land \Theta \ge -M + \pi^-_{i, v}]$. Hence $C_\wedge(v, \Theta) = \mathbf{1}[v \in A^- \cap B^- \land \Theta \ge -M + \max(\pi^-_{1,v}, \pi^-_{2,v})]$ (with $\max(\pi^-_{1,s}, \pi^-_{2,s}) = 0$) and $C_\vee(v, \Theta) = \mathbf{1}[v \in A^- \cup B^- \land \Theta \ge -M + \pi^-_{\vee, v}]$, where $\pi^-_{\vee, v} = \min\{\pi^-_{i,v} : v \in S_i^-\} \in [0, (n-1)\tau_{\max}]$ (with $\pi^-_{\vee, s} = 0$).
2. **Middle zone $[-M/2, M/2)$:** Writing $\tilde{\beta}_{i, v} := +M$ for $v \in S_i^+$, $\tilde{\beta}_{i, v} := -M$ for $v \notin S_i^-$, and $\tilde{\beta}_{i, v} := \beta_{i, v}$ for $v \in S_i^- \setminus S_i^+$, we have $C_i(v, \Theta) = \mathbf{1}[\Theta < \tilde{\beta}_{i, v}]$. Hence $C_\wedge(v, \Theta) = \mathbf{1}[\Theta < \min(\tilde{\beta}_{1, v}, \tilde{\beta}_{2, v})]$, where $\min(\tilde{\beta}_{1,v}, \tilde{\beta}_{2,v})$ equals $+M$ iff $v \in A^+ \cap B^+$, $-M$ iff $v \notin A^- \cap B^-$, and lies in $[-(n-1)\tau_{\max}, n\tau_{\max}]$ otherwise; and $C_\vee(v, \Theta) = \mathbf{1}[\Theta < \max(\tilde{\beta}_{1,v}, \tilde{\beta}_{2,v})]$, matching $(A^- \cup B^-, A^+ \cup B^+)$ with middle transition times in $[-(n-1)\tau_{\max}, n\tau_{\max}]$.
3. **Right zone $[M/2, M]$:** $C_i(v, \Theta) = \mathbf{1}[v \in S_i^+ \lor \Theta \ge M - \pi^+_{i,v}]$. Hence $C_\wedge(v, \Theta) = \mathbf{1}[v \in A^+ \cap B^+ \lor \Theta \ge M - \pi^+_{\wedge, v}]$ where $\pi^+_{\wedge, v} = \min\{\pi^+_{i,v} : v \notin S_i^+\}$ (with $\pi^+_{\wedge, t} = 0$), and $C_\vee(v, \Theta) = \mathbf{1}[v \in A^+ \cup B^+ \lor \Theta \ge M - \max(\pi^+_{1,v}, \pi^+_{2,v})]$ (with $\max(\pi^+_{1,t}, \pi^+_{2,t}) = 0$).

Thus $C_\wedge$ and $C_\vee$ are feasible $d = 1$ cuts for $(A^- \cap B^-, A^+ \cap B^+)$ and $(A^- \cup B^-, A^+ \cup B^+)$ with the same zone separation, so
$$(F_1 + F_2) M + f(A^- \cap B^-, A^+ \cap B^+) \le \mathrm{cap}_K(C_\wedge), \qquad (F_1 + F_2) M + f(A^- \cup B^-, A^+ \cup B^+) \le \mathrm{cap}_K(C_\vee).$$
Adding these two inequalities, applying $\mathrm{cap}_K(C_\wedge) + \mathrm{cap}_K(C_\vee) \le \mathrm{cap}_K(C_1) + \mathrm{cap}_K(C_2)$, and subtracting $2(F_1 + F_2)M$ yields the submodularity inequality. $\square$

### Theorem 3 (Strongly Polynomial Time Complexity for Conjecture `cjt:infTimeSingleCapacityChange_poly`)

*Given any dynamic flow network $G = (V, E, s, t, \tau, u)$ with rational transit times and a single capacity change, an optimal infinite-time dynamic cut $S_{\mathrm{alg}}$ (monotone, at most one transition per vertex) and its exact renormalized capacity $J_0(S_{\mathrm{alg}})$ can be computed in strongly polynomial time.*

*Proof.* The algorithm proceeds as follows:
1. Compute $\mathrm{OPT}_{d=0}$ (and an optimal $d = 0$ cut $S_0$ whenever $\mathcal{L}_0 \neq \emptyset$) via the at most eight strongly polynomial minimum-cost flows of Section 4.2 (the four 2-phase symbolic-$M$ pairs).
2. Construct the Birkhoff poset $\mathcal{P}$ of size $p := |\mathcal{P}| \le 2n - 4$ representing $\mathcal{L}$ (Proposition 1). If $\mathcal{L} = \emptyset$, return $S_0$ (necessarily $\mathcal{L}_0 \neq \emptyset$ by Theorem 1).
3. Otherwise ($\mathcal{L} \neq \emptyset$), identify $\mathcal{L}$ with the family $\mathcal{I}(\mathcal{P})$ of closed subsets of $\mathcal{P}$, and let $\mathrm{cl}(X) \in \mathcal{I}(\mathcal{P})$ denote the closure (smallest closed superset) of any $X \subseteq \mathcal{P}$. For each $e \in \mathcal{P}$, let $U_e := \{x \in \mathcal{P} : e \notin \mathrm{cl}(\{x\})\} \in \mathcal{I}(\mathcal{P})$ be the unique largest closed set not containing $e$; because $\mathcal{P}$ is acyclic, every out-neighbor $y$ of $e$ satisfies $e \notin \mathrm{cl}(\{y\})$ and hence $y \in U_e$, so $U_e \cup \{e\} \in \mathcal{I}(\mathcal{P})$ as well. Compute
   $$w_e := \max\bigl(0,\; f(U_e) - f(U_e \cup \{e\})\bigr) \ge 0 \qquad (e \in \mathcal{P})$$
   using $2p$ calls to the 6-MCF oracle (Proposition 2), and define the shifted function $f^+(I) := f(I) + \sum_{e \in I} w_e$ on $\mathcal{I}(\mathcal{P})$ and its unconstrained extension on all subsets $X \subseteq \mathcal{P}$:
   $$\tilde{f}(X) := f^+\bigl(\mathrm{cl}(X)\bigr) - \sum_{e \in X} w_e = f\bigl(\mathrm{cl}(X)\bigr) + \sum_{e \in \mathrm{cl}(X) \setminus X} w_e.$$
   - **Monotonicity of $f^+$ on $\mathcal{I}(\mathcal{P})$:** If $I \subsetneq J$ in $\mathcal{I}(\mathcal{P})$, add the elements of $J \setminus I$ one by one in reverse topological order (adding an element only after all of its out-neighbors are present), forming a chain $I = I_0 \subsetneq I_1 \subsetneq \cdots \subsetneq I_k = J$ in $\mathcal{I}(\mathcal{P})$ with $I_r = I_{r-1} \cup \{e_r\}$ and $e_r \notin I_{r-1}$. Because $I_{r-1}$ is closed and excludes $e_r$, no $x \in I_{r-1}$ can reach $e_r$, so $I_{r-1} \subseteq U_{e_r}$; therefore $I_r \cap U_{e_r} = I_{r-1}$ and $I_r \cup U_{e_r} = U_{e_r} \cup \{e_r\}$. Submodularity of $f$ on $\mathcal{I}(\mathcal{P})$ gives $f(I_{r-1}) + f(U_{e_r} \cup \{e_r\}) \le f(I_r) + f(U_{e_r})$, i.e. $f(I_r) - f(I_{r-1}) \ge f(U_{e_r} \cup \{e_r\}) - f(U_{e_r}) \ge -w_{e_r}$, so $f^+(I_r) \ge f^+(I_{r-1})$. Inducting on $r$ proves $f^+(I) \le f^+(J)$. Hence $f^+$ is non-decreasing and submodular on $\mathcal{I}(\mathcal{P})$.
   - **Submodularity of $\tilde{f}$ on $2^{\mathcal{P}}$:** For all $X, Y \subseteq \mathcal{P}$, we have $\mathrm{cl}(X \cup Y) = \mathrm{cl}(X) \cup \mathrm{cl}(Y)$ and $\mathrm{cl}(X \cap Y) \subseteq \mathrm{cl}(X) \cap \mathrm{cl}(Y)$. By monotonicity and submodularity of $f^+$,
     $$f^+(\mathrm{cl}(X \cap Y)) + f^+(\mathrm{cl}(X \cup Y)) \le f^+(\mathrm{cl}(X) \cap \mathrm{cl}(Y)) + f^+(\mathrm{cl}(X) \cup \mathrm{cl}(Y)) \le f^+(\mathrm{cl}(X)) + f^+(\mathrm{cl}(Y)).$$
     Subtracting the modular term $\sum_{e \in X} w_e$ preserves submodularity on $2^{\mathcal{P}}$.
   - **Exactness of minimizers:** For every $X \subseteq \mathcal{P}$, since $w_e \ge 0$, $\tilde{f}(X) = f(\mathrm{cl}(X)) + \sum_{e \in \mathrm{cl}(X) \setminus X} w_e \ge f(\mathrm{cl}(X)) = \tilde{f}(\mathrm{cl}(X))$. Hence $\min_{X \subseteq \mathcal{P}} \tilde{f}(X) = \min_{I \in \mathcal{I}(\mathcal{P})} f(I)$, and for any minimizer $X^*$ of $\tilde{f}$, its closure $I^* := \mathrm{cl}(X^*) \in \mathcal{I}(\mathcal{P})$ minimizes $f$ over $\mathcal{L}$.
4. Minimize $\tilde{f}$ over $2^{\mathcal{P}}$ using any strongly polynomial unconstrained SFM algorithm — e.g., Schrijver (2000, *J. Combin. Theory Ser. B* **80**(2):346–355, DOI `10.1006/jctb.2000.1989`) or Orlin (2009, *Math. Program.* **118**(2):237–251, DOI `10.1007/s10107-007-0189-2`, requiring $O(p^5 \cdot \mathrm{EO} + p^6)$ time with $p \le 2n - 4$) — recover $I^* = \mathrm{cl}(X^*)$, decode $(S^-_*, S^+_*) \in \mathcal{L}$ and optimal transition times $\beta^*$ from the winning branch of the 6-MCF oracle (Proposition 2) to form $S_1$, and return whichever of $S_0, S_1$ has smaller $J_0$.

By Theorem 1 and Lemma 4(2), the returned cut $S_{\mathrm{alg}}$ is an exact minimum dynamic cut with infinite considered time, and every step runs in strongly polynomial time in $n$ and $m$. $\square$

---

## 6. Edge-Case Coverage and Independent Verification

All degenerate and boundary regimes are handled without modification:
- **Zero transit times ($\tau_e = 0$) and zero-transit-time cycles:** All proofs (Lemmas 1–4, Theorems 1–3) hold for all $\tau_e \ge 0$; $M = 4(n+1)(\tau_{\max}+1) \ge 4(n+1) > 0$.
- **Zero capacities ($u_e = 0, u_1 = 0, u_2 = 0$) and disconnected networks ($F_1 = 0$ or $F_2 = 0$):** Zero-capacity arcs are omitted; $\mathcal{M}_1, \mathcal{M}_2$ remain nonempty distributive lattices.
- **Star edge $e^* = (a, b)$ incident to $s$ or $t$ (including $e^* = (s, t)$), parallel edges with distinct transit times, and self-loops:** Directly supported in both the $d = 0$ 2-phase symbolic-$M$ MCF and $d = 1$ 6-MCF formulations (for a self-loop $u = v$, $d = 0$ contributes $0$ and $d = 1$ on $u \in S^- \setminus S^+$ contributes the constant $u_e \tau_e$).
- **Empty lattices $\mathcal{L} = \emptyset$ or $\mathcal{L}_0 = \emptyset$:** When $\mathcal{L} = \emptyset$ (including instances with $u_1 > u_2$ and $F_1 > F_2$ where $d = 0$ is uniquely optimal), Proposition 1 detects $I_{\mathrm{in}} \cap I_{\mathrm{out}} \neq \emptyset$ and returns $S_0$. Symmetrically, when $\mathcal{L}_0 = \emptyset$ (every $d = 0$ cut exceeds $(F_1 + F_2)M$ by $\Omega(M)$), Phase 1 of Section 4.2 detects $K(r_a, r_b) > F_1 + F_2$ on all four branches and returns $S_1$.
- **Arbitrarily small relative cut gaps:** Because Section 4.2 solves $d = 0$ via symbolic 2-phase MCF with no numeric choice of $M$, cut gaps $\mathrm{cap}(S) - F_i \ll 1$ never corrupt the optimal partition.
- **Degenerate $u_1 = u_2$:** Reduces cleanly to static Ford–Fulkerson ($d = 0$ and $d = 1$ agree).

### Independent Computational Verification

The standalone pure-stdlib script [verify.py](verify.py) (zero floating-point operations, zero `/` divisions, zero external libraries) implements exact integer Dinic maximum flow, exact integer Bellman–Ford cycle-cancelling minimum-cost flow with primal potential extraction, the Picard–Queyranne Birkhoff poset $\mathcal{P}$, the 2-phase symbolic-$M$ $d = 0$ solver, the 6-MCF $d = 1$ oracle, and the unconstrained submodular extension $\tilde{f}$ on $2^{\mathcal{P}}$. Run via:

```bash
.venv/bin/python -B -W error -u verify.py
```

It independently verifies:
1. Direct empirical validation of Lemma 2 (single-edge shift monotonicity) and Lemma 3 (boundary monotonicity in $M_1$ and $M_2$) on the exact time-expanded network $G_{[-M_1, M_2]}$.
2. Exact equality $\mathrm{OPT}([-M, M]) - (F_1 + F_2)M = \min(\mathrm{OPT}_{d=0}, \mathrm{OPT}_{d=1})$ across all $17$ named canonical/adversarial edge cases (strict $d = 1$ with $\mathcal{L}_0 = \emptyset$, strict $d = 1$ with non-trivial poset $|\mathcal{P}| = 4$, multi-ideal lattice $|\mathcal{P}| = 5$, $u_1 > u_2$ with $\mathcal{L} = \emptyset$, tiny relative cut gap $10^{-6}$, $u_1 < u_2$, $u_1 = u_2$, $u_1 = 0$, $u_2 = 0$, $\tau_e = 0$ cycles, $e^*$ incident to $s$/$t$/$(s, t)$, parallel edges + self-loops, $F_1 = F_2 = 0$, $F_2 = 0$) plus $60$ deterministic random multi-regime graphs.
3. Exact submodularity of $f$ on $\mathcal{L}$ and exact submodularity + minimizer equality of $\tilde{f}$ on $2^{\mathcal{P}}$.
