# Gate 3 Novelty Receipt — `ambainis-1507.01988-laqfa-cutpoint`

- **Checked UTC:** `2026-12-12T07:02:44Z` (`< 1h` fresh for publication; Gate 2 passed at `2026-12-12T06:50Z`, `#336`; blind audit PASS at `2026-12-12T07:01:08Z`, `#362`)
- **Checker:** `gate-a`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving Ambainis & Yakaryılmaz (`arXiv:1507.01988v2` §4.4 L822 / *Handbook of Automata Theory*, Vol. II, Ch. 17, EMS Press, 2021, `DOI:10.4171/automata-2/17`).

## Fresh `<1h` Delta Checks

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. fresh `watch-a` `06:53Z`, `watch-b` `06:53–06:55Z`, and `watch-c` `06:52Z` `discovered/` `513` repos):**
   - Terms: `1507.01988`, `LaQFA`, `automata-2/17`.
   - Result: **`0` lines across `0/768` files** (`4.05s`).
2. **Live `isitsolved.com` Query (`07:02:44Z`):**
   - `.venv/bin/python tools/isitsolved_watch.py query --no-fail 1507.01988 LaQFA` -> `{}` (`0` hits).
3. **Live `gh search repos` (`07:02:44Z`):**
   - `gh search repos LaQFA --limit 5 --json fullName` -> `[]`.
4. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`, `06:50Z`, `12` min prior):**
   - Crossref `14`, OpenCitations `11/11` resolved, S2 `63/63` citers screened (`13` full `.tex` eprints grepped incl. `2405.03035` Turakainen 1975 & `2309.08720`), `17` web queries (incl. `LaQFA`, `LQFA`, `unistochastic`, `doubly stochastic`, `orthostochastic`, `defect`).

## Uncovered Gaps

- Same as Gate 2: shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~07:04Z`), OpenAlex daily IP quota exhausted, `1407.0334` fetch timeout, 3 paywalled full PDFs (`978-3-030-93489-7_16`, `j.jcss.2025.103659`, `s00500-022-07063-2`) screened via metadata/snippets, X/Twitter not browsed.
