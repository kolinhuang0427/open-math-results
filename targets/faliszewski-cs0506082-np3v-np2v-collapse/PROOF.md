# Proof: $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ and $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$

## Overview of Results

Let $\Sigma = \{0, 1\}$. Following Definitions 1.2, 1.3, 2.7 and §2.2 of Faliszewski–Hemaspaandra (`arXiv:cs/0506082v1`), a multivalued function $f : \Sigma^* \to 2^{\Sigma^*}$ belongs to $\mathrm{NP}k\mathrm{V}$ if $f \in \mathrm{NPMV}$ and $\|f(x)\| \le k$ for every $x \in \Sigma^*$. A function $g$ *refines* $f$ if $g(x) \subseteq f(x)$ and $(f(x) \neq \emptyset \implies g(x) \neq \emptyset)$ for all $x$; $\mathcal{F} \subseteq_c \mathcal{G}$ means every $f \in \mathcal{F}$ has a refinement $g \in \mathcal{G}$.

We establish two relativizing theorems:

1. **Theorem 1 (Settles Question 3's $\mathrm{ZPP}^{\mathrm{NP}}$ Conjecture for All $k \ge 2$):** For every integer $k \ge 2$ (and relative to every oracle $O$),
   $$\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}.$$
   Setting $k = 3$ resolves the open question *"whether $\mathrm{NP3V} \subseteq_c \mathrm{NP2V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$"* (`arXiv:cs/0506082v1`, §2.2, p. 8) in the affirmative.
2. **Theorem 2 (Settles the $\mathrm{ZPP}^{\mathrm{NP}}$ Follow-Up to Theorem 2.12):** For every constant $\alpha < 1$ (and relative to every oracle $O$),
   $$\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V} \implies \mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}.$$

---

## 1. The $(K-1)$-out-of-$K$ Witness Function and Sound $\mathrm{coNP}$ Certificate

Fix a standard polynomial-time verifier $V_{\mathrm{SAT}}(x, w)$ for $\mathrm{SAT}$ (where valid witnesses $w$ for $x \in \mathrm{SAT}^{=m}$ have length $p_0(m)$), and fix a polynomial $K = K(m) \ge 2$:
- In **Theorem 1**, $K(m) = k$ is constant.
- In **Theorem 2**, pick a rational $p/q \in (\alpha, 1)$ (with integers $0 < p < q$), choose an integer $c > \frac{p}{q - p}$ (e.g., $c = \lfloor (p + q)/(q - p) \rfloor + 1$), and set $K(m) = m^c$.

Choose a deterministic fixed-length pairing scheme $\langle x_1, \dots, x_K \rangle$ that maps any $K$-tuple of $m$-bit strings to a string of exact length $N(m) = K \cdot (2m + 2)$ (e.g., mapping `0 -> 00`, `1 -> 01`, and using `10` as a fixed separator after each component). For any $c > p/(q - p)$, we have $(m^c (2m + 2))^p < (m^c)^q$ for all sufficiently large $m \ge m_0$, hence
$$N(m)^\alpha < K(m) \quad \forall m \ge m_0.$$

**Definition of $M_K$.** Let $M_K$ be the nondeterministic polynomial-time Turing machine that on input $z \in \Sigma^*$:
1. Parses $z$; if $z$ is not of the form $\langle x_1, \dots, x_{K(m)} \rangle$ with $|x_1| = \dots = |x_{K(m)}| = m$ (and $m \ge m_0$ in Theorem 2), rejects on all paths (outputting $\emptyset$).
2. Otherwise, nondeterministically guesses an index $i \in \{1, \dots, K(m)\}$ and candidate witnesses $(w_j)_{j \neq i} \in (\{0,1\}^{p_0(m)})^{K(m)-1}$.
3. Checks whether $V_{\mathrm{SAT}}(x_j, w_j) = 1$ for all $j \in \{1, \dots, K(m)\} \setminus \{i\}$. If so, accepts and outputs the canonical tag `"i"` (e.g., binary representation of $i$); otherwise rejects.

**Lemma 1.1 (Multiplicity and Refinement).**
- In Theorem 1, $M_k \in \mathrm{NP}k\mathrm{V}$, so $\mathrm{NP}k\mathrm{V} \subseteq_c \mathrm{NP}(k-1)\mathrm{V}$ yields an $\mathrm{NP}(k-1)\mathrm{V}$ machine $N_g$ computing a refinement $g$ of $M_k$ with $\|g(z)\| \le k - 1 = K(m) - 1$ everywhere.
- In Theorem 2, $M_K \in \mathrm{NPMV}$ (since $K(m) = m^c = \mathrm{poly}(m)$ and $N(m) = \Theta(m^{c+1})$, step 2 guesses $(K(m)-1) p_0(m) = \mathrm{poly}(N(m))$ bits), so $\mathrm{NPMV} \subseteq_c \mathrm{NP}(n^\alpha)\mathrm{V}$ yields an $\mathrm{NP}(n^\alpha)\mathrm{V}$ machine $N_g$ computing a refinement $g$ of $M_K$ satisfying $\|g(z)\| \le \lfloor N(m)^\alpha \rfloor \le K(m) - 1$ on every valid $K(m)$-tuple of length-$m$ strings ($m \ge m_0$).

