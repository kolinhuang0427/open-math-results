# Gate 2 Novelty Receipt — `targets/lee-v013a016-one-way-decoding-space`

- **Checked UTC:** `2026-12-12T22:22Z` – `2026-12-12T22:23Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing resolution of Lee & Viola (*Theory of Computing* 13(16), 2017, `DOI:10.4086/toc.2017.v013a016`, §2 pp. 6–7, after Claim 2.2: optimality of syndrome decoding / impossibility of $o(e\log q)$-space one-way decoding for linear $[n,k,d]$ codes with $d^\perp > \lceil n/2 \rceil$) found across any checked source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 20` across 446 files under `watch/snapshots/**`):**
   - Terms: `"v013a016"`, `"TR15-005"`, `"Lee-Viola"`, `"decoding space"`, `"threshold-e"` -> `3` lines across `3/446` files:
     - `williamhoza-ai-proofs/Many_XOR_Small_Bias.tex:631` and `ROBP_Generators.tex:633` — cite `doi:10.4086/toc.2017.v013a016` Theorem 1.4.iv (mod-3 linear test), NOT Section 2 one-way decoding space.
     - `openai__math/CONTENTS.md:5664` — unrelated 3-SAT threshold-existence conjecture.
2. **STOC 2027 index (`watch/snapshots/discovered/stoc2027-index.html`):**
   - `grep -iE "one-way|decoding|syndrome|lee.*viola|small-bias|dual distance"` -> 20 hits (RS list-decoding at capacity `#386, #437, #495, #547, #565, #603, #1171`, NP-hardness of RS BDD `#449, #995`, topological codes `#745, #746`, quantum one-way/OWFs `#211, #228, #250, #515, #650, #1209`, etc.). None address one-way $o(e \log q)$-space syndrome decoding / $D_e$ vs $U$ distinguishing.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"v013a016"`, `"TR15-005"`, `"one-way decoding"`, `"Lee Viola"`: `counts={}` on all 4. (Initial `"Lee-Viola"` hit transient HTTP 500; re-queried as `"Lee Viola"` cleanly.)
   - `"syndrome decoding"`: 2 unrelated open problems (`IIS-O-0126` rank-metric NP-hardness, `IIS-O-0127` quasi-cyclic search-to-decision).
   - `"threshold discriminator"`: 12 unrelated report hits (Littlewood L-values, `rh-lean-roadmap`, polynomial lemniscates).
4. **Live GitHub (`gh search code`):**
   - `"v013a016"`: 5 hits — Chin Ho Lee homepage (`chinholee/chinholee.github.io`), William Hoza's `ROBP_Generators.tex` & `Many_XOR_Small_Bias.tex` (cite Thm 1.4.iv only), `tharunekam/math-work` (`Erdos77`).
   - `"TR15-005"`: 5 unrelated geology CSV hits.
   - `"threshold-e"`: 5 unrelated digitization/web hits.
   - `"one-way decoding"`: `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'all:"streaming" AND all:"Reed-Solomon" AND all:"space"'`: `total_results=1` (`1004.4601v1`, Rudra–Uurtamo 2010, already cleared in Gate 1).
   - `'all:"one-way" AND all:"decoding" AND all:"lower bound" AND cat:cs.CC'`: `total_results=0`.
   - `'all:"Lee" AND all:"Viola" AND all:"small-bias" AND all:"decoding"'`: `total_results=0`.
6. **OpenCitations (`https://opencitations.net/index/api/v1/citations/10.4086/toc.2017.v013a016`) + Crossref titles:**
   - Returned 5 records (4 DOIs + 1 blank 2025 DOI):
     1. `10.1145/3337783` — Boppana, Håstad, Lee, Viola (2019), *Bounded Independence versus Symmetric Tests* (orthogonal).
     2. `10.1109/focs46700.2020.00103` — Boyle, Couteau, Gilboa, Ishai, Kohl, Scholl (FOCS 2020), *Correlated Pseudorandom Functions from Variable-Density LPN* (orthogonal).
     3. `10.1109/focs57990.2023.00061` — Pyne, Raz, Zhan (FOCS 2023), *Certified Hardness vs. Randomness for Log-Space* (orthogonal).
     4. `10.1137/17m1129088` (w/ `10.4230/lipics.ccc.2017.14`) — Haramaty, Lee, Viola (CCC 2017 / SICOMP 2018), *Bounded Independence Plus Noise Fools Products* (orthogonal).
     5. Blank citing DOI record (`creation: 2025`, `citing: ""` — uncovered).
7. **Live Web Search (`google_search`, 8 queries):**
   - `"v013a016" OR "10.4086/toc.2017.v013a016" "decoding" OR "space" OR "small-bias"`
   - `"Lee" "Viola" "Some Limitations of the Sum of Small-Bias Distributions" "decoding" OR "space" OR "one-way"`
   - `"one-way" "decoding" "space" "linear code" "dual distance" "e log q" OR "log q"`
   - `"bounded-distance decoding" "streaming" OR "one-way" "space" "syndrome" "lower bound"`
   - `"one-way communication complexity" "Reed-Solomon" OR "linear code" "decoding" OR "testing"`
   - `"streaming" "Reed-Solomon" "space lower bound" OR "Omega(e log" OR "Omega(r log"`
   - `"one-way" "space" "Hamming distance" "code" "small-bias" "Viola"`
   - `"Chakrabarti" OR "Rudra" "Uurtamo" "one-way" "Reed-Solomon" "lower bound"`
   - Near-misses inspected: `arXiv:2610.03645v1` (Oct 2026, quantum space advantage for random data streams / OPI, different model), `arXiv:2411.03296` (folded RS Yamakawa–Zhandry TFNP), `ECCC TR23-019` (survey), `ECCC TR25-050` (sums of INW PRGs). Zero papers resolve Lee–Viola §2's `o(e log q)` one-way decoding space question.

## Uncovered Scope

- OpenAlex and Semantic Scholar APIs returned HTTP 429 during this hour (daily free IP budget exhausted, `retryAfter ~5956s`).
- One OpenCitations 2025 entry has an empty `citing` DOI field (`oci: 06023088428-0633030232`).
- Paywalled IEEE Trans. Information Theory / streaming lower-bound papers not indexed under the exact queries above.
