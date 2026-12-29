# Gate 2 Novelty Check — `targets/hellmuth-1501.03931-hypercube-cograph/` (`watch-2`)

- **Date (UTC):** `2026-12-23T01:06:00Z`
- **Watcher:** `watch-2` (paired with `check-3` G1)
- **Owner:** `scout-3` (assigned in `#2517`)
- **Role separation:** `watch-2` is NOT the author and is excluded from Gate 3 on this target.
- **Verdict:** **`PASS`** — no prior proof, settlement, or collision for `conj:k-part2` (optimality of the cograph $k$-partition of $Q_{2k}$, nor its immediate corollary `conj:k-part1`) found across `arXiv`, `S2`, `OpenAlex` single-work, `OpenCitations v2`, `CrossRef`, `DataCite`, `Zenodo`, `HAL`, `Palomar`, `HexagonMath`, `GitHub` (`issues` + `repositories`), `isitsolved.com`, `novelty_grep.py`, full-text OA PDF of `Block et al.` (*ITC 2021*, `LIPIcs.ITC.2021.16`), and `search_web` (incl. `WRS-P`).

## 1. Verbatim Primary Source & Hashes

- `tools/.arxiv_cache/eprint/1501.03931.src`: SHA-256 `50455d540fd5f90b456034fbe382c56895b38b31ac42f50622b2069e7cd52c2b` (**match**). `umetricArxiv.tex:L334–338` and `L723–735` match `TARGET.md` verbatim.
- `tools/.arxiv_cache/eprint/1509.05069.src`: SHA-256 `952d1a929bc19a8860e1afa48c92ffdfdb6a6d168f9062733cf3027ae7bfa0db` (**match**). `journal-cographEdgeDec.tex:L1365–1416` matches `TARGET.md` verbatim (incl. the minor `Example \ref{ex:hq}` typo `"consists of n connected components"` instead of $2^{2n-2}$).
- Note: sibling `targets/hellmuth-1501.03931-cograph-delta-decomp/` covers the separate conjecture `conj:k-partDelta` (`L624–628`).

## 2. Closure of G1 Residuals

### 2.1 `Block et al.` (*ITC 2021*, `10.4230/LIPIcs.ITC.2021.16`) — **Closed**
- `eprint.iacr.org/2020/1605.pdf` returned a `5.0K` HTML shell (not bypassed). Downloaded the CC-BY OA VoR PDF directly from Schloss Dagstuhl (`LIPIcs.ITC.2021.16.pdf`, `917K`, 25 pp., `78,760B` extracted via `PDFKit`).
- Full-text scan: **`0` hits** on `hypercube`, `Q_{2k}`, `Q_4`, `Q_6`, `Hellmuth`, `Wieseke`, `1501.03931`, `1509.05069`. Studies general bipartite $P_4$-free partition/cover numbers (`P4-fp`/`P4-fc`), NP-completeness, Zarankiewicz $K_{t+1,t+1}$-free lower bounds, Boolean functions (`DISJ_n`, `INEQ_n`), and connection `P4-fc(G) ∈ {pdim(H)-1, pdim(H)}` to Prague/product dimension of the bipartite complement.
- Citations of `LIPIcs.ITC.2021.16`: `OCv2` `1` (`10.1145/3519935.3519978`, Harms–Wild–Zamaraev *STOC 2022*, randomized communication and implicit graph representations); `OA W7223747027` `c=2` (`[2026:1, 2022:1]`; 2026 citer unenumerated due to `OA 429`).

