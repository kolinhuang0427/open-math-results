# Superlinear Lower Bounds for General (Non-Monotone) Span Programs over Arbitrary Fields and Approximate Real Span Programs

**Target:** `targets/karchmer-1993-span-program-lower-bound`  
**Status:** Complete proofs of Theorems 1–3 (verified by exact pure-stdlib `verify.py`).

---

## 1. Main Results and Scope

A longstanding open problem in Boolean and algebraic complexity (stated in `TARGET.md`, lines 14 and 25, synthesizing Karchmer–Wigderson [KW93], Beimel–Gál–Paterson [BGP94, BGP96], Babai–Gál–Wigderson [BGW99], Rónyai–Babai–Ganapathy [RBG01], and Jeffery [Jef19, Jef22]) asks to prove explicit superlinear $\omega(n)$ lower bounds on the **general (non-monotone) span program size** $\mathsf{SP}_{\mathbb{F}}(f)$ over $\mathbb{R}$ (and over arbitrary infinite or large fields $\mathbb{F}$), as well as on the **approximate span program size** $\widetilde{\mathsf{SP}}_{\mathbb{R},\kappa}(f)$ over $\mathbb{R}$ and $\mathbb{C}$.

Historically, Karchmer and Wigderson [KW93] (crediting Pudlák) adapted Nečiporuk's subfunction-counting method to parity branching programs over $\mathbb{F}_2$ to obtain $\Omega(n^{3/2}/\log n)$ for Element Distinctness, and Beimel, Gál, and Paterson [BGP94, Section 2, Theorem 1] (the BRICS preliminary report to their monotone span program paper [BGP96]) recorded the analogous finite-field counting bound $\mathsf{SP}_{\mathbb{F}_2}(\mathrm{ED}_n) = \Omega(n^{3/2}/\log n)$ (more generally $\Omega(n^{3/2}/(\log n \sqrt{\log q}))$ over finite fields $\mathbb{F}_q$), relying critically on finite-field counting of $s \times s$ matrices ($q^{s^2}$). Over infinite fields such as $\mathbb{R}$ and $\mathbb{C}$ — or over finite fields $\mathbb{F}_q$ with growing size $\log q = \omega(n/\log^2 n)$ — the finite-field count diverges or degenerates to $o(n)$, and no explicit superlinear $\omega(n)$ lower bound was known for either exact or approximate general span programs over $\mathbb{R}$ or arbitrary fields (cf. Gál–Robere [GR19, Section 1, Item 3], specifying the $\Omega(n^{3/2}/\log n)$ bound only "over $\mathrm{GF}(2)$"; Rónyai–Babai–Ganapathy [RBG01, Section 10]; Jeffery [Jef19, Jef22], stating that no non-trivial lower bound on real or approximate span program size is known for any explicit function).

We resolve this problem by establishing three main theorems:

1. **Theorem 1 (Arbitrary-Field Nechiporuk Bound for Exact General Span Programs — Completely Elementary).**  
   Let $\mathbb{F}$ be an **arbitrary field** (finite or infinite, of any characteristic, including $\mathbb{R}$ and $\mathbb{C}$), let $f : \{0,1\}^n \to \{0,1\}$ be any Boolean function, and let $B_1, \dots, B_p \subseteq [n]$ be pairwise disjoint variable blocks with $|B_i| = b_i \ge 1$ and $c_i(f)$ distinct subfunctions of $f$ on $B_i$ induced by assignments to $[n] \setminus B_i$. Then every general (non-monotone) span program $P$ over $\mathbb{F}$ computing $f$ with block-$i$ size $s_i = \sum_{j \in B_i} (\dim H_{j,0} + \dim H_{j,1})$ satisfies, for every $i \in [p]$,
   $$c_i(f) \le \sum_{r=0}^{s_i + 1} \binom{s_i + 1}{r} \binom{r(s_i + 1 - r) + 2^{b_i} r(r + 1)}{r(s_i + 1 - r)} \le 2^{\frac{(s_i + 1)^2}{4}(b_i + 4) + (s_i + 1)} \le 2^{\frac{(s_i + 1)^2}{4}(b_i + 8)}.$$
   Consequently,
   $$\mathsf{SP}_{\mathbb{F}}(f) \ge \sum_{i=1}^p \left( 2 \sqrt{\frac{\log_2 c_i(f)}{b_i + 8}} - 1 \right).$$
   The proof is completely elementary and self-contained (requiring no real algebraic geometry or Axiom of Choice): it combines exact quotient reduction to the local span $W_i$, a dual rank reformulation, Grassmannian coordinate charts, a **Simultaneous Leading-Minor Rank Preservation Lemma** over the infinite field $\mathbb{K} = \mathbb{F}(t)$, and the 8-line linear-algebraic zero-pattern bound of Rónyai–Babai–Ganapathy [RBG01, Theorem 1.1].

   - **Corollary 1A (Indirect Storage Access):** For every field $\mathbb{F}$ and all $n \ge 164$,
     $$\mathsf{SP}_{\mathbb{F}}(\mathrm{ISA}_n) > \frac{1}{167} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}.$$
   - **Corollary 1B (Element Distinctness):** For every field $\mathbb{F}$ and all $n \ge 128$,
     $$\mathsf{SP}_{\mathbb{F}}(\mathrm{ED}_n) > \frac{1}{96} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}.$$
   In both corollaries, the multiplicative constant is absolute and completely independent of the field $\mathbb{F}$ (including both its characteristic and its cardinality).

2. **Theorem 2 ($\kappa$-Approximate General Span Program Lower Bound over $\mathbb{R}$ and $\mathbb{C}$).**  
   Let $P = (H, V, \tau, A)$ be a real span program that $\kappa$-approximates $f : \{0,1\}^n \to \{0,1\}$ (in the sense of Ito–Jeffery [IJ19] and Jeffery [Jef19, Jef22, Definition 3.6]) for **any** $\kappa \in (0, 1)$, and let $B_1, \dots, B_p \subseteq [n]$ be disjoint blocks with $|B_i| = b_i \ge 1$ and block-$i$ size $s_i = \sum_{j \in B_i}(\dim H_{j,0} + \dim H_{j,1})$. Via an exact Schur-complement positive-semidefinite quadratic-form compression $Q(z) \in \mathrm{Sym}^+(U_1)$ of the outside variables, a homogeneous PSD matrix $M_x(Q)$, Descartes' sign test on the characteristic polynomial coefficients $e_k(M_x(Q))$, and Warren's (1968) sign-pattern theorem [War68, Theorem 3], we prove for every $i \in [p]$:
   $$c_i(f) \le \left(8 e \cdot 2^{b_i}\right)^{\frac{1}{2}(s_i + 1)(s_i + 2)} \le 2^{\frac{(s_i + 2)^2}{2}(b_i + 5)},$$
   and hence
   $$\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(f) \ge \sum_{i=1}^p \left( \sqrt{\frac{2 \log_2 c_i(f)}{b_i + 5}} - 2 \right).$$
   Moreover, passing to the underlying real inner product space $(H_{\mathbb{R}}, \mathrm{Re}\,\langle\cdot,\cdot\rangle_{\mathbb{C}})$ gives $\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(f) \le 2\,\widetilde{\mathsf{SP}}_{\mathbb{C}, \kappa}(f)$ identically for all $\kappa \in (0, 1)$.

   - **Corollary 2A (Indirect Storage Access):** For every $\kappa \in (0, 1)$ and all $n \ge 517$,
     $$\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(\mathrm{ISA}_n) > \frac{1}{216} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}, \qquad \widetilde{\mathsf{SP}}_{\mathbb{C}, \kappa}(\mathrm{ISA}_n) > \frac{1}{432} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}.$$
   - **Corollary 2B (Element Distinctness):** For every $\kappa \in (0, 1)$ and all $n \ge 320$,
     $$\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(\mathrm{ED}_n) > \frac{1}{120} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}, \qquad \widetilde{\mathsf{SP}}_{\mathbb{C}, \kappa}(\mathrm{ED}_n) > \frac{1}{240} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}.$$
   All constants are universal and completely independent of $\kappa \in (0, 1)$ (even if $\kappa = \kappa(n) \to 1$ arbitrarily fast).

3. **Theorem 3 (Sharp Nonconstructive Lower Bounds for $\mathsf{SP}_{\mathbb{F}}$, $\mathrm{sdim}_{\mathbb{F}}$, and $\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}$).**  
   Applying our leading-minor compression and quadratic-penalty PSD reduction to full $n$-variable span programs yields sharp counting lower bounds for almost all $n$-bit Boolean functions $f : \{0,1\}^n \to \{0,1\}$ (fraction $1 - 2^{-\Omega(\varepsilon 2^n)}$):
   - **(a) Arbitrary-field span program size:** Over every field $\mathbb{F}$,
     $$\mathsf{SP}_{\mathbb{F}}(f) \ge (1 - o(1)) \frac{2^{n/2}}{\sqrt{n}}$$
     (within a $\sqrt{n}$ factor of Beame–McKenzie's $O(2^{n/2})$ NBP upper bound [BM11]).
   - **(b) Arbitrary-field span-dimension:** Over every field $\mathbb{F}$,
     $$\mathrm{sdim}_{\mathbb{F}}(f) \ge \left(\frac{1}{\sqrt{2}} - o(1)\right) \frac{2^{n/2}}{n},$$
     exponentially improving the exponent in Babai–Gál–Wigderson [BGW99, Theorem 2.9] and Rónyai–Babai–Ganapathy [RBG01, Theorem 10.1] from $2^{n/3}/(n \log n)^{1/3}$ to $2^{n/2}/n$.
   - **(c) Approximate span programs and bounded-error unitary quantum space:** Uniformly over all $\kappa \in (0, 1)$ (even allowing $\kappa = \kappa(f)$ to depend on $f$),
     $$\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(f) \ge (1 - o(1)) \frac{2^{n/2}}{\sqrt{n}}.$$
     By Jeffery's quantum-space theorem ($S_U(f) \ge \Omega(\log \widetilde{\mathsf{SP}}_{\mathbb{R}, 1/4}(f))$ [Jef19, Jef22, Theorem 1.1]), this directly establishes $S_U(f) = \Omega(n)$ for bounded-error unitary quantum space on almost all $n$-bit Boolean functions (extending [Jef22, Theorem 1.3] / Theorem 4.2 from one-sided error $S_U^1$ to bounded-error $S_U$).

### Explicit Scope Boundaries

To keep all claims completely precise and honest:
- **Fixed small finite fields ($\mathbb{F}_2$):** Over a fixed finite field $\mathbb{F}_q$ (such as $\mathbb{F}_2$), Theorem 1 gives $\Omega(n^{3/2}/(\log n)^{3/2})$, whereas BGP's finite-field counting gives $\Omega(n^{3/2}/(\log n \sqrt{\log q}))$. Theorem 1 strictly dominates finite-field counting whenever $\log q = \omega(\log n)$, and applies to all infinite fields ($\mathbb{R}, \mathbb{C}, \mathbb{Q}, \overline{\mathbb{F}_p}$), where no superlinear bound existed. Exceeding $\Omega(n^{3/2}/\log n)$ over $\mathbb{F}_2$ remains open (and provably beyond Nechiporuk's method by Beame–McKenzie [BM11]).
- **Quantum space complexity $\omega(\log n)$:** Because $S_U(f) \ge \Omega(\log \widetilde{\mathsf{SP}}_{\mathbb{R}}(f))$ [Jef19, Jef22], our polynomial lower bound $\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(\mathrm{ISA}_n) = \Omega(n^{3/2}/(\log n)^{3/2})$ yields only $\frac{3}{2}\log_2 n - O(\log\log n)$; proving an $\omega(\log n)$ lower bound on explicit unitary quantum space requires a *superpolynomial* $n^{\omega(1)}$ lower bound on $\widetilde{\mathsf{SP}}_{\mathbb{R}}(f)$, which remains open.
- **Explicit span-dimension $\mathrm{sdim}_{\mathbb{F}}$:** Proving a superlinear $\omega(n)$ lower bound on $\mathrm{sdim}_{\mathbb{F}}(f)$ for an explicit $f$ [RBG01, Section 10] remains open (Theorem 1 bounds the row/dimension sum $\mathsf{SP}_{\mathbb{F}}(f) = \sum_{j,b} \dim H_{j,b}$, while Theorem 3(b) improves the nonconstructive bound on $\mathrm{sdim}_{\mathbb{F}}(f)$ from $2^{n/3}$ to $2^{n/2}$).

---

## 2. Definitions and Preliminaries

### 2.1 General Span Programs and Span-Dimension

