# Proof of Conjecture 1 (Procaccia & Rosenschein, *JAIR* 28 (2007), 157–181)

**Paper:** Ariel D. Procaccia and Jeffrey S. Rosenschein, *Junta Distributions and the Average-Case Complexity of Manipulating Elections*, *Journal of Artificial Intelligence Research* **28** (2007), 157–181, `doi:10.1613/jair.2148` (Conjecture 1, §5, p. 174 / PDF p. 18).

**Outcome:** **YES (Proved)**, under the paper's standing conventions ($m = O(1)$ candidates, Remark 4 dyadic discretization $D_{q(n)}$ of $\mathrm{Unif}([0,1])$, standard fair-coin polynomial-time samplability / $2^{\mathrm{poly}(n)}$-bounded LCM of probability denominators, distributional Symmetry as in §3 p. 163 and Proposition 2 p. 166, and $\mathrm{P} \neq \mathrm{NP}$).

---

## 1. Definitions and Standing Conventions

Let $C = \{p, c_1, \dots, c_m\}$ be the fixed candidate set with constant $m = O(1)$ (§2.1, p. 159: *"throughout this paper the number of candidates is constant, so the complexity results are in terms of the number of voters"*). Since $\mathrm{UVWM}$ is $\mathrm{NP}$-hard for $P$, we have $m \ge 1$ (if $m = 0$, then $p$ is the sole candidate and always wins, making $\mathrm{UVWM}$ trivial). Let $\mathcal{L}(C)$ denote the set of all $(m+1)!$ total orders on $C$, and let $S(C \setminus \{p\})$ be the symmetric group of all $m!$ permutations of $C \setminus \{p\}$, extended to $C$ by fixing $\sigma(p) = p$.

A voting protocol $P$ specifies a deterministic winner-determination function (with adversarial tie-breaking per Remark 1, p. 160) mapping a manipulator ranking $\pi_0 \in \mathcal{L}(C)$, a profile of nonmanipulator rankings $\vec{\pi} = (\pi_1, \dots, \pi_N) \in \mathcal{L}(C)^N$, and a voter weight vector $\vec{w} = (w_0, w_1, \dots, w_N) \in ([0,1] \cap \mathbb{Q})^{N+1}$ to a winner in $C$.

A **threshold-free** $\mathrm{UVWM}$ instance is a tuple $e = (C, \vec{w}, S, p)$, where $S$ encodes a polynomial-time probabilistic sampler inducing a distribution $\nu_e$ over $\mathcal{L}(C)^N$. Its optimal winning probability is
$$r^*(e) := \max_{\pi_0 \in \mathcal{L}(C)} \Pr_{\vec{\pi} \sim \nu_e}\!\left[P(\pi_0, \vec{\pi}; \vec{w}) = p\right] \in [0, 1].$$
An instance of $\mathrm{UVWM}_P$ (Definition 6, p. 161) is a pair $x = \langle e, r \rangle$ with $r \in [0, 1]$; it is a **yes**-instance if and only if $r^*(e) > r$.

By **Definition 7** (pp. 162–163; note that *Refinement* applies only to coalitional manipulation, p. 163), a family $\mu = \{\mu_n\}_{n \in \mathbb{N}}$ of distributions over instances of size $|x| = n$ is a **junta distribution** for $\mathrm{UVWM}_P$ if and only if:
1. **Hardness:** $\mathrm{UVWM}_P$ restricted to $\bigcup_{n \in \mathbb{N}} \{x : |x| = n \wedge \mu_n(x) > 0\}$ is still $\mathrm{NP}$-hard.
2. **Balance:** There exist a constant $c > 1$ and $N_0 \in \mathbb{N}$ such that for all $n \ge N_0$,
   $$\frac{1}{c} \le \Pr_{x \sim \mu_n}[\mathrm{UVWM}_P(x) = \text{"yes"}] \le 1 - \frac{1}{c}.$$
3. **Dichotomy:** For all $n$ and all $x$ with $|x| = n$, either $\mu_n(x) \ge 2^{-\mathrm{poly}(n)}$ or $\mu_n(x) = 0$.
4. **Symmetry:** For every nonmanipulative voter $v$, all $c_1, c_2 \in C \setminus \{p\}$, and all positions $i \in \{1, \dots, m\}$ (our proof establishes this for all $i \in \{1, \dots, m+1\}$), the probability that $v$ ranks $c_1$ in the $i$'th place equals the probability that $v$ ranks $c_2$ in the $i$'th place. We follow the paper's distributional reading (the same reading explicitly stated for $\mathrm{SCWM}$ on p. 163 and used in Proposition 2, p. 166): probabilities are taken jointly over $x = \langle e, r \rangle \sim \mu_n$ and $\vec{\pi} \sim \nu_e$.

Following **Remark 4** (p. 166), a uniform threshold $r \in [0, 1]$ is formalized discretely (so that Dichotomy holds literally) as the uniform distribution over the dyadic grid
$$D_{q(n)} := \left\{ \frac{j}{2^{q(n)}} : j \in \{0, 1, \dots, 2^{q(n)}\} \right\}$$
of size $2^{q(n)} + 1$, encoded as a fixed-width $(q(n)+1)$-bit binary integer $j$.

