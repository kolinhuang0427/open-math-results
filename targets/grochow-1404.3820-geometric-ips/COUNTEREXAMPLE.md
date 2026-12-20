# Disproof of Grochow–Pitassi `1404.3820v1` Open Question `question:geometric` ($\mathsf{VP}$-IPS)

## Exact Scope of Result

In `arXiv:1404.3820v1` (*Circuit complexity, proof complexity, and polynomial identity testing*, FOCS 2014 / *J. ACM* 65(6), 2018), Grochow and Pitassi state (Appendix `geom.tex`, L20–22):

> **Open Question (`question:geometric`).** For Boolean systems of equations, Geometric IPS polynomially equivalent to IPS? That is, is there always a geometric certificate whose circuit size is at most a polynomial in the circuit size of the smallest algebraic certificate?

And in `eabs.tex` L65 (compiled in `main.tex` L147), they fix the default meaning of unqualified "IPS":

> *"When we refer to IPS without further qualification, we mean $\mathsf{VP}$-IPS, that is, the family of IPS proofs should be computed by circuits of polynomial size **and polynomial degree**, unless specified otherwise."*

Under this definition, the answer to `question:geometric` is **NO**, unconditionally, over **every field $\mathbb{F}$** (arbitrary characteristic, including $\mathbb{F}_2$). We give two explicit Boolean families:

1. **Primary family $\mathcal{F}_n^{\mathrm{cube}}$** (works over **every** field $\mathbb{F}$ and over $\mathbb{Z}$): has a constant-free $\mathrm{IPS}_{\mathbb{Z}}$ refutation of **size $O(n)$, depth $2$, and degree $2$**, while **every** geometric IPS certificate $C \in \mathbb{F}[y_1, \dots, y_n, z]$ has $\deg_z(C) \ge 2^n$ and $\deg_{y_i}(C) \ge 3 \cdot 2^{n-1}$ (for every $i \in [n]$).
2. **Affine-equation family $\mathcal{F}_n^{\mathrm{sum}}$** (even $n \ge 2$, $\operatorname{char}(\mathbb{F}) = 0$ or $> n+1$): all non-Boolean constraints consist of a single **degree-$1$** linear equation $2\sum_{i=1}^n x_i - n - 1 = 0$; it has a $\mathsf{VP}$-IPS refutation of **size $O(n^2)$ and degree $n+1$**, while **every** geometric IPS certificate has $\deg_z(C) \ge 2^n$ and $\deg_{y_i}(C) \ge 2^{n-1}$.

**Corollaries (unconditional):**
- Geometric $\mathsf{VP}$-IPS is **not** polynomially equivalent to $\mathsf{VP}$-IPS over any field $\mathbb{F}$.
- Since algebraic formulas and algebraic branching programs (ABPs) of size $s$ (counting leaves/nodes or edges with affine-linear labels; if formula size counts only internal binary gates, $\deg \le s + 1$) compute polynomials of degree at most $s$, every Geometric $\mathsf{VF}$-IPS or Geometric $\mathsf{VBP}$-IPS refutation of $\mathcal{F}_n^{\mathrm{cube}}$ requires size at least $3 \cdot 2^{n-1}$ (or $3 \cdot 2^{n-1} - 1$ for internal-gate-count formula size; and for $\mathcal{F}_n^{\mathrm{sum}}$, size at least $2^n$ / $2^n - 1$), while $\mathcal{F}_n^{\mathrm{cube}}$ admits a depth-$2$ formula IPS refutation of size $O(n)$ (and $\mathcal{F}_n^{\mathrm{sum}}$ admits a $\mathsf{VP}$-IPS refutation of size $O(n^2)$).

**Explicit caveat on the unbounded-degree reading of sentence 2:** If the second sentence of `question:geometric` is read *without* the paper's default $\mathsf{VP}$ polynomial-degree bound (allowing algebraic circuits of size $s$ and degree up to $2^s$), the degree lower bound above does not unconditionally rule out a polynomial-size geometric certificate. Section 4 shows that for constant-free circuits over $\mathbb{Z}$ (where $\mathcal{F}_n^{\mathrm{cube}}$ still has $1 \in I_{\mathbb{Z}}$ and a size-$O(n)$ constant-free $\mathrm{IPS}_{\mathbb{Z}}$ refutation), a polynomial-size geometric certificate for $\mathcal{F}_n^{\mathrm{cube}}$ refutes the Shub–Smale $\tau$-conjecture.

