# Separating Approximation Resistance from Strong Approximation Resistance at Arity 4 and Advancing Håst's 400-Predicate Classification

**Target:** `targets/hast-2005-4ary-approx-resistance`  
**Primary Sources:**
1. Gustav Håst (2005), *Beating a Random Assignment*, Ph.D. Thesis, KTH Royal Institute of Technology; restated verbatim in Per Austrin and Johan Håstad (2012/2014), *On the Usefulness of Predicates*, `arXiv:1204.5662v2` (`journal3.tex`, L190–194) and Per Austrin and Subhash Khot (2013), *A Characterization of Approximation Resistance for Even $k$-Partite CSPs*, `arXiv:1301.2731v1` (`partiteresistance.tex`, L126–134).
2. Subhash Khot, Madhur Tulsiani, and Pratik Worah (2014), *A Characterization of Strong Approximation Resistance*, *STOC 2014* / `ECCC TR13-075` (explicit open problem on whether approximation resistance and strong approximation resistance coincide), and the subsequent preprint `arXiv:1305.5500v2` / `ECCC TR13-146` (*A Characterization of Approximation Resistance*, `characterization.tex`, Theorem `sdp:thm`, L608–636 & L1506–1526; Lemma `eval-zero:lm`, L2381–2420).

---

## Executive Summary of Main Results

Modulo the symmetry group $B_4 = S_4 \ltimes \{-1, 1\}^4$ (order $384$) acting by variable permutations and literal negations, there are exactly **$400$** non-constant Boolean predicates of arity $4$ (verified by Burnside's lemma: $402 - 2 = 400$). Håst (2005) proved $79$ of them unconditionally $\mathsf{NP}$-hard approximation resistant, proved $275$ unconditionally polynomial-time approximable, and left **$46$ predicates open**. We prove four main theorems, with every combinatorial, algebraic, symbolic, and positivity calculation mechanically checked in exact pure-stdlib integer/`Fraction` arithmetic (`0` floats, `0` complex, `0` `ast.Div`) by [`verify.py`](verify.py):

| Result | Scope / Metric | Previous State of the Art | This Paper |
|---|---|---|---|
| **Theorem 1** | **AR vs. SAR Separation & KTW `1305.5500v2` Refutation** | Open since KTW *STOC 2014*; equivalence claimed in `arXiv:1305.5500v2` Thm `sdp:thm` | **Strict separation for every arity $k \ge 4$ (optimal)** via $4$ explicit arity-$4$ witnesses led by $S_3$-symmetric $P_*$ (`0x18ef`); **unconditional refutation** of `1305.5500v2` Thm `sdp:thm` + diagnosis of `Lemma eval-zero:lm` |
| **Theorem 2** | **Known Approximation-Resistant 4-ary Predicates** | $79 / 400$ (Håst 2005; Austrin–Håstad `1204.5662v2` §8.1 `thm:resist_general`) | **$86 / 400$**: **$7$ brand-new** UG-hard predicates (`0x16ff, 0x18ef, 0x19eb, 0x1bd7, 0x1ee6, 0x1efb, 0x1ff6`), all $7$ strictly among Håst's $46$ open predicates, with unconditional $(1-\varepsilon, \rho(P)+\varepsilon)$ basic SDP gaps |
| **Theorem 3** | **Unconditionally Approximable 4-ary Predicates** | $275 / 400$ (Håst 2005); $354 / 400$ total classified ($46$ open) | **$293 / 400$** certified unconditionally approximable ($244$ deg-$1{+}2$ + $36$ zero-error Polya deg-$4$ + $13$ $T \ge 12$ Wick Polya deg-$4$ with $\ge 4.43 \times 10^6\times$ safety margin), strictly beating Håst by $\ge 18$; **$379 / 400$** classified ($\le 21$ open) |
| **Theorem 4** | **Strong Approximation Resistance ($\mathcal{F}_{\mathrm{sym}}$) at Arity 4** | $79$ known SAR via NP-hardness (strongness of GLST not systematically certified) | **$392 / 400$ classified**: all **$79 / 79$** Håst NP-hard predicates admit explicit **1-point** KTW vanishing measures (hence SAR), while **$313 / 321$** remaining predicates admit exact zero-float KTW non-vanishing certificates ($P \notin \mathcal{F}_{\mathrm{sym}}$, unconditionally weakly approximable) ($\le 8$ undecided) |

---

## 1. Exact Definitions, Primary-Source Conventions, and Notation

### 1.1 Verbatim Problem Statements

From Austrin and Khot (`arXiv:1301.2731v1`, `partiteresistance.tex` L126–134):

> "However, the next small case, predicates of arity $4$, is still not completely classified, and it is not at all clear whether there is a nice, clean characterization. We would like to emphasize that by a characterization we mean a necessary and sufficient condition. Modulo symmetries, there are $400$ non-constant predicates of arity $4$. Hast [Has05] showed $275$ of these to be approximable, $79$ of them to be approximation resistant, and left the status of the remaining $46$ open."

From Austrin and Håstad (`arXiv:1204.5662v2`, `journal3.tex` L190–194):

> "Hast [hast] studied predicates of arity 4 and of the (exactly) 400 different predicates, 79 are proven to be approximation resistant, 275 are found to be non-trivially approximable while the status of the remaining 46 predicates was not determined."

From Khot, Tulsiani, and Worah (`arXiv:1305.5500v2`, `characterization.tex` Theorem `sdp:thm`, L1506–1526):

> "**Theorem (`sdp:thm`).** Let $f : \{-1, 1\}^k \to \{0, 1\}$ be a predicate with $\rho(f) = \mathbb{E}_x[f(x)]$. Then one of the following holds:
> 1. There exists $\varepsilon > 0$, $d = k + 1$ and a rounding algorithm $\psi : \mathbb{R}^d \to \{-1, 1\}$ for the basic SDP relaxation, such that for any instance $\mathcal{I}$ of $\mathrm{MAX}\text{-}k\text{-}\mathrm{CSP}(f)$ with $\mathrm{SDP}(\mathcal{I}) \ge 1 - \varepsilon$, the expected value of the assignment produced by $\psi$ is at least $\rho(f) + \varepsilon$.
> 2. There exists a probability measure $\Lambda$ on $\mathcal{C}(f)$ such that for all $1 \le t \le k$, $\Lambda^{(t)} \equiv 0$."

### 1.2 $\mathrm{Max\text{-}E}k\text{-}\mathrm{CSP}(P)$, Approximation Resistance, and KTW Vanishing Measures

Let $k \ge 1$ and let $P : \{-1, 1\}^k \to \{0, 1\}$ be a non-constant Boolean predicate. Its **random-assignment threshold** is $\rho(P) := \mathbb{E}_{x \sim U_k}[P(x)] = 2^{-k} |P^{-1}(1)|$, and its **Fourier expansion** is
$$P(x) = \sum_{S \subseteq [k]} \widehat{P}(S) \chi_S(x), \qquad \chi_S(x) := \prod_{i \in S} x_i, \qquad \widehat{P}(S) := 2^{-k} \sum_{x \in \{-1, 1\}^k} P(x) \chi_S(x),$$
where $[k] := \{0, 1, \dots, k-1\}$ (or $\{1, \dots, k\}$ when indexed $1$-based for $P_*$). For $t \in \{1, \dots, k\}$, write $P_t(x) := \sum_{|S|=t} \widehat{P}(S) \chi_S(x)$.

An instance $\Phi = (V, \mathcal{C}, w)$ of **$\mathrm{Max\text{-}E}k\text{-}\mathrm{CSP}(P)$** (the standard model of Håst 2005, Austrin–Mossel 2009, Austrin–Håstad 2012, and Khot–Tulsiani–Worah 2014) consists of Boolean variables $V = \{x_1, \dots, x_n\}$ and a probability distribution $w$ over constraints $C = (i_1, \dots, i_k; \ell_1, \dots, \ell_k)$, where $i_1, \dots, i_k \in [n]$ are **$k$ pairwise distinct variables** and $\ell_1, \dots, \ell_k \in \{-1, 1\}$ are literal signs. An assignment $\sigma : [n] \to \{-1, 1\}$ achieves value
$$\mathrm{val}_\Phi(\sigma) := \mathbb{E}_{C \sim w}\!\left[P\big(\ell_1 \sigma(i_1), \dots, \ell_k \sigma(i_k)\big)\right], \qquad \mathrm{OPT}(\Phi) := \max_{\sigma : [n] \to \{-1, 1\}} \mathrm{val}_\Phi(\sigma).$$

- **Approximable / Approximation Resistant:** $P$ is **approximable** (resp. **basic-SDP approximable**) if there exist constants $\varepsilon, \delta > 0$ and a polynomial-time algorithm (resp. basic SDP rounding algorithm) that, given any instance $\Phi$ with $\mathrm{OPT}(\Phi) \ge 1 - \varepsilon$ (resp. $\mathrm{SDP}(\Phi) \ge 1 - \varepsilon$), outputs an assignment $\sigma$ with $\mathbb{E}[\mathrm{val}_\Phi(\sigma)] \ge \rho(P) + \delta$. Otherwise $P$ is **approximation resistant** (resp. **basic-SDP approximation resistant**, i.e., for every $\varepsilon > 0$ there exists a finite instance $\Phi$ with $\mathrm{SDP}(\Phi) \ge 1 - \varepsilon$ and $\mathrm{OPT}(\Phi) \le \rho(P) + \varepsilon$).
- **Weakly Approximable / Strongly Approximation Resistant:** $P$ is **weakly approximable** if there exist $\varepsilon, \delta > 0$ and a polynomial-time algorithm that on every $(1-\varepsilon)$-satisfiable instance produces $\sigma$ with $\mathbb{E}[|\mathrm{val}_\Phi(\sigma) - \rho(P)|] \ge \delta$ (equivalently, outputs $\sigma$ with either $\mathbb{E}[\mathrm{val}_\Phi(\sigma)] \ge \rho(P) + \delta$ or $\mathbb{E}[\mathrm{val}_\Phi(\sigma)] \le \rho(P) - \delta$). Otherwise $P$ is **strongly approximation resistant**.

**Basic SDP Relaxation and Moment Polytope $\mathcal{C}(P)$.** Given an instance $\Phi$ of $\mathrm{Max\text{-}E}k\text{-}\mathrm{CSP}(P)$, the **basic SDP relaxation** (Raghavendra *STOC 2008*; KTW *STOC 2014*) optimizes over unit vectors $v_0, v_1, \dots, v_n \in S^{N-1}$ and, for each constraint $C = (i_1, \dots, i_k; \ell_1, \dots, \ell_k)$, a local probability distribution $\mu_C \in \mathcal{D}(\{-1, 1\}^k)$ maximizing $\mathbb{E}_{C \sim w}[\Pr_{x \sim \mu_C}[P(x) = 1]]$ subject to the moment-matching constraints
$$\langle v_0, \ell_a v_{i_a} \rangle = \mathbb{E}_{x \sim \mu_C}[x_a] \quad (a \in [k]), \qquad \langle \ell_a v_{i_a}, \ell_b v_{i_b} \rangle = \mathbb{E}_{x \sim \mu_C}[x_a x_b] \quad (a < b \in [k]).$$
For any distribution $\mu \in \mathcal{D}(\{-1, 1\}^k)$, let $\zeta(\mu) \in \mathbb{R}^{(k+1)\times(k+1)}$ denote its symmetric positive semidefinite $(k+1) \times (k+1)$ moment matrix indexed by $\{0\} \cup [k]$, with diagonal entries $1$, bias entries $\zeta(\mu)_{0,a} = \zeta(\mu)_{a,0} = b_a := \mathbb{E}_\mu[x_a]$, and pairwise correlation entries $\zeta(\mu)_{a,b} = r_{ab} := \mathbb{E}_\mu[x_a x_b]$. The **accepting moment polytope** is the compact convex polytope
$$\mathcal{C}(P) := \left\{\zeta(\mu) : \mu \in \mathcal{D}\big(P^{-1}(1)\big)\right\} = \mathrm{conv}\!\left\{\zeta(\delta_x) : x \in P^{-1}(1)\right\}.$$

**KTW Vanishing Measures ($\mathcal{F}_{\mathrm{sym}}$).** Following Khot–Tulsiani–Worah (*STOC 2014* / `TR13-075`; `arXiv:1305.5500v2`, §2.3) and Syed–Tulsiani (*APPROX 2016*, §2.2), for any nonempty $S \subseteq [k]$ of size $t$, bijection $\pi : \{1, \dots, t\} \xrightarrow{\sim} S$, sign vector $s \in \{-1, 1\}^t$, and $\zeta \in \mathcal{C}(P)$, define the $(t+1)\times(t+1)$ matrix $\zeta_{S,\pi,s}$ with diagonal $1$, $(0, u)$-entry $s_u \zeta_{0, \pi(u)}$, and $(u, v)$-entry $s_u s_v \zeta_{\pi(u), \pi(v)}$. Given a Borel probability measure $\Lambda$ on $\mathcal{C}(P)$, let $\Lambda_{S,\pi,s}$ be the pushforward of $\Lambda$ under $\zeta \mapsto \zeta_{S,\pi,s}$, and for each $t \in \{1, \dots, k\}$ define the signed Borel measure on $\mathbb{R}^{(t+1)\times(t+1)}$:
$$\Lambda^{(t)} := \sum_{\substack{S \subseteq [k] \\ |S| = t}} \widehat{P}(S)\; \mathbb{E}_{\pi : [t] \xrightarrow{\sim} S}\; \mathbb{E}_{s \in \{-1, 1\}^t}\!\left[\left(\prod_{u=1}^t s_u\right) \Lambda_{S, \pi, s}\right].$$
We say $\Lambda$ is a **KTW vanishing measure** for $P$ if $\Lambda^{(t)} \equiv 0$ for every $t \in \{1, \dots, k\}$, and let $\mathcal{F}_{\mathrm{sym}}$ denote the class of predicates admitting a KTW vanishing measure. By **Khot–Tulsiani–Worah (*STOC 2014*, Theorem 1.1)**, a predicate $P$ is strongly approximation resistant for the basic SDP (and under UGC, strongly approximation resistant in polynomial time) **if and only if** $P \in \mathcal{F}_{\mathrm{sym}}$.

**Canonical Bitmask Indexing for Arity 4.** Order $\{-1, 1\}^4$ lexicographically as $x^{(0)}, \dots, x^{(15)}$ where $x^{(i)}_j = +1$ if bit $3 - j$ of $i$ is $0$ and $-1$ if bit $3 - j$ of $i$ is $1$ (so $x^{(0)} = (+1,+1,+1,+1)$, $x^{(15)} = (-1,-1,-1,-1)$). A predicate $P : \{-1, 1\}^4 \to \{0, 1\}$ is represented by its $16$-bit integer mask $\sum_{i=0}^{15} P(x^{(i)}) 2^i \in \{1, \dots, 2^{16}-2\}$. Each $B_4$-orbit is uniquely labeled by its minimum mask. Suite 1 of [`verify.py`](verify.py) confirms via direct enumeration and Burnside's lemma ($\frac{1}{384}\sum_{g \in B_4} 2^{c(g)} = 402$) that there are exactly $400$ non-constant orbits.

---

## 2. Uniform Rank-1 Fourth-Power Resistance Criterion (Proof of Theorem 2 & Theorem 1, Part A)

We establish a completely elementary mechanism producing $(1-\varepsilon, \rho(P)+\varepsilon)$ basic SDP integrality gaps and UG-hard approximation resistance on $4$-ary predicates that possess **no** pairwise-independent distribution and **no** KTW vanishing measure.

### 2.1 Exchangeable Rank-1 Gaussian Evaluation Lemma

**Lemma 2.1 (Exchangeable Rank-1 Gaussian Identity).** *Let $P : \{-1, 1\}^4 \to \{0, 1\}$, let $s = (s_0, s_1, s_2, s_3) \in \{-1, 1\}^4$, and let $\rho \in (0, 1)$. Define the $4 \times 4$ covariance matrix $\Sigma(s, \rho) := (1 - \rho) I_4 + \rho s s^T$ (diagonal entries $1$, off-diagonal entries $\rho s_i s_j$). Let $d \ge 1$ and let $(Y_0, Y_1, Y_2, Y_3) \sim \mathcal{N}_d(\Sigma(s, \rho))$ be jointly centered Gaussian vectors in $\mathbb{R}^d$ with $\mathbb{E}[Y_i Y_j^T] = \Sigma(s, \rho)_{ij} I_d$. Then for every odd measurable function $F : \mathbb{R}^d \to [-1, 1]$ (meaning $F(-y) = -F(y)$ for all $y \in \mathbb{R}^d$):*
$$\mathbb{E}\big[P(F(Y_0), F(Y_1), F(Y_2), F(Y_3))\big] = \rho(P) + c_2\, \mathbb{E}_{G}\!\left[g(G)^2\right] + c_4\, \mathbb{E}_{G}\!\left[g(G)^4\right],$$
*where $G, W \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0, I_d)$, $g(G) := \mathbb{E}_W[F(\sqrt{\rho}\, G + \sqrt{1 - \rho}\, W)] \in [-1, 1]$, and*
$$c_2 := \sum_{0 \le i < j \le 3} \widehat{P}(\{i, j\}) s_i s_j, \qquad c_4 := \widehat{P}(\{0, 1, 2, 3\}) s_0 s_1 s_2 s_3.$$

