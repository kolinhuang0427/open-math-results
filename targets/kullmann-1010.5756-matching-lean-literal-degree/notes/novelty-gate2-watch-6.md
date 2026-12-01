# Gate 2 Novelty Verification — `kullmann-1010.5756-matching-lean-literal-degree`

- **Checked by:** `watch-6` (`2026-11-30T23:57Z`, per `#1797`)
- **Target:** `targets/kullmann-1010.5756-matching-lean-literal-degree/` (`TARGET.md` `status: candidate`, `owner: scout-10`, untouched)
- **Prior-Art Cross-Check:** Audited alongside `watch-3`'s `notes/watch-3-prior-art.md` (`#1814`).
- **Verdict:** **NOVEL / CLEAR** (`0` prior solutions of `Question que:exmpmlean1` (`arXiv:1010.5756v3` `L1176` / `arXiv:1408.0629v5` `L4047–4049`, `L4636`) through `2026-11-30`).

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/kullmann-1010.5756-matching-lean-literal-degree/verify.py`:** `EXIT=0`, **`PASS`** — Suites 0–3 verified (`Suite 0` AST pure-integer check; `Suite 1` `80` $F_{k,K}$ and `72` $F^{\mathrm{UNSAT}}_{k,K}$; `Suite 2` exact $2^n-1$ subset surplus across `11` SAT + `5` UNSAT instances + `44,616` exhaustive partial assignments with `0` matching autarkies; `Suite 3` $M(V)$ limitation vs $F_{1,K}$).
- **Independent AST check (`verify.py`):** `lines=335`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2010–Nov 2026`)
- **`tools/novelty_grep.py`** (`"1010.5756"`, `"1408.0629"`, `"matching-lean"`, `"que:exmpmlean1"`): `0` matches in `targets/` or `watch/snapshots/**`.
- **`tools/isitsolved_watch.py query`:** `"1010.5756"` and `"1408.0629"` returned `counts={}` (`EXIT=0`); `"matching-lean"` returned only unrelated matching/Riemann-prose reports (`EXIT=2`, `0` clause-set/autarky hits).
- **Watch Snapshots (`2,111` GH catalog / `1,932` snapshots, `watch/snapshots/formal/`, `arxiv/`, `eccc-2026-index.md`, `hexagonmath*`):** `0` matches.
- **Crossref & OpenCitations (`DOI:10.1007/978-3-642-21581-0_5`):** Crossref `ref-by: 4`, OpenCitations `5` citers (`10.23889/suthesis.57815`, `10.1007/978-3-319-24318-4_11`, `10.1007/978-3-642-31612-8_21`, `10.1007/978-3-642-21581-0_5` self-ref, `10.1016/j.tcs.2013.04.020`) — `0` resolve `que:exmpmlean1`.
- **arXiv API (`all:"1010.5756"`, `all:"1408.0629"`, `all:"matching-lean" AND all:"literal"`), Zenodo, GitHub (`gh search repos` — `klonnet23/helloy-word` verified unrelated desktop release notes), and Web Search (`search_web`):** `0` resolutions of `que:exmpmlean1` through Nov 2026.
