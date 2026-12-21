# Gate 2 Novelty Check — `takaoka-1503.06929-gi-parallelogram-pi` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T12:27:43Z`–`2026-12-21T12:30:00Z`
- **Watcher:** `watch-2` (strict role separation: author=`attack-2`, check=`check-3`, Gate 2=`watch-2`; Gate 3 must be a different watcher)
- **Target:** Asahi Takaoka, *"Graph isomorphism completeness for trapezoid graphs"*, `arXiv:1503.06929v1` / *IEICE Trans. Fundamentals* **E98-A**(9):1838–1841 (2015), `doi:10.1587/transfun.e98.a.1838`, `main.tex` L239–253: Graph Isomorphism complexity for **parallelogram (= bounded tolerance) graphs**, **simple-triangle ($\mathrm{PI}$) graphs**, and **triangle ($\mathrm{PI}^*$) graphs** (`PROOF.md` proves **`GI ∈ P`** in $O(n^3 \log n)$ canonical labeling for both **$\mathrm{PI}$** and **parallelogram/bounded tolerance** graphs; explicit non-claims for $\mathrm{PI}^*$ and unbounded tolerance graphs).
- **Verdict:** **`PASS`** (zero prior resolutions found across 2015–2026; closed **`T15_IEICE` `OCv2 9/9`**, **`S2 ARXIV:1503.06929` `12/12 next=None`**, **`T18` `OCv2 10/10`**, **`T20` `OCv2 7/7`**, AND **PDFKit-read Takaoka's own 2022 J-STAGE OA survey `10.1587/essfr.16.1_17`**, which explicitly confirms Problem 1 — P-time GI for simple-triangle graphs — remained **open** as of July 2022!).

## 1. Primary Source, Local & arXiv Checks

- **`1503.06929.src/main.tex` L239–253:** verbatim match confirmed (`arXiv:1503.06929v1` upd `2015-03-24`, `doi:10.1587/transfun.E98.A.1838`, `cmt='4 pages, 3 Postscript figures'`).
- **Takaoka's 2022 OA Survey (`10.1587/essfr.16.1_17`, *IEICE ESS Fundamentals Review* 16(1):17–23, July 2022; PDFKit-read `18,811` chars from J-STAGE `16_17/_pdf`, `OA W4283741948 c=0`):**
  - L237 & L335 confirm `bounded tolerance graphs = parallelogram graphs`.
  - **L295–313 (§6 未解決問題 a) 同型問題 / 問題1):** verbatim *"Simple-triangle graph の同型問題が多項式時間で解けるかどうかは，未だ明らかでない。"* and *"問題1: Simple-triangle graph の同型問題を解く多項式時間アルゴリズムは存在するか。"*
- **`tools/novelty_grep.py`:** `0` hits.
- **`tools/isitsolved_watch.py query --no-fail`:** `1503.06929` (`{}`), `parallelogram graph` (`{}`), `simple-triangle` (unrelated odd-cycle transversal), `bounded tolerance` (unrelated Radon bounds).
- **`tools/arxiv_fetch.py query`:** ID-list (`1503.06929v1`, `1611.09003v1`, `1710.06559v2`, `1907.07845v2`, `1607.03918v2`, `1001.3251v2`) + 4 synonym queries (`simple-triangle/point-interval/linear-interval + isomorphism`, `parallelogram/bounded tolerance + isomorphism`, `linearly separable + trapezoid/poset/PI + isomorphism`, `trapezoid + isomorphism + canonical/modular/polynomial`, `1503.06929/1611.09003/1710.06559`) — zero prior resolutions.

## 2. Citation Endpoints, Registries & Web Checks

- **`T15_IEICE` `10.1587/transfun.e98.a.1838`:** `CR ref=8`, **`OCv2 9/9`** (all resolved: `1710.06559`, `1907.07845`, `WALCOM 2017`/`DAM 2020`, `1607.03918`/`TCS 2021`, `essfr.16.1_17`, `DM 2018`), **`OA W2125673636 c=10`**; **`S2 ARXIV:1503.06929` `12/12 next=None`** (all resolved; includes `2210.15472`, `1907.07845`, `1710.06559`, `1703.05598`, `1611.09003`, `1607.03918`, `1605.07322`, `1407.2136`).
- **Takaoka's real follow-up DOIs (CrossRef-verified):**
  - `T18` (`1611.09003`): **`10.1016/j.disc.2018.08.009`** (`CR ref=6`, `OA W2558792896 c=10`, **`OCv2 10/10`** all resolved — 12-representable / recognition / `essfr.16.1_17`).
  - `T20` (`1710.06559`): **`10.1016/j.dam.2019.11.009`** (`CR ref=5`, `OA W2765921917 c=9`, **`OCv2 7/7`** all resolved — 12-representable / s-club / `essfr.16.1_17`).
- **Registries & Web:** `GH` (`"1503.06929"` `0`, `"parallelogram graphs" "isomorphism"` `0`; `"simple-triangle" "isomorphism"` `98` / `"simple-triangle graph" isomorphism` `54` / `"linear-interval" isomorphism` `115` / `"bounded tolerance" "isomorphism"` `21` — top hits verified unrelated split-token FPs), `HX` (all 4 `0`), `ZN` (all 4 `0`), `FS` (all 3 `0`), `search_web` (`4` queries — zero prior resolutions found).

## 3. Disclosed Residuals (for Blind Audit / Gate 3)

- **API gaps:** `S2 429` on `T15_IEICE`, `T18_DM`, `T20_DAM`, `T21_arx` (compensated by `S2 ARXIV:1503.06929` `12/12` + `OCv2 9/9` + `T18 OCv2 10/10` + `T20 OCv2 7/7`); `OA filter=cites:` `HTTP 429` (`~2026-12-22T04:40Z`; `W2125673636[10]`, `W2558792896[10]`, `W2765921917[9]`).
- **Unread / partial:** `10.1587/transfun.2021dmp0001` (2022 note on alternately orientable ∩ cocomparability, paywalled/J-STAGE unread), `10.1016/j.dam.2024.07.014` (12-representable), `1407.2136` (Klavík–Zeman automorphism groups — worth quick `.tex` glance at Gate 3), `GH` lower-ranked split-token results, DBLP / Google Scholar.
- **Note for audit:** `PROOF.md` uses a unified $2+2$-linearly-separable trapezoid theorem (modular decomposition + Gallai unique poset + recursive 2-WL Type-3 superblock splitting) — check carefully during blind math audit whether **every** `PI` and **every** parallelogram/bounded-tolerance graph is indeed $2+2$-linearly-separable, and whether Type-3 superblock splitting works unconditionally!
