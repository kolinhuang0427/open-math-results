# Exponential Separation of $\mathrm{AM}$ from $\mathrm{bound}^{(1)}$, $UT^{(1)}_{s,2s}$, $\mathrm{SBP}$, and $\mathrm{MA}$ for Total Boolean Functions

**Target:** `targets/klauck-cs0208006-am-vs-ma`  
**Primary Source:** Hartmut Klauck, *"Rectangle Size Bounds and Threshold Covers in Communication Complexity"*, `arXiv:cs/0208006v1` (`cs.CC`, 5 Aug 2002; *CCC 2003*), `main.tex` lines 145–251, 340–400, 711–720, and 813–872.

---

## Executive Summary & Main Results

In `arXiv:cs/0208006v1` (§6, `main.tex` lines 711–720), working throughout over **total** two-party Boolean functions $f : \{0,1\}^M \times \{0,1\}^M \to \{0,1\}$, Klauck posed the following open problems regarding the fine structure between Arthur–Merlin communication complexity $\mathrm{AM}(f)$, Merlin–Arthur communication complexity $\mathrm{MA}(f)$, the one-sided rectangle bound $\mathrm{bound}^{(1)}(f)$, and one-sided bounded-error uniform threshold covers $UT^{(1)}_{s,2s}(f)$:

1. *"Is it possible to separate $AM$- from $MA$-complexity?"* (`main.tex` L713–714)
2. *"This could be done by using the rectangle method to separate $AM(f)$ from $UT^{(1)}_{s,2s}(f)$."* (`main.tex` L714–715)
3. *"But it is also possible that $UT^{(1)}_{s,2s}(f)$ is always polynomially related to $AM(f)$."* (`main.tex` L715–716)

While exponential separations for **partial** (promise) Boolean functions were subsequently proved by Klauck (*CCC 2011*, `arXiv:1101.0523v1`, separating $\mathrm{AM}$ from $\mathrm{PP}$, $\mathrm{QMA}$, $UT^{(1)}_{s,2s}$, and $\mathrm{MA}$) and by Göös–Lovett–Meka–Watson–Zuckerman (*STOC 2015* / *SICOMP 2018*, separating $\mathrm{SBP} = \Theta(\mathrm{bound}^{(1)})$ from $\mathrm{MA}$ and $\mathrm{UAM}$ from $\mathrm{SBP}$), the corresponding separations for **total** Boolean functions $f : \{0,1\}^M \times \{0,1\}^M \to \{0,1\}$ remained open (explicitly flagged in Göös–Pitassi–Watson, *ICALP 2016* / *Comput. Complex. 2018*, `ECCC TR15-049`). In particular, even the recent fully-linear PCP (FL-PCP) cheat-sheet totalizations of Gavinsky (`arXiv:2608.18784v2`, `arXiv:2610.24742v1`, Oct 2026, separating $\mathsf{BQP}^{\mathrm{cc}}_{\mathrm{total}}$ from $\mathsf{BPP}^{\mathrm{cc}}_{\mathrm{total}}$ and $\mathsf{MA}^{\mathrm{cc}}_{\mathrm{total}}$) relied crucially on the closure of $\mathsf{BQP}^{\mathrm{cc}}$ under complement to pass from $\mathsf{Cheat}\text{-}\mathsf{Shape}_n$ (which itself lies in $\mathsf{MA}^{\mathrm{cc}}$!) to its complement $1 - \mathsf{Cheat}\text{-}\mathsf{Shape}_n$. Because $\mathsf{AM}^{\mathrm{cc}}$ is not known to be closed under complement, complementing a cheat-sheet function generically yields only a $\mathsf{coAM}^{\mathrm{cc}}$ upper bound.

We resolve Problems (1), (2), and (3) above for **total** Boolean functions by constructing an explicit family of total Boolean functions $G_N : \{0,1\}^{M_N} \times \{0,1\}^{M_N} \to \{0,1\}$ ($N = 2^p$, $p \ge 4$, $M_N = \Theta(N^{5/2} \log^4 N)$) that combines:
- the lifted Collision problem $f_N = \mathrm{Coll}_N \circ g_{\mathrm{IP}}^m$ (1-to-1 vs. 2-to-1 functions $[N] \to [N]$ composed with inner-product gadgets), whose **exact Pigeonhole covering property** yields a pair of protocols $(A_0, A_1)$ with **perfect completeness $1$ on every input — including every off-promise input**;
- a communication cheat sheet with a characteristic-2 multiplication-gate FL-PCP certifying the $k$-copy promise $D_{N,k}$, whose **complement** $V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c) = 0$ is **exact $\mathsf{NP}^{\mathrm{cc}}$-refutable** via a single field witness $t^* \in K$; and
- a completely self-contained corruption lower bound $\Lambda_0(R) \le A_N \Lambda_1(R) + \eta_N$ on $G_N$, combining the one-shot packing-with-conjunctions argument (with an elementary 8-line harmonic pruning step) and a direct drawer-entropy reduction.

### Main Theorem (Theorem 1)

For every integer $p \ge 4$ and $N = 2^p$, there is an explicit **total** Boolean function $G_N : \{0,1\}^{M_N} \times \{0,1\}^{M_N} \to \{0,1\}$ on $M_N = \Theta(N^{5/2} \log^4 N)$ input bits per party such that:

1. **Polylogarithmic $\mathrm{AM}$ complexity (with perfect completeness):**
   $$\mathrm{AM}_{1/64}(G_N) \le O\big(\log^3 M_N \cdot \log\log M_N\big)$$
   via a public-coin protocol with completeness $1$, soundness error at most $1/64$, and one-way nondeterministic communication from Alice to Bob (and identically $O(\log^3 M_N \log\log M_N)$ total proof length in the public-Merlin $\mathsf{BP}\cdot\mathsf{NP}$ formulation).
2. **Polynomial one-sided rectangle bound:**
   $$\mathrm{bound}^{(1)}(G_N) = \mathrm{bound}^{(1)}_{1/4}(G_N) = \Omega(\sqrt{N}) = \Omega\!\left(\frac{M_N^{1/5}}{\log^{4/5} M_N}\right).$$
3. **Polynomial one-sided uniform threshold cover and $\mathrm{SBP}$ complexity:** For every integer $s \ge 1$,
   $$UT^{(1)}_{s,2s}(G_N) = \Omega(\sqrt{N}) = \Omega\!\left(\frac{M_N^{1/5}}{\log^{4/5} M_N}\right), \qquad \mathrm{SBP}(G_N) = \Omega\!\left(\frac{M_N^{1/5}}{\log^{4/5} M_N}\right).$$
4. **Polynomial Merlin–Arthur communication complexity:**
   $$\mathrm{MA}(G_N) = \mathrm{MA}_{1/4}(G_N) = \Omega\!\left(N^{1/4}\sqrt{\log N}\right) = \Omega\!\left(M_N^{1/10} \log^{1/10} M_N\right).$$

**Immediate Consequences for Klauck (`arXiv:cs/0208006v1` §6 L711–720):**
- **Refutes polynomial equivalence of $UT^{(1)}_{s,2s}$ and $\mathrm{AM}$ for total functions:** $UT^{(1)}_{s,2s}(G_N)$ and $\mathrm{bound}^{(1)}(G_N)$ are exponentially larger than $\mathrm{AM}(G_N)$ on the explicit total family $\{G_N\}$.
- **Separates $\mathrm{AM}$ from $\mathrm{MA}$ via the rectangle method for total functions:** $\mathsf{AM}^{\mathrm{cc}}_{\mathrm{total}} \not\subseteq \mathsf{SBP}^{\mathrm{cc}}_{\mathrm{total}}$ and $\mathsf{AM}^{\mathrm{cc}}_{\mathrm{total}} \not\subseteq \mathsf{MA}^{\mathrm{cc}}_{\mathrm{total}}$.
- *(Scope note on remaining §6 open questions:)* Two distinct problems from `main.tex` L716–720 remain open: proving explicit $\omega(\log M)$ lower bounds for $\mathrm{AM}(f)$, and separating $\mathrm{SBP}(f)$ from $\mathrm{MA}(f)$ in the direction $\mathrm{SBP}(f) \ll \mathrm{MA}(f)$ for total functions.

---

## 1. Definitions, Conventions, and Parameters

We adhere verbatim to the definitions in Klauck (`arXiv:cs/0208006v1`, `main.tex` L145–183, L346–370, L813–872). Throughout, $\log$ denotes $\log_2$, $\ln$ denotes the natural logarithm, and for a positive integer $r$, $[r] := \{0, 1, \dots, r-1\}$.

### 1.1 Communication Complexity Measures

Let $f : \{0,1\}^M \times \{0,1\}^M \to \{0,1\}$ be a **total** Boolean function. A *rectangle* is a combinatorial product $R = \mathcal{A} \times \mathcal{B} \subseteq \{0,1\}^M \times \{0,1\}^M$.

1. **One-sided rectangle bound (`main.tex` L145–183):** A probability distribution $\mu$ on $\{0,1\}^M \times \{0,1\}^M$ is *balanced* (resp. *strictly balanced*) for $f$ if $\frac{1}{4} \le \mu(f^{-1}(1)), \mu(f^{-1}(0)) \le \frac{3}{4}$ (resp. $\mu(f^{-1}(1)) = \mu(f^{-1}(0)) = \frac{1}{2}$). For a rectangle $R$ with $\mu(R) > 0$, $\mathrm{err}(R, \mu, 1) := \mu(f^{-1}(0) \mid R) = \mu(R \cap f^{-1}(0)) / \mu(R)$ (and $\mathrm{err}(R, \mu, 1) := 0$ if $\mu(R) = 0$). Define
   $$\mathrm{size}(\mu, \epsilon, f, 1) := \max\big\{\mu(R) : \mathrm{err}(R, \mu, 1) \le \epsilon\big\},$$
   $$\mathrm{bound}^{(1)}_\epsilon(f) := \max_{\mu\text{ balanced}} \log\frac{1}{\mathrm{size}(\mu, \epsilon, f, 1)}, \qquad \mathrm{bound}^{(1)}(f) := \mathrm{bound}^{(1)}_{1/4}(f).$$
2. **One-sided uniform threshold covers (`main.tex` L346–370):** A *one-sided uniform threshold cover* with parameters $(s, t)$ for $f$ is a multiset (or set) $\mathcal{R}$ of rectangles such that every $(x, y) \in f^{-1}(1)$ belongs to at least $t$ rectangles of $\mathcal{R}$, and every $(x, y) \in f^{-1}(0)$ belongs to at most $s$ rectangles of $\mathcal{R}$. Letting $P$ be the minimum size $|\mathcal{R}|$ of such a cover, $UT^{(1)}_{s,t}(f) := \lceil \log P \rceil$. Bounded error corresponds to $t = 2s$ ($s \ge 1$).
3. **Small Bounded-Error Probability $\mathrm{SBP}(f)$ (Göös–Watson, *ToC 2016*):** A public-coin randomized protocol $\Pi$ of worst-case communication $c$ computes $f$ in $\mathrm{SBP}$ with threshold $\alpha \in (0, 1]$ if $\Pr[\Pi(x,y) = 1] \ge \alpha$ for all $(x,y) \in f^{-1}(1)$ and $\Pr[\Pi(x,y) = 1] \le \alpha / 2$ for all $(x,y) \in f^{-1}(0)$. The cost is $c + \log(1/\alpha)$, and $\mathrm{SBP}(f)$ is the minimum cost over all such protocols.
4. **Arthur–Merlin complexity $\mathrm{AM}_\epsilon(f)$ (`main.tex` L841–856):** Alice and Bob first observe an arbitrarily long public random string $r$, and then run a nondeterministic protocol (private nondeterministic guesses + deterministic communication). The protocol computes $f$ with error $\epsilon$ if for all $(x,y) \in f^{-1}(1)$, with probability at least $1 - \epsilon$ over $r$ there exists a guess string causing acceptance; and for all $(x,y) \in f^{-1}(0)$, with probability at least $1 - \epsilon$ over $r$ no guess string causes acceptance. The cost is the maximum over $r$ of the communication complexity of the nondeterministic protocol, and $\mathrm{AM}(f) := \mathrm{AM}_{1/4}(f)$. (In the public-Merlin $\mathsf{BP}\cdot\mathsf{NP}$ convention, Merlin broadcasts a proof $w$ depending on $(x,y,r)$ and Alice and Bob verify deterministically; our upper bound satisfies both definitions with the same asymptotic cost.)
5. **Merlin–Arthur complexity $\mathrm{MA}_\epsilon(f)$ (`main.tex` L858–871):** Both players receive a shared nondeterministic proof $w \in \{0,1\}^a$ (independent of the coins), and then run a public-coin randomized protocol of worst-case communication $q$. For all $(x,y) \in f^{-1}(1)$ there exists $w \in \{0,1\}^a$ with acceptance probability $\ge 1 - \epsilon$; for all $(x,y) \in f^{-1}(0)$ and all $w \in \{0,1\}^a$ the acceptance probability is $\le \epsilon$. The cost is $a + q$, and $\mathrm{MA}(f) := \mathrm{MA}_{1/4}(f)$.

