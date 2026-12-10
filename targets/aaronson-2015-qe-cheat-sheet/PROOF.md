# Disproof of the Aaronson–Ben-David–Kothari Exact Quantum Cheat-Sheet Lower-Bound Conjecture

**Label:** Written proof, internally audited (mechanically verified by exact arithmetic and algebraic statevector simulation in `verify.py` and independent `notes/check-68-verify.py`; blind Pro adversarial audit PASS by `audit-109`; Gate 3 novelty check PASS; not externally peer-reviewed).

## 1. Exact Primary-Source Statement and Main Result

From Scott Aaronson, Shalev Ben-David, and Robin Kothari, *"Separations in Query Complexity Using Cheat Sheets"*, `arXiv:1511.01937v2` (*STOC* 2016, `10.1145/2897518.2897644`), Section 5 (`cheat37_arXiv_v2.tex`, lines 1536–1580 and Theorem 16 / `thm:cs`, lines 1614–1638):

> **Definition (Certifying function, lines 1536–1546).** Let $f : D \to \{0,1\}$ be a partial function, where $D \subseteq [M]^n$ for some integer $M \ge 2$. A total function $\phi : [M]^n \times \{0,1\}^k \to \{0,1\}$, where $k$ is any positive integer, is a *certifying function* for $f$ if:
> 1. $\forall x \notin D,\; \phi(x, y) = 0$;
> 2. $\forall x \in [M]^n,\; \forall y \in \{0,1\}^k$, if $y_1 \neq f(x)$ then $\phi(x, y) = 0$ *(for $x \in D$; for $x \notin D$ condition 1 already gives $\phi(x,y) = 0$)*;
> 3. $\forall x \in D,\; \exists y \in \{0,1\}^k$ such that $\phi(x, y) = 1$;
> 4. $\forall x \in [M]^n,\; \phi(x, 0^k) = 0$.

> **Definition (Cheat sheet version of $f$, lines 1564–1580).** Let $f : D \to \{0,1\}$ be a partial function with $D \subseteq [M]^n$, let $c = \lceil 10 \log D(f) \rceil$ *(where $\log = \log_2$ so $2^c \ge D(f)^{10}$, line 1882)*, and let $\phi : [M]^n \times \{0,1\}^k \to \{0,1\}$ be a certifying function for $f$. The *cheat sheet version of $f$ with respect to $\phi$*, denoted $f_{\mathrm{CS}_\phi} : ([M]^n)^c \times ((\{0,1\}^k)^c)^{2^c} \to \{0,1\}$, takes an input $(X, Y_1, \dots, Y_{2^c})$ with $X = (x^1, \dots, x^c) \in ([M]^n)^c$ and $Y_j \in (\{0,1\}^k)^c$, and outputs $1$ if and only if:
> 1. $\forall i \in [c],\; x^i \in D$; and
> 2. letting $\ell \in [2^c]$ be the positive integer encoded by the binary string $(f(x^1), \dots, f(x^c))$ (with $0^c \mapsto 1$ and $1^c \mapsto 2^c$) and $Y_\ell = (y^1, \dots, y^c)$, we have $\phi(x^i, y^i) = 1$ for all $i \in [c]$.

> **Conjecture (`thm:cs`, lines 1614–1628 & 1635–1638).** For every partial Boolean function $f : D \to \{0,1\}$ ($D \subseteq \{0,1\}^n$) and certifying function $\phi$ for $f$:
> $$Q_E(f_{\mathrm{CS}_\phi}) = \widetilde{\Omega}\bigl(Q_E(f) + Q_E(\phi)\bigr),$$
> matching the upper bound $Q_E(f_{\mathrm{CS}_\phi}) = \widetilde{O}(Q_E(f) + Q_E(\phi))$ of `lem:upper`. Here $u = \widetilde{O}(v)$ denotes $u = O(v \log^\kappa v)$ (or polylog in the input size) for some constant $\kappa$, and $u = \widetilde{\Omega}(v)$ denotes $u = \Omega(v / \log^\kappa v)$ (lines 407–410).

While `lem:lower` of ABK16 establishes $Q_E(f_{\mathrm{CS}_\phi}) \ge Q_E(\phi)$ unconditionally, we **refute** the conjectured lower bound $Q_E(f_{\mathrm{CS}_\phi}) = \widetilde{\Omega}(Q_E(f) + Q_E(\phi))$ by an explicit polynomial gap of exponent $2/3$:

### Main Theorem (Unconditional Disproof)
For every integer $r \ge 2$, there exists an explicit partial Boolean function $f_r : D_r \to \{0,1\}$ on $N_r = 10 r^3$ bits ($D_r \subseteq \{0,1\}^{N_r}$) and an explicit total certifying function $\phi_r : \{0,1\}^{N_r} \times \{0,1\}^{K_r} \to \{0,1\}$ with $K_r = 2 + 9r(1 + r\lceil \log_2 r \rceil)$ satisfying all four axioms of the certifying-function definition, such that for $f_{r,\mathrm{CS}_{\phi_r}}$ with $c = \lceil 10 \log_2 D(f_r) \rceil$ (and indeed for any integer $c \ge 1$ with $c = O(\log r)$, covering both $\log_2$ and $\ln$):

1. **Exact quantum lower bound on $f_r$:**
   $$Q_E(f_r) \;\ge\; \frac{1}{2}\,\deg(f_r) \;\ge\; \frac{1}{2}(r + 1) r^2 \;>\; \frac{1}{2}\,r^3.$$
2. **Deterministic (and exact quantum) upper bound on $\phi_r$:**
   $$Q_E(\phi_r) \;\le\; D(\phi_r) \;\le\; K_r + 9 r^2 \;=\; 2 + 9r + 9r^2\bigl(\lceil \log_2 r \rceil + 1\bigr) \;=\; O(r^2 \log r).$$
3. **Exact quantum upper bound on $f_{r,\mathrm{CS}_{\phi_r}}$:** Letting $k$ be the smallest odd integer satisfying $(4/5)^k \le 1/c$ (so $k = O(\log c) = O(\log\log r)$),
   $$Q_E(f_{r,\mathrm{CS}_{\phi_r}}) \;\le\; 3 c k r^2 + 3 c (K_r + 9 r^2) \;=\; O(r^2 \log^2 r) \;=\; O\!\Bigl(Q_E(f_r)^{2/3} \log^2 Q_E(f_r)\Bigr).$$

In particular, letting $M_{\mathrm{CS}} = c N_r + 2^c c K_r = \mathrm{poly}(r)$ denote the total input bit-length of $f_{r,\mathrm{CS}_{\phi_r}}$, we have $\log M_{\mathrm{CS}} = \Theta(\log r)$ and
$$\frac{Q_E(f_{r,\mathrm{CS}_{\phi_r}})}{Q_E(f_r) + Q_E(\phi_r)} \;=\; O\!\left(\frac{\log^2 r}{r}\right) \;=\; o\!\left(\frac{1}{(\log M_{\mathrm{CS}})^\kappa}\right)$$
for every constant $\kappa \ge 0$. Concretely, already at $r = 10^6$, $Q_E(f_r) \ge 500{,}000{,}500{,}000{,}000{,}000$ while $Q_E(f_{r,\mathrm{CS}_{\phi_r}}) \le 413{,}328{,}017{,}064{,}003{,}792 < Q_E(f_r)$. Thus the conjecture $Q_E(f_{\mathrm{CS}_\phi}) = \widetilde{\Omega}(Q_E(f) + Q_E(\phi))$ is **false**.

---

## 2. Quantum Query Model Preliminaries

We work in the standard quantum query complexity model of Buhrman–de Wolf (2002), cited in ABK16 Section 2.2 (lines 470–482). For a Boolean input $Z \in \{0,1\}^M$, a $T$-query quantum algorithm applies a sequence $U_T O_Z U_{T-1} O_Z \cdots O_Z U_1 O_Z U_0 |0\rangle$ on a finite-dimensional Hilbert space, where $U_0, \dots, U_T$ are arbitrary input-independent unitary operators and $O_Z$ is the standard bit-flip input oracle
$$O_Z |q, b, w\rangle = |q, b \oplus Z_q, w\rangle \qquad (q \in [M],\; b \in \{0,1\}).$$
There are no intermediate measurements; at the end, a single output qubit is measured in the computational basis $\{|0\rangle, |1\rangle\}$. The algorithm computes a (partial or total) Boolean function $F : D \to \{0,1\}$ *exactly* if it outputs $F(Z)$ with probability $1$ on every $Z \in D$, and $Q_E(F)$ is the minimum $T$ for which such an algorithm exists.