*(We verify in §4 that the same construction works both under the standard input-length convention $n = |x|$ of Definition 7 and under the voter-count convention $n = |V|$ of §5, p. 174, and note the exact scope for continuous $r \sim \mathrm{Unif}([0,1])$ in §5.)*

---

## 2. Preliminary Lemmas

### Lemma A (Extreme-Probability Witness Instances)
Assume $\mathrm{P} \neq \mathrm{NP}$. Let $P$ be a voting protocol with $m = O(1)$ for which $\mathrm{UVWM}_P$ is $\mathrm{NP}$-hard. Then there exist two fixed valid threshold-free instances $e_0^+$ and $e_0^-$ (using constant-time fair-coin samplers) such that:
1. $r^*(e_0^+) = 1$, and
2. $r^*(e_0^-) \le 1 - 2^{-s} < 1$, where $s := \lceil \log_2((m+1)!) \rceil$ is a constant satisfying $(m+1)! \le 2^s < 2(m+1)!$.

**Proof.**
1. If no valid threshold-free instance $e = (C, \vec{w}, S, p)$ satisfied $r^*(e) > 0$, then every $\mathrm{UVWM}_P$ instance would be a **no**-instance, decidable in $O(1)$ time, contradicting $\mathrm{NP}$-hardness of $\mathrm{UVWM}_P$ under $\mathrm{P} \neq \mathrm{NP}$. Hence there exists a valid instance $e^+ = (C, \vec{w}^+, S^+, p)$ with $r^*(e^+) > 0$. By definition of $r^*$, there exist a ranking $\pi_0^+ \in \mathcal{L}(C)$ and a profile $\vec{\pi}^+ \in \mathrm{supp}(\nu_{e^+})$ such that $P(\pi_0^+, \vec{\pi}^+; \vec{w}^+) = p$. Let $S_0^+$ be the deterministic constant-time sampler that ignores randomness and always outputs $\vec{\pi}^+$ (so $\nu_{e_0^+} = \delta_{\vec{\pi}^+}$). Then $e_0^+ := (C, \vec{w}^+, S_0^+, p)$ is valid and satisfies
   $$r^*(e_0^+) \ge \Pr_{\vec{\pi} \sim \delta_{\vec{\pi}^+}}[P(\pi_0^+, \vec{\pi}; \vec{w}^+) = p] = 1,$$
   hence $r^*(e_0^+) = 1$.

2. If every valid threshold-free instance $e$ satisfied $r^*(e) = 1$, then $\mathrm{UVWM}_P(\langle e, r \rangle) = \text{"yes"} \iff r < 1$, decidable in polynomial time, contradicting $\mathrm{NP}$-hardness of $\mathrm{UVWM}_P$ under $\mathrm{P} \neq \mathrm{NP}$. Hence there exists a valid instance $e^- = (C, \vec{w}^-, S^-, p)$ with $r^*(e^-) < 1$. Enumerate $\mathcal{L}(C) = \{\pi^{(1)}, \dots, \pi^{(K)}\}$, where $K := (m+1)!$. For every $k \in \{1, \dots, K\}$, since $\Pr_{\vec{\pi} \sim \nu_{e^-}}[P(\pi^{(k)}, \vec{\pi}; \vec{w}^-) = p] \le r^*(e^-) < 1$, there exists a profile $\vec{\pi}_k \in \mathrm{supp}(\nu_{e^-})$ such that $P(\pi^{(k)}, \vec{\pi}_k; \vec{w}^-) \neq p$ (the profiles $\vec{\pi}_1, \dots, \vec{\pi}_K$ need not be distinct). Let $s := \lceil \log_2 K \rceil$, so $K \le 2^s < 2K$. Define a constant-time sampler $S_0^-$ that flips $s$ fair coins to draw $u \in \{0, 1, \dots, 2^s - 1\}$ uniformly, outputs $\vec{\pi}_{u+1}$ if $u < K$, and outputs $\vec{\pi}_1$ if $u \ge K$. Since $K$ and the list $(\vec{\pi}_1, \dots, \vec{\pi}_K)$ depend only on $P$ (not on $n$), $S_0^-$ is a fixed constant-time fair-coin sampler. Let $e_0^- := (C, \vec{w}^-, S_0^-, p)$. For every manipulator ranking $\pi^{(k)} \in \mathcal{L}(C)$, the outcome $u = k - 1 \in \{0, \dots, K - 1\}$ occurs with probability $2^{-s}$ and produces $\vec{\pi}_k$ with $P(\pi^{(k)}, \vec{\pi}_k; \vec{w}^-) \neq p$. Therefore
   $$\Pr_{\vec{\pi} \sim \nu_{e_0^-}}[P(\pi^{(k)}, \vec{\pi}; \vec{w}^-) = p] \le 1 - 2^{-s} \quad \forall k \in \{1, \dots, K\},$$
   so $r^*(e_0^-) \le 1 - 2^{-s} < 1$. $\square$

*(Remark: Notice that Lemma A uses no rejection sampling and requires no properties of $P$ such as anonymity, neutrality, or monotonicity.)*

