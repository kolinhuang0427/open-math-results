# Existence of an Ergodic Measure Separating Uniform and Blind Randomness

**Target:** [`TARGET.md`](TARGET.md)  
**Primary Source:** Laurent Bienvenu, Péter Gács, Mathieu Hoyrup, Cristóbal Rojas, and Alexander Shen, *"Algorithmic tests and randomness with respect to a class of measures"*, `arXiv:1103.1529v2` (*Proc. Steklov Inst. Math.* **274**:34–89, 2011, `DOI:10.1134/S0081543811060058`), `classes.tex` Section 7 (*Blind randomness and classes of measures*), `L4715–4718`.

> **Question (`classes.tex` `L4715–4718`):** Is there an ergodic measure over $\Omega$ for which uniform and blind randomness are different?

**Verdict:** **YES (Proved unconditionally).** In fact, for **every** Martin-Löf random sequence $\omega_0$ with respect to the fair-coin Bernoulli measure $\lambda = B_{1/2}$, there is a comeager ($G_\delta$ dense) subset of ergodic stationary measures $\mathbf{P}$ over $\Omega = \{0,1\}^{\mathbb{N}}$ with $\mathbf{P}(1) < 1/3$ for which $\omega_0$ is **blindly $\mathbf{P}$-random** yet **not uniformly $\mathbf{P}$-random**.

---

## 1. Exact Definitions and Setup (`classes.tex` §§2–3, §5, §7)

Let $\Omega = \{0,1\}^{\mathbb{N}}$ be Cantor space with the shift map $T(\omega)(i) := \omega(i+1)$, and let $\mathcal{M}(\Omega) \subseteq [0,1]^{\{0,1\}^*}$ be the space of all Borel probability measures on $\Omega$ equipped with the product (weak*) topology, with basic open sets defined by finitely many rational inequalities $u < \mathbf{Q}(y_j) < v$ on cylinder sets $y_j\Omega$ (`L2208–2236`). Let $\mathcal{S} \subseteq \mathcal{M}(\Omega)$ be the subspace of shift-invariant (stationary) probability measures:
$$\mathcal{S} := \big\{\mathbf{Q} \in \mathcal{M}(\Omega) : \forall x \in \{0,1\}^*,\;\mathbf{Q}(x) = \mathbf{Q}(0x) + \mathbf{Q}(1x)\big\}.$$
Since $\mathcal{M}(\Omega)$ is a closed subset of the compact metrizable product $[0,1]^{\{0,1\}^*}$ (with metric $d(\mathbf{P},\mathbf{Q}) := \sum_{x \in \{0,1\}^*} 2^{-2|x|} |\mathbf{P}(x) - \mathbf{Q}(x)|$), and $\mathcal{S}$ is defined by closed equations in $\mathcal{M}(\Omega)$, $\mathcal{S}$ is a compact metrizable space (hence a complete metric / Baire space). Let $\mathcal{E} \subseteq \mathcal{S}$ denote the subset of **ergodic** stationary probability measures (`L4197`).

