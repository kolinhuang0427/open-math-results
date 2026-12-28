# Proof: Unconditional Exponential Oracle Query Lower Bounds for Strong Implementability

## Setting and Definitions

We follow Thielen and Krumke (`arXiv:0909.5029v1`, `ACAC2009.tex:139–233`, *EPTCS* `4:1–12`, 2009, `doi:10.4204/EPTCS.4.1`) verbatim.

For an integer $n \ge 1$, let $N := \{1, \dots, n\}$, $X := \{0, 1\}$, and $\Theta_i := \{0, 1\}$ for all $i \in N$, so $\Theta := \prod_{i=1}^n \Theta_i = \{0, 1\}^n$ has size $|\Theta| = 2^n$. For any $i \in N$ and $\theta \in \Theta$, write $\theta = (\theta_i, \theta_{-i})$ with $\theta_{-i} \in \Theta_{-i} := \prod_{j \ne i} \Theta_j$. Every instance below satisfies:
- $p : \Theta \to \mathbb{Q}_{>0}$ with $\sum_{\theta \in \Theta} p(\theta) = 1$, hence strictly positive marginals $p_i(\theta_i) := \sum_{\theta_{-i} \in \Theta_{-i}} p(\theta_i, \theta_{-i}) > 0$ and beliefs $q_i(\theta_{-i} \mid \theta_i) := p(\theta_i, \theta_{-i}) / p_i(\theta_i)$;
- $V_i : X \times \Theta \to \mathbb{Z} \subset \mathbb{Q}$ with $O(n)$-bit entries;
- $f : \Theta \to X$;
- each entry of $p$ is a dyadic rational with denominator dividing $2^{n+1}$ ($O(n)$-bit encoding).

A mechanism $\Gamma = (S_1, \dots, S_n, g, P)$ has **arbitrary** (finite or infinite) non-empty bid sets $S_i$, outcome function $g : S \to X$, and payment scheme $P : S \to \mathbb{Q}^n$ (where $S := \prod_{i=1}^n S_i$). A pure strategy profile $\alpha = (\alpha_1, \dots, \alpha_n)$ ($\alpha_i : \Theta_i \to S_i$) is a (Bayesian) equilibrium iff for every $i \in N$, $\theta_i \in \Theta_i$, and $s_i \in S_i$,
$$U_i^\Gamma(\alpha_{-i}, \alpha_i(\theta_i) \mid \theta_i) \ge U_i^\Gamma(\alpha_{-i}, s_i \mid \theta_i),$$
where
$$U_i^\Gamma(\alpha_{-i}, s_i \mid \theta_i) := \sum_{\theta_{-i} \in \Theta_{-i}} q_i(\theta_{-i} \mid \theta_i)\,\Bigl(V_i\bigl(g(\alpha_{-i}(\theta_{-i}), s_i), (\theta_i, \theta_{-i})\bigr) + P_i\bigl(\alpha_{-i}(\theta_{-i}), s_i\bigr)\Bigr).$$
(Note: $(\alpha_{-i}(\theta_{-i}), s_i)$ denotes the bid profile in which agent $i$ plays $s_i$ and each $j \ne i$ plays $\alpha_j(\theta_j)$.) The mechanism $\Gamma$ *strongly implements* $f$ iff $\Gamma$ has at least one equilibrium and every equilibrium $\alpha$ satisfies $g \circ \alpha = f$.

*(All three proofs also apply verbatim to mixed Bayesian equilibria $\alpha_i : \Theta_i \to \Delta(S_i)$ under the requirement that $g(s) = f(\theta)$ for all $s \in \mathrm{supp}(\alpha(\theta))$, as noted in each proof.)*

In the **oracle model** (`ACAC2009.tex:247–251`), the algorithm is given $(n, |X|, |\Theta_1|, \dots, |\Theta_n|)$ (input size $O(n)$ bits) and accesses $V$, $p$, and $f$ through oracle queries. Because we prove each lower bound while fixing **two** of $(f, V, p)$ publicly, all three bounds hold automatically for any combined $(V, p, f)$ oracle (even if one query returns an entire slice across $i$ and $x$ for a chosen $\theta$).

*(Remark on oracle-polynomial space:* This note establishes unconditional exponential **query / oracle-time** lower bounds. Whether an oracle Turing machine using $\mathrm{poly}(n)$ work-tape space and unrestricted time can decide Strong Implementability is **not** resolved here.)*

