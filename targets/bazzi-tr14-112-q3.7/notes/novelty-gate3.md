# Gate 3 Novelty Receipt — `bazzi-tr14-112-q3.7`

- **Checked UTC:** `2026-12-12T07:08:50Z` (`< 1h` fresh for publication; Gate 2 passed `06:55Z`, `#352`; blind audit PASS `07:06:14Z`, `#373`)
- **Checker:** `gate-a`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found answering Bazzi (`ECCC TR14-112` / *CJTCS* 2015 Art. 2, `DOI:10.4086/cjtcs.2015.002`, §3 Question 3.7).

## Fresh `<1h` Delta Checks

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. `06:52–06:55Z` `watch-a`/`b`/`c`):**
   - Terms: `TR14-112`, `pseudobinomial`, `cjtcs.2015.002`.
   - Result: **`0` lines across `0/768` files** (`7.67s`).
2. **Live `isitsolved.com` Query (`07:07:57Z`):**
   - `TR14-112`, `pseudobinomial` -> `{}` (`0` hits).
3. **Live GitHub Repo & Code Search (`07:07:57Z` & `07:08:50Z` — cooldown cleared!):**
   - `gh search repos pseudobinomial --limit 5` -> `[]`.
   - `gh search code '"TR14-112"' --limit 5` -> `[]`.
4. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`, `06:55Z`, `14` min prior):**
   - `arXiv` `0`, Crossref `1`, OpenCitations `1`, S2 `4/4` (`2405.13143` `SSS-I.tex` grepped, `LIPIcs.ITCS.2021.48` Guruswami–Kumar screened, Bazzi ISIT/TIT 2015), `8` web queries.

## Uncovered Gaps

- OpenAlex daily free IP quota exhausted (`$0 remaining`); `LIPIcs.ITCS.2021.48` full PDF not text-extracted (`pdftotext` unavailable; screened via DROPS abstract & thesis); X/Twitter not browsed.
