# Independent Verification Report (`check2-2`) — `margulies-1311.4066-pfaffian-swap`

**Verdict:** **PASS**
**Date (UTC):** 2026-12-17
**Target:** `targets/margulies-1311.4066-pfaffian-swap/`

## 1. Verbatim Primary-Source Statement & CHARTER.md L15 Check

- **Primary source checked:** `tools/.arxiv_cache/eprint/1311.4066/tcn_jsc.tex` (Susan Margulies and Jason Morton, `arXiv:1311.4066v1`).
  - `TARGET.md` L15, L17, L21 match `tcn_jsc.tex` L2296 (`thm_cnot12_br` dangling wires $\langle 1|$, $\langle 0|$), L2320 (`ex_const`), L2414 (`sec_swap`: modeling `SWAP` as a Pfaffian tensor contraction network fragment under heterogeneous change of basis), and L2734 (Section 6 Open Question 3: *"If a given gate/cogate is not Pfaffian (such as SWAP), does there exist a decomposition that is Pfaffian?"*) verbatim.
  - Setup & conventions match `tcn_jsc.tex`: networks are bipartite (L249) and planar (`def_decomp_gcg`, L2421–2425); local basis matrices $A_e, B_r$ are invertible in $\mathrm{GL}(2,\mathbb{C})$ (`def_pfaff_gcg` L410–418 and `eq_ainv` L804); and the cogate basis convention `A^{-1}<0| = det(A)^{-1}(a_{11}<0| - a_{01}<1|)` (`tcn_jsc.tex` L374–381) acts by $(A^{-1})^T$ in bra coordinates, matching Theorem 4.4's certificates (`tcn_jsc.tex` L2058, L2076).
  - **CHARTER.md L15:** Fully settled in the negative for finite planar bipartite Pfaffian fragments with arbitrary $\mathrm{GL}(2,\mathbb{C})$ edge basis changes simulating `SWAP` (§4, §5 `def_decomp_gcg`, §6 Q3) and fixing the dangling wires of `CNOT12_br` in Theorem 4.4.

## 2. Independent Zero-Float Verification (`notes/check2_2_indep_verify.py`)

Written from scratch from `PROOF.md` and `tcn_jsc.tex` **before** reading `verify.py`.

- **Command:** `.venv/bin/python targets/margulies-1311.4066-pfaffian-swap/notes/check2_2_indep_verify.py`
- **Output:** `PASS: independent zero-float verification of all lemmas, invariants, and Theorem 4.4 certificates succeeded.`
- **Self-AST float check:** Built-in AST check passed with zero float literals, zero `/` (`ast.Div`) nodes, and zero `float` identifiers.
- **Exact checks verified:**
  - **Lemma 1:** Exact matricization ranks of `SWAP` across all 7 bipartitions ($2$ on singletons, $4$ on $\{1,2\}|\{3,4\}$ and $\{1,4\}|\{2,3\}$, $1$ only on crossing $\{1,3\}|\{2,4\}$).
  - **Lemma 2:** Exact contraction of $I_2 = \mathrm{sPf}(J_2)$ and the 3-edge parity-flip gadget ($C_{\mathrm{id}}, G_{\mathrm{aux}}, C_{\mathrm{aux}} \to X$); symbolic verification of $\langle \mathrm{sPf}^*(\Theta) \mid \mathrm{sPf}(\Xi) \rangle = \mathrm{Pf}(\widetilde{\Theta} + \Xi)$ for $m = 2, 4, 6$; symbolic $(4+2)$ $\varepsilon$-regularized Pfaffian Schur complement identity; concrete planar singular-$D_{\mathrm{int}}=0$ fragment landing in $\overline{\mathcal{P}_4}\setminus\mathcal{P}_4$ ($v_{0000}=0$); concrete odd-$m_{\mathrm{int}}$ fragment landing in $(X\otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$; and $D_4$ dihedral invariance of the Plücker relation vs. failure on non-planar swap $(2,3)$.
  - **Lemma 3:** Symbolic proof of $H(\mathrm{sPf}(\Xi)) = 2(u+w)$, $L(\mathrm{sPf}(\Xi)) = -(v'-w)^2$, $D_6(\mathrm{sPf}(\Xi)) = 4(u+w)(v'-w)^2$, and $F(\mathrm{sPf}(\Xi)) \equiv 0$; symbolic vanishing on the $v_{0000}=0$ boundary stratum of $\overline{\mathcal{P}_4}$ and $(X\otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$; $F(\mathrm{SWAP}) = 4$; symbolic 1-leg-at-a-time $\mathrm{GL}(2,\mathbb{C})$ covariance on all 4 legs; and 10 randomized $\mathrm{GL}(2,\mathbb{Z}[i])^4$ covariance checks.
  - **Theorem 2:** Exact verification of all 4 Pfaffian certificates in Theorem 4.4 (`CNOT12`, `CNOT1`, $\cgtop$, $\cgbot$), $E|1\rangle = (2i, -1/4)^T$, $F|0\rangle = ((-1+i)/2, 1-i)^T$ (both with two nonzero coordinates), and 1-arity planar parity closure examples.

## 3. Author Verifier Audit (`verify.py`)

Inspected and executed **after** completing `notes/check2_2_indep_verify.py`:

- **Command:** `.venv/bin/python targets/margulies-1311.4066-pfaffian-swap/verify.py`
- **Output:** `PASS`
- **AST check:** `floats=[], truedivs=[], float_names=[34]` (line 34 is `assert_zero_floats`'s own `isinstance(node.value, float)` check; strictly zero floating-point arithmetic or `/` division).
- **Non-vacuity:** Performs symbolic verification of Lemma 3 invariants and covariance, exact verification of Theorem 4.4 certificates, the 3-edge bit-flip gadget, exact $\mathbb{Z}[i]$ tests of Lemma 2 on 2-cycle mixed-arity planar fragments, singular-$D_{\mathrm{int}}$ degeneration, non-contiguous non-crossing block contraction, 1-arity parity closure, and `SWAP` matricization ranks.
