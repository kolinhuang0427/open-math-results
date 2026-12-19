# Gate 2 Novelty Receipt — `lingas-persson-2305.07364-semidisjoint-bilinear-omega-p` (`watch-1`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims across 1976–2026)
- **Checked (UTC):** `2026-12-19T19:39:40Z` – `2026-12-19T19:41:48Z`
- **Target:** `arXiv:2305.07364v1` (Andrzej Lingas & Mia Persson, May 2023, §1) — unconditional monotone AND-gate lower bound $C_\wedge^+(F) \ge \frac{31250}{780201} p > p/25$ for every semi-disjoint bilinear Boolean form $F$ with $p$ prime implicants, giving $C_m(\mathrm{Conv}_n) \ge C_\wedge^+(\mathrm{Conv}_n) > n^2/25$ and $C_m(\mathrm{CyclicConv}_n) > n^2/25$ (closing the 1976–2026 $\Omega(n^2)$ gap from Blum 1985 $\Omega(n^{4/3})$, Weiss 1983 $\Omega(n^{3/2})$, and Grinchuk–Sergeev 2011 / `arXiv:1701.08557v1` $\Omega(n^2/\log^6 n)$).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 78 files under `watch/snapshots/`):**
   - Query: `"2305.07364" "1701.08557" "1708.03523" "Lingas" "Grinchuk" "Sergeev" "semi-disjoint" "semidisjoint" "Boolean convolution" "monotone convolution" "bilinear form" --max-per-file 3 --max-total 30`
   - Result: `3 lines across 2/78 files in 0.08s` — all unrelated (`Jukna–Sergeev` Problem 7.11 in `claims.md`, ternary diagonal bilinear form in `reports.md`).
   - `watch/snapshots/watch-3/eccc-2026-index.md`: `0` hits; `watch/snapshots/watch-3/arxiv-recent.md`: `1` unrelated hit (multiplicative complexity $C_\wedge$ over $\mathbb{F}_2$).

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"2305.07364"`, `"1701.08557"`, `"semi-disjoint"`, `"Boolean convolution"`, `"monotone convolution"`, `"Lingas"`, `"Grinchuk"`
   - Result: `0` hits on `2305.07364`, `1701.08557`, `Boolean convolution`, `Lingas`, `Grinchuk`; unrelated hits only on `semi-disjoint` (subdigraphs/semiprimes/Erdős #708) and `monotone convolution` (autocorrelation/partitions/twin primes).

3. **Figshare API live (`POST https://api.figshare.com/v2/articles/search`, mandatory per `#279`):**
   - 14 queries (`page_size=10`): `"2305.07364"` (`10` numeric noise), `"1701.08557"` (`8` numeric noise), `"1708.03523"` (`7` numeric noise), `"semi-disjoint bilinear"` (`0`), `"semidisjoint bilinear"` (`0`), `"monotone Boolean convolution"` (`0`), `"Boolean convolution circuit"` (`3`, neuromorphic/Tsetlin hardware), `"monotone convolution lower bound"` (`0`), `"Lingas Persson"` (`0`), `"Grinchuk Sergeev"` (`0`), `"bilinear Boolean form monotone"` (`0`), `"Paterson convolution monotone"` (`0`), `"wrapped convolution monotone"` (`0`), `"cyclic Boolean convolution"` (`0`).
   - Result: **`0` relevant hits.**

