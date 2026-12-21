# Proof: `MCL` Is Closed Under Neither Union Nor Intersection

## Main Result

**Theorem (answers `arXiv:0902.2081` L1937–1939 and `arXiv:1102.0378v1` L4122–4124: NO and NO).**
Let $\Sigma = \{a\}$, let $\alpha := \arccos(3/5)$ and $\beta := \arccos(5/13)$ (so $e^{i\alpha} = (3+4i)/5$ and $e^{i\beta} = (5+12i)/13$), and define the unary languages
$$L_1 := \{a^k : k \in \mathbb{Z}_{\ge 0},\; \cos(2k\alpha) > 0\}, \qquad L_2 := \{a^k : k \in \mathbb{Z}_{\ge 0},\; \cos(2k\beta) > 0\}.$$
Then:
1. $L_1, L_2 \in \mathrm{MCL}$ (each is recognized by a $2$-state `MCQFA` over $\mathbb{Q}$ with $U_\cent = U_\dollar = I_2$ and cutpoint $\lambda = 1/2$, under both strict `>` and non-strict `≥` cutpoint semantics).
2. Neither $L_1 \cap L_2$ nor $L_1 \cup L_2$ belongs to $\mathrm{MCL}$ — indeed, no finite-dimensional `MCQFA` over $\mathbb{C}$ (even allowing arbitrary unitary endmarkers $U_\cent, U_\dollar$, arbitrary mixed initial states $\rho_0$, arbitrary POVM effects $0 \le E_a \le I$, and any real cutpoint $\lambda \in \mathbb{R}$ with either strict `>` or non-strict `≥` semantics) recognizes $L_1 \cap L_2$ or $L_1 \cup L_2$.

*(In particular, the answer holds identically over every amplitude field $\mathbb{Y} \in \{\mathbb{Q}, \mathbb{A}, \tilde{\mathbb{R}}, \tilde{\mathbb{C}}, \mathbb{R}, \mathbb{C}\}$, with or without endmarkers, and for both cutpoint domains $\lambda \in [0, 1)$ and $\lambda \in (0, 1)$.)*

---

## Proof

### Step 1: $L_1, L_2 \in \mathrm{MCL}$ and $\mathbb{Q}$-Linear Independence of $\{1, \alpha/\pi, \beta/\pi\}$

Define two $2$-state `MCQFA`s $\mathcal{M}_1, \mathcal{M}_2$ over $\Sigma = \{a\}$ with $Q = \{0, 1\}$, initial state $q_1 = 0$, accepting set $Q_a = \{0\}$, $U_\cent = U_\dollar = I_2$, cutpoint $\lambda = 1/2$, and rational rotation matrices
$$U_a^{(1)} := \begin{pmatrix} 3/5 & -4/5 \\ 4/5 & 3/5 \end{pmatrix} \in \mathrm{SO}_2(\mathbb{Q}), \qquad U_a^{(2)} := \begin{pmatrix} 5/13 & -12/13 \\ 12/13 & 5/13 \end{pmatrix} \in \mathrm{SO}_2(\mathbb{Q}).$$
For every $k \in \mathbb{Z}_{\ge 0}$,
$$f_{\mathcal{M}_1}(a^k) = \big|\langle 0 | (U_a^{(1)})^k | 0 \rangle\big|^2 = \cos^2(k\alpha) = \frac{1 + \cos(2k\alpha)}{2},$$
so $f_{\mathcal{M}_1}(a^k) > 1/2 \iff \cos(2k\alpha) > 0$. Identically, $f_{\mathcal{M}_2}(a^k) = \cos^2(k\beta) = \frac{1+\cos(2k\beta)}{2}$, so $f_{\mathcal{M}_2}(a^k) > 1/2 \iff \cos(2k\beta) > 0$. Hence $L_1, L_2 \in \mathrm{MCL}$.

**Lemma 1.** *The real numbers $1, \alpha/\pi, \beta/\pi$ are linearly independent over $\mathbb{Q}$. In particular, $\cos(2k\alpha) \neq 0$ and $\cos(2k\beta) \neq 0$ for all $k \in \mathbb{Z}$.*

