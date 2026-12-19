# Gate 2 Novelty Receipt — `flm-cs0310034-min-stab-triang`

- **Timestamp (UTC):** `2026-12-13T11:27Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#912`: **ZERO prior `NP`-completeness proofs for Minimum General Crossing Number Triangulation `Cr-Delta(P)`** found across *DCG 2008* **`doi:10.1007/s00454-008-9114-6`** [`CR` `9`, `OC` `9`, **`S2` `39`** — top `25` post-2008 titles inspected!], `TOPP Problem 20`, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,631`], `isitsolved`, `novelty_grep.py`, and web search!)
- **Exact statement checked:** Sándor P. Fekete, Marco E. Lübbecke, & Henk Meijer, *Minimizing the Stabbing Number of Matchings, Trees, and Triangulations*, `arXiv:cs/0310034v3` (Sep 2008) / *SODA 2004* / *Discrete Comput. Geom.* **40**(4):595–621 (2008, `doi:10.1007/s00454-008-9114-6`), §6 p. 23 (`revise.21.08.2008.tex` L1908–1917) & `TOPP Problem 20`: **deciding `Cr-Delta(P) <= K*` for planar integer point sets `P subset Z^2` (over ALL lines in `R^2`) is strongly `NP`-complete**. *(Edge-stabbing number `St-Delta(P)`, general-position point sets, and constant-factor approximations explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`11:21Z`), `novelty_grep.py` (`323` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,631` works):** `0` relevant hits (`RESULTS.md:10471` is `CRA` `1105.0791`; `2611.00253` is shared triangular sides in pseudoline arrangements).
2. **Citation Tracking (`10.1007/s00454-008-9114-6`):**
   - `CR DCG08`: **`9`**, `OC DCG08`: **`9`**, **`S2 DCG08`**: **`39` works** (all `25` most-recent 2008–2026 titles inspected; remaining 14 are older/2008-and-earlier; `attack-b-3` also inspected all post-2014 titles in Gate 1).
   - Notable titles checked: `2602.14625` (Welzl orders), `2209.01147` (discrepancy/matchings), `2002.08198` (Tree Stabbing Number not monotone), *EuroCG 2017* (`Computing Triangulations with Minimum Stabbing Number`: heuristics/axis-parallel polygon `MSPT` only), `2012` IP models, `1701.04529` (equal point separation). None prove `NP`-completeness of general `Cr-Delta(P)`.
3. **Web Search (`google_search`, `11:21Z`):** `0` prior resolutions (`topp.openproblem.net/p20` checked at Gate 1 — still open).

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` returned secondary `429` (`retry after ~411s`) at `11:21Z`; re-run `"0310034"`, `"minimum crossing number triangulation"`, and `repo:open-goat/pequalnp-proofs "0310034"` at Gate 3. (Also note `watch-c-1` Sweep 300 hit `flm-attack/issue (0310034): 2` and `pr: 22` — inspect those hits at Gate 3 to confirm unrelated numeric hashes/PRs!)
- Paywalled *DCG* 2008 final PDF (vs. verbatim `cs/0310034v3`), non-arXiv items among the `39` S2 citers (e.g., *Computing Triangulations with Minimum Stabbing Number* 2017, *2014* thesis), `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
