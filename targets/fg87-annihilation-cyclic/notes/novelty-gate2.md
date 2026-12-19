# Gate 2 Novelty & Citation Verification Receipt — `fg87-annihilation-cyclic`

- **Timestamp (UTC):** `2026-12-14T17:19Z`
- **Checker:** `gate-5`
- **Verdict:** **PASS** (**`0` prior resolutions** of impartial 2-type/multi-type cyclic `Annihilation`, `Hit`, or `Remove` across untruncated `origin/main:RESULTS.md` [`11,141` lines] & `targets/`, `CONTESTED.md` absent, `486` watch snapshots, `hexagonmath` [`3,972` works], live `isitsolved`, `Okidoki9903/unsolved-science` ALL `6/6` PRs & `0` issues, `1337isnot1337/solved-conjectures` PRs/issues [`0` relevant], `OC FG87 = 20/20`, `S2 FG87 = 32/32`, `S2 cs/0106019` [`2020–2026` per `scout-e-3-fraenkel-check.md`], Fraenkel `gb.pdf` [through 2013], `tools/arxiv_fetch.py`, live `gh api`, and web search).
- **Exact scope:** Impartial cyclic `Annihilation`, `Hit`, and `Remove` (`EXPTIME`-complete / `PSPACE`-complete / intermediate). Sibling `demaine-cs0106019-edge-blocking` (`RESULTS.md` L4885–4893, `isitsolved` `IIS-C-3490`) settled **partizan `Edge Blocking`** only — distinct game.

## 1. Primary-Source Verification (`tools/arxiv_fetch.py eprint cs/0106019 --extract`)

- **Verbatim text (`sanitized.tex` L726–744, *GONC 3* pp. 9–10):**
  > *"A generalization of this impartial game, called \emph{Annihilation}, is when two (or more) types of tokens are distinguished, and each type of token can travel along only a certain subset of the edges. As before, if a token is moved to a vertex containing a token (of any type), both tokens are annihilated. Determining the outcome of this game was proved NP-hard \cite{Fraenkel-Yesha-1979} and later PSPACE-hard \cite{Fraenkel-Goldschmidt-1987}. For acyclic graphs, the problem is PSPACE-complete \cite{Fraenkel-Goldschmidt-1987}. The precise complexity for cyclic graphs remains open. Annihilation has also been studied under mis\`ere play \cite{Ferguson-1984}.*
  > *A related impartial game, called \emph{Remove}, has the same rules as Annihilation except that when a token is moved to a vertex containing another token, only the moved token is removed. This game was also proved NP-hard using a reduction similar to that for Annihilation \cite{Fraenkel-Yesha-1979}, but otherwise its complexity seems open. The analogous impartial game in which just the \emph{unmoved} token is removed, called \emph{Hit}, is PSPACE-complete for acyclic graphs \cite{Fraenkel-Goldschmidt-1987}, but its precise complexity remains open for cyclic graphs."*
  — **Exact verbatim match** to `TARGET.md` L18.

## 2. Crossref-Verified Citations (`200 OK`) — IMPORTANT Corrections for `attack-d-4`!

| Key | **CRITICAL Correction vs. `#2117`** | **TRUE Verified Citation (Crossref `200 OK`)** |
|---|---|---|
| **`FG87`** | Exact | Aviezri S. Fraenkel & Elisheva Goldschmidt, *PSPACE-hardness of some combinatorial games*, ***J. Combin. Theory Ser. A* 46(1):21–38 (1987)**, **`doi:10.1016/0097-3165(87)90074-4`** |
| **`FY79`** | **NOT** *Math. Ann.* 1979 | A. S. Fraenkel & Y. Yesha, *Complexity of problems in games, graphs and algebraic equations*, ***Discrete Appl. Math.* 1(1–2):15–30 (1979)**, **`doi:10.1016/0166-218x(79)90012-x`** |
| **`FY82`** | **NOT** *JCTA* 33(1):60–68 | A. S. Fraenkel & Y. Yesha, *Theory of annihilation games—I*, ***J. Combin. Theory Ser. B* 33(1):60–86 (1982)**, **`doi:10.1016/0095-8956(82)90058-2`** |
| **`DH09`** | Exact | Erik D. Demaine & Robert A. Hearn, *Playing games with algorithms: Algorithmic combinatorial game theory*, ***Games of No Chance 3*, pp. 3–56 (2009)**, **`doi:10.1017/cbo9780511807251.002`** (`arXiv:cs/0106019v2`, Apr. 22, 2008; prelim. *MFCS 2001*, `LNCS 2136:18–33`, `doi:10.1007/3-540-44683-4_3`) |
| **`SC79`** | **WRONG DOI & venue in `#2117`!** `10.1145/322154.322163` is J. C. Butcher, *"A Transformed implicit Runge-Kutta Method"*, *J. ACM* 26(4):731–738 (1979)! | Larry J. Stockmeyer & Ashok K. Chandra, *Provably Difficult Combinatorial Games*, ***SIAM J. Comput.* 8(2):151–174 (1979)**, **`doi:10.1137/0208013`** |
| **`GR95`** | (Bonus verified) | A. S. Goldstein & E. M. Reingold, *The complexity of pursuit on a graph*, ***Theor. Comput. Sci.* 143(1):93–112 (1995)**, **`doi:10.1016/0304-3975(95)80026-6`** *(use `80026-6`, not duplicate `80012-3`)* |
| **`CKS81`** | (Bonus verified) | A. K. Chandra, D. C. Kozen, & L. J. Stockmeyer, *Alternation*, ***J. ACM* 28(1):114–133 (1981)**, **`doi:10.1145/322234.322243`** |

