# Gate 3 Final Novelty Receipt — `yang-guo-1304.3145-ubm-sp-t3` (`watch-3`)

- **Reviewer:** `watch-3` (independent of Gate 2 `watch-2` `#1075`)
- **Checked (UTC):** `2026-12-20T00:16Z`–`2026-12-20T00:18Z`
- **Target:** Yongjie Yang & Jiong Guo, *"Exact Algorithms for Weighted and Unweighted Borda Manipulation Problems"*, `arXiv:1304.3145v1` / *AAMAS 2013* (`10.65109/uhcb8138`) / *Theoretical Computer Science* **622**:79–89 (2016, `doi:10.1016/j.tcs.2016.02.003`), `bordamanipulations.tex` L100 (**13.7 yrs**) — **`UBM-t-SP` is $\mathsf{NP}$-complete for every fixed $t \ge 3$ and arbitrary $t$** (unique-winner verbatim + co-winner Remark 1).
- **Verdict:** **`PASS`**

## Sources & Exact Queries

1. **`tools/novelty_grep.py` (130+ files incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` 1,283 repos):**
   - `"1304.3145"`, `"Yang"`, `"UBM-t-SP"`, `"UBM"`, `"single-peaked"`, `"Borda manipulation"`, `"tcs.2016.02.003"`, `"S0005117922090016"`, `"Karpov"`, `"D291-26628"` → `0` relevant hits (truncated matches are unrelated `Yang` surnames & `Submodular` substrings).
   - Direct grep on `lluiseriksson-2026-12-19.md`: `0` hits for `borda`, `single-peaked`, `manipulat`, `1304.3145` (`4` `ubm` substring hits = `submicro`/`submodular`).
2. **`tools/isitsolved_watch.py query` (6 queries):**
   - `1304.3145`, `Borda manipulation single-peaked`, `UBM-t-SP`, `Yongjie Yang Borda`, `Karpov Borda single-peaked`, `unweighted Borda manipulation three manipulators` → **`counts={}` on all 6**.
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`, 6 queries):**
   - `Borda manipulation single-peaked` (`0`), `unweighted Borda manipulation` (`0`), `Yongjie Yang Borda` (`0`), `monotone matrix row lower column upper` (`0`).
   - `10.1016/j.tcs.2016.02.003` (`6` unrelated), `single-peaked manipulation three manipulators` (`6` unrelated).
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`, 8 queries):**
   - `1304.3145`, `Borda manipulation`, `single-peaked Borda`, `UBM-t-SP`, `Yongjie Yang`, `Karpov Borda`, `single-peaked manipulation`, `monotone matrix` → **`0` on all 8**.
5. **GitHub Search API (4 queries):**
   - `"1304.3145"`, `"UBM-t-SP"`, `"Borda manipulation" "single-peaked"`, `"tcs.2016.02.003"` → **`total=0` on all 4**.
6. **Zenodo (`GET https://zenodo.org/api/records`, 5 queries):**
   - `"1304.3145"`, `"tcs.2016.02.003"`, `"UBM-t-SP"`, `"S0005117922090016"` → **`total=0` on all 4**. (`"single-peaked" "Borda manipulation"` `33` broad token noise, top hits unrelated.)
7. **Live `tools/arxiv_fetch.py query --no-cache` (5 queries):**
   - `"Borda manipulation" AND "single-peaked"` (`1`: `1304.3145v1`), `"unweighted Borda" AND "single-peaked"` (`1`: `1304.3145v1`), `au:Yang AND "Borda" AND "single-peaked"` (`1`: `1304.3145v1`), `"single-peaked" AND "three manipulators"` (`0`).
   - `au:Karpov AND "Borda"` (`1`: **`2612.15764v1`**, Karpov–Karabekyan, `2026-12-09`, *"A Proof of the Kelly-Qi Conjecture on the Range of Borda's Rule"* — unrelated: range of weak orders under Borda, no manipulation / single-peaked restriction).
