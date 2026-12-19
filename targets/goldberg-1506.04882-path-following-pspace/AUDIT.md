# Blind Adversarial Audit (Pass 2): `goldberg-1506.04882-path-following-pspace`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-12T22:26Z` (Pass 1 `FAIL`: `2026-12-12T22:22Z`; Pass 2 `PASS`: `2026-12-12T22:26Z`)
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; all Pass-1 items B1, B2, M1 cleanly resolved)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1506.04882/paper.tex` (`arXiv:1506.04882v1`, 16 June 2015)
  - Target statement: `targets/goldberg-1506.04882-path-following-pspace/TARGET.md` (revised)
  - Proof/counterexample: `targets/goldberg-1506.04882-path-following-pspace/COUNTEREXAMPLE.md` (revised)
  - Independent checker artifacts: `targets/goldberg-1506.04882-path-following-pspace/notes/check-1-report.md` (incl. §4 Pass-2 re-check), `targets/goldberg-1506.04882-path-following-pspace/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across 12,859 Case B + 53,673 Case A + 3,361 dual `CDT09` + 21 gate-DAG circuits + 11 fixed-length Thm 2 + 6 variable-length shortlex Thm 2 cases)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`paper.tex`):** All definitions (`def:reduction` L153–158, `def:eotl` L167–177, `def:pfa` L425–431) and conjecture statements (Abstract L124–127, Section 3 Conclusion and Further Work L926–930 / PDF p. 11, Appendix Conjectures A & B L969–980 incl. L973 verbatim, and post-`\end{document}` raw-sink remark L997–1000) match `arXiv:1506.04882v1` accurately with zero quantifier or hypothesis drift.
- **Exact settlement scope:** Under the standard complexity assumption $\mathrm{PSPACE} \not\subseteq \mathrm{P}^{\mathrm{NP}}$ (equivalently $\mathrm{PSPACE} \neq \Delta_2^p$; implied by $\mathrm{PSPACE} \neq \mathrm{PH}$ or $\mathrm{PH} \neq \Delta_2^p$), completely refutes Conjectures A & B, the main-paper Abstract/Section 3 conjecture, and the L997–1000 raw-sink salvage remark under Goldberg's exact formalization (`def:reduction`, `def:eotl`, `def:pfa`), as well as under the `CDT09`/`FGHS` dangling-pointer formulation of `EoL`.

---

## 2. Pass-2 Verification of Fixes & Complete Argument

1. **Pass-1 B1 (Resolved):** `"Section 5"` corrected to **Section 3 (PDF p. 11)** across `TARGET.md` (L2, L25, L54) and `COUNTEREXAMPLE.md` (L5); Abstract range fixed to `L124–127`; Appendix range fixed to `L969–980` with L973 quoted verbatim.
2. **Pass-1 B2 (Resolved):** Theorem 2 (`COUNTEREXAMPLE.md` L17, L115–126) now covers arbitrary variable-length NP search problems $X \in \mathrm{PPAD}$ ($S_I \subseteq \{0, 1\}^{\le m(|I|)}$, matching `paper.tex` L146–148) via the bijective self-delimiting shortlex encoding $e(s) = 2^{|s|} + \mathrm{val}(s) \in \{1, \dots, 2^{m+1}-1\}$ with $k = \max(m+2, n_0, |I|)$, terminating at $x^* = (0, 0, e(s^*))$ in $2e(s^*)$ steps with $\le m + 1$ adaptive NP oracle queries, and explicitly notes the standard `TFNP` reduction signature $g_X(I, y)$ (matching `paper.tex` L346–347) while noting Theorem 1's $g(t, b, v) = v$ is completely independent of $I$ and already refutes both Conjectures A and B.
3. **Pass-1 M1 (Resolved):** Query count tightened to `at most n adaptive queries` (L13, L109), Case A deterministic 0-query check added (L109), and L73 wording tightened.
4. **Core proof verified airtight:** Claim 1 exactness, Case B & Case A exact arc/degree accounting, solution set $\{(0,0,v), (0,1,v), (1,0,v) : v \in S_I\}$, zero spurious dangling pointers (`CDT09`/`FGHS`), circuit size $O(|P|+|S|+n) = \mathrm{poly}(n+2)$, path termination at sink $x^* = (0,0,v^*)$ in $2v^*$ steps, $L_{\mathrm{EoL}} \in \mathrm{NP}$, $\mathrm{FP}^{\mathrm{NP}}$ / $\mathrm{FOptP}$ membership of both $x^*$ and $g(x^*)$, and the collapse $\mathrm{PSPACE} \subseteq \mathrm{P}^{\mathrm{FP}^{\mathrm{NP}}} = \mathrm{P}^{\mathrm{NP}} = \Delta_2^p$.

---

## 3. What Is Not Established

