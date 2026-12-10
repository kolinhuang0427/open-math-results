# Degree-2 Sum-of-Squares Proof of Hypercube Vertex Isoperimetry and Spectral Applications to Noisy Hypercubes and Frankl–Rödl Graphs

## Scope, Target Reference, and Summary of Results

**Primary Target Source:** Manuel Kauers, Ryan O'Donnell, Li-Yang Tan, and Yuan Zhou, *"Hypercontractive inequalities via SOS, and the Frankl–Rödl graph"*, `arXiv:1212.5324` (v1: Dec. 2012; v3: Mar. 2016); *Proc. 25th Annual ACM–SIAM Symposium on Discrete Algorithms (SODA 2014)*, `DOI:10.1137/1.9781611973402.119`; *Discrete Analysis* **2016:4**, 20 pp., `DOI:10.19086/da.612` (`frankl-rodl-SODA-full.tex` §6 Conclusions, lines 898–903).

In §6 (Conclusions) of `arXiv:1212.5324` (retained verbatim in the *Discrete Analysis* **2016:4** published version), Kauers, O'Donnell, Tan, and Zhou pose two open questions:
1. **Main question (exact-distance Frankl–Rödl graph at $\gamma = \sqrt{(\log n)/n}$):** Whether the Frankl–Rödl bound $\max\text{-}\mathrm{IS}(\mathrm{FR}^n_\gamma) = o_n(1)$ for $\gamma = \sqrt{(\log n)/n}$ admits an $O(1)$-degree Sum-of-Squares (SoS) proof or an SoS degree lower bound.
2. **Hypercube vertex-isoperimetry question ("toy version"):**
   > *"The vertex isoperimetric inequality for the hypercube immediately implies that if $A, B \subseteq \{-1, 1\}^n$ satisfy $\mathrm{dist}(A, B) \ge \sqrt{n \log n}$ then $\frac{|A|}{2^n}\frac{|B|}{2^n} = o_n(1)$. Does this have an $O(1)$-degree SOS proof?"*

