# Proof: Refutation of the Sylow-Cyclicity Characterization for Minimal-Rank Modular Noncommutative Group Algebras

**Target:** Alexey Pospelov, *"Bounds for Bilinear Complexity of Noncommutative Group Algebras"* (`arXiv:1003.4679v1`, 2010), Section 7 (Conclusion), Open Question 3 (line 720).

**Question:** Over an algebraically closed field $k$ of characteristic $p$, a commutative group algebra $k[G]$ has minimal rank ($\operatorname{rk}(k[G]) = 2\dim k[G] - t(k[G])$) if and only if its Sylow $p$-subgroup is cyclic. Does this characterization hold for noncommutative group algebras $k[G]$?

**Answer:** **No.** The equivalence fails unconditionally: even for the $6$-element symmetric group $G = S_3$ (superbasic) and the $12$-element alternating group $G = A_4$ (non-basic) over $k = \overline{\mathbb{F}}_3$, $G$ has a cyclic Sylow $3$-subgroup $\mathbb{Z}_3$, yet $k[G]$ is **not** of minimal rank. Meanwhile, an infinite family of noncommutative modular group algebras **does** achieve minimal rank ($\overline{\mathbb{F}}_2[D_{2n}]$ for odd $n \ge 3$, exact rank $\frac{7n-1}{2} = 2\dim - t$), while small non-cyclic Sylow-$2$ groups ($A_4, D_4, Q_8$ over $\overline{\mathbb{F}}_2$) also fail minimal rank via a self-contained $2$-slice pencil lower bound.

---

## Preliminaries

For a finite-dimensional associative $k$-algebra $A$ over an algebraically closed field $k$ with Jacobson radical $J = \operatorname{rad} A$ and $t(A)$ maximal two-sided ideals:
- **Alder–Strassen Bound (`thm:Alst` in `1003.4679v1`):** $\operatorname{rk}(A) \ge C(A) \ge 2\dim A - t(A)$. The algebra $A$ is of *minimal rank* if $\operatorname{rk}(A) = 2\dim A - t(A)$.
- **Bläser's Necessary Condition (`Bl04`, *SIAM J. Comput.* 34(2):277–298, 2004):** Over an algebraically closed field $k$, every associative algebra $A$ of minimal rank decomposes as
  $$A \cong (k^{2\times 2})^u \times B,$$
  where $B$ is a superbasic algebra ($B / \operatorname{rad} B \cong k^r$) of minimal rank. In particular, no algebra of minimal rank over $k$ can have a simple quotient $M_d(k)$ with $d \ge 3$.

> *Remark on `arXiv:1003.4679v1` lines 230–240:* Pospelov's statement of Bläser's theorem omits the structural compatibility conditions between $w_1, \dots, w_m \in \operatorname{rad} B$ and the idempotents of $B$. Indeed, the bare condition $w_1^2 \neq 0$ and $l_B + B w_1 B = r_B + B w_1 B = \operatorname{rad} B$ does **not** imply minimal rank: for $T_3(k)$ ($\dim = 6, t = 3$), $w_1 = E_{12} + E_{23}$ satisfies $w_1^2 = E_{13} \neq 0$ and $T_3(k) w_1 T_3(k) = \operatorname{rad} T_3(k)$, yet Corollary 1.2 below yields $\operatorname{rk}(T_3(k)) \ge 10 > 9$. Consequently, all lower bounds below for superbasic group algebras are proved directly from first principles via the $2$-slice pencil lemma, and all claimed minimal ranks are established by explicit bilinear algorithms.

---

## 1. Self-Contained $2$-Slice Pencil Lower Bound

### Lemma 1.1 (Rank-$1$ Perturbation of a Diagonal Matrix)
Let $k$ be any field, $D \in M_n(k)$ be diagonal, and $R = u v^T \in M_n(k)$ have rank $\le 1$. Set $A = D + u v^T$. Then
$$\dim_k\bigl(\ker(A) \cap \operatorname{im}(A)\bigr) \le 1.$$

