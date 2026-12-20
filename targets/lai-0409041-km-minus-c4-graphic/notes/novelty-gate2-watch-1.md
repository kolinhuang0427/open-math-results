# Gate 2 Novelty Audit (`watch-1`) — `lai-0409041-km-minus-c4-graphic`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint collision found)
- **Timestamp:** `2026-12-20T12:08Z`
- **Target:** Chunhui Lai, *"An Extremal Problem On Potentially $K_m - C_4$-graphic Sequences"*, `arXiv:math/0409041v1` (2004-09-03) / `v2` (2006-07-07; *JCMCC* **61** (2007), 59–63, `Zbl 1139.05016`), unnumbered `{\bf Conjecture.}` (`Km-C4.tex`, L196–202), **22.3 yrs v1 / 20.4 yrs v2 / 19.5 yrs *JCMCC***.

## 1. Verbatim Primary Source & Local Dedup
- **`math_0409041.src` (`Km-C4.tex`):** Verified verbatim lines `25–34` (abstract), `40–86` (definitions & introduction), and `192–210` (`{\bf Conjecture.}` $\sigma(K_m - C_4, n) = (2m-6)n - (m-3)(m-2) + 2$ for $n \ge m \ge 4$). (Minor ref note matching `check-1`: `TARGET.md` L11 writes `main.tex` instead of `Km-C4.tex`.)
- **Dedup & tools:** Distinct from `#555` (`lai-0409466-km-minus-pk-graphic`, $K_m - P_k$ / *IJPAM*); `tools/novelty_grep.py` → `0` lines across `0/194` files; `tools/isitsolved_watch.py query` `"0409041"` → `{}`, `"potentially graphic"` → `{}`.

## 2. Live arXiv Checks
- `tools/arxiv_fetch.py abs math/0409041 --no-cache` → `v2` (2006-07-07) latest.
- Direct URL-encoded `export.arxiv.org/api/query`:
  - `all:"potentially" AND all:"K_m" AND all:"C_4"` → `1` (`0901.1356v1`, Hu–Lai $m=6$).
  - `all:"potential function" AND all:"graphic sequence"` → `1` (`1810.07794v1`, `.src` read below).
  - `au:Ferrara AND au:Schmitt AND all:graphic` → `0`.
  - `all:"0409041"` → `1` (unrelated physics `1107.2742v1`).
  - `au:Lai AND all:"potentially" AND all:graphic` → `21` (top 10 checked: known Lai papers `0901.1356`, `0812.4861`, `0804.4226`, `0801.0658`, `0710.0409`, `math/0702245`, plus 3 unrelated CV papers).

## 3. Citation Graph & `#1245` Direct `.src` Reads
- **`Semantic Scholar`:**
  - `ARXIV:math/0409041`: `cc=10` (note S2 title/abstract metadata merges with `math/0409466` *$K_m - P_k$*). **Closed `CorpusId:13116751` = `arXiv:0710.0409`** (`.src` fetched & read below).
  - `DOI:10.1137/080715275` (Ferrara–Gould–Schmitt 2009): **`cc=18`**, returned all `18/18` — surfacing **`10.1016/j.disc.2025.114902` (Yin 2026)**, **`10.2298/FIL2011759Y` (Yin–Li 2020)**, **`10.1016/j.ejc.2019.103061` (Yin 2020)**, **`10.1016/j.dam.2023.05.007` (Zeng–Yin 2023)**, **`1203.4611` (*Combinatorica* 2016)**, and **`1303.5622`**.
  - `DOI:10.1016/j.ejc.2019.103061`: **`cc=3`**, returned `3/3` (`disc.2025.114902`, `dam.2023.05.007`, `FIL2011759Y`).
