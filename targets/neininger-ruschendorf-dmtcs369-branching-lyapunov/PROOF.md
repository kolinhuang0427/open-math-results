# `scout-3` Full Proof: Branching $L^2$-Lyapunov Exponent for `neininger-ruschendorf-dmtcs369-branching-lyapunov`

- **Date (UTC):** `2026-12-29T22:02Z–22:10Z`
- **Source:** Ralph Neininger and Ludger Rüschendorf, *"A Survey of Multivariate Aspects of the Contraction Method"*, *DMTCS* Vol. **8** (2006), pp. 31–56 (`DOI:10.46298/dmtcs.369`, `hal-00961114`), **Section 4, Problem 4.8, p. 53** (VoR PDF SHA-256 `5d996b8b8543089330b253b00a428791d9f81283671afb25c2a9a3c4e6e3ae1c`, pp. 5–8, 15–24 inspected visually).
- **Verdict:** **`READY-CANDIDATE`** (`written proof, internally audited` candidate — closes `audit-2` R1 HOLD `B1` and `N1` in full under strict L15: answers Part 1 (`YES`), proves Part 2 sharply for **$\ell_2$-convergence** via $\gamma_2$ (Theorem 3), proves a genuine **pathwise branching analogue** $\gamma_{\mathrm{mix}}$ reducing *identically* to Furstenberg–Kesten's $\gamma(A_1)$ at $K=1$ and yielding $X_n \xrightarrow{\mathcal{D}} X$ (Theorem 5), and upgrades Proposition 4 to $\gamma(A_1^*) = -\infty$ ruling out *all* non-vacuous predicates on $\gamma(A_1^*)$ alone for $\ell_2$-convergence!).
- **Scope note:** `TARGET.md` and root `verify.py` are untouched. `notes/scout-3-verify.py` is zero-float, zero-banned-op, pure stdlib (`ast`, `fractions`, `sys`), AST self-audited.

## Verbatim Problem Statement (p. 53)

> *"Problem 4.8 Does $\|\mathbb{E}[(A'_1)^t A'_1]\|_{\mathrm{op}} < 1$ imply $\gamma(A'_1) < 0$? Find a generalization $\gamma(A_1, \dots, A_K)$ for the Lyapunov exponent $\gamma(A_1)$ such that an analogue of Theorem 4.4 can be given with (38) replaced by a condition on $\gamma(A^*_1, \dots, A^*_K)$."*

## Gate 1 Novelty Refresh (`2026-12-29`)

- **`novelty_grep.py`:** `0` relevant hits across `1179` files (`dmtcs.369`, `Problem 4.8`, `Neininger`, `contraction method`).
- **`isitsolved_watch.py query "contraction method"`:** `0` relevant hits.
- **`OCv2` (`doi:10.46298/dmtcs.369`):** `6` citers (all 6 titles verified via Crossref/arXiv: `10.1214/08-aap593` Grübel 2009 BST silhouette; `10.1016/j.tcs.2016.02.007` Fuchs–Lee–Yu 2016 2-protected nodes; `10.1007/s10959-013-0530-z` Chauvin–Mailler–Pouyanne 2015 Pólya urns; `10.1017/jpr.2017.56` Fuchs–Hwang 2017 digital trees; `10.1007/s00236-008-0069-0` Broutin–Devroye–McLeish 2008 weighted height; `1407.2879v2` Mailler 2017 Pólya urns) — none addresses Problem 4.8.
- **`Crossref`:** `count=6`, `update-to=None`, `same-as hal-00961114v1`.
- **`OpenAlex` (`W2127685912`):** `cbc=20` (`2026:1, 2023:1, 2017:1, 2016:2, 2015:1, 2014:3, 2013:2, 2012:2`; filter query hit `Rate limit exceeded` — residual for G2!).
- **`S2`:** `429` (residual for G2).
- **`DataCite` / `GitHub` / `Zenodo`:** `0` hits.
- **`arXiv` (`tools/arxiv_fetch.py`):** Checked `2609.33636v2` (Bhutani–Kalpathy–Lesny–Mahmoud–Neininger, Oct 2026, *Distances in $m$-ary recursive trees* — `.tex` source inspected: uses a hand-tuned diagonal 2D weighted norm `x_1^2 + λ x_2^2` to satisfy the *stronger* condition `E[sum ||A_r^* A_r||_{op,λ}] < 1`; never mentions `dmtcs.369`, `Problem 4.8`, Lyapunov exponents, or the canonical Lyapunov operator $\mathcal{L}$!), `2609.25944v1` (Grama–Mentemeier–Xiao, critical affine recursion tails), `Mentemeier` smoothing queries (`1507.08043v1`, `1804.02209v1`), and `contraction method` + `spectral radius`/`Kronecker`/`branching recursion` (`0` hits).
- **`search_web`:** 4 queries covering `Problem 4.8`, `Neininger Rüschendorf Lyapunov`, `multivariate smoothing transform Lyapunov L^2`, `contraction method spectral radius A_r^t M A_r` — `0` resolutions of Problem 4.8 found.
- **Residuals for G2:** `OA W2127685912` 20 citers (`429`, esp. `2026:1`, `2023:1`), `S2` (`429`), control-theory mean-square stability terminology (Costa–Fragoso–Marques, where $\rho(\mathcal{L})<1$ is classical for jump linear systems, though not previously applied as a contraction-method branching Lyapunov theorem answering Problem 4.8).

---

## Theorem 1 (Answer to Problem 4.8, Part 1: YES)

Let $A'_1, A'_2, \dots$ be i.i.d. random real $d \times d$ matrices with $\rho := \|\mathbb{E}[(A'_1)^t A'_1]\|_{\mathrm{op}} < 1$. Then $\mathbb{E}\ln^+\|A'_1\|_{\mathrm{op}} < \infty$ and the top Lyapunov exponent $\gamma(A'_1) := \inf_{n \ge 1} \frac{1}{n}\mathbb{E}\ln\|A'_1 \cdots A'_n\|_{\mathrm{op}}$ satisfies
$$\gamma(A'_1) \le \frac{1}{2}\ln\rho < 0$$
(with $\ln 0 := -\infty$).

**Proof.** First, $\mathbb{E}[\|A'_1\|_F^2] = \operatorname{tr}(\mathbb{E}[(A'_1)^t A'_1]) \le d\rho < \infty$, so $\mathbb{E}\ln^+\|A'_1\|_{\mathrm{op}} \le \frac{1}{2}\mathbb{E}[\|A'_1\|_{\mathrm{op}}^2] \le \frac{1}{2}\mathbb{E}[\|A'_1\|_F^2] < \infty$ (using $\ln^+ x \le \frac{1}{2} x^2$ for all $x \ge 0$), ensuring $\gamma(A'_1)$ is well defined.

Next, for every $v \in \mathbb{R}^d$, we show $\mathbb{E}[\|A'_1 \cdots A'_n v\|_2^2] \le \rho^n \|v\|_2^2$ by induction on $n \ge 1$. For $n = 1$,
$$\mathbb{E}[\|A'_1 v\|_2^2] = v^t \mathbb{E}[(A'_1)^t A'_1] v \le \rho \|v\|_2^2.$$
Assuming the bound for $n - 1$, let $W := A'_2 \cdots A'_n v$. By independence of $A'_1$ and $W$,
$$\mathbb{E}[\|A'_1 W\|_2^2] = \mathbb{E}\!\left[W^t \mathbb{E}[(A'_1)^t A'_1] W\right] \le \rho\,\mathbb{E}[\|W\|_2^2] \le \rho^n \|v\|_2^2.$$
If $\rho = 0$, then $\mathbb{E}[\|A'_1\|_F^2] = 0$, so $A'_1 = 0$ a.s. and $\gamma(A'_1) = -\infty < 0$. If $0 < \rho < 1$, summing over the standard basis $e_1, \dots, e_d$ gives
$$\mathbb{E}[\|A'_1 \cdots A'_n\|_{\mathrm{op}}^2] \le \mathbb{E}[\|A'_1 \cdots A'_n\|_F^2] = \sum_{j=1}^d \mathbb{E}[\|A'_1 \cdots A'_n e_j\|_2^2] \le d\rho^n.$$
By Jensen's inequality (applied to the concave function $\ln$ on $(0, \infty)$; if $\mathbb{P}(\|A'_1\cdots A'_n\|_{\mathrm{op}} = 0) > 0$, then $\mathbb{E}\ln\|A'_1\cdots A'_n\|_{\mathrm{op}} = -\infty$ and the bound holds trivially),
$$\gamma(A'_1) \le \frac{1}{n}\mathbb{E}\ln\|A'_1 \cdots A'_n\|_{\mathrm{op}} = \frac{1}{2n}\mathbb{E}\ln\|A'_1 \cdots A'_n\|_{\mathrm{op}}^2 \le \frac{1}{2n}\ln(d\rho^n) = \frac{\ln d}{2n} + \frac{1}{2}\ln\rho.$$
Letting $n \to \infty$ gives $\gamma(A'_1) \le \frac{1}{2}\ln\rho < 0$. $\square$

---

## Definition (Branching $L^2$-Lyapunov Exponent)

Let $K \ge 1$, $d \ge 1$, and let $(A_1, \dots, A_K)$ be square-integrable random real $d \times d$ matrices (no independence across $r = 1, \dots, K$ is required). Let $\mathbb{S}_d$ be the space of real symmetric $d \times d$ matrices and $\mathbb{S}_d^+$ the cone of positive-semidefinite matrices. Define the positive linear operator $\mathcal{L} = \mathcal{L}_{A_1,\dots,A_K} : \mathbb{S}_d \to \mathbb{S}_d$ by
$$\mathcal{L}(M) := \sum_{r=1}^K \mathbb{E}\big[A_r^t M A_r\big],$$
and define the **branching $L^2$-Lyapunov exponent** by
$$\gamma_2(A_1, \dots, A_K) := \inf_{n \ge 1} \frac{1}{2n} \ln \big\|\mathcal{L}^n(I_d)\big\|_{\mathrm{op}} \in [-\infty, \infty)$$
(with $\ln 0 := -\infty$).

### Proposition 2 (Basic Properties & Tree-Product Representation)

1. **Submultiplicativity and spectral radius:** For every $M \in \mathbb{S}_d$ and $n \ge 0$, $\|\mathcal{L}^n(M)\|_{\mathrm{op}} \le \|M\|_{\mathrm{op}} \|\mathcal{L}^n(I_d)\|_{\mathrm{op}}$. Consequently $c_n := \|\mathcal{L}^n(I_d)\|_{\mathrm{op}}$ is submultiplicative ($c_{n+m} \le c_n c_m$), so
   $$\gamma_2(A_1, \dots, A_K) = \lim_{n \to \infty} \frac{1}{2n}\ln\big\|\mathcal{L}^n(I_d)\big\|_{\mathrm{op}} = \frac{1}{2}\ln\rho(\mathcal{L}),$$
   where $\rho(\mathcal{L})$ is the spectral radius of $\mathcal{L}$ (extended $\mathbb{C}$-linearly to $\mathbb{C}^{d\times d}$).
2. **Branching tree-product formula:** Let $(A_{u,1}, \dots, A_{u,K})_{u \in \mathcal{T}}$ be i.i.d. copies of $(A_1, \dots, A_K)$ indexed by nodes $u$ of the infinite $K$-ary tree $\mathcal{T} = \bigcup_{m \ge 0} \{1,\dots,K\}^m$. For each word $w = (r_1, \dots, r_n) \in \{1,\dots,K\}^n$, set $B_w := A_{\emptyset, r_1} A_{(r_1), r_2} \cdots A_{(r_1,\dots,r_{n-1}), r_n}$. Then
   $$\mathcal{L}^n(I_d) = \mathbb{E}\!\left[\sum_{w \in \{1,\dots,K\}^n} B_w^t B_w\right],$$
   so $\gamma_2(A_1, \dots, A_K) = \lim_{n\to\infty} \frac{1}{2n}\ln\left\|\mathbb{E}\!\left[\sum_{|w|=n} B_w^t B_w\right]\right\|_{\mathrm{op}}$.
3. **Relation to $K = 1$, to $\gamma(A_1)$, and to condition `(38)`:**
   - For $K = 1$, $\gamma_2(A_1) = \lim_{n\to\infty} \frac{1}{2n}\ln\|\mathbb{E}[(A'_1\cdots A'_n)^t(A'_1\cdots A'_n)]\|_{\mathrm{op}}$ is the classical $L^2$-Lyapunov exponent, and by Theorem 1's Jensen step, $\gamma(A_1) \le \gamma_2(A_1)$.
   - For every $K \ge 1$, $\rho(\mathcal{L}) \le \|\mathcal{L}(I_d)\|_{\mathrm{op}} = \left\|\sum_{r=1}^K \mathbb{E}[A_r^t A_r]\right\|_{\mathrm{op}}$, so condition `(38)` ($\|\mathcal{L}(I_d)\|_{\mathrm{op}} < 1$) implies $\gamma_2(A_1, \dots, A_K) < 0$.
   - The converse is **strictly false** for all $K \ge 1, d \ge 2$ (e.g., deterministic $K=2, d=2$: $A_1 = \bigl(\begin{smallmatrix} 0 & 3/2 \\ 1/4 & 0 \end{smallmatrix}\bigr)$, $A_2 = \bigl(\begin{smallmatrix} 0 & 1/2 \\ 1/4 & 0 \end{smallmatrix}\bigr)$ gives $\|\mathcal{L}(I_2)\|_{\mathrm{op}} = 5/2 > 1$ while $\rho(\mathcal{L}) = \sqrt{5/16} < 1$, $\gamma_2 = \frac{1}{4}\ln(5/16) < 0$; and for $K=1$, nilpotent $A_1 = \bigl(\begin{smallmatrix} 0 & 2 \\ 0 & 0 \end{smallmatrix}\bigr)$ gives $\|\mathcal{L}(I_2)\|_{\mathrm{op}} = 4 > 1$ while $\rho(\mathcal{L}) = 0$, $\gamma_2 = -\infty$).
4. **Vectorization link to Lemma 4.5 (p. 48):** Under row-major vectorization $M \mapsto M^V \in \mathbb{R}^{d^2}$, the adjoint operator $\mathcal{L}^*(M) := \sum_{r=1}^K \mathbb{E}[A_r M A_r^t]$ has matrix $P$ from Eq. (43) (`P_{(s-1)d+t,(i-1)d+j} = sum_r E[(A_r)_{si}(A_r)_{tj}]`), and $\mathcal{L}$ has matrix $P^t$, so $\rho(\mathcal{L}) = \rho(\mathcal{L}^*) = \rho(P)$.

**Proof of Proposition 2.**
(1) For $M \in \mathbb{S}_d$, $-\|M\|_{\mathrm{op}} I_d \preceq M \preceq \|M\|_{\mathrm{op}} I_d$. Since $\mathcal{L}$ maps $\mathbb{S}_d^+$ into $\mathbb{S}_d^+$, applying $\mathcal{L}^n$ yields $-\|M\|_{\mathrm{op}} \mathcal{L}^n(I_d) \preceq \mathcal{L}^n(M) \preceq \|M\|_{\mathrm{op}} \mathcal{L}^n(I_d)$, hence $\|\mathcal{L}^n(M)\|_{\mathrm{op}} \le \|M\|_{\mathrm{op}}\|\mathcal{L}^n(I_d)\|_{\mathrm{op}}$. For $Z \in \mathbb{C}^{d\times d}$, write $Z = H_1 + i H_2$ with Hermitian $H_1 = (Z+Z^*)/2$, $H_2 = (Z-Z^*)/(2i)$. Any Hermitian $H$ satisfies $-\|H\|_{\mathrm{op}} I_d \preceq H \preceq \|H\|_{\mathrm{op}} I_d$, and $\mathcal{L}(H) = \sum_{r=1}^K \mathbb{E}[A_r^t H A_r]$ preserves Hermitian PSD matrices (since $A_r$ is real, $A_r^t = A_r^*$), so $\|\mathcal{L}^n(H)\|_{\mathrm{op}} \le \|H\|_{\mathrm{op}}\|\mathcal{L}^n(I_d)\|_{\mathrm{op}}$, and therefore $\|\mathcal{L}^n(Z)\|_{\mathrm{op}} \le \|\mathcal{L}^n(H_1)\|_{\mathrm{op}} + \|\mathcal{L}^n(H_2)\|_{\mathrm{op}} \le 2\|Z\|_{\mathrm{op}}\|\mathcal{L}^n(I_d)\|_{\mathrm{op}}$. Since $I_d$ has norm $1$, $\|\mathcal{L}^n(I_d)\|_{\mathrm{op}} \le \|\mathcal{L}^n\|_{\mathbb{C}^{d\times d}\to\mathbb{C}^{d\times d}} \le 2\|\mathcal{L}^n(I_d)\|_{\mathrm{op}}$. Gelfand's formula gives $\rho(\mathcal{L}) = \lim_{n\to\infty}\|\mathcal{L}^n(I_d)\|_{\mathrm{op}}^{1/n}$, and submultiplicativity $c_{n+m} = \|\mathcal{L}^n(\mathcal{L}^m(I_d))\|_{\mathrm{op}} \le c_m c_n$ gives $\inf_n \frac{1}{2n}\ln c_n = \lim_n \frac{1}{2n}\ln c_n$ (Fekete's lemma; if $c_{n_0}=0$ for some $n_0$, then $c_n=0$ for all $n \ge n_0$ and both equal $-\infty$).
(2) Induction on $n \ge 1$. For $n = 1$, $\sum_{r_1} \mathbb{E}[A_{\emptyset,r_1}^t A_{\emptyset,r_1}] = \mathcal{L}(I_d)$. For $n \to n+1$, write $w = (w', r_{n+1})$ with $w' \in \{1,\dots,K\}^n$ and $B_w = B_{w'} A_{w', r_{n+1}}$:
$$\sum_{w'} \sum_{r_{n+1}} \mathbb{E}\!\left[A_{w', r_{n+1}}^t B_{w'}^t B_{w'} A_{w', r_{n+1}}\right] = \sum_{w'} \sum_{r_{n+1}} \mathbb{E}\!\left[A_{w', r_{n+1}}^t \mathbb{E}[B_{w'}^t B_{w'}] A_{w', r_{n+1}}\right] = \sum_{r=1}^K \mathbb{E}\!\left[A_r^t \left(\sum_{w'} \mathbb{E}[B_{w'}^t B_{w'}]\right) A_r\right] = \mathcal{L}(\mathcal{L}^n(I_d)) = \mathcal{L}^{n+1}(I_d),$$
since for each fixed $w'$, the tuple $(A_{w',1}, \dots, A_{w',K})$ is independent of $B_{w'}$ and distributed identically to $(A_1, \dots, A_K)$.
(3) Immediate from (1)–(2) and Theorem 1.
(4) By direct expansion, $(\mathcal{L}^*(M))_{st} = \sum_{r=1}^K \sum_{i,j=1}^d \mathbb{E}[(A_r)_{si}(A_r)_{tj}] M_{ij} = (P M^V)_{(s-1)d+t}$. And $\langle N, \mathcal{L}(M)\rangle_F = \sum_r \mathbb{E}\operatorname{tr}(N^t A_r^t M A_r) = \sum_r \mathbb{E}\operatorname{tr}(M A_r N^t A_r^t) = \langle \mathcal{L}^*(N), M\rangle_F$, so $\mathcal{L}$ is the Frobenius adjoint of $\mathcal{L}^*$ (matrix $P^t$). $\square$

---

## Theorem 3 (Answer to Problem 4.8, Part 2: Generalized Theorem 4.4)

Let $(Y_n)_{n \ge 0}$ be the square-integrable branching recursion (32) of Neininger–Rüschendorf (2006), with $M_n := \mathbb{E} Y_n$, $\Sigma_n := \operatorname{diag}(\operatorname{Var}(Y_{n,1}), \dots, \operatorname{Var}(Y_{n,d}))$ ($0 < \operatorname{Var}(Y_{n,i}) < \infty$ for all $i, n \ge 1$), and $X_n := \Sigma_n^{-1/2}(Y_n - M_n)$. Assume conditions `(34)–(36)` hold, so that by `(37)`, $A_r^{(n)} \xrightarrow{L_2} A_r^*$ and $b^{(n)} \xrightarrow{L_2} b^*$ on the common probability space. Replace `(38)` by
$$\gamma_2(A_1^*, \dots, A_K^*) < 0 \qquad (\text{equivalently, } \rho(\mathcal{L}_{A_1^*,\dots,A_K^*}) < 1). \tag{38'}$$
Then the limiting map $T(\mu) := \operatorname{Law}\!\left(\sum_{r=1}^K A_r^* X^{(r)} + b^*\right)$ (with $X^{(1)},\dots,X^{(K)} \stackrel{\text{i.i.d.}}{\sim} \mu$ independent of $(A_1^*,\dots,A_K^*, b^*)$) has a **unique** fixed point $\mathcal{L}(X) \in \mathcal{M}_2^d(0)$, and
$$\ell_2(X_n, X) \longrightarrow 0 \qquad (n \to \infty).$$

*(Moreover, `(38')` is **sharp**: if $A^*$ and $b^*$ are independent with $\mathbb{E} b^* = 0$ and $\operatorname{Cov}(b^*) \succ 0$, then a fixed point $X \in \mathcal{M}_2^d(0)$ of $T$ exists **if and only if** $\gamma_2(A_1^*, \dots, A_K^*) < 0$.)*

**Proof.** Let $\mathcal{L} := \mathcal{L}_{A_1^*,\dots,A_K^*}$. Since $\rho(\mathcal{L}) < 1$, pick $\eta := (1 - \rho(\mathcal{L}))/2 > 0$; by Proposition 2(1), there exists $C > 0$ such that $\|\mathcal{L}^k(I_d)\|_{\mathrm{op}} \le C(\rho(\mathcal{L}) + \eta)^k$ for all $k \ge 0$. Hence the Neumann series
$$M := \sum_{k=0}^{\infty} \mathcal{L}^k(I_d)$$
converges absolutely in $\mathbb{S}_d$, satisfies $M \succeq I_d \succ 0$, and obeys the exact Lyapunov identity
$$\mathcal{L}(M) = \sum_{k=1}^{\infty} \mathcal{L}^k(I_d) = M - I_d.$$
Setting $\delta := \|M\|_{\mathrm{op}}^{-1} \in (0, 1]$, we have $x^t I_d x = \|x\|_2^2 \ge \delta x^t M x$ for all $x \in \mathbb{R}^d$, and therefore
$$\mathcal{L}(M) = M - I_d \preceq (1 - \delta) M.$$
Equip $\mathbb{R}^d$ with the inner product $\langle x, y \rangle_M := x^t M y$ and norm $\|x\|_M := \sqrt{x^t M x}$, which satisfies $\|x\|_2 \le \|x\|_M \le \sqrt{\|M\|_{\mathrm{op}}}\,\|x\|_2$. Define the $M$-weighted minimal $L_2$-metric on $\mathcal{M}_2^d(0)$ by
$$\ell_{2,M}(\mu, \nu) := \inf\left\{\big(\mathbb{E}[\|U - V\|_M^2]\big)^{1/2} : U \sim \mu,\; V \sim \nu\right\}.$$
Because $\ell_2(\mu, \nu) \le \ell_{2,M}(\mu, \nu) \le \sqrt{\|M\|_{\mathrm{op}}}\,\ell_2(\mu, \nu)$, $(\mathcal{M}_2^d(0), \ell_{2,M})$ is a complete metric space (inheriting completeness from $(\mathcal{M}_2^d(0), \ell_2)$).

*Step 1 (Existence & uniqueness of fixed point).* For any $\mu, \nu \in \mathcal{M}_2^d(0)$ and any $\varepsilon > 0$, choose couplings $(U^{(r)}, V^{(r)})$ of $(\mu, \nu)$ ($r=1,\dots,K$), i.i.d. across $r$ and independent of $(A_1^*,\dots,A_K^*, b^*)$, with $\mathbb{E}[\|U^{(r)} - V^{(r)}\|_M^2] \le \ell_{2,M}^2(\mu, \nu) + \varepsilon$. Since $\mathbb{E}[b^{(n)}] = 0$ for all $n \ge 2$ and $b^{(n)} \xrightarrow{L_2} b^*$, we have $\mathbb{E}[b^*] = 0$, so $T$ maps $\mathcal{M}_2^d(0)$ into $\mathcal{M}_2^d(0)$ (square integrability follows from $A_r^*, b^* \in L_2$ and independence). Using $\mathbb{E}[U^{(r)} - V^{(r)}] = 0$ and independence, all cross terms for $r \ne s$ vanish:
$$\begin{aligned}
\ell_{2,M}^2(T(\mu), T(\nu)) &\le \mathbb{E}\!\left[\left\|\sum_{r=1}^K A_r^*(U^{(r)} - V^{(r)})\right\|_M^2\right] \\
&= \sum_{r=1}^K \mathbb{E}\!\left[(U^{(r)} - V^{(r)})^t \mathbb{E}\big[(A_r^*)^t M A_r^*\big] (U^{(r)} - V^{(r)})\right] \\
&= \mathbb{E}\!\left[(U^{(1)} - V^{(1)})^t \mathcal{L}(M) (U^{(1)} - V^{(1)})\right] \\
&\le (1 - \delta)\,\mathbb{E}[\|U^{(1)} - V^{(1)}\|_M^2] \le (1 - \delta)\big(\ell_{2,M}^2(\mu, \nu) + \varepsilon\big).
\end{aligned}$$
Letting $\varepsilon \downarrow 0$ yields $\ell_{2,M}(T(\mu), T(\nu)) \le \sqrt{1 - \delta}\,\ell_{2,M}(\mu, \nu)$ with $\sqrt{1 - \delta} < 1$. By Banach's fixed-point theorem, $T$ has a unique fixed point $\mathcal{L}(X) \in \mathcal{M}_2^d(0)$.

*Step 2 (Convergence $\ell_2(X_n, X) \to 0$).* Set $a_n := \ell_{2,M}^2(X_n, X)$. Since $Y_n \in L_2$ for all $n \ge 0$ (by induction from $Y_0, A_r, b \in L_2$ and independence) and $X \in \mathcal{M}_2^d(0)$, we have $a_n < \infty$ for all $n \ge 1$. For each $n \ge 2$, choose i.i.d. couplings $(X_{n-1}^{(r)}, X^{(r)})$ of $(X_{n-1}, X)$ ($r=1,\dots,K$), independent of $(A_1^{(n)},\dots,A_K^{(n)}, b^{(n)}, A_1^*,\dots,A_K^*, b^*)$, with $\mathbb{E}[\|X_{n-1}^{(r)} - X^{(r)}\|_M^2] \le a_{n-1} + 2^{-n}$. Writing
$$X_n \stackrel{D}{=} \sum_{r=1}^K A_r^{(n)} X_{n-1}^{(r)} + b^{(n)}, \qquad X \stackrel{D}{=} \sum_{r=1}^K A_r^* X^{(r)} + b^*,$$
and using $\mathbb{E}[X_{n-1}^{(r)} - X^{(r)}] = 0$, $\mathbb{E}[b^{(n)} - b^*] = 0$, and independence, all cross terms for $r \ne s$ and between $r$ and $b^{(n)} - b^*$ vanish, giving
$$\begin{aligned}
a_n &\le \sum_{r=1}^K \mathbb{E}\!\left[\|A_r^{(n)}(X_{n-1}^{(r)} - X^{(r)})\|_M^2\right] + \sum_{r=1}^K \mathbb{E}\!\left[\|(A_r^{(n)} - A_r^*) X^{(r)}\|_M^2\right] + \mathbb{E}\!\left[\|b^{(n)} - b^*\|_M^2\right] \\
&\quad + 2 \sum_{r=1}^K \mathbb{E}\!\left\langle A_r^{(n)}(X_{n-1}^{(r)} - X^{(r)}),\, (A_r^{(n)} - A_r^*) X^{(r)} \right\rangle_M.
\end{aligned}$$
By Cauchy–Schwarz and $2uv \le \frac{\delta}{4} u^2 + \frac{4}{\delta} v^2$ for each $r$,
$$a_n \le \left(1 + \frac{\delta}{4}\right) \mathbb{E}\!\left[(X_{n-1}^{(1)} - X^{(1)})^t \mathcal{L}_n(M) (X_{n-1}^{(1)} - X^{(1)})\right] + \varepsilon_n,$$
where $\mathcal{L}_n(M) := \sum_{r=1}^K \mathbb{E}[(A_r^{(n)})^t M A_r^{(n)}]$ and
$$\varepsilon_n := \left(1 + \frac{4}{\delta}\right)\sum_{r=1}^K \mathbb{E}\!\left[\|(A_r^{(n)} - A_r^*) X^{(r)}\|_M^2\right] + \mathbb{E}\!\left[\|b^{(n)} - b^*\|_M^2\right].$$
Since $A_r^{(n)} \xrightarrow{L_2} A_r^*$ and $b^{(n)} \xrightarrow{L_2} b^*$ with $X^{(r)} \in L_2$ independent of $A_r^{(n)} - A_r^*$, we have $\mathbb{E}[\|(A_r^{(n)} - A_r^*) X^{(r)}\|_M^2] \le \|M\|_{\mathrm{op}}\,\mathbb{E}[\|A_r^{(n)} - A_r^*\|_F^2]\,\mathbb{E}[\|X^{(r)}\|_2^2] \to 0$ and $\mathbb{E}[\|b^{(n)} - b^*\|_M^2] \to 0$, so $\varepsilon_n \to 0$. Moreover, for each $r$ and $1 \le i, j \le d$, Cauchy–Schwarz gives
$$\big|\mathbb{E}[(A_r^{(n)})^t M A_r^{(n)} - (A_r^*)^t M A_r^*]_{ij}\big| \le \|M\|_{\mathrm{op}} \big(\|A_r^{(n)} e_j\|_{L_2} + \|A_r^* e_i\|_{L_2}\big)\,\|A_r^{(n)} - A_r^*\|_{L_2} \longrightarrow 0$$
(using the triangle inequality on $(A_r^{(n)} - A_r^*)^t M A_r^{(n)} + (A_r^*)^t M (A_r^{(n)} - A_r^*)$ and $\sup_n \|A_r^{(n)}\|_{L_2} < \infty$). Hence $\|\mathcal{L}_n(M) - \mathcal{L}(M)\|_{\mathrm{op}} \to 0$. Pick $n_0 \ge 2$ such that $\|\mathcal{L}_n(M) - \mathcal{L}(M)\|_{\mathrm{op}} \le \delta/2$ for all $n \ge n_0$. Since $M \succeq I_d$, for every $x \in \mathbb{R}^d$ and $n \ge n_0$,
$$x^t \mathcal{L}_n(M) x \le x^t \mathcal{L}(M) x + \frac{\delta}{2}\|x\|_2^2 \le \left(1 - \delta + \frac{\delta}{2}\right) x^t M x = \left(1 - \frac{\delta}{2}\right) x^t M x.$$
Using $(1 + \delta/4)(1 - \delta/2) = 1 - \delta/4 - \delta^2/8 \le 1 - \delta/4$, we obtain for all $n \ge n_0$:
$$a_n \le \left(1 - \frac{\delta}{4}\right)(a_{n-1} + 2^{-n}) + \varepsilon_n = \lambda a_{n-1} + \tilde\varepsilon_n,$$
where $\lambda := 1 - \delta/4 \in (0, 1)$ and $\tilde\varepsilon_n := \varepsilon_n + \lambda 2^{-n} \to 0$. Given any $\zeta > 0$, pick $N \ge n_0$ with $\tilde\varepsilon_n \le (1-\lambda)\zeta/2$ for all $n > N$. By induction on $m \ge 0$, $a_{N+m} \le \lambda^m a_N + \frac{\zeta}{2} < \zeta$ for all sufficiently large $m$. Thus $a_n \to 0$, and $\ell_2(X_n, X) \le \sqrt{a_n} \to 0$.

*Step 3 (Sharpness / necessity).* Suppose $A^*$ and $b^*$ are independent, $\mathbb{E} b^* = 0$, $C := \operatorname{Cov}(b^*) \succ 0$, and $X \in \mathcal{M}_2^d(0)$ satisfies $T(\mathcal{L}(X)) = \mathcal{L}(X)$. Taking covariances yields $\Sigma = \mathcal{L}^*(\Sigma) + C$ where $\Sigma := \operatorname{Cov}(X) \succeq 0$. Iterating gives $\sum_{k=0}^N (\mathcal{L}^*)^k(C) = \Sigma - (\mathcal{L}^*)^{N+1}(\Sigma) \preceq \Sigma$ for all $N \ge 0$. Picking $c_0 > 0$ with $C \succeq c_0 I_d$, we have $\operatorname{tr}((\mathcal{L}^*)^k(I_d)) \to 0$ as $k \to \infty$ (since the nonnegative series $\sum_{k=0}^\infty \operatorname{tr}((\mathcal{L}^*)^k(I_d)) \le c_0^{-1}\operatorname{tr}(\Sigma) < \infty$). By Proposition 2(1) applied to $\mathcal{L}^*$, since $\|(\mathcal{L}^*)^k(I_d)\|_{\mathrm{op}} \le \operatorname{tr}((\mathcal{L}^*)^k(I_d)) \to 0$, choosing $k_0$ with $\|(\mathcal{L}^*)^{k_0}(I_d)\|_{\mathrm{op}} \le 1/2$ yields $\rho(\mathcal{L}) = \rho(\mathcal{L}^*) = \lim_k \|(\mathcal{L}^*)^k(I_d)\|_{\mathrm{op}}^{1/k} \le 2^{-1/k_0} < 1$. $\square$

*(Remark: independence $A^* \perp b^*$ in Step 3 is used only to yield $\mathbb{E}[A_r^* X^{(r)} (b^*)^t] = 0$ and $\operatorname{Cov}(\sum_r A_r^* X^{(r)} + b^*) = \mathcal{L}^*(\Sigma) + C$; in fact $\mathbb{E}[A_r^* X^{(r)} (b^*)^t] = 0$ already follows from $X^{(r)} \perp (A^*, b^*)$ and $\mathbb{E}[X^{(r)}] = 0$.)*

---

## Proposition 4 (No Predicate on the Pathwise $\gamma(A_1^*)$ Alone Suffices for $\ell_2$-Convergence in Theorem 4.4)

Even for $K = 1, d = 1$, **no** non-vacuous condition on the pathwise top Lyapunov exponent $\gamma(A_1^*)$ alone (not even $\gamma(A_1^*) = -\infty$, matching the trivially convergent case $A_1^* \equiv 0$) implies Theorem 4.4's $\ell_2(X_n, X) \to 0$ conclusion.

**Counterexample ($\gamma(A_1^*) = -\infty$).** Let $K = 1, d = 1$, $b \equiv 1$, $Y_0 \in \{-1, +1\}$ uniformly ($\mathbb{E} Y_0 = 0$, $\operatorname{Var}(Y_0) = 1$), and $A$ independent of $Y_0$ with $\mathbb{P}(A = 0) = \mathbb{P}(A = 2) = 1/2$.
- $e_1 := \mathbb{E}[A] = 1$, $e_2 := \mathbb{E}[A^2] = 2$, $e_2 - e_1^2 = 1 > 0$.
- $M_n = \mathbb{E}[Y_n] = n$, and $\operatorname{Var}(Y_n) = 2\operatorname{Var}(Y_{n-1}) + (n - 1)^2$ (since $\operatorname{Var}(AY + 1) = e_2 \operatorname{Var}(Y) + (e_2 - e_1^2) M^2$). Thus $\operatorname{Var}(Y_n) \ge 2^n > 0$ for all $n \ge 1$ and
  $$\frac{\operatorname{Var}(Y_n)}{2^n} = 1 + \sum_{j=1}^{n-1} j^2 2^{-j-1} \xrightarrow{n \to \infty} 1 + \frac{1}{2}\cdot\frac{(1/2)(3/2)}{(1 - 1/2)^3} = 4 \in (1, \infty).$$
- Conditions `(34)–(36)` hold with $\vartheta_1 = \infty$, $c_{11} = 1/\sqrt{2}$, $\gamma_1 = 0$, giving $A_1^* = A/\sqrt{2} \in \{0, \sqrt{2}\}$ (w.p. $1/2$ each) and $b^* = 0$ in `(37)`, with $A_1^{(n)} \xrightarrow{L_2} A_1^*$ and $b^{(n)} = \operatorname{Var}(Y_n)^{-1/2}(A - 1)(n - 1) \xrightarrow{L_2} 0$.
- Here $\gamma(A_1^*) = -\infty$ (since $\mathbb{P}(A_1^* = 0) = 1/2 > 0$), whereas $\gamma_2(A_1^*) = \frac{1}{2}\ln\mathbb{E}[(A_1^*)^2] = \frac{1}{2}\ln 1 = 0$.
- Yet $X_n \xrightarrow{L_1} 0$: since $A_i \ge 0$, $\mathbb{E}[A_i] = 1$, and $|Y_0| = 1$, iterating $Y_n = A_n Y_{n-1} + 1$ yields $\mathbb{E}[|Y_n|] \le 1 + 1 + (n - 1) = n + 1$, so
  $$\mathbb{E}[|X_n|] \le \frac{\mathbb{E}[|Y_n|] + M_n}{\sqrt{\operatorname{Var}(Y_n)}} \le \frac{2n + 1}{2^{n/2}} \longrightarrow 0.$$
  Hence $X_n \xrightarrow{\mathcal{D}} 0$ (matching Theorem 5 below). If $\ell_2(X_n, X) \to 0$ for some $X \in \mathcal{M}_2^1(0)$, then $X_n \xrightarrow{\mathcal{D}} X$ forces $X = 0$ a.s., yet $\ell_2^2(X_n, 0) = \operatorname{Var}(X_n) = 1 \not\to 0$, a contradiction! $\square$

*(Remark — strictly positive variant: replacing $A$ by $\mathbb{P}(A = 2) = \mathbb{P}(A = 1/4) = 1/2$ keeps $A_1^* > 0$ a.s. with $e_1 = 9/8, e_2 = 65/32, e_1^2/e_2 = 81/130 < 1, M_n = 8((9/8)^n - 1)$, finite $\gamma(A_1^*) = \frac{1}{2}\ln(16/65) < 0$, $\gamma_2(A_1^*) = 0$, and $\mathbb{E}[e_2^{-n/2}|Y_n|] \le 9(e_1/\sqrt{e_2})^n + e_2^{-n/2} \to 0$, again forcing $X_n \xrightarrow{\mathcal{D}} 0$ and $\ell_2^2(X_n, 0) = 1 \not\to 0$.)*

---

## Theorem 5 (Full Pathwise Branching Analogue of Theorems 4.4 & 4.7: $X_n \xrightarrow{\mathcal{D}} X$)

To also obtain a genuine generalization of the **pathwise** top Lyapunov exponent $\gamma(A_1) = \inf_{n \ge 1}\frac{1}{n}\mathbb{E}\ln\|A'_1\cdots A'_n\|_{\mathrm{op}}$ (p. 50) yielding a distributional branching analogue of Theorems 4.4 and 4.7 for all $K \ge 1$, define (using the tree products $B_w = A_{\emptyset,r_1} A_{(r_1),r_2}\cdots A_{(r_1,\dots,r_{n-1}),r_n}$ from Proposition 2(2)):
$$\gamma_*(A_1, \dots, A_K) := \inf_{s \in (0, 1]} \inf_{n \ge 1} \frac{1}{s n} \ln \mathbb{E}\!\left[\sum_{w \in \{1,\dots,K\}^n} \|B_w\|_{\mathrm{op}}^s\right] \in [-\infty, \infty),$$
and define the **branching Lyapunov exponent**
$$\gamma_{\mathrm{mix}}(A_1, \dots, A_K) := \min\big\{\gamma_*(A_1, \dots, A_K),\; \gamma_2(A_1, \dots, A_K)\big\} \in [-\infty, \infty)$$
(with $\ln 0 := -\infty$).

### Properties of $\gamma_{\mathrm{mix}}$

1. **Exact agreement with $\gamma(A_1)$ at $K = 1$:** For any square-integrable $A_1$, $\gamma_*(A_1) = \gamma(A_1) \le \gamma_2(A_1)$, so
   $$\gamma_{\mathrm{mix}}(A_1) = \gamma(A_1) = \inf_{n \ge 1} \frac{1}{n}\mathbb{E}\ln\|A'_1\cdots A'_n\|_{\mathrm{op}}.$$
2. **Strictly weaker than `(38)` and Theorem 3 for all $K \ge 1$:**
   - Condition `(38)` implies $\gamma_2(A_1^*, \dots, A_K^*) < 0$, hence $\gamma_{\mathrm{mix}}(A_1^*, \dots, A_K^*) < 0$.
   - Including $\gamma_2$ in the minimum is necessary when $K \ge 2$: for deterministic rank-1 matrices $A_1 = \frac{9}{10} e_1 u_1^t, A_2 = \frac{9}{10} e_1 u_2^t$ ($u_1 = (1,1)^t/\sqrt{2}, u_2 = (1,-1)^t/\sqrt{2}$), `(38)` holds ($\mathcal{L}(I_2) = \frac{81}{100} I_2$, $\gamma_2 = \ln(9/10) < 0$) while $\sum_{|w|=n}\|B_w\|_{\mathrm{op}}^s \ge \sum_{|w|=n}\|B_w\|_{\mathrm{op}} = 2^n \cdot \frac{9}{10}(\frac{9}{10\sqrt{2}})^{n-1} \to \infty$ for all $s \in (0, 1]$ (since $\|B_w\|_{\mathrm{op}} \le 1$), so $\gamma_* = \ln(9\sqrt{2}/10) > 0$!
   - Conversely, $\gamma_* < 0$ succeeds even when $\gamma_2 \ge 0$ (both `(38)` and Theorem 3 fail!): for $K = 2, d = 1$ with $\mathbb{P}(A_r = 4) = 1/6, \mathbb{P}(A_r = 1/64) = 5/6$, both $s = 2$ ($> 5$) and $s = 1$ ($> 4/3$) exceed $1$, yet $s = 1/2$ gives $2\mathbb{E}[|A_r|^{1/2}] = \frac{7}{8} < 1$, so $\gamma_{\mathrm{mix}} \le \gamma_* \le 2\ln(7/8) < 0$. For a branching `(34)–(37)` boundary example, take $K = 2, d = 1$ with $\mathbb{P}(A_r = 2) = 1/8, \mathbb{P}(A_r = 1/4) = 7/8$: then $e_1 = 2\mathbb{E}[A_r] = 15/16 < 1$ and $e_2 = 2\mathbb{E}[A_r^2] = 71/64 > 1$, so $A_r^* = A_r/\sqrt{e_2}$ has $\gamma_2(A_1^*, A_2^*) = 0$ while $\gamma_{\mathrm{mix}}(A_1^*, A_2^*) \le \gamma_*(A_1^*, A_2^*) \le \ln(e_1/\sqrt{e_2}) = \frac{1}{2}\ln(225/284) < 0$.

### Statement of Theorem 5

Under the hypotheses of Theorem 3 (`Y_0, A_r, b \in L_2` and conditions `(34)–(36)` giving `(37)`), replace `(38)` by
$$\gamma_{\mathrm{mix}}(A_1^*, \dots, A_K^*) < 0. \tag{38''}$$
Then:
- **(a)** The limiting operator $T(\mu) = \operatorname{Law}(\sum_{r=1}^K A_r^* X^{(r)} + b^*)$ has a **unique** fixed point $\mathcal{L}(X)$ (in $\mathcal{M}_2^d(0)$ if $\gamma_2(A_1^*,\dots,A_K^*) < 0$, and in $\mathcal{M}_s^d$ for any $s \in (0, 1]$ with $\gamma_s(A_1^*,\dots,A_K^*) < 0$ if $\gamma_*(A_1^*,\dots,A_K^*) < 0$; when both hold, the fixed points coincide because $\mathcal{M}_2^d(0) \subseteq \mathcal{M}_s^d$).
- **(b)** $X_n \xrightarrow{\mathcal{D}} X$ as $n \to \infty$; moreover, if $\gamma_2(A_1^*,\dots,A_K^*) < 0$ then $\ell_2(X_n, X) \to 0$, and if $\gamma_s(A_1^*,\dots,A_K^*) < 0$ for some $s \in (0, 1]$ then $d_s(X_n, X) := \inf_{(U,V)} \mathbb{E}[\|U - V\|_2^s] \to 0$ (hence also $\mathbb{E}[\|X_n\|_2^s] \to \mathbb{E}[\|X\|_2^s]$).

**Proof of Property 1 ($\gamma_*(A_1) = \gamma(A_1)$ at $K = 1$).** Let $Z \ge 0$ be any random variable with $\mathbb{E}[Z] < \infty$, and set $h_s(z) := (z^s - 1)/s$ for $s \in (0, 1]$ (with $0^s = 0$). For each fixed $z \ge 0$, $s \mapsto h_s(z)$ is non-decreasing on $(0, 1]$ (by convexity of $s \mapsto z^s$ for $z > 0$, and $-1/s$ for $z = 0$) and decreases pointwise to $\ln z \in [-\infty, \infty)$ as $s \downarrow 0$. On $\{Z \ge 1\}$, $0 \le h_s(Z) \le Z - 1 \in L_1$, so $\mathbb{E}[h_s(Z)\mathbf{1}_{\{Z \ge 1\}}] \downarrow \mathbb{E}[\ln^+ Z] < \infty$ by dominated convergence; on $\{Z < 1\}$, $-h_s(Z) \ge 0$ increases monotonically to $\ln^- Z \in [0, \infty]$, so $\mathbb{E}[h_s(Z)\mathbf{1}_{\{Z < 1\}}] \downarrow -\mathbb{E}[\ln^- Z] \in [-\infty, 0]$ by monotone convergence. Summing gives $\lim_{s\downarrow 0}(\mathbb{E}[Z^s] - 1)/s = \mathbb{E}[\ln Z] \in [-\infty, \infty)$.
- If $\mathbb{E}[\ln Z] = -\infty$, then $\frac{1}{s}\ln\mathbb{E}[Z^s] \le (\mathbb{E}[Z^s] - 1)/s \to -\infty$ (using $\ln u \le u - 1$ for $u > 0$, and $\ln 0 = -\infty$).
- If $\mathbb{E}[\ln Z] = L \in (-\infty, \infty)$, then $\mathbb{E}[Z^s] = 1 + sL + o(s)$ as $s \downarrow 0$, so $\frac{1}{s}\ln\mathbb{E}[Z^s] \to L = \mathbb{E}[\ln Z]$.
Moreover, for $0 < s_1 < s_2 \le 1$, Jensen's inequality on concave $u \mapsto u^{s_1/s_2}$ yields $\frac{1}{s_1}\ln\mathbb{E}[Z^{s_1}] \le \frac{1}{s_2}\ln\mathbb{E}[Z^{s_2}]$. Hence $\inf_{s \in (0, 1]} \frac{1}{s}\ln\mathbb{E}[Z^s] = \mathbb{E}[\ln Z]$. Applying this to $Z_n := \|A'_1\cdots A'_n\|_{\mathrm{op}}$ (which satisfies $\mathbb{E}[Z_n] \le (\mathbb{E}[\|A'_1\|_{\mathrm{op}}])^n < \infty$ since $A_1 \in L_2$) and exchanging the two infima gives $\gamma_*(A_1) = \inf_{n\ge 1} \frac{1}{n}\mathbb{E}\ln\|A'_1\cdots A'_n\|_{\mathrm{op}} = \gamma(A_1)$. Finally $\gamma(A_1) \le \gamma_2(A_1)$ by Theorem 1's Jensen step, so $\gamma_{\mathrm{mix}}(A_1) = \gamma(A_1)$. $\square$

**Proof of Theorem 5.** If $\gamma_2(A_1^*, \dots, A_K^*) < 0$, Theorem 3 yields a unique fixed point $\mathcal{L}(X) \in \mathcal{M}_2^d(0)$ and $\ell_2(X_n, X) \to 0$, which implies $X_n \xrightarrow{\mathcal{D}} X$.

Now suppose $\gamma_*(A_1^*, \dots, A_K^*) < 0$. Then there exist $s \in (0, 1]$ and $m \ge 1$ such that
$$\theta := \mathbb{E}\!\left[\sum_{w \in \{1,\dots,K\}^m} \|B_w^*\|_{\mathrm{op}}^s\right] < 1.$$
Let $\mathcal{M}_s^d$ be the space of Borel probability measures $\mu$ on $\mathbb{R}^d$ with $\int \|x\|_2^s\,d\mu(x) < \infty$, equipped with the Wasserstein-$s$ metric
$$d_s(\mu, \nu) := \inf\left\{\mathbb{E}[\|U - V\|_2^s] : U \sim \mu,\; V \sim \nu\right\}.$$
Using $\|x + y\|_2^s \le \|x\|_2^s + \|y\|_2^s$ for $s \in (0, 1]$, $(\mathcal{M}_s^d, d_s)$ is a complete metric space:
- *Definiteness & weak-convergence control:* for any bounded $1$-Lipschitz function $f$ with $|f| \le C$ and any coupling $(U, V)$, $|\mathbb{E}[f(U) - f(V)]| \le \mathbb{E}[\min(2C, \|U - V\|_2)] \le (2C)^{1-s}\mathbb{E}[\|U - V\|_2^s]$ (checking $t \le 2C$ and $t > 2C$ separately). Thus $d_s(\mu, \nu) = 0 \implies \mu = \nu$, and $d_s(\mu_n, \mu) \to 0 \implies \mu_n \xrightarrow{\mathcal{D}} \mu$ by the Portmanteau theorem.
- *Completeness:* for any $d_s$-Cauchy sequence, extract a subsequence $(\mu_{k_j})$ with $d_s(\mu_{k_j}, \mu_{k_{j+1}}) < 2^{-j}$ and glue couplings sequentially on one probability space to obtain $U_j \sim \mu_{k_j}$ with $\mathbb{E}[\|U_j - U_{j+1}\|_2^s] < 2^{-j}$. By monotone convergence $\sum_{j=1}^\infty \|U_j - U_{j+1}\|_2^s < \infty$ a.s., so $\|U_j - U_{j+1}\|_2 \le 1$ eventually and hence $\sum \|U_j - U_{j+1}\|_2 \le \sum \|U_j - U_{j+1}\|_2^s$ (on the tail), so $U_j \to U$ a.s. By Fatou's lemma, $\mathbb{E}[\|U_j - U\|_2^s] \le \liminf_{M\to\infty}\mathbb{E}[\|U_j - U_M\|_2^s] \le 2^{1-j} \to 0$, giving $\mathcal{L}(U) \in \mathcal{M}_s^d$ and $d_s(\mu_k, \mathcal{L}(U)) \to 0$.

*Step 1 (Existence & uniqueness).* Since $A_r^*, b^* \in L_2 \subseteq L_s$ and $s \in (0, 1]$, subadditivity gives $\mathbb{E}[\|T(\mu)\|_2^s] \le \sum_{r=1}^K \mathbb{E}[\|A_r^*\|_{\mathrm{op}}^s]\int \|x\|_2^s\,d\mu(x) + \mathbb{E}[\|b^*\|_2^s] < \infty$, so $T(\mathcal{M}_s^d) \subseteq \mathcal{M}_s^d$. Iterating $T$ $m$ times gives
$$T^m(\mu) = \operatorname{Law}\!\left(\sum_{w \in \{1,\dots,K\}^m} B_w^* Z^{(w)} + R_*^{(m)}\right), \qquad R_*^{(m)} := b_\emptyset^* + \sum_{j=1}^{m-1}\sum_{|w|=j} B_w^* b_w^*,$$
where $Z^{(w)} \stackrel{\text{i.i.d.}}{\sim} \mu$ are independent of all tree copies $(A_{u,1}^*,\dots,A_{u,K}^*, b_u^*)$. For any $\mu, \nu \in \mathcal{M}_s^d$ and $\varepsilon > 0$, taking i.i.d. couplings $(U^{(w)}, V^{(w)})$ of $(\mu, \nu)$ independent of all $(A^*, b^*)$ with $\mathbb{E}[\|U^{(w)} - V^{(w)}\|_2^s] \le d_s(\mu, \nu) + \varepsilon$, subadditivity yields
$$d_s(T^m(\mu), T^m(\nu)) \le \sum_{|w|=m} \mathbb{E}[\|B_w^*\|_{\mathrm{op}}^s]\,\mathbb{E}[\|U^{(w)} - V^{(w)}\|_2^s] \le \theta(d_s(\mu, \nu) + \varepsilon).$$
Letting $\varepsilon \downarrow 0$ gives $d_s(T^m(\mu), T^m(\nu)) \le \theta\,d_s(\mu, \nu)$ with $\theta < 1$. By Banach's fixed-point theorem, $T^m$ has a unique fixed point $\mathcal{L}(X) \in \mathcal{M}_s^d$. Since $T(\mathcal{M}_s^d) \subseteq \mathcal{M}_s^d$ and $T^m(T(\mathcal{L}(X))) = T(T^m(\mathcal{L}(X))) = T(\mathcal{L}(X))$, uniqueness forces $T(\mathcal{L}(X)) = \mathcal{L}(X)$.

*Step 2 (Convergence $d_s(X_n, X) \to 0$ and $X_n \xrightarrow{\mathcal{D}} X$).* For every $n > m$, iterating the rescaled recurrence $X_k \stackrel{D}{=} \sum_{r=1}^K A_r^{(k)} X_{k-1}^{(r)} + b^{(k)}$ for $m$ steps yields
$$X_n \stackrel{D}{=} \sum_{w \in \{1,\dots,K\}^m} B_w^{(n,m)} X_{n-m}^{(w)} + R_n^{(m)},$$
where $B_w^{(n,j)} := A_{\emptyset,r_1}^{(n)} A_{(r_1),r_2}^{(n-1)}\cdots A_{(r_1,\dots,r_{j-1}),r_j}^{(n-j+1)}$ and $R_n^{(m)} := b_\emptyset^{(n)} + \sum_{j=1}^{m-1}\sum_{|w|=j} B_w^{(n,j)} b_w^{(n-j)}$, constructed on the same tree of i.i.d. draws $(A_{u,1},\dots,A_{u,K}, b_u)$ as $(B_w^*, R_*^{(m)})$ via the deterministic scalings in `(37)`. Taking i.i.d. couplings $(X_{n-m}^{(w)}, X^{(w)})$ of $(X_{n-m}, X)$ independent of all $(A, b)$ with $\mathbb{E}[\|X_{n-m}^{(w)} - X^{(w)}\|_2^s] \le d_s(X_{n-m}, X) + 2^{-n}$, subadditivity gives
$$d_s(X_n, X) \le \theta_n\big(d_s(X_{n-m}, X) + 2^{-n}\big) + \sum_{|w|=m}\mathbb{E}[\|B_w^{(n,m)} - B_w^*\|_{\mathrm{op}}^s]\,\mathbb{E}[\|X\|_2^s] + \mathbb{E}[\|R_n^{(m)} - R_*^{(m)}\|_2^s],$$
where $\theta_n := \sum_{|w|=m} \mathbb{E}[\|B_w^{(n,m)}\|_{\mathrm{op}}^s]$. Because $m$ is fixed and finite, $A_r^{(k)} \xrightarrow{L_2} A_r^*$, $b^{(k)} \xrightarrow{L_2} b^*$, and distinct tree levels are independent:
- Telescoping $M_{n,1}\cdots M_{n,j} - M_1\cdots M_j = \sum_{t=1}^j M_{n,1}\cdots M_{n,t-1}(M_{n,t}-M_t)M_{t+1}\cdots M_j$ and using $\|AB\|_F \le \|A\|_F\|B\|_F$ plus independence across levels gives $\mathbb{E}[\|B_w^{(n,j)} - B_w^*\|_F^2] \to 0$ for every $1 \le j \le m$ and $|w| = j$.
- By independence of $B_w^{(n,j)}$ (levels $n,\dots,n-j+1$) and $b_w^{(n-j)}$ (level $n-j$), $\mathbb{E}[\|B_w^{(n,j)} b_w^{(n-j)} - B_w^* b_w^*\|_2^2] \to 0$, so $\mathbb{E}[\|R_n^{(m)} - R_*^{(m)}\|_2^2] \to 0$.
- By Hölder/Jensen ($\mathbb{E}[U^s] \le (\mathbb{E}[U^2])^{s/2}$ for $s \in (0, 1]$) and $\|\cdot\|_{\mathrm{op}} \le \|\cdot\|_F$, both $\mathbb{E}[\|B_w^{(n,m)} - B_w^*\|_{\mathrm{op}}^s] \to 0$ and $\mathbb{E}[\|R_n^{(m)} - R_*^{(m)}\|_2^s] \to 0$; by subadditivity $|\|B_w^{(n,m)}\|_{\mathrm{op}}^s - \|B_w^*\|_{\mathrm{op}}^s| \le \|B_w^{(n,m)} - B_w^*\|_{\mathrm{op}}^s$, we also have $\theta_n \to \theta < 1$.

Pick $n_0 > m$ such that $\theta_n \le \bar\theta := (1 + \theta)/2 < 1$ for all $n \ge n_0$. Then $d_s(X_n, X) \le \bar\theta\,d_s(X_{n-m}, X) + \tilde\varepsilon_n$ for all $n \ge n_0$, with $\tilde\varepsilon_n \to 0$. Applying the scalar contraction lemma separately to each of the $m$ residue classes $n \equiv r \pmod m$ (each starting from a finite $d_s(X_r, X) \le \mathbb{E}[\|X_r\|_2^s] + \mathbb{E}[\|X\|_2^s] < \infty$) yields $d_s(X_n, X) \to 0$ as $n \to \infty$, hence $X_n \xrightarrow{\mathcal{D}} X$ (and $|\mathbb{E}[\|X_n\|_2^s] - \mathbb{E}[\|X\|_2^s]| \le d_s(X_n, X) \to 0$). $\square$

## Explicit Non-Claims

- In the distributional regime $\gamma_* < 0$ with $s \in (0, 1)$, Theorem 5 guarantees $d_s(X_n, X) \to 0$ and $X_n \xrightarrow{\mathcal{D}} X$, without claiming $X \in L_2$ (which requires $\gamma_2 < 0$, proved sharp in Theorem 3, and impossible from pathwise $\gamma(A_1^*)$ alone by Proposition 4).
- We do **not** claim that $\gamma_{\mathrm{mix}}(A_1^*, \dots, A_K^*) < 0$ is necessary for weak convergence $X_n \xrightarrow{\mathcal{D}} X$ when $K \ge 2$ (e.g., critical Biggins martingales / boundary smoothing transforms).
- Not externally peer reviewed and not formalized in Lean 4.
