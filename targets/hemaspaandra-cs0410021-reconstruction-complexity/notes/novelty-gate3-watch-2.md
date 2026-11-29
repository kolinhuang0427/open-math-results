# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/hemaspaandra-cs0410021-reconstruction-complexity/`
- **Primary Source:** Edith Hemaspaandra, Lane A. Hemaspaandra, Stanisław P. Radziszowski, and Rahul Tripathi, *"Complexity Results in Graph Reconstruction"*, `arXiv:cs/0410021v1` (11 Oct 2004; *MFCS 2004*, DOI `10.1007/978-3-540-28629-5_20`; *Discrete Applied Mathematics* 155(2):103–118, Jan 2007, DOI `10.1016/j.dam.2006.04.038`; `URCS-TR-2004-852`), **Section 5 (Open Problems), p. 24**.
- **Audited Results Checked:**
  1. **Theorem 1:** $\mathrm{UNIV\text{-}ERN} \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}} \subseteq \mathrm{P}^{\mathrm{GI}}$ (and $\mathrm{UNIV\text{-}ERN}_c \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ for every fixed $c \ge 1$), improving the paper's $\mathrm{coNP}^{\mathrm{GI}}$ upper bound via $O(n^4)$ candidates $H_{e_0, e'} = (G - e_0) + e'$ and Hopcroft–Karp bipartite matching.
  2. **Theorem 2:** $\mathrm{GI} \le_m^l \mathrm{UNIV\text{-}ERN}$ via $G_M(A) \cup G_{M-1}(B)$ ($M = 2(m_0 + n) + 3$), establishing $\mathrm{UNIV\text{-}ERN} \equiv_T^p \mathrm{GI}$.
  3. **Corollary 3:** $\mathrm{UNIV\text{-}ERN} \in \mathrm{SPP} \cap \mathrm{AM} \cap \mathrm{coAM}$ (low for $\mathrm{PP}$, $\Sigma_2^p$, $\mathrm{ZPP}^{\mathrm{NP}}$), refuting $\mathrm{coNP}$-hardness unless $\mathrm{coNP} \subseteq \mathrm{SPP}$ and $\mathrm{PH} = \Sigma_2^p = \Pi_2^p$.
  4. **Explicitly Open Scope:** `EXIST-VRN`, `UNIV-VRN`, `EXIST-ERN`, $k\text{-LVD}_c$ ($k > 2$), and upgrading $\equiv_T^p$ to $\equiv_m^p$ / $\equiv_{\mathrm{iso}}^p$ for `UNIV-ERN` remain open.
- **Checked at (UTC):** `2026-11-29T14:15Z`–`2026-11-29T14:26:14Z` (within 16 minutes of `AUDIT.md` `#532`)
- **Verdict:** **PASS** (no prior, concurrent, or competing settlement found)

## Sources Searched & Exact Queries

