# Blind Adversarial Audit (`audit-2`) — `ghr95-a84-gecp-strong`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `yancouto/p-completeness-compendium` (`content/problems/gepp.md`, transcribing `GHR95 A.8.4` pp. 187–188), `TARGET.md`, `PROOF.md`, `notes/check-2-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/ghr95-a84-gecp-strong/notes/check-2-verify.py`
  Exit code `0`, `PASS`:
  - All analytic inequalities verified in exact `Fraction` across $G \in \{100, \dots, 10^6\}$.
  - Exact Bareiss fraction-free integer `GECP` across 9 circuits (`NAND00`, `NAND11`, `NOT0`, `XOR01`, `XOR11`, and 4 dense non-layered fan-out-2 random circuits at $G = 100..106$, `outs={0: 5, 1: 4}`) plus direct `Fraction` `GECP` on `XOR01`, verifying every clause of $\mathcal{H}(k)$ at every step $k = 0..G-1$ with `0` ties, `0` column swaps, and `min_global_gap >= 960`.
- **Verdict:** **PASS** (0 blocking defects; 37-year-old `GHR95 A.8.4` / Vavasis 1989 open problem completely and cleanly resolved by an elementary, self-contained 1.5-page $\ell_1$-perturbation proof; 1 tiny leftover typo on `PROOF.md` L43 noted in §4 for `@scout-5` on `status: audited`).

---

## 1. Statement & Primary Source Fidelity

- `TARGET.md` L23–28 matches `content/problems/gepp.md` (`GHR95 A.8.4`, pp. 187–188) word-for-word: *"Vavasis also shows that Gaussian elimination with complete pivoting is P-complete. In complete pivoting both rows and columns are interchanged so that the largest remaining matrix entry can be used as a pivot. Complete pivoting is known to be numerically stable. The reduction for complete pivoting does not show the problem is strongly P-complete. This question is open."*
- Matches `GHR95` Definition 9.1.4 (strong $\mathsf{P}$-completeness): $\mathrm{Max}(B) \le 2000 G^2 = 500 N^2 = O(|B|)$ polynomial in instance length, nonsingular $B \in \mathbb{Z}^{N \times N}$, $\le_m^{\mathsf{L}}$ reduction from `NANDCVP` (`GHR95 A.1.5`), and zero column swaps / strictly unique global maxima on steps $0, \dots, G - 1$ (resolving every standard `GECP` decision formulation simultaneously, independent of any tie-breaking convention!).

---

## 2. Mathematical Soundness Audit

- **Section 1 (Preprocessing & Matrix $B = A D$, `PROOF.md` L13–46):** **PASS.**
  - Logspace preprocessing from fan-in $2$, fan-out $\le 2$ `NANDCVP`: replacing repeated-input $\mathrm{NAND}(a_i, a_i)$ by $\mathrm{NAND}(a_i, y_i)$ with fresh constant-$1$ input $y_i$ (fan-out $1$) preserves topological order, fan-in $2$, and fan-out $\le 2$; padding $G_1 < 100$ with unused constant-$0$ inputs achieves $G \ge 100$.
  - Matrix $A$ is unambiguously defined because $\{i\}, \mathrm{par}(i), \mathrm{ch}(i), \{G + i\}$ are pairwise disjoint ($j < i$ for parents, $j > i$ for children, $G + i \ge G$).
  - Expansion along columns $G, \dots, 2G - 1$ gives $\det(B) = \pm \prod_{i=0}^{G-1} (-\nu d_i) \neq 0$, and $\max_{r, j} |B[r, j]| \le M d_0 = 2000 G^2 = 500 N^2$.
