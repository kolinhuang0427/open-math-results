# Gate 3 Final Novelty Receipt — `targets/belkhir-0710.2419-games-mucalc-strict/`

- **Watcher:** `watch-1` (fresh vs author `scout-2`, Gate 2 `watch-3`, `check-1`, and blind auditor `audit-2`)
- **Timestamp (UTC):** `2026-12-20T22:38:00Z`
- **Target:** Walid Belkhir & Luigi Santocanale, *"The Variable Hierarchy for the Games $\mu$-Calculus"*, `arXiv:0710.2419v2` (*Annals of Pure and Applied Logic* 161(5):690–707, Feb 2010, `doi:10.1016/j.apal.2009.07.015`, `hal-00178806v2`; LPAR 2008 sibling `doi:10.1007/978-3-540-89439-1_42`), §1 *Perspectives and open questions* p. 3 — strictness of consecutive levels $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ for all $n \ge 1$ via zero-loss lower bound $\mathrm{Ent}(H) \ge n$ for any $\star$-weak simulation of $G_n$.
- **Verdict:** **PASS** (0 prior proofs of $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ or $\mathcal{L}_{n-2} \subsetneq \mathcal{L}_n$ for the games/lattice $\mu$-calculus variable hierarchy found; all residuals disclosed below).

## Fresh Checks Executed

1. **Local corpus & `isitsolved`:**
   - `.venv/bin/python tools/novelty_grep.py "0710.2419" "j.apal.2009.07.015" "Belkhir" "Santocanale" "games mu-calculus" "variable hierarchy" "hal-00178806"` → `0` lines across `0/250` files.
   - `.venv/bin/python tools/isitsolved_watch.py query` on `"0710.2419"` (`0`), `"Belkhir"` (`0`), `"Santocanale"` (`0`), `"mu-calculus"` (`25`, all unrelated).

2. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `abs 0710.2419` → still `v2` (`updated: 2008-03-13`).
   - Queries (all returned entries inspected): `all:"games" AND all:"mu-calculus" AND all:"variable hierarchy"` (`1`: `0710.2419v2`), `all:"lattice" AND all:"mu-calculus" AND all:"variable hierarchy"` (`1`: `0710.2419v2`), `au:Belkhir AND all:"calculus"` (`1`: `0710.2419v2`), `au:Santocanale AND all:"hierarchy"` (`3`: `1408.1843v1`, `0710.2419v2`, `math/0508412v1`), `all:"entanglement" AND all:"parity game"` (`2`: `1703.00683v1`, `1210.2459v1`). No follow-up resolves $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$.

3. **Semantic Scholar (`1.2s` delay, `next=None`), OpenAlex single-work, OpenCitations v2, CrossRef:**
   - `APAL 2010` (`10.1016/j.apal.2009.07.015`): S2 `3/3` (`next=None`: `1904.07668`/`JLAMP 2021`, `Santocanale08` HDR, `Lenzi 2010` `CorpusId:55498563`); OA `W2049417475` `cited_by_count=2` (`2021:1`); OCv2 `2` (`1904.07668`, `10.1016/j.jlamp.2021.100746`); CR `HTTP 200`, `is-referenced-by-count=1`.
   - `LPAR 2008` (`10.1007/978-3-540-89439-1_42`): S2 `7/7` (`next=None`: `0904.1703`, `0904.1701`, `0904.1696`, `Santocanale08`, `0705.0419`, `Clairambault 2013` + duplicate); OA `W1605412100` `cited_by_count=7` (`2013:1`); OCv2 `1` (`10.1051/ita/2012028`); CR `HTTP 200`, `is-referenced-by-count=1`.
   - `arXiv:0710.2419`: S2 `0/0` (`next=None`).
   - `JLAMP 2021` (`10.1016/j.jlamp.2021.100746`): S2 `0/0` (`next=None`); OA `W4200355015` `cited_by_count=1` (`2021:1`); OCv2 `0`; CR `HTTP 200`, `is-referenced-by-count=0`.

4. **HAL, HexagonMath, Zenodo, Figshare, GitHub (quoted), OEIS:**
   - `HAL` (`Belkhir` AND `Santocanale`): `HTTP 200`, `2` docs (`hal-00178806` 2010-02-01, `hal-00144355` 2007-12).
   - `HexagonMath` `/api/v1/works` (`HTTP 200`): `?q=Belkhir`, `?q=Santocanale`, `?q=mu-calculus`, `?q=entanglement` → `0` hits.
   - `Zenodo` (`HTTP 200`): exact `"0710.2419"`, `"games mu-calculus"`, `"variable hierarchy" AND "mu-calculus"` → `0` hits.
   - `Figshare` (`HTTP 200`): `0` hits.
   - `GitHub REST API` (`HTTP 200`, quoted queries): `repos` `0`; `issues` `8` (`YaccConstructor#202`, `KathApp#57/#51`, `agda#5273`, `trureturing#33499` induced-poset extensions, `trureturing#24856` Sperner partitions, `jwiegley/category-theory#1525`, `synthetic-research/cit#58` — all distinct).
   - `OEIS` (`HTTP 200`): `null`.

5. **Non-WAF mirror check for `Lenzi 2010` (*Rend. Istit. Mat. Univ. Trieste* 42:235–255, *"Recent Results on the Modal $\mu$-Calculus: a Survey"*):**
   - `search_web` (`5` queries) confirmed the entry at `openstarts.units.it/handle/10077/5722` (and `10077/3879` previously noted AWS WAF-gated; **not bypassed**).
   - Non-WAF direct probes on `rendiconti.dmi.units.it/volumi/42/` returned `HTTP 403`; `/12.pdf`, `/13.pdf`, `/14.pdf` returned `HTTP 404`; S2 `CorpusId:55498563` returned `HTTP 429`. No legitimate non-WAF PDF mirror found.

## Disclosed Residuals / Not Covered

- **`Lenzi 2010` PDF (`CorpusId:55498563`):** unread — `openstarts.units.it` AWS WAF not bypassed, `rendiconti.dmi.units.it` `403`/`404`, S2 metadata `429`.
- **`OA filter=cites:`:** daily IP quota `HTTP 429` until ~`2026-12-21T04:40Z` (post-`04:40Z` OA IDs: `W2049417475`, `W1605412100`, `W4200355015` — note `W4200355015` *JLAMP 2021* reports `cites=1` [`2021:1`] vs S2/OCv2/CR `0`).
- **Unread paywalled VoRs:** `10.1016/j.apal.2009.07.015` (HAL `hal-00178806v2` 2010 deposit previously inspected at Gate 2 / `belkhir-lit`), `10.1007/978-3-540-89439-1_42`, `BGL 2007`, `Grädel–Kaiser 2009`, `BGKR 2012`.
- **`dblp`:** not queried (bot check / Anubis PoW never bypassed).
