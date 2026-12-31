# Resolution of Šámal (2015) Conjecture 6.4 (`samal-dmtcs2134-conj6.4-cubical-chi`)

- **Date:** 2026-12-31
- **Primary Source:** Robert Šámal, *"Cubical coloring — fractional covering by cuts and semidefinite programming"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) **17**:2 (2015), pp. 251–266, Section 6 ("Concluding Remarks", p. 263), Conjecture 6.4 (`doi:10.46298/dmtcs.2134`; arXiv:`0911.2589v3`, `chiq-a.tex` L1200–1203).
- **Verdict:** **RESOLVED** (completely settles Conjecture 6.4 under **both** possible readings of the quantifier `"for any s > 2"`: **proved `TRUE` in full for all rational $s > 2$** via a completely elementary, self-contained proof from `3-SAT`/`Positive 1-in-3-SAT`; and **unconditionally disproved `FALSE` for the literal real / computable-real readings**, since $L_s \notin \mathsf{NP}$ for every non-computable real $s > 2$ and also for a dense set of computable irrationals $s > 2$).
- **Exact Verifier:** [verify.py](verify.py) — pure-stdlib, AST-enforced zero-float and zero-true-division (`/`), passes `.venv/bin/python -B -W error -u` with exit code `0`.

---

## 0. Verbatim Statement and Summary of Results

> **Conjecture 6.4** (Šámal 2015, *DMTCS* **17**:2, §6, p. 263; `chiq-a.tex` L1200–1203).
> *"For any $s > 2$ determining if an input graph $G$ satisfies $\chi_q(G) \le s$ is NP-complete."*

Following Šámal (`chiq-a.tex` L231–250), all input graphs $G = (V, E)$ are finite, simple, undirected, loopless, and non-edgeless ($|E(G)| \ge 1$). For any real threshold $s > 2$, define the decision language
$$L_s := \big\{\langle G \rangle : G \text{ is a finite simple non-edgeless graph with } \chi_q(G) \le s\big\}.$$

We establish the following complete complexity resolution across $(2, \infty)$:

1. **Theorem 1 (Complete Positive Resolution for All Rational $s > 2$):**
   For every **rational** $s \in \mathbb{Q} \cap (2, \infty)$, the language $L_s$ is **$\mathsf{NP}$-complete**.
   - **Membership in $\mathsf{NP}$ (Theorem 1a):** Holds for every rational $s > 2$ (and more generally every polynomial-time-comparable real $s > 2$, including all algebraic reals $s > 2$), via basic feasible solutions of Šámal's LP `(eq:LP1)` and Hadamard's determinant bound.
   - **$\mathsf{NP}$-hardness (Theorem 1b):** Proved by a completely elementary, self-contained **linear-size polynomial-time** reduction (linear-time in the RAM model via BFS and radix sort; $O_s(|\Phi|\log|\Phi|)$ on a Turing machine) from **Positive `1-in-3-SAT`** (with an explicit $2|X_0| + 4|\mathcal{C}_0|$-clause gadget from `3-SAT` included), using **zero** PCP Theorem, **zero** Raz Parallel Repetition, and **zero** algebraic PCSP black boxes. The core engine consists of two new elementary results:
     - **Lemma 1 (Mutual-Induction Krawtchouk Spectral Bound):** A 15-line elementary proof that the normalized Krawtchouk polynomials satisfy $|\mu(r, k; p)| < 1 - \frac{2r}{p}$ strictly for all even $p \ge 6$, $1 \le r < p/2$, and $2 \le k \le p - 2$ (strengthening Engström–Färnqvist–Jonsson–Thapper's non-strict minimum-eigenvalue inequality to strict two-sided magnitude separation with an explicit positive slack).
     - **Lemma 2 (Exact Maximum Cuts of Half-Cube Tensor Powers $H_{p, q}^{\times m}$):** For every even $p \ge 6$, even $q \in [p/2 + 1, p - 2]$, and every integer $m \ge 1$, the bipartite density of $H_{p, q}^{\times m}$ is $q/p$, its **only** maximum cuts are the $2mp$ coordinate dictators $f(x_1, \dots, x_m) = \pm \chi_{\{i\}}(x_j)$ ($j \in [m], i \in [p]$), and $x(H_{p, q}) = p/q$.

2. **Theorem 2 (Unconditional Refutation of the Literal Real and Computable-Real Readings):**
   - **(2a) Non-computable reals:** For every **non-computable** real $s > 2$, $L_s$ is **undecidable**, hence unconditionally $L_s \notin \mathsf{NP}$ (not $\mathsf{NP}$-complete).
   - **(2b) Computable irrationals:** Even restricted to **computable** reals $s > 2$, there exists a **dense set of computable irrational reals** $s \in (2, \infty)$ for which $L_s \notin \mathsf{NP}$ **unconditionally** (requiring no unproven complexity assumption such as $\mathsf{P} \neq \mathsf{NP}$), proved by explicit finite-step diagonalization against all polynomial-time nondeterministic Turing machines using the explicit graph family $H_{4(a-b), 2a}$.

3. **Theorem 3 (Bonus — Constant-Gap Hardness, No PTAS, and Irrational Neighborhoods):**
   - **(3a)** Starting from bounded-occurrence Gap-3SAT-5$(1, 1 - \varepsilon_1)$ (PCP Theorem + Papadimitriou–Yannakakis 1991), the exact same reduction gives, for every rational $s > 2$, an explicit constant $\delta_s > 0$ such that distinguishing $\chi_q(G) \le s$ from $\chi_q(G) \ge s + \delta_s$ is $\mathsf{NP}$-hard. In particular, neither $x(G)$ nor $\chi_q(G)$ admits a PTAS on general graphs unless $\mathsf{P} = \mathsf{NP}$.
   - **(3b)** Using the exact odd-subdivision identity $1 - \frac{1}{x(G^{(L)})} = \frac{1}{L}\big(1 - \frac{1}{x(G)}\big)$ ($L \ge 1$ odd), there exists an explicit $\delta_0 > 0$ such that $L_s$ is $\mathsf{NP}$-hard for **every real** $s \in (2, 2 + \delta_0)$ (rational and irrational alike) and every real $s$ in the dense subset $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} [r, r + \delta_r)$ (containing the open dense subset $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} (r, r + \delta_r)$) $\subseteq (2, \infty)$.
   - *(Transparent boundary note:* For badly approximable polynomial-time-comparable irrational thresholds $s > 2 + \delta_0$ outside $\bigcup_{r \in \mathbb{Q}} [r, r + \delta_r)$, we prove $L_s \in \mathsf{NP}$ while $\mathsf{NP}$-hardness remains open.)

---

## 1. Preliminaries and Exact Equivalence

Let $G = (V, E)$ be a finite simple undirected graph with $n = |V| \ge 2$ and $m = |E| \ge 1$. For $W \subseteq V$, let $\delta_G(W) := \{\{u, v\} \in E : |W \cap \{u, v\}| = 1\}$ denote the cut induced by $W$, and let $\mathcal{C}(G)$ be the set of all cuts of $G$. An **$n'/k'$-cover** of $G$ is an $n'$-tuple $(X_1, \dots, X_{n'})$ of cuts in $\mathcal{C}(G)$ such that every edge $e \in E$ belongs to at least $k'$ of them. Šámal (`chiq-a.tex` L239–249, L368–380) defines:
$$x(G) := \inf\left\{\frac{n'}{k'} : G \text{ has an } n'/k'\text{-cover}\right\} = \min\left\{\sum_{X \in \mathcal{C}(G)} w(X) : w \ge 0,\; \forall e \in E,\ \sum_{X \ni e} w(X) \ge 1\right\},$$
$$\chi_q(G) := \frac{2}{2 - x(G)}.$$
Every non-edgeless simple graph satisfies $1 \le x(G) < 2$ (specifically, $x(G) \le 2 - 1/\lceil \chi(G)/2 \rceil < 2$, or directly via $x(G) \le x(K_n) = 2 - 1/\lceil n/2 \rceil < 2$). The map $t \mapsto \frac{2}{2 - t}$ is a strictly increasing bijection from $[1, 2)$ onto $[2, \infty)$, with inverse $s \mapsto t(s) := 2 - \frac{2}{s} \in [1, 2)$. Thus, for every real $s > 2$:
$$\chi_q(G) \le s \iff x(G) \le t(s) := 2 - \frac{2}{s} \in (1, 2).$$

We will use two elementary, self-contained properties of $x(G)$:

- **Homomorphism monotonicity** (Šámal Lemma 1.2 / `xTT`, `chiq-a.tex` L337–355): If $\varphi : V(G) \to V(H)$ is a graph homomorphism (mapping every edge of $G$ to an edge of $H$), then pulling back each cut $X = \delta_H(W)$ of an $n'/k'$-cover of $H$ to $\delta_G(\varphi^{-1}(W))$ yields an $n'/k'$-cover of $G$, so $x(G) \le x(H)$.
- **Elementary weighted-cut lower bound (weak duality):** For any non-negative edge weights $y : E(G) \to \mathbb{R}_{\ge 0}$ with $y(E) := \sum_{e \in E} y(e) > 0$, define $\mathrm{MAXCUT}(G, y) := \max_{X \in \mathcal{C}(G)} \sum_{e \in X} y(e)$. Then for any feasible cut-cover $w \ge 0$ of `(eq:LP1)`,
  $$y(E) \le \sum_{e \in E} y(e) \sum_{X \ni e} w(X) = \sum_{X \in \mathcal{C}(G)} w(X) \sum_{e \in X} y(e) \le \mathrm{MAXCUT}(G, y) \cdot \sum_{X \in \mathcal{C}(G)} w(X),$$
  and therefore
  $$x(G) \ge \frac{y(E)}{\mathrm{MAXCUT}(G, y)}. \tag{1}$$
  *(By LP duality between Šámal's `(eq:LP1)` and `(eq:LP2)`, equality holds upon maximizing the right-hand side of (1) over $y \ge 0, y \neq 0$.)*

---

## 2. Membership in $\mathsf{NP}$ (Theorem 1a)

**Definition.** Call a real number $s > 2$ **polynomial-time-comparable** if there is a deterministic polynomial-time algorithm that, given positive integers $(P, Q)$ in binary, decides whether $\frac{P}{Q} \le s$. *(Every rational $s > 2$ and every algebraic real $s > 2$ is polynomial-time-comparable.)*

**Theorem 1a.** *For every polynomial-time-comparable real $s > 2$ (in particular, every rational $s > 2$), $L_s \in \mathsf{NP}$.*

**Proof.** Let $G = (V, E)$ be an input simple graph with $n = |V|$ and $m = |E| \ge 1$. Write Šámal's primal LP `(eq:LP1)` in standard equality form with slack vector $u \in \mathbb{R}_{\ge 0}^m$:
$$\min\big\{\mathbf{1}^T w : A w - u = \mathbf{1}_m,\; w \in \mathbb{R}_{\ge 0}^{|\mathcal{C}|},\; u \in \mathbb{R}_{\ge 0}^m\big\},$$
where $A \in \{0, 1\}^{m \times |\mathcal{C}|}$ is the edge–cut incidence matrix ($A_{e, X} = \mathbf{1}_{e \in X}$). Because $G$ is loopless and $m \ge 1$, the LP is feasible (uniform weight $2$ on all cuts covers every edge) and bounded below by $1$, hence attains its minimum $x(G)$ at a basic feasible solution $(w^*, u^*)$.

A basis $B$ for $(w^*, u^*)$ is an invertible $m \times m$ submatrix of $[A \mid -I_m]$ consisting of $r \le m$ columns of $A$ (corresponding to cuts $X_1, \dots, X_r \in \mathcal{C}(G)$) and $m - r$ columns of $-I_m$. Permuting rows so that the $m - r$ rows with slack basis columns come last puts $B$ in lower block-triangular form
$$B = \begin{pmatrix} B_{11} & 0 \\ B_{21} & -I_{m - r} \end{pmatrix}, \qquad B_{11} \in \{0, 1\}^{r \times r}.$$
Since $\det(B) = (-1)^{m - r} \det(B_{11}) \neq 0$, the submatrix $B_{11} \in \{0, 1\}^{r \times r}$ is invertible, and the basic cut weights $w_B = (w^*(X_1), \dots, w^*(X_r))^T$ satisfy $B_{11} w_B = \mathbf{1}_r$. By Cramer's rule, writing $D := |\det(B_{11})| \in \mathbb{Z}_{\ge 1}$ and $N_i := |\det(B_{11}^{(i \leftarrow \mathbf{1}_r)})| \in \mathbb{Z}_{\ge 0}$ (where $B_{11}^{(i \leftarrow \mathbf{1}_r)} \in \{0, 1\}^{r \times r}$ replaces column $i$ of $B_{11}$ by $\mathbf{1}_r$), we have $w^*(X_i) = N_i / D$ for all $i \in [r]$ (since $w^*(X_i) \ge 0$, the signs of the numerator and denominator determinants agree). By Hadamard's inequality, every column of a $\{0, 1\}^{r \times r}$ matrix has Euclidean norm at most $\sqrt{r}$, so
$$1 \le D \le r^{r/2} \le m^{m/2}, \qquad 0 \le N_i \le r^{r/2} \le m^{m/2} \quad (i = 1, \dots, r).$$
Hence $D$ and each $N_i$ have binary bit-length at most $\lceil \frac{m}{2}\log_2 m \rceil + 1 = O(m \log m)$, and $x(G) = \frac{1}{D}\sum_{i=1}^r N_i$.

**NP certificate and verifier:** To certify $\chi_q(G) \le s$, the prover supplies an integer $1 \le r \le m$, vertex subsets $W_1, \dots, W_r \subseteq V(G)$ defining cuts $X_i = \delta_G(W_i)$, and integers $D \ge 1$, $N_1, \dots, N_r \ge 0$ of bit-length at most $m \lceil \log_2(m + 1) \rceil$. Total certificate size is $O(m(n + m \log m)) = O(n^4 \log n)$. The deterministic verifier checks in $\mathrm{poly}(n)$ time:
1. For every edge $e \in E(G)$, $\sum_{i : e \in \delta_G(W_i)} N_i \ge D$ (exact integer addition);
2. Setting $S := \sum_{i = 1}^r N_i$, check $S < 2D$ (exact integer comparison), form the rational $\frac{2D}{2D - S} = \frac{2}{2 - S/D}$, and verify $\frac{2D}{2D - S} \le s$ using the polynomial-time comparison oracle for $s$ (for rational $s = u/v$, this is simply $2Dv \le u(2D - S)$).

Completeness follows from the basic feasible solution $(w^*, u^*)$; soundness follows because any passing witness gives a feasible solution $w(X_i) = N_i / D$ to `(eq:LP1)`, proving $x(G) \le S/D < 2$ and hence $\chi_q(G) \le \frac{2}{2 - S/D} \le s$. $\blacksquare$

---

## 3. Mutual-Induction Krawtchouk Spectral Bound (Lemma 1)

For integers $p \ge 2$, $r \in \{0, 1, \dots, p\}$, and $k \in \{0, 1, \dots, p\}$, define the binary **Krawtchouk polynomial** and its normalized value:
$$K_r(k; p) := \sum_{j = \max(0, r + k - p)}^{\min(r, k)} (-1)^j \binom{k}{j} \binom{p - k}{r - j}, \qquad \mu(r, k; p) := \frac{K_r(k; p)}{\binom{p}{r}}.$$
Equivalently, letting $R$ be a uniformly random $r$-element subset of $[p] := \{1, \dots, p\}$ and fixing any $k$-element subset $S \subseteq [p]$,
$$\mu(r, k; p) = \mathbb{E}_{R \sim \binom{[p]}{r}}\!\left[(-1)^{|R \cap S|}\right]. \tag{2}$$

We immediately record two exact identities from (2):
- **Complement symmetry:** Replacing $R$ by $[p] \setminus R$ gives $|([p] \setminus R) \cap S| = k - |R \cap S|$, hence
  $$\mu(p - r, k; p) = (-1)^k \mu(r, k; p). \tag{3}$$
- **Two-coordinate conditioning identity:** For $p \ge 4$, $2 \le r \le p - 2$, and $1 \le k \le p - 1$, take $S = [k]$ (so $1 \in S$ and $p \notin S$) and condition (2) on $R \cap \{1, p\}$:
  - When $|R \cap \{1, p\}| = 1$, the involution swapping $1 \leftrightarrow p$ preserves $R \in \binom{[p]}{r}$ and flips the parity of $|R \cap S|$, so the conditional sum vanishes identically.
  - When $R \cap \{1, p\} = \emptyset$ (probability $\binom{p-2}{r}/\binom{p}{r} = \frac{(p-r)(p-r-1)}{p(p-1)}$), $R$ is uniform in $\binom{\{2, \dots, p-1\}}{r}$ and $|R \cap S| = |R \cap \{2, \dots, k\}|$, contributing $\mu(r, k - 1; p - 2)$.
  - When $R \cap \{1, p\} = \{1, p\}$ (probability $\binom{p-2}{r-2}/\binom{p}{r} = \frac{r(r-1)}{p(p-1)}$), $R \setminus \{1, p\}$ is uniform in $\binom{\{2, \dots, p-1\}}{r - 2}$ and $|R \cap S| = 1 + |(R \setminus \{1, p\}) \cap \{2, \dots, k\}|$, contributing $-\mu(r - 2, k - 1; p - 2)$.
  Therefore:
  $$\mu(r, k; p) = \frac{(p - r)(p - r - 1)}{p(p - 1)}\,\mu(r, k - 1; p - 2) - \frac{r(r - 1)}{p(p - 1)}\,\mu(r - 2, k - 1; p - 2). \tag{4}$$

**Lemma 1 (Strict Krawtchouk Spectral Bound).** *For every even integer $p \ge 2$ and every $r \in \{0, 1, \dots, p\}$, set*
$$B(r; p) := \begin{cases} \left|1 - \dfrac{2r}{p}\right| & \text{if } r \neq p/2, \\[8pt] \dfrac{1}{p - 1} & \text{if } r = p/2. \end{cases}$$
*Then for every $k \in \{1, \dots, p - 1\}$,*
$$|\mu(r, k; p)| \le B(r; p). \tag{5}$$
*Moreover, whenever $p \ge 4$ is even, $r \in \{1, \dots, p - 1\} \setminus \{p/2\}$, and $2 \le k \le p - 2$, the inequality is **strict**:*
$$|\mu(r, k; p)| < \left|1 - \frac{2r}{p}\right| = |\mu(r, 1; p)|. \tag{6}$$

**Proof.** We induct on even $p \ge 2$.

- **Base case $p = 2$:** Here $k = 1$. Direct evaluation gives $\mu(0, 1; 2) = 1 = B(0; 2)$, $\mu(1, 1; 2) = 0 \le 1 = B(1; 2)$, and $\mu(2, 1; 2) = -1$ ($|\mu| = 1 = B(2; 2)$). The strict-inequality condition $p \ge 4$ is vacuous.

- **Inductive step ($p - 2 \to p$, even $p \ge 4$):** Assume (5) holds at $p - 2$. By complement symmetry (3), $|\mu(p - r, k; p)| = |\mu(r, k; p)|$ and $B(p - r; p) = B(r; p)$, so we may assume $0 \le r \le p/2$.
  - **Boundary $k \in \{1, p - 1\}$:** By (2), $\mu(r, 1; p) = 1 - \frac{2r}{p}$ and $\mu(r, p - 1; p) = (-1)^r\big(1 - \frac{2r}{p}\big)$, so $|\mu(r, k; p)| = 1 - \frac{2r}{p} \le B(r; p)$.
  - **Boundary $r = 0$:** $\mu(0, k; p) = 1 = B(0; p)$.
  - **Boundary $r = 1$ with $2 \le k \le p - 2$:** $\mu(1, k; p) = 1 - \frac{2k}{p}$, so $|\mu(1, k; p)| \le 1 - \frac{4}{p} < 1 - \frac{2}{p} = B(1; p)$, giving strict inequality (6).
  - **Interior $2 \le r \le p/2$ and $2 \le k \le p - 2$:** Notice $1 \le k - 1 \le (p - 2) - 1$ and $0 \le r - 2 < r \le p - 2$, so (4), the triangle inequality, and the induction hypothesis at $p - 2$ yield
    $$|\mu(r, k; p)| \le \frac{(p - r)(p - r - 1)}{p(p - 1)}\,B(r; p - 2) + \frac{r(r - 1)}{p(p - 1)}\,B(r - 2; p - 2). \tag{7}$$
    We check the three subcases for $r \in [2, p/2]$:
    1. **Subcase A ($r = p/2$, so $p = 2r \ge 4$):** Since $(p - 2) - r = r - 2 < (p - 2)/2 = r - 1$, complement symmetry gives $B(r; 2r - 2) = B(r - 2; 2r - 2) = 1 - \frac{2(r - 2)}{2r - 2} = \frac{1}{r - 1}$. Substituting into (7):
       $$|\mu(r, k; 2r)| \le \frac{2r(r - 1)}{2r(2r - 1)} \cdot \frac{1}{r - 1} = \frac{1}{2r - 1} = B(r; 2r).$$
    2. **Subcase B ($r = p/2 - 1$, so $p = 2r + 2 \ge 6$ and $r \ge 2$):** Here $r = (p - 2)/2$, so $B(r; 2r) = \frac{1}{2r - 1}$, while $r - 2 < r$ gives $B(r - 2; 2r) = 1 - \frac{2(r - 2)}{2r} = \frac{2}{r}$. Substituting into (7):
       $$\begin{aligned}
       |\mu(r, k; 2r + 2)| &\le \frac{(r + 2)(r + 1)}{(2r + 2)(2r + 1)} \cdot \frac{1}{2r - 1} + \frac{r(r - 1)}{(2r + 2)(2r + 1)} \cdot \frac{2}{r} \\
       &= \frac{(r + 2)(r + 1) + 2(r - 1)(2r - 1)}{2(r + 1)(4r^2 - 1)} = \frac{5r^2 - 3r + 4}{2(r + 1)(4r^2 - 1)} \\
       &= \frac{1}{r + 1} - \frac{3(r - 1)(r + 2)}{2(r + 1)(4r^2 - 1)} < \frac{1}{r + 1} = 1 - \frac{2r}{2r + 2} = B(r; 2r + 2),
       \end{aligned}$$
       strictly because $r \ge 2$.
    3. **Subcase C ($2 \le r \le p/2 - 2$, so $p \ge 8$):** Here both $r < (p - 2)/2$ and $r - 2 < (p - 2)/2$, so $B(r; p - 2) = \frac{p - 2r - 2}{p - 2}$ and $B(r - 2; p - 2) = \frac{p - 2r + 2}{p - 2}$. Writing $P_1 := (p - r)(p - r - 1)$ and $P_2 := r(r - 1)$, direct expansion gives $P_1 + P_2 = p(p - 1) - 2r(p - r)$ and $P_1 - P_2 = (p - 1)(p - 2r)$. Hence
       $$\begin{aligned}
       P_1(p - 2r - 2) + P_2(p - 2r + 2) &= (p - 2r)(P_1 + P_2) - 2(P_1 - P_2) \\
       &= (p - 2r)\big[(p - 1)(p - 2) - 2r(p - r)\big].
       \end{aligned}$$
       Dividing by $p(p - 1)(p - 2)$ in (7) gives
       $$|\mu(r, k; p)| \le \left(1 - \frac{2r}{p}\right) - \frac{2r(p - r)(p - 2r)}{p(p - 1)(p - 2)} < 1 - \frac{2r}{p} = B(r; p),$$
       strictly because $2 \le r < p/2$.

This closes the mutual induction and proves both (5) and (6). $\blacksquare$

---

## 4. Exact Maximum Cuts of Half-Cube Tensor Powers (Lemma 2)

Fix even integers $p \ge 6$ and $q$ satisfying $\frac{p}{2} + 1 \le q \le p - 2$, and set $r := p - q$ (so $r$ is even and $2 \le r \le \frac{p}{2} - 1$). Define the **even-weight half-cube** group
$$A := \left\{x = (x_1, \dots, x_p) \in \mathbb{F}_2^p : \sum_{i = 1}^p x_i = 0\right\} \cong \mathbb{F}_2^{p - 1}, \qquad N := |A| = 2^{p - 1},$$
and let $W_q := \{z \in A : |z| = q\}$ (where $|z|$ is the Hamming weight; note $W_q \subseteq A$ since $q$ is even, $0 \notin W_q$, and $d := |W_q| = \binom{p}{q}$).

Define the **half-cube distance-$q$ graph** $H_{p, q} := \mathrm{Cay}(A, W_q)$, i.e., vertices $A$ with $\{x, y\} \in E(H_{p, q}) \iff |x \oplus y| = q$. For any integer $m \ge 1$, its $m$-fold **categorical (tensor) power** $H_{p, q}^{\times m}$ is the simple loopless $d^m$-regular Cayley graph $\mathrm{Cay}(A^m, W_q^m)$ on vertex set $A^m$, where $\{\vec{x}, \vec{y}\} \in E(H_{p, q}^{\times m})$ iff $|x_j \oplus y_j| = q$ for every $j \in [m]$.

For each subset $S \subseteq [p]$, define the character $\chi_S : A \to \{\pm 1\}$ by $\chi_S(x) := (-1)^{\sum_{i \in S} x_i}$. On $A$, $\chi_S = \chi_{S'}$ iff $S' \in \{S, [p] \setminus S\}$ (because if $i \in S \triangle S'$ and $j \notin S \triangle S'$, the weight-$2$ vector $e_i + e_j \in A$ separates them). Let $\mathcal{F} := 2^{[p]} / (S \sim [p] \setminus S)$ ($|\mathcal{F}| = 2^{p - 1} = N$) and define the canonical weight $|[S]|^* := \min(|S|, p - |S|) \in \{0, 1, \dots, p/2\}$. The characters $\{\chi_{\vec{S}}(\vec{x}) := \prod_{j=1}^m \chi_{S_j}(x_j) : \vec{S} \in \mathcal{F}^m\}$ form an orthonormal basis of $\mathbb{R}^{A^m}$ under $\langle f, g \rangle := N^{-m} \sum_{\vec{x} \in A^m} f(\vec{x}) g(\vec{x})$.

For any Boolean cut $f : A^m \to \{\pm 1\}$, let $|\mathrm{cut}_{H_{p, q}^{\times m}}(f)| := \#\{\{\vec{x}, \vec{y}\} \in E(H_{p, q}^{\times m}) : f(\vec{x}) \neq f(\vec{y})\}$.

**Lemma 2 (Tensor-Power Dictator Theorem).** *For every even $p \ge 6$, even $q \in [p/2 + 1, p - 2]$, and integer $m \ge 1$:*
1. *Every cut $f : A^m \to \{\pm 1\}$ of $H_{p, q}^{\times m}$ satisfies*
   $$\frac{|\mathrm{cut}_{H_{p, q}^{\times m}}(f)|}{|E(H_{p, q}^{\times m})|} \le \frac{q}{p}. \tag{8}$$
2. *Equality holds in (8) **if and only if** $f$ is one of the $2mp$ coordinate dictators*
   $$f(x_1, \dots, x_m) = s\,\chi_{\{i\}}(x_j) \qquad (j \in [m],\; i \in [p],\; s \in \{\pm 1\}). \tag{9}$$
3. *For $m = 1$, $x(H_{p, q}) = \frac{p}{q}$ and $\chi_q(H_{p, q}) = \frac{2q}{2q - p}$.*

**Proof.** Let $\alpha := 1 - \frac{2r}{p} = \frac{2q}{p} - 1 \in (0, 1)$ (since $p/2 + 1 \le q \le p - 2$).

**Step 1 (Exact eigenvalues of $H_{p, q}^{\times m}$).** For any $\vec{S} = (S_1, \dots, S_m) \in \mathcal{F}^m$, the normalized adjacency operator of $H_{p, q}^{\times m} = \mathrm{Cay}(A^m, W_q^m)$ acts on $\chi_{\vec{S}}$ as
$$\mathbb{E}_{\vec{z} \in W_q^m}\!\big[\chi_{\vec{S}}(\vec{x} \oplus \vec{z})\big] = \chi_{\vec{S}}(\vec{x}) \cdot \prod_{j = 1}^m \mathbb{E}_{z_j \in W_q}\!\big[\chi_{S_j}(z_j)\big] = \Lambda(\vec{S})\,\chi_{\vec{S}}(\vec{x}),$$
where $\Lambda(\vec{S}) := \prod_{j = 1}^m \mu(q, |S_j|^*; p)$ (well-defined on $\mathcal{F}$ since $q$ is even, so $\mu(q, p - k; p) = \mu(q, k; p)$). By complement symmetry (3), $\mu(q, k; p) = (-1)^k \mu(r, k; p)$ for every $k \in \{0, 1, \dots, p/2\}$:
- For $k = 0$: $\mu(q, 0; p) = +1$.
- For $k = 1$: $\mu(q, 1; p) = -\mu(r, 1; p) = -\alpha < 0$.
- For $2 \le k \le p/2$: since $p \ge 6$ is even and $2 \le r \le p/2 - 1$, Lemma 1 (6) gives $|\mu(q, k; p)| = |\mu(r, k; p)| < \alpha$ strictly.

Let $\mathcal{D}_1 := \{\vec{S} \in \mathcal{F}^m : \text{exactly one } j \in [m] \text{ has } |S_j|^* = 1 \text{ and all other } |S_{j'}|^* = 0\}$ (the $mp$ singleton degree-$1$ characters $e_{j, i}$ with coordinate $j$ equal to $[\{i\}]$ and all others $[\emptyset]$). Let $m_1(\vec{S}) := \#\{j : |S_j|^* = 1\}$ and $m_{\ge 2}(\vec{S}) := \#\{j : |S_j|^* \ge 2\}$. Checking every tuple $(m_1, m_{\ge 2})$:
- $(m_1, m_{\ge 2}) = (1, 0)$ ($\vec{S} \in \mathcal{D}_1$): $\Lambda(\vec{S}) = -\alpha$.
- $(m_1, m_{\ge 2}) = (0, 0)$: $\Lambda(\vec{S}) = +1 > -\alpha$.
- $(m_1, m_{\ge 2}) = (2, 0)$: $\Lambda(\vec{S}) = (-\alpha)^2 = +\alpha^2 > -\alpha$.
- $m_{\ge 2} = 0$ and $m_1 \ge 3$: $|\Lambda(\vec{S})| = \alpha^{m_1} \le \alpha^3 < \alpha$, so $\Lambda(\vec{S}) > -\alpha$.
- $m_{\ge 2} \ge 1$: since every factor has $|\mu| \le 1$ and at least one factor has $|\mu(q, |S_j|^*; p)| < \alpha$, we have $|\Lambda(\vec{S})| < \alpha$, so $\Lambda(\vec{S}) > -\alpha$.

Thus $\Lambda(\vec{S}) = -\alpha$ for all $\vec{S} \in \mathcal{D}_1$, and $\Lambda(\vec{S}) > -\alpha$ **strictly** for all $\vec{S} \notin \mathcal{D}_1$.

**Step 2 (Spectral cut bound and characterization of equality).** Expanding any $f : A^m \to \{\pm 1\}$ as $f = \sum_{\vec{S} \in \mathcal{F}^m} \widehat{f}(\vec{S}) \chi_{\vec{S}}$ and applying Parseval ($\sum_{\vec{S}} \widehat{f}(\vec{S})^2 = \mathbb{E}[f^2] = 1$):
$$\begin{aligned}
\frac{|\mathrm{cut}_{H_{p, q}^{\times m}}(f)|}{|E(H_{p, q}^{\times m})|} &= \frac{1}{2}\left(1 - \mathbb{E}_{\vec{x} \in A^m,\, \vec{z} \in W_q^m}\!\big[f(\vec{x})\,f(\vec{x} \oplus \vec{z})\big]\right) = \frac{1}{2}\left(1 - \sum_{\vec{S} \in \mathcal{F}^m} \widehat{f}(\vec{S})^2 \Lambda(\vec{S})\right) \\
&\le \frac{1}{2}\left(1 + \alpha \sum_{\vec{S} \in \mathcal{F}^m} \widehat{f}(\vec{S})^2\right) = \frac{1 + \alpha}{2} = \frac{q}{p},
\end{aligned}$$
proving (8), with equality **if and only if** $\widehat{f}(\vec{S}) = 0$ for every $\vec{S} \notin \mathcal{D}_1$, i.e., $f = \sum_{j=1}^m \sum_{i=1}^p c_{j, i} \chi_{e_{j, i}}$ with $\sum_{j, i} c_{j, i}^2 = 1$.

Squaring $f$ and using $f(\vec{x})^2 \equiv 1$ on $A^m$:
$$1 \equiv \sum_{j, i} c_{j, i}^2 + 2 \sum_{(j, i) < (j', i')} c_{j, i} c_{j', i'}\,\chi_{e_{j, i} \oplus e_{j', i'}}(\vec{x}). \tag{10}$$
We verify that all $\binom{mp}{2}$ product characters $\chi_{e_{j, i} \oplus e_{j', i'}}$ ($(j, i) < (j', i')$) are **nontrivial and pairwise distinct** in $\widehat{A^m}$:
- If $j = j'$ and $i \neq i'$, then $(e_{j, i} \oplus e_{j, i'})_j = [\{i, i'\}]$ (canonical weight $2$) and all other coordinates are $[\emptyset]$. Because $p \ge 6$, we have $p - 2 \ge 4 > 2$, so $[\{i, i'\}] \neq [\emptyset]$ and $[\{i, i'\}] = [\{i_1, i_1'\}] \iff \{i, i'\} = \{i_1, i_1'\}$.
- If $j \neq j'$, then $e_{j, i} \oplus e_{j', i'}$ has canonical weight $1$ in coordinates $j$ and $j'$ and $[\emptyset]$ elsewhere; since $p \ge 6 > 2$, $[\{i\}] = [\{i_1\}] \iff i = i_1$, and these characters have support size $2$ across coordinates so they are disjoint from the $j = j'$ characters (support size $1$) and from the trivial character $\vec{0}$.

By linear independence of distinct characters on $A^m$, (10) forces $c_{j, i} c_{j', i'} = 0$ for every $(j, i) \neq (j', i')$. Together with $\sum c_{j, i}^2 = 1$, there is a unique pair $(j^*, i^*) \in [m] \times [p]$ with $c_{j^*, i^*} = s \in \{\pm 1\}$ and all other coefficients zero, yielding (9). Conversely, every function (9) has $\widehat{f}(e_{j^*, i^*})^2 = 1$, hence attains (8) with equality.

**Step 3 (Exact value $x(H_{p, q}) = p/q$).** For $m = 1$, the $p$ coordinate cuts $X_i := \delta_{H_{p, q}}(\{x \in A : x_i = 1\})$ ($i = 1, \dots, p$) cover every edge $\{x, y\} \in E(H_{p, q})$ **exactly** $|x \oplus y| = q$ times, forming an explicit $p/q$-cover of $H_{p, q}$, so $x(H_{p, q}) \le \frac{p}{q}$. Conversely, setting $y \equiv 1$ in (1) and using (8) for $m = 1$ gives $x(H_{p, q}) \ge \frac{|E(H_{p, q})|}{\mathrm{MAXCUT}(H_{p, q})} = \frac{p}{q}$. Hence $x(H_{p, q}) = \frac{p}{q}$ and $\chi_q(H_{p, q}) = \frac{2}{2 - p/q} = \frac{2q}{2q - p}$. $\blacksquare$

---

## 5. Complete Elementary $\mathsf{NP}$-Hardness for All Rational $s > 2$ (Theorem 1b)

Recall **Positive `1-in-3-SAT`**: given a finite variable set $X$ and a list of clauses $\mathcal{C} \subseteq X^3$, decide whether there exists an assignment $\sigma : X \to \{0, 1\}$ such that $\sigma(u) + \sigma(v) + \sigma(w) = 1$ for every clause $(u, v, w) \in \mathcal{C}$. Positive `1-in-3-SAT` is $\mathsf{NP}$-complete (Schaefer 1978, *STOC* 1978, Lemma 3.5); for complete self-containment, a $2|X_0| + 4|\mathcal{C}_0|$-clause gadget (2 clauses per variable and 4 per `3-SAT` clause) reduces any `3-SAT` instance $(X_0, \mathcal{C}_0)$ directly to Positive `1-in-3-SAT`:
- For each variable $x$, introduce fresh variables $\bar{x}, z_x, w_x$ and clauses $(z_x, z_x, w_x)$ (forcing $z_x = 0, w_x = 1$) and $(x, \bar{x}, z_x)$ (forcing $\bar{x} = 1 - x$).
- For each `3-SAT` clause $(L_1 \vee L_2 \vee L_3)$ (where each literal $L_i$ is identified with $x_i$ or $\bar{x}_i$), introduce fresh variables $a, b, c, d, u$ and the $4$ clauses
  $$(L_1, a, u),\quad (L_2, b, u),\quad (a, b, c),\quad (u, \bar{L}_3, d)$$
  (where $\bar{L}_3$ is the complementary literal of $L_3$). One checks directly across all $8$ values of $(L_1, L_2, L_3) \in \{0, 1\}^3$ (mechanically verified in [verify.py](verify.py)) that these $4$ clauses are jointly satisfiable iff $(L_1, L_2, L_3) \neq (0, 0, 0)$ (indeed, the first $3$ clauses enforce $u = \neg L_1 \wedge \neg L_2$, and the $4$th forbids $u = \bar{L}_3 = 1$). Note that if each variable appeared in at most $D_0$ clauses of `3-SAT`, every variable in the resulting Positive `1-in-3-SAT` instance appears in at most $\max(D_0 + 1, 3)$ clauses (bounded occurrence, used in Theorem 3a below).

**Theorem 1b.** *For every rational $s \in \mathbb{Q} \cap (2, \infty)$, the language $L_s = \{G : \chi_q(G) \le s\}$ is $\mathsf{NP}$-hard (under deterministic linear-size polynomial-time many-one reduction from Positive `1-in-3-SAT`; linear-time in the RAM model via BFS and radix sort).*

**Proof.** Fix rational $s > 2$, and write $t := 2 - \frac{2}{s} = \frac{a}{b}$ with integers $1 \le b < a < 2b$. Set
$$p := 2a \ge 6 \quad (\text{even}), \qquad q := 2b \ge 4 \quad (\text{even}),$$
so $p/2 + 1 \le q \le p - 2$, $r := p - q \ge 2$ is even, and $\frac{p}{q} = t$. Let $A := V(H_{p, q})$ ($N = |A| = 2^{p - 1}$, a constant depending only on $s$), and fix the fallback clique $G_{\mathrm{NO}} := K_{2m_0}$ where $m_0 := \lfloor \frac{q}{2q - p} \rfloor + 1 \ge 1$. Since $m_0 > \frac{q}{2q - p}$, we have
$$x(G_{\mathrm{NO}}) = x(K_{2m_0}) = 2 - \frac{1}{m_0} > \frac{p}{q} = t \quad \text{(by Corollary 2.2 / `xvalues` of Šámal 2015, or directly } \frac{\binom{2m_0}{2}}{m_0^2} = 2 - \frac{1}{m_0}\text{)}.$$

**Construction of $G(\Phi)$ from Positive `1-in-3-SAT` instance $\Phi = (X, \mathcal{C})$:**
If $\mathcal{C} = \emptyset$, $\Phi$ is trivially satisfiable; output $K_2$ (which has $x(K_2) = 1 < t$). Otherwise $|\mathcal{C}| \ge 1$:
1. **Raw blocks:** Form the disjoint union $\widetilde{V} := \bigsqcup_{v \in X} B_v \sqcup \bigsqcup_{c \in \mathcal{C}} B_c$, where each variable block is $B_v := \{(v; a, b) : a, b \in A\} \cong A^2$ and each clause block is $B_c := \{(c; x, y, z) : x, y, z \in A\} \cong A^3$. Equip each $B_v$ with the edge set $E_v$ of $H_{p, q}^{\times 2}$, and each $B_c$ with the edge set $E_c$ of $H_{p, q}^{\times 3}$.
2. **Quotient identifications:** Let $\sim$ be the equivalence relation on $\widetilde{V}$ generated by all pairs, for every clause $c = (u, v, w) \in \mathcal{C}$ and all $(a, b) \in A^2$:
   $$(u; a, b) \sim (c; b, a, a), \qquad (v; a, b) \sim (c; a, b, a), \qquad (w; a, b) \sim (c; a, a, b). \tag{11}$$
   Let $V := \widetilde{V} / {\sim}$ and let $\pi : \widetilde{V} \to V$ be the quotient map.
3. **Self-loop check and simple graph output:** Scan all block-edges in $\bigsqcup_{v \in X} E_v \sqcup \bigsqcup_{c \in \mathcal{C}} E_c$.
   - If **any** block-edge $\{r_1, r_2\}$ satisfies $\pi(r_1) = \pi(r_2)$ (would project to a self-loop), output the fixed NO-graph $G_{\mathrm{NO}} = K_{2m_0}$.
   - Otherwise, output the **simple, loopless, non-edgeless** graph $G(\Phi) = (V, E)$ with
     $$E := \big\{\{\pi(r_1), \pi(r_2)\} : \{r_1, r_2\} \in \textstyle\bigsqcup_{v \in X} E_v \sqcup \bigsqcup_{c \in \mathcal{C}} E_c\big\}$$
     (collapsing parallel projected edges to single simple edges).

Since $p, q, N = 2^{p - 1}, d = \binom{p}{q}$ are constants fixed by $s$, $|\widetilde{V}| = N^2 |X| + N^3 |\mathcal{C}| = O_s(|X| + |\mathcal{C}|)$ and the total number of block-edges is $\frac{1}{2} N^2 d^2 |X| + \frac{1}{2} N^3 d^3 |\mathcal{C}| = O_s(|X| + |\mathcal{C}|)$. Computing $\sim$ via BFS and deduplicating edges via radix sort constructs $G(\Phi)$ in linear time $O_s(|X| + |\mathcal{C}|)$ in the RAM model (and quasilinear time $O_s(|\Phi|\log|\Phi|)$, hence polynomial time, on a multi-tape Turing machine).

**Completeness ($\Phi$ satisfiable $\implies x(G(\Phi)) \le p/q$):**
Let $\sigma : X \to \{0, 1\}$ satisfy every clause of $\mathcal{C}$. Define $\tilde{h} : \widetilde{V} \to A = V(H_{p, q})$ by:
- On $B_v$ ($v \in X$): $\tilde{h}(v; a, b) := a$ if $\sigma(v) = 0$, and $\tilde{h}(v; a, b) := b$ if $\sigma(v) = 1$.
- On $B_c$ ($c = (u, v, w) \in \mathcal{C}$): since $\sigma(u) + \sigma(v) + \sigma(w) = 1$, define
  $$\tilde{h}(c; x, y, z) := \begin{cases} x & \text{if } (\sigma(u), \sigma(v), \sigma(w)) = (1, 0, 0), \\ y & \text{if } (\sigma(u), \sigma(v), \sigma(w)) = (0, 1, 0), \\ z & \text{if } (\sigma(u), \sigma(v), \sigma(w)) = (0, 0, 1). \end{cases}$$
Check that $\tilde{h}$ respects every generating identification (11):
- If $(\sigma(u), \sigma(v), \sigma(w)) = (1, 0, 0)$, then for all $a, b \in A$:
  $$\tilde{h}(u; a, b) = b = \tilde{h}(c; b, a, a), \qquad \tilde{h}(v; a, b) = a = \tilde{h}(c; a, b, a), \qquad \tilde{h}(w; a, b) = a = \tilde{h}(c; a, a, b).$$
- By symmetry of the three coordinates, the cases $(0, 1, 0)$ and $(0, 0, 1)$ match identically (including when variables repeat inside $c$, e.g., $u = v$ forces $\sigma(u) = \sigma(v) = 0, \sigma(w) = 1$, where $\tilde{h}(c; b, a, a) = a = \tilde{h}(c; a, b, a) = \tilde{h}(u; a, b)$).

Hence $\tilde{h}$ respects the equivalence closure $\sim$ and descends to a well-defined map $h : V \to V(H_{p, q})$ with $h \circ \pi = \tilde{h}$. Furthermore, for every block-edge $\{r_1, r_2\}$ in any $B_v$ ($H_{p, q}^{\times 2}$) or $B_c$ ($H_{p, q}^{\times 3}$), every coordinate changes by an element of $W_q$, and since $\tilde{h}$ on each block is a coordinate projection, we have $\{h(\pi(r_1)), h(\pi(r_2))\} = \{\tilde{h}(r_1), \tilde{h}(r_2)\} \in E(H_{p, q})$. Because $H_{p, q}$ is loopless, this implies:
1. $\pi(r_1) \neq \pi(r_2)$ for every block-edge — **zero self-loops occur**, so the reduction outputs $G(\Phi)$ (never $G_{\mathrm{NO}}$);
2. $h : G(\Phi) \to H_{p, q}$ is a graph homomorphism!

By homomorphism monotonicity and Lemma 2(3), $x(G(\Phi)) \le x(H_{p, q}) = \frac{p}{q} = t$, i.e., $\chi_q(G(\Phi)) \le s$.

**Soundness ($x(\text{output}) \le p/q \implies \Phi$ satisfiable):**
Suppose the reduction outputs a graph $G^*$ satisfying $x(G^*) \le \frac{p}{q}$. Since $x(G_{\mathrm{NO}}) > \frac{p}{q}$, no self-loop occurred and $G^* = G(\Phi)$ is the simple quotient graph. For each simple edge $e \in E(G(\Phi))$, define its positive integer **block-multiplicity** weight
$$y(e) := \#\Big\{\text{unordered block-edges } \{r_1, r_2\} \in \textstyle\bigsqcup_{v \in X} E_v \sqcup \bigsqcup_{c \in \mathcal{C}} E_c : \{\pi(r_1), \pi(r_2)\} = e\Big\} \in \mathbb{Z}_{\ge 1}.$$
Because no block-edge collapsed to a self-loop, summing $y(e)$ over $E(G(\Phi))$ partitions all block-edges exactly:
$$y(E(G(\Phi))) = |X| \cdot |E(H_{p, q}^{\times 2})| + |\mathcal{C}| \cdot |E(H_{p, q}^{\times 3})| > 0.$$
By the weak-duality bound (1) and the hypothesis $x(G(\Phi)) \le \frac{p}{q}$,
$$\mathrm{MAXCUT}(G(\Phi), y) \ge \frac{q}{p}\,y(E(G(\Phi))) = |X| \cdot \frac{q}{p}|E(H_{p, q}^{\times 2})| + |\mathcal{C}| \cdot \frac{q}{p}|E(H_{p, q}^{\times 3})|. \tag{12}$$
Let $F : V \to \{\pm 1\}$ be a cut attaining $\mathrm{MAXCUT}(G(\Phi), y)$, and define its pullbacks $f_v : A^2 \to \{\pm 1\}$ by $f_v(a, b) := F(\pi(v; a, b))$ ($v \in X$) and $g_c : A^3 \to \{\pm 1\}$ by $g_c(x, y, z) := F(\pi(c; x, y, z))$ ($c \in \mathcal{C}$). By definition of $y(e)$,
$$y(\mathrm{cut}_{G(\Phi)}(F)) = \sum_{v \in X} |\mathrm{cut}_{H_{p, q}^{\times 2}}(f_v)| + \sum_{c \in \mathcal{C}} |\mathrm{cut}_{H_{p, q}^{\times 3}}(g_c)|. \tag{13}$$
By Lemma 2(1), every term in the first sum is at most $\frac{q}{p}|E(H_{p, q}^{\times 2})|$ and every term in the second sum is at most $\frac{q}{p}|E(H_{p, q}^{\times 3})|$. Combining (12) and (13), **every single block must attain exact equality** in (8)!

By Lemma 2(2):
- For every $v \in X$, $f_v(a, b) = s_v\,\chi_{\{i_v\}}(x_{j(v)})$ for a unique coordinate $j(v) \in \{1, 2\}$, bit $i_v \in [p]$, and sign $s_v \in \{\pm 1\}$ (where $x_1 = a, x_2 = b$). Note $j(v)$ is uniquely determined because $\chi_{\{i_v\}}$ is non-constant on $A$: picking $i' \in [p] \setminus \{i_v\}$, we have $\chi_{\{i_v\}}(0) = +1$ while $\chi_{\{i_v\}}(e_{i_v} + e_{i'}) = -1$.
- For every $c \in \mathcal{C}$, $g_c(x_1, x_2, x_3) = s_c\,\chi_{\{i_c\}}(x_{k(c)})$ for a unique coordinate $k(c) \in \{1, 2, 3\}$, bit $i_c \in [p]$, and sign $s_c \in \{\pm 1\}$.

Define $\sigma : X \to \{0, 1\}$ by $\sigma(v) := j(v) - 1$ (so $\sigma(v) = 0$ if $f_v$ depends on $a$, and $\sigma(v) = 1$ if $f_v$ depends on $b$). Fix any clause $c = (u, v, w) \in \mathcal{C}$. Since $F$ is well-defined on $V = \widetilde{V}/{\sim}$, the identifications (11) give, for all $(a, b) \in A^2$:
$$f_u(a, b) = g_c(b, a, a), \qquad f_v(a, b) = g_c(a, b, a), \qquad f_w(a, b) = g_c(a, a, b).$$
- If $k(c) = 1$, then $f_u(a, b) = s_c \chi_{\{i_c\}}(b)$ (depends on $b \implies j(u) = 2 \implies \sigma(u) = 1$), while $f_v(a, b) = f_w(a, b) = s_c \chi_{\{i_c\}}(a)$ (depend on $a \implies j(v) = j(w) = 1 \implies \sigma(v) = \sigma(w) = 0$). Hence $(\sigma(u), \sigma(v), \sigma(w)) = (1, 0, 0)$.
- Symmetrically, $k(c) = 2 \implies (\sigma(u), \sigma(v), \sigma(w)) = (0, 1, 0)$, and $k(c) = 3 \implies (\sigma(u), \sigma(v), \sigma(w)) = (0, 0, 1)$.

In all three cases $\sigma(u) + \sigma(v) + \sigma(w) = 1$, so $\sigma$ satisfies $\Phi$. Combining Theorems 1a and 1b proves that $L_s$ is $\mathsf{NP}$-complete for every rational $s > 2$. $\blacksquare$

---

## 6. Unconditional Refutation of Literal Real and Computable-Real Readings (Theorem 2)

For any rational $r = u/v > 2$ (integers $u, v \ge 1$ with $u > 2v$), define
$$p(u, v) := 4(u - v), \qquad q(u, v) := 2u.$$
Since $v \ge 1$ and $u \ge 2v + 1 \ge 3$, both $p(u, v) \ge 8 \ge 6$ and $q(u, v) \ge 6 \ge 4$ are even, $p(u, v) - q(u, v) = 2(u - 2v) \ge 2$, and $q(u, v) - p(u, v)/2 = 2v \ge 2$, so $p/2 + 1 \le q \le p - 2$. By Lemma 2(3), the explicit simple graph $H(u, v) := H_{4(u - v),\, 2u}$ satisfies
$$x(H(u, v)) = \frac{4(u - v)}{2u} = 2 - \frac{2v}{u}, \qquad \chi_q(H(u, v)) = \frac{2}{2 - x(H(u, v))} = \frac{u}{v} = r. \tag{14}$$
Moreover, the encoding $\langle H(u, v) \rangle$ is manifestly computable from $(u, v)$ in finite time.

**Theorem 2a (Non-computable reals).** *For every non-computable real $s > 2$, $L_s$ is undecidable, hence unconditionally $L_s \notin \mathsf{NP}$.*

**Proof.** Given any rational $r = u/v \in \mathbb{Q}$: if $r \le 2$, then $r < s$ immediately; if $r > 2$, compute $H(u, v)$ and query whether $\langle H(u, v) \rangle \in L_s$. By (14), $r \le s \iff \langle H(u, v) \rangle \in L_s$. Thus any decision procedure for $L_s$ decides the rational Dedekind cut $\{r \in \mathbb{Q} : r \le s\}$, contradicting that $s$ is non-computable. $\blacksquare$

**Theorem 2b (Dense computable irrational counterexamples to $L_s \in \mathsf{NP}$).** *In every nonempty open interval $(a_0, b_0) \subseteq (2, \infty)$, there exists a **computable irrational** real number $s \in (a_0, b_0)$ such that $L_s \notin \mathsf{NP}$ unconditionally.*

**Proof.** Fix an effective enumeration $\{(M_e, c_e)\}_{e = 1}^\infty$ of all pairs consisting of a nondeterministic Turing machine $M_e$ (with binary nondeterministic branching) and an integer $c_e \ge 1$, such that every language in $\mathsf{NP}$ is decided by some $M_e$ halting on every input string $w$ within at most $|w|^{c_e} + c_e$ nondeterministic steps.

Pick a rational $r_0 \in (a_0, b_0)$ and an integer $k_0 \ge 1$ such that $[r_0, r_0 + 4^{-k_0}] \subset (a_0, b_0)$. Define bits $b_1, b_2, \dots \in \{0, 1\}$ recursively: given $b_1, \dots, b_{e - 1}$, set the rational threshold
$$r_e := r_0 + \sum_{j = 1}^{e - 1} b_j \cdot 4^{-(k_0 + j)} + \frac{1}{2} \cdot 4^{-(k_0 + e)} \in (r_0, r_0 + 4^{-k_0}) \subset (2, \infty),$$
write $r_e = u_e / v_e$ in lowest terms ($u_e > 2v_e \ge 2$, $\gcd(u_e, v_e) = 1$), construct the explicit graph $G_e := H(u_e, v_e)$ (which has $\chi_q(G_e) = r_e$ by (14)), and deterministically simulate all binary computation branches of $M_e$ on input $\langle G_e \rangle$ up to step limit $|\langle G_e \rangle|^{c_e} + c_e$ (a strictly finite halting computation). Set
$$b_e := \begin{cases} 0 & \text{if } M_e \text{ accepts } \langle G_e \rangle \text{ within } |\langle G_e \rangle|^{c_e} + c_e \text{ steps}, \\ 1 & \text{otherwise.} \end{cases}$$
Let $s := r_0 + \sum_{e = 1}^\infty b_e \cdot 4^{-(k_0 + e)} \in [r_0, r_0 + \frac{1}{3} 4^{-k_0}] \subset (a_0, b_0)$.

1. **$s$ is computable:** For any $n \ge 1$, compute $b_1, \dots, b_n$ in finite time and output the rational $s_n := r_0 + \sum_{e = 1}^n b_e \cdot 4^{-(k_0 + e)}$, which satisfies $|s - s_n| \le \sum_{e = n + 1}^\infty 4^{-(k_0 + e)} = \frac{1}{3} 4^{-(k_0 + n)} < 2^{-n}$.
2. **$L_s \notin \mathsf{NP}$:** For every $e \ge 1$:
   - If $b_e = 0$, then $s \le r_0 + \sum_{j=1}^{e-1} b_j 4^{-(k_0 + j)} + \frac{1}{3} 4^{-(k_0 + e)} = r_e - \frac{1}{6} 4^{-(k_0 + e)} < r_e = \chi_q(G_e)$, so $\langle G_e \rangle \notin L_s$, whereas $M_e$ accepts $\langle G_e \rangle$ within $|\langle G_e \rangle|^{c_e} + c_e$ steps.
   - If $b_e = 1$, then $s \ge r_0 + \sum_{j=1}^{e-1} b_j 4^{-(k_0 + j)} + 4^{-(k_0 + e)} = r_e + \frac{1}{2} 4^{-(k_0 + e)} > r_e = \chi_q(G_e)$, so $\langle G_e \rangle \in L_s$, whereas $M_e$ does not accept $\langle G_e \rangle$ within $|\langle G_e \rangle|^{c_e} + c_e$ steps.
   Hence no polynomial-time nondeterministic Turing machine decides $L_s$, so $L_s \notin \mathsf{NP}$ unconditionally.
3. **$s$ is irrational:** By Theorem 1a, every rational $s > 2$ has $L_s \in \mathsf{NP}$; since $L_s \notin \mathsf{NP}$, necessarily $s \notin \mathbb{Q}$. $\blacksquare$

---

## 7. Constant-Gap Hardness, No PTAS, and Irrational Neighborhoods (Theorem 3)

**Theorem 3a (Constant-gap hardness at every rational $s > 2$; no PTAS).** *For every rational $s \in \mathbb{Q} \cap (2, \infty)$, there exists an explicit constant $\delta_s > 0$ such that distinguishing $\chi_q(G) \le s$ from $\chi_q(G) \ge s + \delta_s$ is $\mathsf{NP}$-hard. Consequently, neither $x(G)$ nor $\chi_q(G)$ admits a PTAS on general simple graphs unless $\mathsf{P} = \mathsf{NP}$.*

**Proof.** By the PCP Theorem (Arora–Lund–Motwani–Sudan–Szegedy, *JACM* 1998) and bounded-occurrence expander replacement (Papadimitriou–Yannakakis, *JCSS* 1991), there exists a constant $\varepsilon_1 > 0$ such that distinguishing satisfiable `3-SAT` instances (where each variable occurs at most $5$ times, and every variable occurs at least once) from instances where every assignment violates at least $\varepsilon_1 m_0$ of the $m_0$ clauses is $\mathsf{NP}$-hard. Applying the $2|X_0| + 4|\mathcal{C}_0|$-clause gadget of Section 5 produces a Positive `1-in-3-SAT` instance $\Phi = (X, \mathcal{C})$ in which:
- every variable appears in at most $D := 6$ clauses and at least $1$ clause (hence $|X| \le 3|\mathcal{C}|$);
- in the YES case, $\Phi$ is satisfiable;
- in the NO case, since each unsatisfied `3-SAT` clause causes at least one of its gadget clauses (or one of the two negation-gadget clauses for a variable appearing in it, shared across at most $5$ clauses) to fail, every assignment $\sigma : X \to \{0, 1\}$ leaves at least $\varepsilon_0 |\mathcal{C}|$ clauses of $\mathcal{C}$ unsatisfied (for an explicit constant $\varepsilon_0 = \varepsilon_1 / 100 > 0$).

Now apply the exact reduction $\Phi \mapsto G^*$ of Theorem 1b for $t = 2 - \frac{2}{s} = \frac{p}{q}$:
- **YES case:** $x(G^*) \le \frac{p}{q}$, i.e., $\chi_q(G^*) \le s$.
- **NO case:** If a self-loop occurs, $G^* = K_{2m_0}$ has $x(K_{2m_0}) = 2 - \frac{1}{m_0} > \frac{p}{q}$ (fixed positive gap). Otherwise $G^* = G(\Phi)$ with multiplicity weights $y(e) \ge 1$. For **any** cut $F : V \to \{\pm 1\}$, define $\sigma(v) := j(v) - 1$ whenever $f_v$ is an exact maximum cut of $H_{p, q}^{\times 2}$ on coordinate $j(v) \in \{1, 2\}$, and $\sigma(v) := 0$ otherwise. At least $\varepsilon_0 |\mathcal{C}|$ clauses $c = (u, v, w) \in \mathcal{C}$ are unsatisfied by $\sigma$. By the soundness proof of Theorem 1b, for each unsatisfied clause $c = (u, v, w)$, at least one of the four blocks $B_u, B_v, B_w, B_c$ fails to attain a maximum cut, hence falls short of $\frac{q}{p}|E(\text{block})|$ by at least $1$ integer edge! Since each $B_v$ belongs to at most $D = 6$ clauses, the total number of non-maximum blocks across $X \sqcup \mathcal{C}$ is at least $\frac{\varepsilon_0}{D}|\mathcal{C}|$. Meanwhile, since $|X| \le 3|\mathcal{C}|$,
  $$y(E(G(\Phi))) \le C_{p, q}\, |\mathcal{C}|, \qquad C_{p, q} := 3|E(H_{p, q}^{\times 2})| + |E(H_{p, q}^{\times 3})|.$$
  Therefore every cut $F$ satisfies
  $$\frac{y(\mathrm{cut}_{G(\Phi)}(F))}{y(E(G(\Phi)))} \le \frac{q}{p} - \frac{\varepsilon_0}{D\,C_{p, q}},$$
  which by (1) gives $x(G(\Phi)) \ge \big(\frac{q}{p} - \frac{\varepsilon_0}{D C_{p, q}}\big)^{-1} > \frac{p}{q}$ (with a fixed constant gap $\eta_s > 0$ depending only on $s$, hence $\chi_q(G(\Phi)) \ge s + \delta_s$ for $\delta_s > 0$). $\blacksquare$

**Lemma 3 (Exact Odd-Subdivision Identity).** *Let $G$ be any simple non-edgeless graph and let $L = 2\ell + 1 \ge 1$ be any odd integer. Let $G^{(L)}$ be the graph obtained by replacing each edge $e = uv \in E(G)$ with an internally vertex-disjoint path $P_e = (u = w_0, w_1, \dots, w_L = v)$ of length $L$. Then*
$$1 - \frac{1}{x(G^{(L)})} = \frac{1}{L}\left(1 - \frac{1}{x(G)}\right), \qquad \text{equivalently } x(G^{(L)}) = \frac{L\,x(G)}{(L - 1)\,x(G) + 1}. \tag{15}$$

**Proof.**
- **Upper bound:** Let $(X_1, \dots, X_{n'})$ be an optimal $n'/k'$-cover of $G$ ($x(G) = n'/k'$), with $X_i = \delta_G(S_i)$. For each $i \in [n']$ and each shift $j \in \{0, \dots, L - 1\}$, define a spin $\sigma_{i, j} : V(G^{(L)}) \to \{\pm 1\}$ agreeing with $\mathbf{1}_{S_i} - \mathbf{1}_{V \setminus S_i}$ on $V(G)$, and along each path $P_e = (w_0, \dots, w_L)$:
  - if $e \in X_i$ ($\sigma_{i, j}(w_0) = -\sigma_{i, j}(w_L)$), set $\sigma_{i, j}(w_t) := (-1)^t \sigma_{i, j}(w_0)$ for $0 \le t \le L$ (consistent at $w_L$ since $L$ is odd; cuts all $L$ edges of $P_e$);
  - if $e \notin X_i$ ($\sigma_{i, j}(w_0) = \sigma_{i, j}(w_L)$), set $\sigma_{i, j}(w_t) := (-1)^t \sigma_{i, j}(w_0)$ for $0 \le t \le j$ and $(-1)^{t - 1} \sigma_{i, j}(w_0)$ for $j + 1 \le t \le L$ (consistent at $w_L$ since $L - 1$ is even; cuts all $L - 1$ edges of $P_e$ except $\{w_j, w_{j+1}\}$).
  For any edge $f = \{w_t, w_{t+1}\}$ of $P_e$, if $e$ is covered $k_e \ge k'$ times by $(X_1, \dots, X_{n'})$, then across the $Ln'$ cuts $\delta_{G^{(L)}}(\sigma_{i, j}^{-1}(+1))$, $f$ is covered $L k_e + (L - 1)(n' - k_e) = (L - 1)n' + k_e \ge (L - 1)n' + k'$ times. Hence $x(G^{(L)}) \le \frac{L n'}{(L - 1)n' + k'} = \frac{L\,x(G)}{(L - 1)\,x(G) + 1}$.
- **Lower bound:** By LP duality `(eq:LP2)`, pick dual weights $y^* : E(G) \to \mathbb{R}_{\ge 0}$ with $y^*(E(G)) = x(G)\,\mathrm{MAXCUT}(G, y^*) > 0$. Assign weight $\tilde{y}(f) := y^*(e)$ to every edge $f$ of $P_e$. Then $\tilde{y}(E(G^{(L)})) = L\,y^*(E(G))$. For any cut $C = \delta_{G^{(L)}}(W)$ with restriction $C_G = \delta_G(W \cap V(G))$: since $L$ is odd, on each path $P_e$ the parity of $|C \cap E(P_e)|$ equals $\mathbf{1}_{e \in C_G} \pmod 2$, so $|C \cap E(P_e)| \le L$ if $e \in C_G$ and $|C \cap E(P_e)| \le L - 1$ if $e \notin C_G$. Thus
  $$\tilde{y}(C) \le (L - 1)\,y^*(E(G)) + y^*(C_G) \le (L - 1)\,y^*(E(G)) + \mathrm{MAXCUT}(G, y^*),$$
  and (1) gives $x(G^{(L)}) \ge \frac{L\,y^*(E(G))}{(L - 1)\,y^*(E(G)) + \mathrm{MAXCUT}(G, y^*)} = \frac{L\,x(G)}{(L - 1)\,x(G) + 1}$. $\blacksquare$

**Theorem 3b (All real $s$ near $2$ and an open dense set of irrationals).** *There exists an explicit constant $\delta_0 > 0$ such that $L_s$ is $\mathsf{NP}$-hard for **every real** $s \in (2, 2 + \delta_0)$ (rational and irrational alike), as well as for every real $s$ in the dense subset $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} [r, r + \delta_r)$ (containing the open dense subset $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} (r, r + \delta_r)$) $\subseteq (2, \infty)$.*