### 1.2 Explicit Parameter Choice

Fix an integer $p \ge 4$ and define:
$$N := 2^p \ge 16, \qquad m := N p = N \log N \ge 64, \qquad L_m := \lceil \log m \rceil \ge 6, \qquad b := 100 L_m \ge 600,$$
$$d := \lfloor \sqrt{N}/2 \rfloor \ge 2, \qquad \epsilon := 2^{-L_m} = 2^{-b/100} \le \frac{1}{64}, \qquad \delta := \frac{\epsilon}{2m},$$
$$k := \lceil \log(500 d L_m + 100) \rceil, \qquad \tau := \lfloor 2^k / 100 \rfloor.$$

**Elementary parameter facts (holding for all $p \ge 4$):**
- $m \le 2^{L_m}$, so $\delta = \frac{2^{-L_m}}{2m} \ge 2^{-2 L_m - 1}$. Since $L_m \ge 6$, $\delta^3 \ge 2^{-6 L_m - 3} \ge 2^{-7 L_m} = 2^{-0.07 b}$.
- $500 d L_m + 100 \le 2^k < 1000 d L_m + 200$, so $\tau = \lfloor 2^k / 100 \rfloor \ge 5 d L_m = \frac{db}{20}$.
- Since $d L_m \ge 12$, $k + 3 \le \lceil \log(1000 d L_m + 200) \rceil + 3 \le 14 + \log(d L_m) < 2.5 d L_m$ (checked directly: at $d L_m = 12$, $14 + \log 12 < 18 < 30 = 2.5 \cdot 12$, and the derivative of $2.5 u - \log u$ is $2.5 - \frac{1}{u \ln 2} > 0$ for all $u \ge 1$). Hence $5 d L_m - (k + 3) \ge 2.5 d L_m$.
- $k = \Theta(\log N)$ and $2^k = \Theta(\sqrt{N} \log N)$.

---

## 2. Base Partial Function $f_N = \mathrm{Coll}_N \circ g_{\mathrm{IP}}^m$ and 1-Copy Corruption Bound

### 2.1 Outer Collision Function $\mathrm{Coll}_N$

Identify each string $z \in \{0,1\}^m = (\{0,1\}^p)^N$ with the function $g_z : [N] \to [N]$ whose value $g_z(u) \in [N]$ on $u \in [N]$ is the integer with $p$-bit binary representation $(z_{u,0}, \dots, z_{u,p-1})$. Define the partial Boolean function $\mathrm{Coll}_N : \{0,1\}^m \to \{0,1,*\}$ by:
$$\mathrm{Coll}_N(z) := \begin{cases} 0 & \text{if } g_z \text{ is a bijection (every } v \in [N] \text{ has } |g_z^{-1}(v)| = 1\text{)}, \\ 1 & \text{if } g_z \text{ is } 2\text{-to-}1 \text{ (every } v \in [N] \text{ has } |g_z^{-1}(v)| \in \{0, 2\}\text{)}, \\ * & \text{otherwise.} \end{cases}$$