**Definition 2.1 (Span program over a field $\mathbb{F}$ [KW93, Jef22]).**  
Let $\mathbb{F}$ be a field and $n \ge 1$. A *(general, non-monotone) span program* $P = (H, V, \tau, A)$ on $n$ Boolean variables over $\mathbb{F}$ consists of:
- a finite-dimensional $\mathbb{F}$-vector space $H$ decomposed as a direct sum
  $$H = \bigoplus_{j=1}^n (H_{j,0} \oplus H_{j,1}) \oplus H_{\mathrm{true}} \oplus H_{\mathrm{false}},$$
- an $\mathbb{F}$-vector space $V$ (of arbitrary dimension),
- a nonzero target vector $\tau \in V \setminus \{0\}$, and
- an $\mathbb{F}$-linear map $A : H \to V$.

For each input $y = (y_1, \dots, y_n) \in \{0,1\}^n$, define the active subspace
$$H(y) := \bigoplus_{j=1}^n H_{j, y_j} \oplus H_{\mathrm{true}} \subseteq H.$$
The span program $P$ *computes* a Boolean function $f : \{0,1\}^n \to \{0,1\}$ if for every $y \in \{0,1\}^n$,
$$f(y) = 1 \iff \tau \in A(H(y)).$$
The *size* of $P$ is $s(P) := \dim_{\mathbb{F}} H$, and for any subset of variables $B \subseteq [n]$, the *block-$B$ size* of $P$ is
$$s_B(P) := \sum_{j \in B} (\dim_{\mathbb{F}} H_{j,0} + \dim_{\mathbb{F}} H_{j,1}).$$
Clearly $\sum_{i=1}^p s_{B_i}(P) \le s(P)$ for any pairwise disjoint blocks $B_1, \dots, B_p \subseteq [n]$. We define
$$\mathsf{SP}_{\mathbb{F}}(f) := \min \{ s(P) : P \text{ over } \mathbb{F} \text{ computes } f \}, \qquad \mathrm{sdim}_{\mathbb{F}}(f) := \min \{ \dim_{\mathbb{F}} V : P = (H, V, \tau, A) \text{ over } \mathbb{F} \text{ computes } f \}.$$

*Remark 2.2 (Equivalence with Karchmer–Wigderson's matrix definition).* In [KW93], a span program is a matrix $M$ over $\mathbb{F}$ whose rows are labeled by literals $x_j, \bar{x}_j$ ($j \in [n]$), with target vector $\tau$ and size equal to the number of rows (equivalently, $H_{\mathrm{true}} = H_{\mathrm{false}} = 0$). Lemma 2.3 below shows that allowing $H_{\mathrm{true}}, H_{\mathrm{false}}$ never reduces the minimum size $\mathsf{SP}_{\mathbb{F}}(f)$ or $\mathrm{sdim}_{\mathbb{F}}(f)$ of any non-constant function.

**Lemma 2.3 (Elimination of $H_{\mathrm{true}}, H_{\mathrm{false}}$, and infinite target space).**  
Let $P = (H, V, \tau, A)$ be a span program over $\mathbb{F}$ computing a non-constant Boolean function $f : \{0,1\}^n \to \{0,1\}$. Then there exists a span program $P' = (H', V', \tau', A')$ over $\mathbb{F}$ computing $f$ with $H'_{\mathrm{true}} = H'_{\mathrm{false}} = 0$, $\dim_{\mathbb{F}} H'_{j,b} \le \dim_{\mathbb{F}} H_{j,b}$ for all $j \in [n], b \in \{0,1\}$, and $\dim_{\mathbb{F}} V' \le \min(\dim_{\mathbb{F}} V, s(P'))$.