**Proof.** The second claim is immediate from Theorem 3a: for any $s \in [r, r + \delta_r)$, any algorithm deciding $L_s$ distinguishes $\chi_q(G) \le r \le s$ from $\chi_q(G) \ge r + \delta_r > s$. For the first claim, apply Theorem 3a at $s = 4$ ($t = 3/2$, $\alpha_1 := 1 - 1/t = 1/3$) to obtain a gap $[\alpha_1, \alpha_2]$ with $\frac{1}{3} = \alpha_1 < \alpha_2 < \frac{1}{2}$ (set $\eta := \alpha_2 - \alpha_1 > 0$). By Lemma 3, for every odd integer $L \ge 1$, the poly-time map $G \mapsto G^{(L)}$ yields $\mathsf{NP}$-hardness of distinguishing $\alpha(G) \le \frac{\alpha_1}{L}$ from $\alpha(G) \ge \frac{\alpha_2}{L}$ (where $\alpha(G) := 1 - 1/x(G)$). Choose the smallest odd integer $L_0 > \frac{2\alpha_1}{\eta} = \frac{2}{3\eta}$; then for every odd $L \ge L_0$, $\frac{\alpha_1}{L} < \frac{\alpha_2}{L + 2}$. Hence for every real $\alpha^* \in (0, \alpha_2 / L_0)$, choosing the largest odd $L \ge L_0$ with $\frac{\alpha_2}{L} > \alpha^*$ yields $\frac{\alpha_1}{L} < \frac{\alpha_2}{L + 2} \le \alpha^* < \frac{\alpha_2}{L}$, proving $\mathsf{NP}$-hardness of deciding $\alpha(G) \le \alpha^*$. Setting $\delta_0 := \frac{2(\alpha_2 / L_0)}{1 - 2(\alpha_2 / L_0)} > 0$ translates $(0, \alpha_2 / L_0)$ to $(2, 2 + \delta_0)$. $\blacksquare$

