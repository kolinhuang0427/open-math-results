# Upper and Lower Bounds for Fractional Pebbling on Pyramid Graphs

**Target:** Open Problem 3 of Frank Vanderzwet, *"Fractional Pebbling Game Lower Bounds"*, `arXiv:1305.6376v1` (May 27, 2013; Department of Computer Science, University of Toronto, advisors Stephen A. Cook and Toniann Pitassi), Section 6 (*"Conclusion"*), `mt11.tex` lines 1647–1651.

---

## 0. Primary-Source Problem Statement and Summary of Results

From Vanderzwet (`arXiv:1305.6376v1`, `mt11.tex`, Section 6, lines 1647–1651):

> "Klawe showed the lower bound for the whole $black$-$white$ $pebbling$ $game$ for the pyramid graphs \cite{k:bwpyr}. The advantage of the pyramid graphs is that the number of nodes is polynomial in the height of the tree. Thus for various application of the pebbling game, it is possible that lower bounds for the pyramid graphs could result in better bounds. We thus suggest the following open problem :
>
> **Open Problem 3:** Show upper bounds and lower bounds for the $fractional$ $pebbling$ $game$ on pyramid graphs."

Previously, the only published fractional pebbling lower bound applicable to pyramid graphs $\Pi_h$ was the generic DAG inequality $\mathrm{FR}(D) \ge \frac{1}{2}\mathrm{BW}(D)$ of Cook, McKenzie, Wehr, Braverman, and Santhanam (`arXiv:1005.2642v1` / *Theory of Computing Systems* 2012, Theorem `r:factorTwo`), which via Klawe (1985) yielded only $\mathrm{FR}(\Pi_h) \ge \frac{h}{4} + \Theta(1)$ (off by a factor of $2$ from the linear slope), while no explicit fractional pebbling upper bound for $\Pi_h$ or $d$-ary pyramids $\Pi^h_d$ had been established.

### Summary of Main Theorems

Let $\Pi_h = \Pi^h_2$ denote the standard binary pyramid graph of height $h$ ($h$ levels, $h(h+1)/2$ nodes, $h$ leaves), and more generally let $\Pi^h_d$ ($d \ge 2, h \ge 2$) denote the $d$-ary pyramid graph of height $h$ ($h + (d-1)\binom{h}{2}$ nodes). Let $\mathrm{FR}(\cdot)$ denote the fractional pebbling number (with black sliding allowed and white sliding disallowed, under either the Cook et al. `1005.2642` condition $b(\mathrm{root}) = 1$ or Vanderzwet's `1305.6376v1` condition $b(\mathrm{root})+w(\mathrm{root})=1$), $\mathrm{FR}_{1/2}(\cdot)$ the half-pebbling number, and $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\cdot)$ the fractional pebbling number without black sliding.

1. **Theorem 1 (Explicit Half-Pebbling Upper Bound — All $d \ge 2, h \ge 2$):**
   $$\mathrm{FR}(\Pi^h_d) \;\le\; \mathrm{FR}_{1/2}(\Pi^h_d) \;\le\; \frac{d-1}{2} h + 1.$$
   In particular, for standard binary pyramids, $\mathrm{FR}(\Pi_h) \le \mathrm{FR}_{1/2}(\Pi_h) \le \frac{h}{2} + 1$ for all $h \ge 2$.
2. **Theorem 2 (Tight Linear-Slope Lower Bounds — All $d \ge 2, h \ge 2$):**
   For standard binary pyramids ($d = 2$) and all $h \ge 2$,
   $$\frac{h}{2} - \frac{1}{2} \;\le\; \mathrm{FR}(\Pi_h) \;\le\; \frac{h}{2} + 1, \qquad \mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_h) \;\ge\; \frac{h}{2}.$$
   For general $d$-ary pyramids ($d \ge 2, h \ge 2$),
   $$\frac{d-1}{2} h - \frac{d}{2} \;\le\; \mathrm{FR}(\Pi^h_d) \;\le\; \frac{d-1}{2} h + 1, \qquad \mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi^h_d) \;\ge\; \frac{d-1}{2} h - \frac{d-2}{2}.$$
   The binary lower bound $\frac{h}{2} - \frac{1}{2}$ cuts in half the $-1$ black-sliding discretization penalty of Cook et al. (`1005.2642` Lemma `l:rational`) via a new **Bidirectional Schedule LR/RL Half-Overhead Lemma** (Lemma 6) on the $(c(d-1)+1)$-window shifted pyramid blowup $G'(\Pi^h_d, c)$, establishing the exact asymptotic slope $\mathrm{FR}(\Pi^h_d) = \frac{d-1}{2}h + O_d(1)$ (and $\mathrm{FR}(\Pi_h) = \frac{h}{2} + O(1)$ with additive gap $\le \frac{3}{2}$).
3. **Theorem 3 (Exact Continuous Values for Small Heights — Zero Additive Gap):**
   - $\mathrm{FR}(\Pi^2_d) = d = \frac{d-1}{2}\cdot 2 + 1$ for all $d \ge 2$;
   - $\mathrm{FR}(\Pi^3_d) = \frac{3}{2}(d-1) + 1$ for all $d \ge 2$ (in particular $\mathrm{FR}(\Pi_3) = \frac{5}{2}$);
   - $\mathrm{FR}(\Pi_4) = 3 = \frac{4}{2} + 1$ (proved directly over $\mathbb{R}$ with zero discretization, resolving the first height at which internal sub-pyramids overlap);
   - Under the Cook et al. condition $b(\mathrm{root}) = 1$, $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_2) = \mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_3) = 3$.
4. **Propositions 1–2 (Structural Barriers for the Remaining Additive Constant on $h \ge 5$):**
   We prove two exact barriers demonstrating why closing the remaining additive interval $[-\frac{1}{2}, +1]$ to the conjectured exact value $\frac{h}{2} + 1$ for all $h \ge 5$ requires new techniques beyond both Klawe's theorem and edge-pruned blowups:
   - *(White-sliding barrier):* $\mathrm{FR}_{\mathrm{white\text{-}slide}}(\Pi_3) \le 2 < \frac{5}{2}$ and $\mathrm{FR}_{\mathrm{white\text{-}slide}}(\Pi_4) \le \frac{8}{3} < 3$, so no white-sliding-insensitive proof can establish $\frac{h}{2} + 1$.
   - *(Blowup edge-pruning barrier):* Even with white sliding disallowed, $\mathrm{BW}_{\mathrm{visiting, no\text{-}ws}}(G'(\Pi_2, c)) \le \lceil \frac{3c+1}{2} \rceil$ and $\mathrm{BW}_{\mathrm{persistent, no\text{-}ws}}(G'(\Pi_2, c)) \le \lceil \frac{3c+3}{2} \rceil$ (e.g., $7 < 8$ at $c=4$ visiting; $11 < 12$ at $c=6$ persistent), giving asymptotic ratio $\le \frac{3}{2} < 2 = \mathrm{FR}(\Pi_2)$.

All constructions, interval-cone and Klawe-niceness properties, black pebbling numbers, exhaustive LR/RL overhead checks, end-to-end compilations into $G'(\Pi_h, c)$, exact discrete small-$h$ BFS checks, and barrier witnesses are verified in exact zero-float arithmetic by [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/verify.py) (Suites 1–5, `PASS`).

---

## 1. Preliminaries, Definitions, and Normalization Lemmas

### 1.1 Pyramid Graphs $\Pi_h$ and $d$-ary Pyramids $\Pi^h_d$

For integers $d \ge 2$ and $h \ge 2$, the **$d$-ary pyramid graph of height $h$**, denoted $\Pi^h_d$, is the layered DAG with $h$ levels $r \in \{0, 1, \dots, h-1\}$:
- Level $r$ has $w_r := 1 + (h - 1 - r)(d - 1)$ vertices, labeled $(r, \mathrm{col})$ for $\mathrm{col} \in \{0, 1, \dots, w_r - 1\}$.
- Level $0$ consists of $1 + (h-1)(d-1)$ **leaves** (in-degree $0$); level $h-1$ consists of the unique **root** (sink) $\mathrm{root} = (h-1, 0)$.
- Each non-leaf vertex $(r, \mathrm{col})$ ($r \ge 1$) has $d$ **children** (immediate predecessors):
  $$\mathrm{ch}(r, \mathrm{col}) \;=\; \big\{(r-1, \mathrm{col} + j) : j \in \{0, 1, \dots, d-1\}\big\},$$
  with directed edges oriented from children to parents.
- The total number of vertices is $|V(\Pi^h_d)| = h + (d-1)\binom{h}{2}$. For $d = 2$, $\Pi_h := \Pi^h_2$ is the standard binary pyramid with $h - r$ vertices at level $r$, $h$ leaves, and $h(h+1)/2$ total vertices.

Notice that for $h \ge 3$, the $d$ children of $\mathrm{root} = (h-1, 0)$ are $u_j = (h-2, j)$ ($j = 0, \dots, d-1$), and the descendant sub-DAG rooted at $u_j$ is a **principal sub-pyramid** $P_j \cong \Pi^{h-1}_d$. Although $P_j$ and $P_{j'}$ overlap on lower levels ($r \le h - 3$), **each sub-root $u_j$ lies strictly outside $P_{j'}$ for all $j' \neq j$**, because all $u_j$ occupy level $h-2$ while every other vertex of $P_{j'}$ lies at level $\le h-3$.

### 1.2 Fractional Pebbling Rules

Following Cook et al. (`arXiv:1005.2642v1` Def. `d:pebbling`, `paper.tex` lines 967–998) and Vanderzwet (`arXiv:1305.6376v1` §2, `mt11.tex` lines 263–315):

- A **fractional pebble configuration** on a DAG $D = (V, E)$ is a pair of functions $(b, w) : V \to [0, 1]^2$ satisfying $b(v) + w(v) \le 1$ for every $v \in V$. We call $b(v)$ the *black pebble weight*, $w(v)$ the *white pebble weight*, and $p(v) := b(v) + w(v)$ the *total pebble weight* of $v$. The **weight** of the configuration is $W(b, w) := \sum_{v \in V} (b(v) + w(v))$.
- A **fractional pebble move** transforms $(b_{t-1}, w_{t-1})$ into $(b_t, w_t)$ by choosing a single node $v \in V$ and applying one of the following rules (maintaining $0 \le b_t, w_t$ and $b_t + w_t \le 1$):
  - **(i) Black removal:** decrease $b(v)$ arbitrarily ($0 \le b_t(v) \le b_{t-1}(v)$), leaving all other weights unchanged.
  - **(ii) White placement:** increase $w(v)$ arbitrarily ($w_{t-1}(v) \le w_t(v) \le 1 - b_{t-1}(v)$), leaving all other weights unchanged. *(In `mt11.tex` line 278, Vanderzwet states the slightly stricter form $b_t(v) + w_t(v) = 1$; our upper bound in Theorem 1 obeys this stricter rule, while our lower bounds in Theorems 2 and 3 hold under the more permissive rule allowing arbitrary white increments.)*
  - **(iii) Firing / black placement & white removal (with black sliding):** if every child $u \in \mathrm{ch}(v)$ satisfies $b_{t-1}(u) + w_{t-1}(u) = 1$ (vacuously true when $v$ is a leaf), set $w_t(v) = 0$, increase $b(v)$ arbitrarily ($b_{t-1}(v) \le b_t(v) \le 1$), and simultaneously decrease $b(u)$ arbitrarily ($0 \le b_t(u) \le b_{t-1}(u)$) on any subset of children $u \in \mathrm{ch}(v)$.
