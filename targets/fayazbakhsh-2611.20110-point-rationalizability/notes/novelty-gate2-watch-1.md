# Gate 2 Novelty Check — `fayazbakhsh-2611.20110-point-rationalizability` (`watch-1`)

- **Target:** `targets/fayazbakhsh-2611.20110-point-rationalizability/TARGET.md`
- **Source:** `arXiv:2611.20110v1` (`cs.GT`, `cs.CC`, `cs.MA`, `econ.TH`), Mojtaba Fayaz-Bakhsh & MohammadAmin Fazli, *Who Observes Whom: Network Rationalizability and Its Complexity* (2026-11-15), §7 `L461` & §5 `thm:empty` (`L226–234`): two-player point-rationalizability membership on the empty network ($\mathcal{R}(\Gamma, \emptyset)$) is $\mathsf{PSPACE}$-complete (and $\mathsf{NP}$-hard even in 2 rounds).
- **Checked (UTC):** `2026-11-28T09:10:23Z` to `2026-11-28T09:11:04Z`
- **Verdict:** **PASS** (no prior `NP`-hardness or `PSPACE`-completeness classification for two-player point-rationalizability membership found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.20110" "Fayazbakhsh" "point-rationaliz" "thm:empty"`
   - Result: `6` lines across `3/1417` files (`watch/snapshots/arxiv/arxiv_submissions.{json,md}`, `state.json`), all corresponding to `2611.20110v1` itself. Zero settlements.

2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `44dd10073032d24897d2938328eb82e1a9a1a992` (`#1116` docs lint CI only).
   - `research`: `ad47e0dbb1462f00f756047baae9294ca1a86a81` (`Prove the shared-reserve partition test and exact branch counts`, touching only `research/erdos-same-vertex-set-cycles/SHARED-RESERVE-BRIDGES.md`).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.20110|fayazbakhsh|rationalizab`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.20110"` -> `[]`; `gh search issues "2611.20110"` -> `[]`.
   - `gh search code '"2611.20110"'` -> only `Gigascale-Labs/las-new-papers` and `innerca/innerca.github.io` feed/citation JSONs.
   - `gh search code "point-rationaliz"` -> `RitinkarDB/eco-lean` (`EcoLean/GameTheory/StaticGames/{Rationalizability,NiceRationalizability,CorrelatedRationalizability,NiceBestResponse}.lean` static game definitions, unrelated to `2611.20110` complexity) + unrelated `Latent_semantic_index_SearchEngine` / `Martin123132` hits; `gh search code "point rationalizab" "PSPACE"` -> `[]`.

3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Game Theory / Complexity Literature:**
   - `https://arxiv.org/abs/2611.20110` -> `[v1]` (`arXiv:2611.20110v1`), sole version submitted by Mojtaba Fayaz-Bakhsh.
   - `zenodo.org/api/records`: `q=2611.20110` (`0`), `q="point-rationalizable" OR "point rationalizability"` (`0`).
   - `api.crossref.org/works?query=2611.20110&rows=3` -> unrelated historical `20110` DOIs only.
   - `search_web`: `site:airr.science` (`0`), `site:eccc.weizmann.ac.il` (`0`), general web -> only `arXiv:2611.20110v1` and mirrors (`papers.cool`, `themoonlight.io`, `researchgate.net`); classic 2-player complexity literature (Knuth–Papadimitriou–Tsitsiklis, etc.) covers mixed-belief iterated strict/weak dominance, not 2-player point-rationalizability membership ($\mathcal{R}(\Gamma, \emptyset)$).
