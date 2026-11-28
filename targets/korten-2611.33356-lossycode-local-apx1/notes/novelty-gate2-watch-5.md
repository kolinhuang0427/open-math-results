# Novelty Gate 2 Receipt (`watch-5`) — `targets/korten-2611.33356-lossycode-local-apx1/`

- **Verdict:** **PASS (Gate 2 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T08:55:35Z`–`2026-11-28T08:56:41Z`
- **Target:** Oliver Korten, Jiatu Li, Igor C. Oliveira, and Hanlin Ren, *"Approximate Counting and the Provability of Combinatorial Principles"*, `arXiv:2611.33356v1` (§1 `intro.tex` L155–158 & §4.2): relativized and black-box reverse-reduction separation $\mathrm{LossyCode}^{f_n, g_n} \not\le^{T,\mathrm{BB}}_{2^{n/9}} \mathrm{Local}(\mathsf{APX}_1)^{f_n, g_n}$ and Type-1 oracle separation $\mathrm{LossyCode}^O, \mathrm{WeakPigeon}^O, \mathrm{Local}(\mathsf{APX}_1^*)^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ (unrelativized $\mathsf{APX}_1 \vdash^? \mathrm{rwPHP}$ and white-box $\mathrm{LossyCode} \le_p^? \mathrm{Local}(\mathsf{APX}_1)$ preserved open).

## Checks Run
1. **Local snapshots (`tools/novelty_grep.py` across `1,368` files):** `2611.33356v1` index + `joshlf/pnp` (`APX_1 \nvdash rwPHP` query separation `I13` only); `0` reverse-reduction settlements.
2. **arXiv / OpenAlex / Crossref / Zenodo / AIRR.SCIENCE:**
   - arXiv: `2611.33356v1` sole version.
   - OpenAlex `https://openalex.org/W7240104957`: `cited_by_count: 0`.
   - Crossref / Zenodo (`0`) / `airr.science/search` (`"2611.33356"`, `"LossyCode"`, `"APX_1"` all `[]`): clear.
3. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.33356"`: `hanlin-ren/hanlin-ren.github.io`, `qiao-925/news-digest`, `ehijano/rss_fetch`, and `joshlf/pnp` (`PNP/ProbabilisticBoundedArithmeticAPX1.lean` inspected: formalizes `SurjUpper`/`SurjLower` / `APX_1 \nvdash rwPHP` only, `0` `LossyCode` vs `Local(APX_1)`).
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
4. **ECCC & Web (`search_web`):** `arXiv:2611.33356` preprint only (`0` prior oracle separations of `LossyCode` from `Local(APX_1)`).