*Proof.* Every accepting path of $M_K(z)$ outputs a tag in $\{1, \dots, K(m)\}$, so $\|M_K(z)\| \le K(m)$ in Theorem 1 and $M_K \in \mathrm{NPMV}$ in Theorem 2. The bound $\|g(z)\| \le K(m) - 1$ follows directly from the refinement hypothesis and $N(m)^\alpha < K(m)$ for $m \ge m_0$. $\square$

**Definition of $P$-Valid Advice and $\mathrm{Check}_{\mathrm{coNP}}$.**
Fix $m \ge m_0$ and write $K = K(m)$. A string $a$ is *$P$-valid advice* for length $m$ if it encodes:
- a list of $t$ certified $(K-1)$-tuples of distinct strings in $\mathrm{SAT}^{=m}$,
  $$R_r = \big((y_{r,1}, w_{r,1}), \dots, (y_{r,K-1}, w_{r,K-1})\big), \quad 1 \le r \le t,$$
  with $y_{r,1} < \dots < y_{r,K-1}$ in lexicographic order and $V_{\mathrm{SAT}}(y_{r,j}, w_{r,j}) = 1$ for all $r, j$; and
- a certified tail list $S_{\mathrm{tail}} = \{(u_\ell, v_\ell)\}_{\ell=1}^s$ with $s \le 2K^2$, $u_\ell \in \Sigma^m$, and $V_{\mathrm{SAT}}(u_\ell, v_\ell) = 1$ for all $\ell$.

Checking $P$-validity for length $m$ takes deterministic polynomial time in $|a|$. For any string $a$ and any $x \in \Sigma^*$, define $\mathrm{Check}_{\mathrm{coNP}}(x, a) = 0$ whenever $a$ is not $P$-valid for $|x|$ (i.e., $a$ fails $P$-validity or $|x| \neq m$). Otherwise ($a$ is $P$-valid for $m = |x|$), define $\mathrm{Check}_{\mathrm{coNP}}(x, a) = 1$ if and only if:
1. $x$ equals one of the explicit strings $\{y_{r,j}\} \cup \{u_\ell\}$ in $a$; **or**
2. Condition (1) does not hold, and there exists $r \in \{1, \dots, t\}$ such that, letting $(z_1 < \dots < z_K)$ be the sorted tuple of $\{x, y_{r,1}, \dots, y_{r,K-1}\}$ (which has exact cardinality $K$ since $x \notin \{y_{r,j}\}$) and $i_r \in \{1, \dots, K\}$ the unique position with $z_{i_r} = x$, we have
   $$\text{"}i_r\text{"} \notin g\big(\langle z_1, \dots, z_K \rangle\big).$$

**Lemma 1.2 ($\mathrm{coNP}$ Complexity and Unconditional Soundness).**
1. For fixed $a$ with $t = \mathrm{poly}(m)$ (and uniformly in $\langle x, a \rangle$), deciding $\mathrm{Check}_{\mathrm{coNP}}(x, a) = 1$ belongs to $\mathrm{coNP}$, and on $P$-valid $a$ for $m = |x|$ its negation $\neg \mathrm{Check}_{\mathrm{coNP}}(x, a)$ belongs to $\mathrm{NP}$.
2. *(Unconditional Soundness.)* For **every** $P$-valid advice $a$ (even incomplete $a$) and every $x \in \Sigma^m$,
   $$\mathrm{Check}_{\mathrm{coNP}}(x, a) = 1 \implies x \in \mathrm{SAT}^{=m}.$$

