# Adversarial Audit Report: `urabe-1606.04680-pbwa-fair-sim-decidability`

- **Auditor:** `audit-4` (blind Pro audit)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`**

## Executive Summary

We audited [TARGET.md](file:///Users/kolin/Documents/open-math/targets/urabe-1606.04680-pbwa-fair-sim-decidability/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/urabe-1606.04680-pbwa-fair-sim-decidability/PROOF.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/urabe-1606.04680-pbwa-fair-sim-decidability/verify.py) against the primary source `arXiv:1606.04680v4` (Urabe & Hasuo, *LMCS* **13**(3:20)2017, `buechiSimulationJourn.tex`) and ran both the target verification script and an independent zero-shared-code exact-rational verification suite.

All main theorems (**Theorem 1**, **Corollary 1**, and **Corollary 2**) and their proofs are **mathematically sound, complete, and faithful to the primary source**:
- The open question in §7.1 (p. 42, `buechiSimulationJourn.tex:7597–7601`) and all definitions (Definitions 4.1 and 4.12, Example 4.14) match the primary source verbatim.
- Every step of Theorem 1 ($\implies$ support-jump compaction, geometric damping, and $W_{11} \to A_{11}$ lift at $K' = |Y_1||X| + 1$; $\Longleftarrow$ geometric damping + affine interpolation $s_m = 1 - (1 - \lambda/2)^m$ to $\alpha = \omega$) holds with exact constants across all edge cases ($K = 0$, $\alpha = 0$, finite $\alpha \ge 1$, $L = 0$, strict $W_{11} < A_{11}$, $X_1 = \emptyset$, $X_2 = \emptyset$, $Y_1 = \emptyset$, $Y_2 = \emptyset$, $\Sigma = \emptyset$).
- Corollary 1's greatest-support pruning algorithm is sound, complete, and runs in polynomial time (`PTIME`) for rational finite-state PBWAs (including polynomial bit-length of the uniformly averaged rational witness $\bar A$).
- Corollary 2's $\exists\mathrm{FO}(\mathbb{R})$ encoding cleanly establishes decidability in `PSPACE` for real-algebraic weights (Tarski–Seidenberg; Canny 1988).
- [verify.py](file:///Users/kolin/Documents/open-math/targets/urabe-1606.04680-pbwa-fair-sim-decidability/verify.py) is AST-pure (zero floats, complex, or `ast.Div`), passes all checks, and agrees 100% with our independent `fractions.Fraction` solver across cascading multi-round pruning, degenerate cases, reactive PBWAs, and 24 random rational PBWA pairs cross-checked against exact Büchi language probabilities $L(\mathcal{X})(\{a^\omega\}) \le L(\mathcal{Y})(\{a^\omega\})$.

*(Three minor non-blocking exposition notes are recorded in §4 below; none affects any theorem, proof step, complexity bound, or verification check.)*

---

## 1. Primary-Source Verification (`arXiv:1606.04680v4`)

Fetched and unpacked `https://arxiv.org/e-print/1606.04680` (`buechiSimulationJourn.tex`, LMCS 13(3:20)2017, submitted Mar. 29, 2017, published Sep. 06, 2017; verified at lines 8–10):

- **Exact open problem (§7.1, `buechiSimulationJourn.tex:7597–7601`):**
  > "On decidability and complexity, while the obtained simulation notion for NBTAs is decidable if the state spaces are finite, the decidability of that for PBWAs is still open even for finite-state systems."
  Exact verbatim match with `TARGET.md` and `PROOF.md`.