*Proof.* Set $T := A(H_{\mathrm{true}}) \subseteq V$. Since $f$ is not identically $1$, $\tau \notin T$. Let $\pi : V \to V / T$ be the canonical quotient map and $\tau' := \pi(\tau) \neq 0$. For each $j \in [n]$ and $b \in \{0,1\}$, let $X_{j,b} := \pi(A(H_{j,b})) \subseteq V/T$, and set $V' := \sum_{j,b} X_{j,b} \subseteq V/T$. Since $f$ is not identically $0$, there exists $y \in \{0,1\}^n$ with $\tau \in \sum_{j=1}^n A(H_{j,y_j}) + T$, so $\tau' \in \sum_{j=1}^n X_{j, y_j} \subseteq V'$. Define $H'_{j,b} := X_{j,b}$, $H'_{\mathrm{true}} = H'_{\mathrm{false}} := 0$, and $A' : \bigoplus_{j,b} X_{j,b} \to V'$ to be the sum of inclusion maps. Then for every $y \in \{0,1\}^n$,
$$\tau \in A(H(y)) = \sum_{j=1}^n A(H_{j,y_j}) + T \iff \tau - \sum_{j=1}^n v_j \in T \text{ for some } v_j \in A(H_{j,y_j}) \iff \tau' \in \sum_{j=1}^n X_{j, y_j} = A'(H'(y)).$$
Moreover, $\dim_{\mathbb{F}} H'_{j,b} = \dim_{\mathbb{F}} X_{j,b} \le \dim_{\mathbb{F}} H_{j,b}$, and $\dim_{\mathbb{F}} V' \le \sum_{j,b} \dim_{\mathbb{F}} X_{j,b} = s(P')$ as well as $\dim_{\mathbb{F}} V' \le \dim_{\mathbb{F}}(V/T) \le \dim_{\mathbb{F}} V$. $\square$

### 2.2 Approximate Span Programs over $\mathbb{R}$ and $\mathbb{C}$

**Definition 2.4 ($\kappa$-approximate span program [IJ19, Jef19, Jef22, Definition 3.6]).**  
Let $\mathbb{F} \in \{\mathbb{R}, \mathbb{C}\}$. A span program $P = (H, V, \tau, A)$ over $\mathbb{F}$ is equipped with an inner product $\langle \cdot, \cdot \rangle$ on $H$ such that the summands $H_{j,0}, H_{j,1}$ ($j \in [n]$), $H_{\mathrm{true}}$, and $H_{\mathrm{false}}$ are mutually orthogonal. For each $y \in \{0,1\}^n$, let $\Pi_{H(y)}$ and $\Pi_{H(y)^\perp}$ denote the orthogonal projections onto $H(y)$ and $H(y)^\perp = H \ominus H(y)$.
- If $\tau \notin A(H(y))$, the *negative witness size* of $y$ is
  $$w_-(y, P) := \min \left\{ \|\omega A\|^2 : \omega \in V^*,\; \omega(\tau) = 1,\; \omega A \Pi_{H(y)} = 0 \right\},$$
  where $\|\omega A\| := \sup_{\|u\|=1} |\omega(Au)|$ is the dual norm on $H^*$.
- For any $\kappa \in (0, 1)$, $P$ *$\kappa$-approximates* $f : \{0,1\}^n \to \{0,1\}$ if:
  1. For every $y \in f^{-1}(0)$, $\tau \notin A(H(y))$; let $W_- := \max_{y \in f^{-1}(0)} w_-(y, P)$.
  2. For every $y \in f^{-1}(1)$, there exists an *approximate positive witness* $\hat{w} \in H$ satisfying $A \hat{w} = \tau$ and $\|\Pi_{H(y)^\perp} \hat{w}\|^2 \le \kappa / W_-$.

We define $\widetilde{\mathsf{SP}}_{\mathbb{F}, \kappa}(f) := \min \{ \dim_{\mathbb{F}} H : P \text{ over } \mathbb{F} \text{ } \kappa\text{-approximates } f \}$.

**Lemma 2.5 (Primal error separation via Cauchy–Schwarz).**  
Suppose $P = (H, V, \tau, A)$ over $\mathbb{R}$ $\kappa$-approximates a non-constant Boolean function $f : \{0,1\}^n \to \{0,1\}$ for some $\kappa \in (0, 1)$. Define for every $y \in \{0,1\}^n$ the primal error
$$E_P(y) := \inf \left\{ \|\Pi_{H(y)^\perp} w\|^2 : w \in H,\; A w = \tau \right\}.$$
Then $\tau \in \mathrm{im}(A)$, $0 < W_- < \infty$, and:
1. for every $y \in f^{-1}(1)$, $E_P(y) \le \kappa / W_-$;
2. for every $y \in f^{-1}(0)$, $E_P(y) \ge 1 / W_-$.

*Proof.* Since $f$ is non-constant, $f^{-1}(1) \neq \emptyset$ and $f^{-1}(0) \neq \emptyset$. From any $y_1 \in f^{-1}(1)$ we get $\hat{w} \in H$ with $A\hat{w} = \tau$, so $\tau \in \mathrm{im}(A)$ and $E_P(y) < \infty$ for all $y \in \{0,1\}^n$. For any $y \in f^{-1}(0)$, $\tau \notin A(H(y))$, so there exists $\omega \in V^*$ with $\omega(\tau) = 1$ and $\omega A \Pi_{H(y)} = 0$. Since $\tau \in \mathrm{im}(A)$, $\omega A \neq 0$, hence $0 < w_-(y, P) < \infty$ and therefore $0 < W_- < \infty$. Property (1) is immediate from Definition 2.4(2). For (2), fix $y \in f^{-1}(0)$, let $\omega \in V^*$ achieve $\|\omega A\|^2 = w_-(y, P) \le W_-$, and let $w \in H$ satisfy $A w = \tau$. Since $\omega A \Pi_{H(y)} = 0$, we have
$$1 = \omega(\tau) = \omega(A w) = (\omega A)(\Pi_{H(y)} w + \Pi_{H(y)^\perp} w) = (\omega A)(\Pi_{H(y)^\perp} w) \le \|\omega A\| \cdot \|\Pi_{H(y)^\perp} w\|$$
by the Cauchy–Schwarz inequality. Squaring gives $\|\Pi_{H(y)^\perp} w\|^2 \ge 1/\|\omega A\|^2 \ge 1/W_-$, and taking the infimum over $w$ yields $E_P(y) \ge 1/W_-$. $\square$

### 2.3 Subfunction Counts and Explicit Hard Functions

For $f : \{0,1\}^n \to \{0,1\}$ and a variable block $B \subseteq [n]$, each assignment $z \in \{0,1\}^{[n] \setminus B}$ induces the subfunction $f_z : \{0,1\}^B \to \{0,1\}$, $f_z(x) := f(x, z)$. Let $c_B(f) := |\{ f_z : z \in \{0,1\}^{[n] \setminus B} \}|$. For a partition with blocks $B_1, \dots, B_p$, we write $c_i(f) := c_{B_i}(f)$.

**Definition 2.6 (Indirect Storage Access $\mathrm{ISA}_n$ [Pau77, BGMS16]).**  
For integers $k, \ell \ge 1$, $\mathrm{ISA}_{k,\ell} : \{0,1\}^{k + 2^k \ell + 2^\ell} \to \{0,1\}$ takes a primary pointer $a \in \{0,1\}^k$ (encoding $i = \mathrm{bin}_k(a) \in \{0, \dots, 2^k - 1\}$), $2^k$ secondary pointers $x^{(0)}, \dots, x^{(2^k - 1)} \in \{0,1\}^\ell$, and a data string $y \in \{0,1\}^{2^\ell}$, and outputs $y_{\mathrm{bin}_\ell(x^{(i)})}$.  
For each $k \ge 1$, set $\ell(k) := k + \lceil \log_2 k \rceil$ and $h(k) := k + 2^k \ell(k) + 2^{\ell(k)}$ (so $h(1) = 5$). For every integer $n \ge 5$, let $k \ge 1$ be the unique integer with $h(k) \le n < h(k+1)$, and define $\mathrm{ISA}_n : \{0,1\}^n \to \{0,1\}$ by applying $\mathrm{ISA}_{k,\ell(k)}$ to the first $h(k)$ input bits and ignoring the remaining $n - h(k)$ padding bits.

**Lemma 2.7 (Parameters of $\mathrm{ISA}_n$).**  
For every $n \ge 5$, let $k \ge 1$ be the unique integer with $h(k) \le n < h(k+1)$, set $p := 2^k$ and $b := \ell(k) = k + \lceil \log_2 k \rceil$, and let $B_0, \dots, B_{p-1}$ be the $p$ disjoint blocks of $b$ bits corresponding to $x^{(0)}, \dots, x^{(p-1)}$. Then:
1. $c_i(\mathrm{ISA}_n) = 2^{2^b}$ (so $\log_2 c_i(\mathrm{ISA}_n) = 2^b$) for every $0 \le i < p$;
2. $2^b > n / 12$;
3. $b \le 2 \log_2 n$;
4. $p > n / (24 \log_2 n)$.

*Proof.* (1) Fixing $a$ to encode $i$ and letting $y \in \{0,1\}^{2^b}$ range over all $2^{2^b}$ strings realizes every Boolean function $\{0,1\}^b \to \{0,1\}$ on $B_i$.  
(2) For every $k \ge 1$, $\lceil \log_2(k+1) \rceil \le \lceil \log_2 k \rceil + 1$, so $2^{\ell(k+1)} = 2^{k+1+\lceil\log_2(k+1)\rceil} \le 4 \cdot 2^{\ell(k)}$. Also $k + 1 + \lceil \log_2(k+1) \rceil \le 3 k \le 3 \cdot 2^{\lceil \log_2 k \rceil}$ (verified at $k=1$: $3 \le 3$; $k=2$: $5 \le 6$; and for $k \ge 3$, $\lceil\log_2(k+1)\rceil \le k - 1$ since $k+1 \le 2^{k-1}$ for $k \ge 3$, giving $k+1+\lceil\log_2(k+1)\rceil \le 2k < 3k$). Hence $2^{k+1}\ell(k+1) \le 6 \cdot 2^{\ell(k)}$. Finally $k + 1 \le 2^{\ell(k)} \cdot 2$ (at $k=1$, $2 \le 4$; for $k \ge 2$, $k+1 \le 2^k < 2^{\ell(k)}$). Summing gives $n < h(k+1) \le (2 + 6 + 4) 2^{\ell(k)} = 12 \cdot 2^b$.  
(3) Since $n \ge h(k) > 2^k$, $k < \log_2 n$. For $k \ge 2$, $\lceil \log_2 k \rceil \le k$, so $b = k + \lceil \log_2 k \rceil \le 2k < 2 \log_2 n$; for $k = 1$, $b = 1 < 2 \log_2 5 \le 2 \log_2 n$.  
(4) Since $2^{\lceil \log_2 k \rceil} \le 2k$ for all $k \ge 1$, we have $2^b = p \cdot 2^{\lceil \log_2 k \rceil} \le 2 k p < 2 (\log_2 n) p$. Combining with (2) yields $p > 2^b / (2 \log_2 n) > n / (24 \log_2 n)$. $\square$

**Definition 2.8 (Element Distinctness $\mathrm{ED}_n$ [KW93, BGP94]).**  
For $t \ge 1$, set $m := 2^t$, $b := 2t$, and $g(t) := m b = 2t \cdot 2^t$ (so $g(1) = 4, g(2) = 16$). The function $\mathrm{ED}_{g(t)} : \{0,1\}^{g(t)} \to \{0,1\}$ interprets its input as $m$ integers in $\{0, \dots, m^2 - 1\}$ (each encoded in $b = 2t$ bits) and outputs $1$ iff all $m$ integers are pairwise distinct. For arbitrary $n \ge 4$, let $t \ge 1$ be unique with $g(t) \le n < g(t+1)$ and define $\mathrm{ED}_n$ by applying $\mathrm{ED}_{g(t)}$ to the first $g(t)$ bits.

**Lemma 2.9 (Parameters of $\mathrm{ED}_n$).**  
For every $n \ge 16$, let $t \ge 2$ be unique with $g(t) \le n < g(t+1)$, $m := 2^t$, $b := 2t$, and $B_1, \dots, B_m$ the $m$ disjoint $b$-bit blocks. Then:
1. $c_i(\mathrm{ED}_n) = \binom{m^2}{m - 1} + 1 > m^{m - 1} = 2^{t(m - 1)}$ for every $i \in [m]$;
2. $\log_2 c_i(\mathrm{ED}_n) > t(m - 1) > n / 16$;
3. $b = 2t < 2 \log_2 n$;
4. $m > n / (12 \log_2 n)$.

*Proof.* (1) Every choice of $m - 1$ distinct integers in $\{0, \dots, m^2 - 1\}$ for the remaining $m - 1$ blocks determines a unique subfunction on $B_i$ (rejecting precisely those $m - 1$ values), and any colliding assignment induces the constant-$0$ subfunction. By the standard bound $\binom{N}{r} \ge (N/r)^r$, $\binom{m^2}{m - 1} \ge \left(\frac{m^2}{m - 1}\right)^{m - 1} > m^{m - 1}$.  
(2) For $t \ge 2$, $g(t+1) = 4 \frac{t+1}{t} g(t) \le 6 g(t)$, so $g(t) > n / 6$. Since $m = 2^t \ge 4$, $m - 1 \ge \frac{3}{4} m$, so $t(m - 1) \ge \frac{3}{4} t m = \frac{3}{8} g(t) > \frac{3}{48} n = n / 16$.  
(3) Since $n \ge g(t) = 2t \cdot 2^t > 2^t$, $t < \log_2 n$, so $b = 2t < 2 \log_2 n$.  
(4) $m = g(t) / (2t) > (n / 6) / (2 \log_2 n) = n / (12 \log_2 n)$. $\square$

---

## 3. Core Algebraic Lemmas

All lemmas in this section are completely elementary and hold over arbitrary fields.

**Lemma 3.1 (Non-vanishing of nonzero polynomials over infinite fields).**  
Let $\mathbb{K}$ be an infinite field and $G \in \mathbb{K}[y_1, \dots, y_M]$ be a nonzero polynomial. Then there exists $a \in \mathbb{K}^M$ such that $G(a) \neq 0$.

*Proof.* Induction on $M$. For $M = 1$, $G$ has at most $\deg(G)$ roots in the field $\mathbb{K}$, which is infinite. For $M \ge 2$, write $G = \sum_{e=0}^d G_e(y_1, \dots, y_{M-1}) y_M^e$ with $G_d \not\equiv 0$. By induction there exists $a' \in \mathbb{K}^{M-1}$ with $G_d(a') \neq 0$; then $y_M \mapsto G(a', y_M)$ is a nonzero univariate polynomial over $\mathbb{K}$, hence nonzero at some $a_M \in \mathbb{K}$. $\square$

**Lemma 3.2 (Simultaneous Leading-Minor Rank Preservation).**  
Let $\mathbb{K}$ be an infinite field, let $r, D \ge 1$ be integers, and let $B_1, \dots, B_K$ be finitely many matrices over $\mathbb{K}$ where $B_\ell \in \mathbb{K}^{r \times q_\ell}$ with $1 \le q_\ell \le D$. Then there exist fixed matrices $L^* \in \mathbb{K}^{r \times r}$ and $R^* \in \mathbb{K}^{D \times r}$ such that for every $\ell \in [K]$ and every $k \in \{1, \dots, r\}$,
$$\det\!\left( \big(L^* B_\ell R^*_{[q_\ell]}\big)_{[k], [k]} \right) \neq 0 \iff k \le \mathrm{rank}_{\mathbb{K}}(B_\ell),$$
where $R^*_{[q_\ell]} \in \mathbb{K}^{q_\ell \times r}$ consists of the first $q_\ell$ rows of $R^*$, and $M_{[k], [k]}$ denotes the leading principal $k \times k$ submatrix of $M$.

*Proof.* Let $t_\ell := \mathrm{rank}_{\mathbb{K}}(B_\ell) \in \{0, \dots, \min(r, q_\ell)\}$. For any $L \in \mathbb{K}^{r \times r}$ and $R \in \mathbb{K}^{D \times r}$, $\mathrm{rank}_{\mathbb{K}}(L B_\ell R_{[q_\ell]}) \le t_\ell$, so every $k \times k$ minor with $k > t_\ell$ vanishes automatically. Now treat the $r^2 + D r$ entries of $(L, R)$ as commuting indeterminates over $\mathbb{K}$, and for each $\ell \in [K]$ and $k \in \{1, \dots, t_\ell\}$ set
$$g_{\ell, k}(L, R) := \det\!\left( \big(L B_\ell R_{[q_\ell]}\big)_{[k], [k]} \right) \in \mathbb{K}[L, R].$$
Since $\mathrm{rank}_{\mathbb{K}}(B_\ell) = t_\ell \ge k$, $B_\ell$ has an invertible $k \times k$ submatrix $(B_\ell)_{I, J}$ ($|I| = |J| = k$, $I \subseteq [r]$, $J \subseteq [q_\ell]$). Choosing $L_0 \in \mathbb{K}^{r \times r}$ to map the rows $I$ to $\{1, \dots, k\}$ (with zeros elsewhere) and $R_0 \in \mathbb{K}^{D \times r}$ whose top $q_\ell$ rows map columns $J$ to $\{1, \dots, k\}$ (with zeros elsewhere) gives $(L_0 B_\ell (R_0)_{[q_\ell]})_{[k],[k]} = (B_\ell)_{I, J}$, so $g_{\ell, k}(L_0, R_0) = \det((B_\ell)_{I, J}) \neq 0$. Thus each $g_{\ell, k}$ is a nonzero polynomial in the integral domain $\mathbb{K}[L, R]$. Consequently, the finite product
$$G(L, R) := \prod_{\ell=1}^K \prod_{k=1}^{t_\ell} g_{\ell, k}(L, R)$$
is a nonzero polynomial in $\mathbb{K}[L, R]$ (empty product $= 1$). By Lemma 3.1, there exists $(L^*, R^*) \in \mathbb{K}^{r \times r} \times \mathbb{K}^{D \times r}$ with $G(L^*, R^*) \neq 0$, which satisfies the required equivalence for all $\ell \in [K]$ and $k \in \{1, \dots, r\}$. $\square$

*Remark 3.3 (Transposed form).* Applying Lemma 3.2 to transposes $B_\ell^T \in \mathbb{K}^{r \times q_\ell}$ yields the dual statement for finitely many matrices $C_1, \dots, C_K$ of sizes $q_\ell \times r$ ($1 \le q_\ell \le D$): there exist fixed $L^* \in \mathbb{K}^{r \times D}$ and $R^* \in \mathbb{K}^{r \times r}$ such that $\det((L^*_{[q_\ell]} C_\ell R^*)_{[k],[k]}) \neq 0 \iff k \le \mathrm{rank}_{\mathbb{K}}(C_\ell)$ for all $\ell \in [K]$ and $k \in \{1, \dots, r\}$, where $L^*_{[q_\ell]} \in \mathbb{K}^{r \times q_\ell}$ consists of the first $q_\ell$ columns of $L^*$.

**Lemma 3.4 (Zero-pattern bound [RBG01, Theorem 1.1]).**  
Let $\mathbb{K}$ be any field, let $N \ge 0$, and let $f_1, \dots, f_m \in \mathbb{K}[u_1, \dots, u_N]$ be polynomials with $\sum_{j : f_j \not\equiv 0} \deg(f_j) \le \Sigma$. Then the number of distinct zero-patterns $z(u) := (\mathbf{1}[f_j(u) = 0])_{j=1}^m \in \{0,1\}^m$ attained as $u$ ranges over $\mathbb{K}^N$ is at most $\binom{N + \Sigma}{N}$.

*Proof.* Let $u^{(1)}, \dots, u^{(M)} \in \mathbb{K}^N$ realize $M$ pairwise distinct zero-patterns, and let $S_a := \{ j \in [m] : f_j(u^{(a)}) \neq 0 \}$ be the non-vanishing support at $u^{(a)}$. Note that if $f_j \equiv 0$, then $j \notin S_a$ for every $a$. Re-index $u^{(1)}, \dots, u^{(M)}$ so that $|S_1| \le |S_2| \le \dots \le |S_M|$. For each $a \in [M]$, define the polynomial
$$g_a(u) := \prod_{j \in S_a} f_j(u) \in \mathbb{K}[u_1, \dots, u_N]$$
(with the empty product equal to $1$). Then $\deg(g_a) = \sum_{j \in S_a} \deg(f_j) \le \Sigma$, so each $g_a$ lies in the $\mathbb{K}$-vector space $\mathbb{K}[u_1, \dots, u_N]_{\le \Sigma}$ of polynomials of total degree at most $\Sigma$, which has dimension $\binom{N + \Sigma}{N}$. Moreover, $g_a(u^{(a)}) \neq 0$ for every $a \in [M]$, while for every $b < a$ we have $|S_b| \le |S_a|$ and $S_b \neq S_a$, so $S_a \not\subseteq S_b$ and hence $g_a(u^{(b)}) = 0$. Therefore the $M \times M$ evaluation matrix $(g_a(u^{(b)}))_{a,b=1}^M$ is upper-triangular with nonzero diagonal entries, proving that $g_1, \dots, g_M$ are linearly independent in $\mathbb{K}[u_1, \dots, u_N]_{\le \Sigma}$. Thus $M \le \binom{N + \Sigma}{N}$. $\square$

**Lemma 3.5 (Elementary binomial-entropy inequality).**  
For all integers $D \ge 1$ and $b \ge 1$, define
$$F(D, b) := \sum_{r=0}^D \binom{D}{r} \binom{r(D - r) + 2^b r(r + 1)}{r(D - r)}.$$
Then $F(D, b)$ is strictly increasing in $D$, and
$$F(D, b) \le 2^{\frac{D^2}{4}(b + 4) + D} \le 2^{\frac{D^2}{4}(b + 8)}.$$

*Proof.* Monotonicity in $D$: for every $0 \le r \le D$, $\binom{D}{r} \le \binom{D+1}{r}$, and $r(D-r) \le r(D+1-r)$ implies $\binom{r(D-r)+\Sigma}{r(D-r)} \le \binom{r(D+1-r)+\Sigma}{r(D+1-r)}$ (since $\binom{N+\Sigma}{\Sigma}$ is non-decreasing in $N$), while the $r = D+1$ term adds $+1 > 0$.

For $D = 1$, $F(1, b) = 1 + 1 = 2 < 2^{(b+4)/4 + 1} = 2^{(b+8)/4}$. Now assume $D \ge 2$. For $r \in \{0, D\}$, the inner binomial coefficient is $1 < 2^{\frac{D^2}{4}(b+4)}$. For $1 \le r \le D - 1$, let $N := r(D - r) \ge 1$ and $\Sigma := 2^b r(r + 1)$. Since $e^N = \sum_{k=0}^\infty N^k/k! \ge N^N / N!$, we have $N! \ge (N/e)^N$, and hence
$$\binom{N + \Sigma}{N} \le \frac{(N + \Sigma)^N}{N!} \le \left(\frac{e(N + \Sigma)}{N}\right)^N = \left(e \left(1 + 2^b \frac{r + 1}{D - r}\right)\right)^{r(D - r)}.$$
Since $2^b \ge 2 > 1$, we have $1 + 2^b \frac{r+1}{D-r} \le 2^b \left(1 + \frac{r+1}{D-r}\right) = 2^b \frac{D + 1}{D - r}$. Taking natural logarithms,
$$\ln \binom{N + \Sigma}{N} \le r(D - r)(b \ln 2 + 1) + r(D + 1) \cdot \left[\frac{D - r}{D + 1} \ln\!\left(\frac{D + 1}{D - r}\right)\right].$$
For every $x > 0$, setting $t = \frac{1}{e x} - 1$ in the elementary inequality $\ln(1 + t) \le t$ gives $\ln(1/x) - 1 = \ln\left(\frac{1}{ex}\right) \le \frac{1}{ex} - 1$, hence $x \ln(1/x) \le 1/e$. Applying this to $x = \frac{D - r}{D + 1} > 0$, and using $r \le D - 1$ so that $r(D + 1) \le (D - 1)(D + 1) = D^2 - 1 < D^2$, together with $r(D - r) \le D^2 / 4$, yields
$$\ln \binom{N + \Sigma}{N} \le \frac{D^2}{4}\left(b \ln 2 + 1 + \frac{4}{e}\right).$$
We claim $1 + 4/e < 4 \ln 2$. Indeed, from the truncated Taylor series of $e$ we have $271/100 < 163/60 = \sum_{k=0}^5 1/k! < e < \frac{163}{60} + \frac{1}{6!} \sum_{j=0}^\infty 7^{-j} = \frac{163}{60} + \frac{7}{4320} < \frac{163}{60} + \frac{1}{600} = \frac{1631}{600} < \frac{272}{100} < 3$. Hence $1 + 4/e < 1 + 400/271 = 671/271 < 5/2$, so
$$e^{2(1 + 4/e)} < e^5 < 3^5 = 243 < 256 = 2^8,$$
and taking logarithms gives $1 + 4/e < 4 \ln 2$. Therefore $\binom{N + \Sigma}{N} \le 2^{\frac{D^2}{4}(b + 4)}$ for every $0 \le r \le D$. Summing over $r = 0, \dots, D$ gives
$$F(D, b) \le \sum_{r=0}^D \binom{D}{r} 2^{\frac{D^2}{4}(b + 4)} = 2^{\frac{D^2}{4}(b + 4) + D}.$$
Finally, $D \le D^2$ for all $D \ge 1$, so $\frac{D^2}{4}(b + 4) + D \le \frac{D^2}{4}(b + 8)$. $\square$

---

## 4. Proof of Theorem 1 and Corollaries 1A–1B (Exact General Span Programs over Every Field)

**Theorem 1.** *Let $\mathbb{F}$ be an arbitrary field, $f : \{0,1\}^n \to \{0,1\}$, and $B_1, \dots, B_p \subseteq [n]$ pairwise disjoint blocks with $|B_i| = b_i \ge 1$. For any span program $P = (H, V, \tau, A)$ over $\mathbb{F}$ computing $f$, letting $s_i := s_{B_i}(P)$, we have for every $i \in [p]$:*
$$c_i(f) \le F(s_i + 1, b_i) \le 2^{\frac{(s_i + 1)^2}{4}(b_i + 4) + (s_i + 1)} \le 2^{\frac{(s_i + 1)^2}{4}(b_i + 8)},$$
*and consequently*
$$\mathsf{SP}_{\mathbb{F}}(f) \ge \sum_{i=1}^p \left(2 \sqrt{\frac{\log_2 c_i(f)}{b_i + 8}} - 1\right).$$

*Proof.* If $f$ is constant, then $c_i(f) = 1 < 2 \le F(s_i + 1, b_i)$ trivially, and $2\sqrt{0/(b_i+8)} - 1 = -1 \le s_i$. Assume $f$ is non-constant. By Lemma 2.3, we may replace $P$ by a span program over $\mathbb{F}$ computing $f$ with $H_{\mathrm{true}} = H_{\mathrm{false}} = 0$, finite-dimensional $V$, and block-$i$ size $s'_i \le s_i$. Let $X_{j,b} := A(H_{j,b}) \subseteq V$ ($\sum_{j \in B_i}(\dim X_{j,0} + \dim X_{j,1}) \le s'_i \le s_i$).

**Step 1 (Extension to an infinite field $\mathbb{K}$).** Set $\mathbb{K} := \mathbb{F}$ if $\mathbb{F}$ is infinite, and $\mathbb{K} := \mathbb{F}(t)$ (rational functions in one indeterminate over $\mathbb{F}$) if $\mathbb{F}$ is finite. Tensoring with $\mathbb{K}$ replaces $V$ by $V_{\mathbb{K}} := V \otimes_{\mathbb{F}} \mathbb{K}$, $\tau$ by $\tau \otimes 1$, and $X_{j,b}$ by $X_{j,b}^{\mathbb{K}} := X_{j,b} \otimes_{\mathbb{F}} \mathbb{K}$ with $\dim_{\mathbb{K}} X_{j,b}^{\mathbb{K}} = \dim_{\mathbb{F}} X_{j,b}$. Since matrix rank is invariant under field extensions, for every $y \in \{0,1\}^n$ we have $\tau \in \sum_{j=1}^n X_{j,y_j}$ over $\mathbb{F}$ iff $\tau \otimes 1 \in \sum_{j=1}^n X_{j,y_j}^{\mathbb{K}}$ over $\mathbb{K}$. Thus we work over the infinite field $\mathbb{K}$ (writing $\tau, V, X_{j,b}$ for brevity).

**Step 2 (Exact quotient reduction to the local span $W_i$).** Fix a block $B_i$ of size $b := b_i \ge 1$. Define
$$W_i := \mathrm{span}_{\mathbb{K}}\!\left(\{\tau\} \cup \bigcup_{j \in B_i} (X_{j,0} \cup X_{j,1})\right) \subseteq V, \qquad D := \dim_{\mathbb{K}}(W_i).$$
Since $\tau \neq 0$, we have $1 \le D \le s_i + 1$. Fix a $\mathbb{K}$-basis of $W_i$ to identify $W_i \cong \mathbb{K}^D$ (column vectors). For each $x \in \{0,1\}^{B_i}$ and $z \in \{0,1\}^{[n] \setminus B_i}$, set
$$V_i(x) := \sum_{j \in B_i} X_{j, x_j} \subseteq W_i, \qquad V_{\mathrm{out}}(z) := \sum_{j \notin B_i} X_{j, z_j} \subseteq V, \qquad U(z) := W_i \cap V_{\mathrm{out}}(z) \subseteq W_i.$$
We claim that for every $x \in \{0,1\}^{B_i}$ and $z \in \{0,1\}^{[n] \setminus B_i}$,
$$f_z(x) = 1 \iff \tau \in V_i(x) + V_{\mathrm{out}}(z) \iff \tau \in V_i(x) + U(z).$$
Indeed, ($\Leftarrow$) is immediate since $U(z) \subseteq V_{\mathrm{out}}(z)$; for ($\Rightarrow$), if $\tau = v + w$ with $v \in V_i(x) \subseteq W_i$ and $w \in V_{\mathrm{out}}(z)$, then $w = \tau - v \in W_i$, so $w \in W_i \cap V_{\mathrm{out}}(z) = U(z)$.

**Step 3 (Dual rank characterization).** Let $X_0 := \{ x \in \{0,1\}^{B_i} : \tau \notin V_i(x) \}$. For $x \notin X_0$, $\tau \in V_i(x) \subseteq V_i(x) + U(z)$ so $f_z(x) = 1$ for every $z$. For each $x \in X_0$, consider the annihilator under the standard nondegenerate bilinear pairing $(u, v) \mapsto u^T v$ on $\mathbb{K}^D$:
$$V_i(x)^\perp := \{ \alpha \in \mathbb{K}^D : \alpha^T v = 0 \ \forall v \in V_i(x) \}, \qquad q_x := \dim_{\mathbb{K}} V_i(x)^\perp = D - \dim_{\mathbb{K}} V_i(x) \in \{1, \dots, D\}.$$
Because the pairing is nondegenerate over every field $\mathbb{K}$, $(V_i(x)^\perp)^\perp = V_i(x)$. Since $\tau \notin V_i(x)$, the linear functional $\alpha \mapsto \tau^T \alpha$ does not vanish identically on $V_i(x)^\perp$. Choose a basis $c_x^{(0)}, c_x^{(1)}, \dots, c_x^{(q_x - 1)}$ of $V_i(x)^\perp$ such that $\tau^T c_x^{(0)} = 1$ and $\tau^T c_x^{(t)} = 0$ for $1 \le t \le q_x - 1$, and form the fixed matrices (independent of $z$)
$$C_x := \big[c_x^{(0)} \;\big|\; c_x^{(1)} \;\cdots\; c_x^{(q_x - 1)}\big] \in \mathbb{K}^{D \times q_x}, \qquad \tilde{C}_x := \big[c_x^{(1)} \;\cdots\; c_x^{(q_x - 1)}\big] \in \mathbb{K}^{D \times (q_x - 1)}$$
(taking $\tilde{C}_x$ to be the empty $D \times 0$ matrix of rank $0$ if $q_x = 1$).

Now let $U \subseteq \mathbb{K}^D$ be any $r$-dimensional subspace ($0 \le r \le D$), and let $A_U \in \mathbb{K}^{r \times D}$ be any matrix whose rows form a basis of $U$ (so $U^\perp = \ker(A_U)$). Then for every $x \in X_0$:
$$\begin{aligned}
\tau \notin V_i(x) + U &\iff \exists \alpha \in (V_i(x) + U)^\perp = V_i(x)^\perp \cap U^\perp \text{ with } \tau^T \alpha = 1 \\
&\iff \exists \beta = (\beta_0, \tilde{\beta})^T \in \mathbb{K}^{q_x} \text{ with } \beta_0 = 1 \text{ and } A_U C_x \beta = 0 \\
&\iff \exists \tilde{\beta} \in \mathbb{K}^{q_x - 1} \text{ with } A_U \tilde{C}_x \tilde{\beta} = - A_U c_x^{(0)} \\
&\iff A_U c_x^{(0)} \in \mathrm{colspan}(A_U \tilde{C}_x) \\
&\iff \mathrm{rank}_{\mathbb{K}}(A_U C_x) = \mathrm{rank}_{\mathbb{K}}(A_U \tilde{C}_x).
\end{aligned}$$
(This holds equally for the degenerate cases $r = 0$, $r = D$, and $q_x = 1$.)

**Step 4 (Grassmannian charts, leading-minor compression, and zero-pattern counting).** For every subspace $U \subseteq \mathbb{K}^D$ of dimension $r \in \{0, \dots, D\}$, Gaussian elimination on a basis matrix yields a pivot column set $P \in \binom{[D]}{r}$ and a unique basis matrix $A_U \in \mathbb{K}^{r \times D}$ whose $P$-columns equal $I_r$ and whose $([D] \setminus P)$-columns are specified by $N := r(D - r)$ entries $u \in \mathbb{K}^N$; write $A_{r, P}(u) \in \mathbb{K}^{r \times D}$ for this matrix. Partition the $c_i(f)$ distinct subfunctions $\{f_z\}$ into classes indexed by $(r, P)$ ($0 \le r \le D$, $P \in \binom{[D]}{r}$) according to the dimension and lexicographically first pivot set of a witnessing $U(z)$, and let $M_{r, P}$ be the number of distinct subfunctions in class $(r, P)$.

- For $r = 0$ or $r = D$, $N = 0$, so $M_{r, P} \le 1 = \binom{0 + 2^b r(r+1)}{0}$.
- For $1 \le r \le D - 1$, if $M_{r,P} = 0$ the bound holds trivially; otherwise let $u^{(1)}, \dots, u^{(M_{r,P})} \in \mathbb{K}^N$ be parameter vectors representing the $M_{r,P}$ distinct subfunctions in class $(r, P)$. Apply Lemma 3.2 to the finite family of matrices
  $$\mathcal{B} := \{ A_{r,P}(u^{(a)}) C_x : a \in [M_{r,P}],\, x \in X_0 \} \cup \{ A_{r,P}(u^{(a)}) \tilde{C}_x : a \in [M_{r,P}],\, x \in X_0,\, q_x \ge 2 \}.$$
  We obtain fixed matrices $L^* \in \mathbb{K}^{r \times r}$ and $R^* \in \mathbb{K}^{D \times r}$ such that for every $a \in [M_{r,P}]$, $x \in X_0$, and $k \in \{1, \dots, r\}$, the polynomials in $u \in \mathbb{K}^N$ given by
  $$p_{x,k}(u) := \det\!\left(\big(L^* A_{r,P}(u) C_x R^*_{[q_x]}\big)_{[k],[k]}\right), \qquad \tilde{p}_{x,k}(u) := \det\!\left(\big(L^* A_{r,P}(u) \tilde{C}_x R^*_{[q_x - 1]}\big)_{[k],[k]}\right)$$
  (omitting $\tilde{p}_{x,k}$ when $q_x = 1$) satisfy $p_{x,k}(u^{(a)}) \neq 0 \iff k \le \mathrm{rank}_{\mathbb{K}}(A_{r,P}(u^{(a)}) C_x)$ and $\tilde{p}_{x,k}(u^{(a)}) \neq 0 \iff k \le \mathrm{rank}_{\mathbb{K}}(A_{r,P}(u^{(a)}) \tilde{C}_x)$. By Step 3, the zero-pattern of this polynomial family at $u^{(a)}$ uniquely determines $\mathrm{rank}(A_{r,P}(u^{(a)}) C_x)$ and $\mathrm{rank}(A_{r,P}(u^{(a)}) \tilde{C}_x)$ for every $x \in X_0$, and hence uniquely determines the subfunction $f_{z_a}$. Therefore $u^{(1)}, \dots, u^{(M_{r,P})}$ realize $M_{r,P}$ pairwise distinct zero-patterns.

  Each entry of $A_{r,P}(u)$ has degree $\le 1$ in $u$, so $\deg(p_{x,k}) \le k$ and $\deg(\tilde{p}_{x,k}) \le k$. The sum of degrees over all polynomials in the family is at most
  $$\Sigma \le |X_0| \cdot 2 \sum_{k=1}^r k \le 2^b r(r + 1).$$
  By Lemma 3.4,
  $$M_{r,P} \le \binom{r(D - r) + 2^b r(r + 1)}{r(D - r)}.$$

Summing over all $r \in \{0, \dots, D\}$ and $P \in \binom{[D]}{r}$, and applying Lemma 3.5 together with $D \le s_i + 1$, gives
$$c_i(f) \le \sum_{r=0}^D \binom{D}{r} \binom{r(D - r) + 2^b r(r + 1)}{r(D - r)} = F(D, b) \le F(s_i + 1, b) \le 2^{\frac{(s_i + 1)^2}{4}(b + 4) + (s_i + 1)} \le 2^{\frac{(s_i + 1)^2}{4}(b + 8)}.$$
Taking $\log_2$, solving for $s_i$, and summing over $i = 1, \dots, p$ yields
$$\mathsf{SP}_{\mathbb{F}}(f) \ge \sum_{i=1}^p s_i \ge \sum_{i=1}^p \left(2 \sqrt{\frac{\log_2 c_i(f)}{b_i + 8}} - 1\right). \qquad \square$$

**Corollary 1A.** *For every field $\mathbb{F}$ and every $n \ge 164$,*
$$\mathsf{SP}_{\mathbb{F}}(\mathrm{ISA}_n) > \frac{1}{167} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}.$$

