# Adversarial Audit Report: `cook-coullard-turan-1987-unary-cp-vs-cp`

- **Auditor:** `audit-71` (Pro, strictly blind per `CHARTER.md` Rule 2 — read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary published sources; never touched `notes/*`).
- **Date (UTC):** `2026-12-07`
- **Verdict:** **FAIL** *(fixable blocking proof & verifier bugs found in Lemma 3, Lemma 4, Theorem 1A, Theorem 2A, and `verify.py`; core mathematical architecture — Lemma 2, heavy-light lifting, depth-stratified residue normal form, and Proposition 3 — is genuinely sound and salvageable once repaired).*

---

## Executive Summary

A ruthless adversarial audit and out-of-tree stress test **broke Lemma 3, Lemma 4, and the end-to-end Theorem 1A compiler (`compile_sp_to_unary_cp`) on an explicit 3-variable Boolean 3-CNF** (causing `verify.py` to crash on an explicitly forbidden zero-vector division in $\mathrm{CP}_{\min}$), and also uncovered a Case 1 non-termination crash in Lemma 4, arithmetically wrong quasipolynomial exponents and a false `$W_{\mathrm{var}} \le L(\Pi^*)$` inequality in Theorem 1A, a missing hypothesis in Theorem 2A, and a Theorem 1A/1B conflation bug in `verify.py`.

Crucially, **none of the bugs is a fatal conceptual refutation** of the main theorems (`SP* <=_{qp} CP*`, constant-division-depth binary `CP <=_p CP*`, or Proposition 3):
- **Lemma 2 (Early-Stop Buss–Clote Unary Farkas Refutation)** is **100% ironclad** — independently verified out-of-tree up to minimal Farkas multipliers $2^{50}$ with LP gap $1/2^{50}$ ($K = 1$), huge $K = 2^{34}$, and dense $10^{12}$-multiplier systems in $n = 5$.
- **Theorem 1A's heavy-light induction** (only lifting $T_{\mathrm{light}}$ of size $\le \lfloor s/2 \rfloor$ and replaying $T_{\mathrm{heavy}}$ without lifting) genuinely achieves lifting depth $\lfloor \log_2 s \rfloor$ on arbitrary unbalanced $\mathrm{SP}$ trees.
- **Theorem 2B's Depth-Stratified Residue Normal Form** (Step 1 + Step 2) genuinely improves Buss–Clote (1996) Lemma 16 from $2^M$ to $(nL)^{O(d+1)}$ and was independently verified out-of-tree on a depth-2 binary `CP` proof with $10^{40}$ intermediate output weights and $3^{50}$ divisors.
- **Proposition 3 (Exact Chvátal rank $= B$ on $Q_{2B,B}$)** is **100% ironclad and exact**.

However, because the written proof of Lemma 3 violates the paper's own strict $\mathrm{CP}_{\min}$ inference rules (and crashes `verify.py` on a valid 3-CNF SP refutation), Lemma 4 has an unhandled axiom-contradiction / missing-hypothesis gap, and Theorem 1A states wrong quasipolynomial exponents, the current candidate **FAILS** audit and must return to the author (`attack-104`) for targeted repair and re-audit.

---

## 1. Blocking Bugs & Mathematical Gaps (Must Fix Before Re-Audit)

