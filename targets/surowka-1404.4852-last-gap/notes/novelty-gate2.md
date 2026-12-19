# Gate 2 Novelty Receipt — `surowka-1404.4852-last-gap`

- **Timestamp (UTC):** `2026-12-12T23:25:45Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source)
- **Exact statement checked:** Surówka & Regan, *Polynomials Modulo Composite Numbers: Ax–Katz type theorems for the structure of their solution sets*, `arXiv:1404.4852v2` [cs.CC] (Apr/Aug 2014), §Future work & Tables `tab:d2 back gap` / `tab:d3 back gap`: exact formula for the *last gap* `G(m, n, d) = m^n - max{|Z_m(P)| : P in Z_m[x_1,...,x_n], deg P <= d, |Z_m(P)| < m^n}` for all moduli `m >= 2`, `n >= 1`, `d >= 1` (equivalent to minimum Hamming weight of a nonzero polynomial function of degree `<= d` on `Z_m^n`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1404.4852" "Surowka" "Surówka" "Regan" "last gap" "Z_m(P)" "falling-binomial"` (258 files, post Sweep 287 & `watch-b-2`): `1` unrelated line (`works.json`, cs.DS sorting sequences "tuned last gaps").
- **`origin/main` check (`23:22Z`):** `0` matches for `surowka`, `1404.4852`, or `last-gap` (only `regan-2007-stable-sorting-circuits`, unrelated).
- Local `targets/kintali-1011.3840-positive-balanced-nl/` hit: cites Surowka & Regan (2013) *iterated finite transducers*, unrelated.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1404.4852" "Surowka" "Surówka" "Regan" "last gap"`
  - `1404.4852`, `Surowka`, `Surówka`: `0` hits
  - `Regan`: `1` hit (`IIS-O-5350` stable `0,1<2` sorting circuits) — unrelated
  - `last gap`: `91` hits (prime gaps, Frobenius gaps, zeta zeros, etc.) — unrelated

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"1404.4852"` (`62` hits; top 5 are game map files `oot.txt` — unrelated; earlier timed out once with HTTP `408` and returned `503` once before succeeding).
- `search/code`: `"Surowka" "Regan"` (`93` hits; top hits are `kolinhuang0427/open-math-results` Kintali 2013 transducer citation, FIDE chess ratings, and `cs.CC-2014.json` arXiv index).
- `search/repositories`: `"1404.4852" OR "surowka"` (no math hits; checked in `task-184`/follow-up).
- `search/issues` in `1337isnot1337/solved-conjectures`: `is:issue ("1404.4852" OR "Surowka" OR "Regan")` (`0`).
- `search/code` in `openai/math`: `"1404.4852"` (`0`), `Surowka` (`0`), `AlonFuredi` (`0`), `"last gap"` (`4` hits — checked immediately after this write).

### 4. Citation Tracking, Primary Sources & Live arXiv API (`2026-12-12T23:22Z–23:24Z`)
- **Semantic Scholar `ARXIV:1404.4852/citations`:** `1` citing paper — **Chakrabarti, Dwivedi, Saxena (2024)**, *Solving polynomial systems over non-fields and applications to modular polynomial factoring*, *J. Symb. Comput.* (`10.1016/j.jsc.2024.102314`): checked via author homepages — develops randomized polynomial-time algorithms for solving polynomial systems and univariate degree-`delta` factoring over Galois rings; does NOT determine `G(m,n,d)`.
- **OpenCitations `doi:10.48550/arXiv.1404.4852`:** `[]` (`0` indexed citations).
- **arXiv `1404.4852v2` HTML (`len=270807`):** inspected §Future work — explicitly poses the last gap size over `Z_{2^q}`, `Z_{3^q}`, general prime powers, and non-prime-power composites as open, citing Clark–Forrow–Schmitt [14] only for the *first* gap (0 vs second smallest) and noting it is non-optimal for composite `m`.
- **arXiv `1508.06020v2` (Bishnoi–Clark–Potukuchi–Schmitt, *Combinatorica* 2018) HTML (`len=87784`):** inspected — generalizes Alon–Füredi over commutative rings ONLY for grids satisfying **Condition (D)** (no nonzero difference of distinct elements in `A_i` is a zero-divisor). That condition **fails** on `Z_{p^q}` (`q >= 2`) and composite `Z_m`!
- **arXiv API (`2026-12-12T23:22Z–23:24Z`):**
  - `id_list=1404.4852`: latest is `1404.4852v2` (`2014-08-18`).
  - `all:"1404.4852" OR (all:"last gap" AND all:polynomial) OR (all:"Alon-Furedi" AND all:composite)`: `0` hits.
  - `(all:"Schwartz-Zippel" OR all:"Ax-Katz" OR all:"Alon-Furedi") AND (all:"composite" OR all:"Z/m" OR all:"Z_m" OR all:"finite ring" OR all:"prime power")`: `5` hits (`2610.21577v1` EGZ rank-3, `2208.12895v1` Chevalley–Warning/Ax–Katz, `1407.3433v2`, `1404.4852v2`, `math/0608560v1`) — none compute `G(m,n,d)`.
  - `(all:"Reed-Muller" OR all:"minimum weight" OR all:"Alon-Furedi") AND (all:"Z_m" OR all:"prime power" OR all:"modulo m")`: `2612.06746v1` (weight spectra of GRM codes over finite *fields* `F_q`, summary checked), `2605.17022v3` (scalar-residue RM layers over finite *fields* `F_q`, snippets checked), etc. — none treat `Z_m` / `Z_{p^q}`.

### 5. Web Searches (`google_search`, `2026-12-12T23:22Z–23:24Z`)
- `"1404.4852" OR "Surówka" "Regan" "last gap"`
- `"G(m,n,d)" OR "G(m, n, d)" "polynomial" "Z_m" "zeroes" OR "zeros"`
- `"maximum number of zeros" "polynomial" "Z_m" OR "composite modulus" "m^n" "last gap"`
- `"polynomials over Z_m" OR "Z/mZ" "number of zeros" "Alon-Furedi" OR "Alon-Füredi" "last gap" OR "second largest"`
- `"Polynomials Modulo Composite Numbers" "Ax-Katz" "Surówka" OR "Regan"`
- `"minimum weight" OR "minimum Hamming weight" "polynomial" "Z/p^kZ" OR "Z_{p^k}" OR "Z_{p^q}" OR "Z_{p^e}" "degree"`
- `"minimum distance" "Reed-Muller" "Z_{p^k}" OR "Z/p^k" OR "Z_{p^r}" OR "Z_m"`
- `"minimum number of non-zeros" OR "minimum number of nonzero" "polynomial" "Z/p^k" OR "Z/mZ" OR "modulo prime power"`
- `"non-zeros of a polynomial" OR "nonzero values" "Z/p^k" OR "Z/p^s" OR "modulo p^k" "degree"`
- `"Alon-Füredi" OR "Alon-Furedi" "Z/p^k" OR "Z/mZ" OR "prime power" OR "composite" "minimum"`
- `"Bishnoi" "Clark" "Potukuchi" "Schmitt" "prime power" OR "Z/mZ" OR "composite"`
- `"Kós" "Rónyai" OR "Mészáros" "polynomial" "Z/p^k" OR "prime power" "zeros" OR "nonzeros"`
- `"Schwartz-Zippel" "Z_m" OR "Z/mZ" OR "Z/p^kZ" OR "composite modulus" OR "prime power"`
- `"polynomials" "modulo p^k" OR "modulo p^r" OR "modulo m" "maximum number of zeros" OR "minimum number of nonzeros"`
- `"Ax-Katz" "Z/mZ" OR "Z_m" OR "composite" OR "modulo prime power"`
- `"Bhowmik" "Schlage-Puchta" "polynomials" "Z_m" OR "modulo" "zeros"`
- `"Bishnoi" "1508.06020" "ring" OR "Z_m" OR "Z/p^k" OR "composite"`
- `"minimum Hamming weight" "polynomial functions" "Z_m" OR "Z/mZ" OR "Z_{p^k}" OR "residue class"`
- `"Moshkovitz" OR "Gopalan" "modulo" "composite" "zeros" "polynomial"`
- `"Clark" "2017" OR "2018" "Schmitt" "finite ring" OR "zero-divisor" OR "composite"`
- `"Marshall" "Ramage" "polynomials" "principal rings" OR "Z_m" OR "finite rings"`
- `"Alon-Füredi" "Z/p^" OR "Z_{p^" OR "Z/m"`
- `"2612.06746" "Generalized Reed-Muller"`
- `"polynomial functions" "Z_m" "maximum number of zeros" OR "minimum weight"`

## Near Misses & Why They Do Not Settle the Exact Statement
- **Bishnoi–Clark–Potukuchi–Schmitt (2018, *Combinatorica* / `arXiv:1508.06020v2`):** Generalized Alon–Füredi over commutative rings requires Condition (D) (differences of distinct grid elements are non-zero-divisors), which excludes `Z_{p^q}` (`q >= 2`) and composite `Z_m`.
- **Williams–Williams–Wang–Yu (SODA 2015, Lemma 2.2):** Schwartz–Zippel-type bound over `Z_m` (only an upper bound of `d/p_min`, not the exact last gap `G(m,n,d)` — noted as weaker than Alon–Füredi/BCPS in CST #1772).
- **Marshall–Ramage (1975), D. J. Katz, Cao–Wan–Grynkiewicz (`arXiv:2310.15637v1`):** Determine exact `p`-adic *divisibility* of `|Z_m(P)|`, not the exact maximum `< m^n` (`m^n - G(m,n,d)`).
- **Chakrabarti–Dwivedi–Saxena (2024, *J. Symb. Comput.* 102314):** Algorithmic system-solving and modular univariate factoring over Galois rings, not last-gap counting.
- **Singmaster (1974), Kempner (1921), Borodin–Liu–Zhang (2022):** Characterize *null/vanishing* polynomials mod `m` (the ideal `I` where `|Z_m(P)| = m^n`), not the exact last gap `G(m,n,d)` for `|Z_m(P)| < m^n` (note: the falling-binomial basis characterization itself is classical and properly background, whereas `G(m,n,d)` is the target!).
- **`arXiv:2612.06746v1` & `arXiv:2605.17022v3`:** Generalized Reed–Muller weight spectra over finite *fields* `F_q`, not `Z_m` / `Z_{p^q}`.

## Coverage Gaps
- OpenAlex citing-works endpoint rate-limited (`Insufficient budget` on shared IP); DBLP anti-bot challenge not bypassed.
- **Important Gate 3 check:** Paywalled older coding-theory / finite-ring papers (e.g., *Designs, Codes and Cryptography* / *IEEE Trans. IT* / *Finite Fields Appl.* on polynomial functions mod `p^q` or `m`, and `Singmaster 1974` full text) were not inspected in full. If S2/OpenAlex recovers or a specialist check finds a 1990s–2020s theorem computing the minimum Hamming weight of degree-`<= d` polynomial functions `Z_{p^q}^n -> Z_{p^q}`, flag immediately!
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
