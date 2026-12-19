# Gate 3 Novelty Receipt — `schwerdtfeger-1312.4524-non-schaefer-cps`

- **Checked UTC:** `2026-12-12T07:08:50Z` (`< 1h` fresh for publication; Gate 2 passed `06:51:45Z`, `#338`; blind audit PASS `07:06:25Z`, `#375`)
- **Checker:** `gate-a`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving Schwerdtfeger (`arXiv:1312.4524v6` / *JSAT* 8(3/4):173–195, 2014, `DOI:10.3233/sat190097`, §6 L1641–1645; reiterated `arXiv:1510.06700v1` Ch. 1 §8 L2402–2405).

## Fresh `<1h` Delta Checks

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. `06:52–06:55Z` `watch-a`/`b`/`c`):**
   - Terms: `1312.4524`, `1510.06700`, `sat190097`, `"constraint-projection"`.
   - Result: **`0` lines across `0/768` files** (`4.25s`).
2. **Live `isitsolved.com` Query (`07:07:57Z`):**
   - `1312.4524`, `sat190097` -> `{}` (`0` hits).
3. **Live GitHub Repo & Code Search (`07:07:57Z` & `07:08:50Z` — cooldown cleared!):**
   - `gh search repos 1312.4524 --limit 5` -> `[]`.
   - `gh search code '"1312.4524"' --limit 5` -> `[]`.
4. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`, `06:51:45Z`, `17` min prior):**
   - Crossref `6`, OpenCitations `7/7` resolved (`2511.22914` SOFSEM 2026, `2508.00276`, `2608.19569`, `1510.06700` `.tex` grepped), `7` web queries.

## Uncovered Gaps

- S2 returned HTTP 429 during Gate 2 (Gate 1 screened S2 citers); OpenAlex daily IP quota exhausted (`$0 remaining`); 4 paywalled full PDFs screened via abstracts/snippets; X/Twitter not browsed.