### Lemma B (Candidate-Relabeling Symmetrization)
For any threshold-free instance $e = (C, \vec{w}, S, p)$ and any permutation $\sigma \in S(C \setminus \{p\})$ (with $\sigma(p) = p$), let $\sigma(e) := (C, \vec{w}, \sigma(S), p)$, where $\sigma(S)$ runs $S$ to sample $\vec{\pi} = (\pi_1, \dots, \pi_N)$ and outputs $\sigma(\vec{\pi}) := (\sigma \circ \pi_1, \dots, \sigma \circ \pi_N)$, i.e., $(\sigma \circ \pi_v)(i) = \sigma(\pi_v(i))$ for each voter $v$ and rank position $i \in \{1, \dots, m+1\}$.

Then for every nonmanipulative voter $v \in \{1, \dots, N\}$, every pair of candidates $c_1, c_2 \in C \setminus \{p\}$, and every position $i \in \{1, \dots, m+1\}$,
$$\Pr_{\sigma \sim \mathrm{Unif}(S(C \setminus \{p\})),\ \vec{\pi}' \sim \nu_{\sigma(e)}}\!\left[\pi'_v(i) = c_1\right]
= \frac{1}{m}\Pr_{\vec{\pi} \sim \nu_e}\!\left[\pi_v(i) \neq p\right]
= \Pr_{\sigma \sim \mathrm{Unif}(S(C \setminus \{p\})),\ \vec{\pi}' \sim \nu_{\sigma(e)}}\!\left[\pi'_v(i) = c_2\right].$$

**Proof.** Fix any profile $\vec{\pi} \in \mathcal{L}(C)^N$, any voter $v \in \{1, \dots, N\}$, any position $i \in \{1, \dots, m+1\}$, and any $c \in C \setminus \{p\}$. Let $a := \pi_v(i) \in C$.
- If $a = p$, then $\sigma(a) = \sigma(p) = p \neq c$ for all $\sigma \in S(C \setminus \{p\})$, so $\Pr_\sigma[\sigma(a) = c] = 0$.
- If $a \in C \setminus \{p\}$, then the number of permutations $\sigma \in S(C \setminus \{p\})$ satisfying $\sigma(a) = c$ is exactly $(m-1)!$, so $\Pr_\sigma[\sigma(a) = c] = (m-1)!/m! = 1/m$.

Taking the expectation over $\vec{\pi} \sim \nu_e$ yields
$$\Pr_{\sigma,\vec{\pi}'}\!\left[\pi'_v(i) = c\right] = \frac{1}{m} \Pr_{\vec{\pi} \sim \nu_e}\!\left[\pi_v(i) \neq p\right],$$
which does not depend on $c \in C \setminus \{p\}$. $\square$

### Lemma C (Exact Dyadic Threshold Rounding)
Let $e$ be a threshold-free instance whose optimal winning probability $r^*(e)$ is a rational number with positive integer denominator $B$, and let $r \in [0, 1] \cap \mathbb{Q}$ be a rational number with positive integer denominator $Q$. Let $q \in \mathbb{N}$ satisfy $2^q > B \cdot Q$. Define
$$r_{\mathrm{dyad}} := \begin{cases} 1 & \text{if } r = 1, \\ \dfrac{\lfloor r \cdot 2^q \rfloor + 1}{2^q} & \text{if } r < 1. \end{cases}$$
Then $r_{\mathrm{dyad}} \in D_q$ and
$$r^*(e) > r \iff r^*(e) > r_{\mathrm{dyad}}.$$
Moreover, given $r = a/b$ in binary ($0 \le a \le b$) and $q$ in unary, $r_{\mathrm{dyad}}$ is computable in $\mathrm{poly}(|a|, |b|, q)$ time.

**Proof.** If $r = 1$, then $r_{\mathrm{dyad}} = 1 \in D_q$ and the equivalence is tautological. Assume $r < 1$. Then $0 \le r \cdot 2^q < 2^q$, so $j := \lfloor r \cdot 2^q \rfloor + 1$ is an integer with $1 \le j \le 2^q$, hence $r_{\mathrm{dyad}} = j / 2^q \in D_q$. By definition of floor, $r \cdot 2^q < \lfloor r \cdot 2^q \rfloor + 1 \le r \cdot 2^q + 1$, so
$$r < r_{\mathrm{dyad}} \le r + \frac{1}{2^q}.$$
- $(\Leftarrow)$ If $r^*(e) > r_{\mathrm{dyad}}$, then $r^*(e) > r_{\mathrm{dyad}} > r$.
- $(\Rightarrow)$ If $r^*(e) > r$, write $r^*(e) = u / B$ and $r = a / Q$ with integers $u, a$. Then $u Q - a B$ is a strictly positive integer, so $u Q - a B \ge 1$, giving
  $$r^*(e) - r = \frac{u Q - a B}{B Q} \ge \frac{1}{B Q} > \frac{1}{2^q} \ge r_{\mathrm{dyad}} - r,$$
  hence $r^*(e) > r_{\mathrm{dyad}}$.

Finally, for $r = a/b$ with $0 \le a < b$, $\lfloor r \cdot 2^q \rfloor = \lfloor (a \cdot 2^q) / b \rfloor$ is computed by a single integer division of an $(|a|+q)$-bit integer by a $|b|$-bit integer in polynomial time. $\square$

