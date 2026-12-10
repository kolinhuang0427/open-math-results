# Optimal $q$-Independent Rank Bounds for Complex Design Matrices and Exact $\{0, \pm 1\}$ Tightness

**Target:** `targets/barak-1009.4375-design-matrix-q-indep`  
**Primary Source:** Boaz Barak, Zeev Dvir, Avi Wigderson, and Amir Yehudayoff, *"Rank Bounds for Design Matrices with Applications to Combinatorial Geometry and Locally Correctable Codes"*, `arXiv:1009.4375v2` / *STOC* 2011 (`DOI:10.1145/1993636.1993705`), `designrank-16.tex` §9, lines 1591–1594.  
**Resolution Status:** Complete unconditional sharp resolution (exact constant-$1$ $q$-free and $m$-free rank lower bound via self-contained exact weighted $\ell_2^2$-scaling, matching Alon's $0/1$ bound identically, paired with explicit $\{0, \pm 1\} \subset \mathbb{Q}$ tightness families attaining literal equality on $\mathrm{AG}(2, 2^e)$ and sharp quadratic corank $\operatorname{corank}_{\mathbb{Q}} > \frac{1}{2}(tn/k)^2$ on $\mathrm{AG}(d, 2^e)$ for all $d \ge 2$).

---

## 1. Problem Statement, Prior Art, and Main Results

### 1.1 Primary Problem Statement (BDWY11)

Recall Definition 3.1 of Barak–Dvir–Wigderson–Yehudayoff (`arXiv:1009.4375v2`, `designrank-16.tex` L463–471):

> **Definition 1.1 (Design matrix).** Let $A = (a_{ij}) \in \mathbb{F}^{m \times n}$ be a matrix over a field $\mathbb{F}$. For $i \in [m]$ let $R_i := \{j \in [n] : a_{ij} \neq 0\}$ denote the support of row $i$, and for $j \in [n]$ let $C_j := \{i \in [m] : a_{ij} \neq 0\}$ denote the support of column $j$. We say that $A$ is a **$(q, k, t)$-design matrix** if:
> 1. $|R_i| \le q$ for all $i \in [m]$;
> 2. $|C_j| \ge k$ for all $j \in [n]$;
> 3. $|C_{j_1} \cap C_{j_2}| \le t$ for all $j_1 \neq j_2 \in [n]$.

Note that a design matrix is constrained *solely* by its zero/nonzero pattern; its nonzero entries may take arbitrary values in $\mathbb{C}$ (allowing arbitrary linear cancellations). In §9 (`designrank-16.tex` L1591–1594), Barak, Dvir, Wigderson, and Yehudayoff posed:

> *"Our rank bound for design matrices has a dependence on $q$, the number of non-zeros in each row. Can this dependency be removed? This might be possible since a bound on $q$ follows indirectly from specifying the bound on $t$, the sizes of the intersections. Removing this dependency might also enable us to argue about square matrices. Our results so far are interesting only in the range of parameters where the number of rows is much larger than the number of columns."*

### 1.2 Prior Art and Attribution

To place our results accurately within the literature, we explicitly credit all prior milestones:

| Work | General $(q, k, t)$ Bound | $q$-Free ($m$-Free) Bound | Square $n \times n$ Bound | Tightness / Lower Bound on Corank |
|---|---|---|---|---|
| **BDWY11** (`arXiv:1009.4375v2` / *STOC* 2011) | $n - \bigl(\frac{qtn}{2k}\bigr)^2$ | — | — (vacuous) | — |
| **DSW14** (`arXiv:1211.0330` / *Forum Math. Sigma* **2**, 2014, `10.1017/fms.2014.2`) | $\frac{n}{1 + \frac{q(q-1)mt}{nk^2}}$ (Thm 1.3), $\frac{n}{1 + \frac{q(q-1)t}{k}}$ (Cor 1.4) | $n - \frac{36 m n^2 t^3}{k^4}$ (Thm 1.5*), $n - \frac{36 n^3 t^3}{k^3}$ (Cor 1.6*) | $\Omega\!\left(\frac{k^4}{n t^3}\right)$ (Thm 4.1; vacuous for $k \le n^{1/4}$) | — |
| **DEPRS25** (Dadush–Eisenbrand–Pinchasi–Rothvoss–Singer, `arXiv:2510.20301` / *SODA* 2026, `DOI:10.1137/1.9781611978971.34`) | $\frac{n}{1 + \frac{t(q-1)}{k}}$ (Thm 1.12; used in KL26 `arXiv:2610.21415v1`) | — | — | — |
| **This Work (Theorems 1–3)** | $\frac{n}{1 + t/\min_j h_j(A)} \ge \frac{n}{1 + \frac{t(q-1)}{k}}$ (Thm 1 & Cor 2.3) | **$\frac{n}{1 + \frac{t^2(n-1)}{k^2}} \ge n - \frac{n(n-1)t^2}{k^2}$** (Thm 2, **exact constant $1$**) | **$\frac{n k^2}{k^2 + (n-1)t^2} = \Omega\!\bigl(\min(n, \frac{k^2}{t^2})\bigr)$** (Cor 2.2; $> \frac{n}{2}$ on $\mathrm{PG}(2,p)$) | **Exact equality** $\operatorname{rank}_{\mathbb{Q}} = \frac{q^2+q}{2}$ on $\mathrm{AG}(2,2^e)$; $\operatorname{corank}_{\mathbb{Q}} > \frac{1}{2}(\frac{tn}{k})^2$ on $\mathrm{AG}(d,2^e)$ (Thm 3) |

*\*Remark on prior art:* Dvir, Saraf, and Wigderson (**DSW14**, `arXiv:1211.0330` / *Forum Math. Sigma* **2**, e4, 2014, `DOI:10.1017/fms.2014.2`) were the first to remove the dependence on $q$ qualitatively, proving Theorem 1.5, Corollary 1.6, and Theorem 4.1 (establishing $\operatorname{rank}_{\mathbb{C}}(A) = \Omega(n)$ for projective-plane-support square matrices). Note that on p. 15 of DSW14, substituting $M_{ii} \ge (k-\varepsilon)k/(6nt)$ into Lemma 3.5 yields $1/(M_{ii}^2) \approx 36 n^2 t^2 / k^4$ rather than $6 n^2 t^2 / k^4$, so the proof in DSW14 gives constant $36$ rather than the printed $6$. **DEPRS25** (`arXiv:2510.20301` / *SODA* 2026, pp. 871–879, `DOI:10.1137/1.9781611978971.34`, Theorem 1.12; subsequently used by Kroeker–Lund `arXiv:2610.21415v1`, Oct 2026) improved DSW14's $q$-dependent Corollary 1.4 by a factor of $q$ to $\frac{n}{1 + t(q-1)/k}$, without addressing the $q$-free or square-matrix bounds of DSW14 Theorem 1.5, Corollary 1.6, and Theorem 4.1. For $0/1$-valued matrices with equal column weights $|C_j| = k$ (no complex cancellations), the trace/Frobenius Gram-matrix argument of Alon (**Alon 2003**, *Discrete Math.* **273**(1–3):31–53; **Alon 2009**, *Combin. Probab. Comput.* **18**(1–2):3–15, `DOI:10.1017/S0963548307008917`) applied directly to $M = A^T A$ yields $\operatorname{rank}(A) \ge \frac{n}{1 + (n-1)t^2/k^2}$.

Our contribution resolves the $q$-free and square-matrix problem **sharply and unconditionally** over arbitrary complex entries:
1. We replace the uniform $c$-cover and Rothblum–Schneider $\varepsilon$-scaling framework of BDWY11/DSW14/DEPRS25 with a **direct, self-contained, exact ($\varepsilon = 0$) weighted $\ell_2^2$-scaling** tailored to each row's exact support size $|R_i|$, yielding a unified **harmonic-degree rank bound** (Theorem 1) that also recovers DEPRS25 Theorem 1.12 in one line (Corollary 2.3).
2. Applying Cauchy–Schwarz per column immediately yields the **optimal $q$-free and $m$-free rank bound** $\operatorname{rank}_{\mathbb{C}}(A) \ge \frac{n k^2}{k^2 + (n-1)t^2} \ge n - \frac{n(n-1)t^2}{k^2}$ (Theorem 2), which matches Alon's (2003, 2009) $0/1$ Gram-matrix bound **with exact constant $1$** for arbitrary complex matrices, improves DSW14 Corollary 1.6 from cubic $O((tn/k)^3)$ to quadratic $(tn/k)^2$, and improves DSW14 Theorem 4.1 for square matrices quadratically from $\Omega(k^4/(nt^3))$ to $\Omega(\min(n, k^2/t^2))$ (giving $> n/2$ explicitly for $\mathrm{PG}(2,p)$ instead of $n/37$ and remaining nontrivial down to $k = \Omega(t)$).
3. We prove via explicit $\{0, \pm 1\}$-valued character matrices over $\mathbb{F}_{2^e}$ and Artin–Schreier dual hyperovals (Theorem 3) that **both the constant $1$ in $\frac{nk^2}{k^2 + (n-1)t^2}$ (and in $\frac{n}{1 + t(q-1)/k}$) and the quadratic corank exponent $(tn/k)^2$ in the high-rank regime $k \gg t\sqrt{n}$ are tight over $\mathbb{Q}$ and $\mathbb{C}$**, refuting any bound of the form $n - o((tn/k)^2)$.

---

### 1.3 Statements of Main Results

For any matrix $A \in \mathbb{C}^{m \times n}$ with column supports $C_j$ and row supports $R_i$, define the iterative **weight-$1$ peeling** of $A$ as follows: initialize $I^{(0)} := \{i \in [m] : R_i \neq \emptyset\}$ and $J^{(0)} := [n]$; while there exists a row $i_s \in I^{(s)}$ with $|R_{i_s} \cap J^{(s)}| = 1$, let $j_s$ be its unique column index in $J^{(s)}$, set $J^{(s+1)} := J^{(s)} \setminus \{j_s\}$ and $I^{(s+1)} := \{i \in I^{(s)} : R_i \cap J^{(s+1)} \neq \emptyset\}$, and increment $s$. Let $n_1 \in \{0, 1, \dots, n\}$ be the number of peeled columns, $J_{\mathrm{rem}} := J^{(n_1)}$, $I_{\mathrm{rem}} := I^{(n_1)}$, $n' := |J_{\mathrm{rem}}| = n - n_1$, and $R_i^{\mathrm{rem}} := R_i \cap J_{\mathrm{rem}}$ for $i \in I_{\mathrm{rem}}$.

For each column $j \in J_{\mathrm{rem}}$, every $i \in C_j$ lies in $I_{\mathrm{rem}}$ and has $|R_i^{\mathrm{rem}}| \ge 2$ (Lemma 3.1); define its **peeled harmonic column degree** by
$$h_j^{\mathrm{rem}}(A) := \sum_{i \in C_j} \frac{1}{|R_i^{\mathrm{rem}}| - 1},$$
and for any $j \in [n]$ define the **unpeeled harmonic column degree** $h_j(A) := \sum_{i \in C_j} \frac{1}{|R_i| - 1} \in (0, \infty]$ (with the convention $\frac{1}{0} = +\infty$ if $|R_i| = 1$). Also set
$$S_{\max}(A) := \max_{j \in [n]} \sum_{j' \in [n] \setminus \{j\}} |C_j \cap C_{j'}|$$
(with the empty sum equal to $0$ when $n = 1$).

> **Theorem 1 (Harmonic-Degree Rank Bound via Exact Weighted $\ell_2^2$-Scaling).** Let $A \in \mathbb{C}^{m \times n}$ be any matrix with no zero columns ($|C_j| \ge 1$ for all $j \in [n]$), and let $t := \max_{j_1 \neq j_2} |C_{j_1} \cap C_{j_2}|$ (with $t := 0$ if $n = 1$). Let $n_1, J_{\mathrm{rem}}, h_j^{\mathrm{rem}}(A)$ be defined by iterative weight-$1$ peeling.
> 1. If $n' = n - n_1 = 0$, then $\operatorname{rank}_{\mathbb{C}}(A) = n$.
> 2. If $n' \ge 1$ (which forces $n' \ge 2$ and $t \ge 1$), then for every choice of real weights $0 \le d_j \le h_j^{\mathrm{rem}}(A)$ ($j \in J_{\mathrm{rem}}$) not all zero,
> $$\operatorname{rank}_{\mathbb{C}}(A) \;\ge\; n_1 + \frac{\left(\sum_{j \in J_{\mathrm{rem}}} d_j\right)^2}{\sum_{j \in J_{\mathrm{rem}}} d_j^2 + t \sum_{j \in J_{\mathrm{rem}}} d_j}.$$
> In particular, taking $d_j = \min_{\ell \in J_{\mathrm{rem}}} h_\ell^{\mathrm{rem}}(A)$ yields
> $$\operatorname{rank}_{\mathbb{C}}(A) \;\ge\; n_1 + \frac{n - n_1}{1 + \dfrac{t}{\min_{j \in J_{\mathrm{rem}}} h_j^{\mathrm{rem}}(A)}} \;\ge\; \frac{n}{1 + \dfrac{t}{\min_{j \in [n]} h_j(A)}}$$
> (with $t/\infty := 0$).

