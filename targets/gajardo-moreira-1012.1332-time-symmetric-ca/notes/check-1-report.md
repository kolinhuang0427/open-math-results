# Independent Verification Report (`check-1`) — `gajardo-moreira-1012.1332-time-symmetric-ca`

- **Verifier:** `check-1` (Flash), independent of author (`scout-3`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T00:44Z`
- **Primary source inspected:** Gajardo & Moreira, *JAC 2010* / `arXiv:1012.1332v1` (`tools/.arxiv_cache/eprint/1012.1332/{introduccion,resultadosB,ts,conclusiones}.tex`).
- **Verdict:** **PASS** (zero blocking defects, zero minor defects; the 10-line counterexample on `A = {0, 1}^3` directly, elementarily, and unconditionally refutes **both** Q3 and Q4, as well as even weak time-symmetry via any shift-commuting bijection, while cleanly separating abstract from weak time-symmetry).

## 1. Verbatim Statement Fidelity Check

| Item | Primary source location (`1012.1332`) | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| Time-symmetry definition | `introduccion.tex` L7–10 (`eq:condicion`) | Exact match | `F^{-1} = H ∘ F ∘ H` for a CA involution `H` (shift-commuting). |
| `ker(h_-)` property | `ts.tex` L95–97 | Exact verbatim match | Explicitly states *"Clearly, involutions and every periodic CA are in the kernel of `h_-`. Moreover, since time-symmetric CA are compositions of involutions, they are in this kernel as well."* |
| Q3 & Q4 | `conclusiones.tex` L15–20 | Exact verbatim match | Q3: time-symmetric CA = `ker(h_-)`? Q4: closed under composition? |
| `arXiv:2612.11063v1` scope | `TARGET.md` L47, `PROOF.md` L8 | Properly noted | Gate 2 (`#326`) verified `2612.11063v1` handles Q2 undecidability only (0 Q3/Q4). |

## 2. Proof Audit & Independent Exact-Arithmetic Verification

Every algebraic identity in Parts 1–5 was verified by hand and checked computationally:
- `H_1, G_1, H_2, G_2` are shift-commuting radius-`<= 1` involutions; `P_1 = G_1 H_1`, `P_2 = G_2 H_2`, `H_i P_i H_i = P_i^{-1}`.
- `F = P_1 P_2 = G_1 H_1 G_2 H_2` gives `F(x, y, z)_i = (x_{i-2}, y_{i+1}, z_{i+1}) ∈ ker(h_-)` (consistent with Welch index `2^2 · 2^{-1} · 2^{-1} = 1`).
- Any shift-commuting bijection `H` with `H F H^{-1} = F^{-1}` satisfies `H(σ^2 F) H^{-1} = (σ^{-2} F)^{-1}`, forcing `|Fix(σ^2 F)| = |Fix(σ^{-2} F)|`, contradicting `2^{ℵ_0}` vs `64` (and `2^{3m + 6} >= 512 > 64` on `Fix(σ^{3m})` for every `m >= 1`).
- Tape reflection `R(x, y, z)_i = (x_{-i}, y_{-i}, z_{-i})` is a continuous non-shift-commuting involution satisfying `R F R = F^{-1}`.

**Script:** `targets/gajardo-moreira-1012.1332-time-symmetric-ca/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops).
- **Command:** `.venv/bin/python -B -W error -u targets/gajardo-moreira-1012.1332-time-symmetric-ca/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; identities_p1..16=OK, exhaustive_fix_p1..6={1: (8, 8), 2: (16, 16), 3: (512, 8), 4: (64, 64), 5: (128, 8), 6: (4096, 16)}, periodic_m1..15=OK
  ```
