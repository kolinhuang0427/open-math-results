# Blind Audit Report: `bb-1305.1726-sigma3-smoothable-rank`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1305.1726v2` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1305.1726v2` (`rank_example.tex`, Weronika Buczyńska & Jarosław Buczyński, *Glasgow Math. J.* 57(2):401–413, 2015, `DOI:10.1017/S0017089514000378`):

1. **Standing conventions & definitions (`rank_example.tex` L88–123, L208–209, L242–255):**
   - Algebraically closed field $k$ of characteristic $0$ (L88).
   - Secant variety $\sigma_r(X) = \overline{\bigcup \{\langle R \rangle : R = \{x_1, \dots, x_r\},\, x_i \in X\}} \subset \mathbb{P}^N$ (L93–95), border rank $\underline{r}_X(p) = \min\{r : p \in \sigma_r(X)\}$ (L118).
   - Smoothable rank $sr_X(p)$ = minimal length of a smoothable finite subscheme $R \subset X$ with $p \in \langle R \rangle$ (L121–123); cactus rank $cr_X(p)$ = minimal length of any finite subscheme $R \subset X$ with $p \in \langle R \rangle$ (L208–209).
   - For smooth $X$, every point of $\sigma_2(X)$ has $sr_X(q) = cr_X(q) = \underline{r}_X(q) \le 2$ (L242–255).
2. **Exact Open Question (`rank_example.tex` §2.3, L332–340):**
   - *"Is there a universal bound on $sr_X(p)$ for points $p \in \sigma_3(X)$? That is, does there exist an integer $r$, such that for all $N$, all $X \subset \mathbb{P}^N$, and all $p \in \sigma_3(X)$, we have $sr_X(p) \le r$?"* (L332–336).
   - Follow-up remark (L339–340): *"In fact, we expect a negative answer to this question, but one may limit oneself for example to only smooth $X$, or even only to $X$ which is a homogeneous space, to obtain a sensible bound."*
3. **Exact Resolution & Scope Honesty:**
   - `PROOF.md` unconditionally answers Question (L332–336) in the **negative** AND refutes the smooth-$X$ restriction simultaneously: for every $m \ge 1$, it constructs a smooth, irreducible, nondegenerate projective rational curve $X \cong \mathbb{P}^1 \subset \mathbb{P}^{3m+2}$ and a point $p \in \sigma_3(X)$ with $m + 1 \le cr_X(p) = sr_X(p) \le 3m + 3$ (and $\underline{r}_X(p) = 3$ for $m \ge 2$).
   - `TARGET.md` L35 honestly notes that the embedding is not $\mathrm{SL}_2(k)$-equivariant, so the equivariantly embedded homogeneous-space remark is not addressed.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| Theorem & §1 (`L1–30`) | $D = 4m+2$, $U = k[S,T]_D$, $\Phi_j(F) = [u^j](F(u,1)+F(1+u,1)+F(-1+u,1))$, $W = \bigcap_{j=0}^{m-1} \ker(\Phi_j)$ | **PASS.** Since $\operatorname{char} k = 0$, $0, 1, -1$ are pairwise distinct, and $\Phi_j \in U^*$ are well-defined linear functionals. |