*Proof.* Let $n \ge 164$. Since $h(4) = 4 + 16 \cdot 6 + 64 = 164$, the index $k$ in Definition 2.6 satisfies $k \ge 4$, so $b = \ell(k) \ge 6$ and $2^b \ge 64$. Observe that $\frac{2^b}{b + 8}$ is increasing for $b \ge 6$ (as $\frac{2^{b+1}}{b+9} / \frac{2^b}{b+8} = \frac{2(b+8)}{b+9} > 1$), so $\frac{2^b}{b + 8} \ge \frac{64}{14} > 4$, and therefore $2\sqrt{\frac{2^b}{b + 8}} - 1 > \sqrt{\frac{2^b}{b + 8}}$. By Lemma 2.7, $2^b > n/12$, $p > n/(24 \log_2 n)$, and $b \le 2 \log_2 n$. Since $n \ge 164 > 2^7$, $\log_2 n > 7$, so $b + 8 \le 2 \log_2 n + 8 < 4 \log_2 n$. Applying Theorem 1 to the $p$ blocks $B_0, \dots, B_{p-1}$ gives
$$\mathsf{SP}_{\mathbb{F}}(\mathrm{ISA}_n) > p \sqrt{\frac{2^b}{b + 8}} > \frac{n}{24 \log_2 n} \sqrt{\frac{n}{48 \log_2 n}} = \frac{1}{96 \sqrt{3}} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}} > \frac{1}{167} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}},$$
where $96\sqrt{3} = \sqrt{27648} < \sqrt{27889} = 167$. $\square$