1. **Lower semicomputable functions on $\Omega$ (`L414–458`, `Def~\ref{def:lower-semicomp.seqs}`, `Prop~\ref{propo:lower-semi-limit.seqs}`):** A function $t : \Omega \to [0, \infty]$ is *lower semicomputable* iff it is the pointwise limit (sum) of a computable nondecreasing sequence of non-negative basic functions $0 \le u_m \uparrow t$, where each basic function $u_m : \Omega \to \mathbb{Q}_{\ge 0}$ depends only on a finite prefix of length $N_m$, i.e., $u_m(\xi) = \sum_{x \in \{0,1\}^{N_m}} c_{m,x}\,\mathbf{1}_{x\Omega}(\xi)$ for rational $c_{m,x} \ge 0$. Because there are only countably many Turing machines, the family of all lower semicomputable functions $t : \Omega \to [0, \infty]$ admits a countable enumeration $(t_e)_{e \in \mathbb{N}}$.
2. **Blind randomness (`L3046–3051`, `Def~\ref{def:blind-test.Cantor}`):** For $\mathbf{P} \in \mathcal{M}(\Omega)$, a *blind (oracle-free) $\mathbf{P}$-test* is a lower semicomputable function $t : \Omega \to [0, \infty]$ satisfying $\int_\Omega t(\xi)\,d\mathbf{P}(\xi) \le 1$. A sequence $\omega \in \Omega$ is *blindly $\mathbf{P}$-random* iff $t(\omega) < \infty$ for every blind $\mathbf{P}$-test $t$.
3. **Uniform randomness (`L2196–2204`, `Def~\ref{def:uniform-test.bin-Cantor}`):** A *uniform test* is a lower semicomputable function $t : \Omega \times \mathcal{M}(\Omega) \to [0, \infty]$ satisfying $\int_\Omega t(\xi, \mathbf{Q})\,d\mathbf{Q}(\xi) \le 1$ for every $\mathbf{Q} \in \mathcal{M}(\Omega)$. A sequence $\omega \in \Omega$ is *uniformly $\mathbf{P}$-random* iff $\mathbf{t}(\omega, \mathbf{P}) < \infty$ for the universal uniform test $\mathbf{t}$ (equivalently, $t(\omega, \mathbf{P}) < \infty$ for all uniform tests $t$).
4. **Martin-Löf randomness for $\lambda$ (`L648–652`):** For the fair-coin Bernoulli measure $\lambda = B_{1/2} \in \mathcal{S}$ ($\lambda(x) = 2^{-|x|}$), a sequence $\omega_0 \in \Omega$ is Martin-Löf $\lambda$-random ($\omega_0 \in \mathrm{MLR}(\lambda)$) iff every lower semicomputable function $t : \Omega \to [0,\infty]$ with $\int_\Omega t(\xi)\,d\lambda(\xi) \le 1$ satisfies $t(\omega_0) < \infty$.

---

## 2. Main Construction and Proof

### Lemma 1 (Comeagerness of Ergodic Measures in $\mathcal{S}$, `L4634–4696`)
The set $\mathcal{E}$ of ergodic stationary measures is a dense $G_\delta$ subset of $\mathcal{S}$.