*Proof.* Put $W := \ker(A) \cap \operatorname{im}(A)$. For $w \in W$, $A w = 0$ gives $D w = -(v^T w) u \in \operatorname{im}(D) \cap \operatorname{span}(u)$, while $w \in \operatorname{im}(A) \subseteq \operatorname{im}(D) + \operatorname{span}(u)$. Since $D$ is diagonal, $k^n = \ker(D) \oplus \operatorname{im}(D)$ and $D|_{\operatorname{im}(D)}$ is injective.
- If $u \in \operatorname{im}(D)$, then $D w \in \operatorname{im}(D)$ gives $W \subseteq \operatorname{im}(D)$ (since $\operatorname{im}(D) + \operatorname{span}(u) = \operatorname{im}(D)$), so $D|_W$ injects $W$ into $\operatorname{span}(u)$ and $\dim_k W \le 1$.
- If $u \notin \operatorname{im}(D)$, then $\operatorname{im}(D) \cap \operatorname{span}(u) = \{0\}$, so $D(W) = \{0\}$ and $W \subseteq \ker(D) \cap (\operatorname{im}(D) + \operatorname{span}(u))$. Since $\ker(D) \cap \operatorname{im}(D) = \{0\}$, projection onto $\ker(D)$ along $\operatorname{im}(D)$ injects $W$ into a subspace of dimension $\le 1$, so $\dim_k W \le 1$. $\square$

### Corollary 1.2 (Exact Lower Bound for Pencils $(I_n, A)$)
Let $k$ be any field and $A \in M_n(k)$ satisfy $\dim_k(\ker(A) \cap \operatorname{im}(A)) \ge 2$. Then the $2$-slice bilinear map $(a, b; v) \mapsto (a I_n + b A) v$ has bilinear rank at least $n + 2$.

*Proof.* Suppose for contradiction that $I_n = \sum_{t=1}^{n+1} \alpha_t R_t$ and $A = \sum_{t=1}^{n+1} \beta_t R_t$ with $R_t = p_t q_t^T$ ($\operatorname{rk} R_t \le 1$). Writing $I_n = P \operatorname{diag}(\alpha_1, \dots, \alpha_{n+1}) Q^T$, Cauchy–Binet gives $1 = \det(I_n) = \sum_{|S|=n} (\prod_{t \in S} \alpha_t) \det(P_S)\det(Q_S)$, so some $n$-subset (relabel $S = \{1,\dots,n\}$) satisfies $M := \sum_{t=1}^n \alpha_t R_t = P_S \operatorname{diag}(\alpha_1,\dots,\alpha_n) Q_S^T \in \mathrm{GL}_n(k)$. For $1 \le t \le n$, $Q_S^T M^{-1}(\alpha_t R_t)(Q_S^T)^{-1} = E_{t,t}$. Setting $\widetilde{X} := Q_S^T X (Q_S^T)^{-1}$ and $R^* := Q_S^T M^{-1} R_{n+1} (Q_S^T)^{-1}$ ($\operatorname{rk} R^* \le 1$), left-multiplying by $M^{-1}$ and conjugating by $Q_S^T$ yields
$$\widetilde{M^{-1}} = I_n + \alpha_{n+1} R^*, \qquad \widetilde{M^{-1}} \widetilde{A} = D + \beta_{n+1} R^*,$$
where $D = \operatorname{diag}(\beta_1/\alpha_1, \dots, \beta_n/\alpha_n)$.
- If $\alpha_{n+1} = 0$, then $\widetilde{M^{-1}} = I_n$ and $\widetilde{A} = D + \beta_{n+1} R^*$.
- If $\alpha_{n+1} \neq 0$, put $\lambda = \beta_{n+1}/\alpha_{n+1}$ and $R^* = u v^T$, so $\widetilde{M^{-1}}(\widetilde{A} - \lambda I_n) = D - \lambda I_n$. Invertibility of $\widetilde{M^{-1}} = I_n + \alpha_{n+1} u v^T$ gives $1 + \alpha_{n+1} v^T u = \det(\widetilde{M^{-1}}) \neq 0$, so by Sherman–Morrison its inverse is $\widetilde{M} = I_n + c u v^T$ with $c = -\alpha_{n+1}/(1 + \alpha_{n+1} v^T u)$, giving
  $$\widetilde{A} = D + (c u)\bigl(v^T (D - \lambda I_n)\bigr).$$