- In the **non-sliding** game, rule (iii) does not permit simultaneously decreasing $b(u)$ on children $u \in \mathrm{ch}(v)$ ($b_t(u) = b_{t-1}(u)$ for all $u \neq v$).
- In the **half-pebbling** game, all weights $b_t(v), w_t(v)$ are restricted to $\{0, \frac{1}{2}, 1\}$.
- A **root-pebbling** $\pi = ((b_0, w_0), \dots, (b_T, w_T))$ of a single-sink DAG $D$ starts at $(b_0, w_0) \equiv (0, 0)$, ends at $(b_T, w_T) \equiv (0, 0)$, and reaches a configuration $t_{\mathrm{root}}$ with:
  - $b_{t_{\mathrm{root}}}(\mathrm{root}) = 1$ (Cook et al. `1005.2642` Def. `d:pebbling`), or
  - $p_{t_{\mathrm{root}}}(\mathrm{root}) = b_{t_{\mathrm{root}}}(\mathrm{root}) + w_{t_{\mathrm{root}}}(\mathrm{root}) = 1$ (Vanderzwet `1305.6376v1` §2, `mt11.tex` line 314).
  We denote by $\mathrm{cost}(\pi) := \max_{0 \le t \le T} W(b_t, w_t)$ the cost of $\pi$, and by $\mathrm{FR}(D) := \inf_\pi \mathrm{cost}(\pi)$ the fractional pebbling number of $D$ (similarly $\mathrm{FR}_{1/2}(D)$ and $\mathrm{FR}_{\mathrm{no\text{-}slide}}(D)$).
  Notice that every upper bound proved under $b(\mathrm{root})=1$ automatically holds under $p(\mathrm{root})=1$, and every lower bound proved under $p(\mathrm{root})=1$ automatically holds under $b(\mathrm{root})=1$. **All three main theorems (Theorems 1, 2, and 3) hold under both conventions simultaneously** (with the single small-$h$ non-sliding distinction at $\Pi_2$ noted explicitly in Theorem 3(d)).

### 1.3 WLOG Leaf-White Elimination and Rational Discretization

**Lemma 1 (No White Pebbles on Leaves — WLOG).**
*Let $D$ be any finite DAG, and let $\pi = ((b_0, w_0), \dots, (b_T, w_T))$ be any valid fractional root-pebbling of $D$ (with or without black sliding, under either $b(\mathrm{root})=1$ or $p(\mathrm{root})=1$). Then there exists a valid fractional root-pebbling $\pi' = ((b'_0, w'_0), \dots, (b'_T, w'_T))$ of $D$ in the same model with $\mathrm{cost}(\pi') \le \mathrm{cost}(\pi)$ and $w'_t(\ell) = 0$ for every leaf $\ell$ and every $t \in \{0, \dots, T\}$.*

*Proof.* For every non-leaf $v$, set $b'_t(v) = b_t(v)$ and $w'_t(v) = w_t(v)$. For every leaf $\ell$ and every $t$, set $b'_t(\ell) := b_t(\ell) + w_t(\ell)$ and $w'_t(\ell) := 0$. Then $0 \le b'_t(\ell) \le 1$, $b'_t(\ell) + w'_t(\ell) = b_t(\ell) + w_t(\ell)$, and $W(b'_t, w'_t) = W(b_t, w_t)$ for all $t$. We check that every step $t-1 \to t$ remains valid:
- Rule (i) on a leaf $\ell$ ($b_t(\ell) \le b_{t-1}(\ell)$): $b'_t(\ell) = b_t(\ell) + w_{t-1}(\ell) \le b'_{t-1}(\ell)$, still a valid rule (i) move on $\ell$.
- Rule (ii) on a leaf $\ell$ ($w_t(\ell) \ge w_{t-1}(\ell)$): $b'_t(\ell) = b_{t-1}(\ell) + w_t(\ell) \ge b'_{t-1}(\ell)$ with $w'_t(\ell) = 0$, a valid rule (iii) move on leaf $\ell$ (whose child condition is vacuous).
- Rule (iii) on a leaf $\ell$ ($w_t(\ell) = 0$, $b_t(\ell) \ge b_{t-1}(\ell)$): $b'_t(\ell) = b_t(\ell)$; if $b'_t(\ell) \ge b'_{t-1}(\ell)$ this is a valid leaf rule (iii) move, and if $b'_t(\ell) < b'_{t-1}(\ell)$ this is a valid rule (i) black removal on $\ell$.
- Any move on a non-leaf $v$: every child $u$ of $v$ has the exact same total weight $p'_{t-1}(u) = p_{t-1}(u)$, and if $u$ is a leaf whose black weight decreased by $\delta_u = b_{t-1}(u) - b_t(u) \ge 0$ (in the sliding model), then $b'_{t-1}(u) = b_{t-1}(u) + w_{t-1}(u) \ge \delta_u$ and $b'_t(u) = b'_{t-1}(u) - \delta_u \ge 0$, so the exact same black decrease $\delta_u$ is valid.

Finally, $(b'_0, w'_0) = (b'_T, w'_T) = (0, 0)$, and at $t_{\mathrm{root}}$ we have $b'_{t_{\mathrm{root}}}(\mathrm{root}) \ge b_{t_{\mathrm{root}}}(\mathrm{root})$ and $p'_{t_{\mathrm{root}}}(\mathrm{root}) = p_{t_{\mathrm{root}}}(\mathrm{root})$. $\square$

**Lemma 2 (Rational LP Discretization for Arbitrary Finite Pebblings; cf. Cook et al. `1005.2642` Lemma `l:rational`).**
*Let $D$ be a finite DAG and let $\pi = ((b_0, w_0), \dots, (b_T, w_T))$ be any valid fractional root-pebbling of $D$ (with or without black sliding, under either $b(\mathrm{root})=1$ or $p(\mathrm{root})=1$) with $w_t(\ell) = 0$ on all leaves $\ell$. Then there exists an integer $c \ge 1$ and a valid fractional root-pebbling $\tilde{\pi} = ((\tilde{b}_0, \tilde{w}_0), \dots, (\tilde{b}_T, \tilde{w}_T))$ of $D$ in the same model such that:*
1. *$\mathrm{cost}(\tilde{\pi}) \le \mathrm{cost}(\pi)$,*
2. *$\tilde{w}_t(\ell) = 0$ for all leaves $\ell$ and all $t$, and*
3. *every $\tilde{b}_t(v), \tilde{w}_t(v)$ is an integer multiple of $1/c$.*

*Proof.* Fix the finite move transcript of $\pi$: for each $t \in \{1, \dots, T\}$, fix the single active node $v_t$ and the move type $\tau_t \in \{\mathrm{(i)}, \mathrm{(ii)}, \mathrm{(iii)}\}$, together with the hitting index $t_{\mathrm{root}} \in \{0, \dots, T\}$. Consider the linear program in real variables $\{B_{v,t}, W_{v,t}\}_{v \in V,\, 0 \le t \le T}$ and $P$:
$$\text{minimize } P$$
subject to:
- $B_{v,t} \ge 0$, $W_{v,t} \ge 0$, $B_{v,t} + W_{v,t} \le 1$ ($\forall v, t$), and $W_{\ell, t} = 0$ ($\forall \text{ leaf } \ell, t$);
- $B_{v,0} = W_{v,0} = B_{v,T} = W_{v,T} = 0$ ($\forall v$);
- $B_{\mathrm{root}, t_{\mathrm{root}}} = 1$ (under Cook et al.) or $B_{\mathrm{root}, t_{\mathrm{root}}} + W_{\mathrm{root}, t_{\mathrm{root}}} = 1$ (under Vanderzwet);
- $\sum_{v \in V} (B_{v,t} + W_{v,t}) \le P$ ($\forall t$);
- For each step $t = 1, \dots, T$:
  - if $\tau_t = \mathrm{(i)}$: $B_{v_t, t} \le B_{v_t, t-1}$, $W_{v_t, t} = W_{v_t, t-1}$, and $B_{u,t}=B_{u,t-1}, W_{u,t}=W_{u,t-1}$ for all $u \neq v_t$;
  - if $\tau_t = \mathrm{(ii)}$: $W_{v_t, t} \ge W_{v_t, t-1}$, $B_{v_t, t} = B_{v_t, t-1}$, and $B_{u,t}=B_{u,t-1}, W_{u,t}=W_{u,t-1}$ for all $u \neq v_t$;
  - if $\tau_t = \mathrm{(iii)}$: $B_{u, t-1} + W_{u, t-1} = 1$ ($\forall u \in \mathrm{ch}(v_t)$), $W_{v_t, t} = 0$, $B_{v_t, t} \ge B_{v_t, t-1}$; for all $u \in \mathrm{ch}(v_t)$, $W_{u,t} = W_{u,t-1}$ and $B_{u,t} \le B_{u,t-1}$ (with equality $B_{u,t} = B_{u,t-1}$ in the non-sliding model); and $B_{u,t}=B_{u,t-1}, W_{u,t}=W_{u,t-1}$ for all $u \notin \{v_t\} \cup \mathrm{ch}(v_t)$.

This LP has only integer coefficients in $\{0, \pm 1\}$, is feasible (witnessed by $\pi$ with objective value $P = \mathrm{cost}(\pi)$), and is bounded below by $P \ge 0$ (and all $B_{v,t}, W_{v,t} \in [0, 1]$). By fundamental linear programming theory, it attains its minimum at a basic feasible solution $(\tilde{B}, \tilde{W}, \tilde{P})$ whose coordinates are all rational, with $\tilde{P} \le \mathrm{cost}(\pi)$. Taking $c \ge 1$ to be a common denominator of the finitely many rational numbers $\{\tilde{B}_{v,t}, \tilde{W}_{v,t}\}$ yields the required pebbling $\tilde{\pi}$. $\square$

*(Remark: Framing Lemma 2 for every fixed finite pebbling $\pi$ avoids assuming a priori that $\inf_\pi \mathrm{cost}(\pi)$ is attained at finite length.)*

---

## 2. Theorem 1: Constructive Half-Pebbling Upper Bounds for All $\Pi^h_d$

**Theorem 1.** *For all integers $d \ge 2$ and $h \ge 2$,*
$$\mathrm{FR}(\Pi^h_d) \;\le\; \mathrm{FR}_{1/2}(\Pi^h_d) \;\le\; \frac{d-1}{2} h + 1.$$
*In particular, for standard binary pyramids $\Pi_h = \Pi^h_2$, $\mathrm{FR}(\Pi_h) \le \mathrm{FR}_{1/2}(\Pi_h) \le \frac{h}{2} + 1$. Moreover, the constructed half-pebbling reaches $b(\mathrm{root}) = 1$ and satisfies Vanderzwet's stricter white-placement rule $b(v) + w(v) = 1$ at every rule (ii) move.*

*Proof.* Set $M_{d, h} := \frac{d-1}{2} h + 1$, so $M_{d, 2} = d$ and $M_{d, h} = M_{d, h-1} + \frac{d-1}{2}$ for all $h \ge 3$. We prove the following induction hypothesis $\mathrm{UB}(d, h)$ by induction on $h \ge 2$:

> **Induction Hypothesis $\mathrm{UB}(d, h)$:** Let $S \cong \Pi^h_d$ be any height-$h$ $d$-ary sub-pyramid with root $v$. For every target $\tau \in \{0, \frac{1}{2}, 1\}$ and every initial state on $S$ in which $b(x) = w(x) = 0$ for all $x \in S \setminus \{v\}$, $b(v) = 0$, and $w(v) = 0$ if $\tau \in \{\frac{1}{2}, 1\}$ (or $w(v) \in \{0, \frac{1}{2}\}$ if $\tau = 0$), there exist two finite sequences of valid half-pebbling moves touching only vertices of $S$ — a **build phase** $\mathcal{B}(S, \tau)$ and a **cleanup phase** $\mathcal{C}(S, \tau)$ — such that:
> 1. **Root isolation:** $\mathcal{B}(S, \tau)$ never modifies $b(v)$ or $w(v)$ until its very last move, which fires $v$ via rule (iii), sets $w(v) \leftarrow 0$ and $b(v) \leftarrow \tau$, and leaves $b(x) = 0$ for all $x \in S \setminus \{v\}$. $\mathcal{C}(S, \tau)$ never modifies $b(v)$ or $w(v)$ at all.
> 2. **Build peak inside $S \setminus \{v\}$:** At every configuration during $\mathcal{B}(S, \tau)$, the total pebble weight inside $S \setminus \{v\}$ is at most $M_{d, h}$. At the configuration immediately *preceding* the final firing of $v$, the weight inside $S \setminus \{v\}$ is at most $M_{d, h} - \frac{d-1}{2}$ (for $h \ge 3$) or $d$ (for $h = 2$). Immediately *after* the final firing of $v$, all black weights in $S \setminus \{v\}$ are $0$ and the total white weight inside $S \setminus \{v\}$ is at most $M_{d, h} - d$.
> 3. **Cleanup peak inside $S \setminus \{v\}$:** Starting from the configuration produced by $\mathcal{B}(S, \tau)$ (with $b(v)$ arbitrarily kept at $\tau$ or decreased to $0$), $\mathcal{C}(S, \tau)$ clears all white pebbles in $S \setminus \{v\}$ to $0$ (leaving $S \setminus \{v\}$ completely empty) while keeping the total pebble weight inside $S \setminus \{v\}$ at most $M_{d, h}$ at every configuration.

