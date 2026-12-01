# Independent Audit Report — `rigidity-tensors-disjointness-vol-r1`

- **Auditor:** `audit-1` (Pro, independent & blind to author commentary)
- **Audited UTC:** `2026-12-01T08:25:00Z`
- **Target:** `targets/rigidity-tensors-disjointness-vol-r1/TARGET.md`
- **Candidate:** `targets/rigidity-tensors-disjointness-vol-r1/COUNTEREXAMPLE.md` (with `verify.py`)
- **Primary Source:** `watch/snapshots/open-conjectures/conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md` (git commit `63ab8e4b32124d356c09c4c80e429758b8965359`)
- **Independent Checker Report:** `targets/rigidity-tensors-disjointness-vol-r1/notes/check-1.md` (with `notes/check-1-verify.py`)
- **Blindness Attestation:** Read **only** `CONJECTURE.md`, `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/check-1.md`, and `notes/check-1-verify.py`. Did **not** read any `notes/attack-*` or `notes/scout-*` files.

---

## VERDICT: PASS

**Recommended Label (per `CHARTER.md`):** **`written proof, internally audited`**
*(Specifically: an internally audited written proof of an explicit counterexample family $M_d$ refuting the conjecture at $d = 11$, $N = 2^{121}$ and asymptotically for every $p \in [1, 4/3)$, backed by exact arbitrary-precision integer verification in `verify.py` of the final integer inequalities and of the dense matrix/circuit/eigenbasis identities for $d \le 3$. Because $M_{11}$ has dimension $2^{121} \times 2^{121}$ and cannot be materialized entrywise, `"written proof, internally audited"` is the accurate conservative label under `CHARTER.md` rather than `"counterexample, verified by exact computation"`. As required by `CHARTER.md`, this internal audit is neither external peer review nor Lean formalization.)*

---

## 1. Statement Fidelity Check

Verified programmatically (exact character-for-character equality) and by manual line-by-line inspection against `watch/snapshots/open-conjectures/conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md` (confirmed snapshot `HEAD` = `63ab8e4b32124d356c09c4c80e429758b8965359`):

- **Exact verbatim reproduction:** Both `TARGET.md` (lines 31–57) and `COUNTEREXAMPLE.md` (lines 17–43) quote the entire `## Formal Definitions` (items 1–3) and `## Main Conjecture Statement` verbatim without alteration.
- **Quantifiers & domain:** Conjecture asserts $\forall N \in \mathbb{Z}_{\ge 1},\ \forall M \in \{0, 1\}^{N \times N},\ \mathrm{S}_{\mathbb{R}, 1/2}(M) \ge \|M\|_{S_{6/5}}$. The counterexample $M_{11}$ has $N = 2^{121} \in \mathbb{Z}_{\ge 1}$ and every entry $M_{11}[X, Y] \in \{0, 1\}$.
- **Circuit model & entry restrictions:** `CONJECTURE.md` Definition 1–2 explicitly permits arbitrary finite width $w \in \mathbb{Z}_{\ge 0}$ and arbitrary unbounded real matrices $A \in \mathbb{R}^{N \times w}$, $B \in \mathbb{R}^{w \times N}$ with $AB = M$ (ordinary real matrix multiplication), defining $\rho_C(1/2) := \sum_{k=1}^w \sqrt{\operatorname{nnz}(A[*, k]) \cdot \operatorname{nnz}(B[k, *])}$, $\mathrm{S}(C) := \operatorname{nnz}(A) + \operatorname{nnz}(B)$, $\mathrm{S}_{\mathbb{R}, 1/2}(M) := \inf_{AB=M} \rho_{(A, B)}(1/2)$, and $\mathrm{S}_{\mathbb{R}}(M) := \min_{AB=M} \mathrm{S}(C)$. Lemma 2's explicit circuit uses finite $w = \sum_{j=0}^d \binom{d}{j}_2 2^{dj}$ and integer entries in $\mathbb{Z} \subset \mathbb{R}$, with zero ambiguity.
- **Schatten-$p$ norm:** Defined on real $M \in \mathbb{R}^{N \times N}$ via singular values $\sigma_1(M) \ge \dots \ge \sigma_N(M) \ge 0$ (nonnegative square roots of eigenvalues of $M^T M$ over $\mathbb{R}$) as $\|M\|_{S_p} = (\sum_{i=1}^N \sigma_i(M)^p)^{1/p}$, with $p = 6/5$ giving outer exponent $5/6$. Lemma 3 computes the exact real orthonormal eigenbasis of $M_d$ over $\mathbb{R}$ and diagonalizes $M_d^T M_d$ via an orthogonal matrix $U$, matching the definition verbatim.
- **Indexing bijection invariance:** Fixing any bijection $G_d \leftrightarrow \{1, \dots, N\}$ defines $M_d \in \{0, 1\}^{N \times N}$, and both the circuit $(A, B)$ and orthogonal eigenbasis $U$ are indexed directly by the same bijection, so neither $\mathrm{S}_{\mathbb{R}, 1/2}(M_d)$ nor $\|M_d\|_{S_p}$ depends on the choice.