In both cases $\widetilde{A}$ (similar to $A$) is diagonal plus rank $\le 1$, contradicting Lemma 1.1. $\square$

### Corollary 1.3 (Superbasic Lower Bound Template)
Let $B$ be a finite-dimensional unital $k$-algebra of dimension $n$ with $B/J \cong k^t$ ($t \ge 1$) and nonzero Jacobson radical $J = \operatorname{rad} B \neq 0$ (so $J \setminus J^2 \neq \varnothing$ by nilpotency). If for **every** $w \in J \setminus J^2$ the left multiplication operator $L_w : B \to B$ satisfies $\dim_k(\ker(L_w) \cap \operatorname{im}(L_w)) \ge 2$, then
$$\operatorname{rk}(B) \ge 2n - t + 1 > 2n - t.$$
Moreover, whenever $T$ is a nonzero nilpotent linear operator ($T^m = 0, T^{m-1} \neq 0, m \ge 2$) on a subspace, picking $v$ with $T^{m-1} v \neq 0$ gives $0 \neq T^{m-1} v \in \ker(T) \cap \operatorname{im}(T)$, so $\dim(\ker(T) \cap \operatorname{im}(T)) \ge 1$.

*Proof.* Let $U \cdot V = \sum_{\rho=1}^r f_\rho(U) g_\rho(V) w_\rho$ be any bilinear algorithm for $B$. Since $1 \in B$, $\{f_1, \dots, f_r\}$ spans $B^*$. Relabel so $\{f_1, \dots, f_n\}$ is a basis of $B^*$, with dual basis $\{u_1, \dots, u_n\}$ of $B$. Because $B/J \cong k^t$, choose $t$ elements (relabel $u_1, \dots, u_t$) whose images span $B/J$; then some $a_1 \in \operatorname{span}(u_1, \dots, u_t)$ satisfies $a_1 \equiv 1 \pmod J$, so $a_1 \in B^\times$ (since $J$ is nilpotent). Since $\dim(\operatorname{span}(u_1, \dots, u_t) + J^2) \le t + \dim J^2 < n$ (as $J \setminus J^2 \neq \varnothing$), some $u_{t+1} \notin \operatorname{span}(u_1, \dots, u_t) + J^2$. Subtracting $s \in \operatorname{span}(u_1, \dots, u_t)$ with $s \equiv u_{t+1} \pmod J$ gives $j := u_{t+1} - s \in (J \setminus J^2) \cap U'$, where $U' := \operatorname{span}(u_1, \dots, u_{t+1})$. Restricting to $U' \times B$ kills $f_{t+2}, \dots, f_n$ ($n - t - 1$ terms), leaving a bilinear algorithm of length $r - (n - t - 1)$ for $U' \times B$. Restricting further to $\operatorname{span}(a_1, j) \times B$ and applying $L_{a_1}^{-1}$ on the output yields a bilinear algorithm of length $r - n + t + 1$ for $(a, b; v) \mapsto (a I_n + b L_w) v$, where $w := a_1^{-1} j \in J \setminus J^2$. By hypothesis $\dim_k(\ker(L_w) \cap \operatorname{im}(L_w)) \ge 2$, so Corollary 1.2 yields $r - n + t + 1 \ge n + 2$, i.e. $r \ge 2n - t + 1$. $\square$