*Proof.*
(1) Checking $P$-validity for $|x|$ and membership in $\{y_{r,j}\} \cup \{u_\ell\}$ takes deterministic polynomial time (rejecting immediately in Condition (1)'s case for $\neg \mathrm{Check}_{\mathrm{coNP}}$, or if $a$ is invalid for $\mathrm{Check}_{\mathrm{coNP}}$). When $x \notin \{y_{r,j}\} \cup \{u_\ell\}$ and $a$ is $P$-valid for $|x|$, Condition (2) is a disjunction over $t = \mathrm{poly}(m)$ indices $r$ of the $\mathrm{coNP}$ predicate $\forall p\; [N_g(\langle z_1, \dots, z_K \rangle, p) \neq \text{"}i_r\text{"}]$. Pulling the bounded $\exists r \in \{1,\dots,t\}$ inside $\mathrm{coNP}$ (a finite $\mathrm{OR}$ of $\mathrm{poly}(m)$ $\mathrm{coNP}$ predicates is in $\mathrm{coNP}$: $\exists r \forall p$ is simulated by guessing paths $(p_1, \dots, p_t)$ in $\forall (p_1, \dots, p_t) \exists r$) keeps $\mathrm{Check}_{\mathrm{coNP}}$ in $\mathrm{coNP}$. Dually, on $P$-valid $a$, $\neg \mathrm{Check}_{\mathrm{coNP}}(x, a)$ checks $x \notin \{y_{r,j}\} \cup \{u_\ell\}$ and guesses $t$ accepting paths $(p_1, \dots, p_t)$ witnessing $\text{"}i_r\text{"} \in g(\langle z_1, \dots, z_K \rangle)$ for every $r = 1, \dots, t$.

(2) Suppose $x \in \Sigma^m \setminus \mathrm{SAT}^{=m}$ and $a$ is $P$-valid. Then $x$ cannot appear in $\{y_{r,j}\} \cup \{u_\ell\}$. Fix any $r \in \{1, \dots, t\}$ and let $(z_1 < \dots < z_K)$ be $\{x, y_{r,1}, \dots, y_{r,K-1}\}$ with $z_{i_r} = x$. Because $x \notin \mathrm{SAT}^{=m}$ and every $y_{r,j} \in \mathrm{SAT}^{=m}$ ($j \neq i_r$ in $\vec{z}$), the unique $i \in \{1, \dots, K\}$ for which all other $K - 1$ components lie in $\mathrm{SAT}^{=m}$ is $i = i_r$. Hence $M_K(\langle z_1, \dots, z_K \rangle) = \{\text{"}i_r\text{"}\}$. Since $g$ refines $M_K$, $g(\langle z_1, \dots, z_K \rangle) = \{\text{"}i_r\text{"}\}$, so $\text{"}i_r\text{"} \in g(\langle z_1, \dots, z_K \rangle)$ for all $r$. Thus $\mathrm{Check}_{\mathrm{coNP}}(x, a) = 0$. $\square$

---

## 2. Hypergraph Covering Lemma and $\mathrm{ZPP}^{\mathrm{NP}}$ Construction of Complete Advice

Given any $P$-valid advice $a$ for length $m$, define the uncovered set
$$U_a := \{x \in \mathrm{SAT}^{=m} : \neg \mathrm{Check}_{\mathrm{coNP}}(x, a)\}.$$
By Lemma 1.2(1) and closure of $\mathrm{NP}$ under conjunction, $U_a \in \mathrm{NP}$ (uniformly in $a$). For any $(K-1)$-element subset $T = \{y_1 < \dots < y_{K-1}\} \subseteq U_a$, define its covered set
$$\mathrm{Cov}(T) := \big\{x \in U_a \setminus T : \text{"}i_x\text{"} \notin g(\langle z_1, \dots, z_K \rangle)\big\},$$
where $(z_1 < \dots < z_K)$ sorts $T \cup \{x\}$ and $z_{i_x} = x$.

**Lemma 2.1 (Covering Expectation and Markov Fraction).** Suppose $|U_a| \ge 2K^2$. Then:
1. Averaged uniformly over all $\binom{|U_a|}{K-1}$ subsets $T \subseteq U_a$ of size $K - 1$,
   $$\mathbb{E}_T\big[|\mathrm{Cov}(T)|\big] \ge \frac{|U_a| - K + 1}{K} \ge \frac{|U_a|}{2K}.$$
2. At least a $\frac{1}{4K}$ fraction of all $(K-1)$-subsets $T \subseteq U_a$ satisfy $|\mathrm{Cov}(T)| \ge \frac{|U_a|}{4K}$.

*Proof.* For every $K$-element subset $S = \{z_1 < \dots < z_K\} \subseteq U_a \subseteq \mathrm{SAT}^{=m}$, we have $M_K(\langle z_1, \dots, z_K \rangle) = \{\text{"}1\text{"}, \dots, \text{"}K\text{"}\}$. By Lemma 1.1, $\|g(\langle z_1, \dots, z_K \rangle)\| \le K - 1$, so there exists at least one $i \in \{1, \dots, K\}$ with $\text{"}i\text{"} \notin g(\langle z_1, \dots, z_K \rangle)$, meaning $z_i \in \mathrm{Cov}(S \setminus \{z_i\})$. Summing the indicator $[z \in \mathrm{Cov}(T)]$ over all $(T, z)$ with $T \cup \{z\} = S$ therefore yields at least $1$ per $K$-subset $S \subseteq U_a$:
$$\sum_{|T| = K - 1} |\mathrm{Cov}(T)| \ge \binom{|U_a|}{K} = \frac{|U_a| - K + 1}{K} \binom{|U_a|}{K-1}.$$
Dividing by $\binom{|U_a|}{K-1}$ and using $|U_a| \ge 2K^2 \ge 2K$ gives $\mathbb{E}[|\mathrm{Cov}(T)|] \ge \frac{|U_a|}{2K}$. Because $|\mathrm{Cov}(T)| \le |U_a|$ always, Markov's inequality on $|U_a| - |\mathrm{Cov}(T)|$ gives
$$\Pr_T\left[|\mathrm{Cov}(T)| \ge \frac{|U_a|}{4K}\right] \ge \frac{\frac{|U_a|}{2K} - \frac{|U_a|}{4K}}{|U_a| - \frac{|U_a|}{4K}} \ge \frac{1}{4K}. \quad \square$$

**Lemma 2.2 (Near-Uniform $\mathrm{ZPP}^{\mathrm{NP}}$ Sampling of $U_a$, after Bellare–Goldreich–Petrank).** Given $P$-valid advice $a$ with $t = \mathrm{poly}(m)$ and $|U_a| \ge 2K^2$, a $\mathrm{ZPP}^{\mathrm{NP}}$ algorithm runs in expected $\mathrm{poly}(m)$ time and outputs a tuple of $K - 1$ distinct certified elements $((y_1, w_1), \dots, (y_{K-1}, w_{K-1})) \in (U_a \times \{0,1\}^{p_0(m)})^{K-1}$ whose distribution assigns probability at least $\frac{1}{4} \binom{|U_a|}{K-1}^{-1}$ to every $(K-1)$-subset $T \subseteq U_a$. Specifically, each outer sampling round has probability at least $\frac{1}{16K}$ of shrinking $|U_a|$ by a factor at most $(1 - \frac{1}{4K})$.

*Proof.* Since $8 \le 2K^2 \le |U_a| \le 2^m$, we automatically have $m \ge 3$ and $K \le \sqrt{|U_a|/2} < 2^{m/2}$. Identify $\Sigma^m$ with $\mathbb{F}_2^m$. For each $d \in \{0, 1, \dots, m\}$, sampling uniformly random $(A, b) \in \mathbb{F}_2^{d \times m} \times \mathbb{F}_2^d$ defines a binary affine hash $h(x) = Ax + b \in \mathbb{F}_2^d$; for any $x \neq x' \in \mathbb{F}_2^m$, $x - x'$ has a nonzero coordinate $j$, so varying column $A_{\cdot,j}$ and $b$ uniformly shows $(h(x), h(x'))$ is uniform over $\mathbb{F}_2^d \times \mathbb{F}_2^d$ (exact pairwise independence, requiring no field polynomial construction). Each outer sampling trial proceeds as follows:

1. **Density threshold $\hat{d}$ (estimated once per outer trial):** For each $d \in \{0, 1, \dots, m\}$, pick $r = 32 m$ independent uniformly random pairs $(A^{(s)}, b^{(s)}) \in \mathbb{F}_2^{d \times m} \times \mathbb{F}_2^d$, let $W_{d,s} = \{x \in U_a : A^{(s)} x + b^{(s)} = 0^d\}$, and query the $\mathrm{NP}$ oracle whether $W_{d,s} \neq \emptyset$ ($32m(m+1) = \Theta(m^2)$ `NP` queries, since $U_a \in \mathrm{NP}$). Let $X_d = \sum_{s=1}^r \mathbf{1}[W_{d,s} \neq \emptyset]$ and let $\hat{d}$ be the largest $d$ with $X_d \ge r/2$ (or $0$ if none).
   - Define the unique integer $d^* := \lfloor \log_2(|U_a| / 2) \rfloor$. Because $8 \le |U_a| \le 2^m$, we have $2 \le d^* \le m - 1$ and $\mu_{d^*} := |U_a| / 2^{d^*} \in [2, 4)$. Pairwise independence gives $\mathbb{E}[|W_{d^*,s}|] = \mu_{d^*}$ and $\mathbb{E}[|W_{d^*,s}|^2] = \mu_{d^*} + \frac{|U_a|(|U_a|-1)}{2^{2d^*}} \le \mu_{d^*} + \mu_{d^*}^2$, so Paley–Zygmund gives
     $$\Pr[W_{d^*, s} \neq \emptyset] \ge \frac{\mu_{d^*}}{1 + \mu_{d^*}} \ge \frac{2}{3} > \frac{1}{2}.$$
   - For every $d \in \{0, \dots, m\}$ with $\mu_d := |U_a|/2^d \le \frac{1}{4}$, Markov's inequality gives $\Pr[W_{d, s} \neq \emptyset] \le \frac{1}{4}$.
   By Hoeffding's inequality over $r = 32m$ independent trials, $\Pr[X_{d^*} < r/2] \le \exp(-2 r (2/3 - 1/2)^2) = e^{-16m/9}$, and for each $d$ with $\mu_d \le \frac{1}{4}$, $\Pr[X_d \ge r/2] \le \exp(-2 r (1/2 - 1/4)^2) = e^{-4m}$. Union-bounding over $d^*$ and the at most $m$ indices with $\mu_d \le \frac{1}{4}$ shows that the good event $E_{\mathrm{good}} := \{\frac{1}{4} < |U_a| / 2^{\hat{d}} < 4\}$ holds with probability at least $1 - (e^{-16m/9} + m e^{-4m}) > 1 - 2^{-m} \ge \frac{7}{8}$ (for all $m \ge 3$, whenever these events hold, $X_{d^*} \ge r/2$ forces $\hat{d} \ge d^*$ so $|U_a|/2^{\hat{d}} \le \mu_{d^*} < 4$, and $X_d < r/2$ for all $\mu_d \le \frac{1}{4}$ forces $|U_a|/2^{\hat{d}} > \frac{1}{4}$).

2. **Repeated BGP00 rejection sampling:** Set $B := 2^{\lceil \log_2(16 K) \rceil}$, so $16K \le B < 32K$ and $B = \mathrm{poly}(m)$ is a power of $2$. Holding $\hat{d}$ fixed, perform $K - 1$ independent draws $y_1, \dots, y_{K-1}$, where each draw runs up to $M_{\mathrm{att}} := 8(m + 4) B = O(m K)$ independent attempts:
   - Draw a uniformly random $(A, b) \in \mathbb{F}_2^{\hat{d} \times m} \times \mathbb{F}_2^{\hat{d}}$ and let $W = \{x \in U_a : A x + b = 0^{\hat{d}}\}$.
   - Using two `NP` oracle queries, test whether $1 \le |W| \le B$ (namely: $\exists x \in W$, and $\neg(\exists x_1 < \dots < x_{B+1} \in W)$; valid `NP` queries since $B + 1 = \mathrm{poly}(m)$ and $U_a \in \mathrm{NP}$).
   - If $1 \le |W| \le B$, extract the ordered list $W = \{u_1 < \dots < u_{|W|}\}$ by lexicographic binary search ($O(B m) = O(K m)$ `NP` queries), sample $j \in \{1, \dots, B\}$ uniformly using $\lceil \log_2(16K) \rceil$ fair coins, and **accept and output $y = u_j$ iff $j \le |W|$** (otherwise reject and proceed to the next attempt).
   If any of the $K - 1$ draws fails in all $M_{\mathrm{att}}$ attempts, **or** if the resulting $(y_1, \dots, y_{K-1})$ has two equal coordinates ($y_i = y_j$ for some $i \neq j$), discard the trial and **restart from Step 1** (re-estimating $\hat{d}$). Let $E_{\mathrm{dist}}$ denote the event that an outer trial succeeds in all $K - 1$ draws and produces $K - 1$ pairwise distinct elements.

3. **Near-uniformity, distinctness, and subset probability:** Condition on any fixed good $\hat{d}$ ($\mu = |U_a|/2^{\hat{d}} \in (1/4, 4)$). For every $x^* \in U_a$, the probability that a single attempt outputs $x^*$ is
   $$\Pr[\text{attempt outputs } x^*] = \mathbb{E}_{A,b}\!\left[\mathbf{1}_{x^* \in W} \cdot \mathbf{1}_{|W| \le B} \cdot \frac{1}{B}\right] = \frac{1}{B} \Pr\big[x^* \in W \;\land\; |W \setminus \{x^*\}| \le B - 1\big].$$
   By pairwise independence, $\mathbb{E}[|W \setminus \{x^*\}| \mid x^* \in W] = \frac{|U_a| - 1}{2^{\hat{d}}} < \mu < 4$, so Markov's inequality gives $\Pr[|W \setminus \{x^*\}| \ge B \mid x^* \in W] \le \frac{\mu}{B} < \frac{4}{16K} = \frac{1}{4K}$. Hence
   $$\frac{2^{-\hat{d}}}{B}\left(1 - \frac{1}{4K}\right) \le \Pr[\text{attempt outputs } x^*] \le \frac{2^{-\hat{d}}}{B}.$$
   Summing over $x^* \in U_a$ and using $\mu > 1/4$ and $1 - \frac{1}{4K} \ge \frac{7}{8}$ gives single-attempt success probability $p_{\mathrm{succ}}(\hat{d}) > \frac{7}{32B} > \frac{1}{8B}$. Therefore:
   - Each draw fails to terminate within $M_{\mathrm{att}} = 8(m+4)B$ attempts with probability at most $(1 - \frac{1}{8B})^{8(m+4)B} \le e^{-(m+4)} < 2^{-(m+4)}$. Since $K - 1 < 2^{m/2}$, a union bound shows all $K - 1$ draws succeed with probability at least $1 - (K - 1) 2^{-(m+4)} > 1 - 2^{-m/2 - 4} > \frac{31}{32}$.
   - Conditioned on succeeding within $M_{\mathrm{att}}$ i.i.d. attempts, each draw $y_j$ has exact conditional law $p_{\hat{d}}(x^*) = \frac{\Pr[\text{attempt outputs } x^*]}{p_{\mathrm{succ}}(\hat{d})}$, which satisfies
     $$\frac{1 - \frac{1}{4K}}{|U_a|} \le p_{\hat{d}}(x^*) \le \frac{1}{\left(1 - \frac{1}{4K}\right)|U_a|} \le \frac{8}{7 |U_a|}.$$
   - For distinctness, for each pair $i < j$ we have $\Pr[y_i = y_j \mid \hat{d}, \text{all } K-1 \text{ succeed}] = \sum_{x \in U_a} p_{\hat{d}}(x)^2 \le |U_a| \cdot \left(\frac{8}{7 |U_a|}\right)^2 = \frac{64}{49 |U_a|}$. Union-bounding over $\binom{K-1}{2}$ pairs with $|U_a| \ge 2K^2$ yields collision probability $\le \frac{(K-1)(K-2)}{2} \cdot \frac{64}{49 \cdot 2K^2} < \frac{16}{49} < \frac{1}{3}$.
   Thus $\Pr[E_{\mathrm{dist}}] \ge \Pr[E_{\mathrm{good}} \cap E_{\mathrm{dist}}] > \frac{7}{8}\left(1 - \frac{1}{32} - \frac{1}{3}\right) > \frac{1}{2}$, so the outer loop terminates in $< 2$ expected trials (using expected $O(m^2 + m K^3) = \mathrm{poly}(m)$ `NP` queries).

   Upon termination (conditioned on $E_{\mathrm{dist}}$), using $\Pr[E_{\mathrm{dist}}] \le 1$, $\Pr[E_{\mathrm{good}}] \ge \frac{7}{8}$, $\Pr[\text{all } K-1 \text{ succeed} \mid E_{\mathrm{good}}] \ge \frac{31}{32}$, and summing over all $(K-1)!$ orderings of any fixed $(K-1)$-subset $T \subseteq U_a$, we obtain
   $$\Pr\big[\{y_1, \dots, y_{K-1}\} = T \;\big|\; E_{\mathrm{dist}}\big] \ge \frac{7}{8} \cdot \frac{31}{32} \cdot \left(1 - \frac{1}{4K}\right)^{K-1} \frac{(K-1)!}{|U_a|^{K-1}}.$$
   By Bernoulli's inequality, $(1 - \frac{1}{4K})^{K-1} \ge 1 - \frac{K-1}{4K} > \frac{3}{4}$, and since $|U_a| \ge 2K^2$,
   $$\frac{(K-1)!}{|U_a|^{K-1}} = \binom{|U_a|}{K-1}^{-1} \prod_{j=0}^{K-2}\left(1 - \frac{j}{|U_a|}\right) \ge \binom{|U_a|}{K-1}^{-1}\left(1 - \frac{(K-1)(K-2)}{2|U_a|}\right) \ge \frac{3}{4} \binom{|U_a|}{K-1}^{-1}.$$
   Consequently, every $(K-1)$-subset $T \subseteq U_a$ receives probability at least $\frac{7}{8} \cdot \frac{31}{32} \cdot \frac{3}{4} \cdot \frac{3}{4} \binom{|U_a|}{K-1}^{-1} = \frac{1953}{4096}\binom{|U_a|}{K-1}^{-1} > \frac{1}{4} \binom{|U_a|}{K-1}^{-1}$. Combining with Lemma 2.1(2) gives $\Pr[|\mathrm{Cov}(T)| \ge \frac{|U_a|}{4K}] \ge \frac{1}{4K} \cdot \binom{|U_a|}{K-1} \cdot \frac{1}{4}\binom{|U_a|}{K-1}^{-1} = \frac{1}{16K}$. Finally, recover a certified witness $w_j$ for each $y_j \in U_a \subseteq \mathrm{SAT}^{=m}$ via bit-by-bit witness prefix-search using the `NP` oracle ($O(K p_0(m))$ `NP` queries; this relativizes identically to $\mathrm{SAT}^O$ for every oracle $O$). $\square$

**Lemma 2.3 (Exact Zero-Error Construction of Complete Advice).** There is a $\mathrm{ZPP}^{\mathrm{NP}}$ algorithm that on input $1^m$ ($m \ge m_0$) runs in expected $\mathrm{poly}(m)$ time and outputs a $P$-valid advice $a_m$ satisfying $U_{a_m} = \emptyset$, i.e.,
$$\forall x \in \Sigma^m:\quad \mathrm{Check}_{\mathrm{coNP}}(x, a_m) = 1 \iff x \in \mathrm{SAT}^{=m}.$$

*Proof.* Initialize $a = (\emptyset, \emptyset)$ ($t = 0, s = 0$). Loop while the $\mathrm{NP}$ oracle says $|U_a| \ge 2K^2$:
1. Sample a certified $(K-1)$-tuple $R$ via Lemma 2.2.
2. Check via binary-search/comparison with the $\mathrm{NP}$ oracle whether adding $R$ shrinks $|U_a|$? Better yet, just **always append** $R$ to $a$! Why? Whenever Lemma 2.2 hits a good tuple (probability $\ge \frac{1}{16K}$ per round, independent across rounds), $|U_a|$ drops by factor $\le (1 - \frac{1}{4K})$. Since $|U_a| \le 2^m$, at most $4 K m$ good hits suffice to reach $|U_a| < 2K^2$, which takes expected at most $64 K^2 m = \mathrm{poly}(m)$ rounds! (If $t$ exceeds $256 K^2 m$, restart from $a = (\emptyset, \emptyset)$, ensuring $|a| = \mathrm{poly}(m)$ on termination.)
3. Once the $\mathrm{NP}$ oracle reports $|U_a| < 2K^2$, extract every remaining $x \in U_a$ and its witness $w_x$ deterministically in $\mathrm{poly}(m)$ $\mathrm{NP}$ queries into $S_{\mathrm{tail}}$. Make **one final $\mathrm{NP}$ query** checking "$U_{a_m} \neq \emptyset$?". If the oracle answers **NO**, output $a_m$! (By Lemma 1.2(2) and $U_{a_m} = \emptyset$, $\mathrm{Check}_{\mathrm{coNP}}(x, a_m) \iff x \in \mathrm{SAT}^{=m}$ holds identically for all $x \in \Sigma^m$ with zero error.) $\square$

---

## 3. Proofs of Theorems 1 and 2 ($\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$)

*Proof of Theorems 1 and 2.* Let $L \in \Pi_2^p$ be arbitrary. By standard Cook–Levin reduction for the inner $\exists$-quantifier, there exist polynomials $p(n), m(n)$ (with $m(n) \ge m_0$) and a polynomial-time map $(x, v) \mapsto \phi_{x,v} \in \Sigma^{m(|x|)}$ such that for all $x \in \Sigma^n$,
$$x \in L \iff \forall v \in \{0,1\}^{p(n)}\; \big(\phi_{x,v} \in \mathrm{SAT}^{=m(n)}\big).$$
On input $x \in \Sigma^n$, our $\mathrm{ZPP}^{\mathrm{NP}}$ algorithm:
1. Invokes Lemma 2.3 on $1^{m(n)}$ to obtain $P$-valid advice $a_{m(n)}$ with $U_{a_{m(n)}} = \emptyset$ (zero error, expected $\mathrm{poly}(n)$ time).
2. Makes **one** $\mathrm{NP}$ oracle query:
   $$\exists v \in \{0,1\}^{p(n)}\; \neg \mathrm{Check}_{\mathrm{coNP}}(\phi_{x,v}, a_{m(n)}).$$
   By Lemma 1.2(1), $\neg \mathrm{Check}_{\mathrm{coNP}} \in \mathrm{NP}$, so this existential question is a single $\mathrm{NP}$ query.
3. Accepts $x$ if the oracle answers **NO**, and rejects if it answers **YES**.

Because $\mathrm{Check}_{\mathrm{coNP}}(\phi, a_{m(n)}) = 1 \iff \phi \in \mathrm{SAT}^{=m(n)}$ holds for every $\phi \in \Sigma^{m(n)}$ without exception (while any bounded constant number of small lengths $m < m_0$ in Theorem 2 are handled directly in $O(1)$ time by enumerating $\Sigma^{\le m_0}$ with the $\mathrm{NP}$ oracle, or in Theorem 1 when $|U_a| < 2k^2$ directly into $S_{\mathrm{tail}}$), the algorithm decides $L$ with **zero error** in expected polynomial time with an $\mathrm{NP}$ oracle. Thus $\Pi_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}}$. Since $\mathrm{ZPP}^{\mathrm{NP}}$ is closed under complement, $\Sigma_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}}$ as well.