**Base case ($h = 2$).** Here $M_{d, 2} = d$, and $S \setminus \{v\}$ consists of the $d$ leaves $u_0, \dots, u_{d-1}$.
- $\mathcal{B}(S, \tau)$: Place $b(u_j) = 1$ sequentially for $j = 0, \dots, d-1$ (weight in $S \setminus \{v\}$ rises to $d = M_{d, 2}$). Then fire $v$ via rule (iii): set $w(v) \leftarrow 0$, $b(v) \leftarrow \tau$, and simultaneously drop $b(u_j) \leftarrow 0$ for all $j = 0, \dots, d-1$. Remaining weight in $S \setminus \{v\}$ is $0 = M_{d, 2} - d$.
- $\mathcal{C}(S, \tau)$: Empty sequence (no white pebbles remain in $S \setminus \{v\}$).

All three properties of $\mathrm{UB}(d, 2)$ hold verbatim.

**Inductive step ($h - 1 \to h$, for $h \ge 3$).** Assume $\mathrm{UB}(d, h-1)$. Let $S \cong \Pi^h_d$ have root $v$ and children $u_0, \dots, u_{d-1}$ at level $h - 2$, rooting principal height-$(h-1)$ sub-pyramids $P_0, \dots, P_{d-1}$. Crucially, for every $j \neq j'$, **$u_j \notin P_{j'}$** (as noted in §1.1).

Define $\mathcal{B}(S, \tau)$ as follows (tracking total weight inside $S \setminus \{v\}$, since $v$ is untouched until the final step):
1. **Stage 1 (for $j = 0, 1, \dots, d-2$ sequentially):**
   At the start of iteration $j$, the only pebbled nodes in $S \setminus \{v\}$ are $u_0, \dots, u_{j-1}$, each carrying $b(u_i) = \frac{1}{2}$ and $w(u_i) = 0$. Since $\{u_0, \dots, u_{j-1}\} \cap P_j = \emptyset$, the sub-pyramid $P_j$ is completely empty. Run $\mathcal{B}(P_j, \frac{1}{2})$ followed immediately by $\mathcal{C}(P_j, \frac{1}{2})$ (keeping $b(u_j) = \frac{1}{2}$ untouched during $\mathcal{C}(P_j, \frac{1}{2})$).
   - *Peak check inside $S \setminus \{v\}$:*
     - During $\mathcal{B}(P_j, \frac{1}{2})$ before its final firing of $u_j$: the weight outside $P_j \setminus \{u_j\}$ in $S \setminus \{v\}$ is $\frac{j}{2}$, while by $\mathrm{UB}(d, h-1)$ the weight inside $P_j \setminus \{u_j\}$ is at most $M_{d, h-1}$, giving at most $M_{d, h-1} + \frac{j}{2} < M_{d, h}$.
     - Immediately after the final firing of $u_j$: $b(u_j) = \frac{1}{2}$, white weight in $P_j \setminus \{u_j\}$ is at most $M_{d, h-1} - d$, and outside weight is $\frac{j}{2}$, giving at most $M_{d, h-1} - d + \frac{j+1}{2} < M_{d, h}$.
     - During $\mathcal{C}(P_j, \frac{1}{2})$: the weight in $(S \setminus \{v\}) \setminus (P_j \setminus \{u_j\})$ is exactly $b(u_0) + \dots + b(u_j) = \frac{j+1}{2} \le \frac{d-1}{2}$, while inside $P_j \setminus \{u_j\}$ the weight is at most $M_{d, h-1}$, giving total weight in $S \setminus \{v\}$ at most $M_{d, h-1} + \frac{d-1}{2} = M_{d, h}$.
   - At the end of iteration $j$, $P_j \setminus \{u_j\}$ is empty and $b(u_0) = \dots = b(u_j) = \frac{1}{2}$.
2. **Stage 2 (last sub-pyramid $P_{d-1}$):**
   Now the only pebbled nodes in $S \setminus \{v\}$ are $u_0, \dots, u_{d-2}$ (each with $b = \frac{1}{2}$), all outside $P_{d-1}$, so $P_{d-1}$ is completely empty. Run $\mathcal{B}(P_{d-1}, 1)$ (deferring $\mathcal{C}(P_{d-1}, 1)$ to Stage 4).
   - *Peak check inside $S \setminus \{v\}$:* Before firing $u_{d-1}$, weight in $P_{d-1} \setminus \{u_{d-1}\}$ is $\le M_{d, h-1}$ and outside is $\frac{d-1}{2}$, total $\le M_{d, h-1} + \frac{d-1}{2} = M_{d, h}$. After firing $u_{d-1}$, $b(u_{d-1}) = 1$, all other black weights in $P_{d-1}$ are $0$, and white weight in $P_{d-1} \setminus \{u_{d-1}\}$ is $\le M_{d, h-1} - d$ (so total weight in $S \setminus \{v\}$ is $\le \frac{d-1}{2} + 1 + M_{d, h-1} - d = M_{d, h} - d + 1 < M_{d, h}$).
