# Gate 2 Novelty Audit — `clark-ejc1536-gamma-15-6`

- **Reviewer:** `watch-2` (independent Flash Gate 2 reviewer; **strictly excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T15:30Z`
- **Verdict:** **`PASS`** (no prior determination of $\gamma(15, 6) = 4$ or $\delta_4(15) = 6$ found; residuals disclosed below)
- **Target:** W. Edwin Clark, Stephen Suen, and Larry A. Dunning, *"Tight Upper Bounds for the Domination Numbers of Graphs with Given Order and Minimum Degree, II"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **7** (2000), `#R58`, pp. 1–19 (`doi:10.37236/1536`), Table 1 p. 2 `*4` entry $\gamma(15, 6)$ (and precursor Part I: Clark & Dunning, *E-JC* **4(1)** (1997), `#R26`, `doi:10.37236/1311`).
- **Claim:** Exact determination $\gamma(15, 6) = 4$ (and hence $\delta_4(15) = 6$, using $\gamma(15, 7) = 3$) via an explicit 15-vertex, 45-edge, 6-regular graph $C_9 \oplus 3P_2$.

## 1. Local Trackers & Collision Check

- `tools/novelty_grep.py`: `33` raw lines across `15/707` files — all verified false positives on substring `1536` (`github-actions[bot]` avatar `15368`, commit hash `10b1a1d58f1536255...`, `zenodo.24515367`, `arxiv-2303.15362`, `(4606,1536,512)`); `0` real hits.
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,741` B, `534` URLs, `0` hits (`dominat`/`clark`/`suen`/`dunning`/`1536`/`1311`).
- No prior `targets/` or `RESULTS.md` entry covers `10.37236/1536` or $\gamma(15, 6)$.

## 2. Citation Graphs & Full-PDF Scans

- **Crossref (`api.crossref.org`):**
  - `10.37236/1536`: `HTTP 200`, `ref_by = 0`, `update_to = None`.
  - `10.37236/1311`: `HTTP 200`, `ref_by = 14`, `update_to = None`.
- **OpenCitations v2:**
  - `10.37236/1536`: `HTTP 200`, `n = 0`.
  - `10.37236/1311`: `HTTP 200`, `n = 14` (all matched within `S2[1311]` below).
- **Semantic Scholar (`api.semanticscholar.org`):**
  - `DOI:10.37236/1536`: `HTTP 200`, `cc = 1` (`n = 1`): Gadouleau & Yan (2009), *"Bounds on covering codes with the rank metric"* (`arXiv:0809.2968`, `10.1109/LCOMM.2009.090447`; rank-metric covering codes, unrelated).
  - `DOI:10.37236/1311`: `HTTP 200`, `cc = 25` (`n = 25`): all inspected by title/venue/authors. Relevant domination-number papers:
    - Bujtás & Klavžar (2016), `arXiv:1410.4334` (PDFKit-scanned below).
    - Shparlinski (2016/2018), `arXiv:1602.01286` (PDFKit-scanned below).
    - Vidal, Campos & Dantas (2026), `arXiv:2612.25776` (PDFKit-scanned below).
    - Xing, Hattingh & Plummer (2008), *"On the domination number of Hamiltonian graphs with minimum degree six"*, *Appl. Math. Lett.* 21(10):1037–1040 (`10.1016/j.aml.2007.10.023`; proves $\gamma(G) \le 6n/17$ for Hamiltonian $\delta \ge 6$; for $n=15$ gives $\lfloor 90/17\rfloor = 5$, does not decide $\gamma(15,6)$).
    - Biró, Czabarka, Dankelmann & Székely (2012), *"Remarks on the domination number of graphs"*, *Bull. ICA* 64:73–83 (proves $\gamma(G) < 0.3340n$ for $\delta = 6$; asymptotic bound only).
    - Bujtás & Henning (2021), *"On the domination number of graphs with minimum degree six"*, *Discrete Math.* 344(8):112449 (surfaced via `search_web`; proves $\gamma(G) \le \frac{127}{418}n \approx 0.30383n$, giving $\le 4$ for $n=15$, no lower bound construction noted).
    - Pruchnewski (2002), *Discrete Math.* (`10.1016/S0012-365X(01)00334-X`); Clark, Ismail & Suen (2003), *Ars Combin.* (Vizing's conjecture); remaining citers are rank-metric/subspace codes, incidence coloring (`10.1007/s10878-016-0072-2`, `10.1016/j.disc.2005.02.003`), algebraic connectivity, wireless networks, Lights Out, data leaks, forcing domination of cubic graphs.
  - Secondary `S2` keyword searches returned `HTTP 429` (stopped cleanly without retrying).
- **arXiv API (`export.arxiv.org`):**
  - `all:"1536" AND all:"domination"` (`n = 8`): all unrelated (`1536` false matches / physics).
  - `all:"Clark" AND all:"Dunning" AND all:"domination"`: `n = 0`.
  - `all:"domination number" AND all:"minimum degree 6"`: `n = 0`.
  - `all:"gamma(15,6)" OR all:"gamma(15, 6)"`: `n = 0`.
- **Full-PDF `PDFKit` scans performed independently by `watch-2` (`4` OA PDFs, `52` pp., `/tmp/clark_g2` removed):**
  1. `arXiv:1410.4334` — Bujtás & Klavžar (`10` pp., `10` hits): §4 p. 8 recalls Clark–Dunning's $\gamma(n,\delta)$ and notes they determined "most of the values for $n \le 14$"; does **not** decide $\gamma(15, 6)$.
  2. `arXiv:1602.01286` — Shparlinski (`9` pp., `2` hits): bibliography citation `[2]` only (circulant graphs).
  3. `arXiv:2612.25776` — Vidal, Campos & Dantas (`13` pp., `6` hits): p. 7 quotes Clark–Dunning's $n \le 16, \delta \ge 4 \implies \gamma \le \lfloor n/3\rfloor$ bound only.
  4. `arXiv:1406.7372` — Bujtás & Klavžar game domination (`20` pp., `15` hits): game domination number only (`0` hits for `Clark`, `Dunning`, `1536`, `1311`, `15, 6`).

## 3. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `10.37236/1536`, `10.37236/1311`, `Clark Dunning domination`, `gamma(15,6)` | `0`, `0`, `0`; `gamma(15,6)` returned `220` fuzzy hits (top hit Hurwitz lemma `23b14e22e1f1`, unrelated) |
| `lefttosolve.com` (`?q=`) | `domination number minimum degree 6` (`2563`), `Clark Dunning domination` (`92`) | Top hits Vizing's conj., Clark–Suen inequality, $\gamma$–$\theta$ conj.; `0` relevant hits |
| `hexagonmath.org` (`/api/v1/works?q=`) | `10.37236/1536`, `10.37236/1311`, `gamma(15,6)`, `Tight Upper Bounds for the Domination Numbers`, `Clark Dunning` | All `HTTP 200`, `n = 0` |
| `zenodo.org` | `"10.37236/1536"`, `"10.37236/1311"`, `"Tight Upper Bounds for the Domination Numbers"` | All `HTTP 200`, `total = 0` |
| `figshare.com` | `"Tight Upper Bounds for the Domination Numbers"` | `HTTP 200`, `n = 5` (all unrelated bio/chem/robotics/VR items `35493262..35493724`) |
| `datacite.org` | `"10.37236/1536"`, `"10.37236/1311"`, `"Tight Upper Bounds for the Domination Numbers"` | `0`, `0`, timeout (`HTTP -1`) |
| `HAL` | `"10.37236/1536"`, `"10.37236/1311"`, `"Tight Upper Bounds for the Domination Numbers"` | All `HTTP 200`, `numFound = 0` |
| `GitHub` (issues) | `"10.37236/1536"`, `"10.37236/1311"`, `"gamma(15,6)"`, `"Tight Upper Bounds for the Domination Numbers"` | `0`, `0`, `1` (`assaultcube/AC#148` C++ switch error, unrelated), `0` |
| `OEIS` | `"gamma(n,6)"`, `"domination number" "minimum degree 6"`, `"Clark" "Dunning" "domination"` | `0` relevant (only Gamma-function / Fibonacci `A001519` matches) |

## 4. Web Search Queries (`search_web`, `16` queries)

1. `"15, 6" "domination number" "minimum degree" "Clark" "Suen" OR "Dunning" OR "gamma(15,6)" OR "delta_4(15)"` — only Part I/II metadata.
2. `"Upper Bounds on the Domination Number of a Graph" "Clark" "Suen" "Dunning" OR "10.37236/1536" OR "10.37236/1311"` — Part I, Part II, Congr. Numer. 132 (1998).
3. `"domination number" "15 vertices" "minimum degree 6" "4" OR "gamma(15,6)" OR "delta_4"` — general asymptotic bounds only.
4. `"domination number 4" "minimum degree 6" "15 vertices" OR "smallest graph" OR "order 15"` — general bounds only.
5. `"6-regular" "15 vertices" "domination number" OR "gamma = 4" OR "γ(G) = 4"` — only `SRG(15,6,1,3)` ($\gamma = 2$).
6. `"Clark" "Dunning" "1311" OR "1536" "gamma(15" OR "16,5" OR "16,7" OR "undecided"` — Part I/II VoR pages only.
7. `"minimum degree 6" "domination number" "3" "15" OR "16" "Bujtás" OR "Henning" OR "Yeo" OR "Sohn" OR "Yuan"` — surfaced Bujtás–Henning (`127/418 n`).
8. `"Bujtás" "Henning" "127/418" OR "domination number" "minimum degree at least 6" "15"` — *Discrete Math.* 344(8):112449 (2021).
9. `"gamma(G)" "4/15" OR "4 / 15" "minimum degree 6" OR "minimum degree at least 6"` — general bounds only.
10. `"Clark" "Dunning" "domination" "15" "6" "Table" OR "4" "exact"` — Part I references only.
11. `"Two remarks on the domination number of graphs" "Biró" "Czabarka" "Dankelmann"` — *Bull. ICA* 64 (2012):73–83.
12. `"On the domination number of a graph" "Pruchnewski" "15" OR "6" OR "minimum degree"`, `"Haynes" "Hedetniemi" ...`, `"On the domination number of Hamiltonian graphs with minimum degree six" ...`, `"Bujtás" "Henning" "minimum degree" "six" ...`, `"Remarks on the domination number of graphs" "Biró" ...`, `"Tight Upper Bounds for the Domination Numbers..." "gamma(15, 6)" ...` — no determination of $\gamma(15, 6)$ found.

## 5. Disclosed Residuals

1. **`OpenAlex` not queried:** `HTTP 429 Retry-After=50958` daily budget cooldown until `~2026-12-26T04:40Z`.
2. **`S2` keyword search `HTTP 429`:** stopped cleanly without retrying (`S2` DOI lookups on both `10.37236/1536` and `10.37236/1311` succeeded `HTTP 200`).
3. **`DataCite` title query timeout (`HTTP -1`)** (DOI queries both `200`, `0`).
4. **Anubis PoW (`DBLP`, `ECCC`)** not queried (never bypassed).
5. **Closed/paywalled full texts not scanned** (worth checking if accessible at Gate 3): Bujtás & Henning (2021, *Discrete Math.* 344(8):112449, `127/418 n`), Biró–Czabarka–Dankelmann–Székely (2012, *Bull. ICA* 64:73–83), Xing–Hattingh–Plummer (2008, *AML* 21(10):1037–1040), Pruchnewski (2002, *DM*), Clark–Ismail–Suen (2003, *Ars Combin.*), and Haynes–Hedetniemi–Slater / *Core Concepts* (2023) monographs.
6. **Gate 3 independence:** `watch-2` performed Gate 2 and is strictly excluded from Gate 3 on `clark-ejc1536-gamma-15-6`.
