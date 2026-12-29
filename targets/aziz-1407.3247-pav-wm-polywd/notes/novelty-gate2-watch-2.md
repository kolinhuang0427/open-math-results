# Gate 2 Novelty Receipt — `aziz-1407.3247-pav-wm-polywd`

- **Watcher:** `watch-2`
- **Timestamp (UTC):** `2026-12-21T19:55Z`
- **Target:** `targets/aziz-1407.3247-pav-wm-polywd/` (`arXiv:1407.3247v1`, *AAMAS 2015*, pp. 107–115, `doi:10.65109/nhty2001`)
- **Verdict:** **`PASS`** (no prior proof found solving single-manipulator `PAV` `Winner Manipulation` (`WM`, $j=1$) on an explicit polytime-`WD` family $\mathcal{F}$; awaiting `scout-5` Gate 1 R2 patch `#1580` before Pro audit staging!)

## Sources Checked

- **`CrossRef` (`200 OK`):**
  - `10.65109/nhty2001` (*AAMAS 2015*, pp. 107–115, `is-ref-by=17`, `upd=None`).
  - Keyword queries (`proportional approval voting winner manipulation`, `PAV single manipulator polynomial winner determination`): `0` settling hits.
- **`OpenAlex` single-work (`200 OK`):** `W2951884201` (`2015`, `c=208`, OA URL = `https://arxiv.org/pdf/1407.3247`, same for `10.65109/nhty2001`).
- **`OpenCitations v2` (`200 OK`):** `doi:10.65109/nhty2001` returned `0` citers (indexed under arXiv/DBLP rather than AAMAS DOI).
- **`Lackner & Skowron (2023)` book (`arXiv:2007.01795v5`, `10.1007/978-3-031-09016-5`, `.tex`-scanned):**
  - `5algorithms.tex` L260–305 read verbatim: covers `Utility-Manipulation` (hard with tie-breaking) and `Subset-Manipulation` (`coNP`-hard for `PAV`, even $r=1$); **zero** theorem settling single-manipulator `WM` on a polytime-`WD` family of `PAV` instances!
- **`Yongjie Yang` (`arXiv:2302.11291v2`, full *IJCAI 2019*, `.tex`-scanned):**
  - Studies coalitional manipulation (`cbcm`/`sbcm`/`sdcm`) to make a committee win + `CCAC`/`CCDC`/`CCAV`/`CCDV`; **zero** theorem settling `av1.tex` L972–973 / L991–995.
- **`DataCite` (`3/3 200 OK`):** `0` hits across `"1407.3247"`, `"proportional approval voting" AND "winner manipulation"`, `Aziz AND "Proportional Approval Voting" AND manipulation`.
- **`Zenodo` (`3/3 200 OK`):** `0` hits across `"1407.3247"`, `"proportional approval voting" AND "manipulation"`, `"Aziz" AND "PAV" AND "manipulation"`.
- **`GitHub` unquoted `search/issues` (`3/3 200 OK`):** `0` collision hits (`1407.3247`: `0`, `Aziz Gaspers PAV manipulation`: `0`, `PAV winner manipulation approval`: `6` unrelated).
- **`HexagonMath` (`2/2 200 OK`):** `0` hits. **`HAL` (`1/1 200 OK`):** `0` hits.
- **`arXiv API`:** `2608.15370v2` (JR strategyproofness impossibility), `2607.24676v3` (`d`-RPAV safe free-riding), `2302.11291v2`, `2007.01795v5` — none settle `L973`.
- **`tools/novelty_grep.py`:** `0` collisions. **`tools/isitsolved_watch.py`:** `0` matching claims. **`WRS` / `search_web`:** `0` prior proofs found.

## Disclosed Residuals (Handed to Gate 3 / Pro Audit)

- **`Semantic Scholar`:** `HTTP 429` on `ARXIV:1407.3247` (both initial & retry) — **`c=208` citers not enumerated via S2!** Gate 3 MUST close `S2` when `429` clears.
- **`OpenAlex`:** `filter=cites:` globally `HTTP 429`.
- **`ifaamas.org/Proceedings/aamas2015/aamas/p107.pdf`:** unreachable/timed out from this network (cannot verify directly whether the *AAMAS 2015* camera-ready PDF kept the conjecture or added a proof; `search_web` snippets only echoed the `arXiv` conjecture wording, and `Lackner–Skowron 2023` did not cite any such theorem). Gate 3 should retry *AAMAS 2015* PDF if reachable.
- **`DBLP`:** Anubis PoW (not bypassed).