Let $\nu_0$ be the uniform distribution on $\mathrm{Coll}_N^{-1}(0)$ (all $N!$ bijections $[N] \to [N]$), and let $\nu_1$ be the uniform distribution on $\mathrm{Coll}_N^{-1}(1)$ (all $2$-to-$1$ functions $[N] \to [N]$). Equivalently, a draw $g \sim \nu_1$ is generated by: (i) choosing a uniformly random partition of $[N]$ into $N/2$ unordered pairs (a uniformly random perfect matching $M$ on $[N]$), and (ii) independently choosing a uniformly random injection from the $N/2$ pairs of $M$ into $[N]$ (giving each element of a pair the pair's assigned image). Since every $2$-to-$1$ function induces a unique perfect matching on $[N]$ and a unique injection of its $N/2$ pairs into $[N]$, this procedure samples $\nu_1$ uniformly.

**Lemma 1 (Outer Collision Query Bound).** *For every $N = 2^p \ge 4$ and every event $K \subseteq \{0,1\}^m$ depending on at most $d = \lfloor \sqrt{N}/2 \rfloor$ bits of $z$ (in particular, every width-$d$ conjunction $h : \{0,1\}^m \to \{0,1\}$),*
$$\nu_1(K) > \frac{7}{8}\, \nu_0(K).$$

*Proof.* The $\le d$ bits on which $K$ depends lie in at most $r \le d$ input blocks $S = \{u_1, \dots, u_r\} \subseteq [N]$ of $g_z$. Thus $K$ is determined by the tuple $(g_z(u_1), \dots, g_z(u_r)) \in [N]^r$. Under $g \sim \nu_1$, let $E_{\mathrm{distinct}}$ be the event that no two distinct elements of $S$ are matched to each other in the random perfect matching $M$ on $[N]$. For any fixed pair $\{u_a, u_b\} \subseteq S$ ($a < b$), symmetry of the uniform perfect matching implies $\Pr_M[\{u_a, u_b\} \in M] = \frac{1}{N-1}$. By the union bound over all $\binom{r}{2}$ pairs in $S$,
$$\Pr_{\nu_1}[\neg E_{\mathrm{distinct}}] \le \frac{r(r-1)}{2(N-1)} \le \frac{d(d-1)}{2(N-1)} \le \frac{\frac{\sqrt{N}}{2}(\frac{\sqrt{N}}{2}-1)}{2(N-1)} = \frac{N - 2\sqrt{N}}{8(N-1)} < \frac{1}{8}.$$
Hence $\Pr_{\nu_1}[E_{\mathrm{distinct}}] > \frac{7}{8}$. Conditioned on $E_{\mathrm{distinct}}$, the $r$ elements $u_1, \dots, u_r$ lie in $r$ distinct pairs of $M$, and the uniformly random injection of the $N/2$ pairs into $[N]$ restricts on those $r$ pairs to a uniformly random injective $r$-tuple in $[N]^r$ — identical in distribution to $(g(u_1), \dots, g(u_r))$ under $g \sim \nu_0$. Therefore $\Pr_{\nu_1}[K \mid E_{\mathrm{distinct}}] = \nu_0(K)$, and
$$\nu_1(K) \ge \Pr_{\nu_1}[E_{\mathrm{distinct}}] \cdot \Pr_{\nu_1}[K \mid E_{\mathrm{distinct}}] > \frac{7}{8}\,\nu_0(K). \qquad \square$$

### 2.2 Inner-Product Lifting and Multiplicative Uniformity

Let $g_{\mathrm{IP}} : \{0,1\}^b \times \{0,1\}^b \to \{0,1\}$ be $g_{\mathrm{IP}}(u, v) := \langle u, v \rangle \bmod 2$, and let $G := g_{\mathrm{IP}}^m : (\{0,1\}^b)^m \times (\{0,1\}^b)^m \to \{0,1\}^m$ apply $g_{\mathrm{IP}}$ coordinatewise to the $m$ blocks of length $b$. Define the two-party base partial function
$$f_N(x, y) := (\mathrm{Coll}_N \circ G)(x, y) = \mathrm{Coll}_N(G(x, y)), \qquad x, y \in \{0,1\}^{bm}.$$
For any $z \in \{0,1\}^m$, let $U_z$ denote the uniform distribution on $G^{-1}(z)$, and for any rectangle $R \subseteq \{0,1\}^{bm} \times \{0,1\}^{bm}$, write $\mathrm{acc}_R(z) := U_z(R) = |G^{-1}(z) \cap R| / |G^{-1}(z)|$. Define the lifted distributions on $f_N^{-1}(0)$ and $f_N^{-1}(1)$:
$$\tilde{\nu}_0(x, y) := \frac{\nu_0(G(x, y))}{|G^{-1}(G(x, y))|}, \qquad \tilde{\nu}_1(x, y) := \frac{\nu_1(G(x, y))}{|G^{-1}(G(x, y))|}.$$
Note that $\tilde{\nu}_0(R) = \mathbb{E}_{z \sim \nu_0}[\mathrm{acc}_R(z)]$ and $\tilde{\nu}_1(R) = \mathbb{E}_{z \sim \nu_1}[\mathrm{acc}_R(z)]$.

For a subset $F \subseteq [m]$, a random variable $\mathbf{x}_F \in (\{0,1\}^b)^F$ is *$\gamma$-dense* if for every $I \subseteq F$, its min-entropy satisfies $H_\infty(\mathbf{x}_I) := \min_\alpha \log(1/\Pr[\mathbf{x}_I = \alpha]) \ge \gamma b |I|$.

**Lemma 2 (Multiplicative Uniformity of $G$ on $0.6$-Dense Sources).** *Let $F \subseteq [m]$ and let $\mathbf{x}_F, \mathbf{y}_F \in (\{0,1\}^b)^F$ be independent and $0.6$-dense. Let $P(z_F) := \Pr[G_F(\mathbf{x}_F, \mathbf{y}_F) = z_F]$ for $z_F \in \{0,1\}^F$. Then for every $z_F \in \{0,1\}^F$,*
$$P(z_F) \in \big(1 \pm 2^{-5 L_m}\big) 2^{-|F|}.$$

*Proof.* If $F = \emptyset$ the statement is trivial ($1 = 1$). Otherwise, for any nonempty $I \subseteq F$, write $p(u) := \Pr[\mathbf{x}_I = u]$ and $q(v) := \Pr[\mathbf{y}_I = v]$ on $\{0,1\}^{b|I|}$. The $2^{b|I|} \times 2^{b|I|}$ Walsh–Hadamard sign matrix $M_{u,v} := (-1)^{\langle u, v \rangle}$ satisfies $M^T M = 2^{b|I|} I$, so its spectral norm is $\|M\|_{2 \to 2} = 2^{b|I|/2}$. Moreover, $\|p\|_2^2 = \sum_u p(u)^2 \le (\max_u p(u)) \sum_u p(u) = 2^{-H_\infty(\mathbf{x}_I)} \le 2^{-0.6 b |I|}$, and similarly $\|q\|_2^2 \le 2^{-0.6 b |I|}$. By Cauchy–Schwarz,
$$\Big|\mathbb{E}\big[(-1)^{\sum_{i \in I} g_{\mathrm{IP}}(\mathbf{x}_i, \mathbf{y}_i)}\big]\Big| = \Big|\mathbb{E}\big[(-1)^{\langle \mathbf{x}_I, \mathbf{y}_I \rangle}\big]\Big| = |p^T M q| \le \|p\|_2 \cdot \|M\|_{2\to 2} \cdot \|q\|_2 \le 2^{(0.5 - 0.6) b |I|} = 2^{-0.1 b |I|}.$$
The Fourier coefficients of $P : \{0,1\}^F \to \mathbb{R}$ are $\widehat{P}(I) = 2^{-|F|} \mathbb{E}[(-1)^{\sum_{i \in I} g_{\mathrm{IP}}(\mathbf{x}_i, \mathbf{y}_i)}]$, with $\widehat{P}(\emptyset) = 2^{-|F|}$ and $|\widehat{P}(I)| \le 2^{-|F|} 2^{-0.1 b |I|}$ for $I \neq \emptyset$. Since $b = 100 L_m$, $m \le 2^{L_m}$, and $L_m \ge 6$, we have $m \cdot 2^{-0.1 b} \le 2^{L_m - 10 L_m} = 2^{-9 L_m} \le \frac{1}{2}$, hence for every $z_F \in \{0,1\}^F$:
$$\big|P(z_F) - 2^{-|F|}\big| = \left|\sum_{\emptyset \neq I \subseteq F} \widehat{P}(I) (-1)^{\langle I, z_F \rangle}\right| \le 2^{-|F|} \sum_{j=1}^{|F|} \binom{|F|}{j} 2^{-0.1 b j} \le 2^{-|F|} \sum_{j=1}^m (m \cdot 2^{-0.1 b})^j \le 2^{-|F|} \cdot 2 \cdot 2^{-9 L_m} \le 2^{-|F|} \cdot 2^{-5 L_m},$$
using $4 L_m \ge 24 > 1$. $\square$

**Corollary 2.1 (Conjunction Rectangles).** *Let $R = X \times Y \subseteq \{0,1\}^{bm} \times \{0,1\}^{bm}$ be a rectangle, and let $\mathrm{fix}_R \sqcup \mathrm{free}_R = [m]$ be a partition such that $X_{\mathrm{fix}_R} = \{\alpha^*\}$ and $Y_{\mathrm{fix}_R} = \{\beta^*\}$ are singletons, while uniform $\mathbf{x} \sim U(X)$ and $\mathbf{y} \sim U(Y)$ have $0.6$-dense marginals $\mathbf{x}_{\mathrm{free}_R}$ and $\mathbf{y}_{\mathrm{free}_R}$. Let $z^*_{\mathrm{fix}_R} := G_{\mathrm{fix}_R}(\alpha^*, \beta^*)$, $h_R(z) := \mathbf{1}[z_{\mathrm{fix}_R} = z^*_{\mathrm{fix}_R}]$, $a_R := 2^{|\mathrm{fix}_R| - 2bm} |R|$, and $\epsilon_0 := 3 \cdot 2^{-5 L_m}$. Then for every $z \in \{0,1\}^m$,*
$$\mathrm{acc}_R(z) \in (1 \pm \epsilon_0)\, a_R h_R(z).$$

*Proof.* If $z_{\mathrm{fix}_R} \neq z^*_{\mathrm{fix}_R}$, then $G^{-1}(z) \cap R = \emptyset$ and both sides equal $0$. If $z_{\mathrm{fix}_R} = z^*_{\mathrm{fix}_R}$, Lemma 2 applied to $F := \mathrm{free}_R$ gives $|G^{-1}(z) \cap R| = |R| \cdot \Pr_{(x,y) \sim U(R)}[G_F(x_F, y_F) = z_F] \in (1 \pm 2^{-5 L_m}) 2^{-|F|} |R|$. Meanwhile, for each single coordinate $i \in [m]$, $|g_{\mathrm{IP}}^{-1}(0)| = 2^{2b-1} + 2^{b-1}$ and $|g_{\mathrm{IP}}^{-1}(1)| = 2^{2b-1} - 2^{b-1}$, so $|G^{-1}(z)| = 2^{(2b-1)m} \prod_{i=1}^m (1 + (-1)^{z_i} 2^{-b})$. Since $m 2^{-b} \le 2^{L_m - 100 L_m} = 2^{-99 L_m} \le \frac{1}{2}$, Bernoulli's inequality and $(1 + u)^m \le 1 + 2mu$ (for $0 \le mu \le 1/2$) give $|G^{-1}(z)| \in (1 \pm 2 m 2^{-b}) 2^{2bm - m} \subseteq (1 \pm 2^{-5 L_m}) 2^{2bm - m}$ (as $94 L_m \ge 1$). Dividing the two bounds and using $\frac{1 + u}{1 - u} \le 1 + 3u$ and $\frac{1 - u}{1 + u} \ge 1 - 3u$ for $u = 2^{-5 L_m} \le \frac{1}{3}$ yields $\mathrm{acc}_R(z) \in (1 \pm 3 \cdot 2^{-5 L_m}) 2^{m - |F| - 2bm} |R| = (1 \pm \epsilon_0) a_R$. $\square$

### 2.3 One-Shot Packing with Conjunctions (Self-Contained)

Fix any lifted distribution $D(x, y) = \nu(G(x, y)) / |G^{-1}(G(x, y))|$ (below we apply this once with $D = \tilde{\nu}_0$) and any rectangle $L \subseteq \{0,1\}^{bm} \times \{0,1\}^{bm}$ with $D(L) \ge 2^{-db/20} = 2^{-5 d L_m}$. For any rectangle $R$ with associated partition $\mathrm{fix}_R \sqcup \mathrm{free}_R = [m]$ (such that $R$ is fixed on $\mathrm{fix}_R$), we say the free marginals of $R$ are *$(\gamma, D)$-dense* if under $(\mathbf{x}, \mathbf{y}) \sim (D \mid R)$, both $\mathbf{x}_{\mathrm{free}_R}$ and $\mathbf{y}_{\mathrm{free}_R}$ are $\gamma$-dense.

**Lemma 3 (Core Packing Step; following GLMWZ *STOC 2015* / *SICOMP 2018*).** *For any lifted distribution $D$ and rectangle $L$ with $D(L) \ge 2^{-db/20}$, there exists a disjoint collection $\mathcal{C}_0$ of subrectangles of $L$ such that $D(\bigcup \mathcal{C}_0 \mid L) \ge 1 - \epsilon$, and every $R \in \mathcal{C}_0$ has a partition $\mathrm{fix}_R \sqcup \mathrm{free}_R = [m]$ with $|\mathrm{fix}_R| \le d$ and $(0.8, D)$-dense free marginals.*

*Proof.* Run the following deterministic algorithm for $m + 1$ rounds. Initialize a pool $\mathcal{P}_{\mathrm{live}} := \{L\}$ (with $\mathrm{fix}_L := \emptyset$) and a finished set $\mathcal{C}_0 := \emptyset$. In each round $r = 1, \dots, m + 1$, replace $\mathcal{P}_{\mathrm{live}}$ by the union of all `live` rectangles produced by calling $\mathsf{Partition}(R_{\mathrm{in}})$ on every $R_{\mathrm{in}} \in \mathcal{P}_{\mathrm{live}}$, and add all `dense` rectangles produced to $\mathcal{C}_0$ (discarding `error` rectangles):

- **Subroutine $\mathsf{Partition}(R_{\mathrm{in}})$:** Set $R := R_{\mathrm{in}}$ with $\mathrm{fix}_R := \mathrm{fix}_{R_{\mathrm{in}}}$.
  1. While **both** (C1) $D(R \mid R_{\mathrm{in}}) > \delta$ **and** (C2) the free marginals of $(D \mid R)$ are not both $0.8$-dense:
     - Write $R = X \times Y$ and $(\mathbf{x}, \mathbf{y}) \sim (D \mid R)$. Without loss of generality, assume $\mathbf{x}_{\mathrm{free}_R}$ is not $0.8$-dense (the symmetric case for $\mathbf{y}_{\mathrm{free}_R}$ swaps the roles of $X$ and $Y$).
     - Pick a nonempty $I \subseteq \mathrm{free}_R$ and $\alpha \in (\{0,1\}^b)^I$ with $\Pr_{(D \mid R)}[\mathbf{x}_I = \alpha] > 2^{-0.8 b |I|}$.
     - Set $B := \{\beta \in (\{0,1\}^b)^I : \Pr_{(D \mid R)}[\mathbf{y}_I = \beta \mid \mathbf{x}_I = \alpha] > \delta \cdot 2^{-b|I|}\}$.
     - For each $\beta \in B$, output $R_{\mathrm{out}} := X_{(\mathbf{x}_I = \alpha)} \times Y_{(\mathbf{y}_I = \beta)}$ with $\mathrm{fix}_{R_{\mathrm{out}}} := \mathrm{fix}_R \cup I$, labeled `live`.
     - Output $X_{(\mathbf{x}_I = \alpha)} \times Y_{(\mathbf{y}_I \notin B)}$, labeled `error`.
     - Update $R := X_{(\mathbf{x}_I \neq \alpha)} \times Y$ (keeping $\mathrm{fix}_R$ unchanged).
  2. After the loop terminates: if $D(R \mid R_{\mathrm{in}}) \le \delta$, output $R$ labeled `error`; otherwise (so $D(R \mid R_{\mathrm{in}}) > \delta$ and (C2) failed, i.e., free marginals of $(D \mid R)$ are $0.8$-dense), output $R$ labeled `dense`.

*Termination & disjointness.* By induction on rounds, $D(R_{\mathrm{in}}) > 0$ for every live rectangle $R_{\mathrm{in}}$ (initially $D(L) \ge 2^{-db/20} > 0$, and every live child satisfies $D(R_{\mathrm{out}} \mid R_{\mathrm{in}}) > \delta^2 2^{-1.8 b |I|} > 0$), so (C1) ensures $D(R) > 0$ and $(D \mid R)$ is well-defined throughout the loop. In every loop iteration, $\Pr_{(D \mid R)}[\mathbf{x}_I = \alpha] > 0$, so $X_{(\mathbf{x}_I = \alpha)} \neq \emptyset$ and $|X|$ strictly decreases; hence $\mathsf{Partition}(R_{\mathrm{in}})$ terminates and partitions $R_{\mathrm{in}}$ into pairwise disjoint subrectangles. Each `live` rectangle created increases $|\mathrm{fix}_R|$ by $|I| \ge 1$. Thus at the start of round $r$, every $R_{\mathrm{in}} \in \mathcal{P}_{\mathrm{live}}$ has $|\mathrm{fix}_{R_{\mathrm{in}}}| \ge r - 1$. In round $m + 1$, every $R_{\mathrm{in}} \in \mathcal{P}_{\mathrm{live}}$ has $|\mathrm{fix}_{R_{\mathrm{in}}}| = m$ and $\mathrm{free}_{R_{\mathrm{in}}} = \emptyset$, so (C2) fails immediately with $D(R_{\mathrm{in}} \mid R_{\mathrm{in}}) = 1 > \delta$ and every remaining rectangle is labeled `dense` with zero error.

*Error bound.* In each call $\mathsf{Partition}(R_{\mathrm{in}})$ during rounds $1, \dots, m$: for each slice $R_0 = X_{(\mathbf{x}_I = \alpha)} \times Y$, the discarded error subrectangle satisfies $\Pr_{(D \mid R_0)}[\mathbf{y}_I \notin B] \le |(\{0,1\}^b)^I| \cdot \delta 2^{-b|I|} = \delta$. Since the slices $R_0$ across iterations are pairwise disjoint subsets of $R_{\mathrm{in}}$, their combined $(D \mid R_{\mathrm{in}})$-mass is at most $1$, so all step-1 error subrectangles have combined $(D \mid R_{\mathrm{in}})$-mass at most $\delta$. Step 2 discards at most $\delta$ additional $(D \mid R_{\mathrm{in}})$-mass. Summing over the disjoint pool $\mathcal{P}_{\mathrm{live}}$ of round $r$ gives total $(D \mid L)$-error mass at most $2\delta$ per round, and across all $m$ active rounds at most $2m\delta = \epsilon$. Hence $D(\bigcup \mathcal{C}_0 \mid L) \ge 1 - \epsilon$.

*Bound $|\mathrm{fix}_R| \le d$.* Fix any $R \in \mathcal{C}_0$. If $|\mathrm{fix}_R| = 0$, then $|\mathrm{fix}_R| \le d$ holds trivially. Otherwise, let $L = R_1 \supset R_2 \supset \dots \supset R_\ell$ ($\ell \ge 2$) be the ancestor chain of `live` rectangles producing $R$ (so $R \subseteq R_\ell$ is labeled `dense` in round $\ell$, and $\mathrm{fix}_R = I_1 \sqcup \dots \sqcup I_{\ell-1}$ with $|I_j| \ge 1$, hence $\ell - 1 \le |\mathrm{fix}_R|$). At each live transition $R_j \to R_{j+1}$, when $R_{j+1}$ was carved out from the current remainder $R'_j \subseteq R_j$, we had $D(R'_j \mid R_j) > \delta$, $\Pr_{(D \mid R'_j)}[\mathbf{x}_{I_j} = \alpha_j] > 2^{-0.8 b |I_j|}$, and $\Pr_{(D \mid R'_j)}[\mathbf{y}_{I_j} = \beta_j \mid \mathbf{x}_{I_j} = \alpha_j] > \delta 2^{-b |I_j|}$, whence $D(R_{j+1} \mid R_j) > \delta^2 2^{-1.8 b |I_j|}$. At the final step where $R \subseteq R_\ell$ is labeled `dense`, step 2 guarantees $D(R \mid R_\ell) > \delta$. Multiplying over all steps and using $2(\ell - 1) + 1 \le 3|\mathrm{fix}_R|$ (since $|\mathrm{fix}_R| \ge 1$) and $\delta^3 \ge 2^{-0.07 b}$ (§1.2):
$$D(R) = D(L) \cdot D(R \mid R_\ell) \prod_{j=1}^{\ell-1} D(R_{j+1} \mid R_j) > 2^{-0.05 d b} \cdot \delta^{3 |\mathrm{fix}_R|} 2^{-1.8 b |\mathrm{fix}_R|} \ge 2^{-0.05 d b - 1.87 b |\mathrm{fix}_R|}.$$
On the other hand, let $Q := \{(x, y) : x_{\mathrm{fix}_R} = \alpha^*,\; y_{\mathrm{fix}_R} = \beta^*\} \supseteq R$, and let $z^*_{\mathrm{fix}_R} := G_{\mathrm{fix}_R}(\alpha^*, \beta^*)$. For any $z \in \{0,1\}^m$ agreeing with $z^*_{\mathrm{fix}_R}$, coordinate independence of $U_z$ gives
$$U_z(Q) = \prod_{i \in \mathrm{fix}_R} \frac{1}{|g_{\mathrm{IP}}^{-1}(z^*_i)|} \le \left(\frac{1}{2^{2b-1} - 2^{b-1}}\right)^{|\mathrm{fix}_R|} \le \left(4 \cdot 2^{-2b}\right)^{|\mathrm{fix}_R|} = 2^{-(2b - 2)|\mathrm{fix}_R|},$$
and $U_z(Q) = 0$ otherwise. Since $D = \sum_z \nu(z) U_z$ is a convex combination of $U_z$'s and $b \ge 600 \implies 2b - 2 \ge 1.95 b$, we get
$$2^{-0.05 d b - 1.87 b |\mathrm{fix}_R|} < D(R) \le D(Q) \le 2^{-1.95 b |\mathrm{fix}_R|}.$$
Comparing exponents yields $0.08 b |\mathrm{fix}_R| < 0.05 d b$, i.e., $|\mathrm{fix}_R| < \frac{5}{8} d \le d$. $\square$

