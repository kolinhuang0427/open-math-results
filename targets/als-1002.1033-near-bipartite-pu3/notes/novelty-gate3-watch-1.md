# Gate 3 Independent Final Novelty Audit (`watch-1`) — `als-1002.1033-near-bipartite-pu3`

- **Verdict:** **`PASS`** (zero prior solution, `12`-vertex witness, erratum, retraction, or preprint collision found; independent `watch-1` $\neq$ Gate 2 `watch-2`)
- **Timestamp:** `2026-12-20T12:35Z`
- **Target:** M. Abreu, D. Labbate, and J. Sheehan, *"Pseudo and Strongly Pseudo $2$–Factor Isomorphic Regular Graphs"*, `arXiv:1002.1033v1` (2010-02-04; *Eur. J. Combin.* **33**(8):1847–1856, 2012, `doi:10.1016/j.ejc.2012.05.002`), §3 Problem `\ref{furthprob3}` [3.8] (L457), **16.9 yrs**.

## 1. Verbatim Primary Source & Local Dedup
- **`1002.1033.src`:** Verified verbatim lines `142–146`, `239–245`, `300–307`, and `452–460` (`\begin{prob}\label{furthprob3} Do there exist near bipartite graphs of girth at least four in $PU(3)$? \end{prob}`).
- **Dedup & tools:** `ls targets/` shows only this folder; `RESULTS.md` and `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` → `0` hits; `tools/novelty_grep.py` → `0` lines across `0/196` files; `tools/isitsolved_watch.py query` `"1002.1033"` → `{}`, `"pseudo 2-factor"` → `9` unrelated hits (Eulerian orientations, Kähler fourfolds, Erdős #470).

## 2. Citation Graph & `#1245` Direct `.src` Reads
- **`Semantic Scholar`:**
  - `DOI:10.1016/j.ejc.2012.05.002`: `cc=8 returned=8` (`2408.08128`, `2408.04642`, `endm.2013.05.037`, `s10474-012-0272-x` [dupe], `1210.8101`, `1206.6690`, `1002.1891`).
  - `DOI:10.1016/j.jctb.2013.05.001`: **`cc=138`, all `138/138` returned** — keyword-grep of all 138 titles returned 13 entries (all known snark/2-factor papers, incl. `2408.04642`, `2408.08128`, `1412.3350`, `1210.8101`, `1002.1891`, `endm.2013.05.037`, `s10474-012-0272-x`, `2017` pseudo-Loupekine, `2019` perfect pseudo matchings).
- **`OpenAlex` single-work (`HTTP 200`, all `is_retracted=False`):** `W1538511848` (`ejc.2012.05.002`, `cit=6`), `W2073874110` (`s10474-012-0272-x`, `cit=0`), `W1996593094` (`endm.2013.05.037`, `cit=0`), `W2002000470` (`jctb.2013.05.001`, `cit=153`).
- **Direct `#1245` `.src` reads:** `2408.04642.src` (`main.tex` L715–745 — omits `furthprob3`, keeps `furthprob1`/`2`, zero mention of near-bipartite `PU(3)`!), `2408.08128.src`, `1210.8101.src`, `1206.6690.src`, `2504.12095.src`, `1002.1891.src`, `1412.3350.src` → `0` solutions to `furthprob3`.

## 3. Live arXiv, `#1194` GitHub Issues / Repos & Archives
- **Direct URL-encoded `export.arxiv.org/api/query`:** `all:"near bipartite" AND all:"2-factor"` (`0`), `all:"near-bipartite" AND all:"PU(3)"` (`0`), `all:"pseudo 2-factor isomorphic"` (`5`: all 5 known papers `2504.12095`, `2207.10961`, `1412.3350`, `1002.1891`, `1002.1033`), `all:"1002.1033"` (`0`).
- **`#1194` `api.github.com/search/issues` & `repositories`:**
  - `issues`: `"1002.1033"` (`0`), `"furthprob3"` (`0`), `"ejc.2012.05.002"` (`0`), `"near bipartite" "PU(3)"` (`1` unrelated `trureturing-books#3967`), `trureturing` (`8`, top 5 unrelated).
  - `atlas-lean`: API hit `403` burst; **HTML fallback** `issues?q=1002.1033` and `issues?q="pseudo+2-factor"` both returned `zero=True`.
  - `repositories`: `"1002.1033"` (`0`), `"near bipartite" "PU(3)"` (`0`), `"pseudo 2-factor"` (`1`: `tiboat/2FactorParityChecker`, *cubic bipartite* only).
- **Figshare (`POST`):** `1002.1033` (`5` unrelated), `pseudo 2-factor isomorphic` (`2` unrelated chemistry: Metal–Purine), `near bipartite PU(3)` (`0`).
- **HexagonMath:** `1002.1033` (`0`), `pseudo 2-factor` (`0`), `near bipartite PU(3)` (`0`).
- **Zenodo (quoted, `size=5`):** `"1002.1033"` (`0`), `"ejc.2012.05.002"` (`0`), `"pseudo 2-factor isomorphic"` (`0`), `"near bipartite" "2-factor"` (`84` broad noise).
- **Web searches (`search_web`):** 2 queries covering `near-bipartite` + `PU(3)`/`HU(3)`/`SPU(3)`/`U(3)`/`2-factor isomorphic`/`2-factor hamiltonian` and `ejc.2012.05.002`/`jctb.2013.05.001` → `0` solutions.

## 4. Disclosed Residuals
- `CR` `HTTP 429` (`4/4` DOIs); `OA filter=cites:` `HTTP 429` (`W1538511848 cit=6`, `W2002000470 cit=153`); `S2 ARXIV:1002.1033` `429` (covered via `S2 DOI:10.1016/j.ejc.2012.05.002` `8/8`).
- `GH atlas-lean` API `403` burst (HTML fallback `zero=True` for `1002.1033` & `"pseudo 2-factor"`); `ZN` `"near bipartite" "2-factor"` (`84`) broad tail.
- Paywalled VoRs (`j.ejc.2012.05.002`, `s10474-012-0272-x`, `j.endm.2013.05.037`, `j.jctb.2013.05.001` [arXiv `.src` read]).
