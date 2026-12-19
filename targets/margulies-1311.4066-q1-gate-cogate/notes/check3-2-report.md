# Check Report (`check3-2`) — `targets/margulies-1311.4066-q1-gate-cogate`

- **Checker:** `check3-2` (Flash lane, independent exact-arithmetic & statement verification)
- **Date (UTC):** `2026-12-18T05:03Z`
- **Verdict:** **PASS** (statement matches primary source; clean-room and author verifiers both pass with AST `(0, 0, 0)`)

## 1. Statement & Source Fidelity (`tcn_jsc.tex`, `TARGET.md`, `PROOF.md`)

- **Primary source quotes verified verbatim against `tools/.arxiv_cache/eprint/1311.4066/tcn_jsc.tex`:**
  - §6 Open Question 1 (`tcn_jsc.tex` L2730–2732) matches `TARGET.md` L15–16 verbatim.
  - §2.1 gate/cogate convention (`tcn_jsc.tex` L238–244), §2.3 `def_sPf` (L313–314), contragradient action (L374–380), `def_pfaff_gcg` (L410–418), §3.1 `eq_ainv` (L804), and §3.2 asymmetry example (L1563) match `TARGET.md` L20–33 and `PROOF.md` §1.
- **Quantifiers & conventions checked:**
  - Covers **all** arities $n \ge 1$ (both even and odd), **both** directions ($\iff$), and both heterogeneous ($\mathrm{GL}(2,\mathbb{C})^n$, with $\mathrm{SL}(2,\mathbb{C})$ preservation via $T = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$) and homogeneous/identity cases.
  - `def_pfaff_gcg` writes $A_1,\dots,A_n \in \mathbb{C}^{2\times 2}$ while immediately applying $A_1^{-1}\otimes \cdots \otimes A_n^{-1}$ for cogates; §2.3 (L347 $\mathrm{GL}\,V_i$, L366–380) and `eq_ainv` (L804, L809) confirm invertibility ($A_k \in \mathrm{GL}(2,\mathbb{C})$) is the intended meaning of "change of basis".
  - **Minor non-blocking typo noted in `PROOF.md` L63:** In the parenthetical remark for $P = T$ on the converse direction, `PROOF.md` writes `$(T^{-1})^{\otimes n}|I^c\rangle = (-1)^{|I^c|} |I\rangle$`; the operation actually applied to the sum $\sum_{I} \beta\,\mathrm{Pf}(\Theta|_{I^c})|I\rangle$ in L62 is $(T^{-1})^{\otimes n}|I\rangle = (-1)^{|I^c|}|I^c\rangle$, where $|I^c|$ is even whenever $\mathrm{Pf}(\Theta|_{I^c}) \neq 0$, so $(-1)^{|I^c|} = 1$ and L62–63 remain completely valid.
- **Novelty (`CHARTER.md` L15):** Gate 2 passed in `#115` (`notes/novelty-gate2-watch3-2.md`).

## 2. Clean-Room Independent Verifier (`notes/check3_2_indep_verify.py`)

Written before inspecting `verify.py`, directly from `tcn_jsc.tex` (`S_n^Pf` Pfaffian definition, `def_sPf`, L374 ket/bra action):
- Verified `tcn_jsc.tex` Example 2.5 (`ex_pfaff_gcg`, L423–444) over $\mathbb{Q}(5^{1/4})$ to cross-check ket and contragradient bra conventions.
- Verified Lemma 1 (`X^{\otimes n}\mathrm{sPf}(\Xi) = T^{\otimes n}\mathrm{sPf}(\Xi) = \mathrm{sPf}^*(\Xi)`) symbolically for general skew-symmetric $\Xi$ at all arities $n = 1, 2, 3, 4, 5, 6$.
- Verified Theorem 1 (both directions $\iff$, both $X(A_k^{-1})^T$ and $T(A_k^{-1})^T$/$T^{-1}(B_k^{-1})^T$ variants, $\mathrm{SL}(2,\mathbb{Z})$ preservation, homogeneity, and $\alpha=0$) symbolically for $n = 1, 2, 3$ and with exact rational/integer $\mathrm{GL}(2,\mathbb{Q})$ and $\mathrm{SL}(2,\mathbb{Z})$ instances for $n = 1, 2, 3, 4, 5, 6$ (even and odd).
- Verified §3.2 asymmetry example $G_{\mathrm{asym}}$ (explicit $(A\otimes B\otimes C)$ solution, Gröbner-basis inconsistency `[1]` for $(A^{-1}\otimes B^{-1}\otimes D^{-1})C_{\mathrm{asym}}$, and explicit unrestricted Pfaffian certificates via $X$ and $T$).
- Command: `.venv/bin/python -B -W error -u targets/margulies-1311.4066-q1-gate-cogate/notes/check3_2_indep_verify.py` -> exit `0`, `PASS`.
- AST check: `(0, 0, 0)` (0 float/complex constants, 0 `float`/`complex` calls, 0 `math`/`cmath`/`numpy`/`scipy`/`random` imports).

## 3. Target `verify.py` Inspection & Execution

- Inspected `targets/margulies-1311.4066-q1-gate-cogate/verify.py` (248 lines): non-vacuous exact-arithmetic checks covering Laplace-expansion Pfaffians, symbolic Lemma 1 ($n=1..6$), symbolic heterogeneous bijection ($n=1..3$), exact rational heterogeneous bijection ($n=5,6$) for both $X$ and $T$, and §3.2 Gröbner-basis asymmetry check.
- Command: `.venv/bin/python -B -W error -u targets/margulies-1311.4066-q1-gate-cogate/verify.py` -> exit `0`, `PASS`.
- AST check: `(0, 0, 0)`.
