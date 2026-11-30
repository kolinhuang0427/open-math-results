# Complete Affirmative Settlement of Hitchcock (2003) Open Questions 1 & 2 on Optimal Constructive Gales

*(Settling John M. Hitchcock, `"Gales Suffice for Constructive Dimension"`, *Information Processing Letters* **86**(1):9–12, April 2003, `DOI:10.1016/S0020-0190(02)00454-4`; preprint `arXiv:cs/0208043`, `gscd.tex` Section 4 "The Strength of Gales", ll. 279–290.)*

**Companion Verification:** `targets/hitchcock-2003-constructive-gale-optimality/verify.py` (pure integer/`fractions.Fraction` verification suite, AST `floats=[], truedivs=[]`, exits `0` with `PASS`).

---

## 1. Main Theorems and Prior-Art Attribution

Let $s \in [0, \infty)$. Following `gscd.tex` §2–§3 (`L95–178`), a function $d : \{0,1\}^* \to [0, \infty)$ is an **$s$-supergale** if $d(w) \ge 2^{-s}(d(w0) + d(w1))$ for all $w \in \{0,1\}^*$, and an **$s$-gale** if equality holds everywhere. A function $g : \{0,1\}^* \to [0, \infty)$ is **constructive** (lower semicomputable) if there exists a computable function $h : \{0,1\}^* \times \mathbb{N} \to \mathbb{Q}$ such that $h(w, m) \le h(w, m+1) < g(w)$ for all $m \in \mathbb{N}$ and $g(w) = \sup_{m \in \mathbb{N}} h(w, m)$. Its success set is $S^\infty[d] := \{S \in \mathbf{C} : \limsup_{n \to \infty} d(S[0..n-1]) = \infty\}$, where $\mathbf{C} = \{0,1\}^\infty$. A supergale $d^*$ is **multiplicatively optimal** for a class $\mathcal{D}$ if for each $d \in \mathcal{D}$ there exists $\alpha > 0$ such that $d^*(w) \ge \alpha \, d(w)$ for all $w \in \{0,1\}^*$; it is **successively optimal** for $\mathcal{D}$ if $S^\infty[d] \subseteq S^\infty[d^*]$ for every $d \in \mathcal{D}$.

In `gscd.tex` §4 (`L279–290`), following `Theorem 4.1` (`th:supergale_gale`), `Theorem 4.2` ($\mathrm{cdim}(X) = \inf \mathcal{G}_{\mathrm{constr}}(X)$), and `Corollary 4.3` (`co:optimal_gales`), Hitchcock posed two open questions:
1. *(Question 1, $t > r \ge 0$):* **Does there exist a constructive $t$-gale that is multiplicatively optimal for the class of constructive $r$-supergales?**
2. *(Question 2, $t = r \ge 0$):* **Does there exist a constructive $r$-gale that is successively optimal for the class of constructive $r$-supergales?**

We settle **both** open questions completely and affirmatively:

- **Theorem 1 (Affirmative Settlement of Question 1 for All Computable $t > r \ge 0$).**
  *For every pair of computable real numbers $0 \le r < t$, there exists a constructive $t$-gale $d^*$ that is multiplicatively optimal for the class of all constructive $r$-supergales.*

- **Theorem 2 (Affirmative Settlement of Question 2 for All Computable $r \in (0, 1)$, and Uniformly for All Computable $r \ge 0$).**
  *For every computable real number $r \in [0, \infty)$ — and in particular for every computable $r \in (0, 1)$ — there exists a constructive $r$-gale $g^*$ that is successively optimal for the class of all constructive $r$-supergales.*

- **Corollary 1 (Zero-Gap Gale Characterization of Constructive Dimension).**
  *Hitchcock's `Theorem 4.1` (`th:supergale_gale`) and `Theorem 4.2` (`\mathrm{cdim}(X) = \inf \mathcal{G}_{\mathrm{constr}}(X)`) hold already at $t = r$: for every computable $r \ge 0$ and every constructive $r$-supergale $d$, there exists a (single universal) constructive $r$-gale $g^*$ with $S^\infty[d] \subseteq S^\infty[g^*]$.*

**Prior-Art & Boundary Attribution (`notes/scout-4-prior-art.md`):**
- *Contrast at $t = r = 1$ for Question 1:* Downey, Griffiths, and LaForte (*MLQ* **50**(6):613–627, 2004) proved that no multiplicatively optimal constructive $1$-gale (left-c.e. martingale) exists for the class of constructive $1$-gales; hence the gap $t > r$ in Theorem 1 is necessary at $r = 1$. Question 1 for $t > r \ge 0$ was previously open.
- *Boundary cases of Question 2:* At $r = 1$, Schnorr (1971, *Math. Systems Theory* **5**(3):246–258; *LNM* 218, 1971) proved the existence of a universal constructive $1$-gale (martingale) capturing $\mathbf{C} \setminus \mathrm{MLR}$; at $r = 0$, every $0$-supergale satisfies $S^\infty[d] = \emptyset$; and at $r > 1$, the uniform computable $r$-gale $2^{(r-1)|w|}$ satisfies $S^\infty = \mathbf{C}$. Question 2 for the genuine effective Hausdorff dimension regime $r \in (0, 1)$ was previously open and is resolved by Theorem 2 (whose construction uniformly handles all $r > 0$).

