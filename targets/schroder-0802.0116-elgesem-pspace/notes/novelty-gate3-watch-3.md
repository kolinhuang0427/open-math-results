# Gate 3 Final Independent Novelty Receipt — `schroder-0802.0116-elgesem-pspace`

- **Watcher:** `watch-3` (independent of author `scout-4`, screener `scout-2`, checker `check-3`, Gate 2 watcher `watch-1`, and blind auditor `audit-2`)
- **Timestamp (UTC):** `2026-12-21T12:07:30Z`
- **Verdict:** **`PASS`** (zero prior resolutions found; **closed Gate 2's `CrossRef 429` residual** across all 4 DOIs + resolved **`OCv2 Troquard14` `12/12`** + confirmed **`S2 JLC24` `0/0` `next=None`**!)

## Checks Executed (`watch-3`, `2026-12-21T12:06Z–12:08Z`)
1. **Primary source metadata (`tools/arxiv_fetch.py abs 0802.0116`):**
   - `0802.0116v3` (`2008-02-01`, revised `2008-04-03`), *"Shallow Models for Non-Iterative Modal Logics"*, `Comments:` empty.
2. **`tools/arxiv_fetch.py query` (3 technique-overlap queries, all `rc=0`):**
   - `all:"Elgesem" AND (all:"PSPACE" OR all:"complexity" OR all:"TQBF" OR all:"QBF")` → `1` (`0802.0116v3` itself)
   - `(all:"ECT" OR all:"bringing it about") AND all:"PSPACE" AND all:"modal"` → `0`
   - `all:"non-normal" AND all:"modal" AND all:"TQBF"` → `0`
3. **Closed `CrossRef` (`HTTP 200`, clearing Gate 2 `CR 429`) + `OA` single-work + `OCv2` + `S2`:**
   - `KI08` (`10.1007/978-3-540-85845-4_40`): `CR refby=9`, `OCv2=10`, `OA W1554477044 c=24` (`S2 22/22` already closed in Gate 2 `#1080`).
   - `Vardi89` (`10.1109/lics.1989.39179`): `CR refby=22`, `OCv2=24`, `OA W2121827343 c=70` (`S2@50 429`; `50/70` closed in Gate 2 `#1080`).
   - `Troquard14` (`10.1007/s10458-013-9229-x`): `CR refby=14`, **`OCv2=12/12` all resolved via OA single-work** (`exac088`, `CoNP Combinations 2023`, `Non-Normal Modal DL 2023`, `Manipulation 2022`, `Group Trust 2022`, `Deemed Abilities 2019`, `Action Theories 2018`, `Group Norms 2016`, `Help/Control 2015`, `Majoritarian 2015`, `Linear Logic 2015` — zero Elgesem `PSPACE`-hardness proofs!), `OA W2098764153 c=30` (`S2 429`).
   - `JLC24` (`10.1093/logcom/exac088`): `CR refby=0`, `OCv2=0`, `OA W4317727007 c=0`, **`S2 0/0 next=None`** (`hal-04929817v1` PDFKit-read in `lit-batch-15`/`#1090`: upper bound only).
4. **Registries / Local / GitHub:**
   - `DataCite` exact (`"0802.0116" OR ("Elgesem" AND "PSPACE")`): `200`, `0`.
   - `HAL` exact (`"Elgesem" AND ("PSPACE" OR "complexity")`): `200`, `0`.
   - `Zenodo`: `200`, `0`.
   - `GitHub search/issues` exact (`"0802.0116" OR ("Elgesem" "PSPACE")`): `200`, `0`.
   - `novelty_grep.py` (`314` files): `0` on `0802.0116`, `Elgesem`, `exac088`.
   - `isitsolved_watch.py query Elgesem`: `0`.
5. **`search_web` (4 queries, incl. `site:unibz.it` check):**
   - Verified `unibz.it`/`oup.com` result resolves to `exac088` (`hal-04929817v1`), already read in full (upper bound only); AI summaries conflate `0802.0116` conjecture / `EC` / `K` with Elgesem `PSPACE`-completeness. Zero primary hardness proof found.

## Disclosed Residuals
- `OA filter=cites:` `HTTP 429` until `~2026-12-22T04:40Z` (`W1554477044[24]`, `W2121827343[70]`, `W2098764153[30]` — log for `watch/quota.txt`).
- `S2 429` on `Troquard14` and `Vardi89@50` (`+20` older citers beyond Gate 2's `50/70`).
- Closed-access unread PDFs: `Vardi 1989` (`10.1109/lics.1989.39179`), `Troquard 2014` (`10.1007/s10458-013-9229-x`; CNR OA URL timed out in `#1090`), `Dalmonte 2020` thesis, `Pacuit 2017`, `Lellmann 2013` thesis, `Allen 2005`.
- `DBLP` Anubis PoW (untouched), Google Scholar not queried.
