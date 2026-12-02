# Counterexample Refuting Conjecture `algorithmic-method-small-field-prg-r1`

- **Target:** `algorithmic-method-small-field-prg-r1` (*Linear-in-Degree Equidistribution of Indecomposable Polynomials Over Finite Fields*)
- **Primary Source:** `https://github.com/kolinhuang0427/open-conjectures/blob/f66964a8e30a7f1e047bccae3f990a79461a8e21/conjectures/algorithmic-method-small-field-prg-r1/CONJECTURE.md` (commit `f66964a8e30a7f1e047bccae3f990a79461a8e21`, sections *Formal Definitions* and *Main Conjecture Statement*; also archived locally in [TARGET.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/TARGET.md))
- **Status Label:** **counterexample, verified by exact computation** (for concrete witnesses $q = 17^6, 2^{30}$) and **written proof, internally audited** (for the infinite all-characteristic / all-$n \ge 2$ family); internal audit is not peer review.
- **Author:** `@attack-1` (incorporating Gate 1 receipt [novelty-gate1.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/notes/novelty-gate1.md), screening [scout-1.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/notes/scout-1.md), and triage construction `#715`)
- **Exact Zero-Float Verifier:** [verify.py](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/verify.py) — run `.venv/bin/python targets/algorithmic-method-small-field-prg-r1/verify.py` (prints `PASS`, exit `0`, AST-audited `0` float literals, `0` `float` references, `0` `math` imports).

---

## 1. Exact Verbatim Statement and Definitions from Primary Source

Quoted verbatim from `CONJECTURE.md` (commit `f66964a8e30a7f1e047bccae3f990a79461a8e21`):

> ## Formal Definitions
>
> Let $q = p^r$ ($p$ prime, $r \ge 1$) be a prime power, let $\mathbb{F}_q$ denote the finite field of order $q$, and let $n \ge 1$ and $d \ge 1$ be integers.
>
> 1. **Polynomial ring and total degree:**
>    Let $\mathbb{F}_q[x_1, \dots, x_n]$ denote the ring of formal polynomials in $n$ indeterminates over $\mathbb{F}_q$. For a nonzero polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$, its *total degree* $\deg(f)$ is the maximum sum of exponents $i_1 + \dots + i_n$ over all monomials $x_1^{i_1} \cdots x_n^{i_n}$ appearing in $f$ with nonzero coefficient.
>
> 2. **Indecomposable polynomials (`arXiv:2602.10030v2`, `Definition 2.7`):**
>    A non-constant polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$ is said to be *decomposable over $\mathbb{F}_q$* if there exist a polynomial $h \in \mathbb{F}_q[x_1, \dots, x_n]$ and a univariate polynomial $g \in \mathbb{F}_q[z]$ with $\deg(g) \ge 2$ such that $f = g \circ h$ (as formal polynomials in $\mathbb{F}_q[x_1, \dots, x_n]$). Otherwise, $f$ is said to be *indecomposable over $\mathbb{F}_q$*.
>
>    *(Equivalent characterizations from [`arXiv:2602.10030v2`](https://arxiv.org/abs/2602.10030): by `Lemma 2.8` — citing Bodin–Dèbes–Najib 2009 `Theorem 4.2` for $n \ge 2$ — $f$ is indecomposable over $\mathbb{F}_q$ iff $f$ is indecomposable over $\overline{\mathbb{F}_q}$; by `Lemma 2.9` — citing Chèze–Najib 2010 `Lemma 7` — $f$ is indecomposable over $\overline{\mathbb{F}_q}$ iff $f(\mathbf{x}) - t$ is irreducible in $\overline{\mathbb{F}_q(t)}[\mathbf{x}]$, where $t$ is a new formal indeterminate. For $n = 1$, every univariate polynomial of degree $\ge 2$ is decomposable over both $\mathbb{F}_q$ and $\overline{\mathbb{F}_q}$ via $h(x) = x$ and $g = f$, so only degree-$1$ univariate polynomials $a x + b$ ($a \neq 0$) are indecomposable.)*
>
> 3. **Output distribution and total variation distance:**
>    Let $\mathbf{U}_{\mathbb{F}_q^n}$ and $\mathbf{U}_{\mathbb{F}_q}$ denote the uniform distributions on $\mathbb{F}_q^n$ and $\mathbb{F}_q$, respectively. For any $f \in \mathbb{F}_q[x_1, \dots, x_n]$ and $\alpha \in \mathbb{F}_q$, let $N_\alpha(f) := \bigl|\{\mathbf{x} \in \mathbb{F}_q^n : f(\mathbf{x}) = \alpha\}\bigr|$. The *total variation distance* (statistical distance) between $f(\mathbf{U}_{\mathbb{F}_q^n})$ and $\mathbf{U}_{\mathbb{F}_q}$ is
>    $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_q^n}),\; \mathbf{U}_{\mathbb{F}_q}\right) \;:=\; \frac{1}{2} \sum_{\alpha \in \mathbb{F}_q} \left|\Pr_{\mathbf{x} \sim \mathbf{U}_{\mathbb{F}_q^n}}\bigl[f(\mathbf{x}) = \alpha\bigr] - \frac{1}{q}\right| \;=\; \frac{1}{2 q^n} \sum_{\alpha \in \mathbb{F}_q} \bigl|N_\alpha(f) - q^{n-1}\bigr|.$$
>
> ## Main Conjecture Statement
>
> > **Conjecture (`algorithmic-method-small-field-prg-r1`)**
> >
> > For every prime power $q$, every integer $n \ge 1$, every integer $d \ge 1$, and every polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$ of total degree at most $d$ that is indecomposable over $\mathbb{F}_q$,
> > $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_q^n}),\; \mathbf{U}_{\mathbb{F}_q}\right) \;\le\; \frac{4 \, d}{\sqrt{q}}.$$

