# Proof: Decidability of Emptiness for Single-Letter Probabilistic Finite State Transducers with Isolated Cutpoint

**Target:** Rūsiņš Freivalds and Andreas Winter, *"Quantum Finite State Transducers"*, `arXiv:quant-ph/0011052` (Nov 13, 2000), §3 Conjecture 7 (sentence 2, `pfst` case), p. 7 (*SOFSEM 2001*, `doi:10.1007/3-540-45627-9_20`).

---

## Model and Exact Theorem Statement

Following Definition 1 of `quant-ph/0011052` (§1, pp. 2–3), a single-letter **probabilistic finite state transducer** (`pfst`) is a tuple $T = (Q, \{a\}, \Sigma_2, V, f, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}})$ with finite state set $Q = Q_{\mathrm{non}} \sqcup Q_{\mathrm{acc}} \sqcup Q_{\mathrm{rej}}$, initial state $q_0 \in Q$, row-stochastic matrices $V_\ddagger, V_a, V_\$$ (with rational entries), and output functions $f_\ddagger, f_a, f_\$ : Q \to \Sigma_2^*$. *(Allowing arbitrary rational entries makes all arithmetic effective. We also assume $V_\$$ puts zero probability into $Q_{\mathrm{non}}$.)*

On input `‡ a^n $` ($n \ge 0$), starting in $(q_0, \varepsilon)$:
- Upon reading symbol $\sigma \in \{\ddagger, a, \$\}$ in non-halting state $q \in Q_{\mathrm{non}}$ with output buffer $w \in \Sigma_2^*$, $T$ appends $f_\sigma(q)$ to the output buffer (forming $w f_\sigma(q)$) and moves to state $p \in Q$ with probability $(V_\sigma)_{q, p}$. If $p \in Q_{\mathrm{acc}}$, the machine immediately halts accepting with output $w f_\sigma(q)$; if $p \in Q_{\mathrm{rej}}$, it immediately halts rejecting; if $p \in Q_{\mathrm{non}}$, it continues.
- Note that if $q_0 \in Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}}$, the machine halts immediately before reading any symbol, which is trivial (output $\varepsilon$ with prob $1$ or reject with prob $1$). Assume $q_0 \in Q_{\mathrm{non}}$.
- Let $T(y | a^n)$ denote the probability that $T$ accepts `‡ a^n $` with output string $y \in \Sigma_2^*$.

(Notice that on `‡`, $T$ may already halt accepting with output $f_\ddagger(q_0)$ or rejecting; this is simply the step-$0$ early-halt event, included in step $t = 0$ below.)

## Theorem 1

There is an explicit algorithm that, given a single-letter `pfst` $T$ with rational transition probabilities and rational numbers $\alpha \in (0, 1]$, $\delta \in (0, \alpha)$ satisfying $\alpha > \delta / 2$, correctly answers:
- **`NONEMPTY`** if there exist $n \in \mathbb{N}$ and $y \in \Sigma_2^*$ such that $T(y | a^n) \ge \alpha$, and
- **`EMPTY`** if for all $n \in \mathbb{N}$ and $y \in \Sigma_2^*$, $T(y | a^n) \le \alpha - \delta$.

In particular, setting $\alpha = 1/2 + \varepsilon$ and $\delta = 2\varepsilon$ (for any rational $\varepsilon \in (0, 1/2)$) decides the emptiness problem for single-letter `pfst`s computing a relation with probability $1/2 + \varepsilon$.

