# Resolution of the Mossel–Shpilka–Trevisan Conjecture for $\mathrm{NC}^0_4$ $\varepsilon$-Biased Generators

## Problem Statement and Source

From Elchanan Mossel, Amir Shpilka, and Luca Trevisan, *"On $\varepsilon$-Biased Generators in $\mathrm{NC}^0$"*, ECCC TR03-043 (14 May 2003), §8 (*Conclusions*), p. 16, lines 1156–1158 (conference version *FOCS 2003*, pp. 136–145; journal version *Random Structures & Algorithms* 29(1):56–81, 2006):

> *"It is still open whether there can be an $\varepsilon$-biased generator with negligible $\varepsilon$ in the case $k = 4$. We conjecture that this is not the case for sufficiently large linear stretch, but we do not have a strong feeling about what happens for very small stretch."*

**Definitions (MST03, §1–§2):**
- A map $G = (g_1, \dots, g_m) : \{0, 1\}^n \to \{0, 1\}^m$ is in $\mathrm{NC}^0_k$ (*locality $k$*) if each output bit $g_i(x)$ depends on at most $k$ coordinates of $x \in \{0, 1\}^n$.
- For a nonempty subset $S \subseteq [m]$, the *bias* of $G$ on $S$ is
  $$\operatorname{bias}(G, S) := \left|\Pr_{x \sim U_n}\!\left[\bigoplus_{i \in S} g_i(x) = 0\right] - \frac{1}{2}\right| = \frac{1}{2}\left|\mathbb{E}_{x \sim U_n}\!\left[\prod_{i \in S} (-1)^{g_i(x)}\right]\right|,$$
  where $U_n$ denotes the uniform distribution on $\{0, 1\}^n$. We define $\operatorname{bias}(G) := \max_{\emptyset \ne S \subseteq [m]} \operatorname{bias}(G, S)$, and say $G$ is an *$\varepsilon$-biased generator* if $\operatorname{bias}(G) \le \varepsilon$.

**Context:** Applebaum, Ishai, and Kushilevitz (*FOCS 2004* / *SICOMP 2006*, Theorem 6.12) resolved the *very small stretch* regime by constructing an exponentially small-bias $\mathrm{NC}^0_3$ (and $\mathrm{NC}^0_4$) generator with stretch $m = (1 + \alpha)n$ (specifically $m/n < 3/2$ for $k=3$ and $m/n < 2$ for $k=4$). In contrast, for *sufficiently large linear stretch* $m = c n$, the worst-case conjecture of Mossel–Shpilka–Trevisan has remained open; MST03 Theorem 7 gives $m \le c_\varepsilon 2^k n^{\lceil k/2\rceil}$ for fixed $\varepsilon > 0$ (hence $m = O(n^2)$ for negligible $\varepsilon$ when $k = 4$), while Applebaum–Bogdanov–Rosen (*TCC 2012* / *J. Cryptology 2016*, Theorem 1.2) established linear distinguishers only on *random* hypergraphs (average-case over the dependency graph), and MST03 Theorem 4 gave a *nonlinear* (SDP) distinguisher at $m \ge 24 n$.

---

## Main Result

We prove the Mossel–Shpilka–Trevisan conjecture in the affirmative with an explicit, completely self-contained proof.

**Theorem 1.** *Let $n \ge 2$ and $m \ge 6417 n$, and let $G = (g_1, \dots, g_m) : \{0, 1\}^n \to \{0, 1\}^m$ be any function in $\mathrm{NC}^0_4$. Set*
$$D := \left\lfloor \frac{m - 17 n}{4 n} \right\rfloor \ge 1600, \qquad p := \left\lceil \frac{\ln n}{2 \ln(\sqrt{D} / 24)} \right\rceil \ge 1.$$
*Then there exists a nonempty subset $S \subseteq [m]$ such that*
$$\operatorname{bias}(G, S) \;\ge\; 2^{-(12 p + 13)}.$$
*Moreover, either $\bigoplus_{i \in S} g_i$ is constant (so $\operatorname{bias}(G, S) = \frac{1}{2}$), or $|S| \le 12(p + 1)$.*

*(For completeness, when $n = 1$, every Boolean function on $\{0, 1\}$ is affine, so $m \ge 2$ already yields a nonempty $S$ with $|S| \le 2$ and $\operatorname{bias}(G, S) = \frac{1}{2}$.)*

**Corollary 2 (Refutation of negligible bias and stretch–bias trade-off).**
1. *(Linear stretch $m \ge 6417 n$)* Since $D \ge 1600$ implies $\frac{\sqrt{D}}{24} \ge \frac{5}{3} > \sqrt{e}$ (as $e < \frac{25}{9}$), we have $2 \ln(\sqrt{D} / 24) > 1$, so $p \le \lceil \ln n \rceil < \ln n + 1$. Consequently, for every $n \ge 2$ and $m \ge 6417 n$,
   $$\operatorname{bias}(G) \;\ge\; 2^{-(12 \lceil \ln n \rceil + 13)} \;>\; 2^{-25} \, n^{-12 \ln 2} \;>\; 2^{-25} \, n^{-8.32}.$$
   In particular, no family of $\mathrm{NC}^0_4$ generators with stretch $m(n) \ge 6417 n$ can have negligible bias $\varepsilon(n) = n^{-\omega(1)}$.
2. *(Large linear stretch $m = c n$)* For $m = c n$ with $c \ge 6417$, $p = \Theta\!\left(\frac{\ln n}{\ln c}\right)$, yielding $\operatorname{bias}(G) \ge n^{-O(1 / \ln c)}$.
3. *(Polynomial stretch $m \ge n^{1 + \delta}$)* For any fixed $\delta \in (0, 1]$ and $n$ sufficiently large that $D \ge 1600$ and $D \ge 576 \, n^{\delta / 2}$, we have $2 \ln(\sqrt{D}/24) \ge \frac{\delta}{2} \ln n$, hence $p \le \lceil 2 / \delta \rceil$ and $\operatorname{bias}(G) \ge 2^{-(12 \lceil 2 / \delta \rceil + 13)} = \Omega_\delta(1)$ (constant bias, achieved by either an affine dependency or a constant-size parity of size $\le 12 \lceil 2/\delta \rceil + 12$).

---

## Proof Overview

The proof combines five completely elementary ingredients (requiring no external black-box theorems):

