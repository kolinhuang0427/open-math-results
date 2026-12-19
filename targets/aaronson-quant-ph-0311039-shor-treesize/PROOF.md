# Unconditional $n^{\Omega(\log n)}$ Tree-Size Lower Bound for Shor States

**Target:** Scott Aaronson, *"Multilinear Formulas and Skepticism of Quantum Computing"*, `arXiv:quant-ph/0311039v4` (*STOC 2004*, pp. 118–127), Section 5.2 (`Theorem~\ref{conjimp}`, pp. 21–22) and Section 6 Open Problem (2).

**Result.** We unconditionally prove the full target conclusion of Aaronson's `Theorem~\ref{conjimp}` — and its $\varepsilon$-approximate strengthening for every constant $\varepsilon \in [0, 1)$, every coset shift $a \in \{0, \dots, p-1\}$, and the joint two-register Shor state — **without** assuming `Conjecture~\ref{primes}`. (We explicitly do **not** prove `Conjecture~\ref{primes}` itself; see §5.)

---

## 1. Preliminaries and External Theorems Cited

For an integer $n \ge 1$, identify $x = (x_0, x_1, \dots, x_{n-1}) \in \{0, 1\}^n$ with the integer $\sum_{j=0}^{n-1} x_j 2^j \in \{0, \dots, 2^n - 1\}$. For a prime $p$ and shift $a \in \{0, \dots, p-1\}$, define:
- $S_{n,p,a} := \{x \in \{0, \dots, 2^n - 1\} : x \equiv a \pmod p\}$,
- $f_{n,p,a} : \{0, 1\}^n \to \{0, 1\}$ by $f_{n,p,a}(x) = 1 \iff x \in S_{n,p,a}$, and $f_{n,p} := f_{n,p,0}$,
- $|a + p\mathbb{Z}\rangle := |S_{n,p,a}|^{-1/2} \sum_{x \in S_{n,p,a}} |x\rangle \in \mathcal{H}_2^{\otimes n}$ (assuming $p \le 2^n$, so $|S_{n,p,a}| \ge 1$).

Recall from `quant-ph/0311039v4` §3 that for a pure $n$-qubit state $|\psi\rangle$, $\operatorname{TS}(|\psi\rangle)$ is the minimum number of leaves in a normalized $(\otimes, +)$-tree representing $|\psi\rangle$, and $\operatorname{TS}_\varepsilon(|\psi\rangle) := \min\{\operatorname{TS}(|\phi\rangle) : \||\phi\rangle\| = 1,\; |\langle\phi|\psi\rangle|^2 \ge 1 - \varepsilon\}$. For $f : \{0, 1\}^n \to \mathbb{C}$, $\operatorname{MFS}(f)$ is the minimum number of leaves in a multilinear arithmetic formula over $\mathbb{C}$ agreeing with $f$ on $\{0, 1\}^n$.

For even $2l$ and a function $g : \{0, 1\}^{2l} \to \mathbb{C}$, let $\mathcal{B}_l$ be the uniform distribution over all ordered balanced partitions $P = (Y, Z)$ of $U := \{0, 1, \dots, 2l - 1\}$ with $|Y| = |Z| = l$ (where $Y, Z$ are ordered tuples, or unordered sets — since row/column permutations preserve matrix rank, both distributions give the exact same rank distribution!). Let $M^{\mathrm{eval}}_{g|P}$ be the $2^l \times 2^l$ matrix over $\mathbb{C}$ whose $(y, z)$-entry ($y \in \{0, 1\}^Y$, $z \in \{0, 1\}^Z$) is $g(x(y, z))$, where $x(y, z)$ merges $y$ on $Y$ and $z$ on $Z$. Let $M^{\mathrm{PD}}_{g|P}$ be Raz's partial-derivatives matrix, whose $(S, S')$-entry ($S \subseteq Y$, $S' \subseteq Z$) is the coefficient of $\prod_{i \in S} x_i \prod_{j \in S'} x_j$ in the unique multilinear polynomial over $\mathbb{C}$ representing $g$ on $\{0, 1\}^{2l}$.

We invoke the following three standard external facts:
1. **Raz's Lower Bound** (R. Raz, *FOCS 2004* / *Theory of Computing* **2**(6), 2006, `Corollary 3.6`, restated as `Theorem~\ref{razthm}` in `quant-ph/0311039v4`): There exist absolute constants $c_{\mathrm{Raz}} > 0$, $c_1 > 0$, and $l_{\mathrm{Raz}} \in \mathbb{N}$ such that for every integer $l \ge l_{\mathrm{Raz}}$ and every function $g : \{0, 1\}^{2l} \to \mathbb{C}$ with $\operatorname{MFS}(g) \le (2l)^{c_{\mathrm{Raz}} \log_2(2l)}$,
   $$\Pr_{P \in \mathcal{B}_l}\!\left[\operatorname{rank}_{\mathbb{C}}\bigl(M^{\mathrm{PD}}_{g|P}\bigr) \ge 2^{\,l - l^{1/8}/2}\right] \;\le\; (2l)^{-c_1 \log_2(2l)}.$$
   *(In particular, if $\Pr_{P \in \mathcal{B}_l}[\operatorname{rank}_{\mathbb{C}}(M^{\mathrm{eval}}_{g|P}) \ge 2^{l - l^{1/8}/2}] \ge \frac{3}{8}$, then for all sufficiently large $l$ satisfying $(2l)^{-c_1 \log_2(2l)} < \frac{3}{8}$, we must have $\operatorname{MFS}(g) > (2l)^{c_{\mathrm{Raz}} \log_2(2l)}$.)*
   *(Note on leaf count vs. node count: in a binary arithmetic formula, total nodes $= 2 \cdot (\text{leaves}) - 1 \le 2 \cdot (\text{leaves})$; absorbing the factor $2$ into $c_{\mathrm{Raz}}$ for large $l$ matches both definitions.)*