*Proof.* Suppose $n_0 \pi + n_1 \alpha + n_2 \beta = 0$ for some $(n_0, n_1, n_2) \in \mathbb{Z}^3 \setminus \{0\}$. Multiplying by $2i$ and exponentiating gives $e^{2i n_1 \alpha} e^{2i n_2 \beta} = e^{-2i n_0 \pi} = 1$. Since
$$e^{i\alpha} = \frac{3+4i}{5} = \frac{(2+i)^2}{(2+i)(2-i)} = \frac{2+i}{2-i}, \qquad e^{i\beta} = \frac{5+12i}{13} = \frac{(3+2i)^2}{(3+2i)(3-2i)} = \frac{3+2i}{3-2i},$$
this yields
$$(2+i)^{2n_1} (2-i)^{-2n_1} (3+2i)^{2n_2} (3-2i)^{-2n_2} = 1.$$
Clearing negative exponents to the opposite side yields an equality in the Gaussian integers $\mathbb{Z}[i]$ (a UFD). The norms $N(2\pm i) = 5$ and $N(3\pm 2i) = 13$ are distinct rational primes, so all four elements $2+i, 2-i, 3+2i, 3-2i$ are Gaussian primes; primes of norm $5$ are non-associate to primes of norm $13$; and $2+i$ is not associate to $2-i$ (since $(2+i)/(2-i) = (3+4i)/5 \notin \mathbb{Z}[i]$), nor is $3+2i$ associate to $3-2i$ (since $(3+2i)/(3-2i) = (5+12i)/13 \notin \mathbb{Z}[i]$). By unique factorization in $\mathbb{Z}[i]$, the exponents satisfy $2n_1 = 0$ and $2n_2 = 0$, hence $n_1 = n_2 = 0$ and therefore $n_0 = 0$, a contradiction.

For the final claim, if $\cos(2k\alpha) = 0$ then $2k\alpha = \pi/2 + m\pi$ for some $m \in \mathbb{Z}$, contradicting linear independence of $1$ and $\alpha/\pi$ (and similarly for $\beta$). $\square$

*(Consequently, $L_1$ and $L_2$ are identical under strict `>` and non-strict `≥` cutpoint $\lambda = 1/2$.)*

---

### Step 2: Torus Reduction for Any Finite-Dimensional `MCQFA`

Suppose a finite-dimensional `MCQFA` $\mathcal{M}$ of dimension $d \ge 1$ over $\mathbb{C}$ recognizes $L \in \{L_1 \cap L_2, L_1 \cup L_2\}$ with cutpoint $\lambda \in \mathbb{R}$ (strict `>` or non-strict `≥`). In full generality, let $\rho_0 := U_\cent |q_1\rangle\langle q_1| U_\cent^\dagger$ (or any density matrix), let $E := U_\dollar^\dagger P_a U_\dollar$ (or any Hermitian operator with $0 \le E \le I$), and let $U_a \in \mathrm{U}_d(\mathbb{C})$ be unitary.

Diagonalize $U_a = V \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_d}) V^\dagger$ ($\theta_j \in \mathbb{R}$), and put $\tilde{\rho} := V^\dagger \rho_0 V$, $\tilde{E} := V^\dagger E V$. Define the continuous real-valued trigonometric polynomial $F : \mathbb{T}^d \to \mathbb{R}$ (where $\mathbb{T} = \{w \in \mathbb{C} : |w| = 1\}$) by
$$F(u_3, \dots, u_{2+d}) := \operatorname{tr}\!\big(\tilde{E}\, \operatorname{diag}(u_3, \dots, u_{2+d})\, \tilde{\rho}\, \operatorname{diag}(u_3^{-1}, \dots, u_{2+d}^{-1})\big) - \lambda = \sum_{j,\ell=1}^d \tilde{E}_{\ell j} \tilde{\rho}_{j\ell}\, u_{2+j} u_{2+\ell}^{-1} - \lambda.$$
Then $f_{\mathcal{M}}(a^k) - \lambda = F(e^{ik\theta_1}, \dots, e^{ik\theta_d})$ for every $k \in \mathbb{Z}_{\ge 0}$.