**Lemma 4 (Harmonic Pruning Step).** *For every $R = X \times Y \in \mathcal{C}_0$ with $(0.8, D)$-dense free marginals on $F = \mathrm{free}_R$, there exists a subrectangle $R' = X' \times Y' \subseteq R$ (with $\mathrm{fix}_{R'} = \mathrm{fix}_R$) such that $D(R' \mid R) > 1 - \epsilon$ and the uniform distributions $U(X')$ and $U(Y')$ have $0.6$-dense marginals on $F$.*

*Proof.* If $F = \emptyset$, take $R' = R$ (vacuously $0.6$-dense on $\emptyset$ and $D(R' \mid R) = 1 > 1 - \epsilon$). Assume $F \neq \emptyset$. Let $D_X(x) := \Pr_{(\mathbf{x}, \mathbf{y}) \sim (D \mid R)}[\mathbf{x} = x]$ and order $X = \{x_1, \dots, x_M\}$ so that $D_X(x_1) \ge D_X(x_2) \ge \dots \ge D_X(x_M)$, where $M = |X| \le 2^{bm}$. Set $\theta := \frac{\epsilon}{2bm}$. Since $b m \ge 38400$ and $1 + bm \ln 2 \le bm$, the harmonic sum satisfies
$$\theta \sum_{j=1}^M \frac{1}{j} \le \theta (1 + \ln M) \le \theta (1 + bm \ln 2) \le \frac{\epsilon}{2bm} \cdot bm = \frac{\epsilon}{2} < 1 = \sum_{j=1}^M D_X(x_j).$$
Hence the set $\{j \in \{1, \dots, M\} : D_X(x_j) \ge \theta / j\}$ is nonempty. Let $k^*$ be its maximum element and set $X' := \{x_1, \dots, x_{k^*}\}$. Then:
1. $D_X(X \setminus X') = \sum_{j = k^* + 1}^M D_X(x_j) < \theta \sum_{j = k^* + 1}^M \frac{1}{j} \le \theta \sum_{j=1}^M \frac{1}{j} \le \frac{\epsilon}{2}$.
2. For every $x \in X'$, $D_X(x) \ge D_X(x_{k^*}) \ge \frac{\theta}{k^*} = \frac{\theta}{|X'|}$.
3. For every nonempty $I \subseteq F$ and $\alpha \in (\{0,1\}^b)^I$, since $D_X$ is $0.8$-dense on $F$,
   $$2^{-0.8 b |I|} \ge D_X\big(X'_{(\mathbf{x}_I = \alpha)}\big) \ge \big|X'_{(\mathbf{x}_I = \alpha)}\big| \cdot \frac{\theta}{|X'|} \implies \frac{\big|X'_{(\mathbf{x}_I = \alpha)}\big|}{|X'|} \le \frac{1}{\theta} 2^{-0.8 b |I|} = \frac{2bm}{\epsilon}\, 2^{-0.8 b |I|}.$$
   Since $b = 100 L_m$, $m \le 2^{L_m}$, $\epsilon = 2^{-L_m}$, and $L_m \ge 6$, we have $\frac{2bm}{\epsilon} \le 200 L_m 2^{2 L_m} < 2^{8 + 3 L_m} \le 2^{20 L_m} = 2^{0.2 b} \le 2^{0.2 b |I|}$, so $\Pr_{\mathbf{x} \sim U(X')}[\mathbf{x}_I = \alpha] \le 2^{-0.6 b |I|}$.

Applying the identical construction to the $Y$-marginal $D_Y$ yields $Y' \subseteq Y$ with $D_Y(Y \setminus Y') < \frac{\epsilon}{2}$ and $U(Y')$ having $0.6$-dense marginal on $F$. Setting $R' := X' \times Y' \subseteq R$, the union bound gives $D(R \setminus R' \mid R) \le D_X(X \setminus X') + D_Y(Y \setminus Y') < \epsilon$, i.e., $D(R' \mid R) > 1 - \epsilon$. $\square$

### 2.4 One-Copy Corruption Bound for $f_N$

**Proposition 5 (1-Copy Corruption Bound for $f_N$).** *For every $p \ge 4$ and every rectangle $Q \subseteq \{0,1\}^{bm} \times \{0,1\}^{bm}$,*
$$\tilde{\nu}_0(Q) \le 2\, \tilde{\nu}_1(Q) + 2^{-5 d L_m}.$$

*Proof.* If $\tilde{\nu}_0(Q) < 2^{-5 d L_m} = 2^{-db/20}$, the bound holds trivially. Otherwise, apply Lemma 3 and Lemma 4 to $D = \tilde{\nu}_0$ and $L = Q$ to obtain a pairwise disjoint family $\mathcal{C} = \{R' : R \in \mathcal{C}_0\}$ of subrectangles of $Q$ satisfying: (i) $\tilde{\nu}_0(\bigcup \mathcal{C}) > (1 - \epsilon)^2 \tilde{\nu}_0(Q)$; and (ii) by Corollary 2.1, each $R' \in \mathcal{C}$ has $\mathrm{acc}_{R'}(z) \in (1 \pm \epsilon_0) a_{R'} h_{R'}(z)$ for a conjunction $h_{R'}$ of width $|\mathrm{fix}_{R'}| \le d$. By Lemma 1, for each $R' \in \mathcal{C}$,
$$\tilde{\nu}_1(R') = \mathbb{E}_{z \sim \nu_1}[\mathrm{acc}_{R'}(z)] \ge (1 - \epsilon_0) a_{R'} \nu_1(h_{R'}) \ge \frac{7}{8}(1 - \epsilon_0) a_{R'} \nu_0(h_{R'}) \ge \frac{7}{8} \cdot \frac{1 - \epsilon_0}{1 + \epsilon_0}\,\tilde{\nu}_0(R').$$
Summing over the pairwise disjoint $R' \in \mathcal{C} \subseteq Q$,
$$\tilde{\nu}_1(Q) \ge \sum_{R' \in \mathcal{C}} \tilde{\nu}_1(R') \ge \frac{7}{8} \cdot \frac{1 - \epsilon_0}{1 + \epsilon_0} \cdot (1 - \epsilon)^2\, \tilde{\nu}_0(Q).$$
Since $\epsilon \le \frac{1}{64}$ and $\epsilon_0 = 3 \cdot 2^{-5 L_m} \le 3 \cdot 2^{-30}$, we have $\frac{7}{8} \cdot \frac{1 - \epsilon_0}{1 + \epsilon_0} \cdot (1 - \epsilon)^2 > \frac{1}{2}$, so $\tilde{\nu}_0(Q) \le 2\,\tilde{\nu}_1(Q)$. $\square$

---

## 3. Explicit Domain Circuit, FL-PCP Predicate, and Total Function $G_N$

Let $\mathcal{X}_0 = \mathcal{Y}_0 := \{0,1\}^{bm}$ and consider $k$ independent base instances $\mathbf{x} = (x^{(0)}, \dots, x^{(k-1)}) \in \mathcal{X}_0^k$, $\mathbf{y} = (y^{(0)}, \dots, y^{(k-1)}) \in \mathcal{Y}_0^k$. Define the $k$-copy promise indicator
$$D_{N,k}(\mathbf{x}, \mathbf{y}) := \bigwedge_{r=0}^{k-1} \big[(x^{(r)}, y^{(r)}) \in \mathrm{dom}(f_N)\big] \in \{0, 1\},$$
and the $k$-bit address
$$L(\mathbf{x}, \mathbf{y}) := \begin{cases} \big(f_N(x^{(0)}, y^{(0)}), \dots, f_N(x^{(k-1)}, y^{(k-1)})\big) \in \{0,1\}^k & \text{if } D_{N,k}(\mathbf{x}, \mathbf{y}) = 1, \\ 0^k & \text{if } D_{N,k}(\mathbf{x}, \mathbf{y}) = 0. \end{cases}$$

### 3.1 Explicit $\{\wedge, \oplus, \neg\}$ Circuit $C_{N,k}$ for $1 - D_{N,k}$

We construct an explicit fan-in-2 circuit $C_{N,k}(\mathbf{x}, \mathbf{y})$ over $\{\wedge, \oplus, \neg\}$ computing $1 - D_{N,k}(\mathbf{x}, \mathbf{y})$, in which every $\wedge$-gate is ordered topologically $1, \dots, q$:

- **For each copy $r \in [k]$:**
  1. *Inner-product gadgets ($Npb$ $\wedge$-gates):* For each $u \in [N]$ and $\ell \in [p]$, compute $z^{(r)}_{u,\ell} = \bigoplus_{t=0}^{b-1} (x^{(r)}_{u,\ell,t} \wedge y^{(r)}_{u,\ell,t})$.
  2. *Equality indicators ($N^2(p-1)$ $\wedge$-gates):* For each $u, v \in [N]$, compute $e^{(r)}_{u,v} = \bigwedge_{\ell=0}^{p-1} \tilde{z}^{(r)}_{u,v,\ell}$ where $\tilde{z}^{(r)}_{u,v,\ell}$ is $z^{(r)}_{u,\ell}$ if bit $\ell$ of $v$ is $1$ and $\neg z^{(r)}_{u,\ell}$ otherwise.
  3. *One-hot 3-state saturating preimage counter ($5N^2$ $\wedge$-gates):* For each $v \in [N]$, initialize $(a_0, a_1, a_2) := (1, 0, 0)$ and update over $u = 0, \dots, N-1$ with $e := e^{(r)}_{u,v}$:
     $$a'_0 := a_0 \wedge (\neg e), \qquad a'_1 := (a_1 \wedge (\neg e)) \oplus (a_0 \wedge e), \qquad a'_2 := (a_2 \wedge (\neg e)) \oplus (a_1 \wedge e).$$
     By induction on $u$, $(a_0, a_1, a_2)$ equals $(1,0,0), (0,1,0), (0,0,1)$, or $(0,0,0)$ according as the running preimage count $|\{u' \le u : g(u') = v\}|$ equals $0, 1, 2$, or $\ge 3$ (the two terms in $a'_1$ and $a'_2$ are mutually exclusive, so $\oplus = \lor$). Denote the final outputs by $(c^{(r)}_{v,0}, c^{(r)}_{v,1}, c^{(r)}_{v,2})$.
  4. *Single-copy promise ($2(N-1)$ $\wedge$-gates):* Compute $\mathrm{IsBij}^{(r)} := \bigwedge_{v=0}^{N-1} c^{(r)}_{v,1}$ and $\mathrm{Is2to1}^{(r)} := \bigwedge_{v=0}^{N-1} (c^{(r)}_{v,0} \oplus c^{(r)}_{v,2})$ (mutually exclusive). Since a function cannot be both $1$-to-$1$ and $2$-to-$1$, $D^{(r)} := \mathrm{IsBij}^{(r)} \oplus \mathrm{Is2to1}^{(r)}$ uses $0$ additional $\wedge$-gates.
- **Combining the $k$ copies ($k$ $\wedge$-gates):** Compute $D_{N,k} := \bigwedge_{r=0}^{k-1} D^{(r)}$ ($k-1$ $\wedge$-gates) and a final output $\wedge$-gate $q$ computing $(\neg D_{N,k}) \wedge 1 = 1 - D_{N,k}(\mathbf{x}, \mathbf{y})$.

The **exact** number of multiplication ($\wedge$) gates in $C_{N,k}$ is
$$q := k \big(N^2(p + 4) + N(pb + 2) - 1\big) = \Theta(N^2 \log^2 N) \ge 2.$$

### 3.2 Characteristic-2 Fully Linear PCP Predicate $V_{D_{N,k}}$

Following Boneh–Boyle–Corrigan-Gibbs–Gilboa–Ishai (*CRYPTO 2019*) and Gavinsky (`arXiv:2608.18784v2`, §5), work over the finite field $K := \mathbb{F}_{2^{s_N}}$ where
$$s_N := \lceil \log(2q) \rceil = \Theta(\log N), \qquad |K| = 2^{s_N} \ge 2q > 2q - 2 \ge q.$$
Fix $q$ distinct evaluation points $\tau_1, \dots, \tau_q \in K$ and an $\mathbb{F}_2$-basis of $K$ so that elements of $K$ are $s_N$-bit strings and field addition in $K$ is bitwise XOR. Over $K$, the Boolean gates $\wedge, \oplus, \neg$ act on $\{0,1\} \subset K$ as $uv$, $u + v$, and $1 + u$. Between multiplication gates $C_{N,k}$ uses only $\oplus$ and $\neg$, so the two inputs to multiplication gate $j \in \{1, \dots, q\}$ are fixed $\mathbb{F}_2$-affine forms
$$\alpha_j(\mathbf{x}, \mathbf{y}, w_1, \dots, w_{j-1}) = \alpha_j^{(0)} + \alpha_j^A(\mathbf{x}) + \alpha_j^B(\mathbf{y}) + \sum_{i < j} \alpha_{j,i} w_i,$$
$$\beta_j(\mathbf{x}, \mathbf{y}, w_1, \dots, w_{j-1}) = \beta_j^{(0)} + \beta_j^A(\mathbf{x}) + \beta_j^B(\mathbf{y}) + \sum_{i < j} \beta_{j,i} w_i.$$

Set $\ell_N := (2q - 1) s_N = \Theta(N^2 \log^3 N)$. Every certificate string $c \in \{0,1\}^{\ell_N}$ uniquely encodes the $2q - 1$ coefficients of a polynomial $p \in K[T]$ of degree at most $2q - 2$. Given $(\mathbf{x}, \mathbf{y}, c)$, define $a_j^p := \alpha_j(\mathbf{x}, \mathbf{y}, p(\tau_1), \dots, p(\tau_{j-1}))$ and $b_j^p := \beta_j(\mathbf{x}, \mathbf{y}, p(\tau_1), \dots, p(\tau_{j-1}))$ for $j \in \{1, \dots, q\}$, and let $f_p, g_p \in K[T]$ be the unique polynomials of degree at most $q - 1$ interpolating $f_p(\tau_j) = a_j^p$ and $g_p(\tau_j) = b_j^p$ for all $j \in \{1, \dots, q\}$ (explicitly, $f_p(T) = \sum_{j=1}^q a_j^p L_j(T)$ and $g_p(T) = \sum_{j=1}^q b_j^p L_j(T)$, where $L_j(T) = \prod_{i \neq j} \frac{T - \tau_i}{\tau_j - \tau_i}$). Define the deterministic predicate
$$V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c) = 1 \iff \big(p(T) \equiv f_p(T) g_p(T) \text{ in } K[T]\big) \;\land\; \big(p(\tau_q) = 0\big).$$

**Lemma 6 (FL-PCP Exactness, Refutability, and Additive Sharing).**
1. *Exactness & uniqueness:* If $D_{N,k}(\mathbf{x}, \mathbf{y}) = 1$, there is a unique certificate $c^*(\mathbf{x}, \mathbf{y}) \in \{0,1\}^{\ell_N}$ with $V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c^*(\mathbf{x}, \mathbf{y})) = 1$. If $D_{N,k}(\mathbf{x}, \mathbf{y}) = 0$, no $c \in \{0,1\}^{\ell_N}$ satisfies $V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c) = 1$.
2. *Pointwise $\mathsf{NP}$ refutation:* For every $(\mathbf{x}, \mathbf{y}, c)$,
   $$V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c) = 0 \iff \big(p(\tau_q) \neq 0\big) \;\lor\; \big(\exists\, t^* \in K : p(t^*) \neq f_p(t^*) g_p(t^*)\big).$$