| Step 1 (`L35–49`) | Linear independence of $\Phi_0, \dots, \Phi_m$; $\dim W = 3m+3$; $p = [\Phi_m|_W]$ well-defined | **PASS.** $F_i(S,T) = S^i(S^2-T^2)^{m+1}T^{2m-i} \in U$ has nonnegative exponents ($2m - i \ge m \ge 1$) and degree $D$. At $a = \pm 1$, $u^{m+1} \mid F_i(a+u, 1)$; at $a = 0$, $F_i(u, 1) = u^i(u^2-1)^{m+1}$ gives $\Phi_j(F_i) = 0$ ($j < i$) and $\Phi_i(F_i) = (-1)^{m+1} \neq 0$. Hence $\Phi_0, \dots, \Phi_m$ are linearly independent, $\dim W = (4m+3) - m = 3m+3$, and $\Phi_m|_W \neq 0$. *(Minor non-blocking typo at `L46`: with row index $j$ and column index $i$, the matrix $(\Phi_j(F_i))_{0 \le j, i \le m}$ has zeros for $j < i$, so it is **lower-triangular**, not upper-triangular.)* |
| Step 2 (`L52–77`) | $\pi : \mathbb{P}^1 \hookrightarrow \mathbb{P}(W^*)$ is a closed immersion onto a smooth, irreducible, nondegenerate curve $X$ of degree $D$ | **PASS.** Surjectivity of $\rho_Z : W \to H^0(Z, \mathcal{O}_Z(D))$ for every length-$2$ subscheme $Z \subset \mathbb{P}^1$ implies base-point freeness and separation of points ($Z = \{x, y\}$) and tangent vectors ($Z = 2[x]$), hence $\pi$ is a closed immersion (Hartshorne II.7.3). For any length-$2$ divisor $Q_Z \in k[S,T]_2$, $r_Z$ is surjective with kernel $Q_Z \cdot k[S,T]_{D-2}$ ($D - 2 = 4m > -2$). Since $|\operatorname{supp}(Z)| \le 2 < 3$, some $a \in \{0, 1, -1\}$ has $[a:1] \notin \operatorname{supp}(Z)$ (including when $[1:0] \in \operatorname{supp}(Z)$), so $Q_Z(a, 1) \neq 0$. For $0 \le r \le m-1$, $F = Q_Z (S-bT)^m(S-cT)^m(S-aT)^r T^{2m-r} \in \ker(r_Z)$ has degree $D$, $\Phi_j(F) = 0$ ($j < r$), and $\Phi_r(F) = Q_Z(a,1)(a-b)^m(a-c)^m \neq 0$, proving $\Theta$ (and hence $\rho_Z$) is surjective. Injectivity of $W \hookrightarrow U$ implies nondegeneracy since $k$ is infinite. |
| Step 3 (`L80–93`) | $p \in \sigma_3(X)$ | **PASS.** Exact polynomial identity $F(s,1) + F(1+s,1) + F(-1+s,1) = \sum_{j=0}^D \Phi_j(F) s^j$ restricted to $W$ gives $\gamma(s) = \sum_{j=m}^D s^{j-m} \Phi_j|_W$ with $\gamma(0) = \Phi_m|_W \neq 0$ and $\gamma(s) = s^{-m}(\mathrm{ev}_{(s,1)} + \mathrm{ev}_{(1+s,1)} + \mathrm{ev}_{(-1+s,1)})|_W$ for $s \neq 0$. On the nonempty Zariski-open $U_0 = \mathbb{A}^1_k \setminus \{s \neq 0 : \gamma(s) = 0\}$, $\bar{\gamma} : U_0 \to \mathbb{P}(W^*)$ is a regular morphism sending $U_0 \setminus \{0\}$ into $\sigma_3(X)$ (three distinct points $x_1(s), x_2(s), x_3(s) \in X$). Since $\sigma_3(X)$ is Zariski-closed and $U_0$ is irreducible, $p = \bar{\gamma}(0) \in \sigma_3(X)$. |
| Step 4 (`L96–122`) | $cr_X(p) \ge m + 1$ (hence $sr_X(p) \ge m + 1$) | **PASS.** Every closed subscheme $R = \pi(\widetilde{R}) \subset X$ of length $1 \le r \le m$ corresponds to an effective Cartier divisor $\widetilde{R} = V(Q)$ with $Q \in k[S,T]_r \setminus \{0\}$, and a hyperplane $H_F$ ($F \in W \setminus \{0\}$) contains $R$ iff $Q \mid F$ in $k[S,T]$. Writing $Q = S^{k_0} \widetilde{Q}$ ($0 \le k_0 \le r \le m$, $S \nmid \widetilde{Q}$, so $\widetilde{Q}(0, 1) \neq 0$ even when $T \mid Q$), $F = Q \cdot S^{m - k_0} (S^2 - T^2)^{m+1} T^{m - r + k_0}$ has nonnegative exponents, total degree $D$, $Q \mid F$, $\Phi_0(F) = \dots = \Phi_{m-1}(F) = 0$ (so $F \in W$), and $\Phi_m(F) = (-1)^{m+1} \widetilde{Q}(0, 1) \neq 0$. Hence $R \subset H_F$ (so $\langle R \rangle \subseteq H_F$) while $p \notin H_F$, proving $p \notin \langle R \rangle$. |
| Step 5 & Remark (`L125–133`) | $cr_X(p) = sr_X(p) \le 3m+3$; $\underline{r}_X(p) = 3$ ($m \ge 2$); arbitrary char remark | **PASS.** On $X \cong \mathbb{P}^1$, $\operatorname{Hilb}^r(\mathbb{P}^1) \cong \mathbb{P}^r$ is irreducible with dense smooth locus, so every finite subscheme is smoothable and $sr_X = cr_X$. For $Q_0 = S^{m+1}(S^2-T^2)^{m+1}$ (degree $3m+3$), every $F \in W$ with $Q_0 \mid F$ has $\Phi_m(F) = 0$, so $p \in \langle R_0 \rangle$ and $sr_X(p) \le 3m+3$. For $m \ge 2$, smoothness of $X$ implies $sr_X(q) \le 2$ on $\sigma_2(X)$, hence $p \notin \sigma_2(X)$ and $\underline{r}_X(p) = 3$. Because no factorials/integer divisions are used, the characteristic remark (`L133`) also holds verbatim. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_bb1305.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`/`Fraction`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- Verified for every $m \in \{1, 2, 3, 4, 5\}$ ($D = 6 \dots 22$, $\dim W = 6 \dots 18$, $\mathbb{P}^5 \dots \mathbb{P}^{17}$):
  - **Step 1:** Exact matrix $(\Phi_j(F_i))$, full rank $m+1$ over $\mathbb{Q}$, $\dim W = 3m+3$, $\Phi_m|_W \neq 0$.
  - **Step 2:** Exact rank $m$ of $(\Phi_0, \dots, \Phi_{m-1})|_{\ker(r_Z)}$ (equivalent to full surjectivity of $\Theta$) AND the explicit witness `L67` across 15 diverse length-2 divisors $Z$ covering finite pairs, pairs with $\infty = [1:0]$, double points (including $2[\infty]$), and irreducible quadratics ($S^2+T^2$, $S^2+ST+T^2$, $S^2-2T^2$).
  - **Step 3:** Exact polynomial identity on the entire nullspace basis of $W$ at $D + 1$ points.
  - **Step 4:** Exact witness `L105` ($Q \mid F$, $F \in W$, $\Phi_m(F) = (-1)^{m+1}\widetilde{Q}(0,1) \neq 0$) across all $r = 1 \dots m$ for pure powers ($S^r, T^r, (S\pm T)^r$), mixed divisors, and irreducible quadratics.
  - **Step 5:** $\Phi_m \equiv 0$ on all of $Q_0 \cdot k[S,T]_{D-(3m+3)}$.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/bb-1305.1726-sigma3-smoothable-rank/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` for $m = 1 \dots 6$ (pure stdlib `Fraction`, zero floats).

---

## 5. Verdict

**Verdict: PASS.** The proof is complete, self-contained, elementary, and unconditionally settles Buczyńska–Buczyński (`arXiv:1305.1726v2` §2.3 Question) in the negative, even for smooth, irreducible, nondegenerate projective curves. *(Single non-blocking typo: `L46` "upper-triangular" should read "lower-triangular" for $(\Phi_j(F_i))_{0 \le j, i \le m}$.)*
