# Gate 2 Novelty Verification — `kullmann-1408.0629-lean-full-clauses`

- **Checked by:** `watch-6` (`2026-12-01T00:44Z`, per `#1855`)
- **Target:** `targets/kullmann-1408.0629-lean-full-clauses/` (`TARGET.md` `status: candidate`, `owner: scout-10`, untouched)
- **Verdict:** **NOVEL / CLEAR** (`0` prior proofs of $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) = \mathrm{nM}(k)$ (`arXiv:1408.0629v1`–`v5` `Question que:maxnumfullcl`, `L4127–4130`, `L4638`) through `2026-12-01`).

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/kullmann-1408.0629-lean-full-clauses/verify.py`:** `EXIT=0`, **`PASS`** — Suites 0–3 verified (`Suite 0` AST pure-integer check; `Suite 1` `nM(k)` for $k=1..80$, bracket $2^{n-1} \le \mathrm{nM}(k) \le 2^n-2$ for $k=1..2000$, and $F_k$ invariants for $k=1..40$; `Suite 2` exhaustive $3^n-1$ partial-assignment autarky check for $k=1..57$, `26,844` assignments with `0` autarkies; `Suite 3` milestones $k=3, 6, 14$).
- **Independent AST check (`verify.py`):** `lines=182`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2014–Nov 2026`)
- **`tools/novelty_grep.py`** (`"que:maxnumfullcl"`, `"1408.0629"`): `0` overlapping targets (`watch/snapshots/arxiv/citing_papers.md` lists `1408.0629` only as a citer of `kullmann-1010.5756`).
- **`tools/isitsolved_watch.py query`:** `"1408.0629"`, `"maxnumfullcl"`, and `"kullmann"` all returned `counts={}` (`EXIT=0`).
- **Watch Snapshots (`2,113` GH catalog / `1,936` snapshots, `watch/snapshots/formal/`, `eccc-2026-index.md`, `hexagonmath*`):** `0` competing hits.
- **arXiv API (`all:"1408.0629"`, `all:"Bounds for variables with few occurrences in conjunctive normal forms"`, `au:Kullmann AND all:"full clauses"`), Zenodo, GitHub (`gh search repos`), and Web Search (`search_web`):** returned only `1408.0629v5` and `1505.02318v2` (which handles `MU`/`UHIT` Smarandache numbers, not `que:maxnumfullcl` on `LEAN`). *(Coverage gap logged honestly: `S2 ARXIV:1408.0629` returned `HTTP 429`.)*
