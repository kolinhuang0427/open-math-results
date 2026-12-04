# Exact Rigidity of Full-1s Extended Lower Triangular Matrices ($EL_n$)

## Main Theorem

Let $\mathbb{F}$ be an arbitrary field, and for $n \ge 3$ and $1 \le r \le n - 2$, let $EL_n \in \mathbb{F}^{n \times n}$ denote the full-1s extended lower triangular (elt) matrix (1-indexed $1 \le i, j \le n$):
$$(EL_n)_{i, j} = \begin{cases} 1 & \text{if } j \le i + 1, \\ 0 & \text{if } j \ge i + 2. \end{cases}$$
Recall Mahajan–Sarma's convention (`ECCC TR06-100`, p. 4):
$$R_M(r+1) := \min_B \bigl\{\mathrm{support}(B) : \mathrm{rank}_{\mathbb{F}}(M + B) \le r\bigr\},$$
where $\mathrm{support}(B) = \#\{(i, j) : B_{i, j} \neq 0\}$. Define
$$k_{n,r} = \left\lfloor \frac{n-r-1}{2r+1} \right\rfloor, \quad \delta_{n,r} = n - r - k_{n,r}(2r+1), \quad \Gamma_{n,r} = \frac{k_{n,r}+1}{2}(n - r + \delta_{n,r}),$$
$$\ell_{n,r} = \left\lfloor \frac{n-r}{2r+1} \right\rfloor, \quad \tau_{n,r} = n - r - (2r+1)\ell_{n,r}.$$

**Theorem (Exact Rigidity of $EL_n$):** Over every field $\mathbb{F}$, for every $r \ge 1$ and $n \ge r + 2$:
1. If $r + 2 \le n \le 3r$, then $R_{EL_n}(r+1) = n - r - 1$.
2. If $n \ge 3r + 1$, then
$$R_{EL_n}(r+1) = \Gamma_{n,r} + \ell_{n,r} - 1 = \frac{\ell_{n,r} + 1}{2}(n - r + \tau_{n,r}) + \ell_{n,r} - 1.$$

*(Remark: $r = 0$ is degenerate and excluded from Theorem 18 since $EL_n$ has $\frac{n(n+1)}{2} + n - 1 = \frac{n(n+3)}{2} - 1$ ones, giving $R_{EL_n}(1) = \mathrm{support}(EL_n) = \frac{n(n+3)}{2} - 1 = \Gamma_{n,0} + \ell_{n,0} - 1$ directly.)*

This completely closes the additive gap $\Gamma_{n,r} \le R_{EL_n}(r+1) \le \Gamma_{n,r} + \ell_{n,r} - 1$ of Mahajan–Sarma (`ECCC TR06-100` §6 Theorem 18 / *IPL* 2008), proving that the upper bound is tight for every $(n, r)$ and every field $\mathbb{F}$.

---

## Proof

### 1. Algebraic Identity and Recurrence for $f(n, r)$

Define for $n \ge 3r + 1$:
$$f(n, r) := \frac{\ell_{n,r} + 1}{2}(n - r + \tau_{n,r}) + \ell_{n,r} - 1.$$
Note that $n - r + \tau_{n,r} = 2\tau_{n,r} + (2r+1)\ell_{n,r}$ always has the same parity as $\ell_{n,r}$, so $(\ell_{n,r} + 1)(n - r + \tau_{n,r})$ is even and $f(n, r) \in \mathbb{Z}$.

**Lemma 1 (Exact Match with $\Gamma_{n,r} + \ell_{n,r} - 1$ and Recurrence).**
1. For all $n \ge 3r + 1$, $f(n, r) = \Gamma_{n,r} + \ell_{n,r} - 1$.
2. $f(3r + 1, r) = 2r + 1$.
3. For all $n \ge 3r + 2$, $f(n, r) - f(n - 1, r) = \ell_{n,r} + 1$.

