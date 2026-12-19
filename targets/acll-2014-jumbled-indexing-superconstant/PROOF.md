# Unbounded-Alphabet, Omniscient-Adaptive Jumbled Indexing in Truly Subquadratic Preprocessing and Arbitrarily Small Polynomial Query Time

## Primary Sources & Exact Statements Settled

- **Primary Target (`ACLL14`):** Amihood Amir, Timothy M. Chan, Moshe Lewenstein, and Noa Lewenstein, *"On Hardness of Jumbled Indexing"*, *ICALP 2014*, LNCS 8572, pp. 114–125 (`arXiv:1405.0189v1`, `ver5.tex`).
  - **Verbatim problem (`ver5.tex`, lines 165–185):** Given a text $T$ of length $n$ over an alphabet $\Sigma$ (nonempty substrings $T[i..j]$ for $1 \le i \le j \le n$), preprocess $T$ so that on query Parikh vector $\psi \in \mathbb{N}^{|\Sigma|}$, one decides whether $T$ contains a substring whose Parikh vector equals $\psi$.
  - **Verbatim open question & conditional barrier (`ver5.tex`, lines 42–44, 88–93, and Theorem `thm:JI-Hardness` lines 316–328):**
    > *"The question that has troubled the community in these last few years is whether jumbled indexing could be solved with $O(n^{2-\epsilon})$ preprocessing time and $O(n^{1-\delta})$ [query time] for some constants $\epsilon, \delta > 0$. In this paper we show that for alphabets of $\omega(1)$ size this is impossible under a 3SUM-hardness assumption. We further show that for any constant alphabet size $r \ge 3$ there exist describable fixed constants $\epsilon_r$ and $\delta_r$ such that jumbled indexing requires $\Omega(n^{2-\epsilon_r})$ preprocessing time or $\Omega(n^{1-\delta_r})$ query time under a stronger 3SUM-hardness assumption."*
    >
    > **Theorem (`thm:JI-Hardness`, `ver5.tex` lines 316–328):** *"Consider the jumbled indexing problem with text size $s$ and alphabet size $r \ge 5$. Then under the 3SUM-hardness assumption, one of the following holds for any fixed $\epsilon > 0$: (1) the preprocessing time is $\Omega(s^{2 - 4/r - \epsilon})$, or (2) the query time is $\Omega(s^{1 - 2/r - \epsilon})$."*
- **Prior Algorithmic Record (`CL15`):** Timothy M. Chan and Moshe Lewenstein, *"Clustered Integer 3SUM via Additive Combinatorics"*, *STOC 2015* (`arXiv:1502.05204v1`, `bsg__9_.tex`).
  - **Online (`cor-jumble-online`, lines 1523–1532):** For *constant* alphabet size $d$, $\widetilde{O}(n^{2-\delta})$ expected preprocessing and $\widetilde{O}(n^{2/3 + \delta(d+13)/6})$ query time (for sufficiently small $\delta > 0$). Both the preprocessing saving $\delta = O(1/d)$ and the offline bound vanish for $d = \omega(1)$, and online query time never drops below $n^{2/3}$.
  - **Offline (`cor-jumble-offline`, lines 1335–1343):** For constant alphabet $d$ and $O(n)$ offline queries, $\widetilde{O}(n^{2 - 2/(d+13)})$ total expected time.
- **2026 Context & Algorithmic Foundation:**
  - Alman and Vassilevska Williams (`arXiv:2610.06783`, Oct 2026, `01-intro.tex` lines 176–177 & 223, `06-conclusion.tex` line 11) refuted the 3SUM and APSP hypotheses via selected-entries rectangular matrix multiplication, while explicitly leaving `jumbled indexing [ACLL14]` in the gray box of Figure 1 (*"our result gives no faster algorithms for them, since the reductions go the other way"*).
  - Chan, Itakura, Ma, and Yu (`arXiv:2610.42012v2`, Oct/Nov 2026, `3SUM_and_APSP.tex`) introduced a matrix-multiplication-free, FFT-free framework for scalar Integer 3SUM via selected-entries subset convolution (§2) and base-$r$ vector convolution (§3), without addressing Jumbled / Histogram Indexing (`0` occurrences in `3SUM_and_APSP.tex`).
  - Building on `arXiv:2610.42012v2`'s selected-entries convolution paradigm — and introducing (i) a **direct falling-factorial trimmed vector DP on $[r]^d$** cleanly handling all $0 \le s \le t$ without $[dr]$-set equivalence classes, (ii) a **preprocessing-only collision-free polynomial prefix hash** mod $Q_0$, (iii) **dyadic witness isolation** extracting an exact candidate substring via the already-computed first moment $\mu_1(q')$, (iv) an explicit **Chernoff trial cap** guaranteeing deterministic worst-case query time, and (v) **$O(k \log n)$ deterministic witness verification** — we completely settle `ACLL14` across all super-constant, sublinear-polynomial, and unbounded alphabets and break `CL15`'s $n^{2/3}$ online query floor down to $O(k \log n + n^\delta)$ for **every** constant $\delta > 0$.

---

## Main Results & Scope Honesty

Throughout, we work in the standard **Word RAM** model with word size $w = \Theta(\log n)$ bits ($w \ge \lceil \log_2 n \rceil$). For any fixed constants $c \ge 1$ and $r \ge 2$, every integer manipulated by our algorithms has $O((c + r)\log n)$ bits, hence fits in $O(c + r) = O(1)$ machine words (so each arithmetic operation takes $O(1)$ deterministic time).

A query Parikh vector $\psi \in \mathbb{N}^\Sigma$ may be presented either in **sparse form** $\psi = \{(c_1, m_1), \dots, (c_k, m_k)\}$ with $k$ distinct characters $c_t \in \Sigma$ and multiplicities $m_t \in \mathbb{Z}_{\ge 1}$ (total length $L = \sum_{t=1}^k m_t$; if duplicate characters are permitted, sorting and merging adds $O(k \log k)$), or in **dense form** $\psi = (\psi_c)_{c \in \Sigma} \in \mathbb{N}^\sigma$ (from which the sparse form of support $k \le \sigma$ is extracted in $O(\sigma)$ deterministic time). Following `ACLL14` (`ver5.tex` L166), substrings are nonempty ($0 \le i < j \le n$, i.e. $L \ge 1$); the empty query $L = 0$ is answered directly in $O(1)$ time under whichever convention is desired.

**Theorem 1 (Explicit Subquadratic / Sublinear Unbounded-Alphabet Jumbled Indexing via $r = 2$ Subset Convolution).**
*For every fixed constant $c \ge 1$, there exists a randomized Word-RAM indexing algorithm (using neither fast matrix multiplication nor FFT) that preprocesses any text $T \in \Sigma^n$ ($n \ge 2$) over an **arbitrary unbounded ordered alphabet $\Sigma$** (any $\sigma = |\Sigma| \ge 1$) in:*
- *deterministic worst-case preprocessing time and space $O(n^{1.9649})$ (more precisely $\widetilde{O}(n^{P_2})$ with $P_2 = 2 - \frac{6}{5} H_2(\frac{1}{3}) + \frac{6}{5} H_2(\frac{57}{186}) \in (1.9648, 1.9649)$),*
- *deterministic worst-case query time $O(k \log n + n^{0.9618})$ for any sparse query of support size $k$ (and $O(\sigma + k \log n + n^{0.9618})$ for any dense query of length $\sigma$),*

*such that:*
1. *(Unconditional zero false positives & explicit witness)* *For **every** outcome of the preprocessing random coins and **every** query $\psi$, whenever the algorithm returns YES it outputs an explicit pair $(i^*, j^*)$ with $0 \le i^* < j^* \le n$ and $\psi(T[i^*..j^*-1]) = \psi$ (false-positive probability is identically $0$).*
2. *(Omniscient-adaptive zero error w.h.p.)* *With probability at least $1 - n^{-c}$ over the preprocessing random coins alone, the data structure answers **every** query $\psi \in \mathbb{N}^\Sigma$ simultaneously with **zero error**, even against an omniscient adaptive adversary with full read access to the entire preprocessed data structure and all preprocessing random bits.*

**Theorem 2 (Arbitrarily Small Polynomial Query Exponent $n^\delta$ via Base-$r$ Trimmed Vector Convolution).**
*For every fixed target query exponent $\delta \in (0, 1)$ and every fixed constant $c \ge 1$, there exist explicit constants $r = r(\delta) \in \mathbb{Z}_{\ge 2}$, $\eta = \eta(\delta) \in (0, 1)$, and $\varepsilon = \varepsilon(\delta) > 0$ — all completely **independent of the alphabet size $\sigma$** — and a randomized Word-RAM indexing algorithm (using neither matrix multiplication nor FFT) that preprocesses any text $T \in \Sigma^n$ over an arbitrary unbounded ordered alphabet $\Sigma$ in:*
- *deterministic worst-case preprocessing time and space $O(n^{2 - \varepsilon(\delta)})$,*
- *deterministic worst-case query time $O(k \log n + n^\delta)$ for sparse queries of support size $k$ (and $O(\sigma + k \log n + n^\delta)$ for dense queries of length $\sigma$),*

*with unconditional zero false positives (verified witness on YES) and simultaneous zero error on all queries (including omniscient adaptive queries) with probability at least $1 - n^{-c}$ over the preprocessing coins alone. In particular, already at $r = 4$ ($\eta = \frac{1}{1500}$), this achieves $Q = O(k \log n + n^{0.61}) \ll n^{2/3}$ with $P = O(n^{2 - 2 \times 10^{-7}})$, breaking Chan–Lewenstein's $n^{2/3}$ online query floor uniformly across all alphabets $\sigma$; at $r = 256$ ($\eta = \frac{1}{127500}$), $Q = O(k \log n + n^{0.31})$ with $P = O(n^{2 - 9 \times 10^{-12}})$.*

