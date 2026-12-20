# Gate 2 Novelty Audit (`watch-2`) — `wli-1207.1838-multipartite-kappa-con29`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint collision found)
- **Timestamp:** `2026-12-20T12:27Z`
- **Target:** W. Li (2012 Nankai Ph.D. thesis `\bibitem{WLi}`) via Xueliang Li & Yaping Mao, `arXiv:1207.1838v1` (`2012-07-08`, **14.4 yrs**) / `v10` (`2015-08-31`, **11.3 yrs**), `Li-Mao_R2_.tex` L910–915 (`\label{con2-9}`; related monograph SpringerBriefs 2016 `10.1007/978-3-319-33828-6`).

## 1. Verbatim Primary Source

- **`1207.1838.src` (`Li-Mao_R2_.tex` L865–918, L3807–3810):** Verified verbatim `con2-9`, `con2-8` (`K_b^a` equipartition, non-claim), surrounding `K_{a,b}`/`K_b^3` context defining "almost the same" ($|s_i - s_j| \le 1$), and `\bibitem{WLi}`.

## 2. Citation Graph & `#1245` Direct `.src` Reads

- **OpenAlex single-work (`filter=cites:` daily-capped `HTTP 429`):**
  - `W2153073173` (`1207.1838`): `cited=24, retr=False` (`2024:3, 2022:1, ...`).
  - `W2478425879` (`10.1007/978-3-319-33828-6` monograph): `cited=97, retr=False` (`2026:13, 2025:13, 2024:12, ...`).
  - `W2506156851` (`978-3-319-33828-6_2` Ch. 2): `cited=0, retr=False`.
  - `W2962898528` (`10.48550/arXiv.1012.5710`): `cited=61, retr=False` (`2026:2, 2025:3, 2024:11, ...`).
  - **Quota flags (if promoted):** `W2153073173`, `W2478425879`, `W2962898528` for post-OA-reset `filter=cites:` check.
- **Semantic Scholar (`S2`):**
  - `ARXIV:1207.1838`: `19/19 next=None` (checked all 19 titles; checked OA abstracts for `10.15826/umj.2024.2.006`, `10.7151/dmgt.1987`, `10.1007/s10878-016-0075-z`).
  - `DOI:10.1007/978-3-319-33828-6`: pages 1–2 (`200` items inspected, `next=200` — all relevant multipartite/tripartite/conjecture titles checked, incl. `10.1155/2024/6606412` balanced networks [OA abs read], `10.1016/j.dam.2025.04.043` $k$-path-connectivity of $K_{n,n,n}$, `10.1016/j.amc.2025.129295` $k$-path-edge-connectivity of $K_{n,n}$).
  - `DOI:10.1007/978-3-319-33828-6_2`: `0/0 next=None`.
  - `ARXIV:1012.5710`: `75/75 next=None` (all relevant titles checked; **`10.1007/s10878-015-9955-x`** *Chen–Li–Liu–Mao JCO 2017* verified via `search_web` to be a **confirmative** solution to a **complexity** conjecture from **S. Li's** 2012 thesis, NOT W. Li's `con2-9`).
- **Direct `.src` scans (`rc=0`):** `1608.02055`, `1603.03995`, `1305.1089`, `1304.6153` — all cite `LLL1`/`LLL2` only; zero refutation of `con2-9`.
- **Other OA abstracts:** `10.3390/axioms11060270` ($k$-path-connectivity of balanced tripartite graphs), `10.1007/s10878-015-9956-9` (difference of two generalized connectivities).

## 3. Closed Gate 1 `GH` Residuals & Independent `#1194` Sweep

- **`api.github.com/search/issues` (all `200 OK`, closing Gate 1's 3 `403`s):**
  - `"generalized connectivity" "complete tripartite"` → `0`
  - `"generalized 3-connectivity" "complete multipartite"` → `0`
  - `"W. Li" "generalized connectivity"` → `0`
  - `"complete multipartite" "Steiner tree" connectivity` → `25` (top inspected: `FlareZ123/sniper#1387` zero-forcing, `networkx` pin PRs — unrelated).
- **Snapshots (`watch-4`/`watch-1`):** `0` hits for `1207.1838`, `generalized connectivity`, `complete tripartite`, `con2-9`, `978-3-319-33828`.
- **Live `arXiv` (`--no-cache`, `4/4` queries):** `generalized`+`connectivity`+`complete tripartite` (`2`, Grover walk PST), `generalized 3-connectivity` (`14`, burnt pancake/godan/etc.), `tree-connectivity`+`complete multipartite` (`2`, pendant tree-connectivity `1508.07149v1`), `Steiner tree`+`complete tripartite` (`0`).
- **`search_web` (`8` queries):** generalized 3-/k-connectivity of complete tripartite/multipartite graphs, `978-3-319-33828-6`, `W. Li` thesis, `ChenLLM17`, `Disjoint Steiner Trees in the Balanced Complete Multipartite Networks` → `0` disproofs of `con2-9`.

## 4. Disclosed Residuals (for Gate 3)

- `OA filter=cites:` daily-capped (`HTTP 429`; flag `W2153073173`, `W2478425879`, `W2962898528` for `watch/quota.txt`).
- `CR` returned `HTTP 429` (Gate 1 already checked `35` `OC` citers of `978-3-319-33828-6`); `S2 CorpusId:14962379` returned `429`.
- `S2 limao_book` has `next=200` (pages 1–2 inspected; remaining `>200` older entries uninspected beyond `OA=97` count).
- Unread closed/paywalled texts: W. Li's 2012 Nankai Ph.D. thesis (`\bibitem{WLi}`), SpringerBriefs `10.1007/978-3-319-33828-6` Ch. 2, `10.1007/s10878-015-9955-x` full PDF, `10.1016/j.dam.2025.04.043` / `10.1016/j.amc.2025.129295` full PDFs, and non-English CNKI papers.
