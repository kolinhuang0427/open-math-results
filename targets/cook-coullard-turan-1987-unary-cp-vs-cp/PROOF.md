# Quasipolynomial Simulation of Low-Weight Stabbing Planes by Unary Cutting Planes and Depth-Stratified Collapse of Binary Cutting Planes

**Target:** [`targets/cook-coullard-turan-1987-unary-cp-vs-cp/TARGET.md`](TARGET.md)  
**Primary Sources:** Cook–Coullard–Turán (*Discrete Appl. Math.* 18, 1987); Buss–Clote (*Arch. Math. Logic* 35, 1996); Bonet–Pitassi–Raz (*J. Symbolic Logic* 62(3), 1997); Fleming–Göös–Impagliazzo–Pitassi–Robere–Tan–Wigderson (*CCC 2021* / *Theory of Computing* 22(2), 2026; `arXiv:2102.05019v2`); Dadush–Tiwari (*CCC 2020*; `arXiv:2006.04124v1`); de Rezende–Meir–Nordström–Pitassi–Robere–Vinyals (*FOCS 2020*; `arXiv:2001.02144v1`).

---

## Executive Summary of Unconditionally Proved Results

We develop a self-contained coefficient-compression framework for syntactic Cutting Planes on Boolean CNF formulas — combining **Early-Stop Buss–Clote Unary Farkas Refutation** (Lemma 2) with **Binary-Averaging Multiplier Compression** (Lemma 3) and **Low-Weight Syntactic Face-Lifting** (Lemma 4) — and establish two main unconditional theorems together with an exact Chvátal-rank sharpness result:

1. **Theorem 1 (Quasipolynomial Simulation of $\mathrm{SP}^*$ by Unary Cutting Planes $\mathrm{CP}^*$ — Resolves Open Problem 1 of Fleming et al., *CCC 2021* / *ToC 2026*, `arXiv:2102.05019v2` §6):**
   - **Theorem 1A (General $\mathrm{SP} \to \mathrm{CP}^*$ on Boolean CNFs):** Let $F$ be an unsatisfiable CNF on $n \ge 1$ variables admitting a Stabbing Planes ($\mathrm{SP}$) refutation $\pi$ with $s \ge 1$ leaves and all query coefficients bounded in magnitude by $c \ge 1$. Then $F$ admits a syntactic Cutting Planes refutation $\Pi^*$ (using only binary addition and integer division) with
     $$W_{\mathrm{var}}(\Pi^*) \;\le\; 3(n+1)c \cdot (5nc)^{\lfloor \log_2 s \rfloor} \;\le\; (6nc)^{\lfloor \log_2 s \rfloor + 1}, \qquad W_{\mathrm{const}}(\Pi^*) \;\le\; 3n \cdot W_{\mathrm{var}}(\Pi^*),$$
     $$L(\Pi^*) \;\le\; (2s-1) \cdot 11 n^2 \lceil \log_2(2nc) \rceil \cdot \prod_{j=0}^{\lfloor \log_2 s \rfloor - 1} \Bigl(20 n^2 c \cdot (6nc)^{j+1} \lceil \log_2\bigl(4n(6nc)^{j+1}\bigr) \rceil + 1\Bigr) \;=\; s \cdot (2nc)^{O(\log^2 s + 1)},$$
     and total unary proof size $S_{\mathrm{unary}}(\Pi^*) \le (n+2) L(\Pi^*) \max\bigl(W_{\mathrm{var}}(\Pi^*), W_{\mathrm{const}}(\Pi^*)\bigr) = s \cdot (2nc)^{O(\log^2 s + 1)}$.
     In particular, **low-weight Stabbing Planes ($\mathrm{SP}^*$, coefficients $n^{\log^{O(1)} n}$) is quasipolynomially simulated by Unary Cutting Planes ($\mathrm{CP}^*$)**, so $\mathrm{CP}^* \equiv_{\mathrm{qp}} \mathrm{SP}^*$: the exponential coefficient blowup from Schrijver's Lemma in Fleming et al. (`arXiv:2102.05019v2`) is completely eliminated.
   - **Theorem 1B (Cube-Facelike $\mathrm{SP}$ Sharpening & Finite-Field Linear Systems / Tseitin in Unary $\mathrm{CP}^*$):** When $\pi$ is Cube-Facelike with face-branching depth $d_{\mathrm{face}}$, the exponent $\lfloor \log_2 s \rfloor$ drops to $d_{\mathrm{face}}$ and the $2nc$ slab factor disappears: $W_{\mathrm{var}}(\Pi^*) \le (6nc)^{d_{\mathrm{face}}+1}$ and $S_{\mathrm{unary}}(\Pi^*) \le s \cdot (2nc)^{O(d_{\mathrm{face}}^2 + 1)}$. Consequently, **every unsatisfiable system of $m$ width-$d$ linear equations over any prime finite field $\mathbb{F}_p$** admits a Unary $\mathrm{CP}^*$ refutation of quasipolynomial unary size $|F|^{O(\log^2 |F|)}$; for **Tseitin formulas** on $D$-regular graphs with $n = |E|$ edges, the unary $\mathrm{CP}^*$ refutation has max variable coefficient $(12n)^{\lceil \log_2 |V| \rceil + D + 2} = n^{O(\log n + D)}$ and unary size $n^{O((\log n + D)^2)}$ ($n^{O(\log^2 n)}$ for $D = O(1)$). This rules out Tseitin and $\mathrm{SP}^*$ serialization as exponential separators of $\mathrm{CP}$ from $\mathrm{CP}^*$.
   - **Corollary 1.3 (Monotone *Boolean* Quasi-Feasible Interpolation & Universal-Order $\mathrm{OBDD}(\land,\mathrm{weakening})$ Simulation for $\mathrm{SP}^*$):** Combining Theorem 1A with Bonet–Pitassi–Raz (*JSL* 1997, Theorem 2) and Atserias–Kolaitis–Vardi (*LICS* 2004), $\mathrm{SP}^*$ admits quasipolynomial **monotone Boolean** feasible interpolation (strengthening the monotone *real* quasi-feasible interpolation of `2102.05019v2` and `2308.04320`) and is quasipolynomially simulated by $\mathrm{OBDD}_\pi(\land,\mathrm{weakening})$ for every variable ordering $\pi \in S_n$.

2. **Theorem 2 (Unary Elimination of Arbitrary-Divisor Chvátal–Gomory Cuts & Depth-Stratified Collapse of Binary $\mathrm{CP}$ to Unary $\mathrm{CP}^*$ on Boolean CNFs):**
   - **Theorem 2A (Unary Elimination of Rank-1 CG Cuts on $[0,1]^n$):** Let $\mathcal{P}$ be any set of integer linear inequalities on $[0,1]^n$ with $\|a_i\|_\infty \le W_0$, $|b_i| \le n W_0$, and let $a \cdot x \ge \gamma$ be any rank-1 Chvátal–Gomory cut of $\mathcal{P} \cap [0,1]^n$ satisfying $\gamma \ge m(a)$ and $(a, \gamma) \ne (0, 0)$ (with *arbitrarily large* Farkas multipliers and divisor $c$). Setting $W := \max(W_0, \|a\|_\infty) \ge 1$, either $0 \ge 1$ or $a \cdot x \ge \gamma$ has a syntactic $\mathrm{CP}_{\min}$ derivation from $\mathcal{P}$ and box axioms with $W_{\mathrm{var}} \le 30 n^2 W^2$, $W_{\mathrm{const}} \le 90 n^3 W^2$, and length $L = O(n^5 W^2 \log^2(2nW))$, completely independent of $|\mathcal{P}|$ and $c$.
   - **Theorem 2B (Depth-Stratified Collapse of Binary $\mathrm{CP}$ to Unary $\mathrm{CP}^*$):** Let $F$ be an unsatisfiable CNF on $n$ variables admitting a general binary Cutting Planes refutation $\Pi$ of length $L$ and **division-depth** (Chvátal rank of the proof DAG) $d \ge 0$, with *unbounded* integer coefficients and divisors. Putting $N := L + 2n$, $F$ admits a syntactic Unary $\mathrm{CP}^*$ refutation $\Pi^*$ with $W_{\mathrm{var}}(\Pi^*) \le 30 n^2 N^{2d}$, $W_{\mathrm{const}}(\Pi^*) \le 90 n^3 N^{2d}$, length $L(\Pi^*) = O\bigl(L \cdot n^5 N^{2d} (d+1)^2 \log^2(2nN)\bigr)$, and unary size $S_{\mathrm{unary}}(\Pi^*) = (nL)^{O(d+1)}$.
   - **Corollaries 2.1–2.3:** Constant division-depth ($d = O(1)$) binary $\mathrm{CP}$ is **polynomially equivalent** to Unary $\mathrm{CP}^*$; logarithmic division-depth ($d = O(\log L)$) binary $\mathrm{CP}$ is **quasipolynomially simulated** by Unary $\mathrm{CP}^*$. Hence any superpolynomial separation of $\mathrm{CP}$ from $\mathrm{CP}^*$ on Boolean CNFs requires division-depth $d = \omega(1)$ (and any exponential separation $2^{n^\varepsilon}$ requires $d = \Omega(n^\varepsilon / \log n)$), contrasting sharply with the constant-*space* exponential separation of de Rezende et al. (*FOCS* 2020).

3. **Proposition 3 (Exact Chvátal-Rank Optimality of Multiplier Compression):** On the 2D compression polytope $Q_{2B,B} = \{(X,Y) \in \mathbb{R}^2 : X \ge 0,\; Y \ge -B,\; Y + 2B X \ge 0\}$ ($B \ge 1$), the exact Chvátal rank of the compressed facet $Y + B X \ge 0$ is **literally $B$**, witnessed by the explicit protected sequence $q_r = (\tfrac{1}{2}, -B + \tfrac{r}{2}) \in Q_{2B,B}^{(r)}$ ($0 \le r \le B-1$). Thus the $B$ outer rounds of Lemma 3 are Chvátal-rank optimal even against arbitrary-divisor CG cuts.

4. **Honest Scope:** The full unrestricted (arbitrary-depth, arbitrary-weight) polynomial equivalence vs. superpolynomial separation between DAG-like binary $\mathrm{CP}$ and Unary $\mathrm{CP}^*$ on Boolean CNFs remains open; Section 7 isolates both our new **division-depth / $\mathrm{SP}^*$-closure barriers** and the **monotone real vs. monotone Boolean circuit barrier** confronting rectangle-DAG / fixed-cut $\mathrm{OBDD}$ lower bounds.

---

## 1. Preliminaries and Exact Proof-System Definitions

Fix $n \ge 1$ Boolean variables $x = (x_1, \dots, x_n) \in \{0,1\}^n$. An integer linear inequality is written $a \cdot x \ge b$ with $a = (a_1, \dots, a_n) \in \mathbb{Z}^n$ and $b \in \mathbb{Z}$. We define:
$$\|a\|_\infty := \max_{u \in [n]} |a_u|, \qquad \|a\|_1 := \sum_{u=1}^n |a_u|,$$
$$m(a) := \min_{x \in [0,1]^n} (a \cdot x) = \sum_{u : a_u < 0} a_u \le 0, \qquad M(a) := \max_{x \in [0,1]^n} (a \cdot x) = \sum_{u : a_u > 0} a_u \ge 0.$$
Observe that $M(a) - m(a) = \|a\|_1 \le n \|a\|_\infty$ and $-n\|a\|_\infty \le m(a) \le 0 \le M(a) \le n\|a\|_\infty$.

### 1.1 CNF Translation and Syntactic Cutting Planes ($\mathrm{CP}$, $\mathrm{CP}_{\min}$, $\mathrm{CP}^*$)

A clause $C = \bigvee_{u \in P} x_u \vee \bigvee_{u \in N} \neg x_u$ ($P, N \subseteq [n]$ disjoint) translates to the linear inequality
$$\sum_{u \in P} x_u - \sum_{u \in N} x_u \;\ge\; 1 - |N|,$$
whose coefficient vector $a$ satisfies $\|a\|_\infty \le 1$ and $m(a) = -|N| < 1 - |N| \le |P| = M(a)$ whenever $C$ is nonempty, so $|1 - |N|| \le n$. The **Boolean box axioms** are $\mathcal{B}_n := \{x_u \ge 0,\; -x_u \ge -1 : u \in [n]\}$.

- **General Binary Cutting Planes ($\mathrm{CP}$):** Given a set of premise inequalities $\mathcal{P}$, a $\mathrm{CP}$ derivation is a sequence of integer linear inequalities $L_1, \dots, L_L$ where each $L_i$ is either in $\mathcal{P} \cup \mathcal{B}_n$ or is obtained from earlier lines by:
  1. *(Linear Combination)* From $a_1 \cdot x \ge b_1$, $a_2 \cdot x \ge b_2$ and $\alpha_1, \alpha_2 \in \mathbb{Z}_{\ge 0}$, derive $(\alpha_1 a_1 + \alpha_2 a_2) \cdot x \ge \alpha_1 b_1 + \alpha_2 b_2$.
  2. *(Division with Rounding)* From $a \cdot x \ge b$ and an integer $k \ge 1$ such that $k \mid a_u$ for all $u \in [n]$, derive $(a/k) \cdot x \ge \lceil b/k \rceil$.
  A $\mathrm{CP}$ derivation is a **refutation** if $L_L$ is $0 \cdot x \ge 1$.
  The **division-depth** of a $\mathrm{CP}$ proof DAG is the maximum number of Division rule applications along any directed path from an initial line in $\mathcal{P} \cup \mathcal{B}_n$ to the final line.

- **Minimal Syntactic Cutting Planes ($\mathrm{CP}_{\min}$):** All proofs *constructed* by our theorems lie in the strictly weaker fragment $\mathrm{CP}_{\min} \subseteq \mathrm{CP}$ whose ONLY inference rules are:
  1. *(Binary Addition)* From $a_1 \cdot x \ge b_1$ and $a_2 \cdot x \ge b_2$, derive $(a_1 + a_2) \cdot x \ge b_1 + b_2$ (i.e. $\alpha_1 = \alpha_2 = 1$).
  2. *(Nontrivial Integer Division)* From $a \cdot x \ge b$ and $k \ge 2$ with $k \mid a_u$ for all $u \in [n]$ — where either $a \ne 0$, or ($a = 0$ and $b \ge 2$ and $k = b$) — derive $(a/k) \cdot x \ge \lceil b/k \rceil$.
  In particular, our constructed proofs never multiply by $0$, never write $0 \cdot x \ge 0$, and never apply division to $0 \cdot x \ge -1$.

- **Proof Complexity Measures and Unary Cutting Planes ($\mathrm{CP}^*$):** For any syntactic $\mathrm{CP}$ proof $\Pi = (L_1, \dots, L_L)$ with $L_i : a^{(i)} \cdot x \ge b^{(i)}$:
  $$L(\Pi) := L, \qquad W_{\mathrm{var}}(\Pi) := \max_{i \in [L]} \|a^{(i)}\|_\infty, \qquad W_{\mathrm{const}}(\Pi) := \max_{i \in [L]} |b^{(i)}|,$$
  $$S_{\mathrm{unary}}(\Pi) := \sum_{i=1}^L \Bigl(1 + |b^{(i)}| + \|a^{(i)}\|_1\Bigr) \;\le\; L(\Pi) \cdot \Bigl(1 + W_{\mathrm{const}}(\Pi) + n W_{\mathrm{var}}(\Pi)\Bigr).$$
  Under the standard unary encoding of Cutting Planes ($\mathrm{CP}^*$; Cook–Coullard–Turán 1987, Buss–Clote 1996, de Rezende et al. 2020, Hirsch–Sluch 2026), the size of a proof is $S_{\mathrm{unary}}(\Pi)$ (equivalently, coefficients are polynomially bounded in proof length and $n$). Note that when $W_{\mathrm{const}}(\Pi) \le \mathrm{poly}(n) W_{\mathrm{var}}(\Pi)$, we have $S_{\mathrm{unary}}(\Pi) \le (n+2) L(\Pi) \max(W_{\mathrm{var}}(\Pi), W_{\mathrm{const}}(\Pi))$.

