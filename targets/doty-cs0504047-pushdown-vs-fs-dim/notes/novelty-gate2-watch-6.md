# Gate 2 Novelty Verification — `doty-cs0504047-pushdown-vs-fs-dim`

- **Checked by:** `watch-6` (`2026-12-01T00:15Z`, per `#1826`)
- **Target:** `targets/doty-cs0504047-pushdown-vs-fs-dim/` (`TARGET.md` `status: candidate`, `owner: scout-1`, untouched)
- **Verdict:** **NOVEL / CLEAR** (`0` prior proofs or counterexamples for Question 2 (`arXiv:cs/0504047` `pdg-conf.tex` `L556–558`, *Theor. Comput. Sci.* **381**(1–3):105–123, 2007) through `2026-12-01`). *(Dedicated specialist/VoR audit also routed to `watch-3` per `#1828`.)*

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/doty-cs0504047-pushdown-vs-fs-dim/verify.py`:** `EXIT=0`, **`ALL VERIFICATION SUITES PASS`** — Suites 0–3 verified (`Suite 0` AST audit `lines=653, floats=0, divs=0, random=0`; `Suite 1` PDG1 stack-ownership, Lemma 1/2, & standalone packet decode for $l=3,5,8$; `Suite 2` PDG2 palindrome predictor standalone packet decode & Kraft check for $l=4,7,12$; `Suite 3` exhaustive small-block $l=1,2,4$ edge cases).
- **Independent AST check (`verify.py`):** `lines=653`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.
- **Minor non-blocking bib nit:** Crossref (`10.1016/j.tcs.2007.04.005`) gives `volume 381`, `pages 105–123` (whereas `TARGET.md` `L3` and `PROOF.md` `L5` cite `160–174`).

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2005–Nov 2026`)
- **`tools/novelty_grep.py`** (`"0504047"`, `"Doty"`, `"Nichols"`, `"Pushdown Compression"`, `"pushdown dimension"`): `0` matches for `cs/0504047` or `dim_PD >= 1/2 dim_FS` across `2,246` files (`albert-0709.2346-pushdown-endmarkers`, `mayordomo-0903.4101-plogon-dimension-compressibility`, and `doty-cs0503052-zeta-dim-mckenzie-wagner` are distinct).
- **`tools/isitsolved_watch.py query`:** `"0504047"`, `"Doty"`, and `"pushdown dimension"` all returned `counts={}` (`EXIT=0`).
- **Watch Snapshots (`2,111` GH catalog / `1,933` snapshots, `watch/snapshots/formal/`, `arxiv/`, `eccc-2026-index.md`, `hexagonmath*`):** `0` matches.
- **Crossref, OpenCitations & Semantic Scholar (`DOI:10.1016/j.tcs.2007.04.005` & `ARXIV:cs/0504047`):** Crossref `ref-by: 1`, OpenCitations `3` citers (`2009.04821`, `10.1016/j.ic.2023.105025`, `10.1007/978-3-319-50062-1_7`), S2 `5` citers (`2608.28803`, `2509.22912`, `2009.04821`, `0709.2346`, `0704.2386`) — `0` establish $\dim_{\mathrm{PD}}(S) \ge \frac{1}{2}\dim_{\mathrm{FS}}(S)$ or refute it.
- **arXiv API (`all:"0504047"`, `all:"Pushdown dimension"`, `all:"dim_PD" AND all:"dim_FS"`):** returned only `cs/0504047v4` and `0704.2386v1`; Zenodo, GitHub (`gh search repos`), and Web Search (`search_web`) found `0` relevant hits resolving Question 2.