- **Exact equivalence with the phase oracle.** Under the alternative phase-oracle convention $O_Z^\pm |q, w\rangle = (-1)^{Z_q} |q, w\rangle$ (with dummy index $q = 0$, $Z_0 = 0$), one bit-flip call $O_Z |q, b\rangle = |q, b \oplus Z_q\rangle$ is simulated by **exactly one** call to $O_Z^\pm$ (conjugate $|b\rangle$ by Hadamard $H$, conditionally swap $q$ with an ancilla $|0\rangle$ when $b'=0$, apply $O_Z^\pm$, un-swap, apply $H$ on $|b\rangle$). Thus our query count is identical under both conventions.
- **Unitary gate set.** As in Buhrman–de Wolf (2002), Beals–Buhrman–Cleve–Mosca–de Wolf (2001), Brassard–Høyer–Mosca–Tapp (2002), and ABK16, query complexity charges only oracle calls $O_Z$ and allows arbitrary input-independent unitaries. Our algorithm uses only standard discrete Fourier / uniform-superposition unitaries, reversible Boolean permutations, and one input-independent single-qubit algebraic rotation $R_\theta$ with amplitudes $\sqrt{1/(4 p_k^c)}$ and $\sqrt{1 - 1/(4 p_k^c)}$ (fixed purely by $(c, k)$ before seeing the input). Gate-set compilation over a finite universal gate set is outside the query complexity model and is not claimed.

---

## 3. Construction of $(f_r, \phi_r)$ and Verification of the Four Axioms

Fix an integer $r \ge 2$, and set $b := \lceil \log_2 r \rceil \ge 1$ (so $2^{b-1} < r \le 2^b$).

### 3.1. The Weight-Padded Threshold Outer Function $g_r$
Partition the index set $[10r] = \{1, \dots, 10r\}$ into three disjoint blocks:
$$A := \{1, \dots, r\}, \qquad B := \{r + 1, \dots, 9r\}, \qquad C := \{9r + 1, \dots, 10r\},$$
of sizes $|A| = r$, $|B| = 8r$, $|C| = r$. For $z \in \{0,1\}^{10r}$, write $|z_A| := \sum_{j \in A} z_j$, $|z_B| := \sum_{j \in B} z_j$, and $|z_C| := \sum_{j \in C} z_j$. Define
$$D_{g_r, 0} := \bigl\{z \in \{0,1\}^{10r} : |z_A| + |z_B| = r\bigr\}, \qquad D_{g_r, 1} := \bigl\{z \in \{0,1\}^{10r} : |z_B| + |z_C| = 8r\bigr\},$$
with $D_{g_r} := D_{g_r, 0} \cup D_{g_r, 1}$ and $g_r : D_{g_r} \to \{0,1\}$ defined by $g_r(z) = 0$ on $D_{g_r, 0}$ and $g_r(z) = 1$ on $D_{g_r, 1}$.

*Well-definedness:* On $D_{g_r, 0}$, $|z_B| \le |z_A| + |z_B| = r$. On $D_{g_r, 1}$, $|z_B| = 8r - |z_C| \ge 8r - r = 7r > r$. Hence $D_{g_r, 0} \cap D_{g_r, 1} = \emptyset$, and both sets are nonempty (e.g., $z_A = 1^r, z_B = 0^{8r}, z_C = 0^r \in D_{g_r, 0}$ and $z_A = 0^r, z_B = 1^{8r}, z_C = 0^r \in D_{g_r, 1}$).

### 3.2. The Inner Function $h_r$ and Composed Partial Function $f_r = g_r \circ h_r$
Let $h_r : \{0,1\}^{r^2} \to \{0,1\}$ be $\mathrm{AND}_r \circ \mathrm{OR}_r$: viewing $y \in \{0,1\}^{r^2}$ as an $r \times r$ Boolean matrix $(y_{u, v})_{u, v \in \{0, \dots, r-1\}}$,
$$h_r(y) := \bigwedge_{u=0}^{r-1} \bigvee_{v=0}^{r-1} y_{u, v}.$$
Define the partial Boolean function $f_r := g_r \circ h_r : D_r \to \{0,1\}$ on $N_r := 10 r^3$ bits: viewing $x = (x^{(1)}, \dots, x^{(10r)}) \in (\{0,1\}^{r^2})^{10r}$, set $z(x) := (h_r(x^{(1)}), \dots, h_r(x^{(10r)})) \in \{0,1\}^{10r}$,
$$D_{r, 0} := \bigl\{x \in \{0,1\}^{N_r} : z(x) \in D_{g_r, 0}\bigr\}, \qquad D_{r, 1} := \bigl\{x \in \{0,1\}^{N_r} : z(x) \in D_{g_r, 1}\bigr\},$$
$D_r := D_{r, 0} \cup D_{r, 1}$, and $f_r(x) := g_r(z(x))$ for $x \in D_r$. Since $h_r(0^{r^2}) = 0$ and $h_r(1^{r^2}) = 1$, $D_{r, 0}$ and $D_{r, 1}$ are disjoint and nonempty.

### 3.3. The Explicit Bit-Level Certifying Function $\phi_r$
Set $K_r := 2 + 9r(1 + rb)$. Format any bit-string $y \in \{0,1\}^{K_r}$ as:
- bit $y_1 \in \{0,1\}$ (claimed value of $f_r(x)$);
- bit $y_2 \in \{0,1\}$ (nontriviality validity flag);
- $9r$ blocks $(c_t, w_t)_{t=1}^{9r}$, where $c_t \in \{0,1\}$ and $w_t \in \{0,1\}^{rb}$ is partitioned into $r$ chunks of $b$ bits each, decoding big-endian unsigned integers $\mathrm{dec}(w_t, u) \in \{0, \dots, 2^b - 1\}$ for $u \in \{0, \dots, r-1\}$.

Define the total function $\phi_r : \{0,1\}^{N_r} \times \{0,1\}^{K_r} \to \{0,1\}$ to output $1$ if and only if all of the following hold:
1. $y_2 = 1$;
2. Setting the block-index offset $\sigma := 0$ and target weight $W := r$ if $y_1 = 0$, or $\sigma := r$ and $W := 8r$ if $y_1 = 1$ (so $\{ \sigma + 1, \dots, \sigma + 9r \}$ is $A \cup B$ when $y_1 = 0$ and $B \cup C$ when $y_1 = 1$), we have $\sum_{t=1}^{9r} c_t = W$;
3. For every $t \in [9r]$, letting $j_t := \sigma + t$:
   - if $c_t = 0$: $p := \mathrm{dec}(w_t, 0)$ satisfies $p < r$ and $x^{(j_t)}_{p, u} = 0$ for all $u \in \{0, \dots, r-1\}$;
   - if $c_t = 1$: for every $u \in \{0, \dots, r-1\}$, $q_u := \mathrm{dec}(w_t, u)$ satisfies $q_u < r$ and $x^{(j_t)}_{u, q_u} = 1$.

### Lemma 1 (Certifying-Function Axioms for $\phi_r$)
For every integer $r \ge 2$, $\phi_r$ is a valid certifying function for $f_r$, satisfying Axioms 1–4 of ABK16 Section 5.

**Proof.**
Suppose $\phi_r(x, y) = 1$. For each $t \in [9r]$ with $j_t = \sigma + t$:
- if $c_t = 0$, condition (3) exhibits a row $p \in \{0, \dots, r-1\}$ of $x^{(j_t)}$ that is all-$0$, hence $h_r(x^{(j_t)}) = 0 = c_t$;
- if $c_t = 1$, condition (3) exhibits a $1$-entry $(u, q_u)$ in every row $u \in \{0, \dots, r-1\}$ of $x^{(j_t)}$, hence $h_r(x^{(j_t)}) = 1 = c_t$.

Therefore:
- If $y_1 = 0$, then $|z(x)_A| + |z(x)_B| = \sum_{t=1}^{9r} h_r(x^{(t)}) = \sum_{t=1}^{9r} c_t = r$, so $x \in D_{r, 0} \subseteq D_r$ and $f_r(x) = 0 = y_1$.
- If $y_1 = 1$, then $|z(x)_B| + |z(x)_C| = \sum_{t=1}^{9r} h_r(x^{(r+t)}) = \sum_{t=1}^{9r} c_t = 8r$, so $x \in D_{r, 1} \subseteq D_r$ and $f_r(x) = 1 = y_1$.

This establishes **Axiom 1** ($x \notin D_r \implies \phi_r(x, y) = 0$) and **Axiom 2** ($x \in D_r$ and $y_1 \neq f_r(x) \implies \phi_r(x, y) = 0$).

For **Axiom 3**, let $x \in D_r$. Set $y_1 = f_r(x)$ and $y_2 = 1$, with $\sigma = 0$ if $f_r(x) = 0$ and $\sigma = r$ if $f_r(x) = 1$. For each $t \in [9r]$ and $j_t = \sigma + t$, set $c_t = h_r(x^{(j_t)})$. By definition of $D_{r, f_r(x)}$, $\sum_{t=1}^{9r} c_t$ equals $r$ (if $y_1 = 0$) or $8r$ (if $y_1 = 1$). If $c_t = 0$, $h_r(x^{(j_t)}) = 0$ implies there exists a row $p \in \{0, \dots, r-1\}$ with all entries $0$; encode $p$ in the first $b$ bits of $w_t$ (and $0$ in the remaining $(r-1)b$ bits). If $c_t = 1$, $h_r(x^{(j_t)}) = 1$ implies every row $u \in \{0, \dots, r-1\}$ contains a column $q_u \in \{0, \dots, r-1\}$ with $x^{(j_t)}_{u, q_u} = 1$; encode $(q_0, \dots, q_{r-1})$ in $w_t$. Because $2^b \ge r$, all indices fit in $b$ bits, and $\phi_r(x, y) = 1$.

For **Axiom 4**, if $y = 0^{K_r}$ then $y_2 = 0 \neq 1$, so $\phi_r(x, 0^{K_r}) = 0$ for all $x \in \{0,1\}^{N_r}$. $\square$

### Lemma 2 (Deterministic Query Complexity of $\phi_r$ and Bounds on $D(f_r)$ and $c$)
For every integer $r \ge 2$:
1. $Q_E(\phi_r) \le D(\phi_r) \le K_r + 9 r^2 = 2 + 9r + 9 r^2(\lceil \log_2 r \rceil + 1) = O(r^2 \log r)$.
2. $D(f_r) \le N_r = 10 r^3$, and once Corollary 5 is established below, $D(f_r) \ge Q_E(f_r) \ge \frac{1}{2}(r+1)r^2 \ge 6$. Hence $c = \lceil 10 \log_2 D(f_r) \rceil$ satisfies $26 \le c \le \lceil 10 \log_2(10 r^3) \rceil = O(\log r)$.

**Proof.**
To evaluate $\phi_r(x, y)$ deterministically, query all $K_r$ bits of $y$, then for each $t \in [9r]$ query the $r$ bits of block $x^{(j_t)}$ specified by $(c_t, w_t)$ (if a decoded index is $\ge r$, query dummy coordinate $(0, 0)$ of block $x^{(j_t)}$ and mark the check invalid). This uses exactly $K_r + 9r^2$ queries on every input $(x, y)$. For (2), $D(f_r) \le N_r$ is trivial by querying all $N_r$ bits of $x$, and $D(f_r) \ge Q_E(f_r) \ge 6$ for $r \ge 2$ implies $\log_2 D(f_r) > 2.5$, so $c \ge 26$. $\square$

---

## 4. Exact Quantum Lower Bound on $f_r$

We prove $Q_E(f_r) \ge \frac{1}{2}(r+1)r^2$ via two completely self-contained polynomial-degree lemmas.

### Lemma 3 ($\deg(g_r) \ge r + 1$)
For every integer $r \ge 1$, every real multilinear polynomial $p : \{0,1\}^{10r} \to \mathbb{R}$ satisfying $p(z) = 0$ on $D_{g_r, 0}$ and $p(z) = 1$ on $D_{g_r, 1}$ has degree $\deg(p) \ge r + 1$.

**Proof.**
Let $d := \deg(p)$, and symmetrize $p$ over the product of symmetric groups $S_r \times S_{8r} \times S_r$ acting independently on coordinates $A, B, C$:
$$q(a, b, c) := \frac{1}{r!\,(8r)!\,r!} \sum_{\pi_A \in S_r} \sum_{\pi_B \in S_{8r}} \sum_{\pi_C \in S_r} p\bigl(\pi_A(z_A),\, \pi_B(z_B),\, \pi_C(z_C)\bigr)$$
for any $z \in \{0,1\}^{10r}$ with $(|z_A|, |z_B|, |z_C|) = (a, b, c)$. For any multilinear monomial $\prod_{i \in I_A} z_{A,i} \prod_{j \in I_B} z_{B,j} \prod_{m \in I_C} z_{C,m}$ with $|I_A| = d_A, |I_B| = d_B, |I_C| = d_C$ and $d_A + d_B + d_C \le d$, its average over $S_r \times S_{8r} \times S_r$ equals
$$\frac{\binom{a}{d_A}}{\binom{r}{d_A}} \cdot \frac{\binom{b}{d_B}}{\binom{8r}{d_B}} \cdot \frac{\binom{c}{d_C}}{\binom{r}{d_C}},$$
where $\binom{x}{m} := x(x-1)\cdots(x-m+1)/m!$ is a polynomial of degree $m$. By linearity, $q \in \mathbb{R}[a, b, c]$ is a real trivariate polynomial of total degree $\le d$ satisfying:
- $q(a, b, c) = 0$ for all $(a, b, c) \in \{0,\dots,r\} \times \{0,\dots,8r\} \times \{0,\dots,r\}$ with $a + b = r$;
- $q(a, b, c) = 1$ for all $(a, b, c) \in \{0,\dots,r\} \times \{0,\dots,8r\} \times \{0,\dots,r\}$ with $b + c = 8r$.

Assume for contradiction that $d \le r$.
1. Fix any $b \in \{0, \dots, r\}$ and set $a = r - b \in \{0, \dots, r\}$. The univariate polynomial $c \mapsto q(r - b, b, c)$ has degree $\le d \le r$ and vanishes at the $r + 1$ distinct integers $c \in \{0, \dots, r\}$; hence $q(r - b, b, c) = 0$ for all $c \in \mathbb{R}$.
2. Fix any $c \in \mathbb{R}$. By Step 1, the univariate polynomial $b \mapsto q(r - b, b, c)$ has degree $\le d \le r$ and vanishes at the $r + 1$ distinct integers $b \in \{0, \dots, r\}$; hence $q(r - b, b, c) = 0$ for all $(b, c) \in \mathbb{R}^2$.
3. Viewing $q(a, b, c)$ as a polynomial in $a$ with coefficients in the ring $\mathbb{R}[b, c]$, polynomial division by the monic linear factor $a - (r - b) = a + b - r$ gives
   $$q(a, b, c) = (a + b - r)\,u(a, b, c) + w(b, c)$$
   with $u \in \mathbb{R}[a, b, c]$ and $w \in \mathbb{R}[b, c]$. Evaluating at $a = r - b$ yields $w(b, c) = q(r - b, b, c) = 0$ for all $(b, c) \in \mathbb{R}^2$, so $w \equiv 0$ in $\mathbb{R}[b, c]$ and
   $$q(a, b, c) = (a + b - r)\,u(a, b, c) \qquad \text{in } \mathbb{R}[a, b, c].$$
4. Substitute $b = 7r \in \{0, \dots, 8r\}$ and $c = r \in \{0, \dots, r\}$, so $b + c = 8r$. For every $a \in \{0, \dots, r\}$, we obtain
   $$(a + 6r)\,u(a, 7r, r) = q(a, 7r, r) = 1.$$
   The univariate polynomial $a \mapsto (a + 6r)\,u(a, 7r, r) - 1$ has degree $\le d \le r$ and vanishes at the $r + 1$ distinct points $a \in \{0, \dots, r\}$, so $(a + 6r)\,u(a, 7r, r) \equiv 1$ identically in $\mathbb{R}[a]$. Evaluating at $a = -6r$ gives $0 = 1$, a contradiction.

Hence $\deg(g_r) \ge r + 1$. $\square$

### Lemma 4 (Exact Dual-Measure Composition for $h_r = \mathrm{AND}_r \circ \mathrm{OR}_r$)
For every integer $r \ge 1$ and every partial Boolean function $g : D_g \to \{0,1\}$ ($D_g \subseteq \{0,1\}^m$),
$$\deg(g \circ h_r) \;\ge\; \deg(g) \cdot r^2.$$

**Proof.**
First evaluate the top Fourier sum of $h_r$ over $\{0,1\}^{r^2}$: for a single row $v \in \{0,1\}^r$, $\mathrm{OR}_r(v) = 1 - \mathbf{1}[v = 0^r]$ satisfies
$$\sum_{v \in \{0,1\}^r} (-1)^{|v|}\,\mathrm{OR}_r(v) = \sum_{v \in \{0,1\}^r} (-1)^{|v|} - (-1)^0 = (1 - 1)^r - 1 = -1.$$
Since $h_r(y) = \prod_{u=0}^{r-1} \mathrm{OR}_r(y^{(u)})$ factors across the $r$ disjoint rows,
$$S_r := \sum_{y \in \{0,1\}^{r^2}} (-1)^{|y|}\,h_r(y) = \prod_{u=0}^{r-1} \left(\sum_{v \in \{0,1\}^r} (-1)^{|v|}\,\mathrm{OR}_r(v)\right) = (-1)^r \neq 0.$$

Define two signed measures $\mu_0, \mu_1 : \{0,1\}^{r^2} \to \mathbb{R}$ by
$$\mu_1(y) := \frac{(-1)^{|y|}\,h_r(y)}{(-1)^r}, \qquad \mu_0(y) := -\frac{(-1)^{|y|}\,(1 - h_r(y))}{(-1)^r}.$$
They satisfy four immediate identities:
1. $\mathrm{supp}(\mu_1) \subseteq h_r^{-1}(1)$ and $\mathrm{supp}(\mu_0) \subseteq h_r^{-1}(0)$;
2. $\sum_{y \in \{0,1\}^{r^2}} \mu_1(y) = S_r / (-1)^r = 1$;
3. $\sum_{y \in \{0,1\}^{r^2}} \mu_0(y) = -\bigl((1-1)^{r^2} - S_r\bigr) / (-1)^r = 1$;
4. $\mu_1(y) - \mu_0(y) = (-1)^r (-1)^{|y|}$ for every $y \in \{0,1\}^{r^2}$.

Now let $P : \{0,1\}^{m r^2} \to \mathbb{R}$ be any real polynomial of degree $d$ representing $g \circ h_r$ on its domain. Reducing modulo $x_e^2 - x_e$, we may assume $P$ is multilinear of degree $\le d$. Define $\widetilde{P} : \{0,1\}^m \to \mathbb{R}$ by
$$\widetilde{P}(z_1, \dots, z_m) := \sum_{y^{(1)}, \dots, y^{(m)} \in \{0,1\}^{r^2}} \left(\prod_{j=1}^{m} \mu_{z_j}(y^{(j)})\right) P(y^{(1)}, \dots, y^{(m)}).$$

*Exact representation of $g$:* For any $z \in D_g$, whenever $\prod_{j=1}^m \mu_{z_j}(y^{(j)}) \neq 0$, property (1) forces $h_r(y^{(j)}) = z_j$ for all $j \in [m]$, so $(y^{(1)}, \dots, y^{(m)}) \in \mathrm{dom}(g \circ h_r)$ and $P(y^{(1)}, \dots, y^{(m)}) = g(z)$. Using properties (2)–(3),
$$\widetilde{P}(z) = g(z) \prod_{j=1}^{m} \left(\sum_{y \in \{0,1\}^{r^2}} \mu_{z_j}(y)\right) = g(z) \cdot 1^m = g(z).$$

*Degree bound:* For $z_j \in \{0, 1\}$, write $\mu_{z_j}(y) = \mu_0(y) + z_j (\mu_1(y) - \mu_0(y)) = \mu_0(y) + z_j (-1)^r (-1)^{|y|}$. By linearity, it suffices to bound $\deg(\widetilde{M})$ for a single multilinear monomial $M(y) = \prod_{j=1}^m M_j(y^{(j)})$ of degree $\sum_{j=1}^m |E_j| \le d$, where $M_j(y) = \prod_{e \in E_j} y_e$ ($E_j \subseteq [r^2]$):
$$\widetilde{M}(z) = \prod_{j=1}^{m} \left(\sum_{y \in \{0,1\}^{r^2}} \mu_0(y)\,M_j(y) \;+\; z_j (-1)^r \sum_{y \in \{0,1\}^{r^2}} (-1)^{|y|}\,M_j(y)\right).$$
For any proper subset $E_j \subsetneq [r^2]$, choose a coordinate $e^* \in [r^2] \setminus E_j$; pairing each $y \in \{0,1\}^{r^2}$ with $y \oplus e^*$ leaves $M_j(y)$ unchanged and negates $(-1)^{|y|}$, so $\sum_y (-1)^{|y|} M_j(y) = 0$. Consequently, the $j$-th factor of $\widetilde{M}(z)$ depends on $z_j$ only if $|E_j| = r^2$. The number of indices $j \in [m]$ with $|E_j| = r^2$ is at most $\lfloor d / r^2 \rfloor$, whence $\deg(\widetilde{M}) \le \lfloor d / r^2 \rfloor$ and therefore $\deg(\widetilde{P}) \le \lfloor d / r^2 \rfloor$.

Since $\widetilde{P}$ represents $g$ on $D_g$, we obtain $\deg(g) \le \deg(\widetilde{P}) \le d / r^2$, i.e., $\deg(g \circ h_r) \ge \deg(g) \cdot r^2$. $\square$

### Corollary 5 (Exact Quantum Lower Bound on $f_r$)
For every integer $r \ge 2$,
$$Q_E(f_r) \;\ge\; \frac{1}{2}\,\deg(f_r) \;\ge\; \frac{1}{2}(r + 1) r^2 \;>\; \frac{1}{2}\,r^3.$$

**Proof.**
By the polynomial method (Beals–Buhrman–Cleve–Mosca–de Wolf, *JACM* 2001; ABK16 line 218), the acceptance probability of any $T$-query quantum algorithm is a real multilinear polynomial of degree at most $2T$; an exact algorithm for $f_r$ has acceptance polynomial equal to $f_r(x)$ for all $x \in D_r$, so $2 Q_E(f_r) \ge \deg(f_r)$. Combining Lemmas 3 and 4 gives $\deg(f_r) = \deg(g_r \circ h_r) \ge (r + 1) r^2$. $\square$

---

## 5. Exact Quantum Algorithm for $f_{r,\mathrm{CS}_{\phi_r}}$

We now construct an explicit exact quantum query algorithm $\mathcal{Q}_{\mathrm{CS}}$ deciding the total cheat-sheet function $f_{r,\mathrm{CS}_{\phi_r}}$ for any integer $c \ge 1$ (in particular $c = \lceil 10 \log_2 D(f_r) \rceil$).

### Lemma 6 (Single-Copy Unitary $U_x$ with Exact Constant Correct-Answer Probability $4/5$)
For every integer $r \ge 2$, there is an $r^2$-query unitary $U_x$ acting on registers $(J, B, O)$ (with $J$ of dimension $10r$, $B$ of $r^2$ qubits, and $O$ of dimension $3$ with basis $\{|0\rangle, |1\rangle, |\bot\rangle\}$) such that for **every** $x \in \{0,1\}^{N_r}$ (whether in $D_r$ or not), letting $P_o(x) := \|(I_{JB} \otimes |o\rangle\langle o|_O) U_x |1\rangle_J |0^{r^2}\rangle_B |0\rangle_O\|^2$:
1. $P_0(x) + P_1(x) + P_\bot(x) = 1$;
2. For every $x \in D_{r, 0}$, $P_0(x) = 4/5$ (identically independent of $x$);
3. For every $x \in D_{r, 1}$, $P_1(x) = 4/5$ (identically independent of $x$).

*(Note: $P_1(x)$ varies on $D_{r, 0}$ and $P_0(x)$ varies on $D_{r, 1}$, which prevents directly using $U_x$ to compute $f_r$ exactly without a cheat sheet.)*

**Proof.**
Define $U_x$ starting from $|1\rangle_J |0^{r^2}\rangle_B |0\rangle_O$ in three steps:
1. *(0 queries)* Apply an input-independent unitary $F$ on $J$ (e.g. $\mathrm{QFT}_{10r}$) mapping $|1\rangle_J \mapsto \frac{1}{\sqrt{10r}} \sum_{j=1}^{10r} |j\rangle_J$.
2. *($r^2$ queries)* For $m = 1, \dots, r^2$, compute the address $q(j, m) = (j - 1) r^2 + m$ into an auxiliary address register, apply one call to $O_x$ XORing $x_{q(j,m)} = x^{(j)}_m$ into the $m$-th qubit of $B$, and uncompute the address register. The state becomes $\frac{1}{\sqrt{10r}} \sum_{j=1}^{10r} |j\rangle_J |x^{(j)}\rangle_B |0\rangle_O$.
3. *(0 queries)* Apply the input-independent permutation unitary $V_{\mathrm{out}} |j\rangle_J |u\rangle_B |o\rangle_O = |j\rangle_J |u\rangle_B |o \oplus_3 \tau(j, h_r(u))\rangle_O$ (identifying $\{0, 1, \bot\}$ with $\mathbb{Z}_3$), where $\tau : [10r] \times \{0,1\} \to \{0, 1, \bot\}$ is defined by:
   $$\tau(j, v) := \begin{cases} 0 & \text{if } j \in A \cup B \text{ and } v = 0, \\ 1 & \text{if } j \in B \cup C \text{ and } v = 1, \\ \bot & \text{if } (j \in A \text{ and } v = 1) \text{ or } (j \in C \text{ and } v = 0). \end{cases}$$

The resulting state is
$$U_x |1, 0^{r^2}, 0\rangle = \frac{1}{\sqrt{10r}} \sum_{j=1}^{10r} |j\rangle_J |x^{(j)}\rangle_B \bigl|\tau(j, z_j)\bigr\rangle_O,$$
where $z_j = h_r(x^{(j)})$ is well-defined for all $x \in \{0,1\}^{N_r}$ because $h_r$ is total. Since the basis states $|j\rangle_J$ are mutually orthogonal,
$$P_0(x) = \frac{1}{10r}\,\#\bigl\{j \in A \cup B : z_j = 0\bigr\} = \frac{9r - (|z_A| + |z_B|)}{10r}, \qquad P_1(x) = \frac{1}{10r}\,\#\bigl\{j \in B \cup C : z_j = 1\bigr\} = \frac{|z_B| + |z_C|}{10r}.$$
If $x \in D_{r, 0}$ then $|z_A| + |z_B| = r$, giving $P_0(x) = 8r / (10r) = 4/5$. If $x \in D_{r, 1}$ then $|z_B| + |z_C| = 8r$, giving $P_1(x) = 8r / (10r) = 4/5$. Unitarity of $U_x$ gives $P_0(x) + P_1(x) + P_\bot(x) = 1$ for all $x \in \{0,1\}^{N_r}$, and $U_x$ makes exactly $r^2$ queries. $\square$

### Lemma 7 ($k$-Fold Strict-Threshold Voting $U_x^{(k)}$ and Elementary Tail Bound)
Let $k \ge 1$ be any odd integer, and define
$$p_k := \sum_{j=(k+1)/2}^{k} \binom{k}{j} \left(\frac{4}{5}\right)^j \left(\frac{1}{5}\right)^{k-j}.$$
There is a $k r^2$-query unitary $U_x^{(k)}$ with a 3-level output register $W$ (basis $\{|0\rangle, |1\rangle, |\bot\rangle\}$) such that:
1. For every $x \in D_{r, 0}$, $\|(I \otimes |0\rangle\langle 0|_W) U_x^{(k)} |0\rangle\|^2 = p_k$;
2. For every $x \in D_{r, 1}$, $\|(I \otimes |1\rangle\langle 1|_W) U_x^{(k)} |0\rangle\|^2 = p_k$;
3. $1 - p_k \le \frac{1}{2} (4/5)^k$. Consequently, if $k$ is the smallest odd integer satisfying $(4/5)^k \le 1/c$ (so $k \le 2 \lceil \frac{\ln c}{2 \ln(5/4)} \rceil + 1 = O(\log c)$), then
   $$p_k^c \;\ge\; \frac{1}{2} \;>\; \frac{1}{4}.$$

**Proof.**
Apply $U_x^{\otimes k}$ on $k$ independent workspaces ($k r^2$ queries), then apply the input-independent permutation unitary $V_{\mathrm{maj}}$ on $(O_1, \dots, O_k, W)$ mapping
$$|o_1, \dots, o_k\rangle |w\rangle_W \;\longmapsto\; |o_1, \dots, o_k\rangle \bigl|w \oplus_3 \mathrm{vote}(o_1, \dots, o_k)\bigr\rangle_W,$$
where, setting $N_0(o) := \#\{t \in [k] : o_t = 0\}$ and $N_1(o) := \#\{t \in [k] : o_t = 1\}$,
$$\mathrm{vote}(o) := \begin{cases} 0 & \text{if } N_0(o) > k/2, \\ 1 & \text{if } N_1(o) > k/2, \\ \bot & \text{otherwise.} \end{cases}$$
Because every $o_t \in \{0, 1, \bot\}$, we always have $N_0(o) + N_1(o) \le k$, so the two conditions $N_0(o) > k/2$ and $N_1(o) > k/2$ are **mutually exclusive** and $\mathrm{vote}$ is well-defined.

Starting from $|0\rangle_W$, the squared norm of the projection onto $|0\rangle_W$ equals
$$\sum_{\substack{o \in \{0,1,\bot\}^k \\ N_0(o) > k/2}} \prod_{t=1}^k P_{o_t}(x) \;=\; \sum_{j=(k+1)/2}^{k} \binom{k}{j}\, P_0(x)^j \bigl(P_1(x) + P_\bot(x)\bigr)^{k-j} \;=\; \sum_{j=(k+1)/2}^{k} \binom{k}{j}\, P_0(x)^j \bigl(1 - P_0(x)\bigr)^{k-j},$$
which depends **only** on $P_0(x)$ and not on how $1 - P_0(x)$ splits between $P_1(x)$ and $P_\bot(x)$. For $x \in D_{r, 0}$, $P_0(x) = 4/5$ by Lemma 6, so this equals $p_k$. Symmetrically, for $x \in D_{r, 1}$, the projection onto $|1\rangle_W$ has squared norm $p_k$.

For the tail bound, for every integer $0 \le j \le (k-1)/2$ we have $k/2 - j > 0$ and $(4/5)^j (1/5)^{k-j} = (4/5)^{k/2}(1/5)^{k/2} (1/4)^{k/2 - j} \le (2/5)^k$. Since $k$ is odd, $\sum_{j=0}^{(k-1)/2} \binom{k}{j} = 2^{k-1}$, and therefore
$$1 - p_k \;=\; \sum_{j=0}^{(k-1)/2} \binom{k}{j} \left(\frac{4}{5}\right)^j \left(\frac{1}{5}\right)^{k-j} \;\le\; 2^{k-1} \left(\frac{2}{5}\right)^k \;=\; \frac{1}{2} \left(\frac{4}{5}\right)^k.$$
When $(4/5)^k \le 1/c$, we have $1 - p_k \le \frac{1}{2c}$, so Bernoulli's inequality yields
$$p_k^c = \bigl(1 - (1 - p_k)\bigr)^c \ge 1 - c(1 - p_k) \ge 1 - \frac{1}{2} = \frac{1}{2} > \frac{1}{4}. \qquad \square$$

### Lemma 8 (State Preparation $W_X$, Coherent Verifier $C_{\mathrm{good}}$, and Out-of-Domain / Decoy Soundness)
Fix $r \ge 2$, $c \ge 1$, and $k$ as in Lemma 7 (so $p_k^c \ge 1/2 > 1/4$).
1. Let $\mathcal{H}_1$ be the joint Hilbert space of $c$ independent copies of $U_{x^i}^{(k)}$ (with answer registers $W_1, \dots, W_c$) plus a single dilution ancilla qubit $A_{\mathrm{anc}}$. Define the $c k r^2$-query unitary $W_X$ on $\mathcal{H}_1$ by running $U_{x^1}^{(k)} \otimes \cdots \otimes U_{x^c}^{(k)}$ and applying to $A_{\mathrm{anc}}$ the input-independent single-qubit unitary $R_\theta$ mapping
   $$|0\rangle \;\longmapsto\; \sqrt{1 - \frac{1}{4 p_k^c}}\,|0\rangle \;+\; \sqrt{\frac{1}{4 p_k^c}}\,|1\rangle.$$
   *(Well-defined because $p_k^c \ge 1/2 > 1/4$ implies $0 < \frac{1}{4 p_k^c} \le \frac{1}{2} < 1$.)* Let $|\Psi_X\rangle := W_X |0\rangle_{\mathcal{H}_1}$.

2. For any input $(X, Y) = (x^1, \dots, x^c, Y_1, \dots, Y_{2^c})$ to $f_{r,\mathrm{CS}_{\phi_r}}$, define the Boolean predicate $\chi(w_1, \dots, w_c, a; X, Y) \in \{0,1\}$ on $(w_1, \dots, w_c) \in \{0, 1, \bot\}^c$ and $a \in \{0,1\}$ to equal $1$ if and only if:
   - $a = 1$;
   - $w_i \in \{0, 1\}$ for every $i \in [c]$; and
   - letting $\ell' \in [2^c]$ be the integer encoded by $(w_1, \dots, w_c)$ and $Y_{\ell'} = (y^1, \dots, y^c)$, for every $i \in [c]$ we have **both** $y^i_1 = w_i$ **and** $\phi_r(x^i, y^i) = 1$.

   Let $P_{\mathrm{good}}(X, Y)$ be the diagonal orthogonal projector on $\mathcal{H}_1$ projecting onto computational basis states with $\chi(w_1, \dots, w_c, a; X, Y) = 1$, and let $\gamma(X, Y) := \| P_{\mathrm{good}}(X, Y) |\Psi_X\rangle \|^2$. Then for **every** input $(X, Y)$:
   $$\gamma(X, Y) \;=\; \begin{cases} 0 & \text{if } f_{r,\mathrm{CS}_{\phi_r}}(X, Y) = 0, \\ \dfrac{1}{4} & \text{if } f_{r,\mathrm{CS}_{\phi_r}}(X, Y) = 1. \end{cases}$$