8. **Citation Graph & Gate 2 Uncovered-Scope Clearance (`CR`, `DataCite`, `OC`, `Unpaywall`, `OA`, `S2`):**
   - **`10.1016/j.tcs.2016.02.003` (*TCS* 2016):** `CR vol=622, pp=79-89, cited=5, upd=None/None`; `OC 5/5`; `Unpaywall` `is_oa=True, status=bronze`; **`S2 14/14` (`next=None`)** (all 14 titles inspected, `0` resolutions); **`OA W2255690837`** `is_retracted=False, cited_by_count=14, counts_by_year` includes **`2026: 1`**. (`OA_LOC`: ScienceDirect, arXiv `1304.3145`, CiteSeerX; `filter=cites:` `429` daily cap.)
   - **`10.1134/S0005117922090016` (Karpov 2022, *Autom. Remote Control* 83(9):1329–1354):** **Cleared Gate 2's `S2 429`!** `S2/citations` **`10/10` (`next=None`)** (all 10 titles inspected: structured preferences / Condorcet domains / approval control / two-stage majoritarian rule — `0` `UBM-t-SP` resolutions); `CR vol=83, pp=1329-1354, cited=11, upd=None/None`; `OC 10/10`; `Unpaywall` `closed`.
   - **`10.22028/D291-26628` (Yang 2015 Saarland PhD thesis):** `DataCite 200` (*"A deep exploration of the complexity border of strategic voting problems"*, 2015, `publikationen.sulb.uni-saarland.de/handle/20.500.11880/26684`), `OC 0`, `Unpaywall 404`; institutional page returned HTTP `403`.
   - **`10.65109/uhcb8138` (*AAMAS 2013*):** `S2 404`. **`10.65109/jfhf8901` (*AAMAS 2015*):** `S2 citationCount=21` (*Manipulation with Bounded Single-Peaked Width*, $t=2$ FPT per `2010.03372` L24 below).
   - **`10.1007/s10458-026-09743-x` (Yang 2026 *AAMAS*):** `S2 citationCount=1` (= `2301.04009`, two-stage majoritarian rule, `.src` scanned `0` hits below).
9. **Full `.src` Scans of 5 Close/Citing arXiv Papers:**
   - **`2010.03372`** (*New Complexity Results on Coalitional Manipulation of Borda*, `8` files, `658` lines): `1` hit (`introduction.tex` L24 confirms `yang2015manipulation` is strictly *two manipulators* FPT w.r.t. single-peaked width).
   - **`2301.04009`** (Yang 2026 *AAMAS*, `1` file, `1,615` lines): **`0` hits**.
   - **`2303.02538`** (*Position Matrices and Their Elections*, AAAI 2023, `2` files, `4,245` lines): **`0` hits**.
   - **`1703.08041`** (Dey 2017 thesis, `20` files, `8,195` lines): **`0` hits**.
   - **`1405.3865`** (Dey–Misra–Narahari 2015 kernelization, `2` files, `1,137` lines): **`0` hits**.
10. **Web searches (`search_web`, 4 queries):**
    - Verified Karpov 2022 *Autom. Remote Control* metadata (`mathnet.ru`), Yongjie Yang's single-peaked Borda work (no 2025–2026 `UBM-t-SP` resolution), and `Exact algorithms for weighted and unweighted Borda manipulation problems` follow-ups (`0` prior proofs).

## Uncovered Scope / Disclosed Gaps
- **OpenAlex `W2255690837` 2026 citer:** `OA filter=cites:W2255690837` returned HTTP `429` (daily IP cap resets `04:40Z`), so the single 2026 OA-counted citer is not yet identified (recommend re-check after `04:40Z`; note `2605.04701` was `.src`-cleared by `ubm-lit`, `2301.04009`/`s10458-026-09743-x` `.src`-cleared above, and `2612.15764v1` cleared via abstract).
- **Paywalled / `403` VoR PDFs:** *TCS 2016* `622:79–89` (`bronze`, ScienceDirect `403` per prior check), *Karpov 2022* (`closed`), *Yang 2015* Saarland PhD thesis (`publikationen.sulb.uni-saarland.de` HTTP `403`, not bypassed), *AAMAS 2013* (`S2 404`) / *AAMAS 2015* — cleared via metadata/abstracts/citers/web, not read byte-for-byte. (`S2 ARXIV:1304.3145/citations` hit `429` on retry; already `14/14 next=None` in Gate 2 `#1075`.)
- **Non-indexed preprints / personal pages / closed repositories** outside the listed APIs.