*(Note: in Conjecture 7's setting, $T$ is promised to satisfy either $\exists (n, y): T(y | a^n) \ge 1/2 + \varepsilon$ or $\forall (n, y): T(y | a^n) \le 1/2 - \varepsilon$, so the promise holds automatically! Also note $\alpha = 1/2 + \varepsilon > \varepsilon = \delta / 2$ always holds.)*

---

## Lemma 1 (Effective Transient Cutoff $T_0$)

Let $r := |Q_{\mathrm{non}}|$, and let $M := V_a[Q_{\mathrm{non}}, Q_{\mathrm{non}}]$ be the $r \times r$ row-substochastic matrix of non-halting transitions on `a`. Partition $Q_{\mathrm{non}}$ into strongly connected components (SCCs) of the directed graph with edge $(q \to p)$ iff $M_{q, p} > 0$. Call an SCC $C$ **closed** if $\sum_{p \in C} M_{q, p} = 1$ for all $q \in C$ (no probability ever leaves $C$ on reading `a`). Let $C_1, \dots, C_s$ be all closed SCCs, let $Q_{\mathrm{cl}} := \bigcup_{i=1}^s C_i$, and let $Q_{\mathrm{tr}} := Q_{\mathrm{non}} \setminus Q_{\mathrm{cl}}$.

1. If $Q_{\mathrm{tr}} = \emptyset$, set $T_0 := 0$.
2. Otherwise, $\theta := \max_{q \in Q_{\mathrm{tr}}} \sum_{p \in Q_{\mathrm{tr}}} (M^r)_{q, p}$ is a computable rational in $[0, 1)$. Choose any integer $T_0 \ge 0$ such that $\theta^{\lfloor T_0 / r \rfloor} < \delta / 8$.

Then for every $n > T_0$, the probability that the computation of $T$ on `‡ a^n $` is still in $Q_{\mathrm{tr}}$ immediately after reading `‡ a^{T_0}` is strictly less than $\delta / 8$.

In particular, partitioning all accepting runs of $T$ on `‡ a^n $` into:
- **(Type A)** runs halting accepting on `‡` or on one of the first $T_0$ symbols `a` (call the total probability of outputting $y$ in Type A runs $P_{\mathrm{early}}(y)$, which is **independent of $n$** for all $n \ge T_0$ and supported on a finite computable set $Y_{\mathrm{early}}$),
- **(Type B)** runs entering some closed SCC $C_i$ at some step $t_0 \in \{0, 1, \dots, T_0\}$ (with step $0$ meaning immediately after reading `‡`, remaining in $C_i$ through all $n - t_0$ subsequent `a` symbols, and accepting on `$`), and
- **(Type C)** all remaining accepting runs (those still in $Q_{\mathrm{tr}}$ after reading `‡ a^{T_0}`),

we have $\sum_{y \in \Sigma_2^*} P_{\text{Type C}}(y | a^n) < \delta / 8$ for every $n > T_0$.

### Proof

Every $q \in Q_{\mathrm{tr}}$ has a directed path of length $\le r$ leaving $Q_{\mathrm{tr}}$ (either to $Q_{\mathrm{cl}}$ or to $Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}}$; once a path leaves $Q_{\mathrm{tr}}$, it never returns). Hence $\sum_{p \in Q_{\mathrm{tr}}} (M^r)_{q, p} < 1$ for every $q \in Q_{\mathrm{tr}}$, so $\theta < 1$. By induction on $m \ge 0$, every row sum of $M^{mr}[Q_{\mathrm{tr}}, Q_{\mathrm{tr}}]$ is at most $\theta^m$; since row sums on $Q_{\mathrm{tr}}$ are nonincreasing in step count, the probability of remaining in $Q_{\mathrm{tr}}$ after $T_0$ steps of `a` is at most $\theta^{\lfloor T_0 / r \rfloor} < \delta / 8$. Every Type C run must still be in $Q_{\mathrm{tr}}$ after `‡ a^{T_0}` (if it had already halted or entered a closed SCC $C_i$ by step $T_0$, it would belong to Type A or Type B). $\square$

*(Remark: if $r = 0$, $T$ has no non-halting states on `a`, so $T(y | a^n)$ is completely independent of $n$ for all $n \ge 1$; checking $n = 0$ and $n = 1$ decides emptiness immediately. Assume $r \ge 1$ henceforth.)*

---

## Lemma 2 (Closed-SCC Dichotomy: Degenerate, Monoperiodic, or Spreading)

Fix a closed SCC $C = C_i$ of $M$ ($s_C := |C| \ge 1$) with period $p_C := \gcd\{\text{lengths of directed cycles in } C\} \in [1, s_C]$ (computable effectively). Call $C$:
- **degenerate** if $f_a(q) = \varepsilon$ for all $q \in C$;
- **monoperiodic** if $C$ is non-degenerate and there exist a primitive word $z \in \Sigma_2^+$ (of length $L_z := |z| \ge 1$), a positive rational rate $\rho_C = a_C / b_C > 0$, a potential function $\Phi : C \to \mathbb{Z}$, and a phase function $\psi : C \to \mathbb{Z}_{L_z}$ such that for every directed edge $(u \to v)$ in $C$ (i.e., $M_{u, v} > 0$):
  1. $b_C |f_a(u)| - a_C = \Phi(v) - \Phi(u)$,
  2. $\psi(v) \equiv \psi(u) + |f_a(u)| \pmod{L_z}$, and
  3. $f_a(u) = z^\infty\bigl[\psi(u) \;\dots\; \psi(u) + |f_a(u)| - 1\bigr]$ (where $z^\infty[m] := z_{m \bmod L_z}$, 0-indexed);
- **spreading** otherwise.