*Self-contained proof summary (`Prop~\ref{propo:ergodic-nonergodic-dense}`, `Prop~\ref{propo:ergodic-G-delta}`):*
- *Density (`L4639–4652`):* For any $\mathbf{Q} \in \mathcal{S}$, any $n \ge 2$, and any $\eta \in (0, 1)$, let $\mathbf{Q}_\eta := (1-\eta)\mathbf{Q} + \eta\lambda \in \mathcal{S}$. Every cylinder $x \in \{0,1\}^*$ has $\mathbf{Q}_\eta(x) > 0$. Defining the stationary Markov chain of order $n-1$ on state space $\{0,1\}^{n-1}$ with transition probabilities $p(bx \to xb') := \mathbf{Q}_\eta(bxb') / \mathbf{Q}_\eta(bx) > 0$ ($b,b' \in \{0,1\}$, $|x| = n-2$) gives an irreducible, aperiodic (hence **ergodic**) stationary measure matching $\mathbf{Q}_\eta$ identically on all cylinders of length $\le n$. Letting $\eta \to 0$ and $n \to \infty$ approximates $\mathbf{Q}$ arbitrarily closely by ergodic measures.
- *$G_\delta$ (`L4671–4696`):* Let $A_{x,n}(\xi) := \frac{1}{n}\sum_{i=0}^{n-1} \mathbf{1}_{x\Omega}(T^i\xi)$. By Birkhoff's Pointwise Ergodic Theorem and the Mean Ergodic Theorem (dominated convergence on $|A_{x,n} - \mathbf{Q}(x)| \le 1$), $A_{x,n}$ converges in $L^1(\mathbf{Q})$ for every $\mathbf{Q} \in \mathcal{S}$, and $\mathbf{Q} \in \mathcal{E}$ iff the $L^1(\mathbf{Q})$ limit equals the constant $\mathbf{Q}(x)$ for every $x \in \{0,1\}^*$. Thus
  $$\mathcal{E} = \bigcap_{x \in \{0,1\}^*} \bigcap_{N \ge 1} \bigcap_{k \ge 1} S_{x,N,k}, \qquad S_{x,N,k} := \left\{\mathbf{Q} \in \mathcal{S} : \exists n \ge N,\; \int_\Omega |A_{x,n}(\xi) - \mathbf{Q}(x)|\,d\mathbf{Q}(\xi) < \frac{1}{k}\right\}.$$
  For fixed $x, n$, $\int_\Omega |A_{x,n}(\xi) - \mathbf{Q}(x)|\,d\mathbf{Q}(\xi) = \sum_{|w| = |x|+n-1} \mathbf{Q}(w)\,|A_{x,n}(w) - \mathbf{Q}(x)|$ is a continuous function of $\mathbf{Q} \in \mathcal{S}$, so each $S_{x,N,k}$ is open in $\mathcal{S}$. $\square$

### Lemma 2 (Closed Nowhere-Dense Blind-Test Constraints)
Fix any $\omega_0 \in \mathrm{MLR}(\lambda)$ and let $I(\omega_0) := \{ e \in \mathbb{N} : t_e(\omega_0) = \infty \}$.
1. For every $e \in I(\omega_0)$, $\int_\Omega t_e(\xi)\,d\lambda(\xi) = \infty$.
2. For every $e \in I(\omega_0)$, the constraint set
   $$\mathcal{F}_e := \left\{\mathbf{Q} \in \mathcal{S} : \int_\Omega t_e(\xi)\,d\mathbf{Q}(\xi) \le 1\right\}$$
   is **closed** and **nowhere dense** in $\mathcal{S}$.

*Proof.*
1. Suppose for contradiction that $\int_\Omega t_e(\xi)\,d\lambda(\xi) = C < \infty$. Choose an integer $K \ge \max(1, \lceil C \rceil)$. Since $t_e$ is non-negative and lower semicomputable, $\tilde{t}_e(\xi) := t_e(\xi)/K$ is also lower semicomputable and satisfies $\int_\Omega \tilde{t}_e(\xi)\,d\lambda(\xi) = C/K \le 1$. Because $\omega_0 \in \mathrm{MLR}(\lambda)$, we must have $\tilde{t}_e(\omega_0) < \infty$ (`L648–652`), whence $t_e(\omega_0) = K \tilde{t}_e(\omega_0) < \infty$, contradicting $e \in I(\omega_0)$.
2. (*Closedness*) Write $t_e = \sup_{m \ge 1} u_{e,m}$ for a computable increasing sequence of non-negative basic functions $0 \le u_{e,m} \uparrow t_e$ (`Prop~\ref{propo:lower-semi-limit.seqs}`), where each $u_{e,m}$ depends on prefixes of length $N_{e,m}$. By the Monotone Convergence Theorem, for every $\mathbf{Q} \in \mathcal{S}$,
   $$\int_\Omega t_e(\xi)\,d\mathbf{Q}(\xi) = \sup_{m \ge 1} \int_\Omega u_{e,m}(\xi)\,d\mathbf{Q}(\xi) = \sup_{m \ge 1} \sum_{x \in \{0,1\}^{N_{e,m}}} u_{e,m}(x)\,\mathbf{Q}(x).$$
   Each finite sum $\mathbf{Q} \mapsto \sum_{x \in \{0,1\}^{N_{e,m}}} u_{e,m}(x)\,\mathbf{Q}(x)$ is continuous on $\mathcal{S}$, so its pointwise supremum $\mathbf{Q} \mapsto \int_\Omega t_e\,d\mathbf{Q}$ is lower semicontinuous on $\mathcal{S}$. Hence $\mathcal{F}_e$ is closed in $\mathcal{S}$.
3. (*Nowhere denseness*) Let $V \subseteq \mathcal{S}$ be any non-empty open subset of $\mathcal{S}$, and pick any $\mathbf{M} \in V$. Since $\mathcal{S}$ is convex and $\lambda \in \mathcal{S}$, for every $\delta \in (0, 1)$ the mixture $\mathbf{Q}_\delta := (1-\delta)\mathbf{M} + \delta\lambda$ lies in $\mathcal{S}$. As $\delta \to 0^+$, $\mathbf{Q}_\delta(y) = (1-\delta)\mathbf{M}(y) + \delta\lambda(y) \to \mathbf{M}(y)$ for every cylinder $y \in \{0,1\}^*$, so $\mathbf{Q}_\delta \to \mathbf{M}$ in $\mathcal{S}$. Since $V$ is open and $\mathbf{M} \in V$, there exists $\delta \in (0, 1)$ with $\mathbf{Q}_\delta \in V$. By part (1) and non-negativity of $t_e$,
   $$\int_\Omega t_e(\xi)\,d\mathbf{Q}_\delta(\xi) = (1-\delta)\int_\Omega t_e(\xi)\,d\mathbf{M}(\xi) + \delta\int_\Omega t_e(\xi)\,d\lambda(\xi) \ge \delta \cdot \infty = \infty > 1,$$
   so $\mathbf{Q}_\delta \in V \setminus \mathcal{F}_e$. Thus $\mathcal{F}_e$ has empty interior in $\mathcal{S}$; being closed, it is nowhere dense in $\mathcal{S}$. $\square$

### Theorem 1 (Affirmative Answer to `classes.tex` `L4715–4718`)
There exists an ergodic stationary measure $\mathbf{P} \in \mathcal{E}$ over $\Omega = \{0,1\}^{\mathbb{N}}$ and a sequence $\omega_0 \in \Omega$ such that $\omega_0$ is **blindly $\mathbf{P}$-random** but **not uniformly $\mathbf{P}$-random**. Consequently, $\mathrm{UnifRand}(\mathbf{P}) \subsetneq \mathrm{BlindRand}(\mathbf{P})$.

*Proof.* Fix any $\omega_0 \in \mathrm{MLR}(\lambda)$ (for instance Chaitin's $\Omega$). By Lemma 1 and Lemma 2, $\mathcal{E}$ is a dense $G_\delta$ subset of the compact metric space $\mathcal{S}$ and each $\mathcal{S} \setminus \mathcal{F}_e$ ($e \in I(\omega_0)$) is open and dense in $\mathcal{S}$. Since $I(\omega_0) \subseteq \mathbb{N}$ is countable, the Baire Category Theorem yields that
$$\mathcal{G}(\omega_0) := \mathcal{E} \cap \bigcap_{e \in I(\omega_0)} (\mathcal{S} \setminus \mathcal{F}_e)$$
is a dense $G_\delta$ (comeager) subset of $\mathcal{S}$.

Consider the basic open subset $U := \{ \mathbf{Q} \in \mathcal{S} : \mathbf{Q}(1) < 1/3 \} \subseteq \mathcal{S}$, which is non-empty (for example, the Dirac point mass $\delta_{0^\infty} \in \mathcal{S}$ has $\delta_{0^\infty}(1) = 0 < 1/3$). Because $\mathcal{G}(\omega_0)$ is dense in $\mathcal{S}$, there exists $\mathbf{P} \in \mathcal{G}(\omega_0) \cap U$. We verify both claims for $(\mathbf{P}, \omega_0)$:

1. **$\mathbf{P}$ is ergodic:** $\mathbf{P} \in \mathcal{E}$ by definition of $\mathcal{G}(\omega_0)$.
2. **$\omega_0$ is blindly $\mathbf{P}$-random:** Let $t : \Omega \to [0,\infty]$ be any blind $\mathbf{P}$-test (`Def~\ref{def:blind-test.Cantor}`). Then $t = t_e$ for some $e \in \mathbb{N}$ and $\int_\Omega t_e\,d\mathbf{P} \le 1$, so $\mathbf{P} \in \mathcal{F}_e$. Because $\mathbf{P} \in \mathcal{G}(\omega_0)$ lies outside $\mathcal{F}_{e'}$ for all $e' \in I(\omega_0)$, we must have $e \notin I(\omega_0)$, i.e., $t(\omega_0) = t_e(\omega_0) < \infty$. Thus $\omega_0$ passes every blind $\mathbf{P}$-test.
3. **$\omega_0$ is NOT uniformly $\mathbf{P}$-random:** Consider the uniformly effectively open sets $W_m \subseteq \Omega \times \mathcal{M}(\Omega)$ defined for $m \ge 1$ by
   $$W_m := \left\{ (\xi, \mathbf{Q}) \in \Omega \times \mathcal{M}(\Omega) : \exists n \ge m,\; A_{1,n}(\xi) < \mathbf{Q}(1) + \frac{1}{12} \right\}.$$
   Since each $A_{1,n}(\xi)$ depends only on the finite prefix $\xi[0\ldots n-1]$, $W_m = \bigcup_{n \ge m} \bigcup_{w \in \{0,1\}^n} \big(w\Omega \times \{\mathbf{Q} : A_{1,n}(w) - \frac{1}{12} < \mathbf{Q}(1)\}\big)$ is effectively open in $\Omega \times \mathcal{M}(\Omega)$ (`L2220–2228`). Because $\mathbf{P}$ is ergodic, Birkhoff's Pointwise Ergodic Theorem (`Prop~\ref{propo:Birkhoff}(b)`, `L4235`) implies $\lim_{n\to\infty} A_{1,n}(\xi) = \mathbf{P}(1)$ for $\mathbf{P}$-almost every $\xi$, so $\mathbf{P}(W_m(\mathbf{P})) = 1$ for every $m \ge 1$. By the Uniform Kurtz Test Lemma (`Prop~\ref{propo:Kurtz-uniform}`, `L3995–4028`; see also `Thm~\ref{thm:effective-Birkhoff}(b)`, `L4313`), every uniformly $\mathbf{P}$-random sequence $\xi$ belongs to $\bigcap_{m \ge 1} W_m(\mathbf{P})$ and therefore satisfies
   $$\liminf_{n\to\infty} A_{1,n}(\xi) \le \mathbf{P}(1) + \frac{1}{12} < \frac{1}{3} + \frac{1}{12} = \frac{5}{12}.$$
   By contrast, applying the same bound (or the strong law of large numbers / `Thm~\ref{thm:effective-Birkhoff}(b)`) to $\omega_0 \in \mathrm{MLR}(\lambda)$ gives $\lim_{n\to\infty} A_{1,n}(\omega_0) = \lambda(1) = \frac{1}{2} > \frac{5}{12}$. Hence $\omega_0 \notin \bigcap_{m \ge 1} W_m(\mathbf{P})$, so $\omega_0$ is **not** uniformly $\mathbf{P}$-random. $\blacksquare$

> **Structural Remark (Why parametric/computable ergodic families fail to separate):** By `Theorem~\ref{thm:orthogonal-blind.bin-Cantor}` (`L3120`) and `Theorem~\ref{thm:effective-Birkhoff}` (`L4302`), every measure belonging to an effectively compact class of ergodic measures (such as any single computable ergodic measure $\{\mathbf{P}\}$, all Bernoulli measures, all finite-state Markov chains of bounded order, or all Sturmian rotation measures) satisfies $\mathrm{UnifRand}(\mathbf{P}) = \mathrm{BlindRand}(\mathbf{P})$. Theorem 1 explains why `Theorem~\ref{thm:ergodic-non-eff}` (`L4626`, existence of ergodic measures outside every effectively compact ergodic class) leads directly to separation on a comeager set of ergodic measures.

---

## 3. Exact Rational Verification (`verify.py`)

[`verify.py`](verify.py) runs cleanly in pure Python using exact `Fraction` arithmetic (no floating-point numbers, no `/` `ast.Div`, no `random`, verified by Suite 0 AST self-audit):
- **Suite 1 (Finite-stage Baire step & `(1-delta)M + delta*lambda` test escape):** Verifies exact stationarity and irreducibility of ergodic Markov chains in $U = \{\mathbf{Q}(1) < 1/3\}$, demonstrates exact test explosion $\int t_{\text{expl}, N}\,d\mathbf{Q}_\delta > 1$ for arbitrarily small $\delta \in \{1/10, 1/100, 1/1000\}$ when $\int t_{\text{expl}, N}\,d\lambda$ diverges while $\int t_{\text{expl}, N}\,d\mathbf{M} < 1/2$, and executes the full `Prop. 4634` Markov re-approximation inside $V \setminus \mathcal{F}_e$ to return to an ergodic Markov measure in $U$ while advancing the $S_{x, N, k}$ ergodic condition.
- **Suite 2 (Exact `Prop. 4634` order-$(L-1)$ Markov match & Kurtz separation):** Verifies zero cylinder mismatch across all words of length $\le 6$ for the `Prop. 4634` Markov approximation of a stationary measure, plus exact binomial probability separation around $5/12$ between $B_{1/4}$ and $B_{1/2}$ ($n = 8, 12, 16$).
- **Suite 3 (Adversarial non-equivalence check):** Verifies exponentially growing likelihood-ratio divergence between distinct Bernoulli/Markov ergodic measures, explaining why global $O(1)$-Radon-Nikodym perturbation (`Thm~\ref{thm:nonrandom-blind}`) fails for ergodic measures whereas the local $(1-\delta)\mathbf{M} + \delta\lambda$ perturbation works per blind test $t_e$.