3. *Additive linear sharing:* Whenever $c = c_A \oplus c_B$ ($c_A, c_B \in \{0,1\}^{\ell_N}$, encoding $p = p_A + p_B$ in $K[T]$), for every fixed $t \in K$ each of the four field values $p(t), f_p(t), g_p(t), p(\tau_q)$ decomposes as an Alice share (depending only on $(\mathbf{x}, c_A, t)$) plus a Bob share (depending only on $(\mathbf{y}, c_B, t)$).

*Proof.* (1) If $D_{N,k}(\mathbf{x}, \mathbf{y}) = 1$, let $a_j, b_j, w_j = a_j b_j \in \mathbb{F}_2 \subset K$ be the true gate values of $C_{N,k}(\mathbf{x}, \mathbf{y})$, let $f, g$ of degree $\le q - 1$ interpolate $(a_j), (b_j)$ at $(\tau_j)$, and set $p^* := f g$ ($\deg p^* \le 2q - 2$). Then $p^*(\tau_j) = a_j b_j = w_j$ for all $j$, so inductively $a_j^{p^*} = a_j$, $b_j^{p^*} = b_j$, $f_{p^*} = f$, $g_{p^*} = g$, $p^* \equiv f_{p^*} g_{p^*}$, and $p^*(\tau_q) = w_q = 1 - D_{N,k}(\mathbf{x}, \mathbf{y}) = 0$. Conversely, if ANY $p$ of degree $\le 2q - 2$ satisfies $p \equiv f_p g_p$ and $p(\tau_q) = 0$, induction on $j = 1, \dots, q$ shows $a_j^p = a_j$, $b_j^p = b_j$, and $p(\tau_j) = f_p(\tau_j) g_p(\tau_j) = a_j b_j = w_j$ for every $j$. Thus $f_p \equiv f$, $g_p \equiv g$, $p \equiv fg = p^*$ (uniqueness), and $0 = p(\tau_q) = w_q = 1 - D_{N,k}(\mathbf{x}, \mathbf{y})$, forcing $D_{N,k}(\mathbf{x}, \mathbf{y}) = 1$.

(2) Since $\deg(p - f_p g_p) \le 2q - 2 < |K|$, a nonzero polynomial $p - f_p g_p \in K[T]$ has at most $2q - 2$ roots in $K$, so $p \equiv f_p g_p \iff \forall t \in K,\; p(t) = f_p(t) g_p(t)$. Negating the definition of $V_{D_{N,k}}$ gives (2).

(3) In characteristic 2, bitwise XOR $c = c_A \oplus c_B$ is coefficientwise field addition $p = p_A + p_B$, so $p(t) = p_A(t) + p_B(t)$ and $p(\tau_q) = p_A(\tau_q) + p_B(\tau_q)$. Moreover, $a_j^p = a_j^A + a_j^B$ where $a_j^A := \alpha_j^{(0)} + \alpha_j^A(\mathbf{x}) + \sum_{i < j} \alpha_{j,i} p_A(\tau_i)$ and $a_j^B := \alpha_j^B(\mathbf{y}) + \sum_{i < j} \alpha_{j,i} p_B(\tau_i)$; hence $f_p(t) = \sum_{j=1}^q a_j^A L_j(t) + \sum_{j=1}^q a_j^B L_j(t)$, and identically for $g_p(t)$. $\square$

### 3.3 The Total Boolean Function $G_N$

Let $\Gamma := \{0,1\}^{1 + \ell_N}$. Alice receives $(\mathbf{x}, U)$ where $U = (U_j)_{j \in \{0,1\}^k} \in \Gamma^{2^k}$, and Bob receives $(\mathbf{y}, V)$ where $V = (V_j)_{j \in \{0,1\}^k} \in \Gamma^{2^k}$. For each drawer $j \in \{0,1\}^k$, write its XOR-shared contents as
$$U_j \oplus V_j = (o_j, c_j) \in \{0,1\} \times \{0,1\}^{\ell_N}, \qquad o_j = o_j^A \oplus o_j^B,\quad c_j = c_j^A \oplus c_j^B.$$
Define the total function $F_N(\mathbf{x}, U; \mathbf{y}, V) := o_{L(\mathbf{x},\mathbf{y})} \wedge V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c_{L(\mathbf{x},\mathbf{y})})$, and define our target **total** Boolean function as its complement:
$$G_N(\mathbf{x}, U; \mathbf{y}, V) := 1 - F_N(\mathbf{x}, U; \mathbf{y}, V) = \neg\big(o_{L(\mathbf{x},\mathbf{y})} \wedge V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c_{L(\mathbf{x},\mathbf{y})})\big).$$

The input length per party of $G_N$ is
$$M_N := k m b + 2^k (1 + \ell_N) = \Theta\big(\sqrt{N}\log N \cdot N^2 \log^3 N\big) = \Theta\big(N^{5/2} \log^4 N\big).$$
In particular, $N = \Theta\big(M_N^{2/5} / \log^{8/5} M_N\big)$ and $\log N = \Theta(\log M_N)$.

---

## 4. Polylogarithmic $\mathrm{AM}$ Upper Bound for $G_N$

**Theorem 2 (Polylogarithmic $\mathrm{AM}$ Protocol with Perfect Completeness).** *For every $p \ge 4$, the total Boolean function $G_N$ satisfies*
$$\mathrm{AM}_{1/64}(G_N) \le k + k \cdot \max\big(t(p + pb),\; 2p + 2pb\big) + 1 + 5 s_N = O\big(\log^3 M_N \cdot \log\log M_N\big),$$
*where $t := \lceil \log(64k) \rceil$. The protocol has completeness $1$ on every $1$-input, soundness error at most $1/64$ on every $0$-input, and uses a single nondeterministic message from Alice to Bob.*

*Proof.* Define the protocol $\Pi_{G_N}$ as follows:

1. **Public randomness (Arthur):** Sample $k \cdot t$ independent uniformly random target values $(y_{r,a})_{r \in [k],\, a \in [t]} \in [N]^{kt}$.
2. **Nondeterministic message (Alice $\to$ Bob):** Alice nondeterministically guesses and sends:
   - a candidate address $J = (J_0, \dots, J_{k-1}) \in \{0,1\}^k$ ($k$ bits);
   - for each $r \in [k]$:
     - if $J_r = 0$ (bijection proof): $t$ preimage indices $u_{r,1}, \dots, u_{r,t} \in [N]$ ($tp$ bits) together with Alice's $p$ inner-product input blocks $x^{(r)}_{u_{r,a}, 0}, \dots, x^{(r)}_{u_{r,a}, p-1} \in \{0,1\}^b$ for each $a \in [t]$ ($tpb$ bits);
     - if $J_r = 1$ (collision proof): two distinct indices $u_{r,1} \neq u_{r,2} \in [N]$ ($2p$ bits) together with Alice's $p$ input blocks at $u_{r,1}$ and $u_{r,2}$ ($2pb$ bits);
   - a 1-bit flag $\mathrm{flag} \in \{0,1\}$;
   - if $\mathrm{flag} = 0$: Alice's drawer bit $o_J^A \in \{0,1\}$ ($1$ bit);
   - if $\mathrm{flag} = 1$: a field point $t^* \in K$ ($s_N$ bits) together with Alice's four additive shares $(p_{J,A}(t^*), f_{J,A}(t^*), g_{J,A}(t^*), p_{J,A}(\tau_q)) \in K^4$ ($4 s_N$ bits) computed from $(\mathbf{x}, c_J^A, t^*)$ via Lemma 6(3).
   (Alice only transmits values consistent with her own input $(\mathbf{x}, U)$.)
3. **Deterministic verification (Bob):** Using his input $(\mathbf{y}, V)$ and Alice's message, Bob accepts iff **both**:
   - **(Check 1 — Coordinate checks):** For every $r \in [k]$:
     - if $J_r = 0$: for every $a \in [t]$, evaluating $g_{\mathrm{IP}}$ on Alice's sent blocks at $u_{r,a}$ and Bob's own blocks $y^{(r)}_{u_{r,a}, \ell}$ ($\ell \in [p]$) yields $g_{x^{(r)}, y^{(r)}}(u_{r,a}) = y_{r,a}$;
     - if $J_r = 1$: $u_{r,1} \neq u_{r,2}$ and evaluating $g_{\mathrm{IP}}$ on Alice's sent blocks and Bob's blocks yields $g_{x^{(r)}, y^{(r)}}(u_{r,1}) = g_{x^{(r)}, y^{(r)}}(u_{r,2})$.
   - **(Check 2 — Drawer refutation):**
     - if $\mathrm{flag} = 0$: $o_J^A \oplus o_J^B = 0$;
     - if $\mathrm{flag} = 1$: adding Bob's locally computed shares $(p_{J,B}(t^*), f_{J,B}(t^*), g_{J,B}(t^*), p_{J,B}(\tau_q))$ to Alice's four shares yields $(p_J(t^*), f_{p_J}(t^*), g_{p_J}(t^*), p_J(\tau_q))$ satisfying either $p_J(\tau_q) \neq 0$ or $p_J(t^*) \neq f_{p_J}(t^*) g_{p_J}(t^*)$.

*Communication cost.* The worst-case message length is at most $k + k \cdot \max(t(p + pb), 2p + 2pb) + 1 + 5 s_N$. Since $k = \Theta(\log N)$, $t = \lceil \log(64k) \rceil = \Theta(\log\log N)$, $p = \log N$, $b = \Theta(\log N)$, and $s_N = \Theta(\log N)$, this cost is $O(\log^3 N \cdot \log\log N) = O(\log^3 M_N \cdot \log\log M_N)$. (In the public-Merlin $\mathsf{BP}\cdot\mathsf{NP}$ model, Merlin additionally includes Bob's corresponding $y$-blocks and shares, at most doubling the proof length to $O(\log^3 M_N \log\log M_N)$, and Alice and Bob verify deterministically with zero communication.)

*Perfect completeness ($= 1$) on every $1$-input of $G_N$.* Fix any $(\mathbf{x}, U; \mathbf{y}, V) \in G_N^{-1}(1)$ and any realization of the public random targets $(y_{r,a})$. Define $J^* = (J^*_0, \dots, J^*_{k-1}) \in \{0,1\}^k$ by
$$J^*_r := \begin{cases} 0 & \text{if } g_{x^{(r)}, y^{(r)}} : [N] \to [N] \text{ is a bijection}, \\ 1 & \text{if } g_{x^{(r)}, y^{(r)}} : [N] \to [N] \text{ is not a bijection.} \end{cases}$$
- **Check 1 passes with probability $1$ for $J = J^*$:** Whenever $J^*_r = 0$, $g_{x^{(r)}, y^{(r)}}$ is a bijection, so every target $y_{r,a} \in [N]$ has a preimage $u_{r,a} \in [N]$. Whenever $J^*_r = 1$, $g_{x^{(r)}, y^{(r)}} : [N] \to [N]$ is not a bijection, so by the Pigeonhole Principle there exist distinct $u_{r,1} \neq u_{r,2} \in [N]$ with $g_{x^{(r)}, y^{(r)}}(u_{r,1}) = g_{x^{(r)}, y^{(r)}}(u_{r,2})$.
- **Check 2 passes with probability $1$ for $J = J^*$:**
  - *Subcase A ($D_{N,k}(\mathbf{x}, \mathbf{y}) = 1$):* Every coordinate $(x^{(r)}, y^{(r)})$ is either a bijection ($f_N = 0$) or $2$-to-$1$ ($f_N = 1$), so $J^* = L(\mathbf{x}, \mathbf{y})$. Since $G_N = 1$, either $o_{J^*} = 0$ (so $\mathrm{flag} = 0$ passes) or $V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c_{J^*}) = 0$ (so by Lemma 6(2), there exists $t^* \in K$ making $\mathrm{flag} = 1$ pass).
  - *Subcase B ($D_{N,k}(\mathbf{x}, \mathbf{y}) = 0$, off-promise):* By Lemma 6(1), **every** certificate in $\{0,1\}^{\ell_N}$ is invalid — in particular $V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c_{J^*}) = 0$. By Lemma 6(2), there exists $t^* \in K$ with $p_{J^*}(\tau_q) \neq 0$ or $p_{J^*}(t^*) \neq f_{p_{J^*}}(t^*) g_{p_{J^*}}(t^*)$, so $\mathrm{flag} = 1$ passes with probability $1$.

