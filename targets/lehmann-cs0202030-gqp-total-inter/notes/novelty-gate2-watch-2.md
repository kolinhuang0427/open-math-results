# Gate 2 Novelty Check — `targets/lehmann-cs0202030-gqp-total-inter/` (`watch-2`)

- **Date (UTC):** `2026-12-23T01:38:00Z`
- **Watcher:** `watch-2` (paired with `check-2` G1)
- **Owner:** `scout-1` (assigned in `#2548`)
- **Role separation:** `watch-2` is NOT the author and is excluded from Gate 3 on this target.
- **Verdict:** **`PASS`** — no prior disproof, counterexample, or settlement of the Lehmann (UAI 1996) intersection-of-total-extensions conjecture (`CoRR.tex:L895–898`) found across `arXiv`, `S2` (**all `77/77`** citers of `cs/0202030` = `1408.1481`, plus `19/19` of `Lehmann 2001 GEB`), `OpenAlex` single-work, `OpenCitations v2`, `DataCite`, `Zenodo`, `HAL`, `Palomar`, `HexagonMath`, `GitHub` (`issues` + `repositories`), `isitsolved.com`, `novelty_grep.py`, and `search_web` (incl. `WRS-P`).

## 1. Verbatim Primary Source Check

- `tools/.arxiv_cache/eprint/cs_0202030.src` (SHA-256 `7461c03f085b02adb0d622a4ab7c8847e97f063eb43f80074c6c4fd6fff4b488`, unpacked `CoRR.tex`, 46,682 B):
  - `L741–763` (`def:qualprop`: `p-big`, `p-small`, `p-sum`, `p-inc`): **match `TARGET.md` verbatim.**
  - `L871–893` (`def:families`: total, standard, purely non-standard): **match `TARGET.md` verbatim.**
  - `L895–898` (Conjecture: *"any generalized qualitative plausibility structure is the intersection of all the total g.q.p. that extend it. This conjecture stands, even though such structures are not closed under intersection."*): **match `TARGET.md` verbatim.**

## 2. Citation Closure (`77/77` `S2` + `19/19` `GEB`)

- **`S2[ARXIV:cs/0202030]` (`HTTP 200`):** `59b93327...`, `citationCount: 77`, **`77/77` returned (`next=None`)** (`> OA W1592780938 c=22 [2016:1]`, `0` in `2017–2026`). Inspected all `77/77` titles (G1 had checked top 50).
- **Direct scans of `arXiv` citers:**
  - `1809.10620` (*Operations on Partial Orders*, 2018): `paper.tex:L2321` bibliography-only citation.
  - `1207.4117` (*A Unified framework for order-of-magnitude confidence relations*, Dubois–Fargier UAI'04 PS): cites Lehmann (1996) for comparative/big-stepped probabilities; `L2709` conjecture concerns OM-relations, not g.q.p.
  - `cs/0202029` (Lehmann 1998, *Nonstandard Numbers for Qualitative Decision Making*): `paper.tex:L814` bibliography-only.
  - `cs/0202023` (Lehmann 2001, *Expected Qualitative Utility Maximization*, *GEB*): `paper.tex:L1982` bibliography-only.
  - `1301.7371` (*Comparative uncertainty, belief functions and accepted beliefs*, PDFKit 8 pp.): cites only in references (`L857–858`).
- **`S2[DOI:10.1006/game.1998.0787]` (`Lehmann 2001 GEB`, `HTTP 200`):** `19/19` returned (`next=None`, `OA W1973971460 c=21 [2023:2, 2017:1, 2015:2, 2013:1]`, `OCv2 15`). Top 12 newest titles checked — non-Archimedean utilities, hyperreal Pascal's wager, social aggregation — unrelated.
- **`OA` & `OCv2` follow-ups:** `10.1145/581771.581772` (*Dubois et al. 2002 JACM*): `OA c=78`, `OCv2 39`; `10.14736/kyb-2014-2-0189` (*Capotorti–Coletti–Vantaggi 2014*): `OA c=20`, `OCv2 4`.

## 3. Full Registry Sweep
- **`tools/isitsolved_watch.py query --no-fail`:** `0202030`, `1408.1481`, `Savage revisited`, `qualitative plausibility` — all `{}`; `generalized qualitative probability` (`1` unrelated: Beal's conjecture); `g.q.p.` (`462` noisy acronym hits).
- **`tools/novelty_grep.py`:** `0` hits across `0/457` files.
- **`arXiv API`:** `all:"generalized qualitative probability"` (`2`: `1408.1481v1` and `cs/0202030v1` themselves); `all:"generalized qualitative plausibility"` (`0`).
- **`DataCite`:** `"generalized qualitative probability"` (`HTTP 200`, `2`: `cs/0202030` and `1408.1481` themselves); `"1408.1481"` (`0`), `"generalized qualitative plausibility"` (`0`), `"0202030"` (`7` unrelated GBIF datasets).
- **`Zenodo`:** all `4` queries `HTTP 200`, `0` hits.
- **`HAL`:** `"generalized qualitative probability"` (`0`), `"Savage revisited"` (`0`); `0202030` (`1` unrelated), `1408.1481` (`4` unrelated).
- **`Palomar` (`rev=3915`, `3936/2977`):** `0202030` (`0`), `1408.1481` (`0`), `Lehmann` (`0`), `qualitative probability` (`1`: `PALOMAR-2026-09-25-000015` Scott's measurement structures — unrelated), `Savage` (`1`: `PALOMAR-2026-10-28-000020` Hewitt–Savage zero-one law — unrelated).
- **`HexagonMath`:** all `3` queries `HTTP 200`, `0` hits.
- **`GitHub` (unquoted):** `issues` `0202030` (`16` noise), `1408.1481` (`0`), `generalized qualitative probability` (`1,848` generic unquoted noise, top 4 inspected); `repositories` `0202030` (`1` noise), `1408.1481` (`2` noise), `generalized qualitative probability` (`0`).
- **`search_web` (incl. `WRS-P`, `Capotorti–Ferretti 2008`, `Ognjanović 2020`, `Ilić-Stepić 2010`):** `0` counterexamples or settlements found.

## 4. Residuals / Disclosed Gaps
- `OpenAlex filter=cites:` / `search`: `HTTP 429` globally until `~2026-12-23T04:40Z` (single-work counts obtained; `S2` returned `77/77`).
- `S2[ARXIV:1408.1481]`: `HTTP 429` (covered via `S2[ARXIV:cs/0202030]` `77/77`, same paper).
- `6` older/other `arXiv` citers (`1401.3444`, `cs/0311026`, `1301.6694`, `1301.7372`, `1302.1537`, `1302.4930`) not individually `.tex`-scanned.
- Paywalled VoRs/books/theses (*UAI'96*, *Kybernetika'14*, *MSCS'08*, *Springer'20* `978-3-030-52954-3`, *FSS'18*, *PIM'10*, *JACM'02*, *ENTCS'07*, *JIGPAL'08*) and `DBLP` Anubis PoW (not accessed).
- `GH issues generalized qualitative probability`: `1,848` broad hits (top `4` inspected).
