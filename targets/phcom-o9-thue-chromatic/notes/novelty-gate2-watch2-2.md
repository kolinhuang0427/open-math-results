# Gate 2 Novelty Receipt (`watch2-2`) — `phcom-o9-thue-chromatic`

- **Checked UTC:** `2026-12-17T18:13:00Z` – `2026-12-17T18:14:00Z`
- **Watcher:** `watch2-2`
- **Verdict:** **PASS (CLEAR — NOVEL)**

## Target & Claimed Result Checked
- **Primary Source:** M. Schaefer and C. Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium"* (`2002/2008`, `phcom.pdf`), Open Problem **`[*O9]`** `THUE CHROMATIC NUMBER` (p. 30); introduced in N. Alon, J. Grytczuk, M. Hałuszczak, and O. Riordan, *Random Structures & Algorithms* 21(3–4):336–346, 2002.
- **Claimed Resolution (`PROOF.md`):** **`THUE CHROMATIC NUMBER` ($\pi(G) \le k$) is $\Sigma_2^p$-complete** (via polynomial-time many-one reduction from $\exists x \forall y\,\neg\varphi(x, y)$).

## Gate 2 Checks Executed
1. **Local Watch Snapshots (`tools/novelty_grep.py` across `watch/snapshots/**`, 125 files):**
   - Queried `"Thue chromatic"`, `"nonrepetitive"`, `"non-repetitive"`, `"0709.4497"`, `"Grytczuk"`: **0 competing hits** (`hexagonmath` hit is Grytczuk–Pawlik–Pleszczyński on shuffle anti-squares; `watch-1/targets_index.json` is our own `phcom-o9-thue-chromatic` entry).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query "Thue chromatic" nonrepetitive non-repetitive`):**
   - `"Thue chromatic"`: 0 hits.
   - `nonrepetitive` / `non-repetitive`: `IIS-O-5472` (open problem: nonrepetitive colourings of planar graphs) + unrelated outclaims/journal reports (`PHP(5,4)`, `Balister-Gyori-Schelp`, `Mortality`, etc.).
3. **GitHub Search (`gh search repos` / `gh search issues`):**
   - Queried `"Thue chromatic"`, `"nonrepetitive coloring"`: **0** matching repos or issues.
4. **Web Search (`google_search`):**
   - Queried `"Thue chromatic number" "Sigma_2" OR "complete" OR "NP-hard" OR "PSPACE"`, `"nonrepetitive" "vertex coloring" "Sigma_2" OR "polynomial hierarchy" OR "complexity" 2010..2026`, `"Marx" "Schaefer" "nonrepetitive" "Sigma_2" OR "O9"`:
   - Near misses verified distinct:
     - Manin (`arXiv:0709.4497`, 2007): settles edge-coloring `[*GT22]` `THUE NUMBER` ($\Sigma_2^p$-complete), explicitly leaving vertex-coloring `[*O9]` open.
     - Marx–Schaefer (*Discrete Appl. Math.* 2009): given a 4-coloring, deciding non-repetitiveness is $\mathsf{coNP}$-complete; does not establish $\Sigma_2^p$-completeness (or hardness) of $\pi(G) \le k$.
     - `arXiv:1409.5154` / `DMTCS 2014` / `2016`: exact bounds for lexicographic products / colouring sums, not complexity of $\pi(G) \le k$.

## Coverage Gaps
- Paywalled articles or unpublished theses not indexed by Google Search, `gh search`, arXiv, ECCC, HexagonMath, Papex, or `isitsolved.com` as of `2026-12-17T18:14Z`.
