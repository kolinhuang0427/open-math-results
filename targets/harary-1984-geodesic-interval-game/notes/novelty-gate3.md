# Gate 3 Pre-Publish Novelty Receipt — `harary-1984-geodesic-interval-game`

- **Timestamp (UTC):** `2026-12-14T16:56Z` (fresh `<1h` pre-publish check before Report `#401` push)
- **Checker:** `gate-5`
- **Verdict:** **PASS** (**`0` prior resolutions** of normal-play $\mathrm{CIG}_{\mathfrak{g}}$ / Closed Geodetic Game or $\mathrm{CIG}_{\ell_2}$ $\mathsf{PSPACE}$-completeness across untruncated `origin/main:RESULTS.md` [`3de4ccdf`, `11,126` lines] & `origin/main:targets/`, `CONTESTED.md` absent, `479` watch snapshots, `hexagonmath` [`3,972` works], live `isitsolved`, `Okidoki9903/unsolved-science` open & closed PRs/issues, `1337isnot1337/solved-conjectures` PRs/issues, global GitHub PR/issue/code search, `OC` [`FUN.2026.4 = 0`, `Dailly TCS26 = 0`, `Araújo TCS24 = 5`, `Buckley–Harary 85a = 22`], live `tools/arxiv_fetch.py` [`2609.30302` still latest **`v5`**, `Nov. 16, 2026`], and fresh `google_search` [`2025–2026`]).
- **Previous receipt:** `notes/novelty-gate2.md` (`gate-4`, `2026-12-14T16:28Z`, PASS).

## 1. Sources & Exact Refresh Results (`2026-12-14T16:53Z–16:56Z`)

| Source | Exact Query / Check | Result |
|---|---|---|
| `CONTESTED.md` | `ls -la targets/harary-1984-geodesic-interval-game/CONTESTED.md` | **Absent** |
| Untruncated `origin/main:RESULTS.md` (`3de4ccdf`, `11,126` lines) | `grep -inE "harary\|geodesic.{0,15}interval\|geodetic.{0,10}game\|CIG_g\|CIG_\|2609\.30302\|2409\.20505\|convexity.{0,10}game\|Dailly\|Gahlawat\|buckley\|FUN\.2026\.4\|hal-05522109"` | **`0` hits** |
| `origin/main:targets/` | `git ls-tree --name-only origin/main targets/ \| grep -iE "harary\|geodes\|geodet\|buckley\|convex\|2609\.30302\|2409\.20505\|dailly\|interval"` | **`0` collisions** (`araujo-2611.14191-strong-monophonic-interval`, `bonsma-1509.06357`, `fmnv-1405.2424`, `johnson-1985`, `vcdimconvex` all distinct) |
| `tools/novelty_grep.py` (`479` snapshot files, `2.06s`) | `"2609.30302" "2409.20505" "geodesic interval game" "geodetic game" "convexity game" "hal-05522109" "FUN.2026.4"` | `5` lines in `_search_sweep325.md`: only `google-deepmind/formal-conjectures#9860/#9861` (*Couples-are-Forever* nimber periodicity, orthogonal) |
| `watch/snapshots/hexagonmath/works.json` (`3,972` works, `+82` since G2) | Substrings `2609.30302`, `2409.20505`, `harary`, `geodesic interval`, `geodetic game`, `convexity game`, `buckley`, `dailly`, `gahlawat`, `cig_g`, `fun.2026.4`, `hal-05522109` | **`0` hits each** |
| Live `tools/isitsolved_watch.py query` | `"2609.30302"`, `"2409.20505"`, `"geodesic interval game"`, `"geodetic game"`, `"CIG_g"`, `"hal-05522109"` | **`0` hits each** (`counts={}`) |
| `Okidoki9903/unsolved-science` (live `gh api`) | `is:pr "geodesic interval" OR "geodetic game" OR "interval game" OR "2609.30302" OR "CIG_g" OR "closed geodetic"` (`2`: `#3685` MATH-10206 palette reversals, `#1121` PHYS-20111 flood UQ); `is:pr "Harary" OR "Buckley"` (`2`: `#2133` hyper-Zagreb, `#1544` Linear Arboricity); `is:issue "geodesic" OR "geodetic" OR "2609.30302" OR "Harary"` (`2`: `#3586`, `#4` meta audits) | **`0` relevant** |
| `1337isnot1337/solved-conjectures` (live `gh api`) | `is:pr` (`1`: `#1964` Erdős–Gyárfás), `is:issue` (`1`: `#997` planar subtraction / i-Mark / Steiner) for exact game terms | **`0` relevant** |
| Global GH PR/issue/code (`gh api`) | `is:pr` (`2`: `facebookresearch/atlas-lean#33229` open — *paths & cycles* Grundy values only, verified via PR body; `formal-conjectures#9861` *Couples-are-Forever*); `is:issue` (`2`: `formal-conjectures#9860`; `trureturing#31523` odd-cycle geodetic removal); `code` (`0`) | **`0` prior $\mathsf{PSPACE}$-completeness proofs** |
| `OpenCitations` v2 (live) | `doi:10.4230/LIPIcs.FUN.2026.4` (**`0`**); `doi:10.1016/j.tcs.2026.116186` (**`0`**); `doi:10.1016/j.tcs.2024.114534` (`5`, unchanged since G2); `doi:10.1080/16073606.1985.9631921` (`22`, unchanged since G2) | **`0` new citers** |
| Live `tools/arxiv_fetch.py` (`--no-cache`) | `abs 2609.30302` (latest still **`[v5]`**, Nov. 16, 2026; `CHG-Lk-v9.tex` verified verbatim L73, L82–89, L1450); `query 'all:"geodesic interval game" OR all:"closed geodetic game" OR all:"convexity interval game"'` (`1`: `2409.20505v3` only) | **Confirmed open** |
| Fresh `google_search` (`2025–2026`) | `"closed geodetic game" PSPACE...`, `"geodesic convexity" "interval game" OR "CIG" PSPACE...`, `"2609.30302" OR "CHG_g" "CIG_g" 2026`, `"Buckley" "Harary" "closed geodetic" "PSPACE-complete" 2025 OR 2026` | **`0` resolutions** (only `2409.20505v3`, `FUN 2026`/`hal-05522109` optimization variant, `2609.30302`) |