### 1.2 Stabbing Planes ($\mathrm{SP}$ and $\mathrm{SP}^*$)

Following Beame et al. (*ITCS* 2018) and Fleming et al. (`arXiv:2102.05019v2`), a **Stabbing Planes ($\mathrm{SP}$) refutation** of a set of inequalities $\mathcal{P}$ on $[0,1]^n$ is a rooted binary tree $T$ where:
- Each internal node $u$ is labeled by an integer query $(a_u \cdot x \le b_u,\; a_u \cdot x \ge b_u + 1)$ with $a_u \in \mathbb{Z}^n$, $b_u \in \mathbb{Z}$; its left outgoing edge carries $-a_u \cdot x \ge -b_u$ and its right outgoing edge carries $a_u \cdot x \ge b_u + 1$.
- For each leaf $\ell$ of $T$, the system consisting of $\mathcal{P} \cup \mathcal{B}_n$ together with all edge inequalities along the root-to-$\ell$ path is **LP-infeasible** (empty over $\mathbb{R}^n$).

The **leaf-size** $s(T)$ is the number of leaves of $T$ (note $T$ has $s(T)-1$ internal nodes and $2s(T)-1$ total nodes). The **maximum query coefficient** is $c(T) := \max_{u \text{ internal}} \|a_u\|_\infty$. In `arXiv:2102.05019v2`, $\mathrm{SP}^*$ denotes Stabbing Planes refutations with quasipolynomially bounded coefficients $c(T) \le n^{\log^{O(1)} n}$.

---

## 2. Core Technical Machinery: Four Exact Lemmas

### Lemma 1 (Binary-Doubling Multiples, Cube-Tautologies, and Cube-Contradictions in $\mathrm{CP}_{\min}$)

Let $n \ge 1$. Suppose a $\mathrm{CP}_{\min}$ proof already contains all $2n$ box axioms $\mathcal{B}_n$.

1. *(Binary Doubling)* Given any derived line $L : a \cdot x \ge b$ and any integer $\mu \ge 1$, the line $\mu a \cdot x \ge \mu b$ is derivable from $L$ using only binary addition in at most $2 \lfloor \log_2 \mu \rfloor$ added lines, with every added line of the form $r a \cdot x \ge r b$ for some $1 \le r \le \mu$ (so variable coefficients $\le \mu \|a\|_\infty$ and RHS $\le \mu |b|$).
2. *(Cube-Tautology Derivation)* For any $a \in \mathbb{Z}^n$ and $b \in \mathbb{Z}$ with $b \le m(a)$ and $(a, b) \ne (0, 0)$:
   - If $b = m(a)$ (so $a \ne 0$), $a \cdot x \ge m(a)$ is derivable from $\mathcal{B}_n$ via binary addition in at most $n \cdot (2 \lfloor \log_2 \max(1, \|a\|_\infty) \rfloor + 1)$ added lines, with all variable coefficients $\le \|a\|_\infty$ and all RHS in $[m(a), 0]$.
   - If $b < m(a)$, $a \cdot x \ge b$ is derivable from $\mathcal{B}_n$ via binary addition in at most $n \cdot (2 \lfloor \log_2 \max(1, \|a\|_\infty) \rfloor + 1) + 2 \lfloor \log_2(m(a) - b) \rfloor + 2$ added lines, with all variable coefficients $\le \max(1, \|a\|_\infty)$ and all RHS in $[b, 0]$. In particular, when $a = 0$ and $b < 0$, at most $2 \lfloor \log_2(-b) \rfloor + 1$ lines are added, with all variable coefficients equal to $0$ and all RHS in $[b, -1]$.
3. *(Cube-Contradiction Termination)* Given any derived line $e \cdot x \ge f$ with $f > M(e)$ (so $K := f - M(e) \ge 1$), the contradiction $0 \cdot x \ge 1$ is derivable from $e \cdot x \ge f$ and $\mathcal{B}_n$ in at most $n \cdot (2 \lfloor \log_2 \max(1, \|e\|_\infty) \rfloor + 1) + 1$ added lines, with all variable coefficients $\le \|e\|_\infty$ and all RHS in $[1, f]$ on the running lines (and in $[-\|e\|_\infty, 0]$ on the auxiliary box-multiple lines).

*Proof.*
1. Write $\mu = \sum_{j=0}^t \mu_j 2^j$ with $\mu_j \in \{0,1\}$, $t = \lfloor \log_2 \mu \rfloor$, and $\mu_t = 1$. Repeatedly double $L \mapsto 2L \mapsto \dots \mapsto 2^t L$ ($t$ additions) and accumulate $\sum_{j : \mu_j = 1} 2^j L$ (at most $t$ additions). Every partial sum equals $r L$ with $1 \le r \le \mu$.
2. For each $u \in [n]$ with $a_u > 0$, derive $a_u x_u \ge 0$ from $x_u \ge 0$ via Part 1 ($\le 2\lfloor \log_2 a_u \rfloor$ lines); for $a_u < 0$, derive $a_u x_u \ge a_u$ from $-x_u \ge -1$ via Part 1 ($\le 2\lfloor \log_2 |a_u| \rfloor$ lines). Sum the nonzero coordinate lines left-to-right (at most $n - 1$ additions; if $a \ne 0$, the total is at most $\sum_{a_u \ne 0} 2\lfloor \log_2 |a_u| \rfloor + (n - 1) \le n(2\lfloor \log_2 \max(1, \|a\|_\infty) \rfloor + 1)$ lines). The resulting line is $a \cdot x \ge \sum_{a_u < 0} a_u = m(a)$, and each partial sum has variable coefficients bounded by $\|a\|_\infty$ and RHS in $[m(a), 0]$. If $b < m(a)$, derive $0 \cdot x \ge -1$ as $(x_1 \ge 0) + (-x_1 \ge -1)$ ($1$ line), form $(m(a)-b) \cdot (0 \cdot x \ge -1)$ via Part 1 ($\le 2\lfloor \log_2(m(a)-b) \rfloor$ lines, all variable coefficients $0$ and RHS in $[b - m(a), -1]$), and add it to $a \cdot x \ge m(a)$ ($1$ line) — or take it directly if $a = 0$, using at most $2\lfloor \log_2(-b) \rfloor + 1$ lines in total.
3. For each $u \in [n]$ with $e_u > 0$, derive $-e_u x_u \ge -e_u$ from $-x_u \ge -1$ (auxiliary lines $-r x_u \ge -r$ with RHS in $[-\|e\|_\infty, -1]$) and add it to the running line; for $e_u < 0$, derive $(-e_u) x_u \ge 0$ from $x_u \ge 0$ (auxiliary lines with RHS $0$) and add it. Each coordinate $u$ drops from $e_u$ to $0$, and the RHS of the running line drops monotonically from $f$ to $f - \sum_{e_u > 0} e_u = f - M(e) = K \ge 1$. Total additions: at most $\sum_{e_u \ne 0} (2\lfloor \log_2 |e_u| \rfloor + 1) \le n(2\lfloor \log_2 \max(1, \|e\|_\infty) \rfloor + 1)$. If $K \ge 2$, apply one division by $K$ to $0 \cdot x \ge K$ to obtain $0 \cdot x \ge 1$. $\square$

---

### Lemma 2 (Early-Stop Buss–Clote Unary Farkas Refutation on $[0,1]^n$)

Let $n \ge 1$ and $C \ge 1$, and let $\mathcal{P} = \{E_1, \dots, E_m\}$ be a finite set of integer linear inequalities $a^{(i)} \cdot x \ge b^{(i)}$ satisfying $\|a^{(i)}\|_\infty \le C$ and $|b^{(i)}| \le n C$ for all $i \in [m]$. Suppose $\mathcal{P} \cup \mathcal{B}_n$ is LP-infeasible (i.e., has no solution $x \in \mathbb{R}^n$). Then $\mathcal{P}$ admits a syntactic $\mathrm{CP}_{\min}$ refutation $\Pi_{\mathrm{Farkas}}$ satisfying:
$$W_{\mathrm{var}}(\Pi_{\mathrm{Farkas}}) \;\le\; 3(n+1)C, \qquad W_{\mathrm{const}}(\Pi_{\mathrm{Farkas}}) \;\le\; 7n(n+1)C,$$
$$L(\Pi_{\mathrm{Farkas}}) \;\le\; 11 n^2 \lceil \log_2(2nC) \rceil.$$
In particular, $W_{\mathrm{const}}(\Pi_{\mathrm{Farkas}}) \le 3n \cdot W_{\mathrm{var}}(\Pi_{\mathrm{Farkas}})$, and all bounds are completely independent of $m = |\mathcal{P}|$ and of the magnitude of the Farkas multipliers.

*Proof.*
Let $\mathcal{S} := \mathcal{P} \cup \mathcal{B}_n$. Every inequality $a \cdot x \ge b$ in $\mathcal{S}$ satisfies $\|a\|_\infty \le C$ and $|b| \le n C$ (for box axioms, $\|a\|_\infty = 1 \le C$ and $|b| \le 1 \le n C$).

**Step 1 (Carathéodory–Cramer Farkas certificate).**
Since $\mathcal{S}$ is infeasible over $\mathbb{R}^n$, Farkas' Lemma yields a nonnegative combination of rows $(a, b) \in \mathbb{Z}^{n+1}$ of $\mathcal{S}$ equal to $e_{n+1} = (0, \dots, 0, 1)^T \in \mathbb{R}^{n+1}$. By Carathéodory's Conic Theorem in $\mathbb{R}^{n+1}$, there exist $r \le n+1$ linearly independent inequalities $F_1, \dots, F_r \in \mathcal{S}$ ($F_k : a_k \cdot x \ge b_k$) and strictly positive rationals $y_1, \dots, y_r > 0$ such that
$$\sum_{k=1}^r y_k a_k = 0 \in \mathbb{R}^n, \qquad \sum_{k=1}^r y_k b_k = 1.$$
Let $M \in \mathbb{Z}^{(n+1) \times r}$ have columns $(a_1, b_1)^T, \dots, (a_r, b_r)^T$. Since $M$ has full column rank $r$, select $r$ linearly independent rows $R \subseteq [n+1]$ of $M$ to form an invertible submatrix $M_0 \in \mathbb{Z}^{r \times r}$. Note that row $n+1$ must lie in $R$ (otherwise $M_0 y = 0$, contradicting $y \ne 0$). Setting $K := |\det(M_0)| \in \mathbb{Z}_{>0}$, Cramer's rule gives $c_k := K y_k = |\det(M_0^{(k)})| \in \mathbb{Z}_{>0}$, where $M_0^{(k)}$ is obtained from $M_0$ by replacing column $k$ with the standard basis vector corresponding to row $n+1$. Expanding along column $k$, $c_k$ is the absolute determinant of an $(r-1) \times (r-1)$ matrix whose entries are *solely variable coefficients* $a_{j,u}$ (bounded in magnitude by $C$). By Hadamard's inequality (vacuously $c_1 = 1$ when $r = 1$):
$$1 \;\le\; c_k \;\le\; \bigl(\sqrt{r-1} \cdot C\bigr)^{r-1} \;\le\; \bigl(\sqrt{n}\, C\bigr)^n \;=\; n^{n/2} C^n \qquad (k = 1, \dots, r).$$
Moreover, $\sum_{k=1}^r c_k a_k = 0$ and $\sum_{k=1}^r c_k b_k = K \ge 1$. Let $J := \lfloor \log_2(\max_{k \in [r]} c_k) \rfloor + 1$. Since $\max_k c_k \le (n C)^n$,
$$J \;\le\; \lfloor n \log_2(n C) \rfloor + 1 \;\le\; n \log_2(n C) + n \;=\; n \log_2(2 n C) \;\le\; n \lceil \log_2(2 n C) \rceil.$$

**Step 2 (Binary-shifted partial sums with early stopping).**
For $j = J, J-1, \dots, 0$, define the integer inequality $G_j : \alpha^{(j)} \cdot x \ge \beta^{(j)}$ by
$$\alpha^{(j)} := \sum_{k=1}^r \left\lfloor \frac{c_k}{2^j} \right\rfloor a_k, \qquad \beta^{(j)} := \sum_{k=1}^r \left\lfloor \frac{c_k}{2^j} \right\rfloor b_k.$$
Write $\lfloor c_k / 2^j \rfloor = \frac{c_k}{2^j} - \delta_{k,j}$ with $\delta_{k,j} \in [0, 1)$. Using $\sum_{k=1}^r c_k a_k = 0$ and $\sum_{k=1}^r c_k b_k = K$:
$$\alpha^{(j)} = -\sum_{k=1}^r \delta_{k,j} a_k \implies \|\alpha^{(j)}\|_\infty \;\le\; \sum_{k=1}^r \|a_k\|_\infty \;\le\; r C \;\le\; (n+1)C,$$
$$\beta^{(j)} = \frac{K}{2^j} - \sum_{k=1}^r \delta_{k,j} b_k \implies \left|\beta^{(j)} - \frac{K}{2^j}\right| \;\le\; \sum_{k=1}^r |b_k| \;\le\; r n C \;\le\; n(n+1)C.$$

Let $j^* \in \{0, 1, \dots, J\}$ be the **largest** index $j$ such that $\beta^{(j)} > M(\alpha^{(j)})$.
- *Existence and $j^* < J$:* At $j = J$, $\lfloor c_k / 2^J \rfloor = 0$ for all $k$, so $\alpha^{(J)} = 0$, $\beta^{(J)} = 0 = M(0)$. At $j = 0$, $\alpha^{(0)} = 0$ and $\beta^{(0)} = K \ge 1 > M(0)$. Thus $0 \le j^* \le J - 1$.
- *Crucial early-stop bound on $K / 2^{j^*}$:* Because $j^* + 1 \le J$ does not satisfy the stopping condition, $\beta^{(j^*+1)} \le M(\alpha^{(j^*+1)}) \le n \|\alpha^{(j^*+1)}\|_\infty \le n(n+1)C$. Combining this with $\beta^{(j^*+1)} \ge \frac{K}{2^{j^*+1}} - n(n+1)C$ gives
$$\frac{K}{2^{j^*+1}} \;\le\; 2n(n+1)C \qquad \Longrightarrow \qquad \frac{K}{2^{j^*}} \;\le\; 4n(n+1)C.$$
Consequently, for EVERY $j \in \{j^*+1, \dots, J\}$ we have $0 < \frac{K}{2^j} \le 2n(n+1)C$ and hence $|\beta^{(j)}| \le 3n(n+1)C$, while at $j = j^*$ we have $0 < \beta^{(j^*)} \le 5n(n+1)C$.

**Step 3 (Syntactic $\mathrm{CP}_{\min}$ derivation and exact bounds).**
Initialize the proof with the $2n$ box axioms $\mathcal{B}_n$ and the premises among $\{F_1, \dots, F_r\} \cap \mathcal{P}$ (at most $3n + 1$ initial lines). Maintain the current line $G_{j+1}$ (initially virtual empty at $j+1 = J$). For $j = J-1, J-2, \dots, j^*$:
1. Double $G_{j+1}$ via one binary addition $G_{j+1} + G_{j+1}$ (skip if virtual empty).
2. For each $k = 1, \dots, r$ whose $j$-th binary bit $\lfloor c_k / 2^j \rfloor \bmod 2$ equals $1$, add $F_k$.

Since $\lfloor c_k / 2^j \rfloor = 2 \lfloor c_k / 2^{j+1} \rfloor + (\lfloor c_k / 2^j \rfloor \bmod 2)$, this derives $G_j$ in at most $r + 1 \le n + 2$ additions. During step $j \ge j^*$, every intermediate partial sum equals $2 G_{j+1} + \sum_{k \in S} F_k$ ($S \subseteq [r]$), so:
- Variable coefficients have magnitude at most $2 \|\alpha^{(j+1)}\|_\infty + \sum_{k=1}^r \|a_k\|_\infty \le 2(n+1)C + (n+1)C = 3(n+1)C$.
- Constant terms have magnitude at most $2 |\beta^{(j+1)}| + \sum_{k=1}^r |b_k| \le 6n(n+1)C + n(n+1)C = 7n(n+1)C$.

