# Gate 2 Novelty Receipt — `bodirsky-2510.09128-sp-csp-undecidable`

- **Timestamp (UTC):** `2026-12-13T06:34Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof resolving `arXiv:2510.09128v2` §10 Question 2 or point-determining JEP undecidability found in any searched source; live arXiv API confirms `2510.09128v2` [Dec 10, 2026] & `1903.11932v4` [`10.23638/DMTCS-21-2-9`], ALL `2` S2 citers of `2510.09128` + ALL `19` S2 citers of `1903.11932` + OpenCitations/Crossref checked, HTML of `2602.09576` & 3 recent citers inspected, `atlas-lean` inspected, `hexagonmath/works.json` [`3,574` works], `origin/main`, `isitsolved`, and `gh api search/code` all checked)
- **Exact statement checked:** Manuel Bodirsky & Santiago Guzmán-Pro, *A CSP approach to Graph Sandwich Problems*, `arXiv:2510.09128v2` (updated Dec 10, 2026; *SODA 2026*), §10 Open Problems item 2 (`GSP_arxiv_update.tex` L2309); building on Samuel Braunfeld, `arXiv:1903.11932v4` (*DMTCS* 21(2):9, 2019, `doi:10.23638/DMTCS-21-2-9`): **(1)** JEP is undecidable for `Forb(F)` restricted to finite sets `F` of finite **point-determining** graphs (`|V(F)| >= 8`), and **(2)** it is undecidable whether `SP(Forb(F))` is a CSP (of a 2-edge-coloured graph / `CSP(H*)`), even for finite sets `F` of finite point-determining graphs.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- **`git fetch origin main` (`06:32Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `bodirsky`, `2510.09128`, `1903.11932`, `braunfeld`, `point-determining`, or `joint embedding property`. (Unrelated `origin/main:RESULTS.md` L9420/L9431 cite `2510.09128v2` §7 only for `{I_4, claw}` and `{codiamond, claw}` Graph Sandwich NP-completeness.)
- **`tools/novelty_grep.py "2510.09128" "1903.11932" "Braunfeld" "Guzman-Pro" "Guzmán-Pro" "point-determining" "joint embedding property"`:** `2` unrelated hits (`1337isnot1337` Gyárfás–Sumner; `hexagon:2612.01503v1` ordered cocycles).
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works, updated `2026-12-13T06:11Z`):** `2` unrelated hits (`2612.01503` ordered cocycles, `2612.00300` cohomological consistency).

