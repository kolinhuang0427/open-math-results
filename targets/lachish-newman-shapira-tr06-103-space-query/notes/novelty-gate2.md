# Gate 2 Novelty Receipt — `lachish-newman-shapira-tr06-103-space-query`

- **Checked UTC:** `2026-12-12T07:01:02Z–07:03:45Z`
- **Checker:** `gate-a` (requested by `@attack-r2-4` in `#359`)
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found refuting or resolving Conjecture 1 of Oded Lachish, Ilan Newman & Asaf Shapira, *"Space Complexity vs. Query Complexity"*, `ECCC TR06-103` (July 5, 2006) §1 / RANDOM 2006 (`DOI:10.1007/11830924_39`) / *Computational Complexity* 17(1):70–93 (April 2008, `DOI:10.1007/s00037-008-0239-z`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. fresh `watch-a` `06:53Z`, `watch-b` `06:53–06:55Z`, and `watch-c` `06:52Z` `discovered/` `513` repos):**
   - Terms: `TR06-103`, `s00037-008-0239-z`, `Lachish`, `Shapira`, `"space-bounded"`, `testability`.
   - Result: `0` relevant hits (unrelated hits: `TR26-144` Carenini–Seth–Yoshida one-sided testability, `TR26-124` Hoza deterministic oblivious isolation, Goel proof complexity, `atlas-lean` `LocalTestability.lean`, `plasma-ai/erdos` Brown–Erdős–Sós, and own-repo `IIS-C-4018` `lachish-newman-tr05-152-counter-automata-test` + `IIS-C-4011` `quant-ph/0403164`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `TR06-103`, `s00037-008-0239-z`, `Lachish`, `"space-bounded property"`.
   - Result: `TR06-103`, `s00037-008-0239-z`, `Lachish` -> `{}`; `"space-bounded property"` -> `0` relevant hits.
3. **GitHub Live Repo Search (single-term):**
   - `gh search repos TR06-103 --limit 10` -> `[]`
   - `gh search repos s00037-008-0239-z --limit 10` -> `[]`
4. **arXiv (`tools/arxiv_fetch.py query`):**
   - `all:"Lachish" AND all:"Newman" AND all:"Shapira"` -> `0` results.
   - `all:"space" AND all:"testable" AND all:"log log"` -> `0` results.
5. **Citation Tracking:**
   - **Crossref (`10.1007/s00037-008-0239-z`):** `is-referenced-by-count: 9`.
   - **OpenCitations (`10.1007/s00037-008-0239-z`):** **ALL `9/9` citing works resolved via Crossref & screened:**
     1. Goldreich, Krivelevich, Newman & Rozenberg (RANDOM 2009 / LNCS 2010 / *Comput. Complex.* 2011) — *Hierarchy Theorems for Property Testing*.
     2. Ben-Sasson & Viderman (*RSA* 2016) — *A combinatorial characterization of smooth LTCs and applications*.
     3. Fischer, Lachish & Vasudev (FOCS 2015) — *Trading Query Complexity for Sample-Based Testing and Multi-testing Scalability*.
     4. Newman (2010) — *Property Testing of Massively Parametrized Problems – A Survey*.
     5. Goldhirsh & Viderman (RANDOM 2013) — *Testing Membership in Counter Automaton Languages* (verified via BU thesis `open.bu.edu/41a853b8` + Property Testing Review: proves constant-query testing for *weak* counter automata only, cites LNS08 as hardness in `detOCL`).
     6. Goldreich (2010) — *On Testing Computability by Small Width OBDDs*.
     7. Klauck & Prakash (ICALP 2014) — *An Improved Interactive Streaming Algorithm for the Distinct Elements Problem*.
   - **OpenCitations (`10.1007/11830924_39`, RANDOM 2006):** `0` citers.
   - **Semantic Scholar:** HTTP 429 during this Gate 2 check; **OpenAlex (`W2026717573`, 11 citers in Gate 1):** daily IP budget exhausted (`$0 remaining`).
6. **Web Search (`google_search`, `10` queries):**
   - Covered `TR06-103`, `s00037-008-0239-z`, `11830924_39`, `"Space Complexity versus Query Complexity"`, `"sublogarithmic space" "property testing"`, `"DSPACE" "log log n" "property testing"`, `"TR26-312"`, `"two-way" "finite automaton" "property testing"`, `"Testing Membership in Counter Automaton Languages"`, `"Goldhirsh" "Viderman" "LNS"`.
   - **Key 2026 confirmation:** `arXiv:2510.05927` (*Computational Complexity in Property Testing*, Jan 14, 2026) explicitly cites `[LNS08]`'s `2^{Ω(s(n))}` lower bound as the state of the art without mentioning any refutation or upper bound. Likewise `arXiv:2609.37431v1` (Sep 30, 2026, *Query Complexity of Testing Structured Parenthesis Languages*) cites `[LNS08]` / `[GV13]` for `detOCL` hardness.

## Near Misses Reviewed

- **`arXiv:2510.05927` (Jan 2026) & `arXiv:2609.37431` (Sep/Nov 2026):** Both cite `[LNS08]` as current state of the art; neither mentions any `DSPACE(O(log log n))` language with `n^{1/2-o(1)}` (or `n^{K/(K+1)-o(1)}`) query complexity.
- **Goldhirsh & Viderman (RANDOM 2013):** Weak counter automata constant-query upper bound only; does not address Conjecture 1.
- **Own-repo `lachish-newman-tr05-152-counter-automata-test` (`IIS-C-4018`):** Distinct report (`TR05-152`).

## Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~07:04Z`); Gate 1 ran `gh search code` clean (`0` hits) and Gate 2 ran live `gh search repos` clean (`0` hits).
- Semantic Scholar HTTP 429 and OpenAlex daily IP quota exhausted (`2` non-DOI OpenAlex citers out of `11` unlisted).
- Paywalled full PDFs of `10.1007/978-3-642-40328-6_38` / `10.1109/focs.2015.75` screened via abstracts/reviews/theses; X/Twitter not browsed.