---

## Helper Lemma (Yao Query Bound from a Hidden-Witness Family)

**Lemma 0.** *Let $\mathcal{I}_0$ be a single YES (resp. NO) instance and let $\{\mathcal{I}_w : w \in W\}$ be a finite family of NO (resp. YES) instances indexed by a set $W$ of size $M := |W| \ge 1$. Suppose that for every oracle query $q$, the set of witnesses $w \in W$ on which $\mathcal{I}_w$ gives a different answer from $\mathcal{I}_0$ has size at most $d$ (in particular, $d = 1$ when each query hits at most one witness). Then:*
1. *Every deterministic oracle algorithm that correctly classifies $\mathcal{I}_0$ and all $\mathcal{I}_w$ ($w \in W$) makes at least $\lceil M / d \rceil$ queries in the worst case.*
2. *Every randomized oracle algorithm that errs with probability at most $\varepsilon \in [0, 1/2)$ on every instance makes at least $(1 - 2\varepsilon) M / d$ **expected** queries (on $\mathcal{I}_0$, hence in the worst case), and therefore also at least $(1 - 2\varepsilon) M / d$ queries in the worst case.*

*Proof.*
(1) Run the deterministic algorithm $A$ while answering every query according to $\mathcal{I}_0$. If $A$ asks $T < M / d$ queries, then the union of witnesses distinguished from $\mathcal{I}_0$ by those queries has size at most $dT < M$, so some $w^* \in W$ agrees with $\mathcal{I}_0$ on every query asked. Thus $A$ returns the same answer on $\mathcal{I}_0$ and $\mathcal{I}_{w^*}$, contradicting correctness.

(2) Consider the input distribution $\mu$ that puts probability $1/2$ on $\mathcal{I}_0$ and probability $1/(2M)$ on each $\mathcal{I}_w$ ($w \in W$). Write the randomized algorithm as a distribution over deterministic algorithms $R_r$ indexed by random coins $r$, with worst-case expected query count at most $T$ (in particular, $\mathbb{E}_r[k(r)] \le T$, where $k(r)$ is the number of queries $R_r$ makes on $\mathcal{I}_0$). For each coin string $r$, let $e(r) := \Pr_{I \sim \mu}[R_r \text{ errs on } I]$ and let $S(r) \subseteq W$ be the set of witnesses distinguished from $\mathcal{I}_0$ by the $k(r)$ queries made on $\mathcal{I}_0$, so $|S(r)| \le d k(r)$.
- If $R_r$ errs on $\mathcal{I}_0$, then $e(r) \ge \frac{1}{2} \ge \frac{1}{2} - \frac{d k(r)}{2M}$.
- If $R_r$ succeeds on $\mathcal{I}_0$, then it errs on every $w \in W \setminus S(r)$, so
  $$e(r) \ge \frac{1}{2} \cdot \frac{|W \setminus S(r)|}{M} \ge \frac{1}{2} - \frac{d k(r)}{2M}.$$

Thus $e(r) \ge \frac{1}{2} - \frac{d k(r)}{2M}$ holds unconditionally for every $r$. Taking expectations over $r$ and using $\mathbb{E}_r[e(r)] = \mathbb{E}_{I \sim \mu}[\Pr_r[R_r \text{ errs on } I]] \le \varepsilon$ yields
$$\varepsilon \ge \frac{1}{2} - \frac{d\,\mathbb{E}_r[k(r)]}{2M},$$
so $T \ge \mathbb{E}_r[k(r)] \ge (1 - 2\varepsilon) M / d$. Since the worst-case query count is at least the worst-case expected query count, the same lower bound holds for worst-case queries. $\square$

---

## Theorem 1 ($f$-Only Oracle Lower Bound, All $n \ge 1$)

Fix $n \ge 1$, $X = \{0, 1\}$, $\Theta_i = \{0, 1\}$, $V_i(x, \theta) := 0$ for all $i \in N, x \in X, \theta \in \Theta$, and $p(\theta) := 2^{-n}$ for all $\theta \in \Theta$. Then:
1. A social choice function $f : \{0, 1\}^n \to \{0, 1\}$ is strongly implementable iff $f$ is **constant**.
2. Every deterministic oracle algorithm deciding Strong Implementability (even knowing $V$ and $p$) requires at least **$2^n$** queries to $f$.
3. Every randomized oracle algorithm with error $\varepsilon \in [0, 1/2)$ requires at least **$(1 - 2\varepsilon) 2^n$** expected (and hence worst-case) queries to $f$.

