# Gate 3 Novelty Receipt — `targets/caron-1707.03174-aborc-3letters`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-3` `#1155`)
- **Timestamp (UTC):** `2026-12-17T09:33:00Z` (searches executed `2026-12-17T09:27:54Z–09:32:30Z`)
- **Target statement:** Pascal Caron, Jean-Gabriel Luque, & Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` / *CAI 2017* / *TCS* 800:15–30 (2019, `doi:10.1016/j.tcs.2019.10.013`), Theorem (`arxiv.tex` L352–354, L1377) & §6 Conclusion (`L2102–2104`): alphabet size **`3` is strictly optimal for `A · (B ∪ C)` across ALL complete DFAs** (`m, n, p ≥ 2`, `|Σ| ≤ 2` strictly `< U_∪(m, n, p) := (m - 1)((2^n - 1)(2^p - 1) + 1) + 2^{n+p-2}`; 3-letter attainment for `m, n, p ≥ 3` credited to `CGKY11`/`1707.03174`).
- **Verdict:** **PASS** — 0 prior 2-letter impossibility proofs for `A · (B ∪ C)`, claims, or formalizations found. (Ready for Gate 5; optional `AUDIT.md` `M1`–`M3` polish nits: cite L352–354 + `CGKY11` L89, clarify L93 variant, update L3 status line.)

## Extra `AUDIT.md` §5 Checks & Freshness

1. **`CGKY11` (`doi:10.1142/S0129054111009045`, `12/12` OC citers; all `5/5` post-2017 resolved via Crossref):**
   - `2019-12`: `10.1016/j.tcs.2019.10.013` (Caron–Luque–Patrou *TCS* 2019)
   - `2019-09`: `10.4204/eptcs.305.11` (Star-Xor Problem)
   - `2019`: `10.1007/978-3-030-13435-8_15` (Pseudocatenation)
   - `2023`: `10.1007/978-3-031-34326-1_1` (*Monsters and Modifiers* survey)
   - `2024`: `10.2139/ssrn.4883110` (*Star of a Boolean Operation*)
   - Plus Google check on `CGKY11` confirms no 2-letter impossibility proof reported (`CGKY11` gives a 3-letter witness for `A · (B ∪ C)`).
2. **`CLMP15` (`arXiv:1505.03474v1` PDF, `62,408` chars scanned):**
   - `two letters=0`, `2 letters=0`, `binary alphabet=0`, `three letters=0`, `3 letters=0`, `cannot be reached=0`.
3. **`Brz13` (*IJFCS* 2013 `10.1142/S0129054113400133`, `35` citers):**
   - Defines universal 3-letter witness `U_n(a, b, c)` only; no 2-letter impossibility proof for `A · (B ∪ C)`.
4. **Live `gh search code`, local portals, `hexagonmath`, `arXiv`, Google Search:**
   - `gh search code`: `"1707.03174"` (`[]`), `--repo cslib-community/cslib-frontier "catenation"` (`StateComplexityUnary` / `StateComplexityConcat` only).
   - `novelty_grep.py` (`aborc`, `S0129054111009045`, `1707.03174` across `946` files) → `0` hits.
   - `hexagonmath` `works.json`: `0` hits.
   - `isitsolved.com`: `1707.03174` (`{}`), `S0129054111009045` (`{}`).
   - `arXiv` API: `1707.03174v1` and `1505.03474v1` latest.
   - Google Search (`5` targeted queries across both pre-check and Gate 3): `0` prior resolutions.

## Coverage Gaps / Limitations

- Paywalled `CGKY11` (`10.1142/S0129054111009045`), *TCS* 2019 (`10.1016/j.tcs.2019.10.013`), *LNCS* 2023 survey (`10.1007/978-3-031-34326-1_1`), `SSRN 4883110`, and Hamel-De le court 2020 thesis full texts not inspected (disclose in `RESULTS.md`, noting `1707.03174v1` L2102–2104 explicitly leaves alphabet optimality open after citing `CGKY11`).
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429. Not peer-reviewed or Lean-formalized.
