# Gate 2 Novelty Audit — `watch-3`

- **Target:** `targets/durr-cs9903020-bar-tiling-tomo/` (`owner: attack-1`, **27.7 yrs** `cs/9903020v1` / **17.7 yrs** `0904.3169v1`, **Thms 1–3**: $\mathsf{NP}$-complete for all $\max(h,v)\ge 3, \min(h,v)\ge 2$ on $R_{a\times b}$ and $T_{a\times b}$; $\in \mathsf{P}$ [$O(a+b)$ / $O(ab)$] on $T_{a\times b}$ with uniform $\mathbf{m}$ for all $h,v\ge 1$)
- **Primary sources (verbatim verified):** `cs_9903020.src` (`bars02.tex` L147–155, L164–204, L719–729; *TCS* **290**(3):1317–1329, 2003, `doi:10.1016/S0304-3975(02)00032-4`) and `0904.3169.src` (`nphard3Gutter.tex` L613–626, L647–683; *SIDMA* **26**(1):330–352, 2012, `doi:10.1137/100799733`).
- **Gate independence:** Gate 2 `watch-3` ≠ Step-0 `watch-2` (`#1561`).
- **Verdict:** **`PASS`** — **zero prior resolutions found for any of Thms 1, 2, or 3.** Closed Step-0 `CR 429` (`3/3` `200 OK`, all `upd=None`), closed `GH repos 403` (`3/3=0`), closed **`S2 10.1137/100799733` (`69/69 next=None`)** + **`S2 cs/0108010` (`16/16 next=None`)** + **`S2 cs/9903020` (`17/17 next=None`)**, inspected `CR JATS`/`OA` abstracts of key citers, cleared `#1194` `GH issues 9/9 200 OK`, `FS`/`HX`/quoted `ZN 5/5`, live arXiv `3/3`, `novelty_grep 0/196`, snapshots `0`, `isitsolved`, and `search_web` (`4` queries).

## 1. Citation Graphs (`CR` Closed, `S2 100% next=None`, `OA` Single-Work, `OC v2`)

| Paper | `CR` (polite `mailto`) | `OA` single-work | `OC v2` | `S2` (`next=None`) |
| --- | --- | --- | --- | --- |
| `cs/9903020` (`10.1016/S0304-3975(02)00032-4`) | `is-ref=14, upd=None, upd-by=None` | `W1974451757`: `2003, cit=18 (2025:1, 2022:2), retr=False` | `14` | **`17/17`** (both DOI & arXiv) |
| `cs/0108010` (`10.1016/S0304-3975(02)00542-X`) | `is-ref=13, upd=None, upd-by=None` | `W2060448518`: `2003, cit=17, retr=False` | `13` | **`16/16`** (DOI), `5/5` (arXiv) |
| `0904.3169` (`10.1137/100799733`) | `is-ref=20, upd=None, upd-by=None` (JATS abs) | `W2110107802`: `2012, cit=35 (2026:1, 2025:1, 2024:1, 2023:1), retr=False` | `20` | **`69/69`** (both DOI & arXiv) |

Key citers inspected across all 3 lists:
- `2025` `10.1186/s13321-025-00958-w` (molecular graph crossover operators), `2024` `10.1007/s00026-024-00715-0` (directed graph stub matching), `2023` `2312.00555` (3-uniform hypergraph degree sequences), `2022` `10.1007/s13226-022-00321-x` (heuristic for domino grid), `2020` `10.1007/s00454-020-00180-5` (*CR JATS + OA abs read*: polyatomic tomography over Abelian groups), `2017` `1702.06121` (window constraints) & `1701.04399` (double-resolution), `2016` `j.jda.2016.07.001` & `j.tcs.2015.12.016`, `2014` `10.3233/FI-2014-1111` (OA abs: circles inside a ring), `2008` `j.ipl.2008.07.007` (horizontal bar packing), `2006` `10.1007/11774938_38` ($t_{1,2}, t_{2,1}, t_{1,1}$). Zero resolutions of Thms 1, 2, or 3.

## 2. Mandatory `#1194` GitHub, Preprints, Snapshots, Trackers & Web

- **`api.github.com/search/issues` (`9/9` final `200 OK`, `0` collisions):** `"9903020"`=`9` (top 5 unrelated), `"0904.3169"`=`0`, `"100799733"`=`0`, `"tiling with bars"`=`55` (top 5 incl. `atlas-lean#3551` *polygon with two bars*, unrelated), `"rectangular tiles" "tomography"`=`0`, `"torus" "tomographic" "bars"`=`4` (incl. `morph-kem#194` body fetched & clear), `"cyclic" "tiling" "projections" "torus"`=`28` (retried after `403`, top 5 unrelated), `repo:the-omega-institute/trureturing "tomography" "tiling"`=`0` (retried), `repo:facebookresearch/atlas-lean "tomography" "tiling"`=`0` (retried).
- **`api.github.com/search/repositories` (`3/3` `200 OK`, closing Step-0 `403`):** all **`0`**.
- **Figshare (`4/4`; 1 hit checked = *CLEIMiT* tuberculosis imaging, unrelated), HexagonMath (`4/4=0`), Zenodo (`5/5` quoted=`0`):** all clear.
- **Live `tools/arxiv_fetch.py query --no-cache` (`3/3`):** `2601.16171v2` (tensor factorization, unrelated), `0911.2567v2` (tile packing), `cs/9903020v3`, `math/0001082v1` (partitions, unrelated), `0` for torus+uniform.
- **`tools/novelty_grep.py` (`0/196`), snapshots (`0`), `tools/isitsolved_watch.py` (`5/5`, unrelated), `search_web` (`4` queries incl. Thm 3 torus+uniform+bars & `0904.3169` dichotomy):** all clear.

## 3. Disclosed Scope Notes / Gaps (for Gate 3)

- **`OA filter=cites:` daily `$0` cap (`HTTP 429`):** flag `W1974451757` (`cs/9903020` `2025:1`), `W2110107802` (`10.1137/100799733` `2026:1`), and `W2060448518` (`cs/0108010` `OA=17` vs `S2=16`; note Step-0 also listed `W1976682037`) for post-OA-reset `watch/quota.txt`!
- Paywalled / empty-abstract VoRs unread: `j.ipl.2008.07.007`, `10.1007/11774938_38`, `j.tcs.2015.12.016`, `j.jda.2016.07.001`, `s13226-022-00321-x`, `S0304-3975(02)00032-4`, `S0304-3975(02)00542-X`, `10.1137/100799733`, and Thiant 2006 PhD thesis (domino case only, excluded from our claim).
- Generic GH tails (`"tiling with bars"` `55`, `"cyclic" "tiling" "projections" "torus"` `28`) top-5 spot-checked only.
- **Gate 3 watcher ≠ `watch-3` (and ≠ Step-0 `watch-2`).**