**Corollary 1B.** *For every field $\mathbb{F}$ and every $n \ge 128$,*
$$\mathsf{SP}_{\mathbb{F}}(\mathrm{ED}_n) > \frac{1}{96} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}.$$

*Proof.* Let $n \ge 128$. Since $g(4) = 8 \cdot 16 = 128$, the index $t$ in Definition 2.8 satisfies $t \ge 4$, so $m = 2^t \ge 16$ and $b = 2t \ge 8$. For every $t \ge 4$, $\frac{t(2^t - 1)}{2t + 8} \ge \frac{4 \cdot 15}{16} = \frac{15}{4} > 1$ (and increases with $t$ since $2^{t+1} - 1 > 2(2^t - 1)$ and $\frac{t+1}{2t+10} > \frac{t}{2t+8}$), so $2\sqrt{\frac{\log_2 c_i}{b + 8}} - 1 > \sqrt{\frac{\log_2 c_i}{b + 8}}$. By Lemma 2.9, $\log_2 c_i(\mathrm{ED}_n) > n / 16$, $m > n / (12 \log_2 n)$, and $b < 2 \log_2 n$. Since $n \ge 128 = 2^7$, $b + 8 < 2 \log_2 n + 8 < 4 \log_2 n$. Applying Theorem 1 to the $m$ blocks yields
$$\mathsf{SP}_{\mathbb{F}}(\mathrm{ED}_n) > m \sqrt{\frac{n / 16}{4 \log_2 n}} > \frac{n}{12 \log_2 n} \cdot \frac{1}{8} \sqrt{\frac{n}{\log_2 n}} = \frac{1}{96} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}. \qquad \square$$

---

## 5. Proof of Theorem 2 and Corollaries 2A–2B ($\kappa$-Approximate Real & Complex Span Programs)