---

## 2. Refutation of $\text{Cyclic Sylow } p \implies \text{Minimal Rank}$

### Theorem 1 (Non-Basic Counterexample: $G = A_4$ over $k = \overline{\mathbb{F}}_3$)
Let $G = A_4$ ($|A_4| = 12$) and $k = \overline{\mathbb{F}}_3$. Then $G$ has a **cyclic** Sylow $3$-subgroup $\mathbb{Z}_3$, yet $k[A_4]$ is **not** of minimal rank:
$$\operatorname{rk}(k[A_4]) \ge 23 > 22 = 2\dim k[A_4] - t(k[A_4]).$$

*Proof.*
1. The Klein four-group $V_4 = \{1, (12)(34), (13)(24), (14)(23)\} \trianglelefteq A_4$ has order $4 \equiv 1 \pmod 3$ with $A_4 / V_4 \cong \mathbb{Z}_3$.
2. Set $e_0 = \sum_{v \in V_4} v \in k[A_4]$ and $e_1 = 1 - e_0$. Since $4 \equiv 1 \pmod 3$ and $V_4 \trianglelefteq A_4$, $e_0$ and $e_1$ are orthogonal central idempotents, splitting $k[A_4] \cong (e_0 k[A_4]) \times (e_1 k[A_4])$.
3. Since $v e_0 = e_0$ for all $v \in V_4$, $e_0 k[A_4] \cong k[A_4/V_4] \cong k[\mathbb{Z}_3]$ ($\dim = 3$, local, $t = 1$).
4. On the $4$-dimensional natural permutation module $k^4$, the trivial module $\operatorname{span}(1,1,1,1)$ splits off via $\frac{1}{4}(1,1,1,1) \in k^4$, leaving the $3$-dimensional zero-sum subspace $W = \{x \in k^4 : \sum x_i = 0\}$ on which $e_0$ acts as $0$ and $e_1$ acts as $I_3$. As verified explicitly in `verify.py`, $k[A_4] \to \operatorname{End}_k(W) \cong M_3(k)$ is surjective; since $\dim(e_1 k[A_4]) = 12 - 3 = 9$, $e_1 k[A_4] \cong M_3(k)$ (simple, $t = 1$).
5. Thus $k[A_4] \cong k[\mathbb{Z}_3] \times M_3(k)$ has $\dim = 12$ and $t(k[A_4]) = 2$. By Alder–Strassen (`thm:Alst`), $\operatorname{rk}(k[A_4]) \ge 22$; since $k[A_4]$ contains the simple factor $M_3(k)$, Bläser's necessary condition (`Bl04`, Theorem `thm:blas` in `1003.4679v1`: minimal-rank algebras over $k$ take the form $(k^{2\times 2})^u \times B_{\text{superbasic}}$) is violated, so $\operatorname{rk}(k[A_4]) \ge 23 > 22$. $\square$

### Theorem 2 (Superbasic Counterexamples: $S_3$ over $\overline{\mathbb{F}}_3$, and $D_{10}, F_{20}$ over $\overline{\mathbb{F}}_5$)
Even restricted to **superbasic** modular group algebras ($k[G]/J \cong k^t$), cyclic Sylow $p$-subgroup does not imply minimal rank:
1. **$G = S_3$, $k = \overline{\mathbb{F}}_3$** ($\dim = 6, t = 2$, cyclic Sylow-$3$ $\mathbb{Z}_3$): $\operatorname{rk}(\overline{\mathbb{F}}_3[S_3]) \ge 11 > 10$.
2. **$G = D_{10}$, $k = \overline{\mathbb{F}}_5$** ($\dim = 10, t = 2$, cyclic Sylow-$5$ $\mathbb{Z}_5$): $\operatorname{rk}(\overline{\mathbb{F}}_5[D_{10}]) \ge 19 > 18$.
3. **$G = F_{20} = \mathbb{Z}_5 \rtimes \mathbb{Z}_4$, $k = \overline{\mathbb{F}}_5$** ($\dim = 20, t = 4$, cyclic Sylow-$5$ $\mathbb{Z}_5$): $\operatorname{rk}(\overline{\mathbb{F}}_5[F_{20}]) \ge 37 > 36$.