*Proof.*
First, note that $p(\theta) = 2^{-n} > 0$, $\sum_\theta p(\theta) = 1$, $p_i(\theta_i) = 1/2 > 0$, and $q_i(\theta_{-i} \mid \theta_i) = 2^{-(n-1)}$ for all $i \in N$ and $\theta \in \Theta$.

**(1) ($\Leftarrow$):** If $f(\theta) = c \in \{0, 1\}$ for all $\theta$, let $\Gamma = (\{0\}, \dots, \{0\}, g, P)$ with $g(0, \dots, 0) := c$ and $P \equiv 0$. The unique strategy profile is trivially an equilibrium and achieves $g \circ \alpha \equiv c = f$.

**(1) ($\Rightarrow$):** Suppose $\Gamma = (S_1, \dots, S_n, g, P)$ strongly implements $f$. Let $\alpha = (\alpha_1, \dots, \alpha_n)$ be an equilibrium of $\Gamma$ (which exists by condition 1), so $g \circ \alpha = f$.

Let $\pi = (\pi_1, \dots, \pi_n)$ be **any** tuple of bijections $\pi_i : \Theta_i \to \Theta_i$, and write $\pi(\theta) := (\pi_1(\theta_1), \dots, \pi_n(\theta_n))$ and $\pi_{-i}(\theta_{-i}) := (\pi_j(\theta_j))_{j \ne i}$. Define the permuted strategy profile $\alpha^\pi$ by $\alpha^\pi_i(\theta_i) := \alpha_i(\pi_i(\theta_i))$.

For every $i \in N$, $\theta_i \in \Theta_i$, and $s_i \in S_i$, since $V_i \equiv 0$ and $\pi_{-i}$ is a bijection on $\Theta_{-i}$ (with $\Theta_{-1} = \{\emptyset\}$ when $n = 1$):
$$\begin{aligned}
U_i^\Gamma(\alpha^\pi_{-i}, s_i \mid \theta_i)
&= \sum_{\theta_{-i} \in \Theta_{-i}} 2^{-(n-1)} P_i\bigl(\alpha_{-i}(\pi_{-i}(\theta_{-i})), s_i\bigr) \\
&= \sum_{\theta'_{-i} \in \Theta_{-i}} 2^{-(n-1)} P_i\bigl(\alpha_{-i}(\theta'_{-i}), s_i\bigr)
= U_i^\Gamma\bigl(\alpha_{-i}, s_i \mid \pi_i(\theta_i)\bigr).
\end{aligned}$$
Because $\alpha$ is an equilibrium, $\alpha^\pi_i(\theta_i) = \alpha_i(\pi_i(\theta_i))$ maximizes the right-hand side over $s_i \in S_i$, and hence maximizes the left-hand side over $s_i \in S_i$. Therefore $\alpha^\pi$ is also an equilibrium of $\Gamma$.

By condition 2 of strong implementability, $g \circ \alpha^\pi = f$. Thus for every $\theta \in \Theta$,
$$f(\theta) = g(\alpha^\pi(\theta)) = g(\alpha(\pi(\theta))) = f(\pi(\theta)).$$
Given any two type profiles $\theta, \tilde{\theta} \in \{0, 1\}^n$, choose the XOR bijections $\pi_i(b) := b \oplus \theta_i \oplus \tilde{\theta}_i$, so $\pi(\theta) = \tilde{\theta}$ and hence $f(\theta) = f(\tilde{\theta})$. Therefore $f$ is constant. *(For mixed equilibria $\alpha_i : \Theta_i \to \Delta(S_i)$, the exact same definition $\alpha^\pi_i(\theta_i) := \alpha_i(\pi_i(\theta_i))$ preserves all expected utilities and yields $f(\theta) = g(s) = f(\pi(\theta))$ for any $s \in \mathrm{supp}(\alpha(\pi(\theta)))$.)*

