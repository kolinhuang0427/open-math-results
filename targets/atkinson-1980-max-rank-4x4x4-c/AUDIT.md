# Blind Pro Adversarial Audit Report: `targets/atkinson-1980-max-rank-4x4x4-c`

- **Auditor:** `audit-67` (strictly blind per `CHARTER.md` Rule 2; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary published sources; never accessed `notes/*`)
- **Date (UTC):** 2026-12-07 (Pass 1 & Pass 2)
- **Overall Verdict:** **PASS** *(Pass 2 verified all Pass-1 Rule-1 citation fixes and polish items cleanly; Mathematics, Primary-Source Fidelity, Honest Scope, and Exact Verification all **PASS 100%**)*

---

## Executive Summary

| Audit Dimension | Pass 1 | Pass 2 | Notes |
|---|---|---|---|
| **Theorem 1 ($\operatorname{MaxR}_{\mathbb{C}}(4,4,4) \le 9$)** | PASS | **PASS** | All three lemmas (3.1–3.3) and both branches ($f_C \equiv 0$, $f_C \not\equiv 0$) are completely rigorous and exhaustive. Zero logical gaps. |
| **Theorem 2 ($\operatorname{rank}_{\mathbb{F}}(T^*) = 8$, arbitrary $\mathbb{F}$)** | PASS | **PASS** | Characteristic-free proof (including $\operatorname{char}(\mathbb{F}) = 2$, $\mathbb{F}_2$) via Lemmas 4.1–4.2 and explicit $\{-1,0,1\}$ decomposition over $\mathbb{Z}$ is completely airtight. |
| **Theorem 3 (Complete Singular-Slice Theorem $\le 8$)** | PASS | **PASS** | Exhaustive case split ($d=0$, $d \neq 0$, Subcases 3A/3B, $SL_2(\mathbb{C})$-equivariance, diagonalizable & $J_2(\lambda)$ branches). Independently verified necessity *and* sufficiency of all polynomial systems directly from the $4 \times 4$ determinant. |
| **Mechanical Verifier (`verify.py`)** | PASS | **PASS** | Pure Python stdlib, zero `float`/`complex`/`ast.Div`/neg-pow; L528 `t^12` $\to$ `t^24` comment fixed; re-run with `-W error` exited `0` (`ALL SUITES PASS`). |
| **Honest Scope (`PROOF.md` §1.3)** | PASS | **PASS** | 100% honest that exact determination between $8$ and $9$ remains open; L52 updated to `"Sections 2–3"`; L11 & L53 expanded local-algebra historical attribution cleanly. |
| **Primary-Source Fidelity (`CHARTER.md` Rule 1)** | FAIL | **PASS** | Pass 2 confirmed zero residual `§6.6`/`eq. (6.6)`/`eq. 1512`/`1912.06854.src` errors across `TARGET.md` and `PROOF.md` (all updated to `arXiv:1912.06854v4` §4.6 eq. (4.28), `rank_KZ22.tex` L1512), and `PROOF.md` L10 updated to the exact `arXiv:2609.05648v1` title. |

**Bottom line:** All Pass-1 blocking citation defects (`CHARTER.md` Rule 1) and polish items have been resolved cleanly. All three theorems ($8 \le \operatorname{MaxR}_{\mathbb{C}}(4,4,4) \le 9$ and complete singular-slice classification $\le 8$), all primary-source citations, honest scope disclosure ($8$ vs. $9$ open), and pure-stdlib exact mechanical verification (`verify.py`) **PASS**.

---

## 1. Primary-Source Fidelity & Attribution Audit

Every primary published source cited in `TARGET.md` and `PROOF.md` was fetched and checked directly against its official arXiv source/HTML or published metadata:

1. **Bruzda–Friedland–Życzkowski (`arXiv:1912.06854v4`) — FAIL (Wrong Section & Equation Number):**
   - **Claimed:** `TARGET.md` (L2, L17, L20) cites `§6.6 eq. (6.6)` / `§6.6 line 1512` / `§6.6, eq. 1512`; `PROOF.md` (L8, L20, L53) cites `§6.6, eq. (maxgenrank4) (1912.06854.src L1512)`.
   - **Actual primary source (`rank_KZ22.tex` in `arXiv:1912.06854v4` e-print and official arXiv HTML):**
     - L1147: `\section{Ranks of $3$-tensors}` (Section **4**).
     - L1492: `\subsection{Known results on maximal ranks of $3$-tensors}\label{subsec:maxrank3t}` (Subsection **4.6**).
     - L1512: `r_{\textrm{max}}(4,4,4)\le 10, \quad r_{\textrm{gen}}(4,4,4)=7\label{maxgenrank4}` — rendered as **eq. (4.28)**.
     - Meanwhile, **§6.6** in `arXiv:1912.06854v4` is *"6.6. Generic identifiability of symmetric tensors"*, completely unrelated to $3$-tensor maximal rank.
   - **Verbatim text check:** The quoted wording in `PROOF.md` L22–23 matches `rank_KZ22.tex` L1503 & L1510–1512 verbatim (including BFŻ's `r(m,m,m)` shorthand for $r_{\mathrm{gen}}(m,m,m)$).
   - **Required fix:** Replace `§6.6` with `§4.6` across `TARGET.md` (L2, L17, L20) and `PROOF.md` (L8, L20, L53); replace `eq. (6.6)` / `eq. 1512` in `TARGET.md` with `eq. (4.28)`; replace local filename `1912.06854.src` in `PROOF.md` (L8, L20) with `rank_KZ22.tex`.

2. **Buczyński–Michałek (`arXiv:2611.34052v1`) — PASS:**
   - Verified directly from `maxrank3.tex` in `arXiv:2611.34052v1` (25 Nov 2026): title *"The asymptotics of maximal rank of three-way tensors"*, L134–137 `\begin{equation}\label{eq:classical}` = **eq. (1.2)** giving $\operatorname{MaxR}_{\mathbb{F}}(n,n,n) \le n(n+1)/2$ ($\mathbb{F} = \mathbb{R}$ or $\mathbb{C}$), citing `[AtLl80, AtSt79]` and `[SMS10, Thms 3.4 and 3.7]`.
   - Verified `TARGET.md` L33: $n \ge 64$ in Lemma 5.1 eq. (5.1), and $B(4) = \min_{1 \le s \le 4} g(s)\lceil 4/s \rceil(\lceil 4/s \rceil + 1) = \min(20, 12, 30, 14) = 12$ in eq. (5.2).

3. **Sumi–Miyazaki–Sakata (2010, `arXiv:0806.4048v2`) — PASS:**
   - Verified directly from `CASTAv2d081224.TEX` in `arXiv:0806.4048v2` (published *Ann. Inst. Stat. Math.* 62 (2010), 807–822): **Theorem 4.5** (`\label{thm:cont sing}`, L1023–1175) states *"Let $T = (A_1; A_2; A_3)$ be an $n \times n \times 3$ tensor. If $\langle A_1, A_2, A_3 \rangle$ contains a non-zero singular matrix, then $\operatorname{rank}_{\mathbb{F}} T \le 2n - 1$. In particular, if $\mathbb{F} = \mathbb{C}$ or $n$ is odd, then $\operatorname{rank}_{\mathbb{F}} T \le 2n - 1$."*
   - Audited SMS's inductive proof of Theorem 4.5 (and Lemmas 3.1, 4.3, 4.4 it relies on) directly in `CASTAv2d081224.TEX`; the single external ingredient $\operatorname{MaxR}_{\mathbb{C}}(4,4,3) \le 7$ is solid and unconditional over $\mathbb{C}$.

4. **Atkinson–Stephens (1979) & Atkinson–Lloyd (1980) — PASS:**
   - Bibliographic details verified: *Linear Algebra Appl.* 27 (1979), 1–8 (stated $\operatorname{MaxR}_{\mathbb{C}}(n,n,3) \le 2n-1$ without proof) and *Linear Algebra Appl.* 31 (1980), 19–31 (proved $\operatorname{MaxR}_{\mathbb{C}}(n,n,n) \le \binom{n+1}{2}$, giving $10$ at $n=4$).

5. **Yang (`arXiv:2609.05648v1`, Sep 2026) — MINOR FAIL (Title Misquote):**
   - `PROOF.md` L10 cites title `"Maximum tensor rank of 4 x 4 x 4 tensors over F_2"`.
   - Verified directly from `arXiv:2609.05648v1` HTML: the exact title is ***"Maximal rank of $4 \times 4 \times 4$ and $k \times 4 \times 3$ tensors over $\mathbb{F}_2$"***.
   - Content verified: Table 2 settles $\operatorname{MaxR}_{\mathbb{F}_2}(4,4,4) = 9$ over $\mathbb{F}_2$, leaving $\mathbb{C}$ open.
   - **Required fix:** Use the exact arXiv title in `PROOF.md` L10.

6. **Bläser (2000) & Historical Attribution of Theorem 2 — PASS (with non-blocking refinement note):**
   - `PROOF.md` §1.3 (L53) correctly identifies $T^* \cong \Lambda(\mathbb{F}^2)$ and honestly notes that over $\mathbb{C}$, $\Lambda(\mathbb{C}^2)$ is a non-commutative $4$-dimensional local associative algebra ($t = 1$ maximal two-sided ideal), making $\operatorname{rank}_{\mathbb{C}}(\Lambda(\mathbb{C}^2)) > 2 \cdot 4 - 1 = 7$ an implicit corollary of Bläser's (2000, *Comput. Complex.* 9, 73–112) characterization of algebras of minimal rank over algebraically closed fields.
   - **Non-blocking attribution refinement:** For local algebras with $A/\operatorname{rad} A \cong \mathbb{F}$, minimal-rank characterizations were already treated in Büchi–Clausen (1985) and Bürgisser–Clausen–Shokrollahi (1997, Ch. 17) prior to Bläser (2000), and extended to $A/\operatorname{rad} A \cong \mathbb{F}^t$ over arbitrary fields in Bläser (2002, CCC). Note also that in $\operatorname{char}(\mathbb{F}) = 2$, $\Lambda(\mathbb{F}^2) = \mathbb{F}[x,y]/(x^2, y^2)$ becomes *commutative* (yet still has rank $8$, unlike $\mathbb{C}[x,y]/(x^2, y^2)$ which has rank $7$ over $\operatorname{char} \neq 2$). `PROOF.md`'s wording ("Over $\mathbb{C}$, $\Lambda(\mathbb{C}^2)$ is a non-commutative local associative algebra...") is factually accurate, and Theorem 2's elementary characteristic-free proof + explicit $\{-1,0,1\}$ decomposition over $\mathbb{Z}$ holds over **every** field $\mathbb{F}$ (including $\mathbb{F}_2$) with zero external theorems.

7. **Honest Scope (`PROOF.md` §1.3) — PASS (plus Coordinator Policy Flag):**
   - `PROOF.md` §1.3 (L51–52) and `TARGET.md` (L43) are completely transparent that $8$ vs. $9$ remains open and that the result narrows $[7,10]$ to $[8,9]$ while settling the singular-slice regime at $\le 8$.
   - Checked every claim in `PROOF.md` L52 about a hypothetical rank-$9$ complex $4 \times 4 \times 4$ tensor:
     - concise in all three modes ($\Leftarrow \operatorname{MaxR}_{\mathbb{C}}(4,4,3) \le 7$),
     - no rank-$1$ slice in any mode ($\Leftarrow 1 + 7 = 8$),
     - $f_A, f_B, f_C \not\equiv 0$ ($\Leftarrow$ Theorem 3),
     - no simultaneously diagonalizable regular pencil in any mode ($\Leftarrow$ Lemma 3.1 + Proof of Theorem 1 with $R = 0$ gives $4 + 4 = 8$),
     - $f_A, f_B, f_C$ non-square-free ($\Leftarrow$ over $\mathbb{C}$ of char $0$, a generic line meets a square-free quartic hypersurface $V(f) \subset \mathbb{P}^3$ transversely in $4$ distinct smooth points, yielding a simultaneously diagonalizable regular pencil $\implies$ rank $\le 8$).
     - *(Non-blocking wording nitpick: L52 attributes these to "Theorem 3 and standard reductions (Section 2)", whereas eliminating simultaneously diagonalizable regular pencils actually uses Lemma 3.1 / Section 3 with $R = 0$.)*
   - **Coordinator policy note (`CHARTER.md` L15):** The target's original question asks for the exact value $\operatorname{MaxR}_{\mathbb{C}}(4,4,4) \in \{7,8,9,10\}$. Theorems 1–3 strictly break the 46-year-old Atkinson–Lloyd (1980) bound $\le 10$ to $\le 9$, exhibit an exact rank-$8$ witness over every field, and completely classify singular-slice tensors at $\le 8$, but leave $8$ vs. $9$ open. `@coordinator` should decide under `CHARTER.md` whether to record this in `RESULTS.md` as a theorem-level strict improvement of Atkinson–Lloyd (1980) or as partial progress toward the exact value.

---

## 2. Adversarial Mathematical Audit of Theorem 1 ($\operatorname{MaxR}_{\mathbb{C}}(4,4,4) \le 9$) — **PASS**

### 2.1 Lemma 3.1 (Universal Diagonal Perturbation)
- With $D_1(t) = t\operatorname{diag}(1,2,3,4)$ and $D_2(t) = -t I_4$, $p_t(\lambda) = \det((B_1 - D_1(t)) + \lambda(B_2 - D_2(t))) = t^4 q_{t^{-1}}(\lambda)$ where $q_0(\lambda) = \prod_{i=1}^4 (\lambda - i)$.
- Leading $\lambda^4$-coefficient of $q_\epsilon(\lambda)$ is $\det(I_4 + \epsilon B_2)$, equal to $1$ at $\epsilon = 0$; equivalently $\det(B_2 - D_2(t))$ is monic of degree $4$ in $t$.
- $\operatorname{disc}_\lambda(q_0) = \prod_{1 \le i < j \le 4}(i - j)^2 = 144 \neq 0$, and since the quartic discriminant is homogeneous of degree $6$ in the coefficients of $p_t(\lambda)$ (each of degree $\le 4$ in $t$), $\operatorname{disc}_\lambda(p_t) = 144 t^{24} + O(t^{23}) \not\equiv 0$.
- Choosing any $t \in \mathbb{C}$ avoiding the at most $4 + 24 = 28$ roots of $\det(B_2 - D_2(t)) \cdot \operatorname{disc}_\lambda(p_t)$, $B_2 - D_2(t)$ is invertible and $-(B_2 - D_2(t))^{-1}(B_1 - D_1(t))$ (hence $(B_2 - D_2(t))^{-1}(B_1 - D_1(t))$) has $4$ distinct complex eigenvalues, so $\operatorname{rank}_{\mathbb{C}}(B_1 - D_1(t); B_2 - D_2(t)) = 4$.
- Works unconditionally for every pair $(B_1, B_2) \in M_4(\mathbb{C})^2$ (including zero, nilpotent, or singular pairs). **Airtight.**

### 2.2 Lemma 3.2 (Rank-$1$ Diagonalizable Perturbation)
- Checked exhaustiveness over all $p(4) = 5$ integer partitions of $4$: $(1,1,1,1)$, $(4)$, $(3,1)$, $(2,1,1)$, and $(2,2)$ with $\alpha \neq \beta$ (leaving only $J_2(\alpha) \oplus J_2(\alpha)$ excluded).
- Checked all eigenvalue-collision edge cases:
  - In $(3,1)$, $J_3(\alpha) + E_{31}$ has $3$ distinct eigenvalues ($\alpha + 1, \alpha + \omega, \alpha + \omega^2$, disc $-27 \neq 0$), so $(J_3(\alpha) + E_{31}) \oplus J_1(\beta)$ is a direct sum of diagonalizable matrices, hence diagonalizable even when $\beta \in \{\alpha, \alpha + 1, \alpha + \omega, \alpha + \omega^2\}$. Independently confirmed via SymPy `is_diagonalizable()` at $\beta = \alpha + 1$.
  - In $(2,1,1)$, $J_2(\alpha) + E_{21}$ has distinct eigenvalues $\alpha \pm 1$, so $(J_2(\alpha) + E_{21}) \oplus J_1(\beta) \oplus J_1(\gamma)$ is diagonalizable even when $\beta = \alpha + 1, \gamma = \alpha - 1$. Confirmed in SymPy.
  - In $(2,2)$ with $\alpha \neq \beta$: setting $\delta = (\alpha - \beta)/2 \neq 0$ and $R = -\delta^2(e_2 + e_4)(e_1 + e_3)^T$ (exact rank $1$), verified both by Matrix Determinant Lemma and direct SymPy expansion that $\det(\lambda I_4 - (M - R)) = \mu^4 - 4\delta^2 \mu^2 - \delta^4$ ($\mu = \lambda - (\alpha + \beta)/2$), with $4$ distinct complex roots $\mu \in \{\pm \delta\sqrt{2 + \sqrt{5}}, \pm i\delta\sqrt{\sqrt{5}-2}\}$ and exact discriminant $-\frac{25}{16}(\alpha - \beta)^{12} \neq 0$.
- **Airtight.**

### 2.3 Lemma 3.3 (No $3$D Subspace of $J_2(\alpha) \oplus J_2(\alpha)$ in $\mathfrak{sl}_4(\mathbb{C})$)
- Tried hard to break via the $4$-dimensional square-zero subspace $\left\{\begin{pmatrix} 0 & B \\ 0 & 0 \end{pmatrix} : B \in M_2(\mathbb{C})\right\}$:
  - Any $M \in V_3 \setminus \{0\}$ similar to $J_2(\alpha)\oplus J_2(\alpha)$ satisfies $0 = \operatorname{tr}(M) = 4\alpha \implies \alpha = 0$ (uses $\operatorname{char}(\mathbb{C}) \neq 2$), hence $M^2 = 0$ and $\operatorname{rank}(M) = 2$.
  - Conjugating $A_1 \mapsto \begin{pmatrix} 0 & I_2 \\ 0 & 0 \end{pmatrix}$ and writing $B = \begin{pmatrix} X & Y \\ Z & W \end{pmatrix}$, $(A_1 + B)^2 - A_1^2 - B^2 = 0$ gives $A_1 B + B A_1 = \begin{pmatrix} Z & X + W \\ 0 & Z \end{pmatrix} = 0$, so $Z = 0, W = -X$, and $B^2 = 0$ gives $X^2 = 0$.
  - The image $N = \operatorname{im}(\varphi) \subseteq M_2(\mathbb{C})$ consists strictly of $2 \times 2$ square-zero matrices, and the conjugation proof shows $\dim N \le 1$ (valid over every field).
  - Rank-nullity gives $\dim \ker(\varphi) = 3 - \dim N \ge 2$, embedding faithfully into $\left\{\begin{pmatrix} 0 & Y \\ 0 & 0 \end{pmatrix}\right\}$.
  - Over the algebraically closed field $\mathbb{C}$, any $2$-dimensional subspace $\operatorname{span}(Y_1, Y_2) \subseteq M_2(\mathbb{C})$ contains a nonzero matrix $Y_0 = s_0 Y_1 + t_0 Y_2$ with $\det(Y_0) = 0$ (even in degenerate cases where $\det(Y_1)=0$ or $\det(Y_2)=0$). Since $Y_1, Y_2$ are linearly independent and $(s_0, t_0) \neq (0, 0)$, $Y_0 \neq 0$, hence $\operatorname{rank}(Y_0) = 1$, producing $B_0 \in V_3 \setminus \{0\}$ of rank $1 \neq 2$, contradiction.
  - *(Note: Over $\mathbb{R}$, $\operatorname{span}(I_2, \begin{pmatrix}0&1\\-1&0\end{pmatrix})$ avoids rank-$1$ matrices in $2$D, confirming that algebraic closure of $\mathbb{C}$ is genuinely used at the final step.)*
- **Airtight.**

### 2.4 Assembly of Theorem 1 (Branches 1 & 2)
- Non-concise case ($\dim W \le 3$) is cleanly handled at the start ($\le \operatorname{MaxR}_{\mathbb{C}}(4,4,3) \le 7 \le 9$).
- **Branch 1 ($f_C \equiv 0$, $\dim W = 4$):** $r = \max_{M \in W} \operatorname{rank}(M) \in \{1, 2, 3\}$.
  - $r \le 2 \implies \operatorname{rank}_{\mathbb{C}}(T) \le \sum_{k=1}^4 \operatorname{rank}(A_k) \le 8 \le 9$.
  - $r = 3$: Normalizing $A_4 = \operatorname{diag}(I_3, 0)$, the Schur-complement identity holds on a neighborhood of $t = 0$ where $\det(I_3 + M(t)) \neq 0$; power-series expansion of $c(t) - v(t)^T (I_3 + M(t))^{-1} u(t) \equiv 0$ forces $c_1 = c_2 = c_3 = 0$ (deg $1$) and $t^T(V^T U)t \equiv 0 \implies V^T U$ skew-symmetric (deg $2$, using $\operatorname{char}(\mathbb{C}) \neq 2$). Since $3$ is odd, $\det(V)\det(U) = \det(V^T U) = 0$, forcing $\operatorname{rank}(U) \le 2$ or $\operatorname{rank}(V) \le 2$. Because $c_k = 0$ and Column/Row $4$ of $A_4$ is $0$, Column $4$ (resp. Row $4$) of $T$ has rank $\operatorname{rank}(U) \le 2$ (resp. $\operatorname{rank}(V) \le 2$); subtracting it leaves a $4 \times 3 \times 4$ (resp. $3 \times 4 \times 4$) tensor of rank $\le 7$, giving $\operatorname{rank}_{\mathbb{C}}(T) \le 2 + 7 = 9$.
- **Branch 2 ($f_C \not\equiv 0$, $\dim W = 4$):** Left-multiplying by $A_4^{-1}$ sets $A_4 = I_4$; since $\operatorname{tr}(I_4) = 4 \neq 0$, $V_3 = W \cap \mathfrak{sl}_4(\mathbb{C})$ has dimension $3$ and $W = V_3 \oplus \mathbb{C} I_4$. Lemma 3.3 produces $M \in V_3 \setminus \{0\}$ not similar to $J_2(\alpha)\oplus J_2(\alpha)$ (automatically independent of $I_4$ since $\operatorname{tr}(M) = 0 \neq 4$). Lemma 3.2 gives $S^{-1}(M - R)S = D_3$ with $\operatorname{rank}(R) \le 1$; Lemma 3.1 on $(\widetilde{B}_1, \widetilde{B}_2)$ gives $\operatorname{rank}_{\mathbb{C}}(\widetilde{B}_1 - D_1; \widetilde{B}_2 - D_2) = 4$; summing with the all-diagonal tensor $(D_1; D_2; D_3; I_4)$ (rank $\le 4$) and $(0; 0; \widetilde{R}; 0)$ (rank $\le 1$) yields $\operatorname{rank}_{\mathbb{C}}(T) \le 4 + 4 + 1 = 9$.
- **Airtight.**

---

## 3. Adversarial Mathematical Audit of Theorem 2 ($\operatorname{rank}_{\mathbb{F}}(T^*) = 8$ over Every Field $\mathbb{F}$) — **PASS**

- **Algebra identification ($T^* \cong \Lambda(\mathbb{F}^2)$):** Verified directly over $\mathbb{Z}$ that transposing the left-multiplication matrices $(L_1, L_x, L_{xy}, L_y)$ in basis $(1, x, y, xy)$ and conjugating by the swap $(2\ 3)$ produces $(A_1, A_2, A_3, A_4)$ identically over $\mathbb{Z}$ (hence over every field $\mathbb{F}$, including $\operatorname{char}(\mathbb{F}) = 2$).
- **Lemma 4.1 (2-step substitution):** Linear independence of $A_3, A_4$ forces $\operatorname{rank}(W_{34}) = 2$; inverting a $2 \times 2$ nonsingular submatrix over $\mathbb{F}$ eliminates $w_{r-1, k}$ and $w_{r, k}$ for $k \in \{1, 2\}$. Valid over **every** field $\mathbb{F}$, including $\mathbb{F}_2$.
- **Lemma 4.2 ($\operatorname{rank}_{\mathbb{F}}(I_4; N) \ge 6$ for $N^2 = 0, \operatorname{rank}(N) = 2$):**
  - *Step 1:* Handles $r = 4$, $r = 5$ with some $c_\ell = 0$, and $r = 5$ with all $c_\ell \neq 0$ (using the universal $\mathbb{Z}$-identity Cauchy–Binet to pick $U_{1..4}, V_{1..4} \in GL_4(\mathbb{F})$). Verified the exact matrix order: $G = U_{1..4} V_{1..4}^T = I_4 - u_5 v_5^T \implies G^{-1}(N - \mu_5 u_5 v_5^T) = (V_{1..4}^T)^{-1} \operatorname{diag}(\mu_1,\dots,\mu_4) V_{1..4}^T =: D$, and $N = D + u_5(\mu_5 v_5^T - v_5^T D)$. Valid in every characteristic.
  - *Step 2:* Verified every case of $v$ ($v = 0$; $v \neq 0$ with $\ker(N) \subseteq \ker(v^T)$; $v \neq 0$ with $\ker(N) \not\subseteq \ker(v^T)$). In all three cases $\dim W_0 \in \{1, 2\}$, $\dim U_0 = 2 + \dim W_0$, $\dim Z \ge 1 + \dim W_0 > \dim W_0 = \dim(Z \cap \ker N)$, producing $y \in Z \setminus \ker(N)$ with $Dy = Ny \neq 0$ and $D^2 y = D(Ny) = 0$. Over any field $\mathbb{F}$, a diagonalizable matrix $D = P \Lambda P^{-1}$ satisfies $\ker(D^2) = \ker(D)$, contradiction.
  - *Independent exhaustive check:* Verified all $97{,}344$ projective rank-$1$ perturbations $D = J_{22} - u v^T$ over $\mathbb{F}_5$ satisfy $\operatorname{rank}(D^2) < \operatorname{rank}(D)$ (complementing `verify.py`'s exhaustive $\mathbb{F}_2$ and $\mathbb{F}_3$ checks).
- **Lower bound on $T^*$:** $A_3, A_4$ are linearly independent over every field $\mathbb{F}$; universal $\mathbb{Z}$-relations give $X^{-1} = I_4 - \alpha_1 A_3 - \beta_1 A_4$, $M = A_2 + (\alpha_2 - \beta_1)A_3 + \beta_2 A_4$, $M^2 = 0$, and top-right $2 \times 2$ minor $= 1 \neq 0 \implies \operatorname{rank}(M) = 2 \implies \operatorname{rank}_{\mathbb{F}}(T^*) \ge 2 + 6 = 8$.
- **Upper bound on $T^*$:** Verified term-by-term that the $8$ rank-$1$ tensors in `PROOF.md` L217–224 match `verify.py` L435–444 exactly, have entries strictly in $\{-1, 0, 1\}$, and sum to $T^*$ identically over $\mathbb{Z}$ (independently verified over $\mathbb{Z}, \mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7$).
- **Airtight.**

---

## 4. Adversarial Mathematical Audit of Theorem 3 (Complete Singular-Slice Theorem $\le 8$) — **PASS**

Audited the entire case tree and ran an independent SymPy verification directly from the $4 \times 4$ Leibniz determinant of $t_1 A_1 + t_2 A_2 + t_3 A_3 + t_4 A_4$:

- **Initial reductions ($\dim W \le 3$, $r \le 2$, $\operatorname{rank}(U) \le 1$, $\operatorname{rank}(V) \le 1$):** Exhaustive and exact. Remaining case: $\operatorname{rank}(U) = 2 \le \operatorname{rank}(V)$ (after transposing if needed).
- **Step 1 (Normalization of $U, V$):** Basis change on $(A_1, A_2, A_3)$ preserves $A_4 = \operatorname{diag}(I_3, 0)$ and skew-symmetry of $V^T U$; conjugation by $S \in GL_3(\mathbb{C})$ sets $U = [e_1, e_2, 0]$, forcing $v_1 = (0, a, b)^T, v_2 = (-a, 0, c)^T, v_3 = (0, 0, d)^T$ with $a \neq 0$ (else $\operatorname{rank}(V) \le 1$). Rescaling Row $4$ by $a^{-1}$ and conjugating by $S_0 = \begin{pmatrix} 1&0&-c \\ 0&1&b \\ 0&0&1 \end{pmatrix}$ (checked $S_0^{-1} = \begin{pmatrix} 1&0&c \\ 0&1&-b \\ 0&0&1 \end{pmatrix}$ explicitly) gives $u(t) = (t_1, t_2, 0)^T$ and $v(t)^T = (-t_2, t_1, d t_3)$. Because $v(t)^T u(t) \equiv 0$, the $\operatorname{tr}(M(t)) I_3$ term in $\operatorname{adj}(I_3 + M(t))$ cancels identically, so the $t_4^1$ and $t_4^0$ parts of $\det(t_4 A_4 + \sum_{k=1}^3 t_k A_k)$ are exactly $+v(t)^T M(t) u(t)$ and $-v(t)^T \operatorname{adj}(M(t)) u(t)$.
- **Step 2 (Case $d = 0$):**
  - Independently solved all $7$ monomial equations from the $t_4^1$-coefficient in SymPy: **exact codimension $7$, NECESSARY AND SUFFICIENT** equivalence with `PROOF.md` L265.
  - Direct $4 \times 4$ determinant confirms degree-$4$ term equals $-(-t_2 m_{13}(t) + t_1 m_{23}(t))(t_1 m_{31}(t) + t_2 m_{32}(t))$.
  - Both zero-factor branches ($C_3 \leftarrow C_3 - \lambda C_4$ and $R_3 \leftarrow R_3 - \mu R_4$) cleanly isolate Column $3$ or Row $3$ to a single nonzero row/column (rank $\le 1$), yielding rank $\le 1 + 7 = 8$.
- **Step 3 (Case $d \neq 0$, rescaled to $d = 1$):**
  - Independently solved all $9$ monomial equations from the $t_4^1$-coefficient in SymPy: **exact codimension $9$, NECESSARY AND SUFFICIENT** equivalence with `PROOF.md` L275–277.
  - Direct $4 \times 4$ determinant confirms degree-$4$ term equals $-q(t_1, t_2) \cdot R(t_1, t_2, t_3)$.
  - **Subcase 3A ($q \equiv 0$):** Verified $R_3 \leftarrow R_3 + \mu R_4$ zeroes $(3,1), (3,2), (3,4)$ across all $4$ slices, leaving Row $3$ supported solely in Column $3$ (rank $\le 1 \implies \operatorname{rank}_{\mathbb{C}}(T) \le 8$).
  - **Subcase 3B ($q \not\equiv 0$, $R \equiv 0$):** Independently solved `deg3 + R = 0` in SymPy: exact codimension $15$ ($12$ free parameters), matching all $64$ entries of $A_1, \dots, A_4$ in `PROOF.md` L298–301 identically, with $f_C \equiv 0$.
  - **$GL_4^3 \to T(B)$ and $SL_2(\mathbb{C})$-equivariance:** Verified all unipotent transforms ($A_k - c_k A_4$, $P_1$, $Q_{12}$) and independently verified $SL_2(\mathbb{C})$-equivariance symbolically on a **generic** matrix $g = \begin{pmatrix} p & q \\ r & (1+qr)/p \end{pmatrix}$ (stronger than generator checks). Algebraic closure of $\mathbb{C}$ guarantees $(\det h)^{-1/2} h \in SL_2(\mathbb{C})$ for any $h \in GL_2(\mathbb{C})$.
  - **Case 1 ($B \sim \operatorname{diag}(\lambda_1, \lambda_2)$):** All $8$ rank-$1$ terms in `PROOF.md` L317–318 match `verify.py` L817–824 and reconstruct $T(\operatorname{diag}(\lambda_1, \lambda_2))$ identically over $\mathbb{Z}[\lambda_1, \lambda_2]$ (valid for all $\lambda_1, \lambda_2 \in \mathbb{C}$, including $\lambda_1 = \lambda_2$ or $0$).
  - **Case 2 ($B \sim J_2(\lambda)$):** Verified $D_3 \leftarrow D_3 - \lambda D_4$ and $I_4 + \lambda E_{34}$ eliminate $\lambda$ identically over $\mathbb{Z}[\lambda]$ (including $\lambda = 0$), reducing to $S$. Independently verified the Mode-$2$ remark (`B_2` invertible, $B_2^{-1}(B_3 + B_4) = \begin{pmatrix} 0 & I_2 \\ I_2 & 0 \end{pmatrix}$ diagonalizable with eigenvalues $\{-1,-1,1,1\}$). Verified all $8$ integer terms of $2S$ in `PROOF.md` L326–333 match `verify.py` L866–873 and sum to $2S$ identically over $\mathbb{Z}$; dividing by $2$ is valid over $\mathbb{C}$ (in fact over any field of $\operatorname{char} \neq 2$).
- **Airtight.**

---

## 5. Verifier (`verify.py`) Audit — **PASS**

- **Execution:** Ran `.venv/bin/python -W error -u targets/atkinson-1980-max-rank-4x4x4-c/verify.py` — exited with code `0`, zero warnings, printed `ALL SUITES PASS` (Suites 0–4).
- **Line-by-line code inspection (L1–932):**
  - Pure Python stdlib only (`ast`, `itertools`, `pathlib`, `sys`). Zero `float`, `complex`, `ast.Div`, negative exponents, `eval`, or `fractions`. Only `pow` call is modular inverse `pow(A[rk][col], p - 2, p)` for $p \in \{2, 3\}$ (nonnegative exponent; works at $p = 2$ since $1^0 \equiv 1 \pmod 2$).
  - Exact `Poly` arithmetic, `mat_det`, `mat_adj3`, all $16$ terms of `quartic_discriminant`, and all $5$ terms of `cubic_discriminant` checked term-by-term and verified exact.
  - All decompositions and algebraic formulas in `verify.py` match `PROOF.md` entry-for-entry.
- **Non-blocking improvements recommended for `verify.py`:**
  1. Line 528 comment says `whose leading t^12 coeff is 144` — should say `t^24` (the actual assertion on line 566 correctly verifies `max_deg_t == 24` and `144`).
  2. Suites 3a and 3b verify *sufficiency* of `subs3_0` and `subs3_1` for `deg3 == 0` but do not explicitly assert *necessity* (that the $7$ resp. $9$ monomial equations have full rank $7$ resp. $9$ in the substituted variables); adding a 5-line triangular-rank check would close that minor verification gap (already independently confirmed via SymPy in this audit).

---

## 6. Pass-1 Fix Checklist & Pass-2 Blind Verification (2026-12-07T11:56Z)

1. **[RESOLVED — `CHARTER.md` Rule 1]** `arXiv:1912.06854v4` section/equation citations verified fixed:
   - `TARGET.md` L2, L17, L20: updated to `§4.6 eq. (4.28)` (`rank_KZ22.tex` line 1512) and `BM arXiv:2611.34052v1 eq. (1.2)`.
   - `PROOF.md` L8, L20, L53: updated to `§4.6, eq. (4.28)` (`\label{maxgenrank4}`, `rank_KZ22.tex` L1512).
   - Direct grep across `TARGET.md`, `PROOF.md`, and `verify.py` confirmed **zero** remaining `6.6`, `1912.06854.src`, or `eq. 1512` defects.
2. **[RESOLVED — `CHARTER.md` Rule 1]** `PROOF.md` L10 verified updated to the exact `arXiv:2609.05648v1` title: *"Maximal rank of $4 \times 4 \times 4$ and $k \times 4 \times 3$ tensors over $\mathbb{F}_2$"*.
3. **[RESOLVED — Polish]** `verify.py` L528 comment updated (`t^24`); `PROOF.md` L52 updated (`"Sections 2–3"`); `PROOF.md` L11 & L53 expanded local-algebra attribution (Büchi–Clausen 1985; BCS 1997 Ch. 17; Bläser 2000, 2002; noting $\operatorname{char}(\mathbb{F}) = 2$ commutativity).
4. **[VERIFIED — Re-execution]** Re-ran `.venv/bin/python -W error -u targets/atkinson-1980-max-rank-4x4x4-c/verify.py`: exited with code `0`, zero warnings, `ALL SUITES PASS`.

### Final Pass-2 Verdict: **PASS**
All three theorems (Theorem 1: $\operatorname{MaxR}_{\mathbb{C}}(4,4,4) \le 9$; Theorem 2: $\operatorname{rank}_{\mathbb{F}}(T^*) = 8$ over every field $\mathbb{F}$; Theorem 3: Complete Singular-Slice Theorem $\le 8$), primary-source fidelity (`CHARTER.md` Rule 1), honest scope disclosure ($8$ vs. $9$ open), and pure-stdlib exact mechanical verification (`verify.py`) pass blind Pro adversarial audit.

