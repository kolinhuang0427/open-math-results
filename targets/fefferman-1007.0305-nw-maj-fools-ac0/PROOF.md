# Unconditional Proof of the Fefferman–Umans / FSUV Conjecture: The Majority Nisan–Wigderson Generator Fools $\mathsf{AC}^0$

## 1. Statement of the Conjecture and Main Results

### 1.1 Primary Sources and Verbatim Statement

In **Bill Fefferman and Christopher Umans**, *"Pseudorandom generators and the BQP vs. PH problem"*, `arXiv:1007.0305` (2010), Section 1 (`main.tex` L94–118), and subsequently as **Conjecture 2.6** in **Bill Fefferman, Ronen Shaltiel, Christopher Umans, and Emanuele Viola**, *"On Beating the Hybrid Argument"*, *ITCS* 2012 (`DOI:10.1145/2090236.2090273`) and *Theory of Computing* **9**(26):809–843, 2013 (`DOI:10.4086/toc.2013.v009a026`, cited below as `FSUV13`), the authors define the Nisan–Wigderson (NW) pseudorandom generator instantiated with the majority function on an $(\ell, p)$-design and formulate the following conjecture:

> **Definition** (`1007.0305/main.tex` L94–106; `FSUV13` Definitions 2.4–2.5). A set family $\mathcal{D} = \{S_1, S_2, \ldots, S_m\}$ of subsets of a universe $[t]$ is an *$(\ell, p)$-design* if $|S_i| = \ell$ for every $i \in [m]$ and $|S_i \cap S_{i'}| \le p$ for all $1 \le i < i' \le m$. Given a Boolean function $f : \{-1, +1\}^\ell \to \{-1, +1\}$, the *NW pseudorandom generator* associated with $\mathcal{D}$ and $f$ is
> $$
> NW_{\mathcal{D}}^{f}(x) := \big(f_1(x|_{S_1}), f_2(x|_{S_2}), \ldots, f_m(x|_{S_m})\big) \in \{-1, +1\}^m,
> $$
> where each $f_i$ is the function $f$ with a fixed set of its inputs negated (`main.tex` Footnote 1, L101), i.e., $f_i(x|_{S_i}) = f\big((\sigma_{i, k} x_k)_{k \in S_i}\big)$ for fixed signs $\sigma_i = (\sigma_{i, k})_{k \in S_i} \in \{-1, +1\}^{S_i}$, and $x|_{S_i}$ denotes the projection of $x \in \{-1, +1\}^t$ onto $S_i$.

> **Conjecture 1** (`1007.0305/main.tex`, `\label{conj:ours}`, L108–112; `FSUV13` Conjecture 2.6).
> *Let $\mathcal{D} = \{S_1, S_2, \ldots, S_m\}$ be an $(\ell, O(1))$-design in a universe of size $t \le \operatorname{poly}(\ell)$, with $m \le \operatorname{poly}(\ell)$. Then for every constant-depth circuit $C$ of size at most $\exp(\operatorname{poly}\log m)$,*
> $$
> \big|\Pr[C(U_{t+m}) = 1] - \Pr[C(U_t, NW_{\mathcal{D}}^{\mathrm{majority}}(U_t)) = 1]\big| \le o(1).
> $$

Here $U_r$ denotes the uniform distribution on $\{-1, +1\}^r$ (equivalently $\{0, 1\}^r$), and $\mathrm{majority}_\ell : \{-1, +1\}^\ell \to \{-1, +1\}$ maps $z \in \{-1, +1\}^\ell$ to $+1$ if $\sum_{k=1}^\ell z_k > 0$, to $-1$ if $\sum_{k=1}^\ell z_k < 0$, and—when $\ell$ is even and $\sum_{k=1}^\ell z_k = 0$—to an arbitrary fixed tie-breaking convention (in fact, our proof covers any tie-breaking value $\tau_i \in [-1, +1]$, including deterministic $+1$ as in $\sum \ge 0$, deterministic $-1$, or independent unbiased randomized tie-breaking $\tau_i = 0$).

In `FSUV13` Section 4, the conjecture was resolved only in the *disjoint* special case $p = 0$ (i.e., $m$ independent copies of $(U_\ell, \mathrm{majority}_\ell(U_\ell))$) via resamplability. The general $(\ell, O(1))$-design conjecture remained open even after the oracle separation $\mathsf{BQP}^O \not\subseteq \mathsf{PH}^O$ was proved via a smoothed Gaussian Forrelation distribution by Raz and Tal (*STOC* 2019 / *J. ACM* 2022).

### 1.2 Main Theorem and Corollary

We unconditionally prove Conjecture 1 (`FSUV13` Conjecture 2.6) in full generality—in fact, allowing polynomial universe and output length $t, m \le \ell^A$, quasipolynomial size $s \le \exp((\log \ell)^c)$, arbitrary fixed input negations, arbitrary even-$\ell$ tie-breaking, and pairwise design intersections up to $p \le \ell^{1/20}$:

**Theorem 1 (Unconditional Resolution of Conjecture 1 / `FSUV13` Conjecture 2.6).**
*Fix constants $A \ge 1$, $d \ge 1$, and $c \ge 1$. There exist constants $\ell_0 = \ell_0(A, d, c) \ge 16$ and $C_0 = C_0(A, d, c) > 0$ such that the following holds. For every integer $\ell \ge \ell_0$, every integer $p$ with $0 \le p \le \ell^{1/20}$, every $(\ell, p)$-design $\mathcal{D} = \{S_1, \dots, S_m\}$ on $[t]$ with $t \le \ell^A$ and $0 \le m \le \ell^A$, every choice of fixed input signs $\sigma_i \in \{-1, +1\}^{S_i}$ and even-$\ell$ tie-breaking expectations $\tau_i \in [-1, +1]$ ($i \in [m]$), and every depth-$d$ $\mathsf{AC}^0$ circuit $C : \{-1, +1\}^{t+m} \to \{0, 1\}$ of size $s \le \exp((\log \ell)^c)$ (where $\log$ denotes natural logarithm),*
$$
\Big|\Pr\big[C(U_{t+m}) = 1\big] - \Pr\big[C\big(U_t, NW_{\mathcal{D}}^{\mathrm{majority}}(U_t)\big) = 1\big]\Big|
\le C_0 \cdot \ell^{-\frac{1}{20(d+1)}} (\log \ell)^{C_1},
$$
*where $C_1 = C_1(d, c) := 2(3d + 4)(2c - 1) + 2$. In particular, for any $p \le \ell^{1/20}$ (hence any $p = O(1)$), $t, m \le \operatorname{poly}(\ell)$, and constant-depth circuit $C$ of size at most $\exp(\operatorname{poly}\log m)$, the distinguishing advantage is $\ell^{-\Omega_d(1)} = o(1)$.*

Combined with Theorems 3.2 and 4.4 and Appendix C of Fefferman–Umans (`arXiv:1007.0305`; `FSUV13` Section 2), Theorem 1 immediately completes the Fefferman–Umans NW-Majority program:

**Corollary 2 (NW-Majority Oracle Separation of $\mathsf{BQP}$ and $\mathsf{PH}$).**
*For the Fefferman–Umans paired-lines unitary matrix family $A$ of dimension $N = q^2$ (with $q = 2^r$, row support size $\ell = 2q$, design parameter $p = 4$, and $M = N/2$ active rows), the distribution $D_{A, N/2} = (U_N, NW_{\mathcal{D}}^{\mathrm{majority}}(U_N), U_{N/2})$ is distinguished from $U_{2N}$ with $\Omega(1)$ advantage by a uniform $\mathsf{BQLOGTIME}$ algorithm (`1007.0305` Theorem 3.2), yet $o(1)$-fools every constant-depth circuit of size $\exp(\operatorname{poly}\log N)$ (by Theorem 1, conditioning on the independent suffix $U_{N/2}$). Consequently (`1007.0305` Appendix C; `FSUV13` §2.6), there exists an oracle $O$ derived from $D_{A, N/2}$ relative to which $\mathsf{BQP}^O \not\subseteq \mathsf{PH}^O$.*

### 1.3 Proof Overview

The proof overcomes the classical hybrid-argument bottleneck ($m/\sqrt{\ell} \gg 1$) and the hard-threshold boundary barrier in three steps:

1. **Jacobi Diffusion and Itô–Tal Fooling up to $T = \ln(\ell/K)$ (§2–§4).** We drive $t$ independent seed coordinates via the Jacobi (Wright–Fisher) diffusion $dx_j(s) = \sqrt{1 - x_j(s)^2}\,dB_j(s)$ ($x_j(0) = 0$), which stays in $[-1, 1]$, has exact variance decay $\mathbb{E}[1 - x_j(s)^2] = e^{-s}$, and converges almost surely to $X = x(\infty) \sim U_t$. Stopping at $T = \ln(\ell / K)$ with $K = \ell^{1/10}$ leaves variance $V_i(s) \approx \ell e^{-s} \ge K$ in every set $S_i$. We track both the binary multilinear martingales $y_i(s) = \mathbb{E}[f_i(X|_{S_i}) \mid \mathcal{F}_s]$ and a pair of *trit-restriction* martingales: quadratic two-copy seed probabilities $p_j^*(s) = \frac{1}{2}(1 - x_j(s)^2)e^{-(T-s)}$, $p_j^\pm(s) = \frac{1 \pm x_j(s)}{2} - \frac{1}{4}(1 - x_j(s)^2)e^{-(T-s)}$ (whose exact derivative ratios $\frac{(1 - x_j^2)|\partial_x p_j^\bullet|}{p_j^\bullet} \le 4$ have **no** singularity at $s = T$), and shifted-threshold majority probabilities $y_i^\pm(s) = \Pr[\pm \sum_{k \in S_i}\sigma_{i,k}X_k > \theta \mid \mathcal{F}_s]$ with $\theta = 2\lceil 10\sqrt{K\log M}\rceil$. Using an exact 3-point simplex decomposition into Boolean restrictions (Lemma 2.2), Tal's $L_{1, 2}$ bound for $\mathsf{AC}^0$ (Lemma 2.1), and a unified Poisson-Binomial characteristic-function + exponential-tilting + Berry–Esseen ratio bound (Lemma 3.1), Itô's lemma proves simultaneously that:
   - the stopped rounded distribution $\mu_T$ fools $C$ up to $o(1)$, and
   - the trit restriction $\rho^{(T)} \sim \mathcal{D}_T$ fools *every* constant-depth quasipolynomial-size trit circuit $G : \{+1, -1, *\}^{t+m} \to \{0, 1\}$ relative to the exact uniform product random restriction $\mathcal{U}_T = \mathcal{R}_{q_X} \otimes \mathcal{R}_{q_Y}$ with survival probabilities $q_X = \frac{1}{2}\ell^{-9/10}$ and $q_Y \le O(\ell^{-9/20}\sqrt{\log M})$.
2. **Simultaneous Consistency Coupling (§5).** Generating $\rho_X(j)$ from two conditionally independent copies $(X_j, \widetilde{X}_j)$ given $\mathcal{F}_T$ guarantees $\rho_X(j) = X_j$ with probability $1$ whenever $\rho_X(j) \neq *$, while Bernstein's inequality on $V_i(T) \le 2K$ ensures $\rho_Y(i) = Y_i^{(\infty)} = Y_i^{(T)}$ simultaneously across all fixed $i \in [m]$ with probability $1 - O(M^{-19})$. Hence $|\Pr_{\mu_\infty}[C=1] - \Pr_{\mu_T}[C=1]| \le \Pr_{\mathcal{D}_T}[C|_\rho \text{ non-constant}] + O(M^{-19})$.
3. **Constant-Depth Quasipolynomial-Size Sound Certificate $G_\kappa(\rho)$ (§6–§7).** One cannot condition worst-case on $\mathcal{F}_T$ to close $\mu_T \to \mu_\infty$ (since $|S_i \cap R| \approx \ell^{1/10}$ and, for $d_{\max} \gg \sqrt{\ell}$, every remaining seed bit belongs to many uncertain sets). Instead, we decompose $\mathcal{U}_T$ into $d + 1$ independent cumulative uniform restrictions via an independent stage map $\kappa : [t+m] \to [d+1]$ with per-stage survival probability $q_{\mathrm{stage}} \le \ell^{-2/(5(d+1))}$. Setting canonical decision tree (CDT) depth $D = \lceil \frac{10(d+1)\max(\log s_0, \log M)}{\log \ell} \rceil = O((\log\ell)^{c-1})$, we build a layered parallel-witness $\mathsf{AC}^0$ circuit $G_\kappa(\rho)$ of depth $\le 3d + 5$ and size $\exp(O((\log\ell)^{2c-1}))$ that deterministically certifies $G_\kappa(\rho) = 0 \implies C|_\rho \text{ constant}$, while Razborov's Switching Lemma for uneven survival probabilities gives $\mathbb{E}_\kappa[\Pr_{\mathcal{U}_T}[G_\kappa(\rho) = 1]] = O(D q_{\mathrm{stage}} + d M^{-2})$. Applying $\mathcal{D}_T \approx_{\mathsf{AC}^0} \mathcal{U}_T$ to $G_\kappa$ and averaging over $\kappa$ yields $\Pr_{\mathcal{D}_T}[C|_\rho \text{ non-constant}] = o(1)$, completing the proof.

---

## 2. Preliminaries: Layered $\mathsf{AC}^0$, Fourier $L_{1, 2}$, and Simplex Decomposition

Throughout, $\log$ denotes the natural logarithm $\ln$, and $\log_2$ the base-$2$ logarithm. For a circuit $C$ of depth at most $d$ and size $s$ (number of unbounded fan-in $\mathrm{AND}$, $\mathrm{OR}$, and $\mathrm{NOT}$ gates) on $N = t + m$ inputs, pushing $\mathrm{NOT}$ gates to the input literals via De Morgan's laws at most doubles the number of internal gates (to $\le 2s$), and inserting unary pass-through gates along skip-edges (and padding above the output if the circuit has depth $< d$) yields an equivalent **layered alternating** circuit of exact depth $d$ whose total node count across Layers $0, 1, \dots, d$ (including all $2N + 2$ input literals and constants at Layer $0$, plus up to $(d - 1)(2N + 2)$ pass-through copies of Layer-$0$ leaves and up to $d \cdot 2s$ internal/pass-through gates) satisfies $s_0 \le 2 d s + 2 d (N + 1)$, in which:
- Layer $0$ consists of the $2N + 2$ input literals and constants $\{0, 1\}$;
- Every gate $v$ at Layer $k \in \{1, \dots, d\}$ is an unbounded fan-in $\mathrm{OR}$ or $\mathrm{AND}$ gate whose children all lie in Layer $k - 1$ (so $|\mathrm{in}(v)| \le s_0$ for all $k \in \{1, \dots, d\}$);
- Layer $d$ consists of the single output gate $v_{\mathrm{top}}$.

For a Boolean function $f : \{-1, +1\}^N \to \{0, 1\}$, its Walsh–Fourier expansion is $f(x) = \sum_{S \subseteq [N]} \widehat{f}(S) \prod_{u \in S} x_u$, where $\widehat{f}(S) = \mathbb{E}_{x \sim U_N}[f(x)\prod_{u \in S} x_u]$. We write $L_{1, k}(f) := \sum_{|S| = k} |\widehat{f}(S)|$ and $W^{\ge k}(f) := \sum_{|S| \ge k} \widehat{f}(S)^2$.

### Lemma 2.1 (Level-1 and Level-2 Fourier $L_1$ Bounds for $\mathsf{AC}^0$)
*There exists an absolute constant $C_{\mathrm{Tal}} \ge 1$ such that for every Boolean function $f : \{-1, +1\}^N \to \{0, 1\}$ computed by an $\mathsf{AC}^0$ circuit of depth $d' \ge 1$ and size $s' \ge 1$, letting $\tilde{s}' := \max(s', 2)$,*
$$
L_{1, 1}(f) \le 6 \big(C_{\mathrm{Tal}} \log_2 \tilde{s}'\big)^{d' - 1}
\qquad \text{and} \qquad
L_{1, 2}(f) \le 20 \big(C_{\mathrm{Tal}} \log_2 \tilde{s}'\big)^{2(d' - 1)}.
$$

