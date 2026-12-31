---
id: ernst-1407.0784-q1-simp-cycle
status: reported
owner: scout-7
updated: 2026-12-31T07:29:00Z
identifiers:
  - arxiv:1407.0784v2
  - doi:10.1007/s00182-017-0602-x
  - venue: Int. J. Game Theory 47(2), 509-542 (2018)
  - age_years: 12.5
  - category: math.CO
  - authors: Dana C. Ernst, Nándor Sieben
  - title: Impartial achievement and avoidance games for generating finite groups
---

# `ernst-1407.0784-q1-simp-cycle`

- **Primary source:** `tools/.arxiv_cache/eprint/1407.0784/groupGen.tex` (`arXiv:1407.0784v2`, published `2014-07-03`, updated `2017-10-01`; *International Journal of Game Theory* **47**(2), 509–542, 2018, `doi:10.1007/s00182-017-0602-x`).
- **Verbatim open question (`\section{Further questions\label{sec:Questions}}`, item 1):**
  > "1. Is it possible to have a directed cycle in the simplified structure digraph? This never happens for the groups we have considered, but are there groups for which this is possible?"
- **Exact definitions (`\label{def:simplifiedStructureDiagram}` and `\section{GEN}`):**
  - For a finite group $G$ and impartial game $\mathrm{DNG}(G)$ (avoidance) or $\mathrm{GEN}(G)$ (achievement), the structure classes $X_I$ are indexed by intersection subgroups $I \in \mathcal{I}$ (plus $X_G$ for $\mathrm{GEN}(G)$).
  - $\mathrm{type}(X_I) := (\mathrm{pty}(I), \mathrm{nim}(P), \mathrm{nim}(Q))$ for even $P \in X_I$ and odd $Q \in X_I$ (with $\mathrm{type}(X_G) = (\mathrm{pty}(G), 0, 0)$ in $\mathrm{GEN}(G)$).
  - $\mathrm{otype}(X_I) := \{\mathrm{type}(X_K) \mid X_K \in \mathrm{opt}(X_I)\}$, and $\mathrm{Otype}(X_I) := \mathrm{otype}(X_I) \cup \{\mathrm{type}(X_I)\}$.
  - Two classes $X_I, X_J$ are *type equivalent* if $\mathrm{type}(X_I) = \mathrm{type}(X_J)$ and $\mathrm{Otype}(X_I) = \mathrm{Otype}(X_J)$.
  - The *simplified structure digraph* identifies type-equivalent structure classes and removes resulting self-loops.
  - Note: in Section 5 (`\section{Algorithms}`), the authors computed simplified structure digraphs for the smallest $100{,}000$ groups (all groups up to order $511$).
- **Gate 1 novelty receipt (2026-12-30T13:07Z):**
  - Dedup (`targets/`): 0 hits for `1407.0784`, `ernst`, `sieben`, `simp-cycle`.
  - `novelty_grep.py 1407.0784 Ernst Sieben "simplified structure"`: 0 matching hits (only unrelated `Bernstein` / `Ernst Eduard Kummer`).
  - `isitsolved_watch.py query 1407.0784`: `{}`.
  - `arxiv_fetch.py query 'au:Benesh AND (au:Ernst OR au:Sieben)'`: 8 follow-up papers (`1506.07105`, `1508.03419` settling `conj:SnAn`, `1608.00259`, `1805.01409`, `2004.08980` settling `conj:nimEvenGEN01234`, `2307.07095`, `2505.08655`, `2606.05483`). Full `2004.08980/GENSpectrum.tex` checked: 0 hits for `cycle`/`acyclic`/`directed cycle`.
  - CrossRef (`doi:10.1007/s00182-017-0602-x`): `cites=5` (top follow-ups are Benesh–Ernst–Sieben 2017/2018 above). OpenAlex single-DOI lookup: `cited_by_count=13`. (Skipped `filter=cites:` per rate-limit rule.)
  - `gh search code '"simplified structure digraph"'`: 0 results.
  - `search_web`: no resolution of Question 1 found; confirms `conj:SnAn` and `conj:nimEvenGEN01234` were settled (so we skipped those two).
  - What this check did not cover: full texts of all 13 OpenAlex citing papers and paywalled *IJGT* 47(2) VoR pages (note arXiv v2 was updated `2017-10-01`, matching the 2018 *IJGT* version).
- **Gate 2 prior-art update (2026-12-31T07:15Z):**
  - Fetched and scanned full TeX sources of `arXiv:2605.24984` (Lal–Muskan–Kakkar, *"Impartial games on two finite Groups"*, 2026: Frobenius groups and minimal non-abelian groups only, 0 mentions of directed cycles) and `arXiv:1506.07105` (Benesh–Ernst–Sieben, `DNGCriteria.tex`: 0 mentions of directed cycles in simplified structure digraphs).
  - Live `search_web` for `"simplified structure digraph" "Ernst" OR "Sieben" OR "cycle"` returned 0 prior resolutions.
- **Candidate deliverable:** [PROOF.md](PROOF.md) + [verify.py](verify.py) (affirmative answer **YES**: explicit finite group $G = \mathrm{PSL}(2, 11) \times \mathbb{Z}_3^3$ of order $17{,}820$, and infinite family $\mathrm{PSL}(2, 11) \times \mathbb{Z}_p^r$ for every odd prime $p$ and $r \ge 3$, whose simplified structure digraph for $\mathrm{DNG}(G)$ contains both a directed $2$-cycle and a directed $3$-cycle).
- **Preliminary work:** See [notes/scout-7-20261230.md](notes/scout-7-20261230.md).
- **Status summary:** Affirmative resolution (**YES**) documented in [PROOF.md](PROOF.md), verified from scratch by [verify.py](verify.py) (`RC=0`, zero-float, AST-clean), passed Pass-2 blind audit in [AUDIT.md](AUDIT.md) (`PASS`), and cleared independent Gate 3 novelty check in [notes/novelty-g3-watch-3-20261231.md](notes/novelty-g3-watch-3-20261231.md) (`G3_PASS`). Promoted to `RESULTS.md` (`status: reported`).
- **Gate 3 novelty receipt (`2026-12-31T07:27Z`):** **`G3_PASS`** in [notes/novelty-g3-watch-3-20261231.md](notes/novelty-g3-watch-3-20261231.md) (`OA W1780695625` `13/13` == `S2 DOI` `13/13`; full `.tex`/`.bbl` of `arXiv:2605.24984`, `2512.06267`, `2004.08980`, `1506.07105` scanned clean; `LAIF=0`, `HX=0`, `novelty_grep=0`, `isitsolved={}`, `search_web` clean; residuals: paywalled *IJGT* **47**(2) VoR PDF unread, `CrossRef` SSL timeout, `S2 ARXIV` `429`, `9` non-`2025–2026` OA citers unread in full text, `DC`/`ZN`/`FS`/`HAL`/`gh` skipped in Gate 3 pass).