---

## 2. Explicit Counterexample and Stronger Asymptotic Refutation

The conjecture is **FALSE** — in **every characteristic** (both odd primes $p \ge 3$ and characteristic $p = 2$) and for **every dimension $n \ge 2$**. Moreover, our explicit separated family disproves not only $\frac{4 d}{\sqrt{q}}$, but **every** bound of the form $o(d^{3/2}/\sqrt{q})$ and every bound $c \cdot d^{3/2}/\sqrt{q}$ with $c < \frac{1}{4\sqrt{2}}$, proving that the known separated-bivariate upper bound $d_{\mathrm{TV}} \le \frac{(d-1)^{3/2}}{2\sqrt{q}} + O(d/q)$ (`CONJECTURE.md`, Known Regimes #5) is **asymptotically tight** up to a constant factor of $2\sqrt{2}$.

### 2.1 Primary Explicit Concrete Counterexample ($q = 17^6$, $n = 2$, $d = 546$)

- **Field:** $q := 17^6 = 24{,}137{,}569$ (explicitly $\mathbb{F}_q \cong \mathbb{F}_{17}[t] / (t^6 + t + 12)$, where $t^6 + t + 12$ is primitive over $\mathbb{F}_{17}$; $\sqrt{q} = 17^3 = 4{,}913$).
- **Dimension and degree:** $n := 2 \ge 1$, $d := 546 \ge 1$ (note $q = 24{,}137{,}569 > 4{,}769{,}856 = 16 d^2$, strictly inside the nontrivial window).
- **Polynomial:**
  $$f(x, y) \;:=\; x^{289} - x + y^{546} \;\in\; \mathbb{F}_{17^6}[x, y]$$
  (or for arbitrary $n \ge 2$: $f_n(x_1, \dots, x_n) := (x_1 + x_3 + \dots + x_n)^{289} - (x_1 + x_3 + \dots + x_n) + x_2^{546}$, depending essentially on all $n$ variables with the identical output distribution and degree $546$).
- **Exact properties:**
  1. **Degree:** $\deg(f) = \max(289, 1, 546) = 546 \le d$.
  2. **Indecomposability:** $\gcd(\deg_x(f), \deg_y(f)) = \gcd(289, 546) = \gcd(17^2, 2 \cdot 3 \cdot 7 \cdot 13) = 1$, so $f$ is formally indecomposable over $\mathbb{F}_{17^6}$ and over $\overline{\mathbb{F}_{17^6}}$ (and every fiber $f(x, y) - \alpha$ is smooth and absolutely irreducible over $\overline{\mathbb{F}_{17^6}}$; $f(x, y) - t$ is irreducible in $\overline{\mathbb{F}_{17^6}(t)}[x, y]$).
  3. **Exact total variation distance vs. conjectured upper bound:**
     $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_{17^6}^2}),\; \mathbf{U}_{\mathbb{F}_{17^6}}\right) \;=\; \frac{144}{289} \;=\; \frac{2448}{4913} \;\approx\; 0.498270 \;>\; 0.444535 \;\approx\; \frac{2184}{4913} \;=\; \frac{4 \cdot 546}{\sqrt{17^6}},$$
     violating the conjectured bound by exact positive margin $\frac{264}{4913} \approx 0.053735 > 0$ (ratio $\frac{2448}{2184} = \frac{102}{91} \approx 1.1209\times$).

### 2.2 Explicit Characteristic-$2$ Counterexample ($q = 2^{30}$, $n = 2$, $d = 2979$)