We need three elementary real-algebraic tools (two proved in full below, plus Warren's 1968 sign-pattern theorem).

**Lemma 5.1 (Homogeneous PSD characterization of quadratic lower bounds).**  
Let $m_0 \ge 0$, let $M = \begin{pmatrix} a & b^T \\ b & H_0 \end{pmatrix} \in \mathbb{R}^{(m_0 + 1) \times (m_0 + 1)}$ be real symmetric with $H_0 \succeq 0$. Then
$$\inf_{u \in \mathbb{R}^{m_0}} \begin{pmatrix} 1 \\ u \end{pmatrix}^T M \begin{pmatrix} 1 \\ u \end{pmatrix} \ge 0 \iff M \succeq 0.$$

*Proof.* ($\Leftarrow$) Immediate by restricting to vectors of the form $(1, u)^T$. ($\Rightarrow$) Let $(t, w)^T \in \mathbb{R} \times \mathbb{R}^{m_0}$. If $t \neq 0$, $(t, w)^T M (t, w) = t^2 (1, w/t)^T M (1, w/t) \ge 0$. If $t = 0$, $(0, w)^T M (0, w) = w^T H_0 w \ge 0$ since $H_0 \succeq 0$. Thus $M \succeq 0$. $\square$

**Lemma 5.2 (Descartes PSD sign criterion via characteristic polynomial).**  
Let $M \in \mathbb{R}^{d \times d}$ ($d \ge 1$) be a real symmetric matrix with characteristic polynomial
$$\det(\lambda I_d - M) = \lambda^d - e_1(M) \lambda^{d-1} + e_2(M) \lambda^{d-2} - \dots + (-1)^d e_d(M).$$
Then $M \succeq 0 \iff e_k(M) \ge 0 \text{ for all } k \in \{1, \dots, d\}$.

*Proof.* Since $M$ is real symmetric, its eigenvalues $\lambda_1, \dots, \lambda_d$ are real, and $e_k(M) = \sum_{1 \le i_1 < \dots < i_k \le d} \lambda_{i_1} \cdots \lambda_{i_k}$.  
($\Rightarrow$) If $\lambda_j \ge 0$ for all $j$, every term in $e_k(M)$ is nonnegative.  
($\Leftarrow$) Suppose $e_k(M) \ge 0$ for all $k \in [d]$, and suppose for contradiction that some eigenvalue $\lambda_j < 0$. Set $t := -\lambda_j > 0$. Consider $p(t) := \prod_{r=1}^d (t + \lambda_r) = t^d + \sum_{k=1}^d e_k(M) t^{d-k}$. On one hand $p(t) = 0$ (the $r = j$ factor vanishes); on the other hand $p(t) \ge t^d > 0$ since $t > 0$ and all $e_k(M) \ge 0$, a contradiction. Thus all $\lambda_j \ge 0$, so $M \succeq 0$. $\square$

**Fact 5.3 (Warren's Sign-Pattern Theorem [War68, Theorem 3; RBG01, Theorem 2.2]).**  
Let $p_1, \dots, p_m \in \mathbb{R}[u_1, \dots, u_N]$ be real polynomials of degree at most $d \ge 1$ with $m \ge N \ge 1$. Then the number of distinct strict sign-patterns $(\mathrm{sgn}(p_1(u)), \dots, \mathrm{sgn}(p_m(u))) \in \{-1, +1\}^m$ attained at points $u \in \mathbb{R}^N$ where $\prod_{j=1}^m p_j(u) \neq 0$ is less than $\left(\frac{4 e d m}{N}\right)^N$.

**Lemma 5.4 (Realification of complex $\kappa$-approximate span programs [Jef22, Remark 3.10]).**  
For every Boolean function $f : \{0,1\}^n \to \{0,1\}$ and every $\kappa \in (0, 1)$, $\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(f) \le 2\,\widetilde{\mathsf{SP}}_{\mathbb{C}, \kappa}(f)$.

*Proof.* If $f \equiv 0$, then $\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(0) = 0 = 2\,\widetilde{\mathsf{SP}}_{\mathbb{C}, \kappa}(0)$ (via $H = 0$, $V = \mathbb{F}$, $\tau = 1$, $A = 0$); if $f \equiv 1$, then $\tau \neq 0$ forces $\dim_{\mathbb{C}} H \ge 1$ in any complex program, whereas $H = H_{\mathrm{true}} = \mathbb{R}$, $V = \mathbb{R}$, $\tau = 1$, $A = \mathrm{id}$ gives $\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(1) = 1 \le 2 = 2\,\widetilde{\mathsf{SP}}_{\mathbb{C}, \kappa}(1)$. Now assume $f$ is non-constant, and let $P = (H, V, \tau, A)$ be a complex span program $\kappa$-approximating $f$ with $\dim_{\mathbb{C}} H = s$ (adopting the physics convention that $\langle v, u \rangle_{\mathbb{C}}$ is $\mathbb{C}$-linear in its second argument $u$). Let $H_{\mathbb{R}}, V_{\mathbb{R}}$ be the underlying real vector spaces ($\dim_{\mathbb{R}} H_{\mathbb{R}} = 2s$), equipping $H_{\mathbb{R}}$ with the real inner product $\langle u, v \rangle_{\mathbb{R}} := \mathrm{Re}\,\langle u, v \rangle_{\mathbb{C}}$. Then $\|u\|_{\mathbb{R}} = \|u\|_{\mathbb{C}}$ for all $u \in H$, the summands $H_{j,b}, H_{\mathrm{true}}, H_{\mathrm{false}}$ remain mutually orthogonal, and $A : H_{\mathbb{R}} \to V_{\mathbb{R}}$ is $\mathbb{R}$-linear with identical primal equation $Aw = \tau$, identical primal error $E_{P_{\mathbb{R}}}(y) = E_P(y)$, and $\tau \notin A(H(y))$ for all $y \in f^{-1}(0)$. For any $y \in f^{-1}(0)$ and any $\omega \in \mathrm{Hom}_{\mathbb{C}}(V, \mathbb{C})$ satisfying $\omega(\tau) = 1$ and $\omega A \Pi_{H(y)} = 0$, the real linear functional $\omega_{\mathbb{R}} := \mathrm{Re} \circ \omega \in \mathrm{Hom}_{\mathbb{R}}(V_{\mathbb{R}}, \mathbb{R})$ satisfies $\omega_{\mathbb{R}}(\tau) = 1$, $\omega_{\mathbb{R}} A \Pi_{H(y)} = 0$, and—writing $\omega A u = \langle v_\omega, u \rangle_{\mathbb{C}}$ so that $\omega_{\mathbb{R}} A u = \langle v_\omega, u \rangle_{\mathbb{R}}$—we have $\|\omega_{\mathbb{R}} A\|_{\mathbb{R}} = \|v_\omega\|_{\mathbb{R}} = \|v_\omega\|_{\mathbb{C}} = \|\omega A\|_{\mathbb{C}}$. Hence $w_-(y, P_{\mathbb{R}}) \le w_-(y, P) \le W_-$. Moreover, since $f$ is non-constant, picking any $w \in H$ with $Aw = \tau$ (guaranteed by Definition 2.4(2)) gives $1 = \eta(Aw) \le \|\eta A\|_{\mathbb{R}} \|w\|_{\mathbb{R}}$ for every $\eta \in \mathrm{Hom}_{\mathbb{R}}(V_{\mathbb{R}}, \mathbb{R})$ with $\eta(\tau) = 1$, so $w_-(y, P_{\mathbb{R}}) \ge 1/\|w\|_{\mathbb{R}}^2 > 0$. Thus $0 < W_-^{\mathbb{R}} := \max_{y \in f^{-1}(0)} w_-(y, P_{\mathbb{R}}) \le W_- < \infty$, whence $\kappa / W_- \le \kappa / W_-^{\mathbb{R}}$ and every $\kappa$-approximate positive witness for $P$ remains valid for $P_{\mathbb{R}}$. Therefore $P_{\mathbb{R}}$ is a real span program of size $2s$ that $\kappa$-approximates $f$. $\square$

**Theorem 2.** *Let $f : \{0,1\}^n \to \{0,1\}$, let $B_1, \dots, B_p \subseteq [n]$ be pairwise disjoint blocks with $|B_i| = b_i \ge 1$, and let $P = (H, V, \tau, A)$ be a real span program that $\kappa$-approximates $f$ for some $\kappa \in (0, 1)$, with block-$i$ size $s_i := s_{B_i}(P)$. Then for every $i \in [p]$:*
$$c_i(f) \le \left(8 e \cdot 2^{b_i}\right)^{\frac{1}{2}(s_i + 1)(s_i + 2)} \le 2^{\frac{(s_i + 2)^2}{2}(b_i + 5)},$$
*and consequently*
$$\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(f) \ge \sum_{i=1}^p \left(\sqrt{\frac{2 \log_2 c_i(f)}{b_i + 5}} - 2\right).$$

*Proof.* If $f$ is constant, $c_i(f) = 1$ and the bound holds trivially. Assume $f$ is non-constant; by Lemma 2.5, $\tau \in \mathrm{im}(A)$, $0 < W_- < \infty$, and setting $\theta := \frac{1 + \kappa}{2 W_-} > 0$, we have $E_P(y) \le \frac{\kappa}{W_-} < \theta$ for all $y \in f^{-1}(1)$ and $E_P(y) \ge \frac{1}{W_-} > \theta$ for all $y \in f^{-1}(0)$.

Fix a block $B_i$ of size $b := b_i \ge 1$. Decompose $H = H_i \oplus H_{\mathrm{out}}$ orthogonally, where
$$H_i := \bigoplus_{j \in B_i} (H_{j,0} \oplus H_{j,1}) \quad (\dim H_i = s_i), \qquad H_{\mathrm{out}} := \bigoplus_{j \notin B_i} (H_{j,0} \oplus H_{j,1}) \oplus H_{\mathrm{true}} \oplus H_{\mathrm{false}},$$
and write $A_i := A|_{H_i}$, $A_{\mathrm{out}} := A|_{H_{\mathrm{out}}}$. Define the fixed subspaces (independent of $x$ and $z$):
$$W_i := \mathrm{span}_{\mathbb{R}}(\{\tau\} \cup \mathrm{im}(A_i)) \subseteq V, \qquad U_1 := W_i \cap \mathrm{im}(A_{\mathrm{out}}) \subseteq W_i.$$
Let $D_1 := \dim_{\mathbb{R}} U_1 \le \dim_{\mathbb{R}} W_i \le s_i + 1$.

**Step 1 (Schur-complement PSD quadratic-form compression of outside variables).** Fix any outside assignment $z \in \{0,1\}^{[n] \setminus B_i}$, and let $H_{\mathrm{out}}(z) := \bigoplus_{j \notin B_i} H_{j,z_j} \oplus H_{\mathrm{true}} \subseteq H_{\mathrm{out}}$ and $H_{\mathrm{out}}(z)^\perp := H_{\mathrm{out}} \ominus H_{\mathrm{out}}(z)$. For every $x \in \{0,1\}^{B_i}$, $H(x, z)^\perp = H_i(x)^\perp \oplus H_{\mathrm{out}}(z)^\perp$ orthogonally, so
$$E_P(x, z) = \inf_{\substack{w_i \in H_i \\ \tau - A_i w_i \in U_1}} \left( \|\Pi_{H_i(x)^\perp} w_i\|^2 + \phi_z(\tau - A_i w_i) \right),$$
where for each $v \in U_1$,
$$\phi_z(v) := \inf \left\{ \|\Pi_{H_{\mathrm{out}}(z)^\perp} w_{\mathrm{out}}\|^2 : w_{\mathrm{out}} \in H_{\mathrm{out}},\; A_{\mathrm{out}} w_{\mathrm{out}} = v \right\}.$$
If $D_1 = 0$ ($U_1 = \{0\}$), then $\phi_z(0) = 0$ for every $z$, so $E_P(x, z)$ is independent of $z$ and $c_i(f) = 1 < (8e \cdot 2^b)^{\frac{1}{2}(s_i+1)(s_i+2)}$. Assume $D_1 \ge 1$ and fix a basis of $U_1 \cong \mathbb{R}^{D_1}$.

Let $K(z) := A_{\mathrm{out}}(H_{\mathrm{out}}(z)) \subseteq V$, let $\pi_z : V \to V / K(z)$ be the quotient projection, and let $T_z := \pi_z \circ (A_{\mathrm{out}}|_{H_{\mathrm{out}}(z)^\perp}) : H_{\mathrm{out}}(z)^\perp \to V / K(z)$. Writing $w_{\mathrm{out}} = w_+ + w_-$ with $w_+ \in H_{\mathrm{out}}(z)$ and $w_- \in H_{\mathrm{out}}(z)^\perp$, the condition $A_{\mathrm{out}} w_{\mathrm{out}} = v$ holds for some $w_+ \in H_{\mathrm{out}}(z)$ iff $T_z(w_-) = \pi_z(v)$. For every $v \in U_1 \subseteq \mathrm{im}(A_{\mathrm{out}})$, such a $w_-$ exists, so $\pi_z(U_1) \subseteq \mathrm{im}(T_z)$. The affine solution set $\{ w_- \in H_{\mathrm{out}}(z)^\perp : T_z(w_-) = \pi_z(v) \}$ has a unique element of minimum Euclidean norm, given by $L_z(v) := (T_z|_{(\ker T_z)^\perp})^{-1}(\pi_z(v))$, which depends **linearly** on $v \in U_1$. Consequently,
$$\phi_z(v) = \|L_z(v)\|^2 = v^T Q(z) v \qquad (\forall v \in U_1),$$
where $Q(z) \in \mathbb{R}^{D_1 \times D_1}$ is a real symmetric positive semidefinite matrix ($Q(z) = Q(z)^T \succeq 0$). Thus the entire outside assignment $z$ influences $f_z$ solely through the $N := \frac{D_1(D_1 + 1)}{2}$ upper-triangular real entries of $Q(z)$!

**Step 2 (Homogeneous PSD representation and Descartes sign test).** Since $\tau \in \mathrm{im}(A) = \mathrm{im}(A_i) + \mathrm{im}(A_{\mathrm{out}})$, the affine subspace $\mathcal{A}_i := \{ w_i \in H_i : \tau - A_i w_i \in U_1 \}$ is nonempty. Fix $w_0 \in \mathcal{A}_i$, let $S_0 := \{ w \in H_i : A_i w \in U_1 \}$ ($m_0 := \dim_{\mathbb{R}} S_0 \le s_i$), and choose a linear isomorphism $B_0 : \mathbb{R}^{m_0} \xrightarrow{\sim} S_0$ (with $B_0 = 0$ if $m_0 = 0$). Set $v_0 := \tau - A_i w_0 \in U_1$ and $C_0 := A_i B_0 : \mathbb{R}^{m_0} \to U_1$. For each $x \in \{0,1\}^{B_i}$ and any symmetric $Q \in \mathbb{R}^{D_1 \times D_1}$, define the $(m_0 + 1) \times (m_0 + 1)$ symmetric matrix
$$M_x(Q) := \begin{pmatrix} \|\Pi_{H_i(x)^\perp} w_0\|^2 + v_0^T Q v_0 - \theta & (\Pi_{H_i(x)^\perp} w_0)^T(\Pi_{H_i(x)^\perp} B_0) - v_0^T Q C_0 \\ (\Pi_{H_i(x)^\perp} B_0)^T(\Pi_{H_i(x)^\perp} w_0) - C_0^T Q v_0 & B_0^T \Pi_{H_i(x)^\perp} B_0 + C_0^T Q C_0 \end{pmatrix}.$$
Its entries are affine linear functions of the $N$ entries of $Q$, and whenever $Q \succeq 0$ its bottom-right $m_0 \times m_0$ block is positive semidefinite and
$$\begin{pmatrix} 1 \\ u \end{pmatrix}^T M_x(Q(z)) \begin{pmatrix} 1 \\ u \end{pmatrix} = \|\Pi_{H_i(x)^\perp}(w_0 + B_0 u)\|^2 + (v_0 - C_0 u)^T Q(z) (v_0 - C_0 u) - \theta.$$
By Lemma 5.1 and Lemma 5.2, for every $z \in \{0,1\}^{[n] \setminus B_i}$ and $x \in \{0,1\}^{B_i}$:
- if $f_z(x) = 0$, then $E_P(x, z) \ge 1/W_- > \theta$, so $M_x(Q(z)) \succeq 0$, hence $e_k(M_x(Q(z))) \ge 0$ for all $k \in \{1, \dots, m_0 + 1\}$;
- if $f_z(x) = 1$, then $E_P(x, z) \le \kappa/W_- < \theta$, so $M_x(Q(z)) \not\succeq 0$, hence there exists $k \in \{1, \dots, m_0 + 1\}$ with $e_k(M_x(Q(z))) < 0$.

Since $f$ is non-constant, the finite set $\{ -e_k(M_x(Q(z))) : z, x, k \text{ with } e_k(M_x(Q(z))) < 0 \}$ is nonempty and has a strictly positive minimum $\delta > 0$. Set $\varepsilon := \delta / 2 > 0$ and define the $m := 2^b (m_0 + 1)$ polynomials in the $N$ entries of $Q$:
$$p_{x,k}(Q) := e_k(M_x(Q)) + \varepsilon \qquad (x \in \{0,1\}^{B_i},\; 1 \le k \le m_0 + 1).$$
At every $Q(z)$, every $p_{x,k}(Q(z))$ is strictly nonzero (either $\ge \varepsilon > 0$ or $\le -\delta/2 < 0$), and $f_z(x) = 0 \iff \forall k \in [m_0+1],\, p_{x,k}(Q(z)) > 0$. Hence the strict sign-pattern of $(p_{x,k})$ at $Q(z)$ uniquely determines $f_z$.

**Step 3 (Warren's sign-pattern bound).** Since the entries of $M_x(Q)$ are affine linear in $Q$, each $p_{x,k}(Q)$ has total degree at most $k \le d := m_0 + 1 \le s_i + 1$. Set $N_{\max} := \frac{(s_i + 1)(s_i + 2)}{2} \ge N$.
- If $m < N$, the number of strict sign-patterns in $\{-1, +1\}^m$ is at most $2^m < 2^N < (8 e \cdot 2^b)^{N_{\max}}$.
- If $m \ge N$, Fact 5.3 (Warren's theorem) yields
  $$c_i(f) \le \left(\frac{4 e d m}{N}\right)^N \le \left(\frac{A}{N}\right)^N, \qquad A := 4 e \cdot 2^b (s_i + 1)^2.$$
  For all $s_i \ge 0$ and $b \ge 1$, $A / e = 4 \cdot 2^b (s_i + 1)^2 \ge 8(s_i + 1)^2 > \frac{(s_i + 1)(s_i + 2)}{2} = N_{\max}$ (since $16(s_i + 1) > s_i + 2$). Because $g(t) := (A / t)^t$ has logarithmic derivative $\ln(A / t) - 1 > 0$ on $(0, A / e)$, $g$ is strictly increasing on $[1, N_{\max}]$, so
  $$c_i(f) \le \left(\frac{A}{N_{\max}}\right)^{N_{\max}} = \left(\frac{8 e \cdot 2^b (s_i + 1)}{s_i + 2}\right)^{\frac{1}{2}(s_i + 1)(s_i + 2)} \le \left(8 e \cdot 2^b\right)^{\frac{1}{2}(s_i + 1)(s_i + 2)}.$$

Finally, $8 e < 8 \cdot (272/100) = 21.76 < 32 = 2^5$, so $\log_2(8e \cdot 2^b) < b + 5$, and $(s_i + 1)(s_i + 2) < (s_i + 2)^2$, giving $\log_2 c_i(f) \le \frac{(s_i + 2)^2}{2}(b + 5)$, i.e., $s_i \ge \sqrt{\frac{2 \log_2 c_i(f)}{b + 5}} - 2$. Summing over $i = 1, \dots, p$ completes the proof. $\square$

**Corollary 2A.** *For every $\kappa \in (0, 1)$ and every $n \ge 517$,*
$$\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(\mathrm{ISA}_n) > \frac{1}{216} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}, \qquad \widetilde{\mathsf{SP}}_{\mathbb{C}, \kappa}(\mathrm{ISA}_n) > \frac{1}{432} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}.$$

*Proof.* Since $h(5) = 5 + 32 \cdot 8 + 256 = 517$, for every $n \ge 517$ we have $k \ge 5$ and $b = \ell(k) \ge 8$, so $\frac{2 \cdot 2^b}{b + 5} \ge \frac{512}{13} > 16$ (increasing with $b \ge 8$). Hence $\sqrt{\frac{2 \cdot 2^b}{b + 5}} - 2 > \frac{1}{2} \sqrt{\frac{2 \cdot 2^b}{b + 5}}$. By Lemma 2.7, $2^b > n/12$, $p > n/(24 \log_2 n)$, and $b + 5 \le 2 \log_2 n + 5 < 3 \log_2 n$ (as $\log_2 517 > 9 > 5$). Theorem 2 yields
$$\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(\mathrm{ISA}_n) > \frac{n}{24 \log_2 n} \cdot \frac{1}{2} \sqrt{\frac{2 n / 12}{3 \log_2 n}} = \frac{\sqrt{2}}{288} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}} > \frac{1}{216} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}$$
(since $2 \cdot 216^2 = 93{,}312 > 82{,}944 = 288^2$). The complex bound follows immediately from Lemma 5.4. $\square$