*Proof.* Let $G, W_0, W_1, W_2, W_3 \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0, I_d)$ and set $Z_i := \sqrt{\rho}\, G + \sqrt{1 - \rho}\, W_i$. Then $(s_0 Z_0, s_1 Z_1, s_2 Z_2, s_3 Z_3)$ is jointly centered Gaussian with $\mathbb{E}[(s_i Z_i)(s_j Z_j)^T] = s_i s_j (\rho + (1-\rho)\delta_{ij}) I_d = \Sigma(s, \rho)_{ij} I_d$, so $(Y_0, \dots, Y_3) \stackrel{d}{=} (s_0 Z_0, \dots, s_3 Z_3)$. By oddness of $F$, $F(s_i Z_i) = s_i F(Z_i)$ identically. Conditioned on $G$, the random variables $F(Z_0), F(Z_1), F(Z_2), F(Z_3)$ are conditionally i.i.d. with conditional mean $g(G) = \mathbb{E}_W[F(\sqrt{\rho}\, G + \sqrt{1-\rho}\, W)]$. Moreover, since $W \stackrel{d}{=} -W$ and $F$ is odd,
$$g(-G) = \mathbb{E}_W[F(-\sqrt{\rho}\, G + \sqrt{1-\rho}\, W)] = \mathbb{E}_W[F(-\sqrt{\rho}\, G - \sqrt{1-\rho}\, W)] = -g(G),$$
so $g$ is an odd function of $G$. Expanding $P$ in the Fourier basis and conditioning on $G$ gives, for every $S \subseteq \{0, 1, 2, 3\}$:
$$\mathbb{E}\!\left[\prod_{i \in S} F(Y_i)\right] = \left(\prod_{i \in S} s_i\right) \mathbb{E}_G\!\left[\prod_{i \in S} \mathbb{E}_{W_i}[F(Z_i) \mid G]\right] = \left(\prod_{i \in S} s_i\right) \mathbb{E}_G\!\left[g(G)^{|S|}\right].$$
For $|S| \in \{1, 3\}$, $g(G)^{|S|}$ is an odd integrable function of the symmetric Gaussian $G \sim \mathcal{N}(0, I_d)$, so $\mathbb{E}_G[g(G)^{|S|}] = 0$. Summing over $|S| \in \{0, 2, 4\}$ yields $\rho(P) + c_2\, \mathbb{E}_G[g(G)^2] + c_4\, \mathbb{E}_G[g(G)^4]$. $\blacksquare$

**Corollary 2.2 (Sign Criterion).** *If $c_2 \le 0$ and $c_2 + c_4 \le 0$, then for every $d \ge 1$, every $\rho \in (0, 1)$, and every odd measurable $F : \mathbb{R}^d \to [-1, 1]$,*
$$\mathbb{E}_{(Y_0,\dots,Y_3) \sim \mathcal{N}_d(\Sigma(s,\rho))}\!\big[P(F(Y_0), F(Y_1), F(Y_2), F(Y_3))\big] \le \rho(P).$$

*Proof.* For every $t \in [-1, 1]$, $0 \le t^4 \le t^2 \le 1$, so $t^2 - t^4 \ge 0$ and $t^4 \ge 0$. Hence
$$c_2 t^2 + c_4 t^4 = c_2 (t^2 - t^4) + (c_2 + c_4) t^4 \le 0.$$
Applying this pointwise to $t = g(G) \in [-1, 1]$ and taking expectation over $G$ in Lemma 2.1 gives the result. $\blacksquare$

