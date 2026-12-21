# Gate 2 Novelty Check — `stewart-1208.2432-pirates-cubic-3conn` (`watch-1`)

- **Timestamp (UTC):** `2026-12-21T05:21:23Z`
- **Watcher:** `watch-1` (independent of author `scout-1` and `check-3`)
- **Target:** Fraser Stewart, *"Pirates and Treasure"*, `arXiv:1208.2432v2` [`math.CO`; `cs.DM`] (`v1` 2012-08-12, `v2` 2012-09-24), *Integers* 13 (2013), Paper G3 (`doi:10.5281/zenodo.10409057`), De Gruyter reprint `doi:10.1515/9783110298161.286` — **Conjecture 10** (`pirates_treasure.tex` L363–365): *"Pirates and Treasure is NP-hard if $G$ is either cubic, or 3-connected."*
- **Verdict:** **`PASS`** (no prior resolution of Conjecture 10 found; ABBS 2017 full-text PDF explicitly inspected and ruled out).

## 1. Primary Source & Full-Text VoR Checks

- **`arXiv:1208.2432v2` metadata (`tools/.arxiv_cache/abs/1208.2432.html` + live `arxiv_fetch.py query`):** `Comments:` empty, `journal_ref:` empty, `doi:` empty; latest version is still `v2` (2012-09-24).
- **Stewart (2013), *Integers* 13, Paper G3 (`ng3.pdf`, 18 pp., downloaded via Zenodo API `10.5281/zenodo.10409057`, PDFKit-extracted to `/tmp/stewart2013.txt`, `30,341` chars):** L275 matches verbatim: `Conjecture 10. Pirates and Treasure is NP-hard if G is either cubic, or 3-connected.` Preceding sentence (L271–274) and `Conjecture 11` (L278, PSpace-completeness) match `TARGET.md`.
- **Árendás–Blázsik–Bodor–Szabó (2017), *"On the Complexity and Topology of Scoring Games: of Pirates and Treasure"*, *Integers* 17, Paper G3 (`rg3.pdf`, 17 pp., downloaded via Zenodo API `10.5281/zenodo.10657417`, `doi:10.5281/zenodo.10657416`, PDFKit-extracted to `/tmp/abbs2017_clean.txt`, `39,098` chars):**
  - Full-text regex scan (`cubic|3-conn|three-conn|regular|degree|planar|bipartite|conjecture|open problem|...`) + full read of construction (L135–260) and ending/questions (L735–789): **0 hits on cubic, 3-connected, 2-connected, or Conjecture 10.**
  - Theorem 2.2 (Problem 2.3, weights in $\mathbb{Z}_0^+$) reduces QBF to a graph $G = G_1 \cup G_2 \cup H_1 \cup H_2$ joined by weight-`0` paths $SC_{i,l}$ of length $N$, with vertices $V_0, V'_0$ of unbounded degree $k+1$ and degree-1 endpoints on $Q_i, Q'_i$ and degree-2 path vertices — **neither cubic nor 3-connected nor strictly positive-weighted.**
  - Section 3 studies only topology/convexity of winning-weight regions and ends with Questions 3.1–3.2 (number of connectivity components of $R_G$ vs $\deg(R)$, connectedness of $R_G \cup T_G$).
- **Stewart (2013), `arXiv:1303.4275` (*Tame and Wild Scoring Play Games*):** fetched `abs` + extracted `.tex` (`Tame_Wild.tex`) — cites `1208.2432` only for rules of *Pirates and Treasure* (`L206–209`, `\bibitem{fs3}` L1061); `0` hits on cubic/3-connected/Conjecture 10.
- **Stewart (2012), `arXiv:1202.4652` (*Scoring Play Combinatorial Games* PhD thesis):** `abs` checked — covers general scoring-play operators and impartial octal games (not *Pirates and Treasure* graph classes).

## 2. Citation & Multi-Source Sweeps

