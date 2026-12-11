# Exact Randomized Error Thresholds for Read-$k$-Times Branching Programs on Thathachar's Hyperplanar Predicates

## 1. Problem Statement and Main Results

In his landmark paper establishing an exponential separation between consecutive levels of the syntactic read-$k$-times branching program hierarchy, Jayram S. Thathachar (*"On Separating the Read-$k$-Times Branching Program Hierarchy"*, ECCC Report TR98-002, January 1998; also *STOC 1998*, pp. 653–662) introduced two explicit Boolean predicates on the $(k+1)$-dimensional hypercube $[1, n]^{k+1}$ of $N = n^{k+1}$ variables, $\mathrm{HSP}_q^{k+1}$ and $\mathrm{CHSP}_q^{k+1}$ (for any integer $k \ge 1$ and odd prime $q$), both computable by linear-size deterministic syntactic read-$(k+1)$-times branching programs. While Thathachar proved exponential lower bounds for nondeterministic syntactic read-$k$-times branching programs (Theorem 1), his lower bounds for **randomized** syntactic read-$k$-times branching programs (Theorem 16, p. 15) required exponentially small two-sided error:
- $\varepsilon = \frac{1}{3} \cdot 2^{-(2q-1)}$ for $\mathrm{HSP}_q^{k+1}$, and
- $\varepsilon = \frac{1}{3} \cdot 2^{-(2q-1)^k}$ for $\mathrm{CHSP}_q^{k+1}$ (doubly exponentially small in $k$).

In §6 (*Discussion*, p. 17) of TR98-002, Thathachar posed the following open problem:

> *"It would be interesting to improve the error bounds of the randomized read-$k$-times branching programs computing $\mathrm{HSP}_q^{k+1}$ or $\mathrm{CHSP}_q^{k+1}$. This is not trivial because many of the probability amplification techniques standardly used for many other computing models do not translate for randomized read-$k$-times branching programs. The value of $\varepsilon_k$ that we have obtained for each predicate is limited by the density of the satisfying assignments because we are essentially using Yao's technique to bound the size of a deterministic branching program that is allowed to err on $\varepsilon_k$ fraction of the inputs. Possible approaches for improving the value of $\varepsilon_k$ include improving the bound on the density of the satisfying assignments or considering non-uniform probability distributions that are biased towards the satisfying assignments."*

We **completely resolve** this problem by determining the **exact sharp error thresholds**—and the complete asymmetric two-sided error Pareto frontiers—for randomized syntactic read-$k$-times branching programs computing **both** $\mathrm{HSP}_q^{k+1}$ and $\mathrm{CHSP}_q^{k+1}$ for all $k \ge 1$ and all odd integers $q \ge 3$ (in particular, all odd primes $q$):

1. **For $\mathrm{HSP}_q^{k+1}$, the exact two-sided error threshold is $\varepsilon^* = \frac{1}{2}$** (completely independent of $k$ and $q$). Every randomized syntactic read-$k$-times branching program computing $\mathrm{HSP}_q^{k+1}$ with two-sided error $\varepsilon < \frac{1}{2}$—indeed even $\varepsilon = \frac{1}{2} - \exp\bigl(-\Omega(N^{1/(k+1)} / (q^2 k^2 2^k))\bigr)$—requires exponential size $\exp\bigl(\Omega(N^{1/(k+1)} / (q^2 k^4 2^{2k}))\bigr)$. In particular, $\mathrm{BP}_{k+1} \not\subseteq \mathrm{BPBP}_k^{\varepsilon}$ for every $k \ge 1$ and every constant $\varepsilon \in (0, 1/2)$ (such as $\varepsilon = 1/3$), witnessed explicitly by $\mathrm{HSP}_q^{k+1}$.

2. **For $\mathrm{CHSP}_q^{k+1}$, the exact two-sided error threshold is $\varepsilon^* = \frac{1}{k+2}$** (completely independent of $q$, and showing that a $k$-dependent threshold is **provably inherent** to $\mathrm{CHSP}_q^{k+1}$):
   - **Lower bound:** Every randomized syntactic read-$k$-times branching program computing $\mathrm{CHSP}_q^{k+1}$ with asymmetric error pair $(\varepsilon_1, \varepsilon_0)$ satisfying $\varepsilon_1 + (k+1)\varepsilon_0 < 1$—in particular, any two-sided error $\varepsilon < \frac{1}{k+2}$ (even up to $\frac{1}{k+2} - \exp(-\Omega(N^{1/(k+1)}/(q^2 k^2 2^k)))$) or any coRP one-sided error $\varepsilon_0 < \frac{1}{k+1}$—requires exponential size $\exp\bigl(\Omega(N^{1/(k+1)} / (q^2 k^4 2^{2k}))\bigr)$.
   - **Matching linear-size upper bound:** Conversely, on the entire boundary line $\varepsilon_1 + (k+1)\varepsilon_0 = 1$ (in particular, at two-sided error $\varepsilon = \frac{1}{k+2}$ and at coRP one-sided error $\varepsilon_0 = \frac{1}{k+1}$), $\mathrm{CHSP}_q^{k+1}$ is computable by a **linear-size** randomized syntactic read-$k$-times branching program: size at most $2 k q N + 2$ in the distributional model with exact error $(\varepsilon_1, \varepsilon_0)$, and size at most $2 k (k+1) q N + (k+1) r + 2$ in the unbiased stochastic-variable model (reading every stochastic variable at most once) with error pair $(\varepsilon_1, \varepsilon_0 + 2^{-r})$ for every $r \ge 1$ (exact $\frac{1}{k+2}$ whenever $k+2$ is a power of $2$, and linear size $O(k^2 q N)$ with error $\frac{1}{k+2} + 2^{-N}$ for all $k$).

| Predicate | TR98-002 (Thm. 16) Error | **Our Lower Bound Error** | **Matching Linear-Size Upper Bound** | Sharp Threshold $\varepsilon^*$ |
| :--- | :---: | :---: | :---: | :---: |
| $\mathrm{HSP}_q^{k+1}$ | $\frac{1}{3} \cdot 2^{-(2q-1)}$ | All $\varepsilon < \frac{1}{2}$ (and $\varepsilon_1 + \varepsilon_0 < 1$) | Trivial $O(1)$ at $\varepsilon = \frac{1}{2}$ | $\frac{1}{2}$ |
| $\mathrm{CHSP}_q^{k+1}$ | $\frac{1}{3} \cdot 2^{-(2q-1)^k}$ | All $\varepsilon < \frac{1}{k+2}$ (and $\varepsilon_1 + (k+1)\varepsilon_0 < 1$) | $O(k^2 q N)$ at $\varepsilon = \frac{1}{k+2} + 2^{-N}$ (exact $\frac{1}{k+2}$ in dist. model) | $\frac{1}{k+2}$ |

### Overview of Proof Innovations

Our proof replaces Thathachar's 5-page almost-universal hashing machinery (TR98-002, Lemmas 12–15) and uniform-distribution Yao argument with four clean, completely self-contained ingredients:

1. **A 10-line bilinear character-sum bound (Lemma 2):** Directly applying Cauchy–Schwarz and the trigonometric half-angle identity to exponential sums $\sum_{a \in \Sigma, b \in \Pi} \theta(a)\phi(b)\omega^{\sum_i w_i a_i b_i}$ yields a two-sided discrepancy bound with decay $\cos^m(\pi/(2q)) \le e^{-m/q^2}$ for *all* $m \ge 1$ and *all* odd $q \ge 3$ (no "sufficiently large $m$", no bad-pair excision, no Chernoff bounds, and $20\times$ sharper in the exponent than TR98-002 Lemma 15).
2. **A self-contained multiset-uniformization and disjoint $(k, p)$-rectangle partition (Lemma 3):** By padding each edge $(u, v)$ of a deterministic syntactic read-$k$-times BP with dummy tests of its exact multiset deficit $d(u, v; x)$, the program becomes leveled and multiset-uniform of size at most $2kNs$, directly partitioning $G^{-1}(1)$ into at most $(2kNs)^{kp}$ **pairwise disjoint** $(k, p)$-rectangles.
3. **Exact single-axis Fourier cancellation for $\mathrm{CHSP}_q^{k+1}$ (Lemma 8):** For any $(k, p)$-rectangle $R$, Thathachar's geometric extraction (Lemma 5, Theorem 6(ii)) yields an axis $d = d(R)$ and $m$ pairs $\{a_i, b_i\}$ sharing distinct $d$-planes while every $d'$-plane ($d' \ne d$) contains at most one element of $A \cup B$. Using the exact Fourier identity
   $$\mathbf{1}_{S_{\mathrm{all}}} - \frac{1}{q}\mathbf{1}_{E_{-d}} \;=\; \frac{1}{q^{k+1}} \sum_{\substack{\vec{s} \in \mathbb{Z}_q^{k+1} \\ s_d \ne 0}} \omega^{\sum_{j=1}^{k+1} s_j H_j},$$
   every character in the sum has $s_d \ne 0$ (hence full bilinear rank on $(A, B)$) while all $H_j$ ($j \ne d$) are purely linear on $(A, B)$ and absorb into the unit-modulus factors $\theta, \phi$. Dividing out $(1 - 1/q)$ cancels the factor $q^k$ identically, giving $|\Pr_U[R \cap S_{\mathrm{all}}] - \frac{1}{q-1}\Pr_U[R \cap S_d]| \le \cos^m(\pi/(2q))$ with leading constant $1$.
4. **Hard input measures matching the exact LP dual of the upper bound:** Comparing $\mu_1$ against $\mu_0$ for $\mathrm{HSP}_q^{k+1}$, and comparing $\mu_{\mathrm{all}}$ (uniform on $S_{\mathrm{all}}$) against the sum $\sum_{r=1}^{k+1} \mu_r$ (uniform on each 1-failing-axis set $S_r$) for $\mathrm{CHSP}_q^{k+1}$—using $\mu_{\mathrm{all}}(R) - \sum_{r=1}^{k+1}\mu_r(R) \le \mu_{\mathrm{all}}(R) - \mu_{d(R)}(R)$—matches the linear-size randomized read-$k$-times upper bound down to the exact boundary line $\varepsilon_1 + (k+1)\varepsilon_0 = 1$.

---

## 2. Preliminaries and Notation

Fix integers $k \ge 1$, $n \ge 1$, and an odd integer $q \ge 3$ (in particular, any odd prime $q$ as in TR98-002). Let $[1, n] := \{1, 2, \dots, n\}$.

### 2.1. The Hyperplanar Predicates $\mathrm{HSP}_q^{k+1}$ and $\mathrm{CHSP}_q^{k+1}$

Let $X = \{x_v : v \in [1, n]^{k+1}\}$ be a set of $N = n^{k+1}$ Boolean variables taking values in $\{-1, +1\}$ (identifying $-1$ with **true** and $+1$ with **false**, and simultaneously viewing $-1, +1$ as elements of $\mathbb{Z}_q = \mathbb{Z}/q\mathbb{Z}$). For each axis $d \in [1, k+1]$ and coordinate $i \in [1, n]$, the $i$-th *$d$-plane* is the set of $n^k$ variables
$$X_i^d \;:=\; \{x_v \in X : v_d = i\}.$$
For each $d \in [1, k+1]$, define the function $H_d : \{-1, +1\}^X \to \mathbb{Z}_q$ by
$$H_d(X) \;:=\; \sum_{i=1}^n \prod_{x \in X_i^d} x \pmod q.$$
Following TR98-002 (§2, p. 4), define the two Boolean predicates $\mathrm{HSP}_q^{k+1}, \mathrm{CHSP}_q^{k+1} : \{-1, +1\}^X \to \{0, 1\}$ by
$$\mathrm{HSP}_q^{k+1}(X) = 1 \;\Longleftrightarrow\; \sum_{d=1}^{k+1} H_d(X) \equiv 0 \pmod q,$$
$$\mathrm{CHSP}_q^{k+1}(X) = 1 \;\Longleftrightarrow\; \forall d \in [1, k+1],\; H_d(X) \equiv 0 \pmod q.$$

By TR98-002 Theorem 2 (p. 4), both $\mathrm{HSP}_q^{k+1}$ and $\mathrm{CHSP}_q^{k+1}$ are computable by deterministic syntactic read-$(k+1)$-times branching programs of linear size $O(k q N)$.

We denote by $U$ the uniform probability distribution on $\{-1, +1\}^X$. For $\mathrm{CHSP}_q^{k+1}$, we define the $k + 2$ pairwise disjoint subsets of $\{-1, +1\}^X$:
$$S_{\mathrm{all}} \;:=\; \bigl\{x \in \{-1, +1\}^X : \forall d \in [1, k+1],\; H_d(x) \equiv 0 \pmod q\bigr\} \;=\; (\mathrm{CHSP}_q^{k+1})^{-1}(1),$$
and, for each $d \in [1, k+1]$,
$$S_d \;:=\; \bigl\{x \in \{-1, +1\}^X : H_d(x) \not\equiv 0 \pmod q \;\text{ and }\; \forall d' \ne d,\; H_{d'}(x) \equiv 0 \pmod q\bigr\} \;\subseteq\; (\mathrm{CHSP}_q^{k+1})^{-1}(0).$$
We also write
$$E_{-d} \;:=\; \bigl\{x \in \{-1, +1\}^X : \forall d' \ne d,\; H_{d'}(x) \equiv 0 \pmod q\bigr\} \;=\; S_{\mathrm{all}} \sqcup S_d.$$