**(2)–(3):** Apply Lemma 0 with $W = \{0, 1\}^n$ ($M = 2^n$), $\mathcal{I}_0$ given by $f_0 \equiv 0$ (constant, hence **YES**), and $\mathcal{I}_{\theta^*}$ given by $f_{\theta^*}(\theta) := \mathbf{1}[\theta = \theta^*]$ (non-constant since $2^n \ge 2$, hence **NO**). Each query $f(\theta)$ distinguishes at most $d = 1$ witness ($\theta^* = \theta$). $\square$

*(Remark: The exact same proof applies for any fixed $n \ge 1$ and arbitrary finite type spaces $\Theta_1, \dots, \Theta_n$, giving a deterministic query lower bound of $\prod_{i=1}^n |\Theta_i| = |\Theta|$ because the group $\prod_i \mathrm{Sym}(\Theta_i)$ acts transitively on $\Theta$.)*

---

## Key Necessary Condition (2-Cycle Bayesian Monotonicity for Agent 1)

**Lemma 1.** *Let $n \ge 1$, $X = \{0, 1\}$, $\Theta_i = \{0, 1\}$, and $f(\theta) := \theta_1$. Suppose $p : \Theta \to \mathbb{Q}_{>0}$ sums to $1$ and satisfies equal conditional beliefs for agent $1$:*
$$q_1(\theta_{-1} \mid 0) = q_1(\theta_{-1} \mid 1) =: q(\theta_{-1}) \qquad \text{for all } \theta_{-1} \in \Theta_{-1}.$$
*Define for each $\theta_{-1} \in \Theta_{-1}$:*
$$D_V(\theta_{-1}) := V_1\bigl(0, (0, \theta_{-1})\bigr) - V_1\bigl(1, (0, \theta_{-1})\bigr) + V_1\bigl(1, (1, \theta_{-1})\bigr) - V_1\bigl(0, (1, \theta_{-1})\bigr).$$
*If $(V, p, f)$ is strongly implementable (by pure or mixed equilibria, with arbitrary bid sets $S_i$ and arbitrary payments $P : S \to \mathbb{Q}^n$), then:*
$$\sum_{\theta_{-1} \in \Theta_{-1}} q(\theta_{-1})\, D_V(\theta_{-1}) \ge 0. \tag{$\star$}$$

*Proof.*
Let $\Gamma = (S_1, \dots, S_n, g, P)$ strongly implement $f$, and let $\alpha$ be an equilibrium of $\Gamma$. Pick $s_1^{(0)} \in \mathrm{supp}(\alpha_1(0))$ and $s_1^{(1)} \in \mathrm{supp}(\alpha_1(1))$ (for pure equilibria, simply $s_1^{(0)} = \alpha_1(0)$ and $s_1^{(1)} = \alpha_1(1)$).

For every $\theta_{-1} \in \Theta_{-1}$ and every $s_{-1} \in \mathrm{supp}(\alpha_{-1}(\theta_{-1}))$, since $(s_1^{(b)}, s_{-1}) \in \mathrm{supp}(\alpha(b, \theta_{-1}))$ for $b \in \{0, 1\}$, condition 2 yields:
$$g(s_1^{(0)}, s_{-1}) = f(0, \theta_{-1}) = 0 \qquad \text{and} \qquad g(s_1^{(1)}, s_{-1}) = f(1, \theta_{-1}) = 1.$$
Define $\Delta(\theta_{-1}) := \mathbb{E}_{s_{-1} \sim \alpha_{-1}(\theta_{-1})}\bigl[P_1(s_1^{(0)}, s_{-1}) - P_1(s_1^{(1)}, s_{-1})\bigr]$ (for pure $\alpha$, simply $P_1(\alpha_1(0), \alpha_{-1}(\theta_{-1})) - P_1(\alpha_1(1), \alpha_{-1}(\theta_{-1}))$).

- Optimality of $s_1^{(0)}$ over deviation $s_1^{(1)}$ for agent $1$ of type $\theta_1 = 0$:
  $$\sum_{\theta_{-1} \in \Theta_{-1}} q(\theta_{-1})\Bigl(V_1\bigl(0, (0, \theta_{-1})\bigr) - V_1\bigl(1, (0, \theta_{-1})\bigr) + \Delta(\theta_{-1})\Bigr) \ge 0.$$
