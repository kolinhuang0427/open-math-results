# Refutation of One-Point Vanishing-Measure Sufficiency in the Khot–Tulsiani–Worah Characterization of Approximation Resistance

## Executive Summary

We construct an explicit $6$-ary Boolean predicate $f_6 : \{-1, 1\}^6 \to \{0, 1\}$ ($|f_6^{-1}(1)| = 24$, $\rho(f_6) = \frac{3}{8}$) that satisfies the Khot–Tulsiani–Worah (KTW) characterization of approximation resistance ($f_6 \in \mathcal{F}_{\mathrm{sym}}$) via an explicit **$2$-point** vanishing probability measure $\Lambda = \frac{1}{6}\delta_{\zeta_1} + \frac{5}{6}\delta_{\zeta_2}$ on the moment polytope $\mathcal{C}(f_6)$, yet admits **no $1$-point vanishing measure** $\delta_\zeta$ on $\mathcal{C}(f_6)$ (Theorem 1). Padding $f_6$ with dummy variables extends this exact minimum support size $|\operatorname{supp}(\Lambda)| = 2$ to every arity $k \ge 6$ (Corollary 1).

This resolves:
1. **Khot–Tulsiani–Worah (`arXiv:1305.5500v2` / *STOC 2014*, §1.2, L435–441):** Refutes the conjecture/question that every approximation-resistant predicate $f \in \mathcal{F}_{\mathrm{sym}}$ admits a vanishing measure $\Lambda$ on $\mathcal{C}(f)$ supported on a single hard-to-round point ($|\operatorname{supp}(\Lambda)| = 1$).
2. **Potechin (`arXiv:1807.04421v2` / *STOC 2019*, §10 "Further Work", item 5):** Resolves in the affirmative the explicit open question asking whether there exist predicates $P$ that are Unique Games hard to weakly approximate (i.e., strongly approximation-resistant, $P \in \mathcal{F}_{\mathrm{sym}}$) such that every vanishing measure $\Lambda$ certifying the KTW criterion for $P$ must have more than one point.
3. **Khot–Tulsiani–Worah (`arXiv:1305.5500v2`, §1.2, L442–446) specific test case:** Directly answers KTW's question regarding Austrin–Håstad's arity-$4$ predicate $P_{8.7}$ (`arXiv:1204.5662`, Example 8.7) — which KTW specifically suspected might require $>1$ point — by proving that Austrin–Håstad's original distribution already yields an exact **$1$-point** vanishing measure in both $\mathcal{F}_{\mathrm{part}}$ and $\mathcal{F}_{\mathrm{sym}}$ (Proposition 2). We likewise exhibit an explicit **$1$-point** vanishing measure on the all-nonzero-Fourier arity-$4$ predicate $\mathrm{GLST}^+$ (`arXiv:1204.5662`, Examples 8.4/8.6), even though Austrin–Håstad's original distribution fails the KTW vanishing test at $t = 2$ (Proposition 3).

All algebraic claims, truth tables, Fourier expansions, moment polytope memberships, and exact signed-measure residuals across all levels $1 \le t \le k$ are independently checked using zero-float exact rational arithmetic (`int` and `fractions.Fraction`) in [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/khot-1305.5500-approx-resist-decidability/verify.py) (exit `0`, `PASS`).

---

## 1. Exact Primary-Source Statements and Definitions

### 1.1 Verbatim Open Problems

**Source 1:** Subhash Khot, Madhur Tulsiani, and Pratik Worah, *"A Characterization of Approximation Resistance"*, `arXiv:1305.5500v2` (Oct 2013; ECCC `TR13-146`; conference version *Proc. 46th STOC*, 2014, pp. 634–643, titled *"A Characterization of Strong Approximation Resistance"*), `characterization.tex`, §1.2, lines 433–446:

> "We point out some directions left open by the discussion so far (we do not consider these as the focus of the current paper). Firstly, it would be nice to show that our characterization is decidable. Secondly, we are not aware of an approximation resistant predicate where one needs a combination of more than one *hard to round* points in $\mathcal{C}(f)$. In other words, it might be the case that for every approximation resistant predicate, there exists a vanishing measure $\Lambda$ on $\mathcal{C}(f)$ that is concentrated on a single point or on a bounded number of points with an a priori bound. If this were the case, our characterization will be decidable (we omit the proof). In this regard, it would be interesting to investigate the example of an arity $4$ predicate in \cite{ah2}, Example 8.7 therein. The authors show that the predicate is approximation resistant by presenting a *hard to round* point. However, the approximation resistance is shown in an ad hoc manner that, as far as we see, does not immediately give a vanishing measure $\Lambda$. Such a measure must exist by our results and would perhaps require a combination of more than one point."

**Source 2:** Aaron Potechin, *"On the Approximation Resistance of Balanced Linear Threshold Functions"*, `arXiv:1807.04421v2` (*Proc. 51st STOC*, 2019), `LTFpaper110218.tex`, §10 ("Further Work"), item 5, line 1233:

> "5. Are there any predicates $P$ which are unique games hard to weakly approximate such that either any measure $\Lambda$ certifying the KTW criterion for $P$ must have more than one point. Similarly, are there any predicates $P$ which are unique games hard to approximate for which there are no perfect integrality gap instances?"

*(In Potechin's terminology, `LTFpaper110218.tex` L210–239, "unique games hard to weakly approximate" is strong approximation resistance, which coincides with KTW's $\mathcal{F}_{\mathrm{sym}}$ by KTW `arXiv:1305.5500v2` Theorem `sdp:thm`, L1506–1526.)*

**Source 3:** Per Austrin and Johan Håstad, *"On the Usefulness of Predicates"*, *ACM Trans. Comput. Theory* 5(3) (2013), `arXiv:1204.5662`, `journal3.tex`, Examples 8.4/8.6 (L1437–1524, $\mathrm{GLST}^+$) and Example 8.7 (L1526–1543, $P_{8.7}$).

### 1.2 Formal Definitions (KTW `arXiv:1305.5500v2`, Defs. 1.1, 1.2, `def:cf`, `cvxptppred:dfn`)

Let $k \ge 1$ and let $f : \{-1, 1\}^k \to \{0, 1\}$ be a Boolean predicate. Its Fourier expansion over $\{-1, 1\}^k$ (KTW L341) is
$$f(x_1, \dots, x_k) = \rho(f) + \sum_{\emptyset \neq S \subseteq [k]} \widehat{f}(S) \prod_{i \in S} x_i, \qquad \widehat{f}(S) := \frac{1}{2^k} \sum_{x \in f^{-1}(1)} \prod_{i \in S} x_i,$$
where $\rho(f) = \widehat{f}(\emptyset) = |f^{-1}(1)| / 2^k$.

Let $\mathcal{D}(f)$ denote the set of all probability distributions $\nu$ supported on $f^{-1}(1)$. Following KTW Definition `def:cf` (L1435–1451), for each $\nu \in \mathcal{D}(f)$ define its $(k+1) \times (k+1)$ symmetric **moment matrix** $\zeta(\nu) \in \mathbb{R}^{(k+1) \times (k+1)}$, indexed by $\{0\} \cup [k] = \{0, 1, \dots, k\}$, by:
$$\zeta(i, i) = 1 \quad (i \in \{0\} \cup [k]), \qquad \zeta(0, i) = \zeta(i, 0) = \mathbb{E}_{x \sim \nu}[x_i] \quad (i \in [k]),$$
$$\zeta(i, j) = \zeta(j, i) = \mathbb{E}_{x \sim \nu}[x_i x_j] \quad (i, j \in [k],\; i \neq j).$$
Let $\mathcal{C}(f) := \{\zeta(\nu) : \nu \in \mathcal{D}(f)\} \subseteq \mathbb{R}^{(k+1) \times (k+1)}$ be the compact, convex polytope of all moment matrices.

