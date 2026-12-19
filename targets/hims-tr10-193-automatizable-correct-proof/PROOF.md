# Proof: Every Heuristic Acceptor Yields a Truly Automatizable Heuristic Proof System (and an Optimal Automatizable Heuristic Proof System)

**Target:** `targets/hims-tr10-193-automatizable-correct-proof`  
**Primary sources:**
- E. A. Hirsch, D. Itsykson, I. Monakhov, and A. Smal, *"On optimal heuristic randomized semidecision procedures, with applications to proof complexity and cryptography"*, `ECCC TR10-193` (December 5, 2010), Section 6 Bullet 1 (p. 14), Remark 4.1 (p. 11), Definitions 2.2, 4.1, and 4.2 (pp. 5, 9–10). (*Theory of Computing Systems* 51(2):179–195, 2012, `doi:10.1007/s00224-011-9354-3`.)
- E. A. Hirsch and D. Itsykson, `arXiv:0908.2707v3` (*STACS 2010*, pp. 453–464), Section 4 (lines 845–889) and Section 5 (lines 982–984).

**Status:** Unconditional, complete, self-contained proof of the main equivalence theorem (zero external citations beyond the standard Hoeffding inequality, also stated as Proposition 2.1 of `TR10-193`). The optimality corollary additionally combines our theorem with `TR10-193` Theorem 3.1 and Lemma 4.1 (resp. `arXiv:0908.2707v3` Section 3 and Section 4 Proposition).

---

## 1. Main Theorem and Key Idea

Why did the original Lemma 4.2 of `TR10-193` only achieve *weak* automatizability (or *"almost proofs"* accepted with probability $1/4$)? It defined $\Pi_C(x, 1^T, d)$ to accept iff a single run of $C(x, d)$ accepts within $T$ steps. When the halting probability $p(T) = \Pr_C\{C(x,d)\text{ accepts in }\le T\text{ steps}\}$ hovers on a plateau just below $1/2$, no sampler can separate $p(T) = 1/2$ from $p(T) = 1/2 - \varepsilon$ in $\mathrm{poly}(|x|, d, T)$ time.

We eliminate the plateau obstruction completely by **decoupling** the verifier's acceptance threshold from the completeness threshold $1/2$ and giving the verifier and automatizer **shrinking** $1/(2s)$-separated thresholds above the soundness bound $\alpha$:
- Verifier $\Pi_C(x, 0^s, d)$ runs $M(s) = 256 s^3$ independent copies of $C(x, d)$ for $s$ steps each and accepts iff at least a fraction $\alpha + \frac{1}{2s}$ accept.
- Automatizer $A(x, d)$ searches over powers of two $s = 2^j$ ($j \ge 2$), runs $M(s) = 256 s^3$ independent copies of $C(x, d)$ for $s$ steps each, and stops with $w = 0^s$ as soon as at least a fraction $\alpha + \frac{1}{s}$ accept.

Whenever $0^s$ fails to be a correct $\Pi_C^{(d)}$-proof (acceptance probability $< 1/2$), we must have $p(s) < \alpha + \frac{5}{8s}$, so $A$ stops at $s$ with probability $\le 2 e^{-72s}$. Conversely, if $K = l_{\Pi_C}(x, d)$ is the shortest correct $\Pi_C^{(d)}$-proof, then $p(K) > \alpha + \frac{3}{8K}$; at the smallest power of two $s^* \in [4K, 8K)$, monotonicity of $p$ forces $p(s^*) > \alpha + \frac{3}{2s^*}$, well above $A$'s threshold $\alpha + \frac{1}{s^*}$, so $A$ stops at or before $s^* < 8K$ with overwhelming probability.

### Theorem 1 (Parameterized Equivalence)

Let $(D, L)$ be any distributional proving problem, let $\alpha \in \{\frac{1}{8}, \frac{1}{4}\}$, and let $\trianglerighteq$ be either $\ge$ or $>$. Suppose $C$ is a randomized Turing machine with inputs $x \in \{0,1\}^*$ and $d \in \mathbb{N}$ ($\mathbb{N} = \{1, 2, \dots\}$) satisfying:
1. $C(x, d)$ either outputs $1$ or does not halt at all.
2. For every $x \in L$ and every $d \in \mathbb{N}$, $\Pr_C\{C(x, d) = 1\} = 1$.
3. For every $n, d \in \mathbb{N}$, $\Pr_{r \leftarrow D_n}\{\Pr_C\{C(r, d) = 1\} \trianglerighteq \alpha\} < \frac{1}{d}$.