**Relation to prior art:** Kayal (2009, Thm. 12, cited in Andrews `arXiv:2505.10675v1` L109–116) showed in characteristic $0$ that every nonzero annihilator of the *satisfiable* tuple $(x_1^d - 1, \dots, x_n^d - 1, \sum_{i=1}^n x_i - n)$ has degree $\ge d^n$. Andrews (`arXiv:2505.10675v1`, CCC 2025) obtained Geometric $\mathsf{VAC}^0$-IPS (unconditional) and Geometric $\mathsf{VF}$/$\mathsf{VBP}$-IPS (conditional) lower bounds for non-Boolean systems via $\mathsf{VNC}^0$ hitting set generators, without separating Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS. Neither work gives an unsatisfiable Boolean family separating Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS or constructs $\mathcal{F}_n^{\mathrm{cube}}$ (which works in every characteristic, including $\operatorname{char}(\mathbb{F}) = 2$, and over $\mathbb{Z}$).

---

## 1. Primary Counterexample: $\mathcal{F}_n^{\mathrm{cube}}$ (All Fields $\mathbb{F}$ and $\mathbb{Z}$)

For any integer $n \ge 1$, define $n+1$ polynomials in $\mathbb{Z}[x_1, \dots, x_n]$:
$$
f_i(\vec{x}) = x_i^2 - x_i \quad (i = 1, \dots, n), \qquad
f_{n+1}(\vec{x}) = 1 + \sum_{i=1}^n (x_i^2 - x_i) x_i.
$$
Over any field $\mathbb{F}$, $\mathcal{F}_n^{\mathrm{cube}} = \{f_1 = 0, \dots, f_{n+1} = 0\}$ is a Boolean system of equations in the exact sense of `geom.tex` L2 (it contains $x_1^2 - x_1 = \dots = x_n^2 - x_n = 0$).

### 1.1. Small $\mathsf{VP}$-IPS Refutation (Size $O(n)$, Degree $2$, Depth $2$)

Define
$$
C_{\mathrm{IPS}}(\vec{x}, y_1, \dots, y_n, z) = z - \sum_{i=1}^n y_i x_i \in \mathbb{Z}[\vec{x}, \vec{y}, z].
$$
1. $C_{\mathrm{IPS}}(\vec{x}, 0, \dots, 0, 0) = 0$.
2. $C_{\mathrm{IPS}}(\vec{x}, f_1(\vec{x}), \dots, f_n(\vec{x}), f_{n+1}(\vec{x})) = \bigl(1 + \sum_{i=1}^n (x_i^2 - x_i) x_i\bigr) - \sum_{i=1}^n (x_i^2 - x_i) x_i = 1$.

Thus $C_{\mathrm{IPS}}$ is an IPS certificate of total degree $2$, computable by a constant-free depth-$2$ arithmetic formula of $O(n)$ gates ($n$ multiplications and $n$ subtractions, constants in $\{1, -1\}$) over $\mathbb{Z}$ and over every field $\mathbb{F}$. In particular, $\mathcal{F}_n^{\mathrm{cube}}$ is unsatisfiable over $\overline{\mathbb{F}}$ for every field $\mathbb{F}$ (and $1 \in \langle f_1, \dots, f_{n+1}\rangle_{\mathbb{Z}}$).

### 1.2. Exponential Degree Lower Bound for Every Geometric IPS Certificate

Let $\mathbb{F}$ be any field (arbitrary characteristic, including $\operatorname{char}(\mathbb{F}) = 2$). Let $x_1, \dots, x_n$ be algebraically independent indeterminates over $\mathbb{F}$, and set $y_i = x_i^2 - x_i \in \mathbb{F}[\vec{x}]$.

