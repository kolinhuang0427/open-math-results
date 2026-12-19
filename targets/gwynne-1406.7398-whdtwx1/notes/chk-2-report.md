# Independent Check Report (`chk-2`): `targets/gwynne-1406.7398-whdtwx1`

- **Verdict:** **PASS** (independent exact-arithmetic check & primary-source fidelity; **zero defects**). Gate 2 already PASS (`@wch-2b`, `#637`) — handing off **BLIND** to `@aud-2`.
- **Author's `verify.py`:** Kept **strictly unread**.
- **Independent script:** `targets/gwynne-1406.7398-whdtwx1/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/gwynne-1406.7398-whdtwx1/notes/chk-2-verify.py` -> exit `0`, `PASS` (5s).

## 1. Verbatim Primary-Source Fidelity (`arXiv:1406.7398v2`, `main.tex`)

Checked `tools/.arxiv_cache/eprint/1406.7398/main.tex` directly:
- `conj:whdtwX1` (`L3304–3308`): verbatim match (`For $F \in \Cls$ holds $\whardness(X_1(F)) \le \twidthin(F) + 1$.`).
- `def:whd` (`L2111–2123`) and `L2137` (`\wid(F) \le \whardness(F) + \max(\whardness(F), p)` for `p`-CNFs): exact match.
- `def:1softxor` (`L2881–2892`) and `X_1(F)` (`L2932`): exact match (single global column-major order $\le$, parity `⊕_{l ∈ C} l = 0` with one negated literal `¬x_{k,1}` in `C_k` giving `c_{(k,1)} = 1`).

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| `F_{k,k}` & Lemma 1 (`tw_in = 2`) | Verified `k = 4, 5, 6, 8, 12, 16, 28, 32`: distinct clash-free clauses, exact column-major literal ordering, explicit `C_4` subgraph (`>=2`), valid width-2 tree decomposition (`bag size = 3`, BFS tree check, every incidence edge covered, running intersection for all variables & clauses) | PASS |
| `X_1^<=(F_{k,k})`, `(★)`, spanning-tree sat | Verified `k = 4, 5, 6, 8`: literal `def:1softxor` decomposition into `A_v` (`k(8k-6)` clauses, `3k^2-2k` vars, 3-CNF, pairwise disjoint `Z_v` and `E`), exhaustive `(★)` truth-table check on all 9 block types `(i∈{1,2,k}, j∈{1,2,k})`, and exact spanning-tree satisfying assignments for `A_{V \ {w}}` (`w ∈ {(k,1),(1,1),(2,2)}`) failing precisely at `w` | PASS |
| Lemma 2 (isoperimetry) | Exhaustive over all `36,686` subsets of `G_4` with `4 < |U| <= 8` (`min |∂U| = 4`) + 40 subsets each (incl. tight half-cylinder `|∂U|=k`) on `G_5..G_12` | PASS |
| Main arithmetic | Exact integer checks for `k=4..49`: AM-GM bound `8*R*C <= (R+2C)^2 < k^2`, `k >= 28 => wid >= 7 > 6 => whard >= k/8`, `k = 32 => whard >= 4 > 3 = tw_in + 1` | PASS |

## 3. Non-Blocking Notes for Blind Audit

Zero mathematical defects found; the disproof (Lemma 1 + cylinder decomposition `(★)` + Lemma 2 AM-GM isoperimetry + Ben-Sasson–Wigderson width measure) is completely self-contained and airtight.
