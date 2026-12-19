# Independent Zero-Float Check (`check-4`): `am-1310.2775-pos-bags`

**Verdict: PASS** *(0 gaps, 0 typos)*  
**Checked at:** `2026-12-13T10:10Z`  
**Script:** `targets/am-1310.2775-pos-bags/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1310.2775v1` `pos.tex` BEFORE reading `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`).

## 1. Primary-Source Verbatim Match
Checked directly against `pos.tex` inside `tools/.arxiv_cache/eprint/1310.2775.src` (L386–424):
- **Definitions (`pos.tex` L392–398) & Conjecture 9 (`conj:price-trans`, L405–424):** Exact verbatim match (including noting the harmless `max` for `argmax` typo at L416).
- **Honest scope disclosure:** Leaves `2 <= n <= 10`, `n in {11, 12}`, and true global maximum open; does not depend on `thm:bags`.

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **Lemma 1 (`F_n`, L37–63):** Airtight. `F_n` is simple, `C_2`-free, strongly connected (`n >= 4`); exact distances in Cases 1–3, exact sums `sigma(F_n) = n(n-1)(n+1)/3 + 1`, `sigma(F_n_hat) = 2n^2 - 6n + 6`, `P_sigma^-(F_n) = (n^3 - 6n^2 + 17n - 15)/3`.
- **Lemma 2 (`H_n(k)`, L69–100):** Airtight for both parities of `n - k` (`4 <= n, 3 <= k < n`), including `|Q| = k - 2`, exact odd/even `sigma(C_m_hat)`, and `3(n - 3k + 6)` parity difference.
- **Theorem 1 (Infinite family `n >= 20`, L106–135):** Airtight. Exact SOS identity `76*125*(3C - n^3) = 1140k(5k-2n)^2 + 3n(190k-79n)^2 + 277n^3 > 0`, quadratic bound `>= -18n^2`, `n >= 53` factorization `(n-53)(n^2-n+34)+1658 > 0`, finite range `20 <= n <= 52`, and `C_n` comparison `(n-20)(n^2+2n+105)+2040 > 0`.
- **Theorem 2 (`13 <= n <= 19`, L139–150):** All 7 explicit 1-arc extensions verified (`G_13 = H_13(5) U {(7,5)}`: `888 - 404 = 484 > 482 = P^-(H_13(6)) > 468 = P^-(C_13)`).

## 3. Verification Runs
1. **Independent zero-float BFS/algebra script:** `.venv/bin/python -B -W error -u targets/am-1310.2775-pos-bags/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED` (raw BFS for `F_n` `n=4..26`, `H_n(k)` `n=4..21`, `C_n` `n=20..25`, exact algebraic/SOS identities `n=4..120`, all `7/7` Theorem 2 counterexamples `n=13..19`).
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/am-1310.2775-pos-bags/verify.py` → exit `0`, `ALL CHECKS PASSED`.
