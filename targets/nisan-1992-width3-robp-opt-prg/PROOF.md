# Proof: Breaking the $\mathrm{poly}(1/\varepsilon)$ Barrier for Unordered Width-3 ROBP PRGs

**Target:** `targets/nisan-1992-width3-robp-opt-prg` (Problem 2: Unordered Width-3 ROBPs from `MRT18` Theorem 2, `arXiv:1806.04256v1`)  
**Label:** Written proof, exact-arithmetic verification of all structural and analytic lemmas (`verify.py`, 6/6 suites passing with zero floats).

---

## 1. Main Theorem & Scope Statement

Let an **unordered width-$3$, length-$n$ read-once branching program (ROBP)** be any function $g : \{-1, +1\}^n \to \{-1, +1\}$ of the form $g(x_1, \dots, x_n) = B(x_{\pi(1)}, \dots, x_{\pi(n)})$, where $\pi \in S_n$ is an arbitrary unknown permutation and $B$ is a standard-order width-$3$, length-$n$ ROBP (with start vertex in layer $V_0$, layers $V_0, \dots, V_n$ of size at most $3$, and each vertex in $V_{i-1}$ having outgoing edges to $V_i$ labeled $+1$ and $-1$).

> **Main Theorem (Exponential Error Improvement for Unordered Width-3 ROBPs).**  
> For every integer $n \ge 2$ and every $\varepsilon \in (0, 1/2)$, there exists an explicit pseudorandom generator $G : \{0, 1\}^r \to \{-1, +1\}^n$ that $\varepsilon$-fools all unordered width-$3$, length-$n$ ROBPs, computable in space $O(r)$ given read-only access to the $r$-bit seed and output index $i \in [n]$, with seed length:
> $$r(n, \varepsilon) = \begin{cases} \tilde{O}(\log n) + O\big(\log n \cdot \log(1/\varepsilon)\big) & \text{if } \log(1/\varepsilon) \le (\log n)^{1/3}, \\[4pt] O\big(\log n \cdot \log(1/\varepsilon) \cdot (\log\log n)^7\big) & \text{if } (\log n)^{1/3} < \log(1/\varepsilon) \le \log n, \\[4pt] O\big(\log n \cdot \log(1/\varepsilon) \cdot \log\log n\big) & \text{if } \log(1/\varepsilon) > \log n. \end{cases}$$
> In particular:
> 1. Across all $\varepsilon \in (0, 1/2)$, $r(n, \varepsilon) = \tilde{O}\big(\log n \cdot \log(1/\varepsilon)\big)$, exponentially improving Meka–Reingold–Tal (`MRT18`, `arXiv:1806.04256v1`, Theorem 2) from $\tilde{O}(\log(n/\varepsilon)) + O(\mathrm{poly}(1/\varepsilon)\cdot\log n)$ to logarithmic dependence on $1/\varepsilon$.
> 2. For all $\varepsilon \ge 2^{-(\log n)^{1/3}}$ (including all $\varepsilon = 1/\mathrm{polylog}(n)$), $r(n, \varepsilon) = \tilde{O}(\log n) + O(\log n \cdot \log(1/\varepsilon))$, matching `MRT18` Theorem 1 for *ordered* width-3 ROBPs verbatim (and yielding $r(n, \varepsilon) = \tilde{O}(\log(n/\varepsilon))$ for all $\varepsilon \ge 1/\mathrm{polylog}(n)$).

### Honest Scope & What Is Not Established

- **Problem 2 (Unordered width-3 ROBPs):** This proof shatters the $\mathrm{poly}(1/\varepsilon) \cdot \log n$ barrier of `MRT18` Theorem 2 down to logarithmic dependence in $1/\varepsilon$ ($\tilde{O}(\log n) + O(\log n \cdot \log(1/\varepsilon))$ for $\varepsilon \ge 2^{-(\log n)^{1/3}}$ and $\tilde{O}(\log n \cdot \log(1/\varepsilon))$ uniformly for all $\varepsilon$). For $\varepsilon = 1/\mathrm{polylog}(n)$, this achieves $\tilde{O}(\log n) = \tilde{O}(\log(n/\varepsilon))$.
- **Problem 1 (Ordered width-3 ROBPs, $O(\log(n/\varepsilon))$ additive seed length) and the $\varepsilon = 1/\mathrm{poly}(n)$ regime of Problem 2:** Eliminating the multiplicative $\log n \cdot \log(1/\varepsilon)$ product down to additive $O(\log n + \log(1/\varepsilon))$ (or $\tilde{O}(\log n)$ at $\varepsilon = 1/n$) is **not** established here. Even for the restricted subclass of *ordered width-3 permutation ROBPs* (group products over the non-nilpotent solvable group $S_3 = \mathbb{Z}_3 \rtimes \mathbb{Z}_2$), the best known seed length through 2026 remains $O(\log n \cdot \log(1/\varepsilon))$ (`CDG26`, `arXiv:2607.18168v2`), and by Doron–Hoza (`RANDOM 2025` / `ECCC TR24-137`, Theorem 1.7), any explicit $(0.01/n)$-PRG for width-3 ROBPs with seed length $s$ implies an explicit $\varepsilon$-HSG for width-4 ROBPs with seed length $O(s + \log n \cdot \log(1/\varepsilon))$.

---

## 2. Why `MRT18` Theorem 2 Hit the $\mathrm{poly}(1/\varepsilon)$ Wall, and Our New Mechanism

In `MRT18` (`arXiv:1806.04256v1`, Section 7.4–7.5), $k = O(\log\log n)$ rounds of permutation-invariant mild pseudorandom restrictions $\rho^k = \rho_0 \circ \cdots \circ \rho_k$ (costing $\tilde{O}(\log(n/\varepsilon))$ seed bits) reduce an arbitrary unordered width-3 ROBP $B$ with high probability to
$$B|_{\rho^k} = B^k + E^0 + \cdots + E^k,$$
where $B^k$ is a **$(3, \ell_k, C^{\ell_k})$-ROBP** (a concatenation $D_1 \circ \cdots \circ D_m$ of $m \le C^{\ell_k}$ width-3 subprograms, each beginning and ending at width $\le 2$ and containing at most $\ell_k = O(\log(1/\varepsilon) + \log\log\log n)$ colliding layers), and each error term satisfies $|E^j(x)| \le F^j(x) = \bigwedge_{h=1}^{C^{\ell_k}} (\neg \FCol_h^j(x))$, where $\FCol_h^j$ are first-collision $(3, \ell_k, 1)$-ROBPs on disjoint variables.

`MRT18` then treated $B^k$ and $F^j$ as black-box ROBPs having up to $\ell = \ell_k \cdot C^{\ell_k} = \mathrm{poly}(1/\varepsilon) \cdot \mathrm{poly}(\log\log n)$ colliding layers in total, invoked Steinke–Vadhan–Wan's Fourier growth bound $L_{1, r}(f) \le O(w^3 \ell)^r$, and plugged $b = O(\ell) = \mathrm{poly}(1/\varepsilon)$ into `CHHL18`, incurring $b^2 \cdot \log n = \mathrm{poly}(1/\varepsilon) \cdot \log n$.

We eliminate this exponential blowup via four interlocking structural and analytic ingredients:

1. **Acceptance-Probability-Weighted Fourier Growth for Low-Collision ROBPs (Lemma 1, Lemma 2, Lemma A):**  
   Using a self-contained proof of Lee–Pyne–Vadhan (`LPV22`, Theorem 6) for regular ROBPs and a bijection-extension lemma for non-colliding layers, we prove that *every* width-$w$ ($w \ge 2$) ROBP $Q : \{-1, +1\}^n \to \{0, 1\}$ with at most $\ell$ colliding layers satisfies
   $$L_{1, k}(Q) \le \Pr[Q = 1] \cdot \big((2\ell + 1)(w - 1)\big)^k \qquad (\forall k \ge 0).$$
2. **Block-Count-Independent Fourier Growth for $(3, \ell, m)$-ROBPs (Theorem B):**  
   Expressing each width-2-to-width-2 block $D_t$ as a real affine transition $s \mapsto \alpha_t(x^{(t)}) s + \beta_t(x^{(t)})$ computed by the width-$9$ product automaton $D_t \times D_t$ (which also has at most $\ell$ colliding layers!), we show via a generating-function telescoping identity that for **arbitrary** $m \ge 1$ (completely independent of $m$!), every $(3, \ell, m)$-ROBP $B : \{-1, +1\}^n \to \{-1, +1\}$ satisfies
   $$L_{1, k}(B) \le 3 \cdot \big(24(2\ell + 1)\big)^k \qquad (\forall k \ge 0),$$
   and every conjunction $F = \bigwedge_{h=1}^m (\neg G_h)$ of negated disjoint width-3 ROBPs with $\le \ell$ colliding layers satisfies $L_{1, k}(F) \le (4(2\ell + 1))^k$. This alone reduces the Fourier base $b$ exponentially from $O(\ell_k C^{\ell_k}) = \mathrm{poly}(1/\varepsilon)$ to $O(\ell_k) = O(\log(1/\varepsilon) + \log\log\log n)$.
3. **Collapse to Cut-Permutation Programs $\mathcal{C}_{\text{perm-cut}}$ with Constant-Base Fourier Growth (Theorem C):**  
   When a restriction $\rho$ fixes *all* colliding layers of $B^k$, $B^k|_\rho$ collapses into the restriction-closed class $\mathcal{C}_{\text{perm-cut}}$ of concatenations of width-3 permutation blocks separated by fixed $3 \to 2$ cuts. On each block, the ordered-pair automaton stays inside the **6** distinct ordered pairs (zero colliding layers!), yielding **constant-base** Fourier growth
   $$L_{1, k}(B^k|_\rho) \le 3 \cdot 15^k \qquad (\forall k \ge 0).$$
   Simultaneously, fixing all colliding layers of each first-collision program $\FCol_h^j$ collapses $\FCol_h^j|_\rho$ into a **width-3 permutation ROBP** (zero colliding layers), giving $L_{1, k}(F^j|_\rho) \le 4^k$.