- **Field:** $q := 2^{30} = 1{,}073{,}741{,}824$ (explicitly $\mathbb{F}_{2^{30}} \cong \mathbb{F}_2[t] / (t^{30} + t^6 + t^4 + t + 1)$; $\sqrt{q} = 2^{15} = 32{,}768$).
- **Polynomial ($Q = 2^5 = 32$, $u = 3$, $k = 3$):** $f(x, y) := x^{1024} + x + y^{2979} \in \mathbb{F}_{2^{30}}[x, y]$ (degree $d = 2979$, $\gcd(1024, 2979) = 1$, strictly inside $q > 16 d^2$).
- **Exact violation:**
  $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_{2^{30}}^2}),\; \mathbf{U}_{\mathbb{F}_{2^{30}}}\right) \;=\; \frac{341}{512} \;\approx\; 0.666016 \;>\; 0.363647 \;\approx\; \frac{2979}{8192} \;=\; \frac{4 \cdot 2979}{\sqrt{2^{30}}}$$
  (exceeding the conjectured bound by a factor of $\frac{5456}{2979} \approx 1.8315\times$).

---

## 3. Complete, Self-Contained Elementary Proof (General Family, Lean-4-Ready)

Our proof uses **zero** character sums, **zero** Stickelberger theorems, **zero** Gauss sums, and **zero** algebraic-geometry machinery beyond elementary finite-field arithmetic and linear algebra.

### Setup of the General Family

Let $Q := p^s$ ($p$ prime, $s \ge 1$) be **any** prime power, let $u \ge 3$ be **any** odd integer, and let $k \ge 2$ be **any** divisor of $Q + 1$. Set:
$$q \;:=\; Q^{2u}, \qquad L \;:=\; \mathbb{F}_{Q^{2u}}, \qquad K \;:=\; \mathbb{F}_{Q^2} \subset L, \qquad E \;:=\; \mathbb{F}_{Q^u} \subset L, \qquad a \;:=\; k \cdot \frac{Q^u + 1}{Q + 1}.$$
Because $u$ is odd, $(Q + 1) \mid (Q^u + 1)$ with quotient $\frac{Q^u + 1}{Q + 1} = \sum_{j=0}^{u-1} (-1)^j Q^j \in \mathbb{Z}_{>0}$, so $a$ is a positive integer. Note that $a \ge 2(Q^2 - Q + 1) > Q^2$ strictly for every $Q \ge 2$, $u \ge 3$, $k \ge 2$ (since $2(Q^2 - Q + 1) - Q^2 = (Q - 1)^2 + 1 \ge 2$). For any integer $n \ge 2$, define
$$f_n(x_1, \dots, x_n) \;:=\; (x_1 + x_3 + \dots + x_n)^{Q^2} - (x_1 + x_3 + \dots + x_n) + x_2^a \;\in\; L[x_1, \dots, x_n],$$
where the empty sum for $n = 2$ yields $f_2(x_1, x_2) = x_1^{Q^2} - x_1 + x_2^a$. Because $Q^2 = p^{2s}$ is a power of the characteristic $p$, $(x_1 + x_3 + \dots + x_n)^{Q^2} = x_1^{Q^2} + x_3^{Q^2} + \dots + x_n^{Q^2}$, so $\deg(f_n) = \max(Q^2, 1, a) = a$.

---

### Lemma 1 (Indecomposability Over $\mathbb{F}_q$ and $\overline{\mathbb{F}_q}$, and Absolute Irreducibility of $f_n(\mathbf{x}) - t$)

*For every prime power $Q = p^s$, every odd $u \ge 3$, every $k \mid (Q + 1)$ with $k \ge 2$, and every $n \ge 2$, the polynomial $f_n \in L[x_1, \dots, x_n]$ is indecomposable over $L$ and over $\overline{L}$. Moreover, for $n = 2$, $f_2(x, y) - t$ is irreducible in $\overline{L(t)}[x, y]$, and every fiber $f_2(x, y) - \alpha$ ($\alpha \in \overline{L}$) is smooth and irreducible in $\overline{L}[x, y]$.*

*Proof.*
**1. Indecomposability over any field $F \supseteq L$ (3-line domain-degree proof).** Suppose $f_n = g \circ h$ in $F[x_1, \dots, x_n]$ with $h \in F[x_1, \dots, x_n]$ and $g(z) = \sum_{r=0}^m b_r z^r \in F[z]$ of degree $m := \deg(g) \ge 2$ ($b_m \neq 0$). Since $F[x_1, \dots, x_n]$ is an integral domain, for any variable $x_i$, writing $h = \sum_{j=0}^{d_i} c_j x_i^j$ with $c_{d_i} \neq 0$ ($d_i := \deg_{x_i}(h)$) gives top $x_i$-term $b_m c_{d_i}^m x_i^{m d_i} \neq 0$ in $g(h)$, whence $\deg_{x_i}(f_n) = m \cdot \deg_{x_i}(h)$. In particular, $m$ divides both $\deg_{x_1}(f_n) = Q^2 = p^{2s}$ and $\deg_{x_2}(f_n) = a$. However, $\frac{Q^u + 1}{Q + 1} = \sum_{j=0}^{u-1} (-1)^j Q^j \equiv 1 \pmod p$ and $k \mid (p^s + 1) \implies \gcd(k, p) = 1$, so $\gcd(p, a) = 1$ and therefore $\gcd(Q^2, a) = 1$. Thus $m \mid 1$, contradicting $m \ge 2$.