Let $\gamma := (e^{2i\alpha}, e^{2i\beta}, e^{i\theta_1}, \dots, e^{i\theta_d}) \in \mathbb{T}^{2+d}$, and define the integer relation lattice and its saturation:
$$\Lambda := \Big\{n \in \mathbb{Z}^{2+d} : \prod_{j=1}^{2+d} \gamma_j^{n_j} = 1\Big\}, \qquad \Lambda_{\mathrm{sat}} := \{n \in \mathbb{Z}^{2+d} : \exists s \in \mathbb{Z}_{\ge 1},\; s n \in \Lambda\}.$$
Since $\Lambda$ and $\Lambda_{\mathrm{sat}}$ are free abelian groups of the same rank $r \le 2 + d$, the index $m := [\Lambda_{\mathrm{sat}} : \Lambda]$ is finite ($m \ge 1$) and $m \Lambda_{\mathrm{sat}} \subseteq \Lambda$. Moreover, $\mathbb{Z}^{2+d} / \Lambda_{\mathrm{sat}}$ is torsion-free of rank $t := 2 + d - r$.

Choose a $\mathbb{Z}$-basis of $\Lambda_{\mathrm{sat}}$ as the rows of $B \in \mathbb{Z}^{r \times (2+d)}$ (if $r = 0$, simply set $m = 1$, $t = 2+d$, $A = I_{2+d}$, $H_0 = \mathbb{T}^{2+d}$, and $\varphi = \mathrm{id}$). Because $\mathbb{Z}^{2+d} / \Lambda_{\mathrm{sat}}$ is torsion-free, all $r$ invariant factors of $B$ in Smith normal form equal $1$: there exist unimodular matrices $P \in \mathrm{GL}_r(\mathbb{Z})$ and $V_0 \in \mathrm{GL}_{2+d}(\mathbb{Z})$ such that $P B V_0 = [I_r \;\; 0]$. Let $A \in \mathbb{Z}^{(2+d) \times t}$ consist of the last $t$ columns of $V_0$ (so $B A = 0$), and define the compact torus
$$H_0 := \Big\{u \in \mathbb{T}^{2+d} : \prod_{j=1}^{2+d} u_j^{n_j} = 1 \;\text{ for all } n \in \Lambda_{\mathrm{sat}}\Big\}.$$
Define $\varphi : \mathbb{T}^t \to H_0$ by $\varphi(e^{is_1}, \dots, e^{is_t})_j := \exp\!\big(i \sum_{\ell=1}^t A_{j,\ell} s_\ell\big)$ for $1 \le j \le 2+d$.
- **$\varphi$ is a group isomorphism $\mathbb{T}^t \xrightarrow{\sim} H_0$:** If $\varphi(e^{is}) = (1,\dots,1)$ then $V_0 (0, s) \in (2\pi\mathbb{Z})^{2+d}$, hence $(0, s) \in (2\pi\mathbb{Z})^{2+d}$ since $V_0^{-1} \in \mathrm{GL}_{2+d}(\mathbb{Z})$, so $e^{is} = 1$. Conversely, if $u = e^{i\tilde{s}} \in H_0$ and $y := V_0^{-1}\tilde{s}$, then $B V_0 y \in (2\pi\mathbb{Z})^r$ implies $P^{-1}[I_r \;\; 0]y \in (2\pi\mathbb{Z})^r$, hence $y_1, \dots, y_r \in 2\pi\mathbb{Z}$, so $\varphi(e^{iy_{r+1}}, \dots, e^{iy_{2+d}}) = e^{iV_0 y} = u$.
- **$\gamma^m \in H_0$ and $\{\gamma^{mk} : k \in \mathbb{Z}_{\ge 0}\}$ is dense in $H_0$:** For every $n \in \Lambda_{\mathrm{sat}}$, $mn \in \Lambda$ so $(\gamma^m)^n = 1$; thus $\gamma^m \in H_0$. Put $\eta = (e^{i\psi_1}, \dots, e^{i\psi_t}) := \varphi^{-1}(\gamma^m) \in \mathbb{T}^t$. If $c \in \mathbb{Z}^t$ satisfies $\eta^c = 1$, choose $w \in \mathbb{Z}^{2+d}$ with $w^T A = c^T$ (specifically $w^T := (0, c^T) V_0^{-1}$). Then $(\gamma^m)^w = \varphi(\eta)^w = \exp(i w^T A \psi) = \eta^c = 1$, so $mw \in \Lambda$, hence $w \in \Lambda_{\mathrm{sat}}$. Writing $w^T = u^T B$ for $u \in \mathbb{Z}^r$ gives $c^T = w^T A = u^T B A = 0$. Therefore $1, \psi_1/(2\pi), \dots, \psi_t/(2\pi)$ are $\mathbb{Q}$-linearly independent. By Kronecker's theorem, $\{\eta^k : k \in \mathbb{Z}_{\ge 0}\}$ is dense in $\mathbb{T}^t$, and hence $\{\gamma^{mk} : k \in \mathbb{Z}_{\ge 0}\}$ is dense in $H_0$.
- **The first two rows $\ell_1^T, \ell_2^T \in \mathbb{Z}^t$ of $A$ are $\mathbb{R}$-linearly independent:** If $(n_1, n_2) \in \mathbb{Z}^2$ satisfies $n_1 \ell_1^T + n_2 \ell_2^T = 0$, then $w := (n_1, n_2, 0, \dots, 0)^T$ satisfies $w^T A = 0$, so $e^{2imn_1\alpha} e^{2imn_2\beta} = (\gamma^m)^w = \varphi(\eta)^w = 1$. By Lemma 1 (since $m \ge 1$), $n_1 = n_2 = 0$. As $\ell_1, \ell_2$ are integer vectors with no nontrivial $\mathbb{Z}$-relation, they have rank $2$ over $\mathbb{Q}$ and hence over $\mathbb{R}$.

