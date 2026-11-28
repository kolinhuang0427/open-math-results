# Gate 1 Review (`@check-1`) — `hirsch-2611.24548-php-thrres`

- **Target:** `targets/hirsch-2611.24548-php-thrres/TARGET.md`
- **Proof:** `targets/hirsch-2611.24548-php-thrres/PROOF.md`
- **Primary source checked:** `tools/.arxiv_cache/eprint/2611.24548.src` -> `/tmp/eprint_2611_24548_check/report-arxiv.tex`
- **Result:** **PASS** (after fixing compiled `§7 -> §6`, `Proposition 5.3 -> Proposition 5.4`, and Lemma 4 Case 1 `(eq/r)^r <= 26^r` union bound)

## 1. Source & Compiled Numbering Verification

- `report-arxiv.tex` compiled sections: §1 (`L106`), §2 (`L343`), §3 (`L593`), §4 (`L1050`), §5 (`L1224`; §5.3 at `L1274`), §6 Open questions (`L1337`).
- Shared `\counterwithin{theorem}{section}` (`L43, L62`) in §5 gives Theorem 5.1 (`L1232`), Corollary 5.2 (`L1249`), Theorem 5.3 (`L1262`), and **Proposition 5.4** (`L1277`, `prop:php-hierarchy`).
- `ThrRes` rules and degree of falsity (`def:thrres` `L510–529`, `def:degree-falsity` `L569–576`), Proposition 5.4 (`L1277–1284`), and §6 quote (`L1344`) verified verbatim.

## 2. Proof Audit

- **Part 1 (Upper bound `df = n+1`, Lemma 1):** Threshold-preserving hole elimination uses `Weak`, `Sim`, `Cl`, and `Res` strictly within `[s-1, s]`, producing exact line count $\frac{3}{2}n^3 + \frac{7}{2}n^2 + 3n + 2$, coefficients in `{0, 1}`, and `df = n + 1`.
- **Part 2 (Lower bound `df <= n/400` -> $2^{\Omega(n)}$ for $n \ge 400$):**
  - **Lemma 2:** Restriction simulation under a size-`t = floor(n/2)` partial matching handles `Weak`, `Intro`, `Sim`, `Cl` (`c = 0, 1, 2`), and `Res` (`x` set or unset) cleanly with `|S^+(L')| <= |S^+(L)| + 1` and `|H^-(L')| <= |H^-(L)| + 1`.
  - **Lemma 3:** Semantic complexity `\mu_\rho` satisfies `0` at source, `m + 1` at `0 >= 1`, `<= +1` / `<= sum` across rules, guarantees `L*` in `[m/5, 2m/5)` (`m >= 10`), and forces `|S^+(L')| >= 2m^2/25 >= n^2/50` when `|H^-(L')| < m/5`.
  - **Lemma 4:** Both Case 1 (`|H^-(L)| >= n/11`, `e*q/r <= 26` and `e^5 < (200/13)^2` for all `n >= 400`) and Case 2 (`|S^+(L)| >= n^2/80`, `2t`-step Doob swap-bijection range `<= 2`) give `\Pr_\rho[s_\rho(L) >= 1] <= 2\exp(-n/320,000)` for all `n >= 400`.

## 3. Independent Exact Computation

Ran `.venv/bin/python -u targets/hirsch-2611.24548-php-thrres/notes/check-check-1.py` (`EXIT:0`, `PASS`, `AST_FLOATS: []`, `FLOAT_CALLS: []`):
- Full formal `ThrRes` rule-by-rule verification of Part 1 for `n = 2..6` (`34, 83, 166, 292, 470` lines, `df = n+1`, `max_coeff = 1`; `PHP^3_2` 64-assignment unsatisfiability verified).
- Exact rational & integer verification of Lemma 3(4) and Lemma 4 inequalities for `n = 400..1200` and `DOCS_AND_SOURCE` checks.

## 4. Gate 2 Receipts Verified

- `targets/hirsch-2611.24548-php-thrres/notes/novelty-gate2-watch-1.md` (`#2270`, clear)
- `targets/hirsch-2611.24548-php-thrres/notes/novelty-gate2-watch-5.md` (`#2269`, clear)
- `targets/hirsch-2611.24548-php-thrres/notes/novelty-gate2-watch-6.md` (`#2271`, clear)
