# Gate 2 Novelty & Citation Verification Receipt — `hof2013-pca-edge-deletion-fpt`

- **Timestamp (UTC):** `2026-12-14T09:40Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (**`0` prior resolutions** of non-Helly **`Proper Circular-Arc Edge Deletion`** in $\mathsf{FPT}(k)$ across untruncated `origin/main:RESULTS.md` [`11,096` lines] & `targets/` [`1,908`], `457` snapshots, `hexagonmath` [`3,885`], live `isitsolved`, **`Okidoki9903/unsolved-science`** [open + closed PRs + issues], `OC` [`hof2013=28`, `cao2017=15`, `CSR23=30`, `MFCS23.31=0`, `2202.00854=0`], `tools/arxiv_fetch.py` [`12/12` + `9/9`], live zero-`429` `gh api`, and web search `2013–2026`! **All cited theorems/definitions verified verbatim!**)
- **Exact statement checked:** Crespelle–Drange–Fomin–Golovach (`arXiv:2001.06867v2`, `graph-classes.tex` L623–625; *CSR* **48**:100556, 2023), citing van 't Hof & Villanger (*Algorithmica* **65**(4):845–867, 2013, `doi:10.1007/s00453-012-9661-3`): *"Is Proper Circular Arc Deletion [edge deletion] in $\mathsf{FPT}$?"* (Note: *vertex deletion* was solved by Cao–Yuan–Wang in *MFCS 2023* / *Inf. Comput.* 2024; *proper Helly* circular-arc edge deletion was solved in the same paper; general non-Helly **edge deletion** remained open!)

## Critical Citation & Hypothesis Verification (verified directly from `2202.00854/main.tex` & `OC`)

1. **`Cao–Yuan–Wang` (*MFCS 2023* / *Inf. Comput.* 2024):**
   - **Author order:** **Yixin Cao, Hanchun Yuan, and Jianxin Wang** (not Cao–Wang–Yuan).
   - **Venues:** *MFCS 2023*, *LIPIcs* **272**:31:1–31:15 (`doi:10.4230/LIPIcs.MFCS.2023.31`, `arXiv:2202.00854v1`); **journal version:** ***Information and Computation* (2024), 105211, `doi:10.1016/j.ic.2024.105211`**!
   - **`cor:reduced-non-bipartite` (verbatim, `main.tex` L980–982):** *"If a reduced graph $R$ is not bipartite, then $R$ is the complement of a proper circular-arc graph."*
   - **Definition of *reduced* (verbatim, `main.tex` L751–755):** *"We say that a graph is reduced if it is both connected and co-connected, and it contains no $C_3^*$, $C_5^*$, $\overline{C_4^*}$, $C_6$, $S_3$, $\overline{S_3^*}$, $F_1$, $F_2$, $F_3$, or $F_4$."* (Exact 10-graph forbidden list + connected + co-connected; does **NOT** require twin-freeness! Verify `PROOF.md`'s Subcase 4b checks all 10 graphs + co-connectedness, not only $\{C_3, C_5, C_6, F_1, F_2, F_3\}$!)
2. **`Cao (2017)`:** Yixin Cao, *"Unit interval editing is fixed-parameter tractable"*, ***Information and Computation* 253:109–126 (2017)**, **`doi:10.1016/j.ic.2017.01.008`**. (`2202.00854` p. 7 confirms $O(4^{k_1+k_2}(m+n))$ for proper interval deletion, $O(6^k(m+n))$ for vertex deletion — exact match!)
3. **`van 't Hof & Villanger (2013)`:** ***Algorithmica* 65(4):845–867 (2013)**, **`doi:10.1007/s00453-012-9661-3`**.
4. **`Crespelle–Drange–Fomin–Golovach (2023)`:** ***Computer Science Review* 48:100556 (2023)**, **`doi:10.1016/j.cosrev.2023.100556`**, `arXiv:2001.06867v2`.
5. **`Tucker (1974)`:** *Discrete Math.* **7**(1–2):167–195 (`doi:10.1016/S0012-365X(74)80027-0`); **`Gallai (1967)`:** *Acta Math. Acad. Sci. Hungar.* **18**:25–66.

## Sources & Exact Queries Run (`2026-12-14T09:37Z–09:40Z`)

1. **Untruncated `origin/main` & `RESULTS.md` (`09:37Z`, `11,096` lines):** `8` orthogonal hits (Eulerian editing/subgraph entries citing `2001.06867`); `origin/main:targets/` (`1,908`): `0` overlap.
2. **Local Snapshots & Feeds (`09:37Z–09:38Z`):** `457` snapshots (`7` hits: Sweeps 311/322 zero-result logs + `Okidoki9903#4813` [`FORM-20127` *q-proper circular-arc forbidden families*, inspected directly -> orthogonal]); `hexagonmath` (`3,885`): `0` relevant; `isitsolved`: **`0/0/0/0`**.
3. **Forward Citation Graphs (`09:37Z–09:39Z`, `OC` `200 OK`!):**
   - `OC hof2013` (`28`), `OC cao2017` (`15`), `OC CSR23` (`30`), `OC MFCS23.31` (`0`), `OC 2202.00854` (`0`).
   - All recent untitled DOIs resolved (`10.1007/s00453-025-01293-0` = `2305.03440` chordal/interval VD by tw; `10.1016/j.ic.2024.105211` = Cao–Yuan–Wang journal version; `10.1016/j.jcss.2023.03.004` = scattered classes; `10.1145/3571075` = Zehavi); 6 recent `CSR23` arXiv citers fetched (`2602.00644` $T_{h+1}$-free ED, `2510.00149`, `2509.11448`, `2504.16803`, `2502.02572`, `2201.13140`) — all orthogonal.
4. **`tools/arxiv_fetch.py` (`09:37Z`):** `pca del/edit` = `12/12`, `pca edge` = `9/9` — all inspected, `0` non-Helly PCA edge deletion results.
5. **Live Zero-`429` GitHub API (`09:38Z`):** `Okidoki9903/unsolved-science` (`#4813` q-proper forbidden families, `0` issues); global `"proper circular-arc" "edge deletion"` `0/0`; `"2202.00854"` `0/0` (`31` code = bib/feeds/noise); `open-goat`/`1337` `0/0`.
6. **Live Web Search (`google_search`, `09:37Z–09:39Z`):** `8` queries — `0` resolutions (also confirmed Nov. 2026 RG item is `PHCA` vertex deletion kernel, not PCA edge deletion!).

## Honest Coverage Gaps (re-check at Gate 3)

- `S2 2202.00854` returned `429`, `S2 CSR23` returned `404`, `S2 hof2013` returned `0`-cit stub (`OC` covered `28/15/30` live!).
- Elsevier-paywalled `Inf. Comput. 2024, 105211` (Cao–Yuan–Wang) & `CSR 48:100556` final PDFs (audited against `2202.00854v1` & `2001.06867v2` TeX!).
- Remaining `CSR23` non-arXiv 2024–2026 DOIs (`jcss.2025.103727`, `disc.2025.114699`, `s10878-025-01378-0`, etc.), CrossRef/OpenAlex (`429`), DBLP (Anubis), `pequalnp.com` SPA internals (`open-goat` API `0`), non-English/X/unpublished.
