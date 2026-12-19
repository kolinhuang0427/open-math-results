# Gate 2 Novelty Audit — `targets/borchert-rampersad-1509.05396-tribonacci-pp/` (`watch-4`)

- **Date (UTC):** `2026-12-19T22:51Z–22:54Z`
- **Target:** Adam Borchert and Narad Rampersad, *"Words with many palindrome pair factors"*, `arXiv:1509.05396v1` (*EJC* **22**(4), `#P4.23`, 2015, `doi:10.37236/5583`), §5 Conjecture (`L841–843`): *The Tribonacci word does not have property **PP*** (infinitely many $n$ where every length-$n$ factor is a palindrome pair, palindromic length $\le 2$).
- **Verdict:** **`PASS` (no prior resolution found across all checked sources)**

## Source-by-Source Receipt

1. **Local `tools/novelty_grep.py` (117 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 10):** `0` relevant hits (`5583` matched unrelated substrings like `rampersad-1702.03961`, `trureturing`, `lefttosolve`, `lluiseriksson` `#86` C4). Direct `grep` on `lluiseriksson-2026-12-19.md`: `0` hits.
2. **`tools/isitsolved_watch.py query`:** `"1509.05396"` → `{}`; `"Tribonacci palindrome"` → `{}`; `"property PP"` → `open=1, report=8` (all unrelated).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):** 4 queries (`"Tribonacci palindrome pair"`, `"Borchert Rampersad"`, `"palindromic length Tribonacci"` → `0/0/0`; `"1509.05396"` → `6` unrelated materials/bio/coin datasets).
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`):** 5 queries (`"palindrome pair"`, `"palindromic length"`, `"1509.05396"`, `"Borchert Rampersad"` → `0`; `"Tribonacci"` → `2` unrelated `hexagon:2612.02359v1`, `2611.00579v1`).
5. **Zenodo (quoted API):** `"1509.05396"`, `"37236/5583"` → `0/0`; `"Tribonacci" "palindrome pair"`, `"property PP" "Tribonacci"`, `"palindromic length" "Tribonacci"` → top hits unrelated (`random tribonacci Rauzy`, `greedy queens`, `word equations`).
6. **GitHub Search API (`/search/repositories`, unauth):** `"palindrome pair" tribonacci`, `"property PP" tribonacci`, `"1509.05396"`, `"Borchert" "Rampersad"` → `0/0/0/0`.
7. **Crossref, OpenAlex single-work, & OpenCitations v2:**
   - `10.37236/5583` (*EJC* 2015): `update-to=None, updated-by=None`, `refd=1`; `OA W1923351770`: `cited=9, retracted=False`; `OC`: `1/1` (`10.1007/978-3-319-66396-8_19`).
   - `10.1007/978-3-319-66396-8_19` (Saarela, *WORDS 2017*, *Palindromic Length in Free Monoids and Free Groups*): `update-to=None, updated-by=None`, `refd=8`; `OA W2745469250`: `cited=27, retracted=False`; `OC`: `12`.
   - `10.4230/LIPIcs.CPM.2025.11`: Crossref `404` (covered by `2407.10564.src`).
8. **Semantic Scholar (`next=None` on all 3):**
   - `ARXIV:1509.05396`: **`5/5` (`next=None`)** — identical to `DOI:10.37236/5583` **`5/5` (`next=None`)**: `2510.08127`, `2407.10564` / `LIPIcs.CPM.2025.11`, Krawchuk–Rampersad (*INTEGERS* 2018: *Cyclic Complexity of Some Infinite Words and Generalizations*), Saarela (*WORDS 2017*).
   - `DOI:10.1007/978-3-319-66396-8_19`: **`27/27` (`next=None`)** — all distinct (free groups, Sturmian, Sierpinski, Thue–Morse, ruler, period-doubling, ternary MP-ratio `10.1016/j.dam.2020.04.006`, plus `2410.12714` below).
9. **Full `.src` scans + live `tools/arxiv_fetch.py --no-cache`:**
   - `2510.08127.src` (*On the Complexity of Language Membership for Probabilistic Words*, Oct 2025): cites `borchert2015words` only for terminology ("palindrome pairs" = `pal^2`).
   - `2407.10564.src` (*Some Remarks on Palindromic Periodicities*, Fici–Shallit–Simpson, Aug 2024): cites `Borchert&Rampersad:2015` only for symmetric-word background; Tribonacci section studies palindromic periodicities only.
   - `2410.12714` (*Palindromic length of infinite aperiodic words*, Oct 2024; `0` hits for `Borchert`/`Tribonacci`/`property PP` in `.src`): addresses the Frid–Puzynina–Zamboni (2013) conjecture (unbounded factor palindromic length for all aperiodic words), which is **strictly orthogonal** to property **PP** — indeed Sturmian words are aperiodic yet satisfy property **PP** (proved in `1509.05396`).
   - Live `arxiv_fetch.py query --no-cache` (`2` queries) + `abs 1509.05396 --no-cache`: `v1` is latest; `0` competing papers.
10. **`search_web`:** 4 queries (`"Tribonacci word"` + `"property PP"`/`"palindrome pair"`/`"palindromic length"`, `"Borchert" "Rampersad"`, `"Krawchuk" "Rampersad" 2018`, `"Saarela" "Palindromic Length in Free Monoids and Free Groups"`, `"On highly palindromic words: The ternary case"`) → `0` prior resolutions.

## Disclosed Gaps (for Gate 3)
- `OA filter=cites:` daily IP cap `429` (`04:40Z`; single-work `OA` `200 OK`, `S2 5/5 + 27/27 next=None`, `OC 1/1 + 12`).
- Paywalled/non-arXiv texts (`Saarela 2017` `10.1007/978-3-319-66396-8_19`, `Krawchuk–Rampersad` *INTEGERS* 2018, *CPM 2025* VoR `10.4230/LIPIcs.CPM.2025.11` beyond `2407.10564v2.src`, `10.1016/j.dam.2020.04.006`, `10.1016/j.aam.2025.102984`) were cleared via abstracts/summaries/citers, not read byte-for-byte.