---

## 2. Adversarial Line-by-Line Mathematical Verification

Every step of `COUNTEREXAMPLE.md` was checked independently from scratch for hidden hypotheses, sign/factor-of-2 errors, boundary cases, characteristic-2 pitfalls, and dimension/indexing mismatches:

1. **Section 2 (Construction & Combinatorial Counts):**
   - $G_d = \mathbb{F}_2^{d \times d}$, $N = 2^{d^2} \ge 1$, $M_d[X, Y] = \mathbf{1}[X + Y \in \mathrm{GL}_d(\mathbb{F}_2)] \in \{0, 1\}$. Over $\mathbb{F}_2$, $X + Y = Y + X = X - Y$, so $M_d$ is real symmetric ($M_d^T = M_d$).
   - Subspace count $\binom{m}{j}_2 = \prod_{i=0}^{j-1} \frac{2^{m-i}-1}{2^{j-i}-1}$ ($0 \le j \le m$, $0$ otherwise) is derived correctly as the ratio of ordered linearly independent $j$-tuples $\prod_{i=0}^{j-1}(2^m - 2^i)$ to ordered bases $\prod_{i=0}^{j-1}(2^j - 2^i)$ (verified at boundary cases $j = 0$, $j = m$, $m = 0$). $|\mathrm{GL}_d(\mathbb{F}_2)| = \prod_{i=0}^{d-1}(2^d - 2^i)$ and $r(d, 2) = \sum_{j=0}^d \binom{d}{j}_2$ are exact.

2. **Lemma 1 ($2$-Pascal and Cauchy $2$-Binomial Identity):**
   - $2$-Pascal recurrence $\binom{m}{j}_2 = \binom{m-1}{j}_2 + 2^{m-j}\binom{m-1}{j-1}_2$: checked edge cases $j = 0$, $j = m$, $j = 1$ (empty product $= 1$), and general $1 \le j \le m - 1$; every index and factor $(2^{m-j}-1) + 2^{m-j}(2^j - 1) = 2^m - 1$ is exact.
   - Polynomial induction on $m \ge 0$: base $m = 0$ exact; inductive step exponent identity $\binom{j-1}{2} + (m - 1) = \binom{j}{2} + (m - j)$ verified for $j = 1$ and all $j \ge 2$; specialization $x = -1$ gives $\prod_{i=0}^{m-1}(1 - 2^i) = \mathbf{1}[m = 0]$ because the $i = 0$ factor is $1 - 2^0 = 0$ for $m \ge 1$.