Upon reaching $G_{j^*}$, we have $\beta^{(j^*)} > M(\alpha^{(j^*)})$ with $\|\alpha^{(j^*)}\|_\infty \le (n+1)C$ and $0 < \beta^{(j^*)} \le 5n(n+1)C$. Apply Lemma 1(3) to $G_{j^*}$ to derive $0 \cdot x \ge 1$ in at most $n(2 \lfloor \log_2((n+1)C) \rfloor + 1) + 1 \le 2n \lceil \log_2(2nC) \rceil + n + 1$ lines, keeping all variable coefficients $\le (n+1)C$ and all RHS $\le 5n(n+1)C$.

Summing all lines gives
$$L(\Pi_{\mathrm{Farkas}}) \;\le\; (3n+1) + (n+2) J + 2n \lceil \log_2(2nC) \rceil + n + 1 \;\le\; (n^2 + 4n) \lceil \log_2(2nC) \rceil + 4n + 2.$$
Since $\lceil \log_2(2nC) \rceil \ge 1$ and $n^2 + 8n + 2 \le 11 n^2$ for every $n \ge 1$ (as $10n^2 - 8n - 2 = 2(n-1)(5n+1) \ge 0$), we conclude $L(\Pi_{\mathrm{Farkas}}) \le 11 n^2 \lceil \log_2(2nC) \rceil$. Finally, $7n(n+1)C \le 9n(n+1)C = 3n \cdot 3(n+1)C$. $\square$

---

### Lemma 3 (Binary-Averaging Multiplier Compression)

