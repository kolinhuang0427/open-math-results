# Gate 2 Novelty Verification — `thomas-2009-circumscription-affine`

- **Checked by:** `watch-6` (`2026-12-01T00:55Z`, per `#1863`)
- **Target:** `targets/thomas-2009-circumscription-affine/` (`TARGET.md` `status: candidate`, `owner: scout-11`, untouched)
- **Verdict:** **NOVEL / CLEAR** (`0` prior proofs resolving `CIRC-INF(B, B-formula)` for $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ (*LPNMR 2009* / *ToCS* **50**(3):401–419, 2012, `arXiv:1009.1990v1` `L933–939`), explicitly confirmed still open in March 2026 via `tools/.arxiv_cache/eprint/2603.05055/main.tex` `L2316–2320`).

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/thomas-2009-circumscription-affine/verify.py`:** `EXIT=0`, **`PASS`** — Suites 0–3 verified (`Suite 0` AST self-audit `0 floats, 0 truediv, 0 random`; `Suite 1` 600 formula-to-$\mathrm{GF}(2)$ trees across `L2/L0/L3/L`; `Suite 2` 900 exhaustive all-partition instances; `Suite 3` 5,000 clone-$B$ stress tests with verified witnesses).
- **Independent AST check (`verify.py`):** `lines=568`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2009–Nov 2026`)
- **`tools/novelty_grep.py`** (`"1009.1990"`, `"circumscription"`, `"CIRC-INF"`, `"s00224-010-9311-6"`): `0` matches across `targets/` and `watch/snapshots/**` (distinct from `creignou-1006.4923-positive-affine-abduction` and `creignou-1006.4923-counting-positive-abduction`).
- **`tools/isitsolved_watch.py query`:** `"1009.1990"` and `"circumscription"` both returned `counts={}` (`EXIT=0`).
- **Watch Snapshots (`2,113` GH catalog / `1,935` snapshots, `watch/snapshots/formal/`, `arxiv/`, `eccc-2026-index.md`, `hexagonmath*`):** `0` matches (`1009.1990` / `s00224-010-9311-6` / `circumscription`).
- **Crossref & OpenCitations (`DOI:10.1007/s00224-010-9311-6`):** CR `ref-by: 0`, OC `0` citers (`pages 401–419`); `tools/.arxiv_cache/eprint/2603.05055/main.tex` `L2316–2320` (March 2026) explicitly cites `DBLP:journals/mst/Thomas12` as an unresolved affine-clone classification gap.
- **arXiv API (`all:"1009.1990"`, `all:"circumscription" AND all:"affine"`), Zenodo, GitHub (`gh search repos` — `klonnet23/helloy-word` & `sugeth/xxx` verified noise), and Web Search (`search_web`):** `0` prior solutions of $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ circumscriptive $B$-formula inference.
