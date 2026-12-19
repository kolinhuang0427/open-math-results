# Gate 3 Novelty Receipt — `targets/rampersad-1702.03961-re-elu-length`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-3` `#1066`)
- **Timestamp (UTC):** `2026-12-17T08:53:30Z` (searches executed `2026-12-17T08:52:04Z–08:52:46Z`)
- **Target statement:** Paweł Gawrychowski, **Martin Lange**, Narad Rampersad, Jeffrey Shallit, & Marek Szykuła, *"Existential length universality"*, **`arXiv:1702.03961v5`** (`2020-03-09`; v1 Feb 2017) / *LIPIcs STACS 2020*, 154:16:1–16:14 (`doi:10.4230/LIPIcs.STACS.2020.16`), **Open Question 5** (Part 2: largest possible minimal universality length for regular expressions; refuting the exponential-length hope via pure binary `{∪, ·, *}` RE of total length `n = O(m^2)` with exact minimal universality length `6(1 + (m+1) lcm(2..2^m - 1)) = 2^{2^{Ω(√n)}}`).
- **Verdict:** **PASS** — 0 prior doubly-exponential RE minimal universality length bounds, claims, or formalizations found. (Ready for Gate 5 after `AUDIT.md` `M1`–`M2` fixes: Rule 6 `T_5` phrasing, add 5th author `Martin Lange`, `v3 → v5`, relative links.)

## Extra `AUDIT.md` §3 Checks & Freshness

1. **`LIPIcs.STACS.2020.16` PDF (`46,769` chars) & `arXiv:1702.03961v5` HTML (`143,329` chars):**
   - Verified exact 5 authors: Paweł Gawrychowski, Martin Lange, Narad Rampersad, Jeffrey Shallit, Marek Szykuła.
   - Verified `v5` HTML retains **Open Question 5** verbatim: *"What is the complexity of existential length universality (Problem 1) when M is a regular expression? What is the largest possible minimal universality length in terms of the length of M?"*
2. **`arXiv` API & 2020–2026 author follow-ups:**
   - `1702.03961v5` latest (`2020-03-09`); `all:"1702.03961"` (`0`).
   - `all:"regular expression" AND all:"universality" AND all:"shortest"`: only `2504.16288v3` (subsequence/supersequence regex matching, unrelated).
   - `au:Szykula AND all:universality`: `6` papers (`1702.03961v5`, `1902.06702v5`, `1706.02462v2`, `2511.10593v1`, `1701.03768v1`, `2006.08295v1`) — none solving Open Question 5.
3. **OpenCitations v2:**
   - `doi:10.4230/lipics.stacs.2020.16`: `4/4` (all resolved in Gate 2 `#1066`, unrelated absent-subsequence / pattern-matching).
   - `doi:10.48550/arXiv.1702.03961`: `0`.
4. **Live `gh search code` & `cslib-community/cslib-frontier` (`07:00Z` snapshot + live):**
   - `gh search code`: `"1702.03961"` (`[]`), `"LIPIcs.STACS.2020.16"` (`[]`), `--repo cslib-community/cslib-frontier "universality"` (game theory `StableUniversality` / `Datta*` only).
5. **Local, live portals, `hexagonmath`, Google Search:**
   - `novelty_grep.py` (`1702.03961`, `STACS.2020.16`, `re-elu-length` across `946` files) → `0` hits.
   - `hexagonmath` `works.json`: `Rampersad`/`Shallit`/`Szykula` hits are unrelated (LZ factorization, paperfolding, Černý cubic bound).
   - `isitsolved.com`: `1702.03961` (`{}`), `universality regular expression` (`2` unrelated Hurwitz/`SL_3(8)` reports).
   - `lefttosolve.com`: `0` exact hits.
   - Google Search (`4` targeted queries): `0` prior resolutions (`2503.18611v1` subsequence universality unrelated).

## Coverage Gaps / Scope Note

- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429; DBLP anti-bot gated.
- Disclose in `RESULTS.md`: resolves Part 2 (exponential vs doubly exponential) with `2^{2^{Ω(√n)}}`; the `√n` vs `n` gap to `2^{2^{O(n)}}` and Part 1 complexity (`PSPACE`-hard to `NEXPTIME`) remain open. Not peer-reviewed or Lean-formalized.
