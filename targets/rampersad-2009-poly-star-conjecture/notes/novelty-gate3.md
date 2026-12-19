# Gate 3 Novelty Receipt — `rampersad-2009-poly-star-conjecture`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#108`)
- **Timestamp (UTC):** `2026-12-12T22:55:31Z` – `2026-12-12T22:56:31Z`
- **Verdict:** **PASS (no prior refutation of the poly-operations Conjecture for poly star found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `447` files):**
   - `.venv/bin/python tools/novelty_grep.py "poly-star" "poly star" "2611.32763" "2411.01314" "PALOMAR-2026-12-03-000115" "neighborhood-overfull" "split graph" --max-per-file 5 --max-total 30` → `11` lines across `8/447` files, **all** for `"split graph"` (`0` hits on `"poly-star"` or `"poly star"`).
   - Earlier `watch-1` queries on `"TR-20071222"`, `"tcs.2009.02.035"`, `"Unique Rational Operations"`, `"Rampersad"`, `"Santean"`, `"Ravikumar"` (`22:31Z` & `22:35Z`): `0` relevant hits.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"poly-star"` (`0` relevant hits; exit code 2 from unrelated `poly`/`star` substring matches). Earlier live queries for `"TR-20071222"`, `"tcs.2009.02.035"`, `"Santean"`, `"Ravikumar"` returned `{}`.
3. **Live GitHub Search (`gh search code`):**
   - `gh search code '"poly star" "state complexity"' --limit 5` → `[]`
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"poly star" OR all:"poly concatenation" OR ...' --max-results 5` → **`total_results: 0`**.
5. **OpenCitations + Crossref Citation Sweep of *TCS* 410 (2009):2431–2441 (`10.1016/j.tcs.2009.02.035`, run by `watch-1` at `22:30Z`):**
   - **4/4** indexed citers resolved (Kutrib–Malcher–Wendlandt *I&C* 2025, Jirásková–Okhotin *TCS* 2019, Jirásková–Okhotin 2018 `hal-01905641v1`, Domaratzki–Salomaa 2011): none address poly star exceeding `U(m, 1)`.
6. **Web Search (`google_search`, 2 queries):**
   - `"poly" "star" "Rampersad" OR "Santean" OR "TR-20071222" "state complexity"`
   - `"poly concatenation" OR "poly star" "L^*" "state complexity"`
   - Result: **0** prior refutations or evaluations of `sc(L^⋄) = 2·3^{m-1} - 1`.

## 2. Near Misses Evaluated

- **Jirásková & Okhotin (`hal-01905641v1`, 2018; *TCS* 798, 2019):** Studies unambiguous operations, notes unique operations remain open, does not address poly star.
- **Kutrib, Malcher & Wendlandt (*I&C* 306, 2025, `10.1016/j.ic.2025.105336`):** Exclusive NFAs (Lemma 4 analog), does not address poly star vs `U(m, 1)`.

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Paywalled full texts of *TCS* 410 (2009, journal diff vs `TR-20071222-1`), *TCS* 798 (2019), and *I&C* 306 (2025), plus non-indexed preprints/theses.
