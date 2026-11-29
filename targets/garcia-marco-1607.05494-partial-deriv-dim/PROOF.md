# Proof: $\mathsf{FPSPACE}$ Upper Bound and $\mathsf{PSPACE}$-Hardness (Non-`#P` / Non-`CH`) for Partial Derivative Dimensions

## 1. Preliminaries and Setup

For a multivariate polynomial $f \in \mathbb{Q}[x_1, \dots, x_n]$ given in sparse (expanded) representation $f = \sum_{j=1}^s a_j x^{\alpha^{(j)}}$ ($a_j \in \mathbb{Q} \setminus \{0\}$), let $\partial^{=k} f$ denote the $\mathbb{Q}$-linear span of all order-$k$ partial derivatives $\partial^\beta f$ ($|\beta| = k$), and let $\partial^* f = \sum_{k \ge 0} \partial^{=k} f$ denote the $\mathbb{Q}$-linear span of partial derivatives of all orders. Clearing the least common multiple of denominators in $a_1, \dots, a_s$ in polynomial time yields $a_j \in \mathbb{Z} \setminus \{0\}$ without changing $\dim \partial^{=k} f$ or $\dim \partial^* f$.

---

## 2. Theorem 1: $\mathsf{FPSPACE}$ Upper Bound for $\dim \partial^{=k} f$ and $\dim \partial^* f$

**Theorem 1.** *Let $f(x_1, \dots, x_n) = \sum_{j=1}^s a_j x^{\alpha^{(j)}} \in \mathbb{Q}[x_1, \dots, x_n]$ be given in sparse representation. Both $\dim_{\mathbb{Q}} \partial^{=k} f$ and $\dim_{\mathbb{Q}} \partial^* f$ are computable in $\mathsf{FPSPACE}$ in both of the following standard regimes:*
1. *(Standard monomial basis, unary degree / multilinear $f$): For arbitrary $f$ with $\deg(f)$ bounded polynomially in the input bit-length $|f|$ (including all multilinear polynomials, where $\deg(f) \le n$).*
2. *(Scaled monomial basis $x^\alpha / \alpha!$, arbitrary binary-encoded exponents): In the scaled basis of García-Marco et al. (`1607.05494v2` §2, lines 258–266), where $\partial_\beta (x^\alpha / \alpha!) = x^{\alpha-\beta} / (\alpha-\beta)!$, even when exponents $\alpha^{(j)}$ and $k$ are encoded in binary.*

### Proof of Theorem 1

Fix $f = \sum_{j=1}^s a_j x^{\alpha^{(j)}}$ with $a_j \in \mathbb{Z} \setminus \{0\}$. Discarding any ambient variables that do not appear in any monomial of $f$ leaves $\partial^{=k} f$ and $\partial^* f$ unchanged and guarantees $n \le |f|$. Set $B := \sum_{i=1}^n \lceil \log_2(\max_j \alpha_i^{(j)} + 2) \rceil = O(|f|)$. Every nonzero partial derivative $\partial^\beta f$ satisfies $\beta \le \alpha^{(j)}$ (componentwise) for at least one $j \in [s]$, and every monomial $x^\gamma$ appearing with nonzero coefficient in $\partial^\beta f$ satisfies $\gamma \le \alpha^{(j)}$ for at least one $j \in [s]$. Thus every nonzero row index $\beta$ and nonzero column index $\gamma$ of the partial-derivative matrix $M$ ($M_k(f)$ with $|\beta|=k$ for $\dim \partial^{=k} f$, or the all-order matrix $M_*(f)$ for $\dim \partial^* f$) is uniquely represented by a $B$-bit string, so $M$ has at most $N \le 2^B = 2^{O(|f|)}$ nonzero rows and columns.

Define the symmetric $N \times N$ positive semidefinite integer matrix $G := M M^T$, indexed by $\beta, \beta' \in \{0,1\}^B$. Over $\mathbb{Q}$, $\operatorname{rank}(M) = \operatorname{rank}(G) = N - r_0$, where $r_0 \ge 0$ is the smallest index such that the coefficient $c_{r_0}$ of $t^{r_0}$ in the characteristic polynomial $\chi_G(t) := \det(t I_N - G) = \sum_{r=0}^N c_r t^r \in \mathbb{Z}[t]$ is nonzero.

