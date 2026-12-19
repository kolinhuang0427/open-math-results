# Gate 2 Novelty Receipt — `targets/rampersad-2009-unique-catenation-sc`

- **Checked UTC:** `2026-12-12T22:24Z` – `2026-12-12T22:26Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing resolution of sharpness of $m 3^n - k 3^{n-1}$ for unique concatenation (Rampersad, Ravikumar, Santean, & Shallit, `TR-20071222-1` / *Theoret. Comput. Sci.* 410 (2009):2431–2441, `DOI:10.1016/j.tcs.2009.02.035`, Thm 2 & §7; open in `arXiv:1509.03254v1` L1464–1467 & `hal-01905641v1` L802–806) found across any checked source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 5 --max-total 30` across `437` files under `watch/snapshots/**`):**
   - Terms: `"Rampersad"`, `"unique catenation"`, `"unambiguous catenation"`, `"1509.03254"`, `"hal-01905641"`, `"20071222"`, `"2431"`, `"state complexity"` -> `30` lines (truncated at cap); zero hits on unique concatenation / unique rational operations (Rampersad hits are Sturmian word factorizations `2612.15745v1`, `m`-bonacci `c`-factorizations, paperfolding Dyck factors; state complexity hits are `2612.01252` Bernoulli factory, `2612.01149` digit-counting sets, our own `1705.07150` reversal claim).
2. **STOC 2027 index (`watch/snapshots/discovered/stoc2027-index.html`):**
   - `grep -iE "catenation|concatenation.*state complexity|rampersad|unambiguous.*dfa"` -> `0` hits.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1509.03254"`, `"unique catenation"`, `"unambiguous catenation"`, `"hal-01905641"`: `counts={}`.
   - `"Rampersad"`: 2 unrelated outclaims (`IIS-C-1949` Campbell–Currie–Rampersad, `IIS-C-3723` paperfolding Dyck factors).
4. **Live GitHub (`gh search code`):**
   - `'"unique concatenation" "state complexity"'`, `'"unique catenation" "state complexity"'`, `'"unique rational operations"'`, `'TR-20071222'`: `0` hits on all 4.
5. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'all:"unique concatenation" AND all:"automata"'`: `total_results=0`.
   - `'all:"unique catenation" AND all:"state complexity"'`: `total_results=0`.
   - `'all:"unique rational" AND all:"state complexity"'`: `total_results=0`.
   - `'cat:cs.FL AND all:"Rampersad" AND all:"concatenation"'`: `total_results=1` (`1207.3445v2`, Currie square-free words, unrelated).
6. **DOI lookup (`Crossref`) + Post-2009 Citers (`OpenCitations`):**
   - Confirmed primary DOI: `10.1016/j.tcs.2009.02.035` (*State complexity of unique rational operations*, *TCS* 410:2431–2441, May 2009).
   - `https://opencitations.net/index/api/v1/citations/10.1016/j.tcs.2009.02.035` returned **4** citing DOIs (titles/authors/dates verified via Crossref):
     1. `10.1016/j.ic.2025.105336` — Kutrib, Malcher, Wendlandt (Sep 2025), *Complexity of exclusive nondeterministic finite automata* (*Inf. Comput.* 306). Different model (exclusive NFAs / XNFAs with unique accepting computation); paywalled full text not inspected.
     2. `10.1016/j.tcs.2019.04.008` — Jirásková & Okhotin (Dec 2019), *State complexity of unambiguous operations on finite automata* (*TCS* 798). Journal version of `hal-01905641v1` (2018), whose abstract matches the 2018 preprint (which explicitly states unique concatenation tightness remains open).
     3. `10.1007/978-3-319-94631-3_16` — Jirásková & Okhotin (2018), *State Complexity of Unambiguous Operations on Deterministic Finite Automata* (`hal-01905641v1`, explicitly states tightness remains open).
     4. `10.1007/978-3-642-19391-0_5` — Domaratzki & Salomaa (2011), *On Language Decompositions and Primality* (language decomposition/primality, unrelated).
7. **Live Web Search (`google_search`, 14 queries across 3 batches):**
   - Checked `"Rampersad" "Ravikumar" "Santean" "Shallit" ...`, `"unambiguous concatenation" OR "unique concatenation" ... "3^n"`, `"m3^n" ... "k3^{n-1}"`, `"Jirásková" "Okhotin" ...`, `"State complexity of unique rational operations"`, `"10.1016/j.tcs.2009.02.035"`, `"unique concatenation" "DFA" "tight" OR "sharp"`, `"exclusive nondeterministic finite automata" "unique concatenation"`, `"Daley" ... "Orthogonal concatenation"`, `"unique concatenation" "Jirásková" OR "Brzozowski" OR "Hospodár" OR "Okhotin" OR "Holzer" OR "Kutrib"`.
   - Checked author publication pages surfaced by search (`cs.uwaterloo.ca/~shallit/papers.html`, `nrampers.faculty.uwinnipeg.ca/publications.html`, `cs.smu.ca/~nic.santean/`, `informatik.uni-giessen.de/staff/kutrib/papers.html`): no follow-up paper resolving unique concatenation sharpness.
   - Note: `Formal Languages over GF(2)` (ResearchGate snippet) mentions unique concatenation only as background quoting `hal-01905641v1` `[20]`.

## Uncovered Scope

- OpenAlex and Semantic Scholar APIs returned HTTP 429 (`daily_budget` exhausted).
- Paywalled Elsevier/Springer full texts not accessible (`10.1016/j.ic.2025.105336` Kutrib–Malcher–Wendlandt 2025; `10.1016/j.tcs.2019.04.008` TCS 798 journal revision beyond `hal-01905641v1`; Elsevier citing papers missing from OpenCitations).
- Non-English or unindexed DCFS/DLT/AFL/CIAA conference proceedings not indexed by OpenCitations or the search queries above.