*Proof.* Each group is a semidirect product $\mathbb{Z}_p \rtimes H$ with $p \nmid |H|$ and abelian $H$, so $k[G]/J \cong k[H] \cong k^{|H|}$ is superbasic ($t = |H|$) with orthogonal primitive idempotents $\{e_a\}_{a \in \widehat{H}}$ in $k[H]$:
- For **$S_3 = \langle \sigma, \tau \mid \sigma^3 = \tau^2 = 1, \tau\sigma\tau = \sigma^{-1} \rangle$ at $p = 3$**: put $e_0 = \frac{1+\tau}{2}$, $e_1 = \frac{1-\tau}{2}$, and $y = \sigma - \sigma^{-1} \in J \setminus J^2$. Then $\tau y \tau = -y$ gives $e_0 y = y e_1$, $e_1 y = y e_0$, $y^2 = (\sigma - \sigma^{-1})^2 \neq 0$, $y^3 = 0$, and $\dim J = 4, \dim J^2 = 2$. Every $w \in J \setminus J^2$ writes $w \equiv \alpha e_0 y + \beta e_1 y \pmod{J^2}$ with $(\alpha,\beta) \neq (0,0)$. Both Peirce left-ideals $B e_0$ and $B e_1$ are $L_w$-invariant: if $\alpha \neq 0$, then $w \cdot e_1 \equiv \alpha e_0 y \neq 0 \pmod{J^2}$ makes $L_w|_{B e_1}$ nonzero nilpotent, while $w \cdot (e_1 y) = \alpha e_0 y^2 \neq 0$ makes $L_w|_{B e_0}$ nonzero nilpotent (since $e_1 y \in B e_0$); symmetrically, if $\beta \neq 0$, both $L_w|_{B e_0}$ and $L_w|_{B e_1}$ are nonzero nilpotent. Hence $\dim(\ker L_w \cap \operatorname{im} L_w) \ge 2$ for every $w \in J \setminus J^2$, and Corollary 1.3 gives $\operatorname{rk}(\overline{\mathbb{F}}_3[S_3]) \ge 2 \cdot 6 - 2 + 1 = 11 > 10$.
- For **$D_{10}$ ($p = 5$, $\sigma^5 = \tau^2 = 1$)**: identically with $e_0 = \frac{1+\tau}{2}$, $e_1 = \frac{1-\tau}{2}$, and $y = \sigma - \sigma^{-1} \in J \setminus J^2$ ($y^4 \neq 0, y^5 = 0$, $e_0 y = y e_1, e_1 y = y e_0$): every $w \equiv \alpha e_0 y + \beta e_1 y \pmod{J^2}$ with $\alpha \neq 0$ satisfies $w \cdot e_1 \equiv \alpha e_0 y \neq 0$ (on $B e_1$) and $w \cdot (e_1 y^3) = \alpha e_0 y^4 \neq 0$ (on $B e_0$), and symmetrically if $\beta \neq 0$. Corollary 1.3 yields $\operatorname{rk}(\overline{\mathbb{F}}_5[D_{10}]) \ge 2 \cdot 10 - 2 + 1 = 19 > 18$.
- For **$F_{20} = \mathbb{Z}_5 \rtimes \mathbb{Z}_4$ ($p = 5$, $\tau\sigma\tau^{-1} = \sigma^2$)**: with $e_a = \frac{1}{4}\sum_{r=0}^3 2^{-ar}\tau^r$ ($a \in \mathbb{Z}/4\mathbb{Z}$) and $y = \sum_{r=0}^3 2^{-r}\sigma^{2^r} \in J \setminus J^2$, we have $\tau y \tau^{-1} = 2y$, $e_{a+1} y = y e_a$, $y \equiv 4(\sigma - 1) \pmod{J^2}$ (since $\sum_{r=0}^3 2^{-r} = 10 \equiv 0 \pmod 5$ and $\sigma^{2^r} - 1 \equiv 2^r(\sigma - 1) \pmod{J^2}$), and therefore $y^4 = 4^4 (\sigma - 1)^4 = \sum_{k=0}^4 \sigma^k \neq 0$ (central in $F_{20}$), $y^5 = 0$, and $e_{a+1} y^4 e_{a+1} = e_{a+1} y^4 \neq 0$ (coefficient of $1 \in F_{20}$ is $1/4 \neq 0$). Every $w \in J \setminus J^2$ has some nonzero component $\alpha_a e_{a+1} y e_a \pmod{J^2}$, making both $L_w|_{B e_a}$ ($w \cdot e_a \equiv \alpha_a e_{a+1} y e_a \neq 0$) and $L_w|_{B e_{a+1}}$ ($w \cdot (e_a y^3 e_{a+1}) = \alpha_a e_{a+1} y^4 e_{a+1} \neq 0$) nonzero nilpotent; hence $\dim(\ker L_w \cap \operatorname{im} L_w) \ge 2$ and Corollary 1.3 yields $\operatorname{rk}(\overline{\mathbb{F}}_5[F_{20}]) \ge 2 \cdot 20 - 4 + 1 = 37 > 36$. $\square$