For a nonempty subset $S \subseteq [k]$ of size $t = |S|$, a bijection $\pi : [t] \to S$, and a sign vector $b = (b_1, \dots, b_t) \in \{-1, 1\}^t$, define the $(t+1) \times (t+1)$ symmetric matrix $\zeta_{S, \pi, b}$ (KTW L1458–1469), indexed by $\{0, 1, \dots, t\}$, by:
$$(\zeta_{S, \pi, b})(0, 0) = 1, \qquad (\zeta_{S, \pi, b})(u, u) = 1 \quad (u \in [t]),$$
$$(\zeta_{S, \pi, b})(0, u) = (\zeta_{S, \pi, b})(u, 0) = b_u\,\zeta(0, \pi(u)) \quad (u \in [t]),$$
$$(\zeta_{S, \pi, b})(u, v) = b_u b_v\,\zeta(\pi(u), \pi(v)) \quad (u, v \in [t],\; u \neq v).$$
Equivalently, $\zeta_{S, \pi, b} = \zeta_{S, \pi} \circ \big((1, b)(1, b)^T\big)$, where $\zeta_{S, \pi}$ is the principal submatrix of $\zeta$ indexed by $(0, \pi(1), \dots, \pi(t))$ and $\circ$ denotes the entrywise (Hadamard) product.

For a Borel probability measure $\Lambda$ on $\mathcal{C}(f)$, let $\Lambda_{S, \pi, b}$ denote the pushforward probability measure on $\mathbb{R}^{(t+1) \times (t+1)}$ under the continuous map $\zeta \mapsto \zeta_{S, \pi, b}$ (KTW Definition `cvxptppred:dfn`, L1471–1484).

- **Symmetric family $\mathcal{F}_{\mathrm{sym}}$ (KTW Definition 1.1 `def:chars`, L322–333; Theorem `sdp:thm`, L1506–1526):** $f \in \mathcal{F}_{\mathrm{sym}}$ if and only if there exists a Borel probability measure $\Lambda$ on $\mathcal{C}(f)$ such that for every $t \in \{1, \dots, k\}$, the signed Borel measure on $\mathbb{R}^{(t+1) \times (t+1)}$
  $$\Lambda^{(t)} := \mathbb{E}_{|S| = t}\; \mathbb{E}_{\pi : [t] \to S}\; \mathbb{E}_{b \in \{-1, 1\}^t}\!\left[\left(\prod_{u=1}^t b_u\right) \widehat{f}(S)\, \Lambda_{S, \pi, b}\right]$$
  vanishes identically ($\Lambda^{(t)} \equiv 0$). Such a probability measure $\Lambda$ is called a **vanishing measure** on $\mathcal{C}(f)$. By KTW Theorem `sdp:thm` (L1506–1526), $f \in \mathcal{F}_{\mathrm{sym}}$ if and only if $\mathrm{Max\text{-}CSP}(f)$ is strongly approximation-resistant (UG-hard to weakly approximate, and by KTW §5 equivalent to standard approximation resistance) under the Unique Games Conjecture.

- **Partite family $\mathcal{F}_{\mathrm{part}}$ (KTW Definition 1.2 `def:charp`, L413–424):** $f \in \mathcal{F}_{\mathrm{part}}$ if and only if there exists a Borel probability measure $\Lambda$ on $\mathcal{C}(f)$ such that for every nonempty $S \subseteq [k]$ (fixing the canonical increasing bijection $\pi_S : [|S|] \to S$), the signed Borel measure
  $$\Lambda^{S} := \widehat{f}(S)\, \mathbb{E}_{b \in \{-1, 1\}^{|S|}}\!\left[\left(\prod_{u=1}^{|S|} b_u\right) \Lambda_{S, \pi_S, b}\right]$$
  vanishes identically.

A probability measure $\Lambda$ on $\mathcal{C}(f)$ is a **$1$-point measure** if $\Lambda = \delta_\zeta$ (the Dirac point mass at a single $\zeta \in \mathcal{C}(f)$), and more generally has finite support size $s = |\operatorname{supp}(\Lambda)|$ if $\Lambda = \sum_{r=1}^s \lambda_r \delta_{\zeta_r}$ with distinct $\zeta_1, \dots, \zeta_s \in \mathcal{C}(f)$ and $\lambda_r > 0$, $\sum_{r=1}^s \lambda_r = 1$.

---

## 2. Main Theorem: An Explicit 6-Ary Predicate Requiring Support Size 2

### 2.1 Definition of $f_6$

Write inputs in $\{-1, 1\}^6$ as $(x_1, x_2, x_3, y_1, y_2, z)$ (corresponding to coordinate indices $1, 2, 3, 4, 5, 6 \in [6]$ respectively). Partition $\{-1, 1\}^3$ for $(x_1, x_2, x_3)$ according to the pairwise sign triple $(x_1 x_2, x_1 x_3, x_2 x_3)$, and define $f_6 : \{-1, 1\}^6 \to \{0, 1\}$ to accept the disjoint union $f_6^{-1}(1) := C_0 \sqcup C_1 \sqcup C_2$, where:

- **Class $C_0$ ($16$ assignments):** $x_1 = x_2 = x_3$ (so $(x_1 x_2, x_1 x_3, x_2 x_3) = (+1, +1, +1)$), and $(y_1, y_2, z) \in \{-1, 1\}^3$ is arbitrary ($2 \times 8 = 16$).
- **Class $C_1$ ($4$ assignments):** $x_1 = x_2 = -x_3$ (so $(x_1 x_2, x_1 x_3, x_2 x_3) = (+1, -1, -1)$), and $y_1 y_2 = +1$, $z = +1$ ($2 \times 2 = 4$).
- **Class $C_2$ ($4$ assignments):** $x_1 = -x_2 = x_3$ (so $(x_1 x_2, x_1 x_3, x_2 x_3) = (-1, +1, -1)$), and $y_1 y_2 = -1$, $z = -1$ ($2 \times 2 = 4$).
- *(All $16$ assignments with $-x_1 = x_2 = x_3$, i.e., $(x_1 x_2, x_1 x_3, x_2 x_3) = (-1, -1, +1)$, are rejected.)*

Equivalently,
$$f_6(x_1, x_2, x_3, y_1, y_2, z) = \mathbf{1}[x_1 = x_2 = x_3] \;\vee\; \mathbf{1}[x_1 = x_2 = -x_3 \land y_1 = y_2 \land z = 1] \;\vee\; \mathbf{1}[x_1 = -x_2 = x_3 \land y_1 = -y_2 \land z = -1].$$
Clearly $|f_6^{-1}(1)| = 16 + 4 + 4 = 24$ and $\rho(f_6) = \frac{24}{64} = \frac{3}{8}$.

### 2.2 Main Result

> **Theorem 1.** For the $6$-ary Boolean predicate $f_6 : \{-1, 1\}^6 \to \{0, 1\}$ defined above:
> 1. $f_6 \in \mathcal{F}_{\mathrm{sym}}$: there exists an explicit $2$-point vanishing probability measure $\Lambda = \frac{1}{6}\delta_{\zeta_1} + \frac{5}{6}\delta_{\zeta_2}$ on $\mathcal{C}(f_6)$ satisfying $\Lambda^{(t)} \equiv 0$ for all $t \in \{1, 2, 3, 4, 5, 6\}$.
> 2. $f_6$ admits **no** $1$-point vanishing probability measure on $\mathcal{C}(f_6)$: for every $\zeta \in \mathcal{C}(f_6)$, the Dirac measure $\delta_\zeta$ fails $(\delta_\zeta)^{(2)} \equiv 0$.
>
> Consequently, the minimum support size of a vanishing measure on $\mathcal{C}(f_6)$ is strictly $2$, refuting $1$-point sufficiency for $\mathcal{F}_{\mathrm{sym}}$ (KTW `arXiv:1305.5500v2`, §1.2, L435–441).

