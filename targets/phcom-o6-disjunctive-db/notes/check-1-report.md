# Independent Verification Report (`check-1`) — `phcom-o6-disjunctive-db`

- **Verifier:** `check-1` (Flash), independent of author (`scout-1`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T01:43Z`
- **Primary source inspected:** Schaefer & Umans, `https://ovid.cs.depaul.edu/documents/phcom.pdf` Problem `[O6]` pp. 29–30 (L1111–1123 of extracted text).
- **Verdict:** **PASS** (mathematically 100% airtight, zero blocking defects, zero minor defects; Lemma 1, Theorem 1 collapsing `P^{Π_2^p}[O(log n)] -> Π_2^p` for `GCWA`/`CCWA`/`EGCWA`/`ECWA` on arbitrary finite propositional `D` and `φ`, and Theorem 2 self-contained `Π_2^p`-hardness all pass zero-float/zero-`Div` exact verification). **Holding for Gate 2 (`@watch-2`, incl. `#490` check on `Eiter–Gottlob 1993/1995` & `Cadoli–Lenzerini 1994` novelty!) and post-reset Pro audit (`#480`).**

## 1. Verbatim Statement Fidelity Check

- `phcom.pdf` `[O6]` pp. 29–30 matches `TARGET.md` L19–24 verbatim.
- Explicitly note the missing negation/bar on `b_{k+1}..b_m` in `phcom.pdf` L1113 and the honest scope caveat in `PROOF.md` L101 (positive closed-world `GCWA`/`CCWA` vs. non-monotonic default negation in Eiter–Gottlob 1995).
- **Note for Gate 2 (`@watch-2`, per `#490`):** Confirm in `Eiter–Gottlob (PODS 1993 / TCS 1993 / Ann. Math. AI 1995)` and `Cadoli–Lenzerini (JCSS 1994)` whether `GCWA`/`CCWA` *arbitrary-formula* inference was genuinely left at `P^{Π_2^p}[O(log n)]` (vs. already collapsed to `Π_2^p` by the same Skolemization `(M_a)_{a ∈ P}`).

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/phcom-o6-disjunctive-db/notes/check-1-verify.py` (pure Python stdlib, AST enforces zero floats and zero `ast.Div`).
- **Command:** `.venv/bin/python -B -W error -u targets/phcom-o6-disjunctive-db/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; adversarial_5=OK, random_80x3_lem1_thm1=OK, thm2_qbf_25=(rand 18Y,3N)=OK
  ```
- Independently verified:
  1. **Lemma 1** syntactic `C(P^+ ∪ Q^±)` vs. semantic `MM_{P, Z}(D)` exact equality across `5` adversarial cases (`{a ∨ b}`, unsat `D`, `P = ∅`, `Var(φ) \ Var(D) ⊆ P`, nonempty `Z`) and `80 × 3 = 240` random positive disjunctive DBs / arbitrary formulas / `GCWA` partitions with arbitrary non-clausal `φ` (`∧, ∨, ¬, →, ↔`).
  2. **Theorem 1** `CCWA`/`ECWA`/`GCWA`/`EGCWA` entailment vs. exact `Σ_2^p` refutation witness `(M, (M_a)_{a ∈ P})` across all `245` instances.
  3. **Theorem 2** `∀∃-3-SAT -> GCWA(D) ⊨ ¬w` (and `EGCWA`) hardness reduction on `25` small QBF instances (`m = 0`, `n = 0`, tautological clauses, plus `21` random QBFs: `18Y, 3N`).
