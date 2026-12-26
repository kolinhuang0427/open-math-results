# Completeness of Bounded Halting for All p-Samplable Distributions under Generator Reducibility

**Target problem:** Christoph Karg, Johannes Köbler, and Rainer Schuler, *"The Complexity of Generating Test Instances"*, *Chicago Journal of Theoretical Computer Science* **1999**, Article 4, Section 5-7, p. 26 (PDF p. 28):

> "On the other hand, it remains open whether Theorem 6 can be extended to p-samplable $\mu$."

**Answer:** **Yes — unconditionally**, and in fact without Theorem 6's lower-bound hypothesis $\mu(x) \ge 2^{-p(|x|)}$ for exact $p$-samplable distributions (Theorem 1). The same construction extends immediately to conditional-expected-time exact samplers (Corollary 1, which also covers non-dyadic distributions such as $\mu_{\mathrm{st}}$), and—under Theorem 6's lower bound $\mu(x) \ge 2^{-p(|x|)}$—to approximate samplers $S(1^k)$ with additive error $2^{-k}$ (Theorem 2).

---

## 1. Preliminaries and Exact Conventions

We follow Karg, Köbler, and Schuler (1999) verbatim:

1. **Alphabet and pairing (§2-2, p. 4).** $\Sigma = \{0, 1\}$, empty string $\lambda$. The pairing function $\langle x, y \rangle = d(x)01y$, where $d(x_1 \cdots x_n) = x_1x_1 \cdots x_nx_n$, is a polynomial-time computable and invertible bijection $\Sigma^* \times \Sigma^* \to \Sigma^*$ with
   $$|\langle x, y \rangle| = 2|x| + |y| + 2.$$
   We fix the triple encoding $\langle M, x, 1^k \rangle := \langle M, \langle x, 1^k \rangle \rangle$, so $|\langle M, x, 1^k \rangle| = 2|M| + 2|x| + k + 4$. (Using the left-associated variant $\langle\langle M, x \rangle, 1^k \rangle$ yields $|\langle M, x, 1^k \rangle| = 4|M| + 2|x| + k + 6$, and the proof below is unchanged up to that additive constant.)
2. **Polynomial equivalence (§2-4, p. 5).** For $\mu, \nu : \Sigma^* \to [0, 1]$, we write $\mu \preceq \nu$ if there exists a polynomial $p$ such that $\mu(x) \le p(|x|) \cdot \nu(x)$ for all $x \in \Sigma^*$, and $\mu \equiv \nu$ if $\mu \preceq \nu$ and $\nu \preceq \mu$.
3. **$p$-samplable distributions (§2-5, p. 5).** A distribution $\mu$ on $\Sigma^*$ is *samplable* if there exists a binary-branching probabilistic Turing machine (PTM) $S$ that on input $\lambda$ outputs $x$ with probability $\mu(x)$. If, in addition, $S$ is polynomial-time bounded in the length of its output—i.e., there exists a polynomial $t_S$ such that every halting execution of $S(\lambda)$ outputting $x \in \Sigma^*$ terminates in at most $t_S(|x|)$ steps—then $\mu$ is *p-samplable*.
   - We also consider the strictly weaker *conditional-expected-time* requirement: for every $x \in \Sigma^*$ with $\mu(x) > 0$, $\mathbb{E}[T_S \mid S(\lambda) = x] \le t_S(|x|)$, where $T_S$ is the step count of $S(\lambda)$. (This includes exact samplers for non-dyadic distributions such as $\mu_{\mathrm{st}}$, which cannot be generated exactly by finite-depth coin trees.)
