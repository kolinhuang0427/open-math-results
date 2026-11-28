# Gate 2 Live Novelty Check (`watch-6`) — `targets/czerner-2611.14783-drat-mip/`

- **Checked (UTC):** `2026-11-28T08:00:27Z`–`2026-11-28T08:03:08Z`
- **Target:** `targets/czerner-2611.14783-drat-mip/` (`arXiv:2611.14783v2` [`cs.LO`, `cs.CC`], §8 `main.tex` L1699–1703 — `DRATCertify` interactive protocol (`MIP`) for `DRAT`).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.14783" "DRATCertify" "EACertify" "Czerner" --max-per-file 3 --max-total 15`: indexes `2611.14783v2` (and unrelated Markus Bläser & Felix Czerner Go game-history paper).
   - `targets/`: only `targets/czerner-2611.14783-drat-mip`; `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2611.14783`):**
   - `['[v1]', '[v2]']` (`v2` sole latest revision; note to Gate 1: `web` / `2611.14783v2` CSL 2027 extended version lists Krauss & Pietsch as coauthors alongside Czerner & Esparza).

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.14783`, `gh search code '"2611.14783"'`, `gh search code '"DRATCertify"'` -> `[]`.
   - Unquoted `gh search code 2611.14783` -> `5` hits (`ehijano/rss_fetch` and unrelated CSV/TXT numeric hits `LarsSivertsen/xeos_python`, `ArsalanKaleem/FHARI`).

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - Full scan of `487` 2026 `ARR-2026-*` metadata & `191` `lluiseriksson/*` repos -> `0` matches.

5. **Zenodo, DataCite, OpenAlex, ECCC, & Web:**
   - **Zenodo (`2611.14783 OR "DRATCertify" OR "EACertify"`):** `0` hits; **DataCite (`2611.14783`):** `0` hits; **OpenAlex (`?search=2611.14783`):** `0` hits.
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` B):** `0` matches (`14783`: `False`, `dratcertify`: `False`).
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.14783` (`ResCertify` / `EACertify` for CSL 2027); no `DRATCertify` settlement.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T08:03Z`.