Conversely, $\mathrm{ZPP}^{\mathrm{NP}} \subseteq \Sigma_2^p \cap \Pi_2^p$ follows directly from the zero-error definition (without passing through $\mathrm{BPP}^{\mathrm{NP}}$): let $L \in \mathrm{ZPP}^{\mathrm{NP}}$ be decided in polynomial time $q(n)$ by a zero-error randomized $\mathrm{NP}$-oracle machine $M^{\mathrm{NP}}(x, r) \in \{\mathrm{ACCEPT}, \mathrm{REJECT}, ?\}$ that outputs `?` on at most half of the random strings $r \in \{0,1\}^{q(n)}$ and never outputs an incorrect decision. Then $x \in L$ holds if and only if there exist a random string $r \in \{0,1\}^{q(n)}$, an oracle query-answer transcript $((q_1, b_1), \dots, (q_\ell, b_\ell))$ with $\ell \le q(n)$ and $b_j \in \{0,1\}$, and accepting `SAT`-witnesses $(w_j)_{b_j = 1}$ such that for **every** tuple of candidate witnesses $(u_j)_{b_j = 0}$:
1. each $w_j$ ($b_j = 1$) witnesses $q_j \in \mathrm{SAT}$,
2. each $u_j$ ($b_j = 0$) fails to witness $q_j \in \mathrm{SAT}$, and
3. simulating $M(x, r)$ with oracle answers $b_1, \dots, b_\ell$ generates exactly queries $q_1, \dots, q_\ell$ and outputs $\mathrm{ACCEPT}$.

