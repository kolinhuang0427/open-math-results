# Gate 1 Independent Check — `feldman-tamir-jair2892-lpt-irmax-unbounded` (`check-1`, `2026-12-25`)

**Verdict: PASS** (0 blocking defects; spotless zero-float AST)

## 1. Files, Dedup & Hygiene
- Present: `TARGET.md` (61 lines), `COUNTEREXAMPLE.md` (215 lines), `verify.py` (393 lines), `notes/novelty-scout-1.md` (38 lines).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Local dedup: `ls targets/ | grep -iE 'feldman|tamir|2892|lpt|irmax|10631'` and `grep -nE "feldman|tamir|jair\.2892|10631|1401\.3494" INDEX.md RESULTS.md` show zero collisions.
- Frontmatter & prose hygiene: bare YAML `status: candidate`, `owner: scout-1`, `outcome: disproved`, flat string `source:`, `identifiers:`, `doi:`, `vor_url:`, `vor_pdf_url:`, `license:`, `submitted:`, `published:`, `updated:`; relative links `[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)` and `[verify.py](verify.py)`; `## Scope and Non-Claims` present (leaves `m = 4` and upper bound for `m ≥ 5` open; does not affect Theorem 4.2, Theorem 4.3, Corollary 3.10, or Section 5); no `## Literature Check` or internal telemetry/rate-limit leaks in `TARGET.md` or `COUNTEREXAMPLE.md`.

## 2. Primary Source Verification
- **VoR PDF:** Downloaded `https://www.jair.org/index.php/jair/article/download/10631/25420` (`347,711` bytes, `28` pp., SHA-256 `a765f9a72c2a488fc643b1ff538dad1b23bff770263f5374fc09885e1aed297d`) to `scratch/feldman09/paper.pdf`.
- **Verified PDF pp. 1, 7, 8, 13, 20 (`page_image` on pp. 1, 13, 20; `page_text` on pp. 1, 7, 8, 13, 20):**
  - p. 1 (= p. 387): *Approximate Strong Equilibrium in Job Scheduling Games*, Michal Feldman and Tami Tamir, *Journal of Artificial Intelligence Research* **36** (2009) 387–414, `Submitted 07/09; published 11/09`, `©2009 AI Access Foundation. All rights reserved.` Matches `TARGET.md`.
  - p. 7 (= p. 393, `Definition 2.2`): exact match for `IR_max`, explicitly allowing non-migrating coalition members (*"a job can be a member of a profitable deviation even if it does not migrate in the deviation"*).
  - p. 8 (= p. 394, `Definition 2.5`): exact match for flower structure.
  - p. 13 (= p. 399, before `Theorem 4.3`): verbatim quote matches `TARGET.md:27` word-for-word.
  - p. 20 (= p. 406, `Section 8`): verbatim quotes (*"As for IR_max, it is bounded by a constant for LPT schedules..."* and Open Problem **2.**) match `TARGET.md:31–33` word-for-word.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **§2 Concrete 17-job `m = 5` counterexample:** Non-increasing sizes `104..100`, valid LPT placement at every step, pure NE (`p_j ≥ 100 = 404 - 304`), loads `(404, 304, 304, 404, 304) → (208, 403, 403, 303, 403)`, all `12` coalition members (`11` migrating + staying `104` on `M_0`) strictly improve, `404/208 = 101/52 > 9/5 = 2 - 1/5` (`505 > 468`), non-flower edges present. Exact.
- **§3 Infinite tie-free family `I_{m,K}` (`m ≥ 5, K ≥ m`, `n = m^2 - 2m + 2`):**
  - *Lemma 1:* All `n` sizes strictly positive and strictly decreasing; Phase 1–3 fills `m` empty machines; Phase 4–6 exact residuals along `π = (M_0, M_B, A_a, …, A_2, M_R, A_1)` have every consecutive gap `≥ m` and spread `G + 2m - 2 < 2G ≪ N`; Phase 7 induction (`q = 0..m-5`) shrinks each gap by `1` per round and keeps unique minima; Phase 8 starts with gaps `≥ 4 > 0`, sending its two jobs uniquely to `M_0` and `M_B`. Exact `(N, u)`-loads verified.
  - *Lemma 2:* Pure NE proof is exact.
  - *Lemma 3:* Exact `(N, u)`-loads and job counts in `s'_{m,K}` verified (incl. `m = 5` boundary where `A_2..A_{a-1}` is empty); `|ε_j| ≤ G + m < 2G ⇒ |ε(L_i)|, |ε(L'_i)| < 2mG = u/50 ⇒ |ε(L'_i) - ε(L_j)| < u/25`; strict profitability holds for every member of `Γ` (staying `j_0*`, migrating `j_R*`, `A_i/M_R → M_B`, `M_0/M_B → A_i/M_R`). Exact.
  - *Theorem:* `L_{M_0}/L'_{M_0} > (m-1)K/(2K+2m-1) → (m-1)/2` and (migrating-only `j_R*`) `L_{M_R}/L'_{M_0} > (m-2)K/(2K+2m-1) → (m-2)/2`; at `K = 100m`, `100m^3 - 504m^2 + 204m - 1 > 0` for all `m ≥ 5` (at `m = 5`: `919 > 0`, derivative `> 0`) and `100m^3 - 604m^2 + 204m - 1 > 0` for all `m ≥ 6` (at `m = 6`: `1079 > 0`, derivative `> 0`). Exact.

## 4. Independent Clean-Room & `verify.py` Audit
- **Clean-room verifier** (`scratch/check_feldman09.py`, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  CLEAN_ROOM_FELDMAN09_OK m5=PASS family=64
  ```
  *(Reconstructs the 17-job `m = 5` counterexample and `I_{m,K}` for `m = 5..20`, `K ∈ {m, m+1, 2m, 100m}` from prose, verifying unique LPT minimum at every step `t ≥ m`, pure NE, strict profitability, and both bounds.)*
- **External strict AST audit** on `targets/feldman-tamir-jair2892-lpt-irmax-unbounded/verify.py` (393 lines, zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`LShift`/`RShift`/`divmod`/`pow`/`round`):
  ```
  EXT_AST_HITS: [('Import', 27, ['ast']), ('Import', 28, ['sys'])]
  ```
- **Finder's `verify.py`**, run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  SMALL_M5_EXACT_OK n=17 loads=[404,304,304,404,304]->[208,403,403,303,403] IR=101/52>9/5 mig=11
  UNPERTURBED_FAMILY_OK instances=48 m=5..20
  TIE_FREE_UNIQUE_LPT_OK instances=30 m=5..30
  ALGEBRAIC_K100M_OK m=5..199
  ALL_CHECKS_PASSED
  ```
- **Post-run hygiene:** `0` `__pycache__` / `*.pyc` under `targets/feldman-tamir-jair2892-lpt-irmax-unbounded/`.

## 5. Notes for Gate 2
- `watch-2` is already assigned G2 (`#3376`). Check `OA`/`CR`/`S2` (when unblocked), any erratum/corrigendum to Feldman–Tamir (2009) (*JAIR* 36), `Chen (2009)` cited in fn. 6 (`m = 4`), and job-scheduling strong-equilibrium / `IR_max` literature for any prior `Ω(m)` lower bound or `m = 5` counterexample (no `OpenAlex` during cooldown).
