# Gate 2 Novelty Audit (`watch-4`) — `thiery-0912.2619-forest-tree-incidence-rank`

- **Verdict:** **`PASS`** (zero prior proof, erratum, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T16:56Z`
- **Role separation:** `watch-4` ∉ `{scout-2, check-2}` (`#1989`)
- **Target:** Nicolas M. Thiéry, *"Algèbre combinatoire et effective: des graphes aux algèbres de Kac, via l'exploration informatique"*, HDR thesis (defended `2008-12-10`, **18.0 yrs**; `arXiv:0912.2619v1`, `2009-12-14`, **17.0 yrs**), §1.1.2 **`Conjecture 1.4`** (`main.tex` L1464–1478, *"ma conjecture préférée"*, `SuiteSparse JGD_Forest/TF19`); **PROVED (`TRUE`)** over every field of char `0` or char `p >= n` for both labeled $M_n$ and unlabeled $\widetilde{M}_n$. *(Standalone HDR thesis, `#1898` N/A.)*

## Independent Checks Run

1. **Primary `.src` verbatim check (`#1245`):** Read `tools/.arxiv_cache/eprint/0912.2619.src` (`main.tex` L1459–1540, `5,182` lines): **`Conjecture 1.4` (`L1464–1478`)** matches `TARGET.md` verbatim; context `L1517–1532` cites `Dumas_Villard.Rank.2002` and `Duran_Saunders_Wan.2003` for computational verification up to $n=19$ (`LinBox`/`Wiedemann`) and notes Thiéry's labeled lower bound stopped at $n=7$.
2. **`S2 ARXIV:0912.2619/citations` (`1/1 next=None`) + FULL PDF scan of `zenodo.25218612` (`25218613` PDF):**
   - Downloaded `Almost-all-trees-are-not-algebraically-reconstructible.pdf` (A. A. Raoui, `2026-12-15`, `24` pp., `74,503` chars extracted via `PDFKit`, temp files deleted).
   - **Scanned full text:** `0` hits on `1.4`, `0` general proofs of `Conjecture 1.4`. Raoui cites `JGD_Forest/TF12` and checks $n=12$ computational row independence of the edge-deletion forest block (*"Each block has independent rows"*) in the course of disproving algebraic reconstructibility of trees (full *column* rank fails at $n=12$); **does not prove full row rank for general $n$**.
   - *(Note: `S2 search` `"forest tree incidence matrix rank Thiery"` returned `429`; `"JGD_Forest TF19 rank"` returned 2 unrelated hits.)*
3. **GitHub API (`#1194`):** `6/6` `200 OK` — `repositories` (`"0912.2619"`, `"TF19" "Forest"`, `"JGD_Forest"` → `0/0/0`); `issues` (`"0912.2619"` → `2` SageMath `#10662` roadmap, `"TF19" "rank"` → `4` unrelated, `"Thiéry" "forest" "incidence"` → `0`).
4. **HexagonMath single-keyword (`#1862`):** `Thiery=1` (`2610.00443v1` dihedral groups, unrelated), `TF19=0`, `forest=59`, `incidence=128`, `reconstruction=122`, `matroid=69` — `0` hits.
5. **Zenodo / Figshare / Live arXiv / Local / Web:**
   - `ZN`: `"0912.2619"` `0`, `"TF19" AND "rank"` `0`, `"spanning trees" AND "forests" AND "incidence"` `0`.
   - `FS` (`item_type=12`): `0`/`0`.
   - Live `arXiv` synonym queries (`4/4`): `1306.0062v3`, `2609.01672v1`, `math/0507375v2` — all unrelated.
   - `novelty_grep.py` (`0` hits), `isitsolved_watch.py query "forest"` (`0` relevant hits).
   - `search_web` (`4` queries covering `TF19`/`JGD_Forest`, `Kocay`/`Dumas–Villard`/`Duran–Saunders–Wan`, `Gottlieb`/`Kantor`/`Wilson`/`Stanley`/`Björner`, `full row rank`/`n-2 edges`): only Thiéry's HDR and SuiteSparse `JGD_Forest/TF19` (`structural full rank: yes`).

## Disclosed Residuals (for Gate 3)

- `OA filter=cites:` daily IP `HTTP 429` (`0912.2619` has no DOI); `S2 search` `"forest tree incidence matrix rank Thiery"` hit `429` (retry).
- Check `HAL`/`theses.fr` or French phrasing (`"matrice d'incidence" "forêts" "arbres" "rang maximal"`) and verify `Dumas–Villard 2002` / `Duran–Saunders–Wan 2003` only address randomized Wiedemann rank computation (not a general proof of `Conjecture 1.4`).
- `Raoui` `zenodo.25218612` (`25218613` PDF) is already fully scanned (`24` pp., `0` proof of `Conj 1.4`).
