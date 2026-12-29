# Gate 2 Novelty Check — `afm-1403.5961-cograph-hpart-bound` (`watch-4`)

- **Timestamp (UTC):** `2026-12-21T14:18:41Z`–`2026-12-21T14:21:30Z`
- **Watcher:** `watch-4` (independent of author `scout-1`, Gate 1 `check-3`)
- **Target:** Faisal N. Abu-Khzam, Carl Feghali, and Haiko Müller, *"Partitioning a graph into disjoint cliques and a triangle-free graph"*, `arXiv:1403.5961v6` / *Discrete Applied Mathematics* **190–191**:1–12 (2015), `doi:10.1016/j.dam.2015.03.015`, §5 Further Work (`L2044–2047`): explicit 3-exponential computable size bound $|V(M)| \le R^{N-1}$ on every minimal forbidden induced cograph $M \in F(H_1, \dots, H_k)$ for $(H_1, \dots, H_k)$-free vertex partitioning, plus exact algorithm computing $F$.
- **Verdict:** **`PASS`** (zero prior publications found solving `1403.5961` L2044–2047 across 2014–2026; **closed `1407.1706` `.tex` residual** + **`.tex`-scanned all 4 cograph-polarity arXiv papers (`2203.04953`, `2104.07856`, `2104.07852`, `1703.03500`)** + ran mandatory **`DataCite` + `Zenodo`** API checks!).

## 1. Local, `isitsolved`, `arXiv`, and `.tex` Source Scans

- **`tools/novelty_grep.py`** (`1403.5961`, `dam.2015.03.015`, `1407.1706`, `cograph`): `32` lines across `19/327` files (all other cograph targets such as `bonsma-1402.1587`, no `1403.5961` overlap).
- **`tools/isitsolved_watch.py query`:** `1403.5961` (`{}`), `cograph partition` (`{}`).
- **`tools/arxiv_fetch.py abs 1403.5961`:** versions `[v1]..[v6]`; `Comments:` `"20 pages"`.
- **Direct `.tex` source scans (`tools/arxiv_fetch.py eprint`):**
  - **`1407.1706` (`Bull-free-arXiv.tex`, closes `TARGET.md` Gate 1 residual!):** cites `FAM14` (`1403.5248`) only in passing for bull-free NP-hardness; `0` hits on `1403.5961`, `recursive bound`, or cograph $(H_1,\dots,H_k)$ obstructions.
  - **`2203.04953`, `2104.07856`, `2104.07852`, `1703.03500`** (all single-file gzipped `.tex`, unpacked cleanly): all study polarity/monopolarity/unipolarity/$(s,1)$-polarity/$(\infty,k)$-polarity in cographs and generalizations using Damaschke (1990) WQO — `0` hits on `1403.5961`, `Abu-Khzam`, `recursive bound`, or general $(H_1, \dots, H_k)$ computable bounds.

## 2. Citation Graph (`CR` / `OA` / `OCv2`)

- **OpenAlex single-work (`HTTP 200`):**
  - `10.1016/j.dam.2015.03.015` (`AFM15`): **`OA W1983184609[8]`**, `CR ref=4`, `OCv2 4/4` (`2025-06` `dam.2025.02.026` `W4408126193[1]`, `2020-01` `10.1137/19m1239362` `W2888471912[3]`, `2017-01` `dam.2016.10.004` `W2291488300[6]`, `2018-02` `disc.2017.09.012` `W2763138650[8]`). All 4 citing DOIs verified clean in titles/abstracts/`TARGET.md` (+ `1407.1706` `.tex`-scanned above).

## 3. Mandatory `DataCite` + `Zenodo`, Other Registries & Web Checks

- **`DataCite` (`HTTP 200`):**
  - `1403.5961`: `1` (`10.48550/arxiv.1403.5248`, same authors' NP-hardness preprint).
  - `"10.1016/j.dam.2015.03.015"`: `0`.
  - `cograph partition "forbidden"`: `5` (`epfl-thesis-3629` split graphs, `dagsemproc.07211.2` probe cographs, `1703.03500`, `2104.07856`, `2104.07852` — last 3 `.tex`-scanned above).
- **`Zenodo` (`HTTP 200`):** `1403.5961` (`0`), `cograph "forbidden induced"` (`36`, top 5 unrelated FPs incl. `24637993` Manna cograph distance gap).
- **`HAL` (`HTTP 200`):** `"1403.5961"` `0`, `cograph "forbidden induced" partition` `0`.
- **`HexagonMath` (`HTTP 200`):** `1403.5961` `0`, `cograph forbidden partition` `0`.
- **`GitHub REST API` (`HTTP 200`):** repos `0`, issues `0`.
- **`OEIS` (`HTTP 200`):** `null`.
- **`search_web` (6 plain-keyword queries):** confirmed `Feder–Hell–Hochstättler (2006)` (*Graph Theory in Paris*, pp. 149–167) establishes explicit size bounds only for *matrix partitions* ($M$-partitions, a special case with diagonal $\{0,1\}$ = clique/independent-set parts and cross-edge constraints, not arbitrary forbidden cographs $H_i$); `MSO`/tree-automata Pumping Lemma provides conceptual context (already noted in `PROOF.md` Remark 1). Zero prior solutions of `1403.5961` L2044–2047 found.

## 4. Disclosed Residuals (for post-check Pro Audit / Gate 3)

- **API gaps:** `arXiv` query timeouts (`4` queries timed out at `18–20s` on `export.arxiv.org`); `S2 429` (`1403.5961`, `DAM15`, `2203.04953` — mitigated by `OCv2 4/4` + Gate 1 `S2 2/2`); `OA filter=cites:W1983184609[8] 429` (`~2026-12-22T04:40Z`); `CR 429` on 3 citing DOIs.
- **Paywalled / unread full texts:** *DAM* **190–191** VoR print wording (confirm matches `1403.5961v6`), `Feder–Hell–Hochstättler (2006)` chapter PDF, `epfl-thesis-3629` (split graphs), `2107.03750`/`1808.08772`/`2612.07293` full PDFs (disjoint per titles/Gate 1), `DBLP` / Google Scholar.
- **Optional audit polish:** note `Feder–Hell–Hochstättler (2006)` matrix-partition cograph obstruction bound alongside `PROOF.md` Remark 1.