---

## 3. Main Construction and Proof of Conjecture 1

Let $\mathrm{UVWM}_P$ be $\mathrm{NP}$-hard (with $m = O(1)$ and $\mathrm{P} \neq \mathrm{NP}$). Fix an NP-complete language $L$ (e.g., $\mathrm{3SAT}$) and a polynomial-time reduction $f$ from $L$ to $\mathrm{UVWM}_P$ (either a many-one Karp reduction, or more generally a polynomial-time Turing reduction whose oracle queries have sampler time bounded by a fixed polynomial $t_f(|x|)$). Under the standard probabilistic polynomial-time Turing machine model (fair coin flips; §2.1, p. 161), every query/image instance $x_0 = \langle e_0, r_0 \rangle$ produced by $f$ has a sampler using at most $t_f(|x_0|)$ fair coins, so every winning probability is an integer multiple of $2^{-t_f(|x_0|)}$, giving denominator $B(e_0) \le 2^{t_f(|x_0|)}$ (the exact same bound $B(e_0) \le 2^{t_f(|x_0|)}$ holds for explicit rational lists, independent voter product distributions, or Bayesian networks with binary-encoded probabilities, where the LCM of denominators is bounded by the product of denominators $\le 2^{|e_0|}$ or $2^{\mathrm{poly}(|e_0|)}$). Likewise, the binary-encoded rational threshold $r_0 \in [0, 1] \cap \mathbb{Q}$ has denominator $Q(r_0) \le 2^{|r_0|} \le 2^{|x_0|}$.

Let $D(y) := t_f(y) + y + 1$, a fixed non-decreasing polynomial in $y \in \mathbb{N}$ (assuming w.l.o.g. $t_f$ is non-decreasing with integer coefficients $\ge 0$). Then for every instance $x_0 = \langle e_0, r_0 \rangle$ produced by $f$,
$$B(e_0) \cdot Q(r_0) \le 2^{t_f(|x_0|)} \cdot 2^{|x_0|} = 2^{D(|x_0|) - 1} < 2^{D(|x_0|)}.$$

### Encoding and Size Allocation ($n = |x|$)

Fix a canonical binary encoding of $\mathrm{UVWM}_P$ instances $x = \langle \sigma(\tilde{e}), r \rangle$ of exact length $n$ (for all $n \ge 4$):
- Set $q(n) := \lfloor n/2 \rfloor - 1 \ge 1$ and $n_e(n) := \lceil n/2 \rceil$. Note that $n_e(n) + (q(n) + 1) = \lceil n/2 \rceil + \lfloor n/2 \rfloor = n$ identically for every $n \ge 4$.
- Encode $r = j / 2^{q(n)} \in D_{q(n)}$ as the fixed-width $(q(n) + 1)$-bit binary integer $j \in \{0, 1, \dots, 2^{q(n)}\}$.
- Encode candidate names in fixed width $\lceil \log_2(m+1) \rceil$ bits, and wrap every threshold-free instance sampler $S$ in a fixed-width permutation-wrapper header of constant length $\ell_{\mathrm{wrap}}$ storing the index of $\sigma \in S(C \setminus \{p\})$. Thus if $\tilde{e}$ has encoding length $n_e(n) - \ell_{\mathrm{wrap}}$, then $\sigma(\tilde{e})$ has exact length $n_e(n)$ for every $\sigma \in S(C \setminus \{p\})$, so $|\langle \sigma(\tilde{e}), r \rangle| = n_e(n) + q(n) + 1 = n$.
- Allow harmless dead padding bits in the sampler description (ignored when the sampler executes, leaving $\vec{w}$, $\nu_e$, and the election outcome unchanged), and equip each sampler with an explicit step-count cap $n_e(n)$ (halting with a fixed default profile if exceeded). Let $\mathcal{E}_n$ be the finite set of all valid threshold-free instance encodings $\tilde{e}$ of exact length $n_e(n) - \ell_{\mathrm{wrap}}$ with step-count cap $n_e(n)$.

Let $e_0^+, e_0^-$ and $s = \lceil \log_2((m+1)!) \rceil$ be given by Lemma A. Choose $N_0 \ge 4$ large enough that:
1. $n_e(N_0) - \ell_{\mathrm{wrap}} \ge \max(|e_0^+|, |e_0^-|)$, so both $e_0^+$ and $e_0^-$ can be padded to elements $\tilde{e}_n^+, \tilde{e}_n^- \in \mathcal{E}_n$ for every $n \ge N_0$ (with their constant running time below $n_e(N_0)$);
2. $q(N_0) \ge s$ (equivalently $N_0 \ge 2s + 2$).

### Definition of $\mu_P = \{\mu_n\}_{n \in \mathbb{N}}$

