# Proof: Exponential Threshold Parallel Repetition for Single-Prover IP Distribution Verification

This document resolves **Open Problem 6** in Section 6 (*Repetition theorems*, `sec-repetition.tex` L17–19) of Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, and Joy Qiping Yang, *Verification of Statistical Properties: Redefining the Possible* (`arXiv:2611.26951v1` [`cs.CC`]), in the **affirmative** for all single-prover interactive proof systems for distribution verification (`Definition 1.3`, `def:ip:distribution`, `main.tex` L108–125).

We also identify and correct a threshold sign slip in the proof sketch of **Theorem 6.1** (`theo:sequential:repetition:mip`, `sec-repetition.tex` L6), establish preservation of Honest-Verifier Statistical Zero-Knowledge (`Definition 1.6`, `def:mip:distribution:zk`) when paired with Polarization (`Lemma 3.1`, `lemma:polarization`), and exhibit an explicit $2$-prover (`MIP`, `Definition 1.4`) counterexample demonstrating why the single-prover hypothesis is essential for the underlying `AND`-product bound.

---

## 1. Setup, Notation, and Threshold Correction

Let $\Pi = (M(\mathbf{p}), A^{\mathbf{p}})$ be a single-prover interactive proof system for distribution verification of disjoint properties $\mathcal{P}_0, \mathcal{P}_1 \subseteq \Delta(\Omega)$ over a finite known domain $\Omega$ of size $n = |\Omega|$ (`Definition 1.3`, `main.tex` L108–125), with:
- worst-case sample complexity $q \in \mathbb{N}$,
- worst-case communication complexity $B \in \mathbb{N}$,
- worst-case round complexity $R \in \mathbb{N}$,
- completeness parameter $c = \frac{1}{2} + \Delta_c$ and soundness parameter $s = \frac{1}{2} + \Delta_s$, where $-\frac{1}{2} \le \Delta_s < \Delta_c \le \frac{1}{2}$ (so $0 \le s < c \le 1$ and $\Delta_c - \Delta_s = c - s > 0$).

For $m \in \mathbb{N}$ and threshold $\tau \in (s, c)$, let $\Pi^{\otimes m}_{\tau} = (M^{\otimes m}(\mathbf{p}), (A^{\otimes m}_\tau)^{\mathbf{p}})$ denote the **$m$-fold parallel repetition with thresholding**:
1. Arthur instantiates $m$ independent copies $A_1^{\mathbf{p}}, \dots, A_m^{\mathbf{p}}$ of $A^{\mathbf{p}}$, drawing independent internal random tapes and independent sample tuples from $\mathbf{p}$ across the $m$ coordinates.
2. In each half-round, Arthur sends the tuple of $m$ coordinate challenges simultaneously to the single prover $M^*(\mathbf{p})$ (respectively receives a tuple of $m$ coordinate replies simultaneously from $M^*(\mathbf{p})$).
3. After all $R$ rounds finish, let $W_i \in \{0, 1\}$ denote the indicator that copy $A_i^{\mathbf{p}}$ accepts. The overall verifier $(A^{\otimes m}_\tau)^{\mathbf{p}}$ outputs $\mathrm{accept}$ if and only if
   $$\frac{1}{m} \sum_{i=1}^m W_i \ge \tau.$$

### Remark 1 (Threshold Correction in Theorem 6.1, `sec-repetition.tex` L6)
In `sec-repetition.tex` L3, `Theorem 6.1` defines completeness as $\frac{1}{2} + \Delta_c$ and soundness as $\frac{1}{2} + \Delta_s$ with $\Delta_c > \Delta_s$, whereas `sec-repetition.tex` L6 sets the acceptance threshold to $\rho \ge \frac{1 + \Delta_c - \Delta_s}{2}$. Whenever $\Delta_s > 0$ and $\Delta_c < 3\Delta_s$ (for example, $c = \frac{3}{4}, s = \frac{2}{3}$, so $\Delta_c = \frac{1}{4}, \Delta_s = \frac{1}{6}$), we have
$$\frac{1 + \Delta_c - \Delta_s}{2} = \frac{13}{24} < \frac{16}{24} = \frac{2}{3} = s.$$
At that threshold, a dummy strategy repeating an individual soundness-$s$ prover independently accepts with probability $1 - \exp(-\Omega(m))$ rather than $2^{-\Omega(t)}$, violating soundness for both sequential and parallel repetition. Replacing the threshold by the exact midpoint
$$\tau := \frac{c + s}{2} = \frac{1 + \Delta_c + \Delta_s}{2}$$
gives $c - \tau = \tau - s = \frac{\Delta_c - \Delta_s}{2} > 0$, fixing both sequential and parallel repetition over the full range $-\frac{1}{2} \le \Delta_s < \Delta_c \le \frac{1}{2}$.

