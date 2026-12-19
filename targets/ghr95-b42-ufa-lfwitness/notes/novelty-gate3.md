# Gate 3 Final Novelty Receipt — `targets/ghr95-b42-ufa-lfwitness`

- **Checked UTC:** `2026-12-12T23:44Z` – `2026-12-12T23:45Z` (independent of Gate 2 by `watch-1` at `#184`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing deterministic `NC` algorithm for `GHR95` Appendix B, Problem B.4.2 (`LFWITNESS`, p. 228; Cho & Huynh, *Inf. Comput.* 97(1):1–22, 1992, `DOI:10.1016/0890-5401(92)90002-w`), nor any lex-first (shortlex or dictionary) `NC^3` counterexample algorithm for `Q`-weighted automata equivalence (`arXiv:2009.01217v1` §5), found across any checked live source. (Prior non-lex-first / minimum-length `NC^3` result is explicitly cited in `PROOF.md`/`TARGET.md` as our own `targets/kiefer-2012-det-nc-counterexample/`, `IIS-C-3486`.)

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `590` files incl. Sweep 4):**
   - Terms: `"LFWITNESS"`, `"lfwitness"`, `"B.4.2"`, `"2009.01217"`, `"Kiefer"`, `"lexicographically first witness"`, `"lex-first"`, `"weighted automaton"`, `"weighted automata"` -> `11` hits, all unrelated except `yancouto` (`lfwitness.md` open) and our own `IIS-C-3486` (`kiefer-2012-det-nc-counterexample`, already scoped & cited!).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"LFWITNESS"`, `"2009.01217"`, `"Kiefer weighted"`: `counts={}`.
   - `"lexicographically first equivalence"`: 5 unrelated reports.
3. **Live `yancouto/p-completeness-compendium` (`lfwitness.md`):** `status: "open"`.
4. **Live GitHub (`gh search code`):**
   - `"LFWITNESS"`: `yancouto/p-completeness-compendium: content/problems/lfwitness.md` (open) + unrelated `carbon-lang`.
   - `'"weighted automata" "lexicographically first"'`: `0` hits.
   - `"2009.01217"`: unrelated numeric hits in `CrocSwap/integer-mult-bounds`.
5. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `query 'all:"LFWITNESS" OR (all:"weighted automata" AND all:"lexicographically") OR (all:"unambiguous finite" AND all:"lexicographically first")'`: `total_results=2` (latest `2611.07781v1` Z-automata, orthogonal).
   - `abs 2009.01217 --no-cache`: sole version `[v1]`.
6. **OpenCitations (`10.1016/0890-5401(92)90002-w`, Cho–Huynh 1992):** `27` citers (unchanged from `watch-2`'s full 27/27 check in `notes/novelty-refresh-2026-12-12.md`).
7. **Live Web Search (`google_search`, 3 queries):**
   - `"LFWITNESS" "NC" OR "P-complete" OR "unambiguous" "witness"`
   - `"weighted automata" "lexicographically first" "counterexample" OR "witness" "NC" OR "Kiefer"`
   - `"2009.01217" OR "Kiefer" "Notes on Equivalence and Minimization of Weighted Automata" "lexicographically" OR "NC"`
   - Confirmed `STACS 2025.61` / `LMCS 2026` covers minimum real rank (not lex-first witness) and `arXiv:2607.00742` covers fine-grained acceptance/equivalence (not lex-first witness).

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
