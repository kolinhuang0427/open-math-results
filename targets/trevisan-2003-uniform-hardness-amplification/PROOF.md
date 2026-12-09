# Uniform Hardness Amplification in $\mathrm{NP}$ from $1/\mathrm{poly}(n)$ to $1/2 - 1/n^{1/3 - \gamma}$

**Status label:** Written proof, internally audited (self-contained, exact-arithmetic mechanical checks passed; blind Pro adversarial audit PASS; Gate 3 novelty check PASS; not externally peer-reviewed).  
**Target:** `targets/trevisan-2003-uniform-hardness-amplification`  
**Primary Sources:** Luca Trevisan, *"List-Decoding Using the XOR Lemma"* (FOCS 2003) and *"On Uniform Amplification of Hardness in NP"* (STOC 2005, pp. 31–38, Theorem 1); Ryan O'Donnell, *"Hardness Amplification within NP"* (STOC 2002 / JCSS 69(1), 2004); Joshua Buresh-Oppenheim, Valentine Kabanets, and Rahul Santhanam, *"Uniform Hardness Amplification in NP via Monotone Codes"* (ECCC TR06-154, 2006); Russell Impagliazzo, Ragesh Jaiswal, Valentine Kabanets, and Avi Wigderson, *"Uniform Direct Product Theorems: Simplified, Optimized, and Derandomized"* (SIAM J. Comput. 39(4), 2010, pp. 1637–1665).  
**Attribution:** The optimal $\frac{1}{2} - \frac{1}{N^{1/3 - \gamma}}$ and $\frac{1}{2} - \frac{1}{N^{1/2 - \gamma}}$ exponents merge two concurrent independent discoveries in this campaign: (i) the noisy block-influence Efron–Stein rejection sampler, KL Data-Processing Regime II, and Round-1/Round-2 balancing-clause $\mathrm{Tribes}$ architecture of `attack-255` (`targets/odonnell-2002-np-hardness-amplification/notes/attempt-02.md`), and (ii) the independent KL-chain-rule $\mathrm{Tribes}$ list-decoding discovery, exact-integer dyadic recursive majority, exact dyadic/rational computability hardening (eliminating all transcendental Table-Maker's Dilemma and binary-coin sampling gaps), and self-contained pipeline of `attack-256` (archived in `notes/attempt-02-doob.md`).

---

## 1. Main Results and Proof Overview

### 1.1 Definitions

For a language $L \subseteq \{0, 1\}^*$, let $L_n : \{0, 1\}^n \to \{0, 1\}$ denote its characteristic function on inputs of length $n$ ($L_n(x) = 1 \iff x \in L$). Following Trevisan (STOC 2005, §3), a probabilistic polynomial-time ($\mathrm{BPP}$) algorithm $A$ *succeeds with probability at least $s(n)$ on $L$ at input length $n$* (equivalently, *errs on at most a $1 - s(n)$ fraction of inputs*) if
$$\Pr_{x \sim \{0, 1\}^n,\; r}\bigl[A(x; r) = L_n(x)\bigr] \ge s(n),$$
where $x$ is uniform on $\{0, 1\}^n$ and $r$ denotes $A$'s internal fair binary coins. A language $L \subseteq \{0, 1\}^*$ is *balanced* if $\Pr_{x \sim \{0,1\}^n}[x \in L] = \frac{1}{2}$ for all $n \ge 1$.

### 1.2 Main Theorems

**Theorem 1.1 (Unconditional Uniform $\mathrm{BPP}$ Amplification in $\mathrm{NP}$ to $\frac{1}{2} - \frac{1}{N^{1/3 - \gamma}}$ — No Balancedness Assumption).**  
*For every constant $\gamma \in (0, \frac{1}{3})$, the following holds. Suppose that for every language $L \in \mathrm{NP}$, there exists a probabilistic polynomial-time algorithm $A$ such that for all sufficiently large input lengths $N$,*
$$\Pr_{x \sim \{0, 1\}^N,\; r}\bigl[A(x; r) = L_N(x)\bigr] \ge \frac{1}{2} + \frac{1}{N^{1/3 - \gamma}}.$$
*Then for every language $L_0 \in \mathrm{NP}$ and every polynomial $p(n)$, there exists a probabilistic polynomial-time algorithm $B$ such that for all sufficiently large $n$,*
$$\Pr_{x \sim \{0, 1\}^n,\; r}\bigl[B(x; r) = (L_0)_n(x)\bigr] \ge 1 - \frac{1}{p(n)}.$$
*Equivalently (contrapositive): if there exist $L_0 \in \mathrm{NP}$ and a polynomial $p(n)$ such that no probabilistic polynomial-time algorithm decides $L_0$ with probability $\ge 1 - \frac{1}{p(n)}$ on all sufficiently large $n$, then for every constant $\gamma \in (0, \frac{1}{3})$ there exists $L \in \mathrm{NP}$ such that no probabilistic polynomial-time algorithm decides $L$ with probability $\ge \frac{1}{2} + \frac{1}{N^{1/3 - \gamma}}$ on all sufficiently large $N$.*

This exponentially improves Trevisan (STOC 2005) and Buresh-Oppenheim–Kabanets–Santhanam (2006) — both stalled at $\frac{1}{2} - \frac{1}{(\log N)^\alpha}$ — and matches O'Donnell (JCSS 2004)'s non-uniform unbalanced exponent $\frac{1}{2} - \frac{1}{N^{1/3 - \gamma}}$ completely uniformly without advice. For balanced $\mathrm{NP}$ languages, the same uniform engine matches O'Donnell (STOC 2002)'s non-uniform balanced exponent with polynomial ambiguity:

**Theorem 1.2 (Uniform $\mathrm{BPP}$ Amplification for Balanced $\mathrm{NP}$ to $\frac{1}{2} - \frac{1}{N^{1/2 - \gamma}}$ with $\mathrm{poly}(n)$ Ambiguity).**  
*For every constant $\gamma \in (0, \frac{1}{2})$, every polynomial $p(n)$, and every **balanced** language $L_0 \in \mathrm{NP}$, there exists a language $F \in \mathrm{NP}$ such that if a probabilistic polynomial-time algorithm $A$ decides $F$ with probability at least $\frac{1}{2} + \frac{1}{N^{1/2 - \gamma}}$ on all sufficiently large input lengths $N$, then there exists a probabilistic polynomial-time algorithm which, on input $1^n$, outputs a list of $\mathrm{poly}(n)$ deterministic circuits such that with probability at least $1 - 2^{-n}$, at least one circuit in the list agrees with $(L_0)_n$ on at least a $1 - \frac{1}{p(n)}$ fraction of inputs.*

**Remark 1.3 (Per-Input Two-Sided $\mathrm{BPP}$ Heuristics and One-Sided Error).**  
*Theorems 1.1 and 1.2 also hold under the per-input two-sided heuristic convention $\Pr_{x \sim \{0,1\}^N}[\Pr_r[A(x; r) = L_N(x)] \ge \frac{2}{3}] \ge \frac{1}{2} + \varepsilon$:*
1. *Repeating $A$ $O(\log(1/\varepsilon))$ times and taking majority boosts per-input confidence on all good inputs to $\ge 1 - \frac{\varepsilon}{2}$, giving joint success probability $\ge (\frac{1}{2} + \varepsilon)(1 - \frac{\varepsilon}{2}) = \frac{1}{2} + \frac{3}{4}\varepsilon - \frac{1}{2}\varepsilon^2 \ge \frac{1}{2} + \frac{\varepsilon}{2}$ (which is absorbed into an arbitrarily small shift in $\gamma$).*
2. *In Theorem 1.1, our final algorithm $B$ accepts only upon verifying a valid $\mathrm{NP}$ witness for $x \in L_0$, hence has zero false positives on $x \notin L_0$; applying Proposition 3.1b gives $\Pr_{x \sim \{0,1\}^n}[\Pr_r[B(x; r) = (L_0)_n(x)] \ge 1 - 2^{-n}] \ge 1 - \frac{1}{p(n)}$.*

### 1.3 Proof Overview

Previous uniform amplification proofs in $\mathrm{NP}$ (`Trevisan FOCS 2003 / STOC 2005`, `BKS 2006`) relied on an advice-efficient Impagliazzo hardcore lemma or brute-force monotone list-decoding costing $2^{\mathrm{poly}(1/\varepsilon)}$ time, capping $\varepsilon$ at $(\log n)^{-\Omega(1)}$. We bypass Impagliazzo's hardcore lemma altogether via direct **uniform approximate list-decoding of Ben-Or–Linial $\mathrm{Tribes}_{w, b} \circ f^{\otimes wb}$**:

1. **Noisy Block-Influence Efron–Stein Rejection Sampler (§2.1–2.3):** For $F_{\pm 1}(X) = 1 - 2 \prod_{u=1}^w (1 - y(\vec{x}^{(u)}))$ with $y(\vec{x}) = \bigwedge_{j=1}^b f(x_j)$, the standardized indicators $\psi_S$ concentrate almost all of $F_{\pm 1}$'s correlation with $a(X) = \mathbb{E}_s[2A(X; s) - 1]$ on degree $1 \le |S| \le D = O(\frac{\log(1/\varepsilon)}{\log\log(1/\varepsilon)})$. Applying the dyadic block-noise operator $T_\rho^{\mathrm{block}}$ with $\rho = 1 - \frac{1}{2 D_{\mathrm{pow}}}$ ($D_{\mathrm{pow}} = 2^{\lceil \log_2 D \rceil}$) forces the pointwise noisy block-influences $\Delta_u(X)$ to have **bounded total energy** $\mathbb{E}[\sum_u \Delta_u^2] \le 0.37 D_{\mathrm{pow}}$ while retaining **large satisfied-clause energy** $\mathbb{E}[\sum_u y(\vec{x}^{(u)}) \Delta_u^2] \ge \frac{\varepsilon^2}{4}$. Using an exact-dyadic empirical estimator $\widetilde{W}_u/4$ for $\Delta_u^2/4$ defines a black-box rejection sampler $\mathcal{S}_1$ producing a distribution $\mathcal{D}$ on $V^b$ that hits $E_1 := (f^{-1}(1))^b$ with probability $\gamma \ge \frac{\varepsilon^2}{3 D_{\mathrm{pow}}}$ and satisfies tight KL bounds $D_{\mathrm{KL}}(\mathcal{D}' \,\|\, U_{f^{-1}(1)}^b) \le 2\log_2(1/\varepsilon) + 5$ and $D_{\mathrm{KL}}(\mathcal{D}' \,\|\, \mathcal{D}) \le \log_2(3 D_{\mathrm{pow}} / \varepsilon^2)$ for $\mathcal{D}' := (\mathcal{D} \mid E_1)$.
2. **KL Chain Rule $\to$ Two Regimes (§2.4):** The conditional density ratio $h_{\vec{y}, r}(x) = q_r(\vec{y}, x) / q_{r-1}(\vec{y})$ of $\mathcal{D}_r(\cdot \mid Z_{<r} = \vec{y})$ is estimable using only black-box probes to $A$, with the unknown acceptance probability $P_{\mathrm{acc}}$ cancelling identically.
   - **Regime I** ($b = C \log_2(1/\varepsilon)$ for large $C$): Pinsker's inequality yields a $\mathrm{poly}(m, 1/\varepsilon)$-size list containing a $(1 - \delta_0)$-approximator to $f$.
   - **Regime II** (optimal width $b = \lceil (2 + \kappa)\log_2(1/\varepsilon) \rceil$ for $\kappa \in (0, \frac{1}{4}]$): Data Processing Inequality + random thresholding yields a $\mathrm{poly}(m, 1/\varepsilon)$-size list containing a $(\frac{1}{2} + \eta_\kappa)$-approximator to $f$ for a positive constant $\eta_\kappa = \Omega_\kappa(1)$.
3. **Round 1 $\to$ Round 2 Composition and Self-Contained Pipeline (§3–§4):** Starting from arbitrary $L_0 \in \mathrm{NP}$, we chain `[BDCGL92]` search-to-decision (§3.1), balancing padding (§3.2), exact-integer dyadic recursive majority (§3.3) reaching constant hardness $\delta_1 = 2^{-338}$, a second padding to bias $O(m^{-(1 - \gamma/6)})$, **Round 1** (constant-width $\mathrm{Tribes}$ augmented with an exact rational balancing clause $\lambda^* \in [0, 1)$, boosting hardness to $\frac{1}{2} - \eta_\kappa$ while keeping linear input blowup and bias $O(M_1^{-(1 - \gamma/6)})$), and **Round 2** (exact-integer plain $\mathrm{Tribes}_{s(b_2), b_2}$ of optimal width $b_2 \approx (2 + \frac{\gamma}{4})(1 - \frac{\gamma}{3})\log_2 M_1$), achieving final length $N = \widetilde{O}(M_1^{3 - 5\gamma/12})$ and advantage $N^{-(1/3 - \gamma)}$. Polynomial list ambiguity is eliminated at the end via $\mathrm{NP}$ witness checking.

---

## 2. Core Engine: Uniform Approximate List-Decoding of $\mathrm{Tribes}_{w, b}$

Throughout Section 2, let $V := \{0, 1\}^m$ ($m \ge 1$) with uniform distribution $U_m$, let $f : V \to \{0, 1\}$ have acceptance probability $p_1 := \Pr_{x \sim U_m}[f(x) = 1] = \frac{1}{2} + \eta_f$, and let $U_{f^{-1}(1)}$ denote the uniform distribution on $f^{-1}(1)$. All KL divergences use base-$2$ logarithms:
$$D_{\mathrm{KL}}(\nu \,\|\, \mu) := \sum_{z \in \mathrm{supp}(\nu)} \nu(z) \log_2 \frac{\nu(z)}{\mu(z)}, \qquad \mathrm{TV}(\nu, \mu) := \frac{1}{2}\sum_z |\nu(z) - \mu(z)|.$$
Recall Pinsker's inequality $\mathrm{TV}(\nu, \mu) \le \sqrt{\frac{\ln 2}{2}\, D_{\mathrm{KL}}(\nu \,\|\, \mu)}$ and the Data Processing Inequality (DPI): for any event $E$, $D_{\mathrm{KL}}(\mathrm{Ber}(\nu(E)) \,\|\, \mathrm{Ber}(\mu(E))) \le D_{\mathrm{KL}}(\nu \,\|\, \mu)$.

For $b, w \in \mathbb{N}$, set $\Omega := V^b$ and define $F : \Omega^w \to \{0, 1\}$ on $X = (\vec{x}^{(1)}, \dots, \vec{x}^{(w)}) \in \Omega^w$ by
$$F(X) := \bigvee_{u=1}^w \bigwedge_{j=1}^b f\bigl(x_j^{(u)}\bigr), \qquad F_{\pm 1}(X) := 2 F(X) - 1 \in \{-1, +1\}.$$
For each clause $\vec{x} = (x_1, \dots, x_b) \in \Omega$, write $y(\vec{x}) := \bigwedge_{j=1}^b f(x_j) \in \{0, 1\}$ and $p := \Pr_{\vec{x} \sim \Omega}[y(\vec{x}) = 1] = p_1^b$.

Suppose a probabilistic algorithm $A$ running in time $T_A$ (taking input $X \in \Omega^w$ and internal binary coins $s$) satisfies
$$\Pr_{X \sim \Omega^w,\; s}\bigl[A(X; s) = F(X)\bigr] \ge \frac{1}{2} + \varepsilon, \qquad \varepsilon \in \left(0, \frac{1}{10}\right].$$
Writing $A_{\pm 1}(X; s) := 2 A(X; s) - 1 \in \{-1, +1\}$ and $a(X) := \mathbb{E}_s[A_{\pm 1}(X; s)] \in [-1, +1]$, we have $\mathbb{E}_{X \sim \Omega^w}[a(X) F_{\pm 1}(X)] \ge 2\varepsilon$.

### 2.1 Exact-Rational Clause Count $s(b)$ and Near-Balance Bounds

To eliminate all transcendental-arithmetic rounding ambiguity (Table-Maker's Dilemma) in our $\mathrm{NP}$ language definitions, define for every integer $b \ge 1$ the exact truncated series floor:
$$s(b) := \left\lfloor 2^b \sum_{j=1}^{2b} \frac{1}{j \cdot 2^j} \right\rfloor.$$

**Proposition 2.0 (Computability and Near-Balance Bounds).**  
1. *For every integer $b \ge 1$, $s(b)$ is deterministically computable in $\mathrm{poly}(b)$ bit operations, and satisfies $(\ln 2) 2^b - 1 - 2^{-b} < s(b) \le (\ln 2) 2^b$.*
2. *Let $\varepsilon \in (0, \frac{1}{10}]$, $b \ge 10$, and suppose $w \in \mathbb{N}$ satisfies $(\ln 2) 2^b - 2 \le w \le (\ln 2) 2^b$ (which holds for $w = s(b)$ and for Round 1's $w_1$ in §4.1). Assume the **near-balance conditions**:*
   $$|\eta_f| \le \frac{\varepsilon}{1000 b}, \qquad 2^{-b} \le \frac{\varepsilon}{200}. \tag{2.1}$$
   *Then $p = p_1^b$ satisfies:*
   - *(a) $2^{-b}\bigl(1 - \frac{\varepsilon}{500}\bigr) \le p \le 2^{-b}\bigl(1 + \frac{\varepsilon}{200}\bigr)$ and $p \le \frac{1}{200}$;*
   - *(b) $w p \in \bigl[\frac{68}{100}, \frac{71}{100}\bigr]$ and $\frac{w p}{1 - p} \le \frac{72}{100}$;*
   - *(c) $\bigl|\mathbb{E}[F_{\pm 1}(X)]\bigr| = \bigl|1 - 2(1 - p)^w\bigr| \le \frac{\varepsilon}{10}$.*

*Proof.*  
(1) Let $L_b := \mathrm{lcm}(1, \dots, 2b) \cdot 2^{2b} \le (2b)^{2b} 2^{2b}$. Computing $N_b = \sum_{j=1}^{2b} \frac{L_b}{j \cdot 2^j}$ and $\lfloor (2^b N_b) / L_b \rfloor = s(b)$ takes $\mathrm{poly}(b)$ bit operations. Since $0 < \ln 2 - \sum_{j=1}^{2b} \frac{1}{j \cdot 2^j} = \sum_{j > 2b} \frac{1}{j \cdot 2^j} < \frac{1}{(2b+1) 2^{2b}} < 2^{-2b}$, multiplying by $2^b$ and flooring yields $(\ln 2) 2^b - 1 - 2^{-b} < s(b) \le (\ln 2) 2^b$.

(2) Since $2 b |\eta_f| \le \frac{\varepsilon}{500} \le \frac{1}{5000}$, Bernoulli's inequality and $e^u \le 1 + 2u$ ($u \in [0, 1]$) give
$$1 - \frac{\varepsilon}{500} \le (1 - 2|\eta_f|)^b \le (1 + 2\eta_f)^b \le e^{2 b |\eta_f|} \le 1 + \frac{\varepsilon}{250} < 1 + \frac{\varepsilon}{200},$$
proving (a) (and $p \le 2^{-10}(1 + \frac{1}{2000}) < \frac{1}{200}$). For (b), since $2 \cdot 2^{-b} \le \frac{\varepsilon}{100} \le \frac{1}{1000}$,
$$w p \le (\ln 2)\!\left(1 + \frac{\varepsilon}{200}\right) < 0.694 < \frac{71}{100}, \qquad w p \ge \left(\ln 2 - \frac{\varepsilon}{100}\right)\!\left(1 - \frac{\varepsilon}{500}\right) \ge \ln 2 - \frac{6\varepsilon}{500} > 0.691 > \frac{68}{100},$$
and $\frac{wp}{1-p} \le \frac{0.694}{199/200} < 0.698 < \frac{72}{100}$. For (c), using $e^{-p - p^2} \le 1 - p \le e^{-p}$:
- Upper bound: $(1 - p)^w \le e^{-w p} \le \frac{1}{2} e^{6\varepsilon/500} \le \frac{1}{2}\!\left(1 + \frac{12\varepsilon}{500}\right) = \frac{1}{2} + 0.012\varepsilon$.
- Lower bound: $w p^2 \le 0.71 \cdot 2 \cdot 2^{-b} \le \frac{1.42 \varepsilon}{200} < 0.008\varepsilon$ and $w p \le \ln 2 + \frac{\varepsilon}{200} < \ln 2 + 0.005\varepsilon$, so $(1 - p)^w \ge e^{-w(p + p^2)} \ge \frac{1}{2} e^{-0.013\varepsilon} \ge \frac{1}{2} - 0.007\varepsilon$.
Thus $|1 - 2(1 - p)^w| \le 0.024\varepsilon < \frac{\varepsilon}{10}$. $\square$

---

### 2.2 Lemmas 2.1 and 2.2: Efron–Stein Spectral Concentration & Dyadic Noisy Block-Influence

Define the standardized clause indicator $\psi(\vec{x}) := \frac{y(\vec{x}) - p}{\sqrt{p(1 - p)}}$ (so $\mathbb{E}[\psi] = 0$, $\mathbb{E}[\psi^2] = 1$), and for each $S \subseteq [w]$ set $\psi_S(X) := \prod_{u \in S} \psi(\vec{x}^{(u)})$. Then $\{\psi_S\}_{S \subseteq [w]}$ is an orthonormal system in $L^2(\Omega^w)$.

**Lemma 2.1 (Low-Degree Efron–Stein Spectral Concentration of $\mathrm{Tribes}_{w, b}$).**  
*Under (2.1), let $D \ge 2$ be the smallest integer satisfying the exact rational inequality*
$$\frac{8}{5} \cdot \left(\frac{18}{25}\right)^{D+1} \cdot \frac{1}{(D+1)!} \le \frac{\varepsilon^2}{4}. \tag{2.2}$$
*(Note $D = O\bigl(\frac{\log(1/\varepsilon)}{\log\log(1/\varepsilon)}\bigr)$ and $D$ is deterministically computable in $O(D^2 \log D)$ bit operations given a rational $\varepsilon$.) Then*
$$\sum_{1 \le |S| \le D} \langle a, \psi_S \rangle^2 \ge \varepsilon^2.$$

*Proof.*  
Since $1 - y(\vec{x}) = (1 - p)\bigl(1 - \sqrt{\frac{p}{1 - p}}\,\psi(\vec{x})\bigr)$, expanding $F_{\pm 1}(X) = 1 - 2 \prod_{u=1}^w (1 - y(\vec{x}^{(u)}))$ gives the exact orthonormal expansion
$$F_{\pm 1}(X) = \bigl(1 - 2(1 - p)^w\bigr) - 2(1 - p)^w \sum_{\emptyset \ne S \subseteq [w]} \left(-\sqrt{\frac{p}{1 - p}}\right)^{|S|} \psi_S(X).$$
Hence $\langle F_{\pm 1}, \psi_S \rangle^2 = 4(1 - p)^{2w} \bigl(\frac{p}{1 - p}\bigr)^{|S|}$ for every $S \ne \emptyset$. By Proposition 2.0(2b), $4(1 - p)^{2w} \le 4 e^{-2 w p} \le 4 e^{-1.36} < 1.03 < \frac{21}{20}$ and $\frac{w p}{1 - p} \le \frac{18}{25} = 0.72$, so for $D \ge 2$:
$$\sum_{|S| > D} \langle F_{\pm 1}, \psi_S \rangle^2 = 4(1 - p)^{2w} \sum_{d = D+1}^w \binom{w}{d} \left(\frac{p}{1 - p}\right)^d \le \frac{21}{20} \sum_{d = D+1}^\infty \frac{(18/25)^d}{d!} \le \frac{21}{20} \cdot \frac{1}{1 - \frac{18}{25 \cdot 4}} \cdot \frac{(18/25)^{D+1}}{(D+1)!} < \frac{8}{5} \cdot \frac{(18/25)^{D+1}}{(D+1)!} \le \frac{\varepsilon^2}{4}.$$
By Cauchy–Schwarz and $\|a\|_2 \le 1$, $\bigl|\sum_{|S| > D} \langle a, \psi_S \rangle \langle F_{\pm 1}, \psi_S \rangle\bigr| \le \frac{\varepsilon}{2}$, while Proposition 2.0(2c) gives $|\langle a, \psi_\emptyset \rangle \langle F_{\pm 1}, \psi_\emptyset \rangle| \le \frac{\varepsilon}{10}$. Therefore,
$$\sum_{1 \le |S| \le D} \langle a, \psi_S \rangle \langle F_{\pm 1}, \psi_S \rangle \ge 2\varepsilon - \frac{\varepsilon}{2} - \frac{\varepsilon}{10} = \frac{7}{5}\varepsilon > \varepsilon.$$
Applying Cauchy–Schwarz again with $\sum_S \langle F_{\pm 1}, \psi_S \rangle^2 = \|F_{\pm 1}\|_2^2 = 1$ yields $\sum_{1 \le |S| \le D} \langle a, \psi_S \rangle^2 \ge \varepsilon^2$. $\square$

---

Now let $a(X) = \sum_{S \subseteq [w]} a^{=S}(X)$ be the unique Efron–Stein decomposition of $a \in L^2(\Omega^w)$ ($a^{=S}$ depends only on $\{\vec{x}^{(u)} : u \in S\}$, $\mathbb{E}_{\vec{x}^{(u)}}[a^{=S}] = 0$ for all $u \in S$, and the $a^{=S}$ are mutually orthogonal).

To ensure exact binary-coin sampling with zero rounding error, define the power-of-$2$ parameter
$$D_{\mathrm{pow}} := 2^{\lceil \log_2 D \rceil} \in [D, 2D), \qquad \rho := 1 - \frac{1}{2 D_{\mathrm{pow}}} \in \left[\frac{3}{4}, 1\right).$$
Define the block noise operator $(T_\rho^{\mathrm{block}} a)(X) := \mathbb{E}_{X' \sim N_\rho^{\mathrm{block}}(X)}[a(X')] = \sum_{S \subseteq [w]} \rho^{|S|} a^{=S}(X)$, where $X' \sim N_\rho^{\mathrm{block}}(X)$ independently keeps $\vec{x}'^{(u)} = \vec{x}^{(u)}$ with probability $\rho$ and draws $\vec{x}'^{(u)} \sim \Omega$ uniformly with probability $1 - \rho = \frac{1}{2 D_{\mathrm{pow}}}$ (exact using $\lceil \log_2 D \rceil + 1$ fair binary coins). For each $u \in [w]$ and $X \in \Omega^w$, define the **pointwise noisy block-influence**:
$$\Delta_u(X) := (T_\rho^{\mathrm{block}} a)(X) - \mathbb{E}_{\tilde{\vec{x}} \sim \Omega}\bigl[(T_\rho^{\mathrm{block}} a)(X_{-u}, \tilde{\vec{x}})\bigr] = \sum_{S \ni u} \rho^{|S|} a^{=S}(X).$$
Because resampling $\tilde{\vec{x}} \sim \Omega$ leaves $N_\rho(\tilde{\vec{x}})$ uniform on $\Omega$, we have the exact identity
$$\Delta_u(X) = \rho \, \mathbb{E}_{X'_{-u} \sim N_\rho^{\mathrm{block}}(X_{-u}),\; \tilde{\vec{x}} \sim \Omega}\bigl[a(X'_{-u}, \vec{x}^{(u)}) - a(X'_{-u}, \tilde{\vec{x}})\bigr] \in [-2, 2]. \tag{2.3}$$

**Lemma 2.2 (Dyadic Noisy Block-Influence Energy Concentration).**  
*Under (2.1),*
1. *(Total energy upper bound)* $\mathbb{E}_{X \sim \Omega^w}\!\left[\sum_{u=1}^w \Delta_u(X)^2\right] \le \frac{D_{\mathrm{pow}}}{e} < \frac{37}{100} D_{\mathrm{pow}}$.
2. *(Satisfied-clause energy lower bound)* $\mathbb{E}_{X \sim \Omega^w}\!\left[\sum_{u=1}^w y(\vec{x}^{(u)}) \, \Delta_u(X)^2\right] \ge \frac{\varepsilon^2}{4}$.

*Proof.*  
(1) By Efron–Stein orthogonality, $\mathbb{E}_X[\sum_{u=1}^w \Delta_u(X)^2] = \sum_{S \subseteq [w]} |S| \rho^{2|S|} \|a^{=S}\|_2^2$. For every $x \ge 0$ and $\rho \in (0, 1)$, $x \rho^{2x} \le \frac{1}{2 e \ln(1/\rho)} \le \frac{1}{2 e (1 - \rho)} = \frac{D_{\mathrm{pow}}}{e} < \frac{37}{100} D_{\mathrm{pow}}$ (as $\ln(1/\rho) > 1 - \rho$). Summing with $\sum_S \|a^{=S}\|_2^2 = \|a\|_2^2 \le 1$ proves (1).

(2) Fix $u \in [w]$ and $X_{-u} \in \Omega^{w-1}$. Since $\mathbb{E}_{\vec{x}^{(u)}}[\Delta_u(X)] = 0$,
$$g_u(X_{-u}) := \mathbb{E}_{\vec{x}^{(u)}}\bigl[\Delta_u(X) \psi(\vec{x}^{(u)})\bigr] = \frac{\mathbb{E}_{\vec{x}^{(u)}}[\Delta_u(X) y(\vec{x}^{(u)})]}{\sqrt{p(1 - p)}}.$$
Since $y(\vec{x}^{(u)}) \in \{0, 1\}$, Cauchy–Schwarz gives $\bigl(\mathbb{E}_{\vec{x}^{(u)}}[\Delta_u y]\bigr)^2 \le \mathbb{E}_{\vec{x}^{(u)}}[y] \cdot \mathbb{E}_{\vec{x}^{(u)}}[y \Delta_u^2] = p \, \mathbb{E}_{\vec{x}^{(u)}}[y \Delta_u^2]$, so $\mathbb{E}_{\vec{x}^{(u)}}[y \Delta_u^2] \ge (1 - p) g_u(X_{-u})^2$. Taking $\mathbb{E}_{X_{-u}}$ and applying Bessel's inequality to the orthonormal system $\{\psi_{S \setminus \{u\}}\}_{S \ni u}$ in $L^2(\Omega^{w-1})$ yields
$$\mathbb{E}_{X_{-u}}[g_u(X_{-u})^2] \ge \sum_{S \ni u} \langle g_u, \psi_{S \setminus \{u\}} \rangle^2 = \sum_{S \ni u} \langle \Delta_u, \psi_S \rangle^2 = \sum_{S \ni u} \rho^{2|S|} \langle a, \psi_S \rangle^2,$$
where the last equality holds because $\psi_S$ is orthogonal to $a^{=T}$ for every $T \ne S$. Summing over $u \in [w]$ and using $D_{\mathrm{pow}} \ge D \ge 2 \implies \rho^{2D} = (1 - \frac{1}{2 D_{\mathrm{pow}}})^{2D} \ge (1 - \frac{1}{2D})^{2D} \ge (\frac{3}{4})^4 = \frac{81}{256}$, $1 - p \ge \frac{199}{200}$, and Lemma 2.1:
$$\mathbb{E}_X\!\left[\sum_{u=1}^w y(\vec{x}^{(u)}) \Delta_u(X)^2\right] \ge (1 - p) \sum_{1 \le |S| \le D} |S| \rho^{2|S|} \langle a, \psi_S \rangle^2 \ge \frac{199}{200} \cdot \frac{81}{256} \cdot \varepsilon^2 > \frac{\varepsilon^2}{4}. \quad \square$$

---

### 2.3 Lemma 2.3: Exact-Dyadic Black-Box Rejection Sampler $\mathcal{S}_1$ and KL Bounds

For any fixed $(X, u) \in \Omega^w \times [w]$, define a single-sample unbiased estimator $Y_u(X)$ of $\Delta_u(X)^2$ using $4$ calls to $A$:
- Draw two independent pairs $(X'_{-u}, \tilde{\vec{x}}'), (X''_{-u}, \tilde{\vec{x}}'') \sim N_\rho^{\mathrm{block}}(X_{-u}) \times \Omega$ and four independent coin strings $s'_1, s'_2, s''_1, s''_2$ for $A$.
- Output $Y_u := \rho^2 \bigl(A_{\pm 1}(X'_{-u}, \vec{x}^{(u)}; s'_1) - A_{\pm 1}(X'_{-u}, \tilde{\vec{x}}'; s'_2)\bigr)\bigl(A_{\pm 1}(X''_{-u}, \vec{x}^{(u)}; s''_1) - A_{\pm 1}(X''_{-u}, \tilde{\vec{x}}''; s''_2)\bigr) \in [-4, 4]$.

By (2.3) and independence of the two factors, $\mathbb{E}[Y_u \mid X, u] = \Delta_u(X)^2$. Define the exact rational tolerance and **exact power-of-$2$** sample count:
$$\tau := \min\!\left(\frac{D_{\mathrm{pow}}}{20 w},\; \frac{\varepsilon^2}{40}\right), \qquad S_{\mathrm{est}} := 2^{\left\lceil \log_2 \left(\frac{32 \lceil \log_2(400 w / \varepsilon^2) \rceil}{\tau^2}\right) \right\rceil} = \mathrm{poly}(w, 1/\varepsilon).$$
Let $\widehat{W}_u(X; \xi) := \frac{1}{S_{\mathrm{est}}} \sum_{j=1}^{S_{\mathrm{est}}} Y_{u, j}$ (averaged over $S_{\mathrm{est}}$ independent draws with combined fair coins $\xi$) and clamp $\widetilde{W}_u(X; \xi) := \min(4, \max(0, \widehat{W}_u(X; \xi))) \in [0, 4]$.

*Exact dyadic sampling check:* Because $A_{\pm 1} \in \{-1, +1\}$ and $\rho = \frac{2 D_{\mathrm{pow}} - 1}{2 D_{\mathrm{pow}}}$, each $Y_{u, j}$ is an integer multiple of $\frac{1}{4 D_{\mathrm{pow}}^2}$, and since $S_{\mathrm{est}}$ is a power of $2$, $\widetilde{W}_u(X; \xi) / 4 \in [0, 1]$ is an **exact dyadic rational** with denominator $16 D_{\mathrm{pow}}^2 S_{\mathrm{est}}$. Thus accepting with probability $\widetilde{W}_u(X; \xi) / 4$ is implemented **exactly** using $\log_2(16 D_{\mathrm{pow}}^2 S_{\mathrm{est}})$ fair binary coins.

By Hoeffding's inequality on $[-4, 4]$ (range width $8$, so $2 / 8^2 = 1/32$) and $\lceil \log_2 z \rceil > \ln z$:
$$\Pr_\xi\bigl[|\widetilde{W}_u(X; \xi) - \Delta_u(X)^2| > \tau\bigr] \le \Pr_\xi\bigl[|\widehat{W}_u(X; \xi) - \Delta_u(X)^2| > \tau\bigr] \le 2 \exp\!\left(-\frac{S_{\mathrm{est}} \tau^2}{32}\right) \le \frac{\varepsilon^2}{200 w}.$$
Since $|\widetilde{W}_u - \Delta_u^2| \le 4$ always, $|\mathbb{E}_\xi[\widetilde{W}_u(X; \xi)] - \Delta_u(X)^2| \le \tau + 4 \cdot \frac{\varepsilon^2}{200 w} = \tau + \frac{\varepsilon^2}{50 w}$ for every $(X, u)$.

Define the **single-trial rejection sampler $\mathcal{S}_1$**: sample $X \sim \Omega^w$, $u \sim \mathrm{Unif}([w])$, and fair coins $\xi$; accept with exact dyadic probability $\widetilde{W}_u(X; \xi) / 4$ and output $Z := \vec{x}^{(u)} \in V^b$. *(Implementation remark for binary-coin Turing machines: let $R_{\max} = \mathrm{poly}(m, w, 1/\varepsilon)$ be the deterministic upper bound on the total number of uniform draws from non-power-of-$2$ sets $[M]$ — here $[w]$ and $[b]$ — made by the standalone algorithm in Theorem 2.5a or 2.5c. Each such draw is realized by $10 m + 2\lceil \log_2 R_{\max} \rceil$ rounds of rejection sampling from $\{0, 1\}^{\lceil \log_2 M \rceil}$, failing with probability $\le 2^{-10 m} R_{\max}^{-2}$ per draw, hence $< 2^{-4 m}$ across all at most $R_{\max}$ draws; conditioned on not aborting, every draw is **exact** uniform on $[M]$. We absorb this $2^{-4 m}$ abort probability into the final $2^{-m}$ failure bound below.)*

Let $\mathcal{D}$ be the law of $Z \in V^b$ conditioned on $\mathcal{S}_1$ accepting, let $E_1 := (f^{-1}(1))^b \subseteq V^b$, and let $\mathcal{D}' := (\mathcal{D} \mid E_1)$.

**Lemma 2.3 (Exact Density and KL Divergence Properties of $\mathcal{S}_1$).**  
*Let $P_{\mathrm{acc}} := \Pr[\mathcal{S}_1 \text{ accepts}]$ and $P_{\mathrm{good}} := \Pr[\mathcal{S}_1 \text{ accepts and } Z \in E_1]$. Under (2.1):*
1. $\frac{\varepsilon^2}{20 w} \le P_{\mathrm{good}} \le P_{\mathrm{acc}} \le \frac{12 D_{\mathrm{pow}}}{100 w}$, *and hence* $\gamma := \Pr_{\mathcal{D}}[E_1] = \frac{P_{\mathrm{good}}}{P_{\mathrm{acc}}} \ge \frac{\varepsilon^2}{3 D_{\mathrm{pow}}} =: \gamma_0$.
2. *For every $\vec{z} \in V^b$, setting $q(\vec{z}) := \mathbb{E}_{u \sim [w],\; X_{-u} \sim \Omega^{w-1},\; \xi}\bigl[\widetilde{W}_u((X_{-u}, \vec{z}); \xi) / 4\bigr] \in [0, 1]$ (where $(X_{-u}, \vec{z})$ places $\vec{z}$ at coordinate $u$),*
   $$\mathcal{D}(\vec{z}) = \frac{q(\vec{z})}{P_{\mathrm{acc}}} \cdot 2^{-mb} \le \frac{1}{P_{\mathrm{acc}}} \cdot 2^{-mb}.$$
3. *Both KL divergences (in base-$2$ bits) satisfy:*
   $$D_{\mathrm{KL}}\bigl(\mathcal{D}' \,\|\, U_{f^{-1}(1)}^b\bigr) \le 2 \log_2(1/\varepsilon) + 5, \qquad D_{\mathrm{KL}}\bigl(\mathcal{D}' \,\|\, \mathcal{D}\bigr) = \log_2\frac{1}{\gamma} \le \log_2\!\left(\frac{3 D_{\mathrm{pow}}}{\varepsilon^2}\right).$$

*Proof.*  
(1) By Lemma 2.2 and the Hoeffding expectation bound (using $D_{\mathrm{pow}} \ge 2 \implies \frac{\varepsilon^2}{50} < 0.01 D_{\mathrm{pow}}$ and $w p \le 0.71$):
$$P_{\mathrm{acc}} = \frac{1}{4 w} \mathbb{E}_X\!\left[\sum_{u=1}^w \mathbb{E}_\xi[\widetilde{W}_u]\right] \le \frac{0.37 D_{\mathrm{pow}} + 0.05 D_{\mathrm{pow}} + 0.01 D_{\mathrm{pow}}}{4 w} < \frac{0.12 D_{\mathrm{pow}}}{w},$$
$$P_{\mathrm{good}} = \frac{1}{4 w} \mathbb{E}_X\!\left[\sum_{u=1}^w y(\vec{x}^{(u)}) \mathbb{E}_\xi[\widetilde{W}_u]\right] \ge \frac{0.25 \varepsilon^2 - 0.71(\frac{\varepsilon^2}{40} + \frac{\varepsilon^2}{50})}{4 w} > \frac{0.21 \varepsilon^2}{4 w} > \frac{\varepsilon^2}{20 w}.$$
Dividing gives $\gamma = \frac{P_{\mathrm{good}}}{P_{\mathrm{acc}}} > \frac{\varepsilon^2}{2.4 D_{\mathrm{pow}}} > \frac{\varepsilon^2}{3 D_{\mathrm{pow}}}$.

(2) Conditioned on $u \in [w]$, $\vec{x}^{(u)}$ is uniform on $V^b$ and independent of $X_{-u}$; averaging over $u \sim [w]$ gives $\Pr[\mathcal{S}_1 \text{ accepts and } Z = \vec{z}] = 2^{-mb} q(\vec{z})$, so $\mathcal{D}(\vec{z}) = \frac{q(\vec{z})}{P_{\mathrm{acc}}} 2^{-mb}$.

(3) For every $\vec{z} \in E_1$, $\mathcal{D}'(\vec{z}) = \frac{\mathcal{D}(\vec{z})}{\gamma} = \frac{q(\vec{z})}{P_{\mathrm{good}}} 2^{-mb} \le \frac{2^{-mb}}{P_{\mathrm{good}}}$, whereas $U_{f^{-1}(1)}^b(\vec{z}) = p_1^{-b} 2^{-mb}$. Since $p_1^b \le 2^{-b} e^{2 b |\eta_f|} \le 2^{-b + 4 b |\eta_f|}$, $4 b |\eta_f| \le 1$, and $w \le (\ln 2) 2^b$,
$$D_{\mathrm{KL}}\bigl(\mathcal{D}' \,\|\, U_{f^{-1}(1)}^b\bigr) \le \log_2\!\left(\frac{p_1^b}{P_{\mathrm{good}}}\right) \le \log_2\!\left(\frac{20 w}{\varepsilon^2}\right) - b + 4 b |\eta_f| \le \log_2(20 \ln 2) + 2 \log_2(1/\varepsilon) + 1 < 2 \log_2(1/\varepsilon) + 5.$$
Finally, $\frac{\mathcal{D}'(\vec{z})}{\mathcal{D}(\vec{z})} = \frac{1}{\gamma}$ identically on $E_1$, so $D_{\mathrm{KL}}(\mathcal{D}' \,\|\, \mathcal{D}) = \log_2(1/\gamma) \le \log_2(3 D_{\mathrm{pow}} / \varepsilon^2)$. $\square$

---

### 2.4 Lemma 2.4 & Theorems 2.5a / 2.5c: KL Chain Rule $\to$ Regimes I and II

For each $r \in \{1, \dots, b\}$, $\vec{y} \in V^{r-1}$, and $x \in V$, define the marginal probe expectations
$$q_r(\vec{y}, x) := \mathbb{E}_{\vec{w} \sim V^{b - r}}\bigl[q(\vec{y}, x, \vec{w})\bigr] \in [0, 1], \qquad q_{r-1}(\vec{y}) := \mathbb{E}_{x \sim V}\bigl[q_r(\vec{y}, x)\bigr] \in [0, 1].$$
Notice that a single unbiased probe for $q_r(\vec{y}, x)$ samples $\vec{w} \sim V^{b-r}$, $u \sim [w]$, $X_{-u} \sim \Omega^{w-1}$, and $\xi$, and outputs $\widetilde{W}_u((X_{-u}, (\vec{y}, x, \vec{w})); \xi) / 4 \in [0, 1]$ — using **only** black-box access to $A$ and **no** access to $f$, $p_1$, or $P_{\mathrm{acc}}$. Moreover, the unknown normalization $P_{\mathrm{acc}}$ cancels identically in the conditional density ratio of $\mathcal{D}_r(\cdot \mid Z_{<r} = \vec{y})$ relative to $U_m$:
$$h_{\vec{y}, r}(x) := \frac{\mathcal{D}_r(x \mid Z_{<r} = \vec{y})}{2^{-m}} = \frac{q_r(\vec{y}, x)}{q_{r-1}(\vec{y})}.$$

**Lemma 2.4 (KL Chain Rule and Lower-Tail Bound on $q_{r-1}$).**  
*Under (2.1), for $r \sim \mathrm{Unif}([b])$ and $\vec{y} \sim \mathcal{D}'_{<r}$:*
1. $\mathbb{E}_{r, \vec{y}}\bigl[D_{\mathrm{KL}}(\mathcal{D}'_r(\cdot \mid \vec{y}) \,\|\, U_{f^{-1}(1)})\bigr] = \frac{1}{b} D_{\mathrm{KL}}(\mathcal{D}' \,\|\, U_{f^{-1}(1)}^b) \le \frac{2\log_2(1/\varepsilon) + 5}{b}$;
2. $\mathbb{E}_{r, \vec{y}}\bigl[D_{\mathrm{KL}}(\mathcal{D}'_r(\cdot \mid \vec{y}) \,\|\, \mathcal{D}_r(\cdot \mid \vec{y}))\bigr] = \frac{1}{b} D_{\mathrm{KL}}(\mathcal{D}' \,\|\, \mathcal{D}) \le \frac{2\log_2(1/\varepsilon) + \log_2(3 D_{\mathrm{pow}})}{b}$;
3. *For every fixed $r \in [b]$ and every $\mu_{\min} > 0$, $\Pr_{\vec{y} \sim \mathcal{D}'_{<r}}[q_{r-1}(\vec{y}) < \mu_{\min}] \le \frac{\mu_{\min}}{P_{\mathrm{good}}}$.*

*Proof.*  
(1) and (2) follow immediately from Lemma 2.3(3) and the chain rule of KL divergence. For (3), marginalizing $\mathcal{D}'(\vec{z}) = \frac{q(\vec{z})}{P_{\mathrm{good}}} 2^{-mb} \mathbf{1}_{\vec{z} \in E_1}$ over the last $b - r + 1$ coordinates gives
$$\mathcal{D}'_{<r}(\vec{y}) = \sum_{\vec{z}_{\ge r} \in (f^{-1}(1))^{b-r+1}} \frac{q(\vec{y}, \vec{z}_{\ge r})}{P_{\mathrm{good}}} 2^{-mb} \le \sum_{\vec{z}_{\ge r} \in V^{b-r+1}} \frac{q(\vec{y}, \vec{z}_{\ge r})}{P_{\mathrm{good}}} 2^{-mb} = \frac{q_{r-1}(\vec{y})}{P_{\mathrm{good}}} 2^{-m(r-1)},$$
and summing over $\{\vec{y} \in V^{r-1} : q_{r-1}(\vec{y}) < \mu_{\min}\}$ yields $\Pr_{\vec{y} \sim \mathcal{D}'_{<r}}[q_{r-1}(\vec{y}) < \mu_{\min}] \le \sum_{\vec{y} \in V^{r-1}} \frac{\mu_{\min}}{P_{\mathrm{good}}} 2^{-m(r-1)} = \frac{\mu_{\min}}{P_{\mathrm{good}}}$. $\square$

---

#### Theorem 2.5a (Regime I: High-Accuracy List-Decoding to $1 - \delta_0$)

**Theorem 2.5a (Regime I).**  
*Assume (2.1) with $m \ge 3$, let $\delta_0 \in (0, \frac{1}{4}]$ be a target error, and assume $b$ satisfies*
$$\sqrt{\frac{\ln 2}{2} \cdot \frac{2\log_2(1/\varepsilon) + 5}{b}} + \sqrt{\frac{\ln 2}{2} \cdot \frac{2\log_2(1/\varepsilon) + \log_2(3 D_{\mathrm{pow}})}{b}} \le \frac{\delta_0}{32}. \tag{2.4}$$
*Then there is a uniform probabilistic algorithm running in time $\mathrm{poly}(m, w, 1/\varepsilon, T_A)$ that outputs a list of $K_{\mathrm{I}} := \lceil \frac{10 m}{\gamma_0} \rceil = \lceil \frac{30 D_{\mathrm{pow}} m}{\varepsilon^2} \rceil$ deterministic circuits of size $\mathrm{poly}(m, w, 1/\varepsilon, T_A)$ such that, with probability at least $1 - 2^{-m}$, at least one circuit agrees with $f$ on at least a $1 - \delta_0$ fraction of inputs in $V = \{0, 1\}^m$.*

*Proof.*  
By Lemma 2.4(1)–(2), Pinsker's inequality, Jensen's inequality, the triangle inequality, and (2.4):
$$\mathbb{E}_{r, \vec{y} \sim \mathcal{D}'_{<r}}\Bigl[\mathrm{TV}\bigl(\mathcal{D}_r(\cdot \mid \vec{y}),\; U_{f^{-1}(1)}\bigr)\Bigr] \le \frac{\delta_0}{32}.$$
By Markov's inequality and Lemma 2.4(3) with $\mu_{\min} := \frac{1}{10} P_{\mathrm{good}}$, with probability at least $1 - \frac{1}{4} - \frac{1}{10} = \frac{13}{20}$ over $(r, \vec{y}) \sim [b] \times \mathcal{D}'_{<r}$, both $\mathrm{TV}(\mathcal{D}_r(\cdot \mid \vec{y}), U_{f^{-1}(1)}) \le \frac{\delta_0}{8}$ and $q_{r-1}(\vec{y}) \ge \mu_{\min} \ge \frac{\varepsilon^2}{200 w} =: \mu_0$ hold.

For a sampled $(r, \vec{y})$, define the deterministic circuit $C_{\vec{y}, r}(x) := \mathbf{1}[\hat{q}_r(\vec{y}, x) \ge \hat{q}_{r-1}(\vec{y})]$ using $M_{\mathrm{est}} := \lceil \frac{10^4 m}{\mu_0} \rceil = \lceil \frac{2 \cdot 10^6 w m}{\varepsilon^2} \rceil$ independent single-trial probes (fixing one set of probe randomness shared across all $x \in V$). On a good $(r, \vec{y})$, we have $M_{\mathrm{est}} q_{r-1}(\vec{y}) \ge 10^4 m$ and $p_1^{-1} \in [1.99, 2.01]$ (since $|\eta_f| \le 10^{-4}$):
- By multiplicative Chernoff on $\hat{q}_{r-1}(\vec{y}) \in [0, 1]$, $\Pr[|\hat{q}_{r-1}(\vec{y}) - q_{r-1}(\vec{y})| > 0.1 q_{r-1}(\vec{y})] \le 2 e^{-(0.1)^2 \cdot 10^4 m / 3} < e^{-2 m}$.
- For every $x \in V$ with $|h_{\vec{y}, r}(x) - p_1^{-1} f(x)| < \frac{1}{2}$: if $f(x) = 1$, then $q_r(\vec{y}, x) > 1.49 q_{r-1}(\vec{y})$, and Chernoff bounds $\Pr[\hat{q}_r(\vec{y}, x) \le 1.1 q_{r-1}(\vec{y})] \le e^{-(0.25)^2 \cdot 1.49 \cdot 10^4 m / 2} < e^{-2 m}$; if $f(x) = 0$, then $q_r(\vec{y}, x) < 0.5 q_{r-1}(\vec{y})$, and Chernoff (dominating by mean $0.5 M_{\mathrm{est}} q_{r-1} \ge 5000 m$) bounds $\Pr[\hat{q}_r(\vec{y}, x) \ge 0.9 q_{r-1}(\vec{y})] \le e^{-(0.8)^2 \cdot 5000 m / 3} < e^{-2 m}$.

By a union bound over $1 + 2^m$ events, with probability at least $1 - (1 + 2^m) e^{-2m} > 1 - 2^{-m}$, $C_{\vec{y}, r}(x) = f(x)$ holds for every $x$ with $|h_{\vec{y}, r}(x) - p_1^{-1} f(x)| < \frac{1}{2}$. Since $\mathbb{E}_{x \sim U_m}[|h_{\vec{y}, r}(x) - p_1^{-1} f(x)|] = 2\,\mathrm{TV}(\mathcal{D}_r(\cdot \mid \vec{y}), U_{f^{-1}(1)}) \le \frac{\delta_0}{4}$, Markov's inequality bounds the fraction of exceptional $x$'s by $2 \cdot \frac{\delta_0}{4} = \frac{\delta_0}{2} < \delta_0$.

Each of $K_{\mathrm{I}} = \lceil 10 m / \gamma_0 \rceil$ independent iterations runs $\mathcal{S}_1$ up to $T_{\mathrm{rej}} := \lceil \frac{40 w m}{\varepsilon^2} \rceil$ times until acceptance (failure prob $\le (1 - \frac{\varepsilon^2}{20 w})^{T_{\mathrm{rej}}} \le e^{-2m}$), samples $r \sim [b]$, sets $\vec{y} := Z_{<r}$, and outputs $C_{\vec{y}, r}$. Each iteration succeeds with probability at least $(1 - e^{-2m}) \cdot \gamma \cdot \frac{13}{20} \cdot (1 - 2^{-m}) > \frac{1}{2} \gamma_0$ (for $m \ge 3$), so $K_{\mathrm{I}}$ iterations fail with probability $\le (1 - \frac{1}{2}\gamma_0)^{K_{\mathrm{I}}} \le e^{-5 m}$; adding the $\le 2^{-4 m}$ binary-coin rejection abort probability yields total failure probability $< 2^{-m}$. $\square$

---

#### Claim 2.5b and Theorem 2.5c (Regime II: Optimal Width $b = \lceil (2 + \kappa)\log_2(1/\varepsilon) \rceil \implies$ Constant Advantage $\frac{1}{2} + \eta_\kappa$)

Fix any rational constant $\kappa \in (0, \frac{1}{4}]$ and define the explicit rational constants:
$$\delta := \frac{\kappa}{6} \in \left(0, \frac{1}{24}\right], \quad L := \frac{24}{\kappa}, \quad s_0 := \left\lceil \frac{200(L + 1)}{\delta^2} \right\rceil + 1, \quad t := 2 \cdot 2^{s_0}, \quad \eta_\kappa := \frac{\delta}{5 t} = \frac{1}{5} \cdot \frac{\delta}{t} > 0.$$

**Claim 2.5b (KL-to-Prediction via Data Processing & Dyadic Random Thresholding).**  
*Let $P', P, Q := U_{f^{-1}(1)}$ be distributions on $V = \{0, 1\}^m$ with $\mathrm{supp}(P') \subseteq f^{-1}(1)$, $D_{\mathrm{KL}}(P' \,\|\, P) \le 1 - \delta$, and $D_{\mathrm{KL}}(P' \,\|\, Q) \le L$. Let $h(x) := 2^m P(x) \ge 0$, assume $|\eta_f| \le \frac{\delta}{20 t}$, and let $Q_0 := 2^{\lceil \log_2(100 t / \delta) \rceil}$. Suppose $\hat{h} : V \to [0, \infty)$ satisfies $|\hat{h}(x) - h(x)| \le \frac{1}{10}\delta$ whenever $h(x) \le 2 t$, and $\hat{h}(x) > t$ whenever $h(x) > 2 t$. Then for $\theta$ drawn uniformly from the exact dyadic grid $\Theta := \{\frac{t}{Q_0}, \frac{2t}{Q_0}, \dots, \frac{Q_0 t}{Q_0}\}$,*
$$\mathbb{E}_{\theta \sim \Theta}\!\left[\Pr_{x \sim U_m}\bigl[\mathbf{1}[\hat{h}(x) \ge \theta] = f(x)\bigr]\right] \ge \frac{1}{2} + \frac{2 \delta}{5 t}.$$

*Proof.*  
Let $S_t := \{x \in f^{-1}(1) : h(x) > t\}$ and $E := f^{-1}(1) \setminus S_t$. For every $x \in S_t$, since $p_1 \ge \frac{1}{4}$, $P(x) = 2^{-m} h(x) = p_1 h(x) Q(x) > \frac{1}{4}(2 \cdot 2^{s_0}) Q(x) = 2^{s_0 - 1} Q(x)$, so $Q(S_t) \le 2^{-(s_0 - 1)} P(S_t) \le 2^{-(s_0 - 1)}$. Applying DPI to $D_{\mathrm{KL}}(P' \,\|\, Q) \le L$ on the indicator $\mathbf{1}_{S_t}$ gives $P'(S_t)\log_2 \frac{1}{Q(S_t)} - H_2(P'(S_t)) \le L$, hence $(s_0 - 1) P'(S_t) - 1 \le L$ and
$$P'(S_t) \le \frac{L + 1}{s_0 - 1} =: \nu \le \frac{\delta^2}{200}, \qquad P'(E) \ge 1 - \nu.$$
Applying DPI to $D_{\mathrm{KL}}(P' \,\|\, P) \le 1 - \delta$ on $\mathbf{1}_E$ gives $P'(E) \log_2 \frac{1}{P(E)} - H_2(P'(E)) \le 1 - \delta$. Using $H_2(\nu) \le 2\sqrt{\nu} \le \frac{\sqrt{2}}{10}\delta < 0.15\delta$ and $\delta \le \frac{1}{24}$,
$$\log_2 \frac{1}{P(E)} \le \frac{1 - 0.85\delta}{1 - \delta^2/200} \le 1 - 0.7\delta \implies P(E) \ge 2^{-(1 - 0.7\delta)} = \frac{1}{2} \cdot 2^{0.7\delta} \ge \frac{1}{2}\bigl(1 + 0.7(\ln 2)\delta\bigr) > \frac{1}{2} + 0.24\delta.$$
Likewise, applying DPI to $D_{\mathrm{KL}}(P' \,\|\, P) \le 1 - \delta$ on $\mathbf{1}_{f^{-1}(1)}$ (where $P'(f^{-1}(1)) = 1$) gives $\log_2 \frac{1}{P(f^{-1}(1))} \le 1 - \delta$, so $P(f^{-1}(1)) \ge 2^{-(1 - \delta)} \ge \frac{1}{2}(1 + (\ln 2)\delta) > \frac{1}{2} + 0.34\delta$ and $P(f^{-1}(0)) < \frac{1}{2} - 0.34\delta$.

Now evaluate the continuous-threshold expectation $\mathbb{E}_{\tilde{\theta} \sim \mathrm{Unif}[0, t]}[\Pr_x[\mathbf{1}[h(x) \ge \tilde{\theta}] = f(x)]]$:
$$(1 - p_1) + \sum_{x \in f^{-1}(1)} 2^{-m}\min\!\left(1, \frac{h(x)}{t}\right) - \sum_{x \in f^{-1}(0)} 2^{-m}\min\!\left(1, \frac{h(x)}{t}\right) \ge \left(\frac{1}{2} - |\eta_f|\right) + \frac{P(E) - P(f^{-1}(0))}{t} \ge \frac{1}{2} + \frac{0.58\delta}{t} - |\eta_f|.$$
Passing from $h(x)$ to $\hat{h}(x)$ alters $\min(1, h(x)/t)$ by at most $\frac{0.1\delta}{t}$ for $h(x) \le 2t$ and by $0$ for $h(x) > 2t$ (since both $\ge 1$). Finally, passing from continuous $\tilde{\theta} \sim [0, t]$ to the dyadic grid $\theta \sim \Theta$ alters $\Pr[\hat{h}(x) \ge \theta]$ by at most $\frac{1}{Q_0} \le \frac{\delta}{100 t}$ for every $x \in V$. Subtracting $|\eta_f| \le \frac{0.05\delta}{t}$, $\frac{0.10\delta}{t}$, and $\frac{0.01\delta}{t}$ leaves at least $\frac{1}{2} + \frac{0.42\delta}{t} > \frac{1}{2} + \frac{2\delta}{5 t}$. $\square$

**Theorem 2.5c (Regime II).**  
*Fix any rational $\kappa \in (0, \frac{1}{4}]$. Assume (2.1) with $m \ge 3$, $|\eta_f| \le \frac{\delta}{20 t}$, and $b \ge (2 + \kappa)\log_2(1/\varepsilon)$ with $1/\varepsilon$ large enough that $\log_2(3 D_{\mathrm{pow}}) \le \frac{\kappa}{4}\log_2(1/\varepsilon)$ and $5 \le \frac{\kappa}{4}\log_2(1/\varepsilon)$. Then there is a uniform probabilistic algorithm running in time $\mathrm{poly}(m, w, 1/\varepsilon, T_A)$ (with $O_\kappa(1)$ polynomial degree) that outputs a list of $K_{\mathrm{II}} := \lceil \frac{100 t m}{\kappa \delta \gamma_0} \rceil = \mathrm{poly}(m, 1/\varepsilon)$ deterministic circuits of size $\mathrm{poly}(m, w, 1/\varepsilon, T_A)$ such that, with probability at least $1 - 2^{-m}$, at least one circuit agrees with $f$ on at least a $\frac{1}{2} + \eta_\kappa$ fraction of inputs in $V = \{0, 1\}^m$.*

*Proof.*  
Since $\kappa \in (0, \frac{1}{4}]$ implies $2 + \kappa \le \frac{9}{4}$, Lemma 2.4(1)–(2) gives
$$\mathbb{E}_{r, \vec{y} \sim \mathcal{D}'_{<r}}\bigl[D_{\mathrm{KL}}(\mathcal{D}'_r(\cdot \mid \vec{y}) \,\|\, \mathcal{D}_r(\cdot \mid \vec{y}))\bigr] \le \frac{2 + \kappa/4}{2 + \kappa} = 1 - \frac{3\kappa/4}{2 + \kappa} \le 1 - \frac{\kappa}{3},$$
$$\mathbb{E}_{r, \vec{y} \sim \mathcal{D}'_{<r}}\bigl[D_{\mathrm{KL}}(\mathcal{D}'_r(\cdot \mid \vec{y}) \,\|\, U_{f^{-1}(1)})\bigr] \le \frac{2 + \kappa/4}{2 + \kappa} < 1.$$
By Markov's inequality on $D_{\mathrm{KL}}(P' \,\|\, P) \ge 0$, $\Pr[D_{\mathrm{KL}}(P' \,\|\, P) > 1 - \frac{\kappa}{6}] \le \frac{1 - \kappa/3}{1 - \kappa/6} < 1 - \frac{\kappa}{6}$. Combining with $\Pr[D_{\mathrm{KL}}(P' \,\|\, Q) > \frac{24}{\kappa}] < \frac{\kappa}{24}$ and Lemma 2.4(3) with $\mu_{\min} := \frac{\kappa}{24} P_{\mathrm{good}}$, a union bound shows that with probability at least $\frac{\kappa}{6} - \frac{\kappa}{24} - \frac{\kappa}{24} = \frac{\kappa}{12}$ over $(r, \vec{y}) \sim [b] \times \mathcal{D}'_{<r}$, all three conditions $D_{\mathrm{KL}}(P' \,\|\, P) \le 1 - \delta$, $D_{\mathrm{KL}}(P' \,\|\, Q) \le L$, and $q_{r-1}(\vec{y}) \ge \mu_{\min} \ge \frac{\kappa \varepsilon^2}{480 w} =: \mu_0$ hold simultaneously.

For each sampled $(r, \vec{y})$, use $M_{\mathrm{est}} := \lceil \frac{10^6 t^3 m}{\delta^2 \mu_0} \rceil$ independent single-trial probes (shared across $x \in V$) to compute $\hat{q}_{r-1}(\vec{y})$ and $\hat{q}_r(\vec{y}, x)$ and set $\hat{h}(x) := \hat{q}_r(\vec{y}, x) / \hat{q}_{r-1}(\vec{y})$ (or $0$ if $\hat{q}_{r-1}(\vec{y}) = 0$). On a good $(r, \vec{y})$, $M_{\mathrm{est}} q_{r-1}(\vec{y}) \ge \frac{10^6 t^3 m}{\delta^2}$:
- Multiplicative Chernoff gives $\Pr\bigl[|\hat{q}_{r-1} - q_{r-1}| > \frac{\delta}{100 t} q_{r-1}\bigr] \le 2 \exp\bigl(-\frac{1}{3} \cdot 100 t m\bigr) < e^{-2 m}$.
- For $x$ with $h(x) \le 2 t$, $\mathrm{Var}(\hat{q}_r) \le \frac{2 t q_{r-1}}{M_{\mathrm{est}}}$; Bernstein's inequality bounds $\Pr\bigl[|\hat{q}_r - q_r| > 0.05 \delta q_{r-1}\bigr] \le 2 \exp\bigl(-\frac{(0.05 \delta q_{r-1})^2 M_{\mathrm{est}}}{2(2 t q_{r-1} + 0.05\delta q_{r-1}/3)}\bigr) \le 2 e^{-500 t^2 m} < e^{-2 m}$, implying $|\hat{h}(x) - h(x)| \le \frac{0.05\delta + 2t \cdot \frac{\delta}{100 t}}{1 - \frac{\delta}{100 t}} < 0.08\delta < \frac{1}{10}\delta$.
- For $x$ with $h(x) > 2 t$, $q_r > 2 t q_{r-1}$; multiplicative Chernoff bounds $\Pr[\hat{q}_r \le 1.5 t q_{r-1}] < e^{-2m}$, implying $\hat{h}(x) > \frac{1.5 t}{1.1} > t$.

By a union bound over $1 + 2^m$ events, the hypothesis of Claim 2.5b holds simultaneously for all $x \in V$ with probability at least $1 - (1 + 2^m) e^{-2m} > 1 - 2^{-m}$. Sample $\theta \sim \Theta$ uniformly and output $C_{\vec{y}, r, \theta}(x) := \mathbf{1}[\hat{q}_r(\vec{y}, x) \ge \theta \hat{q}_{r-1}(\vec{y})]$. By Claim 2.5b and Markov's inequality on $1 - \mathrm{acc}(\theta) \in [0, 1]$,
$$\Pr_{\theta \sim \Theta}\!\left[\Pr_x\bigl[C_{\vec{y}, r, \theta}(x) = f(x)\bigr] \ge \frac{1}{2} + \frac{\delta}{5 t}\right] \ge \frac{\frac{2\delta}{5 t} - \frac{\delta}{5 t}}{\frac{1}{2}} = \frac{2 \delta}{5 t}.$$
Thus for $m \ge 3$, each of $K_{\mathrm{II}} = \lceil \frac{100 t m}{\kappa \delta \gamma_0} \rceil$ independent iterations (running $\mathcal{S}_1$ up to $T_{\mathrm{rej}} = \lceil \frac{40 w m}{\varepsilon^2} \rceil$ times) succeeds with probability at least $(1 - e^{-2m}) \cdot \gamma \cdot \frac{\kappa}{12} \cdot (1 - 2^{-m}) \cdot \frac{2 \delta}{5 t} > \frac{\kappa \delta \gamma_0}{40 t}$, so $K_{\mathrm{II}}$ iterations fail with probability $\le e^{-2.5 m}$ (and $e^{-2.5 m} + 2^{-4 m} < 2^{-m}$ including binary-coin rejection aborts). $\square$

---

## 3. Complete Self-Contained Pipeline: Mild-to-Constant Hardness & Ambiguity Elimination

### 3.1 Stage 1: Average-Case Search-to-Decision and Witness-Checking Ambiguity Elimination

**Lemma 3.1 (Average-Case Decision-to-Search, Ben-David–Chor–Goldreich–Luby 1992; Trevisan 2005 Lemma 3).**  
*Let $L_0 \in \mathrm{NP}$ be defined by a polynomial-time verifier relation $R_0(x, y)$ with witness length bounded by a polynomial $w_0(n)$. Then there exist $L_1 \in \mathrm{NP}$, a strictly increasing polynomial $\ell_1(n) \ge n$, a constant $c_0 \ge 1$, and a probabilistic polynomial-time algorithm $\mathcal{S}$ such that for every $n$ and every deterministic circuit $C_1$ agreeing with $(L_1)_{\ell_1(n)}$ on at least a $1 - \gamma$ fraction of inputs of length $\ell_1(n)$, $\mathcal{S}(1^n, C_1)$ outputs with probability at least $1 - 2^{-n}$ a deterministic circuit $S$ solving the search version of $(L_0, R_0)$ (i.e., $R_0(x, S(x)) = 1$ whenever $x \in L_0$) on at least a $1 - c_0 \gamma w_0(n)^2$ fraction of inputs of length $n$.*

**Proposition 3.1b (Eliminating Polynomial List Ambiguity via $\mathrm{NP}$ Witness Checking).**  
*In the setting of Lemma 3.1, let $p(n)$ be any polynomial and choose a polynomial $q_1(n_1)$ such that $c_0 w_0(n)^2 / q_1(\ell_1(n)) \le \frac{1}{6 p(n)}$ for all sufficiently large $n$. Suppose a probabilistic polynomial-time algorithm $\mathcal{M}(1^{n_1})$ ($n_1 = \ell_1(n)$) outputs a list of $K = \mathrm{poly}(n_1)$ deterministic circuits containing, with probability at least $1 - 2^{-n}$, a circuit agreeing with $(L_1)_{n_1}$ on at least a $1 - \frac{1}{q_1(n_1)}$ fraction of inputs. Then there exists a probabilistic polynomial-time algorithm $B$ deciding $L_0$ such that for all sufficiently large $n$:*
1. $\Pr_{x \sim \{0, 1\}^n, r}[B(x; r) = (L_0)_n(x)] \ge 1 - \frac{1}{p(n)}$;
2. *$B$ has zero false positives on $x \notin L_0$ and satisfies $\Pr_{x \sim \{0,1\}^n}[\Pr_r[B(x; r) = (L_0)_n(x)] \ge 1 - 2^{-n}] \ge 1 - \frac{1}{p(n)}$.*

*Proof.*  
One run $B_1(x; r_1)$ invokes $\mathcal{M}(1^{\ell_1(n)})$ to obtain $C^{(1)}, \dots, C^{(K)}$, applies $\mathcal{S}(1^n, C^{(i)})$ to each to obtain $S^{(1)}, \dots, S^{(K)}$, and accepts iff $\exists i \in [K]$ with $R_0(x, S^{(i)}(x)) = 1$. On $x \notin L_0$, $B_1$ always outputs $0$. With probability at least $1 - 2^{-n+1}$ over $r_1$, some $S^{(i^*)}$ errs on at most $\frac{1}{6 p(n)}$ fraction of inputs, giving $\Pr_{x, r_1}[B_1(x; r_1) \ne (L_0)_n(x)] \le \frac{1}{6 p(n)} + 2^{-n+1} \le \frac{1}{4 p(n)}$ for all sufficiently large $n$. By Markov's inequality, for at least a $1 - \frac{3}{4 p(n)}$ fraction of $x \in \{0, 1\}^n$, $\Pr_{r_1}[B_1(x; r_1) = (L_0)_n(x)] \ge \frac{2}{3}$. Taking the OR of $n$ independent runs of $B_1(x)$ keeps zero error on $x \notin L_0$, boosts confidence on every good $x \in L_0$ to $\ge 1 - 3^{-n} > 1 - 2^{-n}$ (proving (2), since $1 - \frac{3}{4 p(n)} \ge 1 - \frac{1}{p(n)}$), and achieves joint error $\Pr_{x, r}[B(x; r) \ne (L_0)_n(x)] \le \frac{3}{4 p(n)} + 3^{-n} \le \frac{1}{p(n)}$ for all sufficiently large $n$ (proving (1)). $\square$

---

### 3.2 Balancing Padding $\mathrm{Pad}_t(L)$

**Lemma 3.2 (Balancing Padding, after Trevisan 2005 Lemma 7).**  
*Let $L \in \mathrm{NP}$ and let $t \ge 2$ be an integer constant. Define $\mathrm{Pad}_t(L) \subseteq \{0, 1\}^*$ on inputs $y$ of length $M$ as follows: let $k := \max\{j \ge 1 : j^{t+1} \le M\}$ and $i := M - k^{t+1}$. If $i > k^t$ or $M < k + 1$, reject. Otherwise parse $y = (y_0, z, y')$ with $y_0 \in \{0, 1\}$, $z \in \{0, 1\}^k$, $y' \in \{0, 1\}^{M - k - 1}$:*
- *if $y_0 = 1$, accept iff $z \in L$;*
- *if $y_0 = 0$, accept iff $\mathrm{int}(z) < \lfloor i \cdot 2^k / k^t \rfloor$, where $\mathrm{int}(z) \in \{0, \dots, 2^k - 1\}$ is the binary value of $z$.*

*Then $\mathrm{Pad}_t(L) \in \mathrm{NP}$, and for every $k \ge 2$ with $2^k \ge k^t$:*
1. *The intervals $[k^{t+1}, k^{t+1} + k^t]$ are pairwise disjoint and $(k, i)$ is computable from $M$ in $\mathrm{poly}(\log M)$ time.*
2. *Let $p_k := \Pr_{z \sim \{0,1\}^k}[z \in L]$ and $i^* := \lfloor k^t (1 - p_k) \rfloor \in \{0, \dots, k^t\}$. At length $M^* := k^{t+1} + i^*$,*
   $$\left|\Pr_{y \sim \{0, 1\}^{M^*}}[y \in \mathrm{Pad}_t(L)] - \frac{1}{2}\right| \le \frac{1}{k^t} \le 2 (M^*)^{-t/(t+1)}.$$
3. *For any $\alpha \in (0, \frac{1}{8})$, given a deterministic circuit $C$ agreeing with $(\mathrm{Pad}_t(L))_{M^*}$ on at least a $1 - \alpha$ fraction of inputs, a probabilistic polynomial-time algorithm outputs a circuit $C'$ which, with probability at least $1 - e^{-k}$, agrees with $L_k$ on at least a $1 - (8\alpha + e^{-k})$ fraction of inputs.*

*Proof.*  
Membership $\mathrm{Pad}_t(L) \in \mathrm{NP}$ and (1) follow from $(k+1)^{t+1} > k^{t+1} + k^t$ and integer binary search / integer division. For (2), averaging $\Pr[y \in \mathrm{Pad}_t(L) \mid y_0 = 1] = p_k$ and $\Pr[y \in \mathrm{Pad}_t(L) \mid y_0 = 0] \in (\frac{i^*}{k^t} - 2^{-k}, \frac{i^*}{k^t}]$ with $\frac{i^*}{k^t} \in (1 - p_k - k^{-t}, 1 - p_k]$ and $2^{-k} \le k^{-t}$ gives bias $\le \frac{1}{2 k^t} + \frac{1}{2 \cdot 2^k} \le k^{-t} \le 2 (M^*)^{-t/(t+1)}$ (since $M^* \le 2 k^{t+1}$). For (3), conditioned on $y_0 = 1$, $C(1, z, y')$ errs against $L_k(z)$ on at most $2\alpha$ fraction of pairs $(z, y')$, so by Markov's inequality at least a $1 - 8\alpha$ fraction of $z \in \{0, 1\}^k$ satisfy $\Pr_{y'}[C(1, z, y') = L_k(z)] \ge \frac{3}{4}$. Setting $C'(z) := \mathrm{Maj}_{j=1}^{16 k} C(1, z, y'^{(j)})$ with i.i.d. random paddings $y'^{(j)}$, Hoeffding gives error $\le e^{-2k}$ on each good $z$, and Markov over the paddings gives total error $\le 8\alpha + e^{-k}$ with probability $\ge 1 - e^{-k}$. $\square$

---

### 3.3 Single-Step Majority & Exact-Integer Dyadic Recursive Majority

**Lemma 3.3 (Single-Step Majority Amplification, after Trevisan 2005 Lemma 5).**  
*Let $g : \{0, 1\}^m \to \{0, 1\}$ be **exactly balanced** ($\Pr[g = 1] = \frac{1}{2}$), let $\delta \in (0, \frac{1}{4}]$, and let $k \ge 3$ be an **odd** integer with $k \le \delta^{-2/7}$. Define $g^{\mathrm{maj}, k}(x_1, \dots, x_k) := \mathrm{Maj}_k(g(x_1), \dots, g(x_k))$. If a deterministic circuit $C$ agrees with $g^{\mathrm{maj}, k}$ on at least a $1 - \alpha$ fraction of inputs where $\alpha := \frac{\delta \sqrt{k}}{24}$, then a uniform probabilistic algorithm runs in time $O(\frac{k}{\delta}|C| m)$ and outputs a circuit $C'$ of size $O(\frac{k}{\delta}|C|)$ that, with probability at least $1 - e^{-1/\delta}$, agrees with $g$ on at least a $1 - \delta$ fraction of inputs.*

*Proof.*  
For every odd $k = 2r + 1 \ge 1$, Stirling's lower bound gives $p_k := \binom{2r}{r} 2^{-2r} \ge \frac{1}{\sqrt{\pi(r + 1/2)}} = \sqrt{\frac{2}{\pi k}} > \frac{2}{3\sqrt{k}}$, so for every $x \in \{0, 1\}^m$, $\Pr_{i \sim [k], x_{-i}}[g^{\mathrm{maj}, k}(x_{-i} \leftarrow_i x) = g(x)] = \frac{1}{2} + \frac{p_k}{2} \ge \frac{1}{2} + \frac{1}{3\sqrt{k}}$. Let $A \subseteq (\{0, 1\}^m)^k$ be the error set of $C$ ($|A| \le \alpha 2^{mk}$) and $B := \{x \in \{0, 1\}^m : \Pr_{i, x_{-i}}[C(x_{-i} \leftarrow_i x) = g(x)] < \frac{1}{2} + \frac{1}{12\sqrt{k}}\}$ with $\beta := |B| / 2^m$. In the bipartite incidence multigraph between $\{0, 1\}^m$ and $(\{0, 1\}^m)^k$, each $x \in B$ sends at least a $\frac{1}{4\sqrt{k}}$ fraction of its $k 2^{m(k-1)}$ edges into $A$, so $|E(B, A)| \ge \frac{1}{4}\beta\sqrt{k}\,2^{mk}$. On the one hand $|E(B, A)| \le k|A| \le k\alpha 2^{mk} \implies \beta \le 4\alpha\sqrt{k}$. On the other hand, at least $k\beta(1-\beta)^{k-1} 2^{mk} - |A| \ge (k\beta - k^2\beta^2 - \alpha) 2^{mk}$ edges leave $B$ to $A^c$, so $|E(B, A)| \le (\alpha + k^2\beta^2) 2^{mk}$. Combining gives
$$\beta \le \frac{4\alpha}{\sqrt{k}} + 64 \alpha^2 k^{5/2} = \frac{1}{6}\delta + \frac{1}{9}\delta^2 k^{7/2} \le \frac{5}{18}\delta < \frac{\delta}{2}.$$
Setting $C'(x) := \mathrm{Maj}_{j=1}^{t_0} C(\bar{x}_{-i}^{(j)} \leftarrow_i x)$ with $t_0 := \lceil 144 k / \delta \rceil$ gives Hoeffding error $\le e^{-2/\delta}$ per $x \notin B$; by Markov's inequality, $C'$ errs on at most $\frac{\delta}{2}$ of $x \notin B$ except with probability $\le \frac{2}{\delta} e^{-2/\delta} \le e^{-1/\delta}$ (since $e^u > 1 + u + \frac{u^2}{2} > 2u$ for $u = 1/\delta \ge 4$), yielding total error $< \delta$. $\square$

**Lemma 3.4 (Exact-Integer Dyadic Recursive Majority $\mathrm{RecMaj}_{a/b}(L)$).**  
*Fix a positive rational slope $\sigma = a/b > 0$ (with integers $a, b \ge 1$). For every integer $m \ge 1$ such that $D_0(m) := \lfloor \sigma \lfloor \log_2 m \rfloor \rfloor \ge 337$, define the deterministic integer sequence:*
- *While $D_{i-1} > 336$ ($i = 1, 2, \dots$), set the odd integer $k_i := 2^{\lfloor \frac{2}{7} D_{i-1} \rfloor} - 1 \ge 3$ and $D_i := \lceil \frac{7}{8} D_{i-1} \rceil$.*
- *Let $r = r(m)$ be the first index with $D_r \le 336$, and set $K(m) := \prod_{i=1}^r k_i$.*

*Define the strictly increasing padded length function*
$$\ell_{\mathrm{maj}, \sigma}(m) := m \cdot 2^{\lfloor \frac{50}{21} \sigma \lceil \log_2 m \rceil \rfloor + 1}.$$
*Given $L \in \mathrm{NP}$, define $\mathrm{RecMaj}_\sigma(L) \subseteq \{0, 1\}^*$ on inputs of length $M$ as follows: if $M = \ell_{\mathrm{maj}, \sigma}(m)$ for some $m$ with $D_0(m) \ge 337$, evaluate the $r$-level recursive majority $f_r := (\cdots(L_m^{\mathrm{maj}, k_1})\cdots)^{\mathrm{maj}, k_r}$ on the first $m \cdot K(m)$ input bits (ignoring the remaining $M - m K(m)$ bits); otherwise reject.*

*Then $\mathrm{RecMaj}_\sigma(L) \in \mathrm{NP}$, and for all $m$ with $D_0(m) \ge 337$:*
1. *$294 \le D_r \le 336$, $r = O(\log\log m)$, $K(m) \le 2^{\lfloor \frac{50}{21}\sigma \lceil \log_2 m \rceil \rfloor + 1} = O_\sigma(m^{50\sigma/21})$ (and in fact $K(m) < m^{50\sigma/21}$, while $m K(m) \le \ell_{\mathrm{maj}, \sigma}(m) \le 2^{\frac{50}{21}\sigma + 1} m^{1 + 50\sigma/21}$), and $\ell_{\mathrm{maj}, \sigma}$ is strictly increasing and invertible in $\mathrm{poly}(\log M)$ time.*
2. *If $L_m$ is **exactly balanced** ($\eta = 0$), then $(\mathrm{RecMaj}_\sigma(L))_{\ell_{\mathrm{maj}, \sigma}(m)}$ is **exactly balanced** ($\Pr = \frac{1}{2}$).*
3. *(Uniform decoding from constant error $\delta_1 := 2^{-338}$.) Suppose $L_m$ is $\eta$-close to balanced with $K(m) \eta \le 2^{-337}$. Given a deterministic circuit $C$ agreeing with $(\mathrm{RecMaj}_\sigma(L))_{\ell_{\mathrm{maj}, \sigma}(m)}$ on at least a $1 - \delta_1$ fraction of inputs, a probabilistic algorithm running in time $\mathrm{poly}(m, |C|)$ outputs a circuit $C'$ of size $\mathrm{poly}(m, |C|)$ that, with probability at least $\frac{1}{4}$, agrees with $L_m$ on at least a $1 - (2^{-D_0(m)} + \eta)$ fraction of inputs.*

*Proof.*  
Membership $\mathrm{RecMaj}_\sigma(L) \in \mathrm{NP}$ holds because $\ell_{\mathrm{maj}, \sigma}$ is strictly increasing and computable in $O(\log m)$ bit ops and majority is monotone.  
(1) While $D_{i-1} \ge 337$, $D_i = \lceil \frac{7}{8} D_{i-1} \rceil \le \frac{295}{336} D_{i-1} < \frac{88}{100} D_{i-1}$, so $D_i$ drops geometrically to $D_r \in [295, 336]$ in $r = O(\log\log m)$ steps, and $\log_2 K(m) < \frac{2}{7} \sum_{j=0}^{r-1} (0.88)^j D_0(m) < \frac{50}{21} D_0(m) \le \frac{50}{21}\sigma \lfloor \log_2 m \rfloor$ (so $K(m) < m^{50\sigma/21}$), while $\lceil \log_2 m \rceil < \log_2 m + 1$ gives $\ell_{\mathrm{maj}, \sigma}(m) \le 2^{\frac{50}{21}\sigma + 1} m^{1 + 50\sigma/21}$.  
(2) Odd-arity majority preserves exact balancedness, and ignoring uniform unused padding bits leaves the acceptance probability unchanged.  
(3) Let $\tilde{g} : \{0, 1\}^m \to \{0, 1\}$ be an exactly balanced function differing from $L_m$ on at most $\eta$ fraction of inputs; then $\tilde{g}_r$ disagrees with $f_r$ on at most $K(m)\eta \le 2^{-337}$. Fixing the unused padding bits of $C$ at random gives a circuit $C^{(r)}$ on $m K(m)$ bits that, with probability $\ge \frac{1}{2}$, errs against $f_r$ on $\le 2\delta_1 = 2^{-337}$ and hence against $\tilde{g}_r$ on $\le 2^{-336} \le 2^{-D_r}$. Decoding iteratively for $i = r, \dots, 1$ via Lemma 3.3 with $\delta_{i-1} = 2^{-D_{i-1}}$ and $k_i = 2^{\lfloor \frac{2}{7} D_{i-1} \rfloor} - 1$: since $k_i > \frac{1}{4} 2^{\frac{2}{7} D_{i-1}}$ and $D_{i-1} \ge 337 \implies 2^{\frac{1}{56} D_{i-1}} > 64 > 48$,
$$\frac{\delta_{i-1}\sqrt{k_i}}{24} > \frac{2^{-\frac{6}{7} D_{i-1}}}{48} = \frac{2^{\frac{1}{56} D_{i-1}}}{48} \cdot 2^{-\frac{7}{8} D_{i-1}} \ge 2^{-\lceil \frac{7}{8} D_{i-1} \rceil} = \delta_i.$$
*(For binary-coin Turing machines, each uniform draw $i_j \sim [k_i]$ with $k_i = 2^{e_i} - 1$ is realized by $\lceil 4 \log_2 m \rceil + 20$ rounds of rejection sampling from $\{0, 1\}^{e_i}$, aborting with probability $\le 2^{-e_i(\lceil 4 \log_2 m \rceil + 20)} \ll m^{-4} \cdot 2^{-40}$ per draw, so the total abort probability across all $O(\mathrm{poly}(m))$ draws is $< 2^{-30}$.)* The total circuit size blowup across all $r$ steps is $\le C_{\mathrm{maj}}^{O(\log\log m)} \cdot 2^{\frac{9}{7} \cdot \frac{100}{12} D_0(m)} = (\log m)^{O(1)} m^{\frac{75}{7}\sigma} = \mathrm{poly}(m)$. Because $D_{i-1} \ge 337$ strictly decreases by $D_{i-1} - \lceil \frac{7}{8} D_{i-1} \rceil = \lfloor \frac{1}{8} D_{i-1} \rfloor \ge 42$ at every step, we have $D_{r - 1 - j} \ge 337 + 42 j \ge 337 + j$ for $0 \le j \le r - 1$, so the total failure probability of all $r$ steps is at most
$$\sum_{i=1}^r e^{-2^{D_{i-1}}} \le \sum_{j=0}^{r-1} e^{-2^{337 + j}} < 2 e^{-2^{337}} \ll \frac{1}{4}$$
(even after adding the $< 2^{-30}$ binary-coin rejection abort probability). Thus with probability $\ge \frac{1}{4}$, $C' = C^{(0)}$ errs against $\tilde{g}$ on $\le 2^{-D_0(m)}$, hence against $L_m$ on $\le 2^{-D_0(m)} + \eta$. $\square$

---

## 4. Proofs of Theorem 1.1 and Theorem 1.2

### 4.1 Proof of Theorem 1.1 (Unconditional Uniform Amplification to $\frac{1}{2} - \frac{1}{N^{1/3 - \gamma}}$)

Without loss of generality, replace $\gamma$ by a smaller rational $\gamma = \frac{1}{g}$ with integer $g \ge 4$ (so $\gamma \in (0, \frac{1}{4}] \subset (0, \frac{1}{3})$). Fix $L_0 \in \mathrm{NP}$ and any polynomial $p(n)$. We construct a chain of languages in $\mathrm{NP}$:

1. **Mild-to-Constant Hardness ($L_0 \to L_1 \to L_{\mathrm{bal}, 1} \to L_{\mathrm{maj}}$):**
   - Apply Lemma 3.1 / Proposition 3.1b to $(L_0, p)$ to obtain $L_1 \in \mathrm{NP}$, $\ell_1(n)$, and $q_1(n_1)$.
   - Set $t_1 := \max(20, 5 \deg(q_1) + 10)$ (so $25 \cdot n_1^{-(t_1+1)/5} \le \frac{1}{q_1(n_1)}$ for large $n_1$) and define $L_{\mathrm{bal}, 1} := \mathrm{Pad}_{t_1}(L_1) \in \mathrm{NP}$ (Lemma 3.2). At $N_2^* = n_1^{t_1 + 1} + i_1^*$, $(L_{\mathrm{bal}, 1})_{N_2^*}$ has bias $\eta_{\mathrm{bal}, 1} \le 2 (N_2^*)^{-20/21}$.
   - Define $L_{\mathrm{maj}} := \mathrm{RecMaj}_{1/5}(L_{\mathrm{bal}, 1}) \in \mathrm{NP}$ (Lemma 3.4 with $\sigma = \frac{1}{5}$). At $n_3^* := \ell_{\mathrm{maj}, 1/5}(N_2^*)$, we have $K(N_2^*) \eta_{\mathrm{bal}, 1} \le 2 (N_2^*)^{10/21} \cdot 2 (N_2^*)^{-20/21} = 4 (N_2^*)^{-10/21} \le 2^{-337}$ for sufficiently large $n$, and $2^{-D_0(N_2^*)} + \eta_{\mathrm{bal}, 1} \le 2 (N_2^*)^{-1/5} + 2 (N_2^*)^{-20/21} \le 3 (N_2^*)^{-1/5}$. Thus any circuit with error $\le \delta_1 = 2^{-338}$ on $(L_{\mathrm{maj}})_{n_3^*}$ uniformly decodes (via Lemma 3.4(3) + Lemma 3.2(3)) to error $\le 24 (N_2^*)^{-1/5} + e^{-n_1} \le 25 (N_2^*)^{-1/5} \le \frac{1}{q_1(n_1)}$ on $(L_1)_{n_1}$.

2. **Fine Balancing Padding ($L_{\mathrm{maj}} \to L_{\mathrm{bal}, 2}$):**  
   Set $d := 6 g = \frac{6}{\gamma} \ge 24$, and define $L_{\mathrm{bal}, 2} := \mathrm{Pad}_d(L_{\mathrm{maj}}) \in \mathrm{NP}$. At $m^* := (n_3^*)^{d+1} + i_2^*$ ($i_2^* \in \{0, \dots, (n_3^*)^d\}$):
   - By Lemma 3.2(2), $(L_{\mathrm{bal}, 2})_{m^*}$ has bias $|\eta_1| \le 2 (m^*)^{-d/(d+1)} < 2 (m^*)^{-(1 - \gamma/6)}$ (since $\frac{d}{d+1} = 1 - \frac{1}{6g+1} > 1 - \frac{1}{6g} = 1 - \frac{\gamma}{6}$).
   - Set constant $\delta_0 := \frac{\delta_1}{9} = \frac{2^{-338}}{9}$. By Lemma 3.2(3), any circuit with error $< \delta_0$ on $(L_{\mathrm{bal}, 2})_{m^*}$ uniformly yields (w.p. $\ge 1 - e^{-n_3^*}$) a circuit with error $\le 8\delta_0 + e^{-n_3^*} < \delta_1$ on $(L_{\mathrm{maj}})_{n_3^*}$.

3. **Round 1 — Constant-Width $\mathrm{Tribes}$ with Exact Rational Balancing Clause ($L_{\mathrm{bal}, 2} \to L_2$):**  
   Set $\kappa := \frac{\gamma}{4} = \frac{1}{4g} \in (0, \frac{1}{16}] \subset (0, \frac{1}{4}]$, and let $\eta_\kappa = \frac{\delta}{5 t} > 0$ be the explicit rational constant from Regime II (Claim 2.5b). Set $\varepsilon_1 := \min(\frac{\eta_\kappa}{4}, \frac{1}{100})$. Choose a fixed integer constant $b_1 \ge 10$ large enough that $2^{-b_1} \le \frac{\varepsilon_1}{200}$ and condition (2.4) of Theorem 2.5a (Regime I) holds for $(\varepsilon_1, \delta_0)$. Let $w_1 \in \mathbb{N}$ be the unique integer satisfying $(1 - 2^{-b_1})^{w_1} \ge \frac{1}{2} > (1 - 2^{-b_1})^{w_1 + 1}$; note that $(\ln 2) 2^{b_1} - 2 < w_1 \le (\ln 2) 2^{b_1}$ (since $1 - x \le e^{-x}$ and $1 - x \ge e^{-x - x^2}$ for $x = 2^{-b_1} \le 2^{-10}$). Define the exact fixed rational constant
   $$\lambda^* := \left(1 - \frac{1}{2}(1 - 2^{-b_1})^{-w_1}\right) 2^{b_1} \in [0, 1).$$
   Set $K_1 := (w_1 + 1) b_1 + 1 = O_\gamma(1)$. Define $L_2 \in \mathrm{NP}$ on length $M_1$: if $M_1 = K_1 m$ for some integer $m \ge 1$, parse the input as $(\vec{x}^{(1)}, \dots, \vec{x}^{(w_1 + 1)}, r_{\mathrm{last}})$ with $\vec{x}^{(u)} \in (\{0, 1\}^m)^{b_1}$ and $r_{\mathrm{last}} \in \{0, 1\}^m$, and set
   $$L_2(\vec{x}^{(1)}, \dots, \vec{x}^{(w_1 + 1)}, r_{\mathrm{last}}) := \left(\bigvee_{u=1}^{w_1} \bigwedge_{j=1}^{b_1} (L_{\mathrm{bal}, 2})_m(x_j^{(u)})\right) \;\vee\; \left(\mathbf{1}\bigl[\mathrm{int}(r_{\mathrm{last}}) < \lfloor \lambda^* 2^m \rfloor\bigr] \wedge \bigwedge_{j=1}^{b_1} (L_{\mathrm{bal}, 2})_m(x_j^{(w_1 + 1)})\right);$$
   if $K_1 \nmid M_1$, reject. Clearly $L_2 \in \mathrm{NP}$ because $\lambda^*$ is a fixed rational number and the formula is monotone in $L_{\mathrm{bal}, 2}$. At $M_1^* := K_1 m^*$:
   - *(Bias)* Writing $p_1 = \frac{1}{2} + \eta_1$ and noting the exact identity $(1 - 2^{-b_1})^{w_1}(1 - \lambda^* 2^{-b_1}) = \frac{1}{2}$, the polynomial $P(q, \lambda) := (1 - q^{b_1})^{w_1}(1 - \lambda q^{b_1})$ has bounded partial derivatives on $[0, 1]^2$, so
     $$|\eta_2| := \left|\Pr[(L_2)_{M_1^*} = 0] - \frac{1}{2}\right| = \left|P\bigl(p_1,\; \lambda^* \pm 2^{-m^*}\bigr) - P\bigl(\tfrac{1}{2},\; \lambda^*\bigr)\right| \le O_\gamma\bigl(|\eta_1| + 2^{-m^*}\bigr) = O_\gamma\bigl((M_1^*)^{-(1 - \gamma/6)}\bigr).$$
   - *(Decoding)* $L_2$ differs from plain $\mathrm{Tribes}_{w_1, b_1} \circ (L_{\mathrm{bal}, 2})_{m^*}$ only when the $(w_1+1)$-st clause fires, which occurs with probability $\le p_1^{b_1} \le 2 \cdot 2^{-b_1} \le \frac{\varepsilon_1}{100}$ (for large $n$). Hence any circuit $C_2$ agreeing with $(L_2)_{M_1^*}$ on $\ge \frac{1}{2} + \eta_\kappa$ yields a randomized algorithm $A_1(\vec{x}^{(1)}, \dots, \vec{x}^{(w_1)}; \vec{x}^{(w_1+1)}, r_{\mathrm{last}}) := C_2(\vec{x}^{(1)}, \dots, \vec{x}^{(w_1+1)}, r_{\mathrm{last}})$ agreeing with plain $\mathrm{Tribes}_{w_1, b_1} \circ (L_{\mathrm{bal}, 2})_{m^*}$ on $\ge \frac{1}{2} + \eta_\kappa - \frac{\varepsilon_1}{100} \ge \frac{1}{2} + \varepsilon_1$. Since $|\eta_1| = o(1) \le \frac{\varepsilon_1}{1000 b_1}$, Theorem 2.5a (Regime I) uniformly outputs a $\mathrm{poly}(n)$-size list containing a $(1 - \delta_0)$-approximator to $(L_{\mathrm{bal}, 2})_{m^*}$ with probability $\ge 1 - 2^{-m^*}$.

4. **Round 2 — Optimal-Width Exact-Integer Plain $\mathrm{Tribes}$ ($L_2 \to F$):**  
   For every integer $M_1 \ge 1$ divisible by $K_1$, define the exact integers (with $\ell(M_1) := \lceil \log_2 M_1 \rceil$):
   $$e_2(M_1) := \left\lceil \frac{3g - 1}{3g} \ell(M_1) \right\rceil, \qquad \varepsilon_2(M_1) := 2^{-e_2(M_1)}, \qquad b_2(M_1) := \left\lceil \frac{8g + 1}{4g} e_2(M_1) \right\rceil,$$
   $$w_2(M_1) := s\bigl(b_2(M_1)\bigr), \qquad M_2(M_1) := M_1 \cdot w_2(M_1) \cdot b_2(M_1).$$
   Define $F \subseteq \{0, 1\}^*$ on inputs of length $N$: check in $\mathrm{poly}(\log N)$ deterministic time (via binary search over multiples of $K_1$, since $M_1 \mapsto M_2(M_1)$ is strictly increasing and $s(b_2)$ takes $\mathrm{poly}(b_2) = \mathrm{poly}(\log N)$ time by Proposition 2.0(1)) whether $N = M_2(M_1)$ for some $M_1 \ge 1$ with $K_1 \mid M_1$; if not, reject; otherwise accept iff $\mathrm{Tribes}_{w_2(M_1), b_2(M_1)} \circ (L_2)_{M_1} = 1$. Clearly $F \in \mathrm{NP}$ (nondeterministically guess one satisfied clause index $u \in [w_2]$ and $b_2$ witnesses for $L_2$).

   Verify all hypotheses of Theorem 2.5c (Regime II) at $M_1 = M_1^*$ for sufficiently large $n$:
   - $\varepsilon_2 = 2^{-e_2(M_1^*)} \in \bigl[\frac{1}{4}(M_1^*)^{-(1 - \gamma/3)},\; (M_1^*)^{-(1 - \gamma/3)}\bigr]$ and $b_2(M_1^*) \ge (2 + \kappa)\log_2(1/\varepsilon_2)$ (since $\frac{8g + 1}{4g} = 2 + \frac{\gamma}{4} = 2 + \kappa$).
   - Near-balance (2.1): $b_2 |\eta_2| = O_\gamma((M_1^*)^{-(1 - \gamma/6)} \log M_1^*) \ll \frac{\varepsilon_2}{1000}$, $|\eta_2| \le \frac{\delta}{20 t}$, and $2^{-b_2} \le \varepsilon_2^{2 + \kappa} \ll \frac{\varepsilon_2}{200}$. Also $\log_2(3 D_{\mathrm{pow}}) = O(\log\log M_1^*) \le \frac{\kappa}{4}\log_2(1/\varepsilon_2)$ and $5 \le \frac{\kappa}{4}\log_2(1/\varepsilon_2)$.
   - Final exponent vs $N := M_2(M_1^*)$: since $b_2(M_1^*) \le (2 + \frac{\gamma}{4})(1 - \frac{\gamma}{3})\log_2 M_1^* + O(1) = (2 - \frac{5}{12}\gamma - \frac{1}{12}\gamma^2)\log_2 M_1^* + O(1)$, we have $N = O\bigl((M_1^*)^{3 - \frac{5}{12}\gamma} \log M_1^*\bigr)$. Because
     $$\left(3 - \frac{5}{12}\gamma\right)\!\left(\frac{1}{3} - \gamma\right) = 1 - \frac{113}{36}\gamma + \frac{5}{12}\gamma^2 < 1 - 2\gamma < 1 - \frac{\gamma}{3} \qquad \text{for all } \gamma \in \left(0, \frac{1}{3}\right),$$
     for all sufficiently large $n$ we have $N^{-(1/3 - \gamma)} \ge (M_1^*)^{-(1 - \gamma/3)} \ge \varepsilon_2(M_1^*)$.

5. **Composing the Uniform Reduction:**  
   Given a $\mathrm{BPP}$ algorithm $A$ succeeding on $F$ with probability $\ge \frac{1}{2} + N^{-(1/3 - \gamma)}$ on all sufficiently large $N$, define $\mathcal{M}(1^{n_1})$ ($n_1 = \ell_1(n)$): enumerate all pairs $(i_1, i_2)$ with $0 \le i_1 \le n_1^{t_1}$ and $0 \le i_2 \le (\ell_{\mathrm{maj}, 1/5}(n_1^{t_1 + 1} + i_1))^d$ (polynomially many pairs). For each $(i_1, i_2)$, run Theorem 2.5c (Regime II) on $A$ at length $M_2(K_1 m)$ to obtain a $\mathrm{poly}(n)$-size list $\mathcal{L}_2$ for $L_2$; for each $C_2 \in \mathcal{L}_2$, run Theorem 2.5a (Regime I) to obtain a $\mathrm{poly}(n)$-size list for $L_{\mathrm{bal}, 2}$; apply Lemma 3.2(3) to obtain circuits for $L_{\mathrm{maj}}$, Lemma 3.4(3) (repeated $4n$ times per circuit) to obtain circuits for $L_{\mathrm{bal}, 1}$, and Lemma 3.2(3) again to obtain circuits for $L_1$. Collect all resulting circuits into one list $\mathcal{L}_1$ of size $\mathrm{poly}(n)$. Everything runs in probabilistic polynomial time $\mathrm{poly}(n)$, and at $(i_1^*, i_2^*)$ a union bound guarantees success with probability $\ge 1 - 2^{-n}$ (after $3$ repetitions of $\mathcal{M}$). Proposition 3.1b eliminates the list ambiguity via $\mathrm{NP}$ witness checking, yielding the desired $\mathrm{BPP}$ algorithm $B$ for $L_0$. $\square$

---

### 4.2 Proof of Theorem 1.2 (Balanced $\mathrm{NP}$ Amplification to $\frac{1}{2} - \frac{1}{N^{1/2 - \gamma}}$ with $\mathrm{poly}(n)$ Ambiguity)

Without loss of generality, let $\gamma = \frac{1}{g}$ with integer $g \ge 3$ ($\gamma \in (0, \frac{1}{3}] \subset (0, \frac{1}{2})$), and choose an integer $c \ge 1$ such that $p(n) \le n^c$ for all sufficiently large $n$. Let $L_0 \in \mathrm{NP}$ be **balanced** ($\Pr[(L_0)_n = 1] = \frac{1}{2}$ for all $n \ge 1$).

1. **Exact-Balanced Mild-to-Constant Amplification ($L_0 \to L_{\mathrm{maj}}$):**  
   Apply Lemma 3.4 with integer slope $\sigma := c + 1$ to obtain $L_{\mathrm{maj}} := \mathrm{RecMaj}_{c + 1}(L_0) \in \mathrm{NP}$ on length $m := \ell_{\mathrm{maj}, c + 1}(n) = \mathrm{poly}(n)$. By Lemma 3.4(2), $(L_{\mathrm{maj}})_m$ is **exact balanced** ($\eta_1 = 0$), and since $D_0(n) = (c + 1)\lfloor \log_2 n \rfloor > (c + 1)(\log_2 n - 1)$ implies $2^{-D_0(n)} < 2^{c + 1} n^{-(c + 1)} \le n^{-c} \le \frac{1}{p(n)}$ for all $n \ge 2^{c + 1}$, Lemma 3.4(3) uniformly decodes any circuit with error $\le \delta_1 = 2^{-338}$ on $(L_{\mathrm{maj}})_m$ into a circuit with error $\le \frac{1}{p(n)}$ on $(L_0)_n$ in $\mathrm{poly}(n)$ time.

2. **Round 1 ($L_{\mathrm{maj}} \to L_2$):**  
   Set $\kappa := \frac{\gamma}{2} = \frac{1}{2g} \in (0, \frac{1}{6}] \subset (0, \frac{1}{4}]$ and apply the identical Round-1 balancing-clause construction of §4.1(3) directly to $L_{\mathrm{maj}}$ with target error $\delta_0 := \delta_1 = 2^{-338}$. Because $(L_{\mathrm{maj}})_m$ is **exact balanced** ($\eta_1 = 0$), at $M_1 := K_1 m$ the language $L_2 \in \mathrm{NP}$ has bias $|\eta_2| \le 2^{-m} = 2^{-M_1 / K_1}$ (exponentially small!).

3. **Round 2 ($L_2 \to F$):**  
   Set the integer $D_* := 2 g = \frac{2}{\gamma} \ge 6$. For every integer $M_1 \ge 1$ divisible by $K_1$, define exact integers:
   $$e_2(M_1) := D_* \lceil \log_2 M_1 \rceil, \qquad \varepsilon_2(M_1) := 2^{-e_2(M_1)}, \qquad b_2(M_1) := \left\lceil \frac{4g + 1}{2g} e_2(M_1) \right\rceil,$$
   $$w_2(M_1) := s\bigl(b_2(M_1)\bigr), \qquad M_2(M_1) := M_1 \cdot w_2(M_1) \cdot b_2(M_1),$$
   and define $F \in \mathrm{NP}$ on length $N = M_2(M_1)$ as $\mathrm{Tribes}_{w_2(M_1), b_2(M_1)} \circ (L_2)_{M_1}$ (rejecting lengths not of this form).
   - Near-balance holds with huge margin because $b_2 |\eta_2| = O(2^{-M_1 / K_1} \log M_1) \ll M_1^{-D_*} \le 2^{D_*} \varepsilon_2(M_1)$.
   - Since $\frac{4g + 1}{2g} = 2 + \frac{\gamma}{2} = 2 + \kappa$, we have $N = M_2(M_1) = O\bigl(M_1^{1 + (2 + \gamma/2) D_*} \log M_1\bigr)$, and
     $$\bigl(1 + (2 + \tfrac{\gamma}{2}) D_*\bigr)\!\left(\tfrac{1}{2} - \gamma\right) = \left(\frac{4}{\gamma} + 2\right)\!\left(\frac{1}{2} - \gamma\right) = \frac{2}{\gamma} - 3 - 2\gamma = D_* - 3 - 2\gamma < D_* - 1.$$
     Therefore $N^{-(1/2 - \gamma)} \ge M_1^{-(D_* - 1)} \ge M_1^{-D_*} \ge \varepsilon_2(M_1)$ for all sufficiently large $M_1$.

   For all $n \ge n_0$ (above the fixed threshold where all asymptotic inequalities above hold), chaining Theorem 2.5c (Regime II) $\to$ Theorem 2.5a (Regime I) $\to$ Lemma 3.4(3) (repeated $4n$ times) outputs in probabilistic polynomial time a $\mathrm{poly}(n)$-size list of deterministic circuits containing, with probability $\ge 1 - 2^{-n}$, a $(1 - \frac{1}{p(n)})$-approximator to $(L_0)_n$; the finitely many lengths $n < n_0$ are handled by a fixed constant-size hardcoded truth-table circuit for $(L_0)_n$. $\square$

---

## 5. Compatibility with Known Barriers and Remaining Open Directions

Our theorems respect every known impossibility result in hardness amplification:

- **Unique-decoding uniform barriers (`Trevisan–Vadhan 2002/2007`, `Viola 2005`):** Those bar list-size-$1$ uniform decoding beyond $\frac{3}{4}$. Our $\mathrm{Tribes}$ engine (Theorems 2.5a, 2.5c) is a **list-decoder** producing $\mathrm{poly}(n)$ circuits; Theorem 1.1 eliminates list ambiguity non-black-box via `[BDCGL92]` search-to-decision and $\mathrm{NP}$ witness checking (Proposition 3.1b).
- **Monotone bias and query barriers (`Healy–Vadhan–Viola 2006` §§7.1–7.2; `attack-255` Theorem 3):** HVV §7.1 and Russo–Margulis + Poincaré prove that monotone black-box combiners cannot amplify $\eta$-bias-uncertain functions beyond $\frac{1}{2} - \frac{\eta}{2}$; Theorem 1.1 handles unbalanced $L_0$ via unary padding enumeration ($\eta \approx 1/m$) and witness checking, reaching $\frac{1}{2} - \frac{1}{N^{1/3 - \gamma}}$, which matches O'Donnell's non-uniform unbalanced ceiling. HVV §7.2 bars monotone $k$-query combiners beyond $\frac{1}{2} - \frac{1}{k}$; our Round-2 $\mathrm{Tribes}$ makes $k = w_2 b_2 \approx N / M_1$ queries and stays strictly below $\frac{1}{2} - \frac{1}{k}$.
- **Majority and query lower bounds (`Shaltiel–Viola 2010`):** Our $\mathrm{BPP}$ reduction computes thresholds and makes $\mathrm{poly}(w, 1/\varepsilon)$ queries.
- **Monotone ECC distance bounds (`BKS 2006`, `GMOR 2015`):** `BKS 2006` bars monotone ECCs with constant worst-case relative distance over all of $\{0, 1\}^k$, and `GMOR 2015` (TCC 2015 / ECCC TR15-008) proves optimal-distance ECCs require $\log n - O(1)$ negations; our decoder operates on $\mathrm{Tribes}_{w, b} \circ f^{\otimes wb}$ over the product distribution without worst-case encoding.

**What is not established:** Reaching $\frac{1}{2} - \frac{1}{N^d}$ for arbitrarily large constant $d$ (or $\frac{1}{2} - N^{-\omega(1)}$) uniformly inside $\mathrm{NP}$ remains open: for unbalanced $\mathrm{NP}$ languages, surpassing $\frac{1}{2} - \frac{1}{N}$ is open even non-uniformly against $\mathrm{P/poly}$; for balanced $\mathrm{NP}$ languages, derandomizing the $w_2$ clauses uniformly (as `HVV06` does non-uniformly) remains an open problem.

---

## 6. Mechanical Verification (`verify.py`)

The accompanying pure-stdlib, exact-arithmetic (`int`/`Fraction` only; zero `float`, zero `complex`, zero `ast.Div`, zero `ast.Pow`) script `verify.py` verifies all algebraic identities, exact rational inequalities, exact dyadic parameters, and finite end-to-end instances:

```bash
.venv/bin/python -B -W error -u targets/trevisan-2003-uniform-hardness-amplification/verify.py
```

- **Suite 0:** AST purity self-check (`0` floats, `0` complex, `0` `ast.Div`, `0` `ast.Pow`, pure stdlib imports).
- **Suite 1:** Exact Efron–Stein Parseval identity, closed-form $\mathrm{Tribes}$ spectrum (Lemma 2.1), and exact rational $D, D_{\mathrm{pow}}$ tail bounds across $\varepsilon \in \{10^{-1}, \dots, 10^{-12}\}$.
- **Suite 2:** Exact 256-state double-adversary verification of dyadic noisy block-influence $\Delta_u(X)$ (Lemma 2.2), certifying both exact energy bounds and strict noise suppression of irrelevant high-degree parity.
- **Suite 3:** Exact finite certified-interval verification of the KL-divergence chain rule, lower-tail bound $\Pr[q_{r-1} < \mu_{\min}] \le \mu_{\min}/P_{\mathrm{good}}$, and Claim 2.5b (DPI random-threshold accuracy bound) across balanced and unbalanced domains (Lemmas 2.3–2.4 & Claim 2.5b).
- **Suite 4:** Exact rational verification of $s(b)$ and all Proposition 2.0 near-balance inequalities, plus Round-1 balancing clause $\lambda^* \in [0, 1)$ identity.
- **Suite 5:** Exact integer verification of Stirling's bound (Lemma 3.3) and dyadic recursive majority (Lemma 3.4) for both $\sigma = 1/5$ (Theorem 1.1) and $\sigma = c \in \{1, 2, 5\}$ (Theorem 1.2).
- **Suite 6:** Exact rational verification of all exponent towers and constants in Theorem 1.1 ($\frac{1}{2} - \frac{1}{N^{1/3 - \gamma}}$) and Theorem 1.2 ($\frac{1}{2} - \frac{1}{N^{1/2 - \gamma}}$) for $g \in \{3, 4, 5, 10, 50, 100\}$.
- **Suite 7:** End-to-end zero-float execution of the black-box noisy block-influence rejection sampler + KL conditional ratio predictor on concrete adversaries (including a non-monotone parity-switching decoy adversary), recovering $\ge 90\%$ accurate circuits with zero access to $f$.
