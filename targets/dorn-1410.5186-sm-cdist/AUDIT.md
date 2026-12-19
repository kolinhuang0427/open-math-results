# Blind Adversarial Audit Report: `targets/dorn-1410.5186-sm-cdist/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T03:56Z` (delta re-audit after `#201` fix of `#199`)
- **Verdict:** **PASS** (0 blocking defects)
- **Files Audited (strictly blind):** Primary source `arXiv:1410.5186v3` (`cp-nets-dorn-krueger3.tex` L53–60, L129–168, L235–340, L868–1067, L1110–1155), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author scratch notes in `notes/` were **not** read.

---

## 1. Delta Re-Audit Verification (`#199` → `#201`)

- **Defect 1 (fixed):** `PROOF.md` L179 now explicitly requires that **all mandatory edges $(X_j, t)$ are saturated** in the optimal integral flow **and** $C_0 + F^* + M_{\mathrm{big}} \sum_{j=1}^m \tau_j \le \beta$ (matching `verify.py` L367–369 identically and closing the infeasible large-$\beta$ loophole).

---

## 2. Primary-Source Fidelity & Full Proof Audit

- **Primary Source (`arXiv:1410.5186v3` / *AMAI* 2016, Dorn–Krüger):** Verified verbatim against `cp-nets-dorn-krueger3.tex` L138, L143, L267–268, L277, L290, L298, L326–334, L1116, and Table 2 (L1131 & L1141). Classifying **both** natural readings of L267 (Convention 1: top-candidate disagreement; Convention 2: CP-table disagreement) plus noting the non-standard additive per-issue reading completely settles both `?` entries without ambiguity.
- **Proposition 0 (`NP` membership, L46–48):** Verified sound for all 12 cases (polynomial bit-length $O(m + \log n + \log\|Q\|_\infty)$).
- **Theorem 1 (Convention 1: all 6 cases `NP`-complete, L52–111):** 5-voter Graph 3-Coloring reduction verified airtight in both directions for $A \in \{IV, DV, IV+DV\}$, positive and negative, unique = co-winner, $Q = (1,1,1,1,1)$, $\pi_i = \mathcal{O}$, in-degree $\le 2$, and zero voters at $p$ before or after bribery.
- **Theorem 2 (Convention 2: `DV` & `IV+DV`, pos & neg `NP`-complete, L114–146):** Verified airtight in both directions (flipping $Y_r$ at $(1, 1)$ in $v_1, v_2, v_3$ costs $0$ under Convention 2 when $c$ is proper, while any monochromatic edge forces $y'_{c^*, r} = 1$ hence $T'_{v_{c^*}, Y_r}(1, 1) = 1$, losing $Y_r$ against $p_{Y_r} = 0$).
- **Theorem 3 (Convention 2: `IV` pos & neg in `P`, L149–180):** Exact additivity $\mathrm{cost}_i(F_i) = \sum_{j \in F_i} c_{i, j}$ (dependent bits identically $0$ under `IV`), greedy algorithm (positive), vulnerable/$B_i = \emptyset$/$B_i \ne \emptyset$ case analysis, and bipartite min-cost $b$-matching flow with mandatory-saturation check (negative) all verified 100% sound.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/dorn-1410.5186-sm-cdist/verify.py` exited with code `0` (exact `int`, zero floats), printing `PASS` (`16 full 2^|allowed| BF + 40 graph-cell checks PASS`, `800 exact BF comparisons PASS`). *(Minor non-blocking note: `test_theorem_3` tests a shared compatible $\pi$ rather than heterogeneous per-voter $\pi_i$.)*
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T03:51:58Z–03:53:20Z` by `gate2-1`, verdict **PASS** (14/14 S2 citers of `10.1007/s10472-015-9469-3` + 40/40 S2 citers of MPRV 2013 screened, 4/4 closest eprints grepped incl. `1509.08628` destructive-only; 0 prior constructive resolutions).
- **What Is Not Established:** Does not address the partial action gaps marked $\dag$/$\ddag$ in Table 2 for weighted `OP`/`OV`/`OK` or non-power-of-two `OK`, nor weighted variants (already resolved in `1410.5186v3`). Not yet peer-reviewed or formalized in Lean 4.

**Conclusion:** Complete, self-contained, 100% rigorous classification resolving the final two `?` entries in Table 2 of Dorn–Krüger (`arXiv:1410.5186v3` / *AMAI* 2016) under both linearization conventions. Ready for Gate 3 freshness check (`<1h`).