---

## 2. Computable Exponential Preliminaries

**Lemma 1 (Strict Lower Rational Approximations for Computable Exponentials).**
*For every computable real $x \in \mathbb{R}$, there exist computable sequences of strictly positive rationals $q_m(x) \in \mathbb{Q}_{>0}$ ($m \in \mathbb{N}$) such that $0 < q_m(x) \le q_{m+1}(x) < 2^x$ for all $m \in \mathbb{N}$ and $\sup_{m \in \mathbb{N}} q_m(x) = 2^x$. Moreover, given a computable $r \ge 0$, the sequences $a_m(n) := q_m(-rn)$, $b_m(n) := q_m(rn)$, and $b'_m(n) := q_m((r-1)n)$ are uniformly computable in $(n, m) \in \mathbb{N}^2$.*

*Proof.* By computability of $x$, let $f_x : \mathbb{N} \to \mathbb{Q}$ satisfy $|f_x(k) - x| \le 2^{-k}$. For each $k \ge 1$, set $u_k := \lfloor 2^k(f_x(k) - 2 \cdot 2^{-k}) \rfloor \in \mathbb{Z}$, so $\lfloor z \rfloor > z - 1$ gives $x - 4 \cdot 2^{-k} < u_k / 2^k \le x - 2^{-k} < x$. Set $s_0 := \max(0, \lceil 2 - f_x(0) \rceil)$ and $k_0 := \max(1, \lceil 5 - f_x(0) \rceil)$. Since $f_x(0) \le x + 1$, we have $-s_0 \le f_x(0) - 2 \le x - 1 < x$ (so $0 < 2^{-s_0} < 2^x$) and for **all** $k \ge k_0$, $k + u_k / 2^k > k + x - 4 \ge k_0 + f_x(0) - 5 \ge 0$, ensuring $k \cdot 2^k + u_k > 0$. Hence for every $k \ge k_0$, the largest integer $p_k \ge 1$ satisfying $p_k^{2^k} < 2^{k \cdot 2^k + u_k}$ satisfies $2^{x - 4 \cdot 2^{-k}} - 2^{-k} < 2^{u_k / 2^k} - 2^{-k} \le p_k / 2^k < 2^{u_k / 2^k} < 2^x$. Defining $q_m(x) := \max\bigl(\{2^{-s_0}\} \cup \{p_k / 2^k : k_0 \le k \le m\}\bigr)$ yields $0 < q_m(x) \le q_{m+1}(x) < 2^x$ for all $m \in \mathbb{N}$ (constant $2^{-s_0}$ avoids non-monotonicity for $m < k_0$) and $\lim_{m \to \infty} q_m(x) = 2^x$. Uniformity in $n$ for $x \in \{-rn, rn, (r-1)n\}$ is immediate. $\square$

We also use Lutz's Optimal Supergale Theorem (`gscd.tex` Theorem 3.1 / `th:lutz_optimal`, `L174–178`): for every computable $r \in [0, \infty)$, there exists a constructive $r$-supergale $\mathbf{d}^{(r)}$ that is multiplicatively optimal for all constructive $r$-supergales.

---

## 3. Proof of Theorem 1 (Question 1: $t > r \ge 0$)

Fix computable reals $0 \le r < t$. Let $\mathbf{d}^{(r)}$ be Lutz's multiplicatively optimal constructive $r$-supergale, and define the strictly positive padded $r$-supergale:
$$\tilde{d}(w) := \mathbf{d}^{(r)}(w) + 2^{(r-1)|w|}, \qquad w \in \{0,1\}^*.$$
Since $u_r(w) := 2^{(r-1)|w|}$ satisfies $u_r(w0) + u_r(w1) = 2 \cdot 2^{(r-1)(|w|+1)} = 2^r u_r(w)$, $\tilde{d}$ is a constructive $r$-supergale with $\tilde{d}(\lambda) = \mathbf{d}^{(r)}(\lambda) + 1 < \infty$, $\tilde{d}(w) \ge \mathbf{d}^{(r)}(w)$, and $\tilde{d}(w) > 0$ for every $w \in \{0,1\}^*$. Because $\tilde{d}$ is an $r$-supergale, induction gives $\sum_{v \in \{0,1\}^n} \tilde{d}(v) \le 2^{rn} \tilde{d}(\lambda)$ for every $n \in \mathbb{N}$.