The proof follows immediately from Lemmas 1, 2, and 3 below.

---

### 2.3 Lemma 1: Exact Fourier Expansion and Hyperplane Invariant of $f_6$

> **Lemma 1.**
> 1. The exact Fourier expansion of $f_6$ is
>    $$f_6(x_1, x_2, x_3, y_1, y_2, z) = \frac{3}{8} + \frac{1}{4} x_1 x_2 + \frac{1}{4} x_1 x_3 + \frac{1}{8} x_2 x_3 + \frac{1}{8} x_1 x_2 z - \frac{1}{8} x_1 x_3 z + \frac{1}{8} y_1 y_2 z + \frac{1}{8} x_1 x_2 y_1 y_2 - \frac{1}{8} x_1 x_3 y_1 y_2 - \frac{1}{8} x_2 x_3 y_1 y_2 z.$$
>    In particular, at level $t = 2$, the **only** nonzero Fourier coefficients of $f_6$ are
>    $$\widehat{f}_6(\{1, 2\}) = \frac{1}{4}, \qquad \widehat{f}_6(\{1, 3\}) = \frac{1}{4}, \qquad \widehat{f}_6(\{2, 3\}) = \frac{1}{8},$$
>    and $\widehat{f}_6(\{i, j\}) = 0$ for all other $12$ pairs $\{i, j\} \subseteq [6]$.
> 2. Every satisfying assignment $x = (x_1, x_2, x_3, y_1, y_2, z) \in f_6^{-1}(1)$ obeys $x_1 x_2 + x_1 x_3 - x_2 x_3 = +1$. Consequently, every moment matrix $\zeta \in \mathcal{C}(f_6)$ satisfies the linear hyperplane invariant
>    $$\zeta(1, 2) + \zeta(1, 3) - \zeta(2, 3) = +1.$$

**Proof.**
*(Part 1.)* Because $C_0, C_1, C_2$ are pairwise disjoint, $f_6 = \mathbf{1}_{C_0} + \mathbf{1}_{C_1} + \mathbf{1}_{C_2}$ pointwise on $\{-1, 1\}^6$. Expressing each indicator as a multilinear polynomial over $\{-1, 1\}^6$:
$$\mathbf{1}_{C_0} = \frac{1 + x_1 x_2 + x_1 x_3 + x_2 x_3}{4},$$
$$\mathbf{1}_{C_1} = \frac{1 + x_1 x_2 - x_1 x_3 - x_2 x_3}{4} \cdot \frac{1 + y_1 y_2}{2} \cdot \frac{1 + z}{2} = \frac{1 + x_1 x_2 - x_1 x_3 - x_2 x_3}{4}(A + B),$$
$$\mathbf{1}_{C_2} = \frac{1 - x_1 x_2 + x_1 x_3 - x_2 x_3}{4} \cdot \frac{1 - y_1 y_2}{2} \cdot \frac{1 - z}{2} = \frac{1 - x_1 x_2 + x_1 x_3 - x_2 x_3}{4}(A - B),$$
where $A := \frac{1 + y_1 y_2 z}{4}$ and $B := \frac{z + y_1 y_2}{4}$. Adding $\mathbf{1}_{C_1}$ and $\mathbf{1}_{C_2}$, the cross terms with opposite signs cancel cleanly:
$$\mathbf{1}_{C_1} + \mathbf{1}_{C_2} = \frac{1 - x_2 x_3}{2} \cdot \frac{1 + y_1 y_2 z}{4} + \frac{x_1 x_2 - x_1 x_3}{2} \cdot \frac{z + y_1 y_2}{4}.$$
Expanding and adding $\mathbf{1}_{C_0} = \frac{1}{4} + \frac{1}{4} x_1 x_2 + \frac{1}{4} x_1 x_3 + \frac{1}{4} x_2 x_3$:
- Constant term: $\frac{1}{4} + \frac{1}{8} = \frac{3}{8}$.
- Degree-$2$ terms: $\frac{1}{4} x_1 x_2 + \frac{1}{4} x_1 x_3 + \left(\frac{1}{4} - \frac{1}{8}\right) x_2 x_3 = \frac{1}{4} x_1 x_2 + \frac{1}{4} x_1 x_3 + \frac{1}{8} x_2 x_3$.
- Degree-$3$ terms: $+\frac{1}{8} x_1 x_2 z - \frac{1}{8} x_1 x_3 z + \frac{1}{8} y_1 y_2 z$.
- Degree-$4$ terms: $+\frac{1}{8} x_1 x_2 y_1 y_2 - \frac{1}{8} x_1 x_3 y_1 y_2$.
- Degree-$5$ term: $-\frac{1}{8} x_2 x_3 y_1 y_2 z$.
- Degree-$1$ and degree-$6$ terms: $0$.

By uniqueness of the Fourier expansion on $\{-1, 1\}^6$, this gives all $64$ Fourier coefficients of $f_6$.

*(Part 2.)* Evaluating $x_1 x_2 + x_1 x_3 - x_2 x_3$ on each class of $f_6^{-1}(1) = C_0 \sqcup C_1 \sqcup C_2$:
- On $C_0$: $(+1) + (+1) - (+1) = +1$.
- On $C_1$: $(+1) + (-1) - (-1) = +1$.
- On $C_2$: $(-1) + (+1) - (-1) = +1$.

For any $\zeta = \zeta(\nu) \in \mathcal{C}(f_6)$ with $\nu \in \mathcal{D}(f_6)$, linearity of expectation gives
$$\zeta(1, 2) + \zeta(1, 3) - \zeta(2, 3) = \mathbb{E}_{x \sim \nu}[x_1 x_2 + x_1 x_3 - x_2 x_3] = +1. \qquad \square$$

---

### 2.4 Lemma 2: Existence of a 2-Point Vanishing Measure on $\mathcal{C}(f_6)$

> **Lemma 2.** Let $\nu_1 := \mathrm{Unif}(C_0)$ and $\nu_2 := \mathrm{Unif}(C_1 \sqcup C_2)$ in $\mathcal{D}(f_6)$, and set $\zeta_1 := \zeta(\nu_1) \in \mathcal{C}(f_6)$ and $\zeta_2 := \zeta(\nu_2) \in \mathcal{C}(f_6)$. Then $\zeta_1 \neq \zeta_2$, and the $2$-point probability measure
> $$\Lambda := \frac{1}{6}\delta_{\zeta_1} + \frac{5}{6}\delta_{\zeta_2}$$
> vanishes identically on $\mathcal{C}(f_6)$: $\Lambda^{(t)} \equiv 0$ for every $t \in \{1, 2, 3, 4, 5, 6\}$. Thus $f_6 \in \mathcal{F}_{\mathrm{sym}}$.

**Proof.**
First we compute all entries of $\zeta_1$ and $\zeta_2$:

- **Entries of $\zeta_1 = \zeta(\nu_1)$:** Under $\nu_1 = \mathrm{Unif}(C_0)$, $(x_1, x_2, x_3)$ is uniform on $\{(+1, +1, +1), (-1, -1, -1)\}$ independently of $(y_1, y_2, z) \sim \mathrm{Unif}(\{-1, 1\}^3)$. Hence:
  - $\zeta_1(0, i) = 0$ for all $i \in [6]$,
  - $\zeta_1(1, 2) = \zeta_1(1, 3) = \zeta_1(2, 3) = +1$,
  - $\zeta_1(i, j) = 0$ for all distinct $i, j \in [6]$ with $\{i, j\} \not\subseteq \{1, 2, 3\}$.

