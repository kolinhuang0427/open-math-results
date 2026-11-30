# Proof: Equivalence of `plogon` Dimension and `plogon` Compressibility

**Target:** `targets/mayordomo-0903.4101-plogon-dimension-compressibility/`
**Primary source:** Elvira Mayordomo, Philippe Moser, and Sylvain Perifel, *Polylog space compression, pushdown compression, and Lempel-Ziv are incomparable*, `arXiv:0903.4101v1` (`main.tex`, `L734–767`, `L1185–1212`, `L2251–2261`), *Theory of Computing Systems* **48**(4):731–766 (May 2011).
**Dimension/gambler reference:** P. Albert, E. Mayordomo, and P. Moser, *Bounded pushdown dimension vs Lempel Ziv information density* (`[BPDD]`, `arXiv:0704.2386v1`, `L380–605`).

---

## Summary of Main Results

We resolve the open question of Mayordomo–Moser–Perifel (`0903.4101v1`, `L2251–2261`) completely across both natural complexity interpretations:

1. **Theorem 1 (Unconditional Positive Equivalence under Verbatim `DSPACE(polylog |w|)` `plogon`, Reading A):**
   Under the exact formal definition of `plogon` transducers in `0903.4101v1` (`L734–754`, Hartmanis–Immerman–Mahaney 1-way Turing machines using $\le (\log_2 |w|)^c$ work-tape space, with no polynomial-time restriction), `plogon` Hausdorff/packing dimensions coincide identically with `plogon` best-case/worst-case compressibility for every infinite sequence $S \in \Sigma^\infty$:
   $$\dim_{\mathrm{plogon}}(S) = \rho_{\mathrm{plogon}}(S) \qquad \text{and} \qquad \mathrm{Dim}_{\mathrm{plogon}}(S) = R_{\mathrm{plogon}}(S).$$
   Moreover, the equivalence holds even when `plogon` predictors/gamblers are **`|w|`-oblivious** (receiving only the streamed prefix $S[0..t-1]$ without any horizon $|w|$), at a fixed-exponent space jump from compressor space $O(\log^c |w|)$ to predictor space $O(\log^{c+2} t)$.

2. **Proposition 2 (Conditional Separation under Polynomial-Time Streaming `plogon`, Reading B):**
   If one imposes a polynomial-time constraint (`DSPACE(polylog n) \cap P`, motivated by streaming algorithms `L727–730` and explaining the `[DIC]` analogy at `L2258–2261`), then predictors still convert into `ILplog` compressors in $O(\log^{\max(c,1)} n)$ space and $\tilde{O}(n)$ time, **but** the converse fails conditionally under any uniformly $(2^{m^\gamma}, 2^{-m^\gamma})$-secure pseudorandom generator $G : \{0,1\}^m \to \{0,1\}^{2m}$ ($\gamma \in (0, 1)$) computable in $O(m)$ space and $\mathrm{poly}(m)$ time, via per-epoch seed lengths $m_k = k^a$ ($a = \lceil 1/\gamma \rceil + 1$, workspace $O(\log^a n)$), yielding rate $\frac{1}{3}$ compression vs. $\ge \frac{2}{3}$ log-loss rate.

---

## 1. Formal Definitions and Preliminaries

Let $\Sigma$ be a finite alphabet of cardinality $m = |\Sigma| \ge 2$, identified with $\{0, 1, \dots, m-1\}$. For $w \in \Sigma^*$, write $|w|$ for its length and $w[0..t-1]$ for its $t$-symbol prefix.

