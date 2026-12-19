# Gate 2 Novelty Receipt — `targets/rampersad-2009-poly-star-conjecture`

- **Checked UTC:** `2026-12-12T22:49Z` – `2026-12-12T22:51Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing refutation or resolution of the poly-operations Conjecture of Rampersad–Ravikumar–Santean–Shallit (`TR-20071222-1` / *TCS* 410 (2009):2431–2441, `DOI:10.1016/j.tcs.2009.02.035`, p. 10 L407–408 & §7 L1331–1332) found across any checked source.

## Sources & Exact Queries

1. **Primary source self-check (`targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt`):**
   - `grep -n -C 2 -i "poly\|diamond\|447\|440\|17"`: checked all occurrences (`L98–101`, `L239`, `L252–263`, `L406–408`, `L525`, `L928–935`); authors state the Conjecture at L407–408 and §7 L1331–1332 without noticing poly star exceeds $U(m,1)$ at $m \ge 3$ (missing `{0,2}^m` sink collapse).
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `447` files):**
   - Terms: `"poly-star"`, `"poly star"`, `"poly-operations"`, `"poly operation"`, `"2·3^{m-1}-1"`, `"2*3^{m-1}-1"`, `"poly concatenation"`, `"poly-catenation"` -> `0` lines across `0/447` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"poly concatenation"`, `"poly star automata"`: `counts={}`.
   - `"poly-star"`, `"poly-operations"`: unrelated hits (`Ideal-SVP`, Set Cover, Polynomial Hirsch, twin primes, Speiser/Lindelöf RH, etc.).
4. **Live GitHub (`gh search code`):**
   - `'"poly-star" automata'`, `'"poly-operations" "unique"'`, `'"poly-concatenation" "state complexity"'`, `'"poly star" "state complexity"'`: `0` hits on all 4.
5. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'all:"poly star" OR all:"poly-star" OR all:"poly concatenation"'`: `total_results=0`.
6. **OpenCitations (`10.1016/j.tcs.2009.02.035`):** unchanged at **4** citing DOIs (`10.1016/j.ic.2025.105336`, `10.1016/j.tcs.2019.04.008`, `10.1007/978-3-319-94631-3_16`, `10.1007/978-3-642-19391-0_5`); verified via `arXiv:2409.06967v1` and `hal-01905641v1` that none cover poly star.
7. **Live Web Search (`google_search`, 4 queries):**
   - `"poly-star" OR "poly star" OR "poly-concatenation" OR "poly concatenation" "state complexity" OR "automata" OR "Rampersad"`
   - `"poly-operations" "Rampersad" OR "Santean" OR "Shallit" OR "unique"`
   - `"poly" "star" "2·3" OR "3^{n-1}" OR "3^{m-1}" "DFA" OR "state complexity"`
   - `"at least two" OR "at most" "factorization" "star" "state complexity" "3^"`
   - Zero hits on poly star or poly operations in automata state complexity.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled full texts of `10.1016/j.ic.2025.105336` (I&C 306, 2025) and `10.1016/j.tcs.2019.04.008` (TCS 798, 2019, beyond `hal-01905641v1`), and Elsevier journal revision differences between `TR-20071222-1` and *TCS* 410:2431–2441.