**Step 1 (Galois extension).** Let $K = \mathbb{F}(y_1, \dots, y_n) \subseteq L = \mathbb{F}(x_1, \dots, x_n)$. Each $x_i$ satisfies the monic quadratic $T^2 - T - y_i = 0$ over $K$, so $L$ is algebraic over $K$ and $[L : K] \le 2^n$. In particular, $\operatorname{tr.deg}_{\mathbb{F}} K = \operatorname{tr.deg}_{\mathbb{F}} L = n$, so $y_1, \dots, y_n$ are algebraically independent over $\mathbb{F}$.

For each $\varepsilon = (\varepsilon_1, \dots, \varepsilon_n) \in \{0, 1\}^n$, define an $\mathbb{F}$-algebra endomorphism $\sigma_\varepsilon : \mathbb{F}[\vec{x}] \to \mathbb{F}[\vec{x}]$ by
$$
\sigma_\varepsilon(x_i) = \begin{cases} x_i & \text{if } \varepsilon_i = 0, \\ 1 - x_i & \text{if } \varepsilon_i = 1. \end{cases}
$$
Since $1 - (1 - x_i) = x_i$, $\sigma_\varepsilon$ is an involution and hence an $\mathbb{F}$-automorphism of $\mathbb{F}[\vec{x}]$, extending uniquely to an automorphism of $L$. Since $(1 - x_i)^2 - (1 - x_i) = x_i^2 - x_i$ holds in $\mathbb{Z}[x_i]$ (hence in $\mathbb{F}[x_i]$ for every characteristic), $\sigma_\varepsilon$ fixes each $y_i$ and thus lies in $\operatorname{Aut}(L/K)$. The $2^n$ automorphisms are pairwise distinct because $1 - x_i \neq x_i$ in $\mathbb{F}[x_i]$ (if $\operatorname{char}(\mathbb{F}) = 2$, $1 - x_i = x_i + 1 \neq x_i$; if $\operatorname{char}(\mathbb{F}) \neq 2$, $1 - 2x_i \neq 0$ as $x_i$ is transcendental). Writing $G = \{\sigma_\varepsilon : \varepsilon \in \{0,1\}^n\}$, since $\sigma_\varepsilon \circ \sigma_{\varepsilon'} = \sigma_{\varepsilon \oplus \varepsilon'}$ (coordinatewise XOR, as each involution acts independently on $x_i$), $G$ is a subgroup of $\operatorname{Aut}(L/K)$ of order $2^n$. Artin's lemma gives $2^n = |G| \le [L:K] \le 2^n$, so $[L:K] = 2^n$ and $L/K$ is Galois with $\operatorname{Gal}(L/K) = G$.

**Step 2 (Exact $G$-orbit of $\alpha$).** Set $\alpha = f_{n+1}(\vec{x}) = 1 + \sum_{i=1}^n y_i x_i \in L$. Since $\sigma_\varepsilon(y_i) = y_i$, we have $\sigma_\varepsilon(\alpha) = 1 + \sum_{i=1}^n y_i \sigma_\varepsilon(x_i)$. Observe that in $\mathbb{Z}[x_i]$ (hence in every field $\mathbb{F}$),
$$
\sigma_\varepsilon(x_i) - \sigma_{\varepsilon'}(x_i) = (\varepsilon_i - \varepsilon'_i)(1 - 2x_i).
$$
(Checking all four cases: $(0,0)\mapsto 0$, $(1,1)\mapsto 0$, $(0,1)\mapsto x_i-(1-x_i)=2x_i-1$, $(1,0)\mapsto 1-2x_i$.)