- **Entries of $\zeta_2 = \zeta(\nu_2)$:** The support $C_1 \sqcup C_2$ consists of $8$ assignments: $4$ in $C_1$ (where $(x_1, x_2, x_3) \in \{\pm(1, 1, -1)\}$ and $(y_1, y_2, z) \in \{(1, 1, 1), (-1, -1, 1)\}$) and $4$ in $C_2$ (where $(x_1, x_2, x_3) \in \{\pm(1, -1, 1)\}$ and $(y_1, y_2, z) \in \{(1, -1, -1), (-1, 1, -1)\}$).
  1. *Zero biases and zero cross-block correlations:* The involution $(x_1, x_2, x_3, y_1, y_2, z) \mapsto (-x_1, -x_2, -x_3, y_1, y_2, z)$ preserves both $C_1$ and $C_2$, so $\mathbb{E}_{\nu_2}[x_u] = 0$ for $u \in \{1, 2, 3\}$ and $\mathbb{E}_{\nu_2}[x_u w_v] = 0$ for all $u \in \{1, 2, 3\}$ and $w_v \in \{y_1, y_2, z\}$ ($v \in \{4, 5, 6\}$).
  2. *Pairwise independence of $(y_1, y_2, z)$:* Under $\nu_2$, the marginal of $(y_1, y_2, z)$ is uniform on the $4$-element parity set $\{(1, 1, 1), (-1, -1, 1), (1, -1, -1), (-1, 1, -1)\} = \{y_1 y_2 z = +1\}$, which is balanced and pairwise independent. Hence $\zeta_2(0, v) = 0$ for $v \in \{4, 5, 6\}$ and $\zeta_2(4, 5) = \zeta_2(4, 6) = \zeta_2(5, 6) = 0$.
  3. *Correlations inside $\{1, 2, 3\}$:* Since $C_1$ and $C_2$ each carry weight $\frac{1}{2}$ under $\nu_2$:
     $$\zeta_2(1, 2) = \tfrac{1}{2}(+1) + \tfrac{1}{2}(-1) = 0, \qquad \zeta_2(1, 3) = \tfrac{1}{2}(-1) + \tfrac{1}{2}(+1) = 0, \qquad \zeta_2(2, 3) = \tfrac{1}{2}(-1) + \tfrac{1}{2}(-1) = -1.$$

Thus $\zeta_1(2, 3) = +1 \neq -1 = \zeta_2(2, 3)$ (so $\zeta_1 \neq \zeta_2$), and on **both** $\zeta \in \{\zeta_1, \zeta_2\}$:
- all first moments vanish ($\zeta(0, i) = 0$ for all $i \in [6]$), and
- every coordinate $j \in \{4, 5, 6\}$ is completely decoupled ($\zeta(0, j) = 0$ and $\zeta(j, i) = 0$ for all $i \in [6] \setminus \{j\}$).

We now verify $\Lambda^{(t)} \equiv 0$ for all $t \in \{1, 2, 3, 4, 5, 6\}$:

1. **Odd levels $t \in \{1, 3, 5\}$:** Fix $\zeta \in \{\zeta_1, \zeta_2\}$, any $S \subseteq [6]$ of odd size $t$, and any bijection $\pi : [t] \to S$. For every $b \in \{-1, 1\}^t$, replacing $b$ by $-b$ leaves $\zeta_{S, \pi, b}$ strictly unchanged:
   $$(\zeta_{S, \pi, -b})(0, u) = -b_u\,\zeta(0, \pi(u)) = 0 = (\zeta_{S, \pi, b})(0, u),$$
   $$(\zeta_{S, \pi, -b})(u, v) = (-b_u)(-b_v)\,\zeta(\pi(u), \pi(v)) = b_u b_v\,\zeta(\pi(u), \pi(v)) = (\zeta_{S, \pi, b})(u, v).$$
   Meanwhile $\prod_{u=1}^t (-b_u) = (-1)^t \prod_{u=1}^t b_u = -\prod_{u=1}^t b_u$. Pairing $b$ with $-b$ shows that $\mathbb{E}_{b \in \{-1,1\}^t}[(\prod_{u=1}^t b_u)\,\delta_{\zeta_{S, \pi, b}}] \equiv 0$ term by term, so $\Lambda^{(1)} \equiv \Lambda^{(3)} \equiv \Lambda^{(5)} \equiv 0$.

2. **Even levels $t \in \{4, 6\}$:** Fix $\zeta \in \{\zeta_1, \zeta_2\}$, any $S \subseteq [6]$ of size $t \in \{4, 6\}$, and any bijection $\pi : [t] \to S$. Since $|\{1, 2, 3\}| = 3 < t$, there exists an index $j^* \in S \cap \{4, 5, 6\}$. Let $u^* := \pi^{-1}(j^*) \in [t]$. Because $j^*$ is decoupled in $\zeta$, every off-diagonal entry in row/column $u^*$ of $\zeta_{S, \pi, b}$ is $0$ (and the diagonal entry $(u^*, u^*)$ is $1$). Hence the involution $b \mapsto b'$ that negates only coordinate $u^*$ ($b'_{u^*} = -b_{u^*}$, $b'_u = b_u$ for $u \neq u^*$) satisfies $\zeta_{S, \pi, b'} = \zeta_{S, \pi, b}$ while $\prod_{u=1}^t b'_u = -\prod_{u=1}^t b_u$. Pairing $b$ with $b'$ shows $\mathbb{E}_b[(\prod_{u=1}^t b_u)\,\delta_{\zeta_{S, \pi, b}}] \equiv 0$ term by term, so $\Lambda^{(4)} \equiv \Lambda^{(6)} \equiv 0$.

3. **Level $t = 2$:** Define the two $3 \times 3$ symmetric matrices
   $$M_+ := \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}, \qquad M_- := \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & -1 \\ 0 & -1 & 1 \end{pmatrix}.$$
   For $\zeta \in \{\zeta_1, \zeta_2\}$ (zero biases) and any pair $S = \{i, j\} \subseteq [6]$ ($i < j$), the symmetry of $\zeta$ gives $(\zeta_{S, \pi, b})(1, 2) = b_1 b_2\,\zeta(i, j)$ for both bijections $\pi : [2] \to S$, while $(\zeta_{S, \pi, b})(0, 1) = (\zeta_{S, \pi, b})(0, 2) = 0$. Averaging over the $4$ sign vectors $b \in \{-1, 1\}^2$ (two with $b_1 b_2 = +1$, two with $b_1 b_2 = -1$):
   $$\mathbb{E}_{\pi : [2] \to S}\,\mathbb{E}_{b \in \{-1, 1\}^2}\!\left[b_1 b_2\,\delta_{\zeta_{S, \pi, b}}\right] = \begin{cases} 0 & \text{if } \zeta(i, j) = 0, \\ +\frac{1}{2}(\delta_{M_+} - \delta_{M_-}) & \text{if } \zeta(i, j) = +1, \\ -\frac{1}{2}(\delta_{M_+} - \delta_{M_-}) & \text{if } \zeta(i, j) = -1. \end{cases}$$
   By Lemma 1(1), only $S \in \{\{1, 2\}, \{1, 3\}, \{2, 3\}\}$ have nonzero $\widehat{f}_6(S)$, with values $\frac{1}{4}, \frac{1}{4}, \frac{1}{8}$ respectively. Summing over all $\binom{6}{2} = 15$ pairs:
   - At $\zeta_1$ (where $\zeta_1(1, 2) = \zeta_1(1, 3) = \zeta_1(2, 3) = +1$):
     $$15\cdot (\delta_{\zeta_1})^{(2)} = \left(\frac{1}{4} + \frac{1}{4} + \frac{1}{8}\right) \cdot \frac{1}{2}\big(\delta_{M_+} - \delta_{M_-}\big) = \frac{5}{16}\big(\delta_{M_+} - \delta_{M_-}\big).$$
   - At $\zeta_2$ (where $\zeta_2(1, 2) = \zeta_2(1, 3) = 0$ and $\zeta_2(2, 3) = -1$):
     $$15\cdot (\delta_{\zeta_2})^{(2)} = \left(-\frac{1}{8}\right) \cdot \frac{1}{2}\big(\delta_{M_+} - \delta_{M_-}\big) = -\frac{1}{16}\big(\delta_{M_+} - \delta_{M_-}\big).$$
   Therefore, for $\Lambda = \frac{1}{6}\delta_{\zeta_1} + \frac{5}{6}\delta_{\zeta_2}$,
   $$15\cdot \Lambda^{(2)} = \left(\frac{1}{6}\cdot\frac{5}{16} + \frac{5}{6}\cdot\left(-\frac{1}{16}\right)\right)\big(\delta_{M_+} - \delta_{M_-}\big) = \left(\frac{5}{96} - \frac{5}{96}\right)\big(\delta_{M_+} - \delta_{M_-}\big) \equiv 0.$$