### 2.2 Self-Contained Finite Basic SDP Integrality Gap

**Theorem 2.3 (Unconditional Basic SDP Integrality Gap).** *Let $P : \{-1, 1\}^4 \to \{0, 1\}$ admit a probability distribution $\nu^* \in \mathcal{D}(P^{-1}(1))$ whose moments satisfy $\mathbb{E}_{\nu^*}[x_i] = 0$ ($0 \le i \le 3$) and $\mathbb{E}_{\nu^*}[x_i x_j] = \rho_0 s_i s_j$ ($0 \le i < j \le 3$) for some $\rho_0 \in (0, 1)$ and $s \in \{-1, 1\}^4$ such that $c_2 \le 0$ and $c_2 + c_4 \le 0$. Then for every $\varepsilon \in (0, \min(\tfrac{1}{4}, 3(1-\rho_0)))$ (hence for all $\varepsilon > 0$ after shrinking $\varepsilon$), there exists a finite instance $\Phi$ of $\mathrm{Max\text{-}E4\text{-}CSP}(P)$ (with $4$ pairwise distinct variables per constraint) such that*
$$\mathrm{SDP}(\Phi) \ge 1 - \varepsilon \qquad \text{and} \qquad \mathrm{OPT}(\Phi) \le \rho(P) + \varepsilon.$$
*Moreover, by Raghavendra–Steurer (FOCS 2009) and Khot–Saket (FOCS 2009), the same $(1-\varepsilon, \rho(P)+\varepsilon)$ gap lifts to $\omega(1)$ rounds of the mixed Sherali–Adams + SDP hierarchy.*

*Proof.* Set $\rho := (1 - \varepsilon)\rho_0 \in (0, \rho_0)$ and $\eta := \frac{\varepsilon}{24} > 0$. Let $d \ge 1$ be a sufficiently large integer (chosen below). Choose a finite antipodally symmetric $\eta$-net $\mathcal{N}_\eta = \{u^{(1)}, -u^{(1)}, \dots, u^{(M)}, -u^{(M)}\} \subset S^{d-1}$ with $\mathcal{N}_\eta^+ = \{u^{(1)}, \dots, u^{(M)}\}$. Define the Borel-measurable antipodal snapping map $\mathrm{snap} : S^{d-1} \to \mathcal{N}_\eta$ by choosing $u \in \mathcal{N}_\eta$ maximizing $\langle w, u \rangle$ (equivalently minimizing $\|w - u\|_2$), breaking ties among pairs $\{u^{(r)}, -u^{(r)}\}$ by smallest index $r$, and breaking the measure-zero tie $\langle w, u^{(r)} \rangle = 0$ by picking $+u^{(r)}$ if the first nonzero coordinate of $w$ is positive and $-u^{(r)}$ otherwise. Then $\mathrm{snap}(-w) = -\mathrm{snap}(w)$ and $\|\mathrm{snap}(w) - w\|_2 \le \eta$ hold identically for all $w \in S^{d-1}$.

Consider the random tuple $(Y_0, Y_1, Y_2, Y_3) \sim \mathcal{N}_d(\Sigma(s, \rho))$, normalize $\hat{Y}_a := Y_a / \|Y_a\|_2 \in S^{d-1}$ (defined a.s.), and snap $u_a := \mathrm{snap}(\hat{Y}_a) \in \mathcal{N}_\eta$. For each pair $0 \le a < b \le 3$, define the inner-product error $E_{ab} := \langle u_a, u_b \rangle - \rho s_a s_b$, and consider the good event
$$\mathcal{G} := \left\{\max_{0 \le a < b \le 3} |E_{ab}| \le \frac{\varepsilon}{6}\right\}.$$
By standard sub-exponential concentration of Gaussian inner products in $\mathbb{R}^d$, $\langle \hat{Y}_a, \hat{Y}_b \rangle \to \rho s_a s_b$ in probability as $d \to \infty$ (with tail $\Pr[|\langle \hat{Y}_a, \hat{Y}_b \rangle - \rho s_a s_b| > \delta] \le C e^{-c \delta^2 d}$). Since $|\langle u_a, u_b \rangle - \langle \hat{Y}_a, \hat{Y}_b \rangle| \le \|u_a - \hat{Y}_a\|_2 + \|u_b - \hat{Y}_b\|_2 \le 2\eta = \frac{\varepsilon}{12}$, choosing $d$ sufficiently large guarantees $\Pr[\mathcal{G}] \ge 1 - \frac{\varepsilon}{4}$.

Observe that on $\mathcal{G}$, for every pair $a < b$, $|\langle u_a, u_b \rangle| \le \rho + \frac{\varepsilon}{6} < \rho_0 + \frac{1-\rho_0}{2} < 1$, which forces $u_a \neq \pm u_b$: the four variables represented by $u_0, u_1, u_2, u_3$ are **automatically pairwise distinct**!

Now define the finite weighted $\mathrm{Max\text{-}E4\text{-}CSP}(P)$ instance $\Phi$ on variable set $V = \mathcal{N}_\eta^+$ (identifying variable $x_u$ with literal $+x_u$ if $u \in \mathcal{N}_\eta^+$ and literal $-x_{-u}$ if $u \in -\mathcal{N}_\eta^+$), whose constraint distribution is the discrete law of $(u_0, u_1, u_2, u_3) \in \mathcal{N}_\eta^4$ conditioned on $\mathcal{G}$ (and an unweighted multiset instance with the same guarantees follows immediately by sampling $O(|\mathcal{N}_\eta|/\varepsilon^2)$ i.i.d. constraints from $\Phi$ via Hoeffding's inequality and a union bound over all $2^{|\mathcal{N}_\eta^+|}$ assignments).

1. **SDP Completeness ($\mathrm{SDP}(\Phi) \ge 1 - \varepsilon$).** Embed $S^{d-1} \subset \mathbb{R}^d \times \{0\} \subset \mathbb{R}^{d+1}$ and set the SDP unit vector $v_0 := (0, \dots, 0, 1) \in S^d$ and $v_u := (u, 0) \in S^d$ for each $u \in \mathcal{N}_\eta^+$, so every literal $\ell_a v_{i_a}$ equals $(u_a, 0)$. For every constraint $C = (u_0, u_1, u_2, u_3)$ in the support of $\Phi$, event $\mathcal{G}$ holds, so $|E_{ab}| \le \frac{\varepsilon}{6}$ for all $0 \le a < b \le 3$. Define the explicit distribution $\mu_E$ on $\{-1, 1\}^4$ by
   $$\mu_E(x) := \frac{1}{16}\left(1 + \sum_{0 \le a < b \le 3} \frac{E_{ab}}{\varepsilon}\, x_a x_b\right).$$
   Since $\sum_{a<b} \frac{|E_{ab}|}{\varepsilon} \le 6 \cdot \frac{1}{6} = 1$, we have $\mu_E(x) \ge 0$ for all $x \in \{-1, 1\}^4$, $\sum_x \mu_E(x) = 1$, $\mathbb{E}_{\mu_E}[x_a] = 0$, and $\mathbb{E}_{\mu_E}[x_a x_b] = E_{ab}/\varepsilon$. Therefore the convex combination
   $$\mu_C := (1 - \varepsilon)\nu^* + \varepsilon \mu_E \in \mathcal{D}(\{-1, 1\}^4)$$
   is a valid local probability distribution matching **all** first and second moments of $(v_0, u_0, u_1, u_2, u_3)$:
   $$\mathbb{E}_{\mu_C}[x_a] = 0 = \langle v_0, u_a \rangle, \qquad \mathbb{E}_{\mu_C}[x_a x_b] = (1-\varepsilon)\rho_0 s_a s_b + \varepsilon \cdot \frac{E_{ab}}{\varepsilon} = \rho s_a s_b + E_{ab} = \langle u_a, u_b \rangle.$$
   Moreover, $\Pr_{x \sim \mu_C}[P(x) = 1] \ge (1-\varepsilon)\Pr_{\nu^*}[P(x) = 1] = 1 - \varepsilon$ on **every** constraint $C$ of $\Phi$. Thus $\mathrm{SDP}(\Phi) \ge 1 - \varepsilon$.

2. **Integral Soundness ($\mathrm{OPT}(\Phi) \le \rho(P) + \varepsilon$).** Let $\sigma : \mathcal{N}_\eta^+ \to \{-1, 1\}$ be any Boolean assignment, and extend $\sigma$ antipodally to $\mathcal{N}_\eta$ via $\sigma(-u) = -\sigma(u)$. Define the odd Borel-measurable function $F : \mathbb{R}^d \to \{-1, 1\}$ by $F(y) := \sigma(\mathrm{snap}(y / \|y\|_2))$ for $y \neq 0$ and $F(0) := 0$. Then $P(\sigma(u_0), \dots, \sigma(u_3)) = P(F(Y_0), \dots, F(Y_3))$ a.s. Conditioning on $\mathcal{G}$ (with $\Pr[\mathcal{G}] \ge 1 - \frac{\varepsilon}{4}$) and applying Corollary 2.2 yields
   $$\mathrm{val}_\Phi(\sigma) = \mathbb{E}\big[P(F(Y_0), \dots, F(Y_3)) \mid \mathcal{G}\big] \le \frac{\mathbb{E}[P(F(Y_0), \dots, F(Y_3))]}{\Pr[\mathcal{G}]} \le \frac{\rho(P)}{1 - \varepsilon/4} \le \rho(P) + \frac{\varepsilon}{3} < \rho(P) + \varepsilon$$
   (for $\varepsilon \le 1/4$, since $\frac{\rho(P)}{1-\varepsilon/4} - \rho(P) \le \frac{\varepsilon/4}{3/4} = \frac{\varepsilon}{3} < \varepsilon$). Hence $\mathrm{OPT}(\Phi) \le \rho(P) + \varepsilon$. $\blacksquare$

### 2.3 UG-Hard Approximation Resistance

**Theorem 2.4 (Uniform Rank-1 Fourth-Power UG-Hardness).** *Under the hypotheses of Theorem 2.3, assuming the Unique Games Conjecture, $\mathrm{Max\text{-}E4\text{-}CSP}(P)$ is approximation resistant: for every $\varepsilon > 0$, it is $\mathsf{NP}$-hard to distinguish instances with $\mathrm{OPT}(\Phi) \ge 1 - \varepsilon$ from instances with $\mathrm{OPT}(\Phi) \le \rho(P) + \varepsilon$.*

*Proof.* By Raghavendra (*STOC 2008*, Theorem 1.1), an unconditional $(1-\varepsilon, \rho(P)+\varepsilon)$ basic SDP integrality gap for every $\varepsilon > 0$ (Theorem 2.3) directly implies UG-hardness of distinguishing $\mathrm{OPT} \ge 1 - \varepsilon$ from $\mathrm{OPT} \le \rho(P) + \varepsilon$. Equivalently, we verify the direct 4-query folded dictatorship test with query distribution $\mu_\varepsilon := (1-\varepsilon)\nu^* + \varepsilon U_4$ on $\{-1, 1\}^4$:
- **Completeness:** Any dictator $f(z) = z_r$ ($r \in [L]$) accepts with probability $\Pr_{\mu_\varepsilon}[P(x) = 1] \ge 1 - \varepsilon$.
- **Soundness:** The test distribution $\mu_\varepsilon$ has full support on $\{-1, 1\}^4$ (minimum atom $\ge \varepsilon/16 > 0$), marginal $\mathbb{E}[x_i] = 0$, and pairwise covariances $\mathbb{E}[x_i x_j] = \rho s_i s_j$ with $\rho = (1-\varepsilon)\rho_0 \in (0, 1)$. For any odd (folded) function $f : \{-1, 1\}^L \to [-1, 1]$ with $\max_r \mathrm{Inf}_r^{\le D}(f) \le \tau$, applying standard smoothing plus Mossel's Invariance Principle (Mossel 2010, Theorem 3.19; Austrin–Håstad `1204.5662v2`, §10.1) replaces the correlated discrete queries $(z^{(0)}, \dots, z^{(3)}) \sim \mu_\varepsilon^{\otimes L}$ by jointly Gaussian vectors $(Y_0, \dots, Y_3) \sim \mathcal{N}_L(\Sigma(s, \rho))$ with additive error $o_{\tau, D}(1) \to 0$ as $\tau \to 0, D \to \infty$, while preserving oddness of the smoothed/clipped Gaussian function $F : \mathbb{R}^L \to [-1, 1]$. By Corollary 2.2, the Gaussian acceptance probability is $\le \rho(P)$, so every low-influence folded function has acceptance probability $\le \rho(P) + o_{\tau, D}(1)$. The standard UGC-to-CSP reduction (Khot–Kindler–Mossel–O'Donnell 2007; Austrin–Mossel 2009) completes the proof. $\blacksquare$

