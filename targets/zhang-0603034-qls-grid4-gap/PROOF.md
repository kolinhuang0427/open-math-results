# Tight Quantum Query Complexity of Local Search on $[n]^4$ and $[n]^5$

**Target:** `targets/zhang-0603034-qls-grid4-gap`  
**Status Label:** Written proof, internally audited (blind Pro audit `audit-118` Pass 2 PASS in `AUDIT.md`; independent Gate 1 exact verifier `check-78` PASS in `notes/check-78-verify.py`; Gate 5 coordinator-verified; not externally peer reviewed).

## 1. Problem Statement and Primary Sources

We resolve the remaining $d \ge 4$ grid gaps for Quantum Local Search posed by Shengyu Zhang in:

- **Preprint (primary cached source):** S. Zhang, *"New upper and lower bounds for randomized and quantum Local Search"*, `arXiv:quant-ph/0603034` (March 2006), `LocalSearch.tex` §1 (L132–160, L189–193) and §6 *"Open problems: remaining gaps"* (L2038–2069).
- **Conference version:** S. Zhang, *"New upper and lower bounds for randomized and quantum local search"*, *Proceedings of the 38th Annual ACM Symposium on Theory of Computing (STOC 2006)*, pp. 634–643, `DOI:10.1145/1132516.1132605`.
- **Journal version:** S. Zhang, *"Tight Bounds for Randomized and Quantum Local Search"*, *SIAM Journal on Computing* **39**(3):948–977 (2009), `DOI:10.1137/06066775x`.

### Verbatim Primary-Source Problem Statements

From `arXiv:quant-ph/0603034` (`LocalSearch.tex` §1 L132–135, L189–193, and §6 L2038–2069):

> "Precisely, Local Search on an undirected graph $G = (V, E)$ is defined as follows. Given a function $f : V \to \mathbb{N}$, find a vertex $v \in V$ such that $f(v) \le f(w)$ for all neighbors $w$ of $v$."
>
> "3. What are the final values of $QLS$ and $RLS$ on $\mathbb{B}^n$ and $[n]^d$? remains an open problem, explicitly stated in an earlier version of [Aa04] and also (partially) in [SS04a]."
>
> "We list those grids on which the query complexities of Local Search still have gaps."
>
> | $d =$ | $2$ | $3$ | $4$ | $5$ |
> |---|---|---|---|---|
> | old $QLS$ | $[\Omega(n^{1/4}), O(n^{2/3})]$ | $[\tilde{\Omega}(n^{1/4}), O(n)]$ | $[\tilde{\Omega}(n^{1/2}), O(n^{4/3})]$ | $[\tilde{\Omega}(n^{3/4}), O(n^{5/3})]$ |
> | new $QLS$ | $[\Omega(n^{2/5}), O(n^{1/2})]$ | $[\Omega(n^{3/4}), O(n)]$ | $[\Omega(n^{6/5}), O(n^{4/3})]$ | $[\Omega(n^{5/3}/(\log n)^{1/3}), O(n^{5/3})]$ |
> | remaining gap | $n^{1/10}\ (= N^{1/20})$ | $n^{1/4}\ (= N^{1/12})$ | $n^{2/15}\ (= N^{1/30})$ | $(\log n)^{1/3}\ (= (\log N)^{1/3})$ |
>
> "where $N = n^d$ is the number of the vertices in the grid."

From Zhang's journal version (*SIAM J. Comput.* **39**(3):948–977, 2009, §6):

> "An immediate open question is to close the remaining gaps for the low-dimensional grids. As mentioned in section 1, three of the four gaps were almost closed by Sun and Yao recently [22]; **the only remaining one is $QLS([n]^4)$.**"

### Definitions and Prior State of the Art

- **$d$-dimensional grid $[n]^d$:** The graph with vertex set $V = \{1, 2, \dots, n\}^d$ ($N = n^d$ vertices, maximum degree $\delta = 2d$) in which $u, v \in V$ are adjacent iff $\|u - v\|_1 = 1$.
- **Quantum query model and $QLS(G)$:** Given a graph $G = (V, E)$ and an input function $f : V \to \mathbb{N}$ (equivalently $f : V \to \mathbb{R}$, represented in binary on an answer register), the algorithm accesses $f$ via the standard unitary query oracle
  $$O_f \, |v, a, z\rangle = |v, a \oplus f(v), z\rangle$$
  interleaved with arbitrary input-independent unitaries, followed by a POVM measurement $\{E_v\}_{v \in V}$ outputting a vertex $v \in V$. The bounded-error quantum query complexity $QLS(G)$ is the minimum number of queries to $O_f$ required to output a local minimum of $f$ with probability at least $2/3$ (error $\epsilon \le 1/3$) on every input $f$.
- **Prior upper and lower bounds:**
  - **Upper bound (Aaronson, *STOC 2004* / *SIAM J. Comput.* 2006):** For every $N$-vertex graph $G$ of maximum degree $\delta$, $QLS(G) = O(N^{1/3}\delta^{1/6})$; in particular, for every fixed $d \ge 1$, $QLS([n]^d) = O(n^{d/3})$. (For $d = 2$, Zhang [2006/2009] and Verhoeven [2006] gave $O(\sqrt{n}(\log\log n)^{O(1)})$.)
  - **High-dimensional grids $d \ge 6$ (Zhang, 2006/2009):** $QLS([n]^d) = \Theta(n^{d/3})$ (already closed).
  - **Low-dimensional grids $d = 2, 3$ (Sun–Yao, *FOCS 2006*, `DOI:10.1109/focs.2006.57`; *Algorithmica* 55(3):576–600, 2009, `DOI:10.1007/s00453-008-9170-6`):** $QLS([n]^2) = \Omega(n^{1/2-\delta})$ and $QLS([n]^3) = \Omega(n^{1-\delta})$ for every fixed $\delta > 0$.
  - **Open gaps resolved here:** $QLS([n]^4) \in [\Omega(n^{6/5}), O(n^{4/3})]$ (polynomial gap $n^{2/15}$) and $QLS([n]^5) \in [\Omega(n^{5/3}/(\log n)^{1/3}), O(n^{5/3})]$ (logarithmic gap $(\log n)^{1/3}$).

---

## 2. Main Theorem

**Theorem 1 (Tight Quantum Query Complexity of Local Search on $[n]^d$ for $d \ge 4$).**
For every fixed integer $d \ge 4$,
$$QLS([n]^d) = \Theta(n^{d/3}).$$
Specifically, for every integer $d \ge 4$, define the explicit threshold
$$n_0(d) := (4d)^{\left\lceil \frac{3(d - 1)}{d - 3} \right\rceil} \le (4d)^9.$$
Then for every integer $n \ge n_0(d)$, any bounded-error quantum query algorithm (with error probability $\epsilon \le 1/3$) solving Local Search on $[n]^d$ requires strictly more than
$$\frac{n^{d/3}}{340{,}992 \cdot (d - 1) \cdot 2^{d - 1}}$$
queries to the oracle $O_f$.

