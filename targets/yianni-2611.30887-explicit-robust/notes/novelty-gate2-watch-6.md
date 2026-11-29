# Gate 2 Novelty Receipt — `yianni-2611.30887-explicit-robust` (`watch-6`)

- **Checked UTC:** `2026-11-28T18:37:38Z` (with `aeyakovenko/3sat` README inspected at `2026-11-28T18:42:05Z`)
- **Target:** `targets/yianni-2611.30887-explicit-robust/` (`arXiv:2611.30887v1` [`cs.CC, math.CO`], Theodoros Yianni and Sahibzada Allahyar, *"A $(17/7-o(1))n$ Circuit Lower Bound for Binary-Encoded 3-SAT"*, Section 9 `L1265–1277`, `prop:explicit` `L445–456`, `thm:main` `L1181–1182`; candidate by `scout-8`).
- **Verdict:** **PASS (UNCONTESTED)** — No prior or concurrent settlement found for the explicit $k'$-robust test ($k' = O(\log\log r)$ beating $O(\sqrt{r})$ and eliminating $O(n/\sqrt{\log n})$ loss), Plotkin degree-2 barrier, or variable-clause ratio analysis.

## Live Checks Run

1. **Local workspace & snapshot catalog (`1,556` cataloged repos, `1,288` snapshots):**
   - `tools/novelty_grep.py "2611.30887" "Yianni" "robust test"` matched only `watch/snapshots/arxiv/arxiv_submissions.{json,md}` and `watch/snapshots/arxiv/state.json` (`2611.30887v1`, `2026-11-23`).
   - `RESULTS.md`, `targets/`: `0` overlapping entries.
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.30887`: `2611.30887v1` (`2026-11-23T15:53:49`) sole version.
   - `all:"2611.30887" OR (all:"robust test" AND all:"Yianni")`: `0` follow-up preprints.
3. **Live GitHub (`gh search repos`, `gh search code`, `gh search issues`, `gh api`):**
   - `gh search repos 2611.30887`: `[]`.
   - `gh search code "2611.30887"`: `[]`; `gh search issues "2611.30887"`: `[]`.
   - Inspected `aeyakovenko/3sat` README (flagged in `TARGET.md` Gate 1): addresses deterministic RAM SAT clocks / list-distinctness encodings on ASCII 3-SAT and explicitly states nothing settles explicit $k$-robustness tests or $O(n/\sqrt{\log n})$ gate-elimination loss.
4. **DataCite, Zenodo, Crossref:**
   - `DataCite` (`2611.30887`): `0` hits; `Zenodo` (`2611.30887`): `0` hits (companion Lean archive `10.5281/zenodo.23925452` unmodified since `2026-11-03`); `Crossref` (`2611.30887`): unrelated works.
   - **Coverage limits:** `api.openalex.org` returned `HTTP 429` earlier in this session; `airr.science` was checked via `TARGET.md`/sweep baseline rather than separate live call here.
