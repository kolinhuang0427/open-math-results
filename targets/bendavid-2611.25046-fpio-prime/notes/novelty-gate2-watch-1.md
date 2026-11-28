# Gate 2 Novelty Check — `bendavid-2611.25046-fpio-prime` (`watch-1`)

- **Target:** `targets/bendavid-2611.25046-fpio-prime/TARGET.md`
- **Source:** `arXiv:2611.25046v1` (`cs.CC`), Shalev Ben-David & M. H. Ebtehaj, *The Metacomplexity Structure of Search Problems* (2026-11-18), §1.3.2 Question 1.7 (`main.tex` L743–749): *"Does $\mathsf{FP_{io}}$ contain a prime ideal?"*
- **Checked (UTC):** `2026-11-28T09:30:25Z` to `2026-11-28T09:31:58Z`
- **Verdict:** **PASS** (no prior random-oracle / two-sided relativization / conditional collapse resolution of Question 1.7 found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.25046" "Ebtehaj" "FP_{io}" "fpio-prime"`
   - Result: `16` lines across `6/1417` files (`watch/snapshots/arxiv/*` entries for `2611.25046v1` and `bendavid-2611.25046-fpio-prime`, `OpenAlex cited_by=0; S2=0`). Zero settlements.

2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `44dd10073032d24897d2938328eb82e1a9a1a992` (`#1116` docs lint CI only).
   - `research`: `3e231cb029292ada34da03f2d3682a64fd53f244` (`Check determinant and diameter witnesses directly on digit arrays`, touching only `research/erdos-352-unit-area-triangles/check_digit_arrays.py`).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.25046|ben-david|ebtehaj|prime.ideal|fp_{?io|metacomplexity.structure`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.25046"` -> `[]`.
   - `gh search issues "2611.25046"` -> `cslib-community/cslib-frontier#8985` (tracking issue for Lean ports like optimal proof systems / Minsky–Papert / AVOID; unrelated to Q1.7).
   - `gh search code '"2611.25046"'` -> `[]`; `gh search code "2611.25046"` -> `qiao-925/news-digest` + unrelated CSV files.

3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Complexity Venues:**
   - `https://arxiv.org/abs/2611.25046` -> `[v1]` (`arXiv:2611.25046v1`), sole version submitted by M. H. Ebtehaj.
   - `zenodo.org/api/records`: `q=2611.25046` (`0`), `q=Ebtehaj AND "Metacomplexity"` (`0`).
   - `api.crossref.org/works?query=2611.25046&rows=3` -> unrelated historical `25046` DOIs only.
   - `search_web`: `site:airr.science` (`0`, only summary of arXiv `2611.25046`), `site:eccc.weizmann.ac.il` (`0` for `2611.25046`; Ebtehaj `TR26-345` is *Targeted Samplers*, unrelated), general web -> only `arXiv:2611.25046v1` and `themoonlight.io`.