- Optimality of $s_1^{(1)}$ over deviation $s_1^{(0)}$ for agent $1$ of type $\theta_1 = 1$:
  $$\sum_{\theta_{-1} \in \Theta_{-1}} q(\theta_{-1})\Bigl(V_1\bigl(1, (1, \theta_{-1})\bigr) - V_1\bigl(0, (1, \theta_{-1})\bigr) - \Delta(\theta_{-1})\Bigr) \ge 0.$$

Adding the two inequalities cancels $\sum_{\theta_{-1}} q(\theta_{-1})\,\Delta(\theta_{-1})$ identically (regardless of $S_i$, $\alpha_{-1}$, and $P_1$), yielding ($\star$). $\square$

---

## Theorem 2 ($V$-Only Oracle Lower Bound, All $n \ge 1$)

Fix $n \ge 1$, $X = \{0, 1\}$, $\Theta_i = \{0, 1\}$, $f(\theta) := \theta_1$, $p(\theta) := 2^{-n}$ for all $\theta \in \Theta$, and $V_i \equiv 0$ for all $i \ge 2$. Then:
1. Every deterministic oracle algorithm deciding Strong Implementability (even knowing $f$, $p$, and $V_2, \dots, V_n$) requires at least **$2^n$** queries to $V_1$ (even if a query on $\theta$ returns both $V_1(0, \theta)$ and $V_1(1, \theta)$).
2. Every randomized oracle algorithm with error $\varepsilon \in [0, 1/2)$ requires at least **$(1 - 2\varepsilon) 2^n$** expected (and hence worst-case) queries to $V_1$.

*Proof.*
Here $q_1(\theta_{-1} \mid 0) = q_1(\theta_{-1} \mid 1) = 2^{-(n-1)}$ for all $\theta_{-1} \in \Theta_{-1}$.

- **Base YES instance $\mathcal{I}_0$:** Set $V_1^{(0)}(x, \theta) := \mathbf{1}[x = \theta_1]$. Consider the mechanism $\Gamma$ with $S_1 = \{0, 1\}$, $S_i = \{0\}$ ($i \ge 2$), $g(s_1, 0, \dots, 0) := s_1$, and $P \equiv 0$. For any strategy profile $\alpha$ (necessarily $\alpha_i \equiv 0$ for $i \ge 2$) and any type $\theta_1 \in \{0, 1\}$, agent $1$'s expected utility from bid $s_1 \in \{0, 1\}$ is
  $$U_1^\Gamma(\alpha_{-1}, s_1 \mid \theta_1) = \sum_{\theta_{-1}} 2^{-(n-1)} \mathbf{1}[s_1 = \theta_1] = \mathbf{1}[s_1 = \theta_1],$$
  which is uniquely maximized at $s_1 = \theta_1$. Hence the unique equilibrium (even among mixed strategies) is $\alpha_1(\theta_1) = \theta_1$ (and $\alpha_i \equiv 0$ for $i \ge 2$), giving $g(\alpha(\theta)) = \theta_1 = f(\theta)$. Thus $\mathcal{I}_0$ is **YES**.

- **Perturbed NO instances $\mathcal{I}_{\theta^*}$ ($\theta^* \in \{0, 1\}^n$):** Identical to $V_1^{(0)}$ except at the single entry $(x, \theta) = (1 - \theta^*_1, \theta^*)$, where we set $V_1^{(\theta^*)}(1 - \theta^*_1, \theta^*) := 2^{n+1}$.
  - For every $\theta_{-1} \ne \theta^*_{-1}$: $D_{V^{(\theta^*)}}(\theta_{-1}) = (1 - 0) + (1 - 0) = 2$.
  - For $\theta_{-1} = \theta^*_{-1}$: whether $\theta^*_1 = 0$ or $\theta^*_1 = 1$, exactly one of the two subtracted terms becomes $2^{n+1}$ while the other three terms remain $1, 1, 0$, so $D_{V^{(\theta^*)}}(\theta^*_{-1}) = 2 - 2^{n+1}$.
  - Evaluating the left-hand side of ($\star$):
    $$\sum_{\theta_{-1} \in \Theta_{-1}} 2^{-(n-1)} D_{V^{(\theta^*)}}(\theta_{-1}) = 2 - 2^{-(n-1)} \cdot 2^{n+1} = 2 - 4 = -2 < 0.$$
  By Lemma 1, $\mathcal{I}_{\theta^*}$ is **NO**.

