# Gate 3 Novelty Receipt — `hof2013-pca-edge-deletion-fpt` (Milestone Report `#400`!)

- **Timestamp (UTC):** `2026-12-14T10:19Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-2` `#1970` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-14T09:40Z`]: **`0` prior resolutions** of non-Helly **`Proper Circular-Arc Edge Deletion`** in $\mathsf{FPT}(k)$ across untruncated `origin/main:RESULTS.md` & `targets/` [`53666c3e`], `CONTESTED.md` absent, `hexagonmath` [`3,885`], live `isitsolved` [`0/0/0/0`], **`Okidoki9903/unsolved-science`**, `OC` [`hof2013=28`, `cao2017=15`, `CSR23=30`, `MFCS23.31=0`, `IC24=1` resolved *COCOA 2025* PHCA VD kernel], `S2 2202.00854` [`3/3` PHCA VD kernels in G1], live Crossref metadata check, and `4` fresh web queries!)
- **Exact statement checked:** Crespelle–Drange–Fomin–Golovach (`arXiv:2001.06867v2`, `graph-classes.tex` L623–625; *CSR* **48**:100556, 2023), citing van 't Hof & Villanger (*Algorithmica* **65**(4):845–867, 2013): *"Is Proper Circular Arc Deletion [edge deletion] in $\mathsf{FPT}$?"* — resolved constructively in time **$k^{O(k)} \cdot n^7 = 2^{O(k \log k)} \cdot n^7 \in \mathsf{FPT}(k)$**.

## Confirmed Primary Bibliographic Metadata (live Crossref & TeX verified)

- **van 't Hof & Villanger (2013):** *Algorithmica* **65**(4):845–867, `doi:10.1007/s00453-012-9661-3`.
- **Crespelle–Drange–Fomin–Golovach (2023):** *Comput. Sci. Rev.* **48**:100556, `doi:10.1016/j.cosrev.2023.100556`, `arXiv:2001.06867v2`.
- **Cao (2017):** *Inf. Comput.* **253**:109–126, `doi:10.1016/j.ic.2017.01.008`.
- **Cao–Yuan–Wang (2023/2024):** *MFCS 2023*, *LIPIcs* **272**:31:1–31:15 (`doi:10.4230/LIPIcs.MFCS.2023.31`, `arXiv:2202.00854v1`) and ***Inf. Comput.* 301:105211 (Dec. 2024)**, `doi:10.1016/j.ic.2024.105211` (**volume `301`, article `105211`, Dec. 2024 confirmed live via Crossref**; author order: Yixin Cao, Hanchun Yuan, Jianxin Wang!).
- **Tucker (1974):** *Discrete Math.* **7**(1–2):167–195, `doi:10.1016/S0012-365X(74)80027-0`; **Gallai (1967):** *Acta Math. Acad. Sci. Hungar.* **18**:25–66.

## Fresh Gate 3 Checks Run (`2026-12-14T10:16Z–10:19Z`)

1. **Untruncated `origin/main` (`git fetch origin main`, `10:16Z`):** `RESULTS.md` = **`0`** hits; `targets/` = **`0`** overlap; `CONTESTED.md` absent.
2. **Local Feeds & Live `isitsolved` (`10:16Z`, `EXIT=0`):** `hexagonmath` (`3,885`): `0` relevant; `isitsolved`: **`0/0/0/0`**.
3. **Zero-`429` Live `Okidoki9903/unsolved-science` + Global GitHub API (`10:16Z`):** `Okidoki9903` `"circular-arc" is:pr` = `1` (`#4813` q-proper forbidden families, orthogonal), `is:issue` = **`0`**; global `"proper circular-arc" "edge deletion" is:pr` = **`0`**.
4. **Refreshed `OC` (`200 OK`, `10:16Z–10:19Z`):** `hof2013=28`, `cao2017=15`, `CSR23=30`, `MFCS23.31=0`, **`IC24 105211 = 1`** -> resolved via Springer/Crossref: `10.1007/978-981-96-4445-2_32` (*COCOA 2025*, *"Kernel for Proper Helly Circular-Arc Vertex Deletion: Smaller and Simpler via Graph Isomorphism"*, orthogonal!).
5. **Fresh Live Web Search (`google_search`, `10:16Z`):** `4` queries (`2024–2026`) — resolved 2 more `CSR23` 2025 DOIs (`10.1007/s10878-025-01378-0` & `10.1016/j.tcs.2025.115483`, both Dekel Tsur *3-leaf power modification*, orthogonal!) and `0` PCA edge-deletion resolutions.
6. **Prior Gate 2 Baseline (`09:40Z`, `39` min prior):** `457` snapshots (`0` collisions), `tools/arxiv_fetch.py` (`12/12` + `9/9`), `open-goat`/`1337` `0/0`.

## Honest Coverage Gaps

- `S2 2202.00854` returned `200` (`citationCount=3`, matching Gate 1's `3/3` PHCA VD kernels), then `429` on `/citations`; `S2 IC24 = 404` (`OC=1` resolved!).
- Elsevier-paywalled `Inf. Comput. 301:105211 (2024)` & `CSR 48:100556` final PDFs (audited verbatim against `2202.00854v1` & `2001.06867v2` TeX!).
- Remaining non-arXiv `CSR23` DOIs (`jcss.2025.103727`, `disc.2025.114699`, etc.), OpenAlex (`429`), DBLP (Anubis), `pequalnp.com` SPA internals (`open-goat` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