- For $n < N_0$, if $n \ge 4$ and $\mathcal{E}_n \neq \emptyset$, let $\mu_n := \mu_n^{\mathrm{all}}$ (defined immediately below, drawing $\tilde{e} \sim \mathrm{Unif}(\mathcal{E}_n)$, $\sigma \sim \mathrm{Unif}(S(C \setminus \{p\}))$, and $r \sim \mathrm{Unif}(D_{q(n)})$ independently and outputting $\langle \sigma(\tilde{e}), r \rangle$); otherwise no valid length-$n$ instance fits in the canonical encoding and $\mu_n$ is vacuous.
- For $n \ge N_0$, define three distributions $\mu_n^+, \mu_n^-, \mu_n^{\mathrm{all}}$ over length-$n$ instances of $\mathrm{UVWM}_P$:
  - **$\mu_n^+$:** Draw $\sigma \sim \mathrm{Unif}(S(C \setminus \{p\}))$ and independently draw $r \sim \mathrm{Unif}(D_{q(n)})$; output $\langle \sigma(\tilde{e}_n^+), r \rangle$.
  - **$\mu_n^-$:** Draw $\sigma \sim \mathrm{Unif}(S(C \setminus \{p\}))$ and independently draw $r \sim \mathrm{Unif}(D_{q(n)})$; output $\langle \sigma(\tilde{e}_n^-), r \rangle$.
  - **$\mu_n^{\mathrm{all}}$:** Draw $\tilde{e} \sim \mathrm{Unif}(\mathcal{E}_n)$, independently draw $\sigma \sim \mathrm{Unif}(S(C \setminus \{p\}))$, and independently draw $r \sim \mathrm{Unif}(D_{q(n)})$; output $\langle \sigma(\tilde{e}), r \rangle$. (Note $\mathcal{E}_n \neq \emptyset$ since $\tilde{e}_n^+ \in \mathcal{E}_n$.)
- Set
  $$\mu_n := \frac{1}{3}\,\mu_n^+ + \frac{1}{3}\,\mu_n^- + \frac{1}{3}\,\mu_n^{\mathrm{all}}.$$

(If an instance $\langle \sigma(\tilde{e}), r \rangle$ lies in the support of more than one component, its probability under $\mu_n$ is the sum of the component weights.)

By construction, in every component $r$ is drawn independently and uniformly from $D_{q(n)}$, so the marginal distribution of $r$ under $\mu_n$ is uniform on $D_{q(n)}$ (discretized $\mathrm{Unif}([0,1])$ per Remark 4).

### Verification of All Four Properties of Definition 7

#### 1. Hardness
Let $x_0 = \langle e_0, r_0 \rangle$ be any instance produced by the reduction $f$ (either the output of a Karp reduction or an oracle query of a Cook reduction). Let $n$ be an integer such that
$$n \ge N_0, \qquad q(n) = \lfloor n/2 \rfloor - 1 \ge D(|x_0|), \qquad \text{and} \qquad n_e(n) - \ell_{\mathrm{wrap}} = \lceil n/2 \rceil - \ell_{\mathrm{wrap}} \ge |e_0|.$$
Explicitly, taking $n := \max\!\big(N_0,\ 2 D(|x_0|) + 2,\ 2(|e_0| + \ell_{\mathrm{wrap}})\big)$ satisfies all three inequalities, and $n = \mathrm{poly}(|x_0|)$ since $D$ is a fixed polynomial.

Check sampler step count: $n_e(n) = \lceil n/2 \rceil \ge \lfloor n/2 \rfloor = q(n) + 1 \ge D(|x_0|) + 1 > t_f(|x_0|)$, so the sampler of $e_0$ completes within the step-count cap $n_e(n)$. Pad $e_0$ with dead bits to exact length $n_e(n) - \ell_{\mathrm{wrap}}$ to obtain $\tilde{e}_0 \in \mathcal{E}_n$, with $\nu_{\tilde{e}_0} = \nu_{e_0}$ and $r^*(\tilde{e}_0) = r^*(e_0)$.

Compute $r_{\mathrm{dyad}} \in D_{q(n)}$ from $r_0$ and $q(n)$ as in Lemma C. Since $2^{q(n)} \ge 2^{D(|x_0|)} > B(e_0) \cdot Q(r_0)$, Lemma C guarantees that
$$\mathrm{UVWM}_P(\langle \mathrm{id}(\tilde{e}_0), r_{\mathrm{dyad}} \rangle) = \mathrm{UVWM}_P(\langle e_0, r_0 \rangle).$$
Moreover, since $\tilde{e}_0 \in \mathcal{E}_n$, $\mathrm{id} \in S(C \setminus \{p\})$, and $r_{\mathrm{dyad}} \in D_{q(n)}$, the instance $x := \langle \mathrm{id}(\tilde{e}_0), r_{\mathrm{dyad}} \rangle$ has length $|x| = n$ and satisfies
$$\mu_n(x) \ge \frac{1}{3}\,\mu_n^{\mathrm{all}}(x) \ge \frac{1}{3 \cdot |\mathcal{E}_n| \cdot m! \cdot (2^{q(n)} + 1)} > 0.$$
Hence $x$ belongs to the restriction $\mathrm{UVWM}_P\big|_{\mathrm{supp}(\mu)}$. Because the transformation $x_0 \mapsto x$ runs in time $\mathrm{poly}(|x_0|)$ (since $n = \mathrm{poly}(|x_0|)$ and $q(n) \le n$), composing it with $f$ yields a polynomial-time reduction (Karp if $f$ is Karp; Turing if $f$ is Turing) from the $\mathrm{NP}$-complete language $L$ to $\mathrm{UVWM}_P\big|_{\mathrm{supp}(\mu)}$. Thus $\mathrm{UVWM}_P\big|_{\mathrm{supp}(\mu)}$ is $\mathrm{NP}$-hard. $\square$