For each $n \in \mathbb{N}$ and $k \in \mathbb{Z}$, define the computably enumerable threshold set
$$A_{n, k} := \bigl\{ v \in \{0,1\}^n \;:\; \tilde{d}(v) > 2^k \bigr\}$$
and Hitchcock's elementary $t$-gale (`gscd.tex` `L219–225`) on $A_{n, k}$:
$$d'_{n, k}(w) := \begin{cases}
2^{-t(n - |w|)} \, \bigl|\{ v \in A_{n, k} : w \sqsubseteq v \}\bigr| & \text{if } |w| \le n, \\
2^{(t-1)(|w| - n)} \, d'_{n, k}(w[0..n-1]) & \text{if } |w| > n.
\end{cases}$$
Observe that for every $(n, k)$, $d'_{n, k} \ge 0$ satisfies $d'_{n, k}(w0) + d'_{n, k}(w1) = 2^t d'_{n, k}(w)$ for all $w \in \{0,1\}^*$: for $|w| < n$ because $\{v \in A_{n,k} : w \sqsubseteq v\} = \{v \in A_{n,k} : w0 \sqsubseteq v\} \sqcup \{v \in A_{n,k} : w1 \sqsubseteq v\}$, and for $|w| \ge n$ because $2 \cdot 2^{(t-1)(|w|+1-n)} = 2^t \cdot 2^{(t-1)(|w|-n)}$. Note also $d'_{n, k}(v) = 1$ for every $v \in A_{n, k}$ (since $|v| = n$).

Now define:
$$d^*(w) := \sum_{n=0}^{\infty} \sum_{k \in \mathbb{Z}} 2^k \, d'_{n, k}(w), \qquad w \in \{0,1\}^*.$$

1. **Exact Dyadic Identity and Convergence for Both $k \to +\infty$ and $k \to -\infty$:**
   For every real $x > 0$, let $k_0 := \lceil \log_2 x \rceil - 1 \in \mathbb{Z}$ be the unique integer with $2^{k_0} < x \le 2^{k_0 + 1}$. Then $\{k \in \mathbb{Z} : 2^k < x\} = \{k_0 - j : j \in \mathbb{N}\}$, so
   $$\sum_{\substack{k \in \mathbb{Z} \\ 2^k < x}} 2^k = \sum_{j=0}^\infty 2^{k_0 - j} = 2^{k_0 + 1} \in [x,\; 2x).$$
   Applying Tonelli's theorem to $d^*(\lambda)$:
   $$d^*(\lambda) = \sum_{n=0}^\infty 2^{-tn} \sum_{k \in \mathbb{Z}} 2^k |A_{n,k}| = \sum_{n=0}^\infty 2^{-tn} \sum_{v \in \{0,1\}^n} \sum_{\substack{k \in \mathbb{Z} \\ 2^k < \tilde{d}(v)}} 2^k < \sum_{n=0}^\infty 2^{-tn} \sum_{v \in \{0,1\}^n} 2\,\tilde{d}(v) \le 2\,\tilde{d}(\lambda) \sum_{n=0}^\infty 2^{(r-t)n} = \frac{2\,\tilde{d}(\lambda)}{1 - 2^{r-t}} < \infty,$$
   since $r < t$ implies $2^{r-t} < 1$. Because every $d'_{n, k} \ge 0$ is a $t$-gale, $d^*(\lambda) < \infty$ implies $d^*(w) \le 2^{t|w|} d^*(\lambda) < \infty$ for all $w \in \{0,1\}^*$, and summing term-by-term (Tonelli) gives $d^*(w0) + d^*(w1) = 2^t d^*(w)$ for all $w \in \{0,1\}^*$. Thus $d^*$ is an exact finite-valued $t$-gale.

2. **Constructiveness (Strict Lower Semicomputability):**
   Let $\tilde{h}(v, m) \in \mathbb{Q}$ be a computable monotone lower approximation to $\tilde{d}(v)$ ($\tilde{h}(v, m) \le \tilde{h}(v, m+1) < \tilde{d}(v)$ and $\sup_m \tilde{h}(v, m) = \tilde{d}(v)$). By Lemma 1, let $a_m := q_m(-t) \uparrow 2^{-t}$ and $b_m := q_m(t-1) \uparrow 2^{t-1}$ strictly from below (`0 < a_m <= a_{m+1} < 2^{-t}`, `0 < b_m <= b_{m+1} < 2^{t-1}`). Define the finite computable sets $A_{n, k}^{(m)} := \{v \in \{0,1\}^n : \tilde{h}(v, m) > 2^k\} \subseteq A_{n,k}$, and set
   $$d'_{n, k, m}(w) := \begin{cases}
   a_m^{n - |w|} \, \bigl|\{ v \in A_{n, k}^{(m)} : w \sqsubseteq v \}\bigr| & \text{if } |w| \le n \text{ (with } a_m^0 := 1\text{)}, \\
   b_m^{|w| - n} \, d'_{n, k, m}(w[0..n-1]) & \text{if } |w| > n,
   \end{cases}$$
   $$h^*(w, m) := \sum_{n=0}^{m} \sum_{k = -m}^{m} 2^k \, d'_{n, k, m}(w) \in \mathbb{Q}.$$
   Since $A_{n, k}^{(m)}$, $a_m$, $b_m$, and the index bounds $0 \le n \le m$, $-m \le k \le m$ are all non-decreasing in $m$, $h^*(w, m) \le h^*(w, m+1)$ for all $w, m$. For strict inequality $h^*(w, m) < d^*(w)$, put $n_0 := \max(m + 1, |w|) > m$ and $v_0 := w 0^{n_0 - |w|} \in \{0,1\}^{n_0}$; because $\tilde{d}(v_0) > 0$, there exists $k_0 \in \mathbb{Z}$ with $2^{k_0} < \tilde{d}(v_0)$, so $v_0 \in A_{n_0, k_0}$ and $2^{k_0} d'_{n_0, k_0}(w) > 0$. This strictly positive term is omitted from $h^*(w, m)$ while every included term is bounded above by the corresponding term of $d^*(w)$, so $h^*(w, m) < d^*(w)$. By monotone convergence, $\sup_{m \in \mathbb{N}} h^*(w, m) = d^*(w)$. Thus $d^*$ is constructive.