---

## 8. Mechanical Verification Receipt and Literature Status

### Exact Zero-Float Verifier
Command executed:
```bash
.venv/bin/python -B -W error -u targets/samal-dmtcs2134-conj6.4-cubical-chi/verify.py
```
Exit code: **`0`**. Raw output:
```text
CHECK_1_AST_ZERO_FLOAT_AND_ZERO_DIV_PASS
CHECK_2_LEMMA1_PASS: checked=22075, strict=19000
CHECK_3_LEMMA2_PASS: full_spectra_H64_H86_H108_H106 + exhaustive_H54_dictators + tensors_m123
CHECK_4_THEOREM1_PASS: gadget_6cl_exact, G(Phi_YES)=63520v (hom_verified, bv_edges=921600), G(Phi_NO)=123040v
CHECK_5_PRIMAL_DUAL_AND_SUBDIVISION_PASS: K3, K4, C5, K3^(3), K3^(5), C5^(3)
CHECK_6_THEOREM2_RATIONAL_MAP_PASS: checked=367 coprime rationals in (2, 10)
ALL_SAMAL_CONJ64_AUDIT1_CHECKS_PASSED
```

### Literature & Novelty Gate Note
- Checked `watch/` snapshots via `.venv/bin/python tools/novelty_grep.py "dmtcs.2134" "cubical chromatic" "0911.2589" "fractional covering by cuts"` (`0` matches across `1224` files) and live web search across arXiv, DMTCS/HAL, and Waterloo repositories (`0` prior proofs or refutations of Conjecture 6.4 found).
- **Pending citation enumeration:** The `7` `2025–2026` OpenAlex citers of `W1561066694` (`doi:10.46298/dmtcs.2134` / `arXiv:0911.2589v3`, `cbc = 13`, `counts_by_year = {2026: 6, 2025: 1, ...}`; `CR = 0`, `OCv2 = 0`, `S2 = 429`) remain pending enumeration after the `2026-12-31T04:40Z` OpenAlex API quota reset.
