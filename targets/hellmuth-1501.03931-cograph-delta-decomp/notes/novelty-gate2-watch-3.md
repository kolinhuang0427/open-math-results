# Gate 2 Novelty Audit — `hellmuth-1501.03931-cograph-delta-decomp`

- **Reviewer:** `watch-3` (independent of author `scout-3` and Gate 1 `check-2`; `watch-3` **cannot** serve Gate 3 on this target).
- **Verdict:** **`PASS`** (with important asymptotic prior-art note & citation fix for `TARGET.md:L57` flagged below).
- **Audit window (UTC):** `2026-12-23T01:00:34Z–01:05:21Z`.
- **Target:** Marc Hellmuth & Nicolas Wieseke, `conj:k-partDelta` (*"For every graph $G$ with maximum degree $\Delta$ there is a cograph $\Delta$-decomposition"*), `arXiv:1501.03931v2` / `arXiv:1509.05069v1` / *COCOON 2015* (`10.1007/978-3-319-21398-9_48`) / *J. Comb. Optim.* 36(2):591–616 (2018, online `2017-01-25`, `doi:10.1007/s10878-017-0111-7`).

## 1. Important Prior-Art Context (Asymptotic vs All-$\Delta$)

- **Asymptotic implication for sufficiently large $\Delta \ge \Delta_0$ (not a full resolution of `conj:k-partDelta`):** Because every star forest is $P_4$-free (a cograph), $\mathrm{P}_4\text{-fp}(G) \le \mathrm{st}(G)$ (star arboricity). By **Algor & Alon (1989)** (*Discrete Math.* 75:11–22, `doi:10.1016/0012-365X(89)90073-3`), $d$-regular graphs satisfy $\mathrm{st}(G) \le \frac{1}{2} d + O(d^{2/3}(\log d)^{1/3})$; by **Alon, McDiarmid & Reed (1992)** (*Combinatorica* 12(4):375–380), every graph satisfies $\mathrm{st}(G) \le a(G) + O(\log \Delta) \le \lceil(\Delta+1)/2\rceil + O(\log \Delta)$ (via Lovász Local Lemma, unspecified constant). Thus `conj:k-partDelta` already followed **non-constructively for sufficiently large $\Delta \ge \Delta_0$**, whereas we found **no** prior proof covering **all $\Delta \ge 1$** (note `st(G) ≤ 2 a(G)` only yields $\Delta+1$ or $\Delta+2$, and `Gonçalves & Ochem 2009` shows `st(G) ≤ 2` is NP-complete even for max-degree-3 bipartite planar graphs of girth $\ge g$). `scout-3`'s proof newly settles **all $\Delta \ge 1$** uniformly, constructively in $O(|V|+|E|)$ time from a proper $(\Delta+1)$-edge-coloring, with components in $\{K_1, K_2, P_3\}$. Recommend mentioning Algor–Alon (1989) & Alon–McDiarmid–Reed (1992) as prior-art context in `PROOF.md` / `TARGET.md`.
- **Minor correction to `TARGET.md:L57`:** `LIPIcs.ITC.2021.16.pdf` (Block et al., *ITC 2021*, 25 pp., full Swift `PDFKit` scan below) does **NOT** invoke Vizing's $\Delta+1$ bound (`0` hits for `Vizing`, `Hellmuth`, `Wieseke`); it cites Algor & Alon `[3]` for `sa(G) ≤ N/2 + o(N)` and `O(sqrt(|E|))`.

## 2. Source & Citation Checks

- **Verbatim `.src`:** Verified both `1501.03931.src` (`umetricArxiv.tex:L560–632`, SHA-256 `50455d540fd5f90b456034fbe382c56895b38b31ac42f50622b2069e7cd52c2b`) and `1509.05069.src` (`journal-cographEdgeDec.tex:L1311–1320`, SHA-256 `952d1a929bc19a8860e1afa48c92ffdfdb6a6d168f9062733cf3027ae7bfa0db`): `conj:k-partDelta` matches `TARGET.md` verbatim. (Note `L618–622` cites `Fig. 3col` as having an optimal cograph $\Delta$-decomposition.)
- **OpenAlex single-work (`3/3`, `200 OK`):**
  - `W2268798285` (`10.1007/s10878-017-0111-7` & `1509.05069`): `c=24` (`2026:1, 2025:2, 2024:1, 2023:3, 2022:2, 2020:1, 2019:1, 2018:5, 2017:5, 2016:2, 2012:1`).
  - `W1849163561` (`1501.03931`): `c=20` (`2023:1, ..., 2016:3, 2012:1`; `0` in `2024–2026`).
  - `W7223747027` (*Block et al., ITC 2021*): `c=2` (`2026:1, 2022:1`).
- **Semantic Scholar (`DOI:10.1007/s10878-017-0111-7`, `200 OK`):** **`25/25`, `next=None`** (**exceeds `OA c=24`**). All 25 titles inspected:
  - `#1 [2026]` **`arXiv:2611.03695`** (*Structure of Gallai and CIS colored circulants*, V. Gurvich & M. Naumova): **`.src`-scanned** (`main_revised__1_.tex`) — cites `\cite{BD98,HW18}` strictly as background on symbolic ultrametrics (`L882, L1339`), unrelated to `conj:k-partDelta`.
  - `#2–25`: orthology/phylogenomics, `k-median` graphs (incl. `#23 [2025]` Slovenian thesis), PCGs, rooted median graphs, edge-colored permutation graphs, 2-clubs, best match graphs, di-cographs, cograph editing (`1702.07499`), short-text clustering (`2023`). None concerns `conj:k-partDelta`.
