# Gate 2 Novelty & Citation Verification Receipt: `harary-1984-geodesic-interval-game`

- **Timestamp (UTC):** `2026-12-14T16:28Z`
- **Verifier:** `gate-4` (Wave-4 Gate 2 Novelty & Citation Verifier #1)
- **Target:** `targets/harary-1984-geodesic-interval-game/` (`status: candidate`, owner: `attack-c-4`)
- **Claimed Result (`PROOF.md` Theorem 1):** Both normal-play **Geodesic Convexity Interval Game** $\mathrm{CIG}_{\mathfrak{g}}$ (Closed Geodetic Game) and normal-play **$\ell_2$-Convexity Interval Game** $\mathrm{CIG}_{\ell_2}$ are $\mathsf{PSPACE}$-complete, even on finite simple undirected graphs of diameter $2$.
- **Gate 2 Verdict:** **PASS (NOVEL — no prior proof or disproof found; proceed to checker & blind Pro audit, noting 2 minor citation-precision items below).**

---

## 1. Internal Repo & Competing Campaign Checks

| Source | Exact Query / Command | Result |
|---|---|---|
| Untruncated `origin/main:RESULTS.md` | `git show origin/main:RESULTS.md \| rg -in "harary\|buckley\|geodesic\|geodetic\|convexity\|interval game\|CIG\|2609\.30302\|kayles\|schaefer\|05522109\|l_2\|ell_2\|diameter"` (also `wc -l`) | **0 relevant hits** (only unrelated hits for `diameter` in `2411.00721`, `2509.19162`, `2204.12626`, `2605.27941`). |
| `origin/main` `targets/` | `git ls-tree --name-only origin/main targets/ \| rg -in "harary\|buckley\|geodesic\|geodetic\|convex\|interval\|cig\|2609\|kayles\|schaefer\|fun"` | **0 duplicate target slugs** (`araujo-2611.14191-strong-monophonic-interval` is a different problem). |
| Local `targets/` | `ls targets/ \| rg -in "harary\|buckley\|geodesic\|geodetic\|convex\|interval\|cig\|2609\|kayles\|schaefer"` | Only `harary-1984-geodesic-interval-game` (plus unrelated `schaefer-1978-arc-kayles`, `schaefer1978-node-kayles-trees`, `bhr-2016-planar-node-kayles`, `araujo-2611.14191-strong-monophonic-interval`). |
| `CONTESTED.md` | `ls -la targets/harary-1984-geodesic-interval-game/CONTESTED.md` | **Does not exist** (no contest flag). |
| `watch/snapshots/hexagonmath/works.json` (`3,890` entries) | Python regex `harary\|buckley\|geodesic\|geodetic\|interval game\|convexity game\|CIG_g\|2609\.30302\|05522109\|node kayles` | `37` substring hits (all Riemannian/Lorentzian geometry, Teichmüller, Kneser–Poulsen, etc.); **0 relevant hits**. |
| `tools/novelty_grep.py` (`471` snapshot files) | `.venv/bin/python tools/novelty_grep.py "geodesic interval" "geodetic game" "convexity interval" "CIG_g" "2609.30302" "05522109" "Harary" "Buckley"` | `3` lines across `2` files: `openai__math_CONTENTS.md` #165 (Harary–Hill crossing number) and `isitsolved/claims.md` IIS-C-3538 (Buckley Pell conjecture); **0 relevant hits**. |
| Live `tools/isitsolved_watch.py` | `query "geodesic interval game" "geodetic game" "convexity interval game" "2609.30302" "CIG_g" "Harary 1984" "closed geodetic"` | `1` false-positive hit (`bce14076f9fd`, Pólya urn); **0 relevant hits**. |
| `Okidoki9903/unsolved-science` (ALL open & closed PRs) | `gh api --paginate "repos/Okidoki9903/unsolved-science/pulls?state=all&per_page=100"` piped to `rg -in "harary\|buckley\|geodesic\|geodetic\|convex\|interval\|cig\|2609\|kayles\|game\|pspace"` | **0 relevant hits** (unrelated: `FORM-21205` Liapunov vector measure, `ARXM-30019` Burns–Matveev geodesics, `ARXM-30073` ZFC game, `ARXM-30015`, `FORM-20144`, `MATH-10234` strongly regular geodetic graphs, etc.). |
| `gh api search/code` & `search/issues` | `"CIG_g" "PSPACE"`, `"geodesic interval game" OR "closed geodetic game" PSPACE`, `repo:1337isnot1337/solved-conjectures` code & issue queries for `geodetic\|geodesic\|harary\|2609.30302\|convexity` | **0 relevant hits** (note: truncated top 12 lines of output in bash log; `1337isnot1337/solved-conjectures` `builder-blocker-general-position-complexity/AUDIT.md` appeared in Google Search and confirms FUN 2026 covers only the optimization closed interval game, not normal-play `CIG_g`). |
| `watch/snapshots/{lefttosolve,discovered,arxiv,eccc}/` | `rg -in "geodesic\|geodetic\|interval game\|CIG_g\|harary\|2609\.30302\|05522109"` | **0 hits**. |

---

## 2. Live Literature, Citation Graphs & arXiv Checks

- **`tools/arxiv_fetch.py query`:**
  - `all:"interval game" AND (all:geodesic OR all:geodetic OR all:convexity OR all:PSPACE)` -> `2` hits (`2010.08578v3`, `1811.04063v1`, both *cooperative* interval games in `cs.GT`, unrelated).
  - `all:"closed geodetic game" OR all:"geodetic game"` -> `1` hit (`2409.20505v3`, Dailly–Gahlawat–Myint, analyzed below).
- **Citation graph checks (Semantic Scholar / OpenCitations / OpenAlex / Crossref):**
  - **Araújo et al. (2024)** `doi:10.1016/j.tcs.2024.114534`:
    - S2 citers (`5`): `arXiv:2609.30302` (Costa–Almeida–Sampaio, 2026), `10.1016/j.tcs.2025.115323` (Brosse–Martins–Nisse–Sampaio, *The Convex Set Forming Game*, *TCS* 2025), `10.1016/j.tcs.2025.115267` (Araújo–Brito–Folz–de Freitas–Sampaio, *Algorithms and complexity of graph convexity partizan games*, *TCS* 2025), `arXiv:2409.20505` (Dailly–Gahlawat–Myint), `10.4230/LIPIcs.FUN.2026.4` (Araújo–Benevides–Martins–Nisse–Sampaio, *FUN 2026*).
    - OpenCitations (`5`, all `>=2024`): adds book chapters `10.1007/978-981-96-1090-7_38` and `10.1007/978-3-031-84128-6_9` (*Introduction to Graph Convexity*, Springer 2025) and `10.1007/978-3-031-98740-3_20`.
    - OpenAlex (`cited_by_count: 8`; citer-list endpoint returned HTTP 429).
  - **Buckley & Harary (1985a)** `doi:10.1080/16073606.1985.9631921`:
    - Crossref `refs_by: 23`; OpenCitations `total: 22` (`11` `>=2024`, incl. `10.5753/etc.2024.2023` directed convexity games, `10.1016/j.tcs.2023.114370`, `10.5753/reic.2024.4644`, `10.1007/s00182-024-00916-0`, `10.1007/s00182-024-00921-3`, and the papers above). OpenAlex `W1971489812` (`cited_by: 39`; citer list HTTP 429).
  - **FUN 2026** `doi:10.4230/LIPIcs.FUN.2026.4`: OpenCitations `0`; OpenAlex `W4416576155` `cited_by: 0`.
  - **Dailly et al. (2026)** `doi:10.1016/j.tcs.2026.116186`: OpenCitations `0`; OpenAlex `W4403048313` `cited_by: 1`.
  - **`arXiv:2609.30302`**: S2 citers `0`.
- **Google Search (`2020–2026`):** Queries for `"geodesic convexity" "interval game" OR "CIG" "PSPACE" 2024 2025 2026`, `"closed geodetic game" "PSPACE" OR "complexity" 2020..2026`, `"hal-05522109" OR "FUN 2026" "interval game"`, `"closed interval game" OR "geodesic interval game" "PSPACE-complete" 2025 2026`, `"CIG_g" OR "interval game" "diameter 2" OR "diameter-2" "PSPACE"`, `"2609.30302" OR "Costa" "Almeida" "Sampaio" "interval game"`. **No paper settles normal-play $\mathrm{CIG}_{\mathfrak{g}}$ or $\mathrm{CIG}_{\ell_2}$.**

---

## 3. Near Misses (Why None Settles the Exact Statement)

1. **Araújo, Benevides, Martins, Nisse, & Sampaio, *FUN 2026*, *LIPIcs* 366:4:1–4:12 (`doi:10.4230/LIPIcs.FUN.2026.4`, HAL `hal-05522109`, Feb. 23, 2026; earlier `hal-05376270`, Nov. 21, 2025):**
   - Verbatim abstract from Dagstuhl `LIPIcs-volume-366`: *"Normal and misère versions of these games have been studied and here, we introduced the optimization variants of them. Formally, given a graph G and k ∈ ℕ, Alice wins if the game ends after at most k vertices have been selected and Bob wins otherwise. ... We prove that the closed interval optimization game is PSPACE-complete in graphs with diameter 4..."*
   - **Distinct problem:** Optimization (bounded number of turns $\le k$), NOT normal-play last-player-to-move-wins $\mathrm{CIG}_{\mathfrak{g}}$. Confirmed still open after *FUN 2026* by Costa–Almeida–Sampaio (`arXiv:2609.30302`, v5 Nov. 16, 2026, L89).
2. **Dailly, Gahlawat, & Myint, *The Closed Geodetic Game: algorithms and strategies*, *Theor. Comput. Sci.* 1085:116186 (2026), `arXiv:2409.20505v3` (updated Aug. 4, 2026; short version IWOCA 2025):**
   - Inspected full LaTeX source (`revised_journal_version.tex`): studies the exact same game (`Closed Geodetic Game` = $\mathrm{CIG}_{\mathfrak{g}}$), giving Sprague–Grundy values for paths/cycles/Cartesian products and polynomial-time algorithms for cactus and block graphs. Contains **no** $\mathsf{PSPACE}$-completeness proof and leaves more general graph classes open (L3278–3284).
3. **Araújo, Brito, Folz, de Freitas, & Sampaio, *TCS* 998:114534 (2024) & Costa–Almeida–Sampaio (`arXiv:2609.30302`):**
   - Prove $\mathsf{PSPACE}$-completeness of the **hull** games $\mathrm{CHG}_{\mathfrak{g}}, \mathrm{CHG}_{\mathfrak{m}}, \mathrm{CHG}_{\ell_k}$ (iterative closure $\mathrm{hull}_{\mathcal{C}}(S)$), NOT the single-step interval games $\mathrm{CIG}_{\mathfrak{g}}, \mathrm{CIG}_{\ell_2}$.
4. **Brosse–Martins–Nisse–Sampaio, *TCS* 1044:115323 (2025) & Araújo et al., *TCS* 1044:115267 (2025):**
   - Respectively cover the Convex Set Forming Game (different legality rule: chosen set remains convex) and partizan graph convexity games (not impartial normal-play $\mathrm{CIG}_{\mathfrak{g}}$).
5. **Ullas Chandran–Klavžar–Neethu–Sampaio (`arXiv:2205.03526v2`, 2023/2024):**
   - General-position achievement/avoidance games (chosen set contains no 3 vertices on a common shortest path), distinct from geodesic interval coverage $\mathrm{CIG}_{\mathfrak{g}}$.

---

## 4. Verbatim Open-Problem Statement & External Citation Audit

### `arXiv:2609.30302` (Costa, Almeida, & Sampaio, *Hull Games of Induced Path Convexities in Graphs*)
- **Version check (`tools/arxiv_fetch.py abs 2609.30302`):** `[v1]` Mon, 21 Sep 2026 21:52:03 UTC; **`[v5]` Mon, 16 Nov 2026 20:55:31 UTC** (latest). The local cached source `tools/.arxiv_cache/eprint/2609.30302/CHG-Lk-v9.tex` (mtime Nov. 16 20:51) is **`v5`**, confirming the open status holds through **Nov. 16, 2026** (not merely `v1` Sept. 21).
- **Exact lines verified in `CHG-Lk-v9.tex`:**
  - **L73:** *"Despite that, only recently the hull game $\CHG_{\gc}$ was proved PSPACE-complete~\cite{araujo24}, while the PSPACE-hardness of the interval game $\CIG_{\gc}$ is still an open problem."* — **Exact match.**
  - **L82–84:** Exact normal-play definition of $\CHG_\mathcal{C}$ and $\CIG_\mathcal{C}$ (playable iff $v \notin \I_\mathcal{C}(S)$; ends when $\I_\mathcal{C}(S)=V(G)$; normal variant: player unable to move loses, i.e. except in the empty game, the last to play wins). — **Exact match.**
  - **L89:** *"The PSPACE-hardness of $\CIG_{\gc}$ is still an open problem. Curiously, Araujo et al. \cite{benevides26} recently proved the PSPACE-hardness of the optimization variant of $\CIG_{\gc}$, while the PSPACE-hardness of the optimization variant of $\CHG_{\gc}$ is still open."* — **Exact match.**
  - **L1450:** *"The complexity of the interval game $\CIG_\mathcal{C}$ remains open for every convexity $\mathcal{C}$ considered here (geodesic, monophonic and $\ell_k$), in contrast with the hull game, which we now know to be PSPACE-complete in all these cases."* — **Exact match.** (Covers both $\mathrm{CIG}_{\mathfrak{g}}$ and $\mathrm{CIG}_{\ell_2}$.)

### External References in `PROOF.md`
| Ref | Claimed Citation | Verification |
|---|---|---|
| `[1]` | F. Harary, *Ann. Discrete Math.* **20** (North-Holland Math. Stud. **87**), p. 323, 1984 | **VERIFIED** via Crossref (`doi:10.1016/s0304-0208(08)72843-3`, title *"Convexity in Graphs: Achievement and Avoidance Games"*, p. 323, 1984) and `2609.30302` `refs.bib` (`MR0791006`). |
| `[2]` | F. Buckley & F. Harary, *Geodetic games for graphs*, *Quaest. Math.* **8**(4):321–334, 1985 (`doi:10.1080/16073606.1985.9631921`) | **VERIFIED** via Crossref (vol 8, issue 4, pp. 321–334, 1985, `MR0854054`). **Precision note:** this paper introduces the *open* Geodetic Game (allowing already-covered vertices); the *closed* interval game $\mathrm{CIG}_{\mathfrak{g}}$ is introduced in `[3]`. (Minor wording tweak suggested in `PROOF.md` L17: distinguish `[2]` open vs `[3]` closed.) |
| `[3]` | F. Buckley & F. Harary, *Closed geodetic games for graphs*, *Congr. Numer.* **47**:131–138, 1985 | **VERIFIED** via `2609.30302` `refs.bib` (`MR0830675`, `Zbl 0635.90102`) and Dailly et al. `arXiv:2409.20505v3` L214. (Not indexed in Crossref.) |
| `[4]` | T. J. Schaefer, *On the complexity of some two-person perfect-information games*, *J. Comput. Syst. Sci.* **16**(2):185–225, 1978 (`doi:10.1016/0022-0000(78)90045-4`), **Theorem 4.1** | **Venue/DOI/result VERIFIED** via OpenAlex (`W2042714866`, JCSS 16(2):185–225, 1978), `2609.30302` `refs.bib` (`MR0490917`), and multiple peer-reviewed papers confirming Node Kayles is $\mathsf{PSPACE}$-complete in Schaefer (1978). **Minor unverified detail:** full Elsevier PDF was not directly accessible, so the specific theorem number **`Theorem 4.1`** could **not** be independently confirmed from the primary text (flagged for audit / author may drop the theorem number and cite `[4]` directly). |
| (Context) | Araújo–Benevides–Martins–Nisse–Sampaio, *FUN 2026*, *LIPIcs* **366**:4:1–4:12 (`hal-05522109`, `doi:10.4230/LIPIcs.FUN.2026.4`) | **VERIFIED** via Dagstuhl LIPIcs vol. 366 and `2609.30302` `refs.bib`. |

---

## 5. What This Bounded Search Did Not Cover
- Paywalled full text of Schaefer (1978) (so exact theorem number `Theorem 4.1` is unverified; the theorem itself is universally established).
- Paywalled Elsevier full text of Dailly–Gahlawat–Myint (*TCS* 1085:116186, 2026); checked its `arXiv:2409.20505v3` source (Aug. 4, 2026) instead.
- OpenAlex citer lists (HTTP 429) and Semantic Scholar search endpoint (HTTP 429) — mitigated via S2 citations endpoint for Araújo 2024, OpenCitations v2, and Google Search.
- DBLP JSON API returned empty response; Crossref returned HTTP 404 for `10.4230/LIPIcs.FUN.2026.4` and 429 for Schaefer/Dailly (verified via OpenAlex / Dagstuhl search snippets instead).
- Private/non-indexed repositories, social media posts (e.g. X), and papers submitted after `2026-12-14T16:28Z`.
- Full mathematical proof verification (delegated to checker + blind Pro audit).
