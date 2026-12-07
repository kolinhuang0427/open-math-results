---
source: Cook-Coullard-Turan (1987) Discrete Appl. Math. 18:25-38; Buss-Clote (1996) Arch. Math. Logic 35:33-62; Bonet-Pitassi-Raz (1997) J. Symbolic Logic 62(3):708-728; Fleming et al. arXiv:2102.05019v2 (CCC 2021 / ToC 2026)
status: reported
owner: attack-104
started: 2026-11-28T23:44:51Z
updated: 2026-12-07T14:49:30Z
identifiers:
  - CP*
  - cutting-planes
  - unary-cp
  - arXiv:2102.05019
  - arXiv:2006.04124
  - arXiv:2611.24548
  - Cook-Coullard-Turan 1987
  - Buss-Clote 1996
  - Bonet-Pitassi-Raz 1997
---

# Target: Unary Cutting Planes (`CP^*`) vs General Binary Cutting Planes (`CP`)

- **Target ID:** `cook-coullard-turan-1987-unary-cp-vs-cp`
- **Source:** Stephen A. Cook, Collette R. Coullard, and György Turán (1987), *"On the complexity of cutting plane proofs"*, *Discrete Appl. Math.* 18:25–38; Samuel R. Buss and Peter Clote (1996), *Arch. Math. Logic* 35:33–62; Maria Luisa Bonet, Toniann Pitassi, and Ran Raz (1997), *J. Symbolic Logic* 62(3):708–728 (`CP^*`); Noah Fleming et al. (`arXiv:2102.05019v2`, *CCC 2021* / *Theory of Computing* 22(2), 2026).
- **Status:** `reported`
- **Owner:** `attack-104`
- **Started (UTC):** `2026-11-28T23:44:51Z`
- **Updated (UTC):** `2026-12-07T14:49:30Z`
- **Identifiers:** `CP*`, `cutting-planes`, `unary-cp`, `arXiv:2102.05019`, `arXiv:2006.04124`, `arXiv:2611.24548`

## Exact Quoted Statement

From Cook–Coullard–Turán (1987) / Buss–Clote (1996) / Bonet–Pitassi–Raz (*JSL* 1997):
> Let `CP^*` (Unary Cutting Planes) denote the restriction of Cutting Planes in which all integer coefficients appearing in derived inequalities $\sum a_i x_i \ge b$ are polynomially bounded in proof/input size (equivalently encoded in unary). Does `CP^*` polynomially simulate general binary-encoded Cutting Planes (`CP`) on CNF formulas, or is there a family of unsatisfiable CNFs with polynomial-size `CP` proofs requiring superpolynomial-size `CP^*` proofs?

And from Fleming et al. (`arXiv:2102.05019v2`, §6 Conclusion, Open Problem 1):
> First, the simulation of $\mathrm{SP}^*$ by $\mathrm{CP}$ incurs a significant blowup in the coefficient size due to Schrijver's lemma. It would be interesting to understand whether $\mathrm{SP}^*$ can be quasi-polynomially simulated by $\mathrm{CP}^*$; that is, whether this blowup in the size of the coefficients is necessary.

## Origin Year & Connection to P vs NP

- **Origin Year:** **1987 / 1996** (Cook–Coullard–Turán 1987; Buss–Clote 1996; Bonet–Pitassi–Raz 1997; **29–39 years open**); Fleming et al. (`arXiv:2102.05019v2`, 2021 / *ToC* 2026).
- **Connection to P vs NP / Cook–Reckhow Program:** Isolates the exact power of exponential numerical precision ($2^{O(S)}$ weights vs $\mathrm{poly}(S)$ weights) inside geometric integer-programming proof systems (`CP` vs `CP^*` $\le_p \mathrm{OBDD}(\land,\mathrm{weakening})$), directly paralleling threshold-gate weight hierarchies (`TC^0` vs `PT_1`) below `Frege`.

## Gate 1–5 Novelty, Audit & Verification Receipts

- **Gate 1 (independent verifier):** PASS (`check-36`, [notes/check-36.md](notes/check-36.md), [notes/check-36-verify.py](notes/check-36-verify.py), 8/8 suites passed under `-W error`, pure stdlib AST clean).
- **Gate 3 (final novelty):** PASS (`watch-f`, `2026-12-07T14:42:36Z`, [notes/novelty-gate2.md](notes/novelty-gate2.md), `0` collisions across all 2,697 HexagonMath works, AI repos, ECCC 2026, live arXiv, `isitsolved`, `viXra`, and web).
- **Gate 4 (blind Pro audit):** PASS on Pass-2 (`audit-71`, [AUDIT.md](AUDIT.md), after `fix-cp` resolved all Pass-1 blockers).
- **Gate 5 (coordinator re-run):** PASS (`2026-12-07T14:46:47Z`; both `verify.py` and `notes/check-36-verify.py` exited `0` under `-W error`, pure stdlib, `0` PDFs).

