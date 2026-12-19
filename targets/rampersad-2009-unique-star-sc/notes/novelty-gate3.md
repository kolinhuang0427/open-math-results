# Gate 3 Final Novelty Receipt — `targets/rampersad-2009-unique-star-sc`

- **Checked UTC:** `2026-12-12T22:38Z` – `2026-12-12T22:39Z` (independent of Gate 2 by `watch-1` at `#67`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing resolution (or refutation of $U(m,k)$ sharpness for $m \ge 4, 3 \le k \le m-1$) of Rampersad–Ravikumar–Santean–Shallit (`TR-20071222-1` / *TCS* 410 (2009):2431–2441, `DOI:10.1016/j.tcs.2009.02.035`, Thm 3 & §7) found across any checked live source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 10` across `447` files incl. Sweep 2):**
   - Terms: `"unique star"`, `"unique Kleene star"`, `"2 * 3^{n-1}"`, `"2·3^{n-1}"`, `"U(m,k)"` -> `0` lines across `0/447` files.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"unique Kleene"`, `"Rampersad star"`, `"10.1016/j.tcs.2009.02.035"`: `counts={}`.
   - `"unique star"`: unrelated boson stars, Bochner–Krall, Set Cover, Beneš, etc.
3. **Live GitHub (`gh search code`):**
   - `'"unique star" "state complexity"'`, `'"unique Kleene star"'`, `'"10.1016/j.tcs.2009.02.035"'`: `0` hits on all 3.
4. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'all:"unique star" AND (all:"state complexity" OR all:"DFA" OR all:"automata")'`: `total_results=0`.
5. **OpenCitations (`10.1016/j.tcs.2009.02.035`):** unchanged — exact same **4** citing DOIs (`10.1016/j.ic.2025.105336`, `10.1016/j.tcs.2019.04.008`, `10.1007/978-3-319-94631-3_16`, `10.1007/978-3-642-19391-0_5`); as verified in `rampersad-2009-lemma4-unambiguous-nfa-sc/notes/novelty-gate2.md`, KMW23/25's summary in `arXiv:2409.06967v1` covers XNFA determinization/simulation/decision problems with no mention of unique star.
6. **Live Web Search (`google_search`, 3 queries):**
   - `"unique star" "state complexity" "3^{n-1}" OR "3^{m-1}" OR "2^n" OR "tight" OR "sharp"`
   - `"unique Kleene star" "state complexity" OR "regular languages"`
   - `"unique star" "Rampersad" OR "Santean" OR "Shallit" OR "Ravikumar" OR "Jirásková" OR "Okhotin"`
   - Only `arXiv:1509.03254v1`, `hal-01905641v1`, and `Formal Languages over GF(2)` citing uniqueness as open background.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled full texts of `10.1016/j.ic.2025.105336` (I&C 306, 2025) and `10.1016/j.tcs.2019.04.008` (TCS 798, 2019, beyond `hal-01905641v1`).