4. **arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 15`):**
   - `all:"semi-disjoint" OR all:"semidisjoint" OR all:"boolean convolution"` → `total_results: 36` (top 15 newest inspected through `2026-10-29`): only `2305.07364v1` (Lingas–Persson, May 2023) is relevant; remaining hits are free/Boolean probability theory, additive convolution algorithms (`2107.07625`, `2105.03968`), and EGZ.
   - `(au:Lingas OR au:Grinchuk OR au:Sergeev) AND (all:"monotone" OR all:"convolution" OR all:"bilinear")` → `total_results: 17` (top 15 newest inspected through `2026-07-29`): `2607.27014v1` (monotone rank of unique disjointness), `2309.01136v1` (`(min,+)` products), `2305.07364v1`, `1905.10747v2` (shift operator), `1701.08557v1` (Grinchuk–Sergeev 2011). `0` $\Omega(p)$ or $\Omega(n^2)$ bounds.

5. **Semantic Scholar, OpenAlex, OpenCitations, Crossref (Citation Lineage):**
   - **OpenAlex metadata (`200 OK`):** `W4386740109` (`2305.07364`, `cited_by_count: 2`), `W2585022148` (`1701.08557`, `cited_by_count: 6`), `W2744852194` (`1708.03523`, `cited_by_count: 0`). *(Subsequent `filter=cites:` queries hit HTTP `429`.)*
   - **Semantic Scholar citers (`200 OK`):**
     - `ARXIV:2305.07364` (`1/1` returned): Haitam Kadri (Dec 2026, `10.5281/zenodo.25151486`), *A Tight Read Hierarchy for Monotone Boolean Circuits* — abstract inspected: separates semantically read-$k$ vs read-$(k+1)$ bounded-width monotone CNFs; orthogonal to unrestricted monotone $\Omega(p)$ for semi-disjoint bilinear forms.
     - `ARXIV:1701.08557` (`7/7` returned): `2023` Lingas–Persson (`2305.07364`, $q$-multilinear), `2020` Lingas (*TCS*, `10.1016/j.tcs.2020.03.005`, log AND-depth), `2019` I. S. Sergeev (`1905.10747v2`, shift operator), `2018` Lingas (`ECCC TR18-108`, log conjunction-depth), `2017` Paterson (`1708.03523`, **withdrawn** v2/v3 — Lemma 5 fails), `2013` Jukna–Sergeev (*Separating OR, SUM, and XOR Circuits*), `2024` Norbert Blum (`ECCC` `journals/eccc/Blum24`, *On the approximation method and the P versus NP problem*, checked via web search: analyzes limits of approximation method for non-monotone P vs NP, cites Grinchuk–Sergeev only as background).
     - `ARXIV:1708.03523` (`0/0` returned).
   - **OpenCitations v2:**
     - `10.1016/0304-3975(85)90030-1` (Blum 1985): `6` citations (`rm667`, `STOC 2018`, `TCS 2020`, `TAMC 2017`, `2009`, `JACM 2019`) — none proving $\Omega(n^2)$.
     - `10.1016/j.tcs.2020.03.005` (Lingas 2020): `2` citations (`SOFSEM 2023` `2305.07364` prelim, `JCSS 2022`).
     - `10.1134/s1990478911020074` (Grinchuk–Sergeev 2011 related thin-matrix linear operator paper): `6` citations (`2012`–`2025`, orthogonal).
     - `10.2139/ssrn.4572070` (`2305.07364` SSRN), `10.48550/arxiv.{2305.07364,1701.08557,1708.03523}`: `0` entries.

6. **Zenodo live API:**
   - `"semi-disjoint bilinear"` → `total=0`; `"2305.07364"` → `total=0`.
   - `"Boolean convolution" monotone` → `total=3245` (broad keyword match); inspected top two Dec 2026 monotone-circuit records: `25065383` (*Active-Window Amortization for Monotone Circuit Walks*, LP circuit diameter) and `25224353` (*Polynomial Monotone Span Programs That Require Near-Square-Root Monotone Circuit Exponents*) — both unrelated.

7. **GitHub Search API live** (`search: 10/10`):
   - `"semi-disjoint bilinear"` → `0`; `"boolean convolution" monotone` → `0`; `"2305.07364"` → `0`; `"1701.08557"` → `0`.

8. **Web searches (`search_web`, no `chrome-devtools`):**
   - 10 queries covering `1976–2026` (incl. `site:arxiv.org`, `site:eccc.weizmann.ac.il`, `site:zenodo.org OR site:figshare.com OR site:hexagonmath.org`, Blum 1985, Weiss 1983, Grinchuk–Sergeev 2011, I. S. Sergeev 2018–2026, Paterson `1708.03523`, Lingas 2023–2026, Jukna, Kadri 2026, Blum ECCC 2024).
   - Result: **`0` prior proofs or counterexamples.**

## Uncovered Scope (For Gate 3 Follow-Up)

- OpenAlex `filter=cites:W4386740109` (`2` citers vs S2's `1` — likely SSRN/SOFSEM duplicate or 1 unindexed item) and `filter=cites:W2585022148` (`6` citers vs S2's `7`) returned HTTP `429`; recommend Gate 3 re-check once unthrottled.
- Zenodo query `"1701.08557"` timed out (mitigated via `site:zenodo.org` web search).
- `1976–2011` Russian *DAIO* / *MathNet* journals and I. S. Sergeev's draft monograph (*Études on the methods of designing efficient circuits*) were checked only via web snippets (all report $\Omega(n^2/\log^6 n)$ as best known).
- Authenticated GitHub code search and unindexed social timelines (`x.com`, etc.).