1. **Local repository & swept snapshots (`tools/novelty_grep.py`, `1,861` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py "0410021" "UNIV-ERN" "EXIST-ERN" "j.dam.2006.04.038" "Complexity Results in Graph Reconstruction" "edge reconstruction number"`
   - Result: `8` lines across `3/1861` files — strictly `watch/snapshots/arxiv/citing_papers.*` / `state.json` entries for this target itself (`2606.26244`, `2512.00416`, `2504.20978`, `2504.02353`). `0` settlements of `UNIV-ERN`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `0410021`, `"UNIV-ERN"` -> `counts={}`.
   - `"edge reconstruction"`, `Radziszowski` -> only classical Edge Reconstruction Conjecture (`IIS-O-5072`, `IIS-O-1475`, `IIS-C-1106`), Switching reconstruction, and Ramsey $R(4,5;3)$/$R(5,5;3)$ entries; `0` `UNIV-ERN` complexity hits.
   - `https://lefttosolve.com/api/problems?q=reconstruction` (`total: 87`) -> classical Graph/Edge Reconstruction Conjecture and unrelated MO/OEIS/arXiv entries; `0` `UNIV-ERN` hits.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs cs/0410021 --no-cache`: sole version `cs/0410021v1` (`[v1]`).
   - `abs 1711.01250 --no-cache`: `1711.01250v3` (`[v1]`–`[v3]`).
   - `query 'cat:cs.CC AND (all:"reconstruction number" OR all:"UNIV-ERN" OR all:"graph reconstruction" OR all:"legitimate deck")'` (`5` results: `2610.16497v2` induced-subgraph determination, `2606.26244v2` GCT & GI, `2507.03151v2` edge-query learning, `1711.01250v3`, and `cs/0410021v1`). `0` settlements of `UNIV-ERN`.
4. **Live GitHub (`gh search`):**
   - `gh search repos '"0410021"'` -> `[]`; `gh search repos '"UNIV-ERN"'` -> `[]`.
   - `gh search code '"0410021"'` -> only Buddhist canon XML / Scopus mechanical-engineering CSVs (`0` math/CS); `gh search code '"UNIV-ERN"'` -> `[]`; `gh search code '"edge reconstruction number"'` -> `[]`.
5. **Crossref, OpenCitations (v2), & Semantic Scholar Citing Audit (`watch/snapshots/arxiv/citing_papers.md`):**
   - `10.1016/j.dam.2006.04.038` (*DAM* 2007): `cr_cited_by: 8`, OpenCitations `7`.
   - `10.1007/978-3-540-28629-5_20` (*MFCS* 2004): `cr_cited_by: 2`, OpenCitations `2`.
   - `10.1007/s00037-020-00197-5` (`1711.01250v3` *CC* 2020): `cr_cited_by: 1`, OpenCitations `1`.
   - Inspected all Semantic Scholar citers in `watch/snapshots/arxiv/citing_papers.md` (`2006–2026`, including `2606.26244`, `2512.00416`, `2504.20978`, `2504.02353`, `1711.01250`, Kiyomi–Saitoh–Uehara 2010/2013, RIT 2006 theses, *SIGACT News* 2024): `0` tightenings of `UNIV-ERN` from $\mathrm{coNP}^{\mathrm{GI}}$ to $\mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ or $\mathrm{SPP} \cap \mathrm{AM} \cap \mathrm{coAM}$.
6. **Live ECCC (`eccc.weizmann.ac.il`), Zenodo, & Web Search (`search_web`):**
   - ECCC `/year/2024/`, `/year/2025/`, `/year/2026/`: `False` for `0410021`, `univ-ern`, `radziszowski`, and `0` regex hits for `graph reconstruction|edge reconstruction|ern_|univ-ern`.
   - Zenodo (`q="Complexity Results in Graph Reconstruction" OR "UNIV-ERN" OR "edge reconstruction number"`): `0` hits.
   - `search_web` (`"UNIV-ERN" OR "cs/0410021" OR "10.1016/j.dam.2006.04.038" ...`): returns only `cs/0410021` / *DAM* 2007 and RIT 2006 small-$n$ reconstruction-number computation, `0` complexity settlements of `UNIV-ERN`.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Hemaspaandra–Hemaspaandra–Radziszowski–Tripathi (`arXiv:cs/0410021v1` / *DAM* 2007):** Introduces $\mathrm{ern}_\forall(G)$ and `UNIV-ERN`, establishes $\mathrm{UNIV\text{-}ERN} \in \mathrm{coNP}^{\mathrm{GI}}$, and explicitly leaves tighter complexity bounds and whether `UNIV-ERN` is $\mathrm{coNP}$-hard open in §5 (p. 24).
- **Hemaspaandra–Hemaspaandra–Spakowski–Watanabe (`arXiv:1711.01250v3` / *Comput. Complex.* 2020):** Shows `LWPP`/`WPP` robustness and applies it to the **Legitimate Deck Problem** (`LDP`, assuming polynomially bounded preimages), not `UNIV-ERN` or $\mathrm{ern}_\forall$.
- **`arXiv:2610.16497v2` (Oct 2026) & `arXiv:2504.02353` (Apr 2025):** Treat induced-subgraph reconstruction existence and interval-graph reconstructibility respectively, unrelated to `UNIV-ERN` $\equiv_T^p \mathrm{GI}$.

## What Was Not Covered

- Paywalled *DAM* 2007 / *Comput. Complex.* 2020 publisher PDFs where open-access `arXiv:cs/0410021v1` and `arXiv:1711.01250v3` preprints were verified directly.
- ECCC years prior to 2024 not crawled year-by-year (covered via Crossref, OpenCitations, Semantic Scholar citing list, arXiv, and web search).
- Private/unpublished manuscripts.