Thus $t \ge 2$, and the rational $2 \times t$ matrix $M := \begin{pmatrix} \ell_1^T \\ \ell_2^T \end{pmatrix}$ is surjective onto $\mathbb{Q}^2$. Choose $v_1, v_2 \in \mathbb{Q}^t$ such that $M v_1 = (1, 0)^T$ and $M v_2 = (0, 1)^T$, and choose $D \in \mathbb{Z}_{\ge 1}$ with $D v_1, D v_2 \in \mathbb{Z}^t$.

For both $L = L_1 \cap L_2$ and $L = L_1 \cup L_2$, because $\{\gamma^{mk} : k \in \mathbb{Z}_{\ge 0}\}$ is dense in $H_0$ and the continuous map $u \mapsto (\operatorname{Re} u_1, \operatorname{Re} u_2)$ hits all four open sign quadrants on $H_0$ (as $M : \mathbb{R}^t \to \mathbb{R}^2$ is surjective), there exist $k_+, k_- \in \mathbb{Z}_{\ge 0}$ with $a^{mk_+} \in L$ and $a^{mk_-} \notin L$. Choose $s^{(0)} \in \mathbb{R}^t$ such that $\varphi(e^{is^{(0)}}) = \gamma^{mk_+}$ under strict `>` semantics (so $F(\gamma^{mk_+}_{3..2+d}) > 0$) or $\varphi(e^{is^{(0)}}) = \gamma^{mk_-}$ under non-strict `≥` semantics (so $F(\gamma^{mk_-}_{3..2+d}) < 0$), and put $(x_0, y_0) := M s^{(0)} \in \mathbb{R}^2$. Define $h : \mathbb{R}^2 \to \mathbb{R}$ by
$$h(x, y) := F\!\big(\varphi(e^{i(s^{(0)} + (x - x_0)v_1 + (y - y_0)v_2)})_{3..2+d}\big).$$
Then:
1. For all $(x, y) \in \mathbb{R}^2$, the first two coordinates of $\varphi(e^{i(s^{(0)} + (x - x_0)v_1 + (y - y_0)v_2)}) \in H_0$ are $\big(e^{i(x_0 + (x-x_0))}, e^{i(y_0 + (y-y_0))}\big) = (e^{ix}, e^{iy})$.
2. Because $F$ is a finite linear combination of characters $e^{i\langle \kappa, s\rangle}$ ($\kappa \in \mathbb{Z}^t$) and $\langle \kappa, (x-x_0)v_1 + (y-y_0)v_2\rangle = (\langle \kappa, Dv_1\rangle (x-x_0) + \langle \kappa, Dv_2\rangle (y-y_0))/D$ with integer coefficients, $h$ is a finite trigonometric polynomial of the form
   $$h(x, y) = \sum_{(p, q) \in S} b'_{p,q}\, e^{i(px + qy)/D} \qquad (S \subset \mathbb{Z}^2 \text{ finite},\; b'_{p,q} \in \mathbb{C}).$$
   In particular, $h$ is real-analytic (in fact entire on $\mathbb{C}^2$).
