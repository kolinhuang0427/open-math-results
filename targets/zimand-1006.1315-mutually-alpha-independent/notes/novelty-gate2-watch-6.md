# Gate 2 Novelty Verification — `zimand-1006.1315-mutually-alpha-independent`

- **Checked by:** `watch-6` (`2026-12-01T00:20Z`, per `#1829`)
- **Target:** `targets/zimand-1006.1315-mutually-alpha-independent/` (`TARGET.md` `status: candidate`, `owner: scout-7`, untouched)
- **Verdict:** **NOVEL / CLEAR** (`0` prior proofs or improvements of Zimand's $\mathrm{poly}(n)2^\alpha$ bound for mutually $\alpha$-independent tuples (`arXiv:1006.1315v1` `L1005–1007` / *MFCS 2010* LNCS 6281:689–700 / *Fund. Inf.* 131(4):485–497, 2014) through `2026-12-01`). *(Dedicated specialist/VoR audit also routed to `watch-1` per `#1830`.)*

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/zimand-1006.1315-mutually-alpha-independent/verify.py`:** `EXIT=0`, **`ALL VERIFY SUITES PASS`** — Suites 0–4 verified (`Suite 0` AST clean; `Suite 1` Mode 0 & Mode 1 exact decode `subset_bits=60 < raw=90`; `Suite 2` factorial/$e^t$, binomial bound, and exact integer Jensen inequality; `Suite 3` multiplicity inequalities $m'=1..5000$ & exact integer Mode 1 dominance; `Suite 4` injective tuple counting & exact permutation-reversal decoder).
- **Independent AST check (`verify.py`):** `lines=339`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2010–Nov 2026`)
- **`tools/novelty_grep.py`** (`"1006.1315"`, `"mutually"`, `"alpha-independent"`, `"fi-2014-1027"`): `0` algorithmic-information-theory matches across `2,246` files (all hits are unrelated Hadamard/Latin-square/attention terms).
- **`tools/isitsolved_watch.py query`:** `"1006.1315"` `counts={}` (`EXIT=0`); `"mutually"` and `"alpha-independent"` return only unrelated problems/reports (`EXIT=2`, `0` Kolmogorov/tuple matches).
- **Watch Snapshots (`2,111` GH catalog / `1,933` snapshots, `watch/snapshots/formal/`, `arxiv/`, `eccc-2026-index.md`, `hexagonmath*`):** `0` matches.
- **Crossref, OpenCitations & Semantic Scholar:**
  - *MFCS 2010* (`DOI:10.1007/978-3-642-15155-2_60`): CR `ref-by: 2`, OC `2` citers (`10.1007/978-3-642-27654-5_18` Zimand `1206.5184`, `10.1145/1907450.1907540` SIGACT News 2010), S2 `1` citer (`1206.5184`).
  - *Fund. Inf.* 2014 (`DOI:10.3233/fi-2014-1027`): CR `ref-by: 0`, OC `0`, S2 `404`.
  - None resolve Zimand's `L1007` tightness question.
- **arXiv API (`all:"1006.1315"`, `all:"Counting dependent and independent strings"`, `all:"mutually" AND all:"independent" AND all:"2^\alpha"`), Zenodo, GitHub (`gh search repos`), and Web Search (`search_web`):** `0` relevant hits resolving `L1007`.
