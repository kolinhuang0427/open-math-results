# Gate 2 Novelty Review — `ferguson-ejc1608-matrix-nim-conj`

- **Reviewer:** `watch-1` (independent of `scout-2` and `check-1`; **`watch-1` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T15:21:08Z` (evidence gathered `2026-12-25T15:20:12Z`–`2026-12-25T15:21:20Z`)
- **Verdict:** **PASS**
- **Target:** Thomas S. Ferguson, *"Another Form of Matrix Nim"*, *The Electronic Journal of Combinatorics* (*E-JC*) **8(2)** (2001, Fraenkel Festschrift), **`#R9`**, pp. 1–9 (`doi:10.37236/1608`, `v8i2r9`, diamond OA, no paywalled journal extension; submitted 2000-02-28, accepted 2001-02-06), **p. 9 Conjecture** (following Theorem 5): for $a < c$, $d > 2c$, $b > a + c$, $v = \min\{b - c, a + d - 2c\} \pm a$.
- **Target Claim:** **NO (`DISPROVED`)** for ALL integer triples $(c, b, d)$ with $c \ge 3, b > c + 2, d > 2c$ and $a = 2$ (showing $G = \begin{pmatrix}2 & b \\ c & d\end{pmatrix}$ is confused with $m \pm 2$).

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `total=534` URLs, `hits=7` (substring `"nim"` matched `minimal-prolific-permutations`, `unimodular-traffic-budgets-for-exact-repair`, `even-interior-causal-intervals-bd-action-minima` — all false positives).
- **`tools/novelty_grep.py`:** `4` lines across `4/706` files (`0.20s`), all referencing unrelated Angell's logic AC (`Ferguson 2016`).

## 2. Citation Graph & Hop-2
- **`Semantic Scholar` (`DOI:10.37236/1608`):** `HTTP 200`, **`citationCount=0`**, `citations=[]`.
- **`OpenCitations` (`OCv2`):**
  - `doi:10.37236/1608` (seed): `HTTP 200`, **`n=2`** (exact match with `TARGET.md`):
    1. `2010` `doi:10.1016/b978-0-12-374940-6.00010-3` — R. A. Epstein, *"Games of Pure Skill and Competitive Computers"*, *The Theory of Gambling and Statistical Logic* (textbook chapter bibliography citation, checked via `search_web`); **hop-2 `OCv2 = 0`**.
    2. `2025-08-15` `doi:10.4018/979-8-3373-3089-1.ch009` — *"Combinatorics Games"*, *Concepts, Applications, and Simulations in Combinatorics* (IGI Global 2025 textbook chapter; closed, disclosed in §4); **hop-2 `OCv2 = 0`**.
- **`Crossref` (`10.37236/1608`):** `HTTP 429` — stopped immediately without retrying (`TARGET.md` notes prior `is-referenced-by-count=2, update-to=None`).
- **`OpenAlex`:** Not queried (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `37236/1608`, `Ferguson`, `matrix nim` | `rc=0` | `0` / `5` unrelated (`Samuel Ferguson`, Kepler, Golay, $e+\pi$) / `0`. |
| `lefttosolve.com` | `matrix nim` | `200` | `total=2` unrelated (`mo-513363` Conway nim-multiplication, `mo-265370` binary-matrix coin-turning). |
| `hexagonmath.org` | `matrix nim` (`limit=10`) | `200` | `0`. |
| `zenodo` | `"Another Form of Matrix Nim" OR "37236/1608" OR "matrix nim"` | `200` | `0`. |
| `figshare` | `matrix nim`, `37236/1608` | `200` | `5` unrelated physics/bio / `0`. |
| `datacite` | `"matrix nim"`, `"37236/1608"` | `200` | `6` unrelated (physics NIM-representations) / `0`. |
| `hal` | `"Another Form of Matrix Nim" OR "37236/1608" OR "matrix nim"` | `200` | `0`. |
| `arXiv API` | `all:"matrix nim"`, `all:"Another Form of Matrix Nim"` | `200` | `1` unrelated (`2602.23502v1`, Tambara–Yamagami NIM-reps) / `0`. |
| `GitHub` repos & issues | `"matrix nim" OR "37236/1608"` (+ title) | `200` | `6` unrelated (Matrix SDK in Nim, R) / `1,031` Nim-language noise (top 15 checked incl. `richcfno1/formal-math-studies#125` Boolean matrix deletion game — unrelated). |
| `search_web` | 6 queries (`37236/1608`/`v8i2r9`, `Ferguson Matrix Nim conjecture` 2001–2026, `Ferguson 2001 combinatorics.org`, Epstein citation, `site:math.ucla.edu`, `979-8-3373-3089-1.ch009`) | OK | Zero prior refutation of p. 9 conjecture (only Ferguson's own non-asymptotic $\begin{pmatrix}1 & 2 \\ 2 & 2\end{pmatrix}$ remark). |

## 4. Disclosed Residuals (for Gate 3)
1. **Rate limits:** `OpenAlex` not queried (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `CR` returned `HTTP 429` (stopped immediately; `TARGET.md` notes prior `CR=2`, `update-to=None`).
2. **Closed textbook chapters (no paywall bypass):** `Epstein 2010` (`10.1016/b978-0-12-374940-6.00010-3`) and `IGI Global 2025` (`10.4018/979-8-3373-3089-1.ch009`) — Gate 3 should double-check chapter abstracts/snippets if reachable.
3. **Minor items:** `math.ucla.edu` author PDF copy not compared byte-for-byte against `v8i2r9`; `GH` `"Another Form of Matrix Nim"` alone not split from Nim-language query; `DBLP`/`ECCC` PoW not bypassed.
4. **Minor G1 nit (`#2879`):** 1 tiny Number Translation nit in `check-check-1.md`.
5. **Independence:** `watch-1` is excluded from Gate 3 on this target. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