*Proof.*
For (1): If $n - r \not\equiv 0 \pmod{2r+1}$, then $\ell_{n,r} = k_{n,r}$ and $\tau_{n,r} = \delta_{n,r}$, so $\frac{\ell_{n,r}+1}{2}(n-r+\tau_{n,r}) = \Gamma_{n,r}$. If $n - r \equiv 0 \pmod{2r+1}$, then $\ell_{n,r} = k_{n,r} + 1$, $\tau_{n,r} = 0$, $\delta_{n,r} = 2r + 1$, and $n - r = (2r+1)\ell_{n,r} = \delta_{n,r}\ell_{n,r}$, whence
$$\Gamma_{n,r} = \frac{\ell_{n,r}}{2}(\delta_{n,r}\ell_{n,r} + \delta_{n,r}) = \frac{\ell_{n,r}+1}{2}(\delta_{n,r}\ell_{n,r}) = \frac{\ell_{n,r}+1}{2}(n - r + \tau_{n,r}).$$
Thus $f(n, r) = \Gamma_{n,r} + \ell_{n,r} - 1$ holds in all cases (reproducing `TR06-100` p. 14).

For (2): At $n = 3r + 1$, $n - r = 2r + 1$, so $\ell_{3r+1, r} = 1$, $\tau_{3r+1, r} = 0$, and $f(3r+1, r) = \frac{2}{2}(2r + 1) + 1 - 1 = 2r + 1$.

For (3): Let $n \ge 3r + 2$, and set $\ell = \ell_{n,r}$, $\tau = \tau_{n,r}$.
- If $\tau \ge 1$, then $\ell_{n-1, r} = \ell$ and $\tau_{n-1, r} = \tau - 1$, so
  $$f(n, r) - f(n-1, r) = \frac{\ell + 1}{2}\bigl((n - r + \tau) - (n - 1 - r + \tau - 1)\bigr) = \ell + 1.$$
- If $\tau = 0$, then $n - r = (2r+1)\ell$ with $\ell \ge 2$, while $\ell_{n-1, r} = \ell - 1$ and $\tau_{n-1, r} = 2r$. Hence
  $$f(n, r) = \frac{\ell+1}{2}(2r+1)\ell + \ell - 1, \qquad f(n-1, r) = \frac{\ell}{2}\bigl((2r+1)\ell + 2r - 1\bigr) + \ell - 2,$$
  and subtracting gives
  $$f(n, r) - f(n-1, r) = \frac{1}{2}\bigl((2r+1)\ell - (2r-1)\ell\bigr) + 1 = \ell + 1. \qquad \square$$

---

### 2. Self-Contained Upper Bounds

**Lemma 2 (Upper Bound).** Over every field $\mathbb{F}$:
1. For $r + 2 \le n \le 3r$, $R_{EL_n}(r+1) \le n - r - 1$.
2. For $n \ge 3r + 1$, $R_{EL_n}(r+1) \le f(n, r)$.

*Proof.* We construct a matrix $M = EL_n + B$ whose nonzero rows all belong to a set of $r$ distinct rows $\{R_{j_1}, \dots, R_{j_r}\}$ of $EL_n$ (so $\mathrm{rank}_{\mathbb{F}}(M) \le r$). Let $\rho_i$ denote row $i$ of $EL_n$ ($1 \le i \le n$); note that $\rho_i$ has $1$s in columns $1, \dots, \min(i+1, n)$ and $0$s elsewhere, so $\rho_{n-1} = \rho_n = \mathbf{1}_n$ and for $1 \le i < j \le n - 1$, $\rho_i$ and $\rho_j$ differ in exactly $j - i$ entries.