- **Definition 4.1 (PBWA, `buechiSimulationJourn.tex:2179–2196`):** Quintuple $(X, \Sigma, M, \iota, \mathrm{Acc})$ with substochastic $M(a) \in [0, 1]^{X \times X}$ ($\sum_{a, x'} M(a)_{x,x'} \le 1$) and $\iota \in [0, 1]^X$ ($\sum_x \iota_x \le 1$). Exact match.
- **Definition 4.12 (Fair simulation for PBWAs, `buechiSimulationJourn.tex:2675–2794`):** Checked matrix dimensions, multiplication directions ($\iota_X \le \iota_Y A$, $A M_X(a) \le M_Y(a) A$), block decompositions ($X_1 = X \setminus \mathrm{Acc}_X, X_2 = \mathrm{Acc}_X, Y_1 = Y \setminus \mathrm{Acc}_Y, Y_2 = \mathrm{Acc}_Y$), and all clauses (1), (2), (3a)–(3e), including the crucial observation that (3e) requires $(A^{(\omega)}_{12})_{y,x} = \sup_{n<\omega} (A^{(n)}_{12})_{y,x}$ without constraining $A^{(\omega)}_{11}$ to equal $\sup_{n<\omega} A^{(n)}_{11}$. Exact match.
- **Example 4.14 (`buechiSimulationJourn.tex:2942–2970`):** State sets, transitions, initial distributions, $A = \frac{1}{2}\mathbf{1}_{2\times 2}$, and sequences $A^{(i)}_{11} = A^{(i)}_{12} = \frac{1}{2} - 2^{-i-1}$ match `PROOF.md` §4 and `verify.py`.

---

## 2. Step-by-Step Proof Verification

### Theorem 1 (Exact Finite Linear Characterization at $K' = |Y_1||X| + 1$)