**2. Irreducibility of $f_2(x, y) - t$ in $\overline{L(t)}[x, y]$ and of every fiber $f_2(x, y) - \alpha$ in $\overline{L}[x, y]$ (3-line Eisenstein proof).** Let $F_0$ be either $\overline{L(t)}$ (with $\alpha := t$) or $\overline{L}$ (with any constant $\alpha \in \overline{L}$). Consider $P_\alpha(x) := x^{Q^2} - x - \alpha \in F_0[x]$. Its formal derivative is $P'_\alpha(x) = Q^2 x^{Q^2 - 1} - 1 = -1 \neq 0$ (since $Q^2 = p^{2s} = 0$ in characteristic $p$), so $\gcd(P_\alpha, P'_\alpha) = 1$ and $P_\alpha(x)$ has $Q^2 \ge 1$ distinct simple roots in $F_0$. Picking any root $\beta \in F_0$ of $P_\alpha$, the prime ideal $(x - \beta)$ in the UFD $F_0[x]$ satisfies $(x - \beta) \mid P_\alpha(x)$ and $(x - \beta)^2 \nmid P_\alpha(x)$. Hence $f_2(x, y) - \alpha = y^a + P_\alpha(x)$ is Eisenstein at $(x - \beta)$ in $(F_0[x])[y]$, and is therefore irreducible in $F_0[x, y]$. Furthermore, $\frac{\partial f_2}{\partial x} = -1 \neq 0$ identically, so every affine curve $f_2(x, y) = \alpha$ is smooth. $\square$

---

### Lemma 2 (4-Line Galois Trace-Power Identity & Immediate Lower Bound $d_{\mathrm{TV}} \ge \frac{k-1}{k}\frac{Q^2 - 1}{Q^2}$)

*For every $y \in L$, the field trace $\operatorname{Tr}_{L/K}(y^a) := \sum_{j=0}^{u-1} (y^a)^{Q^{2j}} \in K$ lies in $(K^*)^k \cup \{0\}$. Consequently, every $\alpha \in B := \{\alpha \in L : \operatorname{Tr}_{L/K}(\alpha) \in K^* \setminus (K^*)^k\}$ has $N_\alpha(f_n) = 0$, and unconditionally*
$$d_{\mathrm{TV}}\!\left(f_n(\mathbf{U}_{L^n}),\; \mathbf{U}_L\right) \;\ge\; \frac{|B|}{q} \;=\; \frac{k - 1}{k}\cdot\frac{Q^2 - 1}{Q^2}.$$

*(Note for Lean 4 formalization: Lemma 1 + Lemma 2 alone already establish the complete refutation of the conjecture in $\sim 10$ lines of elementary algebra without needing exact fiber multiplicities!)*

*Proof.*
Let $y \in L^*$ (for $y = 0$, $\operatorname{Tr}_{L/K}(0) = 0$), and set $z := y^a \in L^*$ and $T := \operatorname{Tr}_{L/K}(z) \in K$.
1. By definition of $a$, $a \cdot \frac{Q + 1}{k} = Q^u + 1$. Setting $\zeta := z^{Q^u - 1} \in L^*$, we obtain
   $$\zeta^{\frac{Q + 1}{k}} \;=\; \bigl(z^{\frac{Q + 1}{k}}\bigr)^{Q^u - 1} \;=\; \bigl(y^{Q^u + 1}\bigr)^{Q^u - 1} \;=\; y^{Q^{2u} - 1} \;=\; 1.$$
2. Since $\frac{Q + 1}{k} \mid (Q + 1) \mid (Q^2 - 1)$, it follows that $\zeta^{Q^2 - 1} = 1$, hence **$\zeta \in K^*$**.
3. Because $u$ is odd, as $j$ ranges over $\{0, 1, \dots, u - 1\}$, the residues $(u + 2j) \bmod 2u$ run bijectively over all $u$ odd residues $\{1, 3, \dots, 2u - 1\}$. Using $z^{Q^{2u}} = z$ and $K$-linearity of $\operatorname{Tr}_{L/K}$ (since $\zeta \in K$):
   $$T^Q \;=\; \sum_{j=0}^{u-1} z^{Q^{2j + 1}} \;=\; \sum_{j=0}^{u-1} \bigl(z^{Q^u}\bigr)^{Q^{2j}} \;=\; \operatorname{Tr}_{L/K}\!\bigl(z^{Q^u}\bigr) \;=\; \operatorname{Tr}_{L/K}(\zeta z) \;=\; \zeta\, \operatorname{Tr}_{L/K}(z) \;=\; \zeta\, T.$$