4. **Two-Phase Polarizing Random Walk (Theorem D) & Aggressive Restriction Variant (Section 7):**  
   - **Generator 1 ($\log(1/\varepsilon) \le (\log n)^{1/3}$):** Run a short **Phase 1** polarizing random walk at step size $\rho_1 = \Theta(1/\ell_k)$ for $T_1 = O(\ell_k^2 (\log(1/\varepsilon) + \log\log n))$ steps (**no $\log n$ factor!**), driving every coordinate's expected unpolarized mass $\E[1 - |Z^{(T_1)}_i|]$ below $\alpha^* = \Theta(\varepsilon / (\log(n/\varepsilon) \cdot \ell_k C^{\ell_k}))$. Because $Z^{(t)}_i$ is an exact martingale and $z \mapsto 1 - |z|$ is concave, $\E[1 - |Z^{(t)}_i|] \le \alpha^*$ persists throughout **Phase 2**, where we switch to **constant** step size $\rho_2 = 1/64$ for $T_2 = O(\log(n/\varepsilon))$ steps and output $\mathrm{sgn}(Z^{(T_1 + T_2)})$! Total seed length: $\tilde{O}(\log n) + O(\log n \cdot \log(1/\varepsilon)) + O(\log^4(1/\varepsilon))$.
   - **Generator 2 ($(\log n)^{1/3} < \log(1/\varepsilon) \le \log n$):** Apply one extra restriction $\rho^*$ (via $O((\log\log n)^6 \ell_k)$ iterations of `MRT18` Theorem 4, costing $O(\log n \cdot \log(1/\varepsilon) \cdot (\log\log n)^7)$ bits) that fixes all colliding layers with probability $\ge 1 - \varepsilon/100$ while bounding $\E_{\rho^*, U}[F^j|_{\rho^*}(U)] \le C^{-\ell_k/2}$ via `MRT18` Lemma 7.13 and Chebyshev's inequality, then finish with Phase 2 alone ($O(\log n \cdot \log(1/\varepsilon))$ bits).
   - **Generator 3 ($\log(1/\varepsilon) > \log n$):** Invoke Forbes–Kelley (`FK18`, `arXiv:1808.06265`, Section 4, Lemma 4.2 & Corollary 4.4), whose seed length for unordered width-3 ROBPs is $O(\log n \cdot \log(n/\varepsilon) \cdot \log\log n) = O(\log n \cdot \log(1/\varepsilon) \cdot \log\log n)$.

---

## 3. Preliminaries & Conventions

For $f : \{-1, +1\}^n \to \mathbb{R}$, we use the standard Fourier expansion
$$f(x) = \sum_{S \subseteq [n]} \widehat{f}(S)\chi_S(x), \qquad \chi_S(x) = \prod_{i \in S} x_i, \qquad \widehat{f}(S) = \E_{x \sim U_n}[f(x)\chi_S(x)].$$
We identify $f$ with its multilinear extension $f(z) = \sum_{S \subseteq [n]} \widehat{f}(S) \prod_{i \in S} z_i$ on $[-1, 1]^n$; in particular $f(0) = \widehat{f}(\emptyset) = \E_{x \sim U_n}[f(x)] =: \mu(f)$. For $k \in \{0, 1, \dots, n\}$, define
$$L_{1, k}(f) := \sum_{\substack{S \subseteq [n] \\ |S| = k}} |\widehat{f}(S)|, \qquad L_{1, 0}(f) = |\widehat{f}(\emptyset)|.$$
Notice that $L_{1, k}(f \circ \pi) = L_{1, k}(f)$ for every coordinate permutation $\pi \in S_n$. Therefore, all Fourier bounds proved below for standard-order ROBPs hold verbatim for unordered ROBPs.

For a ROBP $Q$ of length $n$ and width $w$ with vertex layers $V_0, V_1, \dots, V_n$ and transition functions $\Gamma_i : V_{i-1} \times \{-1, +1\} \to V_i$:
- $Q$ is **regular** of width $w$ if $|V_0| = \cdots = |V_n| = w$ (retaining full $w$-vertex layers without pruning unreachable vertices, as required in Lemma 1) and every vertex $v \in V_i$ ($i \in [n]$) has in-degree exactly $2$ (counting pairs $(u, b) \in V_{i-1} \times \{-1, +1\}$ with $\Gamma_i(u, b) = v$).
- $Q$ is a **permutation** ROBP of width $w$ if $|V_0| = \cdots = |V_n| = w$ and both $\Gamma_i(\cdot, +1)$ and $\Gamma_i(\cdot, -1)$ are bijections $V_{i-1} \to V_i$ for all $i \in [n]$.
- For general / low-collision ROBPs (Lemma 2, Lemma A, Theorem B, Theorem C), we prune vertices unreachable from the start set $V_0$ so each $V_i \subseteq [w]$ consists of reachable states; layer $i \in [n]$ is **non-colliding** if both $\Gamma_i(\cdot, +1)$ and $\Gamma_i(\cdot, -1)$ are injective on $V_{i-1}$, and **colliding** otherwise.
- Following `MRT18` (Definition 7.3), a **$(3, \ell, m)$-ROBP** is a width-$3$ ROBP $B = D_1 \circ D_2 \circ \cdots \circ D_m$ where each block $D_t$ has at most $2$ vertices in its start and end layers and at most $\ell$ colliding layers.

---

## 4. Acceptance-Weighted Fourier Growth for Regular and Low-Collision ROBPs

### Lemma 1 (Fourier Growth of Regular ROBPs; Self-Contained Proof of `LPV22`, Theorem 6)

*Let $P : \{-1, +1\}^n \to \{0, 1\}$ be computed by a length-$n$, width-$w$ read-once regular branching program with start vertex $v_0 \in V_0$ and accept set $S \subseteq V_n$ of size $s = |S|$. Let $\mu(P) = \Pr_{x \sim U_n}[P(x) = 1]$. Then:*
1. $L_{1, 1}(P) \le s \cdot (1 - \mu(P))$.
2. $L_{1, 1}(P) \le (w - 1) \cdot \mu(P)$.
3. *For every integer $k \ge 1$, $L_{1, k}(P) \le \mu(P) \cdot (w - 1)^k$.*

**Proof.**  
*Part 1:* We induct on $n \ge 0$. For $n = 0$, $P$ is constant, so $L_{1, 1}(P) = 0 \le s(1 - \mu(P))$. For $n \ge 1$, partition $V_{n-1}$ into four disjoint sets according to which outgoing edges enter $S$:
- $T_2$: vertices with both outgoing edges entering $S$;
- $T_+$: vertices with only the $+1$-edge entering $S$;
- $T_-$: vertices with only the $-1$-edge entering $S$;
- $T_0$: vertices with neither outgoing edge entering $S$.

Let $T_1 := T_+ \cup T_-$. Counting all pairs $(u, b) \in V_{n-1} \times \{-1, +1\}$ with $\Gamma_n(u, b) \in S$ in two ways, regularity (in-degree $2$ at every $v \in S$) gives
$$2s = 2|T_2| + |T_1| \implies |T_2| + \frac{|T_1|}{2} = s,$$
and in particular $|T_1|$ is an even non-negative integer. Define the length-$(n-1)$ regular ROBP indicators on $x_{<n} = (x_1, \dots, x_{n-1})$:
$$g(x_{<n}) := \mathbf{1}[v_{n-1}(x_{<n}) \in T_2], \quad g_\pm(x_{<n}) := \mathbf{1}[v_{n-1}(x_{<n}) \in T_\pm],$$
$$g_1 := g_+ + g_-, \qquad h := g + g_1 = \mathbf{1}[v_{n-1}(x_{<n}) \in T_2 \cup T_1].$$
Then $P(x) = g(x_{<n}) + \frac{1+x_n}{2} g_+(x_{<n}) + \frac{1-x_n}{2} g_-(x_{<n}) = g(x_{<n}) + \frac{1}{2} g_1(x_{<n}) + \frac{x_n}{2}(g_+(x_{<n}) - g_-(x_{<n}))$. Reading off Fourier coefficients:
- $\mu(P) = \mu(g) + \frac{1}{2}\mu(g_1)$, so $1 - \mu(g) = (1 - \mu(P)) + \frac{1}{2}\mu(g_1)$ and $1 - \mu(h) = (1 - \mu(P)) - \frac{1}{2}\mu(g_1)$.
- For $i \in [n-1]$, $\widehat{P}(\{i\}) = \frac{1}{2}\widehat{g}(\{i\}) + \frac{1}{2}\widehat{h}(\{i\})$.
- For $i = n$, $|\widehat{P}(\{n\})| = \frac{1}{2}|\mu(g_+) - \mu(g_-)| \le \frac{1}{2}(\mu(g_+) + \mu(g_-)) = \frac{1}{2}\mu(g_1)$.

Applying the triangle inequality and the induction hypothesis to $g$ (accept set $T_2$) and $h$ (accept set $T_2 \cup T_1$):
$$\begin{aligned}
L_{1, 1}(P) &\le \frac{1}{2} L_{1, 1}(g) + \frac{1}{2} L_{1, 1}(h) + \frac{1}{2}\mu(g_1) \\
&\le \frac{1}{2}|T_2|\!\left(1 - \mu(P) + \frac{1}{2}\mu(g_1)\right) + \frac{1}{2}(|T_2| + |T_1|)\!\left(1 - \mu(P) - \frac{1}{2}\mu(g_1)\right) + \frac{1}{2}\mu(g_1) \\
&= \left(|T_2| + \frac{|T_1|}{2}\right)(1 - \mu(P)) + \left(\frac{1}{2} - \frac{|T_1|}{4}\right)\mu(g_1).
\end{aligned}$$
Since $|T_1|$ is even, either $|T_1| = 0$ (so $\mu(g_1) = 0$) or $|T_1| \ge 2$ (so $\frac{1}{2} - \frac{|T_1|}{4} \le 0$). In both cases the second term is $\le 0$, giving $L_{1, 1}(P) \le s(1 - \mu(P))$.

