# Gate 2 Novelty Check — `czerner-2611.14783-drat-mip` (`watch-1`)

- **Target:** `targets/czerner-2611.14783-drat-mip/TARGET.md`
- **Source:** `arXiv:2611.14783v2` (`cs.LO`), *A Multi-Prover Interactive Protocol for Certification of Resolution Refutations* (live arXiv lists Philipp Czerner, Adrian Krauss, Josia Pietsch, & Javier Esparza), §8 (`Conclusion`, `main.tex` L1699–1703): interactive certification systems (`MIP`) for `DRAT` proofs.
- **Checked (UTC):** `2026-11-28T08:00:23Z` to `2026-11-28T08:01:50Z`
- **Verdict:** **PASS** (no prior `MIP`/`EACertify` certification protocol for `DRAT` found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.14783" "DRATCertify" "EACertify" "Czerner"`
   - Result: `9` lines across `3/1366` files (`watch/snapshots/arxiv/arxiv_submissions.{json,md}`, `state.json`), corresponding to `2611.14783v2` itself and an unrelated Go paper by Felix Czerner. Zero settlements.

2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `8e9701f6a35f94d815e747be27ff83c564228628` (docs lint `#1111` only).
   - `research`: `db13dcf277694ceaebf684e1fdf1aeffb01ca003` (`erdos-same-vertex-set-cycles` only).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.14783|czerner|drat|eacertify`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.14783"` -> `[]`; `gh search code '"2611.14783"'` -> `[]`; `gh search code "DRATCertify"` -> `[]`; `gh search code "EACertify"` -> only unrelated tokens (`AndroidSecurity`, `LispPL` `ISEACertifyOptions`, `dqbf`, etc.).

3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Complexity/Verification Venues:**
   - `https://arxiv.org/abs/2611.14783` -> `[v2]` (`arXiv:2611.14783v2`), latest version (`Submission history` from Adrian Krauss). *(Note for Gate 1: live arXiv authors are Philipp Czerner, Adrian Krauss, Josia Pietsch, Javier Esparza, whereas `TARGET.md` L4 lists Maximilian J. F. J. Hübner and Roland Guttenberg.)*
   - `zenodo.org/api/records`: `q=2611.14783` (`0`), `q="DRAT" AND ("MIP" OR "EACertify")` (`1` unrelated Latin rectangles dataset `8151905`).
   - `api.crossref.org/works?query=2611.14783&rows=3` -> `[]`.
   - `search_web`: `site:airr.science`, `site:eccc.weizmann.ac.il`, and general web -> only `arXiv:2611.14783` (`ResCertify` / `EACertify` for plain resolution / RUP) itself; `0` prior `MIP` protocols for `DRAT`.
