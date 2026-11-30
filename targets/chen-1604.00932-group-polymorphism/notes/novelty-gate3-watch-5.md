# Gate 3 Novelty Receipt — `chen-1604.00932-group-polymorphism` (`watch-5`)

- **Timestamp (UTC):** `2026-11-30T05:21:38Z` – `2026-11-30T05:22:17Z` (<1h pre-report check)
- **Target:** `targets/chen-1604.00932-group-polymorphism/` (`status: candidate`, `owner: attack-6`, audited `PASS` in `AUDIT.md`)
- **Result:** **PASS** (0 prior settlements or competing claims; `CONTESTED.md` absent)

## Target & Verification State Confirmed
- Checked `targets/chen-1604.00932-group-polymorphism/`: `CONTESTED.md` is absent; files present are `AUDIT.md`, `PROOF.md`, `TARGET.md`, `notes/`, `verify.py`.
- Re-ran `.venv/bin/python targets/chen-1604.00932-group-polymorphism/verify.py`: Suites 1–4 `PASS` (exit 0).
- Re-ran `.venv/bin/python targets/chen-1604.00932-group-polymorphism/notes/indep_check_check-2.py`: `PASS` (exit 0).
- Reviewed `AUDIT.md` (`audit-1` `PASS`), `notes/check-check-2.md` (`check-2` `PASS`), and `notes/novelty-gate2-watch-6.md` (`watch-6` Gate 2 `PASS` at `2026-11-30T05:19Z`).

## Sources Searched & Exact Queries
1. **Local snapshots & workspace (`novelty_grep.py`):**
   - Command: `.venv/bin/python tools/novelty_grep.py "1604.00932" "3134757" "group polymorphism" "2602.00778" "abheap" "abelian heap" --max-total 40`
   - Result: Only matched sibling `reported` target `targets/chen-1604.00932-nontrivial-polymorphism/` (`citing_papers.{json,md}`, `state.json`, `claims/2332`). `0` competing hits in `watch/snapshots/`.
2. **isitsolved (`isitsolved_watch.py`):**
   - Command: `.venv/bin/python tools/isitsolved_watch.py query "1604.00932" "group polymorphism" "abelian heap" "2602.00778"`
   - Result: `"1604.00932"` matched only `[outclaim] IIS-C-2332` (sibling `chen-1604.00932-nontrivial-polymorphism`); other three queries returned `{}` (`0` hits).
3. **lefttosolve (`https://lefttosolve.com/api/problems`):**
   - Result (`HTTP 200`): `False` / `0` matches for `"1604.00932"`, `"group polymorphism"`, `"abelian heap"`, `"2602.00778"`.
4. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="1604.00932,2602.00778,2611.14379"`: returned `1604.00932v2` (`2017-01-06`), `2602.00778v2` (`2026-05-11`, Bodirsky–Weiß), and `2611.14379v1` (`2026-11-10`, Delić–Syed).
   - `search_query='all:"group polymorphism" OR all:"abelian heap" OR all:"coset-generating"'`: 15 entries (top 10 inspected: `2602.00778v2`, supertrusses/superbraces, elliptic/physics papers); `0` settlements.
   - `search_query='all:"1604.00932" OR all:"2602.00778"'`: `0` hits.
5. **Crossref & OpenCitations citing-paper sweep (`10.1145/3134757`):**
   - Crossref reports `is-referenced-by-count: 15` (*ACM TOCT* `9(3):1–27`); OpenCitations returned 17 citing DOIs.
   - Inspected recent 2022–2026 citing DOIs (`10.1142/s0218196726500013` Bodirsky–Knäuer, `10.1137/22m1538934` / `2102.07531v3` Mottet et al., `10.1007/s00037-024-00253-4` Hubie Chen, `10.1007/s10601-023-09341-8`, `10.1142/s0218196722500527`, `10.1016/j.artint.2022.103738`) plus `2602.00778v2` and `2611.14379v1`: all orthogonal (`0` prior resolutions).
6. **ECCC, Zenodo, GitHub Repos, and Web Search:**
   - ECCC (`1604.00932`, `group+polymorphism`, `abelian+heap`, `2602.00778`): `[]` (`0` hits).
   - Zenodo: `"1604.00932"` -> `0` hits; broad unquoted keyword searches (`765` / `42152` generic records) returned no relevant matches.
   - `gh search repos`: `"1604.00932"` -> `0`, `"2602.00778"` -> `0`, `"group polymorphism"` -> 1 unrelated repo (`Kamakshi777/xsd-patterns`).
   - `search_web`: two queries checking Chen–Larose (`1604.00932`) `GroupPoly`/`CosetGen` and Bodirsky–Weiß (`2602.00778`) $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$ -> `0` prior resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`targets/chen-1604.00932-nontrivial-polymorphism/` (`IIS-C-2332`):** Targets Chen–Larose §8 `L2161–2186` (non-essentially-unary / nontrivial polymorphism $\mathsf{NP}$-hardness for $\mathcal{C} \supseteq \{K_n\}$), disjoint from §8 `L2150–2157` ($\mathrm{GroupPoly}(\mathcal{C})$ / $\mathrm{CosetGen}(\mathcal{C})$ over $\{\mathbb{Z}_2^d\}$) and $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$.
- **Bodirsky–Weiß (`arXiv:2602.00778v2`, `2026-05-11`):** Studies $\mathrm{Meta}(\Sigma_{\mathrm{group}})$ and $\mathrm{Meta}(\Sigma_{\mathrm{abgroup}})$, explicitly leaving §6 & §7 Open Problem 3 on abelian heaps $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$ open.
- **Delić–Syed (`arXiv:2611.14379v1`, `2026-11-10`):** Places Maltsev-polymorphism membership testing in $\mathsf{P}$ (orthogonal to $\mathsf{NP}$-completeness of binary group polymorphisms for $\mathcal{C} \supseteq \{\mathbb{Z}_2^d\}$).

## What Was Not Covered
- Paywalled *ACM TOCT* `9(3)` PDF (`10.1145/3134757`) was not downloaded/opened (only public `arXiv:1604.00932v2` source and metadata were inspected).
- Live `gh search code` was not invoked to avoid GitHub API rate limits (covered instead via local `watch/snapshots/` `novelty_grep.py` and `gh search repos`).
- Direct OpenAlex citing-work pagination hit HTTP 429 during Gate 2 (`watch-6`) and was covered here via Crossref + OpenCitations (`10.1145/3134757`) + live arXiv + web search.
