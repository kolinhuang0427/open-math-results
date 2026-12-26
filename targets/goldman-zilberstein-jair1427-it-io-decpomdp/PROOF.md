# Proof: Finite-Horizon Transition- and Observation-Independent Dec-POMDPs Are $\mathsf{PSPACE}$-Complete

> **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4. It is a self-contained complexity-theoretic proof submitted for internal audit.

## Problem Formulation

Following Goldman and Zilberstein (*JAIR* **22**, 2004, pp. 143–174, §2, pp. 146–149, and §3, pp. 157–159), an $n$-agent finite-horizon **Dec-POMDP with independent transitions and observations** ($\mathrm{IT,IO\text{-}Dec\text{-}POMDP}$) is given by:

- $n \ge 1$ agents (with $n = 2$ as the base case in Definitions 1–2);
- finite local state sets $S_1, \dots, S_n$ with global state space $S = S_1 \times \dots \times S_n$ and distinguished initial state $s^0 = (s_1^0, \dots, s_n^0) \in S$;
- finite local action sets $A_1, \dots, A_n$ (write $A = A_1 \times \dots \times A_n$) and finite local observation sets $\Omega_1, \dots, \Omega_n$;
- rational transition probabilities $P_i(s'_i \mid s_i, a_i) \in \mathbb{Q}_{\ge 0}$ with $\sum_{s'_i \in S_i} P_i(s'_i \mid s_i, a_i) = 1$, defining $P(s' \mid s, a) = \prod_{i=1}^n P_i(s'_i \mid s_i, a_i)$ (Definition 1, p. 148);
- rational observation probabilities $O_i(o_i \mid s_i, a_i, s'_i) \in \mathbb{Q}_{\ge 0}$ with $\sum_{o_i \in \Omega_i} O_i(o_i \mid s_i, a_i, s'_i) = 1$, defining $O(o \mid s, a, s') = \prod_{i=1}^n O_i(o_i \mid s_i, a_i, s'_i)$ (Definition 2, p. 149);
- a rational global reward function $R : S \times A \times S \to \mathbb{Q}$ given explicitly as a table (see Remark 1 for factored additive rewards and explicit correlated initial distributions);
- a positive integer horizon $T \ge 1$ encoded in **unary** (matching Lemma 4, p. 158, where local policies have size polynomial in $|S_i| T$, and Papadimitriou & Tsitsiklis 1987 for single-agent finite-horizon POMDPs);
- a rational threshold $K \in \mathbb{Q}$.

*(If the input provides joint tables $P(s' \mid s, a)$ and $O(o \mid s, a, s')$ satisfying Definitions 1–2 rather than the factors $P_i, O_i$, each factor is recovered in polynomial time by fixing arbitrary $s_{-i}, a_{-i}, s'_{-i}$ and summing out $s'_{-i}$ or $o_{-i}$: $\sum_{s'_{-i}} P((s'_i, s'_{-i}) \mid (s_i, s_{-i}), (a_i, a_{-i})) = P_i(s'_i \mid s_i, a_i)$, and similarly for $O_i$.)*

A (possibly randomized behavioral) **local policy** $\pi_i$ for agent $i$ assigns to each local action-observation history $h_i^t = (a_i^0, o_i^1, \dots, a_i^{t-1}, o_i^t)$ ($0 \le t \le T - 1$) a distribution $\pi_i(\cdot \mid h_i^t)$ over $A_i$. A policy is **deterministic** if each $\pi_i(\cdot \mid h_i^t)$ is a point mass; since past actions are determined inductively by past observations along any trajectory of a deterministic policy, deterministic policies identify with maps $\pi_i : \bigcup_{t=0}^{T-1} \Omega_i^t \to A_i$. A joint policy $\pi = (\pi_1, \dots, \pi_n)$ has expected finite-horizon value
$$V(\pi) := \mathbb{E}_\pi\!\left[\sum_{t=0}^{T-1} R(S^t, A^t, S^{t+1})\right].$$
The decision problem asks whether there exists a joint policy $\pi$ with $V(\pi) \ge K$.

---

## Main Theorem

**Theorem.** *The finite-horizon decision problem for $n$-agent $\mathrm{IT,IO\text{-}Dec\text{-}POMDP}$ (with horizon $T$ in unary and explicit rational tables, for any fixed $n \ge 1$ or with $n$ part of the input) is $\mathsf{PSPACE}$-complete. Consequently, $\mathrm{IT,IO\text{-}Dec\text{-}POMDP} \in \mathsf{PSPACE} \subseteq \mathsf{EXP} \subseteq \mathsf{NEXP}$, so it lies in a complexity class strictly lower than $\mathsf{NEXP}$ assuming the standard separation $\mathsf{PSPACE} \neq \mathsf{NEXP}$.*

*(The proof of $\mathsf{PSPACE}$-hardness holds already for $n = 2$ non-jointly-fully-observable instances — i.e., strictly outside Dec-MDPs — and requires no external citation beyond the standard $\mathsf{PSPACE}$-completeness of $\mathrm{TQBF}$.)*

---

## Part 1: Membership in $\mathsf{PSPACE}$

### Lemma 1 (Product Factorization, Reward Collapse, and Convexity)

Define the collapsed reward $\bar{R} : S \times A \to \mathbb{Q}$ by
$$\bar{R}(s, a) := \sum_{s' \in S} \left(\prod_{i=1}^n P_i(s'_i \mid s_i, a_i)\right) R(s, a, s').$$
For each agent $i$, let $d_i := T |S_i| |A_i|$, and for any local policy $\pi_i$, define its **marginal occupancy vector** $\mu(\pi_i) \in \mathbb{Q}_{\ge 0}^{d_i}$ by
$$\mu(\pi_i)(t, s_i, a_i) := \Pr_{\pi_i}(S_i^t = s_i, A_i^t = a_i) \qquad (0 \le t \le T - 1,\; s_i \in S_i,\; a_i \in A_i).$$
Let $V_i := \{\mu(\pi_i) : \pi_i \text{ deterministic}\}$ and $P_i := \mathrm{conv}(V_i) \subseteq [0, 1]^{d_i}$. Define the multilinear functional
$$\Phi(\mu_1, \dots, \mu_n) := \sum_{t=0}^{T-1} \sum_{s \in S,\; a \in A} \bar{R}(s, a) \prod_{i=1}^n \mu_i(t, s_i, a_i).$$
Then:
1. For every joint (possibly randomized behavioral) policy $\pi = (\pi_1, \dots, \pi_n)$, $V(\pi) = \Phi(\mu(\pi_1), \dots, \mu(\pi_n))$.
2. $\sup_{\pi} V(\pi) = \max_{(\mu_1, \dots, \mu_n) \in P_1 \times \dots \times P_n} \Phi(\mu_1, \dots, \mu_n) = \max_{\pi_1, \dots, \pi_n \text{ det.}} V(\pi_1, \dots, \pi_n)$.

**Proof.**
1. Let $H_i^t = (s_i^0, a_i^0, o_i^1, s_i^1, a_i^1, \dots, o_i^t, s_i^t, a_i^t)$ denote agent $i$'s full local trajectory through action $a_i^t$. We prove by induction on $t$ that $\Pr_\pi(H_1^t, \dots, H_n^t) = \prod_{i=1}^n \Pr_{\pi_i}(H_i^t)$, where $\Pr_{\pi_i}(H_i^t)$ is the probability of $H_i^t$ in the isolated single-agent POMDP $(S_i, s_i^0, A_i, \Omega_i, P_i, O_i)$ under $\pi_i$.
   - *Base case ($t = 0$):* $\Pr_\pi(S^0 = s, A^0 = a) = \prod_{i=1}^n \mathbf{1}[s_i = s_i^0]\,\pi_i(a_i \mid \emptyset) = \prod_{i=1}^n \Pr_{\pi_i}(H_i^0)$.
   - *Inductive step ($t \to t+1$):* By Definitions 1 and 2 and the locality of each $\pi_i$,
     $$\Pr_\pi(H_1^{t+1}, \dots, H_n^{t+1}) = \Pr_\pi(H_1^t, \dots, H_n^t)\, P(s^{t+1} \mid s^t, a^t)\, O(o^{t+1} \mid s^t, a^t, s^{t+1}) \prod_{i=1}^n \pi_i(a_i^{t+1} \mid h_i^{t+1})$$
     $$= \prod_{i=1}^n \Bigl[\Pr_{\pi_i}(H_i^t)\, P_i(s_i^{t+1} \mid s_i^t, a_i^t)\, O_i(o_i^{t+1} \mid s_i^t, a_i^t, s_i^{t+1})\, \pi_i(a_i^{t+1} \mid h_i^{t+1})\Bigr] = \prod_{i=1}^n \Pr_{\pi_i}(H_i^{t+1}).$$
   For any fixed $(s, a) \in S \times A$, summing over all $(H_1^t, \dots, H_n^t)$ with $(s_i^t, a_i^t) = (s_i, a_i)$ factorizes as $\Pr_\pi(S^t = s, A^t = a) = \prod_{i=1}^n \mu(\pi_i)(t, s_i, a_i)$. Therefore,
   $$\mathbb{E}_\pi[R(S^t, A^t, S^{t+1})] = \sum_{s, a, s'} \Pr_\pi(S^t = s, A^t = a)\, P(s' \mid s, a)\, R(s, a, s') = \sum_{s, a} \bar{R}(s, a) \prod_{i=1}^n \mu(\pi_i)(t, s_i, a_i).$$
   Summing over $t = 0, \dots, T - 1$ yields $V(\pi) = \Phi(\mu(\pi_1), \dots, \mu(\pi_n))$.

2. For any randomized behavioral policy $\pi_i$, define a random deterministic policy $F_i$ by drawing $F_i(h_i^t) \sim \pi_i(\cdot \mid h_i^t)$ independently for every $h_i^t \in \bigcup_{t=0}^{T-1} (A_i \times \Omega_i)^t$. Because every history along a single trajectory has strictly increasing length, no history $h_i^t$ is queried twice in one trajectory, so for every trajectory $H_i^{T-1}$, $\Pr_{\pi_i}(H_i^{T-1}) = \mathbb{E}_{F_i}[\Pr_{F_i}(H_i^{T-1})]$. Marginalizing gives $\mu(\pi_i) = \mathbb{E}_{F_i}[\mu(F_i)]$. Along any trajectory of a deterministic $F_i$, each past action $a_i^\tau$ is inductively determined by $(o_i^1, \dots, o_i^\tau)$, so $\mu(F_i) = \mu(\tilde{F}_i)$ for a deterministic policy $\tilde{F}_i : \bigcup_{t=0}^{T-1} \Omega_i^t \to A_i$. Hence $\mu(\pi_i) \in \mathrm{conv}(V_i) = P_i$.

   Conversely, let $(\mu_1, \dots, \mu_n) \in P_1 \times \dots \times P_n$, and write each $\mu_i = \sum_{j} \lambda_{i,j} \mu(\pi_i^{(j)})$ with $\lambda_{i,j} \ge 0$, $\sum_j \lambda_{i,j} = 1$, and $\pi_i^{(j)}$ deterministic. By multilinearity of $\Phi$,
   $$\Phi(\mu_1, \dots, \mu_n) = \sum_{j_1, \dots, j_n} \left(\prod_{i=1}^n \lambda_{i, j_i}\right) \Phi\!\bigl(\mu(\pi_1^{(j_1)}), \dots, \mu(\pi_n^{(j_n)})\bigr) \le \max_{\pi_1, \dots, \pi_n \text{ det.}} V(\pi_1, \dots, \pi_n).$$
   Since every deterministic tuple gives a point in $P_1 \times \dots \times P_n$, all three quantities coincide (and the supremum is attained). $\square$

*(Remark: If agents receive an independent initial observation $o_i^0 \sim O_i^0(\cdot \mid s_i^0)$ prior to $a_i^0$, the same induction holds with $\Pr_{\pi_i}(s_i^0, o_i^0, a_i^0) = \mathbf{1}[s_i = s_i^0]\,O_i^0(o_i^0 \mid s_i^0)\,\pi_i(a_i^0 \mid o_i^0)$ and one extra denominator factor in $Q_i$ below. If the horizon convention sums over $t = 0, \dots, T$, simply replace $T$ by $T + 1$.)*

---

### Lemma 2 (Rational Polytope Denominators and Separating Hyperplane Bound)

For each agent $i$, let $M_i \ge 1$ be the product of all denominators of the reduced rational entries in $P_i$ and $O_i$, and set $Q_i := M_i^{2(T - 1)}$ and $d_i := T |S_i| |A_i|$. Let $S_i^{\mathrm{vert}} := \{Q_i \mu(\pi_i) : \pi_i \text{ deterministic}\}$ and $P'_i := \mathrm{conv}(S_i^{\mathrm{vert}})$. Set
$$B_{w, i} := d_i^{d_i} Q_i^{d_i}, \qquad B_{\beta, i} := d_i^{d_i + 1} Q_i^{d_i + 1}.$$
Then:
1. $S_i^{\mathrm{vert}} \subseteq \{0, 1, \dots, Q_i\}^{d_i}$, and $\log_2 Q_i = 2(T - 1)\log_2 M_i$ is polynomial in the input size (for unary $T$).
2. For any integer vector $y \in \{0, 1, \dots, Q_i\}^{d_i}$, we have $y \in P'_i$ if and only if there is **no** integer pair $(w, \beta) \in \mathbb{Z}^{d_i} \times \mathbb{Z}$ with $\max_\ell |w_\ell| \le B_{w, i}$ and $|\beta| \le B_{\beta, i}$ such that
   $$w^\top y > \beta \qquad \text{and} \qquad \max_{\pi_i \text{ det.}} w^\top \bigl(Q_i \mu(\pi_i)\bigr) \le \beta.$$
3. Each coefficient of $(w, \beta)$ has bit-length $O(d_i \log(d_i Q_i))$, which is polynomial in the input size.

**Proof.**
1. For any deterministic $\pi_i$, $t \in \{0, \dots, T-1\}$, $s_i \in S_i$, and $a_i \in A_i$,
   $$\mu(\pi_i)(t, s_i, a_i) = \sum_{o^{1..t} \in \Omega_i^t :\, \pi_i(o^{1..t}) = a_i}\; \sum_{s_i^1, \dots, s_i^{t-1} \in S_i} \prod_{\tau=0}^{t-1} P_i(s_i^{\tau+1} \mid s_i^\tau, \pi_i(o^{1..\tau}))\, O_i(o_i^{\tau+1} \mid s_i^\tau, \pi_i(o^{1..\tau}), s_i^{\tau+1}),$$
   with $s_i^0$ fixed (at $t = 0$, the probability is $\mathbf{1}[s_i = s_i^0, a_i = \pi_i(\emptyset)] \in \{0, 1\}$). Each summand is a product of $t$ entries of $P_i$ and $t$ entries of $O_i$, so multiplying by $M_i^{2t}$ — and hence by $Q_i = M_i^{2(T-1)}$ since $t \le T - 1$ — yields an integer. Since $0 \le \mu(\pi_i)(t, s_i, a_i) \le 1$, we get $Q_i \mu(\pi_i) \in \{0, 1, \dots, Q_i\}^{d_i}$. Also $\log_2 M_i$ is at most the sum of bit-lengths of the denominators in $P_i$ and $O_i$, hence $\le |\text{input}|$.

2. ($\Rightarrow$) If $y \in P'_i = \mathrm{conv}(S_i^{\mathrm{vert}})$ and $w^\top s \le \beta$ for all $s \in S_i^{\mathrm{vert}}$, then $w^\top y \le \beta$ by convexity.

   ($\Leftarrow$) Suppose $y \in \{0, \dots, Q_i\}^{d_i} \setminus P'_i$. Write $d := d_i$, $Q := Q_i$, and $k := \dim(P'_i) \in \{0, \dots, d\}$.
   - If $d = 1$, then $P'_i = [a, b]$ with $a, b \in \{0, \dots, Q\}$; take $(w, \beta) = (-1, -a)$ if $y < a$ or $(1, b)$ if $y > b$, satisfying $|w| = 1 \le B_{w,i}$ and $|\beta| \le Q \le B_{\beta,i}$.
   - Assume $d \ge 2$.
     - *Case 1: $y \notin \mathrm{aff}(P'_i)$.* Then $k \le d - 1$. Pick an affine basis $v_0, \dots, v_k \in S_i^{\mathrm{vert}}$ of $\mathrm{aff}(P'_i)$. Extend the linearly independent vectors $v_1 - v_0, \dots, v_k - v_0$ with $d - k$ standard basis vectors $e_{j_1}, \dots, e_{j_{d-k}}$ to a basis of $\mathbb{R}^d$, forming an invertible $d \times d$ integer matrix $M_0$ with these rows. For each $r \in \{1, \dots, d - k\}$, let $A_r$ be the $(d - 1) \times d$ matrix obtained by deleting row $k + r$ ($e_{j_r}^\top$) from $M_0$, and define $w^{(r)} \in \mathbb{Z}^d$ by $w^{(r)}_\ell := (-1)^{\ell - 1} \det(A_r^{(\ell)})$, where $A_r^{(\ell)}$ omits column $\ell$. For every row $u^\top$ of $A_r$, $u^\top w^{(r)} = 0$ (Laplace expansion of a determinant with two identical rows), so $w^{(r)} \in \mathrm{aff}(P'_i)^\perp$ and $e_{j_s}^\top w^{(r)} = 0$ for $s \ne r$. Meanwhile, expanding $\det(M_0)$ along row $k + r$ gives $e_{j_r}^\top w^{(r)} = (-1)^{k + r + 1} \det(M_0) \ne 0$. Hence $w^{(1)}, \dots, w^{(d-k)}$ are linearly independent vectors in the $(d - k)$-dimensional space $\mathrm{aff}(P'_i)^\perp$, so they form a basis of it. Since $y - v_0 \notin (\mathrm{aff}(P'_i)^\perp)^\perp$, some $r$ satisfies $(w^{(r)})^\top (y - v_0) \ne 0$. Choose $w := \pm w^{(r)}$ so that $w^\top(y - v_0) > 0$, and set $\beta := w^\top v_0$. Then $w^\top s = \beta$ for all $s \in S_i^{\mathrm{vert}}$ and $w^\top y > \beta$.
     - *Case 2: $y \in \mathrm{aff}(P'_i) \setminus P'_i$.* Then $k \ge 1$. Because $P'_i = \mathrm{conv}(S_i^{\mathrm{vert}})$ is a $k$-dimensional polytope in $\mathrm{aff}(P'_i)$, it is cut out inside $\mathrm{aff}(P'_i)$ by its finitely many facet-defining inequalities. Thus $y$ violates some facet $F$ of $P'_i$: there exists an affine functional $g(z) = a^\top z - c$ with $g(s) \le 0$ on $P'_i$, $F = \{z \in P'_i : g(z) = 0\}$ of dimension $k - 1$, and $g(y) > 0$. Since $F = \mathrm{conv}(S_i^{\mathrm{vert}} \cap F)$, pick an affine basis $v_0, \dots, v_{k-1} \in S_i^{\mathrm{vert}} \cap F$ of $\mathrm{aff}(F)$ and a vertex $v_k \in S_i^{\mathrm{vert}} \setminus F$ (so $g(v_k) < 0$, hence $v_k \notin \mathrm{aff}(F)$). Then $v_1 - v_0, \dots, v_k - v_0$ span $\mathrm{aff}(P'_i) - v_0$ and are linearly independent; extend them by $e_{j_1}, \dots, e_{j_{d-k}}$ to form an invertible $d \times d$ matrix $M_0$. Let $A$ be the $(d - 1) \times d$ matrix obtained by deleting row $k$ ($(v_k - v_0)^\top$) from $M_0$, and define $w_\ell := (-1)^{\ell - 1} \det(A^{(\ell)})$. Then $w \in \mathbb{Z}^d$ vanishes on $v_1 - v_0, \dots, v_{k-1} - v_0$ (hence on $\mathrm{aff}(F) - v_0$), while expanding $\det(M_0)$ along row $k$ yields $(v_k - v_0)^\top w = (-1)^{k+1}\det(M_0) \ne 0$. Negating $w$ if necessary so that $(v_k - v_0)^\top w < 0$, set $\beta := w^\top v_0$. On the $k$-dimensional affine flat $\mathrm{aff}(P'_i)$, both $z \mapsto w^\top z - \beta$ and $g$ are affine functionals vanishing on the $(k - 1)$-dimensional flat $\mathrm{aff}(F)$ and strictly negative at $v_k$; hence $w^\top z - \beta = \lambda\, g(z)$ on $\mathrm{aff}(P'_i)$ for some $\lambda > 0$. Therefore $w^\top s \le \beta$ for all $s \in S_i^{\mathrm{vert}}$, while $w^\top y > \beta$.

   In both cases, every row of each $(d - 1) \times (d - 1)$ submatrix $A_r^{(\ell)}$ or $A^{(\ell)}$ is either a restriction of some $v_m - v_0 \in [-Q, Q]^d$ (Euclidean norm $\le \sqrt{d - 1}\, Q \le d Q$) or a standard basis vector (norm $\le 1 \le d Q$, since $Q \ge 1$). By Hadamard's inequality,
   $$|w_\ell| \le (d Q)^{d - 1} \le d^d Q^d = B_{w, i}, \qquad |\beta| = |w^\top v_0| \le d \cdot \max_\ell |w_\ell| \cdot Q \le d^{d+1} Q^{d+1} = B_{\beta, i}.$$

3. Immediate from $d_i = T|S_i||A_i|$ and $\log_2(d_i^{d_i+1} Q_i^{d_i+1}) = (d_i + 1)(\log_2 d_i + 2(T - 1)\log_2 M_i)$. $\square$

---

### Lemma 3 (Single-Agent Exact Optimization in $\mathsf{PSPACE}$)

Given an agent $i$ with scaled integer tables $\widehat{P}_i = M_i P_i$ and $\widehat{O}_i = M_i O_i$, horizon $T \ge 1$ in unary, and an integer weight vector $w \in \mathbb{Z}^{d_i}$ (indexed by $(t, s_i, a_i)$) of polynomial bit-length $L$, the exact integer
$$\mathrm{OPT}_i(w) := \max_{\pi_i \text{ det.}} w^\top \bigl(Q_i \mu(\pi_i)\bigr)$$
can be computed deterministically in polynomial space.

**Proof.**
Define the recursive integer procedure $\mathrm{Solve}_i(t, q)$ for $t \in \{0, \dots, T\}$ and $q : S_i \to \mathbb{Z}_{\ge 0}$:
- Base case ($t = T$): return $0$.
- Recursive case ($0 \le t \le T - 1$): return
  $$\max_{a \in A_i} \left[ M_i^{2(T - 1 - t)} \sum_{s \in S_i} w_{t, s, a}\, q(s) \;+\; \sum_{o \in \Omega_i} \mathrm{Solve}_i(t + 1, q_{a, o}) \right],$$
  where $q_{a, o}(s') := \sum_{s \in S_i} q(s)\, \widehat{P}_i(s' \mid s, a)\, \widehat{O}_i(o \mid s, a, s')$.

Let $q_0(s) := \mathbf{1}[s = s_i^0]$. For any deterministic policy $\pi_i : \bigcup_{t=0}^{T-1} \Omega_i^t \to A_i$, let $q_{o^{1..t}}$ be obtained from $q_0$ by applying $q \mapsto q_{\pi_i(o^{1..\tau}),\, o^{\tau+1}}$ for $\tau = 0, \dots, t - 1$. By induction on $t$,
$$q_{o^{1..t}}(s) = M_i^{2t} \Pr_{\pi_i}(S_i^t = s,\; O_i^{1..t} = o^{1..t}).$$
(Base $t = 0$: $\mathbf{1}[s = s_i^0]$. Step $t \to t + 1$: summing over $s \in S_i$ multiplies by $M_i P_i(s' \mid s, a) \cdot M_i O_i(o \mid s, a, s')$.) Note that $\sum_{o^{1..t}} \sum_{s \in S_i} q_{o^{1..t}}(s) = M_i^{2t}$, so every entry satisfies $0 \le q(s) \le M_i^{2t} \le Q_i$ (bit-length $\le \log_2 Q_i$). Moreover, at any history $h = o^{1..t}$, the choice of action $a = \pi_i(h)$ and the choices of subtree policies on distinct branches $o \in \Omega_i$ are mutually unconstrained, so backward induction on $t$ yields
$$\mathrm{Solve}_i(0, q_0) = \max_{\pi_i \text{ det.}} \sum_{t=0}^{T-1} \sum_{o^{1..t} \in \Omega_i^t} M_i^{2(T - 1 - t)} \sum_{s \in S_i} w_{t, s, \pi_i(o^{1..t})}\, q_{o^{1..t}}(s) = \max_{\pi_i \text{ det.}} w^\top \bigl(Q_i \mu(\pi_i)\bigr).$$

*Space bound:* The recursion depth is $T$ (polynomial in unary encoding). Each stack frame stores $q$ ($|S_i|$ integers of bit-length $\le \log_2 Q_i$), loop counters $(a, o)$, and running sums bounded in absolute value by $T Q_i \max |w|$ (bit-length $\le \log_2 T + \log_2 Q_i + L + 1$). Since space is reused across loop iterations over $a \in A_i$ and $o \in \Omega_i$, total space is $O(T \cdot (|S_i| \log_2 Q_i + \log_2 T + L))$, which is polynomial in the input size. $\square$

---

### Proof of Membership ($\mathrm{IT,IO\text{-}Dec\text{-}POMDP} \in \mathsf{PSPACE}$)

If $n = 1$, collapse $\bar{R}_1$ with common integer denominator $M_R$ of $(\bar{R}_1, K)$ and accept iff $\mathrm{Solve}_1(0, q_0) \ge M_R Q_1 K$, which is in $\mathsf{PSPACE}$ by Lemma 3.

For $n \ge 2$, first compute the collapsed reward table $\bar{R}(s, a)$ in polynomial time (its denominators divide $M_R^0 \prod_{i=1}^n M_i$, where $M_R^0$ is the common denominator of $R$). Let $M_R$ be a positive integer such that $M_R \bar{R}(s, a) \in \mathbb{Z}$ for all $(s, a)$ and $M_R K \in \mathbb{Z}$ (with $\log_2 M_R$ polynomial in the input size). Set $Q_{-n} := \prod_{i=1}^{n-1} Q_i$ (so $\log_2 Q_{-n} = \sum_{i=1}^{n-1} 2(T - 1)\log_2 M_i$ is polynomial).

Consider the following $\mathsf{NP}^{\mathsf{PSPACE}}$ algorithm:
1. Nondeterministically guess integer vectors $y_1 \in \{0, \dots, Q_1\}^{d_1}, \dots, y_{n-1} \in \{0, \dots, Q_{n-1}\}^{d_{n-1}}$ (total guessed bits $\sum_{i=1}^{n-1} d_i \lceil \log_2(Q_i + 1)\rceil$, polynomial).
2. For each $i \in \{1, \dots, n - 1\}$, test whether $y_i \in P'_i$. By Lemma 2, $y_i \notin P'_i$ iff there exists $(w, \beta) \in \mathbb{Z}^{d_i} \times \mathbb{Z}$ with $|w_\ell| \le B_{w, i}$, $|\beta| \le B_{\beta, i}$ such that $w^\top y_i > \beta$ and $\mathrm{OPT}_i(w) \le \beta$. By Lemma 3, $\mathrm{OPT}_i(w) \le \beta$ is decidable in $\mathsf{PSPACE}$, so non-membership is in $\mathsf{NP}^{\mathsf{PSPACE}} = \mathsf{NPSPACE} = \mathsf{PSPACE}$ (by Savitch's theorem). Since $\mathsf{PSPACE}$ is closed under complement, testing $y_i \in P'_i$ is in $\mathsf{PSPACE}$. Reject if any $y_i \notin P'_i$.
3. Compute the integer weight vector $w^{(n)} \in \mathbb{Z}^{d_n}$ given by
   $$w^{(n)}_{t, s_n, a_n} := \sum_{s_{-n}, a_{-n}} \bigl(M_R \bar{R}((s_{-n}, s_n), (a_{-n}, a_n))\bigr) \prod_{i=1}^{n-1} y_i(t, s_i, a_i).$$
   Since the explicit table $\bar{R}$ has polynomial size (in the input size), $w^{(n)}$ is computed in polynomial time and has polynomial bit-length.
4. Using Lemma 3, compute $\mathrm{OPT}_n(w^{(n)}) = \mathrm{Solve}_n(0, q_0)$ in $\mathsf{PSPACE}$, and accept iff $\mathrm{OPT}_n(w^{(n)}) \ge M_R Q_{-n} Q_n K$.

*Correctness:* Write $\mu_i := y_i / Q_i$. Notice $\mathrm{OPT}_n(w^{(n)}) = M_R Q_{-n} Q_n \max_{\pi_n \text{ det.}} \Phi(\mu_1, \dots, \mu_{n-1}, \mu(\pi_n))$.
- If there exists a joint policy of value $\ge K$, then by Lemma 1(2) there exist deterministic policies $(\pi_1^*, \dots, \pi_n^*)$ with $V(\pi_1^*, \dots, \pi_n^*) \ge K$. Guessing $y_i := Q_i \mu(\pi_i^*) \in S_i^{\mathrm{vert}} \subseteq P'_i$ passes step 2 by Lemma 2, and yields $\mathrm{OPT}_n(w^{(n)}) \ge M_R Q_{-n} Q_n V(\pi^*) \ge M_R Q_{-n} Q_n K$, so step 4 accepts.
- Conversely, if the algorithm accepts some guess $(y_1, \dots, y_{n-1})$, then $\mu_i = y_i / Q_i \in P_i$ for all $i \le n - 1$, and there is a deterministic $\pi_n$ with $\Phi(\mu_1, \dots, \mu_{n-1}, \mu(\pi_n)) \ge K$. By Lemma 1(2), $\max_{\pi \text{ det.}} V(\pi) \ge K$.

*Complexity class:* A nondeterministic polynomial-time machine querying $\mathsf{PSPACE}$ oracles lies in $\mathsf{NPSPACE}$ (each oracle call runs sequentially in polynomial space and frees its tape), and by Savitch's theorem $\mathsf{NPSPACE} = \mathsf{PSPACE}$. $\square$

*(Remark 1 — Extensions: The same $\mathsf{PSPACE}$ membership proof works verbatim for (a) **factored additive rewards** $R(s, a, s') = \sum_{e \in E} R_e(s_e, a_e, s'_e)$ given as explicit per-factor tables $R_e$: each factor collapses to $\bar{R}_e(s_e, a_e)$, terms with $n \notin e$ contribute a known integer constant $C := Q_n \sum_{e \not\ni n} (\prod_{i \in \{1,\dots,n-1\}\setminus e} Q_i) \sum_{t, s_e, a_e} (M_R \bar{R}_e(s_e, a_e)) \prod_{i \in e} y_i(t, s_i, a_i)$ (subtracted from the threshold $M_R Q_{-n} Q_n K$), and each factor $e \ni n$ adds $(\prod_{i \in \{1,\dots,n-1\}\setminus e} Q_i) \sum_{s_{e\setminus\{n\}}, a_{e\setminus\{n\}}} (M_R \bar{R}_e(s_e, a_e)) \prod_{i \in e \setminus \{n\}} y_i(t, s_i, a_i)$ to $w^{(n)}_{t, s_n, a_n}$; (b) **initial distributions**: a factored product distribution $b^0(s) = \prod_i b_i^0(s_i)$ needs no extra index (set $q_0(s) := M_{i,0} b_i^0(s)$ and set $Q_i := M_{i,0} M_i^{2(T-1)}$, where $M_{i,0}$ is the common denominator of $b_i^0$), while an **explicitly tabulated correlated initial distribution** $b^0(s_1, \dots, s_n)$ works by indexing $\mu_i(t, s_i^0, s_i, a_i) := \Pr_{\pi_i}(S_i^t = s_i, A_i^t = a_i \mid S_i^0 = s_i^0)$ (dimension $T |S_i|^2 |A_i|$), weighting the multilinear sum by $b^0(s^0)$ outside $\prod_i \mu_i$, and maintaining $q : S_i \times S_i \to \mathbb{Z}_{\ge 0}$ in $\mathrm{Solve}_i$ starting from $q_0(s_i^0, s_i) = \mathbf{1}[s_i = s_i^0]$ (implicitly/succinctly encoded correlated $b^0$ is outside scope); and (c) **time-varying rewards** $R_t(s, a, s')$, since $w^{(n)}$ is already indexed by $t$. Also note that in Part 2, if a non-constant second agent is desired, agent $2$ may have arbitrary dummy coin-flip transitions with zero effect on $V$. Finally, note that the algorithm only decides threshold existence $V(\pi^*) \ge K$; a witnessing $\mu_i^*$ with denominator $Q_i$ (and, via binary search on $K$, the exact optimum) is verifiable in $\mathsf{PSPACE}$ in the same way, and all coordinates of $\mu_i^*$ can be recovered in $\mathsf{FPSPACE}$ by sequential prefix search.)*

---

## Part 2: $\mathsf{PSPACE}$-Hardness (Self-Contained Reduction from $\mathrm{TQBF}$)

We reduce $\mathrm{TQBF}$ (deciding truth of a fully quantified Boolean formula $\Psi = \forall x_1 \exists y_1 \dots \forall x_k \exists y_k \bigwedge_{j=1}^m C_j$ in CNF, with $k \ge 1$ and $m \ge 1$; pad with unused variables if needed, and duplicate $C_1$ if $m = 1$ so that $m \ge 2$) in polynomial time to a $2$-agent (or $n$-agent, $n \ge 2$) finite-horizon $\mathrm{IT,IO\text{-}Dec\text{-}POMDP}$ that is **not** jointly fully observable.

*(Agent 1 encodes $\Psi$; agents $2, \dots, n$ are trivial dummies with $S_r = \{\bot\}$, $A_r = \{\mathrm{nop}\}$, $\Omega_r = \{\bot\}$, $P_r(\bot \mid \bot, \mathrm{nop}) = 1$, $O_r(\bot \mid \bot, \mathrm{nop}, \bot) = 1$.)*

For agent 1, set $A_1 = \{0, 1\}$, $\Omega_1 = \{0, 1, \bot\}$, horizon $T = 2k + 1$, and state space $S_1$ of size $6mk + 2$:
- initial state $s_1^0$;
- states $(X, j, i, b, \mathrm{sat})$ for $j \in \{1, \dots, m\}$, $i \in \{1, \dots, k\}$, $b, \mathrm{sat} \in \{0, 1\}$;
- states $(Y, j, i, \mathrm{sat})$ for $j \in \{1, \dots, m\}$, $i \in \{1, \dots, k\}$, $\mathrm{sat} \in \{0, 1\}$;
- absorbing terminal state $\mathrm{done}$.

Let $\mathrm{upd}(j, \mathrm{sat}, v, \beta) := 1$ if $\mathrm{sat} = 1$ or assigning $v \mapsto \beta$ satisfies clause $C_j$, and $0$ otherwise. Define $P_1, O_1, R_1$ (all rewards $0$ unless noted; threshold $K = 1$):
- From $s_1^0$ (any $a \in \{0, 1\}$): transition to $(X, j, 1, b, \mathrm{upd}(j, 0, x_1, b))$ with probability $\frac{1}{2m}$ for each $j \in \{1, \dots, m\}$ and $b \in \{0, 1\}$, emitting observation $b$ with probability $1$.
- From $(X, j, i, b, \mathrm{sat})$ on action $a \in \{0, 1\}$: transition deterministically to $(Y, j, i, \mathrm{upd}(j, \mathrm{sat}, y_i, a))$, emitting observation $\bot$ with probability $1$.
- From $(Y, j, i, \mathrm{sat})$ with $i < k$ (any $a$): transition to $(X, j, i + 1, b, \mathrm{upd}(j, \mathrm{sat}, x_{i+1}, b))$ with probability $\frac{1}{2}$ for each $b \in \{0, 1\}$, emitting observation $b$ with probability $1$.
- From $(Y, j, k, \mathrm{sat})$ (any $a$): transition deterministically to $\mathrm{done}$, emitting observation $\bot$ with probability $1$, and awarding reward $R_1 = \mathrm{sat} \in \{0, 1\}$.
- From $\mathrm{done}$ (any $a$): self-loop to $\mathrm{done}$, emitting $\bot$, reward $0$.

Set $R((s_1, \bot, \dots, \bot), (a_1, \mathrm{nop}, \dots, \mathrm{nop}), (s'_1, \bot, \dots, \bot)) := R_1(s_1, a_1, s'_1)$ and $K := 1$.

*Properties:*
1. **Polynomial size & unary horizon:** $|S_1| = 6mk + 2$, $|A_1| = 2$, $|\Omega_1| = 3$, $T = 2k + 1 \le |S_1|$, and all probabilities lie in $\{0, \frac{1}{2m}, \frac{1}{2}, 1\}$.
2. **Independence & non-Dec-MDP:** Definitions 1 and 2 hold by construction (product dynamics). Because $m \ge 2$, at $t = 1$ the joint observation $(b, \bot, \dots, \bot)$ occurs with positive probability for both $j = 1$ and $j = 2$ (distinct states in $S_1$), so no joint-observability map $J : \Omega_1 \times \dots \times \Omega_n \to S$ exists.
3. **Correctness:** At step $t = 2i - 1$ ($1 \le i \le k$), agent 1's observation history is $(x_1, \bot, x_2, \bot, \dots, x_i)$, which reveals $(x_1, \dots, x_i)$ and reveals nothing about $j$. Thus a deterministic policy $\pi_1$ specifies precisely a tuple of Skolem functions $y_i = f_i(x_1, \dots, x_i) \in \{0, 1\}$ ($1 \le i \le k$). Every pair $(j, x) \in \{1, \dots, m\} \times \{0, 1\}^k$ occurs with probability $\frac{1}{m 2^k} > 0$ and yields total reward $\mathbf{1}[(x, f(x)) \models C_j] \in \{0, 1\}$. Therefore,
   $$V(\pi_1) = \frac{1}{m 2^k} \sum_{j=1}^m \sum_{x \in \{0, 1\}^k} \mathbf{1}[(x, f(x)) \models C_j] \le 1,$$
   with equality if and only if $(x, f(x))$ satisfies every clause $C_j$ for every $x \in \{0, 1\}^k$. By Lemma 1(2), a joint policy (deterministic or randomized) with value $\ge 1$ exists if and only if such Skolem functions exist, i.e., if and only if $\Psi$ is true. $\square$

---

## Scope and Non-Claims

- This proof classifies finite-horizon $\mathrm{IT,IO\text{-}Dec\text{-}POMDP}$ with **unary horizon $T$** and **explicit rational tables** as $\mathsf{PSPACE}$-complete (and hence strictly below $\mathsf{NEXP}$ assuming $\mathsf{PSPACE} \neq \mathsf{NEXP}$). It does **not** prove the unconditional complexity-class separation $\mathsf{PSPACE} \neq \mathsf{NEXP}$.
- It does **not** cover **binary-encoded horizon $T$** (for which even single-agent finite-horizon POMDPs cease to be in $\mathsf{PSPACE}$ in general) or succinctly represented transitions/observations (e.g., circuits or dynamic Bayesian networks).
- It does **not** settle Conjectures 1–2 (p. 157) of Goldman and Zilberstein (2004) in full generality, nor the direct-communication open question on p. 168.
- Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