Each query to $V_1$ at $(x, \theta)$ (or even querying all $V_i(x, \theta)$ for a fixed $\theta$) distinguishes at most $d = 1$ witness ($\theta^* = \theta$). Applying Lemma 0 with $W = \{0, 1\}^n$ ($M = 2^n, d = 1$) completes the proof. $\square$

---

## Theorem 3 ($p$-Only Oracle Lower Bound, All $n \ge 2$)

Fix $n \ge 2$, $X = \{0, 1\}$, $\Theta_i = \{0, 1\}$, $f(\theta) := \theta_1$, $V_i \equiv 0$ for all $i \ge 2$, and
$$V_1(x, \theta) := \begin{cases} 2^n \cdot \mathbf{1}[x = \theta_1] & \text{if } \theta_2 = 0, \\ (2^n - 1) \cdot \mathbf{1}[x = 1 - \theta_1] & \text{if } \theta_2 = 1. \end{cases}$$
Then:
1. Every deterministic oracle algorithm deciding Strong Implementability (even knowing $f$ and $V$) requires at least **$2^{n-2}$** queries to $p$ (even if a query on $\theta_{-1}$ returns both $p(0, \theta_{-1})$ and $p(1, \theta_{-1})$).
2. Every randomized oracle algorithm with error $\varepsilon \in [0, 1/2)$ requires at least **$(1 - 2\varepsilon) 2^{n-2}$** expected (and hence worst-case) queries to $p$.

*Proof.*
Partition $\Theta_{-1} = H_0 \sqcup H_1$ where $H_0 := \{\theta_{-1} \in \Theta_{-1} : \theta_2 = 0\}$ and $H_1 := \{\theta_{-1} \in \Theta_{-1} : \theta_2 = 1\}$, each of size $M := 2^{n-2} \ge 1$. Compute $D_V(\theta_{-1})$:
- for $\theta_{-1} \in H_0$: $D_V(\theta_{-1}) = (2^n - 0) + (2^n - 0) = 2^{n+1}$;
- for $\theta_{-1} \in H_1$: $D_V(\theta_{-1}) = (0 - (2^n - 1)) + (0 - (2^n - 1)) = -2^{n+1} + 2$.

- **Base YES instance $\mathcal{I}_0$:** Let $p^{(0)}(\theta) := 2^{-n}$ for all $\theta \in \Theta$ (strictly positive, sums to $1$). Take the mechanism $\Gamma$ with $S_1 = \{0, 1\}$, $S_i = \{0\}$ ($i \ge 2$), $g(s_1, 0, \dots, 0) := s_1$, and $P \equiv 0$. For agent $1$ of either type $\theta_1 \in \{0, 1\}$:
  - utility of bidding $s_1 = \theta_1$: $2^{-(n-1)} \cdot (M \cdot 2^n + M \cdot 0) = 2^{-(n-1)} \cdot 2^{2n-2} = 2^{n-1}$;
  - utility of bidding $s_1 = 1 - \theta_1$: $2^{-(n-1)} \cdot (M \cdot 0 + M \cdot (2^n - 1)) = 2^{n-1} - \frac{1}{2}$.
  Thus $s_1 = \theta_1$ is the unique best response (even among mixed strategies), so $\Gamma$ strongly implements $f$. Hence $\mathcal{I}_0$ is **YES**.

