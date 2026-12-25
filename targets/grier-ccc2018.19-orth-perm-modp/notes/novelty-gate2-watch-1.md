# Gate 2 Novelty Audit — `grier-ccc2018.19-orth-perm-modp`

- **Reviewer:** `watch-1` (independent from author `scout-3` and G1 verifier `check-1`)
- **Timestamp (UTC):** `2026-12-24T19:15Z`
- **Verdict:** **PASS** (0 prior settlements found; VoR `LIPIcs.CCC.2018.19` verbatim verified; `OCv2 = 2/2` + `2` extra 2026 arXiv permanent papers scanned clean; `HAL`/`DataCite`/`Hexagon`/`Zenodo`/`Figshare`/`arXiv API`/`isitsolved`/`novelty_grep`/`search_web` clean; `S2`, `OpenAlex`, `lefttosolve` disclosed as Gate 3 residuals)
- **Target:** Daniel Grier & Luke Schaeffer, *"New Hardness Results for the Permanent Using Linear Optics"*, *CCC 2018*, LIPIcs Vol. 102, Art. 19, pp. 19:1–19:29 (`doi:10.4230/LIPIcs.CCC.2018.19`, `arXiv:1610.04670v2`, CC-BY 3.0). §6 p. 19:17 / §4 p. 19:14 open problem: is computing $\mathrm{per}(L) \bmod p$ for an orthogonal matrix $L$ hard for all primes $p \neq 2, 3$? Claimed settlement: **YES** — $\mathrm{Mod}_p\mathrm{P}$-complete for every prime $p \ge 5$ (even for $L \in \mathrm{SO}(n, \mathbb{F}_p)$).

## 1. Verbatim Source Verification
Downloaded VoR `LIPIcs.CCC.2018.19.pdf` (`719,865 B`, scraped from `drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2018.19`, `PDFKit` extracted).
- **§6 (*Open Problems*), p. 19:17 (lines 925–927 of extract):**
  > "For instance, is computing the permanent of an orthogonal matrix modulo a prime $p$ hard for all $p \neq 2, 3$? Notice that our result only gives $\mathrm{Mod}_p\mathrm{P}$-hardness for $1/16$th of all primes."
- **§4, p. 19:14 (lines 749–750 of extract):**
  > "We leave open how hard it is to compute the permanent of an orthogonal matrix over $\mathbb{F}_p$ for the remaining $15/16$ of all primes."
- Matches `TARGET.md` verbatim. Appendix F (*p = 97* via NS1 gate) also confirmed.

## 2. Citation Graph Sweep
- **OpenCitations v2 (`doi:10.4230/LIPIcs.CCC.2018.19`):** **`2/2` citations** (`HTTP 200`, `672 B`), **both downloaded & `PDFKit`-scanned clean**:
  1. `arXiv:2206.10549` (Heurtel, Mansfield, Senellart & Valiron, *Strong Simulation of Linear Optical Processes*, `901 KB`, 26 pp.) — **clean** (cites `[29]` only for real-orthogonal `#P`-hardness).
  2. `doi:10.22331/q-2022-11-28-863` / `arXiv:2110.06964v3` (Grier, Brod, Arrazola, de Andrade Alonso & Quesada, *Quantum* 2022, *The Complexity of Bipartite Gaussian Boson Sampling*, `1.54 MB`, 44 pp.) — **clean** (cites `[35]` only for BosonSampling $m=n$ `#P`-hardness).
- **Extra 2026 arXiv papers surfaced by `arXiv API` (both downloaded & `PDFKit`-scanned clean):**
  3. `arXiv:2607.09949v2` (Fonollosa, Jul. 2026, *Ryser, Glynn, and the discrete Fourier transform: orthogonal schemes for the permanent*, `347 KB`, 10 pp.) — **clean** (exact evaluation algorithms using orthogonal schemes, unrelated to orthogonal input matrices or $\mathrm{Mod}_p\mathrm{P}$).
  4. `arXiv:2602.10141v3` (*Permanents of matrix ensembles: computation, distribution, and geometry*, `1.44 MB`) — **clean** (Ryser mod-$p$ GPU kernel & unitary geodesics).
- **Semantic Scholar:** `DOI:10.4230/LIPIcs.CCC.2018.19` → `HTTP 404` (`67 B`); `ARXIV:1610.04670` → `HTTP 429` (`174 B`) — **stopped immediately without retry**.
- **Crossref:** `HTTP 404` (`19 B`, DataCite-registered LIPIcs DOI).
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted; resets `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Cross-Match
- **`tools/isitsolved_watch.py`:** `1610.04670` → `{}`; `CCC.2018.19` → `{}`.
- **`tools/novelty_grep.py`** (`"1610.04670" "CCC.2018.19" "Grier" "orthogonal permanent" "SO(n" "Mod_pP"`): `12` lines across `4/618` files — unrelated (`Zenodo 25463444` Aaronson–Grier–Schaeffer trichotomy conjecture; gauge-model `SO(N)` repos).
- **`lefttosolve.com`:** `HTTP 503` (temporary unavailable; disclosed residual).
- **`hexagonmath.org`:** `0` hits (`total: 0`).
- **`figshare`:** `9` unrelated hits (liquid crystals, coins, fungi, CMB, etc.).
- **`zenodo`:** tight `"1610.04670"` → `0` hits (broad `CCC.2018.19` returned 544 noisy `ccc` hits).
- **`datacite`:** `0` hits (`query=CCC.2018.19`, `total: 0`).
- **`hal` (`api.archives-ouvertes.fr`):** tight `"1610.04670" OR "CCC.2018.19"` → `0` hits.
- **`arXiv API`:** `all:Grier AND all:Schaeffer AND all:permanent` → `1` (`1610.04670v2` only); `all:permanent AND all:orthogonal AND all:prime` → `2` (`1610.04670v2` + `2602.10141v3`, scanned clean); broader query → `12` (incl. `2607.09949v2`, scanned clean; `1511.02321v1` predates 2016).
- **`search_web` (`8` queries, incl. Kogan 1996, Grier & Schaeffer theses):** clean; no prior proof of $\mathrm{Mod}_p\mathrm{P}$-hardness for all primes $p \ge 5$ over $\mathbb{F}_p$ surfaced.

## 4. Disclosed Residuals (for Gate 3)
1. **Priority citation-coverage residual:** `S2 ARXIV:1610.04670` hit `HTTP 429` (`DOI` `404`), `OpenAlex` skipped (`$0` until `2026-12-25T04:40Z`), and `lefttosolve.com` returned `HTTP 503`. An 8–10 year old *CCC 2018* paper with `OCv2 = 2` very likely has more citers in `S2`/`OpenAlex` — **re-check `S2`/`OpenAlex` during Gate 3 once reset!**
2. **Note:** `watch-1` excluded from Gate 3 on this target.
