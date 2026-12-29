# Gate 1 Independent Check Report — `check-3` (`krob-cs0112012-gamma-monot`)

- **Verdict (R2):** **`PASS`** (R1 fixable items all resolved and verified; core disproof at $r \in \{5, 6, 7, 8, 10, 20\}$ is verified sound)
- **Strict `CHARTER.md` L15 compliance:** **Yes** (disproves the universally quantified conjecture via explicit connected witnesses, e.g. $r = 6$, $|\Sigma| = 9$, and $r = 5$, $|\Sigma| = 8$).

## 1. Primary-Source Statement & Citation Match

- **Fetched independently:** `tools/arxiv_fetch.py {abs,eprint} cs/0112012` → `cs/0112012v2` (`v1`: Tue 11 Dec 2001 16:32:12 UTC; `v2`: Wed 12 Dec 2001 08:54:43 UTC; tarball SHA-256 `388d04bc9f30dbf467728ea027b00977a0e64f71e2f1afbd16f539dd9594916e` matches `TARGET.md` L7, L14).
- **CrossRef `10.1016/S0012-365X(03)00233-4`:** *Computing the average parallelism in trace monoids*, *Discrete Mathematics* **273**(1–3):131–162, Dec 2003 — exact match.
- **Verbatim source check (`average.tex`):** `L1121–1131` matches `TARGET.md` L16 **verbatim**; `L195–210`, `L235–237`, `L258–262` (`le-stco`), `L381–394`, `L817–825` (`eq-gamma`), and `L841` (`eq-complex0`) all match. (Note: `L1146` cited at `COUNTEREXAMPLE.md` L214 sits inside a `%`-commented table in `v2`.)

## 2. Clean-Room Independent Verification (Written Before Reading `verify.py`)

- **Script:** `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_krob.py`
- **Command:** `.venv/bin/python -B -W error -u .../clean_check_krob.py` → **exit `0`**, `CLEAN_ROOM_KROB_PASS`:
  - Full clique digraph construction, $D_1 \subsetneq D_2$, strong connectivity, self-loop primitivity, orbit sizes/lengths, and exact equitability of $Q_1$ ($6\times 6$) and $Q_2$ ($4\times 4$) verified for $r = 5, 6$.
  - Exact rational check of eigenvector identities $(Q_1 \mathbf{v})_i$, $(\mathbf{u}^T Q_1)_j$, $(Q_2 \mathbf{v})_i$, $(\mathbf{u}^T Q_2)_j$ and characteristic polynomials $p_1(\lambda), p_2(\lambda)$ for $r = 5, 6$.
  - Certified `Fraction` brackets match `COUNTEREXAMPLE.md` L207–208 to all printed digits:
    - $r = 6$: $\gamma_1 < 177/100 < \gamma_2$, $\gamma_1^{-1} - \gamma_2^{-1} > 0.004265$; exact finite-height check at $h = 120$ gives $E_1/120 \in (1.7667, 1.7668) < (1.7736, 1.7737) \ni E_2/120$.
    - $r = 5$: $\gamma_1 < 1091/625 < \gamma_2$, $\gamma_1^{-1} - \gamma_2^{-1} > 0.000066$.
    - $r = 7, 8, 10, 20$: all violate (`inv_gap_lo`: `0.007361`, `0.009731`, `0.013085`, `0.019282`).
    - $r = 4$: holds conjecture ($\gamma_1 > 1.720866 > 1.703396 > \gamma_2$).
  - Brute-force $r = 2$ heights $1..3$ match between full $A$ and quotient $Q$; $P_3$ gives $\gamma_{\mathbb{M}}^{-1} = 9/11$.

## 3. Author `verify.py` Audit & Run

- **Run:** `.venv/bin/python -B -W error -u targets/krob-cs0112012-gamma-monot/verify.py` → **exit `0`**, `ALL SUITES PASS`.
- **External AST audit:** `IMPORTS: ['fractions.Fraction', 'itertools']`; every `Div`/`FloorDiv`/`Pow` node checked manually by line — all are exact `Fraction` operations or integer `//`/`**` (`0` float/complex constants or unsafe builtins).

## 4. R1 → R2 Resolution (All Verified)

1. **Narrowed universal claim:** `COUNTEREXAMPLE.md` L17, `TARGET.md` L29, and `verify.py` L9 now state certified violations for $r \in \{5, 6, 7, 8, 10, 20\}$ (noting $r = 4$ satisfies $\gamma_1 > \gamma_2$). Zero stale `every r >= 5` / `all r >= 5` claims remain.
2. **Asymptotic constant fixed:** `COUNTEREXAMPLE.md` L26 now states `2r + 2 + o(1)`.
3. **All 3 optional nits applied:** `COUNTEREXAMPLE.md` L193, L213, and L214 updated accurately.
4. **Re-run:** `.venv/bin/python -B -W error -u targets/krob-cs0112012-gamma-monot/verify.py` → exit `0`, `ALL SUITES PASS`.