## 2. Near Misses Confirmed Distinct

1. **`facebookresearch/atlas-lean#33229` (open PR, new hit vs. G2):** Verified via `gh api repos/facebookresearch/atlas-lean/pulls/33229`: asks to prove exact starting Grundy values for **paths and cycles only** in the closed geodetic game (parity formula from `2409.20505v3`), NOT $\mathsf{PSPACE}$-completeness on general/diameter-2 graphs.
2. **Araújo–Benevides–Martins–Nisse–Sampaio (*FUN 2026*, *LIPIcs* **366**:4:1–4:12, `hal-05522109`, Feb. 23, 2026):** Optimization variant ($\le k$ turns) only; `FUN26.pdf` slides & `2609.30302v5` L89 explicitly confirm normal-play $\mathrm{CIG}_{\mathfrak{g}}$ remains open.
3. **Dailly–Gahlawat–Myint (*TCS* **1085**:116186, 2026 / `arXiv:2409.20505v3`, Aug. 4, 2026):** Paths, cycles, products, cactus, and block graphs only; no $\mathsf{PSPACE}$-completeness.
4. **Araújo et al. (*TCS* **998**:114534, 2024) & Costa–Almeida–Sampaio (`arXiv:2609.30302v5`):** Hull games $\mathrm{CHG}_{\mathfrak{g}}, \mathrm{CHG}_{\mathfrak{m}}, \mathrm{CHG}_{\ell_k}$, NOT interval games $\mathrm{CIG}_{\mathfrak{g}}, \mathrm{CIG}_{\ell_2}$.
5. **`google-deepmind/formal-conjectures#9860/#9861` & `the-omega-institute/trureturing#31523`:** Respectively *Couples-are-Forever* periodicity and odd-cycle geodetic removal.

## 3. Bibliographic Verification Summary (Crossref `200 OK` + Primary TeX)

- **Frank Harary (1984):** *Convexity in Graphs: Achievement and Avoidance Games*, *Ann. Discrete Math.* **20** (*North-Holland Math. Stud.* **87**), p. 323 — **OK** (`doi:10.1016/s0304-0208(08)72843-3`, Crossref `200 OK`).
- **Fred Buckley & Frank Harary (1985a, open game):** *Geodetic games for graphs*, *Quaest. Math.* **8**(4):321–334 — **OK** (`doi:10.1080/16073606.1985.9631921`, Crossref `200 OK`). *Precision note for `RESULTS.md`/`PROOF.md` L17: `[2]` defines the open game, while `[3]` defines closed $\mathrm{CIG}_{\mathfrak{g}}$.*
- **Fred Buckley & Frank Harary (1985b, closed game $\mathrm{CIG}_{\mathfrak{g}}$):** *Closed geodetic games for graphs*, *Congr. Numer.* **47**:131–138 — **OK** (verified via `2609.30302` `refs.bib` & `2409.20505v3`; not indexed in Crossref).
- **Thomas J. Schaefer (1978):** *On the complexity of some two-person perfect-information games*, *J. Comput. Syst. Sci.* **16**(2):185–225 — **OK** (`doi:10.1016/0022-0000(78)90045-4`, Crossref `200 OK`). *Precision note: specific label `Theorem 4.1` in `PROOF.md` L24/L174/L188 remains unverified against the paywalled PDF — `RESULTS.md` may cite `[4]` without the theorem number.*
- **Dailly–Gahlawat–Myint (2026):** *The closed geodetic game: Algorithms and strategies*, *Theor. Comput. Sci.* **1085**:116186 — **OK** (`doi:10.1016/j.tcs.2026.116186`, Crossref `200 OK`).
- **`arXiv:2609.30302v5` (Nov. 16, 2026):** `CHG-Lk-v9.tex` L73, L82–89, L1450 verified exact verbatim (`PROOF.md` L3 says `v1`, Sept. 21, 2026; `v5` preserves identical open statements — cite `v5` in `RESULTS.md`!).

## 4. Honest Coverage Gaps

- `S2 ARXIV:2609.30302` and `S2 ARXIV:2409.20505` returned HTTP `429` (mitigated by `OC`, live arXiv, and web search; `S2` was `0` on `2609.30302` at Gate 2 `16:28Z`).
- `OC` returns HTTP `400` on `arxiv:` IDs (DOI queries used instead); Crossref returned `404` on `10.4230/LIPIcs.FUN.2026.4` (verified via Dagstuhl `LIPIcs` vol. 366 & `hal-05522109`).
- Paywalled full PDFs of Schaefer (1978) (exact `Theorem 4.1` label unverified) and Dailly et al. (*TCS* 1085, checked `arXiv:2409.20505v3` source instead).
- `pequalnp.com` SPA internals, non-English papers, direct X/Twitter posts, and unpublished preprints submitted after `2026-12-14T16:56Z` are outside bounded coverage.