Thus $\Lambda^{(t)} \equiv 0$ for every $t \in \{1, 2, 3, 4, 5, 6\}$, proving $f_6 \in \mathcal{F}_{\mathrm{sym}}$. $\square$

---

### 2.5 Lemma 3: Impossibility of Any 1-Point Vanishing Measure on $\mathcal{C}(f_6)$

> **Lemma 3.** No single point $\zeta \in \mathcal{C}(f_6)$ satisfies $(\delta_\zeta)^{(2)} \equiv 0$. In particular, $f_6$ admits no $1$-point vanishing probability measure on $\mathcal{C}(f_6)$.

**Proof.**
Let $\zeta \in \mathcal{C}(f_6)$ be arbitrary (with **no** assumption on the first moments $\zeta(0, i)$), and suppose for contradiction that $(\delta_\zeta)^{(2)} \equiv 0$ as a signed Borel measure on $\mathbb{R}^{3 \times 3}$.

Consider the continuous (hence Borel measurable) projection $\Phi : \mathbb{R}^{3 \times 3} \to \mathbb{R}$ extracting the $(1, 2)$-entry: $\Phi(M) := M(1, 2)$. Since $(\delta_\zeta)^{(2)} \equiv 0$, its pushforward signed Borel measure $\Phi_*\!\left((\delta_\zeta)^{(2)}\right)$ on $\mathbb{R}$ vanishes identically.

For any pair $S = \{i, j\} \subseteq [6]$ ($i < j$), either bijection $\pi : [2] \to S$, and any sign vector $b = (b_1, b_2) \in \{-1, 1\}^2$, symmetry of $\zeta$ gives
$$\Phi(\zeta_{S, \pi, b}) = (\zeta_{S, \pi, b})(1, 2) = b_1 b_2\,\zeta(\pi(1), \pi(2)) = b_1 b_2\,\zeta(i, j).$$
Averaging $(b_1 b_2)\,\delta_{b_1 b_2\,\zeta(i, j)}$ over the $4$ choices of $b \in \{-1, 1\}^2$ (two with $b_1 b_2 = +1$ and two with $b_1 b_2 = -1$) and both $\pi : [2] \to S$ gives $\frac{1}{2}\big(\delta_{\zeta(i, j)} - \delta_{-\zeta(i, j)}\big)$. By Lemma 1(1), only $\{1, 2\}, \{1, 3\}, \{2, 3\}$ have nonzero Fourier coefficients ($\frac{1}{4}, \frac{1}{4}, \frac{1}{8}$ respectively). Setting $a := \zeta(1, 2)$, $b := \zeta(1, 3)$, $c := \zeta(2, 3)$, we obtain
$$0 \equiv 240 \cdot \Phi_*\!\left((\delta_\zeta)^{(2)}\right) = 8\left[\frac{1}{4}(\delta_a - \delta_{-a}) + \frac{1}{4}(\delta_b - \delta_{-b}) + \frac{1}{8}(\delta_c - \delta_{-c})\right] =: \eta,$$
where
$$\eta := 2(\delta_a - \delta_{-a}) + 2(\delta_b - \delta_{-b}) + (\delta_c - \delta_{-c}) \equiv 0$$
as a signed measure on $\mathbb{R}$. For every real number $r > 0$, since $r \neq -r$, evaluating $\eta$ on the singleton $\{r\}$ yields
$$0 = \eta(\{r\}) = 2\big(\mathbf{1}[a = r] - \mathbf{1}[a = -r]\big) + 2\big(\mathbf{1}[b = r] - \mathbf{1}[b = -r]\big) + \big(\mathbf{1}[c = r] - \mathbf{1}[c = -r]\big).$$
- **Step 1 ($c = 0$):** Suppose $c \neq 0$, and take $r := |c| > 0$. Then $\mathbf{1}[c = r] - \mathbf{1}[c = -r] = \operatorname{sgn}(c) \in \{-1, +1\}$ is odd, while $2(\mathbf{1}[a = r] - \mathbf{1}[a = -r]) + 2(\mathbf{1}[b = r] - \mathbf{1}[b = -r])$ is an even integer. Hence $\eta(\{r\}) \equiv 1 \pmod 2$, contradicting $\eta(\{r\}) = 0$. Therefore $c = 0$.
- **Step 2 ($a + b = 0$):** Substituting $c = 0$ into $\eta \equiv 0$ and dividing by $2$ gives $(\delta_a - \delta_{-a}) + (\delta_b - \delta_{-b}) \equiv 0$. If $a = 0$, then $\delta_b - \delta_{-b} \equiv 0$, forcing $b = 0$ (otherwise evaluating at $\{|b|\}$ gives $\operatorname{sgn}(b) = 0$), so $a + b = 0$. If $a \neq 0$, evaluating at $r := |a| > 0$ gives $\operatorname{sgn}(a) + \big(\mathbf{1}[b = |a|] - \mathbf{1}[b = -|a|]\big) = 0$, which forces $b = -a$, so again $a + b = 0$.

Hence $a + b - c = 0$, directly contradicting Lemma 1(2) ($\zeta(1, 2) + \zeta(1, 3) - \zeta(2, 3) = +1$). $\square$

---

### 2.6 Corollaries: Every Arity $k \ge 6$, Potechin's Question, and Separation from $\mathcal{F}_{\mathrm{part}}$

> **Corollary 1 (Every Arity $k \ge 6$ and Resolution of Potechin *STOC 2019* §10 Item 5).** For every integer $k \ge 6$, define $f_k : \{-1, 1\}^k \to \{0, 1\}$ by $f_k(x_1, \dots, x_6, w_1, \dots, w_{k-6}) := f_6(x_1, \dots, x_6)$. Then:
> 1. $f_k \in \mathcal{F}_{\mathrm{sym}}$ (so $\mathrm{Max\text{-}CSP}(f_k)$ is strongly approximation-resistant / UG-hard to weakly approximate under UGC),
> 2. $\mathcal{C}(f_k)$ supports an explicit $2$-point vanishing measure, and
> 3. no $1$-point vanishing measure exists on $\mathcal{C}(f_k)$.
>
> In particular, the first question in Potechin (`arXiv:1807.04421v2`, §10, item 5) is answered in the **affirmative**.

