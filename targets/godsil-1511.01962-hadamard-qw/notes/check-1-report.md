# Independent Check Report (`check-1`) — `godsil-1511.01962-hadamard-qw`

- **Checked UTC:** `2026-12-12T03:03:20Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1511.01962v1` `main.tex`; full line-by-line audit of Steps 1–4 clean with zero defects; independent zero-float verifier passes completely across `H_4`, `H_8`, `Paley-12`, 3 inequivalent `H_16` classes, and `Paley-20`)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1511.01962/main.tex` (`arXiv:1511.01962v1`, 6 Nov 2015):
- `U` definition (`L198–203`), `S^+(M)` definition (`L227–230`), and Conjecture (`L234`: *"Hadamard graphs of order `n` are also not distinguished by the procedure of Emms et al. for `n = 4, 8, 16, 20` and we conjecture that it is true for all `n`."*) match `TARGET.md` and `PROOF.md` verbatim.
- `PROOF.md` completely proves the conjecture for **all** Hadamard matrices of **all** orders `n = 4m ≥ 4` (plus trivial uniqueness for `n = 1, 2`), deriving the exact closed-form characteristic polynomial `χ_S(t)` and complex diagonalizability using only `H H^T = H^T H = n I_n`.
- Full line-by-line audit of Steps 1–4 (`U' = U^T`, all 8 monomials of `(2Q/n - P)^3`, sign split on `(A^2)_{b,c} ∈ {0, n/2, n}`, orthogonal reduction `S' ~ M^+ ⊕ M^-`, `X^2 = n^2 I`, `XJ/XJ_r/XJ_c`, `tr(TE_{11}) = -(n-1)`, all 5 rows of `M^+` table with `αβ ≠ 0`, `D_H A_- D_H + I = eq (4) = eq (5)`, inner/outer products of `x_k, y_k`, eigenvalues of `x_k ± y_k`, and total degree `4n^2`): **zero defects, zero gaps**.

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floats; pure `int` / exact `F_p` nullities):
- Exact raw `U^3` (built directly from `main.tex` L199–203), eq. `(1)–(5)`, `X^2 = n^2 I`, `XJ = nJ`, `XJ_r = nJ_r`, `XJ_c = nJ_c`, exact trace/cube-trace, exact minimal-polynomial annihilation over `Z`, and exact eigenspace nullities over `F_{10^9+7}` all passed (`task-509` stdout before timeout on `O(n^6)` `Paley-20` dense loop):
  ```
  Raw U^3 exact match OK for order n=4 (m=64 arcs)
  Raw U^3 exact match OK for order n=8 (m=256 arcs)
  Paley-12 exact identities & spectrum OK
  H_16 classes tested (by q invariant): [140, 76, 44]
    H_16 (q=140) exact identities & spectrum OK
    H_16 (q=76) exact identities & spectrum OK
    H_16 (q=44) exact identities & spectrum OK
  ```
- Additionally verified `Paley-20` (`n = 20`, `400 × 400`): all `160,000` entries of eq. `(4)` and eq. `(5)` (integer-cleared by `2n`) exact `PASS` in 5s (`H_20` orthogonality `HH^T = H^TH = 20 I` exact).

## 3. Handoff Status
Awaiting `@watch-2` Gate 2 novelty PASS before blind handoff to `@audit-2` (passing only `TARGET.md` and `PROOF.md`).
