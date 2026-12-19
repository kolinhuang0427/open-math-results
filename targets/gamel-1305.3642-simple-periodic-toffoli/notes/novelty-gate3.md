# Gate 3 Novelty Receipt — `gamel-1305.3642-simple-periodic-toffoli`

- **Checked UTC:** `2026-12-12T06:54:30Z` (`< 1h` fresh for publication; Gate 2 passed at `2026-12-12T06:45Z`, `#332`; blind audit PASS at `2026-12-12T06:51:57Z`, `#339`)
- **Checker:** `gate-a`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving Gamel & James (`arXiv:1305.3642v3` / *QIC* 14(9&10):0763–0776, 2014, `DOI:10.26421/qic14.9-10-4`, `periodic.tex` L436–441).

## Fresh `<1h` Delta Checks

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. fresh `watch-a` `06:26Z`, `watch-b` `06:25–06:32Z`, and `watch-c` `06:52Z` `discovered/` with `513` repos & `1,606` watchlist sources):**
   - Terms: `1305.3642`, `qic14.9-10-4`, `monoperiodic`, `"simple periodic"`.
   - Result: **`0` lines across `0/768` files** (`3.90s`).
2. **Live `isitsolved.com` Query (`06:52:41Z`):**
   - `.venv/bin/python tools/isitsolved_watch.py query --no-fail 1305.3642 qic14.9-10-4` -> `{}` (`0` hits).
3. **Live `gh search repos` (`06:52:41Z`):**
   - `gh search repos 1305.3642 --limit 5 --json fullName` -> `[]`.
4. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`, `06:45Z`, `9` min prior):**
   - Crossref `0`, S2 DOI `0`, S2 arXiv `2/2` (`1310.6446` `ShorCompiled.tex` grepped + Gamel 2014 PhD thesis), `arXiv` API queries, 7 web queries (only Yaşar 2025 Gaussian-prime signatures, unrelated).

## Uncovered Gaps

- Same as Gate 2: shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~1324s` at `06:41:59Z`, clears `~07:04Z`), OpenAlex `W2258023100` 3rd citer unlisted due to daily IP quota exhaustion, OpenCitations timeout, Gamel 2014 PhD thesis full PDF not downloaded, X/Twitter not browsed.