- **OpenAlex (live `filter=cites:` `HTTP 200`):**
  - `W1887422229` (maps `arXiv:1208.2432`, `zenodo.10409057`, and `10.1515/9783110298161.286`): `cited_by_count=2`, `filter=cites:W1887422229` returned **`2/2`**:
    1. `W1919546796` (`arXiv:1303.4275`, checked in full `.tex` above).
    2. `W3013906916` (ABBS 2017, `zenodo.10657416`, checked in full PDF above).
  - `W3013906916`: `cited_by_count=1`, `filter=cites:W3013906916` returned `total=0` (note: OA search `"Pirates and Treasure" graph` also surfaced `W3120277083`, Zoltán L. Blázsik's 2019/2020 ELTE PhD thesis *"Graphs and finite geometries"*, `10.15476/elte.2019.110`; see residuals).
  - OA keyword searches: `"Pirates and Treasure" "Conjecture 10"` (`1` hit: `W1887422229`), `"1208.2432"` (`1` hit: `W1919546796`), `"Pirates and Treasure" PSPACE` (`4` hits, all unrelated except `W1887422229`), `"scoring play" "cubic" game` (`19` hits, only `W1887422229` + unrelated `W4310432412`), `"two-player" "unvisited" "treasure" graph` (`10` hits, only `W1887422229` + `W4407601246` graph exploration games).
- **OpenCitations v2 (`HTTP 200`):** `0` citers each for `doi:10.5281/zenodo.10409057`, `doi:10.5281/zenodo.10657416`, `doi:10.1515/9783110298161.286`, and `doi:10.48550/arXiv.1208.2432`.
- **CrossRef (`HTTP 200` single DOI):** `10.1515/9783110298161.286` `is-referenced-by-count: 0`.
- **arXiv API (`tools/arxiv_fetch.py query`):** `all:"Pirates and Treasure"` (`1`: `1208.2432v2`), `all:"Pirates" AND all:"NP-hard" AND all:"graph"` (`1`: `1208.2432v2`), `all:"Fraser Stewart" AND all:pirates` (`1`: `1208.2432v2`), `all:"scoring game" AND (all:cubic OR all:3-connected OR all:three-connected)` (`0`), `all:"scoring games" AND all:"NP-hard"` (`0`), `all:"Scoring Play" AND (all:cubic OR all:3-connected)` (`0`), `all:"competitive" AND all:"Hamiltonian" AND all:"cubic" AND all:"scoring"` (`0`).
- **Zenodo (`HTTP 200`):** `2` hits (`10409057` Stewart 2013; `10657417` ABBS 2017 — both read in full PDF).
- **Figshare (`HTTP 200`):** `5` hits, all non-math/unrelated.
- **HexagonMath (`HTTP 200`):** `0` hits (`total: 0`).
- **GitHub Issues (`api.github.com/search/issues`, `HTTP 200`):** `136` hits for `"Pirates and Treasure" OR "1208.2432"`, top hits all Disney/games/unrelated (not filtered exhaustively beyond top 5 — disclosed below).
- **Local sweeps:** `tools/novelty_grep.py` (`0` relevant hits; all `cubic`/`3-connected` hits unrelated), `tools/isitsolved_watch.py query` (`"Pirates and Treasure"` → `{}`, `"1208.2432"` → `{}`).
- **Web searches (`search_web`):** 8 queries (7 succeeded, 1 empty-summary error) — (`"On the Complexity and Topology of Scoring Games" "Pirates and Treasure" "Integers" 2017 pdf`, `"Pirates and Treasure" scoring game "NP-hard" ...`, `"math.colgate.edu/~integers" ...`, `"Scoring Games" "Pirates and Treasure" site:arxiv.org ...`, `"blazsik" "Graphs and finite geometries" ...`, `"Pirates and Treasure" "Conjecture 10" ...`, `"Scoring Play Combinatorial Games" "Fraser Stewart" ...`, `"two-player" "treasure" "cubic" ...`) — 0 resolutions found; errored query was `"Pirates and Treasure" "Fraser Stewart" OR "Integers" "G3" "cubic" OR "3-connected"`.

## 3. Disclosed Residuals & Uncovered Sources (for Gate 3)

- **Semantic Scholar:** `HTTP 429` on all attempts (`ARXIV:1208.2432` and title searches) — retry at Gate 3.
- **CrossRef keyword search:** `HTTP 429` (single-DOI lookup for `10.1515/9783110298161.286` returned `200`, `0` refs).
- **Zoltán L. Blázsik PhD thesis (`W3120277083`, `doi:10.15476/elte.2019.110`):** `edit.elte.hu` PDF returned `HTTP 404`; `search_web` summary confirms thesis covers spectral graph theory, partition dimension, finite projective planes/spaces, upper chromatic numbers, and expanders (not *Pirates and Treasure* proofs).
- **Paywalled / abstract-less hits:** `W4310432412` (*Incidence, a scoring positional game on graphs*, `10.1016/j.disc.2023.113570` — positional game, distinct), `W4407601246` (*The Complexity of Graph Exploration Games*, `10.1007/978-3-031-82697-9_2` — graph exploration, distinct), Stewart's *Games of No Chance 5* chapter (*"Scoring Play Combinatorial Games"*, cited in ABBS 2017 `[11]`, snippet shows Conjecture 10 restated verbatim — full chapter not read).
- **GitHub issue search:** top 5 of 136 generic `"Pirates and Treasure"` hits inspected; recommend targeted `repo:` search on math-conjecture trackers (`truth-mines`, `solved-conjectures`, `trureturing`) at Gate 3 if desired.
- **Note on `math.colgate.edu/~integers/`:** direct `r3g.pdf` / `n3g.pdf` URLs returned `404` (both official *Integers* PDFs were instead obtained cleanly from Zenodo records `10657417` / `10409057`).
- **One `search_web` query** failed with empty summary (covered by the remaining 7 `search_web` queries).
- **OEIS / non-English / unpublished theses / `dblp`:** not queried (pure graph-game complexity target; no integer sequence in statement).
