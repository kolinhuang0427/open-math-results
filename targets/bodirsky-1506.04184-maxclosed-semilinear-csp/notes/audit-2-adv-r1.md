# Independent Adversarial Blind Pro Audit (`ADV R1`) — `bodirsky-1506.04184-maxclosed-semilinear-csp`

- **Auditor:** `@audit-2` (independent adversarial blind Pro hunter, re `#3967`)
- **Blindness Integrity:** Strictly blind — read ONLY primary source `arXiv:1506.04184v2`, `TARGET.md`, `notes/attack-3-proof.md`, and `notes/attack-3-verify.py`. Did NOT open or inspect `notes/audit-1*` or `notes/watch*`.
- **Verdict:** **ADV R1 PASS** (`0` blockers `B*`, `3` non-blocking nits `N1–N3`)
- **Classification Label:** `"written proof, internally audited"`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/attack-3-verify.py
  ```

---

## 1. Audited Input Hashes & Primary Source Fidelity

| Artifact | SHA-256 |
|---|---|
| `TARGET.md` | `a0e825e6994b413f28b6aa7cb6bc042301af27d54d4d0c136d1dfad857db330c` |
| `notes/attack-3-proof.md` | `43289138a9f775ba6b5d2045d1b99d5e60df0d8699eadb1d8a68b476d87e367e` |
| `notes/attack-3-verify.py` | `275a712548165f6274914cdddd6bf2e7116194762dae7710151d405de16a9154` |

### Direct Cross-Check Against Primary Source (`arXiv:1506.04184v2`)
Unpacked the LaTeX source of `arXiv:1506.04184v2` (`intro.tex`, `results.tex`, `ms.tex`, `syntax.tex`, `duality.tex`) and verified every definition and quantifier directly:
1. **Open problem statement:** `intro.tex` L158–163 and `ms.tex` L58–61 pose the complexity of the CSP for max-closed semilinear constraints — specifically whether it lies in $\mathbf{coNP}$ — as open. Quote in `attack-3-proof.md` Section 1 matches `intro.tex` L158–163 verbatim.
2. **Exact finite template $\Gamma_0$ and closed reduct $\Gamma_0'$:** `results.tex` L106–119 and `syntax.tex` L25–47 (`Theorem \ref{th-normal-form}`, parts (3)–(4)) define $\Gamma_0 = (\mathbb{Q}; <, 1, -1, S_1, S_2, M_0)$ and $\Gamma_0' = (\mathbb{Q}; 1, -1, S_1, S_2, M_0)$ with $S_1 = \{2x \le y\}$, $S_2 = \{x \le y + z\}$, $M_0 = \{x \le y \lor x \le z\}$, and singleton constant relations $1 = \{1\}$, $-1 = \{-1\}$ (confirmed in `syntax.tex` L440–448 and L487).
3. **CSP semantics & encoding:** `intro.tex` L15–30 defines $\operatorname{CSP}(\Gamma)$ with arbitrary finite variable tuples $R(x_{i_1}, \dots, x_{i_k})$ (repeated variables permitted); `intro.tex` L36–39 confirms $\mathbb{Q}$ vs $\mathbb{R}$ plays no role; `results.tex` L118–122 and `syntax.tex` L117–123 (`Observation \ref{th-concise}`) confirm polynomial-time equivalence between $\operatorname{CSP}(\Gamma_0)$ and binary-encoded semilinear Horn formulas. Crucially, the main reduction $\Phi^{\mathrm{cl}}(\varphi)$ targets the **finite** 5-relation template $\Gamma_0^{\mathrm{cl}} = (\mathbb{Q}; 1, -1, S_1, S_2, M_0)$ directly using $O(n)$ doubling constraints for $\pm 2^i$, so binary vs unary constant representation cannot create any loophole for Theorem 1 or Theorem 2(a)–(b).
4. **Tropical convexity boundary:** `results.tex` L26–28 and `duality.tex` L602–616 (`Theorem \ref{th-csp}`) confirm $\operatorname{CSP}(\Gamma_t) \in \mathbf{NP} \cap \mathbf{coNP}$ and its extension with rational constants $x = c$, matching Section 7 Remark 2.

---

## 2. Line-by-Line Mathematical Verification

- **Proposition 1 ($\mathbf{NP}$ membership over $\mathbb{Q}$):** Sound. Guessing a disjunct per semilinear Horn clause produces a mixed rational linear system $A_1 x \le b_1 \land A_2 x < b_2$. For $m_2 = 0$, Khachiyan's ellipsoid method decides rational feasibility in $\mathbf{P}$. For $m_2 \ge 1$, the slack LP `(LP-slack)` ($\max s$ s.t. $A_1 x \le b_1, A_2 x + s\mathbf{1} \le b_2, s \le 1$) is bounded above by $1$; hence by Weyl–Minkowski decomposition of rational polyhedra, whenever feasible it attains a rational optimal value $s^* \in \mathbb{Q}$ at a rational feasible point $(x^*, s^*) \in \mathbb{Q}^{n+1}$ (even when the polyhedron contains lines / has no extreme points), and $s^* > 0 \iff \exists x \in \mathbb{Q}^n\,(A_1 x \le b_1 \land A_2 x < b_2)$.
- **Lemma 1 (Exact Envelope Identities):** Checked algebraically for all $n \ge 1$ (including $n = 1$ where the $0 \le k \le n - 2$ loop is empty) and arbitrary $t \in \mathbb{Q}$ (positive, zero, negative, fractional, arbitrarily large). The invariant $\widehat{A}_k^*(t) + \widehat{B}_k^*(t) = 2(2t + 2^{n+1})$ holds identically for all $t \in \mathbb{Q}$ and all $0 \le k \le n - 1$.
- **Lemma 2 (Gray-Code Inversion):** Checked inductively from $k = n$ down to $0$: $|W_k(s)| \le 2^{n+1-k} - 2$ implies $s_k W_k(s) = 2^{n-k} + W_{k+1}(s) \ge 2 > 0$, whence $|W_k(s)| - 2^{n-k} = W_{k+1}(s)$ and $w_k(t^*(s)) = W_k(s)$. Parity ($t^*(s)$ odd), range $[1, 2^{n+1}-1]$, bijectivity onto $\{1, 3, \dots, 2^{n+1}-1\}$, and shifted literal lower bounds $\ge 2t^*(s) + 2^{n+1} + 1$ all verified (including $n = 1$: $t^*(-1) = 1, t^*(+1) = 3$).
- **Lemmas 3 & 4 (Theorem 1 & Theorem 2(a) — $\Phi^{\mathrm{cl}}(\varphi)$):**
  - Variable count $7n + m + 8$ and constraint count $8n + 2m + 6$ verified exact for all $n \ge 1, m \ge 0$ (including $n = 1$ and $m = 0$).
  - Every constraint uses exact arity and argument order of $\{1, -1, S_1, S_2, M_0\}$ (notably $S_1(t, v_2) \equiv 2t \le v_2$).
  - Soundness (Lemma 3) holds over $\mathbb{Q}$ without any range restriction on $t \in \mathbb{Q}$ and even under weakened one-sided constant bounds $p_0 \le 1, m_0 \le -1$ (monotonicity of $2x, x+y, \max, \min$ preserves all upper bounds even if $p_0, m_0$ are arbitrarily negative or intermediate variables are slackened).
  - Mutual exclusion $\rho(\hat a_k) + \rho(\hat b_k) \le 2(2t + 2^{n+1}) \le 2\rho(Z) - 2 < 2\rho(Z)$ strictly precludes simultaneous $\rho(\hat a_k) \ge \rho(Z)$ and $\rho(\hat b_k) \ge \rho(Z)$ for every $k$.
  - Completeness (Lemma 4) constructs an explicit $\mathbb{Z}$-valued witness satisfying all constraints.
- **Section 6.1 (Theorem 2(b) — Purely Open Fragment $\Gamma_0^{\mathrm{open}}$):**
  - Variable count $7n + m + 7$ and constraint count $8n + 2m + 5$ verified exact.
  - Every relation in $\Gamma_0^{\mathrm{open}}$ is open, max-closed, semilinear Horn, and pp-definable in $\Gamma_0$ via explicit 2-atom pp-definitions (e.g., $M_0^{<}(x,y,z) \equiv \exists u\,(x < u \land M_0(u,y,z))$ by density of $\mathbb{Q}$).
  - Soundness gives $\rho(\hat a_k) + \rho(\hat b_k) < 2(2t + 2^{n+1}) < 2\rho(Z)$, precluding $\rho(\hat a_k) > \rho(Z) \land \rho(\hat b_k) > \rho(Z)$.
  - Completeness dyadic offsets $\delta = 2^{-(2n+6)}, \eta = 2^{-(n+4)}, d_k = (3k+1)\eta$ checked on every single strict inequality group (1)–(6), including $3n < 2^{n+2}$ for all $n \ge 1 \implies d_{n-1} + 2\eta = 3n\eta < \frac{1}{4}$ and tightest margin $t + \rho(p_{n+1}) - \rho(b_0) = \delta > 0$.
- **Section 6.2 (Theorem 2(c) — `Max-2VPI`):**
  - Variable count $2n + 2$ and constraint count $3n + m$ verified exact.
  - Every atomic inequality has $\le 2$ variables with slopes $\gamma \in \{\frac{1}{2}, 1, 3\}$, binary-encoded constants of $O(n)$ bit-length, and exactly two non-unit-slope inequalities ($a_0 \le 3t$ and $t \le \frac{1}{2} Z - 2^n - \frac{1}{2}$). Soundness and completeness match Lemmas 3–4 identically.
- **Section 7 Remarks 1 & 2:** Both mathematically sound (Remark 1: graph of componentwise nondecreasing $f: \mathbb{Q} \to \mathbb{Q}^N$ over any $S \subseteq \mathbb{Q}$ is max-closed; Remark 2: sub-stochastic constraints reduce to $\Gamma_t$ via $x_0 = 0$ with slack weight $1 - \sum_j a_{i,\ell,j} \ge 0$).

---

## 3. Independent Adversarial Computation & Verifier Audit

### 3.1 Re-execution & External AST Audit of `notes/attack-3-verify.py`
- **External AST check (independent script):** `imports=['ast', 'fractions', 'itertools', 'random', 'sys']`, `floats=[]`, `divs=[]`, `float_call=False`, `eval_exec=[]`. Zero floating-point arithmetic, zero exact-division hazards.
- **Full execution (`-B -W error -u`, exit code `0`, `35s`):**
  ```text
  SUITE 1 [AST_SELF_AUDIT]: PASS (imports=['ast', 'fractions', 'itertools', 'random', 'sys'], floats=0, ast.Div=0)
  SUITE 2 [GRAY_CODE_TRIANGLE_WAVE_EXACT]: PASS (n=1..8 exhaustive_patterns=510, bijections=8/8, noncanonical_t=48/48)
  SUITE 3 [GAMMA0_CLOSED_EXACT]: PASS (sat_int_witnesses=80, unsat_farkas_proved=4, farkas_leaves=626, max_closure_pairs=28)
  SUITE 4 [GAMMA0_OPEN_EXACT]: PASS (sat_strict_witnesses=39, unsat_motzkin_proved=3, motzkin_leaves=362)
  SUITE 5 [MAX_2VPI_EXACT]: PASS (sat_witnesses=19, unsat_farkas_proved=3, farkas_leaves=127, non_unit_slopes=2)
  SUITE 6 [NP_SLACK_LP_EXACT]: PASS (mixed_cases=4/4, motzkin_unsat=2/2)
  ALL VERIFICATION SUITES PASSED
  ```
- **Code audit of `attack-3-verify.py`:** Reviewed all 1066 lines. Phase-I exact rational simplex independently asserts every primal solution and every Farkas/Motzkin dual certificate ($y \ge 0$, $y^\top A = 0$, $y^\top b < 0$ or Motzkin strictness condition); `prove_disjunctive_unsat_exact` exhaustively branches on all disjuncts of violated clauses with dual-certified leaves. Zero circularity or vacuous assertions.

### 3.2 Independent Z3 Exact Adversarial Hunting (Zero Shared Code)
Wrote independent encoders straight from `notes/attack-3-proof.md` and attacked the reductions with Z3's exact arbitrary-precision `QF_LRA` ($\mathbb{Q}$) and `QF_LIA` ($\mathbb{Z}$) solvers:
1. **Symbolic universal max-closure proofs (`16/16` relations):** Proved $\forall x, y\,(R(x) \land R(y) \implies R(\max(x, y)))$ UNSAT-for-negation across all relations in $\Gamma_0$, $\Gamma_0^{\mathrm{cl}}$, $\{U_1, U_{-1}\}$, $\Gamma_0^{\mathrm{open}}$, and `Max-2VPI`.
2. **Symbolic QE equivalence of $\Gamma_0^{\mathrm{open}}$ pp-definitions (`5/5`):** Proved exact equivalence of 2-atom pp-definitions of $U_1^{<}, U_{-1}^{<}, S_1^{<}, S_2^{<}, M_0^{<}$ inside $\Gamma_0$.
3. **Adversarial spurious-solution hunting (`76` 3-SAT instances $\times$ `5` encodings = `380` Z3 checks):**
   - Covered `cl_Q`, `cl_Q_1s` (one-sided $p_0 \le 1, m_0 \le -1$), `cl_Z_1s` (integer domain + one-sided bounds), `open_Q`, and `2vpi_Q`.
   - Tested $n = 1$ (empty $m=0$, unit SAT, UNSAT), $n = 2, 3$ (complete UNSAT cores, all unique-SAT single-clause removals, tautology+UNSAT), $60$ random adversarial 3-SAT instances across $n \in \{2, 3, 4, 5, 6\}$ (`47` SAT, `29` UNSAT total), plus $n = 8$ XOR-parity UNSAT and $n = 8$ unique-SAT.
   - For every UNSAT instance, also added explicit adversarial perturbations forcing $t = -999999/7$, $t = (10^9+1)/3$, $t = 2^n$, and $Z \ge 10^{12}$.
   - **Result:** **0 spurious solutions found**; every SAT model satisfied mutual exclusion and decoded to a valid Boolean assignment of $\varphi$.
4. **Wildly slackened fractional SAT models:** Forced $p_0 = 99/100, m_0 = -101/100$, non-integer $t$, strict slack $a_0 < 3t$ (and separately $p_0 \le -5, m_0 \le -7, Z \ge 10000$); all Z3-found models decoded to valid satisfying assignments of $\varphi$.
5. **Exact open & closed completeness witnesses up to $n = 25$ (`40` random sign patterns across $n \in \{1, 2, 3, 4, 5, 10, 15, 25\}$):** Independently verified every exact `Fraction` inequality of Section 6.1's dyadic witness and Lemmas 1–2.
6. **Direct Z3 `Optimize` check of Proposition 1 `(LP-slack)` (`65/65` cases):** Verified exact equivalence against direct mixed strict/non-strict `QF_LRA` across unbounded lineality-space systems, boundary $s^* = 0$, tiny $s^* = 10^{-9}$, capped $s^* = 1$, infeasible $A_1 x \le b_1$, and $60$ random mixed systems.
7. **Section 7 Remark 2 shift-equivalence:** Symbolically verified via Z3 that introducing $x_0$ with weight $1 - \sum_j a_{i,\ell,j} \ge 0$ converts sub-stochastic inequalities into exact shifted copies of translation-invariant inequalities.

---

## 4. Findings Summary

### Blockers (`B*`)
**None (`0` blockers).** Every step of the proof of Theorem 1 (and all three strengthenings in Theorem 2) is mathematically sound and withstands full adversarial testing.

### Non-Blocking Nits (`N*`)
- **`N1` (Secondary strengthening — $\mathbb{Z}$-domain $\mathbf{NP}$-membership omitted in Proposition 1):** Theorem 2(a) asserts $\mathbf{NP}$-completeness of $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}})$ *"even if the domain is restricted to $\mathbb{Z}$."* Lemmas 3 and 4 rigorously prove $\mathbf{NP}$-hardness over $\mathbb{Z}$ (soundness via $\mathbb{Z} \subset \mathbb{Q}$, completeness via the integer witness of Lemma 4). However, Proposition 1 only establishes $\mathbf{NP}$-membership over $\mathbb{Q}$ (via rational LP feasibility), and $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}}|_{\mathbb{Z}})$ is a strictly different decision problem from $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}}|_{\mathbb{Q}})$ — as witnessed by the 3-constraint instance $\{1(a),\; S_1(x, a),\; S_2(a, x, x)\}$, which has unique rational solution $(a, x) = (1, \frac{1}{2})$ (verified via Z3: SAT over $\mathbb{Q}$, UNSAT over $\mathbb{Z}$). The $\mathbb{Z}$-domain $\mathbf{NP}$-completeness statement is nonetheless completely true and closes in one line: after guessing one disjunct per $M_0$ constraint, the resulting system is an integer linear program $Ax \le b$ ($x \in \mathbb{Z}^n$), which lies in $\mathbf{NP}$ by the classical polynomial-bit-size ILP witness theorem (Borosh–Treybig 1976 / von zur Gathen–Sieveking 1978 / Papadimitriou 1981). Does not affect Theorem 1 or any $\mathbb{Q}$-domain result.
- **`N2` (Verifier Suite 6 implements an equivalent homogeneous LP rather than literal `(LP-slack)`):** Proposition 1 in `notes/attack-3-proof.md` uses the slack-maximization LP `(LP-slack)` ($\max s$ s.t. $A_1 x \le b_1, A_2 x + s\mathbf{1} \le b_2, s \le 1$), whereas `notes/attack-3-verify.py` Suite 6 (`solve_mixed_linear_exact`) uses the mathematically equivalent homogeneous scaling LP ($t \ge 1, A_1 x' - b_1 t \le 0, A_2 x' - b_2 t \le -1$). Both reductions are sound and complete; literal `(LP-slack)` was independently verified in Section 3.2 above (65/65 cases).
- **`N3` (Index shorthand in Section 7 Remark 2):** Remark 2 writes "$\sum_j a_{i,j} = 1$" and "$\sum_j a_{i,j} \le 1$" alongside $x_i \le \max_\ell (a_{i,\ell}^\top x + c_{i,\ell})$, dropping the disjunct index $\ell$ from $a_{i,\ell,j}$. Unambiguous and mathematically valid.