---

## 2. Main Theorem

### Theorem 1 (Threshold Parallel Repetition for Single-Prover IP Distribution Verification)
Let $\Pi = (M(\mathbf{p}), A^{\mathbf{p}})$ be any single-prover interactive proof system for distribution verification of $\mathcal{P}_0, \mathcal{P}_1 \subseteq \Delta(\Omega)$ with completeness $c = \frac{1}{2} + \Delta_c$, soundness $s = \frac{1}{2} + \Delta_s$ ($0 \le s < c \le 1$, $\Delta_c > \Delta_s$), worst-case round complexity $R$, sample complexity $q$, and communication complexity $B$.

For every $t \in \mathbb{N}$, let
$$m := \left\lceil \frac{2t}{(\Delta_c - \Delta_s)^2} \right\rceil \qquad \text{and} \qquad \tau := \frac{1 + \Delta_c + \Delta_s}{2}.$$
Then the $m$-fold parallel repetition $\Pi^{\otimes m}_{\tau}$ has:
1. **Completeness:** For every $\mathbf{p} \in \mathcal{P}_0$, the product honest prover $M^{\otimes m}(\mathbf{p})$ (running the honest prover $M(\mathbf{p})$ independently on each coordinate) satisfies
   $$\Pr\!\left[\Pi^{\otimes m}_{\tau}\!\left(M^{\otimes m}(\mathbf{p}), (A^{\otimes m}_\tau)^{\mathbf{p}}\right) = \mathrm{accept}\right] \ge 1 - \exp\!\left(-\frac{m(\Delta_c - \Delta_s)^2}{2}\right) \ge 1 - e^{-t} \ge 1 - 2^{-t}.$$
2. **Soundness:** For every $\mathbf{p} \in \mathcal{P}_1$ and **every** (computationally unbounded, possibly randomized and cross-coordinate correlated) cheating prover $M^*(\mathbf{p})$,
   $$\Pr\!\left[\Pi^{\otimes m}_{\tau}\!\left(M^*(\mathbf{p}), (A^{\otimes m}_\tau)^{\mathbf{p}}\right) = \mathrm{accept}\right] \le \exp\!\left(-\frac{m(\Delta_c - \Delta_s)^2}{2}\right) \le e^{-t} \le 2^{-t}.$$
3. **Complexity:** $\Pi^{\otimes m}_{\tau}$ preserves the exact round complexity $R$, uses $m q$ samples, and exchanges $m B$ bits; when $m = \mathrm{poly}(n, q)$, efficiency of $A$ is preserved.

In particular, setting $m = \Theta(t / (\Delta_c - \Delta_s)^2)$ yields completeness $1 - 2^{-\Omega(t)}$ and soundness $2^{-\Omega(t)}$ in $R$ rounds, resolving **Open Problem 6** affirmatively for the single-prover setting.

---

## 3. Proof of Theorem 1

