# Gate 2 Novelty Receipt — `rampersad-2009-unique-star-sc`

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-12T22:30:30Z` – `2026-12-12T22:31:38Z`
- **Verdict:** **PASS (no prior disproof of `U(m,k)` for `k >= 3` or exact `f(m,k)` found; open as of Gate 2)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `446` files via `.venv/bin/python tools/novelty_grep.py`):**
   - Query: `"Rampersad" "Ravikumar" "Santean" "unique star" "TR-20071222" "tcs.2009.02.035" "hal-01905641" "1509.03254" "Unique Rational Operations"` → `7` lines across `5/446` files (all unrelated: `2612.15745v1` Sturmian shortest-border factorizations, hexagonmath $m$-bonacci closed $c$-factorizations & paperfolding Dyck factors).
   - Direct grep across `stoc2027-index.html`, `eccc-2026-index.md`, `arxiv/cs_FL.md`, `arxiv/cs_CC.md`, `openai/math/CONTENTS.md`: **`ZERO`** hits.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"Ravikumar"` (`0`), `"Santean"` (`0`), `"TR-20071222"` (`0`), `"1509.03254"` (`0`), `"Rampersad"` (`outclaim:2` — `IIS-C-1949` Campbell–Currie–Rampersad, `IIS-C-3723` paperfolding Dyck factors).
   - `"uniquely accepted"` (`report:22`) & `"unique star"` (`open:2, outclaim:10, posit:1, report:54`) — exit code `2` from unrelated substring hits (boson stars, star-Ramsey, paperfolding, etc.).
3. **Live GitHub Search (`gh search code` spaced 7s + `gh search issues`):**
   - `gh search code '"unique star" "state complexity"' --limit 5` → `[]`
   - `gh search code '"TR-20071222"' --limit 5` → `[]`
   - `gh search code '"A Study on Unique Rational Operations"' --limit 5` → `[]`
   - `gh search code '"unique rational operations" "star"' --limit 5` → `[]`
   - `gh search issues '"unique star" "state complexity"' --limit 5` → `[]`
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"unique star" OR all:"unique rational operations" OR (all:Rampersad AND all:Santean)' --max-results 5` → only `astro-ph.GA`/`astro-ph.SR` hits (`2611.20633`, `2611.08983`, `2610.37591`, `2610.07481`; `0` CS/automata hits).
5. **OpenCitations + Crossref Citation Sweep of *TCS* 410 (2009):2431–2441 (`10.1016/j.tcs.2009.02.035`):**
   - **4/4** indexed citers resolved:
     - `2025` | `10.1016/j.ic.2025.105336` | Kutrib, Malcher, Wendlandt — *"Complexity of exclusive nondeterministic finite automata"*
     - `2019` | `10.1016/j.tcs.2019.04.008` | Jirásková, Okhotin — *"State complexity of unambiguous operations on finite automata"*
     - `2018` | `10.1007/978-3-319-94631-3_16` | Jirásková, Okhotin — *"State Complexity of Unambiguous Operations on Deterministic Finite Automata"* (`hal-01905641v1`)
     - `2011` | `10.1007/978-3-642-19391-0_5` | Domaratzki, Salomaa — *"On Language Decompositions and Primality"*
6. **Web Search (`google_search`, 10 queries):**
   - `"uniquely accepted" "Kleene star" OR "star" "state complexity" "Rampersad" OR "Ravikumar" OR "Santean"`
   - `"unique" "star" "state complexity" "DFA" "m-k+1" OR "exact" "Jirásková" OR "Okhotin" OR "Kutrib" OR "Shallit"`
   - `"10.1016/j.tcs.2009.02.035" OR "TR-20071222" "star"`
   - `"state complexity of uniquely" OR "unique acceptance" "star" "DFA" 2015..2026`
   - `"A Study on Unique Rational Operations" "star" OR "Theorem 3" OR "unambiguous"`
   - `"unique star" "state complexity" OR "3^{m-1}" OR "2^{m-1}"`
   - `"Jirásková" "Okhotin" "hal-01905641" OR "unique star" OR "uniquely accepted"`
   - `"Kutrib" "Malcher" "Wendlandt" "unique" "star" OR "rational operations" 2025 OR 2026`
   - `"Complexity of exclusive nondeterministic finite automata" "unique star" OR "Rampersad" OR "star"`
   - `"State complexity of unambiguous operations on finite automata" "unique star" OR "Rampersad"`
   - Checked Shallit's (`cs.uwaterloo.ca/~shallit/papers.html`, up to Dec 2026) and Kutrib's (`informatik.uni-giessen.de/staff/kutrib/papers.html`, up to AFL/DCFS 2026) publication lists: **0** resolutions of unique star.

## 2. Near Misses Evaluated

- **Jirásková & Okhotin (`hal-01905641v1`, 2018; *TCS* 798, 2019):** Determines state complexity of *unambiguous* star ($\frac{3}{8} 2^n + 1$, different operation!) and explicitly distinguishes *unique* concatenation/star (Rampersad–Ravikumar–Santean–Shallit `[20]`) as incomparable.
- **Gao, Moreira, Reis & Yu (`arXiv:1509.03254v1`, 2015; *JALC* 2018):** Restates the upper bound $U(m, f)$ as open ("it is an open problem to know if this upper bound is tight").
- **Kutrib, Malcher & Wendlandt (*I&C* 306, 2025, `10.1016/j.ic.2025.105336`):** Treats *exclusive* nondeterministic finite automata (XNFAs), not unique star of DFAs.
- **Domaratzki & Salomaa (2011, `10.1007/978-3-642-19391-0_5`):** Language decompositions and primality, not `U(m, k)` sharpness.

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Paywalled full texts of *TCS* 798 (2019, Jirásková–Okhotin; `hal-01905641v1` checked via snippets) and *I&C* 306 (2025, Kutrib–Malcher–Wendlandt) and non-indexed 2025–2026 conference/thesis papers.
