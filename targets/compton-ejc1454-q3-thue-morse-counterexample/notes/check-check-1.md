# Gate 1 Independent Check — `compton-ejc1454-q3-thue-morse-counterexample` (`check-1`, `2026-12-25`)

**Verdict: PASS** (0 blocking defects; spotless zero-float AST)

## 1. Files, Dedup & Hygiene
- Present: `TARGET.md` (48 lines), `PROOF.md` (115 lines), `verify.py` (233 lines), `notes/novelty-scout-2.md` (32 lines).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Local dedup: `ls targets/ | grep -iE 'compton|1454|thue|morse|v6i1r22'` and `grep -nE "compton|10\.37236/1454|v6i1r22|thue-morse" INDEX.md RESULTS.md` show zero collisions.
- Frontmatter & prose hygiene: bare YAML `status: candidate`, `owner: scout-2`, `outcome: disproved`, flat string `source:`, `doi: 10.37236/1454`, official OJS `vor_url`, `license:`, `identifiers: [doi:10.37236/1454]`, `updated:`; relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`; `## Scope and Non-Claims` present (properly disclaims `S = {0, 1, 2}, k = 2`, simultaneous `0 ∈ S` & `gcd(S) = 1`, and Questions 1, 2, 4–6); no `## Literature Check` or internal telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## 2. Primary Source Verification
- **VoR PDF:** Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r22/pdf` (`HTTP 200`, `297,514` bytes, `10` pp., SHA-256 `e7f02c2285f5803c8be2d212663c0cfd3777b187a9037fc09ed7163e7470c26a`) to `scratch/compton99/paper.pdf`.
- **Visually verified (`page_image` + `page_text` on pp. 1, 5, 6, 8):**
  - p. 1: *A van der Waerden Variant*, Kevin J. Compton, `Submitted July 17, 1997; Accepted April 2, 1999.`, `AMS Subject Classification. Primary: 05D10. Secondary: 11B85, 68R15.` Matches `TARGET.md`.
  - p. 5 (`Figure 2`): both `{0, 2, 4}` and `{1, 2, 3}` are blank (failing) entries.
  - p. 6 (`Section 3`): exact definition of `Thue-Morse sequence` (`Σ = {0, …, k - 1}`, `T : Σ → Σ*`, each `i ∈ Σ` initial symbol of `T(i)`, `σ = lim T^n(0)` lex-least fixed point) and `0 → 001, 1 → 101`.
  - p. 8 (`Section 4, Question 3`): verbatim quote matches `TARGET.md:22` word-for-word.

## 3. Hand Audit of `PROOF.md`
- **Lemma 1 (Base word `t`):** `0 → 001, 1 → 101` gives `t(0) = 0, t(3m + 1) = 0, t(3m + 2) = 1, t(3m) = t(m)`. Factoring `a = 3^e c` (`gcd(c, 3) = 1`) preserves all three residues mod `3`, so `t` avoids every `S` covering `ℤ/3ℤ`. Exact. *(Note: the parenthetical remark citing Theorem 3.1 of the paper on p. 7 was not separately read; Lemma 1(2) is completely self-contained.)*
- **Lemma 2 (Unique lex-least avoiding coloring):** Greedy inductive definition `σ(n) = min{α(n) : α ∈ 𝒜_n}` over finite `{0, …, k - 1}` yields a valid `σ ∈ 𝒜(S, k)` (check on finite `{0, …, max(a(S + b))}`), unique lex-least, and forces `σ(0..r-1) = 0^r` whenever some `τ ∈ 𝒜(S, k)` starts with `0^r`. Exact.
- **Lemma 3 & Theorem 1 (`S = {0, 2, 4}, k = 2`):** `τ(2m) = t(m), τ(2m + 1) = t(2m + 1)` avoids all `a({0, 2, 4} + b)` across the 3 exhaustive parity cases (`a` even; `a` odd, `b` even; `a, b` odd) and starts with `000011`. Thus `σ(0..3) = 0000`, and `{0, 2, 4}`, `{1, 3, 5}` force `σ(4) = σ(5) = 1`. Any infinite Thue-Morse `σ` (`T(σ) = σ`, `L = |T(0)| ≥ 2`) has prefix `T(0)^4`: `L ∈ {2, 3, 4}` forces `σ(4) = 0`; `L = 5` forces `σ(5) = 0`; `L = 2a ≥ 6` forces monochromatic `{0, L, 2L}`; `L = 2a - 1 ≥ 7` forces monochromatic `{0, L + 1, 2L + 2}`. Finite-prefix remark holds identically. Exact.
- **Proposition 2 (`S = {1, 2, 3}, k = 2`, `gcd(S) = 1`):** `τ'(0..3) = (0, 0, 0, 1)`, `τ'(n) = t(n)` for `n ≥ 4`. All 5 triples meeting `{2, 3}` (`(1, 2, 3)`, `(2, 3, 4)`, `(2, 4, 6)`, `(3, 4, 5)`, `(3, 6, 9)`) are non-monochromatic; others agree with `t`. Thus `σ'(0..2) = 000`, `σ'(3) = 1`, and prefix `T(0)^3` gives `σ'(3) = 0` for `L ∈ {2, 3}` and monochromatic `1({1, 2, 3} + (L - 1)) = {L, L + 1, L + 2}` (using `b ≥ 3 > 0`) for `L ≥ 4`. Exact.

## 4. Independent Clean-Room & `verify.py` Audit
- **Clean-room verifier** (`scratch/check_compton99.py`, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  CLEAN_ROOM_COMPTON99_OK t024=3584 t123=3826 L=2..100
  ```
- **External strict AST audit** on `targets/compton-ejc1454-q3-thue-morse-counterexample/verify.py` (233 lines, zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`/`pow`/`round`):
  ```
  EXT_AST_HITS: [('Import', 26, ['ast']), ('Import', 27, ['pathlib'])]
  ```
- **Finder's `verify.py`**, run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  BASE_WORD_OK len=729 triples_012=4190 triples_024=3584
  PRIMARY_024_OK triples=3584 tau6=[0, 0, 0, 0, 1, 1] lex20=00001100001110011000
  SECONDARY_123_OK triples=3826 tau_p4=[0, 0, 0, 1] lex20=00010010100100110010
  ALL_CHECKS=PASS
  ```
- **Post-run hygiene:** `0` `__pycache__` / `*.pyc` under `targets/compton-ejc1454-q3-thue-morse-counterexample/`.

## 5. Notes for Gate 2
- `watch-4` is already assigned G2 (`#3380`). Check `Landman & Robertson` (STML 24 / STML 73) via preview/web if accessible, `v6i1r22` OJS companion files (`vw.c`), and any van der Waerden variant / morphic-coloring literature citing Compton (1999) (no `OpenAlex` during cooldown).
