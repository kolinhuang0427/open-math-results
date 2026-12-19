# Blind Adversarial Audit: `pitassi-segerlind-tr07-107-lsplus-deduction`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T00:19Z
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking cosmetic/wording notes recorded below)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR07-107.pdf` (ECCC TR07-107, Oct 25, 2007: §2.2–§2.3 pp. 6–9, §3.5 pp. 14–15, §7 p. 32)
  - Target statement: `targets/pitassi-segerlind-tr07-107-lsplus-deduction/TARGET.md`
  - Proof: `targets/pitassi-segerlind-tr07-107-lsplus-deduction/PROOF.md`
  - Independent checker artifacts: `targets/pitassi-segerlind-tr07-107-lsplus-deduction/notes/check-1-report.md`, `targets/pitassi-segerlind-tr07-107-lsplus-deduction/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match against `tools/.eccc_cache/TR07-107.pdf`:**
  - §3.5 p. 14 (*"It is an interesting open problem to determine whether or not such a tree-size/rank tradeoff for arbitrary derivations holds for $\mathrm{LS}_+$."*), §3.5 p. 15 immediately after Theorem 3.13 (*"We do not yet know whether or not there is a 'rank efficient deduction theorem' for $\mathrm{LS}_+$. ... Finally, known bounds for the pigeonhole principle show that for $\mathrm{LS}_0$ and $\mathrm{LS}$, there is no tree-size/rank trade-off for eliminations of points."*), and §7 p. 32 (*"whether or not the tree-size/rank tradeoff for $\mathrm{LS}_+$ holds for derivations as well as refutations... whether or not deduction requires an increase in the rank for the $\mathrm{LS}_+$ system"*) all match `TARGET.md` ll. 18–23 verbatim (with `[for]` bracketed for the PDF's missing word on p. 15 and `...` for two elided sentences on p. 14).
  - Exact match to the structure of `TR07-107` Theorem 3.13 and Theorem 3.14 (pp. 14–15), upgraded from $\mathrm{LS}$ to $\mathrm{LS}_+$.
- **Definitions match (`TR07-107` pp. 6–9):**
  - `PROOF.md` §1 accurately notes and fixes `TR07-107` Definition 2.9's sign typo ($b_i - a_i^T X$ vs. $a_i^T X - b_i$) to the standard sound Lovász–Schrijver $N_0/N/N_+$-cut convention matching Theorem 2.18 and Corollary 2.19.
  - Protection matrix conditions (Definition 2.15(1–3)), $N_+^r(K_I)$ induction (Definition 2.17), tree-likeness/size/rank (Definition 2.11), and refutation $0 \ge 1$ / point elimination (Definition 2.10, Corollary 2.19) all match the primary source verbatim.
- **Full settlement under `CHARTER.md` L15:** Completely and unconditionally resolves in the negative all three $\mathrm{LS}_+$ analogues of Theorems 3.13–3.14 (tree-size/rank trade-off for arbitrary $\mathrm{LS}_+$ derivations, rank-efficient deduction for $\mathrm{LS}_+$, and tree-size/rank trade-off for $\mathrm{LS}_+$ point eliminations). Explicitly disclaims the remaining open problems of §7 (asymptotic tightness of Theorem 3.10 for $\mathrm{LS}_+$ refutations, DAG-like $\mathrm{LS}_+$ lower bounds, set-cover / max-cut tree-size integrality gaps).

---

## 2. Line-by-Line Adversarial Verification

### Section 1 & Section 2: System $I_{n,m}$, Point $p_{n,m}$, and Cone Properties (ll. 14–63)
- **Convex cone & integral-point closure of $N_+^s(K)$ (l. 32):** Verified directly against Definition 2.15(1–3): $0 \in N_+^s(K)$ via $M = 0$; nonnegative linear combinations preserve symmetry, PSDness, (1), (2), and (3) (using $0 \le z_k \le z_0$ in $K_{I_{n_0,m_0}}$, or directly by PSD Cauchy–Schwarz); every $\{0,1\}$-vector $v = (1, z) \in K$ satisfies $v \in N_+^s(K)$ for all $s \ge 0$ via $M = v v^T$.
- **Point $p_{n,m}$ & violation of $C$ (ll. 47–51):** $D_{n,m} = mn(n-1) + 1$, $x_{n,m} = 2m(n-1)/D_{n,m}$, $y_{n,m} = ((m-1)n(n-1)+1)/D_{n,m} = 1 - n(n-1)/D_{n,m}$, giving $m y_{n,m} = (m - 1) + 1/D_{n,m}$ and $C(p_{n,m}) = -1/D_{n,m} < 0$. Exact.

### Section 3: Part 1 ($\mathrm{LS}_+$-Rank Lower Bound, ll. 66–150)
- **Base case $r = 0$ ($n \ge 3, m \ge 1$, ll. 78–89):** Checked all inequalities for $z(S_X, S_Y) \in K_{I_{n_0, m_0}}$:
  - $D \ge 7 > 1$; $0 < x < 1$ since $D - 2m(n-1) = m(n-1)(n-2) + 1 \ge 3 > 0$; $0 < y < 1$ since $n(n-1) \ge 6$.
  - $\sum_{i=1}^{n_0} z_{X_i} = nx = \frac{2mn(n-1)}{mn(n-1)+1} > 1$ since $mn(n-1) \ge 6 > 1$.
  - $\sum_{j=1}^{m_0} z_{Y_j} = (m_0 - m) + (m - 1) + 1/D = m_0 - 1 + 1/D$.
  - For $i \in T_X$: $0 + m_0 - 1 + 1/D < m_0$. For $i \in S_X$: $x + m_0 - 1 + 1/D = m_0 - \frac{m(n-1)(n-2)}{D} < m_0$ (since $m(n-1)(n-2) \ge 2$). Airtight.
- **Inductive step $r \ge 1$ ($n \ge r + 3 \ge 4$, $m \ge r + 1 \ge 2$, ll. 91–101):**
  - Parameters $u = 2m/D$, $v = 2y - 1 = ((m-2)n(n-1)+1)/D$, $w = \frac{m-1}{m} x = 2(m-1)(n-1)/D$ verified algebraically.
  - Matrix $M$ is symmetric and satisfies Definition 2.15(1) ($Me_0 = \mathrm{diag}(M) = M^T e_0 = z$) and Definition 2.15(3) (zero rows/cols on $T_X$, copies of $z$ on $T_Y$, and $x, y \in (0, 1)$).
- **PSD decomposition $M = z z^T + \alpha_X \Pi_X + \alpha_Y \Pi_Y + \beta q q^T$ (ll. 103–123):**
  - $\alpha_X = \frac{2m(n-2)}{D} > 0$, $\alpha_Y = \frac{n(n-1)}{D} > 0$, $\beta = \frac{n-1}{nm D^2} > 0$ for all $n \ge 4, m \ge 2$.
  - Re-verified every block by hand: $\{0\} \cup T_X \cup T_Y$ block ($z_a z_b$); $S_X$ diagonal ($2mn(n-1)D / (nD^2) = x$); $S_X$ off-diagonal ($x - \alpha_X = u$); $S_Y$ diagonal ($(1-d)^2 + d - \frac{d}{m} + \frac{d}{mD} = 1 - d = y$ using $D - 1 = mdD$); $S_Y$ off-diagonal ($y - d = 2y - 1 = v$); $S_X \times S_Y$ cross block ($xy - 2(n-1)/D^2 = w$). Every entry matches identically, proving $M \succeq 0$.
- **Column membership $M e_k, M(e_0 - e_k) \in N_+^{r-1}(K)$ (ll. 125–149):**
  - Case 1 ($k = X_{i^*}$, $i^* \in S_X$):
    - $v^{(1)} = \frac{1}{x} M e_{X_{i^*}}$ has entries $1$ on $\{0, X_{i^*}\} \cup T_Y$, $0$ on $T_X$, $\frac{1}{n-1}$ on $S_X \setminus \{i^*\}$, and $\frac{m-1}{m}$ on $S_Y$. Expressing $v^{(1)}$ via $a^{(j_0)}$ (weight $\frac{1}{m(n-1)} > 0$) and $b^{(j_0)}$ (weight $\frac{n-2}{m(n-1)} > 0$, valid for $n \ge 4$) sums to weight $1$, matches every coordinate, and every $a^{(j_0)}, b^{(j_0)} \in \{0,1\}^{1+n_0+m_0} \cap K$, giving $v^{(1)} \in N_+^{r-1}(K)$.
    - $v^{(0)} = \frac{1}{1-x} M(e_0 - e_{X_{i^*}})$ has $1 - x = D_{n-1,m}/D > 0$ and equals $z(S_X \setminus \{i^*\}, S_Y)$ identically on all coordinates; $|S_X \setminus \{i^*\}| = n - 1 \ge (r - 1) + 3$ and $|S_Y| = m \ge (r - 1) + 1$, so IH applies.
  - Case 2 ($k = Y_{j^*}$, $j^* \in S_Y$):
    - $u^{(1)} = \frac{1}{y} M e_{Y_{j^*}}$ has $y = D_{n,m-1}/D > 0$ and equals $z(S_X, S_Y \setminus \{j^*\})$ identically on all coordinates; $|S_X| = n \ge (r - 1) + 3$ and $|S_Y \setminus \{j^*\}| = m - 1 \ge (r - 1) + 1$, so IH applies.
    - $u^{(0)} = \frac{1}{1-y} M(e_0 - e_{Y_{j^*}})$ has $1 - y = n(n-1)/D > 0$ and entries $1$ on $\{0\} \cup T_Y \cup (S_Y \setminus \{j^*\})$, $0$ on $T_X \cup \{Y_{j^*}\}$, and $\frac{2}{n}$ on $S_X$. Uniform average over all $\binom{n}{2}$ pairs $\{a, b\} \subseteq S_X$ ($n \ge 4$) of integral vectors $c^{(a,b)} \in K$ matches every coordinate, giving $u^{(0)} \in N_+^{r-1}(K)$.
  - Boundary coordinates $k = 0$ and $T_X \cup T_Y$ follow immediately from $M e_0 = M e_{X_{i^*}} + M(e_0 - e_{X_{i^*}}) \in N_+^{r-1}(K)$ and $0 \in N_+^{r-1}(K)$.
  - Corollary 2.19 yields rank $\ge r + 1$ for both deriving $C \ge 0$ and eliminating $p_{n,m}$. Airtight.

### Section 4: Part 2 (Rank-1 $\mathrm{LS}_0$ Deduction Refutation, ll. 153–166)
- Verified non-commutatively for arbitrary real $\epsilon > 0$:
  $\frac{1}{\epsilon}\sum_{i=1}^n \bigl(g_i X_i + g_\epsilon X_i + (X_i^2 - X_i)\bigr) + g_{\mathrm{or}} X_1 + g_{\mathrm{or}}(1 - X_1) = -\sum_{i=1}^n X_i + (\sum_{i=1}^n X_i - 1) = -1$.
- Every quadratic term $Y_j X_i$ cancels in identical left-to-right order, all hypothesis multipliers ($\frac{1}{\epsilon}, 1$) are strictly positive, and the resulting inequality is $-1 \ge 0$ (equivalently $0 \ge 1$) in a single $N_0$-cut (rank 1 in $\mathrm{LS}_0 \subseteq \mathrm{LS} \subseteq \mathrm{LS}_+$). Airtight (including $m = 1$).

### Section 5: Part 3 (Polynomial Tree-Like $\mathrm{LS}_0$ Derivation, ll. 169–198)
- Verified non-commutatively for all $n \ge 3, m \ge 1$:
  - Node $0$ derives $H_0 = C + \sum_{i=1}^n X_i$ from initial axioms $g_{\mathrm{or}}$ and $1 - Y_j$ ($j \in [m]$) using $2(m + 1)$ literal-multiplied terms ($X_1, 1 - X_1$).
  - Node $k$ ($1 \le k \le n$) derives $H_k$ via $H_{k-1}(1 - X_k) + g_k X_k + \sum_{i=k+1}^n X_i X_k + 2(X_k^2 - X_k)$, where every $Y_j X_k$ and $X_i X_k$ cancels in identical non-commutative order, using $n - k + 2$ terms and $\lambda_{X_k} = 2$.
  - Tree-likeness: each non-initial $H_{k-1}$ ($1 \le k \le n$) is used strictly once; total $N_0$-cut nodes $= n + 1$; depth (rank) $= n + 1$; total lifted-axiom/hypothesis terms $= 2(m + 1) + \frac{1}{2}n(n + 3)$.
  - Bit-size: $O(n(n + m) + m \log m)$ (in fact $O(n(n+m))$, and $O(N^2 \log N)$ for $n = m + 2$). Since $C(p_{n,m}) < 0$, this also eliminates $p_{n,m}$ in polynomial tree-size. Airtight.

---

## 3. Minor Non-Blocking Notes

1. **Inequality count in Corollary (`PROOF.md` l. 58):** States $I_{m+2, m}$ has "$3N + 1$ inequalities", whereas the exact count is $1$ ($g_{\mathrm{or}}$) $+ n$ ($g_i$) $+ 2N$ (box constraints $0 \le X_i, Y_j \le 1$) $= 2N + n + 1 = 5m + 7 = \frac{5}{2}N + 2$ (strictly fewer than $3N + 1 = 6m + 7$; zero impact on any theorem or proof).
2. **Coefficient magnitude phrasing (`TARGET.md` l. 31, `PROOF.md` l. 56):** "maximum coefficient magnitude $\max(1, m - 1)$" applies to the derived inequalities $H_k$, while the $N_0$-cut square multipliers are $\lambda_k = 2$ (as stated accurately in `PROOF.md` l. 196).
3. **Summary phrasing (`TARGET.md` l. 27):** "all three questions in §3.5 and §7 above" refers to the three enumerated questions in `PROOF.md` ll. 6–8; as already disclaimed at `TARGET.md` l. 38 and `PROOF.md` l. 10, asymptotic tightness of Theorem 3.10 for $\mathrm{LS}_+$ refutations (and DAG-like $\mathrm{LS}_+$ lower bounds / set-cover & max-cut integrality gaps) remains open.

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-2`) and Gate 5 verification (`@coordinator`).

---

## 5. Lean 4 Formalization Fidelity Audit (`lean/OpenMath/PitassiSegerlind2007LsPlus.lean`): **PASS** (`audit-2`, `2026-12-12`)

- **Build & hygiene:** `lake build OpenMath.PitassiSegerlind2007LsPlus` exits `0` (0 errors, 0 proof warnings; only standard Lean v4.36.0 `mathlib` module-system import advisories). `rg` confirms **0** occurrences of `sorry`, `admit`, `axiom` (outside English `"lifted-axiom"` doc-comments), `native_decide`, `implemented_by`, or `extern`. Imported cleanly in `lean/OpenMath.lean` (l. 65).
- **Axiom check:** Independently ran `#print axioms` via `lake env lean --stdin` on all 14 main theorems (`NPlusCutWitness.sound`, `LSPlusDeriv.sound`, `TreeLS0Deriv.toLSPlusDeriv`, `homEval_targetC_p_nm`, `homEval_targetC_p_nm_neg`, `protMat_isPSD`, `zVec_mem_NPlusIter`, `point_mem_NPlusIter`, `no_lsPlus_deriv_targetC`, `no_lsPlus_elim_p_nm`, `rank1_ls0_deduction_refutation`, `rank1_lsPlus_deduction_refutation`, `treeLS0_deriv_targetC_bounds`, `pitassi_segerlind_tr07_107_disproof`): **every theorem depends exclusively on standard axioms $\subseteq \{\mathrm{propext}, \mathrm{Classical.choice}, \mathrm{Quot.sound}\}$**.
- **Primary-source fidelity (`TR07-107.pdf` Defs. 2.6–2.17, Thm. 2.18, §3.5, §7):** Exact, non-vacuous, completely self-contained formalization of homogenized cones `homCone`, non-commutative degree-$\le 2$ polynomials `NCQuad` (strict right-multiplication `mulVar`/`mulOneSubVar`), `N0CutWitness`, `NPlusCutWitness`, protection matrices `IsLSPlusProtectionMatrix`, `NPlusIter`, full syntactic `LS_+` soundness (`LSPlusDeriv.sound`), strictly tree-like `TreeLS0Deriv` with exact size/rank/term/coefficient-bound metrics (`cutNodes = n + 1`, `rank = n + 1`, `totalLiftedTerms = 2(m+1) + n(n+3)/2`, `coeffsBoundedBy (max 1 (m-1))`), rank-1 non-commutative `LS_0` deduction refutation for every $\varepsilon > 0$, explicit PSD protection matrix proof (`protMat_isPSD`) and `LS_+`-rank lower bound (`no_lsPlus_deriv_targetC`, `no_lsPlus_elim_p_nm`), and combined main corollary `pitassi_segerlind_tr07_107_disproof` ($n = m + 2, r = m - 1$). **PASS.**

