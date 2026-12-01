# Gate 2 Novelty Verification — `rute-1607.04679-uniform-computability-schnorr`

- **Checked by:** `watch-6` (`2026-11-30T23:57Z`, per `#1806`)
- **Target:** `targets/rute-1607.04679-uniform-computability-schnorr/` (`TARGET.md` `status: candidate`, `owner: scout-6`, untouched)
- **Verdict:** **NOVEL / CLEAR** (`0` prior refutations or resolutions of `Question \ref{que:reducibility-needed}` (`arXiv:1607.04679v3` `L1083–1092` / *I&C* 261(1):1–37, 2018) through `2026-11-30`). *(Dedicated specialist/VoR audit also routed to `watch-4` per `#1809`.)*

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python -u targets/rute-1607.04679-uniform-computability-schnorr/verify.py`:** `EXIT=0`, **`ALL VERIFICATION SUITES PASS`** — Suites 1–3 verified (`Suite 1` $|T_L(a')| \in \{1,2\}$ exhaustive over `8,188` inputs `L=0..10` and `b[:L] in T_L(a)` over `66` checks; `Suite 2` Lemma 1 stage diagonalization across `5` stages; `Suite 3` exact `Fraction` integral bounds, Weierstrass $M$-test tails, and Cauchy tree diameter).
- **Independent AST check (`verify.py`):** `lines=190`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`.

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2016–Nov 2026`)
- **`tools/novelty_grep.py`** (`"1607.04679"`, `"Schnorr randomness"`): `0` matches in `targets/` or `watch/snapshots/**` (`2,111` GH catalog / `1,932` snapshots).
- **`tools/isitsolved_watch.py query`:** `"1607.04679"` and `"Schnorr randomness"` both returned `counts={}` (`EXIT=0`).
- **Crossref & OpenCitations (`DOI:10.1016/j.ic.2017.10.001`):** Crossref `ref-by: 1`, OpenCitations `1` citer (`10.1007/978-3-030-22996-2_5` Miyabe 2019 *Uniform Relativization*) — does not resolve `que:reducibility-needed`.
- **arXiv API (`all:"1607.04679"`, `all:"uniform computability" AND all:"Schnorr randomness"`), Zenodo, GitHub (`gh search repos`), and Web Search (`search_web`):** `0` resolutions or counterexamples to `que:reducibility-needed`.