3. By density of $\{\gamma^{mk} : k \in \mathbb{Z}_{\ge 0}\}$ in $H_0$ and continuity of $F$:
   - On any open set of $(u_1, u_2) \in \mathbb{T}^2$ where $a^{mk} \in L$ for all $\gamma^{mk}$ with $(\gamma^{mk}_1, \gamma^{mk}_2)$ in that set, we have $h(x, y) \ge 0$ whenever $(e^{ix}, e^{iy})$ lies in that open set (under both `>` and `≥`).
   - On any open set of $(u_1, u_2) \in \mathbb{T}^2$ where $a^{mk} \notin L$ for all $\gamma^{mk}$ with $(\gamma^{mk}_1, \gamma^{mk}_2)$ in that set, we have $h(x, y) \le 0$ whenever $(e^{ix}, e^{iy})$ lies in that open set (under both `>` and `≥`).
4. **$h$ is not identically zero:** $h(x_0, y_0) = F(\gamma^{mk_\pm}_{3..2+d}) \neq 0$.

---

### Step 3: Four-Line Sign-Change Contradiction at $x = \pi/2$

Expand the entire function $h(x, y)$ in its convergent Taylor series around $x = \pi/2$:
$$h(x, y) = \sum_{j=0}^{\infty} c_j(y)\, (x - \pi/2)^j, \qquad c_j(y) := \frac{1}{j!} \sum_{(p,q) \in S} b'_{p,q} \left(\frac{ip}{D}\right)^j e^{ip\pi/(2D)} e^{iqy/D}.$$
Each $c_j(y)$ is a finite trigonometric polynomial in $y/D$. Because $h \not\equiv 0$, there is a smallest integer $m_0 \ge 0$ such that $c_{m_0}(y) \not\equiv 0$. Multiplying $c_{m_0}(y)$ by $e^{iQy/D}$ (for $Q := \max_{(p,q)\in S} |q|$) yields a nonzero polynomial in $\zeta = e^{iy/D}$, which has at most $2Q$ roots on $\mathbb{T}$, so $c_{m_0}(y)$ has only **finitely many** zeros in $[-\pi, 2\pi]$ (specifically at most $4Q$, since $y \mapsto e^{iy/D}$ is at most $2$-to-$1$ on $[-\pi, 2\pi]$ for every $D \ge 1$).

Hence we may choose $y_1 \in (-\pi/2, \pi/2)$ (so $\cos y_1 > 0$) and $y_2 \in (\pi/2, 3\pi/2)$ (so $\cos y_2 < 0$) such that $c_{m_0}(y_1) \neq 0$ and $c_{m_0}(y_2) \neq 0$. For any fixed $y$ and $\varepsilon \to 0^+$,
$$\lim_{\varepsilon \to 0^+} \frac{h(\pi/2 - \varepsilon, y)}{\varepsilon^{m_0}} = (-1)^{m_0} c_{m_0}(y), \qquad \lim_{\varepsilon \to 0^+} \frac{h(\pi/2 + \varepsilon, y)}{\varepsilon^{m_0}} = c_{m_0}(y).$$
Recall $\cos(\pi/2 - \varepsilon) > 0$ and $\cos(\pi/2 + \varepsilon) < 0$ for all $\varepsilon \in (0, \pi/2)$.

- **Case 1 ($L = L_1 \cap L_2$):**
  - At $y_1$ ($\cos y_1 > 0$): $h(\pi/2 - \varepsilon, y_1) \ge 0$ and $h(\pi/2 + \varepsilon, y_1) \le 0$ yield $(-1)^{m_0} c_{m_0}(y_1) \ge 0$ and $c_{m_0}(y_1) \le 0$. Since $c_{m_0}(y_1) \neq 0$, this forces **$m_0$ to be odd** (and $c_{m_0}(y_1) < 0$).
  - At $y_2$ ($\cos y_2 < 0$): $h(\pi/2 - \varepsilon, y_2) \le 0$ and $h(\pi/2 + \varepsilon, y_2) \le 0$ yield $(-1)^{m_0} c_{m_0}(y_2) \le 0$ and $c_{m_0}(y_2) \le 0$. Since $m_0$ is odd, $-c_{m_0}(y_2) \le 0$ and $c_{m_0}(y_2) \le 0$, forcing $c_{m_0}(y_2) = 0$, a contradiction.