- **Perturbed NO instances $\mathcal{I}_{(\theta^*_{-1}, \theta^{**}_{-1})}$ for $(\theta^*_{-1}, \theta^{**}_{-1}) \in H_0 \times H_1$:** For each $b \in \{0, 1\}$, define
  $$p(b, \theta^*_{-1}) := 2^{-(n+1)}, \qquad p(b, \theta^{**}_{-1}) := 3 \cdot 2^{-(n+1)},$$
  and $p(\theta) := 2^{-n}$ for all other $\theta \in \Theta$. Check all axioms:
  - Strictly positive: every entry lies in $\{2^{-(n+1)}, 2^{-n}, 3 \cdot 2^{-(n+1)}\} \subset \mathbb{Q}_{>0}$.
  - Sums to $1$: for each $b \in \{0, 1\}$, $2^{-(n+1)} + 3 \cdot 2^{-(n+1)} = 2 \cdot 2^{-n}$, preserving $\sum_\theta p(\theta) = 1$.
  - Equal beliefs: $p_1(0) = p_1(1) = 1/2 > 0$ and $p(0, \theta_{-1}) = p(1, \theta_{-1})$ for every $\theta_{-1}$, so $q_1(\theta_{-1} \mid 0) = q_1(\theta_{-1} \mid 1) = 2 p(0, \theta_{-1}) =: q(\theta_{-1})$. Specifically, $q(\theta^*_{-1}) = 2^{-n}$, $q(\theta^{**}_{-1}) = 3 \cdot 2^{-n}$, and $q(\theta_{-1}) = 2^{-(n-1)}$ elsewhere.
  - Evaluating the left-hand side of ($\star$):
    $$\begin{aligned}
    \sum_{\theta_{-1} \in \Theta_{-1}} q(\theta_{-1})\, D_V(\theta_{-1})
    &= \sum_{\theta_{-1} \in \Theta_{-1}} 2^{-(n-1)} D_V(\theta_{-1}) + 2^{-n}\bigl(D_V(\theta^{**}_{-1}) - D_V(\theta^*_{-1})\bigr) \\
    &= \Bigl(\frac{1}{2} \cdot 2^{n+1} + \frac{1}{2}(-2^{n+1} + 2)\Bigr) + 2^{-n}\bigl((-2^{n+1} + 2) - 2^{n+1}\bigr) \\
    &= 1 + 2^{-n}(-2^{n+2} + 2) = -3 + 2^{1-n}.
    \end{aligned}$$
    Since $n \ge 2$, $2^{1-n} \le 1/2$, so $-3 + 2^{1-n} \le -5/2 < 0$. By Lemma 1, every $\mathcal{I}_{(\theta^*_{-1}, \theta^{**}_{-1})}$ is **NO**.

- **Query bounds:** Put probability $1/2$ on $\mathcal{I}_0$ and probability $1/(2M^2)$ on each $(\theta^*_{-1}, \theta^{**}_{-1}) \in H_0 \times H_1$. Write the randomized algorithm (with error $\le \varepsilon \in [0, 1/2)$ and worst-case expected query count $\le T$; deterministic algorithms correspond to $\varepsilon = 0$ and a single coin string) as a distribution over deterministic algorithms $R_r$. For each coin string $r$, let $k(r)$ be the number of queries $R_r$ makes on $\mathcal{I}_0$, let $Q_0(r) \subseteq H_0$ and $Q_1(r) \subseteq H_1$ be the $\Theta_{-1}$-projections of those queries, and set $a(r) := |Q_0(r)|$ and $b(r) := |Q_1(r)|$, so $a(r) + b(r) \le k(r)$. Let $e(r) := \Pr_{I \sim \mu}[R_r \text{ errs on } I]$.
  - If $R_r$ errs on $\mathcal{I}_0$, then $e(r) \ge \frac{1}{2} \ge \frac{1}{2} - \frac{k(r)}{2M}$.
  - If $R_r$ succeeds on $\mathcal{I}_0$, then it errs on every pair in $(H_0 \setminus Q_0(r)) \times (H_1 \setminus Q_1(r))$, so
    $$e(r) \ge \frac{1}{2} \cdot \frac{(M - a(r))(M - b(r))}{M^2} = \frac{1}{2} \cdot \frac{M^2 - M(a(r) + b(r)) + a(r)b(r)}{M^2} \ge \frac{1}{2} - \frac{k(r)}{2M}.$$
    (If $a(r) + b(r) \ge M$, the inequality $e(r) \ge 0 \ge \frac{1}{2} - \frac{k(r)}{2M}$ holds immediately.)

  Taking expectations over $r$ gives $\varepsilon \ge \mathbb{E}_r[e(r)] \ge \frac{1}{2} - \frac{\mathbb{E}_r[k(r)]}{2M}$, and hence $T \ge \mathbb{E}_r[k(r)] \ge (1 - 2\varepsilon) M = (1 - 2\varepsilon) 2^{n-2}$. (The same lower bound applies to worst-case queries, and setting $\varepsilon = 0$ yields deterministic query complexity $\ge 2^{n-2}$.) $\square$