2. **Tree Size vs. Multilinear Formula Size** (`quant-ph/0311039v4`, `Theorem~\ref{iff}`(i)): There is an absolute constant $C_0 > 0$ such that for every pure $n$-qubit state $|\phi\rangle$ with amplitude function $f_\phi(x) = \langle x | \phi \rangle$, $\operatorname{MFS}(f_\phi) \le C_0 \cdot \operatorname{TS}(|\phi\rangle)$.
3. **Explicit Prime Counting** (Rosser–Schoenfeld 1962, *Illinois J. Math.* **6**(1):64–94, Theorems 1–2): For all $x \ge 59$, $\frac{x}{\ln x} < \pi(x) < 1.25506\,\frac{x}{\ln x}$. In particular, for all integers $r \ge 15$ (so $A := 2^r \ge 32768$),
   $$\pi(2A) - \pi(A) \;>\; \frac{2A}{\ln(2A)} - \frac{1.25506\,A}{\ln A} \;=\; \frac{A}{\ln(2A)}\!\left(2 - 1.25506\,\frac{r + 1}{r}\right) \;\ge\; \frac{A}{\ln(2A)}\!\left(2 - 1.25506 \cdot \frac{16}{15}\right) \;>\; \frac{A}{2\ln(2A)}.$$
   Since $A \le 2^l$ for $m \ge 0$, we have $2\ln(2A) = 2(r + 1)\ln 2 \le 2(l + 1)\ln 2 < 2l$ for all $l \ge 3$, so
   $$|\mathcal{P}| \;=\; \pi(2A) - \pi(A) \;\ge\; \frac{A}{2l} \;\ge\; \frac{p}{4l} \qquad \text{for every } p \in \mathcal{P}.$$
   *(Also note the elementary upper bound: since $A$ is even, at most $A/2$ integers in $[A, 2A]$ are odd, so $|\mathcal{P}| \le A/2 < 2^l$.)*

*(For Corollary 2 only, we also invoke Dirichlet's theorem on primes in arithmetic progressions to obtain a composite modulus $N = q q'$ with an element $x \in \mathbb{Z}_N^*$ of exact multiplicative order $p$.)*

---

## 2. Four Self-Contained Lemmas

### Lemma 1 (Möbius Rank Equivalence)
For every $g : \{0, 1\}^{2l} \to \mathbb{C}$ and every $P = (Y, Z) \in \mathcal{B}_l$,
$$\operatorname{rank}_{\mathbb{C}}\bigl(M^{\mathrm{eval}}_{g|P}\bigr) \;=\; \operatorname{rank}_{\mathbb{C}}\bigl(M^{\mathrm{PD}}_{g|P}\bigr).$$