### Step 1: Completeness
Fix $\mathbf{p} \in \mathcal{P}_0$ and let $M(\mathbf{p})$ be an honest single-copy prover achieving $\Pr[\Pi(M(\mathbf{p}), A^{\mathbf{p}}) = \mathrm{accept}] = p_0 \ge c = \frac{1}{2} + \Delta_c$. Running $M(\mathbf{p})$ independently on each of the $m$ parallel coordinates against Arthur's $m$ independent verifiers $A_1^{\mathbf{p}}, \dots, A_m^{\mathbf{p}}$ renders the acceptance indicators $W_1, \dots, W_m \in \{0, 1\}$ mutually independent $\mathrm{Bernoulli}(p_0)$ random variables. Since $p_0 - \tau \ge c - \tau = \frac{\Delta_c - \Delta_s}{2} > 0$, Hoeffding's inequality gives
$$\Pr\!\left[\frac{1}{m}\sum_{i=1}^m W_i < \tau\right] \le \exp\!\left(-2m(p_0 - \tau)^2\right) \le \exp\!\left(-\frac{m(\Delta_c - \Delta_s)^2}{2}\right) \le e^{-t} \le 2^{-t}$$
using $m \ge \frac{2t}{(\Delta_c - \Delta_s)^2}$ and $\ln 2 < 1$.

### Step 2: Reduction to Subset `AND`-Parallel Repetition (`Lemma 1`)
Fix $\mathbf{p} \in \mathcal{P}_1$ and any cheating prover $M^*(\mathbf{p})$ for $\Pi^{\otimes m}_\tau$.

First, standardize the single-copy verifier $A^{\mathbf{p}}$ without changing its acceptance probabilities or round/sample bounds:
- Since $A^{\mathbf{p}}$ has worst-case sample complexity $q$, worst-case communication complexity $B$, and worst-case round complexity $R$, pad its randomness+sample tape $r_A$ so that it consists of the exact $q$ i.i.d. samples $(x_1, \dots, x_q) \sim \mathbf{p}^{\otimes q}$ and the finite coin-flip tape $u \in \{0, 1\}^C$ (ignoring unused entries). Note that because $\Omega$ is finite and $C$ is finite, the probability space $(\mathcal{R}, \mu)$ of $r_A = (u, x_1, \dots, x_q)$ is finite with total mass $1$. (If $A$ uses countably/measurably infinite coins, every step below holds verbatim by replacing finite sums over $r_A \in \mathcal{R}$ with expectations/disintegrations, since message spaces $\Sigma_t, \Gamma_t \subseteq \{0, 1\}^{\le B}$ are finite at each half-round!)
- Pad the interaction to exactly $2R$ alternating half-rounds $t = 1, 2, \dots, 2R$ (`odd` $t$: Arthur sends $q_t \in \Sigma_t$; `even` $t$: Merlin replies $a_t \in \Gamma_t$, with $\Sigma_t, \Gamma_t$ finite), inserting dummy $\bot$ messages whenever one side speaks first or terminates early.
- Let $h_t = (q_1, a_2, q_3, \dots)$ denote a partial transcript through half-round $t \in \{0, 1, \dots, 2R\}$ ($h_0 = \emptyset$). For fixed $r_A \in \mathcal{R}$, let $C(r_A, h_t) \in \{0, 1\}$ indicate that Arthur's message function $A_{\mathrm{msg}}(r_A, h_{<j})$ matches every Arthur message $q_j$ in $h_t$, and let $\mathrm{Acc}(r_A, h_{2R}) \in \{0, 1\}$ indicate whether Arthur accepts given $(r_A, h_{2R})$.

#### Lemma 1 (Exact Subset `AND`-Parallel Repetition)
For every $\mathbf{p} \in \mathcal{P}_1$, every prover $M^*(\mathbf{p})$ on $\Pi^{\otimes m}$, and every subset $S \subseteq [m]$ of size $k = |S|$,
$$\Pr\!\left[\bigwedge_{i \in S} (W_i = 1)\right] \le s^k.$$

