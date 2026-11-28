# Gate 2 Novelty Check — `hirahara-2611.26273-keep-all-but-one` (`watch-1`)

- **Target:** `targets/hirahara-2611.26273-keep-all-but-one/TARGET.md`
- **Source:** `arXiv:2611.26273v1` (`cs.CC`), Shuichi Hirahara, Bingkai Lin, Yuwei Liu, & Kazuki Ogitsuka, *Deterministic Parameterized Inapproximability of the Shortest Vector and Minimum Distance Problems* (2026-11-19), §1.4 (`intro.tex` L444) & Lemma 2.5 (`lem:keep-all-but-one`, `prelim.tex` L341–353): constructive `ZPP` and deterministic `FPT` algorithms (`ZPP` $\mathrm{poly}(n,\Delta,\deg f_n,S,\log Q)$ and deterministic $\mathrm{poly}(Q,n,\Delta,\deg f_n,S)$ beating $Q^n$, with EC barrier noted for det. $\mathrm{poly}(\log Q)$).
- **Checked (UTC):** `2026-11-28T09:20:24Z` to `2026-11-28T09:21:17Z`
- **Verdict:** **PASS** (no prior constructive algorithm for `lem:keep-all-but-one` found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.26273" "lem:keep-all-but-one" "keep-all-but-one" "Hirahara"`
   - Result: `12` lines across `5/1417` files (`watch/snapshots/arxiv/*` entry for `2611.26273v1` itself + `BenoitSchillings__pnp.json` OWF/meta-complexity note). Zero settlements.

2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `44dd10073032d24897d2938328eb82e1a9a1a992` (`#1116` docs lint CI only).
   - `research`: `f9675975d8e27637dfe051beaac0cc76a12eb740` (`erdos-same-vertex-set-cycles` only).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.26273|hirahara|keep-all-but-one|hensel|moment.curve`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.26273"` -> `[]`; `gh search issues "2611.26273"` -> `[]`; `gh search code '"2611.26273"'` -> only `rainwangphy/TCSScholar` daily JSON feed (`site/daily/2026-11-19.json`).

3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Complexity Venues:**
   - `https://arxiv.org/abs/2611.26273` -> `[v1]` (`arXiv:2611.26273v1`), sole version submitted by Kazuki Ogitsuka.
   - `zenodo.org/api/records?q=2611.26273` -> `0`.
   - `api.crossref.org/works?query=2611.26273&rows=3` -> unrelated historical `26273` DOIs only.
   - `search_web`: `site:airr.science` (`0`), `site:eccc.weizmann.ac.il` (`0` for `2611.26273`), general web -> only `arXiv:2611.26273v1` and `bsky.app` announcement.