### 1.1 `plogon` Transducers and Compressibility (`0903.4101v1`, `L734–767`)
A Turing machine $M$ is a **`plogon` transducer** (with exponent $c \ge 1$) if for every input $w \in \Sigma^*$:
1. $M(w)$ reads its input tape one-way from left to right (terminated by endmarker $\#$), never moving left;
2. $M(w)$ is given $|w|$ written in binary on a special read-only tape at the start of computation;
3. $M(w)$ writes its output from left to right on a write-only output tape;
4. $M(w)$ uses total work-tape memory bounded by $(\log_2 |w|)^c$ bits (for $|w| \ge 2$; $O(1)$ space for $|w| \le 1$).

A `plogon` transducer $C : \Sigma^* \to \Sigma^*$ is an **information-lossless `plogon` compressor** (`ILplog`) if $C$ is one-to-one on $\Sigma^*$. Note (`L747–748`) that $C$ need not be prefix-free and need not be an extender ($C(wx)$ need not extend $C(w)$). The best-case and worst-case `plogon` compression ratios of $S \in \Sigma^\infty$ are
$$\rho_C(S) = \liminf_{n \to \infty} \frac{|C(S[0..n-1])|}{n}, \qquad R_C(S) = \limsup_{n \to \infty} \frac{|C(S[0..n-1])|}{n},$$
$$\rho_{\mathrm{plogon}}(S) = \inf \{ \rho_C(S) \mid C \in \mathrm{ILplog} \}, \qquad R_{\mathrm{plogon}}(S) = \inf \{ R_C(S) \mid C \in \mathrm{ILplog} \}.$$

### 1.2 `plogon` Predictors, $s$-Gales, and Dimensions (`[BPDD]` `L380–605`)
Following `[FSD]`, `[Hitchcock:PHD]`, and `[BPDD]` (`0704.2386`, `L430–465`), a **`plogon` predictor (gambler)** $P$ (with exponent $c' \ge 1$) is a one-way Turing machine reading $w \in \Sigma^*$ left to right using at most $O(\log^{c'} |u|)$ work-tape space after reading prefix $u$ (either `|w|`-oblivious, or receiving $|w|$ on a special tape), emitting after each prefix $u$ a nonvanishing rational probability distribution $\beta_P(u) \in \Delta_{\mathbb{Q}}(\Sigma)$ ($\beta_P(u)(b) > 0$ for all $b \in \Sigma$, $\sum_{b \in \Sigma} \beta_P(u)(b) = 1$, encoded as reduced/fixed-precision integer ratios in $O(\log^{c'} |u|)$ bits).

For any $s \in [0, \infty)$, the induced **`plogon` $s$-gale** $d_P^{(s)} : \Sigma^* \to (0, \infty)$ is defined recursively by $d_P^{(s)}(\lambda) = 1$ and $d_P^{(s)}(ub) = m^s \beta_P(u)(b) d_P^{(s)}(u)$, so $\sum_{b \in \Sigma} d_P^{(s)}(ub) = m^s d_P^{(s)}(u)$ holds identically and
$$\log_m d_P^{(s)}(w) = s|w| - \sum_{t=0}^{|w|-1} \bigl(-\log_m \beta_P(w[0..t-1])(w_t)\bigr).$$
(Remark: As in finite-state and bounded-pushdown dimension, the machine computes only the local bet $\beta_P(u)$ using polylog space; $d_P^{(s)}(w)$ is its accumulated mathematical capital, which cannot be stored explicitly in $o(|w|)$ space.) The `plogon` Hausdorff and packing dimensions of $S \in \Sigma^\infty$ are
$$\dim_{\mathrm{plogon}}(S) = \inf \bigl\{ s \ge 0 \mid \exists P \text{ `plogon` s.t. } \limsup_{n \to \infty} d_P^{(s)}(S[0..n-1]) = \infty \bigr\} = \inf_P \liminf_{n \to \infty} \frac{\mathcal{L}_P(S[0..n-1])}{n},$$
$$\mathrm{Dim}_{\mathrm{plogon}}(S) = \inf \bigl\{ s \ge 0 \mid \exists P \text{ `plogon` s.t. } \liminf_{n \to \infty} d_P^{(s)}(S[0..n-1]) = \infty \bigr\} = \inf_P \limsup_{n \to \infty} \frac{\mathcal{L}_P(S[0..n-1])}{n},$$
where $\mathcal{L}_P(w) = \sum_{t=0}^{|w|-1} (-\log_m \beta_P(w[0..t-1])(w_t))$ is cumulative log-loss in base $m$.

*Equivalence of the two formulas:* If $\frac{1}{n}\mathcal{L}_P(S[0..n-1]) \le s_0$ infinitely often (resp. for all large $n$), then for every $s > s_0$, $\log_m d_P^{(s)}(S[0..n-1]) \ge (s - s_0)n \to \infty$ along those $n$. Conversely, if $d_P^{(s)}(S[0..n-1]) \ge 1$, then $\mathcal{L}_P(S[0..n-1]) \le sn$. (Notice that any vanishing rational bet $\beta$ can first be smoothed to $\tilde{\beta}(u)(b) = (1 - \delta_t)\beta(u)(b) + \delta_t/m$ with $\delta_t = 1/\lceil \log_2(t+2) \rceil$, adding $O(1/\log t) \to 0$ log-loss per step.)

---

## 2. Proof of Theorem 1 (Reading A: Verbatim `DSPACE(polylog |w|)` `plogon`)

### 2.1 Direction 1: `plogon` Predictor $\implies$ `ILplog` Compressor
We show that for every `plogon` predictor $P$ using space $O(\log^c n)$ (whether `|w|`-oblivious or `|w|`-aware), there is an `ILplog` compressor $C_P : \Sigma^* \to \Sigma^*$ running in work-tape space $O(\log^{\max(c,1)} |w|)$ such that for all $w \in \Sigma^*$ of length $n = |w| \ge 2$:
$$|C_P(w)| \le \mathcal{L}_P(w) + O\left(\frac{n}{\log_2 n}\right) + O(\log_2 n).$$
Consequently, $\rho_{\mathrm{plogon}}(S) \le \dim_{\mathrm{plogon}}(S)$ and $R_{\mathrm{plogon}}(S) \le \mathrm{Dim}_{\mathrm{plogon}}(S)$.

**Construction of $C_P$ (Base-$m$ Streaming Integer Arithmetic Coding):**
On input $w \in \Sigma^n$ with $n = |w|$ given on the special tape:
1. **Prefix-free length header:** At $t = 0$, compute the base-$m$ representation of $n+1$ of length $k = \lfloor \log_m(n+1) \rfloor + 1$ (leading digit in $\{1,\dots,m-1\}$) and emit $0^{k-1}$ followed by those $k$ base-$m$ digits. This header $\gamma_m(n+1)$ has length $2k - 1 = O(\log n)$, is strictly prefix-free over $\Sigma^*$, and takes $O(\log n)$ workspace. If $n = 0$, halt.
2. **Finite-precision arithmetic coder state:** Choose working precision $B = 2 \lceil \log_m(n+2) \rceil + 6 = O(\log n)$, and set $M_B = m^B$, $D_1 = m^{B-1}$, $D_2 = m^{B-2}$, and quantization denominator $\mathrm{tot} = m^{B-2}$. Maintain integers $0 \le \mathrm{low} \le \mathrm{high} < M_B$ initialized to $\mathrm{low} = 0$, $\mathrm{high} = M_B - 1$, and integer $\mathrm{underflow} \in [0, B n]$ (since $\mathrm{rng} \le m^B$ and $\mathrm{rng} > \mathrm{tot} = m^{B-2}$ allow at most $B$ renormalization shifts per input symbol), plus the state of $P$ (total space $2B\lceil \log_2 m \rceil + \lceil \log_2(Bn + 1)\rceil + O(\log^c n) = O(\log^{\max(c,1)} n)$ bits).
3. **Encoding loop ($t = 0, \dots, n-1$):**
   - Query $P$ on $w[0..t-1]$ for $\beta_P = (p_0, \dots, p_{m-1}) \in \Delta_{\mathbb{Q}}(\Sigma)$. Smooth with $\delta_n = 1/\max(4, \lceil \log_2(n+2) \rceil)$ via $\tilde{p}_b = (1-\delta_n)p_b + \delta_n/m$.
   - Quantize $(\tilde{p}_0, \dots, \tilde{p}_{m-1})$ to integer counts $c_b \ge 1$ with $\sum_{b=0}^{m-1} c_b = \mathrm{tot} = m^{B-2}$ by setting $c_b = \max\bigl(1, \lfloor \tilde{p}_b \cdot (\mathrm{tot} - m) \rfloor\bigr)$ and adding the remainder $\mathrm{tot} - \sum_b c_b \ge 0$ to $\arg\max_b \tilde{p}_b$ (so every symbol gets $\ge 1$ and $c_b \ge \tilde{p}_b (\mathrm{tot} - m) - 1$).
   - Let $\mathrm{rng} = \mathrm{high} - \mathrm{low} + 1$, cumulative prefix sums $C_0 = 0$, $C_{b+1} = C_b + c_b$ ($C_m = \mathrm{tot}$). Update the interval for symbol $b = w_t$ to
     $$\mathrm{new\_low} = \mathrm{low} + \left\lfloor \frac{\mathrm{rng} \cdot C_b}{\mathrm{tot}} \right\rfloor, \qquad \mathrm{new\_high} = \mathrm{low} + \left\lfloor \frac{\mathrm{rng} \cdot C_{b+1}}{\mathrm{tot}} \right\rfloor - 1.$$
     Since $\mathrm{rng} > \mathrm{tot} = m^{B-2}$ (loop invariant below) and $c_b \ge 1$, the subintervals partition $[\mathrm{low}, \mathrm{high}]$ into $m$ nonempty disjoint intervals, and $\mathrm{new\_high} - \mathrm{new\_low} + 1 \ge \lfloor \mathrm{rng} \cdot c_b / \mathrm{tot} \rfloor \ge \lfloor \mathrm{rng} / \mathrm{tot} \rfloor \ge 1$.
   - **Renormalization loop:** Repeat while either of the following holds, setting $d_L = \lfloor \mathrm{low} / D_1 \rfloor$ and $d_H = \lfloor \mathrm{high} / D_1 \rfloor$:
     - *(E1: matching leading digit $d_L = d_H$):* Emit digit $d_L$. If $\mathrm{underflow} > 0$, observe that E3 below preserves the exact pair $(d_{\mathrm{prev}}, d_{\mathrm{prev}} + 1)$ as the leading digit possibilities, so whenever E1 exits an E3 chain, either $d_L = d_{\mathrm{prev}}$ (emit $\mathrm{underflow}$ copies of $m-1$) or $d_L = d_{\mathrm{prev}} + 1$ (emit $\mathrm{underflow}$ copies of $0$); reset $\mathrm{underflow} = 0$, and scale $\mathrm{low} \leftarrow m(\mathrm{low} - d_L D_1)$, $\mathrm{high} \leftarrow m(\mathrm{high} - d_L D_1) + m - 1$.
     - *(E3: straddle near boundary $(d_L+1)D_1$):* Trigger if $d_H = d_L + 1$, $\mathrm{low} \bmod D_1 \ge (m-1)D_2$, and $\mathrm{high} \bmod D_1 < D_2$. Increment $\mathrm{underflow} \leftarrow \mathrm{underflow} + 1$ (storing $d_{\mathrm{prev}} = d_L$ only if $\mathrm{underflow}$ transitions $0 \to 1$, noting that subsequent E3 steps satisfy $d_L = d_{\mathrm{prev}}$ identically!), and apply
       $$\mathrm{low} \leftarrow m \cdot \mathrm{low} - (m-1)(d_L+1)D_1, \qquad \mathrm{high} \leftarrow m \cdot \mathrm{high} - (m-1)(d_L+1)D_1 + m - 1.$$
       Algebraic check: if $d_L D_1 + (m-1)D_2 \le \mathrm{low} < (d_L+1)D_1 \le \mathrm{high} < (d_L+1)D_1 + D_2$, then $d_L D_1 \le \mathrm{low}' < (d_L+1)D_1 \le \mathrm{high}' < (d_L+2)D_1 \le m^B$ (since $d_L + 1 = d_H \le m - 1 \implies d_L + 2 \le m$). Thus $0 \le \mathrm{low}' \le \mathrm{high}' < M_B$ is preserved, and the subinterval centers on $(d_L+1)D_1$ with width multiplied by $m$.
   - When the loop stops, neither E1 nor E3 holds, so either $d_H \ge d_L + 2$ (hence $\mathrm{rng} > D_1 \ge D_2$) or $d_H = d_L + 1$ with $\mathrm{low} \bmod D_1 < (m-1)D_2$ or $\mathrm{high} \bmod D_1 \ge D_2$ (hence $\mathrm{rng} > D_2$). Thus the invariant $\mathrm{high} - \mathrm{low} + 1 > D_2 = \mathrm{tot}$ holds before every input symbol!
4. **Unambiguous flush after symbol $n-1$:** Since E1 did not trigger, $d_H \ge d_L + 1$. Either $\mathrm{low} \bmod D_1 < (m-1)D_2$ (emit $d_L$, then $\mathrm{underflow}+1$ copies of $m-1$) or $d_H \ge d_L + 2$ or $\mathrm{high} \bmod D_1 \ge D_2$ (in either of the latter two cases $\mathrm{high} \ge (d_L + 1)D_1 + D_2$, so emit $d_L + 1$, then $\mathrm{underflow}+1$ copies of $0$).

**Injectivity and Output Length Bound:**
- *1-to-1 on $\Sigma^*$:* From $C_P(w)$, the prefix-free header $\gamma_m(n+1)$ uniquely recovers $n = |w|$ and the start of the payload. Trailing omitted digits correspond to padding with $0$'s, which under the flush places the fractional value strictly inside the final subinterval $[\mathrm{low}_n, \mathrm{high}_n]$ inside every intermediate partition $[\mathrm{low}_t, \mathrm{high}_t]$ (each step partitions cleanly because $c_b \ge 1$ and $\mathrm{rng} > \mathrm{tot}$). Therefore a deterministic decoder recovers $w_0, \dots, w_{n-1}$ uniquely.
- *Length bound:* Every E1 or E3 shift multiplies $\mathrm{rng}$ by $m$ and accounts for $1$ payload digit (either emitted immediately by E1 or stored in $\mathrm{underflow}$ to be emitted at the next E1 or final flush). Writing $L_{\mathrm{shifts}}$ for the total number of E1 and E3 shifts before the final flush, the unshifted remaining interval satisfies $\frac{\mathrm{high} - \mathrm{low} + 1}{m^B} \le 1$, so
  $$m^{-L_{\mathrm{shifts}}} \ge m^{-L_{\mathrm{shifts}}} \frac{\mathrm{high} - \mathrm{low} + 1}{m^B} \ge \prod_{t=0}^{n-1} \frac{\lfloor \mathrm{rng}_t \cdot c_{w_t} / \mathrm{tot} \rfloor}{\mathrm{rng}_t} \ge \prod_{t=0}^{n-1} \left(\frac{c_{w_t}}{\mathrm{tot}} - \frac{1}{\mathrm{rng}_t}\right).$$
  Since $\mathrm{rng}_t > m^{B-2}$ and $c_{w_t} \ge \tilde{p}_{w_t}(\mathrm{tot} - m) - 1$ with $\tilde{p}_{w_t} \ge \delta_n / m \ge \frac{1}{m(\log_2 n + 4)}$ while $\mathrm{tot} = m^{B-2} \ge m^4 n^2$, we have $\frac{c_{w_t}}{\mathrm{tot}} - \frac{1}{\mathrm{rng}_t} \ge \tilde{p}_{w_t} \bigl(1 - O(\frac{\log n}{n^2})\bigr) \ge (1 - \delta_n)(1 - O(\frac{\log n}{n^2})) p_{w_t}$. Taking $-\log_m$, adding $\gamma_m(n+1)$ ($O(\log n)$) and the $+2$ non-underflow flush digits (total payload digits $= L_{\mathrm{shifts}} + 2$), we obtain
  $$|C_P(w)| \le \sum_{t=0}^{n-1} (-\log_m p_{w_t}) - n \log_m(1 - \delta_n) + O(\log_2 n) = \mathcal{L}_P(w) + O\left(\frac{n}{\log_2 n}\right) + O(\log_2 n).$$

---

### 2.2 Direction 2: `ILplog` Compressor $\implies$ `|w|`-Oblivious `plogon` Predictor
Let $C : \Sigma^* \to \Sigma^*$ be ANY `ILplog` compressor running in work-tape space $\le (\log_2 |w|)^c$ ($c \ge 1$). We construct a single **`|w|`-oblivious `plogon` predictor** $P_C$ running in work-tape space $O(\log^{c+2} t)$ such that for all sufficiently large $M$,
$$\mathcal{L}_{P_C}(S[0..M-1]) \le |C(S[0..M-1])| + O\left(\frac{M}{\log_2^2 M}\right) + O\left(\frac{M \log_2 \log_2 M}{\log_2 M}\right).$$
Dividing by $M$ and taking $\liminf_{M \to \infty}$ and $\limsup_{M \to \infty}$ gives $\dim_{\mathrm{plogon}}(S) \le \rho_C(S)$ and $\mathrm{Dim}_{\mathrm{plogon}}(S) \le R_C(S)$; taking the infimum over $C \in \mathrm{ILplog}$ proves $\dim_{\mathrm{plogon}}(S) \le \rho_{\mathrm{plogon}}(S)$ and $\mathrm{Dim}_{\mathrm{plogon}}(S) \le R_{\mathrm{plogon}}(S)$.

#### Step 1: Fixed-Length Prefix-Extender Decomposition & Loop/Kraft Bounds (`0903.4101v1`, `L739, L1193–1207`)
Fix any total input length $M \ge 16$. Denote by $\mathcal{S}_M$ the set of all non-output-tape instantaneous configurations of $C$ (control state $q \in Q$, work-tape content of $\le \lfloor \log_2^c M \rfloor$ bits and work head position, and read-only special-tape head position on the $\lceil \log_2 M \rceil$-bit binary representation of $M$). Because the output tape is write-only (`L739`) and the input tape is 1-way (`L737`), while reading symbols $0 \dots M-1$ (before reaching endmarker $\#$), $C$'s future transition and output behavior depend ONLY on the current configuration $s \in \mathcal{S}_M$ and $M$:
$$|\mathcal{S}_M| \le |Q| \cdot \bigl(\lfloor \log_2^c M \rfloor + 1\bigr) \cdot \bigl(\lceil \log_2 M \rceil + 2\bigr) \cdot |\Gamma|^{\lfloor \log_2^c M \rfloor} = 2^{O(\log_2^c M)}.$$
Likewise, between reading consecutive input symbols (before encountering $\#$), any halting branch of $C$ can take at most $T_{\max}(M) := |\mathcal{S}_M|$ steps; exceeding $T_{\max}(M)$ steps without advancing the input head implies an infinite configuration cycle.

Let $s^{(t)} \in \mathcal{S}_M$ denote the configuration of $C$ on input $S[0..M-1]$ just as the input head moves onto position $t < M$, and let $C(s, y, M) \in \Sigma^*$ denote the output emitted by $C$ while consuming block $y \in \Sigma^W$ starting from configuration $s$ (with $M$ on the special tape, provided $t + W < M$ so $\#$ is not reached). Because $C$'s output tape is write-only left-to-right, for any partition of $[0, M-1]$ into disjoint windows $[t_r, t_r + W_r - 1]$ ($t_r + W_r < M$):
$$\sum_r |C(s^{(t_r)}, S[t_r .. t_r + W_r - 1], M)| \le |C(S[0..M-1])|.$$
(Any output written before reading $S[0]$ or after reading the last window is nonnegative and only increases the right-hand side.)

**Lemma 2.1 (Truncated 1-to-1 Kraft Bound for Reachable Configurations).**
*Suppose $s = s^{(t_r)}$ is reachable by prefix $b = S[0..t_r-1]$ on length $M$, and $t_r + W < M$. Then for every $y \in \Sigma^W$, $C(s, y, M)$ advances past $y$ within $\le T_{\max}(M)$ steps per symbol, and the truncated Kraft sum*
$$\sigma(s, \Sigma^W, M) := \sum_{y \in \Sigma^W} m^{-\min(|C(s, y, M)|, 2W)}$$
*satisfies $\sigma(s, \Sigma^W, M) \le |\mathcal{S}_M| \cdot (2W + 1) + 1$.*

*Proof of Lemma 2.1.* Fix any $y \in \Sigma^W$ and set $z = 0^{M - t_r - W} \in \Sigma^{\ge 1}$. Since $byz \in \Sigma^M$ and $C$ is total and 1-to-1 on $\Sigma^*$, $C$ halts on $byz$. Moreover, $C$ cannot halt *early* before its input head moves past $y$: otherwise $|z| = M - t_r - W \ge 1$ and $|\Sigma| \ge 2$ would give distinct inputs $by0^{|z|} \ne by1^{|z|}$ reaching halt before ever reading $z$, forcing $C(by0^{|z|}) = C(by1^{|z|})$ and contradicting injectivity of $C$. Thus $C(s, y, M)$ must cross all $W$ symbols of $y$ in $\le T_{\max}(M)$ steps per symbol, reaching configuration $s^y \in \mathcal{S}_M$. Next, suppose two strings $y, y' \in \Sigma^W$ satisfy both $C(s, y, M) = C(s, y', M)$ and $s^y = s^{y'}$. Then on inputs $byz$ and $by'z$ (both of length $M$): $C$ emits identical prefixes before $y/y'$, emits identical $C(s, y, M) = C(s, y', M)$ across the window, enters identical configuration $s^y = s^{y'}$, and consumes identical suffix $z\#$, producing $C(byz) = C(by'z)$ (`0903.4101v1`, `L1203–1207`). Injectivity of $C$ forces $y = y'$. Partitioning $\Sigma^W$ by length $|p_y| = \ell \le 2W$ versus $|p_y| > 2W$:
- For $|p_y| > 2W$, there are at most $m^W$ strings in $\Sigma^W$, contributing $\le m^W \cdot m^{-2W} = m^{-W} \le 1$.
- For fixed $s' \in \mathcal{S}_M$ and each $\ell \in \{0, 1, \dots, 2W\}$, at most $m^\ell$ strings $y$ with $s^y = s'$ can share $|C(s, y, M)| = \ell$, each contributing $m^{-\ell}$. Summing over $\ell = 0 \dots 2W$ and all $s' \in \mathcal{S}_M$ gives $\le |\mathcal{S}_M| (2W + 1)$.
Combining both terms yields $\sigma(s, \Sigma^W, M) \le |\mathcal{S}_M| (2W + 1) + 1$. $\square$

#### Step 2: Construction of the `|w|`-Oblivious Windowed Mixture Predictor $P_C$
Set $t_0 = 4$. For $r = 0, 1, 2, \dots$, let $\ell_r := \lceil \log_2 t_r \rceil$ (the binary bit-length of $t_r - 1$, trivially $O(\log t_r)$-space computable), and let window $r$ cover positions $[t_r, t_r + W_r - 1]$ with window length
$$W_r := \ell_r^{c+2}, \qquad t_{r+1} := t_r + W_r.$$
For $t < 4$, output uniform $\beta_{P_C}(u)(b) = 1/m$. Inside window $r$, having read prefix $x^{(r)}_{<i} = S[t_r .. t_r + i - 1]$ ($0 \le i < W_r$), $P_C$ predicts $S[t_r + i]$ as follows:
1. Define the horizon search range $M_{\mathrm{lo}} = t_r + W_r + 1$ and $M_{\mathrm{hi}} = 2 t_r \ell_r$ (if $M_{\mathrm{hi}} < M_{\mathrm{lo}}$, default to uniform $1/m$). Let $\mathcal{C}_r = \{ (M', s) : M_{\mathrm{lo}} \le M' \le M_{\mathrm{hi}},\ s \in \mathcal{S}_{M'} \}$; clearly $N_r := |\mathcal{C}_r| \le 2 t_r \ell_r \cdot 2^{O(\log_2^c(2 t_r \ell_r))} = 2^{O(\log_2^c t_r)}$.
2. Initialize integer accumulators $\mathrm{acc}_b = 0$ for each $b \in \Sigma$ and surviving candidate counter $K_r = 0$.
3. Loop sequentially over all $(M', s) \in \mathcal{C}_r$:
   - Loop over all $y \in \Sigma^{W_r}$, simulating $C(s, y, M')$ using a step counter capped at $T_{\max}(M')$ per input symbol:
     - **Loop / early-halt / space discard rule:** If any $y \in \Sigma^{W_r}$ exceeds $T_{\max}(M')$ steps without advancing past $y$, halts *early* before crossing all $W_r$ symbols of $y$, or attempts to access more than $\lfloor \log_2^c M' \rfloor$ work-tape cells, abort $(M', s)$ and skip to the next candidate.
     - Otherwise accumulate the exact integer denominator numerator $S_\sigma = \sum_{y \in \Sigma^{W_r}} m^{2W_r - \min(|C(s, y, M')|, 2W_r)}$ (so $\sigma(s, \Sigma^{W_r}, M') = S_\sigma / m^{2W_r}$) and, for each $b \in \Sigma$, the conditional sub-numerators $S_b = \sum_{y \in x^{(r)}_{<i} b \Sigma^{W_r - i - 1}} m^{2W_r - \min(|C(s, y, M')|, 2W_r)}$.
   - **Kraft discard rule:** Check whether $S_\sigma \le m^{2W_r} \bigl(|\mathcal{S}_{M'}|(2W_r + 1) + 1\bigr)$ (with $S_\sigma > 0$). If violated, **discard** $(M', s)$ and skip to the next candidate.
   - Otherwise increment $K_r \leftarrow K_r + 1$ and add the fixed-point $4W_r$-digit scaled probabilities:
     $$\mathrm{acc}_b \leftarrow \mathrm{acc}_b + \left\lfloor \frac{S_b \cdot m^{4W_r}}{S_\sigma} \right\rfloor \qquad (b \in \Sigma).$$
4. If $K_r = 0$ or $\sum_a \mathrm{acc}_a = 0$, emit uniform $1/m$; otherwise emit the smoothed distribution ($\delta_r = \frac{1}{2 W_r}$)
   $$\beta_{P_C}\bigl(S[0..t_r + i - 1]\bigr)(b) = \left(1 - \frac{1}{2 W_r}\right) \frac{\mathrm{acc}_b}{\sum_{a \in \Sigma} \mathrm{acc}_a} + \frac{1}{2 m W_r} \in \Delta_{\mathbb{Q}}(\Sigma).$$

#### Step 3: Exact Work-Tape Space Verification ($O(\log^{c+2} t)$ bits)
At step $t = t_r + i$ ($t_r \le t < t_r + W_r$, noting $\log t_r = \Theta(\log t)$ and $M' \le 2 t_r \log_2 t_r$):
- Global step counter `t`, window boundary `t_r`, `W_r`, offset `i`: $O(\log t)$ bits.
- Window prefix buffer $x^{(r)}_{<i}$: at most $W_r \lceil \log_2 m \rceil = O(\log^{c+2} t)$ bits.
- Outer loop `(M', s)` and step counter `<= T_{\max}(M')`: $O(\log t + \log^c M') = O(\log^c t)$ bits.
- Inner loop string $y \in \Sigma^{W_r}$ and $C$'s simulated work tape/heads: $O(W_r + \log^c M') = O(\log^{c+2} t)$ bits.
- Truncated length register $\min(|C(s,y,M')|, 2W_r)$: $O(\log W_r) = O(\log\log t)$ bits.
- `S_\sigma` and `S_b` ($b \in \Sigma$): bounded by $m^{3W_r}$, requiring $\le 3 W_r \lceil \log_2 m \rceil + 1 = O(\log^{c+2} t)$ bits.
- `K_r <= N_r`: $O(\log^c t)$ bits.
- `acc_b` ($b \in \Sigma$): each summand $\le m^{4W_r}$, summed over $K_r \le N_r = 2^{O(\log^c t)}$ candidates, so $\mathrm{acc}_b \le N_r m^{4W_r}$, requiring $4 W_r \lceil \log_2 m \rceil + O(\log^c t) = O(\log^{c+2} t)$ bits.
Summing all registers, $P_C$ uses at most $O(\log^{c+2} t)$ bits of work-tape space, independently of any future input length $|w|$.

#### Step 4: Log-Loss Analysis and Convergence Proof
Fix any large $M$ (so $M / \log_2 M \ge 4$ and $2 t_r \ell_r \ge M$ whenever $t_r \ge M / \log_2 M$; indeed $2 \frac{M}{\log_2 M} \log_2(\frac{M}{\log_2 M}) = 2M(1 - \frac{\log_2\log_2 M}{\log_2 M}) \ge M$ for all $M \ge 16$).
Partition $[0, M-1]$ into:
- **Good interior windows** $\mathcal{G}_M = \{ r : M/\log_2 M \le t_r \text{ and } t_r + W_r < M \}$,
- **Uncovered prefix + tail positions** $[0, M-1] \setminus \bigcup_{r \in \mathcal{G}_M} [t_r, t_r + W_r - 1]$, of total cardinality at most $\frac{M}{\log_2 M} + 2 \lceil \log_2 M \rceil^{c+2} + 1 = O(\frac{M}{\log_2 M})$.

On every uncovered bit, $\beta_{P_C}(u)(b) \ge \frac{1}{2 m W_r} \ge \frac{1}{2m \lceil \log_2 M \rceil^{c+2}}$, so the log-loss per uncovered bit is at most $\log_m(2m) + (c+2)\log_m \lceil \log_2 M \rceil = O(\log\log M)$. Thus all uncovered bits contribute at most
$$O\left(\frac{M \log_2 \log_2 M}{\log_2 M}\right) = o(M).$$

Now fix any good window $r \in \mathcal{G}_M$, and write $x = x^{(r)} = S[t_r .. t_r + W_r - 1]$.
1. Because $t_r \ge M / \log_2 M$ and $t_r + W_r < M$, we have $M \in [M_{\mathrm{lo}}, M_{\mathrm{hi}}]$. By Lemma 2.1, the true reachable configuration $(M, s^{(t_r)})$ terminates cleanly and passes the Kraft filter, so $K_r \ge 1$ and $(M, s^{(t_r)})$ survives in the mixture!
2. Let $q_{(M', s)}(A) := \sum_{y \in A} \frac{m^{-\min(|C(s,y,M')|, 2W_r)}}{\sigma(s, \Sigma^{W_r}, M')}$ be the exact normalized probability distribution of each surviving candidate $(M', s)$, and let $Q_r(A) := \frac{1}{K_r} \sum_{\text{surviving }(M',s)} q_{(M',s)}(A)$.
3. At step $i \in \{0, \dots, W_r - 1\}$ inside window $r$, let $\mathrm{acc}_b^{(i)}$ be the integer accumulator for prefix $x_{<i} b$, and write $T^{(i)} := \sum_{a \in \Sigma} \mathrm{acc}_a^{(i)}$. Because $\mathrm{acc}_b^{(i)}$ rounds $K_r m^{4W_r} Q_r(x_{<i} b \Sigma^{W_r - i - 1})$ down by at most $K_r$, we have:
   - $\mathrm{acc}_{x_i}^{(i)} \ge K_r m^{4W_r} Q_r(x_{\le i} \Sigma^{W_r - i - 1}) - K_r$;
   - For $i = 0$: $T^{(0)} \le K_r m^{4W_r} Q_r(\Sigma^{W_r}) = K_r m^{4W_r}$;
   - For $i \ge 1$: $T^{(i)} \le K_r m^{4W_r} Q_r(x_{<i} \Sigma^{W_r - i}) \le \mathrm{acc}_{x_{i-1}}^{(i-1)} + m K_r$.
   Moreover, for every $0 \le i < W_r$, the single surviving candidate $(M, s^{(t_r)})$ alone guarantees
   $$Q_r(x_{\le i} \Sigma^{W_r - i - 1}) \ge \frac{1}{K_r} q_{(M, s^{(t_r)})}(x) \ge \frac{m^{-2W_r}}{N_r \cdot \bigl(|\mathcal{S}_M|(2W_r+1)+1\bigr)} \ge m^{-2W_r - O(\log_2^c M)}.$$
   Since $W_r = \Theta(\log_2^{c+2} M) \gg \log_2^c M$, we have $m^{4W_r} Q_r(x_{\le i} \Sigma^{W_r - i - 1}) \ge m^{1.9 W_r} \gg m K_r$ for all large $M$, so both $\mathrm{acc}_{x_{i-1}}^{(i-1)} / T^{(i)} \ge 1 - O(m^{-1.8 W_r})$ for every $i \ge 1$ and $\mathrm{acc}_{x_{W_r-1}}^{(W_r-1)} \ge K_r m^{4W_r} Q_r(x) (1 - O(m^{-1.8 W_r}))$.
4. Multiplying the $W_r$ conditional probabilities across window $r$ telescopes cleanly:
   $$\prod_{i=0}^{W_r - 1} \beta_{P_C}\bigl(S[0..t_r+i-1]\bigr)(x_i) \ge \left(1 - \frac{1}{2W_r}\right)^{W_r} \frac{\mathrm{acc}_{x_{W_r - 1}}^{(W_r - 1)}}{T^{(0)}} \prod_{i=1}^{W_r - 1} \frac{\mathrm{acc}_{x_{i-1}}^{(i-1)}}{T^{(i)}} \ge e^{-1} \bigl(1 - O(W_r m^{-1.8 W_r})\bigr) Q_r(x).$$
5. Finally, using $Q_r(x) \ge \frac{1}{N_r} \cdot \frac{m^{-\min(|C(s^{(t_r)}, x, M)|, 2W_r)}}{|\mathcal{S}_M|(2W_r+1)+1}$, taking $-\log_m$ yields window log-loss:
   $$\sum_{i=0}^{W_r - 1} \bigl(-\log_m \beta_{P_C}(S[0..t_r+i-1])(x_i)\bigr) \le \min\bigl(|C(s^{(t_r)}, x, M)|, 2W_r\bigr) + \log_m N_r + \log_m\bigl(|\mathcal{S}_M|(2W_r+1)+1\bigr) + O(1).$$
   Notice $\min(|C(s^{(t_r)}, x, M)|, 2W_r) \le |C(s^{(t_r)}, x, M)|$, while $\log_m N_r + \log_m(|\mathcal{S}_M|(2W_r+1)+1) = O(\log_2^c M)$.
   Since there are at most $M / W_{\min}$ windows in $\mathcal{G}_M$, each with $W_r \ge \lceil (\log_2(M/\log_2 M))^{c+2} \rceil = \Theta(\log_2^{c+2} M)$, summing over all $r \in \mathcal{G}_M$ and adding the uncovered loss gives
   $$\mathcal{L}_{P_C}(S[0..M-1]) \le |C(S[0..M-1])| + \frac{M}{\Theta(\log_2^{c+2} M)} \cdot O(\log_2^c M) + O\left(\frac{M \log_2 \log_2 M}{\log_2 M}\right) = |C(S[0..M-1])| + o(M).$$
   This completes the proof of Theorem 1. $\blacksquare$

---

## 3. Reading B & Space-Hierarchy Remarks

### 3.1 Proposition 2 (Conditional Separation under `DSPACE(polylog n) \cap P`)
Suppose one restricts BOTH compressors and predictors to run in polynomial time alongside polylog space (`DSPACE(polylog n) \cap P`, as in streaming algorithms `[AlMaSz99, IndWoo05]`, `0903.4101v1` `L727–730`).
- Direction 1 (Section 2.1) already runs in $\tilde{O}(n)$ total time and $O(\log^{\max(c,1)} n)$ space.
- For Direction 2, assume a cryptographic pseudorandom generator $G : \{0,1\}^m \to \{0,1\}^{2m}$ computable in $O(m)$ space and $\mathrm{poly}(m)$ time that is uniformly $(2^{m^\gamma}, 2^{-m^\gamma})$-secure for some constant $\gamma \in (0, 1)$ (for instance $\gamma = 1/2$, following from any subexponentially secure one-way permutation via iterated Goldreich–Levin bits). Fix integer $a := \lceil 1/\gamma \rceil + 1$ (so $a\gamma > 1$), and for each dyadic epoch $E_k := [2^k, 2^{k+1})$ ($k \ge 1$) fix the per-epoch seed length $m_k := k^a$ (independent of total input length $|w|$). Partition each epoch $E_k$ into $B_k := \lfloor 2^k / (3 m_k) \rfloor$ full $3m_k$-bit blocks followed by $2^k \bmod (3m_k)$ remainder bits. Define the 1-way `ILplog` compressor $C_{\mathrm{prg}}$ on arbitrary $w \in \{0,1\}^n$ as follows:
  1. At $t = 0$, emit $\gamma_2(n+1)$ ($O(\log n)$ bits). Emit positions $0, 1$ (if $n \ge 2$) verbatim.
  2. Within each epoch $E_k \cap [0, n-1]$ ($1 \le k \le \lfloor \log_2 n \rfloor$): for each full $3m_k$-bit block $(y, r) \in \{0,1\}^{2m_k} \times \{0,1\}^{m_k}$ lying completely inside $[0, n-1]$, buffer $y$ in $2m_k = O(\log^a n)$ workspace, read $r$, check $y \stackrel{?}{=} G(r)$ in $\mathrm{poly}(m_k) = \mathrm{polylog}(n)$ time, and emit `'0' || r` ($m_k + 1$ bits) if $y = G(r)$ or `'1' || y || r` ($3m_k + 1$ bits) otherwise.
  3. Emit all epoch-end remainder bits ($2^k \bmod (3m_k) < 3m_k$ bits) and any partial trailing prefix of $w$ at the end of $[0, n-1]$ verbatim.

  Because $\gamma_2(n+1)$ specifies $n = |w|$ uniquely at the start, every epoch boundary, full block boundary, and verbatim remainder length is uniquely determined by the decoder. Hence $C_{\mathrm{prg}}$ is 1-to-1 on ALL of $\{0,1\}^*$, runs in $O(\log^a n)$ space and $\tilde{O}(n)$ time, and on any infinite sequence $S \in \{0,1\}^\infty$ whose full epoch-$k$ blocks are planted as $B_{k,j} = (G(r_{k,j}), r_{k,j})$ (with zeros in remainder positions), the verbatim remainder overhead across epochs $1 \dots \lfloor \log_2 n \rfloor$ is at most $2 + \sum_{k=1}^{\lfloor \log_2 n \rfloor} 3 m_k = O(\log^{a+1} n) = o(n)$, giving $\rho_{C_{\mathrm{prg}}}(S) = R_{C_{\mathrm{prg}}}(S) = \frac{1}{3}$.
- Now sample all seeds $\{r_{k,j}\}$ independently uniformly from $\{0,1\}^{m_k}$, and consider ANY $\mathrm{poly}(n)$-time Turing predictor $P$ (say running in time $n^d$, computable with fixed $O(1)$ description) and any rational $\epsilon = 1/q > 0$. For epoch $k$ and block index $j \in \{1, \dots, B_k\}$, let $\mathrm{hist}_{k,j}$ denote the random prefix of $S$ strictly before $B_{k,j}$, and write $q_P(y \mid \mathrm{hist}_{k,j}) = \prod_{i=0}^{2m_k-1} \beta_P(\mathrm{hist}_{k,j} \cdot y_{<i})(y_i) = N / D$ (computed in exact integer arithmetic). Define the **uniform** randomized distinguisher $D_{k,j}(y)$: draw independent uniform seeds $\{r_{k', j'}\}$ for all prior blocks to form $\mathrm{hist}_{k,j}$ in $\mathrm{poly}(2^k)$ time, evaluate $q_P(y \mid \mathrm{hist}_{k,j}) = N/D$, and output $1$ iff $N^q \cdot 2^{(2q-1)m_k} \ge D^q$ (equivalently $-\log_2 q_P(y \mid \mathrm{hist}_{k,j}) \le (2 - \epsilon)m_k$). Because $a\gamma > 1$, the runtime of $D_{k,j}$ is $\mathrm{poly}(2^k) = 2^{O(k)} \ll 2^{k^{a\gamma}} = 2^{m_k^\gamma}$ for all sufficiently large $k$.
- For every fixed $\mathrm{hist}_{k,j}$, $\sum_{y \in \{0,1\}^{2m_k}} q_P(y \mid \mathrm{hist}_{k,j}) = 1$ implies $\Pr_{y \sim U_{2m_k}}[D_{k,j}(y) = 1] \le 2^{-\epsilon m_k}$; averaging over $\mathrm{hist}_{k,j}$ preserves $\Pr_{\mathrm{hist}_{k,j}, y \sim U_{2m_k}}[D_{k,j}(y) = 1] \le 2^{-\epsilon m_k}$. Uniform $(2^{m_k^\gamma}, 2^{-m_k^\gamma})$-security of $G$ therefore forces the bad-block event $E_{k,j} := \{ -\log_2 q_P(G(r_{k,j}) \mid \mathrm{hist}_{k,j}) \le (2 - \epsilon)m_k \}$ to satisfy
  $$\Pr_{\mathrm{hist}_{k,j}, r_{k,j}}[E_{k,j}] \le p_k := 2^{-\epsilon m_k} + 2^{-m_k^\gamma}.$$
  Let $X_k := \frac{1}{B_k} \sum_{j=1}^{B_k} \mathbf{1}[E_{k,j}]$ be the bad-block fraction in epoch $k$. By linearity of expectation and Markov's inequality (requiring zero independence among the events $E_{k,j}$), for $\delta := \epsilon / 10$, $\Pr[X_k \ge \delta] \le \delta^{-1} p_k$. Since $\sum_{k \ge 1} (2^{-\epsilon k^a} + 2^{-k^{a\gamma}}) < \infty$, Borel–Cantelli implies that almost surely there exists $k_0$ such that $X_k < \delta$ for all $k \ge k_0$.
- For **every** prefix length $n \in [2^k, 2^{k+1})$ ($k > k_0$), the bad blocks across epochs $k_0 \dots k$ contain at most $\sum_{j=k_0}^k 3m_j (\delta B_j) \le \delta \sum_{j=k_0}^k 2^j < 2\delta \cdot 2^{k+1} \le 4\delta n = 0.4\epsilon n$ bits, while epochs $< k_0$ and all remainder/partial-block bits across epochs $\le k$ cover at most $O(1) + O(\sum_{j=1}^k m_j) = o(n)$ bits. Every remaining good block contributes $\ge (2 - \epsilon)m_k$ bits of log-loss from its $2m_k$-bit prefix $G(r_{k,j})$ alone, so good full blocks cover at least $(1 - 0.5\epsilon)n$ bits for all large $n$, giving
  $$\liminf_{n \to \infty} \frac{\mathcal{L}_P(S[0..n-1])}{n} \ge (1 - 0.5\epsilon)\frac{2 - \epsilon}{3}.$$
  Intersecting this probability-$1$ event over all rational $\epsilon = 1/q$ and countably many $\mathrm{poly}(n)$-time Turing predictors $P$ yields sequences $S$ with $\dim_{\mathrm{plogon} \cap \mathrm{P}}(S) \ge \frac{2}{3} > \frac{1}{3} = R_{C_{\mathrm{prg}}}(S)$. (By contrast, Theorem 1's unbounded-time `DSPACE(polylog n)` predictor $P_C$ recovers $r_{k,j}$ from $G(r_{k,j})$ via $O(\log^a n)$-space enumeration over $\{0,1\}^{m_k}$ in $2^{O(\log^a n)}$ time, matching rate $\frac{1}{3}$.)

### 3.2 Remark (Fixed-Exponent Jump $c \to c + 2$ in Pure `plogon`)
Even inside pure `DSPACE(polylog n)`, Section 2.2 uses $W_r = \Theta(\log_2^{c+2} t_r)$ so window size dominates the $\log_2 N_r = O(\log_2^c t_r)$ mixture regret across unknown horizon $M'$ and state $s$. Thus a fixed-$c$ `ILplog` compressor maps to a `plogon` predictor of space exponent $c + 2$ (which remains in `plogon` = $\bigcup_{c \ge 1} \mathrm{SPACE}(\log^c n)$).

---

## 4. Verification Summary (`verify.py`)

Executed `.venv/bin/python verify.py` (`exit 0`, pure-Python zero-float / zero-truediv / zero-random):
- **Suite 0 (AST audit):** Verified zero floats, zero `/` (`Div`), zero `float()`/`math.log` calls, zero `random` imports.
- **Suite 1 (Direction 1, $m \in \{2, 3\}$):** Verified exhaustive 1-to-1 injectivity + exact decoding across all `2047` binary words (`len 0..10`) for `5` predictors and all `1093` ternary words (`len 0..6`) for `3` predictors, plus exact rational length/log-loss bounds up to `n = 2000`, $O(\log n)$ state tracking, and ternary sequence compression (`len 600 -> 312`).
- **Suite 2 (Direction 2, Mixture & Kraft/Loop Filters):** Verified `C_len` (`511/511` 1-to-1 on `len 0..8`, non-extender), explicit discard of injected looping/Kraft-violating states, truncated Kraft bound across `518` tuples (`max sigma = 2 <= 22`), fixed-point integer mixture compression on `0^32`, and `C_sparse` mixture decay across `W = 4, 8, 12, 24, 48` against `N = 228`.
- **Suite 3 (Reading B, `C_prg`):** Verified `prg_expand` (`m -> 2m`) across `m = 4, 8`, `4096/4096` block 1-to-1 injectivity at `m = 4` (planted `(G(r), r)` rate `5/12`), `256/256` planted `(G(r), r)` blocks compressed to `9/24` at `m = 8` with `O(m)`-space inversion, explicit Markov counting bound `|{y : q_P(y) >= 2^{-(2m-k)}}| <= 2^{2m-k}` on `U_{2m}`, and full-string per-epoch `m_k` + verbatim remainder 1-to-1 round-trip decoding across all `2047` binary words (`len 0..10`, crossing epochs `2, 4, 8`).
