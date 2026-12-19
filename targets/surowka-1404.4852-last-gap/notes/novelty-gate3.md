# Gate 3 Pre-Reporting Novelty Receipt — `surowka-1404.4852-last-gap`

- **Timestamp (UTC):** `2026-12-12T23:35:15Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-1` (`AUDIT.md`, board #106)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-12T23:25:45Z`, `PASS`)

## Fresh Delta Checks Performed (`2026-12-12T23:34Z–23:35Z`)
1. **Resolved #87 `openai/math` `"last gap"` Check (`23:34Z`, previously HTTP 403):** All `4` hits inspected — `lean/patches/schoenflies-lean-lean4341.patch`, `Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions.../05-triangle.tex`, `Cylinder-amplitudes-and-logarithmic-bridge-length-windows.../09.tex`, `critical-Liouville-quantum-sphere.../05-walls.tex` — all completely unrelated.
2. **`origin/main` Sibling-Session Check (`23:34Z`):** `0` matches in `origin/main:targets/` (only unrelated `regan-2007-stable-sorting-circuits`) and `0` matches in `origin/main:RESULTS.md`.
3. **Refreshed Watch Snapshots (`23:34Z`):** `rg -i -l "1404\.4852|surowka|surówka" watch/snapshots/` -> **0 matches**.
4. **Live `isitsolved.com` Query (`23:34Z`):** `1404.4852`, `Surowka`, `Surówka` -> `0` hits each.
5. **Live `arXiv` API (`2026-12-12T23:34:31Z`):** `id_list=1404.4852` remains `1404.4852v2` (`2014-08-18`); `all:"last gap" AND (all:modulo OR all:polynomial OR all:ring)` -> `0` hits.
6. **Fresh Web Searches & Primary-Source Near-Miss Check (`23:34Z`–`23:35Z`):**
   - `"1404.4852" "last gap" OR "G(m,n,d)" 2026` -> `0` results.
   - `"minimum weight" "polynomial" "Z/p^" OR "Z_{p^" "Reed-Muller" 2025 OR 2026` -> finite-field Reed–Muller papers only (Markov–Borissov `R(4,9)`, projective RM, linearized RM, toric codes).
   - `"Singmaster" "1974" "polynomial functions" "maximum" OR "minimum" OR "zeros"` -> surfaced `arXiv:2302.12637v2` (*Results on Vanishing Polynomials and Polynomial Root Counting*, HTML fetched `len=38932`: `0` hits for `surowka`/`1404`, studies *unbounded-degree* vanishing polynomials over rings of order `p`, `p^2`, and `Z_6`, NOT degree-bounded `G(m,n,d)`!).

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#106) recorded 2 minor non-blocking line-citation/label notes; all lemmas, CRT lifting, degree-2 corollary, and Remarks 1–2 (incl. typo correction `(15,1): 1->5` and Hypothesis 3 disproof) are airtight and verified.

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- OpenAlex citing-works endpoint was rate-limited (`Insufficient budget` on shared IP); DBLP returned an anti-bot challenge (not bypassed); Semantic Scholar returned 1 citing paper (`Chakrabarti–Dwivedi–Saxena 2024`, checked in Gate 2).
- Paywalled older coding-theory / finite-ring papers (e.g., *Designs, Codes and Cryptography* / *IEEE Trans. IT* / *Finite Fields Appl.* on polynomial functions mod `p^q` or `m`, and full text of `Singmaster 1974`) were not inspected in full.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
