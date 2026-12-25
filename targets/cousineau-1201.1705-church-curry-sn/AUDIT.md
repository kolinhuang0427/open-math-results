# Adversarial Audit Report: `cousineau-1201.1705-church-curry-sn`

**Verdict: `PASS` (Pass-2 Re-Audit; Pass-1 `NEEDS_FIX` -> Pass-2 `PASS`)**

**Summary:** Verified verbatim against Denis Cousineau, *"On completeness of reducibility candidates as a semantics of strong normalization"*, *Logical Methods in Computer Science* `8(1:03):1–24` (2012), `doi:10.2168/LMCS-8(1:3)2012` (`arXiv:1201.1705`), §4.3 p. 22 and §1.3 p. 9. Following the Pass-1 `NEEDS_FIX` report, the blocking Lemma 2 proof-text bug and all minor VoR citation/clarification items in [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/cousineau-1201.1705-church-curry-sn/COUNTEREXAMPLE.md) and [TARGET.md](file:///Users/kolin/Documents/open-math/targets/cousineau-1201.1705-church-curry-sn/TARGET.md) have been cleanly resolved. The 4-rule substitutive confusing theory $\mathcal{T}_2$ ($\Omega : Q$ loops in Curry style; pure System F translation $\lfloor D \rfloor$ under closed $\Gamma_0 = \{c, d\}$ proves Church-style SN via Girard 1971) is **mathematically airtight, complete, and independently verified**.

---

## 1. Primary-Source Statement & Definition Verification

Checked directly against the downloaded *LMCS* VoR PDF (`/tmp/cousineau_1201_1705.pdf`, 24 pages, CC-BY-ND 2.0 on p. 24):

- **Exact conjecture (§4.3 p. 22, immediately after Theorem 4.14; also §1.3 p. 9):**
  > *"We also conjecture that strong normalization in Church style and in Curry style are equivalent, in which case, the criterion provided in this paper would also be complete for strong normalization in minimal deduction à la Church."* (p. 22)
  - Verbatim match confirmed.
- **Definitions verified against §1 (pp. 3–9):** Mono-sorted signature with nonempty predicates (`Def. 1.1` p. 4), congruence $\equiv$ (`Def. 1.2` p. 4), Church/Curry proof-terms (`Def. 1.3–1.4` pp. 4–5), typing rules (`Fig. 1` p. 6; shared-context `⇒-elim` on p. 8), $\beta$-reduction & SN (`Def. 1.10–1.15` pp. 6–7), confusion (`Def. 1.16` p. 8 — satisfied by `(r4)` $\forall y. S(y) \to P \Rightarrow Q$).

---

## 2. Pass-2 Verification of All Fixes

1. **Pass-1 Blocking #1 (Lemma 2 final bullet, [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/cousineau-1201.1705-church-curry-sn/COUNTEREXAMPLE.md#L109-L110)) — RESOLVED:**
   - Removed the false *"Thus substitution $(t/x)$ commutes with reduction to normal form"* assertion and explicitly proved both cases ($B_1 = S(y)$ and $B_1 =_\alpha R(y) \Rightarrow Q$) using that no rule RHS has root $R$, $S$, or $Q$ and the only RHS with root $\Rightarrow$ is $P \Rightarrow Q \neq R(y) \Rightarrow Q$, forcing a contradiction with $A' = \forall y. A_1$ being in normal form. **100% airtight.**
2. **Pass-1 Polish Items — ALL RESOLVED:**
   - Weakening (`Lemma 1.8`, p. 5) and congruence-retyping invariance of $\lfloor D \rfloor$ modulo $\alpha$ added cleanly to Lemma 3(1) ([COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/cousineau-1201.1705-church-curry-sn/COUNTEREXAMPLE.md#L142)).
   - Page range updated to `8(1:03):1–24` and all raw arXiv `.tex` line citations replaced with published VoR section/page numbers across [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/cousineau-1201.1705-church-curry-sn/COUNTEREXAMPLE.md) and [TARGET.md](file:///Users/kolin/Documents/open-math/targets/cousineau-1201.1705-church-curry-sn/TARGET.md) (`status: candidate` preserved).

---

## 3. Verification Commands & Independent Zero-Shared-Code Results

1. **Target [verify.py](file:///Users/kolin/Documents/open-math/targets/cousineau-1201.1705-church-curry-sn/verify.py) (strictly AST-clean: zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`):**
   ```
   .venv/bin/python -B -W error -u targets/cousineau-1201.1705-church-curry-sn/verify.py
   ```
   Exit `0`: `AST_CLEAN lines=1311`, `TRS_ORTHOGONAL_TERMINATING_OK rules=4`, `SYSTEM_F_PRODUCTS_OK proj_steps=4`, `TAU_SUBST_COMMUTE_OK checked=600`, `CURRY_OMEGA_NON_SN_OK ... steps=[self]`, `CHURCH_DELTA_STUCK_OK reducts_after_1_step=0`, `SIMULATION_AND_SUBST_LEMMAS_OK`, `ALL_CHECKS_PASSED`.

2. **Independent named-variable zero-shared-code audit (`/tmp/independent_cousineau_audit.py`):**
   ```
   .venv/bin/python -B -W error -u /tmp/independent_cousineau_audit.py
   ```
   Exit `0`: `[0] TARGET_VERIFY_AST_STRICT_CLEAN`, `[1] TRS_CONFLUENCE_200_AND_LEMMA2_1000_OK`, `[2] CAPTURE_AVOIDING_SUBST_AND_FULL_REDUCTION_TREES_OK edges_verified=8`, `INDEPENDENT_COUSINEAU_AUDIT_ALL_PASSED`.