> **Theorem 2 (Optimal $q$-Free and $m$-Free Rank Bound with Exact Constant $1$).** Let $A \in \mathbb{C}^{m \times n}$ be any complex matrix such that $|C_j| \ge k \ge 1$ for all $j \in [n]$ and $|C_{j_1} \cap C_{j_2}| \le t$ for all $j_1 \neq j_2 \in [n]$ (with **no** row-sparsity bound $q$, **no** row-count bound $m$, and **no** restriction $k \le nt$). Then:
> $$\operatorname{rank}_{\mathbb{C}}(A) \;\ge\; \frac{n}{1 + \dfrac{t \cdot S_{\max}(A)}{k^2}} \;\ge\; \frac{n}{1 + \dfrac{t^2 (n - 1)}{k^2}} \;=\; \frac{n k^2}{k^2 + (n - 1) t^2} \;\ge\; n - \frac{n(n - 1) t^2}{k^2}.$$
> Moreover, the following immediate corollaries hold:
> - **Corollary 2.1 (Characteristic $0$ and Large Finite Characteristic):** All inequalities of Theorems 1 and 2 hold over every field $\mathbb{F}$ of characteristic $0$, and over every field $\mathbb{F}$ of finite characteristic $p > P_0(m, n)$ for an explicit threshold $P_0(m, n)$ depending only on $m$ and $n$.
> - **Corollary 2.2 (Square Design Matrices):** For any $n \times n$ matrix $A$ over $\mathbb{C}$ with $|C_j| \ge k \ge 1$ and $|C_{j_1} \cap C_{j_2}| \le t$,
> $$\operatorname{rank}_{\mathbb{C}}(A) \;\ge\; \frac{n k^2}{k^2 + (n - 1) t^2} \;\ge\; \frac{1}{2} \min\!\left(n,\, \frac{k^2}{t^2}\right)$$
> (with $k^2/0 := +\infty$ when $t = 0$).
> In particular, any matrix over $\mathbb{C}$ with the zero/nonzero support of a finite projective plane of order $p$ ($m = n = p^2 + p + 1$, $k = p + 1$, $t = 1$) satisfies
> $$\operatorname{rank}_{\mathbb{C}}(A) \;\ge\; \frac{(p + 1)(p^2 + p + 1)}{2p + 1} \;>\; \frac{n}{2} + \frac{1}{4}\sqrt{n}.$$
> - **Corollary 2.3 (One-Line Recovery of DEPRS25 Theorem 1.12):** If additionally $|R_i| \le q$ for all $i \in [m]$ (with $q \ge 1$), then $h_j(A) \ge k/(q - 1)$ for all $j$ (or $h_j = \infty$ if $q = 1$), so Theorem 1 immediately gives
> $$\operatorname{rank}_{\mathbb{C}}(A) \;\ge\; \frac{n}{1 + \dfrac{t(q - 1)}{k}}.$$

> **Theorem 3 (Exact Sharpness over $\{0, \pm 1\} \subset \mathbb{Q}$ via $\mathbb{F}_{2^e}$ Additive Characters and Artin–Schreier Dual Hyperovals).** For every integer $e \ge 1$ (set $q := 2^e$), every dimension $d \ge 2$, and every multiplicity $t \ge 1$, there exists an explicit $\{0, +1, -1\}$-matrix $A_{d, e, t}$ whose zero/nonzero support consists of $t$ stacked copies of the point-line incidence matrix of the affine space $\mathrm{AG}(d, q)$ (so $n = q^d$ columns, $m = t q^{d-1} \frac{q^d - 1}{q - 1}$ rows, $|R_i| = q$ for all $i$, $|C_j| = k = t \frac{q^d - 1}{q - 1}$ for all $j$, and $|C_{j_1} \cap C_{j_2}| = t$ for all $j_1 \neq j_2$) such that:
> 1. **Exact Equality for $d = 2$ (Constant $1$ Unimprovable):** For every $e \ge 1$ and $t \ge 1$, $A_{2, e, t}$ attains **exact equality** in Theorem 1, Theorem 2, and Corollary 2.3 (DEPRS25 Theorem 1.12) simultaneously:
> $$\operatorname{rank}_{\mathbb{Q}}(A_{2, e, t}) \;=\; \operatorname{rank}_{\mathbb{C}}(A_{2, e, t}) \;=\; \frac{q^2 + q}{2} \;=\; \frac{n}{1 + \dfrac{t^2(n - 1)}{k^2}} \;=\; \frac{n}{1 + \dfrac{t(q - 1)}{k}}.$$
> Moreover, for every $b \ge 1$, the block-diagonal sum $A_{2, e, t}^{\oplus b}$ ($n = b q^2$, $|R_i| = q$, $k = t(q+1)$, $t_{\max} = t$, $S_{\max} = t(q^2 - 1)$) attains exact equality $\operatorname{rank}_{\mathbb{Q}} = \operatorname{rank}_{\mathbb{C}} = b \frac{q^2 + q}{2}$ in Theorem 1, the $S_{\max}$-bound of Theorem 2, and Corollary 2.3.
> 2. **Asymptotic Sharpness on Square Projective Planes $\mathrm{PG}(2, 2^e)$:** Embedding $A_{2, e, 1}$ into $\mathrm{PG}(2, q)$ yields an explicit $(q^2 + q + 1) \times (q^2 + q + 1)$ $\{0, +1, -1\}$-matrix $A_{\mathrm{PG}(2, q)}$ with the exact zero/nonzero support of $\mathrm{PG}(2, q)$ satisfying
> $$\left\lceil \frac{(q + 1)(q^2 + q + 1)}{2q + 1} \right\rceil \;\le\; \operatorname{rank}_{\mathbb{Q}}(A_{\mathrm{PG}(2, q)}) \;=\; \operatorname{rank}_{\mathbb{C}}(A_{\mathrm{PG}(2, q)}) \;\le\; \frac{q^2 + 3q + 2}{2},$$
> pinning down the minimum complex/rational rank of $\mathrm{PG}(2, 2^e)$-support matrices to $\frac{1}{2} n + \Theta(\sqrt{n})$ (whereas the $0/1$ incidence matrix of $\mathrm{PG}(2, q)$ has full rank $n$).
> 3. **Unconditional Optimality of the Quadratic Corank Exponent $(tn/k)^2$ in the High-Rank Regime ($k \gg t\sqrt{n}$):** For **every** $e \ge 1$, $d \ge 2$, and $t \ge 1$,
> $$\frac{1}{2}\left(\frac{t n}{k}\right)^2 \;<\; \frac{q(q - 1)}{2} \;\le\; n - \operatorname{rank}_{\mathbb{Q}}(A_{d, e, t}) \;\le\; \frac{n(n - 1) t^2}{k^2 + (n - 1) t^2} \;<\; \left(\frac{t n}{k}\right)^2.$$
> In particular, taking $d \ge 3$ and $q = 2^e \to \infty$ gives $k = t \frac{q^d - 1}{q - 1} = \Theta(t n^{1 - 1/d}) \gg t \sqrt{n}$ with $\operatorname{corank}_{\mathbb{Q}}(A_{d, e, t}) > \frac{1}{2}(tn/k)^2$, refuting any $q$-free bound of the form $\operatorname{rank}_{\mathbb{C}}(A) \ge n - o((tn/k)^2)$ (such as $n - O(tn/k)$) even for $\{0, \pm 1\}$-matrices.