**Case (1): $r + 2 \le n \le 3r$.** Place $j_r = n - 1$, and choose $1 \le j_1 < j_2 < \dots < j_{r-1} < j_r = n - 1$ such that $j_1 \in \{1, 2\}$ and $j_{t+1} - j_t \in \{1, 2, 3\}$ for all $1 \le t \le r - 1$. Such a choice exists because $n - 1 - r \le 2r - 1$: among the $2r - 1$ available gaps adjacent to $\{j_1, \dots, j_{r-1}, j_r\}$ above $j_r$ (namely $[1, j_1-1]$, one just below each $j_t$ for $t < r$, and one just above each $j_t$ for $2 \le t \le r$), each gap gets size $0$ or $1$. Setting row $n$ of $M$ to $\rho_{n-1}$ costs $0$ changes (since $\rho_n = \rho_{n-1}$), and setting each of the other $n - r - 1$ non-preserved rows $i \le n - 2$ equal to its adjacent preserved row $j_t$ ($|i - j_t| = 1$) costs $1$ change per row, for total changes $n - r - 1$.

**Case (2): $n \ge 3r + 1$.** Write $\ell = \ell_{n,r} \ge 1$ and $\tau = \tau_{n,r} \in \{0, \dots, 2r\}$. Define $2r + 1$ block sizes $n_0, n_1, \dots, n_{2r}$ by setting
$$n_0 = n_1 = \dots = n_{2r - \tau} = \ell, \qquad n_{2r - \tau + 1} = \dots = n_{2r} = \ell + 1.$$
Then $\sum_{s=0}^{2r} n_s = (2r+1)\ell + \tau = n - r$. Define preserved rows $1 \le j_1 < j_2 < \dots < j_r \le n - 1$ inductively by
$$j_1 = n_0 + n_1 + 1, \qquad j_t = j_{t-1} + n_{2t-2} + n_{2t-1} + 1 \quad (2 \le t \le r),$$
so $j_r + n_{2r} = n$ with $n_{2r} \ge \ell \ge 1$. Construct $M$ as follows:
- Zero out the top $n_0$ rows ($1 \le i \le n_0$): cost $\sum_{t=1}^{n_0} (t + 1) = \frac{n_0(n_0+3)}{2}$.
- For each $1 \le i \le r$, replace the $n_{2i-1}$ rows immediately above $j_i$ by $\rho_{j_i}$: cost $\sum_{t=1}^{n_{2i-1}} t = \frac{n_{2i-1}(n_{2i-1}+1)}{2}$.
- For each $1 \le i \le r - 1$, replace the $n_{2i}$ rows immediately below $j_i$ by $\rho_{j_i}$: cost $\sum_{t=1}^{n_{2i}} t = \frac{n_{2i}(n_{2i}+1)}{2}$.
- Replace the $n_{2r}$ rows $j_r + 1, \dots, n$ below $j_r$ by $\rho_{j_r}$: row $n - t$ ($t = 1, \dots, n_{2r} - 1$) differs from $\rho_{j_r}$ in $(n - t + 1) - (j_r + 1) = n_{2r} - t$ entries, and row $n$ differs from $\rho_{j_r}$ in $n - (j_r + 1) = n_{2r} - 1$ entries, for total cost
  $$(n_{2r} - 1) + \sum_{s=1}^{n_{2r}-1} s = \frac{n_{2r}(n_{2r}+1)}{2} - 1.$$

Summing over all $2r + 1$ blocks, using $n_0 = \ell$ (since $\tau \le 2r \implies 2r - \tau \ge 0$), the total number of changes is
$$\frac{\ell(\ell+1)}{2} + \ell + \left(\sum_{s=1}^{2r} \frac{n_s(n_s+1)}{2}\right) - 1 = (2r+1)\frac{\ell(\ell+1)}{2} + \tau(\ell+1) + \ell - 1 = \frac{\ell+1}{2}(n - r + \tau) + \ell - 1 = f(n, r). \qquad \square$$

---

### 3. Structural Deletion Lemma for $EL_n$

**Lemma 3 (Submatrix Preservation).** Let $n \ge 2$.
1. For any $i^* \in \{1, \dots, n - 1\}$, deleting row $i^*$ and column $i^* + 1$ from $EL_n$ leaves $EL_{n-1}$.
2. For any $j^* \in \{2, \dots, n\}$, deleting row $j^* - 1$ and column $j^*$ from $EL_n$ leaves $EL_{n-1}$.