### 2.2. Syntactic Read-$k$-Times Branching Programs

- A **deterministic branching program** $G$ on variable set $X$ is a finite directed acyclic graph (DAG) with a unique source node $v_0$ and sink nodes labeled $0$ ("reject") or $1$ ("accept"). Every non-sink node $u$ is labeled by a variable $x(u) \in X$ and has out-degree $2$, with outgoing edges labeled $-1$ and $+1$. The **size** $s = |V(G)|$ is the total number of nodes. Each input $x \in \{-1, +1\}^X$ defines a unique computation path from $v_0$ to a sink, whose label is $G(x) \in \{0, 1\}$.
- $G$ is **syntactic read-$k$-times** if along *every* directed path in $G$ from $v_0$ to a sink (whether consistent with an input or not), each variable $x \in X$ labels at most $k$ nodes.
- A **randomized syntactic read-$k$-times branching program** is considered in both standard models (TR98-002 §3, p. 5; Sauerhoff TR97-019, Def. 2):
  1. *Stochastic-variable model:* A deterministic branching program $G$ on disjoint variable sets $X$ (input variables) and $Z = \{z_1, \dots, z_r\}$ (stochastic variables taking values in $\{0, 1\}$ independently and uniformly) such that along every directed path from source to sink, each input variable $x \in X$ appears at most $k$ times (and in Sauerhoff's convention, each stochastic variable $z_j \in Z$ also appears at most $k$ times). Its size is $s = |V(G)|$, and its output on $x \in \{-1, +1\}^X$ is the random variable $G(x, z)$ for $z \sim \mathrm{Unif}(\{0, 1\}^r)$.
  2. *Distributional model:* A probability distribution $\mathcal{D}$ over deterministic syntactic read-$k$-times branching programs on $X$, each of size at most $s$.

**Reduction from the stochastic-variable model to the distributional model.** Given any stochastic-variable randomized syntactic read-$k$-times BP $G$ of size $s$ and any fixing $\zeta \in \{0, 1\}^r$ of $Z$, we obtain a deterministic BP $G_\zeta$ by redirecting every incoming edge of each stochastic node $u$ (and the source if it is stochastic) along the unique maximal chain of fixed $\zeta$-edges until reaching a non-stochastic node or sink (which terminates because $G$ is a finite DAG), and deleting all stochastic nodes. Then $|V(G_\zeta)| \le |V(G)| = s$, $G_\zeta(x) = G(x, \zeta)$ for all $x$, and every directed path in $G_\zeta$ expands to a directed path in $G$ containing the exact same input-variable nodes, so $G_\zeta$ is syntactic read-$k$-times. Thus $G$ induces a distributional randomized syntactic read-$k$-times BP of size at most $s$. Consequently, all lower bounds proved in the distributional model automatically apply to the stochastic-variable model as well (even without restricting the read-count of stochastic variables), while our upper bounds in Theorem B are proved in **both** models (with every stochastic variable read at most once!).

- **Asymmetric and two-sided error:** A randomized branching program computes $f : \{-1, +1\}^X \to \{0, 1\}$ with **error pair $(\varepsilon_1, \varepsilon_0) \in [0, 1]^2$** if:
  $$\forall x \in f^{-1}(1),\quad \Pr[G(x) = 0] \le \varepsilon_1, \qquad\text{and}\qquad \forall x \in f^{-1}(0),\quad \Pr[G(x) = 1] \le \varepsilon_0.$$
  Computing $f$ with **two-sided error at most $\varepsilon$** is the special case $\varepsilon_1 = \varepsilon_0 = \varepsilon$.

### 2.3. $(k, p)$-Rectangles and Pseudo-Rectangles

Following Borodin–Razborov–Smolensky (1993) and Thathachar (TR98-002, §3):
- For integers $k \ge 1$ and $p \in [1, N]$, a function $R : \{-1, +1\}^X \to \{0, 1\}$ (identified with its support $R^{-1}(1) \subseteq \{-1, +1\}^X$) is a **$(k, p)$-rectangle** if there exists a family of variable subsets $X_1, X_2, \dots, X_{kp} \subseteq X$ and Boolean functions $g_1, \dots, g_{kp}$ such that:
  1. $R(X) = \bigwedge_{i=1}^{kp} g_i(X_i)$, where each $g_i$ depends only on the variables in $X_i$;
  2. $|X_i| \le \lceil N / p \rceil$ for every $i \in [1, kp]$;
  3. every variable $x \in X$ belongs to at most $k$ of the sets $X_1, \dots, X_{kp}$.
- For disjoint sets $S, T \subseteq X$, $R(X)$ is a **pseudo-rectangle with respect to $(S, T)$** if $R(X) = R'(X \setminus T) \wedge R''(X \setminus S)$ for some Boolean functions $R', R''$. Notice that for any fixed partial assignment $\rho \in \{-1, +1\}^{X \setminus (S \cup T)}$, the restriction $R|_\rho(S \cup T) = R'|_\rho(S) \wedge R''|_\rho(T)$ is a combinatorial rectangle $\Sigma_\rho \times \Pi_\rho \subseteq \{-1, +1\}^S \times \{-1, +1\}^T$.

---

## 3. Core Technical Lemmas

### Lemma 1 (Elementary Cosine Bound)

*For every integer $q \ge 3$,*
$$\cos\!\left(\frac{\pi}{2q}\right) \;\le\; 1 - \frac{35}{32 q^2} \;<\; 1 - \frac{1}{q^2} \;<\; \exp\!\left(-\frac{1}{q^2}\right).$$

**Proof.** For every $x \in [0, \pi/2]$, Taylor's theorem with alternating remainder for $\cos x$ gives
$$\cos x \;\le\; 1 - \frac{x^2}{2} + \frac{x^4}{24} \;=\; 1 - x^2\!\left(\frac{1}{2} - \frac{x^2}{24}\right).$$
Set $x = \frac{\pi}{2q}$. Using $3 < \pi < \frac{16}{5}$ and $q \ge 3$:
- $x > \frac{3}{2q}$, so $x^2 > \frac{9}{4 q^2}$;
- $x < \frac{16}{10 q} = \frac{8}{5q} \le \frac{8}{15}$, so $x^2 < \frac{64}{225} < \frac{1}{3}$ and $\frac{x^2}{24} < \frac{1}{72}$.

Hence $\frac{1}{2} - \frac{x^2}{24} > \frac{1}{2} - \frac{1}{72} = \frac{35}{72}$, and multiplying by $x^2 > \frac{9}{4 q^2}$ yields
$$\cos\!\left(\frac{\pi}{2q}\right) \;<\; 1 - \frac{9}{4 q^2} \cdot \frac{35}{72} \;=\; 1 - \frac{35}{32 q^2} \;<\; 1 - \frac{1}{q^2} \;<\; e^{-1/q^2},$$
using $1 - t < e^{-t}$ for all $t > 0$. $\square$

---

### Lemma 2 (Bilinear Character Sum Bound over $\{-1, +1\}^m \times \{-1, +1\}^m$)

*Let $q \ge 3$ be an odd integer, $\omega := e^{2\pi i / q}$, and $m \ge 1$ an integer. Let $w_1, \dots, w_m \in \mathbb{Z}_q$ satisfy $w_i \not\equiv 0 \pmod q$ for every $i \in [1, m]$. Then for any subsets $\Sigma, \Pi \subseteq \{-1, +1\}^m$ and any functions $\theta : \Sigma \to \mathbb{C}$, $\phi : \Pi \to \mathbb{C}$ with $|\theta(a)| \le 1$ and $|\phi(b)| \le 1$ for all $a \in \Sigma, b \in \Pi$,*
$$\left| \sum_{a \in \Sigma} \sum_{b \in \Pi} \theta(a)\,\phi(b)\,\omega^{\sum_{i=1}^m w_i a_i b_i} \right| \;\le\; \sqrt{|\Sigma|\,|\Pi|} \cdot \left(2\cos\!\left(\frac{\pi}{2q}\right)\right)^m \;\le\; 2^{2m} \cos^m\!\left(\frac{\pi}{2q}\right).$$

**Proof.** Let $S$ denote the double sum on the left-hand side. If $\Sigma = \emptyset$ or $\Pi = \emptyset$, both sides are $0$. Otherwise, applying the Cauchy–Schwarz inequality over $a \in \Sigma$ and using $|\theta(a)| \le 1$,
$$|S|^2 \;=\; \left| \sum_{a \in \Sigma} \theta(a) \sum_{b \in \Pi} \phi(b)\,\omega^{\sum_{i=1}^m w_i a_i b_i} \right|^2 \;\le\; |\Sigma| \sum_{a \in \Sigma} \left| \sum_{b \in \Pi} \phi(b)\,\omega^{\sum_{i=1}^m w_i a_i b_i} \right|^2.$$
Since every summand on the right-hand side is non-negative, we may extend the outer sum from $\Sigma$ to all of $\{-1, +1\}^m$ and expand the squared modulus:
$$|S|^2 \;\le\; |\Sigma| \sum_{a \in \{-1, +1\}^m} \sum_{b, b' \in \Pi} \phi(b)\,\overline{\phi(b')} \prod_{i=1}^m \omega^{w_i a_i (b_i - b'_i)} \;=\; |\Sigma| \sum_{b, b' \in \Pi} \phi(b)\,\overline{\phi(b')} \prod_{i=1}^m \left(\sum_{a_i \in \{-1, +1\}} \omega^{w_i a_i (b_i - b'_i)}\right).$$
For each coordinate $i \in [1, m]$, evaluate the inner factor:
$$\sum_{a_i \in \{-1, +1\}} \omega^{w_i a_i (b_i - b'_i)} \;=\; \omega^{w_i(b_i - b'_i)} + \omega^{-w_i(b_i - b'_i)} \;=\; 2\cos\!\left(\frac{2\pi w_i (b_i - b'_i)}{q}\right).$$
- If $b_i = b'_i$, this factor equals $2$.
- If $b_i \ne b'_i$, then since $b_i, b'_i \in \{-1, +1\}$, we have $b_i - b'_i = \pm 2$, so $\frac{2\pi w_i(b_i - b'_i)}{q} = \pm \frac{\pi (4 w_i)}{q}$. Because $q$ is odd ($\gcd(4, q) = 1$) and $w_i \not\equiv 0 \pmod q$, we have $4 w_i \not\equiv 0 \pmod q$. Writing $4 w_i = t q + r'$ with $t \in \mathbb{Z}$ and $r' \in \{1, 2, \dots, q-1\}$, we obtain
$$\left| 2\cos\!\left(\frac{2\pi w_i(b_i - b'_i)}{q}\right) \right| \;=\; 2\left|\cos\!\left(t\pi + \frac{\pi r'}{q}\right)\right| \;=\; 2\left|\cos\!\left(\frac{\pi r'}{q}\right)\right| \;\le\; 2\cos\!\left(\frac{\pi}{q}\right),$$
because $\frac{\pi r'}{q} \in \bigl[\frac{\pi}{q}, \pi - \frac{\pi}{q}\bigr]$.

Setting $\lambda := \cos(\pi/q) \in (0, 1)$ and letting $d_H(b, b') := |\{i \in [1, m] : b_i \ne b'_i\}|$ denote the Hamming distance, the triangle inequality and $|\phi(b)\overline{\phi(b')}| \le 1$ give
$$|S|^2 \;\le\; |\Sigma| \sum_{b \in \Pi} \sum_{b' \in \Pi} 2^m \lambda^{d_H(b, b')} \;\le\; |\Sigma|\, 2^m \sum_{b \in \Pi} \sum_{b' \in \{-1, +1\}^m} \lambda^{d_H(b, b')}.$$
For every fixed $b \in \{-1, +1\}^m$, the binomial theorem yields $\sum_{b' \in \{-1, +1\}^m} \lambda^{d_H(b, b')} = \sum_{d=0}^m \binom{m}{d} \lambda^d = (1 + \lambda)^m$. Therefore,
$$|S|^2 \;\le\; |\Sigma|\,|\Pi| \cdot \bigl(2(1 + \cos(\pi/q))\bigr)^m.$$
By the trigonometric half-angle identity, $2(1 + \cos(\pi/q)) = 4\cos^2(\pi/(2q))$ with $\cos(\pi/(2q)) > 0$ (since $q \ge 3$). Taking square roots gives
$$|S| \;\le\; \sqrt{|\Sigma|\,|\Pi|} \cdot \left(2\cos\!\left(\frac{\pi}{2q}\right)\right)^m.$$
Finally, since $|\Sigma| \le 2^m$ and $|\Pi| \le 2^m$, we have $\sqrt{|\Sigma|\,|\Pi|} \le 2^m$, giving the second inequality. $\square$

---

### Lemma 3 (Multiset-Uniformization and Disjoint $(k, p)$-Rectangle Partition)

*Let $G$ be a deterministic syntactic read-$k$-times branching program of size $s = |V(G)| \ge 1$ on variable set $X$ of size $N \ge 1$, and let $p \in [1, N]$ be an integer. Then $G^{-1}(1)$ can be written as a **pairwise disjoint** union of at most $(2 k N s)^{kp}$ $(k, p)$-rectangles.*

**Proof.** First restrict $G$ to nodes reachable from its source $v_0$, merge all $1$-sinks into a single accept sink $t_1$, and merge all $0$-sinks into a single reject sink $t_0$. This preserves the computed function and the syntactic read-$k$-times property while never increasing $|V(G)| \le s$.

- If $t_1$ does not exist, then $G^{-1}(1) = \emptyset$ is the empty union of $0 \le (2kNs)^{kp}$ rectangles.
- If $v_0 = t_1$, then $G^{-1}(1) = \{-1, +1\}^X$ is a single trivial $(k, p)$-rectangle (taking $X_i = \emptyset$, $g_i \equiv 1$), and $1 \le (2kNs)^{kp}$.

Assume now that $v_0$ is an internal node and $t_1$ exists; in particular $s \ge |V(G)| \ge 2$ and $G$ has at most $s - 1$ internal nodes, hence at most $2(s - 1)$ directed edges.

**Step 1 (Multiset-uniformization).** For each node $v \in V(G)$ and each variable $x \in X$, define $M(v)(x) \in \{0, 1, \dots, k\}$ as follows:
- If $v$ is an internal node, let $M(v)(x)$ be the maximum number of nodes labeled $x$ (strictly before $v$) over all directed paths in $G$ from $v_0$ to $v$. (Note $M(v_0)(x) = 0$ for all $x$.)
- If $v$ is a sink ($t_0$ or $t_1$), set $M(v)(x) := k$ for all $x \in X$.

Consider any directed edge $e = (u, v)$ in $G$, where $u$ is an internal node testing variable $y = x(u)$. For every $x \in X$:
- If $v$ is an internal node, extending a path $v_0 \leadsto u$ achieving $M(u)(x)$ by the edge $(u, v)$ yields a path $v_0 \leadsto v$ testing $x$ exactly $M(u)(x) + \mathbf{1}_{y = x}$ times before $v$, so $M(u)(x) + \mathbf{1}_{y = x} \le M(v)(x)$.
- If $v$ is a sink, the same extended path is a directed source-to-sink path in $G$; because $G$ is syntactic read-$k$-times, it tests $x$ at most $k$ times, so $M(u)(x) + \mathbf{1}_{y = x} \le k = M(v)(x)$.

Hence the edge deficit $d(e; x) := M(v)(x) - M(u)(x) - \mathbf{1}_{y = x}$ is a **non-negative integer** for every $x \in X$, and its sum over all $x \in X$ satisfies
$$L(e) \;:=\; \sum_{x \in X} d(e; x) \;=\; \sum_{x \in X} M(v)(x) - \sum_{x \in X} M(u)(x) - 1 \;\le\; kN - 1.$$
Construct a modified branching program $G'$ by replacing each edge $e = (u, v)$ having $L(e) \ge 1$ with a directed chain $u \to w_1 \to \dots \to w_{L(e)} \to v$ of $L(e)$ **dummy nodes** (where both outgoing edges of each $w_j$ point to the next node in the chain, and the multiset of variable labels on $w_1, \dots, w_{L(e)}$ contains each $x \in X$ with multiplicity $d(e; x)$). Since dummy nodes ignore their variable's value, $G'$ computes the exact same function as $G$. Moreover, the total number of nodes in $G'$ is at most
$$|V(G')| \;\le\; s + 2(s - 1)(kN - 1) \;=\; 2kNs - s - 2kN + 2 \;<\; 2kNs.$$
Extend $M : V(G') \to \{0, 1, \dots, k\}^X$ along each dummy chain by setting $M(w_1)(x) := M(u)(x) + \mathbf{1}_{x(u)=x}$ and $M(w_{j+1})(x) := M(w_j)(x) + \mathbf{1}_{x(w_j)=x}$. At the end of the chain, $M(w_{L(e)})(x) + \mathbf{1}_{x(w_{L(e)})=x} = M(u)(x) + \mathbf{1}_{x(u)=x} + d(e; x) = M(v)(x)$. Thus **every** directed edge $(w, w')$ in $G'$ satisfies
$$M(w')(x) \;=\; M(w)(x) + \mathbf{1}_{x(w) = x} \qquad \forall x \in X.$$
By telescoping along any directed path $P = (w_0, w_1, \dots, w_t)$ in $G'$, the number of nodes in $\{w_0, \dots, w_{t-1}\}$ labeled $x$ equals $M(w_t)(x) - M(w_0)(x)$—**independent of the path $P$**. Defining $\ell(w) := \sum_{x \in X} M(w)(x)$, every edge increases $\ell$ by $1$, $\ell(v_0) = 0$, and every sink $t$ has $\ell(t) = kN$. Thus $G'$ is leveled into layers $V_0, V_1, \dots, V_{kN}$ with $V_0 = \{v_0\}$ and $t_1 \in V_{kN}$.

**Step 2 (Partition into pairwise disjoint $(k, p)$-rectangles).** Let $L := \lceil N / p \rceil \ge 1$ and define boundary levels $b_i := \min(i L, kN)$ for $i = 0, 1, \dots, kp$. Since $kp \cdot L \ge kN$, we have $b_{kp} = kN$. Let $r \in [1, kp]$ be the smallest index with $b_r = kN$, so $0 = b_0 < b_1 < \dots < b_r = kN$ and $b_i - b_{i-1} \le L$ for all $i \in [1, r]$.

Let $\mathcal{T}$ be the set of checkpoint tuples $\vec{v} = (v_1, \dots, v_r) \in V_{b_1} \times \dots \times V_{b_{r-1}} \times \{t_1\}$ such that for every $i \in [1, r]$, $v_i$ is reachable from $v_{i-1}$ in $G'$ (setting $v_0$ to be the source). Clearly
$$|\mathcal{T}| \;\le\; \prod_{i=1}^{r-1} |V_{b_i}| \;\le\; |V(G')|^{r-1} \;\le\; (2 k N s)^{kp - 1} \;\le\; (2 k N s)^{kp}.$$
For each $\vec{v} \in \mathcal{T}$, let $R(\vec{v}) \subseteq \{-1, +1\}^X$ be the set of inputs whose unique computation path in $G'$ passes through $v_1, \dots, v_{r-1}, t_1$. Because $G'$ is deterministic and leveled, every input in $G'^{-1}(1) = G^{-1}(1)$ visits a unique node in each layer $V_{b_i}$ and ends at $t_1$, so $\{R(\vec{v}) : \vec{v} \in \mathcal{T}\}$ is a **pairwise disjoint partition** of $G^{-1}(1)$.

It remains to verify that each $R(\vec{v})$ is a $(k, p)$-rectangle. For $i \in [1, r]$, set
$$X_i(\vec{v}) \;:=\; \bigl\{x \in X : M(v_i)(x) - M(v_{i-1})(x) \ge 1\bigr\},$$
and set $X_i(\vec{v}) := \emptyset$ for $i \in [r+1, kp]$. Since $v_i$ is reachable from $v_{i-1}$, each difference $M(v_i)(x) - M(v_{i-1})(x)$ is a non-negative integer, whence:
- $|X_i(\vec{v})| \le \sum_{x \in X} \bigl(M(v_i)(x) - M(v_{i-1})(x)\bigr) = \ell(v_i) - \ell(v_{i-1}) = b_i - b_{i-1} \le L = \lceil N / p \rceil$;
- for every $x \in X$, the number of indices $i \in [1, kp]$ with $x \in X_i(\vec{v})$ is at most $\sum_{i=1}^r \bigl(M(v_i)(x) - M(v_{i-1})(x)\bigr) = M(t_1)(x) - M(v_0)(x) = k$.

For $i \in [1, r]$, let $g_i(x) \in \{0, 1\}$ indicate whether the deterministic computation of $G'$ starting at $v_{i-1}$ on input $x$ reaches $v_i$ (and let $g_i \equiv 1$ for $i > r$). Then $R(\vec{v}) = \bigwedge_{i=1}^{kp} g_i$. To verify that $g_i$ depends *only* on $X_i(\vec{v})$, let $H_i \subseteq V(G')$ be the set of nodes lying on at least one directed path from $v_{i-1}$ to $v_i$. For every $u \in H_i \setminus \{v_i\}$, there is a path $v_{i-1} \leadsto u \leadsto v_i$, so $x(u)$ is tested at least once on a path from $v_{i-1}$ to $v_i$, meaning $M(v_i)(x(u)) - M(v_{i-1})(x(u)) \ge 1$ and hence $x(u) \in X_i(\vec{v})$. Now let $x, x' \in \{-1, +1\}^X$ agree on $X_i(\vec{v})$. Tracing their paths from $v_{i-1}$ simultaneously: as long as they remain in $H_i \setminus \{v_i\}$, every node queries a variable in $X_i(\vec{v})$, so they follow identical edges. Hence either both stay in $H_i$ for $b_i - b_{i-1}$ steps and reach $v_i$ ($g_i(x) = g_i(x') = 1$), or they traverse the exact same first edge leaving $H_i$, after which neither can ever reach $v_i$ ($g_i(x) = g_i(x') = 0$). Thus $g_i$ depends only on $X_i(\vec{v})$, and $R(\vec{v})$ is a $(k, p)$-rectangle. $\square$

---

### Lemma 4 (Pseudo-Rectangle Extraction from $(k, p)$-Rectangles; cf. TR98-002, Lemma 4)

*Let $X$ be a variable set of size $N$, $k \ge 1$, and set $p := 144 k 2^k$. If $N \ge p$, then every $(k, p)$-rectangle $R(X)$ is a pseudo-rectangle with respect to some disjoint subsets $S, T \subseteq X$ satisfying $|S| \ge \frac{2}{3} \cdot \frac{N}{2^k}$ and $|T| \ge \frac{2}{3} \cdot \frac{N}{2^k}$.*

**Proof.** Write $R(X) = \bigwedge_{i=1}^{kp} g_i(X_i)$ with $|X_i| \le \lceil N / p \rceil$ and each variable appearing in at most $k$ sets $X_i$. Append dummy singleton sets $X_{kp+1}, \dots, X_\ell$ (with constant-$1$ functions $g_j \equiv 1$) so that every variable $x \in X$ belongs to **exactly** $k$ of the sets $X_1, \dots, X_\ell$. Let $\chi_1, \dots, \chi_\ell$ be i.i.d. $\mathrm{Bernoulli}(1/2)$ random variables, and define
$$S \;:=\; \{x \in X : \forall i \in [1, \ell],\; x \in X_i \implies \chi_i = 0\}, \qquad T \;:=\; \{x \in X : \forall i \in [1, \ell],\; x \in X_i \implies \chi_i = 1\}.$$
Because every $x \in X$ belongs to $k \ge 1$ sets, $S \cap T = \emptyset$. Moreover, for each $i \in [1, kp]$: if $\chi_i = 0$ then $X_i \cap T = \emptyset$, and if $\chi_i = 1$ then $X_i \cap S = \emptyset$. Grouping $R' := \bigwedge_{i \le kp : \chi_i = 0} g_i$ and $R'' := \bigwedge_{i \le kp : \chi_i = 1} g_i$ writes $R(X) = R'(X \setminus T) \wedge R''(X \setminus S)$ for every realization of $\chi$.

Let $Z_x := \mathbf{1}_{x \in S}$ and $Z := |S| = \sum_{x \in X} Z_x$. Since each $x$ lies in exactly $k$ sets, $\mathbb{E}[Z_x] = 2^{-k}$ and $\mathbb{E}[Z] = N / 2^k$. We bound $\mathrm{Var}[Z] = \sum_x \mathrm{Var}[Z_x] + \sum_{x \ne y} \mathrm{Cov}(Z_x, Z_y)$:
- For each $x$, $\mathrm{Var}[Z_x] \le \mathbb{E}[Z_x] = 2^{-k}$.
- If no set $X_i$ contains both $x$ and $y$ ($x \ne y$), then $Z_x$ and $Z_y$ depend on disjoint subsets of $\{\chi_i\}$, so $\mathrm{Cov}(Z_x, Z_y) = 0$.
- Only the non-singleton sets $X_1, \dots, X_{kp}$ can contain a pair $(x, y)$ with $x \ne y$. Since $N \ge p$, we have $\lceil N / p \rceil \le 2 N / p$, so the number of ordered pairs $(x, y)$ with $x \ne y$ sharing at least one $X_i$ is at most $kp \lceil N / p \rceil^2 \le 4 k N^2 / p$. For each such pair, $\mathrm{Cov}(Z_x, Z_y) \le \mathbb{E}[Z_x Z_y] \le \mathbb{E}[Z_x] = 2^{-k}$.

Substituting $p = 144 k 2^k$ and using $N \ge p = 144 k 2^k \ge 144 \cdot 2^k$,
$$\mathrm{Var}[Z] \;\le\; \frac{N}{2^k} + \frac{4 k N^2}{p \cdot 2^k} \;=\; \frac{N}{2^k} + \frac{N^2}{36 \cdot 2^{2k}} \;\le\; \frac{N^2}{144 \cdot 2^{2k}} + \frac{N^2}{36 \cdot 2^{2k}} \;=\; \frac{5 N^2}{144 \cdot 2^{2k}}.$$
Applying Chebyshev's inequality with $\delta = \frac{1}{3}$,
$$\Pr\!\left[|S| < \frac{2}{3} \cdot \frac{N}{2^k}\right] \;\le\; \Pr\!\left[\bigl|Z - \mathbb{E}[Z]\bigr| \ge \frac{1}{3}\,\mathbb{E}[Z]\right] \;\le\; \frac{\mathrm{Var}[Z]}{(1/9)\,(N / 2^k)^2} \;\le\; \frac{5/144}{1/9} \;=\; \frac{5}{16}.$$
By symmetry, $\Pr\bigl[|T| < \frac{2}{3}\cdot\frac{N}{2^k}\bigr] \le \frac{5}{16}$. By a union bound, $\Pr\bigl[|S| < \frac{2}{3}\frac{N}{2^k} \text{ or } |T| < \frac{2}{3}\frac{N}{2^k}\bigr] \le \frac{5}{8} < 1$, so there exists a realization of $\chi$ with both $|S| \ge \frac{2}{3}\frac{N}{2^k}$ and $|T| \ge \frac{2}{3}\frac{N}{2^k}$. $\square$

---

### Lemma 5 (Disjoint Pair Extraction in $[1, n]^{k+1}$; cf. TR98-002, Lemma 5 & Theorem 6(ii))

*Let $X = [1, n]^{k+1}$ ($N = n^{k+1}$), $p := 144 k 2^k$, $\epsilon_k := \bigl(3(k+1) 2^{k+1}\bigr)^{-1}$, and*
$$m \;:=\; \left\lfloor \frac{\epsilon_k n}{4k} \right\rfloor \;=\; \left\lfloor \frac{n}{24 k (k+1) 2^k} \right\rfloor.$$
*If $m \ge 1$, then for every $(k, p)$-rectangle $R(X)$, there exist an axis $d \in [1, k+1]$ and disjoint sets $A = \{a_1, \dots, a_m\} \subseteq X$, $B = \{b_1, \dots, b_m\} \subseteq X$ such that:*
1. *$R(X)$ is a pseudo-rectangle with respect to $(A, B)$, i.e., $R(X) = R'(X \setminus B) \wedge R''(X \setminus A)$;*
2. *for each $i \in [1, m]$, $\{a_i, b_i\}$ lies in a distinct $d$-plane $P_i$, and every other $d$-plane contains no variable of $A \cup B$;*
3. *for every $d' \in [1, k+1] \setminus \{d\}$, every $d'$-plane contains at most one variable of $A \cup B$.*

**Proof.** Since $m \ge 1$, we have $n \ge 24 k (k+1) 2^k$, so $N = n^{k+1} \ge n^2 \ge \bigl(24 k(k+1) 2^k\bigr)^2 > 144 k 2^k = p$. By Lemma 4, $R(X)$ is a pseudo-rectangle with respect to disjoint sets $S, T \subseteq [1, n]^{k+1}$ satisfying $|S| \ge \frac{2}{3}\frac{N}{2^k}$ and $|T| \ge \frac{2}{3}\frac{N}{2^k}$.

Call a hyperplane ($d$-plane) *$S$-dense* if it contains at least $\epsilon_k n^k$ points of $S$, and *$T$-dense* if it contains at least $\frac{\epsilon_k}{2} n^k$ points of $T$. For each $d \in [1, k+1]$, let $s_d \in [0, 1]$ be the fraction of $d$-planes that are $S$-dense, and let $s := \frac{1}{k+1} \sum_{d=1}^{k+1} s_d$. Every point of $S$ either lies in an $S$-dense $d$-plane for every $d \in [1, k+1]$ (at most $\prod_{d=1}^{k+1} (s_d n)$ points) or lies in some non-$S$-dense $d$-plane (at most $\sum_{d=1}^{k+1} (1 - s_d) n \cdot \epsilon_k n^k$ points). By AM–GM on $s_d \ge 0$ and $1 - s_d \le 1$,
$$|S| \;\le\; N \prod_{d=1}^{k+1} s_d + N \epsilon_k \sum_{d=1}^{k+1} (1 - s_d) \;\le\; N\bigl(s^{k+1} + \epsilon_k(k+1)\bigr).$$
Substituting $|S|/N \ge \frac{2}{3\cdot 2^k}$ and $\epsilon_k(k+1) = \frac{1}{3\cdot 2^{k+1}}$,
$$s^{k+1} \;\ge\; \frac{2}{3 \cdot 2^k} - \frac{1}{3 \cdot 2^{k+1}} \;=\; \frac{1}{2^{k+1}}, \qquad\text{so }\; s \;\ge\; \frac{1}{2}.$$
Next, every point of $T$ that lies in *no* $S$-dense hyperplane must lie in a non-$S$-dense $d$-plane for all $d \in [1, k+1]$. By AM–GM on $1 - s_d \ge 0$, the number of such points is at most $N \prod_{d=1}^{k+1} (1 - s_d) \le N(1 - s)^{k+1} \le N / 2^{k+1}$. Hence the number of points of $T$ lying in at least one $S$-dense hyperplane is at least
$$|T| - \frac{N}{2^{k+1}} \;\ge\; \frac{2}{3 \cdot 2^k} N - \frac{1}{2^{k+1}} N \;=\; \frac{1}{3 \cdot 2^{k+1}} N \;=\; \epsilon_k (k+1) N.$$
Let $D$ be the number of hyperplanes that are *both* $S$-dense and $T$-dense. Counting points of $T$ in $S$-dense hyperplanes (there are at most $(k+1)n$ hyperplanes in total, and each non-$T$-dense hyperplane contains fewer than $\frac{\epsilon_k}{2} n^k$ points of $T$),
$$\epsilon_k (k+1) n^{k+1} \;\le\; D \cdot n^k + \bigl((k+1)n - D\bigr) \cdot \frac{\epsilon_k}{2} n^k.$$
Dividing by $n^k$ and rearranging gives
$$D\!\left(1 - \frac{\epsilon_k}{2}\right) \;\ge\; \frac{\epsilon_k (k+1) n}{2} \;\implies\; D \;>\; \frac{\epsilon_k (k+1) n}{2}.$$
By the pigeonhole principle over the $k+1$ axes, there exists an axis $d \in [1, k+1]$ and a collection $\Gamma$ of at least $\lceil \epsilon_k n / 2 \rceil$ $d$-planes, each containing at least $\epsilon_k n^k$ points of $S$ and at least $\frac{\epsilon_k}{2} n^k$ points of $T$.

Note that $m = \lfloor \frac{\epsilon_k n}{4k} \rfloor \le \frac{\epsilon_k n}{4} < |\Gamma|$. We greedily select $a_i \in S$ and $b_i \in T$ in stages $i = 1, 2, \dots, m$:
- At stage $i$, pick an unused $d$-plane $P_i \in \Gamma$. Each earlier stage $j < i$ chose two points $a_j, b_j$ and eliminated the $k$ hyperplanes (in axes $d' \ne d$) containing $b_j$ and the $k$ hyperplanes (in axes $d' \ne d$) containing $a_j$. Since each $d'$-plane ($d' \ne d$) intersects $P_i$ in exactly $n^{k-1}$ points, at most $2(i - 1) k n^{k-1}$ points of $P_i$ have been eliminated prior to stage $i$. Because $i \le m \le \frac{\epsilon_k n}{4k}$, we have
  $$2(i - 1) k n^{k-1} \;<\; 2 m k n^{k-1} \;\le\; \frac{\epsilon_k}{2} n^k,$$
  so at least one uneliminated point $b_i \in T \cap P_i$ remains. Choose $b_i$ and eliminate the $k$ hyperplanes ($d' \ne d$) containing $b_i$.
- This eliminates at most $k n^{k-1}$ additional points of $P_i$, so the total number of points eliminated from $P_i$ is at most $(2i - 1) k n^{k-1} < 2 m k n^{k-1} \le \frac{\epsilon_k}{2} n^k < \epsilon_k n^k$. Hence at least one uneliminated point $a_i \in S \cap P_i$ remains. Choose $a_i$ and eliminate the $k$ hyperplanes ($d' \ne d$) containing $a_i$, as well as all of $P_i$.

Setting $A = \{a_1, \dots, a_m\} \subseteq S$ and $B = \{b_1, \dots, b_m\} \subseteq T$: since $A \subseteq S$ and $B \subseteq T$, $R(X) = R'(X \setminus T) \wedge R''(X \setminus S)$ is a fortiori a pseudo-rectangle with respect to $(A, B)$ (property 1). Property 2 holds because stage $i$ picks $\{a_i, b_i\} \subseteq P_i$ and discards $P_i$. Property 3 holds because whenever any point $x \in A \cup B$ is chosen, all $k$ hyperplanes ($d' \ne d$) containing $x$ are immediately eliminated, so no subsequent choice can share a $d'$-plane with $x$. $\square$

---

### Lemma 6 (Global Densities of $\mathrm{HSP}_q^{k+1}$ and $\mathrm{CHSP}_q^{k+1}$)

*For all integers $k \ge 1$, $n \ge 2$, and every odd integer $q \ge 3$, set $m_0 := \lfloor n / 2 \rfloor$ and $\eta_0 := \cos^{m_0}\!\left(\frac{\pi}{2q}\right)$. Then:*
1. *$\left|\Pr_U[\mathrm{HSP}_q^{k+1}(X) = 1] - \frac{1}{q}\right| \le \left(1 - \frac{1}{q}\right) \eta_0$.*
2. *$\left|\Pr_U[S_{\mathrm{all}}] - \frac{1}{q^{k+1}}\right| \le \left(1 - \frac{1}{q^{k+1}}\right) \eta_0$.*
3. *For every $d \in [1, k+1]$, $\left|\Pr_U[S_{\mathrm{all}}] - \frac{1}{q-1} \Pr_U[S_d]\right| \le \eta_0$.*

**Proof.** We first show that for **every** nonzero $\vec{s} = (s_1, \dots, s_{k+1}) \in \mathbb{Z}_q^{k+1} \setminus \{\vec{0}\}$,
$$\left|\mathbb{E}_U\!\left[\omega^{\sum_{j=1}^{k+1} s_j H_j(X)}\right]\right| \;\le\; \eta_0, \qquad \omega = e^{2\pi i / q}. \tag{$\star$}$$
Pick any axis $d^* \in [1, k+1]$ such that $s_{d^*} \not\equiv 0 \pmod q$. Construct explicit disjoint sets $A = \{a_1, \dots, a_{m_0}\}$ and $B = \{b_1, \dots, b_{m_0}\}$ in $[1, n]^{k+1}$ by placing $a_i$ at coordinate $i$ along axis $d^*$ and $2i - 1$ along every axis $j \ne d^*$, and placing $b_i$ at coordinate $i$ along axis $d^*$ and $2i$ along every axis $j \ne d^*$ (valid since $2 m_0 \le n$). Then:
- Each pair $\{a_i, b_i\}$ shares the $i$-th $d^*$-plane, and no other $d^*$-plane meets $A \cup B$.
- For every axis $j \ne d^*$, the $2 m_0$ coordinates $\{2i - 1, 2i : 1 \le i \le m_0\}$ are pairwise distinct, so every $j$-plane contains at most one variable of $A \cup B$.

Fix any assignment $\rho \in \{-1, +1\}^{X \setminus (A \cup B)}$. Under $\rho$:
- In $H_{d^*}$, the $i$-th $d^*$-plane contributes $u_i(\rho)\, a_i b_i$, where $u_i(\rho) = \prod_{x \in X_i^{d^*} \setminus \{a_i, b_i\}} \rho(x) \in \{-1, +1\}$, while all other $d^*$-planes contribute constants depending only on $\rho$.
- In $H_j$ for every $j \ne d^*$, every $j$-plane contains at most one element of $A \cup B$, so $H_j|_\rho(a, b)$ is purely affine linear in $(a, b)$ with no cross-terms $a_i b_{i'}$.

Therefore, for every $\rho$,
$$\left(\sum_{j=1}^{k+1} s_j H_j\right)\Big|_\rho(a, b) \;\equiv\; \sum_{i=1}^{m_0} \bigl(s_{d^*} u_i(\rho)\bigr) a_i b_i + \alpha(\rho) \cdot a + \beta(\rho) \cdot b + c(\rho) \pmod q$$
for some $\alpha(\rho), \beta(\rho) \in \mathbb{Z}_q^{m_0}$ and $c(\rho) \in \mathbb{Z}_q$. Since $u_i(\rho) \in \{-1, +1\}$ and $s_{d^*} \not\equiv 0 \pmod q$, we have $w_i := s_{d^*} u_i(\rho) \not\equiv 0 \pmod q$ for every $i \in [1, m_0]$. Applying Lemma 2 with $\Sigma = \Pi = \{-1, +1\}^{m_0}$, $\theta(a) = \omega^{\alpha(\rho) \cdot a}$, $\phi(b) = \omega^{\beta(\rho) \cdot b}$, and dividing by $2^{2 m_0}$ gives
$$\left|\mathbb{E}_{(a, b) \in \{-1, +1\}^{2 m_0}}\!\left[\omega^{\left(\sum_j s_j H_j\right)|_\rho(a, b)}\right]\right| \;\le\; \cos^{m_0}\!\left(\frac{\pi}{2q}\right) \;=\; \eta_0.$$
Averaging over $\rho \sim \mathrm{Unif}(\{-1, +1\}^{X \setminus (A \cup B)})$ and applying the triangle inequality proves $(\star)$.

Now the three claims follow immediately by character orthogonality on $\mathbb{Z}_q$ and $\mathbb{Z}_q^{k+1}$:
1. For $\mathrm{HSP}_q^{k+1}$, $\mathbf{1}_{\sum_j H_j \equiv 0} - \frac{1}{q} = \frac{1}{q} \sum_{s=1}^{q-1} \omega^{s \sum_j H_j}$. Taking $\mathbb{E}_U$ and applying $(\star)$ to each of the $q - 1$ vectors $\vec{s} = (s, s, \dots, s)$ yields $\left|\Pr_U[\mathrm{HSP}_q^{k+1} = 1] - \frac{1}{q}\right| \le \frac{q-1}{q} \eta_0$.
2. For $S_{\mathrm{all}}$, $\mathbf{1}_{S_{\mathrm{all}}} - \frac{1}{q^{k+1}} = \frac{1}{q^{k+1}} \sum_{\vec{s} \in \mathbb{Z}_q^{k+1} \setminus \{\vec{0}\}} \omega^{\sum_j s_j H_j}$. Taking $\mathbb{E}_U$ and applying $(\star)$ to all $q^{k+1} - 1$ nonzero vectors $\vec{s}$ yields $\left|\Pr_U[S_{\mathrm{all}}] - \frac{1}{q^{k+1}}\right| \le \frac{q^{k+1} - 1}{q^{k+1}} \eta_0$.
3. For any $d \in [1, k+1]$, subtracting $\mathbf{1}_{E_{-d}} = \frac{1}{q^k} \sum_{\vec{s} : s_d = 0} \omega^{\sum_j s_j H_j}$ (scaled by $\frac{1}{q}$) from $\mathbf{1}_{S_{\mathrm{all}}} = \frac{1}{q^{k+1}} \sum_{\vec{s}} \omega^{\sum_j s_j H_j}$ gives
   $$\mathbf{1}_{S_{\mathrm{all}}} - \frac{1}{q}\mathbf{1}_{E_{-d}} \;=\; \frac{1}{q^{k+1}} \sum_{\substack{\vec{s} \in \mathbb{Z}_q^{k+1} \\ s_d \ne 0}} \omega^{\sum_{j=1}^{k+1} s_j H_j}.$$
   Since $E_{-d} = S_{\mathrm{all}} \sqcup S_d$, the left-hand side equals $\frac{q-1}{q}\bigl(\mathbf{1}_{S_{\mathrm{all}}} - \frac{1}{q-1}\mathbf{1}_{S_d}\bigr)$. Taking $\mathbb{E}_U$ and applying $(\star)$ to each of the $q^k(q - 1)$ vectors with $s_d \ne 0$ yields
   $$\frac{q-1}{q} \left|\Pr_U[S_{\mathrm{all}}] - \frac{1}{q-1}\Pr_U[S_d]\right| \;\le\; \frac{q^k (q - 1)}{q^{k+1}} \eta_0 \;=\; \frac{q-1}{q}\eta_0.$$
   Dividing by $\frac{q-1}{q} > 0$ proves claim 3. $\square$

---

## 4. Exact Threshold $\varepsilon^* = \frac{1}{2}$ for $\mathrm{HSP}_q^{k+1}$ (Theorem A)

Throughout Sections 4 and 5, fix integers $k \ge 1$, odd $q \ge 3$, and $n \ge 1$, and retain the notation
$$N := n^{k+1}, \qquad p := 144 k 2^k, \qquad \epsilon_k := \frac{1}{3(k+1) 2^{k+1}}, \qquad m := \left\lfloor \frac{\epsilon_k n}{4k} \right\rfloor = \left\lfloor \frac{n}{24 k(k+1) 2^k} \right\rfloor,$$
$$\eta := \cos^m\!\left(\frac{\pi}{2q}\right), \qquad \eta_0 := \cos^{\lfloor n/2 \rfloor}\!\left(\frac{\pi}{2q}\right).$$
Observe that $24 k (k+1) 2^k \ge 96 \ge 2$, so $m \le \lfloor n / 2 \rfloor$ and hence $\eta_0 \le \eta$.

### Lemma 7 (Uniform-Measure Rectangle Discrepancy for $\mathrm{HSP}_q^{k+1}$)

*Suppose $m \ge 1$, and let $f := \mathrm{HSP}_q^{k+1}$. Then for every $(k, p)$-rectangle $R(X)$,*
$$\left|\Pr_U[R \cap f^{-1}(1)] - \frac{1}{q}\Pr_U[R]\right| \;\le\; \left(1 - \frac{1}{q}\right)\eta.$$

**Proof.** Apply Lemma 5 to $R(X)$ to obtain an axis $d \in [1, k+1]$ and disjoint sets $A = \{a_1, \dots, a_m\}$, $B = \{b_1, \dots, b_m\}$ satisfying properties 1–3 of Lemma 5. By character orthogonality,
$$\Pr_U[R \cap f^{-1}(1)] - \frac{1}{q}\Pr_U[R] \;=\; \frac{1}{q} \sum_{s=1}^{q-1} \mathbb{E}_U\!\left[\mathbf{1}_{R(X) = 1} \cdot \omega^{s \sum_{j=1}^{k+1} H_j(X)}\right].$$
Fix $s \in \{1, \dots, q-1\}$ and fix any assignment $\rho \in \{-1, +1\}^{X \setminus (A \cup B)}$. By property 1 of Lemma 5, $R|_\rho(A \cup B) = \Sigma_\rho \times \Pi_\rho$ for some subsets $\Sigma_\rho, \Pi_\rho \subseteq \{-1, +1\}^m$. By properties 2 and 3 of Lemma 5,
$$H|_\rho(a, b) \;=\; \sum_{j=1}^{k+1} H_j|_\rho(a, b) \;\equiv\; \sum_{i=1}^m u_i(\rho)\,a_i b_i + \alpha(\rho) \cdot a + \beta(\rho) \cdot b + c(\rho) \pmod q,$$
where $u_i(\rho) = \prod_{x \in P_i \setminus \{a_i, b_i\}} \rho(x) \in \{-1, +1\}$. Since $s \in [1, q-1]$ and $u_i(\rho) \in \{-1, +1\}$, we have $w_i := s u_i(\rho) \not\equiv 0 \pmod q$. Applying Lemma 2 with $\theta(a) = \omega^{s \alpha(\rho) \cdot a}$ and $\phi(b) = \omega^{s \beta(\rho) \cdot b}$ gives
$$\left|\frac{1}{2^{2m}} \sum_{(a, b) \in \Sigma_\rho \times \Pi_\rho} \omega^{s H|_\rho(a, b)}\right| \;\le\; \cos^m\!\left(\frac{\pi}{2q}\right) \;=\; \eta.$$
Averaging over $\rho \in \{-1, +1\}^{X \setminus (A \cup B)}$ yields $\left|\mathbb{E}_U[\mathbf{1}_{R(X)=1}\,\omega^{s H(X)}]\right| \le \eta$ for each $s \in [1, q-1]$, and summing over $s = 1, \dots, q-1$ divided by $q$ completes the proof. $\square$

---

### Theorem A (Exact Sharp Error Threshold $\varepsilon^* = \frac{1}{2}$ for $\mathrm{HSP}_q^{k+1}$)

*Let $k \ge 1$, let $q \ge 3$ be an odd integer, and let $n$ satisfy $m \ge 1$ and $\eta_0 \le \frac{1}{2(q-1)}$ (for instance, $n \ge \max\bigl(24 k(k+1) 2^k,\; 2 q^2 \ln(2q) + 2\bigr)$ suffices). Then any randomized syntactic read-$k$-times branching program (even in the distributional model) of size $s$ computing $\mathrm{HSP}_q^{k+1}$ with error pair $(\varepsilon_1, \varepsilon_0) \in [0, 1]^2$ satisfying $\varepsilon_1 + \varepsilon_0 < 1$ obeys*
$$s \;\ge\; \frac{1}{2 k N} \left(\frac{1 - \varepsilon_1 - \varepsilon_0}{5 q \cos^m(\pi/(2q))}\right)^{1/(kp)} \;\ge\; \frac{1}{2 k N} \left(\frac{1 - \varepsilon_1 - \varepsilon_0}{5 q}\right)^{1/(kp)} \exp\!\left(\frac{m}{k p q^2}\right).$$

*In particular:*
1. *For every two-sided error $\varepsilon \in \bigl[0,\, \frac{1}{2} - \frac{5q}{2}\exp(-\frac{m}{2q^2})\bigr]$—including every constant $\varepsilon < \frac{1}{2}$ completely independent of $k$ and $q$—any randomized syntactic read-$k$-times branching program computing $\mathrm{HSP}_q^{k+1}$ requires size*
   $$s \;\ge\; \frac{1}{2 k N} \exp\!\left(\frac{m}{2 k p q^2}\right) \;=\; \exp\!\left(\Omega\!\left(\frac{N^{1/(k+1)}}{q^2 k^4 2^{2k}}\right)\right).$$
2. *Consequently, for every $k \ge 1$ and every constant $\varepsilon \in (0, 1/2)$, $\mathrm{BP}_{k+1} \not\subseteq \mathrm{BPBP}_k^{\varepsilon}$, explicitly witnessed by $\mathrm{HSP}_q^{k+1}$.*
3. *At $\varepsilon_1 + \varepsilon_0 = 1$ (in particular $\varepsilon = \frac{1}{2}$), $\mathrm{HSP}_q^{k+1}$ is trivially computed by a size-$O(1)$ randomized branching program that ignores the input and accepts with probability $1 - \varepsilon_1 = \varepsilon_0$ in the distributional model (size $1$), and in the unbiased-coin model at $\varepsilon = \frac{1}{2}$ with size $3$ (or with error pair $(\varepsilon_1, \varepsilon_0 + 2^{-r})$ in size $r + 2$ for arbitrary $(\varepsilon_1, \varepsilon_0)$ with $\varepsilon_1 + \varepsilon_0 = 1$). Thus $\varepsilon^* = \frac{1}{2}$ is exact.*

**Proof.** First check the explicit sufficient threshold on $n$: if $n \ge 2 q^2 \ln(2q) + 2$, then $\lfloor n/2 \rfloor \ge \frac{n-1}{2} > q^2 \ln(2q)$, so by Lemma 1, $\eta_0 = \cos^{\lfloor n/2 \rfloor}(\frac{\pi}{2q}) < \exp(-\lfloor n/2 \rfloor / q^2) < \frac{1}{2q} < \frac{1}{2(q-1)}$.

Let $f := \mathrm{HSP}_q^{k+1}$ and $\alpha := \Pr_U[f(X) = 1]$. By Lemma 6(1) and $\eta_0 \le \frac{1}{2(q-1)}$,
$$\left|\alpha - \frac{1}{q}\right| \;\le\; \left(1 - \frac{1}{q}\right)\eta_0 \;\le\; \frac{1}{2q},$$
so $\frac{1}{2q} \le \alpha \le \frac{3}{2q} \le \frac{1}{2}$ (as $q \ge 3$). Since $t \mapsto t(1 - t)$ is strictly increasing on $[0, \frac{1}{2}]$,
$$\alpha(1 - \alpha) \;\ge\; \frac{1}{2q}\!\left(1 - \frac{1}{2q}\right) \;\ge\; \frac{1}{2q} \cdot \frac{5}{6} \;=\; \frac{5}{12 q} \;>\; 0.$$
In particular, both $f^{-1}(1)$ and $f^{-1}(0)$ are non-empty. Let $\mu_1$ and $\mu_0$ denote the uniform probability distributions on $f^{-1}(1)$ and $f^{-1}(0)$, respectively.

Consider any $(k, p)$-rectangle $R(X)$, and write $r := \Pr_U[R]$ and $r_1 := \Pr_U[R \cap f^{-1}(1)]$. Then $\mu_1(R) = \frac{r_1}{\alpha}$ and $\mu_0(R) = \frac{r - r_1}{1 - \alpha}$, so
$$\mu_1(R) - \mu_0(R) \;=\; \frac{r_1(1 - \alpha) - (r - r_1)\alpha}{\alpha(1 - \alpha)} \;=\; \frac{r_1 - \alpha r}{\alpha(1 - \alpha)}.$$
By Lemma 7, Lemma 6(1), $r \le 1$, and $\eta_0 \le \eta$,
$$|r_1 - \alpha r| \;\le\; \left|r_1 - \frac{1}{q}r\right| + \left|\frac{1}{q} - \alpha\right| r \;\le\; \left(1 - \frac{1}{q}\right)\eta + \left(1 - \frac{1}{q}\right)\eta_0 \;\le\; 2\!\left(1 - \frac{1}{q}\right)\eta.$$
Dividing by $\alpha(1 - \alpha) \ge \frac{5}{12q}$ yields
$$\bigl|\mu_1(R) - \mu_0(R)\bigr| \;\le\; \frac{2(1 - 1/q)\eta}{5 / (12q)} \;=\; \frac{24}{5}(q - 1)\eta \;<\; 5 q \eta. \tag{A.1}$$

Now let $\mathcal{D}$ be a distributional randomized syntactic read-$k$-times BP of size at most $s$ computing $f$ with error pair $(\varepsilon_1, \varepsilon_0)$. By definition of $(\varepsilon_1, \varepsilon_0)$,
$$\mathbb{E}_{B \sim \mathcal{D}}\bigl[\mu_1(B^{-1}(1))\bigr] \;=\; \mathbb{E}_{X \sim \mu_1}\bigl[\Pr_{B \sim \mathcal{D}}[B(X) = 1]\bigr] \;\ge\; 1 - \varepsilon_1,$$
$$\mathbb{E}_{B \sim \mathcal{D}}\bigl[\mu_0(B^{-1}(1))\bigr] \;=\; \mathbb{E}_{X \sim \mu_0}\bigl[\Pr_{B \sim \mathcal{D}}[B(X) = 1]\bigr] \;\le\; \varepsilon_0.$$
By linearity of expectation,
$$\mathbb{E}_{B \sim \mathcal{D}}\bigl[\mu_1(B^{-1}(1)) - \mu_0(B^{-1}(1))\bigr] \;\ge\; 1 - \varepsilon_1 - \varepsilon_0.$$
Hence there exists a **deterministic** syntactic read-$k$-times branching program $B$ of size at most $s$ in the support of $\mathcal{D}$ satisfying
$$\mu_1(B^{-1}(1)) - \mu_0(B^{-1}(1)) \;\ge\; 1 - \varepsilon_1 - \varepsilon_0.$$
By Lemma 3, $B^{-1}(1) = \bigsqcup_{j=1}^M R_j$ is a pairwise disjoint union of $M \le (2 k N s)^{kp}$ $(k, p)$-rectangles. Summing (A.1) over $j = 1, \dots, M$ yields
$$1 - \varepsilon_1 - \varepsilon_0 \;\le\; \sum_{j=1}^M \bigl(\mu_1(R_j) - \mu_0(R_j)\bigr) \;\le\; M \cdot 5 q \eta \;\le\; (2 k N s)^{kp} \cdot 5 q \eta.$$
Rearranging for $s$ and applying Lemma 1 ($\eta = \cos^m(\frac{\pi}{2q}) \le e^{-m/q^2}$) gives
$$s \;\ge\; \frac{1}{2 k N} \left(\frac{1 - \varepsilon_1 - \varepsilon_0}{5 q \eta}\right)^{1/(kp)} \;\ge\; \frac{1}{2 k N} \left(\frac{1 - \varepsilon_1 - \varepsilon_0}{5 q}\right)^{1/(kp)} \exp\!\left(\frac{m}{k p q^2}\right).$$

For part 1, if $\varepsilon_1 = \varepsilon_0 = \varepsilon \le \frac{1}{2} - \frac{5q}{2}\exp(-\frac{m}{2q^2})$, then $1 - 2\varepsilon \ge 5q\exp(-\frac{m}{2q^2})$, so $\frac{1 - 2\varepsilon}{5q\eta} \ge \exp(\frac{m}{2q^2})$ and $s \ge \frac{1}{2kN}\exp(\frac{m}{2kpq^2})$. Whenever $n \ge 48 k(k+1) 2^k$, we have $m \ge \frac{n}{48 k(k+1) 2^k}$ and
$$\frac{m}{2 k p q^2} \;\ge\; \frac{n}{48 k(k+1) 2^k \cdot 288 k^2 2^k q^2} \;=\; \frac{n}{13824\, q^2 k^3(k+1) 2^{2k}} \;\ge\; \frac{n}{27648\, q^2 k^4 2^{2k}},$$
yielding $s = \exp\bigl(\Omega(N^{1/(k+1)} / (q^2 k^4 2^{2k}))\bigr)$. Parts 2 and 3 follow immediately (combining with TR98-002 Theorem 2). $\square$

---

## 5. Exact Threshold $\varepsilon^* = \frac{1}{k+2}$ and Complete Pareto Frontier for $\mathrm{CHSP}_q^{k+1}$ (Theorem B)

### Lemma 8 (Exact Single-Axis Rectangle Discrepancy for $\mathrm{CHSP}_q^{k+1}$)

*Suppose $m \ge 1$. Then for every $(k, p)$-rectangle $R(X)$, there exists an axis $d = d(R) \in [1, k+1]$ such that*
$$\left|\Pr_U[R \cap S_{\mathrm{all}}] - \frac{1}{q - 1}\Pr_U[R \cap S_d]\right| \;\le\; \eta \;=\; \cos^m\!\left(\frac{\pi}{2q}\right).$$

**Proof.** Apply Lemma 5 to $R(X)$ to obtain an axis $d \in [1, k+1]$ and disjoint sets $A = \{a_1, \dots, a_m\}$, $B = \{b_1, \dots, b_m\}$ satisfying properties 1–3 of Lemma 5. Recall the exact Fourier identity from the proof of Lemma 6(3):
$$\mathbf{1}_{S_{\mathrm{all}}}(X) - \frac{1}{q}\mathbf{1}_{E_{-d}}(X) \;=\; \frac{1}{q^{k+1}} \sum_{\substack{\vec{s} \in \mathbb{Z}_q^{k+1} \\ s_d \ne 0}} \omega^{\sum_{j=1}^{k+1} s_j H_j(X)}.$$
Multiplying by $\mathbf{1}_{R(X) = 1}$, taking expectations under $U$, and using $E_{-d} = S_{\mathrm{all}} \sqcup S_d$ yields
$$\frac{q - 1}{q}\!\left(\Pr_U[R \cap S_{\mathrm{all}}] - \frac{1}{q - 1}\Pr_U[R \cap S_d]\right) \;=\; \frac{1}{q^{k+1}} \sum_{\substack{\vec{s} \in \mathbb{Z}_q^{k+1} \\ s_d \ne 0}} \mathbb{E}_U\!\left[\mathbf{1}_{R(X) = 1} \cdot \omega^{\sum_{j=1}^{k+1} s_j H_j(X)}\right]. \tag{B.1}$$
Fix any $\vec{s} = (s_1, \dots, s_{k+1}) \in \mathbb{Z}_q^{k+1}$ with $s_d \not\equiv 0 \pmod q$, and fix any assignment $\rho \in \{-1, +1\}^{X \setminus (A \cup B)}$. By property 1 of Lemma 5, $R|_\rho(A \cup B) = \Sigma_\rho \times \Pi_\rho \subseteq \{-1, +1\}^m \times \{-1, +1\}^m$. By properties 2 and 3 of Lemma 5:
- $H_d|_\rho(a, b) \equiv \sum_{i=1}^m u_i(\rho)\,a_i b_i + c_d(\rho) \pmod q$ with $u_i(\rho) = \prod_{x \in P_i \setminus \{a_i, b_i\}} \rho(x) \in \{-1, +1\}$;
- for every $j \ne d$, every $j$-plane contains at most one variable of $A \cup B$, so $H_j|_\rho(a, b)$ is purely affine linear in $(a, b)$ with no cross-terms $a_i b_{i'}$.

Therefore,
$$\left(\sum_{j=1}^{k+1} s_j H_j\right)\Big|_\rho(a, b) \;\equiv\; \sum_{i=1}^m \bigl(s_d u_i(\rho)\bigr) a_i b_i + \alpha_{\vec{s}}(\rho) \cdot a + \beta_{\vec{s}}(\rho) \cdot b + c_{\vec{s}}(\rho) \pmod q,$$
where $w_i := s_d u_i(\rho) \not\equiv 0 \pmod q$ for every $i \in [1, m]$. Applying Lemma 2 with $\theta(a) = \omega^{\alpha_{\vec{s}}(\rho) \cdot a}$ and $\phi(b) = \omega^{\beta_{\vec{s}}(\rho) \cdot b}$, dividing by $2^{2m}$, and averaging over $\rho$ yields
$$\left|\mathbb{E}_U\!\left[\mathbf{1}_{R(X) = 1} \cdot \omega^{\sum_{j=1}^{k+1} s_j H_j(X)}\right]\right| \;\le\; \cos^m\!\left(\frac{\pi}{2q}\right) \;=\; \eta.$$
There are precisely $q^k (q - 1)$ vectors $\vec{s} \in \mathbb{Z}_q^{k+1}$ with $s_d \ne 0$. Applying the triangle inequality to (B.1) gives
$$\frac{q - 1}{q} \left|\Pr_U[R \cap S_{\mathrm{all}}] - \frac{1}{q - 1}\Pr_U[R \cap S_d]\right| \;\le\; \frac{q^k (q - 1)}{q^{k+1}} \eta \;=\; \frac{q - 1}{q} \eta.$$
Dividing both sides by $\frac{q - 1}{q} > 0$ completes the proof. $\square$

---

### Theorem B (Exact Sharp Error Threshold $\varepsilon^* = \frac{1}{k+2}$ and Complete Pareto Frontier for $\mathrm{CHSP}_q^{k+1}$)

*Let $k \ge 1$ and let $q \ge 3$ be an odd integer.*

#### Part 1 (Exponential Lower Bound Strictly Below the Frontier $\varepsilon_1 + (k+1)\varepsilon_0 = 1$)

*Suppose $n$ satisfies $m \ge 1$ and $\eta_0 \le \frac{1}{3 q^{k+1}}$ (for instance, $n \ge \max\bigl(24 k(k+1) 2^k,\; 2 q^2 \ln(3 q^{k+1}) + 2\bigr)$ suffices). Then any randomized syntactic read-$k$-times branching program (even in the distributional model) of size $s$ computing $\mathrm{CHSP}_q^{k+1}$ with error pair $(\varepsilon_1, \varepsilon_0) \in [0, 1]^2$ satisfying $\varepsilon_1 + (k+1)\varepsilon_0 < 1$ obeys*
$$s \;\ge\; \frac{1}{2 k N} \left(\frac{1 - \varepsilon_1 - (k+1)\varepsilon_0}{3 q^{k+1} \cos^m(\pi/(2q))}\right)^{1/(kp)} \;\ge\; \frac{1}{2 k N} \left(\frac{1 - \varepsilon_1 - (k+1)\varepsilon_0}{3 q^{k+1}}\right)^{1/(kp)} \exp\!\left(\frac{m}{k p q^2}\right).$$

*In particular:*
- *For every two-sided error $\varepsilon \in \bigl[0,\, \frac{1}{k+2} - \frac{3 q^{k+1}}{k+2} \exp(-\frac{m}{2 q^2})\bigr]$—including every $\varepsilon < \frac{1}{k+2}$ independent of $q$—any randomized syntactic read-$k$-times branching program computing $\mathrm{CHSP}_q^{k+1}$ requires size*
  $$s \;\ge\; \frac{1}{2 k N} \exp\!\left(\frac{m}{2 k p q^2}\right) \;=\; \exp\!\left(\Omega\!\left(\frac{N^{1/(k+1)}}{q^2 k^4 2^{2k}}\right)\right).$$
- *For coRP-type one-sided error ($\varepsilon_1 = 0$), every $\varepsilon_0 < \frac{1}{k+1}$ requires exponential size; for RP-type one-sided error ($\varepsilon_0 = 0$), every $\varepsilon_1 < 1$ requires exponential size.*

#### Part 2 (Matching Linear-Size Upper Bound on the Frontier $\varepsilon_1 + (k+1)\varepsilon_0 = 1$)

*For all integers $k \ge 1$, $q \ge 3$, $n \ge 1$, and every $(\varepsilon_1, \varepsilon_0) \in [0, 1]^2$ satisfying $\varepsilon_1 + (k+1)\varepsilon_0 = 1$:*
1. *(Distributional model — exact error):* $\mathrm{CHSP}_q^{k+1}$ *is computed with error pair $(\varepsilon_1, \varepsilon_0)$ by a probability distribution over $k + 2$ deterministic syntactic read-$k$-times branching programs (each chaining $k$ leveled oblivious read-once blocks, plus the $1$-node constant-$0$ BP), each of size at most $2 k q N + 2$. In particular, exact two-sided error $\varepsilon = \frac{1}{k+2}$ and exact coRP one-sided error $\varepsilon_0 = \frac{1}{k+1}$ are achieved in size $\le 2 k q N + 2$.*
2. *(Unbiased stochastic-variable model — read-once in stochastic variables):* *For every integer $r \ge 1$, $\mathrm{CHSP}_q^{k+1}$ is computed with error pair $(\varepsilon_1,\, \varepsilon_0 + 2^{-r})$ (strictly less than $\varepsilon_0 + 2^{-r}$ on false positives, and exact $(\varepsilon_1, \varepsilon_0)$ whenever $\varepsilon_1 2^r, \varepsilon_0 2^r \in \mathbb{Z}$) by a randomized syntactic read-$k$-times branching program of size at most*
   $$2 k (k+1) q N + (k+1) r + 2,$$
   *in which every directed source-to-sink path reads each input variable at most $k$ times and each stochastic variable at most once. In particular:*
   - *Whenever $k + 2$ is a power of $2$, setting $r = \log_2(k+2)$ yields exact two-sided error $\frac{1}{k+2}$ in size at most $2k(k+1)qN + (k+1)\log_2(k+2) + 2$;*
   - *For all $k \ge 1$, setting $r = N$ yields **linear size** $O(k^2 q N)$ with two-sided error at most $\frac{1}{k+2} + 2^{-N}$.*

---

**Proof of Theorem B, Part 1 (Lower Bound).** First verify the sufficient condition on $n$: if $n \ge 2 q^2 \ln(3 q^{k+1}) + 2$, then $\lfloor n/2 \rfloor \ge \frac{n-1}{2} > q^2 \ln(3 q^{k+1})$, so Lemma 1 gives $\eta_0 < \exp(-\lfloor n/2 \rfloor / q^2) < \frac{1}{3 q^{k+1}}$.

Write $\alpha_{\mathrm{all}} := \Pr_U[S_{\mathrm{all}}]$ and $\alpha_d := \Pr_U[S_d]$ for $d \in [1, k+1]$. By Lemma 6(2)–(3) and $\eta_0 \le \frac{1}{3 q^{k+1}}$:
$$\alpha_{\mathrm{all}} \;\ge\; \frac{1}{q^{k+1}} - \left(1 - \frac{1}{q^{k+1}}\right)\eta_0 \;>\; \frac{1}{q^{k+1}} - \frac{1}{3 q^{k+1}} \;=\; \frac{2}{3 q^{k+1}} \;>\; 0,$$
and for every $d \in [1, k+1]$,
$$\alpha_d \;\ge\; (q - 1)(\alpha_{\mathrm{all}} - \eta_0) \;>\; (q - 1)\!\left(\frac{2}{3 q^{k+1}} - \frac{1}{3 q^{k+1}}\right) \;=\; \frac{q - 1}{3 q^{k+1}} \;>\; 0.$$
Hence $S_{\mathrm{all}}$ and all $S_1, \dots, S_{k+1}$ are non-empty. Let $\mu_{\mathrm{all}}$ be the uniform probability distribution on $S_{\mathrm{all}}$, and let $\mu_r$ be the uniform probability distribution on $S_r$ for each $r \in [1, k+1]$.

Consider any $(k, p)$-rectangle $R(X)$. By Lemma 8, there exists an axis $d = d(R) \in [1, k+1]$ such that writing $p_{\mathrm{all}} := \Pr_U[R \cap S_{\mathrm{all}}]$ and $p_d := \Pr_U[R \cap S_d]$, we have
$$\left|p_{\mathrm{all}} - \frac{p_d}{q - 1}\right| \;\le\; \eta.$$
Since $\mu_r(R) \ge 0$ for all $r \ne d$, we may drop all terms $r \ne d$ to bound
$$\mu_{\mathrm{all}}(R) - \sum_{r=1}^{k+1} \mu_r(R) \;\le\; \mu_{\mathrm{all}}(R) - \mu_d(R) \;=\; \frac{p_{\mathrm{all}}}{\alpha_{\mathrm{all}}} - \frac{p_d}{\alpha_d} \;=\; \frac{p_{\mathrm{all}}\alpha_d - p_d \alpha_{\mathrm{all}}}{\alpha_{\mathrm{all}} \alpha_d}.$$
Rewrite the numerator identically as
$$p_{\mathrm{all}}\alpha_d - p_d \alpha_{\mathrm{all}} \;=\; \left(p_{\mathrm{all}} - \frac{p_d}{q - 1}\right)\alpha_d - p_d\left(\alpha_{\mathrm{all}} - \frac{\alpha_d}{q - 1}\right).$$
Using Lemma 8, Lemma 6(3), $0 \le p_d \le \alpha_d$, and $\eta_0 \le \eta$,
$$p_{\mathrm{all}}\alpha_d - p_d \alpha_{\mathrm{all}} \;\le\; \eta\,\alpha_d + p_d\,\eta_0 \;\le\; (\eta + \eta_0)\alpha_d \;\le\; 2\eta\,\alpha_d.$$
Dividing by $\alpha_{\mathrm{all}}\alpha_d > 0$ cancels $\alpha_d$ completely, and substituting $\alpha_{\mathrm{all}} > \frac{2}{3 q^{k+1}}$ gives
$$\mu_{\mathrm{all}}(R) - \sum_{r=1}^{k+1} \mu_r(R) \;\le\; \frac{2 \eta}{\alpha_{\mathrm{all}}} \;<\; 3 q^{k+1} \eta. \tag{B.2}$$

Now let $\mathcal{D}$ be a distributional randomized syntactic read-$k$-times BP of size at most $s$ computing $f := \mathrm{CHSP}_q^{k+1}$ with error pair $(\varepsilon_1, \varepsilon_0)$. Because $S_{\mathrm{all}} = f^{-1}(1)$ and $S_r \subseteq f^{-1}(0)$ for every $r \in [1, k+1]$, we have
$$\mathbb{E}_{B \sim \mathcal{D}}\bigl[\mu_{\mathrm{all}}(B^{-1}(1))\bigr] \;\ge\; 1 - \varepsilon_1, \qquad \mathbb{E}_{B \sim \mathcal{D}}\bigl[\mu_r(B^{-1}(1))\bigr] \;\le\; \varepsilon_0 \quad (\forall r \in [1, k+1]).$$
By linearity of expectation,
$$\mathbb{E}_{B \sim \mathcal{D}}\!\left[\mu_{\mathrm{all}}(B^{-1}(1)) - \sum_{r=1}^{k+1} \mu_r(B^{-1}(1))\right] \;\ge\; 1 - \varepsilon_1 - (k+1)\varepsilon_0.$$
Hence there exists a **deterministic** syntactic read-$k$-times branching program $B$ of size at most $s$ in the support of $\mathcal{D}$ such that
$$\mu_{\mathrm{all}}(B^{-1}(1)) - \sum_{r=1}^{k+1} \mu_r(B^{-1}(1)) \;\ge\; 1 - \varepsilon_1 - (k+1)\varepsilon_0.$$
By Lemma 3, $B^{-1}(1) = \bigsqcup_{j=1}^M R_j$ is a pairwise disjoint union of $M \le (2 k N s)^{kp}$ $(k, p)$-rectangles. Summing (B.2) over $j = 1, \dots, M$ gives
$$1 - \varepsilon_1 - (k+1)\varepsilon_0 \;\le\; \sum_{j=1}^M \left(\mu_{\mathrm{all}}(R_j) - \sum_{r=1}^{k+1} \mu_r(R_j)\right) \;\le\; M \cdot 3 q^{k+1} \eta \;\le\; (2 k N s)^{kp} \cdot 3 q^{k+1} \eta.$$
Rearranging for $s$ and applying Lemma 1 ($\eta \le e^{-m/q^2}$) yields
$$s \;\ge\; \frac{1}{2 k N}\left(\frac{1 - \varepsilon_1 - (k+1)\varepsilon_0}{3 q^{k+1} \eta}\right)^{1/(kp)} \;\ge\; \frac{1}{2 k N}\left(\frac{1 - \varepsilon_1 - (k+1)\varepsilon_0}{3 q^{k+1}}\right)^{1/(kp)} \exp\!\left(\frac{m}{k p q^2}\right).$$
When $\varepsilon_1 = \varepsilon_0 = \varepsilon \le \frac{1}{k+2} - \frac{3 q^{k+1}}{k+2} \exp(-\frac{m}{2 q^2})$, we have $1 - (k+2)\varepsilon \ge 3 q^{k+1}\exp(-\frac{m}{2q^2})$, giving $s \ge \frac{1}{2kN}\exp(\frac{m}{2kpq^2}) = \exp\bigl(\Omega(N^{1/(k+1)} / (q^2 k^4 2^{2k}))\bigr)$, as in Theorem A. The one-sided error bounds follow by setting $\varepsilon_1 = 0$ or $\varepsilon_0 = 0$. $\square$

---

**Proof of Theorem B, Part 2 (Matching Linear-Size Upper Bound).**

**Step 1 (Deterministic read-once BP $P_d$ for $H_d(X) \equiv 0 \pmod q$).** Fix an axis $d \in [1, k+1]$. Order the $n$ $d$-planes $X_1^d, \dots, X_n^d$, and within each $d$-plane $X_i^d$, order its $n^k$ variables as $x_{i, 1}, \dots, x_{i, n^k}$. Construct a leveled oblivious read-once deterministic BP $P_d$ that scans the variables in this fixed order while maintaining:
- the running sum $S \in \mathbb{Z}_q$ of the products of all completed $d$-planes $X_1^d, \dots, X_{i-1}^d$ (at $i = 1$, $S = 0$ is fixed);
- the running partial product $P \in \{-1, +1\}$ of the variables already read in the current $d$-plane $X_i^d$ (at $j = 1$, $P = +1$ is fixed).

Upon reading $x_{i, j} = b \in \{-1, +1\}$ at state $(S, P)$: if $j < n^k$, transition to $(S, P \cdot b)$ at position $(i, j+1)$; if $j = n^k$ and $i < n$, transition to $(S + P \cdot b \bmod q,\, +1)$ at position $(i+1, 1)$; if $j = n^k$ and $i = n$, transition to the $1$-sink if $S + P \cdot b \equiv 0 \pmod q$ and to the $0$-sink otherwise. Every source-to-sink path reads each variable $x \in X$ **exactly once**, and the number of internal nodes of $P_d$ is
$$1 + 2(n^k - 1) + (n - 1)\bigl(q + 2q(n^k - 1)\bigr) \;=\; (2 n^k - 1)\bigl(1 + (n - 1)q\bigr) \;\le\; 2 q n^{k+1} \;=\; 2 q N$$
(since $1 + (n - 1)q = nq - (q - 1) < nq$ for $q \ge 3$, and for $n = 1$ the left-hand side is $1 \le 2q$).

**Step 2 (Deterministic read-$k$-times BP $B_{d^*}$ checking $k$ axes).** For each $d^* \in [1, k+1]$, let $B_{d^*}$ be the deterministic BP obtained by sequentially chaining the $k$ read-once BPs $\{P_d : d \in [1, k+1] \setminus \{d^*\}\}$: identify the $1$-sink of each block with the source of the next block, and merge all $0$-sinks into a single $0$-sink. Then:
- $B_{d^*}(X) = 1 \iff \forall d \ne d^*,\; H_d(X) \equiv 0 \pmod q$;
- $B_{d^*}$ is a DAG with at most $2 k q N$ internal nodes (total size $\le 2 k q N + 2$);
- every directed path passes through each of the $k$ read-once blocks at most once, so $B_{d^*}$ is **syntactic read-$k$-times** (chaining $k$ leveled oblivious read-once blocks, with early rejection to the merged $0$-sink).

Also let $B_0$ be the $1$-node constant-$0$ branching program (a single $0$-sink).

**Step 3 (Distributional model).** Given $(\varepsilon_1, \varepsilon_0) \in [0, 1]^2$ with $\varepsilon_1 + (k+1)\varepsilon_0 = 1$, define $\mathcal{D}$ by selecting $B_0$ with probability $\varepsilon_1$ and each $B_{d^*}$ ($d^* \in [1, k+1]$) with probability $\varepsilon_0$. Every BP in the support of $\mathcal{D}$ has size at most $2 k q N + 2$. For any input $X \in \{-1, +1\}^X$:
- If $\mathrm{CHSP}_q^{k+1}(X) = 1$, then $B_0(X) = 0$ and $B_{d^*}(X) = 1$ for every $d^* \in [1, k+1]$, so $\Pr[B(X) = 0] = \varepsilon_1$.
- If $\mathrm{CHSP}_q^{k+1}(X) = 0$, then $F(X) := \{d \in [1, k+1] : H_d(X) \not\equiv 0 \pmod q\}$ has $|F(X)| \ge 1$. Now $B_{d^*}(X) = 1$ holds if and only if $F(X) \subseteq \{d^*\}$. If $|F(X)| \ge 2$, then no $B_{d^*}$ accepts ($\Pr[B(X) = 1] = 0$); if $|F(X)| = 1$, say $F(X) = \{d_0\}$, then only $B_{d_0}$ accepts ($\Pr[B(X) = 1] = \varepsilon_0$).

Thus $\mathcal{D}$ computes $\mathrm{CHSP}_q^{k+1}$ with exact error pair $(\varepsilon_1, \varepsilon_0)$.

**Step 4 (Unbiased stochastic-variable model via a leveled dyadic-interval selector DAG).** Let $r \ge 1$ be any integer. Identify each coin string $z = (z_1, \dots, z_r) \in \{0, 1\}^r$ with the integer $\mathrm{val}(z) := \sum_{j=1}^r z_j 2^{r-j} \in \{0, 1, \dots, 2^r - 1\}$. Define $k + 3$ integer thresholds
$$T_0 := 0, \qquad T_c := \left\lfloor \bigl(\varepsilon_1 + (c - 1)\varepsilon_0\bigr) 2^r \right\rfloor \quad (1 \le c \le k+1), \qquad T_{k+2} := 2^r,$$
partitioning $\{0, 1, \dots, 2^r - 1\}$ into $k + 2$ contiguous (possibly empty) intervals $I_c := [T_c, T_{c+1}) \cap \mathbb{Z}$ for $c \in \{0, 1, \dots, k+1\}$. We bound their sizes:
- $|I_0| = T_1 = \lfloor \varepsilon_1 2^r \rfloor \le \varepsilon_1 2^r$, with equality whenever $\varepsilon_1 2^r \in \mathbb{Z}$.
- For every $c \in \{1, \dots, k\}$, using the identity $\lfloor \alpha + \beta \rfloor - \lfloor \alpha \rfloor \le \lceil \beta \rceil < \beta + 1$,
  $$|I_c| \;=\; T_{c+1} - T_c \;\le\; \lceil \varepsilon_0 2^r \rceil \;<\; \varepsilon_0 2^r + 1.$$
- For $c = k + 1$, since $\varepsilon_1 + k \varepsilon_0 = 1 - \varepsilon_0$, we have $|I_{k+1}| = 2^r - \lfloor (1 - \varepsilon_0) 2^r \rfloor = \lceil \varepsilon_0 2^r \rceil < \varepsilon_0 2^r + 1$.
- If both $\varepsilon_1 2^r \in \mathbb{Z}$ and $\varepsilon_0 2^r \in \mathbb{Z}$, then $|I_0| = \varepsilon_1 2^r$ and $|I_c| = \varepsilon_0 2^r$ for all $c \in [1, k+1]$ exactly.

Now build a leveled read-once branching program (selector DAG) on $z_1, \dots, z_r$ that routes every $z \in I_c$ to the entry node $e_c$ of $B_c$ (where $e_0$ is the shared $0$-sink and $e_1, \dots, e_{k+1}$ are the sources of disjoint copies of $B_1, \dots, B_{k+1}$ sharing one $1$-sink and one $0$-sink). For each level $j \in \{0, 1, \dots, r - 1\}$ and prefix $P \in \{0, 1, \dots, 2^j - 1\}$, let $J(P) := [P \cdot 2^{r-j},\, (P + 1) \cdot 2^{r-j})$ be its dyadic interval:
- Create a stochastic node $(j, P)$ labeled $z_{j+1}$ **if and only if** $J(P)$ is not contained in any single interval $I_c$, i.e., if and only if at least one threshold $T_c$ ($1 \le c \le k+1$) lies strictly inside $J(P)$: $P \cdot 2^{r-j} < T_c < (P+1)\cdot 2^{r-j}$. (If $J(0) = [0, 2^r)$ already lies inside a single $I_c$, no stochastic nodes are created and $e_c$ itself serves as the source.)
- From each active node $(j, P)$, on $z_{j+1} = b \in \{0, 1\}$, let $P' = 2P + b$: if $J(P')$ at level $j + 1$ lies inside a unique interval $I_c$ (automatic when $j + 1 = r$), direct the edge to $e_c$; otherwise direct it to the active node $(j+1, P')$.

Because the $2^j$ intervals $J(P)$ at level $j$ are pairwise disjoint, each of the $k + 1$ thresholds $T_1, \dots, T_{k+1}$ can lie strictly inside at most one interval $J(P)$ at level $j$. Hence each level $j \in \{0, \dots, r-1\}$ contains at most $k + 1$ stochastic nodes, so the selector DAG has **at most $(k+1)r$ stochastic nodes** in total. Every directed source-to-sink path reads each stochastic variable $z_j$ at most **once** and enters a single $B_c$, thus reading each input variable at most **$k$ times**. The total node count is at most
$$(k+1) \cdot 2 k q N + (k+1) r + 2 \;=\; 2 k (k+1) q N + (k+1) r + 2.$$
Finally, for every input $X$: if $\mathrm{CHSP}_q^{k+1}(X) = 1$, the rejection probability is $|I_0|/2^r \le \varepsilon_1$; if $\mathrm{CHSP}_q^{k+1}(X) = 0$, the acceptance probability is at most $\max_{1 \le c \le k+1} |I_c|/2^r \le \lceil \varepsilon_0 2^r \rceil / 2^r < \varepsilon_0 + 2^{-r}$ (and equals $\varepsilon_0$ when $\varepsilon_0 2^r \in \mathbb{Z}$). Setting $\varepsilon_1 = \varepsilon_0 = \frac{1}{k+2}$ gives the claimed bounds. $\square$

---

## 6. Remarks and Computational Verification

1. **Exponential error-threshold jump (failure of probability amplification for all $k \ge 1$).** Theorem B shows that for every fixed $k \ge 1$ and odd $q \ge 3$, $\mathrm{CHSP}_q^{k+1}$ exhibits a sharp exponential jump in randomized syntactic read-$k$-times branching program size across $\varepsilon^* = \frac{1}{k+2}$: linear size $O(k^2 q N)$ suffices at two-sided error $\frac{1}{k+2} + 2^{-N}$, whereas exponential size $\exp(\Omega(N^{1/(k+1)}))$ is necessary at every two-sided error $\varepsilon < \frac{1}{k+2}$ (even $\frac{1}{k+2} - \exp(-\Omega(N^{1/(k+1)}))$). This generalizes Sauerhoff's read-once ($k = 1$) non-amplification phenomenon to every level $k \ge 1$ of the read-$k$ hierarchy via Thathachar's exact benchmark predicate.
2. **Exactness at $\varepsilon = \frac{1}{k+2}$ in the unbiased-coin model when $k+2$ is not a power of $2$.** If an unbiased-coin randomized read-$k$-times BP has size $s$, it queries at most $r \le s$ stochastic variables, so every acceptance probability is a multiple of $2^{-r}$. When $k+2$ is not a power of $2$, achieving two-sided error $\le \frac{1}{k+2}$ forces the actual error to be at most $\frac{\lfloor 2^r/(k+2) \rfloor}{2^r} \le \frac{1 - 2^{-r}}{k+2}$, so $1 - (k+2)\varepsilon \ge 2^{-r} \ge 2^{-s}$. Plugging this into Theorem B Part 1 yields $s \ln 2 + kp \ln(2kNs) + \ln(3q^{k+1}) \ge m / q^2$, hence $s = \Omega(m / q^2)$—which is consistent with the fact that $r = \Theta(n / q^2)$ unbiased coins suffice to bring the dyadic-selector excess $2^{-r}$ below $2^{-\Omega(n/q^2)}$ in linear size $O(k^2 q N)$.
3. **Mechanical verification.** The companion pure-stdlib exact verifier [`verify.py`](./verify.py) (strictly integer and `Fraction` arithmetic, zero `float`/`complex`/`random`) mechanically verifies:
   - the rational cosine inequality of Lemma 1 for all odd $q \in [3, 101]$ and the exact rational variance and density algebra of Lemmas 4–5 and Theorems A–B for $k \in [1, 12]$;
   - the bilinear discrepancy bound of Lemma 2 across odd moduli $q \in \{3, 5, 7, 9\}$ (including composite odd $q = 9$ and the exact constant $4\cos^2(\pi/6) = 3$ at $q = 3$) over $> 10{,}000$ subset pairs (exhaustive over all nonempty subsets for $m = 1, 2$);
   - the multiset-uniformization and pairwise-disjoint $(k, p)$-rectangle decomposition algorithm of Lemma 3 on concrete non-uniform syntactic read-$k$-times BPs ($k = 1, 2, 3$), checking functional equivalence, edge-by-edge multiset uniformity, size $\le 2kNs$, variable-support dependence, and disjoint partitioning exhaustively over all $2^N$ inputs;
   - the greedy disjoint-pair extraction of Lemma 5 on concrete $2$D and $3$D grids;
   - the global density and pseudo-rectangle discrepancy bounds of Lemmas 6–8 exhaustively over all $2^N$ inputs on small hypercubes up to $4 \times 4$ ($65{,}536$ inputs);
   - the complete unbiased-coin randomized syntactic read-$k$-times BP upper-bound construction of Theorem B Part 2 (including the leveled $(k+1)r$-node selector DAG, DAG-DP verification of syntactic read-$k$ on $X$ and read-once on $Z$, and exact error verification over all $2^N$ inputs and all coin strings on small instances, including exact $\varepsilon = 1/4$ at $k = 2, r = 2$ and exact coRP error $(0, 1/2)$ at $k = 1, r = 1$).
