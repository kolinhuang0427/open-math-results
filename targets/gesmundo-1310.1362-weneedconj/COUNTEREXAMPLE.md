# Counterexample Refuting Conjecture `weneedconj` (Gesmundo–Hauenstein–Ikenmeyer–Landsberg)

- **Target:** `targets/gesmundo-1310.1362-weneedconj`
- **Primary Source:** F. Gesmundo, J. D. Hauenstein, C. Ikenmeyer, and J. M. Landsberg, *"Complexity of linear circuits and geometry"*, *Foundations of Computational Mathematics* **16**(3) (2016), 599–635 (`doi:10.1007/s10208-015-9258-8`); `arXiv:1310.1362v2` (`matrigidfinal.tex`, §2.2, lines 1575–1665, Definition & Conjecture `\label{weneedconj}`).
- **Label:** Counterexample, verified by exact computation (not peer reviewed).
- **Verification Command:** `.venv/bin/python -B -W error -u targets/gesmundo-1310.1362-weneedconj/verify.py` (pure Python standard library; zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`).

---

## 1. Exact Statement from the Primary Source

Working over $\mathbb{C}$ (`matrigidfinal.tex` line 1099), let $\sigma_{r,n} \subset \mathbb{P}\mathrm{Mat}_n$ denote the variety of $n \times n$ complex matrices of rank at most $r$, let $x^i_j$ ($1 \le i,j \le n$) be linear coordinates on $\mathrm{Mat}_n$, let $S \subset \{x^i_j\}_{1 \le i,j \le n}$, let $L^S = \operatorname{span} S$, and let $\mathbf{J}(\sigma_{r,n}, L^S)$ be the cone over $\sigma_{r,n}$ with vertex $L^S$. For $I, J \subset [n]$ of equal cardinality, let $M^I_J$ denote the minor on rows $I$ and columns $J$, and let $\Delta^I_J := M^{I^c}_{J^c}$ be the complementary minor obtained by deleting rows $I$ and columns $J$.

From `matrigidfinal.tex`, §2.2, lines 1578–1595:
> Let $S \subset \{x^i_j\}_{1\le i,j\le n}$ and let $P \in \mathbf{I}_d(\sigma_r) \cap S^d(L^S)^\perp$, so $P \in \mathbf{I}_d(\mathbf{J}(\sigma_r, L^S))$, and require further that $P$ be a $T_E \times T_F$ weight vector. Write
> $$P = \sum_v \Delta^{I_1^v}_{J_1^v} \cdots \Delta^{I_f^v}_{J_f^v} \tag{pexpr}$$
> where $|I_\alpha^1| = |J_\alpha^1| =: \delta_\alpha$, so $d = fn - \sum_\alpha \delta_\alpha$. ... Define
> $$P_q \in S^{d+qf}\mathrm{Mat}^*_{n+q} \tag{pqexpr}$$
> by `(pexpr)` only considered as a polynomial on $\mathrm{Mat}_{n+q}$, and note that $P = P_0$.

(As throughout §2.2–§3 of the paper, e.g., eqs. `(eE)` and `(s5)`, each summand in `(pexpr)` carries a scalar coefficient $\lambda_v \in \mathbb{C}$, and our refutation allows arbitrary $\lambda_v \in \mathbb{C}$ and even allows the individual sizes $|I_\alpha^v| = |J_\alpha^v|$ to vary with $v$, requiring only that each summand has $f$ factors with $\sum_{\alpha=1}^f |I_\alpha^v| = fn - d$ so that $P_q$ is homogeneous of degree $d + qf$.)

From `matrigidfinal.tex`, §2.2, lines 1649–1656:
> **Definition:** Let $P$ be a generator of $\mathbf{I}(\mathbf{J}(\sigma_{r,n}, L^S))$ with a presentation of the form `(pexpr)`. We say $P$ is *well presented* if $P_q$ constructed as in `(pqexpr)` is a generator of $\mathbf{I}(\mathbf{J}(\sigma_{r+q,n+q}, L^S))$ for all $q$.
>
> **Conjecture (`weneedconj`):** For all $r, n, S$, there exists a set of generators $P^1 \dots P^\mu$ of $\mathbf{I}(\mathbf{J}(\sigma_{r,n}, L^S))$ that can be well presented.

Here, as defined in `matrigidfinal.tex` lines 2607–2613 (and used in Proposition 3.2.1 and Remark 2.2.11), a homogeneous polynomial $P \in \mathbf{I}_d(Z)$ is a *generator* (i.e., minimal generator) of the homogeneous ideal $\mathbf{I}(Z) \subset \operatorname{Sym}(V^*)$ if and only if its class in the primitive ideal $\mathbf{I}_{\mathrm{prim}, d}(Z) := \mathbf{I}_d(Z) / (\mathbf{I}_{d-1}(Z) \circ V^*)$ is nonzero, equivalently $P \notin \mathfrak{m} \cdot \mathbf{I}(Z)$ where $\mathfrak{m} = \bigoplus_{k \ge 1} S^k V^*$ is the irrelevant maximal ideal. (Indeed, Proposition `degboost` already places $P_q \in \mathbf{I}_{d+fq}(\mathbf{J}(\sigma_{r+q,n+q}, L^S))$ for *every* presentation `(pexpr)`, so without minimality the definition of "well presented" would be vacuous.)

---

## 2. Main Result (Counterexample)

**Theorem 1 (Disproof of Conjecture `weneedconj`).**
*Conjecture `weneedconj` is **false** for $(r, n) = (2, 5)$ and the diagonal configuration*
$$S = \mathrm{diag}_5 := \{x^1_1, x^2_2, x^3_3, x^4_4, x^5_5\} \subset \{x^i_j\}_{1 \le i,j \le 5}$$
*(the exact configuration of Proposition 3.2.1 in GHIL, `matrigidfinal.tex` lines 1983–1997). Specifically:*

1. *The ideal $I := \mathbf{I}(\mathbf{J}(\sigma_{2,5}, L^S)) \subset \mathbb{C}[\mathrm{Mat}_5]$ has a 1-dimensional weight-$((2,1,1,1,1); (2,1,1,1,1))$ space in $I_S := \mathbf{I}(\sigma_{2,5}) \cap \operatorname{Sym}((L^S)^\perp)$, spanned by the 12-term degree-6 minimal generator $P_6$ of GHIL Proposition 3.2.1, with $(\mathfrak{m}_{S^c} I_S)_{(2,1,1,1,1; 2,1,1,1,1)} = \{0\}$.*
2. *Every presentation of $P_6$ of the form `(pexpr)` requires at least $f \ge 4$ factors.*
3. *For **every** presentation `(pexpr)` of $P_6$ (with any $f \ge 4$) and **every** integer $q \ge 1$, the boosted polynomial $(P_6)_q^{(f)} \in \mathbf{I}_{6+fq}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$ lies in $\mathfrak{m}_{\mathrm{Mat}_{5+q}} \cdot \mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$ via the exact polynomial identity*
   $$2 (P_6)_q^{(f)}(X) = (\det D)^{f-3} H_q(X) - (\det D)^{f-4} (B \operatorname{adj}(D) C)_{11} \, (Q_5)_q(X),$$
   *where $X = \begin{pmatrix} A & B \\ C & D \end{pmatrix} \in \mathrm{Mat}_{5+q}$ ($A \in \mathrm{Mat}_5$, $D \in \mathrm{Mat}_q$), $(Q_5)_q \in \mathbf{I}_{5+3q}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$, and $H_q \in \mathbf{I}_{6+3q}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$.*
4. *Consequently, no generating set of $I$ consisting of $T_E \times T_F$-weight vectors in $I_S$—and in fact no homogeneous generating set in $I_S$ at all, even without the weight-vector restriction—can be well presented (failing for every $q \ge 1$).*

---

## 3. Proof

### Lemma 1 (Schur-Complement Characterization of Boosted Presentations)

Let $X = \begin{pmatrix} A & B \\ C & D \end{pmatrix} \in \mathrm{Mat}_{n+q}(\mathbb{C})$ with $A \in \mathrm{Mat}_n$, $B \in \mathrm{Mat}_{n \times q}$, $C \in \mathrm{Mat}_{q \times n}$, and $D \in \mathrm{Mat}_q$. For any ordered tuples $R, K$ of equal size $m$ with entries in $[n]$, let $R^+ := (R, n+1, \dots, n+q)$ and $K^+ := (K, n+1, \dots, n+q)$, and let $M^R_K(A) = \det(A_{R,K})$ and $M^{R^+}_{K^+}(X) = \det(X_{R^+, K^+})$. Then on the Zariski-open subset $U := \{X \in \mathrm{Mat}_{n+q} : \det D \ne 0\}$:
$$M^{R^+}_{K^+}(X) = (\det D) \cdot M^R_K(A - B D^{-1} C),$$
and in particular $\Delta^I_J(X) = (\det D) \cdot \Delta^I_J(A - B D^{-1} C)$ for all $I, J \subset [n]$ with $|I| = |J|$.

*Proof.* On $U$, block column operations give
$$\begin{pmatrix} A_{R, K} & B_{R, *} \\ C_{*, K} & D \end{pmatrix} \begin{pmatrix} I_m & 0 \\ -D^{-1} C_{*, K} & I_q \end{pmatrix} = \begin{pmatrix} (A - B D^{-1} C)_{R, K} & B_{R, *} \\ 0 & D \end{pmatrix}.$$
Taking determinants yields $M^{R^+}_{K^+}(X) = \det(D) \det\big((A - B D^{-1} C)_{R, K}\big) = (\det D) M^R_K(A - B D^{-1} C)$. For complementary minors $\Delta^I_J$, taking $R = [n] \setminus I$ and $K = [n] \setminus J$ in increasing order preserves the exact row and column ordering in $[n+q]$. $\square$

**Corollary 1.1.** Let $P \in S^d\mathrm{Mat}_n^*$ have any presentation of the form `(pexpr)` with $f$ factors in every summand:
$$P = \sum_v \lambda_v \Delta^{I_1^v}_{J_1^v} \cdots \Delta^{I_f^v}_{J_f^v}, \qquad \lambda_v \in \mathbb{C}, \quad |I_\alpha^v| = |J_\alpha^v|, \quad \sum_{\alpha=1}^f |I_\alpha^v| = fn - d.$$
Then for every $q \ge 1$:
1. On $U = \{\det D \ne 0\}$, the boosted polynomial $P_q \in S^{d+qf}\mathrm{Mat}^*_{n+q}$ satisfies
   $$P_q(X) = (\det D)^f \cdot P(A - B D^{-1} C).$$
   Since $U$ is Zariski-dense in $\mathrm{Mat}_{n+q}$, $P_q$ depends **only** on the polynomial $P$ and the integer $f$ (independent of the chosen presentation `(pexpr)`). We denote it by $P_q^{(f)}$.
2. If $P$ admits an $f_0$-factor presentation and $f \ge f_0$, then $P_q^{(f)}(X) = (\det D)^{f - f_0} P_q^{(f_0)}(X)$ in $\mathbb{C}[\mathrm{Mat}_{n+q}]$.
3. Setting $q = 1$, $D = (x^{n+1}_{n+1})$, $B = b \in \mathbb{C}^n$, $C = c^T \in (\mathbb{C}^n)^T$, and $t = (x^{n+1}_{n+1})^{-1}$, we have $P_1^{(f)}(X) = (x^{n+1}_{n+1})^f P(A - (x^{n+1}_{n+1})^{-1} b c^T)$. Since $P_1^{(f)}$ is a polynomial in $x^{n+1}_{n+1}$, we necessarily have
   $$f \ge f_{\min}(P) := \deg_t P(A - t b c^T),$$
   where $\deg_t$ denotes the degree in $t$ of the polynomial $P(A - t b c^T) \in \mathbb{C}[A, b, c][t]$. In particular, if $P(A_0 - t b_0 c_0^T) \in \mathbb{C}[t]$ has a nonzero $t^k$ coefficient for some explicit triple $(A_0, b_0, c_0)$, then every presentation `(pexpr)` of $P$ must have $f \ge k$.

*Proof.* Immediate from Lemma 1 by multiplying the $f$ factors in each summand and summing over $v$. $\square$

---

### Lemma 2 (Exact Ideal Structure of $\mathbf{I}(\mathbf{J}(\sigma_{2,5}, L^{\mathrm{diag}_5}))$ in Degree $\le 6$)

Let $n = 5$, $r = 2$, $S = \mathrm{diag}_5 = \{x^1_1, \dots, x^5_5\}$, $S^c = \{x^i_j : 1 \le i,j \le 5, \, i \ne j\}$, $I := \mathbf{I}(\mathbf{J}(\sigma_{2,5}, L^S)) \subset \mathbb{C}[\mathrm{Mat}_5]$, and $I_S := I \cap \mathbb{C}[S^c] = \mathbf{I}(\sigma_{2,5}) \cap \operatorname{Sym}((L^S)^\perp)$.

1. **Primitive ideal reduction:** $I = I_S \cdot \mathbb{C}[\mathrm{Mat}_5]$ (GHIL Proposition `jjens`(2)), and canonically as $T_E \times T_F$-graded vector spaces,
   $$I / (\mathfrak{m}_{\mathrm{Mat}_5} I) \cong I_S / (\mathfrak{m}_{S^c} I_S).$$
2. **Explicit degree-6 generator $P_6$:** Define $P_6 \in \mathbb{Z}[\mathrm{Mat}_5]$ as the exact 6-term minor sum of GHIL Proposition 3.2.1 (`matrigidfinal.tex` lines 1988–1995):
   $$P_6(X) := - M^{345}_{123} x^1_4 x^1_5 x^2_1 + M^{235}_{134} x^1_2 x^1_5 x^4_1 - M^{234}_{135} x^1_2 x^1_4 x^5_1 + M^{134}_{235} x^1_4 x^2_1 x^5_1 - M^{123}_{345} x^1_2 x^4_1 x^5_1 - M^{135}_{234} x^1_5 x^2_1 x^4_1.$$
   Expanding all six $3 \times 3$ minors cancels every diagonal variable $x^i_i$ and yields the 12-term $S_{\{2,3,4,5\}}$-alternating polynomial in $\mathbb{Z}[S^c]$:
   $$P_6(X) = -\frac{1}{2} \sum_{\pi \in S_{\{2,3,4,5\}}} \operatorname{sgn}(\pi) \, x^1_{\pi(2)} x^{\pi(2)}_{\pi(4)} x^{\pi(4)}_1 \, x^1_{\pi(3)} x^{\pi(3)}_{\pi(5)} x^{\pi(5)}_1.$$
   (Here each monomial appears twice, via the even permutation $(\pi(2)\,\pi(3))(\pi(4)\,\pi(5))$ swapping the two 3-cycles, so all 12 coefficients are $\pm 1$.) Since every summand of its 6-term minor expression contains a $3 \times 3$ minor, $P_6 \in \mathbf{I}_6(\sigma_{2,5}) \cap S^6(L^S)^\perp = (I_S)_6$, and $P_6$ is a nonzero $T_E \times T_F$-weight vector of weight $(w_6; w_6)$ where $w_6 := (2,1,1,1,1)$.
3. **Uniqueness and primitivity in weight $(w_6; w_6)$ over $\mathbb{C}$:**
   $$(I_S)_{(w_6; w_6)} = \mathbb{C} \cdot P_6 \qquad \text{and} \qquad (\mathfrak{m}_{S^c} I_S)_{(w_6; w_6)} = \{0\}.$$
   In particular, $[P_6] \ne 0$ spans the 1-dimensional weight-$(w_6; w_6)$ component of $\mathbf{I}_{\mathrm{prim}, 6}(\mathbf{J}(\sigma_{2,5}, L^S))$.
4. **Complete degree $\le 6$ structure over $\mathbb{C}$:**
   $$(I_S)_3 = \{0\}, \qquad (I_S)_4 = \{0\}, \qquad \dim_\mathbb{C}(I_S)_5 = 27, \qquad \dim_\mathbb{C}\big((I_S / \mathfrak{m}_{S^c} I_S)_6\big) = 5,$$
   where $(I_S / \mathfrak{m}_{S^c} I_S)_6$ is spanned exclusively by the five $S_5$-conjugates $P_6^{(1)}, \dots, P_6^{(5)}$ of $P_6$ (with $P_6^{(1)} = P_6$ and $P_6^{(k)}$ having weight $(w_6^{(k)}; w_6^{(k)})$, where $w_6^{(k)}$ has $2$ in position $k$ and $1$ elsewhere).

*Proof.*
- **(1):** Write $R = \mathbb{C}[\mathrm{Mat}_5] = \mathbb{C}[S^c] \oplus (S) R$. Since $I = I_S \cdot R$, we have $I = I_S \oplus (S) I$, while $\mathfrak{m}_R = \mathfrak{m}_{S^c} \oplus (S) R$ gives $\mathfrak{m}_R I = \mathfrak{m}_{S^c} I_S \oplus (S) I$. Taking the quotient cancels $(S) I$ identically, yielding $I / \mathfrak{m}_R I \cong I_S / \mathfrak{m}_{S^c} I_S$.
- **(2):** Verified directly as an exact polynomial identity in $\mathbb{Z}[\mathrm{Mat}_5]$ (`verify.py` Check 1).
- **(3):** There are exactly $42$ monomials in $\mathbb{C}[S^c]$ of weight $(w_6; w_6)$. Evaluating these $42$ monomials on $45$ explicit integer rank-$2$ matrices $M_t = U_t V_t \in \mathrm{Mat}_5(\mathbb{Z})$ produces a $45 \times 42$ integer matrix $E$ whose rank modulo the prime $p = 1000003$ is $41$ (`verify.py` Check 4). Because an invertible $41 \times 41$ submatrix over $\mathbb{F}_p$ has nonzero integer determinant, it is invertible over $\mathbb{C}$, proving $\operatorname{rank}_\mathbb{C}(E) \ge 41$ and hence $\dim_\mathbb{C}(I_S)_{(w_6; w_6)} \le 42 - 41 = 1$. Since $0 \ne P_6 \in (I_S)_{(w_6; w_6)}$, we conclude $(I_S)_{(w_6; w_6)} = \mathbb{C} \cdot P_6$.
  For $(\mathfrak{m}_{S^c} I_S)_{(w_6; w_6)}$, every element is a sum $\sum_{(i,j) \notin S} x^i_j R_{ij}$ with $R_{ij} \in (I_S)_{(w_6 - e_i; w_6 - e_j)}$. For each of the $20$ off-diagonal pairs $(i,j) \notin S$, evaluating all $m_{ij}$ monomials of weight $(w_6 - e_i; w_6 - e_j)$ in $\mathbb{C}[S^c]$ on explicit integer rank-$2$ matrices yields full column rank $m_{ij}$ modulo $p = 1000003$ (`verify.py` Check 4), certifying nonzero integer minors and hence $(I_S)_{(w_6 - e_i; w_6 - e_j)} = \{0\}$ over $\mathbb{C}$. Thus $(\mathfrak{m}_{S^c} I_S)_{(w_6; w_6)} = \{0\}$.
- **(4):** For every canonical $S_5$-conjugation orbit of weights in degrees $3$ and $4$, `verify.py` Check 5 certifies full column rank modulo $p = 1000003$ on integer rank-$2$ matrices, proving $(I_S)_3 = (I_S)_4 = \{0\}$ over $\mathbb{C}$. In degree $5$, for every canonical weight orbit, the upper bound $m - \operatorname{rank}_{\mathbb{F}_p}(E)$ matches the lower bound given by the $\mathbb{F}_p$-rank of our explicit integer polynomials in $I_S$ (20 generators in the $S_5$-orbit of weight $((2,1,1,1,0); (0,1,1,1,2))$ of GHIL eq. `(s1)` form, plus 7 generators in weight $((1,1,1,1,1); (1,1,1,1,1))$ consisting of 6 of eq. `(s1)` form and $Q_5$ from Lemma 4 below), proving exact dimensions over $\mathbb{C}$ summing to $27$. In degree $6$, for every canonical weight orbit other than $(w_6; w_6)$, the upper bound $m - \operatorname{rank}_{\mathbb{F}_p}(E)$ equals the $\mathbb{F}_p$-rank of the explicit products $\{x^i_j G : (i,j) \notin S, \, G \in (I_S)_5\} \subset (\mathfrak{m}_{S^c} I_S)_6$, certifying equality $(I_S)_{(rw; cw)} = (\mathfrak{m}_{S^c} I_S)_{(rw; cw)}$ over $\mathbb{C}$ (`verify.py` Check 5). Hence only the 5-element $S_5$-orbit of $(w_6; w_6)$ contributes to $(I_S / \mathfrak{m}_{S^c} I_S)_6$. $\square$

---

### Lemma 3 (Lower Bound $f \ge 4$ for $P_6$)

Let $A_0 = E_{1,2} + E_{3,4} \in \mathrm{Mat}_5(\mathbb{Z})$ (having $1$ in positions $(1,2)$ and $(3,4)$ and $0$ elsewhere) and $b_0 = c_0 = (1,1,1,1,1)^T \in \mathbb{Z}^5$. Then
$$P_6(A_0 - t b_0 c_0^T) = t^4 \in \mathbb{Z}[t].$$
Consequently, $f_{\min}(P_6) = 4$, and **every** presentation `(pexpr)` of $P_6$ has $f \ge 4$ factors.

*Proof.* Every off-diagonal entry of $A_0 - t b_0 c_0^T$ equals $-t$, except positions $(1,2)$ and $(3,4)$ which equal $1 - t$. Partition the 12 monomials in $P_6(X) = -\frac{1}{2} \sum_{\pi \in S_{\{2,3,4,5\}}} \operatorname{sgn}(\pi) \, x^1_{\pi(2)} x^{\pi(2)}_{\pi(4)} x^{\pi(4)}_1 x^1_{\pi(3)} x^{\pi(3)}_{\pi(5)} x^{\pi(5)}_1$ according to whether they contain $(1,2)$ and/or $(3,4)$:
1. **Both $(1,2)$ and $(3,4)$:** Up to the even swap of the two 3-cycles, $\pi(2) = 2$, $\pi(3) = 3$, $\pi(5) = 4$, forcing $\pi(4) = 5$. This is the unique transposition $\pi = (4\,5)$ ($\operatorname{sgn}(\pi) = -1$, coefficient $-\operatorname{sgn}(\pi) = +1$), contributing $+(1 - t)^2 (-t)^4 = t^4 - 2 t^5 + t^6$.
2. **$(1,2)$ only:** Fixing $\pi(2) = 2$ gives 6 distinct monomials (all permutations of $\{3,4,5\}$) whose total sign sum is $0$. Removing $\pi = (4\,5)$ (coefficient $+1$) leaves 5 monomials with coefficient sum $-1$, contributing $-(1 - t)(-t)^5 = t^5 - t^6$.
3. **$(3,4)$ only:** Fixing $(\pi(3), \pi(5)) = (3,4)$ leaves two choices for $(\pi(2), \pi(4)) \in \{(2,5), (5,2)\}$. The second is the 3-cycle $\pi = (2\,5\,4)$ ($\operatorname{sgn}(\pi) = +1$, coefficient $-1$), contributing $-(1 - t)(-t)^5 = t^5 - t^6$.
4. **Neither $(1,2)$ nor $(3,4)$:** Since all 12 coefficients of $P_6$ sum to $0$, the remaining 5 monomials have coefficient sum $-(1 - 1 - 1) = +1$, contributing $+(-t)^6 = t^6$.

Summing all four contributions gives $(t^4 - 2t^5 + t^6) + (t^5 - t^6) + (t^5 - t^6) + t^6 = t^4$ (also verified mechanically in `verify.py` Check 6). By Corollary 1.1(3), every presentation `(pexpr)` of $P_6$ has $f \ge 4$; GHIL's 6-term minor presentation achieves $f = 4$, so $f_{\min}(P_6) = 4$. $\square$

---

### Lemma 4 (The $A_5$-Alternating Five-Cycle Polynomial $Q_5$ and the Pole-Drop Identity)

Let $C_5 \subset S_5$ be the set of all $24$ five-cycles, which splits into two $12$-element $A_5$-conjugacy classes; define $\varepsilon(\sigma) = +1$ if $\sigma$ is $A_5$-conjugate to $(1\,2\,3\,4\,5)$ and $\varepsilon(\sigma) = -1$ otherwise. Set
$$Q_5(X) := \sum_{\sigma \in C_5} \varepsilon(\sigma) \prod_{i=1}^5 x^i_{\sigma(i)} \in \mathbb{Z}[S^c].$$
Then the following two exact polynomial identities hold in $\mathbb{Z}[\mathrm{Mat}_5]$:
1. **3-factor minor presentation of $-10 Q_5$:**
   $$-10 \, Q_5(X) = \sum_{\tau \in S_5} \operatorname{sgn}(\tau) \, M^{\tau(1)\tau(2)\tau(3)}_{\tau(1)\tau(4)\tau(5)}(X) \, x^{\tau(4)}_{\tau(2)} \, x^{\tau(5)}_{\tau(3)}. \tag{1}$$
2. **3-factor minor presentation of $R_6 := 2 P_6 - x^1_1 Q_5$:**
   $$R_6(X) := 2 P_6(X) - x^1_1 Q_5(X) = \sum_{\pi \in S_{\{2,3,4,5\}}} \operatorname{sgn}(\pi) \, M^{1,\pi(2),\pi(3)}_{1,\pi(4),\pi(5)}(X) \, M^{1,\pi(4)}_{1,\pi(3)}(X) \, x^{\pi(5)}_{\pi(2)}. \tag{2}$$

*Proof.* Both `(1)` and `(2)` are finite polynomial identities in $\mathbb{Z}[\mathrm{Mat}_5]$, verified term-by-term with exact integer arithmetic in `verify.py` Checks 2 and 3. (We also note an elementary 5-line direct proof that $Q_5 \in \mathbf{I}_5(\sigma_{2,5})$: expanding $Q_5(u_1 v_1^T + u_2 v_2^T)$ groups terms by $A \subset [5]$ taking summand $1$ and $B = \sigma(A)$; for every pair $(A, B)$ with $|A|=|B| \in \{0,\dots,5\}$ admitting a 5-cycle $\sigma$ with $\sigma(A)=B$, there is an explicit transposition in $S_5$ preserving the set $\{\sigma \in C_5 : \sigma(A)=B\}$ while reversing $\varepsilon(\sigma)$, forcing the coefficient to vanish.) $\square$

---

### Proof of Theorem 1 (Exact Redundancy Identity for All $q \ge 1$)

Fix any integer $q \ge 1$, let $X = \begin{pmatrix} A & B \\ C & D \end{pmatrix} \in \mathrm{Mat}_{5+q}(\mathbb{C})$ with $A \in \mathrm{Mat}_5$, $D \in \mathrm{Mat}_q$, and write $E_q := (6, \dots, 5+q)$. Using the ordered-minor notation of Lemma 1, define two homogeneous polynomials on $\mathrm{Mat}_{5+q}$ directly by boosting the 3-factor minor presentations `(1)` and `(2)` of Lemma 4:
$$(Q_5)_q(X) := -\frac{1}{10} \sum_{\tau \in S_5} \operatorname{sgn}(\tau) \, M^{\tau(1)\tau(2)\tau(3), E_q}_{\tau(1)\tau(4)\tau(5), E_q}(X) \, M^{\tau(4), E_q}_{\tau(2), E_q}(X) \, M^{\tau(5), E_q}_{\tau(3), E_q}(X) \in S^{5+3q}\mathrm{Mat}^*_{5+q},$$
$$(R_6)_q(X) := \sum_{\pi \in S_{\{2,3,4,5\}}} \operatorname{sgn}(\pi) \, M^{1,\pi(2),\pi(3), E_q}_{1,\pi(4),\pi(5), E_q}(X) \, M^{1,\pi(4), E_q}_{1,\pi(3), E_q}(X) \, M^{\pi(5), E_q}_{\pi(2), E_q}(X) \in S^{6+3q}\mathrm{Mat}^*_{5+q},$$
and set
$$H_q(X) := (R_6)_q(X) + x^1_1 \cdot (Q_5)_q(X) \in S^{6+3q}\mathrm{Mat}^*_{5+q}.$$

**Step 1: Membership of $(Q_5)_q$ and $H_q$ in $\mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$.**
- Every summand of $(Q_5)_q$ and $(R_6)_q$ contains a $(3+q) \times (3+q)$ minor of $X$, which vanishes identically on $\sigma_{2+q, 5+q}$. Hence $(Q_5)_q \in \mathbf{I}_{5+3q}(\sigma_{2+q, 5+q})$ and $H_q = (R_6)_q + x^1_1 (Q_5)_q \in \mathbf{I}_{6+3q}(\sigma_{2+q, 5+q})$.
- By Lemma 1 and Lemma 4, on the Zariski-dense open subset $U = \{\det D \ne 0\} \subset \mathrm{Mat}_{5+q}$:
  $$(Q_5)_q(X) = (\det D)^3 Q_5(A - B D^{-1} C),$$
  $$(R_6)_q(X) = (\det D)^3 R_6(A - B D^{-1} C) = (\det D)^3 \Big(2 P_6(A - B D^{-1} C) - \big(x^1_1 - (B D^{-1} C)_{11}\big) Q_5(A - B D^{-1} C)\Big).$$
  Adding $x^1_1 (Q_5)_q(X) = x^1_1 (\det D)^3 Q_5(A - B D^{-1} C)$ cancels the $x^1_1$ term identically:
  $$H_q(X) = (\det D)^3 \Big(2 P_6(A - B D^{-1} C) + (B D^{-1} C)_{11} Q_5(A - B D^{-1} C)\Big) \qquad (X \in U). \tag{3}$$
- Since neither $P_6$ nor $Q_5$ depends on any coordinate $x^i_i \in S$ ($1 \le i \le 5$), and none of $B, C, D$ involves $S$, the partial derivatives $\partial (Q_5)_q / \partial x^i_i$ and $\partial H_q / \partial x^i_i$ vanish identically on the dense open subset $U$, hence identically on $\mathrm{Mat}_{5+q}$. Thus $(Q_5)_q \in S^{5+3q}(L^S)^\perp$ and $H_q \in S^{6+3q}(L^S)^\perp$.
- By GHIL Proposition `jjens`(1), it follows that
  $$(Q_5)_q \in \mathbf{I}_{5+3q}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S)) \qquad \text{and} \qquad H_q \in \mathbf{I}_{6+3q}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S)).$$

**Step 2: Exact ideal-membership identity for $(P_6)_q^{(f)}$.**
Let $P_6$ be given any presentation `(pexpr)` with $f$ factors. By Lemma 3, $f \ge 4$. On $U = \{\det D \ne 0\}$, Corollary 1.1(1), equation `(3)`, and the adjugate identity $(\det D) D^{-1} = \operatorname{adj}(D)$ give:
$$\begin{aligned}
2 (P_6)_q^{(f)}(X) &= (\det D)^f \cdot 2 P_6(A - B D^{-1} C) \\
&= (\det D)^{f-3} \cdot (\det D)^3 \Big(2 P_6(A - B D^{-1} C) + (B D^{-1} C)_{11} Q_5(A - B D^{-1} C)\Big) \\
&\quad - (\det D)^{f-4} (B \operatorname{adj}(D) C)_{11} \cdot (\det D)^3 Q_5(A - B D^{-1} C) \\
&= (\det D)^{f-3} \cdot H_q(X) - (\det D)^{f-4} (B \operatorname{adj}(D) C)_{11} \cdot (Q_5)_q(X).
\end{aligned}$$
Both sides are polynomials in $\mathbb{C}[\mathrm{Mat}_{5+q}]$ (since $f \ge 4$, so $f - 3 \ge 1$ and $f - 4 \ge 0$) that agree on the Zariski-dense open set $U$; therefore this is an **exact polynomial identity** in $\mathbb{C}[\mathrm{Mat}_{5+q}]$ for every $q \ge 1$ and every $f \ge 4$.
At $q = 1$, this reads
$$2 (P_6)_1^{(f)}(X) = (x^6_6)^{f-3} H_1(X) - (x^6_6)^{f-4} x^1_6 x^6_1 \, (Q_5)_1(X),$$
which is additionally verified term-by-term in $\mathbb{Z}[\mathrm{Mat}_6]$ for $f = 4$ (`verify.py` Check 7: 480, 660, and 444 terms respectively), and at $q = 2$ on exact integer $7 \times 7$ matrices including singular $D$ (`verify.py` Check 8).

Since $\deg\big((\det D)^{f-3}\big) = (f-3)q \ge q \ge 1$ and $\deg\big((\det D)^{f-4} (B \operatorname{adj}(D) C)_{11}\big) = (f-4)q + (q + 1) = (f-3)q + 1 \ge 2$, both multipliers lie in $\mathfrak{m}_{\mathrm{Mat}_{5+q}}$. Thus
$$(P_6)_q^{(f)} \in \mathfrak{m}_{\mathrm{Mat}_{5+q}} \cdot \mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S)) \qquad \forall f \ge 4, \; \forall q \ge 1,$$
so $(P_6)_q^{(f)}$ is **not** a minimal generator of $\mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$ for any $q \ge 1$.

**Step 3: Ruling out every generating set of $\mathbf{I}(\mathbf{J}(\sigma_{2,5}, L^S))$.**
- **Weight-vector generating sets (verbatim `matrigidfinal.tex` line 1579):** Let $P^1, \dots, P^\mu \in I_S = \mathbf{I}(\sigma_{2,5}) \cap \operatorname{Sym}((L^S)^\perp)$ be any generating set of $I$ consisting of $T_E \times T_F$-weight vectors. By Lemma 2(1) and 2(3), the weight-$(w_6; w_6)$ component of $I / \mathfrak{m}_{\mathrm{Mat}_5} I \cong I_S / \mathfrak{m}_{S^c} I_S$ is 1-dimensional, spanned by $[P_6]$, and $(I_S)_{(w_6; w_6)} = \mathbb{C} \cdot P_6$. Hence at least one generator $P^m$ must be a nonzero scalar multiple of $P_6$. By Step 2, $P^m$ cannot be well presented (failing at every $q \ge 1$).
- **Arbitrary homogeneous generating sets in $I_S$ (even without the weight-vector restriction):** Suppose $P^1, \dots, P^\mu \in I_S$ is any homogeneous generating set of $I$. Because $\mathbf{I}_{\mathrm{prim}, 6} \ne \{0\}$, at least one degree-6 generator $P = P^m \in (I_S)_6$ has nonzero image in $(I_S / \mathfrak{m}_{S^c} I_S)_6$. By Lemma 2(4),
  $$P = \sum_{k=1}^5 c_k P_6^{(k)} + \sum_{(i,j) \notin S} x^i_j R^{(ij)}, \qquad R^{(ij)} \in (I_S)_5,$$
  with some $c_{k_0} \ne 0$. Since $(A, b, c) \mapsto A - t b c^T$ is $T_E \times T_F$-equivariant (giving $b_i$ row weight $e_i$ and $c_j$ column weight $e_j$), the weight-$(w_6^{(k_0)}; w_6^{(k_0)})$ component of $P(A - t b c^T)$ is $c_{k_0} P_6^{(k_0)}(A - t b c^T)$ (because the five $P_6^{(k)}$ have distinct weights and $(\mathfrak{m}_{S^c} I_S)_{(w_6^{(k_0)}; w_6^{(k_0)})} = \{0\}$ by Lemma 2(3) and $S_5$-symmetry). By Lemma 3, $\deg_t P_6^{(k_0)}(A - t b c^T) = 4$, so $\deg_t P(A - t b c^T) \ge 4$ and every presentation `(pexpr)` of $P$ has $f \ge 4$.
  Finally, every $R^{(ij)} \in (I_S)_5$ is a linear combination of the 27 explicit degree-5 basis elements from Lemma 2(4) (26 of eq. `(s1)` form with $f = 2$ factors, plus $Q_5$ with the explicit $f = 3$ presentation `(1)`), and hence admits a presentation as a sum of 3-factor products of minors each containing a $3 \times 3$ minor (multiplying the 2-factor terms by $1 = \Delta^{[5]}_{[5]}$ if desired; equivalently, since $\mathbf{I}(\sigma_{2,5})$ is generated by $3 \times 3$ minors, $R^{(ij)} = \sum q^J_I M^I_J$ with $\deg(q^J_I) = 2$ has $3$ factors per monomial). Boosting this 3-factor expression directly gives a polynomial $(R^{(ij)})_q^{(3)} \in \mathbf{I}_{5+3q}(\sigma_{2+q, 5+q})$ which by Lemma 1 equals $(\det D)^3 R^{(ij)}(A - B D^{-1} C)$ on $U$ and therefore avoids $S$, so $(R^{(ij)})_q^{(3)} \in \mathbf{I}_{5+3q}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$. Consequently, for every $f \ge 4$ and $q \ge 1$:
  $$(x^i_j R^{(ij)})_q^{(f)}(X) = (\det D)^{f-4} \cdot M^{i, E_q}_{j, E_q}(X) \cdot (R^{(ij)})_q^{(3)}(X) \in \mathfrak{m}_{\mathrm{Mat}_{5+q}} \cdot \mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$$
  since $\deg M^{i, E_q}_{j, E_q} = 1 + q \ge 2$ (both sides agree on $U$ by Lemma 1, hence identically in $\mathbb{C}[\mathrm{Mat}_{5+q}]$). By $S_5$-symmetry of Step 2, each $(P_6^{(k)})_q^{(f)}$ also lies in $\mathfrak{m}_{\mathrm{Mat}_{5+q}} \cdot \mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$. Summing yields $P_q^{(f)} \in \mathfrak{m}_{\mathrm{Mat}_{5+q}} \cdot \mathbf{I}(\mathbf{J}(\sigma_{2+q, 5+q}, L^S))$, completing the disproof of Conjecture `weneedconj`. $\square$

---

## 4. Conceptual Diagnosis & Remarks

1. **Mechanism of failure (Schur-complement pole drop across $S$):** In the full determinantal ideal $\mathbf{I}_6(\sigma_{2,5})$, the generator $2 P_6$ is congruent modulo $x^1_1 Q_5 \in (S) \cdot \mathbf{I}_5(\sigma_{2,5})$ to $R_6 = 2 P_6 - x^1_1 Q_5$, which drops the Young-diagram width (and Schur pole order) from $f_{\min}(P_6) = 4$ to $f_{\min}(R_6) = 3$. Inside $I_S = \mathbf{I}(\sigma_{2,5}) \cap \operatorname{Sym}((L^S)^\perp)$ at $(r, n) = (2, 5)$, subtracting $x^1_1 Q_5$ is forbidden because $x^1_1 \in S$; hence $P_6$ is trapped at $f_{\min} = 4$. Once boosted to $(2+q, 5+q)$, however, the eliminated diagonal entry $x^1_1$ is replaced inside $A - B D^{-1} C$ by $x^1_1 - (B D^{-1} C)_{11}$, whose Schur shift $(B D^{-1} C)_{11}$ involves only variables *outside* $S$. Thus the $x^1_1$-free polynomial $H_q = (R_6)_q + x^1_1 (Q_5)_q$ materializes in degree $6 + 3q$ and strictly generates $(P_6)_q$ together with $(Q_5)_q$.
2. **Why earlier $r = 1$ probes found no counterexample:** This mechanism requires a minimal generator $P \in (I_S)_d$ whose torus weight strictly dominates a lower-degree element $Q \in (I_S)_{d'}$ ($d' < d$) via an eliminated coordinate in $S$. For $r = 1$, $I_S$ is the toric ideal of the bipartite graph $G(S^c)$, minimally generated by chordless even cycles; a chordless cycle on $U \times V$ has no other edges of $S^c$ in $U \times V$, so no lower-degree element of $I_S$ has weight $\le \operatorname{wt}(P)$, and the pole-drop obstruction cannot occur.
3. **Minor erratum noted in GHIL Proposition 3.2.1:** Proposition 3.2.1 (`matrigidfinal.tex` line 1985) states that $\mathbf{J}(\sigma_{2,5}, L^{\mathrm{diag}_5})$ has "27 generators of degree 5 of the form `(s1)`". Our exact computation confirms the total count of $27$ minimal degree-$5$ generators ($20$ in the $S_5$-orbit of weight $((2,1,1,1,0); (0,1,1,1,2))$ and $7$ in weight $((1,1,1,1,1); (1,1,1,1,1))$), but shows that polynomials of the 2-factor form `(s1)` span only a $26$-dimensional subspace ($20 + 6$, all with $f_{\min} = 2$); the $27$th generator is $Q_5$ (with $f_{\min} = 3$), which is precisely the catalyst for the degree-6 pole drop of $P_6$.