*Proof.* Notice (1) and (2) are the exact same deletion under $i^* = j^* - 1 \in \{1, \dots, n - 1\}$. Let $1 \le i', j' \le n - 1$ index the surviving submatrix, with original coordinates
$$\phi(i') = \begin{cases} i' & i' < i^*, \\ i' + 1 & i' \ge i^*, \end{cases} \qquad \psi(j') = \begin{cases} j' & j' < i^* + 1, \\ j' + 1 & j' \ge i^* + 1. \end{cases}$$
We verify $\psi(j') \le \phi(i') + 1 \iff j' \le i' + 1$ in all four quadrants:
- $i' < i^*,\; j' \le i^*$: $\phi(i') = i',\; \psi(j') = j'$, exact match.
- $i' < i^*,\; j' \ge i^* + 1$: $j' \ge i' + 2$ (so $0$ in $EL_{n-1}$), and $\psi(j') = j' + 1 \ge i' + 3 > i' + 1 = \phi(i') + 1$ (also $0$).
- $i' \ge i^*,\; j' \le i^*$: $j' \le i^* \le i' < i' + 1$ (so $1$ in $EL_{n-1}$), and $\psi(j') = j' \le i^* < i' + 2 = \phi(i') + 1$ (also $1$).
- $i' \ge i^*,\; j' \ge i^* + 1$: $\phi(i') = i' + 1,\; \psi(j') = j' + 1$, so $\psi(j') \le \phi(i') + 1 \iff j' \le i' + 1$. $\square$

---

### 4. Lower Bound: Density Lemmas and Exact Closure

First, for $r + 2 \le n \le 3r$, note that the $(n-1) \times (n-1)$ submatrix of $EL_n$ on rows $\{1, \dots, n-1\}$ and columns $\{2, \dots, n\}$ is lower triangular with all diagonal entries $(EL_n)_{i, i+1} = 1$, so $\mathrm{rank}_{\mathbb{F}}(EL_n) = n - 1$ over every field $\mathbb{F}$. If $\mathrm{rank}_{\mathbb{F}}(EL_n + B) \le r$, then $\mathrm{rank}_{\mathbb{F}}(B) \ge (n - 1) - r = n - r - 1$, so $\mathrm{support}(B) \ge \mathrm{rank}_{\mathbb{F}}(B) \ge n - r - 1$. Combined with Lemma 2(1), this gives Theorem part (1): $R_{EL_n}(r+1) = n - r - 1$.

Now consider $n \ge 3r + 1$. We need two density lemmas establishing that for every $n \ge 3r + 1$ and every matrix $B$ with $\mathrm{rank}_{\mathbb{F}}(EL_n + B) \le r$, either some row $i^* \in \{1, \dots, n-1\}$ or some column $j^* \in \{2, \dots, n\}$ of $B$ has at least $\ell_{n,r} + 1$ nonzero entries.

**Lemma 4 (Non-Multiple Row Density, Mahajan–Sarma `Lemma 19`).** Suppose $n \ge 3r + 2$ and $n - r \not\equiv 0 \pmod{2r+1}$, so $k := k_{n,r} = \ell_{n,r} \ge 1$. If $B \in \mathbb{F}^{n \times n}$ satisfies $\mathrm{rank}_{\mathbb{F}}(EL_n + B) \le r$, then some row $i^* \in \{1, \dots, n - 1\}$ of $B$ has at least $\ell_{n,r} + 1$ nonzero entries.

*Proof.* Set $S = \{k + t(2k + 1) : 0 \le t \le r\}$. Since $k = \lfloor \frac{n-r-1}{2r+1} \rfloor \ge 1$, every element of $S$ lies in $\{k, \dots, k(2r+1) + r\} \subseteq \{1, \dots, n - 1\}$, and $|S| = r + 1$. Since $\mathrm{rank}_{\mathbb{F}}(EL_n + B) \le r$, the rows of $A := EL_n + B$ indexed by $S$ are linearly dependent over $\mathbb{F}$: there exists a nonempty subset $S' = \{i_1 < i_2 < \dots < i_s\} \subseteq S$ and scalars $\alpha_1, \dots, \alpha_s \in \mathbb{F} \setminus \{0\}$ such that $\sum_{u=1}^s \alpha_u A_{i_u, :} = \mathbf{0}$, i.e.,
$$\sum_{u=1}^s \alpha_u (EL_n)_{i_u, :} = -\sum_{u=1}^s \alpha_u B_{i_u, :}.$$
Assume for contradiction that every row $i_u \in S'$ of $B$ has at most $k$ nonzero entries; then the RHS has at most $sk$ nonzero entries. On the LHS, partition columns $\{1, \dots, i_s + 1\}$ into $s$ disjoint intervals $J_1 = \{1, \dots, i_1 + 1\}$ (size $i_1 + 1 \ge k + 1$) and $J_u = \{i_{u-1} + 2, \dots, i_u + 1\}$ for $2 \le u \le s$ (size $i_u - i_{u-1} \ge 2k + 1$). On every column in $J_u$, the LHS evaluates constantly to $Q_u := \sum_{v=u}^s \alpha_v$. Notice $Q_s = \alpha_s \neq 0$, and $Q_{u-1} - Q_u = \alpha_{u-1} \neq 0$ for $2 \le u \le s$, so no two consecutive $Q_u, Q_{u-1}$ can both vanish. Let $\mathcal{A} = \{u \in \{1, \dots, s\} : Q_u \neq 0\}$.
- If $s = 2m + 1$ is odd ($m \ge 0$): $s \in \mathcal{A}$, and each of the $m$ pairs $\{1, 2\}, \{3, 4\}, \dots, \{2m-1, 2m\}$ contains at least one element of $\mathcal{A}$. At most one element of $\mathcal{A}$ can be $1$ (with $|J_1| \ge k + 1$); all others have $|J_u| \ge 2k + 1$. Thus the LHS has at least $m(2k + 1) + (k + 1) = sk + m + 1 > sk$ nonzero entries, a contradiction.
- If $s = 2m$ is even ($m \ge 1$): $s = 2m \in \mathcal{A}$ (with $|J_{2m}| \ge 2k + 1$), and each of the $m - 1$ pairwise disjoint pairs $\{2, 3\}, \{4, 5\}, \dots, \{2m-2, 2m-1\}$ (empty when $m = 1$) contains at least one element of $\mathcal{A}$ (each with $|J_u| \ge 2k + 1$). Thus $|\mathcal{A} \cap \{2, \dots, 2m\}| \ge m$, so the LHS has at least $m(2k + 1) = sk + m > sk$ nonzero entries, a contradiction.
Contradiction in both parities! Hence some row $i^* \in S' \subseteq \{1, \dots, n - 1\}$ has at least $k + 1 = \ell_{n,r} + 1$ nonzero entries in $B$. $\square$

The sole case where Lemma 4 fails to reach $\ell_{n,r} + 1$ (instead only reaching $k_{n,r} + 1 = \ell_{n,r}$) is at the boundary multiples $n - r \equiv 0 \pmod{2r+1}$. Indeed, at $(n, r) = (7, 1)$ ($\ell = 2$), a rank-$1$ perturbation with only $10 = \Gamma + \ell - 1$ total changes can have at most $2 = \ell$ changes in every row — **but not in both every row and every column**. Our key new lemma shows that row $\ell$ together with $r$ blocks of columns forces a row or column of density $\ge \ell + 1$ at every boundary size $n = (2r+1)\ell + r$.

**Lemma 5 (Boundary Row-or-Column Density Lemma).** Let $r \ge 1$, $\ell \ge 1$, and $n = (2r + 1)\ell + r$ (so $\ell_{n,r} = \ell$). Suppose $B \in \mathbb{F}^{n \times n}$ satisfies $\mathrm{rank}_{\mathbb{F}}(EL_n + B) \le r$ over an arbitrary field $\mathbb{F}$. Then **either**:
- Row $i^* = \ell \in \{1, \dots, n - 1\}$ of $B$ has at least $\ell + 1$ nonzero entries, **or**
- Some column $j^* \in \{\ell + 2, \dots, n - \ell + 1\} \subseteq \{2, \dots, n\}$ of $B$ has at least $\ell + 1$ nonzero entries.

*Proof.* Set $A := EL_n + B$. For each $t \in \{1, \dots, r\}$ and $s \in \{0, 1, \dots, \ell\}$, define the column index
$$c_{t, s} := (2t - 1)\ell + t + 1 + s.$$
Observe the exact bounds and separation:
1. $c_{1, 0} = \ell + 2 \ge 3$ and $c_{r, \ell} = (2r - 1)\ell + r + 1 + \ell = 2r\ell + r + 1 = n - \ell + 1 \le n$.
2. The blocks $B_t := \{c_{t, 0}, \dots, c_{t, \ell}\}$ ($1 \le t \le r$) are pairwise disjoint intervals since $\max B_t = 2t\ell + t + 1 < (2t+1)\ell + t + 2 = \min B_{t+1}$. Hence the $\ell + 1$ chains
   $$C_s := \{c_{1, s}, c_{2, s}, \dots, c_{r, s}\} \qquad (0 \le s \le \ell)$$
   are pairwise disjoint subsets of $\{\ell + 2, \dots, n - \ell + 1\}$.
3. For every $t \in \{1, \dots, r\}$ and $s \in \{0, \dots, \ell\}$, since $c_{t, s} \ge \ell + 2$, we have $(EL_n)_{\ell, c_{t, s}} = 0$.

Assume for contradiction that row $\ell$ of $B$ has at most $\ell$ nonzero entries AND every column $j \in \bigcup_{s=0}^\ell C_s$ of $B$ has at most $\ell$ nonzero entries.

**Step 1 (Hyperplane restriction of column space).** In $EL_n$, row $\ell$ has $\ell + 1$ ones in columns $\{1, \dots, \ell + 1\}$ (note $\ell + 1 < 3\ell + 1 \le n$). Since row $\ell$ of $B$ has at most $\ell$ nonzero entries, at least one $j_0 \in \{1, \dots, \ell + 1\}$ satisfies $B_{\ell, j_0} = 0$, hence $A_{\ell, j_0} = 1 \neq 0$. Thus the linear functional $v \mapsto v_\ell$ does not vanish identically on the column space $\mathrm{Col}(A) \subseteq \mathbb{F}^n$. Letting
$$V_0 := \{v \in \mathrm{Col}(A) : v_\ell = 0\},$$
we obtain $\dim_{\mathbb{F}}(V_0) \le \dim_{\mathbb{F}}(\mathrm{Col}(A)) - 1 \le r - 1$.

**Step 2 (Pigeonhole yields an untouched $(2\ell+1)$-spaced chain in $V_0$).** Because the $\ell + 1$ chains $C_0, C_1, \dots, C_\ell$ are pairwise disjoint and row $\ell$ of $B$ has at most $\ell$ nonzero entries, there exists $s^* \in \{0, 1, \dots, \ell\}$ such that $B_{\ell, c_{t, s^*}} = 0$ for all $t \in \{1, \dots, r\}$. Since $(EL_n)_{\ell, c_{t, s^*}} = 0$ as well, we have $A_{\ell, c_{t, s^*}} = 0$ for all $t \in \{1, \dots, r\}$. Therefore all $r$ columns $A_{:, c_{1, s^*}}, \dots, A_{:, c_{r, s^*}}$ lie in $V_0$. Since $\dim_{\mathbb{F}}(V_0) \le r - 1$, these $r$ columns are linearly dependent over $\mathbb{F}$.

**Step 3 (Band-counting contradiction).** Write $c_t := c_{t, s^*}$ ($1 \le t \le r$); note $c_{t+1} - c_t = 2\ell + 1$ for $1 \le t \le r - 1$, and $c_r \le n - \ell + 1$. By linear dependence in $V_0$, there exist a nonempty subset $T = \{t_1 < t_2 < \dots < t_m\} \subseteq \{1, \dots, r\}$ ($m \ge 1$) and nonzero scalars $\alpha_1, \dots, \alpha_m \in \mathbb{F} \setminus \{0\}$ such that $\sum_{u=1}^m \alpha_u A_{:, c_{t_u}} = \mathbf{0}$, i.e.,
$$\sum_{u=1}^m \alpha_u B_{:, c_{t_u}} = -\sum_{u=1}^m \alpha_u (EL_n)_{:, c_{t_u}}.$$
Since each column $c_{t_u}$ of $B$ has at most $\ell$ nonzero entries, the LHS vector has at most $m\ell$ nonzero coordinates in $\{1, \dots, n\}$.

On the RHS, partition $\{c_{t_1} - 1, \dots, n\} \subseteq \{1, \dots, n\}$ (valid since $c_{t_1} - 1 \ge \ell + 1 \ge 2$) into $m$ pairwise disjoint row intervals:
$$I_j := \{c_{t_j} - 1, \dots, c_{t_{j+1}} - 2\} \quad (1 \le j \le m - 1), \qquad I_m := \{c_{t_m} - 1, \dots, n\}.$$
Check their sizes: for $1 \le j \le m - 1$, $|I_j| = c_{t_{j+1}} - c_{t_j} = (t_{j+1} - t_j)(2\ell + 1) \ge 2\ell + 1$; and $|I_m| = n - c_{t_m} + 2 \ge n - (n - \ell + 1) + 2 = \ell + 1$.

For any row $i \in I_j$, we have $(EL_n)_{i, c_{t_u}} = 1 \iff c_{t_u} \le i + 1 \iff u \le j$, so the RHS has constant value $-P_j$ on every row of $I_j$, where $P_j := \sum_{u=1}^j \alpha_u$. Observe that:
- $P_1 = \alpha_1 \neq 0$, and
- For every $1 \le j \le m - 1$, $P_{j+1} - P_j = \alpha_{j+1} \neq 0$, so at most one of $P_j, P_{j+1}$ can vanish.

Let $\mathcal{B} := \{j \in \{1, \dots, m\} : P_j \neq 0\}$. Counting the total number of nonzero entries in the RHS across $\bigsqcup_{j=1}^m I_j$:
- **Case $m = 2q$ even ($q \ge 1$):** Consider the $q$ pairwise disjoint subsets $\{1\}, \{2, 3\}, \{4, 5\}, \dots, \{2q-2, 2q-1\} \subseteq \{1, \dots, m - 1\}$. Since $1 \in \mathcal{B}$ and each pair meets $\mathcal{B}$, we have $|\mathcal{B} \cap \{1, \dots, m - 1\}| \ge q = \frac{m}{2}$. Each $j \in \mathcal{B} \cap \{1, \dots, m - 1\}$ contributes $|I_j| \ge 2\ell + 1$, so the RHS has at least $\frac{m}{2}(2\ell + 1) = m\ell + \frac{m}{2} > m\ell$ nonzero entries.
- **Case $m = 2q + 1$ odd ($q \ge 0$) and $m \in \mathcal{B}$:** Consider $\{1\}, \{2, 3\}, \dots, \{2q-2, 2q-1\} \subseteq \{1, \dots, m - 2\}$ ($q$ disjoint sets, vacuously zero when $q = 0$), giving $|\mathcal{B} \cap \{1, \dots, m - 1\}| \ge q$, together with $m \in \mathcal{B}$. Thus the RHS has at least $q(2\ell + 1) + (\ell + 1) = (2q + 1)\ell + q + 1 = m\ell + \frac{m+1}{2} > m\ell$ nonzero entries.
- **Case $m = 2q + 1$ odd ($q \ge 1$) and $m \notin \mathcal{B}$:** Since $P_m = 0$ and $P_m - P_{m-1} = \alpha_m \neq 0$, we have $m - 1 = 2q \in \mathcal{B}$. Then the $q + 1$ disjoint sets $\{1\}, \{2, 3\}, \dots, \{2q-2, 2q-1\}, \{2q\} \subseteq \{1, \dots, m - 1\}$ each meet $\mathcal{B}$, giving $|\mathcal{B} \cap \{1, \dots, m - 1\}| \ge q + 1$, so the RHS has at least $(q + 1)(2\ell + 1) > (2q + 1)\ell = m\ell$ nonzero entries.

In every case the RHS has strictly more than $m\ell$ nonzero coordinates, contradicting that the LHS has at most $m\ell$. $\square$

---

### 5. Proof of the Main Theorem ($n \ge 3r + 1$)

We prove $R_{EL_n}(r+1) \ge f(n, r)$ for all $n \ge 3r + 1$ by induction on $n$.

- **Base case $n = 3r + 1$:** Here $\ell_{3r+1, r} = 1$ and $3r + 1 = (2r + 1)\cdot 1 + r$. For any $B \in \mathbb{F}^{(3r+1)\times(3r+1)}$ with $\mathrm{rank}_{\mathbb{F}}(EL_{3r+1} + B) \le r$, Lemma 5 guarantees either a row $i^* \in \{1, \dots, 3r\}$ or a column $j^* \in \{2, \dots, 3r+1\}$ of $B$ with at least $\ell_{3r+1, r} + 1 = 2$ nonzero entries. Deleting that row (and column $i^* + 1$) or that column (and row $j^* - 1$) yields by Lemma 3 a matrix $EL_{3r} + B'$ of rank $\le r$, where $\mathrm{support}(B') \le \mathrm{support}(B) - 2$. By part (1) already proved above, $\mathrm{support}(B') \ge R_{EL_{3r}}(r+1) = 3r - r - 1 = 2r - 1$. Hence $\mathrm{support}(B) \ge (2r - 1) + 2 = 2r + 1 = f(3r + 1, r)$ by Lemma 1(2).
  *(Note: This also gives a 3-line replacement for Mahajan–Sarma's separate Lemma 20.)*

- **Inductive step ($n \ge 3r + 2$):** Assume $R_{EL_{n-1}}(r+1) \ge f(n - 1, r)$, and let $B \in \mathbb{F}^{n \times n}$ satisfy $\mathrm{rank}_{\mathbb{F}}(EL_n + B) \le r$.
  - If $n - r \not\equiv 0 \pmod{2r+1}$, Lemma 4 gives a row $i^* \in \{1, \dots, n - 1\}$ of $B$ with $\ge \ell_{n,r} + 1$ nonzero entries; deleting row $i^*$ and column $i^* + 1$ preserves $EL_{n-1}$ (Lemma 3(1)) and rank $\le r$.
  - If $n - r \equiv 0 \pmod{2r+1}$, Lemma 5 gives either row $i^* = \ell_{n,r} \in \{1, \dots, n - 1\}$ or a column $j^* \in \{2, \dots, n\}$ of $B$ with $\ge \ell_{n,r} + 1$ nonzero entries; deleting the corresponding row/column pair preserves $EL_{n-1}$ (Lemma 3) and rank $\le r$.
  In both cases,
  $$\mathrm{support}(B) \ge (\ell_{n,r} + 1) + R_{EL_{n-1}}(r+1) \ge \ell_{n,r} + 1 + f(n - 1, r) = f(n, r)$$
  by Lemma 1(3).

Combining the lower bound $R_{EL_n}(r+1) \ge f(n, r)$ with the upper bound $R_{EL_n}(r+1) \le f(n, r)$ of Lemma 2(2) and the identity $f(n, r) = \Gamma_{n,r} + \ell_{n,r} - 1$ of Lemma 1(1) yields
$$R_{EL_n}(r+1) = \Gamma_{n,r} + \ell_{n,r} - 1$$
for every $r \ge 1$, every $n \ge 3r + 1$, and every field $\mathbb{F}$. $\blacksquare$