Then:
1. **Effective classification:** It is decidable whether $C$ is degenerate, monoperiodic, or spreading, and if monoperiodic, $(z, \rho_C, \Phi, \psi)$ are effectively computable.
2. **Exact monoperiodic output & phase periodicity:** If $C$ is monoperiodic, then:
   - for every directed path $\gamma$ in $C$ of length $m \ge 0$ from $u \in C$ to $v \in C$, its emitted output string is uniquely determined by $(u, v, m)$:
     $$f_a(\gamma) = z^\infty\bigl[\psi(u) \;\dots\; \psi(u) + \ell(u, v, m) - 1\bigr], \qquad \ell(u, v, m) := \rho_C m + \frac{\Phi(v) - \Phi(u)}{b_C} \in \mathbb{Z}_{\ge 0}; \tag{1}$$
   - moreover, $\rho_C p_C$ is an exact integer multiple of $L_z$.
3. **Effective decay for spreading SCCs:** If $C$ is spreading, there exists an effectively computable integer $N_1(C, \delta) \ge T_0$ such that for all $n \ge N_1(C, \delta)$ and all $y \in \Sigma_2^*$, the total probability of Type B runs entering $C$ (at any $t_0 \le T_0$) and outputting $y$ is strictly less than $\delta / (8 s)$.

### Proof

**(1)** Checking degeneracy is immediate. If $C$ is non-degenerate, fix $u_0 \in C$ and find a simple directed cycle $\gamma_0$ in $C$ containing at least one vertex $u$ with $f_a(u) \ne \varepsilon$ (length $\ell_0 \in [1, s_C]$, output word $w_0 := f_a(\gamma_0) \in \Sigma_2^+$). Compute the unique primitive root $z$ of $w_0$ (testing all divisors $d \mid |w_0|$ for $w_0 = (w_0[0..d-1])^{|w_0|/d}$), set $L_z := |z|$, and let $\rho_C := |w_0| / \ell_0 = a_C / b_C$ in lowest terms (so $b_C \mid \ell_0$). Note that if $C$ is monoperiodic with *any* $(z', \rho', \Phi', \psi')$, then summing (1) around $\gamma_0$ forces $|w_0| = \rho' \ell_0$ (so $\rho' = \rho_C$) and summing (2)–(3) forces $w_0$ to be a power of a cyclic shift of $z'$ (so $z'$ is a cyclic shift of $z$; shifting $\psi'$ gives $z' = z$ and some $\psi'(u_0) \in \mathbb{Z}_{L_z}$).

With $z$ and $\rho_C = a_C / b_C$ fixed, set $\Phi(u_0) := 0$ and test each of the $L_z$ choices of $\psi(u_0) \in \mathbb{Z}_{L_z}$: propagate $\Phi(v) := \Phi(u) + b_C |f_a(u)| - a_C$ and $\psi(v) := (\psi(u) + |f_a(u)|) \bmod L_z$ along a BFS spanning tree of $C$ rooted at $u_0$, and verify conditions 1, 2, and 3 on every directed edge $(u \to v)$ of $C$. If some choice passes all edges, $C$ is monoperiodic; if all $L_z$ choices fail, $C$ is spreading.

**(2)** Identity (1) follows immediately by induction on $m$ using conditions 1–3. For any closed walk $\gamma$ from $u_0$ to $u_0$ of length $m$, condition 1 gives $\rho_C m = |f_a(\gamma)| \in \mathbb{Z}$, and condition 2 gives $|f_a(\gamma)| \equiv \psi(u_0) - \psi(u_0) = 0 \pmod{L_z}$, so $L_z \mid \rho_C m$. Because $p_C$ is the gcd of lengths of directed cycles in $C$, writing $p_C = \sum_j c_j m_j$ ($c_j \in \mathbb{Z}$) for cycle lengths $m_j$ yields $\rho_C p_C = \sum_j c_j (\rho_C m_j) \in L_z \mathbb{Z}$.