3. Using an auxiliary verification workspace $E$ (initialized to $|0\rangle_E$) and one flag qubit $F$, there is a unitary $C_{\mathrm{good}}(X, Y)$ making exactly $2 c (K_r + 9 r^2)$ queries to $(X, Y)$ such that for **every** computational basis state $|v\rangle_{\mathcal{H}_1}$ (with answer registers $w, a$) and every $b \in \{0,1\}$,
   $$C_{\mathrm{good}}(X, Y)\,|v\rangle_{\mathcal{H}_1} |0\rangle_E |b\rangle_F \;=\; |v\rangle_{\mathcal{H}_1} |0\rangle_E \bigl|b \oplus \chi(w, a; X, Y)\bigr\rangle_F,$$
   leaving $E$ identically uncomputed in $|0\rangle_E$. Moreover, computing $\chi$ into $F$ without uncomputing $E$ takes $c (K_r + 9 r^2)$ queries.

**Proof.**
*Part (2) — Soundness against out-of-domain inputs and decoy cheat sheets:*
Suppose first that $\chi(w, a; X, Y) = 1$ for some $(w, a)$, with $\ell' \in [2^c]$ encoded by $w \in \{0,1\}^c$ and $Y_{\ell'} = (y^1, \dots, y^c)$. Then $\phi_r(x^i, y^i) = 1$ for all $i \in [c]$. By Lemma 1:
- Axiom 1 forces $x^i \in D_r$ for all $i \in [c]$;
- Axiom 2 forces $y^i_1 = f_r(x^i)$ for all $i \in [c]$.

