# Gate 3 Final Novelty Receipt — `jkrs-tr07-125-nonmeasurable-polysum`

- **Checked UTC:** `2026-12-12T01:21:30Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior ZFC / Davies-type non-measurable disproofs of `TR07-125` Theorem 17 / §6 across all checked sources)
- **Exact Statement:** Ali Juma, Valentine Kabanets, Charles Rackoff & Amir Shpilka (`ECCC TR07-125`, Oct 2007, Thm. 17 p. 12 & §6 p. 14; `JKRS.pdf` May 2008; *Comput. Complex.* 18(1):59–79, 2009, `doi:10.1007/s00037-009-0263-7`): pure-$\mathsf{ZFC}$ disproof (no $\mathsf{CH}$ or extra axioms) collapsing $k \ge 2^n$ to $k = 1$ non-adaptive query (generalized Davies 1963 network-tree decomposition over $D = 3^n$ Vandermonde hyperplanes), plus unbounded-degree Corollary 2 and Solovay $\mathsf{ZF}+\mathsf{DC}+\mathsf{LM}$ remark.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files across `watch/snapshots/`):**
   - Terms: `"TR07-125" "0263-7" "Juma" "Kabanets" "Rackoff" "Shpilka" "non-measurable" "Davies" "polysum" "polynomial summation"` -> `33` unrelated lines (`davies-1705.07150`, `davies-2017-dfao`, `arXiv:2610.12301`, `Erdos704` `davies_lower`, `1606.05050`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR07-125" "0263-7" "Juma" "non-measurable" "polynomial summation"` -> first three empty `{}`; last two return unrelated entries (no non-measurable polynomial summation). **0 collisions.**
3. **ECCC Live Primary Page & 2026 Index:**
   - `https://eccc.weizmann.ac.il/report/2007/125/`: confirmed unchanged (`11th October 2007`, no later revisions).
   - `watch/snapshots/eccc/*` (369 reports through `TR26-370`): regex `juma|tr07-125|0263-7|polynomial summation|non-measurable|davies` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:"polynomial summation" AND (all:query OR all:measurable OR all:Davies)'` -> `0` results.
5. **Citation Counts (live Crossref / OpenCitations / OpenAlex):**
   - **`doi:10.1007/s00037-009-0263-7` (*Comput. Complex.* 2009):** `CR=7`, `OC=8` (unchanged since Gate 2, which resolved `8/8` OC citers). `OA cites:W1205694693` returned HTTP `429`.
   - **`doi:10.1007/978-3-319-43669-2_10` (Kolokolova 2017, *Complexity Barriers as Independence*):** empty OA abstract (paywalled).
6. **Live GitHub Search (`gh search code`):**
   - `'"TR07-125" "measurable"'`, `'"s00037-009-0263-7"'`, `'"Davies" "Vandermonde" "polynomial" "countable"'` -> `0` hits.
7. **Web Search (`google_search`, 4 queries):**
   - `"Davies" "1963" "Vandermonde" OR "hyperplanes" "countable" "polynomial"`
   - `"black-box query complexity of polynomial summation" "measurable" OR "choice" OR "Davies"`
   - `"Covering the plane with countably many" "polynomials" OR "hyperplanes" "Davies" "R^n"`
   - `"Kolokolova" "Complexity Barriers as Independence" "polynomial summation" OR "Theorem 17" OR "Juma"`
   - Result: **0 prior disproofs.**

## Uncovered Gaps

- OpenAlex `cites:W1205694693` returned HTTP `429` (`5` non-OC citers beyond Gate 2's `8/8` OC list remain unlisted).
- Paywalled `Kolokolova (2017)` (`10.1007/978-3-319-43669-2_10`) has an empty OA abstract and was not read in full.
- Note scope caveats: `TR07-125`'s main open question on small arithmetic formulas is separate and explicitly not claimed; `verify.py` verifies finite algebraic/combinatorial lemmas and a finite $\mathbb{F}_{11}$ model, not the transfinite AC recursion itself.
- Tiny quote-prefix typo noted in `AUDIT.md` (`TARGET.md` l. 14 `"Another"` — already appears corrected to `"It is also an"` in current `TARGET.md`!).