**Explicit Scope Disclosure:**
- **Completely and unconditionally resolved:** We answer Question 2 (the hypercube vertex-isoperimetry question of Kauers–O'Donnell–Tan–Zhou) **affirmatively in optimal degree $2$** (Theorem 1), all the way down to the asymptotically sharp Harper threshold $d = \omega(\sqrt{n})$, together with a degree-$4$ SoS Chung–Grigor'yan–Yau strengthening (Theorem 2).
- **Direct corollaries on related hypercube graphs:** The exact same Chebyshev spectral SoS construction yields:
  - a **degree-$2$** SoS proof that the threshold/Borsuk Frankl–Rödl graph $G_{\ge (1-\gamma)n}$ (edges $\mathrm{dist}(x,y) \ge (1-\gamma)n$) has $\max\text{-}\mathrm{IS}(G_{\ge (1-\gamma)n}) = o_n(1)$ for all $\gamma = \omega(1/\sqrt{n})$ (Corollary 1);
  - a **degree-$2$** SoS proof that the $\gamma$-noisy hypercube $G_{\le \gamma n}$ (edges $1 \le \mathrm{dist}(x,y) \le \gamma n$) has $\max\text{-}\mathrm{IS}(G_{\le \gamma n}) = o_n(1)$ for all $\gamma = \omega(1/\sqrt{n})$ and a **degree-$6$** SoS $(6, 1/32)$-SSVE certificate for $G_{\le \gamma n}$ whenever $\gamma \ge 2/\sqrt{n}$ ($n \ge 4$) (Corollary 2), exponentially improving the degree-$n^{O(\sqrt{n})}$ bounds of Bafna, Hsieh, and Kothari (*STOC 2025*, pp. 631–642, `DOI:10.1145/3717823.3718137`, `arXiv:2405.10238` Theorem 8.3 and Corollary 8.4) to constant degree.
- **Still-open boundary on Question 1 (exact-distance $\mathrm{FR}^n_\gamma$):** Question 1 — whether exact-distance $\mathrm{FR}^n_\gamma$ at $\gamma = \sqrt{(\log n)/n}$ admits an $O(1)$-degree SoS refutation or a superconstant-degree SoS lower bound — **remains open** (a factor-$(2 - o(1))$ degree-$4$ SoS Vertex Cover gap is open across all graphs). To explain precisely why the degree-$2$ Chebyshev method succeeds on Question 2, $G_{\ge (1-\gamma)n}$, and $G_{\le \gamma n}$ yet does not transfer to exact-distance $\mathrm{FR}^n_\gamma$, we prove a sharp structural boundary (Proposition 3):
  - **(a) Degree-$2$ Schrijver $\vartheta'$ barrier:** An explicit closed-form PSD, entrywise nonnegative moment matrix certifying $\vartheta'(\mathrm{FR}^n_\gamma)/2^n > \frac{1}{2} - (e + 2)\gamma$ for all $n \ge 4$ and $\gamma \in (0, 1/4]$;
  - **(b) Degree-$6$ obstruction to lifting the barrier witness:** An explicit elementary degree-$6$ SoS proof that $\mathcal{A}_{\mathrm{FR}(n, m)} \vdash_6 W^1[2f - 1] \le \frac{97}{100}$ for all $n \ge 2$ and $1 \le m \le n - 1$, ruling out any degree-$6$ pseudoexpectation extending the dictator-like Schrijver witness of (a).

All polynomial identities, matrix support and spectral bounds, Lukács rational certificates, and numerical checks across small dimensions are independently verified in exact rational arithmetic (`fractions.Fraction` / `int`) in `verify.py`.

---

## 1. Preliminaries and Notation

We follow the exact Sum-of-Squares (SoS) proof system definition of Kauers, O'Donnell, Tan, and Zhou (`arXiv:1212.5324`, Definition 2.1).

**Definition 1.1 (Sum-of-Squares Proofs).** Let $X$ be a finite set of indeterminates and let
$$A = \{q_1 \ge 0, \dots, q_m \ge 0\} \cup \{r_1 = 0, \dots, r_{m'} = 0\} \subset \mathbb{R}[X]$$
be a finite system of polynomial constraints. For $p \in \mathbb{R}[X]$ and an integer $k \ge 0$, we write $A \vdash_k p \ge 0$ if there exist sum-of-squares polynomials $u_0, u_1, \dots, u_m \in \mathbb{R}[X]$ (each of the form $\sum_\ell s_\ell^2$ with $s_\ell \in \mathbb{R}[X]$) and arbitrary polynomials $v_1, \dots, v_{m'} \in \mathbb{R}[X]$ such that
$$p = u_0 + \sum_{i=1}^m u_i q_i + \sum_{j=1}^{m'} v_j r_j,$$
with $\deg(u_0) \le k$, $\deg(u_i q_i) \le k$ for all $i \in [m]$, and $\deg(v_j r_j) \le k$ for all $j \in [m']$. We write $A \vdash_k p_1 \le p_2$ as shorthand for $A \vdash_k p_2 - p_1 \ge 0$.

*(Note: All axioms in Theorems 1–2, Corollary 1, Corollary 2(a), and Proposition 3(b) are pure equalities ($m = 0$). Only Corollary 2(b) uses inequality axioms $q_i \ge 0$, and it uses only single-axiom Putinar terms $u_i q_i$ with no products of inequality axioms.)*

**Hypercube and Boolean Fourier Analysis (as Polynomial Identities).** Fix $n \ge 2$ and let $V := \{-1, 1\}^n$ be the $n$-dimensional hypercube with Hamming distance
$$\mathrm{dist}(x, y) := |\{i \in [n] : x_i \neq y_i\}| = \frac{n - \langle x, y \rangle}{2}, \qquad \langle x, y \rangle := \sum_{i=1}^n x_i y_i.$$
For any two vectors of real numbers or polynomial indeterminates $f = (f_x)_{x \in V}$ and $g = (g_x)_{x \in V}$ indexed by $V$, define the uniform inner product
$$\langle f, g \rangle := \mathbb{E}_{x \sim V}[f_x g_x] := 2^{-n} \sum_{x \in V} f_x g_x.$$
For each subset $S \subseteq [n]$, let $\chi_S : V \to \{-1, 1\}$ be the Walsh–Fourier character $\chi_S(x) := \prod_{i \in S} x_i$ (with $\chi_\emptyset \equiv 1$). The characters satisfy $\langle \chi_S, \chi_T \rangle = \delta_{S, T}$ and $2^{-n}\sum_{S \subseteq [n]} \chi_S(x)\chi_S(y) = \delta_{x, y}$. For indeterminates $a = (a_x)_{x \in V}$, define the linear polynomials
$$\widehat{a}(S) := \langle a, \chi_S \rangle = 2^{-n} \sum_{x \in V} a_x \chi_S(x) \in \mathbb{R}[a], \qquad \mu(A) := \widehat{a}(\emptyset) = 2^{-n}\sum_{x \in V} a_x,$$
and the quadratic Fourier level-$k$ weight $W^k[a] := \sum_{|S| = k} \widehat{a}(S)^2$. By character orthonormality, we have the exact polynomial identities in $\mathbb{R}[a]$:
$$a_x = \sum_{S \subseteq [n]} \widehat{a}(S)\chi_S(x), \qquad \sum_{S \subseteq [n]} \widehat{a}(S)^2 = 2^{-n} \sum_{x \in V} a_x^2 = \mu(A) + E_a,$$
where $E_a := 2^{-n}\sum_{x \in V} (a_x^2 - a_x)$. Subtracting $\widehat{a}(\emptyset)^2 = \mu(A)^2$ gives the exact Parseval variance identity:
$$\sum_{S \neq \emptyset} \widehat{a}(S)^2 = \mu(A)(1 - \mu(A)) + E_a. \tag{1.1}$$
Similarly, if $M \in \mathbb{R}^{V \times V}$ is any real matrix satisfying $\sum_{y \in V} M_{x, y}\chi_S(y) = \lambda_S \chi_S(x)$ for all $S \subseteq [n]$ and $x \in V$, then for indeterminates $a = (a_x)_{x \in V}$ and $b = (b_y)_{y \in V}$ we have the exact quadratic polynomial identity in $\mathbb{R}[a, b]$:
$$\langle a, M b \rangle := 2^{-n} \sum_{x, y \in V} M_{x, y} a_x b_y = \sum_{S \subseteq [n]} \lambda_S \widehat{a}(S) \widehat{b}(S). \tag{1.2}$$
Indeed, substituting $b_y = \sum_{T \subseteq [n]} \widehat{b}(T)\chi_T(y)$ gives $\sum_{y \in V} M_{x, y} b_y = \sum_{T \subseteq [n]} \lambda_T \widehat{b}(T)\chi_T(x)$; multiplying by $2^{-n} a_x$ and summing over $x \in V$ yields (1.2).

---

## 2. The Chebyshev Spectral Operator on the Hypercube

Let $T_r \in \mathbb{R}[t]$ ($r \ge 0$) denote the degree-$r$ Chebyshev polynomial of the first kind, defined recursively by
$$T_0(t) = 1, \qquad T_1(t) = t, \qquad T_{r+1}(t) = 2t\, T_r(t) - T_{r-1}(t) \quad (r \ge 1).$$
It satisfies $T_r(\cos \theta) = \cos(r\theta)$ for all $\theta \in \mathbb{R}$ (hence $|T_r(t)| \le 1$ for all $t \in [-1, 1]$), and by induction on $r$ from $(z + z^{-1})(z^r + z^{-r}) = (z^{r+1} + z^{-(r+1)}) + (z^{r-1} + z^{-(r-1)})$,
$$T_r\!\left(\frac{z + z^{-1}}{2}\right) = \frac{z^r + z^{-r}}{2} \qquad (\forall z > 0,\ \forall r \ge 0). \tag{2.1}$$

**Lemma 2.1 (Chebyshev Operator on $Q_n$).** *Let $n \ge 2$ and let $r \ge 0$ be an integer. Let $A_1 \in \mathbb{R}^{V \times V}$ be the adjacency matrix of $Q_n$, with $(A_1)_{x, y} = 1$ if $\mathrm{dist}(x, y) = 1$ and $0$ otherwise. Define*
$$B := \frac{A_1 + I}{n - 1}, \qquad M^{(n, r)} := T_r(B) \in \mathbb{R}^{V \times V}.$$
*Then $M^{(n, r)}$ is a real symmetric matrix satisfying:*
1. *(Distance support)* $M^{(n, r)}_{x, y} = 0$ *for all $x, y \in V$ with $\mathrm{dist}(x, y) > r$.*
2. *(Eigenbasis)* *For every $S \subseteq [n]$, $M^{(n, r)} \chi_S = \lambda_{|S|}\, \chi_S$, where $\lambda_k := T_r(\beta_k)$ and $\beta_k := \frac{n + 1 - 2k}{n - 1}$ for $0 \le k \le n$.*
3. *(Non-constant eigenvalues)* $|\lambda_k| \le 1$ *for every $1 \le k \le n$.*
4. *(Principal eigenvalue)* *With $z_n := \frac{\sqrt{n} + 1}{\sqrt{n} - 1} > 1$,*
   $$\lambda_0(n, r) := \lambda_0 = T_r\!\left(\frac{n + 1}{n - 1}\right) = \frac{z_n^r + z_n^{-r}}{2} \ge 1,$$
   *and strictly*
   $$\lambda_0(n, r) > \frac{1}{2}\exp\!\left(\frac{2r}{\sqrt{n}}\right). \tag{2.2}$$
5. *(Diagonal entries)* *All diagonal entries of $M^{(n, r)}$ are equal to $M_{0,0} := 2^{-n}\sum_{k=0}^n \binom{n}{k}\lambda_k$, which satisfies*
   $$2^{-n}(\lambda_0 + 1) - 1 \le M_{0,0} \le 1 + 2^{-n}(\lambda_0 - 1) < 1 + 2^{-n}\lambda_0. \tag{2.3}$$

*Proof.* Since $A_1$ is real symmetric, so are $B$ and $M^{(n, r)} = T_r(B)$.
1. Since $T_r$ has degree $r$, $M^{(n, r)}$ is a linear combination of $I, A_1, A_1^2, \dots, A_1^r$. For every $0 \le j \le r$, $(A_1^j)_{x, y}$ equals the number of walks of length $j$ from $x$ to $y$ in $Q_n$, which vanishes whenever $\mathrm{dist}(x, y) > j$. Hence $M^{(n, r)}_{x, y} = 0$ whenever $\mathrm{dist}(x, y) > r$.
2. For each $S \subseteq [n]$ and $x \in V$, flipping coordinate $i$ multiplies $\chi_S(x)$ by $-1$ if $i \in S$ and by $+1$ if $i \notin S$. Thus $(A_1 \chi_S)(x) = (n - 2|S|)\chi_S(x)$, so $B\chi_S = \frac{n - 2|S| + 1}{n - 1}\chi_S = \beta_{|S|}\chi_S$, and hence $M^{(n, r)}\chi_S = T_r(\beta_{|S|})\chi_S$.
3. For $1 \le k \le n$, $\beta_k = \frac{n + 1 - 2k}{n - 1}$ decreases from $\beta_1 = 1$ to $\beta_n = -1$, so $\beta_k \in [-1, 1]$ and therefore $|\lambda_k| = |T_r(\beta_k)| \le 1$.
4. At $k = 0$, $\beta_0 = \frac{n + 1}{n - 1}$. Direct algebraic simplification verifies
   $$\frac{z_n + z_n^{-1}}{2} = \frac{1}{2}\left(\frac{\sqrt{n} + 1}{\sqrt{n} - 1} + \frac{\sqrt{n} - 1}{\sqrt{n} + 1}\right) = \frac{(\sqrt{n} + 1)^2 + (\sqrt{n} - 1)^2}{2(n - 1)} = \frac{n + 1}{n - 1} = \beta_0.$$
   By (2.1), $\lambda_0(n, r) = \frac{1}{2}(z_n^r + z_n^{-r}) \ge 1$ (by AM–GM). Since $n \ge 2$, $u := n^{-1/2} \in (0, 1)$, so
   $$\ln z_n = \ln\frac{1 + u}{1 - u} = 2\sum_{j=0}^\infty \frac{u^{2j+1}}{2j+1} > 2u = \frac{2}{\sqrt{n}}.$$
   Thus $z_n^r \ge \exp(2r/\sqrt{n})$ (strict for $r \ge 1$), and since $z_n^{-r} > 0$ for all $r \ge 0$, $\lambda_0(n, r) = \frac{1}{2}(z_n^r + z_n^{-r}) > \frac{1}{2}\exp(2r/\sqrt{n})$.
5. By spectral expansion, $M^{(n, r)}_{x, y} = 2^{-n}\sum_{S \subseteq [n]} \lambda_{|S|} \chi_S(x)\chi_S(y)$. At $y = x$, $\chi_S(x)^2 = 1$, giving $M^{(n, r)}_{x, x} = 2^{-n}\sum_{k=0}^n \binom{n}{k}\lambda_k = M_{0,0}$. Using $|\lambda_k| \le 1$ for $1 \le k \le n$ and $\sum_{k=1}^n \binom{n}{k} = 2^n - 1$ yields
   $$2^{-n}(\lambda_0 - (2^n - 1)) \le M_{0,0} \le 2^{-n}(\lambda_0 + (2^n - 1)),$$
   which rearranges directly to (2.3). $\square$

---

## 3. Main Theorem: Optimal Degree-2 SoS Proof of Hypercube Vertex Isoperimetry

Fix $n \ge 2$ and an integer $1 \le d \le n$. On the $2 \cdot 2^n$ indeterminates $\{a_x, b_y\}_{x, y \in V}$ representing indicator functions of $A, B \subseteq V = \{-1, 1\}^n$ with $\mathrm{dist}(A, B) \ge d$, define the equality axiom system:
$$\mathcal{A}_{n, d} := \big\{a_x^2 - a_x = 0,\ b_y^2 - b_y = 0 \ \ (\forall x, y \in V)\big\} \cup \big\{a_x b_y = 0 \ \ (\forall x, y \in V \text{ with } \mathrm{dist}(x, y) < d)\big\}.$$
*(Remark: If $d \ge n + 1$, then $a_x b_y = 0$ for all $x, y \in V$, so $\mu(A)\mu(B) = 2^{-2n}\sum_{x, y \in V} a_x b_y = 0$ holds trivially in degree $2$.)*

**Theorem 1 (Degree-2 SoS Hypercube Vertex Isoperimetry — Resolution of KOTZ12 §6 Toy Question).** *Let $n \ge 2$, let $1 \le d \le n$ be an integer, and let $\lambda_0 := \lambda_0(n, d - 1) = T_{d-1}\!\left(\frac{n+1}{n-1}\right) \ge 1$.*
1. *(Parameterized variance inequality)* *For every real $t > 0$,*
   $$\mathcal{A}_{n, d} \vdash_2 \lambda_0\, \mu(A)\mu(B) \le \frac{t}{2}\mu(A)\big(1 - \mu(A)\big) + \frac{1}{2t}\mu(B)\big(1 - \mu(B)\big). \tag{3.1}$$
2. *(Explicit product-density bounds)*
   $$\mathcal{A}_{n, d} \vdash_2 \mu(A)\mu(B) \le \frac{1}{4\lambda_0} < \frac{1}{2}\exp\!\left(-\frac{2(d - 1)}{\sqrt{n}}\right). \tag{3.2}$$
   *Moreover, the constant sharpens in degree $2$ to*
   $$\mathcal{A}_{n, d} \vdash_2 \mu(A)\mu(B) \le \begin{cases} \dfrac{1}{(\lambda_0 + 1)^2} & \text{if } 1 \le \lambda_0 \le 3, \\[10pt] \dfrac{1}{8(\lambda_0 - 1)} & \text{if } \lambda_0 > 1. \end{cases} \tag{3.3}$$
3. *(Resolution of KOTZ12 §6 and sharp threshold)* *In particular, for $d = \lceil \sqrt{n \log n}\rceil$ (and indeed for any sequence $d = d_n = \omega(\sqrt{n})$),*
   $$\mathcal{A}_{n, d} \vdash_2 \mu(A)\mu(B) \le \frac{e^{2/\sqrt{n}}}{2}\exp\!\big(-2\sqrt{\log n}\big) = o_n(1).$$
   *The degree $2$ is strictly optimal, and the distance threshold $d = \omega(\sqrt{n})$ is asymptotically tight.*

*Proof.* Set $r := d - 1 \ge 0$ and $M := M^{(n, r)} = T_{d-1}\!\left(\frac{A_1 + I}{n - 1}\right)$ from Lemma 2.1, with eigenvalues $\lambda_k = T_{d-1}(\beta_k)$.

**Part 1.** For each nonempty $S \subseteq [n]$, set $\sigma_S := 1$ if $\lambda_{|S|} \ge 0$ and $\sigma_S := -1$ if $\lambda_{|S|} < 0$, so $\lambda_{|S|} = \sigma_S |\lambda_{|S|}|$. By Lemma 2.1(3), $0 \le |\lambda_{|S|}| \le 1$, so $1 - |\lambda_{|S|}| \ge 0$. For any $t > 0$, define the degree-$2$ sum-of-squares polynomial
$$Q_t(a, b) := \frac{1}{2}\sum_{S \neq \emptyset} |\lambda_{|S|}|\left(\sqrt{t}\,\widehat{a}(S) + \frac{\sigma_S}{\sqrt{t}}\,\widehat{b}(S)\right)^2 + \frac{1}{2}\sum_{S \neq \emptyset} (1 - |\lambda_{|S|}|)\left(t\,\widehat{a}(S)^2 + \frac{1}{t}\,\widehat{b}(S)^2\right).$$
Expanding the squares yields
$$Q_t(a, b) = \frac{t}{2}\sum_{S \neq \emptyset}\widehat{a}(S)^2 + \frac{1}{2t}\sum_{S \neq \emptyset}\widehat{b}(S)^2 + \sum_{S \neq \emptyset}\lambda_{|S|}\widehat{a}(S)\widehat{b}(S).$$
By (1.2) and Lemma 2.1(1) ($M_{x, y} = 0$ for $\mathrm{dist}(x, y) \ge d$),
$$\sum_{S \neq \emptyset}\lambda_{|S|}\widehat{a}(S)\widehat{b}(S) = \langle a, M b \rangle - \lambda_0 \mu(A)\mu(B) = 2^{-n}\sum_{\mathrm{dist}(x,y) < d} M_{x,y} a_x b_y - \lambda_0 \mu(A)\mu(B).$$
Substituting this and the Parseval identity (1.1) for $a$ and $b$ into $Q_t(a, b)$ gives the exact degree-$2$ polynomial identity:
$$\begin{aligned}
&\frac{t}{2}\mu(A)\big(1 - \mu(A)\big) + \frac{1}{2t}\mu(B)\big(1 - \mu(B)\big) - \lambda_0 \mu(A)\mu(B) \\
&\qquad = Q_t(a, b) - 2^{-n}\sum_{\mathrm{dist}(x,y) < d} M_{x,y}\, a_x b_y - \frac{t}{2^{n+1}}\sum_{x \in V} (a_x^2 - a_x) - \frac{1}{2^{n+1} t}\sum_{y \in V} (b_y^2 - b_y).
\end{aligned} \tag{3.4}$$
Every multiplier of the equality axioms $a_x b_y = 0$ ($\mathrm{dist}(x,y) < d$), $a_x^2 - a_x = 0$, and $b_y^2 - b_y = 0$ is a real constant (degree $0$), so every term on the right-hand side has degree $\le 2$. This proves (3.1).

**Part 2.** Denote $u := \mu(A)$, $v := \mu(B)$, and let $H(a, b) := \frac{1}{2}u(1 - u) + \frac{1}{2}v(1 - v) - \lambda_0 u v$ be the left-hand side of (3.4) at $t = 1$, so $\mathcal{A}_{n, d} \vdash_2 H(a, b) \ge 0$.
- *Universal bound (3.2):* Since $\lambda_0 \ge 1 > 0$, we have the exact degree-$2$ identity
  $$\frac{1}{4\lambda_0} - uv = \frac{1}{\lambda_0} H(a, b) + \frac{1}{2\lambda_0}\left(u - \frac{1}{2}\right)^2 + \frac{1}{2\lambda_0}\left(v - \frac{1}{2}\right)^2.$$
  Combining with Lemma 2.1(4) ($\lambda_0 > \frac{1}{2}\exp(2(d-1)/\sqrt{n})$) gives (3.2).
- *Sharpened bounds (3.3):* For $\lambda_0 > 1$, direct expansion verifies
  $$\frac{1}{8(\lambda_0 - 1)} - uv = \frac{1}{\lambda_0 - 1} H(a, b) + \frac{1}{2(\lambda_0 - 1)}\left(u + v - \frac{1}{2}\right)^2,$$
  where the right-hand side is a degree-$2$ SoS certificate from $\mathcal{A}_{n, d}$ (and improves $\frac{1}{4\lambda_0}$ whenever $\lambda_0 > 2$). For $1 \le \lambda_0 \le 3$, direct expansion verifies
  $$\frac{1}{(\lambda_0 + 1)^2} - uv = \frac{2}{\lambda_0 + 1}\left[H(a, b) + \frac{\lambda_0 + 1}{8}\left(u + v - \frac{2}{\lambda_0 + 1}\right)^2 + \frac{3 - \lambda_0}{8}(u - v)^2\right],$$
  where $\frac{\lambda_0 + 1}{8} > 0$ and $\frac{3 - \lambda_0}{8} \ge 0$, proving the first case of (3.3).

**Part 3.** For $d = \lceil\sqrt{n\log n}\rceil$ ($n \ge 2$), $d - 1 \ge \sqrt{n\log n} - 1$, so (3.2) gives
$$\mathcal{A}_{n, d} \vdash_2 \mu(A)\mu(B) \le \frac{1}{2}\exp\!\left(-\frac{2(\sqrt{n\log n} - 1)}{\sqrt{n}}\right) = \frac{e^{2/\sqrt{n}}}{2}\exp\!\big(-2\sqrt{\log n}\big) = o_n(1).$$
The same estimate gives $o_n(1)$ for any $d = \omega(\sqrt{n})$. Degree $2$ is strictly optimal because every equality axiom in $\mathcal{A}_{n, d}$ has degree $2$, so any degree-$1$ SoS proof $p = u_0 + \sum v_j r_j$ must set $v_j = 0$ and $u_0 = c^2 \ge 0$, which cannot certify $\varepsilon - \mu(A)\mu(B) \ge 0$ (whose degree is $2$). The threshold $d = \omega(\sqrt{n})$ is tight because for $d \le c\sqrt{n}$, the opposite Hamming balls $A = \{x \in V : \sum_i x_i \ge c\sqrt{n}\}$ and $B = \{y \in V : \sum_i y_i \le -c\sqrt{n}\}$ satisfy $\mathrm{dist}(A, B) \ge c\sqrt{n} \ge d$ and $\mu(A)\mu(B) = \Omega_c(1)$. $\square$

---

## 4. Degree-4 Strengthening: SoS Chung–Grigor'yan–Yau Inequality

In classical spectral graph theory, Chung, Faber, and Manteuffel (*SIAM J. Discrete Math.* **7** (1994), 443–457) and Chung, Grigor'yan, and Yau (*Adv. Math.* **117** (1996), 165–178) bound distances between sets via Cauchy–Schwarz on Chebyshev polynomials of the Laplacian/adjacency operator. Lifting our degree-$2$ Chebyshev proof via Lagrange's identity gives the exact scale-invariant Chung–Grigor'yan–Yau inequality in degree-$4$ SoS, quadratically sharpening the exponent in Theorem 1.

**Theorem 2 (Degree-4 SoS Chung–Grigor'yan–Yau Bound).** *Under the hypotheses of Theorem 1 ($n \ge 2$, $1 \le d \le n$, $\lambda_0 = \lambda_0(n, d - 1)$):*
1. $$\mathcal{A}_{n, d} \vdash_4 \lambda_0^2\, \mu(A)^2\mu(B)^2 \le \mu(A)\big(1 - \mu(A)\big)\mu(B)\big(1 - \mu(B)\big). \tag{4.1}$$
2. $$\mathcal{A}_{n, d} \vdash_4 \mu(A)\mu(B) \le \frac{1}{\lambda_0^2 + 1} < 4\exp\!\left(-\frac{4(d - 1)}{\sqrt{n}}\right). \tag{4.2}$$

*Proof.* Retain $M = M^{(n, d-1)}$, $u = \mu(A)$, $v = \mu(B)$, $E_a = 2^{-n}\sum_{x \in V}(a_x^2 - a_x)$, and $E_b = 2^{-n}\sum_{y \in V}(b_y^2 - b_y)$. Let
$$X := \sum_{S \neq \emptyset} \lambda_{|S|}\widehat{a}(S)\widehat{b}(S), \qquad Y := \lambda_0 u v, \qquad R := 2^{-n}\sum_{\mathrm{dist}(x,y) < d} M_{x,y} a_x b_y.$$
By (1.2) and Lemma 2.1(1), $R = X + Y$, hence $X^2 - Y^2 = (X + Y)(X - Y) = R(X - Y)$ identically in $\mathbb{R}[a, b]$. Fix any linear order $<$ on the nonempty subsets of $[n]$. By Lagrange's identity,
$$\left(\sum_{S \neq \emptyset}\lambda_{|S|}^2\widehat{a}(S)^2\right)\left(\sum_{T \neq \emptyset}\widehat{b}(T)^2\right) - X^2 = \sum_{\substack{S, T \neq \emptyset \\ S < T}} \big(\lambda_{|S|}\widehat{a}(S)\widehat{b}(T) - \lambda_{|T|}\widehat{a}(T)\widehat{b}(S)\big)^2.$$
Adding $\sum_{S, T \neq \emptyset}(1 - \lambda_{|S|}^2)(\widehat{a}(S)\widehat{b}(T))^2$ (a degree-$4$ SOS since $1 - \lambda_{|S|}^2 \ge 0$ by Lemma 2.1(3)) and $R(X - Y)$ gives the exact degree-$4$ identity:
$$\left(\sum_{S \neq \emptyset}\widehat{a}(S)^2\right)\left(\sum_{T \neq \emptyset}\widehat{b}(T)^2\right) - \lambda_0^2 u^2 v^2 = U_4(a, b) + R(X - Y),$$
where $U_4(a, b) := \sum_{S < T}(\lambda_{|S|}\widehat{a}(S)\widehat{b}(T) - \lambda_{|T|}\widehat{a}(T)\widehat{b}(S))^2 + \sum_{S, T \neq \emptyset}(1 - \lambda_{|S|}^2)(\widehat{a}(S)\widehat{b}(T))^2$ is a degree-$4$ SOS. By (1.1),
$$\left(\sum_{S \neq \emptyset}\widehat{a}(S)^2\right)\left(\sum_{T \neq \emptyset}\widehat{b}(T)^2\right) = \big(u(1-u) + E_a\big)\big(v(1-v) + E_b\big) = u(1-u)v(1-v) + E_a\big(v(1-v) + E_b\big) + E_b\, u(1-u).$$
Rearranging yields
$$F(a, b) := u(1-u)v(1-v) - \lambda_0^2 u^2 v^2 = U_4(a, b) + R(X - Y) - E_a\big(v(1-v) + E_b\big) - E_b\, u(1-u). \tag{4.3}$$
Every axiom multiplier has degree $\le 2$ multiplying a degree-$2$ axiom (so total degree $\le 4$): specifically, $R(X - Y)$ multiplies each $a_x b_y$ by the degree-$2$ polynomial $2^{-n}M_{x,y}(X - Y)$, while $E_a(v(1-v)+E_b)$ and $E_b u(1-u)$ multiply $a_x^2 - a_x$ and $b_y^2 - b_y$ by degree-$2$ polynomials. This proves (4.1).

For (4.2), expand $F(a, b) = uv - u^2 v - u v^2 + (1 - \lambda_0^2) u^2 v^2$, and observe the exact polynomial identity
$$\frac{1}{\lambda_0^2 + 1} - uv = F(a, b) + u^2 v(1 - v) + v^2 u(1 - u) + (\lambda_0^2 + 1)\left(uv - \frac{1}{\lambda_0^2 + 1}\right)^2. \tag{4.4}$$
Indeed, $F(a, b) + u^2 v(1-v) + v^2 u(1-u) = uv - (\lambda_0^2 + 1) u^2 v^2$, and adding $(\lambda_0^2 + 1)(uv - \frac{1}{\lambda_0^2+1})^2 = (\lambda_0^2 + 1)u^2 v^2 - 2uv + \frac{1}{\lambda_0^2+1}$ gives $\frac{1}{\lambda_0^2 + 1} - uv$. Moreover, by (1.1),
$$u^2 v(1 - v) = \sum_{T \neq \emptyset} \big(u\, \widehat{b}(T)\big)^2 - u^2 E_b, \qquad v^2 u(1 - u) = \sum_{S \neq \emptyset} \big(v\, \widehat{a}(S)\big)^2 - v^2 E_a,$$
each of which is a degree-$4$ SOS modulo Booleanity. Since $(\lambda_0^2 + 1)(uv - \frac{1}{\lambda_0^2+1})^2$ is a degree-$4$ square, (4.4) proves $\mathcal{A}_{n, d} \vdash_4 \mu(A)\mu(B) \le \frac{1}{\lambda_0^2 + 1}$. By Lemma 2.1(4), $\lambda_0^2 + 1 > \lambda_0^2 > \frac{1}{4}\exp(4(d-1)/\sqrt{n})$, completing (4.2). $\square$

---

## 5. Corollaries: Threshold Frankl–Rödl and Noisy Hypercubes (Exponential Improvement of BHK24 §8)

### Corollary 1 (Threshold / Borsuk Frankl–Rödl Graph $G_{\ge (1-\gamma)n}$ in Degree 2)

For $n \ge 2$ and $\gamma \in (0, 1)$, let $G_{\ge (1-\gamma)n}$ be the graph on $V = \{-1, 1\}^n$ with an edge between $x, y \in V$ whenever $\mathrm{dist}(x, y) \ge (1 - \gamma)n$, and let
$$\mathcal{A}_{G_{\ge (1-\gamma)n}} := \{f_x^2 - f_x = 0\ (\forall x \in V)\} \cup \{f_x f_y = 0\ (\forall x, y \in V \text{ with } \mathrm{dist}(x, y) \ge (1 - \gamma)n)\}.$$
Write $\mu(I) := 2^{-n}\sum_{x \in V} f_x$ and $r := \lfloor \gamma n \rfloor \in \{0, 1, \dots, n - 1\}$.

**Corollary 1.** *For all $n \ge 2$ and $\gamma \in (0, 1)$,*
$$\mathcal{A}_{G_{\ge (1-\gamma)n}} \vdash_2 \mu(I) \le \frac{1}{\lambda_0(n, r) + 1} < 2\exp\!\left(-\frac{2\lfloor\gamma n\rfloor}{\sqrt{n}}\right). \tag{5.1}$$
*In particular, for every $\gamma = \omega(1/\sqrt{n})$ (including $\gamma = \sqrt{(\log n)/n}$), degree-$2$ SoS certifies $\max\text{-}\mathrm{IS}(G_{\ge (1-\gamma)n}) = o_n(1)$.*

*Proof.* Set $d := r + 1 \in \{1, \dots, n\}$ and substitute $a_x := f_x$ and $b_y := f_{-y}$ into Theorem 1(1) with $t = 1$. Since $\mathrm{dist}(x, -y) = n - \mathrm{dist}(x, y)$, every pair $(x, y)$ with $\mathrm{dist}(x, y) < d$ satisfies $\mathrm{dist}(x, -y) \ge n - r \ge (1 - \gamma)n$ (note $x \neq -y$ even when $x = y$, as $n \ge 2$), so $a_x b_y = f_x f_{-y} = 0$ is an axiom of $\mathcal{A}_{G_{\ge (1-\gamma)n}}$. Also $\mu(A) = \mu(B) = \mu(I)$. Thus (3.4) at $t = 1$ gives
$$\mathcal{A}_{G_{\ge (1-\gamma)n}} \vdash_2 \mu(I) - (\lambda_0 + 1)\mu(I)^2 \ge 0, \qquad \lambda_0 := \lambda_0(n, r).$$
Adding the degree-$2$ square $(\lambda_0 + 1)\big(\mu(I) - \frac{1}{\lambda_0 + 1}\big)^2$ yields the exact identity
$$\frac{1}{\lambda_0 + 1} - \mu(I) = \big(\mu(I) - (\lambda_0 + 1)\mu(I)^2\big) + (\lambda_0 + 1)\left(\mu(I) - \frac{1}{\lambda_0 + 1}\right)^2.$$
Applying Lemma 2.1(4) ($\lambda_0 + 1 > \lambda_0 > \frac{1}{2}\exp(2r/\sqrt{n})$) completes the proof. $\square$

### Corollary 2 ($\gamma$-Noisy Hypercube $G_{\le \gamma n}$: Degree-2 Independent Set and Degree-6 Certified SSVE)

Following Bafna, Hsieh, and Kothari (*STOC 2025*, `DOI:10.1145/3717823.3718137`, `arXiv:2405.10238` Definitions 6.2, 6.3, and 8.1), for $n \ge 2$ and $\gamma \in (0, 1)$, let $G_{\le \gamma n}$ be the graph on $V = \{-1, 1\}^n$ in which distinct vertices $x \neq y$ are adjacent iff $1 \le \mathrm{dist}(x, y) \le \gamma n$ (with closed neighborhood $\Gamma_{G_{\le \gamma n}}(u) = \{v \in V : \mathrm{dist}(u, v) \le r\}$, $r := \lfloor \gamma n \rfloor$). Define the independent-set axioms and the BHK24 neighborhood axioms:
$$\begin{aligned}
\mathcal{A}_{G_{\le \gamma n}} &:= \{f_x^2 - f_x = 0\ (\forall x \in V)\} \cup \{f_x f_y = 0\ (\forall x, y \in V,\ 1 \le \mathrm{dist}(x, y) \le r)\}, \\
\mathrm{NBConst}_{G_{\le \gamma n}}(x, y) &:= \{x_u^2 - x_u = 0,\ y_u^2 - y_u = 0\ (\forall u \in V)\} \cup \{y_u - x_v \ge 0\ (\forall u, v \in V,\ \mathrm{dist}(u, v) \le r)\}.
\end{aligned}$$
In BHK24 (`arXiv:2405.10238` Theorem 8.3 & Corollary 8.4), iterating an $O(n^2)$-degree SoS hypercube vertex-isoperimetric inequality yields a degree-$n^{O(\sqrt{n})}$ $(n^{O(\sqrt{n})}, 1/32)$-SSVE certificate for $G_{\le \gamma n}$ ($\gamma \ge C/\sqrt{n}$) and a degree-$n^{O(\sqrt{n})}$ SoS proof that $\max\text{-}\mathrm{IS}(G_{\le \gamma n}) \le (\frac{1}{2} - \varepsilon)2^n$ ($\gamma \ge C\sqrt{(\log n)/n}$). Our Chebyshev operator collapses both degrees from $n^{O(\sqrt{n})}$ to $O(1)$:

**Corollary 2.** *Let $n \ge 2$, $\gamma \in (0, 1)$, $r := \lfloor\gamma n\rfloor$, and $\lambda_0 := \lambda_0(n, r)$.*
1. *(Degree-$2$ independent-set bound, improving BHK24 Cor. 8.4)* *Writing $\mu(I) := 2^{-n}\sum_{x \in V} f_x$ and $M_{0,0} := M^{(n,r)}_{x,x}$,*
   $$\mathcal{A}_{G_{\le \gamma n}} \vdash_2 \mu(I) \le \frac{M_{0,0} + 1}{\lambda_0 + 1} < \frac{2}{\lambda_0 + 1} + 2^{-n} < 4\exp\!\left(-\frac{2\lfloor \gamma n\rfloor}{\sqrt{n}}\right) + 2^{-n}. \tag{5.2}$$
   *In particular, for all $\gamma = \omega(1/\sqrt{n})$, degree-$2$ SoS certifies $\max\text{-}\mathrm{IS}(G_{\le \gamma n}) = o_n(1)$.*
2. *(Degree-$6$ certified $(6, 1/32)$-SSVE, improving BHK24 Thm. 8.3)* *For all $n \ge 4$ and all $\gamma \in [2/\sqrt{n}, 1)$ (nonempty for all $n \ge 5$, and also valid at $n = 4, \gamma = 1$), $G_{\le \gamma n}$ is a $(6, 1/32)$-certified small-set vertex expander in the exact sense of BHK24 Definition 6.3, witnessed by the universal degree-$4$ polynomial $p(z) := 5z - 17z^2 + 22z^3 - 9z^4$ (which satisfies $p(0) = 0$, $p(1) = 1$, and $p(z) \ge 3z$ for all $z \in [0, 2/17] \supset [0, 1/32]$):*
   $$\mathrm{NBConst}_{G_{\le \gamma n}}(x, y) \vdash_6 \mathbb{E}_{u \sim V}[y_u] \ge p\!\big(\mathbb{E}_{u \sim V}[x_u]\big). \tag{5.3}$$

*Proof.* Let $M := M^{(n, r)}$ from Lemma 2.1.

**Part 1.** By Lemma 2.1(3), $1 + \lambda_{|S|} \ge 0$ for all $S \neq \emptyset$, so $U_{\mathrm{nh}}(f) := \sum_{S \neq \emptyset}(1 + \lambda_{|S|})\widehat{f}(S)^2$ is a degree-$2$ SOS. By (1.1), (1.2), and Lemma 2.1(1),(5),
$$\begin{aligned}
U_{\mathrm{nh}}(f) &= \sum_{S \neq \emptyset}\widehat{f}(S)^2 + \sum_{S \neq \emptyset}\lambda_{|S|}\widehat{f}(S)^2 \\
&= \big(\langle f, f \rangle - \mu(I)^2\big) + \big(\langle f, M f \rangle - \lambda_0 \mu(I)^2\big) \\
&= (M_{0,0} + 1)\langle f, f \rangle + 2^{-n}\sum_{1 \le \mathrm{dist}(x,y) \le r} M_{x,y} f_x f_y - (\lambda_0 + 1)\mu(I)^2.
\end{aligned}$$
Using $\langle f, f \rangle = \mu(I) + E_f$ where $E_f = 2^{-n}\sum_{x \in V}(f_x^2 - f_x)$, we obtain the exact degree-$2$ identity:
$$(M_{0,0} + 1)\mu(I) - (\lambda_0 + 1)\mu(I)^2 = U_{\mathrm{nh}}(f) - 2^{-n}\sum_{1 \le \mathrm{dist}(x,y) \le r} M_{x,y} f_x f_y - (M_{0,0} + 1) E_f. \tag{5.4}$$
By Lemma 2.1(5), $M_{0,0} + 1 \ge 2^{-n}(\lambda_0 + 1) > 0$, so $c := \frac{M_{0,0} + 1}{\lambda_0 + 1} > 0$. Dividing (5.4) by $M_{0,0} + 1$ and adding the degree-$2$ square $\frac{\lambda_0 + 1}{M_{0,0} + 1}(\mu(I) - c)^2$ yields
$$c - \mu(I) = \frac{1}{M_{0,0} + 1}\Big[(M_{0,0} + 1)\mu(I) - (\lambda_0 + 1)\mu(I)^2\Big] + \frac{\lambda_0 + 1}{M_{0,0} + 1}\big(\mu(I) - c\big)^2,$$
proving $\mathcal{A}_{G_{\le \gamma n}} \vdash_2 \mu(I) \le c$. Finally, by Lemma 2.1(5) and Lemma 2.1(4),
$$c = \frac{M_{0,0} + 1}{\lambda_0 + 1} \le \frac{2 + 2^{-n}(\lambda_0 - 1)}{\lambda_0 + 1} < \frac{2}{\lambda_0 + 1} + 2^{-n} < 4\exp\!\left(-\frac{2r}{\sqrt{n}}\right) + 2^{-n}.$$

**Part 2.** Assume $n \ge 4$ and $\gamma \in [2/\sqrt{n}, 1)$. Since $\sqrt{n} \ge 2$, we have $r = \lfloor \gamma n \rfloor \ge 2\sqrt{n} - 1 \ge \frac{3}{2}\sqrt{n}$, so by (2.2), $\lambda_0 = \lambda_0(n, r) > \frac{1}{2}e^3 > 10 > 4$. Set $\bar{x} := 2^{-n}\sum_{u \in V} x_u$, $\bar{y} := 2^{-n}\sum_{u \in V} y_u$, and $b_u := 1 - y_u$ (note $b_u^2 - b_u = y_u^2 - y_u$ and $\mu(B) = 1 - \bar{y}$).

*Step 1 (Degree-4 annihilation of $\langle x, M(1 - y) \rangle$).* For every $u, v \in V$ with $\mathrm{dist}(u, v) \le r$, direct expansion verifies the two exact identities:
$$\begin{aligned}
x_v(1 - y_u) &= x_v^2(1 - y_u)^2 - (1 - y_u)^2(x_v^2 - x_v) - x_v(y_u^2 - y_u), \\
-x_v(1 - y_u) &= x_v^2(y_u - x_v) - (y_u - x_v - 1)(x_v^2 - x_v).
\end{aligned} \tag{5.5}$$
The first is a degree-$4$ SoS proof of $x_v(1 - y_u) \ge 0$ from $\mathrm{Bool}(x, y)$, and the second is a degree-$3$ Putinar SoS proof of $-x_v(1 - y_u) \ge 0$ from $\mathrm{NBConst}_{G_{\le \gamma n}}(x, y)$. Splitting each entry $M_{u, v} = M_{u, v}^+ - M_{u, v}^-$ with $M_{u, v}^+ := \max(M_{u, v}, 0) \ge 0$ and $M_{u, v}^- := \max(-M_{u, v}, 0) \ge 0$, we obtain
$$\mathrm{NBConst}_{G_{\le \gamma n}}(x, y) \vdash_4 -2^{-n}\sum_{\mathrm{dist}(u,v) \le r} M_{u, v}\, x_v(1 - y_u) = 2^{-n}\sum_{\mathrm{dist}(u,v) \le r} \Big(M_{u, v}^+\big(-x_v(1 - y_u)\big) + M_{u, v}^-\big(x_v(1 - y_u)\big)\Big) \ge 0.$$

*Step 2 (Degree-4 quadratic lower bound on $\bar{y}$).* Applying the exact polynomial identity (3.4) with $a = x$, $b = 1 - y$, $d = r + 1$, and $t := 3/\lambda_0 > 0$ (using $\mu(B)(1 - \mu(B)) = \bar{y}(1 - \bar{y})$ and $b_u^2 - b_u = y_u^2 - y_u$) together with Step 1 yields
$$\mathrm{NBConst}_{G_{\le \gamma n}}(x, y) \vdash_4 \frac{t}{2}\bar{x}(1 - \bar{x}) + \frac{1}{2t}\bar{y}(1 - \bar{y}) - \lambda_0\bar{x}(1 - \bar{y}) \ge 0.$$
Multiplying by $2t > 0$ and adding the degree-$2$ square $(\bar{y} - t\lambda_0\bar{x})^2 = (\bar{y} - 3\bar{x})^2$ cancels $\bar{y}^2$ and $\bar{x}\bar{y}$ identically:
$$2t\left[\frac{t}{2}\bar{x}(1 - \bar{x}) + \frac{1}{2t}\bar{y}(1 - \bar{y}) - \lambda_0\bar{x}(1 - \bar{y})\right] + (\bar{y} - t\lambda_0\bar{x})^2 = \bar{y} - t(2\lambda_0 - t)\bar{x} + t^2(\lambda_0^2 - 1)\bar{x}^2.$$
With $t = 3/\lambda_0$, this equals $\bar{y} - (6 - 9\lambda_0^{-2})\bar{x} + (9 - 9\lambda_0^{-2})\bar{x}^2$. Since $\lambda_0 > 4$, we have $1 - 9\lambda_0^{-2} > \frac{7}{16} > 0$. Adding the degree-$2$ SoS polynomial $(1 - 9\lambda_0^{-2})\big(2^{-n}\sum_u x_u^2 - E_x\big) + 9\lambda_0^{-2}\bar{x}^2 = (1 - 9\lambda_0^{-2})\bar{x} + 9\lambda_0^{-2}\bar{x}^2$ yields
$$\mathrm{NBConst}_{G_{\le \gamma n}}(x, y) \vdash_4 \bar{y} - (5\bar{x} - 9\bar{x}^2) \ge 0. \tag{5.6}$$

*Step 3 (Degree-6 lifting to $p(1) = 1$).* Notice that every term in our degree-$4$ proof of (5.6) is of the form $u_0$ ($\deg u_0 \le 4$), $u_{u,v}(y_u - x_v)$ ($\deg u_{u,v} = 2$), or $v_w r_w$ ($\deg(v_w r_w) \le 4$). Multiplying the entire identity (5.6) by the degree-$2$ square $(1 - \bar{x})^2$ produces a valid **degree-$6$** Putinar SoS proof of
$$\mathrm{NBConst}_{G_{\le \gamma n}}(x, y) \vdash_6 (1 - \bar{x})^2\big(\bar{y} - 5\bar{x} + 9\bar{x}^2\big) \ge 0.$$
Separately, using $\bar{y} - \bar{x} = 2^{-n}\sum_{u \in V}(y_u - x_u)$ (sum of degree-$1$ inequality axioms since $u \in \Gamma_{G_{\le \gamma n}}(u)$) and the degree-$2$ Parseval identity
$$\bar{x}(2 - \bar{x}) = \bar{x} + \bar{x}(1 - \bar{x}) = \left(2^{-n}\sum_{w \in V} x_w^2 + \sum_{S \neq \emptyset}\widehat{x}(S)^2\right) - 2 E_x,$$
multiplying by $\bar{y} - \bar{x}$ yields a valid **degree-$3$** Putinar SoS proof of
$$\mathrm{NBConst}_{G_{\le \gamma n}}(x, y) \vdash_3 \bar{x}(2 - \bar{x})(\bar{y} - \bar{x}) \ge 0.$$
Summing the two proofs and using $(1 - \bar{x})^2 + \bar{x}(2 - \bar{x}) = 1$ gives (5.3) with
$$p(z) := (1 - z)^2(5z - 9z^2) + z^2(2 - z) = 5z - 17z^2 + 22z^3 - 9z^4.$$
Finally, $\deg(p) = 4 \le 6$, $p(0) = 0$, $p(1) = 5 - 17 + 22 - 9 = 1$, and for all $z \in [0, 2/17] \supset [0, 1/32]$,
$$p(z) - 3z = z\big((2 - 17z) + z^2(22 - 9z)\big) \ge 0.$$
Thus $G_{\le \gamma n}$ is a $(6, 1/32)$-certified SSVE. $\square$

---

## 6. Structural Boundary for Exact-Distance Frankl–Rödl Graphs $\mathrm{FR}^n_\gamma$

For integers $n \ge 2$ and $1 \le m \le n - 1$, let $\mathrm{FR}(n, m)$ denote the exact-distance graph on $V = \{-1, 1\}^n$ with edges $\{x, y\}$ whenever $\mathrm{dist}(x, y) = m$, and independent-set axioms
$$\mathcal{A}_{\mathrm{FR}(n, m)} := \{f_x^2 - f_x = 0\ (\forall x \in V)\} \cup \{f_x f_y = 0\ (\forall x, y \in V,\ \mathrm{dist}(x, y) = m)\}.$$
When $m = (1 - \gamma)n$ is even, this is the Frankl–Rödl graph $\mathrm{FR}^n_\gamma$. Unlike the distance-separation system $\mathcal{A}_{n, d}$ (Theorem 1), the threshold graph $G_{\ge (1-\gamma)n}$ (Corollary 1), and the noisy hypercube $G_{\le \gamma n}$ (Corollary 2), exact-distance $\mathrm{FR}^n_\gamma$ admits **no** degree-$2$ SoS certification of $\max\text{-}\mathrm{IS} = o_n(1)$ — even when all pairwise nonnegativity inequalities $f_x f_y \ge 0$ (Schrijver's $\vartheta'$ relaxation) are added. On the other hand, the natural dictator-like Schrijver witness cannot be lifted to degree-$6$ SoS.

**Proposition 3 (Degree-2 Barrier and Degree-6 Dictator Obstruction on $\mathrm{FR}(n, m)$).**
1. *(Degree-$2$ Schrijver $\vartheta'$ barrier)* *Let $n \ge 4$ and let $m = (1 - \gamma)n \in \mathbb{Z}$ with $\gamma \in (0, 1/4]$. Set $r := \lfloor \frac{1}{4\gamma}\rfloor \ge 1$, $\rho_m := 1 - \frac{2m}{n} = -(1 - 2\gamma)$, $u := (1 - 2\gamma)^{2r - 1}$, $\alpha := \frac{1}{1 + 2ru}$, and*
   $$P(t) := (1 - \alpha)t + \alpha t^{2r}, \qquad Q(t) := \frac{P(t) - P(\rho_m)}{1 - P(\rho_m)} = c_0 + c_1 t + c_{2r} t^{2r}.$$
   *Then $p := c_0 = \frac{-P(\rho_m)}{1 - P(\rho_m)} > 0$ and the matrix $M_1 \in \mathbb{R}^{V \times V}$ defined by $M_1(x, y) := p\, Q\!\left(\frac{\langle x, y \rangle}{n}\right)$ satisfies all Schrijver $\vartheta'$ constraints on $\mathrm{FR}(n, m)$: $M_1(x, x) = p$, $M_1(x, y) = 0$ whenever $\mathrm{dist}(x, y) = m$, $M_1(x, y) \ge 0$ for all $x, y \in V$, and $M_1 - p^2 J \succeq 0$ (where $J$ is the all-ones matrix). Consequently,*
   $$\frac{\vartheta'(\mathrm{FR}(n, m))}{2^n} \ge p > \frac{1}{2} - (e + 2)\gamma. \tag{6.1}$$
2. *(Degree-$2$ subcube bound and degree-$6$ dictator obstruction)* *For every $n \ge 2$ and every integer $1 \le m \le n - 1$:*
   - *(a)* *For every $T \subseteq [n]$ with $|T| \le n - m$ and every $\sigma \in \{-1, 1\}^T$,*
     $$\mathcal{A}_{\mathrm{FR}(n, m)} \vdash_2 \mathbb{E}\big[f \mid x|_T = \sigma\big] \le \frac{1}{2}. \tag{6.2}$$
   - *(b)* *Writing $F_x := 2 f_x - 1$ and $W^1[F] := \sum_{i=1}^n \widehat{F}(\{i\})^2$,*
     $$\mathcal{A}_{\mathrm{FR}(n, m)} \vdash_6 W^1[2f - 1] \le \frac{97}{100}. \tag{6.3}$$
   *In particular, since the witness $M_1$ of Part 1 satisfies $\tilde{\mathbb{E}}_{M_1}[W^1[2f - 1]] = 4 p c_1 = 1 - O(\gamma) > \frac{97}{100}$ for all sufficiently small $\gamma$, no degree-$6$ pseudoexpectation on $\mathrm{FR}^n_\gamma$ can extend $M_1$.*

*Proof.*

**Part 1.** Since $r \ge 1$ and $\gamma \in (0, 1/4]$, we have $u = (1 - 2\gamma)^{2r - 1} \in (0, 1)$ and $\alpha = (1 + 2ru)^{-1} \in (0, 1)$. Differentiating $P(t) = (1 - \alpha)t + \alpha t^{2r}$ yields
$$P'(t) = (1 - \alpha) + 2r\alpha t^{2r - 1}, \qquad P''(t) = 2r(2r - 1)\alpha t^{2r - 2} \ge 0 \quad (\forall t \in \mathbb{R}).$$
At $t = \rho_m = -(1 - 2\gamma)$, since $2r - 1$ is odd, $\rho_m^{2r - 1} = -u$, so $P'(\rho_m) = (1 - \alpha) - 2r\alpha u = 0$. By convexity ($P'' \ge 0$ everywhere on $\mathbb{R}$), $\rho_m$ is the unique global minimizer of $P$ on $\mathbb{R}$, with minimum value
$$P(\rho_m) = -(1 - \alpha)(1 - 2\gamma) + \alpha(1 - 2\gamma)u = -(1 - 2\gamma)\frac{(2r - 1)u}{1 + 2ru} < 0.$$
Therefore $1 - P(\rho_m) > 1$, $c_0 = \frac{-P(\rho_m)}{1 - P(\rho_m)} > 0$, $c_1 = \frac{1 - \alpha}{1 - P(\rho_m)} > 0$, $c_{2r} = \frac{\alpha}{1 - P(\rho_m)} > 0$, $Q(1) = c_0 + c_1 + c_{2r} = 1$, $Q(\rho_m) = 0$, and $Q(t) \ge 0$ for all $t \in \mathbb{R}$.

For $M_1(x, y) := p\, Q(\langle x, y \rangle / n)$ with $p = c_0$:
- $M_1(x, x) = p\, Q(1) = p$;
- if $\mathrm{dist}(x, y) = m$, then $\langle x, y \rangle / n = 1 - 2m/n = \rho_m$, so $M_1(x, y) = p\, Q(\rho_m) = 0$;
- $M_1(x, y) \ge 0$ for all $x, y \in V$ since $p > 0$ and $Q(t) \ge 0$ for all $t \in \mathbb{R}$;
- letting $G_{x, y} := \frac{\langle x, y \rangle}{n} = \frac{1}{n}\sum_{i=1}^n x_i y_i$, we have $G \succeq 0$ and $G^{\circ 2r}$ (the $2r$-th entrywise power, $(G^{\circ 2r})_{x, y} = n^{-2r}\sum_{(i_1,\dots,i_{2r}) \in [n]^{2r}} (\prod_{j=1}^{2r} x_{i_j})(\prod_{j=1}^{2r} y_{i_j})$) is also a Gram matrix hence $G^{\circ 2r} \succeq 0$. Since $p = c_0$,
  $$M_1 - p^2 J = p c_1 G + p c_{2r} G^{\circ 2r} \succeq 0.$$
Thus $\begin{pmatrix} 1 & p \mathbf{1}^T \\ p \mathbf{1} & M_1 \end{pmatrix} \succeq 0$ is a feasible dual/primal Schrijver $\vartheta'$ solution of objective value $p \cdot 2^n$, proving $\vartheta'(\mathrm{FR}(n, m))/2^n \ge p$.

To prove $p > \frac{1}{2} - (e + 2)\gamma$, note first that for every $t \in (0, 1)$,
$$\left(\frac{1}{t} - 1\right)\ln(1 - t) = -(1 - t)\sum_{j=1}^\infty \frac{t^{j-1}}{j} = -1 + \sum_{j=1}^\infty \frac{t^j}{j(j + 1)} > -1.$$
Since $2r - 1 \le \frac{1}{2\gamma} - 1$, taking $t = 2\gamma \in (0, 1/2]$ yields $u = (1 - 2\gamma)^{2r - 1} \ge (1 - 2\gamma)^{\frac{1}{2\gamma} - 1} > e^{-1}$, i.e., $u^{-1} < e$. Since $s \mapsto \frac{s + 1}{s + 2r} = 1 - \frac{2r - 1}{s + 2r}$ is strictly increasing on $s > 0$ (as $2r \ge 2$) and $2r > \frac{1}{2\gamma} - 2$ implies $e + 2r > \frac{1}{2\gamma} + (e - 2) > \frac{1}{2\gamma}$, we obtain
$$\frac{1 + u}{1 + 2ru} = \frac{u^{-1} + 1}{u^{-1} + 2r} < \frac{e + 1}{e + 2r} < 2(e + 1)\gamma.$$
Hence
$$-P(\rho_m) = (1 - 2\gamma)\left(1 - \frac{1 + u}{1 + 2ru}\right) > (1 - 2\gamma)\big(1 - 2(e + 1)\gamma\big) > 1 - (2e + 4)\gamma.$$
If $(2e + 4)\gamma \ge 1$, then $\frac{1}{2} - (e + 2)\gamma \le 0 < p$ holds trivially. If $\delta := (2e + 4)\gamma < 1$, then $-P(\rho_m) > 1 - \delta > 0$, so monotonicity of $s \mapsto \frac{s}{1 + s}$ gives
$$p = \frac{-P(\rho_m)}{1 - P(\rho_m)} > \frac{1 - \delta}{2 - \delta} = \frac{1}{2} - \frac{\delta}{2(2 - \delta)} > \frac{1}{2} - \frac{\delta}{2} = \frac{1}{2} - (e + 2)\gamma.$$
This proves (6.1).

**Part 2(a).** Fix $T \subseteq [n]$ with $|T| \le n - m$ and $\sigma \in \{-1, 1\}^T$, and let $C_{T, \sigma} := \{x \in V : x|_T = \sigma\}$. Every $x \in C_{T, \sigma}$ has exactly $D := \binom{n - |T|}{m} \ge 1$ vertices $y \in C_{T, \sigma}$ with $\mathrm{dist}(x, y) = m$. For every such pair $(x, y)$, we have the exact degree-$2$ identity
$$1 - f_x - f_y = (1 - f_x - f_y)^2 - (f_x^2 - f_x) - (f_y^2 - f_y) - 2 f_x f_y.$$
Averaging this identity over all $|C_{T, \sigma}| \cdot D$ ordered pairs $(x, y) \in C_{T, \sigma}^2$ with $\mathrm{dist}(x, y) = m$ gives $1 - 2\,\mathbb{E}[f \mid x|_T = \sigma]$ on the left-hand side and a degree-$2$ SoS certificate modulo $\mathcal{A}_{\mathrm{FR}(n, m)}$ on the right-hand side. Dividing by $2$ proves (6.2).

**Part 2(b).** Let $F_x := 2 f_x - 1$, so $F_x^2 - 1 = 4(f_x^2 - f_x)$, $\widehat{F}(\emptyset) = 2\mathbb{E}[f] - 1$, and $\widehat{F}(\{i\}) = 2\widehat{f}(\{i\}) = \mathbb{E}[f \mid x_i = 1] - \mathbb{E}[f \mid x_i = -1]$ for all $i \in [n]$. Let $w := W^1[F] = \sum_{i=1}^n \widehat{F}(\{i\})^2$ and $F_1(x) := \sum_{i=1}^n \widehat{F}(\{i\}) x_i$.

*Step 1 (Degree-6 fourth-moment coordinate bound).* Since $1 \le n - m$, applying (6.2) with $T = \{i\}$ gives $\mathcal{A}_{\mathrm{FR}(n, m)} \vdash_2 \frac{1}{2} - \mathbb{E}[f \mid x_i = s] \ge 0$ for each $s \in \{-1, 1\}$. Using the exact algebraic factorization
$$(1 - 2\mathbb{E}[f])^2 - \widehat{F}(\{i\})^2 = 4\left(\frac{1}{2} - \mathbb{E}[f \mid x_i = 1]\right)\left(\frac{1}{2} - \mathbb{E}[f \mid x_i = -1]\right),$$
the product of the two degree-$2$ SoS proofs yields a degree-$4$ SoS proof of $(1 - 2\mathbb{E}[f])^2 - \widehat{F}(\{i\})^2 \ge 0$. Multiplying by the degree-$2$ square $\widehat{F}(\{i\})^2$ and summing over $i = 1, \dots, n$ yields
$$\mathcal{A}_{\mathrm{FR}(n, m)} \vdash_6 \sum_{i=1}^n \widehat{F}(\{i\})^4 \le (1 - 2\mathbb{E}[f])^2 w.$$
Furthermore, by Parseval for $F$,
$$1 - w - (1 - 2\mathbb{E}[f])^2 = \sum_{|S| \ge 2} \widehat{F}(S)^2 - 4 E_f$$
is a degree-$2$ SoS modulo Booleanity; multiplying by the degree-$2$ SoS $w = \sum_i \widehat{F}(\{i\})^2$ gives $\mathcal{A}_{\mathrm{FR}(n, m)} \vdash_4 (1 - 2\mathbb{E}[f])^2 w \le (1 - w) w$, and hence
$$\mathcal{A}_{\mathrm{FR}(n, m)} \vdash_6 \sum_{i=1}^n \widehat{F}(\{i\})^4 \le w(1 - w). \tag{6.4}$$

*Step 2 (Exact two-square degree-6 SoS FKN inequality).* In $\mathbb{R}[t, s]$, direct expansion verifies the exact rational identity:
$$\begin{aligned}
37(t - s)^2 + \frac{1}{36} t^6 - (t^2 - 1)^2 &= \left(6 s - \frac{37}{6} t + \frac{1}{6} t^3\right)^2 + \left(\frac{51}{50} t^2 s - \frac{50}{51} t\right)^2 \\
&\quad + \frac{115}{10404} t^2 + \frac{341}{22500} t^4 + \left(1 - \frac{2601}{2500} t^4\right)(s^2 - 1).
\end{aligned} \tag{6.5}$$
Substituting $t = F_1(x)$ (degree $1$ in $f$) and $s = F_x$ (degree $1$ in $f$, with $s^2 - 1 = 4(f_x^2 - f_x)$), every term on the right-hand side of (6.5) has degree $\le 6$ in $f$. Averaging over $x \in V$ gives
$$\mathrm{Bool}(f) \vdash_6 37\,\mathbb{E}[(F_1 - F)^2] + \frac{1}{36}\mathbb{E}[F_1^6] - \mathbb{E}[(F_1^2 - 1)^2] \ge 0.$$
Expanding the three expectations as exact polynomials in $\{\widehat{F}(\{i\})\}_{i=1}^n$ (using $\mathbb{E}[x_i x_j] = \delta_{i, j}$ and independence of the coordinates of $x \sim V$):
- $\mathbb{E}[(F_1 - F)^2] = \mathbb{E}[F^2] - \mathbb{E}[F_1^2] = 1 - w + 4 E_f$;
- $\mathbb{E}[(F_1^2 - 1)^2] = \mathbb{E}[F_1^4] - 2\mathbb{E}[F_1^2] + 1 = 3w^2 - 2\sum_{i=1}^n \widehat{F}(\{i\})^4 - 2w + 1$;
- $\mathbb{E}[F_1^6] = 15 w^3 - 30 w \sum_{i=1}^n \widehat{F}(\{i\})^4 + 16\sum_{i=1}^n \widehat{F}(\{i\})^6$, so
  $$15 w^3 - \mathbb{E}[F_1^6] = 14\sum_{i=1}^n \widehat{F}(\{i\})^6 + 30\sum_{i \neq j} \widehat{F}(\{i\})^4 \widehat{F}(\{j\})^2, \tag{6.6}$$
  which is an explicit degree-$6$ sum of monomial squares.

Combining the averaged identity (6.5), the degree-$6$ SOS (6.6) scaled by $\frac{1}{36}$, and $2$ times (6.4) yields
$$\mathcal{A}_{\mathrm{FR}(n, m)} \vdash_6 P_{\mathrm{cub}}(w) := 37(1 - w) + \frac{5}{12} w^3 - \big(3w^2 - 2w(1 - w) - 2w + 1\big) = 36 - 33w - 5w^2 + \frac{5}{12} w^3 \ge 0.$$

*Step 3 (Exact rational Lukács certificate).* Direct expansion verifies the exact polynomial identity in $\mathbb{R}[w]$:
$$\frac{97}{100} - w = \frac{1}{42} P_{\mathrm{cub}}(w) + (1 - w)\, p_{\mathrm{L}}(w) + w\, q_{\mathrm{L}}(w), \tag{6.7}$$
where
$$p_{\mathrm{L}}(w) := \frac{79}{700} - \frac{2131}{12600} w + \frac{277}{2520} w^2, \qquad q_{\mathrm{L}}(w) := \frac{853}{12600} - \frac{4}{25} w + \frac{1}{10} w^2.$$
Completing the square on each quadratic shows that both are explicit sums of squares in $\mathbb{R}[w]$ (hence degree-$4$ SOS in $f$):
$$p_{\mathrm{L}}(w) = \frac{277}{2520}\left(w - \frac{2131}{2770}\right)^2 + \frac{3336719}{69804000}, \qquad q_{\mathrm{L}}(w) = \frac{1}{10}\left(w - \frac{4}{5}\right)^2 + \frac{233}{63000}. \tag{6.8}$$
Since $w = \sum_{i=1}^n \widehat{F}(\{i\})^2$ and $1 - w = \sum_{|S| \neq 1} \widehat{F}(S)^2 - 4 E_f$ are degree-$2$ SoS modulo Booleanity, $(1 - w)\, p_{\mathrm{L}}(w)$ and $w\, q_{\mathrm{L}}(w)$ are degree-$6$ SoS modulo Booleanity. Therefore (6.7) establishes $\mathcal{A}_{\mathrm{FR}(n, m)} \vdash_6 W^1[2f - 1] \le \frac{97}{100}$.

Finally, for $M_1(x, y) = p(c_0 + c_1 \frac{\langle x, y \rangle}{n} + c_{2r} (\frac{\langle x, y \rangle}{n})^{2r})$ from Part 1, since $(\langle x, y \rangle / n)^{2r}$ is an even function of $\langle x, y \rangle$ it has zero degree-$1$ Fourier projection, so for every $i \in [n]$,
$$\tilde{\mathbb{E}}_{M_1}[\widehat{F}(\{i\})^2] = 4\,\tilde{\mathbb{E}}_{M_1}[\widehat{f}(\{i\})^2] = 4\cdot 2^{-2n}\sum_{x, y \in V} x_i y_i M_1(x, y) = \frac{4 p c_1}{n},$$
and summing over $i = 1, \dots, n$ yields $\tilde{\mathbb{E}}_{M_1}[W^1[2f - 1]] = 4 p c_1$. As $\gamma \to 0^+$, $p = \frac{1}{2} - O(\gamma)$ and $c_1 = \frac{1 - \alpha}{1 - P(\rho_m)} = \frac{1}{2} - O(\gamma)$, so $4 p c_1 = 1 - O(\gamma) > \frac{97}{100}$ for all sufficiently small $\gamma$, incompatible with (6.3). $\square$

---

## References

1. M. Kauers, R. O'Donnell, L.-Y. Tan, and Y. Zhou, *Hypercontractive inequalities via SOS, and the Frankl–Rödl graph*, `arXiv:1212.5324` (2012/2016); *Proc. SODA 2014*, `DOI:10.1137/1.9781611973402.119`; *Discrete Analysis* **2016:4**, 20 pp., `DOI:10.19086/da.612`.
2. M. Bafna, J.-T. Hsieh, and P. K. Kothari, *Rounding Large Independent Sets on Expanders*, `arXiv:2405.10238` (2024); *Proc. 57th Annual ACM Symposium on Theory of Computing (STOC '25)*, pp. 631–642, `DOI:10.1145/3717823.3718137`.
3. F. R. K. Chung, V. Faber, and T. A. Manteuffel, *An upper bound on the diameter of a graph from eigenvalues associated with its Laplacian*, *SIAM J. Discrete Math.* **7** (1994), 443–457.
4. F. R. K. Chung, A. Grigor'yan, and S.-T. Yau, *Upper bounds for eigenvalues of the discrete and continuous Laplace operators*, *Adv. Math.* **117** (1996), 165–178.
5. P. Frankl and V. Rödl, *Forbidden intersections*, *Trans. Amer. Math. Soc.* **300** (1987), no. 1, 259–286.
6. L. H. Harper, *Optimal numberings and isoperimetric problems on graphs*, *J. Combinatorial Theory* **1** (1966), 385–393.
7. A. Schrijver, *A comparison of the Delsarte and Lovász bounds*, *IEEE Trans. Inform. Theory* **25** (1979), no. 4, 425–429.
8. S. Benabbas, S. O. Chan, K. Georgiou, and A. Magen, *Tight gaps for Vertex Cover in the Sherali–Adams SDP hierarchy*, *Proc. FSTTCS 2011*, LIPIcs Vol. 13, pp. 41–54.
9. K. Georgiou, A. Magen, T. Pitassi, and I. Tourlakis, *Integrality gaps of $2 - o(1)$ for Vertex Cover SDPs in the Lovász–Schrijver hierarchy*, *SIAM J. Comput.* **39** (2010), no. 8, 3553–3570.
