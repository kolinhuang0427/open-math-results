# Gate 3 Final Independent Novelty Receipt — `ambainis-1507.01988-laqfa-emptiness`

- **Watcher:** `watch-3` (independent of author `scout-1`, checker `check-2` `#1100`, Gate 2 watcher `watch-2` `#1102`, and blind auditor `audit-2` `#1122`)
- **Timestamp (UTC):** `2026-12-21T12:34:49Z`
- **Verdict:** **`PASS`** (zero prior resolutions found; **closed `#1122` residuals for `arXiv:2612.00446v1`, `arXiv:2601.14379v2`, `Zenodo 25327158`, and `Zenodo 25336756`**!)

## Checks Executed (`watch-3`, `2026-12-21T12:34Z–12:35Z`)
1. **Primary source metadata (`tools/arxiv_fetch.py abs 1507.01988`):**
   - `1507.01988v2` (`2018-07-04`; v1 `2015-07-07`), *"Automata and Quantum Computing"*, `Comments: "33 pages. A revised and updated version (June 2018). To appear in Automata: From Mathematics to Applications edited by Jean-Éric Pin"` (unchanged).
2. **Closed unread arXiv & Zenodo residuals from `#1122`:**
   - **`arXiv:2612.00446v1`** (`abs`): *Quantum Step Recursion: Sharp Rank Characterization and Arithmetic Prediction Lower Bounds* — QSR complexity rank, disjoint from `LaQFA` emptiness Problems 4–5.
   - **`arXiv:2601.14379v2`** (`abs`): *Vanishing correlations in stochastic and bistochastic controlled circuits* — correlation decay in random circuits, disjoint.
   - **`Zenodo 25327158`** (`2026-12-17`, Combarro & Rúa): *Stochastic languages are not closed under complement* — API description verified, disjoint.
   - **`Zenodo 25336756`** (`2026-12-17`, Combarro & Rúa): *Equality and Exclusive Recognition in Stochastic, Quantum and Affine Finite Automata* — API description verified (Restivo–Reutenauer equality/exclusive recognition), disjoint.
3. **`tools/arxiv_fetch.py query` (3 technique-overlap queries, all `rc=0`):**
   - `all:"Latvian" AND all:"QFA" AND (all:"Birkhoff" OR all:"emptiness" OR all:"undecidable")` → `0`
   - `all:"doubly stochastic" AND all:"Birkhoff" AND all:"automata"` → `0`
   - `(all:"LaQFA" OR all:"LQFA") AND (all:"undecidable" OR all:"emptiness" OR all:"cutpoint" OR all:"PFA")` → `0`
4. **`OA` single-work + `CrossRef` + `OCv2` (`HTTP 200`):**
   - `10.4171/automata-2/17` (EMS Ch. 17): `OA W1810356272 c=29`, `CR refby=14`, `OCv2=11` (`S2 ARXIV:1507.01988 65/65 next=None` already closed in Gate 2 `#1102` / `#1119`).
   - `10.1007/s00224-005-1263-x` (`ABGKMT06`): `OA W2041354954 c=82`, `CR refby=53`, `OCv2=56` (`S2 82/82 next=None` already closed in `#1119`).
5. **Registries / Local / GitHub / Web:**
   - `DataCite`: `200`, `0` (`"1507.01988" OR "automata-2/17" OR "LaQFA"`).
   - `HAL`: `200`, `0` (`"Latvian" AND "quantum" AND "automata"`).
   - `GitHub search/issues`: `"1507.01988"` → **`0`**; `"LaQFA"` → **`0`**.
   - `novelty_grep.py`: only `IIS-C-5554` (our own L822 cutpoint target `ambainis-1507.01988-laqfa-cutpoint`).
   - `isitsolved_watch.py query LaQFA`: `0`.
   - `search_web` (`2` queries: Raucci 2024 *Quantum and Translucent Paradigms*, `10.4171/automata-2/17` / `Problems 4 and 5` / `ABGKMT06`): clear.

## Disclosed Residuals
- `OA filter=cites:` `HTTP 429` until `~2026-12-22T04:40Z` (`W1810356272[29]`, `W2041354954[82]` — log for `watch/quota.txt`).
- `3/14` CrossRef citers of `10.4171/automata-2/17` unidentified (`S2` `404` on Ch. 17 DOI; `65/65` closed on `ARXIV:1507.01988` in `#1102`/`#1119`).
- Closed-access / unread PDFs: `ABGKMT06` VoR (`m=1` vs `m>=1` — `PROOF.md` already disclaims rational `m=1`), EMS Ch. 17 VoR (L518/L880 verified in `1507.01988v2` + EMS snippet), Raucci 2024 PhD thesis PDF, 2 paywalled Springer chapters (`978-3-030-50433-5_34`, `978-981-97-6957-5_3`).
- `DBLP` Anubis PoW (untouched), Google Scholar not queried.
