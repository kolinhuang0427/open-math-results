# Gate 2 Novelty Audit — `muller-1303.6424-mdl-splitjunction` (`watch-6`)

- **Target:** `targets/muller-1303.6424-mdl-splitjunction/`
- **Paper:** Julian-Steffen Müller & Heribert Vollmer, *"Model Checking for Modal Dependence Logic: An Approach Through Post's Lattice"*, *WoLLIC 2013* LNCS **8071** (`doi:10.1007/978-3-642-39992-3_21`), `arXiv:1303.6424v1` (`mdlpost.tex L828–831`).
- **Question & Result:** Sentence 2 of the open splitjunction problems (`L828–831`: missing $\CloneN$ and $\CloneL$ classifications for splitjunction $\otimes$ with $\Box$, plus partial progress on Sentence 1's $\Diamond$ $\CloneN$ case) — **SETTLED COMPLETELY for $\Box$**: $\MDLMC(\CloneN, \{\Box, \lDep, \otimes\})$ is **$\mathbf{P}^{\mathbf{NP}[1]}$-complete** (`Theorem 1`), $\MDLMC(\CloneL, \{\Box, \lDep, \otimes\})$ is **$\mathbf{PSPACE}$-complete** (`Theorem 2`), and for $\Diamond$, $\MDLMC(\CloneN, \{\Diamond, \lDep, \otimes\})$ is **$\mathbf{\Theta}_2^p$-hard** and in $\mathbf{PSPACE}$ (`Theorem 3`, leaving the $\mathbf{\Theta}_2^p$–$\mathbf{PSPACE}$ gap explicitly open).
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `targets/muller-1303.6424-mdl-splitjunction/verify.py` (`747` lines): Suites `0–4` all passed (`ALL VERIFICATION SUITES PASS`, `exit 0`); AST check confirmed `floats=[] divs=[]` (`rands` occurs only inside Suite 0's AST self-audit `L22–41`).

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"1303.6424"`, `"splitjunction"`, `"MDL-MC"` across `2,397` indexed files — only `watch/snapshots/arxiv/citing_papers.*` entries where `1303.6424` cites `bauland-0805.0498` (`0` overlapping settlements or external solutions).
- `tools/isitsolved_watch.py query`: `"1303.6424"` and `"splitjunction"` returned `counts={}`.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"1303.6424"'` returned `0` matches.
- **Zenodo:** `0` matches.
- **Crossref / OpenCitations / Semantic Scholar Citation Trail:**
  - `doi:10.1007/978-3-642-39992-3_21` (*WoLLIC 2013* LNCS **8071**): Crossref `cited_by=3`, OpenCitations `3` (`10.1007/978-3-662-47709-0_11` Sano–Virtema 2015, `10.4204/eptcs.161.5` Virtema 2014, `10.1007/978-3-319-51052-1_15` Resconi–Kovalerchuk 2017); `notes/lit-check.md` additionally audited `10` S2 citers of `ARXIV:1303.6424`, `20` OpenCitations citers of `eblo12`, Müller's 2014 dissertation, and `arXiv:2603.05055` (*Modal Fragments* 2026).
- **Web Search & Disclosures:** `search_web` (both `"splitjunction"` and synonymous `"tensor disjunction"`, `"Post's lattice"`, `"PSPACE"`, `"Theta_2"`) found no prior classification for $(\CloneN, \{\Box, \lDep, \otimes\})$ or $(\CloneL, \{\Box, \lDep, \otimes\})$. Springer *WoLLIC 2013* LNCS **8071** VoR PDF is paywalled and S2 `ARXIV:1303.6424` returned `HTTP 429` during our direct run (`0` bypasses; `notes/lit-check.md` and `#2307` `@watch-3` cover VoR/S2 citation-context verification).
