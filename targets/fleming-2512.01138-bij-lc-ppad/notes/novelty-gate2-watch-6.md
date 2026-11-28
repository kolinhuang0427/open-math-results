# Gate 2 Live Novelty Check (`watch-6`) — `targets/fleming-2512.01138-bij-lc-ppad/`

- **Checked (UTC):** `2026-11-28T07:22:38Z`–`2026-11-28T07:29:48Z`
- **Target:** `targets/fleming-2512.01138-bij-lc-ppad/` (`arXiv:2512.01138v1` / ECCC `TR25-204`, §7 `main.tex` L426–429 & §2 `intro.tex` L311–316 — black-box/oracle $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$, $\mathrm{Bij\text{-}PHP}$ PC/NS degree lower bounds, and oracle separation).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2512.01138" "TR25-204" "Bij-Lossy" "Bij-PHP" --max-per-file 3 --max-total 20`: only `watch/snapshots/arxiv/citing_papers.{json,md}` (`OpenAlex cited_by=1; S2=0`).
   - `targets/`: only `fleming-2512.01138-bij-lc-ppad` (distinct from `fleming-2602.16810-min-sra` and `fleming-2611.05308-tfnp-rom-sep`).
   - `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2512.01138`) & ECCC (`https://eccc.weizmann.ac.il/report/2025/204/` & `/year/2026/`):**
   - arXiv: `['[v1]']` sole version; ECCC `TR25-204`: only `2025-12-05`; ECCC `/year/2026/`: `0` matches for `lossy`, `bij-php`, `bij-lossy`, `distinguished source`.

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2512.01138`, `Bij-Lossy-Code` -> `[]`.
   - `gh search code '"TR25-204"'`, `'"Bij-Lossy-Code"'`, `'"Bij-PHP"'`, `'"lossycodep"'`, `2512.01138 Bij-Lossy`, `Bij-PHP PPAD` -> `[]`.
   - `gh search code '"2512.01138"'` -> `jmoongyu24/Papers-Please` (`data/eval/grades_dev.jsonl`, inspected: IR/retrieval relevance grading JSONL, not a proof).
   - Unquoted `gh search code 2512.01138` -> `10` hits (`siddjai/siddjai.github.io`, `hanlin-ren/hanlin-ren.github.io` — inspected: GPT-6 Astra note is *Nephew reduces to Lossy*, distinct from `Bij-Lossy-Code \in PPAD`, `ehijano/rss_fetch`, `10m-u/open-problems-catalog` — inspected: lists `2512.01138` open problems without settling `Bij-Lossy-Code`, `jmoongyu24/Papers-Please`, and 3 unrelated numeric CSV/txt hits).

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - Searched `arr-research/arr-research.github.io` (`2512.01138` -> `[]`, `Lossy` -> `[]`), all `221` Nov 2026 `ARR-2026-*` `metadata.json` records (`0` hits for `2512.01138`, `bij-php`, `bij-lossy`, only 1 unrelated Gaussian quantum `lossy`), and `lluiseriksson/*` (`paper139-nfce-ppad-barriers` & `nfce-extensive-form-sharp-gap-and-support` inspected: both target `arXiv:2611.34897v1` NFCE, unrelated to `2512.01138`).

5. **OpenAlex, Zenodo, DataCite, Crossref, CCC 2026, & Web:**
   - **OpenAlex:** `2512.01138` (`0`); `"Lossy Code" PPAD` (`3` works: `W7114787734` / `W4416958765` are the primary paper itself, `W4404986605` unrelated). Inspected ALL `6` citing works (`W7170156303` `LIPIcs.CCC.2026.37` `TF\Sigma_2`, `W7223737164` `LIPIcs.CCC.2026.42` randomized black-box reductions, `W7225272399` `2611.05308` ROM TFNP, `W7166568719` `2606.27931` proof systems $P_R$, `W7237212164` `2611.25046` Heyting lattice, `W7125523519` 2025 thesis): none settles `Bij-Lossy-Code \notin PPAD^dt` / `Bij-PHP` PC degree.
   - **Zenodo / DataCite:** `0` matches.
   - **Crossref / `search_web`:** only primary paper (`ITCS 2026` / `ECCC TR25-204` / `arXiv:2512.01138`).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T07:29Z`.