Indeed, if $x \in L$, some $r$ outputs $\mathrm{ACCEPT}$ and its true transcript and witnesses satisfy (1)–(3) for all $(u_j)$; conversely, (1)–(2) force $b_j = \mathbf{1}[q_j \in \mathrm{SAT}]$ for every $j$, so $M^{\mathrm{NP}}(x, r) = \mathrm{ACCEPT}$ and zero-error soundness gives $x \in L$. Thus $\mathrm{ZPP}^{\mathrm{NP}} \subseteq \Sigma_2^p$; by complement closure, $\mathrm{ZPP}^{\mathrm{NP}} \subseteq \Sigma_2^p \cap \Pi_2^p$. Combining both inclusions gives
$$\Sigma_2^p = \Pi_2^p = \mathrm{ZPP}^{\mathrm{NP}},$$
which collapses the entire polynomial hierarchy to $\Sigma_2^p = \mathrm{ZPP}^{\mathrm{NP}}$, proving both Theorem 1 (constant $k \ge 2$, including $k=3$ for $\mathrm{NP3V} \subseteq_c \mathrm{NP2V}$) and Theorem 2 ($\alpha < 1$). Every step — including this zero-error $\Sigma_2^p$ simulation using $V_{\mathrm{SAT}^O}$ — relativizes cleanly to an arbitrary oracle $O$ by replacing $\mathrm{SAT}$ with $\mathrm{SAT}^O$. $\square$

