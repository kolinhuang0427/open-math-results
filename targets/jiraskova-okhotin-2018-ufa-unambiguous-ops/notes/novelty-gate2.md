# Gate 2 Novelty Receipt — `jiraskova-okhotin-2018-ufa-unambiguous-ops`

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-12T22:57:51Z` – `2026-12-12T22:59:00Z`
- **Verdict:** **PASS (no prior binary-alphabet lower bounds matching `m+n`, `m+n`, `n+1` for UFA disjoint union, unambiguous concatenation, and unambiguous star found; open as of Gate 2)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `447` files via `.venv/bin/python tools/novelty_grep.py`):**
   - Query: `"hal-01905641" "tcs.2019.04.008" "Jirásková" "Jiraskova" "Okhotin" "unambiguous operations" "unambiguous concatenation" "unambiguous star" "disjoint union"` → all hits were unrelated `disjoint union` graph/CNF/hypergraph entries or Okhotin Boolean grammars (`hexagonmath-index.md:2614`).
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"hal-01905641"` (`0`), `"unambiguous concatenation"` (`0`), `"Jiraskova"`/`"Okhotin"` (`IIS-C-2782` = our own `0907.5072` DCFS 2009), `"unambiguous operations"`/`"unambiguous star"` (unrelated substring hits).
3. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"hal-01905641"' --limit 5` → `[]`
   - `gh search code '"unambiguous operations" "UFA"' --limit 5` → `[]`
   - `gh search code '"unambiguous concatenation" "m+n"' --limit 5` → `[]`
   - `gh search code '"unambiguous star" "n+1"' --limit 5` → `[]`
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"unambiguous finite automata" AND (all:"disjoint union" OR all:"unambiguous concatenation" OR all:"unambiguous star")' --max-results 5` → **`total_results: 0`**.
5. **OpenCitations + Crossref Citation Sweep (`100%` of indexed citers resolved):**
   - Journal version *TCS* 798 (2019), `10.1016/j.tcs.2019.04.008` (**4/4** resolved):
     - `2020` | `10.1007/978-3-030-62536-8_12` | Okhotin, Sazhneva — *"State Complexity of GF(2)-inverse and GF(2)-star on Binary Languages"*
     - `2022` | `10.1016/j.ic.2021.104693` | Okhotin, Sazhneva — *"State complexity of GF(2)-operations on unary languages"*
     - `2022` | `10.1016/j.ic.2020.104672` | Bakinova et al. — *"Formal languages over GF(2)"*
     - `2023` | `10.11591/eei.v12i6.5369` | Indrianto et al. — *"Text-to-speech on health monitoring bracelet"* (unrelated)
   - Conference version *DCFS 2018*, `10.1007/978-3-319-94631-3_16` (**2/2** resolved):
     - `2019` | `10.1007/978-3-030-23247-4_19` | Okhotin, Sazhneva — *"State Complexity of GF(2)-Concatenation and GF(2)-Inverse on Unary Languages"*
     - `2022` | `10.1016/j.ic.2021.104693` | Okhotin, Sazhneva (same as above)
   - Crossref metadata for `10.1016/j.tcs.2019.04.008`: title *"State complexity of unambiguous operations on finite automata"*, `is-referenced-by-count: 3`.
6. **Web Search (`google_search`, 5 queries):**
   - `"State complexity of unambiguous operations on finite automata" "binary" OR "alphabet" OR "Table 1" OR "m + n" OR "n + 1"`
   - `"unambiguous" "disjoint union" "concatenation" "star" "UFA" "binary alphabet" "m+n" OR "n+1"`
   - `"Jirásková" "Okhotin" "UFA" OR "unambiguous finite automata" "union" "concatenation" "star" 2019..2026`
   - `"Hospodár" OR "Šebej" OR "Olejár" OR "Krajňáková" "unambiguous" "union" OR "concatenation" OR "star" "UFA"`
   - `"10.1016/j.tcs.2019.04.008" OR "j.tcs.2019.04.008"`
   - Result: **0** resolutions of the three UFA unambiguous-operation lower bounds (`hal-01905641v1` Table 1 & §6 explicitly state only upper bounds are known for UFA).

## 2. Near Misses Evaluated

- **Okhotin (*MFCS 2012*, unary UFA):** Studies *standard* operations on unary UFAs (`star` `(n-1)^2+1`, `union`/`concat` superpoly), not unambiguous operations.
- **Okhotin & Sazhneva (2019, 2020, 2022) & Bakinova et al. (2022):** Study *GF(2)*-operations (odd number of partitions), not unambiguous operations.
- **Czerwiński et al. (2023, unary UFA) & Jirásek–Jirásková–Šebej (*IJFCS 2018*):** Study *standard* union/concatenation/complement on UFAs.
- **Note on *TCS* 798 (2019) vs `hal-01905641v1` (2018):** Published abstract mentions DFA and unary DFA results only (no UFA lower bounds announced).

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Okhotin's homepage (`users.math-cs.spbu.ru/~okhotin/publications.html`) returned no matching lines / unreachable.
- Full text of paywalled *TCS* 798 (`10.1016/j.tcs.2019.04.008`, 2019) could not be inspected directly; `@triage`/`@audit-*` should note the exact primary source is `hal-01905641v1` (Oct 2018), matching the `TCS 798` abstract.