3. **Multiplicative Optimality:**
   For every $v \in \{0,1\}^*$ of length $n = |v|$, retaining only the layer-$n$ terms of $d^*(v)$ gives
   $$d^*(v) \ge \sum_{k \in \mathbb{Z}} 2^k \, d'_{n, k}(v) = \sum_{\substack{k \in \mathbb{Z} \\ 2^k < \tilde{d}(v)}} 2^k \ge \tilde{d}(v) \ge \mathbf{d}^{(r)}(v).$$
   For any constructive $r$-supergale $d$, Lutz's theorem gives $\alpha > 0$ such that $\mathbf{d}^{(r)}(v) \ge \alpha \, d(v)$ for all $v \in \{0,1\}^*$, whence $d^*(v) \ge \alpha \, d(v)$ for all $v \in \{0,1\}^*$. $\square$

---

## 4. Proof of Theorem 2 (Question 2: $t = r \ge 0$)

### 4.1. Boundary Case $r = 0$
If $r = 0$, every $0$-supergale $d : \{0,1\}^* \to [0, \infty)$ satisfies $d(w) \ge d(w0) + d(w1) \ge \max(d(w0), d(w1))$, so $d(S[0..n-1]) \le d(\lambda) < \infty$ for all $S \in \mathbf{C}$ and $n \in \mathbb{N}$, giving $S^\infty[d] = \emptyset$. Hence the computable $0$-gale $g^*(w) := 2^{-|w|}$ trivially satisfies $S^\infty[d] \subseteq S^\infty[g^*]$ for every constructive $0$-supergale $d$.

### 4.2. Unified Construction for All Computable $r > 0$ (Including $r \in (0, 1)$)
Fix any computable real $r > 0$ (note: at $r = 1$, Schnorr 1971 also yields a universal left-c.e. martingale directly, and at $r > 1$, $u_r(w) = 2^{(r-1)|w|}$ already satisfies $S^\infty[u_r] = \mathbf{C}$; the single construction below handles all $r > 0$ uniformly and settles the open regime $r \in (0, 1)$).

Let $\mathbf{d}_{\mathrm{opt}}^{(r)}$ be Lutz's multiplicatively optimal constructive $r$-supergale, fix an integer $D > \mathbf{d}_{\mathrm{opt}}^{(r)}(\lambda)$, and normalize $\mathbf{d}^{(r)}(w) := \mathbf{d}_{\mathrm{opt}}^{(r)}(w) / D$. Then $\mathbf{d}^{(r)}$ is a constructive $r$-supergale with $\mathbf{d}^{(r)}(\lambda) < 1$ that remains multiplicatively optimal (hence $S^\infty[d] \subseteq S^\infty[\mathbf{d}^{(r)}]$ for every constructive $r$-supergale $d$). Set
$$\mathbf{M}(w) := 2^{-r|w|} \mathbf{d}^{(r)}(w), \qquad w \in \{0,1\}^*.$$
Because $\mathbf{d}^{(r)}$ is an $r$-supergale, $\mathbf{M}$ is a lower semicomputable continuous semimeasure satisfying $\mathbf{M}(\lambda) = \mathbf{d}^{(r)}(\lambda) < 1$ and $\mathbf{M}(w) \ge \mathbf{M}(w0) + \mathbf{M}(w1)$ for all $w \in \{0,1\}^*$.

