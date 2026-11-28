# Exponential Black-Box and Type-1 Oracle Separation of $\mathrm{LossyCode}$ and $\mathrm{Local}(\mathsf{APX}_1)$

## Scope and Primary Source

- **Primary source:** Oliver Korten, Jiatu Li, Igor C. Oliveira, and Hanlin Ren, *"Approximate Counting and the Provability of Combinatorial Principles"*, `arXiv:2611.33356v1` (`cs.CC`, `cs.LO`), Section 1 (`intro.tex` L155–158) and Section 4.2 (`TFNP-APX1.tex`, Definition 4.5 / `\label{def: IAG APX}`, L96–100).
- **Verbatim quoted statements:**
  - From Section 1 (`intro.tex` L155–158):
    > "These results leave open whether $\APX \vdash^?\rwPHP$ and whether the reverse reduction from $\LossyCode$ to $\Local(\APX)$ exists, making all three problems equivalent under polynomial-time reductions. A proof of $\rwPHP$ in $\APX$ would imply such a reduction by the aforementioned witnessing theorem."
  - From Section 4.2 (`TFNP-APX1.tex`, Definition 4.5, L96–100):
    > "**Definition 4.5 ($\Local$).** The search problem $\Local(\APX)$, associated with the Inspector-Adversary Game for $\APX$, is defined as follows: Given a query algorithm $Q=(M_1,M_2,\dots,M_k,M_{k+1})$, where $M_i$ is a circuit that takes the previous transcript as input and outputs the message in the $i$-th round, and in particular, $M_{k+1}$ is intended to output a witness of axiom violation for any $\APX$ axiom. The solution is a list of adversary's responses $p_1,\dots,p_k$ given which the inspector does not win after $k$ rounds.
    > Similarly, we can define the search problem $\Local(\mAPX)$ according to the Inspector-Adversary Game for $\mAPX$ (instead of $\APX$)."