Suppose $\sigma_\varepsilon(\alpha) = \sigma_{\varepsilon'}(\alpha)$. Then in $\mathbb{F}[x_1, \dots, x_n]$,
$$
0 = \sigma_\varepsilon(\alpha) - \sigma_{\varepsilon'}(\alpha) = \sum_{i=1}^n (\varepsilon_i - \varepsilon'_i)(x_i^2 - x_i)(1 - 2x_i) = \sum_{i=1}^n (\varepsilon_i - \varepsilon'_i)(-2x_i^3 + 3x_i^2 - x_i).
$$
For each $i \in [n]$, the monomial $x_i$ occurs only in the $i$-th summand, with coefficient $-1$. Hence $-(\varepsilon_i - \varepsilon'_i) = 0$ in $\mathbb{F}$. Since $\varepsilon_i - \varepsilon'_i \in \{-1, 0, 1\}$ and $1, -1$ are nonzero in every field $\mathbb{F}$ (including $\mathbb{F}_2$), we obtain $\varepsilon_i = \varepsilon'_i$ for all $i$. Thus the $2^n$ conjugates $\sigma_\varepsilon(\alpha)$ are pairwise distinct.

**Step 3 (Minimal polynomial in $\mathbb{F}[\vec{y}, z]$).** Define
$$
M_n(\vec{y}, z) = \prod_{\varepsilon \in \{0,1\}^n} \bigl(z - \sigma_\varepsilon(\alpha)\bigr) \in L[z].
$$
Because $G$ permutes the $2^n$ distinct roots transitively, $M_n$ is the minimal polynomial of $\alpha$ over $K$: it is monic of degree $2^n$ in $z$, irreducible in $K[z]$, and its coefficients lie in $L^G \cap \mathbb{F}[\vec{x}] = K \cap \mathbb{F}[\vec{x}]$.

To see that $K \cap \mathbb{F}[\vec{x}] = \mathbb{F}[\vec{y}]$: using the relation $x_i^2 = x_i + y_i$, every polynomial $P \in \mathbb{F}[\vec{x}]$ can be rewritten as $P = \sum_{S \subseteq [n]} p_S(\vec{y}) \prod_{i \in S} x_i$ with $p_S \in \mathbb{F}[\vec{y}]$. The $2^n$ monomials $\{\prod_{i \in S} x_i : S \subseteq [n]\}$ span $L$ over $K$ and hence form a $K$-basis of $L$ (as $[L:K] = 2^n$). If $P \in K$, uniqueness of basis coordinates forces $p_S = 0$ for all $S \neq \emptyset$, so $P = p_\emptyset(\vec{y}) \in \mathbb{F}[\vec{y}]$. Thus $M_n \in \mathbb{F}[\vec{y}, z]$.

**Step 4 (Divisibility and degree bounds).** Let $C(\vec{y}, z) \in \mathbb{F}[\vec{y}, z]$ be any geometric IPS certificate for $\mathcal{F}_n^{\mathrm{cube}}$.
- By Definition~\ref{def:geompf}(1), $C(\vec{0}, 0) = 1$, so $C \not\equiv 0$.
- By Definition~\ref{def:geompf}(2), $C(y_1, \dots, y_n, \alpha) = C(f_1(\vec{x}), \dots, f_{n+1}(\vec{x})) = 0$ in $\mathbb{F}[\vec{x}] \subseteq L$.

Since $M_n$ is the minimal polynomial of $\alpha$ over $K$, $M_n$ divides $C$ in $K[z]$. Because $M_n$ is monic in $z$, Euclidean division of $C$ by $M_n$ in the polynomial ring $(\mathbb{F}[\vec{y}])[z]$ produces $Q, R \in \mathbb{F}[\vec{y}, z]$ with $C = Q M_n + R$ and $\deg_z(R) < \deg_z(M_n)$; uniqueness of division in $K[z]$ gives $R = 0$. Hence
$$
C(\vec{y}, z) = Q(\vec{y}, z) \cdot M_n(\vec{y}, z) \qquad \text{for some nonzero } Q \in \mathbb{F}[\vec{y}, z].
$$
Since $\mathbb{F}[\vec{y}, z]$ is an integral domain:
1. **Degree in $z$:** $\deg_z(C) \ge \deg_z(M_n) = 2^n$.
2. **Individual degree in $y_i$ (and total degree):** For any fixed $i \in [n]$, substitute $y_j = 0$ for all $j \neq i$ and $z = 1$ in $M_n$ (equivalently, evaluate the identity in $\mathbb{F}[x_i]$ with $x_j = 0$ for $j \neq i$ and $z = 1$). Then $\sigma_\varepsilon(\alpha) \mapsto 1 + y_i \sigma_\varepsilon(x_i)$, so
   $$
   M_n(0, \dots, y_i, \dots, 0, 1)
   = \prod_{\varepsilon \in \{0,1\}^n} \bigl(-y_i \sigma_\varepsilon(x_i)\bigr)
   = \Bigl((-y_i x_i)(-y_i(1 - x_i))\Bigr)^{2^{n-1}}
   = \bigl(y_i^2 (x_i - x_i^2)\bigr)^{2^{n-1}}
   = (-1)^{2^{n-1}} y_i^{3 \cdot 2^{n-1}}.
   $$
   Since this specialization is nonzero of degree $3 \cdot 2^{n-1}$ in $y_i$, we have $\deg_{y_i}(M_n) \ge 3 \cdot 2^{n-1}$, and hence $\deg(C) \ge \deg_{y_i}(C) \ge 3 \cdot 2^{n-1}$. (In fact $\deg_{y_i}(M_n) = 3 \cdot 2^{n-1}$, matching $x_i$-degree $3 \cdot 2^n$.)

Also note $M_n(\vec{0}, z) = (z - 1)^{2^n}$, so $M_n(\vec{0}, 0) = (-1)^{2^n} = 1$, and therefore $Q(\vec{0}, 0) = C(\vec{0}, 0) / M_n(\vec{0}, 0) = 1$.

---

## 2. Second Family: $\mathcal{F}_n^{\mathrm{sum}}$ (Affine Final Equation, $\operatorname{char}(\mathbb{F}) = 0$ or $> n+1$)

In case a reader prefers that $f_{n+1}$ contain no Boolean axiom as a subexpression, take even $n \ge 2$ and any field $\mathbb{F}$ with $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) > n+1$, and define
$$
g_i(\vec{x}) = x_i^2 - x_i \quad (i = 1, \dots, n), \qquad
g_{n+1}(\vec{x}) = 2 \sum_{i=1}^n x_i - n - 1.
$$
Setting $s_i = 2x_i - 1$ (invertible since $\operatorname{char}(\mathbb{F}) \neq 2$) gives $s_i^2 - 1 = 4g_i(\vec{x})$ and $\sum_{i=1}^n s_i - 1 = g_{n+1}(\vec{x})$, the multiplicative Boolean system.

- **Unsatisfiability and $\mathsf{VP}$-IPS proof (size $O(n^2)$, degree $n+1$):** Let $S_k = \sum_{i=1}^k s_i$, $u_k = 4y_k$, and $B_k(t) = \prod_{j=0}^k (t - (2j - k))$. Since $n$ is even, the factors of $B_n(1) = \prod_{j=0}^n (1 - 2j + n)$ are $\{n+1, n-1, \dots, 1, -1, \dots, -(n-1)\}$, all nonzero in $\mathbb{F}$ when $\operatorname{char}(\mathbb{F}) = 0$ or $> n+1$. Define $A_0 = 0$, and for $k = 1, \dots, n$, set $(p_0, q_0, w_0) = (1, 0, 0)$ and for $j = 0, \dots, k$ with $a_j = S_{k-1} - (2j - k)$ update
  $$
  p_{j+1} = a_j p_j + q_j, \qquad q_{j+1} = p_j + a_j q_j, \qquad w_{j+1} = q_j + w_j(a_j + s_k).
  $$
  By induction on $j$, $p_j + q_j s_k + (s_k^2 - 1)w_j = \prod_{m=0}^{j-1} (a_m + s_k)$ with $p_j, q_j$ independent of $s_k$. At $j = k+1$, evaluating at $s_k = \pm 1$ and using $B_k(t+1) = (t+k+1)B_{k-1}(t)$ and $B_k(t-1) = (t-k-1)B_{k-1}(t)$ gives $p_{k+1} + q_{k+1}s_k = (S_{k-1} + (k+1)s_k)B_{k-1}(S_{k-1})$. Setting
  $$
  A_k = u_k w_{k+1} + (S_{k-1} + (k+1)s_k) A_{k-1}
  $$
  preserves $A_k|_{\vec{y}=0} = 0$, $A_k|_{y_i = g_i(\vec{x})} = B_k(S_k)$, and $\deg(A_k) \le k+1$ (since $\deg(p_j), \deg(q_j) \le j$ and $\deg(w_j) \le j-1$). Hence
  $$
  C_{\mathrm{IPS}}^{\mathrm{sum}}(\vec{x}, \vec{y}, z) = \frac{1}{B_n(1)}\bigl(B_n(1) - B_n(z+1) + A_n(\vec{x}, \vec{y})\bigr)
  $$
  is a $\mathsf{VP}$-IPS certificate of size $O(n^2)$ and total degree $n+1$.
- **Geometric IPS degree lower bound:** Writing $\widetilde{C}(u_1, \dots, u_n, w) = C((u_1-1)/4, \dots, (u_n-1)/4, w-1)$ with $u_i = s_i^2$ and $w = \sum_{i=1}^n s_i$, the Galois group $\{\sigma_\varepsilon : s_i \mapsto \varepsilon_i s_i, \; \varepsilon \in \{\pm 1\}^n\}$ of $\mathbb{F}(\vec{s})/\mathbb{F}(\vec{u})$ acts transitively on the $2^n$ distinct conjugates $\sum_{i=1}^n \varepsilon_i s_i$ (distinct since $\varepsilon_i - \varepsilon'_i \in \{-2, 0, 2\}$ and $\operatorname{char}(\mathbb{F}) \neq 2$). Thus the monic polynomial
  $$
  M_n^{\mathrm{sum}}(\vec{u}, w) = \prod_{\varepsilon \in \{\pm 1\}^n} \Bigl(w - \sum_{i=1}^n \varepsilon_i s_i\Bigr) \in \mathbb{F}[\vec{u}, w]
  $$
  divides $\widetilde{C}(\vec{u}, w)$, forcing $\deg_z(C) \ge 2^n$ and $\deg_{y_i}(C) \ge 2^{n-1}$ (specialize $w = 0$ and $s_j = 0$ for $j \neq i$ to obtain $(-1)^{2^{n-1}} u_i^{2^{n-1}}$).

---

## 3. Why `question:geometric` Is Settled Under `VP`-IPS (and Consequence for `VF`/`VBP`)

By `eabs.tex` L65 (compiled in `main.tex` L147), unqualified "IPS" in `arXiv:1404.3820v1` means $\mathsf{VP}$-IPS (polynomial size **and polynomial degree**). For $\mathcal{F}_n^{\mathrm{cube}}$, every geometric certificate has degree at least $3 \cdot 2^{n-1}$ (and $z$-degree at least $2^n$), while an explicit depth-$2$ formula $\mathsf{VP}$-IPS certificate has size $O(n)$ and degree $2$. Hence Geometric $\mathsf{VP}$-IPS cannot polynomially simulate $\mathsf{VP}$-IPS (and in fact any Geometric $\mathsf{VF}$-IPS or Geometric $\mathsf{VBP}$-IPS refutation requires size at least $3 \cdot 2^{n-1}$ under standard node/edge/leaf counting with affine-linear labels, or at least $3 \cdot 2^{n-1} - 1$ if formula size counts only internal binary gates).

Note also that over **every** field $\mathbb{F}$ (not only the algebraically closed fields or dense subfields of $\mathbb{C}$ in Proposition~\ref{prop:geometric}), geometric certificates for $\mathcal{F}_n^{\mathrm{cube}}$ *do* exist — namely $M_n(\vec{y}, z)$ itself, since $M_n(\vec{0}, 0) = 1$ — so the obstruction is purely complexity-theoretic (degree $3 \cdot 2^{n-1}$ vs. $2$), not incompleteness.

---

## 4. Conditional Remark for the Unbounded-Degree Reading of Sentence 2

If the second sentence of `question:geometric` is read as dropping the $\mathsf{VP}$ polynomial-degree bound (allowing arbitrary algebraic circuits of size $s$ and degree up to $2^s$), our degree lower bound does not unconditionally refute it. However, for **constant-free** circuits over $\mathbb{Z}$ (gates $+, -, \times$, constant $1$; recall $\mathcal{F}_n^{\mathrm{cube}}$ has $1 \in I_{\mathbb{Z}}$ and a constant-free $\mathrm{IPS}_{\mathbb{Z}}$ proof of size $O(n)$ and degree $2$):

Suppose $C \in \mathbb{Z}[\vec{y}, z]$ is a geometric IPS certificate for $\mathcal{F}_n^{\mathrm{cube}}$ computed by a constant-free straight-line program (SLP) of size $s = \operatorname{poly}(n)$. Because each reduction step $x_i^2 = x_i + y_i$ in Section 1.2 Step 3 preserves integer coefficients and $M_n = \prod_{\varepsilon} (z - \sigma_\varepsilon(\alpha)) \in \mathbb{Z}[\vec{x}, z]$ has coefficients in $\mathbb{Q}(\vec{y}) \cap \mathbb{Z}[\vec{x}] = \mathbb{Z}[\vec{y}]$ (by uniqueness of the basis expansion in $\mathbb{Q}(\vec{y})$-coordinates), $M_n$ lies in $\mathbb{Z}[\vec{y}, z]$ and is monic in $z$. Hence Euclidean division of $C \in (\mathbb{Z}[\vec{y}])[z]$ by $M_n$ yields $C = Q \cdot M_n$ with $Q \in \mathbb{Z}[\vec{y}, z]$, $Q(\vec{0}, 0) = 1$, and $\deg(Q) \le \deg(C) \le 2^s$. Put $y_i(t) = t^i(t^i - 1)$ for $i = 1, \dots, n$, and $q(t, z) = Q(y_1(t), \dots, y_n(t), z) \in \mathbb{Z}[t, z]$.
- Since $y_i(1) = 0$, $q(1, 0) = Q(\vec{0}, 0) = 1 \neq 0$, so $q(t, z) \not\equiv 0$.
- Since $\deg_t(y_i) = 2i \le 2n$, we have $\deg_t(q) \le 2n \cdot 2^s$.
- Thus there exists an integer $t_0 \in \{2, 3, \dots, 2n \cdot 2^s + 2\}$ such that $q(t_0, z) \not\equiv 0$ as a polynomial in $z$.
- Set $g(z) = C(y_1(t_0), \dots, y_n(t_0), z) = q(t_0, z) M_n(y_1(t_0), \dots, y_n(t_0), z) \in \mathbb{Z}[z]$. Since $M_n$ is monic in $z$, $g \not\equiv 0$.
- Constructing $t_0$ by binary expansion takes $O(\log t_0) = O(s + \log n)$ constant-free SLP gates, constructing $y_1(t_0), \dots, y_n(t_0)$ takes $O(n)$ gates, and evaluating $C$ takes $s$ gates, giving total constant-free SLP size $O(s + n) = \operatorname{poly}(n)$.
- Yet $g(z)$ vanishes at all $2^n$ integers $\rho_\varepsilon = 1 + \sum_{i=1}^n y_i(t_0) r_{i,\varepsilon}$ ($r_{i,0} = t_0^i$, $r_{i,1} = 1 - t_0^i$, $\varepsilon \in \{0,1\}^n$). These $2^n$ integers are pairwise distinct: writing $c_i = y_i(t_0)(2t_0^i - 1) = t_0^i(t_0^i - 1)(2t_0^i - 1) > 0$, if $\rho_\varepsilon = \rho_{\varepsilon'}$ with $\varepsilon \neq \varepsilon'$ and $k = \max\{i : \varepsilon_i \neq \varepsilon'_i\}$, then $k = 1$ gives $c_1 = 0$ (impossible), while for $k \ge 2$ (so $t_0^k \ge 4$ and $t_0^3 \ge 8$),
  $$
  c_k = \Bigl|\sum_{i=1}^{k-1} (\varepsilon'_i - \varepsilon_i) c_i\Bigr|
  \le \sum_{i=1}^{k-1} c_i
  < \sum_{i=1}^{k-1} 2 t_0^{3i}
  = \frac{2(t_0^{3k} - t_0^3)}{t_0^3 - 1}
  < \frac{2}{7} t_0^{3k},
  $$
  contradicting $c_k = t_0^{3k}(1 - t_0^{-k})(2 - t_0^{-k}) \ge \frac{3}{4} \cdot \frac{7}{4} t_0^{3k} = \frac{21}{16} t_0^{3k} > \frac{2}{7} t_0^{3k}$.

Thus any $\operatorname{poly}(n)$-size constant-free geometric certificate for $\mathcal{F}_n^{\mathrm{cube}}$ over $\mathbb{Z}$ yields a nonzero polynomial in $\mathbb{Z}[z]$ of constant-free SLP size $\operatorname{poly}(n)$ with $2^n$ distinct integer roots, refuting the Shub–Smale $\tau$-conjecture.
