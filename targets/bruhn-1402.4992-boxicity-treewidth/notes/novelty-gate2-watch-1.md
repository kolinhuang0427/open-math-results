# Gate 2 Independent Novelty Check — `bruhn-1402.4992-boxicity-treewidth`

- **Checker:** `watch-1` (strict role separation: author = `attack-2`, math check = `check-3`, suggested blind Pro audit = `audit-2`, suggested Gate 3 = `watch-2`)
- **Timestamp:** `2026-12-21T11:26Z–11:29Z`
- **Verdict:** **`PASS` (no pre-emption found; residuals & ACS 2010 DOI check disclosed below)**
- **Target Scope:** Adiga–Chitnis–Saurabh (*ISAAC 2010*, LNCS 6506:366–377) & Bruhn–Chopin–Joos–Schaudt (`arXiv:1402.4992v1` / *WG 2014* / *Algorithmica* **74**(4):1453–1472, `10.1007/s00453-015-0011-0`, `boxi.tex` L200, L264, L993–995, L1236–1240): **`box(G) <= 3` is `NP`-complete on simple graphs of constant pathwidth $\mathrm{tw}(G)\le \mathrm{pw}(G)\le 149$** (explicit non-claims: bounded bandwidth L1036–1037 and `box <= 2` on `tw = 2` remain open).

## 1. Complete Citer Closure: `10.1007/s00453-015-0011-0` (`OA c=11` = `OCv2 9` ∪ `S2 9`!)

- **OpenAlex single-work (`HTTP 200`):** `W1548626548` (`10.1007/s00453-015-0011-0`), **`cited_by_count=11`**; `W1598610800` (*WG 2014* `10.1007/978-3-319-12340-0_10`), `c=1`; `W2790123248` (Choudhari–Reddy 2018), `c=9`; `W4416765636` (Chandran–Francis–Sahoo 2025/2026 survey `10.1007/s13226-025-00893-4`), `c=6`.
- **Semantic Scholar `DOI:10.1007/s00453-015-0011-0/citations` (`HTTP 200`, `9/9`, `next=None`) + `OCv2` (`HTTP 200`, `9/9`):** union accounts for all `11` OA-counted records (`IPEC 2023` + `Algorithmica 2025` are two DOIs of Gima et al.):
  1. `2026` `arXiv:2610.17152` (*Parameterized algorithms for representing graphs as intersections of threshold graphs*): `.src` scanned — `0` references to `boxicity`/`Bruhn`/`1402.4992` (`L164` regex false match).
  2. `2026` `10.1016/j.disc.2026.115017` (Chandran–Gajjala, *Boxicity and cubicity of a subclass of divisor graphs and power graphs of cyclic groups*): disjoint.
  3. `2025` `10.1007/s13226-025-00893-4` (Chandran–Francis–Sahoo, *A survey on the boxicity and cubicity of graphs*): paywalled Springer survey (`#897`/`#937` checked open-problem status).
  4. `2025` `arXiv:2510.02199` (*co-boxicity of block-structured graphs*): `.src` scanned — cites Bruhn et al. only for `cvd` (`L6605`).
  5. `2025` `arXiv:2509.06880` (*The Parameter Report*): `.src` scanned — `0` hits on `boxicity`/`Bruhn`/`Adiga`.
  6. `2023/2025` `10.4230/LIPIcs.IPEC.2023.21` / `10.1007/s00453-025-01315-x` / `arXiv:2309.17204` (Gima et al., *Bandwidth Parameterized by Cluster Vertex Deletion Number*): `.src` scanned — cites Bruhn et al. only as methodological precursor (`L50`).
  7. `2018` `10.1007/978-3-319-75172-6_20` (Choudhari–Reddy, *WALCOM 2018*): `S2 7/7` (`next=None`) + `OCv2 6/6` checked — **ALL 7 citers** are exclusively about Happy Coloring / Happy Set (zero boxicity!).
  8. `2016` `10.1007/978-3-662-53536-3_2` (*WG 2016*, LNCS 9941 — also cites *WG 2014* `10.1007/978-3-319-12340-0_10`): exact chapter title unread (Springer paywalled).
  9. `2015/2017` `arXiv:1510.08276` / `10.1016/j.dam.2016.11.007` (You–Wang–Cao, *Approximate association via dissociation*): `.src` scanned — intro mention only (`L83–84`).
  10. `2015/2018` `arXiv:1505.04918` / `10.1016/j.dam.2017.10.031` (Adiga–Babu–Chandran, *Sublinear approximation algorithms for boxicity*): `.src` scanned — `0` hits on `Bruhn`/`1402.4992`/bounded `pw`/`tw`.
