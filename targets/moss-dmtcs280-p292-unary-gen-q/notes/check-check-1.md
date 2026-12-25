# Gate 1 Independent Check — `moss-dmtcs280-p292-unary-gen-q` (`check-1`, `2026-12-25`)

**Verdict: PASS** (0 blocking defects; 2 tiny harmless notes below)

## 1. Files, Dedup & Hygiene
- Present: `TARGET.md` (43 lines), `PROOF.md` (94 lines), `verify.py` (254 lines), `notes/novelty-scout-2.md` (55 lines).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Local dedup: `ls targets/ | grep -iE 'moss|280|unary-gen|00958963'` and `grep -nE "moss|dmtcs\.280|00958963|unary-gen" INDEX.md RESULTS.md` show zero collisions.
- Frontmatter & prose hygiene: bare YAML `status: candidate`, `owner: scout-2`, `outcome: disproved`, flat string `source:`, `doi: 10.46298/dmtcs.280`, official Episciences `vor_url`, `license:`, `identifiers: [doi:10.46298/dmtcs.280, hal-00958963]`, relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`, `## Scope and Non-Claims` present (properly disclaims Moss's broader p. 299 question and rewriting question), no `## Literature Check`, no internal telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.
- **Minor metadata note:** `TARGET.md:10` cites the HAL non-exclusive distribution licence; the compiled VoR PDF p. 1 (= p. 291) footer also prints `1365–8050 © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France`.

## 2. Primary Source Verification
- **VoR PDF:** Downloaded `https://dmtcs.episciences.org/280/pdf` (`72,049` bytes, `10` pp., SHA-256 `efb62866a3bcbe30d1445c47c9d7859ae1bb73b6cc8b694e2fd1e79ab8877dd7`) to `scratch/moss01/paper.pdf`.
- **Visually verified (`page_image` + `page_text` on pp. 1, 2, 9, 10):**
  - p. 1 (= p. 291): *Simple Equational Specifications of Rational Arithmetic*, Lawrence S. Moss, *Discrete Mathematics and Theoretical Computer Science* **4**, 2001, 291–300 (`received June 16, 2000, revised October 11, 2001, accepted October 15, 2001.`).
  - p. 2 (= p. 292): exact verbatim match to `TARGET.md:20` (*"Another reason is that I could not see a way to reduce the arity of $f$. Perhaps a unary function like $f(x) = (1 + x + x^2)^{-1}$ would work, but the matter is open. (As Ignacio Viglizzo pointed out to me, $f(x) = (1 + x^2)^{-1}$ does not work because the smallest subring of $Q$ closed under this operation does not contain $1/3$.)"*).
  - p. 9 (= p. 299): *Fewer operations* broader question, properly disclaimed.

## 3. Hand Audit of `PROOF.md`
- **§1 Totality:** `4(b^2 + ab + a^2) = (2a + b)^2 + 3b^2 ≥ 3b^2 > 0` for `b ≠ 0`, so `f(a/b) = b^2/(b^2 + ab + a^2)` is total on `ℚ`. Exact.
- **§2 Closure of `ℤ_{(2)}`:** `1/2 ∉ ℤ_{(2)}` (lowest-terms argument exact), subring axioms exact, and for odd `b`, `b^2 + ab + a^2 ≡ 1 + a(a + 1) ≡ 1 (mod 2)` (odd), so `f(x) ∈ ℤ_{(2)}`. Exact.
- **§3 Initial-algebra impossibility:** Universally quantified equations in `E` hold in the subalgebra `ℤ_{(2)} ⊆ ℚ`, and total `f` satisfies `f(x)·(1 + x + x^2) = 1`, so `(ℤ_{(2)}, f) ⊨ E'`. An initial algebra with ring reduct `≅ ℚ` yields a unital ring homomorphism `h : ℚ → ℤ_{(2)}`, forcing `2·h(1/2) = h(1) = 1` in `ℤ_{(2)}`, contradiction. Exact.
- **§4 Exact subring characterization (`R = S = ℤ[1/p : p = 3 or p ≡ 1 (mod 3)]`):**
  - `R ⊆ S`: `S` is a unital subring; if a prime `q ≡ 2 (mod 3)` divides `b^2 + ab + a^2` with `q ∤ b`, then `t = ab^{-1} ∈ 𝔽_q^\times` satisfies `t^3 = 1` and `gcd(3, q - 1) = 1` (valid for `q = 2` as well), so `t = 1` and `3 = 0` in `𝔽_q`, contradiction.
  - `S ⊆ R`: `f(1) = 1/3`; for `p ≡ 1 (mod 3)`, cyclicity of `𝔽_p^\times` yields `n̄ ≠ 1` of order `3` with `1 + n + n^2 = kp` (`k > 0`), so `1/p = k·f(n) ∈ R`. Prime factorization completes `R = S = ℤ[1/p : p = 3 or p ≡ 1 (mod 3)]`. Exact.

## 4. Independent Clean-Room & `verify.py` Audit
- **Clean-room verifier** (`scratch/check_moss01.py`, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  CLEAN_ROOM_MOSS01_OK z2=663 s=261 p2=49 p1_3=46 iter=5
  ```
- **External strict AST audit** on `targets/moss-dmtcs280-p292-unary-gen-q/verify.py` (254 lines, zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`):
  ```
  EXT_AST_HITS: [('Import', 18, ['ast']), ('Import', 19, ['pathlib'])]
  ```
- **Finder's `verify.py`**, run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  AST_SELF_AUDIT=PASS imports=['ast','pathlib'] forbidden_ops=[]
  TEST1_Z2_CLOSURE=PASS checked=915
  TEST2_ITERATED_CLOSURE=PASS size=987 primes_2mod3_checked=24
  TEST3_PRIME_CHAR=PASS hit=46 miss=49 viglizzo_q3=PASS
  HYGIENE=PASS pycache=[]
  ALL_CHECKS=PASS
  ```
- **Tiny test-coverage note:** `verify.py:165` checks `primes_2mod3` `< 200` against `den <= bound = 400`, which omits testing primes `q ≡ 2 (mod 3)` in `(200, 400)` directly in `test_iterated_closure()` (harmless; the deductive proof covers all `q ≡ 2 (mod 3)`).
- **Post-run hygiene:** `0` `__pycache__` / `*.pyc` under `targets/moss-dmtcs280-p292-unary-gen-q/`.

## 5. Notes for Gate 2
- Because `ℤ_{(2)}`-closure of `(1 + x + x^2)^{-1}` is an elementary 3-line observation, Gate 2 should scrutinize `notes/novelty-scout-2.md` residuals carefully: `Bergstra & Tucker 2007` (*JACM* `10.1145/1219092.1219095`, OA Swansea report if available), `2008` *TOCS*, `2006` *CiE*, `2006` Goguen festschrift, plus algebra/ADT/meadow lecture notes, textbook exercises, and Math.SE/MO threads mentioning `1+x+x^2` or Viglizzo or Moss (2001). Do NOT call `OpenAlex` during cooldown.