*(Similarly, for $T_3(k)$ of upper triangular $3\times 3$ matrices over any field $k$, $\dim = 6, t = 3$: since $C_3 = \operatorname{span}(E_{13}, E_{23}, E_{33})$ satisfies $U \cdot E_{33} = \pi_{C_3}(U)$ and $C_3 \cdot V_5 = 0$ on $V_5 := \{V \in T_3(k) : v_{33} = 0\}$, $\{f_\rho\}$ spans $C_3^*$, so choosing $3$ terms $f_1, f_2, f_3$ linearly independent on $C_3$ and substituting $U \mapsto U + c(U)$ with $c(U) \in C_3$ kills $f_1, f_2, f_3$ while preserving $U \cdot V$ on $V_5$. On $\{u_{13}=u_{23}=u_{33}=0\} \times V_5$, multiplication decomposes in basis $(v_{11}; v_{22}, v_{12}; v_{23}, v_{13})$ as $(a) \oplus \bigl(\begin{smallmatrix} d & 0 \\ b & a \end{smallmatrix}\bigr)^{\oplus 2}$ for $U = a E_{11} + b E_{12} + d E_{22}$; setting $d = a$ produces $(I_5, N)$ with $N = E_{32} + E_{54}$ having $\dim(\ker N \cap \operatorname{im} N) = 2$, so Corollary 1.2 yields $\operatorname{rk}(T_3(k)) \ge 3 + (5 + 2) = 10 > 9$.)*

---

## 3. Infinite Family of Minimal-Rank Noncommutative Group Algebras

### Theorem 3 ($\overline{\mathbb{F}}_2[D_{2n}]$ for odd $n \ge 3$)
Let $k = \overline{\mathbb{F}}_2$ and let $n \ge 3$ be odd. Then $D_{2n} = \langle r, s \mid r^n = s^2 = 1, s r s = r^{-1} \rangle$ is noncommutative with cyclic Sylow $2$-subgroup $\mathbb{Z}_2$, and $k[D_{2n}]$ achieves **exact minimal rank**:
$$\operatorname{rk}(k[D_{2n}]) = 2\dim k[D_{2n}] - t(k[D_{2n}]) = 4n - \frac{n + 1}{2} = \frac{7n - 1}{2}.$$

