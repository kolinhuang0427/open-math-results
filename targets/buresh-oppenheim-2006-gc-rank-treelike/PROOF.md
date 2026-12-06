# Gomory–Chvátal Rank Does Not Imply Tree-Like Cutting Planes Size: An Explicit Polynomial Separation on $[0, 1]^N$

- **Target:** [`targets/buresh-oppenheim-2006-gc-rank-treelike/TARGET.md`](TARGET.md)
- **Primary Sources:**
  - A. Atserias, M. L. Bonet, and J. Levy, *"On Chvátal Rank and Cutting Planes Proofs"*, ECCC TR03-041 (2003), §1 & §3.
  - J. Buresh-Oppenheim, N. Galesi, S. Hoory, A. Magen, and T. Pitassi, *"Rank Bounds and Integrality Gaps for Cutting Planes Procedures"*, *Theory of Computing* 2(4):65–90 (2006) (preliminary version *FOCS* 2003), §1–§2 (Definition 4) & §6–§7.
  - T. Pitassi and N. Segerlind, *"Exponential Lower Bounds and Integrality Gaps for Tree-Like Lovász–Schrijver Procedures"*, *SIAM J. Comput.* 41(1):128–159 (2012) (preliminary version ECCC TR07-107, 2007).
  - N. Fleming, M. Göös, R. Impagliazzo, T. Pitassi, R. Robere, L.-Y. Tan, and A. Wigderson, *"On the Power and Limitations of Branch and Cut"*, *CCC* 2021 / `arXiv:2102.05019v2`.
- **Verification script:** [`verify.py`](verify.py) (pure stdlib, zero floating-point arithmetic, zero `ast.Div` `/` operators).

---

## 1. Main Results and Exact Scope

We resolve **Question 1** of [`TARGET.md`](TARGET.md) (Atserias–Bonet–Levy 2003, ECCC TR03-041 §1; Buresh-Oppenheim et al. *ToC* 2006) **in the negative** for both general unsatisfiable rational polytopes in $\mathbb{R}^n$ (**Theorem 1**) and unsatisfiable **0/1 Boolean linear inequality systems** in $[0, 1]^N$ (**Theorem 2**, matching the exact Cutting Planes / Boolean-inequality proof model of Buresh-Oppenheim et al. 2006 Definition 4 and Fleming et al. 2021 §2):

> **Theorem 1 (Polynomial Separation of `GC`-Rank and `Tree-CP` Size for Rational Polytopes).**
> For every integer $b \ge 30$, let $T := \lfloor b/10 \rfloor$, $L := 5(b+1)^2$, $r_0 := 6 T (b+1)^2 = \Theta(b^3)$, and $M_0 := T(8 b r_0 + 4) + 2b = \Theta(b^5)$. The explicit unsatisfiable rational polytope
> $$P_b := \Bigl\{ x \in [0, M_0]^{r_0} \;\Big|\; x_1 \le b-1,\;\; b x_t - (b+1) x_{t-1} \le 0 \ (2 \le t \le r_0),\;\; -x_{r_0} \le -b \Bigr\}$$
> has $r_0$ integer variables, $3 r_0 + 1$ integer linear inequalities with maximum coefficient magnitude $b + 1$ and right-hand sides bounded by $M_0$, and satisfies:
> 1. $P_b \cap \mathbb{Z}^{r_0} = \emptyset$, and $P_b$ admits an explicit **caterpillar tree-like Cutting Planes (`Tree-CP`) refutation** of length **$4 r_0 - 1 = \Theta(b^3)$** total tree nodes ($r_0 + 1$ axiom leaves and $3 r_0 - 2$ inference steps, of which $r_0 - 1$ are division/rounding steps; total bit-size $O(b^3 \log b)$, maximum intermediate coefficient $b + 1$);
> 2. Its Gomory–Chvátal rank satisfies
>    $$\mathrm{rank}_{\mathrm{GC}}(P_b) \;\ge\; T + 1 \;=\; \left\lfloor \frac{b}{10} \right\rfloor + 1 \;=\; \Omega\bigl(r_0^{1/3}\bigr) \;=\; \Omega\Bigl(\bigl(\text{Tree-CP length}\bigr)^{1/3}\Bigr).$$

> **Theorem 2 (Polynomial Separation of `GC`-Rank and `Tree-CP` Size on the 0/1 Hypercube $[0, 1]^N$).**
> For every integer $b \ge 40$, let $T := \lfloor b/40 \rfloor$, $L := 5(b+1)^2$, $r_0 := 6 T (b+1)^2 = \Theta(b^3)$, $B := 32 b r_0 = \Theta(b^4)$, and $M_0 := T B + 2b = \Theta(b^5)$. Let $N := r_0 M_0 = \Theta(b^8)$ and define the explicit unsatisfiable 0/1 Boolean linear inequality system $\tilde{P}_b \subseteq [0, 1]^{r_0 M_0}$ on Boolean variables $y = (y_{t,j})_{t \in [r_0],\, j \in [M_0]} \in [0, 1]^{r_0 M_0}$, with layer sums $x_t(y) := \sum_{j=1}^{M_0} y_{t,j}$, by:
> $$\tilde{P}_b := \Bigl\{ y \in [0, 1]^{r_0 M_0} \;\Big|\; x_1(y) \le b-1,\;\; b x_t(y) - (b+1) x_{t-1}(y) \le 0 \ (2 \le t \le r_0),\;\; -x_{r_0}(y) \le -b \Bigr\}.$$
> Then $\tilde{P}_b$ has $N = \Theta(b^8)$ Boolean variables, only $r_0 + 1 = \Theta(N^{3/8})$ non-box inequalities (plus the $2 N$ standard 0/1 cube axioms $0 \le y_{t,j} \le 1$), all coefficients in $\{-(b+1), -b, -1, 0, 1, b, b+1\}$ (magnitude $\le b + 1 = O(N^{1/8})$), and satisfies:
> 1. $\tilde{P}_b \cap \{0, 1\}^N = \emptyset$, and $\tilde{P}_b$ admits an explicit **caterpillar `Tree-CP` refutation** of length **$4 r_0 - 1 = \Theta(N^{3/8})$** total tree nodes ($r_0 + 1$ axiom leaves and $3 r_0 - 2$ inference steps, of which $r_0 - 1$ are division/rounding steps; sublinear in $N$, total bit-size $O(N \log N)$, maximum coefficient $b + 1$);
> 2. Its Gomory–Chvátal rank satisfies
>    $$\mathrm{rank}_{\mathrm{GC}}(\tilde{P}_b) \;\ge\; T + 1 \;=\; \left\lfloor \frac{b}{40} \right\rfloor + 1 \;=\; \Omega(b) \;=\; \Omega\bigl(N^{1/8}\bigr) \;=\; \Omega\Bigl(\bigl(\text{Tree-CP length}\bigr)^{1/3}\Bigr).$$

> **Corollary 3 (Non-Balancing of `Tree-CP` and Contrast with `Tree-LS` / `Tree-LS+` and `SP`).**
> 1. **Gomory–Chvátal rank lower bounds do not imply super-cubic length or size lower bounds for `Tree-CP` refutations**, even for 0/1 Boolean linear inequality systems with small polynomial coefficients $\le O(N^{1/8})$. In sharp contrast to Pitassi–Segerlind (*SICOMP* 2012) for `Tree-LS` and `Tree-LS+`, no generic rank-to-tree-size tradeoff of the form $\mathrm{Tree\text{-}CP\text{-}size} = 2^{\Omega(\mathrm{rank}_{\mathrm{GC}})}$ (or even $2^{\Omega(\mathrm{rank}_{\mathrm{GC}}^\varepsilon)}$) holds for `Tree-CP`.
> 2. **Tree-like Cutting Planes refutations cannot be balanced** (nor quasi-balanced to polylogarithmic depth): a `Tree-CP` refutation of length $S$ on a 0/1 polytope can require `GC`-rank (and hence Cutting Planes proof height, by Atserias–Bonet–Levy 2003 Lemma 11) $\Omega(S^{1/3})$, exponentially exceeding $O(\log S)$.
> 3. Since every size-$S$ `Tree-CP` refutation yields a depth-$O(\log S)$ Stabbing Planes (`SP`) refutation (Beame et al., *ITCS* 2018, Theorem 11), $\tilde{P}_b \subseteq [0, 1]^N$ also gives an exponential separation between `GC`-rank ($\Omega(N^{1/8})$) and Stabbing Planes depth ($O(\log N)$) on explicit 0/1 polytopes with small polynomial coefficients.

**Honest Scope Note (Remaining Open Sub-Questions):**
- Theorems 1 and 2 completely settle Question 1 of [`TARGET.md`](TARGET.md) for general integer linear systems in $\mathbb{R}^n$ and 0/1 Boolean linear inequality systems in $[0, 1]^N$.
- The restriction of Question 1 specifically to **CNF formulas** (where all initial non-box inequalities are clause encodings with $\{-1, 0, +1\}$ coefficients) and **Question 2** of [`TARGET.md`](TARGET.md) (superpolynomial/exponential `Tree-CP` lower bounds for bounded-degree `Tseitin` CNF formulas, `arXiv:2102.05019v2` `old-intro.tex` L92) remain open; Corollary 3 shows that any superpolynomial `Tree-CP` lower bound for `Tseitin` formulas cannot follow solely from `BGHMP06`'s $\Omega(n)$ `GC`-rank lower bound via a generic polytope-level rank-to-tree-size theorem, and must exploit structural properties specific to CNF encodings or Tseitin parity constraints.

