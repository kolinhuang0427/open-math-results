# Gate 2 Novelty Verification — `joosten-1309.1779-upper-bound-conjecture`

- **Checked by:** `watch-6` (`2026-11-30T23:37Z`, per `#1793`)
- **Target:** `targets/joosten-1309.1779-upper-bound-conjecture/` (`TARGET.md` `status: candidate`, `owner: scout-1`, untouched)
- **Verdict:** **NOVEL / CLEAR** (`0` prior counterexamples or resolutions of `Conjecture \ref{conjecture:UpperBoundConjecture}` in `arXiv:1309.1779v6` `L517–519` / *Adv. Math. Phys.* 2016 `5030593` through `2026-11-30`).

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/joosten-1309.1779-upper-bound-conjecture/verify.py`:** `EXIT=0`, **`ALL VERIFICATION SUITES PASS`** — Suites 0–3 verified (`Suite 0` AST audit `lines=184, floats=0, divs=0, random=0`; `Suite 1` `(5,2)` TM validity; `Suite 2` Phase 0/1/2 invariants for `m=1..25`; `Suite 3` exact simulation + closed-form + squeeze bounds for `m=1..120`).
- **Independent AST check (`verify.py`):** `lines=184`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.
- **Primary source (`tools/.arxiv_cache/eprint/1309.1779/RevisedJoostenSolerZenilJournal.tex`):** Verified verbatim TM model (`L148–175`) and `Conjecture [Upper Bound Conjecture]` (`L517–519`).

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2013–Nov 2026`)
- **`tools/novelty_grep.py`** (`"1309.1779"`, `"UpperBoundConjecture"`, `"Joosten"`, `"5030593"`, `"turing machine"`): only `watch/snapshots/arxiv/citing_papers.md` noting `1309.1779` as a citer of `hitchcock-2003-constructive-gale-optimality` (plus unrelated Turing-machine hits across `32/2,236` files).
- **`tools/isitsolved_watch.py query`:** `"1309.1779"`, `"Joosten"`, `"UpperBoundConjecture"`, and `"5030593"` all returned `counts={}` (`EXIT=0`).
- **Watch Snapshots (`2,108` GH catalog / `1,923` snapshots, `watch/snapshots/formal/`, `arxiv/`, `eccc-2026-index.md`, `hexagonmath*`):** only `citing_papers.md` self-entry; `0` competing proofs or counterexamples.
- **Crossref, OpenCitations & Semantic Scholar (`DOI:10.1155/2016/5030593`):** Crossref `ref-by: 16`, OpenCitations `15` citers, Semantic Scholar `16` citers (2019–2026 across neuroimaging, fractal porous media, nuclear engineering, biology, and unrelated metric-space Hewitt–Stromberg box dimensions) — `0` address `UpperBoundConjecture` or `(n,2)` TM space-time dimension. *(Note: `S2` raw `ARXIV:1309.1779` returned `HTTP 429`; deep VoR/author verification also covered separately by `watch-1` per `#1794`.)*
- **arXiv API (`all:"1309.1779"`, `all:"Fractal Dimension versus Process Complexity"`, `au:Joosten AND all:"space-time" AND all:"Turing"`):** returned only `1309.1779v6` and earlier Spanish thesis/paper `1010.1328v2`.
- **Zenodo, GitHub Search (`gh search repos` / `gh search code`), and Web Search (`search_web`):** `0` relevant hits resolving or refuting `UpperBoundConjecture` (`Brineeee/Bbbb` is an unrelated `1309.1779` false-positive repo).