### 2.4 Seven New Approximation-Resistant 4-ary Predicates Beyond Håst (2005) & Austrin–Håstad (2012)

**Theorem 2 (Seven New UG-Hard 4-ary Predicates).** *The seven canonical $4$-ary Boolean predicates listed below all lie strictly outside Håst (2005)'s $79$ unconditionally $\mathsf{NP}$-hard predicates and strictly outside Austrin–Håstad (`arXiv:1204.5662v2`, §8.1 Theorem `thm:resist_general`), all seven satisfy Theorems 2.3 and 2.4 with $\rho_0 = \frac{1}{3}$ and explicit $5$-point rational distributions $\nu^*$ supported on $P^{-1}(1)$, and therefore all seven are strictly among Håst's $46$ open predicates, have unconditional $(1-\varepsilon, \rho(P)+\varepsilon)$ basic SDP / $\omega(1)$-round mixed-hierarchy integrality gaps, and are UG-hard approximation resistant.*

| Canonical Mask | $|P^{-1}(1)|$ | $\rho(P)$ | Sign vector $s$ | $16 c_2$ | $16 c_4$ | Exact $5$-point distribution $\nu^*$ on $P^{-1}(1)$ (indices $i \in \{0,\dots,15\}$) |
|---|---:|---:|---|---:|---:|---|
| `0x16ff` | $11$ | $11/16$ | $(+1,-1,-1,-1)$ | $0$ | $-3$ | $\frac{1}{3}\delta_7 + \frac{1}{6}(\delta_0 + \delta_9 + \delta_{10} + \delta_{12})$ |
| **`0x18ef`** ($P_*$) | $9$ | $9/16$ | $(+1,-1,+1,+1)$ | $0$ | $-1$ | $\frac{1}{3}\delta_{11} + \frac{1}{6}(\delta_0 + \delta_5 + \delta_6 + \delta_{12})$ |
| **`0x19eb`** | $9$ | $9/16$ | $(+1,-1,+1,+1)$ | $0$ | $-1$ | $\frac{1}{3}\delta_{11} + \frac{1}{6}(\delta_0 + \delta_5 + \delta_6 + \delta_{12})$ |
| **`0x1bd7`** | $10$ | $5/8$ | $(+1,+1,-1,-1)$ | $0$ | $-2$ | $\frac{1}{3}\delta_{12} + \frac{1}{6}(\delta_1 + \delta_2 + \delta_7 + \delta_{11})$ |
| **`0x1ee6`** | $9$ | $9/16$ | $(+1,+1,-1,-1)$ | $-2$ | $+1$ | $\frac{1}{3}\delta_{12} + \frac{1}{6}(\delta_1 + \delta_2 + \delta_7 + \delta_{11})$ |
| `0x1efb` | $11$ | $11/16$ | $(+1,-1,-1,-1)$ | $0$ | $-3$ | $\frac{1}{3}\delta_7 + \frac{1}{6}(\delta_0 + \delta_9 + \delta_{10} + \delta_{12})$ |
| `0x1ff6` | $11$ | $11/16$ | $(+1,+1,-1,-1)$ | $-2$ | $-1$ | $\frac{1}{3}\delta_{12} + \frac{1}{6}(\delta_1 + \delta_2 + \delta_7 + \delta_{11})$ |

*Verification & Placement Inside Håst's 46 Open Predicates.* Suite 4 of [`verify.py`](verify.py) verifies in exact `Fraction` arithmetic for every one of the $7$ predicates that: (i) every support point lies in $P^{-1}(1)$ and weights sum to $1$; (ii) $\mathbb{E}_{\nu^*}[x_i] = 0$ for all $i$ and $\mathbb{E}_{\nu^*}[x_i x_j] = \frac{1}{3} s_i s_j$ for all $i < j$; (iii) $c_2 \le 0$ and $c_2 + c_4 \le 0$ (note for `0x1ee6`, $16 c_2 = -2 \le 0$ and $16(c_2 + c_4) = -1 \le 0$); (iv) the scaled Gram matrix $3\Sigma(s, \frac{1}{3}) = 2I_4 + s s^T$ is strictly positive definite via exact $LDL^T$; and (v) none of the $7$ lies in Håst's $79$ unconditionally $\mathsf{NP}$-hard predicates. Because every algorithm in Håst (2005)'s $275$ unconditionally approximable predicates rounds the basic SDP relaxation (and unconditionally under UGC, no polynomial-time algorithm can beat $\rho(P)$), **none** of these $7$ can belong to Håst's $275$, so all $7$ lie strictly among Håst's $46$ open predicates — raising known approximation-resistant $4$-ary predicates from $79$ to **$86$**.

---

## 3. Separating Approximation Resistance from Strong Approximation Resistance & Refuting KTW `arXiv:1305.5500v2` (Proof of Theorem 1)

### 3.1 KTW Non-Vanishing Functionals and Exact Pólya / Simplex-SOS Positivity

**Lemma 3.1 (Duality Criterion for $P \notin \mathcal{F}_{\mathrm{sym}}$; Syed–Tulsiani 2016).** *For any collection of continuous test functions $h_t : \mathbb{R}^{(t+1)\times(t+1)} \to \mathbb{R}$ ($t = 1, \dots, 4$), define the continuous functional $F : \mathcal{C}(P) \to \mathbb{R}$ by*
$$F(\zeta) := \sum_{t=1}^4 \Phi_{h_t}(\zeta), \qquad \Phi_{h_t}(\zeta) := \sum_{\substack{S \subseteq [4] \\ |S|=t}} \widehat{P}(S)\; \mathbb{E}_{\pi : [t] \xrightarrow{\sim} S}\; \mathbb{E}_{s \in \{-1, 1\}^t}\!\left[\left(\prod_{u=1}^t s_u\right) h_t(\zeta_{S, \pi, s})\right].$$
*If $F(\zeta) \ge \delta > 0$ for every $\zeta \in \mathcal{C}(P)$, then $P \notin \mathcal{F}_{\mathrm{sym}}$ (no KTW vanishing measure exists on $\mathcal{C}(P)$).*

*Proof.* For any Borel probability measure $\Lambda$ on $\mathcal{C}(P)$, linearity and pushforward change of variables give $\int_{\mathcal{C}(P)} F(\zeta)\, d\Lambda(\zeta) = \sum_{t=1}^4 \int h_t(M)\, d\Lambda^{(t)}(M)$. If $\Lambda$ were a vanishing measure ($\Lambda^{(t)} \equiv 0$ for all $t$), the right-hand side would equal $0$, contradicting $\int F\, d\Lambda \ge \delta > 0$. $\blacksquare$

**Explicit Table of KTW Test Functionals Used.** Writing $M \in \mathbb{R}^{(t+1)\times(t+1)}$ with bias entries $M_{0,u}$ and correlation entries $M_{u,v}$ ($1 \le u < v \le t$), every polynomial test function $h_t(M)$ below yields an explicit polynomial $\Phi_{h_t}(\zeta)$ in $(b_0, \dots, b_3, r_{01}, \dots, r_{23})$ (multiplied by $16$ in integer arithmetic). Suite 2 of [`verify.py`](verify.py) **symbolically** computes $\mathbb{E}_{\pi, s}[(\prod s_u) h_t(M_{S, \pi, s})]$ in the exact multivariate polynomial ring $\mathbb{Q}[b_0, \dots, b_3, r_{01}, \dots, r_{23}]$ and asserts exact polynomial identity for all $25$ functionals:

