# Gate 3 Novelty & Sanity Re-Check (`watch-6`) — `targets/cohen-2611.34107-demand-matchings/`

- **Checked (UTC):** `2026-11-28T03:50Z–03:52Z`
- **Target:** `targets/cohen-2611.34107-demand-matchings/` (`arXiv:2611.34107v1`, Johanne Cohen, Yannis Manoussakis, Hong Phong Pham, Zsolt Tuza, *Tropical and maximum colorful matchings in vertex-colored graphs*, §7 *Conclusion*, extension of Theorem 3.4 (`th:MaxTM`), Theorem 4.4 (`th:red`), and auxiliary graphs $G', H$ to color demands $k_\eta \ge 1$ in $O(n(m+n)\alpha(m+n,n))$ / $O(nm\alpha(m,n))$).
- **Verdict:** **PASS (still open, external novelty confirmed; verification check passes)**
- **Label:** `"written proof, internally audited"`

## Local Verification Re-Run
- Command: `.venv/bin/python -u targets/cohen-2611.34107-demand-matchings/notes/check-check-1.py`
- Result: **`PASS`**, `CHECK1_EXIT=0`
- Observed checks:
  - `G_PRIME_EXACT: 100/100 graphs matched brute-force Theorem 2.4 / Prop 2.7 (with path flip)`
  - `G_PRIME_SECTION1_6V`
  - `H_WITNESS_8V`
  - `H_SECTION1_4V`
  - `H_DEF34_EXACT: 300/300 graphs matched brute-force Theorem 3.2 (with path flip; aug=20, no=280)`

## Live External & Local Novelty Sweep

1. **Local Corpus (`tools/novelty_grep.py` & `RESULTS.md`):**
   - `tools/novelty_grep.py "2611.34107" "MaxTM" "colorful matching" --max-per-file 0 --max-total 0`: `17` lines across `6/992` files (`watch/snapshots/arxiv/*` indexing `2611.34107v1` only; `OpenAlex cited_by=0; S2=0`).
   - `RESULTS.md`: `0` matches.

2. **arXiv (`id_list=2611.34107`):**
   - `2611.34107v1` (`2026-11-25T10:12:46Z`, Johanne Cohen, Yannis Manoussakis, Hong Phong Pham, Zsolt Tuza) remains the sole latest version (no `v2+` revision).

3. **GitHub (`gh search code` quoted + unquoted & `gh search repos`):**
   - `gh search code '"2611.34107"'` -> `[]`
   - `gh search code 2611.34107` -> `10` arXiv digest / paper-list / unrelated JSON/CSV hits (`isLinXu/paper-list`, `qiao-925/news-digest`, `ehijano/rss_fetch`, `srinidevar/cs_research_papers`, `mghnasiri/PORID`, `spurs7216/Quant_Research`); `0` proof/follow-up hits.
   - `gh search code '"MaxTM" "colorful"'` -> `[]`
   - `gh search code '"Tropical and maximum colorful matchings"'` -> `[]`
   - `gh search repos 2611.34107` -> `[]`

4. **ECCC, Papex, Hexagon, Zenodo, Crossref & Web:**
   - **ECCC (`TR26-347` latest / `/year/2026/` `317,661` bytes):** `0` matches.
   - **Papex (`148,333` bytes):** `0` matches.
   - **Hexagon (`q=2611.34107`, `q=colorful+matching`):** `[]`.
   - **Zenodo (`"2611.34107"`, `"Tropical and maximum colorful matchings"`):** `0` matches.
   - **Crossref:** `5` prior/unrelated hits (`0` post-`2611.34107` follow-ups).
   - **Web search (`search_web`):** clear (`arXiv:2611.34107` only).

## Coverage Limits
- Does not inspect private GitHub repositories, non-indexed personal blogs/Overleaf links, or preprints posted after `2026-11-28T03:51Z`.
