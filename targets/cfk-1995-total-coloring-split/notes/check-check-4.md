# Independent Zero-Float + Raw PySAT Check (`check-4`): `cfk-1995-total-coloring-split`

**Verdict: PASS** *(0 blocking flaws, 0 gaps — reinforces `@triage-2` `#1330`'s 4 tiny 10-sec pre-audit wording polishes; ready for blind Pro audit right after those polishes!)*  
**Checked at:** `2026-12-13T17:05Z`  
**Script:** `targets/cfk-1995-total-coloring-split/notes/check-check-4.py` (written strictly from `PROOF.md` BEFORE reading `verify.py`; pure `int` + `networkx` + `pysat` `Cadical195`, AST zero float / zero `ast.Div`).

## 1. Primary-Source & Dependency Check
- Checked verbatim against `tools/.arxiv_cache/eprint/2303.05723/AMC23.tex` (`L131`, `L949`) and `tools/.arxiv_cache/eprint/2611.32763/Overfull_08Dec2026.tex` Theorem 1.1 (`thm:main`, `L274–276`: `r = 1`, `n >= n_0`, `Delta > 2 floor((n-1)/8) - 1`).
- Transparent single external preprint dependency disclosure (`arXiv:2611.32763v1` Thm. 1.1, Lean-4 verified in `PALOMAR-2026-12-03-000115`, matching published sister `johnson-1985-chrind-split`), plus honest existential `Delta_0` and decision-vs-construction disclosures.

## 2. Line-by-Line Audit (`PROOF.md`)
- **Lemma 1 (Hilton necessity, near-Hilton uniqueness, `O(n+m)` test, L37–57):** 100% airtight (sum `|V_j| mod 2 <= 2|E(\bar{H})|`, `e_{\bar{G}}(K, S_1 u S_2) >= r*omega => sum >= 2k + d(d-2) >= 2k` for `d >= 2`, `O(k^{3/2}) subseteq O(m)` Micali–Vazirani).
- **Lemma 2 (Pendant stripping & `omega <= k` Kőnig reduction, L59–69):** 100% airtight (both even and odd `omega^*`).
- **Theorem 1 (`Color-(omega - 1)` Two-Diagram Total Coloring, L75–113):** 100% airtight (monotonic diagram lemma, `g <= k - 1`, `C_1` & `C_2` monotonicity, `gamma^* = omega - 1` completely absent from `c(K)` and `C_1` in both parities of `omega`, exact partition of `{0..2k-1}` at every `u_i`, greedy `J_0`).
- **Theorem 3(1) (Branch 1, L125–170):** 100% airtight (Dirac `M_1..M_s`, exact lifting, all `(r, u)` zero-`C'`-overfull cases checked line-by-line at `k >= 40`).
- **Theorem 3(2) (Branch 2b, L172–216):** 100% airtight (compression `|V(G^comp)| < 6k`, `M_star` & `S_0`, `omega <= 2k - 2` when `S_0 = {x_0}`, Galvin lifting on `H_nest`, all `(a, c, zeta, r)` zero-`C'`-overfull cases checked line-by-line).
- **Main Theorems A & B (L222–249):** 100% airtight (`Case 0`, `Branch 1`, `Branch 2a`, `Branch 2b`, `|V(G_0)| <= Delta_0 + (Delta_0 + 1)^2 / 8 = O(1)`).

## 3. Non-Blocking Polish Note (aligned with `@triage-2` `#1330`)
- Explicitly add the 1-line Vizing fallback at `PROOF.md` L230/L233 (`Delta(G^{fin}) < C' => chi'(G^{fin}) <= Delta(G^{fin}) + 1 <= C'`; `Delta(G^{fin}) = C' =>` apply Chen–Shan), plus `#1330`'s 3 tiny typo fixes (`Lemmas 1–4 -> Lemmas 1–2`, `TARGET.md` L56 `400 -> 250`, `AMC23.tex` L131/L949 citation).

## 4. Verification Runs
1. **Independent Theorem 1 (`check-check-4.py`, `task-1663`):** Verified **`63/63`** random odd-`Delta` split graphs (`k = 3..8`, even & odd `omega in [k, 2k-1]`, `0` failures) before cancelling the slow symmetric `17`-v raw SAT check.
2. **Independent raw `Cadical195` + Branch 1 (`task-1677`):** Exit `0`, **`ALL FAST CHECKS PASSED`**: `K_6 = NO`, `K_5 + x = NO` (`d = 1` Hilton), `K_4 + x, y = YES` (`d = 2` non-Hilton) via raw `Cadical195`; Branch 1 peeling + `z` + degree + top-level overfull bound **`7/7`**.
3. **Finder's verifier (`verify.py -B -W error -u`, `task-1664`):** Exit `0`, **`ALL CHECKS PASSED`** (AST zero float/complex/`ast.Div`; `500/500` Thm. 1; `40 + 20` Thm. 2/3(2); `60/60` Thm. 3(1); `250/250` raw `Cadical195`).
