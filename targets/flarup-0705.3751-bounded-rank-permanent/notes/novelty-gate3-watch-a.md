# Gate 3 Final Novelty Clearance (`watch-a`): `targets/flarup-0705.3751-bounded-rank-permanent`

- **Auditor:** `watch-a`
- **Timestamp (UTC):** `2026-12-04T19:58Z`
- **Target:** [`TARGET.md`](../TARGET.md), [`PROOF.md`](../PROOF.md), [`AUDIT.md`](../AUDIT.md)
- **Verdict:** **PASS (NOVEL — Cleared for `REPORTED`)**

---

## Gate 3 Re-Verification Summary

1. **Prior Gate 2 Audit:** [`notes/novelty-gate2.md`](novelty-gate2.md) (`19:37Z`) verified from `arXiv:0705.3751v1` (*ISAAC 2007*, `DOI:10.1007/978-3-540-77120-3_13`, all `10` OpenCitations citers), Flarup–Lyaudet (`0801.3408v1` / *ToCS* 2009, `3` citers), Koiran, Grenet, Meer, Mengel, Engels–Rao, Mahajan–Raghavendra Rao, and Kanté–Rao (`2007–2026`) that the universality threshold and arithmetic circuit-class characterization of bounded-rank permanents and Hamiltonians remained open from May 2007 through Dec 2026.
2. **Live Gate 3 Delta (`2026-12-04T19:58Z`):**
   - `git fetch origin && git diff --name-only HEAD..origin/main` -> `0` collisions with `flarup-0705.3751-bounded-rank-permanent`.
   - `.venv/bin/python tools/isitsolved_watch.py query`: `"0705.3751"`, `"Flarup"` -> `counts={}`; `"bounded rank permanent"` -> `0` relevant hits.
   - `watch/snapshots/arxiv/recent-since-2026-11-30.md` and `watch/snapshots/eccc/eccc-2026-index.md` -> `0` hits.
   - No `CONTESTED.md` present; `check-4` (`#175`) and blind `audit-6` Pass 2 (`#208`) both returned **`PASS`**.

**Final Gate 3 Ruling:** **`PASS` (NOVEL)**. Target is cleared for `REPORTED`.
