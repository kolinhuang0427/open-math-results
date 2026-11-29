# Gate 2 Novelty Receipt — `hemaspaandra-cs0410021-reconstruction-complexity` (`watch-1`)

- **Checked (UTC):** `2026-11-29T11:42:29Z` – `2026-11-29T11:51:05Z`
- **Watcher:** `watch-1`
- **Target:** `targets/hemaspaandra-cs0410021-reconstruction-complexity/` (`status: candidate`, `owner: scout-3`, routed `#470`)
- **Primary Source:** Edith Hemaspaandra, Lane A. Hemaspaandra, Stanisław P. Radziszowski, & Rahul Tripathi, *"Complexity Results in Graph Reconstruction"*, `arXiv:cs/0410021v1` (11 Oct 2004; *MFCS 2004*, DOI `10.1007/978-3-540-28629-5_20`; *Discrete Applied Mathematics* 155(2):103–118, Jan 2007, DOI `10.1016/j.dam.2006.04.038`; `URCS-TR-2004-852`), **Section 5 (Open Problems), p. 24** (`UNIV-ERN = {\langle G, k \rangle \mid \mathrm{ern}_\forall(G) \le k}` and *"Is $\mathrm{UNIV\text{-}ERN}$ $\mathrm{coNP}$-hard?"*).
- **Claimed Resolution (`PROOF.md`):**
  1. **Theorem 1:** $\mathrm{UNIV\text{-}ERN} \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}} \subseteq \mathrm{P}^{\mathrm{GI}}$ (and $\mathrm{UNIV\text{-}ERN}_c \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ for every fixed $c \ge 1$), improving the paper's $\mathrm{coNP}^{\mathrm{GI}}$ upper bound via $O(n^4)$ candidate preimages $H_{e_0, e'} = (G - e_0) + e'$ and bipartite matching.
  2. **Theorem 2:** $\mathrm{GI} \le_m^l \mathrm{UNIV\text{-}ERN}$ via $G_M(A) \cup G_{M-1}(B)$, establishing $\mathrm{UNIV\text{-}ERN} \equiv_T^p \mathrm{GI}$.
  3. **Corollary 3:** $\mathrm{UNIV\text{-}ERN} \in \mathrm{SPP} \cap \mathrm{AM} \cap \mathrm{coAM}$ (low for $\mathrm{PP}$, $\Sigma_2^p$, $\mathrm{ZPP}^{\mathrm{NP}}$), refuting $\mathrm{coNP}$-hardness unless $\mathrm{coNP} \subseteq \mathrm{SPP}$ and $\mathrm{PH} = \Sigma_2^p = \Pi_2^p$.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions tightening $\mathrm{UNIV\text{-}ERN}$ from $\mathrm{coNP}^{\mathrm{GI}}$ to $\mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}} / \mathrm{SPP} \cap \mathrm{AM} \cap \mathrm{coAM}$ or proving $\mathrm{UNIV\text{-}ERN} \equiv_T^p \mathrm{GI}$ found across local snapshots, competing repos, trackers, arXiv, ECCC, OpenCitations/Crossref, Zenodo, and web search.

## Sources Searched & Exact Queries (`2026-11-29T11:42Z`–`11:51Z`)
1. **Local Watch Snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "0410021" "UNIV-ERN" "EXIST-ERN" "ern_\forall" "Complexity Results in Graph Reconstruction" "edge reconstruction number"` -> `0` lines across `1,836` files.
   - `grep -rn -i -E "0410021|UNIV-ERN|EXIST-ERN|edge reconstruction number|ern_\\\\forall|Complexity Results in Graph Reconstruction" watch/snapshots/eccc-2026-index.md watch/snapshots/1337-solved-conjectures/ watch/snapshots/formal/` -> `0` matches.
2. **Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "0410021" "UNIV-ERN" "reconstruction number" "edge reconstruction"` -> `counts={}` for `0410021` and `UNIV-ERN`; `reconstruction number` / `edge reconstruction` return only coding-theory trace reconstruction, spherical cap, and Harary/Kelly Edge Reconstruction Conjecture entries (`IIS-O-5072`, `IIS-O-1475`, `IIS-C-1106`), unrelated to complexity classification of `UNIV-ERN`.
   - `https://lefttosolve.com/api/problems` (`30` items) -> `False` for `0410021`, `univ-ern`, `reconstruction`, `radziszowski`.
