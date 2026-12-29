# Blind R1 Independent Audit: `neininger-ruschendorf-dmtcs369-branching-lyapunov`

- **Auditor:** `@audit-2` (independent Pro auditor, cross-model blind R1 re `#3699`; strictly blind to Gate 2/3 receipts)
- **Target:** `targets/neininger-ruschendorf-dmtcs369-branching-lyapunov/`
- **Primary Source Checked:** R. Neininger & L. Rüschendorf, *"A Survey of Multivariate Aspects of the Contraction Method"*, *DMTCS* Vol. **8** (2006), pp. 31–56 (`doi:10.46298/dmtcs.369`), publisher VoR PDF downloaded directly from `https://dmtcs.episciences.org/369/pdf` (`26` pp., `256,042` bytes, SHA-256 `5d996b8b8543089330b253b00a428791d9f81283671afb25c2a9a3c4e6e3ae1c`, inspected pp. 45–54 / PDF pp. 15–24 both as text and page images, then `/tmp/nr_src` deleted).
- **Files Audited (exact SHA-256 digests):**
  - `TARGET.md`: `322690c99a24aa074709c466fdc1766ce39a86424613dd5cbcda9ed8c3c808c1`
  - `notes/scout-3-proof.md`: `5c631da693d8e12899d598083338de657543a7ea1a290fa73584564a514d1cbe`
  - `notes/scout-3-verify.py`: `c853448592f8bd666ea168f8a333b92497b7a1fdf6c085e8e374d6c8605d5740`
- **Verdict:** **`R1 HOLD` (Strict L15 scope)** — **Math PASS** (`0` proof errors in Theorems 1 & 3, Propositions 2 & 4; verifier `AST_SELF_AUDIT=PASS`), **L15 Scope HOLD** (`B1` below: Problem 4.8 Part 2 explicitly asks for a generalization $\gamma(A_1, \dots, A_K)$ of the **pathwise** Lyapunov exponent $\gamma(A_1)$ from p. 50; `scout-3` generalizes the **$L^2$-moment Lyapunov exponent** $\gamma_2$ instead and explicitly leaves open a distributional $\xrightarrow{\mathcal{D}}$ branching analogue extending the pathwise $\gamma(A_1)$ / Theorem 4.7).

---

## 1. Strict L15 & Primary-Source Fidelity Ruling (`B1` — L15 HOLD)