Combined with Aaronson's matching upper bound $QLS([n]^d) = O(n^{d/3})$, Theorem 1 completely settles **both** remaining $d \ge 4$ open gaps in Zhang's table (`arXiv:quant-ph/0603034` §6; *STOC 2006*; *SIAM J. Comput.* **39**(3):948–977, 2009) with exact $\Theta$-bounds and zero $n^{-\delta}$ or polylogarithmic loss:
1. **$QLS([n]^4) = \Theta(n^{4/3})$:** for all $n \ge n_0(4) = 16^9$, $QLS([n]^4) > \dfrac{n^{4/3}}{8{,}183{,}808}$ (closing the $n^{2/15}$ polynomial gap from Zhang's $\Omega(n^{6/5})$).
2. **$QLS([n]^5) = \Theta(n^{5/3})$:** for all $n \ge n_0(5) = 20^6$, $QLS([n]^5) > \dfrac{n^{5/3}}{21{,}823{,}488}$ (eliminating the $(\log n)^{1/3}$ gap from Zhang's $\Omega(n^{5/3}/(\log n)^{1/3})$).

*(Scope attribution: For $d \ge 6$, $QLS([n]^d) = \Theta(n^{d/3})$ was previously established by Zhang [2006/2009], and for $d = 2, 3$, $QLS([n]^2) = \Omega(n^{1/2-\delta})$ and $QLS([n]^3) = \Omega(n^{1-\delta})$ were proved by Sun–Yao [2006/2009]. Our unified construction recovers all $d \ge 4$ simultaneously and settles the open cases $d = 4$ and $d = 5$.)*

---

## 3. Proof Overview

In Zhang's block-threaded product-graph framework (`LocalSearch.tex` §4.2.2), $[n]^d$ contains a threaded cylinder $[\alpha]^m \times [L]$ with $m = d - 1$ and $L = \Theta(n^d / \alpha^m)$, and a random walk on $[\alpha]^m$ with $t$-step maximum transition probability $p_t$ yields $QLS([n]^d) = \Omega(T / \sum_{t=1}^T \sqrt{p_t})$. Zhang restricted to **unit-step** random walks on $[\alpha]^m$, for which diffusive scaling forces $p_t = \Theta(t^{-m/2})$ up to the mixing time $\alpha^2$, causing $\sum_{t=1}^{\alpha^2} \sqrt{p_t} = \sum_{t=1}^{\alpha^2} t^{-m/4}$ to diverge as $\Theta(\log n)$ at $d = 5$ ($m = 4$) and as $\Theta(\alpha^{1/2})$ at $d = 4$ ($m = 3$). Conversely, taking multi-vertex jumps at a fixed clock slice (`LocalSearch.tex` §4.2.3) inflates the vertex passing probability by the jump length $s$.

We break the diffusive barrier completely using three elementary, self-contained ingredients (requiring no Fourier analysis or additive combinatorics):

1. **Reflected Uniform Transition Kernels $K_s$ (Lemma 1):** Folding a uniform step $\Delta \sim \mathrm{Unif}(\{-s, \dots, s\})$ ($1 \le s \le \alpha - 1$) into $[\alpha] = \{1, \dots, \alpha\}$ via the $1$-Lipschitz period-$2\alpha$ billiard map $\phi_\alpha$ yields a **symmetric, doubly stochastic** kernel $K_s$ with jump length $|y - x| \le s$ and entrywise bound $K_s(x, y) \le \frac{2}{2s+1}$. Double stochasticity preserves the $\ell_\infty$ bound under arbitrary compositions with other $K_{s'}$ and block-changing reflections, and guarantees that walking monotonically from $A$ to $B \sim K_{s'}(A, \cdot)$ while ticking the clock (and waiting for the remaining $s' - |B - A|$ ticks) has intermediate-vertex passing probability at most $5 \max_a \Pr[A = a]$ — with **zero** factor-of-$s'$ loss.
2. **Deterministic $4$-adic Ruler Schedule (Lemma 2):** At macro-step $j \in \{1, \dots, M\}$, all $m = d - 1$ spatial coordinates independently apply $K_{s_j}$ sequentially over $m s_j$ fine clock steps, where $s_j := \min(3^{\nu_4(j)}, \alpha - 1)$.
   - Total fine-step budget is strictly linear: $\sum_{j=1}^M m s_j \le 4 m M$, allowing $M = \Theta_d(n^{d/3})$ macro-steps to pack greedily into $\beta^m$ blocks of $[\alpha]^m \times [n]$ so that no block-change ever interrupts a macro-step.
   - Every lag interval $\{k', \dots, j - 1\}$ of length $t = j - k' \ge 1$ contains an index $u$ divisible by $4^{\lfloor \log_4 t \rfloor}$, so that **single** step $u$ smears each coordinate to probability $\le \frac{2}{2 s^*(t) + 1} < \max(3^{-\lfloor \log_4 t \rfloor}, (\alpha-1)^{-1})$.
   - Grouping $t \in [4^k, 4^{k+1})$ (size $3 \cdot 4^k$) bounds $\sum_{t=1}^M (2/(2 s^*(t) + 1))^{m/2}$ by the geometric series $\sum_{k=0}^\infty 3 (4 / 3^{m/2})^k + M / (\alpha - 1)^{m/2}$. For every $d \ge 4$ ($m \ge 3$), $3^m \ge 27 > 25 > 16 = 4^2$, so $4 / 3^{m/2} < 4/5 < 1$ and the series sums to an absolute constant ($< 15$).
3. **Block-Threaded Embedding, Coherent 4-Query Reduction, and Self-Contained Probability-Weighted Quantum Adversary (Lemmas 3–4 and Theorem 2):** Pairwise-disjoint concentric-shell U-turns (valid for both directions $s_{\mathrm{dir}} \in \{+1, -1\}$ and both even and odd $n$) thread the $\beta^m$ blocks, producing simple paths with a unique local minimum $v_{\mathrm{end}}(X)$ and a coherent $4$-query unitary reduction $Q_2(\mathrm{Path}_P) \le 4 \cdot QLS([n]^d)$. Because $K_s$ is slightly non-uniform near the endpoints of $[\alpha]$, we weight pairs $(X, Y)$ directly by the exact Markov path law $w(X, Y) = \mu(X)\mu(Y)/\mu_{<k}(X)$ (avoiding any conditioning distortion at divergence step $k = X \wedge Y$) and finish with a self-contained Cauchy–Schwarz progress argument.

---

## 4. Lemmas and Full Proof

Throughout, fix an integer $d \ge 4$, set $m := d - 1 \ge 3$, and denote $[k] := \{1, 2, \dots, k\}$.

### Lemma 1 (Reflected Uniform Transition Kernel on $[\alpha]$)

Let $\alpha \ge 2$ be an integer. Define the periodic folding map $\phi_\alpha : \mathbb{Z} \to [\alpha]$ of period $2\alpha$ as follows: for each $z \in \mathbb{Z}$, let $r(z) \in \{1, 2, \dots, 2\alpha\}$ be the unique integer with $r(z) \equiv z \pmod{2\alpha}$, and set
$$\phi_\alpha(z) := \begin{cases} r(z) & \text{if } 1 \le r(z) \le \alpha, \\ 2\alpha + 1 - r(z) & \text{if } \alpha + 1 \le r(z) \le 2\alpha. \end{cases}$$
For each integer $s \in \{1, \dots, \alpha - 1\}$, define the $\alpha \times \alpha$ transition matrix $K_s$ on $[\alpha]$ by
$$K_s(x, y) := \frac{1}{2s + 1} \big|\{\Delta \in \{-s, -s+1, \dots, s\} : \phi_\alpha(x + \Delta) = y\}\big| \qquad (x, y \in [\alpha]).$$
Then:
1. **($1$-Lipschitz / Locality):** $|\phi_\alpha(z_1) - \phi_\alpha(z_2)| \le |z_1 - z_2|$ for all $z_1, z_2 \in \mathbb{Z}$. Consequently, $K_s(x, y) > 0 \implies |y - x| \le s$.
2. **(Symmetry, Double Stochasticity, and Entrywise Bound):** For all $x, y \in [\alpha]$,
   $$K_s(x, y) = K_s(y, x), \qquad \sum_{y=1}^\alpha K_s(x, y) = \sum_{x=1}^\alpha K_s(x, y) = 1, \qquad K_s(x, y) \le \frac{2}{2s + 1}.$$
3. **(Composition Stability):** If $A$ and $B$ are any doubly stochastic $\alpha \times \alpha$ matrices (for instance, arbitrary products of kernels $K_{s'}$ and the reflection permutation matrix $R(x, y) := \mathbf{1}[y = \alpha + 1 - x]$), then for all $x, y \in [\alpha]$,
   $$(A K_s B)(x, y) \le \frac{2}{2s + 1}.$$
4. **(Intermediate-Step Passing Bound):** Let $A$ be a random variable on $[\alpha]$ satisfying $\max_{a \in [\alpha]} \Pr[A = a] \le q$, and conditioned on $A$, let $B \in [\alpha]$ be drawn from $K_{s'}(A, \cdot)$ for some $s' \in \{1, \dots, \alpha - 1\}$. For each $r \in \{0, 1, \dots, s'\}$, define the monotone-interpolation-then-wait position
   $$W^{(r)} := \begin{cases} A + r & \text{if } B - A \ge r, \\ A - r & \text{if } B - A \le -r, \\ B & \text{if } |B - A| < r. \end{cases}$$
   Then $W^{(0)} = A$, $W^{(s')} = B$, $|W^{(r+1)} - W^{(r)}| \le 1$ almost surely, and for every $u \in [\alpha]$:
   - $\Pr[W^{(r)} = u] \le 3q$ for all $r \in \{0, \dots, s'\}$, and
   - $\Pr[W^{(r)} = u \text{ or } W^{(r+1)} = u] \le 5q$ for all $r \in \{0, \dots, s' - 1\}$.

#### Proof of Lemma 1

1. We check $|\phi_\alpha(z + 1) - \phi_\alpha(z)| \le 1$ for every $z \in \mathbb{Z}$ by the four cases of $r := r(z) \in \{1, \dots, 2\alpha\}$:
   - $1 \le r \le \alpha - 1$: $r(z + 1) = r + 1 \le \alpha$, so $\phi_\alpha(z + 1) - \phi_\alpha(z) = +1$.
   - $r = \alpha$: $r(z + 1) = \alpha + 1$, so $\phi_\alpha(z + 1) = 2\alpha + 1 - (\alpha + 1) = \alpha = \phi_\alpha(z)$, difference $0$.
   - $\alpha + 1 \le r \le 2\alpha - 1$: $r(z + 1) = r + 1 \le 2\alpha$, so $\phi_\alpha(z + 1) - \phi_\alpha(z) = -1$.
   - $r = 2\alpha$: $r(z + 1) = 1$, so $\phi_\alpha(z + 1) = 1 = 2\alpha + 1 - 2\alpha = \phi_\alpha(z)$, difference $0$.
   By induction on $|z_1 - z_2|$, $|\phi_\alpha(z_1) - \phi_\alpha(z_2)| \le |z_1 - z_2|$. Since $\phi_\alpha(x) = x$ for every $x \in [\alpha]$, any $y = \phi_\alpha(x + \Delta)$ with $|\Delta| \le s$ satisfies $|y - x| = |\phi_\alpha(x + \Delta) - \phi_\alpha(x)| \le |\Delta| \le s$.

2. Fix $x, y \in [\alpha]$. By definition of $\phi_\alpha$, $\phi_\alpha(z) = y$ holds if and only if $r(z) = y$ or $r(z) = 2\alpha + 1 - y$, i.e.,
   $$z \equiv y \pmod{2\alpha} \qquad \text{or} \qquad z \equiv 2\alpha + 1 - y \pmod{2\alpha}.$$
   These two residue classes modulo $2\alpha$ are **strictly disjoint**: indeed, $y \equiv 2\alpha + 1 - y \pmod{2\alpha} \iff 2y \equiv 1 \pmod{2\alpha}$, which has no integer solution because $2y$ and $2\alpha$ are even while $1$ is odd. Substituting $z = x + \Delta$, the set $\{\Delta \in \{-s, \dots, s\} : \phi_\alpha(x + \Delta) = y\}$ is the disjoint union $E_1(x, y) \sqcup E_2(x, y)$, where
   $$E_1(x, y) := \{\Delta \in \{-s, \dots, s\} : \Delta \equiv y - x \pmod{2\alpha}\},$$
   $$E_2(x, y) := \{\Delta \in \{-s, \dots, s\} : \Delta \equiv 2\alpha + 1 - x - y \pmod{2\alpha}\}.$$
   - The involution $\Delta \mapsto -\Delta$ maps $\{-s, \dots, s\}$ onto itself and bijects $E_1(x, y)$ onto $E_1(y, x)$, so $|E_1(x, y)| = |E_1(y, x)|$.
   - The definition of $E_2(x, y)$ is directly symmetric in $x$ and $y$, so $E_2(x, y) = E_2(y, x)$.
   Hence $K_s(x, y) = \frac{|E_1(x, y)| + |E_2(x, y)|}{2s + 1} = K_s(y, x)$. Since $K_s(x, \cdot)$ is the probability distribution of $\phi_\alpha(x + \Delta)$ for $\Delta \sim \mathrm{Unif}(\{-s, \dots, s\})$, each row sums to $1$, and by symmetry each column also sums to $1$.
   Finally, because $1 \le s \le \alpha - 1$, the set $\{-s, \dots, s\}$ consists of $2s + 1 \le 2\alpha - 1 < 2\alpha$ consecutive integers, so it intersects each residue class modulo $2\alpha$ in at most one element. Thus $|E_1(x, y)| \le 1$ and $|E_2(x, y)| \le 1$, yielding $K_s(x, y) \le \frac{2}{2s + 1}$.

3. For any doubly stochastic matrices $A, B$ and any $x, y \in [\alpha]$,
   $$(A K_s B)(x, y) = \sum_{w=1}^\alpha \sum_{z=1}^\alpha A(x, w) K_s(w, z) B(z, y) \le \left(\max_{w, z} K_s(w, z)\right) \left(\sum_{w=1}^\alpha A(x, w)\right) \left(\sum_{z=1}^\alpha B(z, y)\right) \le \frac{2}{2s + 1} \cdot 1 \cdot 1 = \frac{2}{2s + 1}.$$

4. By Part 1, $|B - A| \le s'$ almost surely, so $W^{(0)} = A$, $W^{(s')} = B$, and $|W^{(r+1)} - W^{(r)}| \le 1$ for all $0 \le r < s'$ (in fact $W^{(r+1)} - W^{(r)} = \operatorname{sgn}(B - A)$ when $r < |B - A|$ and $0$ when $r \ge |B - A|$). By double stochasticity of $K_{s'}$ (Part 2), for every $u \in [\alpha]$,
   $$\Pr[B = u] = \sum_{a=1}^\alpha \Pr[A = a] \, K_{s'}(a, u) \le q \sum_{a=1}^\alpha K_{s'}(a, u) = q.$$
   For any $r \in \{0, \dots, s'\}$, the event $\{W^{(r)} = u\}$ is contained in $\{A = u - r\} \cup \{A = u + r\} \cup \{B = u\}$ (where $\{A = v\} = \emptyset$ if $v \notin [\alpha]$), so $\Pr[W^{(r)} = u] \le q + q + q = 3q$.
   Likewise, for any $r \in \{0, \dots, s' - 1\}$, the union $\{W^{(r)} = u\} \cup \{W^{(r+1)} = u\}$ is contained in
   $$\{A = u - r\} \cup \{A = u + r\} \cup \{A = u - r - 1\} \cup \{A = u + r + 1\} \cup \{B = u\}$$
   (the event $\{B = u\}$ is shared by both terms), so by a union bound its probability is at most $4q + q = 5q$. $\blacksquare$

---

### Lemma 2 ($4$-adic Ruler Schedule and Exact Geometric Series Bounds)

Fix integers $\alpha \ge 2$ and $m \ge 3$. For every positive integer $j \ge 1$, let $\nu_4(j) := \max\{k \in \mathbb{Z}_{\ge 0} : 4^k \mid j\}$ be the $4$-adic valuation of $j$, and define the deterministic step scale
$$s_j := \min\!\left(3^{\nu_4(j)},\ \alpha - 1\right) \in \{1, \dots, \alpha - 1\}.$$
For every positive integer $t \ge 1$, let $k^*(t) \in \mathbb{Z}_{\ge 0}$ be the unique integer with $4^{k^*(t)} \le t < 4^{k^*(t) + 1}$, and set
$$s^*(t) := \min\!\left(3^{k^*(t)},\ \alpha - 1\right) \in \{1, \dots, \alpha - 1\}.$$
Then for every positive integer $M \ge 1$:
1. **(Linear Clock Cost):** $\displaystyle \sum_{j=1}^M s_j \le 4 M$.
2. **(Interval Maximum):** For any integers $1 \le k' < j \le M$ with $t := j - k' \ge 1$, there exists an index $u \in \{k', k'+1, \dots, j - 1\}$ such that $s_u \ge s^*(t)$.
3. **(Convergent Sums for $m \ge 3$):**
   $$\sum_{t=1}^M \left(\frac{2}{2 s^*(t) + 1}\right)^{m/2} < 15 + \frac{M}{(\alpha - 1)^{m/2}}, \qquad \sum_{t=1}^M \left(\frac{2}{2 s^*(t) + 1}\right)^m < 4 + \frac{M}{(\alpha - 1)^m}.$$

#### Proof of Lemma 2

1. For every $j \in [M]$, $s_j \le 3^{\nu_4(j)} \le \sum_{k \ge 0 : 4^k \mid j} 3^k$. Summing over $j = 1, \dots, M$ and exchanging the finite sum over $k$ ($0 \le k \le k^*(M)$):
   $$\sum_{j=1}^M s_j \le \sum_{k=0}^{k^*(M)} 3^k \cdot \big|\{j \in [M] : 4^k \mid j\}\big| = \sum_{k=0}^{k^*(M)} 3^k \left\lfloor \frac{M}{4^k} \right\rfloor \le M \sum_{k=0}^\infty \left(\frac{3}{4}\right)^k = 4 M.$$

2. Let $k^* := k^*(t)$, so $4^{k^*} \le t = j - k'$. Write $k' - 1 = q \cdot 4^{k^*} + r$ with $q \in \mathbb{Z}_{\ge 0}$ and $0 \le r < 4^{k^*}$, and set $u := (q + 1) 4^{k^*}$. Then:
   - $u = (k' - 1 - r) + 4^{k^*} = k' + (4^{k^*} - 1 - r) \ge k'$ (as $r \le 4^{k^*} - 1$);
   - $u = k' - 1 + (4^{k^*} - r) \le k' - 1 + 4^{k^*} \le k' - 1 + t = j - 1$ (as $r \ge 0$ and $4^{k^*} \le t$);
   - $4^{k^*} \mid u$, so $\nu_4(u) \ge k^*$ and $s_u = \min(3^{\nu_4(u)}, \alpha - 1) \ge \min(3^{k^*}, \alpha - 1) = s^*(t)$.
   *(Note: This holds down to $t = 1$, where $k^*(1) = 0$, $4^0 = 1$, $u = k' = j - 1$, and $s^*(1) = 1 \le s_{k'}$.)*

3. For every $t \ge 1$, $\frac{2}{2 s^*(t) + 1} < \frac{1}{s^*(t)} = \max(3^{-k^*(t)}, (\alpha - 1)^{-1})$. Raising to $p \in \{m/2, m\}$ gives
   $$\left(\frac{2}{2 s^*(t) + 1}\right)^p < \max\!\left(3^{-p k^*(t)},\ (\alpha - 1)^{-p}\right) \le 3^{-p k^*(t)} + (\alpha - 1)^{-p}.$$
   For each integer $k \ge 0$, there are exactly $4^{k+1} - 4^k = 3 \cdot 4^k$ positive integers $t$ with $k^*(t) = k$ (namely $t \in \{4^k, \dots, 4^{k+1} - 1\}$). Hence
   $$\sum_{t=1}^M \left(\frac{2}{2 s^*(t) + 1}\right)^p < \sum_{k=0}^\infty (3 \cdot 4^k) \, 3^{-p k} + \frac{M}{(\alpha - 1)^p} = 3 \sum_{k=0}^\infty \left(\frac{4}{3^p}\right)^k + \frac{M}{(\alpha - 1)^p}.$$
   Because $m \ge 3$:
   - For $p = m/2 \ge 3/2$: $3^{2p} = 3^m \ge 27 > 25 = 5^2$, so $3^p > 5$, giving $\frac{4}{3^p} < \frac{4}{5}$ and $3 \sum_{k=0}^\infty (4/3^p)^k < 3 \sum_{k=0}^\infty (4/5)^k = \frac{3}{1 - 4/5} = 15$.
   - For $p = m \ge 3$: $3^p \ge 27$, giving $\frac{4}{3^p} \le \frac{4}{27}$ and $3 \sum_{k=0}^\infty (4/3^p)^k \le \frac{3}{1 - 4/27} = \frac{81}{23} < 4$. $\blacksquare$

---

### Lemma 3 (Parameters, Block-Threaded Multi-Scale Embedding in $[n]^d$, and Coherent 4-Query Reduction)

Fix an integer $d \ge 4$, let $m := d - 1 \ge 3$, and set
$$e_d := \left\lceil \frac{3(d - 1)}{d - 3} \right\rceil = \left\lceil 3 + \frac{6}{d - 3} \right\rceil \in \{4, 5, 6, 9\}, \qquad n_0(d) := (4d)^{e_d}.$$
*(Explicitly: $e_4 = 9$ so $n_0(4) = 16^9$; $e_5 = 6$ so $n_0(5) = 20^6$; $e_6 = 5$ so $n_0(6) = 24^5$; and $e_d \in \{4, 5\}$ for all $d \ge 7$.)*

For any integer $n \ge n_0(d)$, define exact integer parameters:
$$\alpha := \max\big\{a \in \mathbb{Z}_{\ge 1} : a^{3m} \le n^{2d}\big\} = \left\lfloor n^{\frac{2d}{3m}} \right\rfloor, \qquad \beta := \left\lfloor \frac{n}{\alpha} \right\rfloor,$$
$$T_{\mathrm{blk}} := \left\lfloor \frac{n - 2\alpha - 2}{2} \right\rfloor, \qquad T_{\mathrm{use}} := T_{\mathrm{blk}} - m(\alpha - 1),$$
$$M := \min\!\left(\left\lfloor \frac{\beta^m \cdot T_{\mathrm{use}}}{4m} \right\rfloor,\ \left\lfloor (\alpha - 1)^{m/2} \right\rfloor\right),$$
where $\lfloor (\alpha - 1)^{m/2} \rfloor := \max\{k \in \mathbb{Z}_{\ge 0} : k^2 \le (\alpha - 1)^m\}$.

#### Part 3A (Exact Parameter Inequalities)

For every $d \ge 4$ and every integer $n \ge n_0(d)$:
1. $\alpha \ge 4$ and $\alpha - 1 > \frac{1}{2} n^{\frac{2d}{3m}}$ (equivalently $(2(\alpha - 1))^{3m} > n^{2d}$).
2. $4 d \alpha \le n$, $\beta \ge 16$, $\beta > \frac{n}{2\alpha}$, $T_{\mathrm{use}} \ge \frac{n}{4}$, and $T_{\mathrm{blk}} > m(\alpha - 1)$.
3. $4 m M \le \beta^m \cdot T_{\mathrm{use}}$, $M^2 \le (\alpha - 1)^m$ (i.e., $M \le (\alpha - 1)^{m/2}$), $M \ge 25$, and
   $$M \ge \frac{n^{d/3}}{32 m \cdot 2^m}.$$

*Proof of Part 3A.*
1. Since $e_d \ge 4$ and $4d \ge 16$, we have $n \ge 16^4 > 8$. Because $m = d - 1 < d$, $n^{2d} > 8^{2d} = 4^{3d} > 4^{3m}$, so $\alpha \ge 4$. By maximality of $\alpha$, $(\alpha + 1)^{3m} > n^{2d}$. Since $\alpha \ge 4$, $\frac{\alpha - 1}{\alpha + 1} = 1 - \frac{2}{\alpha + 1} \ge \frac{3}{5} > \frac{1}{2}$, hence $2(\alpha - 1) > \alpha + 1$ and $(2(\alpha - 1))^{3m} > (\alpha + 1)^{3m} > n^{2d}$.
2. By definition of $e_d$, $e_d (d - 3) \ge 3(d - 1) = 3m$, so $n \ge (4d)^{e_d}$ implies
   $$n^{d - 3} \ge (4d)^{e_d(d - 3)} \ge (4d)^{3m}.$$
   Since $3m - 2d = 3(d - 1) - 2d = d - 3$, this reads $(4d)^{3m} n^{2d} \le n^{3m}$. Combined with $\alpha^{3m} \le n^{2d}$, we obtain $(4d\alpha)^{3m} \le n^{3m}$, hence $4d\alpha \le n$.
   Therefore $n / \alpha \ge 4d \ge 16$, so $\beta = \lfloor n / \alpha \rfloor \ge 16$ and $\beta > \frac{n}{\alpha} - 1 \ge \frac{15}{16}\frac{n}{\alpha} > \frac{n}{2\alpha}$.
   Furthermore, using $m + 1 = d$ and $m \ge 3$:
   $$T_{\mathrm{use}} = \left\lfloor \frac{n - 2\alpha - 2}{2} \right\rfloor - m(\alpha - 1) \ge \frac{n - 2\alpha - 3}{2} - m\alpha + m = \frac{n}{2} - d\alpha + \left(m - \frac{3}{2}\right) > \frac{n}{2} - d\alpha \ge \frac{n}{2} - \frac{n}{4} = \frac{n}{4}.$$
   Since $T_{\mathrm{use}} > 0$, we also have $T_{\mathrm{blk}} = T_{\mathrm{use}} + m(\alpha - 1) > m(\alpha - 1)$.
3. Both $4 m M \le \beta^m T_{\mathrm{use}}$ and $M^2 \le (\alpha - 1)^m$ hold directly from the definition of $M$. To lower-bound $M$:
   - Using $\beta > n/(2\alpha)$, $T_{\mathrm{use}} \ge n/4$, and $\alpha^m \le n^{2d/3}$:
     $$\frac{\beta^m \cdot T_{\mathrm{use}}}{4m} > \frac{n^m}{2^m \alpha^m} \cdot \frac{n}{16 m} = \frac{n^d}{16 m \cdot 2^m \cdot \alpha^m} \ge \frac{n^{d/3}}{16 m \cdot 2^m}.$$
   - Using $\alpha - 1 > \frac{1}{2} n^{\frac{2d}{3m}}$:
     $$(\alpha - 1)^{m/2} > \frac{n^{d/3}}{2^{m/2}} > \frac{n^{d/3}}{16 m \cdot 2^m}.$$
   Let $L_0 := \frac{n^{d/3}}{16 m \cdot 2^m}$. Since $e_d \ge 4$ for all $d \ge 4$, we have $n \ge (4d)^4$, so
   $$n^{d/3} \ge (4d)^{4d/3} = 2^{8d/3} \cdot d^{4d/3}.$$
   Compare $2^{8d/3} d^{4d/3}$ with $25 \cdot 16 (d - 1) 2^{d - 1} = 200 (d - 1) 2^d$:
   - For $d = 4$: $2^{8d/3} d^{4d/3} = 16^{16/3} = 2^{64/3} > 2^{21} = 2{,}097{,}152$, while $200 \cdot 3 \cdot 16 = 9{,}600$ (even better, $n_0(4)^{4/3} = 16^{12} = 2^{48}$).
   - For every $d \ge 4$: $2^{8d/3 - d} = 2^{5d/3} > 2^6 = 64$, and $d^{4d/3} \ge d^5 = d^4 \cdot d \ge 256 d > 200(d - 1)$, so $n^{d/3} > 64 \cdot 200 (d - 1) 2^d > 25 \cdot 16 m \cdot 2^m$, i.e., $L_0 > 25$.
   Hence $M \ge \lfloor L_0 \rfloor \ge 25$. Because $\lfloor L_0 \rfloor > L_0 - 1 > \frac{1}{2} L_0$ whenever $L_0 > 25$, we conclude $M \ge \frac{n^{d/3}}{32 m \cdot 2^m}$. $\blacksquare$

---

#### Part 3B (Block-Threaded Multi-Scale Path Family $P$ in $[n]^d$)

Partition $[\alpha\beta]^m \subseteq [n]^m$ into $N_{\mathrm{blk}} := \beta^m$ disjoint spatial blocks of size $[\alpha]^m$, indexed by block coordinates $b = (b_0, \dots, b_{m-1}) \in \{0, \dots, \beta - 1\}^m$: a point in block $b$ with **local offset** $y = (y_0, \dots, y_{m-1}) \in [\alpha]^m$ has spatial coordinates
$$\mathrm{coord}(b, y) := \big(b_0 \alpha + y_0,\ \dots,\ b_{m-1} \alpha + y_{m-1}\big) \in [\alpha\beta]^m.$$
Order all $\beta^m$ blocks along the reflected Gray-code Hamiltonian path $B^{(0)}, B^{(1)}, \dots, B^{(\beta^m - 1)}$ of $\{0, \dots, \beta - 1\}^m$ (defined inductively by $\mathrm{HamPath}(\beta, 1) = ((0), \dots, (\beta - 1))$, and for $m \ge 2$ traversing $\mathrm{HamPath}(\beta, m - 1)$ forward for even $b_{m-1}$ and backward for odd $b_{m-1}$). Adjacent blocks $B^{(q)}$ and $B^{(q+1)}$ ($0 \le q < \beta^m - 1$) differ in a unique coordinate $c_q \in \{0, \dots, m - 1\}$ by $s_{\mathrm{dir}}(q) := B^{(q+1)}_{c_q} - B^{(q)}_{c_q} \in \{+1, -1\}$.

Partition the clock coordinate $x_d \in [n]$ into three disjoint zones:
- **Bottom cap:** $\{1, \dots, \alpha\}$;
- **Block interior:** $\{\alpha + 1, \dots, n - \alpha\}$;
- **Top cap:** $\{n - \alpha + 1, \dots, n\}$.

For each block $q \in \{0, \dots, \beta^m - 1\}$, set entry/exit heights and direction:
$$\big(h_{\mathrm{entry}}(q),\ \mathrm{dir}_q,\ h_{\mathrm{exit}}(q)\big) := \begin{cases} (\alpha + 1,\ +1,\ n - \alpha) & \text{if } q \text{ is even}, \\ (n - \alpha,\ -1,\ \alpha + 1) & \text{if } q \text{ is odd}. \end{cases}$$

**Greedy Packing of Macro-Steps into Blocks:**
Using the $4$-adic ruler scales $s_j = \min(3^{\nu_4(j)}, \alpha - 1)$ ($j = 1, \dots, M$), each macro-step $j$ uses $m s_j \le m(\alpha - 1)$ fine clock steps. Pack macro-steps $j = 1, 2, \dots, M$ greedily into blocks $q = 0, 1, \dots$ as follows: starting with $q = 0$ and cursor $t_{\mathrm{cur}} = 0$, if $t_{\mathrm{cur}} + m s_j \le T_{\mathrm{blk}}$ assign macro-step $j$ to block $q$ starting at fine step $t_{\mathrm{start}}(j) := t_{\mathrm{cur}}$ and update $t_{\mathrm{cur}} \leftarrow t_{\mathrm{cur}} + m s_j$; otherwise close block $q$, increment $q \leftarrow q + 1$, reset $t_{\mathrm{cur}} \leftarrow 0$, and assign macro-step $j$ to block $q$ at $t_{\mathrm{start}}(j) = 0$ (which always fits since $T_{\mathrm{blk}} > m(\alpha - 1) \ge m s_j$ by Part 3A(2)).

*Claim 3.1 (Packing Fits Within $\beta^m$ Blocks):* Every macro-step $j \in [M]$ is assigned to a block $q(j) \in \{0, \dots, \beta^m - 1\}$, and every block $q \in \{0, \dots, b_{\mathrm{end}}\}$ (where $b_{\mathrm{end}} := q(M) \le \beta^m - 1$) receives at least one macro-step.

*Proof:* Suppose for contradiction that some first macro-step $j^* \le M$ fails to fit into block $\beta^m - 1$. Then for every block $q \in \{0, \dots, \beta^m - 1\}$, some first step $j_q \le j^*$ failed to fit into block $q$, so the total fine-step length of macro-steps already packed into block $q$ is strictly greater than $T_{\mathrm{blk}} - m s_{j_q} \ge T_{\mathrm{blk}} - m(\alpha - 1) = T_{\mathrm{use}}$. Summing over all $\beta^m$ blocks yields
$$\sum_{j=1}^{j^* - 1} m s_j > \beta^m \cdot T_{\mathrm{use}} \ge 4 m M \ge \sum_{j=1}^M m s_j$$
by Part 3A(3) and Lemma 2(1), contradicting $j^* - 1 < M$. Since $T_{\mathrm{blk}} > m(\alpha - 1) \ge m s_j$, each opened block immediately receives at least one macro-step. $\blacksquare$

For each block $q \in \{0, \dots, b_{\mathrm{end}}\}$, let $j_{\min}(q) \le j_{\max}(q)$ be the first and last macro-step indices assigned to block $q$, and let $t_{\mathrm{end}} := t_{\mathrm{start}}(M) + m s_M \le T_{\mathrm{blk}}$ be the final fine-step cursor in block $b_{\mathrm{end}}$. Note that $j_{\min}(0) = 1$, $j_{\max}(b_{\mathrm{end}}) = M$, and $j_{\min}(q + 1) = j_{\max}(q) + 1$ for all $0 \le q < b_{\mathrm{end}}$.

**Pairwise-Disjoint Concentric-Shell U-Turns:**
For each block transition $q \to q + 1$ ($0 \le q < b_{\mathrm{end}}$), set $c := c_q$, $s_{\mathrm{dir}} := s_{\mathrm{dir}}(q) \in \{+1, -1\}$, $h_{\mathrm{bnd}} := h_{\mathrm{exit}}(q) = h_{\mathrm{entry}}(q + 1)$, and $\sigma_q := +1$ if $q$ is even (top cap) and $\sigma_q := -1$ if $q$ is odd (bottom cap).
For every local offset $y = (y_0, \dots, y_{m-1}) \in [\alpha]^m$ at the exit of block $q$, define the shell depth
$$\ell(q, y) := \begin{cases} \alpha + 1 - y_c & \text{if } s_{\mathrm{dir}} = +1, \\ y_c & \text{if } s_{\mathrm{dir}} = -1 \end{cases} \in \{1, \dots, \alpha\}.$$
The **U-turn** $U(q, y)$ starts at $(\mathrm{coord}(B^{(q)}, y), h_{\mathrm{bnd}})$ and follows $4\ell(q, y) - 1$ unit grid edges through the cap:
- **Leg 1:** $\ell$ steps in coordinate $x_d$ by $\sigma_q$, reaching $x_d = h_{\mathrm{bnd}} + \sigma_q \ell$ (in the top cap $\{n - \alpha + 1, \dots, n\}$ for even $q$, or the bottom cap $\{1, \dots, \alpha\}$ for odd $q$);
- **Leg 2:** $2\ell - 1$ steps in coordinate $x_c$ by $s_{\mathrm{dir}}$, moving $x_c$ monotonically across the seam between blocks $B^{(q)}$ and $B^{(q+1)}$ from $B^{(q)}_c \alpha + y_c$ to $B^{(q+1)}_c \alpha + (\alpha + 1 - y_c)$:
  - if $s_{\mathrm{dir}} = +1$: $B^{(q)}_c \alpha + y_c + (2\alpha + 2 - 2y_c - 1) = (B^{(q)}_c + 1)\alpha + (\alpha + 1 - y_c) = B^{(q+1)}_c \alpha + (\alpha + 1 - y_c)$;
  - if $s_{\mathrm{dir}} = -1$: $B^{(q)}_c \alpha + y_c - (2y_c - 1) = (B^{(q)}_c - 1)\alpha + (\alpha + 1 - y_c) = B^{(q+1)}_c \alpha + (\alpha + 1 - y_c)$;
- **Leg 3:** $\ell$ steps in coordinate $x_d$ by $-\sigma_q$, landing on the entry boundary $(\mathrm{coord}(B^{(q+1)}, R_q(y)), h_{\mathrm{bnd}})$ of block $q + 1$, where $R_q : [\alpha]^m \to [\alpha]^m$ reflects coordinate $c$ via $y_c \mapsto \alpha + 1 - y_c$ and leaves all other coordinates unchanged.

*Claim 3.2 (Pairwise Disjointness & Coordinate Recovery of U-Turns):* The cap interiors (all $4\ell(q, y) - 2$ vertices with $x_d \le \alpha$ or $x_d > n - \alpha$) of all U-turns $U(q, y)$ across all $0 \le q < b_{\mathrm{end}}$ and all $y \in [\alpha]^m$ lie inside $[n]^d$ and are pairwise vertex-disjoint. Moreover, for any vertex $v$ in the union of these cap interiors, the triple $(q, y, s_{\mathrm{cap}}(v))$ — where $s_{\mathrm{cap}}(v) \in \{1, \dots, 4\ell(q, y) - 2\}$ is the step index along $U(q, y)$ — is uniquely determined by the coordinates of $v$ alone.

*Proof:*
- Every cap vertex of $U(q, y)$ has spatial projection inside block $B^{(q)}$ or block $B^{(q+1)}$ (since Leg 2 moves monotonically from $B^{(q)}_c \alpha + y_c$ to $B^{(q+1)}_c \alpha + (\alpha + 1 - y_c)$). Because $B^{(0)}, \dots, B^{(b_{\mathrm{end}})}$ is a simple path, the even-transition block pairs $\{B^{(2r)}, B^{(2r+1)}\}$ (which occupy the top cap) are pairwise disjoint, and the odd-transition block pairs $\{B^{(2r+1)}, B^{(2r+2)}\}$ (which occupy the bottom cap) are pairwise disjoint. Hence U-turns from distinct transitions $q \neq q'$ never intersect, and any cap vertex uniquely identifies $q$ (if it belongs to any $U(q, y)$).
- Fix $q$ and let $y \neq \tilde{y} \in [\alpha]^m$. If $y_i \neq \tilde{y}_i$ for some $i \neq c$, then coordinate $x_i$ differs everywhere on $U(q, y)$ and $U(q, \tilde{y})$. If $y_i = \tilde{y}_i$ for all $i \neq c$ and $y_c \neq \tilde{y}_c$, then $\ell := \ell(q, y) \neq \ell(q, \tilde{y}) =: \tilde{\ell}$. Let $c_{\mathrm{seam}} := (B^{(q)}_c + 1)\alpha + \frac{1}{2}$ if $s_{\mathrm{dir}} = +1$ and $c_{\mathrm{seam}} := B^{(q)}_c \alpha + \frac{1}{2}$ if $s_{\mathrm{dir}} = -1$. Every cap vertex $v = (x_0, \dots, x_{m-1}, x_d)$ of $U(q, y)$ satisfies
  $$\max\!\left(|x_c - c_{\mathrm{seam}}| + \frac{1}{2},\ |x_d - h_{\mathrm{bnd}}|\right) = \ell$$
  (on Legs 1 and 3, $|x_c - c_{\mathrm{seam}}| + \frac{1}{2} = \ell$ and $1 \le |x_d - h_{\mathrm{bnd}}| \le \ell$; on Leg 2, $|x_c - c_{\mathrm{seam}}| + \frac{1}{2} \le \ell$ and $|x_d - h_{\mathrm{bnd}}| = \ell$). Because distinct $\ell \neq \tilde{\ell}$ lie on disjoint concentric $\ell_\infty$-shells, all $U(q, y)$ are pairwise disjoint, and $v$ uniquely determines $\ell$, hence $y$, and hence $s_{\mathrm{cap}}(v) \in \{1, \dots, 4\ell - 2\}$. $\blacksquare$

**Markov Chain on Macro-Step Endpoints and Concrete Graph Path $X$:**
Define the Markov chain $(x_0, x_1, \dots, x_M)$ on $[\alpha]^m$ with deterministic initial state $x_0 := (1, \dots, 1) \in [\alpha]^m$ (local offset in block $0$) and independent-coordinate transitions $T_j$ from $x_{j-1}$ to $x_j$ ($j = 1, \dots, M$):
- Define the pre-step local offset $A^{(j)}$ inside block $q(j)$ by
  $$A^{(j)} := \begin{cases} x_{j-1} & \text{if } j = 1 \text{ or } q(j) = q(j - 1), \\ R_{q(j) - 1}(x_{j-1}) & \text{if } j = j_{\min}(q(j)) \text{ with } q(j) \ge 1. \end{cases}$$
- Given $A^{(j)} = (a_0, \dots, a_{m-1})$, sample each coordinate $x_{j, c} \in [\alpha]$ ($c = 0, \dots, m - 1$) **independently** according to $K_{s_j}(a_c, \cdot)$.

Let $\mu(X) := \prod_{j=1}^M \prod_{c=0}^{m-1} K_{s_j}(A^{(j)}_c, x_{j, c})$ denote the exact Markov probability of $X = (x_0, x_1, \dots, x_M)$, and define the path set
$$P := \big\{X = (x_0, x_1, \dots, x_M) \in \{x_0\} \times ([\alpha]^m)^M : \mu(X) > 0\big\}.$$

Each $X \in P$ defines a concrete graph path in $[n]^d$ as follows:
- Start at $v_{\mathrm{start}} := (\mathrm{coord}(B^{(0)}, x_0), \alpha + 1)$ (entry boundary of block $0$).
- For each block $q = 0, 1, \dots, b_{\mathrm{end}}$, set $\max_t(q) := T_{\mathrm{blk}}$ if $q < b_{\mathrm{end}}$ and $\max_t(b_{\mathrm{end}}) := t_{\mathrm{end}}$. Build the fine-step local-offset sequence $w_0, w_1, \dots, w_{\max_t(q)} \in [\alpha]^m$ starting at $w_0 := A^{(j_{\min}(q))}$:
  - For each macro-step $j \in \{j_{\min}(q), \dots, j_{\max}(q)\}$, transition from $A^{(j)}$ to $x_j$ in $m$ sequential coordinate phases $c = 0, 1, \dots, m - 1$ of $s_j$ fine steps each: during phase $c$, coordinate $c$ moves monotonically from $A^{(j)}_c$ to $x_{j, c}$ in $|x_{j, c} - A^{(j)}_c| \le s_j$ unit steps (possible by Lemma 1(1)) and waits at $x_{j, c}$ for the remaining $s_j - |x_{j, c} - A^{(j)}_c|$ fine steps (i.e., its position at sub-step $r \in \{0, \dots, s_j\}$ is $W_c^{(r)}$ from Lemma 1(4)), while coordinates $\ell < c$ hold at $x_{j, \ell}$ and coordinates $\ell > c$ hold at $A^{(j)}_\ell$.
  - If $q < b_{\mathrm{end}}$, pad any remaining fine steps $t$ up to $T_{\mathrm{blk}}$ lazily ($w_{t+1} = w_t = x_{j_{\max}(q)}$).
- Embed $w_0, \dots, w_{\max_t(q)}$ into block $q$'s interior slices $z_{\mathrm{off}} := h_{\mathrm{entry}}(q) + \mathrm{dir}_q \cdot \mathrm{off}$:
  1. Step vertically from $(\mathrm{coord}(B^{(q)}, w_0), h_{\mathrm{entry}}(q))$ ($\mathrm{off} = 0$) to $(\mathrm{coord}(B^{(q)}, w_0), z_1)$ ($\mathrm{off} = 1$).
  2. For each fine step $t = 0, 1, \dots, \max_t(q) - 1$: at the even slice $z_{1 + 2t}$, if $w_{t+1} \neq w_t$ take $1$ spatial edge to $(\mathrm{coord}(B^{(q)}, w_{t+1}), z_{1 + 2t})$ (note $\|w_{t+1} - w_t\|_1 = 1$ since only one coordinate changes by $\pm 1$); then take $2$ vertical clock edges through the odd slice $(\mathrm{coord}(B^{(q)}, w_{t+1}), z_{2 + 2t})$ to $(\mathrm{coord}(B^{(q)}, w_{t+1}), z_{3 + 2t})$.
  3. Check the exit of block $q < b_{\mathrm{end}}$: since $T_{\mathrm{blk}} = \lfloor (n - 2\alpha - 2)/2 \rfloor$, the final fine-step offset $1 + 2 T_{\mathrm{blk}}$ equals $(n - 2\alpha - 1)$ when $n - 2\alpha - 2$ is even (so $z_{1 + 2 T_{\mathrm{blk}}} = h_{\mathrm{exit}}(q)$ already!) and equals $(n - 2\alpha - 2)$ when $n - 2\alpha - 2$ is odd (so $z_{1 + 2 T_{\mathrm{blk}}} + \mathrm{dir}_q = h_{\mathrm{exit}}(q)$). In the odd case, take $1$ additional vertical lazy edge to $(\mathrm{coord}(B^{(q)}, x_{j_{\max}(q)}), h_{\mathrm{exit}}(q))$. Then traverse the U-turn $U(q, x_{j_{\max}(q)})$ into block $q + 1$, landing at $(\mathrm{coord}(B^{(q+1)}, R_q(x_{j_{\max}(q)})), h_{\mathrm{entry}}(q + 1))$.
- In block $b_{\mathrm{end}}$, terminate at $v_{\mathrm{end}}(X) := (\mathrm{coord}(B^{(b_{\mathrm{end}})}, x_M), h_{\mathrm{entry}}(b_{\mathrm{end}}) + \mathrm{dir}_{b_{\mathrm{end}}} (1 + 2 t_{\mathrm{end}}))$.

Let $\mathrm{set}(X) \subseteq V([n]^d)$ be the set of all vertices visited by the path $X$.

---

#### Part 3C (Simplicity, Unique Local Minimum, and Coherent 4-Query Reduction)

1. **Simple paths and injectivity:** Every $X \in P$ is a simple (self-avoiding) path in $[n]^d$: distinct blocks occupy disjoint subsets of $[\alpha\beta]^m \times \{\alpha + 1, \dots, n - \alpha\}$, within each block the clock coordinate advances strictly monotonically (visiting at most two distinct vertices on any even slice $z_{1 + 2t}$ and one on every odd or boundary slice), and by Claim 3.2 all U-turn cap interiors are simple paths pairwise disjoint from one another and from all block interiors. Moreover, $X \mapsto \mathrm{set}(X)$ is injective on $P$: if $X \neq Y$ and $k := \min\{r \in [M] : x_r \neq y_r\}$, then on the final odd slice of macro-step $k$ (at fine step $t_{\mathrm{start}}(k) + m s_k - 1$), $\mathrm{set}(X)$ contains $x_k$ and $\mathrm{set}(Y)$ contains $y_k \neq x_k$.
2. **Local-search function $f_X : [n]^d \to \mathbb{Z}_{>0}$:** Define
   $$S_{\mathrm{blk}} := 3 T_{\mathrm{blk}} + 4\alpha + 20, \qquad V_0 := (b_{\mathrm{end}} + 1) S_{\mathrm{blk}} + 100, \qquad V_q := V_0 - q S_{\mathrm{blk}}, \qquad M_{\mathrm{big}} := V_0 + 100.$$
   For every vertex $v \in [n]^d$, set:
   - If $v \notin \mathrm{set}(X)$: $f_X(v) := \|v - v_{\mathrm{start}}\|_1 + M_{\mathrm{big}}$.
   - If $v \in \mathrm{set}(X)$ lies in the cap interior of U-turn $U(q, y)$ ($0 \le q < b_{\mathrm{end}}$) at step index $s_{\mathrm{cap}}(v) \in \{1, \dots, 4\ell(q, y) - 2\}$:
     $$f_X(v) := V_q - 3 T_{\mathrm{blk}} - 1 - s_{\mathrm{cap}}(v).$$
   - If $v \in \mathrm{set}(X)$ lies in the interior of block $q \in \{0, \dots, b_{\mathrm{end}}\}$ at offset $\mathrm{off} := (v_d - h_{\mathrm{entry}}(q)) \cdot \mathrm{dir}_q \ge 0$:
     - $\mathrm{off} = 0$: $f_X(v) := V_q + 1$;
     - $\mathrm{off} = 1 + 2\max_t(q)$: $f_X(v) := V_q - 3\max_t(q)$;
     - $\mathrm{off} = 2 + 2 T_{\mathrm{blk}}$ (extra odd-parity exit slice, $q < b_{\mathrm{end}}$): $f_X(v) := V_q - 3 T_{\mathrm{blk}} - 1$;
     - $\mathrm{off} = 2 + 2t$ ($0 \le t < \max_t(q)$, odd slice $z_{2+2t}$): $f_X(v) := V_q - 3t - 2$;
     - $\mathrm{off} = 1 + 2t$ ($0 \le t < \max_t(q)$, even slice $z_{1+2t}$): $f_X(v) := V_q - 3t$ if $v$'s local offset equals $w_t$, and $f_X(v) := V_q - 3t - 1$ if $v$'s local offset equals $w_{t+1} \neq w_t$.

   *Claim 3.3 (Unique Local Minimum):* For every $X \in P$, $f_X$ takes strictly positive integer values on $[n]^d$, decreases strictly along every edge of $X$, and has **$v_{\mathrm{end}}(X)$ as its unique local minimum on $[n]^d$**.

   *Proof:*
   - Inside block $q$: $\mathrm{off} = 0 \to 1$ drops from $V_q + 1$ to $V_q$; each fine step $t$ drops $V_q - 3t \to V_q - 3t - 1 \to V_q - 3t - 2 \to V_q - 3(t + 1)$ (or $V_q - 3t \to V_q - 3t - 2 \to V_q - 3(t + 1)$ if lazy); the optional extra odd-parity exit step drops $V_q - 3 T_{\mathrm{blk}} \to V_q - 3 T_{\mathrm{blk}} - 1$.
   - Across U-turn $U(q, y)$ ($q < b_{\mathrm{end}}$): entry to cap step $s_{\mathrm{cap}} = 1$ drops from at least $V_q - 3 T_{\mathrm{blk}} - 1$ to $V_q - 3 T_{\mathrm{blk}} - 2$; each cap step drops by $1$ down to $V_q - 3 T_{\mathrm{blk}} - 1 - (4\ell - 2) \ge V_q - 3 T_{\mathrm{blk}} - 4\alpha + 1$ (since $\ell \le \alpha$); the step onto the entry boundary of block $q + 1$ drops to $V_{q+1} + 1 = V_q - 3 T_{\mathrm{blk}} - 4\alpha - 19 < V_q - 3 T_{\mathrm{blk}} - 4\alpha + 1$.
   - Positivity and separation from off-path values: the minimum value on $\mathrm{set}(X)$ is $f_X(v_{\mathrm{end}}(X)) = V_{b_{\mathrm{end}}} - 3 t_{\mathrm{end}} \ge (3 T_{\mathrm{blk}} + 4\alpha + 120) - 3 T_{\mathrm{blk}} = 4\alpha + 120 > 0$, while the maximum value on $\mathrm{set}(X)$ is $f_X(v_{\mathrm{start}}) = V_0 + 1 < V_0 + 100 = M_{\mathrm{big}} < f_X(u)$ for every $u \notin \mathrm{set}(X)$.
   - Uniqueness of local minimum:
     - Every $v \notin \mathrm{set}(X)$ satisfies $v \neq v_{\mathrm{start}}$ and hence has a grid neighbor $u \in [n]^d$ with $\|u - v_{\mathrm{start}}\|_1 = \|v - v_{\mathrm{start}}\|_1 - 1$; whether $u \notin \mathrm{set}(X)$ (giving $f_X(u) = f_X(v) - 1$) or $u \in \mathrm{set}(X)$ (giving $f_X(u) \le V_0 + 1 < M_{\mathrm{big}} < f_X(v)$), we have $f_X(u) < f_X(v)$, so $v$ is not a local minimum.
     - Every $v \in \mathrm{set}(X) \setminus \{v_{\mathrm{end}}(X)\}$ has its path successor $u \in \mathrm{set}(X)$ satisfying $f_X(u) < f_X(v)$, so $v$ is not a local minimum.
     - $v_{\mathrm{end}}(X)$ attains the strict global minimum of $f_X$ over $[n]^d$, and is therefore the unique local minimum of $f_X$. $\blacksquare$

3. **Coherent 4-query reduction to $\mathrm{Path}_P$:** Define $\mathrm{Path}_P$ as the partial function problem: given quantum oracle access to $O_X |v, b, z\rangle = |v, b \oplus \mathbf{1}[v \in \mathrm{set}(X)], z\rangle$ for an unknown $X \in P$, output $v_{\mathrm{end}}(X)$ with probability $\ge 2/3$.

   *Claim 3.4:* $Q_2(\mathrm{Path}_P) \le 4 \cdot QLS([n]^d)$.

   *Proof:* From the coordinates of any vertex $v \in [n]^d$ alone, we deterministically classify $v$ into one of the disjoint regions in the definition of $f_X$:
   - If $v$ lies in block $q \le b_{\mathrm{end}}$ at an active even slice $\mathrm{off} = 1 + 2t$ ($0 \le t < \max_t(q)$), define $v_{\mathrm{prev}}(v) := (v_0, \dots, v_{m-1}, v_d - \mathrm{dir}_q) \in [n]^d$. The slice $\mathrm{off} - 1 = 2t$ (which is $h_{\mathrm{entry}}(q)$ when $t = 0$ and the odd slice $z_{2 + 2(t-1)}$ when $t \ge 1$) contains **only** the single vertex $(\mathrm{coord}(B^{(q)}, w_t), v_d - \mathrm{dir}_q)$ in $\mathrm{set}(X)$. Thus, given $b_1 := \mathbf{1}[v \in \mathrm{set}(X)]$ and $b_2 := \mathbf{1}[v_{\mathrm{prev}}(v) \in \mathrm{set}(X)]$:
     $$f_X(v) = \begin{cases} \|v - v_{\mathrm{start}}\|_1 + M_{\mathrm{big}} & \text{if } b_1 = 0, \\ V_q - 3t & \text{if } b_1 = 1 \text{ and } b_2 = 1, \\ V_q - 3t - 1 & \text{if } b_1 = 1 \text{ and } b_2 = 0. \end{cases}$$
   - For every other vertex $v \in [n]^d$ (outside $[\alpha\beta]^m \times [n]$, inactive block $q > b_{\mathrm{end}}$, inactive slice $\mathrm{off} > 1 + 2 t_{\mathrm{end}}$ in $b_{\mathrm{end}}$, unused cap vertex, active U-turn cap vertex via Claim 3.2, or slice $\mathrm{off} \in \{0, 2+2t, 1+2\max_t(q), 2+2 T_{\mathrm{blk}}\}$), set $v_{\mathrm{prev}}(v) := v$; then $f_X(v)$ is uniquely determined by $v$ and $b_1 = \mathbf{1}[v \in \mathrm{set}(X)]$ alone.

   Therefore, one query to $O_{f_X} : |v, a, z\rangle \mapsto |v, a \oplus f_X(v), z\rangle$ is implemented unitarily and coherently on $|v, a, z\rangle |0\rangle_1 |0\rangle_2 |0\rangle_{\mathrm{addr}}$ by:
   1. reversibly computing $v_{\mathrm{prev}}(v)$ into the address register ($0$ queries);
   2. applying $O_X$ on $(v, \mathrm{anc}_1)$ and on $(v_{\mathrm{prev}}(v), \mathrm{anc}_2)$ ($2$ queries);
   3. reversibly computing $f_X(v)$ from $(v, b_1, b_2)$ and XORing it into $|a\rangle$ ($0$ queries);
   4. applying $O_X$ on $(v_{\mathrm{prev}}(v), \mathrm{anc}_2)$ and on $(v, \mathrm{anc}_1)$ to uncompute $\mathrm{anc}_2, \mathrm{anc}_1$ back to $|0\rangle$ ($2$ queries);
   5. uncomputing $v_{\mathrm{prev}}(v)$ back to $|0\rangle_{\mathrm{addr}}$ ($0$ queries).

   This simulates $O_{f_X}$ exactly with $4$ queries to $O_X$ and zero residual entanglement across superpositions. By Claim 3.3, any $Q$-query quantum algorithm for Local Search on $[n]^d$ returns $v_{\mathrm{end}}(X)$ with probability $\ge 2/3$ and hence solves $\mathrm{Path}_P$ using $4Q$ queries. $\blacksquare$

*(Remark on comparison oracles: Under a comparison oracle $O_{\mathrm{cmp}} |u, v, b, z\rangle = |u, v, b \oplus \mathbf{1}[f(u) < f(v)], z\rangle$, computing and uncomputing both $f_X(u)$ and $f_X(v)$ takes $8$ queries to $O_X$, yielding the same $\Theta(n^{d/3})$ bound with half the constant.)*

---

### Lemma 4 (Causality and Passing-Probability Bound)

Define $\mathcal{U} := \bigcup_{X \in P} \mathrm{set}(X) \setminus \{v_{\mathrm{start}}\}$. Assign every vertex $i \in \mathcal{U}$ a deterministic macro-step index $j(i) \in [M]$ determined purely by the coordinates of $i$:
- **Type 1 (Active macro-step slices):** If $i$ lies in block $q \le b_{\mathrm{end}}$ at slice $\mathrm{off} \in \{1 + 2t, 2 + 2t\}$ ($0 \le t < \max_t(q)$) and $t_{\mathrm{start}}(j) \le t < t_{\mathrm{start}}(j) + m s_j$ for some $j \in \{j_{\min}(q), \dots, j_{\max}(q)\}$, set $j(i) := j$.
- **Type 2 (Lazy padding, terminal slice, and exit slice):** If $i$ lies in block $q \le b_{\mathrm{end}}$ at slice $\mathrm{off} \in \{1 + 2t, 2 + 2t\}$ with $t \ge t_{\mathrm{start}}(j_{\max}(q)) + m s_{j_{\max}(q)}$, or at $\mathrm{off} = 1 + 2\max_t(q)$, or at the extra odd-parity exit slice $\mathrm{off} = 2 + 2 T_{\mathrm{blk}}$ ($q < b_{\mathrm{end}}$), set $j(i) := j_{\max}(q)$.
- **Type 3 (Cap U-turn interiors):** If $i$ lies in the cap interior of a U-turn $U(q, y)$ ($0 \le q < b_{\mathrm{end}}$), set $j(i) := j_{\max}(q)$.
- **Type 4 (Next-block entry boundaries):** If $i$ lies on $\mathrm{off} = 0$ of block $q$ with $1 \le q \le b_{\mathrm{end}}$, set $j(i) := j_{\max}(q - 1)$.

*(Note: On $\mathrm{off} = 0$ of block $0$, every $X \in P$ visits only $v_{\mathrm{start}}$, so no vertex there belongs to $\mathcal{U}$ or to $\mathrm{set}(X) \triangle \mathrm{set}(Y)$.)*

For $1 \le k' \le j \le M$, define
$$\bar{P}(k', j) := \begin{cases} 1 & \text{if } k' = j, \\ 5 \left(\dfrac{2}{2 s^*(j - k') + 1}\right)^m & \text{if } 1 \le k' < j. \end{cases}$$
Then:
1. **(Causality):** For any distinct $X, Y \in P$ with divergence index $k := X \wedge Y := \min\{r \in [M] : x_r \neq y_r\}$, every vertex $i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)$ satisfies $i \in \mathcal{U}$ and $k \le j(i)$.
2. **(Passing Bound):** For every $1 \le k' \le j \le M$, every $y \in [\alpha]^m$, and every vertex $i \in \mathcal{U}$ with $j(i) = j$,
   $$\Pr_{X' \sim \mu}\!\big[i \in \mathrm{set}(X') \mid x'_{k' - 1} = y\big] \le \bar{P}(k', j).$$

#### Proof of Lemma 4

1. For every $i \in \mathcal{U}$ with $j(i) = j$, the indicator $\mathbf{1}[i \in \mathrm{set}(X)]$ depends only on $(x_0, x_1, \dots, x_j)$: Type 1 vertices depend on $(A^{(j)}, x_j)$, which are determined by $(x_{j-1}, x_j)$; Types 2, 3, and 4 depend solely on $x_j$. Thus if $k = X \wedge Y > j(i)$, then $x_r = y_r$ for all $r \le j(i)$, forcing $i \in \mathrm{set}(X) \iff i \in \mathrm{set}(Y)$ and contradicting $i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)$. Hence $k \le j(i)$.

2. If $k' = j$, $\bar{P}(j, j) = 1$ holds trivially. Now fix $1 \le k' < j \le M$ and set $t := j - k' \ge 1$.
   By construction, each one-step Markov transition $T_r$ from $x'_{r-1}$ to $x'_r$ ($r \in [M]$) factors as a tensor product $T_r = \bigotimes_{c=0}^{m-1} T_{r, c}$ across the $m$ spatial coordinates, where $T_{r, c} = K_{s_r}$ if $r$ does not start a new block $q \ge 1$ with reflection axis $c = c_{q-1}$, and $T_{r, c} = R K_{s_r}$ if it does. Every factor $T_{r, c}$ is doubly stochastic (as a product of doubly stochastic matrices by Lemma 1(2)).
   Therefore, conditioned on $x'_{k' - 1} = y = (y_0, \dots, y_{m-1})$, the $m$ coordinates of $A^{(j)} = (A^{(j)}_0, \dots, A^{(j)}_{m-1})$ are **mutually independent**, and the transition matrix from $y_c$ to $A^{(j)}_c$ is
   $$M_{k', j, c} := T_{k', c} T_{k'+1, c} \cdots T_{j-1, c} \cdot R^{\lambda_c},$$
   where $\lambda_c \in \{0, 1\}$ equals $1$ iff $j = j_{\min}(q)$ for some $q \ge 1$ and $c = c_{q-1}$.
   By Lemma 2(2), the $t$ consecutive indices $\{k', k'+1, \dots, j - 1\}$ contain an index $u$ with $s_u \ge s^*(t)$. Since $K_{s_u}$ appears as a factor of $T_{u, c}$ inside $M_{k', j, c}$ and all factors to its left and right are doubly stochastic, Lemma 1(3) yields, for every $c \in \{0, \dots, m - 1\}$ and every $a \in [\alpha]$,
   $$\Pr\!\big[A^{(j)}_c = a \mid x'_{k'-1} = y\big] = M_{k', j, c}(y_c, a) \le \frac{2}{2 s_u + 1} \le \frac{2}{2 s^*(t) + 1} =: q(t).$$
   Moreover, conditioned on $A^{(j)}$, the coordinates $x'_{j, c} \sim K_{s_j}(A^{(j)}_c, \cdot)$ remain mutually independent across $c \in \{0, \dots, m - 1\}$, and double stochasticity of $K_{s_j}$ gives $\Pr[x'_{j, c} = b \mid x'_{k'-1} = y] \le q(t)$ for every $b \in [\alpha]$.

   Now verify the bound across all four vertex types with $j(i) = j$:
   - **Type 1:** Let $i$ have local offset $u = (u_0, \dots, u_{m-1}) \in [\alpha]^m$ in block $q(j)$ at fine step $t' = t_{\mathrm{start}}(j) + c s_j + r$ (phase $c \in \{0, \dots, m - 1\}$, sub-step $r \in \{0, \dots, s_j - 1\}$).
     - For $\ell < c$: coordinate $\ell$ has already completed its phase and equals $x'_{j, \ell}$, hitting $u_\ell$ with probability $\le q(t)$.
     - For $\ell > c$: coordinate $\ell$ has not started its phase and equals $A^{(j)}_\ell$, hitting $u_\ell$ with probability $\le q(t)$.
     - For $\ell = c$: on an even slice $\mathrm{off} = 1 + 2t'$, coordinate $c$ visits $W_c^{(r)}$ and possibly $W_c^{(r+1)}$, which hits $u_c$ with probability $\le 5 q(t)$ by Lemma 1(4); on an odd slice $\mathrm{off} = 2 + 2t'$, coordinate $c$ visits only $W_c^{(r+1)}$, which hits $u_c$ with probability $\le 3 q(t) \le 5 q(t)$ by Lemma 1(4).
     By mutual independence of the $m$ coordinates:
     $$\Pr\!\big[i \in \mathrm{set}(X') \mid x'_{k'-1} = y\big] \le 5 q(t) \cdot q(t)^{m - 1} = 5 q(t)^m = \bar{P}(k', j).$$
   - **Types 2 and 3:** By construction and Claim 3.2, $i \in \mathrm{set}(X') \iff x'_j = u$ for a unique offset $u \in [\alpha]^m$, which has probability $\prod_{c=0}^{m-1} \Pr[x'_{j, c} = u_c \mid x'_{k'-1} = y] \le q(t)^m < \bar{P}(k', j)$.
   - **Type 4:** Here $j = j_{\max}(q - 1)$ and $i \in \mathrm{set}(X') \iff R_{q-1}(x'_j) = u \iff x'_j = R_{q-1}(u)$ for $i$'s local offset $u \in [\alpha]^m$, again with probability $\le q(t)^m < \bar{P}(k', j)$. $\blacksquare$

---

### Theorem 2 (Self-Contained Probability-Weighted Quantum Adversary Bound) and Proof of Theorem 1

Define the symmetric relation
$$R_P := \big\{(X, Y) \in P \times P : v_{\mathrm{end}}(X) \neq v_{\mathrm{end}}(Y)\big\}.$$
For every $(X, Y) \in R_P$ with $k := X \wedge Y \in [M]$, let $\mu_{<k}(X) := \prod_{r=1}^{k-1} \Pr[x_{r-1} \to x_r]$ be the probability of the shared prefix $(x_0, \dots, x_{k-1})$ (so $\mu_{<k}(X) = \mu_{<k}(Y) > 0$), and $\mu_{\ge k}(X) := \mu(X) / \mu_{<k}(X) = \Pr_{X' \sim \mu}[X'_{k..M} = X_{k..M} \mid x'_{k-1} = x_{k-1}]$.

Define the symmetric positive weights on $R_P$:
$$w(X, Y) := \frac{\mu(X)\mu(Y)}{\mu_{<k}(X)} = \mu(X) \, \mu_{\ge k}(Y) = \mu(Y) \, \mu_{\ge k}(X) > 0.$$
For every $(X, Y) \in R_P$ and every $i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)$ (which satisfies $i \in \mathcal{U}$ and $k \le j(i)$ by Lemma 4(1)), set $a_{k, j} := \sqrt{\bar{P}(k, j)} > 0$, $b_{k, j} := 1/\sqrt{\bar{P}(k, j)} > 0$, and define
$$u(X, Y, i) := \begin{cases} a_{k, j(i)} \, w(X, Y) & \text{if } i \in \mathrm{set}(X) \setminus \mathrm{set}(Y), \\ b_{k, j(i)} \, w(X, Y) & \text{if } i \in \mathrm{set}(Y) \setminus \mathrm{set}(X), \end{cases} \qquad v(X, Y, i) := u(Y, X, i).$$
Clearly $u(X, Y, i) \, v(X, Y, i) = w(X, Y)^2$ whenever $(X, Y) \in R_P$ and $i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)$.
Define the marginals
$$w_X := \sum_{Y : (X, Y) \in R_P} w(X, Y), \qquad u_{X, i} := \sum_{\substack{Y : (X, Y) \in R_P \\ i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)}} u(X, Y, i), \qquad v_{Y, i} := \sum_{\substack{X : (X, Y) \in R_P \\ i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)}} v(X, Y, i) = u_{Y, i}.$$

#### Step 1: Lower Bound on $w_X$
Fix any $X \in P$. Grouping $Y \in P$ with $(X, Y) \in R_P$ (equivalently $y_M \neq x_M$) by $k = X \wedge Y \in [M]$:
$$w_X = \sum_{k=1}^M \sum_{\substack{Y : X \wedge Y = k \\ y_M \neq x_M}} \mu(X) \, \mu_{\ge k}(Y) = \mu(X) \sum_{k=1}^M \Pr_{Y' \sim \mu}\!\big[y'_k \neq x_k \text{ and } y'_M \neq x_M \mid y'_{k-1} = x_{k-1}\big].$$
By a union bound on the complementary event:
$$\Pr\!\big[y'_k \neq x_k \text{ and } y'_M \neq x_M \mid y'_{k-1} = x_{k-1}\big] \ge 1 - \Pr\!\big[y'_k = x_k \mid y'_{k-1} = x_{k-1}\big] - \Pr\!\big[y'_M = x_M \mid y'_{k-1} = x_{k-1}\big].$$
- For every $k \in [M]$: since $s_k \ge 1$ and $m \ge 3$, Lemma 1(2) gives $\Pr[y'_k = x_k \mid y'_{k-1} = x_{k-1}] \le \left(\frac{2}{2 s_k + 1}\right)^m \le \left(\frac{2}{3}\right)^m \le \frac{8}{27}$.
- For every $k \in [M]$: the transition from $y'_{k-1}$ to $y'_M$ consists of the $t := M - k + 1 \in \{1, \dots, M\}$ consecutive macro-steps $\{k, \dots, M\}$. By Lemma 2(2) (applied to $\{k, \dots, M\}$ of length $t$) and Lemma 1(3), there exists $u \in \{k, \dots, M\}$ with $s_u \ge s^*(t)$, so $\Pr[y'_M = x_M \mid y'_{k-1} = x_{k-1}] \le \left(\frac{2}{2 s^*(t) + 1}\right)^m$.
  Summing over $t = 1, \dots, M$ by Lemma 2(3), and using $\alpha \ge 4 \implies (\alpha - 1)^m \ge 3^3 = 27$ and $M \ge 25$ (Lemma 3A):
  $$\sum_{k=1}^M \Pr\!\big[y'_M = x_M \mid y'_{k-1} = x_{k-1}\big] < 4 + \frac{M}{(\alpha - 1)^m} \le \frac{4}{25} M + \frac{1}{27} M.$$
Consequently, for every $X \in P$:
$$w_X > \left(1 - \frac{8}{27} - \frac{1}{27} - \frac{4}{25}\right) M \, \mu(X) = \frac{38}{75} M \, \mu(X) > \frac{1}{2} M \, \mu(X).$$

#### Step 2: Upper Bound on $u_{X, i}$ and $v_{Y, i}$
Fix any $X \in P$ and any vertex $i \in V([n]^d)$. If $i \notin \mathcal{U}$, then no $Y \in P$ differs from $X$ at $i$, so $u_{X, i} = 0$. Otherwise, let $j := j(i) \in [M]$. By Lemma 4(1), every contributing $Y$ satisfies $k' := X \wedge Y \le j$.
- **Case 1 ($i \in \mathrm{set}(X)$):** Every contributing $Y$ has $i \in \mathrm{set}(X) \setminus \mathrm{set}(Y)$, so $u(X, Y, i) = a_{k', j} w(X, Y)$:
  $$u_{X, i} \le \mu(X) \sum_{k'=1}^j a_{k', j} \underbrace{\sum_{Y : X \wedge Y = k'} \mu_{\ge k'}(Y)}_{\le 1} \le \mu(X) \sum_{k'=1}^j \sqrt{\bar{P}(k', j)}.$$
- **Case 2 ($i \notin \mathrm{set}(X)$):** Every contributing $Y$ has $i \in \mathrm{set}(Y) \setminus \mathrm{set}(X)$, so $u(X, Y, i) = b_{k', j} w(X, Y)$:
  $$u_{X, i} = \mu(X) \sum_{k'=1}^j b_{k', j} \sum_{\substack{Y : (X, Y) \in R_P \\ X \wedge Y = k',\ i \in \mathrm{set}(Y)}} \mu_{\ge k'}(Y) \le \mu(X) \sum_{k'=1}^j b_{k', j} \Pr_{Y' \sim \mu}\!\big[i \in \mathrm{set}(Y') \mid y'_{k'-1} = x_{k'-1}\big].$$
  *(Notice that dropping the constraints $y'_{k'} \neq x_{k'}$ and $y'_M \neq x_M$ yields an unconditioned Markov chain probability with no factor-of-$2$ conditioning loss.)* By Lemma 4(2), the probability is at most $\bar{P}(k', j)$, so $b_{k', j} \bar{P}(k', j) = \sqrt{\bar{P}(k', j)}$, giving the identical upper bound
  $$u_{X, i} \le \mu(X) \sum_{k'=1}^j \sqrt{\bar{P}(k', j)}.$$

Using Lemma 2(3), $M \le (\alpha - 1)^{m/2}$ (Lemma 3A(3)), and $\sqrt{5} < \frac{9}{4}$ (since $5 \cdot 16 = 80 < 81 = 9^2$):
$$\sum_{k'=1}^j \sqrt{\bar{P}(k', j)} = 1 + \sqrt{5} \sum_{t=1}^{j-1} \left(\frac{2}{2 s^*(t) + 1}\right)^{m/2} < 1 + \frac{9}{4} \left(15 + \frac{M}{(\alpha - 1)^{m/2}}\right) \le 1 + \frac{9}{4}(15 + 1) = 37.$$
Combining with Step 1 ($w_X > \frac{1}{2} M \mu(X)$), we obtain for **every** $X, Y \in P$ and **every** $i \in V([n]^d)$:
$$u_{X, i} < 37 \, \mu(X) < \frac{74}{M} \, w_X, \qquad v_{Y, i} = u_{Y, i} < 37 \, \mu(Y) < \frac{74}{M} \, w_Y.$$

#### Step 3: Self-Contained Quantum Query Lower Bound
Let $\mathcal{A}$ be any $Q$-query quantum algorithm solving $\mathrm{Path}_P$ with error probability $\epsilon \le 1/3$ on every $X \in P$. For each $X \in P$ and $t \in \{0, 1, \dots, Q\}$, let $|\psi_X^t\rangle$ be the unit state vector of $\mathcal{A}$ on input $X$ after $t$ queries to $O_X$ (and interleaved input-independent unitaries $U_t$). For $0 \le t < Q$, decompose $|\psi_X^t\rangle = \sum_{i \in V} |\psi_{X, i}^t\rangle$, where $|\psi_{X, i}^t\rangle := (\Pi_i \otimes I_{\mathrm{ans}} \otimes I_{\mathrm{work}}) |\psi_X^t\rangle$ is the projection onto querying vertex $i$ on the $(t + 1)$-st query (so $\sum_{i \in V} \|\psi_{X, i}^t\|^2 = 1$).

Define the progress function
$$W_t := \sum_{(X, Y) \in R_P} w(X, Y) \, \big|\langle \psi_X^t | \psi_Y^t \rangle\big|, \qquad W_{\mathrm{tot}} := \sum_{(X, Y) \in R_P} w(X, Y) = \sum_{X \in P} w_X = \sum_{Y \in P} w_Y > 0.$$
*(Note $W_{\mathrm{tot}} > 0$ because $w_X > \frac{1}{2} M \mu(X) > 0$ for all $X \in P$.)*

1. **Initial state:** $|\psi_X^0\rangle = |\psi_Y^0\rangle$ is input-independent, so $W_0 = W_{\mathrm{tot}}$.
2. **Final state:** Let $\{E_v\}_{v \in V}$ be the final POVM ($\sum_v E_v = I$, $E_v \succeq 0$). For every $(X, Y) \in R_P$, we have $v_{\mathrm{end}}(X) \neq v_{\mathrm{end}}(Y)$, so $p := \langle \psi_X^Q | E_{v_{\mathrm{end}}(X)} | \psi_X^Q \rangle \ge 1 - \epsilon$ and $q' := \langle \psi_Y^Q | E_{v_{\mathrm{end}}(X)} | \psi_Y^Q \rangle \le 1 - \langle \psi_Y^Q | E_{v_{\mathrm{end}}(Y)} | \psi_Y^Q \rangle \le \epsilon$. Setting $P_1 := E_{v_{\mathrm{end}}(X)}^{1/2}$ and $P_2 := (I - E_{v_{\mathrm{end}}(X)})^{1/2}$ (so $P_1^2 + P_2^2 = I$), Cauchy–Schwarz gives
   $$\big|\langle \psi_X^Q | \psi_Y^Q \rangle\big| = \big|\langle P_1 \psi_X^Q | P_1 \psi_Y^Q \rangle + \langle P_2 \psi_X^Q | P_2 \psi_Y^Q \rangle\big| \le \sqrt{p q'} + \sqrt{(1 - p)(1 - q')}.$$
   Write $p = \cos^2 \theta$ and $q' = \sin^2 \phi$ with $\theta, \phi \in [0, \arcsin\sqrt{\epsilon}]$. Then $\sqrt{p q'} + \sqrt{(1 - p)(1 - q')} = \cos\theta \sin\phi + \sin\theta \cos\phi = \sin(\theta + \phi) \le \sin(2 \arcsin\sqrt{\epsilon}) = 2\sqrt{\epsilon(1 - \epsilon)}$ (since $0 \le \theta + \phi \le 2 \arcsin\sqrt{\epsilon} \le \pi/2$ for $\epsilon \le 1/2$, where $\sin$ is increasing). For $\epsilon \le 1/3$, $2\sqrt{\epsilon(1 - \epsilon)} \le \frac{2\sqrt{2}}{3}$, and since $17^2 = 289 > 288 = (12\sqrt{2})^2$, we have $1 - \frac{2\sqrt{2}}{3} > \frac{1}{18}$. Thus
   $$W_0 - W_Q \ge \left(1 - \frac{2\sqrt{2}}{3}\right) W_{\mathrm{tot}} > \frac{1}{18} W_{\mathrm{tot}}.$$
3. **One-query progress bound:** For each $0 \le t < Q$ and $(X, Y) \in R_P$, since $U_{t+1}$ is unitary and $O_X^\dagger O_Y$ acts as the identity on query subspaces $i \notin \mathrm{set}(X) \triangle \mathrm{set}(Y)$,
   $$\big|\langle \psi_X^{t+1} | \psi_Y^{t+1} \rangle - \langle \psi_X^t | \psi_Y^t \rangle\big| = \left|\sum_{i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)} \langle \psi_{X, i}^t | (O_X^\dagger O_Y - I) | \psi_{Y, i}^t \rangle\right| \le 2 \sum_{i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)} \|\psi_{X, i}^t\| \|\psi_{Y, i}^t\|.$$
   By the reverse triangle inequality, $w(X, Y) = \sqrt{u(X, Y, i) \, v(X, Y, i)}$, and Cauchy–Schwarz over all triples $(X, Y, i)$ with $(X, Y) \in R_P$ and $i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)$:
   $$|W_{t+1} - W_t| \le 2 \sum_{(X, Y) \in R_P} \sum_{i \in \mathrm{set}(X) \triangle \mathrm{set}(Y)} \left(\sqrt{u(X, Y, i)} \, \|\psi_{X, i}^t\|\right) \left(\sqrt{v(X, Y, i)} \, \|\psi_{Y, i}^t\|\right)$$
   $$\le 2 \sqrt{\sum_{X \in P} \sum_{i \in V} u_{X, i} \|\psi_{X, i}^t\|^2} \cdot \sqrt{\sum_{Y \in P} \sum_{i \in V} v_{Y, i} \|\psi_{Y, i}^t\|^2}.$$
   Applying Step 2 ($u_{X, i} < \frac{74}{M} w_X$, $v_{Y, i} < \frac{74}{M} w_Y$) and $\sum_{i \in V} \|\psi_{X, i}^t\|^2 = 1$:
   $$|W_{t+1} - W_t| < 2 \sqrt{\frac{74}{M} \sum_{X \in P} w_X} \cdot \sqrt{\frac{74}{M} \sum_{Y \in P} w_Y} = \frac{148}{M} W_{\mathrm{tot}}.$$

#### Proof of Theorem 1
Telescoping $W_0 - W_Q \le \sum_{t=0}^{Q-1} |W_{t+1} - W_t|$ and cancelling $W_{\mathrm{tot}} > 0$ yields
$$\frac{1}{18} < Q \cdot \frac{148}{M} \implies Q_2(\mathrm{Path}_P) > \frac{M}{2{,}664}.$$
By Claim 3.4 ($Q_2(\mathrm{Path}_P) \le 4 \cdot QLS([n]^d)$) and Lemma 3A(3) ($M \ge \frac{n^{d/3}}{32 m \cdot 2^m}$), for every $d \ge 4$ and all $n \ge n_0(d)$:
$$QLS([n]^d) \ge \frac{1}{4} Q_2(\mathrm{Path}_P) > \frac{M}{10{,}656} \ge \frac{n^{d/3}}{340{,}992 \cdot (d - 1) \cdot 2^{d - 1}}.$$
Specializing to $d = 4$ ($m = 3$, $n_0(4) = 16^9$, $340{,}992 \cdot 3 \cdot 8 = 8{,}183{,}808$) gives $QLS([n]^4) > \frac{n^{4/3}}{8{,}183{,}808}$ for all $n \ge 16^9$, and specializing to $d = 5$ ($m = 4$, $n_0(5) = 20^6$, $340{,}992 \cdot 4 \cdot 16 = 21{,}823{,}488$) gives $QLS([n]^5) > \frac{n^{5/3}}{21{,}823{,}488}$ for all $n \ge 20^6$. Combined with Aaronson's matching upper bound $QLS([n]^d) = O(n^{d/3})$, we conclude that $QLS([n]^d) = \Theta(n^{d/3})$ for every fixed $d \ge 4$, settling $QLS([n]^4) = \Theta(n^{4/3})$ and $QLS([n]^5) = \Theta(n^{5/3})$. $\blacksquare$

---

## 5. Exact Computational Verification (`verify.py`)

The companion pure-stdlib exact-arithmetic verifier [`verify.py`](verify.py) (zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, zero `random`) verifies every quantitative and combinatorial component of the proof in 6 independent suites:
- **Suite 1 (Lemma 1):** Exact `Fraction` verification of $1$-Lipschitz property of $\phi_\alpha$, disjointness of residue classes ($2y \not\equiv 1 \pmod{2\alpha}$), symmetry, double stochasticity, jump locality $|y - x| \le s$, entrywise bound $K_s(x, y) \le \frac{2}{2s+1}$ for all $2 \le \alpha \le 20$ and $1 \le s < \alpha$, plus composition stability with reflection $R$ and exact $3q$ / $5q$ intermediate-step passing bounds across all $2 \le \alpha \le 8$, all $(s, s_0, x_0, r)$.
- **Suite 2 (Lemma 2):** Exact integer verification of $\sum_{j=1}^M s_j \le 4M$, interval maximum $\max_{u \in \{k', \dots, j-1\}} s_u \ge s^*(j - k')$ over all intervals (including $t = 1$), and exact rational geometric-series tail bounds ($25 < 27$, $3/(1 - 4/5) = 15$, $3/(1 - 4/27) = 81/23 < 4$, plus direct exact sum checks).
- **Suite 3 (Lemma 3B–3C):** Full concrete grid construction and exhaustive vertex-by-vertex verification across $[12]^3$ ($1{,}728$ vertices, $\alpha = 2$, even $n$), $[13]^3$ ($2{,}197$ vertices, $\alpha = 2$, odd $n$), $[18]^3$ ($5{,}832$ vertices, $\alpha = 3$, even $n$), $[19]^3$ ($6{,}859$ vertices, $\alpha = 3$, odd $n$), and $[14]^4$ ($38{,}416$ vertices, $d = 4$): verifies Hamiltonian path adjacency, pairwise-disjoint concentric-shell U-turns for both $s_{\mathrm{dir}} \in \{+1, -1\}$ and top/bottom caps, simple path without self-intersection, strict decrease of $f_X$, unique local minimum at $v_{\mathrm{end}}(X)$ over all $n^d$ vertices, and exact reproduction of $f_X(v)$ by the 2-query membership simulation at every vertex.
- **Suite 4 (Lemma 4):** Exact `Fraction` dynamic-programming verification of the multi-scale transition matrix $M_{k', j, c}$ and $5q$ intermediate passing bound across all $496$ pairs $(k', j)$ for $\alpha = 10$, $M = 32$, $s_j \in \{1, 3, 9\}$ with $5$ interleaved reflections.
- **Suite 5 (Theorem 2):** Exact `Fraction` brute-force adversary verification (using exact `math.isqrt` rational weights satisfying $u(X, Y, i) v(X, Y, i) = w(X, Y)^2$ identically!) on both a $2$-dimensional spatial path family ($64$ paths) and a multi-scale block-threaded family ($63$ paths) featuring odd $n$, lazy padding, top & bottom U-turns, reflections, non-uniform $s_j \in \{1, 2\}$, and mid-block termination.
- **Suite 6 (Lemma 3A, Theorem 1 Constants, and AST Purity):** Exact integer arithmetic verification of every constant inequality ($25 < 27$, $81/23 < 4$, $5 \cdot 16 < 81$, $1 + \frac{9}{4} \cdot 16 = 37$, $17^2 > 288$, $38/75 > 1/2$, $18 \cdot 148 = 2{,}664$, $4 \cdot 2{,}664 = 10{,}656$, $32 \cdot 10{,}656 = 340{,}992$), exact Lemma 3A threshold checks at $n = n_0(d)$ for all $4 \le d \le 12$ (including $n_0(4) = 16^9$ and $n_0(5) = 20^6$), plus self-AST purity verification of `verify.py`.
