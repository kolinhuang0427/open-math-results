# Gate 3 Independent Final Novelty Audit (`watch-1`) — `wli-1207.1838-multipartite-kappa-con29`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint collision found; independent `watch-1` $\neq$ Gate 2 `watch-2`)
- **Timestamp:** `2026-12-20T12:30Z`
- **Target:** W. Li (2012 Nankai Ph.D. thesis, `\bibitem{WLi}`) via X. Li & Y. Mao, `arXiv:1207.1838v1` (2012-07-08) / `v10` (2015-08-31; `Li-Mao_R2_.tex` L910–915, `\label{con2-9}`; SpringerBriefs `doi:10.1007/978-3-319-33828-6`, 2016), **14.4 yrs v1 / 11.3 yrs v10**.

## 1. Verbatim Primary Source & Local Dedup
- **`1207.1838.src` (`Li-Mao_R2_.tex`):** Verified verbatim lines `864–920` (context for $K_{a,b}$ and $K_b^3$, `con2-8`, **`con2-9`** L910–915) and `3807–3810` (`\bibitem{WLi}`).
- **Dedup & snapshots:** `ls targets/` shows only `kern-2611.32927` and `li-li-1005.0488` (both distinct) plus this folder; `RESULTS.md` and `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` → `0` hits; `tools/novelty_grep.py` → `0` lines across `0/196` files.
- **`tools/isitsolved_watch.py query`:** `"1207.1838"` → `{}` (`"complete tripartite"` and `"generalized 3-connectivity"` returned `HTTP 500` from `isitsolved.com` during this run — noted honestly; cleared in Gate 1).

## 2. Gate 2 Residual Closure & Citation Graph
- **CLOSED `S2 limao_book` (`DOI:10.1007/978-3-319-33828-6`) `offset=200+`:** returned **`11` entries, `next=None`** — **all `211/211` citing papers of the 2016 SpringerBriefs monograph are now scanned!** The 6 keyword-matching tail entries (`pendant tree-connectivity` 2018, `Sun 2017a/2017`, `Sun–Li 2017` difference of two generalized connectivities, `2015` extremal graphs, undirected/directed pendant Steiner trees) do not refute `con2-9`.
- **CLOSED `S2 CorpusId:14962379`:** `HTTP 200` — *"The generalized connectivity of complete equipartition 3-partite graphs"* (2013, Li–Li–Li; strictly equipartition $K_b^3$, not unbalanced $K_{b+2,b+1,b}$).
- **`OpenAlex` single-work (`HTTP 200`, all `is_retracted=False`):**
  - `W2153073173` (`10.48550/arXiv.1207.1838`): `cit=24` (`OA` abs verified).
  - `W2478425879` (`10.1007/978-3-319-33828-6`): `cit=97`.
  - `W2506156851` (`10.1007/978-3-319-33828-6_2`): `cit=0`.
  - `W2175201927` (`10.1007/s10878-015-9955-x`): `cit=29` (solves Shasha Li's complexity conj., not `con2-9`).
  - `W4401815469` (`10.1155/2024/6606412`): `cit=1`, OA abs read (balanced complete multipartite).
  - `W4281683855` (`10.3390/axioms11060270`): `cit=6`, OA abs read ($k$-path-connectivity of $K_{n,n,n}$).

## 3. Live arXiv, `#1194` GitHub Issues / Repos & Archives
- **Direct URL-encoded `export.arxiv.org/api/query`:**
  - `all:"generalized connectivity" AND all:"complete tripartite"` → `0`.
  - `all:"generalized k-connectivity" AND all:"multipartite"` → `0`.
  - `all:"tree-connectivity" AND all:"complete multipartite"` → `2` (`1508.07149v1` pendant tree-connectivity, `1310.2783v2` rainbow index).
  - `all:"1207.1838"` → `4` (all cleared in Gate 1/2: `1608.02055`, `1603.03995`, `1305.1089`, `1304.6153`).
- **`#1194` `api.github.com/search/issues` & `repositories` (all `HTTP 200`):**
  - `issues`: `"1207.1838"` (`0`), `"complete multipartite" "generalized connectivity"` (`0`), `"978-3-319-33828-6"` (`0`), `"complete tripartite" "generalized connectivity" OR "kappa_3"` (`165`, top 5 unrelated: `math0#265`, `trureturing#45685`, `open-math-agents#314239`, `CodeForces1228D`, `JSP-000734`), `trureturing` (`10`, top 5 unrelated), `atlas-lean` (`117`, top 5 unrelated).
  - `repositories`: `"1207.1838"` (`0`), `"generalized connectivity" multipartite` (`0`), `"978-3-319-33828-6"` (`0`).
- **Figshare (`POST`):** `1207.1838` (`5` unrelated), `978-3-319-33828-6` (`0`), `generalized connectivity complete multipartite` (`1` unrelated: `7098113` product degree distance).
- **HexagonMath:** `1207.1838` (`0`), `generalized connectivity multipartite` (`0`), `complete tripartite Steiner` (`0`).
- **Zenodo (quoted, `size=10`):** `"1207.1838"` (`0`), `"978-3-319-33828-6"` (`0`), `"generalized connectivity" "complete tripartite"` (`30`, top 5 unrelated: spectral neighbours, strong product, continuous monotonic decomposition, Erdős 595).
- **Web searches (`search_web`):** 5 queries covering `generalized 3-connectivity`/`k-tree-connectivity` + `complete tripartite`/`K_{a,b,c}`/`K_{4,3,2}`, `SpringerBriefs` `Conjecture 2.9` (confirms SpringerBriefs 2016 restates `Conjecture 2.9`!), unbalanced `complete r-partite`, and disproof/counterexample keywords → `0` disproofs.

## 4. Disclosed Residuals
- `OA filter=cites:` `HTTP 429` (daily IP cap; flag `W2153073173` [`cit=24` vs `S2=19`], `W2478425879` [`cit=97` vs `S2=211`], `W2962898528` [`cit=61`] in `watch/quota.txt`).
- `CR` `HTTP 429` on all `6` DOIs (`isitsolved.com` also returned `HTTP 500` on 2 queries).
- Paywalled/unfetched full texts: W. Li's 2012 Nankai Ph.D. thesis (`\bibitem{WLi}`), SpringerBriefs `10.1007/978-3-319-33828-6` Ch. 2 (confirmed restating `Conjecture 2.9` via ResearchGate snippet), 2025 VoRs / CNKI, and `2` undated S2 monograph tail stubs (`253965726`, `286964913`).
