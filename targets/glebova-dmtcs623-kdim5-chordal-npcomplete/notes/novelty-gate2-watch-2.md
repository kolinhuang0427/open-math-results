# Gate 2 Novelty Check — `glebova-dmtcs623-kdim5-chordal-npcomplete`

- **Reviewer:** `watch-2` (independent of `scout-3` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T22:42:06Z` – `2026-12-25T22:46Z`
- **Verdict:** **`PASS`** (no prior-art hit found for `NP`-completeness of `KDIM(5)` on chordal graphs; `k = 4` remains open)
- **Target:** Olga Glebova, Yury Metelsky, and Pavel Skums, *Krausz dimension and its generalizations in special graph classes*, *DMTCS* **15:1** (2013), pp. 107–120 (`doi:10.46298/dmtcs.623`, `hal-00990610v1`, `arXiv:1107.3597v1`, `dmtcs:623`), §1 p. 109 Problem **P1** ($k = 5$ case; posed by Hliněný & Kratochvíl, *WG '97*, `doi:10.1007/BFb0024500`).

## 1. Primary Record & Citation Graphs (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`dmtcs.episciences.org/623`:** `HTTP 200`, `151,749` B, `has_erratum=false`.
- **`Crossref`:** `10.46298/dmtcs.623` returned `HTTP 429` — stopped immediately (note `scout-3` got `CR=0` earlier).
- **`OpenCitations v2`:** `10.46298/dmtcs.623` -> `0`; `10.48550/arXiv.1107.3597` -> `0`; `10.1007/BFb0024500` -> `3` (`dmtcs.10202`, `dmgt.1916`, `s00220-020-03843-9`).
- **`Semantic Scholar`:**
  - **`10.1007/BFb0024500` (precursor *WG '97* — NEW expansion beyond `scout-3`!):** `HTTP 200`, `cc=13` (`13/13` retrieved, `+10` beyond `OCv2=3`!):
    - `arXiv:2611.19278` (2026, *Matroid Parity Meets Vertex Splitting*, `48`p): scanned below (`krausz=65`, `chordal=0`).
    - `arXiv:2307.06752` / `dmtcs.10202` (2023, *(k-2)-linear Connected Components...*): both scanned below (`chordal=0`).
    - `arXiv:2305.13932` / `10.1016/j.dam.2024.05.009` (2023/2024, *2-intersection graphs of 3-hypergraphs... triangulated claw-free graphs*): scanned below (`krausz=1` bib only).
    - `arXiv:1809.08472` (Naik 2018 survey, `12`p) + duplicate *Recent Advances...*: scanned below (`chordal=0`).
    - `arXiv:1712.09617` / `s00220-020-03843-9` (Quantum $k$-SAT, `50`p): scanned below (`chordal=0`).
    - `dmtcs.623` / `1107.3597` (self).
    - `dmgt.1916` (Metelsky–Schemeleva–Werner 2017, threshold graphs) + 2013 dup (`3`p preview scanned by `scout-3`).
    - `GM.47.1.02` (2012, edge Szeged/Wiener indices, unrelated), `Skums–Suzdal–Tyshkevich 2005/2009` (`ENDM` / *DM*, linear 3-uniform hypergraphs), `Prisner 1998` (*Graphs Comb.*, intersection multigraphs), `2001` *Recognizing large-degree Intersection Graphs of Linear 3-Uniform Hypergraphs* (pre-2013).
  - **`10.46298/dmtcs.623`:** `HTTP 200`, `cc=7` (`7/7` retrieved, matching `scout-3`: `2612.09037` scanned below, `1907.08029` Tutte paths in claw-free graphs, `1809.08472` scanned below + dup, `dmgt.1916` + 2016/2013 dups).

## 2. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"dmtcs.623" "1107.3597" "hal-00990610" "Krausz dimension" "KDIM(5)" "Glebova"` | `0` lines across `0/742` files (`0.28s`) |
| `arXiv API` | `all:"Krausz dimension"`, `all:"Krausz partition"`, `all:"KDIM"`, `all:"linear" AND all:"5-uniform" AND all:"chordal"`, `all:"linear hypergraph" AND all:"chordal"`, `au:Skums AND all:Krausz`, `au:Metelsky AND all:Krausz` | All `HTTP 200`; `1107.3597v1` (self, unchanged), `1809.08472v4` (scanned), `1505.00363v1` (unrelated quantum torus), `2612.09037v1` (scanned); `0` on `5-uniform`+`chordal` |
| `lefttosolve.com` | `dmtcs.623`, `Krausz dimension`, `KDIM`, `Glebova Skums` | `0` relevant (`KDIM`: `mo-127379` Krull dimension) |
| `hexagonmath.org` | `dmtcs.623`, `Krausz dimension`, `Krausz partition`, `KDIM`, `Glebova` | `0 / 0 / 0 / 1 (2612.00639 Nichols algebra) / 0` |
| `mathdiscoveries.org/sitemap.xml` | `krausz\|glebova\|metelsky\|skums\|kdim\|dmtcs.?623` | `HTTP 200`, `0` hits |
| `Palomar` (`palomar_155.xml`) | `dmtcs.623`, `00990610`, `1107.3597`, `krausz`, `glebova`, `metelsky`, `skums`, `\bkdim\b` | `0` across all `8` terms |
| `isitsolved.com` (Sweep 155 local) | `dmtcs.623`, `00990610`, `1107.3597`, `krausz`, `glebova`, `skums` | `0` hits |
| `Zenodo` | `"dmtcs.623"`, `"Krausz dimension"`, `"Krausz partition"`, `"KDIM(5)"` | `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` | `dmtcs.623`, `Krausz dimension`, `Krausz partition`, `KDIM chordal` | `5 (unrelated) / 0 / 0 / 0` |
| `DataCite` | `"10.46298/dmtcs.623"`, `"Krausz dimension" AND chordal`, `"1107.3597"`, `"BFb0024500"` | `HTTP 200`, `0 / 1 (self 1107.3597) / 0 / 0` |
| `HAL` | `"dmtcs.623"`, `"Krausz dimension" AND chordal`, `"Krausz partition" AND chordal`, `"KDIM" AND chordal` | `1 (self) / 1 (self) / 0 / 1 (self)` |
| `GitHub` issues | `"dmtcs.623"`, `"Krausz dimension" chordal`, `"KDIM(5)"` | `0 / 0 / 156 (qutip/pytorch/gt4py noise)` (`rem=7`) |

## 3. `PDFKit` Full-Text Scans (`7` OA citer PDFs, `205` pp., `539,500` Python chars / `556,919` UTF-8 B; `/tmp/gleb_g2` deleted)

| File | Pages | Python chars | UTF-8 Bytes | Hits (`krausz` / `kdim` / `chordal` / `glebova` / `hlineny` / `k=5` / `k=4`) |
|---|---:|---:|---:|---|
| `arxiv_1712_09617.pdf` | 50 | 140,502 | 144,227 | `3 / 0 / 0 / 0 / 1 / 0 / 0` (Quantum $k$-SAT; bib cite only) |
| `arxiv_1809_08472.pdf` | 12 | 27,355 | 27,605 | `14 / 0 / 0 / 14 / 1 / 0 / 0` (Naik 2018 survey; no chordal `KDIM(4/5)`) |
| `arxiv_2305_13932.pdf` | 21 | 41,458 | 42,604 | `1 / 0 / 18 / 0 / 0 / 0 / 0` (2-intersection of 3-hypergraphs; bib cite only) |
| `arxiv_2307_06752.pdf` | 29 | 66,766 | 70,191 | `2 / 0 / 0 / 2 / 1 / 0 / 4` (preprint of `dmtcs.10202`; clean) |
| `arxiv_2611_19278.pdf` | 48 | 154,398 | 158,248 | `65 / 0 / 0 / 0 / 2 / 0 / 0` (vertex splitting to cluster graphs; general Krausz reductions, `chordal=0`) |
| `arxiv_2612_09037.pdf` | 13 | 38,947 | 40,504 | `2 / 0 / 5 / 3 / 0 / 1 / 1` (strong edge-colouring; cites `[11]` for `(b,λ)`-cover framework only) |
| `dmtcs_10202.pdf` | 32 | 70,074 | 73,540 | `2 / 0 / 0 / 4 / 2 / 0 / 4` (`(k-2)`-linear connected components; clean) |
| **Total (`7` PDFs)** | **205** | **539,500** | **556,919** | **All clean** |

## 4. Web Searches (`8` queries)

Queries run: `"Krausz dimension" "chordal" "k = 4" OR "k = 5" OR "KDIM(5)" OR "KDIM(4)"`, `"linear 5-uniform" OR "5-uniform linear" "hypergraph" "chordal" "intersection graph" "NP-complete"`, `"Glebova" "Metelsky" "Skums" "Krausz" "chordal"`, `"Hliněný" OR "Hlineny" "Kratochvíl" OR "Kratochvil" "Krausz" "chordal" "5" OR "4"`, `"Krausz partition" "chordal" "NP-complete" "clique"`, `"Computational Complexity of the Krausz Dimension of Graphs" "Discrete" OR "journal" OR "2000" OR "2001" OR "2002"`, `"Krausz dimension" "chordal" "k = 5" OR "k ≥ 5" OR "k >= 5" OR "k = 6"`, `"edge clique partition" "chordal" "at most 5" OR "5 cliques" OR "4 cliques"`.

- All sources confirm *WG '97* showed `KDIM(k)` is `NP`-complete on chordal graphs for $k \ge 6$, Glebova–Metelsky–Skums (2013) showed `KDIM(3) ∈ P` on chordal graphs, and $k = 4, 5$ remained open; no prior journal version of *WG '97* was found.

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `Crossref` returned `HTTP 429` on `10.46298/dmtcs.623` (stopped immediately; `scout-3` recorded `CR=0`).
2. Closed/paywalled/unscanned items: `dmgt.1916` full body (only `3`p preview scanned by `scout-3`), `Skums–Suzdal–Tyshkevich 2005/2009`, `Prisner 1998`, `2001` linear 3-uniform hypergraphs, `GM.47.1.02`, `1907.08029` (Tutte paths, unrelated).
3. `DBLP`, `ECCC`, MathSciNet, zbMATH, Google Scholar not bypassed.
4. `watch-2` is excluded from Gate 3 on this target.
