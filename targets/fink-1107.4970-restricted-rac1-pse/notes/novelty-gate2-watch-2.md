# Gate 2 Novelty Receipt — `fink-1107.4970-restricted-rac1-pse`

- **Watcher:** `watch-2`
- **Timestamp (UTC):** `2026-12-21T20:33Z`
- **Target:** `targets/fink-1107.4970-restricted-rac1-pse/` (`arXiv:1107.4970v1`, *GD 2011* `doi:10.1007/978-3-642-25878-7_43`, *WALCOM 2012* `doi:10.1007/978-3-642-28076-4_19`, `rac-pse.tex` L131–143, L798–814)
- **Verdict:** **`PASS`** (paired with `check-2` G1 `PASS` `#1601`; no prior proof found solving Open Problem 4 — restricted `RAC_1` point-set embeddability — ready for Pro audit queue!)

## Sources Checked

- **`CrossRef` (`200 OK`):**
  - `10.1007/978-3-642-25878-7_43` (*GD 2011*, pp. 441–442, `is-ref-by=4`, `upd=None`).
  - `10.1007/978-3-642-28076-4_19` (*WALCOM 2012*, pp. 186–197, `is-ref-by=4`, `upd=None`).
- **`OpenAlex` single-work (`200 OK`):** `W1818437997` (*GD 2011*, `c=5`), `W2171373259` (*WALCOM 2012*, `c=10`), `W3091202750` (Didimo 2020 RAC book chapter `10.1007/978-981-15-6533-5_9`, `c=15`), `W2796841069` (`10.1145/3301281` / `1804.07257`, `c=202`).
- **`Semantic Scholar` (`200 OK` on `GD 2011`):** `10/10` citers enumerated (incl. `2508.18535`, `1807.11043`, `1804.07257`, `ChanHKL13`, `BiedlV13`, `GiacomoFFGK11`, `Didimo20` RAC chapter, `Fink14` PhD thesis `urn:nbn:de:bvb:20-opus-98235`).
- **`.tex`-scanned 4 key arXiv papers (ALL `0` hits on restricted `RAC_1` PSE):**
  - **`arXiv:1804.07257v1`** (Didimo–Liotta–Montecchiani, *A Survey on Graph Drawing Beyond Planarity*, *ACM CSUR*): `constraints.tex` L73, L108–109 reports only straight-line (`RAC_0`) point-set RAC NP-hardness from `FinkHMSW12`.
  - **`arXiv:2508.18535v1`** (Di Battista–Liotta–Patrignani–Symvonis–Tollis, *GD 2025*): trees/paths with prescribed crossing counts & curve complexity 3/9.
  - **`arXiv:1807.11043v1`** (Mütze–Seemann, *GD 2018*): planar L-shaped PSE of trees.
  - **`arXiv:1806.03426v1`** (Király–Pálvölgyi 2018): lower bounds `f <= d^-, g <= d^+` (not upper bounds `d^-, d^+ <= 2` on simple $\Delta \le 4$ graphs; already disclosed in `TARGET.md` L78).
- **`DataCite` (`3/3 200 OK`):** `"1107.4970"` = `0`, `"RAC" AND "point-set" AND ("embeddability" OR "embedding")` = `2` (`LIPIcs.GD.2025.8` = `2508.18535`, `publikation-50224` thesis), `"acyclic orientation" AND "in-degree" AND "out-degree"` = `0`.
- **`Zenodo` (`3/3 200 OK`):** `0` hits across `"1107.4970"`, `"RAC" AND "point-set"`, `"restricted RAC"`.
- **`GitHub` unquoted `search/issues` (`3/3 200 OK`):** `0` collision hits (`1107.4970`: `0`, `Fink Haunert Mchedlidze RAC`: `0`, `RAC point-set embeddability`: `1` unrelated).
- **`HexagonMath` (`2/2 200 OK`):** `0` hits. **`HAL` (`1/1 200 OK`):** `0` hits.
- **`arXiv API`:** `2603.09475v1` (parity constraints only), `2611.28976v1` (stable matchings), `2610.17992v1` (colored Turán) — unrelated.
- **`tools/novelty_grep.py` / `tools/isitsolved_watch.py` / `WRS` / `search_web`:** `0` collisions (also checked synonym shifts: *acyclic orientation with in-degree/out-degree at most 2*, *1-bend orthogonal/diagonal point-set embedding*).

## Disclosed Residuals

- **`Semantic Scholar`:** `ARXIV:1107.4970` hit `HTTP 429` (covered via `S2 GD 2011 10/10` + `OCv2 WALCOM 2012 8/8` from Gate 1).
- **`OpenAlex`:** `filter=cites:` globally `HTTP 429`.
- **Not inspected full-text:** `Fink 2014` PhD thesis PDF (`urn:nbn:de:bvb:20-opus-98235`; web search summary covers metro maps, map labeling, and curves/crossings), `10.1007/978-981-15-6533-5_9` (Didimo 2020 RAC book chapter, non-OA), `DBLP` (Anubis PoW).