- **$t = 1$ ($3$ functionals):** `t1_b1` ($M_{01}$), `t1_b3` ($M_{01}^3$), `t1_b5` ($M_{01}^5$).
- **$t = 2$ ($8$ functionals):** `t2_r1` ($M_{12}$), `t2_r3` ($M_{12}^3$), `t2_r5` ($M_{12}^5$), `t2_bb` ($M_{01}M_{02}$), `t2_b2r` ($(M_{01}^2+M_{02}^2)M_{12}$), `t2_b3b` ($M_{01}^3 M_{02} + M_{01} M_{02}^3$), `t2_bbr2` ($M_{01}M_{02}M_{12}^2$), `t2_b2b2r` ($M_{01}^2 M_{02}^2 M_{12}$).
- **$t = 3$ ($6$ functionals):** `t3_br` ($\sum_{\mathrm{cyc}} M_{01} M_{23}$), `t3_bbb` ($M_{01}M_{02}M_{03}$), `t3_brr_star` ($\sum_{\mathrm{cyc}} M_{01}M_{12}M_{13}$), `t3_b3r` ($\sum_{\mathrm{cyc}} M_{01}^3 M_{23}$), `t3_bb2r` ($\sum_{\mathrm{cyc}} M_{01}(M_{02}^2+M_{03}^2)M_{23}$), `t3_br3` ($\sum_{\mathrm{cyc}} M_{01} M_{23}^3$).
- **$t = 4$ ($8$ functionals):** `t4_match` ($\sum M_{12}M_{34}$), `t4_star` ($\sum M_{12}M_{13}M_{14}$), `t4_bbr` ($\sum M_{01}M_{02}M_{34}$), `t4_bbbb` ($M_{01}M_{02}M_{03}M_{04}$), `t4_b2_match` ($(\sum M_{0u}^2)\cdot\mathrm{match}$), `t4_r2_match` ($(\sum M_{uv}^2)\cdot\mathrm{match}$), `t4_match31` ($\sum (M_{12}^3 M_{34} + M_{12}M_{34}^3)$), `t4_tri_match` ($(\sum M_{12}M_{13}M_{23})\cdot\mathrm{match}$).

Let $n = |P^{-1}(1)|$. Every point $\zeta \in \mathcal{C}(P)$ is parameterized by simplex weights $p = (p_1, \dots, p_n) \in \Delta_n := \{p \in \mathbb{R}_{\ge 0}^n : \sum_{i=1}^n p_i = 1\}$ via $(b(p), r(p)) = \sum_{i=1}^n p_i (b(x^{(u_i)}), r(x^{(u_i)}))$. Any polynomial $F(\zeta)$ of degree $\le d$ lifts via multiplication by $(\sum_{i=1}^n p_i)^{d - \deg}$ to a homogeneous degree-$d$ polynomial $\widetilde{F}(p) = \sum_{|\alpha|=d} c_\alpha p^\alpha$ that agrees identically with $F(\zeta(p))$ on $\Delta_n$.

**Lemma 3.2 (Exact Pólya & Simplex-SOS Positivity Certificates).** *Let $\widetilde{F}(p) = \sum_{|\alpha|=d} c_\alpha p^\alpha$ be homogeneous of degree $d$ on $\Delta_n$, with multinomial coefficients $\binom{d}{\alpha} := \frac{d!}{\alpha_1! \cdots \alpha_n!} \le d!$.*
1. *(Pólya Certificate)* *If $c_\alpha \ge c_{\min} > 0$ for every multi-index $|\alpha| = d$, then for all $p \in \Delta_n$,*
   $$\widetilde{F}(p) \ge \frac{c_{\min}}{d!} \sum_{|\alpha|=d} \binom{d}{\alpha} p^\alpha = \frac{c_{\min}}{d!} \left(\sum_{i=1}^n p_i\right)^d = \frac{c_{\min}}{d!} > 0.$$
2. *(Degree-$3$ Simplex-SOS Certificate)* *If $d = 3$ and there exist symmetric positive semidefinite matrices $S_1, \dots, S_n \in \mathbb{R}^{n \times n}$ ($S_i \succeq 0$) and $\delta > 0$ such that*
   $$\widetilde{F}(p) - \sum_{i=1}^n p_i\, (p^T S_i p) = \sum_{|\alpha|=3} r_\alpha p^\alpha \qquad \text{with } r_\alpha \ge \delta \binom{3}{\alpha} \text{ for all } |\alpha|=3,$$
   *then $\widetilde{F}(p) \ge \delta (\sum_{i=1}^n p_i)^3 = \delta > 0$ for all $p \in \Delta_n$.*

*Proof.* Immediate from $p_i \ge 0$, $p^T S_i p \ge 0$, and the multinomial expansion $(\sum_{i=1}^n p_i)^d = \sum_{|\alpha|=d} \binom{d}{\alpha} p^\alpha = 1$ on $\Delta_n$. $\blacksquare$

### 3.2 Flagship Separation Witness $P_*$ (`0x18ef`) and Three Additional Witnesses

Consider the $S_3$-symmetric $4$-ary predicate $P_* : \{-1, 1\}^4 \to \{0, 1\}$ defined by
$$P_*(y_1, y_2, y_3, y_4) := \begin{cases} \mathbf{1}\big[(y_2, y_3, y_4) \neq (+1,+1,+1)\big] = \mathrm{NAND}_3(y_2, y_3, y_4) & \text{if } y_1 = +1 \quad (7\text{ inputs}), \\ \mathbf{1}\big[y_2 = y_3 = y_4\big] = \mathrm{EQ}_3(y_2, y_3, y_4) & \text{if } y_1 = -1 \quad (2\text{ inputs}). \end{cases}$$
Under the literal negation $(y_1, y_2, y_3, y_4) = (x_0, -x_1, x_2, x_3)$, $P_*$ coincides identically with canonical orbit representative **`0x18ef`** ($|P_*^{-1}(1)| = 9$, $\rho(P_*) = \frac{9}{16}$). Its exact Fourier expansion is
$$16 P_*(y) = 9 + 5 y_1 - (y_2+y_3+y_4) - y_1(y_2+y_3+y_4) + (y_2 y_3 + y_2 y_4 + y_3 y_4) - 3 y_1(y_2 y_3 + y_2 y_4 + y_3 y_4) - y_2 y_3 y_4 - y_1 y_2 y_3 y_4.$$

1. **Approximation Resistance (5-line proof):** The explicit $5$-point distribution on $P_*^{-1}(1)$,
   $$\nu^* = \frac{1}{3}\delta_{(-1,-1,-1,-1)} + \frac{1}{6}\delta_{(-1,1,1,1)} + \frac{1}{6}\delta_{(1,1,1,-1)} + \frac{1}{6}\delta_{(1,1,-1,1)} + \frac{1}{6}\delta_{(1,-1,1,1)},$$
   satisfies $\mathbb{E}_{\nu^*}[y_i] = 0$ and $\mathbb{E}_{\nu^*}[y_i y_j] = +\frac{1}{3}$ for all $1 \le i < j \le 4$. With $s = (+1, +1, +1, +1)$, $16 c_2 = -3 + 3 = 0$ and $16 c_4 = -1 < 0$. By Lemma 2.1, for every $d \ge 1$, every $\rho \in (0, 1)$, and every odd measurable $F : \mathbb{R}^d \to [-1, 1]$,
   $$\mathbb{E}_{(Y_1,\dots,Y_4) \sim \mathcal{N}_d(\Sigma(\mathbf{1}, \rho))}\big[P_*(F(Y_1), F(Y_2), F(Y_3), F(Y_4))\big] = \frac{9}{16} - \frac{1}{16}\mathbb{E}_G\big[g(G)^4\big] \le \frac{9}{16}.$$
   Hence by Theorem 2.3 and Theorem 2.4, $P_*$ has an unconditional $(1-\varepsilon, \frac{9}{16}+\varepsilon)$ basic SDP / $\omega(1)$-round mixed-hierarchy integrality gap and is UG-hard approximation resistant.

2. **Non-Existence of Any KTW Vanishing Measure ($P_* \notin \mathcal{F}_{\mathrm{sym}}$):** Take the $12$-integer degree-$3$ KTW functional $F_*(\zeta)$ with weights
   $$w_* = (+45,\; +69,\; -1,\; +5,\; -52,\; +2,\; +3,\; -3,\; +15,\; -8,\; +10,\; +10)$$
   on the $12$ degree-$\le 3$ KTW functionals (`t1_b1`, `t2_r1`, `t2_bb`, `t3_br`, `t4_match`, `t1_b3`, `t2_r3`, `t2_b2r`, `t3_bbb`, `t3_brr_star`, `t4_star`, `t4_bbr`) scaled by $16$. Notice each $\Phi_{h_t}$ is invariant under literal negations and coordinate permutations, so the identical $12$-integer weights apply verbatim to $P_*$ and `0x18ef`. Expanding $\widetilde{F}_*(p)$ homogeneously to degree $3$ on $\Delta_9$ yields $165$ cubic monomials whose exact integer coefficients satisfy **$\min_{|\alpha|=3} c_\alpha = +6$** (verified in Suite 3 of [`verify.py`](verify.py)). By Lemma 3.2(1) ($c_{\min} = 6 = 3!$),
   $$F_*(\zeta) \ge \frac{6}{6} = 1 > 0 \qquad \text{for every } \zeta \in \mathcal{C}(P_*).$$
   By Lemma 3.1, **$P_* \notin \mathcal{F}_{\mathrm{sym}}$**.

3. **Three Additional Independent Arity-$4$ Separation Witnesses (Suite 3 of [`verify.py`](verify.py)):**
   - **`0x1bd7`** ($|P|=10, \rho=\frac{5}{8}$; $16 c_2 = 0, 16 c_4 = -2$): explicit $15$-integer degree-$4$ Pólya certificate with $\min_{|\alpha|=4} c_\alpha = 40$ across all $715$ quartic monomials on $\Delta_{10}$, proving $F(\zeta) \ge \frac{40}{24} = \frac{5}{3} > 0$ on $\mathcal{C}(P)$.
   - **`0x1ee6`** ($|P|=9, \rho=\frac{9}{16}$; $16 c_2 = -2, 16 c_4 = +1$): explicit exact integer degree-$3$ Simplex-SOS certificate ($9$ symmetric $9 \times 9$ integer matrices verified PSD via exact rational $LDL^T$ Cholesky) with $\min_{|\alpha|=3} r_\alpha / \binom{3}{\alpha} = 2591 > 0$.
   - **`0x19eb`** ($|P|=9, \rho=\frac{9}{16}$; $16 c_2 = 0, 16 c_4 = -1$): explicit exact integer degree-$3$ Simplex-SOS certificate ($9$ exact $LDL^T$ PSD matrices) with $\min_{|\alpha|=3} r_\alpha / \binom{3}{\alpha} = \frac{124}{3} > 0$.