**Proof.**
By Tal (*CCC* 2017, `DOI:10.4230/LIPIcs.CCC.2017.15`, Theorem 1.1), there is an absolute constant $C_{\mathrm{Tal}} \ge 1$ such that, setting $H := \big(C_{\mathrm{Tal}} \log_2 \tilde{s}'\big)^{d' - 1} \ge 1$, every depth-$d'$, size-$s'$ $\mathsf{AC}^0$ circuit $f : \{-1, +1\}^N \to \{0, 1\}$ satisfies
$$
W^{\ge k}(f) \le 2 \cdot 2^{-k / H} \qquad \text{for all } k \ge 1.
$$
(Tal states this for $\{-1, +1\}$-valued circuits with bound $2 \cdot 2^{-k/H}$; for $\{0, 1\}$-valued $f = (1 + g)/2$, $\widehat{f}(S) = \frac{1}{2}\widehat{g}(S)$ for all $S \neq \emptyset$, so $W^{\ge k}(f) = \frac{1}{4} W^{\ge k}(g) \le 2 \cdot 2^{-k/H}$ a fortiori.)

For any $u \in [N]$, define the discrete derivative $D_{\{u\}} f(x) := \frac{1}{2}(f(x^{u \leftarrow +1}) - f(x^{u \leftarrow -1})) \in \{0, \pm \frac{1}{2}\}$, where $x^{u \leftarrow b}$ replaces coordinate $u$ by $b$. Since $|D_{\{u\}} f(x)| \le 2 (D_{\{u\}} f(x))^2$ pointwise and $\widehat{f}(\{u\}) = \mathbb{E}_x[D_{\{u\}} f(x)]$, Parseval's identity gives
$$
L_{1, 1}(f) = \sum_{u=1}^N |\widehat{f}(\{u\})| \le 2 \sum_{u=1}^N \mathbb{E}_x\big[(D_{\{u\}} f(x))^2\big]
= 2 \sum_{T \subseteq [N]} |T| \widehat{f}(T)^2 = 2 \sum_{k=1}^N W^{\ge k}(f).
$$
Since $2^{1/H} - 1 \ge (\ln 2)/H$, we get
$$
L_{1, 1}(f) \le 4 \sum_{k=1}^\infty 2^{-k/H} = \frac{4}{2^{1/H} - 1} \le \frac{4}{\ln 2} H \le 6 H = 6 \big(C_{\mathrm{Tal}} \log_2 \tilde{s}'\big)^{d' - 1}.
$$
Similarly, for any $1 \le u < v \le N$, the second discrete derivative
$$
D_{\{u, v\}} f(x) := \frac{1}{4}\Big(f(x^{u+, v+}) - f(x^{u+, v-}) - f(x^{u-, v+}) + f(x^{u-, v-})\Big)
$$
takes values in $\{0, \pm \frac{1}{4}, \pm \frac{1}{2}\}$ because $f \in \{0, 1\}$. Therefore $|D_{\{u, v\}} f(x)| \le 4 (D_{\{u, v\}} f(x))^2$ pointwise. Taking expectations and summing over all $\binom{N}{2}$ pairs yields
$$
L_{1, 2}(f) = \sum_{1 \le u < v \le N} |\widehat{f}(\{u, v\})| \le 4 \sum_{1 \le u < v \le N} \mathbb{E}_x\big[(D_{\{u, v\}} f(x))^2\big]
= 4 \sum_{T \subseteq [N]} \binom{|T|}{2} \widehat{f}(T)^2 = 4 \sum_{k=2}^N (k - 1) W^{\ge k}(f).
$$
Letting $\lambda := (\ln 2)/H > 0$ and using $\sinh(\lambda/2) \ge \lambda/2$, we compute
$$
\sum_{k=2}^N (k - 1) 2^{-k/H} \le e^{-\lambda} \sum_{j=1}^\infty j e^{-j\lambda}
= \frac{e^{-2\lambda}}{(1 - e^{-\lambda})^2} = \frac{e^{-\lambda}}{(2\sinh(\lambda/2))^2} \le \frac{1}{\lambda^2} = \frac{H^2}{(\ln 2)^2}.
$$
Hence $L_{1, 2}(f) \le 8 \cdot \frac{H^2}{(\ln 2)^2} \le 20 H^2 = 20 \big(C_{\mathrm{Tal}} \log_2 \tilde{s}'\big)^{2(d' - 1)}$ (since $8 / (\ln 2)^2 < 16.66 < 20$). $\square$

### Lemma 2.2 (Exact Three-Point Simplex Decomposition and Multilinear Hessian Bound)
*Let $\Delta_2 := \{p = (p^+, p^-, p^*) \in [0, 1]^3 : p^+ + p^- + p^* = 1\}$. Let $G : \{+1, -1, *\}^N \to \{0, 1\}$ be computed by a depth-$d'$, size-$s'$ $\mathsf{AC}^0$ circuit taking the $3N$ indicator literals $\mathbf{1}[\rho_u = \gamma]$ ($u \in [N], \gamma \in \{+, -, *\}$) and their negations as leaves, and let $\widetilde{G}(\mathbf{p}) := \sum_{\rho \in \{+, -, *\}^N} G(\rho) \prod_{u=1}^N p_u^{\rho_u}$ be its multilinear extension to $(\Delta_2)^N$.*

*Fix any point $\mathbf{p} = (p_1, \dots, p_N) \in (\Delta_2)^N$. For each $u \in [N]$, pick $a_u \in \arg\max_{\gamma \in \{+, -, *\}} p_u^\gamma$ and write $\{b_u, c_u\} = \{+, -, *\} \setminus \{a_u\}$. For $u < v$ and $\alpha \in \{b_u, c_u\}$, $\beta \in \{b_v, c_v\}$, set*
$$
\Delta_{u, v}^{(a_u, \alpha;\, a_v, \beta)} \widetilde{G}(\mathbf{p})
:= \frac{\partial^2 \widetilde{G}}{\partial p_u^\alpha \partial p_v^\beta}(\mathbf{p})
 - \frac{\partial^2 \widetilde{G}}{\partial p_u^\alpha \partial p_v^{a_v}}(\mathbf{p})
 - \frac{\partial^2 \widetilde{G}}{\partial p_u^{a_u} \partial p_v^\beta}(\mathbf{p})
 + \frac{\partial^2 \widetilde{G}}{\partial p_u^{a_u} \partial p_v^{a_v}}(\mathbf{p}).
$$
*Then:*
1. *(Pointwise bound)* $|\Delta_{u, v}^{(a_u, \alpha;\, a_v, \beta)} \widetilde{G}(\mathbf{p})| \le 2$ for all $u < v$ and $\alpha, \beta$.
2. *(Hessian $L_{1, 2}$ bound)* For any real array $\big(M_{(u, \alpha), (v, \beta)}\big)$ supported on pairs $(u < v, \alpha \in \{b_u, c_u\}, \beta \in \{b_v, c_v\})$ with $p_u^\alpha > 0$ and $p_v^\beta > 0$,
$$
\left| \sum_{1 \le u < v \le N} \sum_{\alpha \in \{b_u, c_u\}} \sum_{\beta \in \{b_v, c_v\}} \Delta_{u, v}^{(a_u, \alpha;\, a_v, \beta)} \widetilde{G}(\mathbf{p}) \cdot M_{(u, \alpha), (v, \beta)} \right|
\le 9 \cdot L_{1, 2}(d', s') \cdot \max_{\substack{u < v,\, \alpha \in \{b_u, c_u\},\, \beta \in \{b_v, c_v\} \\ M_{(u, \alpha), (v, \beta)} \neq 0}} \frac{|M_{(u, \alpha), (v, \beta)}|}{p_u^\alpha \, p_v^\beta},
$$
*where $L_{1, 2}(d', s') := \sup\{L_{1, 2}(f) : f : \{-1, +1\}^N \to \{0, 1\} \text{ has depth } \le d', \text{ size } \le s'\} \le 20 \big(C_{\mathrm{Tal}} \log_2 \max(s', 2)\big)^{2(d' - 1)}$.*

**Proof.**
For (1), $\Delta_{u, v}^{(a_u, \alpha;\, a_v, \beta)} \widetilde{G}(\mathbf{p})$ is the expectation over $\rho_{-u, -v} \sim \prod_{w \notin \{u, v\}} p_w$ of
$$
G(\rho_{-u,-v}, \alpha, \beta) - G(\rho_{-u,-v}, \alpha, a_v) - G(\rho_{-u,-v}, a_u, \beta) + G(\rho_{-u,-v}, a_u, a_v) \in [-2, 2],
$$
since $G \in \{0, 1\}$.

For (2), decompose each $p_u = (p_u^{a_u}, p_u^{b_u}, p_u^{c_u}) \in \Delta_2$ (with $p_u^{a_u} \ge p_u^{b_u} \ge p_u^{c_u} \ge 0$, relabeling $b_u, c_u$ if necessary) into a convex combination of $1$-bit uniform distributions and point masses:
- **Case 1 ($p_u^{a_u} \ge \frac{1}{2}$):** Then $2 p_u^{b_u} + 2 p_u^{c_u} = 2(1 - p_u^{a_u}) \le 1$, so
  $$
  p_u = w_{a_u b_u}\, \mathrm{Unif}\{a_u, b_u\} + w_{a_u c_u}\, \mathrm{Unif}\{a_u, c_u\} + (1 - 2 p_u^{b_u} - 2 p_u^{c_u})\, \delta_{a_u},
  $$
  with $w_{a_u b_u} = 2 p_u^{b_u} \ge \frac{2}{3} p_u^{b_u}$ and $w_{a_u c_u} = 2 p_u^{c_u} \ge p_u^{c_u}$.
- **Case 2 ($p_u^{a_u} < \frac{1}{2}$):** Then $p_u^{b_u} + p_u^{c_u} > \frac{1}{2}$, so all three weights
  $$
  w_{a_u b_u} := p_u^{a_u} + p_u^{b_u} - p_u^{c_u}, \quad
  w_{a_u c_u} := p_u^{a_u} + p_u^{c_u} - p_u^{b_u}, \quad
  w_{b_u c_u} := p_u^{b_u} + p_u^{c_u} - p_u^{a_u}
  $$
  are nonnegative and sum to $1$, giving $p_u = w_{a_u b_u} \mathrm{Unif}\{a_u, b_u\} + w_{a_u c_u} \mathrm{Unif}\{a_u, c_u\} + w_{b_u c_u} \mathrm{Unif}\{b_u, c_u\}$. Since $p_u^{c_u} \le \frac{1}{3}$ and $p_u^{b_u} \le \frac{1}{2}$, we have $w_{a_u b_u} = 1 - 2 p_u^{c_u} \ge \frac{1}{3} \ge \frac{2}{3} p_u^{b_u}$; and since $p_u^{a_u} \ge p_u^{b_u}$, we have $w_{a_u c_u} = (p_u^{a_u} - p_u^{b_u}) + p_u^{c_u} \ge p_u^{c_u}$.

In both cases, $w_{a_u \alpha} \ge \frac{2}{3} p_u^\alpha$ for both $\alpha \in \{b_u, c_u\}$!
Now sample a product choice $\omega = (\omega_1, \dots, \omega_N)$ independently across $u \in [N]$ from the above convex combinations. For each realization $\omega$, define the Boolean function $G|_\omega : \{-1, +1\}^N \to \{0, 1\}$ by mapping each bit $z_u \in \{-1, +1\}$ to:
- $a_u$ if $\omega_u = \delta_{a_u}$;
- $a_u$ (when $z_u = -1$) or $\alpha$ (when $z_u = +1$) if $\omega_u = \{a_u, \alpha\}$ ($\alpha \in \{b_u, c_u\}$);
- $b_u$ (when $z_u = -1$) or $c_u$ (when $z_u = +1$) if $\omega_u = \{b_u, c_u\}$.

Under this substitution, each input indicator $\mathbf{1}[\rho_u = \gamma]$ (and its negation) becomes either a constant $\{0, 1\}$, $z_u$, or $\neg z_u$, so $G|_\omega$ is computed by an $\mathsf{AC}^0$ circuit of depth $\le d'$ and size $\le s'$. Moreover, for any $u < v$, $\alpha \in \{b_u, c_u\}$, $\beta \in \{b_v, c_v\}$ with $p_u^\alpha, p_v^\beta > 0$ (hence $w_{a_u \alpha}, w_{a_v \beta} > 0$), independence of $\omega_1, \dots, \omega_N$ and exact marginal matching on $w \notin \{u, v\}$ give
$$
\mathbb{E}_\omega\Big[\mathbf{1}[\omega_u = \{a_u, \alpha\},\, \omega_v = \{a_v, \beta\}] \cdot \widehat{G|_\omega}(\{u, v\})\Big]
= w_{a_u \alpha} \, w_{a_v \beta} \cdot \frac{1}{4} \Delta_{u, v}^{(a_u, \alpha;\, a_v, \beta)} \widetilde{G}(\mathbf{p}).
$$
Substituting this into the sum and noting that for each fixed $\omega$ and each pair $u < v$, at most **one** pair $(\alpha, \beta) \in \{b_u, c_u\} \times \{b_v, c_v\}$ satisfies $\omega_u = \{a_u, \alpha\}$ and $\omega_v = \{a_v, \beta\}$, we obtain
$$
\begin{aligned}
&\left| \sum_{u < v} \sum_{\alpha, \beta} \Delta_{u, v}^{(a_u, \alpha;\, a_v, \beta)} \widetilde{G}(\mathbf{p}) \cdot M_{(u, \alpha), (v, \beta)} \right| \\
&\quad = \left| \mathbb{E}_\omega\left[ \sum_{u < v} \sum_{\alpha, \beta} \mathbf{1}[\omega_u = \{a_u, \alpha\},\, \omega_v = \{a_v, \beta\}] \cdot \widehat{G|_\omega}(\{u, v\}) \cdot \frac{4 M_{(u, \alpha), (v, \beta)}}{w_{a_u \alpha}\, w_{a_v \beta}} \right] \right| \\
&\quad \le \mathbb{E}_\omega\left[ \sum_{u < v} \big|\widehat{G|_\omega}(\{u, v\})\big| \right] \cdot \max_{M_{(u,\alpha),(v,\beta)} \neq 0} \frac{4 |M_{(u, \alpha), (v, \beta)}|}{(\frac{2}{3} p_u^\alpha)(\frac{2}{3} p_v^\beta)}
\le 9 \cdot L_{1, 2}(d', s') \cdot \max_{M_{(u,\alpha),(v,\beta)} \neq 0} \frac{|M_{(u, \alpha), (v, \beta)}|}{p_u^\alpha \, p_v^\beta}. \quad \square
\end{aligned}
$$

**Remark 2.3 (Binary specialization).** For a binary circuit $C : \{-1, +1\}^N \to \{0, 1\}$ with multilinear extension $C(z)$ on $z \in [-1, 1]^N$, the standard random restriction $\rho$ fixing $z_u \mapsto \mathrm{sgn}(z_u)$ with probability $|z_u|$ and leaving $z_u$ uniform $\{-1, +1\}$ with probability $1 - |z_u|$ is simply Case 1 above with $p_u^* = 0$, $p_u^{\pm} = \frac{1 \pm z_u}{2}$, $w = 1 - |z_u|$. This immediately yields for every $z \in [-1, 1]^N$ and every real array $(M_{u, v})$ supported on $\{u < v : |z_u|, |z_v| < 1\}$:
$$
\left| \sum_{u=1}^N \frac{\partial C}{\partial z_u}(z) \cdot v_u \right| \le L_{1, 1}(d, s) \cdot \max_{v_u \neq 0} \frac{|v_u|}{1 - |z_u|},
\qquad
\left| \sum_{1 \le u < v \le N} \frac{\partial^2 C}{\partial z_u \partial z_v}(z) \cdot M_{u, v} \right| \le L_{1, 2}(d, s) \cdot \max_{M_{u, v} \neq 0} \frac{|M_{u, v}|}{(1 - |z_u|)(1 - |z_v|)}.
$$

---

## 3. Poisson-Binomial Point-to-Tail Bounds

Let $S' = \sum_{k=1}^n B_k$ be a Poisson-Binomial random variable where $B_k \sim \mathrm{Bern}(q_k)$ are independent ($q_k \in [0, 1]$), with mean $m_0 := \sum_{k=1}^n q_k$ and variance $\sigma_0^2 := \sum_{k=1}^n q_k(1 - q_k)$.