Then there exist a randomized Turing machine $\Pi$ and a randomized Turing machine $A$ such that:
1. **(Efficiency of $\Pi$)** The running time of $\Pi(x, w, d)$ is bounded by a polynomial in $d$, $|x|$, and $|w|$.
2. **(Completeness & Simulation)** For every $x \in L$ and every $d \in \mathbb{N}$, there exists a string $w$ with $\Pr_\Pi\{\Pi(x, w, d) = 1\} \ge \frac{1}{2}$ (a *correct $\Pi^{(d)}$-proof of $x$*), and letting $l_\Pi(x, d) := \min\{|w| \mid \Pr_\Pi\{\Pi(x, w, d) = 1\} \ge \frac{1}{2}\}$, we have
   $$l_\Pi(x, d) \le \max\{t_C(x, d), 4\} \le t_C(x, d) + 4,$$
   so $t_C$ dominates $l_\Pi$ on $L$ ($t_C \succeq l_\Pi$, Definition 2.5 of `TR10-193`).
3. **(Soundness)** For every $n, d \in \mathbb{N}$,
   $$\Pr_{r \leftarrow D_n}\{\exists w \in \{0,1\}^* : \Pr_\Pi\{\Pi(r, w, d) = 1\} \trianglerighteq \alpha\} < \frac{1}{d}.$$
   In fact, for every $r \in \{0,1\}^*$ with $\Pr_C\{C(r, d) = 1\} < \alpha$ (resp. $\le \alpha$), every $w \in \{0,1\}^*$ satisfies $\Pr_\Pi\{\Pi(r, w, d) = 1\} < \frac{1}{8} \le \alpha$.
4. **(True Automatizability — Correct Proofs in $\Pi$ Itself)** For every $x \in L$ and every $d \in \mathbb{N}$,
   $$\Pr_{w \leftarrow A(x, d)}\bigl\{|w| < 8\, l_\Pi(x, d) \;\land\; \Pr_\Pi\{\Pi(x, w, d) = 1\} \ge \tfrac{1}{2}\bigr\} > \frac{1}{2}.$$
   In particular, with $p(z) := 8z + 4$, $|w| \le p(d \cdot |x| \cdot l_\Pi(x, d))$ holds for all $x \in L$ (including $x = \varepsilon$) and $d \in \mathbb{N}$, and the success probability exceeds $\frac{1}{2} > \frac{1}{4}$.
5. **(Efficiency of $A$)** Whenever $A(x, d)$ halts with output $w$, its running time is bounded by a polynomial in $|x|$, $d$, and $|w|$. Moreover, for every $x \in L$ and every $d \in \mathbb{N}$, $A(x, d)$ halts with probability $1$.

### Corollaries