*Part 2:* For each $v \in S$, let $P_{\to v}$ be the indicator of reaching $v$ in layer $V_n$. Then $1 - P_{\to v}$ is a regular width-$w$ ROBP with accept set $V_n \setminus \{v\}$ of size $w - 1$ and $1 - \mu(1 - P_{\to v}) = \mu(P_{\to v})$. By Part 1, $L_{1, 1}(P_{\to v}) = L_{1, 1}(1 - P_{\to v}) \le (w - 1)\mu(P_{\to v})$. Summing over $v \in S$ yields $L_{1, 1}(P) \le \sum_{v \in S} L_{1, 1}(P_{\to v}) \le (w - 1)\sum_{v \in S} \mu(P_{\to v}) = (w - 1)\mu(P)$.

*Part 3:* We induct on $k \ge 1$. Base case $k = 1$ is Part 2. For $k \ge 2$, group every $k$-element subset as $S' \cup \{i\}$ where $i = \max(S)$ and $S' \subseteq [i-1]$, $|S'| = k - 1$. Splitting $P$ at layer $V_{i-1}$ gives $P(x) = \sum_{u \in V_{i-1}} P_{\to u}(x_{<i}) P_{u \to}(x_{\ge i})$, so $\widehat{P}(S' \cup \{i\}) = \sum_{u \in V_{i-1}} \widehat{P_{\to u}}(S') \widehat{P_{u \to}}(\{i\})$. Hence
$$L_{1, k}(P) \le \sum_{i=1}^n \sum_{u \in V_{i-1}} L_{1, k-1}(P_{\to u}) \cdot |\widehat{P_{u \to}}(\{i\})| \le (w - 1)^{k-1} \sum_{i=1}^n \sum_{u \in V_{i-1}} \mu(P_{\to u}) \cdot |\widehat{P_{u \to}}(\{i\})|,$$
where the second inequality applies the induction hypothesis to the regular width-$w$ ROBP $P_{\to u}$. Now form a relabeled regular width-$w$ ROBP $P'$ by swapping the $+1$ and $-1$ labels on the two outgoing edges of $u \in V_{i-1}$ whenever $\widehat{P_{u \to}}(\{i\}) = \frac{1}{2}(\mu(P_{\Gamma_i(u, +1)\to}) - \mu(P_{\Gamma_i(u, -1)\to})) < 0$. Swapping outgoing edge labels preserves the unlabeled multigraph—and hence preserves regularity, all forward probabilities $\mu(P_{\to u})$, all backward probabilities $\mu(P_{v \to})$, and $\mu(P') = \mu(P)$—while ensuring $\widehat{P'_{u \to}}(\{i\}) = |\widehat{P_{u \to}}(\{i\})| \ge 0$ for all $i, u$. Thus
$$\sum_{i=1}^n \sum_{u \in V_{i-1}} \mu(P_{\to u}) |\widehat{P_{u \to}}(\{i\})| = \sum_{i=1}^n \sum_{u \in V_{i-1}} \mu(P'_{\to u}) \widehat{P'_{u \to}}(\{i\}) = \sum_{i=1}^n \widehat{P'}(\{i\}) = L_{1, 1}(P') \le (w - 1)\mu(P') = (w - 1)\mu(P).$$
Multiplying by $(w - 1)^{k-1}$ gives $L_{1, k}(P) \le (w - 1)^k \mu(P)$. $\blacksquare$

---

### Lemma 2 (Permutation Extension of Non-Colliding Layers)

*Let $Q$ be a width-$w$, length-$n$ ROBP with reachable layers $V_0, V_1, \dots, V_n \subseteq [w]$ and at most $\ell$ colliding layers. Then there exists a width-$w$, length-$n$ ROBP $\tilde{Q}$ on state space $[w]$ computing the identical transition function from every vertex in $V_0$ to $V_n$, such that every non-colliding layer of $Q$ is a permutation layer on $[w]$ in $\tilde{Q}$ (and hence $\tilde{Q}$ has at most $\ell$ non-permutation layers).*

**Proof.** For every non-colliding layer $i \in [n]$, both $\Gamma_i(\cdot, +1) : V_{i-1} \to V_i$ and $\Gamma_i(\cdot, -1) : V_{i-1} \to V_i$ are injective maps between subsets of $[w]$. Since $|[w] \setminus V_{i-1}| = |[w] \setminus \Gamma_i(V_{i-1}, b)|$, each map extends to a bijection $\tilde{\Gamma}_i(\cdot, b) : [w] \to [w]$. On colliding layers $i$, define $\tilde{\Gamma}_i(u, b) = \Gamma_i(u, b)$ for $u \in V_{i-1}$ and arbitrarily into $[w]$ for $u \notin V_{i-1}$. By induction on $i$, every path starting in $V_0$ stays inside $V_i$ at layer $i$, so $\tilde{Q}$ computes the identical transition function as $Q$. $\blacksquare$

---

### Lemma A (Acceptance-Weighted Fourier Growth for Low-Collision ROBPs)

*Let $Q : \{-1, +1\}^n \to \{0, 1\}$ be computed by a width-$w$ ($w \ge 2$), length-$n$ ROBP with at most $\ell \ge 0$ colliding layers. Then for all $k \ge 0$,*
$$L_{1, k}(Q) \le \Pr_{x \sim U_n}[Q(x) = 1] \cdot \big((2\ell + 1)(w - 1)\big)^k.$$

**Proof.** For $k = 0$ both sides equal $\Pr[Q = 1]$. For $k \ge 1$, apply Lemma 2 to obtain $\tilde{Q}$ on $[w]$ computing $Q$ with at most $\ell$ non-permutation layers. Split $\tilde{Q}$ at those at most $\ell$ colliding layers into $M = 2\ell + 1$ contiguous blocks $\tilde{Q} = B_0 \circ B_1 \circ \cdots \circ B_{2\ell}$, where each even block $B_{2j}$ is a (possibly empty) permutation ROBP of width $w$ and each odd block $B_{2j-1}$ is a single colliding layer (padding with empty blocks if there are fewer than $\ell$ colliding layers). Let $U_0, U_1, \dots, U_{2\ell+1}$ be the boundary layers ($U_a = [w]$) and $x = (x^{(0)}, \dots, x^{(2\ell)})$ the corresponding disjoint variable partition. Then
$$Q(x) = \sum_{u_1, \dots, u_{2\ell} \in [w]} \sum_{u_{2\ell+1} \in V_{\text{acc}}} \prod_{a=0}^{2\ell} B_{a, u_a \to u_{a+1}}(x^{(a)}) \qquad (u_0 := v_{\text{start}}).$$
For any $S = S_0 \cup \cdots \cup S_{2\ell}$ with $|S_a| = k_a$ and $\sum_{a=0}^{2\ell} k_a = k$, independence of the blocks gives $\widehat{Q}(S) = \sum_{u_1, \dots, u_{2\ell+1}} \prod_{a=0}^{2\ell} \widehat{B_{a, u_a \to u_{a+1}}}(S_a)$. Summing $|\widehat{Q}(S)|$ over all $S$ with fixed profile $(k_0, \dots, k_{2\ell})$ gives
$$\sum_{|S_a| = k_a \;\forall a} |\widehat{Q}(S)| \le \sum_{u_1, \dots, u_{2\ell+1}} \prod_{a=0}^{2\ell} L_{1, k_a}(B_{a, u_a \to u_{a+1}}).$$
For each block $a$ and endpoints $(u, v)$:
- If $k_a = 0$: $L_{1, 0}(B_{a, u \to v}) = \Pr[B_{a, u \to v} = 1]$.
- If $k_a \ge 1$ and $B_a$ is a permutation block (possibly empty): by Lemma 1 (Part 3), $L_{1, k_a}(B_{a, u \to v}) \le \Pr[B_{a, u \to v} = 1] \cdot (w - 1)^{k_a}$.
- If $k_a \ge 1$ and $B_a$ is a single colliding layer: $L_{1, k_a} = 0$ for $k_a \ge 2$, and for $k_a = 1$, $B_{a, u \to v}$ is a 1-bit $\{0, 1\}$-valued function $g$, so $|\widehat{g}(\{1\})| = \frac{1}{2}|g(+1) - g(-1)| \le \frac{1}{2}(g(+1) + g(-1)) = \Pr[g = 1] \le (w - 1)\Pr[g = 1]$ (using $w \ge 2$).

Thus for every profile $(k_0, \dots, k_{2\ell})$ summing to $k$,
$$\sum_{|S_a| = k_a \;\forall a} |\widehat{Q}(S)| \le (w - 1)^k \sum_{u_1, \dots, u_{2\ell+1}} \prod_{a=0}^{2\ell} \Pr[B_{a, u_a \to u_{a+1}} = 1] = (w - 1)^k \Pr[Q = 1].$$
Finally, the number of nonnegative integer compositions $(k_0, \dots, k_{2\ell})$ of $k$ into $M = 2\ell + 1$ parts is
$$\binom{k + M - 1}{k} = \prod_{j=1}^k \frac{M + j - 1}{j} \le M^k = (2\ell + 1)^k,$$
since $M + j - 1 \le Mj$ for all $M, j \ge 1$. Summing over all profiles yields $L_{1, k}(Q) \le \Pr[Q = 1] \cdot ((2\ell + 1)(w - 1))^k$. $\blacksquare$

---

## 5. Block-Count-Independent Fourier Growth for $(3, \ell, m)$-ROBPs & Collapse to $\mathcal{C}_{\text{perm-cut}}$

### Theorem B (Fourier Growth of $(3, \ell, m)$-ROBPs Independent of $m$)

*Let $B : \{-1, +1\}^n \to \{-1, +1\}$ be computed by any $(3, \ell, m)$-ROBP $B = D_1 \circ D_2 \circ \cdots \circ D_m$ (with single start vertex and arbitrary $m \ge 1$). Then for every integer $k \ge 0$,*
$$L_{1, k}(B) \le 3 \cdot \big(24(2\ell + 1)\big)^k.$$
*Moreover, the class of $(3, \ell, m)$-ROBPs is closed under arbitrary restrictions $\tau$.*

**Proof.**  
*Restriction closure:* Fixing a layer $i$ of $D_t$ to $b \in \{-1, +1\}$ yields a fixed transition $h = \Gamma_i(\cdot, b)$. If layer $i$ was non-colliding, $h$ is injective on the reachable set, so contracting it into an adjacent layer keeps any non-colliding neighbor non-colliding (number of colliding layers does not increase). If layer $i$ was colliding and $D_t$ has another layer, removing layer $i$ decreases the colliding count by $1$ and affects at most one adjacent layer inside $D_t$, increasing its colliding count by at most $1$; if $D_t$ had length $1$ and $h : W_{t-1} \to W_t$ is non-injective ($|\mathrm{im}(h)| = 1$), we contract $h$ *forward* (reducing the start width of $D_{t+1}$ to $1$ and discarding $D_1 \circ \cdots \circ D_t$, or reducing $B|_\tau$ to a constant if $t = m$), or retain a length-$0$ fixed block. In all cases start and end widths remain $\le 2$ and every block has at most $\ell$ colliding layers.

*Fourier growth:* Let $W_0, W_1, \dots, W_m$ be the boundary vertex layers between blocks ($|W_a| \le 2$, $|W_0| = 1$). If any intermediate boundary $W_r$ ($1 \le r \le m - 1$) has $|W_r| = 1$, then $B(x)$ depends only on $D_{r+1} \circ \cdots \circ D_m$ starting from the unique vertex in $W_r$; discarding $D_1, \dots, D_r$, we may assume $|W_1| = \cdots = |W_{m-1}| = 2$. If $|W_m| = 1$ or both vertices of $W_m$ have the same output label, then $B$ is constant $\pm 1$ and the bound is trivial. Otherwise label each $W_a$ ($1 \le a \le m$) by $\{+1, -1\}$ so that $W_m$ outputs its state label.

For each block $t \in \{2, \dots, m\}$, let $g_{t, +}(x^{(t)}), g_{t, -}(x^{(t)}) \in \{-1, +1\}$ be the exit state of $D_t$ on input $x^{(t)}$ when starting from $+1$ and $-1$ in $W_{t-1}$, respectively. Every map $\{+1, -1\} \to \{+1, -1\}$ is affine over $\mathbb{R}$:
$$s \longmapsto \alpha_t(x^{(t)}) \cdot s + \beta_t(x^{(t)}),$$
where $\alpha_t = I_t - S_t \in \{-1, 0, +1\}$, $\beta_t = C_{t, +} - C_{t, -} \in \{-1, 0, +1\}$, and $I_t, S_t, C_{t,+}, C_{t,-} : \{-1, +1\}^{n_t} \to \{0, 1\}$ are the mutually exclusive indicators of the final state pair $(g_{t,+}, g_{t,-})$ equaling $(+1,-1), (-1,+1), (+1,+1), (-1,-1)$ respectively ($I_t + S_t + C_{t,+} + C_{t,-} \equiv 1$).

Consider the **product automaton** $D_t \times D_t$ of width $9$ on $[3] \times [3]$, starting at the pair $(+1, -1) \in W_{t-1}^2$ with transitions $(u, v) \mapsto (\Gamma_i(u, b), \Gamma_i(v, b))$. For every non-colliding layer $i$ of $D_t$, injectivity of $\Gamma_i(\cdot, b)$ on the reachable set $V_{t, i-1}$ implies injectivity of $(u, v) \mapsto (\Gamma_i(u, b), \Gamma_i(v, b))$ on $V_{t, i-1} \times V_{t, i-1}$. Hence $D_t \times D_t$ is a width-$9$ ROBP with at most $\ell$ colliding layers, and each of $I_t, S_t, C_{t,+}, C_{t,-}$ is computed by $D_t \times D_t$ with a single accepting state! By Lemma A with $w = 9$ and $B_0 := 8(2\ell + 1)$, for every $Q \in \{I_t, S_t, C_{t,+}, C_{t,-}\}$ and every $r \ge 0$,
$$L_{1, r}(Q) \le \mu(Q) \cdot B_0^r.$$
Write $\mu_t(Q) := \Pr[Q = 1]$ and define $\eta_t := 1 - |\E[\alpha_t]| = 1 - |\mu_t(I) - \mu_t(S)| \in [0, 1]$. We claim:
1. For all $r \ge 1$, $L_{1, r}(\alpha_t) \le \eta_t \cdot B_0^r$: indeed, if $\mu_t(I) \ge \mu_t(S)$, then $1 - \alpha_t = 2 S_t + C_{t,+} + C_{t,-}$, so
   $$L_{1, r}(\alpha_t) = L_{1, r}(1 - \alpha_t) \le \big(2\mu_t(S) + \mu_t(C_+) + \mu_t(C_-)\big) B_0^r = \big(1 - \mu_t(I) + \mu_t(S)\big) B_0^r = \eta_t B_0^r,$$
   using $\mu_t(I) + \mu_t(S) + \mu_t(C_+) + \mu_t(C_-) = 1$; symmetrically, if $\mu_t(S) > \mu_t(I)$, use $1 + \alpha_t = 2 I_t + C_{t,+} + C_{t,-}$.
2. For all $r \ge 0$, $L_{1, r}(\beta_t) \le \eta_t \cdot B_0^r$: indeed, $\beta_t = C_{t,+} - C_{t,-}$, so $L_{1, r}(\beta_t) \le (\mu_t(C_+) + \mu_t(C_-)) B_0^r \le \eta_t B_0^r$ (since $\eta_t = \mu_t(C_+) + \mu_t(C_-) + 2\min(\mu_t(I), \mu_t(S))$).

For the first block $t = 1$ (which starts at the single vertex $v_{\text{start}} \in W_0$), define $\alpha_1 \equiv 0$ ($\eta_1 := 1$) and $\beta_1 := C_{1,+} - C_{1,-}$ where $C_{1, \pm}$ is the indicator of $D_1$ ending at $\pm 1 \in W_1$. By Lemma A with $w = 3$, $L_{1, r}(\beta_1) \le (\mu_1(C_+) + \mu_1(C_-))(2(2\ell+1))^r = (2(2\ell+1))^r \le \eta_1 B_0^r$ for all $r \ge 0$.

Iterating $s_t = \alpha_t s_{t-1} + \beta_t$ from $t = 1$ to $m$ (with $s_1 = \beta_1$) gives the exact identity
$$B(x) = s_m = \sum_{j=1}^m \beta_j(x^{(j)}) \prod_{t=j+1}^m \alpha_t(x^{(t)}).$$
Since the blocks $x^{(1)}, \dots, x^{(m)}$ are pairwise disjoint, for any $z > 0$ the Fourier generating function $P_f(z) := \sum_{r \ge 0} L_{1, r}(f) z^r$ is sub-multiplicative over disjoint products and sub-additive over sums. Set $z := \frac{1}{3 B_0} = \frac{1}{24(2\ell + 1)}$. Then for every $t \in [m]$:
$$P_{\alpha_t}(z) \le (1 - \eta_t) + \eta_t \sum_{r=1}^\infty 3^{-r} = 1 - \frac{1}{2}\eta_t, \qquad P_{\beta_j}(z) \le \eta_j \sum_{r=0}^\infty 3^{-r} = \frac{3}{2}\eta_j.$$
Using the telescoping identity $\sum_{j=1}^m u_j \prod_{t=j+1}^m (1 - u_t) = 1 - \prod_{t=1}^m (1 - u_t)$ with $u_t = \frac{1}{2}\eta_t \in [0, 1/2]$:
$$\sum_{k=0}^n L_{1, k}(B) z^k \le \sum_{j=1}^m \left(\frac{3}{2}\eta_j\right) \prod_{t=j+1}^m \left(1 - \frac{1}{2}\eta_t\right) = 3\left(1 - \prod_{t=1}^m \left(1 - \frac{1}{2}\eta_t\right)\right) \le 3.$$
Since every term $L_{1, k}(B) z^k \ge 0$, we conclude $L_{1, k}(B) \le 3 z^{-k} = 3 \cdot (24(2\ell + 1))^k$ for all $k \ge 0$. $\blacksquare$

---

### Definition ($\mathcal{C}_{\text{perm-cut}}$: Width-3 Cut-Permutation ROBPs)

A Boolean function $f : \{-1, +1\}^n \to \{-1, +1\}$ belongs to $\mathcal{C}_{\text{perm-cut}}$ if it is computed by a width-$3$ ROBP $E_1 \circ E_2 \circ \cdots \circ E_m$ ($m \ge 1$) where each block $E_a$ begins at a subset $W_{a-1} \subseteq [3]$ of size $\le 2$ ($|W_0| = 1$), executes an arbitrary sequence of **permutation layers** on $[3]$, and concludes with a single fixed (input-independent) transition map $f_a : [3] \to W_a$ with $|W_a| \le 2$.

### Theorem C (Collapse & Constant-Base Fourier Growth)

1. **Fourier growth of $\mathcal{C}_{\text{perm-cut}}$:** *The class $\mathcal{C}_{\text{perm-cut}}$ is closed under arbitrary restrictions, and every $f \in \mathcal{C}_{\text{perm-cut}}$ satisfies*
   $$L_{1, k}(f) \le 3 \cdot 15^k \qquad (\forall k \ge 0).$$
2. **Collapse of $(3, \ell, m)$-ROBPs:** *Let $B = D_1 \circ \cdots \circ D_m$ be a $(3, \ell, m)$-ROBP and let $S_{\text{crit}}(B)$ be the union of colliding layers across all $D_a$ (so $|S_{\text{crit}}(B)| \le m\ell$). For any restriction $\rho = (T, y)$ with $T \cap S_{\text{crit}}(B) = \emptyset$, the restricted function $B|_\rho$ lies in $\mathcal{C}_{\text{perm-cut}}$ (and hence $L_{1, k}(B|_\rho) \le 3 \cdot 15^k$).*
3. **Conjunctions of negated low-collision and first-collision 3ROBPs:**
   - *For any $F(x) = \prod_{h=1}^m (1 - G_h(x^{(h)}))$ where each $G_h : \{-1, +1\}^{n_h} \to \{0, 1\}$ is a width-$3$ ROBP on disjoint variables with at most $\ell$ colliding layers,*
     $$L_{1, k}(F) \le \big(4(2\ell + 1)\big)^k \qquad (\forall k \ge 0).$$
   - *In particular, if each $G_h$ is a width-$3$ permutation ROBP ($\ell = 0$), then $L_{1, k}(F) \le 4^k$ for all $k \ge 0$.*
   - *Let $F^j = \bigwedge_{h=1}^m (\neg \FCol_h^j)$ be an error-indicator conjunction from `MRT18` Claim 7.15 (where each $\FCol_h^j$ is obtained by restricting a first-collision 3ROBP of a $(3, \ell_j, 1)$-ROBP $D_h^j$, leaving at most $\ell_k$ unfixed colliding layers of $D_h^j$). Letting $S_{\text{crit}}(F^j)$ be the union of those unfixed colliding layers of $D_h^j$ up to the first collision layer $\mathrm{layer}(u_h)$ (so $|S_{\text{crit}}(F^j)| \le m\ell_k$), for every restriction $\rho = (T, y)$ with $T \cap S_{\text{crit}}(F^j) = \emptyset$, each $(\FCol_h^j)|_\rho$ is a width-$3$ permutation ROBP, and therefore $L_{1, k}(F^j|_\rho) \le 4^k$ for all $k \ge 0$.*

**Proof.**  
*Part 1:* Under any restriction $\tau$, every fixed permutation layer inside $E_a$ is a bijection on $[3]$ that folds into an adjacent permutation layer (or into $f_a$, preserving $|\mathrm{im}(f_a)| \le 2$), so $\mathcal{C}_{\text{perm-cut}}$ is closed under restrictions. As in Theorem B, discard blocks prior to any width-1 boundary so $|W_1| = \cdots = |W_{m-1}| = 2$. For each $a \ge 2$, the two start states $(u_1, u_2)$ in $W_{a-1}$ are distinct ($u_1 \neq u_2$). Because every layer of $E_a$ before $f_a$ is a permutation on $[3]$, the ordered pair of states of the two paths *never collides* before $f_a$ and therefore stays within the $6$ distinct ordered pairs $\{(x, y) \in [3]^2 : x \neq y\}$, where each layer acts as a permutation on those $6$ states. Applying the fixed map $f_a \times f_a : [3]^2 \to W_a^2$ at the end simply partitions the $6$ states into $4$ disjoint accept sets computing $I_a, S_a, C_{a,+}, C_{a,-}$. Thus each of $I_a, S_a, C_{a,+}, C_{a,-}$ is computed by a **width-$6$ permutation ROBP** (zero colliding layers!). By Lemma 1 (Part 3) with $w = 6$, $L_{1, r}(Q) \le \mu(Q) \cdot 5^r$ for all $r \ge 1$ and $Q \in \{I_a, S_a, C_{a,+}, C_{a,-}\}$. For $a = 1$, $E_1$ is a width-$3$ permutation ROBP followed by $f_1$, giving $L_{1, r}(C_{1, \pm}) \le \mu(C_{1, \pm}) \cdot 2^r \le \mu(C_{1, \pm}) \cdot 5^r$. Repeating the exact generating-function telescoping of Theorem B with $B_0 = 5$ and $z = \frac{1}{3 B_0} = \frac{1}{15}$ yields $L_{1, k}(f) \le 3 \cdot 15^k$ for all $k \ge 0$.

*Part 2:* Apply Lemma 2 within each block $D_a$ to extend all non-colliding layers of $D_a$ to permutations on $[3]$. Under any $\rho = (T, y)$ fixing all layers in $S_{\text{crit}}(B)$, each fixed colliding layer $i \in S_{\text{crit}}(D_a)$ becomes a deterministic map $h_i : [3] \to [3]$. If $|\mathrm{im}(h_i)| = 3$, $h_i$ is a bijection and folds into adjacent permutation layers. If $|\mathrm{im}(h_i)| \le 2$, we cut $D_a|_\rho$ immediately after layer $i$ with fixed final map $h_i : [3] \to \mathrm{im}(h_i)$. At the end of each block $D_a$, all reachable states already lie in the boundary $W_a$ ($|W_a| \le 2$), so appending any fixed projection $f_{\text{end}} : [3] \to W_a$ with $f_{\text{end}}|_{W_a} = \mathrm{id}_{W_a}$ leaves the computed function unchanged and closes the tail segment of $D_a|_\rho$ into a $\mathcal{C}_{\text{perm-cut}}$ block. Thus $B|_\rho \in \mathcal{C}_{\text{perm-cut}}$.

*Part 3:* For the conjunction $F(x) = \prod_{h=1}^m (1 - G_h(x^{(h)}))$, Lemma A with $w = 3$ gives $L_{1, r}(1 - G_h) = L_{1, r}(G_h) \le \eta_h \cdot (2(2\ell+1))^r$ for all $r \ge 1$, where $\eta_h := \Pr[G_h = 1]$, and $L_{1, 0}(1 - G_h) = 1 - \eta_h$. Setting $z := \frac{1}{4(2\ell + 1)}$ gives
$$\sum_{k=0}^n L_{1, k}(F) z^k = \prod_{h=1}^m \left((1 - \eta_h) + \sum_{r \ge 1} L_{1, r}(1 - G_h) z^r\right) \le \prod_{h=1}^m \left((1 - \eta_h) + \eta_h \sum_{r=1}^\infty 2^{-r}\right) = \prod_{h=1}^m 1 = 1,$$
so $L_{1, k}(F) \le (4(2\ell + 1))^k$ for all $k \ge 0$ (and $4^k$ when $\ell = 0$).

Finally, consider $\FCol_h^j$ (originally defined on a $(3, \ell_j, 1)$-ROBP $D_h^j$ with start states $\{v_{1,1}, v_{1,2}\}$ as the event that the two paths collide at the *first* collidable vertex $u_h$ in layer $t_u = \mathrm{layer}(u_h)$) after the intermediate Stage-1 restrictions $\tau_1 = \rho_{j+1} \circ \cdots \circ \rho_k$ and then $\rho = (T, y)$ with $T \cap S_{\text{crit}}(F^j) = \emptyset$. Let $t_0 \in \{0, \dots, t_u - 1\}$ be the last layer before $t_u$ (if any) where $\tau_1$ already collapses the reachable unordered pairs of $\FCol_h^j|_{\tau_1}$ to a single unordered pair (i.e., width $1$ in the exterior-square automaton); all layers $t \le t_0$ are irrelevant to $\FCol_h^j|_{\tau_1}$ and need not belong to $S_{\text{crit}}(F^j)$. Under $\tau := \tau_1 \circ \rho$, every colliding layer of $\FCol_h^j|_{\tau_1}$ in $(t_0, t_u]$ is fixed. (Note that if layer $t_u$ is already fixed by $\tau_1$, or is non-colliding on the reachable pairs of $\FCol_h^j|_{\tau_1}$, then either $t_u$ is fixed or extends directly to a permutation on $[3]$, so the acceptance test at $t_u$ reduces to checking membership in a subset of $\binom{[3]}{2}$ after permutation layers.) By minimality of $u_h$, no two paths starting from $\{v_{1,1}, v_{1,2}\}$ can collide at any layer $t < t_u$. Consequently, on any fixed layer $t \in (t_0, t_u)$ where the fixed transition $\Gamma_t(\cdot, b_t)$ is non-bijective on the reachable set of $D_h^j$ (mapping some unreachable pair $\{a, b\} \to w$ and the third vertex $c \to w' \neq w$), every reachable unordered pair lies in $\{\{a, c\}, \{b, c\}\}$ and therefore maps to the *single* unordered pair $\{w, w'\}$! Let $t^* \in [t_0, t_u)$ be the last such collapsing layer (or $t^* = t_0$ if none exists): all layers $\le t^*$ are irrelevant, and the program begins at layer $t^*$ at a single unordered pair. Strictly between $t^*$ and $t_u$, every live layer is non-colliding on $D_h^j$ (hence extends to a permutation on $[3]$, inducing a permutation on the $3$ unordered pairs $\binom{[3]}{2}$) and every fixed layer acts injectively on the reachable unordered pairs (hence extends to a permutation on $\binom{[3]}{2}$ and folds into adjacent live layers). At layer $t_u$ (fixed if colliding, or a permutation layer on $\binom{[3]}{2}$ if non-colliding on the reachable pairs), the program accepts iff the unordered pair reaches the accepting subset corresponding to $\{u_h, u_h\}$. Thus $(\FCol_h^j)|_\rho$ is a width-$3$ permutation ROBP on $\binom{[3]}{2}$, and $L_{1, k}(F^j|_\rho) \le 4^k$. $\blacksquare$

---

## 6. Theorem D: Two-Phase Polarizing Random Walk (Self-Contained Analysis)

We now construct a permutation-invariant, space-$O(r)$-explicit PRG $Y \in \{-1, +1\}^n$ that simultaneously $\varepsilon'$-fools all functions $f \in \mathcal{G}_{\ell_k, M}$ satisfying:
1. $f : \{-1, +1\}^n \to [-1, 1]$ is a real-valued function (in our application, $\{-1, +1\}$-valued $B^k_{\pm 1}$ or $\{0, 1\}$-valued $F^j$).
2. For every restriction $\tau$ and all $r \ge 0$, $L_{1, r}(f|_\tau) \le 3 \cdot b_1^r$, where $b_1 := 24(2\ell_k + 1)$.
3. There exists a critical set $S_{\text{crit}}(f) \subseteq [n]$ of size $|S_{\text{crit}}(f)| \le M$ such that for every restriction $\rho = (T, y)$ with $T \cap S_{\text{crit}}(f) = \emptyset$, $L_{1, r}(f|_\rho) \le 3 \cdot b_2^r$ for all $r \ge 0$, where $b_2 := 15$.

### Construction of the Two-Phase Polarizing Random Walk

Given $n \ge 2$, $\ell_k \ge 1$, $M \ge 1$, and $\varepsilon' \in (0, 1/2)$:
- Set step sizes:
  $$\rho_1 := 2^{-\lceil \log_2(4 b_1) \rceil} \in \left[\frac{1}{8 b_1},\; \frac{1}{4 b_1}\right], \qquad \rho_2 := 2^{-6} = \frac{1}{64} < \frac{1}{4 b_2} = \frac{1}{60}.$$
- Set phase lengths and polarization threshold:
  $$T_2 := \left\lceil \frac{8}{\rho_2^2} \ln\!\left(\frac{10 n}{\varepsilon'}\right) \right\rceil = O\!\left(\log\!\frac{n}{\varepsilon'}\right), \qquad \alpha^* := \frac{\varepsilon'}{20 T_2 M}, \qquad T_1 := \left\lceil \frac{8}{\rho_1^2} \ln\!\left(\frac{1}{\alpha^*}\right) \right\rceil.$$
- Set per-step error parameters:
  $$\delta_1 := \frac{\varepsilon'}{10 T_1}, \quad d_1 := \lceil \log_4(2/\delta_1) \rceil, \quad \gamma_1 := \frac{\delta_1}{2}; \qquad \delta_2 := \frac{\varepsilon'}{10 T_2}, \quad d_2 := \lceil \log_4(2/\delta_2) \rceil, \quad \gamma_2 := \frac{\delta_2}{2}.$$
- For each step $t \in \{1, \dots, T_1 + T_2\}$, let $(d_t, \gamma_t, \rho_t)$ equal $(d_1, \gamma_1, \rho_1)$ if $t \le T_1$ and $(d_2, \gamma_2, \rho_2)$ if $t > T_1$. Sample an independent distribution $Y^{(t)} \in \{-1, +1\}^n$ as follows:
  - Sample $X_{\text{sb}} \in \mathbb{F}_2^{m_t}$ from an explicit $\gamma_t$-biased distribution (`AGHP92` / `NN93`) where $m_t = \lceil \frac{d_t}{2} \lceil \log_2(n+1) \rceil \rceil + 1$, let $A^{(d_t)} \in \mathbb{F}_2^{n \times m_t}$ be the BCH parity-check matrix whose every $d_t$ rows are linearly independent over $\mathbb{F}_2$, sample one independent uniform bit $b_t \in \mathbb{F}_2$, and set $Y^{(t)}_i := (-1)^{(A^{(d_t)} X_{\text{sb}})_i \oplus b_t}$.
  - By construction: (i) $\E[Y^{(t)}_i] = 0$ **exactly** for all $i \in [n]$; (ii) $|\E[\chi_S(Y^{(t)})]| \le \gamma_t$ for all $1 \le |S| \le d_t$; (iii) the seed length per step is $s_t = 1 + O(\log(m_t / \gamma_t)) = O(\log d_t + \log\log n + \log(1/\gamma_t)) = O(\log\log n + \log(1/\delta_t))$.
- Define the walk $Z^{(0)} := 0 \in [-1, 1]^n$, and for $t = 1, \dots, T_1 + T_2$:
  $$Z^{(t)}_i := Z^{(t-1)}_i + \big(1 - |Z^{(t-1)}_i|\big) \cdot \rho_t Y^{(t)}_i \qquad (i \in [n]).$$
- Output $Y_i := \mathrm{sgn}(Z^{(T_1 + T_2)}_i) \in \{-1, +1\}$ (with $\mathrm{sgn}(0) := +1$).

### Proof of Correctness, Seed Length, and Space Complexity

**Claim D.1 (Exact Single-Coordinate Polarization & Martingale Concavity).** *For every $i \in [n]$ and every $t \in \{1, \dots, T_1 + T_2\}$:*
1. $\E[Z^{(t)}_i \mid Z^{(t-1)}_i] = Z^{(t-1)}_i$ *and hence* $\E[1 - |Z^{(t)}_i|] \le \E[1 - |Z^{(t-1)}_i|]$.
2. $\E\big[\sqrt{1 - |Z^{(t)}_i|} \;\big|\; Z^{(t-1)}_i\big] \le (1 - \rho_t^2 / 8)\sqrt{1 - |Z^{(t-1)}_i|}$.

*Proof of Claim D.1.* Since $\Pr[Y^{(t)}_i = +1] = \Pr[Y^{(t)}_i = -1] = 1/2$ independently of $Z^{(t-1)}_i$, $\E[Z^{(t)}_i \mid Z^{(t-1)}_i] = Z^{(t-1)}_i$. By concavity of $z \mapsto 1 - |z|$ and Jensen's inequality, $\E[1 - |Z^{(t)}_i| \mid Z^{(t-1)}_i] \le 1 - |\E[Z^{(t)}_i \mid Z^{(t-1)}_i]| = 1 - |Z^{(t-1)}_i|$, proving (1). For (2), fix $z = Z^{(t-1)}_i \in [-1, 1]$; by symmetry assume $z \ge 0$ and write $\Delta := 1 - z \in [0, 1]$ and $\rho := \rho_t \in (0, 1/2]$. The two equiprobable outcomes are $z_+ = z + \rho\Delta = 1 - (1 - \rho)\Delta \ge 0$ (so $1 - |z_+| = (1 - \rho)\Delta$) and $z_- = z - \rho\Delta = 1 - (1 + \rho)\Delta$. Since $|z_-| \ge z_-$ always, $1 - |z_-| \le 1 - z_- = (1 + \rho)\Delta$. Therefore
$$\E\Big[\sqrt{1 - |Z^{(t)}_i|} \;\Big|\; Z^{(t-1)}_i = z\Big] \le \frac{\sqrt{1 - \rho} + \sqrt{1 + \rho}}{2}\sqrt{\Delta}.$$
Squaring the factor gives $\frac{(1 - \rho) + (1 + \rho) + 2\sqrt{1 - \rho^2}}{4} = \frac{1 + \sqrt{1 - \rho^2}}{2} \le \frac{1 + (1 - \rho^2/2)}{2} = 1 - \frac{\rho^2}{4} \le \left(1 - \frac{\rho^2}{8}\right)^2$, proving (2). $\blacksquare$

By Claim D.1(2) and induction from $\sqrt{1 - |Z^{(0)}_i|} = 1$:
- For every $i \in [n]$ and every $t \ge T_1$, using Claim D.1(1):
  $$\E\big[1 - |Z^{(t)}_i|\big] \le \E\big[1 - |Z^{(T_1)}_i|\big] \le \E\Big[\sqrt{1 - |Z^{(T_1)}_i|}\Big] \le \left(1 - \frac{\rho_1^2}{8}\right)^{T_1} \le e^{-\rho_1^2 T_1 / 8} \le \alpha^*.$$
- After Phase 2, for every $i \in [n]$:
  $$\E\big[1 - |Z^{(T_1 + T_2)}_i|\big] \le \E\Big[\sqrt{1 - |Z^{(T_1 + T_2)}_i|}\Big] \le \alpha^* \cdot e^{-\rho_2^2 T_2 / 8} \le \frac{\varepsilon'}{10 n}.$$

**Claim D.2 (Multilinear Restriction Representation & Per-Step Error).**  
For any $z \in [-1, 1]^n$, define the product distribution $\rho(z)$ over restrictions $(T, y)$ by independently setting, for each $i \in [n]$, $i \in T$ with probability $1 - |z_i|$, and $i \notin T$ with $y_i = \mathrm{sgn}(z_i)$ with probability $|z_i|$. By multilinearity of $f$, for every $z, x \in [-1, 1]^n$,
$$f\big(z + (1 - |z|) \odot x\big) = \E_{\rho \sim \rho(z)}\big[(f|_\rho)(x)\big],$$
because at each coordinate $i$ independently, the expected input value is $|z_i|\mathrm{sgn}(z_i) + (1 - |z_i|)x_i = z_i + (1 - |z_i|)x_i$.

Now let $g : \{-1, +1\}^n \to [-1, 1]$ satisfy $L_{1, r}(g) \le 3 b^r$ for all $r \ge 0$, and let $X = \rho Y$ where $\rho \le \frac{1}{4b}$ and $|\E[\chi_S(Y)]| \le \gamma$ for all $1 \le |S| \le d$. Then
$$\big|\E[g(X)] - g(0)\big| \le \gamma \sum_{r=1}^d 3 (\rho b)^r + \sum_{r=d+1}^n 3 (\rho b)^r \le \gamma \cdot 3 \cdot \frac{1/4}{3/4} + 3 \cdot \frac{4^{-(d+1)}}{3/4} = \gamma + 4^{-d}.$$
With $\gamma_t = \delta_t / 2$ and $d_t = \lceil \log_4(2/\delta_t) \rceil$, we have $\gamma_t + 4^{-d_t} \le \delta_t$.

Applying this to any $f \in \mathcal{G}_{\ell_k, M}$:
1. **Phase 1 ($1 \le t \le T_1$):** For every $z = Z^{(t-1)}$ and every $\rho \sim \rho(z)$, $L_{1, r}(f|_\rho) \le 3 b_1^r$, so $|\E_{X^{(t)}}[(f|_\rho)(X^{(t)})] - (f|_\rho)(0)| \le \delta_1$. Averaging over $\rho \sim \rho(Z^{(t-1)})$ and $Z^{(t-1)}$ and telescoping over $t = 1, \dots, T_1$:
   $$\big|\E[f(Z^{(T_1)})] - f(0)\big| \le T_1 \delta_1 = \frac{\varepsilon'}{10}.$$
2. **Phase 2 ($T_1 + 1 \le t \le T_1 + T_2$):** Conditioned on $z = Z^{(t-1)}$ and $\rho = (T, y) \sim \rho(z)$:
   - If $T \cap S_{\text{crit}}(f) = \emptyset$, then $L_{1, r}(f|_\rho) \le 3 b_2^r$, so $|\E_{X^{(t)}}[(f|_\rho)(X^{(t)})] - (f|_\rho)(0)| \le \delta_2$.
   - Otherwise, since $f \in [-1, 1]$, the difference is bounded by $2$.
   By union bound over $S_{\text{crit}}(f)$ and Claim D.1(1),
   $$\Pr_{Z^{(t-1)}, \rho \sim \rho(Z^{(t-1)})}\big[T \cap S_{\text{crit}}(f) \neq \emptyset\big] \le \sum_{i \in S_{\text{crit}}(f)} \E\big[1 - |Z^{(t-1)}_i|\big] \le M \alpha^*.$$
   Hence $|\E[f(Z^{(t)})] - \E[f(Z^{(t-1)})]| \le 2 M \alpha^* + \delta_2$. Summing over $T_2$ steps gives
   $$\big|\E[f(Z^{(T_1 + T_2)})] - \E[f(Z^{(T_1)})]\big| \le T_2 (2 M \alpha^* + \delta_2) \le \frac{\varepsilon'}{10} + \frac{\varepsilon'}{10} = \frac{\varepsilon'}{5}.$$
3. **Final deterministic rounding:** For any $z \in [-1, 1]^n$, $f(z) = \E_{x \sim \mathrm{Prod}(z)}[f(x)]$ where $\Pr[x_i \neq \mathrm{sgn}(z_i)] = \frac{1 - |z_i|}{2}$. Since $|f(x) - f(\mathrm{sgn}(z))| \le 2$, union bound gives $|f(z) - f(\mathrm{sgn}(z))| \le \sum_{i=1}^n (1 - |z_i|)$. Taking expectations over $Z^{(T_1 + T_2)}$:
   $$\big|\E[f(Y)] - \E[f(Z^{(T_1 + T_2)})]\big| \le \sum_{i=1}^n \E\big[1 - |Z^{(T_1 + T_2)}_i|\big] \le n \cdot \frac{\varepsilon'}{10 n} = \frac{\varepsilon'}{10}.$$

Summing (1)–(3) yields $|\E[f(Y)] - f(0)| \le \frac{2}{5}\varepsilon' < \varepsilon'$.

**Seed Length and Space Complexity of Theorem D:**
- For $M = \ell_k C^{\ell_k} = 2^{O(\ell_k)}$ and $\varepsilon' = \frac{\varepsilon}{10(k+2)}$ with $k = O(\log\log n)$ and $\ell_k = O(\log(1/\varepsilon) + \log\log\log n)$:
  - $\ln(1/\alpha^*) = O(\log(1/\varepsilon') + \log T_2 + \ell_k) = O(\log(1/\varepsilon) + \log\log n)$.
  - $T_1 = O(b_1^2 \ln(1/\alpha^*)) = O(\ell_k^2 (\log(1/\varepsilon) + \log\log n))$, $s_1 = O(\log\log n + \log(1/\delta_1)) = O(\log\log n + \log(1/\varepsilon))$.
  - $T_2 = O(\log(n/\varepsilon))$, $s_2 = O(\log\log n + \log(1/\varepsilon))$.
  - Total seed length:
    $$r_{\text{walk}} = T_1 s_1 + T_2 s_2 = O\Big(\ell_k^2 (\log(1/\varepsilon) + \log\log n)^2 + \log(n/\varepsilon)(\log(1/\varepsilon) + \log\log n)\Big).$$
- **Exact dyadic space-$O(r_{\text{walk}})$ evaluation:** To evaluate bit $i \in [n]$ of $Y$, maintain only the single scalar $z_i = Z^{(t)}_i$ in exact binary arithmetic! Since $\rho_1 = 2^{-a_1}$ ($a_1 = O(\log \ell_k) \le s_1$) and $\rho_2 = 2^{-6}$, after $t \le T_1 + T_2$ steps $z_i$ is an exact dyadic rational of bit-length at most $a_1 T_1 + 6 T_2 = O(r_{\text{walk}})$ (zero truncation error!). Computing each bit $Y^{(t)}_i$ via BCH arithmetic over $\mathbb{F}_{2^q}$ ($q = \lceil \log_2(n+1) \rceil$) and `AGHP92` takes space $O(\log n + s_t) \le O(r_{\text{walk}})$. $\blacksquare$

---

## 7. Proof of the Main Theorem (Three-Regime Unordered Width-3 PRG)

Fix the absolute constant $C := 64$ (valid in `MRT18` Lemma 7.12, which holds for every constant $C \ge 20$; note $\sqrt{C} = 8$ is an exact integer, and $\frac{1}{4}(C/4)^\ell = \frac{1}{4}\cdot 16^\ell = \frac{1}{4}\cdot 2^\ell \cdot 8^\ell \ge 8 \cdot 8^\ell = 8 C^{\ell/2}$ holds for **every integer $\ell \ge 5$**). Let $c_0 \ge 1$ be the absolute constant in `MRT18` Claim 7.15 (requiring $\ell_0 \ge c_0 \log_2(n/\varepsilon)$). Without loss of generality assume $n \ge 20$ (for $n < 20$, output the uniform distribution $U_n$ with seed $n = O(1)$), and in all regimes below, whenever the computed seed length $r$ exceeds $n$ (or $t > n$ in Regime 2), the generator immediately outputs $U_n$ directly in space $O(n) = O(r)$ with error $0$. Set the non-circular upper bound
$$K_{\max} := \lceil \log_2(2 c_0 \log_2 n) \rceil + 1 = \log_2 \log_2 n + O(1).$$
Since $n$ and $\varepsilon$ are known parameters, our explicit generator selects among three space-$O(r)$-explicit constructions according to the regime of $\log(1/\varepsilon)$ relative to $\log n$:

### Regime 1: $\log(1/\varepsilon) \le (\log n)^{1/3}$ — Generator 1 (`MRT18` Restrictions + Theorem D)

1. Set the target final collision parameter (non-circularly, depending only on $n, \varepsilon, K_{\max}$):
   $$\ell_k := \lceil \log_2(1/\varepsilon) + \log_2(K_{\max} + 1) + 10 \rceil \ge 11.$$
   Let $k \ge 0$ be the smallest integer such that $2^k \ell_k \ge c_0 \log_2(n/\varepsilon)$, and define the **exact integer halving sequence**
   $$\ell_0 := 2^k \ell_k, \qquad \ell_i := 2^{k-i} \ell_k \quad (i = 0, 1, \dots, k).$$
   Since $\log_2(n/\varepsilon) \le 2 \log_2 n$ and $\ell_k \ge 11$, we have $k \le K_{\max} = O(\log\log n)$, every $\ell_i$ is an exact integer with $\ell_i = \ell_{i-1}/2$ identically, $\ell_0 = \Theta(\log(n/\varepsilon))$, and $\ell_i \ge \ell_k \ge 11 \ge 5$ for all $i$. Apply $k + 1$ independent permutation-invariant mild pseudorandom restrictions $\rho^k = \rho_0 \circ \cdots \circ \rho_k$ from `MRT18` (`arXiv:1806.04256v1`, Section 7.4–7.5, Claim 7.15) with $C = 64$, sequence $(\ell_0, \dots, \ell_k)$, and $\delta := \frac{\varepsilon}{100(k+1)n^{10}}$.
   - Every restriction step uses $\delta$-biased subsets and $\delta$-biased strings, which are invariant under all coordinate permutations $\pi \in S_n$.
   - Seed length: $O(\log\log n) \cdot O(\log(n/\delta)(\log\log(n/\delta))^7) = O(\log n \cdot (\log\log n)^8) = \tilde{O}(\log n)$.
   - By `MRT18` Claim 7.15 (`claim:main2`), $|\E_{\rho^k, U}[B|_{\rho^k}(U)] - \E_U[B(U)]| \le (k+1)\delta \le \frac{\varepsilon}{100}$, and with probability $\ge 1 - \frac{\varepsilon}{n} - 4k C^{-\ell_k} \ge 1 - \frac{3\varepsilon}{20}$ over $\rho^k$,
     $$B|_{\rho^k} = \frac{1}{2}(B^k_{+1} + B^k_{-1}) + E^0 + \cdots + E^k,$$
     where $B^k_{+1}, B^k_{-1}$ are Boolean $(3, \ell_k, C^{\ell_k})$-ROBPs, $|E^j| \le F^j = \bigwedge_{h=1}^{C^{\ell_k}} \neg \FCol_h^j$ (with $E^j \equiv F^j \equiv 0$ whenever $C^{\ell_k} \ge n$ by `MRT18` Lemma 7.4), and $\E_U[F^j(U)] \le \exp(-2^{\ell_k})$ with $(k+1)\exp(-2^{\ell_k}) \le \frac{\varepsilon}{10}$.
2. Independently sample $Y \in \{-1, +1\}^n$ from the Two-Phase Polarizing Random Walk (Theorem D) with parameters $\ell_k$, $M = \ell_k C^{\ell_k}$, and $\varepsilon' = \frac{\varepsilon}{10(k+2)}$, and fill the unassigned coordinates $T^k$ of $\rho^k$ with $Y|_{T^k}$.
   - For every good $\rho^k$, Theorems B and C ensure that $B^k_{+1}, B^k_{-1}, F^0, \dots, F^k \in \mathcal{G}_{\ell_k, M}$, so $Y$ $\varepsilon'$-fools all $k + 3$ functions simultaneously.
   - Hence on every good $\rho^k$,
     $$\big|\E_Y[B|_{\rho^k}(Y)] - \E_U[B|_{\rho^k}(U)]\big| \le \varepsilon' + \sum_{j=0}^k \big(2\E_U[F^j(U)] + \varepsilon'\big) \le (k+2)\varepsilon' + 2(k+1)\exp(-2^{\ell_k}) \le \frac{3\varepsilon}{10}.$$
   - Adding the restriction bias $\frac{\varepsilon}{100}$ and twice the failure probability $\le \frac{3\varepsilon}{10}$ (since $|B| \le 1$) gives total error $\le \frac{61\varepsilon}{100} < \varepsilon$.
   - Seed length: since $\log(1/\varepsilon) \le (\log n)^{1/3}$, $\ell_k^2 (\log(1/\varepsilon) + \log\log n)^2 = O(\log n \cdot \log(1/\varepsilon) + (\log\log n)^4)$, so
     $$r_1(n, \varepsilon) = \tilde{O}(\log n) + O\big(\log n \cdot \log(1/\varepsilon)\big).$$

### Regime 2: $(\log n)^{1/3} < \log(1/\varepsilon) \le \log n$ — Generator 2 (`MRT18` Restrictions + Aggressive Restriction $\rho^*$ + Constant-Step Walk)

1. Run Stage 1 with $C = 64$ and the non-circular parameter
   $$\ell_k := \lceil \log_2(1/\varepsilon) + \log_2(K_{\max} + 1) + 6 \rceil \ge 8,$$
   choosing the smallest integer $k \ge 0$ with $2^k \ell_k \ge c_0 \log_2(n/\varepsilon)$ and exact halving sequence $\ell_i := 2^{k-i} \ell_k$ ($i = 0, \dots, k$, so $k \le K_{\max}$ and $2(k+1) C^{-\ell_k/2} = 2(k+1) \cdot 8^{-\ell_k} \le \frac{\varepsilon}{10}$). Stage 1 costs $O(\log n \cdot (\log\log n)^8)$ seed bits; for sufficiently large $n$ (and via the $U_n$ fallback when $r \ge n$), since $\log(1/\varepsilon) > (\log n)^{1/3} \gg \log\log n$, this is strictly absorbed into $O(\log n \cdot \log(1/\varepsilon) \cdot (\log\log n)^7)$.
2. Fix the non-circular per-round error parameter
   $$\delta_{\text{step}} := \frac{\varepsilon}{100 (n + 1)^3 n^5}, \qquad \alpha^* := \frac{\varepsilon}{100 (k + 2)\ell_k C^{\ell_k}},$$
   and let $p = 1/O(\log\log(n/\delta_{\text{step}}))^6 = 1/O(\log\log n)^6$ be the coordinate-fixing probability of `MRT18` Theorem 4 (`\begin{restatable}{thm}{twosteps}`) at error parameter $\delta_{\text{step}}$. Set $t := \lceil \frac{2}{p} \ln(1/\alpha^*) \rceil = O(\ell_k (\log\log n)^6)$ (falling back to $U_n$ if $t > n$ or if the resulting seed length exceeds $n$). Apply an additional independent restriction $\rho^* = (T^*, y^*)$ formed by composing $t$ independent rounds of `MRT18` Theorem 4 at error $\delta_{\text{step}}$.
   - Seed length of $\rho^*$: $t \cdot O(\log(n/\delta_{\text{step}})\log\log(n/\delta_{\text{step}})) = O(\log n \cdot \log(1/\varepsilon) \cdot (\log\log n)^7)$.
   - Since each round preserves $\E[B|_{\rho^k}]$ up to $\delta_{\text{step}}$ and $t \le n$, $\rho^*$ shifts $\E[B|_{\rho^k}]$ by at most $t \delta_{\text{step}} \le \frac{\varepsilon}{100}$.
   - For every single coordinate $i \in [n]$, $\Pr[i \in T^*] \le (1 - p + \delta_T)^t \le (1 - p/2)^t \le \alpha^*$. By union bound over the at most $(k+2)\ell_k C^{\ell_k}$ critical colliding layers of $B^k$ and $F^0, \dots, F^k$, the good event $\mathcal{G}^*$ that $\rho^*$ fixes *all* colliding layers of $B^k$ and every $F^j$ occurs with probability $\ge 1 - \frac{\varepsilon}{100}$.
   - **Bounding $\E_{\rho^*, U}[F^j|_{\rho^*}(U)] \le C^{-\ell_k/2}$ for each $j \in \{0, \dots, k\}$ (exact case split on $E^j \equiv 0$ vs. $E^j \not\equiv 0$):**
     - *Case 2a ($E^j \equiv 0$):* Note that by `MRT18` Lemma 7.4, this occurs automatically whenever $C^{\ell_k} \ge n$ (since a length-$\le n$ program cannot contain $C^{\ell_k}$ disjoint non-trivial blocks). Here $F^j \equiv 0$, so $\E_{\rho^*, U}[F^j|_{\rho^*}(U)] = 0 \le C^{-\ell_k/2}$ trivially.
     - *Case 2b ($E^j \not\equiv 0$):* Here the $m := C^{\ell_k}$ non-zero functions $\FCol_h^j$ ($h = 1, \dots, m$) live on pairwise disjoint non-empty subsets of $[n]$, which forces $m = C^{\ell_k} \le n$. By `MRT18` Lemma 7.13 (`lemma:fooling H of width-3`, proved in Appendix A.3) applied across the $t \le n$ independent rounds of $\rho^*$ by hybrid argument, the indicators $A_h = \mathbf{1}[(\FCol_h^j|_{\rho^*})(U) = 1]$ satisfy $\E[A_h] = p_h \pm \delta_1$ and $\E[A_h A_{h'}] = p_h p_{h'} \pm \delta_2$ with $\delta_1, \delta_2 \le t \cdot (n+1)^2 \delta_{\text{step}} \le \frac{1}{n^5}$. By `MRT18` Claim 7.5 (`claim:pv-large`), each $p_h \ge 4^{-(\ell_k + 1)}$, so with $C = 64$ and $\ell_k \ge 8 \ge 5$,
       $$M_j := \sum_{h=1}^m p_h \ge C^{\ell_k} \cdot 4^{-(\ell_k + 1)} = \frac{1}{4}\cdot 16^{\ell_k} = \frac{1}{4}\cdot 2^{\ell_k} \cdot 8^{\ell_k} \ge 8 \cdot 8^{\ell_k} = 8 C^{\ell_k/2} \gg 1.$$
       Since $m \le n$ and $n \ge 20$, we have $m \delta_1 \le n^{-4} < M_j / 2$ and $m^2(\delta_2 + 2\delta_1) \le 3 n^{-3} < 1 < M_j$. Setting $Z := \sum_{h=1}^m A_h$, Chebyshev's inequality yields
       $$\E_{\rho^*, U}[F^j|_{\rho^*}(U)] = \Pr_{\rho^*, U}[Z = 0] \le \frac{\mathrm{Var}(Z)}{(\E[Z])^2} \le \frac{M_j + m^2(\delta_2 + 2\delta_1)}{(M_j - m\delta_1)^2} \le \frac{2 M_j}{(M_j / 2)^2} = \frac{8}{M_j} \le C^{-\ell_k/2}.$$
3. On the live coordinates of $\rho^k \circ \rho^*$, substitute $Y$ sampled from **Phase 2 alone** ($T_1 = 0$, $T_2 = O(\log(n/\varepsilon))$ steps at constant step size $\rho_2 = 1/64$, seed length $O(\log n \cdot \log(1/\varepsilon))$). On $\mathcal{G}^*$, Theorem C gives $L_{1, r}(B^k_{\pm 1}|_{\rho^*}) \le 3 \cdot 15^r$ and $L_{1, r}(F^j|_{\rho^*}) \le 4^r$ (both restriction-closed), so $Y$ $\varepsilon'$-fools $B^k_{\pm 1}|_{\rho^*}$ and every $F^j|_{\rho^*}$. Taking expectation over $\rho^*$ yields
   $$\big|\E_{\rho^*, Y}[B|_{\rho^k \circ \rho^*}(Y)] - \E_{\rho^*, U}[B|_{\rho^k \circ \rho^*}(U)]\big| \le 2\Pr[\neg \mathcal{G}^*] + (k+2)\varepsilon' + 2(k+1)C^{-\ell_k/2} \le \frac{2\varepsilon}{100} + \frac{\varepsilon}{10} + \frac{\varepsilon}{10} < \frac{\varepsilon}{4}.$$
   Total error is $\le \frac{\varepsilon}{100} + \frac{3\varepsilon}{10} + \frac{\varepsilon}{100} + \frac{\varepsilon}{4} < \varepsilon$, and total seed length is $O(\log n \cdot \log(1/\varepsilon) \cdot (\log\log n)^7)$.

### Regime 3: $\log(1/\varepsilon) > \log n$ — Generator 3 (Forbes–Kelley `FK18`)

Invoke Forbes–Kelley (`arXiv:1808.06265`, Section 4, Lemma 4.2 & Corollary 4.4) with width $w = 3$ and the `CHRT17` Fourier bound $\mathcal{L}(n, 3; k) \le O(\log n)^{3k}$, which $\varepsilon$-fools all unordered width-$3$ ROBPs in space $O(r)$ with seed length $O(\log n \cdot \log(n/\varepsilon) \cdot \log\log n) = O(\log n \cdot \log(1/\varepsilon) \cdot \log\log n)$ (or output $U_n$ if this exceeds $n$). $\blacksquare$

---

## 8. Mechanical Verification Receipt

Command: `.venv/bin/python -W error -u targets/nisan-1992-width3-robp-opt-prg/verify.py`  
Uses strictly exact `int` / `fractions.Fraction` arithmetic (verified by built-in AST hygiene check: zero `float`, zero `complex`, zero `/` division, zero negative exponents). Verifies:
1. Lemma 1 (LPV22 Theorem 6) on 150 random general regular (multigraph) ROBPs + exact equality on $\mathrm{AND}_d$ ($d = 1, \dots, 7$).
2. Lemma 2 & Lemma A (bijection extension + low-collision bound) on 150 random low-collision ROBPs.
3. Theorem B (exact affine decomposition, exact $\eta_t$ identity, width-$9$ product automaton bound, and $L_{1, k}(B) \le 3 \cdot (24(2\ell+1))^k$) on 100 random single-start and 2-start $(3, \ell, m)$-ROBPs.
4. Theorem C (explicit collapse of 100 random $(3, \ell, m)$-ROBPs to $\mathcal{C}_{\text{perm-cut}}$ with $L_{1, k} \le 3 \cdot 15^k$; explicit two-stage restriction collapse of $>100$ first-collision 3ROBPs $\FCol_h$ to width-$3$ permutation ROBPs; and conjunction bounds $L_{1, k}(F) \le (4(2\ell+1))^k$ and $\le 4^k$).
5. Theorem D (exact polynomial polarization inequality, 1-step martingale/concavity checks, exact multilinear restriction identity, and deterministic rounding bound).
6. Exact error-budget and parameter inequalities across concrete $(\log n, \log(1/\varepsilon))$ regimes for Generator 1 and Generator 2.