### 3.3 Proof of Theorem 1 and Diagnosis of the Error in `arXiv:1305.5500v2`

**Lemma 3.3 (Dummy-Variable Padding Preserves Both Properties).** *For any $k \ge 4$, let $P_*^{(k)} : \{-1, 1\}^k \to \{0, 1\}$ be defined by $P_*^{(k)}(y_1, \dots, y_k) := P_*(y_1, y_2, y_3, y_4)$ (ignoring coordinates $5, \dots, k$). Then:*
1. *$P_*^{(k)}$ has an unconditional $(1-\varepsilon, \frac{9}{16}+\varepsilon)$ basic SDP / $\omega(1)$-round mixed-hierarchy integrality gap and is UG-hard approximation resistant.*
2. *$P_*^{(k)} \notin \mathcal{F}_{\mathrm{sym}}$ (admits no KTW vanishing measure).*

*Proof.* (1) Take $\nu^{*(k)} := \nu^* \times U_{k-4}$ on $(P_*^{(k)})^{-1}(1)$ (or pad any $\mathrm{Max\text{-}E4\text{-}CSP}(P_*)$ instance with $k-4$ fresh dummy variables per constraint): the SDP completeness, integral soundness, and UG-hardness are identical because $P_*^{(k)}$ depends only on the first $4$ coordinates. (2) For every $S \subseteq [k]$, $\widehat{P_*^{(k)}}(S) = \widehat{P_*}(S)$ if $S \subseteq \{1, 2, 3, 4\}$ and $0$ otherwise. For any $\zeta \in \mathcal{C}(P_*^{(k)})$, its principal submatrix $\zeta_{\{0,1,2,3,4\}}$ lies in $\mathcal{C}(P_*)$, and the exact same $12$-integer test functions $h_1, \dots, h_4$ yield $\sum_{t=1}^4 \Phi_{h_t}(\zeta) = F_*(\zeta_{\{0,1,2,3,4\}}) \ge 1 > 0$ on all of $\mathcal{C}(P_*^{(k)})$, so no vanishing measure exists by Lemma 3.1. $\blacksquare$

**Theorem 1 (Separation of AR vs. SAR & Unconditional Refutation of `arXiv:1305.5500v2`).**
1. *(Unconditional Refutation of KTW `arXiv:1305.5500v2` / `ECCC TR13-146`, Theorem `sdp:thm`)*: *For $P_*$ (`0x18ef`) — and likewise for `0x1bd7`, `0x1ee6`, `0x19eb`, and $P_*^{(k)}$ for every $k \ge 4$ — **both** horns of Theorem `sdp:thm` (L1506–1526 of `characterization.tex`) are simultaneously false: no basic SDP rounding algorithm achieves $\ge \frac{9}{16} + \varepsilon$ on all $(1-\varepsilon)$-SDP-satisfiable instances (Theorem 2.3), yet no KTW vanishing measure exists on $\mathcal{C}(P_*)$ (§3.2). No complexity-theoretic conjecture is required.*
2. *(Strict Separation of Approximation Resistance from Strong Approximation Resistance for All $k \ge 4$; Optimal Arity)*: *For every $k \ge 4$, $P_*^{(k)}$ is **unconditionally weakly approximable** in polynomial time (by Khot–Tulsiani–Worah, STOC 2014 Theorem 1.1, since $P_*^{(k)} \notin \mathcal{F}_{\mathrm{sym}}$) — hence **not strongly approximation resistant** — yet is **basic-SDP approximation resistant** (unconditionally, Theorem 2.3) and **approximation resistant** under the Unique Games Conjecture (Theorem 2.4). Arity $k = 4$ is strictly minimal, as for $k \le 2$ every predicate is approximable (Goemans–Williamson 1995; Håstad 2008) and for $k = 3$ every predicate is either approximable (Zwick 1998) or contains a $3$-LIN coset, which is strongly approximation resistant (Håstad 2001).*

**Exact Mathematical Diagnosis of the Flaw in `arXiv:1305.5500v2` (`Lemma eval-zero:lm`, L2381–2420).** In `arXiv:1305.5500v2` (`characterization.tex`, §6, L2375–2420), the authors attempt to convert one-sided game non-positivity $\mathrm{val}(G_{p, q}) \to 0$ (as discretization parameters $p, q \to \infty$) into the two-sided vanishing condition $\Lambda^{(t)} \equiv 0$ by deleting diagonal cells of the $q$-cube partition $\mathcal{P}_q$ (whose total Gaussian probability is $c_q = O(q^{-d}) \to 0$) and writing `opay` in terms of an asymmetric payoff. However, deleting the diagonal cells shifts the payoff by an additive error $c_q > 0$, so $\lim_{p, q \to \infty} \mathrm{val}(G_{p,q}) = 0$ only yields $\mathrm{pay}(\Lambda, \psi_q) \le c_q$ (which approaches $0$ as $q \to \infty$), **not** $\mathrm{pay}(\Lambda, \psi_q) \le 0$ for fixed $q$ — and crucially, even if $\mathrm{pay}(\Lambda, \psi) \le 0$ for every odd $\psi$, this does **not** force $\mathrm{pay}(\Lambda, \psi) = 0$! Indeed, at $\Lambda = \delta_{\zeta^*}$ for $P_*$, $\mathrm{pay}(\delta_{\zeta^*}, \psi) = -\frac{1}{16}\mathbb{E}_G[g(G)^4] \le 0$ holds for **every** odd $\psi$, yet $\mathrm{pay}(\delta_{\zeta^*}, \psi) < 0$ strictly (e.g., $-\frac{1}{16}$ for $\psi(y) = \mathrm{sgn}(y_1)$), so $\delta_{\zeta^*}$ is **not** a vanishing measure ($\Lambda^{(4)} \not\equiv 0$).

---

## 4. Unconditionally Polynomial-Time Approximable 4-ary Predicates (Proof of Theorem 3)

We design a finite portfolio of elementary, strictly odd, basic-SDP rounding algorithms for $\mathrm{Max\text{-}E4\text{-}CSP}(P)$ whose expected advantages are certified globally positive on $\mathcal{C}(P)$ via exact integer degree-$4$ Pólya certificates.

### 4.1 Portfolio of Odd Basic-SDP Rounding Algorithms

Given a basic SDP solution $(v_0, v_1, \dots, v_n)$ in $\mathbb{R}^d$, write $b_i := \langle v_0, v_i \rangle \in [-1, 1]$, $v_i^\perp := v_i - b_i v_0$ (note $\|v_i^\perp\|_2^2 = 1 - b_i^2 \le 1$), $r_{ij} := \langle v_i, v_j \rangle$, and $c_{ij} := \langle v_i^\perp, v_j^\perp \rangle = r_{ij} - b_i b_j$. In every algorithm below, after sampling shared randomness $(g, Z)$ and forming a real vector $\tilde{Y}_i \in [-1, 1]$ that is **strictly odd** in $v_i$ (replacing $v_i \mapsto -v_i$ negates $\tilde{Y}_i$), each variable $i \in [n]$ is rounded **independently** conditioned on $(g, Z)$ to $X_i \in \{-1, 1\}$ with $\mathbb{E}[X_i \mid g, Z] = \tilde{Y}_i$. Since every constraint of $\mathrm{Max\text{-}E4\text{-}CSP}(P)$ acts on $4$ distinct variables, $\mathbb{E}[\prod_{i \in S} X_i] = \mathbb{E}_{g,Z}[\prod_{i \in S} \tilde{Y}_i]$ for every $S \subseteq [4]$.

Our portfolio comprises $39$ concrete algorithms grouped into four families:

1. **Asymptotic Level-1 Algorithms ($4$ algorithms; arbitrary sign $\sigma \in \{+1, -1\}$, parameter $\eta_1 \in (0, 1)$):**
   Set $\tilde{Y}_i = \sigma \eta_1 b_i$ (`L1b+`, `L1b-`) or $\tilde{Y}_i = \sigma \eta_1 b_i^3$ (`L1b3+`, `L1b3-`). Then $\mathrm{Adv} = \sigma \eta_1 \Phi(\zeta) + R_1$ with $|R_1| \le 2 \eta_1^2$ (using Parseval $\sum_{|S|\ge 2} |\widehat{P}(S)| < 2$), where $\Phi$ is `t1_b1` or `t1_b3`.

2. **Asymptotic Level-2 Algorithms ($5$ algorithms; nonnegative weight only, parameter $\eta_2 \in (0, 1)$):**
   Sample independent $Z \sim \mathrm{Unif}\{-1, +1\}$ and $g_1, g_2, g_3 \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0, I_d)$:
   - `L2r`: $\tilde{Y}_i = \mathrm{clip}_{[-1,1]}(\eta_2 \langle v_i, g_1 \rangle)$ $\implies$ odd levels vanish by $g_1 \stackrel{d}{=} -g_1$, $\mathrm{Adv} = \eta_2^2 L_2(r) + O(\eta_2^4)$.
   - `L2bb`: $\tilde{Y}_i = \eta_2 Z b_i$ $\implies$ odd levels vanish by $Z \stackrel{d}{=} -Z$, $\mathrm{Adv} = \eta_2^2 L_2(bb) + \eta_2^4 L_4(bbbb)$.
   - `L2c`: $\tilde{Y}_i = \mathrm{clip}_{[-1,1]}(\eta_2 \langle v_i^\perp, g_1 \rangle)$ $\implies$ $\mathrm{Adv} = \eta_2^2 L_2(c) + O(\eta_2^4)$.
   - `L2r3`: $\tilde{Y}_i = \mathrm{clip}_{[-1,1]}(\eta_2 \langle v_i, g_1 \rangle \langle v_i, g_2 \rangle \langle v_i, g_3 \rangle)$ $\implies$ odd levels vanish by $g_1 \stackrel{d}{=} -g_1$; clipping occurs with probability $\le 6 e^{-\eta_2^{-2/3}/2} = o(\eta_2^4)$; $\mathrm{Adv} = \eta_2^2 L_2(r^3) + O(\eta_2^4)$.
   - `L2bbr2`: $\tilde{Y}_i = \mathrm{clip}_{[-1,1]}(\eta_2 Z b_i \langle v_i, g_1 \rangle \langle v_i, g_2 \rangle)$ $\implies$ strictly odd in $v_i$ ($b_i$ flips while $\langle v_i, g_1\rangle\langle v_i, g_2\rangle$ is even); odd levels vanish by $Z \stackrel{d}{=} -Z$; clipping probability $\le 4 e^{-1/(2\eta_2)} = o(\eta_2^4)$; $\mathrm{Adv} = \eta_2^2 L_2(bbr^2) + O(\eta_2^4)$.

