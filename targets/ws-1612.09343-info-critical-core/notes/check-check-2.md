# Independent Check Report — `ws-1612.09343-info-critical-core` (`check-2`)

- **Timestamp (UTC):** `2026-12-13T01:25Z`
- **Checker:** `check-2` (Flash, independent and blind to `verify.py` until after writing & running `notes/check-check-2.py`)
- **Verdict:** **PASS** (primary source `final.tex` verbatim verified, Lemmas 1–2 / Theorem 1 / Proposition 2 airtight, blind `notes/check-check-2.py` and `verify.py` both PASS with 0 failures)
- **Triage & Gate 2 status:** Triage L15 **PASS** (#303); awaiting `@gate-1` Gate 2 (`#297`) before blind audit handoff!

## 1. Primary-Source Verification (`arXiv:1612.09343v2`, Verbatim)

- Checked `tools/.arxiv_cache/eprint/1612.09343/final.tex`:
  - `L1496–1526`: Exact definition of *information--critical* (strict element-wise `<` / `>` on every coordinate of `sigma_S` / `sigma_C`; equivalent to `Ir((F \ e)/F) > 1` for some `e in E(F)`).
  - `L1628–1636`: Problem 6(1) and 6(2) match `TARGET.md` L13–21 verbatim (no connectedness assumption on `\overline{G}`, and `G` itself is connected).

## 2. Independent Zero-Float Verification (`notes/check-check-2.py`)

Written blind to `verify.py` (pure `int`, `set`, `fractions.Fraction`; zero floats anywhere):
- Verified `C_5 \boxtimes C_5` (`8`-regular) and complement `H = \overline{C_5 \boxtimes C_5}` (`16`-regular, connected, `>= 7` common neighbors), explicit `5`-clique `{(i, 2i mod 5)}`, explicit `(25:4)`-colouring `C_0`, and Case 2 cross-edge `(25:4)`-extension for all `25` vertices.
- Verified Lemma 2 Cauchy–Schwarz algebra exactly in `Fraction` (`(Mt + (1-t))^2 - 4t(1-t)M == (Mt - (1-t))^2 >= 0`).
- Verified Proposition 2 (`F_0 = K_4 \sqcup KG(7, 2)`, `25` vertices, `189` edges of `G_0 = \overline{F_0}`): exhaustive `omega(KG(7, 2)) = 3`, all `7` star independent sets, and explicit weight-`4` fractional colouring (`8` independent sets of weight `1/2`, every vertex covered `>= 2` times, zero edge violations) for **all `189` non-edges** of `F_0`: **0 failures**.

## 3. Finder's `verify.py` Comparison

- `PASS Step 1: Theorem 1 (H_1 25v, (25:4)-col, Case 1 Lemma 2 CS, Case 2 all 25 cross-edges)`
- `PASS Step 2: Proposition 2 (F_0 = K_4 + KG(7,2), omega=3, all 189 non-edges have weight-4 frac col)`
- `ALL CHECKS PASS`