#### Step 1: Stagewise Continuous Semimeasures $\tilde{M}_t \uparrow \mathbf{M}$
Let $h : \{0,1\}^* \times \mathbb{N} \to \mathbb{Q}$ satisfy $h(w, t) \le h(w, t+1) < \mathbf{d}^{(r)}(w)$ and $\sup_t h(w, t) = \mathbf{d}^{(r)}(w)$. Replacing $h(w, t)$ by $\max(0, h(w, t))$ (since $\mathbf{d}^{(r)}$ is an optimal constructive $r$-supergale, it dominates the strictly positive computable $r$-gale $2^{(r-1)|w|}$, so $\mathbf{d}^{(r)}(w) > 0$ everywhere and hence $0 \le \max(0, h(w, t)) < \mathbf{d}^{(r)}(w)$ strictly with $\sup_t \max(0, h(w, t)) = \mathbf{d}^{(r)}(w)$), assume $h(w, t) \ge 0$. Using $a_t(n) := q_t(-rn) \uparrow 2^{-rn}$ from Lemma 1, define for each stage $t \in \mathbb{N}$ a finite-support function $\tilde{M}_t : \{0,1\}^* \to \mathbb{Q}_{\ge 0}$ bottom-up (`|w| = t` down to `|w| = 0`):
$$\tilde{M}_t(w) := \begin{cases}
0 & \text{if } |w| > t, \\
\max\bigl(a_t(|w|) \, h(w, t),\; \tilde{M}_t(w0) + \tilde{M}_t(w1)\bigr) & \text{if } |w| \le t.
\end{cases}$$

**Claim 1.** *For all $w \in \{0,1\}^*$ and $t \in \mathbb{N}$: (a) $\tilde{M}_t(w) \ge \tilde{M}_t(w0) + \tilde{M}_t(w1)$; (b) $\tilde{M}_t(w) \le \tilde{M}_{t+1}(w)$; (c) $\tilde{M}_t(w) \le \mathbf{M}(w)$ (so $\tilde{M}_t(\lambda) \le \mathbf{M}(\lambda) < 1$); and (d) $\sup_{t \in \mathbb{N}} \tilde{M}_t(w) = \mathbf{M}(w)$.*

*Proof.* (a) holds by definition. (b) follows by downward induction on $|w|$ from $a_t(|w|) h(w, t) \le a_{t+1}(|w|) h(w, t+1)$ and $\tilde{M}_t = 0 \le \tilde{M}_{t+1}$ at $|w| > t$. (c) follows by downward induction from $|w| = t+1$ (`0 <= M(w)`) using $a_t(|w|) h(w, t) \le 2^{-r|w|} \mathbf{d}^{(r)}(w) = \mathbf{M}(w)$ and $\mathbf{M}(w0) + \mathbf{M}(w1) \le \mathbf{M}(w)$. (d) follows from $a_t(|w|) h(w, t) \le \tilde{M}_t(w) \le \mathbf{M}(w)$ and $\lim_t a_t(|w|) h(w, t) = \mathbf{M}(w)$. $\square$

#### Step 2: Minimal-Prefix Dynamic Additive Measures $\mu_k$ and Ancestor Emergence
Fix an integer $k \ge 1$. Using Lemma 1, let $b_t(n) := q_t(rn) \uparrow 2^{rn}$ and $c_t(n) := q_t(-rn) \uparrow 2^{-rn}$ (`0 < b_t(n) < 2^{rn}` and `0 < c_t(n) < 2^{-rn}`). At each stage $t \in \mathbb{N}$, define the finite computable threshold set and its prefix-free set of minimal elements:
$$E_{k, t} := \bigl\{ w \in \{0,1\}^{\le t} \;:\; b_t(|w|) \, \tilde{M}_t(w) > 2^{2k} \bigr\}, \qquad \mathcal{M}_t := \bigl\{ s \in E_{k, t} \;:\; \text{no strict prefix of } s \text{ lies in } E_{k, t} \bigr\}.$$
By Claim 1(b) and monotonicity of $b_t$, $E_{k, t} \subseteq E_{k, t+1}$. Since $b_t(0) < 1$ and $\tilde{M}_t(\lambda) < 1 < 2^{2k}$, $\lambda \notin E_{k, t}$ for all $t \in \mathbb{N}$.

We build a computable monotone sequence of computable **exact additive measures** $\mu_{k, t} : \{0,1\}^* \to \mathbb{Q}_{\ge 0}$ (each a finite rational linear combination of uniform cylinder measures supported on $[s]$ for $s \in \{0,1\}^{\le t}$, hence uniform below depth $t$ and uniformly computable in $(k, t, v)$) satisfying $\mu_{k, t}(w) = \mu_{k, t}(w0) + \mu_{k, t}(w1)$ everywhere:
- Initialize $\mu_{k, 0}(w) := 0$ for all $w \in \{0,1\}^*$.
- Given $\mu_{k, t-1}$ at stage $t \ge 1$, initialize $\mu := \mu_{k, t-1}$ and iterate sequentially over all $s \in \mathcal{M}_t$ (ordered by $(|s|, s)$). If $\mu(s) < 2^k c_t(|s|)$, set $\Delta := 2^k c_t(|s|) - \mu(s) > 0$ and update $\mu$ globally by adding mass $\Delta$ distributed uniformly inside $[s]$ and propagated upward to all strict prefixes of $s$:
  $$\mu_{\mathrm{new}}(v) := \begin{cases}
  \mu(v) + \Delta & \text{if } v \sqsubseteq s, \\
  \mu(v) + 2^{-(|v| - |s|)} \Delta & \text{if } s \sqsubset v, \\
  \mu(v) & \text{otherwise.}
  \end{cases}$$
  After all $s \in \mathcal{M}_t$ are processed, set $\mu_{k, t} := \mu$.

