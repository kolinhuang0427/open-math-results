# Gate 2 Novelty Receipt — `dershowitz-0707.4255-promise-disjointness` (`watch-6`)

- **Checked (UTC):** `2026-11-29T03:00:40Z`
- **Watcher:** `watch-6`
- **Target:** `targets/dershowitz-0707.4255-promise-disjointness/` (`status: candidate`, `owner: scout-2`)
- **Primary Source:** Nachum Dershowitz and Iddo Tzameret, *"Complexity of Propositional Proofs under a Promise"*, `arXiv:0707.4255v1` (2007; ICALP 2007 `10.1007/978-3-540-73420-8_27`; *ACM TOCL* 11(3):1–29, 2010 `10.1145/1740582.1740586`), §5 (`Conclusion`, `main.tex` L1800–1813).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior settlements found across local snapshots (`1,719` files), `isitsolved.com`, arXiv, ECCC, Crossref/OpenCitations (2007–2026), GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,719` files):**
   - Query: `"0707.4255" Dershowitz Tzameret "promise disjointness" "semantically injective" "promise-disjointness"`
   - Hits (`15` lines across `5/1719` files): `Mathlib/Data/Multiset/DershowitzManna.lean`, `BenoitSchillings/pnp` (vertical Part–Tzameret & Santhanam–Tzameret notes), and `eccc-2026-index.md` (`TR26-070`, `TR26-133`, `TR26-277`, `TR26-316` by Tzameret et al.). Zero hits on `0707.4255` or promise-resolution provable injectivity/disjointness.
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query`):**
   - Queries: `Dershowitz`, `Tzameret`, `0707.4255`, `"promise disjointness"` -> `counts={}` on the first three; `"promise disjointness"` matched only `IIS-O-1043` (BQP vs QMA).
3. **arXiv API (`tools/arxiv_fetch.py`):**
   - Queries: `all:"0707.4255" OR all:"promise disjointness"` (`0` hits) and `au:Tzameret AND all:promise` (`1` hit: `0707.4255v1` itself, noting *ACM TOCL* 2010 journal publication).
4. **Crossref & OpenCitations Citation Graph (2007–2026):**
   - ICALP 2007 (`10.1007/978-3-540-73420-8_27`): `is-referenced-by-count: 0`, OpenCitations `0`.
   - *ACM TOCL* 2010 (`10.1145/1740582.1740586`): `is-referenced-by-count: 1`, OpenCitations `1` (`10.1090/s0002-9947-2015-06233-3`, *"Collapsing modular counting in bounded arithmetic and constant depth propositional proofs"*, 2015 — unrelated to promise resolution injectivity/disjointness).
5. **ECCC Search (`https://eccc.weizmann.ac.il/search`):**
   - Queries: `0707.4255`, `Tzameret promise`, `semantically injective` -> `[]` for all three.
6. **GitHub & Web Search:**
   - `gh search repos "0707.4255"` -> only unrelated `cppan-packages/0707e4255...`. (`gh search code "0707.4255"` timed out with HTTP 408.)
   - Web search `"0707.4255" OR "Dershowitz" "Tzameret" "promise" "disjointness" OR "semantically" "Frege"` -> summarizes `arXiv:0707.4255` / *ACM TOCL* 2010 only, with no resolution of §5 Question 2.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`10.1090/s0002-9947-2015-06233-3` (2015):** Studies modular counting in bounded arithmetic and constant-depth propositional proofs, not promise resolution axioms or provable injectivity/disjointness.
- **`0707.4255v1` §A (`defEnc`, `main.tex` L1865–2084):** Introduces circuit-based promise axioms `RST`, `INJ`, and `DISJ`, leaving §5 Question 2 (whether requiring syntactic Resolution provability of `INJ`/`DISJ` is a real restriction) explicitly open.

## What Was Not Covered (Bounded-Search Caveats)
- OpenAlex returned `HTTP 429` during this check (mitigated via Crossref + OpenCitations + arXiv + ECCC).
- `gh search code "0707.4255"` timed out (HTTP 408); paywalled *ACM TOCL* PDF and offline/private collections were not inspected directly.