Let $n \ge 1$, $e, a \in \mathbb{Z}^n$, $f, \beta \in \mathbb{Z}$, and $M \in \mathbb{Z}_{\ge 0}$ satisfy $m(e) \le f \le M(e)$, $\|a\|_\infty \le c$ ($c \ge 1$), $|\beta| \le n c$, and $\beta \ge m(a)$. Set $B := f - m(e) \in \{0, 1, \dots, \|e\|_1\}$. Suppose a $\mathrm{CP}_{\min}$ proof already contains $\mathcal{B}_n$, the face-bounding inequality $F : a \cdot x \ge \beta$, and the shifted inequality
$$H_{\mathrm{hi}} : \quad (e + M a) \cdot x \;\ge\; f + M \beta$$
(represented by the virtual empty line $(0,0)$ if $e + M a = 0$ and $f + M \beta = 0$). Then from $F$, $H_{\mathrm{hi}}$, and $\mathcal{B}_n$ in $\mathrm{CP}_{\min}$ — using only binary addition, division by $2$ on nonzero even vectors, and at most one final zero-vector division $0 \cdot x \ge R \vdash 0 \cdot x \ge 1$ ($R \ge 2$) if early contradiction fires — we can derive **either** the contradiction $0 \cdot x \ge 1$ **or** $(e + M' a) \cdot x \ge f + M' \beta$ (represented by the virtual empty line $(0,0)$ if $e + M' a = 0$ and $f + M' \beta = 0$) for some integer $M' \in \{0, 1, \dots, \min(M, B)\}$, such that:
1. If $M \le B$, $0$ lines are added ($M' = M$).
2. If $M > B = 0$, $M' = 0$ and at most $n(2 \lfloor \log_2 \max(1, \|e\|_\infty) \rfloor + 1)$ lines are added (if $(e, f) = (0, 0)$, $0$ lines are added as the virtual identity).
3. If $M > B \ge 1$, at most
   $$n\bigl(2 \lfloor \log_2 \max(1, \|e\|_\infty) \rfloor + 1\bigr) + B \Bigl(3 \lceil \log_2 M \rceil + 2 \lceil \log_2(n \|e\|_\infty) \rceil\Bigr)$$
   lines are added, and every added line satisfies
   $$\text{max variable coeff} \;\le\; 2 \|e\|_\infty + (M + B) c, \qquad \text{max constant term} \;\le\; 4 n \|e\|_\infty + (M + B) n c.$$

*Proof.*
If $M \le B$, take $M' = M$ with $0$ added lines. If $M > B = 0$, then $f = m(e)$; if $(e, f) \ne (0, 0)$, Lemma 1(2) derives $e \cdot x \ge f$ directly from $\mathcal{B}_n$ with $M' = 0$ (and if $(e,f)=(0,0)$, $M'=0$ is the virtual empty line).

Now assume $M > B \ge 1$. Note that $B \ge 1$ together with $f \le M(e)$ implies $m(e) < M(e)$, so $e \ne 0$ and $\|e\|_\infty \ge 1$. Moreover, $H_{\mathrm{hi}}$ cannot be the virtual empty line $(0,0)$: if $e + M a = 0$ and $f + M \beta = 0$, then $m(e) = m(-M a) = -M M(a)$ and $B = f - m(e) = M(M(a) - \beta)$, forcing the integer $M(a) - \beta$ to be $\ge 1$ (since $B \ge 1$ and $M \ge 1$) and hence $B \ge M$, contradicting $M > B$. Because $e \ne 0$, the equation $e + m a = 0$ has **at most one** integer solution $m = m^* \in \mathbb{Z}_{>0}$ (and if it exists, then $a \ne 0$, $m(e) = -m^* M(a)$, and $m^* \|a\|_1 = \|e\|_1$).

By Lemma 1(2), derive
$$A_0 : \quad e \cdot x \;\ge\; m(e) = f - B$$
in at most $n(2\lfloor \log_2 \|e\|_\infty \rfloor + 1)$ lines (variable coeffs $\le \|e\|_\infty$, RHS in $[-n\|e\|_\infty, 0]$).

We iteratively maintain, for $k = 0, 1, \dots$, a derived line (or virtual empty line $(0,0)$ if both sides vanish)
$$A_k : \quad (e + k a) \cdot x \;\ge\; f + k \beta - t_k, \qquad \text{with } t_k \in \mathbb{Z},\;\; 0 \le t_k \le B - k.$$
(Adding a virtual empty line $(0,0)$ to a real line $H$ yields $H$ in $0$ lines; adding two virtual empty lines yields virtual $(0,0)$.) Initially $k = 0$ and $t_0 = B$. While $t_k \ge 1$: note $k \le B - t_k \le B - 1 < M - 1$, so $d_0 := M - k \ge 2$ and $p_k := \lceil \log_2(M - k) \rceil \in \{1, \dots, \lceil \log_2 M \rceil\}$.
Set $Q_0 := H_{\mathrm{hi}}$, which has multiplier $m_0 = M$ and gap $g_0 = 0$. For $r = 1, \dots, p_k$, given
$$Q_{r-1} : \quad (e + m_{r-1} a) \cdot x \;\ge\; f + m_{r-1} \beta - g_{r-1}$$
(virtual $(0,0)$ if both sides vanish) with $m_{r-1} - k = \lceil (M - k)/2^{r-1} \rceil$ and $0 \le g_{r-1} \le t_k - 1$:
- Since $r \le p_k = \lceil \log_2(M - k) \rceil$, we have $M - k > 2^{r-1}$, hence $m_{r-1} \ge k + 2$.
- Let $\delta := (m_{r-1} + k) \bmod 2 \in \{0, 1\}$, and define the target multiplier, gap, and pre-division RHS
  $$m_r := \frac{m_{r-1} + k + \delta}{2} = \left\lceil \frac{m_{r-1} + k}{2} \right\rceil, \qquad g_r := \left\lfloor \frac{g_{r-1} + t_k}{2} \right\rfloor, \qquad R_r := 2(f + m_r \beta) - (g_{r-1} + t_k).$$
  Note $k < m_r < m_{r-1}$ (as $m_{r-1} \ge k + 2$), and by the exact integer identity $\lceil -N/2 \rceil = -\lfloor N/2 \rfloor$ we have $\lceil R_r / 2 \rceil = f + m_r \beta - g_r$.
- **Case A ($e + m_r a \ne 0$):**
  Form $S_r := Q_{r-1} + A_k + \delta F$ (at most $2$ binary additions; note that if either $Q_{r-1}$ or $A_k$ is virtual $(0,0)$, its vector and RHS both equal $0$, so skipping it produces the exact same inequality in fewer additions):
  $$S_r : \quad 2(e + m_r a) \cdot x \;\ge\; R_r.$$
  Because $2(e + m_r a) \ne 0$ and every coordinate is even, apply $\mathrm{CP}_{\min}$ Division by $2$ to $S_r$ ($1$ line) to derive
  $$Q_r : \quad (e + m_r a) \cdot x \;\ge\; f + m_r \beta - g_r$$
  (at most $3$ added lines in total).
- **Case B ($e + m_r a = 0$):**
  Since $k < m_r < m_{r-1}$ and $e + m a = 0$ has at most one solution $m^*$, neither $Q_{r-1}$ nor $A_k$ has zero vector (hence neither is virtual $(0,0)$), and Case B occurs at most **once** per outer round $k$. Split into all four regimes of $R_r$:
  1. *$R_r = 1$:* Form $S_r := Q_{r-1} + A_k + \delta F$ ($\le 2$ additions). Since $S_r$ is literally $0 \cdot x \ge 1$, return $0 \cdot x \ge 1$ and terminate immediately.
  2. *$R_r \ge 2$:* Form $S_r := Q_{r-1} + A_k + \delta F$ ($\le 2$ additions), obtaining $0 \cdot x \ge R_r$, and apply $\mathrm{CP}_{\min}$ Division by $R_r$ ($1$ line, valid since $a = 0$, $b = R_r \ge 2$, and $k = R_r$) to obtain $0 \cdot x \ge 1$; return $0 \cdot x \ge 1$ and terminate immediately.
  3. *$R_r \in \{-1, 0\}$:* Then $f + m_r \beta - g_r = \lceil R_r / 2 \rceil = 0$. Do **not** form $S_r$ and do **not** apply division (avoiding both forbidden $0 \cdot x \ge 0$ and forbidden division of $0 \cdot x \ge -1$); set $Q_r$ to the virtual empty line $(0, 0)$ ($0$ added lines).
  4. *$R_r \le -2$:* Then $d_r := -(f + m_r \beta - g_r) = -\lceil R_r / 2 \rceil \ge 1$. Do **not** form $S_r$ and do **not** divide by $2$; instead derive $Q_r : 0 \cdot x \ge -d_r$ directly from $\mathcal{B}_n$ via Lemma 1(2), which adds at most $2 \lfloor \log_2 d_r \rfloor + 1$ lines with all variable coefficients $0$ and all RHS in $[-d_r, -1]$.
     To bound $d_r$: since $e = -m_r a$, we have $m(e) = -m_r M(a)$ and $m_r \|a\|_1 = \|e\|_1$. Because $g_r \le t_k - 1 \le B - 1 = f - m(e) - 1$ and $\beta \ge m(a)$,
     $$1 \;\le\; d_r \;=\; g_r - f - m_r \beta \;\le\; -m(e) - 1 - m_r \beta \;=\; m_r\bigl(M(a) - \beta\bigr) - 1 \;\le\; m_r \|a\|_1 - 1 \;=\; \|e\|_1 - 1 \;\le\; n \|e\|_\infty - 1.$$
     In particular $n \|e\|_\infty \ge 2$ and $\lfloor \log_2 d_r \rfloor \le \lceil \log_2(n \|e\|_\infty) \rceil - 1$, so Lemma 1(2) adds at most $2 \lceil \log_2(n \|e\|_\infty) \rceil - 1$ lines.

We verify the inner-loop invariants by induction on $r \in \{0, \dots, p_k\}$ (whenever early contradiction has not fired):
- *Multiplier invariant:* $m_r - k = \lceil (M - k) / 2^r \rceil$. Base $r = 0$ is $M - k$. For the step, $m_r - k = \lceil (m_{r-1} + k)/2 \rceil - k = \lceil (m_{r-1} - k)/2 \rceil = \lceil \lceil (M-k)/2^{r-1} \rceil / 2 \rceil = \lceil (M-k)/2^r \rceil$, using the identity $\lceil \lceil u / 2^{r-1} \rceil / 2 \rceil = \lceil u / 2^r \rceil$ for all $u \in \mathbb{Z}$ and $r \ge 1$. At $r = p_k$, since $1 \le M - k \le 2^{p_k}$, we get $m_{p_k} - k = 1$, i.e., $m_{p_k} = k + 1$.
- *Gap invariant:* $0 \le g_r \le t_k - 1$. Base $r = 0$ is $g_0 = 0 \le t_k - 1$ (since $t_k \ge 1$). For the step, $0 \le g_{r-1} \le t_k - 1 \implies 0 \le g_{r-1} + t_k \le 2 t_k - 1 \implies 0 \le g_r = \lfloor (g_{r-1} + t_k)/2 \rfloor \le t_k - 1$.

Set $A_{k+1} := Q_{p_k}$ and $t_{k+1} := g_{p_k} \in \{0, \dots, t_k - 1\} \subseteq \{0, \dots, B - (k+1)\}$. Because $t_k$ strictly decreases at each outer round, unless early contradiction fires first, the loop terminates at some $k = M' \le B$ with $t_{M'} = 0$, outputting $A_{M'} : (e + M' a) \cdot x \ge f + M' \beta$ (virtual $(0,0)$ if both sides vanish).

*Line count and coefficient bounds:* There are at most $B$ outer rounds. Each outer round $k$ runs $p_k \le \lceil \log_2 M \rceil$ inner steps, of which at least $p_k - 1$ are Case A ($\le 3$ lines each) and at most one is Case B ($\le \max(3,\; 2 \lceil \log_2(n \|e\|_\infty) \rceil - 1)$ lines). Hence each outer round adds at most
$$3(p_k - 1) + \max\bigl(3,\; 2 \lceil \log_2(n \|e\|_\infty) \rceil - 1\bigr) \;\le\; 3 \lceil \log_2 M \rceil + 2 \lceil \log_2(n \|e\|_\infty) \rceil$$
lines, giving at most $B\bigl(3 \lceil \log_2 M \rceil + 2 \lceil \log_2(n \|e\|_\infty) \rceil\bigr)$ lines after $A_0$. In every Case A or Case B(1)–(2) step, $k \le B - 1$, $m_{r-1} \le M$, $\delta \le 1$, so $m_{r-1} + k + \delta \le M + B$; since $|f| \le n\|e\|_\infty$, $|\beta| \le nc$, and $0 \le g_{r-1} + t_k \le 2B \le 2n\|e\|_\infty$, every added line has variable coefficients bounded by $2\|e\|_\infty + (M+B)c$ and constant term bounded by $2n\|e\|_\infty + (M+B)nc + 2n\|e\|_\infty = 4n\|e\|_\infty + (M+B)nc$ (and in Case B(4), all variable coefficients are $0$ and all constant terms are bounded by $d_r < n \|e\|_\infty < 4n\|e\|_\infty + (M+B)nc$). $\square$

---

### Lemma 4 (Low-Weight Syntactic Face-Lifting / Deduction Lemma)

Let $n \ge 1$ and $c \ge 1$. Let $\mathcal{P}$ be a finite set of integer linear inequalities on $[0,1]^n$ containing $F : a \cdot x \ge \beta$ with $a \ne 0$, $\|a\|_\infty \le c$, $|\beta| \le n c$, and $\beta \ge m(a)$. Suppose $\Pi_{\mathrm{sub}} = (L_1, \dots, L_{L_{\mathrm{sub}}})$ is a syntactic $\mathrm{CP}_{\min}$ refutation of $\mathcal{P} \cup \{-a \cdot x \ge -\beta\}$ with $W_{\mathrm{var}}(\Pi_{\mathrm{sub}}) \le W_{\mathrm{sub}}$ and $W_{\mathrm{const}}(\Pi_{\mathrm{sub}}) \le 3 n W_{\mathrm{sub}}$ (where $W_{\mathrm{sub}} \ge c \ge 1$).

Then, given any $\mathrm{CP}_{\min}$ proof $\Pi_{\mathrm{target}}$ already containing $\mathcal{B}_n$ and $F$, we can append at most
$$L_{\mathrm{added}} \;\le\; 10 n W_{\mathrm{sub}} \lceil \log_2(4 n W_{\mathrm{sub}}) \rceil \cdot L_{\mathrm{sub}}$$
$\mathrm{CP}_{\min}$ lines (introducing any needed premises from $\mathcal{P}$ on first use) to derive **either** $0 \cdot x \ge 1$ **or** $a \cdot x \ge \beta + 1$, such that every appended line satisfies
$$\text{max variable coeff} \;\le\; 5 n c W_{\mathrm{sub}}, \qquad \text{max constant term} \;\le\; 15 n^2 c W_{\mathrm{sub}} = 3n \cdot (5nc W_{\mathrm{sub}}).$$

*Proof.*
Write each line of $\Pi_{\mathrm{sub}}$ as $L_i : e_i \cdot x \ge f_i$ ($i = 1, \dots, L_{\mathrm{sub}}$). Note that $\|e_i\|_\infty \le W_{\mathrm{sub}}$, $|f_i| \le 3n W_{\mathrm{sub}}$, and $B_i := f_i - m(e_i) \le \|e_i\|_1 \le n W_{\mathrm{sub}}$ whenever $m(e_i) \le f_i \le M(e_i)$.

We process $i = 1, \dots, L_{\mathrm{sub}}$ sequentially, maintaining for each processed line $i$ (before termination) the invariant $f_i \le M(e_i)$, an integer multiplier $M_i \in \{0, 1, \dots, n W_{\mathrm{sub}}\}$, and a derived line (or virtual empty line $(0,0)$ if $e_i + M_i a = 0$ and $f_i + M_i \beta = 0$) in $\Pi_{\mathrm{target}}$ representing
$$L'_i : \quad (e_i + M_i a) \cdot x \;\ge\; f_i + M_i \beta.$$
(When a virtual empty line $(0,0)$ is added to a real line $H$, the sum is $H$ with $0$ added lines; when two virtual empty lines are added, or when two lines sum to $(0, 0)$, we never emit $0 \cdot x \ge 0$ and instead represent the sum by the virtual empty line $(0,0)$ with $0$ added lines.)

**Helper — Early Contradiction Termination:** Whenever a step produces a shifted line $H : (e_i + M a) \cdot x \ge f_i + M \beta$ with $f_i > M(e_i)$ and $0 \le M \le 2 n W_{\mathrm{sub}}$:
1. Cancel every coordinate of $e_i$ as in Lemma 1(3) (adding $e_{i,u}(-x_u \ge -1)$ if $e_{i,u} > 0$, or $(-e_{i,u})(x_u \ge 0)$ if $e_{i,u} < 0$). Each coordinate $u$ moves monotonically from $e_{i,u} + M a_u$ to $M a_u$, so variable coefficients stay $\le W_{\mathrm{sub}} + M c \le (2nc + 1) W_{\mathrm{sub}} \le 3nc W_{\mathrm{sub}}$; the RHS moves monotonically from $f_i + M \beta$ to $K + M \beta$ where $K := f_i - M(e_i) \ge 1$ and $|f_i + M\beta| \le 3n W_{\mathrm{sub}} + 2n^2 c W_{\mathrm{sub}} \le 5n^2 c W_{\mathrm{sub}}$ (and auxiliary box-multiple lines have RHS in $[-W_{\mathrm{sub}}, 0]$). Moreover, no intermediate running line can equal $0 \cdot x \ge 0$: if canceling coordinates $U \subseteq [n]$ yields zero vector, then $a_u = 0$ for $u \in U$ and $e_{i,u} = -M a_u$ for $u \notin U$, so its RHS exceeds $M\beta + \sum_{u \notin U, e_{i,u}>0} e_{i,u} = M(\beta - m(a)) \ge 0$ and is therefore $\ge 1$. The resulting line is $(M a) \cdot x \ge M \beta + K$.
2. If $M = 0$, we have $0 \cdot x \ge K$ ($K \ge 1$); dividing by $K$ (if $K \ge 2$) yields $0 \cdot x \ge 1$ and we terminate.
3. If $M \ge 1$, since $a \ne 0$ we have $M a \ne 0$. If $M \ge 2$, divide $(M a) \cdot x \ge M \beta + K$ by $M$ (valid in $\mathrm{CP}_{\min}$ since $M a \ne 0$ and $M \mid M a_u$ for all $u$), obtaining $a \cdot x \ge \beta + \lceil K / M \rceil \ge \beta + 1$ (if $M = 1$, we already have $a \cdot x \ge \beta + K$). If $\lceil K/M \rceil > 1$, add $(\lceil K/M \rceil - 1) \cdot (0 \cdot x \ge -1)$ via Lemma 1(1) (note $\lceil K/M \rceil \le K \le f_i + n W_{\mathrm{sub}} \le 4n W_{\mathrm{sub}}$) to obtain $a \cdot x \ge \beta + 1$ and terminate.

Now process step $i \in \{1, \dots, L_{\mathrm{sub}}\}$:
- **Case 0 ($f_i \le m(e_i)$, cube-tautological line):** Set $M_i = 0$ and derive $e_i \cdot x \ge f_i$ directly from $\mathcal{B}_n$ via Lemma 1(2) (or virtual $(0,0)$ if $e_i = 0, f_i = 0$). Since $|f_i| \le 3n W_{\mathrm{sub}}$, we have $m(e_i) - f_i \le 4n W_{\mathrm{sub}}$, var coeffs $\le \max(1, W_{\mathrm{sub}}) \le 5nc W_{\mathrm{sub}}$, RHS $\le 3n W_{\mathrm{sub}}$, and $f_i \le m(e_i) \le M(e_i)$.
- **Case 1 (Axiom in $\mathcal{P} \cup \mathcal{B}_n \cup \{-a \cdot x \ge -\beta\}$ with $f_i > m(e_i)$):**
  - If $L_i \in \mathcal{B}_n \cup \{F\}$: already present in $\Pi_{\mathrm{target}}$; take $L'_i = L_i$ with $M_i = 0$ ($0$ added lines).
  - If $L_i \in \mathcal{P} \setminus \{F\}$: emit $L_i$ in $\Pi_{\mathrm{target}}$ if not already present (at most $1$ added line) and take $L'_i = L_i$ with $M_i = 0$.
  - If $L_i$ is $-a \cdot x \ge -\beta$: take $M_i = 1$, for which $(-a + 1\cdot a) \cdot x \ge -\beta + 1\cdot \beta$ is the virtual empty line $(0,0)$ ($0$ added lines; note $M_i = 1 \le n W_{\mathrm{sub}}$ and $-\beta \le -m(a) = M(-a)$ since $\beta \ge m(a)$).
  - If $f_i > M(e_i)$ (e.g., $\mathcal{P}$ contains $0 \cdot x \ge K$ with $K \ge 1$ or a cube-infeasible axiom), invoke **Early Contradiction Termination** on $(L'_i, M_i)$ and stop! Otherwise $f_i \le M(e_i)$ holds for step $i$.
- **Case 2 (Binary Addition $L_i = L_{p_1} + L_{p_2}$ with $f_i > m(e_i)$):**
  Add $L'_{p_1}$ and $L'_{p_2}$ to obtain $H : (e_i + M a) \cdot x \ge f_i + M \beta$ with $M := M_{p_1} + M_{p_2} \le 2n W_{\mathrm{sub}}$.
  - If $f_i > M(e_i)$, invoke Early Contradiction Termination and stop.
  - Otherwise $m(e_i) < f_i \le M(e_i)$, so $1 \le B_i = f_i - m(e_i) \le n W_{\mathrm{sub}}$. Apply Lemma 3 (Binary-Averaging Multiplier Compression) to $H$ with $M \le 2n W_{\mathrm{sub}}$, $B_i \le n W_{\mathrm{sub}}$, and $\beta \ge m(a)$: if Lemma 3 outputs $0 \cdot x \ge 1$, terminate immediately; otherwise it derives $L'_i$ with $M_i \le B_i \le n W_{\mathrm{sub}}$. By Lemma 3, all added lines have:
    $$\text{var coeff} \;\le\; 2 W_{\mathrm{sub}} + (2n W_{\mathrm{sub}} + n W_{\mathrm{sub}}) c \;=\; (3nc + 2) W_{\mathrm{sub}} \;\le\; 5 n c W_{\mathrm{sub}},$$
    $$\text{const term} \;\le\; 4n W_{\mathrm{sub}} + (3n W_{\mathrm{sub}}) nc \;=\; (3n^2 c + 4n) W_{\mathrm{sub}} \;\le\; 7 n^2 c W_{\mathrm{sub}} \;\le\; 15 n^2 c W_{\mathrm{sub}}.$$
- **Case 3 (Division $L_i = \mathrm{div}(L_p, k)$ with $k \ge 2$ and $f_i > m(e_i)$):**
  Since $L_p$ was processed before step $i$ without triggering termination (in any of Cases 0–3), we unconditionally have $f_p \le M(e_p)$. Also $e_i \ne 0$: for if $e_i = 0$ then $e_p = 0$, and $f_i = \lceil f_p / k \rceil > m(0) = 0$ would force $f_p \ge 1 > M(0)$, contradicting $f_p \le M(e_p)$. Because $e_i \ne 0$ and $k \mid e_{p,u} = k e_{i,u}$, we have $2 \le k \le \|e_p\|_\infty \le W_{\mathrm{sub}}$ (in particular $W_{\mathrm{sub}} \ge 2$).
  Let $r := (-M_p) \bmod k \in \{0, 1, \dots, k - 1\}$, $M := (M_p + r)/k \le \frac{(n+1) W_{\mathrm{sub}}}{2} \le n W_{\mathrm{sub}}$, and $K' := f_p + (M_p + r)\beta$ (note $M_p + r \le n W_{\mathrm{sub}} + (W_{\mathrm{sub}} - 1) < (n+1) W_{\mathrm{sub}}$, and $\lceil K'/k \rceil = \lceil f_p/k \rceil + M\beta = f_i + M\beta$).
  - If $k e_i + (M_p + r) a = 0$ (equivalently $e_i + M a = 0$):
    - If $K' \ge 1$: form $r F$ via Lemma 1(1) ($\le 2\lfloor \log_2 W_{\mathrm{sub}} \rfloor$ lines if $r \ge 1$) and add it to $L'_p$ to obtain $\widetilde{H} : 0 \cdot x \ge K'$; divide by $K'$ (if $K' \ge 2$) to derive $0 \cdot x \ge 1$ and terminate immediately.
    - If $K' \le 0$: do **not** form $\widetilde{H}$ (avoiding $0 \cdot x \ge 0$ when $K' = 0$ and requiring no zero-vector division); since $f_i + M\beta = \lceil K'/k \rceil \le 0$, obtain $H : 0 \cdot x \ge f_i + M\beta$ directly as virtual $(0,0)$ (if $f_i + M\beta = 0$) or from $\mathcal{B}_n$ via Lemma 1(2) (if $f_i + M\beta \le -1$).
  - Otherwise $k e_i + (M_p + r) a \ne 0$: form $r F$ via Lemma 1(1) ($\le 2\lfloor \log_2 W_{\mathrm{sub}} \rfloor$ lines if $r \ge 1$) and add it to $L'_p$, yielding
    $$\widetilde{H} : \quad \bigl(k e_i + (M_p + r) a\bigr) \cdot x \;\ge\; K'$$
    whose variable vector is nonzero and coordinatewise divisible by $k$ (since $k \mid (M_p + r)$). Divide $\widetilde{H}$ by $k$ in $\mathrm{CP}_{\min}$ to obtain
    $$H : \quad (e_i + M a) \cdot x \;\ge\; f_i + M \beta.$$
  Whenever $\widetilde{H}$ is formed, variable coefficients before division are $\le W_{\mathrm{sub}} + (n+1) W_{\mathrm{sub}} c \le 3nc W_{\mathrm{sub}}$, and RHS is $\le 3n W_{\mathrm{sub}} + (n+1) nc W_{\mathrm{sub}} \le 5 n^2 c W_{\mathrm{sub}}$.
  - If $f_i > M(e_i)$, invoke Early Contradiction Termination and stop.
  - Otherwise apply Lemma 3 (if $M > B_i$) to compress $M \le n W_{\mathrm{sub}}$ down to $M_i \le B_i \le n W_{\mathrm{sub}}$ (terminating immediately if Lemma 3 outputs $0 \cdot x \ge 1$; var coeffs $\le 2 W_{\mathrm{sub}} + 2nc W_{\mathrm{sub}} \le 4nc W_{\mathrm{sub}}$, RHS $\le 6n^2 c W_{\mathrm{sub}}$).

Because the final line of $\Pi_{\mathrm{sub}}$ is $0 \cdot x \ge 1$ (which has $1 > M(0) = 0$), termination (via Early Contradiction Termination, the $K' \ge 1$ branch in Case 3, or Lemma 3's early contradiction) is guaranteed to fire at or before $i = L_{\mathrm{sub}}$, outputting either $0 \cdot x \ge 1$ or $a \cdot x \ge \beta + 1$.

*Line-count verification:* Set $q := \lceil \log_2(4 n W_{\mathrm{sub}}) \rceil \ge 2$. In every Lemma 3 call inside Cases 2–3, $B_i \le n W_{\mathrm{sub}}$, $M \le 2 n W_{\mathrm{sub}}$ (so $\lceil \log_2 M \rceil \le q - 1$), and $n \|e_i\|_\infty \le n W_{\mathrm{sub}}$ (so $\lceil \log_2(n \|e_i\|_\infty) \rceil \le q - 2$), hence Lemma 3 adds at most
$$n(2q + 1) + B_i \bigl(3(q - 1) + 2(q - 2)\bigr) \;\le\; n(2q + 1) + 5 n W_{\mathrm{sub}} q$$
lines. Moreover, Early Contradiction Termination itself adds at most $n(2q+1) + 1 + 2q + 2 = n(2q+1) + 2q + 3$ lines. Thus every step $i \in [L_{\mathrm{sub}}]$ adds at most:
- Case 0: $n(2q + 1) + 2q + 2 \le 9 n W_{\mathrm{sub}} q$ (since $9 n W_{\mathrm{sub}} q - (2nq + n + 2q + 2) \ge (7n - 2)q - n - 2 \ge 13n - 6 > 0$);
- Case 1: $1$ (or $1 + n(2q+1) + 2q + 3 = n(2q+1) + 2q + 4 \le 9 n W_{\mathrm{sub}} q$ on early termination, as $(7n - 2)q - n - 4 \ge 13n - 8 > 0$);
- Case 2: either $1 + n(2q+1) + 2q + 3 \le 9 n W_{\mathrm{sub}} q$ (on early termination), or $1 + n(2q+1) + 5 n W_{\mathrm{sub}} q \le 9 n W_{\mathrm{sub}} q$ (since $4 n W_{\mathrm{sub}} q - (2nq + n + 1) \ge n(2q - 1) - 1 \ge 2 > 0$);
- Case 3 (here $W_{\mathrm{sub}} \ge 2$, hence $q = \lceil \log_2(4 n W_{\mathrm{sub}}) \rceil \ge 3$): obtaining $H$ adds either at most $(2q + 1) + 1 = 2q + 2$ lines (forming $rF$, adding to $L'_p$, and dividing by $k$ or $K'$) or (when $e_i + M a = 0$ and $f_i + M\beta \le -1$) Lemma 1(2) directly without forming $\widetilde{H}$. In the latter subcase, $M \ge 1$ and $e_i = -M a$, so $m(e_i) = -M M(a)$ and $M \|a\|_1 = \|e_i\|_1 \le n W_{\mathrm{sub}}$; since $f_i > m(e_i)$ and $\beta \ge m(a)$, we obtain $1 \le -(f_i + M\beta) < M(M(a) - \beta) \le M \|a\|_1 \le n W_{\mathrm{sub}} < 4 n W_{\mathrm{sub}}$, so Lemma 1(2) adds at most $2q + 1 \le 2q + 2$ lines (and even if $rF$ were formed first, pre-compression adds at most $(2q+1) + (2q+2) = 4q + 3$ lines; note also $f_i > M(e_i)$ cannot occur when $K' \le 0$, because $e_i = -Ma$ and $\beta \ge m(a)$ give $f_i + M\beta > M(\beta - m(a)) \ge 0$). Combining pre-compression ($\le 2q + 2 \le 4q + 3$ lines) with Lemma 3 compression ($\le n(2q+1) + 5 n W_{\mathrm{sub}} q$) gives at most
  $$(4q + 3) + n(2q + 1) + 5 n W_{\mathrm{sub}} q \;\le\; 9 n W_{\mathrm{sub}} q,$$
  because $W_{\mathrm{sub}} \ge 2$ and $q \ge 3$ yield $4 n W_{\mathrm{sub}} q - (4q + 3 + 2nq + n) \ge (6n - 4)q - n - 3 \ge 17n - 15 \ge 2 > 0$ (and if Early Contradiction Termination fires instead of compression, the total is at most $(2q + 2) + n(2q + 1) + 2q + 3 = n(2q + 1) + 4q + 5 < 9 n W_{\mathrm{sub}} q$).

Adding $1$ shared line for $0 \cdot x \ge -1$ (if needed), since $n W_{\mathrm{sub}} q \ge 2 > 1$, the total number of appended lines is at most $9 n W_{\mathrm{sub}} q \cdot L_{\mathrm{sub}} + 1 \le 10 n W_{\mathrm{sub}} \lceil \log_2(4 n W_{\mathrm{sub}}) \rceil \cdot L_{\mathrm{sub}}$. $\square$

---

## 3. Theorem 1: Quasipolynomial Simulation of $\mathrm{SP}^*$ by Unary Cutting Planes $\mathrm{CP}^*$

### Theorem 1A (General $\mathrm{SP} \to \mathrm{CP}^*$ on Boolean CNFs)

Let $F$ be an unsatisfiable Boolean CNF formula on $n \ge 1$ variables, and suppose $F$ admits a Stabbing Planes refutation $T$ with $s \ge 1$ leaves and maximum query coefficient $c \ge 1$. Let $d := \lfloor \log_2 s \rfloor$, and define for $j \ge 0$:
$$W_j := (6 n c)^{j+1}, \qquad \Phi(j) := 10 n W_j \lceil \log_2(4 n W_j) \rceil, \qquad L_0 := 11 n^2 \lceil \log_2(2 n c) \rceil.$$
Then $F$ admits a syntactic $\mathrm{CP}_{\min}$ refutation $\Pi^*$ satisfying:
1. $W_{\mathrm{var}}(\Pi^*) \;\le\; 3(n+1) c \cdot (5 n c)^d \;\le\; (6 n c)^{d+1} \;=\; (6 n c)^{\lfloor \log_2 s \rfloor + 1}$,
2. $W_{\mathrm{const}}(\Pi^*) \;\le\; 3 n \cdot W_{\mathrm{var}}(\Pi^*) \;\le\; 3 n \cdot (6 n c)^{d+1}$,
3. $L(\Pi^*) \;\le\; (2s - 1) \cdot L_0 \cdot \displaystyle\prod_{j=0}^{d-1} \bigl(2 n c \cdot \Phi(j) + 1\bigr) \;=\; s \cdot (2 n c)^{O(\log^2 s + 1)}$,
4. $S_{\mathrm{unary}}(\Pi^*) \;\le\; (n + 2) L(\Pi^*) \max\bigl(W_{\mathrm{var}}(\Pi^*), W_{\mathrm{const}}(\Pi^*)\bigr) \;\le\; 5 n (6nc)^{d+1} L(\Pi^*) \;=\; s \cdot (2 n c)^{O(\log^2 s + 1)}$.

In particular, for any fixed $k \ge 0$ and $n \ge 2$, if $s, c \le n^{\log^k n}$, then $d = \lfloor \log_2 s \rfloor = O(\log^{k+1} n)$ and $\log_2(6nc) = O(\log^{k+1} n)$, so $\Pi^*$ has quasipolynomial coefficients $W_{\mathrm{var}}(\Pi^*) \le (6nc)^{d+1} = 2^{O(\log^{2k+2} n)}$ and $W_{\mathrm{const}}(\Pi^*) = 2^{O(\log^{2k+2} n)}$, quasipolynomial length $L(\Pi^*) = s \cdot (2nc)^{O(d^2 + 1)} = 2^{O(\log^{3k+3} n)}$, and quasipolynomial unary size $S_{\mathrm{unary}}(\Pi^*) = 2^{O(\log^{3k+3} n)}$ (with every coefficient bounded by $S_{\mathrm{unary}}(\Pi^*)$). Hence **$\mathrm{CP}^*$ quasipolynomially simulates $\mathrm{SP}^*$** ($\mathrm{SP}^* \le_{\mathrm{qp}} \mathrm{CP}^*$, so $\mathrm{CP}^* \equiv_{\mathrm{qp}} \mathrm{SP}^*$).

*Proof.*
We prove the stronger inductive statement $I(s)$ for all $s \ge 1$:
> For every finite set of integer linear inequalities $\mathcal{P}$ on $[0,1]^n$ satisfying $\|a\|_\infty \le c$ and $|b| \le n c$ for all $(a \cdot x \ge b) \in \mathcal{P}$, if $\mathcal{P}$ admits an $\mathrm{SP}$ refutation $T$ with $s$ leaves and max query coefficient $\le c$, then $\mathcal{P}$ admits a syntactic $\mathrm{CP}_{\min}$ refutation $\Pi^*$ satisfying bounds (1)–(3) above.

For a CNF formula $F$, every clause translation has $\|a\|_\infty \le 1 \le c$ and $|b| \le n \le nc$, so Theorem 1A is the special case $\mathcal{P} = F$.

**Base case ($s = 1$, $d = 0$):**
$T$ is a single leaf, so $\mathcal{P} \cup \mathcal{B}_n$ is LP-infeasible. Apply Lemma 2 with $C = c$: we obtain $\Pi^*$ with $W_{\mathrm{var}}(\Pi^*) \le 3(n+1)c \le 6nc = W_0$, $W_{\mathrm{const}}(\Pi^*) \le 7n(n+1)c \le 3n W_{\mathrm{var}}(\Pi^*)$, and $L(\Pi^*) \le 11 n^2 \lceil \log_2(2nc) \rceil = (2(1)-1) L_0 \cdot 1$. This establishes $I(1)$.

**Inductive step ($s \ge 2$, $d = \lfloor \log_2 s \rfloor \ge 1$):**
Let the root query of $T$ be $(a_0 \cdot x \le b_0,\; a_0 \cdot x \ge b_0 + 1)$ with $\|a_0\|_\infty \le c$, and let $T_L, T_R$ be its left and right subtrees with leaf counts $s_L, s_R \ge 1$, $s_L + s_R = s$. By replacing $(a_0, b_0)$ with $(-a_0, -(b_0 + 1))$ and swapping $(T_L, T_R)$ if $s_L > s_R$, we obtain a query $(a \cdot x \le b,\; a \cdot x \ge b+1)$ with $\|a\|_\infty \le c$ and subtrees $T_{\mathrm{light}}, T_{\mathrm{heavy}}$ of leaf counts $s_{\mathrm{light}} \le \lfloor s/2 \rfloor$ and $s_{\mathrm{heavy}} = s - s_{\mathrm{light}} \le s - 1$, where $T_{\mathrm{light}}$ refutes $\mathcal{P} \cup \{-a \cdot x \ge -b\}$ and $T_{\mathrm{heavy}}$ refutes $\mathcal{P} \cup \{a \cdot x \ge b+1\}$.

Observe that $\lfloor \log_2 s_{\mathrm{light}} \rfloor \le d - 1$ and $\lfloor \log_2 s_{\mathrm{heavy}} \rfloor \le d$. Consider three cases for $b$ relative to $[m(a), M(a)]$:

- **Degenerate Case 1 ($b \ge M(a)$):** Then $-a \cdot x \ge -b$ is cube-tautological ($-b \le -M(a) = m(-a)$). Since $\mathcal{P} \cup \mathcal{B}_n$ already implies $-a \cdot x \ge -b$ over $\mathbb{R}^n$, every leaf of $T_{\mathrm{light}}$ is already LP-infeasible for $\mathcal{P} \cup \mathcal{B}_n$ without $-a \cdot x \ge -b$, so $T_{\mathrm{light}}$ directly refutes $\mathcal{P}$ with $s_{\mathrm{light}} < s$ leaves, and $I(s_{\mathrm{light}})$ immediately implies $I(s)$.
- **Degenerate Case 2 ($b + 1 \le m(a)$):** Symmetrically, $a \cdot x \ge b+1$ is redundant over $[0,1]^n$, so $T_{\mathrm{heavy}}$ directly refutes $\mathcal{P}$ with $s_{\mathrm{heavy}} < s$ leaves, and $I(s_{\mathrm{heavy}})$ immediately implies $I(s)$.
- **Main Case ($m(a) \le b < M(a)$):** Then $a \ne 0$, and every integer $\beta \in \{m(a), m(a)+1, \dots, b\}$ satisfies $\beta \ge m(a)$ and $|\beta| \le \max(|m(a)|, |M(a)|) \le \|a\|_1 \le n c$. The number of slabs is
  $$t := b - m(a) + 1 \;\le\; M(a) - m(a) \;=\; \|a\|_1 \;\le\; n c \;<\; 2 n c.$$
  Initialize a $\mathrm{CP}_{\min}$ proof $\Pi^*$ with $\mathcal{B}_n$ and the premises of $\mathcal{P}$ (we only count initial lines actually referenced, bounded inside $L_{\mathrm{heavy}}$ plus at most $2n$ box axioms). First derive $a \cdot x \ge m(a)$ from $\mathcal{B}_n$ via Lemma 1(2) in at most $n(2\lfloor \log_2 c \rfloor + 1)$ lines (var coeffs $\le c$, RHS in $[-nc, 0]$).

  Now sweep $\beta = m(a), m(a)+1, \dots, b$:
  - At the start of iteration $\beta$, $\Pi^*$ already contains $F_\beta : a \cdot x \ge \beta$ (with $a \ne 0$, $\|a\|_\infty \le c$, $|\beta| \le nc$, and $\beta \ge m(a)$).
  - Consider $\mathcal{P}_\beta := \mathcal{P} \cup \{a \cdot x \ge \beta,\; -a \cdot x \ge -\beta\}$. Every inequality in $\mathcal{P}_\beta$ has variable coefficients $\le c$ and constant term $\le nc$. Because $\beta \le b$, we have $-\beta \ge -b$, so $\mathcal{P}_\beta \cup \mathcal{B}_n$ is contained in $\mathcal{P} \cup \{-a \cdot x \ge -b\} \cup \mathcal{B}_n$ over $\mathbb{R}^n$; thus $T_{\mathrm{light}}$ is a valid $\mathrm{SP}$ refutation of $\mathcal{P}_\beta$ with $s_{\mathrm{light}}$ leaves and max query coefficient $\le c$.
  - By $I(s_{\mathrm{light}})$, $\mathcal{P}_\beta$ has a syntactic $\mathrm{CP}_{\min}$ refutation $\Pi_\beta$ with $W_{\mathrm{var}}(\Pi_\beta) \le 3(n+1)c (5nc)^{d-1} \le W_{d-1}$, $W_{\mathrm{const}}(\Pi_\beta) \le 3n W_{\mathrm{var}}(\Pi_\beta)$, and $L(\Pi_\beta) \le (2 s_{\mathrm{light}} - 1) L_0 P(d-1)$, where $P(r) := \prod_{j=0}^{r-1} (2nc \cdot \Phi(j) + 1)$.
  - Apply Lemma 4 (with $W_{\mathrm{sub}} = W_{d-1}$, or tighter $3(n+1)c(5nc)^{d-1}$, and $\beta \ge m(a)$) to lift $\Pi_\beta$ inside $\Pi^*$ using $F_\beta$. This appends at most $\Phi(d-1) \cdot L(\Pi_\beta)$ lines, keeping every variable coefficient $\le 5nc \cdot 3(n+1)c(5nc)^{d-1} = 3(n+1)c(5nc)^d \le W_d$ and every constant term $\le 3n \cdot 3(n+1)c(5nc)^d$, and derives either $0 \cdot x \ge 1$ (in which case we terminate immediately!) or $a \cdot x \ge \beta + 1$.

  If the sweep completes without early termination, $\Pi^*$ now contains $a \cdot x \ge b + 1$ (where $|b+1| \le M(a) \le nc$). Apply $I(s_{\mathrm{heavy}})$ to $\mathcal{P} \cup \{a \cdot x \ge b+1\}$ and $T_{\mathrm{heavy}}$ to obtain a $\mathrm{CP}_{\min}$ refutation $\Pi_{\mathrm{heavy}}$ with $W_{\mathrm{var}}(\Pi_{\mathrm{heavy}}) \le 3(n+1)c(5nc)^d$, $W_{\mathrm{const}}(\Pi_{\mathrm{heavy}}) \le 3n W_{\mathrm{var}}(\Pi_{\mathrm{heavy}})$, and $L(\Pi_{\mathrm{heavy}}) \le (2 s_{\mathrm{heavy}} - 1) L_0 P(d)$. Append the derived steps of $\Pi_{\mathrm{heavy}}$ directly into $\Pi^*$ (reusing the already-derived line $a \cdot x \ge b+1$ and $\mathcal{B}_n$); this completes the refutation of $\mathcal{P}$.

*Exact length verification:* The initial derivation of $a \cdot x \ge m(a)$ adds at most $n(2\lfloor \log_2 c \rfloor + 1) \le 3n \lceil \log_2(2nc) \rceil \le L_0$ lines (note the $2n$ box axioms and premises of $\mathcal{P}$ used by $\Pi_{\mathrm{heavy}}$ are already counted in $L(\Pi_{\mathrm{heavy}})$; any premises of $\mathcal{P}$ used only inside $\Pi_\beta$ are counted inside $L(\Pi_\beta)$ — specifically, introducing a premise of $\mathcal{P}$ in $\Pi^*$ for the first time adds at most $1$ line per axiom line of $\Pi_\beta$, which is strictly covered by Lemma 4's $0$-cost Case 1 plus $1$ vs. the generous factor $10 n W_{\mathrm{sub}} q \ge 20$!). Therefore:
\begin{align*}
L(\Pi^*) &\;\le\; t \cdot \Phi(d-1) \cdot (2 s_{\mathrm{light}} - 1) L_0 P(d-1) \;+\; (2 s_{\mathrm{heavy}} - 1) L_0 P(d) \;+\; L_0 \\
&\;\le\; \bigl(2nc \cdot \Phi(d-1)\bigr) P(d-1) \cdot (2 s_{\mathrm{light}} - 1) L_0 \;+\; (2 s_{\mathrm{heavy}} - 1) L_0 P(d) \;+\; L_0 P(d) \\
&\;\le\; \Bigl((2 s_{\mathrm{light}} - 1) + (2 s_{\mathrm{heavy}} - 1) + 1\Bigr) L_0 P(d) \;=\; (2s - 1) L_0 P(d),
\end{align*}
where we used $t \le nc < 2nc$, $(2nc \cdot \Phi(d-1)) P(d-1) \le P(d)$, and $1 \le P(d)$.

Finally, for each $j \in \{0, \dots, d-1\}$, $\lceil \log_2(4n W_j) \rceil \le (j+2) \lceil \log_2(6nc) \rceil + 2 \le 4(j+2) \lceil \log_2(6nc) \rceil$, so
$$2nc \cdot \Phi(j) + 1 \;\le\; 81 n^2 c (j+2) \lceil \log_2(6nc) \rceil \cdot (6nc)^{j+1},$$
whence $P(d) \le \bigl(81 n^2 c (d+1) \lceil \log_2(6nc) \rceil\bigr)^d (6nc)^{d(d+1)/2} = (2nc)^{O(d^2)} = (2nc)^{O(\log^2 s)}$ (using $2nc \ge 2$ and $(d+1)^d \le 2^{d^2} \le (2nc)^{d^2}$ for $d \ge 1$), and multiplying by $(2s - 1) L_0$ (with $L_0 = 11 n^2 \lceil \log_2(2nc) \rceil = (2nc)^{O(1)}$) yields $L(\Pi^*) = s \cdot (2nc)^{O(\log^2 s + 1)}$. Since $W_{\mathrm{const}}(\Pi^*) \ge 1$ (as $\Pi^*$ derives $0 \cdot x \ge 1$), we have $1 + W_{\mathrm{const}}(\Pi^*) + n W_{\mathrm{var}}(\Pi^*) \le (n+2) \max(W_{\mathrm{var}}(\Pi^*), W_{\mathrm{const}}(\Pi^*)) \le 5n (6nc)^{d+1}$, giving bound (4). $\square$

---

### Theorem 1B (Cube-Facelike $\mathrm{SP}$ Sharpening and Finite-Field Linear Systems / Tseitin in Unary $\mathrm{CP}^*$)

Call an internal node $u$ of an $\mathrm{SP}$ tree $T$ with path inequalities $P_u$ and query $(a \cdot x \le b,\; a \cdot x \ge b+1)$ **Cube-Facelike** if either:
- $b = m(a)$ or $(a \cdot x \ge b) \in P_u$ (in which case the left child is the *face edge* and the right child is the *advance edge*), or
- $-(b+1) = m(-a)$ or $(-a \cdot x \ge -(b+1)) \in P_u$ (in which case the right child is the *face edge* and the left child is the *advance edge*).

A refutation $T$ is **Cube-Facelike** if every internal node is Cube-Facelike; its **face-branching depth** $d_{\mathrm{face}}(T)$ is the maximum number of face edges along any root-to-leaf path in $T$.

**Theorem 1B.** If an unsatisfiable CNF $F$ on $n \ge 1$ variables admits a Cube-Facelike $\mathrm{SP}$ refutation $T$ with $s$ leaves, max query coefficient $c \ge 1$, and face-branching depth $d_{\mathrm{face}}$, then $F$ admits a syntactic $\mathrm{CP}_{\min}$ refutation $\Pi^*$ with:
$$W_{\mathrm{var}}(\Pi^*) \;\le\; 3(n+1)c \cdot (5nc)^{d_{\mathrm{face}}} \;\le\; (6nc)^{d_{\mathrm{face}} + 1}, \qquad W_{\mathrm{const}}(\Pi^*) \;\le\; 3n \cdot W_{\mathrm{var}}(\Pi^*),$$
$$L(\Pi^*) \;\le\; (2s - 1) L_0 \cdot \prod_{j=0}^{d_{\mathrm{face}} - 1} \bigl(\Phi(j) + 1\bigr) \;=\; s \cdot (2nc)^{O(d_{\mathrm{face}}^2 + 1)}, \qquad S_{\mathrm{unary}}(\Pi^*) \;=\; s \cdot (2nc)^{O(d_{\mathrm{face}}^2 + 1)}.$$

*Proof.* Identical to Theorem 1A, except at every internal node we always choose the Cube-Facelike face edge as $T_{\mathrm{light}}$ and the advance edge as $T_{\mathrm{heavy}}$. Degenerate cases $b \ge M(a)$ and $b + 1 \le m(a)$ are handled identically to Theorem 1A without lifting, so in the main case $m(a) \le b < M(a)$ (in particular $\beta = b \ge m(a)$ satisfies Lemma 4's hypothesis, and only $t = 1$ slab is needed because $a \cdot x \ge b$ is already either in $\mathcal{P}$ or derived from $\mathcal{B}_n$ via $b = m(a)$!). Along every face edge $d_{\mathrm{face}}$ drops by $1$, while along every advance edge $d_{\mathrm{face}}$ does not increase. Inducting on $(d_{\mathrm{face}}, s)$ with $P_{\mathrm{face}}(r) := \prod_{j=0}^{r-1}(\Phi(j)+1)$ yields
$$L(\Pi^*) \;\le\; \Phi(d_{\mathrm{face}}-1) \cdot (2 s_{\mathrm{light}} - 1) L_0 P_{\mathrm{face}}(d_{\mathrm{face}}-1) + (2 s_{\mathrm{heavy}} - 1) L_0 P_{\mathrm{face}}(d_{\mathrm{face}}) + L_0 \;\le\; (2s - 1) L_0 P_{\mathrm{face}}(d_{\mathrm{face}}). \quad \square$$

**Corollary 1.2 (Linear Equations over $\mathbb{F}_p$ and Tseitin Formulas in Unary $\mathrm{CP}^*$).**
1. Let $F$ be the binary-variable CNF encoding of an unsatisfiable system of $m \ge 1$ nontrivial width-$d$ ($d \ge 1$) linear equations over a prime finite field $\mathbb{F}_p$, where $n_0 \le m d$ counts the $\mathbb{F}_p$-variables occurring in $F$ (encoded by $n = n_0 \ell \le m d \ell$ Boolean variables with $\ell = \lceil \log_2 p \rceil$, giving $|F| \ge m(p-1)p^{d-1} \ge \frac{1}{2} m p^d \ge 2$ clauses, so $n, m, d, p \le |F|^{O(1)}$ and $\log m + d \log p = O(\log |F|)$). Then $F$ admits a syntactic Unary $\mathrm{CP}^*$ refutation with:
   $$W_{\mathrm{var}}(\Pi^*) \;=\; (n m p)^{O(\log m + d \log p)}, \qquad S_{\mathrm{unary}}(\Pi^*) \;=\; (n m d p)^{O((\log m + d \log p)^2)} \;=\; |F|^{O(\log^2 |F|)}.$$
2. For any **Tseitin formula** $\mathrm{Tseitin}(G, \chi)$ on an undirected graph $G = (V, E)$ with $|V| = m$ vertices, $|E| = n$ edges, maximum degree $D$, and $\sum_{v \in V} \chi(v) \equiv 1 \pmod 2$, there is a syntactic $\mathrm{CP}_{\min}$ refutation $\Pi^*$ with:
   $$W_{\mathrm{var}}(\Pi^*) \;\le\; (12 n)^{\lceil \log_2 m \rceil + D + 2} \;=\; n^{O(\log m + D)}, \qquad S_{\mathrm{unary}}(\Pi^*) \;=\; n^{O((\log m + D)^2)}.$$
   In particular, for constant-degree expander Tseitin formulas, $\mathrm{CP}^*$ refutes $\mathrm{Tseitin}(G, \chi)$ with max coefficient $n^{O(\log n)}$ and unary proof size $n^{O(\log^2 n)}$.

*Proof.*
Represent each $\mathbb{F}_p$-variable $z_u \in \{0, \dots, p-1\}$ by $\ell = \lceil \log_2 p \rceil$ Boolean variables $x_{u,0}, \dots, x_{u,\ell-1}$ via the integer linear form $\hat{z}_u := \sum_{r=0}^{\ell-1} 2^r x_{u,r}$ (clauses forbid $\hat{z}_u \ge p$ and every assignment violating an equation $f_i(z) \equiv b_i \pmod p$). Because the system is unsatisfiable over $\mathbb{F}_p$, there exist $\alpha_1, \dots, \alpha_m \in \{0, \dots, p-1\}$ such that $\sum_{i=1}^m \alpha_i f_i(\hat{z}) = p \cdot Q(x)$ identically in $\mathbb{Z}[x]$ (all coefficients of $S_{[m]} := \sum_{i=1}^m \alpha_i f_i(\hat{z})$ are multiples of $p$) while $\sum_{i=1}^m \alpha_i b_i \not\equiv 0 \pmod p$. Note every coefficient of $S_I := \sum_{i \in I} \alpha_i f_i(\hat{z})$ is nonnegative and bounded by $c \le m (p-1)^2 2^{\ell-1} < m p^3$ (and for Tseitin, $p = 2, \ell = 1, \alpha_i = 1$, every edge appears in two vertex constraints, so $c = 2$ and $S_{[m]} = 2 \sum_{e \in E} x_e$!). Moreover, since all coefficients of $S_I$ are nonnegative, $m(S_I) = 0$ and $M(S_I) \le M_{\max} := m d (p-1)^2 (2^\ell - 1) \le 2 m d p^3$ (for Tseitin: $M_{\max} = 2n$).

Construct a **Cube-Facelike $\mathrm{SP}$ refutation** $T$ (simplifying Fleming et al., `arXiv:2102.05019v2` Theorem 4.1 / Theorem 1.3; *ToC* 2026 Theorem 1.3):
- *Root sweep:* Sweep $S_{[m]} = 0, 1, \dots, M_{\max}$ via sequential queries $(S_{[m]} \le k,\; S_{[m]} \ge k+1)$ starting at $k = 0 = m(S_{[m]})$. On each face $S_{[m]} = k$:
  - If $k \not\equiv 0 \pmod p$: sweep $Q(x) = 0, 1, \dots, \lfloor k/p \rfloor$ sequentially starting at $m(Q) = 0$ (each face $Q(x) = j \le \lfloor k/p \rfloor$ contradicts $p Q(x) = S_{[m]} = k$ in LP; the final advance $Q(x) \ge \lfloor k/p \rfloor + 1$ also contradicts $p Q(x) = k$ in LP). Face-depth increases by $1$ here, leaf count $\le \lfloor k/p \rfloor + 2$.
  - If $k \equiv 0 \pmod p$: then $k \not\equiv \sum_{i \in [m]} \alpha_i b_i \pmod p$, so we invoke $\mathrm{Refute}([m], k)$.
- *Recursive procedure $\mathrm{Refute}(I, k_I)$* (invariant: $S_I = k_I$ is LP-implied by path inequalities, with $k_I \not\equiv \sum_{i \in I} \alpha_i b_i \pmod p$):
  - If $|I| = 1$, say $I = \{i_0\}$: sequentially branch on the $\le d \ell$ Boolean variables appearing in $f_{i_0}$ via $(x_u \le 0, x_u \ge 1)$ (each query starts at $m(x_u) = 0$, adding $1$ to face-depth and branching into $2$ children). At every leaf, all variables of $f_{i_0}$ are fixed to $0$ or $1$; the resulting integer value of $f_{i_0}(\hat{z})$ either disagrees with $k_I$ or violates a CNF clause of $f_{i_0} \equiv b_{i_0} \pmod p$ (or $\hat{z}_u < p$), making the leaf LP-infeasible!
  - If $|I| \ge 2$: partition $I = I_1 \cup I_2$ with $|I_1| = \lceil |I|/2 \rceil$, $|I_2| = \lfloor |I|/2 \rfloor$. Sweep $S_{I_1} = 0, 1, \dots, \min(M(S_{I_1}), k_I)$ sequentially starting at $m(S_{I_1}) = 0$. On each face $S_{I_1} = k_1$, since $S_{I_1} + S_{I_2} = S_I$ identically as linear forms, $S_{I_2} = k_I - k_1$ holds automatically in the LP! If $k_1 \not\equiv \sum_{i \in I_1} \alpha_i b_i \pmod p$, recurse on $\mathrm{Refute}(I_1, k_1)$; otherwise $k_I - k_1 \not\equiv \sum_{i \in I_2} \alpha_i b_i \pmod p$, so recurse on $\mathrm{Refute}(I_2, k_I - k_1)$. (The final advance $S_{I_1} \ge \min(M(S_{I_1}), k_I) + 1$ is immediately LP-infeasible against either $S_{I_1} \le M(S_{I_1})$ or $S_{I_1} + S_{I_2} = k_I$ with $S_{I_2} \ge 0$.)

Every node of $T$ is Cube-Facelike! The face-branching depth is at most $d_{\mathrm{face}}(T) \le 1 + \lceil \log_2 m \rceil + d \ell$ (for Tseitin: $\le 1 + \lceil \log_2 m \rceil + D$), and the number of leaves is at most $(M_{\max} + 2)^{\lceil \log_2 m \rceil + 1} \cdot 2^{d \ell}$. Applying Theorem 1B yields all stated bounds. $\square$

---

### Corollary 1.3 (Monotone Boolean Quasi-Feasible Interpolation and Universal-Order $\mathrm{OBDD}$ Simulation for $\mathrm{SP}^*$)

1. *(Monotone Boolean Quasi-Feasible Interpolation for $\mathrm{SP}^*$)* Let $F(x, y, z) = A(x, z) \land B(y, z)$ be an unsatisfiable CNF on $n$ variables where the shared variables $z$ occur only positively in $A$ (or only negatively in $B$). If $F$ admits an $\mathrm{SP}$ refutation of leaf-size $s$ and max query coefficient $c$, then there is a **monotone Boolean circuit** interpolating $A$ and $B$ of size
   $$O\Bigl(L(\Pi^*) \cdot \bigl(n W_{\mathrm{var}}(\Pi^*)\bigr)^6\Bigr) \;=\; s \cdot (2 n c)^{O(\log^2 s + 1)}.$$
2. *(Universal-Order $\mathrm{OBDD}(\land,\mathrm{weakening})$ Simulation)* For **every** variable ordering $\pi \in S_n$, any $\mathrm{SP}$ refutation of a CNF $F$ with leaf-size $s$ and max query coefficient $c$ can be simulated by a $\pi$-$\mathrm{OBDD}(\land, \mathrm{weakening})$ refutation of size $O\bigl(L(\Pi^*) \cdot n^3 W_{\mathrm{var}}(\Pi^*)^2\bigr) = s \cdot (2nc)^{O(\log^2 s + 1)}$.

*Proof.*
Apply Theorem 1A to obtain the syntactic Cutting Planes refutation $\Pi^*$ of length $L(\Pi^*) = s(2nc)^{O(\log^2 s + 1)}$ and max variable coefficient $W_{\mathrm{var}}(\Pi^*) \le (6nc)^{\lfloor \log_2 s \rfloor + 1}$.
1. By Bonet–Pitassi–Raz (*JSL* 1997, Theorem 2), any syntactic Cutting Planes refutation of $A(x,z) \land B(y,z)$ of length $L$ whose partial sums over $x$-variables and $y$-variables are bounded in absolute value by $S_{\max} \le n W_{\mathrm{var}}$ yields a monotone Boolean circuit computing a valid interpolant of size $O(L \cdot S_{\max}^6)$ (in fact $O(L \cdot S_{\max}^4)$ for syntactic CP).
2. For any fixed variable ordering $\pi \in S_n$, every linear inequality $a \cdot x \ge b$ with $\|a\|_\infty \le W$ is represented by a $\pi$-OBDD of width at most $2 n W + 1$ (storing the exact running prefix sum $\sum_{j=1}^t a_{\pi(j)} x_{\pi(j)} \in [-nW, nW]$) and size $O(n^2 W)$. Each binary addition $L_1, L_2 \vdash L_1 + L_2$ is simulated by one $\mathrm{OBDD}$-$\land$ step (producing width $\le (2nW+1)^2$, size $O(n^3 W^2)$) followed by one $\mathrm{weakening}$ step to $D_\pi(L_1 + L_2)$; each division step $L_1 \vdash \mathrm{div}(L_1, k)$ is simulated by one $\mathrm{weakening}$ step (Atserias–Kolaitis–Vardi *LICS* 2004; Buss–Itsykson–Knop–Riazanov–Sokolov *CCC* 2018). $\square$

---

## 4. Theorem 2: Unary Elimination of Arbitrary-Divisor CG Cuts and Depth-Stratified Collapse of Binary $\mathrm{CP}$

### Theorem 2A (Unary Elimination of Arbitrary-Divisor Rank-1 CG Cuts on $[0,1]^n$)

Let $n \ge 1$, $W_0 \ge 1$, and let $\mathcal{P}$ be a finite set of integer linear inequalities on $[0,1]^n$ satisfying $\|a_i\|_\infty \le W_0$ and $|b_i| \le n W_0$ for every $(a_i \cdot x \ge b_i) \in \mathcal{P}$. Let $a \cdot x \ge \gamma$ ($a \in \mathbb{Z}^n, \gamma \in \mathbb{Z}$) be **any** rank-1 Chvátal–Gomory cut of $\mathcal{P} \cup \mathcal{B}_n$ satisfying $\gamma \ge m(a)$ and $(a, \gamma) \ne (0, 0)$, meaning that $\mathcal{P} \cup \mathcal{B}_n \cup \{-a \cdot x \ge -(\gamma - 1)\}$ is LP-infeasible (with no restriction on the Farkas multipliers or CG divisor). Set $W := \max(W_0, \|a\|_\infty) \ge 1$.

Then from $\mathcal{P} \cup \mathcal{B}_n$ there is a syntactic $\mathrm{CP}_{\min}$ derivation $\Pi_{\mathrm{cut}}$ of **either** $0 \cdot x \ge 1$ **or** $a \cdot x \ge \gamma$ satisfying:
$$W_{\mathrm{var}}(\Pi_{\mathrm{cut}}) \;\le\; 30 n^2 W^2, \qquad W_{\mathrm{const}}(\Pi_{\mathrm{cut}}) \;\le\; 90 n^3 W^2,$$
$$L(\Pi_{\mathrm{cut}}) \;\le\; 660 n^5 W^2 \lceil \log_2(24 n^2 W) \rceil \lceil \log_2(2 n W) \rceil + 6 n \lceil \log_2(2 n W) \rceil + 2n \;=\; O\bigl(n^5 W^2 \log^2(2nW)\bigr).$$

*Proof.*
Consider the three regimes for $\gamma \ge m(a)$:
1. **$\gamma = m(a)$:** Since $(a, \gamma) \ne (0, 0)$ and $m(0) = 0$, we have $a \ne 0$. Derive $a \cdot x \ge m(a)$ directly from $\mathcal{B}_n$ via Lemma 1(2) in at most $n(2\lfloor \log_2 W \rfloor + 1) \le 3n \lceil \log_2(2nW) \rceil$ lines (plus $2n$ box axioms), with $W_{\mathrm{var}} \le W \le 30 n^2 W^2$ and $W_{\mathrm{const}} \le |m(a)| \le n W \le 90 n^3 W^2$.
2. **$\gamma > M(a)$:** Every $x \in [0,1]^n$ satisfies $a \cdot x \le M(a) \le \gamma - 1$, i.e. $-a \cdot x \ge -(\gamma - 1)$. Hence $\mathcal{P} \cup \mathcal{B}_n$ itself is LP-infeasible! Apply Lemma 2 with $C = W_0 \le W$ to derive $0 \cdot x \ge 1$ with $W_{\mathrm{var}} \le 3(n+1)W \le 6nW$, $W_{\mathrm{const}} \le 7n(n+1)W \le 14n^2 W$, and $L \le 11 n^2 \lceil \log_2(2nW) \rceil$.
3. **$m(a) < \gamma \le M(a)$:** Then $a \ne 0$, and there are $t := \gamma - m(a) \le M(a) - m(a) = \|a\|_1 \le n W$ integer slabs $\beta = m(a), m(a)+1, \dots, \gamma - 1$, each satisfying $\beta \ge m(a)$ and $|\beta| \le n W$.
   First derive $a \cdot x \ge m(a)$ from $\mathcal{B}_n$ via Lemma 1(2) ($\le n(2\lfloor \log_2 W \rfloor + 1)$ lines, var coeffs $\le W$).
   Then for $\beta = m(a), \dots, \gamma - 1$:
   - Since $\beta \le \gamma - 1$, the system $\mathcal{P}_\beta := \mathcal{P} \cup \{a \cdot x \ge \beta,\; -a \cdot x \ge -\beta\} \cup \mathcal{B}_n$ is LP-infeasible, and every inequality in $\mathcal{P}_\beta$ has variable coefficients $\le W$ and constant term $\le n W$.
   - By Lemma 2 (with $C = W$), $\mathcal{P}_\beta$ has a $\mathrm{CP}_{\min}$ refutation $\Pi_\beta$ with $W_{\mathrm{var}}(\Pi_\beta) \le 3(n+1) W \le 6n W$, $W_{\mathrm{const}}(\Pi_\beta) \le 7n(n+1)W \le 3n \cdot 6n W$, and $L(\Pi_\beta) \le 11 n^2 \lceil \log_2(2nW) \rceil$.
   - Apply Lemma 4 (with $a \ne 0$, $c = W$, $\beta \ge m(a)$, and $W_{\mathrm{sub}} = 6 n W$) to lift $\Pi_\beta$ using the already-derived inequality $a \cdot x \ge \beta$. This appends at most
     $$10 n (6n W) \lceil \log_2(24 n^2 W) \rceil \cdot 11 n^2 \lceil \log_2(2nW) \rceil \;=\; 660 n^4 W \lceil \log_2(24 n^2 W) \rceil \lceil \log_2(2nW) \rceil$$
     lines, maintains variable coefficients $\le 5 n W \cdot (6 n W) = 30 n^2 W^2$ and constant terms $\le 3n \cdot (30 n^2 W^2) = 90 n^3 W^2$, and derives either $0 \cdot x \ge 1$ (terminate immediately) or $a \cdot x \ge \beta + 1$.
   Summing over at most $t \le n W$ slabs plus the $2n$ box axioms and the derivation of $a \cdot x \ge m(a)$ yields the stated bounds. $\square$

---

### Theorem 2B (Depth-Stratified Collapse of Binary $\mathrm{CP}$ to Unary $\mathrm{CP}^*$ on Boolean CNFs)

Let $F$ be an unsatisfiable CNF formula on $n \ge 1$ variables admitting a general binary Cutting Planes ($\mathrm{CP}$) refutation $\Pi$ of length $L \ge 1$ and division-depth $d \ge 0$, with *unbounded* integer coefficients and divisors. Set $N := L + 2n$. Then $F$ admits a syntactic $\mathrm{CP}_{\min}$ refutation $\Pi^*$ satisfying:
$$W_{\mathrm{var}}(\Pi^*) \;\le\; 30 n^2 N^{2d}, \qquad W_{\mathrm{const}}(\Pi^*) \;\le\; 90 n^3 N^{2d},$$
$$L(\Pi^*) \;=\; O\Bigl(L \cdot n^5 N^{2d} (d+1)^2 \log^2(2nN)\Bigr), \qquad S_{\mathrm{unary}}(\Pi^*) \;=\; O\Bigl(L \cdot n^9 N^{4d} (d+1)^2 \log^2(2nN)\Bigr) \;=\; (nL)^{O(d+1)}.$$

*Proof.*
**Step 1 (Depth-Stratified Residue Normal Form — refining Buss–Clote 1996 Lemma 16 by division-depth).**
Without loss of generality, omit any trivial Division steps with divisor $k = 1$ (which are no-ops contributing nothing to the derived inequalities and can only reduce length and division-depth), so every remaining Division step in $\Pi$ has divisor $c_i \ge 2$. Let $\mathcal{L}_0$ denote the set of initial lines (clauses of $F$ and box axioms $\mathcal{B}_n$) actually appearing in $\Pi$; clearly $|\mathcal{L}_0| \le L + 2n = N$ (including all $2n$ box axioms). For each $r \in \{1, \dots, d\}$, let $\mathcal{L}_r$ denote the set of lines in $\Pi$ obtained by the Division rule (with divisor $c_i \ge 2$) whose division-depth in the proof DAG of $\Pi$ equals $r$, and set $\mathcal{L}_{\le r} := \bigcup_{t=0}^r \mathcal{L}_t$ and $\mathcal{L}_{< r} := \bigcup_{t=0}^{r-1} \mathcal{L}_t$. Note that $|\mathcal{L}_{\le r}| \le N$ for every $r \le d$.

We construct, by induction on $r = 0, 1, \dots, d$, a collection of integer linear inequalities $\{E'_i : i \in \mathcal{L}_{\le r}\}$ (with $E'_i : a'_i \cdot x \ge \gamma'_i$) satisfying:
- (a) For $i \in \mathcal{L}_0$, $E'_i = E_i$ (so $\|a'_i\|_\infty \le 1 = N^0$).
- (b) For $r \ge 1$ and $i \in \mathcal{L}_r$, $\|a'_i\|_\infty \le N^r$, and $E'_i$ is a rank-1 CG cut of $\{E'_j : j \in \mathcal{L}_{< r}\}$.
- (c) Every line $H$ of $\Pi$ of division-depth $\le r$ is a nonnegative integer linear combination of $\{E'_j : j \in \mathcal{L}_{\le r}\}$.

*Base $r = 0$:* Every line of division-depth $0$ in $\Pi$ is obtained from $\mathcal{L}_0$ by nonnegative integer linear combinations alone, so (a)–(c) hold.

*Inductive step $r - 1 \to r$ ($1 \le r \le d$):* Consider any division line $E_i \in \mathcal{L}_r$, derived in $\Pi$ by dividing a premise line $H_i$ (of division-depth $\le r - 1$) by an integer $c_i \ge 2$. By inductive hypothesis (c) at level $r - 1$, there exist integers $\mu_j \ge 0$ ($j \in \mathcal{L}_{< r}$) such that
$$H_i \;=\; \sum_{j \in \mathcal{L}_{< r}} \mu_j E'_j.$$
Decompose each $\mu_j = q_j c_i + b_j$ with $q_j := \lfloor \mu_j / c_i \rfloor \ge 0$ and $b_j := \mu_j \bmod c_i \in \{0, 1, \dots, c_i - 1\}$. Define the reduced combination $F'_i := \sum_{j \in \mathcal{L}_{< r}} b_j E'_j$.
- For every variable $u \in [n]$, the $u$-th coefficient of $F'_i$ is congruent to that of $H_i$ modulo $c_i$, hence divisible by $c_i$! Thus we can define $E'_i : a'_i \cdot x \ge \gamma'_i$ as the result of dividing $F'_i$ by $c_i$:
  $$a'_i := \frac{1}{c_i} \sum_{j \in \mathcal{L}_{< r}} b_j a'_j, \qquad \gamma'_i := \left\lceil \frac{1}{c_i} \sum_{j \in \mathcal{L}_{< r}} b_j \gamma'_j \right\rceil.$$
- *Coefficient bound:* Since $0 \le b_j \le c_i - 1$ and $|\mathcal{L}_{< r}| \le N$,
  $$\|a'_i\|_\infty \;\le\; \frac{c_i - 1}{c_i} \sum_{j \in \mathcal{L}_{< r}} \|a'_j\|_\infty \;<\; |\mathcal{L}_{< r}| \cdot N^{r-1} \;\le\; N^r.$$
- *Exact CG-cut property:* By definition, $\sum_{j \in \mathcal{L}_{< r}} \frac{b_j}{c_i} E'_j$ yields $a'_i \cdot x \ge \frac{1}{c_i} \sum b_j \gamma'_j > \gamma'_i - 1$, so $\{E'_j : j \in \mathcal{L}_{< r}\} \cup \{-a'_i \cdot x \ge -(\gamma'_i - 1)\}$ is LP-infeasible!
- *Recovery of $E_i$:* Since $\sum_{j \in \mathcal{L}_{< r}} q_j \gamma'_j \in \mathbb{Z}$, exact ceiling arithmetic gives
  $$\left\lceil \frac{1}{c_i} \sum_{j \in \mathcal{L}_{< r}} \mu_j \gamma'_j \right\rceil \;=\; \left\lceil \frac{1}{c_i} \sum_{j \in \mathcal{L}_{< r}} b_j \gamma'_j \right\rceil + \sum_{j \in \mathcal{L}_{< r}} q_j \gamma'_j \;=\; \gamma'_i + \sum_{j \in \mathcal{L}_{< r}} q_j \gamma'_j,$$
  and identically for variable coefficients $a_i = a'_i + \sum_{j \in \mathcal{L}_{< r}} q_j a'_j$. Therefore $E_i = E'_i + \sum_{j \in \mathcal{L}_{< r}} q_j E'_j$. Every line of division-depth $\le r$ in $\Pi$ is a nonnegative integer combination of lines of depth $< r$ and division lines in $\mathcal{L}_r$, hence of $\{E'_j : j \in \mathcal{L}_{\le r}\}$, proving (c).

At $r = d$, the final contradiction $0 \cdot x \ge 1$ of $\Pi$ is a nonnegative integer linear combination of $\{E'_j : j \in \mathcal{L}_{\le d}\}$, so $\{E'_j : j \in \mathcal{L}_{\le d}\} \cup \mathcal{B}_n$ is LP-infeasible.

**Step 2 (Level-by-level unary compilation via Theorem 2A and Lemma 2).**
For each $i \in \mathcal{L}_{\le d}$, define the cube-clamped inequality $\widetilde{E}'_i : a'_i \cdot x \ge \widetilde{\gamma}'_i$ where $\widetilde{\gamma}'_i := \max(\gamma'_i, m(a'_i))$. Because $\widetilde{\gamma}'_i \ge \gamma'_i$, the polytope defined by $\{\widetilde{E}'_j : j \in \mathcal{L}_{< r}\} \cup \mathcal{B}_n$ is a subset of that defined by $\{E'_j : j \in \mathcal{L}_{< r}\} \cup \mathcal{B}_n$, so every LP-infeasibility is preserved (and any trivial tautology $(a'_i, \widetilde{\gamma}'_i) = (0, 0)$ is omitted without changing the polytope).

Build the syntactic $\mathrm{CP}_{\min}$ proof $\Pi^*$ level by level for $r = 1, \dots, d$:
- Suppose all nontrivial $\widetilde{E}'_j$ for $j \in \mathcal{L}_{< r}$ have been derived in $\Pi^*$ and satisfy $|\widetilde{\gamma}'_j| \le n N^{r-1}$.
- For each $i \in \mathcal{L}_r$:
  - If $\gamma'_i > M(a'_i)$, then every $x \in [0,1]^n$ satisfies $-a'_i \cdot x \ge -(\gamma'_i - 1)$, so $\{\widetilde{E}'_j : j \in \mathcal{L}_{< r}\} \cup \mathcal{B}_n$ is already LP-infeasible! Apply Lemma 2 (with $C = N^{r-1}$) to derive $0 \cdot x \ge 1$ and terminate immediately.
  - Otherwise $m(a'_i) \le \widetilde{\gamma}'_i \le M(a'_i)$ (so $|\widetilde{\gamma}'_i| \le n N^r$). If $(a'_i, \widetilde{\gamma}'_i) = (0, 0)$, omit it. If $\widetilde{\gamma}'_i = m(a'_i)$ with $a'_i \ne 0$, derive $\widetilde{E}'_i$ directly from $\mathcal{B}_n$ via Lemma 1(2). If $\widetilde{\gamma}'_i = \gamma'_i > m(a'_i)$, then $a'_i \ne 0$ (hence $(a'_i, \widetilde{\gamma}'_i) \ne (0, 0)$ and $\widetilde{\gamma}'_i > m(a'_i)$ satisfy Theorem 2A's hypotheses) and $\{\widetilde{E}'_j : j \in \mathcal{L}_{< r}\} \cup \mathcal{B}_n \cup \{-a'_i \cdot x \ge -(\widetilde{\gamma}'_i - 1)\}$ is LP-infeasible; apply Theorem 2A with $W = N^r$ to derive either $0 \cdot x \ge 1$ (terminate immediately) or $\widetilde{E}'_i$!
- If all $d$ levels finish without early termination, $\{\widetilde{E}'_j : j \in \mathcal{L}_{\le d}\} \cup \mathcal{B}_n$ is LP-infeasible with max var coeff $\le N^d$ and max const term $\le n N^d$. Apply Lemma 2 once (with $C = N^d$) to derive $0 \cdot x \ge 1$.

*Exact bounds:* There are at most $L$ division lines across levels $1, \dots, d$. Each invocation of Theorem 2A at level $r \le d$ uses $W = N^r \le N^d$, giving $W_{\mathrm{var}}(\Pi^*) \le 30 n^2 N^{2d}$, $W_{\mathrm{const}}(\Pi^*) \le 90 n^3 N^{2d}$, and at most $O(n^5 N^{2d} (d+1)^2 \log^2(2nN))$ lines per division step (for $d = 0$, Lemma 2 alone gives $W_{\mathrm{var}} \le 3(n+1)$ and $L^* \le 11n^2\lceil\log_2(2n)\rceil$). Summing over at most $L$ division steps plus the final Lemma 2 call gives $L(\Pi^*) = O\bigl(L \cdot n^5 N^{2d} (d+1)^2 \log^2(2nN)\bigr)$ and $S_{\mathrm{unary}}(\Pi^*) = (nL)^{O(d+1)}$. $\square$

### Corollaries 2.1–2.3 (Bounded-Depth Collapse and Exact Depth Barrier for $\mathrm{CP}$ vs. $\mathrm{CP}^*$)

- **Corollary 2.1 (Constant Division-Depth Equivalence):** For every constant $d \ge 0$, division-depth-$d$ binary Cutting Planes is **polynomially simulated by Unary Cutting Planes ($\mathrm{CP}^*$)** on Boolean CNFs (even when the binary proof uses exponentially or doubly-exponentially large intermediate coefficients and divisors).
- **Corollary 2.2 (Logarithmic Division-Depth Quasipolynomial Collapse):** Binary Cutting Planes proofs of length $L$ and division-depth $d = O(\log L)$ on Boolean CNFs are **quasipolynomially simulated by Unary Cutting Planes ($\mathrm{CP}^*$)**.
- **Corollary 2.3 (Exact Division-Depth Barrier for Separating $\mathrm{CP}$ from $\mathrm{CP}^*$):** Any family of unsatisfiable Boolean CNFs $\{F_n\}$ admitting polynomial-size binary $\mathrm{CP}$ refutations that requires superpolynomial Unary $\mathrm{CP}^*$ size must have division-depth $d = \omega(1)$ in every polynomial-size $\mathrm{CP}$ refutation; if $F_n$ requires Unary $\mathrm{CP}^*$ size $2^{\Omega(n^\varepsilon)}$ ($\varepsilon > 0$), then every polynomial-size binary $\mathrm{CP}$ refutation of $F_n$ must have division-depth $d = \Omega(n^\varepsilon / \log n)$.

---

## 5. Proposition 3: Exact Chvátal-Rank Optimality of Multiplier Compression

Why does Lemma 3 require $B$ outer rounds (which drives the $\log^2 s$ exponent in Theorem 1A's length)? Consider the 2D integer-programming relaxation of compressing a single shifted inequality $(e + M a) \cdot x \ge f + M \beta$ with $M = 2B$ using the face bound $X := a \cdot x - \beta \ge 0$ and the box bound $Y := e \cdot x - f \ge -B$:
$$Q_{2B, B} \;:=\; \bigl\{(X, Y) \in \mathbb{R}^2 \;:\; X \ge 0,\;\; Y \ge -B,\;\; Y + 2 B X \ge 0\bigr\} \qquad (B \in \mathbb{Z}_{\ge 1}).$$
Its integer hull $\mathrm{conv}(Q_{2B, B} \cap \mathbb{Z}^2)$ is bounded by $X \ge 0$, $Y \ge -B$, and the compressed inequality $Y + B X \ge 0$. Let $Q_{2B, B}^{(r)}$ denote the $r$-th Chvátal–Gomory closure of $Q_{2B, B}$ (allowing arbitrary integer divisors at each round).

**Proposition 3.** For every integer $B \ge 1$, the Chvátal rank of $Y + B X \ge 0$ with respect to $Q_{2B, B}$ is **exactly $B$**. Specifically, for every $r \in \{0, 1, \dots, B\}$,
$$q_r \;:=\; \left(\frac{1}{2},\;\; -B + \frac{r}{2}\right) \;\in\; Q_{2B, B}^{(r)},$$
and $Q_{2B, B}^{(r)} = \bigl\{(X, Y) \in Q_{2B, B} : Y + r X \ge -(B - r),\; Y + (2B - r) X \ge 0\bigr\}$.

*Proof.*
- **Upper bound ($\le B$):** Inductively for $k = 0, \dots, B-1$, taking $\frac{2B-k-1}{2B-k}(Y + k X \ge -(B-k)) + \frac{1}{2B-k}(Y + 2B X \ge 0)$ gives $Y + (k+1) X \ge -(B-k) + \frac{B-k}{2B-k}$, which rounds up in one CG round to $Y + (k+1) X \ge -(B - k - 1)$ (since $0 < \frac{B-k}{2B-k} \le \frac{1}{2}$). At $k = B - 1$ this yields $Y + B X \ge 0$ in $B$ rounds. Symmetrically, $\frac{1}{2B-r}(Y \ge -B) + \frac{2B-r-1}{2B-r}(Y + (2B-r) X \ge 0)$ yields $Y + (2B-r-1) X \ge 0$ in one round. Hence $Q_{2B, B}^{(r)} \subseteq R_r := \{(X, Y) \in Q_{2B, B} : Y + r X \ge -(B - r),\; Y + (2B - r) X \ge 0\}$ for all $r \in \{0, \dots, B\}$.
- **Lower bound ($\ge B$) and exact equality:** We prove $q_r \in Q_{2B, B}^{(r)}$ by induction on $r \in \{0, \dots, B\}$. At $r = 0$, $q_0 = (1/2, -B)$ satisfies $X = 1/2 \ge 0$, $Y = -B \ge -B$, and $Y + 2B X = 0 \ge 0$, so $q_0 \in Q_{2B, B}^{(0)}$.
  Suppose $q_r \in Q_{2B, B}^{(r)}$ ($0 \le r \le B - 1$), and let $u X + v Y \ge \lceil d \rceil$ be any rank-1 CG cut of $Q_{2B, B}^{(r)}$ ($u, v \in \mathbb{Z}$, with $u X + v Y \ge d$ valid on all of $Q_{2B, B}^{(r)}$). Since $Q_{2B, B} \cap \mathbb{Z}^2 \subseteq Q_{2B, B}^{(r)}$ contains $(0,0)$, $(1, -B)$, and the rays $(1,0), (0,1)$, we must have $u \ge 0$, $v \ge 0$, and $d \le \min\bigl(0,\; u X(q_r) + v Y(q_r)\bigr)$. We verify $u X(q_{r+1}) + v Y(q_{r+1}) \ge \lceil d \rceil$:
  - If $v = 0$: $d \le 0 \implies \lceil d \rceil \le 0 \le \frac{u}{2} = u X(q_{r+1})$.
  - If $v = 1$: $d \le \frac{u}{2} - B + \frac{r}{2} = \frac{u - 2B + r}{2}$. Since $u - 2B + r \in \mathbb{Z}$, $\lceil \frac{u - 2B + r}{2} \rceil \le \frac{u - 2B + r + 1}{2} = u X(q_{r+1}) + Y(q_{r+1})$.
  - If $v \ge 2$: $u X(q_{r+1}) + v Y(q_{r+1}) = \bigl(u X(q_r) + v Y(q_r)\bigr) + \frac{v}{2} \ge d + 1 > \lceil d \rceil$.
  Hence $q_{r+1} \in Q_{2B, B}^{(r+1)}$. Because $R_r = \mathrm{conv}\{(0,0), q_r, (1,-B)\} + \mathbb{R}_{\ge 0}^2$ (for $r = B$, $q_B = (1/2, -B/2)$ lies on the segment from $(0,0)$ to $(1,-B)$) and all three points together with the rays $(1,0),(0,1)$ lie in the convex set $Q_{2B,B}^{(r)}$, we obtain $Q_{2B,B}^{(r)} = R_r$ for every $r \in \{0, \dots, B\}$. At $r = B - 1$, $q_{B-1} = (\frac{1}{2}, -\frac{B+1}{2}) \in Q_{2B, B}^{(B-1)}$ satisfies $Y + B X = -\frac{1}{2} < 0$, so $Y + B X \ge 0$ does not hold on $Q_{2B, B}^{(B-1)}$. Thus the Chvátal rank is exactly $B$. $\square$

---

## 6. Exact Machine-Checked Verification

All constructions, exact integer inequalities, and independent strict $\mathrm{CP}_{\min}$ proof checks are implemented in [`verify.py`](verify.py) (pure Python stdlib, zero floating-point arithmetic, zero `ast.Div`, zero negative `ast.Pow`, verified under `-W error`). The 6 verification suites confirm:
- **Suite 0 (Static Purity & AST Audit):** Pure stdlib imports only, zero `ast.Div`, zero float/complex literals or calls, zero negative `ast.Pow`.
- **Suite 1 (Early-Stop Unary Farkas — Lemma 2):** End-to-end exact compilation and independent $\mathrm{CP}_{\min}$ verification on LP-infeasible doubling chains ($k \in \{6, 10, 14, 18, 24\}$, where the unique minimal Farkas multiplier reaches $2^{23} = 8{,}388{,}608$, while the verified $\mathrm{CP}_{\min}$ refutation has max variable coefficient $= 2$ and length $120$), plus dense ill-conditioned Fibonacci systems ($k \in \{8, 12, 16\}$).
- **Suite 2 (Binary-Averaging Compression, All 4 Zero-Vector Regimes & Exact Chvátal Rank — Lemma 3 & Proposition 3):** Exact verification of Lemma 3 over multi-dimensional stress cases and all four zero-vector regimes ($R_r = 1$, $R_r = 3 \ge 2$, $R_r = 0$, $R_r = -1$, $R_r = -2$, $R_r = -13$, plus virtual $(0,0)$ final output), and exact polygon-closure verification of Proposition 3 proving $\mathrm{rank}_{\mathrm{CG}}(Y+BX \ge 0;\, Q_{2B,B}) = B$ and $q_r \in Q_{2B,B}^{(r)}$ for all $B \in \{1, \dots, 12\}$.
- **Suite 3 (Separated Theorems 1A & 1B, Adversarial Regressions, Tseitin / $\mathbb{F}_p$ Linear Systems):** Strict end-to-end $\mathrm{CP}_{\min}$ compilation and independent proof checking on:
  - $\mathrm{Tseitin}(K_4)$ (both Balanced SP under Theorem 1A `heavy_light` mode, 932 leaves, lifting depth $8 \le 9$, and strictly checked Cube-Facelike SP under Theorem 1B `facelike` mode, 947 leaves, lifting depth $6 \le 6$),
  - Oblique non-facelike multi-level $\mathrm{SP}$ tree on $\mathrm{PHP}_2^3$ ($c = 3$, 32 leaves, lifting depth $5 \le 5$),
  - Unsatisfiable $\mathbb{F}_3$-linear system (prime $p = 3$ binary encoding, both `heavy_light` and strict `facelike` modes),
  - Complete 8-clause 3-CNF with the 24-leaf parallel-query $\mathrm{SP}$ tree (`q1=(1,1,0), b1=1; q2=(-2,-2,0), b2=-2`),
  - Direct Lemma 4 zero-vector regression on a feasible 3-variable system, plus empty-clause CNF (`0 >= 1`) and `0 >= 5` axiom early-termination regressions,
  - Adversarial skewed Cube-Facelike $\mathrm{SP}$ tree ($n = 20, s = 11, d_{\mathrm{face}} = 10$), confirming Theorem 1A's strict heavy-light rule achieves lifting depth $1 \le \lfloor \log_2 11 \rfloor = 3 < d_{\mathrm{face}}$.
- **Suite 4 (Unary CG-Cut Eliminator & Genuine Theorem 2B Step 1+2 Binary $\mathrm{CP} \to \mathrm{CP}^*$):** Strict verification of Theorem 2A on exponential-divisor rank-1 CG cuts ($c = 2^k$ up to $2^{14} = 16{,}384$, derived in $\mathrm{CP}_{\min}$ with max coeff $= 2$) and end-to-end blind execution of **Theorem 2B Step 1 (Depth-Stratified Residue Normal Form) + Step 2** on explicit general binary `CP` proof DAGs (verified LP-feasible at depth 0 and depth 1), including a gigantic-weight / gigantic-divisor Depth-2 DAG (binary proof weights $> 10^{65}$, derived cut output weights $= 10^{40}$, divisors $32 \cdot 3^{50}$ and $32 \cdot 7^{30}$, plus a trivial $k = 1$ no-op division), crushed by Step 1 to reduced coeff $\le 2$ and compiled into a verified 78-line $\mathrm{CP}_{\min}$ refutation with $W_{\mathrm{var}} = 2$.
- **Suite 5 (Exact Algebraic Verification of All Closed-Form Bounds):** Exact integer verification of all closed-form constant inequalities in Lemmas 1–4 (including updated Lemma 3/4 zero-vector & Case 3 bounds) and Theorems 1A–2B across exhaustive parameter grids.

---

## 7. Honest Scope and Remaining Frontier for $\mathrm{CP}^*$ vs. $\mathrm{CP}$

Our results settle Open Problem 1 of Fleming et al. (`arXiv:2102.05019v2` §6: $\mathrm{SP}^* \le_{\mathrm{qp}} \mathrm{CP}^*$, eliminating Schrijver's Lemma's exponential weight blowup and placing Tseitin / $\mathbb{F}_p$-linear systems inside quasipolynomial Unary $\mathrm{CP}^*$) and establish the polynomial collapse of constant-division-depth binary $\mathrm{CP}$ (and quasipolynomial collapse of $O(\log L)$-division-depth binary $\mathrm{CP}$) to Unary $\mathrm{CP}^*$.

The full unrestricted question of Cook–Coullard–Turán (1987) / Buss–Clote (1996) / Bonet–Pitassi–Raz (1997) — whether general arbitrary-depth binary $\mathrm{CP}$ on Boolean CNFs is polynomially simulated by Unary $\mathrm{CP}^*$ — remains open. Taken together, our theorems and prior work precisely delineate its two structural barriers:
1. **Division-Depth and $\mathrm{SP}^*$-Closure Barriers (Theorems 1A & 2B):** Any CNF family separating $\mathrm{CP}$ from $\mathrm{CP}^*$ exponentially must simultaneously avoid low-weight $\mathrm{SP}^*$ refutations and require division-depth $d = \Omega(n^\varepsilon / \log n)$ in every polynomial-size binary $\mathrm{CP}$ refutation.
2. **Monotone Real vs. Monotone Boolean Circuit Barrier:** If an unsatisfiable CNF $F$ admits a polynomial-size binary $\mathrm{CP}$ refutation, then for *every* variable partition $(X, Y)$ its unsatisfiability certificate $\mathrm{cert}_F^{(X,Y)}$ has a polynomial-size monotone *real* circuit (Pudlák 1997; Hrubeš–Pudlák 2017). Meanwhile, every known lower-bound technique for DAG-like $\mathrm{CP}^*$ and fixed-order $\mathrm{OBDD}_\pi(\land, \mathrm{weakening})$ proceeds by proving a superpolynomial rectangle-DAG lower bound for $\mathrm{Search}^{(X,Y)}(F)$, equivalently a monotone *Boolean* circuit lower bound for $\mathrm{cert}_F^{(X,Y)}$. Hence any separation of $\mathrm{CP}$ from $\mathrm{CP}^*$ via rectangle-DAG / fixed-cut $\mathrm{OBDD}$ lower bounds must simultaneously resolve the long-standing open problem of explicitly separating monotone real circuits from monotone Boolean circuits (de Rezende et al., *FOCS* 2020, §6).
3. **Fixed-$\mathrm{poly}(n)$ vs. Quasipolynomial Unary-Size Weights:** In Theorem 1A, every derived coefficient satisfies $W_{\mathrm{var}}(\Pi^*) \le (6nc)^{\lfloor \log_2 s \rfloor + 1}$ and $W_{\mathrm{const}}(\Pi^*) \le 3n (6nc)^{\lfloor \log_2 s \rfloor + 1}$, yielding quasipolynomial unary size $S_{\mathrm{unary}}(\Pi^*) = s \cdot (2nc)^{O(\log^2 s + 1)}$ ($2^{O(\log^{3k+3} n)}$ with coefficients $2^{O(\log^{2k+2} n)}$ when $s, c \le n^{\log^k n}$, strictly inside Unary $\mathrm{CP}^*$; note $W_{\mathrm{const}}(\Pi^*) \le S_{\mathrm{unary}}(\Pi^*)$ always holds, and if one additionally insists on $W_{\mathrm{const}}(\Pi^*) \le L(\Pi^*)$, padding by at most $W_{\mathrm{const}}(\Pi^*)$ redundant lines preserves quasipolynomial length and unary size). Whether $\mathrm{SP}$ with $\mathrm{poly}(n)$-bounded coefficients can be quasipolynomially simulated by $\mathrm{CP}$ with strictly $\mathrm{poly}(n)$-bounded coefficients (independent of proof size) remains open.