1. **Exact Fourier and algebraic classification of 4-local outputs (Lemmas 1–2):** Every balanced, $1$-resilient, non-affine $4$-bit function has algebraic degree $2$ and rank $2$ over $\mathbb{F}_2$, and correlates with a $2$-XOR $x_u \oplus x_v$ at magnitude $\frac{1}{2}$. Crucially, any XOR of $k$ such functions is a degree-$2$ polynomial of rank at most $2k$, so its bias is either **exactly $0$** or at least $2^{-(k+1)}$. Thus sub-threshold bias enforces **exact** $K_0$-wise independence ($K_0 = 12(p + 1) = O(\log n)$) among these outputs.
2. **Core extraction (Lemma 3):** Standard Cauchy–Schwarz bounds eliminate $> n$ affine outputs, $> 16n$ $1$-correlated outputs, and multiplicity $> 4$ on any $2$-XOR pair $\{u, v\}$, leaving a simple graph $\mathcal{H}' = (V', E')$ with $1 \le |V'| \le n$ and minimum degree $\delta(\mathcal{H}') \ge D \ge 1600$.
3. **Local sparsity via $K_0$-wise independence (Lemma 4):** Because $(G_e(x))_{e \in E'}$ is $K_0$-wise independent, any nonempty subgraph $H = (U, F) \subseteq \mathcal{H}'$ with $1 \le |U| \le p + 1$ and $|F| \ge 12 |U|$ would admit a $12|U|$-edge subinstance whose outputs are jointly uniform yet $3/4$-agreeable with a $2$-XOR assignment—impossible by reverse Markov and Hoeffding's inequality. Thus every induced subgraph $H_S$ on $|S| \le p + 1$ vertices is $23$-degenerate.
4. **Deterministic local spectral bound (Lemma 5):** Using the $23$-degenerate orientation of $H_S$ and AM–GM, the normalized signed adjacency matrix $M_S(\eta)_{uv} = \eta_{uv} / \sqrt{d_u d_v}$ satisfies $\|M_S(\eta)\|_{\mathrm{op}} \le 2\sqrt{23 / D}$ *pointwise for every signing* $\eta \in \{\pm 1\}^{E'(S)}$, with no dependence on the maximum degree of $\mathcal{H}'$.
5. **Parity-walk operator lift (Lemma 6):** Adapting the parity-walk operator lift of Chen–van Dam–Bu (2024) and Fang (2026) (motivated by Latała 2026), we represent $\mathbb{E}_\sigma[(M(\sigma)^{2p})_{rr}]$ exactly as $(K^{2p})_{\omega,\omega}$ for a symmetric operator $K = T + T^T + \bigoplus_{|S| \le p+1} K_S$. The vertex-enlarging transitions $T$ have row-disjoint columns with $\|T\|_{\mathrm{op}} \le 1/\sqrt{D}$, while each vertex-preserving block $K_S$ embeds isometrically as a compression of pointwise multiplication by $M_S(\eta)$ on $L^2(\{\pm 1\}^{E'(S)}; \mathbb{R}^S)$. Because Lemma 5 bounds $\|M_S(\eta)\|_{\mathrm{op}}$ *uniformly over all $\eta$*, this yields $\|K_S\|_{\mathrm{op}} \le 2\sqrt{23/D}$ directly (bypassing hypercontractivity and sphere-net estimates), hence $\mathbb{E}_\sigma[\operatorname{Tr}(M(\sigma)^{2p})] \le n ((2 + 2\sqrt{23})/\sqrt{D})^{2p}$. Contrasting this with the planted Rayleigh-quotient lower bound $\mathbb{E}_x[\operatorname{Tr}(M(x)^{2p})] \ge (1/2)^{2p}$ via exact $2p$-wise independence yields a contradiction.

---

## Proof of Theorem 1

Throughout the proof, for $x \in \{0, 1\}^n$ and $j \in [n]$, we write $X_j := (-1)^{x_j} \in \{\pm 1\}$ and $G_i(x) := (-1)^{g_i(x)} \in \{\pm 1\}$. For a Boolean function $f : \{0, 1\}^n \to \{0, 1\}$ with $F(x) = (-1)^{f(x)}$ and a subset $A \subseteq [n]$, its Fourier coefficient is $\widehat{F}(A) := \mathbb{E}_{x \sim U_n}[F(x) \prod_{j \in A} X_j]$. We identify $\{0, 1\}^n$ with $\mathbb{F}_2^n$.

### Lemma 1 (Exact bias quantization for degree-2 polynomials over $\mathbb{F}_2$)

*Let $P(x) = q(x) + b^T x + c$ be a polynomial of algebraic degree at most $2$ over $\mathbb{F}_2^n$, where $q(x) = \sum_{1 \le u < v \le n} m_{uv} x_u x_v$, $b \in \mathbb{F}_2^n$, and $c \in \mathbb{F}_2$. Let $M \in \mathbb{F}_2^{n \times n}$ be the symmetric alternating matrix defined by $M_{uu} = 0$ and $M_{uv} = M_{vu} = m_{uv}$ for $u < v$. Then:*
1. *$\operatorname{rank}_{\mathbb{F}_2}(M)$ is even.*
2. *$\left|\mathbb{E}_{x \sim U_n}\!\left[(-1)^{P(x)}\right]\right| \in \bigl\{0,\; 2^{-\operatorname{rank}(M)/2}\bigr\}$. More precisely, let $\varphi_P(v) := q(v) + b^T v$ for $v \in \ker(M)$. Then $\varphi_P : \ker(M) \to \mathbb{F}_2$ is linear, and $\left|\mathbb{E}_x[(-1)^{P(x)}]\right| = 2^{-\operatorname{rank}(M)/2}$ if $\varphi_P \equiv 0$ on $\ker(M)$, and $0$ otherwise.*

**Proof.**
(1) We induct on $n$. If $M = 0$, $\operatorname{rank}(M) = 0$ is even. Otherwise, since $M$ has zero diagonal, there exist $u \ne v$ with $M_{uv} = M_{vu} = 1$. Permuting indices so that $\{u, v\} = \{1, 2\}$, write $M$ in block form as
$$M = \begin{pmatrix} J & B \\ B^T & C \end{pmatrix}, \qquad J = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix},$$
where $C \in \mathbb{F}_2^{(n-2)\times(n-2)}$ is symmetric with zero diagonal. Since $J^2 = I_2$, the invertible congruence matrix $Q = \begin{pmatrix} I_2 & J B \\ 0 & I_{n-2} \end{pmatrix}$ yields
$$Q^T M Q = \begin{pmatrix} J & 0 \\ 0 & C + B^T J B \end{pmatrix}.$$
Every diagonal entry of $B^T J B$ is $(B^T J B)_{jj} = \sum_{r,s \in \{1,2\}} B_{rj} J_{rs} B_{sj} = 2 B_{1j} B_{2j} = 0$ in $\mathbb{F}_2$, and $B^T J B$ is symmetric. Thus $C' := C + B^T J B$ is symmetric with zero diagonal on $n - 2$ variables, and $\operatorname{rank}(M) = 2 + \operatorname{rank}(C')$ is even by induction.

(2) For any $x, v \in \mathbb{F}_2^n$, direct expansion over $\mathbb{F}_2$ gives
$$q(x + v) + q(x) + q(v) = \sum_{1 \le u < w \le n} m_{uw}(x_u v_w + x_w v_u) = x^T M v.$$
Therefore $P(x + v) + P(x) = x^T M v + q(v) + b^T v$. Squaring the expectation and substituting $y = x + v$ (so $x, v \sim U_n$ are independent):
$$\left(\mathbb{E}_x\bigl[(-1)^{P(x)}\bigr]\right)^2 = \mathbb{E}_{x, v}\bigl[(-1)^{P(x + v) + P(x)}\bigr] = \mathbb{E}_v\!\left[(-1)^{q(v) + b^T v} \, \mathbb{E}_x\bigl[(-1)^{x^T M v}\bigr]\right].$$
Since $\mathbb{E}_x[(-1)^{x^T M v}] = \mathbf{1}[M v = 0] = \mathbf{1}[v \in \ker(M)]$, we obtain
$$\left(\mathbb{E}_x\bigl[(-1)^{P(x)}\bigr]\right)^2 = \frac{1}{2^n} \sum_{v \in \ker(M)} (-1)^{\varphi_P(v)}.$$
For any $v, w \in \ker(M)$, $\varphi_P(v + w) + \varphi_P(v) + \varphi_P(w) = q(v + w) + q(v) + q(w) = v^T M w = 0$, so $\varphi_P : \ker(M) \to \mathbb{F}_2$ is a linear functional on the $\mathbb{F}_2$-vector space $\ker(M)$. Hence $\sum_{v \in \ker(M)} (-1)^{\varphi_P(v)}$ equals $|\ker(M)| = 2^{n - \operatorname{rank}(M)}$ if $\varphi_P \equiv 0$ on $\ker(M)$, and equals $0$ otherwise. Taking square roots proves (2). $\square$

---

### Lemma 2 (Structure of problematic 4-bit functions)

*Call a function $g : \{0, 1\}^n \to \{0, 1\}$ depending on at most $4$ input variables **problematic** if $g$ is balanced ($\widehat{G}(\emptyset) = 0$), $1$-resilient ($\widehat{G}(\{u\}) = 0$ for all $u \in [n]$), and non-affine. Then for every problematic $g$:*
1. *$g$ has algebraic degree $2$ over $\mathbb{F}_2$, and its alternating matrix $M \in \mathbb{F}_2^{n \times n}$ has $\operatorname{rank}(M) = 2$.*
2. *There exist distinct variables $u, v \in [n]$ and a sign $s \in \{\pm 1\}$ such that $\mathbb{E}_{x \sim U_n}[s G(x) X_u X_v] = \frac{1}{2}$.*

**Proof.**
Restrict $g$ to a set of $4$ variables containing all variables on which $g$ depends (padding with $4 - n$ dummy variables if $n \in \{2, 3\}$), and identify this function with $g : \{0, 1\}^4 \to \{0, 1\}$ (since any dummy variable has zero Fourier correlation and zero row/column in $M$, all degree, rank, and Fourier identities are preserved identically).

(1) Since $g$ is balanced, $|\{x \in \{0,1\}^4 : g(x) = 1\}| = 8$ is even, so the coefficient of $x_1 x_2 x_3 x_4$ in the algebraic normal form (ANF) of $g$ is $\sum_{x \in \{0,1\}^4} g(x) \bmod 2 = 0$; hence $\deg(g) \le 3$. Next, for each $j \in \{1, 2, 3, 4\}$, let $g_0 := g|_{x_j = 0}$ and $g_1 := g|_{x_j = 1}$ on $\{0, 1\}^3$. Then
$$\mathbb{E}[(-1)^{g_0}] + \mathbb{E}[(-1)^{g_1}] = 2 \widehat{G}(\emptyset) = 0, \qquad \mathbb{E}[(-1)^{g_0}] - \mathbb{E}[(-1)^{g_1}] = 2 \widehat{G}(\{j\}) = 0,$$
so $\mathbb{E}[(-1)^{g_0}] = 0$. Thus $g_0$ is balanced on $\{0, 1\}^3$, meaning $|\{z \in \{0,1\}^3 : g_0(z) = 1\}| = 4$ is even. The coefficient of $\prod_{r \ne j} x_r$ in the ANF of $g$ equals its coefficient in $g_0$, namely $\sum_{z \in \{0,1\}^3} g_0(z) \bmod 2 = 0$. Since this holds for every $j \in \{1, 2, 3, 4\}$, we have $\deg(g) \le 2$. Because $g$ is non-affine, $\deg(g) = 2$.

Let $M \in \mathbb{F}_2^{4 \times 4}$ be the alternating matrix of $g$. By Lemma 1(1), $\operatorname{rank}(M) \in \{2, 4\}$ (as $M \ne 0$). If $\operatorname{rank}(M) = 4$, then $\ker(M) = \{0\}$, so $\varphi_g(0) = 0$ holds vacuously on $\ker(M)$ and Lemma 1(2) gives $|\mathbb{E}[(-1)^g]| = 2^{-2} \ne 0$, contradicting that $g$ is balanced. Hence $\operatorname{rank}(M) = 2$. Embedding back into $\mathbb{F}_2^n$ preserves the degree and matrix rank.

(2) Write $g(x) = q(x) + b^T x + c$ on $\mathbb{F}_2^4$. For each $\alpha \in \mathbb{F}_2^4$, the polynomial $P_\alpha(x) := g(x) + \alpha^T x$ has the same alternating matrix $M$ of rank $2$, and $\widehat{G}(\alpha) = \mathbb{E}_x[(-1)^{P_\alpha(x)}]$. By Lemma 1(2), $|\widehat{G}(\alpha)| \in \{0, \frac{1}{2}\}$ for all $\alpha \in \mathbb{F}_2^4$. Furthermore, since $\varphi_g : \ker(M) \to \mathbb{F}_2$ is linear, there exists $w_0 \in \mathbb{F}_2^4$ such that $q(v) + b^T v = w_0^T v$ for all $v \in \ker(M)$. Then $\varphi_{P_\alpha}(v) = (w_0 + \alpha)^T v$ for all $v \in \ker(M)$, so by Lemma 1(2):
$$\widehat{G}(\alpha) \ne 0 \iff w_0 + \alpha \in \ker(M)^\perp \iff \alpha \in w_0 + \ker(M)^\perp.$$
Since $\dim \ker(M)^\perp = \operatorname{rank}(M) = 2$, the Fourier support $A := \{\alpha \in \mathbb{F}_2^4 : \widehat{G}(\alpha) \ne 0\}$ is a $2$-dimensional affine subspace of $\mathbb{F}_2^4$ (4 elements whose sum in $\mathbb{F}_2^4$ is $0000$). Because $g$ is balanced and $1$-resilient, $A$ contains no vector of Hamming weight $0$ or $1$. On the other hand, there are exactly $5$ vectors in $\mathbb{F}_2^4$ of Hamming weight at least $3$, namely $1111, 1110, 1101, 1011, 0111$, and their sum in $\mathbb{F}_2^4$ is $0000$. Therefore, the sum of any $4$ of these $5$ vectors equals the omitted $5$th vector, which is nonzero; hence no $4$ of them can form a $2$-dimensional affine subspace. Thus $A$ must contain at least one vector $\alpha$ of Hamming weight $2$, yielding distinct $u, v \in [n]$ with $|\widehat{G}(\{u, v\})| = \frac{1}{2}$. Choosing $s = \operatorname{sgn}(\widehat{G}(\{u, v\}))$ gives $\mathbb{E}[s G(x) X_u X_v] = \frac{1}{2}$. $\square$

---

### Lemma 3 (Pruning and core extraction)

*Let $n \ge 2$, $m \ge 6417 n$, and $G = (g_1, \dots, g_m) : \{0, 1\}^n \to \{0, 1\}^m$ in $\mathrm{NC}^0_4$. Suppose $\operatorname{bias}(G) < \frac{1}{512}$. Let $D := \lfloor (m - 17 n) / (4 n) \rfloor \ge 1600$. Then there exists a nonempty simple graph $\mathcal{H}' = (V', E')$ on $V' \subseteq [n]$ with minimum degree $\delta(\mathcal{H}') \ge D$, together with an injective assignment $e \mapsto i(e) \in [m]$ and signs $s_e \in \{\pm 1\}$ ($e \in E'$), such that for every $e = \{u, v\} \in E'$:*
1. *$g_{i(e)}$ is a problematic $4$-bit function; and*
2. *$\mathbb{E}_{x \sim U_n}\bigl[s_e G_{i(e)}(x) X_u X_v\bigr] = \frac{1}{2}$.*

**Proof.**
We classify each output $g_i$ ($i \in [m]$):
- *Unbalanced:* If $g_i$ is not balanced, since $g_i$ depends on at most $4$ bits, $\Pr[g_i = 0] = N / 16$ for an integer $N \ne 8$, so $\operatorname{bias}(G, \{i\}) \ge \frac{1}{16} > \frac{1}{512}$, impossible. Hence every $g_i$ is balanced.
- *Affine:* The space of affine functions $\mathbb{F}_2^n \to \mathbb{F}_2$ modulo constants has dimension $n$ over $\mathbb{F}_2$. If more than $n$ outputs are affine, there is a nonempty subset $S$ of them whose XOR is constant, giving $\operatorname{bias}(G, S) = \frac{1}{2} > \frac{1}{512}$, impossible. Hence at most $n$ outputs are affine.
- *Balanced, non-affine, and not $1$-resilient:* Suppose $g_i$ is balanced and $\widehat{G_i}(\{u\}) \ne 0$ for some $u \in [n]$. Viewing $g_i$ on $4$ variables including $x_u$ (padding with $4 - n$ dummy variables if $n \in \{2, 3\}$), let $N_{a, b} := |\{x \in \{0,1\}^4 : x_u = a,\; g_i(x) = b\}|$. Then $N_{0,0} + N_{0,1} = 8$, $N_{1,0} + N_{1,1} = 8$, and balancedness gives $N_{0,0} + N_{1,0} = 8$, whence $N_{1,0} = N_{0,1}$ and $N_{1,1} = N_{0,0}$. Thus
  $$16 \widehat{G_i}(\{u\}) = (N_{0,0} - N_{0,1}) - (N_{1,0} - N_{1,1}) = 2(N_{0,0} - N_{0,1}) = 4(N_{0,0} - 4),$$
  so $|\widehat{G_i}(\{u\})| \ge \frac{4}{16} = \frac{1}{4}$. If $k \ge 17$ outputs $g_{i_1}, \dots, g_{i_k}$ share the same variable $u$ with signs $r_a \in \{\pm 1\}$ satisfying $\mathbb{E}[r_a G_{i_a} X_u] \ge \frac{1}{4}$, then Cauchy–Schwarz against $X_u$ (with $\mathbb{E}[X_u^2] = 1$) gives
  $$\frac{k^2}{16} \;\le\; \left(\mathbb{E}\!\left[X_u \sum_{a=1}^k r_a G_{i_a}\right]\right)^2 \;\le\; \mathbb{E}\!\left[\left(\sum_{a=1}^k r_a G_{i_a}\right)^2\right] \;=\; k + \sum_{a \ne b} r_a r_b \mathbb{E}[G_{i_a} G_{i_b}].$$
  Hence $\max_{a \ne b} |\mathbb{E}[G_{i_a} G_{i_b}]| \ge \frac{k^2/16 - k}{k(k - 1)} = \frac{k - 16}{16(k - 1)} \ge \frac{1}{256}$ (at $k = 17$), yielding a pair $S = \{i_a, i_b\}$ with $\operatorname{bias}(G, S) \ge \frac{1}{512}$, contradicting $\operatorname{bias}(G) < \frac{1}{512}$. Therefore at most $16$ such outputs can be assigned to each $u \in [n]$, giving at most $16 n$ outputs in total.

Consequently, at least $m - 17 n$ outputs are problematic. By Lemma 2, each problematic output $i$ has a pair $e_i = \{u_i, v_i\} \in \binom{[n]}{2}$ and sign $s_i \in \{\pm 1\}$ with $\mathbb{E}[s_i G_i X_{u_i} X_{v_i}] = \frac{1}{2}$. If $k \ge 5$ problematic outputs $i_1, \dots, i_k$ share the same pair $\{u, v\}$, then Cauchy–Schwarz against $Y = X_u X_v$ gives
$$\frac{k^2}{4} \;\le\; \mathbb{E}\!\left[\left(\sum_{a=1}^k s_{i_a} G_{i_a}\right)^2\right] \;=\; k + \sum_{a \ne b} s_{i_a} s_{i_b} \mathbb{E}[G_{i_a} G_{i_b}],$$
so $\max_{a \ne b} |\mathbb{E}[G_{i_a} G_{i_b}]| \ge \frac{k/4 - 1}{k - 1} \ge \frac{1}{16}$ (at $k = 5$), giving a pair with bias at least $\frac{1}{32} > \frac{1}{512}$, contradiction. Thus every pair $\{u, v\} \in \binom{[n]}{2}$ has multiplicity at most $4$.

Selecting one problematic output $i(e)$ per distinct pair $e = \{u, v\}$ yields a simple graph $\mathcal{H} = ([n], E)$ with $|E| \ge \frac{m - 17 n}{4} \ge D n$. Iteratively delete any vertex whose current degree is strictly less than $D$. Each deletion removes at most $D - 1$ edges, and at most $n$ vertices can be deleted, removing at most $n(D - 1) < D n \le |E|$ edges. Thus the procedure terminates with a nonempty simple graph $\mathcal{H}' = (V', E')$ with $|E'| \ge 1$ and $d_v := \deg_{\mathcal{H}'}(v) \ge D$ for every $v \in V'$. $\square$

---

### Lemma 4 (Exact $K_0$-wise independence and local $23$-degeneracy)

*Let $\mathcal{H}' = (V', E')$ be the core graph from Lemma 3, and define $Z_e(x) := s_e G_{i(e)}(x) \in \{\pm 1\}$ for $e \in E'$. Let $p \ge 1$ be an integer and set $K_0 := 12(p + 1)$. Suppose $\operatorname{bias}(G) < 2^{-(K_0 + 1)}$. Then:*
1. *The family $(Z_e(x))_{e \in E'}$ is $K_0$-wise independent (every subset of at most $K_0$ variables is jointly uniform on $\{\pm 1\}^{|F|}$).*
2. *Every nonempty subgraph $H = (U, F) \subseteq \mathcal{H}'$ with $1 \le |U| \le p + 1$ satisfies $|F| < 12 |U|$.*
3. *For every vertex set $S \subseteq V'$ with $|S| \le p + 1$, the induced subgraph $H_S := (S, E'(S))$ admits an edge orientation $\vec{E}'(S)$ in which every vertex $u \in S$ has out-degree $\deg^+_{H_S}(u) \le 23$.*

**Proof.**
(1) Take any nonempty subset $F \subseteq E'$ with $1 \le |F| \le K_0$. By Lemma 2(1), each $g_{i(e)}$ ($e \in F$) is a degree-$2$ polynomial on $\mathbb{F}_2^n$ whose alternating matrix $M_e$ has $\operatorname{rank}(M_e) = 2$. Hence $P_F := \bigoplus_{e \in F} g_{i(e)}$ has algebraic degree at most $2$ and alternating matrix $M_F = \sum_{e \in F} M_e$, with
$$\operatorname{rank}(M_F) \;\le\; \sum_{e \in F} \operatorname{rank}(M_e) \;=\; 2 |F| \;\le\; 2 K_0.$$
By Lemma 1(2), $\operatorname{bias}(G, \{i(e) : e \in F\}) = \frac{1}{2}|\mathbb{E}_x[(-1)^{P_F(x)}]| \in \{0\} \cup [2^{-(|F|+1)}, \frac{1}{2}]$. Since $\operatorname{bias}(G) < 2^{-(K_0 + 1)} \le 2^{-(|F| + 1)}$, we must have $\mathbb{E}_x[\prod_{e \in F} G_{i(e)}(x)] = 0$, and therefore $\mathbb{E}_x[\prod_{e \in F} Z_e(x)] = 0$. For any $F \subseteq E'$ with $|F| \le K_0$ and any $z \in \{\pm 1\}^F$,
$$\Pr_{x \sim U_n}\bigl[(Z_e(x))_{e \in F} = z\bigr] = \mathbb{E}_x\!\left[\prod_{e \in F} \frac{1 + z_e Z_e(x)}{2}\right] = 2^{-|F|} \sum_{R \subseteq F} \left(\prod_{e \in R} z_e\right) \mathbb{E}_x\!\left[\prod_{e \in R} Z_e(x)\right] = 2^{-|F|},$$
proving $K_0$-wise independence.

(2) Suppose for contradiction that $\mathcal{H}'$ contains a nonempty subgraph $H = (U, F)$ with $1 \le s := |U| \le p + 1$ and $|F| \ge 12 s$. Discarding arbitrary edges, assume $|F| = 12 s \le 12(p + 1) = K_0$. Since $H$ is simple, $12 s = |F| \le \binom{s}{2} = \frac{s(s - 1)}{2}$, which forces $s \ge 25$.

Consider the random variable $W(x) := \sum_{e = \{u, v\} \in F} Z_e(x) X_u X_v$. By Lemma 3(2), $\mathbb{E}_x[W(x)] = \frac{1}{2} |F|$, and clearly $W(x) \le |F|$ for all $x$. Splitting on the event $\{W(x) \ge \frac{2}{5}|F|\}$ gives
$$\frac{1}{2}|F| = \mathbb{E}_x[W(x)] \le \frac{2}{5}|F| \cdot \Pr_x\!\left[W(x) < \frac{2}{5}|F|\right] + |F| \cdot \Pr_x\!\left[W(x) \ge \frac{2}{5}|F|\right] \le \frac{2}{5}|F| + \frac{3}{5}|F| \Pr_x\!\left[W(x) \ge \frac{2}{5}|F|\right],$$
whence
$$\Pr_{x \sim U_n}\!\left[\exists y \in \{\pm 1\}^U : \sum_{e = \{u, v\} \in F} Z_e(x) y_u y_v \ge \frac{2}{5}|F|\right] \;\ge\; \Pr_x\!\left[W(x) \ge \frac{2}{5}|F|\right] \;\ge\; \frac{1}{6}.$$
On the other hand, since $|F| \le K_0$, part (1) implies that $(Z_e(x))_{e \in F}$ has the same distribution as $\sigma \sim \operatorname{Unif}\{\pm 1\}^F$. For any fixed $y \in \{\pm 1\}^U$, the variables $\xi_e := \sigma_e y_u y_v$ ($e \in F$) are independent uniform Rademacher variables. Using $\mathbb{E}[e^{\lambda \xi_e}] = \cosh(\lambda) \le e^{\lambda^2 / 2}$ (as $(2k)! \ge 2^k k!$ for all $k \ge 0$) with $\lambda = \frac{2}{5}$, Markov's inequality yields
$$\Pr_\sigma\!\left[\sum_{e \in F} \xi_e \ge \frac{2}{5}|F|\right] \;\le\; \exp\!\left(-\frac{4}{25}|F| + \frac{2}{25}|F|\right) \;=\; \exp\!\left(-\frac{2}{25}|F|\right) \;=\; \exp(-0.96 s).$$
Taking a union bound over all $2^s = e^{s \ln 2}$ vectors $y \in \{\pm 1\}^U$ and using $\ln 2 < 0.70$ and $s \ge 25$, we get
$$\Pr_\sigma\!\left[\exists y \in \{\pm 1\}^U : \sum_{e = \{u, v\} \in F} \sigma_e y_u y_v \ge \frac{2}{5}|F|\right] \;\le\; \exp\bigl((\ln 2 - 0.96) s\bigr) \;<\; e^{-0.26 \cdot 25} \;=\; e^{-6.5} \;<\; \frac{1}{6},$$
a contradiction. Thus $|F| < 12 |U|$.

(3) We construct the orientation by induction on $|S|$. If $|S| = 0$, there is nothing to prove. Otherwise, since $|S| \le p + 1$, part (2) gives $\sum_{u \in S} \deg_{H_S}(u) = 2 |E'(S)| < 24 |S|$, so there exists a vertex $u_0 \in S$ with $\deg_{H_S}(u_0) \le 23$. Orient all edges of $H_S$ incident to $u_0$ outward from $u_0$, and recursively orient $H_{S \setminus \{u_0\}}$. Every vertex receives out-degree at most $23$. $\square$

---

### Lemma 5 (Deterministic local spectral norm bound)

*Assume the conclusion of Lemma 4(3). For each edge $e = \{u, v\} \in E'$, define the normalized weight $a_e := (d_u d_v)^{-1/2}$, where $d_v = \deg_{\mathcal{H}'}(v) \ge D$. For every $S \subseteq V'$ with $|S| \le p + 1$ and every signing $\eta \in \{\pm 1\}^{E'(S)}$, let $M_S(\eta) \in \mathbb{R}^{S \times S}$ be the symmetric matrix with $(M_S(\eta))_{u, v} = a_{\{u, v\}} \eta_{\{u, v\}}$ for $\{u, v\} \in E'(S)$ and $0$ otherwise. Then*
$$\|M_S(\eta)\|_{\mathrm{op}} \;\le\; \frac{2\sqrt{23}}{\sqrt{D}}.$$

**Proof.**
Let $\vec{E}'(S)$ be an orientation of $H_S = (S, E'(S))$ with $\deg^+_{H_S}(u) \le 23$ for all $u \in S$ (Lemma 4(3)). For any vector $f \in \mathbb{R}^S$, setting $\beta := (23 / D)^{1/4}$ and applying AM–GM gives
$$\begin{aligned}
\bigl|f^T M_S(\eta) f\bigr|
&= \left|2 \sum_{(u \to v) \in \vec{E}'(S)} \eta_{\{u, v\}} \frac{f_u f_v}{\sqrt{d_u d_v}}\right|
\;\le\; \sum_{(u \to v) \in \vec{E}'(S)} 2 \left(\frac{|f_u|}{\beta \sqrt{d_u}}\right)\left(\frac{\beta |f_v|}{\sqrt{d_v}}\right) \\
&\le\; \sum_{(u \to v) \in \vec{E}'(S)} \left(\frac{f_u^2}{\beta^2 d_u} + \frac{\beta^2 f_v^2}{d_v}\right).
\end{aligned}$$
In the first sum, each $u \in S$ is the tail of at most $\deg^+_{H_S}(u) \le 23$ directed edges and satisfies $d_u \ge D$. In the second sum, each $v \in S$ is the head of at most $\deg_{H_S}(v) \le \deg_{\mathcal{H}'}(v) = d_v$ directed edges. Therefore
$$\bigl|f^T M_S(\eta) f\bigr| \;\le\; \sum_{u \in S} \frac{23}{\beta^2 D} f_u^2 + \sum_{v \in S} \beta^2 f_v^2 \;=\; \frac{2\sqrt{23}}{\sqrt{D}} \|f\|_2^2.$$
Since $M_S(\eta)$ is real symmetric, $\|M_S(\eta)\|_{\mathrm{op}} = \sup_{\|f\|_2 = 1} |f^T M_S(\eta) f| \le 2\sqrt{23 / D}$. $\square$

---

### Lemma 6 (Parity-walk operator lift)

*Assume the conclusion of Lemma 5. Let $M(\sigma) \in \mathbb{R}^{V' \times V'}$ be the symmetric random matrix with $M(\sigma)_{u, v} = a_{\{u, v\}} \sigma_{\{u, v\}}$ for $\{u, v\} \in E'$ and $0$ otherwise, where $(\sigma_e)_{e \in E'}$ are independent uniform Rademacher variables on $\{\pm 1\}$. Then for every $r \in V'$,*
$$\mathbb{E}_\sigma\bigl[(M(\sigma)^{2p})_{r, r}\bigr] \;\le\; \left(\frac{2 + 2\sqrt{23}}{\sqrt{D}}\right)^{2p}.$$

**Proof.**
Fix a root $r \in V'$. For any edge set $F \subseteq E'$, let $V(F) \subseteq V'$ denote the set of vertices incident to at least one edge of $F$, and let $\partial F \subseteq V'$ denote the set of vertices of odd degree in the graph $(V', F)$. Define the finite state space
$$\mathcal{S}_r := \bigl\{(v, F) : v \in V',\; F \subseteq E',\; |F| \le p,\; \partial F = \{r\} \triangle \{v\}\bigr\},$$
where $\triangle$ denotes symmetric difference (so $\partial F = \emptyset$ if $v = r$, and $\partial F = \{r, v\}$ if $v \ne r$). Define a linear operator $K$ on $\ell^2(\mathcal{S}_r)$ by setting
$$K_{(u, F'),\; (v, F)} := \begin{cases} a_e & \text{if } e = \{u, v\} \in E' \text{ and } F' = F \triangle \{e\}, \\ 0 & \text{otherwise.} \end{cases}$$
Because $F' = F \triangle \{e\} \iff F = F' \triangle \{e\}$, the matrix $K$ is real symmetric. Put $\omega := (r, \emptyset) \in \mathcal{S}_r$.

**Step 1 (Exact walk-lifting identity).** Expanding $(M(\sigma)^{2p})_{r, r}$ and averaging over the independent uniform signs $\sigma_e$, a closed walk $w = (v_0, v_1, \dots, v_{2p})$ in $\mathcal{H}'$ with $v_0 = v_{2p} = r$ survives with sign expectation $1$ if every edge is traversed an even number of times (*even walk*), and has expectation $0$ otherwise:
$$\mathbb{E}_\sigma\bigl[(M(\sigma)^{2p})_{r, r}\bigr] = \sum_{\substack{w = (v_0, \dots, v_{2p}) \\ v_0 = v_{2p} = r,\; w \text{ even}}} \prod_{t=1}^{2p} a_{\{v_{t-1}, v_t\}}.$$
Given any even closed walk $w = (v_0, \dots, v_{2p})$ from $r$ to $r$, define $F_t \subseteq E'$ ($0 \le t \le 2p$) to be the set of edges traversed an odd number of times in the first $t$ steps. Then $F_0 = F_{2p} = \emptyset$ and $F_t = F_{t-1} \triangle \{\{v_{t-1}, v_t\}\}$. Since toggling $\{v_{t-1}, v_t\}$ toggles the degree parity at $v_{t-1}$ and $v_t$, induction on $t$ gives $\partial F_t = \{r\} \triangle \{v_t\}$. Moreover, every edge $e \in F_t$ must appear at least once in steps $1, \dots, t$ (so $|F_t| \le t$) and, since $e \notin F_{2p} = \emptyset$, at least once in steps $t + 1, \dots, 2p$ (so $|F_t| \le 2p - t$); thus $|F_t| \le \min(t, 2p - t) \le p$. Hence $((v_0, F_0), \dots, (v_{2p}, F_{2p}))$ is a length-$2p$ walk from $\omega$ to $\omega$ in $K$ with the same weight product. Conversely, every length-$2p$ walk from $\omega$ to $\omega$ in $K$ projects to an even closed walk from $r$ to $r$ in $\mathcal{H}'$, because $F_{2p} = \emptyset$ guarantees that every edge is toggled an even number of times, and $F_t$ is uniquely determined by $(v_0, \dots, v_t)$. This bijection yields
$$\mathbb{E}_\sigma\bigl[(M(\sigma)^{2p})_{r, r}\bigr] \;=\; (K^{2p})_{\omega, \omega} \;=\; \|K^p e_\omega\|_2^2 \;\le\; \|K\|_{\mathrm{op}}^{2p}.$$

**Step 2 (Vertex-set decomposition of $K$).** For each state $(v, F) \in \mathcal{S}_r$, define its vertex set $S(v, F) := \{r, v\} \cup V(F) \subseteq V'$. We claim that
$$|S(v, F)| \;\le\; |F| + 1 \;\le\; p + 1.$$
Indeed:
- If $v = r$, then $\partial F = \emptyset$, so every vertex in $V(F)$ has degree at least $2$ in $(V', F)$; hence $2|F| = \sum_{u \in V(F)} \deg_F(u) \ge 2|V(F)|$, giving $|V(F)| \le |F|$ and $|S(v, F)| \le |V(F)| + 1 \le |F| + 1$.
- If $v \ne r$, then $\partial F = \{r, v\}$, so $r, v$ have odd (hence $\ge 1$) degree in $F$, which implies $r, v \in V(F)$ and $S(v, F) = V(F)$, while every vertex in $V(F) \setminus \{r, v\}$ has positive even (hence $\ge 2$) degree in $F$. Thus $2|F| \ge 1 + 1 + 2(|V(F)| - 2) = 2|S(v, F)| - 2$, giving $|S(v, F)| \le |F| + 1$.

Now consider any nonzero transition $(v, F) \to (u, F')$ of $K$, where $e = \{v, u\} \in E'$ and $F' = F \triangle \{e\}$. Put $S = S(v, F)$ and $S' = S(u, F')$.
- If $e \notin F$ ($F' = F \cup \{e\}$), then $V(F') = V(F) \cup \{v, u\}$, so $S' = S \cup \{u\}$. Thus either $u \notin S$ (and $|S'| = |S| + 1$), or $u \in S$ (and $S' = S$).
- If $e \in F$ ($F' = F \setminus \{e\}$), applying the previous case to the reversed transition $(u, F') \to (v, F)$ gives $S = S' \cup \{v\}$, so either $v \notin S'$ (and $|S'| = |S| - 1$), or $v \in S'$ (and $S' = S$).

Let $T$ be the operator on $\ell^2(\mathcal{S}_r)$ retaining only transitions with $|S'| = |S| + 1$ (destination $(u, F')$ as row index, source $(v, F)$ as column index). Then $T^T$ retains precisely the transitions with $|S'| = |S| - 1$, and $K - T - T^T$ retains precisely the transitions with $S' = S$, decomposing into a direct sum $\bigoplus_S K_S$ over vertex sets $S \subseteq V'$ with $r \in S$ and $|S| \le p + 1$:
$$K \;=\; T + T^T + \bigoplus_S K_S.$$

**Step 3 (Bounding $\|T\|_{\mathrm{op}}$).** If $T_{(u, F'),\; (v, F)} \ne 0$, then $F' = F \cup \{\{v, u\}\}$ with $u \notin S(v, F) = \{r, v\} \cup V(F)$. Since $u \notin V(F)$, the edge $e = \{v, u\}$ is the *unique* edge of $F'$ incident to $u$. Consequently, $(u, F')$ uniquely determines $e$, hence uniquely determines its other endpoint $v$ and $F = F' \setminus \{e\}$. Therefore every row of $T$ has at most one nonzero entry! It follows that the columns of $T$ are pairwise orthogonal ($T^T T$ is diagonal), so $\|T\|_{\mathrm{op}}^2 = \|T^T T\|_{\mathrm{op}}$ equals the maximum squared column norm of $T$:
$$\|T\|_{\mathrm{op}}^2 \;\le\; \max_{(v, F) \in \mathcal{S}_r} \sum_{u \in N_{\mathcal{H}'}(v)} a_{\{v, u\}}^2 \;=\; \max_{v \in V'} \sum_{u \in N_{\mathcal{H}'}(v)} \frac{1}{d_v d_u} \;\le\; \max_{v \in V'} \frac{d_v}{d_v \cdot D} \;=\; \frac{1}{D}.$$
Hence $\|T\|_{\mathrm{op}} = \|T^T\|_{\mathrm{op}} \le 1/\sqrt{D}$.

**Step 4 (Bounding $\|K_S\|_{\mathrm{op}}$ via Walsh compression).** Fix a vertex set $S \subseteq V'$ with $r \in S$ and $|S| \le p + 1$, and let $\mathcal{S}_r^{(S)} := \{(v, F) \in \mathcal{S}_r : S(v, F) = S\}$. Note that every $(v, F) \in \mathcal{S}_r^{(S)}$ satisfies $v \in S$ and $F \subseteq E'(S)$ (since every edge in $F$ has both endpoints in $V(F) \subseteq S$). Let $\Omega_S := \{\pm 1\}^{E'(S)}$ equipped with the uniform probability measure, and consider the finite-dimensional Hilbert space $\mathcal{H}_S := L^2(\Omega_S; \mathbb{R}^S)$ with inner product $\langle f, g \rangle = \mathbb{E}_{\eta \sim \Omega_S}[f(\eta)^T g(\eta)]$.

Define the linear map $\iota : \ell^2(\mathcal{S}_r^{(S)}) \to \mathcal{H}_S$ by $\iota(\delta_{(v, F)})(\eta) := e_v \chi_F(\eta)$, where $e_v \in \mathbb{R}^S$ is the $v$-th standard basis vector and $\chi_F(\eta) := \prod_{e \in F} \eta_e$. By character orthogonality on $\Omega_S$,
$$\langle \iota(\delta_{(u, F')}),\; \iota(\delta_{(v, F)}) \rangle_{\mathcal{H}_S} = (e_u^T e_v) \, \mathbb{E}_\eta[\chi_{F'}(\eta) \chi_F(\eta)] = \mathbf{1}[u = v]\,\mathbf{1}[F' = F],$$
so $\iota$ is an isometry ($\|\iota\|_{\mathrm{op}} = \|\iota^*\|_{\mathrm{op}} = 1$). Let $\mathcal{M}_S : \mathcal{H}_S \to \mathcal{H}_S$ be the pointwise multiplication operator $(\mathcal{M}_S f)(\eta) := M_S(\eta) f(\eta)$. For any $(u, F'), (v, F) \in \mathcal{S}_r^{(S)}$,
$$\langle \iota(\delta_{(u, F')}),\; \mathcal{M}_S \, \iota(\delta_{(v, F)}) \rangle_{\mathcal{H}_S} = \mathbb{E}_\eta\bigl[\chi_{F'}(\eta)\,(M_S(\eta))_{u, v}\,\chi_F(\eta)\bigr] = \begin{cases} a_e \, \mathbf{1}[F' = F \triangle \{e\}] & \text{if } e = \{u, v\} \in E'(S), \\ 0 & \text{otherwise,} \end{cases}$$
which equals $(K_S)_{(u, F'),\; (v, F)}$. Thus $K_S = \iota^* \mathcal{M}_S \iota$. By Lemma 5, for every $f \in \mathcal{H}_S$,
$$\|\mathcal{M}_S f\|_{\mathcal{H}_S}^2 = \mathbb{E}_\eta\bigl[\|M_S(\eta) f(\eta)\|_2^2\bigr] \;\le\; \left(\max_{\eta \in \Omega_S} \|M_S(\eta)\|_{\mathrm{op}}^2\right) \mathbb{E}_\eta\bigl[\|f(\eta)\|_2^2\bigr] \;\le\; \frac{4 \cdot 23}{D} \|f\|_{\mathcal{H}_S}^2,$$
so $\|K_S\|_{\mathrm{op}} \le \|\mathcal{M}_S\|_{\mathrm{op}} \le 2\sqrt{23 / D}$.

**Step 5 (Conclusion).** Since the blocks $K_S$ act on pairwise orthogonal subspaces of $\ell^2(\mathcal{S}_r)$,
$$\|K\|_{\mathrm{op}} \;\le\; \|T\|_{\mathrm{op}} + \|T^T\|_{\mathrm{op}} + \max_S \|K_S\|_{\mathrm{op}} \;\le\; \frac{2 + 2\sqrt{23}}{\sqrt{D}}.$$
Combining this with Step 1 yields $\mathbb{E}_\sigma[(M(\sigma)^{2p})_{r, r}] \le \|K\|_{\mathrm{op}}^{2p} \le \bigl((2 + 2\sqrt{23}) / \sqrt{D}\bigr)^{2p}$. $\square$

---

### Completion of the Proof of Theorem 1

Let $n \ge 2$, $m \ge 6417 n$, $D = \lfloor (m - 17 n)/(4n) \rfloor \ge 1600$, $p = \lceil \frac{\ln n}{2 \ln(\sqrt{D}/24)} \rceil \ge 1$, and $K_0 = 12(p + 1)$. Suppose for contradiction that $\operatorname{bias}(G) < 2^{-(K_0 + 1)} = 2^{-(12 p + 13)}$.

Note that $K_0 + 1 \ge 25$, so $2^{-(K_0 + 1)} \le 2^{-25} < \frac{1}{512}$. Therefore Lemma 3 applies and produces a nonempty core simple graph $\mathcal{H}' = (V', E')$ with $1 \le |V'| \le n$ and $d_v = \deg_{\mathcal{H}'}(v) \ge D$ for all $v \in V'$, together with problematic outputs $g_{i(e)}$ and signs $s_e$ ($e \in E'$) such that $Z_e(x) = s_e G_{i(e)}(x)$ satisfies $\mathbb{E}_x[Z_e(x) X_u X_v] = \frac{1}{2}$ for every $e = \{u, v\} \in E'$. Moreover, Lemmas 4, 5, and 6 all hold.

Define the real symmetric matrix $M(x) \in \mathbb{R}^{V' \times V'}$ by $M(x)_{u, v} := a_{\{u, v\}} Z_{\{u, v\}}(x)$ for $\{u, v\} \in E'$ and $0$ otherwise.

1. **Lower bound on $\mathbb{E}_x[\operatorname{Tr}(M(x)^{2p})]$.** For each $x \in \{0, 1\}^n$, define the vector $w(x) \in \mathbb{R}^{V'}$ by $w_v(x) := \sqrt{d_v}\, X_v$. Then $\|w(x)\|_2^2 = \sum_{v \in V'} d_v = 2 |E'| > 0$, and
   $$w(x)^T M(x) w(x) = 2 \sum_{e = \{u, v\} \in E'} \sqrt{d_u} X_u \cdot \frac{Z_e(x)}{\sqrt{d_u d_v}} \cdot \sqrt{d_v} X_v = 2 \sum_{e = \{u, v\} \in E'} Z_e(x) X_u X_v,$$
   so $\mathbb{E}_x[w(x)^T M(x) w(x)] = 2 \cdot |E'| \cdot \frac{1}{2} = |E'|$. Since $M(x)$ is real symmetric, its spectral norm satisfies $\|M(x)\|_{\mathrm{op}} \ge |w(x)^T M(x) w(x)| / \|w(x)\|_2^2$, and every eigenvalue of $M(x)$ is real, so $\operatorname{Tr}(M(x)^{2p}) \ge \|M(x)\|_{\mathrm{op}}^{2p} \ge \bigl(w(x)^T M(x) w(x) / (2|E'|)\bigr)^{2p}$. By Jensen's inequality (convexity of $t \mapsto t^{2p}$ on $\mathbb{R}$),
   $$\mathbb{E}_x\bigl[\operatorname{Tr}(M(x)^{2p})\bigr] \;\ge\; \left(\mathbb{E}_x\!\left[\frac{w(x)^T M(x) w(x)}{2 |E'|}\right]\right)^{2p} \;=\; \left(\frac{1}{2}\right)^{2p}.$$

2. **Exact trace equality.** Expanding $\operatorname{Tr}(M(x)^{2p})$ over all closed walks $w = (v_0, v_1, \dots, v_{2p} = v_0)$ of length $2p$ in $\mathcal{H}'$:
   $$\mathbb{E}_x\bigl[\operatorname{Tr}(M(x)^{2p})\bigr] = \sum_{\text{closed walks } w} \left(\prod_{t=1}^{2p} a_{\{v_{t-1}, v_t\}}\right) \mathbb{E}_x\!\left[\prod_{t=1}^{2p} Z_{\{v_{t-1}, v_t\}}(x)\right].$$
   Since $Z_e(x)^2 = 1$, for each walk $w$ the product $\prod_{t=1}^{2p} Z_{\{v_{t-1}, v_t\}}(x)$ equals $\prod_{e \in O(w)} Z_e(x)$, where $O(w) \subseteq E'$ is the set of edges traversed an odd number of times by $w$. Notice $|O(w)| \le 2p < 12(p + 1) = K_0$. By Lemma 4(1), $\mathbb{E}_x[\prod_{e \in O(w)} Z_e(x)] = \mathbf{1}[O(w) = \emptyset] = \mathbb{E}_\sigma[\prod_{t=1}^{2p} \sigma_{\{v_{t-1}, v_t\}}]$ for independent uniform Rademacher $\sigma \in \{\pm 1\}^{E'}$. Therefore
   $$\mathbb{E}_x\bigl[\operatorname{Tr}(M(x)^{2p})\bigr] \;=\; \mathbb{E}_\sigma\bigl[\operatorname{Tr}(M(\sigma)^{2p})\bigr].$$

3. **Upper bound and contradiction.** Summing Lemma 6 over all $|V'| \le n$ roots $r \in V'$ gives
   $$\left(\frac{1}{2}\right)^{2p} \;\le\; \mathbb{E}_x\bigl[\operatorname{Tr}(M(x)^{2p})\bigr] \;=\; \mathbb{E}_\sigma\bigl[\operatorname{Tr}(M(\sigma)^{2p})\bigr] \;\le\; n \left(\frac{2 + 2\sqrt{23}}{\sqrt{D}}\right)^{2p}.$$
   Taking $2p$-th roots yields
   $$\frac{1}{2} \;\le\; n^{\frac{1}{2p}} \cdot \frac{2 + 2\sqrt{23}}{\sqrt{D}}.$$
   By the definition of $p$, $2p \ge \frac{\ln n}{\ln(\sqrt{D}/24)}$, so $n^{\frac{1}{2p}} \le \frac{\sqrt{D}}{24}$. Moreover, since $23 < 25$, we have $2 + 2\sqrt{23} < 12$. Hence
   $$\frac{1}{2} \;\le\; n^{\frac{1}{2p}} \cdot \frac{2 + 2\sqrt{23}}{\sqrt{D}} \;<\; \frac{\sqrt{D}}{24} \cdot \frac{12}{\sqrt{D}} \;=\; \frac{1}{2},$$
   a contradiction.

Finally, inspect which step could fail if we only examine subsets $S \subseteq [m]$:
- Unbalanced outputs give $|S| = 1$ with bias $\ge 1/16$;
- More than $n$ affine outputs give a nonempty $S$ with $\bigoplus_{i \in S} g_i$ constant (bias $1/2$);
- More than $16 n$ balanced $1$-correlated outputs or $> 4$ parallel problematic outputs give $|S| = 2$ with bias $\ge 1/512$;
- Otherwise, failure of $K_0$-wise independence on $E'$ yields a nonempty subset $F \subseteq E'$ with $S := \{i(e) : e \in F\} \subseteq [m]$, $|S| = |F| \le K_0 = 12(p + 1)$, and $\operatorname{bias}(G, S) \ge 2^{-(12 p + 13)}$ (by Lemma 1(2) and Lemma 2(1)).

This completes the proof of Theorem 1 and Corollary 2. $\square$

---

## Verification & Status Note

- **Label:** `written proof, internally audited` (`verify.py`, independent `notes/check-121-verify.py`, blind Pro audit `AUDIT.md`, and Gate 3 novelty `notes/novelty-gate3.md`; exhaustive check of all $65{,}536$ $4$-bit Boolean functions for Lemmas 1–2, exact rational arithmetic check of the parity-walk operator-lift identity $\mathbb{E}_\sigma[(M(\sigma)^{2p})_{rr}] = (K^{2p})_{\omega, \omega}$ and decomposition $K = T + T^T + \bigoplus_S K_S$ on diverse test graphs including irregular/bipartite graphs and disconnected odd-edge sets $F$, and numerical/exact verification of all constants in Theorem 1 and Lemmas 3–6). Not yet externally peer-reviewed or formalized in Lean.
- **Method attribution:** The parity-walk state-space lift in Lemma 6 is adapted from L. Chen, E. R. van Dam, and C. Bu (*J. Combin. Theory Ser. A* 207, 2024) and Y. Fang (*Dimension-free spectral norm bound for weighted Rademacher matrices*, Nov 2026), motivated by R. Latała (*Trans. Amer. Math. Soc.* 379, 2026); the proof above is entirely self-contained because the local $23$-degeneracy spectral bound (Lemma 5) bounds $\|M_S(\eta)\|_{\mathrm{op}}$ uniformly over all signings $\eta$, directly controlling each Walsh compression block $K_S$ without hypercontractivity or net arguments.