**Proof.**
Adding $k - 6$ dummy variables leaves the Fourier coefficient $\widehat{f}_k(S)$ equal to $\widehat{f}_6(S)$ for $S \subseteq \{1, \dots, 6\}$ and equal to $0$ whenever $S \not\subseteq \{1, \dots, 6\}$. Likewise, every satisfying assignment of $f_k$ still obeys $x_1 x_2 + x_1 x_3 - x_2 x_3 = +1$, so Lemma 3's pushforward $\Phi_*\!\left((\delta_\zeta)^{(2)}\right)$ yields the identical signed measure $\eta$ up to the positive scalar $\binom{k}{2} / \binom{6}{2}$ and rules out any $1$-point vanishing measure on $\mathcal{C}(f_k)$. On the positive side, lifting $\nu_1, \nu_2$ to $\tilde{\nu}_m := \nu_m \times \mathrm{Unif}(\{-1, 1\}^{k-6}) \in \mathcal{D}(f_k)$ ($m = 1, 2$) produces moment matrices $\tilde{\zeta}_1, \tilde{\zeta}_2 \in \mathcal{C}(f_k)$ whose restrictions to $\{0, 1, \dots, 6\}$ equal $\zeta_1, \zeta_2$ and in which all dummy coordinates $7, \dots, k$ are decoupled; since $\widehat{f}_k(S) = 0$ whenever $S \not\subseteq \{1, \dots, 6\}$, $\tilde{\Lambda} := \frac{1}{6}\delta_{\tilde{\zeta}_1} + \frac{5}{6}\delta_{\tilde{\zeta}_2}$ satisfies $\tilde{\Lambda}^{(t)} = \frac{\binom{6}{t}}{\binom{k}{t}} \Lambda^{(t)} \equiv 0$ for $1 \le t \le 6$ and $\tilde{\Lambda}^{(t)} \equiv 0$ trivially for $t > 6$. Finally, KTW Theorem `sdp:thm` (L1506–1526) shows that $f_k \in \mathcal{F}_{\mathrm{sym}}$ is strongly approximation-resistant (UG-hard to weakly approximate under UGC). $\square$

> **Proposition 1 ($f_6 \in \mathcal{F}_{\mathrm{sym}} \setminus \mathcal{F}_{\mathrm{part}}$).** The predicate $f_6$ does **not** belong to the partite family $\mathcal{F}_{\mathrm{part}}$ (KTW Definition 1.2): no probability measure $\Lambda$ on $\mathcal{C}(f_6)$ (of any support size) satisfies $\Lambda^{S} \equiv 0$ for all nonempty $S \subseteq [6]$.

**Proof.**
Suppose $\Lambda$ is a probability measure on $\mathcal{C}(f_6)$ satisfying $\Lambda^{S} \equiv 0$ for all nonempty $S \subseteq [6]$. For any pair $S = \{i, j\}$ ($i < j$) with $\widehat{f}_6(S) \neq 0$, integrating the continuous bounded function $M \mapsto M(1, 2)$ against the signed measure $\Lambda^{S} \equiv 0$ yields
$$0 = \int_{\mathbb{R}^{3 \times 3}} M(1, 2)\,d\Lambda^{S}(M) = \widehat{f}_6(S)\, \mathbb{E}_{\zeta \sim \Lambda}\,\mathbb{E}_{b \in \{-1, 1\}^2}\!\left[(b_1 b_2)\cdot (b_1 b_2\,\zeta(i, j))\right] = \widehat{f}_6(S)\,\mathbb{E}_{\zeta \sim \Lambda}[\zeta(i, j)].$$
Since $\widehat{f}_6(\{1, 2\}) = \frac{1}{4}$, $\widehat{f}_6(\{1, 3\}) = \frac{1}{4}$, and $\widehat{f}_6(\{2, 3\}) = \frac{1}{8}$ are all nonzero, we must have $\mathbb{E}_{\Lambda}[\zeta(1, 2)] = \mathbb{E}_{\Lambda}[\zeta(1, 3)] = \mathbb{E}_{\Lambda}[\zeta(2, 3)] = 0$. Yet taking the expectation of Lemma 1(2) ($\zeta(1, 2) + \zeta(1, 3) - \zeta(2, 3) = +1$) under $\Lambda$ yields $\mathbb{E}_{\Lambda}[\zeta(1, 2)] + \mathbb{E}_{\Lambda}[\zeta(1, 3)] - \mathbb{E}_{\Lambda}[\zeta(2, 3)] = +1$, a contradiction. $\square$

*(Remark: Proposition 1 clarifies the exact geometric mechanism behind Theorem 1: cross-subset cancellation between $\{1, 2\}, \{1, 3\}, \{2, 3\}$ at level $t = 2$ makes $f_6$ belong to $\mathcal{F}_{\mathrm{sym}}$, while the odd Fourier-weight parity $(2, 2, 1)$ combined with the hyperplane invariant $\zeta(1, 2) + \zeta(1, 3) - \zeta(2, 3) = +1$ forces this cancellation to occur across at least two distinct points in $\mathcal{C}(f_6)$.)*

---

## 3. Direct Resolution of KTW's Specific Test Cases (`ah2` Example 8.7 and $\mathrm{GLST}^+$)

In `arXiv:1305.5500v2` §1.2 (L442–446), Khot, Tulsiani, and Worah specifically highlighted Austrin–Håstad's arity-$4$ predicate (`arXiv:1204.5662`, `journal3.tex` Example 8.7, L1526–1543) as a candidate that *"would perhaps require a combination of more than one point."* We show below that **both** Example 8.7 and the all-nonzero-Fourier arity-$4$ predicate $\mathrm{GLST}^+$ (`journal3.tex`, Examples 8.4/8.6, L1437–1524) in fact admit explicit **$1$-point** vanishing measures on $\mathcal{C}(P)$ despite supporting no pairwise-independent distribution ($0 \notin \mathcal{C}(P)$).

### 3.1 Proposition 2: Austrin–Håstad Example 8.7 Admits a 1-Point Vanishing Measure in $\mathcal{F}_{\mathrm{part}} \subseteq \mathcal{F}_{\mathrm{sym}}$

> **Proposition 2.** Let $P_{8.7} : \{-1, 1\}^4 \to \{0, 1\}$ be Austrin–Håstad's predicate (`arXiv:1204.5662`, Example 8.7, `journal3.tex` L1534):
> $$P_{8.7}(x_1, x_2, x_3, x_4) = \frac{1}{2} + \frac{x_1}{4} - \frac{x_1 x_4}{4} - \frac{x_1 x_2 x_3}{4} - \frac{x_1 x_2 x_3 x_4}{4}.$$
> Then:
> 1. $P_{8.7}$ does not support a pairwise-independent distribution: $0 \notin \mathcal{C}(P_{8.7})$ (indeed, $x_1 + x_4 - x_1 x_4 = +1$ on all $8$ accepting assignments).
> 2. Let $\nu_{\mathrm{AH}} := \mathrm{Unif}\{x \in \{-1, 1\}^4 : x_1 x_2 x_3 = -1,\; x_4 = +1\} \in \mathcal{D}(P_{8.7})$ (the exact distribution in `journal3.tex` L1537) and $\zeta_{\mathrm{AH}} := \zeta(\nu_{\mathrm{AH}}) \in \mathcal{C}(P_{8.7})$. Then the **$1$-point** Dirac measure $\Lambda = \delta_{\zeta_{\mathrm{AH}}}$ vanishes identically in **both** $\mathcal{F}_{\mathrm{part}}$ (for all nonempty $S \subseteq [4]$) and $\mathcal{F}_{\mathrm{sym}}$ (for all $t \in \{1, 2, 3, 4\}$).

**Proof.**
Direct evaluation of the polynomial shows $P_{8.7}(x) = \frac{1 - x_1 x_2 x_3}{2}$ when $x_4 = +1$, and $P_{8.7}(x) = \frac{1 + x_1}{2}$ when $x_4 = -1$; hence $P_{8.7}$ is $\{0, 1\}$-valued with $|P_{8.7}^{-1}(1)| = 8$, and every $x \in P_{8.7}^{-1}(1)$ satisfies $(1 - x_1)(1 - x_4) = 0$, i.e., $x_1 + x_4 - x_1 x_4 = +1$. Taking expectation over any $\nu \in \mathcal{D}(P_{8.7})$ gives $\zeta(0, 1) + \zeta(0, 4) - \zeta(1, 4) = +1 \neq 0$, so the zero-off-diagonal matrix $I_5$ (i.e., $0$ in moment-vector coordinates) does not lie in $\mathcal{C}(P_{8.7})$.