Observe how **ancestor emergence** is handled: if at an earlier stage $t_1 < t$ some descendants $w \sqsupset u$ belonged to $\mathcal{M}_{t_1}$ and contributed $\mu(u)$ inside $[u]$, and at stage $t$ the ancestor $u$ itself enters $E_{k, t}$ (becoming an element of $\mathcal{M}_t$ and superseding those descendants), the update at $s = u$ adds only the nonnegative residual $\Delta = \max(0, 2^k c_t(|u|) - \mu(u))$ uniformly across $[u]$ (which keeps every already-placed descendant mass intact while raising $\mu(u)$ to $\ge 2^k c_t(|u|)$).

**Claim 2 (Exact Additivity, Monotonicity, and Tree-Conservation Invariant $\mathcal{I}$).**
1. *At every stage $t \ge 0$, $\mu_{k, t}(v) = \mu_{k, t}(v0) + \mu_{k, t}(v1)$ for all $v \in \{0,1\}^*$, and $\mu_{k, t}(v) \le \mu_{k, t+1}(v)$.*
2. *(Invariant $\mathcal{I}$): During stage $t \ge 1$, after processing any subset $P \subseteq \mathcal{M}_t$ of minimal elements, every $w \in \{0,1\}^*$ that has **no strict prefix in $E_{k, t-1} \cup P$** satisfies*
   $$\mu(w) \le 2^{-k} \tilde{M}_t(w).$$
   *(Here $E_{k, 0} := \emptyset$ when $t = 1$.)*
3. *In particular, since $\lambda \notin E_{k, t}$ for all $t$, $\mu_{k, t}(\lambda) \le 2^{-k} \tilde{M}_t(\lambda) \le 2^{-k} \mathbf{M}(\lambda) < 2^{-k}$ for every $t \in \mathbb{N}$.*

*Proof.*
(1) Monotonicity holds because $\Delta > 0$ at every update. Additivity holds initially for $\mu_{k,0} \equiv 0$; each update adds $\Delta$ to $v$ and to exactly one child of $v$ when $v \sqsubset s$, adds $\Delta' := 2^{-(|v| - |s|)} \Delta$ to $v$ and $\frac{1}{2}\Delta' + \frac{1}{2}\Delta'$ to $v0, v1$ when $s \sqsubseteq v$, and adds $0$ to $v, v0, v1$ otherwise, preserving $\mu(v) = \mu(v0) + \mu(v1)$ after every step.

(2) By induction on $(t, |P|)$. At the start of stage $t$ ($P = \emptyset$), any $w$ with no strict prefix in $E_{k, t-1}$ satisfies $\mu_{k, t-1}(w) \le 2^{-k} \tilde{M}_{t-1}(w) \le 2^{-k} \tilde{M}_t(w)$ (if $t = 1$, $\mu_{k,0} \equiv 0 \le 2^{-k}\tilde{M}_1$; if $t \ge 2$, because every element of $E_{k, t-1}$ either lies in $\mathcal{M}_{t-1}$ or has a strict prefix in $\mathcal{M}_{t-1}$, having no strict prefix in $E_{k, t-1}$ is equivalent to having no strict prefix in $E_{k, t-2} \cup \mathcal{M}_{t-1}$).

