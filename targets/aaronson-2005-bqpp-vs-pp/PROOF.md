# Proof: Unconditional Relativized Separation $\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ for All Non-Even $p \neq 2$ and Sharp $\mathsf{C}_2\mathsf{P}$ Upper Bound

## 1. Problem Statement, Primary Source, and Main Results

### 1.1 Primary Source and Verbatim Statement

**Primary source:** Scott Aaronson, *"Quantum Computing, Postselection, and Probabilistic Polynomial-Time"*, `arXiv:quant-ph/0412187v1` (23 December 2004; published in *Proc. R. Soc. A* **461**(2063):3473–3482, 2005, `doi:10.1098/rspa.2005.1546`), Section 4 (*Fantasy Quantum Mechanics*, `pp.tex` L525–609, Theorem `\label{bqpp}`) and Section 5 (*Open Problems*, `pp.tex` L629–634; verbatim identical in the published paper and author PDF `pp.pdf`).

> **Definition (`pp.tex`, L525–531):**
> "Next, for any nonnegative real number $p$, define $\mathsf{BQP}_{p}$ similarly to $\mathsf{BQP}$, except that when we measure, the probability of obtaining a basis state $|x\rangle$ equals $|\alpha_{x}|^{p}/\sum_{y}|\alpha_{y}|^{p}$ rather than $|\alpha_{x}|^{2}$. Thus $\mathsf{BQP}_{2}=\mathsf{BQP}$. Assume that all gates are unitary and that there are no intermediate measurements, just a single standard-basis measurement at the end."
>
> **Theorem (`\label{bqpp}`, `pp.tex`, L533–537):**
> "$\mathsf{PP}\subseteq\mathsf{BQP}_{p}\subseteq\mathsf{PSPACE}$ for all constants $p\neq2$, with $\mathsf{BQP}_{p}=\mathsf{PP}$ when $p\in\left\{ 4,6,8,\ldots\right\} $."
>
> **Open Question (`pp.tex`, L629–634):**
> "As for fantasy quantum mechanics, an interesting open question is whether $\mathsf{BQP}_{p}=\mathsf{PP}$ for all nonnegative real numbers $p\neq2$. A natural idea for simulating $\mathsf{BQP}_{p}$ in $\mathsf{PP}$ would be to use a Taylor series expansion for the probability masses $|\alpha_{x}|^{p}$. Unfortunately, I have no idea how to get fast enough convergence."

*(Remark on prior work: In `quant-ph/0401062v2`, Aaronson stated $\mathsf{BQP}_p \subseteq \mathsf{P}^{\#\mathsf{P}}$ without proof; `quant-ph/0412187v1` explicitly superseded its computational results and replaced the upper bound by $\mathsf{PSPACE}$. A subsequent claimed proof of $\mathsf{BQP}_p = \mathsf{PP}$ for odd integers $p > 2$ by Bebel and Yuen (`arXiv:1106.0572v1`) was withdrawn (`v2`, June 2011) due to failure of strong error reduction relative to Hilbert-space dimension.)*

### 1.2 Main Results and Exact Scope

We resolve Aaronson's relativizing simulation question negatively for **every** non-even real exponent $p \neq 2$, and unconditionally tighten Aaronson's $\mathsf{PSPACE}$ upper bound to the second level of Wagner's Counting Hierarchy $\mathsf{C}_2\mathsf{P} = \mathsf{PP}^{\mathsf{PP}}$:

- **Theorem 1 (Unconditional Relativized Separation for Every Non-Even Real $p > 0$).**
  For **every** real constant $p \in (0, \infty) \setminus \{2, 4, 6, \dots\}$ (computable or not), there exists an oracle $O_p \subseteq \{0, 1\}^*$ and a total unary language $L_p^{O_p} \subseteq 1^*$ such that
  $$L_p^{O_p} \;\in\; \mathsf{BQP}_p^{O_p} \setminus \mathsf{PP}^{O_p}.$$
  Moreover, $L_p^{O_p}$ is decided by a $\mathsf{LOGSPACE}$-uniform family of $O_p(n)$-qubit, $O_p(n)$-gate quantum circuits making only a **single** standard XOR oracle query per input and using exclusively gates from the finite exact gate set $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$.

- **Corollary 1.1 (Simultaneous Single-Oracle Separation).**
  For every countable subset $\mathcal{P} \subseteq (0, \infty) \setminus \{2, 4, 6, \dots\}$ (in particular, the set of all polynomial-time computable — hence all rational and algebraic — non-even positive real numbers), there exists a **single** oracle $O^* \subseteq \{0, 1\}^*$ such that
  $$\mathsf{BQP}_p^{O^*} \;\not\subseteq\; \mathsf{PP}^{O^*} \qquad \text{simultaneously for every } p \in \mathcal{P}.$$

- **Proposition 1.2 (Boundary Case $p = 0$).**
  Under the support-weight convention $0^0 = 0$ (i.e., $|\alpha_x|^0 = \mathbf{1}[\alpha_x \neq 0]$), which is implicit in Aaronson's proof of Theorem `\label{bqpp}` (`pp.tex` L554), the exact same $1$-query $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ construction yields an oracle $O_0$ with $\mathsf{BQP}_0^{O_0} \not\subseteq \mathsf{PP}^{O_0}$ (and $p = 0$ may be included in $\mathcal{P}$ in Corollary 1.1). *(Under the alternative convention $0^0 = 1$ in `quant-ph/0401062` fn. 3, every basis state has equal weight $1$, rendering measurement probabilities independent of all gates and oracles.)*

- **Theorem 2 (Sharp Unconditional & Relativizing Upper Bound in $\mathsf{C}_2\mathsf{P}$).**
  For every polynomial-time computable real constant $p > 0$ and every uniform polynomial-size $\mathsf{BQP}_p$ circuit family over a finite universal unitary gate set (or any polynomial-time computable $1$- and $2$-qubit unitary gate set),
  $$\mathsf{BQP}_p \;\subseteq\; \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} \;=\; \mathsf{PP}^{\mathsf{PP}} \;=\; \mathsf{C}_2\mathsf{P} \;\subseteq\; \mathsf{CH} \;\subseteq\; \mathsf{PSPACE},$$
  where $\mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]}$ denotes a $\mathsf{PP}$ machine making a **single** oracle query to a $\mathsf{PP}$ language along each computation path (which equals $\mathsf{PP}^{\mathsf{PP}} = \mathsf{C}_2\mathsf{P}$ by Wagner 1986 and Torán 1991; we write `1 query/path` explicitly to distinguish this from a single path-independent query, which collapses to $\mathsf{PP}$ by Fortnow–Reingold 1996). This inclusion relativizes: $\mathsf{BQP}_p^O \subseteq (\mathsf{C}_2\mathsf{P})^O$ for every oracle $O$.
  Moreover, for $p = 0$ under $0^0 = 0$ restricted to exact circuits over $\{H, X, S, \mathrm{Toffoli}\}$ (note Solovay–Kitaev fails at $p = 0$ by discontinuity at $0$), $\mathsf{BQP}_0 \subseteq \mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]} \subseteq \mathsf{C}_2\mathsf{P}$.

**Exact Scope / Open Remainder:** Theorem 1 completely rules out **any relativizing proof** of $\mathsf{BQP}_p = \mathsf{PP}$ for every non-even $p \ge 0$ (in particular showing why Aaronson's Taylor-series simulation idea and Bebel–Yuen's relativizing `AWPP` approach cannot succeed), and Theorem 2 narrows Aaronson's $\mathsf{PP} \subseteq \mathsf{BQP}_p \subseteq \mathsf{PSPACE}$ bracket to $\mathsf{PP} \subseteq \mathsf{BQP}_p \subseteq \mathsf{C}_2\mathsf{P}$. Determining whether $\mathsf{BQP}_p = \mathsf{PP}$ holds in the **unrelativized** world remains open: any proof of equality must be non-relativizing, while any unrelativized separation $\mathsf{BQP}_p \neq \mathsf{PP}$ would imply $\mathsf{PP} \neq \mathsf{C}_2\mathsf{P}$ (and hence $\mathsf{PP} \neq \mathsf{PSPACE}$).

---

## 2. Preliminaries and Elementary Lemmas

Throughout, for a positive even integer $B$, define the finite grid of squared normalized block sums
$$G_B \;:=\; \left\{\left(\frac{2k}{B}\right)^2 \;\middle|\; k \in \{0, 1, \dots, B/2\}\right\} \;\subseteq\; [0, 1].$$
For any oracle block $x = (x_1, \dots, x_B) \in \{-1, +1\}^B$, its sum $S(x) := \sum_{i=1}^B x_i$ is an even integer in $\{-B, -B + 2, \dots, B\}$, so $(S(x)/B)^2 \in G_B$.