*Soundness ($\le 1/64$) on every $0$-input of $G_N$.* Fix any $(\mathbf{x}, U; \mathbf{y}, V) \in G_N^{-1}(0)$. By definition of $G_N$, we must have $D_{N,k}(\mathbf{x}, \mathbf{y}) = 1$, $o_L = 1$, and $V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c_L) = 1$, where $L = (f_N(x^{(0)}, y^{(0)}), \dots, f_N(x^{(k-1)}, y^{(k-1)}))$. Consider any guess by Alice:
- If $J = L$: $\mathrm{flag} = 0$ always rejects because $o_L = 1$, and $\mathrm{flag} = 1$ always rejects because $V_{D_{N,k}}(\mathbf{x}, \mathbf{y}; c_L) = 1$ implies $p_L(\tau_q) = 0$ and $p_L(t^*) = f_{p_L}(t^*) g_{p_L}(t^*)$ for every $t^* \in K$.
- If $J \neq L$: pick a coordinate $r \in [k]$ with $J_r \neq L_r$.
  - If $L_r = 0$ and $J_r = 1$: $g_{x^{(r)}, y^{(r)}}$ is a bijection, so no $u_1 \neq u_2$ with $g(u_1) = g(u_2)$ exists; Check 1 always rejects.
  - If $L_r = 1$ and $J_r = 0$: $g_{x^{(r)}, y^{(r)}}$ is $2$-to-$1$, so $|\mathrm{Im}(g_{x^{(r)}, y^{(r)}})| = N/2$. Check 1 can pass on coordinate $r$ only if the bad event $E_r := \{\forall a \in [t],\; y_{r,a} \in \mathrm{Im}(g_{x^{(r)}, y^{(r)}})\}$ occurs, which has probability $(1/2)^t = 2^{-t} \le \frac{1}{64k}$.

Hence an accepting guess exists only if $\bigcup_{r : L_r = 1} E_r$ occurs. By the union bound,
$$\Pr[\exists\text{ accepting guess}] \le \sum_{r : L_r = 1} \Pr[E_r] \le k \cdot \frac{1}{64k} = \frac{1}{64}. \qquad \square$$

---

## 5. Polynomial Lower Bounds on $\mathrm{bound}^{(1)}(G_N)$, $UT^{(1)}_{s,2s}(G_N)$, $\mathrm{SBP}(G_N)$, and $\mathrm{MA}(G_N)$

### 5.1 Multi-Copy Hybrid Bound and Pinsker's Inequality

For each $z = (z_0, \dots, z_{k-1}) \in \{0,1\}^k$, define the product distribution $\nu_z := \bigotimes_{r=0}^{k-1} \tilde{\nu}_{z_r}$ on $\mathcal{X}_0^k \times \mathcal{Y}_0^k$. Note that $\nu_z$ is strictly supported on $D_{N,k}^{-1}(1) \cap L^{-1}(z)$.

**Lemma 7 ($k$-Copy Hybrid Corruption Bound).** *For every $z \in \{0,1\}^k$ and every functions $f : \mathcal{X}_0^k \to [0,1]$ and $g : \mathcal{Y}_0^k \to [0,1]$,*
$$\mathbb{E}_{\nu_{0^k}}[f(\mathbf{X}) g(\mathbf{Y})] \le 2^k\, \mathbb{E}_{\nu_z}[f(\mathbf{X}) g(\mathbf{Y})] + 2^k \cdot 2^{-5 d L_m}.$$

*Proof.* First, for a single copy and any $f_0 : \mathcal{X}_0 \to [0,1]$, $g_0 : \mathcal{Y}_0 \to [0,1]$, writing $f_0(x) = \int_0^1 \mathbf{1}[f_0(x) \ge s]\,ds$ and $g_0(y) = \int_0^1 \mathbf{1}[g_0(y) \ge t]\,dt$, Fubini's theorem and Proposition 5 give
$$\mathbb{E}_{\tilde{\nu}_0}[f_0(X) g_0(Y)] = \int_0^1 \int_0^1 \tilde{\nu}_0\big(\{f_0 \ge s\} \times \{g_0 \ge t\}\big)\,ds\,dt \le 2\,\mathbb{E}_{\tilde{\nu}_1}[f_0(X) g_0(Y)] + 2^{-5 d L_m}.$$
Now change $0^k$ to $z$ one coordinate at a time along the $|z|$ positions where $z_r = 1$. At each step changing coordinate $r$ from $0$ to $1$, conditioning on all other coordinates $(\mathbf{x}_{-r}, \mathbf{y}_{-r})$, applying the 1-copy inequality, and averaging over $(\mathbf{x}_{-r}, \mathbf{y}_{-r})$ multiplies the expectation by $2$ and adds $2^{-5 d L_m}$. After $|z| \le k$ steps:
$$\mathbb{E}_{\nu_{0^k}}[f g] \le 2^{|z|}\,\mathbb{E}_{\nu_z}[f g] + 2^{-5 d L_m} \sum_{j=0}^{|z|-1} 2^j \le 2^k\,\mathbb{E}_{\nu_z}[f g] + 2^k \cdot 2^{-5 d L_m}. \qquad \square$$