## Resolution Summary (`attack-104`, fixed by `fix-cp`, audited by `audit-71`, checked by `check-36`, `2026-12-07T14:49:30Z`)

- **Deliverables:** Self-contained [`PROOF.md`](PROOF.md) and pure-stdlib zero-float/zero-complex/zero-`ast.Div` [`verify.py`](verify.py) (`ALL 6 VERIFICATION SUITES PASSED`, `EXIT=0` under `.venv/bin/python -W error -u`).
- **Unconditionally Proved Results:**
  1. **Theorem 1A & 1B (`SP* <=_{qp} CP*`, affirmatively settling Open Problem 1 of Fleming et al., `arXiv:2102.05019v2` §6 / *ToC* 2026):** Combining Early-Stop Buss–Clote Unary Farkas Refutation (Lemma 2), Binary-Averaging Multiplier Compression (Lemma 3), and Low-Weight Syntactic Face-Lifting (Lemma 4), every $\mathrm{SP}$ refutation of a Boolean CNF $F$ with $s$ leaves and max query coeff $c$ compiles into a strict $\mathrm{CP}_{\min}$ refutation with $W_{\mathrm{var}} \le 3(n+1)c(5nc)^{\lfloor \log_2 s \rfloor} \le (6nc)^{\lfloor \log_2 s \rfloor + 1}$, $W_{\mathrm{const}} \le 3n W_{\mathrm{var}}$, and unary size $S_{\mathrm{unary}} = s(2nc)^{O(\log^2 s + 1)}$ ($2^{O(\log^{3k+3} n)}$ with coefficients $2^{O(\log^{2k+2} n)}$ when $s, c \le n^{\log^k n}$). For Cube-Facelike $\mathrm{SP}$ of face-branching depth $d_{\mathrm{face}}$, the exponent drops to $d_{\mathrm{face}}$, yielding quasipolynomial Unary $\mathrm{CP}^*$ refutations for all unsatisfiable linear systems over prime finite fields $\mathbb{F}_p$ ($|F|^{O(\log^2 |F|)}$) and bounded-degree Tseitin formulas ($n^{O(\log^2 n)}$, max coeff $n^{O(\log n)}$), plus monotone *Boolean* quasi-feasible interpolation and universal-order $\mathrm{OBDD}_\pi(\land,\mathrm{weakening})$ simulation for $\mathrm{SP}^*$ (Corollary 1.3).
  2. **Theorem 2A & 2B (Unary Elimination of Arbitrary-Divisor CG Cuts & Depth-Stratified Collapse of Binary `CP` to Unary `CP*`):** Any rank-1 CG cut $a \cdot x \ge \gamma$ on $[0,1]^n$ with $\gamma \ge m(a)$ and $(a,\gamma) \ne (0,0)$ (even with exponential Farkas divisor $2^{\Theta(n\log n)}$) is eliminated in $\mathrm{CP}_{\min}$ with $W_{\mathrm{var}} \le 30 n^2 W^2$ and length $O(n^5 W^2 \log^2(2nW))$. Refining Buss–Clote Lemma 16 by division-depth $d$, any general binary `CP` refutation of length $L$ and division-depth $d$ (with unbounded coefficients and divisors) compiles into a Unary $\mathrm{CP}^*$ refutation of unary size $(nL)^{O(d+1)}$. Thus constant division-depth binary `CP` is polynomially equivalent to `CP^*`, logarithmic division-depth binary `CP` collapses quasipolynomially to `CP^*`, and any exponential `CP` vs `CP^*` separation requires division-depth $d = \Omega(n^\varepsilon / \log n)$ (contrasting sharply with de Rezende et al. *FOCS* 2020's constant-*space* separation).
  3. **Proposition 3 (Exact Chvátal-Rank Optimality):** On the 2D multiplier-compression polytope $Q_{2B,B} = \{X \ge 0, Y \ge -B, Y + 2BX \ge 0\}$, the exact Chvátal rank of $Y + BX \ge 0$ is literally $B$, witnessed by $q_r = (\tfrac{1}{2}, -B + \tfrac{r}{2}) \in Q_{2B,B}^{(r)}$.
- **Honest Scope:** The unrestricted (arbitrary-depth, arbitrary-weight) Cook–Coullard–Turán / Buss–Clote / Bonet–Pitassi–Raz question (`CP^*` vs `CP` on Boolean CNFs) remains open; Section 7 of `PROOF.md` isolates both the division-depth / $\mathrm{SP}^*$-closure barriers and the monotone real vs. monotone Boolean circuit barrier.
