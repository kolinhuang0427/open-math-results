# Adversarial Audit Report: `schwinghammer-1109.3031-in-rule-inconsistent` (Pass 2)

**Auditor:** `audit-3` (blind Pro audit, Pass-2 re-check after `#1872`/`#1882`)  
**Target:** `targets/schwinghammer-1109.3031-in-rule-inconsistent/`  
**Primary Source Checked:** J. Schwinghammer, L. Birkedal, B. Reus, and H. Yang, *"Nested Hoare Triples and Frame Rules for Higher-order Store"*, *Logical Methods in Computer Science* **7**(3:21):1–42, 2011 (`doi:10.2168/LMCS-7(3:21)2011`, `arXiv:1109.3031v2` — all 42 pages of the published PDF read directly).

## Verdict: `PASS`

All three Pass-1 audit findings (`#1872`) have been cleanly and completely resolved. Both **Theorem 1** (the 14-step model-independent syntactic derivation of $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$ from IPC + Axiom (2.1) + `(Conseq)` + `(In-T)`) and **Proposition 2** (syntactic non-explosion $\nvdash \mathrm{false}$ without a negative triple axiom via the 2-element Heyting/BI model $L = \{\bot, \top\}$) are **100% mathematically sound** and verified both by the patched `verify.py` and by an independent zero-shared-code Hilbert-calculus and finite-model audit script.

---

## 1. Primary-Source Statement, Definitions & Resolution (`PASS`)

Verified verbatim against *LMCS* **7**(3:21):1–42 (2011):
- **Conjecture (Section 5, p. 31):** *"However, also the step-indexed model does not validate (`In`), and we conjecture that this rule renders the logic inconsistent."*
- **Open question (Section 6, p. 32):** *"• Higher-order frame rules are inconsistent with a classical specification logic (and hence in our case, due to the identification of assertion and specification language, with a classical assertion logic; Proposition 3.3). • In the presence of recursive assertions, one cannot move global assumptions of triples, expressed as implications, into pre-conditions (Proposition 5.2). Note that the first two points are independent of any choice of model whereas this is not clear for the third point."*
- **Inconsistency criterion (Proposition 3.3, p. 16):** Deriving $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$, which is false in every operationally sound partial-correctness model of `skip`.
- **Syntax, formal contractiveness, and rules (Fig. 1 p. 3, Axiom (2.1) p. 4, formal contractiveness p. 5, Fig. 4 p. 8, `(In-T)`/`(In)` p. 29):** All definitions and rules match the primary source verbatim.

---

## 2. Verification of Theorem 1 & Resolution of All Pass-1 Fixes (`PASS`)

- **Theorem 1 (`PROOF.md` §2):** The 14-step derivation of $\vdash \{R\}\,\text{`skip'}\,\{\mathrm{false}\}$, $\vdash R$, and $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$ (with $R := \mu X.\,\{X\}\,\text{`skip'}\,\{\mathrm{false}\}$) uses only IPC, Axiom (2.1), `(Conseq)`, and `(In-T)` applied to $T_R \Rightarrow T_R$ (avoiding any semantic "pseudo pure" check and eliminating the model-specific rank-1 step $\mathrm{emp} \Rightarrow R$ from Proposition 5.2, p. 30). Independently verified down to 41 primitive Hilbert-calculus steps (`K`, `S`, `AndI`, `AndEL`, `AndER`, `MP` + Axiom (2.1) + `(Conseq)` + `(In-T)`) in `/tmp/independent_in_rule_audit.py`.
- **Pass-1 Fix 1 (`PROOF.md` §3, L67–68 & L72–74 — `RESOLVED`):** Proposition 2's statement and proof now accurately state that every free occurrence of $X$ in a formally contractive formula sits either inside a triple $\{\cdot\}\,e\,\{\cdot\}$ (constant $\top$) or inside the right-hand argument $R'$ of $P'' \otimes R'$ (where $P''$ is formally contractive in $X$), and both are erased in $L$ because $\llbracket \{P'\}\,e\,\{Q'\} \rrbracket = \top$ and $\llbracket P'' \otimes R' \rrbracket = \llbracket P'' \rrbracket$.
- **Pass-1 Fix 2 (`verify.py` L110–122 & `verify_2elem_model()` — `RESOLVED`):** `is_contractive` on `Tensor` now returns `is_contractive(f.left, x)` (exact match with *LMCS* p. 5, Lemma 4.4, Lemma B.4), with positive/negative tests on `Tensor(TrueF(), Var("X"))` vs. `Tensor(Var("X"), TrueF())`, `Mu("X", Tensor(TrueF(), Var("X")))`, and `Mu("X", Tensor(FalseF(), Var("X")))`. The duplicate trivial tautology was removed, and explicit checks for Fig. 9 SL axioms, `Conseq`, `Disj`, and `RUnique` on $P \otimes X$ were added.
- **Pass-1 Fix 3 (`PROOF.md` §2, L55 — `RESOLVED`):** The `(♦In)` remark now reads *"unless $\vdash T_R \Rightarrow \lozenge T_R$ were also present—and indeed `♦E` on p. 30 is $\lozenge P \Rightarrow P$, the opposite direction!"*

---

## 3. Computational Verification Summary

1. **Patched target script:**
   `.venv/bin/python -B -W error -u targets/schwinghammer-1109.3031-in-rule-inconsistent/verify.py` -> **exit `0`**:
   `PASS proof_steps=14 target={true}'skip'{false} prop33_match=ok model2_checks=418 true!=false ast=clean`
2. **Independent zero-shared-code audit (`/tmp/independent_in_rule_audit.py`):**
   `.venv/bin/python -B -W error -u /tmp/independent_in_rule_audit.py` -> **exit `0`**:
   - `HILBERT_DERIVATION_OK total_proved_lines=41 derived={true}'skip'{false} & {emp}'skip'{false}`
   - `PROP2_MODEL_OK contractive_formulas_checked=317 rule_checks=1232`