Now suppose $\mathcal{I}$ holds for $P \subsetneq \mathcal{M}_t$, and we process the next $s \in \mathcal{M}_t \setminus P$, putting $P' := P \cup \{s\}$. Notice $s$ has no strict prefix in $E_{k, t} \supseteq E_{k, t-1} \cup P$, so by the induction hypothesis $\mu_{\mathrm{before}}(s) \le 2^{-k} \tilde{M}_t(s)$. Moreover, $s \in E_{k, t}$ means $b_t(|s|) \tilde{M}_t(s) > 2^{2k}$; since $b_t(|s|) < 2^{r|s|}$ and $c_t(|s|) < 2^{-r|s|}$, we have $b_t(|s|) c_t(|s|) < 1$ and hence
$$2^k c_t(|s|) < \frac{2^k}{b_t(|s|)} < \frac{2^k \, \tilde{M}_t(s)}{2^{2k}} = 2^{-k} \tilde{M}_t(s).$$
Therefore $\mu_{\mathrm{after}}(s) = \max\bigl(\mu_{\mathrm{before}}(s),\; 2^k c_t(|s|)\bigr) \le 2^{-k} \tilde{M}_t(s)$.
Now check every $w \in \{0,1\}^*$ having no strict prefix in $E_{k, t-1} \cup P'$:
- $w$ cannot be a strict descendant $s \sqsubset w$ (since $s \in P'$).
- If $w = s$, we just proved $\mu_{\mathrm{after}}(s) \le 2^{-k} \tilde{M}_t(s)$.
- If $w$ is incomparable to $s$, $\mu_{\mathrm{after}}(w) = \mu_{\mathrm{before}}(w) \le 2^{-k} \tilde{M}_t(w)$ by the induction hypothesis.
- If $w \sqsubset s$, we argue by downward induction on $|w|$ from $|s| - 1$ to $0$. Let $c \sqsubseteq s$ be the child of $w$ along $s$, and $c'$ its sibling. Neither $c$ nor $c'$ has a strict prefix in $E_{k, t-1} \cup P'$ (any strict prefix of $c$ or $c'$ is $\sqsubseteq w$, cannot lie in $E_{k, t-1} \cup P$ since $w$ has no strict prefix there and $w \notin E_{k, t}$ because $w \sqsubset s \in \mathcal{M}_t$, and cannot equal $s$ because $|w| < |s|$). By the downward induction hypothesis on $c$, $\mu_{\mathrm{after}}(c) \le 2^{-k} \tilde{M}_t(c)$; since $c'$ is incomparable to $s$, $\mu_{\mathrm{after}}(c') = \mu_{\mathrm{before}}(c') \le 2^{-k} \tilde{M}_t(c')$. Using Claim 1(a) and Claim 2(1):
  $$\mu_{\mathrm{after}}(w) = \mu_{\mathrm{after}}(c) + \mu_{\mathrm{after}}(c') \le 2^{-k} \bigl(\tilde{M}_t(c) + \tilde{M}_t(c')\bigr) \le 2^{-k} \tilde{M}_t(w).$$
Thus $\mathcal{I}$ holds for $P'$, completing the induction. Setting $w = \lambda$ at $P = \mathcal{M}_t$ gives (3). $\square$

#### Step 3: Definition and Verification of $g^*$
Define $\mu_k(w) := \sup_{t \in \mathbb{N}} \mu_{k, t}(w)$ for each $k \ge 1$ and $w \in \{0,1\}^*$, and set
$$g^*(w) := 2^{(r-1)|w|} + \sum_{k=1}^{\infty} 2^{r|w|} \, \mu_k(w), \qquad w \in \{0,1\}^*.$$

1. **Finite-Valued Exact $r$-Gale:**
   By Claim 2(3), $\mu_k(\lambda) \le 2^{-k} \mathbf{M}(\lambda) < 2^{-k}$, so
   $$g^*(\lambda) = 1 + \sum_{k=1}^\infty \mu_k(\lambda) < 1 + \sum_{k=1}^\infty 2^{-k} = 2 < \infty.$$
   By Claim 2(1) and monotone convergence, $\mu_k(w) = \mu_k(w0) + \mu_k(w1)$ for every $w \in \{0,1\}^*$, so $g_k(w) := 2^{r|w|} \mu_k(w)$ satisfies $g_k(w0) + g_k(w1) = 2^r g_k(w)$. Since $2^{(r-1)|w|}$ is also an $r$-gale and $g^*(w) \le 2^{r|w|} g^*(\lambda) < \infty$, Tonelli's theorem gives $g^*(w0) + g^*(w1) = 2^r g^*(w)$ for all $w \in \{0,1\}^*$.

2. **Constructiveness (Strict Lower Semicomputability):**
   Using Lemma 1's strictly increasing computable sequences $b'_m(|w|) := q_m((r-1)|w|) \uparrow 2^{(r-1)|w|}$ and $b_m(|w|) := q_m(r|w|) \uparrow 2^{r|w|}$, set
   $$h^*(w, m) := b'_m(|w|) + \sum_{k=1}^{m} b_m(|w|) \, \mu_{k, m}(w) \in \mathbb{Q}.$$
   Since every term is computable, nonnegative, and non-decreasing in $m$, we have $h^*(w, m) \le h^*(w, m+1)$; since $b'_m(|w|) < 2^{(r-1)|w|}$ strictly while $b_m(|w|) \mu_{k, m}(w) \le 2^{r|w|} \mu_k(w)$, we have $h^*(w, m) < g^*(w)$ strictly; and by monotone convergence, $\sup_{m \in \mathbb{N}} h^*(w, m) = g^*(w)$. Thus $g^*$ is constructive.

