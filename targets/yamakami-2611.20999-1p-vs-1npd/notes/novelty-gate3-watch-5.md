# Novelty Gate 3 Receipt (`watch-5`) — `targets/yamakami-2611.20999-1p-vs-1npd/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T08:13:09Z`–`2026-11-28T08:18:28Z` (`<1h` fresh live re-check)
- **Target:** Tomoyuki Yamakami, *"How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?"*, `arXiv:2611.20999v1` (`cs.CC`, `cs.FL`, §7 Open Problem 2 `L1870`: unconditional separation $\mathrm{1P} \not\subseteq \mathrm{1NPD}$ via $L_{\mathrm{eq}} = \{a^i b^i c^i\}$ and explicit 65-state rational-stochastic `1pfa`)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `1,368` files):** `7` lines across `3` files in `watch/snapshots/arxiv/*` (`2611.20999v1` index only); `0` settlements.
2. **arXiv / OpenAlex / Crossref / Zenodo / AIRR.SCIENCE:**
   - arXiv: `2611.20999v1` sole version.
   - OpenAlex `https://openalex.org/W7235003904`: `cited_by_count: 0`.
   - Crossref query: `10.4204/eptcs.446.7` (2026-06-25 earlier EPTCS conference version *How Can Size and Ceiling Bounds...*) + 2025 `Info. Comput.` paper only (`0` settlements of §7 Open Problem 2).
   - Zenodo (`q="2611.20999"`): `0` hits.
   - `airr.science/search`: `"2611.20999"`, `"1NPD"`, `"Yamakami"` all `[]`.
3. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.20999"`: `qiao-925/news-digest`, `nithinkadari55/parser-candidates-lab/formula/papers.json`, and numeric CSV/SVG false positives only.
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
4. **ECCC / STOC / FOCS / CCC / ITCS / ICALP / STACS & Web (`search_web`):** `arXiv:2611.20999` preprint only (`0` settlements).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py` -> `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`
  - `SOURCE_QUOTE`, `AUTOMATON` (65 states, exact stochastic matrices denominator `<= 48`), `MIN_POLY_EXACT` ($M_\sigma(M_\sigma-I)(M_\sigma-\frac{1}{2}I)^3 = 0$), `EXHAUSTIVE_LEN_0_TO_6` (`1093` strings), `ORDERED_GRID_0_TO_8` (`729` triples) all verified.
- **Verified files on disk:**
  - `targets/yamakami-2611.20999-1p-vs-1npd/TARGET.md`
  - `targets/yamakami-2611.20999-1p-vs-1npd/PROOF.md`
  - `targets/yamakami-2611.20999-1p-vs-1npd/AUDIT.md`
  - `targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py`