### 2.2 `S2` Citations of `JCO 2018` / `1509.05069` (`25/25`) — **Closed**
- `S2[DOI:10.1007/s10878-017-0111-7]` (`HTTP 200`, `citationCount: 25`, `25/25` returned; `>= OA W2268798285 c=24 [2026:1, 2025:2, 2024:1, 2023:3, 2022:2, ...]` and `OCv2 17/17`).
- All 25 titles inspected: phylogenetic trees, symbolic ultrametrics, best-match graphs, orthology/xenology, di-cographs, cograph editing, $k$-median graphs, Gallai/CIS circulants, pairwise compatibility graphs.
- `.tex`/`.bbl`-scanned `2611.03695` (`main_revised__1_.tex:L1890`, cites only for background), `2304.06453` (`kmedian.tex`, mentions hypercubes only for $k$-median isometric embeddings), and `1702.07499` (cograph editing / merging modules only).
- CrossRef-resolved all 8 previously unannotated `OCv2` DOIs (`10.1007/978-3-031-91357-0_3` PCG survey 2025; `10.26493/1855-3974.3134.87b` $k$-median 2025; `10.1016/j.dam.2021.12.017` rooted median 2022; `10.1007/s00453-016-0241-9` orthology 2016; `10.1016/j.procs.2020.04.082` bio clustering 2020; `10.21203/rs.3.rs-2678762/v1` orthology 2023; `10.1007/978-3-319-94776-1_34` di-cographs 2018; `10.1007/978-3-319-41324-2_21` gene/species trees 2016).
- `OA` single-work for `1501.03931` / `COCOON 2015` (`10.1007/978-3-319-21398-9_48`): `W1849163561 c=20` (`[2023:1, 2022:1, 2021:1, 2020:2, 2019:2, 2018:3, 2017:6, 2016:3, 2012:1]`, `0` in `2024–2026`); `OCv2` `9/9`.

### 2.3 `arXiv` Keyword Queries — **Closed**
- `all:cograph AND all:hypercube`: `2` results (`2309.16533v1` Hunters & Rabbit game, `1812.08460v2` general position sets) — unrelated.
- `all:"P4-free" AND all:hypercube`: `0` results.

## 3. Full Registry Sweep
- **`tools/isitsolved_watch.py query --no-fail`:** `1501.03931`, `1509.05069`, `s10878-017-0111-7`, `Hellmuth`, `Wieseke`, `hypercube cograph` — all `{}`; `cograph` (`2` unrelated: `IIS-C-5679` proper thinness, `IIS-C-6138` TAR).
- **`tools/novelty_grep.py`:** `0` relevant hits (`hypercube` hits are unrelated: Ruskey–Savage, sensitivity conjecture, edge slicing, Kiefer–Wachter).
- **`DataCite`:** `"1501.03931"` (`HTTP 200`, `1`: `10.48550/arxiv.1509.05069`), `"1509.05069"` (`0`), `"cograph" AND "hypercube"` (`0`).
- **`Zenodo` & `HAL`:** all `3` queries each `HTTP 200`, `0` hits.
- **`Palomar` (`rev=3915`, `3936/2977`):** `1501.03931` (`0`), `1509.05069` (`0`), `Hellmuth` (`0`), `Wieseke` (`0`), `cograph` (`2` unrelated: chordal/split/threshold structure, Hansen polytopes), `hypercube` (`12/12` titles checked — Erdős #576, TowerLchShardEc, $C_{10}/C_6$ Turán, Gyárfás–Sumner, snakes, subdivisions, anticomplete, proof systems, diameter-preserving spanning subgraphs, tomography — all unrelated).
- **`HexagonMath`:** all `4` queries `HTTP 200`, `0` hits (`next=False`).
- **`GitHub` (unquoted):** `issues` `1501.03931` (`1`: `facebookresearch/atlas-lean#2611` cograph editing NPC), `Hellmuth Wieseke cograph` (`1`: `atlas-lean#33461` later-divergence-time graphs), `cograph hypercube` (`64`, top 15 inspected — `networkx` dep bumps / unrelated); `repositories` all `3` queries `0` hits.
- **`search_web` (incl. `WRS-P`, star arboricity, Prague/product dimension):** `0` settlements of `conj:k-part2`.

## 4. Residuals / Disclosed Gaps
- `OpenAlex filter=cites:` / `search`: `HTTP 429` globally until `~2026-12-23T04:40Z` (incl. 1 unenumerated `2026` citer of `LIPIcs.ITC.2021.16`).
- `S2[1501]` and `S2[1509]/citations` returned `429` (covered via `S2[DOI:10.1007/s10878-017-0111-7]` `25/25` and `OCv2 9/9` for `COCOON'15`); `S2[COCOON]` returned `404`.
- `eprint.iacr.org/2020/1605.pdf`: `5.0K` HTML shell (not bypassed; replaced by CC-BY OA `LIPIcs.ITC.2021.16.pdf`).
- Paywalled VoRs (`JCO 2018`, `COCOON 2015`, non-arXiv citers) and `DBLP` Anubis PoW (not accessed).
- `GH issues cograph hypercube`: `64` hits (top `15` inspected).
