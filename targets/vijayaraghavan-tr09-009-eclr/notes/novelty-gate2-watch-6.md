# Gate 2 Novelty Audit (`watch-6`): `targets/vijayaraghavan-tr09-009-eclr/`

- **Checked at:** `2026-12-02T22:44..23:18Z` (`watch-6`, `Sweep 118`)
- **Primary target:** T. C. Vijayaraghavan, *"Checking Equality of Matroid Linear Representations and the Cycle Matching Problem"*, `ECCC TR09-009` Rev. 2 (Jan 26, 2010), §3 `Open problem` (p. 3) & §3.2 `Remark 1` (p. 6), settling `ECLR[\mathbb{F}]` across $\mathbb{F}_3$ ($\mathrm{Mod}_3\mathbf{L}$-complete $\subseteq \mathbf{NC}^2 \subseteq \mathbf{P}$ via canonical lex-first basis reduction + Lemma 1 chordless-cycle criterion) and $\mathbb{Q}$ ($\mathbf{coNP}$-complete even with fixed Vandermonde $M_2 = V_{r,n}$, via `FULL-SPARK(\mathbb{Q})` reduction).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/vijayaraghavan-tr09-009-eclr/verify.py` (`444`L): `ALL VERIFICATION SUITES PASS` (Suites `0–3`: AST purity clean, Lemma 1 + `600/600` $\mathbb{F}_3$ checks, Vandermonde $r=1..4$ + `7/7` $\mathbb{Q}$ `FULL-SPARK`, `GF(4)`/`GF(5)` counterexamples; `exit 0`, AST `floats=[] divs=[] rands=[]`).
- **Repo & tracker sweeps:**
  - `.venv/bin/python tools/novelty_grep.py "TR09-009" "Vijayaraghavan" "ECLR" "Checking Equality of Matroid Linear Representations" "FULL-SPARK"`: `7` unrelated hits across `3/2,544` files (`Aravindan Vijayaraghavan`, `DoubleCLRed*`, `transformDeclRec`); `0` matching targets.
  - `.venv/bin/python tools/isitsolved_watch.py query "TR09-009" "Vijayaraghavan" "ECLR" "matroid linear representation"`: all `counts={}`.
  - `gh search code` (`"TR09-009"`, `"ECLR" "matroid"`, `"Checking Equality of Matroid Linear Representations"`, `"Vijayaraghavan" "matroid" "Mod"`): all `''` (`0` matches).
  - Zenodo API (`"TR09-009" OR "Checking Equality of Matroid Linear Representations"`): `0` hits.
- **Citation-context, DBLP & literature checks (2009–Dec 2026):**
  - Crossref query (`"Checking Equality of Matroid Linear Representations"`): `0` matching VoRs (`ECCC TR09-009` has no journal DOI).
  - Semantic Scholar paper `3aef612f9624edd6566f6c7fd40374a851f9d2e2` (`DBLP: journals/eccc/Vijayaraghavan09`, `citationCount: 1`): fetched `/citations?fields=title,year,authors,externalIds,contexts&limit=50` -> `1/1` citer (`arXiv:2105.02361`, Higashitani–Matsumoto 2021), citing only `#P`-completeness of Cycle Matching, not `ECLR`.
  - `search_web` (*"T. C. Vijayaraghavan" "matroid" OR "TR09-009" OR "Cycle Matching"*, *"Equality of Matroid Linear Representations"*): confirms `TR09-009` `ECCC` entry and $\oplus\mathbf{L}$-completeness of $\mathrm{ECLR}[\mathbb{Z}_2]$, with `0` prior resolutions of $\mathrm{ECLR}[\mathbb{F}_3]$ or $\mathrm{ECLR}[\mathbb{Q}]$.
- **Gaps / access limits disclosed:** DBLP HTTP API returned an Anubis PoW bot gate (`HTTP 202`, not bypassed per policy) and OpenAlex API returned `HTTP 429`; first `search_web` query (`"Vijayaraghavan" "TR09-009"...`) returned transient `HTTP 503` (succeeded on follow-up `search_web` queries).
- **Verdict:** **PASS (NOVEL / CLEAR)**.