*Proof of Lemma 1.*
If $k = 0$, both sides equal $1$. Assume $k \ge 1$.
1. **Conditioning out $M^*$'s coins and coordinates outside $S$:**
   Suppose $M^*(\mathbf{p})$ uses an internal random tape $\rho$. Condition on any fixed realization of $\rho$ and any fixed realization $(r_{A,j})_{j \in [m] \setminus S}$ of the private randomness and samples of the $m - k$ verifiers outside $S$. Once $\rho$ and $(r_{A,j})_{j \notin S}$ are fixed, simulating the $m - k$ outside copies deterministically defines a deterministic $k$-copy prover strategy $\widetilde{M}$ interacting with the $k$ independent verifiers $(A_i^{\mathbf{p}})_{i \in S}$: at each even half-round $t$, given $(h_{i,t-1})_{i \in S}$, $\widetilde{M}$ runs the deterministic outside verifiers on $(r_{A,j})_{j \notin S}$ to maintain $(h_{j,t-1})_{j \notin S}$, feeds the combined $m$-tuple to $M^*_\rho(\mathbf{p})$, and projects the resulting $m$-tuple of replies onto $S$. By total expectation over $\rho$ and $(r_{A,j})_{j \notin S}$, it suffices to prove that for **every** deterministic $k$-copy prover $\widetilde{M}$,
   $$\Pr_{(r_{A,1}, \dots, r_{A,k}) \sim \mu^{\otimes k}}\!\left[\bigwedge_{i=1}^k (W_i = 1)\right] \le s^k.$$