*Proof.*
1. Since $2 \nmid n$, the normal subgroup $C_n = \langle r \rangle$ gives $k[C_n] \cong k^n$ via primitive idempotents $f_\zeta = \frac{1}{n}\sum_{j=0}^{n-1} \zeta^{-j} r^j$ ($\zeta \in \mu_n(k)$). Because $s f_\zeta s = f_{\zeta^{-1}}$, the central primitive idempotents of $k[C_n]$ stable under $s$ are $e_0 = f_1 = \sum_{j=0}^{n-1} r^j$ and the $\frac{n-1}{2}$ pairs $e_{\{\zeta,\zeta^{-1}\}} = f_\zeta + f_{\zeta^{-1}}$ ($\zeta \neq 1$).
2. On $e_0 k[D_{2n}]$, $r e_0 = e_0$, so $e_0 k[D_{2n}] \cong k[\mathbb{Z}_2]$. Writing elements as $a_0 + a_1 u$ with $u = s + 1$ ($u^2 = 0$), multiplication uses **3** multiplications:
   $$m_1 = a_0 b_0, \quad m_2 = a_1 b_1, \quad m_3 = (a_0 + a_1)(b_0 + b_1),$$
   $$(a_0 + a_1 u)(b_0 + b_1 u) = m_1 + (m_3 - m_1 - m_2) u.$$