For $\nu_{\mathrm{AH}}$ (uniform on the $4$ accepting strings with $x_1 x_2 x_3 = -1$ and $x_4 = +1$), the marginal $(x_1, x_2, x_3)$ is uniform on the pairwise-independent parity set $\{x_1 x_2 x_3 = -1\}$ and $x_4 \equiv +1$. Hence $\zeta_{\mathrm{AH}}(0, 4) = +1$, $\zeta_{\mathrm{AH}}(0, i) = 0$ for $i \in \{1, 2, 3\}$, and $\zeta_{\mathrm{AH}}(i, j) = 0$ for all distinct $i, j \in [4]$. In particular, coordinate $1$ is completely decoupled in $\zeta_{\mathrm{AH}}$ ($\zeta_{\mathrm{AH}}(0, 1) = 0$ and $\zeta_{\mathrm{AH}}(1, j) = 0$ for all $j \neq 1$).

Observe that **every** nonempty subset $S \subseteq [4]$ with $\widehat{P}_{8.7}(S) \neq 0$ — namely $\{1\}, \{1, 4\}, \{1, 2, 3\}, \{1, 2, 3, 4\}$ — contains coordinate $1$. For any such $S$ and any bijection $\pi : [|S|] \to S$, flipping the sign $b_{\pi^{-1}(1)} \mapsto -b_{\pi^{-1}(1)}$ leaves $(\zeta_{\mathrm{AH}})_{S, \pi, b}$ invariant while negating $\prod_{u} b_u$. Pairing $b$ with its flipped partner yields $\mathbb{E}_b[(\prod_u b_u)\,\delta_{(\zeta_{\mathrm{AH}})_{S, \pi, b}}] \equiv 0$ for every $S$ with $\widehat{P}_{8.7}(S) \neq 0$ and every $\pi$. Thus $(\delta_{\zeta_{\mathrm{AH}}})^S \equiv 0$ for all nonempty $S \subseteq [4]$ (so $P_{8.7} \in \mathcal{F}_{\mathrm{part}}$) and $(\delta_{\zeta_{\mathrm{AH}}})^{(t)} \equiv 0$ for all $t \in \{1, 2, 3, 4\}$ (so $P_{8.7} \in \mathcal{F}_{\mathrm{sym}}$). $\square$

---

### 3.2 Proposition 3: $\mathrm{GLST}^+$ Admits an Explicit 1-Point Vanishing Measure in $\mathcal{F}_{\mathrm{sym}}$

> **Proposition 3.** Let $P_{\mathrm{GLST}^+} : \{-1, 1\}^4 \to \{0, 1\}$ be Austrin–Håstad's predicate (`arXiv:1204.5662`, Examples 8.4/8.6, `journal3.tex` L1437–1524):
> $$P_{\mathrm{GLST}^+}(x_1, x_2, x_3, x_4) := \mathrm{GLST}(x_1, x_2, x_3, x_4) \;\vee\; (x_1 = x_2 = x_3 = x_4 = +1),$$
> where $\mathrm{GLST}(x) = \mathbf{1}[x_1 = -1 \land x_2 \neq x_3] \vee \mathbf{1}[x_1 = +1 \land x_2 \neq x_4]$. Then:
> 1. $|P_{\mathrm{GLST}^+}^{-1}(1)| = 9$, all $16$ Fourier coefficients of $P_{\mathrm{GLST}^+}$ are nonzero, and $0 \notin \mathcal{C}(P_{\mathrm{GLST}^+})$ (every accepting assignment satisfies the exact hyperplane identity $(x_2 x_3 + x_2 x_4 + x_3 x_4) - (2 x_2 + x_3 + x_4 - x_1 x_3 + x_1 x_4) = -1$).
> 2. Although Austrin–Håstad's distribution $\nu_{\mathrm{AH}}$ (`journal3.tex` L1510, with $\zeta_{\mathrm{AH}}(3, 4) = -1$ and all other off-diagonals $0$) fails KTW vanishing at $t = 2$, the explicit distribution $\nu^* \in \mathcal{D}(P_{\mathrm{GLST}^+})$ supported on $6$ accepting assignments:
>    $$\nu^*(-1, -1, 1, -1) = \tfrac{1}{4},\quad \nu^*(-1, 1, -1, -1) = \tfrac{1}{8},\quad \nu^*(-1, 1, -1, 1) = \tfrac{1}{8},$$
>    $$\nu^*(1, -1, -1, 1) = \tfrac{1}{4},\quad \nu^*(1, 1, 1, -1) = \tfrac{1}{8},\quad \nu^*(1, 1, 1, 1) = \tfrac{1}{8}$$
>    yields the moment matrix $\zeta^* := \zeta(\nu^*) \in \mathcal{C}(P_{\mathrm{GLST}^+})$ with zero biases ($\zeta^*(0, i) = 0$ for all $i \in [4]$), $\zeta^*(1, 4) = +\frac{1}{2}$, $\zeta^*(3, 4) = -\frac{1}{2}$, and $\zeta^*(i, j) = 0$ for all other $4$ pairs; its **$1$-point** Dirac measure $\Lambda = \delta_{\zeta^*}$ vanishes identically across all levels $t \in \{1, 2, 3, 4\}$.

**Proof.**
*(Part 1.)* Since $|P_{\mathrm{GLST}^+}^{-1}(1)| = 9$ is odd, $16\,\widehat{P}_{\mathrm{GLST}^+}(S) = \sum_{x \in P_{\mathrm{GLST}^+}^{-1}(1)} \prod_{i \in S} x_i \equiv 9 \equiv 1 \pmod 2$, so every $\widehat{P}_{\mathrm{GLST}^+}(S)$ is nonzero. On all $8$ assignments of $\mathrm{GLST}^{-1}(1)$: (i) $x_2 x_3 + x_2 x_4 + x_3 x_4 = -1$ (since $x_2, x_3, x_4$ are not all equal), and (ii) $(1 - x_1)(x_2 + x_3) + (1 + x_1)(x_2 + x_4) = 0$, i.e., $2 x_2 + x_3 + x_4 - x_1 x_3 + x_1 x_4 = 0$; hence their difference equals $-1 - 0 = -1$. On the $9$-th assignment $(1, 1, 1, 1)$, the difference is $(1 + 1 + 1) - (2 + 1 + 1 - 1 + 1) = 3 - 4 = -1$. Taking expectation over any $\nu \in \mathcal{D}(P_{\mathrm{GLST}^+})$ yields a linear combination of entries of $\zeta(\nu)$ equal to $-1 \neq 0$, proving $0 \notin \mathcal{C}(P_{\mathrm{GLST}^+})$.

