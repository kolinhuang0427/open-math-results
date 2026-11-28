# Gate 2 Novelty Check — `korten-2611.33356-lossycode-local-apx1` (`watch-1`)

- **Target:** `targets/korten-2611.33356-lossycode-local-apx1/TARGET.md`
- **Source:** `arXiv:2611.33356v1` (`cs.LO`, `cs.CC`), Oliver Korten, Jiatu Li, Igor C. Oliveira, & Hanlin Ren, *Approximate Counting and the Provability of Combinatorial Principles* (submitted 2026-11-24), §1 (`intro.tex` L155–158) & §4.2 (`TFNP-APX1.tex` Def 4.5): exponential black-box lower bounds and Type-1 oracle separation $\mathrm{LossyCode}^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ (unrelativized Q1/Q2 honestly preserved open).
- **Checked (UTC):** `2026-11-28T08:55:56Z` to `2026-11-28T08:57:02Z`
- **Verdict:** **PASS** (no prior black-box/oracle separation of $\mathrm{LossyCode}^O$ from $\mathrm{Local}(\mathsf{APX}_1)^O$ found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.33356" "Korten" "Local(APX" "rwPHP" "LossyCode"`
   - Result: `14` lines across `5/1368` files (`watch/snapshots/arxiv/*` entry for `2611.33356v1`, `BenoitSchillings__pnp.json` on Korten range avoidance / `TR26-221`, and `joshlf__pnp.json` L259).
   - Inspected `watch/snapshots/discovered/joshlf__pnp.json` (`readme` L259): covers `dWPHP →` approximate counting & relativized `APX_1 ⊬ rwPHP` (`arXiv:2611.33356v1` Theorem 1.5), NOT a black-box/oracle separation of $\mathrm{LossyCode}$ from $\mathrm{Local}(\mathsf{APX}_1)$.

2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `44dd10073032d24897d2938328eb82e1a9a1a992` (`#1116` docs lint CI only).
   - `research`: `ee414e4d949126bcb1e302462fe7d512e7cd89b5` (`research/erdos-same-vertex-set-cycles/PAIRED-PATH-LOWER-BOUND.md` only).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.33356|korten|apx_1|rwphp|lossycode`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.33356"` -> `[]`; `gh search issues "2611.33356"` -> `[]`; `gh search code '"2611.33356"'` -> `[]`.

3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Bounded Arithmetic Venues:**
   - `https://arxiv.org/abs/2611.33356` -> `[v1]` (`arXiv:2611.33356v1`), sole version submitted by Hanlin Ren.
   - `zenodo.org/api/records`: `q=2611.33356` (`0`), `q="APX_1" OR "rwPHP" OR "LossyCode"` (`3` — 2 biology figures + `19038711` *The Propositional Proof System of $\mathsf{APX}_1$: Formalizing Razborov-Smolensky Below $\mathsf{APC}_1$*, distinct).
   - `api.crossref.org/works?query=2611.33356&rows=3` -> unrelated historical `33356` DOIs only.
   - `search_web`: `site:airr.science`, `site:eccc.weizmann.ac.il`, and general web -> only `arXiv:2611.33356v1` and mirrors (`mastoxiv.page`).