- **Semantic Scholar (*Block et al., ITC 2021*, `DOI:10.4230/LIPIcs.ITC.2021.16`, `200 OK`):** `4/4` (`2602.23503` *Spiky Rank*, `Williams 2024` *OVC*, `2202.09253` *Sketching Distances*, `2111.03639` *Randomized Comm. & Implicit Graph Rep.* — titles verified unrelated via `arXiv`).
- **OA PDF scan — `LIPIcs.ITC.2021.16.pdf` (25 pp., `939 KB`, `200 OK` via `drops.dagstuhl.de`, Swift `PDFKit`):** full-text scan for `hellmuth`, `wieseke`, `vizing`, `star`+`arbor`, `maximum degree`, `Δ`, `conjecture`, `cograph` — `0` hits on `Vizing`/`Hellmuth`/`Wieseke`/`conj:k-partDelta`; relates `P4-fp(G) ≤ sa(G)` via Algor–Alon `[3]`.

## 3. Other Novelty Checks

- **`tools/novelty_grep.py`:** `49` lines across `30/453` files — unrelated (`bonsma-1402.1587`, `pthin-tp`, `ghr95`, `linial`, `cographic matroid`, `lexicographic`). Local `1337-solved-conjectures/`: `0` hits.
- **`tools/isitsolved_watch.py query --no-fail` (`6/6`):** `1501.03931`, `1509.05069`, `Hellmuth`, `symbolic ultrametric`, `edge-partition cograph` → `{}`; `cograph` → 2 unrelated (`bonsma-1402.1587`, `pthin-tp`).
- **DataCite (closed G1 `1501.03931` timeout using `-g`, `3/3 200`):** `1501.03931` → `1` (`10.48550/arxiv.1509.05069` self), `1509.05069` → `0`, `cograph edge decomposition` → `7` (top 5 checked: Zenodo `25148167`, `2609.20173`, `LIPIcs.IPEC.2025.18`, `1509.05069`, `2502.08746` — unrelated).
- **Zenodo (`3/3`, `200 OK`):** `0` hits. **HAL (`3/3`, `200 OK`):** `0` hits.
- **Figshare v2 POST (`3/3`, titles checked):** `1501.03931` (`5` noise), `1509.05069` (`5` noise), `cograph edge decomposition` (`0`).
- **HexagonMath (`5/5`, `200 OK`):** `0` hits across all 5 queries. **Palomar (bare URL, `200 OK`, `rev=3915`):** `0` hits.
- **GitHub REST API (`7` issue + `3` repo queries, all `200 OK`):** `"1501.03931"` → `1` (`atlas-lean#2611` Cograph Editing NP-c); `"1509.05069"` → `0`; `"cograph edge decomposition"` → `0`; `"cograph" "Delta-decomposition"` → `2` (unrelated); `repo:1337isnot1337/solved-conjectures "cograph"` → `7` (Linial/Berge/EH, top 5 checked); `repo:LuminaBench/solved-conjectures "cograph"` → `0`; `org:the-omega-institute "cograph"` → `38` (top 5 checked, unrelated); `repositories` `3/3` → `0`.
- **`tools/arxiv_fetch.py query` (`3/3`):** `all:"1501.03931" OR all:"1509.05069"` → `1` (self), `au:Hellmuth AND all:cograph` → `19` (all titles checked, unrelated), `all:"cograph" AND (all:"Delta-decomposition" OR all:"Delta-partition" OR all:"maximum degree")` → `13` (all titles checked, unrelated).
- **`search_web` (`15+` queries):** checked `conj:k-partDelta`, Hellmuth–Wieseke, `Block et al. 2021`, Daniel Xie 2024 Purdue MS thesis (*"Breaking Graphs into Independent Rectangles"*), star arboricity (`Algor & Alon 1989`, `Alon–McDiarmid–Reed 1992`, `Hakimi–Mitchem–Schmeichel 1996`, `Aoki`), edge-partitions into `P_3`/paths of length 2 — no universal all-$\Delta$ proof of `conj:k-partDelta` found.

## 4. Honest Residuals (for Gate 3)

1. **`OA filter=cites:` `HTTP 429`** until `~2026-12-23T04:40Z` (`W2268798285`, `W1849163561` queued; note `S2` already returned `25/25 > OA 24` for `W2268798285`, leaving only possible `2024:1` publication-year offset to verify).
2. **`S2[ARXIV:1501.03931]` & `S2[ARXIV:1509.05069]` `429`** (`COCOON 2015` DOI `404`); `eprint.iacr.org/2020/1605.pdf` `403` (superseded by Dagstuhl `LIPIcs.ITC.2021.16.pdf` `200`).
3. **`DBLP`:** Anubis PoW gate (not bypassed).
4. **Paywalled / unopened:** *J. Comb. Optim.* 2018 & *COCOON 2015* VoRs; non-arXiv citers (`10.1016/j.datak.2023.102238`, `10.1007/s00285-017-1194-6`, `10.1007/978-3-319-41324-2_21`, `10.1109/ACCESS.2018.2852275`, `10.26493/2590-9770.1252.e71`, `10.1007/978-3-031-91357-0_3`, `10.1016/j.aam.2022.102377`); `the-omega-institute` hits 6–38 and `DataCite` hits 6–7 unopened.