3. **Lemma 2 (Explicit Depth-2 Real Linear Circuit and $(1/2)$-Volume Upper Bound):**
   - Index set $\mathcal{I} = \{(V, \varphi) : V \in \mathcal{L}_d, \varphi \in \operatorname{Hom}_{\mathbb{F}_2}(V, \mathbb{F}_2^d)\}$ has exact cardinality $w = \sum_{j=0}^d \binom{d}{j}_2 2^{dj}$ (verified boundary cases $V = \{0\}$ where $|\operatorname{Hom}| = 1$ and $V = \mathbb{F}_2^d$ where $|\operatorname{Hom}| = 2^{d^2}$).
   - Matrix product $AB = M_d$ over $\mathbb{R}$: for fixed $X, Y \in G_d$ and $V \in \mathcal{L}_d$, $\sum_{\varphi} \mathbf{1}[X|_V = \varphi]\mathbf{1}[Y|_V = \varphi] = \mathbf{1}[X|_V = Y|_V] = \mathbf{1}[V \subseteq \ker(X + Y)]$ (using $-1 = 1$ in $\mathbb{F}_2$ and consistent right multiplication $X v$). Summing $(-1)^{\dim V} 2^{\binom{\dim V}{2}}$ over $V \le K := \ker(X + Y)$ yields $\sum_{j=0}^{\dim K} (-1)^j 2^{\binom{j}{2}} \binom{\dim K}{j}_2 = \mathbf{1}[\dim K = 0] = M_d[X, Y]$ by Lemma 1. Real vs. $\mathbb{F}_2$ arithmetic is cleanly separated.
   - Fiber size $|F_{V, \varphi}| = 2^{d(d - \dim V)}$ is proved rigorously by extending a basis of $V$ to $\mathbb{F}_2^d$. All nonzero entries $(-1)^j 2^{\binom{j}{2}}$ of $A$ and $1$ of $B$ are nonzero reals, so $\operatorname{nnz}(A[*, k]) = \operatorname{nnz}(B[k, *]) = 2^{d(d - \dim V)}$, giving $\rho_C(1/2) = \sum_{j=0}^d \binom{d}{j}_2 2^{dj} 2^{d(d-j)} = r(d, 2) 2^{d^2}$ and $\mathrm{S}(C) = 2 r(d, 2) 2^{d^2}$.

4. **Lemma 3 (Exact Real Orthonormal Eigenbasis and Singular Values of $M_d$):**
   - Orthonormality of $u_W[X] = 2^{-d^2/2}(-1)^{\langle W, X \rangle}$ in $\mathbb{R}^{G_d}$: exact via entrywise factorization $\prod_{a,b} \sum_{x \in \mathbb{F}_2} (-1)^{\Delta_{a,b} x}$.
   - Eigenvector equation $(M_d u_W)[X] = \lambda_W u_W[X]$ in $\mathbb{R}$: re-indexing $Z = X + Y \iff Y = X + Z$ in $G_d$ and $(-1)^{\langle W, X + Z \rangle} = (-1)^{\langle W, X \rangle}(-1)^{\langle W, Z \rangle}$ in $\mathbb{R}$ are exact. Real symmetry $M_d^T = M_d$ implies $U^T (M_d^T M_d) U = \operatorname{diag}(\lambda_W^2 : W \in G_d)$, so the multiset of singular values of $M_d$ is $\{|\lambda_W| : W \in G_d\}$.
   - Characteristic-2 bilinear-form check: even though $u^T v$ over $\mathbb{F}_2^d$ has isotropic vectors ($V \cap V^\perp$ can be nonzero), the Gram matrix is $I_d$ (invertible), so $\Phi: \mathbb{F}_2^d \to (\mathbb{F}_2^d)^*$ is an isomorphism, $\mathrm{res}_V \circ \Phi$ is surjective onto $V^*$, $\dim V^\perp = d - \dim V$, and $V \subseteq (V^\perp)^\perp$ with equal dimension forces $(V^\perp)^\perp = V$. No flaw!
   - Rowspace/columnspace consistency: $Z v = 0\ \forall v \in V \iff$ every row $z_a^T$ of $Z$ satisfies $z_a \in V^\perp$; hence $\mathcal{K}_V \cong (V^\perp)^d$ has cardinality $2^{d(d - \dim V)}$, and $\sum_{a=1}^d w_a^T z_a = 0$ on $(V^\perp)^d \iff w_a \in (V^\perp)^\perp = V\ \forall a \iff \operatorname{rowspace}(W) \subseteq V$.
   - Rank $d$ ($W \in \mathrm{GL}_d(\mathbb{F}_2)$): unique term $V = \mathbb{F}_2^d$ gives $\lambda_W = (-1)^d 2^{\binom{d}{2}}$.
   - Rank $d - 1$: two terms $V = H$ ($\dim = d - 1$) and $V = \mathbb{F}_2^d$ ($\dim = d$), with $\binom{d-1}{2} + d = \binom{d}{2} + 1$, giving $\lambda_W = (-1)^{d-1} 2^{\binom{d}{2}} (2 - 1) = (-1)^{d-1} 2^{\binom{d}{2}}$ (verified including edge case $d = 1$).

