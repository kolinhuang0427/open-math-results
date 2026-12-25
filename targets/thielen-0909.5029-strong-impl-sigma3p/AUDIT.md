# Blind Adversarial Pro Audit — `thielen-0909.5029-strong-impl-sigma3p`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *EPTCS* **4**:1–12 (2009) VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 3 (Final)  
**Verdict:** **`PASS`**

---

## 1. Executive Summary

The target resolves the open complexity conjecture of **Clemens Thielen and Sven O. Krumke**, *"Complexity of Strong Implementability"*, *Proceedings of the 4th Workshop on Algorithms and Computational Economics (ACAC 2009)*, *EPTCS* **4**:1–12 (2009), `doi:10.4204/EPTCS.4.1`, `arXiv:0909.5029v1` (Section 1, p. 2), proving:
- **Theorem 1:** $\mathrm{Strong Implementability} \in \Sigma_3^P$.
- **Corollary 2:** $\mathrm{Strong Implementability}$ is **not** $\mathsf{PSPACE}$-complete unless $\mathsf{PH} = \Sigma_3^P = \mathsf{PSPACE}$.

All Pass-1 (`#2461`) and Pass-2 (`#2473`) findings have been cleanly resolved and re-verified in Pass 3 (`#2474`):
1. **Pass-2 surgical fixes verified:**
   - `verify.py:32` fixed from `else (0, 0)` to **`else (0, n)`** in `divmod_int`, plus 10 sanity assertions covering `divmod_int(3, 5) == (0, 3)`, `divmod_int(-3, 5) == (-1, 2)`, `divmod_int(3, -5) == (-1, -2)`, `divmod_int(-3, -5) == (0, -3)`, and `ceil_div(3, 5) == 1`.
   - `PROOF.md:183–184` Proposition 2 / Proposition 3 citation swap fixed: L183 now cites **VoR §2, p. 8 (before Definition 8, used in Proposition 3, p. 9)** for the sum of $2^{\mathrm{poly}(n)}$ rationals slip, and L184 now cites **VoR §2, pp. 8–9 (Lemma 1 & Proposition 2)** for the product-cone extreme-ray slip.
2. **Pass-1 fixes confirmed intact:**
   - `TARGET.md` preserves bare `status: candidate`, includes `vor_url: "https://arxiv.org/pdf/0909.5029v1.pdf"` and `license: "arXiv non-exclusive distribution license 1.0 (diamond-OA EPTCS)"`, has zero raw `ACAC2009.tex`/`L...`/`\textsf`/`\emph`/`~` artifacts, and updates the Verification section to pure integer-pair arithmetic.
   - `PROOF.md` cites `Section 3 (The Single-Agent Scenario, VoR pp. 11–12, Theorem 7)` and `(see §5)` at L12, fixes the Case 3 parenthetical at L76 (`Cases 2 or 3 with bidder ℓ ≠ j, Case 4 with winner ≠ j, or Case 5`), and replaces all `ACAC2009.tex` line references with compiled VoR section/page/theorem citations.
   - `verify.py` uses pure integer-pair arithmetic (class `Q` + bit-shift `divmod_int` / `isqrt_int`), aligns `M0_bound`/`M1_bound` to exact exponent `d + 1` matching `PROOF.md:86`, and passes strict AST purity (`HITS: []`).

---

## 2. Primary-Source & Compiled VoR Verification

- **Compiled VoR PDF:** `https://doi.org/10.4204/EPTCS.4.1` resolves directly to `https://arxiv.org/abs/0909.5029v1` (*EPTCS* uses arXiv as its official diamond-OA VoR repository; EPTCS record `https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?ACAC2009.1`, Vol. **4**, pp. 1–12, published `2009-09-30`).
- **Downloaded & read all 12 pages** of `https://arxiv.org/pdf/0909.5029v1.pdf` (SHA-256 `a682520fdde6b6b82a8761103b130ea175ce6bc6fbdf797728fb5d721085c62d`).
- **OA / Journal-version check:** Published diamond-OA under `arXiv non-exclusive distribution license 1.0`. Web searches confirmed no paywalled journal extension of Thielen & Krumke's *Complexity of Strong Implementability* exists.
- **Exact statement & definitions verified against VoR:**
  - Conjecture quote in `TARGET.md` matches VoR §1, p. 2 verbatim (and notes the $\mathsf{NP}$-completeness of the $n=1$ case from VoR §3, pp. 11–12, Theorems 6–7).
  - Definitions 1–4 (VoR pp. 2–3: explicit-table deterministic mechanism design problem, social choice function $f$, payment functions $p_i$, Nash equilibrium, strong implementability) and Definitions 6–7 (VoR p. 5: truthfulness / incentive compatibility, $\Pi_2^P$-hardness/completeness baseline) match `TARGET.md` and `PROOF.md` exactly, including domain sizes, strict vs. non-strict inequalities, and rational encoding length $L$.
  - Section 5 remarks on Thielen–Krumke's own polyhedral slips match VoR §2, pp. 8–9 (text preceding Definition 8 used in Proposition 3 p. 9; Lemma 1 & Proposition 2 pp. 8–9; Algorithm 1 p. 11).

---

## 3. Mathematical Audit of `PROOF.md`

Every proof step was audited adversarially for quantifier drift, hidden assumptions, edge cases, and bit-length leaks:

