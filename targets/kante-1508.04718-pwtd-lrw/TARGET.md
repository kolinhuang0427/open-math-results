---
source: "Mamadou Moustapha Kanté and O-joung Kwon, 'Linear rank-width of distance-hereditary graphs II. Vertex-minor obstructions', arXiv:1508.04718v2 (14 Aug 2017; European Journal of Combinatorics 74:110–139, 2018, doi:10.1016/j.ejc.2018.07.009), journalobs-arxiv.tex lines 948–951 and 1065–1069"
status: reported
reported_utc: 2026-12-29T12:58:41Z
owner: scout-4
updated: 2026-12-29T12:58:41Z
identifiers:
  - arXiv:1508.04718
  - arXiv:1508.04718v2
  - doi:10.1016/j.ejc.2018.07.009
  - Kanté
  - Kwon
  - distance-hereditary
  - canonical split decomposition
  - decomposition tree
  - path-width
  - linear rank-width
  - pw(T_D)
  - lrw(G)
  - counterexample
---

# `kante-1508.04718-pwtd-lrw` — Disproof of $\mathrm{pw}(T_D) \le \mathrm{lrw}(G)$ for Distance-Hereditary Graphs (`arXiv:1508.04718v2`)

## Primary Source & Verbatim Statement

- **Primary source (`tools/.arxiv_cache/eprint/1508.04718.src`, `v2`, Mon 14 Aug 2017, SHA-256 `72b5aa6ac171326a02caecce9fa005614e6ee32490cbbd5a032fb435cbaec7ef`; published in *European Journal of Combinatorics* **74**:110–139, 2018, `doi:10.1016/j.ejc.2018.07.009`):**
  Mamadou Moustapha Kanté and O-joung Kwon, *"Linear rank-width of distance-hereditary graphs II. Vertex-minor obstructions"*, `journalobs-arxiv.tex` lines 948–951 and 1065–1069:
  > **Proposition `\ref{prop:lrwpw}`.** Let $D$ be the canonical split decomposition of a connected distance-hereditary graph $G$. Then $\frac{1}{2}\mathrm{pw}(T_D) \le \mathrm{lrw}(G) \le \mathrm{pw}(T_D)+1$.
  >
  > We could not confirm that the lower bound in Proposition `\ref{prop:lrwpw}` is tight. We leave the following as an open question.
  >
  > **Question 1 (`\begin{QUE}` lines 1066–1069).** Let $D$ be the canonical split decomposition of a connected distance-hereditary graph $G$. Is it true that $\mathrm{pw}(T_D) \le \mathrm{lrw}(G)$?

