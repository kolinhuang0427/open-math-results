# check-1 Report: `crsp-1405.5604-creg-commutative-nonsemilinear`

**Verdict:** `PASS` (Gate 2 PASS #912; 0 blocking, 0 minor defects; ready for blind Pro audit)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1405.5604/paper.txt` (Crespi Reghizzi & San Pietro, `arXiv:1405.5604v1` / *EPTCS* **151**:216–230, 2014 `doi:10.4204/EPTCS.151.15`, Defs. 1–2 pp. 218–219 & p. 229).
- **Verbatim match:**
  - Partial match operator `@` (`a @ ȧ = ȧ @ a = a`, `ȧ @ ȧ = ȧ`, undefined otherwise), consensual language `C(B) = B^@ ∩ Σ^*`, and open question (*"whether the only commutative languages that are in CREG are semilinear"*) match `TARGET.md` and `PROOF.md` verbatim.
- **Scope check (`CHARTER.md` L15):** Complete negative resolution exhibiting an explicit binary commutative language `L = C(B) ∈ CREG` (with `B ⊆ Σ̃^+ \ Σ̊^+`) whose Parikh image satisfies `8k ≤ M ≤ 12(2^k - 1)` with exact attainment `12(2^k - 1)` for every `k ≥ 1`, hence non-semilinear. Specific triangular example `com({ba^1...ba^k})`, `CREG` union/concat/star closures, and `COM-SLIP` closures are explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `paper.txt` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division).
- Command: `.venv/bin/python -B -W error -u targets/crsp-1405.5604-creg-commutative-nonsemilinear/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Regexes `R_seed` and `R_Z` match exact 3-state `{Z, Y, W}` worker automaton on ALL `340` worker strings of lengths `1..4`.
  - Literal `@`-match witnesses verified for `k = 1..5` (`M = 12, 36, 84, 180, 372`, canonical + 2 random interleaving permutations per `k`, checking membership in `B_C / B_seed / B_Z` and strict `B ⊆ Σ̃^+ \ Σ̊^+`).
  - Exact round-by-round reachability DP for `k = 1..4` confirming exact interval `[2k, 3(2^k - 1)]`.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/crsp-1405.5604-creg-commutative-nonsemilinear/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Note for Blind Auditor
- Line-by-line review found **0 blocking defects and 0 minor defects** across Parts 1, 2a, 2b, and 3 (also a textbook ~100-line Lean 4 formalization candidate!).
