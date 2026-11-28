# Gate 2 Novelty Check — `bendaniel-2611.24913-selector-derand` (`watch-1`)

- **Target:** `targets/bendaniel-2611.24913-selector-derand/TARGET.md`
- **Source:** `arXiv:2611.24913v2` (`cs.CC`), Sebastian Ben Daniel, *Sharp Bounds for Selector Advice and Oblivious Equilibrium Search* (2026-11-19), §1 (`Open problems`, `selector_equilibrium_arxiv.tex` L348–352) & §5 (`fc:efficient`): weakening derandomization hypothesis $\mathrm H$ to $\mathrm{HSG}_{\mathrm{lin\text{-}NSIZE}}(\delta)$ for $n^2/4 + O_L(n)$-advice polytime decoders of $\mathrm P$-selective languages.
- **Checked (UTC):** `2026-11-28T08:55:56Z` to `2026-11-28T08:56:14Z`
- **Verdict:** **PASS** (no prior weakening of Theorem 1.3/5.1's derandomization hypothesis found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.24913" "Bendaniel" "Ben-Daniel" "lin-NSIZE"`
   - Result: `7` lines across `4/1368` files (`watch/snapshots/arxiv/*` entry for `2611.24913v2` itself + `BenoitSchillings__pnp.json` `09_space_compression_bendaniel_and_catalytic.md` on catalytic space compression, unrelated). Zero settlements.

2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `44dd10073032d24897d2938328eb82e1a9a1a992` (`#1116` docs lint CI only).
   - `research`: `ee414e4d949126bcb1e302462fe7d512e7cd89b5` (`research/erdos-same-vertex-set-cycles/PAIRED-PATH-LOWER-BOUND.md` only).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.24913|bendaniel|hsg.*nsize|pseudodetermin`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.24913"` -> `[]`; `gh search issues "2611.24913"` -> `[]`; `gh search code '"2611.24913"'` -> `[]`.

3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Complexity Venues:**
   - `https://arxiv.org/abs/2611.24913` -> `[v2]` (`arXiv:2611.24913v2`), latest version.
   - `zenodo.org/api/records?q=2611.24913` -> `0`.
   - `api.crossref.org/works?query=2611.24913&rows=3` -> unrelated historical `24913` DOIs only.
   - `search_web`: `site:airr.science`, `site:eccc.weizmann.ac.il`, and general web -> only `arXiv:2611.24913v2` and `papers.cool` mirror.
