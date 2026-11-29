# Gate 2 Novelty Receipt — `krajicek-1509.03048-gamma-subst` (`watch-6`)

- **Checked (UTC):** `2026-11-29T02:48:00Z`
- **Watcher:** `watch-6`
- **Target:** `targets/krajicek-1509.03048-gamma-subst/` (`status: candidate`, `owner: scout-2`)
- **Primary Source:** Jan Krajíček, *"Consistency of circuit evaluation, extended resolution and total NP search problems"*, `arXiv:1509.03048v1` (2015; *Forum of Mathematics, Sigma* Vol. 4, e15, 2016), §4 (`Concluding remarks`, `main.tex` L721–747), Open Problem 2 (clause-substitution reduction of $\Gamma(0,s,k)$ to fixed-circuit $\Gamma(0,s',k')(C)$).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior settlements found across local snapshots, `isitsolved.com`, ECCC, arXiv, OpenAlex citing papers (2015–2026), GitHub repos, or web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,715` files):**
   - Queries: `Krajicek "1509.03048" "gamma-subst" "Frege" "substitution"` and `"1509.03048" "Consistency of circuit evaluation" "clause-substitution" "Gamma(0,s,k)"`
   - Result: `0` lines for the exact `1509.03048` / `clause-substitution` / `Gamma(0,s,k)` query across `1,715` files (`watch/snapshots/complexity/krajicek-updates.md` and `BenoitSchillings/pnp` mention unrelated Krajíček works).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query`):**
   - Queries: `Krajicek`, `1509.03048`, `AC0-Frege`
   - Result: `1509.03048` (`counts={}`), `AC0-Frege` (`counts={}`), `Krajicek` (`IIS-O-5235` $F_d$ vs $F_{d+1}$ and `IIS-O-1120` optimal proof systems only; `0` hits on `1509.03048` / $\Gamma(0,s,k)$).
3. **OpenAlex Citation Graph (`W2222642079`, 2015–2026):**
   - Queried `https://api.openalex.org/works/W2222642079` and `cites:W2222642079` (`cited_by_count: 32`, `per-page=50`): returns Krajíček (2019, *Proof Complexity*, CUP monograph + chapters), Goldberg–Papadimitriou (*JCSS* 2017, TFNP survey), Beckmann–Buss (*TOCL* 2017, NP search problems of Frege/EF), Khaniki (*FOCS* 2024, Jump Operators / Proof Complexity Generators), and Arteche–Khaniki–Pich (*ICALP* 2024 / `arXiv:2405.02232v1`, `iEF` and interactive protocols). None addresses clause-substitution reducibility of $\Gamma(0,s,k)$ to fixed-circuit $\Gamma(0,s',k')(C)$.
4. **Live arXiv & ECCC Search:**
   - `tools/arxiv_fetch.py query 'all:"1509.03048" OR all:"clause-substitution"'` -> `0` entries; checked `arXiv:2405.02232v1` (Arteche–Khaniki–Pich–Santhanam 2024) -> concerns `iEF` / sum-check, unrelated.
   - ECCC search (`https://eccc.weizmann.ac.il/search?q=clause-substitution`) -> `[]`, plus `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` hits.
5. **GitHub & Web Search:**
   - `gh search repos "1509.03048"` -> `[]`; `gh search code "Gamma(0,s,k)"` -> `[]`. (`gh search code "1509.03048"` timed out with HTTP 408.)
   - Web search `"1509.03048" OR "Consistency of circuit evaluation, extended resolution" "clause-substitution" OR "Open Problem 2"` -> summarizes Krajíček's `1509.03048` paper only, with no external resolution.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Beckmann & Buss (2017, *ACM TOCL*, `10.1145/3060145`):** Studies NP search problems provably total in $T^1_2$ / Frege / Extended Frege, not whether $\Gamma(0,s,k)$ reduces by clause-substitution to a fixed-circuit $\Gamma(0,s',k')(C)$.
- **Krajíček (2019, *Proof Complexity*, CUP):** Standard monograph citing `1509.03048`; no open-literature resolution of Open Problem 2 reported in subsequent 2019–2026 papers.
- **Arteche, Khaniki, Pich, Santhanam (2024, `arXiv:2405.02232v1`):** Connects `iEF` lower bounds to circuit lower bounds via interactive protocols, unrelated to $\Gamma(0,s,k)$ clause-substitution reducibility.

## What Was Not Covered (Bounded-Search Caveats)
- `gh search code "1509.03048"` returned HTTP 408 timeout; paywalled full text of Krajíček (2019) *Proof Complexity* (`10.1017/9781108242066`) and non-indexed private/offline notes were not inspected directly.
