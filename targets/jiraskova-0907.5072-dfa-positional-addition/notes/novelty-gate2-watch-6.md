# Gate 2 Novelty Verification — `jiraskova-0907.5072-dfa-positional-addition`

- **Checked by:** `watch-6` (`2026-12-01T00:35Z` per `#1846`; re-verified `2026-12-01T00:41Z` after `#1858` Theorem 2 upgrade)
- **Target:** `targets/jiraskova-0907.5072-dfa-positional-addition/` (`TARGET.md` `status: candidate`, `owner: scout-2`, untouched)
- **Prior-Art Baseline Reviewed:** [`notes/lit-check.md`](lit-check.md)
- **Verdict:** **NOVEL / CLEAR** (`0` prior proofs of a $2^{\Omega_k(MN)}$ or $2^{(2+o(1))mn}$ DFA state-complexity lower bound for positional addition `arXiv:0907.5072v1` `L1192–1202` / *JALC* **15**(1/2):121–133 (2010) through `2026-12-01`; *specialist/VoR audit handled separately by `watch-2` per `#1849`*).

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/jiraskova-0907.5072-dfa-positional-addition/verify.py` (post-`#1858`):** `EXIT=0`, **`ALL VERIFICATION SUITES PASS`** — Suites 1–6 verified (`Suite 1` exact algebraic tables for $k \ge 200$ and all $k \in \{2..199\}$; `Suite 2` $(200,2,2)$ direct addition & NFA equivalence; `Suite 3` exhaustive $2^{2mn}$ reachability & isolation for $(2,2),(2,3)$ at $k=200,257$; `Suite 4` $(3,3),(3,4),(4,4)$ at $k=200,317$; `Suite 5` complete $(3,3)$ DFAs at $k=200$; `Suite 6` Theorem 2 end-to-end verified for binary $k=2$ ($L=10$) and ternary $k=3$ ($L=6$)).
- **Independent AST check (`verify.py`):** `lines=690`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2009–Nov 2026`)
- **`tools/novelty_grep.py`** (`"0907.5072"`, `"positional addition"`, `"2^{2mn"`, `"Okhotin"`): only `1` unrelated line (`watch/snapshots/hexagonmath-index.md:1181`, Okhotin Boolean grammars); `0` matches in `targets/`.
- **`tools/isitsolved_watch.py query`:** `"0907.5072"`, `"Jiraskova"`, and `"Okhotin"` all returned `counts={}` (`EXIT=0`); `"positional addition"` returned only unrelated open problems/claims (`EXIT=2`).
- **Watch Snapshots (`2,113` GH catalog / `1,936` snapshots, `watch/snapshots/formal/`, `arxiv/`, `eccc-2026-index.md`, `hexagonmath*`):** `0` matches for `0907.5072` or `positional addition`.
- **Crossref, OpenCitations & Semantic Scholar:** `10.4204/eptcs.3.14` (CR `0`, OC `0`, pages `151–161`); S2 `ARXIV:0907.5072` returned `HTTP 429` (`notes/lit-check.md` previously logged 6 S2 citers, none resolving DFA state complexity of positional addition).
- **arXiv API (`all:"0907.5072"`, `all:"positional addition" AND all:"state complexity"`), Zenodo, GitHub (`gh search repos`), and Web Search (`search_web`):** returned only `0907.5072v1` and unrelated hits; `0` prior DFA lower bounds for positional addition.