1. **Lemma 1(a) ($n = 1$):** Clean characterization of single-agent strong implementability: $f$ is strongly implementable iff there exist payments $p_1 : T_1 \to \mathbb{R}$ making every $t_1 \in T_1$ a truthful maximizer AND unique outcome-enforcing equilibrium (`strict` for non-$f(t_1)$ outcomes via the standard $n=1$ payment system, matching VoR §3). No hidden non-negativity assumptions on $p_1$ or $v_1$.
2. **Lemma 1(b) ($n \ge 2$):** Self-contained characterization via the 5-case integer-game counterflag mechanism (`PROOF.md` §2).
   - Verified both directions ($\Rightarrow$ via taking the strongly implementing mechanism's payment table directly at truthful profiles; $\Leftarrow$ via the 5-case counterflag construction with explicit `M` bound guaranteeing Case 1 truthful profile is a Nash equilibrium and every non-$f(t)$-outcome profile has a profitable unilateral deviation).
   - Edge cases checked: $n = 2$ (correlated types, zero valuations, zero-difference ties), $n \ge 3$ (empty bad-equilibrium set $B$ vs. selective elimination of a bad equilibrium $b \in B$), and all subcases of Case 2 / Case 3 (bidder $\ell \ne j$ vs. $\ell = j$), Case 4 (winner $\ne j$ vs. winner $= j$), and Case 5. No circularity or omitted deviation witness.
3. **Lemma 3 (Bounded-Bit-Length Interior Point Lemma):** Clean polyhedral Carathéodory + Cramer/Hadamard bound avoiding any exponential dependence on the number of rows of the linear system; degenerate equality rows and zero systems handled cleanly.
4. **Lemma 4 (Block-by-Block Farkas Projection & Explicit Bit-Length Bounds):**
   - Correctly separates the existential payment vector $P$ from the universal bad-profile quantification over $b \in T$ (with $f(b) \ne f(t)$) and existential deviation witness $(i, t_i')$ per bad profile via Farkas' Lemma on the homogeneous/affine inequality blocks.
   - Verified Laplace cofactor / Hadamard extreme-ray bound $M_B$, strong LP duality for the strict row 0, and polynomial bit-length envelopes $B_1$ ($O(L^5)$ bits) and $B_3$ ($O(L^8)$ bits). Every exponent matches `verify.py` (including `M0_bound` / `M1_bound` exponent `d + 1`).
5. **Section 4 ($\Sigma_3^P$ Verifier $V(I, u, v, w)$):** Deterministic polynomial-time verification of the $\exists u\, \forall v\, \exists w$ certificate with explicit polynomial size bounds on $u, v, w$ and exact integer arithmetic; establishes $\mathrm{Strong Implementability} \in \Sigma_3^P$ (Theorem 1) and Corollary 2 cleanly.

---

## 4. Verification & Independent Re-Check

### 4.1 Target `verify.py` (Pass 3)
Executed `.venv/bin/python -B -W error -u targets/thielen-0909.5029-strong-impl-sigma3p/verify.py` (exit `0`, `7.48s`). Verbatim stdout:
```text
Suite 1 PASS (Lemma 1(b) counterflag: n=2 correlated w/ zeros, n=3 empty B, n=3 selective elim)
Suite 2 PASS (Lemma 3 degenerate/eq/zero + Lemma 4 nonempty rays [(1,1,0),(1,0,1)], Farkas, M_B, H_1, strict row 0)
Suite 3 PASS (end-to-end verifier_V on n=1 YES/NO/non-zero and n=2 NO w/ Farkas cert)
Suite 4 PASS (exact constants L=2,3 + M0/M1 exp d+1 + exact integer bit-length envelopes L=2..50)
Suite 5 PASS (strict AST purity: HITS: [])
ALL SUITES PASS
```

### 4.2 Independent AST & Hygiene Checks (Pass 3)
- **AST check on `verify.py`:** `LINES: 1390`, `IMPORTS: ['ast', 'itertools', 'math', 'pathlib']`, **`HITS: []`** (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `eval`, or `exec`).
- **Hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py`:** **`HYGIENE_CLEAN`** (0 raw `.tex`, `L...`, `\textsf`, `\emph`, or `~` hits).

### 4.3 Independent Zero-Shared-Code Verifier
Wrote and ran an independent, zero-import, pure-integer verifier (`/tmp/audit4_thielen_independent.py`; AST audit `INDEP_AST_HITS: []`, exit `0`, `0.01s`) testing:
1. A nontrivial $n = 2$ YES instance where $P = 0$ fails IC, a nonzero integer payment table $P$ restores IC while selectively eliminating a bad equilibrium, exact Laplace cofactor verification $\hat B_\alpha^T v = 0$, and counterflag Subcase C hitting Case 3 and Subcase B+C simultaneously.
2. Direct verification of the VoR pp. 8–9 slips (including primorial denominator growth for sums of $2^{\mathrm{poly}(n)}$ rationals).

Verbatim output:
```text
INDEP_NONZERO_P_AND_CASE3_SUBCASEC=PASS (bad_eqs=1, M=85, v_cof=[2, 0, 6])
INDEP_SEC5_SLIPS_CONFIRMED=PASS (primorial_10=6469693230)
ALL_INDEPENDENT_THIELEN_CHECKS_PASSED
```

---

## 5. Verdict

**`PASS`** — Primary source, compiled *EPTCS* **4**:1–12 VoR metadata and OA status, mathematical proof (`TARGET.md`, `PROOF.md`), and pure-integer verification (`verify.py` + independent verifier) are all completely verified and clean. Ready for Gate 3 novelty audit.