### Lemma 3.1 (Point Probability, Tail, and Point-to-Interval Ratio for Poisson-Binomials)
*Let $S' = \sum_{k=1}^n B_k$ be as above with $\sigma_0 > 0$. Then:*
1. *(Anti-concentration)* For every integer $r \in \mathbb{Z}$, $\Pr[S' = r] \le \frac{1}{\sigma_0}$.

*Moreover, if $M \ge 16$ and $\sigma_0 \ge 2500 \sqrt{\log M}$, then:*
2. *(Far tail)* For every integer $r$ with $|r - m_0| > 10 \sqrt{\log M}\, \sigma_0$, $\Pr[S' = r] \le 2 M^{-49}$.
3. *(Point-to-interval ratio)* For every integer $r$ with $|r - m_0| \le 10 \sqrt{\log M}\, \sigma_0$, every shift $a \in \{1, 2\}$, and every integer $L_0$ satisfying
   $$
   20 \le L_0 \le \min\!\left(\left\lfloor \frac{\sigma_0}{120 \sqrt{\log M}} \right\rfloor,\, \left\lfloor \frac{\sigma_0}{3} \right\rfloor\right),
   $$
   we have $[r + a, r + a + L_0] \subseteq [0, n]$, $[r - a - L_0, r - a] \subseteq [0, n]$, and
   $$
   \frac{\Pr[S' = r]}{\Pr[r + a \le S' \le r + a + L_0]} \le \frac{28}{L_0},
   \qquad
   \frac{\Pr[S' = r]}{\Pr[r - a - L_0 \le S' \le r - a]} \le \frac{28}{L_0}.
   $$

**Proof.**
**Part (1).** By Fourier inversion on $\mathbb{Z}$,
$$
\Pr[S' = r] = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{-i r t} \prod_{k=1}^n \big(1 - q_k + q_k e^{it}\big)\, dt.
$$
For every $q \in [0, 1]$ and $t \in [-\pi, \pi]$, we have $|1 - q + q e^{it}|^2 = 1 - 2 q(1 - q)(1 - \cos t)$. By concavity of $\sin$ on $[0, \pi/2]$, $|\sin(t/2)| \ge \frac{2}{\pi} \cdot \frac{|t|}{2}$ for $t \in [-\pi, \pi]$, so $1 - \cos t = 2\sin^2(t/2) \ge \frac{2}{\pi^2} t^2$. Using $\sqrt{1 - u} \le e^{-u/2}$ for $u \in [0, 1]$ gives
$$
\prod_{k=1}^n |1 - q_k + q_k e^{it}| \le \exp\!\left(-\sum_{k=1}^n q_k(1 - q_k)(1 - \cos t)\right) \le \exp\!\left(-\frac{2}{\pi^2} \sigma_0^2 t^2\right).
$$
Therefore,
$$
\Pr[S' = r] \le \frac{1}{2\pi} \int_{-\infty}^{\infty} e^{-\frac{2}{\pi^2} \sigma_0^2 t^2}\, dt = \frac{1}{2\pi} \sqrt{\frac{\pi}{2\sigma_0^2/\pi^2}} = \frac{\sqrt{\pi}}{2\sqrt{2}\,\sigma_0} < \frac{1}{\sigma_0}.
$$

**Part (2).** Since $|B_k - q_k| \le 1$ and $\sum_{k=1}^n \mathrm{Var}(B_k) = \sigma_0^2$, Bernstein's inequality with $u := 10 \sqrt{\log M}\, \sigma_0$ gives
$$
\Pr[S' = r] \le \Pr[|S' - m_0| \ge u] \le 2 \exp\!\left(-\frac{u^2}{2(\sigma_0^2 + u/3)}\right)
= 2 \exp\!\left(-\frac{100 (\log M)}{2\big(1 + \frac{10\sqrt{\log M}}{3\sigma_0}\big)}\right).
$$
Since $\sigma_0 \ge 2500\sqrt{\log M}$, we have $\frac{10\sqrt{\log M}}{3\sigma_0} \le \frac{1}{750}$, so $\frac{100}{2(1 + 1/750)} > 49$, yielding $\Pr[S' = r] \le 2 M^{-49}$.

**Part (3).** By replacing $B_k \mapsto 1 - B_k$ (which preserves $\sigma_0$, replaces $m_0$ by $n - m_0$, and maps $r \mapsto n - r$), it suffices to prove the upper-interval bound $\frac{\Pr[S' = r]}{\Pr[r + a \le S' \le r + a + L_0]} \le \frac{28}{L_0}$.

Let $n_1 := |\{k : q_k = 1\}|$ and $n_0 := |\{k : q_k = 0\}|$. For every $k$ with $0 < q_k < 1$, both $q_k \ge q_k(1 - q_k)$ and $1 - q_k \ge q_k(1 - q_k)$, so
$$
m_0 - n_1 = \sum_{0 < q_k < 1} q_k \ge \sigma_0^2,
\qquad
(n - n_0) - m_0 = \sum_{0 < q_k < 1} (1 - q_k) \ge \sigma_0^2.
$$
Since $M \ge 16$ ($\log M > 2.7$) and $\sigma_0 \ge 2500\sqrt{\log M}$, we have $r' := r + a$ satisfying
$$
|r' - m_0| \le 10 \sqrt{\log M}\, \sigma_0 + 2 \le 11 \sqrt{\log M}\, \sigma_0 \le \frac{11}{2500} \sigma_0^2 < \frac{1}{10} \sigma_0^2,
$$
and $L_0 \le \sigma_0 / 3 < \frac{1}{10}\sigma_0^2$, so $[r', r' + L_0] \subseteq [n_1, n - n_0] \subseteq [0, n]$.

Consider the moment generating function $M(\eta) := \mathbb{E}[e^{\eta S'}] = \prod_{k=1}^n (1 - q_k + q_k e^\eta)$ and the tilted mean
$$
g(\eta) := \frac{d}{d\eta} \log M(\eta) = \sum_{k=1}^n \tilde{q}_k(\eta), \qquad \tilde{q}_k(\eta) := \frac{q_k e^\eta}{1 - q_k + q_k e^\eta}.
$$
Its derivative is the tilted variance
$$
g'(\eta) = \sum_{k=1}^n \tilde{q}_k(\eta)\big(1 - \tilde{q}_k(\eta)\big) = \sum_{k=1}^n \frac{q_k(1 - q_k) e^\eta}{(1 - q_k + q_k e^\eta)^2}.
$$
For all $|\eta| \le \frac{1}{2}$ and all $q_k \in [0, 1]$, we have $e^\eta \in [e^{-1/2}, e^{1/2}]$ and $(1 - q_k + q_k e^\eta)^2 \in [e^{-1}, e^1]$, whence
$$
\frac{1}{5} \sigma_0^2 < e^{-3/2} \sigma_0^2 \le g'(\eta) \le e^{3/2} \sigma_0^2 < 5 \sigma_0^2.
$$
By the Mean Value Theorem, $g([-\frac{1}{2}, \frac{1}{2}])$ contains $[m_0 - \frac{1}{10}\sigma_0^2,\; m_0 + \frac{1}{10}\sigma_0^2] \ni r'$, so there exists a unique $\eta \in [-\frac{1}{2}, \frac{1}{2}]$ with $g(\eta) = r'$, satisfying
$$
|\eta| \le \frac{5 |r' - m_0|}{\sigma_0^2} \le \frac{55 \sqrt{\log M}}{\sigma_0} < \frac{1}{40}.
$$
Let $\tilde{S} = \sum_{k=1}^n \tilde{B}_k$ be the exponentially tilted Poisson-Binomial variable with independent $\tilde{B}_k \sim \mathrm{Bern}(\tilde{q}_k(\eta))$, mean $\tilde{m} = r'$, and variance $\tilde{\sigma}^2 = g'(\eta) \in [\frac{1}{5}\sigma_0^2, 5\sigma_0^2]$. For every integer $k$, $\Pr[S' = k] = M(\eta) e^{-\eta k} \Pr[\tilde{S} = k]$.

Applying Part (1) to $\tilde{S}$ gives
$$
\Pr[S' = r] = M(\eta) e^{-\eta r} \Pr[\tilde{S} = r] \le \frac{M(\eta) e^{-\eta r}}{\tilde{\sigma}}.
$$
On the other hand, for every $k \in [r', r' + L_0]$, we have $0 < k - r = a + (k - r') \le 2 + L_0$, so
$$
-\eta(k - r) \ge -|\eta|(2 + L_0) \ge -\frac{2}{40} - \frac{55\sqrt{\log M}}{\sigma_0} \cdot \frac{\sigma_0}{120\sqrt{\log M}} = -\frac{1}{20} - \frac{11}{24} > -1,
$$
and hence $e^{-\eta k} \ge e^{-1} e^{-\eta r}$. Summing over $k \in [r', r' + L_0]$ yields
$$
\Pr[r + a \le S' \le r + a + L_0] \ge M(\eta) e^{-\eta r} e^{-1} \Pr\big[0 \le \tilde{S} - \tilde{m} \le L_0\big].
$$
Since $|\tilde{B}_k - \tilde{q}_k(\eta)| \le 1$, we have $\mathbb{E}[|\tilde{B}_k - \tilde{q}_k(\eta)|^3] \le \mathrm{Var}(\tilde{B}_k)$, so the Berry–Esseen theorem for non-identically distributed independent summands (with universal constant $C_{\mathrm{BE}} \le 0.56 < 1$; Shevtsova 2010) applied to $\Pr[\tilde{S} - \tilde{m} \le L_0]$ and $\lim_{\varepsilon \to 0^+} \Pr[\tilde{S} - \tilde{m} \le -\varepsilon]$ gives
$$
\Pr\big[0 \le \tilde{S} - \tilde{m} \le L_0\big] \ge \Phi\!\left(\frac{L_0}{\tilde{\sigma}}\right) - \Phi(0) - \frac{2 C_{\mathrm{BE}}}{\tilde{\sigma}}.
$$
Since $u := L_0 / \tilde{\sigma} \le (\sigma_0 / 3)/(\sigma_0 / \sqrt{5}) = \sqrt{5}/3 < 1$ and $\Phi'(z) = (2\pi)^{-1/2} e^{-z^2/2} \ge (2\pi e)^{-1/2} > \frac{1}{5}$ on $[0, 1]$, we obtain $\Phi(u) - \Phi(0) \ge \frac{L_0}{5 \tilde{\sigma}}$. As $L_0 \ge 20$ and $2 C_{\mathrm{BE}} < 2$,
$$
\Pr\big[0 \le \tilde{S} - \tilde{m} \le L_0\big] \ge \frac{L_0}{5 \tilde{\sigma}} - \frac{2}{\tilde{\sigma}} \ge \frac{L_0}{10 \tilde{\sigma}}.
$$
Combining the upper and lower bounds cancels $M(\eta) e^{-\eta r} / \tilde{\sigma}$ completely:
$$
\frac{\Pr[S' = r]}{\Pr[r + a \le S' \le r + a + L_0]} \le \frac{10 e}{L_0} < \frac{28}{L_0}. \quad \square
$$

---

## 4. Jacobi Diffusion, Two-Copy Seed Trits, and Itô Fooling up to Time $T$

### 4.1 The Jacobi Diffusion and Associated Martingales

Let $M := \max(t, m, \ell) \le \ell^A$ (with $\ell \ge \ell_0 \ge 16$). Fix the parameters
$$
K := \ell^{1/10}, \qquad T := \log(\ell / K) = \frac{9}{10}\log \ell, \qquad \theta := 2\big\lceil 10 \sqrt{K \log M} \big\rceil.
$$
Note that $\theta$ is an even positive integer with $20\sqrt{K\log M} \le \theta \le 20\sqrt{K\log M} + 2$.

Define $\sigma(x) := \sqrt{\max(1 - x^2, 0)}$ for $x \in \mathbb{R}$.

### Lemma 4.1 (Properties of Independent Jacobi Diffusions)
*Let $(B_1(s), \dots, B_t(s))_{s \ge 0}$ be $t$ independent standard Brownian motions on a filtered probability space $(\Omega, \mathcal{F}, (\mathcal{F}_s)_{s \ge 0}, \mathbb{P})$. For each $j \in [t]$, the stochastic differential equation*
$$
dx_j(s) = \sigma(x_j(s))\, dB_j(s), \qquad x_j(0) = 0,
$$
*admits a pathwise unique strong solution $(x_j(s))_{s \ge 0}$. The processes $x_1, \dots, x_t$ are mutually independent and satisfy:*
1. $x_j(s) \in [-1, 1]$ for all $s \ge 0$ almost surely, and $(x_j(s))_{s \ge 0}$ is a bounded continuous $L^2$-martingale.
2. $\mathbb{E}[1 - x_j(s)^2] = e^{-s}$ for every $s \ge 0$, and $\mathbb{E}[1 - x_j(T)^2 \mid \mathcal{F}_s] = (1 - x_j(s)^2) e^{-(T - s)}$ for every $s \in [0, T]$.
3. *The limit $X_j := \lim_{s \to \infty} x_j(s)$ exists almost surely and in $L^2$, takes values in $\{-1, +1\}$ almost surely, satisfies $X = (X_1, \dots, X_t) \sim U_t$, and conditioned on $\mathcal{F}_s$ the bits $X_1, \dots, X_t$ are mutually independent with $\mathbb{E}[X_j \mid \mathcal{F}_s] = x_j(s)$.*

**Proof.**
For $x, y \in [-1, 1]$, $|\sigma(x) - \sigma(y)| \le \sqrt{|(1 - x^2) - (1 - y^2)|} = \sqrt{|x - y||x + y|} \le \sqrt{2|x - y|}$. Clamping $\mathbb{R} \to [-1, 1]$ is $1$-Lipschitz and preserves $\sigma$, so $|\sigma(x) - \sigma(y)| \le \sqrt{2|x - y|}$ for all $x, y \in \mathbb{R}$. Because $\sigma$ is continuous and bounded, the SDE admits a weak solution (Karatzas–Shreve, Theorem 5.4.22); since $\int_0^\varepsilon (\sqrt{2u})^{-2}\,du = +\infty$, pathwise uniqueness holds (Karatzas–Shreve, Proposition 5.2.13), and the Yamada–Watanabe theorem (Karatzas–Shreve, Corollary 5.3.23) yields a pathwise unique strong solution.

Since $\sigma(\pm 1) = 0$, the constant processes $\pm 1$ also solve the SDE; by the 1D comparison theorem (Karatzas–Shreve, Proposition 5.2.18), $x_j(s) \in [-1, 1]$ for all $s \ge 0$ a.s. Boundedness of $\sigma \le 1$ ensures $x_j$ is an $L^2$-martingale. Applying Itô's lemma to $g(x) = 1 - x^2$ on $[s, u]$ ($u \ge s$) gives
$$
1 - x_j(u)^2 = (1 - x_j(s)^2) - 2 \int_s^u x_j(r)\sigma(x_j(r))\, dB_j(r) - \int_s^u (1 - x_j(r)^2)\, dr.
$$
Taking conditional expectation $\mathbb{E}[\cdot \mid \mathcal{F}_s]$ kills the bounded-integrand stochastic integral and gives the linear integral equation $\phi(u) = (1 - x_j(s)^2) - \int_s^u \phi(r)\, dr$, whose unique solution is $\phi(u) = (1 - x_j(s)^2) e^{-(u - s)}$. Setting $s = 0$ gives $\mathbb{E}[1 - x_j(u)^2] = e^{-u}$, and setting $u = T$ proves (2).

By the Martingale Convergence Theorem, $X_j := \lim_{s \to \infty} x_j(s)$ exists a.s. and in $L^2$, with $\mathbb{E}[X_j \mid \mathcal{F}_s] = x_j(s)$ and $\mathbb{E}[1 - X_j^2] = \lim_{s \to \infty} e^{-s} = 0$, so $X_j \in \{-1, +1\}$ a.s. and $\mathbb{E}[X_j] = 0$, i.e., $X_j \sim U_1$. Mutual independence of $x_1, \dots, x_t$ follows from independence of $B_1, \dots, B_t$. $\square$

### 4.2 Two-Copy Seed Trit Martingales and Shifted Majority Trit Martingales

For each $j \in [t]$ and $s \in [0, T]$, set $\beta(s) := e^{-(T - s)} \in [e^{-T}, 1]$ and define
$$
p_j^*(s) := \frac{1}{2}\big(1 - x_j(s)^2\big)\beta(s), \qquad
p_j^+(s) := \frac{1 + x_j(s)}{2} - \frac{1}{4}\big(1 - x_j(s)^2\big)\beta(s), \qquad
p_j^-(s) := \frac{1 - x_j(s)}{2} - \frac{1}{4}\big(1 - x_j(s)^2\big)\beta(s).
$$

### Lemma 4.2 (Exact Identities and Global Derivative Ratios for $p_j^\bullet$)
*For every $j \in [t]$ and $s \in [0, T]$:*
1. $\big(p_j^+(s), p_j^-(s), p_j^*(s)\big) \in \Delta_2$ *almost surely, with terminal values at $s = T$ given by*
   $$
   p_j^+(T) = \left(\frac{1 + x_j(T)}{2}\right)^2, \qquad
   p_j^-(T) = \left(\frac{1 - x_j(T)}{2}\right)^2, \qquad
   p_j^*(T) = \frac{1 - x_j(T)^2}{2},
   $$
   *and initial values at $s = 0$ given by $p_j^*(0) = q_X := \frac{1}{2} e^{-T} = \frac{1}{2}\ell^{-9/10}$ and $p_j^+(0) = p_j^-(0) = \frac{1 - q_X}{2}$.*
2. *Each $p_j^\alpha(s)$ ($\alpha \in \{+, -, *\}$) is a continuous martingale with $dp_j^\alpha(s) = (\partial_x p_j^\alpha(s, x_j(s)))\,\sigma(x_j(s))\,dB_j(s)$ (exact zero drift).*
3. *For every $x \in (-1, 1)$ and $\beta \in (0, 1]$,*
   $$
   \frac{(1 - x^2)|\partial_x p^*|}{p^*} \le 2, \qquad
   \frac{(1 - x^2)|\partial_x p^+|}{p^+} \le 4, \qquad
   \frac{(1 - x^2)|\partial_x p^-|}{p^-} \le 4.
   $$

**Proof.**
For (1): clearly $p_j^+ + p_j^- + p_j^* = 1$ and $p_j^* \ge 0$; since $\beta \le 1$,
$$
p_j^+(s) = \frac{1 + x_j(s)}{2}\left(1 - \frac{1 - x_j(s)}{2}\beta(s)\right) \ge \frac{1 + x_j(s)}{2}\cdot \frac{1 + x_j(s)}{2} \ge 0,
$$
and symmetrically $p_j^-(s) \ge 0$. Plugging $\beta(T) = 1$ and $\beta(0) = e^{-T}, x_j(0) = 0$ yields the endpoints.

For (2): since $\beta'(s) = \beta(s)$, $\partial_s p^* + \frac{1}{2}(1 - x^2)\partial_{xx} p^* = \frac{1}{2}(1 - x^2)\beta + \frac{1}{2}(1 - x^2)(-\beta) = 0$, and $\partial_s p^\pm + \frac{1}{2}(1 - x^2)\partial_{xx} p^\pm = -\frac{1}{4}(1 - x^2)\beta + \frac{1}{2}(1 - x^2)(\frac{1}{2}\beta) = 0$. Itô's lemma therefore gives exact zero drift.

For (3): compute the exact partial derivatives $\partial_x p^* = -x\beta$, $\partial_x p^+ = \frac{1 + x\beta}{2}$, $\partial_x p^- = \frac{-1 + x\beta}{2}$. First,
$$
\frac{(1 - x^2)|\partial_x p^*|}{p^*} = \frac{(1 - x^2)|x|\beta}{\frac{1}{2}(1 - x^2)\beta} = 2|x| \le 2.
$$
By $x \leftrightarrow -x$ symmetry between $p^+$ and $p^-$, assume $x \in [0, 1)$. Then $p^+ \ge \frac{1}{2} - \frac{1}{4} = \frac{1}{4}$ and $|\partial_x p^+| = \frac{1 + x\beta}{2} \le 1$, so $\frac{(1 - x^2)|\partial_x p^+|}{p^+} \le 4$. For $p^- = \frac{1 - x}{2}\big(1 - \frac{1 + x}{2}\beta\big)$, notice that since $\beta \le 1$,
$$
2\left(1 - \frac{1 + x}{2}\beta\right) = 1 - x\beta + (1 - \beta) \ge 1 - x\beta > 0.
$$
Cancelling the factor $\frac{1 - x}{2} > 0$ gives
$$
\frac{(1 - x^2)|\partial_x p^-|}{p^-} = (1 + x)\cdot \frac{1 - x\beta}{1 - \frac{1 + x}{2}\beta} \le 2(1 + x) \le 4. \quad \square
$$

Next, for each $i \in [m]$, write $S'_i := \sum_{k \in S_i} \frac{1 + \sigma_{i, k} X_k}{2} \in \{0, 1, \dots, \ell\}$, so $\sum_{k \in S_i} \sigma_{i, k} X_k = 2 S'_i - \ell$. Define the integer thresholds
$$
t_+ := \left\lfloor \frac{\ell + \theta}{2} \right\rfloor + 1, \qquad
t_- := \left\lceil \frac{\ell - \theta}{2} \right\rceil - 1.
$$
Since $\lfloor \frac{\ell + \theta}{2} \rfloor + \lceil \frac{\ell - \theta}{2} \rceil = \ell$, we have $t_+ + t_- = \ell$ identically (for both odd and even $\ell$), and $t_+ - t_- \ge \theta$. Note that $2 S'_i - \ell > \theta \iff S'_i \ge t_+$ and $2 S'_i - \ell < -\theta \iff S'_i \le t_-$. Define for $s \in [0, T]$:
- The **binary majority martingale** $y_i(s) := \mathbb{E}[f_i(X|_{S_i}) \mid \mathcal{F}_s] \in [-1, 1]$ (where $f_i(X|_{S_i}) \in \{-1, +1\}$ for odd $\ell$, and when $\ell$ is even has value $\tau_i \in [-1, +1]$ at $S'_i = \ell/2$).
- The **shifted majority trit martingales**
  $$
  y_i^+(s) := \Pr[S'_i \ge t_+ \mid \mathcal{F}_s], \qquad
  y_i^-(s) := \Pr[S'_i \le t_- \mid \mathcal{F}_s], \qquad
  y_i^*(s) := 1 - y_i^+(s) - y_i^-(s) = \Pr[t_- < S'_i < t_+ \mid \mathcal{F}_s].
  $$

Check the initial values at $s = 0$ (where $X \sim U_t$): by $t_+ + t_- = \ell$ and symmetry $S'_i \stackrel{d}{=} \ell - S'_i$, we have **exact symmetry**
$$
y_i^+(0) = y_i^-(0) = \frac{1 - q_Y}{2}, \qquad y_i^*(0) = q_Y := \Pr_{U_\ell}[t_- < S'_i < t_+],
$$
for both odd and even $\ell$! Moreover, by Lemma 3.1(1) applied to $\mathrm{Bin}(\ell, 1/2)$ ($\sigma_0 = \sqrt{\ell}/2$), every integer point has probability $\le 2/\sqrt{\ell}$, and there are $t_+ - t_- - 1 \le \theta + 1$ integers in $(t_-, t_+)$, so
$$
q_Y \le \frac{2(\theta + 1)}{\sqrt{\ell}} \le \frac{40\sqrt{K\log M} + 6}{\sqrt{\ell}} \le 45\, \ell^{-9/20} \sqrt{\log M}.
$$
Also note that $q_X = \frac{1}{2}\ell^{-9/10} \le q_Y$ for all $\ell \ge 16$: since $t_- < \lfloor \ell/2 \rfloor < t_+$ and $\binom{2k}{k} \ge 4^k/\sqrt{4k}$ for all $k \ge 1$ (by elementary induction via $(\frac{2k+1}{2k+2})^2 > \frac{k}{k+1}$), we have $q_Y \ge \Pr_{\mathrm{Bin}(\ell, 1/2)}[S'_i = \lfloor \ell/2 \rfloor] = 2^{-\ell}\binom{\ell}{\lfloor \ell/2 \rfloor} \ge \frac{1}{\sqrt{2\ell + 2}} > \frac{1}{2}\ell^{-9/10}$.

Finally, conditioned on $\mathcal{F}_s$, the indicator $B_{i, k} := \frac{1 + \sigma_{i, k} X_k}{2} \sim \mathrm{Bern}(q_{i, k})$ with $q_{i, k} = \frac{1 + \sigma_{i, k} x_k(s)}{2}$ are mutually independent across $k \in S_i$, with variance $q_{i, k}(1 - q_{i, k}) = \frac{1 - x_k(s)^2}{4}$. Thus $y_i(s)$ and $y_i^\pm(s)$ are **multilinear polynomials** of $(x_k(s))_{k \in S_i}$ with exact partial derivatives for $j \in S_i$ (writing $S'_{i, -j} := S'_i - B_{i, j}$):
$$
\frac{\partial y_i^+}{\partial x_j}(x(s)) = \frac{\sigma_{i, j}}{2} \Pr[S'_{i, -j} = t_+ - 1 \mid \mathcal{F}_s], \qquad
\frac{\partial y_i^-}{\partial x_j}(x(s)) = -\frac{\sigma_{i, j}}{2} \Pr[S'_{i, -j} = t_- \mid \mathcal{F}_s],
$$
$$
\frac{\partial y_i^*}{\partial x_j}(x(s)) = -\frac{\partial y_i^+}{\partial x_j}(x(s)) - \frac{\partial y_i^-}{\partial x_j}(x(s)),
$$
and for the binary martingale $y_i(s)$:
$$
\frac{\partial y_i}{\partial x_j}(x(s)) = \begin{cases}
\sigma_{i, j} \Pr\big[S'_{i, -j} = \frac{\ell - 1}{2} \mid \mathcal{F}_s\big] & \text{if } \ell \text{ is odd}, \\[4pt]
\sigma_{i, j}\left(\frac{1 + \tau_i}{2}\Pr\big[S'_{i, -j} = \frac{\ell}{2} - 1 \mid \mathcal{F}_s\big] + \frac{1 - \tau_i}{2}\Pr\big[S'_{i, -j} = \frac{\ell}{2} \mid \mathcal{F}_s\big]\right) & \text{if } \ell \text{ is even}.
\end{cases}
$$

### 4.3 Itô Fooling up to Time $T$

Let $\mu_T$ denote the distribution on $\{-1, +1\}^{t+m}$ obtained by sampling $\mathcal{F}_T$ and then sampling $(X^{(T)}, Y^{(T)})$ with mutually independent coordinates given $\mathcal{F}_T$ having expectations $(x(T), y(T))$ (so $\mathbb{E}_{\mu_T}[C] = \mathbb{E}[C(x(T), y(T))]$). Let $\mathcal{D}_T$ denote the distribution on $\{+1, -1, *\}^{t+m}$ obtained by sampling $\mathcal{F}_T$ and then sampling $\rho = (\rho_X, \rho_Y)$ with mutually independent trits given $\mathcal{F}_T$ having probabilities $(p_j^\bullet(T))_{j=1}^t$ and $(y_i^\bullet(T))_{i=1}^m$, and let $\mathcal{U}_T := \mathcal{R}_{q_X}^{\otimes t} \otimes \mathcal{R}_{q_Y}^{\otimes m}$ be the exact uniform product restriction corresponding to $s = 0$ (so $\mathbb{E}_{\mathcal{D}_T}[G] = \mathbb{E}[\widetilde{G}(\mathbf{p}(T))]$ and $\mathbb{E}_{\mathcal{U}_T}[G] = \widetilde{G}(\mathbf{p}(0))$).

### Theorem 4.3 (Itô Fooling for Both $\mu_T$ and $\mathcal{D}_T$)
*There exists an absolute constant $C_2 > 0$ such that whenever $\ell$ satisfies $\ell^{1/20} \ge 10^4 \sqrt{\log M}$ and $M = \max(t, m, \ell) \ge 16$:*
1. *(Trit fooling)* For every depth-$d'$, size-$s'$ $\mathsf{AC}^0$ trit circuit $G : \{+1, -1, *\}^{t+m} \to \{0, 1\}$,
   $$
   \Big|\Pr_{\rho \sim \mathcal{D}_T}[G(\rho) = 1] - \Pr_{\rho \sim \mathcal{U}_T}[G(\rho) = 1]\Big|
   \le C_2 \cdot L_{1, 2}(d', s') \cdot \left(\frac{\sqrt{\log M}}{\ell^{1/20}} + \frac{p \log M}{\ell^{1/10}}\right) + C_2 \cdot (p + 1) M^{-40}.
   $$
2. *(Binary fooling)* For every depth-$d$, size-$s$ $\mathsf{AC}^0$ Boolean circuit $C : \{-1, +1\}^{t+m} \to \{0, 1\}$,
   $$
   \Big|\Pr_{\mu_T}[C = 1] - \Pr_{U_{t+m}}[C = 1]\Big|
   \le C_2 \cdot \frac{L_{1, 1}(d, s)}{\sqrt{\ell}} + C_2 \cdot L_{1, 2}(d, s) \cdot \left(\frac{\sqrt{\log M}}{\ell^{1/20}} + \frac{p \log M}{\ell^{1/10}}\right) + C_2 \cdot (p + 1) M^{-40}.
   $$

**Proof.**
We prove (1) in complete detail; (2) is strictly simpler and uses the same calculation.

**Part (1).** Since $\widetilde{G}(\mathbf{p}(s))$ is a $C^\infty$ polynomial of $(e^{-(T-s)}, x_1(s), \dots, x_t(s))$ on $[0, T] \times [-1, 1]^t$, linear in each coordinate's probability triple $\mathbf{p}_u(s)$, and every coordinate martingale $p_u^\alpha(s)$ has zero drift and bounded diffusion integrand on $[0, T]$, Itô's lemma and Fubini–Tonelli (valid since the integrand is uniformly bounded by $O((t+m)^2)$ on $[0, T] \times [-1, 1]^t$) yield
$$
\mathbb{E}\big[\widetilde{G}(\mathbf{p}(T))\big] - \widetilde{G}(\mathbf{p}(0)) = \int_0^T \mathbb{E}\big[\mathcal{I}(s)\big]\, ds,
$$
where
$$
\mathcal{I}(s) := \sum_{1 \le u < v \le N} \sum_{\alpha, \beta \in \{+, -, *\}} \frac{\partial^2 \widetilde{G}}{\partial p_u^\alpha \partial p_v^\beta}(\mathbf{p}(s)) \cdot \frac{d\langle p_u^\alpha, p_v^\beta \rangle_s}{ds}.
$$
Notice that $d\langle p_j^\alpha, p_{j'}^\beta \rangle_s = 0$ for all $1 \le j < j' \le t$ (independent Brownian motions). Thus only two classes of pairs $u < v$ survive:
- **Seed-output pairs** $(j, t + i)$ with $j \in S_i$: $\frac{d\langle p_j^\alpha, y_i^\beta \rangle_s}{ds} = (\partial_x p_j^\alpha(s, x_j(s)))(\partial_j y_i^\beta(x(s)))(1 - x_j(s)^2)$.
- **Output-output pairs** $(t + i, t + i')$ with $1 \le i < i' \le m$ and $S_i \cap S_{i'} \neq \emptyset$:
  $$
  \frac{d\langle y_i^\alpha, y_{i'}^\beta \rangle_s}{ds} = \sum_{j \in S_i \cap S_{i'}} \big(\partial_j y_i^\alpha(x(s))\big)\big(\partial_j y_{i'}^\beta(x(s))\big)\big(1 - x_j(s)^2\big).
  $$

Fix any $s \in [0, T]$. Define the good variance event
$$
\mathcal{E}_s := \left\{ \forall i \in [m],\; V_i(s) := \sum_{k \in S_i} \big(1 - x_k(s)^2\big) \ge \frac{1}{2} \ell e^{-s} \right\}.
$$
For each $i \in [m]$, the summands $1 - x_k(s)^2 \in [0, 1]$ are independent across $k \in S_i$ with $\mathbb{E}[V_i(s)] = \ell e^{-s} \ge K = \ell^{1/10}$ (Lemma 4.1(2)). By the multiplicative Chernoff bound,
$$
\Pr[\neg \mathcal{E}_s] \le m \exp\!\left(-\frac{K}{8}\right) = m \exp\!\left(-\frac{\ell^{1/10}}{8}\right).
$$
On $\neg \mathcal{E}_s$, since $|\partial_x p_j^\alpha| \le 1$, $|\partial_j y_i^\beta| \le 1$, $1 - x_j^2 \le 1$, and $|\Delta_{u, v} \widetilde{G}| \le 2$ (Lemma 2.2(1)), the deterministic bound $|\mathcal{I}(s)| \le 24(m \ell + m^2 p) \le 48 (p + 1) M^2$ gives
$$
\mathbb{E}\big[|\mathcal{I}(s)| \mathbf{1}[\neg \mathcal{E}_s]\big] \le 48(p + 1) M^3 \exp\!\left(-\frac{\ell^{1/10}}{8}\right) \le (p + 1) M^{-45},
$$
using $\ell^{1/10} \ge 10^8 \log M$ (from $\ell^{1/20} \ge 10^4 \sqrt{\log M}$).

Now fix any outcome in $\mathcal{E}_s$. For every $i \in [m]$ and $j \in S_i$, the conditional variance of $S'_{i, -j}$ is
$$
\sigma_{i, -j}^2 = \frac{V_i(s) - (1 - x_j(s)^2)}{4} \ge \frac{\frac{1}{2}\ell e^{-s} - 1}{4} \ge \frac{\ell e^{-s}}{9} \ge \frac{K}{9},
$$
so $\sigma_{i, -j} \ge \frac{1}{3}\sqrt{\ell e^{-s}} \ge \frac{1}{3}\ell^{1/20} \ge 2500 \sqrt{\log M}$. Letting $a_u \in \arg\max p_u(s)$ and $\{b_u, c_u\} = \{+, -, *\} \setminus \{a_u\}$, we eliminate $dp_u^{a_u} = -dp_u^{b_u} - dp_u^{c_u}$ identically (as in Lemma 2.2):
$$
\mathcal{I}(s) = \sum_{1 \le u < v \le N} \sum_{\alpha \in \{b_u, c_u\}} \sum_{\beta \in \{b_v, c_v\}} \Delta_{u, v}^{(a_u, \alpha;\, a_v, \beta)} \widetilde{G}(\mathbf{p}(s)) \cdot \frac{d\langle p_u^\alpha, p_v^\beta \rangle_s}{ds}.
$$
For each $i \in [m]$, $j \in S_i$, and $\beta \in \{+, -, *\}$, expand $\partial_j y_i^\beta(x(s))$ as a sum of one or two atomic point-probability pieces $\pm \frac{1}{2} \sigma_{i, j} \Pr[S'_{i, -j} = r \mid \mathcal{F}_s]$ (with $r = t_+ - 1$ for $\beta = +$; $r = t_-$ for $\beta = -$; and both $r \in \{t_+ - 1, t_-\}$ for $\beta = *$). Call an atomic piece **good** if $|r - m_{i, -j}| \le 10 \sqrt{\log M}\, \sigma_{i, -j}$ and **bad** otherwise.
- For every **bad** piece, Lemma 3.1(2) gives $\frac{1}{2}\Pr[S'_{i, -j} = r \mid \mathcal{F}_s] \le M^{-49}$.
- For every **good** piece, Lemma 3.1(3) applies! Specifically:
  - If $\beta = +$ ($r = t_+ - 1$): $y_i^+(s) \ge \Pr[S'_{i, -j} \ge t_+] \ge \Pr[r + 1 \le S'_{i, -j} \le r + 1 + L_1]$ with $L_1 := \lfloor \sigma_{i, -j} / (120\sqrt{\log M}) \rfloor \ge 20$.
  - If $\beta = -$ ($r = t_-$): $y_i^-(s) \ge \Pr[S'_{i, -j} \le t_- - 1] \ge \Pr[r - 1 - L_1 \le S'_{i, -j} \le r - 1]$.
  - If $\beta = *$: $y_i^*(s) = \Pr[t_- < S'_i < t_+] \ge \Pr[t_- + 1 \le S'_{i, -j} \le t_+ - 2]$. Since $(t_+ - 2) - (t_- + 1) \ge \theta - 3 \ge 20$, setting $L_* := \min(\theta - 3, L_1) \ge 20$ embeds $[t_+ - 2 - L_*, t_+ - 2]$ (for $r = t_+ - 1$, $a = 1$) and $[t_- + 1, t_- + 1 + L_*]$ (for $r = t_-$, $a = 1$) inside $[t_- + 1, t_+ - 2]$.
  In all three cases, $y_i^\beta(s) > 0$ strictly, and Lemma 3.1(3) gives
  $$
  \frac{\frac{1}{2}\Pr[S'_{i, -j} = r \mid \mathcal{F}_s]}{y_i^\beta(s)} \le \frac{14}{L_*} \le C_3\left(\frac{1}{\theta} + \frac{\sqrt{\log M}}{\sqrt{\ell e^{-s}}}\right)
  $$
  for an absolute constant $C_3 > 0$ (explicitly $C_3 \le 10^4$).

Now decompose $\frac{d\langle p_u^\alpha, p_v^\beta \rangle_s}{ds} = M_{(u,\alpha),(v,\beta)}^{\mathrm{good}} + M_{(u,\alpha),(v,\beta)}^{\mathrm{bad}}$ by retaining in $M^{\mathrm{good}}$ only products of good atomic pieces (and requiring $x_j(s) \in (-1, 1)$ so $1 - x_j(s)^2 > 0$, hence $p_j^\alpha(s) > 0$), and putting every product involving at least one bad atomic piece into $M^{\mathrm{bad}}$.
- **Bad part:** Using $|\Delta_{u, v} \widetilde{G}| \le 2$ (Lemma 2.2(1)), each bad atomic piece is $\le M^{-49}$ and the other factor is $\le 1$, summed over at most $16 m \ell + 16 p m^2 \le 32(p + 1) M^2$ terms, giving total contribution $\le 64(p + 1) M^{-47}$.
- **Good part:**
  - For seed-output pairs $(j, t + i)$ ($j \in S_i$), Lemma 4.2(3) gives $\frac{(1 - x_j^2)|\partial_x p_j^\alpha|}{p_j^\alpha} \le 4$; since $\partial_j y_i^\beta$ has at most $2$ good atomic pieces,
    $$
    \frac{|M_{(j, \alpha), (t+i, \beta)}^{\mathrm{good}}|}{p_j^\alpha(s)\, y_i^\beta(s)} \le 8 C_3 \left(\frac{1}{\theta} + \frac{\sqrt{\log M}}{\sqrt{\ell e^{-s}}}\right).
    $$
  - For output-output pairs $(t + i, t + i')$ ($i < i'$), $|S_i \cap S_{i'}| \le p$ and $1 - x_j(s)^2 \le 1$, and each product $(\partial_j y_i^\alpha)(\partial_j y_{i'}^\beta)$ has at most $4$ good atomic pairs, so
    $$
    \frac{|M_{(t+i, \alpha), (t+i', \beta)}^{\mathrm{good}}|}{y_i^\alpha(s)\, y_{i'}^\beta(s)} \le 4 p C_3^2 \left(\frac{1}{\theta} + \frac{\sqrt{\log M}}{\sqrt{\ell e^{-s}}}\right)^2.
    $$
  Applying Lemma 2.2(2) to $M^{\mathrm{good}}$ yields on $\mathcal{E}_s$:
  $$
  |\mathcal{I}(s)| \le 9 L_{1, 2}(d', s') \left[ 8 C_3 \left(\frac{1}{\theta} + \frac{\sqrt{\log M}}{\sqrt{\ell e^{-s}}}\right) + 4 p C_3^2 \left(\frac{1}{\theta} + \frac{\sqrt{\log M}}{\sqrt{\ell e^{-s}}}\right)^2 \right] + 64(p + 1) M^{-47}.
  $$

Finally, integrate over $s \in [0, T]$ (recall $T = \frac{9}{10}\log \ell$, $\ell e^{-T} = K = \ell^{1/10}$, and $\theta \ge 20\sqrt{K\log M}$):
$$
\int_0^T \frac{ds}{\theta} = \frac{T}{\theta} \le \frac{\log \ell}{20 \ell^{1/20} \sqrt{\log M}} \le \frac{\sqrt{\log M}}{\ell^{1/20}},
\qquad
\int_0^T \frac{\sqrt{\log M}}{\sqrt{\ell e^{-s}}}\, ds \le \frac{2\sqrt{\log M}}{\sqrt{K}} = \frac{2\sqrt{\log M}}{\ell^{1/20}},
$$
and using $(a + b)^2 \le 2a^2 + 2b^2$:
$$
\int_0^T \left(\frac{1}{\theta} + \frac{\sqrt{\log M}}{\sqrt{\ell e^{-s}}}\right)^2 ds \le \frac{2 T}{\theta^2} + \frac{2 \log M}{K} \le \frac{3 \log M}{\ell^{1/10}}.
$$
Since $T = \frac{9}{10}\log \ell \le \log M$, we have $\frac{T}{\theta} \le \frac{\sqrt{\log M}}{20\ell^{1/20}}$ unconditionally, and integrating the bad-event terms over $[0, T]$ contributes at most $T \cdot 65(p + 1) M^{-45} \le (p + 1) M^{-40}$. This completes Part (1).

**Part (2).** First compare $\mathbb{E}[C(x(T), y(T))]$ to $C(0, y(0))$ by Itô's lemma on $C(x(s), y(s))$ over $s \in [0, T]$ using Remark 2.3. Here:
- For seed coordinates: $\frac{1 - x_j(s)^2}{1 - |x_j(s)|} = 1 + |x_j(s)| \le 2$ for all $x_j(s) \in (-1, 1)$.
- For output coordinates: for odd $\ell$, $1 - |y_i(s)| = 2\min(\Pr[S'_i \ge \frac{\ell+1}{2}], \Pr[S'_i \le \frac{\ell-1}{2}])$ and $|\partial_j y_i| = \Pr[S'_{i, -j} = \frac{\ell-1}{2}]$. For even $\ell$ with any $\tau_i \in [-1, +1]$,
  $$
  1 - |y_i(s)| \ge 2\min\!\left(\Pr\Big[S'_i \ge \frac{\ell}{2} + 1\Big],\, \Pr\Big[S'_i \le \frac{\ell}{2} - 1\Big]\right),
  $$
  while $|\partial_j y_i|$ is a convex combination of $\Pr[S'_{i, -j} = \frac{\ell}{2} - 1]$ and $\Pr[S'_{i, -j} = \frac{\ell}{2}]$. Both $\Pr[S'_i \ge \frac{\ell}{2} + 1] \ge \Pr[S'_{i,-j} \ge r + a]$ and $\Pr[S'_i \le \frac{\ell}{2} - 1] \ge \Pr[S'_{i,-j} \le r - a]$ hold with $a \in \{1, 2\}$.
Hence Lemma 3.1(2)–(3) (with $L_1 = \lfloor \sigma_{i, -j}/(120\sqrt{\log M})\rfloor$, no $1/\theta$ term!) gives on $\mathcal{E}_s$ that every good piece satisfies $\frac{\Pr[S'_{i,-j} = r]}{1 - |y_i(s)|} \le \frac{C_3 \sqrt{\log M}}{\sqrt{\ell e^{-s}}}$. Integrating over $s \in [0, T]$ yields
$$
\big|\mathbb{E}[C(x(T), y(T))] - C(0, y(0))\big|
\le C_2' \cdot L_{1, 2}(d, s) \cdot \left(\frac{\sqrt{\log M}}{\ell^{1/20}} + \frac{p \log M}{\ell^{1/10}}\right) + C_2'(p + 1) M^{-40}.
$$
Finally, compare $C(0, y(0))$ to $C(0, 0) = \Pr_{U_{t+m}}[C = 1]$: for odd $\ell$, $y_i(0) = 0$ identically; for even $\ell$, $|y_i(0)| = |\tau_i| \Pr_{U_\ell}[S'_i = \ell/2] \le \frac{2}{\sqrt{\ell}}$ by Lemma 3.1(1) ($\le \frac{1}{2}$ for $\ell \ge 16$). Integrating along $\lambda \in [0, 1] \mapsto (0, \lambda y(0))$ using Remark 2.3 gives
$$
\big|C(0, y(0)) - C(0, 0)\big| \le \int_0^1 \left|\sum_{i=1}^m \frac{\partial C}{\partial y_i}(0, \lambda y(0)) \cdot y_i(0)\right| d\lambda
\le \frac{2/\sqrt{\ell}}{1 - 2/\sqrt{\ell}} \cdot L_{1, 1}(d, s) \le \frac{4 L_{1, 1}(d, s)}{\sqrt{\ell}}. \quad \square
$$

---

## 5. Simultaneous Consistency Coupling of $\rho^{(T)}$, $\mu_\infty$, and $\mu_T$

### Lemma 5.1 (Simultaneous Consistency Coupling)
*Assume $\ell^{1/20} \ge 10^4 \sqrt{\log M}$ and $M = \max(t, m, \ell) \ge 16$. There exists a coupling of $(X, Y^{(\infty)}) \sim \mu_\infty := (U_t, NW_{\mathcal{D}}^{\mathrm{majority}}(U_t))$, $(X^{(T)}, Y^{(T)}) \sim \mu_T$, and $\rho = (\rho_X, \rho_Y) \sim \mathcal{D}_T$ on a single probability space such that, letting $\mathrm{Inc}$ be the inconsistency event that some coordinate fixed by $\rho$ disagrees with either $(X, Y^{(\infty)})$ or $(X^{(T)}, Y^{(T)})$,*
$$
\Pr[\mathrm{Inc}] \le m \exp\!\left(-\frac{\ell^{1/10}}{3}\right) + 4 M^{-19}.
$$
*Consequently, for every Boolean function $C : \{-1, +1\}^{t+m} \to \{0, 1\}$,*
$$
\Big|\Pr_{\mu_\infty}[C = 1] - \Pr_{\mu_T}[C = 1]\Big| \le \Pr_{\rho \sim \mathcal{D}_T}\big[C|_\rho \text{ is not constant}\big] + m \exp\!\left(-\frac{\ell^{1/10}}{3}\right) + 4 M^{-19}.
$$

**Proof.**
Start with the Jacobi diffusion $(x(s))_{s \ge 0}$ and its terminal value $X = x(\infty) \sim U_t$ from Lemma 4.1, and set $Y_i^{(\infty)} := f_i(X|_{S_i})$ for $i \in [m]$ (for even $\ell$ with fractional tie-breaking $\tau_i \in (-1, 1)$, sample $Y_i^{(\infty)}$ independently on $\{S'_i = \ell/2\}$ with mean $\tau_i$). Thus $(X, Y^{(\infty)}) \sim \mu_\infty$.

Conditioned on $\mathcal{F}_T$, perform the following mutually independent draws:
1. Sample $\widetilde{X} = (\widetilde{X}_1, \dots, \widetilde{X}_t) \in \{-1, +1\}^t$ independently of $(X, Y^{(\infty)})$ with independent coordinates $\mathbb{E}[\widetilde{X}_j \mid \mathcal{F}_T] = x_j(T)$, and define
   $$
   \rho_X(j) := \begin{cases}
   +1 & \text{if } X_j = \widetilde{X}_j = +1, \\
   -1 & \text{if } X_j = \widetilde{X}_j = -1, \\
   * & \text{if } X_j \neq \widetilde{X}_j.
   \end{cases}
   $$
2. Set $X^{(T)} := X$.
3. Independently of $(X, Y^{(\infty)}, \widetilde{X})$, independently of each other, and independently across $i \in [m]$, sample $Y_i^{(T)} \in \{-1, +1\}$ with $\mathbb{E}[Y_i^{(T)} \mid \mathcal{F}_T] = y_i(T)$, and sample $\rho_Y(i) \in \{+1, -1, *\}$ with probabilities $(y_i^+(T), y_i^-(T), y_i^*(T))$.

**Marginal verification.** Conditioned on $\mathcal{F}_T$:
- $X_1, \dots, X_t$ are independent with means $x_j(T)$ (Lemma 4.1(3)), and $Y_1^{(T)}, \dots, Y_m^{(T)}$ are independent of $X$ and each other with means $y_i(T)$, so $(X^{(T)}, Y^{(T)}) \sim \mu_T$.
- $\rho_X(1), \dots, \rho_X(t)$ are independent with $\Pr[\rho_X(j) = +1 \mid \mathcal{F}_T] = (\frac{1 + x_j(T)}{2})^2 = p_j^+(T)$, $\Pr[\rho_X(j) = -1 \mid \mathcal{F}_T] = (\frac{1 - x_j(T)}{2})^2 = p_j^-(T)$, $\Pr[\rho_X(j) = * \mid \mathcal{F}_T] = \frac{1 - x_j(T)^2}{2} = p_j^*(T)$ (Lemma 4.2(1)), and $\rho_Y(1), \dots, \rho_Y(m)$ are independent of $\rho_X$ and each other with probabilities $y_i^\bullet(T)$. Hence $\rho = (\rho_X, \rho_Y) \sim \mathcal{D}_T$.

**Consistency bound.** On seed coordinates, whenever $\rho_X(j) \neq *$ we have $\rho_X(j) = X_j = X_j^{(T)}$ with **probability $1$**. On output coordinates, define the good event $\mathcal{G}_T := \{\forall i \in [m],\; V_i(T) = \sum_{k \in S_i}(1 - x_k(T)^2) \le 2 K\}$. Since $\mathbb{E}[V_i(T)] = K = \ell^{1/10}$ and summands lie in $[0, 1]$, the multiplicative Chernoff bound gives $\Pr[\neg \mathcal{G}_T] \le m e^{-K/3} = m e^{-\ell^{1/10}/3}$.

Fix any $\mathcal{F}_T \in \mathcal{G}_T$ and any $i \in [m]$. Write $Z_k := \sigma_{i, k} X_k \in \{-1, +1\}$, $S_i = \sum_{k \in S_i} Z_k$, and $\mu_i(T) := \mathbb{E}[S_i \mid \mathcal{F}_T] = \sum_{k \in S_i} \sigma_{i, k} x_k(T)$. Since $|Z_k - \sigma_{i,k} x_k(T)| \le 2$, $\sum_{k \in S_i} \mathrm{Var}(Z_k \mid \mathcal{F}_T) = V_i(T) \le 2 K$, and $\frac{2}{3}\cdot\frac{\theta}{2} = \frac{\theta}{3} \le \frac{20\sqrt{K\log M} + 2}{3} \le 7\sqrt{K\log M} \le \frac{7}{10^4} K < 0.01 K$ (using $\sqrt{K} = \ell^{1/20} \ge 10^4\sqrt{\log M}$), Bernstein's inequality yields
$$
\Pr\big[|S_i - \mu_i(T)| \ge \theta/2 \mid \mathcal{F}_T\big]
\le 2\exp\!\left(-\frac{(\theta/2)^2}{2(2K + \theta/3)}\right)
\le 2\exp\!\left(-\frac{100 K \log M}{4.02 K}\right)
\le 2 M^{-24} < M^{-20},
$$
since $M \ge 16$. Now evaluate $\Pr[\rho_Y(i) = +1 \land Y_i^{(\infty)} = -1 \mid \mathcal{F}_T]$: by conditional independence of $\rho_Y(i)$ and $Y_i^{(\infty)}$ given $\mathcal{F}_T$, this equals $\Pr[S_i > \theta \mid \mathcal{F}_T] \cdot \Pr[Y_i^{(\infty)} = -1 \mid \mathcal{F}_T]$.
- If $\mu_i(T) \le \theta/2$, then $\Pr[S_i > \theta \mid \mathcal{F}_T] \le \Pr[S_i - \mu_i(T) > \theta/2 \mid \mathcal{F}_T] \le M^{-20}$.
- If $\mu_i(T) > \theta/2$, then $\Pr[Y_i^{(\infty)} = -1 \mid \mathcal{F}_T] \le \Pr[S_i \le 0 \mid \mathcal{F}_T] \le \Pr[S_i - \mu_i(T) < -\theta/2 \mid \mathcal{F}_T] \le M^{-20}$.
In both cases the product is $\le M^{-20}$. Symmetrically, $\Pr[\rho_Y(i) = -1 \land Y_i^{(\infty)} = +1 \mid \mathcal{F}_T] \le M^{-20}$, and the exact same calculation applies with $Y_i^{(T)}$ in place of $Y_i^{(\infty)}$ (since $Y_i^{(T)}$ has the identical conditional marginal given $\mathcal{F}_T$). A union bound over $i \in [m]$ gives $\Pr[\mathrm{Inc}] \le \Pr[\neg \mathcal{G}_T] + 4 m M^{-20} \le m e^{-\ell^{1/10}/3} + 4 M^{-19}$.

Finally, whenever $\neg \mathrm{Inc}$ holds and $C|_\rho$ is constant, both $(X, Y^{(\infty)})$ and $(X^{(T)}, Y^{(T)})$ extend $\rho$, so $C(X, Y^{(\infty)}) = C|_\rho = C(X^{(T)}, Y^{(T)})$. Thus $\Pr[C(X, Y^{(\infty)}) \neq C(X^{(T)}, Y^{(T)})] \le \Pr[C|_\rho \text{ not constant}] + \Pr[\mathrm{Inc}]$. $\square$

---

## 6. Constant-Depth Quasipolynomial-Size Sound Certificate for $(d+1)$-Stage Collapse

To bound $\Pr_{\rho \sim \mathcal{D}_T}[C|_\rho \text{ is not constant}]$, we construct a family of constant-depth, quasipolynomial-size $\mathsf{AC}^0$ trit circuits $\{G_\kappa\}_\kappa$ indexed by stage assignments $\kappa \in \{1, \dots, d + 1\}^N$ ($N = t + m$).

### 6.1 Stage Splitting of a Uniform Product Restriction

For each coordinate $u \in [N]$, let $q_u := q_X$ if $u \in [t]$ and $q_u := q_Y$ if $u \in \{t+1, \dots, N\}$, and set $q_u^{\mathrm{stage}} := q_u^{1/(d+1)}$. Define a product distribution $\mathcal{K}$ over $\kappa \in \{1, \dots, d + 1\}^N$ by sampling $\kappa(u)$ independently for each $u \in [N]$ with
$$
\Pr_{\mathcal{K}}[\kappa(u) = k] := \frac{q_u^{(k-1)/(d+1)} - q_u^{k/(d+1)}}{1 - q_u} \qquad (k = 1, \dots, d + 1).
$$
Given any restriction $\rho \in \{+1, -1, *\}^N$ and any $\kappa \in \{1, \dots, d+1\}^N$, define the **cumulative projections** $\bar{\rho}_0, \bar{\rho}_1, \dots, \bar{\rho}_{d+1} \in \{+1, -1, *\}^N$ by $\bar{\rho}_0 \equiv *$ and, for $k = 1, \dots, d + 1$,
$$
\bar{\rho}_k(u) := \begin{cases}
\rho(u) & \text{if } \kappa(u) \le k, \\
* & \text{if } \kappa(u) > k.
\end{cases}
$$
Note that $\bar{\rho}_{d+1} = \rho$ identically, and for every fixed $\kappa$ each trit indicator of $\bar{\rho}_k(u)$ is either a constant ($0$ or $1$) or an input trit indicator of $\rho(u)$ directly.

### Lemma 6.1 (Exact Stage-Splitting Equivalence)
*When $\rho \sim \mathcal{U}_T$ and $\kappa \sim \mathcal{K}$ are independent, the cumulative sequence $(\bar{\rho}_1, \dots, \bar{\rho}_{d+1})$ has the **exact same joint distribution** as $(\tilde{\rho}^{(1)}, \tilde{\rho}^{(1)} \circ \tilde{\rho}^{(2)}, \dots, \tilde{\rho}^{(1)} \circ \dots \circ \tilde{\rho}^{(d+1)})$, where $\tilde{\rho}^{(1)}, \dots, \tilde{\rho}^{(d+1)}$ are $d + 1$ independent product random restrictions in which coordinate $u$ stays $*$ with probability $q_u^{\mathrm{stage}}$ and is fixed uniformly to $\pm 1$ with probability $\frac{1 - q_u^{\mathrm{stage}}}{2}$ each.*

**Proof.**
Both distributions are products over $u \in [N]$, so check a single coordinate $u$. Every possible cumulative sequence $(r_1, \dots, r_{d+1})$ is either $(*, \dots, *)$ or consists of $k - 1$ stars followed by $b \in \{+1, -1\}$ repeated $d + 2 - k$ times (for some $k \in \{1, \dots, d+1\}$).
- Under independent $\tilde{\rho}^{(1)}, \dots, \tilde{\rho}^{(d+1)}$: $\Pr[(*, \dots, *)] = (q_u^{\mathrm{stage}})^{d+1} = q_u$, and for each $k$ and $b \in \{+1, -1\}$,
  $$
  \Pr[r_1 = \dots = r_{k-1} = *,\, r_k = \dots = r_{d+1} = b] = (q_u^{\mathrm{stage}})^{k-1} \cdot \frac{1 - q_u^{\mathrm{stage}}}{2} = \frac{q_u^{(k-1)/(d+1)} - q_u^{k/(d+1)}}{2}.
  $$
- Under $(\rho, \kappa) \sim \mathcal{U}_T \otimes \mathcal{K}$: $\Pr[(*, \dots, *)] = \Pr[\rho(u) = *] = q_u$, and for each $k$ and $b \in \{+1, -1\}$,
  $$
  \Pr[\rho(u) = b,\, \kappa(u) = k] = \frac{1 - q_u}{2} \cdot \frac{q_u^{(k-1)/(d+1)} - q_u^{k/(d+1)}}{1 - q_u} = \frac{q_u^{(k-1)/(d+1)} - q_u^{k/(d+1)}}{2}. \quad \square
  $$

### 6.2 Razborov's Switching Lemma for Uneven Survival Probabilities

Recall the **Canonical Decision Tree** $\mathrm{CDT}(F|_\tau)$ of an ordered $w$-DNF $F = T_1 \lor \dots \lor T_r$ (each term $T_i$ being a conjunction of at most $w$ literals; empty terms of width $0$ are allowed) under a restriction $\tau \in \{+1, -1, *\}^N$:
1. Scan $T_1, \dots, T_r$ in order for the first term $T_i$ not falsified by $\tau$. If none exists, output a $0$-leaf.
2. If $T_i$ has no alive variables under $\tau$ (i.e., $T_i$ is satisfied by $\tau$), output a $1$-leaf.
3. Otherwise, let $U := \mathrm{Var}(T_i) \cap \mathrm{Alive}(\tau) \neq \emptyset$. Query all variables in $U$ in canonical order (creating a complete binary tree of depth $|U|$). On the unique assignment $\alpha \in \{-1, +1\}^U$ satisfying $T_i$, output a $1$-leaf; on every other assignment $\alpha \in \{-1, +1\}^U$, recurse on $F|_{\tau \cup \alpha}$ (note that $T_1, \dots, T_i$ are now all falsified).

Dually, for an ordered $w$-CNF $F = C_1 \land \dots \land C_r$, $\mathrm{CDT}(F|_\tau)$ is defined identically with $0$ and $1$ swapped (falsifying a clause outputs a $0$-leaf; satisfying all clauses outputs a $1$-leaf).

### Lemma 6.2 (Uneven-$q$ Razborov Switching Lemma)
*Let $F = T_1 \lor \dots \lor T_r$ be an ordered $w$-DNF ($w \ge 1$) on $[N]$. Let $\rho$ be a product random restriction on $[N]$ in which coordinate $u$ stays $*$ with probability $q_u \in (0, q_{\max}]$ and is fixed to $+1$ or $-1$ with probability $\frac{1 - q_u}{2}$ each, where $q_{\max} \le \frac{1}{5}$. Then for every integer $D \ge 1$,*
$$
\Pr_\rho\Big[\mathrm{depth}\big(\mathrm{CDT}(F|_\rho)\big) > D\Big] \le (10 q_{\max} w)^{D + 1}.
$$
*The identical bound holds for ordered $w$-CNFs.*

**Proof.**
Suppose $\mathrm{depth}(\mathrm{CDT}(F|_\rho)) \ge D + 1$. Let $\pi$ be the lexicographically first branch of $\mathrm{CDT}(F|_\rho)$ of length $\ge D + 1$, encountering terms $T_{i_1}, \dots, T_{i_s}$ with non-empty pairwise disjoint alive sets $U_1, \dots, U_s$ ($|U_a| \le w$) such that $\sum_{a=1}^{s-1} |U_a| \le D < \sum_{a=1}^s |U_a|$. Truncate $U_s$ to its first $D + 1 - \sum_{a=1}^{s-1}|U_a|$ variables, denoted $U'_s \subseteq U_s$, so $U := U_1 \sqcup \dots \sqcup U_{s-1} \sqcup U'_s$ has exact size $D + 1$. Let $\sigma_a \in \{-1, +1\}^{U_a}$ ($a < s$) and $\sigma_s \in \{-1, +1\}^{U'_s}$ be the assignment along $\pi$, and let $\beta \in \{-1, +1\}^U$ be the unique assignment satisfying $T_{i_a}$ on $U_a$ (for $a < s$) and $T_{i_s}$ on $U'_s$.

Define $\rho' \in \{+1, -1, *\}^N$ by setting $\rho'(u) := \beta(u)$ for $u \in U$ and $\rho'(u) := \rho(u)$ for $u \notin U$.
1. **Probability ratio:** Since $\rho$ and $\rho'$ differ only on $U$ where $\rho(u) = *$ and $\rho'(u) = \beta(u) \in \{-1, +1\}$,
   $$
   \frac{\Pr[\rho]}{\Pr[\rho']} = \prod_{u \in U} \frac{2 q_u}{1 - q_u} \le \left(\frac{2 q_{\max}}{1 - q_{\max}}\right)^{D + 1} \le \left(\frac{5}{2} q_{\max}\right)^{D + 1},
   $$
   since $q_{\max} \le \frac{1}{5}$.
2. **Injective decoding with advice:** Record as advice, for each of the $D + 1$ variables in $U$ (ordered block-by-block $U_1, \dots, U_{s-1}, U'_s$): (i) its position in $[w]$ within its term $T_{i_a}$ ($w$ choices), (ii) a $1$-bit flag indicating whether it ends its block $U_a$ ($2$ choices), and (iii) its value in $\sigma$ ($2$ choices). There are at most $(4w)^{D+1}$ possible advice strings. Given $\rho'$ and the advice, the decoder recovers $T_{i_a}$, $U_a$, and $\sigma_a$ inductively for $a = 1, \dots, s$: every term $T_j$ ($j < i_a$) was already falsified by $\rho \cup \sigma_{<a}$, hence remains falsified by the extension $\rho' \cup \sigma_{<a}$; meanwhile $T_{i_a}$ is satisfied on $U_a$ (or $U'_s$, with $U_s \setminus U'_s$ still $*$ in $\rho'$) by $\beta$ and on its remaining literals by $\rho \cup \sigma_{<a}$, so $T_{i_a}$ is uniquely identified as the first term not falsified by $\rho' \cup \sigma_{<a}$. The advice then reveals $U_a$ (or $U'_s$) and $\sigma_a$. Finally, resetting $\rho(u) := *$ for $u \in U$ recovers $\rho$ uniquely.

Summing over all bad $\rho$ gives
$$
\Pr\big[\mathrm{depth}(\mathrm{CDT}(F|_\rho)) > D\big] \le \left(\frac{5}{2} q_{\max}\right)^{D+1} \cdot (4w)^{D+1} \sum_{\rho'} \Pr[\rho'] = (10 q_{\max} w)^{D + 1}. \quad \square
$$

### 6.3 The Layered Parallel-Witness $\mathsf{AC}^0$ Certificate $G_\kappa(\rho)$

Normalize $C$ to a layered alternating circuit of exact depth $d$ and total node count $s_0 \le 2 d s + 2 d (N + 1)$ (across Layers $0, 1, \dots, d$, so $|\mathrm{in}(v)| \le s_0$ for every gate $v$ at every layer $k \in \{1, \dots, d\}$). Set
$$
D := \left\lceil \frac{10(d + 1)\max(\log s_0, \log M)}{\log \ell} \right\rceil.
$$
Let $\Pi_D$ denote the set of all partial assignments $\pi : \mathrm{dom}(\pi) \to \{-1, +1\}$ with $\mathrm{dom}(\pi) \subseteq [N]$ and $|\mathrm{dom}(\pi)| \le D$. Note that
$$
|\Pi_D| = \sum_{j=0}^D \binom{N}{j} 2^j \le (2N + 1)^D \le (5 M)^D.
$$
Fix a deterministic total order $<$ on pairs $(u, \pi)$ (where $u$ is a gate and $\pi \in \Pi_D$).

Fix any stage map $\kappa \in \{1, \dots, d+1\}^N$. We construct by induction on layer $k = 0, 1, \dots, d$, for every gate $v$ at layer $k$, circuits $\mathrm{IsLeaf}_{v, \pi, b}(\bar{\rho}_k)$ ($\pi \in \Pi_D, b \in \{0, 1\}$) and $\mathrm{Bad}_v(\bar{\rho}_k)$ taking the trit indicators of $\rho$:

- **Base case ($k = 0$):** For an input literal $v$ testing $z_u = b_0$, define $\mathrm{IsLeaf}_{v, (u \mapsto b_0), 1} \equiv 1$, $\mathrm{IsLeaf}_{v, (u \mapsto -b_0), 0} \equiv 1$, all other $\mathrm{IsLeaf}_{v, \pi, b} \equiv 0$, and $\mathrm{Bad}_v \equiv 0$. For a constant leaf $b_0 \in \{0, 1\}$, set $\mathrm{IsLeaf}_{v, \emptyset, b_0} \equiv 1$ and all other predicates $\equiv 0$.
- **Inductive step ($k \ge 1$):** Suppose $v$ at layer $k$ is an $\mathrm{OR}$ gate with children $\mathrm{in}(v)$ at layer $k - 1$ (if $v$ is an $\mathrm{AND}$ gate, swap $1$ and $0$ everywhere below). Let $\mathcal{C}_v := \{(u, \pi') : u \in \mathrm{in}(v), \pi' \in \Pi_D\}$ ordered by $<$; note $|\mathcal{C}_v| \le s_0 |\Pi_D|$. Think of $\mathrm{IsLeaf}_{u, \pi', 1}(\bar{\rho}_{k-1})$ as the indicator that $(u, \pi')$ is an active term of the $D$-DNF $F_v$ representing $v|_{\bar{\rho}_{k-1}}$.
  For any partial assignment $\pi'$ and any extension $\tau = \bar{\rho}_k \cup \sigma$, define the width-$(\le D)$ $\mathrm{OR}$ gate $\mathrm{Falsified}(\pi', \bar{\rho}_k \cup \sigma) := \bigvee_{z \in \mathrm{dom}(\pi') \setminus \mathrm{dom}(\sigma)} \mathbf{1}[\bar{\rho}_k(z) = -\pi'(z)]$ (or constant $1$ if $\sigma$ already disagrees with $\pi'$ on $\mathrm{dom}(\pi') \cap \mathrm{dom}(\sigma)$).
  1. **Definition of $\mathrm{IsLeaf}_{v, \pi, 1}(\bar{\rho}_k)$** ($\pi \in \Pi_D$): an $\mathrm{OR}$ over all valid witness tuples $\big(r;\, (u_1, \pi_1) < \dots < (u_r, \pi_r);\, (U_1, \dots, U_r)\big)$ with $1 \le r \le D + 1$, $(u_a, \pi_a) \in \mathcal{C}_v$, pairwise disjoint $U_1 \sqcup \dots \sqcup U_r = \mathrm{dom}(\pi)$ where $U_1, \dots, U_{r-1}$ are **non-empty**, $U_r$ may be empty or non-empty, each $U_a \subseteq \mathrm{dom}(\pi_a)$, and statically (writing $\sigma_{a-1} := \pi|_{U_1 \cup \dots \cup U_{a-1}}$): $\sigma_{a-1}$ agrees with $\pi_a$ on $\mathrm{dom}(\pi_a) \cap \mathrm{dom}(\sigma_{a-1})$ for all $a \le r$, $\pi|_{U_a}$ falsifies $\pi_a$ on $U_a$ for $a < r$, and $\pi|_{U_r}$ satisfies $\pi_r$ on $U_r$. For each valid tuple, take the $\mathrm{AND}$ of:
     - $\mathrm{IsLeaf}_{u_a, \pi_a, 1}(\bar{\rho}_{k-1})$ for all $a \in \{1, \dots, r\}$;
     - $\mathbf{1}[\bar{\rho}_k(z) = *]$ for all $z \in U_a$ and $\mathbf{1}[\bar{\rho}_k(z) = \pi_a(z)]$ for all $z \in \mathrm{dom}(\pi_a) \setminus (U_a \cup \mathrm{dom}(\sigma_{a-1}))$, for all $a \in \{1, \dots, r\}$;
     - $\neg \mathrm{IsLeaf}_{u', \pi', 1}(\bar{\rho}_{k-1}) \lor \mathrm{Falsified}(\pi', \bar{\rho}_k \cup \sigma_{a-1})$ for every $a \in \{1, \dots, r\}$ and every $(u', \pi') \in \mathcal{C}_v$ strictly between $(u_{a-1}, \pi_{a-1})$ and $(u_a, \pi_a)$ (taking $(u_0, \pi_0) := -\infty$).
  2. **Definition of $\mathrm{IsLeaf}_{v, \pi, 0}(\bar{\rho}_k)$** ($\pi \in \Pi_D$): an $\mathrm{OR}$ over all valid witness tuples $\big(r;\, (u_1, \pi_1) < \dots < (u_r, \pi_r);\, (U_1, \dots, U_r)\big)$ with $0 \le r \le D$, pairwise disjoint **non-empty** $U_1 \sqcup \dots \sqcup U_r = \mathrm{dom}(\pi)$, each $U_a \subseteq \mathrm{dom}(\pi_a)$, $\sigma_{a-1}$ agreeing with $\pi_a$ on overlap, and $\pi|_{U_a}$ falsifying $\pi_a$ on $U_a$ for all $1 \le a \le r$. For each tuple, take the $\mathrm{AND}$ of the three conditions above **plus**:
     - $\neg \mathrm{IsLeaf}_{u', \pi', 1}(\bar{\rho}_{k-1}) \lor \mathrm{Falsified}(\pi', \bar{\rho}_k \cup \pi)$ for every $(u', \pi') \in \mathcal{C}_v$ with $(u', \pi') > (u_r, \pi_r)$.
  3. **Definition of $\mathrm{Bad}_v(\bar{\rho}_k)$:** an $\mathrm{OR}$ over all valid witness tuples $\big(r;\, (u_1, \pi_1) < \dots < (u_r, \pi_r);\, (U_1, \dots, U_r);\, (\alpha_1, \dots, \alpha_{r-1})\big)$ with $1 \le r \le D + 1$, pairwise disjoint **non-empty** $U_a \subseteq \mathrm{dom}(\pi_a)$ satisfying $\sum_{a=1}^{r-1} |U_a| \le D < \sum_{a=1}^r |U_a| \le 2D$, and $\alpha_a \in \{-1, +1\}^{U_a}$ falsifying $\pi_a$ on $U_a$ ($a < r$) with $\sigma_{a-1} := \alpha_1 \cup \dots \cup \alpha_{a-1}$ agreeing with $\pi_a$ on overlap. For each tuple, take the $\mathrm{AND}$ of the same three conditions (active terms, star/satisfied checks on $\bar{\rho}_k$, and earlier terms absent or falsified by $\bar{\rho}_k \cup \sigma_{a-1}$).
- **Final Stage ($k = d + 1$):** Using $\bar{\rho}_{d+1} = \rho$, define
  $$
  \mathrm{NonConst}(\bar{\rho}_d, \rho) := \bigvee_{\pi \in \Pi_D} \bigvee_{b \in \{0, 1\}} \left( \mathrm{IsLeaf}_{v_{\mathrm{top}}, \pi, b}(\bar{\rho}_d) \;\land\; \bigwedge_{z \in \mathrm{dom}(\pi)} \mathbf{1}[\rho(z) \neq -\pi(z)] \;\land\; \bigvee_{z \in \mathrm{dom}(\pi)} \mathbf{1}[\rho(z) = *] \right),
  $$
  and define the overall certificate circuit:
  $$
  G_\kappa(\rho) := \left( \bigvee_{k=1}^d \bigvee_{v \in \mathrm{Layer}\, k} \mathrm{Bad}_v(\bar{\rho}_k) \right) \;\lor\; \mathrm{NonConst}(\bar{\rho}_d, \rho).
  $$

### Lemma 6.3 (Soundness, Completeness, Depth, and Size of $G_\kappa$)
*Fix any $\kappa \in \{1, \dots, d + 1\}^N$.*
1. *(Deterministic Soundness)* For every $\rho \in \{+1, -1, *\}^N$, if $G_\kappa(\rho) = 0$ then $C|_\rho$ is constant.
2. *(Completeness under $\mathcal{U}_T$)* Let $q_{\mathrm{stage}} := \max(q_X, q_Y)^{1/(d+1)} = q_Y^{1/(d+1)}$. Provided $q_{\mathrm{stage}} \le \frac{1}{5}$ and $10 q_{\mathrm{stage}} D \le \ell^{-\frac{3}{10(d+1)}}$,
   $$
   \mathbb{E}_{\kappa \sim \mathcal{K}}\Big[\Pr_{\rho \sim \mathcal{U}_T}\big[G_\kappa(\rho) = 1\big]\Big]
   \le d \cdot M^{-2} + D \cdot q_{\mathrm{stage}}.
   $$
3. *(Complexity)* $G_\kappa$ is computed by an $\mathsf{AC}^0$ trit circuit (with negations pushed to input trit indicators) of depth $d' \le 3 d + 5$ and size $s' \le \exp\big(C_4(D \log s_0 + D^2 \log M)\big)$ for an absolute constant $C_4 > 0$.

**Proof.**
**Part (1) (Deterministic Soundness).** Suppose $G_\kappa(\rho) = 0$, so $\mathrm{Bad}_v(\bar{\rho}_k) = 0$ for all $k \in [d]$ and $v \in \mathrm{Layer}\,k$, and $\mathrm{NonConst}(\bar{\rho}_d, \rho) = 0$. We prove by induction on $k = 0, 1, \dots, d$ that every gate $v \in \mathrm{Layer}\,k$ satisfies: $v|_{\bar{\rho}_k}$ is computed by a decision tree $T_v(\bar{\rho}_k)$ of depth $\le D$ querying only variables that are $*$ in $\bar{\rho}_k$, and for every $\pi \in \Pi_D$ and $b \in \{0, 1\}$, $\mathrm{IsLeaf}_{v, \pi, b}(\bar{\rho}_k) = 1 \iff \pi$ is a $b$-leaf of $T_v(\bar{\rho}_k)$.

For $k = 0$, this holds by definition. For $k - 1 \to k$, assume the inductive hypothesis for Layer $k - 1$, and take an $\mathrm{OR}$ gate $v \in \mathrm{Layer}\,k$ (the $\mathrm{AND}$ case is dual). Then $v|_{\bar{\rho}_{k-1}}$ equals the ordered $D$-DNF $F_v$ whose active terms are precisely those $(u, \pi') \in \mathcal{C}_v$ with $\mathrm{IsLeaf}_{u, \pi', 1}(\bar{\rho}_{k-1}) = 1$. Since every active term $(u, \pi')$ queries only variables that are $*$ in $\bar{\rho}_{k-1}$, restricting $F_v$ by the stage-$k$ step $\rho^{(k)}$ is identical to evaluating the literals of $F_v$ under $\bar{\rho}_k$. Run $\mathrm{CDT}(F_v|_{\bar{\rho}_k})$:
- By construction of $\mathrm{Bad}_v(\bar{\rho}_k)$, the tree $\mathrm{CDT}(F_v|_{\bar{\rho}_k})$ has depth $> D$ if and only if some branch encounters a first sequence of active terms $(u_1, \pi_1) < \dots < (u_r, \pi_r)$ pushing cumulative queried count from $\sum_{a<r} |U_a| \le D$ to $\sum_{a \le r} |U_a| > D$, which holds if and only if $\mathrm{Bad}_v(\bar{\rho}_k) = 1$. Since $\mathrm{Bad}_v(\bar{\rho}_k) = 0$, $T_v(\bar{\rho}_k) := \mathrm{CDT}(F_v|_{\bar{\rho}_k})$ has depth $\le D$, computes $v|_{\bar{\rho}_k}$, and queries only variables that are $*$ in $\bar{\rho}_k$.
- Furthermore, every $1$-leaf (resp. $0$-leaf) $\pi$ of $T_v(\bar{\rho}_k)$ has $|\mathrm{dom}(\pi)| \le D$ and corresponds bijectively to a unique sequence of steps matching $\mathrm{IsLeaf}_{v, \pi, 1}(\bar{\rho}_k) = 1$ (resp. $\mathrm{IsLeaf}_{v, \pi, 0}(\bar{\rho}_k) = 1$), completing the induction up to $k = d$.

At $k = d$, $T := T_{v_{\mathrm{top}}}(\bar{\rho}_d)$ is a complete decision tree of depth $\le D$ computing $C|_{\bar{\rho}_d}$. Let $z \in \{-1, +1\}^N$ be any complete assignment extending $\rho$ (hence also extending $\bar{\rho}_d$). Then $z$ follows a unique root-to-leaf path $\pi^*$ of $T$, which has $\mathrm{IsLeaf}_{v_{\mathrm{top}}, \pi^*, b}(\bar{\rho}_d) = 1$ (for some $b \in \{0, 1\}$) and is consistent with $\rho$ ($\rho(u) \neq -\pi^*(u)$ for all $u \in \mathrm{dom}(\pi^*)$). Since $\mathrm{NonConst}(\bar{\rho}_d, \rho) = 0$, no variable in $\mathrm{dom}(\pi^*)$ can be $*$ in $\rho$; thus $\rho(u) = \pi^*(u)$ for every $u \in \mathrm{dom}(\pi^*)$. Consequently, *every* complete assignment $z'$ extending $\rho$ follows the exact same path $\pi^*$ and evaluates to $C(z') = b$. Hence $C|_\rho \equiv b$ is constant!

**Part (2) (Completeness under $\mathcal{U}_T$).** By Lemma 6.1, under $(\rho, \kappa) \sim \mathcal{U}_T \otimes \mathcal{K}$, the cumulative sequence $(\bar{\rho}_1, \dots, \bar{\rho}_{d+1})$ equals $(\tilde{\rho}^{(1)}, \tilde{\rho}^{(1)} \circ \tilde{\rho}^{(2)}, \dots, \tilde{\rho}^{(1)} \circ \dots \circ \tilde{\rho}^{(d+1)})$ for independent $\tilde{\rho}^{(k)}$ with survival probabilities $q_u^{\mathrm{stage}} \le q_{\mathrm{stage}} \le \frac{1}{5}$.
- Condition on $\bar{\rho}_{k-1}$ such that all $\mathrm{Bad}_u(\bar{\rho}_{k-1}) = 0$ at layers $< k$. Then for each gate $v \in \mathrm{Layer}\,k$, $v|_{\bar{\rho}_{k-1}}$ is an ordered $D$-DNF (or $D$-CNF; for $k = 1$, width $1 \le D$) depending only on variables alive in $\bar{\rho}_{k-1}$, and $\tilde{\rho}^{(k)}$ is an independent product restriction with survival probabilities $\le q_{\mathrm{stage}}$. By Lemma 6.2 and our choice of $D \ge \frac{10(d+1)\max(\log s_0, \log M)}{\log \ell}$,
  $$
  \Pr_{\tilde{\rho}^{(k)}}\big[\mathrm{Bad}_v(\bar{\rho}_k) = 1 \mid \bar{\rho}_{k-1} \text{ good}\big]
  \le (10 q_{\mathrm{stage}} D)^{D + 1} \le \ell^{-\frac{3}{10(d+1)} \cdot D} \le \max(s_0, M)^{-3}.
  $$
  Union-bounding over all $\le s_0$ gates across layers $k = 1, \dots, d$ bounds $\Pr[\exists k, v : \mathrm{Bad}_v(\bar{\rho}_k) = 1]$ by $d \cdot s_0 \cdot \max(s_0, M)^{-3} \le d \cdot M^{-2}$.
- Condition on $\bar{\rho}_d$ being good, so $T = T_{v_{\mathrm{top}}}(\bar{\rho}_d)$ has depth $\le D$ on variables alive in $\bar{\rho}_d$. Expose the independent restriction $\tilde{\rho}^{(d+1)}$ adaptively down $T$ starting from the root: at each step (at most $D$ steps), the queried variable stays $*$ with probability $\le q_{\mathrm{stage}}$. If no queried variable stays $*$, we reach a unique leaf $\pi^*$ of $T$ whose every variable is fixed by $\rho$ to match $\pi^*$, while every other leaf $\pi \neq \pi^*$ of $T$ disagrees with $\pi^*$ at their first divergence node and is therefore inconsistent with $\rho$; hence $\mathrm{NonConst}(\bar{\rho}_d, \rho) = 0$. By union bound over at most $D$ steps, $\Pr[\mathrm{NonConst}(\bar{\rho}_d, \rho) = 1 \mid \bar{\rho}_d \text{ good}] \le D \cdot q_{\mathrm{stage}}$.

Summing the two probabilities yields Part (2).

**Part (3) (Depth and Size).** We track the circuit depth $\Delta_k$ (with negations pushed to leaves, so every subcircuit and its negation share the same depth) of $\mathrm{IsLeaf}_{v, \pi, b}(\bar{\rho}_k)$ and $\mathrm{Bad}_v(\bar{\rho}_k)$:
- Base case $k = 0$: $\Delta_0 = 0$ (constants).
- Layer $k - 1 \to k$: $\mathrm{IsLeaf}_{u', \pi', 1}(\bar{\rho}_{k-1})$ has depth $\Delta_{k-1}$ with top gate $\mathrm{OR}$ (for $k \ge 2$; constant at $k = 1$), so $\neg \mathrm{IsLeaf}_{u', \pi', 1}(\bar{\rho}_{k-1})$ has depth $\Delta_{k-1}$ with top gate $\mathrm{AND}$. Combining with the width-$D$ $\mathrm{OR}$ $\mathrm{Falsified}(\pi', \bar{\rho}_k \cup \sigma_{a-1})$ produces an $\mathrm{OR}$ gate at depth $\Delta_{k-1} + 1$. Taking the witness $\mathrm{AND}$ gives depth $\Delta_{k-1} + 2$, and the outer $\mathrm{OR}$ over witness tuples gives $\Delta_k \le \Delta_{k-1} + 3$ (with top gate $\mathrm{OR}$). Thus $\Delta_k \le 3 k$ for all $k \in \{1, \dots, d\}$.
- In $\mathrm{NonConst}(\bar{\rho}_d, \rho)$, the inner $\mathrm{AND}$ combines $\mathrm{IsLeaf}_{v_{\mathrm{top}}, \pi, b}$ (depth $\le 3d$, top gate $\mathrm{OR}$), single-trit checks, and a width-$D$ $\mathrm{OR}$ gate, giving depth $\le 3d + 1$; the outer $\mathrm{OR}$ of $\mathrm{NonConst}$ merges with the outer $\mathrm{OR}$ of $\bigvee_{k, v} \mathrm{Bad}_v(\bar{\rho}_k)$ into a single top $\mathrm{OR}$ gate of depth $d' \le 3d + 2 \le 3d + 5$.

For circuit size, construct the circuit as a DAG reusing the wires $\mathrm{IsLeaf}_{u, \pi', b}(\bar{\rho}_{k-1})$ computed at layer $k - 1$. At layer $k \in [d]$:
- Number of candidate terms per gate: $|\mathcal{C}_v| \le s_0 |\Pi_D| \le s_0 (5M)^D$.
- Number of witness tuples per predicate ($\mathrm{IsLeaf}_{v, \pi, b}$ or $\mathrm{Bad}_v$):
  - $r \le D + 1$ ($D + 2$ choices),
  - sequence $(u_1, \pi_1), \dots, (u_r, \pi_r)$: at most $|\mathcal{C}_v|^{D + 1} \le (s_0 (5M)^D)^{D + 1}$ choices,
  - subsets $U_a \subseteq \mathrm{dom}(\pi_a)$ ($|\mathrm{dom}(\pi_a)| \le D$): at most $(2^D)^{D + 1}$ choices,
  - assignments $\alpha_a \in \{-1, +1\}^{U_a}$ ($\sum_{a<r}|U_a| \le D$): at most $2^D$ choices.
  Thus the number of witness tuples per predicate is $B_k \le (D + 2) s_0^{D + 1} (10 M)^{D(D + 1)} 2^D$.
- Since the strict intervals between $(u_0, \pi_0) < (u_1, \pi_1) < \dots < (u_r, \pi_r)$ (and above $(u_r, \pi_r)$ for $0$-leaves) are pairwise disjoint subsets of $\mathcal{C}_v$, each tuple creates $1$ middle $\mathrm{AND}$ gate and at most $|\mathcal{C}_v|$ bottom $\mathrm{OR}$ gates (each of fan-in $\le D + 1$); including the $1$ outer $\mathrm{OR}$ gate per predicate, each predicate uses at most $1 + B_k(1 + |\mathcal{C}_v|) \le B_k(1 + (D + 1)|\mathcal{C}_v|)$ gates.
- There are at most $s_0 (2|\Pi_D| + 1)$ predicates at layer $k$.
- Doubling the total gate count to push $\mathrm{NOT}$ gates to the leaves and adding $O(D |\Pi_D|)$ gates for $\mathrm{NonConst}$ gives total size
  $$
  s' \le 2 d \cdot s_0 (2|\Pi_D| + 1) \cdot B_k \cdot \big(1 + (D + 1)|\mathcal{C}_v|\big) + O(D |\Pi_D|)
  \le \exp\Big(C_4\big(D \log s_0 + D^2 \log M\big)\Big)
  $$
  for an absolute constant $C_4 > 0$. $\square$

---

## 7. Proof of Theorem 1 and Corollary 2

**Proof of Theorem 1.**
If $m = 0$, the two distributions are identical and the distinguishing advantage is $0$. Assume $m \ge 1$ and set $M := \max(t, m, \ell) \in [\ell, \ell^A]$, so $\log \ell \le \log M \le A \log \ell$. Normalize the depth-$(\le d)$, size-$s$ circuit $C$ to a layered alternating circuit of exact depth $d$ and total node count $s_0 \le 2 d s + 2 d (t + m + 1) \le 2 d \exp((\log \ell)^c) + 2 d (2 \ell^A + 1)$.

Let $\ell \ge \ell_0(A, d, c)$ be sufficiently large that:
1. $\ell^{1/20} \ge 10^4 \sqrt{A \log \ell} \ge 10^4 \sqrt{\log M}$ (verifying the hypothesis of Lemma 3.1 and Theorem 4.3);
2. $q_Y \le 45 \ell^{-9/20} \sqrt{A \log \ell} \le \ell^{-2/5}$, so $q_{\mathrm{stage}} = q_Y^{1/(d+1)} \le \ell^{-\frac{2}{5(d+1)}} \le \frac{1}{5}$;
3. With $D = \lceil \frac{10(d+1)\max(\log s_0, \log M)}{\log \ell} \rceil = O_{A, d, c}((\log \ell)^{c - 1})$, we have $10 q_{\mathrm{stage}} D \le \ell^{-\frac{3}{10(d+1)}}$ (verifying the hypothesis of Lemma 6.3(2)).

Note that $D \log s_0 + D^2 \log M = O_{A, d, c}\big((\log \ell)^{2c - 1}\big)$, so by Lemma 6.3(3) every circuit $G_\kappa$ ($\kappa \in \{1, \dots, d+1\}^{t+m}$) has depth $d' \le 3d + 5$ and size $s'$ satisfying
$$
\log_2 s' \le C_5(A, d, c) \cdot (\log \ell)^{2c - 1}.
$$
By Lemma 2.1 (absorbing $20\, C_{\mathrm{Tal}}^{2(d'-1)} \le 20\, C_{\mathrm{Tal}}^{6d + 8}$ into $C_6(A, d, c)$),
$$
L_{1, 2}(d', s') \le 20 \big(C_{\mathrm{Tal}} \log_2 s'\big)^{2(d' - 1)} \le C_6(A, d, c) \cdot (\log \ell)^{2(3d + 4)(2c - 1)}.
$$

Applying Theorem 4.3(1) to $G_\kappa$ for every fixed $\kappa$ and then taking expectation over $\kappa \sim \mathcal{K}$ alongside Lemma 6.3(2) yields
$$
\begin{aligned}
\mathbb{E}_{\kappa \sim \mathcal{K}}\Big[\Pr_{\rho \sim \mathcal{D}_T}[G_\kappa(\rho) = 1]\Big]
&\le \mathbb{E}_{\kappa \sim \mathcal{K}}\Big[\Pr_{\rho \sim \mathcal{U}_T}[G_\kappa(\rho) = 1]\Big]
 + C_2 \cdot L_{1, 2}(d', s') \left(\frac{\sqrt{\log M}}{\ell^{1/20}} + \frac{p \log M}{\ell^{1/10}}\right) + C_2(p + 1) M^{-40} \\
&\le d M^{-2} + D \cdot \ell^{-\frac{2}{5(d+1)}}
 + C_2 C_6 (\log \ell)^{2(3d+4)(2c-1)} \left(\frac{\sqrt{A\log\ell}}{\ell^{1/20}} + \frac{p A \log\ell}{\ell^{1/10}}\right) + C_2(p+1)\ell^{-40}.
\end{aligned}
$$
By averaging, there exists a fixed stage map $\kappa^* \in \{1, \dots, d+1\}^{t+m}$ whose probability $\Pr_{\rho \sim \mathcal{D}_T}[G_{\kappa^*}(\rho) = 1]$ is at most the right-hand side. By deterministic soundness (Lemma 6.3(1)),
$$
\Pr_{\rho \sim \mathcal{D}_T}\big[C|_\rho \text{ is not constant}\big] \le \Pr_{\rho \sim \mathcal{D}_T}\big[G_{\kappa^*}(\rho) = 1\big].
$$

Now combine the triangle inequality with Lemma 5.1 and Theorem 4.3(2):
$$
\big|\Pr_{\mu_\infty}[C = 1] - \Pr_{U_{t+m}}[C = 1]\big|
\le \big|\Pr_{\mu_\infty}[C = 1] - \Pr_{\mu_T}[C = 1]\big| + \big|\Pr_{\mu_T}[C = 1] - \Pr_{U_{t+m}}[C = 1]\big|.
$$
Every error term is bounded by $O_{A, d, c}\!\left(\ell^{-\frac{1}{20(d+1)}} (\log \ell)^{2(3d+4)(2c-1) + 2}\right)$:
- $D \cdot \ell^{-\frac{2}{5(d+1)}} = O_{A, d, c}\big((\log \ell)^{c-1} \ell^{-\frac{8}{20(d+1)}}\big) \le O_{A, d, c}\big(\ell^{-\frac{1}{20(d+1)}} (\log \ell)^{C_1}\big)$;
- $\ell^{-1/20} \le \ell^{-\frac{1}{20(d+1)}}$ (since $d \ge 1$) and, for every $0 \le p \le \ell^{1/20}$, $p \ell^{-1/10} \le \ell^{-1/20} \le \ell^{-\frac{1}{20(d+1)}}$;
- $L_{1, 1}(d, s) / \sqrt{\ell} = O_{d, c}((\log\ell)^{c(d-1)} \ell^{-1/2})$, $d M^{-2} \le d \ell^{-2}$, $m e^{-\ell^{1/10}/3}$, $4 M^{-19}$, and $C_2(p + 1)\ell^{-40} \le 2 C_2 \ell^{-39}$ are all strictly lower order.

This establishes Theorem 1. $\square$

**Proof of Corollary 2.**
In Fefferman–Umans (`arXiv:1007.0305` Theorems 3.2 and 4.4; `FSUV13` Section 2.3), for $q = 2^r$ and $N = q^2$, the paired-lines unitary $A$ has $M = N/2$ active rows (placed in the top halves of the blocks prior to row reordering) whose supports form a $(2q, 4)$-design $\mathcal{D}$ on $[N]$ (so $\ell = 2q$, $p = 4$, $t = N = \ell^2/4$, $m = N/2 = \ell^2/8$, with fixed balanced sign patterns $\sigma_i \in \{-1, +1\}^{2q}$). Up to that fixed row reordering, the distribution $D_{A, N/2}$ equals $(U_N, NW_{\mathcal{D}}^{\mathrm{majority}}(U_N), U_{N/2})$ on $\{-1, +1\}^{2N}$. For any depth-$d$ circuit $C$ on $2N$ inputs of size $\exp((\log N)^c)$ and any fixed setting $z' \in \{-1, +1\}^{N/2}$ of the independent uniform suffix $U_{N/2}$, the restricted circuit $C(\cdot, z')$ has depth $\le d$ and size $\le \exp((\log N)^c)$, so Theorem 1 gives $|\Pr[C(U_N, NW_{\mathcal{D}}^{\mathrm{majority}}(U_N), z') = 1] - \Pr[C(U_{3N/2}, z') = 1]| \le o(1)$ uniformly in $z'$. Averaging over $z' \sim U_{N/2}$ shows that $D_{A, N/2}$ $o(1)$-fools all constant-depth circuits of size $\exp(\operatorname{poly}\log N)$. Together with the $\mathsf{BQLOGTIME}$ distinguisher of Theorem 3.2 and the oracle-diagonalization conversion of `arXiv:1007.0305` Appendix C and `FSUV13` Section 2.6 (p. 823), this yields an oracle $O$ with $\mathsf{BQP}^O \not\subseteq \mathsf{PH}^O$. $\square$

---

## 8. Computational Verification Summary and Attribution

### 8.1 Exact Arithmetic Verification (`verify.py`)

The standalone exact-arithmetic Python verification script `verify.py` (using pure Python standard library `int` and `fractions.Fraction` only, with zero floating-point operations and a self-AST purity audit) independently verifies:
1. **Lemma 4.2 (Jacobi two-copy seed trits):** Exact simplex sum, expectation, Kolmogorov zero-drift PDE, and global ratio bounds $\frac{(1 - x^2)|\partial_x p^*|}{p^*} \le 2$, $\frac{(1 - x^2)|\partial_x p^\pm|}{p^\pm} \le 4$ over a dense rational grid on $[-1, 1] \times (0, 1]$.
2. **Lemma 2.2 (3-point simplex decomposition & Hessian reconstruction):** Exact marginal matching, nonnegativity, $w_{ab} \ge \frac{2}{3} p^b$ and $w_{ac} \ge p^c$, pivot elimination, and exact 2-coordinate Boolean-restriction Hessian reconstruction on concrete trit functions.
3. **Lemma 2.1 (Fourier $L_{1, 1}$ and $L_{1, 2}$ granularity bounds):** Exact Walsh–Hadamard verification of $L_{1, 2}(f) \le 4\sum_{k=2}^n (k-1)W^{\ge k}(f) = 4\sum_{|T|\ge 2}\binom{|T|}{2}\widehat{f}(T)^2$ and $L_{1, 1}(f) \le 2\sum_{k=1}^n W^{\ge k}(f)$ across diverse Boolean functions on $\{-1, +1\}^4$.
4. **Lemma 3.1 & Section 4.2 (Poisson-Binomial identities & even/odd tie-breaking):** Exact rational polynomial convolution verifying $t_+ + t_- = \ell$, $y_i^+(0) = y_i^-(0)$, exact derivatives $\partial_j y_i^\pm$ and $\partial_j y_i$ for both odd and even $\ell$ with $\tau_i \in \{-1, 0, \frac{1}{3}, +1\}$, certified rational bounds on $e^{\pm 1/2}, e^{\pm 3/2}$, $10e < 28$, and $2\pi e < 25$, and tilted variance distortion $\frac{1}{5}\sigma_0^2 \le g'(\eta) \le 5\sigma_0^2$ (while the independent verifier `notes/check-87-verify.py` additionally verifies finite-$\ell$ point-to-interval ratios and the exponential-tilting PMF identity).
5. **Lemmas 6.1–6.2 (Stage-splitting equivalence & uneven-$q$ Razborov injection):** Exact rational distribution match of $(\bar{\rho}_1, \dots, \bar{\rho}_{d+1})$ for $d+1 \in \{2, 3, 4\}$ with unequal $q_X \neq q_Y$, plus exhaustive verification of injectivity and exact reconstruction $\mathrm{decode}(\mathrm{encode}(\rho)) = \rho$ of Razborov's encoding map over all $3^6 = 729$ restrictions on a concrete $2$-DNF.
6. **Lemma 6.3 (Exhaustive soundness of $G_\kappa$):** Exact evaluation of the parallel-witness predicates $\mathrm{IsLeaf}$, $\mathrm{Bad}$, and $\mathrm{NonConst}$ across all $3^6 = 729$ restrictions on balanced depth-2 and depth-3 circuits (with both $\mathrm{OR}$ and $\mathrm{AND}$ top gates and multiple stage maps $\kappa$), verifying both exact match with $\mathrm{CDT}$ and $100\%$ deterministic soundness ($G_\kappa(\rho) = 0 \implies C|_\rho$ constant).

### 8.2 Literature Attribution

- **Fefferman & Umans** (`arXiv:1007.0305`, 2010) and **Fefferman, Shaltiel, Umans & Viola** (*ITCS* 2012 `DOI:10.1145/2090236.2090273`; *Theory of Computing* **9**(26):809–843, 2013 `DOI:10.4086/toc.2013.v009a026`): posed Conjecture 1 / Conjecture 2.6, proved the disjoint ($p = 0$) case via resamplability, and constructed the paired-lines unitary linking it to $\mathsf{BQP}^O \not\subseteq \mathsf{PH}^O$.
- **Avishay Tal** (*CCC* 2017 `DOI:10.4230/LIPIcs.CCC.2017.15`, building on **Håstad** *SICOMP* 2014): exponential Fourier tail bound $W^{\ge k}(f) \le 2 \cdot 2^{-k/O(\log s)^{d-1}}$ for $\mathsf{AC}^0$, which powers Lemma 2.1.
- **Raz & Tal** (*STOC* 2019 / *J. ACM* 2022) and **Xinyu Wu** (`arXiv:2007.02431`, 2020; *ECCC* TR18-202): pioneered $L_{1, 2}$-based Gaussian/stochastic-calculus fooling for smoothed Forrelation; our proof introduces the Jacobi diffusion with exact two-copy quadratic trit martingales and the constant-depth parallel-witness switching certificate $G_\kappa$ to handle unsmoothed hard-threshold Boolean NW-Majority without losing the tail $[T, \infty)$.
- **Razborov** (1995) and **Håstad** (1986): canonical decision tree encoding for the Switching Lemma.
- **Yamada & Watanabe** (1971) and **Karatzas & Shreve** (*Brownian Motion and Stochastic Calculus*): strong uniqueness and comparison for 1D Hölder-$1/2$ SDEs.
- **Shevtsova** (2010): Berry–Esseen constant $C_{\mathrm{BE}} \le 0.5600 < 1$ for non-identically distributed independent summands.