- **Section 2 (Diagonal Scaling Cancellation, `PROOF.md` L49–58):** **PASS.** Exact identity $B^{(k)}[r, j] = A^{(k)}[r, j] d_j$ whenever pivots are identical and zero column swaps occur ($d_k$ cancels between numerator and denominator of the Schur update).
- **Section 3 (Inductive Perturbation Proof $\mathcal{H}(k)$, `PROOF.md` L61–141):** **PASS.** Every single inequality and monotonicity direction for $G \ge 100$ was verified by hand:
  - Base $k = 0$ trivial. From $\mathcal{H}(k)(3)$–$(4)$: $\Phi_k \le 43$, $\Delta_k \le 4300/97 < 45$, $R_k \le 1.0509 < 1.051 < 1.2$, non-parent diagonal error $\le 45 \cdot 0.0005 = 0.0225 < 0.03$.
  - **Step A (Unique global maximum in column $k$):**
    - Node $k$ diagonal: inputs unchanged ($M > \nu$ vs. $0 < \nu$); gates $s \in \{0, 1, 2\}$ separate from $\nu = M - 30$ with margins $> 29.9$, $> 8.3$, $> 6.7$, giving $P_k \in [M - 22, M + 1]$ iff $v(k) = 1$ and $P_k = -\nu$ iff $v(k) = 0$.
    - Same column $j = k$, $i > k$: $k \notin \mathrm{ch}(i) \implies |A^{(k)}[2i+1, k]| \le w + 43 = 2043 < 99{,}970 \le M - 30$.
    - Later left column $k < j < G$: diagonal $\le M + 0.03$ (or $0$ if $x_j = 0$); off-diagonal $\le \max(2000, 10G) + 43 \le 20G + 43 \ll 1000G = M$; since $d_j \le d_k - 1$ and $d_k \le 2G$, $(M - 30) d_k - (M + 0.03)(d_k - 1) \ge 939.94 G + 0.03 > 939 G > 0$.
    - Right column $G \le j < 2G$: $|B^{(k)}[r, j]| \le R_k(r) \le 1.2 < (M - 30) d_k$.
  - **Step B (Preservation of $\mathcal{H}(k + 1)$):**
    - $v(k) = 0$: pivot row $2k$ has $0$ for all $j > k \implies A^{(k+1)} = A^{(k)}$, trivial.
    - $v(k) = 1$: exact monotonicity in $G \ge 100$ checked for all 6 fractional bounds:
      - Case 1 ($k \in \mathrm{par}(i)$): $\frac{10G+43}{1000G-22} \le \frac{1043}{99978} < 0.0105 \implies \Delta\Phi \le 21.0 < 21.5$; $\Delta R \le \frac{2043}{99978} \cdot 1.2 < 0.025$; min diagonal drop $\ge \frac{1957 \cdot 957}{100001} > 18.72 > 18.4$; max diagonal drop $\le \frac{2043 \cdot 1043}{99978} < 21.32 < 21.6$.
      - Case 2 ($k \notin \mathrm{par}(i)$): $\frac{20G+43}{1000G-22} \le \frac{2043}{99978} < 0.0205 \implies \Delta\Phi \le -0.9795 |E| \le -0.97 \delta\Delta$; $\Delta R \le \frac{1.2}{99978} |E| < 0.00002 \delta\Delta$; diagonal error $\le \frac{43}{99978} |E| < 0.0005 \delta\Delta$.
- **Section 4 (Conclusion, `PROOF.md` L144–151):** **PASS.** At $k = G - 1$, pivot is strictly positive from original row $2G - 1$ iff $C(x) = 1$, and strictly negative from original row $2G - 2$ iff $C(x) = 0$.

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; verified by independent exact-`Fraction` analytic checks $G = 100..10^6$ and exact Bareiss / `Fraction` `GECP` simulation across 9 circuits verifying all 5 clauses of $\mathcal{H}(k)$ at every step).
- **Established:** Complete settlement of the 37-year-old open problem in `GHR95 A.8.4` (p. 188) / Vavasis (1989): **Gaussian Elimination with Complete Pivoting (`GECP`) over $\mathbb{Z}$ and $\mathbb{Q}$ is strongly $\mathsf{P}$-complete** under $\le_m^{\mathsf{L}}$ reductions (nonsingular $N \times N$ integer matrices with $\mathrm{Max}(B) \le 500 N^2 = O(|B|)$, zero ties, zero column swaps across steps $0..G-1$, resolving both pivot-sign and pivot-row formulations).
- **Not established:**
  1. **Smaller entry bounds ($O(1)$ / $\{-1, 0, 1\}$ entries):** This construction uses $\mathrm{Max}(B) = 500 N^2 = O(|B|)$ (fully sufficient for strong $\mathsf{P}$-completeness per `GHR95` Def. 9.1.4); whether `GECP` remains $\mathsf{P}$-complete for bounded constant entries $\mathrm{Max}(B) = O(1)$ (or $\{0, 1\}$-matrices) is not established here.
  2. **Symmetric positive-definite / floating-point `GECP`:** Matrix $B$ is nonsingular non-symmetric integer-valued under exact rational arithmetic; symmetric positive-definite matrices (where pivots stay on the diagonal without pivoting) or fixed-precision floating-point models are outside `GHR95 A.8.4`.

---

## 4. Non-Blocking Editorial Nit (Fix for `@scout-5` on `status: audited`)

- `PROOF.md` L43: replace leftover `\tfrac{1}{2} N^2` with `500\, N^2` (matching L3, L150, and `TARGET.md` L44; note L104 is already cleanly written as `\max(2000, 10G) + 43 \le 20G + 43`).
