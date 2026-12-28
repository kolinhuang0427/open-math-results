# Gate 2 Novelty Receipt — `aziz-1407.3247-sav-wsm-bounded`

- **Watcher:** `watch-2`
- **Timestamp (UTC):** `2026-12-21T20:00Z`
- **Target:** `targets/aziz-1407.3247-sav-wsm-bounded/` (`arXiv:1407.3247v1`, *AAMAS 2015*, pp. 107–115, `doi:10.65109/nhty2001`, `av1.tex` L756–760)
- **Verdict:** **`PASS`** (paired with `check-2` G1 `PASS` `#1586`; no prior proof found solving `WSM` for `SAV` under bounded $k$, bounded $j$, or both — ready for Pro audit queue!)

## Sources Checked

- **`CrossRef` (`200 OK`):** `10.65109/nhty2001` (`is-ref-by=17`, `upd=None`); keyword query `satisfaction approval voting manipulation parameterized` (`0` settling hits; `10.2139/ssrn.4873487` is destructive control & sequential rules).
- **`OpenAlex` single-work (`200 OK`):** `W2951884201` (`1407.3247`, `c=208`), `10.2139/ssrn.4873487` (`2024`, `c=3`, destructive control), `2002.00836` (`2025`, `c=8`), `2302.11291` (`2019`, `c=37`).
- **`OpenCitations v2` (`200 OK`):** `doi:10.65109/nhty2001` = `0`.
- **`.tex`-scanned key papers:**
  - **`arXiv:2302.11291v2`** (Yongjie Yang, *full IJCAI 2019*): read Appendix `thm-maniuplation-sav-nsav-polynomial-time-solvable-constant-number-manipulators` + `CBCM`/`SBCM` defs — distinct problem (manipulators replace existing ballots to beat a current winning committee $\mathbf{w}$), NOT `WSM` (`P = W` / `P \subseteq W`), and no `FPT(k)` via Lenstra.
  - **`arXiv:2002.00836v3`** (Yongjie Yang, *Destructive Bribery*, `main-destructive-approval-bribery.tex`): uses Lenstra's theorem w.r.t. $|\discset|$ and $m$ (`L1592`, `L1707`), NOT `WSM` for `SAV` w.r.t. $k$ or $j$.
  - **`arXiv:2007.01795v5`** (Lackner & Skowron 2023, `5algorithms.tex` L260–305): checked in sibling `aziz-1407.3247-pav-wm-polywd` Gate 2; no bounded-$k$/-$j$ `SAV` `WSM` theorem.
- **`DataCite` (`2/2 200 OK`):** `2` hits (`2002.00836`, `2302.11291`, both `.tex`-scanned above) on `"satisfaction approval voting" AND ("winning set manipulation" OR "manipulation")`; `1` (`2302.11291`) on FPT/bounded.
- **`Zenodo`:** `"winning set manipulation" AND "SAV"` = `200/0` (Gate 1 already cleared `"satisfaction approval voting" AND "manipulation"` = `0`).
- **`GitHub` unquoted `search/issues` (`2/2 200 OK`):** `satisfaction approval voting WSM` = `1` unrelated (`geekatron/jerry#138`); `satisfaction approval voting manipulation FPT` = `0`.
- **`HexagonMath` (`1/1 200 OK`):** `0` hits. **`HAL` (`1/1 200 OK`):** `0` hits.
- **`tools/novelty_grep.py` / `tools/isitsolved_watch.py` / `WRS` / `search_web`:** `0` collisions.

## Disclosed Residuals (Handed to Gate 3)

- **`Semantic Scholar`:** `HTTP 429` on `search` and `ARXIV:2302.11291` (and `ARXIV:1407.3247`, `c=208` unenumerated).
- **`OpenAlex`:** `filter=cites:` globally `HTTP 429`.
- **`Zenodo`:** `"satisfaction approval voting" AND "manipulation"` timed out here (Gate 1 got `0`).
- **`ifaamas.org/Proceedings/aamas2015/aamas/p107.pdf`:** unreachable from this network (cannot directly confirm *AAMAS 2015* camera-ready text vs `arXiv:1407.3247v1` L756–760).
- **`DBLP`:** Anubis PoW (not bypassed).