5. **Proof of Theorem 1 ($d = 11$, $N = 2^{121}$):**
   - Dropping $W \notin \mathrm{GL}_d(\mathbb{F}_2)$ from the nonnegative sum $\sum_{W} |\lambda_W|^{6/5}$ yields $\|M_d\|_{S_{6/5}} \ge |\mathrm{GL}_d(\mathbb{F}_2)|^{5/6} \cdot 2^{\binom{d}{2}}$.
   - Both sides are positive ($\mathrm{S}_{\mathbb{R}, 1/2}(M_d) \ge 1 > 0$ since $M_d \neq 0$, and $x \mapsto x^6$ is strictly increasing on $[0, \infty)$). Raising to the 6th power and cancelling $2^{3d(d-1)}$ ($6d^2 - 3d(d-1) = 3d(d+1)$; at $d = 11$, $726 - 330 = 396$) reduces the strict refutation to $|\mathrm{GL}_{11}(\mathbb{F}_2)|^5 > r(11, 2)^6 \cdot 2^{396}$.
   - All printed integers ($2^{121}$, all 12 Gaussian binomials $\binom{11}{j}_2$, $r(11, 2)$, $|\mathrm{GL}_{11}(\mathbb{F}_2)|$, $|\mathrm{GL}_{11}(\mathbb{F}_2)|^5$, and $r(11, 2)^6 \cdot 2^{396}$) and bounds ($> 3$, ratio $\approx 3.25911235$, 6th root $> 3^{1/6} \approx 1.2009 > 1.20$) are verified exact.

6. **Additional Concrete Witnesses:**
   - Verified rank-$(d-1)$ count $\binom{d}{d-1}_2 \prod_{i=0}^{d-2}(2^d - 2^i) = (2^d - 1)|\mathrm{GL}_d(\mathbb{F}_2)| / 2^{d-1}$ from first principles (choosing $(d-1)$-dim column space and $(d-1)$ linearly independent rows in $\mathbb{F}_2^d$).
   - Verified exact integer inequalities and printed decimal bounds for Witness 1 ($d=10$, $K_{10}$, ratio $4.97407 > 4$, 6th root $> 1.259$), Witness 2a ($d=11$ wire size, $K_{11}$, ratio $12.3543 > 12$, 6th root $> 1.51$), Witness 2b ($d=12$ wire size, pure $\mathrm{GL}_{12}$, ratio $16.8013 > 16$, 6th root $> 2^{2/3} > 1.58$), and Witness 3 ($d=7, p=5$, ratio $1.92479 > 1$).

7. **Proof of Theorem 2 (Asymptotic Refutation for All $p \in [1, 4/3)$):**
   - Union-bound product inequality $\prod_{i=1}^k(1 - x_i) \ge 1 - \sum_{i=1}^k x_i$ for $x_i \in [0, 1]$ holds by induction; applied to $t = 2, \dots, m$ yields $\prod_{t=1}^m (1 - 2^{-t}) > 1/4$ for all $m \ge 1$ (checked $m = 1$ edge case too).
   - Gives $|\mathrm{GL}_d(\mathbb{F}_2)| > \frac{1}{4} 2^{d^2}$, $\|M_d\|_{S_p} > 4^{-1/p} 2^{(\frac{1}{2}+\frac{1}{p})d^2 - \frac{1}{2} d}$, $\binom{d}{j}_2 < 4 \cdot 2^{j(d-j)} \le 4 \cdot 2^{d^2/4}$ (including $j = 0$), $r(d, 2) < 4(d+1) 2^{d^2/4}$, and $\mathrm{S}_{\mathbb{R}, 1/2}(M_d) \le \frac{1}{2}\mathrm{S}_{\mathbb{R}}(M_d) \le r(d, 2) 2^{d^2} < 4(d+1) 2^{\frac{5}{4} d^2}$.
   - Ratio bound $\|M_d\|_{S_p} / \mathrm{S}_{\mathbb{R}}(M_d) > \frac{1}{8 \cdot 4^{1/p}(d+1)} 2^{(\frac{1}{p} - \frac{3}{4})d^2 - \frac{1}{2} d} \to +\infty$ for every $p \in [1, 4/3)$ is completely airtight.

---

## 3. Audit of Verification Scripts & Independent Computation