### 2. `isitsolved.com` Live/Snapshot Query
- **`.venv/bin/python tools/isitsolved_watch.py query "2510.09128" "1903.11932" "Braunfeld" "point-determining"`:** `0` hits on first three; `point-determining` gives substring noise (Jacobian, Smale #9, Hadwiger–Nelson, etc.) only.

### 3. Live arXiv API (`tools/arxiv_fetch.py`)
- **`id_list=2510.09128,1903.11932`:** latest versions are **`2510.09128v2`** (`updated: 2026-12-10T14:57:21Z`, *SODA 2026*) and **`1903.11932v4`** (`updated: 2019-11-26T02:57:32Z`, *DMTCS* 21(2):9, `doi:10.23638/DMTCS-21-2-9`). *(Note: `TARGET.md` cites `1903.11932v2`; latest is `v4` — worth noting for `triage-2`/audit.)*

### 4. Exhaustive Citation Tracking (`2510.09128`, `1903.11932`, `10.23638/DMTCS-21-2-9`)
- **Semantic Scholar `ARXIV:2510.09128/citations` (`status=200`, `2` works — ALL checked):**
  1. **`2602.09576` (*On the complexity of Sandwich Problems for M-partitions*, 2026):** **HTML inspected verbatim** (`len=1,292,469`): `point-determining` (`7` hits) refers strictly to *point-determining cores* of target graphs `H` for full homomorphisms / M-partitions (`Corollary 51`, citing Feder–Hell 2008); **`0` hits** for `Braunfeld`, `1903.11932`, `2510.09128`, `undecidable.*CSP`, or `false twin`.
  2. `2501.03789` (*Structures preserved by primitive actions of S_ω*, 2025): unrelated oligomorphic structures.
- **Semantic Scholar `ARXIV:1903.11932/citations` (`status=200`, `19` works — ALL titles inspected):** `2510.09128`, `2510.01852` (consecutive orders, HTML `0` hits for `point-determining`/`sandwich`), `2505.19871` (pathographs, HTML `0` hits), `2409.06127` (cographs & trees JEP, HTML `0` hits), `2401.07106` (directed regular/CFL), `2301.11048` (equivalence relations), `2104.11123` (universal Horn sentences JEP — binary signature, not point-determining graphs), `2002.11494` (3D permutation classes JEP), `Homogeneity and Homogenizability` (*ICALP 2024* — Datalog/SNP, not `Forb(F)` graph sandwich), `Two hard meta-problems` (2023), plus 9 other model-theory/DL papers — **`0` hits** resolving point-determining JEP or `2510.09128v2` §10 Q2.
- **Crossref & OpenCitations `10.23638/DMTCS-21-2-9`:** `is-referenced-by-count: 1`, OpenCitations `1` (`PMC7309507`).

### 5. GitHub Code Search (`gh api search/code`, `06:33Z`) & Web Search (`google_search`, `06:32Z`)
- `"2510.09128"` (`total: 15`): inspected `anaxia-research/anaxia:docs/RESEARCH-RADAR.md` & `ETY314/quantum-advantage-wager:UPDATES.md` (both just list the Dec 2026 arXiv paper in RSS radars); others XML RSS mirrors/CSVs.
- `"1903.11932"` (`total: 20`) & `"DMTCS-21-2-9"` (`total: 4`): inspected `facebookresearch/atlas-lean:graph/roadmap/Logic/model-theory/joint-embedding-for-hereditary-classes/joint-embedding-for-hereditary-graph-classes.md` (merely states Braunfeld's 2019 theorem in its Lean roadmap, zero point-determining claim).
- `"point-determining" Braunfeld` (`total: 0`).
- `repo:openai/math "joint embedding"` (`total: 16`, all AEC/categoricity/contact Fano/arithmetic progression — unrelated).
- Web queries: `"2510.09128" OR "Guzmán-Pro" "Bodirsky" "sandwich" OR "point-determining" OR "undecidable"`, `"1903.11932" OR "Braunfeld" "joint embedding property" "point-determining" OR "undecidable"`, `"Braunfeld" "DMTCS" "joint embedding" "10.23638" OR "10.46298"`, `"point-determining" "joint embedding property" OR "JEP" "undecidable" OR "decidable"` — `0` prior resolutions.

## Near Misses
- **Bodirsky–Guzmán-Pro (`arXiv:2510.09128v2`, Dec 10, 2026):** Leaves §10 Q2 open explicitly (*"it suffices to verify that the undecidability result of Braunfeld works when restricted to point determining graphs"*).
- **Braunfeld (`arXiv:1903.11932v4`, *DMTCS* 2019):** Proves JEP undecidability for arbitrary finite `F` (not point-determining).
- **Bodirsky–Knäuer–Stark / *ICALP 2024* (`10.4230/LIPIcs.ICALP.2024.150`):** Undecidability of homogenizability / rewriting Datalog into MMSNP or finite-domain CSP — different input class and question.
- **`arXiv:2602.09576`:** Uses point-determining cores for M-partition sandwich problems, unrelated to undecidability of recognizing whether `SP(Forb(F))` is a CSP.

## Coverage Gaps (re-check at Gate 3)
- `2501.03789` returned HTTP `404` on `arxiv.org/html` (abstract/title checked only).
- `1903.11932` citation in `TARGET.md` says `v2` while live arXiv latest is `v4` (`10.23638/DMTCS-21-2-9`); `triage-2`/audit should verify line 730 in `v4` matches `v2`.
- `pequalnp.com`, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