#### 2. Balance
Let $n \ge N_0$.
- **Lower bound on yes-probability:** Consider the $\mu_n^+$ component (weight $1/3$) and the event $\sigma = \mathrm{id}$ (probability $1/m!$) and $r < 1$. By Lemma A(1), $r^*(\tilde{e}_n^+) = r^*(e_0^+) = 1$, so whenever $r < 1$ we have $r^*(\tilde{e}_n^+) > r$, i.e., $\langle \mathrm{id}(\tilde{e}_n^+), r \rangle$ is a **yes**-instance. Since $|D_{q(n)}| = 2^{q(n)} + 1$ and $2^{q(n)}$ elements of $D_{q(n)}$ satisfy $r < 1$,
  $$\Pr_{x \sim \mu_n}[\mathrm{UVWM}_P(x) = \text{"yes"}] \ge \frac{1}{3} \cdot \frac{1}{m!} \cdot \frac{2^{q(n)}}{2^{q(n)} + 1} \ge \frac{1}{3 \cdot m!} \cdot \frac{1}{2} = \frac{1}{6 \cdot m!}.$$
- **Lower bound on no-probability:** Consider the $\mu_n^-$ component (weight $1/3$) and the event $\sigma = \mathrm{id}$ (probability $1/m!$) and $r \ge 1 - 2^{-s}$. By Lemma A(2), $r^*(\tilde{e}_n^-) = r^*(e_0^-) \le 1 - 2^{-s}$, so whenever $r \ge 1 - 2^{-s}$ we have $r^*(\tilde{e}_n^-) \le r$, i.e., $\langle \mathrm{id}(\tilde{e}_n^-), r \rangle$ is a **no**-instance. Since $q(n) \ge s$, the grid points $j/2^{q(n)} \in D_{q(n)}$ with $r \ge 1 - 2^{-s}$ are precisely $j \in \{2^{q(n)} - 2^{q(n)-s}, \dots, 2^{q(n)}\}$, of which there are $2^{q(n)-s} + 1$. Since $s \ge 1$, we have $2^s(2^{q(n)-s} + 1) = 2^{q(n)} + 2^s \ge 2^{q(n)} + 1$, so
  $$\Pr_{r \sim \mathrm{Unif}(D_{q(n)})}\!\left[r \ge 1 - 2^{-s}\right] = \frac{2^{q(n)-s} + 1}{2^{q(n)} + 1} \ge \frac{1}{2^s} > \frac{1}{2(m+1)!},$$
  using $2^s < 2(m+1)!$ from Lemma A. Therefore
  $$\Pr_{x \sim \mu_n}[\mathrm{UVWM}_P(x) = \text{"no"}] \ge \frac{1}{3} \cdot \frac{1}{m!} \cdot \frac{1}{2^s} \ge \frac{1}{6 \cdot m! \cdot (m+1)!}.$$

Setting the constant $c := 6 \cdot m! \cdot (m+1)! > 1$ (independent of $n$ since $m = O(1)$), we have $1/c \le 1/(6 \cdot m!)$ and hence
$$\frac{1}{c} \le \Pr_{x \sim \mu_n}[\mathrm{UVWM}_P(x) = \text{"yes"}] \le 1 - \frac{1}{c} \qquad \text{for all } n \ge N_0.$$
*(Remark: If $P$ is neutral with respect to $C \setminus \{p\}$, the $1/m!$ factor disappears because $r^*(\sigma(e)) = r^*(e)$ for all $\sigma$.)* $\square$

#### 3. Dichotomy
For $n < N_0$ (whenever $n \ge 4$ and $\mathcal{E}_n \neq \emptyset$), $\mu_n = \mu_n^{\mathrm{all}}$ satisfies $|\mathcal{E}_n| \le 2^{n_e(n)}$ and $|D_{q(n)}| \le 2^{q(n)+1}$, so every $x \in \mathrm{supp}(\mu_n)$ satisfies $\mu_n(x) \ge (m! \cdot 2^n)^{-1} \ge 2^{-(n + \lceil \log_2(3 \cdot m!) \rceil)}$.

For $n \ge N_0$ and every $x = \langle \sigma(\tilde{e}), r \rangle$ with $\mu_n(x) > 0$, at least one of $\mu_n^+(x), \mu_n^-(x), \mu_n^{\mathrm{all}}(x)$ is positive.
- If $\mu_n^+(x) > 0$ or $\mu_n^-(x) > 0$, then $\mu_n(x) \ge \frac{1}{3 \cdot m! \cdot (2^{q(n)} + 1)}$.
- If $\mu_n^{\mathrm{all}}(x) > 0$, then $\mu_n(x) \ge \frac{1}{3 \cdot |\mathcal{E}_n| \cdot m! \cdot (2^{q(n)} + 1)}$.