4. If $T \neq 0$, then $T^{Q - 1} = \zeta$, and raising both sides to the $\frac{Q + 1}{k}$-th power gives
   $$T^{\frac{Q^2 - 1}{k}} \;=\; \bigl(T^{Q - 1}\bigr)^{\frac{Q + 1}{k}} \;=\; \zeta^{\frac{Q + 1}{k}} \;=\; 1,$$
   which (since $K^*$ is cyclic of order $Q^2 - 1$ with $k \mid (Q^2 - 1)$) holds if and only if $T \in (K^*)^k$.

Now, for every $\mathbf{x} = (x_1, \dots, x_n) \in L^n$, let $w := x_1 + x_3 + \dots + x_n \in L$. Then
$$\operatorname{Tr}_{L/K}\!\bigl(w^{Q^2} - w\bigr) \;=\; \sum_{j=0}^{u-1} \bigl(w^{Q^{2(j+1)}} - w^{Q^{2j}}\bigr) \;=\; w^{Q^{2u}} - w \;=\; 0,$$
so $\operatorname{Tr}_{L/K}(f_n(\mathbf{x})) = \operatorname{Tr}_{L/K}(x_2^a) \in (K^*)^k \cup \{0\}$. Therefore $N_\alpha(f_n) = 0$ for every $\alpha \in B$. Because $\operatorname{Tr}_{L/K} : L \to K$ is a nonzero (hence surjective) $K$-linear map ($\dim_K L = u$, $\dim_K \ker(\operatorname{Tr}_{L/K}) = u - 1$), every element of $K$ has exactly $|K|^{u-1} = Q^{2u - 2}$ preimages in $L$. Since $|K^* \setminus (K^*)^k| = \frac{k - 1}{k}(Q^2 - 1)$, we have $|B| = \frac{k - 1}{k}(Q^2 - 1) Q^{2u - 2} = \frac{k - 1}{k}\frac{Q^2 - 1}{Q^2} q$. Finally, for any probability distribution $P$ on $L$ with $P(B) = 0$, the exact identity $\sum_{\alpha \in L} (\frac{1}{q} - P(\alpha)) = 0$ implies
$$d_{\mathrm{TV}}(P, \mathbf{U}_L) \;=\; \sum_{\alpha : P(\alpha) < 1/q} \left(\frac{1}{q} - P(\alpha)\right) \;\ge\; \sum_{\alpha \in B} \frac{1}{q} \;=\; \frac{|B|}{q} \;=\; \frac{k - 1}{k}\cdot\frac{Q^2 - 1}{Q^2}. \qquad \square$$

---

### Theorem 3 (10-Line Coset-Line Decomposition — Exact Multiplicities $N_\alpha(f_n)$ and Exact Equality $d_{\mathrm{TV}} = \frac{k-1}{k}\frac{Q^2 - 1}{Q^2}$)

*For every prime power $Q = p^s$, every odd $u \ge 3$, every $k \mid (Q + 1)$ with $k \ge 2$, and every $n \ge 2$, the exact output multiplicities of $f_n$ over $L = \mathbb{F}_{Q^{2u}}$ are*
$$N_\alpha(f_n) \;=\; q^{n - 2} \cdot \begin{cases} Q^{u + 1}(Q^u - Q + 1) & \text{if } \operatorname{Tr}_{L/K}(\alpha) = 0, \\ a\, Q^{u + 1} & \text{if } \operatorname{Tr}_{L/K}(\alpha) \in (K^*)^k, \\ 0 & \text{if } \operatorname{Tr}_{L/K}(\alpha) \in K^* \setminus (K^*)^k, \end{cases}$$
*and the exact total variation distance is*
$$d_{\mathrm{TV}}\!\left(f_n(\mathbf{U}_{L^n}),\; \mathbf{U}_L\right) \;=\; \frac{k - 1}{k}\cdot\frac{Q^2 - 1}{Q^2}.$$

*Proof.*
**Step 1 (Reduction to $M_t := |\{y \in L : \operatorname{Tr}_{L/K}(y^a) = t\}|$).** As $(x_1, \dots, x_n)$ varies uniformly over $L^n$, the change of variables $w = x_1 + x_3 + \dots + x_n$ shows $N_\alpha(f_n) = q^{n-2} N_\alpha(f_2)$. The $K$-linear map $\phi(w) := w^{Q^2} - w : L \to L$ has kernel $\{w \in L : w^{Q^2} = w\} = K$ of size $Q^2$ and image $\operatorname{im}(\phi) \subseteq \ker(\operatorname{Tr}_{L/K})$ (proved in Lemma 2). Comparing sizes, $|\operatorname{im}(\phi)| = |L|/|K| = Q^{2u - 2} = |\ker(\operatorname{Tr}_{L/K})|$, so $\operatorname{im}(\phi) = \ker(\operatorname{Tr}_{L/K})$ with exact uniform fiber size $Q^2$. Hence for every $\alpha \in L$:
$$N_\alpha(f_2) \;=\; \bigl|\{(w, y) \in L^2 : \phi(w) = \alpha - y^a\}\bigr| \;=\; Q^2 \cdot \bigl|\{y \in L : \operatorname{Tr}_{L/K}(y^a) = \operatorname{Tr}_{L/K}(\alpha)\}\bigr| \;=\; Q^2 \cdot M_{\operatorname{Tr}_{L/K}(\alpha)}.$$

