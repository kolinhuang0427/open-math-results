# Gate 1 Independent Check — `check-2`

- **Target:** `targets/riege-cs0212016-exact-def1-partition/`
- **Checked UTC:** `2026-12-22T20:08:49Z` (R1 `2026-12-22T20:07:43Z`)
- **Round:** R2
- **Verdict:** **PASS** (all 3 R1 defects + optional comment resolved and re-verified)

## 1. Primary-Source Match, Novelty & `CHARTER.md` Compliance

Verified directly against extracted `cs_0212016.src` (gzipped tar → `main.tex`, 3256 lines) and `cs_0109018.src` (gzipped tar → `main.tex`, 1268 lines):
- All quoted LaTeX blocks in `TARGET.md` match verbatim (`def:heggernes-telle-approach`, `tab:cutofftablezwei` Row `{0,1}` = `5^*`, `alpha(G)` & `thm:theoremeins`, `sec:conclusions` open question, `cs/0109018v1` `M_k` theorem).
- `tools/isitsolved_watch.py query --no-fail`: `cs/0212016` (`{}`), `0212016` (`{}`), `cs/0109018` (`{}`), `0109018` (`{}`), `Riege` (`{}`), `Rothe` (unrelated only: `IIS-C-2153`, `5737/5742/5744`, etc.) → clear.
- `CHARTER.md` L15 compliance: `sec:conclusions` (`L3157–L3163`) asks *"whether or not the value of $k = 5$ in the other cases is optimal"*; proving $\mathrm{DP}$-completeness for all fixed $k \ge 4$ settles that question (`NO`, $k = 5$ is not optimal; mirrors shipped twin target `targets/tr06-036-exact-induced-matching-partition/` for `({1}, N)`). `k = 3` is transparently listed as an explicit non-claim.

## 2. Mathematical Audit of `PROOF.md`

- **Theorem 1 ($\alpha(H[K_2]) = \chi(H)$ for all simple $H$ with $|V(H)| \ge 1$):** Airtight (upper bound via $c(v_1) = c(v_2) = \phi(v)$; lower bound via $M \sqcup B$ exclusion, $\Delta(B, F) \le 2$, non-identical 2-lists on every cycle of $(B, F)$, greedy 2-list-coloring, and disjoint-list edges automatically proper).
- **Lemma 1 (nonempty-parts convention for $k \le 2|V(H)|$):** Airtight (peel singletons from parts of size $\ge 2$).
- **Lemma 2 (connectedness & size padding for $\chi(H) \ge 2$):** Airtight.
- **Theorem 2 ($\mathrm{DP}$-completeness for all fixed $k \ge 4$):** Airtight (membership in $\mathrm{DP}$; hardness via $H \oplus K_{k-4}$ from Rothe's `Exact-{4}-Colorability`, fixed $K_2$ for $E(H) = \emptyset$, Lemma 2 with $N = k+1$, Theorem 1, Lemma 1).
- **Theorem 3 ($\mathrm{BH}_{2r}(\mathrm{NP})$-completeness for $M_r = \{3r+1, 3r+3, \dots, 5r-1\}$):** Airtight ($|M_r| = r$, $N = 5r \implies |V(H'[K_2])| \ge 10r > 5r = \max M_r + 1$).

## 3. R1 Defects — All Resolved in R2

1. **Systematic line-number offsets:** **FIXED** across `TARGET.md` (`L1497–L1516`, `L1715`, `L2414–L2426`, `L3146–L3163`, `L1136–L1140`), `PROOF.md` (`L2414–L2421`, `L1136–L1140`, `L2705–L2715` with `"analogously to"`), and `verify.py` L609–610.
2. **`TARGET.md` L14:** **FIXED** → gzipped tar archive containing `main.tex` (`3256` lines).
3. **`PROOF.md` L138:** **FIXED** → `144` forced-bichromatic extractor runs (`verify.py` L405 comment also updated to `n=1..5`).

## 4. Verification Runs

- **Clean-room script (written & run BEFORE reading `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_riege_0212.py`
  - External AST check: `AST_CLEAN` (zero `Div`, `FloorDiv`, `Mod`, `Pow`, `float`, `complex`, `pow`).
  - Output: `CLEANROOM_RIEGE_0212_PASS exh_n1_4=75 named=6 forced_bichrom_c6=ok`
- **Author's `verify.py` (R2 re-run):**
  - External AST check: zero `Div`, `FloorDiv`, `Pow`, `float`, `complex`, `pow` (benign integer `%` in cycle indexing at L327/420/421/424/464).
  - Run: `.venv/bin/python -B -W error -u targets/riege-cs0212016-exact-def1-partition/verify.py` → exit `0` (`2026-12-22T20:08:49Z`):
    - `PASS Suite 1: 1099 exhaustive graphs (n=1..5) + 8 named graphs up to chi=5`
    - `PASS Suite 2: 144 extractor runs (total |B|=439, |F|=180, cycles=8)`
    - `PASS Suite 3: Exact-4/5/6 SAT-UNSAT proxy, M4/M4+K1 Exact-4, pad_connected, and nonempty splitting`
    - `PASS Suite 4: Rothe join-sum identity sum max(chi(rho), chi(sigma)) == 5r - s for r=1..5`
    - `PASS`