---

## 4. Remark: Finite Deletion-Monotonicity of `(3,2)`-Selectivity

To illustrate why Theorems 1 and 2 use the $(K-1)$-out-of-$K$ witness machine $M_K$ rather than the standard `1`-out-of-`3` selector $f_A(x_1, x_2, x_3)$ (`x_i in A`), observe on finite universes $U$ (verified exhaustively on $|U| = 8$ in `verify.py` Suite 4) that the explicit top-2 / top-1 `(3,2)`-selector
$$g_{\mathrm{top21}}(x_1, x_2, x_3) = \begin{cases} \{x_1, x_2, x_3\} \cap A & |\{x_1, x_2, x_3\}| \le 2,\\ \text{top } 2 \text{ of } \{x_1, x_2, x_3\} \cap A & |\{x_1, x_2, x_3\}| = 3,\; |\{x_1,x_2,x_3\}\cap A| = 3,\\ \text{top } 1 \text{ of } \{x_1, x_2, x_3\} \cap A & |\{x_1, x_2, x_3\}| = 3,\; 1 \le |\{x_1,x_2,x_3\}\cap A| \le 2,\\ \emptyset & \text{otherwise} \end{cases}$$
satisfies universal single-deletion monotonicity $g_{\mathrm{top21}, U \setminus \{x^*\}}(t) \subseteq g_{\mathrm{top21}, U}(t)$ for every triple $t \in U^3$ and every $x^* \in U$. In contrast, for $M_3$ (`2`-out-of-`3`), any refinement $g_3$ on a triple $\{x_1, x_2, x_3\} \subseteq U$ omits some tag `"i"`, so deleting $x_i$ forces $g_3$ to output the previously omitted tag `{"i"}`, breaking monotonicity and yielding the unconditional $\mathrm{coNP}$ certification of Lemma 1.2. (Building a full oracle separation for `(3,2)`-selectivity alone against $\Sigma_2^p$ or $(\mathrm{NP} \cap \mathrm{coNP})/\mathrm{poly}$ is outside our scope and not needed for Theorems 1–2.)