**Step 2 (Exact Coset-Line Decomposition of $H_a$).** Let $g$ be a generator of $L^*$ ($|L^*| = Q^{2u} - 1$). Since $a \mid (Q^u + 1) \mid (Q^{2u} - 1)$, the map $y \mapsto y^a$ sends $L^*$ exactly $a$-to-$1$ onto the subgroup $H_a := \langle g^a \rangle \subset L^*$ of order $\frac{Q^{2u} - 1}{a} = (Q^u - 1) \cdot m$, where $m := \frac{Q + 1}{k}$. Because $a \cdot m = Q^u + 1$, the subgroup $E^* = \mathbb{F}_{Q^u}^* = \langle g^{Q^u + 1} \rangle$ sits inside $H_a$ with index $m$, yielding the exact disjoint coset decomposition
$$H_a \;=\; \bigsqcup_{j = 0}^{m - 1} c_j \cdot E^*, \qquad c_j \;:=\; g^{j a}.$$
Fix any $j \in \{0, \dots, m - 1\}$ and set $\zeta_j := c_j^{Q^u - 1} \in \mu_m \subset K^*$. Note that the elements $\zeta_0, \dots, \zeta_{m-1}$ are pairwise distinct (they are precisely all $m$-th roots of unity in $K^*$, since $\zeta_j = (g^{Q^u - 1})^{j a}$ and $g^{a(Q^u - 1)}$ has exact order $\frac{Q^{2u} - 1}{a(Q^u - 1)} = \frac{Q^u + 1}{a} = m$). For every $e \in E^*$, we have $e^{Q^u - 1} = 1$, so $(c_j e)^{Q^u - 1} = \zeta_j$. By Lemma 2 Step 3, the $\mathbb{F}_Q$-linear map
$$\Lambda_j : E \longrightarrow K, \qquad \Lambda_j(e) \;:=\; \operatorname{Tr}_{L/K}(c_j e) \;=\; \sum_{r = 0}^{u - 1} c_j^{Q^{2r}} e^{Q^{2r}}$$
maps $E \cong \mathbb{F}_Q^u$ into the $1$-dimensional $\mathbb{F}_Q$-subspace $V_{\zeta_j} := \{t \in K : t^Q = \zeta_j t\} \subset K$ (which has dimension $1$ over $\mathbb{F}_Q$, since $\zeta_j \in \mu_m \subseteq \mu_{Q+1} = (K^*)^{Q - 1}$ gives $\beta_j \in K^*$ with $\beta_j^{Q-1} = \zeta_j$ and $V_{\zeta_j} = \beta_j \mathbb{F}_Q$). Moreover, on $E = \mathbb{F}_{Q^u}$ we have $e^{Q^u} = e$; since $\gcd(2, u) = 1$, the $u$ residues $(2r \bmod u)$ ($0 \le r < u$) are precisely $\{0, 1, \dots, u - 1\}$, so $\Lambda_j(e)$ coincides on $E$ with a polynomial of degree $Q^{u - 1} < Q^u = |E|$ whose coefficients $c_j^{Q^{2r}}$ are all nonzero! Hence $\Lambda_j \not\equiv 0$ on $E$, proving $\Lambda_j : E \twoheadrightarrow V_{\zeta_j}$ is **surjective**.

Therefore, on each coset $c_j E$: $\ker(\Lambda_j)$ has size $Q^{u - 1}$ in $E$ (so $Q^{u - 1} - 1$ elements in $E^*$), and every nonzero element $t \in V_{\zeta_j} \setminus \{0\}$ has **exact multiplicity $Q^{u - 1}$** in $E^*$. Because $t \in V_{\zeta_j} \setminus \{0\} \iff t^{Q - 1} = \zeta_j$, the $m$ punctured lines $V_{\zeta_j} \setminus \{0\}$ are **pairwise disjoint** and their union is precisely $\{t \in K^* : (t^{Q - 1})^m = 1\} = \{t \in K^* : t^{(Q^2 - 1)/k} = 1\} = (K^*)^k$. Multiplying $H_a$-counts by $a$ (and adding $1$ at $t = 0$ for $y = 0$) gives:
- $M_0 = 1 + a \cdot m (Q^{u - 1} - 1) = 1 + (Q^u + 1)(Q^{u - 1} - 1) = Q^{u - 1}(Q^u - Q + 1)$;
- $M_t = a \, Q^{u - 1}$ for every $t \in (K^*)^k$;
- $M_t = 0$ for every $t \in K^* \setminus (K^*)^k$.