2. **Exact backward induction on the padded $2R$-half-round game tree:**
   For $k = 1$ and any partial single-copy transcript $h_t$ ($0 \le t \le 2R$), define $V_1(h_t)$ recursively from $t = 2R$ down to $0$:
   - At $t = 2R$:
     $$V_1(h_{2R}) := \sum_{r_A \in \mathcal{R}} \mu(r_A)\, C(r_A, h_{2R})\, \mathrm{Acc}(r_A, h_{2R}).$$
   - At even step $t \to t+1$ (prover chooses $a_{t+1} \in \Gamma_{t+1}$):
     $$V_1(h_t) := \max_{a_{t+1} \in \Gamma_{t+1}} V_1(h_t, a_{t+1}).$$
   - At odd step $t \to t+1$ (verifier emits $q_{t+1} \in \Sigma_{t+1}$):
     $$V_1(h_t) := \sum_{q_{t+1} \in \Sigma_{t+1}} V_1(h_t, q_{t+1}).$$

   Similarly, for $k \ge 1$ copies and any $k$-tuple of partial transcripts $\vec{h}_t = (h_{1,t}, \dots, h_{k,t})$ at half-round $t$, define $V_k(\vec{h}_t)$ by:
   - At $t = 2R$:
     $$V_k(\vec{h}_{2R}) := \sum_{\vec{r}_A \in \mathcal{R}^k} \left(\prod_{i=1}^k \mu(r_{A,i})\right) \prod_{i=1}^k C(r_{A,i}, h_{i,2R})\, \mathrm{Acc}(r_{A,i}, h_{i,2R}).$$
   - At even step $t \to t+1$:
     $$V_k(\vec{h}_t) := \max_{\vec{a}_{t+1} \in \Gamma_{t+1}^k} V_k\big((h_{1,t}, a_{1,t+1}), \dots, (h_{k,t}, a_{k,t+1})\big).$$
   - At odd step $t \to t+1$:
     $$V_k(\vec{h}_t) := \sum_{\vec{q}_{t+1} \in \Sigma_{t+1}^k} V_k\big((h_{1,t}, q_{1,t+1}), \dots, (h_{k,t}, q_{k,t+1})\big).$$

   First, we verify that for any deterministic prover $\widetilde{M}$ on $k$ copies, $\Pr_{\vec{r}_A \sim \mu^{\otimes k}}[\bigwedge_{i=1}^k (W_i = 1)] \le V_k(\vec{\emptyset})$ (and equality holds when $\widetilde{M}$ attains the maxima!). Indeed, for every $\vec{r}_A \in \mathcal{R}^k$, running $\widetilde{M}$ against $\vec{r}_A$ produces a unique full transcript $\vec{h}_{2R}(\vec{r}_A)$ satisfying $\prod_{i=1}^k C(r_{A,i}, h_{i,2R}) = 1$, and $\prod_{i=1}^k W_i = 1$ iff $\prod_{i=1}^k \mathrm{Acc}(r_{A,i}, h_{i,2R}) = 1$. Define $U_k(\vec{h}_t)$ to be the acceptance probability mass contributed by leaves extending $\vec{h}_t$ under the fixed prover $\widetilde{M}$:
   - $U_k(\vec{h}_{2R}) = V_k(\vec{h}_{2R})$ at $t = 2R$;
   - at even $t \to t+1$, $\widetilde{M}(\vec{h}_t)$ picks one specific $\vec{a}^*_{t+1} \in \Gamma_{t+1}^k$, so $U_k(\vec{h}_t) = U_k(\vec{h}_t, \vec{a}^*_{t+1}) \le \max_{\vec{a}_{t+1}} V_k(\vec{h}_t, \vec{a}_{t+1}) = V_k(\vec{h}_t)$ whenever $U_k \le V_k$ at $t+1$ (and choosing $\widetilde{M}$ to attain the argmax gives equality);
   - at odd $t \to t+1$, because $A_{\mathrm{msg}}(r_{A,i}, h_{i,t})$ maps each $r_{A,i}$ consistent with $h_{i,t}$ to a unique next message $q_{i,t+1} \in \Sigma_{t+1}$, the events $\{\prod_i C(r_{A,i}, (h_{i,t}, q_{i,t+1})) = 1\}_{\vec{q}_{t+1} \in \Sigma_{t+1}^k}$ form a disjoint partition of $\{\prod_i C(r_{A,i}, h_{i,t}) = 1\}$; thus $U_k(\vec{h}_t) = \sum_{\vec{q}_{t+1}} U_k(\vec{h}_t, \vec{q}_{t+1}) \le \sum_{\vec{q}_{t+1}} V_k(\vec{h}_t, \vec{q}_{t+1}) = V_k(\vec{h}_t)$.
   At $t = 0$, taking $k = 1$ yields $V_1(\emptyset) = \max_{M_1^*} \Pr[\Pi(M_1^*, A^{\mathbf{p}}) = \mathrm{accept}] \le s$ by soundness of $\Pi$ on $\mathbf{p} \in \mathcal{P}_1$.

   Second, we show by backward induction on $t = 2R, 2R-1, \dots, 0$ that for all $\vec{h}_t = (h_{1,t}, \dots, h_{k,t})$,
   $$V_k(\vec{h}_t) = \prod_{i=1}^k V_1(h_{i,t}).$$
   - **Base case ($t = 2R$):** Since all terms are non-negative and the sum over $\vec{r}_A \in \mathcal{R}^k$ factors across coordinates $i = 1, \dots, k$,
     $$V_k(\vec{h}_{2R}) = \prod_{i=1}^k \left(\sum_{r_{A,i} \in \mathcal{R}} \mu(r_{A,i})\, C(r_{A,i}, h_{i,2R})\, \mathrm{Acc}(r_{A,i}, h_{i,2R})\right) = \prod_{i=1}^k V_1(h_{i,2R}).$$
   - **Even step ($t \to t+1$):** Because each $V_1(h_{i,t}, a_{i,t+1}) \ge 0$ depends only on $a_{i,t+1}$, maximization over the Cartesian product $\Gamma_{t+1}^k$ factors coordinatewise:
     $$V_k(\vec{h}_t) = \max_{\vec{a}_{t+1} \in \Gamma_{t+1}^k} \prod_{i=1}^k V_1(h_{i,t}, a_{i,t+1}) = \prod_{i=1}^k \max_{a_{i,t+1} \in \Gamma_{t+1}} V_1(h_{i,t}, a_{i,t+1}) = \prod_{i=1}^k V_1(h_{i,t}).$$
   - **Odd step ($t \to t+1$):** Summation over the Cartesian product $\Sigma_{t+1}^k$ likewise factors coordinatewise:
     $$V_k(\vec{h}_t) = \sum_{\vec{q}_{t+1} \in \Sigma_{t+1}^k} \prod_{i=1}^k V_1(h_{i,t}, q_{i,t+1}) = \prod_{i=1}^k \sum_{q_{i,t+1} \in \Sigma_{t+1}} V_1(h_{i,t}, q_{i,t+1}) = \prod_{i=1}^k V_1(h_{i,t}).$$

   Evaluating at $t = 0$ gives
   $$\Pr_{\vec{r}_A \sim \mu^{\otimes k}}\!\left[\bigwedge_{i=1}^k (W_i = 1)\right] \le V_k(\vec{\emptyset}) = \big(V_1(\emptyset)\big)^k \le s^k.$$