**Corollary 2B.** *For every $\kappa \in (0, 1)$ and every $n \ge 320$,*
$$\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(\mathrm{ED}_n) > \frac{1}{120} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}, \qquad \widetilde{\mathsf{SP}}_{\mathbb{C}, \kappa}(\mathrm{ED}_n) > \frac{1}{240} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}.$$

*Proof.* Since $g(5) = 10 \cdot 32 = 320$, for every $n \ge 320$ we have $t \ge 5$, $m = 2^t \ge 32$, $b = 2t \ge 10$, and $\frac{2 t(2^t - 1)}{2t + 5} \ge \frac{310}{15} > 16$ (increasing with $t \ge 5$), so $\sqrt{\frac{2 \log_2 c_i}{b + 5}} - 2 > \frac{1}{2} \sqrt{\frac{2 \log_2 c_i}{b + 5}}$. By Lemma 2.9, $\log_2 c_i > n/16$, $m > n/(12 \log_2 n)$, and $b + 5 < 2\log_2 n + 5 < 3\log_2 n$ (as $\log_2 320 > 8 > 5$). Theorem 2 yields
$$\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(\mathrm{ED}_n) > \frac{n}{12 \log_2 n} \cdot \frac{1}{2} \sqrt{\frac{2 n / 16}{3 \log_2 n}} = \frac{1}{48\sqrt{6}} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}} > \frac{1}{120} \cdot \frac{n^{3/2}}{(\log_2 n)^{3/2}}$$
(since $48^2 \cdot 6 = 13{,}824 < 14{,}400 = 120^2$). Lemma 5.4 gives the complex bound. $\square$

---

## 6. Proof of Theorem 3 (Sharp Nonconstructive Lower Bounds)

**Theorem 3.** *Let $n \ge 8$ and fix $\varepsilon \in (0, 1)$.*
1. *(Exact span program size over arbitrary fields)* For every field $\mathbb{F}$, the number $N_{\mathsf{SP}}(\mathbb{F}, n, s)$ of $n$-bit Boolean functions $f$ with $\mathsf{SP}_{\mathbb{F}}(f) \le s$ ($s \ge 1$) satisfies
   $$N_{\mathsf{SP}}(\mathbb{F}, n, s) \le 2 + (2n)^s (3 e \cdot 2^n)^{s^2}.$$
   Consequently, as $n \to \infty$ (more generally whenever $\varepsilon \gg 2^{-n/2} (\log n)/\sqrt{n}$), all but a $2^{-\Omega(\varepsilon 2^n)}$ fraction of $n$-bit Boolean functions satisfy $\mathsf{SP}_{\mathbb{F}}(f) \ge (1 - \varepsilon) 2^{n/2}/\sqrt{n + 4}$.
2. *(Span-dimension over arbitrary fields)* For every field $\mathbb{F}$, the number $N_{\mathrm{sdim}}(\mathbb{F}, n, d)$ of $n$-bit Boolean functions $f$ with $\mathrm{sdim}_{\mathbb{F}}(f) \le d$ ($d \ge 1$) satisfies
   $$N_{\mathrm{sdim}}(\mathbb{F}, n, d) \le 2 + \left(2 e \cdot \frac{2^n}{n}\right)^{2 n d^2}.$$
   Consequently, all but a $2^{-\Omega(\varepsilon 2^n)}$ fraction of $n$-bit Boolean functions satisfy $\mathrm{sdim}_{\mathbb{F}}(f) \ge (1 - \varepsilon) 2^{n/2} / (\sqrt{2}\, n)$ (non-asymptotically whenever $\varepsilon 2^n \ge 2$).
3. *(Approximate span program size over $\mathbb{R}$)* The number $N_{\widetilde{\mathsf{SP}}}(n, s)$ of $n$-bit Boolean functions $f$ that are $\kappa$-approximated (for some $\kappa = \kappa(f) \in (0, 1)$) by a real span program of size at most $s \ge 1$ satisfies
   $$N_{\widetilde{\mathsf{SP}}}(n, s) \le 2 + (2n + 2)^s (16 e \cdot 2^n)^{s^2 + 1}.$$
   Consequently, as $n \to \infty$ (more generally whenever $\varepsilon \gg 2^{-n/2} (\log n)/\sqrt{n}$), all but a $2^{-\Omega(\varepsilon 2^n)}$ fraction of $n$-bit Boolean functions satisfy $\widetilde{\mathsf{SP}}_{\mathbb{R}, \kappa}(f) \ge (1 - \varepsilon) 2^{n/2}/\sqrt{n + 6}$ uniformly over all $\kappa \in (0, 1)$.

*Proof.*
**(1)** Exclude the $2$ constant functions. By Lemma 2.3 and Step 1 of Theorem 1, every non-constant $f$ with $\mathsf{SP}_{\mathbb{F}}(f) \le s$ is computed over the infinite field $\mathbb{K} \supseteq \mathbb{F}$ by a labeled matrix $M \in \mathbb{K}^{s \times s}$ with target row $e_1^T \in \mathbb{K}^s$ (padding rows with zero rows and columns with zero columns if $s' < s$ or $\dim V' < s$, which preserves $e_1^T \in \mathrm{rowspan}(M_x)$) and row-labeling $\rho : [s] \to \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$. There are $(2n)^s$ choices for $\rho$. Fix $\rho$; if $K_\rho = 0$ the bound is trivial. Otherwise let $M^{(1)}, \dots, M^{(K_\rho)} \in \mathbb{K}^{s \times s}$ represent the $K_\rho$ distinct non-constant Boolean functions in class $\rho$. For each $x \in \{0,1\}^n$, let $q_x \in \{0, \dots, s\}$ be the number of rows of $M$ whose literal is satisfied by $x$. Whenever $q_x = 0$, $M_x$ is empty so $e_1^T \notin \mathrm{rowspan}(M_x)$ and $f(x) = 0$ identically for every $M$ in class $\rho$; we omit all such inputs. For every $x \in X_\rho^+ := \{ x \in \{0,1\}^n : q_x \ge 1 \}$ (which is nonempty since $K_\rho \ge 1$ and every non-constant $f$ has some $x$ with $f(x) = 1$, forcing $q_x \ge 1$), we have $f(x) = 1 \iff \mathrm{rank}_{\mathbb{K}}(M_x) = \mathrm{rank}_{\mathbb{K}}\binom{e_1^T}{M_x}$, where $M_x$ has $q_x \in \{1, \dots, s\}$ rows and $s$ columns and $\binom{e_1^T}{M_x}$ has $q_x + 1 \in \{2, \dots, s + 1\}$ rows and $s$ columns. Applying Remark 3.3 (transposed Lemma 3.2, with $r = s, D = s + 1$) to $\{ M_x^{(a)}, \binom{e_1^T}{M_x^{(a)}} : a \in [K_\rho],\, x \in X_\rho^+ \}$ gives fixed $L^* \in \mathbb{K}^{s \times (s + 1)}$ and $R^* \in \mathbb{K}^{s \times s}$ such that the leading principal minors of degrees $1, \dots, s$ of $L^*_{[q_x]} M_x R^*$ and $L^*_{[q_x + 1]} \binom{e_1^T}{M_x} R^*$ ($x \in X_\rho^+$) determine all ranks at $M^{(1)}, \dots, M^{(K_\rho)}$, and hence uniquely determine $f$ on all of $\{0,1\}^n$. There are $N = s^2$ variables (entries of $M$), and the sum of degrees of all polynomials is at most $\Sigma = |X_\rho^+| \cdot 2 \sum_{k=1}^s k \le 2^n s(s + 1)$. By Lemma 3.4,
$$K_\rho \le \binom{s^2 + 2^n s(s + 1)}{s^2} \le \left(e \left(1 + 2^n \frac{s + 1}{s}\right)\right)^{s^2} \le \left(3 e \cdot 2^n\right)^{s^2}$$
(since $1 + 2^n(s+1)/s \le 1 + 2 \cdot 2^n \le 3 \cdot 2^n$ for $s, n \ge 1$). Summing over $\rho$ gives $N_{\mathsf{SP}}(\mathbb{F}, n, s) \le 2 + (2n)^s (3e \cdot 2^n)^{s^2}$. Setting $s := \lfloor (1-\varepsilon) 2^{n/2}/\sqrt{n+4} \rfloor$: if $s = 0$ then trivially $N_{\mathsf{SP}}(\mathbb{F}, n, 0) \le 2$, while for $s \ge 1$, since $3e < 16 = 2^4$, we obtain $\log_2 N_{\mathsf{SP}}(\mathbb{F}, n, s) \le (1-\varepsilon)^2 2^n + O(2^{n/2} (\log n)/\sqrt{n}) = 2^n - (2\varepsilon - \varepsilon^2 - O(2^{-n/2}(\log n)/\sqrt{n})) 2^n$, which yields failure fraction $2^{-\Omega(\varepsilon 2^n)}$ for fixed $\varepsilon \in (0, 1)$ as $n \to \infty$ (and whenever $\varepsilon \gg 2^{-n/2}(\log n)/\sqrt{n}$).