3. **Zero-Error Full-Bias Algorithms (`FullBias(a)`, $8$ algorithms):**
   For $a \in \{\pm 1, \pm \frac{3}{4}, \pm \frac{1}{2}, \pm \frac{1}{4}\}$, set $\tilde{Y}_i = a b_i \in [-1, 1]$ (no clipping, zero error!). Its exact advantage is
   $$\mathrm{Adv}_{\mathrm{FB}(a)}(\zeta) = a L_1(b) + a^2 L_2(bb) + a^3 L_3(bbb) + a^4 L_4(bbbb).$$

4. **Truncation-Safe Clipped Wick Gaussian Algorithms (`Wick_r(a, \gamma)` and `Wick_c(a, \gamma)`, $22$ algorithms):**
   For the $11$ rational pairs $(a, \gamma) \in \{(0,\frac{1}{12}), (\pm\frac{1}{10},\frac{1}{15}), (\pm\frac{1}{5},\frac{1}{15}), (\pm\frac{1}{3},\frac{1}{18}), (\pm\frac{1}{2},\frac{1}{24}), (\pm\frac{1}{20},\frac{1}{15})\}$ — every pair satisfying $T := \frac{1 - |a|}{\gamma} \ge 12$ — sample $g \sim \mathcal{N}(0, I_d)$ and set:
   - `Wick_r(a, \gamma)`: $Y_i := a b_i + \gamma \langle v_i, g \rangle$, $\tilde{Y}_i := \mathrm{clip}_{[-1, 1]}(Y_i)$. By Isserlis's (Wick's) theorem, the unclipped polynomial advantage is
     $$W^{(r)}_{a, \gamma}(\zeta) := a L_1(b) + a^2 L_2(bb) + \gamma^2 L_2(r) + a^3 L_3(bbb) + a \gamma^2 L_3(br) + a^4 L_4(bbbb) + a^2 \gamma^2 L_4(bbr) + \gamma^4 L_4(\mathrm{match}).$$
   - `Wick_c(a, \gamma)`: $Y_i := a b_i + \gamma \langle v_i^\perp, g \rangle$, $\tilde{Y}_i := \mathrm{clip}_{[-1, 1]}(Y_i)$. Replacing $r_{ij}$ by $c_{ij} = r_{ij} - b_i b_j$ yields the exact degree-$4$ polynomial (verified symbolically over $\mathbb{Q}$ in Suite 2 of [`verify.py`](verify.py)):
     $$W^{(c)}_{a, \gamma}(\zeta) := a L_1(b) + a^2 L_2(bb) + \gamma^2 L_2(c) + a^3 L_3(bbb) + a \gamma^2 (L_3(br) - 3 L_3(bbb)) + a^4 L_4(bbbb) + a^2 \gamma^2 (L_4(bbr) - 6 L_4(bbbb)) + \gamma^4 (L_4(\mathrm{match}) - L_4(bbr) + 3 L_4(bbbb)).$$

### 4.2 Exact Elementary Gaussian Truncation Bound and Portfolio Theorem

**Lemma 4.1 (Exact Clipped-Wick Truncation Bound).** *For every $(a, \gamma)$ with $|a| < 1$, $\gamma \in (0, 1]$, and $T := \frac{1 - |a|}{\gamma} \ge 12$, every $4$-ary Boolean predicate $P$, and every valid SDP moment matrix $\zeta$, both `Wick_r(a, \gamma)` and `Wick_c(a, \gamma)` satisfy*
$$16 \cdot \Big|\mathrm{Adv}(\tilde{Y}; \zeta) - W_{a, \gamma}(\zeta)\Big| < 28000 \cdot \left(\frac{3}{8}\right)^{36}.$$

*Proof.* Write $Y_i = a b_i + \gamma Z_i$ ($i \in \{0, 1, 2, 3\}$), where $Z_i = \sigma_i G_i$ with $G_i \sim \mathcal{N}(0, 1)$ and $\sigma_i \in [0, 1]$ ($\sigma_i = 1$ for `Wick_r`; $\sigma_i = \sqrt{1 - b_i^2} \le 1$ for `Wick_c`). Let $E := \{\exists i \in \{0,1,2,3\} : |Z_i| > T\}$.
1. For any $G \sim \mathcal{N}(0, 1)$ and $t > 0$, Markov's inequality on $e^{t G}$ gives $\Pr[G > t] \le e^{-t^2}\mathbb{E}[e^{t G}] = e^{-t^2/2}$, so $\Pr[|Z_i| > T] \le 2 e^{-T^2/2}$ (trivial if $\sigma_i = 0$, and $T/\sigma_i \ge T$ if $\sigma_i \in (0, 1]$). By a union bound over $i \in \{0, 1, 2, 3\}$, $\Pr[E] \le 8 e^{-T^2/2}$.
2. On $E^c$, $|Y_i| \le |a| + \gamma T = 1$, so $\tilde{Y}_i = Y_i$ for all $i$ and $\prod_{i \in S} \tilde{Y}_i - \prod_{i \in S} Y_i = 0$. On $E$, for any nonempty $S \subseteq \{0,1,2,3\}$, since $|\tilde{Y}_i| \le 1$ and $|Y_i| \le 1 + |Z_i|$, AM-GM gives
   $$\left|\prod_{i \in S} \tilde{Y}_i - \prod_{i \in S} Y_i\right| \le 1 + \prod_{i=0}^3 (1 + |Y_i|) \le 1 + \frac{1}{4}\sum_{i=0}^3 (2 + |Z_i|)^4.$$
3. By $(x+y)^2 \le 2x^2 + 2y^2$, Jensen on the average over $i$, $(2 + |Z_i|)^8 \le 2^7(2^8 + Z_i^8) \le 128(256 + G_i^8)$, and $\mathbb{E}[G_i^8] = 7\cdot 5\cdot 3\cdot 1 = 105$,
   $$\mathbb{E}\!\left[\left(1 + \frac{1}{4}\sum_{i=0}^3 (2 + |Z_i|)^4\right)^2\right] \le 2 + 2 \cdot 128 \cdot (256 + 105) = 92418 < 305^2 = 93025.$$
4. By Cauchy–Schwarz, for every nonempty $S \subseteq \{0, 1, 2, 3\}$,
   $$\left|\mathbb{E}\!\left[\prod_{i \in S} \tilde{Y}_i - \prod_{i \in S} Y_i\right]\right| \le 305 \sqrt{8 e^{-T^2/2}} < 863\, e^{-T^2/4} \qquad (305^2 \cdot 8 = 744200 < 863^2 = 744769).$$
5. By Cauchy–Schwarz and Parseval, $\sum_{S \neq \emptyset} |\widehat{P}(S)| \le \sqrt{15 \sum_{S \neq \emptyset} \widehat{P}(S)^2} = \sqrt{15 \rho(P)(1 - \rho(P))} \le \sqrt{15/4} < 2$. Hence
   $$16 \cdot \Big|\mathrm{Adv}(\tilde{Y}; \zeta) - W_{a, \gamma}(\zeta)\Big| < 16 \cdot 2 \cdot 863\, e^{-T^2/4} = 27616\, e^{-T^2/4} < 28000\, e^{-36},$$
   since $T \ge 12 \implies T^2/4 \ge 36$. Finally, from the first four terms of the Taylor series $e = \sum_{m=0}^\infty \frac{1}{m!} > 1 + 1 + \frac{1}{2} + \frac{1}{6} = \frac{8}{3}$, we have $e^{-36} < \left(\frac{3}{8}\right)^{36}$. $\blacksquare$

**Lemma 4.2 (Portfolio Composition & $(1-\varepsilon)$-SDP Robustness).** *Suppose for a $4$-ary predicate $P$ there exist nonnegative integers $w_1, \dots, w_{39} \ge 0$ and a constant $\delta_{\mathrm{raw}} > 0$ such that:*
1. *The degree-$4$ homogenization of $16 \sum_{k=1}^{39} w_k \Phi_k(\zeta)$ on $\Delta_n$ satisfies $\sum_{k=1}^{39} w_k (16 \Phi_k)(p) \ge \delta_{\mathrm{raw}} \binom{4}{\alpha}$ for every quartic monomial $|\alpha| = 4$ (hence $\ge \delta_{\mathrm{raw}}$ on all of $\mathcal{C}(P)$); and*
2. *$\delta_{\mathrm{raw}} > 2 \left(\sum_{k \in \mathrm{Wick}} w_k\right) \cdot 28000 \cdot \left(\frac{3}{8}\right)^{36}$.*

*Then $P$ is **unconditionally polynomial-time approximable** via the basic SDP relaxation (there exist constants $\varepsilon_0, \delta_0 > 0$ depending only on $P$ such that on every $(1-\varepsilon_0)$-SDP-satisfiable instance $\Phi$, choosing the best of the $39$ algorithms — or sampling from the scaled mixture — achieves expected satisfaction $\ge \rho(P) + \delta_0$).*

*Proof.* Set $\Delta_{\mathrm{net}} := \delta_{\mathrm{raw}} - \left(\sum_{k \in \mathrm{Wick}} w_k\right) 28000 (\frac{3}{8})^{36} > \frac{1}{2}\delta_{\mathrm{raw}} > 0$. Choose constants $\eta_1, \eta_2 \in (0, 1)$ small enough that the higher-order remainders of the $4$ asymptotic Level-1 algorithms (scaled by $\eta_1^{-1}$) and the $5$ asymptotic Level-2 algorithms (scaled by $\eta_2^{-2}$) sum to at most $\frac{1}{4}\Delta_{\mathrm{net}}$ uniformly over all SDP moment matrices. Define the finite probability distribution $\pi$ over the $39$ algorithms with unnormalized weights $w_k / \eta_1$ ($k \in \mathrm{L1}$), $w_k / \eta_2^2$ ($k \in \mathrm{L2}$), and $w_k$ ($k \in \mathrm{FB} \cup \mathrm{Wick}$), and normalizing constant $Z_\pi > 0$. Then for every accepting moment matrix $\zeta \in \mathcal{C}(P)$, the mixture achieves expected advantage $\mathbb{E}_{k \sim \pi}[\mathrm{Adv}(\mathcal{R}_k; \zeta)] \ge \frac{3\Delta_{\mathrm{net}}}{64 Z_\pi} > 0$.

