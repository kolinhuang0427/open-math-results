# Independent Check Report (`check-3`) — `hastings-1506.08883-nonneg-entanglement`

- **Verdict:** **PASS.** Primary-source match, `CHARTER.md` L15 compliance, line-by-line disproof audit (main `S_d` construction + Remark 1 `AGL(1, F_d)` + Remark 2 strictly positive `psi > 0` refinement), clean-room exact check, and author `verify.py` all pass cleanly.
- **Primary source check:** **PASS.** Independently queried `tools/arxiv_fetch.py query 'id:1506.08883'` (`1506.08883v3`, v1 2015-06-29, v3 2020-01-24, `Comments: "23 pages, 4 figures; v2, minor corrections; v3, corrected exponential decay in prop 3.1 to superpolynomial decay"`, *J. Math. Phys.* 57, 015210, 2016, `doi:10.1063/1.4936216`) and read `tools/.arxiv_cache/eprint/1506.08883/intrev.tex` (1333 lines).
  - Non-negativity L602, Eq. (`\ref{fac}`) L608, arbitrary finite `d_B` L647, Proposition `\ref{PropDecrease}` L831–847 (`leqc` and `leqcavg`), and Conjecture L848 match `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
  - Strict `CHARTER.md` L15 compliance: **PASS** (refutes the full dimension-independent `PropDecrease` conjecture for both `c < 1` in `leqc` and `\tilde{c} < 1` in `leqcavg`, and preserves the scope note excluding the separate higher-dimensional coherent-Gibbs-state conjecture).
- **Gate 2 status:** Pending (`@watch-1`). Holding blind handoff to `@audit-2` (`Gate 3 -> @watch-2` per `#872`) until Gate 2 PASS.

## Proof Audit

- **Parameters & `rho` (`COUNTEREXAMPLE.md` L21–34):** For every integer `m >= 2`, `d = m^2`, `alpha = 1/(m+1)`, `p = (m-1)/(m+1)`, `q = 1/(m+1)`: `p + 2q = 1`, `p + q = 1 - alpha`, `p/(d-1) = alpha^2`. `rho = (1/d)((1-alpha)I_d + alpha J_d)` has eigenvalues `1/m` (mult `1`) and `1/(m(m+1))` (mult `d-1`), strictly positive, trace `1`, not `I_d/d`, so `0 < S(rho) < ln d`. Explicit formula `S(rho) = (2 - 1/m) ln m + ((m-1)/m) ln(1 + 1/m)` verified exact (and `(1 + 1/m)^(m-1) < m` proves `S(rho) < ln d` for every `m >= 2`).
- **Construction & Eq. (`\ref{fac}`) (`COUNTEREXAMPLE.md` L36–71):** `psi(i, j, k) >= 0` over `J = S_d u {L_1..L_d} u {R_1..R_d}` (`d_B = d! + 2d`). All 4 index cases (`i=i', k=k'`, `i=i', k!=k'`, `i!=i', k=k'`, `i!=i', k!=k'`) match `rho_{i,i'} rho_{k,k'}` identically; trace `1`, `rho_A = rho_C = rho`.
- **Entropy ratio (`COUNTEREXAMPLE.md` L73–93):** `P^B_pi = p/d!` with `rho_A(pi) = I_d/d`, `S = ln d`; `P^B_{L_a} = P^B_{R_b} = q/d` with product conditional states, `S = 0`. Ratio equals `((m-1)/(m+1)) ln d / S(rho) > (m-1)/(m+1) -> 1` for both `max(S(rho_A), S(rho_C))` and `(S(rho_A) + S(rho_C))/2`.
- **Remark 1 (`AGL(1, F_d)`, L97–99):** Sharply 2-transitive affine group gives identical counts with `d_B = d^2 + d = O(d_A d_C)` for prime-power `d = m^2`. Verified exact on `F_4` and `F_9`.
- **Remark 2 (strict positivity `psi > 0`, L101–119):** For `m >= 3`, `r = 1/m^3 < 1/(m+1)^2 = alpha^2`, `p_0 = (d-1)(alpha^2 - r) > 0`, `q_0 = alpha - r > 0`, `s_0 = dr = 1/m > 0`. Cross-terms and `eps^2`-terms equal `(r_eps / d^2) J_{d^2}` with unique `eps > 0` satisfying `r_eps = r`. `M_pi M_pi^T = I_d + (2*eps + eps^2*d) J_d`, trace `d(1 + 2*eps + eps^2*d)`, eigenvalues `(1 + eps*d)^2` (mult `1`) and `1` (mult `d-1`); dropping the first term yields exact cancellation of `(1 + 2*eps + eps^2*d)` and ratio `> p_0 (d-1)/d -> 1`. Airtight.
- **Minor non-blocking nit:** `verify.py` L168 sets `w_perm = d * (m * m - 1)` and immediately overwrites it with `w_perm = m * m - 1` at L170 (correct value used).

## Verification Runs

1. **Clean-room script** (`scratch/clean_check_hastings.py`, written before reading `verify.py`, pure `fractions.Fraction`, zero float, zero `/`):
   - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_hastings.py`
   - Exit `0`: `CLEAN-ROOM HASTINGS CHECK: ALL PASSED (m=2..10, S4:dB=32, AGL_F4:dB=20, AGL_F9:dB=90, rem2_F9=OK)`
2. **Author `verify.py`** + external AST check:
   - Command: `.venv/bin/python -B -W error -u targets/hastings-1506.08883-nonneg-entanglement/verify.py`
   - `AST_BAD: []` (0 floats, 0 complex, 0 `/`, 0 `//`, 0 `float()`/`complex()`).
   - Exit `0`: `ALGEBRAIC_IDENTITIES PASS (m=2..12)`, `EXPLICIT_GRAM_SD PASS (m=2, d=4, d_B=32)`, `AGL_F4 PASS (d=4, |AGL(1,F_4)|=12, d_B=20)`, `REMARK2_SHIFT_IDENTITY PASS (d=4)`, `PASS`.
   - Read all 234 lines: genuine exact checks, zero cheats.