*(Part 2.)* Every point in $\operatorname{supp}(\nu^*)$ satisfies $P_{\mathrm{GLST}^+}$, and the weights sum to $\frac{1}{4} + \frac{1}{8} + \frac{1}{8} + \frac{1}{4} + \frac{1}{8} + \frac{1}{8} = 1$. Direct arithmetic confirms $\zeta^*(0, i) = 0$ for all $i \in [4]$, $\zeta^*(1, 4) = +\frac{1}{2}$, $\zeta^*(3, 4) = -\frac{1}{2}$, and $\zeta^*(1, 2) = \zeta^*(1, 3) = \zeta^*(2, 3) = \zeta^*(2, 4) = 0$.
- **Odd levels $t \in \{1, 3\}$:** All first moments are $0$, so pairing $b$ with $-b$ gives $(\delta_{\zeta^*})^{(1)} \equiv (\delta_{\zeta^*})^{(3)} \equiv 0$.
- **Level $t = 4$:** Coordinate $2$ is completely decoupled in $\zeta^*$ ($\zeta^*(0, 2) = 0$ and $\zeta^*(2, j) = 0$ for all $j \neq 2$). Since the unique $4$-subset $S = \{1, 2, 3, 4\}$ contains $2$, flipping $b_{\pi^{-1}(2)}$ leaves $\zeta^*_{S, \pi, b}$ unchanged and negates $\prod_{u=1}^4 b_u$, so $(\delta_{\zeta^*})^{(4)} \equiv 0$.
- **Level $t = 2$:** From `journal3.tex` L1415, $\mathrm{GLST}(x) = \frac{1}{2} - \frac{1}{4} x_2 x_3 - \frac{1}{4} x_2 x_4 + \frac{1}{4} x_1 x_2 x_3 - \frac{1}{4} x_1 x_2 x_4$ has zero Fourier weight on $\{1, 4\}$ and $\{3, 4\}$. Adding the disjoint indicator $\mathbf{1}[x = (1, 1, 1, 1)] = \frac{1}{16}\prod_{i=1}^4 (1 + x_i)$ contributes $+\frac{1}{16}$ to every subset, giving
  $$\widehat{P}_{\mathrm{GLST}^+}(\{1, 4\}) = \widehat{P}_{\mathrm{GLST}^+}(\{3, 4\}) = +\frac{1}{16}.$$
  Since all four other pairs have zero correlation in $\zeta^*$, only $\{1, 4\}$ (with correlation $+\frac{1}{2}$) and $\{3, 4\}$ (with correlation $-\frac{1}{2}$) contribute to $(\delta_{\zeta^*})^{(2)}$. Writing $M(\pm \tfrac{1}{2})$ for the zero-bias $3 \times 3$ moment matrix with off-diagonal correlation $\pm \frac{1}{2}$:
  $$6\cdot (\delta_{\zeta^*})^{(2)} = \frac{1}{16}\cdot\frac{1}{2}\Big(\delta_{M(+1/2)} - \delta_{M(-1/2)}\Big) + \frac{1}{16}\cdot\frac{1}{2}\Big(\delta_{M(-1/2)} - \delta_{M(+1/2)}\Big) \equiv 0.$$

Thus $\delta_{\zeta^*}$ vanishes identically across all $t \in \{1, 2, 3, 4\}$, proving $P_{\mathrm{GLST}^+} \in \mathcal{F}_{\mathrm{sym}}$ via a $1$-point measure. $\square$

---

## 4. Honest Scope and Remaining Open Questions

To keep the exact scope transparent:
- **Completely settled by this note:**
  1. One-point vanishing-measure sufficiency for KTW's characterization $\mathcal{F}_{\mathrm{sym}}$ (`arXiv:1305.5500v2`, §1.2, L435–441) is **FALSE** for every arity $k \ge 6$ (Theorem 1 and Corollary 1: exact minimum support size $= 2$).
  2. Potechin's open problem (`arXiv:1807.04421v2`, *STOC 2019*, §10, item 5, first question) asking whether there exists a UG-hard-to-weakly-approximate predicate whose KTW vanishing measures all require $>1$ point is **RESOLVED IN THE AFFIRMATIVE** (Theorem 1 and Corollary 1).
  3. KTW's specific query (`arXiv:1305.5500v2`, §1.2, L442–446) on Austrin–Håstad Example 8.7 (and $\mathrm{GLST}^+$) is **RESOLVED**: both admit explicit $1$-point vanishing measures (Propositions 2 and 3).
- **Still OPEN (not claimed by this note):**
  1. **KTW §1.2 Q1 (General decidability):** Whether membership in $\mathcal{F}_{\mathrm{sym}}$ or $\mathcal{F}_{\mathrm{part}}$ is decidable remains open.
  2. **Bounded-support question ($B(k)$ vs. universal constant $C$):** Whether there exists an a priori arity-dependent finite-support bound $B(k) < \infty$ (which KTW notes implies decidability), or whether there exist predicates forcing $|\operatorname{supp}(\Lambda)| \ge R$ for arbitrarily large $R$ (or infinite support), remains open; Theorem 1 proves $B(k) \ge 2$ for all $k \ge 6$.
  3. **Smallest arity:** Whether $1$-point sufficiency holds for all $k \in \{4, 5\}$ (so that $k = 6$ is the exact minimum arity requiring $|\operatorname{supp}(\Lambda)| \ge 2$) remains open.
  4. **Partite variant $\mathcal{F}_{\mathrm{part}}$:** Whether $\mathcal{F}_{\mathrm{part}}$ (KTW Def. 1.2) also admits a predicate requiring $|\operatorname{supp}(\Lambda)| \ge 2$ remains open (Proposition 1 shows $f_6 \notin \mathcal{F}_{\mathrm{part}}$).
  5. **Second part of Potechin §10 item 5:** Whether there exists an approximation-resistant predicate with no perfect integrality gap instances remains open.

---

## 5. Verification & Literature Receipts

- **Exact zero-float computational verification:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/khot-1305.5500-approx-resist-decidability/verify.py) (uses Python `int` and `fractions.Fraction` exclusively; exits `0` and prints `PASS`):
  - **Suite 1:** Brute-force check over all $2^6 = 64$ inputs of $f_6$, confirming $|f_6^{-1}(1)| = 24$, $\rho(f_6) = \frac{3}{8}$, exact hyperplane $x_1 x_2 + x_1 x_3 - x_2 x_3 = +1$ on all $24$ accepting assignments, and all $64$ Fourier coefficients matching Lemma 1.
  - **Suite 2:** Exact brute-force evaluation of $\Lambda^{(t)}$ for $\Lambda = \frac{1}{6}\delta_{\zeta_1} + \frac{5}{6}\delta_{\zeta_2}$ across **all** $t = 1, 2, 3, 4, 5, 6$ (verifying `0` nonzero atoms at every level), plus verifying $\delta_{\zeta_1}$, $\delta_{\zeta_2}$, and $\delta_{\frac{1}{6}\zeta_1 + \frac{5}{6}\zeta_2}$ all fail at $t = 2$.
  - **Suite 3:** Exhaustive symbolic verification of all sign/magnitude matching patterns in $\eta = 2(\delta_a - \delta_{-a}) + 2(\delta_b - \delta_{-b}) + (\delta_c - \delta_{-c}) \equiv 0$, confirming every vanishing pattern forces $c = 0$ and $a + b = 0$; plus verification of $f_6 \in \mathcal{F}_{\mathrm{sym}} \setminus \mathcal{F}_{\mathrm{part}}$.
  - **Suite 4:** Exact verification of the padded $k = 7$ predicate $f_7(x, w) = f_6(x)$ across all $t = 1, \dots, 7$.
  - **Suite 5:** Exact verification of $0 \notin \mathcal{C}(P)$ and $1$-point vanishing witnesses across all $t = 1, \dots, 4$ on both Austrin–Håstad Example 8.7 (in both $\mathcal{F}_{\mathrm{part}}$ and $\mathcal{F}_{\mathrm{sym}}$) and $\mathrm{GLST}^+$ (in $\mathcal{F}_{\mathrm{sym}}$).
- **2014–Nov 2026 Literature Audit:** [`notes/lit-ktw-h1.md`](file:///Users/kolinhuang/Documents/open-math/targets/khot-1305.5500-approx-resist-decidability/notes/lit-ktw-h1.md) confirms no journal version or `v3` of `1305.5500` exists, that KTW §1.2 Q1/Q2 and Potechin *STOC 2019* §10 item 5 remained open through Nov 2026, and that neither Example 8.7 nor $\mathrm{GLST}^+$ had previously been analyzed with respect to KTW's $1$-point vanishing criterion.