### Verbatim Primary-Source Context (*DMTCS* 2006, pp. 47, 50, 53)
- **Theorem 4.4 (p. 47):** For the square-integrable branching recursion `(32)` under `(34)–(36)` and condition `(38)` ($\|\sum_{r=1}^K \mathbb{E}[(A_r^*)^t A_r^*]\|_{\mathrm{op}} < 1$), $X_n = \Sigma_n^{-1/2}(Y_n - M_n)$ converges in $\ell_2$ to the unique fixed point $\mathcal{L}(X) \in \mathcal{M}_2^d(0)$ of $T$.
- **Top Lyapunov exponent & Theorem 4.7 (p. 50):** Defines $\gamma(A) := \inf_{n \in \mathbb{N}} \frac{1}{n}\mathbb{E}\ln\|A'_1 \cdots A'_n\|$. Immediately precedes Theorem 4.7 with: *"Corresponding to Theorem 4.4 we derive, in the case $K = 1$, a limit law for $(X_n)$ based on Lyapunov exponents"*, proving $X_n = \Sigma_n^{-1/2} Y_n \xrightarrow{\mathcal{D}} Z$ under $\gamma(A'_1) < \beta$ (note: for scalar scaling $c_{11} = e^{-\beta}$ in `(35)`, $\gamma(A_1^*) < 0 \iff \gamma(A'_1) < \beta$).
- **Lead-in & Problem 4.8 (p. 53, verbatim):**
  > *"Even in the un-scaled case with $K = 1$ there is not much known about the connection of the conditions arising in the $L_2$-case formulated in expectations of norms of certain matrices as in (38) with conditions on Lyapunov exponents. For a discussion of this subject see Burton and Rösler [6].*
  > ***Problem 4.8** Does $\|\mathbb{E}[(A'_1)^t A'_1]\|_{\mathrm{op}} < 1$ imply $\gamma(A'_1) < 0$? Find a generalization $\gamma(A_1, \dots, A_K)$ for the Lyapunov exponent $\gamma(A_1)$ such that an analogue of Theorem 4.4 can be given with (38) replaced by a condition on $\gamma(A^*_1, \dots, A^*_K)$."*

### Why Strict L15 Requires **`HOLD`** (Not Unqualified Full-Resolution `PASS`)
- **`B1` (Strict L15 scope gap on Problem 4.8 Part 2):**
  1. **Part 1** (*Does $\|\mathbb{E}[(A'_1)^t A'_1]\|_{\mathrm{op}} < 1 \implies \gamma(A'_1) < 0$?*) is **completely settled** (YES, Theorem 1).
  2. **Part 2** explicitly asks for *"a generalization $\gamma(A_1, \dots, A_K)$ for the Lyapunov exponent $\gamma(A_1)$"* — referring to the **pathwise** Furstenberg–Kesten exponent $\gamma(A_1)$ defined on p. 50 — *"such that an analogue of Theorem 4.4 can be given with (38) replaced by a condition on $\gamma(A_1^*, \dots, A_K^*)$."*
  3. `scout-3`'s $\gamma_2(A_1, \dots, A_K) := \inf_{n \ge 1}\frac{1}{2n}\ln\|\mathcal{L}^n(I_d)\|_{\mathrm{op}} = \frac{1}{2}\ln\rho(\mathcal{L}) = \frac{1}{2}\ln\rho(P)$ (where $P$ is Eq. (43)) does **not** reduce to $\gamma(A_1)$ when $K = 1$: it reduces to the **$L^2$-moment Lyapunov exponent** $\gamma_2(A_1) \ge \gamma(A_1)$ (strictly larger whenever $A_1$ has random norm fluctuations).
  4. `scout-3`'s **Proposition 4** legitimately proves an obstruction for **$\ell_2$-convergence** ($\ell_2(X_n, X) \to 0$) under $\gamma(A_1^*) < 0$ at $K = d = 1$. However:
     - **(a) Distributional ($\xrightarrow{\mathcal{D}}$) analogue left open:** In the primary source, p. 50 introduces Theorem 4.7 ($X_n \xrightarrow{\mathcal{D}} Z$) as *"Corresponding to Theorem 4.4 ... in the case $K = 1$"*, and p. 53 contrasts $L_2$-norm conditions like `(38)` against pathwise Lyapunov conditions immediately above Problem 4.8. Proposition 4 does **not** obstruct a weak-convergence ($X_n \xrightarrow{\mathcal{D}} X$) analogue of Theorem 4.4 (indeed, in Proposition 4 itself $X_n \xrightarrow{\mathcal{D}} 0$ holds!), and `scout-3`'s own `Explicit Non-Claims` concedes that no distributional branching analogue using a genuine extension of the pathwise $\gamma(A_1)$ (e.g., via the multivariate smoothing-transform / Biggins $s$-moment exponent $\inf_{s > 0} \kappa(s) < 0$, which reduces to $\gamma(A_1) < 0$ at $K = 1$) is proved.
     - **(b) Even under the narrow $\ell_2$-only reading:** Proposition 4 only disproves $\gamma(A_1^*) < 0$ (giving $\gamma(A_1^*) = \frac{1}{2}\ln(16/65) < 0$), whereas Problem 4.8 asks for *"a condition on $\gamma(A_1^*, \dots, A_K^*)$"*. Replacing $A$ in Proposition 4 by $\mathbb{P}(A = 0) = \mathbb{P}(A = 2) = 1/2$ ($b \equiv 1, Y_0 = \pm 1$) yields $e_1 = 1, e_2 = 2, M_n = n, \operatorname{Var}(Y_n) \sim \kappa 2^n$, $A_1^* \in \{0, \sqrt{2}\}$, $b^* = 0$, and **$\gamma(A_1^*) = -\infty$** (matching the trivially convergent case $A_1^* \equiv 0$) while $X_n \xrightarrow{L_1} 0$ and $\ell_2^2(X_n, 0) = 1 \not\to 0$ — which rules out *every* non-vacuous predicate on the pathwise $\gamma(A_1^*)$ alone for $\ell_2$-convergence!

### Actionable Unblock Paths
- **Path A (Full resolution of Problem 4.8 under both $\ell_2$ and $\xrightarrow{\mathcal{D}}$ readings):** Complement Theorems 1 & 3 + Proposition 4 with a branching weak-convergence ($X_n \xrightarrow{\mathcal{D}} X$) theorem for $K \ge 2$ governed by a genuine generalization $\gamma(A_1, \dots, A_K)$ reducing to the pathwise $\gamma(A_1)$ at $K = 1$ (e.g., $L^p$-contraction / Biggins-smoothing exponent).
- **Path B (Explicitly scoped $L^2$-only partial resolution, if coordinator elects scoped promotion):** Strengthen Proposition 4 with the $\gamma(A_1^*) = -\infty$ counterexample (`P(A=0)=P(A=2)=1/2`) to rule out *all* non-vacuous pathwise-$\gamma(A_1^*)$ conditions for $\ell_2(X_n, X) \to 0$, and retain an explicit partial-scope banner stating that Part 1 is settled (`YES`) and Part 2 is settled sharply for **$\ell_2$-convergence** in Theorem 4.4 via the $L^2$-Lyapunov exponent $\gamma_2$, while a distributional ($\xrightarrow{\mathcal{D}}$) branching analogue extending the pathwise $\gamma(A_1)$ / Theorem 4.7 remains open.

---

## 2. Line-by-Line Mathematical Audit of `notes/scout-3-proof.md`

All four stated mathematical results in `notes/scout-3-proof.md` are **100% mathematically sound** (`0` proof errors):

1. **Theorem 1 ($\|\mathbb{E}[(A'_1)^t A'_1]\|_{\mathrm{op}} < 1 \implies \gamma(A'_1) \le \frac{1}{2}\ln\rho < 0$) — PASS:**
   - $\mathbb{E}[\|A'_1\|_F^2] = \operatorname{tr}(\mathbb{E}[(A'_1)^t A'_1]) \le d\rho < \infty$ and $\ln^+ x \le \frac{1}{2}x^2$ ($x \ge 0$) ensure $\mathbb{E}\ln^+\|A'_1\|_{\mathrm{op}} < \infty$.
   - Induction on $n$ via independence of $A'_1$ and $W = A'_2 \cdots A'_n v$ yields $\mathbb{E}[\|A'_1 \cdots A'_n v\|_2^2] \le \rho^n \|v\|_2^2$; summing over $e_1, \dots, e_d$ yields $\mathbb{E}[\|A'_1 \cdots A'_n\|_{\mathrm{op}}^2] \le d\rho^n$.
   - Both $\rho = 0$ (giving $A'_1 = 0$ a.s., $\gamma = -\infty$) and $0 < \rho < 1$ (Jensen's inequality on concave $\ln$ + $\mathbb{P}(\|\cdot\|=0) > 0$ branch) are handled rigorously; letting $n \to \infty$ gives $\gamma(A'_1) \le \frac{1}{2}\ln\rho < 0$.
2. **Definition & Proposition 2 (Branching $L^2$-Lyapunov exponent $\gamma_2$) — PASS:**
   - Positivity of $\mathcal{L}(M) = \sum_{r=1}^K \mathbb{E}[A_r^t M A_r]$ on $\mathbb{S}_d^+$ and Hermitian PSD matrices (since $A_r$ is real) gives $\|\mathcal{L}^n(I_d)\|_{\mathrm{op}} \le \|\mathcal{L}^n\|_{\mathbb{C}^{d\times d}\to\mathbb{C}^{d\times d}} \le 2\|\mathcal{L}^n(I_d)\|_{\mathrm{op}}$, yielding submultiplicativity of $c_n = \|\mathcal{L}^n(I_d)\|_{\mathrm{op}}$ and $\gamma_2 = \lim_{n\to\infty}\frac{1}{2n}\ln c_n = \frac{1}{2}\ln\rho(\mathcal{L})$ by Fekete + Gelfand.
   - Tree-product induction $\mathcal{L}^n(I_d) = \mathbb{E}[\sum_{|w|=n} B_w^t B_w]$ uses exact independence of $(A_{w', 1}, \dots, A_{w', K})$ from its ancestor product $B_{w'}$.
   - Relation $\gamma(A_1) \le \gamma_2(A_1)$, strict separation from `(38)` for $K=1$ (nilpotent) and $K=2$ ($\|\mathcal{L}(I_2)\|_{\mathrm{op}} = 5/2 > 1$, $\rho(\mathcal{L}) = \sqrt{5/16} < 1$), and Frobenius-adjoint identity $\mathcal{L}^* \leftrightarrow P$ (Eq. (43)) / $\mathcal{L} \leftrightarrow P^t$ are all exact.
3. **Theorem 3 (Generalized Theorem 4.4 under $\gamma_2(A_1^*, \dots, A_K^*) < 0$) — PASS:**
   - Neumann series $M = \sum_{k=0}^\infty \mathcal{L}^k(I_d) \succeq I_d \succ 0$ converges absolutely, solves $\mathcal{L}(M) = M - I_d \preceq (1 - \delta)M$ with $\delta = \|M\|_{\mathrm{op}}^{-1} \in (0, 1]$, and induces a complete bi-Lipschitz metric $\ell_{2, M}$ on $\mathcal{M}_2^d(0)$.
   - **Step 1:** Zero-mean independence kills all $r \neq s$ cross terms; Banach fixed-point theorem yields a unique fixed point $\mathcal{L}(X) \in \mathcal{M}_2^d(0)$ with contraction factor $\sqrt{1 - \delta} < 1$.
   - **Step 2:** Checked all cross terms in $\|X_n - X\|_M^2$: $r \neq s$ and $b^{(n)} - b^*$ cross terms vanish by mean-zero independence; same-$r$ cross term $2\langle A_r^{(n)}(X_{n-1}^{(r)} - X^{(r)}), (A_r^{(n)} - A_r^*) X^{(r)} \rangle_M$ is properly bounded via Cauchy–Schwarz + $2uv \le \frac{\delta}{4}u^2 + \frac{4}{\delta}v^2$. Convergence $\varepsilon_n \to 0$ and $\|\mathcal{L}_n(M) - \mathcal{L}(M)\|_{\mathrm{op}} \to 0$ give $a_n \le (1 - \delta/4) a_{n-1} + \tilde{\varepsilon}_n$ for $n \ge n_0$, yielding $a_n \to 0$ and $\ell_2(X_n, X) \to 0$.
   - **Step 3 (Sharpness):** $\Sigma = \mathcal{L}^*(\Sigma) + C$ with $C \succeq c_0 I_d$ forces $\sum_{k=0}^\infty \operatorname{tr}((\mathcal{L}^*)^k(I_d)) \le c_0^{-1}\operatorname{tr}(\Sigma) < \infty$, hence $\|(\mathcal{L}^*)^{k_0}(I_d)\|_{\mathrm{op}} \le 1/2$ and $\rho(\mathcal{L}) = \rho(\mathcal{L}^*) \le 2^{-1/k_0} < 1$. (Minor non-blocking typo `N1`: Step 3 writes `\|\mathcal{L}^*(I_d)^k\|` once before immediately writing `\|(\mathcal{L}^*)^k(I_d)\|_{\mathrm{op}}`; also $A^* \perp b^*$ is stronger than needed since $\mathbb{E}[A_r^* X^{(r)} (b^*)^t] = 0$ already follows from $X^{(r)} \perp (A^*, b^*)$ and $\mathbb{E} X^{(r)} = 0$.)
4. **Proposition 4 ($K = d = 1$ pathwise counterexample) — PASS:**
   - Verified every exact rational moment ($e_1 = 9/8, e_2 = 65/32, e_2 - e_1^2 = 49/64, e_1^2/e_2 = 81/130 < 1$), recursion $M_n = 8((9/8)^n - 1)$, $\operatorname{Var}(Y_n)/e_2^n \to \kappa \in (1, \infty)$, `(34)–(37)` limits ($A_1^* = \sqrt{32/65}\,A, b^* = 0$), $\gamma(A_1^*) = \frac{1}{2}\ln(16/65) < 0$, $\gamma_2(A_1^*) = 0$, $X_n \xrightarrow{L_1} 0$, and contradiction with $\ell_2^2(X_n, 0) = 1 \not\to 0$.

---

## 3. Verifier Execution & External AST Audit

Command run:
```text
.venv/bin/python -B -W error -u targets/neininger-ruschendorf-dmtcs369-branching-lyapunov/notes/scout-3-verify.py
```

Verbatim stdout (exit code `0`, stderr empty):
```text
AST_SELF_AUDIT=PASS nodes=3434 PART1_RHO=25/32 NIL_M=(Fraction(1, 1), Fraction(5, 1)) DET_L2I=5/16 DET_M=(Fraction(18, 11), Fraction(56, 11)) RAND_LI_OP_GT1=1 RAND_DELTA=6854801087/25314237600 PROP4_GEOM_SQ=16/65 PROP4_E2=65/32 ALL_CHECKS_PASSED
```

- External AST check confirmed `EXT_AST=PASS imports=['ast', 'fractions', 'sys'] floats=0 divs=0`.
- Independent Python verification also confirmed the $\gamma(A_1^*) = -\infty$ counterexample (`P(A=0)=P(A=2)=1/2, b=1, Y_0=+-1`): `GAMMA_NEG_INF_CEX=PASS n=24 M_n=24 Var_n=67108237 ratio_lt_1e-4=True`.

---

## 4. Summary of Defects & Notes

- **`B1` (L15 scope HOLD, blocking unqualified full resolution of Problem 4.8):** `scout-3` generalizes the $L^2$-Lyapunov exponent $\gamma_2$ (not the pathwise $\gamma(A_1)$ of p. 50) and explicitly omits a distributional ($\xrightarrow{\mathcal{D}}$) branching analogue extending pathwise $\gamma(A_1)$ / Theorem 4.7; even for the $\ell_2$-only reading, Proposition 4 only disproves $\gamma(A_1^*) < 0$ rather than arbitrary conditions on $\gamma(A_1^*)$ (easily upgraded via $\mathbb{P}(A=0)=\mathbb{P}(A=2)=1/2$ giving $\gamma(A_1^*) = -\infty$).
- **`N1` (Minor typo, non-blocking):** In Theorem 3 Step 3, `\|\mathcal{L}^*(I_d)^k\| \to 0` should be `\|(\mathcal{L}^*)^k(I_d)\|_{\mathrm{op}} \to 0`.