4. **NP search problems (§2-6, p. 5).** An NP search problem is a polynomial-time decidable binary witness relation $R \subseteq \Sigma^* \times \Sigma^*$ with a polynomial $q_R$ such that $R(x, w) \implies |w| = q_R(|x|)$. By convention, $\lambda$ is never a solution (so if $q_R(|x|) = 0$, then $x \notin D_R$). The domain is $D_R = \{x \in \Sigma^* \mid \exists w : R(x, w)\}$.
5. **Generator reducibility (Definition 4 & §5-2, p. 19).** $(R, \mu)$ is *generator reducible* to $(S, \nu)$ if there exist $f, g \in \mathrm{FP}$ and polynomials $p, q$ such that:
   1. For all $y, r$, if $f(y, r) \ne \bot$, then $f(y, r) \in D_R \iff y \in D_S$.
   2. For all $y, v, r$, if $f(y, r) \ne \bot$ and $S(y, v)$, then $R(f(y, r), g(y, v, r))$.
   3. (*Honesty*) For all $y, r$, if $f(y, r) \ne \bot$, then $p(|f(y, r)|) \ge |y|$.
   4. $\mu \equiv \varphi$, where $\varphi(x) = \sum_{y, r : |r| = q(|y|),\, f(y, r) = x} \nu(y)\, 2^{-|r|}$.
   Moreover, we maintain the §5-2 conventions $f(y, rr') = f(y, r)$ and $g(y, \lambda, r) = \lambda$.
6. **Bounded Halting $(K, \mu_K)$ (§5-5, pp. 24–25).** Instances are triples $\langle M, u, 1^k \rangle$ where $M$ is a binary-encoded nondeterministic Turing machine (NTM), $u \in \Sigma^+$, and $k \ge 1$ is a positive integer in unary. Under the standard distribution,
   $$\mu_K(M, u, 1^k) = \frac{1}{|M|(|M|+1)2^{|M|} \cdot |u|(|u|+1)2^{|u|} \cdot k(k+1)}.$$
   The witness relation $R_K(\langle M, u, 1^k \rangle, v)$ holds iff $v$ describes an accepting computation of $M$ on input $u$ of length $\le k$ (optionally padded to fixed witness length $q_{R_K}(|\langle M, u, 1^k \rangle|)$ per §2-6).

*Why Theorem 6's proof stalled vs. why our proof works.* The proof of Theorem 6 (p. 25) quotes [Lev86, Gur91, WB95] to obtain a **one-to-one, polynomial-time invertible** reduction $h : D_R \to K$ and sets $f = h^{-1}$. Constructing such an invertible $h$ uses $p$-computability of $\mu$ (and $\mu(x) \ge 2^{-p(|x|)}$). However, Definition 4 does not require $f$ to be injective or invertible: $f$ maps *from* $K$ *to* $R$, so it may be **many-to-one** and simply run the sampler $S$ **forward** on the coin string $u = z$!

---

## 2. Sampler Normalization Lemma

**Lemma 1 (Normalized Coin-Stream Sampler).** Let $S$ be a binary-branching PTM that on input $\lambda$ halts outputting $x \in \Sigma^*$ with probability $\mu(x)$, with step count $T_S$. There exists a binary-branching PTM $S'$ such that:
1. On every execution, $S'$ starts with one dummy step reading a fair coin bit and discarding it; thereafter, in each non-halting step of $S$, $S'$ reads exactly one fair coin bit (using it if the state of $S$ is probabilistic, discarding it if the state of $S$ is deterministic) and performs the corresponding transition of $S$, halting immediately upon entering a halting state of $S$.
2. Every halting execution of $S$ taking $m \ge 0$ transitions corresponds bijectively (up to the single discarded initial coin bit, i.e., $1$-to-$2$ on $m=0$ and preserving step probabilities) to halting executions of $S'$ taking exactly $\tau = m + 1 \ge 1$ steps and consuming a coin string $z \in \{0, 1\}^\tau$. In particular, for any fixed $x \in \Sigma^*$, define
   $$Z_x := \{z \in \Sigma^+ \mid S' \text{ on coin string } z \text{ halts at step exactly } |z| \text{ with output } x\}.$$
   Then the family $\{Z_x\}_{x \in \Sigma^*}$ is pairwise disjoint, $Z := \bigcup_{x \in \Sigma^*} Z_x$ is prefix-free, and for every $x \in \Sigma^*$,
   $$\sum_{z \in Z_x} 2^{-|z|} = \mu(x).$$
3. If every halting execution of $S$ outputting $x$ has $T_S \le t_S(|x|)$, then every $z \in Z_x$ satisfies $1 \le |z| \le t_S(|x|) + 1$. If $\mu(x) > 0$ and $\mathbb{E}[T_S \mid S(\lambda) = x] \le t_S(|x|)$, then $\mathbb{E}[|Z| \mid S'(\lambda) = x] \le t_S(|x|) + 1$.
4. There is a constant $c_0 \ge 1$ (with $c_0 = 1$ for standard Turing machines writing at most one symbol per transition) such that every $z \in Z_x$ satisfies $|x| \le c_0 |z|$.

*Proof.* Property (1) is a direct syntactic modification of $S$'s transition table. Fix any coin tape $\omega \in \{0, 1\}^{\mathbb{N}}$. Because $S'$ reads exactly one coin bit at every transition prior to halting and terminates immediately upon entering a halting state, $S'$ halts on $\omega$ at step $\tau \ge 1$ iff it consumes precisely the prefix $z = \omega_1 \cdots \omega_\tau \in \{0, 1\}^\tau$; no strict extension or proper prefix of $z$ can halt. Thus $Z$ is prefix-free, and because each halting execution determines a unique output $x \in \Sigma^*$, the sets $Z_x$ are pairwise disjoint. Each $z \in Z_x$ defines a cylinder set of measure $2^{-|z|}$, and summing over the disjoint cylinders corresponding to each halting path of $S$ (each step of $S'$ using a discarded bit splits its probability evenly across $b \in \{0, 1\}$, leaving total cylinder measure unchanged) gives
$$\sum_{z \in Z_x} 2^{-|z|} = \Pr[S'(\lambda) \text{ halts outputting } x] = \Pr[S(\lambda) \text{ halts outputting } x] = \mu(x).$$
In particular, if $\mu(x) = 0$, then $Z_x = \emptyset$. Non-terminating branches of $S$ never enter $Z$. Property (3) follows immediately from $T_{S'} = T_S + 1$ on every execution (if $m = 0$, $S'$ takes the single dummy step so $\tau = 1 = 0 + 1$, and the two choices $z \in \{0, 1\}$ sum to $2^{-1} + 2^{-1} = 1$). Property (4) follows because $S'$ executes $|z|$ transitions and writes at most $c_0$ output symbols per transition. $\square$

*(Remark: if $S$ uses $k$-way unbiased branching for a fixed $k$, each branching step is simulated with standard binary coin flips, adding at most a constant factor to the expected time per transition; for $k$ not a power of $2$, only the expected-time bound applies.)*

---

## 3. Main Theorem

**Theorem 1.** Let $(R, \mu)$ be any distributional NP search problem where $\mu$ is $p$-samplable (in the worst-case output-length sense of §2-5, or more generally under the conditional-expected-time bound $\mathbb{E}[T_S \mid S(\lambda) = x] \le t_S(|x|)$ for all $x$ with $\mu(x) > 0$). Then $(R, \mu)$ is generator reducible to $(R_K, \mu_K)$.

*Note:* No lower bound of the form $\mu(x) \ge 2^{-p(|x|)}$ is required; in particular, strings with $\mu(x) = 0$ and strings with arbitrarily small positive probability (for conditional-expected-time samplers, even $\mu(x) = 2^{-2^{|x|}}$; for worst-case fair binary samplers, any $\mu(x) \ge 2^{-t_S(|x|)}$) are both handled unconditionally.

*Proof.* Let $S$ be the PTM witnessing that $\mu$ is $p$-samplable with polynomial time bound $t_S$, and let $S'$ be the normalized PTM from Lemma 1 with output-rate constant $c_0 \ge 1$. Choose a monotone non-decreasing polynomial $\hat{t}_S(n)$ with positive integer coefficients such that
$$\hat{t}_S(n) \ge t_S(n) + 1 \quad \text{for all } n \ge 0$$
(so in particular $\hat{t}_S(n) \ge 1$ for all $n \ge 0$). Define the cutoff polynomial
$$B(n) := \begin{cases} \hat{t}_S(n) & \text{(worst-case time bound)}, \\ 2\,\hat{t}_S(n) & \text{(conditional-expected-time bound)}. \end{cases}$$
Notice that in the conditional-expected-time setting, $B(n) = 2\hat{t}_S(n)$ also subsumes the worst-case setting (at the cost of a single factor of $2$ in the domination constant).

### Step 1: The fixed NTM $M_R$ and its time bound $t_K$

Define a single nondeterministic Turing machine $M_R$ (depending only on $R$ and $S'$) which, on input $z \in \Sigma^*$:
1. If $z = \lambda$, reject.
2. Otherwise, let $\tau = |z| \ge 1$. Deterministically simulate $S'$ for exactly $\tau$ steps using the bits $z_1, \dots, z_\tau$ of $z$ as its coin stream (one bit per step).
3. If $S'$ does not halt at step **exactly** $\tau$ (either halting earlier or not yet halted after step $\tau$), reject. Otherwise, let $x \in \Sigma^*$ be the output written by $S'$.
4. Compute $m = q_R(|x|)$. If $m = 0$, reject (since $\lambda$ is never a solution by §2-6). Otherwise, nondeterministically guess a string $w \in \{0, 1\}^m$, writing $w$ onto a designated witness tape.
5. Deterministically decide the polynomial-time predicate $R(x, w)$; accept if and only if $R(x, w)$ holds.

By Lemma 1(4), any $x$ produced in step 3 has $|x| \le c_0 \tau$. Hence step 2 runs in time polynomial in $\tau$, step 4 writes $q_R(|x|) \le q_R(c_0 \tau)$ bits in time polynomial in $\tau$, and step 5 runs in time polynomial in $|x| + q_R(|x|) = \mathrm{poly}(\tau)$. Moreover, the total encoding length of any accepting computation history (sequence of configurations) of $M_R$ on $z$ is polynomial in its step count, hence polynomial in $\tau$. Therefore, we can fix a monotone non-decreasing polynomial $t_K(\tau)$ with positive integer coefficients (so $t_K(\tau) \ge 1$ for all $\tau \ge 1$) that strictly dominates both the running time and the computation-history description length of $M_R(z)$ on every input $z \in \Sigma^+$ and every nondeterministic path.

Let $M_R \in \Sigma^+$ be a fixed valid binary encoding of this NTM under the encoding of $K$, and define the positive integer constant
$$C_R := |M_R|(|M_R| + 1) 2^{|M_R|} \ge 2.$$

For each $z \in \Sigma^+$, write
$$h(z) := \langle M_R, \langle z, 1^{t_K(|z|)} \rangle \rangle.$$
Since pairing is bijective, $h : \Sigma^+ \to \Sigma^*$ is **injective**, and $|h(z)| = 2|M_R| + 2|z| + t_K(|z|) + 4$.

### Step 2: The generator reduction $(f, g, p, q)$

Set $q(m) := 0$ (no auxiliary random string $r$ is needed; we omit $r$, so $f(y, rr') = f(y, r)$ holds trivially per §5-2). Set the honesty polynomial to be
$$p(n) := 2|M_R| + 2 B(n) + t_K(B(n)) + 4.$$

Define $f : \Sigma^* \to \Sigma^* \cup \{\bot\}$ on input $y \in \Sigma^*$ as follows:
1. Invert the pairing to check whether $y = \langle M, \langle z, u \rangle \rangle$ for some $M, z, u \in \Sigma^*$. If not, output $\bot$.
2. Check that $M = M_R$, $z \in \Sigma^+$, and $u = 1^{t_K(|z|)}$ (i.e., $y = h(z)$). If not, output $\bot$.
3. Deterministically simulate $S'$ on coin string $z$ for $|z|$ steps. If $S'$ does not halt at step **exactly** $|z|$ with an output $x \in \Sigma^*$ (i.e., $z \notin Z$), output $\bot$.
4. Evaluate $B(|x|)$. If $|z| \le B(|x|)$, output $x$; otherwise, output $\bot$.

Define $g : \Sigma^* \times \Sigma^* \to \Sigma^*$ on input $(y, v)$ as follows:
1. If $f(y) = \bot$, output $\lambda$.
2. Otherwise $y = h(z)$ and $f(y) = x$ with $z \in Z_x$. Check whether $R_K(y, v)$ holds (i.e., $v$ is a valid accepting computation of $M_R$ on $z$ of length $\le t_K(|z|)$, ignoring any fixed-length witness padding per §2-6). If not, output $\lambda$.
3. Otherwise, extract the string $w \in \{0, 1\}^{q_R(|x|)}$ written on the designated witness tape during step 4 of the computation described by $v$. If $R(x, w)$ holds, output $w$; otherwise, output $\lambda$.

**Check $f, g \in \mathrm{FP}$.** Pairing inversion runs in time polynomial in $|y|$. Checking $M = M_R$, $z \in \Sigma^+$, and $u = 1^{t_K(|z|)}$ runs in time polynomial in $|y|$ (since $|z| \le |y|$ and $t_K$ is a fixed polynomial). Step 3 simulates $S'$ for $|z| \le |y|$ steps in time polynomial in $|y|$, producing $x$ with $|x| \le c_0 |z| \le c_0 |y|$. Step 4 evaluates the fixed polynomial $B(|x|)$ and compares $|z| \le B(|x|)$ in time polynomial in $|y|$. Hence $f \in \mathrm{FP}$. For $g$, computing $f(y)$, validating the computation description $v$ step-by-step against $M_R$'s transition table, reading $w$ from the witness tape, and checking $R(x, w)$ all run in time polynomial in $|y| + |v|$. Hence $g \in \mathrm{FP}$.

### Step 3: Verification of Definition 4 and §5-2

1. **Domain equivalence.** Suppose $f(y) \ne \bot$. Then $y = h(z) = \langle M_R, \langle z, 1^{t_K(|z|)} \rangle \rangle$ for a unique $z \in \Sigma^+$, and $S'(z)$ halts at step exactly $|z|$ outputting $x = f(y)$, i.e., $z \in Z_x$.
   - If $x \in D_R$, then there exists $w \in \{0, 1\}^{q_R(|x|)}$ with $w \ne \lambda$ (so $q_R(|x|) \ge 1$) and $R(x, w)$. On input $z$, $M_R$ deterministically reproduces $x$, can nondeterministically guess this $w$ on the witness tape, verifies $R(x, w)$, and accepts within $t_K(|z|)$ steps (with computation-history length $\le t_K(|z|)$). Hence $y \in K = D_{R_K}$.
   - Conversely, if $y \in K = D_{R_K}$, then $M_R$ has some accepting computation on $z$ of length $\le t_K(|z|)$. Because steps 1–3 of $M_R$ are deterministic and match step 3 of $f$, this computation reaches step 4 with the same string $x$, finds some $w \in \{0, 1\}^{q_R(|x|)}$ with $q_R(|x|) \ge 1$, and accepts only because $R(x, w)$ holds. Hence $x \in D_R$.
   Therefore $f(y) \in D_R \iff y \in D_{R_K}$.

2. **Witness transformation (and §5-2).** Suppose $f(y) = x \ne \bot$ and $R_K(y, v)$ holds. Then $v$ describes a valid accepting computation of $M_R(z)$ of length $\le t_K(|z|)$. As just noted, the string $w$ written on the designated witness tape in step 4 satisfies $R(x, w)$, so step 3 of $g$ outputs $w$ and $R(f(y), g(y, v))$ holds. Moreover, since $\lambda$ is never a solution to $R_K$, $R_K(y, \lambda)$ is false, so $g(y, \lambda) = \lambda$, satisfying §5-2.

3. **Honesty.** Suppose $f(y) = x \ne \bot$. Then $y = h(z)$ and step 4 enforces $|z| \le B(|x|)$. Since $t_K$ is monotone non-decreasing,
   $$|y| = 2|M_R| + 2|z| + t_K(|z|) + 4 \le 2|M_R| + 2B(|x|) + t_K(B(|x|)) + 4 = p(|x|).$$

4. **Distribution equivalence ($\mu \equiv \varphi$).** Because $q(m) = 0$ and $h : \Sigma^+ \to \Sigma^*$ is injective with $f(y) = x$ iff $y = h(z)$ for some $z \in Z_x$ satisfying $|z| \le B(|x|)$, the induced distribution $\varphi$ is exactly
   $$\varphi(x) = \sum_{\substack{y \in \Sigma^* \\ f(y) = x}} \mu_K(y) = \sum_{\substack{z \in Z_x \\ |z| \le B(|x|)}} \mu_K(h(z)) = \sum_{\substack{z \in Z_x \\ |z| \le B(|x|)}} \frac{2^{-|z|}}{C_R \cdot |z|(|z|+1) \cdot t_K(|z|)(t_K(|z|)+1)}.$$
   Note that $\varphi : \Sigma^* \to [0, 1]$ with $\sum_x \varphi(x) \le \sum_y \mu_K(y) = 1$ (since $f(y) = \bot$ contributes nothing).

   - **Upper bound ($\varphi \preceq \mu$).** Since $C_R \ge 2$, $|z| \ge 1$, and $t_K(|z|) \ge 1$, the denominator factor satisfies $C_R \cdot |z|(|z|+1) \cdot t_K(|z|)(t_K(|z|)+1) \ge 1$ for every $z \in \Sigma^+$. Therefore, using Lemma 1(2),
     $$\varphi(x) \le \sum_{\substack{z \in Z_x \\ |z| \le B(|x|)}} 2^{-|z|} \le \sum_{z \in Z_x} 2^{-|z|} = \mu(x)$$
     for every $x \in \Sigma^*$. Hence $\varphi \preceq \mu$ (with dominating polynomial $1$).

   - **Lower bound ($\mu \preceq \varphi$).** Define the polynomial
     $$P(n) := C_R \cdot B(n)(B(n) + 1) \cdot t_K(B(n))(t_K(B(n)) + 1).$$
     Since $B$ and $t_K$ are monotone non-decreasing polynomials with positive integer coefficients and $B(n) \ge 1$, $t_K(1) \ge 1$, $P(n)$ is a polynomial with positive integer coefficients satisfying $P(n) \ge 1$ for all $n \ge 0$. For every $z \in Z_x$ with $1 \le |z| \le B(|x|)$, monotonicity gives
     $$C_R \cdot |z|(|z|+1) \cdot t_K(|z|)(t_K(|z|)+1) \le P(|x|),$$
     and therefore
     $$\varphi(x) \ge \frac{1}{P(|x|)} \sum_{\substack{z \in Z_x \\ |z| \le B(|x|)}} 2^{-|z|}.$$
     We check both time-bound regimes:
     - *Worst-case ($B(n) = \hat{t}_S(n)$):* By Lemma 1(3), every $z \in Z_x$ satisfies $|z| \le t_S(|x|) + 1 \le \hat{t}_S(|x|) = B(|x|)$, so no term is dropped and
       $$\varphi(x) \ge \frac{1}{P(|x|)} \sum_{z \in Z_x} 2^{-|z|} = \frac{\mu(x)}{P(|x|)}.$$
     - *Conditional expected time ($B(n) = 2\hat{t}_S(n)$):* If $\mu(x) = 0$, then $Z_x = \emptyset$ and $\varphi(x) = 0 = \mu(x)$, so $\mu(x) \le 2P(|x|)\varphi(x)$ holds trivially. If $\mu(x) > 0$, then by Lemma 1(3), $\mathbb{E}[|Z| \mid S'(\lambda) = x] \le t_S(|x|) + 1 \le \hat{t}_S(|x|)$. Since $|Z| \ge 0$, Markov's inequality yields
       $$\Pr\big[|Z| > 2\hat{t}_S(|x|) \;\big|\; S'(\lambda) = x\big] \le \frac{\mathbb{E}[|Z| \mid S'(\lambda) = x]}{2\hat{t}_S(|x|)} \le \frac{\hat{t}_S(|x|)}{2\hat{t}_S(|x|)} = \frac{1}{2}.$$
       Equivalently,
       $$\sum_{\substack{z \in Z_x \\ |z| \le 2\hat{t}_S(|x|)}} 2^{-|z|} = \mu(x) \cdot \Pr\big[|Z| \le 2\hat{t}_S(|x|) \;\big|\; S'(\lambda) = x\big] \ge \frac{\mu(x)}{2},$$
       and hence
       $$\varphi(x) \ge \frac{\mu(x)}{2 P(|x|)}.$$
     In both cases, $\mu(x) \le 2P(|x|) \cdot \varphi(x)$ for all $x \in \Sigma^*$, so $\mu \preceq \varphi$.

Thus $\mu \equiv \varphi$, and all four conditions of Definition 4 hold. $\square$

---

## 4. Consequences and Extensions

**Corollary 1 (Transfer of Generators and Non-Dyadic Samplers).**
1. By Proposition 6 (pp. 19–20), if $(R_K, \mu_K)$ admits a Monte Carlo (respectively, Las Vegas) test instance generator, then *every* distributional NP search problem $(R, \mu)$ with $p$-samplable $\mu$ (worst-case or conditional-expected-time) admits a Monte Carlo (respectively, Las Vegas) test instance generator.
2. In particular, Theorem 1 covers exact samplers for non-dyadic distributions such as $\mu_{\mathrm{st}}(x) = \frac{1}{|x|(|x|+1)2^{|x|}}$ (which has conditional expected sampling time $O(|x| + \mathrm{poly}(\log |x|))$ via bit-by-bit interval subdivision of a uniform $U \in [0, 1]$ into $(\frac{1}{n+1}, \frac{1}{n}]$, even though no finite-depth coin tree outputs $n=2$ with exact probability $1/6$).
3. If $\mu$ is merely polynomially equivalent ($\mu \equiv \mu_S$) to the output distribution $\mu_S$ of a $p$-samplable PTM, Theorem 1 still applies verbatim because $\equiv$ is transitive: $\mu \equiv \mu_S \equiv \varphi$.

**Theorem 2 (Extension to Approximate Samplers $S(1^k)$ under $\mu(x) \ge 2^{-p(|x|)}$).**
Suppose $R$ is an NP search problem and $\mu$ satisfies $\mu(x) \ge 2^{-p_0(|x|)}$ for some polynomial $p_0$ (with positive integer coefficients, matching Theorem 6's hypothesis) and all $x \in \Sigma^*$. Suppose further that there is a binary-branching PTM $S$ that on input $1^k$ ($k \ge 1$) satisfies $|\Pr[S(1^k) = x] - \mu(x)| \le 2^{-k}$ for all $x \in \Sigma^*$, and halts outputting $x$ in at most $t_S(|x|, k)$ steps (or conditional expected time $\mathbb{E}[T_S \mid S(1^k) = x] \le t_S(|x|, k)$) for a polynomial $t_S$. Then $(R, \mu)$ is generator reducible to $(R_K, \mu_K)$.

*Proof.* Normalize $S(1^k)$ to $S'(1^k)$ exactly as in Lemma 1 (1 initial dummy coin bit, 1 coin bit per step, output rate $c_0 \ge 1$), and fix a monotone non-decreasing polynomial $\hat{t}_S(n, k)$ with positive integer coefficients satisfying $\hat{t}_S(n, k) \ge t_S(n, k) + 1$. Set
$$k(n) := \begin{cases} p_0(n) + 1 & \text{(worst-case)}, \\ p_0(n) + 2 & \text{(conditional expected time)}, \end{cases} \qquad B(n) := \begin{cases} \hat{t}_S(n, k(n)) & \text{(worst-case)}, \\ 2\,\hat{t}_S(n, k(n)) & \text{(conditional expected time)}. \end{cases}$$
Let $\mathrm{bin}(m) \in \{0, 1\}^+$ denote the standard leading-`1` binary representation of $m \ge 1$, so $|\mathrm{bin}(m)| = \lfloor \log_2 m \rfloor + 1$ and $2^{|\mathrm{bin}(m)|} \le 2m$. For $u = \langle \mathrm{bin}(n+1), z \rangle$ with $n \ge 0$ and $z \in \Sigma^+$, we have $|u| = 2|\mathrm{bin}(n+1)| + |z| + 2 \ge 5$ and
$$2^{|u|} = 4 \cdot 2^{2|\mathrm{bin}(n+1)|} \cdot 2^{|z|} \le 16(n+1)^2 \cdot 2^{|z|}.$$
Define a fixed NTM $M_R^{(2)}$ which, on input $u \in \Sigma^+$:
1. Inverts $u = \langle b, z \rangle$; rejects unless $b$ starts with `1` (so $b = \mathrm{bin}(n+1)$ for a unique $n \ge 0$) and $z \in \Sigma^+$.
2. Checks $n \le c_0 |z|$ in time $O(|u|)$; if $n > c_0 |z|$, rejects. (This ensures $n = O(|u|)$, so constructing $1^{k(n)}$ takes time $\mathrm{poly}(|u|)$!)
3. Constructs $1^{k(n)}$ and deterministically simulates $S'(1^{k(n)})$ on coin string $z$ for $|z|$ steps; rejects unless it halts at step exactly $|z|$ with output $x \in \Sigma^*$ satisfying $|x| = n$.
4. As in Theorem 1, rejects if $q_R(n) = 0$; otherwise guesses $w \in \{0, 1\}^{q_R(n)}$ onto a designated witness tape and accepts iff $R(x, w)$ holds.

By step 2, $M_R^{(2)}(u)$ runs in time polynomial in $|u|$ on every input $u \in \Sigma^+$ and every path; fix a monotone non-decreasing polynomial $t_K^{(2)}(|u|) \ge 1$ with positive integer coefficients dominating both its step count and computation-history length. Set $h^{(2)}(u) := \langle M_R^{(2)}, \langle u, 1^{t_K^{(2)}(|u|)} \rangle \rangle$ and $q(m) := 0$. Define $f^{(2)}(y)$ to invert $y = h^{(2)}(u)$ and $u = \langle \mathrm{bin}(n+1), z \rangle$, verify $n \le c_0 |z|$ and $|z| \le B(n)$, simulate $S'(1^{k(n)})$ on $z$ for $|z|$ steps, and output $x$ iff it halts at step exactly $|z|$ with $|x| = n$ (else $\bot$). Define $g^{(2)}(y, v)$ identically to Theorem 1.

Domain equivalence, witness transformation, and $g^{(2)}(y, \lambda) = \lambda$ hold identically to Theorem 1 (noting that any execution outputting $x$ with $|x| = n$ satisfies $n \le c_0 |z|$ automatically). For honesty, $f^{(2)}(y) = x$ with $n = |x|$ implies $|z| \le B(n)$, hence $|u| \le 2(n+1) + B(n) + 2 =: U(n)$ (a polynomial in $n$), so $|y| \le 2|M_R^{(2)}| + 2U(n) + t_K^{(2)}(U(n)) + 4 = \mathrm{poly}(|x|)$.

For distribution equivalence, let $Z_{x, k}$ be the set of coin strings $z \in \Sigma^+$ on which $S'(1^k)$ halts at step $|z|$ outputting $x$, so $\sum_{z \in Z_{x, k}} 2^{-|z|} = \Pr[S'(1^k) = x] =: \tilde{\mu}_{k}(x)$. Since $h^{(2)}$ is injective and $2^{|u|} \ge 2^{|z|}$, writing $C_R^{(2)} := |M_R^{(2)}|(|M_R^{(2)}|+1)2^{|M_R^{(2)}|}$ gives the upper bound
$$\varphi^{(2)}(x) \le \sum_{z \in Z_{x, k(|x|)}} 2^{-|z|} = \tilde{\mu}_{k(|x|)}(x) \le \mu(x) + 2^{-k(|x|)} \le \frac{3}{2}\mu(x),$$
because $2^{-k(|x|)} \le 2^{-p_0(|x|)-1} \le \frac{1}{2}\mu(x)$ (and $\le \frac{5}{4}\mu(x)$ for $k = p_0 + 2$). For the lower bound, set $Q_2(n) := 16(n+1)^2 C_R^{(2)} U(n)(U(n)+1) t_K^{(2)}(U(n))(t_K^{(2)}(U(n))+1)$; since $2^{|u|} \le 16(|x|+1)^2 2^{|z|}$ and $|u| \le U(|x|)$,
$$\varphi^{(2)}(x) \ge \frac{1}{Q_2(|x|)} \sum_{\substack{z \in Z_{x, k(|x|)} \\ |z| \le B(|x|)}} 2^{-|z|}.$$
- In the worst-case setting ($k = p_0 + 1$, $B = \hat{t}_S$), no string in $Z_{x, k}$ is truncated and $\tilde{\mu}_k(x) \ge \mu(x) - 2^{-p_0(|x|)-1} \ge \frac{1}{2}\mu(x)$, so $\varphi^{(2)}(x) \ge \frac{\mu(x)}{2 Q_2(|x|)}$.
- In the conditional-expected-time setting ($k = p_0 + 2$, $B = 2\hat{t}_S$), $\tilde{\mu}_k(x) \ge \mu(x) - 2^{-p_0(|x|)-2} \ge \frac{3}{4}\mu(x) > 0$, and Markov's inequality retains at least half of $\tilde{\mu}_k(x)$, so $\varphi^{(2)}(x) \ge \frac{3\mu(x)}{8 Q_2(|x|)}$.
Thus $\mu \equiv \varphi^{(2)}$. $\square$

---

## 5. Relation to `[BG95]` and Scope and Non-Claims

- **Why this does not resolve `[BG95]`:** In average-case complexity, the analogous open problem cited by Karg, Köbler, and Schuler (§5-7, p. 26) asks whether every distributional NP problem with a $p$-samplable distribution *many-one reduces* to $(K, \mu_K)$. A many-one reduction must map a given instance $x$ *deterministically forward* to $h(x) \in K$ with $\mu(x) \le \mathrm{poly}(|h(x)|)\mu_K(h(x))$, which faces the barrier of compressing $x$ to length $\log(1/\mu(x)) + O(\log |x|)$ (inverting the sampler). Generator reducibility (Definition 4) reverses the arrow: $f : K \to R$ runs the sampler $S'$ forward on $z$ and automatically sums over all preimages $z \in Z_x$.
- **Distributional ensembles $\{\mu_n\}$:** The same binary length-prefix trick $u = \langle \mathrm{bin}(n+1), z \rangle$ also handles a polynomial-time samplable ensemble $S(1^n)$ defining $\mu(x) = \frac{\mu_{|x|}(x)}{(|x|+1)(|x|+2)}$ (since $(|x|+1)(|x|+2)$ is polynomial in $|x|$).
- **Non-claims:**
  - This proof does **not** cover samplers whose running time is bounded only in *unconditional* expectation $\mathbb{E}[T_S] = O(1)$ with no per-output bound (e.g., where a rare string $x$ of length $1$ with probability $2^{-m}$ takes $2^m$ steps on every path outputting $x$), nor does it cover approximate samplers $S(1^k)$ when $\mu(x)$ violates $\mu(x) \ge 2^{-p_0(|x|)}$ (or takes value $0$ while $S(1^k)$ assigns positive error mass).
  - This proof does **not** assert completeness of $(R_K, \mu_K)$ under many-one average-case reductions (`[BG95]`), nor does it claim that $(R_K, \mu_K)$ has a test instance generator (by §1-9, existence of a Monte Carlo generator for $(R_K, \mu_K)$ would imply $\mathrm{NP} \subseteq \mathrm{coAM}$).
  - This proof is **not externally peer-reviewed and not formalized in Lean 4**.
