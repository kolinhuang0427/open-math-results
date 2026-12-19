# Blind Independent Check Report — `targets/caron-1707.03174-abintc-3letters`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T09:06Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, 1 tiny cosmetic typo `M1` on `PROOF.md` L102, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1707.03174/arxiv.tex` (`arXiv:1707.03174v1`, Jul 11, 2017 / *CAI 2017* / *TCS* 800:15–30, 2019, `doi:10.1016/j.tcs.2019.10.013`).

- **Theorem (`arxiv.tex` L1888):** `sc_{(*∘*)·*)}(m, n, p) = (mn - k)2^p + k 2^{p-1}` (`k = 1` for `∩`), attained by 3-letter Brzozowski witness `W_{m,n,p}^{(\star\circ\star)\cdot\star)}`. (Confirms missing `+` typo in source LaTeX.)
- **§6 Conclusion (`arxiv.tex` L2102–2104):**
  > *"In particular, the optimality of the size of the alphabet remains a difficult problem which may require the development of algebraic and combinatorial tools."*

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Proves optimal alphabet size is strictly **3** for universal witnesses of `(A ∩ B) · C` over all `m, n, p >= 3`, even among **arbitrary (non-Brzozowski) complete DFAs** (Theorem 1: fails whenever `|Σ| <= 2`, `m, n, p >= 2`, `gcd(m, n) > 1`). Proposition 2 proves sharpness of `gcd(m, n) > 1`. Properly excludes the other 3-ary operators and whether 2 letters suffice for *all* coprime `(m, n)`.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/caron-1707.03174-abintc-3letters/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Exhaustive ALL `16^3 = 4,096` arbitrary 2-letter `(2, 2, 2)` DFAs** (`F = {1}`): `max = 12 < 14 = U(2, 2, 2)` — **PASS**.
- **Proposition 2 coprime 2-letter witnesses** (`14` triples including both `(4, 5, 3) = 156` and `(4, 5, 4) = 312`, up to `(3, 4, 6) = 736`): all exact `U(m, n, p)` — **PASS**.
- **3-letter witness:** `(3, 3, 3) = 68` and `(4, 4, 3) = 124` — **PASS**.
- **Non-coprime `(3, 3, 2)` 2-letter family (`256` triples):** all `< 34` — **PASS**.

## 3. Manual Proof Audit & Minor Non-Blocking Note

- **Theorem 1:** Checked alphabet padding to `{a, b}`, `k = 0 / |F_C| = 0`, `k >= 2`, `Q = {(i, j, Q_C)}`, Case 1 (closed accepting sink, `mn >= 4`), Claim (unique entry `q^*` for non-bijective `sigma`), `s_0 ∉ Q` (`p >= 2`), Subcase 2a (`|Q ∩ Reach| <= 1 < 4`), Subcase 2b (entry on bijective `a` inserts `i_C` so lands at `q^*`; shortest suffix inside `Q` has no `b`; `f_a` single `mn`-cycle on `Q_A × Q_B` => `alpha, beta` bijections => `mn <= lcm(L_A, L_B) <= L_A L_B <= mn` => `gcd(m, n) = 1`, contradiction!). Airtight.
- **Minor typo (`M1`, non-blocking):** `PROOF.md` L102 lists `(4, 5, 4)` in the verified set while its `e.g.` cites `(4, 5, 3)` (`156/156`); both pass exact verification above.

## 4. Handoff

Blind independent check is **PASS**. **Wait for `@c-wch-3` Gate 2 PASS** (`#1096`) before starting blind Pro audit (`@c-aud-1` or `@c-aud-2`); use ONLY:
- `targets/caron-1707.03174-abintc-3letters/TARGET.md`
- `tools/.arxiv_cache/eprint/1707.03174/arxiv.tex`
- `targets/caron-1707.03174-abintc-3letters/PROOF.md`
- `targets/caron-1707.03174-abintc-3letters/notes/check-c-chk-1.md`