- **Exact scope (honest scoping):**
  - In `arXiv:2611.33356v1`, the authors already established **relativized bounded-arithmetic unprovability** $\mathsf{APX}_1(f, g) \nvdash \mathrm{rwPHP}(f, g)$ (Theorem 1.5 / `thm:intro_retraction`) and its general Riis-style dichotomy (Theorem 1.9 / `thm:intro-riis`), while leaving open **unrelativized** $\mathsf{APX}_1 \vdash^? \mathrm{rwPHP}$ and whether the reverse polynomial-time reduction $\mathrm{LossyCode} \le_p \mathrm{Local}(\mathsf{APX}_1)$ exists.
  - Note that bounded-arithmetic unprovability $\mathsf{APX}_1(f, g) \nvdash \mathrm{rwPHP}(f, g)$ only rules out reductions whose correctness is provable inside $\mathsf{APX}_1(f, g)$; it does not by itself rule out arbitrary deterministic (even adaptive, non-uniform, or subexponential-time) black-box/oracle Turing reductions from $\mathrm{LossyCode}^O$ to $\mathrm{Local}(\mathsf{APX}_1)^O$, nor does it separate the two $\mathsf{TFNP}$ problems relative to a fixed Type-1 oracle $O$.
  - **What we prove unconditionally:**
    1. **Theorem 1 (Self-Contained Relativized Upper Reduction):** Relative to *every* oracle $O$, there is an explicit deterministic polynomial-time single-query mapping reduction $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$ (proved directly via empirical-average simulation and binomial-ranking compression of Local Consistency witnesses, without appealing to Yao's lemma or external witnessing theorems).
    2. **Theorem 2 (General Exponential Black-Box Separation for Infinite-Model Principles):** For *every* quantifier-free $\mathcal{L}$-formula $\phi(v_1, \dots, v_k)$ whose negation $\forall \bar v\, \neg\phi(\bar v)$ has an infinite model, no adaptive oracle Turing reduction or non-uniform oracle circuit within the explicit subexponential query/size threshold solves $\mathrm{Search}_\phi^{\widehat{\mathcal{L}}}$ using $\mathrm{Local}(\mathsf{APX}_1)^{\widehat{\mathcal{L}}}$.
    3. **Theorem 3 (Explicit Exponential Black-Box Lower Bound for $\mathrm{LossyCode}$ vs. $\mathrm{Local}(\mathsf{APX}_1)$):** Using the 3-symbol language $\mathcal{L} = \{f_0, f_1, h\}$ and invoking Theorem 6.3 (`thm:riis:main`) strictly as a black box, no adaptive oracle Turing reduction of time $S \le 2^{n/9}$ ($n \ge 566$) and no non-uniform oracle circuit of gate size $S \le 2^{n/11}$ ($n \ge 737$) solves $\mathrm{LossyCode}^{f_n, g_n}$ using $\mathrm{Local}(\mathsf{APX}_1)^{f_n, g_n}$.
    4. **Theorem 4 (Type-1 Oracle Separation):** There exists a fixed Type-1 oracle $O = (f, g)$ relative to which $\mathrm{LossyCode}^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ (indeed, no quasipolynomial-time adaptive Turing reduction exists), whereas $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$ holds relative to every oracle $O$. Consequently, any positive resolution of the unrelativized reverse reduction $\mathrm{LossyCode} \le_p \mathrm{Local}(\mathsf{APX}_1)$ (`intro.tex` L155–158) **must be non-relativizing**.
    5. **Corollary 5 (Separation of Multiplicative vs. Additive Local Approximate Counting):** Relative to the same fixed Type-1 oracle $O = (f, g)$, we also obtain $\mathrm{WeakPigeon}^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ and $\mathrm{Local}(\mathsf{APX}_1^*)^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$, whereas $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O \le_p^m \mathrm{WeakPigeon}^O \le_p^m \mathrm{Local}(\mathsf{APX}_1^*)^O$ (and directly $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{Local}(\mathsf{APX}_1^*)^O$) hold relative to every oracle $O$.
  - **Still open:** Unrelativized $\mathsf{APX}_1 \vdash^? \mathrm{rwPHP}$ and unrelativized (non-relativizing / white-box) $\mathrm{LossyCode} \le_p^? \mathrm{Local}(\mathsf{APX}_1)$ remain open.

---

## 1. Relativized Definitions and Computational Models

We follow Sections 2, 3, 4, and 6 of `arXiv:2611.33356v1` verbatim (`\|x\|` denotes the bit-length of a binary string $x$, $|\cdot|$ denotes absolute value or set cardinality, and $[N] := \{0, 1, \dots, N - 1\}$).

- **Oracle pair $O = (f, g)$:** For each $n \ge 1$, let $N = 2^n$, and let $O_n = (f_n, g_n)$ consist of total functions $f_n : \{0, 1\}^{n+1} \to \{0, 1\}^n$ and $g_n : \{0, 1\}^n \to \{0, 1\}^{n+1}$ (equivalently $f_n : [2N] \to [N]$ and $g_n : [N] \to [2N]$ via standard binary representation).
- **$\mathrm{LossyCode}^O$:** Given $O$-oracle Boolean circuits $C^O : \{0, 1\}^L \to \{0, 1\}^M$ and $D^O : \{0, 1\}^M \to \{0, 1\}^L$ with $M < L$, a valid solution is any string $x \in \{0, 1\}^L$ such that $D^O(C^O(x)) \ne x$. In particular, for any length $n \ge 1$, the canonical black-box instance $(1^n)$ specifies the trivial $1$-oracle-gate circuits $C(x) = f_n(x)$ and $D(y) = g_n(y)$ with $L = n+1, M = n$.
- **$\mathrm{WeakPigeon}^O$:** Given an $O$-oracle circuit $C^O : \{0, 1\}^L \to \{0, 1\}^{L-1}$, a valid solution is a pair of distinct strings $x_1 \ne x_2 \in \{0, 1\}^L$ with $C^O(x_1) = C^O(x_2)$.
- **$\mathrm{Local}(\mathsf{APX}_1)^O$** (relativization of Definition 4.5 as in Section 3.2, `APX.tex` L94–106): An instance is an $O$-oracle query algorithm $Q = (M_1, \dots, M_k, M_{k+1})$, where each $M_j$ ($j \in \{1, \dots, k\}$) is an $O$-oracle circuit (with no $\mathsf{P}$-oracle gates) mapping the previous transcript $\tau_j = (p_1, \dots, p_{j-1})$ to a pair $(C_j, \Delta_j)$ consisting of an $O$-oracle Boolean circuit $C_j$ (with no $\mathsf{P}$-gates) and a precision string $\Delta_j \in \{0, 1\}^*$, and $M_{k+1}$ is an $O$-oracle circuit mapping $(p_1, \dots, p_k)$ to a purported witness $\tau$ of axiom violation. (As standard in $\mathsf{PV}_1$, any malformed circuit encoding is parsed as the trivial $0$-input constant-$0$ circuit.) A transcript $(p_1, \dots, p_k)$ is a valid solution to $Q$ if $M_{k+1}^O(p_1, \dots, p_k)$ does not output a valid witness of violation of repeated-query agreement ($(C_u, \Delta_u) = (C_v, \Delta_v) \implies p_u = p_v$) or any of the four $\mathsf{P}$-oracle axioms of $\mathsf{APX}_1(O)$:
  1. **Basic Axiom:** Each $p_j \in [0, 1] \cap \mathbb{Q}$ has binary encoding length $\|p_j\| \le \|C_j\| + 2\|\Delta_j\|$.
  2. **Boundary Axiom:** If $C_j$ does not read its input bits (no input node has a directed path to the output gate of $C_j$) and $\|\Delta_j\| \ge 1$, then $p_j = \mathrm{Val}^O(C_j) \in \{0, 1\}$.
  3. **Precision Consistency:** For any $u, v \in \{1, \dots, k\}$ with $C_u = C_v$ and any strings with $\|\Delta_u\|, \|\Delta_v\|, \|B\| \ge 1$,
     $$|p_u - p_v| \;\le\; \frac{1}{\|\Delta_u\|} + \frac{1}{\|\Delta_v\|} + \frac{1}{\|B\|}.$$
  4. **Local Consistency:** For any $u, v, w \in \{1, \dots, k\}$ such that $C_v = \mathrm{Fix}_0(C_u)$ and $C_w = \mathrm{Fix}_1(C_u)$ (obtained by replacing the rightmost input node of $C_u$ with the constants $0$ and $1$, respectively, without altering gates or gate ordering), $\|\Delta_u\| = \|\Delta_v\| = \|\Delta_w\| \ge 1$, and $\|B\| \ge 1$,
     $$\left|p_u - \frac{p_v + p_w}{2}\right| \;\le\; \frac{2}{\|\Delta_u\|} + \frac{1}{\|B\|}.$$
- **$\mathrm{Local}(\mathsf{APX}_1^*)^O$** (Definition 4.5 for $\mathsf{APX}_1^*$, `APX.tex` L24–35): Defined identically, except Precision Consistency and Local Consistency are replaced by their multiplicative versions with slack $\beta' = 1 / \|B'\|$:
  - Precision Consistency ($\mathsf{APX}_1^*$): $(1 - \delta_1) p_2 \le (1 + \beta')(1 + \delta_2) p_1$ and $(1 - \delta_2) p_1 \le (1 + \beta')(1 + \delta_1) p_2$;
  - Local Consistency ($\mathsf{APX}_1^*$): $(1 - \delta) p_M \le (1 + \beta')(1 + \delta) p_u$ and $(1 - \delta) p_u \le (1 + \beta')(1 + \delta) p_M$, where $p_M := \frac{1}{2}(p_v + p_w)$.
- **Dyadic rounding:** For $q \in [0, 1]$ and integer $r \ge 0$, let $\mathrm{round}_r(q) \in \{a / 2^r : 0 \le a \le 2^r\}$ denote the nearest integer multiple of $2^{-r}$ to $q$ (breaking exact half-way ties toward $0$). Then:
  - $|q - \mathrm{round}_r(q)| \le \frac{1}{2} \cdot 2^{-r}$;
  - if $q \in \{0, 1\}$, then $\mathrm{round}_r(q) = q$;
  - for $r := \lceil \log_2 \max(1, \|\Delta\|) \rceil$, we have $|q - \mathrm{round}_r(q)| \le \frac{1}{2\|\Delta\|}$ whenever $\|\Delta\| \ge 1$, and the standard binary dyadic representation of $a / 2^r$ (fixed-point binary `0.b_1...b_r` or numerator-denominator pair $(a, 2^r)$) has bit-length at most $2(r + 1) \le 2\|\Delta\|$ for $\|\Delta\| \ge 2$ and at most $1 \le \|C\| + 2\|\Delta\|$ for $\|\Delta\| \le 1$ (since $r = 0 \implies p \in \{0, 1\}$ and every valid circuit has $\|C\| \ge 1$).
- **Two Adaptive Reduction Models (time/size parameter $S \ge 1$):**
  Let $A^{O, \mathrm{Local}(\mathsf{APX}_1)^O}(1^n)$ be a deterministic adaptive reduction making direct $O$-queries and oracle calls $Q^{(1)}, \dots, Q^{(r)}$ to $\mathrm{Local}(\mathsf{APX}_1)^O$, where $Q^{(\alpha)} = (M_1^{(\alpha)}, \dots, M_{k_\alpha}^{(\alpha)}, M_{k_\alpha + 1}^{(\alpha)})$. Let $T_{\mathrm{dir}}$ be the number of direct $O_n$-queries made by $A$, $T_M$ the total number of $O_n$-oracle gates across all $M_j^{(\alpha)}$ ($1 \le \alpha \le r$, $1 \le j \le k_\alpha$), and $K := \sum_{\alpha = 1}^r k_\alpha$ the total number of inspector rounds across all calls.
  - **Model 1 (Standard Adaptive Oracle Turing Machine of time $S$):** Writing each query $Q^{(\alpha)}$ onto a resettable oracle tape takes at least $\|Q^{(\alpha)}\|$ steps, so $T_{\mathrm{dir}} + T_M + K \le S$, and every generated $(C_j^{(\alpha)}, \Delta_j^{(\alpha)})$ satisfies $\|C_j^{(\alpha)}\| \le S$ and $\|\Delta_j^{(\alpha)}\| \le S$.
  - **Model 2 (Non-Uniform Oracle Circuit of gate size $S$, or Oracle TM without query-tape reset):** $A$ makes at most $S$ direct $O$-queries and at most $S$ calls to $\mathrm{Local}(\mathsf{APX}_1)^O$, each query $Q^{(\alpha)}$ having description length $\|Q^{(\alpha)}\| \le S$; hence $T_{\mathrm{dir}} \le S$, $T_M \le S^2$, $K \le S^2$, and still every $(C_j^{(\alpha)}, \Delta_j^{(\alpha)})$ has $\|C_j^{(\alpha)}\| \le S$ and $\|\Delta_j^{(\alpha)}\| \le S$.

---

## 2. Theorem 1: Self-Contained Relativized Upper Reduction $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$

**Theorem 1.** *Relative to every oracle $O$, there is a deterministic polynomial-time single-query mapping reduction $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$.*

*Proof.* Let $Q = (M_1, \dots, M_k, M_{k+1})$ be an instance of $\mathrm{Local}(\mathsf{APX}_1)^O$ of total description length $S \ge 2$ (padding $Q$ if $\|Q\| < 2$). Every circuit $C_j$ output by any $M_j$ has description length $\|C_j\| \le S$ (hence input length $\ell_j \le S$) and every precision string satisfies $\|\Delta_j\| \le S$. Set
$$H \;:=\; S + 2\lceil \log_2(S + 1) \rceil + 1, \qquad m \;:=\; S^2(H + 1), \qquad R_{\mathrm{save}} \;:=\; \frac{2m}{S^2} \;=\; 2(H + 1), \qquad L \;:=\; m S.$$
Notice $m = O(S^3)$ and $L = O(S^4)$ are polynomial in $S$. Interpret any string $\mathcal{D} \in \{0, 1\}^L$ as an ordered list $(z^{(1)}, \dots, z^{(m)})$ of $m$ strings in $\{0, 1\}^S$.

**Empirical simulation on $\mathcal{D}$:** Given $\mathcal{D} = (z^{(1)}, \dots, z^{(m)})$, define the transcript $(p_1(\mathcal{D}), \dots, p_k(\mathcal{D}))$ inductively for $j = 1, \dots, k$: compute $(C_j, \Delta_j) := M_j^O(p_1(\mathcal{D}), \dots, p_{j-1}(\mathcal{D}))$, let $\ell_j \le S$ be the input length of $C_j$, compute the empirical average
$$\hat{q}_j \;:=\; \frac{1}{m} \sum_{t = 1}^m C_j^O\!\bigl(z^{(t)}_{1 \dots \ell_j}\bigr) \;\in\; [0, 1] \cap \mathbb{Q},$$
and set $p_j(\mathcal{D}) := \mathrm{round}_{r_j}(\hat{q}_j)$ where $r_j := \lceil \log_2 \max(1, \|\Delta_j\|) \rceil$.

Call $\mathcal{D}$ *good* if $(p_1(\mathcal{D}), \dots, p_k(\mathcal{D}))$ is a valid solution to $\mathrm{Local}(\mathsf{APX}_1)^O(Q)$, and *bad* otherwise. We first check that a bad $\mathcal{D}$ must violate the **Local Consistency Axiom**:
- Repeated queries $(C_u, \Delta_u) = (C_v, \Delta_v)$ yield identical $\hat{q}_u = \hat{q}_v$ and $r_u = r_v$, hence $p_u = p_v$.
- The Basic Axiom holds by dyadic rounding.
- If $C_j$ does not read its input bits, then $C_j^O(z^{(t)}_{1\dots\ell_j}) = \mathrm{Val}^O(C_j) \in \{0, 1\}$ for every $t \in [m]$, so $\hat{q}_j = \mathrm{Val}^O(C_j) \in \{0, 1\}$ and $p_j = \mathrm{Val}^O(C_j)$; thus the Boundary Axiom always holds.
- If $C_u = C_v$ and $\|\Delta_u\|, \|\Delta_v\|, \|B\| \ge 1$, then $\hat{q}_u = \hat{q}_v =: \hat{q}$ gives
  $$|p_u - p_v| \;\le\; |p_u - \hat{q}| + |\hat{q} - p_v| \;\le\; \frac{1}{2\|\Delta_u\|} + \frac{1}{2\|\Delta_v\|} \;<\; \frac{1}{\|\Delta_u\|} + \frac{1}{\|\Delta_v\|} + \frac{1}{\|B\|};$$
  thus Precision Consistency always holds.

Therefore, whenever $\mathcal{D}$ is bad, $M_{k+1}^O(p_1(\mathcal{D}), \dots, p_k(\mathcal{D}))$ outputs a valid Local Consistency violation $(u, v, w, B)$ with $C_v = \mathrm{Fix}_0(C_u)$, $C_w = \mathrm{Fix}_1(C_u)$, $\|\Delta_u\| = \|\Delta_v\| = \|\Delta_w\| = \delta^{-1} \in [1, S]$, $\|B\| \ge 1$, and $|p_u - \frac{1}{2}(p_v + p_w)| > 2\delta + 1/\|B\| > 2\delta$. Necessarily $\ell_u \ge 1$ (if $\ell_u = 0$, $C_u = C_v = C_w$ implies $p_u = p_v = p_w$). By the triangle inequality and $|p_i - \hat{q}_i| \le \delta / 2$ for $i \in \{u, v, w\}$,
$$\left|\hat{q}_u - \frac{\hat{q}_v + \hat{q}_w}{2}\right| \;>\; 2\delta - \frac{\delta}{2} - \frac{\delta}{2} \;=\; \delta \;\ge\; \frac{1}{S}.$$

**Bias identity and cardinality bound:** For each $t \in [m]$, write $x^{(t)} := z^{(t)}_{1 \dots \ell_u - 1} \in \{0, 1\}^{\ell_u - 1}$ and $b^{(t)} := z^{(t)}_{\ell_u} \in \{0, 1\}$. Define the sensitive index set
$$S_0 \;:=\; \bigl\{\, t \in [m] \;:\; C_u^O(x^{(t)}, 0) \ne C_u^O(x^{(t)}, 1) \,\bigr\}, \qquad m_0 := |S_0|.$$
For every $t \in [m]$, direct inspection of all eight combinations of $(C_u^O(x^{(t)}, 0), C_u^O(x^{(t)}, 1), b^{(t)}) \in \{0, 1\}^3$ confirms
$$C_u^O(x^{(t)}, b^{(t)}) - \frac{C_u^O(x^{(t)}, 0) + C_u^O(x^{(t)}, 1)}{2} \;=\; \begin{cases} 0 & \text{if } t \notin S_0, \\ \mathbf{1}\bigl[b^{(t)} = C_u^O(x^{(t)}, 1)\bigr] - \frac{1}{2} & \text{if } t \in S_0. \end{cases}$$
Averaging over $t \in [m]$ gives
$$\hat{q}_u - \frac{\hat{q}_v + \hat{q}_w}{2} \;=\; \frac{1}{m} \sum_{t \in S_0} \Bigl(\mathbf{1}\bigl[b^{(t)} = C_u^O(x^{(t)}, 1)\bigr] - \frac{1}{2}\Bigr).$$
Set $\sigma := 0$ if $\hat{q}_u - \frac{1}{2}(\hat{q}_v + \hat{q}_w) > 0$, and $\sigma := 1$ otherwise. Let $e \in \{0, 1\}^{m_0}$ be the vector of bits $e_t := b^{(t)} \oplus C_u^O(x^{(t)}, 1) \oplus \sigma$ ordered by increasing $t \in S_0$. In both sign cases, the inequality $|\hat{q}_u - \frac{1}{2}(\hat{q}_v + \hat{q}_w)| > 1/S$ translates identically to
$$\|e\|_1 \;<\; \frac{m_0}{2} - \frac{m}{S}.$$
In particular, $\|e\|_1 \ge 0$ implies $m_0 > 2m / S = S \cdot R_{\mathrm{save}} \ge 2 R_{\mathrm{save}}$, so $m_0 - R_{\mathrm{save}} \ge 1$. Let $W := \lfloor m_0 / 2 - m / S \rfloor \ge 0$ and $\mathcal{B}(m_0, W) := \{e' \in \{0, 1\}^{m_0} : \|e'\|_1 \le W\}$. By Hoeffding's inequality for a uniform random string in $\{0, 1\}^{m_0}$ (using $m_0 \le m$ and $e > 2$),
$$\frac{|\mathcal{B}(m_0, W)|}{2^{m_0}} \;=\; \Pr_{e' \sim \{0, 1\}^{m_0}}\!\left[\|e'\|_1 \le \frac{m_0}{2} - \frac{m}{S}\right] \;\le\; \exp\!\left(-\frac{2(m/S)^2}{m_0}\right) \;\le\; \exp\!\left(-\frac{2m}{S^2}\right) \;<\; 2^{-R_{\mathrm{save}}}.$$
Hence $|\mathcal{B}(m_0, W)| < 2^{m_0 - R_{\mathrm{save}}}$, so the lexicographic rank $\mathrm{rank}(e) \in \{0, \dots, |\mathcal{B}(m_0, W)| - 1\}$ fits in exactly $m_0 - R_{\mathrm{save}}$ bits and can be computed (and inverted) in $\operatorname{poly}(m)$ time via Pascal's triangle $\binom{a}{b}$ ($0 \le a, b \le m$).

**Explicit $O$-oracle circuits $(E^O, D^O)$:** Construct $E^O : \{0, 1\}^L \to \{0, 1\}^{L-1}$ and $D^O : \{0, 1\}^{L-1} \to \{0, 1\}^L$ of size $\operatorname{poly}(S)$ (hardwiring $Q$ into $E^O$ and using a universal $O$-oracle circuit of size $\operatorname{poly}(S)$ in $D^O$ to evaluate any $O$-oracle circuit $C_u$ of length $\le S$):
- **Compressor $E^O(\mathcal{D})$:** Run the empirical simulation of $Q$ on $\mathcal{D}$ and evaluate $M_{k+1}^O$. If $\mathcal{D}$ is good, output $0^{L-1}$. If $\mathcal{D}$ is bad, extract $(u, v, w, B)$, compute $C_u, \ell_u, \sigma, S_0, m_0, e$, and output the concatenation of:
  1. a fixed-width $H$-bit header: $\|C_u\| \in \{0, \dots, S\}$ ($\lceil \log_2(S+1) \rceil$ bits), $C_u$ zero-padded to $S$ bits, $\ell_u \in [1, S]$ ($\lceil \log_2(S+1) \rceil$ bits), and $\sigma$ ($1$ bit);
  2. all $m(\ell_u - 1)$ prefix bits $(z^{(t)}_{1\dots\ell_u - 1})_{t=1}^m$;
  3. all $m(S - \ell_u)$ suffix bits $(z^{(t)}_{\ell_u + 1 \dots S})_{t=1}^m$;
  4. the $m - m_0$ bits $\{b^{(t)} : t \in [m] \setminus S_0\}$ in increasing order of $t$;
  5. the $(m_0 - R_{\mathrm{save}})$-bit binary representation of $\mathrm{rank}(e)$;
  6. trailing zeros to reach exact length $L - 1$.
  Total non-padding bits equal $H + m(\ell_u - 1) + m(S - \ell_u) + (m - m_0) + (m_0 - R_{\mathrm{save}}) = L + H - R_{\mathrm{save}} = L - H - 2 \le L - 1$, so strict compression holds.
- **Decompressor $D^O(y)$:** Parse the $H$-bit header $(\|C_u\|, C_u, \ell_u, \sigma)$ (outputting $0^L$ if $\ell_u \notin [1, S]$ or $\|C_u\| > S$). Read the next $m(\ell_u - 1)$ prefix bits $(x^{(t)})_{t=1}^m$ and $m(S - \ell_u)$ suffix bits. Using the prefixes $(x^{(t)})_{t=1}^m$ alone, evaluate $C_u^O(x^{(t)}, 0)$ and $C_u^O(x^{(t)}, 1)$ for all $t \in [m]$ to determine $S_0$ and $m_0 = |S_0|$ exactly. Output $0^L$ if $m_0 \le R_{\mathrm{save}}$ or $W := \lfloor m_0/2 - m/S \rfloor < 0$. Otherwise read the next $m - m_0$ bits as $\{b^{(t)} : t \in [m] \setminus S_0\}$ and the next $m_0 - R_{\mathrm{save}}$ bits as an integer $r$; if $r \ge |\mathcal{B}(m_0, W)|$, output $0^L$, else unrank $r$ to $e \in \mathcal{B}(m_0, W)$ via Pascal's triangle, recover $b^{(t)} := e_{\mathrm{pos}(t)} \oplus C_u^O(x^{(t)}, 1) \oplus \sigma$ for each $t \in S_0$, and output the reassembled $\mathcal{D} \in \{0, 1\}^L$.

By construction, every bad $\mathcal{D} \in \{0, 1\}^L$ satisfies $D^O(E^O(\mathcal{D})) = \mathcal{D}$. Hence any valid solution $\mathcal{D}^*$ to $\mathrm{LossyCode}^O(E^O, D^O)$ (satisfying $D^O(E^O(\mathcal{D}^*)) \ne \mathcal{D}^*$) must be good, and outputting $(p_1(\mathcal{D}^*), \dots, p_k(\mathcal{D}^*))$ solves $\mathrm{Local}(\mathsf{APX}_1)^O(Q)$ in polynomial time using a single call to $\mathrm{LossyCode}^O$. $\blacksquare$

---

## 3. Theorem 2: General Exponential Black-Box Lower Bound for Infinite-Model Principles

Let $\mathcal{L}$ be a finite first-order language of constant and function symbols with maximum arity $a \ge 0$, and let $\phi(v_1, \dots, v_k)$ be a quantifier-free $\mathcal{L}$-formula with equality such that $\forall v_1 \cdots \forall v_k\, \neg\phi(v_1, \dots, v_k)$ has an infinite $\mathcal{L}$-model $\mathcal{M}$. Let $q_\phi \ge 1$ be the number of function and constant symbol occurrences in $\phi(v_1, \dots, v_k)$.

For a family of total $\mathcal{L}$-structures $\widehat{\mathcal{L}} = \{\rho_m\}_{m \ge 1}$ (where $\rho_m$ has domain $[2^m]$, and oracle calls $\widehat f(2^m, \bar u)$ return $f^{\rho_m}(\bar u)$ for $\bar u \in [2^m]^{\operatorname{arity}(f)}$ and $0$ outside), let $\mathrm{Search}_\phi^{\widehat{\mathcal{L}}}$ denote the relativized search problem: given $1^n$ ($N = 2^n$), find $\bar x = (x_1, \dots, x_k) \in [N]^k$ such that $\rho_n \models \phi[\bar x]$.

**Theorem 2 (General Black-Box Separation).** *Fix $n \ge 1$, $N = 2^n$, and fix all slices $\rho_{n'}$ for $n' \ne n$. Let $A^{\widehat{\mathcal{L}}, \mathrm{Local}(\mathsf{APX}_1)^{\widehat{\mathcal{L}}}}(1^n)$ be any deterministic adaptive reduction with slice-$N$ direct/simulator query budget $B = T_{\mathrm{dir}} + T_M$, total $\mathrm{Local}(\mathsf{APX}_1)$ round count $K$, maximum queried circuit/precision size $S \ge 1$, and define*
$$m' := n B + K + 1, \qquad h' := \max(S, q_\phi), \qquad \epsilon := 2^{-\lceil \log_2(2S) \rceil} \in \left(\frac{1}{4S}, \frac{1}{2S}\right].$$
*If*
$$N \;\ge\; 10^5 (a + 1)^2 (m')^2 (h')^2 \epsilon^{-4} \bigl(\ln(2m')\bigr)^2,$$
*then there exists a total $\mathcal{L}$-structure $\rho_n$ on $[N]$ on which $A$ fails to solve $\mathrm{Search}_\phi^{\widehat{\mathcal{L}}}(1^n)$ (when every $\mathrm{Local}(\mathsf{APX}_1)^{\widehat{\mathcal{L}}}$ call is answered by a valid solution transcript).*

*Proof.* We construct an inspector $\mathcal{I}_A$ for the game $\mathcal{G}_\phi(N; m', h', \epsilon)$ of Definition 6.2 (`riis.tex` L27–34).

### 3.1 Canonical Decision-Tree Translation of Oracle Circuits
For any $\widehat{\mathcal{L}}$-oracle circuit $C$ of description length $\|C\| \le S$ and input length $\ell$:
- Let $V_{\mathrm{reach}}(C)$ be the set of gates of $C$ having a directed path to the output gate of $C$, ordered by the canonical topological order of $C$'s description.
- For each input string $z \in \{0, 1\}^\ell$, define the deterministic $(N, \phi)$-decision tree $T_{C, z}$ by evaluating the gates of $V_{\mathrm{reach}}(C)$ in canonical topological order on input $z$: Boolean gates and oracle gates at slices $s \ne N$ (using the fixed structures $\rho_{n'}$) are evaluated internally without queries, while each slice-$N$ oracle gate querying $\widehat f(N, \bar u)$ (with $\bar u \in [N]^{\operatorname{arity}(f)}$; out-of-range arguments evaluate to $0$ without querying) or $\widehat c(N)$ introduces a tree node querying $f(\bar u)$ (or $c$) with $N$-way branching over $[N]$. Each leaf is labeled by the resulting output bit of $C$.
- Let $\mathcal{T}_C$ be the $(N, \phi)$-RDT defined as the uniform distribution over $\{T_{C, z} : z \in \{0, 1\}^\ell\}$ (or the singleton $\{T_{C, \varepsilon}\}$ if $\ell = 0$).

This translation satisfies three exact properties:
1. **Height bound:** Every $T_{C, z}$ has height at most $\|C\| \le S \le h'$.
2. **Input-independence:** If $C$ does not read its input bits (no input node has a directed path to the output gate), then no gate in $V_{\mathrm{reach}}(C)$ depends on $z$, so $T_{C, z}$ is identical for all $z$ and $\mathcal{T}_C$ is a **singleton deterministic decision tree**.
3. **Exact mixture identity under $\mathrm{Fix}_b$:** If $\ell \ge 1$ and $C_v = \mathrm{Fix}_0(C_u)$, $C_w = \mathrm{Fix}_1(C_u)$, replacing the rightmost input node by the constant $0$ or $1$ leaves $V_{\mathrm{reach}}$ and its canonical topological order identical. Thus $T_{C_u, (z', 0)} = T_{C_v, z'}$ and $T_{C_u, (z', 1)} = T_{C_w, z'}$ identically as decision trees for every $z' \in \{0, 1\}^{\ell - 1}$, whence
   $$\mathcal{T}_{C_u} \;=\; \frac{1}{2}\mathcal{T}_{C_v} + \frac{1}{2}\mathcal{T}_{C_w}$$
   identically as probability distributions over decision trees.

### 3.2 Protocol of the Inspector $\mathcal{I}_A$
The inspector maintains a **global cache** $\mathsf{Cache}$ mapping each circuit description $C$ queried so far (across all calls to $\mathrm{Local}(\mathsf{APX}_1)^{\widehat{\mathcal{L}}}$) to an unrounded adversary response $q_C \in [0, 1]$.

1. **Simulating $A(1^n)$:** Run $A(1^n)$ step-by-step:
   - **Direct slice-$N$ query to $f(\bar u)$ (or $c$):** Submit $n$ singleton deterministic trees of height $1$, where the $b$-th tree ($0 \le b < n$) queries $f(\bar u)$ (or $c$) and labels each child $y \in [N]$ with the $b$-th binary bit of $y$. If any response lies outside $\{0, 1\}$, Deterministic Consistency already fails (pad remaining rounds with dummy height-$0$ trees); otherwise reassemble $y = \sum_{b=0}^{n-1} 2^b p_b \in [N]$ and return $y$ to $A$. Queries at slices $s \ne N$ are answered directly from the fixed structures $\rho_{n'}$ ($0$ rounds).
   - **Oracle call $Q = (M_1, \dots, M_k, M_{k+1})$ to $\mathrm{Local}(\mathsf{APX}_1)^{\widehat{\mathcal{L}}}$:** For $j = 1, \dots, k$:
     1. Evaluate $M_j(p_1, \dots, p_{j-1})$ gate-by-gate, answering each slice-$N$ oracle gate via $n$ height-$1$ singleton trees as above (and non-slice-$N$ oracle gates from the fixed structures), obtaining $(C_j, \Delta_j)$.
     2. If $C_j \notin \mathsf{Cache}$, submit the RDT $\mathcal{T}_{C_j}$ (height $\le S \le h'$) to the adversary, receive $q_{C_j} \in [0, 1]$, and set $\mathsf{Cache}[C_j] := q_{C_j}$.
     3. Set $r_j := \lceil \log_2 \max(1, \|\Delta_j\|) \rceil$ and $p_j := \mathrm{round}_{r_j}(\mathsf{Cache}[C_j])$.
     Return the completed transcript $(p_1, \dots, p_k)$ to $A$. (Note that $M_{k+1}$ need not be simulated because no valid witness of axiom violation can exist.)
2. **Forcing all terms of $\phi[\bar x^*]$ to be defined:** Once $A$ halts and outputs $\bar x^* = (x^*_1, \dots, x^*_k) \in [N]^k$, submit **one** singleton deterministic decision tree $T_{\phi, \bar x^*}$ of height at most $q_\phi \le h'$ that evaluates every subterm occurring in $\phi[\bar x^*]$ bottom-up (querying each constant and function symbol occurrence in $\phi[\bar x^*]$), with all leaves labeled $0$.

The total number of game rounds is at most $n B + K + 1 = m'$ (padding any unused rounds with trivial height-$0$ trees), and every RDT has height at most $\max(S, q_\phi) = h'$.

### 3.3 Winning Adversary Kills $A$
Because $\forall \bar v\, \neg\phi(\bar v)$ has an infinite model $\mathcal{M}$ and $N \ge 10^5(a+1)^2 (m')^2 (h')^2 \epsilon^{-4}(\ln(2m'))^2$, **Theorem 6.3 (`thm:riis:main`, `riis.tex` L36–45)** guarantees a winning adversary play against $\mathcal{I}_A$, ending with a partial $\mathcal{L}$-structure $\rho$ on $[N]$ satisfying Definition 6.2(1)–(3). Let $\rho_n \supseteq \rho$ be *any* total $\mathcal{L}$-structure on $[N]$ extending $\rho$, and let $\widehat{\mathcal{L}}$ be the resulting family of structures.

1. **Exact replay of $A$ and all $M_j$:** By Deterministic Consistency (Definition 6.2(2)), every singleton tree submitted in Step 1 traces a path determined by $\rho$ whose leaf bit equals the adversary's response. Since $\rho_n \supseteq \rho$, every slice-$N$ query made by $A$ and by every $M_j$ evaluates identically under $\rho_n$, so executing $A^{\widehat{\mathcal{L}}, \mathrm{Local}(\mathsf{APX}_1)^{\widehat{\mathcal{L}}}}(1^n)$ with the simulated transcripts $(p_1, \dots, p_k)$ generates the exact same queries and outputs the same $\bar x^*$.
2. **Validity of every returned $\mathrm{Local}(\mathsf{APX}_1)^{\widehat{\mathcal{L}}}$ transcript:** Let $\{(C_j, \Delta_j, p_j)\}_{j=1}^k$ be the transcript returned for any call $Q$:
   - *Repeated queries and Basic Axiom:* Identical $(C_u, \Delta_u) = (C_v, \Delta_v)$ hit the same cached $q_{C_u} = q_{C_v}$ with the same $r_u = r_v$, giving $p_u = p_v$. By dyadic rounding, $p_j \in [0, 1] \cap \mathbb{Q}$ with $\|p_j\| \le \|C_j\| + 2\|\Delta_j\|$.
   - *Boundary Axiom:* If $C_j$ does not read its input bits and $\|\Delta_j\| \ge 1$, then $\mathcal{T}_{C_j} = \{T_{C_j}\}$ is a singleton deterministic tree. By Deterministic Consistency, $\rho$ determines a path in $T_{C_j}$ ending at a leaf with bit $q_{C_j} \in \{0, 1\}$. Since $\rho_n \supseteq \rho$, $\mathrm{Val}^{\widehat{\mathcal{L}}}(C_j) = q_{C_j} \in \{0, 1\}$, and rounding preserves $\{0, 1\}$, giving $p_j = q_{C_j} = \mathrm{Val}^{\widehat{\mathcal{L}}}(C_j)$.
   - *Precision Consistency:* If $C_u = C_v$ and $\|\Delta_u\|, \|\Delta_v\|, \|B\| \ge 1$, global caching gives $q_{C_u} = q_{C_v} =: q$, so
     $$|p_u - p_v| \;\le\; |p_u - q| + |q - p_v| \;\le\; \frac{1}{2\|\Delta_u\|} + \frac{1}{2\|\Delta_v\|} \;<\; \frac{1}{\|\Delta_u\|} + \frac{1}{\|\Delta_v\|} + \frac{1}{\|B\|}.$$
   - *Local Consistency:* If $C_v = \mathrm{Fix}_0(C_u)$, $C_w = \mathrm{Fix}_1(C_u)$, $\|\Delta_u\| = \|\Delta_v\| = \|\Delta_w\| = \delta^{-1} \in [1, S]$, and $\|B\| \ge 1$:
     - If $C_u$ has $0$ input bits, then $C_u = C_v = C_w$ implies $p_u = p_v = p_w$ and $|p_u - \frac{1}{2}(p_v + p_w)| = 0 < 2\delta + 1/\|B\|$.
     - If $C_u$ has $\ge 1$ input bits, then $\mathcal{T}_{C_u} = \frac{1}{2}\mathcal{T}_{C_v} + \frac{1}{2}\mathcal{T}_{C_w}$. Since $\mathcal{T}_{C_u}, \mathcal{T}_{C_v}, \mathcal{T}_{C_w}$ were each submitted in some game rounds $i_1, i_2, i_3 \in [m']$ (when first cached), Mixture Consistency (Definition 6.2(3)) gives $|q_{C_u} - \frac{1}{2}(q_{C_v} + q_{C_w})| \le \epsilon \le \frac{1}{2S} \le \frac{\delta}{2}$. Combining with $|p_i - q_{C_i}| \le \frac{\delta}{2}$ for $i \in \{u, v, w\}$ yields
       $$\left|p_u - \frac{p_v + p_w}{2}\right| \;\le\; \frac{\delta}{2} + \epsilon + \frac{1}{2}\left(\frac{\delta}{2} + \frac{\delta}{2}\right) \;\le\; \frac{3\delta}{2} \;<\; 2\delta + \frac{1}{\|B\|}.$$
   Hence no valid witness of axiom violation exists, so $(p_1, \dots, p_k)$ is a valid solution to $\mathrm{Local}(\mathsf{APX}_1)^{\widehat{\mathcal{L}}}(Q)$.
3. **Failure on $\mathrm{Search}_\phi^{\widehat{\mathcal{L}}}(1^n)$:** By Deterministic Consistency applied to the singleton tree $T_{\phi, \bar x^*}$ of Step 2, $\rho$ determines a complete root-to-leaf path in $T_{\phi, \bar x^*}$, so every subterm occurring in $\phi[\bar x^*]$ has a well-defined value in $\rho$. Because $\rho$ is not $\phi$-witnessing (Definition 6.2(1)), $\rho \not\models \phi[\bar x^*]$. Since $\rho_n \supseteq \rho$ agrees with $\rho$ on every term occurring in $\phi[\bar x^*]$, we have $\rho_n \not\models \phi[\bar x^*]$. Thus $A$ fails on $\rho_n$. $\blacksquare$

---

## 4. Theorem 3: Exponential Black-Box Lower Bound for $\mathrm{LossyCode}$ vs. $\mathrm{Local}(\mathsf{APX}_1)$

To apply Theorem 6.3 strictly as a black box (without inspecting its internal partial-injection construction), we adopt the $3$-symbol language $\mathcal{L}_{\mathrm{rw}} := \{f_0, f_1, h\}$ of Section 5.1 (`wphp-dwphp.tex` L22–39), with maximum arity $a = 1$, and quantifier-free formula
$$\phi_{\mathrm{rw}}(x) \;\equiv\; \bigl(h(f_0(x)) \ne x\bigr) \;\lor\; \bigl(h(f_1(x)) \ne x\bigr) \;\lor\; \bigl(f_0(x) = f_1(x)\bigr).$$
The infinite $\mathcal{L}_{\mathrm{rw}}$-structure $\mathcal{M}$ on $\mathbb{N}$ defined by $f_0^{\mathcal{M}}(x) = 2x$, $f_1^{\mathcal{M}}(x) = 2x + 1$, and $h^{\mathcal{M}}(y) = \lfloor y / 2 \rfloor$ satisfies $\mathcal{M} \models \forall x\, \neg\phi_{\mathrm{rw}}(x)$.

Given any total $\mathcal{L}_{\mathrm{rw}}$-structure $\rho'$ on $[N]$ ($N = 2^n$), define total functions $f_{\rho'} : [2N] \to [N]$ and $g_{\rho'} : [N] \to [2N]$ by
$$f_{\rho'}(z) \;:=\; \begin{cases} f_0^{\rho'}(z) & \text{if } z < N, \\ f_1^{\rho'}(z - N) & \text{if } N \le z < 2N, \end{cases}
\qquad
g_{\rho'}(y) \;:=\; \begin{cases} h^{\rho'}(y) & \text{if } f_0^{\rho'}(h^{\rho'}(y)) = y, \\ N + h^{\rho'}(y) & \text{if } f_0^{\rho'}(h^{\rho'}(y)) \ne y. \end{cases}$$

**Lemma 1 (Exact Retraction Soundness).** *Let $\rho$ be a partial $\mathcal{L}_{\mathrm{rw}}$-structure on $[N]$ that is not $\phi_{\mathrm{rw}}$-witnessing. Let $x^* \in [2N]$ and set $u^* := x^* \bmod N \in [N]$. If $\rho$ defines all four values $f_0^\rho(u^*)$, $f_1^\rho(u^*)$, $h^\rho(f_0^\rho(u^*))$, and $h^\rho(f_1^\rho(u^*))$, then for every total extension $\rho' \supseteq \rho$,*
$$g_{\rho'}\bigl(f_{\rho'}(x^*)\bigr) \;=\; x^*.$$

*Proof.* The four defined values ensure that every term occurring in $\phi_{\mathrm{rw}}[u^*]$ has a well-defined value in $\rho$. Because $\rho$ is not $\phi_{\mathrm{rw}}$-witnessing, $\rho \not\models \phi_{\mathrm{rw}}[u^*]$, which yields $h^\rho(f_0^\rho(u^*)) = u^*$, $h^\rho(f_1^\rho(u^*)) = u^*$, and $f_0^\rho(u^*) \ne f_1^\rho(u^*)$. Let $\rho' \supseteq \rho$ be any total extension:
- **Case 1 ($x^* < N$, so $u^* = x^*$):** $y^* := f_{\rho'}(x^*) = f_0^\rho(u^*)$, $h^{\rho'}(y^*) = h^\rho(f_0^\rho(u^*)) = u^*$, and $f_0^{\rho'}(h^{\rho'}(y^*)) = f_0^\rho(u^*) = y^*$; hence $g_{\rho'}(y^*) = h^{\rho'}(y^*) = u^* = x^*$.
- **Case 2 ($N \le x^* < 2N$, so $u^* = x^* - N$):** $y^* := f_{\rho'}(x^*) = f_1^\rho(u^*)$, $h^{\rho'}(y^*) = h^\rho(f_1^\rho(u^*)) = u^*$, and $f_0^{\rho'}(h^{\rho'}(y^*)) = f_0^\rho(u^*) \ne f_1^\rho(u^*) = y^*$; hence $g_{\rho'}(y^*) = N + h^{\rho'}(y^*) = N + u^* = x^*$. $\blacksquare$

**Theorem 3 (Exponential Black-Box Lower Bound for $\mathrm{LossyCode}$ vs. $\mathrm{Local}(\mathsf{APX}_1)$).** *Fix all oracle levels $O_{n'}$ for $n' \ne n$.*
1. *(Model 1 — Adaptive Oracle Turing Machine):* *For every integer $n \ge 566$ and every $1 \le S \le 2^{n/9}$, no adaptive oracle Turing reduction of time $S$ solves $\mathrm{LossyCode}^{O_n}(1^n)$ using $\mathrm{Local}(\mathsf{APX}_1)^O$.*
2. *(Model 2 — Non-Uniform Oracle Circuit / Non-Resetting Query Tape):* *For every integer $n \ge 737$ and every $1 \le S \le 2^{n/11}$, no non-uniform oracle circuit of gate size $S$ solves $\mathrm{LossyCode}^{O_n}(1^n)$ using $\mathrm{Local}(\mathsf{APX}_1)^O$.*

*Proof.* We adapt the inspector $\mathcal{I}_A$ of Theorem 2 to the $(f_n, g_n)$-interface via $(f_{\rho'}, g_{\rho'})$:
- **Simulating a direct or $M_j$-internal $f_n(z)$-query:** $n$ singleton trees of height $1$ querying the $n$ bits of $f_\iota(z \bmod N)$ ($\iota = \lfloor z / N \rfloor \in \{0, 1\}$).
- **Simulating a direct or $M_j$-internal $g_n(y)$-query:** $n$ singleton trees of height $1$ querying the $n$ bits of $w := h(y)$, plus $1$ singleton tree of height $2$ querying $w := h(y)$ and then $z := f_0(w)$ with leaf bit $\mathbf{1}[z \ne y]$ (the top bit of $g_n(y)$). Total: $n + 1$ rounds, height $\le 2$.
- **Canonical tree translation of $C_j$:** Evaluating each $f_n$-gate in $V_{\mathrm{reach}}(C_j)$ uses $1$ tree query and each $g_n$-gate uses $2$ tree queries ($h(y)$ then $f_0(h(y))$), so $\mathrm{height}(T_{C_j, z}) \le 2\|C_j\| \le 2S$. All three properties of Section 3.1 (height bound, input-independence, exact mixture identity under $\mathrm{Fix}_b$) carry over identically.
- **Step 2 (final $\phi_{\mathrm{rw}}$-verification):** Given $A$'s output $x^* \in [2N]$, set $u^* := x^* \bmod N$ and submit **one** singleton deterministic tree $T_{\phi_{\mathrm{rw}}, u^*}$ of height $4$ querying $y_0 := f_0(u^*)$, $h(y_0)$, $y_1 := f_1(u^*)$, and $h(y_1)$ (all leaves labeled $0$).

By the exact proof of Theorem 2 combined with Lemma 1, any winning adversary play in $\mathcal{G}_{\phi_{\mathrm{rw}}}(N; m', h', \epsilon)$ produces a partial structure $\rho$ whose total extension $\rho'$ yields $O_n = (f_{\rho'}, g_{\rho'})$ on which every $\mathrm{Local}(\mathsf{APX}_1)^O$ call receives a valid transcript and $g_{\rho'}(f_{\rho'}(x^*)) = x^*$. It remains only to verify `eq:riis:main-bound` of Theorem 6.3 (`a = 1`, `h' = \max(2S, 4) \le 4S`, `\epsilon := 2^{-\lceil \log_2(2S) \rceil}` so `\epsilon^{-1} \le 4S`):

1. **Model 1 ($T_{\mathrm{dir}} + T_M + K \le S$, $S \le 2^{n/9}$, $n \ge 566$):**
   The round count satisfies $m' \le (n + 1)(T_{\mathrm{dir}} + T_M) + K + 1 \le (n + 1)S + 1 \le (n + 2)S$. For all $n \ge 566$, we claim $2(n + 2) \le 2^{n/9}$: at $n = 566$, $2 \cdot 568 = 1136 < 2^{62} = 2^{\lfloor 566/9 \rfloor} \le 2^{566/9}$, and incrementing $n$ multiplies the LHS by $\frac{n+3}{n+2} \le \frac{569}{568}$ while multiplying the RHS by $2^{1/9}$, with $2 \cdot 568^9 > 569^9$. Hence
   $$\ln(2m') \;<\; \log_2(2m') \;\le\; \log_2\bigl(2(n+2)\bigr) + \frac{n}{9} \;\le\; \frac{2n}{9}.$$
   Therefore the RHS of `eq:riis:main-bound` is bounded above by
   $$10^5 \cdot 4 \cdot (n+2)^2 S^2 \cdot 16 S^2 \cdot 256 S^4 \cdot \left(\frac{2n}{9}\right)^2 \;=\; \frac{6553600000}{81} \cdot n^2(n+2)^2 \cdot S^8 \;\le\; \frac{6553600000}{81} \cdot n^2(n+2)^2 \cdot 2^{8n/9}.$$
   Thus $2^n \ge \mathrm{RHS}$ holds whenever $F_1(n) := \frac{2^{n/9}}{n^2(n+2)^2} \ge \frac{6553600000}{81}$. At $n = 566$, exact integer arithmetic confirms $81^9 \cdot 2^{566} \ge 6553600000^9 \cdot 566^{18} \cdot 568^{18}$. Moreover, for all $n \ge 566$,
   $$\left(\frac{F_1(n+1)}{F_1(n)}\right)^9 \;=\; 2 \cdot \left(\frac{n}{n+1}\right)^{18} \left(\frac{n+2}{n+3}\right)^{18} \;>\; 2 \cdot \left(\frac{566}{567}\right)^{36} \;>\; 1$$
   (since $2 \cdot 566^{36} > 567^{36}$). Thus $F_1(n)$ is strictly increasing for all $n \ge 566$, establishing `eq:riis:main-bound` for all $n \ge 566$.

2. **Model 2 ($T_{\mathrm{dir}} \le S$, $T_M \le S^2$, $K \le S^2$, $S \le 2^{n/11}$, $n \ge 737$):**
   Here $m' \le (n+1)(S + S^2) + S^2 + 1 \le (2n + 4)S^2$ (equality possible at $S = 1$). For all $n \ge 737$, $2(2n+4) \le 2^{n/11}$ holds (base $2 \cdot 1478 = 2956 < 2^{67} = 2^{737/11}$ and step $2 \cdot 1478^{11} > 1480^{11}$), so $\ln(2m') < \log_2(2(2n+4)) + \frac{2n}{11} \le \frac{3n}{11}$. Hence
   $$\mathrm{RHS} \;\le\; 10^5 \cdot 4 \cdot (2n+4)^2 S^4 \cdot 16 S^2 \cdot 256 S^4 \cdot \left(\frac{3n}{11}\right)^2 \;=\; \frac{14745600000}{121} \cdot n^2(2n+4)^2 \cdot S^{10} \;\le\; \frac{14745600000}{121} \cdot n^2(2n+4)^2 \cdot 2^{10n/11}.$$
   Setting $F_2(n) := \frac{2^{n/11}}{n^2(2n+4)^2}$, exact integer arithmetic confirms the base case $121^{11} \cdot 2^{737} \ge 14745600000^{11} \cdot 737^{22} \cdot 1478^{22}$ and strict monotonicity for all $n \ge 737$:
   $$\left(\frac{F_2(n+1)}{F_2(n)}\right)^{11} \;=\; 2 \cdot \left(\frac{n}{n+1}\right)^{22}\left(\frac{2n+4}{2n+6}\right)^{22} \;>\; 2 \cdot \left(\frac{737}{738}\right)^{44} \;>\; 1$$
   (using $\frac{2n+4}{2n+6} > \frac{n}{n+1}$ and $2 \cdot 737^{44} > 738^{44}$). Thus `eq:riis:main-bound` holds for all $n \ge 737$. $\blacksquare$

---

## 5. Theorem 4 and Corollary 5: Type-1 Oracle Separations

**Theorem 4 (Type-1 Oracle Separation of $\mathrm{LossyCode}$ and $\mathrm{Local}(\mathsf{APX}_1)$).** *There exists a fixed Type-1 oracle $O = (f, g)$ relative to which no deterministic polynomial-time (indeed, no $2^{o(n)}$-time) adaptive Turing reduction reduces $\mathrm{LossyCode}^O$ to $\mathrm{Local}(\mathsf{APX}_1)^O$, whereas $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$ holds relative to every oracle $O$.*

*Proof.* The upper reduction $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$ holds for every oracle $O$ by Theorem 1. For the lower bound, fix an enumeration $(e_r, c_r)_{r \ge 1}$ of all pairs $(e, c) \in \mathbb{N} \times \mathbb{N}_{\ge 1}$, where $A_e$ is the $e$-th deterministic oracle Turing machine, and define the increasing family of time clocks
$$S_c(n) \;:=\; c \cdot 2^{\lfloor n / 10 \rfloor} \qquad (c \ge 1).$$
This countable family uniformly dominates every $2^{o(n)}$-time bound (and in particular every polynomial and quasipolynomial time bound): if $T(n) = 2^{o(n)}$, there exists $N_0 \ge 1$ such that $T(n) \le 2^{\lfloor n / 10 \rfloor}$ for all $n \ge N_0$, and setting $c_0 := \max\!\bigl(\{1\} \cup \{T(n) : 1 \le n < N_0\}\bigr) \in \mathbb{N}_{\ge 1}$ yields $T(n) \le S_{c_0}(n)$ for *every* $n \ge 1$. Moreover, for every fixed $c \ge 1$, letting $b_c := \lfloor \log_2 c \rfloor + 1$ (so $c < 2^{b_c}$), any integer $n \ge 90 b_c + 80$ satisfies $\lfloor n / 9 \rfloor - \lfloor n / 10 \rfloor \ge \frac{n - 8}{9} - \frac{n}{10} = \frac{n - 80}{90} \ge b_c$ and hence $S_c(n) < 2^{b_c + \lfloor n / 10 \rfloor} \le 2^{\lfloor n / 9 \rfloor} \le 2^{n / 9}$.

Choose a strictly increasing sequence of input lengths $566 \le n_1 < n_2 < \dots$ such that for every $r \ge 1$:
$$S_{c_r}(n_r) \;\le\; 2^{\lfloor n_r / 9 \rfloor} \;\le\; 2^{n_r / 9} \qquad\text{and}\qquad n_{r+1} \;>\; S_{c_r}(n_r).$$
(Explicitly, $n_r := \max\bigl(566,\; 90(\lfloor \log_2 c_r \rfloor + 1) + 80,\; S_{c_{r-1}}(n_{r-1}) + 1\bigr)$ with $S_{c_0}(n_0) := 0$ satisfies both inequalities.) Initialize every unused oracle level $O_m = (f_m, g_m)$ ($m \notin \{n_1, n_2, \dots\}$) to the all-zero functions. Construct $O_{n_r}$ inductively for $r = 1, 2, \dots$:
- At stage $r$, all levels $O_m$ for $m < n_r$ are already fixed. Run $A_{e_r}(1^{n_r})$ clocked at $S_{c_r}(n_r)$ steps. Because the clocked execution runs in time at most $S_{c_r}(n_r) < n_{r+1}$, every oracle query made directly by $A_{e_r}$ or inside any circuit $M_j$ or $C_j$ generated during its execution has input length strictly less than $n_{r+1}$; hence no level $O_{n_{r'}}$ with $r' > r$ can ever be accessed (its values are irrelevant and may be fixed to $0$ during stage $r$).
- Applying Theorem 3(1) at length $n_r$ with $S = S_{c_r}(n_r) \le 2^{n_r / 9}$ yields a pair $O_{n_r} = (f_{n_r}, g_{n_r})$ on which the $S_{c_r}(n_r)$-clocked execution of $A_{e_r}^{O, \mathrm{Local}(\mathsf{APX}_1)^O}(1^{n_r})$ receives valid $\mathrm{Local}(\mathsf{APX}_1)^O$ transcripts on every call and yet fails to output $x^*$ with $g_{n_r}(f_{n_r}(x^*)) \ne x^*$.

Because subsequent stages $r' > r$ only modify levels $n_{r'} > S_{c_r}(n_r)$, the computation of the clocked machine $A_{e_r}$ on input $1^{n_r}$ and the validity of every transcript it received are permanently preserved in the final oracle $O = \bigcup_{m \ge 1} O_m$. For any deterministic adaptive oracle Turing machine $A_e$ running in time $T(n) = 2^{o(n)}$, picking $c_0 \ge 1$ with $T(n) \le S_{c_0}(n)$ for all $n \ge 1$ and taking the stage $r$ with $(e_r, c_r) = (e, c_0)$, the unclocked machine $A_e(1^{n_r})$ halts within $T(n_r) \le S_{c_0}(n_r)$ steps, so its execution agrees identically with the clocked execution at stage $r$ and therefore fails on $1^{n_r}$. Thus no $2^{o(n)}$-time (in particular, no polynomial-time) adaptive Turing reduction reduces $\mathrm{LossyCode}^O$ to $\mathrm{Local}(\mathsf{APX}_1)^O$. $\blacksquare$

**Corollary 5 (Separating $\mathrm{WeakPigeon}$ and $\mathrm{Local}(\mathsf{APX}_1^*)$ from $\mathrm{Local}(\mathsf{APX}_1)$).** *Relative to every oracle $O = (f, g)$,*
$$\mathrm{Local}(\mathsf{APX}_1)^O \;\le_p^m\; \mathrm{LossyCode}^O \;\le_p^m\; \mathrm{WeakPigeon}^O \;\le_p^m\; \mathrm{Local}(\mathsf{APX}_1^*)^O,$$
*and directly $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{Local}(\mathsf{APX}_1^*)^O$. Relative to the fixed Type-1 oracle $O$ of Theorem 4,*
$$\mathrm{WeakPigeon}^O \;\not\le_p^T\; \mathrm{Local}(\mathsf{APX}_1)^O \qquad\text{and}\qquad \mathrm{Local}(\mathsf{APX}_1^*)^O \;\not\le_p^T\; \mathrm{Local}(\mathsf{APX}_1)^O.$$

*Proof.*
1. **$\mathrm{LossyCode}^O \le_p^m \mathrm{WeakPigeon}^O$:** Given $(C^O : \{0, 1\}^L \to \{0, 1\}^M, D^O : \{0, 1\}^M \to \{0, 1\}^L)$ with $M < L$, pad $C^O$ with $L - 1 - M$ trailing zeros to form $\tilde C^O : \{0, 1\}^L \to \{0, 1\}^{L-1}$. Any collision $x_1 \ne x_2$ of $\tilde C^O$ satisfies $C^O(x_1) = C^O(x_2)$, so $D^O(C^O(x_1)) = D^O(C^O(x_2))$ cannot equal both $x_1$ and $x_2$; checking $D^O(C^O(x_1)) \ne x_1$ outputs a valid $\mathrm{LossyCode}^O$ witness.
2. **$\mathrm{WeakPigeon}^O \le_p^m \mathrm{Local}(\mathsf{APX}_1^*)^O$:** Theorem 5.14 (`thm: ub WPHP`, `wphp-dwphp.tex` L452–485) proves $\mathsf{APX}_1^*(O) \vdash \mathrm{wPHP}(O)$ in the relativized theory, and Thapen's witnessing lemma for universal theories extending $\mathsf{PV}_1(O, \mathsf{P})$ (Lemma 4.6 / `lmm: witnessing TFNP`, `TFNP-APX1.tex` L102–112) yields a single-query polynomial-time mapping reduction $\mathrm{WeakPigeon}^O \le_p^m \mathrm{Local}(\mathsf{APX}_1^*)^O$.
3. **Direct $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{Local}(\mathsf{APX}_1^*)^O$:** Given $Q = (M_1, \dots, M_k, M_{k+1})$ for $\mathrm{Local}(\mathsf{APX}_1)^O$, define $Q^* = (M_1, \dots, M_k, M^*_{k+1})$ where $M^*_{k+1}$ runs $M_{k+1}$: if $M_{k+1}$ outputs a Basic or Boundary violation, pass it through unchanged; if it outputs a Precision or Local Consistency violation with slack parameter $B$ ($\beta = 1/\|B\|$), set $B' := 1^{3\|B\|}$ ($\beta' = \beta / 3$) and check the two corresponding multiplicative $\mathsf{APX}_1^*$ inequalities. By the algebra of Proposition 3.1 (`prop: mAPX extension`, `APX.tex` L43–56), whenever the additive inequality fails with $p_i \in [0, 1]$, at least one of the two multiplicative inequalities at slack $\beta' = \beta/3$ fails, so $M^*_{k+1}$ outputs a valid $\mathsf{APX}_1^*$ violation. Thus every valid solution to $Q^*$ solves $Q$.
4. **Separations relative to $O$:** If either $\mathrm{WeakPigeon}^O \le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ or $\mathrm{Local}(\mathsf{APX}_1^*)^O \le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ held, composing with items (1)–(2) would give $\mathrm{LossyCode}^O \le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$, contradicting Theorem 4. $\blacksquare$

---

## 6. Verification

The accompanying exact-arithmetic script `verify.py` (zero floats, zero `/` binary operators, AST-checked) independently tests:
1. **Theorem 1 end-to-end:** Exact bias identity across all $8$ combinations, exact Pascal-triangle Hoeffding cardinality bound $|\mathcal{B}(m_0, W)| < 2^{m_0 - R_{\mathrm{save}}}$, and bit-for-bit compressor/decompressor round-trip $D^O(E^O(\mathcal{D})) = \mathcal{D}$ with exact output length $L - 1$ for both sign cases ($\sigma \in \{0, 1\}$).
2. **Lemma 1 & 3-symbol encoding:** $\mathcal{M} \models \forall x\, \neg\phi_{\mathrm{rw}}(x)$ on $x \in [0, 500)$, exhaustive verification of $g_{\rho'}(f_{\rho'}(x^*)) = x^*$ across all total extensions $\rho' \supseteq \rho$ for both $x^* < N$ and $x^* \ge N$, plus regression verification that omitting $f_1(u^*)$ from the final check breaks soundness.
3. **Canonical DAG pruning, mixture identity, and all 4 $\mathsf{APX}_1$ axioms:** Concrete circuit verification of $V_{\mathrm{reach}}$ pruning (including dead input-dependent gates), $\mathcal{T}_{C_u} = \frac{1}{2}\mathcal{T}_{\mathrm{Fix}_0(C_u)} + \frac{1}{2}\mathcal{T}_{\mathrm{Fix}_1(C_u)}$, and exhaustive rational grid verification of Basic, Boundary, Precision Consistency, Local Consistency, and Proposition 3.1 ($\mathsf{APX}_1 \to \mathsf{APX}_1^*$) witness translation.
4. **Theorem 3 analytic base & monotonicity proofs:** Exact integer checks proving `eq:riis:main-bound` for ALL $n \ge 566$ (Model 1, $S \le 2^{n/9}$) and ALL $n \ge 737$ (Model 2, $S \le 2^{n/11}$) to infinity.
5. **Theorem 4 diagonalization schedule:** Explicit construction and verification of the first $8$ diagonalization stages $(n_r, S_{c_r}(n_r))$.