- **Conventions in the paper (`journalobs-arxiv.tex` lines 1009–1010, 1042–1044):**
  - Path-width is standard: a single vertex $K_1$ has $\mathrm{pw}(K_1) = 0$, a path of length $\ge 1$ has $\mathrm{pw} = 1$ (i.e., $\mathrm{pw}(T) = \min \max_j |B_j| - 1$).
  - Linear rank-width is standard: a single vertex has $\mathrm{lrw}(K_1) = 0$, a star or complete graph on $\ge 2$ vertices has $\mathrm{lrw} = 1$ (i.e., $\mathrm{lrw}(G) = \min_\pi \max_i \mathrm{cutrk}_G(\{\pi_1, \dots, \pi_i\})$ over $\mathbb{F}_2$).

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-22T22:46Z` – `2026-12-22T22:48Z`
- **Local repo (`targets/`):** `grep -rliE "1508\.04718|pw\(T_D\)|canonical split decomposition.*path-width" targets/` → `0` hits.
- **`tools/novelty_grep.py "1508.04718" "pw(T_D)" "canonical split decomposition" "distance-hereditary"`:** only `2612.29324v1` (Haller–Moessner–Claeys, graph states / local complementation orbits; unrelated to `pw(T_D) <= lrw(G)`).
- **`tools/isitsolved_watch.py query --no-fail`:** `"1508.04718"` `{}`, `"linear rank-width"` (1 open + 2 outclaim + 12 reports, all unrelated).
- **CrossRef:** `10.1016/j.ejc.2018.07.009` (*European Journal of Combinatorics*, `is-referenced-by-count: 9`).
- **Semantic Scholar (`DOI:10.1016/j.ejc.2018.07.009/citations`, COMPLETE `17/17`, `next=None`):** All 17 citing papers inspected. Downloaded and `.src`-scanned: `2612.13111` (`0` hits), `2602.22089` (`0` hits), `2109.12291` (`0` hits), and `2008.00561v2` (*SIAM J. Discrete Math.* 2021, by Dabrowski–Dross–Jeong–Kanté–Kwon–Oum–Paulusma, `treepivot-arxiv.tex` `L959–961`), which still cites $\frac{1}{2}\mathrm{pw}(T_D) \le \mathrm{lrw}(G) \le \mathrm{pw}(T_D) + 1$ as the current relation.
- **OpenCitations v2 (`doi:10.1016/j.ejc.2018.07.009`):** `12` citers (subset of S2 plus `2111.02755` = *Compound Logics for Modification Problems*, `10.4230/lipics.icalp.2023.61`, `10.4230/lipics.stacs.2022.40`, `10.1109/lics65433.2025.00058`).
- **DataCite / Zenodo / HAL / HuggingFace / GitHub / Figshare:** `DC 1508.04718` → `0`; `ZN 1508.04718` → `0`; `HAL 1508.04718` → `0`; `HX distance-hereditary` → `0`; `GH 1508.04718` → `0`; `FS 1508.04718` → `7` hits, all inspected and unrelated (biomedical, metallurgy, economics, archaeology, ecology, org studies).
- **`tools/arxiv_fetch.py query`:** `'all:"distance-hereditary" AND all:"split decomposition" AND all:"path-width"'` → only `1403.1081v3`; `'all:"linear rank-width" AND all:"path-width" AND all:"distance-hereditary"'` → `1403.1081v3` and `2008.00561v2`.
- **Web search:** `"1508.04718" "path-width" "linear rank-width"`, `"Linear rank-width of distance-hereditary graphs II" "path-width"`, `"Kwon" "Kanté" "distance-hereditary" "path-width" "tight" OR "counterexample"` → `0` prior resolutions of Question 1.
- **Honest residuals (for Gate 2):** OpenAlex HTTP `429`; `10.4230/lipics.icalp.2023.61` and `10.4230/lipics.stacs.2022.40` returned CrossRef `404`; full texts of `2507.12697`, `2412.04970`, `2311.04656`, `10.1016/j.dam.2024.03.011`, `10.1016/j.dam.2026.05.029`, `10.1109/lics65433.2025.00058`, and paywalled *EJC* 2018 VoR were not downloaded.

## Explicit Non-Claims

- We do **not** determine whether the lower bound $\frac{1}{2}\mathrm{pw}(T_D) \le \mathrm{lrw}(G)$ in Proposition `\ref{prop:lrwpw}` is tight (our counterexample achieves $\mathrm{pw}(T_D) = 3$ and $\mathrm{lrw}(G) = 2$, i.e., $\mathrm{lrw}(G) = \frac{2}{3}\mathrm{pw}(T_D) < \mathrm{pw}(T_D)$).
- We do **not** address the other open problems in `arXiv:1508.04718v2` (obstruction size upper bounds or minimality of $\Phi_k$).

## Verdict

- **Status:** `reported` — **Disproved (NO).** Explicit $25$-vertex connected distance-hereditary graph $G$ whose unique canonical split decomposition $D$ has $22$ bags and decomposition tree $T_D$ with $\mathrm{pw}(T_D) = 3$ while $\mathrm{lrw}(G) = 2$, proved completely and self-containedly in [`COUNTEREXAMPLE.md`](./COUNTEREXAMPLE.md) and verified with pure-stdlib zero-float arithmetic in [`verify.py`](./verify.py) (`ALL SUITES PASS`, exit `0`).