Because $\chi = 1$ also requires $y^i_1 = w_i$ for all $i \in [c]$, we deduce $w_i = f_r(x^i)$ for all $i \in [c]$, so $\ell' = \ell(X)$ is uniquely forced to equal the true cheat-sheet address $(f_r(x^1), \dots, f_r(x^c))$. Hence $Y_{\ell(X)} = Y_{\ell'}$ satisfies $\phi_r(x^i, y^i) = 1$ for all $i \in [c]$, which implies $f_{r,\mathrm{CS}_{\phi_r}}(X, Y) = 1$.

Consequently:
- **If $f_{r,\mathrm{CS}_{\phi_r}}(X, Y) = 0$** (for any reason: some $x^i \notin D_r$, invalid $Y_{\ell(X)}$, or valid certificates placed in wrong slots $\ell' \neq \ell(X)$), then $\chi(w, a; X, Y) = 0$ for all $(w, a)$, so $P_{\mathrm{good}}(X, Y) = 0$ and $\gamma(X, Y) = 0$.
- **If $f_{r,\mathrm{CS}_{\phi_r}}(X, Y) = 1$** (even if an adversary copies valid certificates into additional slots $\ell' \neq \ell(X)$), then $x^i \in D_r$ for all $i \in [c]$, and $\chi(w, a; X, Y) = 1$ holds **if and only if** $a = 1$ and $w = (f_r(x^1), \dots, f_r(x^c))$ (the explicit check $y^i_1 = w_i$ rejects every $\ell' \neq \ell(X)$). Therefore
  $$P_{\mathrm{good}}(X, Y) \;=\; \Bigl(\bigotimes_{i=1}^{c} \bigl(I \otimes |f_r(x^i)\rangle\langle f_r(x^i)|_{W_i}\bigr)\Bigr) \otimes |1\rangle\langle 1|_{A_{\mathrm{anc}}}.$$
  Since $|\Psi_X\rangle = \bigl(\bigotimes_{i=1}^c U_{x^i}^{(k)}|0\rangle\bigr) \otimes R_\theta |0\rangle_{A_{\mathrm{anc}}}$ is a product state across the $c$ copies and $A_{\mathrm{anc}}$, Lemma 7 yields
  $$\gamma(X, Y) \;=\; \left(\prod_{i=1}^{c} p_k\right) \cdot \frac{1}{4 p_k^c} \;=\; \frac{1}{4}.$$

*Part (3) — Fixed-schedule coherent verifier and exact uncomputation:*
Partition $E = (E_{\mathrm{cert}}, E_{\mathrm{data}})$ into $c K_r$ qubits and $c \cdot 9 r^2$ qubits. For any $w \in \{0, 1, \bot\}^c$, define the total deterministic index $\tilde{\ell}(w) \in [2^c]$ equal to the integer encoded by $w$ if $w \in \{0,1\}^c$, and equal to $1$ otherwise. Implement $C_{\mathrm{good}}(X, Y)$ in four fixed-schedule phases:
- **Phase 1 ($c K_r$ queries):** For each $i \in [c]$ and $m \in [K_r]$, compute the oracle index of bit $m$ of $(Y_{\tilde{\ell}(w)})^i$, call $O_{X, Y}$ to XOR that bit into $E_{\mathrm{cert}, i, m}$, and uncompute the address register.
- **Phase 2 ($c \cdot 9 r^2$ queries):** For each $i \in [c]$, $t \in [9r]$, and $u \in \{0, \dots, r-1\}$, read from $E_{\mathrm{cert}, i}$ the bits $(y^i_1, c_t, w_t)$, set offset $\sigma = 0$ if $y^i_1 = 0$ else $r$ and block $j_t = \sigma + t$, and compute the target coordinate inside block $j_t$ of $x^i$:
  - if $c_t = 0$: let $p = \mathrm{dec}(w_t, 0)$; target $(p, u)$ if $p < r$, else dummy coordinate $(0, 0)$;
  - if $c_t = 1$: let $q_u = \mathrm{dec}(w_t, u)$; target $(u, q_u)$ if $q_u < r$, else dummy coordinate $(0, 0)$.
  Call $O_{X, Y}$ once to XOR that bit of $x^i$ into $E_{\mathrm{data}, i, t, u}$, and uncompute the address register. Notice that every query address is a valid input coordinate on **every** basis state (including $w_i = \bot$ and out-of-range pointers $\ge r$), and neither $w$ nor $E_{\mathrm{cert}}$ is modified.
- **Phase 3 ($0$ queries):** All bits required to evaluate $\chi(w, a; X, Y)$ sit in $(w, a, E_{\mathrm{cert}}, E_{\mathrm{data}})$. Reversibly compute $\chi(w, a; X, Y)$ (checking $a = 1$, $w \in \{0,1\}^c$, $y^i_1 = w_i$, $y^i_2 = 1$, $\sum_t c_t = r$ or $8r$, all decoded pointers $< r$, and all $E_{\mathrm{data}}$ bits matching $c_t$) and XOR the result into $F$, without modifying $(w, a, E_{\mathrm{cert}}, E_{\mathrm{data}})$.
- **Phase 4 ($c (K_r + 9 r^2)$ queries):** Apply the exact adjoint of Phase 2 followed by the exact adjoint of Phase 1. Because Phases 1–2 only XOR input bits into $E_{\mathrm{cert}}$ and $E_{\mathrm{data}}$ controlled on unmodified registers, Phase 4 restores $E_{\mathrm{data}}$ and then $E_{\mathrm{cert}}$ identically back to $|0\rangle_E$ on **every** computational basis state $|v\rangle_{\mathcal{H}_1}$.

Total query count of $C_{\mathrm{good}}(X, Y)$ is $2 c (K_r + 9 r^2)$; omitting Phase 4 yields a $c(K_r + 9 r^2)$-query circuit computing $\chi$ into $F$. $\square$

### Theorem 9 (Exact Quantum Upper Bound on $f_{r,\mathrm{CS}_{\phi_r}}$ and Completion of Main Theorem)
For every integer $r \ge 2$ and every integer $c \ge 1$, letting $k$ be the smallest odd integer with $(4/5)^k \le 1/c$,
$$Q_E(f_{r,\mathrm{CS}_{\phi_r}}) \;\le\; 3 c k r^2 + 3 c (K_r + 9 r^2).$$

**Proof.**
Starting from $|0\rangle_{\mathcal{H}_1} |0\rangle_E |0\rangle_F$, execute one exact Grover amplitude-amplification iterate (cf. Brassard–Høyer–Mosca–Tapp 2002):
1. Apply $W_X \otimes I_E \otimes (H X)_F$ ($c k r^2$ queries), producing $|\Psi_X\rangle |0\rangle_E |-\rangle_F$, where $|-\rangle_F = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$.
2. Apply $C_{\mathrm{good}}(X, Y)$ ($2 c (K_r + 9 r^2)$ queries). By Lemma 8(3) and standard phase kickback on $|-\rangle_F$, this produces
   $$\bigl((I_{\mathcal{H}_1} - 2 P_{\mathrm{good}}) |\Psi_X\rangle\bigr) |0\rangle_E |-\rangle_F,$$
   with $|0\rangle_E |-\rangle_F$ completely unentangled from $\mathcal{H}_1$.
3. Apply $\bigl(W_X (2|0\rangle\langle 0|_{\mathcal{H}_1} - I_{\mathcal{H}_1}) W_X^\dagger\bigr) \otimes I_E \otimes (X H)_F$ ($2 c k r^2$ queries: $W_X^\dagger$ uses $c k r^2$ queries, the reflection $R_0 = 2|0\rangle\langle 0|_{\mathcal{H}_1} - I_{\mathcal{H}_1}$ uses $0$ queries, $W_X$ uses $c k r^2$ queries, and $(XH)_F$ resets $|-\rangle_F \mapsto |0\rangle_F$). Since $W_X R_0 W_X^\dagger = 2 |\Psi_X\rangle\langle \Psi_X| - I_{\mathcal{H}_1}$, this produces $|\Psi_{\mathrm{final}}\rangle |0\rangle_E |0\rangle_F$, where
   $$|\Psi_{\mathrm{final}}\rangle := (2 |\Psi_X\rangle\langle \Psi_X| - I_{\mathcal{H}_1})(I_{\mathcal{H}_1} - 2 P_{\mathrm{good}}) |\Psi_X\rangle.$$
4. Apply Phases 1–3 of $C_{\mathrm{good}}(X, Y)$ ($c(K_r + 9 r^2)$ queries) and measure qubit $F$ in the computational basis $\{|0\rangle, |1\rangle\}$.

*Exactness:* Write $|\Psi_X\rangle = |\Psi_{\mathrm{good}}\rangle + |\Psi_{\mathrm{bad}}\rangle$ with $|\Psi_{\mathrm{good}}\rangle := P_{\mathrm{good}}|\Psi_X\rangle$, $|\Psi_{\mathrm{bad}}\rangle := (I - P_{\mathrm{good}})|\Psi_X\rangle$, $\langle \Psi_{\mathrm{good}} | \Psi_{\mathrm{bad}} \rangle = 0$, and $\langle \Psi_{\mathrm{good}} | \Psi_{\mathrm{good}} \rangle = \gamma = \gamma(X, Y)$. Then $(I - 2 P_{\mathrm{good}})|\Psi_X\rangle = |\Psi_X\rangle - 2|\Psi_{\mathrm{good}}\rangle$, whose inner product with $|\Psi_X\rangle$ is $1 - 2\gamma$. Hence
$$|\Psi_{\mathrm{final}}\rangle = 2(1 - 2\gamma)|\Psi_X\rangle - (|\Psi_X\rangle - 2|\Psi_{\mathrm{good}}\rangle) = (3 - 4\gamma)|\Psi_{\mathrm{good}}\rangle + (1 - 4\gamma)|\Psi_{\mathrm{bad}}\rangle.$$
In Step 4, each basis state $|v\rangle_{\mathcal{H}_1}|0\rangle_E|0\rangle_F$ is mapped to $|v\rangle_{\mathcal{H}_1}|\mathrm{data}(v)\rangle_E|\chi(v)\rangle_F$ with unit-norm $|\mathrm{data}(v)\rangle_E$, so the probability of measuring $|1\rangle_F$ is
$$\Pr[\text{output } 1] \;=\; \bigl\|P_{\mathrm{good}} |\Psi_{\mathrm{final}}\rangle\bigr\|^2 \;=\; (3 - 4\gamma)^2 \gamma.$$
By Lemma 8(2):
- if $f_{r,\mathrm{CS}_{\phi_r}}(X, Y) = 0$, then $\gamma = 0$, so $\Pr[\text{output } 1] = 0$ (outputs $0$ with probability $1$);
- if $f_{r,\mathrm{CS}_{\phi_r}}(X, Y) = 1$, then $\gamma = 1/4$, so $\Pr[\text{output } 1] = (3 - 1)^2 \cdot \frac{1}{4} = 1$ (outputs $1$ with probability $1$).

Summing the queries across Steps 1–4 gives $c k r^2 + 2 c (K_r + 9 r^2) + 2 c k r^2 + c (K_r + 9 r^2) = 3 c k r^2 + 3 c (K_r + 9 r^2)$.

*Asymptotics and explicit separation:* For $c = \lceil 10 \log_2 D(f_r) \rceil$, Lemma 2 gives $c \le \lceil 10 \log_2(10 r^3) \rceil = O(\log r)$, Lemma 7 gives $k = O(\log c) = O(\log\log r)$, and $K_r + 9r^2 = 2 + 9r + 9r^2(\lceil \log_2 r \rceil + 1) = O(r^2 \log r)$. Therefore
$$Q_E(f_{r,\mathrm{CS}_{\phi_r}}) \;\le\; 3 c k r^2 + 3 c (K_r + 9 r^2) \;=\; O(r^2 \log^2 r),$$
while Corollary 5 gives $Q_E(f_r) > \frac{1}{2} r^3$ and Lemma 2 gives $Q_E(\phi_r) = O(r^2 \log r)$. Thus $Q_E(f_{r,\mathrm{CS}_{\phi_r}}) = O(Q_E(f_r)^{2/3} \log^2 Q_E(f_r)) = \widetilde{O}(Q_E(f_r)^{2/3})$. Since the total input length $M_{\mathrm{CS}} = c \cdot 10 r^3 + 2^c c K_r$ satisfies $2^c \le 2 (10 r^3)^{10}$ and $\log M_{\mathrm{CS}} = \Theta(\log r)$, the ratio $Q_E(f_{r,\mathrm{CS}_{\phi_r}}) / (Q_E(f_r) + Q_E(\phi_r)) = O((\log r)^2 / r)$ decays polynomially faster than any inverse polylogarithm in $N_r$, $D(f_r)$, $Q_E(f_r)$, or $M_{\mathrm{CS}}$. Explicitly, for $r = 10^6$, $b = 20$, $c \le 632$, $k = 29$ (verified $(5/4)^{29} > 632$), $K_r + 9r^2 = 189{,}000{,}009{,}000{,}002$, yielding
$$Q_E(f_{10^6,\mathrm{CS}_{\phi_{10^6}}}) \;\le\; 413{,}328{,}017{,}064{,}003{,}792 \;<\; 500{,}000{,}500{,}000{,}000{,}000 \;\le\; Q_E(f_{10^6}).$$
This completes the proof of the Main Theorem. $\square$

---

## 6. Related Work, Conceptual Explanation, and Scope Caveats

### Why the Conjecture Fails for $Q_E$ (Unlike $D$, $R$, and $Q$)
In ABK16 Appendix B (`thm:R1` and `thm:R1lowercounter`), Aaronson, Ben-David, and Kothari showed that one-sided error measures $R_1$ and $Q_1$ collapse on cheat-sheet functions ($R_1(f_{\mathrm{CS}_\phi}) \ll R_1(f)$) because the cheat sheet itself certifies $1$-inputs with zero false positives. Our disproof reveals an analogous—and genuinely quantum—collapse for **exact** quantum query complexity $Q_E$: because $\phi$ together with the slot check $y^i_1 = w_i$ marks the **unique** true address $\ell(X)$ on every $1$-input and marks **nothing** on every $0$-input, an exact quantum algorithm for $f_{\mathrm{CS}_\phi}$ does *not* need an exact algorithm for $f$. It only needs a $\{0, 1, \bot\}$-algorithm whose *correct-answer* probability $P_{f(x)}(x) = p_0 > 1/2$ is input-independent on $D$, while allowing the *wrong-answer* probability $P_{1-f(x)}(x)$ to vary arbitrarily with $x$! Weight-padding the gapped threshold $|z_B| \le r$ vs $|z_B| \ge 7r$ with blocks $A$ and $C$ creates a partial function $g_r$ that achieves $P_{g_r(z)}(z) = 4/5$ in a single query while retaining $\deg(g_r) \ge r + 1$, and composing with $\mathrm{AND}_r \circ \mathrm{OR}_r$ splits $Q_E(f_r) = \Omega(r^3)$ from $Q_E(\phi_r) = \widetilde{O}(r^2)$ and $Q_E(f_{r,\mathrm{CS}_{\phi_r}}) = \widetilde{O}(r^2)$.

### Relation to 2026 Exact Quantum Query Literature
Several recent 2026 works advance exact quantum query complexity via exact amplitude amplification and function composition, but none settles ABK16's `thm:cs` lower-bound conjecture:
- **Ambainis, Iraids, and Kokainis** (`arXiv:2609.11664v3`, Sep 2026, *"Near-Optimal Separations of Certificate Complexity from Randomized and Quantum Query Complexity"*) separate $Q$ vs $C^{1/4}$ and $R_1$ vs $\sqrt{C}$ (using an exact algorithm in §7 for their own function $F_n$).
- **Pednekar and Podder** (`arXiv:2609.30139v2`, Sep 2026, *"A General Composition Theorem for Approximate Degree"*) study approximate-degree composition and non-multiplicativity of $Q_E(f \circ g)$, without considering cheat sheets.
- **Chiruvella, Kayal, Mittal, Paraashar, and Saurabh** (`arXiv:2611.16412v1`, Nov 2026, *"Exact Quantum Algorithms for Composed Boolean Functions"*) prove $R \ge Q_E^{2-o(1)}$ and $s = \mathrm{bs} \ge Q_E^{3/2-o(1)}$ via recursive composition and a specific cheat-sheet gadget, using only $\deg$ lower bounds rather than the general `thm:cs` lower bound.
- **Zekun Ye** (`arXiv:2611.21189v1`, Nov 2026, *"Separations Between Randomized and Exact Quantum Query Complexity for Boolean Functions"*) proves $R \ge Q_E^{2-o(1)}$ for total functions using $1/4$-rescaling and one round of exact amplitude amplification (`[BHMT02]`), citing ABK16 Theorem 16 only for its upper bound.

### What Is Not Established
1. **Total base functions $f$:** ABK16 `thm:cs` is explicitly quantified over *partial* Boolean functions $f : D \to \{0,1\}$ ($D \subseteq \{0,1\}^n$), and our counterexample $(f_r, \phi_r)$ refutes that exact statement (matching ABK16's own partial-function refutation `thm:R0counter` for the $R_0$ upper bound). Whether $Q_E(f_{\mathrm{CS}_\phi}) = \widetilde{\Omega}(Q_E(f) + Q_E(\phi))$ holds when restricted solely to *total* base functions $f : \{0,1\}^n \to \{0,1\}$ remains open.
2. **Near-cubic $Q_E$ vs $Q$ separation for total functions:** Our result shows that the general `thm:cs` lower bound cannot be invoked as a black box to lift partial $Q_E$-vs-$Q$ separations to total functions; whether $Q_E(F) = \widetilde{\Omega}(Q(F)^3)$ holds for total Boolean functions $F$ via a different argument (or for specific partial $f$ that lack constant-success $\{0,1,\bot\}$ algorithms) remains open.
3. **Zero-error quantum cheat-sheet conjecture ($Q_0$):** ABK16 lines 1642–1644 also conjecture $Q_0(f_{\mathrm{CS}_\phi}) = \widetilde{\Omega}(Q_0(f) + Q_0(\phi))$. Our construction does *not* refute the $Q_0$ conjecture: for our outer function $g_r$, a 1-query quantum test projecting $\frac{1}{\sqrt{9r}}\sum_{j \in A \cup B}|j\rangle|z_j\rangle$ onto $\bigl(\frac{1}{\sqrt{9r}}\sum_{j \in A \cup B}|j\rangle\bigr) \otimes \frac{1}{\sqrt{65}}(|0\rangle - 8|1\rangle)$ achieves amplitude proportional to $(9r - w) - 8w = 9(r - w)$, which vanishes identically on $D_{g_r, 0}$ ($w = r$) and has squared magnitude $\Omega(1)$ on $D_{g_r, 1}$ ($w \ge 7r$), so $Q_0(g_r) = O(1)$ and $Q_0(f_r) = O(r^2)$ rather than $\Omega(r^3)$.
4. **Peer review caveat:** Internal auditing and exact symbolic/computational verification (`verify.py`) are not external peer review.

---

## 7. Exact Mechanical Verification

The companion pure-stdlib exact-arithmetic script `verify.py` (zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, verified under `.venv/bin/python -B -W error -u targets/aaronson-2015-qe-cheat-sheet/verify.py`) independently checks:
1. Bit-level implementation of $\phi_r$ ($r = 2, 3$), all four certifying-function axioms, disjointness $D_{r,0} \cap D_{r,1} = \emptyset$, and exact deterministic bit-query count $K_r + 9 r^2$;
2. Exact Gaussian elimination over $\mathbb{Q}$ verifying $\deg(g_s) \ge s + 1$ (and exact symmetrized degree $2s + 1$) for $s \in \{1, 2, 3\}$ plus unsymmetrized Boolean-cube verification for $s = 1, L = 5$;
3. Exhaustive verification of $S_r = \sum_{y \in \{0,1\}^{r^2}} (-1)^{|y|} h_r(y) = (-1)^r$, exact dual signed measures $\mu_0, \mu_1$, and monomial orthogonality for $r = 1, 2, 3$;
4. Exhaustive check of $P_0(z) = 4/5$ on $D_{g_1,0}$ and $P_1(z) = 4/5$ on $D_{g_1,1}$ (with varying wrong-side probabilities), exact $k$-fold strict-threshold voting identity ($k = 1, 3, 5$), elementary tail bound $1 - p_k \le \frac{1}{2}(4/5)^k$ ($k = 1, 3, \dots, 49$), and Bernoulli bound $p_k^c \ge 1/2 > 1/4$;
5. Complete end-to-end exact quantum statevector simulation over $\mathbb{Q}(\sqrt{D})$ of $W_X R_0 W_X^\dagger R_{\mathrm{good}} W_X |0\rangle$ using bit-level $\phi_r$ across adversarial $0$- and $1$-inputs (including out-of-domain $x^i \notin D_r$, decoy certificates in all slots, valid certificates in wrong slots, and forged $y_1$ bits), for both unamplified ($k = 1$, $c = 2$) and majority-amplified ($k = 3$, $c = 2$) circuits;
6. Exact integer arithmetic verification of the explicit separation $Q_E(f_{r,\mathrm{CS}_{\phi_r}}) < Q_E(f_r)$ at $r = 10^6, 10^7, 10^8$ and the polynomial $2/3$ scaling bound up to $r = 2^{30}$.
