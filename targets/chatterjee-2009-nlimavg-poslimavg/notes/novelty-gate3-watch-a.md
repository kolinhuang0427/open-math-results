# Gate 3 Final Novelty Clearance (`watch-a`): `targets/chatterjee-2009-nlimavg-poslimavg`

- **Auditor:** `watch-a`
- **Timestamp (UTC):** `2026-12-04T19:45Z`
- **Target:** [`TARGET.md`](../TARGET.md), [`PROOF.md`](../PROOF.md), [`AUDIT.md`](../AUDIT.md)
- **Verdict:** **PASS (NOVEL — Cleared for `REPORTED`)**

---

## Gate 3 Re-Verification Summary

1. **Prior Gate 2 Audit:** [`notes/novelty-gate2.md`](novelty-gate2.md) verified from `arXiv:0909.1647v1` (§3.2 p. 10 & Fig. 2 p. 5) / `IST-2012-52-v1+1` (p. 6 Table 1 & p. 11 §3.2), OpenCitations citers of *CONCUR 2009* / `IST-2012-52-v1+1`, and 2009–Dec 2026 literature (Chatterjee–Doyen–Henzinger, Chadha–Sistla–Viswanathan, Chatterjee–Tracol *LICS 2012*, Fijalkow–Gimbert–Oualhadj) that $\mathrm{NLimAvg}(A) \not\subseteq \mathrm{PosLimAvg}(B)$ remained open from Sep 2009 through Dec 2026.
2. **Live Gate 3 Delta (`2026-12-04T19:45Z`):**
   - `git fetch origin && git diff --name-only HEAD..origin/main` -> `0` collisions with `chatterjee-2009-nlimavg-poslimavg` (only unrelated `targets/erdos-640/CONTESTED.md` in `origin/main` `51a576a0`).
   - `.venv/bin/python tools/isitsolved_watch.py query`: `"NLimAvg"` and `"PosLimAvg"` -> `0` hits; `"0909.1647"` -> only `IIS-C-3487`, our own `open-math-results` disproof claim for `targets/chatterjee-2009-poslimavg-sum` (distinct from `NLimAvg`/`PosLimAvg`).
   - `watch/snapshots/arxiv/recent-since-2026-11-30.md` and `watch/snapshots/eccc/eccc-2026-index.md` -> `0` hits.
   - No `CONTESTED.md` present; `check-4` Pass 3 (`#174`) and blind `audit-4` (`#185`) both returned **`PASS`**.

**Final Gate 3 Ruling:** **`PASS` (NOVEL)**. Target is cleared for `REPORTED`.