**Step 3 (Exact TV Distance).** Multiplying by $Q^2$ yields $N_\alpha(f_2)$. For every $Q \ge 2$, $u \ge 3$, $k \ge 2$, both nonzero values strictly exceed $q = Q^{2u}$:
- $Q^2 M_0 - q = Q^{u + 1}(Q^u - Q + 1) - Q^{2u} = Q^{u + 1}(Q^u - Q^{u - 1} - Q + 1) = Q^{u + 1}(Q - 1)(Q^{u - 1} - 1) > 0$;
- $Q^2 M_1 - q = Q^{u + 1} \cdot k \frac{Q^u + 1}{Q + 1} - Q^{2u} = \frac{Q^{u + 1}}{Q + 1}\bigl((k - 1) Q^u - Q^{u - 1} + k\bigr) > 0$ (since $k \ge 2 \implies (k - 1) Q^u - Q^{u - 1} + k \ge Q^{u - 1}(Q - 1) + 2 > 0$).

Hence $\{\alpha \in L : N_\alpha(f_n) < q^{n - 1}\} = B$ **identically**, and therefore
$$d_{\mathrm{TV}}\!\left(f_n(\mathbf{U}_{L^n}),\; \mathbf{U}_L\right) \;=\; \frac{1}{q^n} \sum_{\alpha \in B} \bigl(q^{n - 1} - 0\bigr) \;=\; \frac{|B|}{q} \;=\; \frac{k - 1}{k}\cdot\frac{Q^2 - 1}{Q^2}. \qquad \square$$

---

### Corollary 4 (Disproof of $4 d / \sqrt{q}$ and Every $o(d^{3/2}/\sqrt{q})$ Bound Across All Characteristics and All $n \ge 2$)

1. **Odd characteristics ($u = 3, k = 2$):** For every odd prime power $Q = p^s \ge 17$ and every $n \ge 2$, setting $q = Q^6$ and $d = 2(Q^2 - Q + 1)$ gives
   $$d_{\mathrm{TV}} \;=\; \frac{Q^2 - 1}{2 Q^2} \;>\; \frac{8(Q^2 - Q + 1)}{Q^3} \;=\; \frac{4 d}{\sqrt{q}}$$
   (since $(Q^2 - 1) Q - 16(Q^2 - Q + 1) = Q^3 - 16 Q^2 + 15 Q - 16 = (Q - 17)(Q^2 + Q + 32) + 528 > 0$ for all $Q \ge 17$!). Moreover, as $Q \to \infty$,
   $$\frac{d_{\mathrm{TV}}}{d^{3/2} / \sqrt{q}} \;=\; \frac{(Q^2 - 1) Q}{4\sqrt{2}\,(Q^2 - Q + 1)^{3/2}} \;\longrightarrow\; \frac{1}{4\sqrt{2}} \;\approx\; 0.176777,$$
   refuting every bound of the form $o(d^{3/2}/\sqrt{q})$ and every $c \cdot d^{3/2}/\sqrt{q}$ with $c < \frac{1}{4\sqrt{2}}$ (and matching the separated-bivariate upper bound $\frac{(d-1)^{3/2}}{2\sqrt{q}} + O(d/q)$ up to $2\sqrt{2}$).
2. **Characteristic $2$ ($u = 3, k = 3$):** For every odd $s \ge 5$, $Q = 2^s$ satisfies $3 \mid (Q + 1)$; taking $q = 2^{6s}$, $d = 3(Q^2 - Q + 1)$ gives $d_{\mathrm{TV}} = \frac{2}{3}\frac{Q^2 - 1}{Q^2} > \frac{12(Q^2 - Q + 1)}{Q^3} = \frac{4 d}{\sqrt{q}}$ (smallest instance $s = 5$: $q = 2^{30}, d = 2979$, $d_{\mathrm{TV}} = \frac{341}{512} > \frac{2979}{8192}$), with $d_{\mathrm{TV}} / (d^{3/2}/\sqrt{q}) \to \frac{2}{9\sqrt{3}}$. $\square$

---

## 4. Why Previous Known Regimes & Screening Missed This Construction