---

## 2. Preliminaries: Cutting Planes and Gomory–Chvátal Closure

Let $P = \{x \in \mathbb{R}^n \mid A x \le d\}$ be a rational polytope defined by integer linear inequalities ($A \in \mathbb{Z}^{m \times n}$, $d \in \mathbb{Z}^m$).

- **Cutting Planes (`CP`) and Tree-Like Cutting Planes (`Tree-CP`):** A `CP` derivation from a system of integer linear inequalities $\mathcal{F}$ is a sequence of integer linear inequalities $L_1, \dots, L_s$ where each $L_i$ is either an axiom in $\mathcal{F}$ or derived from previous lines via:
  1. **Positive integer scalar multiplication:** from $a \cdot x \le d$ and $k \in \mathbb{Z}_{\ge 1}$, derive $(k a) \cdot x \le k d$;
  2. **Addition:** from $a \cdot x \le d$ and $a' \cdot x \le d'$, derive $(a + a') \cdot x \le d + d'$;
  3. **Integer division with rounding:** from $a \cdot x \le d$ and $k \in \mathbb{Z}_{\ge 1}$ dividing every entry of $a$, derive $(a / k) \cdot x \le \lfloor d / k \rfloor$.
  (Equivalently, in $\ge$ notation, division rounds $\lceil d / k \rceil$ upward; negating both sides converts $a \cdot x \le d$ to $(-a) \cdot x \ge -d$ and $\lfloor d / k \rfloor = -\lceil (-d) / k \rceil$.) A `CP` refutation derives $0 \cdot x \le -1$ (equivalently $0 \ge 1$). A refutation is **tree-like** (`Tree-CP`) if its derivation DAG is a tree — i.e., every derived line is used as a premise at most once (initial axioms in $\mathcal{F}$ may be used multiple times as leaves). Its **length** is the number of lines $s$ (nodes of the derivation tree), and its **bit-size** is the total bit-length of all coefficients and right-hand sides appearing in the derivation.
- **Gomory–Chvátal (`GC`) Closure and Rank:** For any compact rational polytope $P \subseteq \mathbb{R}^n$, its **first Chvátal closure** is
  $$P^{(1)} \;:=\; \bigcap_{c \in \mathbb{Z}^n} \Bigl\{ x \in \mathbb{R}^n \;\Big|\; c \cdot x \le \bigl\lfloor \max_{z \in P} (c \cdot z) \bigr\rfloor \Bigr\}.$$
  Note the exact membership equivalence for $u \in P$:
  $$u \in P^{(1)} \quad\Longleftrightarrow\quad \forall c \in \mathbb{Z}^n,\;\; c \cdot u \le \bigl\lfloor \max_{z \in P} (c \cdot z) \bigr\rfloor \quad\Longleftrightarrow\quad \forall c \in \mathbb{Z}^n,\;\; \max_{z \in P}(c \cdot z) \ge \lceil c \cdot u \rceil.$$
  In particular, if a `GC` cut $c \cdot z \le \lfloor \max_{z \in P} (c \cdot z) \rfloor$ violates $u \in P$, then necessarily $\max_{z \in P}(c \cdot z) - c \cdot u < 1$.
  Iteratively define $P^{(0)} := P$ and $P^{(k+1)} := (P^{(k)})^{(1)}$ for $k \ge 0$. Clearly $P^{(k)}$ is convex and the operator $P \mapsto P^{(1)}$ is monotone ($A \subseteq B \implies A^{(1)} \subseteq B^{(1)}$). When $P \cap \mathbb{Z}^n = \emptyset$, the **Gomory–Chvátal rank** $\mathrm{rank}_{\mathrm{GC}}(P)$ is the least integer $k \ge 0$ such that $P^{(k)} = \emptyset$. Thus exhibiting a nonempty polytope $K \subseteq P^{(T)}$ proves $\mathrm{rank}_{\mathrm{GC}}(P) \ge T + 1$.

---

## 3. Elementary Analytical Estimates and Integral Affine Functoriality

We collect two elementary, completely self-contained facts used in both theorems.

### Lemma 3.1 (Elementary Exponential Bounds)
For every integer $b \ge 1$, set $\rho := \frac{b+1}{b} = 1 + \frac{1}{b}$. Then:
1. $\rho^{b+1} > e$, and hence $\rho^{(b+1)^2} > e^{b+1}$ and $\rho^{(b+1)^2 - 1} > e^b$.
2. For all $b \ge 30$ and $r_0 = 6 \lfloor b/10 \rfloor (b+1)^2$, $\rho^{-(b+1)^2} < \frac{1}{8 b r_0}$.
3. For all $b \ge 40$ and $r_0 = 6 \lfloor b/40 \rfloor (b+1)^2$, $\rho^{-(b+1)^2} < \frac{1}{8 b r_0}$.
4. For all $b \ge 5$, $\rho^{(b+1)^2 - 1} > 2 b$.

**Proof.**
1. By strict monotonicity of $t \mapsto 1/t$ on $[b, b+1]$,
   $$\ln\left(1 + \frac{1}{b}\right) \;=\; \int_b^{b+1} \frac{dt}{t} \;>\; \int_b^{b+1} \frac{dt}{b+1} \;=\; \frac{1}{b+1}.$$
   Multiplying by $b + 1$ gives $(b+1)\ln\rho > 1$, so $\rho^{b+1} > e$. Raising to power $b + 1$ gives $\rho^{(b+1)^2} > e^{b+1}$. Since $(b+1)^2 - 1 = b(b+2) > b(b+1)$, we also have $\rho^{(b+1)^2 - 1} > \rho^{b(b+1)} > e^b$.
2. Since $e^x = \sum_{m=0}^\infty \frac{x^m}{m!} > \frac{x^7}{7!} = \frac{x^7}{5040}$ for all $x > 0$, we have $\rho^{(b+1)^2} > e^{b+1} > \frac{(b+1)^7}{5040}$. On the other hand, for $r_0 = 6 \lfloor b/10 \rfloor (b+1)^2$,
   $$8 b r_0 \;=\; 48 b \lfloor b/10 \rfloor (b+1)^2 \;\le\; \frac{48}{10} b^2 (b+1)^2 \;<\; 5 (b+1)^4.$$
   For $b \ge 30$, $(b+1)^3 \ge 31^3 = 29791 > 25200 = 5 \cdot 5040$, so $\frac{(b+1)^7}{5040} > 5(b+1)^4 > 8 b r_0$, giving $\rho^{-(b+1)^2} < \frac{1}{8 b r_0}$.
3. For $r_0 = 6 \lfloor b/40 \rfloor (b+1)^2$, $8 b r_0 \le \frac{48}{40} b^2 (b+1)^2 < \frac{6}{5}(b+1)^4$. Using $e^{b+1} > \frac{(b+1)^6}{720}$ and $(b+1)^2 \ge 41^2 = 1681 > 864 = \frac{6}{5} \cdot 720$ for $b \ge 40$, we obtain $\rho^{(b+1)^2} > e^{b+1} > 8 b r_0$.
4. For $b \ge 5$, $\rho^{(b+1)^2 - 1} > e^b > \frac{b^2}{2} > 2 b$. $\square$

### Lemma 3.2 (Integral Affine Functoriality of Chvátal Closure)
Let $Q \subseteq \mathbb{R}^{r'}$ be a compact rational polytope, and let $\Phi : \mathbb{R}^{r'} \to \mathbb{R}^r$ be an **integral affine map** $\Phi(v) = A v + d$ with $A \in \mathbb{Z}^{r \times r'}$ and $d \in \mathbb{Z}^r$. Then for every integer $k \ge 0$,
$$\Phi\bigl(Q^{(k)}\bigr) \;\subseteq\; \bigl(\Phi(Q)\bigr)^{(k)}.$$

**Proof.**
We proceed by induction on $k$; the base case $k = 0$ is an equality. For $k = 1$, let $v \in Q^{(1)}$ and take any $c \in \mathbb{Z}^r$. Then $A^T c \in \mathbb{Z}^{r'}$ and $c \cdot d \in \mathbb{Z}$, so
$$\max_{x \in \Phi(Q)} (c \cdot x) \;=\; c \cdot d + \max_{v' \in Q} \bigl((A^T c) \cdot v'\bigr) \;\ge\; c \cdot d + \bigl\lceil (A^T c) \cdot v \bigr\rceil \;=\; \bigl\lceil c \cdot (A v + d) \bigr\rceil \;=\; \bigl\lceil c \cdot \Phi(v) \bigr\rceil.$$
Hence $\Phi(v) \in (\Phi(Q))^{(1)}$. For the inductive step $k \to k + 1$, apply the $k = 1$ case to $Q^{(k)}$ and use monotonicity of $(\cdot)^{(1)}$:
$$\Phi\bigl(Q^{(k+1)}\bigr) \;=\; \Phi\Bigl(\bigl(Q^{(k)}\bigr)^{(1)}\Bigr) \;\subseteq\; \Bigl(\Phi\bigl(Q^{(k)}\bigr)\Bigr)^{(1)} \;\subseteq\; \Bigl(\bigl(\Phi(Q)\bigr)^{(k)}\Bigr)^{(1)} \;=\; \bigl(\Phi(Q)\bigr)^{(k+1)}. \qquad \square$$

---

## 4. Proof of Theorem 1 (General Rational Polytopes $P_b \subseteq [0, M_0]^{r_0}$)

For integers $b \ge 30$, $1 \le a_L < b$, $a_R \ge b$, $M \ge a_R$, and $r \ge 2$, define the polytope
$$U(a_L, a_R, b, M, r) \;:=\; \Bigl\{ x \in \mathbb{R}^r \;\Big|\; 0 \le x_t \le M \ (1 \le t \le r),\;\; x_1 \le a_L,\;\; b x_t - (b+1) x_{t-1} \le 0 \ (2 \le t \le r),\;\; -x_r \le -a_R \Bigr\}.$$
Then $P_b = U(b-1, b, b, M_0, r_0)$.

### 4.1. Caterpillar `Tree-CP` Refutation of $P_b$ (Part 1 of Theorem 1)

We construct an explicit tree-like Cutting Planes refutation of $P_b$ of length $4 r_0 - 1$ total tree nodes ($r_0 + 1$ axiom leaves and $3 r_0 - 2$ derived inference nodes):
- **Initial leaf (axiom):** $x_1 \le b - 1$.
- **For $t = 2, 3, \dots, r_0$ (1 axiom leaf + 3 inference nodes per step):** Given the previously derived line $x_{t-1} \le b - 1$:
  1. Multiply $x_{t-1} \le b - 1$ by the positive integer $b + 1$:
     $$(b+1) x_{t-1} \;\le\; (b+1)(b-1) \;=\; b^2 - 1.$$
  2. Add the axiom leaf $b x_t - (b+1) x_{t-1} \le 0$:
     $$b x_t \;\le\; b^2 - 1.$$
  3. Apply integer division by $b$ (which divides the LHS coefficient $b$) with rounding down:
     $$x_t \;\le\; \left\lfloor \frac{b^2 - 1}{b} \right\rfloor \;=\; b - 1.$$
- **Final step (1 axiom leaf + 1 addition node):** Add the derived line $x_{r_0} \le b - 1$ and the axiom leaf $-x_{r_0} \le -b$ to derive $0 \le -1$.

Every derived line is used as a premise **exactly once** (the derivation graph is a linear caterpillar tree with $r_0 + 1$ axiom leaves and $3(r_0 - 1) + 1 = 3 r_0 - 2$ inference nodes, giving total tree-node count $4 r_0 - 1$, of which $r_0 - 1$ are division/rounding steps). Every intermediate coefficient has magnitude at most $b + 1$, every intermediate right-hand side has magnitude at most $b^2 - 1$, and soundness implies $P_b \cap \mathbb{Z}^{r_0} = \emptyset$.

### 4.2. The One-Round Inductive Containment Lemma

Fix $b \ge 30$, $T := \lfloor b/10 \rfloor$, $L_1 := (b+1)^2$, $L_2 := 4(b+1)^2$, $L := L_1 + L_2 = 5(b+1)^2$, and $r_0 := 6 T (b+1)^2$.

> **Lemma 4.1 (One-Round Containment for $U$).**
> Let $r \in [L + 2,\; r_0]$, $a_L \in [9,\; b - 1]$, $a_R \ge b$, and $M \ge 8 b r_0 + 4 + a_R$. Set $r' := r - L$, $a'_L := a_L - 8$, $a'_R := a_R + 4$, and $M' := M - 8 b r_0 - 4$. Define the integral affine map $\Phi : \mathbb{R}^{r'} \to \mathbb{R}^r$ by
> $$\Phi(v) \;:=\; \bigl(\underbrace{v_1 + 4, \dots, v_1 + 4}_{L},\;\; v_1 + 4,\; v_2 + 4,\; \dots,\; v_{r'} + 4\bigr).$$
> Then
> $$\Phi\bigl(U(a'_L, a'_R, b, M', r')\bigr) \;\subseteq\; U(a_L, a_R, b, M, r)^{(1)}.$$

**Proof.**
Write $P := U(a_L, a_R, b, M, r)$ and $Q := U(a'_L, a'_R, b, M', r')$. Let $v \in Q$ and set $u := \Phi(v) \in \mathbb{R}^r$.

**Step 1 (Feasibility and Slacks of $u$ in $P$).**
Observe that $u_1 = u_2 = \dots = u_{L+1} = v_1 + 4$ and $u_{L+j} = v_j + 4$ for $1 \le j \le r'$. Checking every constraint of $P$:
- Start bound: $s_\alpha := a_L - u_1 = a_L - (v_1 + 4) \ge a_L - (a_L - 4) = 4$.
- End bound: $s_\mu := u_r - a_R = (v_{r'} + 4) - a_R \ge (a_R + 8) - a_R = 8 > 4$.
- Lower box bounds: $u_t \ge 4$ for all $1 \le t \le r$ (since $v_j \ge 0$).
- Upper box bounds: $M - u_t \ge M - (M' + 4) = 8 b r_0$ for all $1 \le t \le r$.
- Chain bounds $s_{\lambda, t} := (b+1) u_{t-1} - b u_t$ ($2 \le t \le r$):
  - For $2 \le t \le L + 1$, $u_t = u_{t-1} = u_1 \ge 4$, so $s_{\lambda, t} = u_1 \ge 4$.
  - For $L + 2 \le t \le r$, $u_t = v_{t-L} + 4$ and $u_{t-1} = v_{t-L-1} + 4$, so
    $$s_{\lambda, t} \;=\; 4 + \bigl((b+1) v_{t-L-1} - b v_{t-L}\bigr) \;\ge\; 4.$$
Thus $u \in P$, and every constraint of $P$ has strictly positive slack at $u$.

**Step 2 (Dual Setup for a Putative Violating `GC` Cut).**
Suppose for contradiction that $u \notin P^{(1)}$. Then there exists $c = (c_1, \dots, c_r) \in \mathbb{Z}^r$ such that $c \cdot u > \lfloor \mathrm{RHS} \rfloor$, where $\mathrm{RHS} := \max_{x \in P} (c \cdot x)$. Since $u \in P$, $\mathrm{RHS} \ge c \cdot u$, and $c \cdot u > \lfloor \mathrm{RHS} \rfloor$ implies $\mathrm{RHS} - c \cdot u < 1$.

By strong LP duality on the compact nonempty polytope $P$, there exist nonnegative dual multipliers $\alpha, \mu \ge 0$, $\beta_t, \gamma_t \ge 0$ ($1 \le t \le r$), and $\lambda_t \ge 0$ ($2 \le t \le r$) associated respectively with $x_1 \le a_L$, $-x_r \le -a_R$, $-x_t \le 0$, $x_t \le M$, and $b x_t - (b+1) x_{t-1} \le 0$, such that:
$$\begin{aligned}
c_1 &= \alpha - (b+1)\lambda_2 + \gamma_1 - \beta_1, \\
c_t &= b \lambda_t - (b+1)\lambda_{t+1} + \gamma_t - \beta_t \qquad (2 \le t \le r - 1), \\
c_r &= b \lambda_r - \mu + \gamma_r - \beta_r,
\end{aligned} \tag{1}$$
and $\mathrm{RHS} = a_L \alpha - a_R \mu + M \sum_{t=1}^r \gamma_t$. By complementary-slackness / exact duality expansion at $u$,
$$\alpha s_\alpha + \mu s_\mu + \sum_{t=1}^r \beta_t u_t + \sum_{t=1}^r \gamma_t (M - u_t) + \sum_{t=2}^r \lambda_t s_{\lambda, t} \;=\; \mathrm{RHS} - c \cdot u \;<\; 1. \tag{2}$$

Set $B := \sum_{t=1}^r \beta_t$, $\Gamma := \sum_{t=1}^r \gamma_t$, and $\Lambda := \sum_{t=2}^r \lambda_t$. Substituting the slack lower bounds from Step 1 into (2) gives:
$$\alpha + \mu + B + \Gamma + \Lambda \;<\; \frac{1}{4}, \qquad\qquad \Gamma \;<\; \frac{1}{8 b r_0}. \tag{3}$$

**Step 3 (Zero Total Sum and Pigeonhole Cut Index $m^*$).**
Summing (1) over $t = 1, \dots, r$, every $\lambda_t$ has net coefficient $-(b+1) + b = -1$, so
$$\sum_{t=1}^r c_t \;=\; \alpha - \mu + \Gamma - B - \Lambda \;\in\; \mathbb{Z}.$$
By (3), $|\sum_{t=1}^r c_t| \le \alpha + \mu + \Gamma + B + \Lambda < \frac{1}{4} < 1$, whence $\sum_{t=1}^r c_t = 0$.

Now consider the window of indices $m \in \{L_1 + 1, \dots, L_1 + L_2\} \subseteq \{2, \dots, L\}$. Recall $\rho = \frac{b+1}{b}$ and $\sum_{j=0}^\infty \rho^{-j} = b + 1$. Summing over the $L_2 = 4(b+1)^2$ indices in this window and swapping order of summation gives:
$$\sum_{m=L_1+1}^{L_1+L_2} \left((b+1)\lambda_{m+1} + \sum_{t=1}^m \rho^{-(m-t)} \beta_t\right) \;\le\; (b+1)\Lambda + \sum_{t=1}^{L_1+L_2} \beta_t \sum_{j=0}^\infty \rho^{-j} \;=\; (b+1)(\Lambda + B) \;<\; \frac{b+1}{4}.$$
By the pigeonhole principle, there exists $m^* \in \{L_1 + 1, \dots, L_1 + L_2\}$ such that
$$(b+1)\lambda_{m^*+1} + \sum_{t=1}^{m^*} \rho^{-(m^*-t)} \beta_t \;<\; \frac{(b+1)/4}{4(b+1)^2} \;=\; \frac{1}{16(b+1)}. \tag{4}$$

Since $r \ge L + 2$ and $m^* \le L$, we have $m^* + 1 \le r - 1$. Summing (1) over the suffix $t = m^* + 1, \dots, r$ gives
$$\sum_{t=m^*+1}^r c_t \;=\; b \lambda_{m^*+1} - \mu - \sum_{t=m^*+2}^r \lambda_t + \sum_{t=m^*+1}^r (\gamma_t - \beta_t).$$
By (3) and (4), its absolute value is strictly less than $\frac{1}{16(b+1)} + \frac{1}{4} < 1$. Because $\sum_{t=m^*+1}^r c_t \in \mathbb{Z}$, we obtain
$$\sum_{t=m^*+1}^r c_t \;=\; 0, \qquad\qquad \sum_{t=1}^{m^*} c_t \;=\; 0. \tag{5}$$

**Step 4 (Exponentially Weighted Prefix Potential $F(m)$ and Collapse of the Tail).**
Define $F(0) := 0$ and recursively $F(m) := \frac{b}{b+1} F(m-1) + c_m$ for $1 \le m \le r$. Writing $\lambda_{r+1} := \frac{\mu}{b+1}$, we claim by induction on $m \in \{1, \dots, r\}$ that
$$F(m) \;=\; \rho^{-(m-1)} \alpha + \sum_{t=1}^m \rho^{-(m-t)}(\gamma_t - \beta_t) - (b+1)\lambda_{m+1}. \tag{6}$$
Indeed, at $m = 1$, $F(1) = c_1 = \alpha + (\gamma_1 - \beta_1) - (b+1)\lambda_2$; for $m \ge 2$, substituting (1) and using $\frac{b}{b+1} \cdot (-(b+1)\lambda_m) + b \lambda_m = 0$ cancels $\lambda_m$ identically and yields (6).

For every $m \ge L_1 + 1$, we have $m - 1 \ge L_1 = (b+1)^2$, so Lemma 3.1(2) gives $\rho^{-(m-1)} < \frac{1}{8 b r_0}$. Dropping the nonpositive terms $-\beta_t$ and $-(b+1)\lambda_{m+1}$ in (6) and applying (3) yields
$$F(m) \;\le\; \rho^{-(m-1)} \alpha + \Gamma \;<\; \frac{1}{4} \cdot \frac{1}{8 b r_0} + \frac{1}{8 b r_0} \;=\; \frac{5}{32 b r_0} \qquad \forall\, m \in \{L_1 + 1, \dots, r\}. \tag{7}$$
In particular:
- At $m = r$: $b F(r) < \frac{5}{32 r_0} < \frac{1}{16}$, so $-b F(r) > -\frac{1}{16}$.
- At $m = m^*$: since $r_0 \ge 6(b+1)^2$ and $b \ge 30$, we have $\frac{5}{32 b r_0} < \frac{1}{16(b+1)}$, so $F(m^*) < \frac{1}{16(b+1)}$; simultaneously, (6) and (4) give $-F(m^*) \le (b+1)\lambda_{m^*+1} + \sum_{t=1}^{m^*} \rho^{-(m^*-t)} \beta_t < \frac{1}{16(b+1)}$. Thus $|F(m^*)| < \frac{1}{16(b+1)}$, and hence $b F(m^*) > -\frac{1}{16}$.

Summing the recurrence $F(m) = \frac{b}{b+1} F(m-1) + c_m$ over $m = m^* + 1, \dots, r$ and using $\sum_{m=m^*+1}^r c_m = 0$ from (5):
$$\sum_{m=m^*+1}^r F(m) \;=\; \frac{b}{b+1} \left(\sum_{m=m^*+1}^r F(m) + F(m^*) - F(r)\right) \;\implies\; \sum_{m=m^*+1}^r F(m) \;=\; b F(m^*) - b F(r). \tag{8}$$

Suppose now that $c_m \neq 0$ for some $m \in \{m^* + 1, \dots, r\}$, and let $k$ be the least such index. Then $c_{m^*+1} = \dots = c_{k-1} = 0$, so $F(k-1) = \rho^{-(k-1-m^*)} F(m^*)$, whence $|F(k-1)| \le |F(m^*)| < \frac{1}{16(b+1)}$. In $F(k) = \frac{b}{b+1} F(k-1) + c_k$:
- If $c_k \ge 1$, then $F(k) > 1 - \frac{1}{16(b+1)} > \frac{15}{16} > \frac{5}{32 b r_0}$, contradicting (7).
- Therefore $c_k \le -1$, so $F(k) < -1 + \frac{1}{16(b+1)} < -\frac{15}{16}$.

Using (7) ($\frac{5}{32 b r_0} < \frac{1}{4 r_0}$) on the remaining $r - m^* - 1 < r_0$ terms in (8) gives
$$-\frac{1}{8} \;=\; -\frac{1}{16} - \frac{1}{16} \;<\; b F(m^*) - b F(r) \;=\; F(k) + \sum_{\substack{m=m^*+1 \\ m \neq k}}^r F(m) \;<\; -\frac{15}{16} + r_0 \cdot \frac{1}{4 r_0} \;=\; -\frac{11}{16},$$
a contradiction. Therefore $c_m = 0$ for all $m \in \{m^* + 1, \dots, r\}$.

**Step 5 (Final Contradiction).**
Since $c_{m^*+1} = \dots = c_r = 0$ and $m^* \le L$, we have $u_1 = u_2 = \dots = u_{m^*}$, so by (5),
$$c \cdot u \;=\; \sum_{t=1}^{m^*} c_t u_t \;=\; u_1 \sum_{t=1}^{m^*} c_t \;=\; 0.$$
Because $u \in P$, $\mathrm{RHS} = \max_{x \in P} (c \cdot x) \ge c \cdot u = 0$. Since $0 \in \mathbb{Z}$, $\lfloor \mathrm{RHS} \rfloor \ge 0 = c \cdot u$, contradicting $c \cdot u > \lfloor \mathrm{RHS} \rfloor$. Thus $u \in P^{(1)}$. $\square$

### 4.3. Iterating Lemma 4.1 to Complete Theorem 1

For $j = 0, 1, \dots, T$, set $a_L^{(j)} := b - 1 - 8j$, $a_R^{(j)} := b + 4j$, $r_j := r_0 - j L$, $M_j := M_0 - j(8 b r_0 + 4)$, and $Q_j := U(a_L^{(j)}, a_R^{(j)}, b, M_j, r_j)$ (so $Q_0 = P_b$). For each $0 \le j \le T - 1$:
- $a_L^{(j)} \ge a_L^{(T-1)} = b - 1 - 8(T-1) \ge b + 7 - \frac{4}{5}b = \frac{b}{5} + 7 \ge 13 \ge 9$,
- $r_j \ge r_{T-1} = T(b+1)^2 + L \ge L + 2$,
- $M_j - (8 b r_0 + 4) = M_{j+1} \ge M_T = 2 b > \frac{7}{5} b \ge a_R^{(T)} \ge a_R^{(j)}$.

Thus Lemma 4.1 applies at every $j \in \{0, \dots, T-1\}$, yielding $\Phi_j(Q_{j+1}) \subseteq Q_j^{(1)}$. By backwards induction on $j = T, T-1, \dots, 0$ using Lemma 3.2 (since each $\Phi_j$ is an integral affine map) and monotonicity of $(\cdot)^{(1)}$, we obtain
$$(\Phi_0 \circ \Phi_1 \circ \dots \circ \Phi_{T-1})(Q_T) \;\subseteq\; Q_0^{(T)} \;=\; P_b^{(T)}.$$
Finally, $Q_T$ is nonempty: we have $a_L^{(T)} = b - 1 - 8 T \ge \frac{b}{5} - 1 \ge 5$, $a_R^{(T)} = b + 4 T \le \frac{7}{5} b < 2 b = M_T$, and $r_T = T(b+1)^2 \ge (b+1)^2$. By Lemma 3.1(4), $a_L^{(T)} \rho^{r_T - 1} > 5 \cdot 2 b = 10 b > a_R^{(T)}$. Hence the point $v_t := \min(a_R^{(T)}, a_L^{(T)} \rho^{t-1})$ ($1 \le t \le r_T$) satisfies $v_1 = a_L^{(T)}$, $v_{r_T} = a_R^{(T)}$, $0 \le v_t \le a_R^{(T)} \le M_T$, and $v_t \le \rho v_{t-1}$, so $v \in Q_T$. Therefore $P_b^{(T)} \neq \emptyset$, proving $\mathrm{rank}_{\mathrm{GC}}(P_b) \ge T + 1$. $\square$

---

## 5. Proof of Theorem 2 (0/1 Boolean Linear Inequality Systems $\tilde{P}_b \subseteq [0, 1]^N$)

Fix an integer $b \ge 40$, and set:
$$T := \left\lfloor \frac{b}{40} \right\rfloor \ge 1, \quad L_1 := (b+1)^2, \quad L_2 := 4(b+1)^2, \quad L := L_1 + L_2 = 5(b+1)^2,$$
$$r_0 := 6 T (b+1)^2, \qquad B := 32 b r_0, \qquad M_0 := T B + 2 b, \qquad N := r_0 M_0.$$
Recall that $\tilde{P}_b \subseteq [0, 1]^{r_0 M_0}$ is defined by $0 \le y_{t,j} \le 1$ ($t \in [r_0], j \in [M_0]$) together with the $r_0 + 1$ inequalities $x_1(y) \le b - 1$, $b x_t(y) - (b+1) x_{t-1}(y) \le 0$ ($2 \le t \le r_0$), and $-x_{r_0}(y) \le -b$, where $x_t(y) := \sum_{j=1}^{M_0} y_{t,j}$.

### 5.1. Caterpillar `Tree-CP` Refutation of $\tilde{P}_b$ (Part 1 of Theorem 2)

The exact same caterpillar derivation from §4.1, substituting $x_t(y) = \sum_{j=1}^{M_0} y_{t,j}$ verbatim:
- Axiom 1: $\sum_{j=1}^{M_0} y_{1,j} \le b - 1$.
- For $t = 2, \dots, r_0$: multiply $x_{t-1}(y) \le b - 1$ by $b + 1$, add the axiom $b x_t(y) - (b+1) x_{t-1}(y) \le 0$ to obtain $b x_t(y) \le b^2 - 1$, and divide by $b$ with floor to obtain $x_t(y) \le b - 1$ (since $b$ divides every coefficient $b$ of $y_{t,j}$!).
- Final step: add $x_{r_0}(y) \le b - 1$ and $-x_{r_0}(y) \le -b$ to derive $0 \le -1$.

This is a strictly tree-like `CP` refutation of $\tilde{P}_b$ of length **$4 r_0 - 1 = \Theta(b^3) = \Theta(N^{3/8})$** total tree nodes ($r_0 + 1$ axiom leaves and $3 r_0 - 2$ inference steps, of which $r_0 - 1$ are division steps), with every coefficient in $\{-(b+1), -b, -1, 0, 1, b, b+1\}$ (maximum magnitude $b + 1 = O(N^{1/8})$) and total bit-size $O(r_0 M_0 \log b) = O(N \log N)$. In particular, $\tilde{P}_b \cap \{0, 1\}^N = \emptyset$.

### 5.2. The Nested 0/1 Polytope Family $\tilde{K}_0 \supseteq \tilde{K}_1 \supseteq \dots \supseteq \tilde{K}_T$

Unlike $\mathbb{R}^{r_0}$, lifting via a fixed fractional buffer on $[0, 1]^{r_0 M_0}$ would trap a subpolytope inside a non-integral hyperplane; conversely, setting buffer variables to $0/1$ vertices permits subset cuts on $[0, 1]^{r_0 M_0}$ (which collapse Chvátal's 2D triangle to rank 2 under unary lifting). We overcome both obstacles simultaneously by taking the **permutation-symmetric convex hull** over all placements of $k B$ buffer coordinates of value $\frac{16}{B}$ in each layer, and choosing the buffer placement **adaptively after seeing the cut vector $C \in \mathbb{Z}^{r_0 M_0}$**!

For each $k \in \{0, 1, \dots, T\}$, define the layer-sum polytope $P_k \subseteq \mathbb{R}^{r_0}$ by:
$$P_k \;:=\; \left\{ u \in \mathbb{R}^{r_0} \;\middle|\; \begin{array}{ll}
u_t = u_{t+1} & (1 \le t \le k L), \\
u_{k L + 1} \le b - 1 - 16 k, & \\
b u_t - (b+1) u_{t-1} \le -16 k & (k L + 2 \le t \le r_0), \\
-u_{r_0} \le -(b + 16 k) &
\end{array} \right\}.$$
*(At $k = 0$, the equality list $1 \le t \le 0$ is vacuous, so $P_0$ is simply the layer-sum projection of $\tilde{P}_b$.)*

For each $k \in \{0, 1, \dots, T\}$, let $\mathcal{J}_k := \prod_{t=1}^{r_0} \binom{[M_0]}{k B}$ be the finite collection of tuples $J = (J_1, \dots, J_{r_0})$ of index subsets of size $|J_t| = k B$. For any $J \in \mathcal{J}_k$, define the compact rational polytope
$$\tilde{H}_k(J) \;:=\; \left\{ z \in [0, 1]^{r_0 M_0} \;\middle|\; x(z) \in P_k,\quad \forall t \in [r_0],\; \forall j \in J_t,\; z_{t,j} = \frac{16}{B} \right\},$$
and define
$$\tilde{K}_k \;:=\; \mathrm{conv}\!\left(\bigcup_{J \in \mathcal{J}_k} \tilde{H}_k(J)\right) \;\subseteq\; [0, 1]^{r_0 M_0}.$$
At $k = 0$, $\mathcal{J}_0 = \{(\emptyset, \dots, \emptyset)\}$ and $\tilde{K}_0 = \tilde{H}_0(\emptyset, \dots, \emptyset) = \tilde{P}_b$. Since $\mathcal{J}_k$ is finite and each $\tilde{H}_k(J)$ is a compact rational polytope in $[0, 1]^{r_0 M_0}$, every $\tilde{K}_k$ is a compact rational polytope.

> **Lemma 5.1 (Non-Emptiness of $\tilde{K}_T$).**
> $\tilde{K}_T \neq \emptyset$.

**Proof.**
Set $a_L^{(T)} := b - 1 - 32 T$ and $r_T := r_0 - T L = T(b+1)^2 \ge (b+1)^2$. Since $b \ge 40$ and $T = \lfloor b/40 \rfloor$, we have $a_L^{(T)} \ge b - 1 - \frac{4}{5} b = \frac{b}{5} - 1 \ge 7$. By Lemma 3.1(4), $a_L^{(T)} \rho^{r_T - 1} > 7 \cdot 2 b = 14 b > b$. Define $v_i := \min\bigl(b,\; a_L^{(T)} \rho^{i-1}\bigr) \in [0, b]$ for $1 \le i \le r_T$, and define $u \in \mathbb{R}^{r_0}$ by
$$u_t \;:=\; 16 T + v_1 \quad (1 \le t \le T L + 1), \qquad u_{T L + i} \;:=\; 16 T + v_i \quad (1 \le i \le r_T).$$
Then $u_1 = \dots = u_{T L + 1} = 16 T + a_L^{(T)} = b - 1 - 16 T$, $u_{r_0} = 16 T + b$, and for $T L + 2 \le t \le r_0$,
$$b u_t - (b+1) u_{t-1} \;=\; -16 T + \bigl(b v_{t - T L} - (b+1) v_{t - T L - 1}\bigr) \;\le\; -16 T.$$
Thus $u \in P_T$. Pick $J_t := \{1, \dots, T B\} \subseteq [M_0]$ for every $t \in [r_0]$; note $M_0 - T B = 2 b$. Define $y \in [0, 1]^{r_0 M_0}$ by setting $y_{t,j} := \frac{16}{B} \in (0, 1)$ for $j \in J_t$ and $y_{t,j} := \frac{u_t - 16 T}{2 b} = \frac{v_{\max(1, t - T L)}}{2 b} \in [0, \frac{1}{2}] \subseteq [0, 1]$ for $j \notin J_t$. Then $\sum_{j=1}^{M_0} y_{t,j} = T B \cdot \frac{16}{B} + 2 b \cdot \frac{u_t - 16 T}{2 b} = u_t$ for all $t$, so $y \in \tilde{H}_T(J) \subseteq \tilde{K}_T$. $\square$

### 5.3. The One-Round 0/1 Containment Theorem ($\tilde{K}_{k+1} \subseteq \tilde{K}_k^{(1)}$)

> **Lemma 5.2 (One-Round 0/1 Containment).**
> For every $k \in \{0, 1, \dots, T - 1\}$, $\tilde{K}_{k+1} \subseteq \tilde{K}_k^{(1)}$.

**Proof.**
Since $\tilde{K}_k^{(1)}$ is convex, it suffices to prove that every generator $y \in \tilde{H}_{k+1}(J^{(k+1)})$ (for any $J^{(k+1)} \in \mathcal{J}_{k+1}$) lies in $\tilde{K}_k^{(1)}$. Fix such $J^{(k+1)}$ and $y \in \tilde{H}_{k+1}(J^{(k+1)})$, and set $u := x(y) \in P_{k+1}$ and $s_0 := k L$.

**Step 1 (Feasibility and Slacks of $y$ in $\tilde{H}_k(J)$ for Every Sub-Choice $J \subseteq J^{(k+1)}$).**
Note first that for every $t \in [r_0]$, since $y_{t,j} = \frac{16}{B}$ on $J_t^{(k+1)}$ (of size $(k+1) B$) and $y_{t,j} \ge 0$ elsewhere, we automatically have
$$u_t \;=\; \sum_{j=1}^{M_0} y_{t,j} \;\ge\; (k+1) B \cdot \frac{16}{B} \;=\; 16(k+1). \tag{9}$$
Now check that $u \in P_k$ with slack at least $16$ on every inequality of $P_k$:
- Equalities: $u_1 = \dots = u_{(k+1)L + 1}$ implies $u_1 = \dots = u_{s_0 + 1}$.
- Start bound: $s_\alpha := (b - 1 - 16 k) - u_{s_0 + 1} = (b - 1 - 16 k) - u_{(k+1)L + 1} \ge 16$.
- Chain bounds $s_{\lambda, t} := -16 k - (b u_t - (b+1) u_{t-1})$ for $s_0 + 2 \le t \le r_0$:
  - If $s_0 + 2 \le t \le (k+1) L + 1$, then $u_t = u_{t-1} \ge 16(k+1)$ by (9), so $s_{\lambda, t} = u_t - 16 k \ge 16$.
  - If $(k+1) L + 2 \le t \le r_0$, then $b u_t - (b+1) u_{t-1} \le -16(k+1)$, so $s_{\lambda, t} \ge 16$.
- End bound: $s_\mu := u_{r_0} - (b + 16 k) \ge (b + 16(k+1)) - (b + 16 k) = 16$.

Therefore, for **any** choice of tuple $J = (J_1, \dots, J_{r_0}) \in \mathcal{J}_k$ satisfying $J_t \subseteq J_t^{(k+1)}$ for all $t \in [r_0]$, we have $y \in \tilde{H}_k(J) \subseteq \tilde{K}_k$. For any such $J$, denote the fresh free-buffer block in layer $t$ by $J_t^{\mathrm{new}} := J_t^{(k+1)} \setminus J_t$ (so $|J_t^{\mathrm{new}}| = B$, and $y_{t,j} = \frac{16}{B}$ for all $j \in J_t^{\mathrm{new}}$).

**Step 2 (Dual Structure on $\tilde{H}_k(J)$ for a Putative Violating `GC` Cut).**
Suppose for contradiction that $y \notin \tilde{K}_k^{(1)}$. Then there exists $C = (C_{t,j}) \in \mathbb{Z}^{r_0 M_0}$ such that
$$C \cdot y \;>\; \left\lfloor \max_{z \in \tilde{K}_k} (C \cdot z) \right\rfloor.$$
Hence $\max_{z \in \tilde{K}_k} (C \cdot z) - C \cdot y < 1$. For **any** choice of $J \in \mathcal{J}_k$ with $J_t \subseteq J_t^{(k+1)}$ ($\forall t$), since $y \in \tilde{H}_k(J) \subseteq \tilde{K}_k$, the optimal value $\mathrm{RHS}_{\tilde{H}} := \max_{z \in \tilde{H}_k(J)} (C \cdot z)$ satisfies
$$0 \;\le\; \mathrm{RHS}_{\tilde{H}} - C \cdot y \;\le\; \max_{z \in \tilde{K}_k} (C \cdot z) - C \cdot y \;<\; 1.$$
By strong LP duality for $\max \{C \cdot z \mid z \in \tilde{H}_k(J)\}$, there exist dual multipliers $\alpha, \mu \ge 0$, $\lambda_t \ge 0$ ($s_0 + 2 \le t \le r_0$), $\psi_t \in \mathbb{R}$ ($1 \le t \le s_0$, for $x_t(z) - x_{t+1}(z) = 0$), $\beta_{t,j}, \gamma_{t,j} \ge 0$ ($t \in [r_0], j \notin J_t$, for $-z_{t,j} \le 0$ and $z_{t,j} \le 1$), and $\phi_{t,j} \in \mathbb{R}$ ($t \in [r_0], j \in J_t$, for $z_{t,j} = \frac{16}{B}$) such that:
- Defining layer weights $w_1 := \psi_1$, $w_t := \psi_t - \psi_{t-1}$ ($2 \le t \le s_0$), $w_{s_0 + 1} := -\psi_{s_0} + \alpha - (b+1)\lambda_{s_0 + 2}$ (at $k = 0$, $s_0 = 0$ and $w_1 := \alpha - (b+1)\lambda_2$), $w_t := b \lambda_t - (b+1)\lambda_{t+1}$ ($s_0 + 2 \le t \le r_0 - 1$), and $w_{r_0} := b \lambda_{r_0} - \mu$:
  $$C_{t,j} \;=\; w_t + \gamma_{t,j} - \beta_{t,j} \qquad \forall\, t \in [r_0],\; \forall\, j \notin J_t. \tag{10}$$
- Since the equality constraints $x_t(z) = x_{t+1}(z)$ ($t \le s_0$) and $z_{t,j} = \frac{16}{B}$ ($j \in J_t$) have zero slack at $y \in \tilde{H}_k(J)$, the exact LP duality identity at $y$ is:
  $$\alpha s_\alpha + \mu s_\mu + \sum_{t=s_0+2}^{r_0} \lambda_t s_{\lambda, t} + \sum_{t=1}^{r_0} \sum_{j \notin J_t} \bigl(y_{t,j} \beta_{t,j} + (1 - y_{t,j})\gamma_{t,j}\bigr) \;=\; \mathrm{RHS}_{\tilde{H}} - C \cdot y \;<\; 1. \tag{11}$$

For each $t \in [r_0]$, define the rounded integer layer coefficient
$$c_t \;:=\; \left\lfloor w_t + \frac{1}{2} \right\rfloor \;\in\; \mathbb{Z},$$
and write $c_t - w_t = \eta_t^+ - \eta_t^-$ where $\eta_t^+ := \max(0, c_t - w_t) \in [0, \frac{1}{2}]$ and $\eta_t^- := \max(0, w_t - c_t) \in [0, \frac{1}{2}]$. Denote the fresh-buffer slack of layer $t$ by
$$\mathrm{Slack}_t^{\mathrm{new}} \;:=\; \sum_{j \in J_t^{\mathrm{new}}} \left(\frac{16}{B}\beta_{t,j} + \left(1 - \frac{16}{B}\right)\gamma_{t,j}\right).$$
Observe that $B = 32 b r_0 \ge 128$, so $1 - \frac{16}{B} \ge \frac{7}{8}$. From (10) and (11), we derive four consequences valid for **every** choice of $J \subseteq J^{(k+1)}$:
1. **Few indices $> c_t$ in $J_t^{\mathrm{new}}$:** Every $j \in J_t^{\mathrm{new}}$ with $C_{t,j} \ge c_t + 1$ has $\gamma_{t,j} \ge C_{t,j} - w_t \ge 1 - \frac{1}{2} = \frac{1}{2}$, contributing at least $\frac{7}{8} \cdot \frac{1}{2} = \frac{7}{16} > \frac{1}{3}$ to $\mathrm{Slack}_t^{\mathrm{new}} < 1$. Thus **at most $2$** indices $j \in J_t^{\mathrm{new}}$ satisfy $C_{t,j} > c_t$.
2. **Few indices $< c_t$ in $J_t^{\mathrm{new}}$:** Every $j \in J_t^{\mathrm{new}}$ with $C_{t,j} \le c_t - 1$ has $\beta_{t,j} \ge w_t - C_{t,j} \ge 1 - \frac{1}{2} = \frac{1}{2}$, contributing at least $\frac{16}{B} \cdot \frac{1}{2} = \frac{8}{B}$ to $\mathrm{Slack}_t^{\mathrm{new}} < 1$. Thus **strictly fewer than $\frac{B}{8}$** indices $j \in J_t^{\mathrm{new}}$ satisfy $C_{t,j} < c_t$.
   Combining (1) and (2), **at least $\frac{7}{8} B - 2$** indices in $J_t^{\mathrm{new}}$ satisfy $C_{t,j} = c_t$.
3. **Sharp upper bound on $\sum_t \eta_t^+$:** Whenever $\eta_t^+ > 0$, by (2) at least $\frac{7}{8} B$ indices $j \in J_t^{\mathrm{new}}$ satisfy $C_{t,j} \ge c_t$, and each such index has $\gamma_{t,j} \ge C_{t,j} - w_t \ge \eta_t^+$. Hence
   $$\mathrm{Slack}_t^{\mathrm{new}} \;\ge\; \frac{7}{8} B \cdot \frac{7}{8} \eta_t^+ \;=\; \frac{49}{64} B \eta_t^+ \;>\; \frac{B}{2} \eta_t^+ \;=\; 16 b r_0 \, \eta_t^+.$$
   Summing over $t \in [r_0]$ using $\sum_{t=1}^{r_0} \mathrm{Slack}_t^{\mathrm{new}} < 1$ gives $\sum_{t=1}^{r_0} \eta_t^+ < \frac{1}{16 b r_0}$.
4. **Upper bound on $\sum_t \eta_t^-$:** Whenever $\eta_t^- > 0$, every $j \in J_t^{\mathrm{new}}$ with $C_{t,j} \le c_t$ has $\beta_{t,j} \ge \eta_t^-$ (contributing at least $\frac{16}{B} \eta_t^-$), while every $j \in J_t^{\mathrm{new}}$ with $C_{t,j} \ge c_t + 1$ has $\gamma_{t,j} \ge \frac{1}{2} \ge \eta_t^-$ (contributing at least $\frac{7}{8} \eta_t^- > \frac{16}{B} \eta_t^-$). Summing over all $B$ indices in $J_t^{\mathrm{new}}$ gives $\mathrm{Slack}_t^{\mathrm{new}} \ge 16 \eta_t^-$, and hence $\sum_{t=1}^{r_0} \eta_t^- < \frac{1}{16}$.

**Step 3 (Adaptive Choice of $J \subseteq J^{(k+1)}$ So That $C_{t,j} = c_t$ on Every Frozen Index $j \in J_t$).**
When $k = 0$, the unique choice $J_t := \emptyset \in \binom{[M_0]}{0}$ (with $J_t^{\mathrm{new}} = J_t^{(1)}$ of size $B$) satisfies (12) below vacuously, and we proceed directly to Step 4. Assume now $k \ge 1$. For each layer $t \in [r_0]$, let $m_t \in \mathbb{Z}$ be a most-frequent value (mode) of the multiset $\{C_{t,j} \mid j \in J_t^{(k+1)}\}$ (which has size $(k+1) B$). We claim that **strictly fewer than $\frac{B}{2}$** indices $j \in J_t^{(k+1)}$ satisfy $C_{t,j} \neq m_t$.

Suppose for contradiction that some layer $t_0 \in [r_0]$ has at least $\frac{B}{2}$ indices in $J_{t_0}^{(k+1)}$ with $C_{t_0, j} \neq m_{t_0}$. Construct a subset $J_{t_0}^{\mathrm{new}} \subseteq J_{t_0}^{(k+1)}$ of size $B$ as follows:
- If $m_{t_0}$ appears at least $\frac{B}{2}$ times in $J_{t_0}^{(k+1)}$, put $\lfloor B/2 \rfloor$ indices with $C_{t_0, j} = m_{t_0}$ and $\lceil B/2 \rceil$ indices with $C_{t_0, j} \neq m_{t_0}$ into $J_{t_0}^{\mathrm{new}}$.
- If $m_{t_0}$ appears fewer than $\frac{B}{2}$ times in $J_{t_0}^{(k+1)}$, then every integer value appears fewer than $\frac{B}{2}$ times in $J_{t_0}^{(k+1)}$; pick any $J_{t_0}^{\mathrm{new}} \subseteq J_{t_0}^{(k+1)}$ of size $B$.

For every $t \neq t_0$, pick any $J_t^{\mathrm{new}} \subseteq J_t^{(k+1)}$ of size $B$, and set $J_t := J_t^{(k+1)} \setminus J_t^{\mathrm{new}} \in \binom{[M_0]}{k B}$. By Step 2(1)–(2) applied to $\tilde{H}_k(J)$, at least $\frac{7}{8} B - 2$ indices in $J_{t_0}^{\mathrm{new}}$ must equal the single integer $c_{t_0}$. Since $B \ge 128$, $\frac{7}{8} B - 2 > \lceil B/2 \rceil$. In the first subcase, neither $c_{t_0} = m_{t_0}$ (at most $\lfloor B/2 \rfloor$ indices) nor $c_{t_0} \neq m_{t_0}$ (at most $\lceil B/2 \rceil$ indices) can occur $\ge \frac{7}{8} B - 2$ times; in the second subcase, no integer occurs $\ge \frac{B}{2}$ times at all. Contradiction!

Therefore, for **every** layer $t \in [r_0]$, at least $(k+1) B - \frac{B}{2} = (k + \frac{1}{2}) B > k B$ indices in $J_t^{(k+1)}$ satisfy $C_{t,j} = m_t$. We now fix $J = (J_1, \dots, J_{r_0}) \in \mathcal{J}_k$ by choosing, for each $t \in [r_0]$, any subset $J_t \subseteq \{j \in J_t^{(k+1)} \mid C_{t,j} = m_t\}$ of size $k B$, and let $(\alpha, \mu, \lambda, \psi, \beta, \gamma, \phi)$ and $(c_1, \dots, c_{r_0})$ be the resulting dual solution and rounded layer coefficients on $\tilde{H}_k(J)$. Because $J_t^{\mathrm{new}} = J_t^{(k+1)} \setminus J_t$ still contains strictly more than $\frac{B}{2}$ indices with $C_{t,j} = m_t$, while at least $\frac{7}{8} B - 2 > \frac{B}{2}$ indices in $J_t^{\mathrm{new}}$ satisfy $C_{t,j} = c_t$, the two subsets intersect and hence **$c_t = m_t$ for every $t \in [r_0]$**. Consequently:
$$D_{t,j} \;:=\; C_{t,j} - c_t \;=\; 0 \qquad \forall\, t \in [r_0],\; \forall\, j \in J_t. \tag{12}$$

**Step 4 (Collapse of the Layer Coefficients: $\sum_{t=1}^{r_0} c_t u_t = 0$).**
From (11) and the slack lower bounds $s_\alpha, s_\mu, s_{\lambda, t} \ge 16$ from Step 1, we have
$$\alpha + \mu + \sum_{t=s_0+2}^{r_0} \lambda_t \;<\; \frac{1}{16}, \qquad \sum_{t=1}^{r_0} \eta_t^+ \;<\; \frac{1}{16 b r_0}, \qquad \sum_{t=1}^{r_0} \eta_t^- \;<\; \frac{1}{16}. \tag{13}$$
Collapse the first $s_0 + 1$ layers into index $i = 1$ of a chain of length $r_k := r_0 - s_0 = r_0 - k L \ge r_T + L \ge (b+1)^2 + L$, setting:
$$\tilde{c}_1 := \sum_{t=1}^{s_0+1} c_t \in \mathbb{Z}, \qquad \tilde{w}_1 := \sum_{t=1}^{s_0+1} w_t = \alpha - (b+1)\lambda_{s_0+2}, \qquad \tilde{\eta}_1^+ := \sum_{t=1}^{s_0+1} \eta_t^+, \qquad \tilde{\eta}_1^- := \sum_{t=1}^{s_0+1} \eta_t^-.$$
Notice that the equality multipliers $\psi_1, \dots, \psi_{s_0}$ telescope to $0$ in $\tilde{w}_1$, and $\tilde{c}_1 - \tilde{w}_1 = \tilde{\eta}_1^+ - \tilde{\eta}_1^-$. For $2 \le i \le r_k$, write $\tilde{c}_i := c_{s_0 + i}$, $\tilde{\eta}_i^+ := \eta_{s_0 + i}^+$, $\tilde{\eta}_i^- := \eta_{s_0 + i}^-$, and $\tilde{\lambda}_i := \lambda_{s_0 + i}$ (with $\tilde{\lambda}_{r_k + 1} := \frac{\mu}{b+1}$). Then:
$$\tilde{c}_1 = \alpha - (b+1)\tilde{\lambda}_2 + \tilde{\eta}_1^+ - \tilde{\eta}_1^-, \qquad \tilde{c}_i = b\tilde{\lambda}_i - (b+1)\tilde{\lambda}_{i+1} + \tilde{\eta}_i^+ - \tilde{\eta}_i^- \quad (2 \le i \le r_k). \tag{14}$$
Summing (14) over $i = 1, \dots, r_k$ gives $\sum_{i=1}^{r_k} \tilde{c}_i = \alpha - \mu - \sum_{i=2}^{r_k} \tilde{\lambda}_i + \sum_{i=1}^{r_k} (\tilde{\eta}_i^+ - \tilde{\eta}_i^-)$; by (13) its absolute value is $< \frac{1}{16} + \frac{1}{16 b r_0} + \frac{1}{16} < 1$, so $\sum_{i=1}^{r_k} \tilde{c}_i = 0$.

Now apply the pigeonhole principle over the window $i \in \{L_1 + 1, \dots, L_1 + L_2\}$ (size $L_2 = 4(b+1)^2$):
$$\sum_{i=L_1+1}^{L_1+L_2} \left((b+1)\tilde{\lambda}_{i+1} + \sum_{q=1}^i \rho^{-(i-q)} \tilde{\eta}_q^-\right) \;\le\; (b+1)\left(\sum_{i=2}^{r_k} \tilde{\lambda}_i + \sum_{q=1}^{r_k} \tilde{\eta}_q^-\right) \;<\; \frac{b+1}{8}.$$
Hence there exists $i^* \in \{L_1 + 1, \dots, L_1 + L_2\}$ such that
$$(b+1)\tilde{\lambda}_{i^*+1} + \sum_{q=1}^{i^*} \rho^{-(i^*-q)} \tilde{\eta}_q^- \;<\; \frac{(b+1)/8}{4(b+1)^2} \;=\; \frac{1}{32(b+1)}. \tag{15}$$
Summing (14) over $i = i^* + 1, \dots, r_k$ (nonempty since $r_k \ge L + (b+1)^2$) yields $|\sum_{i=i^*+1}^{r_k} \tilde{c}_i| < \frac{1}{32(b+1)} + \frac{1}{16} + \frac{1}{16 b r_0} + \frac{1}{16} < 1$, hence
$$\sum_{i=i^*+1}^{r_k} \tilde{c}_i \;=\; 0, \qquad\qquad \sum_{i=1}^{i^*} \tilde{c}_i \;=\; \sum_{t=1}^{s_0 + i^*} c_t \;=\; 0. \tag{16}$$

Define $F(0) := 0$ and $F(i) := \frac{b}{b+1} F(i-1) + \tilde{c}_i$ ($1 \le i \le r_k$). Just as in Lemma 4.1 Step 4, induction on $i$ using (14) yields
$$F(i) \;=\; \rho^{-(i-1)} \alpha + \sum_{q=1}^i \rho^{-(i-q)}(\tilde{\eta}_q^+ - \tilde{\eta}_q^-) - (b+1)\tilde{\lambda}_{i+1} \qquad (1 \le i \le r_k). \tag{17}$$
For every $i \in \{L_1 + 1, \dots, r_k\}$, Lemma 3.1(3) gives $\rho^{-(i-1)} \le \rho^{-L_1} < \frac{1}{8 b r_0}$, so by (13),
$$F(i) \;\le\; \rho^{-(i-1)} \alpha + \sum_{q=1}^{r_k} \tilde{\eta}_q^+ \;<\; \frac{1}{16} \cdot \frac{1}{8 b r_0} + \frac{1}{16 b r_0} \;<\; \frac{1}{8 b r_0}. \tag{18}$$
At $i = r_k$, $b F(r_k) < \frac{1}{8 r_0} < \frac{1}{16}$, so $-b F(r_k) > -\frac{1}{16}$. At $i = i^*$, since $r_0 \ge 6(b+1)^2$ gives $\frac{1}{8 b r_0} < \frac{1}{32(b+1)}$, combining (18) and (15) yields $|F(i^*)| < \frac{1}{32(b+1)}$ and thus $b F(i^*) > -\frac{1}{32}$.

Summing $F(i) = \frac{b}{b+1} F(i-1) + \tilde{c}_i$ from $i^* + 1$ to $r_k$ using (16) gives $\sum_{i=i^*+1}^{r_k} F(i) = b F(i^*) - b F(r_k)$. If some $\tilde{c}_i \neq 0$ for $i \in \{i^*+1, \dots, r_k\}$, let $i_0$ be the least such index; then $|F(i_0 - 1)| \le |F(i^*)| < \frac{1}{32(b+1)}$. If $\tilde{c}_{i_0} \ge 1$, then $F(i_0) > \frac{31}{32} > \frac{1}{8 b r_0}$, contradicting (18). Hence $\tilde{c}_{i_0} \le -1$, giving $F(i_0) < -\frac{31}{32}$. Bounding the remaining $< r_0$ terms by (18) ($\frac{1}{8 b r_0} < \frac{1}{8 r_0}$) yields
$$-\frac{3}{32} \;=\; -\frac{1}{32} - \frac{1}{16} \;<\; b F(i^*) - b F(r_k) \;=\; \sum_{i=i^*+1}^{r_k} F(i) \;<\; -\frac{31}{32} + r_0 \cdot \frac{1}{8 r_0} \;=\; -\frac{27}{32},$$
a contradiction! Thus $c_t = 0$ for all $t > s_0 + i^*$. Because $s_0 + i^* \le k L + L = (k+1) L$, we have $u_1 = u_2 = \dots = u_{s_0 + i^*}$, so by (16),
$$\sum_{t=1}^{r_0} c_t u_t \;=\; u_1 \sum_{t=1}^{s_0 + i^*} c_t \;=\; 0. \tag{19}$$

**Step 5 (Constructing a Witness $y^* \in \tilde{H}_k(J) \subseteq \tilde{K}_k$ with $C \cdot y^* = D^+ \in \mathbb{Z}_{\ge 0}$).**
For each layer $t \in [r_0]$, partition the non-frozen indices $[M_0] \setminus J_t$ into:
$$P_t := \{j \notin J_t \mid D_{t,j} > 0\}, \qquad N_t := \{j \notin J_t \mid D_{t,j} < 0\}, \qquad Z_t := \{j \notin J_t \mid D_{t,j} = 0\},$$
and define the nonnegative integer
$$D^+ \;:=\; \sum_{t=1}^{r_0} \sum_{j \in P_t} D_{t,j} \;\in\; \mathbb{Z}_{\ge 0}.$$
Because $D_{t,j} = 0$ on $J_t$ (by (12)) and $y_{t,j} \in [0, 1]$ everywhere, (19) gives
$$C \cdot y \;=\; \sum_{t=1}^{r_0} c_t u_t + \sum_{t=1}^{r_0} \sum_{j \notin J_t} D_{t,j} y_{t,j} \;\le\; 0 + \sum_{t=1}^{r_0} \sum_{j \in P_t} D_{t,j} \cdot 1 \;=\; D^+. \tag{20}$$

We now construct $y^* \in \tilde{H}_k(J)$ with $C \cdot y^* = D^+$. For each $t \in [r_0]$:
- Every $j \in P_t$ has $C_{t,j} \ge c_t + 1$, hence $\gamma_{t,j} \ge \frac{1}{2}$, so by (11),
  $$\Delta_t^+ \;:=\; \sum_{j \in P_t} (1 - y_{t,j}) \;\le\; 2 \sum_{j \in P_t} (1 - y_{t,j})\gamma_{t,j} \;<\; 2.$$
- Every $j \in N_t$ has $C_{t,j} \le c_t - 1$, hence $\beta_{t,j} \ge \frac{1}{2}$, so by (11),
  $$\Delta_t^- \;:=\; \sum_{j \in N_t} y_{t,j} \;\le\; 2 \sum_{j \in N_t} y_{t,j}\beta_{t,j} \;<\; 2.$$
- Let $Z_t^{\mathrm{new}} := Z_t \cap J_t^{\mathrm{new}}$ be the fresh-buffer indices with $D_{t,j} = 0$. By Step 2(1)–(2),
  $$|Z_t^{\mathrm{new}}| \;\ge\; B - 2 - \frac{B}{8} \;=\; \frac{7}{8} B - 2 \;>\; 100.$$
  Their current sum in $y$ is $S_t^{\mathrm{free}} := |Z_t^{\mathrm{new}}| \cdot \frac{16}{B} \in \bigl[14 - \frac{32}{B},\; 16\bigr] \subseteq [13, 16]$.
  Set $S_t^{\mathrm{target}} := S_t^{\mathrm{free}} - \Delta_t^+ + \Delta_t^-$. Then
  $$11 \;=\; 13 - 2 \;<\; S_t^{\mathrm{target}} \;<\; 16 + 2 \;=\; 18 \;<\; 100 \;<\; |Z_t^{\mathrm{new}}|,$$
  so $\tau_t := S_t^{\mathrm{target}} / |Z_t^{\mathrm{new}}| \in (0, 1)$.

Define $y^* \in [0, 1]^{r_0 M_0}$ coordinatewise for each $t \in [r_0]$ by:
$$y^*_{t,j} \;:=\; \begin{cases}
\frac{16}{B} & \text{if } j \in J_t, \\
1 & \text{if } j \in P_t, \\
0 & \text{if } j \in N_t, \\
\tau_t & \text{if } j \in Z_t^{\mathrm{new}}, \\
y_{t,j} & \text{if } j \in Z_t \setminus Z_t^{\mathrm{new}}.
\end{cases}$$
Clearly $y^* \in [0, 1]^{r_0 M_0}$, $y^*_{t,j} = \frac{16}{B}$ for all $j \in J_t$, and for every $t \in [r_0]$,
$$\sum_{j=1}^{M_0} (y^*_{t,j} - y_{t,j}) \;=\; \Delta_t^+ - \Delta_t^- + \bigl(S_t^{\mathrm{target}} - S_t^{\mathrm{free}}\bigr) \;=\; 0,$$
so $x(y^*) = x(y) = u \in P_{k+1} \subseteq P_k$. Thus $y^* \in \tilde{H}_k(J) \subseteq \tilde{K}_k$. Finally, using (12) and (19),
$$\max_{z \in \tilde{K}_k} (C \cdot z) \;\ge\; C \cdot y^* \;=\; \sum_{t=1}^{r_0} c_t u_t + \sum_{t=1}^{r_0} \sum_{j \in P_t} D_{t,j} \cdot 1 \;=\; D^+.$$
Since $D^+ \in \mathbb{Z}_{\ge 0}$, taking floors and combining with (20) yields
$$\left\lfloor \max_{z \in \tilde{K}_k} (C \cdot z) \right\rfloor \;\ge\; D^+ \;\ge\; C \cdot y,$$
contradicting $C \cdot y > \lfloor \max_{z \in \tilde{K}_k} (C \cdot z) \rfloor$. Therefore $y \in \tilde{K}_k^{(1)}$, completing the proof of Lemma 5.2. $\square$

### 5.4. Completing Theorem 2

By Lemma 5.2 and monotonicity of the Chvátal closure operator,
$$\tilde{K}_T \;\subseteq\; \tilde{K}_{T-1}^{(1)} \;\subseteq\; \tilde{K}_{T-2}^{(2)} \;\subseteq\; \dots \;\subseteq\; \tilde{K}_0^{(T)} \;=\; \tilde{P}_b^{(T)}.$$
By Lemma 5.1, $\tilde{K}_T \neq \emptyset$, so $\tilde{P}_b^{(T)} \neq \emptyset$. Therefore $\mathrm{rank}_{\mathrm{GC}}(\tilde{P}_b) \ge T + 1 = \lfloor b/40 \rfloor + 1 = \Omega(b) = \Omega(N^{1/8}) = \Omega\bigl((\text{Tree-CP length})^{1/3}\bigr)$. $\square$
