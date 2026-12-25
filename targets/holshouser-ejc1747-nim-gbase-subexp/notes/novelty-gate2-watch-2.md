# Gate 2 Novelty Review — `holshouser-ejc1747-nim-gbase-subexp`

- **Reviewer:** `watch-2` (independent of `audit-1` and `check-1`; **`watch-2` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T14:59:26Z` (evidence gathered `2026-12-25T14:58:09Z`–`2026-12-25T14:59:26Z`)
- **Verdict:** **PASS**
- **Target:** Arthur Holshouser and Harold Reiter, *"One Pile Nim with Arbitrary Move Function"*, *The Electronic Journal of Combinatorics* (*E-JC*) **10** (2003), **#N7**, pp. 1–8 (`doi:10.37236/1747`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n7`, diamond OA; no paywalled journal extension), p. 4 conjecture (*"We conjecture that if $g$ is unbounded, then the members of $B_t$ [sic; $B_f$] always grow exponentially."*).
- **Target Claim:** **NO (`DISPROVED`)** — quadratic counterexample $f(n) = n^2$ ($\frac{k^2+1}{4} \le b_k \le k^2$, $\lim b_k^{1/k} = 1$), arbitrarily slow superlinear growth $b_k = o(k \cdot \psi(k))$ for strictly increasing $f$, and sharpness / linearly bounded exponential growth proposition.

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs; `7` substring hits on `nim` (`even-interior-causal-intervals-bd-action-minima`, `minimal-prolific-permutations`, `unimodular-traffic-budgets-for-exact-repair` — all unrelated). **`0` real hits.**
- **`tools/novelty_grep.py`:** `0` lines across `0/702` files (`0.10s`).

## 2. Citation Graph & Sequence Checks
- **`OpenAlex`:** Not queried (`HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`).
- **`Semantic Scholar` (`DOI:10.37236/1747`):** Not re-queried in Gate 2 (author receipt `notes/novelty-audit-1.md` fetched `9/9` citations via `S2 HTTP 200` and inspected `math/0409408`, *E-JC* **13** (2006) `#N7`, `1511.04035`, `1911.00642`, plus Schwenk 1970, Epp–Ferguson 1980, Zieve 1996, and Holshouser–Reiter–Rudzinski 2003).
- **`Crossref` (`10.37236/1747`):** `HTTP 200`, **`is-referenced-by-count=1`**.
- **`OpenCitations` (`OCv2`):**
  - `10.37236/1747`: `HTTP 200`, `n=1` (`doi:10.1216/rmjm/1181069745`, Holshouser & Reiter 2005 *RMJM*).
  - `10.1216/rmjm/1181069745`: `HTTP 200`, `n=0`.
  - `10.37236/1145` (*E-JC* **13** (2006) `#N7`): `HTTP 200`, `n=0`.
- **`OEIS` JSON API (`1,2,4,6,10,14,18,24`):** `HTTP 200`, `count=None` (no sequence entry).

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'10.37236/1747'`, `'Holshouser'`, `'v10i1n7'`, `'One Pile Nim with Arbitrary'` | `rc=0` | `0` / `0` / `0` / `0`. |
| `lefttosolve.com` (`?q=`) | `holshouser`, `10.37236/1747`, `one pile nim arbitrary` | `200` | `holshouser`: `0`; others fuzzy (`2113`/`2899`, top 5 checked unrelated). |
| `hexagonmath.org` | `Holshouser`, `One Pile Nim with Arbitrary` | `200` | `0` / `0`. |
| `zenodo` | `"10.37236/1747"`, `"Holshouser" "Reiter"`, `"One Pile Nim with Arbitrary"` | `200` | `0` / `1762` (unquoted broad) / `0`. |
| `figshare` | `"10.37236/1747"`, `"Holshouser" "Reiter"` | `200` | `5` fuzzy / `0`. |
| `datacite` | `"10.37236/1747"`, `"Holshouser" "nim"` | `200` | `0` / `3` (detail lookup timed out; disclose for G3). |
| `hal` | `"10.37236/1747"`, `"Holshouser" "Reiter"` | `200` | `0` / `1` (`hal-00959055`, *"Two Pile Move-Size Dynamic Nim"*, 2005 — distinct). |
| `GitHub` repos & issues | `"10.37236/1747"`, `"Holshouser" "Reiter" "nim"` | `200` | `0/0` / `0/0`. |
| `arXiv API` | `holshouser`, `takeaway_growth` | `200` | `1` (`1206.5359v2`, unrelated) / `0`. |
| `search_web` | 5 queries (take-away `f(n)=n^2`/quadratic/subexponential, OEIS `1,2,4,6,10,14,18,24`, *Nimlike Games with Generalized Bases*, Holshouser–Reiter `1747` 2004–2026, `site:charlotte.edu`) | OK | Zero prior refutations of the p. 4 exponential-growth conjecture found. |

## 4. Disclosed Residuals (for Gate 3)
1. **`DataCite` `3` hits on `"Holshouser" "nim"`:** detail query timed out (`TimeoutError`); inspect those 3 titles in Gate 3.
2. **Independent `S2` / `RMJM 2005` / `E-JC 2006 #N7` verification:** Gate 2 verified `CR 1`, `OCv2 1/0/0`, `OEIS 0`, and `HAL hal-00959055`, while relying on `notes/novelty-audit-1.md` for `S2 9/9` and the scanned foundational PDFs; Gate 3 should independently re-check `S2` (and `OpenAlex` once reset `~2026-12-26T04:40Z`), `RMJM 2005` (`10.1216/rmjm/1181069745`), and `E-JC 2006 #N7` (`10.37236/1145`).
3. **`DBLP` PoW:** not bypassed. **`watch-2` is excluded from Gate 3 on this target.**
