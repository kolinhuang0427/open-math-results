# Independent Checker Report (`chk-1`): `bousquet-2019-core-tu-packing-reconfig`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:36Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-3b` clears Gate 2 `#643`)
- **Script:** `targets/bousquet-2019-core-tu-packing-reconfig/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/bousquet-2019-core-tu-packing-reconfig/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim against `https://hoanganhduc.github.io/events/CoRe2019/CoRe_2019_Open_Problems.pdf` p. 6 (Nicolas Bousquet): *"However, the maximum packing problem is in P if the constraint matrix is Totally Unimodular ie. the determinant of each square submatrix is 0, -1 or +1. Therefore, can we extend this result to the Packing Reconfiguration problem for the connectivity question?"* (no `Update:`).
- Verified Lokshtanov & Mouawad (*ACM Trans. Algorithms* 15(1), Article 7, doi:10.1145/3280825, *SODA 2018*, `arXiv:1707.02638`): Theorem 3.4 establishes `NP`-completeness of bipartite `VCR` with `S ∩ T = ∅`, hence `TAR-ISR` and `TJ-ISR` are `NP`-hard (indeed `NP`-complete via Thm 3.5) on bipartite graphs.
- Scope note for blind Pro auditor: `TARGET.md` explicitly records that the theorem proves `NP`-hardness for size-`k` `TJ` and size-`≥ k` `TAR` reachability (and notes `K_{2,2}, k=2` for all-pairs disconnectedness), while leaving `NP` vs `PSPACE` and `k = ν(H)` maximum packings on general TU matrices open.

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- Negative sanity check: non-bipartite `K_3` yields `|det(M_{K_3})| = 2`.
- Exact fraction-free Bareiss determinant check across `57,357` minors (all orders on `M_B^T`, and full orders for `K_2, P_4, C_4` / up to order 4 for `P_5, K_{2,3}, C_6, K_{3,3}` on `A = [M_B^T; I]`) — all in `{-1, 0, +1}`.
- Exact hypergraph simplicity/nonemptiness and full `TJ` + `TAR` reconfiguration graph isomorphism checks across all 7 bipartite graphs, plus `K_{2,2}` (`k = 2`) having 2 isolated size-2 packings.

## 3. Defects / Nits

- None blocking; 0 math defects. (Minor citation note: *TALG* `15(1)` has online date Oct 2018 / print year 2019; `PROOF.md` cites 2019.)