$\square$

---

### Step 3: Exponential Moment & KL/Pinsker Concentration (`Lemma 2`)

#### Lemma 2 (Threshold Concentration from Subset Product Bounds)
Let $W_1, \dots, W_m \in \{0, 1\}$ be any Bernoulli random variables satisfying $\Pr[\prod_{i \in S} W_i = 1] \le s^{|S|}$ for every subset $S \subseteq [m]$, where $s \in [0, 1)$. Then for every $\tau \in (s, 1]$,
$$\Pr\!\left[\sum_{i=1}^m W_i \ge \tau m\right] \le \exp\!\left(-m\, D(\tau \,\|\, s)\right) \le \exp\!\left(-2m(\tau - s)^2\right),$$
where $D(\tau \,\|\, s) := \tau \ln \frac{\tau}{s} + (1 - \tau) \ln \frac{1 - \tau}{1 - s}$ (with $0 \ln 0 := 0$ and $\ln \frac{1}{0} := +\infty$).

*Proof of Lemma 2.*
- If $s = 0$, then for every $i \in [m]$, taking $S = \{i\}$ gives $\Pr[W_i = 1] \le 0$. Since $\tau > 0$ and $m \ge 1$, $\Pr[\sum_{i=1}^m W_i \ge \tau m] \le \sum_{i=1}^m \Pr[W_i = 1] = 0$, whereas $e^{-2m\tau^2} > 0$.
- If $\tau = 1$, taking $S = [m]$ gives $\Pr[\sum_{i=1}^m W_i \ge m] = \Pr[\prod_{i=1}^m W_i = 1] \le s^m = \exp(-m D(1 \,\|\, s)) \le \exp(-2m(1 - s)^2)$.
- Now assume $0 < s < \tau < 1$, and set
  $$\alpha := \frac{\tau(1 - s)}{s(1 - \tau)} - 1 = \frac{\tau - s}{s(1 - \tau)} > 0.$$
  Expanding the polynomial identity $(1 + \alpha)^{\sum_{i=1}^m W_i} = \prod_{i=1}^m (1 + \alpha W_i) = \sum_{S \subseteq [m]} \alpha^{|S|} \prod_{i \in S} W_i$ and applying linearity of expectation together with Lemma 1 gives
  $$\mathbb{E}\!\left[(1 + \alpha)^{\sum_{i=1}^m W_i}\right] = \sum_{S \subseteq [m]} \alpha^{|S|} \Pr\!\left[\prod_{i \in S} W_i = 1\right] \le \sum_{S \subseteq [m]} \alpha^{|S|} s^{|S|} = (1 + \alpha s)^m.$$
  Since $1 + \alpha > 1$, Markov's inequality yields
  $$\Pr\!\left[\sum_{i=1}^m W_i \ge \tau m\right] = \Pr\!\left[(1 + \alpha)^{\sum_{i=1}^m W_i} \ge (1 + \alpha)^{\tau m}\right] \le \frac{(1 + \alpha s)^m}{(1 + \alpha)^{\tau m}}.$$
  Substituting $1 + \alpha s = \frac{1 - s}{1 - \tau}$ and $1 + \alpha = \frac{\tau(1 - s)}{s(1 - \tau)}$, we obtain
  $$\frac{1 + \alpha s}{(1 + \alpha)^\tau} = \left(\frac{s}{\tau}\right)^\tau \left(\frac{1 - s}{1 - \tau}\right)^{1 - \tau} = \exp\!\left(-D(\tau \,\|\, s)\right),$$
  so $\Pr[\sum_{i=1}^m W_i \ge \tau m] \le \exp(-m D(\tau \,\|\, s))$.

Finally, for $g(x) := D(x \,\|\, s) - 2(x - s)^2$ on $[s, 1)$, we have $g(s) = 0$, $g'(x) = \ln\frac{x(1 - s)}{s(1 - x)} - 4(x - s)$ with $g'(s) = 0$, and
$$g''(x) = \frac{1}{x(1 - x)} - 4 = \frac{(2x - 1)^2}{x(1 - x)} \ge 0 \qquad \forall x \in (0, 1).$$
Hence $D(\tau \,\|\, s) \ge 2(\tau - s)^2$ for all $0 < s < \tau \le 1$ (including $\tau = 1$ by continuity of $g$). $\square$

