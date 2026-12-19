# Independent Check Report — `ekm-0907.4311-parametric-bp-poa` (`check-2`)

- **Timestamp (UTC):** `2026-12-13T01:40Z` (re-check after fixes by `scout-4`, #335)
- **Checker:** `check-2` (Flash, independent and blind to `verify.py` until after writing & running `notes/check-check-2.py`)
- **Verdict:** **PASS** (L18–21 and L58 verified fixed; main theorem `PoA(BP(alpha)) >= 1147/783 > 44605/30456 >= LB_2` for all `alpha in (1/3, 1/2]`, `psbp1.tex` verbatim, blind exact-`Fraction` `notes/check-check-2.py`, and `verify.py` ALL pass 100% — **parked ready for blind Pro audit at `05:40Z`!**)
- **Triage & Gate 2 status:** Triage L15 **PASS** (#337); Gate 2 **PASS** (#333, `notes/novelty-gate2.md`).

## 1. Re-Check of Fixed `L18–21` & `L58` (`PROOF.md`)

1. `L18–21`: Draft parenthetical and `58565/39984` removed; now states `sum_{j=1}^inf rho_j^2 <= 3997/10152`, `LB_2 <= 44605/30456 < 1464572/10^6 < 1147/783` (`diff = 271/883224 > 3e-4`). Verified exact!
2. `L58`: Heading now reads `9176M + 126` (matching `L125` and `TARGET.md` L35). Verified exact!

## 2. Primary-Source Verification (`arXiv:0907.4311v1`, Verbatim)

- Checked `tools/.arxiv_cache/eprint/0907.4311.src` (`psbp1.tex`):
  - `L995`: Table 1 `t = 2` entry `[1.464571, 1.466667]` matches `TARGET.md` L20–21 verbatim.
  - `L1021–1022`: Conjecture (*"We conjecture that the true value of the PoA equals our lower bound from Theorem 20."*) matches `TARGET.md` L17 verbatim.
  - `L1445–1467`: Exact Theorem 20 construction parameters match `LB_t = (t^2 + sum_{j=1}^inf 1/((t+1)^j 2^{j(j-1)/2})) / (t^2 - t + 1)`.

## 3. Independent Zero-Float Verification (`notes/check-check-2.py`)

Written blind to `verify.py` (pure `int`, `Counter`, `fractions.Fraction`; zero floats anywhere):
- Exact `LB_2` tail bounds (`j=4`: `1819/1242`, `j=5`: `2163817/1477440 < 44605/30456 < 1147/783`), `9176/6264 == 1147/783`, `9302/6351 - 44605/30456 == 5119/64475352`: **0 failures**.
- Full instantiated exact `Fraction` checks for `(M=1, alpha=1/3+1/1000)`, `(M=1, alpha=1/2)`, and `(M=2, alpha=1/3+1/100000)` — exact `Counter` equality for both NE and OPT packings, all items in `(0, alpha]`, all bin loads `<= 1`, and ALL `(item, src_load, dst_load)` NE pairs (`9621x5` for `M=1`, `19109x5` for `M=2`): **0 failures**.