**Lemma 8 (Pinsker's Inequality — Self-Contained).** *For any two probability distributions $P, Q$ on a finite set $\Gamma$ with $Q(u) > 0$ for all $u \in \Gamma$, letting $\Delta(P, Q) := \frac{1}{2}\sum_{u \in \Gamma} |P(u) - Q(u)|$ and $D_{\mathrm{KL}}(P \| Q) := \sum_{u \in \Gamma} P(u) \log\frac{P(u)}{Q(u)}$ (in bits, with $0 \log 0 := 0$),*
$$\Delta(P, Q)^2 \le \frac{\ln 2}{2}\, D_{\mathrm{KL}}(P \| Q).$$

*Proof.* Set $A := \{u \in \Gamma : P(u) \ge Q(u)\}$, $a := P(A)$, $b := Q(A)$, so $\Delta(P, Q) = a - b \ge 0$. Since $Q(u) > 0$ for every $u \in \Gamma$, if $b = 0$ then $A = \emptyset$ and $a = 0$; if $b = 1$ then $A = \Gamma$ and $a = 1$; in both cases $\Delta(P, Q) = 0$ and the bound holds trivially. Assume therefore $0 < b \le a \le 1$ and $b < 1$. By the log-sum inequality applied separately to $A$ and $\Gamma \setminus A$, $(\ln 2) D_{\mathrm{KL}}(P \| Q) \ge a \ln\frac{a}{b} + (1 - a)\ln\frac{1 - a}{1 - b}$ (where $0 \ln 0 := 0$). Fixing $a \in (0, 1]$, define $\phi(b) := a \ln\frac{a}{b} + (1 - a)\ln\frac{1 - a}{1 - b} - 2(a - b)^2$ for $b \in (0, a]$ (with $b < 1$, and $\phi(1) := 0$ by continuity when $a = 1$). For every $b \in (0, a)$:
- if $a < 1$, then $\phi'(b) = -\frac{a}{b} + \frac{1 - a}{1 - b} + 4(a - b) = -(a - b)\left(\frac{1}{b(1 - b)} - 4\right) \le 0$ since $b(1 - b) \le \frac{1}{4}$;
- if $a = 1$, then $\phi(b) = -\ln b - 2(1 - b)^2$ and $\phi'(b) = -\frac{1}{b} + 4(1 - b) = -\frac{(1 - 2b)^2}{b} \le 0$.

Hence $\phi$ is nonincreasing on $(0, a]$, so $\phi(b) \ge \phi(a) = 0$ for all $0 < b \le a \le 1$ ($b < 1$). $\square$

### 5.2 Cheat-Sheet Corruption Bound for $G_N$

Define two distributions $\Lambda_0$ (strictly supported on $G_N^{-1}(1) = F_N^{-1}(0)$) and $\Lambda_1$ (strictly supported on $G_N^{-1}(0) = F_N^{-1}(1)$) on $(\mathcal{X}_0^k \times \Gamma^{2^k}) \times (\mathcal{Y}_0^k \times \Gamma^{2^k})$:

- **$\Lambda_{\mathrm{unif}}$ and $\Lambda_0$:** Under $\Lambda_{\mathrm{unif}}$, draw $(\mathbf{X}, \mathbf{Y}) \sim \nu_{0^k}$ and draw $(U, V) \in \Gamma^{2^k} \times \Gamma^{2^k}$ independently and uniformly. Since $L(\mathbf{X}, \mathbf{Y}) = 0^k$, we have $\Pr_{\Lambda_{\mathrm{unif}}}[F_N = 1] = \Pr[U_{0^k} \oplus V_{0^k} = (1, c^*(\mathbf{X}, \mathbf{Y}))] = |\Gamma|^{-1} = 2^{-(1 + \ell_N)} \le \frac{1}{2}$. Define $\Lambda_0 := (\Lambda_{\mathrm{unif}} \mid F_N = 0)$. Then $\mathrm{supp}(\Lambda_0) \subseteq G_N^{-1}(1)$ and for every event $R$,
  $$\Lambda_0(R) = \frac{\Lambda_{\mathrm{unif}}(R \cap F_N^{-1}(0))}{1 - 2^{-(1+\ell_N)}} \le 2\,\Lambda_{\mathrm{unif}}(R).$$
- **$\Lambda_1$:** Draw $Z \in \{0,1\}^k$ uniformly at random; draw $(\mathbf{X}, \mathbf{Y}) \sim \nu_Z$ (so $D_{N,k}(\mathbf{X}, \mathbf{Y}) = 1$ and $L(\mathbf{X}, \mathbf{Y}) = Z$); draw all drawers $(U_j, V_j)$ for $j \neq Z$ independently and uniformly in $\Gamma \times \Gamma$; and draw $U_Z \in \Gamma$ uniformly and set $V_Z := U_Z \oplus w^*(\mathbf{X}, \mathbf{Y})$, where $w^*(\mathbf{x}, \mathbf{y}) := (1, c^*(\mathbf{x}, \mathbf{y})) \in \Gamma$. By Lemma 6(1), $\mathrm{supp}(\Lambda_1) \subseteq F_N^{-1}(1) = G_N^{-1}(0)$.

**Lemma 9 (Cheat-Sheet Corruption Bound for $G_N$).** *For every $p \ge 4$ and every rectangle $R = \mathcal{A} \times \mathcal{B}$ in the input space of $G_N$,*
$$\Lambda_0(R) \le A_N\, \Lambda_1(R) + \eta_N,$$
*where $A_N := 32 \cdot 2^k = \Theta(\sqrt{N} \log N)$ and $\eta_N := 4 \cdot 2^k \cdot 2^{-5 d L_m} + 4 \cdot 2^{-\tau} \le 2^{-2.5 d L_m} = 2^{-\Omega(\sqrt{N} \log N)}$.*

*Proof.* Fix any rectangle $R = \mathcal{A} \times \mathcal{B}$. For $\mathbf{x} \in \mathcal{X}_0^k$ and $\mathbf{y} \in \mathcal{Y}_0^k$, define the table densities
$$f(\mathbf{x}) := \Pr_{U \sim U(\Gamma^{2^k})}[(\mathbf{x}, U) \in \mathcal{A}] \in [0, 1], \qquad g(\mathbf{y}) := \Pr_{V \sim U(\Gamma^{2^k})}[(\mathbf{y}, V) \in \mathcal{B}] \in [0, 1],$$
and their truncations at $2^{-\tau}$ (where $\tau = \lfloor 2^k / 100 \rfloor \ge 5 d L_m \ge 60$):
$$\tilde{f}(\mathbf{x}) := f(\mathbf{x})\,\mathbf{1}[f(\mathbf{x}) \ge 2^{-\tau}], \qquad \tilde{g}(\mathbf{y}) := g(\mathbf{y})\,\mathbf{1}[g(\mathbf{y}) \ge 2^{-\tau}].$$
Since $f(\mathbf{x}) g(\mathbf{y}) - \tilde{f}(\mathbf{x})\tilde{g}(\mathbf{y}) \le 2 \cdot 2^{-\tau}$ pointwise,
$$\Lambda_{\mathrm{unif}}(R) = \mathbb{E}_{\nu_{0^k}}[f(\mathbf{X}) g(\mathbf{Y})] \le \mathbb{E}_{\nu_{0^k}}[\tilde{f}(\mathbf{X})\tilde{g}(\mathbf{Y})] + 2 \cdot 2^{-\tau}. \tag{1}$$

For each $\mathbf{x}$ with $f(\mathbf{x}) > 0$, let $U^{(\mathbf{x})}$ be uniform on $\{U \in \Gamma^{2^k} : (\mathbf{x}, U) \in \mathcal{A}\}$ and let $P_{\mathbf{x}, j}$ be the marginal of its $j$-th drawer $U^{(\mathbf{x})}_j$ on $\Gamma$; similarly define $Q_{\mathbf{y}, j}$ for each $\mathbf{y}$ with $g(\mathbf{y}) > 0$. Whenever $f(\mathbf{x}) \ge 2^{-\tau}$, subadditivity of Shannon entropy and Lemma 8 (with $Q = U_\Gamma$, positive everywhere) give
$$\sum_{j \in \{0,1\}^k} \Delta(P_{\mathbf{x}, j}, U_\Gamma)^2 \le \frac{\ln 2}{2} \sum_{j \in \{0,1\}^k} \big(\log|\Gamma| - H(U^{(\mathbf{x})}_j)\big) \le \frac{\ln 2}{2}\big(2^k \log|\Gamma| - H(U^{(\mathbf{x})})\big) = \frac{\ln 2}{2} \log\frac{1}{f(\mathbf{x})} \le \frac{\ln 2}{2}\,\tau.$$
Define $\mathrm{Good}_A(\mathbf{x}) := \{j \in \{0,1\}^k : \Delta(P_{\mathbf{x}, j}, U_\Gamma) \le \frac{1}{8}\}$ and $\mathrm{Good}_B(\mathbf{y}) := \{j \in \{0,1\}^k : \Delta(Q_{\mathbf{y}, j}, U_\Gamma) \le \frac{1}{8}\}$. By Markov's inequality, for every $\mathbf{x}$ with $\tilde{f}(\mathbf{x}) > 0$,
$$\big|\{0,1\}^k \setminus \mathrm{Good}_A(\mathbf{x})\big| \le 64 \cdot \frac{\ln 2}{2}\,\tau = 32(\ln 2)\tau < 23 \cdot \frac{2^k}{100} < \frac{1}{4}\cdot 2^k,$$
and identically $|\{0,1\}^k \setminus \mathrm{Good}_B(\mathbf{y})| < \frac{1}{4}\cdot 2^k$ whenever $\tilde{g}(\mathbf{y}) > 0$. Setting $\tilde{f}_z(\mathbf{x}) := \tilde{f}(\mathbf{x})\,\mathbf{1}[z \in \mathrm{Good}_A(\mathbf{x})]$ and $\tilde{g}_z(\mathbf{y}) := \tilde{g}(\mathbf{y})\,\mathbf{1}[z \in \mathrm{Good}_B(\mathbf{y})]$, every pair $(\mathbf{x}, \mathbf{y})$ with $\tilde{f}(\mathbf{x})\tilde{g}(\mathbf{y}) > 0$ satisfies $|\mathrm{Good}_A(\mathbf{x}) \cap \mathrm{Good}_B(\mathbf{y})| > \frac{1}{2}\cdot 2^k$, and hence
$$\tilde{f}(\mathbf{x})\tilde{g}(\mathbf{y}) \le \frac{2}{2^k} \sum_{z \in \{0,1\}^k} \tilde{f}_z(\mathbf{x})\tilde{g}_z(\mathbf{y}).$$
Taking expectation under $\nu_{0^k}$ and applying Lemma 7 to each pair $(\tilde{f}_z, \tilde{g}_z)$:
$$\mathbb{E}_{\nu_{0^k}}[\tilde{f}(\mathbf{X})\tilde{g}(\mathbf{Y})] \le \frac{2}{2^k} \sum_{z \in \{0,1\}^k} \mathbb{E}_{\nu_{0^k}}[\tilde{f}_z(\mathbf{X})\tilde{g}_z(\mathbf{Y})] \le 2 \cdot 2^k \left(\frac{1}{2^k} \sum_{z \in \{0,1\}^k} \mathbb{E}_{\nu_z}[\tilde{f}_z(\mathbf{X})\tilde{g}_z(\mathbf{Y})]\right) + 2 \cdot 2^k \cdot 2^{-5 d L_m}. \tag{2}$$

Now compute $\Lambda_1(R)$ directly. Fix $z \in \{0,1\}^k$ and $(\mathbf{x}, \mathbf{y}) \in \mathrm{supp}(\nu_z)$, and abbreviate $w^* := w^*(\mathbf{x}, \mathbf{y})$. When $f(\mathbf{x}) > 0$, for every $u \in \Gamma$ we have $\Pr_{U_{-z}}[(\mathbf{x}, (u, U_{-z})) \in \mathcal{A}] = |\Gamma| f(\mathbf{x}) P_{\mathbf{x}, z}(u)$, and identically for $V_{-z}$ when $g(\mathbf{y}) > 0$. Therefore, conditioned on $(Z, \mathbf{X}, \mathbf{Y}) = (z, \mathbf{x}, \mathbf{y})$ under $\Lambda_1$,
$$\Pr_{\Lambda_1}[(\mathbf{x}, U) \in \mathcal{A} \land (\mathbf{y}, V) \in \mathcal{B} \mid z, \mathbf{x}, \mathbf{y}] = \frac{1}{|\Gamma|} \sum_{u \in \Gamma} \big(|\Gamma| f(\mathbf{x}) P_{\mathbf{x}, z}(u)\big)\big(|\Gamma| g(\mathbf{y}) Q_{\mathbf{y}, z}(u \oplus w^*)\big) = f(\mathbf{x}) g(\mathbf{y})\, \kappa_z(\mathbf{x}, \mathbf{y}),$$
where $\kappa_z(\mathbf{x}, \mathbf{y}) := |\Gamma| \sum_{u \in \Gamma} P_{\mathbf{x}, z}(u) Q_{\mathbf{y}, z}(u \oplus w^*)$. Whenever $\tilde{f}_z(\mathbf{x})\tilde{g}_z(\mathbf{y}) > 0$, we have $\Delta(P_{\mathbf{x}, z}, U_\Gamma) \le \frac{1}{8}$ and $\Delta(Q_{\mathbf{y}, z}, U_\Gamma) \le \frac{1}{8}$. Letting $S_P := \{u \in \Gamma : P_{\mathbf{x}, z}(u) \ge \frac{1}{2|\Gamma|}\}$ and $S_Q := \{u \in \Gamma : Q_{\mathbf{y}, z}(u \oplus w^*) \ge \frac{1}{2|\Gamma|}\}$, we have
$$\frac{|\Gamma \setminus S_P|}{2|\Gamma|} \le \sum_{u \notin S_P} \left(\frac{1}{|\Gamma|} - P_{\mathbf{x}, z}(u)\right) \le \Delta(P_{\mathbf{x}, z}, U_\Gamma) \le \frac{1}{8} \implies |\Gamma \setminus S_P| \le \frac{1}{4}|\Gamma|,$$
and similarly $|\Gamma \setminus S_Q| \le \frac{1}{4}|\Gamma|$. Hence $|S_P \cap S_Q| \ge \frac{1}{2}|\Gamma|$, so
$$\kappa_z(\mathbf{x}, \mathbf{y}) \ge |\Gamma| \cdot |S_P \cap S_Q| \cdot \frac{1}{4|\Gamma|^2} \ge \frac{1}{8}.$$
Consequently $f(\mathbf{x}) g(\mathbf{y}) \kappa_z(\mathbf{x}, \mathbf{y}) \ge \frac{1}{8} \tilde{f}_z(\mathbf{x}) \tilde{g}_z(\mathbf{y})$ everywhere, so
$$\Lambda_1(R) \ge \frac{1}{8} \cdot \frac{1}{2^k} \sum_{z \in \{0,1\}^k} \mathbb{E}_{\nu_z}[\tilde{f}_z(\mathbf{X})\tilde{g}_z(\mathbf{Y})]. \tag{3}$$

Combining $\Lambda_0(R) \le 2\,\Lambda_{\mathrm{unif}}(R)$ with (1), (2), and (3) yields
$$\Lambda_0(R) \le 32 \cdot 2^k\, \Lambda_1(R) + 4 \cdot 2^k \cdot 2^{-5 d L_m} + 4 \cdot 2^{-\tau} = A_N\,\Lambda_1(R) + \eta_N.$$
Finally, since $\tau \ge 5 d L_m$ and $k + 3 \le 2.5 d L_m$ (§1.2), we have $\eta_N \le (4 \cdot 2^k + 4) 2^{-5 d L_m} \le 2^{k + 3 - 5 d L_m} \le 2^{-2.5 d L_m}$. $\square$

### 5.3 Lower Bounds on $UT^{(1)}_{s,2s}(G_N)$, $\mathrm{SBP}(G_N)$, $\mathrm{bound}^{(1)}(G_N)$, and $\mathrm{MA}(G_N)$

**Theorem 3 (Lower Bound on $UT^{(1)}_{s,2s}(G_N)$ and $\mathrm{SBP}(G_N)$).** *For every $p \ge 4$ and every integer $s \ge 1$,*
$$UT^{(1)}_{s,2s}(G_N) \ge \frac{2.5 d L_m}{\lceil \log(2 A_N) \rceil} = \Omega(\sqrt{N}) = \Omega\!\left(\frac{M_N^{1/5}}{\log^{4/5} M_N}\right), \qquad \mathrm{SBP}(G_N) \ge \frac{2.5 d L_m - 1}{\lceil \log(2 A_N) \rceil} = \Omega\!\left(\frac{M_N^{1/5}}{\log^{4/5} M_N}\right).$$

*Proof.* *(Uniform threshold cover.)* Let $\mathcal{R}$ be any one-sided $(s, 2s)$-uniform threshold cover for $G_N$ of size $P = |\mathcal{R}|$. Set $\ell := \lceil \log(2 A_N) \rceil = \Theta(\log N)$ so $2^\ell \ge 2 A_N$, and form the $\ell$-fold intersection multiset $\mathcal{R}^{(\ell)} := \{R_1 \cap \dots \cap R_\ell : (R_1, \dots, R_\ell) \in \mathcal{R}^\ell\}$ of $P^\ell$ rectangles. Every $1$-input of $G_N$ lies in at least $(2s)^\ell \ge 2 A_N s^\ell$ rectangles of $\mathcal{R}^{(\ell)}$, while every $0$-input lies in at most $s^\ell$ rectangles. Summing Lemma 9 over all $R \in \mathcal{R}^{(\ell)}$:
$$2 A_N s^\ell \le \sum_{R \in \mathcal{R}^{(\ell)}} \Lambda_0(R) \le A_N \sum_{R \in \mathcal{R}^{(\ell)}} \Lambda_1(R) + P^\ell \eta_N \le A_N s^\ell + P^\ell \eta_N.$$
Hence $P^\ell \ge \frac{A_N s^\ell}{\eta_N} \ge \frac{1}{\eta_N} \ge 2^{2.5 d L_m}$, so $UT^{(1)}_{s,2s}(G_N) = \lceil \log P \rceil \ge \frac{2.5 d L_m}{\ell}$. Since $d = \Theta(\sqrt{N})$, $L_m = \Theta(\log N)$, and $\ell = \Theta(\log N)$, this is $\Omega(\sqrt{N}) = \Omega(M_N^{1/5} / \log^{4/5} M_N)$.

*($\mathrm{SBP}$.)* Given an $\mathrm{SBP}$ protocol $\Pi$ for $G_N$ with communication $c$ and threshold $\alpha \in (0, 1]$, repeat $\Pi$ independently $\ell = \lceil \log(2 A_N) \rceil$ times and accept iff all $\ell$ runs accept. The amplified protocol has communication $\ell c$, accepts every $1$-input with probability $\ge \alpha^\ell$, and accepts every $0$-input with probability $\le (\alpha/2)^\ell \le \frac{\alpha^\ell}{2 A_N}$. For each fixed random string, the accepting transcripts partition into at most $2^{\ell c}$ disjoint rectangles; summing Lemma 9 over them and averaging over the public coins yields
$$\alpha^\ell \le A_N \cdot \frac{\alpha^\ell}{2 A_N} + 2^{\ell c} \eta_N \implies \frac{1}{2} \alpha^\ell \le 2^{\ell c} \eta_N \implies \ell\big(c + \log(1/\alpha)\big) \ge \log\frac{1}{2\eta_N} \ge 2.5 d L_m - 1. \qquad \square$$

**Theorem 4 (Lower Bound on $\mathrm{bound}^{(1)}(G_N)$).** *For every $p \ge 4$,*
$$\mathrm{bound}^{(1)}(G_N) = \mathrm{bound}^{(1)}_{1/4}(G_N) \ge \frac{2.5 d L_m - 1}{\lceil \log_3(2 A_N) \rceil} = \Omega(\sqrt{N}) = \Omega\!\left(\frac{M_N^{1/5}}{\log^{4/5} M_N}\right).$$

*Proof.* Set $\mu := \frac{1}{2}\Lambda_0 + \frac{1}{2}\Lambda_1$, which is strictly balanced for $G_N$, and write $\kappa := \mathrm{bound}^{(1)}_{1/4}(G_N)$. We prove by induction on $t \ge 1$ that there exists a rectangle $R_t$ such that
$$\mu(G_N^{-1}(1) \cap R_t) \ge \frac{3}{4}\, 2^{-t \kappa} \qquad \text{and} \qquad \mu(G_N^{-1}(0) \cap R_t) \le 3^{-t}\,\mu(G_N^{-1}(1) \cap R_t). \tag{4}$$
- *Base case ($t = 1$):* By definition of $\kappa = \mathrm{bound}^{(1)}_{1/4}(G_N)$, there exists a rectangle $R_1$ with $\mu(R_1) \ge 2^{-\kappa}$ and $\mathrm{err}(R_1, \mu, 1) \le \frac{1}{4}$. Thus $\mu(G_N^{-1}(1) \cap R_1) \ge \frac{3}{4} \mu(R_1) \ge \frac{3}{4} 2^{-\kappa}$ and $\mu(G_N^{-1}(0) \cap R_1) \le \frac{1}{4}\mu(R_1) \le \frac{1}{3}\mu(G_N^{-1}(1) \cap R_1)$.
- *Inductive step ($t \to t + 1$):* Given $R_t$ satisfying (4), write $Q_0 := \mu(G_N^{-1}(0) \cap R_t)$ and $Q_1 := \mu(G_N^{-1}(1) \cap R_t) > 0$. If $Q_0 = 0$, simply set $R_{t+1} := R_t$ (both inequalities in (4) strengthen). Otherwise $Q_0 > 0$, so we may define a strictly balanced distribution $\mu_t$ supported on $R_t$ by setting $\mu_t(u) := \frac{1}{2 Q_0}\mu(u)$ on $G_N^{-1}(0) \cap R_t$, $\mu_t(u) := \frac{1}{2 Q_1}\mu(u)$ on $G_N^{-1}(1) \cap R_t$, and $\mu_t(u) := 0$ outside $R_t$. By definition of $\kappa$, there is a rectangle $R' \subseteq \{0,1\}^{M_N} \times \{0,1\}^{M_N}$ with $s := \mu_t(R') \ge 2^{-\kappa}$ and $\mathrm{err}(R', \mu_t, 1) \le \frac{1}{4}$. Set $R_{t+1} := R' \cap R_t$ (still a rectangle, with the same $\mu_t$-measure on both classes). Then:
  $$\mu(G_N^{-1}(0) \cap R_{t+1}) = 2 Q_0 \cdot \mu_t(G_N^{-1}(0) \cap R') \le 2 Q_0 \cdot \frac{1}{4} s = \frac{1}{2} s Q_0,$$
  $$\mu(G_N^{-1}(1) \cap R_{t+1}) = 2 Q_1 \cdot \mu_t(G_N^{-1}(1) \cap R') \ge 2 Q_1 \cdot \frac{3}{4} s = \frac{3}{2} s Q_1 \ge 2^{-\kappa} Q_1 \ge \frac{3}{4}\, 2^{-(t+1)\kappa},$$
  and $\frac{\mu(G_N^{-1}(0) \cap R_{t+1})}{\mu(G_N^{-1}(1) \cap R_{t+1})} \le \frac{\frac{1}{2} s Q_0}{\frac{3}{2} s Q_1} = \frac{1}{3} \frac{Q_0}{Q_1} \le 3^{-(t+1)}$, completing the induction.

Now choose $t := \lceil \log_3(2 A_N) \rceil = \Theta(\log N)$ so $3^{-t} \le \frac{1}{2 A_N}$. Since $\Lambda_0(R_t) = 2\mu(G_N^{-1}(1) \cap R_t)$ and $\Lambda_1(R_t) = 2\mu(G_N^{-1}(0) \cap R_t)$, (4) gives $\Lambda_1(R_t) \le \frac{1}{2 A_N} \Lambda_0(R_t)$ and $\Lambda_0(R_t) \ge \frac{3}{2} 2^{-t\kappa}$. Plugging into Lemma 9:
$$\Lambda_0(R_t) \le A_N \cdot \frac{1}{2 A_N}\Lambda_0(R_t) + \eta_N \implies \frac{3}{2}\, 2^{-t\kappa} \le \Lambda_0(R_t) \le 2\eta_N \implies t\kappa \ge \log\frac{3}{4\eta_N} \ge 2.5 d L_m - 1.$$
Dividing by $t = \lceil \log_3(2 A_N) \rceil = \Theta(\log N)$ gives $\mathrm{bound}^{(1)}(G_N) = \Omega(\sqrt{N}) = \Omega(M_N^{1/5} / \log^{4/5} M_N)$. $\square$

**Theorem 5 (Lower Bound on $\mathrm{MA}(G_N)$).** *For every $p \ge 4$,*
$$\mathrm{MA}(G_N) = \mathrm{MA}_{1/4}(G_N) = \Omega\!\left(N^{1/4}\sqrt{\log N}\right) = \Omega\!\left(M_N^{1/10} \log^{1/10} M_N\right).$$

*Proof.* Consider any $\mathrm{MA}$ protocol for $G_N$ with error at most $1/4$, maximum proof length $a$, verifier communication $q_{\mathrm{v}}$, and total cost $c := a + q_{\mathrm{v}} \ge 1$. Appending $1$ bit if needed so that the verifier's final bit announces its output (cost $q_{\mathrm{v}} + 1$), repeat the randomized verifier independently $r := 2\lceil 4\ln(16 A_N \cdot 2^a) \rceil + 1$ times (using the same proof) and output the majority vote. By Hoeffding's inequality for a bias of $1/4$, the amplified verifier has completeness and soundness error at most $\varepsilon := e^{-2(1/4)^2 r} = e^{-r/8} \le \frac{2^{-a-1}}{8 A_N}$, and worst-case communication $q' := r(q_{\mathrm{v}} + 1) = O\big((q_{\mathrm{v}} + 1)(a + \log A_N)\big)$ whose transcript determines the output bit.

For each $1$-input of $G_N$, fix a witnessing proof $w \in \{0,1\}^{\le a}$. Since $\Lambda_0$ is supported on $G_N^{-1}(1)$ and there are $\sum_{j=0}^a 2^j < 2^{a+1}$ proofs of length at most $a$, by averaging some fixed proof $w^*$ witnesses a subset of $G_N^{-1}(1)$ of $\Lambda_0$-mass at least $2^{-a-1}$. Fixing $w^*$, the amplified verifier accepts with probability at least $(1 - \varepsilon) 2^{-a-1}$ under $\Lambda_0$, and with probability at most $\varepsilon$ under $\Lambda_1$. For each choice of public coins, the accepting transcripts partition the input space into at most $2^{q'}$ disjoint rectangles. Summing Lemma 9 over those rectangles and averaging over the public coins gives
$$(1 - \varepsilon) 2^{-a-1} \le A_N \varepsilon + 2^{q'} \eta_N.$$
Since $\varepsilon \le \frac{1}{8}$ (as $A_N \ge 32$) and $A_N \varepsilon \le \frac{1}{8} 2^{-a-1}$, we obtain $\frac{3}{4} 2^{-a-1} \le 2^{q'} \eta_N$, whence
$$a + 1 + q' \ge \log\frac{3}{4\eta_N} \ge 2.5 d L_m - 1 = \Omega(\sqrt{N} \log N).$$
Using $a, q_{\mathrm{v}} \le c$, $q' = O((c + 1)(c + \log N))$, and $\log A_N = O(\log N)$ yields $c(c + \log N) = \Omega(\sqrt{N} \log N)$, and hence $c = \Omega(N^{1/4}\sqrt{\log N}) = \Omega(M_N^{1/10}\log^{1/10} M_N)$. $\square$

*(Combining Theorems 2, 3, 4, and 5 completes the proof of Theorem 1.)*

**Remark (Sharper Polynomial Exponents via Bitonic Sorting).** Replacing the $O(N^2 \log N)$-gate preimage counter in §3.1 with Batcher's bitonic sorting network ($O(N \log^2 N)$ $p$-bit comparators, hence $O(N \log^3 N)$ gates) followed by adjacent comparison ($v_i = i$ for bijections; $v_{2j} = v_{2j+1} < v_{2j+2}$ for $2$-to-$1$) reduces $q$ to $O(k N \log^3 N)$ and $M_N$ to $O(N^{3/2} \log^5 N)$, sharpening the lower bounds to $\mathrm{bound}^{(1)}(G_N), UT^{(1)}_{s,2s}(G_N), \mathrm{SBP}(G_N) = \tilde{\Omega}(M_N^{1/3})$ and $\mathrm{MA}(G_N) = \tilde{\Omega}(M_N^{1/6})$ while preserving $\mathrm{AM}(G_N) = O(\log^3 M_N \log\log M_N)$.

---

## 6. Mechanized Exact Verification (`verify.py`)

The accompanying script `targets/klauck-cs0208006-am-vs-ma/verify.py` (pure Python stdlib, zero floating-point, zero complex, zero `ast.Div` `/`, `-W error`-clean, exact integer / `fractions.Fraction` arithmetic throughout) independently verifies every executable component and every quantitative inequality in this proof:

1. **Suite 1 (Lemma 1 & Covering Property):** Exhaustive verification over all $4^4 = 256$ functions $[4] \to [4]$ ($24$ bijections, $36$ $2$-to-$1$ functions, $196$ off-promise), checking all $128$ bit-conjunctions of width $1$ and $2$, exact matching probability ratios up to $N = 4096$, the exact union bound $4 d(d-1) < N - 1$ for $p = 2, \dots, 100$, and the $256/256$ Pigeonhole covering partition.
2. **Suite 2 (Explicit Circuit $C_{N,k}$):** Builds the exact $\{\wedge, \oplus, \neg\}$ circuit of §3.1, confirms exact multiplication gate count $q = k(N^2(p+4) + N(pb+2) - 1)$, verifies $256/256$ exact evaluation on $N = 4, k = 1$, and tests multi-copy $k = 2, 3$ legal and off-promise tuples.
3. **Suite 3 (Characteristic-2 FL-PCP Engine over $\mathbb{F}_{2^9}$):** Exact finite-field arithmetic and Lagrange interpolation for Lemma 6: verifies honest certificate completeness, unique point refutation $t^* \in K$ for corrupted certificates, off-promise refutation (both honest circuit trace and forged $p(\tau_q) = 0$), and exact Alice/Bob additive linear sharing.
4. **Suite 4 (End-to-End Total Function $G_N$ & Protocol $\Pi_{G_N}$):** Executes $G_N$ and the deterministic verifier of $\Pi_{G_N}$ across all four regimes (legal $0$-inputs with omniscient cheating analysis over all $t \in K$ and exact soundness $\le 1/64$; legal $1$-inputs with $o_L = 0$; legal $1$-inputs with invalid $c_L$; and off-promise $1$-inputs with adversarial drawers), verifying completeness $1$ and soundness $\le 1/64$.
5. **Suite 5 (Exact Analytic Inequalities for $p = 4, \dots, 200$):** Verifies all parameter inequalities in §1.2 and Lemmas 1–9 and Theorems 2–5 in exact integer / `Fraction` arithmetic up to $N = 2^{200}$, confirming $\mathrm{bound}^{(1)}(G_N), UT^{(1)}_{s,2s}(G_N) > 1000\,\mathrm{AM}(G_N)$ for $p \ge 80$ and $\mathrm{MA}(G_N) > 100\,\mathrm{AM}(G_N)$ at $p = 200$.
6. **Suite 6 (Micro-Lemmas in Exact Rational Arithmetic):** Verifies Chor–Goldreich Cauchy–Schwarz inequality on $g_{\mathrm{IP}}$, Harmonic Pruning (Lemma 4), the exact Lemma 9 identity $\Lambda_1(R) = \frac{1}{2^k}\sum_z \mathbb{E}_{\nu_z}[f g \kappa_z]$ and $\kappa_z \ge \frac{1}{8}$ on explicit distributions/rectangles, and the Theorem 4 odds-drop recursion.
7. **Suite 7 (Self-AST Audit):** Confirms pure stdlib imports, zero float/complex literals or calls, and zero `ast.Div` operators.
