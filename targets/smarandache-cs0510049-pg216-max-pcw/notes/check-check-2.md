# Gate 1 Independent Check — `smarandache-cs0510049-pg216-max-pcw`

- **Checker:** `check-2`
- **Verdict:** **FAIL** (R1 — fixable metadata only; math, primary-source quotes, clean-room, and `verify.py` all **PASS**)
- **Checked at:** `2026-12-23T00:19:48Z`

## Required Fixes (Blocking)
1. **`TARGET.md` L2, L18, L66 — wrong journal page range:** lists `pp. 303–314`, whereas CrossRef (`10.1090/conm/419/08011`) and web confirmation (`nd.edu`, `mcgill.ca`) both give **`pp. 285–296`** (*Contemporary Mathematics* 419, *Algebra and Its Applications*, 2006). Update all 3 occurrences.
2. **`TARGET.md` L49 — non-portable `file://` links:** replace `file:///Users/kolin/Documents/open-math/targets/smarandache-cs0510049-pg216-max-pcw/COUNTEREXAMPLE.md` and `.../verify.py` with relative links `COUNTEREXAMPLE.md` and `verify.py`.

## 1. Primary-Source Statement & Metadata Match
- **Primary source:** `tools/.arxiv_cache/eprint/cs_0510049.src` (SHA-256 `92216c0792f349309e9dd390b0901685bdfb022abe85c66a0c1fc892e6ed1b3d`, match) and extracted `Ohio.tex` (SHA-256 `47464d1402e34553a660647c0c05db6d310a3f1091ff270da8c7d8ead9babe76`, match).
- **Verbatim conjecture (`Ohio.tex:L896–901`):** matches `TARGET.md` L27–32 verbatim.
- **Definitions & context (`Ohio.tex:L229–242, L337–399, L412–416, L448–463, L483–489, L853–856`):** exact match (`K(H)`, extreme-ray rank `n-1`, smallest positive integer scaling reducing mod `2` to a codeword, `w_p(ω) = ||ω||_1^2 / ||ω||_2^2`, `[q^2+q+1, n-3^s-1, q+2]`).
- **CrossRef:** `10.1090/conm/419/08011` — *Contemporary Mathematics* (`Algebra and Its Applications`), vol. `419`, pp. **`285-296`** (`2006`), `['Smarandache', 'Wauer']`, `cites=1` (mismatch flagged above).
- **`isitsolved_watch.py query --no-fail`:** `cs/0510049` (`0`), `0510049` (`0`), `Smarandache` (`1` unrelated), `Wauer` (`0`), `PG(2,q)` (`0` relevant), `pseudo-weight` (`0` relevant).
- **`CHARTER.md` L15/L48 compliance:** Full refutation of `Theorem [Conjecture] \ref{bounds}` at `q = 16` (`s = 4`).

## 2. Clean-Room & Author Verification
- **Clean-room script (written & run before reading author `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_smarandache_0510.py`
  - AST check: `CLEANROOM_AST: CLEAN` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Run (`.venv/bin/python -B -W error -u`): exit `0`, printed `CLEANROOM_SMARANDACHE_0510_PASS rf2=82 ineqs=4914 odd=117`.
  - Independently verified: `F_16 = F_2[α]/(α^4+α+1)` field/primitivity, irreducibility of `x^3+αx+α`, Singer cycle yielding exact `D` (`|D|=17`, `272` distinct nonzero diffs, all `PG(2,16)` plane axioms), `rank_F2(H) = 82` (`k = 191`), secant histogram `{0:3, 2:74, 3:58, 4:46, 5:45, 6:29, 7:13, 8:4, 9:1}` (`0` unisecants), all `4,914` fundamental-cone inequalities for `1_S` and `2·1_S`, `G_2(S)` connected on `61/61` vertices (`212 + 60 = 272 = n-1`), exact `Fraction` membership `(1/2)·1_S ∈ P(H)` on all `273` lines, `117` odd-weight lines (`1_S ∉ C`, `2·1_S ≡ 0 mod 2`), and exact `w_p(1_S) = w_p(2·1_S) = Fraction(61, 1) > Fraction(121, 2) = 60.5`.
- **Author `verify.py` (read & run only after clean-room PASS):**
  - External AST check: `IMPORTS: []`, `BAD: [('binop', 117, 'Mod'), ('binop', 123, 'Mod')]` (exact integer `% 273` only; zero `float`, `complex`, `eval`, `exec`, `open`, `Div`, `Pow`, `FloorDiv`).
  - Run (`.venv/bin/python -B -W error -u targets/smarandache-cs0510049-pg216-max-pcw/verify.py`): exit `0`, printed `PASS` (all 6 summary lines match clean-room exactly).
  - No `__pycache__/` or stray `.src` files in `targets/smarandache-cs0510049-pg216-max-pcw/`.
- **Optional nit (non-blocking):** `verify.py` L4 mentions zero `Div/FloorDiv/Pow` (accurate); note L117/L123 use integer `% 273` (`Mod`), harmless.

## 3. R2 Re-Check (`2026-12-23T00:20:57Z`) — **PASS**
- Confirmed `TARGET.md` L2, L18, L66 updated to **`pp. 285–296`** (matches CrossRef `10.1090/conm/419/08011` and web confirmation) and L49 updated to relative links `COUNTEREXAMPLE.md` / `verify.py`.
- `grep` confirmed zero stale `303–314` or `file://` occurrences across `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; `COUNTEREXAMPLE.md` and `verify.py` untouched since R1 `PASS` (no `__pycache__/` or stray `.src`).
- Verdict upgraded to **PASS** (paired with `watch-2` G2 `PASS` `#2478`).