Applying Lemma 1 and Lemma 2 with $\tau = \frac{1 + \Delta_c + \Delta_s}{2}$ gives $\tau - s = \frac{\Delta_c - \Delta_s}{2} > 0$, so for $m = \lceil 2t / (\Delta_c - \Delta_s)^2 \rceil$,
$$\Pr\!\left[\sum_{i=1}^m W_i \ge \tau m\right] \le \exp\!\left(-2m(\tau - s)^2\right) = \exp\!\left(-\frac{m(\Delta_c - \Delta_s)^2}{2}\right) \le e^{-t} \le 2^{-t}.$$
This completes the proof of Theorem 1. $\blacksquare$

---

## 4. Zero-Knowledge Preservation and Multi-Prover Contrast

### Proposition 2 (Preservation of HVSZK under Parallel Repetition)
Let $\Pi = (M(\mathbf{p}), A^{\mathbf{p}})$ be a single-prover IP distribution verification protocol (`Definition 1.3`) that satisfies `(honest-verifier) statistical zero-knowledge` (`Definition 1.6`, `def:mip:distribution:zk`, `main.tex` L180–187) with simulator $S_1^{\mathbf{p}}$ using $q_S$ samples and view error $\varepsilon_1(\mathbf{p}) \le \varepsilon_{\mathrm{ZK}}$ (as in `Theorem 4.1` / `theo:nonuniformity`, where Polarization first yields completeness $1 - \varepsilon_{\mathrm{ZK}}$).
Then the $m$-fold parallel repetition $\Pi^{\otimes m}_{\tau}$ has an honest-verifier simulator $S_m^{\mathbf{p}}$ (running $m$ independent copies of $S_1^{\mathbf{p}}$) using $m q_S$ samples, $R$ rounds, and total variation distance at most $m \, \varepsilon_{\mathrm{ZK}}$ from the true parallel Arthur view on every $\mathbf{p} \in \mathcal{P}_0$.

*Proof.* Because the honest parallel protocol runs $m$ independent executions of $(M(\mathbf{p}), A^{\mathbf{p}})$, Arthur's true view in $\Pi^{\otimes m}_{\tau}$ is the $m$-fold product distribution $V_1(\mathbf{p})^{\otimes m}$ of single-copy views, while $S_m^{\mathbf{p}}$ outputs $S_1^{\mathbf{p}}(\cdot)^{\otimes m}$. By subadditivity of total variation distance for product distributions,
$$d_{\mathrm{TV}}\!\left(S_1^{\mathbf{p}}(\cdot)^{\otimes m},\, V_1(\mathbf{p})^{\otimes m}\right) \le m \, d_{\mathrm{TV}}\!\left(S_1^{\mathbf{p}}(\cdot),\, V_1(\mathbf{p})\right) \le m \, \varepsilon_{\mathrm{ZK}}.$$
Setting the single-copy ZK slack (e.g. via Polarization in `Theorem 4.1`) to $\varepsilon'_{\mathrm{ZK}} = \varepsilon_{\mathrm{ZK}} / m$ yields full HVSZK with error $\le \varepsilon_{\mathrm{ZK}}$ in $R$ rounds (instead of $O(mR)$ sequentially). $\square$

*(Remark: As `sec-nonuniformity.tex` L76 notes for sequential repetition, applying either sequential or parallel repetition directly to a constant-gap base protocol with completeness $c < 1$ without first polarizing loses HVSZK because a simulator ignorant of the exact completeness probability incurs $\Omega(m(1 - c))$ view divergence.)*

