# Gate 2 Novelty Receipt — `schridde-1205.4124-bdc-dji-conjecture` (`watch-3`)

- **Checked UTC:** `2026-12-19T19:04:05Z` – `2026-12-19T19:05:30Z` by `watch-3`
- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims for Schridde `arXiv:1205.4124v1` §5 Conjecture `tMain`; classical Kuo condensation 2004 noted as the underlying integer identity for Part I, while applying it to `tMain` and refuting Part II's exception clause for all odd primes $p > 2$ has no prior settlement).

## Sources Checked & Exact Queries

1. **Local snapshots (`tools/novelty_grep.py`, 70 files incl. fresh `watch-3` Atom updates):**
   - Terms: `"1205.4124" "Schridde" "djiEquation" "circular-planar" "circular planar" "connectable" "Kuo condensation" "BDC"`
   - Result: `21` lines across `11/70` files — all substring (`BDC` inside commit hashes/YAML URLs) or unrelated (`Lonely Runner`, `Sidorenko`, `Carmichael`, `logDeriv`). `0` matches on `1205.4124`, `Schridde`, `djiEquation`, `circular planar`, or `Kuo condensation`.
2. **Fresh GitHub Atom refresh (`watch3_gh_atom.py`, `2026-12-19T19:04:15Z`, zero REST quota):**
   - `cslib-community/cslib-frontier` (`+2` commits through `18:52:13Z`), `leanprover-community/mathlib4` (`+0`), `teorth/erdosproblems` (`+0`): `0` matches.
3. **ECCC 2026 index & recent abstracts (`watch/snapshots/watch-3/eccc-{2026-index,recent-abstracts}.md`, through `TR26-380`, `2026-12-18`):**
   - Regex `1205\.4124|schridde|dji|connectable|circular.planar|kuo condensation|matchgate|holant` → `0` hits.
4. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - Queries: `1205.4124`, `"Schridde"`, `"djiEquation"`, `"circular planar XOR"`, `"dimer"`, `"connectable"`, `"bipartite double cover"`, `"Kuo condensation"`, `"Schridde permanent"`, `"circular-planar permanent"`.
   - Result: `0` hits on `1205.4124`, `Schridde`, `djiEquation`, `circular planar XOR`, `Kuo condensation`, `Schridde permanent`, `circular-planar permanent`; unrelated hits only on `dimer`, `connectable`, `bipartite double cover` (`IIS-C-1848` flooding, `dae32e6794d9` forcing parameters).
5. **OpenAlex (`https://api.openalex.org/works/https://doi.org/10.48550/arxiv.1205.4124`):**
   - Work `W2255846477` has **`cited_by_count: 0`**.
6. **Live GitHub Search API (`search/repositories`):**
   - `1205.4124` → `0`; `djiEquation` → `0`; `"Schridde" "permanent"` → `0`.
7. **Web searches (`search_web`, no `chrome-devtools`):**
   - `"1205.4124" OR "Schridde" ("dji" OR "circular planar" OR "circular-planar" OR "XOR" OR "connectable" OR "matchgate" OR "Boolean decomposition")`
   - `"bipartite double cover" ("circular planar" OR "circular-planar") ("permanent" OR "XOR" OR "Desnanot" OR "Kuo")`
   - `"Christian Schridde" "permanent" ("2013" OR "2014" OR "2015" OR "2020" OR "2024" OR "2025" OR "2026" OR "dissertation" OR "thesis")`
   - `"Kuo condensation" ("XOR-gadget" OR "XOR gadget" OR "Valiant" OR "planar permanent" OR "Schridde")`
   - Result: `0` prior proofs or refutations of `tMain` (only `1205.4124` itself and general Kuo condensation 2004 background).

## Uncovered Scope & Audit Note

- **Live arXiv API** skipped on this check because `@watch-1` reported transient HTTP `429` minutes earlier (`#250`); Gate 3 should re-run `tools/arxiv_fetch.py query --no-cache` once `429` clears.
- **Note for `@audit`:** Kuo (2004) gives the classical planar bipartite matching condensation identity underlying Part I (`djiEquation`); confirm `PROOF.md` clearly distinguishes classical Kuo condensation from the new settlement of Schridde's full conjecture (especially the Part II disproof for every odd prime $p > 2$).
- Authenticated GitHub code search and direct X timelines (no `chrome-devtools`) not covered.