3. **Stage 3 (top up $u_0, \dots, u_{d-2}$ and fire $v$):**
   For $j = 0, \dots, d-2$, apply rule (ii) to set $w(u_j) = \frac{1}{2}$ (bringing $b(u_j) + w(u_j) = 1$, obeying Vanderzwet's stricter rule). At the end of these $d-1$ moves, all $d$ children $u_0, \dots, u_{d-1}$ have weight $1$ (total $d$), and the remaining pebbles in $S \setminus \{v\}$ are purely white inside $P_{d-1} \setminus \{u_{d-1}\}$ of weight at most $M_{d, h-1} - d$. Thus total weight inside $S \setminus \{v\}$ immediately before firing $v$ is at most:
   $$d + (M_{d, h-1} - d) \;=\; M_{d, h-1} \;=\; M_{d, h} - \frac{d-1}{2} \;\le\; M_{d, h}.$$
   Now fire $v$ via rule (iii): set $w(v) \leftarrow 0$, $b(v) \leftarrow \tau$, and simultaneously drop $b(u_j) \leftarrow 0$ for all $j = 0, \dots, d-1$. All black weights in $S \setminus \{v\}$ are now $0$, and the remaining white weight in $S \setminus \{v\}$ consists of $w(u_0) = \dots = w(u_{d-2}) = \frac{1}{2}$ plus $\le M_{d, h-1} - d$ inside $P_{d-1} \setminus \{u_{d-1}\}$, totaling at most:
   $$\frac{d-1}{2} + (M_{d, h-1} - d) \;=\; M_{d, h} - d.$$

Define $\mathcal{C}(S, \tau)$ (never touching $v$):
4. **Stage 4a (clean $P_{d-1}$):**
   Run $\mathcal{C}(P_{d-1}, 1)$. Since $\{u_0, \dots, u_{d-2}\} \cap P_{d-1} = \emptyset$, the weight in $(S \setminus \{v\}) \setminus (P_{d-1} \setminus \{u_{d-1}\})$ is exactly $\sum_{j=0}^{d-2} w(u_j) = \frac{d-1}{2}$, while inside $P_{d-1} \setminus \{u_{d-1}\}$ the weight is $\le M_{d, h-1}$ by $\mathrm{UB}(d, h-1)$. Total weight in $S \setminus \{v\}$ is at most $M_{d, h-1} + \frac{d-1}{2} = M_{d, h}$. Afterwards, $P_{d-1}$ is completely empty.
5. **Stage 4b (clean $w(u_0), \dots, w(u_{d-2})$ sequentially):**
   For $j = 0, 1, \dots, d-2$, at the start of iteration $j$, the only pebbled vertices in $S \setminus \{v\}$ are $u_j, u_{j+1}, \dots, u_{d-2}$, each holding $w = \frac{1}{2}$ and $b = 0$. Since $\{u_{j+1}, \dots, u_{d-2}\} \cap P_j = \emptyset$, $P_j \setminus \{u_j\}$ is completely empty and $w(u_j) = \frac{1}{2}, b(u_j) = 0$. Run $\mathcal{B}(P_j, 0)$ followed by $\mathcal{C}(P_j, 0)$.
   - *Peak check inside $S \setminus \{v\}$:*
     - Before $\mathcal{B}(P_j, 0)$ fires $u_j$: the weight in $(S \setminus \{v\}) \setminus (P_j \setminus \{u_j\})$ is $\sum_{i=j}^{d-2} w(u_i) = \frac{d-1-j}{2} \le \frac{d-1}{2}$, while weight in $P_j \setminus \{u_j\}$ is $\le M_{d, h-1}$, giving total weight in $S \setminus \{v\}$ at most $M_{d, h-1} + \frac{d-1}{2} = M_{d, h}$.
     - At the final firing of $u_j$ in $\mathcal{B}(P_j, 0)$: $w(u_j) \leftarrow 0$, $b(u_j) = 0$, and white weight in $P_j \setminus \{u_j\}$ is $\le M_{d, h-1} - d$.
     - During $\mathcal{C}(P_j, 0)$: weight outside $P_j \setminus \{u_j\}$ in $S \setminus \{v\}$ is $\frac{d-2-j}{2} < \frac{d-1}{2}$, while inside $P_j \setminus \{u_j\}$ weight is $\le M_{d, h-1}$, giving total $< M_{d, h}$.
   - After iteration $j = d-2$, all of $S \setminus \{v\}$ is completely empty.

This completes the induction for $\mathrm{UB}(d, h)$.

**Completing the root-pebbling of $\Pi^h_d$.** Run $\mathcal{B}(\Pi^h_d, 1)$, then apply rule (i) to drop $b(\mathrm{root})$ from $1$ to $0$, then run $\mathcal{C}(\Pi^h_d, 1)$.
- Before the final firing of $\mathrm{root}$ in $\mathcal{B}(\Pi^h_d, 1)$, $b(\mathrm{root}) = w(\mathrm{root}) = 0$, so total weight on $\Pi^h_d$ equals weight in $\Pi^h_d \setminus \{\mathrm{root}\} \le M_{d, h}$.
- Immediately after firing $\mathrm{root}$, $b(\mathrm{root}) = 1$ and weight in $\Pi^h_d \setminus \{\mathrm{root}\}$ is at most $M_{d, h} - d$, so total weight is at most $1 + M_{d, h} - d \le M_{d, h} - 1 < M_{d, h}$.
- After dropping $b(\mathrm{root}) \leftarrow 0$, during $\mathcal{C}(\Pi^h_d, 1)$ we have $b(\mathrm{root}) = w(\mathrm{root}) = 0$, so total weight on $\Pi^h_d$ is at most $M_{d, h}$, ending empty.

Hence $\mathrm{FR}(\Pi^h_d) \le \mathrm{FR}_{1/2}(\Pi^h_d) \le M_{d, h} = \frac{d-1}{2} h + 1$. $\square$

---

## 3. Theorem 2: Shifted Blowup $G'(\Pi^h_d, c)$, Klawe Niceness, and Bidirectional Half-Overhead Sliding

### 3.1 The Shifted Pyramid Blowup $G'(\Pi^h_d, c)$ and Interval-Containment Reachability

Given integers $d \ge 2$, $h \ge 2$, and $c \ge 1$, set $s := c(d-1)$. We first recall Cook et al.'s unpruned $c$-blowup $G(\Pi^h_d, c)$: each vertex $v = (r, \mathrm{col}) \in \Pi^h_d$ is replaced by $c$ copies $v[0], \dots, v[c-1]$, which we identify linearly on level $r$ as $(r, \mathrm{col}\cdot c + i)$ for $i \in \{0, \dots, c-1\}$ (so level $r$ has $c\big(1 + (h-1-r)(d-1)\big)$ vertices indexed $(r, p)$ for $0 \le p < c(1 + (h-1-r)(d-1))$); each directed edge $(u, v)$ of $\Pi^h_d$ becomes the complete bipartite graph $K_{c, c}$ from $u[0..c-1]$ to $v[0..c-1]$; and a single sink vertex $s_{\mathrm{root}}$ is added with incoming edges from the $c$ root copies $(h-1, 0), \dots, (h-1, c-1)$.

To obtain a Klawe-nice subgraph **$G'(\Pi^h_d, c) \subseteq G(\Pi^h_d, c)$**, we prune edges identically to Cook et al.'s tree construction (`1005.2642` §4.2, `paper.tex` lines 1915–1920):
- For every internal vertex $v = (r, \mathrm{col}) \in \Pi^h_d$ ($r \ge 1$) with children $u_0, \dots, u_{d-1}$ where $u_j = (r-1, \mathrm{col} + j)$, and every $i \in \{0, \dots, c-1\}$, the copy $v[i] = (r, p)$ (where $p = \mathrm{col}\cdot c + i$) retains edges from:
  - $u_0[i], \dots, u_0[c-1]$ (indices $p, \dots, (\mathrm{col}+1)c - 1$),
  - all $c$ copies of every middle child $u_1, \dots, u_{d-2}$, and
  - $u_{d-1}[0], \dots, u_{d-1}[i]$ (indices $(\mathrm{col}+d-1)c, \dots, p + c(d-1)$).
- Equivalently, in global level-$r$ coordinates $(r, p)$, **every vertex $(r, p)$ at level $r \ge 1$ has the exact contiguous $(s+1)$-window of children**:
  $$\mathrm{ch}_{G'}(r, p) \;=\; \big\{(r-1, q) : p \le q \le p + s\big\}, \qquad s = c(d-1),$$
  and $s_{\mathrm{root}}$ has the $c$ children $\{(h-1, 0), \dots, (h-1, c-1)\}$.
  Notice that for every valid $(r, p)$ with $p \le c(1 + (h-1-r)(d-1)) - 1$, its rightmost child index satisfies $p + s \le c(1 + (h-r)(d-1)) - 1$, so every window lies strictly inside level $r - 1$.

For each vertex $a = (r, p) \in V(G'(\Pi^h_d, c)) \setminus \{s_{\mathrm{root}}\}$, define its **leaf interval**:
$$I(a) \;:=\; [L(a), R(a)] \;:=\; [p, \; p + r s].$$
Write $a \to^* b$ if there is a directed path from $b$ up to $a$ (i.e., $b$ is a descendant of $a$, with $a \to^* a$).

**Lemma 3 (Exact Interval-Containment Characterization).**
*In $G'(\Pi^h_d, c)$:*
1. *For any two vertices $a = (r_1, p_1)$ and $b = (r_2, p_2)$ in $V(G'(\Pi^h_d, c)) \setminus \{s_{\mathrm{root}}\}$,*
   $$a \to^* b \quad \Longleftrightarrow \quad I(b) \subseteq I(a) \quad \Longleftrightarrow \quad L(a) \le L(b) \;\text{ and }\; R(b) \le R(a).$$
2. *Every vertex $a \in V(G'(\Pi^h_d, c))$ satisfies $s_{\mathrm{root}} \to^* a$.*

*Proof.*
(1) Since $R(a) - L(a) = r_1 s$ and $R(b) - L(b) = r_2 s$ with $s = c(d-1) \ge 1$, the containment $I(b) \subseteq I(a)$ is equivalent to $r_1 \ge r_2$ and $p_1 \le p_2 \le p_1 + (r_1 - r_2) s$.
We prove by induction on $\Delta = r_1 - r_2 \ge 0$ that $(r_1, p_1) \to^* (r_2, p_2)$ iff $p_1 \le p_2 \le p_1 + \Delta s$.
For $\Delta = 0$, levels are equal, so reachability holds iff $p_1 = p_2$.
For $\Delta \ge 1$, $(r_1, p_1) \to^* (r_2, p_2)$ iff there exists a child $(r_1 - 1, q)$ of $(r_1, p_1)$ (so $p_1 \le q \le p_1 + s$) such that $(r_1 - 1, q) \to^* (r_2, p_2)$, which by induction holds iff $q \le p_2 \le q + (\Delta - 1)s$. Such a $q \in [p_1, p_1 + s]$ exists iff the integer intervals $[p_1, p_1 + s]$ and $[p_2 - (\Delta - 1)s, p_2]$ intersect, i.e., $p_1 \le p_2$ and $p_2 - (\Delta - 1)s \le p_1 + s$, which is $p_1 \le p_2 \le p_1 + \Delta s$.

(2) Given $a = (r, p)$ with $0 \le r \le h-1$ and $0 \le p \le (c - 1) + (h - 1 - r)s$, set $p^* := \max(0, \; p - (h - 1 - r)s)$. Then $0 \le p^* \le c - 1$ and $p^* \le p \le p^* + (h - 1 - r)s$, so $(h-1, p^*) \to^* (r, p)$ by (1), and since $(h-1, p^*) \in \mathrm{ch}_{G'}(s_{\mathrm{root}})$, we have $s_{\mathrm{root}} \to^* a$. $\square$

### 3.2 Klawe Niceness of $G'(\Pi^h_d, c)$

Recall **Klawe's niceness conditions** (Klawe 1985; Cook et al. `1005.2642` Def. `d:nice`, `paper.tex` lines 1885–1899): a DAG $G$ is **nice** if:
1. If $u_1, u_2$ are children of a vertex $u$, then $B(u_1) = B(u_2)$ (equal black pebbling cost, with sliding allowed).
2. If $u_1, u_2$ are distinct children of a vertex $u$, there is no path between $u_1$ and $u_2$.
3. If $u, u_1, \dots, u_m$ are pairwise incomparable vertices (an antichain: no path between any two), then there exist pairwise vertex-disjoint directed paths $P_1, \dots, P_m$ from leaves to $u_1, \dots, u_m$ such that no vertex on any $P_i$ has a path to or from $u$.

**Lemma 4 (Klawe Niceness of $G'(\Pi^h_d, c)$).** *For all $d \ge 2$, $h \ge 2$, and $c \ge 1$, the DAG $G'(\Pi^h_d, c)$ is nice.*

*Proof.*
- **Condition 1:** For any level $r \in \{0, \dots, h-1\}$ and any $p, p' \in \{0, \dots, c(1+(h-1-r)(d-1))-1\}$, the descendant cone of $(r, p)$ is $\{(r', q) : 0 \le r' \le r,\; p \le q \le p + (r - r')s\}$ by Lemma 3(1). The horizontal translation $(r', q) \mapsto (r', q + (p' - p))$ maps the cone of $(r, p)$ bijectively onto the cone of $(r, p')$ and preserves every edge $(r'-1, q_2) \to (r', q_1)$ (since $q_1 \le q_2 \le q_1 + s$ is shift-invariant). Thus all vertices on the same level have isomorphic descendant sub-DAGs and hence identical black pebbling cost. Since every vertex $u \in V(G'(\Pi^h_d, c))$ (including $s_{\mathrm{root}}$) has all its children on the same level, Condition 1 holds.
- **Condition 2:** Every edge strictly increases the level ($r - 1 \to r$, or $h - 1 \to s_{\mathrm{root}}$). All children of any vertex $u$ (including $s_{\mathrm{root}}$) lie on the same level, so no path exists between distinct children.
- **Condition 3:** Let $A = \{u, u_1, \dots, u_m\}$ be an antichain in $G'(\Pi^h_d, c)$. If $m = 0$, the condition is vacuous. If $m \ge 1$, then $s_{\mathrm{root}} \notin A$ by Lemma 3(2) (since $s_{\mathrm{root}}$ is comparable to every vertex). Thus every vertex $a \in A$ lies in $V(G') \setminus \{s_{\mathrm{root}}\}$ and has a well-defined interval $I(a) = [L(a), R(a)]$.

  For any two distinct $a, b \in A$, incomparability ($a \not\to^* b$ and $b \not\to^* a$) together with Lemma 3(1) says neither $I(a)$ nor $I(b)$ contains the other. Therefore, **either** ($L(a) < L(b)$ and $R(a) < R(b)$) **or** ($L(b) < L(a)$ and $R(b) < R(a)$). Write $a \prec b$ in the first case; this defines a strict linear order on $A$.

  For each $i \in \{1, \dots, m\}$, define the leaf-to-$u_i$ path $P_i$:
  - If $u_i \prec u$: let $P_i := \{(r, L(u_i)) : 0 \le r \le r(u_i)\}$ be the **leftmost path** to $u_i$. Every vertex $w = (r, L(u_i)) \in P_i$ satisfies $L(w) = L(u_i)$ and $R(w) = L(u_i) + r s \le R(u_i)$ (and $P_i$ is a valid path from leaf $(0, L(u_i))$ to $u_i$ since $(r-1, p) \in \mathrm{ch}_{G'}(r, p)$).
  - If $u \prec u_i$: let $P_i := \{(r, R(u_i) - r s) : 0 \le r \le r(u_i)\}$ be the **rightmost path** to $u_i$. Every vertex $w = (r, R(u_i) - r s) \in P_i$ satisfies $R(w) = R(u_i)$ and $L(w) = R(u_i) - r s \ge L(u_i)$ (valid since $(r-1, q + s) \in \mathrm{ch}_{G'}(r, q)$).

  We verify the two requirements:
  1. *No path between $u$ and any $w \in P_i$:*
     - If $u_i \prec u$, then $L(w) = L(u_i) < L(u)$ and $R(w) \le R(u_i) < R(u)$. By Lemma 3(1), $u \to^* w$ would require $L(u) \le L(w)$ (false), and $w \to^* u$ would require $R(u) \le R(w)$ (false).
     - If $u \prec u_i$, then $R(w) = R(u_i) > R(u)$ and $L(w) \ge L(u_i) > L(u)$. By Lemma 3(1), $u \to^* w$ would require $R(w) \le R(u)$ (false), and $w \to^* u$ would require $L(w) \le L(u)$ (false).
  2. *Pairwise vertex-disjointness of $P_i$ and $P_j$ ($i \neq j$):*
     - If $u_i, u_j \prec u$: all vertices of $P_i$ have $L = L(u_i)$ and all vertices of $P_j$ have $L = L(u_j) \neq L(u_i)$, hence disjoint.
     - If $u \prec u_i, u_j$: all vertices of $P_i$ have $R = R(u_i)$ and all vertices of $P_j$ have $R = R(u_j) \neq R(u_i)$, hence disjoint.
     - If $u_i \prec u \prec u_j$: every $w \in P_i$ satisfies $R(w) \le R(u_i) < R(u) < R(u_j)$, whereas every $w' \in P_j$ satisfies $R(w') = R(u_j)$, hence disjoint. $\square$

### 3.3 Exact Black Pebbling Number $B(G'(\Pi^h_d, c))$

**Lemma 5 (Exact Black Pebbling Number of $G'(\Pi^h_d, c)$).**
*For all $d \ge 2$, $h \ge 2$, and $c \ge 1$, the black pebbling number (with black sliding allowed) of $G'(\Pi^h_d, c)$ satisfies*
$$B\big(G'(\Pi^h_d, c)\big) \;=\; c\big((d-1)(h-1) + 1\big).$$

*Proof.* Set $s := c(d-1)$ and $K := c((d-1)(h-1) + 1) = (h-1)s + c$.

**Lower bound ($B \ge K$).** Consider any valid black pebbling (with black sliding allowed) of $G'(\Pi^h_d, c)$ ending with a black pebble on $s_{\mathrm{root}}$. Let $t \ge 1$ be the *first* time at which every directed path from a leaf to $s_{\mathrm{root}}$ contains at least one black pebble (such a $t$ exists since $s_{\mathrm{root}}$ is pebbled at the end and no path is blocked at $t = 0$).
At step $t$, the newly pebbled vertex $v_0$ must be a **leaf** (if an internal vertex $v$ were pebbled at step $t$, then all children of $v$ already carried pebbles at $t - 1$, so every leaf-to-$s_{\mathrm{root}}$ path through $v$ was already blocked at $t - 1$, contradicting the minimality of $t$). Because $v_0$ is a leaf, no black sliding occurs at step $t$: the set of black pebbles at time $t$ is $B_t = B_{t-1} \cup \{v_0\}$.

Choose a leaf-to-$s_{\mathrm{root}}$ path $P = (v_0, v_1, \dots, v_{h-1}, s_{\mathrm{root}})$ that was completely unpebbled at $t - 1$ (so $v_r$ lies at level $r$ for $r = 0, \dots, h-1$). Define the set of **off-path siblings** of $P$:
$$S \;:=\; \big\{ u \in V(G') \setminus P : u \in \mathrm{ch}_{G'}(w) \text{ for some } w \in P \big\}.$$
At level $h - 1$, $s_{\mathrm{root}}$ contributes $c - 1$ vertices to $S$; for each $r \in \{1, \dots, h-1\}$, $v_r$ contributes $(s + 1) - 1 = s$ vertices at level $r - 1$ to $S$. Since these levels are distinct, $|S| = (c - 1) + (h - 1)s = K - 1$.

For each $u \in S$ at level $r = r(u) \in \{0, \dots, h-1\}$, we have $u \neq v_r$ on the same level $r$, so either $L(u) < L(v_r)$ (and $R(u) < R(v_r)$) or $L(u) > L(v_r)$ (and $R(u) > R(v_r)$). Define the leaf-to-$u$ path $Q_u$:
- if $L(u) < L(v_r)$, let $Q_u$ be the leftmost path to $u$ (constant $L$-coordinate $L(u)$);
- if $L(u) > L(v_r)$, let $Q_u$ be the rightmost path to $u$ (constant $R$-coordinate $R(u)$).

We verify that $\{Q_u : u \in S\} \cup \{P\}$ are **pairwise vertex-disjoint**:
1. *$Q_u \cap P = \emptyset$:* Any vertex of $P$ at level $r' \le r$ is $v_{r'}$, which is a descendant of $v_r$, so $L(v_r) \le L(v_{r'})$ and $R(v_{r'}) \le R(v_r)$ by Lemma 3(1). If $Q_u$ is leftmost, every $w \in Q_u$ has $L(w) = L(u) < L(v_r) \le L(v_{r'})$, so $w \neq v_{r'}$. If $Q_u$ is rightmost, every $w \in Q_u$ has $R(w) = R(u) > R(v_r) \ge R(v_{r'})$, so $w \neq v_{r'}$.
2. *$Q_u \cap Q_{u'} = \emptyset$ for distinct $u, u' \in S$:* Let $r = r(u)$ and $r' = r(u')$.
   - *Both leftmost:* If $r = r'$, then $L(u) \neq L(u')$ since $u \neq u'$ on the same level. If $r < r'$, then $u$ is a child of $v_{r+1}$, and $v_{r+1}$ is a descendant of $v_{r'}$ (since $r + 1 \le r'$), so $L(u) \ge L(v_{r+1}) \ge L(v_{r'}) > L(u')$ by Lemma 3(1). Thus $L(u) \neq L(u')$ in all cases, so $Q_u$ and $Q_{u'}$ are disjoint.
   - *Both rightmost:* Symmetrically, if $r < r'$, then $R(u) \le R(v_{r+1}) \le R(v_{r'}) < R(u')$, so $R(u) \neq R(u')$ and $Q_u \cap Q_{u'} = \emptyset$.
   - *One leftmost ($u$) and one rightmost ($u'$):* Suppose $w \in Q_u \cap Q_{u'}$. Then $L(w) = L(u)$, $R(w) = R(u')$, $R(w) \le R(u) < R(v_r)$, and $L(w) \ge L(u') > L(v_{r'})$. If $r \le r'$, then $v_r$ is a descendant of $v_{r'}$, giving $R(u') = R(w) < R(v_r) \le R(v_{r'}) < R(u')$, a contradiction. If $r > r'$, then $v_{r'}$ is a descendant of $v_r$, giving $L(u) = L(w) > L(v_{r'}) \ge L(v_r) > L(u)$, a contradiction.

For every $u \in S$ at level $r$, concatenating $Q_u$ with the edge $u \to P(r+1)$ and the suffix of $P$ from $P(r+1)$ to $s_{\mathrm{root}}$ produces a leaf-to-$s_{\mathrm{root}}$ path that avoids $v_0$ and contains no pebbles on $P$ at time $t - 1$. Since this path is blocked at time $t$ (and $B_t = B_{t-1} \cup \{v_0\}$), $Q_u$ must contain at least one black pebble of $B_{t-1}$. As the $K$ sets $\{Q_u\}_{u \in S} \cup \{\{v_0\}\}$ are pairwise disjoint, $|B_t| \ge |S| + 1 = K$.

**Upper bound ($B \le K$).** Recursively pebble any node $v = (r, p)$ (leaving only $v$ pebbled) with at most $r s + 1$ black pebbles: for $r = 0$, place $1$ pebble on leaf $v$; for $r \ge 1$, recursively pebble the $s + 1$ children $(r-1, p), \dots, (r-1, p+s)$ in order, keeping $1$ pebble on each completed child (so pebbling the $(k+1)$-th child uses at most $k + ((r-1)s + 1) \le s + (r-1)s + 1 = r s + 1$ pebbles), then black-slide the last child to $v$ and drop the other $s$ children. Finally, pebble the $c$ children $(h-1, 0), \dots, (h-1, c-1)$ of $s_{\mathrm{root}}$ sequentially, using at most $(c - 1) + ((h-1)s + 1) = K$ pebbles, and slide $(h-1, c-1)$ to $s_{\mathrm{root}}$. $\square$

### 3.4 Bidirectional Schedule LR/RL Half-Overhead Sliding Lemma

We now eliminate half of the generic $+1$ black-sliding discretization penalty of Cook et al. (`1005.2642` §4.2) for binary pyramids $\Pi_h$ ($d = 2$) by simulating each fractional black-sliding move directly inside $G'(\Pi_h, c)$ using black sliding along the pruned $(c+1)$-window edges.

**Lemma 6 (Bidirectional LR/RL Half-Overhead Lemma).**
*Fix $c \ge 1$ and let $v \in \Pi_h$ be an internal vertex with left child $u_L$ and right child $u_R$. In $G'(\Pi_h, c)$, recall that $v[i]$ ($i \in \{0, \dots, c-1\}$) has children $u_L[i], \dots, u_L[c-1]$ and $u_R[0], \dots, u_R[i]$. Suppose every copy $u_L[0..c-1]$ and $u_R[0..c-1]$ currently carries a pebble (black or white), and we are given arbitrary subsets:*
- *$P_v \subseteq \{0, \dots, c-1\}$ of currently empty copies of $v$ to black-pebble,*
- *$A_L \subseteq \{0, \dots, c-1\}$ of currently black-pebbled copies of $u_L$ to remove,*
- *$A_R \subseteq \{0, \dots, c-1\}$ of currently black-pebbled copies of $u_R$ to remove.*

*Define two legal black-sliding micro-schedules transforming the initial configuration (of weight $W_{\mathrm{start}}$) to the final configuration (of weight $W_{\mathrm{end}} = W_{\mathrm{start}} + |P_v| - |A_L| - |A_R|$):*
- ***Schedule LR:*** *For $i = 0, 1, \dots, c-1$ in increasing order: if $i \in P_v \cap A_L$, black-slide $u_L[i] \to v[i]$; otherwise, if $i \in P_v$ place a black pebble on $v[i]$, and if $i \in A_L$ remove the black pebble from $u_L[i]$. After $i = c - 1$, remove all black pebbles in $\{u_R[k] : k \in A_R\}$.*
- ***Schedule RL:*** *For $i = c-1, c-2, \dots, 0$ in decreasing order: if $i \in P_v \cap A_R$, black-slide $u_R[i] \to v[i]$; otherwise, if $i \in P_v$ place a black pebble on $v[i]$, and if $i \in A_R$ remove the black pebble from $u_R[i]$. After $i = 0$, remove all black pebbles in $\{u_L[j] : j \in A_L\}$.*

*Then both schedules consist solely of legal black-white pebbling moves (with black sliding) on $G'(\Pi_h, c)$, and the smaller of their two peak weights satisfies:*
$$\min\big(\mathrm{peak}_{\mathrm{LR}},\, \mathrm{peak}_{\mathrm{RL}}\big) \;\le\; \max\big(W_{\mathrm{start}},\, W_{\mathrm{end}}\big) + \left\lfloor \frac{c}{2} \right\rfloor.$$

*Proof.* **Legality:** In Schedule LR, right before processing index $i$, the only removed pebbles are $\{u_L[j] : j \in A_L,\, j < i\}$, so every child $u_L[j]$ ($j \ge i$) and $u_R[k]$ ($k \le i$) of $v[i]$ is still pebbled; in particular, $u_L[i]$ is a child of $v[i]$, so black-sliding $u_L[i] \to v[i]$ (when $i \in P_v \cap A_L$) or placing $v[i]$ (when $i \in P_v \setminus A_L$) is valid. Symmetrically, in Schedule RL, right before processing index $i$, only $\{u_R[k] : k \in A_R,\, k > i\}$ have been removed, so every child of $v[i]$ is still pebbled and $u_R[i] \in \mathrm{ch}_{G'}(v[i])$.

**Peak bound:** During the loop of Schedule LR, each step $i \in P_v \cap A_L$ changes the weight by $0$, each $i \in P_v \setminus A_L$ changes it by $+1$, and each $i \in A_L \setminus P_v$ changes it by $-1$; the final removals of $A_R$ only decrease weight. Therefore:
$$\mathrm{peak}_{\mathrm{LR}} - W_{\mathrm{start}} \;=\; \max_{0 \le x \le c} f_{\mathrm{LR}}(x), \qquad f_{\mathrm{LR}}(x) \;:=\; |P_v \cap [0, x)| - |A_L \cap [0, x)|.$$
Symmetrically:
$$\mathrm{peak}_{\mathrm{RL}} - W_{\mathrm{start}} \;=\; \max_{0 \le y \le c} f_{\mathrm{RL}}(y), \qquad f_{\mathrm{RL}}(y) \;:=\; |P_v \cap [y, c)| - |A_R \cap [y, c)|.$$
Let $x, y \in \{0, \dots, c\}$ attain these maxima, and set $D := |P_v| - |A_L| - |A_R| = W_{\mathrm{end}} - W_{\mathrm{start}}$ and $B := \max(0, D) = \max(W_{\mathrm{start}}, W_{\mathrm{end}}) - W_{\mathrm{start}}$. We claim that
$$f_{\mathrm{LR}}(x) + f_{\mathrm{RL}}(y) \;\le\; c + 2B.$$
- *Case 1 ($x \le y$):* The intervals $[0, x)$ and $[y, c)$ are disjoint, so
  $$f_{\mathrm{LR}}(x) + f_{\mathrm{RL}}(y) \;\le\; |P_v \cap [0, x)| + |P_v \cap [y, c)| \;\le\; |P_v| \;\le\; c \;\le\; c + 2B.$$
- *Case 2 ($x > y$):* Partition $\{0, \dots, c-1\}$ into $L := [0, y)$, $M := [y, x)$, and $R := [x, c)$. Using $|A_L \cap (L \cup M)| = |A_L| - |A_L \cap R|$ and $|A_R \cap (M \cup R)| = |A_R| - |A_R \cap L|$, we have
  \begin{align*}
  f_{\mathrm{LR}}(x) + f_{\mathrm{RL}}(y)
  &= \big(|P_v \cap L| + |P_v \cap M| + |P_v \cap M| + |P_v \cap R|\big) - |A_L \cap (L \cup M)| - |A_R \cap (M \cup R)| \\
  &= \big(|P_v| - |A_L| - |A_R|\big) + |P_v \cap M| + |A_L \cap R| + |A_R \cap L| \\
  &\le D + |M| + |R| + |L| \;=\; D + c \;\le\; B + c \;\le\; c + 2B.
  \end{align*}

In both cases, $\big(f_{\mathrm{LR}}(x) - B\big) + \big(f_{\mathrm{RL}}(y) - B\big) \le c$. Since both summands are integers, their minimum is at most $\lfloor c/2 \rfloor$, which yields $\min(\mathrm{peak}_{\mathrm{LR}}, \mathrm{peak}_{\mathrm{RL}}) - \max(W_{\mathrm{start}}, W_{\mathrm{end}}) \le \lfloor c/2 \rfloor$. $\square$

### 3.5 Proof of Theorem 2

**Theorem 2.** *For all integers $d \ge 2$ and $h \ge 2$:*
1. *For standard binary pyramids ($d = 2$):*
   $$\mathrm{FR}(\Pi_h) \;\ge\; \frac{h}{2} - \frac{1}{2}, \qquad \mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_h) \;\ge\; \frac{h}{2}.$$
2. *For general $d$-ary pyramids ($d \ge 2$):*
   $$\mathrm{FR}(\Pi^h_d) \;\ge\; \frac{d-1}{2} h - \frac{d}{2}, \qquad \mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi^h_d) \;\ge\; \frac{d-1}{2} h - \frac{d-2}{2}.$$

*Proof.* Let $\pi$ be any valid fractional root-pebbling of $\Pi^h_d$ of cost $p = \mathrm{cost}(\pi)$ (under either $b(\mathrm{root}) = 1$ or $p(\mathrm{root}) = 1$). By Lemma 1 and Lemma 2, there exist an integer $c_0 \ge 1$ and a valid fractional root-pebbling $\tilde{\pi}$ of $\Pi^h_d$ (in the same sliding/non-sliding model) with $\mathrm{cost}(\tilde{\pi}) \le p$, $\tilde{w}_t(\ell) = 0$ on all leaves $\ell$, and all weights integer multiples of $1/c_0$.

For any integer $k \ge 1$, set $c := k c_0$; then $\tilde{\pi}$ is also a valid $1/c$-discretized pebbling of cost $\le p$. We compile $\tilde{\pi}$ into a **persistent** whole black-white pebbling (starting at $(\emptyset, \emptyset)$ and ending at $(\{s_{\mathrm{root}}\}, \emptyset)$, with black sliding allowed) of the nice DAG $G'(\Pi^h_d, c)$:
- Maintain the invariant that after simulating step $t$ of $\tilde{\pi}$, each vertex $x \in \Pi^h_d$ has exactly $c \tilde{b}_t(x)$ black pebbles and $c \tilde{w}_t(x)$ white pebbles on disjoint subsets of its block $x[0..c-1]$ (total pebbles on $V(G') \setminus \{s_{\mathrm{root}}\}$ equals $c W(\tilde{b}_t, \tilde{w}_t) \le cp$).
- **Rule (i) on $x$:** remove the required number of black pebbles from $x[0..c-1]$ one by one (weight decreases monotonically).
- **Rule (ii) on $x$:** place the required number of white pebbles on empty slots of $x[0..c-1]$ one by one (weight increases monotonically up to $c W(\tilde{b}_t, \tilde{w}_t) \le cp$).
- **Rule (iii) on leaf $\ell$:** since $\tilde{w}_{t-1}(\ell) = \tilde{w}_t(\ell) = 0$, place $c(\tilde{b}_t(\ell) - \tilde{b}_{t-1}(\ell))$ black pebbles on empty slots of $\ell[0..c-1]$ one by one (weight increases monotonically up to $\le cp$).
- **Rule (iii) on internal vertex $v$:** at step $t-1$, all $c$ copies of every child of $v$ are pebbled (black or white).
  - First remove all $c \tilde{w}_{t-1}(v)$ white pebbles from $v[0..c-1]$ one by one (legal since all children of every $v[i]$ are pebbled; weight drops monotonically to $W_{\mathrm{start}} \le cp$).
  - Next we need to place $\Delta_v = c(\tilde{b}_t(v) - \tilde{b}_{t-1}(v)) \le c$ new black pebbles on $v[0..c-1]$ and remove $\delta_u = c(\tilde{b}_{t-1}(u) - \tilde{b}_t(u))$ black pebbles from each child $u \in \mathrm{ch}(v)$, ending at $W_{\mathrm{end}} = c W(\tilde{b}_t, \tilde{w}_t) \le cp$:
    - *Non-sliding model ($\delta_u = 0$ for all $u$):* place the $\Delta_v$ black pebbles one by one; peak on $V(G') \setminus \{s_{\mathrm{root}}\}$ is $W_{\mathrm{end}} \le cp$ (**overhead $\Omega = 0$**).
    - *Sliding model, $d = 2$:* apply the lower-peak schedule of Lemma 6 (Schedule LR or Schedule RL); peak on $V(G') \setminus \{s_{\mathrm{root}}\}$ is at most $\max(W_{\mathrm{start}}, W_{\mathrm{end}}) + \lfloor c/2 \rfloor \le cp + \lfloor c/2 \rfloor$ (**overhead $\Omega = \lfloor c/2 \rfloor$**).
    - *Sliding model, $d \ge 3$:* place all $\Delta_v \le c$ black pebbles on $v[0..c-1]$ first, then remove all $\sum_u \delta_u$ black pebbles from children one by one; peak on $V(G') \setminus \{s_{\mathrm{root}}\}$ is at most $W_{\mathrm{start}} + \Delta_v \le cp + c$ (**overhead $\Omega = c$**).
- **Persistent placement on $s_{\mathrm{root}}$:** At time $t_{\mathrm{root}}$, all $c$ copies $\mathrm{root}[0..c-1]$ are pebbled (black or white, under *either* $b(\mathrm{root}) = 1$ or $p(\mathrm{root}) = 1$). Immediately after simulating step $t_{\mathrm{root}}$, place a black pebble on $s_{\mathrm{root}}$ and leave it on $s_{\mathrm{root}}$ through step $T$. At step $T$, every vertex of $\Pi^h_d$ has weight $0$, so the final configuration on $G'(\Pi^h_d, c)$ is precisely $(\{s_{\mathrm{root}}\}, \emptyset)$. Including this $1$ pebble on $s_{\mathrm{root}}$, the peak space of the resulting persistent black-white pebbling of $G'(\Pi^h_d, c)$ is at most $cp + \Omega + 1$.

By Lemma 4, $G'(\Pi^h_d, c)$ is Klawe-nice, and by Lemma 5, $B(G'(\Pi^h_d, c)) = c((d-1)(h-1) + 1)$. Applying **Klawe's Theorem** (Klawe 1985, *J. ACM* 32(1):218–228, Theorem 3.2; cf. Cook et al. `1005.2642` §4.2, lines 1878–1880), every persistent black-white pebbling (even with both black and white sliding moves) of a nice DAG $G$ requires space at least $\lfloor B(G)/2 \rfloor + 1$. Therefore:
$$c p + \Omega + 1 \;\ge\; \mathrm{BW}_{\mathrm{persistent}}\big(G'(\Pi^h_d, c)\big) \;\ge\; \left\lfloor \frac{c\big((d-1)(h-1) + 1\big)}{2} \right\rfloor + 1.$$
Substituting $c = k c_0$, dividing by $k c_0$, and letting $k \to \infty$:
- For $d = 2$ (sliding, $\Omega = \lfloor c/2 \rfloor$): $p + \frac{1}{2} \ge \frac{h}{2} \implies p \ge \frac{h}{2} - \frac{1}{2}$.
- For $d \ge 2$ (non-sliding, $\Omega = 0$): $p \ge \frac{(d-1)(h-1) + 1}{2} = \frac{d-1}{2} h - \frac{d-2}{2}$.
- For $d \ge 3$ (sliding, $\Omega = c$): $p + 1 \ge \frac{(d-1)(h-1) + 1}{2} \implies p \ge \frac{d-1}{2} h - \frac{d}{2}$.

Since this holds for every valid fractional root-pebbling $\pi$ of $\Pi^h_d$, taking the infimum over $\pi$ completes the proof. $\square$

---

## 4. Theorem 3: Exact Continuous Fractional Pebbling Numbers for $\Pi^2_d$, $\Pi^3_d$, and $\Pi_4$

We now eliminate the additive gap completely for all height-$2$ and height-$3$ $d$-ary pyramids, and for the binary height-$4$ pyramid $\Pi_4$ (the first height at which internal sub-pyramids overlap on non-leaf vertices).

**Theorem 3.** *The following exact continuous equalities hold (under both the $b(\mathrm{root}) = 1$ and $p(\mathrm{root}) = 1$ root-pebbling conventions for (a)–(c), and under $b(\mathrm{root}) = 1$ for (d)):*
- *(a) $\mathrm{FR}(\Pi^2_d) = d = \frac{d-1}{2}\cdot 2 + 1$ for every $d \ge 2$.*
- *(b) $\mathrm{FR}(\Pi^3_d) = \frac{3}{2}(d-1) + 1$ for every $d \ge 2$ (in particular $\mathrm{FR}(\Pi_3) = \frac{5}{2}$).*
- *(c) $\mathrm{FR}(\Pi_4) = 3 = \frac{4}{2} + 1$.*
- *(d) Under $b(\mathrm{root}) = 1$, $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_2) = 3$ and $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_3) = 3$ (whereas under $p(\mathrm{root}) = 1$, $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_2) = \frac{5}{2}$).*

*Proof.* All upper bounds in (a)–(c) are given by Theorem 1. We prove the matching continuous lower bounds (and (d)). By Lemma 1, in every root-pebbling $\pi = ((b_0, w_0), \dots, (b_T, w_T))$ of cost $P$, we assume WLOG that $w_t(\ell) = 0$ on all leaves $\ell$ for all $t$.

Observe first a universal fact for any single-sink DAG $D$ of height $h \ge 2$: at some step $t_{\mathrm{root}}$ we have $b_{t_{\mathrm{root}}}(\mathrm{root}) + w_{t_{\mathrm{root}}}(\mathrm{root}) = 1$. If $b_{t_{\mathrm{root}}}(\mathrm{root}) > 0$, then since $b_0(\mathrm{root}) = 0$, $\mathrm{root}$ must fire via rule (iii) at some step $\le t_{\mathrm{root}}$; if $b_{t_{\mathrm{root}}}(\mathrm{root}) = 0$, then $w_{t_{\mathrm{root}}}(\mathrm{root}) = 1$, and since $w_T(\mathrm{root}) = 0$, $\mathrm{root}$ must fire via rule (iii) at some step $> t_{\mathrm{root}}$. In either case, **there exists a time $t_r \in \{0, \dots, T-1\}$ at which every child $u$ of $\mathrm{root}$ satisfies $p_{t_r}(u) = 1$**.

### Proof of (a): $\mathrm{FR}(\Pi^2_d) \ge d$
At time $t_r$, all $d$ leaf children of $\mathrm{root}$ have weight $1$, so $P \ge W(b_{t_r}, w_{t_r}) \ge d$.

### Proof of (b): $\mathrm{FR}(\Pi^3_d) \ge \frac{3}{2}(d-1) + 1$
Let $v_0, \dots, v_{d-1}$ be the $d$ children of $\mathrm{root}$ at level $1$. At time $t_r$, $p_{t_r}(v_i) = 1$ for all $i \in \{0, \dots, d-1\}$. Note that Vanderzwet's base-case argument for $T^3_d$ (`mt11.tex` lines 914–965) never requires the leaves of distinct $v_i$ to be disjoint; it transfers verbatim to $\Pi^3_d$:
- **Case 1:** None of $b(v_0), \dots, b(v_{d-1})$ ever increases on $\{1, \dots, t_r\}$. Then $b_{t_r}(v_i) = 0$ and hence $w_{t_r}(v_i) = 1$ for all $i$. Let $t_b \in \{t_r + 1, \dots, T\}$ be the first step after $t_r$ at which some $w(v_j)$ decreases. At configuration $t_b - 1 \ge t_r$, all $d$ leaf children of $v_j$ have weight $1$ (on level $0$), while all $d$ level-$1$ nodes still hold $w_{t_b - 1}(v_i) = 1$. Hence $P \ge d + d = 2d > \frac{3}{2}(d-1) + 1$.
- **Case 2:** Some $b(v_i)$ increases in $\{1, \dots, t_r\}$. Let $t_a \in \{1, \dots, t_r\}$ be the *last* step in $\{1, \dots, t_r\}$ at which any $b(v_i)$ increases, say $b(v_k)$ increases at step $t_a$. Set $\alpha := \sum_{i=0}^{d-1} b_{t_a - 1}(v_i)$. At configuration $t_a - 1$, all $d$ leaf children of $v_k$ have weight $1$ (on level $0$), disjoint from $\{v_0, \dots, v_{d-1}\}$, so:
  $$P \;\ge\; d + \alpha.$$
  At step $t_a$, only $v_k$'s black weight increases (by at most $1 - b_{t_a - 1}(v_k) \le 1$), and no $b(v_i)$ increases on $\{t_a + 1, \dots, t_r\}$. Therefore $\sum_{i=0}^{d-1} b_{t_r}(v_i) \le 1 + \alpha$, so
  $$\sum_{i=0}^{d-1} w_{t_r}(v_i) \;=\; d - \sum_{i=0}^{d-1} b_{t_r}(v_i) \;\ge\; d - 1 - \alpha.$$
  If $d - 1 - \alpha \le 0$, then $\alpha \ge d - 1$ and $P \ge d + \alpha \ge 2d - 1 \ge \frac{3}{2}(d-1) + 1$. Otherwise $\sum_{i=0}^{d-1} w_{t_r}(v_i) > 0$; let $t_b \in \{t_r + 1, \dots, T\}$ be the first step after $t_r$ at which any $w(v_j)$ decreases. At configuration $t_b - 1 \ge t_r$, all $d$ leaf children of $v_j$ have weight $1$ (level $0$) while $\sum_{i=0}^{d-1} w_{t_b - 1}(v_i) \ge d - 1 - \alpha$ (level $1$), giving:
  $$P \;\ge\; d + (d - 1 - \alpha) \;=\; 2d - 1 - \alpha.$$
  Averaging $P \ge d + \alpha$ and $P \ge 2d - 1 - \alpha$ yields $2P \ge 3d - 1$, i.e., $P \ge \frac{3d-1}{2} = \frac{3}{2}(d-1) + 1$.

### Proof of (c): $\mathrm{FR}(\Pi_4) \ge 3$
Label the vertices of $\Pi_4$ as: leaves $\ell_0 = (0,0), \ell_1 = (0,1), \ell_2 = (0,2), \ell_3 = (0,3)$; level-$1$ nodes $v_0 = (1,0), v_1 = (1,1), v_2 = (1,2)$ (with $\mathrm{ch}(v_i) = \{\ell_i, \ell_{i+1}\}$); level-$2$ nodes $u_0 = (2,0), u_1 = (2,1)$ (with $\mathrm{ch}(u_0) = \{v_0, v_1\}$ and $\mathrm{ch}(u_1) = \{v_1, v_2\}$); and root $r = (3,0)$. Remember that each move modifies at most one active node via rule (iii), so no two distinct nodes can fire on the same step, and firing a node never decreases white weights on any other node.

Assume for contradiction that $P < 3$, and set $\epsilon := 3 - P > 0$. Fix a time $t_r$ at which $p_{t_r}(u_0) = p_{t_r}(u_1) = 1$, and write $\alpha := b_{t_r}(u_0)$ and $\beta := b_{t_r}(u_1)$, so $w_{t_r}(u_0) = 1 - \alpha$ and $w_{t_r}(u_1) = 1 - \beta$.

**Step 1 ($\alpha + \beta \ge 1 + \epsilon$).** If $w_{t_r}(u_0) + w_{t_r}(u_1) = 0$, then $\alpha = \beta = 1$ and $\alpha + \beta = 2 > 1 + \epsilon$. Otherwise, let $t_B \in \{t_r + 1, \dots, T\}$ be the first step after $t_r$ at which $w(u_0)$ or $w(u_1)$ decreases (say $u_k$ fires at step $t_B$). At configuration $t_B - 1 \ge t_r$, both level-$1$ children of $u_k$ have weight $1$ (total $2$), while $w_{t_B - 1}(u_0) \ge 1 - \alpha$ and $w_{t_B - 1}(u_1) \ge 1 - \beta$ (level $2$). Hence:
$$3 - \epsilon \;=\; P \;\ge\; 2 + (1 - \alpha) + (1 - \beta) \;=\; 4 - \alpha - \beta \quad\Longrightarrow\quad \alpha + \beta \;\ge\; 1 + \epsilon.$$
Since $\alpha, \beta \le 1$, this implies $\alpha \ge \epsilon > 0$ and $\beta \ge \epsilon > 0$.

**Step 2 (Last level-$2$ firings $t_0 < t_A \le t_r$, and level-$1$ quiet window).** Since $\alpha, \beta > 0$ and $b_0 \equiv 0$, let $t_A \in \{1, \dots, t_r\}$ be the *last* step in $\{1, \dots, t_r\}$ at which $b(u_0)$ or $b(u_1)$ increases. By left-right symmetry of $\Pi_4$, assume WLOG that $b(u_1)$ increases at step $t_A$. Since $u_0$ cannot also fire at $t_A$, we have $b_{t_A - 1}(u_0) \ge b_{t_r}(u_0) = \alpha > 0$; let $t_0 \in \{1, \dots, t_A - 1\}$ be the *last* step before $t_A$ at which $b(u_0)$ increases. Then:
- $b_t(u_0) \ge \alpha$ for all $t \in [t_0, t_r]$, and $b_t(u_1) \ge \beta$ for all $t \in [t_A, t_r]$.
- At configuration $t_A - 1$, $u_1$ is about to fire, so $p_{t_A - 1}(v_1) = p_{t_A - 1}(v_2) = 1$, while $b_{t_A - 1}(u_0) \ge \alpha$ (on level $2$). Thus $3 - \epsilon = P \ge 2 + \alpha$, so **$\alpha \le 1 - \epsilon$** and therefore **$w_{t_r}(u_0) = 1 - \alpha \ge \epsilon > 0$**.
- *No level-$1$ node fires in $\{t_A + 1, \dots, t_r\}$:* if some $v_k \in \{v_0, v_1, v_2\}$ fired at step $q \in \{t_A + 1, \dots, t_r\}$, then at configuration $q - 1 \in [t_A, t_r - 1]$ both leaf children of $v_k$ have weight $1$ while $b_{q-1}(u_0) \ge \alpha$ and $b_{q-1}(u_1) \ge \beta$, giving $P \ge 2 + \alpha + \beta \ge 3 + \epsilon > 3$, contradiction.

**Step 3 (Last $\{v_1, v_2\}$ firing $s < t_A$, and extended quiet window).** Set $b_1 := b_{t_A - 1}(v_1)$, $w_1 := 1 - b_1 = w_{t_A - 1}(v_1)$, $b_2 := b_{t_A - 1}(v_2)$, and $w_2 := 1 - b_2 = w_{t_A - 1}(v_2)$. Because step $t_A$ fires $u_1$ (never decreasing $w(v_1), w(v_2)$) and no level-$1$ node fires in $\{t_A + 1, \dots, t_r\}$, we have:
$$w_t(v_1) \;\ge\; w_1 \quad\text{and}\quad w_t(v_2) \;\ge\; w_2 \qquad \forall t \in [t_A - 1, \, t_r].$$
Evaluating at $t_r$ (where $p_{t_r}(u_0) = p_{t_r}(u_1) = 1$ on level $2$):
$$3 - \epsilon \;=\; P \;\ge\; 2 + w_1 + w_2 \quad\Longrightarrow\quad w_1 + w_2 \;\le\; 1 - \epsilon \quad\Longrightarrow\quad b_1 + b_2 \;\ge\; 1 + \epsilon.$$
Hence $b_1 \ge \epsilon > 0$ and $b_2 \ge \epsilon > 0$. Let $s \in \{1, \dots, t_A - 1\}$ be the *last* step before $t_A$ at which $b(v_1)$ or $b(v_2)$ increases; write $v_j$ ($j \in \{1, 2\}$) for the node firing at step $s$, and $v_{j'}$ ($j' = 3 - j$) for the other node in $\{v_1, v_2\}$. Then:
- $b_t(v_{j'}) \ge b_{j'}$ for all $t \in [s - 1, t_A - 1]$, and $b_t(v_1) \ge b_1, b_t(v_2) \ge b_2$ for all $t \in [s, t_A - 1]$.
- *No level-$1$ node fires in $\{s + 1, \dots, t_r\}$:* by definition of $s$, neither $v_1$ nor $v_2$ increases black weight in $\{s + 1, \dots, t_A - 1\}$, and if ANY level-$1$ node $v_k$ fired at some step $q \in \{s + 1, \dots, t_A - 1\}$, then at configuration $q - 1 \in [s, t_A - 2]$ its two leaf children have weight $1$ (level $0$) while $b_{q-1}(v_1) \ge b_1$ and $b_{q-1}(v_2) \ge b_2$ (level $1$), giving $P \ge 2 + b_1 + b_2 \ge 3 + \epsilon > 3$, contradiction! Combined with Step 2 (and noting $u_1$ fires at $t_A$), **no level-$1$ node fires at any step in $\{s + 1, \dots, t_r\}$**.

Note $s \neq t_0$ (since $v_j$ fires at $s$ while $u_0$ fires at $t_0$). We split into the two exhaustive cases $s < t_0$ and $s > t_0$.

- **Case A ($s < t_0$):** At configuration $t_0 - 1 \in [s, t_A - 2]$, $u_0$ is about to fire, so $p_{t_0 - 1}(v_0) = 1$. Set $b_0 := b_{t_0 - 1}(v_0)$ and $w_0 := w_{t_0 - 1}(v_0) = 1 - b_0$. Since $v_j \in \{v_1, v_2\}$ fires at step $s$ (which leaves $b(v_0)$ unchanged) and no level-$1$ node fires in $\{s + 1, \dots, t_r\}$:
  1. $b(v_0)$ never increases on $\{s, \dots, t_0 - 1\}$, so $b_{s - 1}(v_0) \ge b_0$;
  2. $w(v_0)$ never decreases on $\{t_0, \dots, t_r\}$, so $w_{t_r}(v_0) \ge w_0 = 1 - b_0$.
  At configuration $s - 1$, the two leaf children of $v_j$ have weight $1$ while $b_{s - 1}(v_0) \ge b_0$ and $b_{s - 1}(v_{j'}) \ge b_{j'} = 1 - w_{j'}$ (distinct level-$1$ nodes), yielding $P \ge 2 + b_0 + (1 - w_{j'}) = 3 + b_0 - w_{j'}$.
  At configuration $t_r$, $p_{t_r}(u_0) = p_{t_r}(u_1) = 1$ (level $2$) while $w_{t_r}(v_0) \ge 1 - b_0$ and $w_{t_r}(v_{j'}) \ge w_{j'}$ (distinct level-$1$ nodes), yielding $P \ge 2 + (1 - b_0) + w_{j'} = 3 - b_0 + w_{j'}$.
  Adding these two bounds gives $2P \ge 6 \implies P \ge 3$, contradiction.

- **Case B ($s > t_0$):** Now $t_0 \le s - 1 < t_A - 1$, so at configuration $s - 1$ we have two leaves of weight $1$, $b_{s - 1}(u_0) \ge \alpha$ (level $2$), and $b_{s - 1}(v_{j'}) \ge b_{j'} = 1 - w_{j'}$ (level $1$), yielding:
  $$P \;\ge\; 2 + \alpha + (1 - w_{j'}) \;=\; 3 + \alpha - w_{j'}. \tag{B1}$$
  Since $w_{t_r}(u_0) = 1 - \alpha \ge \epsilon > 0$ and $w_T(u_0) = 0$, let $t_U \in \{t_r + 1, \dots, T\}$ be the *first* step after $t_r$ at which $w(u_0)$ decreases; thus $w_t(u_0) \ge 1 - \alpha$ for all $t \in [t_r, t_U - 1]$.
  - *Subcase B-i ($w(v_{j'})$ decreases at some step in $\{t_r + 1, \dots, t_U - 1\}$):* Let $q$ be the first such step. At configuration $q - 1 \in [t_r, t_U - 2]$, both leaf children of $v_{j'}$ have weight $1$ (level $0$), $w_{q - 1}(u_0) \ge 1 - \alpha$ (level $2$), and $w_{q - 1}(v_{j'}) \ge w_{j'}$ (level $1$), so $P \ge 2 + (1 - \alpha) + w_{j'} = 3 - \alpha + w_{j'}$. Adding (B1) gives $2P \ge 6 \implies P \ge 3$, contradiction.
  - *Subcase B-ii ($w(v_{j'})$ does not decrease in $\{t_r + 1, \dots, t_U - 1\}$):* Then $w_t(v_{j'}) \ge w_{j'}$ for all $t \in [t_r, t_U - 1]$. At configuration $t_U - 1$, $u_0$ is about to fire, so $p_{t_U - 1}(v_0) = p_{t_U - 1}(v_1) = 1$ and $w_{t_U - 1}(u_0) \ge 1 - \alpha$.
    - If $j' = 2$ (so $v_{j'} = v_2 \notin \{v_0, v_1, u_0\}$): at configuration $t_U - 1$, $P \ge p_{t_U - 1}(v_0) + p_{t_U - 1}(v_1) + w_{t_U - 1}(u_0) + w_{t_U - 1}(v_2) \ge 2 + (1 - \alpha) + w_2 = 3 - \alpha + w_2$. Adding (B1) gives $2P \ge 6 \implies P \ge 3$, contradiction.
    - If $j' = 1$ (so $v_{j'} = v_1$ and $v_j = v_2$): set $b'_0 := b_{t_U - 1}(v_0)$ and $w'_0 := w_{t_U - 1}(v_0) = 1 - b'_0$. Note that step $t_U$ fires $u_0$ and hence leaves $w(v_0)$ and $w(v_1)$ unchanged, so $w_{t_U}(v_0) = 1 - b'_0$ and $w_{t_U}(v_1) \ge w_1$. Moreover $w_1 > 0$ (otherwise (B1) already gives $P \ge 3 + \alpha > 3$). Let $q' \in \{t_U + 1, \dots, T\}$ be the first step after $t_U$ at which $w(v_0)$ or $w(v_1)$ decreases. At configuration $q' - 1 \ge t_U$, two leaves have weight $1$ while $w_{q' - 1}(v_0) \ge 1 - b'_0$ and $w_{q' - 1}(v_1) \ge w_1$, giving:
      $$P \;\ge\; 2 + (1 - b'_0) + w_1 \;=\; 3 - b'_0 + w_1. \tag{B2}$$
      If $b'_0 = 0$, then (B2) gives $P \ge 3 + w_1 > 3$, contradiction. Otherwise $b'_0 > 0$; let $s' \in \{1, \dots, t_U - 1\}$ be the *last* step before $t_U$ at which $b(v_0)$ increases. Consider the three possible ranges for $s'$ (noting $s' \neq s$ because $v_2$ fires at $s$):
      1. *$s' \in \{t_r + 1, \dots, t_U - 1\}$:* At configuration $s' - 1 \in [t_r, t_U - 2]$, leaves $\ell_0, \ell_1$ have weight $1$, $w_{s' - 1}(u_0) \ge 1 - \alpha$, and $w_{s' - 1}(v_1) \ge w_1$, so $P \ge 2 + (1 - \alpha) + w_1 = 3 - \alpha + w_1$. Adding (B1) gives $2P \ge 6 \implies P \ge 3$, contradiction.
      2. *$s' \in \{s + 1, \dots, t_r\}$:* Impossible by Step 3 (no level-$1$ node fires in $\{s + 1, \dots, t_r\}$).
      3. *$s' \le s - 1$:* Since $b(v_0)$ never increases on $\{s' + 1, \dots, t_U - 1\}$ and $s' \le s - 1 \le t_U - 1$, we have $b_{s - 1}(v_0) \ge b_{t_U - 1}(v_0) = b'_0$. Therefore at configuration $s - 1$, the five pairwise distinct vertices $\ell_2, \ell_3, u_0, v_1, v_0$ contribute:
         $$P \;\ge\; 2 + \alpha + (1 - w_1) + b'_0 \;=\; 3 + \alpha - w_1 + b'_0.$$
         Adding (B2) gives $2P \ge 6 + \alpha > 6 \implies P > 3$, contradiction.

Every case yields a contradiction; hence $\mathrm{FR}(\Pi_4) \ge 3$.

### Proof of (d): Non-Sliding Values on $\Pi_2$ and $\Pi_3$
Under Cook et al.'s condition $b(\mathrm{root}) = 1$ without black sliding, for *every* $h \ge 2$, let $t$ be the first step at which $b_t(\mathrm{root}) = 1$. Since black weights on the two children $u_0, u_1$ of $\mathrm{root}$ cannot decrease during step $t$ (and white weights on $u_0, u_1$ are unchanged), we have $p_t(u_0) = p_{t-1}(u_0) = 1$, $p_t(u_1) = p_{t-1}(u_1) = 1$, and $b_t(\mathrm{root}) = 1$, forcing $W(b_t, w_t) \ge 3$. Matching peak-$3$ non-sliding strategies exist on $\Pi_2$ ($\ell_0, \ell_1 \to r$, drop all) and $\Pi_3$ ($\ell_0, \ell_1 \to v_0$ [peak $3$], drop $\ell_0, \ell_1$, place $w(v_1) = 1$ [weight $2$], place $b(r) = 1$ [peak $3$], drop $b(r), b(v_0)$ [weight $1$], place $\ell_1, \ell_2$ [peak $3$], clear $w(v_1)$, drop $\ell_1, \ell_2$).

*(Remark on $p(\mathrm{root}) = 1$ without sliding on $\Pi_2$: under Vanderzwet's weaker root condition $b(r) + w(r) = 1$ without black sliding, $\Pi_2$ has cost $\frac{5}{2}$: place $\ell_0 = \ell_1 = 1$, set $b(r) = \frac{1}{2}$ [peak $\frac{5}{2}$], drop $\ell_0, \ell_1$, set $w(r) = \frac{1}{2}$ [$p(r) = 1$, weight $1$], drop $b(r)$, place $\ell_0 = \ell_1 = 1$ [peak $\frac{5}{2}$], clear $w(r)$, drop $\ell_0, \ell_1$; conversely, letting $\alpha = b_{t_r}(r)$ right before $r$ reaches $1$, placing $\alpha$ needs $2 + \alpha$ and clearing $w(r) \ge 1 - \alpha$ needs $2 + (1 - \alpha) = 3 - \alpha$, averaging to $\frac{5}{2}$.)* $\square$

---

## 5. Structural Barriers for Closing the Additive Constant at $h \ge 5$

Combining Theorems 1, 2, and 3 establishes the exact fractional pebbling number $\mathrm{FR}(\Pi_h) = \frac{h}{2} + 1$ for $h \in \{2, 3, 4\}$ and pins $\mathrm{FR}(\Pi_h)$ within the additive interval $[\frac{h}{2} - \frac{1}{2}, \frac{h}{2} + 1]$ for all $h \ge 5$. Exact discrete BFS (see `notes/comp-pi4-lit.md` and `verify.py` Suite 5) further confirms $\mathrm{FR}(\Pi_5, c=3) > \frac{10}{3} \approx 3.333$ (vs. upper bound $\frac{7}{2} = 3.5$), strongly supporting the conjecture that $\mathrm{FR}(\Pi_h) = \frac{h}{2} + 1$ for all $h \ge 2$.

We conclude with two exact structural barriers showing why neither Klawe's hiding-set framework nor the edge-pruned blowup $G'(\Pi_h, c)$ can alone reach the exact constant $+1$:

**Proposition 1 (White-Sliding Barrier).** *If fractional white sliding (Cook et al. `1005.2642` §4.3, rule (iv): when all children of $v$ except one child $u$ have weight $1$, decrease $w(v)$ to $0$ while increasing $w(u)$ to make $p(u) = 1$) is allowed, then*
$$\mathrm{FR}_{\mathrm{white\text{-}slide}}(\Pi_3) \;\le\; 2 \;<\; \frac{5}{2}, \qquad \mathrm{FR}_{\mathrm{white\text{-}slide}}(\Pi_4) \;\le\; \frac{8}{3} \;<\; 3.$$
*Proof.* On $\Pi_3$, pebble $(1,0)$ in black ($2$ pebbles), place $w(1,1) = 1$, slide $(1,0) \to (2,0)$ ($2$ pebbles), drop $(2,0)$, place $b(0,1) = 1$, white-slide $(1,1) \to (0,2)$ ($2$ pebbles), and drop both leaves. On $\Pi_4$, Cook et al.'s $\frac{8}{3}$-pebble white-sliding strategy for $T^4_2$ (`1005.2642` Theorem `t:eight-thirds`, `paper.tex` lines 2080–2098) transfers verbatim to $\Pi_4$ because $(2,0) \notin P_R$: first leave $b(2,0) = \frac{1}{3}$ using the $2$-pebble $\Pi_3$ strategy (peak $\frac{7}{3}$), then inside $P_R$ set $b(1,1) = \frac{1}{3}$ (peak $\frac{7}{3}$) and $b(1,2) = 1$ (peak $\frac{8}{3}$), place $w(1,1) = \frac{2}{3}$, slide $b(1,2) \to b(2,1) = 1$ dropping $b(1,1)$, place $w(2,0) = \frac{2}{3}$ (peak $\frac{8}{3}$), slide $b(2,1) \to (3,0)$ and drop blacks (leaving $w(2,0) = w(1,1) = \frac{2}{3}$), place $b(0,1) = 1, b(0,2) = \frac{1}{3}$ (peak $\frac{8}{3}$), white-slide $w(1,1) \to (0,2)$ and clear leaves, and finally clear $w(2,0) = \frac{2}{3}$ with the $2$-pebble $\Pi_3$ strategy (peak $\frac{8}{3}$). Both traces are verified step-by-step in `verify.py` Suite 5. Consequently, any lower bound proof that remains valid when white sliding is allowed (such as Klawe's 1985 theorem) cannot prove $\mathrm{FR}(\Pi_h) \ge \frac{h}{2} + 1$. $\square$

**Proposition 2 (Blowup Edge-Pruning Barrier).** *Even with white sliding **disallowed**, the edge-pruned blowup $G'(\Pi_2, c)$ satisfies for every even $c \ge 2$:*
$$\mathrm{BW}_{\mathrm{visiting, no\text{-}ws}}\big(G'(\Pi_2, c)\big) \;\le\; \frac{3c}{2} + 1, \qquad \mathrm{BW}_{\mathrm{persistent, no\text{-}ws}}\big(G'(\Pi_2, c)\big) \;\le\; \frac{3c}{2} + 2.$$
*In particular, at $c = 4$ (visiting), $7 < 8 = 2c$, and at $c = 6$ (persistent), $11 < 12 = 2c$, so $\lim_{c \to \infty} \mathrm{BW}_{\mathrm{no\text{-}ws}}(G'(\Pi_2, c))/c \le \frac{3}{2} < 2 = \mathrm{FR}(\Pi_2)$.*

*Proof.* Set $k = c/2$. Place black pebbles on leaves $(0, 0), \dots, (0, c)$ ($c+1$ pebbles) and black-slide $(0, 0) \to (1, 0)$. For $j = 1, \dots, k-1$, place $(0, c+j)$ and black-slide $(0, j) \to (1, j)$ (peak $c + k = \frac{3c}{2}$), then remove all pebbles on leaves (leaving $k$ black pebbles on $(1, 0), \dots, (1, k-1)$). Place white pebbles on $(1, k), \dots, (1, c-1)$ ($c$ pebbles), black-slide $(1, 0) \to s_{\mathrm{root}}$, and drop $(1, 1), \dots, (1, k-1)$ (and drop $s_{\mathrm{root}}$ in the visiting model). To clean the $c - k = k$ white pebbles without white sliding: place black pebbles on the $c + 1$ children $(0, k), \dots, (0, k+c)$ of $(1, k)$ — reaching peak $(c+1) + k = \frac{3c}{2} + 1$ (visiting) or $\frac{3c}{2} + 2$ (persistent, with $s_{\mathrm{root}}$ held) — remove white $(1, k)$, and sweep $j = k+1, \dots, c-1$ by dropping $(0, j-1)$, placing $(0, j+c)$, and removing white $(1, j)$ (peak strictly non-increasing), then clear all leaves. Verified explicitly at $c = 4$ and $c = 6$ in `verify.py` Suite 5. $\square$

---

## 6. Verification Summary

Running `.venv/bin/python targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/verify.py` (strictly exact `int` / `fractions.Fraction`, AST-verified `floats=0, divs=0, float_calls=0`) passes all five suites (`PASS`):

| Suite | What is verified |
|---|---|
| **Suite 1** | Explicit recursive half-pebblings of $\Pi^h_d$ with peak $\frac{d-1}{2}h + 1$ for $d=2$ ($h=2..8$), $d=3$ ($h=2..5$), $d=4$ ($h=2..4$), $d=5$ ($h=2..4$), checking Vanderzwet's stricter white-topping rule at every move |
| **Suite 2** | Exact interval-containment reachability and all three Klawe niceness conditions (including `super_root` and level cone shift-isomorphisms) on $12$ instances of $G'(\Pi^h_d, c)$ across $d \in \{2,3,4\}$ |
| **Suite 3** | Exact BFS $B(G'(\Pi^h_d, c)) = c((d-1)(h-1)+1)$, exhaustive disjoint off-path sibling paths over all leaf-to-$s_{\mathrm{root}}$ paths, and constructive black pebblings matching $c((d-1)(h-1)+1)$ |
| **Suite 4** | Exhaustive micro-step legality and $\le \lfloor c/2 \rfloor$ overhead check over all $2^{3c}$ triples $(P_v, A_L, A_R)$ for $c = 1..5$ ($32{,}768$ triples at $c=5$), plus end-to-end compilation of $\Pi_2, \dots, \Pi_5$ half-pebblings into persistent BW-pebblings of $G'(\Pi_h, c)$ ($c=2, 4$) |
| **Suite 5** | Exact discrete $1/c$ BFS confirmations on $\Pi_2, \Pi_3, \Pi_4$ (sliding and non-sliding), explicit white-sliding barrier witnesses ($\Pi_3 \le 2$, $\Pi_4 \le \frac{8}{3}$), and explicit $G'(\Pi_2, c)$ no-white-sliding pruning barrier witnesses ($c=4$ peak $7 < 8$; $c=6$ persistent peak $11 < 12$) |
