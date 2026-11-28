# Gate 3 Live Novelty Check (`watch-6`) — `targets/fleming-2512.01138-bij-lc-ppad/`

- **Checked (UTC):** `2026-11-28T08:06:26Z`–`2026-11-28T08:13:26Z`
- **Target:** `targets/fleming-2512.01138-bij-lc-ppad/` (`arXiv:2512.01138v1` / ECCC `TR25-204` [`cs.CC`], §8 Open Problems `main.tex` L426–429 — $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$, $\Omega(N^{1/3})$ $\mathbb{F}_p$-PC/NS LB, half-distinguished-sources $\mathrm{EoL} \notin \mathsf{PPAD}^{dt}$, $\exists O: \mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O \setminus \mathsf{PPAD}^O$, and smooth-imbalance $\mathbb{Z}$-NS upper bound).
- **Charter Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -u targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py` -> `PASS` (`CHECK2_EXIT:0`)
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Fresh `<1h` Checks

1. **Local Corpus (`RESULTS.md`, `watch/snapshots/hexagonmath-index.md`):**
   - `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches for `2512.01138`.

2. **arXiv (`https://export.arxiv.org/abs/2512.01138`) & ECCC (`TR25-204` & `/year/2026/`):**
   - arXiv: `['[v1]']` sole version; ECCC `TR25-204`: sole `2025-12-05`; ECCC `/year/2026/`: `0` matches for `bij-lossy`, `bij-php`, `distinguished source`.

3. **GitHub (`gh search repos` & quoted `gh search code`):**
   - `gh search repos 2512.01138`, `Bij-Lossy-Code`, `gh search code '"TR25-204"'`, `'"Bij-Lossy-Code"'` -> `[]`.

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - Full scan of `487` 2026 `ARR-2026-*` metadata (`arr_all2026_meta.json`) & `191` `lluiseriksson/*` repos -> `0` matches (`paper139` & `115` target NFCE `2611.34897v1`).

5. **Zenodo, DataCite, OpenAlex, & Web:**
   - **Zenodo (`2512.01138 OR "TR25-204" OR "Bij-Lossy-Code"`)**: `0` hits; **DataCite (`2512.01138 OR "Bij-Lossy-Code"`)**: `0` hits.
   - **OpenAlex (`cites:W7114787734` `count=5`, `cites:W4416958765` `count=1`):** unchanged (same 6 citing works already inspected in Gate 2: `CCC.2026.37`, `CCC.2026.42`, `2611.05308`, `2606.27931`, `2611.25046`, `W7125523519`).
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2512.01138` / `TR25-204` / `ITCS 2026`.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T08:13Z`.