Since $|\mathcal{E}_n| \le 2^{n_e(n) - \ell_{\mathrm{wrap}}} \le 2^{n_e(n)}$ (binary strings of length $n_e(n) - \ell_{\mathrm{wrap}}$) and $2^{q(n)} + 1 \le 2^{q(n) + 1}$, and $n_e(n) + q(n) + 1 = n$, every $x \in \mathrm{supp}(\mu_n)$ satisfies
$$\mu_n(x) \ge \frac{1}{3 \cdot m! \cdot 2^{n_e(n)} \cdot 2^{q(n)+1}} = \frac{1}{3 \cdot m! \cdot 2^n} \ge 2^{-\left(n + \lceil \log_2(3 \cdot m!) \rceil\right)} = 2^{-\mathrm{poly}(n)}.$$
Thus Dichotomy holds for all $n \in \mathbb{N}$. $\square$

#### 4. Symmetry
Fix any $n \in \mathbb{N}$ (for $n < N_0$ with $n < 4$ or $\mathcal{E}_n = \emptyset$, $\mu_n$ is vacuous). Fix any nonmanipulative voter index $v$, any two candidates $c_1, c_2 \in C \setminus \{p\}$, and any rank position $i \in \{1, \dots, m+1\}$ (which includes $\{1, \dots, m\}$).

Each component $\mu_n^+, \mu_n^-, \mu_n^{\mathrm{all}}$ (and $\mu_n = \mu_n^{\mathrm{all}}$ when $4 \le n < N_0$ with $\mathcal{E}_n \neq \emptyset$) draws a base instance $\tilde{e}$ independently of $\sigma \sim \mathrm{Unif}(S(C \setminus \{p\}))$ and $r \sim \mathrm{Unif}(D_{q(n)})$, and outputs $\langle \sigma(\tilde{e}), r \rangle$. By Lemma B, conditioned on any fixed base instance $\tilde{e}$ containing voter $v$ (and even conditioned on any fixed $r \in D_{q(n)}$ and any fixed voter count $|V|$),
$$\Pr_{\sigma,\ \vec{\pi}' \sim \nu_{\sigma(\tilde{e})}}\!\left[\pi'_v(i) = c_1\right]
= \frac{1}{m}\Pr_{\vec{\pi} \sim \nu_{\tilde{e}}}\!\left[\pi_v(i) \neq p\right]
= \Pr_{\sigma,\ \vec{\pi}' \sim \nu_{\sigma(\tilde{e})}}\!\left[\pi'_v(i) = c_2\right].$$
By the law of total probability, averaging over $\tilde{e}$ in each component and (for $n \ge N_0$) taking the convex combination $\mu_n = \frac{1}{3}\mu_n^+ + \frac{1}{3}\mu_n^- + \frac{1}{3}\mu_n^{\mathrm{all}}$ yields exact equality for $\mu_n$ (both unconditionally over all instances containing $v$ and conditioned on the event that voter $v$ is present in $e$). $\square$

---

## 4. Compatibility with Alternative Conventions