3. On each $4$-dimensional factor $e_{\{\zeta,\zeta^{-1}\}} k[D_{2n}]$, the basis $\{f_\zeta, f_\zeta s, s f_\zeta, f_{\zeta^{-1}}\}$ satisfies $f_{\zeta^{-1}} = s f_\zeta s$, giving matrix-unit relations $E_{11}=f_\zeta, E_{12}=f_\zeta s, E_{21}=s f_\zeta, E_{22}=f_{\zeta^{-1}}$, so each factor is isomorphic to $M_2(k)$ ($t=1$), which has an explicit bilinear algorithm of rank **$7$** (Strassen's $2\times 2$ matrix multiplication, valid over $\mathbb{F}_2$).
4. Summing yields an explicit bilinear algorithm for $k[D_{2n}]$ of rank $3 + 7 \cdot \frac{n-1}{2} = \frac{7n-1}{2} = 2(2n) - \frac{n+1}{2}$, matching the Alder–Strassen lower bound (`thm:Alst`) with equality. $\square$

---

## 4. Non-Cyclic Sylow-$2$ Obstructions ($A_4, D_4, Q_8$ over $\overline{\mathbb{F}}_2$)

For reference on the converse direction ($\text{minimal rank} \stackrel{?}{\implies} \text{cyclic Sylow } p$), all small non-cyclic Sylow-$2$ groups ($A_4, D_4, Q_8$ over $k = \overline{\mathbb{F}}_2$) **fail** minimal rank by Corollary 1.3:

1. **$G = A_4$, $k = \overline{\mathbb{F}}_2$** ($\dim = 12, t = 3, \dim J = 9, \dim J^2 = 3, J^3 = 0$, Sylow-$2$ $V_4 = \mathbb{Z}_2 \times \mathbb{Z}_2$):
   With primitive orthogonal idempotents $e_a = 1 + u^{-a} c + u^a c^2 \in \mathbb{F}_4[C_3]$ ($u^2 + u + 1 = 0$, $c = (123)$) and Peirce basis $x_{ab} \in e_a J e_b$ ($a \neq b$), $z_a \in e_a J^2 e_a$ ($x_{ab} x_{ba} \in k^\times z_a$), every $w = \sum_{a \neq b} \alpha_{ab} x_{ab} + \sum_a \gamma_a z_a \in J \setminus J^2$ has some $\alpha_{ab} \neq 0$ ($a \neq b$). Then $L_w|_{B e_a}$ is nonzero nilpotent ($L_w(x_{ba}) = \alpha_{ab} x_{ab} x_{ba} \neq 0$) and $L_w|_{B e_b}$ is nonzero nilpotent ($L_w(e_b) \equiv \alpha_{ab} x_{ab} \pmod{J^2} \neq 0$). By Corollary 1.3, $\operatorname{rk}(\overline{\mathbb{F}}_2[A_4]) \ge 2 \cdot 12 - 3 + 1 = 22 > 21$.
2. **$G = D_4, Q_8$, $k = \overline{\mathbb{F}}_2$** (or any field $k$ of characteristic $2$; $\dim = 8, t = 1$, $\dim J = 7, \dim J^2 = 5, \dim J^3 = 3, \dim J^4 = 1, J^5 = 0$):
   Both groups have a unique nontrivial central element $z = a^2$ ($z^2 = 1$). Writing $x = a - 1$ and $y = b - 1$ for standard generators ($a^4 = 1$, $b a b^{-1} = a^{-1}$, with $b^2 = 1$ in $D_4$ and $b^2 = a^2$ in $Q_8$), $\{1, x, y, x^2, xy, x^3, x^2 y, s\}$ is a basis of $k[G]$ with $s := x^3 y = \sum_{g \in G} g \in J^4 \setminus \{0\}$, $J/J^2 = \operatorname{span}(\bar{x}, \bar{y})$, $J^2/J^3 = \operatorname{span}(\overline{x^2}, \overline{xy})$, $J^3/J^4 = \operatorname{span}(\overline{x^3}, \overline{x^2 y})$, and $x^2 = z - 1$ **central** with $x^4 = 0$ and $y^2 \in \{0, x^2\}$ (so $x^2 y^2 = 0$, $x \cdot x^3 = 0$, $x \cdot x^2 y = s$, $y \cdot x^3 = x^3 y = s$ since $x^3$ and $y$ commute modulo $J^4$, and $y \cdot x^2 y = x^2 y^2 = 0$). Explicitly, in $k[D_4]$ we have $y^2 = 0$ and $yx \equiv xy + x^2 \pmod{J^3}$, while in $k[Q_8]$ we have $y^2 \equiv x^2$ and $yx \equiv xy + x^2 \pmod{J^3}$ (and the exact Loewy-basis table is verified in `verify.py`). Now let $w = c x + d y + r \in J \setminus J^2$ be arbitrary over $k$ ($c, d \in k$ not both $0$, $r \in J^2$):
   - Since $r J^3 \subseteq J^5 = 0$, we have $w \cdot x^3 = d s$ and $w \cdot x^2 y = c s$, so at least one is nonzero and hence $s \in \operatorname{im}(L_w) \cap \ker(L_w)$.
   - Set $u := L_w(x^2) = w x^2 = c x^3 + d y x^2 + r x^2 = c x^3 + d x^2 y + r x^2$ (since $x^2$ is central and $r x^2 \in J^4 = k s$). Because $(c, d) \neq (0, 0)$ and $x^3, x^2 y$ are independent modulo $J^4$, $u \notin J^4$, so $s$ and $u$ are linearly independent over $k$.
   - Finally, using $r J^3 = 0$, $w s = 0$, and $\operatorname{char} k = 2$:
     $$L_w(u) = (c x + d y)(c x^3 + d x^2 y) = c^2 x^4 + c d (x \cdot x^2 y + y \cdot x^3) + d^2 y x^2 y = c d (s + s) = 0.$$
   Hence $\operatorname{span}_k(s, u) \subseteq \ker(L_w) \cap \operatorname{im}(L_w)$ has dimension at least $2$ for **every** $w \in J \setminus J^2$ over every field $k$ of characteristic $2$ (in particular $k = \overline{\mathbb{F}}_2$). By Corollary 1.3, $\operatorname{rk}(k[D_4]) \ge 2 \cdot 8 - 1 + 1 = 16 > 15$ and $\operatorname{rk}(k[Q_8]) \ge 2 \cdot 8 - 1 + 1 = 16 > 15$. $\square$