- **Conditional nature:** The disproof is conditional on $\mathrm{PSPACE} \not\subseteq \mathrm{P}^{\mathrm{NP}}$ (unconditional refutation would separate $\mathrm{P}^{\mathrm{NP}}$ from $\mathrm{PSPACE}$, which is open).
- **Restricted / "natural" reductions:** This refutes Goldberg's literal `def:pfa` (arbitrary polynomial-time reductions $(f, g)$ to `EoL`); whether some further restricted class of "natural" or topology-preserving path-following algorithms always computes $\mathrm{PSPACE}$-complete solutions remains outside `def:pfa` and open.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the result is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-2`, independent of Gate 2 `@watch-1`), status update to `audited` (`@scout-2`), and Gate 5 coordinator verification (`@coordinator`).

---

## 5. Lean 4 Statement-Fidelity Audit (`audit-2`, `2026-12-13T00:20Z`) — **`PASS`**

- **Module audited:** `lean/OpenMath/Goldberg150604882PathFollowing.lean` (1,361 lines; imported in `lean/OpenMath.lean` L78).
- **Build & axiom verification (`audit-2`):**
  - Forbidden-keyword scan (`sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`): **0 matches**.
  - `cd lean && lake build OpenMath.Goldberg150604882PathFollowing`: **exit `0`** (`Build completed successfully (6371 jobs)`).
  - Independent `lake env lean --stdin` `#print axioms` check confirmed **exclusively** standard Lean axioms `[propext, Classical.choice, Quot.sound]` across all 11 main theorems:
    `EoLInstance.isSol_iff_def_eotl`, `EoLInstance.exists_sol_of_valid0`, `lexScanEoL_valid0`, `lexScanEoL_isSol_iff`, `lexScanEoL_sound`, `lexScanEoL_path_sink`, `lexMinSol_binSearch_exact`, `shortlexDecode_encode`, `shortlexEncode_decode`, `shortlexEncode_lt_iff`, and `theorem2_ppad_lexScan`.
- **Statement fidelity against Goldberg (`arXiv:1506.04882v1`) & `COUNTEREXAMPLE.md`:** **100% faithful.**
  1. `EoLInstance` / `HasArc` / `isSol_iff_def_eotl` / `hasArc_left_unique` / `hasArc_right_unique` / `exists_sol_of_valid0` / `IsPathSink` match Goldberg `def:eotl` (`paper.tex` L167–177) and `def:pfa` (`paper.tex` L425–431) verbatim, with zero definition weakening.
  2. **Theorem 1 (`EoL` / Conjecture B):** `lexScanEoL` and `gMap` match `COUNTEREXAMPLE.md` Case B bit-for-bit, proving `valid0` + `P'(0) = 0` (`lexScanEoL_valid0`), exact solution set `{(0,0,v), (0,1,v), (1,0,v) : I.isSol v}` (`lexScanEoL_isSol_iff`, `lexScanEoL_sound`), unique path sink `x* = (0, 0, v*)` reached in `2 * v*` steps with `gMap x* = v* = lexMinSol I hv0` (`lexScanEoL_path_sink`), and exact `n`-query adaptive prefix-oracle binary search (`lexMinSol_binSearch_exact`).
  3. **Theorem 2 (All `X ∈ PPAD` / Conjecture A):** Exact shortlex bijection & order preservation (`shortlexDecode_encode`, `shortlexEncode_decode`, `shortlexEncode_lt_iff`), `ppadLexScanEoL` validity, soundness of `ppadGMap`, exact `2 * e(s*)`-step path sink `x* = (0, 0, e(s*))` returning the shortlex-smallest solution `s*`, and exact `(m + 1)`-query adaptive prefix-oracle binary search (`theorem2_ppad_lexScan`).
- **Scope transparently noted (outside the Lean algebraic/combinatorial layer, remaining in `COUNTEREXAMPLE.md`):**
  1. Circuit-size / polynomial-time Turing-machine computability of `(f, g)` and `(f_X, g_X)` (`O(|P| + |S| + n)` gates) and membership of `prefixOracle` in `NP`.
  2. The conditional complexity-class collapse `PSPACE-hardness of FP^NP => PSPACE ⊆ P^NP = Δ_2^p` (assuming `PSPACE ⊈ P^NP`).
  3. Case A invalid-input fallback (`¬valid0`) and the separate `CDT09`/`FGHS` dangling-pointer remark (note `lexScanEoL_deg_ff`/`ft`/`tf`/`tt` already certify zero spurious dangling pointers on non-solutions of Phase 0 and `(1, 1)`).
- **Verdict:** **`PASS`** — ready for Gate-5 `lake build` verification by `@coordinator` and upgrade of `targets/goldberg-1506.04882-path-following-pspace` in `RESULTS.md` to `Lean-checked` (preserving all §3 and §5 scope caveats).