- **Equation (1):** From $A M_X(a) \le M_Y(a) A$ restricted to $Y_1$-rows and nonnegativity of $A_{11}, A_{12}, M_{X,1}(a), M_{X,2}(a)$, both $A_{11} M_{X,1}(a) \le R_A(A_1, a)$ and $A_{12} M_{X,2}(a) \le R_A(A_1, a)$ follow immediately. Verified.
- **Direction ($\implies$):**
  - Edge cases $K = 0$, $\alpha = 0$, and $1 \le \alpha < \omega$ (padding to $\alpha = \omega$ using (3d) at $\alpha - 1$ and monotonicity of $R_A$): all verified.
  - **Step 1 (Support-jump compaction):** Since $S_n = \mathrm{supp}(A^{(n)}_1)$ is increasing in $Y_1 \times X$ (cardinality $K$), there are $L \le K$ strict jumps $0 = n_0 < n_1 < \dots < n_L$ with $S_{n_{d+1}-1} = S_{n_d}$ and $S_{n_L} = \mathrm{supp}(W_1)$. The ratio bound $A^{(n_{d+1}-1)}_1 \le \lambda_d^{-1} A^{(n_d)}_1$ holds even when $S_{n_d} = \emptyset$ ($\lambda_d = 1$), the inductive weights $\mu_0 = \frac{1}{2}, \mu_{d+1} = \min(2^{-d-2}, \frac{1}{2}\mu_d \lambda_d)$ satisfy $\mu_j > 0$, $\mu_j \lambda_{j-1}^{-1} \le \mu_{j-1}$, and $\sum_{j=0}^d \mu_j \le 1 - 2^{-d-1} < 1$, and both $L = 0$ and $L \ge 1$ padding cases preserve (S1)–(S4) and $\mathrm{supp}(Y^{(K)}) = \mathrm{supp}(W_1)$. Verified.
  - **Step 2 (Geometric damping):** $Z_*^{(d)} = \frac{1}{8}\sum_{j=0}^d 2^{-j} Y^{(j)}$ has weight sum $\frac{1}{8}(2 - 2^{-d}) < \frac{1}{4}$, and index shift $i = j - 1$ gives $(Z_*^{(d+1)})_{12} M_{X,2}(a) \le \frac{1}{2} M_{Y,11}(a) Z_*^{(d)} + \frac{1}{8}(1 - 2^{-d-1}) C_A(a) \le \frac{1}{2} R_A(Z_*^{(d)}, a)$. At $d = K - 1$ ($K \ge 1$), monotonicity yields (5), and $\lambda \in (0, 1/8]$ gives $Z_*^{(K)} \ge \lambda W_1$ (hence $(Z_*^{(K)})_{12} \ge \lambda A_{12}$). Verified.
  - **Step 3 (Lifting $W_{11}$ to $A_{11}$ at $K' = K + 1$):** Setting $Z^{(d)} = \frac{1}{2} Z_*^{(d)}$ ($0 \le d \le K$) and $Z^{(K+1)} = (\frac{1}{2}(Z_*^{(K)})_{11} + \frac{\lambda}{2} A_{11} \mid (Z_*^{(K)})_{12})$ satisfies $Z^{(K+1)} \le (\frac{3}{16} A_{11} \mid \frac{1}{4} A_{12}) \le A_1$; in (S3) at $d = K + 1$, $\frac{1}{2}(Z_*^{(K)})_{12} + \frac{\lambda}{2} A_{12} \le (Z_*^{(K)})_{12} = Z^{(K+1)}_{12}$ and $\frac{1+\lambda}{2} \le \frac{9}{16} < 1$; in (S4) at $d = K$, (5) gives $(Z_*^{(K)})_{12} M_{X,2}(a) \le \frac{1}{2} R_A(Z_*^{(K)}, a) \le R_A(\frac{1}{2} Z_*^{(K)}, a) = R_A(Z^{(K)}, a)$; and (S5) holds on both $X_1$ and $X_2$ blocks. Verified.
- **Direction ($\Longleftarrow$):**
  - Damping $Z_*^{(d)} = \frac{1}{8}\sum_{j=0}^d 2^{-j} Z^{(j)}$ ($0 \le d \le K'$) gives (6) at $d = K' - 1 \ge 1$ and $Z_*^{(K')} \ge \lambda A_1$, hence (7) $R_A(Z_*^{(K')}, a) \ge \lambda R_A(A_1, a)$.
  - Interpolating $A^{(K'+m)}_1 = (1 - s_m) Z_*^{(K')} + s_m A_1$ with $s_m = 1 - (1 - \lambda/2)^m$ satisfies $s_0 = 0$ (continuity at $K'$), $s_{m+1} - s_m = \frac{\lambda}{2}(1 - s_m) > 0$, monotonicity, (3a), (3b) (by convexity of (3b)), (3c), (3d) (combining Display 1 $\ge \frac{\lambda}{2}(1-s_m) R_A(A_1, a)$ and Display 2 $\le \frac{\lambda}{2}(1-s_m) R_A(A_1, a)$), and (3e) (and in fact $\sup_{n<\omega} A^{(n)}_1 = A_1$ on both blocks!). Verified.

### Corollary 1 (`PTIME` for Rational PBWAs)

- Greatest-support pruning over compact rational polytopes $\mathcal{P}(S)$ ($N_{\mathrm{var}} = O(|Y|^2|X|^2)$, $N_{\mathrm{con}} = O((|\Sigma|+1)|Y|^2|X|^2)$) is sound (by convexity of $\mathcal{P}(S)$ and positivity of the uniform average $\bar Z^{(K')} = \frac{1}{|S|} \sum_{e \in S} Z^{(e, K')}$ on $S$, plus Step 2 handling $S = \emptyset$) and complete (by induction showing $\mathrm{supp}(A_1) \subseteq S$ for every valid fair-simulation tuple).
- Terminates in at most $K + 1$ rounds solving at most $\frac{K(K+1)}{2} + 1 = O(|Y_1|^2 |X|^2)$ bounded rational LPs of polynomial bit-length. Moreover, the uniform average $\bar A = \frac{1}{|S|} \sum_{e \in S} A^{(e)}$ sums at most $K$ rational vertices of polynomial bit-length, so its common denominator has bit-length $O(K \cdot \mathrm{poly}(L)) = \mathrm{poly}(L)$, keeping the output witness computation in `PTIME`. Verified.

### Corollary 2 (Real-Algebraic PBWAs in `PSPACE`)

- Given (S1), $(A_1)_e = 0 \lor (Z^{(K')})_e > 0$ is exact for (S5). Encoding each real-algebraic parameter as an existentially quantified variable with its square-free $\mathbb{Z}[t]$ defining polynomial and strict rational isolating interval $(l, u)$ (or $t = l$ if rational) uniquely pins every parameter and produces a polynomial-size closed $\exists\mathrm{FO}(\mathbb{R})$ sentence, decidable by Tarski–Seidenberg and in `PSPACE` by Canny (1988). Verified.

---

## 3. Mechanical Verification & Independent Zero-Shared-Code Check

### Target Verification Script

Command:
```bash
.venv/bin/python -B -W error -u targets/urabe-1606.04680-pbwa-fair-sim-decidability/verify.py
```
Raw output (exit code 0):
```text
PASS example_4_14 (lam=251/16384, tail_12=1844361852908534293827251888641509128458627490857343223587972016478091737428828818093548344775/16687398718132110018711107079449625895333629080911349765211262561111091607661254297054391304192)
PASS forward_not_fair
PASS multistep_seeding (rounds=1, Z1=[(0, 1), (1, 2)], Z2=[(1, 8), (3, 4)])
PASS coupled_x1_x2
PASS partial_pruning (|r_y[0]|=4, |r_y[1]|=1)
PASS non_lattice_S3
PASS strict_W11_lift (Z3=[[(1, 256), (3, 128)]], lam2=1/8192)
PASS alpha_zero_and_two_letter
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Check (`/tmp/audit4_urabe_independent.py`)

Implemented an independent exact-rational (`fractions.Fraction`) two-phase Bland-rule simplex solver, independent greatest-support pruning, independent $\omega$-prefix constructor/checker, AST purity audit of `verify.py`, and an exact rational BSCC absorption probability calculator for 1-letter PBWAs. Stress-tested:
1. AST purity of `verify.py` (zero floats, complex, or `ast.Div`).
2. **True multi-round cascading pruning** (a 3-letter PBWA where $(y_0, x_0)$ survives Round 1 only because $(y_2, x_1)$ has not yet been zeroed in $A_1$, then fails on Round 2 once $(y_2, x_1)$ is pruned: rounds `[4, 1]` for `NO` and `[4, 1, 0]` for `YES` with $\iota_X = (0, 0)$).
3. Degenerate & boundary cases: $X_2 = \emptyset$ & $Y_2 = \emptyset$ ($\alpha = 0$), $\iota_X = O$, $M_X = O$ with $X_2 \neq \emptyset, Y_2 = \emptyset$, reactive (non-generative) PBWA, and a 3-step seeding chain ($K = 3, K' = 4$) requiring step 3.
4. **24 random rational PBWA pairs:** 100% agreement between our independent solver and `verify.py` (`YES = 15`, `NO = 9`), every `YES` witness verified against Definition 4.12 for $m = 0 \dots 12$ AND verified to satisfy Urabe–Hasuo soundness $L(\mathcal{X})(\{a^\omega\}) \le L(\mathcal{Y})(\{a^\omega\})$.

Raw output (exit code 0):
```text
[OK] verify.py AST purity: zero floats, complex, or ast.Div.
[OK] True multi-round cascade tests: NO in [4, 1], YES in [4, 1, 0].
[OK] Edge cases (X2=empty, init=0, M_X=0, reactive PBWA, 3-step chain) all verified.
[OK] 24 random PBWA pairs: 100% agreement with verify.py (YES=15, NO=9); all YES satisfy L(X)<=L(Y) & Def 4.12.
ALL INDEPENDENT URABE-1606.04680 AUDIT CHECKS PASSED.
```

---

## 4. Minor Non-Blocking Exposition Notes

None of the following affects soundness, completeness, complexity, or verification, and none blocks `PASS`:
1. **`PROOF.md:15` (parenthetical remark on countably infinite $\Sigma$):** Theorem 1 and Corollaries 1–2 explicitly assume a finite alphabet $\Sigma$. For a countably infinite alphabet, a generative PBWA can have infinitely many $a \in \Sigma$ with $M_X(a) \neq O$ (e.g., $M_X(a_n)_{x,x} = 2^{-n}$), so $\Sigma_0 := \{a \in \Sigma : M_X(a) \neq O\}$ is finite only under finite support of $M_X$.
2. **`PROOF.md:155` (LP coefficient description):** On diagonal entries $(y, x)$ of $A M_X(a) - M_Y(a) A \le O$ (and similarly in (S3)), the combined coefficient on $A_{y,x}$ is the difference $M_X(a)_{x,x} - M_Y(a)_{y,y}$ of two input entries rather than a single raw entry; its bit-length remains linear in the input size.
3. **`PROOF.md:207–208` (§4 item 5 summary):** Describes `test_partial_pruning` as having $Y_1 = \{y_1\}, Y_2 = \{y_2\}$ and varying only $\iota_X$, whereas `verify.py:638–650` actually uses a 2-letter, 3-state $Y$ ($Y_1 = \{0, 1\}, Y_2 = \{2\}$) and varies both $\iota_X$ and $\iota_Y$ (shrinking $|S|$ from $4$ to $1$).