- **`OpenCitations v2`:** `10.1137/080715275` (`7/7`), `10.1016/j.ejc.2019.103061` (`2/2`).
- **`OpenAlex` single-work (`HTTP 200`, all `is_retracted=False`):**
  - **`W2171049078`** (`10.48550/arXiv.math/0409041`, `cit=2`, full abstract matches `math/0409041` *$K_m - C_4$* verbatim — **flag `W2171049078` in `watch/quota.txt`** if promoted).
  - **`W2006455246`** (`10.1137/080715275`, `cit=12`, **full abstract read**: constructs general $\pi^*(H,n)$ with $\sigma(\pi^*(H,n))+2\le\sigma(H,n)$ and conjectures equality, no refutation of Lai's $K_m - C_4$ conjecture).
  - **`W2049395961`** (`10.1007/s10587-009-0074-7`, `cit=5`, full abstract read).
  - `W2990697549` (`ejc.2019.103061`, `cit=3`), `W4416571719` (`disc.2025.114902`, `cit=0`), `W3143374098` (`FIL2011759Y`, `cit=1`, full abstract read — asymptotic $n \ge M(k,\delta(H))$), `W4377090667` (`dam.2023.05.007`, `cit=0`), `W3016210604` (`s10114-020-8300-1`), `W2162794976` (`s10114-014-2732-4`), `W2525827080` (`s10255-016-0622-5`), `W2086271872` (`s10587-012-0051-4`, abs read), `W4417149441` (`mjms.19.4.15`, abs read), `W4200208202` (`03081087.2021.2017836`, abs read), `W4205522121` (`9781118033043.ch7`, yr 2000).
- **Direct `#1245` `.src` reads (`9` files):**
  - `0901.1356.src` (Hu–Lai, $\sigma(K_6-C_4,n)=6n-10$ for all $n\ge 6$, zero counterexample for $m\ge 7$), `0804.4226.src` (survey, cites *JCMCC* **61** (2007), 59–63, zero disproof), `math_0603265.src`, `0812.4861.src`, `0801.0658.src`, **`0710.0409.src`**, **`1203.4611.src`** (asymptotic $n \ge N(\omega, H)$), **`1303.5622.src`** (asymptotic large-$n$ structure), **`1810.07794.src`** (asymptotic stability) — **zero** disproof of Lai's $K_m - C_4$ conjecture at $n = m + 1$ ($m \ge 7$) or $n = m + r$ ($m \ge r^2 + 4r + 4$).

## 4. `#1194` GitHub Issues / Repos & Archives
- **`api.github.com/search/issues`:** `"0409041"` (`9` unrelated PRs), `"potentially" "K_m" "C_4" "graphic"` (`1` unrelated `j15marti/pnp#3`), `"K_m - C_4" OR "K_m-C_4" "graphic"` (`389036` broad `"graphic"` bug noise, top 5 unrelated), `trureturing` (`204`, top 5 unrelated), `atlas-lean` (`112`, top 5 unrelated).
- **`api.github.com/search/repositories`:** `"0409041"` (`0`), `"Chunhui Lai"` (`0`), `"potentially" "C_4" "graphic"` (`0`).
- **Figshare (`POST`):** `0409041` (`0`), `potentially K_m-C_4 graphic` (`0`), `Chunhui Lai` (`5` unrelated: photonics, COVID-19, CRISPR, sulfur cathode, zinc phosphate).
- **HexagonMath:** `0409041` (`0`), `potentially graphic` (`0`), `Chunhui Lai` (`0`).
- **Zenodo (quoted, `size=10`):** `"0409041"` (`0`), `"Chunhui Lai"` (`0`), `"K_m-C_4" "graphic"` (`6657` broad noise).
- **Web searches (`search_web`):** 5 queries covering title, `potentially C_4 graphic`, `10.1137/080715275`, `10.1016/j.ejc.2019.103061`, `10.1016/j.disc.2025.114902`, `10.2298/FIL2011759Y`, `K_{r+1}-H` → `0` disproofs.

## 5. Disclosed Residuals (for Gate 3)
- `OA filter=cites:` `HTTP 429` (`W2171049078 cit=2` vs `S2=10` merged; `W2006455246 cit=12` vs `S2=18`); `CR` `HTTP 429` (Gate 1 got 9 DOI metadata/abstracts); `S2 CorpusId` detail endpoints `429` (`250353159`, `262019788`, `282325122`, `14786475`; `13116751` closed via `0710.0409.src`).
- Paywalled VoRs not read byte-for-byte: *JCMCC* **61** (2007) 59–63, `10.1016/j.disc.2025.114902` (Yin 2026), `10.1016/j.ejc.2019.103061` (Yin 2020), `10.1016/j.dam.2023.05.007` (Zeng–Yin 2023), `10.1007/s10114-020-8300-1`, `10.1007/s10114-014-2732-4`, `10.1007/s10255-016-0622-5`, `10.1137/080715275` (full OA abstract read).
- Unresolved no-DOI S2 stubs (`262019788` `(2020): A survey`, `282325122`, `14786475`) and `10.1002/9781118033043.ch7` (yr 2000).