- **Corollary 1 (Resolution of `TR10-193` §6 Bullet 1 and Remark 4.1):** Instantiating Theorem 1 with $\alpha = \frac{1}{8}$ and $\trianglerighteq$ equal to $\ge$ shows that every heuristic acceptor $C$ for $(D, L)$ yields an **automatizable** (not merely weakly automatizable) heuristic proof system $\Pi$ for $(D, L)$ whose automatizing procedure outputs a **correct $\Pi^{(d)}$-proof** (accepted with probability $\ge \frac{1}{2}$, not merely an "almost proof" accepted with probability $\ge \frac{1}{4}$) in $\Pi$ itself, with probability $> \frac{1}{2} > \frac{1}{4}$ and with $t_C \succeq l_\Pi$.
- **Corollary 2 (Optimal Automatizable Heuristic Proof System — `TR10-193` Theorem 4.1 without "weakly" or "almost proofs"):** For every recursively enumerable language $L$ and polynomial-time samplable distribution $D$ on $\overline{L}$, let $U'$ be the optimal heuristic acceptor of `TR10-193` Theorem 3.1 (p. 9). Applying Corollary 1 to $U'$ gives an **automatizable** heuristic proof system $\Pi_{U'}$ for $(D, L)$ with $t_{U'} \succeq l_{\Pi_{U'}}$. For any weakly automatizable (in particular, any automatizable) heuristic proof system $\Pi^*$ for $(D, L)$, `TR10-193` Lemma 4.1 (p. 10) gives a heuristic acceptor $U_{\Pi^*}$ with $l_{\Pi^*} \succeq t_{U_{\Pi^*}}$, and optimality of $U'$ gives $t_{U_{\Pi^*}} \succeq t_{U'}$. By transitivity of $\succeq$ (`TR10-193` Remark 2.3(2)), $l_{\Pi^*} \succeq l_{\Pi_{U'}}$, so $\Pi_{U'}$ simulates $\Pi^*$.
- **Corollary 3 (Resolution of `arXiv:0908.2707v3` §4 and §5):** Instantiating Theorem 1 with $\alpha = \frac{1}{4}$ and $\trianglerighteq$ equal to $>$ converts every $(1, \frac{1}{4})$-correct automatizer $C$ into an **automatizable heuristic proof system** $\Pi$ (in the exact sense of `arXiv:0908.2707v3` §4, lines 854–889: completeness $\ge \frac{1}{2}$, soundness $> \frac{1}{4}$, automatizer success probability $> \frac{1}{2} \ge \frac{1}{2}$, length $< 8 l_\Pi(x, d)$) with $t_C \succeq l_\Pi$. Together with `arXiv:0908.2707v3`'s optimal automatizer (Section 3) and Proposition (Section 4, lines 942–977), this establishes the equivalence of automatizers and automatizable heuristic proof systems and yields an optimal automatizable heuristic proof system for every recursively enumerable $L$ and polynomial-time samplable $D$.

*(Remark on the literal unchanged $\Pi_C$ of `TR10-193` Lemma 4.2: Section 4 below shows why modifying $\Pi_C$ to decouple the threshold is essential in a black-box setting.)*

---

## 2. Construction

Fix the bit $b_\varepsilon := \mathbf{1}[\varepsilon \in L] \in \{0, 1\}$ (hardcoded as a constant in $\Pi$ and $A$). For $x = \varepsilon$:
- If $b_\varepsilon = 1$, let $\Pi(\varepsilon, w, d) := 1$ iff $w = 0^4$, and let $A(\varepsilon, d)$ output $0^4$ deterministically. (Then $l_\Pi(\varepsilon, d) = 4$, $|0^4| = 4 \le p(0)$ for $p(z) = 8z + 4$, soundness on $D_0$ is vacuous since $D_0$ is concentrated on $\overline{L} \cap \{\varepsilon\} = \emptyset$, and runtime is $O(1)$.)
- If $b_\varepsilon = 0$, let $\Pi(\varepsilon, w, d) := 0$ for all $w$, and let $A(\varepsilon, d)$ output $0^4$ (vacuous completeness since $\varepsilon \notin L$, soundness probability $0 < \alpha$, runtime $O(1)$).

Now assume $|x| \ge 1$ and $d \ge 1$. For every integer $s \ge 4$, define the exact positive integers:
$$M(s) := 256 s^3, \qquad \tau_\Pi(s) := 256\alpha s^3 + 128 s^2, \qquad \tau_A(s) := 256\alpha s^3 + 256 s^2.$$
Note that since $\alpha \in \{\frac{1}{8}, \frac{1}{4}\}$, we have $256\alpha \in \{32, 64\} \subset \mathbb{Z}_{>0}$, so $M(s), \tau_\Pi(s), \tau_A(s)$ are exact positive integers with rational fractions
$$\frac{\tau_\Pi(s)}{M(s)} = \alpha + \frac{1}{2s}, \qquad \frac{\tau_A(s)}{M(s)} = \alpha + \frac{1}{s} \le \frac{1}{4} + \frac{1}{4} = \frac{1}{2} < 1.$$

**Verifier $\Pi(x, w, d)$:**
1. Let $s := |w|$. If $s < 4$ or $w \ne 0^s$, output $0$.
2. Run $M(s) = 256 s^3$ independent copies of $C(x, d)$, each for at most $s$ steps, using fresh independent random coins for each copy. Let $X \in \{0, \dots, M(s)\}$ be the number of copies that halt (and output $1$, by condition 1 on $C$) within at most $s$ steps.
3. Output $1$ if $X \ge \tau_\Pi(s)$, and output $0$ otherwise.

**Automatizer $A(x, d)$:**
1. For $j = 2, 3, 4, \dots$ (so $s_j := 2^j$ takes values $4, 8, 16, 32, \dots$):
   - Run $M(s_j) = 256 s_j^3$ independent copies of $C(x, d)$, each for at most $s_j$ steps, using fresh independent random coins for each copy. Let $X^{(s_j)}$ be the number of copies that halt (and output $1$) within at most $s_j$ steps.
   - If $X^{(s_j)} \ge \tau_A(s_j)$, halt and output $w := 0^{s_j}$.

---

## 3. Complete Proof of Theorem 1

The empty-string case $x = \varepsilon$ was verified in Section 2. Assume henceforth $|x| \ge 1$ and $d \ge 1$.

Recall the Chernoff–Hoeffding inequality (`TR10-193`, Proposition 2.1): for independent random variables $X_1, \dots, X_N \in \{0, 1\}$ with $\mathbb{E}[X_i] = \mu$ and any $\varepsilon > 0$,
$$\Pr\!\left\{\left|\frac{\sum_{i=1}^N X_i}{N} - \mu\right| \ge \varepsilon\right\} \le 2 e^{-2\varepsilon^2 N}. \tag{CH}$$
We also use the elementary fact $e = \sum_{k=0}^\infty \frac{1}{k!} > 1 + 1 = 2$, so $e^{-t} < 2^{-t}$ for every $t > 0$.

For fixed $(x, d)$, define for every integer $s \ge 1$:
$$p(s) := \Pr_C\{C(x, d) \text{ halts (and outputs } 1\text{) in at most } s \text{ steps}\},$$
and for every integer $s \ge 4$:
$$q(s) := \Pr_\Pi\{\Pi(x, 0^s, d) = 1\} = \Pr[X \ge \tau_\Pi(s)], \quad X \sim \mathrm{Binomial}(M(s), p(s)).$$
Note that $p(s)$ is **monotone non-decreasing** in $s$, because halting in $\le s$ steps implies halting in $\le s + 1$ steps on the same random coins. (We do **not** require $q(s)$ to be monotone.) By condition 1 on $C$, every halting execution of $C(x, d)$ outputs $1$, so for every $s \ge 1$,
$$p(s) \le \Pr_C\{C(x, d) = 1\},$$
and by continuity from below of probability measures, $\lim_{s \to \infty} p(s) = \Pr_C\{C(x, d) = 1\}$.

### 3.1 Running time of $\Pi(x, w, d)$ (Property 1)

Since $C$ is a fixed randomized Turing machine, simulating one copy of $C(x, d)$ for at most $s$ steps (including generating independent uniform coin bits and decrementing a step counter) takes time bounded by a fixed polynomial in $|x|, d$, and $s$ (e.g., $O(s^2 + |x| + d)$ on a multi-tape TM, and in any standard TM model $\mathrm{poly}(|x|, d, s)$ whether $d$ is encoded in unary or binary, since $|d| = O(\log d) \le O(d)$). Checking $s \ge 4$ and $w = 0^s$, computing $M(s) = 256 s^3$ and $\tau_\Pi(s) = 256\alpha s^3 + 128 s^2$, running $M(s)$ copies, counting accepts, and comparing $X \ge \tau_\Pi(s)$ therefore runs in time polynomial in $d$, $|x|$, and $s = |w|$.

### 3.2 Completeness and simulation $t_C \succeq l_\Pi$ (Property 2)

Fix $x \in L$ and $d \in \mathbb{N}$. Since $\Pr_C\{C(x, d) = 1\} = 1$, we have $\lim_{t \to \infty} p(t) = 1 > \frac{1}{2}$, so the median time $t_C(x, d) = \min\{t \in \mathbb{N} \mid p(t) \ge \frac{1}{2}\}$ is finite. Set $s_1 := \max\{t_C(x, d), 4\} \ge 4$. By monotonicity of $p$, $p(s_1) \ge p(t_C(x, d)) \ge \frac{1}{2}$.

Since $\alpha \le \frac{1}{4}$ and $s_1 \ge 4$,
$$\frac{\tau_\Pi(s_1)}{M(s_1)} = \alpha + \frac{1}{2s_1} \le \frac{1}{4} + \frac{1}{8} = \frac{3}{8} = \frac{1}{2} - \frac{1}{8} \le p(s_1) - \frac{1}{8}.$$
Hence $X < \tau_\Pi(s_1)$ implies $\left|\frac{X}{M(s_1)} - p(s_1)\right| > \frac{1}{8}$. Applying (CH) with $N = M(s_1) = 256 s_1^3$ and $\varepsilon = \frac{1}{8}$ gives:
$$\Pr[X < \tau_\Pi(s_1)] \le 2 \exp\!\left(-2 \cdot \frac{1}{64} \cdot 256 s_1^3\right) = 2 e^{-8 s_1^3} \le 2 e^{-512} < 2^{-511} < \frac{1}{2}.$$
Therefore $q(s_1) = 1 - \Pr[X < \tau_\Pi(s_1)] > \frac{1}{2}$, so $0^{s_1}$ is a correct $\Pi^{(d)}$-proof of $x$. Because $\Pi$ rejects every string of length $< 4$, we obtain
$$4 \le l_\Pi(x, d) \le s_1 = \max\{t_C(x, d), 4\} \le t_C(x, d) + 4.$$
Thus $t_C$ dominates $l_\Pi$ on $L$ (with $p_{\mathrm{sim}}(z) = z + 4$ and $q_{\mathrm{sim}}(z) = z + 1$ in `TR10-193` Definition 2.5; for $|x| \ge 1$ we have $d \le |x|d < q_{\mathrm{sim}}(|x|d)$, and for $x = \varepsilon$ we have $l_\Pi(\varepsilon, d) = 4 = p_{\mathrm{sim}}(0)$ with $d' = 1 \le q_{\mathrm{sim}}(0)$).

### 3.3 Soundness (Property 3)

Fix $n, d \in \mathbb{N}$ and any $r \in \{0, 1\}^n$ such that $\Pr_C\{C(r, d) = 1\} \not\trianglerighteq \alpha$. In particular, $\Pr_C\{C(r, d) = 1\} \le \alpha$, so $p(s) \le \alpha$ for every $s \ge 1$.

Consider any string $w \in \{0, 1\}^*$. If $|w| < 4$ or $w \ne 0^{|w|}$, then $\Pr_\Pi\{\Pi(r, w, d) = 1\} = 0 < \frac{1}{8} \le \alpha$. Otherwise $w = 0^s$ with $s \ge 4$, and
$$\frac{\tau_\Pi(s)}{M(s)} = \alpha + \frac{1}{2s} \ge p(s) + \frac{1}{2s}.$$
Hence $X \ge \tau_\Pi(s)$ implies $\left|\frac{X}{M(s)} - p(s)\right| \ge \frac{1}{2s}$. Applying (CH) with $N = M(s) = 256 s^3$ and $\varepsilon = \frac{1}{2s}$ gives:
$$\Pr_\Pi\{\Pi(r, 0^s, d) = 1\} = \Pr[X \ge \tau_\Pi(s)] \le 2 \exp\!\left(-2 \cdot \frac{1}{4s^2} \cdot 256 s^3\right) = 2 e^{-128 s} \le 2 e^{-512} < 2^{-511} < \frac{1}{8} \le \alpha.$$
Since this holds for every $w \in \{0, 1\}^*$, we have the set inclusion
$$\{r \in \mathrm{supp}\, D_n : \exists w,\; \Pr_\Pi\{\Pi(r, w, d) = 1\} \trianglerighteq \alpha\} \subseteq \{r \in \mathrm{supp}\, D_n : \Pr_C\{C(r, d) = 1\} \trianglerighteq \alpha\},$$
whose $D_n$-measure is strictly less than $\frac{1}{d}$ by condition 3 on $C$.

### 3.4 Automatizability with correct proofs in $\Pi$ (Property 4)

Fix $x \in L$ and $d \in \mathbb{N}$. By Section 3.2, $K := l_\Pi(x, d)$ is finite and satisfies $K \ge 4$. Because $\Pi$ accepts only strings of the form $0^s$ with $s \ge 4$, we have $q(K) \ge \frac{1}{2}$.

Couple the execution of $A(x, d)$ with an infinite independent sequence of random variables $X^{(s_j)} \sim \mathrm{Binomial}(M(s_j), p(s_j))$ for all $j \ge 2$ ($s_j = 2^j$), so that $A(x, d)$ halts with output $0^{s_J}$ at the smallest $J \ge 2$ satisfying $X^{(s_J)} \ge \tau_A(s_J)$ (and diverges if no such $J$ exists).

Define the two failure events:
- $E_{\mathrm{bad}} := \bigcup_{\substack{j \ge 2 \\ q(s_j) < 1/2}} \{X^{(s_j)} \ge \tau_A(s_j)\}$ (some iteration whose length $s_j$ is *not* a correct $\Pi^{(d)}$-proof triggers acceptance);
- $E_{\mathrm{long}} := \{X^{(s^*)} < \tau_A(s^*)\}$, where $s^* := 2^{\lceil \log_2(4K) \rceil}$ is the smallest power of $2$ with $s^* \ge 4K$ (note $s^* \ge 16$ and $4K \le s^* < 8K$).

Observe that on $\overline{E_{\mathrm{bad}}} \cap \overline{E_{\mathrm{long}}}$:
- Since $X^{(s^*)} \ge \tau_A(s^*)$, $A(x, d)$ must halt at some iteration $s_J \le s^* < 8K = 8\, l_\Pi(x, d)$ with output $w = 0^{s_J}$.
- Since $E_{\mathrm{bad}}$ does not occur and $X^{(s_J)} \ge \tau_A(s_J)$, we must have $q(s_J) \ge \frac{1}{2}$, i.e., $w = 0^{s_J}$ is a **correct $\Pi^{(d)}$-proof** of $x$.

We now bound $\Pr[E_{\mathrm{bad}}] < \frac{1}{4}$ and $\Pr[E_{\mathrm{long}}] < \frac{1}{4}$.

**Claim A (Bounding $\Pr[E_{\mathrm{bad}}]$).** *For every integer $s \ge 4$, if $q(s) < \frac{1}{2}$, then $p(s) < \alpha + \frac{5}{8s}$.*

*Proof of Claim A.* Suppose for contradiction that $p(s) \ge \alpha + \frac{5}{8s}$. Then
$$p(s) - \frac{\tau_\Pi(s)}{M(s)} \ge \left(\alpha + \frac{5}{8s}\right) - \left(\alpha + \frac{1}{2s}\right) = \frac{1}{8s}.$$
Applying (CH) with $N = M(s) = 256 s^3$ and $\varepsilon = \frac{1}{8s}$ gives
$$1 - q(s) = \Pr[X < \tau_\Pi(s)] \le 2 \exp\!\left(-2 \cdot \frac{1}{64 s^2} \cdot 256 s^3\right) = 2 e^{-8s} \le 2 e^{-32} < 2^{-31} < \frac{1}{2},$$
so $q(s) > \frac{1}{2}$, contradicting $q(s) < \frac{1}{2}$. $\square$

For any $s \ge 4$ with $q(s) < \frac{1}{2}$, Claim A yields
$$\frac{\tau_A(s)}{M(s)} - p(s) > \left(\alpha + \frac{1}{s}\right) - \left(\alpha + \frac{5}{8s}\right) = \frac{3}{8s}.$$
Applying (CH) with $N = M(s) = 256 s^3$ and $\varepsilon = \frac{3}{8s}$ gives
$$\Pr[X^{(s)} \ge \tau_A(s)] \le 2 \exp\!\left(-2 \cdot \frac{9}{64 s^2} \cdot 256 s^3\right) = 2 e^{-72 s}.$$
By a union bound over all $j \ge 2$ (bounded by the sum over all integers $s \ge 4$),
$$\Pr[E_{\mathrm{bad}}] \le \sum_{s=4}^\infty 2 e^{-72 s} < \sum_{s=4}^\infty 2 \cdot 2^{-72 s} = \frac{2 \cdot 2^{-288}}{1 - 2^{-72}} < 4 \cdot 2^{-288} = 2^{-286} < \frac{1}{4}.$$

**Claim B (Bounding $\Pr[E_{\mathrm{long}}]$).** *$p(K) > \alpha + \frac{3}{8K}$.*

*Proof of Claim B.* Suppose for contradiction that $p(K) \le \alpha + \frac{3}{8K}$. Then
$$\frac{\tau_\Pi(K)}{M(K)} - p(K) \ge \left(\alpha + \frac{1}{2K}\right) - \left(\alpha + \frac{3}{8K}\right) = \frac{1}{8K}.$$
Applying (CH) with $N = M(K) = 256 K^3$ and $\varepsilon = \frac{1}{8K}$ gives
$$q(K) = \Pr[X \ge \tau_\Pi(K)] \le 2 \exp\!\left(-2 \cdot \frac{1}{64 K^2} \cdot 256 K^3\right) = 2 e^{-8K} \le 2 e^{-32} < 2^{-31} < \frac{1}{2},$$
contradicting $q(K) \ge \frac{1}{2}$. $\square$

Because $s^* \ge 4K > K$ and $p$ is monotone non-decreasing, Claim B gives
$$p(s^*) \ge p(K) > \alpha + \frac{3}{8K} \ge \alpha + \frac{3}{2 s^*}$$
(using $\frac{1}{K} \ge \frac{4}{s^*}$). Hence
$$p(s^*) - \frac{\tau_A(s^*)}{M(s^*)} > \left(\alpha + \frac{3}{2 s^*}\right) - \left(\alpha + \frac{1}{s^*}\right) = \frac{1}{2 s^*}.$$
Applying (CH) with $N = M(s^*) = 256 (s^*)^3$ and $\varepsilon = \frac{1}{2 s^*}$ gives
$$\Pr[E_{\mathrm{long}}] = \Pr[X^{(s^*)} < \tau_A(s^*)] \le 2 \exp\!\left(-2 \cdot \frac{1}{4 (s^*)^2} \cdot 256 (s^*)^3\right) = 2 e^{-128 s^*} \le 2 e^{-2048} < 2^{-2047} < \frac{1}{4}.$$

Combining Claims A and B by a union bound,
$$\Pr_{w \leftarrow A(x, d)}\bigl\{|w| < 8\, l_\Pi(x, d) \;\land\; \Pr_\Pi\{\Pi(x, w, d) = 1\} \ge \tfrac{1}{2}\bigr\} \ge 1 - \Pr[E_{\mathrm{bad}}] - \Pr[E_{\mathrm{long}}] > 1 - \frac{1}{4} - \frac{1}{4} = \frac{1}{2}.$$
Since $d \cdot |x| \ge 1$, $|w| < 8\, l_\Pi(x, d) \le 8 \cdot d \cdot |x| \cdot l_\Pi(x, d) + 4 = p(d \cdot |x| \cdot l_\Pi(x, d))$.

### 3.5 Running time and almost-sure halting of $A(x, d)$ (Property 5)

Suppose $A(x, d)$ halts and outputs $w = 0^s$, where $s = 2^J$ for some $J \ge 2$. Then $A(x, d)$ executed iterations $j = 2, 3, \dots, J$. In iteration $j$, computing $s_j = 2^j$, $M(s_j)$, $\tau_A(s_j)$, simulating $M(s_j) = 256 s_j^3$ copies of $C(x, d)$ for $s_j$ steps each, and comparing $X^{(s_j)} \ge \tau_A(s_j)$ takes time at most $Q(|x|, d, s_j)$ for a fixed polynomial $Q$ with non-negative integer coefficients (depending only on $C$), say $Q(|x|, d, s_j) = \sum_{a=0}^r c_a(|x|, d)\, s_j^a$ where each $c_a$ is a non-negative polynomial. Using the geometric series bound for $a \ge 1$:
$$\sum_{j=2}^J s_j^a = \sum_{j=2}^J 2^{aj} \le \frac{2^a}{2^a - 1} \cdot 2^{aJ} \le 2 s^a,$$
and for $a = 0$: $\sum_{j=2}^J 1 = J - 1 < \log_2 s \le s$, the total running time (plus $O(s)$ to write $0^s$) is bounded by a fixed polynomial in $|x|$, $d$, and $s = |w|$.

Finally, for every $x \in L$ and $d \in \mathbb{N}$, for every $j$ with $s_j \ge s^*$, we have $p(s_j) \ge p(s^*) > \alpha + \frac{3}{2 s^*} \ge \alpha + \frac{3}{2 s_j}$, so $p(s_j) - \frac{\tau_A(s_j)}{M(s_j)} > \frac{1}{2 s_j}$ and $\Pr[X^{(s_j)} < \tau_A(s_j)] \le 2 e^{-128 s_j}$. By independence across iterations,
$$\Pr[A(x, d) \text{ never halts}] \le \lim_{J \to \infty} \prod_{j : s^* \le s_j \le 2^J} 2 e^{-128 s_j} = 0,$$
so $A(x, d)$ halts with probability $1$. $\blacksquare$

---

## 4. Remark: Why Decoupling $\Pi_C$ from Lemma 4.2 Is Essential (Black-Box Obstruction)

A reader might ask whether the *literal, unchanged* proof system $\Pi_C^{\mathrm{orig}}(x, 1^T, d)$ of `TR10-193` Lemma 4.2 (accepting iff a single run of $C(x, d)$ accepts within $T$ steps) already admits a correct-proof automatizer $A$ (outputting $1^T$ with $\Pr[C(x, d)\text{ accepts in }\le T] \ge \frac{1}{2}$ and $T \le p(d |x| t_C(x, d))$ with probability $\ge \frac{1}{4}$).

In the **black-box** model (where $A$ accesses $C(x, d)$ only by running it), the answer is **no**: fix any length-bound polynomial $p$ and runtime-bound polynomial $r$ (w.l.o.g. non-decreasing in each argument, with $p(z) \ge z$), and fix input length $n$ ($d = 1$, $|x| = n$, $L = \{0,1\}^*$ so soundness is vacuous). Define five pairwise disjoint intervals $I_k = [t_k, p(n t_k)]$ with $t_1 = n$ and $t_{k+1} = p(n t_k) + 1$ ($k = 1, \dots, 5$), let $T_{\max}(n) := r(n, 1, p(n t_5))$, and set $t_6 = 2^{n^2}$. For $k \in \{1, \dots, 5\}$, define oracle $C_k$ with **cumulative** halting probabilities $p_{C_k}(t_j) = \frac{1}{2} - 2^{-n^2}$ ($1 \le j < k$), $p_{C_k}(t_k) = \frac{1}{2}$, and $p_{C_k}(t_6) = 1$ (placing probability mass $\frac{1}{2} - 2^{-n^2}$ at step $t_1$, mass $2^{-n^2}$ at step $t_k$, and mass $\frac{1}{2}$ at step $t_6$). Define the base oracle $C_0$ to place mass $\frac{1}{2} - 2^{-n^2}$ at step $t_1$ and mass $\frac{1}{2} + 2^{-n^2}$ at step $t_6$. Choose $n$ sufficiently large that $t_6 > T_{\max}(n)$ and $T_{\max}(n) \cdot 2^{-n^2} < \frac{1}{25}$. Truncating $A$ after $T_{\max}(n)$ steps preserves every output of length $\le p(n t_5)$ (since any such output is produced in time $\le r(n, 1, p(n t_5)) = T_{\max}(n)$). Within $T_{\max}(n)$ steps, $A$ makes at most $T_{\max}(n)$ independent calls to the oracle, and a single call to $C_k$ differs from $C_0$ in total variation distance by at most $2^{-n^2}$; by subadditivity of total variation distance for product distributions, the distinguishing advantage is at most $T_{\max}(n) \cdot 2^{-n^2} < \frac{1}{25}$. Thus if $A^{C_k}$ outputs a correct $\Pi_{C_k}^{\mathrm{orig}}$-proof of length $\le p(n t_k)$ (necessarily in $I_k$, since $p_{C_k}(t) < \frac{1}{2}$ for all $t < t_k$) with probability $\ge \frac{1}{4}$, then the truncated $A^{C_0}$ must output a string of length in $I_k$ with probability $> \frac{1}{4} - \frac{1}{25} = \frac{21}{100}$ for every $k \in \{1, \dots, 5\}$. Since $I_1, \dots, I_5$ are pairwise disjoint, summing over $k = 1, \dots, 5$ yields $1 > \frac{105}{100}$, a contradiction.

Thus modifying $\Pi_C$ (as in Section 2, which still defines a valid heuristic proof system equivalent to $C$ whose automatizer outputs correct proofs in the *same* proof system $\Pi$) is strictly necessary in the black-box setting — explaining the exact barrier encountered in `TR10-193` Remark 4.1 and the commented-out note in `arXiv:0908.2707v3` lines 990–994.

*(Scope note: Our proof uses no external assumptions beyond `(CH)` for Theorem 1; Corollaries 2 and 3 additionally invoke `TR10-193` Theorem 3.1 / Lemma 4.1 and `arXiv:0908.2707v3` Section 3 / Section 4 Proposition, respectively. Does not address `TR10-193` §6 Bullets 2–4, optimal **non-automatizable** heuristic proof systems, or white-box `PP`-type separation for the literal unchanged $\Pi_C^{\mathrm{orig}}$ of Lemma 4.2.)*