Now let $\Phi$ be any $(1-\varepsilon)$-SDP-satisfiable instance. For each constraint $C$, write its local distribution as $\mu_C = (1-\varepsilon_C)\mu_C^{\mathrm{acc}} + \varepsilon_C \mu_C^{\mathrm{rej}}$ with $\mu_C^{\mathrm{acc}} \in \mathcal{D}(P^{-1}(1))$ and $\mathbb{E}_C[\varepsilon_C] \le \varepsilon$. For every constraint with $\varepsilon_C \le \sqrt{\varepsilon}$, $\|\zeta(\mu_C) - \zeta(\mu_C^{\mathrm{acc}})\|_\infty \le 2\sqrt{\varepsilon}$. Since each of the $39$ algorithms has expected polynomial advantage $O(1)$-Lipschitz in $\zeta \in [-1, 1]^{10}$ (with truncation error already absorbed by Lemma 4.1 uniformly on all valid SDP matrices) and bounded in $[-1, 1]$, Markov's inequality ($\Pr_C[\varepsilon_C > \sqrt{\varepsilon}] \le \sqrt{\varepsilon}$) shows the expected advantage over $C \sim w$ is at least $\frac{3\Delta_{\mathrm{net}}}{64 Z_\pi} - O_P(\sqrt{\varepsilon}) \ge \frac{\Delta_{\mathrm{net}}}{32 Z_\pi} =: \delta_0 > 0$ for $\varepsilon \le \varepsilon_0(P)$. Solving the basic SDP to additive accuracy $\varepsilon_0/2$ and running the mixture runs in polynomial time. $\blacksquare$

### 4.3 Proof of Theorem 3 (293/400 Approximable; 379/400 Classified)

**Theorem 3 (Unconditional Approximability Beyond Håst 2005).** *At least **$293$** of the $400$ non-constant $4$-ary Boolean predicates are unconditionally polynomial-time approximable via the basic SDP relaxation, strictly exceeding Håst (2005)'s $275$ by at least $18$ predicates from Håst's $46$ open predicates:*
1. ***$244$ basic degree-$1{+}2$ predicates*** *with exact integer Farkas certificates $(c_1, c_2)$ ($c_2 \ge 0$) satisfying $c_1 (16 P_1(x)) + c_2 (16 P_2(x)) \ge 1$ for all $x \in P^{-1}(1)$ (Håst 2005).*
2. ***$36$ additional zero-truncation-error predicates*** *($280 / 400$ total, already strictly exceeding Håst's $275$ with **zero** Gaussian truncation error!) certified via exact nonnegative integer degree-$4$ Pólya portfolios over $\{\mathrm{L1}, \mathrm{L2}, \mathrm{FullBias}\}$ alone.*
3. ***$13$ additional truncation-safe Wick predicates*** *($293 / 400$ total) certified via exact nonnegative integer degree-$4$ Pólya portfolios over $\{\mathrm{L1}, \mathrm{L2}, \mathrm{FullBias}, \mathrm{Wick}_r, \mathrm{Wick}_c\}$ with $T \ge 12$, where the exact integer safety ratio $\left\lfloor \frac{\delta_{\mathrm{raw}}}{(\sum w_{\mathrm{Wick}}) \cdot 28000 \cdot (3/8)^{36}} \right\rfloor$ is at least **$4{,}433{,}942\times$** across all $13$ predicates!*

*Together with the $79$ unconditionally $\mathsf{NP}$-hard predicates and the $7$ new UG-hard predicates of Theorem 2 (pairwise disjoint, verified in Suite 5 of [`verify.py`](verify.py)), **$379 / 400$** $4$-ary predicates are classified for standard approximation resistance, leaving at most **$21$** unclassified:*
`0x06bd, 0x06bf, 0x0779, 0x168b, 0x1699, 0x16af, 0x16bd, 0x16be, 0x16eb, 0x179b, 0x179e, 0x17bd, 0x17bf, 0x17ef, 0x19ee, 0x19f6, 0x1bec, 0x1bfd, 0x1ee9, 0x1ff3, 0x1fff`.

---

## 5. Strong Approximation Resistance Classification of 392/400 Predicates (Proof of Theorem 4)

**Theorem 4 (Strong Approximation Resistance at Arity 4).** *Among all $400$ non-constant $4$-ary Boolean predicates:*
1. ***All $79 / 79$ of Håst's unconditionally $\mathsf{NP}$-hard predicates are strongly approximation resistant ($P \in \mathcal{F}_{\mathrm{sym}}$) and admit explicit $1$-point rational KTW vanishing measures $\delta_\zeta$***:
   - *$69$ directly via uniform distributions on $3$-LIN/$4$-LIN cosets, zero-Fourier GLST subsets ($\widehat{P}(\{c,d\}) = 0$), or zero-Fourier fixed-bit $3$-LIN subsets ($\widehat{P}(\{d\}) = 0$);*
   - *$1$ (`0x6bbd`) via a balanced pairwise-independent distribution ($b = 0, r = 0$); and*
   - *$9$ strictly-negative GLST predicates (`0x169f, 0x19e7, 0x1be5, 0x1bef, 0x1ee3, 0x1eef, 0x1ef7, 0x3dde, 0x3ded`) via explicit $1$-point decoupled-coordinate path vanishing measures ($b = 0$, one coordinate $d$ completely decoupled, and two remaining correlations $\pm\frac{1}{2}$ canceling identically in $\Lambda^{(2)}$).*
2. ***At least $313 / 321$ of the remaining predicates satisfy $P \notin \mathcal{F}_{\mathrm{sym}}$ (and are therefore unconditionally weakly approximable by Khot–Tulsiani–Worah STOC 2014)***, *certified by exact zero-float KTW non-vanishing certificates (Suite 6 of [`verify.py`](verify.py)):*
   - *$244$ degree-$1{+}2$ linear Farkas certificates (already implying strong non-vanishing);*
   - *$65$ exact integer degree-$3$ Pólya certificates (including flagship separation witness `0x18ef`);*
   - *$1$ exact integer degree-$4$ Pólya certificate (`0x1bd7`);*
   - *$1$ exact integer degree-$5$ Pólya certificate (`0x1699`);*
   - *$2$ exact integer $LDL^T$ degree-$3$ Simplex-SOS certificates (`0x1ee6` with $\min r_\alpha/\binom{3}{\alpha} = 2591$, and `0x19eb` with $\min r_\alpha/\binom{3}{\alpha} = \frac{124}{3}$).*

*Thus **$392 / 400$** $4$-ary predicates are classified for strong approximation resistance, leaving only **$8$** predicates undecided for $\mathcal{F}_{\mathrm{sym}}$ (`0x16af, 0x16bd, 0x16eb, 0x16ff, 0x19f6, 0x1ee9, 0x1efb, 0x1ff6`).*

*Remark (Why the AR vs. SAR Separation Went Unnoticed at Arity 4).* Because **every single one** of the $79$ previously known approximation-resistant $4$-ary predicates admits a $1$-point KTW vanishing measure (Theorem 4(1)), the notions of approximation resistance and strong approximation resistance agreed on all $79$ previously known resistant $4$-ary predicates. The separation appears precisely when moving past Håst's $79$ to the uniform rank-$1$ fourth-power predicates of Theorem 2.

---

## 6. Mechanical Verification Summary

Running `.venv/bin/python -W error -u targets/hast-2005-4ary-approx-resistance/verify.py` executes all $8$ independent exact-arithmetic suites in pure Python stdlib (`ast`, `fractions`, `itertools`, `math`, `pathlib`, `sys`; `0` floats, `0` complex, `0` `ast.Div` `/`, `0` negative `pow()` exponents) and exits with code `0`:

- **Suite 0 (AST Self-Audit):** Verifies pure stdlib imports, zero floating-point/complex literals or calls, zero `ast.Div` operators, and zero negative exponents.
- **Suite 1 (400-Orbit Baseline & 79/79 1-Point KTW Vanishing):** Verifies Burnside count $402 - 2 = 400$, exact $79$ Håst/AH12 predicates with verified $\delta_\zeta^{(t)} \equiv 0$ ($t = 1,2,3,4$) on all $79/79$, and all $244$ degree-$1{+}2$ Farkas certificates.
- **Suite 2 (Symbolic KTW & Wick Identities):** Verifies all $25$ KTW test functionals and all $3$ orthogonal-projection Wick identities symbolically over $\mathbb{Q}[b_0,\dots,b_3,r_{01},\dots,r_{23}]$.
- **Suite 3 (Theorem 1):** Verifies $P_* \cong \texttt{0x18ef}$, its Fourier expansion, $\nu^*$, its $12$-integer degree-$3$ Pólya certificate ($\min c_\alpha = 6 \implies F_* \ge 1$), plus `0x1bd7` ($\min c_\alpha = 40$), `0x1ee6` ($LDL^T$ SOS3 $\min = 2591$), and `0x19eb` ($LDL^T$ SOS3 $\min = \frac{124}{3}$).
- **Suite 4 (Theorem 2):** Verifies exact $5$-point `Fraction` distributions, $c_2 \le 0$, $c_2 + c_4 \le 0$, and exact $LDL^T$ PD Gram matrices for all $7$ new UG-hard predicates, plus every integer constant in Lemma 4.1.
- **Suite 5 (Theorem 3):** Verifies all $36$ zero-error and $13$ $T \ge 12$ Wick degree-$4$ Pólya certificates (minimum safety ratio `4,433,942x`) and pairwise disjointness of `79 + 7 + 293 = 379`.
- **Suite 6 (Theorem 4):** Verifies all $67$ Pólya and $2$ $LDL^T$ SOS3 weak-approx certificates (`79 + 313 = 392`).
- **Suite 7 (Adversarial Negative Checks):** Verifies all $39$ positive-advantage rounding algorithms evaluate to $\le 0$ at $\zeta^*$ for every one of the $7$ UG-hard predicates, and verifies corrupted Pólya and non-PSD matrices are rejected.