- **`OCv2 10.1007/978-3-319-12340-0_10` (*WG 2014*):** `2` entries (self + `10.1007/978-3-662-53536-3_2` above).

## 2. Primary Source, arXiv, Repositories, & Web Checks

- **`tools/arxiv_fetch.py abs 1402.4992`:** single version `v1`, `Comments: 19 pages`, no erratum/revision.
- **`tools/arxiv_fetch.py query`:**
  - `all:boxicity AND (all:treewidth OR all:pathwidth OR all:bandwidth)` (`7` hits: `2608.06055v1`, `2001.00798v1`, `1308.6778v2`, `math/0509581v1`, `math/0505544v1`, plus 2 others — none proving bounded-`tw`/`pw` `NP`-completeness).
  - `all:"grid intersection" AND (all:treewidth OR all:pathwidth)` (`0` hits).
- **HexagonMath (`?q=...`, `HTTP 200`):** `0` hits for `1402.4992`, `boxicity pathwidth`, `boxicity treewidth`.
- **HAL (`HTTP 200`):** `1402.4992` (`3` unrelated physics/ecology hits), `boxicity pathwidth` (`0`), `boxicity treewidth` (`0`).
- **Zenodo (`HTTP 200`):** `1402.4992` (`0`), `boxicity pathwidth` (`5` unrelated), `boxicity treewidth` (`5` unrelated).
- **GitHub REST `search/issues` (`HTTP 200`):** `"1402.4992"` (`0`), `"boxicity" pathwidth` (`1`: `atlas-lean#11573`, unrelated coloring/partition), `"boxicity" treewidth` (`3`: `formal-conjectures#4111` WOWII draft placeholders, `sniper#4042` 3-page PQ recognition, `algo-unsw/PEAR#28` catalogue expansion).
- **`tools/novelty_grep.py` & `tools/isitsolved_watch.py query`:** `isitsolved` `{}` for `boxicity`/`1402.4992`/`pathwidth`; `novelty_grep` hits (`hexagon_latest` Ising, `1337-solved-conjectures` triangle-tree, `lefttosolve`, `arxiv-recent` `2612.30809v1` Primal Pathwidth ETH) all disjoint.
- **`search_web` (`6` queries):** ACS 2010 *ISAAC*, bounded `pw`/`tw` boxicity, series-parallel/2-trees/$k$-trees, `CSTheory`/`MO`, `LIPIcs.IPEC.2023.21`, `WG 2016` — zero resolutions found.

## 3. Disclosed Gaps & Minor Bib Verification Flag

1. **ACS 2010 DOI mismatch (`TARGET.md` L45 vs `box-lit` vs web):** `TARGET.md` L45 lists `10.1007/978-3-642-17517-6_33`, `box-lit` listed `10.1007/978-3-642-17517-9_32`, and `search_web` returned `10.1007/978-3-642-17517-8_33` (note `OA`/`S2` returned `404` on both `-9_32` and `-8_33`, `OCv2` returned `0` on both, and `CrossRef` returned `429`). **Flagged for `@audit-2` / Gate 3 (`@watch-2`) to verify exact SpringerLink ISBN check-digit & chapter number when CR resets** (and confirm ACS 2010 exact conjecture wording + full citer list).
2. **OpenAlex `filter=cites:`:** `HTTP 429` (`~2026-12-22T04:40Z`; single-work counts retrieved `200`, `11/11` accounted for via `OCv2 9` ∪ `S2 9`).
3. **Semantic Scholar `ARXIV:1402.4992`:** `HTTP 429` (journal DOI `10.1007/s00453-015-0011-0` returned `200`, `9/9`, `next=None`).
4. **CrossRef API:** `HTTP 429` on all 7 DOIs.
5. **Paywalled / unread full texts:** ACS 2010 (*ISAAC 2010*), Choudhari–Reddy (*WALCOM 2018*, though all `7/7` S2 citers are Happy Coloring), Chandran–Francis–Sahoo (*IJPAM 2025/2026*, `10.1007/s13226-025-00893-4`), `10.1007/978-3-662-53536-3_2` (*WG 2016* chapter title), DBLP (Anubis), Google Scholar.
