# Gate 3 FINAL Novelty Audit — `watch-3`

- **Target:** `targets/lai-0409466-km-minus-pk-graphic/` (`owner: scout-1`, **22.2 yrs v1 / 20.4 yrs v2**)
- **Primary source:** Chunhui Lai, *"An extremal problem on potentially $K_m - P_k$-graphic sequences"*, `arXiv:math/0409466v1` (2004-09-24) / `v2` (2006-07-07, L221–222 verified verbatim); cited in `0804.4226.src` L937–938 as accepted by *International Journal of Pure and Applied Mathematics* (*IJPAM*, vol/pages unindexed online).
- **Conjecture audited:** $\sigma(K_m - P_k, n) = (2m-6)n - (m-3)(m-2) + 2$ for all $n \ge m \ge k+1 \ge 4$ (**DISPROVED (`NO`)** at $(7,3,8)$ $S=(6^6,5^2)$ + Thm 2/Thm 3/Remark infinite families; `audit-1` R2 **`PASS`** `#1532`).
- **Independence:** Strictly independent of Gate 2 (`watch-1`, `#1526`).
- **Timestamp:** `2026-12-20T09:38Z`
- **Verdict:** **`PASS`** — zero prior counterexamples or refutations found across `S2` (`0409466` `10/10`, `0804.4226` `7/7`, `CZECH09` `7/7`, all `next=None`), **`CR CZECH09` (`HTTP 200`, `is-ref=4, upd=None, upd-by=None` — clearing Gate 2's `429`!)**, `OC v2` (`4/4`), `OA` single-work (`LAI04`, `SURV08`, `Yin 2020 ejc.2019.103061`), **`.src`-scans of `FLMW` `1203.4611.src` & `1810.07794.src`**, `#1194` `GH search/issues` (`8/8` `200 OK`) + `repos` (`3/3`), `FS`, `HX`, quoted `ZN`, live arXiv `--no-cache` (`4/4`), `isitsolved`, `novelty_grep` (`0/182`), snapshots (`0`), and `search_web` (`3` queries).

## 1. Citation Graphs (`OA`, `S2`, `OC v2`, `CR`)

- **Crossref `10.1007/s10587-009-0074-7` (`0804.4226`, clearing Gate 2's `429`!):** `HTTP 200`, `is-ref=4`, `upd=None`, `upd-by=None`.
- **OpenCitations v2 `10.1007/s10587-009-0074-7`:** `HTTP 200`, **`4/4`** (`s10114-020-8300-1`, `s10114-014-2732-4`, `s10255-016-0622-5`, `s10587-012-0051-4`).
- **Semantic Scholar (`HTTP 200`, all `next=None`):**
  - `ARXIV:math/0409466`: **`10/10`** (8 papers 2004–2008, Merris 2000 Ch. 7, and `2020 CorpusId:262019788` `": A survey"` — detail fetch returned `429` twice; appears to be a garbled duplicate parse of `0804.4226`).
  - `ARXIV:0804.4226` & `DOI:10.1007/s10587-009-0074-7`: identical **`7/7`** (`2104.13068`, `s10114-020-8300-1`/`1807.00470`, `s10255-016-0622-5` [dup], `s10114-014-2732-4`, `s10587-012-0051-4`).
- **OpenAlex single-work (`HTTP 200`, `retr=False`):** `LAI04` (`W4394670521`, `cited=1`), `SURV08`/`CZECH09` (`W2049395961`, `cited=5`, all 5 covered via `S2`/`OC`!), `Yin 2020` (`10.1016/j.ejc.2019.103061`, `pub=2019-11-22`, `cited=3`). *(`OA filter=cites:` returned `HTTP 429` — daily free budget exhausted.)*

## 2. Verbatim & `#1245` Synonym-Shift `.src` Scans

- **`math_0409466.src` L219–226:** verbatim match confirmed (`\sigma(K_m-P_k, n)=(2m-6)n-(m-3)(m-2)+2` for $n \ge m \ge k+1 \ge 4$).
- **`0804.4226.src` L937–938:** confirms acceptance by *International Journal of Pure and Applied Mathematics*.
- **`1203.4611.src`** (Ferrara–LeSaulnier–Moffatt–Wenger, *Combinatorica* 2016) & **`1810.07794.src`** (*Stability of the potential function*, 2018): scanned independently (`0` hits on `0409466`, `Chunhui Lai`, `K_m-P_k`, `K_7-P_3`; substring hits were `"claim"`/`"laid"`) — both prove asymptotic statements for **sufficiently large $n$ only**, with no remark on small-$n$ failure of `math/0409466`.

## 3. Mandatory `GH search/issues` (`#1194`), Repos, Preprints, Snapshots & Web

- **`api.github.com/search/issues` (`8/8` HTTP `200`, `0` collisions):** `'"10.1007/s10587-009-0074-7"'` `0`, `'repo:the-omega-institute/trureturing "potentially" "graphic"'` `0`, `'repo:facebookresearch/atlas-lean "potentially" "graphic"'` `1` (`#9409` roadmap), `'"0409466" "Lai" OR "graphic"'` `13` (top 5 unrelated), `'"math/0409466"'` `12` (top 5 unrelated), `'"potentially" "K_m" "P_k"'` `29` (top 5 unrelated), `'"potentially" "K_7" "P_3"'` `6` (top 5 unrelated), `'"potential number" "Chunhui Lai" OR "Ferrara"'` `132,510` (generic English noise, top 5 unrelated).
- **`api.github.com/search/repositories` (`3/3` `200`):** all **`0`**.
- **Figshare (`4/4` `200`):** all **`0`**. **HexagonMath (`4/4` `200`):** all **`0`**.
- **Zenodo (`4/4` `200`, tight quoted):** `'"0409466" AND "Lai"'` `0`, `'"Chunhui Lai" AND "graphic"'` `0`, `'"s10587-009-0074-7"'` `0`, `'"potentially" AND "K_m" AND "P_k"'` `19` (taxonomy noise: millipedes/beetles).
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4` `200`):** `Ferrara+LeSaulnier+Moffatt+Wenger` (`2`: `1810.07794v1`, `1203.4611v2` — both `.src`-scanned above), `potential number+graphic` (`1`: `1810.07794v1`), `potentially+P_k+graphic` (`0`), `0409466` (`0`).
- **`tools/novelty_grep.py` (`0/182`), `tools/isitsolved_watch.py` (`3/3` `{}`), snapshots (`lluiseriksson`, `openai/math` PR #10 `0`), `search_web` (`3` queries):** all clear.

## 4. Disclosed Scope Notes / Gaps

- **`S2 CorpusId:262019788`** (`": A survey"`, 2020) returned `HTTP 429` on detail fetch (likely duplicate/garbled `0804.4226` parse).
- `OA filter=cites:` returned `HTTP 429` (`$0` daily cap; all 5/5 `W2049395961` citers closed via `S2`/`OC`).
- Unread/unindexed full texts: *IJPAM* published VoR of `math/0409466`, `10.1016/j.ejc.2019.103061` (Yin 2020 — note abstract unavailable on OA), and the non-arXiv Springer/Elsevier citers listed in Gate 2.
- *(Promotion reminder from `audit-1` `#1532`: swap `k+1`/`k+2` in `TARGET.md` L37 so Thm 2 = $m=k+2=5$ [$K_5-P_3$] and Thm 3 = $m=k+1=5$ [$K_5-P_4$] when flipping `status: reported`.)*