### Bug 1 [CRITICAL — Breaks Lemma 3, Lemma 4, Theorems 1A/1B/2A/2B, and Crashes `verify.py` on a Pure 3-CNF]
**Unhandled zero-vector division & forbidden `0 >= 0` in Lemma 3 ([`PROOF.md`](PROOF.md#L138-L177), [`verify.py`](verify.py#L389-L437)).**

- **Location:** `PROOF.md` lines 164–168 (inner loop of Lemma 3); `verify.py` lines 419–431 (`binary_averaging_compress`).
- **The flaw:** At inner step $r$ of outer round $k$, Lemma 3 forms
  $$S_r := Q_{r-1} + A_k + \delta F : \quad 2(e + m_r a) \cdot x \;\ge\; 2f + 2 m_r \beta - (g_{r-1} + t_k) =: R_r$$
  and unconditionally applies **Division by $2$** in $\mathrm{CP}_{\min}$.
  However, whenever $e + m_r a = 0$ for an intermediate multiplier $m_r \in \{k+1, \dots, M-1\}$, $S_r$ is the **zero-vector inequality** $0 \cdot x \ge R_r$, which violates $\mathrm{CP}_{\min}$ (`PROOF.md` lines 53–54: *"where either $a \ne 0$, or ($a = 0$ and $b \ge 2$ and $k = b$)... never write $0 \cdot x \ge 0$, and never apply division to $0 \cdot x \ge -1$"*) across **all** regimes of $R_r$:
  1. **$R_r \le -1$ (e.g., $0 \cdot x \ge -1$ or $0 \cdot x \ge -2$):** Dividing by $2$ is explicitly forbidden in $\mathrm{CP}_{\min}$.
  2. **$R_r = 0$:** $S_r$ is $0 \cdot x \ge 0$, explicitly forbidden in $\mathrm{CP}_{\min}$ (and `verify.py:425` `assert s is not None` crashes).
  3. **$R_r = 1$ or $R_r \ge 3$:** Dividing $0 \cdot x \ge R_r$ by $2$ is forbidden in $\mathrm{CP}_{\min}$ (since $k = 2 \ne R_r$, and for $R_r = 1$ also $b < 2$). Moreover, Lemma 3's statement only permits outputting $(e + M' a) \cdot x \ge f + M' \beta$, not early contradiction $0 \cdot x \ge 1$.
  *(Ironically, `PROOF.md` anticipated and patched zero-vector division in Case 3 of Lemma 4 on line 218, yet missed the exact same failure mode inside Lemma 3's division-by-$2$ loop.)*

- **Explicit verified counterexamples (all crash `verify.py`):**
  1. **End-to-end Theorem 1A crash on a pure 3-variable Boolean 3-CNF:** Let $F$ be the complete unsatisfiable 3-CNF on $\{x_0, x_1, x_2\}$ (all 8 width-3 clauses), and let $T$ be the 24-leaf $\mathrm{SP}$ refutation `SPNode((1,1,0), 1, SPNode((-2,-2,0), -2, var_tree(3), var_tree(3)), var_tree(3))` (every leaf independently verified LP-infeasible by exact rational simplex). Running `compile_sp_to_unary_cp(3, F, T)` reaches `lift_face_refutation` $\to$ `binary_averaging_compress` with `e=(2,2,0), f=3, a=(-2,-2,0), beta=-2, M=4, B=3`, forms $S_2 = (0 \cdot x \ge -2)$ at inner step $r = 2$, and **crashes** at `verify.py:151` (`assert L1.b >= 2 and k == L1.b`).
  2. **Direct Lemma 4 crash on a feasible 3-variable system:** $\mathcal{P} = \{x_1 + x_2 \ge 1,\; x_1 + x_2 + 2x_3 \ge 3,\; x_1 + x_2 - 2x_3 \ge 0\}$ (feasible at $x=(1,1,1)$) with a verified 17-step $\mathrm{CP}_{\min}$ refutation $\Pi_{\mathrm{sub}}$ of $\mathcal{P} \cup \{-x_1 - x_2 \ge -1\}$ deriving $L_i : (-2x_1 - 2x_2 \ge -1)$ via $L_a + L_b$. Lifting hits `e=(-2,-2,0), f=-1, a=(1,1,0), beta=1, M=4, B=3`, forms $S_1 = (0 \cdot x \ge -1)$, and **crashes** at `verify.py:151`.
  3. **Direct Lemma 3 crashes across all four zero-vector regimes:**
     - `a=(1,1,0), beta=1, e=(-2,-2,0), f=-1, M=4` $\implies S_1 = (0 \cdot x \ge -1)$ (`verify.py:151`).
     - `a=(4,0), beta=3, e=(-8,0), f=-1, M=8` $\implies S_2 = (0 \cdot x \ge 0)$ (`verify.py:425`).
     - `a=(1,), beta=1, e=(-2,), f=-1, M=4` $\implies S_1 = (0 \cdot x \ge 1)$ (`verify.py:151`).
     - `a=(2,), beta=2, e=(-4,), f=-1, M=4` $\implies S_1 = (0 \cdot x \ge 3)$ (`verify.py:151`).

- **Impact on line-count bounds:** Repairing $R_r \le -2$ by bypassing division and deriving $Q_r : 0 \cdot x \ge \lceil R_r / 2 \rceil$ directly via Lemma 1(2) (and treating $R_r \in \{-1, 0\}$ as virtual empty line $(0,0)$, and $R_r \ge 1$ as early contradiction $0 \cdot x \ge 1$ or adding $B(0 \cdot x \ge 1)$ to $A_0$) is mathematically viable, **but** calling Lemma 1(2) inside the inner loop adds up to $2 \lfloor \log_2 |\lceil R_r/2 \rceil| \rfloor + 2$ lines (up to once per outer round, since $m_r$ is strictly decreasing in $r$), which **exceeds Lemma 3's current line-count bound** $n(2\lfloor \log_2 \max(1,\|e\|_\infty)\rfloor + 1) + 3 B \lceil \log_2 M \rceil$ and requires updating the line-count arithmetic in Lemmas 3 and 4 (and carefully verifying the virtual-empty $(0,0)$ transition on step $r+1$, plus `verify.py`).

---

### Bug 2 [MAJOR — Breaks Lemma 4 Case 1 & Case 3 and Crashes `compile_sp_to_unary_cp`]
**Missing early-contradiction check in Lemma 4 Case 1, false invariant on line 214, and missing $\beta \ge m(a)$ hypothesis ([`PROOF.md`](PROOF.md#L180-L235), [`verify.py`](verify.py#L484-L529)).**

1. **Case 1 omits `f_i > M(e_i)` check (`PROOF.md` lines 203–206, 214; `verify.py` lines 484–490, 529):**
   - If $\mathcal{P}$ contains $0 \cdot x \ge 1$ (e.g., an unsatisfiable CNF containing the empty clause) and $\Pi_{\mathrm{sub}}$ simply emits that axiom, Case 1 sets $M_i = 0$ and **never terminates**; `verify.py` crashes with `AssertionError: sub_proof did not end with contradiction!` (reproduced both in `lift_face_refutation` directly and end-to-end in `compile_sp_to_unary_cp(2, [Ineq((0,0), 1)], SPNode((1,0), 0, SPNode(), SPNode()))`).
   - If $\mathcal{P}$ contains $L_p = (0 \cdot x \ge K)$ ($2 \le K \le nc$) and $\Pi_{\mathrm{sub}}$ applies $L_i = \mathrm{div}(L_p, K) = (0 \cdot x \ge 1)$, then Case 3's claim on line 214 (*"Since $L_p$ was processed before step $i$, $f_p \le M(e_p)$ (otherwise we already terminated at step $p$). Also $e_i \ne 0$... $2 \le k \le \|e_p\|_\infty \le W_{\mathrm{sub}}$"*) is **literally false** ($f_p = K > M(0)$, $e_i = 0$, and $k = K$ can exceed $W_{\mathrm{sub}}$ when $W_{\mathrm{sub}} = c < nc$).
2. **Unstated hypothesis $\beta \ge m(a)$ in Lemma 4 (`PROOF.md` lines 182 & 232):**
   - Lemma 4's statement (line 182) assumes only $a \ne 0$, $\|a\|_\infty \le c$, and $|\beta| \le nc$, yet the proof (line 232) explicitly relies on *"and $\beta \ge m(a)$"* to deduce $-(f_i + M \beta) < M(M(a) - \beta) \le M \|a\|_1 \le n W_{\mathrm{sub}} < 4n W_{\mathrm{sub}}$. (All callers in Theorems 1A, 1B, 2A do satisfy $\beta \ge m(a)$, so adding $m(a) \le \beta \le M(a)$ or $\beta \ge m(a)$ to Lemma 4's hypotheses cleanly closes this.)
3. **Inaccurate intermediate line count in Case 3 subcase $e_i + M a = 0$ (`PROOF.md` line 232):**
   - When $e_i + M a = 0$ and $f_i + M \beta \le -1$, step $i$ pays BOTH up to $2q + 1$ lines for forming $r F$ and adding it to $L'_p$ AND up to $2q + 2$ lines for Lemma 1(2), giving $(4q + 3) + n(2q+1) + 3n W_{\mathrm{sub}} q$ rather than the written $(2q+2) + n(2q+1) + 3n W_{\mathrm{sub}} q$. (The final upper bound $9 n W_{\mathrm{sub}} q$ still holds because Case 3 requires $W_{\mathrm{sub}} \ge k \ge 2 \implies q \ge 3$.)

---

### Bug 3 [MAJOR — Wrong Quasipolynomial Exponents & False `$W_{\mathrm{var}} \le L(\Pi^*)$` Claim in Theorem 1A]
**Arithmetic errors in Theorem 1A's specialization to $\mathrm{SP}^*$ ([`PROOF.md`](PROOF.md#L250), [`PROOF.md`](PROOF.md#L464)).**

1. **Wrong exponents of $\log n$ on line 250:** `PROOF.md` line 250 states:
   > *"In particular, if $s, c \le n^{\log^k n}$, then $\Pi^*$ has quasipolynomial length $2^{O(\log^{2k+2} n)}$, quasipolynomial coefficients $2^{O(\log^{2k+1} n)}$ (with every coefficient $\le L(\Pi^*)$), and quasipolynomial unary size $S_{\mathrm{unary}}(\Pi^*) = 2^{O(\log^{2k+2} n)}$."*

   Checking the algebra for $s = c = n^{\log^k n} = 2^{\log^{k+1} n}$ ($k \ge 0$): we have $d = \lfloor \log_2 s \rfloor = \Theta(\log^{k+1} n)$ and $\log_2(6nc) = \Theta(\log^{k+1} n)$, hence:
   - **Coefficients:** $(6nc)^{d+1} = 2^{\Theta(\log(nc) \cdot d)} = \mathbf{2^{O(\log^{2k+2} n)}}$, **not** $2^{O(\log^{2k+1} n)}$ (e.g., at $k = 1$, $(2^{\log^2 n})^{\log^2 n} = 2^{\log^4 n}$, not $2^{O(\log^3 n)}$).
   - **Length and unary size:** $s \cdot (nc)^{\Theta(d^2)} = 2^{\Theta(\log(nc) \cdot d^2)} = \mathbf{2^{O(\log^{3k+3} n)}}$, **not** $2^{O(\log^{2k+2} n)}$ (e.g., at $k = 1$, $(2^{\log^2 n})^{\frac{1}{2}\log^4 n} = 2^{\Theta(\log^6 n)}$; even for $c = \mathrm{poly}(n)$, it is $2^{O(\log^{2k+3} n)}$, still exceeding $2^{O(\log^{2k+2} n)}$).
   *(The simulation is still quasipolynomial for every fixed $k$, so $\mathrm{SP}^* \le_{\mathrm{qp}} \mathrm{CP}^*$ still holds once Bugs 1–2 are repaired, but the stated exponents on line 250 are wrong.)*

2. **False claim *"with every coefficient $\le L(\Pi^*)$"* (lines 250 and 464):**
   - Line 464 claims *"every derived coefficient is bounded by $(6nc)^{\lfloor \log_2 s \rfloor + 1} \le L(\Pi^*)$"*, and line 250 claims *"with every coefficient $\le L(\Pi^*)$"*. Both are **literally false**:
     - The *actual* proof length $L(\Pi^*)$ can be orders of magnitude smaller than $(6nc)^{\lfloor \log_2 s \rfloor + 1}$ (e.g., in `verify.py` Suite 3, `Tseitin(K_4)` has $(6nc)^{d+1} = 72^{10} \approx 3.7 \times 10^{18} \gg L(\Pi^*) = 1379$).
     - Even comparing the *actual* maximum coefficient $W_{\mathrm{var}}(\Pi^*)$ to $L(\Pi^*)$, when $s = 1$ and $c = n^{\log n}$, Lemma 2 yields $L(\Pi^*) \le 11 n^2 \lceil \log_2(2nc) \rceil = O(n^2 \log^2 n)$ while $W_{\mathrm{var}}(\Pi^*)$ can be $\Theta(c) = n^{\log n} \gg L(\Pi^*)$. (Unary $\mathrm{CP}^*$ only requires quasipolynomial $S_{\mathrm{unary}}(\Pi^*)$, or explicit padding if one insists on $W_{\mathrm{const}} \le L$.)

---

### Bug 4 [MODERATE — Standalone Statement Gap in Theorem 2A]
**Missing $\gamma \ge m(a)$ (or $|\gamma| \le nW$) hypothesis in Theorem 2A ([`PROOF.md`](PROOF.md#L348-L356)).**

- Theorem 2A states that for **any** rank-1 CG cut $a \cdot x \ge \gamma$ ($a \in \mathbb{Z}^n, \gamma \in \mathbb{Z}$) of $\mathcal{P} \cup \mathcal{B}_n$, there is a $\mathrm{CP}_{\min}$ derivation of $0 \cdot x \ge 1$ or $a \cdot x \ge \gamma$ with $W_{\mathrm{const}} \le 90 n^3 W^2$ and $L = O(n^5 W^2 \log^2(2nW))$.
- **Counterexample:** $a = (1, 0, \dots, 0)$, $\gamma = -2^{2^{100}}$ satisfies $\mathcal{P} \cup \mathcal{B}_n \cup \{-x_1 \ge 2^{2^{100}}+1\}$ LP-infeasible, yet the target line itself has $|\gamma| = 2^{2^{100}} \gg 90 n^3 W^2$ and requires $\Omega(2^{100})$ lines to derive.
- *Note:* Theorem 2B only invokes Theorem 2A when $m(a'_i) < \gamma'_i \le M(a'_i)$, so Theorem 2B is unaffected. Adding $\gamma \ge m(a)$ (or replacing the output with $a \cdot x \ge \max(\gamma, m(a))$) fixes Theorem 2A cleanly.

---

### Bug 5 [MODERATE — Verifier Gaps in `verify.py`]
1. **`compile_sp_to_unary_cp` conflates Theorem 1A and Theorem 1B ([`verify.py`](verify.py#L585-L600)):** Lines 585–592 unconditionally pick a Cube-Facelike child as `light_sub` even when `sL > sR`. On a skewed variable-branching SP tree whose face child has $s - 1$ leaves and advance child has $1$ leaf, this nests $s - 1$ face-liftings instead of $\lfloor \log_2 s \rfloor$, violating Theorem 1A's heavy-light branching rule and weight bound. (`verify.py` should separate the Theorem 1A heavy-light mode from the Theorem 1B Cube-Facelike mode.)
2. **Suite 4b does not test Theorem 2B Step 1 ([`verify.py`](verify.py#L1052-L1124)):** Suite 4b manually feeds the small-weight cuts `x_0 >= 1` and `y_0 >= 1` to `unary_cg_cut_derivation` without executing Step 1's depth-stratified residue normal form on a high-weight binary `CP` proof DAG.

---

### Minor Typos / Polish Items
- **Lemma 1(3) ([`PROOF.md`](PROOF.md#L81)):** Parenthetical claims auxiliary box-multiple lines have RHS in `$[0, \max(1, \|e\|_\infty)]$` — sign typo; for $e_u > 0$ the lines $-r x_u \ge -r$ have RHS in $[-\|e\|_\infty, 0]$ (magnitude is still $\le \min(\|e\|_\infty, f - 1) < f$, so no downstream bound is affected).
- **Lemma 3 ([`PROOF.md`](PROOF.md#L171)):** Cites $\lceil \lceil u/2 \rceil / 2 \rceil = \lceil u/4 \rceil$ where the induction step actually uses $\lceil \lceil u / 2^{r-1} \rceil / 2 \rceil = \lceil u / 2^r \rceil$ (equally true for all $u \in \mathbb{Z}, r \ge 1$).
- **Theorem 1A ([`PROOF.md`](PROOF.md#L15), [`PROOF.md`](PROOF.md#L290)):** Asymptotic $(nc)^{O(\log^2 s)}$ degenerates to $1$ when $n = c = 1$ (should be $(2nc)^{O(\log^2 s)}$).
- **Corollary 1.2 ([`PROOF.md`](PROOF.md#L319)):** Cites `arXiv:2102.05019v2` *"Theorem 3.7"* for the finite-field linear equations SP refutation; in `2102.05019v2`, Theorem 3.7 is the general $\mathrm{SP} \to \text{Facelike SP}$ simulation, while the finite-field linear equations SP refutation is **Theorem 4.1** (and Theorem 1.3 in both `2102.05019v2` and *ToC* 2026). Also Corollary 1.2(1) should note the standard convention that $n$ counts variables occurring in $F$ (so $n \le m d \ell \le |F|^{O(1)}$) for the final $|F|^{O(\log^2 |F|)}$ bound.
- **Theorem 2B Step 1 ([`PROOF.md`](PROOF.md#L387)):** Assumes $c_i \ge 2$ on division lines, whereas §1.1 line 47 allows $k \ge 1$ (note $k = 1$ is a no-op and contributes $0$ to division-depth).

---

## 2. Detailed Component-by-Component Verification (What Passed Rigorously)

### 2.1 Primary-Source Fidelity (Directly Checked Against Published PDFs)
- **Fleming et al. (`arXiv:2102.05019v2` §6 Conclusion p. 26 & *Theory of Computing* 22(2), 2026, `10.4086/toc.2026.v022a002` §6 Conclusion p. 30):**
  - Verbatim quote in `TARGET.md` matches `arXiv:2102.05019v2` §6 verbatim (correcting only Fleming et al.'s typo *"Shrijver's"* $\to$ *"Schrijver's"*); *ToC* 2026 §6 p. 30 repeats the exact same open problem (*"It would be interesting to understand whether $\mathrm{SP}^*$ can already be quasi-polynomially simulated by $\mathrm{CP}^*$; that is, whether this blowup in the size of the coefficients is necessary."*).
  - Exact definitions of `SP`, `SP*` (coefficients $\le n^{\log^{O(1)} n}$), and `CP*` (unary / polynomially bounded weights) match the literature.
  - Note: *ToC* 2026 Theorem 1.3 restricts finite-field linear equations to *prime* finite fields $\mathbb{F}_p$, matching Corollary 1.2 in `PROOF.md`.
- **Buss–Clote (1996, *Arch. Math. Logic* 35:33–62, §§7–8, Lemmas 15–16):**
  - Directly verified: Buss–Clote Lemma 16 bounds coefficients in an $M$-line $\mathrm{CP}$ proof by $O(M^2 B 2^M)$ (exponential in total proof length $M$, and retaining binary-encoded divisions), whereas Theorem 2B genuinely refines their residue normal form by **division-depth $d$** (bounding reduced coefficients by $N^d$) and eliminates arbitrary divisors via Theorem 2A into Unary $\mathrm{CP}^*$ of size $(nL)^{O(d+1)}$.
- **Dadush–Tiwari (`arXiv:2006.04124v1`), de Rezende et al. (*FOCS* 2020, `arXiv:2001.02144v1` §6), Bonet–Pitassi–Raz (*JSL* 1997), Hirsch–Sluch (`arXiv:2611.24548v1`):**
  - All accurately cited and contextualized. `PROOF.md` §7 is 100% honest that unrestricted arbitrary-depth binary `CP` vs. `CP*` remains open.

### 2.2 Lemma 1 & Lemma 2 (Early-Stop Buss–Clote Unary Farkas Refutation) — **PASS**
- **Lemma 2** (`PROOF.md` lines 90–135) was checked line by line:
  - Carathéodory linear independence in $\mathbb{R}^{n+1}$ guarantees row $n+1$ lies in the invertible $r \times r$ submatrix $M_0$, so Cramer's rule expresses $c_k = |\det(M_0^{(k)})|$ as an $(r-1)\times(r-1)$ determinant of *variable coefficients alone*, yielding $1 \le c_k \le (\sqrt{n} C)^n$ and $J \le n \lceil \log_2(2nC) \rceil$.
  - Crucially, linear independence of $(a_1, b_1)^T, \dots, (a_r, b_r)^T$ guarantees that **no intermediate partial sum** $2 G_{j+1} + \sum_{k \in S} F_k$ can equal $(0, 0)$ after the first nonzero bit at $j = J - 1$.
  - Early stopping at the largest $j^*$ with $\beta^{(j^*)} > M(\alpha^{(j^*)})$ rigorously enforces $K / 2^{j^*+1} \le 2n(n+1)C$, clamping all intermediate RHS magnitudes to $7n(n+1)C$ regardless of how small the LP gap $1/\max c_k$ or how large $K$ is.
  - **Out-of-tree stress tests (all verified by independent $\mathrm{CP}_{\min}$ checker):**
    - $k = 51$ doubling chain: unique minimal Farkas multiplier $= 2^{50}$, $K = 1$ (LP gap $2^{-50}$) $\implies$ verified $\mathrm{CP}_{\min}$ refutation of length `255`, `W_var = 2`, `W_const = 1`.
    - $k = 35$ huge-$K$ system: $\max c_k = K = 2^{34} = 17{,}179{,}869{,}184$ $\implies$ early-stop $\mathrm{CP}_{\min}$ length `109`, `W_var = 2`, `W_const = 1`.
    - $n = 5, W = 1000$ dense chain: $\max c_k = 10^{12}$, $K = 1$ $\implies$ $\mathrm{CP}_{\min}$ length `95`, `W_var = 1952`, `W_const = 1`.

### 2.3 Theorems 1A, 1B, Corollary 1.2, Corollary 1.3 — **ARCHITECTURE SOUND (BLOCKED BY BUGS 1–3)**
- Heavy-light lifting in Theorem 1A (always lifting $T_{\mathrm{light}}$ of size $\le \lfloor s/2 \rfloor$ and directly replaying $T_{\mathrm{heavy}}$ without lifting) genuinely bounds lifting depth by $\lfloor \log_2 s \rfloor$ on arbitrary unbalanced $\mathrm{SP}$ trees, and the line-count recurrence $(2s_{\mathrm{light}}-1) + (2s_{\mathrm{heavy}}-1) + 1 = 2s - 1$ holds (noting $2n + n(2\lfloor \log_2 c \rfloor + 1) \le 5n\lceil \log_2(2nc)\rceil \le L_0$ even on early termination before $\Pi_{\mathrm{heavy}}$).
- Cube-Facelike SP sharpening (Theorem 1B) and the explicit Cube-Facelike $\mathrm{SP}$ tree for prime-field $\mathbb{F}_p$-linear systems and Tseitin formulas (Corollary 1.2) check out algebraically ($d_{\mathrm{face}} \le 1 + \lceil \log_2 m \rceil + d\ell$, $W_{\mathrm{var}} \le (12n)^{\lceil \log_2 m \rceil + D + 2}$ for Tseitin, $|F| \ge m(p-1)p^{d-1} \ge \frac{1}{2} m p^d$).
- Corollary 1.3 (monotone Boolean quasi-feasible interpolation via Bonet–Pitassi–Raz 1997 / Pudlák 1997 unary threshold simulation, and universal-order $\mathrm{OBDD}_\pi(\land, \mathrm{weakening})$ simulation of width $(2nW+1)^2$) is mathematically sound once Theorem 1A is repaired.

### 2.4 Theorems 2A & 2B — **ARCHITECTURE SOUND (BLOCKED BY BUGS 1, 2, 4)**
- **Theorem 2B Step 1 (Depth-Stratified Residue Normal Form):** Verified line-by-line and independently implemented/tested out-of-tree on a depth-2 binary `CP` refutation with intermediate line coefficients $\approx 10^{40}$ and divisors $32 \cdot 3^{50}$ and $32 \cdot 7^{30}$. Decomposing $\mu_j = q_j c_i + b_j$ ($0 \le b_j < c_i$) preserves $c_i$-divisibility, satisfies $\|a'_i\|_\infty < |\mathcal{L}_{<r}| N^{r-1} \le N^r$ **independently of the binary proof's weights and divisors**, satisfies exact recovery $E_i = E'_i + \sum q_j E'_j$, and guarantees $\{E'_j : j \in \mathcal{L}_{<r}\} \cup \{-a'_i \cdot x \ge -(\gamma'_i - 1)\}$ is LP-infeasible. Cube-clamping $\widetilde{\gamma}'_i = \max(\gamma'_i, m(a'_i))$ strictly shrinks the LP polytope while staying cube-derivable.
- **Out-of-tree Theorem 2A huge-divisor tests:** Verified on $n = 5, \text{divisor} = 10^{10}$ (`len=64977, W_var=464, W_const=465`) and $k = 30, \text{divisor} = 2^{30} = 1{,}073{,}741{,}824$ (`len=207, W_var=2, W_const=1`).
- *However*, Theorem 2A relies on Lemma 4 $\to$ Lemma 3, so it inherits Bugs 1 & 2 (plus Bug 4's missing $\gamma \ge m(a)$ hypothesis).

### 2.5 Proposition 3 (Exact Chvátal Rank $= B$ on $Q_{2B,B}$) — **PASS**
- Checked every algebraic step:
  - Upper bound: $\frac{2B-k-1}{2B-k}(Y + k X \ge -(B-k)) + \frac{1}{2B-k}(Y + 2B X \ge 0)$ yields $Y + (k+1)X \ge -(B-k) + \frac{B-k}{2B-k}$ with $0 < \frac{B-k}{2B-k} \le \frac{1}{2}$, rounding to $-(B-k-1)$; symmetrically $\frac{1}{2B-r}(Y \ge -B) + \frac{2B-r-1}{2B-r}(Y + (2B-r)X \ge 0)$ yields RHS $-\frac{B}{2B-r} \in (-1, 0)$ for $0 \le r \le B-1$, rounding to $0$.
  - Lower bound: $q_r = (\frac{1}{2}, -B + \frac{r}{2}) \in Q_{2B,B}^{(r)}$ holds by exact case split $v = 0, v = 1, v \ge 2$ on every rank-1 CG cut $u X + v Y \ge \lceil d \rceil$; exact equality $Q_{2B,B}^{(r)} = R_r$ follows by convexity from vertices $(0,0), q_r, (1,-B)$ and recession cone $\mathbb{R}_{\ge 0}^2$; and $q_{B-1}$ violates $Y + B X \ge 0$ by $-\frac{1}{2}$.

### 2.6 Verifier Static Purity & Execution (`verify.py`)
- Executed `.venv/bin/python -W error -u targets/cook-coullard-turan-1987-unary-cp-vs-cp/verify.py`: exited with `0` (`ALL 6 VERIFICATION SUITES PASSED!`).
- Static AST inspection confirmed: pure stdlib imports (`__future__, ast, dataclasses, fractions, pathlib, sys, typing`), zero `float`/`complex`, zero `ast.Div`, and all five `**` exponents are strictly nonnegative integers.
- Nonetheless, `verify.py` fails adversarial out-of-tree inputs (Bugs 1, 2, 5 above).

---

## 3. Concrete Repair Checklist for `attack-104`

To pass re-audit, fix the following in `PROOF.md`, `TARGET.md`, and `verify.py`:
1. **Fix Lemma 3 (zero-vector handling in `PROOF.md` & `verify.py`):** Explicitly handle $e + m_r a = 0$ (i.e., $S_r : 0 \cdot x \ge R_r$) at inner step $r$:
   - If $R_r \ge 1$: derive $0 \cdot x \ge 1$ (dividing by $R_r$ if $R_r \ge 2$) and either return $0 \cdot x \ge 1$ (adjusting Lemma 3's output to *"either $0 \cdot x \ge 1$ or $(e + M' a) \cdot x \ge f + M' \beta$"*) or add $B(0 \cdot x \ge 1)$ to $A_0$ to derive $e \cdot x \ge f$ ($M' = 0$).
   - If $R_r \in \{-1, 0\}$: do **not** emit $0 \cdot x \ge 0$ or divide $0 \cdot x \ge -1$ by $2$; set $Q_r$ to the virtual empty line $(0, 0)$ (and verify step $r+1$ adds $A_k + \delta F$ cleanly, since $(e + m_r a) = 0$).
   - If $R_r \le -2$: bypass division by $2$ and derive $Q_r : 0 \cdot x \ge \lceil R_r / 2 \rceil$ via Lemma 1(2). Recompute and verify Lemma 3's and Lemma 4's exact line-count and coefficient bounds (accounting for at most one Lemma 1(2) call per outer round since $m_r$ strictly decreases).
2. **Fix Lemma 4 (`PROOF.md` & `verify.py`):**
   - Add the `f_i > M(e_i)` Early Contradiction Termination check to **Case 1** (axioms) so Case 3's invariant $f_p \le M(e_p)$ genuinely holds and empty-clause CNFs do not crash.
   - Add the explicit hypothesis $\beta \ge m(a)$ (or $m(a) \le \beta \le M(a)$) to Lemma 4's statement, and fix the Case 3 intermediate line-count expression on line 232.
3. **Fix Theorem 1A & §7(3) (`PROOF.md` & `TARGET.md`):**
   - Correct the quasipolynomial exponents on line 250 for $s, c \le n^{\log^k n}$: coefficients $2^{O(\log^{2k+2} n)}$ and length / unary size $2^{O(\log^{3k+3} n)}$.
   - Remove the false claim *"every derived coefficient $\le L(\Pi^*)$"* on lines 250 and 464 (or explicitly note unary size $S_{\mathrm{unary}}(\Pi^*) = 2^{O(\log^{3k+3} n)}$ / optional padding).
   - Change $(nc)^{O(\log^2 s)}$ to $(2nc)^{O(\log^2 s)}$ to cover $n = c = 1$.
4. **Fix Theorem 2A (`PROOF.md`):** Add $\gamma \ge m(a)$ (or output $a \cdot x \ge \max(\gamma, m(a))$) to Theorem 2A's statement.
5. **Fix `verify.py` & strengthen regression tests:**
   - Implement the Lemma 3 zero-vector fix and Lemma 4 Case 1 check in `verify.py`.
   - Separate Theorem 1A (strict heavy-light `sL <= sR`) from Theorem 1B (Cube-Facelike) in `compile_sp_to_unary_cp`.
   - Add regression tests in `verify.py` for: (a) the 3-CNF 24-leaf parallel-query SP crash (`q1=(1,1,0), b1=1; q2=(-2,-2,0), b2=-2`), (b) all four zero-vector regimes in Lemma 3, (c) empty-clause CNF in Lemma 4 / Theorem 1A, and (d) Theorem 2B Step 1 residue normal form on a high-weight ($10^{40}$) / huge-divisor binary `CP` proof DAG.
6. **Polish minor typos:** Lemma 1(3) RHS sign parenthetical (`[-\|e\|_\infty, 0]`), Lemma 3 ceiling identity (`2^{r-1} \to 2^r`), Corollary 1.2 citation (`Theorem 4.1`, not `Theorem 3.7`, of `2102.05019v2`; note $n$ counts occurring variables), and Theorem 2B Step 1 trivial $c_i = 1$ note.

---

## 4. Pass-2 Adversarial Re-Audit (`2026-12-07`, Verdict: **PASS**)

- **Re-Auditor:** `audit-71` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md`; never touched `notes/*`).
- **Pass-2 Verdict:** **PASS** *(all 5 Pass-1 bugs and all 5 minor typos verified cleanly fixed; `verify.py` exits `0` with all 6 suites passing under `-W error`; all Pass-2 out-of-tree adversarial stress tests pass; 2 tiny non-blocking editorial nits logged transparently below).*

### 4.1 Verification of All Pass-1 Fixes

1. **Bug 1 (Lemma 3 zero-vector $e + m_r a = 0$ — FIXED & VERIFIED):**
   - `PROOF.md` lines 138–194 now explicitly prove $H_{\mathrm{hi}} \ne (0,0)$ when $M > B \ge 1$, uniqueness of $m^*$ solving $e + m a = 0$, $k < m_r < m_{r-1}$ (so Case B occurs at most once per outer round and neither $Q_{r-1}$ nor $A_k$ has zero vector during Case B), and all four regimes of $R_r$:
     - $R_r = 1 \to 0 \cdot x \ge 1$ early contradiction;
     - $R_r \ge 2 \to \mathrm{div}(0 \cdot x \ge R_r, R_r) = (0 \cdot x \ge 1)$ (valid $\mathrm{CP}_{\min}$);
     - $R_r \in \{-1, 0\} \to$ virtual empty line $(0,0)$ with $0$ lines (no `0 >= 0` emitted, no `div(0 >= -1, 2)`);
     - $R_r \le -2 \to$ Lemma 1(2) deriving $0 \cdot x \ge -d_r$ with sharp verified bound $1 \le d_r = g_r - f - m_r \beta \le m_r(M(a) - \beta) - 1 \le \|e\|_1 - 1 \le n \|e\|_\infty - 1$, giving $\le 2\lceil \log_2(n\|e\|_\infty) \rceil - 1$ lines.
   - Updated Lemma 3 outer-round line bound $3 \lceil \log_2 M \rceil + 2 \lceil \log_2(n\|e\|_\infty) \rceil$ verified exact, and Lemma 4's $10 n W_{\mathrm{sub}} \lceil \log_2(4n W_{\mathrm{sub}}) \rceil \cdot L_{\mathrm{sub}}$ bound verified intact (Cases 0–3 all $\le 9 n W_{\mathrm{sub}} q$).
2. **Bug 2 (Lemma 4 Case 1, $\beta \ge m(a)$, Case 3 — FIXED & VERIFIED):**
   - Case 1 (`PROOF.md` L224; `verify.py` L538–539) now checks `f_i > M(e_i)` and invokes Early Contradiction Termination, making Case 3's invariant $f_p \le M(e_p), e_i \ne 0, 2 \le k \le W_{\mathrm{sub}}$ ($W_{\mathrm{sub}} \ge 2$) unconditional.
   - Explicit hypothesis $\beta \ge m(a)$ added to Lemma 3 & Lemma 4 and verified at every call site in Theorems 1A, 1B, and 2A.
   - New line 214 proof that no intermediate running line in Early Contradiction Termination can equal $0 \cdot x \ge 0$ (via $\text{RHS} > M(\beta - m(a)) \ge 0$) checked algebraically and verified sound.
   - Case 3 $e_i + M a = 0, K' \le 0$ skips forming $\widetilde{H}$ cleanly in both `PROOF.md` (L236) and `verify.py` (L566–569), and line 254–255 checks $(4q+3) + n(2q+1) + 5 n W_{\mathrm{sub}} q \le 9 n W_{\mathrm{sub}} q$ for all $W_{\mathrm{sub}} \ge 2, q \ge 3$.
3. **Bug 3 (Theorem 1A exponents & §7(3) — FIXED & VERIFIED):**
   - `PROOF.md` L273, L490 and `TARGET.md` L51 now give the exact quasipolynomial exponents for $s, c \le n^{\log^k n}$: coefficients $2^{O(\log^{2k+2} n)}$ and length / unary size $2^{O(\log^{3k+3} n)}$, remove the false `$W_{\mathrm{var}} \le L(\Pi^*)$` claim, and replace $(nc)^{O(\log^2 s)}$ by $(2nc)^{O(\log^2 s + 1)}$.
4. **Bug 4 (Theorem 2A hypotheses — FIXED & VERIFIED):**
   - `PROOF.md` L371 and `TARGET.md` L52 now explicitly assume $\gamma \ge m(a)$ and $(a, \gamma) \ne (0, 0)$ (verified at every Theorem 2B Step 2 call site at L431 and enforced by assertions in `verify.py` L793–794).
5. **Bug 5 (`verify.py` & all 5 minor typos — FIXED & VERIFIED):**
   - `compile_sp_to_unary_cp` cleanly separates Theorem 1A `mode="heavy_light"` (`sL <= sR`) from Theorem 1B `mode="facelike"` (with strict `check_cube_facelike_depth`).
   - Added full `BinaryCPProof` / `verify_binary_cp_refutation` / `compile_binary_cp_to_unary_cp` implementing genuine Theorem 2B Step 1+2 compilation (tested on a depth-2 binary `CP` DAG with weights $> 10^{65}$, derived cut weights $10^{40}$, divisors $32 \cdot 3^{50}$ and $32 \cdot 7^{30}$, and a trivial $k = 1$ no-op division).
   - All 5 Pass-1 minor typos fixed (`PROOF.md` L81 `[-\|e\|_\infty, 0]`, L186 `2^{r-1} \to 2^r`, L15/L270/L313 `(2nc)^{O(\log^2 s + 1)}`, L333/L342 occurring-variables convention + `2102.05019v2` Theorem 4.1 / Theorem 1.3, L401 trivial $k = 1$ division omission).

### 4.2 Verifier Execution & Pass-2 Out-of-Tree Adversarial Stress Tests
- **In-tree verification:** `.venv/bin/python -W error -u targets/cook-coullard-turan-1987-unary-cp-vs-cp/verify.py` exited `0` (`ALL 6 VERIFICATION SUITES PASSED!`).
- **Independent AST & purity audit:** Confirmed pure stdlib imports (`__future__, ast, dataclasses, fractions, pathlib, sys, typing`), zero `ast.Div`, zero `float`/`complex`, zero `eval`/`exec`/`pow`, and every `ast.Pow` (17 occurrences) has a strictly nonnegative integer exponent.
- **Pass-2 out-of-tree adversarial stress tests (all PASS):**
  - Lemma 3 Case A with $\delta = 1$ where the intermediate sum $Q_1 + A_0 = (0, 0)$ vanishes (`e=(-3,-3), f=-1, a=(2,2), beta=3, M=6`): cleanly skipped `0 >= 0`, derived valid $\mathrm{CP}_{\min}$ proof (`added=24 <= 81`).
  - Lemma 3 Case B(3) virtual $(0, 0)$ propagating into Case A on both even and odd $M$ (`M=16, 17`): clean early contradiction, strictly verified.
  - Lemma 3 Case B(4) hitting the **exact sharp boundary** $d_r = n \|e\|_\infty - 1$ (`n=2, d_r=7`: `added=79 <= 154`; `n=1, d_r=1`: `added=8 <= 25`).
  - Lemma 4 Case 3 zero-vector across all 5 subcases $K' \in \{0, -1, -5, 1, 3\}$: all strictly verified in $\mathrm{CP}_{\min}$.
  - Theorem 2B Step 1+2 on a depth-3 binary `CP` DAG containing a cube-clamped negative-RHS division (`-x_1 >= -3` clamped to `-x_1 >= -1`), a zero-vector division (`0 >= -2` clamped to `(0,0)` and omitted), and $17^{20}$ divisors: compiled into a verified 31-line $\mathrm{CP}_{\min}$ refutation with $W_{\mathrm{var}} = 2$.

### 4.3 Non-Blocking Editorial Nits (Logged Transparently)
1. **Chained middle inequality on `PROOF.md` lines 271 & 313:** Both bounds $S_{\mathrm{unary}}(\Pi^*) \le (n+2) L(\Pi^*) \max(W_{\mathrm{var}}(\Pi^*), W_{\mathrm{const}}(\Pi^*))$ and $S_{\mathrm{unary}}(\Pi^*) \le 5n (6nc)^{d+1} L(\Pi^*)$ are individually true directly from $1 + W_{\mathrm{const}} + n W_{\mathrm{var}} \le 1 + 4n(6nc)^{d+1} \le 5n(6nc)^{d+1}$, so bound (4) and the asymptotic $s \cdot (2nc)^{O(\log^2 s + 1)}$ hold unconditionally; however, chaining `<= (n+2) max(W_var, W_const) <= 5n (6nc)^{d+1}` puts the tighter $5n$ bound after $(n+2) \max(W_{\mathrm{var}}, W_{\mathrm{const}})$ (which can reach $3n(n+2)(6nc)^{d+1}$). Separating them via $1 + W_{\mathrm{const}} + n W_{\mathrm{var}} \le 5n (6nc)^{d+1}$ (or writing $3n(n+2)$) is a one-line cosmetic polish.
2. **Lemma 3 line 161 virtual-empty sum phrasing:** Line 211 (Lemma 4) explicitly notes that two real lines summing to $(0,0)$ are also represented as virtual $(0,0)$ without emitting $0 \cdot x \ge 0$; adding that same clause to Lemma 3 line 161 covers the Case A ($\delta = 1, Q_{r-1} + A_k = (0,0)$) edge case already handled cleanly by `verify.py`.