- **Case 2 ($L = L_1 \cup L_2$):**
  - At $y_1$ ($\cos y_1 > 0$): $h(\pi/2 - \varepsilon, y_1) \ge 0$ and $h(\pi/2 + \varepsilon, y_1) \ge 0$ yield $(-1)^{m_0} c_{m_0}(y_1) \ge 0$ and $c_{m_0}(y_1) \ge 0$. Since $c_{m_0}(y_1) \neq 0$, this forces **$m_0$ to be even** (and $c_{m_0}(y_1) > 0$).
  - At $y_2$ ($\cos y_2 < 0$): $h(\pi/2 - \varepsilon, y_2) \ge 0$ and $h(\pi/2 + \varepsilon, y_2) \le 0$ yield $(-1)^{m_0} c_{m_0}(y_2) \ge 0$ and $c_{m_0}(y_2) \le 0$. Since $m_0$ is even, $c_{m_0}(y_2) \ge 0$ and $c_{m_0}(y_2) \le 0$, forcing $c_{m_0}(y_2) = 0$, a contradiction.

Therefore neither $L_1 \cap L_2$ nor $L_1 \cup L_2$ lies in $\mathrm{MCL}$. $\square$

---

## Independent Verification

Run `.venv/bin/python -B -W error -u targets/yakaryilmaz-0902.2081-mcl-union-intersection/verify.py` (exact `fractions.Fraction` + pure `int`, zero floats, zero `/` or `//` operators). It checks:
1. Exact orthogonality of $U_a^{(1)}, U_a^{(2)} \in \mathrm{SO}_2(\mathbb{Q})$, exact equality $f_{\mathcal{M}_j}(a^k) = \frac{1+\cos(2k\theta_j)}{2}$ and exact sign equivalence $f_{\mathcal{M}_j}(a^k) > 1/2 \iff \cos(2k\theta_j) > 0$ (and $\cos(2k\theta_j) \neq 0$) for $k = 0..2000$.
2. Exact Gaussian-integer identities $(2+i)^2 = 3+4i$, $(2+i)(2-i) = 5$, $(3+2i)^2 = 5+12i$, $(3+2i)(3-2i) = 13$, primality of $5$ and $13$, and non-integrality of $(3+4i)/5, (5+12i)/13$ in $\mathbb{Z}[i]$.
3. All four open sign quadrants of $(\cos(2k\alpha), \cos(2k\beta))$ are hit for $k = 0..2000$ (with empirical counts near $500$ each).
4. Exact verification of the Step 2 Smith normal form / torus-coordinate identities on the sample lattice $\Lambda = \mathbb{Z}\cdot(4, 4, -6, 0) \subsetneq \Lambda_{\mathrm{sat}} = \mathbb{Z}\cdot(2, 2, -3, 0)$ with index $m = [\Lambda_{\mathrm{sat}} : \Lambda] = 2$ (confirming $m\Lambda_{\mathrm{sat}} \subseteq \Lambda$, $\Lambda_{\mathrm{sat}} \not\subseteq \Lambda$, unimodularity $V_0 V_0^{-1} = I_4$, $P B V_0 = [I_1 \;\; 0]$, $B A = 0$, $w^T A = c^T$ for $w^T = (0, c^T) V_0^{-1}$, and $M v_1 = (1, 0)^T, M v_2 = (0, 1)^T$ with $D = 3$ and $D v_1, D v_2 \in \mathbb{Z}^3$).
5. Exact verification of Step 3's sign-change contradiction on exact rational local Taylor test polynomials $p_{m_0}(t) = t^{m_0}(c + d t)$ (for $t = x - \pi/2$, $m_0 = 0..4$, $c \in \{-1, 1\}$, $d \in \{-3, 0, 3\}$, evaluated at $t = \pm 1/10$), plus the exhaustive parity-sign check for $m_0 = 0..7$.