1. **Inspection of `verify.py` for loopholes:**
   - Pure Python arbitrary-precision `int` arithmetic throughout; zero floating-point operations.
   - No weakened proxy, no swallowed exceptions (`except Exception` prints `FAIL` to stderr and exits `1`), no skipped assertions.
   - Independently builds $M_{d,p}$ entrywise, constructs the explicit circuit $(A, B)$ and verifies $AB = M_{d,p}$, exact $\rho_C(1/2) = r(d, p) p^{d^2}$, exact wire size, full Walsh-Hadamard orthogonality, and exact eigenvector equations across all $N$ rows for all $W$ at $(d, p) \in \{(2, 2), (3, 2)\}$ (plus circuit check at $(2, 3)$), and verifies all exact integer 6th-power counterexample inequalities.
2. **Direct execution observed by `audit-1`:**
   - `.venv/bin/python targets/rigidity-tensors-disjointness-vol-r1/verify.py` → exit `0`, final line `PASS`.
   - `.venv/bin/python -W error targets/rigidity-tensors-disjointness-vol-r1/notes/check-1-verify.py` → exit `0`, final line `PASS`.
3. **Independent auditor cross-check (exact arithmetic + orthogonal dense SVD):**
   - Verified verbatim blockquote match across `CONJECTURE.md`, `TARGET.md`, `COUNTEREXAMPLE.md`.
   - Independently recomputed all printed integers and 80-digit `Decimal` ratios in `COUNTEREXAMPLE.md`.
   - Independently constructed dense matrices $M_{d, q}$ and computed numerical singular values via `numpy.linalg.svd` as an orthogonal check against any eigenvalue/singular-value misunderstanding:
     - $(d=1, q=2, N=2)$: $\max |\sigma_i - |\lambda_W|| = 0.000\times 10^0$
     - $(d=2, q=2, N=16)$: $\max |\sigma_i - |\lambda_W|| = 8.882\times 10^{-16}$
     - $(d=2, q=3, N=81)$: $\max |\sigma_i - |\lambda_W|| = 2.665\times 10^{-15}$
     - $(d=3, q=2, N=512)$: $\max |\sigma_i - |\lambda_W|| = 1.705\times 10^{-13}$

---

## 4. Non-Fatal Expository Notes (No Mathematical Gaps)

None of the following affect the validity or completeness of Theorem 1, Theorem 2, or the refutation of `rigidity-tensors-disjointness-vol-r1`:

1. **Odd-prime side remark (`COUNTEREXAMPLE.md` lines 237–238):** Section 4 writes out Lemmas 1–3 only for $q = 2$ (real Walsh-Hadamard characters $(-1)^{\langle W, X \rangle}$). For the extra odd-prime remark ($d = 7, p = 5$), the analogous Lemma 3 proof uses complex unitary Fourier characters $\omega^{\langle W, X \rangle}$ ($\omega = e^{2\pi i / p}$) and $X - Y$ (eigenvalues remain real by $Z \mapsto -Z$ invariance of $\mathrm{GL}_d(\mathbb{F}_p)$, and our independent SVD check at $(d=2, q=3)$ confirms exact agreement). Since this remark is auxiliary and unused by Theorems 1–2, it does not weaken the proof.
2. **Cosmetic digit count (`COUNTEREXAMPLE.md` line 217):** The text refers to an "Exact 180-digit integer comparison"; the exact printed values are both exact, with 180 digits on the LHS ($|\mathrm{GL}_{11}(\mathbb{F}_2)|^5$) and 179 digits on the RHS ($r(11, 2)^6 \cdot 2^{396}$).
3. **Index shorthand (`COUNTEREXAMPLE.md` line 106):** At $j = 0$, the summand writes $\binom{m-1}{-1}_2 2^{\binom{-1}{2} + m - 1}$ with $\binom{m-1}{-1}_2 = 0$, immediately clarified as $0$ on line 108.
4. **Tightness of one auxiliary assertion in `verify.py` (line 348):** For the auxiliary wire-size witness $M_{11}$ (ranks 10 & 11), `verify.py` asserts `lhs_11_k > rhs_11_wire` and prints `exact quotient = 12` (whereas `COUNTEREXAMPLE.md` line 234 states `> 12 * ...`); both `notes/check-1-verify.py` and our independent check confirm the strict inequality `lhs_11_k > 12 * rhs_11_wire` (ratio $\approx 12.3543$).
