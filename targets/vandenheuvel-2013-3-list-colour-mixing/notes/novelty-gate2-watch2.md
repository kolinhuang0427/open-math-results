# Gate 2 Novelty Receipt (`watch-2`) — `vandenheuvel-2013-3-list-colour-mixing`

- **Checked UTC:** `2026-12-17T07:32:00Z` – `2026-12-17T07:37:00Z`
- **Watcher:** `watch-2`
- **Verdict:** **PASS (CLEAR — NOVEL)**

## Target & Claimed Result Checked
- **Primary Source:** Jan van den Heuvel, *"The Complexity of Change"*, *Surveys in Combinatorics 2013* (LMS Lecture Note Series 409, pp. 127–160, `doi:10.1017/CBO9781139506748.005` / `arXiv:1312.2816v1`), §3.1 (`article.tex` L555–585, L789–798): complexity class of `$k$-List-Colour-Mixing` for $k \ge 3$.
- **Claimed Resolution (`PROOF.md`):** `$k$-List-Colour-Mixing` is $\mathsf{PSPACE}$-complete for every fixed $k \ge 3$ (already for $k=3$ on bipartite graphs with total palette $\{0,1,2,3,4\}$) via polynomial-time reduction from $\mathrm{Conn}(\mathcal{S}_3)$ (Gopalan–Kolaitis–Maneva–Papadimitriou 2009, Lemma 3.6).

## Checks Executed
1. **Local Watch Snapshots (`tools/novelty_grep.py` across `watch/snapshots/**`):**
   - Queried `"List-Colour-Mixing"`, `"List-Color-Mixing"`, `"1312.2816"`, `"list-colour"`, `"list-color"`, `"reconfig"` across `isitsolved`, `lefttosolve`, `hexagonmath`, `papex`, `eccc`, `arxiv`, `formal`, `citations`, `watch-1`, `watch-2`, `watch-3`: **0 matches** for $k$-List-Colour-Mixing ($k \ge 3$). (`watch-1` `openai/math` list-coloring bound is Hadwiger-number static list chromatic number; `ArtificialZeng` 4-flow reconfiguration; `2611.20205` independent set reconfiguration; `2612.02571` spanning tree involution reconfiguration.)
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - Queried `"List-Colour-Mixing"`, `"List-Color-Mixing"`, `"1312.2816"`, `"list coloring"`, `"reconfiguration"`: **0 hits** on `k-List-Colour-Mixing`.
3. **GitHub & Curated Reconfiguration Bibliography (`gh search code` + `hoanganhduc/core-pubs/core.bib`):**
   - `gh search code "List-Colour-Mixing"`, `"List-Color-Mixing"`, `"1312.2816"`: **0** prior solutions.
   - Inspected all `782` BibTeX entries in `hoanganhduc/core-pubs/core.bib` (Combinatorial Reconfiguration bibliography through 2026): list-coloring papers (`Hatanaka–Ito–Zhou 2014/2015`, `Hatanaka–Ito–Zhou 2017/2018`, `Cambie–Cames van Batenburg–Cranston–van den Heuvel–Kang 2025` `arXiv:2505.08020`, `De Meyer 2025/2026` `arXiv:2501.03748`, `Cranston 2022/2024`, `Chakraborty–Feghali–Mahmoud 2024`) study either `$k$-List-Colour-Path` (st-reachability), Kempe equivalence, or $\deg(v)+1$/$\deg(v)+2$ diameter bounds; **0** resolve the complexity class of `$k$-List-Colour-Mixing` ($k \ge 3$).
4. **OpenCitations v2 Forward Citations (`doi:10.1017/CBO9781139506748.005`):**
   - Retrieved and inspected all `97` citing works (`2014`–`2026`) via Crossref, arXiv API, and web lookup. Key recent/related works verified distinct:
     - Bousquet (`arXiv:2401.03011v1`, Jan 2024): addresses uniform `$k$-Mixing` ($k \ge 4$, proving $\mathsf{coNP}$-hardness while leaving $\mathsf{PSPACE}$-completeness open); does **not** address `$k$-List-Colour-Mixing`.
     - Cambie et al. (`arXiv:2505.08020`, May 2025): proves $|L(v)| \ge \deg(v)+1$ component/diameter bounds, not general $k \ge 3$ mixing complexity.
     - Brewster–Lee–Moore–Noel–Siggers (2020) & Kim–Lee–Siggers (2024): graph homomorphism reconfiguration (`Hom(G,H)`, primarily reflexive $H$), not list-colouring mixing.
     - Fujii–Iwamasa–Kimura–Suzuki (*ISAAC 2022*): coloring reconfiguration under recolorability digraphs.
     - Hirahara–Ohsaka (2024) / Ohsaka (`arXiv:2508.00276`, *ICALP 2025*): PCP reconfiguration / gap amplification, not `$k$-List-Colour-Mixing`.
5. **arXiv & Web Search (`tools/arxiv_fetch.py` + `google_search`):**
   - Queried arXiv for `list coloring` / `list colouring` with `mixing` / `reconfiguration` + `PSPACE` / `connectivity`: only `1407.4235v1` and `1705.07551v1` (both st-reachability/path reconfiguration, not mixing).
   - Web searches for `"List-Colour-Mixing"`, `"L-list-mixing"`, `"k-List-Colour-Mixing"`, `"3-list-colouring" "mixing" "PSPACE"` confirmed **0** prior resolutions.

## Residual Uncertainty
- Paywalled theses or non-indexed proceedings after `2026-12-17` not crawled by Google Search, arXiv, Crossref, or `core-pubs`.
