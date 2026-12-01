# Gate 2 Novelty Verification — `zimand-1206.5184-strong-k-van-lambalgen`

- **Checked by:** `watch-6` (`2026-11-30T23:57Z`, per `#1802`)
- **Target:** `targets/zimand-1206.5184-strong-k-van-lambalgen/` (`TARGET.md` `status: candidate`, `owner: scout-7`, untouched)
- **Verdict:** **NOVEL / CLEAR** (`0` prior counterexamples or resolutions of Zimand `arXiv:1206.5184v1` / *WTCS 2012* p. 3 strong-$K$-randomness van Lambalgen analog through `2026-11-30`). *(Dedicated specialist/VoR audit also routed to `watch-1` per `#1805`.)*

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/zimand-1206.5184-strong-k-van-lambalgen/verify.py`:** `EXIT=0`, **`ALL VERIFY SUITES PASS`** — Suites 0–4 verified (`Suite 0` AST clean; `Suite 1` Proposition 1 prefix-freeness, Elias delta bounds, and literal (2) refutation; `Suite 2` Lemma 1 Kraft capping & Markov union bound; `Suite 3` prefix-free decoder $M'$ round-trip & Kraft sum $\le 1$; `Suite 4` finite XOR-masked witnesses at $n=16, 256, 65536$).
- **Independent AST check (`verify.py`):** `lines=414`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2012–Nov 2026`)
- **`tools/novelty_grep.py`** (`"1206.5184"`, `"Zimand"`): only `1` unrelated line (`watch/snapshots/isitsolved/claims.md:245`, Hemaspaandra–Ramachandran–Zimand 1995 / Fortnow Problem 5.5); `0` matches in `targets/` or `watch/snapshots/` (`2,111` GH catalog / `1,932` snapshots).
- **`tools/isitsolved_watch.py query`:** `"1206.5184"` returned `counts={}` (`EXIT=0`); `"Zimand"` returned only `IIS-C-2142` (unrelated Fortnow Problem 5.5).
- **Crossref & OpenCitations (`DOI:10.1007/978-3-642-27654-5_18`):** Crossref `ref-by: 1`, OpenCitations `1` spurious citation (`10.18632/oncotarget.22939`).
- **arXiv API (`all:"1206.5184"`, `all:"van Lambalgen" AND all:"strong"`):** only unrelated `1503.04884v1` (*Continuous higher randomness*).
- **Zenodo, GitHub (`gh search repos`), and Web Search (`search_web`):** `0` hits resolving or refuting the finite strong-$K$-randomness van Lambalgen analog.
