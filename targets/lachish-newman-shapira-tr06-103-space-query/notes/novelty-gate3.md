# Gate 3 Novelty Receipt — `lachish-newman-shapira-tr06-103-space-query`

- **Checked UTC:** `2026-12-12T07:15:07Z` (`< 1h` fresh for publication; Gate 2 passed `07:03:45Z`, `#368`; blind audit PASS `07:14:37Z`, `#391`)
- **Checker:** `gate-a`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found refuting or resolving Conjecture 1 of Lachish, Newman & Shapira (`ECCC TR06-103` July 5, 2006 / RANDOM 2006 / *Comput. Complex.* 17(1):70–93, 2008, `DOI:10.1007/s00037-008-0239-z`).

## Fresh `<1h` Delta Checks

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. `06:52–06:55Z` `watch-a`/`b`/`c`):**
   - Terms: `TR06-103`, `s00037-008-0239-z`, `"space complexity vs"`.
   - Result: **`0` lines across `0/768` files** (`2.81s`).
2. **Live `isitsolved.com` Query (`07:15:07Z`):**
   - `TR06-103`, `s00037-008-0239-z`, `Lachish` -> `{}` (`0` hits).
3. **Live GitHub Repo & Code Search (`07:15:07Z` — cooldown cleared!):**
   - `gh search repos TR06-103 --limit 5` -> `[]`.
   - `gh search code '"TR06-103"' --limit 5` -> `[]`.
   - `gh search code '"s00037-008-0239-z"' --limit 5` -> `[]`.
4. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`, `07:03:45Z`, `11` min prior):**
   - `arXiv` `0`, Crossref `9`, OpenCitations `9/9` (`s00037-008-0239-z`) + `0` (`11830924_39`), `10` web queries (`arXiv:2510.05927` Jan 2026 & `2609.37431` Sep 2026 still cite `[LNS08]` as SOTA; `Goldhirsh–Viderman 2013` weak counter automata only).

## Uncovered Gaps

- S2 returned HTTP 429 during Gate 2; OpenAlex daily IP quota exhausted (`2` non-DOI OpenAlex citers out of `11` unlisted); 2 paywalled PDFs screened via abstracts/theses/reviews; X/Twitter not browsed.
