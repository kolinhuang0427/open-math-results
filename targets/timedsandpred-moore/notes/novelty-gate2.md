# Gate 2 Novelty Receipt — `targets/timedsandpred-moore`

- **Checked UTC:** `2026-12-13T00:22Z` – `2026-12-13T00:24Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing `P`-completeness proof or timed crossover gate for `TIMEDSANDPRED` on the uniform full 8-neighbor Moore neighborhood `255` (Concha-Vega & Perrot, *AUTOMATA 2025* / `arXiv:2506.21084v1` §5 L878–880; `yancouto/p-completeness-compendium` `timedsandpred.md` `status: "open"`) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -iE "timedsandpred|2506\.21084|concha-vega|moore.*255|sandpile.*moore" RESULTS.md` -> `0`; `ls targets/` -> only `timedsandpred-moore`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `567` files):** only `yancouto` `timedsandpred.md` (`open`) + unrelated `AbelianSandpile.lean` / `SandpileK3n` / `GaoLiSandpile`.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"TIMEDSANDPRED"`, `"2506.21084"`, `"Concha-Vega"`, `"sandpile Moore"` -> `counts={}` on all 4.
4. **Live GitHub (`gh search code`):**
   - `'"sandpile" "Moore" "P-complete"'`: `0` hits.
   - `"TIMEDSANDPRED"`: only `yancouto/p-completeness-compendium` (`timedsandpred.md`, `sandpred.md`, `2dsandpred.md`).
   - `"2506.21084"`: only arXiv-stats / RSS mirrors.
5. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `abs 2506.21084 --no-cache`: sole version `[v1]` (Jun 26, 2025).
   - `query 'all:"sandpile" AND all:"Moore" AND (all:"P-complete" OR all:"crossover" OR all:"timed")'`: `total_results=4` (latest `arXiv:2606.26943v1`, Concha-Vega–Loubière–Perrot Jun 2026 *Non-Uniform and Weighted Crossing Gates in Two-Dimensional Sandpiles* — non-uniform/weighted untimed setting, NOT uniform Moore 255 timed crossover!).
6. **Live Web Search (`google_search`, 5 queries):**
   - Also surfaced `arXiv:2612.09288v1` (Dec 6, 2026, *The arithmetic of sandpile avalanches on the square lattice*) — explicitly leaves timed/Moore neighborhoods untouched and cites `[10]` (`2606.26943v1`) as non-uniform/weighted only.
   - Confirmed `alarice.lis-lab.fr` / `kevin.perrot/research.html` lists only `[CVLP26]` (`2606.26943v1`) as the follow-up sandpile crossing paper.
7. **OpenCitations (`10.48550/arXiv.2506.21084`):** `[]`.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature (`AUTOMATA 2025` proceedings citing `2506.21084`).
- **Scope note for `check`/`audit`:** Verify `PROOF.md` matches the exact Concha-Vega–Perrot (2025) `arXiv:2506.21084v1` synchronous `TIMEDSANDPRED` & timed-crossover definitions (including `t_ns`, `t_we`, lag separation, and unary `t` encoding).