In `CONJECTURE.md`, Known Regime #3 examined the exact Artin–Schreier / Hermitian quotient family $x^{p^k} - x + y^b$ over $\mathbb{F}_{p^{2e}}$ **only under the restriction $k \mid e$** (where $\mathbb{F}_{p^k} \subseteq \mathbb{F}_{p^e} = \mathbb{F}_{\sqrt{q}}$, so the quadratic Frobenius $\sigma(z) = z^{\sqrt{q}}$ acts trivially on $\mathbb{F}_{p^k}$, capping $d_{\mathrm{TV}} < d/\sqrt{q}$). Whenever instead **$k \nmid e$ while $k \mid 2e$** (precisely $k = 2s, e = u s$ with $u \ge 3$ odd), $K = \mathbb{F}_{Q^2}$ is **not** contained in $E = \mathbb{F}_{Q^u} = \mathbb{F}_{\sqrt{q}}$: the involution $\sigma \in \mathrm{Gal}(L/E)$ acts **nontrivially** on $K$ as $t \mapsto t^Q$, forcing the trace-line constraint $T^Q = \zeta T$ and collapsing the entire image of $\operatorname{Tr}_{L/K}(y^a)$ into $(K^*)^k \cup \{0\}$. Meanwhile, the smooth irreducible fibers $f(x, y) = \alpha$ have genus $g = \frac{(Q^2 - 1)(a - 1)}{2} \sim Q^4 \gg \sqrt{q} = Q^3$, rendering Weil's curve bound $2g\sqrt{q}$ vacuous.

---

## 5. Exact Zero-Float Verification Ledger & Quantifier Checklist

**Command:** `.venv/bin/python targets/algorithmic-method-small-field-prg-r1/verify.py`  
**Result:** Exit code `0`, prints `PASS` (`22.31s` user, `40.695s` wall).

| Check | Exact Object Verified | Exact Zero-Float Outcome | Status |
| :---: | :--- | :--- | :---: |
| **1** | Direct $O(q^2)$ brute-force on $\mathbb{F}_{3^6}$ (`531,441` pairs $(x, y)$) | Exact match to formula (`81@2025`, `324@1134`, `324@0`), verbatim $d_{\mathrm{TV}} = 4/9$ | **PASS** |
| **2** | Primary witness $q = 17^6 = 24{,}137{,}569$, $n = 2$, $d = 546$ ($\mathbb{F}_{17}[t]/(t^6+t+12)$) | Primitivity, $\operatorname{rk}(\phi)=4$, $\operatorname{rk}(\operatorname{Tr})=2$, all `44,208` distinct $H_{546}$ elements, 9 disjoint coset lines, $d_{\mathrm{TV}} = \frac{144}{289} > \frac{2184}{4913} = \frac{4d}{\sqrt{q}}$ (excess $\frac{264}{4913}$) | **PASS** |
| **3** | Multi-prime $H_a$ cross-checks ($p \in \{5, 7, 11, 13, 19\}$) | All 5 match exact $M_0, M_1$, zero non-squares, $d_{\mathrm{TV}} = \frac{p^2-1}{2p^2}$ (incl. $p = 19$: $\frac{180}{361} > \frac{2744}{6859}$) | **PASS** |
| **4** | Char-2 witness $q = 2^{30} = 1{,}073{,}741{,}824$, $n = 2$, $d = 2979$ ($\mathbb{F}_2[t]/(t^{30}+t^6+t^4+t+1)$) | Primitivity, $\operatorname{rk}(\phi)=20$, $\operatorname{rk}(\operatorname{Tr})=10$, all `360,437` distinct $H_{2979}$ elements, `341` cubes, $d_{\mathrm{TV}} = \frac{341}{512} > \frac{2979}{8192} = \frac{4d}{\sqrt{q}}$ | **PASS** |
| **5** | Asymptotic odd & char-2 families ($Q \le 10007$) | Exact `Fraction` certs disproving $4d/\sqrt{q}$, $o(d^{3/2}/\sqrt{q})$, and $c < 1/(4\sqrt{2})$ for all $n \ge 2$ | **PASS** |
| **6** | Strict AST zero-float & zero-math audit | `0` float literals, `0` `float` references, `0` `math` imports | **PASS** |

**Quantifier & Hypothesis Checklist (Primary Witness):**
- $q = 17^6 = 24{,}137{,}569$ is a prime power ($p = 17$ prime, $r = 6 \ge 1$): **YES**.
- $n = 2 \ge 1$ (and generalized to every $n \ge 2$): **YES**.
- $d = 546 \ge 1$ with $\deg(f) = 546 \le d$ and $d < \sqrt{q}/4 < q$: **YES**.
- $f \in \mathbb{F}_q[x_1, x_2]$ is non-constant and indecomposable over $\mathbb{F}_q$ (and $\overline{\mathbb{F}_q}$, with $f - t$ irreducible in $\overline{\mathbb{F}_q(t)}[x_1, x_2]$): **YES**.
- Verbatim $d_{\mathrm{TV}}(f(\mathbf{U}_{\mathbb{F}_q^2}), \mathbf{U}_{\mathbb{F}_q}) = \frac{1}{2q^2}\sum_{\alpha \in \mathbb{F}_q} |N_\alpha(f) - q| = \frac{144}{289} > \frac{2184}{4913} = \frac{4d}{\sqrt{q}}$: **YES**.