**Lemma 2.1 (Block-Sum Even-Monomial Identity via Newton's Identities).**
*Let $B \ge 2$ be an even integer, and let $\nu$ be a probability distribution on $G_B$. Define a distribution $\mathcal{B}(\nu)$ on $x = (x_1, \dots, x_B) \in \{-1, +1\}^B$ by:*
1. *sample $t \sim \nu$ (so $t = (2k/B)^2$ for a unique $k \in \{0, \dots, B/2\}$);*
2. *sample a uniformly random sign $\sigma \in \{-1, +1\}$ and set $S := 2\sigma k$;*
3. *sample $x \in \{-1, +1\}^B$ uniformly among all $\binom{B}{(B+S)/2}$ strings with $\sum_{i=1}^B x_i = S$.*

*Then for every subset $I \subseteq \{1, \dots, B\}$ of size $\ell = |I|$:*
- *if $\ell$ is odd, $\mathbb{E}_{x \sim \mathcal{B}(\nu)}\!\left[\prod_{i \in I} x_i\right] = 0$;*
- *if $\ell = 2r$ is even ($0 \le r \le B/2$), there exists a real polynomial $h_{B, r}(t)$ of degree at most $r$ (depending only on $B$ and $r$, not on $\nu$ or $I$) such that*
  $$\mathbb{E}_{x \sim \mathcal{B}(\nu)}\!\left[\prod_{i \in I} x_i\right] \;=\; \mathbb{E}_{t \sim \nu}\!\left[h_{B, r}(t)\right].$$

*Proof.* If $\ell$ is odd, replacing $x$ by $-x$ flips $\sigma \mapsto -\sigma$ and preserves the law $\mathcal{B}(\nu)$ while multiplying $\prod_{i \in I} x_i$ by $(-1)^\ell = -1$, so the expectation is $0$.

Now suppose $\ell = 2r$ is even ($0 \le 2r \le B$). Condition on a fixed realization of $t = (2k/B)^2$ and $S = 2\sigma k$. Since the conditional distribution of $x$ is invariant under all $B!$ permutations of coordinates, the conditional expectation of $\prod_{i \in I} x_i$ is independent of $I$ and therefore equals its average over all $\binom{B}{\ell}$ subsets $I$ of size $\ell$:
$$\mathbb{E}\!\left[\prod_{i \in I} x_i \,\middle|\, S\right] \;=\; \frac{1}{\binom{B}{\ell}} e_\ell(x_1, \dots, x_B),$$
where $e_\ell$ is the $\ell$-th elementary symmetric polynomial (which is constant on every string $x \in \{-1, +1\}^B$ with sum $S$). For any $x \in \{-1, +1\}^B$, the $j$-th power sum is
$$p_j(x) \;:=\; \sum_{i=1}^B x_i^j \;=\; \begin{cases} B & \text{if } j \text{ is even}, \\ S & \text{if } j \text{ is odd}. \end{cases}$$
Recall Newton's identities: $e_0(x) = 1$ and, for every $m \ge 1$,
$$m\, e_m(x) \;=\; \sum_{j=1}^m (-1)^{j-1} e_{m-j}(x)\, p_j(x).$$
We show by induction on $m \ge 0$ that $e_m(x) = g_{B, m}(S)$ for a polynomial $g_{B, m}$ of degree at most $m$ satisfying $g_{B, m}(-S) = (-1)^m g_{B, m}(S)$: for $m = 0$, $g_{B, 0}(S) = 1$ has degree $0$ and even parity; for $m \ge 1$, each term $e_{m-j}(x) p_j(x)$ has degree $\le (m - j) + 0 < m$ (if $j$ is even, parity $(-1)^{m-j} = (-1)^m$) or degree $\le (m - j) + 1 \le m$ (if $j$ is odd, parity $(-1)^{m-j} \cdot (-1) = (-1)^m$). Setting $m = \ell = 2r$, $g_{B, 2r}(S)$ is an even polynomial of degree $\le 2r$ in $S$, so $g_{B, 2r}(S) / \binom{B}{2r} = h_{B, r}(S^2 / B^2) = h_{B, r}(t)$ for a polynomial $h_{B, r}$ of degree $\le r$. Taking expectation over $(t, \sigma)$ yields the claim. $\square$

**Lemma 2.2 (Forward-Difference MVT and Rescaled Markov Brothers' Inequality).**
1. *For every $r \ge 0$, real $a$, $h > 0$, and $C^r$ function $f : [a, a + rh] \to \mathbb{R}$, there exists $\xi \in [a, a + rh]$ such that*
   $$\Delta_h^r f(a) \;:=\; \sum_{j=0}^r (-1)^{r-j} \binom{r}{j} f(a + j h) \;=\; h^r f^{(r)}(\xi).$$
2. *For every real polynomial $P$ of degree at most $d \ge 1$, every $0 < \varepsilon \le \frac{1}{2}$, and every integer $r \ge 1$,*
   $$\|P^{(r)}\|_{L^\infty([\varepsilon, 1])} \;\le\; 4^r d^{2r} \|P\|_{L^\infty([\varepsilon, 1])}.$$
   *Similarly, on $[0, 1]$, $\|P'\|_{L^\infty([0, 1])} \le 2 d^2 \|P\|_{L^\infty([0, 1])}$.*

*Proof.*
1. By induction on $r$. For $r = 0$, $\Delta_h^0 f(a) = f(a) = h^0 f^{(0)}(a)$ with $\xi = a$. For $r \ge 1$, Pascal's identity $\binom{r}{j} = \binom{r-1}{j-1} + \binom{r-1}{j}$ gives $\Delta_h^r f(a) = \Delta_h^{r-1} f(a + h) - \Delta_h^{r-1} f(a)$. Applying the ordinary Mean Value Theorem to $g(t) := \Delta_h^{r-1} f(t)$ on $[a, a + h]$ gives $c \in (a, a + h)$ with $\Delta_h^r f(a) = h\, g'(c) = h\, \Delta_h^{r-1}(f')(c)$. Applying the induction hypothesis to $f'$ on $[c, c + (r - 1)h] \subseteq [a, a + rh]$ produces $\xi \in [a, a + rh]$ with $\Delta_h^r f(a) = h^r f^{(r)}(\xi)$.
2. By A. A. Markov's inequality (1889), every polynomial $Q$ of degree $\le d$ on $[-1, 1]$ satisfies $\|Q'\|_{L^\infty([-1, 1])} \le d^2 \|Q\|_{L^\infty([-1, 1])}$. Iterating $r$ times gives $\|Q^{(r)}\|_{L^\infty([-1, 1])} \le d^2 (d - 1)^2 \cdots (d - r + 1)^2 \|Q\|_{L^\infty([-1, 1])} \le d^{2r} \|Q\|_{L^\infty([-1, 1])}$ (trivially holding as $0 \le \cdots$ if $r > d$). For any interval $[a, b]$ of length $L = b - a > 0$, rescaling $Q(u) := P\!\left(\frac{a + b}{2} + \frac{L}{2} u\right)$ yields $\|P^{(r)}\|_{L^\infty([a, b])} = (2/L)^r \|Q^{(r)}\|_{L^\infty([-1, 1])} \le (2/L)^r d^{2r} \|P\|_{L^\infty([a, b])}$. On $[0, 1]$, $2/L = 2$; on $[\varepsilon, 1]$ with $\varepsilon \le \frac{1}{2}$, $L = 1 - \varepsilon \ge \frac{1}{2}$ so $2/L \le 4$. $\square$

**Lemma 2.3 (Exact `CSWAP`-Hadamard $p$-Norm Scaling Gadget).**
*For every integer $K \ge 1$, there is an explicit unitary circuit $W_K$ acting on one control qubit $|c\rangle$ and two $K$-qubit ancilla registers $|A\rangle, |B\rangle$ (initialized to $|0^K\rangle_A |0^K\rangle_B$), composed exclusively of $2K$ unconditional Hadamard gates, $K$ Toffoli gates, and $2K$ CNOT gates, such that:*
- $W_K |0\rangle_c |0^K\rangle_A |0^K\rangle_B = |0\rangle_c |0^K\rangle_A |0^K\rangle_B$ *(a single basis state of amplitude $1$, multiplying $|\cdot|^p$-mass by $1$)*;
- $W_K |1\rangle_c |0^K\rangle_A |0^K\rangle_B = |1\rangle_c \otimes 2^{-K} \sum_{u, v \in \{0, 1\}^K} |u\rangle_A |v\rangle_B$ *($2^{2K}$ basis states each of amplitude $2^{-K}$, multiplying $|\cdot|^p$-mass by $2^{2K} \cdot (2^{-K})^p = 2^{K(2 - p)}$ for every $p \ge 0$, including $p = 0$ under $0^0 = 0$)*.

*Proof.* Define $W_K$ in three steps: (i) apply $H^{\otimes K}$ unconditionally to register $A$; (ii) apply $K$ Fredkin (`CSWAP`) gates controlled on $c = 1$ swapping each qubit $A_i$ with $B_i$ (each `CSWAP` decomposes into $\mathrm{CNOT}(B_i \to A_i)$, $\mathrm{Toffoli}(c, A_i \to B_i)$, $\mathrm{CNOT}(B_i \to A_i)$); (iii) apply $H^{\otimes K}$ unconditionally to register $A$. If $c = 0$, step (ii) is the identity, so $H^{\otimes K} H^{\otimes K} |0^K\rangle_A |0^K\rangle_B = |0^K\rangle_A |0^K\rangle_B$. If $c = 1$, step (ii) moves $H^{\otimes K}|0^K\rangle$ into $B$ and $|0^K\rangle$ into $A$, so step (iii) produces $(H^{\otimes K}|0^K\rangle_A)(H^{\otimes K}|0^K\rangle_B) = 2^{-K}\sum_{u,v} |u\rangle_A |v\rangle_B$. For any amplitude $\beta \in \mathbb{C}$, the total $|\cdot|^p$-mass across the $2^{2K}$ states is $2^{2K} |2^{-K}\beta|^p = 2^{K(2 - p)} |\beta|^p$ (and $0$ when $\beta = 0$ under $0^0 = 0$). $\square$

---

## 3. Proof of Theorem 1, Corollary 1.1, and Proposition 1.2

Fix any constant $p \in [0, \infty) \setminus \{2, 4, 6, \dots\}$, and set $\alpha := p/2$. Define the target function $f_\alpha : [0, 1] \to [0, 1]$ by $f_\alpha(t) := t^\alpha$ when $p > 0$, and $f_0(t) := \mathbf{1}[t > 0]$ when $p = 0$ (matching $0^0 = 0$). Notice $f_\alpha(0) = 0$ in all cases.

### 3.1 Moment-Matching Lemma on $G_B$

**Lemma 3.1 (Moment-Matching Distributions with Polynomial Lower Mass).**
*Fix $p \in [0, \infty) \setminus \{2, 4, 6, \dots\}$, $\alpha = p/2$, and any ratio $R \ge 1$ (we use $R = 20$). There exist constants $c_p, C_p, \gamma_p > 0$ depending only on $p$ and $R$ such that for every integer $d \ge 1$ and every even integer $B \ge C_p\, d^{\gamma_p}$, there exist two probability distributions $\mu_+, \mu_-$ supported on $G_B$ satisfying:*
1. $\mathbb{E}_{t \sim \mu_+}[t^r] = \mathbb{E}_{t \sim \mu_-}[t^r]$ *for all $r \in \{0, 1, \dots, d\}$;*
2. $\mathbb{E}_{t \sim \mu_+}[f_\alpha(t)] > R \cdot \mathbb{E}_{t \sim \mu_-}[f_\alpha(t)]$; *and*
3. $\mathbb{E}_{t \sim \mu_+}[f_\alpha(t)] \ge c_p\, d^{-\gamma_p}$.

*Proof.* First observe that consecutive elements of $G_B$ satisfy
$$\left(\frac{2(k+1)}{B}\right)^2 - \left(\frac{2k}{B}\right)^2 \;=\; \frac{4(2k + 1)}{B^2} \;\le\; \frac{4(B - 1)}{B^2} \;<\; \frac{4}{B} \qquad (0 \le k < B/2).$$
Hence, for every subinterval $[\varepsilon, 1] \subseteq [0, 1]$ with $\varepsilon + 4/B \le 1$, every $x \in [\varepsilon, 1]$ lies within distance $4/B$ of some $t \in G_B \cap [\varepsilon, 1]$ (in fact, for every $x \in [0, 1 - 4/B]$, there exists $t \in G_B$ with $x \le t < x + 4/B$).

**Case 1: $p > 0$ (so $\alpha = p/2 > 0$ and $\alpha \notin \mathbb{Z}_{\ge 1}$).**
Set $m := \lceil \alpha \rceil \ge 1$, so $m - 1 < \alpha < m$, and define $\delta_1 := \alpha - (m - 1) \in (0, 1)$ and $\delta_2 := m - \alpha \in (0, 1)$. Define the explicit constants (depending only on $p$ and $R$):
$$A_m \;:=\; 2 R (2m)^\alpha, \qquad B_m \;:=\; A_m \sum_{j=0}^{m-1} (2m)^j.$$
For any integer $d \ge 1$, set:
$$t_0 \;:=\; \left(16 R \cdot 4^m d^{2m}\right)^{-1/\delta_2}, \qquad \varepsilon \;:=\; t_0 \cdot \min\!\left(\frac{1}{4m},\; (12 B_m)^{-1/\delta_1}\right).$$
Observe that $16 R \cdot 4^m d^{2m} \ge 64$, so $t_0 \in (0, \frac{1}{64}] \subseteq (0, \frac{1}{2}]$, $0 < \varepsilon \le \frac{t_0}{4m} < \frac{1}{2}$, and $m\varepsilon \le \frac{t_0}{4} < \frac{1}{2} < 1$. Assume the even integer $B$ satisfies
$$B \;\ge\; \max\!\left(\frac{4}{\varepsilon},\; \frac{128 R d^2}{\varepsilon^\alpha}\right).$$
Notice that since $t_0 = \Theta_{p, R}(d^{-2m/\delta_2})$ and $\varepsilon = \Theta_{p, R}(t_0)$, this condition has the form $B \ge C_p d^{\gamma_p}$ (with $\gamma_p := 2 + \frac{2m\alpha}{\delta_2} + \frac{2m}{\delta_2}$), and $\varepsilon^\alpha = \Theta_{p, R}(d^{-2m\alpha/\delta_2}) \ge c_p d^{-\gamma_p}$. Also note that since $\varepsilon^\alpha < 1 \le R$, $B \ge 128 R d^2 / \varepsilon^\alpha > 32 d^2$, and $4/B \le \varepsilon$.

Let $S := \{0\} \cup (G_B \cap [\varepsilon, 1]) \subseteq G_B$. We claim that **no** real polynomial $P(t) = \sum_{r=0}^d c_r t^r$ of degree at most $d$ satisfies
$$t^\alpha \;\le\; P(t) \;\le\; R\, t^\alpha \qquad \forall t \in S. \tag{$\star$}$$
Suppose for contradiction that such a polynomial $P$ exists.
- *Step (i) — Uniform bound on $[\varepsilon, 1]$:* Set $M_0^{\text{all}} := \|P\|_{L^\infty([\varepsilon, 1])} = |P(x_*)|$ for some $x_* \in [\varepsilon, 1]$. Pick $t_* \in G_B \cap [\varepsilon, 1]$ with $|x_* - t_*| \le 4/B$. By the Mean Value Theorem and Lemma 2.2(2) (since $\varepsilon \le 1/2$),
  $$M_0^{\text{all}} \;=\; |P(x_*)| \;\le\; |P(t_*)| + \frac{4}{B}\|P'\|_{L^\infty([\varepsilon, 1])} \;\le\; R + \frac{16 d^2}{B} M_0^{\text{all}}.$$
  Because $B > 32 d^2$, we have $\frac{16 d^2}{B} < \frac{1}{2}$, hence $M_0^{\text{all}} \le 2R$. By Lemma 2.2(2) again,
  $$\|P'\|_{L^\infty([\varepsilon, 1])} \;\le\; 8 R d^2, \qquad M_m^{\text{all}} \;:=\; \|P^{(m)}\|_{L^\infty([\varepsilon, 1])} \;\le\; 2 R \cdot 4^m d^{2m}.$$
- *Step (ii) — Pointwise bound on $[\varepsilon, m\varepsilon]$ and backward induction on derivatives:* For every real $x \in [\varepsilon, m\varepsilon] \subseteq [\varepsilon, 1]$, pick $t_x \in G_B \cap [\varepsilon, 1]$ with $|x - t_x| \le 4/B \le \varepsilon \le x$. Then $t_x \le 2x \le 2m\varepsilon$, and using $32 d^2 / B \le \varepsilon^\alpha / (4R) \le \varepsilon^\alpha$:
  $$|P(x)| \;\le\; |P(t_x)| + \frac{4}{B}\|P'\|_{L^\infty([\varepsilon, 1])} \;\le\; R(2m\varepsilon)^\alpha + \frac{32 R d^2}{B} \;\le\; R(2m)^\alpha \varepsilon^\alpha + R \varepsilon^\alpha \;\le\; 2 R (2m)^\alpha \varepsilon^\alpha \;=\; A_m \varepsilon^\alpha.$$
  For each $r \in \{0, 1, \dots, m - 1\}$, applying Lemma 2.2(1) to $P$ on $[\varepsilon, \varepsilon + r\varepsilon] \subseteq [\varepsilon, m\varepsilon]$ with step $h = \varepsilon$ yields $\xi_r \in [\varepsilon, m\varepsilon]$ such that
  $$|P^{(r)}(\xi_r)| \;=\; \frac{|\Delta_\varepsilon^r P(\varepsilon)|}{\varepsilon^r} \;\le\; \frac{1}{\varepsilon^r} \sum_{j=0}^r \binom{r}{j} |P(\varepsilon + j\varepsilon)| \;\le\; 2^r A_m \varepsilon^{\alpha - r}.$$
  Write $M_r := \|P^{(r)}\|_{L^\infty([\varepsilon, m\varepsilon])}$ for $0 \le r \le m$. Since $[\varepsilon, m\varepsilon]$ has length $(m - 1)\varepsilon \le m\varepsilon$, the Mean Value Theorem gives for every $r \in \{0, \dots, m - 1\}$:
  $$M_r \;\le\; |P^{(r)}(\xi_r)| + m\varepsilon \cdot M_{r+1} \;\le\; 2^r A_m \varepsilon^{\alpha - r} + m\varepsilon \cdot M_{r+1}.$$
  Unrolling this recurrence from $r$ up to $m$ (using $M_m \le M_m^{\text{all}}$ and $\varepsilon^{j - r} \cdot \varepsilon^{\alpha - j} = \varepsilon^{\alpha - r}$) gives, for every $r \in \{0, 1, \dots, m - 1\}$,
  $$|P^{(r)}(\varepsilon)| \;\le\; M_r \;\le\; \left(A_m \sum_{j=r}^{m-1} m^{j - r} 2^j\right) \varepsilon^{\alpha - r} + m^{m - r} \varepsilon^{m - r} M_m^{\text{all}} \;\le\; B_m \varepsilon^{\alpha - r} + m^{m - r} \varepsilon^{m - r} M_m^{\text{all}}.$$
- *Step (iii) — Taylor contradiction at $t_0$:* By Taylor's theorem centered at $\varepsilon$ evaluated at $t_0 \in [\varepsilon, 1]$, there exists $\zeta \in [\varepsilon, t_0]$ with
  $$P(t_0) \;=\; \sum_{r=0}^{m-1} \frac{P^{(r)}(\varepsilon)}{r!} (t_0 - \varepsilon)^r \;+\; \frac{P^{(m)}(\zeta)}{m!} (t_0 - \varepsilon)^m.$$
  Using $0 \le t_0 - \varepsilon \le t_0$, $m\varepsilon \le t_0 / 4 < t_0 / 2$, $\alpha - r \ge \delta_1 > 0$ for $0 \le r \le m - 1$, $\sum_{r=0}^{m-1} 1/r! \le 1 + 1 + \sum_{k=1}^\infty 2^{-k} = 3$, and $\sum_{r=0}^{m-1} 2^{-(m-r)} < 1$:
  \begin{align*}
  |P(t_0)| &\;\le\; \sum_{r=0}^{m-1} \frac{B_m}{r!} \left(\frac{\varepsilon}{t_0}\right)^{\alpha - r} t_0^\alpha \;+\; M_m^{\text{all}} t_0^m \sum_{r=0}^{m-1} \frac{1}{r!} 2^{-(m - r)} \;+\; \frac{M_m^{\text{all}}}{m!} t_0^m \\
  &\;\le\; 3 B_m \left(\frac{\varepsilon}{t_0}\right)^{\delta_1} t_0^\alpha \;+\; 2 M_m^{\text{all}} t_0^m \;=\; \left[3 B_m \left(\frac{\varepsilon}{t_0}\right)^{\delta_1} + 4 R \cdot 4^m d^{2m} t_0^{\delta_2}\right] t_0^\alpha.
  \end{align*}
  By our choice of $t_0$ and $\varepsilon$, the first term in brackets is $\le \frac{1}{4}$ and the second equals $\frac{1}{4}$, so $|P(t_0)| \le \frac{1}{2} t_0^\alpha$. On the other hand, choosing $t^\# \in G_B$ with $t_0 \le t^\# < t_0 + 4/B \le 1$, we have $t^\# \in S$, so $P(t^\#) \ge (t^\#)^\alpha \ge t_0^\alpha$. By the Mean Value Theorem and $B \ge 128 R d^2 / \varepsilon^\alpha$,
  $$|P(t^\#) - P(t_0)| \;\le\; \frac{4}{B}\|P'\|_{L^\infty([\varepsilon, 1])} \;\le\; \frac{32 R d^2}{B} \;\le\; \frac{1}{4}\varepsilon^\alpha \;<\; \frac{1}{4} t_0^\alpha.$$
  Thus $P(t_0) \ge P(t^\#) - \frac{1}{4} t_0^\alpha > \frac{3}{4} t_0^\alpha > \frac{1}{2} t_0^\alpha \ge |P(t_0)|$, contradiction! Hence $(\star)$ has no solution.

**Case 2: $p = 0$ ($\alpha = 0$, $f_0(t) = \mathbf{1}[t > 0]$).**
Take $S := G_B$, $\varepsilon := 1$ (so $\varepsilon^0 = 1$), and $B \ge \max(8 d^2,\, 5\sqrt{R}\, d)$. Suppose $P$ of degree $\le d$ satisfies $f_0(t) \le P(t) \le R f_0(t)$ on $G_B$, so $P(0) = 0$ and $1 \le P(t) \le R$ on $G_B \setminus \{0\}$. Set $M_0 := \|P\|_{L^\infty([0, 1])}$; every $x \in [0, 1]$ lies within $2/B$ of some $t \in G_B$, so by Lemma 2.2(2), $M_0 \le R + \frac{2}{B}(2 d^2 M_0) \le R + \frac{1}{2} M_0 \implies M_0 \le 2R \implies \|P'\|_{L^\infty([0, 1])} \le 4 R d^2$. At $t_1 := (2/B)^2 = 4/B^2 \in G_B \setminus \{0\}$,
$$1 \;\le\; P(t_1) \;=\; |P(t_1) - P(0)| \;\le\; 4 R d^2 \cdot \frac{4}{B^2} \;=\; \frac{16 R d^2}{B^2} \;<\; 1,$$
contradiction!

**Extracting $\mu_+, \mu_-$ via Farkas' Lemma (both cases unified).**
In both cases, the finite linear system in $c = (c_0, \dots, c_d) \in \mathbb{R}^{d+1}$,
$$-\sum_{r=0}^d c_r t^r \;\le\; -f_\alpha(t) \quad\text{and}\quad +\sum_{r=0}^d c_r t^r \;\le\; R\, f_\alpha(t) \qquad (\forall t \in S),$$
is infeasible. By Farkas' Lemma, there exist nonnegative vectors $y_+, y_- \in \mathbb{R}_{\ge 0}^S$ such that
$$\sum_{t \in S} y_+(t)\, t^r \;=\; \sum_{t \in S} y_-(t)\, t^r \quad (\forall r \in \{0, \dots, d\}), \qquad\text{and}\qquad \sum_{t \in S} y_+(t)\, f_\alpha(t) \;>\; R \sum_{t \in S} y_-(t)\, f_\alpha(t).$$
Set $\delta_0 := \min(y_+(0), y_-(0))$ and define $z_\pm(0) := y_\pm(0) - \delta_0 \ge 0$, $z_\pm(t) := y_\pm(t)$ for $t \in S \setminus \{0\}$. Because subtracting $\delta_0$ at $t = 0$ changes both sides of the $r = 0$ equation by $\delta_0$, leaves all $r \ge 1$ moments unchanged, and leaves both $\sum z_\pm(t) f_\alpha(t)$ unchanged (as $f_\alpha(0) = 0$), we still have $\sum z_+(t) f_\alpha(t) > R \sum z_-(t) f_\alpha(t) \ge 0$. In particular, $Z := \sum_{t \in S} z_+(t) = \sum_{t \in S} z_-(t) > 0$. Define the probability distributions $\mu_\pm(t) := z_\pm(t) / Z$ on $S \subseteq G_B$. Properties (1) and (2) hold immediately. For property (3), note that $\min(\mu_+(0), \mu_-(0)) = 0$ and every $t \in S \setminus \{0\}$ satisfies $f_\alpha(t) \ge \varepsilon^\alpha$:
- if $\mu_+(0) = 0$, then $\mathbb{E}_{\mu_+}[f_\alpha] \ge \varepsilon^\alpha$;
- if $\mu_-(0) = 0$, then $\mathbb{E}_{\mu_-}[f_\alpha] \ge \varepsilon^\alpha$, hence $\mathbb{E}_{\mu_+}[f_\alpha] > R\, \mathbb{E}_{\mu_-}[f_\alpha] \ge R\varepsilon^\alpha \ge \varepsilon^\alpha$.

In both cases, $\mathbb{E}_{\mu_+}[f_\alpha] \ge \varepsilon^\alpha \ge c_p d^{-\gamma_p}$. $\square$

### 3.2 The $1$-Query $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ Language $L_p^O$

Fix $p \in [0, \infty) \setminus \{2, 4, 6, \dots\}$ and define the integer constants
$$c_p \;:=\; \left\lceil \frac{2}{|2 - p|} \right\rceil \;\ge\; 1, \qquad q_n \;:=\; \lfloor \sqrt{n} \rfloor, \qquad \tau_p(n) \;:=\; 2^{-q_n |2 - p|}.$$
For each input length $n \ge 1$, set $M := 2^{2n}$ and $B := 2^{2n}$, and interpret the restriction $O_n : \{0, 1\}^{4n} \to \{0, 1\}$ of an oracle $O$ to query length $4n$ as $M$ blocks of $B$ signs $x^{(j)}_k := (-1)^{O_n(j, k)} \in \{-1, +1\}$ ($j \in \{0, 1\}^{2n}$, $k \in \{0, 1\}^{2n}$). Let $u_j := \frac{1}{B} \sum_{k \in \{0, 1\}^{2n}} x^{(j)}_k \in [-1, 1]$ and define the oracle statistic
$$\Phi_p(O_n) \;:=\; \frac{1}{M} \sum_{j \in \{0, 1\}^{2n}} f_\alpha(u_j^2) \;=\; \begin{cases} \frac{1}{M} \sum_j |u_j|^p & \text{if } p > 0, \\ \frac{1}{M} \sum_j \mathbf{1}[u_j \neq 0] & \text{if } p = 0. \end{cases}$$
Let $n_0(p) := \max\!\big(\lceil(|2 - p| + 4)^2\rceil,\; \lceil(4/|2 - p| + 1)^2\rceil\big) \ge 17$. Observe that for every $n \ge n_0(p)$:
- $\sqrt{n} \ge 4/|2 - p| + 1 \implies q_n = \lfloor\sqrt{n}\rfloor > 4/|2 - p| \implies \tau_p(n) = 2^{-q_n |2 - p|} < 2^{-4} < \frac{1}{3}$;
- $\sqrt{n} \ge |2 - p| + 4 \implies q_n |2 - p| \le \sqrt{n}(\sqrt{n} - 4) = n - 4\sqrt{n} < n \implies \frac{2^{-2n}}{\tau_p(n)} = 2^{-2n + q_n |2 - p|} < 2^{-n} \le 2^{-17} < \frac{1}{100}$.

**Proposition 3.2 (Exact $1$-Query $\mathsf{BQP}_p^O$ Algorithm).**
*Let $O$ be any oracle satisfying the promise that for every $n \ge n_0(p)$, either $\Phi_p(O_n) \ge 3\tau_p(n)$ or $\Phi_p(O_n) \le \frac{1}{3}\tau_p(n)$. Define the total language*
$$L_p^O \;:=\; \left\{1^n \;\middle|\; n \ge n_0(p) \text{ and } \Phi_p(O_n) \ge 3\tau_p(n)\right\}.$$
*Then $L_p^O \in \mathsf{BQP}_p^O$, decided by a $\mathsf{LOGSPACE}$-uniform family of $O_p(n)$-qubit, $O_p(n)$-gate circuits over $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ making $1$ XOR oracle query.*

*Proof.* On input $w \notin \{1^n : n \ge n_0(p)\}$, reject deterministically. On input $1^n$ with $n \ge n_0(p)$, set $K_1 := (c_p + 1) n$ (so $(K_1 - n)|2 - p| = c_p n |2 - p| \ge 2n$), and set $K_2 := K_1 - q_n \ge 1$ if $p \in [0, 2)$ or $K_2 := q_n \ge 1$ if $p > 2$. Allocate registers:
$$|b\rangle_1 \otimes |q\rangle_1 \otimes |j\rangle_{2n} \otimes |k\rangle_{2n} \otimes |c\rangle_1 \otimes |A_1\rangle_{K_1} \otimes |B_1\rangle_{K_1} \otimes |A_2\rangle_{K_2} \otimes |B_2\rangle_{K_2}$$
(plus $2n - 1$ clean work ancillas to compute and uncompute a $2n$-controlled NOT via Toffolis), all initialized to $|0\rangle$, and execute:
1. Apply $H$ to $b$, $H^{\otimes 2n}$ to $j$, and $H^{\otimes 2n}$ to $k$.
2. Apply $X$ to $q$, $\mathrm{CNOT}(b \to q)$, and $H$ to $q$. *(Now $q$ is $|-\rangle$ when $b = 0$ and $|+\rangle$ when $b = 1$.)*
3. Apply **one** standard XOR oracle query $|j, k\rangle |q\rangle \mapsto |j, k\rangle |q \oplus O_n(j, k)\rangle$. *(When $b = 0$, this multiplies $|j, k\rangle$ by $(-1)^{O_n(j, k)} = x^{(j)}_k$; when $b = 1$, it acts as the identity.)*
4. Uncompute step 2 on $q$ ($H$, $\mathrm{CNOT}(b \to q)$, $X$), returning $|q\rangle$ to $|0\rangle$ identically.
5. Apply $H^{\otimes 2n}$ to $k$. Now the $(b, j, k)$ state is:
   $$\frac{1}{\sqrt{2}} |0\rangle_b \sum_{j, k' \in \{0, 1\}^{2n}} \hat{u}_{j, k'} |j, k'\rangle \;+\; \frac{1}{\sqrt{2}} |1\rangle_b \sum_{j \in \{0, 1\}^{2n}} 2^{-n} |j, 0^{2n}\rangle,$$
   where $\hat{u}_{j, 0^{2n}} = 2^{-n} u_j$, and by Parseval's identity $\sum_{j, k' \neq 0^{2n}} \left|\frac{1}{\sqrt{2}}\hat{u}_{j, k'}\right|^2 \le \frac{1}{2}$.
6. Compute $c := \mathbf{1}[k = 0^{2n}]$ into $|c\rangle$ using a $2n$-controlled Toffoli network with clean ancillas uncomputed back to $|0\rangle$. *(Notice on $b = 1$, $k = 0^{2n}$ deterministically, so $c = 1$.)*
7. Apply Lemma 2.3's `CSWAP`-Hadamard gadget $W_{K_1}$ on $(A_1, B_1)$ and $W_{K_2}$ on $(A_2, B_2)$:
   - *If $p \in [0, 2)$:* compute control bit $d := (b = 0 \wedge c = 1)$ into a clean ancilla (via $X$, $\mathrm{Toffoli}$, $X$), apply $W_{K_1}$ controlled on $d$, uncompute $d$ back to $|0\rangle$, and apply $W_{K_2}$ controlled on $b$.
   - *If $p > 2$:* compute control bit $d := (b = 0 \wedge c = 0)$ into a clean ancilla, apply $W_{K_1}$ controlled on $d$, uncompute $d$ back to $|0\rangle$, and apply $W_{K_2}$ controlled on $b$.
8. Measure all qubits in the standard basis and **accept iff $(b = 0 \wedge c = 1)$**.

We compute the exact $|\cdot|^p$-masses of the three disjoint basis-state subsets: **Accept** ($b = 0, c = 1$), **Reference** ($b = 1$), and **Garbage** ($b = 0, c = 0$).
- *Case $p \in [0, 2)$:* Set $S_{\mathrm{sig}} := 2^{-p/2} \cdot 2^{(n + K_1)(2 - p)}$.
  - $\mathrm{Mass}_{\mathrm{acc}} = \sum_j 2^{K_1(2 - p)} |2^{-1/2 - n} u_j|^p = 2^{-p/2} \cdot 2^{2n - np + K_1(2 - p)} \Phi_p(O_n) = S_{\mathrm{sig}} \cdot \Phi_p(O_n)$.
  - $\mathrm{Mass}_{\mathrm{ref}} = \sum_j 2^{K_2(2 - p)} |2^{-1/2 - n}|^p = 2^{-p/2} \cdot 2^{(n + K_1 - q_n)(2 - p)} = S_{\mathrm{sig}} \cdot \tau_p(n)$.
  - Since there are $M(B - 1) < 2^{4n}$ garbage states (none split by $W_{K_1}$ or $W_{K_2}$) with $\ell_2^2$-mass $\le \frac{1}{2}$, Hölder's inequality for $p \in (0, 2)$ (and direct counting $\le 2^{4n}$ at $p = 0$) gives
    $$\mathrm{Mass}_{\mathrm{garb}} \;\le\; (2^{4n})^{1 - p/2} (1/2)^{p/2} \;=\; 2^{-p/2} \cdot 2^{2n(2 - p)} \;\implies\; \frac{\mathrm{Mass}_{\mathrm{garb}}}{S_{\mathrm{sig}}} \;\le\; 2^{(n - K_1)(2 - p)} \;\le\; 2^{-2n}.$$
- *Case $p > 2$:* Set $S_{\mathrm{sig}} := 2^{-p/2} \cdot 2^{-n(p - 2)}$.
  - $\mathrm{Mass}_{\mathrm{acc}} = \sum_j |2^{-1/2 - n} u_j|^p = 2^{-p/2} \cdot 2^{2n - np} \Phi_p(O_n) = S_{\mathrm{sig}} \cdot \Phi_p(O_n)$.
  - $\mathrm{Mass}_{\mathrm{ref}} = \sum_j 2^{-K_2(p - 2)} |2^{-1/2 - n}|^p = 2^{-p/2} \cdot 2^{-(n + q_n)(p - 2)} = S_{\mathrm{sig}} \cdot \tau_p(n)$.
  - Before $W_{K_1}$, the garbage states have $\ell_p^p$-mass $\le (\ell_2^2\text{-mass})^{p/2} \le 2^{-p/2}$ (since $p > 2$); $W_{K_1}$ multiplies this by $2^{-K_1(p - 2)}$, so
    $$\mathrm{Mass}_{\mathrm{garb}} \;\le\; 2^{-p/2} \cdot 2^{-K_1(p - 2)} \;\implies\; \frac{\mathrm{Mass}_{\mathrm{garb}}}{S_{\mathrm{sig}}} \;\le\; 2^{(n - K_1)(p - 2)} \;\le\; 2^{-2n}.$$

In both cases, dividing numerator and denominator by $S_{\mathrm{sig}} \tau_p(n)$ and setting $\gamma := \frac{\mathrm{Mass}_{\mathrm{garb}}}{S_{\mathrm{sig}} \tau_p(n)} \in [0, 2^{-2n}/\tau_p(n)] \subseteq [0, \frac{1}{100}]$:
- If $\Phi_p(O_n) \ge 3\tau_p(n)$: $\Pr[\text{accept}] = \frac{\Phi_p(O_n)/\tau_p(n)}{\Phi_p(O_n)/\tau_p(n) + 1 + \gamma} \ge \frac{3}{4 + 1/100} = \frac{300}{401} > \frac{2}{3}$.
- If $\Phi_p(O_n) \le \frac{1}{3}\tau_p(n)$: $\Pr[\text{accept}] \le \frac{1/3}{1/3 + 1} = \frac{1}{4} < \frac{1}{3}$.

Clearly the circuit uses $O_p(n)$ qubits, $O_p(n)$ gates from $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$, and $1$ XOR oracle query, and is $\mathsf{LOGSPACE}$-uniform (depending on $p$ only through the constant integer $c_p$ and the boolean $[p < 2]$). $\square$

### 3.3 Defeating Every $\mathsf{PP}^O$ Machine and Completing Theorem 1 & Corollary 1.1

**Proposition 3.3 (Single-Stage $\mathsf{PP}^O$ Fooling and Diagonalization).**
*For every fixed $p \in [0, \infty) \setminus \{2, 4, 6, \dots\}$, there exists an oracle $O_p$ satisfying the promise of Proposition 3.2 for all $n \ge n_0(p)$ such that $L_p^{O_p} \notin \mathsf{PP}^{O_p}$.*

*Proof.* Enumerate all polynomial-time probabilistic oracle Turing machines $\{(N_i, T_i)\}_{i \ge 1}$ where $N_i^O$ runs in time at most $T_i(n) = n^i + i$ on every input of length $n$ (hence makes at most $T_i(n)$ oracle queries, each of length at most $T_i(n)$) and halts along every computation path after using exactly $T_i(n)$ binary coin flips (without loss of generality, padding shorter paths with dummy coin flips), accepting $w$ iff $\Pr[N_i^O(w) \text{ accepts}] \ge \frac{1}{2}$ (Aaronson's convention, `pp.tex` L86–87; the strict $> \frac{1}{2}$ convention is identical by flipping $+1$ to $-1$ in $Q$ below).

Construct $O_p$ in stages $i = 1, 2, \dots$, maintaining an integer barrier $L_{i-1}$ ($L_0 := 0$) such that $O_p$ is fixed on all strings of length $\le L_{i-1}$ and satisfies the YES/NO promise at every length $n$ with $4n \le L_{i-1}$.

At stage $i$, choose $n_i > \max(n_0(p), L_{i-1})$ sufficiently large so that for $T := T_i(n_i) = n_i^i + i$, $d := \max(1, \lfloor T / 2 \rfloor)$, $M := 2^{2 n_i}$, $B := 2^{2 n_i}$, and the constants $c_p, C_p, \gamma_p$ of Lemma 3.1 (with $R = 20$):
1. $B \ge C_p\, d^{\gamma_p}$;
2. $4\tau_p(n_i) \le c_p\, d^{-\gamma_p}$ (true for large $n_i$ since $\tau_p(n_i) = 2^{-\lfloor\sqrt{n_i}\rfloor |2 - p|}$ decays superpolynomially while $d^{-\gamma_p} = n_i^{-O(1)}$);
3. $\exp\!\left(-\frac{8}{225} M \tau_p(n_i)^2\right) \cdot \left(2^{T + 2} + 1\right) \le \frac{1}{2}$ (true for large $n_i$ since $M \tau_p(n_i)^2 = 2^{2 n_i - 2\lfloor\sqrt{n_i}\rfloor |2 - p|} = 2^{(2 - o(1)) n_i}$ grows exponentially while $T = n_i^i + i$ is polynomial).

Fix $O_p(z) := 0$ for every query string $z$ of length $\ell \in \{L_{i-1} + 1, \dots, \max(T, 4n_i)\} \setminus \{4 n_i\}$. *(Note that for any intermediate length $n' \neq n_i$ with $4n'$ in this range, $O_{n'} \equiv 0$ gives $u_j = 1$ for all $j$, hence $\Phi_p(O_{n'}) = 1 \ge 3\tau_p(n')$ whenever $n' \ge n_0(p)$, automatically satisfying the promise!)*

Let $O_{n_i} \in \{0, 1\}^{M \times B}$ remain free, represented by signs $x = (x^{(1)}, \dots, x^{(M)}) \in (\{-1, +1\}^B)^M$ with $x^{(j)}_k = (-1)^{O_{n_i}(j, k)}$. Define the odd-integer acceptance gap of $N_i^{O_p}(1^{n_i})$ as a function of $x$:
$$Q(x) \;:=\; 2\Big(2 \cdot \#\mathrm{acc}\big(N_i^{O_p}(1^{n_i})\big) - 2^T\Big) + 1 \;\in\; 2\mathbb{Z} + 1.$$
Then $Q(x) \ge +1$ iff $N_i^{O_p}(1^{n_i})$ accepts, $Q(x) \le -1$ iff $N_i^{O_p}(1^{n_i})$ rejects, and $|Q(x)| \le 2^{T + 2}$ for all $x$. Moreover, each of the $2^T$ coin-flip sequences $r \in \{0, 1\}^T$ defines a deterministic decision tree of depth $\le T$ whose queries to lengths $\neq 4n_i$ are already fixed constants; each accepting leaf making $q \le T$ queries to distinct addresses $a_1, \dots, a_q$ with answers $b_1, \dots, b_q \in \{-1, +1\}$ contributes $\prod_{s=1}^q \frac{1 + b_s x_{a_s}}{2}$, a multilinear polynomial of degree $\le T$ in $x$. Summing over all accepting leaves and all $r \in \{0, 1\}^T$ shows that $Q(x)$ is a multilinear polynomial of degree at most $T$ in $x$.

Now invoke Lemma 3.1 ($R = 20$) for $(d, B)$ to obtain $\mu_+, \mu_-$ on $G_B$ with equal moments $r = 0, \dots, d$, $E_+ := \mathbb{E}_{\mu_+}[f_\alpha] \ge c_p d^{-\gamma_p} \ge 4\tau_p(n_i)$, and $E_- := \mathbb{E}_{\mu_-}[f_\alpha] < E_+ / 20$. Set $\lambda := \frac{4\tau_p(n_i)}{E_+} \in (0, 1]$ and form the mixtures
$$\tilde{\mu}_+ \;:=\; \lambda \mu_+ + (1 - \lambda)\delta_0, \qquad \tilde{\mu}_- \;:=\; \lambda \mu_- + (1 - \lambda)\delta_0.$$
Since $f_\alpha(0) = 0$, $\tilde{\mu}_+$ and $\tilde{\mu}_-$ still have **identical** moments $r = 0, \dots, d$, while
$$\mathbb{E}_{\tilde{\mu}_+}[f_\alpha] \;=\; 4\tau_p(n_i), \qquad \mathbb{E}_{\tilde{\mu}_-}[f_\alpha] \;<\; \frac{4\tau_p(n_i)}{20} \;=\; \frac{1}{5}\tau_p(n_i).$$
Define product distributions $\mathcal{D}_+ := \mathcal{B}(\tilde{\mu}_+)^{\otimes M}$ and $\mathcal{D}_- := \mathcal{B}(\tilde{\mu}_-)^{\otimes M}$ on $(\{-1, +1\}^B)^M$ (drawing the $M$ blocks independently from Lemma 2.1).
- *Exact polynomial indistinguishability:* For every multilinear monomial $\prod_{j=1}^M \prod_{k \in I_j} x^{(j)}_k$ of total degree $\sum_{j=1}^M |I_j| \le T$: by independence across blocks, its expectation under $\mathcal{D}_\pm$ factors as $\prod_{j=1}^M \mathbb{E}_{\mathcal{B}(\tilde{\mu}_\pm)}[\prod_{k \in I_j} x^{(j)}_k]$. If any $|I_j|$ is odd, both products are $0$ by Lemma 2.1. Otherwise every $|I_j| = 2 r_j$ is even with $r_j \le \lfloor T/2 \rfloor \le d$, so by Lemma 2.1 each factor equals $\mathbb{E}_{\tilde{\mu}_\pm}[h_{B, r_j}(t)]$, which is identical for $\tilde{\mu}_+$ and $\tilde{\mu}_-$ because $\deg(h_{B, r_j}) \le r_j \le d$. By linearity of expectation,
  $$\mathbb{E}_{\mathcal{D}_+}[Q(x)] \;=\; \mathbb{E}_{\mathcal{D}_-}[Q(x)].$$
- *Hoeffding concentration and contradiction:* Under $\mathcal{D}_\pm$, $\Phi_p(O_{n_i}) = \frac{1}{M}\sum_{j=1}^M f_\alpha(t_j)$ is the average of $M$ i.i.d. random variables in $[0, 1]$. Define the promise events $\mathcal{E}_+ := \{\Phi_p(O_{n_i}) \ge 3\tau_p(n_i)\}$ and $\mathcal{E}_- := \{\Phi_p(O_{n_i}) \le \frac{1}{3}\tau_p(n_i)\}$. By Hoeffding's inequality and condition (3):
  $$\Pr_{\mathcal{D}_+}[\neg \mathcal{E}_+] \;\le\; \exp\big(-2 M \tau_p(n_i)^2\big) \;\le\; \frac{1}{2(2^{T + 2} + 1)},$$
  $$\Pr_{\mathcal{D}_-}[\neg \mathcal{E}_-] \;\le\; \exp\!\left(-2 M \left(\frac{2}{15}\tau_p(n_i)\right)^2\right) \;=\; \exp\!\left(-\frac{8}{225} M \tau_p(n_i)^2\right) \;\le\; \frac{1}{2(2^{T + 2} + 1)}.$$
  If $N_i^{O_p}(1^{n_i})$ agreed with $L_p^{O_p}(1^{n_i})$ on every $x \in \mathcal{E}_+ \cup \mathcal{E}_-$, then $Q(x) \ge +1$ on $\mathcal{E}_+$ and $Q(x) \le -1$ on $\mathcal{E}_-$, yielding
  $$\mathbb{E}_{\mathcal{D}_+}[Q(x)] \;\ge\; 1 - (2^{T + 2} + 1)\Pr_{\mathcal{D}_+}[\neg \mathcal{E}_+] \;\ge\; \frac{1}{2} \;>\; 0 \;>\; -\frac{1}{2} \;\ge\; -1 + (2^{T + 2} + 1)\Pr_{\mathcal{D}_-}[\neg \mathcal{E}_-] \;\ge\; \mathbb{E}_{\mathcal{D}_-}[Q(x)],$$
  contradicting $\mathbb{E}_{\mathcal{D}_+}[Q(x)] = \mathbb{E}_{\mathcal{D}_-}[Q(x)]$.

Therefore there exists $x^* \in \mathcal{E}_+ \cup \mathcal{E}_-$ on which $N_i^{O_p}(1^{n_i})$ disagrees with $L_p^{O_p}(1^{n_i})$. Fix $O_{n_i}$ to $x^*$, set $L_i := \max(T, 4 n_i)$, and proceed to stage $i + 1$. Setting $O_p$ to $0$ on any remaining unspecified lengths yields a complete oracle $O_p$ satisfying the promise at every $n \ge n_0(p)$ while diagonalizing every $\mathsf{PP}^{O_p}$ machine $N_i$. $\square$

Propositions 3.2 and 3.3 complete the proofs of **Theorem 1** (for all $p \in (0, \infty) \setminus 2\mathbb{N}$) and **Proposition 1.2** (for $p = 0$ under $0^0 = 0$).

*Proof of Corollary 1.1.* Enumerate $\mathcal{P} = \{p_1, p_2, \dots\}$ (possibly including $p = 0$ under $0^0 = 0$) and partition $\mathbb{N}_{\ge 1} = \bigsqcup_{a \ge 1} \mathbb{N}_a$ into infinite disjoint sets $\mathbb{N}_a := \{2^{a-1}(2m + 1) : m \ge 0\}$. For each $a \ge 1$, define $L_{p_a}^{O^*} := \{1^n : n \in \mathbb{N}_a,\; n \ge n_0(p_a),\; \Phi_{p_a}(O^*_n) \ge 3\tau_{p_a}(n)\}$ (rejecting inputs $1^n$ with $n \notin \mathbb{N}_a$). Enumerate all pairs $(a_s, N_s)_{s \ge 1}$ with $a_s \ge 1$ and $N_s$ a $\mathsf{PP}$ oracle machine. At stage $s$, run the exact construction of Proposition 3.3 for $p = p_{a_s}$ and $N = N_s$ choosing $n_s \in \mathbb{N}_{a_s}$ strictly above $\max(n_0(p_{a_s}), L_{s-1})$. Because distinct indices $a \neq a'$ use disjoint sets of input lengths $\mathbb{N}_a \cap \mathbb{N}_{a'} = \emptyset$ (and all non-stage lengths $n'$ have $O^*_{n'} \equiv 0 \implies \Phi_{p_a}(O^*_{n'}) = 1 \ge 3\tau_{p_a}(n')$), every language $L_{p_a}^{O^*}$ simultaneously satisfies its promise at all $n \in \mathbb{N}_a$ ($n \ge n_0(p_a)$), lies in $\mathsf{BQP}_{p_a}^{O^*}$ by Proposition 3.2, and differs from every $\mathsf{PP}^{O^*}$ machine. $\square$

---

## 4. Proof of Theorem 2: Sharp Upper Bound $\mathsf{BQP}_p \subseteq \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{C}_2\mathsf{P}$

Fix a polynomial-time computable real constant $p > 0$ (meaning that given $1^m$, a dyadic rational within $2^{-m}$ of $p$ is computable in $\mathrm{poly}(m)$ time). Let $L \in \mathsf{BQP}_p$ be decided by a uniform family $\{C_n\}$ of polynomial-size circuits over a finite universal unitary gate set (or any polynomial-time computable $1$- and $2$-qubit unitary gate set), where $C_n$ acts on $Q = Q(n) = \mathrm{poly}(n)$ qubits with $G = G(n) = \mathrm{poly}(n)$ gates, producing final unit vector $|\psi\rangle = \sum_{z \in \{0, 1\}^Q} \alpha_z |z\rangle$ ($\sum_z |\alpha_z|^2 = 1$), with accepting set $S \subseteq \{0, 1\}^Q$ (e.g., first qubit equal to $1$), $A := \sum_{z \in S} |\alpha_z|^p$, and $Z_p := \sum_{z \in \{0, 1\}^Q} |\alpha_z|^p$, satisfying $A / Z_p \ge \frac{2}{3}$ if $x \in L$ and $A / Z_p \le \frac{1}{3}$ if $x \notin L$.

### 4.1 Complex Gate-Set Reduction to $\{H, X, S, \mathrm{Toffoli}\}$ and $L_2$-to-$L_p$ Stability

Unlike the $p = 2$ case, one cannot replace complex gates by real gates via the standard ancilla encoding $|z\rangle(\mathrm{Re}\,\alpha_z |0\rangle + \mathrm{Im}\,\alpha_z |1\rangle)$, because $|\mathrm{Re}\,\alpha_z|^p + |\mathrm{Im}\,\alpha_z|^p \neq |\alpha_z|^p$ for $p \neq 2$. Instead, we compile directly into the **exact complex universal gate set** $\{H, X, S, \mathrm{Toffoli}\}$, where $S := \mathrm{diag}(1, i)$ has entries in $\mathbb{Z}[i]$.

**Lemma 4.1 (Complex Solovay–Kitaev Compilation and $L_2$-to-$L_p$ Stability).**
*For every fixed real $p > 0$, there is a uniform polynomial-size family $\{\widetilde{C}_n\}$ of circuits over $\{H, X, S, \mathrm{Toffoli}\}$ acting on $Q' := Q + 3$ qubits (producing final state $|\widetilde{\psi}\rangle = \sum_{z \in \{0, 1\}^{Q'}} \widetilde{\alpha}_z |z\rangle$) such that, with $S' := S \times \{0, 1\}^3$, $\widetilde{A} := \sum_{z \in S'} |\widetilde{\alpha}_z|^p$, and $\widetilde{Z}_p := \sum_{z \in \{0, 1\}^{Q'}} |\widetilde{\alpha}_z|^p$:*
1. $\widetilde{Z}_p \ge \frac{1}{2} \cdot 2^{-Q' \max(0,\, p/2 - 1)}$;
2. *if $x \in L$, then $\widetilde{A} / \widetilde{Z}_p > \frac{7}{12}$; if $x \notin L$, then $\widetilde{A} / \widetilde{Z}_p < \frac{5}{12}$.*

*Proof.* First bound $Z_p$ from below using $\|\alpha\|_2 = 1$ ($N := 2^Q$):
- If $0 < p \le 2$, every $|\alpha_z| \le 1$ satisfies $|\alpha_z|^p \ge |\alpha_z|^2$, so $Z_p \ge \|\alpha\|_2^2 = 1$.
- If $p > 2$, Hölder's inequality gives $1 = \sum_{z} |\alpha_z|^2 \le N^{1 - 2/p} (\sum_z |\alpha_z|^p)^{2/p}$, so $Z_p \ge N^{1 - p/2} = 2^{-Q(p/2 - 1)}$.

In both cases, $Z_p \ge 2^{-Q \max(0, p/2 - 1)} \ge 2^{-Q' \max(0, p/2 - 1)}$.

Next, decompose each $2$-qubit gate $U_g \in U(4)$ of $C_n$ (up to an irrelevant global phase $e^{i\phi_g}$) into $O(1)$ CNOTs and $O(1)$ $1$-qubit gates in $SU(2)$, and factor each $V \in SU(2)$ via Euler angles $V = R_z(\theta_1) R_y(\theta_2) R_z(\theta_3)$. Verify the exact matrix identity:
$$S Y S^\dagger \;=\; \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}\begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & -i \end{pmatrix} \;=\; \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} \;=\; -X, \qquad H(-X)H \;=\; -Z,$$
whence $H S R_y(-\theta) S^3 H = \cos(\theta/2) I - i\sin(\theta/2) Z = R_z(\theta)$. By Shi (2002) and Aharonov (`quant-ph/0301040`, 2003) combined with the Solovay–Kitaev theorem (Kitaev 1997; Dawson–Nielsen 2006), using $2$ clean $|0\rangle$ ancillas (plus $1$ ancilla $|1\rangle$ to realize $\mathrm{CNOT}(a \to b) = \mathrm{Toffoli}(1, a \to b)$), every $R_y(\theta)$ — and hence by conjugation every $R_z(\theta)$ and every gate $U_g$ of $C_n$ — is approximated in operator norm to error $\epsilon$ on the subspace $(\mathbb{C}^2)^{\otimes Q} \otimes |001\rangle$ by a polynomial-time computable sequence of $O(\log^c(1/\epsilon))$ gates from $\{H, X, S, \mathrm{Toffoli}\}$. Choosing $\epsilon = \delta / (C_0 G)$ yields a polynomial-size $\{H, X, S, \mathrm{Toffoli}\}$ circuit $\widetilde{C}_n$ on $Q' = Q + 3$ qubits ($N' := 2^{Q'}$) whose final state $|\widetilde{\psi}\rangle$ satisfies $\||\widetilde{\psi}\rangle - |\psi'\rangle\|_2 \le \delta$, where $|\psi'\rangle := |\psi\rangle \otimes |001\rangle$ has the exact same masses $A' = A$ and $Z_p' = Z_p$ on $S' = S \times \{0, 1\}^3$.

Bound $\eta := \sum_{z \in \{0, 1\}^{Q'}} \big| |\widetilde{\alpha}_z|^p - |\alpha'_z|^p \big|$ in terms of $\delta$:
- *If $0 < p \le 1$:* Since $|a^p - b^p| \le |a - b|^p$ for all $a, b \ge 0$, Hölder's inequality gives
  $$\eta \;\le\; \sum_z |\widetilde{\alpha}_z - \alpha'_z|^p \;\le\; (N')^{1 - p/2} \left(\sum_z |\widetilde{\alpha}_z - \alpha'_z|^2\right)^{p/2} \;\le\; 2^{Q'(1 - p/2)} \delta^p.$$
- *If $p > 1$:* Since $|\alpha'_z|, |\widetilde{\alpha}_z| \in [0, 1]$, the Mean Value Theorem on $t \mapsto t^p$ gives $|a^p - b^p| \le p |a - b|$, so Cauchy–Schwarz gives
  $$\eta \;\le\; p \sum_z |\widetilde{\alpha}_z - \alpha'_z| \;\le\; p \sqrt{N'}\, \delta \;=\; p \cdot 2^{Q'/2} \delta.$$

Choosing $\delta := 2^{-Q'(1/p - 1/2) - \lceil 5/p \rceil}$ (for $0 < p \le 1$) or $\delta := \frac{1}{32 p} 2^{-Q'/2 - Q'\max(0, p/2 - 1)}$ (for $p > 1$) requires only $\log(1/\delta) = \mathrm{poly}(n)$ precision (hence $\mathrm{poly}(n)$ circuit size) and enforces $\eta \le \frac{1}{32} Z_p$. Therefore $\widetilde{Z}_p \ge Z_p - \eta \ge \frac{31}{32} Z_p > \frac{1}{2} \cdot 2^{-Q'\max(0, p/2 - 1)}$, and
$$\left|\frac{\widetilde{A}}{\widetilde{Z}_p} - \frac{A}{Z_p}\right| \;=\; \frac{|\widetilde{A} Z_p - A \widetilde{Z}_p|}{\widetilde{Z}_p Z_p} \;\le\; \frac{|\widetilde{A} - A| Z_p + A |Z_p - \widetilde{Z}_p|}{\widetilde{Z}_p Z_p} \;\le\; \frac{2\eta}{\widetilde{Z}_p} \;\le\; \frac{2 \cdot \frac{1}{32} Z_p}{\frac{31}{32} Z_p} \;=\; \frac{2}{31} \;<\; \frac{1}{15}.$$
Thus $A/Z_p \ge \frac{2}{3} \implies \widetilde{A}/\widetilde{Z}_p > \frac{2}{3} - \frac{1}{15} = \frac{3}{5} > \frac{7}{12}$, and $A/Z_p \le \frac{1}{3} \implies \widetilde{A}/\widetilde{Z}_p < \frac{1}{3} + \frac{1}{15} = \frac{2}{5} < \frac{5}{12}$. $\square$

### 4.2 Single-Query-Per-Path $\mathsf{PP}^{\mathsf{PP}}$ Simulation

**Proposition 4.2 (Exact Simulation in $\mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{C}_2\mathsf{P}$).**
*For every polynomial-time computable real $p > 0$, $L \in \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{C}_2\mathsf{P}$. (And if $C_n$ makes queries to an oracle $O$, then $L \in (\mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]})^O = (\mathsf{C}_2\mathsf{P})^O$.)*

*Proof.* Take the compiled $\{H, X, S, \mathrm{Toffoli}\}$ circuit $\widetilde{C}_n$ on $Q' = Q + 3$ qubits from Lemma 4.1. Set the integer parameters (both polynomial in $n$):
$$K \;:=\; Q' + Q' \max\!\big(0, \lceil p/2 - 1 \rceil\big) + 6, \qquad T_0 \;:=\; 2 + K + \left\lceil \frac{2K}{p} \right\rceil + \lceil p \rceil.$$
By appending $\max(0, \lceil (T_0 - T_{\mathrm{orig}})/2 \rceil)$ identity pairs $H; H = I$ to the first qubit of $\widetilde{C}_n$ (leaving $|\widetilde{\psi}\rangle$ completely unchanged), we may assume $\widetilde{C}_n$ contains $T \ge T_0$ Hadamard gates ($T = \mathrm{poly}(n)$).

Each Feynman computation path $\gamma$ of $\widetilde{C}_n$ from $|0^{Q'}\rangle$ to a basis state $|z\rangle$ branches only at the $T$ Hadamard gates, picking up an exact phase $w(\gamma) \in \{+1, -1, +i, -i\}$ (from Hadamard signs and $S$ gates) times the common factor $2^{-T/2}$. Hence
$$\widetilde{\alpha}_z \;=\; 2^{-T/2}\big(G_{\mathrm{re}}(z) + i\, G_{\mathrm{im}}(z)\big), \qquad G_{\mathrm{re}}(z) := \sum_{\gamma \to z} \mathrm{Re}\, w(\gamma),\quad G_{\mathrm{im}}(z) := \sum_{\gamma \to z} \mathrm{Im}\, w(\gamma),$$
where $G_{\mathrm{re}}, G_{\mathrm{im}} \in \mathsf{GapP}$. Therefore the rescaled squared modulus
$$F_x(z) \;:=\; 2^T |\widetilde{\alpha}_z|^2 \;=\; G_{\mathrm{re}}(z)^2 + G_{\mathrm{im}}(z)^2 \;=\; \sum_{\gamma_1 \to z} \sum_{\gamma_2 \to z} \Big(\mathrm{Re}\, w(\gamma_1)\,\mathrm{Re}\, w(\gamma_2) + \mathrm{Im}\, w(\gamma_1)\,\mathrm{Im}\, w(\gamma_2)\Big)$$
is a nonnegative integer-valued function in $\mathsf{GapP}$ (each pair of paths $(\gamma_1, \gamma_2)$ contributes $+1$, $-1$, or $0$ in polynomial time). Consequently, the threshold language
$$L_{\mathrm{thresh}} \;:=\; \big\{\langle x, z, \theta \rangle \;\big|\; z \in \{0, 1\}^{Q'},\; \theta \in \mathbb{Z}_{\ge 0},\; F_x(z) > \theta\big\}$$
belongs to $\mathsf{PP}$ (testing whether the $\mathsf{GapP}$ function $F_x(z) - \theta$ is strictly positive).

For every $r \in \{0, 1, \dots, 2^K - 1\}$, compute in deterministic $\mathrm{poly}(n)$ time an integer $\widehat{\theta}_r \in \mathbb{Z}_{\ge 0}$ satisfying
$$\left|\widehat{\theta}_r - (r \cdot 2^{-K})^{2/p} \cdot 2^T\right| \;\le\; 2.$$
*(Set $\widehat{\theta}_0 := 0$; for $1 \le r < 2^K$, since $p > 0$ is poly-time computable and $|\ln(r \cdot 2^{-K})| \le K \ln 2$, evaluating $\exp\!\big(\frac{2}{p}\ln(r \cdot 2^{-K}) + T \ln 2\big)$ to additive error $\le \frac{1}{2}$ requires $O(T + K + |\log p|) = \mathrm{poly}(n)$ bits of precision, and rounding down to $\max(0, \lfloor \cdot \rfloor)$ gives error $\le 2$.)*

Define the $\mathsf{PP}^{L_{\mathrm{thresh}}}$ machine $M(x)$ making **one** query per computation path:
1. Uniformly sample $z \in \{0, 1\}^{Q'}$, $r \in \{0, 1, \dots, 2^K - 1\}$, and $b \in \{0, 1\}$ ($Q' + K + 1$ coin flips).
2. Deterministically compute $\widehat{\theta}_r$, and submit the single query $a := \mathbf{1}[\langle x, z, \widehat{\theta}_r \rangle \in L_{\mathrm{thresh}}] = \mathbf{1}[F_x(z) > \widehat{\theta}_r]$.
3. If $z \in S'$, accept iff $(b = 0) \vee (b = 1 \wedge a = 1)$; if $z \notin S'$, accept iff $(b = 0 \wedge a = 0)$.

Let $\mathrm{hit}(z) := \big|\{r \in \{0, \dots, 2^K - 1\} : F_x(z) > \widehat{\theta}_r\}\big|$. Conditioning on $(z, r)$, $M$ accepts with probability $\frac{1}{2} + \frac{a}{2}$ when $z \in S'$ and $\frac{1}{2} - \frac{a}{2}$ when $z \notin S'$, so
$$\Pr[M(x) \text{ accepts}] \;=\; \frac{1}{2} \;+\; \frac{1}{2 N'} \left(\sum_{z \in S'} \frac{\mathrm{hit}(z)}{2^K} \;-\; \sum_{z \notin S'} \frac{\mathrm{hit}(z)}{2^K}\right).$$
Set $\epsilon_T := 2^{1 - T} = 2 / 2^T \le \frac{1}{2}$. For every $u \in [0, 1]$, both $u_+ := u + \epsilon_T \in [0, 2]$ and $u_- := \max(0, u - \epsilon_T) \in [0, 1]$ satisfy $|u_\pm - u| \le \epsilon_T$, so:
- if $0 < p \le 2$, $|u_\pm^{p/2} - u^{p/2}| \le \epsilon_T^{p/2} = 2^{-(T - 1) p/2} \le 2^{-K}$ (since $T \ge 1 + \lceil 2K/p \rceil$);
- if $p > 2$, by the Mean Value Theorem on $[0, 2]$, $|u_\pm^{p/2} - u^{p/2}| \le \frac{p}{2} \cdot 2^{p/2 - 1} \epsilon_T = p \cdot 2^{p/2 - 1 - T} < 2^{p - T} \le 2^{-K}$ (using $p < 2(\lfloor p/2 \rfloor + 1) \le 2^{\lfloor p/2 \rfloor + 1} \le 2^{p/2 + 1}$ and $T \ge K + \lceil p \rceil + 2$).

Hence, with $u = |\widetilde{\alpha}_z|^2 \in [0, 1]$:
- *Upper bound on $\mathrm{hit}(z)$:* $F_x(z) > \widehat{\theta}_r \implies 2^T(u + \epsilon_T) = F_x(z) + 2 > (r \cdot 2^{-K})^{2/p} 2^T \implies r < 2^K (u + \epsilon_T)^{p/2} \le 2^K |\widetilde{\alpha}_z|^p + 1$, so $\mathrm{hit}(z) \le \lceil 2^K |\widetilde{\alpha}_z|^p + 1 \rceil \le 2^K |\widetilde{\alpha}_z|^p + 2$.
- *Lower bound on $\mathrm{hit}(z)$:* Every integer $0 \le r < 2^K \max(0, u - \epsilon_T)^{p/2}$ (note this bound is $\le 2^K$) satisfies $(r \cdot 2^{-K})^{2/p} 2^T < 2^T(u - \epsilon_T) = F_x(z) - 2 \implies \widehat{\theta}_r < F_x(z)$, so $\mathrm{hit}(z) \ge \lceil 2^K \max(0, u - \epsilon_T)^{p/2} \rceil \ge 2^K |\widetilde{\alpha}_z|^p - 1$.

Thus $\left|\frac{\mathrm{hit}(z)}{2^K} - |\widetilde{\alpha}_z|^p\right| \le 2 \cdot 2^{-K}$ for every $z \in \{0, 1\}^{Q'}$. Summing over all $N' = 2^{Q'}$ states and using Lemma 4.1(1) with $K = Q' + Q'\max(0, \lceil p/2 - 1 \rceil) + 6$:
$$\left|\left(\sum_{z \in S'} \frac{\mathrm{hit}(z)}{2^K} - \sum_{z \notin S'} \frac{\mathrm{hit}(z)}{2^K}\right) - \big(2\widetilde{A} - \widetilde{Z}_p\big)\right| \;\le\; 2 N' \cdot 2^{-K} \;\le\; 2^{-5} \cdot 2^{-Q'\max(0, p/2 - 1)} \;\le\; \frac{1}{16} \widetilde{Z}_p.$$
By Lemma 4.1(2):
- if $x \in L$, then $2\widetilde{A} - \widetilde{Z}_p > \frac{1}{6}\widetilde{Z}_p > \frac{1}{16}\widetilde{Z}_p$, so $\Pr[M(x) \text{ accepts}] > \frac{1}{2}$;
- if $x \notin L$, then $2\widetilde{A} - \widetilde{Z}_p < -\frac{1}{6}\widetilde{Z}_p < -\frac{1}{16}\widetilde{Z}_p$, so $\Pr[M(x) \text{ accepts}] < \frac{1}{2}$.

Hence $L \in \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{C}_2\mathsf{P}$ (and every step relativizes verbatim to any oracle $O$, where $F_x^O \in \mathsf{GapP}^O$ and $L_{\mathrm{thresh}}^O \in \mathsf{PP}^O$).

Finally, for $p = 0$ under $0^0 = 0$ on exact $\{H, X, S, \mathrm{Toffoli}\}$ circuits: no Solovay–Kitaev compilation or $r$-sampling is needed; $M(x)$ simply samples $z \in \{0, 1\}^Q$ and $b \in \{0, 1\}$ and makes a single query $a := \mathbf{1}[F_x(z) > 0] = \mathbf{1}[G_{\mathrm{re}}(z) \neq 0 \vee G_{\mathrm{im}}(z) \neq 0] \in \mathsf{coC}_=\mathsf{P}$ (equivalently negated $\mathsf{C}_=\mathsf{P}$), yielding exact acceptance probability $\frac{1}{2} + \frac{1}{2N}(2A - Z_0) > \frac{1}{2}$ iff $A > Z_0 / 2$, so $\mathsf{BQP}_0 \subseteq \mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]} \subseteq \mathsf{C}_2\mathsf{P}$. $\square$

Lemma 4.1 and Proposition 4.2 complete the proof of **Theorem 2**. $\square$

---

## 5. Verification Summary

Every algebraic identity, moment-matching parameter bound, concrete exact-rational moment-matched witness, unitary $1$-query circuit, complex gate-set identity, and $\mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]}$ simulation in Theorems 1 and 2 is independently verified using **purely exact integer and `fractions.Fraction` arithmetic (zero floating-point operations)** in `verify.py`:
1. **Suite 1 (Lemma 2.1 — Exact Block-Sum Monomial & Product Expectation Identity):** Exhaustively enumerates all $2^B$ strings in $\{-1, +1\}^B$ for $B \in \{4, 6, 8, 10\}$ and verifies that odd-degree monomials average to `0`, every even-degree $\ell = 2r$ monomial average equals the exact Newton-identity degree-$r$ polynomial $h_{B, r}(S^2/B^2)$ across all valid sums $S$, and multi-block degree-$4$ multilinear polynomials have identical exact expectations under moment-matched $\mathcal{D}_+$ and $\mathcal{D}_-$.
2. **Suite 2 (Lemmas 2.2 & 3.1 — Forward Differences, Markov–Taylor Parameter Bounds, and Explicit Exact-Rational Moment-Matched Distributions):** Verifies $\Delta_h^r (t^k)$ algebraically for $k \le 8, r \le 5$; checks all parameter inequalities of Lemma 3.1 (`t_0`, `eps`, `B`, `R = 20`) via exact integer/rational powers across $p \in \{1/2, 1, 3/2, 3, 5, 7/2\}$ and $d \in \{1, 2, 5, 10\}$; and constructs explicit exact-rational (`Fraction`) moment-matched distributions $(\mu_+, \mu_-)$ on $G_B$ for $p \in \{0, 1, 3, 5\}$ and $d \in \{1, 2, 3\}$ achieving exact equality of moments $r = 0, \dots, d$ with $f_\alpha$-ratio $> 8$ (and $> 250$ for $p = 0$).
3. **Suite 3 (Lemma 2.3 & Proposition 3.2 — Exact $1$-Query `{H, X, CNOT, Toffoli}` Unitary Circuit Simulation):** Performs exact algebraic statevector simulation of the full $8$-step circuit (verifying exact unitarity $\|\psi\|_2^2 = 1$, exact `CSWAP`-Hadamard scaling $2^{K(2-p)}$, exact $\mathrm{Mass}_{\mathrm{acc}} = S_{\mathrm{sig}}\Phi_p(O_n)$, exact $\mathrm{Mass}_{\mathrm{ref}} = S_{\mathrm{sig}}\tau_p(n)$, exact garbage bound, and strict $> 2/3$ vs. $< 1/3$ acceptance probabilities via exact integer powers) for $p = 0$, $p = 1 \in (0, 2)$, and $p = 3 \in (2, \infty)$.
4. **Suite 4 (Lemma 4.1 & Proposition 4.2 — Complex `{H, X, S, Toffoli}` Identities, $L_2$-to-$L_p$ Stability, and $\mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]}$ Estimator):** Verifies $S Y S^\dagger = -X$ and $H S R_y(-\theta) S^3 H = R_z(\theta)$ over exact Gaussian rationals; verifies exact $L_2$-to-$L_p$ stability bounds; simulates a genuine complex $\{H, X, S, \mathrm{Toffoli}\}$ circuit on $Q = 3$ qubits verifying $F(z) = G_{\mathrm{re}}(z)^2 + G_{\mathrm{im}}(z)^2$ matches the exact Feynman path-pair sum; and verifies the exact per-state bound $|\mathrm{hit}(z)/2^K - |\widetilde{\alpha}_z|^p| \le 2/2^K$ (and global bias check at $p = 4$) across $p \in \{1, 3, 4\}$ under worst-case $\pm 2$ integer threshold perturbations, plus the exact $p = 0$ $\mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]}$ acceptance probability.
5. **Suite 5 (Zero-Float AST Audit):** Parses `verify.py` via Python `ast` and asserts zero float constants, zero `float()` calls, zero true-division `/` operators, and zero `math`/`numpy`/`scipy` imports.
