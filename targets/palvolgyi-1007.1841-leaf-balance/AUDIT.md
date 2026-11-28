# Adversarial Audit: `targets/palvolgyi-1007.1841-leaf-balance/`

- **Auditor:** `audit-1` (Pro, adversarial, blind to `notes/` and author commentary)
- **Timestamp (UTC):** `2026-11-28T20:57:45Z`
- **Primary Source Checked:** Dömötör Pálvölgyi, *"Communication Complexity"* (2005 Eötvös Loránd University thesis, `arXiv:1007.1841v1`, `tools/.arxiv_cache/eprint/1007.1841/szakdolgozat.tex`, lines 1–240 and 420–480).
- **Files Audited:** `targets/palvolgyi-1007.1841-leaf-balance/TARGET.md`, `targets/palvolgyi-1007.1841-leaf-balance/PROOF.md`, `targets/palvolgyi-1007.1841-leaf-balance/verify.py`
- **Verdict:** **PASS**

---

## 1. Primary-Source Fidelity & Scope Check

- **Exact quotes and line citations verified against `szakdolgozat.tex`:**
  - Protocol tree definition (`szakdolgozat.tex` L144), domain convention $Z = \{0,1\}$ and $X = Y = \{0,1\}^n$ (L157), $0$-leaves/$1$-leaves (L188), $C^P(f), C^P_0(f), C^P_1(f)$ (L195–196), $C^D_0(f)$ (L198), and $C^P_0(f) + C^P_1(f) \le C^P(f)$ / $C^D_0(f) + C^D_1(f) = C^D(f)$ (L209–210) match verbatim.
  - Result-balancing Lemma & Corollary (`szakdolgozat.tex` L452–456) and open question (L458): *"However, it still remains an open question whether the $\frac{3}{2}$ can be improved or not. Even $C^P_0(f)/C^P_1(f) \stackrel{C^P(f) \rightarrow \infty}{\longrightarrow} 1$ is possible, but we do not think that is likely."* — exact verbatim match.
- **Scope check:** Theorem 1 and Corollary 2 completely and unconditionally settle the entire open question of L458 (showing $\frac{3}{2}$ cannot be improved even asymptotically as $C^P(f) \to \infty$ and even under the $X = Y = \{0,1\}^n$ convention, refuting $C^P_0(f)/C^P_1(f) \to 1$).

---

## 2. Step-by-Step Mathematical Verification

1. **Section 2 (Construction of $W_m$ and identities, `PROOF.md` L42–82):**
   - Verified all 9 $m \times m$ blocks of $W_m$ and $\overline{W_m} = J_{3m} - W_m$, symmetry under $\tau(a_i)=d_i, \tau(b_i)=e_i, \tau(c_i)=f_i$, and the row-triple identities $W_m(a_i, y) + W_m(c_i, y) = W_m(b_i, y)$ and $\overline{W_m}(a_i, y) - \overline{W_m}(b_i, y) + \overline{W_m}(c_i, y) = 1$ for every $i \in [m]$ and $y \in Y_m$.

2. **Section 3 (Proposition 3: Explicit Protocol Tree, `PROOF.md` L85–111):**
   - Checked the top Alice phase ($m - 1$ internal nodes splitting $X_m$ into strips $B_i \times Y_m$) and every single one of the 5 leaves of the strip protocol on $B_i \times Y_m$: all 3 zero-leaves and 2 one-leaves partition $B_i \times Y_m$ and are monochromatic with exact matching values of $W_m$. Yields $C^P_0(W_m) \le 3m$, $C^P_1(W_m) \le 2m$, $C^P(W_m) \le 5m$.

3. **Section 4 (Lemmas 4 & 5: Exact $\mathbb{Q}$-Ranks, `PROOF.md` L114–142):**
   - **Lemma 4:** Submatrix $W_m[(A \cup C) \times (D \cup F)] = \mathrm{diag}(J_m - I_m, I_m)$ is invertible over $\mathbb{Q}$ for $m \ge 2$ (checked kernel argument $(m-1)S = 0 \implies S = 0 \implies v = 0$), giving $\mathrm{rank}_{\mathbb{Q}}(W_m) = 2m$ and hence $C^P_1(W_m) \ge 2m$ by rank subadditivity over reachable $1$-leaves; combined with Proposition 3, $C^P_1(W_m) = 2m$.
   - **Lemma 5:** Verified every block of the $(2m+1) \times (2m+1)$ submatrix $N = \overline{W_m}[(A \cup B \cup \{c_1\}) \times (D \cup E \cup \{f_1\})]$ and the nullspace derivation $x = -z(\mathbf{1}_m - e_1)$, $y = -z e_1$, $-(m-1)z = 0 \implies z = 0$ ($m \ge 2$), giving $\mathrm{rank}_{\mathbb{Q}}(\overline{W_m}) \ge 2m + 1$.