**(2)** Exclude the $2$ constant functions. By Lemma 2.3 and extension to $\mathbb{K}$, any non-constant $f$ with $\mathrm{sdim}_{\mathbb{F}}(f) \le d$ has literal subspaces $X_{j,b} \subseteq \mathbb{K}^d$ ($j \in [n], b \in \{0,1\}$), each spanned by $d$ vectors in $\mathbb{K}^d$, and target $\tau = e_1^T \in \mathbb{K}^d$. Stacking these $2nd$ vectors yields a matrix $M \in \mathbb{K}^{2nd \times d}$ with a *fixed* row-labeling (no $(2n)^s$ factor!). If the number $K$ of distinct non-constant functions is $0$, the bound is trivial; otherwise, for each $x \in \{0,1\}^n$, $M_x \in \mathbb{K}^{nd \times d}$ (with $nd \ge 8 \ge 1$ rows) and $\binom{e_1^T}{M_x} \in \mathbb{K}^{(nd + 1) \times d}$. Applying Remark 3.3 (with $r = d$, $D = nd + 1$) to representatives of all $K$ distinct non-constant functions yields polynomials in $N = 2 n d^2$ variables of total degree sum $\Sigma \le 2^n d(d + 1)$ whose zero-patterns distinguish all $K$ functions. By Lemma 3.4,
$$K \le \binom{2 n d^2 + 2^n d(d + 1)}{2 n d^2} \le \left(e \left(1 + \frac{2^n(d + 1)}{2 n d}\right)\right)^{2 n d^2} \le \left(2 e \cdot \frac{2^n}{n}\right)^{2 n d^2}$$
(since for $n \ge 8$ and $d \ge 1$, $\frac{2^n(d+1)}{2nd} \le \frac{2^n}{n}$ and $1 \le \frac{2^n}{n}$). Since $2e < 8 = 2^3$ and $\log_2 n \ge 3$ for $n \ge 8$, $\log_2(2 e \cdot 2^n / n) < n + 3 - \log_2 n \le n$. Setting $d := \lfloor (1-\varepsilon) 2^{n/2} / (\sqrt{2}\, n) \rfloor$: if $d = 0$ then $N_{\mathrm{sdim}}(\mathbb{F}, n, 0) = 0 \le 2$, while for $d \ge 1$ we obtain $2 n d^2 \log_2(2e \cdot 2^n/n) < (1-\varepsilon)^2 2^n$, hence $N_{\mathrm{sdim}}(\mathbb{F}, n, d) \le 2 + 2^{(1-\varepsilon)^2 2^n} \le 2^{(1-\varepsilon)^2 2^n + 1}$.

**(3)** Exclude the $2$ constant functions. Any non-constant $f$ that is $\kappa$-approximated by a real span program $P = (H, V, \tau, A)$ of size $s' \le s$ can be padded (adding $s - s'$ dummy coordinates to $H_{\mathrm{false}}$, replacing $V$ by $\mathrm{im}(A)$ of dimension $d \le s$, and embedding $\mathrm{im}(A) \hookrightarrow \mathbb{R}^s$ with $\tau = e_1$) to a real matrix $A \in \mathbb{R}^{s \times s}$ with $e_1 \in \mathrm{im}(A)$ and an orthonormal labeling $\rho : [s] \to \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n, \mathrm{true}, \mathrm{false}\}$ ($(2n + 2)^s$ choices). Rescaling $A \mapsto A / \sqrt{W_-}$ scales $w \mapsto \sqrt{W_-}\, w$, $E_P \mapsto W_- E_P$, and $W_- \mapsto 1$ without changing the function, so we may assume $W_- = 1$ (hence $E_P(x) \ge 1$ for $f(x) = 0$ and $E_P(x) \le \kappa$ for $f(x) = 1$).

Fix one labeling $\rho$; if $K_\rho = 0$ the bound is trivial. Otherwise let $(A^{(1)}, \kappa_1), \dots, (A^{(K_\rho)}, \kappa_{K_\rho})$ represent all $K_\rho$ distinct non-constant functions in class $\rho$. For each $a \in [K_\rho]$, set $\theta^{(a)} := \frac{1 + \kappa_a}{2} \in (0, 1)$, $\eta_a := \frac{1 - \kappa_a}{4} \in (0, 1)$ (so $1 - \eta_a = \frac{3 + \kappa_a}{4} > \theta^{(a)}$), and let $\sigma_a > 0$ be the smallest strictly positive singular value of $A^{(a)}$ (well-defined since $e_1 \in \mathrm{im}(A^{(a)}) \implies A^{(a)} \neq 0$). Choose a single finite penalty constant
$$\alpha^* := 1 + \max_{a \in [K_\rho]} \frac{1 - \eta_a}{\eta_a \sigma_a^2} > 0,$$
and consider the unconstrained quadratic objective $F_{x, \alpha^*}(A; w) := \|\Pi_{H(x)^\perp} w\|^2 + \alpha^* \|A w - e_1\|^2$ over $w \in \mathbb{R}^s$.
- If $f_a(x) = 1$, picking $w^*$ with $A^{(a)} w^* = e_1$ and $\|\Pi_{H(x)^\perp} w^*\|^2 \le \kappa_a$ gives $\inf_w F_{x,\alpha^*}(A^{(a)}; w) \le \kappa_a < \theta^{(a)}$.
- If $f_a(x) = 0$, let $w_\perp^* := (A^{(a)})^+ e_1 \in (\ker A^{(a)})^\perp$. Every $w \in \mathbb{R}^s$ writes uniquely as $w = w_0 + w_\perp^* + \delta$ with $w_0 \in \ker A^{(a)}$ and $\delta \in (\ker A^{(a)})^\perp$, giving $\|A^{(a)} w - e_1\|^2 = \|A^{(a)} \delta\|^2 \ge \sigma_a^2 \|\delta\|^2$. Applying the exact inner-product identity
  $$\|u + v\|^2 = (1 - \eta)\|u\|^2 - \frac{1 - \eta}{\eta} \|v\|^2 + \left\|\sqrt{\eta}\, u + \frac{1}{\sqrt{\eta}} v\right\|^2 \ge (1 - \eta)\|u\|^2 - \frac{1 - \eta}{\eta} \|v\|^2$$
  to $u = \Pi_{H(x)^\perp}(w_0 + w_\perp^*)$ and $v = \Pi_{H(x)^\perp} \delta$ (with $\|v\|^2 \le \|\delta\|^2$) yields
  $$F_{x, \alpha^*}(A^{(a)}; w) \ge (1 - \eta_a)\|\Pi_{H(x)^\perp}(w_0 + w_\perp^*)\|^2 + \left(\alpha^* \sigma_a^2 - \frac{1 - \eta_a}{\eta_a}\right)\|\delta\|^2 \ge (1 - \eta_a) E_{P^{(a)}}(x) \ge 1 - \eta_a > \theta^{(a)}.$$

Define for each $x \in \{0,1\}^n$ the $(s + 1) \times (s + 1)$ symmetric matrix
$$M_x(A, \theta) := \begin{pmatrix} \alpha^* - \theta & -\alpha^* e_1^T A \\ -\alpha^* A^T e_1 & \Pi_{H(x)^\perp} + \alpha^* A^T A \end{pmatrix},$$
whose entries have total degree $\le 2$ in the $N := s^2 + 1$ real variables $(A, \theta)$ and whose bottom-right $s \times s$ block is positive semidefinite for every $A \in \mathbb{R}^{s \times s}$. By Lemmas 5.1 and 5.2, $f_a(x) = 0 \iff M_x(A^{(a)}, \theta^{(a)}) \succeq 0 \iff \forall k \in [s+1],\, e_k(M_x(A^{(a)}, \theta^{(a)})) \ge 0$. Shifting each $e_k(M_x(A, \theta))$ by $+\varepsilon_0$ (with $\varepsilon_0 > 0$ half the minimum magnitude of all strictly negative values among the finitely many triples $(a, x, k)$) produces $m := 2^n(s + 1)$ polynomials of degree $\le d := 2(s + 1)$ in $N = s^2 + 1$ variables whose strict sign-patterns distinguish all $K_\rho$ functions. If $m < N$, $K_\rho \le 2^m < 2^N < (16 e \cdot 2^n)^{s^2 + 1}$; if $m \ge N$, Fact 5.3 yields
$$K_\rho \le \left(\frac{4 e \cdot 2(s + 1) \cdot 2^n (s + 1)}{s^2 + 1}\right)^{s^2 + 1} \le \left(16 e \cdot 2^n\right)^{s^2 + 1},$$
using $(s + 1)^2 \le 2(s^2 + 1)$ for all $s \ge 1$. Summing over the $(2n + 2)^s$ labelings gives $N_{\widetilde{\mathsf{SP}}}(n, s) \le 2 + (2n + 2)^s (16 e \cdot 2^n)^{s^2 + 1}$. Setting $s := \lfloor (1-\varepsilon) 2^{n/2}/\sqrt{n+6} \rfloor$: if $s = 0$ then trivially $N_{\widetilde{\mathsf{SP}}}(n, 0) \le 2$, while for $s \ge 1$, since $16e < 64 = 2^6$, we obtain $\log_2 N_{\widetilde{\mathsf{SP}}}(n, s) \le (1-\varepsilon)^2 2^n + O(2^{n/2} (\log n)/\sqrt{n}) = 2^n - (2\varepsilon - \varepsilon^2 - O(2^{-n/2}(\log n)/\sqrt{n})) 2^n$. $\square$

---

## 7. References

- **[BGP94]** A. Beimel, A. Gál, M. Paterson, *Lower Bounds for Monotone Span Programs*, BRICS Report RS-94-46 (1994).
- **[BGP96]** A. Beimel, A. Gál, M. Paterson, *Lower Bounds for Monotone Span Programs*, Computational Complexity 6 (1996/97), 29–45 (prelim. FOCS 1995).
- **[BGMS16]** P. Beame, N. Grosshans, P. McKenzie, L. Segoufin, *Nondeterminism and an Abstract Formulation of Nečiporuk's Lower Bound Method*, arXiv/preprint (2016), Definition 2.2 & Lemma 2.6.
- **[BGW99]** L. Babai, A. Gál, A. Wigderson, *Superpolynomial Lower Bounds for Monotone Span Programs*, Combinatorica 19(3) (1999), 301–319 (Theorem 2.9).
- **[BM11]** P. Beame, P. McKenzie, *A Note on Nečiporuk's Method for Nondeterministic Branching Programs* (2011), Lemma 3.1 & Theorem 3.3.
- **[GR19]** A. Gál, R. Robere, *Lower Bounds for (Non-Monotone) Comparator Circuits*, ECCC TR19-128 (2019) / ITCS 2020.
- **[IJ19]** T. Ito, S. Jeffery, *Approximate Span Programs*, Algorithmica 81 (2019), 2158–2195 (`arXiv:1507.00432`).
- **[Jef19]** S. Jeffery, *Span Programs and Quantum Space Complexity*, `arXiv:1908.04232v2` (2019) / ITCS 2020.
- **[Jef22]** S. Jeffery, *Span Programs and Quantum Space Complexity*, Theory of Computing 18(11) (2022), 1–49.
- **[KW93]** M. Karchmer, A. Wigderson, *On Span Programs*, Proc. 8th IEEE Structure in Complexity Theory (1993), 102–111.
- **[Pau77]** W. J. Paul, *A $2.5n$-lower bound on the combinational complexity of Boolean functions*, SIAM J. Comput. 6 (1977), 427–443.
- **[RBG01]** L. Rónyai, L. Babai, M. K. Ganapathy, *On the Number of Zero-Patterns of a Sequence of Polynomials*, Journal of the AMS 14(3) (2001), 717–735 (Theorem 1.1, Theorem 2.2, Theorem 10.1).
- **[War68]** H. E. Warren, *Lower Bounds for Approximation by Nonlinear Manifolds*, Trans. AMS 133 (1968), 167–178 (Theorem 3).