**(3)** Suppose $C$ is spreading. We **effectively construct** two directed closed walks $\gamma_1, \gamma_2$ in $C$ starting and ending at $u_0$ of lengths $\ell_1, \ell_2 \ge 1$ with output words $w_1, w_2 \in \Sigma_2^*$ such that either $|w_1| \ell_2 \ne |w_2| \ell_1$ or $w_1 w_2 \ne w_2 w_1$:
- **Case (a) (condition 1 fails on some edge $(u \to v)$):** Let $\alpha : u_0 \to u$ and $\alpha_v : u_0 \to v$ be the BFS tree paths and $\beta : v \to u_0$ a shortest path from $v$ to $u_0$. The two closed walks $\gamma_1 := \alpha \cdot (u \to v) \cdot \beta$ and $\gamma_2 := \alpha_v \cdot \beta$ satisfy $b_C |w(\gamma_1)| - a_C |\gamma_1| - (b_C |w(\gamma_2)| - a_C |\gamma_2|) = (b_C |f_a(u)| - a_C) - (\Phi(v) - \Phi(u)) \ne 0$, so at least one of $\gamma_1, \gamma_2$ has length rate $\ne \rho_C = |w_0|/\ell_0$; pair it with $\gamma_0$!
- **Case (b) (condition 1 passes on all edges, but conditions 2 or 3 fail for all $\psi(u_0) \in \mathbb{Z}_{L_z}$):** Notice that choosing the base vertex $u_0$ to lie on $\gamma_0$ forces $w_0 = z^{k_0}$ ($k_0 \ge 1$), so by primitivity of $z$, $\psi(u_0) = 0$ is the **unique** phase compatible with $\gamma_0$ (any other $\psi(u_0) \in \{1, \dots, L_z - 1\}$ fails condition 3 along $\gamma_0$). Run the BFS from $\psi(u_0) = 0$.
  - If condition 3 fails at some vertex $u \in C$ (i.e., $f_a(u) \ne z^\infty[\psi(u) \dots \psi(u) + |f_a(u)| - 1]$): take the first vertex $u$ in BFS order failing condition 3, with BFS tree path $\alpha : u_0 \to u$ (so every strict ancestor of $u$ satisfies condition 3 and hence $f_a(\alpha)$ agrees with $z^\infty[0 \dots |f_a(\alpha)| - 1]$) and a shortest return path $\beta : u \to u_0$. Then $\gamma_1 := \alpha \cdot \beta$ has prefix $f_a(\alpha) f_a(u)$ disagreeing with $z^\infty$, so $w(\gamma_1)$ is not a power of $z$, hence $w(\gamma_1) w_0 \ne w_0 w(\gamma_1)$ (by primitivity of $z$). Pair $\gamma_1$ with $\gamma_0$.
  - If condition 3 passes on all vertices of $C$, then condition 2 fails on some edge $(u \to v)$: $\psi(u) + |f_a(u)| \not\equiv \psi(v) \pmod{L_z}$. Let $\alpha : u_0 \to u$ and $\alpha_v : u_0 \to v$ be the BFS tree paths (matching $z^\infty$ along every step!), and let $\beta : v \to u_0$ be a shortest path. Consider $\gamma_1 := \alpha \cdot (u \to v) \cdot \beta$ and $\gamma_2 := \alpha_v \cdot \beta$. If both $w(\gamma_1)$ and $w(\gamma_2)$ were powers of $z$, then $|w(\gamma_1)| \equiv |w(\gamma_2)| \equiv 0 \pmod{L_z}$, giving $\psi(u) + |f_a(u)| + |f_a(\beta)| \equiv 0 \equiv \psi(v) + |f_a(\beta)| \pmod{L_z}$ (since condition 3 holds on all vertices, $|f_a(\alpha)| \equiv \psi(u)$ and $|f_a(\alpha_v)| \equiv \psi(v) \pmod{L_z}$!), contradicting $\psi(u) + |f_a(u)| \not\equiv \psi(v) \pmod{L_z}$. Hence at least one of $\gamma_1, \gamma_2$ is not a power of $z$ and fails to commute with $w_0 = z^{k_0}$; pair it with $\gamma_0$.

Now set $\Lambda := \ell_1 \ell_2 \ge 1$, $A := w_1^{\ell_2}$ (prob $p_1 > 0$), and $B := w_2^{\ell_1}$ (prob $p_2 > 0$). Because either $|w_1| \ell_2 \ne |w_2| \ell_1$ or $w_1 w_2 \ne w_2 w_1$, we have $A \ne B$ (in the free monoid $\Sigma_2^*$, $w_1^{\ell_2} = w_2^{\ell_1}$ implies $w_1, w_2$ are powers of a common word and hence commute). Both $\Gamma_1 := \gamma_1^{\ell_2}$ and $\Gamma_2 := \gamma_2^{\ell_1}$ are closed walks from $u_0$ to $u_0$ of the exact same length $\Lambda$, with $p_C \mid \ell_1 \mid \Lambda$.

Since $M_C := M[C, C]$ is irreducible with period $p_C$, take $m_0 := s_C^2$ so $(M_C^{m_0 p_C})_{v, u_0} > 0$ for every $v$ in the cyclic class $C^{(0)}$ of $u_0$. Set $\Lambda' := \Lambda + m_0 p_C$ (note $p_C \mid \Lambda'$) and define the explicit rationals
$$q_0 := \left(\min_{v \in C^{(0)}} (M_C^{m_0 p_C})_{v, u_0}\right) \cdot (p_1 + p_2) \in (0, 1] \cap \mathbb{Q}, \qquad q := \frac{p_1}{p_1 + p_2} \in (0, 1) \cap \mathbb{Q}.$$
For any Type B run entering $C$ at step $t_0 \in \{0, \dots, T_0\}$ in state $v_0 \in C$, let $d_0 \in \{0, \dots, p_C - 1\}$ be the unique shift placing the state at step $t_0 + d_0$ into $C^{(0)}$. Partition $[t_0 + d_0, n)$ into $K := \lfloor (n - t_0 - d_0) / \Lambda' \rfloor$ disjoint blocks of length $\Lambda'$. In each block $j = 1, \dots, K$, independently of the entire prior history, the walk reaches $u_0$ in $m_0 p_C$ steps and then follows either $\Gamma_1$ or $\Gamma_2$ in $\Lambda$ steps with probability at least $q_0$; call such a block **good**. Conditioned on block $j$ being good, it chooses $\Gamma_1$ (outputting $A$) w.p. $q$ and $\Gamma_2$ (outputting $B$) w.p. $1 - q$, independently of all other blocks and of all transitions outside the $\Lambda$-step segments of good blocks (since both $\Gamma_1$ and $\Gamma_2$ start and end at $u_0$ at the same step).