### Proposition 3 (Why Multi-Prover `MIP` ($\ell \ge 2$) Breaks the `AND`-Product Step)
The `AND`-product inequality $\Pr[\bigwedge_{i \in S} W_i = 1] \le s^{|S|}$ of Lemma 1 is **false** in the multi-prover distribution verification model (`Definition 1.4`, $\ell = 2$), even for $1$-round protocols and $|S| = 2$:
Let $\mathcal{P}_0 = \{(\mathbf{p}, \mathbf{q}) \in \Delta(\Omega)^2 : d_{\mathrm{TV}}(\mathbf{p}, \mathbf{q}) = 1\}$ and $\mathcal{P}_1 = \{(\mathbf{p}, \mathbf{p}) : \mathbf{p} \in \Delta(\Omega)\}$ on $|\Omega| \ge 2$. Define a $1$-round $2$-prover protocol $\Pi_{\mathrm{MIP}} = (M_1(\mathbf{p}), M_2(\mathbf{q}), A^{\mathbf{p},\mathbf{q}})$ parameterized by $\theta \in (0, 1)$ (say $\theta = \frac{1}{4}$) as follows: with probability $\theta$, $A$ executes the $1$-round farness primitive `Algorithm 4` (`algo:farness:basic`, which achieves completeness $\ge \frac{1}{2} + \frac{0 + 1}{4} = \frac{3}{4}$ on $\mathcal{P}_0$ and soundness $\le \frac{1}{2}$ on $\mathcal{P}_1$ per `Lemma 5.3`, `lemma:farness:basic`); with probability $1 - \theta$, $A$ ignores samples and runs Feige's $2$-prover game $G$ (sampling $x, y \in \{0, 1\}$ uniformly, sending $x$ to $M_1$ and $y$ to $M_2$, receiving $(j_1, a_1), (j_2, a_2) \in \{1, 2\} \times \{0, 1\}$, and accepting iff $j_1 = j_2$ and either $(j_1 = 1 \wedge a_1 = a_2 = x)$ or $(j_1 = 2 \wedge a_1 = a_2 = y)$).
- **Single copy:** Since $w(G) = \frac{1}{2}$ (every deterministic strategy pair $(f_1, f_2)$ wins on at most $2$ of the $4$ inputs $(x, y) \in \{0, 1\}^2$), $\Pi_{\mathrm{MIP}}$ achieves completeness $c \ge \theta \cdot \frac{3}{4} + (1 - \theta) \cdot \frac{1}{2} = \frac{1}{2} + \frac{\theta}{4} > \frac{1}{2}$ on $\mathcal{P}_0$ (e.g., $c \ge \frac{9}{16}$ for $\theta = \frac{1}{4}$) and exact soundness $s = \theta \cdot \frac{1}{2} + (1 - \theta) \cdot \frac{1}{2} = \frac{1}{2}$ on $\mathcal{P}_1$.
- **Two parallel copies (`AND`) on $(\mathbf{p}, \mathbf{p}) \in \mathcal{P}_1$:** Because Arthur tells each prover which sub-protocol each coordinate selected (`Algorithm 4` vs $G$), whenever both coordinates select $G$ (probability $(1 - \theta)^2$), the provers play $M_1^*((x_1, x_2)) = ((1, x_1), (2, x_1))$ and $M_2^*((y_1, y_2)) = ((1, y_2), (2, y_2))$ and win both coordinates simultaneously whenever $x_1 = y_2$ (probability $\frac{1}{2}$). Combined with winning probability $\frac{1}{4}$ on the remaining sub-events (e.g. guessing $b$ on `Algorithm 4`), the $2$-copy `AND` soundness satisfies
  $$\Pr[W_1 = 1 \wedge W_2 = 1] \ge \big(1 - (1 - \theta)^2\big) \cdot \frac{1}{4} + (1 - \theta)^2 \cdot \frac{1}{2} = \frac{1}{4} + \frac{(1 - \theta)^2}{4} > \frac{1}{4} = s^2$$
  (specifically $\frac{25}{64} > \frac{1}{4}$ at $\theta = \frac{1}{4}$).

Hence the elementary backward-induction `AND`-factorization proof of Theorem 1 is strictly a single-prover ($\ell = 1$) phenomenon, explaining both why **Open Problem 6** explicitly restricts parallel repetition via `Goldreich25` to the single-prover scenario and why `MIP` ($\ell \ge 2$) parallel repetition requires fundamentally different correlation/Raz-style machinery (and fails generically in black-box multi-round `MIP`). $\square$
