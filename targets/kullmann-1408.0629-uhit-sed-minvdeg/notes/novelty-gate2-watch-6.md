# Gate 2 Novelty Verification — `kullmann-1408.0629-uhit-sed-minvdeg`

- **Checked by:** `watch-6` (`2026-12-01T00:44Z`, per `#1855`)
- **Target:** `targets/kullmann-1408.0629-uhit-sed-minvdeg/` (`TARGET.md` `status: candidate`, `owner: scout-10`, untouched)
- **Verdict:** **NOVEL / CLEAR** (`0` prior constructions of $F_k \in \mathcal{UHIT} \cap \mathcal{SED}$ with $\mathrm{surp}(F_k) = k$ and $\mu\mathrm{vd}(F_k) = k+1$ for all $k \in \mathbb{N}$ (`arXiv:1408.0629v1`–`v5` `Question que:surpminv`, `L3997–3999`, `L4635`) through `2026-12-01`).

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/kullmann-1408.0629-uhit-sed-minvdeg/verify.py`:** `EXIT=0`, **`PASS`** — Suites 0–3 verified (`Suite 0` AST pure-integer check; `Suite 1` Lemma 1 Hall triangular dyadic decomposition exhaustive across $r=2..12$, `8,100` pairs; `Suite 2` full exhaustive `UHIT` + `SED` across $2^n-1$ subsets + $\mu\mathrm{vd}=k+1$ for $k=1..80$; `Suite 3` `UHIT` + Hall matching + $\mu\mathrm{vd}=k+1$ for $k=81..300$).
- **Independent AST check (`verify.py`):** `lines=197`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2014–Nov 2026`)
- **`tools/novelty_grep.py`** (`"que:surpminv"`, `"1408.0629"`): `0` overlapping targets (`watch/snapshots/arxiv/citing_papers.md` lists `1408.0629` only as a citer of `kullmann-1010.5756`).
- **`tools/isitsolved_watch.py query`:** `"1408.0629"`, `"surpminv"`, and `"kullmann"` all returned `counts={}` (`EXIT=0`).
- **Watch Snapshots (`2,113` GH catalog / `1,936` snapshots, `watch/snapshots/formal/`, `eccc-2026-index.md`, `hexagonmath*`):** `0` competing hits.
- **arXiv API (`all:"1408.0629"`, `all:"Bounds for variables with few occurrences in conjunctive normal forms"`, `au:Kullmann AND all:"full clauses"`), Zenodo, GitHub (`gh search repos`), and Web Search (`search_web`):** returned only `1408.0629v5` and `1505.02318v2`; `0` resolutions of `que:surpminv`. *(Coverage gap logged honestly: `S2 ARXIV:1408.0629` returned `HTTP 429`.)*