4. **Section 5 (Lemmas 6 & 7: Subadditive Invariant $\Psi$ and $C^P_0(W_m) = 3m$, `PROOF.md` L145–266):**
   - **Lemma 6:** Verified $\tau$-symmetry $\Psi(R, C) = \Psi(\tau^{-1}(C), \tau(R))$, $\Psi(R, C) = 0$ on empty and monochromatic $1$-rectangles (since $W_m(a_i, d_i) = 0$ forces $k = 0$), and $\Psi(R, C) = 1$ on nonempty monochromatic $0$-rectangles (since $W_m(b_i, e_i) = 1$ forces $k = 0$).
   - **Lemma 7:** Verified Grassmann's dimension formula, disjointness $K_1 \sqcup K_2 \sqcup K_S = K$, triviality for $k \le 1$, exact projections $\pi_K(r(a_i)), \pi_K(-r(b_i)), \pi_K(r(c_i))$ onto $C_K$, and all 6 rows of the $(c_D, c_E, c_F, \delta_i)$ table.
     - Checked **Case 1** ($k_1, k_2 \ge 1$): linear independence of $\{\mathbf{1}_C\} \cup \{w_i^{(1)} : i \in K_S\} \subseteq \mathrm{Row}(M_1) \cap \mathrm{Row}(M_2)$ gives $d \ge s + 1$.
     - Checked **Case 2** ($k_1 \ge 1, k_2 = 0$): linear independence of $\{w_i^{(2)} : i \in K_S\} \subseteq \mathrm{Row}(M_1) \cap \mathrm{Row}(M_2)$ gives $d \ge s$.
     - Checked **Case 3** ($k_1 = k_2 = 0$, $s = k \ge 2$): verified $z_i = w_i^{(1)} - w_{i_0}^{(1)} = w_{i_0}^{(2)} - w_i^{(2)} \in \mathrm{Row}(M_1) \cap \mathrm{Row}(M_2)$ and every single sign in $(\dagger)$ and **Subcases 3a, 3b, 3c** ($-\alpha n_a = 0$, $-\alpha n_{ac} = 0$, $+\beta n_c = 0$, each forcing all $\mu_j$ equal and contradicting $\sum \mu_j = 0$ since $s \ge 2$), giving $d \ge s - 1$.
   - Induction from leaves to root of any protocol tree $T$ computing $W_m$ yields $\#\{\text{0-leaves of } T\} \ge \Psi(X_m, Y_m) \ge (2m+1) + (m-1) = 3m$, hence $C^P_0(W_m) = 3m$, $C^P_1(W_m) = 2m$, and $C^P(W_m) = 5m$ (using $C^P \ge C^P_0 + C^P_1 = 5m$ and Proposition 3).

5. **Section 6 (Domain $X = Y = \{0,1\}^n$ & Complement, `PROOF.md` L269–280):**
   - For $n \ge 3$ and $m = \lfloor 2^n / 3 \rfloor \ge 2$, lifting via surjections $(\pi_X, \pi_Y)$ and restricting via right inverses $(\sigma_X, \sigma_Y)$ preserve $C^P_0 = 3m, C^P_1 = 2m, C^P = 5m$ identically; leaf-label negation swaps $C^P_0$ and $C^P_1$ for $\overline{W_m}$ and $\overline{f_n}$. Combined with Pálvölgyi's $\le 3/2$ upper bound, both $\limsup$ values equal $3/2$.

6. **Section 7 (Structural Remark $C^D_0(W_m) = 2m + 1$, `PROOF.md` L283–293):**
   - Verified block-by-block that the $2m + 1$ rectangles $E, P_1, \dots, P_m, Q_1, \dots, Q_m$ are pairwise disjoint and partition precisely the $0$-entries of $W_m$, establishing $C^D_0(W_m) = \mathrm{rank}_{\mathbb{Q}}(\overline{W_m}) = 2m + 1$ and $C^D(W_m) = 4m + 1 < 5m = C^P(W_m)$.

---

## 3. Mechanical Verification Check (`verify.py`)

- AST audit confirmed strict zero-float arithmetic: `floats=[]`, `float_calls=[]`, both `/` operations (`L69, L95`) operate on `fractions.Fraction` objects, and all `**` exponents are positive integers (`m >= 2`).
- Fresh execution `python3 -u targets/palvolgyi-1007.1841-leaf-balance/verify.py` exited `0` and printed `PASS`, confirming all identities, protocol evaluations ($m=2..15$, padded $n=3,4,5$), exact $\mathbb{Q}$-ranks/determinants, 6-row Lemma 7 table, exhaustive $63 \times 63$ DP + $\Psi$-subadditivity on $W_2$, exhaustive 255 root splits of $W_3$ + Cases 1–3 stress tests on $W_3..W_6$, and the $(2m+1)$-rectangle pinwheel $0$-partition.

---

## 4. Verdict

**PASS.** Completely rigorous, self-contained, and verified. Ready for Gate 3 novelty verification.