1. **Voter-count parameter $n = |V|$ (§5, p. 174):** Under the paper's multiset convention for weighted votes (§2.1, p. 160: *"a voter with weight $k \in \mathbb{N}$ is naturally regarded as $k$ voters who vote unanimously"*), adding weight-$0$ dummy nonmanipulators (each outputting a fixed default ranking) does not alter $P$'s winner or use any coin flips. Suppose padding an instance from $v$ to $n \ge v$ voters adds at most $c_1(n - v)$ bits of encoding length (e.g., $O(n - v)$ in sequential-list format; $c_1$ can be taken constant with an extra $n$ factor if binary IDs add $O(\log n)$ bits per voter) and at most $c_2(n - v)$ sampler steps to emit the fixed rankings of the dummy voters. Set $N_0 := \max(|V(e_0^+)|, |V(e_0^-)|, s)$, let $p_0(n) := \max(|e_0^+|, |e_0^-|) + (c_1 + 1) n^2$ (so $p_0(n) \ge |e_0| + c_1(n - v)$ whenever $|e_0| \le n$ and $p_0(N_0) \ge \max(|e_0^+|, |e_0^-|) + c_1 N_0$), and set the sampler step-count cap to $s_0(n) := t_f(n) + c_2 n^2 + c_0$ (where $c_0$ bounds the constant running times of $e_0^+$ and $e_0^-$). For any reduction instance $x_0 = \langle e_0, r_0 \rangle$ with $|V(e_0)| = v$ and $|x_0| = \ell$, pad with $n - v$ weight-$0$ dummy voters to $n := \max(N_0, v, \ell)$ so $|e_0| \le \ell \le n$ and $t_f(\ell) \le t_f(n)$. Set $q(n) := D(n) = t_f(n) + n + 1$, let $\mathcal{E}_n$ be the finite set of all valid threshold-free instances with exactly $n$ voters, encoding length $\le p_0(n)$, and step-count cap $s_0(n)$, and pad $e_0^+, e_0^-$ with weight-$0$ dummy voters to $n$ voters (for all $n \ge N_0$; for $n < N_0$ use $\mu_n^{\mathrm{all}}$ if $\mathcal{E}_n \neq \emptyset$). Then $|\mathcal{E}_n| \le 2^{p_0(n) + 1}$, $|D_{q(n)}| = 2^{D(n)} + 1$, and all four properties hold verbatim: Hardness (since $2^{q(n)} \ge 2^{D(|x_0|)} > B(e_0) Q(r_0)$, and both $|e_0| + c_1(n - v) \le p_0(n)$ and $t_f(|x_0|) + c_2(n - v) \le s_0(n)$), Balance (with the same constant $c = 6 \cdot m! \cdot (m+1)!$), Dichotomy ($\mu_n(x) \ge (3 \cdot m! \cdot 2^{p_0(n)+1} \cdot 2^{D(n)+1})^{-1} = 2^{-\mathrm{poly}(n)}$), and Symmetry (by Lemma B, with every instance in $\mathrm{supp}(\mu_n)$ having the exact same voter set of size $n$).
2. **Compatibility with Lemma 9 / Theorem 2 (pp. 174–175):** Under the discretized grid $D_{q(n)}$, for any fixed $r' \in [0, 1]$, the number of integers $j \in \{0, \dots, 2^{q(n)}\}$ satisfying $|j / 2^{q(n)} - r'| \le 1/n$ is at most $\lfloor 2 \cdot 2^{q(n)} / n \rfloor + 1$, so for $2^{q(n)} \ge n$ (which holds for all $n \ge 10$ with $q(n) = \lfloor n/2 \rfloor - 1$),
   $$\Pr_{r \sim \mathrm{Unif}(D_{q(n)})}\!\left[|r - r'| \le \frac{1}{n}\right] \le \frac{2 \cdot 2^{q(n)} / n + 1}{2^{q(n)} + 1} \le \frac{2}{n} + \frac{1}{2^{q(n)} + 1} \le \frac{3}{n}.$$
   Hence Lemma 9 and Theorem 2 remain valid verbatim with $O(1/n)$ replacing $2/n$.
3. **Literally continuous $r \sim \mathrm{Unif}([0, 1])$:** If $r$ is drawn continuously uniformly from $[0, 1]$ instead of $D_{q(n)}$, then Hardness (via the same embedding $\langle \mathrm{id}(\tilde{e}_0), r_{\mathrm{dyad}} \rangle$, since $r_{\mathrm{dyad}} \in [0, 1]$ lies in the support of $\mathrm{Unif}([0, 1])$), Balance ($\Pr[r < 1] = 1$ and $\Pr[r \ge 1 - 2^{-s}] = 2^{-s}$), and Symmetry (Lemma B) all hold identically, and the discrete component $\tilde{e}$ satisfies $\mu_n^{\mathrm{inst}}(\sigma(\tilde{e})) \ge 2^{-\mathrm{poly}(n)}$ while the continuous density of $r$ on $[0, 1]$ is identically $1$. (Literal point-mass Dichotomy $\mu_n(x) \ge 2^{-\mathrm{poly}(n)}$ is impossible for any continuous distribution, which is why Remark 4 discretizes to $D_{q(n)}$.)

---

## 5. Exact Scope, Hypotheses, and Remarks

This proof establishes **Conjecture 1** under the paper's stated framework:
- **Constant candidates ($m = O(1)$):** Explicitly assumed throughout the paper (§2.1, p. 159). *(Remark: if $m$ were allowed to grow unboundedly and $P$ were non-neutral, Conjecture 1 would actually be false: e.g., let $P$ require $v_1$ to rank $c_1$ in position $1$ in order for $p$ to win. Then marginal Symmetry alone forces $\Pr[v_1(1) = c_1] \le 1/m \to 0$, violating Balance.)*
- **Non-triviality ($\mathrm{P} \neq \mathrm{NP}$):** Required for Lemma A (if $\mathrm{P} = \mathrm{NP}$, the constant-$p$ protocol makes $\mathrm{UVWM}$ trivially "$r < 1$", which would be $\mathrm{NP}$-hard yet allow no balanced distribution with uniform $r$).
- **Distributional Symmetry (Reading A):** Matching §3 p. 163 and Proposition 2 p. 166. We do **not** claim *pointwise* Symmetry (Reading B: requiring every individual distribution $\nu_e$ in $\mathrm{supp}(\mu_n)$ to satisfy $\Pr_{\vec{\pi} \sim \nu_e}[\pi_v(i) = c_1] = \Pr_{\vec{\pi} \sim \nu_e}[\pi_v(i) = c_2]$).
- **Sampler model:** Standard probabilistic polynomial-time Turing machines using fair coin flips (or any rational distribution encoding whose event probabilities have LCM of denominators bounded by $2^{\mathrm{poly}(n)}$).
- **Non-pathological padding:** For $n = |x|$, harmless dead padding bits in the sampler description do not affect $P$; for $n = |V|$, weight-$0$ dummy voters have no effect per §2.1, p. 160.
- **No claim beyond the paper's definition:** As Procaccia & Rosenschein themselves remark in §7.2 (p. 179), *"There is still room for debate as to the exact definition of a junta distribution. It may also be the case that there are 'unconvincing' distributions that satisfy all of the (current) conditions of a junta distribution."* Indeed, our proof confirms Conjecture 1 *as formally defined* by constructing a generic mixture-and-symmetrization distribution $\mu_P$ that places constant mass on hard-instance neighborhoods without exploiting the combinatorial structure of $P$.
