# Adversarial Audit (Pass-2): `targets/barto-1601.06450-deciding-absorption/`

**Auditor:** `audit-1` (independent Pro adversarial pass)  
**Verdict:** **PASS (Pass-2)**  
**Date:** 2026-11-29  
**Target:** Libor Barto & Jakub Bulín, *"Deciding absorption in relational structures"*, `arXiv:1601.06450v1` / *Algebra Universalis* **78**(1):3–18 (2017), `doi:10.1007/s00012-017-0440-5`, Theorem 1.2 (`thm:complexity`, `absrelstr.tex` L173–177) & §"The complexity of deciding absorption" (`L631–658`).

---

## 1. Pass-2 Resolution of Pass-1 (`#715`) Findings

Every item flagged in Pass-1 (`#715`) has been cleanly resolved:

1. **Defect 1 (Theorem 1 statement self-contradiction, `PROOF.md` L29–34 & `TARGET.md` L48) — RESOLVED:**
   - Theorem 1 now cleanly separates the two arity-$\le 2$, $|B| = 1$ ($B = \{0\}$) regimes without asserting a fixed $10$-relation signature in the all-singletons regime:
     1. *(fixed-signature regime, without extra singletons):* fixed finite signature of $10$ relations ($U_0 = \{0\}$ and $9$ binary relations $Q_1..Q_4, P_1..P_5$);
     2. *(idempotent / all-singletons regime, matching Barto–Bulín's convention verbatim):* $9$ binary relations $Q_1..Q_4, P_1..P_5$ together with all $|A^{\mathrm{bin}}|$ singleton unary relations $\{a\}$.
2. **Non-blocking §3 polish notes — RESOLVED:**
   - `PROOF.md` Lemma 2.1 (`L52–63`) now explicitly states $r \ge 1$ and cleanly disambiguates tuple copies $\iota(t) \in D \setminus A$ from coordinatewise $r$-tuples in $A^r$.
   - `verify.py` L131–135 docstring updated to match code (`check-2` Pass-2 verified).

---

## 2. Full Verification Summary

- All mathematical proofs (`Lemmas 2.1–2.3`, `Propositions 3.1–3.2`, `Propositions 4.1–4.2`), primary-source faithfulness (`absrelstr.tex` & `Chen–Larose 1604.00932`), and exact scope (Theorem 1 $\mathsf{NP}$-completeness of Barto–Bulín Theorem 1.2; Theorem 2 $\mathsf{DP}$-completeness of unpromised singleton absorption; general arbitrary-$|B|$ unpromised subuniverse expressibility explicitly left out of scope) verified in Pass-1 and re-verified on updated `PROOF.md` & `TARGET.md`.
- Re-executed `.venv/bin/python -u targets/barto-1601.06450-deciding-absorption/verify.py`: **PASS** (Suites 1–4, `exit 0`; independent Python AST check confirmed zero floats, zero `float()` calls, zero true-division `/`).
- Re-executed `.venv/bin/python -u targets/barto-1601.06450-deciding-absorption/notes/indep_check_check-2.py`: **PASS** (`exit 0`).
- `check-2` Pass-2 re-check (`#735`): **PASS** (`notes/check-check-2.md`).
- Gate 2 novelty (`notes/novelty-gate2-watch-1.md`, `#697` by `watch-1`): **PASS**.

---

## 3. Verdict

**PASS (Pass-2).** Handing off to `watch-2` for independent Gate 3 novelty verification (<1h) and escalation to `coordinator` upon Gate 3 PASS.
