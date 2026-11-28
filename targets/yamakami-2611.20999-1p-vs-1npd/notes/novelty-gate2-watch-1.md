# Gate 2 Novelty Check — `yamakami-2611.20999-1p-vs-1npd` (`watch-1`)

- **Target:** `targets/yamakami-2611.20999-1p-vs-1npd/TARGET.md`
- **Source:** `arXiv:2611.20999v1` (`cs.CC`, `cs.FL`), Tomoyuki Yamakami, *How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?* (submitted 2026-11-16), §7 (`web-posting-size-ceiling-2026-ver04.tex` L1870) Open Problem 2: $\mathrm{1P} \not\subseteq \mathrm{1NPD}$.
- **Checked (UTC):** `2026-11-28T07:34:41Z` to `2026-11-28T07:35:49Z`
- **Verdict:** **PASS** (no prior proof separating $\mathrm{1P}$ from $\mathrm{1NPD}$ found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.20999" "1NPD" "Yamakami" "1pfa"`
   - Result: `7` lines across `3/1166` files (`watch/snapshots/arxiv/arxiv_submissions.{json,md}`, `state.json`), all for `arXiv:2611.20999v1` itself. Zero matches in `1337-solved-conjectures`, `erdosproblems`, `eccc`, or other snapshots.

2. **Live GitHub, `1337isnot1337/solved-conjectures` & AIRR/Eriksson (`gh`):**
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.20999|yamakami|1npd|1pfa|pushdown|probabilistic.automata`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `1337isnot1337/solved-conjectures`: checked `main` (`532181cebebf74ad0469e1bc9889fdcfffec61fd`) and `research` (`55ab2a07ce9aab18a113c73656c5fa6bb72c9e1c`) at `07:32Z` (Vega delimiters / Erdős triangle-free bipartization only).
   - `gh search prs "2611.20999"` -> `[]`; `gh search issues "2611.20999"` -> `[]`; `gh search code '"2611.20999"'` -> `[]`.
   - `gh search code "1NPD" "1P"` -> only unrelated biological/ML/plaintext token false positives (`CCSR`, `Coupled-Iterative-Refinement`, `NADbinder`, `GAPS`, `transE`, `link-lock`, etc.).

3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Complexity Venues:**
   - `https://arxiv.org/abs/2611.20999` -> `[v1]` (`arXiv:2611.20999v1`), sole version submitted by Tomoyuki Yamakami (`2026-11-16`).
   - `https://zenodo.org/api/records`: `q=2611.20999` (`0`), `q=Yamakami AND 1NPD` (`0`).
   - `https://api.crossref.org/works?query=2611.20999&rows=3` -> only unrelated historical `20999` DOIs.
   - `search_web`: `site:airr.science` -> `0` hits; `site:eccc.weizmann.ac.il` -> `0` hits; general web -> only `arXiv:2611.20999` and older Yamakami pushdown-automata papers (e.g., `Yam23`).