3. **Successive Optimality ($S^\infty[d] \subseteq S^\infty[g^*]$):**
   Let $d$ be any constructive $r$-supergale, so $S^\infty[d] \subseteq S^\infty[\mathbf{d}^{(r)}]$, and let $S \in S^\infty[\mathbf{d}^{(r)}]$. Fix arbitrary $K, N_0 \in \mathbb{N}$ and choose $k \ge \max(1, K)$ large enough that $2^{2k} > 2^{r N_0}$ (possible since $k \to \infty$). Because $\limsup_{n \to \infty} \mathbf{d}^{(r)}(S[0..n-1]) = \infty$, there exists $n \in \mathbb{N}$ with $\mathbf{d}^{(r)}(S[0..n-1]) > 2^{2k}$. By Claim 1(d) and $\sup_t b_t(n) = 2^{rn}$, we have $S[0..n-1] \in \bigcup_{t \in \mathbb{N}} E_{k, t} =: E_k$. Let $u \sqsubseteq S[0..n-1]$ be the unique $\sqsubseteq$-minimal prefix of $S[0..n-1]$ in $E_k$ (so $u \sqsubset S$ as well, whether $u$ itself or a deeper descendant $w \sqsupset u$ entered $E_{k, t}$ earlier!).
   - *Length bound $|u| > N_0$:* Since $u \in E_k$, there exists $t$ with $b_t(|u|) \tilde{M}_t(u) > 2^{2k}$, so $\mathbf{d}^{(r)}(u) = 2^{r|u|} \mathbf{M}(u) \ge b_t(|u|) \tilde{M}_t(u) > 2^{2k}$. On the other hand, because $\mathbf{d}^{(r)}$ is an $r$-supergale with $\mathbf{d}^{(r)}(\lambda) < 1$, we have $\mathbf{d}^{(r)}(u) \le 2^{r|u|} \mathbf{d}^{(r)}(\lambda) < 2^{r|u|}$. Thus $2^{r|u|} > 2^{2k} > 2^{r N_0}$; since $r > 0$, this forces $|u| > N_0$.
   - *Value bound $g^*(u) \ge 2^K$:* Because $u$ is $\sqsubseteq$-minimal in $E_k$ and there are only finitely many strict prefixes of $u$, there exists $t_0 \in \mathbb{N}$ such that $u \in \mathcal{M}_t$ for all $t \ge t_0$. By the Stage-$t$ update rule, $\mu_{k, t}(u) \ge 2^k c_t(|u|)$ for all $t \ge t_0$. Taking $t \to \infty$ gives $\mu_k(u) \ge 2^k 2^{-r|u|}$, and hence
     $$g^*(u) \ge 2^{r|u|} \mu_k(u) \ge 2^k \ge 2^K.$$
   Since $K$ and $N_0$ are arbitrary, $\limsup_{m \to \infty} g^*(S[0..m-1]) = \infty$, i.e., $S \in S^\infty[g^*]$. $\square$

---

## 5. Exact Zero-Float Verification (`verify.py`)

Running `.venv/bin/python -u targets/hitchcock-2003-constructive-gale-optimality/verify.py` (pure integer / `fractions.Fraction`, AST-verified `floats=[], truedivs=[]`, exits `0`, prints `PASS`) verifies:
- **Suite 1 (Lemma 1 & Theorem 1 — Question 1, $t > r \ge 0$):** Directly verifies Lemma 1's $q_m(x)$ construction with $2^{-s_0}$ baseline and $k_0 = \max(1, \lceil 5 - f_x(0) \rceil)$ across negative/zero/fractional exponents $x \in \{-10, -2, -1/2, 0, 1/2, 3/2\}$, and tests Theorem 1 for $r = 0 < t$ ($2^t = 3/2$), $0 < r < t < 1$ ($2^r = 4/3, 2^t = 3/2$), and $0 < r < 1 < t$ ($2^r = 3/2, 2^t = 5/2$) on mixed spike + Cantor $r$-supergales across finite trees of depth $6$, verifying exact $t$-gale equality at every node, root finiteness bound $d^*(\lambda) < 2\tilde{d}(\lambda)/(1 - 2^{r-t})$, $\alpha = 1$ domination (including exact tail), and strictly monotone staged rational approximations $h^*(w, m) \le h^*(w, m+1) < d^*(w)$.
- **Suite 2 (Theorem 2 — Question 2, $t = r > 0$, adversarial ancestor emergence):** Tests `2^r = 5/4` (`k = 1, 2`) and `2^r = 3/2` (`k = 1, 2`) on depth-$10$ trees under an adversarial $5$-stage non-supergale enumeration where deep descendants enter $E_{k, t}$ at Stage 1 and ancestors emerge later at Stages 2–4. Verifies exact bottom-up $\tilde{M}_t \le \tilde{M}_{t+1} \le \mathbf{M}$, exact additive measure $\mu_{k, t}(v) = \mu_{k, t}(v0) + \mu_{k, t}(v1)$, exact Invariant $\mathcal{I}$ ($\mu(w) \le 2^{-k}\tilde{M}_t(w)$ outside $E_{k,t-1} \cup P$-descendants) after **every** individual update $s \in \mathcal{M}_t$, root bound $1 < g^*(\lambda) \le 7/4$, exact $r$-gale equality of $g^*$, and $g^*(u) \ge 2^k$ on triggered minimal prefixes.
- **Suite 3 (Question 2 boundary cases):** Verifies $r = 0$, $r = 1$ prefix-free Lebesgue martingale, and $r > 1$ ($2^r = 5/2$) uniform gale growth.
- **Suite 4 (AST exactness check):** Verifies `floats=[]`, `truedivs=[]`, zero `float()`/`random` usage. $\blacksquare$
