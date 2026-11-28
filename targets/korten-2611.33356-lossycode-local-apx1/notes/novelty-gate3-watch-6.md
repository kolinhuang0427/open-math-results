# Gate 3 Live Novelty Check (`watch-6`) — `targets/korten-2611.33356-lossycode-local-apx1/`

- **Checked (UTC):** `2026-11-28T09:18:18Z`–`2026-11-28T09:19:17Z`
- **Target:** `targets/korten-2611.33356-lossycode-local-apx1/` (`arXiv:2611.33356v1` [`cs.LO`, `cs.CC`], Korten–Li–Oliveira–Ren, §1 `intro.tex` L155–158 & §4.2 `TFNP-APX1.tex` Def 4.5 — $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$ for all $O$, exponential black-box LBs $2^{n/9}$ / $2^{n/11}$, and Type-1 oracle $O=(f,g)$ with $\mathrm{LossyCode}^O, \mathrm{WeakPigeon}^O, \mathrm{Local}(\mathsf{APX}_1^*)^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$; unrelativized Q1/Q2 open).
- **Charter Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -u targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.py` -> `PASS` (`CHECK3_EXIT:0`)
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Fresh `<1h` Checks

1. **Local Corpus (`RESULTS.md`, `watch/snapshots/hexagonmath-index.md`):**
   - `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches for `2611.33356`.

2. **arXiv (`https://export.arxiv.org/abs/2611.33356`) & ECCC (`https://eccc.weizmann.ac.il/year/2026/`):**
   - arXiv: `['[v1]']` sole version (no `v2+` revision); ECCC (`317,661` B): `0` matches (`33356`: `False`, `apx_1`: `False`).

3. **GitHub (`gh search repos`, `gh search code`, & live `joshlf/pnp` commit check):**
   - `gh search repos 2611.33356`, `gh search code '"2611.33356"'` -> `[]`.
   - `joshlf/pnp` (`pushed_at: 2026-11-28T09:18:39Z`) latest commit inspected (`Level-14`: `HeytingFPBinaryBridge`, `UniversalMachineNKt`, `AC02FregeWRPBarrier`, `TreeEvalCatalyticSpace`) — unrelated to `LossyCode` vs `Local(APX_1)` (`ProbabilisticBoundedArithmeticAPX1.lean` covers `APX_1 ⊆ APC_1` & `APX_1 ⊬ rwPHP` only).

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `arr-research/arr-research.github.io` (`pushed_at: 2026-11-28T09:17:42Z`) latest commits through `#615` (`ARR-2026-4QVFJ65VWT9H5B8E` Quantum Entropic Metric Geometry) + all `487` 2026 `ARR-2026-*` metadata + `192` `lluiseriksson/*` repos -> `0` matches.

5. **Zenodo, DataCite, OpenAlex, & Web:**
   - **Zenodo (`2611.33356`):** `0` hits; **DataCite (`2611.33356`):** `0` hits.
   - **OpenAlex (`W7240104957`):** `2026-11-24`, `cited_by_count: 0`.
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`LICS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.33356` itself.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T09:19Z`.