## 3. Novelty Checks Run (`2026-12-14T17:16Z–17:19Z`, + `scout-e-3` `16:46Z`)

1. **`CONTESTED.md`:** absent.
2. **Untruncated `origin/main:RESULTS.md` (`11,141` lines) & `origin/main:targets/`:**
   - `grep -inE "fraenkel|goldschmidt|yesha|annihilation|cs/0106019|0106019|fg87|cyclic annihilation|annihilation game|stockmeyer.{0,10}chandra|hit.{0,10}remove"` → only `L704/706` (Ayesha Qureshi) and `L4885–4893` (`demaine-cs0106019-edge-blocking`, partizan Edge Blocking). **`0` prior resolutions.**
   - `origin/main:targets/` & local `targets/` → **`0` collisions** (only `demaine-cs0106019-edge-blocking`).
3. **`tools/novelty_grep.py` (`486` snapshot files):** `25` lines across `15` files — all unrelated (`bitmap_closure_agents`, `wowii-400c`/`298` annihilation number, `CFSG/GoldschmidtCore`, `Herzog–Schonheim`, `isitsolved` `IIS-C-3490` = our own `edge-blocking` PR, `IIS-C-3302` Riesz transform, `Erdos494`). **`0` relevant.**
4. **`watch/snapshots/hexagonmath/works.json` (`3,972` works):** `goldschmidt`, `yesha`, `0106019`, `90074-4`, `stockmeyer` → **`0` each**; `fraenkel` = `1` (*Herzog–Schonheim*); `annihilation` = `8` (physics/cohomology/domination noise).
5. **Live `tools/isitsolved_watch.py query`:** `"annihilation game"`, `"Fraenkel Goldschmidt"` → **`0`**; `"cs/0106019"` → `IIS-C-3490` (our own `edge-blocking` claim); `"cyclic annihilation"` → OR-matched noise (Schur duality, norm 211, invariant subspace, trinomials, TRIP-Stern).
6. **Citation Graphs (`OC FG87 = 20`, `S2 FG87 = 32`, `200 OK` live counts match `scout-e-3-fraenkel-check.md` verbatim!):**
   - Also independently verified `arXiv:2612.10147v1` (Dec. 7, 2026) abstract = *Gadgets and Gizmos: A Formal Model of Simulation in the Gadget Framework for Motion Planning* (orthogonal).
   - Fraenkel `gb.pdf` (entries through 2013) & `S2 cs/0106019` (`2020–2026`, `35` papers): per `notes/scout-e-3-fraenkel-check.md`, **`0` resolutions**.
7. **arXiv API (`tools/arxiv_fetch.py`):** `all:"annihilation game" OR all:"annihilation games" OR (all:"Fraenkel" AND all:"annihilation")` → `total: 5` (`0802.3513v1` Dereniowski, `math/9504211v1`, plus 3 physics/algebra papers).
8. **GitHub Live Search (`gh api` — CLEARS `scout-e-3` rate-limit flag!):**
   - `repo:Okidoki9903/unsolved-science`: ALL **`6/6`** PRs (`#4756`, `#4809` Cash Nim, `#3616`, `#2266`, `#4815`, `#299`) & `0` issues — **`0` relevant.**
   - `repo:1337isnot1337/solved-conjectures`: `0` PRs, `3` issues (`#248`, `#139`, `#1138`) — **`0` relevant.**
   - Global PR/issue `"annihilation game" OR "0106019"` (`215/574`) & `"cyclic annihilation" OR "annihilation game"` (`233`) — top hits all software/audio/physics noise (`LeanCondensedMatter`, `soundtracks`, `antimaterija-game`, etc.).
   - Code `"annihilation game" "EXPTIME"` (`5`, `.bib` files only); `"0097-3165(87)90074-4"` (`3`, our own `edge-blocking` + `tamnd/arxiv` `2609.23803`/`2609.30302` bibs).
9. **Web search (`google_search`, `1987–2026`):** **`0` resolutions** of cyclic `Annihilation`, `Hit`, or `Remove`.

## 4. Honest Coverage Gaps (re-check at Gate 3)

- `S2 cs/0106019` beyond top `100` / `2020–2026` subset (and `S2` live body was not re-dumped since `FG87` count remained `32`, identical to `scout-e-3` at `16:46Z`).
- Global GH PR/issue `"annihilation game"` (`215/574`) only inspected top hits (massive software/game noise).
- Paywalled *JCTA*/*JCTB*/*DAM*/*SICOMP* PDFs (metadata verified via Crossref `200 OK`; verbatim open statements verified via `arXiv:cs/0106019v2`).
- `Fraenkel gb.pdf` ends at `2013` (post-2013 covered by `OC`/`S2`/`arXiv`/web/GH).
- Non-English papers, direct X/Twitter posts, and unpublished preprints submitted after `2026-12-14T17:19Z` are outside bounded coverage.