**Proof.** Let $T$ be the $2^l \times 2^l$ matrix over $\mathbb{C}$ indexed by $u, S \subseteq [l]$ with $T_{u, S} = \mathbf{1}[S \subseteq u]$. Ordering subsets by nondecreasing cardinality makes $T$ lower triangular with all diagonal entries equal to $1$, hence $\det(T) = 1$ and $T$ is invertible over $\mathbb{C}$. Identifying $y \in \{0, 1\}^Y$ with its support set $u \subseteq Y$ and $z \in \{0, 1\}^Z$ with its support set $v \subseteq Z$, the unique multilinear polynomial $p(y, z) = \sum_{S \subseteq Y, S' \subseteq Z} (M^{\mathrm{PD}}_{g|P})_{S, S'} \prod_{i \in S} y_i \prod_{j \in S'} z_j$ satisfies
$$(M^{\mathrm{eval}}_{g|P})_{u, v} \;=\; p(\mathbf{1}_u, \mathbf{1}_v) \;=\; \sum_{S \subseteq Y, S' \subseteq Z} T_{u, S}\,(M^{\mathrm{PD}}_{g|P})_{S, S'}\,T_{v, S'} \;=\; \bigl(T\,M^{\mathrm{PD}}_{g|P}\,T^{\mathsf{T}}\bigr)_{u, v}.$$
Since $T$ and $T^{\mathsf{T}}$ are invertible over $\mathbb{C}$, the two matrices have identical rank. $\blacksquare$

---

### Lemma 2 (Prime-Averaged Collision Bound on the Low $2l$ Bits)
Let $l \ge 16$ be an integer, $m := \lfloor l^{1/8} / 4 \rfloor$, $A := 2^{l - m}$, and $\mathcal{P} := \{\text{primes } p : A \le p \le 2A\}$. (Since $l \ge 16 \implies m \le l^{1/8}/4 \le l/16$ and $l - m \ge 15$, we have $A \ge 2^{15} > 2$, so every $p \in \mathcal{P}$ is an odd prime.)

For any subset $Y \subseteq U = \{0, 1, \dots, 2l - 1\}$ of size $|Y| = l$ and any $p \in \mathcal{P}$, write $y(Y) := \sum_{j \in Y} y_j 2^j$ for $y \in \{0, 1\}^Y$, and define the residue multiplicity
$$N_{Y, p}(r) \;:=\; \#\bigl\{y \in \{0, 1\}^Y : y(Y) \equiv r \pmod p\bigr\} \qquad (r \in \mathbb{Z}_p).$$
Call a pair $(p, P)$ (with $p \in \mathcal{P}$ and $P = (Y, Z) \in \mathcal{B}_l$) **good** if
$$\sum_{r \in \mathbb{Z}_p} N_{Y, p}(r)^2 \;\le\; \frac{24\,l^2 \cdot 2^{2l}}{p} \qquad \text{and} \qquad \sum_{r \in \mathbb{Z}_p} N_{Z, p}(r)^2 \;\le\; \frac{24\,l^2 \cdot 2^{2l}}{p}.$$
Call a prime $p \in \mathcal{P}$ **good** if $\Pr_{P \in \mathcal{B}_l}[(p, P) \text{ is good}] \ge \frac{3}{4}$. Then **at least a $(1 - 4/l)$ fraction of all primes in $\mathcal{P}$ are good**.

**Proof.** Fix any subset $Y \subseteq U$ with $|Y| = l$. For every $p \in \mathcal{P}$, expanding the square gives
$$\sum_{r \in \mathbb{Z}_p} N_{Y, p}(r)^2 \;=\; \#\bigl\{(y, y') \in \{0, 1\}^Y \times \{0, 1\}^Y : p \mid (y(Y) - y'(Y))\bigr\} \;=\; 2^l + \sum_{\substack{y, y' \in \{0, 1\}^Y \\ y \neq y'}} \mathbf{1}\bigl[p \mid (y(Y) - y'(Y))\bigr].$$
For any distinct $y, y' \in \{0, 1\}^Y$, set $D := y(Y) - y'(Y)$. By uniqueness of binary representation, $D \neq 0$, and since $y(Y), y'(Y) \in \{0, 1, \dots, 2^{2l} - 1\}$, we have $1 \le |D| < 2^{2l}$. If three distinct primes $p_1, p_2, p_3 \in \mathcal{P}$ all divided $D$, then $p_1 p_2 p_3 \mid |D|$ would give
$$2^{3(l - m)} \;=\; A^3 \;\le\; p_1 p_2 p_3 \;\le\; |D| \;<\; 2^{2l} \implies 3l - 3m < 2l \implies l < 3m \le \tfrac{3}{4} l^{1/8},$$
contradicting $l \ge 1$. Hence **at most $2$ primes in $\mathcal{P}$ divide $D$**.

Summing over all $p \in \mathcal{P}$ and dividing by $|\mathcal{P}|$:
$$\mathbb{E}_{p \in \mathcal{P}}\!\left[\sum_{r \in \mathbb{Z}_p} N_{Y, p}(r)^2\right] \;\le\; 2^l + \frac{2 \cdot 2^l(2^l - 1)}{|\mathcal{P}|} \;<\; 2^l + \frac{2 \cdot 2^{2l}}{|\mathcal{P}|} \;\le\; \frac{3 \cdot 2^{2l}}{|\mathcal{P}|},$$
where the last step uses $|\mathcal{P}| \le A/2 < 2^l \implies 2^l < 2^{2l}/|\mathcal{P}|$.

By Markov's inequality, for every fixed $Y$ of size $l$,
$$\Pr_{p \in \mathcal{P}}\!\left[\sum_{r \in \mathbb{Z}_p} N_{Y, p}(r)^2 > \frac{6l \cdot 2^{2l}}{|\mathcal{P}|}\right] \;\le\; \frac{3}{6l} \;=\; \frac{1}{2l}.$$
By the union bound over $Y$ and $Z$, for every fixed $P = (Y, Z) \in \mathcal{B}_l$,
$$\Pr_{p \in \mathcal{P}}\!\left[\sum_{r \in \mathbb{Z}_p} N_{Y, p}(r)^2 > \frac{6l \cdot 2^{2l}}{|\mathcal{P}|} \;\vee\; \sum_{r \in \mathbb{Z}_p} N_{Z, p}(r)^2 > \frac{6l \cdot 2^{2l}}{|\mathcal{P}|}\right] \;\le\; \frac{1}{l}.$$
Since $|\mathcal{P}| \ge \frac{p}{4l}$ for every $p \in \mathcal{P}$ (Fact 3), we have $\frac{6l \cdot 2^{2l}}{|\mathcal{P}|} \le \frac{24\,l^2 \cdot 2^{2l}}{p}$, so $\Pr_{p \in \mathcal{P}}[(p, P) \text{ not good}] \le \frac{1}{l}$ for every $P \in \mathcal{B}_l$. Taking expectation over $P \in \mathcal{B}_l$ and exchanging the order of expectation gives
$$\mathbb{E}_{p \in \mathcal{P}}\!\Bigl[\Pr_{P \in \mathcal{B}_l}[(p, P) \text{ not good}]\Bigr] \;\le\; \frac{1}{l}.$$
By Markov's inequality applied to the nonnegative random variable $q(p) := \Pr_{P \in \mathcal{B}_l}[(p, P) \text{ not good}]$,
$$\Pr_{p \in \mathcal{P}}\!\left[q(p) > \frac{1}{4}\right] \;\le\; \frac{1/l}{1/4} \;=\; \frac{4}{l}.$$
Thus at least a $(1 - 4/l)$ fraction of primes $p \in \mathcal{P}$ satisfy $\Pr_{P \in \mathcal{B}_l}[(p, P) \text{ good}] = 1 - q(p) \ge \frac{3}{4}$. $\blacksquare$

---

### Lemma 3 (Block-Diagonal Singular Values and Eckart–Young Rank Bound)
Let $p$ be a prime, $a \in \{0, \dots, p-1\}$, $C \in \mathbb{Z}$, and $P = (Y, Z) \in \mathcal{B}_l$. Define $g : \{0, 1\}^{2l} \to \{0, 1\}$ by $g(x) := \mathbf{1}[x + C \equiv a \pmod p]$ (where $x = \sum_{j=0}^{2l-1} x_j 2^j$). Then:
1. The nonzero singular values of $M := M^{\mathrm{eval}}_{g|P} \in \mathbb{C}^{2^l \times 2^l}$ are precisely
   $$\sigma_r \;=\; \sqrt{N_{Y, p}(r) \cdot N_{Z, p}(a - r - C \bmod p)}$$
   as $r$ ranges over $\{r \in \mathbb{Z}_p : N_{Y, p}(r) \cdot N_{Z, p}(a - r - C \bmod p) > 0\}$, with
   $$\|M\|_F^2 \;=\; \sum_{r \in \mathbb{Z}_p} \sigma_r^2 \;=\; \#\{x \in \{0, \dots, 2^{2l}-1\} : x + C \equiv a \pmod p\} \quad\text{and}\quad \sum_{r \in \mathbb{Z}_p} \sigma_r^4 \;=\; \sum_{r \in \mathbb{Z}_p} N_{Y, p}(r)^2 N_{Z, p}(a - r - C \bmod p)^2.$$
2. If $\|M\|_F^2 > 0$, $\varepsilon' \in [0, 1)$, and $L \in \mathbb{C}^{2^l \times 2^l}$ satisfies $\|L - M\|_F^2 \le \varepsilon' \|M\|_F^2$, then
   $$\operatorname{rank}_{\mathbb{C}}(L) \;\ge\; \frac{(1 - \varepsilon')^2\,\|M\|_F^4}{\sum_{r \in \mathbb{Z}_p} N_{Y, p}(r)^2 N_{Z, p}(a - r - C \bmod p)^2}.$$

**Proof.**
1. For any $y \in \{0, 1\}^Y$ and $z \in \{0, 1\}^Z$, $x(y, z) = y(Y) + z(Z)$, so $M_{y, z} = 1$ iff $y(Y) + z(Z) + C \equiv a \pmod p$, i.e., iff the unique $r \in \mathbb{Z}_p$ with $y(Y) \equiv r \pmod p$ equals the unique $r' \in \mathbb{Z}_p$ with $z(Z) \equiv a - r' - C \pmod p$. Since $r \mapsto (a - r - C) \bmod p$ is a bijection on $\mathbb{Z}_p$, permuting rows by $y(Y) \bmod p$ and columns by $(a - z(Z) - C) \bmod p$ puts $M$ in block-diagonal form $\bigoplus_{r \in \mathbb{Z}_p} J_{N_{Y,p}(r),\, N_{Z,p}(a-r-C \bmod p)}$, where $J_{u, v}$ is the $u \times v$ all-ones matrix. For $u, v \ge 1$, $J_{u, v} = \mathbf{1}_u \mathbf{1}_v^{\mathsf{T}}$ has rank $1$ and sole nonzero singular value $\|\mathbf{1}_u\|_2 \|\mathbf{1}_v\|_2 = \sqrt{uv}$. (Empty blocks with $u = 0$ or $v = 0$ contribute no nonzero singular values.) Since row and column permutations preserve singular values, the claimed formulas for the nonzero singular values, $\|M\|_F^2 = \sum \sigma_r^2$, and $\sum \sigma_r^4$ follow immediately.
2. Let $k := \operatorname{rank}_{\mathbb{C}}(L)$ and let $\sigma_{(1)} \ge \sigma_{(2)} \ge \dots \ge \sigma_{(t)} > 0$ be the nonzero singular values of $M$ (with $t \ge 1$ since $\|M\|_F^2 > 0$). By the Eckart–Young–Mirsky theorem, the optimal rank-$k$ approximation $M_k$ to $M$ in Frobenius norm satisfies
   $$\sum_{i > k} \sigma_{(i)}^2 \;=\; \|M - M_k\|_F^2 \;\le\; \|M - L\|_F^2 \;\le\; \varepsilon' \|M\|_F^2 \;=\; \varepsilon' \sum_{i = 1}^{t} \sigma_{(i)}^2.$$
   (Here the sum over $i > k$ is $0$ if $k \ge t$.) Subtracting from $\sum_{i=1}^t \sigma_{(i)}^2$ yields
   $$\sum_{i = 1}^{\min(k, t)} \sigma_{(i)}^2 \;\ge\; (1 - \varepsilon')\,\|M\|_F^2.$$
   By Cauchy–Schwarz,
   $$(1 - \varepsilon')^2\,\|M\|_F^4 \;\le\; \left(\sum_{i = 1}^{\min(k, t)} \sigma_{(i)}^2\right)^{\!2} \;\le\; \min(k, t) \sum_{i = 1}^{\min(k, t)} \sigma_{(i)}^4 \;\le\; k \sum_{r \in \mathbb{Z}_p} \sigma_r^4.$$
   Since $\|M\|_F^2 > 0$, we have $\sum_r \sigma_r^4 > 0$, so dividing yields the claimed lower bound on $k$. $\blacksquare$

---

### Lemma 4 (High-Bit Shift Lemma for Approximate Rank)
Let $l \ge 16$, $n \ge 3l + 2$, $m := \lfloor l^{1/8}/4 \rfloor$, and let $p \in \mathcal{P}$ be any **good** prime (Lemma 2). Let $a \in \{0, \dots, p-1\}$, let $\varepsilon \in [0, 1)$, and let $|\phi\rangle \in \mathcal{H}_2^{\otimes n}$ be any unit vector with $|\langle \phi | a + p\mathbb{Z} \rangle|^2 \ge 1 - \varepsilon$. Write $S := S_{n,p,a}$, $f := f_{n,p,a}$, $\lambda := \langle \phi | a + p\mathbb{Z} \rangle$, and $\tilde{f}(x) := \lambda \sqrt{|S|}\,\langle x | \phi \rangle$.

Then there exists a high-bit assignment $h^* \in \{0, 1, \dots, 2^{n - 2l} - 1\}$ such that the restricted function $\tilde{g} : \{0, 1\}^{2l} \to \mathbb{C}$ given by $\tilde{g}(x) := \tilde{f}(x + 2^{2l} h^*)$ satisfies
$$\Pr_{P \in \mathcal{B}_l}\!\left[\operatorname{rank}_{\mathbb{C}}\bigl(M^{\mathrm{eval}}_{\tilde{g}|P}\bigr) \;\ge\; \frac{(1 - \varepsilon)^3\, p}{147456\, l^4}\right] \;\ge\; \frac{3}{8}.$$

**Proof.** Set $H := 2^{n - 2l}$ and $\varepsilon' := \frac{1 + \varepsilon}{2} \in [\frac{1}{2}, 1)$. For each $h \in \{0, \dots, H-1\}$, define
$$F(h) \;:=\; \sum_{x \in \{0,1\}^{2l}} f(x + 2^{2l} h) \;=\; \#\{x \in \{0, \dots, 2^{2l}-1\} : x + 2^{2l} h \equiv a \pmod p\},$$
$$E(h) \;:=\; \sum_{x \in \{0,1\}^{2l}} \bigl|\tilde{f}(x + 2^{2l} h) - f(x + 2^{2l} h)\bigr|^2.$$
Notice that $\sum_{h=0}^{H-1} F(h) = |S|$, and because the integers $\{x + 2^{2l} h : 0 \le x < 2^{2l}\}$ form $2^{2l}$ consecutive integers, we have
$$\frac{2^{2l}}{p} - 1 \;<\; F(h) \;<\; \frac{2^{2l}}{p} + 1 \qquad \text{for every } h \in \{0, \dots, H-1\}.$$
Since $p \le 2A = 2^{l-m+1} \le 2^{l+1}$ and $l \ge 16$, we have $\frac{2^{2l}}{p} \ge 2^{l-1} \ge 2^{15}$, so
$$F(h) \;\ge\; \frac{2^{2l}}{2p} \;>\; 0 \quad\text{and}\quad \frac{2^{2l}/p - 1}{2^{2l}/p + 1} \;\ge\; \frac{2}{3} \qquad \text{for every } h.$$
Moreover, since $\||\phi\rangle\| = \||a+p\mathbb{Z}\rangle\| = 1$ and $\lambda = \langle\phi|a+p\mathbb{Z}\rangle$ (so $\langle \lambda\phi | a+p\mathbb{Z}\rangle = \lambda^*\langle\phi|a+p\mathbb{Z}\rangle = |\lambda|^2$),
$$\sum_{h=0}^{H-1} E(h) \;=\; |S|\,\bigl\|\lambda|\phi\rangle - |a+p\mathbb{Z}\rangle\bigr\|^2 \;=\; |S|\bigl(|\lambda|^2 - 2|\lambda|^2 + 1\bigr) \;=\; |S|\bigl(1 - |\langle\phi|a+p\mathbb{Z}\rangle|^2\bigr) \;\le\; \varepsilon\,|S|.$$
Let $H_{\mathrm{good}} := \{h \in \{0, \dots, H-1\} : E(h) \le \varepsilon' F(h)\}$. Since $\varepsilon' - \varepsilon = \frac{1-\varepsilon}{2} > 0$ and $\varepsilon' F(h) - E(h) < 0$ for all $h \notin H_{\mathrm{good}}$,
$$\frac{1-\varepsilon}{2}\,|S| \;=\; (\varepsilon' - \varepsilon)\sum_{h=0}^{H-1} F(h) \;\le\; \sum_{h=0}^{H-1} \bigl(\varepsilon' F(h) - E(h)\bigr) \;\le\; \sum_{h \in H_{\mathrm{good}}} \varepsilon' F(h) \;\le\; |H_{\mathrm{good}}| \cdot \varepsilon'\!\left(\frac{2^{2l}}{p} + 1\right).$$
Using $|S| \ge H(\frac{2^{2l}}{p} - 1)$ and $\varepsilon' < 1$, we obtain
$$\frac{|H_{\mathrm{good}}|}{H} \;\ge\; \frac{1-\varepsilon}{2\varepsilon'} \cdot \frac{2^{2l}/p - 1}{2^{2l}/p + 1} \;\ge\; \frac{1-\varepsilon}{2} \cdot \frac{2}{3} \;=\; \frac{1-\varepsilon}{3} \;>\; \frac{1-\varepsilon}{4}.$$

Next, because $n \ge 3l + 2$, we have $H = 2^{n-2l} \ge 2^{l+2} \ge 2^{l-m+2} = 4A \ge 2p$. Because $p$ is an odd prime, $\gcd(2^{2l}, p) = 1$, so $h \mapsto 2^{2l} h \bmod p$ maps $\{0, \dots, H-1\}$ uniformly onto $\mathbb{Z}_p$ up to rounding: each residue $u \in \mathbb{Z}_p$ has at most $\lceil H/p \rceil < \frac{H}{p} + 1$ preimages. Hence
$$\Pr_{h \in \{0,\dots,H-1\}}\bigl[2^{2l} h \equiv u \pmod p\bigr] \;\le\; \frac{1}{p} + \frac{1}{H} \;\le\; \frac{3}{2p} \;<\; \frac{2}{p} \qquad \text{for every } u \in \mathbb{Z}_p.$$
For any partition $P = (Y, Z) \in \mathcal{B}_l$ such that $(p, P)$ is good, define
$$Q(P, h) \;:=\; \sum_{r \in \mathbb{Z}_p} N_{Y, p}(r)^2\,N_{Z, p}(a - r - 2^{2l} h \bmod p)^2.$$
Taking expectation over uniform $h \in \{0, \dots, H-1\}$:
$$\mathbb{E}_h[Q(P, h)] \;=\; \sum_{r, s \in \mathbb{Z}_p} N_{Y, p}(r)^2 N_{Z, p}(s)^2 \Pr_h\bigl[2^{2l} h \equiv a - r - s \pmod p\bigr] \;\le\; \frac{2}{p}\!\left(\sum_{r \in \mathbb{Z}_p} N_{Y, p}(r)^2\right)\!\!\left(\sum_{s \in \mathbb{Z}_p} N_{Z, p}(s)^2\right).$$
By goodness of $(p, P)$, each sum is at most $\frac{24\,l^2 \cdot 2^{2l}}{p}$, so
$$\mathbb{E}_h[Q(P, h)] \;\le\; \frac{2}{p} \cdot \left(\frac{24\,l^2 \cdot 2^{2l}}{p}\right)^{\!2} \;=\; \frac{1152\,l^4 \cdot 2^{4l}}{p^3}.$$
Set $K := \frac{9216}{1 - \varepsilon}$ (noting $9216 = 8 \times 1152$), and let $\mathrm{Bad}(P, h)$ be the event $Q(P, h) > K \cdot \frac{l^4 \cdot 2^{4l}}{p^3}$. By Markov's inequality, for every good $(p, P)$,
$$\#\{h \in \{0, \dots, H-1\} : \mathrm{Bad}(P, h)\} \;\le\; \frac{1152}{K}\,H \;=\; \frac{1-\varepsilon}{8}\,H.$$
Since $H_{\mathrm{good}} \subseteq \{0, \dots, H-1\}$ has size $|H_{\mathrm{good}}| \ge \frac{1-\varepsilon}{4}\,H$, it follows that for every good $(p, P)$,
$$\Pr_{h \in H_{\mathrm{good}}}[\mathrm{Bad}(P, h)] \;\le\; \frac{\frac{1-\varepsilon}{8}\,H}{\frac{1-\varepsilon}{4}\,H} \;=\; \frac{1}{2}, \qquad\text{so}\qquad \Pr_{h \in H_{\mathrm{good}}}[\neg\mathrm{Bad}(P, h)] \;\ge\; \frac{1}{2}.$$
Because $p$ is a good prime, $\Pr_{P \in \mathcal{B}_l}[(p, P) \text{ good}] \ge \frac{3}{4}$. Therefore
$$\Pr_{P \in \mathcal{B}_l,\, h \in H_{\mathrm{good}}}\bigl[(p, P) \text{ good} \;\wedge\; \neg\mathrm{Bad}(P, h)\bigr] \;\ge\; \frac{3}{4} \cdot \frac{1}{2} \;=\; \frac{3}{8}.$$
By averaging over $h \in H_{\mathrm{good}}$, there exists $h^* \in H_{\mathrm{good}}$ such that
$$\Pr_{P \in \mathcal{B}_l}\bigl[(p, P) \text{ good} \;\wedge\; \neg\mathrm{Bad}(P, h^*)\bigr] \;\ge\; \frac{3}{8}.$$

Set $g(x) := f(x + 2^{2l} h^*)$ and $\tilde{g}(x) := \tilde{f}(x + 2^{2l} h^*)$ on $\{0, 1\}^{2l}$. For every $P \in \mathcal{B}_l$ satisfying $(p, P)$ good and $\neg\mathrm{Bad}(P, h^*)$:
- $\|M^{\mathrm{eval}}_{g|P}\|_F^2 = F(h^*) \ge \frac{2^{2l}}{2p} > 0$,
- $\|M^{\mathrm{eval}}_{\tilde{g}|P} - M^{\mathrm{eval}}_{g|P}\|_F^2 = E(h^*) \le \varepsilon' F(h^*) = \varepsilon' \|M^{\mathrm{eval}}_{g|P}\|_F^2$ (since $h^* \in H_{\mathrm{good}}$),
- $Q(P, h^*) \le \frac{9216}{1-\varepsilon} \cdot \frac{l^4 \cdot 2^{4l}}{p^3}$.

Applying Lemma 3(2) with $C = 2^{2l} h^*$ and $L = M^{\mathrm{eval}}_{\tilde{g}|P}$ yields
$$\operatorname{rank}_{\mathbb{C}}\bigl(M^{\mathrm{eval}}_{\tilde{g}|P}\bigr) \;\ge\; \frac{(1 - \varepsilon')^2\,\|M^{\mathrm{eval}}_{g|P}\|_F^4}{Q(P, h^*)} \;\ge\; \frac{\bigl(\frac{1-\varepsilon}{2}\bigr)^2 \cdot \frac{2^{4l}}{4p^2}}{\frac{9216}{1-\varepsilon} \cdot \frac{l^4 \cdot 2^{4l}}{p^3}} \;=\; \frac{(1 - \varepsilon)^3\,p}{147456\,l^4}.$$
(Check: $2^2 \cdot 4 \cdot 9216 = 16 \cdot 9216 = 147456$, and $(1-\varepsilon)^2 / (1-\varepsilon)^{-1} = (1-\varepsilon)^3$.) This holds with probability at least $\frac{3}{8}$ over $P \in \mathcal{B}_l$. $\blacksquare$

---

## 3. Main Theorem and Corollaries

### Theorem 1 (Unconditional Lower Bound for Approximate Tree Size of Shor States)
Fix any constant $\delta_0 \in (0, 1]$ and any constant $\varepsilon \in [0, 1)$. For each integer $n$ sufficiently large, set
$$l \;:=\; \begin{cases} \lfloor (n - 2)/3 \rfloor & \text{if } \delta_0 = 1, \\ \lfloor n^{\delta_0} \rfloor & \text{if } \delta_0 \in (0, 1), \end{cases} \qquad m \;:=\; \lfloor l^{1/8}/4 \rfloor, \qquad \mathcal{P} \;:=\; \bigl\{\text{primes } p : 2^{l - m} \le p \le 2^{l - m + 1}\bigr\}.$$
Then at least a $(1 - 4/l)$ fraction of all primes $p \in \mathcal{P}$ (namely, every good prime of Lemma 2) satisfy the following: for **every** shift $a \in \{0, \dots, p-1\}$ and **every** $n \ge n_0(\delta_0, \varepsilon)$,
$$\operatorname{TS}_\varepsilon\bigl(|a + p\mathbb{Z}\rangle\bigr) \;\ge\; (C_0 + 1)^{-1}\,(2l)^{c_{\mathrm{Raz}} \log_2(2l)} \;=\; n^{\Omega_{\delta_0}(\log n)},$$
where $C_0, c_{\mathrm{Raz}} > 0$ are the universal constants from Facts 1–2 (in particular, the exponent in $n^{\Omega_{\delta_0}(\log n)}$ is independent of $\varepsilon$, $p$, and $a$).

**Proof.** Choose $n_0(\delta_0, \varepsilon)$ large enough that for all $n \ge n_0(\delta_0, \varepsilon)$:
1. $l \ge \max(16, l_{\mathrm{Raz}})$ and $n \ge 3l + 2$ (for $\delta_0 < 1$, $3n^{\delta_0} + 2 \le n$ holds for all large $n$; for $\delta_0 = 1$, $3\lfloor(n-2)/3\rfloor + 2 \le n$ holds for all $n$),
2. $(2l)^{-c_1 \log_2(2l)} < \frac{3}{8}$,
3. $\frac{l^{1/8}}{4} \ge 4\log_2 l + \log_2\!\left(\frac{147456}{(1 - \varepsilon)^3}\right)$ (possible because $l^{1/8}/4 = \omega(\log l)$ as $l \to \infty$).

By Lemma 2, at least a $(1 - 4/l)$ fraction of primes $p \in \mathcal{P}$ are good. Fix any good prime $p \in \mathcal{P}$, any shift $a \in \{0, \dots, p-1\}$, and any unit state $|\phi\rangle \in \mathcal{H}_2^{\otimes n}$ with $|\langle \phi | a + p\mathbb{Z} \rangle|^2 \ge 1 - \varepsilon$.

By Lemma 4, there exists $h^* \in \{0, \dots, 2^{n-2l}-1\}$ such that $\tilde{g}(x) := \lambda \sqrt{|S_{n,p,a}|}\,\langle x + 2^{2l} h^* | \phi \rangle$ on $\{0, 1\}^{2l}$ satisfies
$$\Pr_{P \in \mathcal{B}_l}\!\left[\operatorname{rank}_{\mathbb{C}}\bigl(M^{\mathrm{eval}}_{\tilde{g}|P}\bigr) \ge \frac{(1 - \varepsilon)^3\,p}{147456\,l^4}\right] \;\ge\; \frac{3}{8}.$$
Because $p \ge 2^{l - m} \ge 2^{l - l^{1/8}/4}$ and condition (3) holds,
$$\frac{(1 - \varepsilon)^3\,p}{147456\,l^4} \;\ge\; 2^{\,l - l^{1/8}/4 - 4\log_2 l - \log_2(147456/(1-\varepsilon)^3)} \;\ge\; 2^{\,l - l^{1/8}/2}.$$
By Lemma 1, $\operatorname{rank}_{\mathbb{C}}(M^{\mathrm{PD}}_{\tilde{g}|P}) = \operatorname{rank}_{\mathbb{C}}(M^{\mathrm{eval}}_{\tilde{g}|P})$, so
$$\Pr_{P \in \mathcal{B}_l}\!\left[\operatorname{rank}_{\mathbb{C}}\bigl(M^{\mathrm{PD}}_{\tilde{g}|P}\bigr) \ge 2^{\,l - l^{1/8}/2}\right] \;\ge\; \frac{3}{8} \;>\; (2l)^{-c_1 \log_2(2l)}.$$
By Raz's Theorem (Fact 1), we must have $\operatorname{MFS}(\tilde{g}) > (2l)^{c_{\mathrm{Raz}} \log_2(2l)}$.

On the other hand, let $f_\phi(x) = \langle x | \phi \rangle$. By Fact 2, $\operatorname{MFS}(f_\phi) \le C_0\,\operatorname{TS}(|\phi\rangle)$. Multiplying the output of a multilinear formula by the nonzero scalar $\lambda \sqrt{|S_{n,p,a}|}$ (note $|\lambda|^2 = |\langle\phi|a+p\mathbb{Z}\rangle|^2 \ge 1 - \varepsilon > 0$; adding one constant leaf if needed) and substituting the constant bits of $h^*$ into the highest $n - 2l$ variables yields a multilinear formula computing $\tilde{g}$ on $\{0, 1\}^{2l}$ with at most $\operatorname{MFS}(f_\phi) + 1 \le (C_0 + 1)\,\operatorname{TS}(|\phi\rangle)$ leaves (each constant-substituted subtree remains multilinear). Hence
$$(C_0 + 1)\,\operatorname{TS}(|\phi\rangle) \;\ge\; \operatorname{MFS}(f_\phi) + 1 \;\ge\; \operatorname{MFS}(\tilde{g}) \;>\; (2l)^{c_{\mathrm{Raz}} \log_2(2l)}.$$
Since $l = \Omega(n^{\delta_0})$, we have $(2l)^{c_{\mathrm{Raz}} \log_2(2l)} = n^{\Omega_{\delta_0}(\log n)}$ (explicitly, for $n$ large enough that $2l \ge n^{\delta_0}$, $(2l)^{c_{\mathrm{Raz}}\log_2(2l)} \ge n^{c_{\mathrm{Raz}} \delta_0^2 \log_2 n}$). Taking the minimum over all $|\phi\rangle$ with $|\langle\phi|a+p\mathbb{Z}\rangle|^2 \ge 1 - \varepsilon$ finishes the proof. $\blacksquare$

---

### Corollary 1 (Exact $\operatorname{MFS}(f_{n,p,a})$ and Arbitrary $\delta \in (0, 1)$)
1. For every good prime $p \in \mathcal{P}$ and every $a \in \{0, \dots, p-1\}$, $\operatorname{MFS}(f_{n,p,a}) > (2l)^{c_{\mathrm{Raz}} \log_2(2l)} = n^{\Omega_{\delta_0}(\log n)}$. (Set $\varepsilon = 0$ and $|\phi\rangle = |a + p\mathbb{Z}\rangle$ in the proof of Theorem 1, observing $\operatorname{MFS}(f_{n,p,a}) = \operatorname{MFS}(\sqrt{|S_{n,p,a}|}\,f_\phi) \ge \operatorname{MFS}(\tilde{g})$.)
2. For every fixed $\delta \in (0, 1)$, choosing $\delta_0 := \frac{1+\delta}{2} \in (\delta, 1)$ produces $(1 - o(1))$-dense good primes $p \in [2^{l-m}, 2^{l-m+1}]$ satisfying $p \ge 2^{n^{\delta_0} - O(n^{\delta_0/8})} = \omega(2^{n^\delta})$ (hence $p = \Omega(2^{n^\delta})$) with $\operatorname{MFS}(f_{n,p,a}) = n^{\Omega(\log n)}$ and $\operatorname{TS}_\varepsilon(|a + p\mathbb{Z}\rangle) = n^{\Omega(\log n)}$ for all $a \in \{0, \dots, p-1\}$ and all $\varepsilon \in [0, 1)$. Taking $\delta_0 = 1$ reaches $p = 2^{n/3 - o(n)}$.

---

### Corollary 2 (Joint Two-Register Shor State)
Let $p \in \mathcal{P}$ be any good prime (for fixed $\delta_0 \in (0, 1]$ and $n \ge n_0(\delta_0, \varepsilon)$). By Dirichlet's theorem, there exists a prime $q \equiv 1 \pmod{2p}$ and hence an element $x_0 \in \mathbb{Z}_q^*$ of exact multiplicative order $p$; choosing any distinct prime $q'$ and solving $x \equiv x_0 \pmod q$, $x \equiv 1 \pmod{q'}$ by CRT yields a composite modulus $N = q q'$ and $x \in \mathbb{Z}_N^*$ with $\operatorname{ord}_N(x) = p$. Let
$$|\Psi_{n,N,x}\rangle \;:=\; \frac{1}{2^{n/2}} \sum_{r=0}^{2^n - 1} |r\rangle\,|x^r \bmod N\rangle.$$
Then for every constant $\varepsilon \in [0, 1)$, $\operatorname{TS}_\varepsilon(|\Psi_{n,N,x}\rangle) \ge (C_0 + 1)^{-1}\,(2l)^{c_{\mathrm{Raz}} \log_2(2l)} = n^{\Omega_{\delta_0}(\log n)}$.

**Proof.** Rewrite $|\Psi_{n,N,x}\rangle = \sum_{a=0}^{p-1} \sqrt{|S_a|/2^n}\,|a + p\mathbb{Z}\rangle\,|b_a\rangle$, where $S_a := S_{n,p,a}$ and the basis states $b_a := x^a \bmod N$ ($a = 0, \dots, p-1$) are pairwise distinct because $\operatorname{ord}_N(x) = p$.

Let $|\Phi\rangle$ be any unit state on the same two registers satisfying $|\langle\Phi|\Psi_{n,N,x}\rangle|^2 \ge 1 - \varepsilon$. Expand $|\Phi\rangle = \sum_{a=0}^{p-1} \gamma_a |\phi_a\rangle |b_a\rangle + |\perp\rangle$, where each $|\phi_a\rangle \in \mathcal{H}_2^{\otimes n}$ is a unit vector, $\gamma_a \in \mathbb{C}$, and $|\perp\rangle$ is supported on second-register basis states outside $\{|b_0\rangle, \dots, |b_{p-1}\rangle\}$. Then $\sum_{a=0}^{p-1} |\gamma_a|^2 \le \||\Phi\rangle\|^2 = 1$. Let $A_+ := \{a \in \{0, \dots, p-1\} : \gamma_a \neq 0\}$. By Cauchy–Schwarz,
$$1 - \varepsilon \;\le\; \bigl|\langle\Phi|\Psi_{n,N,x}\rangle\bigr|^2 \;=\; \left|\sum_{a \in A_+} \gamma_a^* \sqrt{\frac{|S_a|}{2^n}}\,\langle\phi_a|a+p\mathbb{Z}\rangle\right|^2 \;\le\; \left(\sum_{a \in A_+} |\gamma_a|^2\right)\!\left(\sum_{a \in A_+} \frac{|S_a|}{2^n}\,|\langle\phi_a|a+p\mathbb{Z}\rangle|^2\right) \;\le\; \sum_{a \in A_+} \frac{|S_a|}{2^n}\,|\langle\phi_a|a+p\mathbb{Z}\rangle|^2.$$
Since $\sum_{a \in A_+} |S_a|/2^n \le \sum_{a=0}^{p-1} |S_a|/2^n = 1$, there exists $a^* \in A_+$ with $|\langle\phi_{a^*}|a^*+p\mathbb{Z}\rangle|^2 \ge 1 - \varepsilon$ and $\gamma_{a^*} \neq 0$.

By Fact 2, $\operatorname{MFS}(f_\Phi) \le C_0\,\operatorname{TS}(|\Phi\rangle)$. Substituting the fixed binary string $b_{a^*}$ into the second-register variables of a minimal multilinear formula for $f_\Phi$ and multiplying by $\gamma_{a^*}^{-1}$ (nonzero since $a^* \in A_+$, adding one constant leaf if needed) yields a multilinear formula for $f_{\phi_{a^*}}(r) = \gamma_{a^*}^{-1} \langle r, b_{a^*} | \Phi \rangle$ of leaf count at most $\operatorname{MFS}(f_\Phi) + 1 \le (C_0 + 1)\,\operatorname{TS}(|\Phi\rangle)$. Repeating the proof of Theorem 1 on $|\phi_{a^*}\rangle$ and $a^*$ (with one extra scalar $\lambda\sqrt{|S_{a^*}|}$ folded into the same constant leaf!) yields $\operatorname{MFS}(\tilde{g}) \le \operatorname{MFS}(f_\Phi) + 1$, so $\operatorname{TS}(|\Phi\rangle) \ge (C_0 + 1)^{-1}\,(2l)^{c_{\mathrm{Raz}}\log_2(2l)} = n^{\Omega_{\delta_0}(\log n)}$. $\blacksquare$

---

## 4. Verification Summary

`verify.py` (exact `int`/`Fraction`, zero floats, zero `ast.Div`) independently checks:
1. Exact prime-counting bound $|\mathcal{P}| \ge A/(2l)$ and $|\mathcal{P}| \le A/2$ (for small $l$ directly and verifying the Rosser–Schoenfeld constant inequality $2 - 1.25506 \cdot \frac{16}{15} > \frac{1}{2}$ and $2(l+1)\ln 2 < 2l$ in exact rational arithmetic).
2. Exact binary-difference bound $1 \le |D| < 2^{2l}$ and $\le 2$ prime divisors in $\mathcal{P}$ (including the exponent check $3(l - m) \ge 2l$ for all $l \ge 1$).
3. Exact Lemma 2 prime-averaging & Markov fractions over exhaustive $\mathcal{P}$ and random/exhaustive balanced partitions at small parameters ($l = 4, 5, 6$, using shifted exact primes in $[2^{l-1}, 2^l]$ and checking exact second moments, exact fraction of good primes).
4. Exact Lemma 1 Möbius-transform rank equality $\operatorname{rank}(M^{\mathrm{eval}}) = \operatorname{rank}(M^{\mathrm{PD}})$ over $\mathbb{Q}$ (exact Gaussian elimination, zero floats).
5. Exact Lemma 3 block-diagonal identity $M^{\mathrm{eval}}_{g|P} \cong \bigoplus_r J_{N_Y(r), N_Z(a-r-C)}$, exact trace/Frobenius/quartic-moment checks ($\sum \sigma_r^2 = F(h)$, $\sum \sigma_r^4 = Q(P, h)$), and exact Eckart–Young + Cauchy–Schwarz verification on constructed block-diagonal matrices and low-rank perturbations.
6. Exact Lemma 4 shift-rounding bound, $|H_{\mathrm{good}}|/H$ inequality, constant arithmetic ($8 \times 1152 = 9216$, $16 \times 9216 = 147456$), and Corollary 2 Dirichlet/CRT composite-$N$ order-$p$ witness + Cauchy–Schwarz extraction check.

---

## 5. Explicit Scope Boundaries and Open Neighbors

- **`Conjecture~\ref{primes}` itself is NOT proved:** Aaronson's `Conjecture~\ref{primes}` asks whether there exist constants $\gamma, \delta \in (0, 1)$ and a prime $p = \Omega(2^{n^\delta})$ such that a uniformly random $n^\delta$-element subset $A \subseteq \{2^0, \dots, 2^{n-1}\}$ achieves $|S_A \bmod p| \ge (1+\gamma)p/2$ with probability $n^{-o(\log n)}$. We bypass it completely to prove the target theorem (`Theorem~\ref{conjimp}` and its $\varepsilon < 1$ approximation and joint-state versions).
- **Composite orders and arbitrary RSA moduli:** Following Aaronson §5.2 (`L1570`), we treat prime periods $p$ (and composite moduli $N = q q'$ containing an element of prime order $p$). Extending to arbitrary RSA moduli $N = q_1 q_2$ where $\operatorname{ord}_N(x)$ is a product of two primes remains a natural follow-up (note that measuring a single residue mod $p_1$ or restricting to an even larger low-bit window where $D < 2^{2l}$ still admits $\le 2$ prime factors is likely doable with extra bookkeeping, and is not claimed here).
- **Exponent range $p \in [2^{n/3 - o(n)}, 2^{n/2}]$:** Our proof covers all $p$ up to $2^{n/3 - o(n)}$ (and any $2^{n^{\delta_0} - o(n^{\delta_0})}$ for fixed $\delta_0 \in (0, 1)$). The window $p \in (2^{n/3}, 2^{n/2}]$ (where $H = 2^{n-2l} < p$ for $l = \log_2 p$) is not covered here.
- **Superpolynomial vs. exponential lower bound:** Inherits Raz's $n^{\Omega(\log n)}$ barrier; improving to $2^{\Omega(n)}$ is Aaronson Open Problem (1).
- **Constant $n_0(\delta_0, \varepsilon)$ dependence:** For fixed $\varepsilon \in [0, 1)$, the threshold $n_0$ depends on $\varepsilon$ via $\log_2(1/(1-\varepsilon)^3)$, while the asymptotic exponent $\Omega_{\delta_0}(\log n)$ does not.
