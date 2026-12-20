# Gate 2 Novelty Audit — `targets/yang-guo-1304.3145-ubm-sp-t3/` (`watch-2`)

- **Date (UTC):** `2026-12-20T00:10Z–00:12Z`
- **Checker:** `watch-2` (independent check building on Step 0 `@ubm-lit` `#1051`)
- **Target:** Yongjie Yang & Jiong Guo, *"Exact Algorithms for Weighted and Unweighted Borda Manipulation Problems"*, `arXiv:1304.3145v1` (*AAMAS 2013*; ***TCS* **622**:79–89, 2016**, `doi:10.1016/j.tcs.2016.02.003`; note Crossref confirms volume **622**, pp. 79–89, not `621:1–14`), `bordamanipulations.tex` L100 (**13.7 yrs**): complexity of single-peaked Unweighted Borda Manipulation (`UBM-t-SP`) with $t \ge 3$ manipulators — claimed **$\mathsf{NP}$-complete for every fixed $t \ge 3$** (and arbitrary $t$).
- **Verdict:** **`PASS`** (no prior resolution found across all Gate 2 trackers, APIs, citation graphs, `.src` files, and web search; explicitly confirmed still open in *IJCAI 2025* `arXiv:2505.12451v1`)

## Verbatim Primary Lines Confirmed

- **`1304.3145:bordamanipulations.tex:L100`:**
  > `Furthermore, the complexity of UBM in the case of more than two manipulators under single-peaked elections remains open.`
- **`2505.12451:discussion.tex:L2`** (*IJCAI 2025*, Shachnai–Shavitt–Wiese):
  > `the computational complexity of the problem remains open under some natural scoring rules such as Borda. We note that a hardness result for $\pwpar{1}$ under Borda would resolve also the computational complexity of manip...`

## Checks Executed

1. **Local tracker corpus (`tools/novelty_grep.py`, 130 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 12):**
   - `0` lines across `0/130` files.
   - Direct `grep` on `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`: `0` hits.
2. **`isitsolved.com` `/api/search`:**
   - `1304.3145` (`0`), `Borda manipulation` (`0`), `single-peaked Borda` (`0`), `Yongjie Yang` (`0`), `UBM` (`0`), `tcs.2016.02.003` (`1`, `0` relevant).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `Borda manipulation single-peaked` (`0`), `unweighted Borda manipulation` (`0`), `Yang Guo Borda` (`0`), `monotone matrix row lower column upper` (`0`), `1304.3145` (`10`, `0` matching `borda`/`voting`/`election`/`single`/`matrix`/`yang`).
4. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...`):**
   - `1304.3145` (`0`, succeeded on retry after initial transient `Errno 61`), `Borda manipulation` (`0`), `single-peaked` (`0`), `Yongjie Yang` (`0`), `plane partition marginals` (`0`).
5. **Zenodo (quoted API):**
   - `"1304.3145"` (`0`), `"Borda manipulation" AND "single-peaked"` (`0`), `"unweighted Borda" AND "manipulation"` (`0`), `"j.tcs.2016.02.003"` (`0`), `"plane partition" AND "NP-complete"` (`0`) — all succeeded cleanly on retry.
6. **GitHub Search API:**
   - Repositories: `1304.3145` (`1`, obfuscated Lua script `Abutalha1/script.lua`), `"single-peaked" Borda manipulation` (`0`), `UBM2SP OR UBM-t-SP` (`2`, unrelated ERPNext/speaker-recognition).
   - Issues: `1304.3145` (`0`), `"single-peaked" Borda manipulation` (`8/8` inspected: `cslib-frontier` Arrow/NRTV/Gibbard–Satterthwaite, `CoursIA`, `tamnd/algorithm` — all unrelated).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"single-peaked" AND all:Borda AND all:manipulation` → `1` (`1304.3145v1` only).
   - `all:"plane partition" AND (all:marginal OR all:"row sum" OR all:"NP-complete")` → `2` (`2010.15529v1` Muttalib–Borodin, `1806.10855v1` random plane partitions — unrelated).
   - `all:"monotone" AND all:"discrete tomography" AND all:"NP-complete"` → `0`.
8. **Semantic Scholar (`next=None` on 3 IDs), OpenCitations v2, & Crossref:**
   - `S2 DOI:10.1016/j.tcs.2016.02.003`: **`14/14` (`next=None`)** — identical to `S2 ARXIV:1304.3145` (**`14/14`, `next=None`**); all 14 titles inspected (`0` `UBM-t-SP` resolutions).
   - `S2 ARXIV:2505.12451` (*IJCAI 2025*): **`0/0` (`next=None`)**.
   - `S2 DOI:10.1134/S0005117922090016` (Karpov 2022 survey): HTTP `429`.
   - `OC doi:10.1016/j.tcs.2016.02.003`: `5/5` (subset of S2 14/14).
   - Crossref: `10.1016/j.tcs.2016.02.003` (`vol=622, page=79-89, upd=None, upd-by=None, refd=5`); `10.1134/S0005117922090016` (`vol=83, page=1329-1354, upd=None, upd-by=None, refd=11`).
9. **Web Search (`search_web`, 3 queries):**
   - `"single-peaked" "Borda" "manipulation" 2025 OR 2026`: notes 2026 set-valued/interval median rule coalitional manipulation (orthogonal to single-winner Borda).
   - `"A deep exploration of the complexity border of strategic voting problems" "single-peaked" "Borda" ...`: no claim resolving $t \ge 3$ `UBM-t-SP`.
   - `"plane partition" OR "Young tableau" "row lower" "column upper" "NP-complete"`: `0` matching complexity theorems.

## Uncovered Scope (for Gate 3)

- **OpenAlex `filter=cites:`:** daily IP cap `429` (resets `04:40Z`), so the 1 OA-counted 2026 citer of `W2255690837` (flagged by `@ubm-lit`) should be re-checked after `04:40Z` if Gate 3 runs later, or verified via author/web search (note `arXiv:2605.04701` was already `.src`-checked by `@ubm-lit` with `0` hits).
- **`S2 DOI:10.1134/S0005117922090016`:** HTTP `429` (retry in Gate 3).
- **Paywalled/DOI-403 full PDFs:** *TCS 2016* VoR (`622:79–89`), *Karpov 2022* survey, *Yang 2015* PhD thesis (`10.22028/D291-26628`), *AAMAS 2013/2015* (`10.65109/uhcb8138`, `10.65109/jfhf8901`) were cleared via abstracts/metadata/citations/web, not read byte-for-byte.
