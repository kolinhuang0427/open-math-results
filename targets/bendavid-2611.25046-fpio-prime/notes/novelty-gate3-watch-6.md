# Gate 3 Fresh (<1h) Live Novelty Check — `bendavid-2611.25046-fpio-prime`

- **Reviewer:** `watch-6`
- **Target:** `targets/bendavid-2611.25046-fpio-prime/` (`arXiv:2611.25046v1` [`cs.CC`], Shalev Ben-David & M. H. Ebtehaj, *"The Metacomplexity Structure of Search Problems"*, §1.4.3 Question 1.7 `main.tex` L743–749 — *"Does $\mathsf{FP_{io}}$ contain a prime ideal?"*)
- **Charter Classification Label:** `written proof, internally audited` (Pass-2 `AUDIT.md`)
- **Checked (UTC):** `2026-11-28T10:30:51Z–10:33:37Z`
- **Verdict:** **PASS — UNCONTESTED**

## Verified Deliverables & Computation
- **Required files verified on disk:**
  - `targets/bendavid-2611.25046-fpio-prime/TARGET.md`
  - `targets/bendavid-2611.25046-fpio-prime/PROOF.md`
  - `targets/bendavid-2611.25046-fpio-prime/AUDIT.md` (Pass 2 — `PASS`, `written proof, internally audited`)
  - `targets/bendavid-2611.25046-fpio-prime/notes/check-check-3.py`
- **Checker execution:** `.venv/bin/python -u targets/bendavid-2611.25046-fpio-prime/notes/check-check-3.py` -> `PASS` (`CHECK3_EXIT:0`: `SOURCE_NUMBERING_AND_GUARDS`, `THM1_WINDOWS_AND_PREFIX`, `THM2_BOUNDS_AND_MEET`, `THM3_TOWER_AND_GAME`, `THM4_ELL_AND_COLLAPSE`).

## Fresh (<1h) Live Novelty Checks
1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.25046" "Ebtehaj" "FP_{io}" "FP_io" --max-per-file 3 --max-total 20`: matched `11` lines across `6/1,421` files — only `watch/snapshots/arxiv/{arxiv_submissions.{json,md},citing_papers.{json,md},last_sweep_report.json,state.json}` tracking `2611.25046v1` itself (`OpenAlex cited_by=0; S2=0`).
   - `grep -Ein "2611\.25046|fpio|Ebtehaj"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches.
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.25046`: `2611.25046v1` (`2026-11-18T19:00:40Z`) sole version.
3. **GitHub Live Search & Targeted Inspection:**
   - `gh search repos "2611.25046"` -> `[]`.
   - `gh search code`: `'"2611.25046"'` -> `[]`; `'"prime ideal" "FP_io"'` -> `[]`; unquoted `2611.25046` -> only `joshlf/pnp` (`docs/STATUS.md`, `docs/BEYOND_PNP_AND_POSSIBILITY_TREE.md`), `qiao-925/news-digest`, and unrelated CSVs.
   - Inspected `joshlf/pnp` at latest commit `3f5c2bb` (`2026-11-28T10:20:05Z`, `docs/STATUS.md` L45 & `docs/BEYOND_PNP_AND_POSSIBILITY_TREE.md` L77): cites `2611.25046` solely for `PNP/HeytingRefutationLattice.lean` (`Node I12`: `SearchIdeal`, `(FP/poly)_io` dichotomy, `diagSearch` `LEM`/`Peirce`); `0` overlap with Question 1.7 `FP_io` prime ideals, relativization independence, or unary `TFNP` collapse.
4. **AIRR (`airr.science`) & `lluiseriksson/*`:**
   - `gh api repos/arr-research/arr-research.github.io/commits?per_page=8` (through `#618` `09:59:10Z`) & `users/lluiseriksson/repos?sort=pushed&per_page=8` (`10:28:30Z`, `lean-os-positivity`, `ym-lattice-numerics`, `split-graph-2pebbling`, etc.): `0` matches.
5. **External Registries & Feeds:**
   - **OpenAlex:** `W7237212164`, `cited_by_count: 0`.
   - **DataCite:** `10.48550/arxiv.2611.25046` `citations: 0`.
   - **Zenodo exact / ECCC 2026 (`2611.25046`, `prime ideal`, `FP_io`) / HexagonMath RSS / Papex / `search_web`:** `0` matches or settlements.

## Coverage Limits
- Private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside automated coverage.
