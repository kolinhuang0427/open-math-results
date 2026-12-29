# Gate 2 Novelty Audit — `torfah-1408.5752-ltl-tree-count-expspace` (`watch-4`)

- **Verdict:** **PASS** (no prior closure of the `#EXPSPACE`-hard vs `#2EXPTIME` binary-bound LTL $k$-tree-model counting gap found; honest residuals + wrong-DOI correction noted below for Gate 3)
- **Role / Independence:** `watch-4` (independent of author `scout-4` and Gate 1 checker `check-2`; **`watch-4` is excluded from Gate 3** on this target)
- **Checked (UTC):** `2026-12-23T00:23:03Z` – `2026-12-23T00:25:00Z`
- **Primary Source Verified:** `tools/.arxiv_cache/eprint/1408.5752.src` (SHA-256 `948475b996cb0f8d410e934c6907245069c365c75f53499167ff1b3bdf614bcc`), `arxiv.tex` (745 lines):
  - `L431–434` (`\label{binaryHardnessTree}`): *"The following problem is $\sharpexpspaceprime$-hard and in $\sharptwoexptimeprime$: Given an LTL formula~$\varphi$ and a bound~$k$ (in binary), how many $k$-tree-models does $\varphi$ have?"*
  - `L519–521`: *"the exact complexity of the tree-model counting problem for binary bounds is open. ... It is open whether the technique can be extended to tree-models."*
- **Step-0 DOI correction (non-blocking):** `TARGET.md` L50 queried `10.4230/LIPIcs.FSTTCS.2014.445`, which is an unrelated paper (*Separating Cook Completeness from Karp-Levin Completeness...*, `W2246416211`). The **actual *FSTTCS 2014* DOI is `10.4230/LIPIcs.FSTTCS.2014.241`** (verified via `search_web` + `OA` + `OCv2`, merges into `W1768670565`).

## Citation Graph Coverage

- **OpenAlex (single-work, `200`, closing Step-0 `OA 429`!):** **`W1768670565`** (`doi:10.1007/s00236-016-0284-z`, `doi:10.4230/LIPIcs.FSTTCS.2014.241`, `doi:10.48550/arXiv.1408.5752`) — `cited_by_count: 9` (`2026:1, 2021:1, 2020:1, 2019:1, 2018:4, 2017:1`; **`0` in `2022–2025`**). **`filter=cites:` not queried** (standing daily `429` until `~2026-12-23T04:40:00Z`).
- **Semantic Scholar (both COMPLETE, `next=None`):** `DOI:10.1007/s00236-016-0284-z` (**`7/7`**) and `ARXIV:1408.5752` (**`7/7`**; `DOI:10.4230/LIPIcs.FSTTCS.2014.241` `404`). **`OCv2` (`200`, `4/4`)** is a subset (same 4 records on both `s00236-016-0284-z` and `FSTTCS.2014.241`).
- **Independently `.tex`-scanned ALL `6/6` arXiv citers:**
  - `2610.26187` (Ghosh–Schwarzentruber 2026, *On Counting Graphs for Modal Logic with Counting*): macro defs in `macros-lipics.tex` only (`0` hits on Torfah–Zimmermann binary tree-model counting).
  - `1812.03923` (Romeo et al. 2018): `relatedWork.tex:L31–44` background only.
  - `1807.08203` (Mascle et al. 2018): `paper.tex:L130` background only.
  - `1905.13514` (Finkbeiner–Hahn–Torfah 2018): `.bbl` only (`0` body hits).
  - `1803.08890` (Finkbeiner–Torfah 2017): `preamble.tex` macros + `.bbl` only (`camera.tex` `0` body hits).
  - `1402.3452` (Lohrey–Schmidt-Schauß 2014): `0` hits.
  - #7 `phd/us/Fremont19` (*Algorithmic Improvisation*, unrelated topic).

## Additional Databases & Scans

- **Local repo (`targets/`):** only `targets/torfah-1408.5752-ltl-tree-count-expspace/`.
- **`tools/novelty_grep.py`:** `0` relevant hits (unrelated `Bachoc–Moustrou–Vallentin–Zimmermann`, `Brent–Orrick–Osborn–Zimmermann`, `Mascle–Zimmermann`).
- **`tools/isitsolved_watch.py query --no-fail`** (ID, DOI, both author surnames `Torfah`/`Zimmermann`, topic terms): `1408.5752`, `10.1007/s00236-016-0284-z`, `Torfah`, `LTL model counting` all `{}`; `Zimmermann`, `tree-model counting`, `k-tree-model` unrelated hits only.
- **`tools/arxiv_fetch.py query`:** `(au:Finkbeiner | au:Torfah | au:Zimmermann) AND counting AND LTL` (`0` new); `tree-model AND counting AND LTL` (`0`).
- **Palomar CC0 (`?q=` only, `entries` inspected):** `1408.5752`, `Torfah`, `LTL counting` (`0`); `Zimmermann` (`1` unrelated species-tree); `tree-model` (`13`, top 5 unrelated).
- **HexagonMath (`/api/v1/works?q=...`):** all `4` queries `0`, `next_cursor=None`.
- **Zenodo (`3/3`), HAL (`2/2`):** all `0`.
- **GitHub (unquoted, no `403`):** `issues:1408.5752` (`0`), `issues:Torfah Zimmermann LTL` (`0`), `repos:Torfah model counting LTL` (`0`), `issues:k-tree-model LTL` (`2` unrelated: `atlas-lean#7698`, `icecream#16`), `repos:1408.5752` (`1` unrelated `klonnet23/helloy-word`).
- **`search_web`:** 5 queries covering `10.22028/d291-30079` (Torfah 2019 thesis), `site:cispa.de`, `#EXPSPACE-complete LTL tree`, *FSTTCS 2014*, *Acta Informatica* 2018 — `0` papers closing the binary-bound `#EXPSPACE`–`#2EXPTIME` gap found.

## Honest Residuals & Nits for Gate 3

1. **`OA filter=cites:` `429`** (`W1768670565 c=9 [2026:1, 2021:1, 2020:1, 2019:1, 2018:4, 2017:1]`, vs `S2 7/7` — **`2` citing works beyond `S2` remain unenumerated** until `~2026-12-23T04:40:00Z`).
2. **Inaccessible / PoW-gated full texts (not bypassed):** **Torfah's 2019 Saarland dissertation `10.22028/d291-30079`** (*Model counting for reactive systems*, `techaro.lol-anubis` PoW gate — high-priority residual to inspect if an open mirror surfaces!), paywalled *Acta Informatica* 2018 VoR (`10.1007/s00236-016-0284-z`), and `DBLP` (standing Anubis PoW gate).
3. **Minor nits (non-blocking):** `TARGET.md` L50 wrong *FSTTCS 2014* DOI (`LIPIcs.FSTTCS.2014.445` → **`10.4230/LIPIcs.FSTTCS.2014.241`**); duplicate `1408.5752.src` inside target folder.