**Polynomial-time computability and bit-length of $G_{\beta, \beta'}$.**
Given $\beta, \beta' \in \{0,1\}^B$:
- Check in $O(\mathrm{poly}(|f|))$ time whether $\beta, \beta'$ are valid exponent tuples (with $|\beta|=|\beta'|=k$ for $M_k(f)$) satisfying $\beta \le \alpha^{(j)}$ and $\beta' \le \alpha^{(j')}$ for some $j, j' \in [s]$; if not, $G_{\beta,\beta'} = 0$.
- Otherwise, a column $\gamma$ contributes $M_{\beta,\gamma} M_{\beta',\gamma} \neq 0$ only if $\beta + \gamma = \alpha^{(j)}$ and $\beta' + \gamma = \alpha^{(j')}$ for some $j, j' \in [s]$, uniquely fixing $\gamma = \alpha^{(j)} - \beta$ (and requiring $\alpha^{(j)} - \beta = \alpha^{(j')} - \beta' \ge 0$). Scanning $(j, j') \in [s]^2$ yields
  $$G_{\beta, \beta'} = \sum_{\substack{(j, j') \in [s]^2 \\ \alpha^{(j)} - \beta = \alpha^{(j')} - \beta' \ge 0}} M_{\beta, \alpha^{(j)}-\beta} \, M_{\beta', \alpha^{(j')}-\beta'}.$$
- In Regime (1) (unary degree $d = \mathrm{poly}(|f|)$), $M_{\beta, \gamma} = a_{\beta+\gamma} \frac{(\beta+\gamma)!}{\gamma!}$ is an integer of bit-length $O(d \log d + |f|) = \mathrm{poly}(|f|)$ computable in $\mathsf{FP}$. In Regime (2) (scaled basis), $M_{\beta, \gamma} = a_{\beta+\gamma}$ directly has bit-length $O(|f|)$. Thus in both regimes, every entry $G_{\beta,\beta'} \in \mathbb{Z}$ is computable in $\mathsf{FP}$ and satisfies $|G_{\beta,\beta'}| \le 2^{L}$ for an explicit bound $L = \mathrm{poly}(|f|)$.

**Chinese Remainder Theorem and Borodin's simulation of Berkowitz's $\mathsf{NC}^2$ algorithm.**
Every coefficient $c_r$ of $\chi_G(t)$ satisfies $|c_r| \le \binom{N}{r} (N \cdot 2^L)^N \le 2^{2^{c_0 |f|}}$ for a constant $c_0 > 0$. Since $\prod_{p \le X} p \ge 2^X$ for all $X \ge 29$ (by Rosser–Schoenfeld 1962 $\vartheta(X) > 0.84 X > X \ln 2$ for $X \ge 101$, and verified directly for $29 \le X \le 100$), choosing $P_{\max} := \max(29, 2^{c_1 |f|})$ for a suitable constant $c_1 > 0$ ensures that any nonzero $c_r$ fails to vanish modulo at least one prime $p \le P_{\max}$ (each $p$ has $O(|f|)$ bits).

For each prime $p \le P_{\max}$ (iterated and tested deterministically for primality in $\mathrm{poly}(|f|)$ time/space) and each $r \in \{0, \dots, N\}$ ($O(|f|)$ bits), Berkowitz's division-free $\mathsf{NC}^2$ algorithm (1984) computes $(c_r \bmod p)$ via an $O(\log^2 N) = O(|f|^2)$-depth, $2^{O(|f|)}$-size $\mathsf{L}$-uniform $\mathbb{F}_p$-arithmetic circuit whose wires carry $O(|f|)$-bit elements of $\mathbb{F}_p$ (equivalently, expanding each $\mathbb{F}_p$ gate into an $\mathsf{NC}^1$ Boolean subcircuit, a uniform Boolean circuit of depth $O(|f|^2 \log |f|)$), querying $G_{\beta,\beta'} \bmod p$ at the leaves in $\mathrm{poly}(|f|)$ space. By Borodin's depth-to-space simulation, evaluating $(c_r \bmod p)$ on-the-fly uses $O(|f|^3) = \mathrm{poly}(|f|)$ space. Finding the minimum $r_0$ for which $\exists p \le P_{\max}$ with $c_{r_0} \not\equiv 0 \pmod p$ outputs $\operatorname{rank}(M) = N - r_0$ in $\mathsf{FPSPACE}$. $\blacksquare$

---

## 3. Theorem 2: $\mathsf{PSPACE}$-Hardness & Non-`#P` / Non-`CH` for $\dim \partial^{=k} f$ and $\dim \partial^* f$

**Theorem 2.** *Computing $\dim_{\mathbb{Q}} \partial^{=k} f$ and computing $\dim_{\mathbb{Q}} \partial^* f$—even restricted to homogeneous multilinear polynomials $f$ with coefficients in $\{0, 1\}$—are both $\mathsf{PSPACE}$-hard under 2-query polynomial-time Turing reductions ($\mathsf{PSPACE} \subseteq \mathsf{FP}^{\dim \partial^{=k} f}$ and $\mathsf{PSPACE} \subseteq \mathsf{FP}^{\dim \partial^* f}$).*

**Corollary 2.1.** *Unless $\mathsf{PSPACE} \subseteq \mathsf{P}^{\sharp\mathsf{P}}$ (hence $\mathsf{PSPACE} = \mathsf{CH}$), neither $\dim_{\mathbb{Q}} \partial^{=k} f$ nor $\dim_{\mathbb{Q}} \partial^* f$ belongs to $\sharp\mathsf{P}$, $\mathsf{GapP}$, or $\mathsf{FP}^{\sharp\mathsf{P}}$; and unless $\mathsf{PSPACE} = \mathsf{CH}$, neither belongs to $\mathsf{FP}^{\mathsf{CH}}$, even on homogeneous multilinear $\{0,1\}$-polynomials.*

### Proof of Theorem 2

Let $L \in \mathsf{PSPACE}$ and let $x \in \{0,1\}^n$ be an input instance.

**Step 1: Reversible Turing machine with bit-flip isolation prefix/suffix and parity doubling.**
By Bennett (1989) / Lange–McKenzie–Tapp (2000, $\mathrm{DSPACE}(S) = \mathrm{RevSPACE}(S)$), there exists a deterministic **reversible** single-tape Turing machine $M_{\mathrm{mid}}$ operating on a fixed binary tape $\{0,1\}^m$ ($m = \mathrm{poly}(n)$, computed in $\mathrm{poly}(n)$ time from $x$) with start state $(q_{\mathrm{start}}, h=0)$ (zero incoming transitions in $M_{\mathrm{mid}}$) and accept state $(q_{\mathrm{pre\_acc}}, h=0)$ (zero outgoing transitions in $M_{\mathrm{mid}}$) such that:
- Starting from $(q_{\mathrm{start}}, 0, 0^m)$, $M_{\mathrm{mid}}$ writes $x$, decides $x \in L$, and accepts at $(q_{\mathrm{pre\_acc}}, 0, 0^m)$ (cleanly erasing its worktape back to $0^m$) if $x \in L$, while never reaching $(q_{\mathrm{pre\_acc}}, h, a)$ for any $(h, a)$ if $x \notin L$.
- Every configuration $(q, h, a) \in Q_{\mathrm{mid}} \times [m] \times \{0,1\}^m$ has out-degree $\le 1$ and in-degree $\le 1$ in $M_{\mathrm{mid}}$.

Now introduce a parity bit $p \in \{0,1\}$ and split each head-indexed rule $r = (q, h, b_{\mathrm{read}} \to q', h', b_{\mathrm{write}})$ of $M_{\mathrm{mid}}$ into two parity-flipping half-steps via a private intermediate state $q_{\mathrm{mid}, r}$:
$$\rho_{r, A} = \big((q, h, 0, b_{\mathrm{read}}) \to (q_{\mathrm{mid}, r}, h, 1, b_{\mathrm{write}})\big), \qquad \rho_{r, B} = \big((q_{\mathrm{mid}, r}, h, 1, b_{\mathrm{write}}) \to (q', h', 0, b_{\mathrm{write}})\big).$$
Let $\mathcal{R}_{\mathrm{mid}}$ denote this set of $x$-dependent half-step rules.

Next, attach two fixed (input-independent) **all-bit-flip** gadgets $\mathcal{R}_{\mathrm{pre}}$ and $\mathcal{R}_{\mathrm{suf}}$:
- $\mathcal{R}_{\mathrm{pre}}$ starts at a fresh state $(q_{\mathrm{init}}, h=0, p=0)$ (zero incoming transitions) and sequentially flips each bit $i = 0, 1, \dots, m-1$ from $0 \to 1 \to 0$ via $2m$ half-steps:
  $$(q_{\mathrm{pre}, i}, i, 0, 0) \to (q_{\mathrm{pre\_mid}, i}, i, 1, 1) \to (q_{\mathrm{pre}, i+1}, h'_{i}, 0, 0),$$
  where $q_{\mathrm{pre}, 0} := q_{\mathrm{init}}$, $q_{\mathrm{pre}, m} := q_{\mathrm{start}}$, and $h'_i := i + 1$ for $i < m-1$ while $h'_{m-1} := 0$.
- $\mathcal{R}_{\mathrm{suf}}$ starts at $(q_{\mathrm{pre\_acc}}, 0, 0)$ and identically flips each bit $i = 0, 1, \dots, m-1$ from $0 \to 1 \to 0$ via $2m$ half-steps:
  $$(q_{\mathrm{suf}, i}, i, 0, 0) \to (q_{\mathrm{suf\_mid}, i}, i, 1, 1) \to (q_{\mathrm{suf}, i+1}, h'_i, 0, 0),$$
  where $q_{\mathrm{suf}, 0} := q_{\mathrm{pre\_acc}}$ and $q_{\mathrm{suf}, m} := q_{\mathrm{acc}}$ (with zero outgoing transitions).

Set $\mathcal{R} := \mathcal{R}_{\mathrm{pre}} \cup \mathcal{R}_{\mathrm{mid}} \cup \mathcal{R}_{\mathrm{suf}}$ ($|\mathcal{R}| = \mathrm{poly}(n)$). Every configuration in $Q_{\mathrm{full}} \times [m] \times \{0,1\} \times \{0,1\}^m$ has out-degree $\le 1$ and in-degree $\le 1$, every step flips $p \in \{0,1\}$, and there is a valid execution path from $c_{\mathrm{init}} := (q_{\mathrm{init}}, 0, 0, 0^m)$ to $c_{\mathrm{acc}} := (q_{\mathrm{acc}}, 0, 0, 0^m)$ if and only if $x \in L$.

**Step 2: Polynomial pair $(f_1, f_2)$.**
Introduce pairwise distinct variables:
- $2m$ tape literals $x_0, \bar{x}_0, \dots, x_{m-1}, \bar{x}_{m-1}$;
- $m$ triangle helper variables $u_0, \dots, u_{m-1}$;
- $|\mathcal{R}|$ private rule variables $\{ y_\rho : \rho \in \mathcal{R} \}$;
- state variables $\mathcal{Z} := \{ Z_{q,h,p} \} \cup \{ Z_{\mathrm{pad}}, Z_{v^*} \}$, setting $Z_{\mathrm{init}} := Z_{q_{\mathrm{init}},0,0}$ and $Z_{\mathrm{acc}} := Z_{q_{\mathrm{acc}},0,0}$;
- edge variables $\mathcal{W} := \{ W_\rho : \rho \in \mathcal{R} \} \cup \{ W_{\mathrm{pad}}, W_{\mathrm{tri}, 1}, W_{\mathrm{tri}, 2}, W_{\mathrm{tri}, 3} \}$.

Set $d := 2m + 2$. For each $\rho = \big((q_1, h_1, p_1, b_1) \to (q_2, h_2, p_2, b_2)\big) \in \mathcal{R}$, let $h := h_1$, $\ell(h,1) := x_h$, $\ell(h,0) := \bar{x}_h$, $R_h := \prod_{i \in [m]\setminus\{h\}}(x_i \bar{x}_i)$, and set $M_{\rho, 1} := Z_{q_1,h_1,p_1} W_\rho \ell(h,b_1) y_\rho R_h$ and $M_{\rho, 2} := Z_{q_2,h_2,p_2} W_\rho \ell(h,b_2) y_\rho R_h$. Define the homogeneous multilinear $\{0,1\}$-polynomials of degree $2m+2$:
$$f_1 := Z_{\mathrm{pad}} W_{\mathrm{pad}} \prod_{i=0}^{m-1}(x_i \bar{x}_i) + \sum_{\rho \in \mathcal{R}} (M_{\rho,1} + M_{\rho,2}),$$
$$f_2 := f_1 + \big(Z_{\mathrm{init}} W_{\mathrm{tri},1} + Z_{\mathrm{acc}} W_{\mathrm{tri},1} + Z_{\mathrm{init}} W_{\mathrm{tri},2} + Z_{v^*} W_{\mathrm{tri},2} + Z_{\mathrm{acc}} W_{\mathrm{tri},3} + Z_{v^*} W_{\mathrm{tri},3}\big) \prod_{i=0}^{m-1}(\bar{x}_i u_i).$$
Let $S_E := \{\bar{x}_0, \dots, \bar{x}_{m-1}, u_0, \dots, u_{m-1}\}$ and $I(a) := \{\ell(i, a_i) : i \in [m]\}$ for $a \in \{0,1\}^m$. Because $p_1 \neq p_2$, $W_\rho$ are distinct, and $Z_{\mathrm{init}}, Z_{\mathrm{acc}}, Z_{v^*}$ are distinct, **no two monomials of $f_2$ share the same $(Z, W)$ pair**.

**Step 3: Direct-sum decomposition at every order $r$.**
Because every monomial of $f_1$ and $f_2$ has degree $1$ in $\mathcal{Z}$ and degree $1$ in $\mathcal{W}$, at every derivative order $r \in \{0, \dots, 2m+2\}$, $M_r(f_q)$ ($q \in \{1,2\}$) decomposes orthogonally by $(|I \cap \mathcal{Z}|, |I \cap \mathcal{W}|) \in \{(0,0), (0,1), (1,0), (1,1)\}$:
$$\dim \partial^{=r}(f_q) = \sum_{(a,b) \in \{0,1\}^2} \operatorname{rank} M_{r,(a,b)}(f_q).$$
By transpose symmetry $M_{2m+2-r}(f_q) = M_r(f_q)^T$, $\dim \partial^{=2m+2-r}(f_q) = \dim \partial^{=r}(f_q)$, so we analyze $r = m+1$ and $1 \le r \le m$.

**Step 4: Exact jump at the middle order $r = m + 1$.**
At $r = m+1$, $M_{m+1,(0,1)} = M_{m+1,(1,0)}^T$ and $M_{m+1,(0,0)} = M_{m+1,(1,1)}^T$.
- *Block $(1,1)$:* By $(Z,W)$-pair uniqueness, $\operatorname{rank} M_{m+1,(1,1)}(f_q) = \left|\bigcup_{M \in f_q} \binom{\operatorname{supp}_{\neg ZW}(M)}{m+1}\right|$. Every $(m+1)$-subset of $S_E$ contains at least one $u_i$ (as $|\{\bar{x}_0,\dots,\bar{x}_{m-1}\}| = m < m+1$) and hence does not appear in $f_1$, giving difference $\binom{2m}{m+1}$.
- *Block $(1,0)$:* For any valid configuration vertex $v = (Z_{q,h,p}, I(a))$, every incident column in $B_1 := M_{m+1,(1,0)}(f_1)$ has degree exactly $2$ (connecting $v$ to its unique neighbor under $\rho \in \mathcal{R}$), so the connected component of $v_{\mathrm{init}} := (Z_{\mathrm{init}}, I(0^m))$ and $v_{\mathrm{acc}} := (Z_{\mathrm{acc}}, I(0^m))$ in $B_1$ are bipartite paths/cycles of valid vertices (disjoint from all non-assignment rows), and $v_{\mathrm{init}}, v_{\mathrm{acc}}$ lie in the same bipartite component iff $x \in L$. Adding the triangle monomials creates $\binom{2m}{m} - 1$ isolated $3$-vertex triangles on $I \in \binom{S_E}{m} \setminus \{I(0^m)\}$ (rank $+3$ each) and joins $\{v_{\mathrm{init}}, v_{\mathrm{acc}}, v^* := (Z_{v^*}, I(0^m))\}$ into a triangle: if $x \in L$, one bipartite component of rank $|C_0|-1$ becomes non-bipartite of rank $|C_0|+1$ (gain $+2$); if $x \notin L$, two bipartite components merge into one non-bipartite component of rank $|C_1|+|C_2|+1$ (gain $+3$).

Doubling for transpose blocks gives
$$\Delta_{m+1} := \dim \partial^{=m+1}(f_2) - \dim \partial^{=m+1}(f_1) = 2\binom{2m}{m+1} + 6\left(\binom{2m}{m} - 1\right) + \begin{cases} 4 & \text{if } x \in L, \\ 6 & \text{if } x \notin L, \end{cases}$$
which already proves $\mathsf{PSPACE}$-hardness of $\dim \partial^{=k} f$.

**Step 5: Input-independent lower-order differences ($1 \le r \le m$) and $\dim \partial^* f$.**
For any $1 \le r \le m$:
1. *Block $(0,1)$:* Every row of $\mathrm{Tri}$ in $M_{r,(0,1)}(f_2)$ is indexed by $(W_{\mathrm{tri}, t}, I)$ ($|I| = r-1$, $t \in \{1,2,3\}$) with private $W_{\mathrm{tri}, t} \notin f_1$, and every column of $\mathrm{Tri}$ is indexed by $(Z, J)$ ($Z \in \{Z_{\mathrm{init}}, Z_{\mathrm{acc}}, Z_{v^*}\}$) with residual $J = S_E \setminus I$ of size $|J| = 2m + 1 - r \ge m + 1$. Since $|\{\bar{x}_0,\dots,\bar{x}_{m-1}\}| = m < m + 1$, every such $J$ contains at least one $u_i \notin f_1$, so *both* the rows and the columns of $\mathrm{Tri}$ in $M_{r,(0,1)}(f_2)$ are disjoint from $f_1$. Thus $\mathrm{Tri}$ forms an orthogonal direct summand of $\binom{2m}{r-1}$ isolated $3\times 3$ blocks of rank $3$ (since $\begin{pmatrix} 1&1&0\\1&0&1\\0&1&1 \end{pmatrix}$ has rank $3$), contributing exact rank $+3\binom{2m}{r-1}$.
2. *Block $(1,1)$:* Every residual of $S_E$ has size $2m + 2 - r \ge m + 2$, hence contains $\ge 2$ variables $u_i \notin f_1$, contributing $\binom{2m}{r-2}$ (taking $\binom{2m}{-1} := 0$).
3. *Block $(0,0)$:* In $f_1$, every subset $I \subseteq \{\bar{x}_0, \dots, \bar{x}_{m-1}\}$ of size $r$ already produces an independent private column $(Z_{\mathrm{pad}}, W_{\mathrm{pad}}, \prod (x_i \bar{x}_i) \setminus I)$ via $Z_{\mathrm{pad}} W_{\mathrm{pad}} \prod_{i=0}^{m-1}(x_i \bar{x}_i)$, whereas subsets containing $\ge 1$ $u_i$ are disjoint from $f_1$. Thus Block $(0,0)$ contributes $\binom{2m}{r} - \binom{m}{r}$.
4. *Block $(1,0)$:* For the $\binom{2m}{r-1} - \binom{m}{r-1}$ subsets $I \in \binom{S_E}{r-1}$ containing $\ge 1$ $u_i$, $\mathrm{Tri}$ adds isolated triangles (rank $+3$ each). Now take any proper subset $I \subsetneq \{\bar{x}_0, \dots, \bar{x}_{m-1}\}$ of size $r - 1 < m$. Let $j_1 := \min\{j \in [m] : \bar{x}_j \notin I\}$ and $j_2 := \max\{j \in [m] : \bar{x}_j \notin I\}$.
   - Following $(Z_{\mathrm{init}}, I)$ forward in $\mathcal{R}_{\mathrm{pre}}$, bits $0, \dots, j_1-1$ flip along a path of $2j_1$ degree-2 columns inside $\mathcal{R}_{\mathrm{pre}}$, and at the bit-$j_1$ flip $\bar{x}_{j_1} \to x_{j_1}$ (since $x_{j_1}, \bar{x}_{j_1} \notin I$) the edge breaks at a **degree-1 leaf column** before ever reaching $Z_{\mathrm{start}}$; symmetrically, $(Z_{\mathrm{acc}}, I)$ backward in $\mathcal{R}_{\mathrm{suf}}$ traverses $2(m-1-j_2)$ degree-2 columns and terminates at a **degree-1 leaf column** at bit $j_2$ before reaching $Z_{\mathrm{pre\_acc}}$.
   - Each such leaf-terminated path of $t$ vertices and $t$ private columns forms an invertible $t \times t$ triangular block in $B_1$, completely disjoint from $\mathcal{R}_{\mathrm{mid}}$ and from each other; hence these two full-row-rank direct summands $T_1, T_2$ span the standard basis vectors $e_{(Z_{\mathrm{init}}, I)}$ and $e_{(Z_{\mathrm{acc}}, I)}$ in $\operatorname{col}(B_1)$. Adding the single new row $v^* = (Z_{v^*}, I)$ and the $3$ triangle columns supported on $\{(Z_{\mathrm{init}}, I), (Z_{\mathrm{acc}}, I), v^*\}$ therefore increases rank by at most $1$ (one new row added to a full-row-rank direct summand) and at least $1$ (nonzero entry on $v^*$), giving exact rank gain $+1$ per $I$.
   - Total $(1,0)$ gain: $3\big(\binom{2m}{r-1} - \binom{m}{r-1}\big) + \binom{m}{r-1} = 3\binom{2m}{r-1} - 2\binom{m}{r-1}$.

Summing all four blocks for $1 \le r \le m$ gives the exact input-independent formula:
$$\Delta_r := \dim \partial^{=r}(f_2) - \dim \partial^{=r}(f_1) = \binom{2m}{r} + 6\binom{2m}{r-1} + \binom{2m}{r-2} - \binom{m}{r} - 2\binom{m}{r-1}.$$
Because $\dim \partial^*(f_q) = \sum_{r=0}^{2m+2} \dim \partial^{=r}(f_q) = 2 + 2\sum_{r=1}^{m} \dim \partial^{=r}(f_q) + \dim \partial^{=m+1}(f_q)$ (noting $\partial^{=0}$ and $\partial^{=2m+2}$ both have dimension $1$), we conclude:
$$\dim \partial^*(f_2) - \dim \partial^*(f_1) = 2 \sum_{r=1}^{m} \Delta_r + 2\binom{2m}{m+1} + 6\left(\binom{2m}{m} - 1\right) + \begin{cases} 4 & \text{if } x \in L, \\ 6 & \text{if } x \notin L. \end{cases}$$
The polynomial-time computable baseline $\mathrm{Base}(m) := 2\sum_{r=1}^m \Delta_r + 2\binom{2m}{m+1} + 6\big(\binom{2m}{m}-1\big)$ therefore decides $x \in L$ in two oracle queries to $\dim \partial^* f$. $\blacksquare$