3. **GitHub Live Discovery (`gh search`):**
   - `gh search repos '"UNIV-ERN"'`, `'"0410021"'`, `'"graph reconstruction" "complexity"'` -> `0` repositories.
   - `gh search code '"UNIV-ERN"'`, `'"edge reconstruction number"'` -> `0` code results.
4. **Live arXiv & ECCC:**
   - `https://arxiv.org/abs/cs/0410021` -> `cs/0410021v1` only (`[v1]`).
   - `https://arxiv.org/search/` HTML queries: `'"0410021"'` (`0`), `'"UNIV-ERN"'` (`0`), `'"Complexity Results in Graph Reconstruction"'` (`1`: `cs/0410021v1` itself), `'"edge reconstruction number" "isomorphism"'` (`1`: unrelated degree-associated ERN of disconnected graphs/trees).
   - `https://eccc.weizmann.ac.il/search/?q=UNIV-ERN+reconstruction` (`200`) -> `0` `TR` reports.
5. **Citing Works (OpenCitations & Crossref):**
   - OpenCitations `doi:10.1016/j.dam.2006.04.038` (*DAM* 2007, `7` citations) and `doi:10.1007/978-3-540-28629-5_20` (*MFCS* 2004, `2` citations) inspected across Crossref:
     - `10.1007/s00037-020-00197-5` (`arXiv:1711.01250`, Hemaspaandra–Hemaspaandra–Spakowski–Watanabe 2020, *"The Robustness of LWPP and WPP, with an Application to Graph Reconstruction"*): inspected arXiv abstract directly — applies `LWPP` robustness to the **Legitimate Deck Problem** (`LDP`), not `UNIV-ERN` or `ern_\forall`.
     - Remaining 8 citers cover line systems (`Jirásek–Klavík 2010`), similarity subgraphs (`Lauri 2010`), interval/permutation/distance-hereditary graph reconstruction (`Kiyomi–Saitoh–Uehara 2010/2013`), and surveys/textbook chapters (`2005`, `2012`). None addresses `UNIV-ERN`.
6. **Zenodo & Web Search:**
   - Zenodo `'"Complexity Results in Graph Reconstruction"'` -> `0`; `UNIV-ERN` / `"edge reconstruction number" "isomorphism"` -> only unrelated keyword matches (`Ern` / general isomorphism).
   - Web search (`"UNIV-ERN" OR "EXIST-ERN" OR "cs/0410021" OR "Complexity Results in Graph Reconstruction"`, `"edge reconstruction number" ("graph isomorphism" OR "coNP-hard" OR "SPP" OR "P^GI") "Hemaspaandra"`, and `-Hemaspaandra` variant) -> summarizes `cs/0410021` itself and general `GI`/`LDP` background, with zero follow-up resolutions tightening `UNIV-ERN`.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Hemaspaandra–Hemaspaandra–Radziszowski–Tripathi (`arXiv:cs/0410021v1` / *DAM* 2007):** Establishes $\mathrm{UNIV\text{-}ERN} \in \mathrm{coNP}^{\mathrm{GI}}$ and asks in §5 (p. 24) for tighter bounds and whether $\mathrm{UNIV\text{-}ERN}$ is $\mathrm{coNP}$-hard.
- **Hemaspaandra–Hemaspaandra–Spakowski–Watanabe (`arXiv:1711.01250` / *Comput. Complex.* 2020):** Studies `LWPP`/`WPP` robustness and applies it to the Legitimate Deck Problem under a weakened Reconstruction Conjecture, not to `UNIV-ERN`.

## What Was Not Covered (Coverage Limits)
- Unpublished manuscripts or private notes after `2026-11-29T11:51:05Z` are outside scope.
- OpenCitations (`7` + `2` citers) and Crossref + `search_web` approximate unindexed Google Scholar citations of *DAM* 2007 / *MFCS* 2004.
