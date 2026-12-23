# Gate 2 Novelty Check — `targets/fy79-contrajunctive-complexity/`

- **Watcher:** `watch-2` (independent from author `scout-2` and Gate 1 `check-2`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T20:37:52Z`
- **Target:** Aviezri S. Fraenkel and Yaacov Yesha, *Complexity of problems in games, graphs and algebraic equations*, *Discrete Appl. Math.* 1(1–2):15–30 (1979, `doi:10.1016/0166-218x(79)90012-x`); restated open in Erik D. Demaine and Robert A. Hearn, *Playing Games with Algorithms: Algorithmic Combinatorial Game Theory*, `arXiv:cs/0106019v2` (2008-04-22, §4.3 `sanitized.tex` L756–759).
- **Verdict:** **PASS** (0 prior resolutions of `Contrajunctive` complexity beyond FY79 NP-hardness found; closed Gate 1 `GH 403` gap, checked **85/85** S2 citations of `FY79`, **231/231** S2 citations of `cs/0106019`, `OCv2 47/47+0`, `DC`, `ZN` incl. `25265305`, `HAL`, `HX`, `Palomar` [all `Fraenkel` & `annihilation`], `FS`, `GH`, `IIS` [IDs+surnames], `novelty_grep.py`, `arXiv`, siblings, and web/`WRS-P`).

## 1. Primary Source & Sibling Verification
- `tools/arxiv_fetch.py abs cs/0106019`: only `cs/0106019v1` and `cs/0106019v2` exist (no `v3`).
- Unpacked `tools/.arxiv_cache/eprint/cs_0106019.src` (`sanitized.tex`) and verified verbatim L756–759:
  - *"A different partizan version of Annihilation is \emph{Contrajunctive}, in which players can move both types of tokens, but each player can use only a certain subset of the edges. This game is NP-hard even for acyclic graphs \cite{Fraenkel-Yesha-1979} but otherwise its complexity seems open."*
- Sibling targets inspected (`TARGET.md` headers):
  - `targets/demaine-cs0106019-edge-blocking/` (`reported`): partizan 1-type `Edge Blocking` only (no collision annihilation).
  - `targets/fg87-annihilation-cyclic/` (`reported`): impartial `Annihilation`, `Hit`, `Remove` only (does not address partizan `Contrajunctive`).

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "cs/0106019" "0106019" "Fraenkel" "Yesha" "contrajunctive" "Contrajunctive" "0166-218x(79)90012-x" "FY79" --no-fail`:
  - `Yesha`, `contrajunctive`, `Contrajunctive`, `0166-218x(79)90012-x`, `FY79`: `{}`.
  - `cs/0106019` / `0106019`: only own sibling `IIS-C-3490` (`demaine-cs0106019-edge-blocking`).
  - `Fraenkel`: 2 unrelated (`Erdos494`, `IIS-O-5339` odd incongruent covering systems).
- `.venv/bin/python tools/novelty_grep.py "0106019" "Fraenkel" "Yesha" "contrajunctive" "90012-x" "FY79"`: 14 unrelated hits (PGP signatures, Fraenkel–Scheinerman–Ullman Go matching, ZF/CZF, Gordon–Fraenkel–Straus).

## 3. Citation Graphs (`S2` Full Pagination + `OCv2`)
- **Semantic Scholar `DOI:10.1016/0166-218x(79)90012-x` (`CorpusId: 45364270`):** `200`, **85/85** citations fetched (`next: None`) to `/tmp/fy79_g2_s2_fy79.json`:
  - Keyword-flagged titles (`contraj|annihil|blocking|pursuit|capture|remove|hit|exptime|pspace|partizan|partisan`):
    - `[34] 2008` `0802.3513` (*The Complexity of Node Blocking for Dags*).
    - `[49] 1995` Goldstein–Reingold (*The Complexity of Pursuit on a Graph*, `Capture`/`Node Blocking`).
    - `[56] 1987` Fraenkel–Goldschmidt (*PSPACE-hardness of some combinatorial games*, `Annihilation`/`Hit`/`Edge Blocking`).
    - `[61] 2026` `10.5281/zenodo.25265305` (*Uniform PSPACE-Completeness ... Two-Quadratic Quantified Equations*): fetched Zenodo API description directly — `2-QQBF` over finite fields/rings, unrelated.
    - `[65] 2022` *Theory of annihilation games. I.* (`CorpusId: 248343019`, reprint/index entry of classical FY82 impartial annihilation theory).
  - Also noted `[59] 2026` `10.2139/ssrn.7442320` (*Structural Inversion Dimension Theory*) — unrelated topic title (SSRN not fetched; disclosed below).
- **Semantic Scholar `ARXIV:cs/0106019` (`CorpusId: 13382434`):** `200`, **231/231** citations fetched across `off=0, 100, 200` (`next: None`):
  - Only 2 keyword hits across all 231 titles+contexts: `DH[137]` (`0802.3513`, Node Blocking for Dags) and `DH[203]` (2009 *Harnessing the unwieldy MEX function*). Recent 2026 hits (`2611.33127` NoGo, `2606.28931` / `2605.22747` Quoridor/Blockade, `2209.11698` Avoidance Games) are unrelated games.
- **OpenCitations v2:** `10.1016/0166-218x(79)90012-x` (`200`, `47` citations; top 12 newest `2018–2025` inspected alongside Gate 1's 47/47 CrossRef title filter); `10.48550/arXiv.cs/0106019` (`200`, `0`).

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`)
- **arXiv (`tools/arxiv_fetch.py query`):** `all:contrajunctive` → `0`; `all:"Fraenkel" AND all:"Yesha" AND (all:EXPTIME OR all:PSPACE OR all:contrajunctive)` → `0`.
- **DataCite (`api.datacite.org/dois`):** `200` on all 4 queries (`"contrajunctive"`, `"cs/0106019"`, `"Fraenkel" AND "Yesha" AND game`, `"annihilation" AND "EXPTIME" AND "Fraenkel"`) → all `total: 0`.
- **Zenodo (`zenodo.org/api/records`):** `200` on all 4 queries → all `total: 0` (`25265305` inspected directly above).
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on all 3 queries → all `numFound: 0`.
- **HexagonMath (`hexagonmath.org/api/v1/works?limit=15&q=...`):** `200`, `total: 0`, `next_cursor: null` on all 4 queries (`contrajunctive`, `0106019`, `Fraenkel Yesha`, `partizan annihilation`).
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200` — `contrajunctive`, `0106019`, `Yesha` (`0`); `Fraenkel` (`3/3`, ZF/Wulff/180-state TM); `annihilation` (`11/11`, group rings/ballistic annihilation/annihilation number/Catalan).
- **Figshare POST (`api.figshare.com/v2/articles/search`):** `200` — all 3 queries `n=0`.
- **GitHub (unquoted `search/issues` & `search/repositories`, closing Gate 1 `GH 403`):**
  - `issues?q=contrajunctive`: `200`, `2/2` (`CodingThrust/problem-reductions#580` `[Model] Annihilation` and `#590` `VERTEX COVER to ANNIHILATION` — both inspected via REST API, impartial DAG Annihilation only).
  - `issues?q=0106019`: `200`, `45` (top 6 unrelated PR/ID hits).
  - `issues?q=Fraenkel+Yesha`: `200`, `8` (top 6 inspected: `atlas-lean#3154/#2312/#2259`, `CodingThrust#580/#590/#859`).
  - `repositories?q=contrajunctive`: `200`, `0`; `repositories?q=0106019`: `200`, `1` unrelated student lab repo.
- **Web & World Research State (`WRS-P`, `#1486`):** 5 `search_web` queries covering `"contrajunctive"` + `game`/`Fraenkel`/`Yesha`/`EXPTIME`/`PSPACE`/`NP-hard`, `"partizan annihilation"`, `"WRS-P"`, and `"Structural Inversion Dimension Theory" 7442320` — `0` prior resolutions of `Contrajunctive` complexity.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex (`api.openalex.org/works`):** shared IP daily budget exhausted (`HTTP 429`, resets `~2026-12-23T04:40Z`).
2. **DBLP:** Anubis PoW; not bypassed.
3. **Uninspected tail / external paywalls:** `10.2139/ssrn.7442320` (2026 SSRN, title unrelated, not fetched), `GH` `0106019` hits 7–45 and `Fraenkel+Yesha` hits 7–8, paywalled VoRs (`FY79`, `FG87`, `GR95`, `JCTA 2010`), and note non-claim in `TARGET.md` L38 (variations with both per-type and per-player edge restrictions are outside scope).