---

## 2. Self-Contained Exact Weighted $\ell_2^2$-Matrix Scaling

A central technical advantage of our proof is that we avoid Rothblum–Schneider's approximate $\varepsilon$-scaling theorem and uniform $c$-covers completely. Instead, because our target weights $x_{ij}$ are **strictly positive on every nonzero entry** of the matrix, an **exact ($\varepsilon = 0$)** positive diagonal scaling exists unconditionally—even when the support bipartite graph is disconnected, reducible, or contains bridge edges.

> **Lemma 2.1 (Exact Weighted $\ell_2^2$-Scaling).** Let $A = (a_{ij}) \in \mathbb{C}^{m \times n}$ be a matrix with nonempty support $E := \{(i, j) \in [m] \times [n] : a_{ij} \neq 0\}$. Let $(x_{ij})_{(i, j) \in E}$ be any family of **strictly positive** real numbers ($x_{ij} > 0$ for every $(i, j) \in E$), and set
> $$r_i := \sum_{j : (i, j) \in E} x_{ij} \quad (i \in [m]), \qquad c_j := \sum_{i : (i, j) \in E} x_{ij} \quad (j \in [n]).$$
> Then there exist positive real scaling vectors $\rho \in \mathbb{R}_{>0}^m$ and $\gamma \in \mathbb{R}_{>0}^n$ such that the scaled matrix $A' = (a'_{ij})$ defined by $a'_{ij} := \rho_i a_{ij} \gamma_j$ satisfies:
> $$\sum_{j=1}^n |a'_{ij}|^2 = r_i \quad \forall i \in [m], \qquad \text{and} \qquad \sum_{i=1}^m |a'_{ij}|^2 = c_j \quad \forall j \in [n].$$
> Moreover, the scaled squared-magnitude matrix $(|a'_{ij}|^2)_{(i, j) \in E}$ is unique.

*Proof.* Set $P_{ij} := |a_{ij}|^2 > 0$ for each $(i, j) \in E$. Consider the linear map
$$T : \mathbb{R}^m \times \mathbb{R}^n \to \mathbb{R}^E, \qquad (T(u, v))_{ij} := u_i + v_j \quad ((i, j) \in E),$$
and let $W := \operatorname{Im}(T) \subseteq \mathbb{R}^E$ be its image. Since $W$ is a linear subspace of the finite-dimensional real vector space $\mathbb{R}^E$, $W$ is closed in $\mathbb{R}^E$ under the norm $\|z\|_\infty := \max_{(i, j) \in E} |z_{ij}|$.

For each $(i, j) \in E$, define $g_{ij} : \mathbb{R} \to \mathbb{R}$ by
$$g_{ij}(z) := P_{ij} e^z - x_{ij} z.$$
Because **both** $P_{ij} > 0$ and $x_{ij} > 0$:
1. $g'_{ij}(z) = P_{ij} e^z - x_{ij}$ and $g''_{ij}(z) = P_{ij} e^z > 0$ for all $z \in \mathbb{R}$, so $g_{ij}$ is strictly convex and attains its global minimum at $z_{ij}^0 := \ln(x_{ij}/P_{ij})$ with minimum value $m_{ij} := g_{ij}(z_{ij}^0) = x_{ij}\bigl(1 - \ln(x_{ij}/P_{ij})\bigr) \in \mathbb{R}$.
2. $\lim_{z \to +\infty} g_{ij}(z) = +\infty$ (since $P_{ij} > 0$ and $e^z$ dominates $x_{ij} z$) and $\lim_{z \to -\infty} g_{ij}(z) = +\infty$ (since $P_{ij} e^z \to 0$ and $-x_{ij} z \to +\infty$ because $x_{ij} > 0$).

Define $G : W \to \mathbb{R}$ by $G(z) := \sum_{(i, j) \in E} g_{ij}(z_{ij})$, and set $M_0 := \sum_{(i, j) \in E} m_{ij}$. Since $g_{ij}(z_{ij}) \ge m_{ij}$ for all $(i, j) \in E$, for every $z \in W$ and every $(i_0, j_0) \in E$ we have
$$G(z) \;\ge\; g_{i_0 j_0}(z_{i_0 j_0}) + M_0 - m_{i_0 j_0}.$$
By property (2) above, for each $(i, j) \in E$ there exists $R_{ij} > 0$ such that $|t| > R_{ij}$ implies $g_{ij}(t) > G(0) - M_0 + m_{ij}$. Setting $R := \max_{(i, j) \in E} R_{ij}$, any $z \in W$ with $\|z\|_\infty > R$ satisfies $|z_{i_0 j_0}| > R \ge R_{i_0 j_0}$ for some $(i_0, j_0) \in E$, and hence
$$G(z) \;\ge\; g_{i_0 j_0}(z_{i_0 j_0}) + M_0 - m_{i_0 j_0} \;>\; G(0).$$
The set $K := \{z \in W : \|z\|_\infty \le R\}$ is a nonempty ($0 \in K$), closed, bounded—hence compact—subset of the finite-dimensional space $W$. Since $G$ is continuous on $K$, it attains a minimum on $K$ at some $z^* \in K$. Because $G(z^*) \le G(0) < G(z)$ for all $z \in W \setminus K$, $z^*$ is a global minimizer of $G$ over all of $W$; by strict convexity of each $g_{ij}$, $z^*$ is the **unique** global minimizer of $G$ on $W$.

Since $z^* \in W = \operatorname{Im}(T)$, there exists $(u^*, v^*) \in \mathbb{R}^m \times \mathbb{R}^n$ with $T(u^*, v^*) = z^*$. Define $F : \mathbb{R}^m \times \mathbb{R}^n \to \mathbb{R}$ by
$$F(u, v) := G(T(u, v)) = \sum_{(i, j) \in E} P_{ij} e^{u_i + v_j} - \sum_{(i, j) \in E} x_{ij} (u_i + v_j) = \sum_{(i, j) \in E} P_{ij} e^{u_i + v_j} - \sum_{i=1}^m r_i u_i - \sum_{j=1}^n c_j v_j.$$
For every $(u, v) \in \mathbb{R}^m \times \mathbb{R}^n$, $F(u, v) = G(T(u, v)) \ge G(z^*) = F(u^*, v^*)$, so $(u^*, v^*)$ is a global minimizer of the smooth function $F$ on $\mathbb{R}^m \times \mathbb{R}^n$. Therefore all partial derivatives of $F$ vanish at $(u^*, v^*)$:
$$0 = \frac{\partial F}{\partial u_i}(u^*, v^*) = \sum_{j : (i, j) \in E} P_{ij} e^{u^*_i + v^*_j} - r_i \quad \forall i \in [m],$$
$$0 = \frac{\partial F}{\partial v_j}(u^*, v^*) = \sum_{i : (i, j) \in E} P_{ij} e^{u^*_i + v^*_j} - c_j \quad \forall j \in [n].$$
Setting $\rho_i := e^{u^*_i / 2} > 0$, $\gamma_j := e^{v^*_j / 2} > 0$, and $a'_{ij} := \rho_i a_{ij} \gamma_j$, we have $|a'_{ij}|^2 = P_{ij} e^{u^*_i + v^*_j}$ for $(i, j) \in E$ (and $0$ outside $E$), giving $\sum_{j=1}^n |a'_{ij}|^2 = r_i$ for all $i \in [m]$ and $\sum_{i=1}^m |a'_{ij}|^2 = c_j$ for all $j \in [n]$. Finally, any scaling satisfying these marginals gives a stationary point $(u, v)$ of the convex function $F$, hence a global minimizer $T(u, v) = z^*$ of $G$ on $W$, establishing uniqueness of $(|a'_{ij}|^2)_{(i, j) \in E} = (P_{ij} e^{z^*_{ij}})_{(i, j) \in E}$. $\square$

> **Remark 2.2 (Why reducible / disconnected blocks cause no obstruction).** In classical doubly-stochastic Sinkhorn scaling (e.g., Rothblum–Schneider 1989), exact scaling can fail for reducible matrices because a feasible nonnegative matrix $X$ with prescribed uniform marginals may be forced to set $x_{ij} = 0$ on a bridge edge $(i, j) \in E$, allowing $z_{ij} = u_i + v_j \to -\infty$ along the boundary. In Lemma 2.1, $x_{ij} > 0$ holds strictly on *every* edge $(i, j) \in E$, so $g_{ij}(z_{ij}) \to +\infty$ as $z_{ij} \to -\infty$ on every edge alike. Meanwhile, any disconnected components of the bipartite graph $E$ contribute only to $\ker(T)$ (shifting $u_i \mapsto u_i + \lambda$, $v_j \mapsto v_j - \lambda$ on a component), which is quotiented out automatically by minimizing $G$ on $W = \operatorname{Im}(T) \subseteq \mathbb{R}^E$.

---

## 3. Iterative Weight-$1$ Peeling and Proofs of Theorems 1 and 2

### 3.1 Iterative Weight-$1$ Peeling

> **Lemma 3.1 (Properties of Iterative Weight-$1$ Peeling).** Let $A \in \mathbb{C}^{m \times n}$ have $|C_j| \ge 1$ for all $j \in [n]$, and let $(i_0, j_0), \dots, (i_{n_1-1}, j_{n_1-1})$, $I_{\mathrm{rem}}$, $J_{\mathrm{rem}}$, $n' = n - n_1$, and $A_{\mathrm{rem}} := A[I_{\mathrm{rem}}, J_{\mathrm{rem}}]$ be produced by the iterative weight-$1$ peeling procedure of §1.3. Then:
> 1. $\operatorname{rank}_{\mathbb{C}}(A) = n_1 + \operatorname{rank}_{\mathbb{C}}(A_{\mathrm{rem}})$ (with $\operatorname{rank}_{\mathbb{C}}(A_{\mathrm{rem}}) := 0$ if $n' = 0$).
> 2. Every row $i \in I_{\mathrm{rem}}$ satisfies $2 \le |R_i^{\mathrm{rem}}| \le |R_i|$, where $R_i^{\mathrm{rem}} := R_i \cap J_{\mathrm{rem}}$.
> 3. Every column $j \in J_{\mathrm{rem}}$ has support $C_j^{\mathrm{rem}} := \{i \in I_{\mathrm{rem}} : a_{ij} \neq 0\} = C_j$ (no nonzero entry of any unpeeled column is ever deleted).
> 4. If $n' \ge 1$, then $n' \ge 2$, $t = \max_{j_1 \neq j_2} |C_{j_1} \cap C_{j_2}| \ge 1$, and for every $j \in J_{\mathrm{rem}}$,
> $$h_j^{\mathrm{rem}}(A) := \sum_{i \in C_j} \frac{1}{|R_i^{\mathrm{rem}}| - 1} \;\ge\; h_j(A) \qquad \text{and} \qquad \sum_{i \in C_j} (|R_i^{\mathrm{rem}}| - 1) \;=\; \sum_{j' \in J_{\mathrm{rem}} \setminus \{j\}} |C_j \cap C_{j'}| \;\le\; \min\!\big(S_{\max}(A),\, t(n' - 1)\big).$$

*Proof.*
- **(1):** Reorder the columns of $A$ as $(j_0, j_1, \dots, j_{n_1-1}, J_{\mathrm{rem}})$ and the rows as $(i_0, i_1, \dots, i_{n_1-1}, I_{\mathrm{rem}}, I_{\mathrm{del}})$, where $I_{\mathrm{del}} := [m] \setminus (\{i_0, \dots, i_{n_1-1}\} \cup I_{\mathrm{rem}})$. By construction, for every $0 \le s < n_1$, $R_{i_s} \cap J^{(s)} = \{j_s\}$, where $J^{(s)} = \{j_s, j_{s+1}, \dots, j_{n_1-1}\} \cup J_{\mathrm{rem}}$. Hence $a_{i_s, j_s} \neq 0$ and $a_{i_s, j} = 0$ for all $j \in \{j_{s+1}, \dots, j_{n_1-1}\} \cup J_{\mathrm{rem}}$. Therefore the top-left $n_1 \times n_1$ block $L := A[\{i_0, \dots, i_{n_1-1}\}, \{j_0, \dots, j_{n_1-1}\}]$ is lower triangular with all diagonal entries nonzero (hence invertible), and the top-right $n_1 \times n'$ block $A[\{i_0, \dots, i_{n_1-1}\}, J_{\mathrm{rem}}]$ is identically zero. Moreover, every row $i \in I_{\mathrm{del}}$ was removed at some step $s$ because $R_i \cap J^{(s+1)} = \emptyset$ (or had $R_i = \emptyset$), and since $J_{\mathrm{rem}} \subseteq J^{(s+1)}$, we have $R_i \cap J_{\mathrm{rem}} = \emptyset$, so $A[I_{\mathrm{del}}, J_{\mathrm{rem}}] = 0$. Subtracting appropriate linear combinations of the first $n_1$ rows (via $L^{-1}$) eliminates both $A[I_{\mathrm{rem}}, \{j_0, \dots, j_{n_1-1}\}]$ and $A[I_{\mathrm{del}}, \{j_0, \dots, j_{n_1-1}\}]$ without modifying $A[I_{\mathrm{rem}}, J_{\mathrm{rem}}] = A_{\mathrm{rem}}$, transforming $A$ into the block matrix $\begin{pmatrix} L & 0 \\ 0 & A_{\mathrm{rem}} \\ 0 & 0 \end{pmatrix}$. Hence $\operatorname{rank}_{\mathbb{C}}(A) = n_1 + \operatorname{rank}_{\mathbb{C}}(A_{\mathrm{rem}})$.
- **(2):** At termination, every $i \in I_{\mathrm{rem}} = I^{(n_1)}$ satisfies $R_i \cap J_{\mathrm{rem}} \neq \emptyset$ and $|R_i \cap J_{\mathrm{rem}}| \neq 1$, so $2 \le |R_i^{\mathrm{rem}}| \le |R_i|$.
- **(3):** Clearly $C_j^{\mathrm{rem}} \subseteq C_j$. Conversely, if $j \in J_{\mathrm{rem}}$ and $i \in C_j$, then $j \in R_i \cap J_{\mathrm{rem}} \subseteq R_i \cap J^{(s)}$ for all $0 \le s \le n_1$, so $R_i \cap J^{(s)} \neq \emptyset$ at every step, giving $i \in I^{(n_1)} = I_{\mathrm{rem}}$, hence $i \in C_j^{\mathrm{rem}}$.
- **(4):** If $n' \ge 1$, pick $j \in J_{\mathrm{rem}}$. Since $|C_j| \ge 1$, pick $i \in C_j = C_j^{\mathrm{rem}} \subseteq I_{\mathrm{rem}}$. By (2), $|R_i^{\mathrm{rem}}| \ge 2$, so there exists $j' \in R_i^{\mathrm{rem}} \setminus \{j\} \subseteq J_{\mathrm{rem}} \setminus \{j\}$. Thus $n' \ge 2$ and $i \in C_j \cap C_{j'}$, forcing $t \ge 1$. Since $2 \le |R_i^{\mathrm{rem}}| \le |R_i|$ for all $i \in C_j$, we have $\frac{1}{|R_i^{\mathrm{rem}}| - 1} \ge \frac{1}{|R_i| - 1} > 0$, giving $h_j^{\mathrm{rem}}(A) \ge h_j(A)$ (finite). Finally, double-counting pairs $(i, j')$ with $i \in C_j$ and $j' \in R_i^{\mathrm{rem}} \setminus \{j\}$ gives
$$\sum_{i \in C_j} (|R_i^{\mathrm{rem}}| - 1) = \sum_{j' \in J_{\mathrm{rem}} \setminus \{j\}} |C_j \cap C_{j'}| \le \min\!\big(S_{\max}(A),\, t(n' - 1)\big). \quad \square$$

### 3.2 Proof of Theorem 1

If $n' = 0$, Lemma 3.1(1) gives $\operatorname{rank}_{\mathbb{C}}(A) = n_1 = n$, proving part (1) (and the final inequality in part (2) since $n \ge \frac{n}{1 + t / \min_j h_j(A)}$).

Now assume $n' \ge 1$, so by Lemma 3.1(2)–(4), $n' \ge 2$, $t \ge 1$, every row $i \in I_{\mathrm{rem}}$ of $A_{\mathrm{rem}}$ satisfies $|R_i^{\mathrm{rem}}| \ge 2$, and every column $j \in J_{\mathrm{rem}}$ has support $C_j^{\mathrm{rem}} = C_j$ of size $\ge 1$. Let $E_{\mathrm{rem}} := \{(i, j) \in I_{\mathrm{rem}} \times J_{\mathrm{rem}} : a_{ij} \neq 0\} \neq \emptyset$.

Define the strictly positive target weights on $E_{\mathrm{rem}}$ by
$$x_{ij} := \frac{1}{|R_i^{\mathrm{rem}}| - 1} \;>\; 0 \qquad ((i, j) \in E_{\mathrm{rem}}).$$
Their exact row and column marginals are:
$$r_i := \sum_{j \in R_i^{\mathrm{rem}}} x_{ij} = \frac{|R_i^{\mathrm{rem}}|}{|R_i^{\mathrm{rem}}| - 1} \quad (i \in I_{\mathrm{rem}}), \qquad c_j := \sum_{i \in C_j} x_{ij} = h_j^{\mathrm{rem}}(A) > 0 \quad (j \in J_{\mathrm{rem}}).$$
The key cancellation identity is that for **every single row** $i \in I_{\mathrm{rem}}$,
$$\left(1 - \frac{1}{|R_i^{\mathrm{rem}}|}\right) r_i \;=\; \frac{|R_i^{\mathrm{rem}}| - 1}{|R_i^{\mathrm{rem}}|} \cdot \frac{|R_i^{\mathrm{rem}}|}{|R_i^{\mathrm{rem}}| - 1} \;=\; 1. \tag{1}$$

By Lemma 2.1, there exist positive vectors $\rho \in \mathbb{R}_{>0}^{I_{\mathrm{rem}}}$ and $\gamma \in \mathbb{R}_{>0}^{J_{\mathrm{rem}}}$ such that the scaled matrix $A' = (a'_{ij})$ ($a'_{ij} := \rho_i a_{ij} \gamma_j$) satisfies $\operatorname{rank}_{\mathbb{C}}(A') = \operatorname{rank}_{\mathbb{C}}(A_{\mathrm{rem}})$ and
$$\sum_{j \in R_i^{\mathrm{rem}}} |a'_{ij}|^2 = r_i \quad \forall i \in I_{\mathrm{rem}}, \qquad \sum_{i \in C_j} |a'_{ij}|^2 = c_j = h_j^{\mathrm{rem}}(A) \quad \forall j \in J_{\mathrm{rem}}.$$

Now let $(d_j)_{j \in J_{\mathrm{rem}}}$ be any real numbers satisfying $0 \le d_j \le h_j^{\mathrm{rem}}(A)$ and $\sum_{j \in J_{\mathrm{rem}}} d_j > 0$. Define column attenuation factors $\alpha_j := \sqrt{d_j / h_j^{\mathrm{rem}}(A)} \in [0, 1]$ and set $A'' := A' \operatorname{diag}(\alpha)$ (so $a''_{ij} = \alpha_j a'_{ij}$). Then $\operatorname{rank}_{\mathbb{C}}(A'') \le \operatorname{rank}_{\mathbb{C}}(A') = \operatorname{rank}_{\mathbb{C}}(A_{\mathrm{rem}})$, every entry outside $E_{\mathrm{rem}}$ remains zero, each column $j \in J_{\mathrm{rem}}$ has squared $\ell_2$-norm
$$\sum_{i \in I_{\mathrm{rem}}} |a''_{ij}|^2 = \alpha_j^2 h_j^{\mathrm{rem}}(A) = d_j,$$
and each row $i \in I_{\mathrm{rem}}$ has squared $\ell_2$-norm
$$w_i := \sum_{j \in R_i^{\mathrm{rem}}} |a''_{ij}|^2 = \sum_{j \in R_i^{\mathrm{rem}}} \alpha_j^2 |a'_{ij}|^2 \;\le\; \sum_{j \in R_i^{\mathrm{rem}}} |a'_{ij}|^2 = r_i. \tag{2}$$
In particular, $\sum_{i \in I_{\mathrm{rem}}} w_i = \sum_{j \in J_{\mathrm{rem}}} d_j > 0$.

Form the $n' \times n'$ Hermitian positive semidefinite Gram matrix $M := (A'')^* A''$. Then $\operatorname{rank}_{\mathbb{C}}(M) = \operatorname{rank}_{\mathbb{C}}(A'') \le \operatorname{rank}_{\mathbb{C}}(A_{\mathrm{rem}})$, $M_{jj} = d_j$ for all $j \in J_{\mathrm{rem}}$, and $\operatorname{tr}(M) = \sum_{j \in J_{\mathrm{rem}}} d_j > 0$ (so $r := \operatorname{rank}_{\mathbb{C}}(M) \ge 1$).

For any distinct $j_1, j_2 \in J_{\mathrm{rem}}$, we have $M_{j_1 j_2} = \sum_{i \in C_{j_1} \cap C_{j_2}} \overline{a''_{i j_1}} a''_{i j_2}$. Since $|C_{j_1} \cap C_{j_2}| \le t$, the Cauchy–Schwarz inequality gives
$$|M_{j_1 j_2}|^2 \;\le\; |C_{j_1} \cap C_{j_2}| \sum_{i \in C_{j_1} \cap C_{j_2}} |a''_{i j_1}|^2 |a''_{i j_2}|^2 \;\le\; t \sum_{i \in I_{\mathrm{rem}}} |a''_{i j_1}|^2 |a''_{i j_2}|^2.$$
Summing over all ordered pairs $j_1 \neq j_2$ in $J_{\mathrm{rem}}$ and interchanging the order of summation yields
$$\sum_{j_1 \neq j_2} |M_{j_1 j_2}|^2 \;\le\; t \sum_{i \in I_{\mathrm{rem}}} \sum_{\substack{j_1, j_2 \in R_i^{\mathrm{rem}} \\ j_1 \neq j_2}} |a''_{i j_1}|^2 |a''_{i j_2}|^2 \;=\; t \sum_{i \in I_{\mathrm{rem}}} \left( w_i^2 - \sum_{j \in R_i^{\mathrm{rem}}} |a''_{ij}|^4 \right).$$
For each row $i \in I_{\mathrm{rem}}$, applying Cauchy–Schwarz to the $|R_i^{\mathrm{rem}}|$ nonnegative numbers $(|a''_{ij}|^2)_{j \in R_i^{\mathrm{rem}}}$ gives $\sum_{j \in R_i^{\mathrm{rem}}} |a''_{ij}|^4 \ge \frac{1}{|R_i^{\mathrm{rem}}|} w_i^2$, so
$$w_i^2 - \sum_{j \in R_i^{\mathrm{rem}}} |a''_{ij}|^4 \;\le\; \left(1 - \frac{1}{|R_i^{\mathrm{rem}}|}\right) w_i^2 \;\le\; \left(1 - \frac{1}{|R_i^{\mathrm{rem}}|}\right) r_i \cdot w_i \;=\; w_i,$$
where the second inequality uses $0 \le w_i \le r_i$ from (2) and the equality uses the exact cancellation identity (1). Summing over $i \in I_{\mathrm{rem}}$ gives
$$\sum_{j_1 \neq j_2} |M_{j_1 j_2}|^2 \;\le\; t \sum_{i \in I_{\mathrm{rem}}} w_i \;=\; t \sum_{j \in J_{\mathrm{rem}}} d_j. \tag{3}$$

Let $\lambda_1, \dots, \lambda_r > 0$ be the nonzero eigenvalues of the Hermitian positive semidefinite matrix $M$ (counted with multiplicity). By Cauchy–Schwarz and (3),
$$\left(\sum_{j \in J_{\mathrm{rem}}} d_j\right)^2 = \operatorname{tr}(M)^2 = \left(\sum_{\ell=1}^r \lambda_\ell\right)^2 \;\le\; r \sum_{\ell=1}^r \lambda_\ell^2 = r \|M\|_F^2 = r \left(\sum_{j \in J_{\mathrm{rem}}} d_j^2 + \sum_{j_1 \neq j_2} |M_{j_1 j_2}|^2\right) \;\le\; r \left(\sum_{j \in J_{\mathrm{rem}}} d_j^2 + t \sum_{j \in J_{\mathrm{rem}}} d_j\right).$$
Dividing by the strictly positive parenthesized factor and applying Lemma 3.1(1) gives
$$\operatorname{rank}_{\mathbb{C}}(A) = n_1 + \operatorname{rank}_{\mathbb{C}}(A_{\mathrm{rem}}) \;\ge\; n_1 + r \;\ge\; n_1 + \frac{\left(\sum_{j \in J_{\mathrm{rem}}} d_j\right)^2}{\sum_{j \in J_{\mathrm{rem}}} d_j^2 + t \sum_{j \in J_{\mathrm{rem}}} d_j}.$$

Setting $d_j = h_{\min}^{\mathrm{rem}} := \min_{\ell \in J_{\mathrm{rem}}} h_\ell^{\mathrm{rem}}(A) > 0$ for all $j \in J_{\mathrm{rem}}$ gives
$$\operatorname{rank}_{\mathbb{C}}(A) \;\ge\; n_1 + \frac{(n')^2 (h_{\min}^{\mathrm{rem}})^2}{n' (h_{\min}^{\mathrm{rem}})^2 + t n' h_{\min}^{\mathrm{rem}}} \;=\; n_1 + \frac{n - n_1}{1 + t / h_{\min}^{\mathrm{rem}}}.$$
Finally, let $H := \min_{j \in [n]} h_j(A)$. Since $n' \ge 1$, Lemma 3.1(4) implies $h_{\min}^{\mathrm{rem}} \ge \min_{j \in J_{\mathrm{rem}}} h_j(A) \ge H$ (and $H < \infty$ since $h_j(A)$ is finite on $J_{\mathrm{rem}}$). Putting $D := 1 + t/H \ge 1$, we have $1 + t/h_{\min}^{\mathrm{rem}} \le D$ and hence
$$n_1 + \frac{n - n_1}{1 + t / h_{\min}^{\mathrm{rem}}} \;\ge\; \frac{n_1}{D} + \frac{n - n_1}{D} \;=\; \frac{n}{D} \;=\; \frac{n}{1 + t / \min_{j \in [n]} h_j(A)}. \qquad \square$$

### 3.3 Proof of Theorem 2 and Corollaries 2.1–2.3

*Proof of Theorem 2.* First note the degenerate cases: if $n = 1$ (so $S_{\max}(A) = 0$) or $t = 0$ (so columns have pairwise disjoint nonempty supports and $S_{\max}(A) = 0$), then $\operatorname{rank}_{\mathbb{C}}(A) = n$, and every expression in Theorem 2 equals $n$.

Assume now that $n \ge 2$ and $t \ge 1$. Apply iterative weight-$1$ peeling (Lemma 3.1). If $n' = 0$, then $\operatorname{rank}_{\mathbb{C}}(A) = n$, and every expression in Theorem 2 is $\le n$. If $n' \ge 1$, then by Lemma 3.1(4), for every $j \in J_{\mathrm{rem}}$ we have $|C_j| \ge k \ge 1$ and $1 \le \sum_{i \in C_j} (|R_i^{\mathrm{rem}}| - 1) \le \min(S_{\max}(A),\, t(n' - 1))$. Applying the Cauchy–Schwarz inequality to the $|C_j|$ positive terms $a_i = (|R_i^{\mathrm{rem}}| - 1)^{-1/2}$ and $b_i = (|R_i^{\mathrm{rem}}| - 1)^{1/2}$ yields
$$h_j^{\mathrm{rem}}(A) \cdot \sum_{i \in C_j} (|R_i^{\mathrm{rem}}| - 1) = \left(\sum_{i \in C_j} \frac{1}{|R_i^{\mathrm{rem}}| - 1}\right)\left(\sum_{i \in C_j} (|R_i^{\mathrm{rem}}| - 1)\right) \;\ge\; |C_j|^2 \;\ge\; k^2.$$
Therefore, for every $j \in J_{\mathrm{rem}}$,
$$h_j^{\mathrm{rem}}(A) \;\ge\; \frac{k^2}{\min\!\big(S_{\max}(A),\, t(n' - 1)\big)} \;\ge\; \frac{k^2}{S_{\max}(A)} \;\ge\; \frac{k^2}{t(n - 1)}.$$
Setting $D' := 1 + \frac{t \cdot S_{\max}(A)}{k^2} \ge 1$ and $D'' := 1 + \frac{t^2(n - 1)}{k^2} \ge D'$, Theorem 1 gives
$$\operatorname{rank}_{\mathbb{C}}(A) \;\ge\; n_1 + \frac{n - n_1}{1 + t / h_{\min}^{\mathrm{rem}}} \;\ge\; n_1 + \frac{n - n_1}{D'} \;\ge\; \frac{n}{D'} \;\ge\; \frac{n}{D''} \;=\; \frac{n k^2}{k^2 + (n - 1) t^2}.$$
Finally, using $\frac{1}{1 + x} \ge 1 - x$ for all $x \ge 0$ with $x = \frac{t^2(n - 1)}{k^2}$ yields $\frac{n}{1 + x} \ge n - n x = n - \frac{n(n - 1) t^2}{k^2}$. $\square$

*Proof of Corollary 2.1.* Let $A \in \mathbb{F}^{m \times n}$. If $\operatorname{char}(\mathbb{F}) = 0$, the subfield $K := \mathbb{Q}(\{a_{ij} : i \in [m],\, j \in [n]\}) \subseteq \mathbb{F}$ is finitely generated over $\mathbb{Q}$, hence admits a field embedding $\iota : K \hookrightarrow \mathbb{C}$ (for example, by mapping a transcendence basis of $K/\mathbb{Q}$ to algebraically independent elements of $\mathbb{C}$ and extending to the finite algebraic extension). Since $\iota$ preserves both the zero/nonzero support pattern and matrix rank, Theorems 1 and 2 hold over $\mathbb{F}$. For finite characteristic $p > P_0(m, n)$, the rank lower bound is a statement depending solely on the zero/nonzero pattern $T \subseteq [m] \times [n]$, so Theorem 8.3 of BDWY11 (`designrank-16.tex` L1574–1583, via Kollár's effective Hilbert Nullstellensatz) transfers every complex pattern-to-rank bound directly to all fields of characteristic $p > P_0(m, n)$. $\square$

*Proof of Corollary 2.2.* For any $n \ge 1$, $k \ge 1$, $t \ge 1$: if $k^2 \ge (n - 1)t^2$, then $k^2 + (n - 1)t^2 \le 2k^2$, so $\frac{nk^2}{k^2 + (n-1)t^2} \ge \frac{n}{2}$; if $k^2 < (n - 1)t^2$, then $k^2 + (n - 1)t^2 < 2(n - 1)t^2 < 2 n t^2$, so $\frac{nk^2}{k^2 + (n-1)t^2} > \frac{k^2}{2t^2}$. For $t = 0$, $\operatorname{rank}_{\mathbb{C}}(A) = n$. For a projective plane of order $p \ge 2$ ($n = p^2 + p + 1$, $k = p + 1$, $t = 1$), substituting into Theorem 2 gives
$$\operatorname{rank}_{\mathbb{C}}(A) \;\ge\; \frac{(p^2 + p + 1)(p + 1)^2}{(p + 1)^2 + p(p + 1)} \;=\; \frac{(p + 1)(p^2 + p + 1)}{2p + 1}.$$
Moreover, since $(2p + 1)^2 = 4p^2 + 4p + 1 = 4n - 3 < 4n$, we have $2p + 1 < 2\sqrt{n}$, and therefore
$$\frac{(p + 1)(p^2 + p + 1)}{2p + 1} - \frac{n}{2} = \frac{n}{2(2p + 1)} > \frac{n}{4\sqrt{n}} = \frac{1}{4}\sqrt{n}. \qquad \square$$

*Proof of Corollary 2.3.* If $q = 1$, every nonzero row has $|R_i| = 1$, so $h_j(A) = \infty$ and $\operatorname{rank}_{\mathbb{C}}(A) = n$. If $q \ge 2$, then every $i \in C_j$ has $|R_i| - 1 \le q - 1$, so $h_j(A) = \sum_{i \in C_j} \frac{1}{|R_i| - 1} \ge \frac{k}{q - 1}$ for every $j \in [n]$, and Theorem 1 gives $\operatorname{rank}_{\mathbb{C}}(A) \ge \frac{n}{1 + t(q - 1)/k}$. $\square$

---

## 4. Proof of Theorem 3: Exact $\{0, \pm 1\}$ Tightness via $\mathbb{F}_{2^e}$ Additive Characters and Artin–Schreier Dual Hyperovals

Let $e \ge 1$ be an integer, set $q := 2^e$, and let $\mathbb{F}_q$ be the finite field of order $q$ (characteristic $2$). Define the absolute trace $\operatorname{Tr} : \mathbb{F}_q \to \mathbb{F}_2$ by $\operatorname{Tr}(z) := \sum_{a=0}^{e-1} z^{2^a}$, and define the canonical additive character $\psi : \mathbb{F}_q \to \{+1, -1\} \subset \mathbb{Z}$ by $\psi(z) := (-1)^{\operatorname{Tr}(z)}$.

### 4.1 Preliminaries on $\mathbb{F}_{2^e}$ Additive Characters and Artin–Schreier Sets

> **Lemma 4.1 (Basic Character Properties).** Over $\mathbb{F}_q$ ($q = 2^e$):
> 1. $\operatorname{Tr}(z_1 + z_2) = \operatorname{Tr}(z_1) + \operatorname{Tr}(z_2)$ and $\psi(z_1 + z_2) = \psi(z_1)\psi(z_2)$ for all $z_1, z_2 \in \mathbb{F}_q$.
> 2. $\operatorname{Tr}(z^2) = \operatorname{Tr}(z)$ for all $z \in \mathbb{F}_q$.
> 3. $|\{z \in \mathbb{F}_q : \operatorname{Tr}(z) = 0\}| = |\{z \in \mathbb{F}_q : \operatorname{Tr}(z) = 1\}| = q/2$.
> 4. For every $\alpha \in \mathbb{F}_q$, $\sum_{s \in \mathbb{F}_q} \psi(\alpha s) = q \cdot \mathbf{1}_{\{\alpha = 0\}}$.
> 5. For any $d \ge 1$, the $q^d$ character vectors $\chi_u \in \{+1, -1\}^{\mathbb{F}_q^d}$ defined by $\chi_u(x) := \psi(u \cdot x)$ ($u \in \mathbb{F}_q^d$, where $u \cdot x := \sum_{\ell=1}^d u_\ell x_\ell$) satisfy $\langle \chi_u, \chi_{u'} \rangle = q^d \delta_{u, u'}$ and are therefore linearly independent over $\mathbb{Q}$ (and $\mathbb{C}$).

*Proof.* (1) holds because $(z_1 + z_2)^{2^a} = z_1^{2^a} + z_2^{2^a}$ in characteristic $2$. (2) holds because $\operatorname{Tr}(z^2) = \sum_{a=0}^{e-1} z^{2^{a+1}} = \sum_{a=1}^{e-1} z^{2^a} + z^{2^e} = \operatorname{Tr}(z)$ using $z^{2^e} = z$ on $\mathbb{F}_{2^e}$. For (3), the polynomial $P(Z) = \sum_{a=0}^{e-1} Z^{2^a} \in \mathbb{F}_q[Z]$ is nonzero of degree $2^{e-1} < q$, so it has at most $2^{e-1}$ roots in $\mathbb{F}_q$; hence $\operatorname{Tr}$ is a nonzero (therefore surjective) $\mathbb{F}_2$-linear map $\mathbb{F}_q \to \mathbb{F}_2$, whose two fibers each have size $q/2$. For (4), if $\alpha = 0$ every term is $1$; if $\alpha \neq 0$, then $s \mapsto \alpha s$ permutes $\mathbb{F}_q$, so $\sum_{s \in \mathbb{F}_q} \psi(\alpha s) = \frac{q}{2}(+1) + \frac{q}{2}(-1) = 0$ by (3). For (5), in characteristic $2$ we have $\chi_u(x)\chi_{u'}(x) = \psi((u + u') \cdot x)$, so
$$\langle \chi_u, \chi_{u'} \rangle = \sum_{x \in \mathbb{F}_q^d} \psi\big((u + u') \cdot x\big) = \prod_{\ell=1}^d \sum_{x_\ell \in \mathbb{F}_q} \psi\big((u_\ell + u'_\ell) x_\ell\big) = q^d \delta_{u, u'}$$
by (4), since $u_\ell + u'_\ell = 0 \iff u_\ell = u'_\ell$ in $\mathbb{F}_q$. $\square$

For any $d \ge 2$, let $\mathcal{D}_d \subset \mathbb{F}_q^d \setminus \{0\}$ denote the set of $\frac{q^d - 1}{q - 1}$ **canonical direction vectors**, namely those $v = (v_1, \dots, v_d) \in \mathbb{F}_q^d \setminus \{0\}$ whose first nonzero coordinate equals $1$. (Each $1$-dimensional subspace of $\mathbb{F}_q^d$ contains a unique element of $\mathcal{D}_d$.)

Define the **Artin–Schreier frequency set** $S_d \subset \mathbb{F}_q^d$ by
$$S_2 := \left\{ (u_1, u_2) \in \mathbb{F}_q^2 : u_2 \neq 0 \;\text{ and }\; \operatorname{Tr}\!\left(\frac{u_1}{u_2^2}\right) = 1 \right\}, \qquad S_d := S_2 \times \{0\}^{d-2} \subset \mathbb{F}_q^d.$$
(Geometrically, in $\mathrm{AG}(2, q)$, the complement $\mathbb{F}_q^2 \setminus S_2$ is the union of the $q + 1$ lines $\{u_1 + v_2 u_2 = v_2^2\}_{v_2 \in \mathbb{F}_q}$ and $\{u_2 = 0\}$, which together with the line at infinity form the dual of a regular hyperoval in $\mathrm{PG}(2, q)$.) Define the **missed-value map** $r : \mathcal{D}_d \to \mathbb{F}_q$ by
$$r(v_1, v_2, \dots, v_d) := \begin{cases} v_2^2 & \text{if } v_1 = 1, \\ 0 & \text{if } v_1 = 0 \text{ and } v_2 = 1, \\ 1 & \text{if } v_1 = 0 \text{ and } v_2 = 0. \end{cases}$$

> **Lemma 4.2 (Artin–Schreier Avoidance Lemma).**
> 1. $|S_d| = \dfrac{q(q - 1)}{2}$.
> 2. For every $u \in S_d$ and every canonical direction $v \in \mathcal{D}_d$, we have $u \cdot v \neq r(v)$.

*Proof.*
- **(1):** There are $q - 1$ choices for $u_2 \in \mathbb{F}_q^\times$. For each fixed $u_2 \neq 0$, the map $u_1 \mapsto u_1 / u_2^2$ is a bijection on $\mathbb{F}_q$, so by Lemma 4.1(3) exactly $q/2$ elements $u_1 \in \mathbb{F}_q$ satisfy $\operatorname{Tr}(u_1/u_2^2) = 1$. Hence $|S_d| = |S_2| = (q - 1)\frac{q}{2} = \frac{q(q - 1)}{2}$.
- **(2):** Let $u = (u_1, u_2, 0, \dots, 0) \in S_d$ (so $u_2 \neq 0$ and $\operatorname{Tr}(u_1/u_2^2) = 1$), and let $v = (v_1, \dots, v_d) \in \mathcal{D}_d$. Then $u \cdot v = u_1 v_1 + u_2 v_2$.
  - *Case $v_1 = 1$:* Suppose for contradiction that $u \cdot v = r(v)$, i.e., $u_1 + u_2 v_2 = v_2^2$. Since $\operatorname{char}(\mathbb{F}_q) = 2$ and $u_2 \neq 0$, rearranging and dividing by $u_2^2$ gives
    $$\frac{u_1}{u_2^2} = \left(\frac{v_2}{u_2}\right)^2 + \frac{v_2}{u_2}.$$
    Applying $\operatorname{Tr}$ and using Lemma 4.1(1)–(2) gives $\operatorname{Tr}(u_1/u_2^2) = \operatorname{Tr}((v_2/u_2)^2) + \operatorname{Tr}(v_2/u_2) = 0$ in $\mathbb{F}_2$, contradicting $\operatorname{Tr}(u_1/u_2^2) = 1$.
  - *Case $v_1 = 0, v_2 = 1$:* Here $u \cdot v = u_2 \neq 0 = r(v)$.
  - *Case $v_1 = 0, v_2 = 0$:* Here $u \cdot v = 0 \neq 1 = r(v)$. $\square$

### 4.2 Explicit Construction of $A_{d, e, t}$ and Proof of Theorem 3

Let $\mathcal{L}_d$ be the set of all $m_0 := q^{d-1} \frac{q^d - 1}{q - 1}$ affine lines in $\mathrm{AG}(d, q) = \mathbb{F}_q^d$. Every line $\ell \in \mathcal{L}_d$ has a unique canonical direction $v(\ell) \in \mathcal{D}_d$; let $p(\ell) \in [d]$ be the index of the first nonzero coordinate of $v(\ell)$ (so $v(\ell)_{p(\ell)} = 1$). Then $\ell$ contains a unique point $x_0(\ell)$ with $x_0(\ell)_{p(\ell)} = 0$, and $\ell$ is parameterized bijectively by
$$\ell = \{x_0(\ell) + s \cdot v(\ell) : s \in \mathbb{F}_q\}, \qquad \text{with } s = x_{p(\ell)} \text{ for } x \in \ell.$$

Define the $m_0 \times q^d$ matrix $A_{d, e, 1} \in \{0, +1, -1\}^{\mathcal{L}_d \times \mathbb{F}_q^d}$ by
$$(A_{d, e, 1})_{\ell, x} := \begin{cases} \psi\!\big(r(v(\ell)) \cdot x_{p(\ell)}\big) & \text{if } x \in \ell, \\ 0 & \text{if } x \notin \ell. \end{cases}$$
For any integer $t \ge 1$, let $A_{d, e, t}$ be the $(t m_0) \times q^d$ matrix obtained by stacking $t$ identical copies of $A_{d, e, 1}$ vertically.

*Verification of design parameters:* Since $\psi$ takes values in $\{+1, -1\}$, $(A_{d, e, 1})_{\ell, x} \neq 0 \iff x \in \ell$. Thus $A_{d, e, t}$ has the exact support of $t$ stacked copies of the point-line incidence matrix of $\mathrm{AG}(d, q)$:
- Every row has support size $|R_i| = q$;
- Every point $x \in \mathbb{F}_q^d$ lies on a unique line in each direction $v \in \mathcal{D}_d$, so every column has support size $|C_x| = k = t |\mathcal{D}_d| = t \frac{q^d - 1}{q - 1}$;
- Every two distinct points $x \neq x' \in \mathbb{F}_q^d$ determine a unique affine line of $\mathrm{AG}(d, q)$, so $|C_x \cap C_{x'}| = t$.

*Verification of the kernel $\ker_{\mathbb{Q}}(A_{d, e, t}) \supseteq \operatorname{span}_{\mathbb{Q}}\{\chi_u : u \in S_d\}$:* For any $u \in S_d$ and any line $\ell = \{x_0 + s v : s \in \mathbb{F}_q\} \in \mathcal{L}_d$ (with $v = v(\ell)$ and $x_0 = x_0(\ell)$), we have $(x_0 + s v)_{p(\ell)} = s$, so
$$(A_{d, e, 1} \chi_u)_\ell = \sum_{s \in \mathbb{F}_q} \psi(r(v) s) \cdot \psi\big(u \cdot (x_0 + s v)\big) = \psi(u \cdot x_0) \sum_{s \in \mathbb{F}_q} \psi\big((r(v) + u \cdot v) s\big) = 0,$$
where the last equality follows from Lemma 4.1(4) because $r(v) + u \cdot v \neq 0$ in $\mathbb{F}_q$ (characteristic $2$, since $u \cdot v \neq r(v)$ by Lemma 4.2(2)). Since $A_{d, e, t}$ stacks $t$ copies of $A_{d, e, 1}$, $A_{d, e, t} \chi_u = 0$ for all $u \in S_d$. By Lemma 4.1(5) and Lemma 4.2(1), the $|S_d| = \frac{q(q - 1)}{2}$ vectors $\{\chi_u : u \in S_d\}$ are linearly independent over $\mathbb{Q}$ (and $\mathbb{C}$), so
$$\operatorname{corank}_{\mathbb{Q}}(A_{d, e, t}) = n - \operatorname{rank}_{\mathbb{Q}}(A_{d, e, t}) \;\ge\; \frac{q(q - 1)}{2}, \qquad \operatorname{rank}_{\mathbb{Q}}(A_{d, e, t}) \;\le\; q^d - \frac{q(q - 1)}{2}. \tag{4}$$

Now we establish all three parts of Theorem 3:

- **Proof of Part (1) ($d = 2$ exact equality & block-diagonal copies):** For $d = 2$, we have $n = q^2$, $k = t(q + 1)$, and $q^2 - \frac{q(q - 1)}{2} = \frac{q^2 + q}{2}$. Meanwhile, Theorem 2 and Corollary 2.3 both evaluate to the exact same rational number:
  $$\frac{n}{1 + \dfrac{t^2(n - 1)}{k^2}} \;=\; \frac{q^2}{1 + \dfrac{t^2(q^2 - 1)}{t^2(q + 1)^2}} \;=\; \frac{q^2}{1 + \dfrac{q - 1}{q + 1}} \;=\; \frac{q^2(q + 1)}{2q} \;=\; \frac{q^2 + q}{2} \;=\; \frac{n}{1 + \dfrac{t(q - 1)}{k}}.$$
  Combining this lower bound with (4) and $\operatorname{rank}_{\mathbb{C}}(A_{2, e, t}) = \operatorname{rank}_{\mathbb{Q}}(A_{2, e, t})$ (as $A_{2, e, t}$ has integer entries) proves exact equality $\operatorname{rank}_{\mathbb{Q}}(A_{2, e, t}) = \operatorname{rank}_{\mathbb{C}}(A_{2, e, t}) = \frac{q^2 + q}{2}$.
  For $b \ge 1$ block-diagonal copies $A_{2, e, t}^{\oplus b}$, we have $n = b q^2$, $|R_i| = q$, $|C_j| = k = t(q + 1)$, $t_{\max} = t$, $S_{\max} = t(q^2 - 1)$, $h_j = \frac{t(q+1)}{q-1}$, and $\operatorname{rank}_{\mathbb{Q}}(A_{2, e, t}^{\oplus b}) = b \cdot \frac{q^2 + q}{2} = \frac{b q^2}{1 + t(q-1)/k} = \frac{b q^2}{1 + t S_{\max}/k^2}$, attaining exact equality in Theorem 1, the $S_{\max}$-refinement of Theorem 2, and Corollary 2.3.

- **Proof of Part (2) (Square projective plane $\mathrm{PG}(2, 2^e)$):** Index the $q^2 + q + 1$ columns of $A_{\mathrm{PG}(2, q)}$ by $\mathbb{F}_q^2 \sqcup \mathcal{D}_2$ (the $q^2$ affine points together with the $q + 1$ points at infinity) and the $q^2 + q + 1$ rows by $\mathcal{L}_2 \sqcup \{\ell_\infty\}$ (the $q^2 + q$ affine lines together with the line at infinity). Set:
  - For $\ell \in \mathcal{L}_2$ and $x \in \mathbb{F}_q^2$: $(A_{\mathrm{PG}(2, q)})_{\ell, x} := (A_{2, e, 1})_{\ell, x} \in \{0, \pm 1\}$;
  - For $\ell \in \mathcal{L}_2$ and $v \in \mathcal{D}_2$: $(A_{\mathrm{PG}(2, q)})_{\ell, v} := \mathbf{1}_{\{v = v(\ell)\}}$;
  - For $\ell_\infty$: $(A_{\mathrm{PG}(2, q)})_{\ell_\infty, x} := 0$ ($x \in \mathbb{F}_q^2$) and $(A_{\mathrm{PG}(2, q)})_{\ell_\infty, v} := 1$ ($v \in \mathcal{D}_2$).

  Then $A_{\mathrm{PG}(2, q)} \in \{0, +1, -1\}^{(q^2+q+1) \times (q^2+q+1)}$ has the exact point-line incidence support of $\mathrm{PG}(2, q)$. For each $u \in S_2$, extend $\chi_u$ to $\tilde{\chi}_u \in \mathbb{Q}^{\mathbb{F}_q^2 \sqcup \mathcal{D}_2}$ by setting $\tilde{\chi}_u(v) := 0$ for all $v \in \mathcal{D}_2$. Then $(A_{\mathrm{PG}(2, q)} \tilde{\chi}_u)_\ell = (A_{2, e, 1} \chi_u)_\ell + 0 = 0$ for every $\ell \in \mathcal{L}_2$ and $(A_{\mathrm{PG}(2, q)} \tilde{\chi}_u)_{\ell_\infty} = 0$, so the $\frac{q^2 - q}{2}$ linearly independent vectors $\{\tilde{\chi}_u : u \in S_2\}$ lie in $\ker_{\mathbb{Q}}(A_{\mathrm{PG}(2, q)})$. Thus
  $$\operatorname{rank}_{\mathbb{Q}}(A_{\mathrm{PG}(2, q)}) \;\le\; (q^2 + q + 1) - \frac{q^2 - q}{2} \;=\; \frac{q^2 + 3q + 2}{2},$$
  while Corollary 2.2 gives the lower bound $\left\lceil \frac{(q + 1)(q^2 + q + 1)}{2q + 1} \right\rceil$.

- **Proof of Part (3) (Strict non-asymptotic quadratic corank lower bound for all $d \ge 2$):** For $A_{d, e, t}$, we have $n = q^d$ and $k = t \frac{q^d - 1}{q - 1}$, so $\frac{t n}{k} = \frac{q^d(q - 1)}{q^d - 1}$. Compare $\frac{q(q - 1)}{2}$ with $\frac{1}{2}\left(\frac{t n}{k}\right)^2$ directly:
  $$2(q^d - 1)^2 \left[\frac{q(q - 1)}{2} - \frac{1}{2}\left(\frac{t n}{k}\right)^2\right] = (q - 1)\Big[q(q^d - 1)^2 - (q - 1) q^{2d}\Big] = (q - 1)\Big[q^{d+1}(q^{d-1} - 2) + q\Big] \;>\; 0,$$
  because $q \ge 2$ and $d \ge 2$ imply $q^{d-1} \ge 2$ (so $q^{d+1}(q^{d-1} - 2) \ge 0$) and $q > 0$, $q - 1 \ge 1$. Together with (4) and Theorem 2 (noting $n - \frac{n k^2}{k^2 + (n-1)t^2} = \frac{n(n-1)t^2}{k^2 + (n-1)t^2} < \frac{n^2 t^2}{k^2}$), this yields
  $$\frac{1}{2}\left(\frac{t n}{k}\right)^2 \;<\; \frac{q(q - 1)}{2} \;\le\; n - \operatorname{rank}_{\mathbb{Q}}(A_{d, e, t}) \;\le\; \frac{n(n - 1) t^2}{k^2 + (n - 1) t^2} \;<\; \left(\frac{t n}{k}\right)^2$$
  for every $e \ge 1$, $d \ge 2$, and $t \ge 1$. $\square$

> **Remark 4.3 (Contrast across fields and sign patterns).** Over $\mathbb{F}_2$, the $0/1$ point-line incidence matrix of $\mathrm{AG}(2, 2^e)$ has sublinear rank $3^e = n^{\log_4 3} \approx n^{0.792}$ (MacWilliams–Mann / Hamada), whereas over $\mathbb{Q}$ and $\mathbb{C}$ the same $0/1$ incidence matrix has full rank $4^e = n$ (as $A^T A = q I + J$ is positive definite). Introducing only signs $\pm 1$ via our Artin–Schreier character weights drops the characteristic-$0$ rank all the way from $q^2$ down to $\frac{q^2 + q}{2}$, hitting the exact characteristic-$0$ lower bound of Theorem 2 on the nose.

---

## 5. Independent Computational Verification Summary

The accompanying exact verification script [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/barak-1009.4375-design-matrix-q-indep/verify.py) (pure Python standard library, exact `int`/`Fraction` arithmetic only, zero `float`, `complex`, `/`, negative `**`, or `random`) independently verifies all claims across 7 suites:

1. **Suite 1 (`GF(2^e)` & Artin–Schreier Lemma):** Verifies field axioms, trace linearity/Frobenius invariance/surjectivity, exact $|S_2| = q(q-1)/2$, and $u \cdot v \neq r(v)$ exhaustively for $e \in \{1, 2, 3, 4\}$ ($q \in \{2, 4, 8, 16\}$) and $d \in \{2, 3\}$.
2. **Suite 2 (Exact Equality on $\mathrm{AG}(2, 2^e)$):** Builds $A_{2, e, t}$ explicitly for $(e, t) \in \{(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (4, 1)\}$ (up to $272 \times 256$), checks design parameters and integer kernel identities $A \chi_u = 0$ plus orthogonality $\chi_u^T \chi_{u'} = q^2 \delta_{u, u'}$, confirms exact $\mathbb{Q}$-rank $= \frac{q^2 + q}{2} = \frac{n}{1 + t^2(n-1)/k^2} = \frac{n}{1 + t(q-1)/k}$ (via sparse incremental exact `Fraction` elimination for $e \le 3$, and exact dual $\mathbb{Z}$-kernel upper + $\mathbb{F}_p$-minor lower certificate for $e = 4$), and confirms the $0/1$ incidence matrix has full rank $q^2$.
3. **Suite 3 (Block-Diagonal Copies & Square Projective Planes $\mathrm{PG}(2, 2^e)$):** Verifies exact equality for $A_{2, 2, 1}^{\oplus b}$ ($b = 2, 3$) and builds exact $\{0, \pm 1\}$ square matrices $A_{\mathrm{PG}(2, q)}$ for $q \in \{2, 4, 8, 16\}$ ($7 \times 7$, $21 \times 21$, $73 \times 73$, $273 \times 273$), confirming exact projective-plane support, exact $\mathbb{Q}$-rank $\in [\lceil \frac{(q+1)(q^2+q+1)}{2q+1} \rceil, \frac{q^2+3q+2}{2}]$ (exact `Fraction` elimination for $q \le 8$; exact dual $\mathbb{Z}$-kernel + $\mathbb{F}_p$-minor certificate for $q = 16$), and full rank $q^2 + q + 1$ for the $0/1$ matrix.
4. **Suite 4 (High-Rank Regime $\mathrm{AG}(d, 2^e)$, $d \ge 3$):** Verifies $A_{3, 1, 1}$ ($28 \times 8$), $A_{3, 2, 1}$ ($336 \times 64$), and $A_{4, 1, 1}$ ($120 \times 16$) exact design parameters, character-kernel membership $A\chi_u = 0$ and pairwise orthogonality $\chi_u^T \chi_{u'} = q^d \delta_{u,u'}$, exact $\mathbb{Q}$-rank, and the strict inequality $\frac{1}{2}(tn/k)^2 < \frac{q(q-1)}{2} \le n - \operatorname{rank}_{\mathbb{Q}}(A) < (tn/k)^2$, plus the exact polynomial identity $q(q^d-1)^2 - (q-1)q^{2d} = q^{d+1}(q^{d-1}-2) + q > 0$ for $2 \le q \le 64, 2 \le d \le 10$.
5. **Suite 5 (Iterative Peeling & Exact Weighted $\ell_2^2$-Scaling Stress Tests):** Verifies exact peeling rank invariance $\operatorname{rank}_{\mathbb{Q}}(A) = n_1 + \operatorname{rank}_{\mathbb{Q}}(A_{\mathrm{rem}})$ and exact relative-rounded `Fraction` Sinkhorn convergence ($< 10^{-10}$) to marginals $(r_i, h_j^{\mathrm{rem}})$ on a $5 \times 4$ reducible matrix with a bridge edge and $10^{12}$-ratio entries ($10^{24}$ squared ratio), disconnected $2$-component matrices ($100\times$ entry ratio), multi-round peeling cascades, heterogeneous row weights, and boundary cases ($n=1, t=0$, rank-$1$ row), verifying $\operatorname{rank}_{\mathbb{Q}}(A) \ge n_1 + \operatorname{tr}(M)^2 / \|M\|_F^2 \ge \text{Thm 1} \ge \text{Thm 2}$ in exact `Fraction` arithmetic.
6. **Suite 6 (Exact Algebraic Comparisons vs. DSW14 & Projective Planes):** Verifies exact rational dominance of Theorem 2 over DSW14 Theorem 1.5, Corollary 1.6 (noting the corrected constant $36$), and Theorem 4.1 across parameter grids, plus the exact Corollary 2.2 projective-plane inequality $\frac{(p+1)(p^2+p+1)}{2p+1} > \frac{n}{2} + \frac{1}{4}\sqrt{n}$ for all $p \in [2, 200]$ (and the independent verifier `notes/check-85-verify.py` additionally checks dominance over BDWY11 across 360 parameter points and Theorem 1 / Corollary 2.3's one-line recovery of DEPRS25).
7. **Suite 7 (Self-AST Purity Audit):** Confirms pure stdlib, zero `float`/`complex`/`ast.Div`/negative-`ast.Pow`/`random`.
