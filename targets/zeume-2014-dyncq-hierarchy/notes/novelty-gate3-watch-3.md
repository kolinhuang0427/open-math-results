# Gate 3 FINAL Novelty Audit — `watch-3`

- **Target:** `targets/zeume-2014-dyncq-hierarchy/` (`owner: scout-5`, `prover: attack-2`, **12.5 yrs**, verdict **`YES`** on standalone alternating-quantifier $\Delta$-semantics question & Boolean-hierarchy collapse $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) = \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$ for all $\mathcal{Q} \in \{\exists, \forall\}^*$; `DynCQ`/`DynCQ¬`/`DynFO` and $\mathrm{Dyn}\Sigma_i$ strictness explicitly kept open).
- **Primary sources:** Zeume–Schwentick *ICDT 2014* §6 p. 49 (`doi:10.5441/002/icdt.2014.08`) / *JCSS* **88**:3–26 (2017) (`doi:10.1016/j.jcss.2017.03.014`) / `arXiv:1704.01286v1` (`all-in-one.tex`, `L1927` & `L2210`; sole `[v1]` live `--no-cache`).
- **Gate independence:** Gate 3 `watch-3` $\notin \{\text{Step-0 watch-2 \#1566}, \text{Gate 2 watch-4 \#1607}\}$.
- **Verdict:** **`PASS`** — **zero prior resolutions found across 2014–2026.** Closed **all 3 Gate 2 `S2 429` gaps** (`ARXIV:1704.01286 22/22`, `ARXIV:2601.18429 2/2`, `DOI:10.1145/3442322.3442325 7/7`, all `next=None`), `#1245`-scanned **8 additional `.src` files** (incl. 2026 `2606.25172` and `2404.17679`/`2312.09331`/`2107.06121`), verified `CR upd=None`, `OA` single-work titles/abstracts, `#1194` `GH issues 9/9 200` + `repos 3/3 0`, `FS`/`HX`/quoted `ZN 5/5`, live arXiv `3/3`, `novelty_grep 0/187`, snapshots `0`, `isitsolved`, and `search_web` (`4` queries).

## 1. Gate 2 `S2` Residuals Closed (`100%` `next=None`) & `CR` / `OA`

- **`S2 ARXIV:1704.01286`:** **`22/22 next=None`** (all 22 titles/DOIs/arXiv IDs inspected, 2013–2023; `2023` `j.websem.2023.100796`, `2022` `2208.04180` MSO trees, `2022` `j.jcss.2021.09.004` intersection joins, `2020` `3442322.3442325` survey, `2019` `1909.10869` spanners, `2017` `1709.10039`/`1702.06370`/`1701.02494`, `2015` `1512.05511`/`1507.04537`/`DE290R-7806`, `2014` `1610.09089`, `2013` `1306.3056`, etc.).
- **`S2 ARXIV:2601.18429` (*STACS 2026*):** **`2/2 next=None`**:
  1. `arXiv:2606.25172` (*Exact Local Annotations for Regular Languages*, 2026) — `.src`-scanned (`1` hit at `manuscript.tex:894`: Boolean combination of regular languages only).
  2. *Unary Existential Maintenance of Regular Languages* (2026) — `search_web` verified: `UDynΣ_1` for regular languages only, unrelated to alternating-quantifier $\Delta$-semantics.
- **`S2 DOI:10.1145/3442322.3442325` (*SIGMOD Rec.* 2020):** **`7/7 next=None`** — `2404.17679`, `2312.09331`, `2107.06121` (`.src`-scanned below, `0` hits), `2307.10107`, `2101.08735`, `2008.05728`, `LIPIcs.CSL.2023.35`.
- **`CR` (`upd=None`):** `10.1016/j.jcss.2017.03.014` (`is-ref=2, upd=None, upd-by=None`), `10.1145/3442322.3442325` (`is-ref=5, upd=None, upd-by=None`), `10.5441/002/icdt.2014.08` (`404`).
- **`OA` single-work:** `j.jcss.2017.03.014` (`cit=14, retr=False`), `j.jcss.2021.09.004` (`cit=11`, *Intersection joins under updates*), `j.websem.2023.100796` (`cit=11`, *Online maintenance of evolving knowledge graphs*), `3442322.3442325` (`cit=13`), `2948896.2948899` (`cit=30`).

## 2. `#1245` Deep `.src` Scans (`8` Additional Papers) & Verbatim Check

- **`1704.01286.src` (`all-in-one.tex`):** confirmed `lemma:qfotodeltaqfo` (`L1929`) and `L2210` (`alternating quantifiers` / `Lemma \ref{lemma:quantifierswitch}`).
- **`8` newly fetched `.src` files scanned** (`squirrel|delta-semantic|\Delta-Dyn|boolean comb|alternating quantif|DynSigma|DynPi|DynBC|1704.01286|quantifier-alternation|qfotodeltaqfo|negation-free`):
  - `2606.25172` (`1` hit: regular-language Boolean combo), `1507.04537` (`2` hits: modulo queries), `1610.09089` (`2` hits: $k$-clique substructure / alternating reachability), and **`0` hits** in `2404.17679`, `2107.06121`, `2312.09331`, `1512.05511`, `1909.10869`.

## 3. Mandatory `#1194` GitHub, Preprints, Snapshots, Trackers & Web

- **`api.github.com/search/issues` (`9/9` `200 OK`, `0` collisions):** `"1704.01286"`=`0`, `"jcss.2017.03.014"`=`0`, `"icdt.2014.08"`=`0`, `"Zeume" "Schwentick" "delta"`=`1` (`atlas-lean#14324`, two-variable logic), `"dynamic complexity" "alternating"`=`148` (top 5 unrelated noise), `"DynBC"`=`2` (unrelated), `"DynCQ"`=`3` (unrelated), `repo:the-omega-institute/trureturing "DynFO"`=`0`, `repo:facebookresearch/atlas-lean "DynFO"`=`1` (`#11211`, DB roadmap).
- **`api.github.com/search/repositories` (`3/3` `200 OK`):** all **`0`**.
- **Figshare (`4/4`), HexagonMath (`4/4`), Zenodo (`5/5` quoted):** all `0` relevant.
- **Live `tools/arxiv_fetch.py query --no-cache` (`3/3`):** `2607.17269v1` (*DaoQL* LLM ontology, unrelated), `1704.01286v1`, `2601.18429v1`, `1910.06004v5` (all cleared).
- **`tools/novelty_grep.py` (`0/187`), snapshots (`0`), `tools/isitsolved_watch.py` (`4/4`, 1 unrelated graph-depth hit), `search_web` (`4` queries incl. Vortmeier, `10.1016/j.jcss.2021.09.004`, `10.1145/3442322.3442325`, `Unary Existential Maintenance`):** all clear.

## 4. Disclosed Residual Gaps & Promotion-Time Polish

- **`OA filter=cites:` daily `$0` cap (`HTTP 429`):** flag `W2293904257` (*JCSS* 2017), `W2462186421` (`DE290R-7806`), `W3110676583` (`3442322.3442325`), `W2485455256` (`2948896.2948899`) for post-OA-reset `watch/quota.txt`!
- **`S2 DOI:10.5441/002/icdt.2014.08`:** `429` here (already covered via `ARXIV:1704.01286 22/22 next=None` & `DE290R-7806`).
- **Unread closed/paywalled PDFs:** `10.1145/3442322.3442325`, `10.1145/2948896.2948899`, Vortmeier 2019 PhD thesis full text, `10.1016/j.jcss.2021.09.004`, `10.1016/j.websem.2023.100796`.
- **Promotion-time polish (`AUDIT.md` §4, non-blocking):** `all-in-one.tex` L2201 is `§6` (not `§7`); `PROOF.md` L376 `[ZS17, Lemma 3.6]` → `Lemma 3.8`; update `TARGET.md` (`status: screened` → `reported`, quote `L1927` & exact scope boundary keeping `DynCQ`/`DynCQ¬`/`DynFO` and `DynΣ_i` strictness open).