---

## 5. Exact Mechanical Verification (`verify.py`)

`verify.py` (100% exact integer and `fractions.Fraction` arithmetic, zero floats) verifies:
- **Suite 1:** Exact multiplicity $\|M_k\| \le k$ and unconditional $\mathrm{coNP}$ soundness (`"1" ∉ g_k => x in A`) across all $2^5$ and $2^6$ subsets $A$ for $k = 3, 4$.
- **Suite 2:** Exact rational hypergraph covering expectation $\mathbb{E}[\mathrm{Cov}] \ge (|U|-k+1)/k$ and Markov good-tuple fraction $\ge 1/(4k)$ for adversarial refinements (`omit_min`, `omit_max`, `omit_sum_mod`), plus exhaustive enumeration over all $|\mathbb{F}_{2^4}|^2 = 256$ affine hashes of the BGP00 rejection-sampling conditional probabilities.
- **Suite 3:** Exact integer verification of $(K(m)(2m+2))^p < K(m)^q$ for $\alpha = p/q \in \{1/2, 2/3, 4/5, 9/10\}$.
- **Suite 4:** Exhaustive verification of the `(3,2)`-selector axioms and universal deletion monotonicity $g_{A \setminus \{x^*\}}(t) \subseteq g_A(t)$ across all $8^3 = 512$ triples and all $8$ single deletions $x^* \in U$.