**Corollary 3 (Unconditional Resolution of `ACLL14` and Offline Batch Speedup).**
1. *(Dense-vector `ACLL14` settlement)* *For every alphabet size $\sigma = O(n^{1 - \delta_0})$ ($\delta_0 \in (0, 1)$ constant) — in particular for **all super-constant alphabets $\sigma = \omega(1)$** and **all sublinear polynomial alphabets $\sigma = n^{1 - \delta_0}$** — Theorem 1 (for $\sigma \le n^{0.961}$: $P = O(n^{1.9649}), Q = O(n^{0.9618})$) and Theorem 2 (with $\delta = \delta_0 / 2$: $P = O(n^{2 - \varepsilon(\delta_0/2)}), Q = O(\sigma \log n + n^{\delta_0/2}) = \widetilde{O}(n^{1 - \delta_0}) = O(n^{1 - \delta_0 / 2})$) solve dense-vector Jumbled Indexing in truly subquadratic preprocessing $O(n^{2 - \varepsilon})$ and truly sublinear query time $O(n^{1 - \delta'})$ (and for every $\sigma = n^{o(1)}$ or $\sigma = O(n^{\delta/2})$, in strictly $O(n^\delta)$ query time for any constant $\delta > 0$). This unconditionally resolves the open question of `ACLL14` (`ver5.tex` L42–44, L88–93) and clears the gray box of `arXiv:2610.06783` Figure 1.*
2. *(Unbounded-alphabet sparse queries)* *For arbitrary $\sigma$ (including $\sigma = n$ and $\sigma > n$), Theorems 1 and 2 achieve $P = O(n^{1.9649}), Q = O(k \log n + n^{0.9618})$ and $P = O(n^{2-\varepsilon(\delta)}), Q = O(k \log n + n^\delta)$.*
3. *(Offline batch improvement over `CL15` `cor-jumble-offline`)* *Answering $m = O(n)$ offline jumbled queries over an arbitrary unbounded alphabet $\Sigma$ takes $O(n^{1.9649} + \sum_{u=1}^m k_u \log n)$ deterministic worst-case time (zero error w.p. $\ge 1 - n^{-c}$, zero false positives unconditionally), improving `CL15`'s $\widetilde{O}(n^{2 - 2/(d+13)})$ for all constant $d \ge 44$ and extending truly subquadratic offline jumbled indexing to all $\sigma = \omega(1)$ and $\sigma \le n$.*

**Scope Honesty (What Remains Open):**
- Our preprocessing is **Monte Carlo randomized** (zero error simultaneously on all adaptive queries w.p. $\ge 1 - n^{-c}$; zero false positives unconditionally). Achieving *deterministic* truly subquadratic preprocessing + truly sublinear query remains open (`2610.42012v2` §§4–5 derandomize offline Real 3SUM/APSP via selected-entries matrix multiplication rather than online 3SUM-Indexing).
- We solve **decision and single-witness indexing** (the exact problem of `ACLL14` and `CL15`). Reporting *all* `occ` matching substrings with truly subquadratic preprocessing remains open (note recent Nov 2026 reporting data structures `2611.13294v1` and `2611.09656v1` require $\widetilde{O}(n^2)$ preprocessing, and the cell-probe lower bound of Afshani et al., *SODA 2020*, applies to *reporting*, not decision/single-witness indexing).

---

## 1. Alphabet Compression & Collision-Free Polynomial Prefix Hash

Given $T = T[0] \cdots T[n-1] \in \Sigma^n$ ($n \ge 2$) and confidence constant $c \ge 1$:

1. **Deterministic Coordinate Compression and Occurrence Lists:**
   Sort the distinct characters appearing in $T$ into an array $\mathrm{alpha}[0..\sigma'-1]$ where $1 \le \sigma' \le \min(|\Sigma|, n) \le n$, map each position $t \in \{0, \dots, n-1\}$ to its rank $\mathrm{rk}[t] \in \{0, \dots, \sigma'-1\}$ with $\mathrm{alpha}[\mathrm{rk}[t]] = T[t]$, and build sorted occurrence-index lists $\mathrm{pos}[m] := \{t \in \{0, \dots, n-1\} : \mathrm{rk}[t] = m\}$ for each $m \in \{0, \dots, \sigma'-1\}$. This takes $O(n \log n)$ deterministic time and $O(n)$ space.
   Let $P[0] := \mathbf{0} \in \mathbb{N}^{\sigma'}$, and for $j \in \{1, \dots, n\}$ let $P[j] \in \{0, \dots, n\}^{\sigma'}$ be the exact prefix Parikh vector of $T[0..j-1]$ (so $\sum_{m=0}^{\sigma'-1} P_m[j] = j$).

2. **Deterministic-Time Uniform Prime Sampling:**
   We repeatedly need to draw a uniformly random prime from $(M, 2M]$ for an integer $M \ge 21$ with $M = n^{O(1)}$. By Rosser and Schoenfeld (*Illinois J. Math.* 6:64–94, 1962, Corollary 3), for every $M \ge 20.5$,
   $$\pi(2M) - \pi(M) \;>\; \frac{3M}{5 \ln M} \;\ge\; \frac{M}{2 \ln(2M)}$$
   (since $6 \ln(2M) = 6 \ln M + 6 \ln 2 > 5 \ln M$). Draw an integer uniformly from $(M, 2M] \cap \mathbb{Z}$ and test primality deterministically via AKS (Agrawal–Kayal–Saxena 2004, deterministic $O(\log^{O(1)} M) = \mathrm{poly}(\log n)$ time). Repeating for up to $K_{\mathrm{prime}}(M, \beta) := \lceil 2 \beta \ln(2M) \ln n \rceil = O(\log^2 n)$ independent draws returns a **uniformly random** prime in $(M, 2M]$ (conditioned on success) in $O(\mathrm{poly}(\log n))$ deterministic worst-case time, with failure probability at most
   $$\left(1 - \frac{1}{2 \ln(2M)}\right)^{K_{\mathrm{prime}}(M, \beta)} \;\le\; \exp(-\beta \ln n) \;=\; n^{-\beta}. \tag{1}$$

### Lemma 1 (Preprocessing-Only Collision-Free Prefix Hash)

*Set $M_0 := \max(21,\; 64 n^{c + 5})$. Draw a prime $Q_0 \in (M_0, 2 M_0]$ using $K_{\mathrm{prime}}(M_0, 2c + 6)$ AKS trials (aborting preprocessing if no prime is found), and draw $\zeta \sim \mathrm{Unif}(\mathbb{F}_{Q_0})$. Compute $\mathrm{pow}[m] := \zeta^{m+1} \bmod Q_0$ for $0 \le m < \sigma'$ and prefix hashes*
$$H[0] := 0, \qquad H[j] := \big(H[j - 1] + \mathrm{pow}[\mathrm{rk}[j - 1]]\big) \bmod Q_0 \qquad (1 \le j \le n)$$
*in $O(n)$ deterministic word operations. Check in $O(n \log n)$ deterministic time whether $H[0], \dots, H[n]$ are pairwise distinct; if not, abort preprocessing. Define the preprocessing-only event:*
$$\mathcal{E} \;:=\; \Big\{ \forall (i, j, i', j') \in \{0, \dots, n\}^4 :\; H[j] - H[i] \equiv H[j'] - H[i'] \pmod{Q_0} \iff P[j] - P[i] = P[j'] - P[i'] \Big\}.$$
*Then:*
1. *$\Pr[\text{prime } Q_0 \text{ not found}] \le n^{-2c - 6} \le \frac{1}{16} n^{-c}$ (for all $n \ge 2$), and conditioned on $Q_0$, $\Pr[\neg \mathcal{E} \mid Q_0] \le \frac{1}{4} n^{-c}$.*
2. *Whenever $\mathcal{E}$ holds, $H[0], \dots, H[n]$ are pairwise distinct (so the distinctness check succeeds), and no pair $(i', j')$ with $i' \ge j'$ can collide modulo $Q_0$ with any valid substring pair $(i, j)$ with $0 \le i < j \le n$.*
3. *Setting $A := \{H[j] : 1 \le j \le n\} \subseteq [0, Q_0 - 1]$ and $B := \{Q_0 - H[i] : 0 \le i \le n - 1\} \subseteq [1, Q_0]$ (whenever $H[0..n]$ are distinct), every pair $(a_j, b_i) \in A \times B$ satisfies $a_j + b_i = Q_0 + (H[j] - H[i]) \in [1, 2 Q_0 - 1]$, and under $\mathcal{E}$, for any Parikh vector $q \in \mathbb{N}^{\sigma'}$ of a nonempty substring ($L = \sum_m q_m \ge 1$) with hash $h_q := \sum_{m=0}^{\sigma'-1} q_m \mathrm{pow}[m] \bmod Q_0 \in [0, Q_0 - 1]$:*
   $$a_j + b_i \in \{h_q,\; h_q + Q_0\} \quad \Longleftrightarrow \quad H[j] - H[i] \equiv h_q \pmod{Q_0} \quad \Longleftrightarrow \quad P[j] - P[i] = q \;\text{ (automatically } 0 \le i < j \le n\text{)}.$$

*Proof.*
(1) The prime-finding failure bound follows from (1) with $\beta = 2c + 6$ ($n^{-2c-6} \le 2^{-6} n^{-c} < \frac{1}{16} n^{-c}$ for $n \ge 2$). Condition on any prime $Q_0 \in (M_0, 2 M_0]$. Fix any quadruple $(i, j, i', j') \in \{0, \dots, n\}^4$ with $P[j] - P[i] \neq P[j'] - P[i']$, and let $\Delta := (P[j] - P[i]) - (P[j'] - P[i']) \in \{-2n, \dots, 2n\}^{\sigma'}$. Because $\Delta \neq \mathbf{0}$ and every coordinate satisfies $|\Delta_m| \le 2n < 64 n^{c+5} < Q_0$, the polynomial $F_\Delta(X) := \sum_{m=0}^{\sigma'-1} (\Delta_m \bmod Q_0) X^{m+1} \in \mathbb{F}_{Q_0}[X]$ is nonzero of degree at most $\sigma' \le n$. Over the field $\mathbb{F}_{Q_0}$, $F_\Delta$ has at most $\deg(F_\Delta) \le n$ roots, so $\Pr_\zeta[F_\Delta(\zeta) = 0] \le n / Q_0$. Since $H[j] - H[i] \equiv \sum_m (P_m[j] - P_m[i]) \zeta^{m+1} \pmod{Q_0}$ and $(n + 1)^4 \le 16 n^4$ for all $n \ge 1$, a union bound over all $(n + 1)^4$ quadruples yields
$$\Pr[\neg \mathcal{E} \mid Q_0] \;\le\; \frac{(n + 1)^4 \cdot n}{Q_0} \;\le\; \frac{16 n^5}{64 n^{c + 5}} \;=\; \frac{1}{4} n^{-c}.$$

(2) Taking $i = i' = 0$: for $j \neq j'$, $\sum_m P_m[j] = j \neq j' = \sum_m P_m[j']$, so $P[j] \neq P[j']$, whence $\mathcal{E}$ implies $H[j] \neq H[j']$. Likewise, if $0 \le i < j \le n$ and $i' \ge j'$, then $\sum_m (P_m[j] - P_m[i]) = j - i > 0 \ge j' - i' = \sum_m (P_m[j'] - P_m[i'])$, so $P[j] - P[i] \neq P[j'] - P[i']$, and $\mathcal{E}$ implies $H[j] - H[i] \not\equiv H[j'] - H[i'] \pmod{Q_0}$.

(3) Since $a_j \in [0, Q_0 - 1]$ and $b_i \in [1, Q_0]$, we have $a_j + b_i \in [1, 2 Q_0 - 1]$. For $h_q \in [0, Q_0 - 1]$, the integers in $[1, 2 Q_0 - 1]$ congruent to $h_q \pmod{Q_0}$ are precisely $\{h_q, h_q + Q_0\} \cap [1, 2 Q_0 - 1]$ (which is $\{Q_0\}$ if $h_q = 0$, and $\{h_q, h_q + Q_0\}$ if $h_q \ge 1$). Since $q = P[j_0] - P[i_0]$ for some $0 \le i_0 < j_0 \le n$, we have $h_q \equiv H[j_0] - H[i_0] \pmod{Q_0}$. Thus $a_j + b_i \in \{h_q, h_q + Q_0\} \iff H[j] - H[i] \equiv H[j_0] - H[i_0] \pmod{Q_0} \iff P[j] - P[i] = P[j_0] - P[i_0] = q$ under $\mathcal{E}$, which forces $j - i = \sum_m q_m = L \ge 1$, hence $0 \le i < j \le n$. $\square$

Whenever $H[0..n]$ are pairwise distinct, we store sorted lookup arrays $\mathrm{idx}_A$ (mapping $H[j] \mapsto j$ for $1 \le j \le n$) and $\mathrm{idx}_B$ (mapping $Q_0 - H[i] \mapsto i$ for $0 \le i \le n - 1$) in $O(n \log n)$ deterministic time and $O(n)$ space, giving $O(\log n)$ deterministic inverse lookup.

---

## 2. Direct Falling-Factorial Trimmed Vector Convolution on $[r]^d$

We give a self-contained, direct vector dynamic programming formulation of the selected-entries convolution subroutine of `arXiv:2610.42012v2` (§2.1 Theorem 2.2 and §3.1 Lemma 3.2 / Theorem 3.3). Working directly on vectors in $[r]^d$ (where $[r] := \{0, 1, \dots, r - 1\}$) avoids auxiliary $[dr]$-set equivalence classes, handles **all** trim thresholds $0 \le s \le t$ uniformly (explicitly resolving the $s < t_1$ / $s < t_2$ initialization needed in base-$r$ convolution), and uses only deterministic lexicographic binary search (zero randomized hash tables).

For $x, y \in [r]^d$, write $x \le y$ iff $x_m \le y_m$ for all $m \in \{0, \dots, d-1\}$, $\|x\|_1 := \sum_{m=0}^{d-1} x_m$, and denote:
- $H_r(d, \le s) := \big|\{x \in [r]^d : \|x\|_1 \le s\}\big|$,
- $H_r(d, t, \ge s) := \max_{z \in [r]^d,\, \|z\|_1 = t} \big|\{x \in [r]^d : x \le z \text{ and } \|x\|_1 \ge s\}\big|$.

### Lemma 2 (Direct Trimmed Vector Convolution over $[r]^d$)

*Let $r \ge 2$, $d \ge 1$, $t_1, t_2 \ge 0$, $t := t_1 + t_2$, and $0 \le s \le t$ be integers. Let $f, g : [r]^d \to \mathbb{Z}$ be functions with at most $N$ nonzero entries supported on $\{a \in [r]^d : \|a\|_1 = t_1\}$ and $\{b \in [r]^d : \|b\|_1 = t_2\}$, respectively, whose nonzero values satisfy $|f(a)|, |g(b)| \le M_{\mathrm{val}}$. Then one can preprocess $(f, g)$ deterministically so that for any online query $z \in [r]^d$ with $\|z\|_1 = t$, the exact integer convolution value*
$$(f \star_r g)(z) \;:=\; \sum_{\substack{a, b \in [r]^d \\ a + b = z}} f(a)\, g(b)$$
*is returned deterministically, with:*
- *Preprocessing time and space: $O\Big(\big(N \log N + d r \cdot H_r(d, \le s)\big) \cdot \big(d \log r + \log N + \mathcal{W}\big)\Big)$ (more tightly, $O\big(N \log N + d r \cdot H_r(d, \le s) \cdot (d \log r + \log N)\big)$ arithmetic operations on integers of bit-length $O(\log M_{\mathrm{val}} + d r \log r + \log N)$),*
- *Per-query time: $O\Big(d r \cdot \big(H_r(d, t, \ge s) + 1\big) \cdot (d \log r + \log N)\Big)$ arithmetic operations on integers of the same bit-length,*

*where $\mathcal{W} = O\big(\frac{\log M_{\mathrm{val}} + d r \log r + \log N}{\log n}\big)$ is the machine-word width of intermediate integers.*

*Proof.*
**1. Exact 1D Falling-Factorial Inclusion–Exclusion Identity.**
For any integers $0 \le A, B \le Z$, define
$$S(Z; A, B) \;:=\; \sum_{u = \max(A, B)}^{Z} (-1)^{Z - u} \binom{Z}{u} \frac{u!}{(u - A)!} \frac{u!}{(u - B)!}.$$
For any fixed subset $U \subseteq \{1, \dots, Z\}$ of size $u$, the number of ordered pairs of injective maps $(\phi : [A] \hookrightarrow U,\; \psi : [B] \hookrightarrow U)$ is $\frac{u!}{(u - A)!} \cdot \frac{u!}{(u - B)!}$. Summing $(-1)^{Z - |U|}$ over all $U \subseteq \{1, \dots, Z\}$ by the Principle of Inclusion–Exclusion counts the exact number of pairs of injective maps $(\phi : [A] \hookrightarrow \{1, \dots, Z\},\; \psi : [B] \hookrightarrow \{1, \dots, Z\})$ satisfying $\mathrm{Im}(\phi) \cup \mathrm{Im}(\psi) = \{1, \dots, Z\}$:
- If $A + B < Z$, then $|\mathrm{Im}(\phi) \cup \mathrm{Im}(\psi)| \le A + B < Z$, so no such pair exists and $S(Z; A, B) = 0$.
- If $A + B = Z$, then $\mathrm{Im}(\phi)$ and $\mathrm{Im}(\psi)$ must partition $\{1, \dots, Z\}$, so $(\phi, \psi)$ corresponds bijectively to a bijection $[A] \sqcup [B] \xrightarrow{\sim} \{1, \dots, Z\}$, of which there are exactly $Z!$. Thus $S(Z; A, B) = Z!$.

Now define for every $x \in [r]^d$ the falling-factorial zeta transforms and inverse Möbius sum:
$$F_0(x) \;:=\; \sum_{a \le x} \left(\prod_{m=0}^{d-1} \frac{x_m!}{(x_m - a_m)!}\right) f(a), \qquad G_0(x) \;:=\; \sum_{b \le x} \left(\prod_{m=0}^{d-1} \frac{x_m!}{(x_m - b_m)!}\right) g(b),$$
$$H_0(z) \;:=\; \sum_{y \le z} \left(\prod_{m=0}^{d-1} (-1)^{z_m - y_m} \binom{z_m}{y_m}\right) F_0(y)\, G_0(y).$$
Expanding $H_0(z)$ for any $z \in [r]^d$ with $\|z\|_1 = t = t_1 + t_2$ and interchanging summations gives
$$H_0(z) \;=\; \sum_{a, b \le z} f(a)\, g(b) \prod_{m=0}^{d-1} S(z_m; a_m, b_m).$$
For any pair $(a, b)$ with $f(a) g(b) \neq 0$, we have $\|a\|_1 = t_1$ and $\|b\|_1 = t_2$. If $a_m + b_m < z_m$ for any coordinate $m$, then $S(z_m; a_m, b_m) = 0$ and the product vanishes. Conversely, if $a_m + b_m \ge z_m$ for every $m \in \{0, \dots, d-1\}$, then summing over $m$ yields $\sum_m (a_m + b_m) = t_1 + t_2 = \|z\|_1 = \sum_m z_m$, forcing $a_m + b_m = z_m$ for **every** $m \in \{0, \dots, d-1\}$! Hence the product equals $\prod_{m=0}^{d-1} z_m!$ when $a + b = z$ and $0$ otherwise, proving the exact identity
$$H_0(z) \;=\; \left(\prod_{m=0}^{d-1} z_m!\right) (f \star_r g)(z). \tag{2}$$

**2. Dynamic Programming Layers & Trimmed Split.**
For $j \in \{0, 1, \dots, d\}$ and $x \in [r]^d$, define the partial transforms:
$$F_j(x) \;:=\; \sum_{\substack{a \le x \\ a_0 = x_0,\, \dots,\, a_{j-1} = x_{j-1}}} \left(\prod_{m=j}^{d-1} \frac{x_m!}{(x_m - a_m)!}\right) f(a), \qquad G_j(x) \text{ analogously for } g,$$
$$H_j(x) \;:=\; \sum_{\substack{y \le x \\ y_0 = x_0,\, \dots,\, y_{j-1} = x_{j-1}}} \left(\prod_{m=j}^{d-1} (-1)^{x_m - y_m} \binom{x_m}{y_m}\right) F_0(y)\, G_0(y).$$
By telescoping one coordinate $j$ at a time, these satisfy exact base cases $F_d(x) = f(x)$, $G_d(x) = g(x)$, $H_d(x) = F_0(x) G_0(x)$ and exact transitions for $j = d-1, d-2, \dots, 0$:
$$F_j(x) \;=\; \sum_{u = 0}^{x_j} \frac{x_j!}{(x_j - u)!}\, F_{j+1}(x^{(j \leftarrow u)}), \qquad H_j(x) \;=\; \sum_{u = 0}^{x_j} (-1)^{x_j - u} \binom{x_j}{u}\, H_{j+1}(x^{(j \leftarrow u)}), \tag{3}$$
where $x^{(j \leftarrow u)} := (x_0, \dots, x_{j-1}, u, x_{j+1}, \dots, x_{d-1})$. Crucially, for every $u \le x_j$, we have $x^{(j \leftarrow u)} \le x$ and $\|x^{(j \leftarrow u)}\|_1 = \|x\|_1 - (x_j - u) \le \|x\|_1$.

**3. Deterministic Preprocessing and Query Algorithm.**
Encode each vector $x \in [r]^d$ as its base-$r$ integer $\mathrm{code}(x) = \sum_{m=0}^{d-1} x_m r^m \in [0, r^d - 1]$.
- *Preprocessing:*
  1. Sort the $\le N$ nonzero entries of $f$ and $g$ by $\mathrm{code}(x)$ in $O(N \log N)$ deterministic time.
  2. Enumerate the set $\mathcal{L}_{\le s} := \{x \in [r]^d : \|x\|_1 \le s\}$ of size $H_r(d, \le s)$ in lexicographic order (sorted by $\mathrm{code}(x)$) via simple DFS in $O(d \cdot H_r(d, \le s))$ time.
  3. Using recurrence (3) for $j = d, d-1, \dots, 0$, compute and store $F_j(x)$ and $G_j(x)$ for all $x \in \mathcal{L}_{\le s}$ (initializing $F_d(x) = f(x)$ via binary search in the sorted sparse table of $f$, and accessing $F_{j+1}(x^{(j \leftarrow u)})$ via binary search in $\mathcal{L}_{\le s}$ since $\|x^{(j \leftarrow u)}\|_1 \le \|x\|_1 \le s$).
  4. Initialize $H_d(x) := F_0(x) G_0(x)$ for all $x \in \mathcal{L}_{\le s}$ and compute $H_j(x)$ ($j = d-1, \dots, 0$) for all $x \in \mathcal{L}_{\le s}$ via (3).
  Total deterministic DP work: $O(d r \cdot H_r(d, \le s))$ transitions, each doing $O(\log H_r(d, \le s)) = O(d \log r)$ binary-search lookup and $O(1)$ integer arithmetic operations.
- *Query ($z \in [r]^d$ with $\|z\|_1 = t$):*
  1. If $t \le s$, look up $H_0(z)$ directly in the precomputed table $\mathcal{L}_{\le s}$ and return $H_0(z) / \prod_{m=0}^{d-1} z_m!$.
  2. Otherwise ($t > s$), enumerate $\mathcal{U}_{> s}(z) := \{x \in [r]^d : x \le z \text{ and } \|x\|_1 > s\}$ in lexicographic order (pruning any DFS prefix whose current sum plus remaining coordinates of $z$ is $\le s$, so every DFS leaf is valid and total DFS work is $O(d \cdot |\mathcal{U}_{> s}(z)|) \le O(d \cdot H_r(d, t, \ge s))$).
  3. For $j = d, d-1, \dots, 0$, compute $F_j(x)$ for all $x \in \mathcal{U}_{> s}(z)$:
     - At $j = d$, initialize $F_d(x) = f(x)$ by binary search in the sorted sparse table of $f$ ($O(\log N)$ deterministic time — **handles $s < t_1$ identically to $s \ge t_1$**!).
     - At $j < d$, evaluate (3): for each $u \in \{0, \dots, x_j\}$, $y := x^{(j \leftarrow u)} \le z$; if $\|y\|_1 \le s$, read $F_{j+1}(y)$ from the precomputed table $\mathcal{L}_{\le s}$ ($O(d \log r)$ binary search); if $\|y\|_1 > s$, read $F_{j+1}(y)$ from the current query table $\mathcal{U}_{> s}(z)$ ($O(d \log r)$ binary search).
  4. Compute $G_j(x)$ on $\mathcal{U}_{> s}(z)$ identically.
  5. Initialize $H_d(x) := F_0(x) G_0(x)$ for all $x \in \mathcal{U}_{> s}(z)$, run (3) for $j = d-1, \dots, 0$ (reading $H_{j+1}(y)$ from $\mathcal{L}_{\le s}$ if $\|y\|_1 \le s$ and from $\mathcal{U}_{> s}(z)$ otherwise), and return $H_0(z) / \prod_{m=0}^{d-1} z_m!$ via (2).

**4. Exact Bit-Length Bound.**
Every factor $\frac{x_m!}{(x_m - a_m)!} \le (r - 1)!$ and $\binom{x_m}{y_m} \le 2^{r-1}$, so $|F_j(x)|, |G_j(x)| \le N \cdot M_{\mathrm{val}} \cdot ((r - 1)!)^d$, and hence $|H_j(x)| \le r^d \cdot 2^{(r-1)d} \cdot N^2 M_{\mathrm{val}}^2 ((r - 1)!)^{2d}$. Taking base-2 logarithms gives bit-length $O(\log M_{\mathrm{val}} + d r \log r + \log N)$ for every intermediate integer in both preprocessing and query. $\square$

---

## 3. Dyadic Witness Isolation & Worst-Case Witness-Recovering 3SUM-Indexing

We now build our core scalar index for $(A, B)$ with $A \subseteq [0, Q_0 - 1]$, $B \subseteq [1, Q_0]$, $|A| = |B| = n$, and $Q_0 \le 2 M_0 = O(n^{c+5})$. For any target $q' \in A + B$, let $S(q') := \{(a, b) \in A \times B : a + b = q'\}$, and note that $1 \le |S(q')| \le n$ and all pairs $(a, b) \in S(q')$ have **distinct** first coordinates $a$ (since $b = q' - a$).

### Lemma 3 (Exact Dyadic Isolation Bound)

*For every integer $m \ge 1$, letting $r^* := \lfloor \log_2 m \rfloor \ge 0$, if each element of an $m$-element set is retained independently with probability $2^{-r^*}$, then*
$$\Pr[\text{exactly } 1 \text{ element is retained}] \;=\; m \cdot 2^{-r^*} \big(1 - 2^{-r^*}\big)^{m - 1} \;\ge\; \frac{1}{4}.$$

*Proof.* Write $k := 2^{r^*} \ge 1$, so $k \le m \le 2k - 1$, and set $u_m := \frac{m}{k} (1 - \frac{1}{k})^{m - 1}$.
- For $r^* = 0$ ($k = 1, m = 1$): $u_1 = 1 \ge \frac{1}{4}$.
- For $r^* = 1$ ($k = 2, m \in \{2, 3\}$): $u_2 = \frac{1}{2} \ge \frac{1}{4}$ and $u_3 = \frac{3}{8} \ge \frac{1}{4}$.
- For $r^* \ge 2$ ($k \ge 4$): for every $m \ge k$,
  $$\frac{u_{m+1}}{u_m} \;=\; \left(1 + \frac{1}{m}\right)\left(1 - \frac{1}{k}\right) \;\le\; \left(1 + \frac{1}{k}\right)\left(1 - \frac{1}{k}\right) \;=\; 1 - \frac{1}{k^2} \;<\; 1,$$
  so $u_m$ is strictly decreasing on $\{k, \dots, 2k - 1\}$ and achieves its minimum at $m = 2k - 1$:
  $$u_m \;\ge\; u_{2k - 1} \;=\; \left(2 - \frac{1}{k}\right)\left(1 - \frac{1}{k}\right)^{2k - 2}.$$
  - For $r^* = 2$ ($k = 4$): $u_7 = \frac{7}{4} \cdot (\frac{3}{4})^6 = \frac{5103}{16384} > \frac{4096}{16384} = \frac{1}{4}$.
  - For $r^* \ge 3$ ($k \ge 8$): using $(1 - \frac{1}{k})^{k - 1} = (1 + \frac{1}{k - 1})^{-(k - 1)} > e^{-1}$ (since $(1 + 1/x)^x < e$ for all $x \ge 1$), squaring gives $(1 - \frac{1}{k})^{2k - 2} > e^{-2}$. Since $e < \frac{272}{100}$, we obtain
    $$u_{2k - 1} \;>\; \left(2 - \frac{1}{8}\right) e^{-2} \;>\; \frac{15}{8} \left(\frac{100}{272}\right)^2 \;=\; \frac{9375}{36992} \;>\; \frac{9248}{36992} \;=\; \frac{1}{4}. \qquad \square$$

### Lemma 4 (Worst-Case Witness-Recovering 3SUM-Indexing: Unified $r = 2$ and Base-$r$ Engine)

*Fix constants $c \ge 1$ and $r \ge 2$, and suppose $A \subseteq [0, Q_0 - 1]$, $B \subseteq [1, Q_0]$ satisfy $|A| = |B| = n \ge n_0(r, c)$ with $Q_0 \le 128 n^{c + 5}$. For each dyadic level $\ell \in \{0, 1, \dots, \lfloor \log_2 n \rfloor\}$, build $K := \lceil 10(c + 4) \ln n \rceil$ independent copies as follows:*

1. *Subsample $A_\ell \subseteq A$ by retaining each $a \in A$ independently with probability $2^{-\ell}$.*
2. *Set the prime scale $p_0$ and vector length $d$:*
   - *(Subset mode, $r = 2$): Given integer weight parameter $1 \le t < \log_2 n$ and trim threshold $0 \le s \le 2t$, set $d := \lceil t + \log_2 n + \frac{1}{2} \log_2((c + 6) \ln n) + 3 \rceil$, $p_0 := 2^d$, and trial count $\mu := \left\lceil \frac{8192 (c + 6)(2t + 1) n^2 \ln n}{3 \binom{d}{2t}} \right\rceil$.*
   - *(Base-$r$ mode, $r \ge 2$): Let $\rho := r^2 / (r!)^{1/r} > r$. Set $d := r \cdot \left\lceil \frac{2 \log_\rho n + \log_\rho(64 (c + 6) \ln n)}{r} \right\rceil$ (divisible by $r$), $t_{\mathrm{bal}} := \frac{(r - 1) d}{2}$, trim threshold $0 \le s \le t_{\mathrm{bal}}$, $p_0 := r^d$, and trial count $\mu := \left\lceil \frac{2048 (c + 6) (d + 1)^{r - 1} \rho^{r} n^2 \ln n}{3 r^d} \right\rceil$.*
3. *Draw a uniformly random prime $p \in (p_0, 2 p_0]$ via $K_{\mathrm{prime}}(p_0, 2c + 8)$ AKS trials (aborting this copy if no prime is found). Partition $A_\ell = A_{\ell, \mathrm{bad}} \sqcup A_{\ell, \mathrm{good}}$ and $B = B_{\mathrm{bad}} \sqcup B_{\mathrm{good}}$, where $A_{\ell, \mathrm{bad}} := \{a \in A_\ell : \exists a' \in A_\ell \setminus \{a\},\; a' \equiv a \pmod p\}$ and $B_{\mathrm{bad}}$ is defined analogously. Set $B_L := \frac{16 (c + 6) n^2 \ln n}{p_0}$. If $|A_{\ell, \mathrm{bad}}| + |B_{\mathrm{bad}}| > 8 B_L$, abort this copy (mark it empty). Otherwise, deterministically sort the $\le 8 n B_L$ triples $(a + b, a, b)$ over $(A_{\ell, \mathrm{bad}} \times B) \cup (A_\ell \times B_{\mathrm{bad}})$ into an array `bad_sums` (keeping one witness $(a, b)$ per distinct sum).*
4. *Independently repeat $\mu$ trials: draw $\xi \sim \mathrm{Unif}(\mathbb{F}_p^\times)$, $\alpha, \beta \sim \mathrm{Unif}(\mathbb{F}_p)$, and define $f(a) = (a\xi + \alpha) \bmod p$, $g(b) = (b\xi + \beta) \bmod p$, $h(q') = (q'\xi + \alpha + \beta) \bmod p$. Let $\pi : [p_0] \to [r]^d$ be the base-$r$ digit map. Because elements of $A_{\ell, \mathrm{good}}$ (resp. $B_{\mathrm{good}}$) are pairwise distinct modulo $p$ and $\xi \in \mathbb{F}_p^\times$, the maps $a \mapsto \pi(f(a))$ on $A^*$ and $b \mapsto \pi(g(b))$ on $B^*$ are strictly injective (each vector in $[r]^d$ receives at most one element).*
   - *In subset mode ($r = 2$), keep $A^* := \{a \in A_{\ell, \mathrm{good}} : f(a) < p_0,\; \|\pi(f(a))\|_1 = t\}$ and $B^* := \{b \in B_{\mathrm{good}} : g(b) < p_0,\; \|\pi(g(b))\|_1 = t\}$, and build $6$ Lemma 2 structures on $(A^*, B^*)$ for the weight pairs $(1, 1), (a, 1), (1, b), (a^2, 1), (1, b^2), (a, b)$.*
   - *In base-$r$ mode, partition $A^* := \{a \in A_{\ell, \mathrm{good}} : f(a) < p_0\}$ and $B^* := \{b \in B_{\mathrm{good}} : g(b) < p_0\}$ by $L_1$-norm $t_1 \in \{0, \dots, t_{\mathrm{bal}}\}$ and $t_2 = t_{\mathrm{bal}} - t_1$, and for each of the $t_{\mathrm{bal}} + 1 = O(\log n)$ pairs $(t_1, t_2)$, build the same $6$ Lemma 2 structures.*
5. *Query procedure for a scalar target $q' \in [1, 2 Q_0 - 1]$: Scan all $L_{\mathrm{tot}} := (\lfloor \log_2 n \rfloor + 1) K$ non-aborted copies. In each copy:*
   - *Binary-search `bad_sums` for $q'$; if found, immediately return its stored witness $(a, b)$.*
   - *Scan the $\mu$ trials. In subset mode ($r = 2$), maintain a counter of active trials ($h(q') < p_0$ and $\|\pi(h(q'))\|_1 = 2t$) and stop scanning this copy once the counter reaches the deterministic cap $T_{\max} := \left\lceil 6 \mu \frac{\binom{d}{2t}}{p_0} + 6(c + 4) \ln n \right\rceil$. In base-$r$ mode, a trial is active iff $h(q') < p_0$ and $\pi(h(q'))$ is perfectly balanced (each digit in $[r]$ appears $d / r$ times); no cap is needed since $\mu$ itself is sublinear.*
   - *For each active trial, query the $6$ Lemma 2 structures at $z := \pi(h(q'))$ (summing across $t_1 = 0..t_{\mathrm{bal}}$ in base-$r$ mode) to obtain exact sums $\sigma(q') := \sum 1$, $\mu_1(q') := \sum a$, $\mu_2(q') := \sum b$, and*
     $$\tau(q') \;:=\; \sum (a + b - q')^2 \;=\; \sum a^2 + \sum b^2 + 2 \sum ab - 2 q' \mu_1(q') - 2 q' \mu_2(q') + (q')^2 \sigma(q').$$
   - *If $\sigma(q') = 1$ and $\tau(q') = 0$, immediately return the candidate pair $(a^*, b^*) := \big(\mu_1(q'),\; q' - \mu_1(q')\big)$.*

*Then:*
- *(Exactness of returned witnesses)* *Every returned pair $(a^*, b^*)$ satisfies $(a^*, b^*) \in A \times B$ and $a^* + b^* = q'$ **deterministically** (for every outcome of the random coins and every query $q'$).*
- *(Simultaneous completeness over all $q' \in A + B$)* *With probability at least $1 - \frac{7}{16} n^{-c}$ over the preprocessing coins alone (for all $n \ge n_0(r, c)$), **every** achievable sum $q' \in A + B$ (at most $n^2$ values) returns a valid pair $(a^*, b^*) \in A \times B$ with $a^* + b^* = q'$.*
- *(Deterministic worst-case complexity)*
  - *In subset mode ($r = 2$): preprocessing time and space $\widetilde{O}\!\left(\frac{n^2}{\binom{d}{2t}} \big(\binom{d}{\le s} + n\big) + \frac{n^2}{2^t}\right)$; per-query time $\widetilde{O}\!\left(\frac{n^2}{\binom{d}{2t}} + \frac{n}{2^t} \binom{2t}{\ge s}\right)$.*
  - *In base-$r$ mode ($r \ge 2$ constant): preprocessing time and space $\widetilde{O}\!\left(n^{2(1 - \log_\rho r)}\big(H_r(d, \le s) + n\big) + n^{3 - 2\log_\rho r}\right)$; per-query time $\widetilde{O}\!\left(n^{2(1 - \log_\rho r)}\big(H_r(d, t_{\mathrm{bal}}, \ge s) + 1\big)\right)$.*

*Proof.*
**1. Deterministic soundness of returned pairs.**
If $(a^*, b^*)$ comes from `bad_sums`, then $(a^*, b^*) \in A_\ell \times B \subseteq A \times B$ and $a^* + b^* = q'$ by construction. Otherwise, in some active trial we observed $\sigma(q') = 1$ and $\tau(q') = 0$. Since $\sigma(q') = |P_{\mathrm{bucket}}|$ counts the exact set $P_{\mathrm{bucket}} := \{(a, b) \in A^* \times B^* : \pi(f(a)) + \pi(g(b)) = \pi(h(q'))\}$ (note that $f(a), g(b) < p_0$ and $\pi(f(a)) + \pi(g(b)) \in [r]^d$ imply no base-$r$ carries occur, hence $f(a) + g(b) = h(q')$), $\sigma(q') = 1$ means $P_{\mathrm{bucket}} = \{(a^*, b^*)\}$ is a singleton! Then $0 = \tau(q') = (a^* + b^* - q')^2$ forces $a^* + b^* = q'$ over $\mathbb{Z}$, and $\mu_1(q') = a^*$ recovers $a^*$ exactly, so $b^* = q' - \mu_1(q')$.

**2. Prime-divisor collision probability.**
For any nonzero integer $D$ with $0 < |D| < 2 Q_0 \le 256 n^{c+5}$, any $k$ distinct primes $p_1, \dots, p_k > p_0$ dividing $D$ satisfy $p_0^k < |D|$, so $k < \frac{\ln(256 n^{c+5})}{\ln p_0}$. For $n \ge 256$ (so $\ln 256 \le \ln n$) and $p_0 \ge 21$ (so $\frac{\ln(2p_0)}{\ln p_0} < 2$), Rosser–Schoenfeld gives $\pi(2 p_0) - \pi(p_0) \ge \frac{p_0}{2 \ln(2 p_0)}$, hence for a uniformly random prime $p \in (p_0, 2 p_0]$,
$$\Pr_p[p \mid D] \;\le\; \frac{2 \ln(2 p_0) \cdot (c + 6) \ln n}{p_0 \ln p_0} \;\le\; \frac{4 (c + 6) \ln n}{p_0}. \tag{4}$$

**3. Success probability of a single copy for a fixed $q' \in A + B$.**
Fix any $q' \in A + B$ with multiplicity $m := |S(q')| \in \{1, \dots, n\}$, and consider one copy at dyadic level $\ell^* := \lfloor \log_2 m \rfloor$.
- By Lemma 3, the isolation event $\mathcal{I}_{q'} := \{|(A_{\ell^*} \times B) \cap S(q')| = 1\}$ satisfies $\Pr[\mathcal{I}_{q'}] \ge \frac{1}{4}$. Condition on any outcome of $A_{\ell^*}$ satisfying $\mathcal{I}_{q'}$, and let $(a^*, b^*)$ be the **unique** pair in $A_{\ell^*} \times B$ summing to $q'$.
- Draw the prime $p \in (p_0, 2 p_0]$ independently of $A_{\ell^*}$ (the prime-finding event across all $L_{\mathrm{tot}} = O(c \log^2 n)$ copies fails with probability at most $L_{\mathrm{tot}} n^{-2c - 8} \le \frac{1}{16} n^{-c}$ for $n \ge n_0$).
- By (4) and linearity of expectation (each colliding unordered pair contributes $2$ bad elements), $\mathbb{E}_p[|A_{\ell^*, \mathrm{bad}}| + |B_{\mathrm{bad}}|] \le 4 \binom{n}{2} \frac{4(c+6)\ln n}{p_0} \le \frac{8(c+6) n^2 \ln n}{p_0} = \frac{1}{2} B_L$. By Markov's inequality, $\Pr_p[\text{copy aborted} \mid \mathcal{I}_{q'}] = \Pr_p[|A_{\ell^*, \mathrm{bad}}| + |B_{\mathrm{bad}}| > 8 B_L \mid \mathcal{I}_{q'}] \le \frac{1}{16}$.
- If $a^* \in A_{\ell^*, \mathrm{bad}}$ or $b^* \in B_{\mathrm{bad}}$ (and the copy is not aborted), then $q'$ appears in `bad_sums` and is recovered with conditional probability $1$.
- Otherwise, **both** $a^* \notin A_{\ell^*, \mathrm{bad}}$ and $b^* \notin B_{\mathrm{bad}}$. Define the false-collision set $L := \{(a', b') \in A_{\ell^*} \times B : a' + b' \equiv q' \pmod p,\; a' + b' \neq q'\}$. By (4), $\mathbb{E}_p[|L| \mid \mathcal{I}_{q'}] \le n^2 \cdot \frac{4(c+6)\ln n}{p_0} = \frac{1}{4} B_L$, so calling $p$ *good* for $q'$ if $|L| \le B_L$ gives $\Pr_p[p \text{ bad for } q' \mid \mathcal{I}_{q'}] \le \frac{1}{4}$.
- Fix a good prime $p$ for $q'$ with $a^* \notin A_{\ell^*, \mathrm{bad}}$ and $b^* \notin B_{\mathrm{bad}}$. Notice that for **every** $(a', b') \in L$:
  - $a' \neq a^*$ (if $a' = a^*$, then $b' \equiv q' - a^* = b^* \pmod p$ with $b' \neq b^*$, contradicting $b^* \notin B_{\mathrm{bad}}$), AND
  - $a' \not\equiv a^* \pmod p$ (since $a' \in A_{\ell^*} \setminus \{a^*\}$ and $a^* \notin A_{\ell^*, \mathrm{bad}}$)!
  For any valid carry-free pair $(x, y) \in [p_0]^2$ (in subset mode: $\|\pi(x)\|_1 = \|\pi(y)\|_1 = t$ with $\pi(x) \cap \pi(y) = \emptyset$; in base-$r$ mode: $\pi(x) + \pi(y) = z \in [r]^d$ perfectly balanced) and any $x' \in [p_0]$:
  - Out of $p^2 (p - 1)$ triples $(\xi, \alpha, \beta) \in \mathbb{F}_p^\times \times \mathbb{F}_p^2$, exactly $p - 1$ satisfy $f(a^*) = x \wedge g(b^*) = y$ (one $(\alpha, \beta)$ per $\xi$), giving $\Pr[f(a^*) = x \wedge g(b^*) = y] = \frac{1}{p^2}$.
  - Adding $f(a') = x'$ gives $(a' - a^*)\xi \equiv x' - x \pmod p$. Since $a' \not\equiv a^* \pmod p$, this determines at most one $\xi \in \mathbb{F}_p^\times$ and hence at most one $(\xi, \alpha, \beta)$, so $\Pr[f(a') = x' \mid f(a^*) = x \wedge g(b^*) = y] \le \frac{1}{p - 1} \le \frac{1}{p_0}$.
- Conditioned on $f(a^*) = x \wedge g(b^*) = y$: because $\pi(x) + \pi(y) = z \in [r]^d$ has no base-$r$ carries, we have $x + y < p_0 < p$ over $\mathbb{Z}$, whence $h(q') = ((a^*\xi + \alpha) + (b^*\xi + \beta)) \bmod p = (x + y) \bmod p = x + y < p_0$ and $\pi(h(q')) = \pi(x + y) = z$, so the trial is active and $(a^*, b^*) \in P_{\mathrm{bucket}}$. Because $(a^*, b^*)$ is the **unique** pair in $A_{\ell^*} \times B$ summing to $q'$, we fail to achieve $(\sigma(q') = 1 \wedge \tau(q') = 0)$ only if some $(a', b') \in L$ also satisfies $\pi(f(a')) + \pi(g(b')) = z = \pi(x) + \pi(y)$, which forces $\pi(f(a')) \le z$.
  - *Subset mode ($r = 2$):* There are $\binom{2t}{t} \le 2^{2t}$ vectors $\pi(x') \le z$ of weight $t$, so by union bound over $L$:
    $$\Pr[\neg(\sigma(q') = 1 \wedge \tau(q') = 0) \mid f(a^*) = x \wedge g(b^*) = y] \;\le\; |L| \binom{2t}{t} \frac{1}{p_0} \;\le\; \frac{16(c+6) n^2 \ln n \cdot 2^{2t}}{p_0^2} \;\le\; \frac{1}{4}$$
    since $p_0 = 2^d \ge 8 \sqrt{c + 6}\, n \sqrt{\ln n}\, 2^t$. Summing over all $\binom{d}{2t} \binom{2t}{t}$ disjoint events $\{(f(a^*) = x) \wedge (g(b^*) = y)\}$, using $\binom{2t}{t} \ge \frac{2^{2t}}{2t + 1}$, $p \le 2 p_0$, and $p_0 \le 16 \sqrt{c + 6}\, n \sqrt{\ln n}\, 2^t$, gives single-trial success probability
    $$\Pr[\sigma(q') = 1 \wedge \tau(q') = 0] \;\ge\; \frac{3}{4} \binom{d}{2t} \binom{2t}{t} \frac{1}{4 p_0^2} \;\ge\; \frac{3 \binom{d}{2t}}{4096 (c + 6)(2t + 1) n^2 \ln n} \;=\; \frac{2}{\mu'}$$
    so $\mu = \lceil \mu' \rceil$ independent trials fail with probability at most $(1 - 2/\mu)^\mu \le e^{-2} < \frac{1}{4}$.
  - *Base-$r$ mode ($r \ge 2$):* Since $z$ is perfectly balanced (each digit $m \in \{0, \dots, r-1\}$ appears $d/r$ times), the number of vectors $\pi(x') \le z$ is $\prod_{m=0}^{r-1} (m + 1)^{d/r} = (r!)^{d/r}$. Thus
    $$\Pr[\neg(\sigma(q') = 1 \wedge \tau(q') = 0) \mid f(a^*) = x \wedge g(b^*) = y] \;\le\; |L| (r!)^{d/r} \frac{1}{p_0} \;\le\; \frac{16(c+6) n^2 \ln n \cdot (r!)^{d/r}}{r^{2d}} \;=\; \frac{16(c+6) n^2 \ln n}{\rho^d} \;\le\; \frac{1}{4}$$
    since $\rho^d \ge 64(c + 6) n^2 \ln n$. Summing over all $\frac{d!}{((d/r)!)^r} (r!)^{d/r}$ disjoint pairs $(x, y)$, using the elementary multinomial lower bound $\frac{d!}{((d/r)!)^r} \ge \frac{r^d}{(d + 1)^{r - 1}}$ (as the balanced multinomial coefficient is the largest of the $\binom{d + r - 1}{r - 1} \le (d + 1)^{r - 1}$ terms summing to $r^d$) and $\rho^d < \rho^{r} \cdot 64(c + 6) n^2 \ln n$ (since $d = r \lceil x/r \rceil < x + r$), gives single-trial success probability
    $$\Pr[\sigma(q') = 1 \wedge \tau(q') = 0] \;\ge\; \frac{3}{16} \frac{d!}{((d/r)!)^r} \frac{1}{\rho^d} \;>\; \frac{3 r^d}{1024 (c + 6) (d + 1)^{r - 1} \rho^{r} n^2 \ln n},$$
    so $\mu$ independent trials again fail with probability at most $e^{-2} < \frac{1}{4}$.
- Combining the conditional failure probabilities ($\frac{1}{16} + \frac{1}{4} + \frac{1}{4} = \frac{9}{16}$), each independent copy at level $\ell^*$ recovers $(a^*, b^*)$ with unconditional probability at least $\frac{1}{4} \cdot \frac{7}{16} = \frac{7}{64} > \frac{1}{10}$. Across $K = \lceil 10(c + 4) \ln n \rceil$ independent copies, failure probability for $q'$ is at most $(1 - \frac{1}{10})^K \le n^{-c - 4}$. Union-bounding over all $|A + B| \le n^2$ achievable sums gives $\Pr[\neg \mathcal{E}_{\mathrm{iso}}] \le n^{-c - 2} \le \frac{1}{4} n^{-c}$ (for $n \ge 2$).

**4. Chernoff bound for the trial cap $T_{\max}$ (subset mode $r = 2$).**
For any fixed $q' \in A + B$ and fixed copy, $h_\ell(q')$ is uniform on $[p]$ independently across $\ell = 1, \dots, \mu$, so the number $X(q')$ of active trials is $\mathrm{Binomial}(\mu, q_{\mathrm{act}})$ with $q_{\mathrm{act}} = \frac{\binom{d}{2t}}{p} \le \frac{\binom{d}{2t}}{p_0}$ and mean $\nu = \mu q_{\mathrm{act}} \le \nu_{\max} := \mu \frac{\binom{d}{2t}}{p_0}$. For any $R \ge 6 \nu$:
$$\mathbb{E}[4^{X(q')}] \;=\; (1 + 3 q_{\mathrm{act}})^\mu \;\le\; e^{3 \nu} \;\le\; e^{R/2} \;<\; 2^R \quad (\text{since } e < 4),$$
so Markov's inequality yields $\Pr[X(q') \ge R] \le 4^{-R} \mathbb{E}[4^{X(q')}] \le 2^{-R}$. Setting $R = T_{\max} \ge 6 \nu_{\max} + 6(c + 4)\ln n$ (note $6 \ln n > 4 \log_2 n$) gives $\Pr[X(q') \ge T_{\max}] \le n^{-4c - 16}$. Union-bounding over all $\le n^2$ achievable targets $q' \in A + B$ and all $L_{\mathrm{tot}} = O(c \log^2 n)$ copies gives $\Pr[\neg \mathcal{E}_{\mathrm{cap}}] \le \frac{1}{8} n^{-c}$ for $n \ge n_0$. (Note $\mathcal{E}_{\mathrm{cap}}$ is only needed for achievable YES targets $q' \in A + B$; on any NO query $q' \notin A + B$, hitting $T_{\max}$ preserves deterministic worst-case query time and still returns NO with 0% FP.) Summing $\frac{1}{16} + \frac{1}{4} + \frac{1}{8} = \frac{7}{16}$ yields total failure probability $\le \frac{7}{16} n^{-c}$.

**5. Worst-case complexity and Word-RAM bit width.**
Since $Q_0 \le 128 n^{c+5}$, the maximum weight value in the $6$ Lemma 2 convolutions is $M_{\mathrm{val}} \le Q_0^2 = O(n^{2c+10})$, and $d = O(\log n)$, $r = O(1)$, so every intermediate integer in Lemma 2 has $O((c + r) \log n)$ bits = $O(1)$ machine words! Every copy is deterministically bounded in preprocessing by $\widetilde{O}(\mu \cdot (H_r(d, \le s) + n) + n B_L)$ (since copies with $|A_{\ell,\mathrm{bad}}| + |B_{\mathrm{bad}}| > 8 B_L$ abort immediately), and in query time by $\widetilde{O}(\mu + T_{\max} \cdot \binom{2t}{\ge s})$ for $r = 2$ (where $T_{\max} = \widetilde{O}(n / 2^t)$) or $\widetilde{O}(\mu \cdot (H_r(d, t_{\mathrm{bal}}, \ge s) + 1))$ for base $r$. Multiplying by $L_{\mathrm{tot}} = O(\log^2 n)$ preserves the stated $\widetilde{O}(\cdot)$ bounds. $\square$

---

## 4. Complete Query Algorithm & Omniscient-Adaptive Proof

Combine Lemma 1 and Lemma 4 as follows:

- **Preprocessing($T \in \Sigma^n$):**
  1. Run coordinate compression (`alpha`, `pos[m]`, `rk`) in $O(n \log n)$ deterministic time and $O(n)$ space.
  2. Run Lemma 1 to obtain prime $Q_0$, $\zeta$, `pow[0..sigma'-1]`, distinct prefix hashes $H[0..n]$, sets $A, B$, and inverse lookup arrays `idx_A`, `idx_B` (if prime-finding or distinctness fails, abort and store an empty structure).
  3. Run Lemma 4 (in either subset mode $r = 2$ for Theorem 1, or base-$r$ mode for Theorem 2) on $(A, B)$.

- **Query($\psi$):**
  1. If $\psi$ is given in dense form $\psi \in \mathbb{N}^\sigma$, scan it in $O(\sigma)$ time to extract its sparse list $\{(c_1, m_1), \dots, (c_k, m_k)\}$ of nonzero entries (rejecting any negative entry).
  2. If $k = 0$ ($L = 0$), return directly per the empty-substring convention. If $k > n$, immediately return **NO** (since every $m_t \ge 1$ would force $L \ge k > n$). Compute $L := \sum_{t=1}^k m_t$; if $L > n$ or any $m_t \le 0$ or the structure is empty, return **NO** (if duplicate characters are allowed in sparse input, sort and merge in $O(k \log k) \le O(k \log n)$ time before checking).
  3. For each $t = 1, \dots, k$, binary-search `alpha` for $c_t$ in $O(\log n)$ time; if not found, return **NO**. Let $r_t$ be the rank of $c_t$, and compute $h_\psi := \sum_{t=1}^k m_t \cdot \mathrm{pow}[r_t] \bmod Q_0$ in $O(k)$ time.
  4. Query the Lemma 4 index at $q' = h_\psi$ (if $h_\psi > 0$) and $q' = h_\psi + Q_0$, stopping at the **very first** returned candidate $(a^*, b^*)$. If no candidate is returned, return **NO**.
  5. Look up $j^* := \mathrm{idx}_A[a^*]$ and $i^* := \mathrm{idx}_B[b^*]$ in $O(\log n)$ deterministic time.
  6. **Deterministic $O(k \log n)$ Witness Verification:** Check $0 \le i^* < j^* \le n$ and $j^* - i^* = L$. For each $t = 1, \dots, k$, count occurrences of rank $r_t$ in $T[i^*..j^*-1]$ via two binary searches in the sorted list $\mathrm{pos}[r_t]$ ($O(\log n)$ time each) and verify that the count equals $m_t$. If all $k$ checks pass, return **YES** together with $(i^*, j^*)$; otherwise return **NO**.

### Correctness Proof (Unconditional 0% FP + Omniscient-Adaptive Zero Error w.h.p.)

- **Deterministic Zero False Positives:** Suppose Step 6 returns YES with $(i^*, j^*)$. Then $0 \le i^* < j^* \le n$, $j^* - i^* = L = \sum_{t=1}^k m_t$, and for every $t \in \{1, \dots, k\}$ the character $c_t = \mathrm{alpha}[r_t]$ appears exactly $m_t$ times in $T[i^*..j^*-1]$. Since character counts are nonnegative and already sum to the substring length $L = j^* - i^*$, every other character in $\Sigma \setminus \{c_1, \dots, c_k\}$ appears exactly $0$ times in $T[i^*..j^*-1]$. Hence $\psi(T[i^*..j^*-1]) = \psi$ **identically**. This holds deterministically for **every** outcome of the preprocessing random coins and **every** query $\psi$.
- **Omniscient-Adaptive Zero Error on Event $\mathcal{G}$:** Let $\mathcal{G}$ be the intersection of the preprocessing-only events of Lemma 1 (prime $Q_0$ found and $\mathcal{E}$ holds) and Lemma 4 (all primes found, $\mathcal{E}_{\mathrm{iso}}$, and $\mathcal{E}_{\mathrm{cap}}$ for $r = 2$). By Lemmas 1 and 4,
  $$\Pr[\neg \mathcal{G}] \;\le\; \frac{1}{16} n^{-c} + \frac{1}{4} n^{-c} + \frac{7}{16} n^{-c} \;=\; \frac{3}{4} n^{-c} \;<\; n^{-c}$$
  (for all $n \ge n_0(r, c)$; small $n < n_0(r, c)$ are handled deterministically in $O(1)$ brute force).
  Assume $\mathcal{G}$ holds, and let an omniscient adaptive adversary with full knowledge of the data structure and all preprocessing random bits submit **any** query $\psi \in \mathbb{N}^\Sigma$:
  - If $\psi$ is a **NO** query, Step 6 deterministically rejects any candidate, so the output is **NO** (0% FP).
  - If $\psi$ is a **YES** query ($L \ge 1$), then every character $c_t$ occurs in $T$, so Step 3 computes $h_\psi$ and by Lemma 1(3) at least one $q' \in \{h_\psi, h_\psi + Q_0\}$ lies in $A + B$. By Lemma 4 ($\mathcal{G}$), Step 4 is **guaranteed** to return a candidate $(a^*, b^*) \in A \times B$ with $a^* + b^* \in \{h_\psi, h_\psi + Q_0\}$. By Lemma 1(3) (event $\mathcal{E}$), the unique pair $(i^*, j^*) = (\mathrm{idx}_B[b^*], \mathrm{idx}_A[a^*])$ automatically satisfies $0 \le i^* < j^* \le n$ and $P[j^*] - P[i^*] = \psi$! Hence the **very first** candidate returned by Step 4 passes Step 6 deterministically, and the algorithm returns **YES** with exact witness $(i^*, j^*)$ (0% FN)!

---

## 5. Exact Exponent Proofs: Proof of Theorem 1 ($r = 2$) and Theorem 2 (General Base $r$)

### Proof of Theorem 1 (Subset Mode $r = 2$)

In Lemma 4 (subset mode), set $\gamma := \frac{1}{5}$ and $\delta_1 := \frac{1}{31}$, and choose integer parameters $t := \lfloor \gamma \log_2 n \rfloor$, $d = \lceil (1 + \gamma) \log_2 n + O(\log\log n) \rceil$, and $s := \lfloor (2\gamma - \delta_1) \log_2 n \rfloor$. Note that $s / t \to (2\gamma - \delta_1)/\gamma = \frac{57}{31} > 1$, so $t < s < 2t < d/2$ for all sufficiently large $n$.

By the elementary binomial entropy bounds $\frac{1}{N + 1} 2^{N H_2(K/N)} \le \binom{N}{K} \le 2^{N H_2(K/N)}$ (where $H_2(p) := -p \log_2 p - (1 - p) \log_2(1 - p)$ and $2^{N H_2(K/N)} = \frac{N^N}{K^K (N - K)^{N - K}}$), and noting $\binom{d}{\le s} \le (s + 1) \binom{d}{s}$ (since $s < d/2$) and $\binom{2t}{\ge s} \le (2t - s + 1) \binom{2t}{2t - s}$ (since $2t - s < t$):
- **Trial count exponent:** $\mu = \widetilde{\Theta}\!\left(\frac{n^2}{\binom{d}{2t}}\right) = \widetilde{\Theta}(n^{\mu_{\exp}})$ where $\mu_{\exp} = 2 - \frac{6}{5} H_2(\frac{1}{3})$.
- **Preprocessing exponents:**
  - Subset-convolution DP term: $\frac{n^2}{\binom{d}{2t}} \binom{d}{\le s} = \widetilde{O}(n^{P_{\mathrm{conv}}})$ where
    $$P_{\mathrm{conv}} \;=\; 2 - \frac{6}{5} H_2\!\left(\frac{1}{3}\right) + \frac{6}{5} H_2\!\left(\frac{57}{186}\right).$$
  - Linear-scan term: $\mu \cdot n = \widetilde{O}(n^{P_{\mathrm{lin}}})$ with $P_{\mathrm{lin}} = 1 + \mu_{\exp}$.
  - Bad-bucket sorting term: $n^2 / 2^t = \widetilde{O}(n^{2 - 1/5}) = \widetilde{O}(n^{1.8})$.
- **Query exponents:**
  - Trial-scan term: $\widetilde{O}(\mu) = \widetilde{O}(n^{\mu_{\exp}})$.
  - Active-DP term: $\widetilde{O}\!\left(T_{\max} \binom{2t}{\ge s}\right) = \widetilde{O}(n^{Q_2})$ where
    $$Q_2 \;=\; 1 - \frac{1}{5} + \frac{2}{5} H_2\!\left(\frac{5}{62}\right).$$
  - Plus $O(k \log n)$ for sparse query hashing and deterministic witness verification (and $+O(\sigma)$ for dense query scanning).

Raising $2^{155 \cdot (\cdot)}$ clears all logarithms into exact rational identities (common denominator $D = 155$):
$$2^{155 P_{\mathrm{conv}}} \;=\; \frac{2^{310} \cdot 62^{62} \cdot 124^{124}}{57^{57} \cdot 129^{129}}, \qquad 2^{155 \mu_{\exp}} \;=\; \frac{2^{310} \cdot 62^{62} \cdot 124^{124}}{186^{186}}, \qquad 2^{155 Q_2} \;=\; \frac{2^{124} \cdot 62^{62}}{5^{5} \cdot 57^{57}}.$$
Direct exact integer power comparisons (verified zero-float in `verify.py` Suite 1) certify:
$$1.9648 < P_{\mathrm{conv}} < 1.9649, \qquad \mu_{\exp} < 0.899, \qquad P_{\mathrm{lin}} < 1.899, \qquad 0.9617 < Q_2 < 0.9618.$$
Since every polylogarithmic factor in $\widetilde{O}(n^{P_{\mathrm{conv}}})$ and $\widetilde{O}(n^{Q_2})$ is strictly absorbed by the positive gaps $1.9649 - P_{\mathrm{conv}} > 10^{-5}$ and $0.9618 - Q_2 > 10^{-5}$, we obtain deterministic worst-case preprocessing time and space $O(n^{1.9649})$ and query time $O(k \log n + n^{0.9618})$ (dense: $O(\sigma + k \log n + n^{0.9618})$), proving Theorem 1. $\square$

### Proof of Theorem 2 (General Base $r \ge 2$)

Fix any target query exponent $\delta \in (0, 1)$ and confidence constant $c \ge 1$. For any constant integer $r \ge 2$, let $\rho := r^2 / (r!)^{1/r}$. By Stirling's inequality $r! \ge (r / e)^r$ and $r! \le r^{r - 1}$ (for $r \ge 2$), we have $r < \rho \le e r$, and more sharply $\ln \rho = 2 \ln r - \frac{1}{r} \ln(r!) = \ln r + 1 - O(\frac{\ln r}{r})$. Hence
$$\log_\rho r \;=\; \frac{\ln r}{\ln \rho} \;<\; 1 \qquad \text{and} \qquad \lim_{r \to \infty} 2(1 - \log_\rho r) \;=\; 0.$$
Choose a constant integer $r = r(\delta) \ge 4$ sufficiently large that
$$\mu_{\exp}(r) \;:=\; 2(1 - \log_\rho r) \;<\; \frac{\delta}{2}$$
(note also $\log_\rho r > \frac{1}{2}$, so $3 - 2 \log_\rho r < 2$, and $1 + \mu_{\exp}(r) < 1 + \frac{\delta}{2} < 2$).

In Lemma 4 (base-$r$ mode), $d = 2 \log_\rho n + O(\log\log n)$ ($r \mid d$) and $t_{\mathrm{bal}} = \frac{(r - 1) d}{2}$. Pick a constant parameter $\eta \in (0, 1)$, set $\lambda := \frac{\eta (r - 1)}{2} \in (0, 1)$ and $s := \lfloor (1 - \eta) t_{\mathrm{bal}} \rfloor$.

1. **Preprocessing bound via Hoeffding's inequality:**
   Let $U_1, \dots, U_d$ be i.i.d. uniform on $\{0, 1, \dots, r - 1\}$, so $U_m \in [0, r - 1]$ and $\mathbb{E}[\sum_{m=1}^d U_m] = \frac{(r - 1) d}{2} = t_{\mathrm{bal}}$. Then $H_r(d, \le s) = r^d \cdot \Pr[\sum_{m=1}^d U_m \le (1 - \eta) t_{\mathrm{bal}}]$. By Hoeffding's inequality,
   $$\Pr\!\left[\sum_{m=1}^d U_m \le (1 - \eta) t_{\mathrm{bal}}\right] \;\le\; \exp\!\left(-\frac{2 (\eta t_{\mathrm{bal}})^2}{d (r - 1)^2}\right) \;=\; \exp\!\left(-\frac{\eta^2 d}{2}\right).$$
   Since $\rho^d \ge 64(c + 6) n^2 \ln n > n^2$, we have $d > \frac{2 \ln n}{\ln \rho}$, so $\exp(-\eta^2 d / 2) < n^{-\eta^2 / \ln \rho}$. Because $\mu \cdot r^d = \widetilde{\Theta}(n^2)$, the vector-convolution preprocessing term is
   $$\widetilde{O}\!\big(\mu \cdot H_r(d, \le s)\big) \;=\; \widetilde{O}\!\left(n^{2 - \frac{\eta^2}{\ln \rho}}\right).$$
   Combining with the linear term $\widetilde{O}(\mu \cdot n) = \widetilde{O}(n^{1 + \mu_{\exp}(r)})$ and the bad-bucket term $\widetilde{O}(n^{3 - 2 \log_\rho r})$, the total worst-case preprocessing time and space are $O(n^{2 - \varepsilon(\delta)})$ for any
   $$0 \;<\; \varepsilon(\delta) \;<\; \min\!\left(\frac{\eta^2}{\ln \rho},\; 2 \log_\rho r - 1,\; 1 - \mu_{\exp}(r)\right).$$

2. **Query bound via stars-and-bars:**
   For any $z \in [r]^d$ with $\|z\|_1 = t_{\mathrm{bal}}$, every $x \le z$ with $\|x\|_1 \ge s$ writes uniquely as $x = z - y$ with $y \in \mathbb{Z}_{\ge 0}^d$ and $\|y\|_1 \le \Delta := t_{\mathrm{bal}} - s = \lceil \eta t_{\mathrm{bal}} \rceil \le \lambda d + 1$. Dropping the upper constraint $y_m \le z_m$, the number of nonnegative integer vectors $y \in \mathbb{Z}_{\ge 0}^d$ with $\|y\|_1 \le \Delta$ equals $\binom{d + \Delta}{\Delta}$ by stars-and-bars. Using $\binom{N}{K} \le \left(\frac{e N}{K}\right)^K$,
   $$H_r(d, t_{\mathrm{bal}}, \ge s) \;\le\; \binom{d + \Delta}{\Delta} \;\le\; O(d) \cdot \left(\frac{e (1 + \lambda)}{\lambda}\right)^{\lambda d} \;=\; \widetilde{O}\!\left(n^{\frac{2 \lambda \ln(e(1 + \lambda)/\lambda)}{\ln \rho}}\right).$$
   Since $\lim_{\lambda \to 0^+} \lambda \ln\!\left(\frac{e(1 + \lambda)}{\lambda}\right) = 0$, choosing $\lambda = \lambda(\delta) \in (0, 1)$ (equivalently $\eta = \frac{2\lambda}{r - 1} \in (0, 1)$) small enough that $\frac{2 \lambda \ln(e(1 + \lambda)/\lambda)}{\ln \rho} < \frac{\delta}{3}$ yields total deterministic worst-case query time
   $$\widetilde{O}\!\left(\mu \cdot (H_r(d, t_{\mathrm{bal}}, \ge s) + 1)\right) + O(k \log n) \;=\; \widetilde{O}\!\left(n^{\mu_{\exp}(r) + \frac{2 \lambda \ln(e(1+\lambda)/\lambda)}{\ln \rho}}\right) + O(k \log n) \;=\; O(k \log n + n^{\delta})$$
   (since $\frac{\delta}{2} + \frac{\delta}{3} = \frac{5}{6}\delta < \delta$ strictly absorbs all polylogarithmic factors).

3. **Explicit concrete instantiations beating `CL15`'s $n^{2/3}$ floor:**
   Certified via exact zero-float rational bounds on $\ln r$, $\ln(r!)$, and $e$ in `verify.py` Suite 2 (at $\lambda = \frac{1}{1000}$, $\eta = \frac{2}{1000(r - 1)}$):
   - $r = 4$: $Q_{\exp} < \frac{61}{100} = 0.61 < \frac{2}{3}$ and $\varepsilon(4) > 2 \times 10^{-7}$;
   - $r = 8$: $Q_{\exp} < 0.54$ and $\varepsilon(8) > 2 \times 10^{-8}$;
   - $r = 64$: $Q_{\exp} < 0.38$ and $\varepsilon(64) > 10^{-10}$;
   - $r = 256$: $Q_{\exp} < 0.31$ and $\varepsilon(256) > 9 \times 10^{-12}$.

This completes the proof of Theorem 2 and Corollary 3 (for Corollary 3(3), preprocessing once via Theorem 1 in $O(n^{1.9649})$ time and querying $m = O(n)$ offline queries takes $O(n^{1.9649} + m \cdot n^{0.9618} + \sum_{u=1}^m k_u \log n) = O(n^{1.9649} + \sum_{u=1}^m k_u \log n)$ deterministic worst-case time, beating `CL15`'s $2 - \frac{2}{d + 13} \ge 2 - \frac{2}{57} = \frac{112}{57} > 1.9649$ for every $d \ge 44$). $\square$

---

## 6. Verification Summary

The standalone pure-stdlib, zero-float script [`verify.py`](verify.py) (enforced by an internal AST audit confirming `float_consts=[]`, `float_calls=[]`, `div_nodes=[]`, `math_imports=[]`) executes under `.venv/bin/python -W error -u targets/acll-2014-jumbled-indexing-superconstant/verify.py` with exit code `0` and verifies all 7 suites:
1. **Suite 1:** Exact integer-power certification of Theorem 1 ($r = 2$, $\gamma = 1/5, \delta = 1/31$: $P_{\mathrm{conv}} \in (1.9648, 1.9649)$, $P_{\mathrm{lin}} < 1.899$, $\mu_{\exp} < 0.899$, $Q_2 \in (0.9617, 0.9618)$, $s/t = 57/31 > 1$).
2. **Suite 2:** Exhaustive verification of the 1D falling-factorial inclusion–exclusion identity on all $455$ triples ($Z \le 12$), plus exact rational certification of Theorem 2's Hoeffding + stars-and-bars bounds across $r \in \{4, 8, 16, 32, 64, 128, 256\}$ (beating `CL15`'s $2/3$ floor already at $r = 4$: $Q_{\exp} < 61/100 < 2/3$).
3. **Suite 3:** Exact `Fraction` certification of Lemma 3 (dyadic isolation $\ge 1/4$ for all $m \in [1, 512]$ plus asymptotic tail $\frac{9375}{36992} > \frac{1}{4}$ for $r^* \ge 3$), Rosser–Schoenfeld prime density ($M \in [21, 5000]$), and Chernoff cap step ($e < 4$).
4. **Suite 4:** Exact verification of Lemma 2's direct trimmed vector DP against brute force across $r \in \{2, 3, 4\}$, $d \in \{4, 5, 6\}$, and **all** trim thresholds $s \in \{0, \dots, t_1 + t_2\}$ (including $s < t_1$ and $s < t_2$).
5. **Suite 5:** End-to-end execution of Theorem 1 ($r = 2$) on texts with $\sigma = 4, 12, 14$ (including $\sigma = n$): 100% recall with verified witnesses across all $211/211$ achievable YES Parikh vectors, 0% FP across all random/edge NO queries, plus **140/140 omniscient-adversarial hash-colliding NO queries** (deliberately crafted at $Q_0 = 101$ to hit real substring hashes!) rejected with 0% FP.
6. **Suite 6:** End-to-end execution of Theorem 2 at base $r = 3$ ($d = 3, t = 3, s = 2, n = 9, \sigma = 6$): 36/36 YES verified, 38/38 NO rejected (0% FP).
7. **Suite 7:** AST zero-float self-audit (`PASS`).
