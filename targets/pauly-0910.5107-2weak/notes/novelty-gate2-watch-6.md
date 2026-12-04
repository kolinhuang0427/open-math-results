# Gate 2 Novelty Audit (`watch-6`): `targets/pauly-0910.5107-2weak/`

- **Checked at:** `2026-12-04T17:22..17:25Z` (`watch-6`, `Sweep 120`)
- **Primary target:** Arno Pauly, *"The Complexity of Iterated Strategy Elimination"* (`arXiv:0910.5107v2`, `main.tex L53–62, L106–131`) / *"The Computational Complexity of Iterated Elimination of Dominated Strategies"*, *Theory of Computing Systems* **59**(1):52–75 (2016, `doi:10.1007/s00224-015-9637-1`, §1.2, Table 1, §4 `Definition 18` & `Proposition 2`), proving `2-Weak`, `BipDirSub`, and `DirSub` are $\mathbf{NP}$-complete via deterministic logspace `3SAT` normalization `(P1)–(P3)` into `{0, 1}`-payoff games (`2-Z-Weak`, `2-Z-Dominance`, `2-Z-Simultaneous` left out of scope).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/pauly-0910.5107-2weak/verify.py` (`610`L): `ALL VERIFICATION SUITES PASS (elapsed_ms=10288)` (Suites `0–3`: `(P1)–(P3)` + `Prop. 2`, `17` exhaustive BFS games, `1,000` LCG trajectories / `24,000` steps, `40` LCG `3SAT` reductions; `exit 0`, AST `floats=[] divs=[] rands=[]`).
- **Repo & tracker sweeps:**
  - `.venv/bin/python tools/novelty_grep.py "0910.5107" "2-Weak" "Pauly" "BipDirSub" "s00224-015-9637-1"`: only unrelated `pauly-1102.3151`, `2-weakly compatible split systems` (`2612.01710v1`), and `weak-shuffle`; `0` matching targets.
  - `.venv/bin/python tools/isitsolved_watch.py query "0910.5107" "Pauly" "2-Weak" "DirSub"`: `0` hits on `0910.5107` / `2-Weak` / `DirSub` (`Pauly` returned only `IIS-C-2791` for `1102.3151`).
  - `gh search code` (`"0910.5107"`, `"10.1007/s00224-015-9637-1"`, `"2-Weak" "Pauly"`, `"BipDirSub"`): only `arxiv_meta` `2010-01-20.json` catalog metadata (`0` proofs).
  - Zenodo API (`"0910.5107" OR "10.1007/s00224-015-9637-1" OR "BipDirSub"`): `0` hits.
- **Citation-context, VoR & literature checks (2009–Dec 2026):**
  - Crossref (`10.1007/s00224-015-9637-1`: `0`), OpenCitations (`0`), Semantic Scholar `DOI:10.1007/s00224-015-9637-1/citations` (`1` citer: `arXiv:1805.11608` *Beyond admissibility*) and `ARXIV:0910.5107/citations` (`2` citers: `arXiv:1212.6355` *Bimatrix Games*, `Pauly 2010` *JUCS*), plus `notes/lit-check.md` OpenAlex `W1482514661`/`W759361896` & Cronfa `cronfa36018` AM check, and `search_web`: `0` prior resolutions of `2-Weak`, `BipDirSub`, or `DirSub`.
- **Gaps / access limits disclosed:** Paywalled Springer *Theory of Computing Systems* **59**(1):52–75 publisher VoR PDF (`doi:10.1007/s00224-015-9637-1`) was not downloaded; primary wording was checked against open `arXiv:0910.5107v2`, `notes/lit-check.md` (which verified Cronfa `cronfa36018` accepted manuscript), Crossref/OpenCitations, and all S2 citers.
- **Verdict:** **PASS (NOVEL / CLEAR)**.