- **Bad-block count:** By Hoeffding's inequality (coupling with i.i.d. $\mathrm{Bernoulli}(q_0)$ indicators), $\Pr[\text{fewer than } K' := \lceil q_0 K / 2 \rceil \text{ good blocks}] \le \exp(-q_0^2 K / 2)$.
- **Good-block anti-concentration:** Condition on the set $S$ of good blocks ($|S| \ge K'$) and on all transitions outside the $\Lambda$-step segments of blocks in $S$. The output is $Y = u_0 X_1 u_1 X_2 \cdots X_{|S|} u_{|S|}$ with fixed $u_0, \dots, u_{|S|} \in \Sigma_2^*$ and i.i.d. $X_i \in \{A, B\}$ ($\Pr[X_i = A] = q$, $\Pr[X_i = B] = 1 - q$).
  - If $|A| \ne |B|$: $|Y|$ determines $\#\{i : X_i = A\}$ uniquely, so $\Pr[Y = y] \le \max_{0 \le j \le |S|} \binom{|S|}{j} q^j (1 - q)^{|S| - j}$. Requiring $K' \ge 2 / \min(q, 1 - q)$ ensures the maximizing $j^* = \lfloor (|S| + 1) q \rfloor$ satisfies $|S| q / 2 \le j^* \le |S| - |S|(1 - q)/2$. By Robbins' Stirling bounds $\sqrt{2\pi m}(m/e)^m \le m! \le e \sqrt{m}(m/e)^m$ and the Gibbs inequality $(j/m)^j ((m-j)/m)^{m-j} \ge q^j (1 - q)^{m - j}$, we obtain
    $$\binom{|S|}{j^*} q^{j^*} (1 - q)^{|S| - j^*} \le \frac{e}{2\pi} \sqrt{\frac{|S|}{j^*(|S| - j^*)}} \le \frac{e}{\pi \sqrt{q(1 - q)|S|}} \le \frac{1}{\sqrt{q(1 - q) K'}}$$
    (since $e / \pi < 1$).
  - If $|A| = |B|$ (and $A \ne B$): every $X_i$ occupies fixed positions in $Y$, so $y$ uniquely determines every $X_i$, giving $\Pr[Y = y] \le (\max(q, 1 - q))^{|S|} \le (\max(q, 1 - q))^{K'}$.

Choose an explicit $N_1(C, \delta) \ge T_0 + p_C$ so large that for $K = \lfloor (N_1 - T_0 - p_C) / \Lambda' \rfloor$ and $K' = \lceil q_0 K / 2 \rceil$, we have $K' \ge 2 / \min(q, 1 - q)$ and
$$\exp(-q_0^2 K / 2) + \max\!\left(\bigl(\max(q, 1 - q)\bigr)^{K'},\; \frac{1}{\sqrt{q(1 - q) K'}}\right) < \frac{\delta}{8 s}.$$
(Every inequality can be checked effectively using exact rational approximations of $e$.) Summing over all Type B runs entering $C$ (total probability $\le 1$) gives $\Pr[\text{Type B into } C \text{ outputs } y] < \delta / (8 s)$ for all $n \ge N_1(C, \delta)$ and all $y \in \Sigma_2^*$. $\square$

---

## Lemma 3 (Effective Periodic Convergence & Output-Collision Stabilization)

Let $C_{\mathrm{mp}} \subseteq \{C_1, \dots, C_s\}$ be the collection of all **degenerate** or **monoperiodic** closed SCCs of $M$. Set $P := \mathrm{lcm}\{p_C : C \in C_{\mathrm{mp}}\}$ (taking $P := 1$ if $C_{\mathrm{mp}} = \emptyset$).

For each $C \in C_{\mathrm{mp}}$, let $\mathcal{P}_C$ be the finite set of all positive-probability runs $\pi_0$ of $T$ that stay in $Q_{\mathrm{tr}}$ during steps $0, \dots, t_0 - 1$ (for some $t_0 \in \{0, \dots, T_0\}$) and enter $C$ at step $t_0$ (ending in some state $u(\pi_0) \in C$, outputting prefix string $w_{\mathrm{pre}}(\pi_0) \in \Sigma_2^*$, with exact rational probability $p(\pi_0) > 0$). Let $\mathcal{F} := \{(\pi_0, v) : C \in C_{\mathrm{mp}},\; \pi_0 \in \mathcal{P}_C,\; v \in C,\; h_{\$, v} > 0\}$, where $h_{\$, v} := \sum_{q \in Q_{\mathrm{acc}}} (V_\$)_{v, q}$ is the accepting probability at `$` from $v$.

1. **Effective Markov convergence:** For each $C \in C_{\mathrm{mp}}$, there exist effectively computable exact rational stationary vectors $\pi_{C, j} \in \Delta_{C^{(j)}}$ (for each cyclic class $C^{(j)}$ of $C$, $j \in \mathbb{Z}_{p_C}$, extended by $\pi_{C, j}(v) := 0$ for $v \notin C^{(j)}$) and an effectively computable integer $N_2 \ge T_0$ such that for every $C \in C_{\mathrm{mp}}$, every $u \in C$, every $v \in C$, and every $m \ge N_2 - T_0$,
   $$\bigl|(M_C^m)_{u, v} - \pi_{C, (j(u) + m) \bmod p_C}(v)\bigr| < \frac{\delta}{8 |Q_{\mathrm{non}}| \cdot (1 + |\mathcal{F}|)}. \tag{2}$$
   *(Proof: $M_C^{p_C}$ restricted to each cyclic class $C^{(j)}$ is primitive; take $r_0 := |C^{(j)}|^2$, compute $\gamma := \min_{a, b \in C^{(j)}} (M_C^{r_0 p_C})_{a, b} > 0$, solve the exact rational linear system $\pi_{C, j}^T M_C^{p_C}|_{C^{(j)}} = \pi_{C, j}^T$ with $\sum \pi_{C, j} = 1$, and use the standard $\ell_1$-contraction bound $\|x^T M_C^{r p_C} - \pi_{C, j}^T\|_1 \le 2(1 - \gamma)^{\lfloor r / r_0 \rfloor}$. Note that for any $m = r p_C + d$ with $0 \le d < p_C$, $M_C^m = M_C^{r p_C} M_C^d$ maps $C^{(j(u))}$ to $C^{(j(u)+d)}$ with stationary vector $\pi_{C, j(u)}^T M_C^d = \pi_{C, j(u)+d}^T$, so $\ell_1$-contractivity of $M_C^d$ yields the exact same bound!)*

2. **Exact stabilization of output collisions:** For any pair $(\pi_0, v) \in \mathcal{F}$ (with $\pi_0 \in \mathcal{P}_C$, entry time $t_0$, $u_0 := u(\pi_0)$) and any $n \ge T_0$, let $Y(\pi_0, v; n) \in \Sigma_2^*$ denote the unique output string emitted by following $\pi_0$, staying in $C$ for $n - t_0$ steps ending at $v$, and printing $f_\$(v)$ at `$`:
   - if $C$ is degenerate, $Y(\pi_0, v; n) := w_{\mathrm{pre}}(\pi_0) f_\$(v)$ (rate $\rho_C := 0$, independent of $n$);
   - if $C$ is monoperiodic (with primitive root $z_C$, length $L_C := |z_C|$, rate $\rho_C = a_C / b_C > 0$, potential $\Phi_C$, phase $\psi_C$),
     $$Y(\pi_0, v; n) := w_{\mathrm{pre}}(\pi_0) \cdot z_C^\infty\bigl[\psi_C(u_0) \;\dots\; \psi_C(u_0) + \ell(u_0, v, n - t_0) - 1\bigr] \cdot f_\$(v),$$
     which is well-defined whenever $v$ is reachable from $u_0$ in $n - t_0$ steps (i.e., $j_C(v) \equiv j_C(u_0) + n - t_0 \pmod{p_C}$).

   Let $L_{\max} := \max\bigl(\{|w_{\mathrm{pre}}(\pi_0)| + |f_\$(v)| : (\pi_0, v) \in \mathcal{F}\} \cup \{|y| : y \in Y_{\mathrm{early}}\}\bigr)$ and $Z_{\max} := \max(\{1\} \cup \{L_C : C \in C_{\mathrm{mp}} \text{ monoperiodic}\})$. Choose an explicit integer $N_3 \ge \max(N_2, T_0 + 1)$ such that:
   - for every monoperiodic $C \in C_{\mathrm{mp}}$ and every $(\pi_0, v) \in \mathcal{F}$ entering $C$, $\ell(u_0, v, N_3 - t_0) \ge 2 L_{\max} + 2 Z_{\max}^2 + 1$;
   - for every pair of monoperiodic $C, C' \in C_{\mathrm{mp}}$ with $\rho_C \ne \rho_{C'}$, $|\rho_C - \rho_{C'}| N_3 > 2 L_{\max} + 2 \max(\rho_C, \rho_{C'}) T_0 + 2 \max_C \max_{u, v} \frac{|\Phi_C(v) - \Phi_C(u)|}{b_C} + 1$.

   Then for **every** residue class $r \in \{0, 1, \dots, P - 1\}$ and **every** two elements $e_1, e_2 \in Y_{\mathrm{early}} \sqcup \mathcal{F}(r)$ (identifying $y \in Y_{\mathrm{early}}$ with the constant string $Y(y; n) := y$, and letting $\mathcal{F}(r)$ be the subset of $(\pi_0, v) \in \mathcal{F}$ satisfying $j_C(v) \equiv j_C(u_0) + r - t_0 \pmod{p_C}$):
   **The equality $Y(e_1; Pt + r) = Y(e_2; Pt + r)$ holds either for ALL $t$ with $Pt + r \ge N_3$, or for NO $t$ with $Pt + r \ge N_3$.**

### Proof

Fix $r \in \{0, \dots, P - 1\}$ and $e_1, e_2 \in Y_{\mathrm{early}} \sqcup \mathcal{F}(r)$, and let $n = Pt + r \ge N_3$.
- If both have rate $0$ ($Y_{\mathrm{early}}$ or degenerate $C$): both strings are completely independent of $n$.
- If one has rate $0$ and the other has rate $\rho_C > 0$: the latter has length $\ge \ell(u_0, v, n - t_0) > L_{\max}$, strictly exceeding the former's length $\le L_{\max}$, so they are unequal for all $n \ge N_3$.
- If both are monoperiodic with $\rho_C \ne \rho_{C'}$: by the second bound defining $N_3$, $|Y(e_1; n)| \ne |Y(e_2; n)|$ for all $n \ge N_3$.
- If both are monoperiodic with $\rho_C = \rho_{C'} = \rho > 0$:
  1. Write $|Y(e_i; n)| = \rho n + \kappa_i$ where $\kappa_i := |w_{\mathrm{pre}}(\pi_i)| + |f_\$(v_i)| - \rho t_i + \frac{\Phi_i(v_i) - \Phi_i(u_i)}{b_i}$ is independent of $n$. Thus $|Y(e_1; n)| = |Y(e_2; n)|$ holds iff $\kappa_1 = \kappa_2$ (independent of $t$).
  2. Assume $\kappa_1 = \kappa_2$. Set $K_{\mathrm{pre}} := L_{\max} + L_C L_{C'}$ and $K_{\mathrm{suf}} := L_{\max} + L_C L_{C'}$. By Lemma 2(2), $\rho_C p_C \in L_C \mathbb{Z}$ and $\rho_{C'} p_{C'} \in L_{C'} \mathbb{Z}$; since $p_C \mid P$ and $p_{C'} \mid P$, increasing $n$ by $P$ increases the middle segment lengths $\ell_1(n), \ell_2(n)$ by exact multiples of $L_C$ and $L_{C'}$, respectively. Therefore both the length-$K_{\mathrm{pre}}$ prefix AND the length-$K_{\mathrm{suf}}$ suffix of $Y(e_i; Pt + r)$ are completely independent of $t$ for all $Pt + r \ge N_3$ (since $\ell_i(n) > 2 L_{\max} + 2 L_C L_{C'}$).
  3. Finally, if $Y(e_1; n)$ and $Y(e_2; n)$ have equal lengths, equal length-$K_{\mathrm{pre}}$ prefixes, and equal length-$K_{\mathrm{suf}}$ suffixes, then on the entire middle range $[L_{\max}, |Y(e_1; n)| - L_{\max})$ the two strings are periodic with periods $L_C$ and $L_{C'}$ and agree on the initial subwindow $[L_{\max}, L_{\max} + L_C L_{C'})$ of length $L_C L_{C'} \ge L_C + L_{C'} - \gcd(L_C, L_{C'})$. By the elementary Fine–Wilf periodicity lemma *(if $u$ has periods $p$ and $q$ and $|u| \ge p + q - \gcd(p, q)$, then $u$ has period $\gcd(p, q)$)*, the two strings agree on the entire middle range. Hence $Y(e_1; Pt + r) = Y(e_2; Pt + r)$ holds for ALL $Pt + r \ge N_3$ iff it holds at the single smallest $n_0 = Pt_0^* + r \ge N_3$. $\square$

---

## Proof of Theorem 1 (The Decision Algorithm)

Set $N^* := \max\bigl(\{N_3\} \cup \{N_1(C, \delta) : C \text{ spreading}\}\bigr)$ (effectively computable).

1. **Finite check ($0 \le n < N^*$):** For each $n \in \{0, 1, \dots, N^* - 1\}$, simulate $T$ exactly in rational arithmetic on `‡ a^n $` (finite support of at most $|Q|^{n+2}$ paths) and check whether $\exists y \in \Sigma_2^*$ with $T(y | a^n) \ge \alpha$. If so, output **`NONEMPTY`**.
2. **Asymptotic check ($n \ge N^*$):** For each residue class $r \in \{0, 1, \dots, P - 1\}$:
   - Partition $Y_{\mathrm{early}} \sqcup \mathcal{F}(r)$ into equivalence classes $\mathcal{E}_1(r), \dots, \mathcal{E}_{m(r)}(r)$ by testing $Y(e_1; n_0(r)) = Y(e_2; n_0(r))$ at the smallest $n_0(r) = Pt + r \ge N^*$.
   - For each equivalence class $\mathcal{E}_j(r)$, compute its exact rational limiting probability:
     $$p_j(r) := \sum_{y \in \mathcal{E}_j(r) \cap Y_{\mathrm{early}}} P_{\mathrm{early}}(y) \;+\; \sum_{(\pi_0, v) \in \mathcal{E}_j(r) \cap \mathcal{F}(r)} p(\pi_0) \cdot \pi_{C, (j_C(u(\pi_0)) + r - t_0) \bmod p_C}(v) \cdot h_{\$, v}.$$
   - If any $r \in \{0, \dots, P - 1\}$ and any $j \in \{1, \dots, m(r)\}$ satisfies $p_j(r) \ge \alpha - \delta / 2$, output **`NONEMPTY`**.
3. Otherwise, output **`EMPTY`**.

### Correctness

Fix any $n = Pt + r \ge N^*$ ($r \in \{0, \dots, P - 1\}$) and any $y \in \Sigma_2^*$. By Lemma 1, Type C runs contribute $< \delta / 8$ total. By Lemma 2(3), for every spreading closed SCC $C_i$, Type B runs entering $C_i$ contribute $< \delta / (8 s)$ to $y$; summing over all $\le s$ spreading SCCs gives $< \delta / 8$ total.
- If $y$ does **not** equal $Y(e; n)$ for any $e \in Y_{\mathrm{early}} \sqcup \mathcal{F}(r)$, then $y$ receives zero mass from Type A and zero mass from degenerate/monoperiodic Type B runs, so
  $$T(y | a^n) < \frac{\delta}{8} + \frac{\delta}{8} = \frac{\delta}{4} < \frac{\delta}{2} < \alpha.$$
- If $y = y_j(n)$ equals $Y(e; n)$ for some $e \in \mathcal{E}_j(r)$ (by Lemma 3(2), the class $\mathcal{E}_j(r)$ is unique and independent of $t$), then by Lemma 3(1) eq. (2), the difference between the Type A + monoperiodic/degenerate Type B probability of $y_j(n)$ and $p_j(r)$ is strictly less than
  $$\sum_{(\pi_0, v) \in \mathcal{E}_j(r) \cap \mathcal{F}(r)} p(\pi_0) \cdot \frac{\delta}{8 |Q_{\mathrm{non}}| (1 + |\mathcal{F}|)} \cdot h_{\$, v} < \frac{\delta}{8}$$
  (since $p(\pi_0), h_{\$, v} \le 1$). Adding the nonnegative Type C + spreading Type B mass (which lies in $[0, \delta/4)$) yields
  $$p_j(r) - \frac{\delta}{8} < T(y_j(n) | a^n) < p_j(r) + \frac{3\delta}{8},$$
  hence $\bigl|T(y_j(n) | a^n) - p_j(r)\bigr| < \delta / 2$.

Therefore:
- **If $\exists (n, y)$ with $T(y | a^n) \ge \alpha$:** Either $n < N^*$ (caught in Step 1), or $n = Pt + r \ge N^*$, in which case $y = y_j(n)$ for some $\mathcal{E}_j(r)$ (since $T(y | a^n) \ge \alpha > \delta / 4$) and $p_j(r) > T(y | a^n) - \delta / 2 \ge \alpha - \delta / 2$ (caught in Step 2). Thus the algorithm outputs **`NONEMPTY`**.
- **If $\forall (n, y)$, $T(y | a^n) \le \alpha - \delta$:** Step 1 rejects. In Step 2, for every $r, j$, choosing any $t$ with $n = Pt + r \ge N^*$ gives $p_j(r) < T(y_j(n) | a^n) + \delta / 2 \le \alpha - \delta / 2$. Thus the algorithm outputs **`EMPTY`**. $\square$
