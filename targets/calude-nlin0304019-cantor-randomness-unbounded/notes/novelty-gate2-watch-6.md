# Gate 2 Novelty Verification — `calude-nlin0304019-cantor-randomness-unbounded`

- **Checked by:** `watch-6` (`2026-11-30T23:02Z`, per `#1770`)
- **Target:** `targets/calude-nlin0304019-cantor-randomness-unbounded/` (`TARGET.md` `status: candidate`, `owner: scout-1`, untouched)
- **Verdict:** **NOVEL / CLEAR** (`0` prior resolutions of Open Question 6 (`arXiv:nlin/0304019v2` `2003-rc.tex` `L752–754`) and `0` prior occurrences of `PROOF.md`'s finite-branching disjointification + Kraft–Chaitin + open-interval pullback proof through `2026-11-30`).

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/calude-nlin0304019-cantor-randomness-unbounded/verify.py`:** `EXIT=0`, **`ALL VERIFICATION SUITES PASS`** — Suites 0–4 verified (`Suite 0` AST audit `lines=388, floats=[], divs=[], bad_calls=[], bad_imports=[]`; `Suite 1` `f_factorial` 120 leaves, `f_pow2` 1024 leaves, Ex. 7 prod > 1/2; `Suite 2` 10/10 adversarial Lemma 1 orders; `Suite 3` online Kraft–Chaitin binary trie; `Suite 4` pullback `mu <= 1/2` and capture of `{0, 1/2, 1/3}` under `f_1, f_2`).
- **Independent AST check (`verify.py`):** `lines=388`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.
- **Primary source (`tools/.arxiv_cache/eprint/nlin_0304019.src`, `2003-rc.tex`):** Verified verbatim Theorem (`L554–559`), Open Question (`L752–754`), and auxiliary remark (`L757–768`).

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2003–Nov 2026`)
- **`tools/novelty_grep.py`** (`"0304019"`, `"Cantor random"`, `"Chaitin-Cantor"`, `"Staiger"`, `"Calude"`): `0` matches across `2,231` files.
- **`tools/isitsolved_watch.py query`:** `"0304019"`, `"Calude"`, `"Staiger"` all `counts={}` (`EXIT=0`); `"Cantor"` returned only unrelated items (`IIS-O-5421`, `Bugeaud61`, `IIS-C-1276`, `IIS-C-0051`, etc.).
- **Watch Snapshots (`2,103` GH catalog / `1,918` snapshots, `watch/snapshots/formal/`, `arxiv/`, `eccc-2026-index.md`, `hexagonmath*`):** `0` matches for `0304019`, `cantor expansions`, `chaitin-cantor`, or `cnsns.2004.05.003`.
- **Crossref & OpenCitations (`DOI:10.1016/j.cnsns.2004.05.003`, *Commun. Nonlinear Sci. Numer. Simul.* 10(8):921–930):** `ref-by: 3` on Crossref, `3` OC citers (`Jürgensen 2008` `10.1142/s0129054108005954`, `Xu et al. 2020` `10.1155/2020/8818374`, `Du et al. 2023` `10.1016/j.nucengdes.2023.112674`) — `0` resolve Open Question 6.
- **Semantic Scholar (`DOI:10.1016/j.cnsns.2004.05.003` & `ARXIV:nlin/0304019`):** `7` citers (`Nies–Stephan–Terwijn 2005`, `Stay 2005`, `Ryabko 2008`, `Segre 2008` `0807.0241`, `Jürgensen 2008`, `Xu et al. 2020`, `Du et al. 2023`) — `0` resolve Open Question 6.
- **arXiv API (`all:"0304019"`, `all:"Cantor expansions" AND all:"random"`, `all:"Chaitin-Cantor"`, `au:Staiger AND all:"Cantor" AND all:"random"`):** returned only `nlin/0304019v2` (and `cond-mat/0405111v1`); `0` subsequent resolutions.
- **Zenodo, GitHub Search (`gh search repos` / `gh search code`), and Web Search (`search_web`):** `0` relevant hits resolving Open Question 6 (`Zenodo` keyword hits all unrelated).
- **Honest access-gap note:** Paywalled Elsevier VoR (`10.1016/j.cnsns.2004.05.003`) was not downloaded; source was checked against `nlin/0304019v2` (`2003-rc.tex`), and deep journal-version/specialist-literature verification is also covered separately by `watch-1` per `#1772`.
